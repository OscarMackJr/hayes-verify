---
phase: 86-end-suite-disposition-closure
plan: 01
subsystem: planning-records
tags: [D86-01, D86-10, sitting-packet, sitting-check, SIT86, rehearsal-forms]
requires: []
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-SITTING-PACKET.md: 13 entries P86-01..P86-13 measured at HEAD 8e340fca6e"
  - ".planning/phases/86-end-suite-disposition-closure/86-SITTING-CHECK.py.txt (SIT86): --check-packet, --questions, --check-record [--rev], --routes, --tally [--rev], --self-test"
affects: [86-02, 86-05]
tech-stack:
  added: []
  patterns:
    - "SIT84 copied by bytes and adapted; --tally after SIT83's tally_lines; every rehearsal form and plant built in memory"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-SITTING-PACKET.md
    - .planning/phases/86-end-suite-disposition-closure/86-SITTING-CHECK.py.txt
    - .planning/phases/86-end-suite-disposition-closure/86-01-SUMMARY.md
  modified: []
key-decisions:
  - "Entry order P86-01..13 = CR85-IN-03..08, CR85G-IN-01..06, CHECK83-PIN (planner pick, not a ruling)"
  - "Recommendations Accept 8, Fix 4 (P86-07, 08, 09, 12); P86-13 Leave out (EXTRA 6) (planner pick, not a ruling)"
  - "The P86-13 slot is judged as the extra ask by position, so a GROUP drift fires S.extra alone (executor pick, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-03]
duration: 72min
completed: 2026-12-13
---

# Phase 86 Plan 01: Sitting packet and sitting check (SIT86) Summary

The Phase 86 sitting packet (13 entries, every figure re-measured at HEAD 8e340fca6e) and the read-only sitting check
SIT86, rehearsed over six answered forms in memory, committed alone as C86-K before any question. Nothing is ruled.

## Commits

| Commit | What | Files |
|---|---|---|
| 00eb90f32d (C86-K) | packet + SIT86, alone | `A 86-SITTING-CHECK.py.txt`, `A 86-SITTING-PACKET.md` |
| (this commit) | SUMMARY, alone | `A 86-01-SUMMARY.md` |

- C86-K: `00eb90f32d2b5c4e34fac56a07e69cd3a9503b8e`
- SIT86 sha256: `bc9749e2719b9069c30d61a1bcab286261583f336b88af45cdac0918cff7bae0`
- Packet sha256: `c14ce75567dc1302048b9b8e41a68028115d1640004af3279c49666605d87c39`
- N0 = 266 (orchestrator-stated, re-measured in Step 0); porcelain 266 after C86-K.

## Step 0 (Task 1)

PLAN_BASE `8e340fca6e0e962d7f788b18a0e80548dde97a9a`; plan sha256 `40d985c8...8fdb` (as dispatched). All nine
fixed-value sha256 lines matched (SIT84 `5104afba...`, SIT83 `88db3ba5...`, R84 `3812e52e...`, 85-REVIEW `f63b8146...`,
85-REVIEW-GAPS `27cd3929...`, 85-EXECUTION-RULINGS `9f470937...`, CHECK83 `298380e2...`, ENDCHK `a2c78e20...`).
Process check 0. `V71_DIFF=0`, `38`, `FROZEN_DIFF=0`, FROZEN gate exit 0. `git log 6fa6906005..HEAD -- scripts
tests` count 0.

## Evidence anchors measured (grep -nF)

| P86 | Anchor hit |
|---|---|
| 01 | tests/test_suite_precheck_scripts.py:311 (`def _main_always_ok`), :316 (`LOAD_BEARING_CASES: Final = (`; the second hit :454 is inside `GAP_LOAD_BEARING_CASES`); rows :317-329; 8 non-clean PRECHECK["main"] rows, 7 with `_main_always_ok`, `venv-own` (:322) alone with `_main_without_own_pids` |
| 02 | scripts/suite_dangling_walk.py:32 |
| 03 | scripts/suite_precheck.py:99 |
| 04 | .planning/v7.2-RECORD-DEBT-CHECK.py.txt:452 |
| 05 | tests/test_planning_record_frontmatter.py:82 |
| 06 | tests/test_suite_precheck_scripts.py:123 |
| 07 | scripts/suite_precheck.py:56 |
| 08 | scripts/suite_precheck.py:51 |
| 09 | scripts/suite_precheck.py:128; `ruff format --check --diff` exit 1, the `porcelain =len(` hunk, `1 file would be reformatted` |
| 10 | tests/test_suite_precheck_scripts.py:459 and :402 |
| 11 | tests/test_demo5_read_model.py:1613 (enclosing test :1597, assertion :1623) |
| 12 | scripts/suite_precheck.py:49 |
| 13 | 84-SITTING-RULINGS.md:248 |

Shards: all three test files in `shard-1`, collected 377, unsharded 10072.

Collision lines: ten new test names `HITS 0`; `test_the_missing_key_details_are_load_bearing HITS 1` (existing, disclosed
in P86-11 as an assertion edit that D86-02 makes a STOP); the P86-04 plant label (`option-shaped`) `HITS 0`.

