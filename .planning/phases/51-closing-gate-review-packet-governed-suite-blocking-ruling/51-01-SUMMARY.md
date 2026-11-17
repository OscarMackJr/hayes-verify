---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 01
subsystem: test-governance (run-service store AST gate)
tags: [HTST-04, D51-01, D51-02, R51-01, rule-c, allowlist]
requires: []
provides:
  - namespace_allowlist_problems (scope-free rule-(c) allowlist for the store module)
  - STORE_NAMESPACE_SHAPES (ten-row pin of the store's namespace sites)
  - NAMESPACE_ALLOWLIST_PLANTS (33 family plants, families 1-5 selected by label)
  - four new tests in tests/test_run_service_store_gates.py
  - 51-RED-OBSERVATIONS.md (phase ledger)
affects: [51-02, 51-08]
tech-stack:
  added: []
  patterns: [additive allowlist beside a denylist, in-memory monkeypatch disarm legs]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
  modified:
    - tests/test_run_service_store_gates.py
decisions:
  - "Key-pin leg uses a new called-subscript plant NAMESPACE_KEY_PIN_PLANT (research 1.6), because the plan-named selfkey_in_binder_os_key text stays non-empty with the key set widened (measured)"
metrics:
  duration: about 25 min
  completed: 2026-11-07
  tasks: 2
  files: 2
requirements-completed: [HTST-04]
---

# Phase 51 Plan 01: Rule-(c) namespace allowlist beside the denylist Summary

A scope-free allowlist, `namespace_allowlist_problems`, now sits beside the denylist in
`tests/test_run_service_store_gates.py`. It allows exactly the store's ten `globals()` sites
(pinned in `STORE_NAMESPACE_SHAPES`) and refuses all 33 plants of the six escape families,
including the R50-27 self-key family that P0 and the denylist both passed. A new rule, R1b, refuses
`builtins.globals()` and `sys.modules[...].__dict__`.

- P0: `2fba8776f0`. N0: `268` (pre-registered 268, reproduced).
- Commit: `3e187430b5` `test(51-01): rule-(c) namespace allowlist beside the denylist, 33 family
  plants, R1b (D51-01, R51-01, HTST-04)` (exactly `M tests/test_run_service_store_gates.py` and
  `A .../51-RED-OBSERVATIONS.md`).

## RED (Task 1, stub returning `([], [])`)

- Four new node ids: `4 failed in 0.59s`. Each test failed on its own problem-list or inventory
  assertion; there was no ImportError and no collection error.
- Per plant: all 47 `EMPTY` (33 family, 2 attribute, 12 extra-shape), recorded verbatim in the
  ledger.

## GREEN (Task 2)

- Four node ids: `4 passed in 0.52s`; whole file: `113 passed in 2.50s` (109 + 4).
- ruff (that one file only): `All checks passed!`. `tests/test_lint_line_length_regression.py`:
  `8 passed in 2.61s` before the commit and `8 passed in 2.60s` after it.
- Floor probe: `shard-6 recorded 1735 floor 1678 margin 57`, `['shard-6']`.
- Byte-prefix check (P0 against HEAD): `True 0`; lines removed in the diff: `0`; callers of the
  allowlist at or above line 2495: `0`; `src/hayes_verify/run_service_store.py`, `src` and
  `scripts` are unchanged since P0 (`EXIT=0`).
- Per-plant problem counts reproduce research 1.4(c) and 1.4(d) exactly: 3 each for families 1-5;
  2, 2, 2, 2, 3, 1, 1 for the self-key family; 1, 3, 3, 3, 3, 3, 1, 1, 1 for the nine probe
  extras.

R51-01: the denylist `namespace_binding_problems`, `record_mutation_problems` and R50-25's accepted
false positive (R5-IN42-02) are unchanged. The allowlist is called only from the appended block.
HTST-04 is not ticked here (D51-03).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug in the plan's test design] Key-pin leg plant**
- **Found during:** Task 1, before writing the leg.
- **Issue:** The plan says widening `STORE_LITERAL_KEYS` by `"os"` makes the probe's
  `selfkey_in_binder_os_key` text return `[]`. I measured it in memory against the research
  prototype (scratch script `p51-01-keyleg.py`): with the wider key set it still returns
  `['namespace name used outside the allowlisted shapes: namespace']`. Its `namespace["os"]` is not
  called, so R3 refuses it whatever the key set holds. Research 1.6 already flagged this.
- **Fix:** I added `NAMESPACE_KEY_PIN_PLANT`, the called form `namespace["os"]()` inside
  `_first_refusal`. It gives one problem when armed and `[]` with the wider key set. The self-key
  plant stays byte for byte in family 6. No existing assertion, constant or test is involved.
- **Commit:** `3e187430b5`. Also disclosed in the ledger.

**2. [Convention] Plant texts and fragments**
- The nine EXTRA texts are stored without their leading `import os` line, because the test
  prepends `_IMPORT_OS_LINE` to every plant. The two attribute plants spell their import as
  `"im" + "port ..."`, and `with_target` uses `_OPEN`. Both follow the file's rule that planted
  texts are built from fragments. A byte check (`p51-01-bytes.py`) confirmed that every text
  equals the probe text once that change is accounted for, and that the SELF_KEY texts are
  identical in value and order.

## Known Stubs

None. The Task 1 stub was replaced in Task 2.

## Porcelain

At return: 269 = N0 + 1 (this SUMMARY.md, uncommitted, as the dispatch states).

## Self-Check: PASSED

- FOUND: tests/test_run_service_store_gates.py (contains `def namespace_allowlist_problems`)
- FOUND: .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
- FOUND: commit 3e187430b5
