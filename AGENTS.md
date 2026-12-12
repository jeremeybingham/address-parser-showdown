# AGENTS.md

Guidance for AI coding agents and people working in this repository (tool-neutral).

`address-parser-showdown` compares US address parsers (doorplate, usaddress, libpostal, and any parser with an
adapter) on equal terms: a neutral label schema, a hand-labeled golden set, span-based scoring, one pinned and
repeatable run, and a report. It is for people choosing a parser and for parser authors. It is not a work list for any
parser, and it does not validate that an address exists.

## Finding things

| You want | Go to |
|---|---|
| What it is and the layout | `README.md` |
| The fairness rules | `METHODOLOGY.md` |
| The plan and what is in v0.1.0 | the tracker issue (milestone v0.1.0) and its step issues |
| All documentation by topic | `docs/README.md` |
| Current state and next step (local, git-ignored) | `local-data/SESSION.md` |

## Build and test

```sh
tools/check.sh            # the whole local gate (ruff, pytest); run before finishing any change
uv sync                   # the Python environment
tools/libpostal/build.sh  # the pinned libpostal build (about 3 GB; needs a go-ahead); `--verify` checks an existing one
uv run python tools/golden/sample.py --check   # the exclusion string check on the committed golden set (reads doorplate's local-data)
uv run python tools/golden/sample.py --confirm --real   # the same draw unmasked, for labeling (local-data/golden-real/)
uv run python tools/golden/sample.py --restore   # round 9 (rows the anonymizer filter dropped): dry run; --confirm writes; --twin the twin
uv run python tools/golden/sample.py --drop-placeholders   # done 2026-11-14: rounds 1-6 without placeholder-city cards, plus round 11; dry run unless --confirm
uv run python -m tools.golden.derive N          # private gold of round N -> shipped gold with invented values
uv run python -m tools.golden.sba            # round 10 (SBA PPP loans of $150K and over, as written): dry run; --confirm writes the private cards
uv run python -m tools.golden.realforms      # round 12 (real Utah and Wisconsin grid and military lines, pre-labeled from the source fields); dry run unless --confirm
uv run python -m tools.golden.highway_alt    # done 2026-11-15: the schema's street reading of a highway as an alternative (label log, phase `schema`); dry run unless --confirm, then export and derive
uv run python -m tools.golden.number_letter_alt   # done 2026-11-30: a joined letter (`31B`) accepted as part of the house number, beside the house/unit split (label log, phase `schema`); same flow
uv run python -m tools.label.lint [N...]      # typo check on the saved labels (state/ZIP, directions, order, uncovered words); no parser is run (`--queue` writes the hit cards; then `server review`: see tools/label/README.md)
uv run python -m tools.label.server label N     # blind labeling of round N (http://127.0.0.1:8765/); see tools/label/README.md
uv run python -m tools.label.server revisit     # every card marked revisit (all rounds), with its labels and private note
uv run python -m tools.label.direction        # which way adjudication moved the gold, per parser (runs the parsers on the private text; counts only)
uv run python -m tools.golden.tiers          # counts per tier and shape class of the exported gold (no parser is run)
uv run python -m tools.golden.hard           # round 7 (hard) dry run; same flags as nightmare below
uv run python -m tools.golden.nightmare      # round 8 (nightmare) dry run; --confirm draws, --confirm --twin the private twin, --check redraws and compares
(cd tools/rust-parsers && cargo build --release --locked)   # the worker for address_parser, addrust and us_address_parser (about 10 s; needs network the first time); the adapters' conformance case is skipped without it
uv run python -m tools.sets.golden            # the exported gold -> build/sets/golden.jsonl.gz, part = tier
uv run python -m tools.sets.doorplate_suite      # convert a set to build/sets/ (one module per set; see tools/sets/README.md)
uv run python -m tools.sets.usaddress_tests      # likewise libpostal_us, senzing_us, geocode_dev (local copies, SHA-256 checked)
uv run python -m tools.sets.fetch          # download the external sources of the step 4 sets (SHA-256 checked) to build/sources/
uv run python -m tools.sets.predict SET         # every adapter on a converted set -> build/predictions/SET/
uv run python -m tools.bench.speed         # speed, load time, memory, install size of every parser (--out DIR writes speed.md/json; ~1 min; libpostal needs its build)
uv run python -m scorer                       # score every converted set with predictions (tables; --out DIR writes results.md/json)
just all                  # the full pinned run: fetch, convert, predict, score, speed -> runs/<date>/ (about 4 minutes; clean tree and the pinned libpostal build needed)
just rescore runs/DATE    # score a committed run again from its prediction files only
uv run python -m tools.releases --all --reference runs/DATE --out runs/doorplate-history-DATE   # every doorplate release on PyPI scored on a new pinned run (v0.2.0 history)
uv run python -m tools.releases   # appendix: doorplate's highest point release of each minor from PyPI, scored with the reused usaddress/libpostal predictions -> runs/doorplate-releases/ (~4 min; skips releases already run)
uv run python -m tools.rust_appendix   # appendix: the three Rust parsers on the sets of runs/2026-11-23, scored with its reused doorplate/usaddress/libpostal predictions -> runs/rust-parsers/ (~2 min, resumes from build/predictions; --speed-only adds the speed step)
uv run python -m tools.llm_appendix TAG   # appendix: a local LLM (llama-server at $LLM_URL, adapters `llm` and `llm_fewshot`) on the golden set only, scored with the reference run's doorplate/usaddress/libpostal predictions -> runs/llm/TAG/ (~45 min for a 9B model on an 8 GB GPU; resumes from build/predictions)
uv run python -m tools.releases --wheel FILE.whl --out local-data/DIR   # the same for a locally built doorplate wheel (a release candidate); output stays out of runs/
uv run python -m tools.releases --wheel FILE.whl --speed-only --version X.Y.Z --out runs/doorplate-releases   # speed step only, no scores (a build of doorplate's main before its release); the table shows `-` for the scores
uv run --group report python -m tools.report.pdf   # report/REPORT.md -> report/REPORT.pdf, charts drawn from its own tables (Chromium from ~/.cache/ms-playwright, or $CHROMIUM)
uv run python -m tools.report.breakdown runs/DATE [--real]   # golden-set figures for the report: stratum, restored rows, nightmare variant, shape class, paired tests; --real adds the private text (counts only)
```

