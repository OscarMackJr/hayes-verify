---
phase: 80-disposition-sitting-record-only-retirement
plan: 03
subsystem: planning-records
tags: [clrec, cldisp, debt-record, routing]
requires: [80-01, 80-02]
provides: [".planning/v7.1-RECORD-DEBT-RULINGS.md (C80-D)", "$SP/80-03-routes.txt (ROUTE and PIN lines for Task 3)"]
affects: [".planning/ROADMAP.md (Task 3, orchestrator)", ".planning/REQUIREMENTS.md (Task 3, orchestrator)"]
requirements: [CLREC-01, CLDISP-01, CLDISP-02]
key-files:
  created: [.planning/v7.1-RECORD-DEBT-RULINGS.md]
  modified: []
decisions: []
metrics:
  completed: 2026-12-09
  tasks_executor: 2 of 3 (Task 3 is the orchestrator's checkpoint)
---

# Phase 80 Plan 03: Debt record and sitting-record check Summary

The committed sitting record checks clean (ROWS 32, ASKS 8, PROBLEMS 0) and yields 4 ROUTE lines
(all Phase 82) plus PIN 81; the CLREC-01 debt record is committed alone at C80-D with all ten items
RETIRED by their own rulings R80-01..R80-10 and DEBTCHECK at C80-D printing ITEMS 10, PROBLEMS 0.

## Dispatch values

- N0 266 (measured); PLAN_BASE 530f6d740a5e55c6b859e4fb20316fbae286f3ae; plan sha256
  a0054b610be6aba73bf12f4bcdee6355e3b9bf543f0cc3df652ed606228e137a (equal to the dispatch value).
- C80K b2b2398a91ca789998b0a528f133b1870ca31634; C80S 1f7073b217e1b9146e9d9cd1aed69b692939ac44.

## Task 1 -- sitting record check (read-only)

- `$SP/80-03-pre.txt`: KDIFF=0, SDIFF=0, CMP_EQUAL (scratch copy vs committed record), PHASES_DIFF=0,
  `INDEPENDENT_ROUTES 4` (from `$SP/80-03-indep.py`, last section per packet row; SECTIONS 40).
- SITCHECK `--check-record`: EXIT=0, `ROWS 32`, `ASKS 8`, `PROBLEMS 0`.
- SITCHECK `--routes`: EXIT=0, `ROUTES 4`; PIN line count 1.
- Self-tests: sitting EXIT=0 `SELF-TEST 23/23`; debt EXIT=0 `SELF-TEST 16/16`.

ROUTE and PIN lines, verbatim from `$SP/80-03-routes.txt`:

```
ROUTE P80-33 R66-C07 PHASE 82 CHECK tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set RULING R80-33
ROUTE P80-34 R66-C08 PHASE 82 CHECK tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set RULING R80-34
ROUTE P80-35 RSG-STAGE-TWO PHASE 82 CHECK tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path RULING R80-35
ROUTE P80-36 RSG-GATE PHASE 82 CHECK tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing RULING R80-36
PIN 81 RULING R80-40
BYPHASE 81 0 82 4 82.1 0
ROUTES 4
```

## Task 2 -- debt record, C80-D

- DEBTCHECK `--measure`: EXIT=0, `FIGURES 45`; FIGURE lines diff against
  `$SP/80-01-expected-figures.txt`: MEASURE_EQUAL.
- Pre-commit `--check-record`: EXIT=0, `ITEMS 10`, `PROBLEMS 0`; record bytes CR 0, LF 170, no
  non-ASCII.
- **C80D 1ef10626b7cf9196ae90030ecd74d6b98f285966** -- name-status exactly
  `A .planning/v7.1-RECORD-DEBT-RULINGS.md`; recorded in `$SP/80-01-start.txt`.
- Post-commit `--check-record` at C80-D (`$SP/80-03-debt-post.txt`): EXIT=0, `ITEMS 10`, `PROBLEMS 0`.
- Rule 9 after commit: porcelain 266 (= N0); protected-path diff EXIT=0; conftest/`__init__` count 0.
- Credential sweep (background, process check 0 first): EXIT=0, `1 passed in 4.65s`.
- States: RETIRED 10, OPEN 0 (each from its own ruling R80-01..R80-10, all selections starting
  `Accept`). Selection-line count in the record 0. V79-W1, V79-W2 and the v6.6 ZERO instants are
  disclosed in `## Disclosures` (D80-05).

## Deviations from Plan

None in substance. The record's `## Measured at` section states the parent commit (530f6d740a) as
required. The commit message was passed with `git commit -F` (dispatch instruction) and carries the
plan's subject line plus body and attribution.

## Task 3 -- orchestrator

The orchestrator performed this task in the main session; no executor was involved.

- **Route set** (`$SP/80-03-routes.txt`): ROUTE P80-33..P80-36 (R66-C07, R66-C08, RSG-STAGE-TWO, RSG-GATE), all
  phase 82; `PIN 81 RULING R80-40`; `ROUTES 4`. The only new id used is CLRS-03. The collision grep over the planned
  ids printed nothing. CLD5-05, CLDRV-03, CLRS-02, CLRS-04, CLRS-05, CLRS-06, CLREC-02 and CLDT-01 are not used,
  because no ROUTE line needs them. No Phase 82.1 was inserted.
- **Edits** (`$SP/80-03-route-edit.py`, byte-level; ROADMAP CRLF, REQUIREMENTS LF):
  - REQUIREMENTS: the R80-40 sentence under CLD5-04; a new CLRS-03 bullet with the four named nodes; a
    Traceability row; the row-coverage derivation (0 of 32 rows routed, 65 unchanged).
  - ROADMAP: the R80-40 sentence in Phase 81 SC3; a Phase 82 Goal bullet; `CLRS-03` added to `**Requirements**`;
    Phase 82 SC4.
  - The first run of the script stopped at an anchor check, with no write and both sha256 values unchanged: the
    anchor text was wrong. After the anchor was corrected, the script applied cleanly.
- **Routecheck** (`$SP/80-03-routecheck.py`): RC_EXIT=0, `UNROUTED 0`, `EXTRA 0`, `INSERTED_OK`, `PIN_OK`,
  `ROUTE83 0`, `ROADMAP LF 3937 CRLF 3937 BARECR 2`, `REQ CR 0`, `OUTSIDE 0`.
- **Checkpoint.** The developer was shown the diff and the routecheck output through the orchestrator's own
  AskUserQuestion, with the options "Commit the routing (Recommended)" and "Change it first". The selection rules
  only on the edit's wording, not on any row.
  - **Selection (verbatim):** "Commit the routing (Recommended)"
  - **Free-text notes (verbatim):** none
  - **Relay path:** orchestrator AskUserQuestion, main session, no subagent
- **C80-R** `4d68946cddb89c9786e6cd8af81fea2852b8b05f`: exactly `M .planning/REQUIREMENTS.md` and
  `M .planning/ROADMAP.md`. PHASES_DIFF=0; STATE_DIFF=0.

## Self-Check: PASSED

- `.planning/v7.1-RECORD-DEBT-RULINGS.md` exists and is HEAD's only file; commit 1ef10626b7 exists.
