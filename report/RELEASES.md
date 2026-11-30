# doorplate releases on the showdown

A short appendix to the [report](REPORT.md). It shows what each doorplate release scores on the same sets and gold, so
doorplate's authors have a curve and not one point. It is not part of the report and does not change it.

**Method.** For v0.2.0 the doorplate adapter was run on every release on PyPI, 0.1.0 to 0.7.3 (15 releases), from the
PyPI wheels, on the sets and gold of the pinned run `2026-11-30` (every set's SHA-256 checked equal). Each release is
scored by the same scorer and formula (version 1), with that run's usaddress and libpostal predictions reused
unchanged, so only doorplate varies. Speed is from one session on the same machine, pinned to 4 CPUs. Everything is in
`runs/doorplate-history-2026-11-30/` (`uv run python -m tools.releases --all --reference runs/2026-11-30 --out
runs/doorplate-history-2026-11-30`). The 0.7.3 row's prediction files are byte-identical to the pinned run's.

This table replaces the earlier one, which ran the highest point release of each minor version on the gold of
`2026-11-16` (`runs/doorplate-releases/`, kept). Every score here is 0.1 to 0.2 points higher than there, because the
v0.2.0 gold accepts a letter joined to the house number (`31B`) as part of it (report section 6.6).

| Release | Parser Score (95% interval) | Field F1 score (95% interval) | golden normal accuracy | golden hard accuracy | golden nightmare accuracy | Strings/s, 1 process | Strings/s, 4 processes | Install MB |
|---|---|---|---|---|---|---|---|---|
| 0.1.0 | 87.4 (86.2 to 88.6) | 96.4 (96.1 to 96.8) | 95.1 | 88.5 | 54.0 | 31,396 | 73,784 | 4.1 |
| 0.2.0 | 87.4 (86.2 to 88.6) | 96.4 (96.1 to 96.8) | 95.1 | 88.5 | 54.0 | 39,436 | 128,405 | 4.1 |
| 0.3.0 | 87.8 (86.5 to 89.0) | 96.6 (96.2 to 96.9) | 95.1 | 88.5 | 54.0 | 39,179 | 123,277 | 4.2 |
| 0.3.1 | 87.8 (86.5 to 89.0) | 96.6 (96.2 to 96.9) | 95.1 | 88.5 | 54.0 | 38,974 | 113,947 | 4.2 |
| 0.4.0 | 88.9 (87.7 to 90.1) | 97.0 (96.6 to 97.3) | 95.3 | 90.5 | 57.1 | 43,606 | 134,469 | 4.4 |
| 0.4.1 | 88.9 (87.7 to 90.1) | 97.0 (96.6 to 97.3) | 95.3 | 90.5 | 57.1 | 43,543 | 170,971 | 4.9 |
| 0.5.0 | 89.6 (88.4 to 90.8) | 97.2 (96.9 to 97.6) | 95.7 | 91.0 | 60.2 | 39,563 | 128,055 | 5.0 |
| 0.5.1 | 89.6 (88.4 to 90.8) | 97.2 (96.9 to 97.6) | 95.7 | 91.0 | 60.2 | 75,401 | 290,352 | 4.8 |
| 0.6.0 | 91.1 (90.0 to 92.2) | 97.6 (97.3 to 97.9) | 96.0 | 91.2 | 69.0 | 71,882 | 262,086 | 4.9 |
| 0.6.1 | 91.0 (89.9 to 92.2) | 97.6 (97.3 to 97.9) | 95.9 | 91.2 | 69.0 | 93,831 | 364,895 | 4.9 |
| 0.6.2 | 91.0 (89.9 to 92.2) | 97.6 (97.3 to 97.9) | 95.9 | 91.2 | 69.0 | 113,259 | 431,600 | 6.4 |
| 0.7.0 | 92.0 (90.9 to 93.1) | 97.9 (97.6 to 98.2) | 96.0 | 92.4 | 73.0 | 104,581 | 409,696 | 6.4 |
| 0.7.1 | 92.0 (90.9 to 93.1) | 97.9 (97.6 to 98.2) | 96.0 | 92.4 | 73.0 | 115,350 | 453,902 | 6.5 |
| 0.7.2 | 92.0 (90.9 to 93.1) | 97.9 (97.6 to 98.2) | 96.0 | 92.4 | 73.0 | 120,998 | 466,807 | 6.5 |
| 0.7.3 | 92.0 (90.9 to 93.1) | 97.9 (97.6 to 98.2) | 96.0 | 92.4 | 73.0 | 120,361 | 320,595 | 6.5 |
| usaddress 0.5.16 (from 2026-11-30) | 84.9 (83.6 to 86.2) | 95.8 (95.4 to 96.1) | 94.6 | 88.5 | 51.3 | 9,036 | 26,655 | 4.8 |
| libpostal 25099c5066 (from 2026-11-30) | 81.0 (79.7 to 82.3) | 93.4 (92.9 to 93.9) | 92.8 | 70.9 | 54.0 | 14,884 | 43,876 | 2,993.1 |

Intervals are 95% bootstrap intervals; releases less than about 1.5 points apart overlap, so read the curve, not a single step.
The usaddress and libpostal rows are this run's single readings. The 4-process speed is noisy in this session: 0.7.1 to
0.7.3 parse identically and their one-process figures agree within 5%, but their 4-process figures range from 320,595 to
466,807.

## What changed between releases

Read from doorplate's `CHANGELOG.md`; the score movements are this benchmark's, not the changelog's. Releases with
the same score below also have byte-identical doorplate prediction files on every set.

- **0.1.0 to 0.2.0:** new API and documentation, no change to what any input parses to. Same predictions and score.
  Speed differs only by session noise or by changes outside the parser.
- **0.3.0 and 0.3.1:** a batch of parsing rules found by running the parser over about 146 million address rows; the
  changelog reports the geocode benchmark going from 92.6% to 94.4%. Here the Parser Score rises 0.4 points (87.4 to
  87.8) and the golden accuracies do not move. 0.3.1 parses exactly as 0.3.0.
- **0.4.0 and 0.4.1:** +1.1 points (87.8 to 88.9), mainly on the golden hard (88.5 to 90.5) and nightmare (54.0 to 57.1)
  parts. 0.4.1 adds tooling and a custom layer with no parse change.
- **0.5.0 and 0.5.1:** the key changes held for `k4`; Parser Score +0.7 and nightmare +3.1 points. 0.5.1 parses exactly as
  0.5.0 and is about 90% faster in one process (75,401 against 39,563 strings per second).
- **0.6.0:** the `k5` key release. Parser Score +1.5 points (89.6 to 91.1), nightmare 60.2 to 69.0.
- **0.6.1 and 0.6.2:** speed releases. 0.6.1 is not byte-identical to 0.6.0: it reads 8 records differently (6 in the
  doorplate suite, 2 in the golden set), and one fewer golden `normal` record is right (96.0 to 95.9; Parser Score 91.1 to
  91.0, well inside the interval). 0.6.2 parses exactly as 0.6.1. 0.6.2 is about 58% faster than 0.6.0 in one process.
- **0.7.0:** the first beta and the `k6` key release (Puerto Rico building, box and street-first lines, glued box and route
  words, `STAR RT`, name lines as attention lines, glued directions). Parser Score +1.0 points (91.0 to 92.0), golden hard
  91.2 to 92.4 and nightmare 69.0 to 73.0; the intervals of 0.6.2 and 0.7.0 overlap. About 8% fewer strings per second
  than 0.6.2 in one process, in line with the changelog's 7% more time per parse.
- **0.7.1, 0.7.2 and 0.7.3:** no parse change on these sets: every prediction file is byte for byte the same as 0.7.0's.
  0.7.1 and 0.7.2 are speed releases (115,350 and 120,998 strings per second against 0.7.0's 104,581); 0.7.3 measures the
  same as 0.7.2 (120,361).

## Caveats

- These are today's sets, gold and conventions applied to old parsers. They are not what the project would have measured at
  the time.
- Parts of the golden set (its draw and exclusion strings) were built using doorplate's local data from recent versions, so
  the early releases are measured on strings chosen with later ones in view. Nothing was tuned to this.
- usaddress and libpostal are single readings; any "ahead of usaddress since release X" statement uses those fixed numbers.
  On the Parser Score, doorplate's interval first clears usaddress's at 0.3.0 (86.5 to 89.0 against 83.6 to 86.2); 0.1.0
  and 0.2.0 touch it (86.2 to 88.6).
- doorplate 0.6.1 to 0.7.3 were written after the golden set was labeled and published, by its labeler (report section 10).
- Install size here is the wheel's installed files, one release each; speed is one session, so small speed differences
  (0.1.0 to 0.3.1) are not meaningful.
