---
phase: 89-server-preparation-screens
plan: 02
subsystem: demo6-console
tags: [RCBND-01, RCBND-02, D89-01, D89-02]
requires:
  - "89-01: demo6_console.py with the workspace guard, _write_once over _open_exclusive, read_review, pinned_package_kind (24 core tests)"
  - "88-CHECKPOINT-GAPS2.md R88-C7 (G2W-01, G2W-02) and R88-C8 (G2I-01, G2I-02, G2I-03) carried to Phase 89"
  - "89-CONTEXT.md D89-01, D89-02"
provides:
  - "src/hayes_verify/demo6_console.py: _workspace_name_problem wired first after the relative-path check; half-built detail for an unmarked directory holding only layout names; _packed_value reads packed-refs per line as bytes"
  - "src/hayes_verify/demo6_console_records.py: CONSOLE_WORKSPACE_NAME_INVALID (RESULT_CODES 22 -> 23) and HALF_BUILT_WORKSPACE_DETAIL"
  - "tests/test_demo6_console_workspace.py: 21 new collected items (7 tests, 13 name ids, 1 UNC alias id); in-memory mutant legs for G2W-01, G2W-02, G2I-01, G2I-02"
  - "tests/test_demo6_console_boundary.py: the environment-read AST sweep over the console closure and its load-bearing leg"
  - "tests/suite_shards.json: shard-6 1841, unsharded_collected 10245"
affects: [89, 91]
tech-stack:
  added: []
  patterns:
    - "test-strength items proven by an in-memory mutant copy of the function, pure guard only while disarmed, printed as a RED line"
    - "exact-identifier AST sweep (Name, Attribute, import alias) over a first-party closure; names built from fragments"
key-files:
  created:
    - .planning/phases/89-server-preparation-screens/89-02-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console.py
    - src/hayes_verify/demo6_console_records.py
    - tests/test_demo6_console_workspace.py
    - tests/test_demo6_console_records.py
    - tests/test_demo6_console_boundary.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosure 1: CR88-IN-03 by a distinct detail, not cleanup; HALF_BUILT_WORKSPACE_DETAIL = 'half-built workspace: remove the directory and open it again'; the rule looks at entry names only, a non-empty subset of {store, sandbox, reviews} (agent pick (Q8), not a ruling)"
  - "Disclosure 2: G2I-02 by a new code CONSOLE_WORKSPACE_NAME_INVALID appended last to RESULT_CODES (22 -> 23); final component only: <>:\"/\\|?*, a control character, a trailing dot or space, length above 100, or a reserved device name with or without an extension; an empty final component is not judged (agent pick (Q8), not a ruling)"
  - "Disclosure 3: CR88-IN-01 by an AST identifier sweep, exact match on ast.Name, ast.Attribute and import aliases, not a runtime recorder (agent pick (Q8), not a ruling)"
  - "Disclosure 4: G2W-01, G2W-02 and G2I-01 need no code change; their RED evidence is the in-memory mutant leg (agent pick (Q8), not a ruling)"
  - "the test names: test_read_commit_survives_a_non_ascii_packed_ref_line, test_a_half_built_workspace_gets_its_own_detail, test_a_foreign_directory_keeps_the_foreign_detail, test_identity_failure_other_than_not_found_fails_closed, test_an_alias_of_the_repository_is_refused[unc_repository_root], test_the_candidate_itself_identity_leg_is_load_bearing, test_an_unidentifiable_root_counts_as_overlapping, test_an_invalid_or_overlong_workspace_name_is_refused_with_its_own_code (13 ids), test_the_workspace_name_check_is_load_bearing, test_the_console_closure_reads_no_environment, test_the_environment_sweep_is_load_bearing (agent pick (Q8), not a ruling)"
requirements-completed: []
requirements-contributed: [RCBND-01, RCBND-02]
duration: 15min
completed: 2026-12-17
---

# Phase 89 Plan 02: Name check, half-built detail, bytes packed-refs, identity mutant legs, environment sweep Summary

