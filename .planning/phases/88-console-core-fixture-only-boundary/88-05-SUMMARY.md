---
phase: 88-console-core-fixture-only-boundary
plan: 05
subsystem: demo6-console
tags: [RCBND-02, RCBND-04, CR88-WR-01, gap-closure]
requires:
  - "88-02: demo6_console.py _workspace_path_problem and _sandbox_problem (module-global guards), tests/test_demo6_console_workspace.py (16 tests)"
  - "88-CHECKPOINT-CLOSE.md R88-C2 (Gap plan now) and R88-C4 (WR-02..04, IN-01..04 to Phase 89)"
provides:
  - "src/hayes_verify/demo6_console.py: _resolved and _resolved_overlap; the resolved overlap check in _workspace_path_problem and in _sandbox_problem (root, sandbox, store)"
  - "tests/test_demo6_console_workspace.py: 11 new tests (27 collected), two new in-memory RED lines"
  - "tests/suite_shards.json: shard-6 1802, unsharded_collected 10206"
affects: [89]
tech-stack:
  added: []
  patterns:
    - "lexical overlap check kept; resolved check added after it, fail closed on resolution errors"
    - "alias tests assert lexical non-overlap (non-vacuity) and the pure guard before any open_workspace call"
key-files:
  created:
    - .planning/phases/88-console-core-fixture-only-boundary/88-05-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console.py
    - tests/test_demo6_console_workspace.py
    - tests/suite_shards.json
key-decisions:
  - "Path.resolve(strict=False) as the resolver, not a hand-written nearest-existing-ancestor walk (agent pick (R88-C2 not ruled), not a ruling)"
  - "_resolved_overlap fails closed: OSError, ValueError or RuntimeError from resolution returns True, so the path is refused (agent pick (R88-C2 not ruled), not a ruling)"
  - "the resolved check is placed after the lexical check and before the parent-missing check, so an alias with a missing parent reports an overlap (agent pick (R88-C2 not ruled), not a ruling)"
  - "workspace.root is added to the sandbox guard's resolved loop, reported under the unchanged _OVERLAP_DETAIL text (agent pick (R88-C2 not ruled), not a ruling)"
  - "the 11 tests and their names: test_an_alias_of_the_repository_is_refused (3), test_the_sandbox_guard_sees_an_alias_of_the_repository (6), test_an_unresolvable_workspace_path_fails_closed, test_the_resolved_overlap_check_is_load_bearing (agent pick (R88-C2 not ruled), not a ruling)"
  - "the subst drive case is not tested (T-88-78, accepted): no test changes the logon-wide drive map (agent pick (R88-C2 not ruled), not a ruling)"
requirements-completed: []
requirements-contributed: [RCBND-02, RCBND-04]
duration: 20min
completed: 2026-12-16
---

# Phase 88 Plan 05: Resolved-path workspace guard (CR88-WR-01 gap closure) Summary

The console's workspace path guard and sandbox guard now compare resolved paths as well as text. An 8.3 short name
of the repository root (`C:\temp\standars\HAYES-~1\...` on this host) and a junction at an ancestor pointing at the
repository are both refused with `CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY` by `_workspace_path_problem`, and with
`_OVERLAP_DETAIL` by `_sandbox_problem` (root, sandbox or store aliased, each on its own). A path that cannot be
resolved is refused, not admitted. The lexical `entry.paths_overlap` check is kept and runs first. Eleven tests were
committed RED by assertion with the shard row, then the fix took the file to 27 passed. Nothing was created in the
real repository.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 (RED) | caf25010c9 | test(88-05): RED alias-of-repository tests for the workspace and sandbox guards; shard-6 1802 (CR88-WR-01, R88-C2; D88-01; RCBND-02, RCBND-04) |
| 2 (fix) | de3b68c1cd | fix(88-05): workspace and sandbox guards compare resolved paths as well as text (CR88-WR-01, R88-C2; D88-01; RCBND-02) |
| SUMMARY | this commit | docs(88-05): summary |

BASE (HEAD at dispatch) = d19484ab93594be2b820fa6e416c8efa0b404216 (`C:/temp/v80-p88/88-05-base.txt`). Plan file
sha256 `8e278a8179747590851faecce4d8c59186f0382989bab52d8b666bc4182cd5ac` confirmed before Task 1.

## Rulings and decisions applied (verbatim)

- R88-C2 (88-CHECKPOINT-CLOSE.md): CR88-WR-01 (the workspace path guard compares text only). **Ruling: "Gap plan now
  (Recommended)".** A small 88-05 gap plan is to compare resolved paths and to add a test for the 8.3 short-name and
  junction bypass. Phase 88 closes after that plan.
- R88-C4: CR88-WR-02, WR-03, WR-04 and IN-01..04. **Ruling: "Carry to Phase 89 (Recommended)".** These are to be
  named in the Phase 89 context as must-consider items.
- Not ruled: Nothing about the content of the 88-05 gap plan beyond R88-C2's wording. Its planner's choices stay
  agent picks.
