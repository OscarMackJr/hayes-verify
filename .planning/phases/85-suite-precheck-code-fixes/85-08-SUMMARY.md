---
phase: 85-suite-precheck-code-fixes
plan: 08
subsystem: recurrence-test
tags: [CDFIX-04, IN-04, CR84G2-WR-03, CR84G2-IN-01, CR84G2-IN-02, shard-manifest, phase-gate]
requires: [85-07]
provides:
  - "tests/test_planning_record_frontmatter.py: coarse_scope_counts (case-insensitive, any depth under a phase directory), floor_counts (one coarse_verification call), substring_passed_count mutant, four new tests; T collects 15"
  - "tests/suite_shards.json: shard-1 collected 365, shard-6 collected 3685, unsharded_collected 10060"
  - "the 18-finding table below (fixing commit and named plant per finding), raw material for the Phase 86 50-row table (D85-04)"
affects: [86]
tech-stack:
  added: []
  patterns:
    - "extract-then-plant: a behaviour-preserving seam commit, then plants RED by assertion, then the fix"
    - "a test-gap finding is proven by a mutant passed through a defaulted parameter, in memory"
key-files:
  created:
    - .planning/phases/85-suite-precheck-code-fixes/85-08-SUMMARY.md
  modified:
    - tests/test_planning_record_frontmatter.py
    - tests/suite_shards.json
key-decisions:
  - "Orchestrator pick 5 (v7.2 Q8, OQ5): this plan finishes the last of the 18 findings, so it carries the completed line for CDFIX-04"
  - "CR84G2-IN-01: both floor assert lines kept byte-identical; a comment marks the duplicate; no assertion removed, no ruling needed"
requirements-completed: [CDFIX-04]
duration: 25min
completed: 2026-12-12
---

# Phase 85 Plan 08: Floor test IN-04 and CR84G2-WR-03/IN-01/IN-02, shard counts, phase gate Summary

The floor test's coarse scope count now sees lowercase and nested records. Its passed count comes from one
`coarse_verification` call and is pinned against a body-substring mutant. The module docstring no longer
credits 84-05 with the UTC judgement. The shard manifest counts are reconciled. With this plan all 18
carried findings are fixed, so CDFIX-04 is complete (orchestrator pick 5).

## Commits

| Task | Commit | Message |
|---|---|---|
| 1 (seam) | 4c32b597ed | refactor(85-08): floor_counts and coarse_scope_counts seams, no behaviour change (CDFIX-04) |
| 1 (RED) | f4e1b050c0 | test(85-08): plants for IN-04, CR84G2-WR-03, CR84G2-IN-01, CR84G2-IN-02, RED (CDFIX-04; D85-01) |
| 2 (fix) | d07c465c69 | fix(85-08): coarse scope count case-insensitive and recursive, one coarse_verification call, 84-05 docstring accurate |
| 3 (manifest) | 73b367e209 | chore(85-08): reconcile shard-1 and shard-6 collected counts after Phase 85 test additions (CDFIX-04) |

BASE `b47273185c` (`$SP/85-08-base.txt`); PHASE_BASE `a973cad7bf` (`$SP/85-08-phase-base.txt`). `$SP` = `C:/temp/v72-p85`.

## Pre-registered figures, checked (not measured first)

- At cfff7983eb, the floor test starts at :621 and its last assert is at :651. The module docstring's 84-05 paragraph is at :20-24 and says "in its own offset or in UTC"; the 84-06 paragraph is at :26-28.
- At BASE the floor test's shape is unchanged: the inline case-sensitive loop, two `coarse_verification` calls and the six comparison asserts. The docstring wording is also unchanged; only lines moved, from the 85-06/07 edits.
- T collected 11 at dispatch and 15 after this plan.
- Mutant at HEAD: judged val 1, substring count 1 (`MUTANT-HEAD judged 1 mutant 1 agrees=True`).

## Evidence (verbatim)

Seam (`$SP/85-08-seam.txt`): exit `0`, `11 passed in 28.00s`. Removed-assert count over the seam diff: `0`.

RED (`$SP/85-08-red.txt`): exit `1`, `3 failed, 12 passed in 28.18s`.

