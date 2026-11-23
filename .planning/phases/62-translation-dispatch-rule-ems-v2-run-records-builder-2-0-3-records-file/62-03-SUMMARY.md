---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
plan: 03
subsystem: EMS 2.0.3 wiring / offline run records builder
tags: [wbld-01, wrec-01, d62-01, d62-02, d62-03, d62-04, r62-01, r62-02]
requires: [62-02]
provides: [src/hayes_verify/ems_v2_run_records.py, docs/ems_v2/ems_v2_run_records_2_0_3.json]
affects: [62-04 purity gates, 62-05 comparison, Phase 63 install of the staged bytes]
key-files:
  created:
    - src/hayes_verify/ems_v2_run_records.py
    - tests/test_ems_v2_run_records.py
    - docs/ems_v2/ems_v2_run_records_2_0_3.json
  modified:
    - tests/suite_shards.json
    - tests/test_ems_v2_decision_reader_purity.py
requirements-completed: []
duration: ~75 min (P1 alone 12 min)
completed: 2026-11-23
---

Dispatch rule: .planning/v6.5-DISPATCH-RULE.md

# Phase 62 Plan 03: EMS 2.0.3 run records builder Summary

**A pure builder over the v6.4 reader's output turns the 21 approved controls' APPLICABLE decisions into the closed
8-key records (stamp EMS_AUTHORITY, 2.0.3 triple citation, code RESOLVED_APPLICABLE), refuses the whole build on any
non-APPLICABLE selected decision, and its output is committed as the staged file at exactly the pre-registered 15340
bytes / sha256 `f1570977...ccc6`.**

`requirements-completed: []` -- ticks are written by hand by the orchestrator (62-01 § Common).

## Identifiers

- P0: `a49979cc621ade33c599c12b5ef26377111f53be`
- PLAN_BASE: `702cd81c6113c2155dc798a30f0dffcb9f982898`
- EV62-B: `22583c655c902958531e072b019cfea02a898823` (strict ancestor of C62-B: `git rev-list HEAD | grep -cx` printed 1)
- C62-B: `adcb1c1c74f5e83de681f93c14de58745d98d660`
  `feat(62-03): ems_v2_run_records builder, staged 2.0.3 records, tests; R62-01 shard row; R62-02 not-wired gate widening (WBLD-01, WREC-01)`

`git show --name-status --format= C62-B`:

```
A	docs/ems_v2/ems_v2_run_records_2_0_3.json
A	src/hayes_verify/ems_v2_run_records.py
M	tests/suite_shards.json
M	tests/test_ems_v2_decision_reader_purity.py
A	tests/test_ems_v2_run_records.py
```

## Byte figures (asserted, never adjusted)

| File | Pre sha256 | Post sha256 | Post length |
|------|-----------|-------------|-------------|
| `docs/ems_v2/ems_v2_run_records_2_0_3.json` | (new) | `f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6` | 15340 |
| `tests/test_ems_v2_decision_reader_purity.py` | `d594dff7dc3a516f45e85ff9c8dffaeca9d9cbaa2c1c537e595f1dbda4bca149` | `9c37db40781cd26e4fb94fc5aeb3a6d637137d8db7fdb8cec8bd5e7067452c60` | 15445 |
| `tests/suite_shards.json` | `069a1a03ad94da915f2fd48546c158923152df0b18c4f82a91a3c30bf3bbfa17` | `bf5ab4fb2c7daaf4979feeda2ab75c53aec1e96eae7d99b6276e17e86655ddf2` | 16184 |

The staged file was written by `$SCRATCH/62-03-write-staged.py` (asserts `rr.__file__` resolves to this repository's
`src/hayes_verify/ems_v2_run_records.py`, T-1-28), which printed `15340 f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6`
on its first run. R62-02 replaced only line 240 (the first `    assert hits == [MOD], hits`, inside
`test_no_other_src_module_names_the_decision_reader`; numstat `1 1`); the second occurrence, inside
`test_the_not_wired_walk_is_load_bearing`, is unchanged. R62-01 inserted the one row at shard-3 index 43 (numstat `1 0`).

## Load-bearing evidence (in memory only)

The test file's own leg `test_the_non_applicable_refusal_is_load_bearing` uses `with monkeypatch.context() as patch:`.
In addition, `$SCRATCH/62-03-guard-evidence.py` blinded each guard in memory (`pytest.MonkeyPatch.context()`), ran the
named test (must FAIL), then ran it again restored (must PASS). Verbatim:

```
guard _non_applicable_problems | test_a_non_applicable_... | blinded: FAILED (Failed) | restored: PASSED | OK
guard _non_applicable_problems | test_the_non_applicable_refusal_is_lb | blinded: FAILED (Failed) | restored: PASSED | OK
guard _selection_problems | test_the_builder_refuses_the_whole_... | blinded: FAILED (AssertionError) | restored: PASSED | OK
guard _blob_problems | test_the_builder_refuses_the_whole_... | blinded: FAILED (AssertionError) | restored: PASSED | OK
guard _copied_field_problems | test_the_builder_refuses_the_whole_... | blinded: FAILED (AssertionError) | restored: PASSED | OK
guard build_records_bytes | test_the_writer_..._refuses_before_writing | blinded: FAILED (Failed) | restored: PASSED | OK
GUARD_EVIDENCE_BAD 0
```

The only pre-builder run was a collection error (`ModuleNotFoundError: No module named
'hayes_verify.ems_v2_run_records'`); it is recorded here and is not counted as RED.

## Runs (pytest's own summary lines)

- Quick (Task 1): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_run_records.py` -> `13 passed in 0.40s`
- Step 3 (before C62-B): run records + decision reader purity + shard partition -> `36 passed in 2.64s`;
  `test_no_other_src_module_names_the_decision_reader` PASSED, `test_the_not_wired_walk_is_load_bearing` PASSED
- After C62-B: `tests/test_lint_line_length_regression.py` -> `8 passed in 3.23s`
- POST_BUILDER P1 (run B's 19 files + the five 62-01 § Common files), pcount 0, 15:09:18Z-15:21:21Z:
  `PYTEST_EXIT=0`, `545 passed in 721.80s (0:12:01)`
- POST_BUILDER P2 (`tests/test_run_service_crash_matrix.py -k "tracked_src or swept_src"`), pcount 0,
  15:22:03Z-15:22:10Z: `PYTEST_EXIT=0`, `11 passed, 685 deselected in 5.50s` (collected count above 0)

`$SCRATCH/62-03-post-compare.py` output:

```
P1 PYTEST_EXIT=0 nodes=539 final: 545 passed in 721.80s (0:12:01)
P2 PYTEST_EXIT=0 nodes=11 final: 11 passed, 685 deselected in 5.50s
NEW_RED_COUNT 0
CHANGED_COUNT 0
```

(`nodes=539` against 545 PASSED lines: the compare keys a node on its first space-free token, so parametrized ids
holding a space, in `test_aa4_suite_credential_sweep.py`, collapse to one key. All 545 lines are PASSED; no FAILED or
ERROR line exists in either run.) None of the three R62-B1 baseline reds is in P1 or P2.

## Dispatch check and diff-quiet checks

`./.venv/Scripts/python.exe -B $PH/62-DISPATCH-CHECK.py.txt --end adcb1c1c74f5e83de681f93c14de58745d98d660` (exit 0):

```
PLANS 5
PROBLEMS 0
```

No `INFO D8 not yet applicable` line (D8 applicable). `git diff --quiet f46c390cc9ff... HEAD -- <D62-03 UNTOUCHED>` exit
0; `-- <WREG_PINNED>` exit 0; no new `src/hayes_verify/run_service_*.py`.

## Deviations from Plan

1. **[Rule 3 - Blocking] ruff PLR0402 on the test imports.** The plan's import form
   `import hayes_verify.demo3_fixture_run as demo3_fixture_run` failed `ruff check`; it was written as
   `from hayes_verify import demo3_fixture_run` (the same form `tests/test_run_service_applicability_pin.py` uses). Same
   module, same name; before any commit.
2. **Guards as named functions.** Besides the plan's `_non_applicable_problems`, `translate` collects its problems from
   three further module-level functions (`_selection_problems`, `_blob_problems`, `_copied_field_problems`) and a
   `COPIED_FIELDS` constant, so each guard can be blinded in memory for the evidence above. Behaviour is the plan's.

## Denied commands

- One `grep` over `62-DISPATCH-CHECK.py.txt` whose pattern held the word for the test runner was denied by
  `scripts/claude_hooks/guard.py` as a bare test-runner call; re-done with the Grep tool. Nothing ran.

## Findings for the developer

None. No `NEW_RED` line.

## Known Stubs

None.

## Self-Check: PASSED

- Files exist: the three created paths are in C62-B; the two modified paths at their pre-registered post sha256.
- Commit `adcb1c1c74f5e83de681f93c14de58745d98d660` present in `git rev-list HEAD`.