- D88-01 (88-CONTEXT.md): "The developer passes the workspace as an **absolute path at launch**. The core refuses each
  of these with a coded refusal: a relative or empty path; a link; any path inside the real repository."

WR-02, WR-03, WR-04 and IN-01..04 were not touched (R88-C4). The only source change is the two new helpers and the
two added checks in `_workspace_path_problem` and `_sandbox_problem`.

## Pre-registered figures, checked

| Figure | Pre-registered | Observed |
|---|---|---|
| workspace file collected before / after | 16 / 27 | 27 (`88-05-collect.txt`) |
| four demo6 files collected after | 89 | `89 tests collected` (`88-05-collect4.txt`) |
| shard-6 / unsharded | 1802 / 10206 | `shard-6 1802 10206` |
| 8.3 short form of the root | `C:\temp\standars\HAYES-~1` | `C:\temp\standars\HAYES-~1` (RED E line) |
| current guard on short / junction path | None / None (missing parent: PARENT_MISSING) | None / None / PARENT_MISSING |
| current sandbox guard on aliased workspace | `the store or the reviews directory is missing` | same, all 6 cases |
| Task 1 RED | exit 1, 11 failed, 16 passed, 0 skipped | exit 1, `11 failed, 16 passed`, 0 skipped |
| Task 2 green | 27 passed | `27 passed` |
| import lines | 13 / 13 | 13 / 13 |
| noqa count | 5 / 5 | `noqa 5 5` |
| porcelain N0 | 266 (dispatch value) | 266 at dispatch and after every commit |

No short-name case skipped.

## RED evidence (`C:/temp/v80-p88/88-05-red.txt`, exit `1`; `88-05-red-evidence.txt`)

`11 failed, 16 passed`; `^FAILED ` count 11; non-assertion FAILED count 0; forbidden-failure / skip grep 0;
`alias-dir-exists 1`; `git ls-files -d` 0. Every failure was an `AssertionError` at the pure-guard RED point:

- `test_an_alias_of_the_repository_is_refused[short_name_of_repository]`, `[junction_at_ancestor]`: `assert None ==
  'CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY'`; `[short_name_parent_missing]`: got `CONSOLE_WORKSPACE_PARENT_MISSING`.
- `test_the_sandbox_guard_sees_an_alias_of_the_repository[short_name_root|sandbox|store, junction_root|sandbox|store]`:
  got `the store or the reviews directory is missing` instead of `_OVERLAP_DETAIL`.
- `test_an_unresolvable_workspace_path_fails_closed`, `test_the_resolved_overlap_check_is_load_bearing`: `assert None
  == 'CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY'`.

Task 1 AST one-liner: `open_in_pure 0`, `rmdir_finally 3`, `tmp_path 0`. post1 (`tests/test_suite_shard_partition.py`):
exit 0, `11 passed`. Numstat of `tests/suite_shards.json` vs BASE: `2 2`; no `src` path in Task 1.

## GREEN and verify sets

- Green (`88-05-green.txt`): exit 0, `27 passed`; RED lines `resolved_overlap_path_guard 1`,
  `resolved_overlap_sandbox_guard 1`, `workspace_path_guard 1`, `sandbox_guard_on_open 1`.
- Verify set (`88-05-set.txt`, the plan's ten nodes): exit 0, `153 passed`.
- collect4: `89 tests collected`. Walk (`scripts/suite_dangling_walk.py`): `DANGLING 0`.
- ruff on `src/hayes_verify/demo6_console.py` and `tests/test_demo6_console_workspace.py`: `All checks passed!`.
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Porcelain after each commit: 266 (N0 266).

## Deviations from Plan

1. **[Rule 3 - Blocking] RED summary lines carried no failure reason at the default width.** As in 88-01, the first
   RED run (`11 failed, 16 passed`, every `E` line an `AssertionError`) printed its short-summary `FAILED` lines with
   no ` - <reason>` suffix, because each node id already exceeds the 80 columns pytest uses for non-terminal output;
   the plan's literal non-assertion grep would have printed 11, not 0. The same command was run again with
   `COLUMNS=250` exported in the shell (the command still begins with `./.venv/Scripts/python.exe`). That run is the
   recorded `88-05-red.txt`; the first is kept as `88-05-red-80col.txt` / `.exit`. Nothing changed between the two
   runs. The green and set runs used the same export.
2. **Line-length wrap in one new test assertion** (ruff E501 before commit): the sandbox-alias test's `_OVERLAP_DETAIL`
   comparison is wrapped in parentheses. No behaviour change.

## Threat register notes

T-88-76, T-88-77, T-88-79, T-88-81..88, T-88-90, T-88-91 are met by the named tests and verify lines above.
T-88-78 (`subst`) and T-88-80 (inaccessible ancestor) and T-88-89 (TOCTOU) stay accepted and untested as planned.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: src/hayes_verify/demo6_console.py (`def _resolved_overlap` 1), tests/test_demo6_console_workspace.py
  (`GetShortPathNameW`), tests/suite_shards.json.
- FOUND: caf25010c9, de3b68c1cd.