```
FAILED tests/test_planning_record_frontmatter.py::test_the_coarse_scope_count_sees_lowercase_and_nested_paths
FAILED tests/test_planning_record_frontmatter.py::test_the_floor_comparison_calls_coarse_verification_once
FAILED tests/test_planning_record_frontmatter.py::test_the_module_docstring_dates_the_utc_judgement_to_84_06
E   assert (1, 0) == (3, 1)
E   assert 2 == 1
E   AssertionError: assert 'UTC' not in '84-05 (R84-...dependently.'
```

Raw-exception grep (ImportError, NameError, AttributeError, ModuleNotFoundError, TypeError, ERROR collecting): `0`.

Mutant (`$SP/85-08-mutant.txt`, again after the fix in `$SP/85-08-mutant-after.txt`, same lines):

```
MUTANT-HEAD judged 1 mutant 1 agrees=True
MUTANT-LEG AssertionError
  first failing overlay: quoted-passed
```

Rehearsal (`$SP/85-08-rehearse-before.txt` vs `-after.txt`, the 85-06 script): `REHEARSE_SAME` (full output identical, which is stronger than the R85-E2 sets comparison); `HEAD problems 0`.

GREEN (`$SP/85-08-green.txt`): exit `0`, `15 passed in 23.55s`. ruff on T: `All checks passed!`. Removed-assert count PHASE_BASE..HEAD for T: `0`. `assert judged["val"] == passed` count `1`; `assert judged["val"] == coarse_passed` count `1`.

## Shard manifest

`$SP/85-08-collect.txt` (collect-only, exit 0): test_suite_precheck_scripts 26, test_v67_consumption_record 22, test_demo5_read_model 62, test_demo5_real_render_driver 20, test_planning_record_frontmatter 15, which are the pre-registered figures. Relative to the 85-01 manifest commit a7b5348c3c:

- shard-1 `collected` 347 -> 365 (+18)
- shard-6 `collected` 3684 -> 3685 (+1)
- `unsharded_collected` 10041 -> 10060 (+19)

`seconds` and the file lists are unchanged. Manifest gates (`$SP/85-08-manifest.txt`): exit `0`, `61 passed in 59.92s`.

## Phase gate

- Light set (`$SP/85-08-light.txt`): exit `0`, `203 passed in 198.57s (0:03:18)`.
- Heavy set (`$SP/85-08-heavy.txt`, test_run_service_crash_matrix): exit `0`, `696 passed in 868.57s (0:14:28)`. The plan estimated about 264 s; the figure is a duration, not a count, so it is not a STOP.
- Checkers (`$SP/85-08-checkers.txt`):
  - DEBT72: `SELF-TEST 30/30`; `RETIRED 4 OPEN 0`, `PROBLEMS 0`.
  - SIT84: `SELF-TEST 46/46`; `ITEMS 16`, `UNRULED 0`, `PROBLEMS 0`.
  - All four exit 0.
- Frozen (`$SP/85-08-frozen.txt`): `V71_DIFF=0`, `FROZEN_DIFF=0`, `FROZEN84=0`, run_service_ name grep `0`.
- Walk (`$SP/85-08-walk.txt`): `DANGLING 0`.
- No full suite was run.

## The 18 findings (D85-04)