The console core now refuses an invalid or over-long final workspace name with its own code,
`CONSOLE_WORKSPACE_NAME_INVALID`, before any link or overlap check, so such a name is no longer reported as
"overlaps the repository" and nothing is created. An unmarked directory holding only layout names (`store`,
`sandbox`, `reviews`) is refused `CONSOLE_WORKSPACE_FOREIGN` with the half-built detail, which tells the developer what
to remove; any other non-empty directory keeps the empty detail. `packed-refs` is read per line as bytes, so one
non-ASCII ref line no longer makes the commit unreadable. The identity guard's narrow `except`, its "candidate itself"
leg and its "unidentifiable root overlaps" pick are each proven by an in-memory mutant that turns the test red, and
"no environment reads" is an executable AST sweep over the console closure. Seventeen tests ran RED by assertion
first; the three files are 104 passed, the four demo6 files 128.

D89-01 is complete: every carried core item is fixed or proven; CR88-IN-04 and G2I-03 stay carried (D89-02).

## Commits

BASE (dispatch HEAD) = `0a8e705fabb6f5aa500c0a051dccfb49e2790cdc`. Plan sha256 confirmed
`c041f1d5b3fef77a6025cb24ea909708c29f6fa7c968a30ebaf47a78ff4cff28` before Task 1.

| Step | Commit | Message |
|---|---|---|
| Task 1 (RED) | `80152b883c` | test(89-02): name-check and half-built contracts, 17 RED tests, identity mutant legs, environment sweep, shard-6 row (D89-01: CR88-IN-01/02/03, G2W-01/02, G2I-01/02) |
| Task 2 (GREEN) | `e7280dcb4c` | fix(89-02): workspace name refused with its own code, half-built workspace detail, packed-refs read as bytes (D89-01: CR88-IN-02/03, G2I-02) |
| SUMMARY | this commit | docs(89-02): summary |

`git show --name-status --format=`: `80152b883c` exactly six `M` lines (`src/hayes_verify/demo6_console.py`,
`src/hayes_verify/demo6_console_records.py`, `tests/suite_shards.json`, `tests/test_demo6_console_boundary.py`,
`tests/test_demo6_console_records.py`, `tests/test_demo6_console_workspace.py`); `e7280dcb4c` exactly the two `M`
src lines.

## D89-01 and D89-02 (verbatim, 89-CONTEXT.md lines 42-75)

> - **D89-01: Fix the core items first.** The first plan fixes these, before any adapter code. Each fix is RED-first,
>   and each has a named test.
>   - **CR88-WR-02.** A malformed capture still returns the run service's exit code, and the result says that `main`
>     was called. Correct T-88-45's wording ("the start may have run; consult `list_runs`"). The renderer (D89-08) points
>     the reviewer to the run listing for this code.
>   - **CR88-WR-03.** Write-once records (the approval and the marker) are created and written in one exclusive handle.
>     A failed write removes the partial file. A test makes the write raise once, then shows that a second approve
>     succeeds.
>   - **CR88-WR-04.** One guard, called at the top of `create_review`, `approve_review`, `start_run` and `list_runs`. It
>     checks:
>     - the type;
>     - that the layout is the one derived from `root`;
>     - the marker bytes;
>     - `_sandbox_problem`.
>
>     Tests: a junction-swap leg for `reviews`, and a hand-built foreign-store `Workspace` leg for `start_run`.
>   - **CR88-IN-01.** A recorder for environment reads (`os.getenv` and `os.environ` access), or an AST sweep over the
>     core's first-party closure, so that "no environment reads" is enforced.
>   - **CR88-IN-02.** `packed-refs` is decoded per line, as bytes. One non-ASCII line no longer breaks `read_commit`.
>   - **CR88-IN-03.** An unmarked directory that holds only console layout names gets a distinct coded detail, "half-built
>     workspace", rather than CONSOLE_WORKSPACE_FOREIGN. The adapter can then tell the developer what to remove. Choosing
>     between this detail and a cleanup on failure is a planner pick, and the cleanup must be non-recursive and
>     per-entry.
>   - **G2W-01.** A test that reaches `_identity`'s own narrow `except` (for example, a stat that raises
>     `PermissionError`) and proves it fails closed. A mutant that widens or removes the narrowing must turn it red.
>   - **G2W-02.** A bare alias-root case: the repository root's own UNC alias is refused by the pure guard, which kills
>     the mutant that drops the "candidate itself" leg.
>   - **G2I-01.** A test for the "unidentifiable root counts as overlapping" pick.
>   - **G2I-02.** An invalid or over-long workspace name is refused with its own reason, not "overlaps the repository".
> - **D89-02: Still carried.**
>   - **CR88-IN-04** (the shard-6 `seconds` figure) is re-measured at the Phase 91 governed suite.
>   - **G2I-03** (a false refusal when two cloned volumes share a serial) stays a reasoned, accepted risk, carried to
>     the v8.0 close.

