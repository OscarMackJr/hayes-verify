---
phase: 50-test-governance-expected-failures-nyquist
plan: 14
subsystem: test-governance
tags: [CR50-W1, CR50-W2, CR50-W3, R50-15, R50-16, R50-17, R50-18, gap-closure]
requires: [50-12, 50-13]
provides: [prior-record re-check against the live list, CRLF allowlist value-and-length pin, five debugger variants as frame sites, R50-16 node list]
affects: [scripts/suite_shard_tools.py, tests/test_suite_shard_six_tools.py, tests/test_run_service_pins.py, tests/test_run_service_crash_matrix.py]
tech-stack:
  added: []
  patterns: [in-memory disarm through monkeypatch, importlib-loaded RED legs, genuine RED against the unfixed code]
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-14-RERUN-NODES.txt
  modified:
    - scripts/suite_shard_tools.py
    - tests/test_suite_shard_six_tools.py
    - tests/test_run_service_pins.py
    - tests/test_run_service_crash_matrix.py
decisions:
  - "None by the executor. Every change is the plan's Q8 ledger under R50-15, R50-16, R50-17 and R50-18."
metrics:
  completed: 2026-11-06
  tasks: 3
  files: 5
status: complete -- all three tasks by the executor; SUMMARY not committed (the orchestrator commits it)
requirements-completed: [HTST-03]
---

# Phase 50 Plan 14: CR50-W1..W3 gap closure and the R50-16 re-measurement Summary

`measure-record`'s prior-record re-check now reads `V61_EXPECTED_FAILED_IDS` in both limbs of
"the failed ids", so a pass 1 built under a reduced live list is re-checked by pass 2.
`CRLF_WORKING_TREE_ALLOWLIST` is pinned by an independent seven-path literal and its length. The
frame sweep now treats `builtins.breakpoint()`, `import_module("pdb")`, `__import__("pdb")`,
`getattr(builtins, "breakpoint")` and `sys.breakpointhook()` as sites, and a new test shows that
rule is load-bearing. The 18-file R50-16 re-run reads 1039 passed. This summary rules on nothing.

## Baseline

