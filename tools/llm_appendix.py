#!/usr/bin/env python3
"""Local LLM appendix: the `llm` and `llm_fewshot` adapters on the golden set, beside a pinned run's parsers.

    uv run python -m tools.llm_appendix TAG [--reference runs/2026-11-30] [--parsers llm llm_fewshot]

Not a full run and never a headline figure: only the golden set, scored with the reference run's doorplate, usaddress
and libpostal prediction files (the golden set's SHA-256 must equal the reference run's). The model is whatever
`llama-server` at `LLM_URL` has loaded (see `adapters/llm_parser.py`); TAG names it (`qwen3.5-9b-q4km`) and the
output goes to `runs/llm/TAG/` (`predictions/golden/`, `results.md|json`, `run.json`). An existing folder is never
overwritten. The prompt was written from the schema docs and conventions, before any golden card was looked at.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

from adapters import llm_parser
from adapters.registry import ADAPTERS
from tools.releases import run
from tools.run import git, step
from tools.sets.common import PREDICTIONS, set_path, sha256

ROOT = Path(__file__).resolve().parents[1]
REUSED = ["doorplate", "usaddress", "libpostal"]
SET = "golden"


def reusable(parser: str, set_sha: str) -> bool:
    """A finished prediction file in build/ from the same set, model file and prompt (so a failed run resumes)."""
    meta_path = PREDICTIONS / SET / f"{parser}.versions.json"
    if not meta_path.exists():
        return False
    meta = json.loads(meta_path.read_text())
    adapter = ADAPTERS[parser]()
    now = {"model": llm_parser.loaded_model().name, "prompt_sha256": adapter.prompt_sha256()}
    return meta["set_sha256"] == set_sha and all(meta["versions"].get(k) == v for k, v in now.items())


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tag")
    ap.add_argument("--reference", type=Path, default=ROOT / "runs" / "2026-11-30")
    ap.add_argument("--parsers", nargs="+", default=["llm", "llm_fewshot"], choices=["llm", "llm_fewshot"])
    args = ap.parse_args(argv)
    reference, out = args.reference.resolve(), ROOT / "runs" / "llm" / args.tag
    if out.exists():
        sys.exit(f"{out} exists: remove it to rerun")
    if not llm_parser.available():
        sys.exit(f"no llama-server at {llm_parser.URL}")
    ref_meta = json.loads((reference / "predictions" / SET / "doorplate.versions.json").read_text())
    if sha256(set_path(SET)) != ref_meta["set_sha256"]:
        sys.exit(f"build/sets/{SET} differs from the reference run's: convert it again (tools.sets.golden)")
    total = len(args.parsers) + 1
    for i, p in enumerate(args.parsers, 1):
        step(i, total, f"predict {p}")
        if reusable(p, ref_meta["set_sha256"]):
            print(f"  reusing build/predictions/{SET}/{p} (same set, model and prompt)")
            continue
        run([sys.executable, "-m", "tools.sets.predict", SET, "--parsers", p])
    (out / "predictions" / SET).mkdir(parents=True)
    for p in args.parsers:
        for f in (PREDICTIONS / SET).glob(f"{p}.*"):
            shutil.copy(f, out / "predictions" / SET / f.name)
    step(total, total, "score")
    with tempfile.TemporaryDirectory() as td:
        pred = Path(td) / "predictions" / SET
        pred.mkdir(parents=True)
        for f in (out / "predictions" / SET).iterdir():
            shutil.copy(f, pred / f.name)
        for p in REUSED:
            for f in (reference / "predictions" / SET).glob(f"{p}.*"):
                shutil.copy(f, pred / f.name)
        parsers = ",".join([*REUSED, *args.parsers])
        run(
            [sys.executable, "-m", "scorer", "--predictions", str(pred.parent), "--parsers", parsers, "--out", str(out)]
        )
    versions = {
        p: json.loads((out / "predictions" / SET / f"{p}.versions.json").read_text())["versions"] for p in args.parsers
    }
    info = {
        "tag": args.tag,
        "reference_run": reference.name,
        "commit": git("rev-parse", "HEAD"),
        "tree_clean": not git("status", "--porcelain"),
        "llm_versions": versions,
        "reused_from_reference": REUSED,
        "set": SET,
        "set_sha256": ref_meta["set_sha256"],
    }
    (out / "run.json").write_text(json.dumps(info, indent=2) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