CR88-WR-02..04 were 89-01's. This plan closes CR88-IN-01..03, G2W-01/02 and G2I-01/02. CR88-IN-04 and G2I-03 were not
touched (D89-02): `seconds` in `tests/suite_shards.json` is unedited, and no code or test addresses volume serials.

## R88-C7 and R88-C8 (verbatim, 88-CHECKPOINT-GAPS2.md)

**R88-C7 (G2W-01, G2W-02).** **Ruling: "Carry to Phase 89 (Recommended)".** The option as presented:

> No guard defect and no fail-open on a real path: disclose both in 88-VERIFICATION and name them in the Phase 89
> context, then verify and close Phase 88. Avoids a third gap loop over test strength.

**R88-C8 (G2I-01, G2I-02, G2I-03).** **Ruling: "Carry to Phase 89 (Recommended)".** The option as presented:

> Named in the Phase 89 context with the R88-C4 items, and disclosed in 88-VERIFICATION.

## Disclosures (agent picks under v8.0 Q8, not developer rulings)

1. **CR88-IN-03 by a distinct detail, not cleanup.** `HALF_BUILT_WORKSPACE_DETAIL = "half-built workspace: remove the
   directory and open it again"` in the records module; the rule looks at entry names only (a non-empty subset of
   `{store, sandbox, reviews}`).
2. **G2I-02 by a new code** `CONSOLE_WORKSPACE_NAME_INVALID`, appended last to `RESULT_CODES` (22 -> 23). Final
   component only: any of `<>:"/\|?*`, a control character, a trailing dot or space, a length above 100, or a reserved
   device name (CON, PRN, AUX, NUL, COM1-COM9, LPT1-LPT9, case-insensitive, with or without an extension). An empty
   final component is not judged.
3. **CR88-IN-01 by an AST identifier sweep** (exact identifier match on `ast.Name`, `ast.Attribute` and import
   aliases; docstrings never match).
4. **G2W-01, G2W-02, G2I-01 need no code change**; their RED evidence is the in-memory mutant leg. Each runs the pure
   guard only while disarmed; no `open_workspace` while anything is disarmed, and no UNC path reached `open_workspace`.

## Pre-registered figures, as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| workspace file collected before / after | 34 / 55 | 34 (`89-02-collect0.txt`) / 55 (`89-02-collect.txt`) |
| records file collected | 33 / 33 | 33 / 33 |
| boundary file collected before / after | 14 / 16 | 14 / 16 |
| core file collected | 24 | 24 |
| shard-6 / unsharded before / after | 1818 / 10222 -> 1841 / 10245 | `shard-6 1818 10222` -> 1841 / 10245 (edited in `80152b883c`; partition test green) |
| Task 1 RED | exit 1, `17 failed, 87 passed` | exit 1, `17 failed, 87 passed in 5.73s`; 17 FAILED, non-assertion 0, forbidden/skip grep 0 |
| Task 2 green | `104 passed` | exit 0, `104 passed in 4.79s` |
| `len(RESULT_CODES)` before / after | 22 / 23 | 22 / `23 CONSOLE_WORKSPACE_NAME_INVALID` |
| environment identifiers, core closure plus `demo5_labels` (21 modules) | no hit | 20 closure modules scanned by the test plus `demo5_labels` checked separately: 21 modules, 0 hits |
| UNC alias of the root | `\\localhost\C$\temp\standars\hayes-verify`, samefile with REPO_ROOT | `unc_repository_root` passed, not skipped; `samefile` asserted in the test |
| `_workspace_path_problem` on the UNC root alias, armed / parents-only mutant | OVERLAPS / None | armed OVERLAPS; mutant leg raised AssertionError (`RED identity_candidate_itself`) |
| import lines `demo6_console.py` / `demo6_console_records.py` | 14 / 6 | 14 / 6 |
| `noqa` in `demo6_console.py` | 7 | 7 |
| module-count pin | 69 unchanged | not counted separately; no module added (`ls src/hayes_verify/demo6_*.py` lists the two core modules) and the pin-holding tests in the verify set are green |
| porcelain N0 | 266 | 266 after each commit |

