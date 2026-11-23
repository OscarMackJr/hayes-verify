---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
plan: 04
subsystem: EMS 2.0.3 wiring / builder purity gate
tags: [wbld-01, sc4, r62-01]
requires: [62-03]
provides: [tests/test_ems_v2_run_records_purity.py]
affects: [62-05, Phase 63 install of the staged bytes]
key-files:
  created:
    - tests/test_ems_v2_run_records_purity.py
  modified:
    - tests/suite_shards.json
requirements-completed: []
duration: ~25 min (P1 alone 11 min)
completed: 2026-11-23
---

Dispatch rule: .planning/v6.5-DISPATCH-RULE.md

# Phase 62 Plan 04: EMS 2.0.3 run records builder purity gate Summary

**A committed, collected purity gate proves `src/hayes_verify/ems_v2_run_records.py` pure bytes-in: its import
closure is within the reader allowlist plus `hayes_verify`, with exactly one first-party target
(`hayes_verify.ems_v2_decision_reader`); it names no environment, process or network access; it passes the seven
crash-matrix sweep helpers; and its hygiene holds over eleven kinds. Every check has a planted-violator leg, and blinding
any one check in memory turns its leg red (25 of 25 cases).**

`requirements-completed: []` -- ticks are written by hand by the orchestrator (62-01 § Common).

## Identifiers

- P0: `a49979cc621ade33c599c12b5ef26377111f53be`
- PLAN_BASE: `3ddd6e40d9e07a474d240362328e3bd59d11746b`
- C62-B (upstream): `adcb1c1c74f5e83de681f93c14de58745d98d660`
- C62-P: `d7470407514a95726f5c45b862a47d433567eb55`
  `test(62-04): ems_v2_run_records purity gate -- import allowlist, environment names, crash-matrix sweeps, hygiene, each load-bearing; R62-01 shard row (WBLD-01 SC4)`

`git show --name-status --format= C62-P`:

```
M	tests/suite_shards.json
A	tests/test_ems_v2_run_records_purity.py
```

## Byte figures (asserted, never adjusted)

| File | Pre sha256 | Post sha256 | Post length |
|------|-----------|-------------|-------------|
| `tests/suite_shards.json` | `bf5ab4fb2c7daaf4979feeda2ab75c53aec1e96eae7d99b6276e17e86655ddf2` | `e3fe58a6c18a242da390521da7ae3da1278b5cb9006833ea97b97273740134c7` | 16235 |
| `tests/test_ems_v2_run_records_purity.py` | (new) | `7d98f3024fc8a55531fb2722eb414f7a6f4a51c50fa940b21e93a5fdafde7f63` | 11744 |

`$SCRATCH/62-04-insert-row.py` printed `R62-01 written 16235 e3fe58a6c18a242da390521da7ae3da1278b5cb9006833ea97b97273740134c7 index 44`
(asserted: pre sha256, 59 sorted entries, neighbours `tests/test_ems_v2_run_records.py` /
`tests/test_ems_v2_target_classification.py`, not the end of shard-3, one added line). numstat `1 0`.

## The gate (nine tests)

- `test_the_builder_import_closure_is_allowlisted`: `builder_allowlist_problems == []`; own first-party targets equal
  `{"hayes_verify.ems_v2_decision_reader"}`; closure has no dynamic/IO call site.
- `test_the_builder_import_allowlist_is_load_bearing` (tmp_path): the reader's 8 `PLANTED_IMPORTS` each give exactly one
  problem of their pattern; `import hayes_verify.run_service_chain` gives a `first-party:` problem naming it; the same
  plant importing `hayes_verify.ems_v2_decision_reader` gives none; `import json` gives none.
- `test_the_builder_names_no_environment_process_or_network_access` / `..._environment_name_check_is_load_bearing`.
- `test_the_builder_passes_the_crash_matrix_sweeps` / `test_the_builder_sweeps_see_a_planted_violator`.
- `test_the_builder_hygiene_holds` / `test_the_builder_hygiene_check_is_load_bearing` (token, symbol, hex, ascii, cr,
  tab, length, bypass, docstring, seam, exit -- each variant exactly one problem of its kind).
