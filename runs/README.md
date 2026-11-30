# runs

One folder per run (`runs/<date>/`), made by `just all` (`uv run python -m tools.run`) and never overwritten: a new run is a
new date, and an old run is not edited.

| File | Holds |
|---|---|
| `predictions/<set>/<parser>.jsonl.gz` | each run parser's output (doorplate, usaddress, libpostal; the Rust parsers are in `rust-parsers/`) on every set (native and canonical spans), with `<parser>.versions.json` (parser versions, model checksum, the set's SHA-256, pin check) |
| `results.md`, `results.json` | the scorer's tables: record accuracy with Wilson intervals, field F1, the fine track, the Parser Score with its bootstrap interval, the sensitivity table |
| `speed.md`, `speed.json` | speed, load time, memory and install size (step 6), measured pinned to 4 CPUs |
| `run.json` | the commit that ran, whether the tree was clean, parser versions, each set's SHA-256, the host |

**Rescore without running a parser:** `just rescore runs/<date>` fetches and converts the sets (checksummed) and scores the
committed predictions again; the result is byte-identical to the committed `results.json`.

The run refuses to start on a dirty tree and refuses to finish if any parser build differs from its pin (`tools/libpostal/pins.env`,
`uv.lock`). Speed figures are from the machine named in `speed.md`; the 8 GB memory limit of the reference profile is not enforced
(libpostal's four processes hold about 11.8 GB together, so that row needs a larger machine).

Runs: `2026-11-15` (the first full pinned run, kept unchanged) and `2026-11-16` (the same predictions rescored after a scorer fix and the highway alternatives; the run of the v0.1.0 report) and `2026-11-23` (doorplate 0.7.1 in place of 0.6.0; usaddress and libpostal predictions byte-identical to `2026-11-16`) and `2026-11-30` (v0.2.0: doorplate 0.7.3, the `number-letter` alternative in the gold; every prediction file byte-identical to `2026-11-23`; the run the report uses now). The report's sections 6.4 to 6.6 explain the differences.

`doorplate-releases/` is a separate appendix, not a pinned run: the doorplate adapter on the highest point release of each minor version
(`uv run python -m tools.releases`; a release with a folder is skipped, so a rerun after a new release adds only that one). usaddress and
libpostal predictions are reused from the reference run named in each `release.json`; `releases.md` is the table.

`doorplate-history-2026-11-30/` is the v0.2.0 history: every doorplate release on PyPI (0.1.0 to 0.7.3) on the sets and gold of `2026-11-30`, with that run's usaddress and libpostal predictions reused (`uv run python -m tools.releases --all --reference runs/2026-11-30 --out runs/doorplate-history-2026-11-30`); `report/RELEASES.md` reads it. `doorplate-releases/` is kept for the earlier table.

`rust-parsers/` is likewise an appendix: the address_parser, addrust and us_address_parser adapters on the sets of `2026-11-23` (`uv run python -m tools.rust_appendix`), scored with that run's reused doorplate, usaddress and libpostal predictions; `report/RUST-PARSERS.md` reads it.