No UNC case skipped on this host (`SKIPPED|lost coverage` grep 0 in RED, green and set).

## Evidence

- **RED (Task 1)**, `C:/temp/v80-p89/89-02-red-evidence.txt`: the 17 FAILED lines, every one `AssertionError`, e.g.
  `test_read_commit_survives_a_non_ascii_packed_ref_line - AssertionError: assert None == 'aaaa...'`,
  `test_a_half_built_workspace_gets_its_own_detail - AssertionError: ('store',)`,
  `test_an_invalid_or_overlong_workspace_name_is_refused_with_its_own_code[lt] - AssertionError: assert
  'CONSOLE_WORK...PS_REPOSITORY' == 'CONSOLE_WORK..._NAME_INVALID'` (the G2I-02 defect itself),
  `[over_long] - AssertionError: assert 'CONSOLE_OK' == ...`,
  `test_the_result_codes_are_distinct_and_named - AssertionError: assert 22 == 23`. RED lines each printed once:
  `identity_narrow_except`, `identity_candidate_itself`, `unidentifiable_root_overlaps`, `environment_getenv`,
  `environment_environ`. The TDD gate cannot parse pytest; this file is the evidence and the gate is not marked
  satisfied another way.
- **post1**, `89-02-post1.txt`: exit 0, `40 passed in 42.91s`.
- **Green**, `89-02-green.txt`: exit 0, `104 passed`; the six RED lines `identity_narrow_except`,
  `identity_candidate_itself`, `unidentifiable_root_overlaps`, `workspace_name`, `environment_getenv`,
  `environment_environ` each once; skip grep 0.
- **Verify set**, `89-02-set.txt`: exit 0, `192 passed in 21.29s`; every line matching `failed|error` is an in-memory
  `RED ... AssertionError` line.
- **collect4**, `89-02-collect4.txt`: `128 tests collected`.
- **Walk**, `89-02-walk.txt`: `DANGLING 0`.
- **Wiring grep** `_workspace_name_problem(Path(path).name)`: 1. No new import, no `# noqa`, no `print`/`open` call.
- **ruff** on the two modules and the three edited test files: `All checks passed!`.
- **Interpreter**: `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- **Repository untouched by tests**: `alias-dir-exists 1`; porcelain outside the six edited files stayed 266 during
  the RED run.

## Deviations from Plan

1. **G2W-01 "armed again" re-installs the stat denial.** `monkeypatch.undo()` removes both the mutant and the
   `Path.stat` denial, so the final armed check re-installs the denial, asserts `_resolved_overlap(...) is True` and
   undoes again before the temporary directory closes. Pure function only; no opener call while patched after the
   first armed block.
2. **Extra assertions, not removals.** `test_a_half_built_workspace_gets_its_own_detail` also asserts the marker is
   absent after the failed write, and `test_the_workspace_name_check_is_load_bearing` ends with
   `os.listdir(outside) == []`. A docstring bullet for D89-01 was added to the workspace test module.
3. **Environment module count.** The test scans the 20 modules of the closure of `EXPECTED_MODULES` (its assertion is
   `>= 20`); `demo5_labels` is not in that closure today, and was checked separately so the 21-module figure is
   observed as pre-registered (0 hits).

No forbidden command was attempted. No tracking file (STATE, ROADMAP, REQUIREMENTS, VALIDATION) was edited.

## Known Stubs

None.

## Self-Check: PASSED

- Files: the two modules, three test files and `tests/suite_shards.json` are in `80152b883c` / `e7280dcb4c`.
- Commits: `80152b883c`, `e7280dcb4c` present in `git log`.