## Rules that must hold

- No parser's output makes or changes a gold label; parser output is hidden while labeling (`METHODOLOGY.md`).
- The Parser Score formula and the conventions list are fixed in a PR before the first scored run; a later change is a
  PR that says why and is listed in the report.
- Every figure names the pinned parser versions and model checksums it came from; every prediction file is committed.
- Each set has a `MANIFEST.md` (source, license, counts, checksums); sets fetched by script are checked by checksum.
- Private data stays in `local-data/` (git-ignored). Examples, tests and the shipped golden set use invented or
  anonymized values only.
- `report/REPORT.pdf` is rebuilt in the same commit as any change to `report/REPORT.md`.
- `report/REPORT.md` is the latest report. Earlier reports (`report/REPORT-<run date>.md` and `.pdf`) are kept as published and
  never edited; before a new report replaces `REPORT.md`, copy the current one there unchanged (`report/README.md`).
- Docs change in the same commit as the behavior they describe (`docs/README.md` lists what to check).

## Where things are

`schema/` label schema (`schema.toml`) and conventions; `adapters/` one module per parser (the Rust ones share `rust_worker.py` and the `tools/rust-parsers/` worker), its mapping in
`adapters/mappings/`, the conformance test; `Dockerfile` the whole stack in one image; `sets/` test sets and manifests; `scorer/`
scoring (`spans.py` conventions, `score.py`, `formula.toml` weights); `runs/` prediction files and results per run; `report/` the reports (`REPORT.md` the latest, earlier ones as `REPORT-<run date>.md`/`.pdf`, and `REPORT.pdf` rendered from it by `tools/report/pdf.py`; its extra figures come from `tools/report/breakdown.py`); `tests/` pytest; `tools/` scripts
(`check.sh`; `golden/` the golden-set sampler, hand templates, exclusion check and tier tagger (`tiers.py`), shipped-gold maker (`derive.py`); `label/` the blind labeling page, adjudication queue and gold export; `sets/` the set converters and the prediction runner); `build/` converted sets and predictions (git-ignored); `docs/` documentation index; `local-data/` private data (git-ignored).
