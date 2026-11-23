---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
plan: 05
subsystem: governance / WREG-01 phase end
tags: [wreg-01, phase-end, d62-05, orchestrator-run]
requires: [62-02, 62-03, 62-04]
provides: [62-WREG-COMPARE.py.txt, 62-WREG-PHASE-END-RUN.txt, 62-WREG-RESULT.md, 62-WREG-RULINGS.md]
affects: [62-06 gap plan (R62-S1)]
key-files:
  created:
    - .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-COMPARE.py.txt
    - .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-PHASE-END-RUN.txt
    - .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-RESULT.md
    - .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-RULINGS.md
  modified: []
requirements-completed: []
completed: 2026-11-23
---

Dispatch rule: .planning/v6.5-DISPATCH-RULE.md (orchestrator-run; no executor dispatched)

# Phase 62 Plan 05: WREG-01 phase end Summary

**Phase-end runs A, B, C, N at EV62-K compared node by node with the EV62-B baseline: `CHANGES 0`, run N 22 passed,
no finding; WREG-01 git-level, D62-03 and the dispatch check (`PROBLEMS 0`) hold. The dispatch check's self-test
printed `SELF-TEST 87/89` (a tree-dependent fixture defect); the developer ruled R62-S1 "Gap plan 62-06
(Recommended)", closed in plan 62-06.**

`requirements-completed: []` -- WREG-01 is verified in Phase 64.

## Identifiers

- PLAN_BASE: `597a663a5f07f562ef4dac8012d6dd668067eca4`
- EV62-K (comparison, committed alone before any phase-end run): `dd26afd7b74110318d49393821b1a1a813b3aab8`
- EV62-E (phase-end record + result): `a286042bd98994138aea420c22ec9f52307e50fb`
- EV62-Q (rulings record): `c5b3102bae269ebe36588fd6e22e330bbf224d30`
- Pinned baseline sha256: `2706dbe6a91a8d681b82aaa6730015c7581c808bda4b868e553b0e1396c9fe8d`

## Task 1 -- the pinned comparison

Copied from 59-EREG-COMPARE.py.txt by `62-05-copy-compare.py` (scratch): `PHASE59_PIN` -> `PHASE62_PIN` (5
occurrences, 1 in the pin block), the pin values `{"runs": ("A", "B", "C"), "uncompared": ("N",), "baseline_sha256":
"2706dbe6..."}`, the two comment lines, one docstring paragraph. The docstring's older sentence "pinned to the Phase 59
run set ... runs A B, uncompared C" and the parse_cli docstring "the defaults are the Phase 59 values" were left as
copied, because the plan permits no other change; the pin itself is the Phase 62 one.
`--self-test`: `COVERAGE OK sub-rules=21 mutated=21 unreachable=0`, `SELF-TEST 29/29`. Identical inputs: exit 1,
`FORMAT the baseline and phase-end records are identical [FORMAT.identical]`. Line-1-altered scratch copy: exit 0,
`CHANGES 0`. `TASK1_OK`.

## Task 2 -- runs (each launched alone, process count 0, background, unpiped)

| Run | window_utc | exit | final | kernel_power_506_507 |
|-----|------------|------|-------|----------------------|
| A | 2026-11-23T15:44:27Z 2026-11-23T15:54:02Z | `PYTEST_EXIT=0` | `1797 passed in 574.44s (0:09:34)` | `2026-11-23T15:46:43Z Id=506` |
| B | 2026-11-23T15:54:22Z 2026-11-23T16:04:42Z | `PYTEST_EXIT=0` | `425 passed in 619.40s (0:10:19)` | `2026-11-23T15:55:46Z Id=507` |
| C | 2026-11-23T16:05:02Z 2026-11-23T16:35:53Z | `PYTEST_EXIT=1` | `3 failed, 1148 passed in 1849.57s (0:30:49)` | none |
| N | 2026-11-23T16:36:11Z 2026-11-23T16:36:14Z | `PYTEST_EXIT=0` | `22 passed in 2.09s` | `2026-11-23T16:36:16Z Id=507` |

A Modern Standby entry/exit pair (506 during A, 507 during B) occurred; both runs completed with the baseline counts.
Run N's 507 is two seconds after its end (the read is from the start onward). Run C's three FAILED nodes are the
three red-at-baseline nodes accepted by R62-B1. `TASK2_OK`.

## Task 3 -- comparison and git-level evidence (verbatim in 62-WREG-RESULT.md)

```
UNCOMPARED N PASSED=22
RUNS A B C
CHANGES 0
```

- A/B/C `# command:` lines equal the baseline's byte for byte.
- WREG-01: `git diff --quiet BASE HEAD -- <WREG_PINNED>` exit 0, working-tree form exit 0; 9 `tests/test_run_service_pins.py` nodes, all PASSED.
- D62-03: untouched set diff-quiet against BASE (exit 0).
- R62-02 node PASSED at baseline and at phase end.
- Tree outside `.planning/` since BASE: exactly A docs/ems_v2/ems_v2_run_records_2_0_3.json, A src/hayes_verify/ems_v2_run_records.py, A tests/test_ems_v2_run_records.py, A tests/test_ems_v2_run_records_purity.py, M tests/suite_shards.json, M tests/test_ems_v2_decision_reader_purity.py.
- Dispatch check `--end HEAD` and `--end EV62-E`: `PLANS 5`, `PROBLEMS 0`.
- Dispatch check `--self-test` (any end): `SELF-TEST 87/89`, exit 1 -- s88 `armed sids ['D9.at_add', 'D9.at_add'], expected ['D9.at_add']`, s89 likewise for D9.at_mod. Cause: the two mutations append an `A`/`M` line for paths that since 62-03/62-04 are really in the diff. Not repaired here.
- The plan's Task 3 one-liner was run with the self-test step reported instead of gated; every other step passed; snapshots equal; FINDING lines 0 = CHANGES 0 + run-N reds 0.

## Task 4 -- checkpoint

No FINDING line, so no WREG-01 question. The self-test defect was put to the developer through the orchestrator's own
AskUserQuestion (R62-S1, recorded verbatim in 62-WREG-RULINGS.md): selected "Gap plan 62-06 (Recommended)". It is
closed by plan 62-06 (`1d8d508c3e`, self-test 89/89 at HEAD and at 702cd81c61).

Checkpoint snapshot: the `git diff` sha256 is equal before and after; the `-uall` porcelain differs by exactly one line,
`?? .../62-06-PLAN.md`, which the orchestrator wrote after the ruling and before EV62-Q (committed at 1d8d508c3e). It
is disclosed here rather than asked as a separate STOP; no other path changed.

## Deviations

- Git Bash crashed at start-up (exit 5) several times; commands were re-issued. Process counts before runs B, C and N
  and every Kernel-Power read used PowerShell (`Get-CimInstance Win32_Process`, `Get-WinEvent`).
- The 62-03 executor's own POST_BUILDER compare keyed nodes on the first space-free token (collapsed parametrized ids,
  539 keys for 545 lines; no FAILED lines, so nothing hidden). 62-04 and this plan key full node ids; the committed
  comparison flags any duplicate node as FORMAT.dupnode.

## Self-Check: PASSED