| Finding | Source | Plan | Fixing commit | RED commit | Named plant |
|---|---|---|---|---|---|
| WR-01 | 84-REVIEW | 85-06 | 2cd2adc755 | c20de77528 | `inst-secondary-both-keys` in `test_r_inst_is_load_bearing[a]` |
| WR-02 | 84-REVIEW | 85-07 (R85-E1, R85-E2) | aa25804fe3 | c06cee9061 | `test_r_sum_is_load_bearing`: `sum-completed-empty`, `sum-partial-key`, `sum-status-not-complete`, `sum-legacy-requirements`, `sum-partial-word` |
| WR-03 | 84-REVIEW | 85-05 | 482c3fa490 | ffbcc3f7ab | SIT84 `WR-03 question rewritten`, `WR-03 question deleted` |
| WR-04 | 84-REVIEW | 85-05 | 482c3fa490 | ffbcc3f7ab | SIT84 `WR-04 record over a relabelled packet`, `WR-04 routes over a relabelled packet` |
| WR-05 | 84-REVIEW | 85-04 | 76a3b480e0 | f2bb0e870f | DEBT72 `WR-05 unquoted label`, `WR-05 backticked label` |
| WR-06 | 84-REVIEW | 85-04 | 76a3b480e0 | f2bb0e870f | DEBT72 `WR-06 inexact selection` |
| WR-07 | 84-REVIEW | 85-04 | 76a3b480e0 | f2bb0e870f | DEBT72 `WR-07 V71 from the HEAD tree` |
| IN-01 | 84-REVIEW | 85-06 | 2cd2adc755 | c20de77528 | `inst-impossible-date` |
| IN-02 | 84-REVIEW | 85-07 | aa25804fe3 | c06cee9061 | `test_r_inst_is_load_bearing[c]`: `cite-7-hex`, `cite-upper-hex` |
| IN-03 | 84-REVIEW | 85-05 | 482c3fa490 | ffbcc3f7ab | SIT84 `IN-03 header drift` |
| IN-04 | 84-REVIEW | 85-08 | d07c465c69 | f4e1b050c0 | `test_the_coarse_scope_count_sees_lowercase_and_nested_paths` |
| IN-05 | 84-REVIEW | 85-04 (DEBT72 half), 85-05 (SIT84 half) | 76a3b480e0, 482c3fa490 | f2bb0e870f, ffbcc3f7ab | DEBT72 `IN-05 --rev reads committed blobs`; SIT84 `IN-05 --rev reads committed blobs` |
| CR84G-IN-01 | 84-REVIEW-GAPS | 85-06 | 2cd2adc755 | c20de77528 | `test_placeholder_suffixes_are_subsumed_by_is_midnight` |
| CR84G2-WR-01 | 84-REVIEW-GAPS-2 | 85-06 | 2cd2adc755 | c20de77528 | `inst-overflow-own-midnight`; quiet controls `quiet-0001-03h`, `quiet-9999-23h` |
| CR84G2-WR-02 | 84-REVIEW-GAPS-2 | 85-06 | 2cd2adc755 (pin in c20de77528) | c20de77528 | `inst-midnight-own-offset` plus the mutant leg `functools.partial(rule_inst_a, midnight=utc_only)` |
| CR84G2-WR-03 | 84-REVIEW-GAPS-2 | 85-08 | d07c465c69 (seam 4c32b597ed) | f4e1b050c0 | `test_the_floor_val_count_follows_the_frontmatter`; mutant `substring_passed_count` (`$SP/85-08-mutant.txt`) |
| CR84G2-IN-01 | 84-REVIEW-GAPS-2 | 85-08 | d07c465c69 | f4e1b050c0 | `test_the_floor_comparison_calls_coarse_verification_once` (RED `2 == 1`) |
| CR84G2-IN-02 | 84-REVIEW-GAPS-2 | 85-08 | d07c465c69 | f4e1b050c0 | `test_the_module_docstring_dates_the_utc_judgement_to_84_06` |

## Deviations from Plan

1. **Signature addition.** `coarse_scope_counts(paths, floor=FIRST_CHECKED_PHASE)` takes a defaulted `floor`, which `floor_counts` passes through. The plan's predicate hard-coded `>= 84`. At HEAD the behaviour is identical, because the default is 84. At PINNED/79 the count then follows the floor; the new WR-03 test compares only val, so the difference does not touch it. A `PassedCounter` type alias was added, and `Any` and `Iterable` were imported.
2. **Extra line in the mutant output.** The mutant script prints a detail line, `first failing overlay: quoted-passed`, after `MUTANT-LEG AssertionError`. The two acceptance lines are exact.
3. **FAILED line suffix (known host behaviour).** On this host pytest's `FAILED <node>` lines have no ` - AssertionError` suffix. The `E   ` assertion lines above and the raw-exception grep `0` are the evidence instead.

No STOP was hit. No assertion line was removed, merged or rewritten.

## Known Stubs

None.

## Self-Check: PASSED

- Commits found: 4c32b597ed, f4e1b050c0, d07c465c69, 73b367e209.
- Files present: T, tests/suite_shards.json, this SUMMARY.
