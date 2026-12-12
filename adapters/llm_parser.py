"""A local LLM served by llama.cpp's `llama-server` (OpenAI-compatible API), asked to label the string's pieces.

Appendix only (`tools/llm_appendix.py`), never in a pinned run. Two adapters share this module:

- `llm`: the prompt gives the label list (names and docs from `schema/schema.toml`) and the output rules; no examples.
- `llm_fewshot`: the same prompt plus the worked examples in `FEW_SHOT` (invented addresses, written from the schema
  docs and conventions, never from a golden card).

The model answers in JSON constrained by a schema (`response_format`): a list of `{text, label}` pieces in the order of
the string, with labels limited to the canonical fine labels. Labels are canonical already, so the mapping
(`adapters/mappings/llm.toml`) is one to one. Decoding is greedy (temperature 0, fixed seed), thinking is off.

What it cannot place: a piece the model rewrote (spelling fixed, abbreviation expanded) is not in the input, so it is
left out of the spans (`cannot_cover`). A reply that is not valid JSON gives no spans for that string.

The server: `LLM_URL` (default `http://127.0.0.1:8090`). Start it with as many slots as `LLM_PARALLEL` (default 4), for
example `llama-server -m MODEL.gguf -ngl 99 -fa on -np 4 -c 16384 --port 8090`. `versions()` names the model file and
its SHA-256, the llama.cpp build and the SHA-256 of the prompt.
"""

from __future__ import annotations

import hashlib
import json
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path

from adapters.base import SEPARATORS, Adapter, Mapping, Span
from schema import labels as schema_labels

URL = os.environ.get("LLM_URL", "http://127.0.0.1:8090")
PARALLEL = int(os.environ.get("LLM_PARALLEL", "4"))
SEED = 1234
MAX_TOKENS = 1024


def output_labels() -> list[str]:
    """Fine labels where a field has parts, the field itself where it has none; out-of-scope fields and `other`."""
    labs = schema_labels()
    parents = {lab.parent for lab in labs.values() if lab.parent}
    return [name for name, lab in labs.items() if name not in parents]


def label_lines() -> str:
    labs = schema_labels()
    return "\n".join(f"- {name}: {labs[name].doc}" for name in output_labels())


RULES = """You label the parts of one US address string for a parser comparison.

Return every part of the string, in the order it is written, as {"text": ..., "label": ...} pieces.
- Copy each piece's text exactly as it appears in the input: same spelling, case, abbreviations and typos. Never
  correct, expand or normalize anything.
- A piece is one word or several neighbouring words with the same label. Leave commas out of pieces.
- Use only these labels:
{labels}
- A word that fits no label gets `other`. Text that is not an address at all may be all `other`."""

# Invented addresses (no golden card, no real record). Each line: the string, then its pieces.
FEW_SHOT: list[tuple[str, list[tuple[str, str]]]] = [
    (
        "123 N Main St Apt 4, Springfield, IL 62704",
        [
            ("123", "house_number_value"),
            ("N", "street_pre_direction"),
            ("Main", "street_name"),
            ("St", "street_post_type"),
            ("Apt", "unit_type"),
            ("4", "unit_value"),
            ("Springfield", "city"),
            ("IL", "state"),
            ("62704", "postal_code"),
        ],
    ),
    (
        "4500 oak ridge rd nw ste 210 fairview tx 75069-1234",
        [
            ("4500", "house_number_value"),
            ("oak ridge", "street_name"),
            ("rd", "street_post_type"),
            ("nw", "street_post_direction"),
            ("ste", "unit_type"),
            ("210", "unit_value"),
            ("fairview", "city"),
            ("tx", "state"),
            ("75069-1234", "postal_code"),
        ],
    ),
    (
        "PO BOX 88, RIVERTON WY 82501",
        [
            ("PO BOX", "po_box_type"),
            ("88", "po_box_value"),
            ("RIVERTON", "city"),
            ("WY", "state"),
            ("82501", "postal_code"),
        ],
    ),
    (
        "RR 2 Box 145 Millbrook AL 36054",
        [
            ("RR", "route_type"),
            ("2", "route_value"),
            ("Box", "route_box_type"),
            ("145", "route_box_value"),
            ("Millbrook", "city"),
            ("AL", "state"),
            ("36054", "postal_code"),
        ],
    ),
    (
        "9017 Lake Shore Blvd # 3 Lakeside CA 92040",
        [
            ("9017", "house_number_value"),
            ("Lake Shore", "street_name"),
            ("Blvd", "street_post_type"),
            ("#", "unit_type"),
            ("3", "unit_value"),
            ("Lakeside", "city"),
            ("CA", "state"),
            ("92040", "postal_code"),
        ],
    ),
    (
        "1820 Avenue C, Port Alder, WA 98362",
        [
            ("1820", "house_number_value"),
            ("Avenue", "street_pre_type"),
            ("C", "street_name"),
            ("Port Alder", "city"),
            ("WA", "state"),
            ("98362", "postal_code"),
        ],
    ),
    (
        "Acme Supply Co, 77 Harbor Dr Fl 2, Brookfield WI 53005",
        [
            ("Acme Supply Co", "recipient"),
            ("77", "house_number_value"),
            ("Harbor", "street_name"),
            ("Dr", "street_post_type"),
            ("Fl", "unit_type"),
            ("2", "unit_value"),
            ("Brookfield", "city"),
            ("WI", "state"),
            ("53005", "postal_code"),
        ],
    ),
]


