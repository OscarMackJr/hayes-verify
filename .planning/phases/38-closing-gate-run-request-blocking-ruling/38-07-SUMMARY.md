---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 07
subsystem: gate
tags: [GATE-01, GATE-02, review-packet]
requires: [38-06]
provides:
  - 38-REVIEW-PACKET.md (built by code, rules on nothing)
  - render_review_packet, scannable_text, packet_problems, packet_section, figure_problems, packet_quote_problems in tests/demo3_run_request_packet.py
key-files:
  created:
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-REVIEW-PACKET.md
  modified:
    - tests/demo3_run_request_packet.py
    - tests/test_demo3_run_request_packet.py
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md
metrics:
  tasks: 2
---

# Phase 38 Plan 07: Review packet Summary

The GATE-02 review packet is rendered by code from committed records: the Phase 37 figures, both
candidate runs side by side in one thirteen-row table, the draft embedded unchanged, the questions as
they will be asked, and the quoted weaknesses. It states a view on no gate item.

## Commits

- 9891cc901f feat(38-07): renderer, committed packet, 6 packet tests (Task 1)
- 4e53887435 docs(38-07): task 1 ledger
- aa9b02a164 feat(38-07): figure fidelity, no-conclusion scan, carried Warnings by id (Task 2: module,
  test file and the re-rendered packet together, because the packet changed after Task 1's commit)
- 519c68eef0 docs(38-07): task 2 ledger

## Packet

sha256 `57d0cbe617a4a4056a6ca58642ad03d547d56e8c0b23962927c1c25950ce4602` (749 lines, LF only, one
trailing LF; Task 1's version was `c93cc469173f7d777bc3ffdf026ada21663474385ce5b87832f1dd18887328a2`).
Skeleton record `38-CHECKPOINT-RUN-REQUEST-GATE.md` sha256
`108b06ee0ba55eeb6e45ae74fe9d6344edb33fcd7e19e016dfca994e2e14d5c0`, byte-unchanged;
`record_problems` on it returns `[]` (its header cites the request and draft digests, not the
packet's).

## Observed acceptance output

- Task 1 verify: `(True, 0, True, True)`, EXIT=0.
- Packet test file `-rA`: `18 passed in 0.73s` (5 from 38-06, 6 Task 1, 6 Task 2, 1 added); every named
  behavior node on a PASSED line.
- Acceptance command (Task 2): `[] None None False`.
- All 13 quote digests re-measured; each equals the 38-06 table.
- Background run (11 files): `168 passed in 245.12s (0:04:05)`, 0 failed.
- RED: Task 1 `1 failed in 0.23s` (Run B column); Task 2 disarm (1) `1 failed in 0.42s`, disarm (2) failed on
  its own assertion. Module and packet sha256 equal to the backups after each restore. Details in the
  ledger.
- Baselines after every commit: porcelain 267; `git diff --quiet -- pyproject.toml src schemas
  contracts .gitignore` EXIT=0; conftest/`tests/__init__.py` count 0. Ledger commits: 0 removed lines.
- ruff on both Python files `All checks passed!`; `_reach_offenders` `{}` for each; no line over 100
  columns.
- Final porcelain count: 268 with this SUMMARY uncommitted (N0 267 + 1).

## Deviations from Plan

1. **Orchestrator decision after an executor stop: carried Warnings listed by id only, because the
   CR37-W6 heading carries the swept bare word.** The plan listed the eight `### CR37-W` heading lines
   outside a quote block; the CR37-W6 title tripped the bare-word sweep. The packet now prints one line
   `Carried Warnings, by id: CR37-W1, ..., CR37-W8.` and the sentence `Their titles and text are in
   37-REVIEW.md under the headings of the same ids.` (ids captured by code). No sweep loosened; quote-id
   set unchanged. Both new sentences pass every scan. Added test
   `test_the_carried_warnings_are_listed_by_id_only` (with a planted-title control), so the file holds
   18 tests, not 16.
2. **DRAFT quote and the final line feed.** The draft file ends with one LF; the quote block carries the
   text less that LF, and the test asserts `embedded + "\n" == file text`.
3. **Task 1 RED** changed the Run B column of every row rather than "one row"; same assertion fails.
4. **Weakness-section test** removes whole quote blocks including marker lines (the scan helper
   `scannable_text` keeps the marker lines, as the plan fixes).
5. Task 1 test also compares the renderer's fresh output, so that a renderer disarm is seen.
6. The packet renders no agent-authored sentence beyond the six const texts, plain field labels and
   the two sentences of deviation 1.

## Threat Flags

None. No network-capable import, no endpoint, no network contact; the module imports `hashlib`, `json`,
`re` and `itertools` only beyond the earlier closure. T-38-67 to T-38-77 are enforced by the tests the
plan names (all green).

## Known Stubs

None.

## Self-Check: PASSED

Files present: packet, SUMMARY, both Python files. Commits 9891cc901f, 4e53887435, aa9b02a164,
519c68eef0 in `git log`. No test process left running.