## SIT86 (Task 2)

- RED (`86-01-sit-selftest-red.txt`): exit 1, 58 `FAIL` lines, all got/want; `ImportError|SyntaxError|NameError|Traceback`
  count 0. Last line `SELF-TEST 7/65`. `--tally` reached through `globals().get`, absent at RED.
- GREEN (`86-01-sit-selftest.txt`): exit 0, last line `SELF-TEST 65/65`, `FAIL` 0, `ok` 65.
- Forms U, A, B, C, D, P reproduce FORM_TRUTH exactly; 16 SUBIDS each fired alone by an in-memory plant
  (S.recommended by four plants, S.extra by four: GROUP, quote, `not reopened`, `R84-16`); `--tally` over forms A, B,
  C, D and its refusal over form P (`REFUSED the record check is not clean: PROBLEMS 9`); `--check-record --rev` and
  `--tally --rev` refuse a missing blob at 8e340fca6e and an option-shaped rev; the interpreter guard (notepad.exe)
  refuses all eight mode shapes.
- `LONG 0 TAB 0 CR 0 NONASCII 0`; `SIT84_DIFF=0`. A scratch-copy `ruff check --no-fix --select F,E9` passed.

## Packet and modes (Task 3)

- `--check-packet`: exit 0, `ENTRIES 13`, `ROWS 12`, `ASKS 1`, `PROBLEMS 0` (identical at C86-K).
- `--questions`: `CALL` 1..4 (P86-01..04, 05..08, 09..12, 13), last line `QUESTIONS 13`.
- `--self-test` over the written packet and again at C86-K: `SELF-TEST 65/65` (byte-identical output).
- Entry count 13, ROUTE count 12, `(Recommended) ||` count 13, banned-word count after line 1 0, `not reopened` 2.
- `STAGED_PRE 0` before C86-K; C86-K name-status exactly two `A` lines.

## Planner picks (each a planner pick, not a ruling)

- Entry order P86-01..13 as in the plan; GROUP names REVIEW (01..06), GAPS (07..12), EXTRA (13).
- Fix test names as in the plan section The 13 packet entries, each (proposed) except P86-11 (existing).
- The four Fix recommendations: P86-07, P86-08, P86-09, P86-12 (all in `scripts/suite_precheck.py`).
- The P86-13 recommendation: option 1, Leave out (EXTRA 6).
- Strict option order: option 1 Accept / Leave out (EXTRA 6), option 2 Fix in Phase 86 / List in section D (EXTRA 7).

CDEND-02 is round 2 and is not claimed by this plan.

## Deviations from Plan

### First-run STOP and ruling (re-dispatch)

- **Found during:** Task 1 of the first dispatch (against plan commit ae4d23aadd).
- **Issue:** the pre-registered P86-01 clause read "six of the seven"; the measured figure was seven of the eight non-clean
  PRECHECK["main"] rows disarming with `_main_always_ok`, only `venv-own` using `_main_without_own_pids`. Under the plan's
  STOP rule the first executor stopped and reported the evidence.
- **Ruling:** the developer ruled "Amend plan, re-dispatch (Recommended)". The orchestrator corrected only that clause at
  8e340fca6e. This run re-executed Task 1 in full from the start (scratch files overwritten) and the corrected clause
  matched the measurement.

### Other

1. **[Rule 3 - Blocking] Packet written before the SIT86 RED run.** The self-test reads the packet text, so the packet was
   written (untracked) before the RED run, rather than in Task 3. Its content is as Task 3 specifies; it was committed
   only in C86-K.
2. **[Rule 1 - Bug] Packet non-ASCII.** The Errata line first carried a section sign (2 bytes); replaced by the word
   "section" before C86-K, after which `NONASCII 0`.
3. **[Rule 1 - Bug] GREEN iteration.** The first GREEN run was 60/65: the record-side route check also applied to the
   extra ask's option 2. Restricted to rows (n != 13); second GREEN run 65/65. No plant or expected value changed.
4. **Errata in the packet:** porcelain 267 (planner, plan Fixed values) vs N0 266 measured; the P86-01 clause correction
   (ae4d23aadd vs 8e340fca6e); 86-RESEARCH.md `:316-328` vs the measured `:316` opening line and `:317-329` rows.
5. The `--rev` self-test leg uses the negative form (a missing blob at 8e340fca6e, an option-shaped rev), since no
   Phase 86 sitting record exists yet; a positive `--rev` case needs a committed record.

## Known Stubs

None.

## Next

The orchestrator review step (`/gsd-code-review 86 --files` SIT86 and the packet, to `86-REVIEW-SIT.md`) precedes any
question; then 86-02, the sitting, is the orchestrator's.

## Self-Check: PASSED

- FOUND: 86-SITTING-PACKET.md, 86-SITTING-CHECK.py.txt (in C86-K 00eb90f32d)
- FOUND: commit 00eb90f32d on HEAD's history