- `test_the_module_never_bypasses_a_check` (self-scan of this file's bytes, as in the reader gate).

Helpers are reused by module import (`import test_aa4_launcher_purity as purity`,
`import test_ems_v2_decision_reader_purity as rp`), never copied.

## Load-bearing evidence (in memory only)

`$SCRATCH/62-04-check-evidence.py` (run with `./.venv/Scripts/python.exe -B`, exit 0). Part 1 is what each check reports
for each planted violator; Part 2 blinds one check at a time with `pytest.MonkeyPatch.context()` and runs its leg (must
fail with AssertionError), then restored (must pass). Verbatim:

```
== Part 1: planted violators ==
allowlist plant toplevel_socket: 1 problem(s) kinds=['disallowed imports']
allowlist plant function_local_os: 1 problem(s) kinds=['disallowed imports']
allowlist plant from_os_environ: 1 problem(s) kinds=['disallowed imports']
allowlist plant process_module: 1 problem(s) kinds=['disallowed imports']
allowlist plant urllib_request: 1 problem(s) kinds=['disallowed imports']
allowlist plant importlib: 1 problem(s) kinds=['disallowed imports']
allowlist plant dunder_import: 1 problem(s) kinds=['dynamic/IO call sites']
allowlist plant open_call: 1 problem(s) kinds=['dynamic/IO call sites']
allowlist plant first_party_chain: 2 problem(s) kinds=['disallowed imports', 'first-party']
    first-party: ['hayes_verify.run_service_chain']
allowlist plant reader: 0 problem(s) kinds=[]
allowlist plant clean: 0 problem(s) kinds=[]
environment plant 'import pathlib\nE = pathlib.os.environ\n': ['attribute:environ:2']
environment plant 'from os import getenv\n': ['alias:getenv:1']
environment plant 'x = "Popen"\n': ['string:Popen:1']
environment plant 'import json\nX = json.dumps([])\n': []
sweep plant dynamic_name_access: own=True also=[]
sweep plant builtins_reach: own=True also=['resolution_reach']
sweep plant resolution_reach: own=True also=[]
sweep plant entry_rebinding: own=True also=['entry_reach']
sweep plant entry_reach: own=True also=[]
sweep plant frame_introspection: own=True also=[]
sweep plant seal_references: own=True also=[]
sweep plant first_refusal: own=True also=[]
builder hygiene: []
builder allowlist: []
builder first-party targets: ['hayes_verify.ems_v2_decision_reader']
== Part 2: blind one check, run its leg, restore ==
check test_ems_v2_run_records_purity._disallowed_problems | allowlist leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._dynamic_problems | allowlist leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._first_party_problems | allowlist leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity.first_party_targets | allowlist leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity.first_party_targets | closure gate | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_decision_reader_purity.environment_reach | environment leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_run_service_crash_matrix._dynamic_name_access | sweep leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_run_service_crash_matrix._builtins_reach | sweep leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_run_service_crash_matrix._resolution_reach | sweep leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_run_service_crash_matrix._entry_rebinding | sweep leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_run_service_crash_matrix._frame_introspection | sweep leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_run_service_crash_matrix._entry_reach | sweep leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_run_service_crash_matrix._seal_references | sweep leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_decision_reader_purity.sweep_findings | sweep leg (first_refusal) | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._token_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._symbol_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._hex_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._ascii_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._cr_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._tab_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._length_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._bypass_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._docstring_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._seam_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
check test_ems_v2_run_records_purity._exit_problems | hygiene leg | blinded: FAILED (AssertionError) | restored: PASSED | OK
CASES 25
CHECK_EVIDENCE_BAD 0
```

No RED was an ImportError or a missing name: every blinded failure is an AssertionError from the leg itself. The
`first_party_chain` plant yields two problems (the followed `run_service_chain` closure adds `disallowed imports`); the
plan permits accompaniment and the leg asserts the one `first-party:` problem. `test_the_module_never_bypasses_a_check`
is a self-scan with no planted leg, the same shape as the reader gate's test of that name.

## Runs (pytest's own summary lines)

- Quick (Task 1, `-rA`): `9 passed in 1.16s`; all nine named tests `PASSED`; `ruff check` on the file: `All checks passed!`;
  Task 1 one-liner printed `TASK1_OK`.
- Step 2 (before C62-P): purity + shard partition + shard completeness -> `24 passed in 16.10s`, exit 0.
- After C62-P: `tests/test_lint_line_length_regression.py` -> `8 passed in 2.69s`, exit 0.
- POST_BUILDER P1 (run B's 19 files + the five 62-01 § Common files), pcount 0, 15:30:13Z-15:41:07Z:
  `PYTEST_EXIT=0`, `545 passed in 653.26s (0:10:53)`
- POST_BUILDER P2 (`tests/test_run_service_crash_matrix.py -k "tracked_src or swept_src"`), pcount 0,
  15:41:19Z-15:41:24Z: `PYTEST_EXIT=0`, `11 passed, 685 deselected in 4.59s`

`$SCRATCH/62-04-post-compare.py` (keys each node on its full node id; FAILED/ERROR messages stripped after the id)
output:

```
BASELINE nodes=3373
P1 PYTEST_EXIT=0 nodes=545 outcome_lines=545 final: 545 passed in 653.26s (0:10:53)
P2 PYTEST_EXIT=0 nodes=11 outcome_lines=11 final: 11 passed, 685 deselected in 4.59s
ABSENT_COUNT 0
NEW_RED_COUNT 0
CHANGED_COUNT 0
```

With full-node-id keys P1 has 545 distinct nodes for 545 PASSED lines (62-03's first-token compare collapsed them to
539). Every node is present in the baseline. No FAILED or ERROR line exists in either run; none of the three R62-B1
baseline reds is in P1 or P2.

## Dispatch check

`./.venv/Scripts/python.exe -B $PH/62-DISPATCH-CHECK.py.txt --end d7470407514a95726f5c45b862a47d433567eb55` (exit 0):

```
PLANS 5
PROBLEMS 0
```

`git diff --name-only PLAN_BASE HEAD -- src docs schemas scripts` prints nothing. `git status --porcelain | wc -l`: 268.

## Deviations from Plan

1. **Per-kind check functions.** `builder_allowlist_problems` and `builder_hygiene_problems` collect their problems from
   one module-level function per kind (`_disallowed_problems`, `_dynamic_problems`, `_first_party_problems`;
   `_token_problems` .. `_exit_problems`), so each check can be blinded alone in memory for the evidence above.
   Behaviour, kinds and order are the plan's.
2. **Relative imports.** `first_party_targets` records a relative `from . import x` as a first-party target
   (`relative:<level>:<module>`), which the allowlist then refuses. The builder has none; this only closes a path the
   plan's definition did not name.
3. **`EXIT_` split.** The exit check's prefix is held as `"EX" + "IT_"` in the test file, like `SEAM_TOKENS`, so the
   file's own text names no `EXIT_` constant.

## Denied commands

None.

## Findings for the developer

None. No `NEW_RED` line; no purity check failed on the real builder.

## Known Stubs

None.

## Self-Check: PASSED

- `tests/test_ems_v2_run_records_purity.py` exists in C62-P; `tests/suite_shards.json` at the pre-registered post sha256.
- Commit `d7470407514a95726f5c45b862a47d433567eb55` present in `git rev-list HEAD`.
