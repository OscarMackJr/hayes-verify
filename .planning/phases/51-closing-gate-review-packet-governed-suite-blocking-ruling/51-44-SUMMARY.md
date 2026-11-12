---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 44
subsystem: planning
tags: [gap-closure, cr5129r2, amendment-check, line-neutral]
requires: ["51-43"]
provides:
  - "51-44-AMEND-CHECK.py.txt: line-scoped byte-level amendment check with a driver-pin check"
  - "51-30 precondition (b) over every review round; 268 marked as the pre-registered baseline"
  - "51-29 :95 reads 51-31..51-35; 51-10 :129 names the selfkey command and 1 passed"
  - "51-40 names 51-42's driver commit D and its committed self-test total T"
affects: ["51-10", "51-29", "51-30", "51-39", "51-40"]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-44-AMEND-CHECK.py.txt
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-10-PLAN.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-29-PLAN.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md
decisions:
  - "D = 8d8c7e9992dbe5c060e24ca7b6b06f790796521c and T = SELF-TEST 72/72, both as planned and as 51-42-SUMMARY.md records"
completed: 2026-11-12
---

# Phase 51 Plan 44: CR5129R2 planning-file fixes Summary

Eleven line-middle edits fix CR5129R2-W1, I7, I8 and I9 in the forms R51-143, R51-140, R51-147
and R51-148 name, and pin 51-40 to 51-42's driver commit and self-test total (R51-151). The edits
are checked on raw bytes by the new line-scoped `51-44-AMEND-CHECK.py.txt` (`SELF-TEST 10/10`).

## Commits