def few_shot_messages() -> list[dict]:
    out = []
    for text, pieces in FEW_SHOT:
        out.append({"role": "user", "content": text})
        out.append(
            {"role": "assistant", "content": json.dumps({"parts": [{"text": t, "label": lab} for t, lab in pieces]})}
        )
    return out


def response_schema() -> dict:
    piece = {
        "type": "object",
        "properties": {"text": {"type": "string"}, "label": {"type": "string", "enum": output_labels()}},
        "required": ["text", "label"],
        "additionalProperties": False,
    }
    return {
        "type": "object",
        "properties": {"parts": {"type": "array", "items": piece}},
        "required": ["parts"],
        "additionalProperties": False,
    }


def place(text: str, pieces: list[tuple[str, str]]) -> list[Span]:
    """Spans for `(piece, label)` in order, ignoring case. A piece not found after the last one placed is skipped."""
    hay, cursor, spans = text.lower(), 0, []
    for piece, label in pieces:
        piece = piece.strip().strip(SEPARATORS).strip()
        if not piece:
            continue
        start = hay.find(piece.lower(), cursor)
        if start < 0:
            continue
        cursor = start + len(piece)
        spans.append(Span(start, cursor, label))
    return spans


@cache
def file_sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 24), b""):
            h.update(block)
    return h.hexdigest()


def _post(path: str, body: dict) -> dict:
    req = urllib.request.Request(
        URL + path, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)


def available() -> bool:
    try:
        with urllib.request.urlopen(URL + "/health", timeout=2) as r:
            return r.status == 200
    except OSError:
        return False


def loaded_model() -> Path:
    """The model file the server has loaded."""
    with urllib.request.urlopen(URL + "/props", timeout=10) as r:
        return Path(json.load(r).get("model_path", ""))


class LlmAdapter(Adapter):
    name = "llm"
    few_shot = False
    cannot_cover = True  # pieces the model rewrote are left out

    def __init__(self):
        self.mapping = Mapping(self.name)
        self.system = RULES.replace("{labels}", label_lines())
        self.examples = few_shot_messages() if self.few_shot else []

    def ask(self, text: str) -> list[tuple[str, str]]:
        body = {
            "messages": [{"role": "system", "content": self.system}, *self.examples, {"role": "user", "content": text}],
            "temperature": 0,
            "seed": SEED,
            "max_tokens": MAX_TOKENS,
            "chat_template_kwargs": {"enable_thinking": False},
            "response_format": {"type": "json_schema", "json_schema": {"name": "parts", "schema": response_schema()}},
        }
        reply = _post("/v1/chat/completions", body)["choices"][0]["message"]["content"]
        try:
            parts = json.loads(reply)["parts"]
        except (json.JSONDecodeError, KeyError, TypeError):
            return []
        return [(p["text"], p["label"]) for p in parts if isinstance(p, dict) and "text" in p and "label" in p]

    def parse(self, text: str) -> list[Span]:
        return place(text, self.ask(text))

    def parse_many(self, texts: list[str]) -> list[list[Span]]:
        with ThreadPoolExecutor(PARALLEL) as pool:
            return list(pool.map(self.parse, texts))

    def prompt_sha256(self) -> str:
        blob = json.dumps({"system": self.system, "examples": self.examples, "schema": response_schema()})
        return hashlib.sha256(blob.encode()).hexdigest()

    def versions(self) -> dict[str, str]:
        with urllib.request.urlopen(URL + "/props", timeout=10) as r:
            props = json.load(r)
        model = Path(props.get("model_path", ""))
        return {
            "model": model.name,
            "model_sha256": file_sha256(str(model)) if model.is_file() else "unknown",
            "llama.cpp": str(props.get("build_info", "unknown")),
            "prompt_sha256": self.prompt_sha256(),
            "decoding": f"temperature 0, seed {SEED}, thinking off, JSON schema",
        }


class LlmFewShotAdapter(LlmAdapter):
    name = "llm_fewshot"
    few_shot = True