- `P0` = `a7f5b8d910`, `N0` = 268, both measured at Task 1 start.
- S1 prints `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- S7: `CLAUDE.md` sha256 starts `0555b210`, and `CLAUDE.md` and `tests/demo3_run_request_draft.py`
  are both ` M`. Checked at P0 and after every task.
- Backups (S32), sha256 at backup, each equal to the P0 file:
  - `$SP/p50-14-tool.bak` `a804bdab0139c87a2963e80d65a7c6ced5da92363d31bdd863c7416cbfbb4a42`
  - `$SP/p50-14-six-tools.bak` `406cc94545a929f86f38e57562eaf9a9ca11579c39b433bb2f7f3ee02d109423`
  - `$SP/p50-14-pins.bak` `4334a717c69193dae2bdff7c1342073e04211e5040957accc2b44fb5562878dd`
  - `$SP/p50-14-crash.bak` `cde8bd5649815e4f8d05a2428454b8a52cef10803d5a68815c8a1cf6e22b5748`
  No hand revert was needed.

## Commits

| Task | Commit | Message | name-status |
|------|--------|---------|-------------|
| 1 | `29317a1491` | fix(50-14): measure-record re-checks a prior record against the live expected-failure list (CR50-W1, R50-15) | `M scripts/suite_shard_tools.py`, `M tests/test_suite_shard_six_tools.py` |
| 2A | `3ee98944ca` | test(50-14): pin the CRLF allowlist by value and length (CR50-W2, R50-15, R50-17) | `M tests/test_run_service_pins.py` |
| 2B | `10a6bd4ad3` | test(50-14): the frame sweep catches attribute and string-argument spellings of breakpoint, breakpointhook, pdb and bdb (CR50-W3, R50-15) | `M tests/test_run_service_crash_matrix.py` |
| 3 | `c2aa959cb1` | docs(50-14): R50-16 re-measurement of the changed test files, 1039 passed | `A .planning/phases/50-test-governance-expected-failures-nyquist/50-14-RERUN-NODES.txt` |

After each commit, porcelain printed `268`, and
`git diff --quiet -- pyproject.toml src schemas contracts .gitignore` printed `EXIT=0`.
`git diff --quiet HEAD -- .planning/STATE.md` printed `EXIT=0` before each commit.

## Every removed line (`git diff -U0 a7f5b8d910 HEAD`)

- `scripts/suite_shard_tools.py`: 2 removed and 2 added (W1a). The added lines are the removed
  lines with `V61_` inserted:
  ```
  -                    one["failed_ids"] == sorted(EXPECTED_FAILED_IDS)
  +                    one["failed_ids"] == sorted(V61_EXPECTED_FAILED_IDS)
  -                    and sum(row["failed"] for row in old_rows) == len(EXPECTED_FAILED_IDS)
  +                    and sum(row["failed"] for row in old_rows) == len(V61_EXPECTED_FAILED_IDS)
  ```
  The Grep tool finds no `sorted(EXPECTED_FAILED_IDS)` and no `len(EXPECTED_FAILED_IDS)` left
  in the tool.
- `tests/test_suite_shard_six_tools.py`: 0 removed, 33 added.
- `tests/test_run_service_pins.py`: 0 removed, 22 added.
- `tests/test_run_service_crash_matrix.py`: 9 removed and 56 added. 0 of the removed lines
  contains `assert`. The removed lines are the `matched =` line and P1-P3 prose:
  ```
  P1 (section comment):
  -# import of `pdb` or `bdb`, the name `breakpoint` and `traceback` as an attribute (D50-06). A
  P2 (_frame_introspection docstring, attribute and import kinds):
  -    (`TRACEBACK_ATTRIBUTE`) and the name `breakpoint` (`BREAKPOINT_NAME`); `import`, an import
  -    of `traceback` or of a listed name, and also (D50-06, R50-08) an import of a debugger module
  -    in `DEBUGGER_MODULES` (`pdb`, `bdb`) by its first dotted part;
  P2 (_frame_introspection docstring, string-argument kind):
  -    dot-separated part. String constants are read only as call arguments, so docstrings are
  -    never sites."""
  W3b:
  -    matched = listed | {FRAME_INTROSPECTION_MODULE}
  P3 (test_no_other_tracked_src_module_introspects_frames docstring):
  -    as an attribute (D50-06); a field string held in a variable is accepted by D50-06, and any
  -    other spelling stays open. Each sample gives exactly one site, and
  ```
  The P2 "import" lines were reflowed only to stay within 100 columns after the attribute-kind
  insertion. Their words are unchanged.
  The S11 pinned-prose check (`git grep -nF` on a 30-plus-character substring of each of P1-P3)
  found matches only in `tests/test_run_service_crash_matrix.py`.

## RED evidence

**W1 (genuine, against the unfixed tool)**, `$SP/r50-14-red-w1.txt` (2 s, `1 failed in 0.85s`).
The run has no ERROR line:
```
E       AssertionError: pass 2 refused a prior record built under the live list
E       assert 1 == 0
tests\test_suite_shard_six_tools.py:1372: AssertionError
REFUSED the prior run does not re-check: the failed ids
FAILED tests/test_suite_shard_six_tools.py::test_measure_record_rechecks_a_prior_record_under_a_reduced_live_list
```

**W3 (genuine, before W3a/W3b)**, `$SP/r50-14-red-w3.txt` (2 s, `1 failed in 1.08s`). The run has
no ERROR line:
```
E           AssertionError: builtins.breakpoint()
E           assert [] == [('<module>',....breakpoint')]
E             Right contains one more item: ('<module>', 'attribute', 'builtins.breakpoint')
FAILED tests/test_run_service_crash_matrix.py::test_the_debugger_variant_spellings_are_sites
```

**Pins, in memory (S18)**, `$SP/p50-14-red-pins.py`. It loads the edited pins file by
`spec_from_file_location` as `p50_14_pins`, with `tests` and `src` on `sys.path`. Each leg
rebinds `CRLF_WORKING_TREE_ALLOWLIST` on the module object, calls
`test_the_crlf_allowlist_is_the_seven_measured_paths` (expecting `AssertionError`), restores the
name and calls the test again (expecting a pass). The two legs are:
- `widen`: the seven plus `src/hayes_verify/run_service_entry.py`, sorted;
- `drop`: the seven without `src/hayes_verify/aa4_live_runtime.py`.

Output (unpiped, `EXIT=0`):
```
LEG widen len=8 disarmed -> AssertionError AssertionError(); restored -> PASSED
LEG drop len=6 disarmed -> AssertionError AssertionError(); restored -> PASSED
PINS LEGS 2/2
```

**Crash matrix, in memory (S18)**, `$SP/p50-14-red-crash.py`. It loads the edited crash matrix
by spec as `p50_14_crash`, registered in `sys.modules`. Each leg rebinds names on the module
object, calls the test, checks that `str(AssertionError)` equals the expected message, restores
the names, and calls the test again. The `cleared` leg runs
`test_the_debugger_variant_rules_are_load_bearing` with a `pytest.MonkeyPatch()` that is undone
in `finally`. Output (unpiped, `EXIT=0`):
```
LEG hook ['BREAKPOINT_HOOK_NAME'] disarmed -> AssertionError 'sys.breakpointhook()' (expected 'sys.breakpointhook()'); restored -> PASSED
LEG modules ['DEBUGGER_MODULES'] disarmed -> AssertionError 'importlib.import_module("pdb").set_trace()' (expected 'importlib.import_module("pdb").set_trace()'); restored -> PASSED
LEG breakpoint ['BREAKPOINT_NAME'] disarmed -> AssertionError 'builtins.breakpoint()' (expected 'builtins.breakpoint()'); restored -> PASSED
LEG cleared ['BREAKPOINT_HOOK_NAME', 'BREAKPOINT_NAME', 'DEBUGGER_MODULES'] disarmed -> AssertionError 'builtins.breakpoint()' (expected 'builtins.breakpoint()'); restored -> PASSED
CRASH LEGS 4/4
```
No tracked test was disarmed on disk.

## Runs (all background, one at a time, `ps -W` count 0 before each launch)

| Output | Files | Final summary line | Seconds |
|--------|-------|--------------------|---------|
| `$SP/r50-14-red-w1.txt` | W1b node | `1 failed in 0.85s` (the RED) | 2 |
| `$SP/r50-14-t1.txt` | six_tools + 7 tool readers | `132 passed in 158.46s (0:02:38)` | 159 |
| `$SP/r50-14-t1-len.txt` | line-length gate | `8 passed in 3.36s` | 4 |
| `$SP/r50-14-t2a.txt` | pins + retained_gates | `23 passed in 29.35s` | 31 |
| `$SP/r50-14-red-w3.txt` | W3c spellings node | `1 failed in 1.08s` (the RED) | 2 |
| `$SP/r50-14-t2b.txt` | crash matrix | `696 passed in 270.73s (0:04:30)` | 272 |
| `$SP/r50-14-t2-len.txt` | line-length gate | `8 passed in 2.88s` | 3 |
| `$SP/r50-14-rerun.txt` | the 18 R50-16 files | `1039 passed in 495.71s (0:08:15)` | 496 |

`$SP/r50-14-t1.txt` has PASSED lines for W1b,
`test_the_measure_record_command_refuses_a_prior_record_forged_in_one_limb`,
`test_the_v61_expected_ids_are_the_thirteen_kept_in_order` and
`test_the_measure_record_command_builds_a_canonical_record_from_the_outputs`.

`$SP/r50-14-t2b.txt` has PASSED lines for both W3c tests,
`test_the_widened_frame_rules_are_load_bearing`,
`test_no_other_tracked_src_module_introspects_frames`,
`test_every_swept_src_file_matches_its_head_blob` and
`test_the_head_blob_allowlist_is_load_bearing`.

Every figure equals the pre-registered one. The full D50-15 gate was not run (R50-16).

## R50-16 node list

`$SP/p50-14-nodes.py` exited 0 with `STATUS {'PASSED': 1039}`, `EXTRA FILES []` and
`NODES OK`. Its per-file PASSED counts, each equal to the registered figure:

| File | PASSED |
|------|--------|
| store_gates | 109 |
| entry_gates | 19 |
| recovery_gates | 7 |
| terminal_gates | 8 |
| pins | 9 |
| retained_gates | 14 |
| crash_matrix | 696 |
| six_tools | 38 |
| partition | 11 |
| six_measurement | 18 |
| phase45_measurement | 9 |
| demo3_debt_suite_measurement | 42 |
| signed_list | 9 |
| completeness | 4 |
| completeness_bound | 1 |
| lint_line_length_regression | 8 |
| demo1b_consumption_record | 25 |
| aa4_suite_lint | 12 |

The S15 measurement of `50-14-RERUN-NODES.txt` prints `0 1039 True`. The Grep tool finds a PASSED
line for each of the six new tests:
- `test_a_namespace_load_in_a_default_decorator_or_declared_scope_is_policed` (store_gates);
- `test_the_namespace_evaluation_scope_rule_is_load_bearing` (store_gates);
- `test_measure_record_rechecks_a_prior_record_under_a_reduced_live_list`;
- `test_the_crlf_allowlist_is_the_seven_measured_paths`;
- `test_the_debugger_variant_spellings_are_sites`;
- `test_the_debugger_variant_rules_are_load_bearing`.

It finds 0 `FAILED ` lines, 0 `ERROR ` lines, and 0 occurrences of
`test_each_crlf_allowlist_entry_is_lf_at_head_and_crlf_on_disk`.

`git diff --quiet a7f5b8d910 HEAD -- src schemas pyproject.toml .gitignore tests/suite_shards.json
tests/suite_estimates.json .planning/suite-runtime` printed `EXIT=0`.

## Floor (S13)

`[('shard-1', 8), ('shard-2', 758), ('shard-3', 751), ('shard-4', 896), ('shard-5', 806),
('shard-6', 1674)]`. Shard-2 is 758 and shard-6 is 1674, as registered. Both are under the
recorded collected counts of 1493 and 1735.

## Scope notes

* The per-entry line-ending test (W2b) was not written; R50-17 dropped it. Under R50-17, stale
  allowlist entries are carried as debt (below). The planner's `git ls-files --eol -- src`
  figures are in `50-14-PLAN.md` § Pre-registered ground truth (CR50-W2); no test depends on them.
* Some spellings stay open under T-50-106 (`accept`, R50-18). They are `from sys import
  breakpointhook`, `from builtins import breakpoint`, a debugger module or breakpoint name held
  in a variable, and every spelling the D50-06 residual already accepts. The section comment
  still says "any other spelling stays open". The three named spellings are debt lines below.
* `50-XF-KEPT-RECORD.md` holds an agent reading from 50-07 about the prior-record re-check. That
  reading is superseded by R50-15, and the file is not edited (S14). Agent reading, not a ruling.
* The `matched` set gains only the non-empty members of `(*DEBUGGER_MODULES, BREAKPOINT_NAME)`,
  not `breakpointhook` (plan-check W2). The attribute rule uses
  `breakpoints = {name for name in (BREAKPOINT_NAME, BREAKPOINT_HOOK_NAME) if name}`.

## Carried to the Phase 51 gate (R50-16)

R50-16's selected option (verbatim, `50-RULINGS-EXECUTE.md` at 1006e283e0): "Carry info; rerun changed files (Recommended)". None of the items below is fixed.

- CR50-I1 xfail/xpass reporting is tested only on reason-less lines, and its message names a non-existent "expected set" -- `scripts/suite_shard_tools.py:491-494` (`union_problems`), `tests/test_suite_shard_six_tools.py:429-443` (`test_union_check_reports_xfail_and_xpass_ids`); lines at 802509eccb
- CR50-I2 `collect-check` does not report a repeated id in the whole list; only `union-check` was given the check -- `scripts/suite_shard_tools.py:683-693` (`_cmd_collect_check`); lines at 802509eccb
- CR50-I3 the read-once test counts only `Path.read_bytes` -- `tests/test_suite_shard_six_tools.py:1445-1470` (`test_measure_record_reads_the_collect_only_file_once`); lines at 802509eccb, shifted by this plan's W1b insertion
- CR50-I4 the measurement-record default is checked by source substring -- `tests/test_suite_shard_six_tools.py:550-557` (`test_the_v61_expected_ids_are_the_thirteen_kept_in_order`); lines at 802509eccb
- CR50-I5 same-file absolute line citations in `UNDRIVEN_OUTCOMES` comments -- `tests/test_run_service_command.py:245-256` (`UNDRIVEN_OUTCOMES`); lines at 802509eccb
- R50-17 stale-entry detection for `CRLF_WORKING_TREE_ALLOWLIST` (CR50-W2): no test checks that each entry is LF at HEAD and CRLF on disk (`tests/test_run_service_pins.py`, the allowlist); selected option (verbatim): "Pin only, as R50-15 named (Recommended)"
- R50-18 `from sys import breakpointhook` (CR50-W3, `_frame_introspection`); selected option (verbatim): "Carry to Phase 51 as debt (Recommended)"
- R50-18 `from builtins import breakpoint` (CR50-W3, `_frame_introspection`); selected option (verbatim): "Carry to Phase 51 as debt (Recommended)"
- R50-18 a debugger module or breakpoint name held in a variable (CR50-W3, `_frame_introspection`); selected option (verbatim): "Carry to Phase 51 as debt (Recommended)"

## Deviations from Plan

None. The plan was executed as written, and no assertion was changed or removed. Three
disclosures:

1. Waiting for runs. The executor waited on each background run with a bounded foreground loop
   that polls the output file for its `EXIT=` line, using no `sleep`. The harness moved one of
   those loops to the background after 180 s. It was a wait loop, not a test run, and no
   second test process was started.
2. The P2 reflow, described under § Every removed line.
3. Comment wording. The pins comment quotes R50-15's selected option and R50-17's selected
   option verbatim, and quotes "a value-and-length pin" from R50-15's option text.

## Threat Flags

None. No new network endpoint, auth path, file access pattern or schema change was introduced.

## Next

The orchestrator's phase close (verification), not another plan.

## Self-Check: PASSED

- All five files are present on disk: the four modified files and `50-14-RERUN-NODES.txt`.
- All four commits, `29317a1491`, `3ee98944ca`, `10a6bd4ad3` and `c2aa959cb1`, are in
  `git log a7f5b8d910..HEAD`.