- P0 = `1f5e11d5b0e66f4a2ea6e4f2a74f010d42df2bca` (51-43's tracking commit; HEAD at dispatch).
  N0 = 268.
- Edit commit: `746d01ab0fa5c4c192d149b1ed57211decb86fde` `docs(51-44): 51-30 precondition (b)
  checks every review round, ...`. `git show --name-status --format=` lists:
  `M 51-10-PLAN.md`, `M 51-29-PLAN.md`, `M 51-30-PLAN.md`, `M 51-40-PLAN.md`,
  `A 51-44-AMEND-CHECK.py.txt` (all under `$PH`). Porcelain after it: 268.
- SUMMARY commit: this file alone (`A $PH/51-44-SUMMARY.md`). Its hash is in the hand-back report.

## D and T (Task 1, read before writing)

- `git log -1 --format=%H -- $PH/51-28-REHEARSAL.py.txt` printed
  `8d8c7e9992dbe5c060e24ca7b6b06f790796521c` (D; equals the expected dispatch value).
- `git log -1 --format=%s D` printed `fix(51-42): rehearsal driver keeps the porcelain lines from
  start and explains template marks only behind a real ITEM_IDS member (R51-146, R51-137,
  R51-150)`: starts `fix(51-42):`.
- `git show --name-status --format= D` printed `M $PH/51-28-REHEARSAL.py.txt` and
  `M $PH/51-RED-OBSERVATIONS.md`.
- `grep -cx "Driver commit: D" $PH/51-42-SUMMARY.md` printed `1`.
- `git diff --quiet D HEAD -- $PH/51-28-REHEARSAL.py.txt; echo EXIT=$?` printed `EXIT=0`.
- `./.venv/Scripts/python.exe -B $PH/51-28-REHEARSAL.py.txt --self-test` (exit 0) saved to
  `$SP/r51-44-driver-selftest.txt`; last non-empty line, CR stripped: T = `SELF-TEST 72/72`,
  which fully matches `SELF-TEST (\d+)/\1`. `grep -cx "Driver self-test: T" $PH/51-42-SUMMARY.md`
  printed `1`. T equals the planned value; no difference to record.
- In the script: `grep -c 'DRIVER_COMMIT = "D"'` printed `1`; `grep -c 'DRIVER_TOTAL = "T"'`
  printed `1`.

## Amendment check

- `--self-test`: ten `case ok:` lines, then `SELF-TEST 10/10`, exit 0.
- Before the edits, `--base HEAD`: `AMEND CHECK False [('51-10-PLAN.md', 230, []), ('51-29-PLAN.md',
  200, []), ('51-30-PLAN.md', 260, []), ('51-40-PLAN.md', 232, [])]`, `EXIT=1`, with
  `disk bytes differ` and `changed lines [] != [...]` problems per file and no
  `PROBLEM driver pin:` line.
- After the edits, before commit, `--base HEAD`, and after commit, `--base HEAD~1`:
  `AMEND CHECK True [('51-10-PLAN.md', 230, [129]), ('51-29-PLAN.md', 200, [95]),
  ('51-30-PLAN.md', 260, [134, 136, 137, 167, 208]), ('51-40-PLAN.md', 232, [64, 107, 109, 120])]`,
  no PROBLEM line, exit 0.
- Negative base `--base 522dcff2de~1`: `PROBLEM 51-10-PLAN.md: line 129: needle occurs 0 times`
  (plus the expected differ / changed-lines problems for 51-10, 51-29 and 51-30 against that older
  base), `AMEND CHECK False`, `EXIT=1`.
- `grep -c 'py[t]est' 51-44-AMEND-CHECK.py.txt` printed `0`; `CR 0`; ASCII; widest line 97;
  ruff `All checks passed!` (after adding `check=False` to the one `subprocess.run`, PLW1510).

## Grep and byte checks (Task 2)

| Check | Value |
|-------|-------|
| `51-28 G2 clears after commit` in 51-10 | 2 |
| `test_the_selfkey_outcome_also_needs_the_round_two_plants` in 51-10 | 1 |
| `python.exe -m py[t]est -q -p tests.aa4_suite_netblock tests/...::test_the_selfkey` in 51-10 | 1 |
| `expecting .1 passed., and report its result by that id (R51-126, R51-147:` in 51-10 | 1 |
| `51-31\.\.51-35` / `51-31\.\.51-39` in 51-29 | 1 / 0 |
| `pre-registered porcelain baseline of G5/G7, not a measured value` in 51-30 | 3 |
| `For every .51-29-REVIEW\*\.md. file (every round; none is selected as newest, R51-143),` in 51-30 | 1 |
| `For the newest .51-29-REVIEW` in 51-30 | 0 |
| `SELF-TEST 59/59` in 51-40 (only :229) | 1 |
| `grep -cF 'SELF-TEST 72/72'` in 51-40 | 3 |
| `grep -cF 'git diff --quiet D HEAD -- $PH/51-28-REHEARSAL.py.txt'` in 51-40 | 1 |
| `<51-37 driver commit>` in 51-40 | 0 |
| 51-40 LF / CR bytes | `232 0` |

Line counts after the edit, LF, 0 CR: 51-10 230, 51-29 200, 51-30 260, 51-40 232.

- Amended 51-40 check 6: `git diff --quiet D HEAD -- $PH/51-28-REHEARSAL.py.txt; echo EXIT=$?`
  printed `EXIT=0`.
- Amended precondition (b) loop over `$PH/51-29-REVIEW*.md` (`51-29-REVIEW-R2.md`,
  `51-29-REVIEW.md`): `1 1 1 1`.
- `git diff --quiet P0 HEAD -- $PH/51-09-PLAN.md $PH/51-11-PLAN.md $PH/51-39-PLAN.md
  $PH/51-38-AMEND-CHECK.py.txt src tests scripts; echo EXIT=$?` printed `EXIT=0` (commit-range
  form; `tests/demo3_run_request_draft.py` is a pre-existing protected ` M` that is not this plan's).
- `sed -n 5,6p` of 51-30: `wave: 36`, `depends_on: ["51-40"]`; of 51-40: `wave: 35`,
  `depends_on: ["51-39"]`. No frontmatter line changed.

Hand-revert path: `$SP/p51-44-<name>.bak` for the four plan files, sha256 equal to the ground truth
(51-10 `4afd7ea2...`, 51-29 `69ab00ba...`, 51-30 `9a5d64a1...`, 51-40 `aebb3926...`). Not used.

## Deviations from Plan

1. **Porcelain between Task 1 and the commit.** After Task 1 porcelain read 269 (N0+1), as
   planned. After the edits, before the commit, it read 273 (the four plan files become ` M`); after
   the commit it read 268. Not a defect; recorded because the plan names only N0+1 and the final 268.
2. **ruff PLW1510.** The first ruff run flagged `subprocess.run` without `check`; `check=False` was
   added (behaviour unchanged). Both before-edit runs were repeated after the change.

No stop was reached. No edit outside the eleven line middles; 51-30 :251, 51-39 :181, 51-40 :32,
:96, :102-103 and :229 are untouched.

## R3 review surface (for 51-39 Task 2's loop)

Report to `$PH/51-29-REVIEW-R3.md`, frontmatter `plan: 51-39`, `round: R3`, ids
`CR5129R3-C/W/I<n>`. No glob, no git-diff fallback. Base B is 51-41's P0 (recorded in
51-41-SUMMARY.md); head H is HEAD after this SUMMARY. The eight paths:

1. `src/hayes_verify/demo0_summary.py`
2. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt`
3. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt`
4. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-44-AMEND-CHECK.py.txt`
5. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-10-PLAN.md`
6. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-29-PLAN.md`
7. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md`
8. `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md` (R51-151)

SUMMARYs and new plan files are excluded, as in R2. The reviewer must not write `51-29-REVIEW.md`,
`51-29-REVIEW-R2.md`, `51-REVIEW*.md` or `51-24-REVIEW.md`.

## Ruled hand-offs

- **R51-149.** This plan does not write 51-39's SUMMARY. Order: this SUMMARY is committed; the
  orchestrator runs R3 inside 51-39 Task 2's loop and asks the developer; then commits
  51-39-SUMMARY.md; only then `--gaps-only` runs 51-40 and then 51-30.
- **R51-151.** 51-40 now names D and T. If R3 leads to a further driver change, 51-40's pins go
  stale again, and `51-44-AMEND-CHECK.py.txt --base` reports it as `PROBLEM driver pin:`.
- **R51-152.** 51-30 :251, 51-39 :181 and 51-40 :102-103 still say "newest" and are not edited. At
  51-39's close and at 51-40 Task 1 check 3 the orchestrator checks every `51-29-REVIEW*.md` file
  (exactly one `  critical: 0` line each) by hand and records that it did so.
- **R51-153** `Leave, note at dispatch`. 51-40 :32, :96 and :229 are not edited; the orchestrator
  notes them in 51-40's dispatch prompt. 51-40 :229 (T-51-359) still says `SELF-TEST 59/59`.
- **R51-154** `Keep, 8 paths`. The R3 surface is the eight paths above, `51-44-AMEND-CHECK.py.txt`
  included.

Closed checks affected (disclosed, not re-run): 51-38's `--part 1 --base HEAD~1` and
`--part 2 --base HEAD~2` would no longer print True; their results stand in 51-38-SUMMARY.md.

## Self-Check: PASSED

- `51-44-AMEND-CHECK.py.txt` FOUND; edit commit `746d01ab0f` FOUND in `git log`.
