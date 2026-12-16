---
phase: 88-console-core-fixture-only-boundary
plan: 02
subsystem: demo6-console
tags: [RCBND-02, RCBND-04, console-core, workspace, sandbox, commit-reader, OQ-9]
requires:
  - "88-01: demo6_console_records.py (ConsoleResult, CONSOLE_* codes, WORKSPACE_MARKER_NAME, MARKER_BYTES, stage_error), module pin 68, shard-6 at 1746 / 10150"
provides:
  - "src/hayes_verify/demo6_console.py part 1: Workspace, open_workspace, build_sandbox, SANDBOX_FILES, read_commit, and the module-global guards _workspace_path_problem and _sandbox_problem"
  - "tests/test_demo6_console_workspace.py: 16 collected tests, one in-memory load-bearing test printing 2 RED lines"
affects: [88-03, 88-04, 89, 90]
tech-stack:
  added: []
  patterns:
    - "workspace guards called by bare module-global name, disarmed in memory by monkeypatch.setattr"
    - "every workspace, junction and stand-in root under tempfile.TemporaryDirectory(), never tmp_path"
    - "commit read from .git as plain files; no child process, no git reader module"
key-files:
  created:
    - src/hayes_verify/demo6_console.py
    - tests/test_demo6_console_workspace.py
    - .planning/phases/88-console-core-fixture-only-boundary/88-02-SUMMARY.md
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
key-decisions:
  - "the workspace layout names store, sandbox and reviews (agent pick (Q8), not a ruling)"
  - "the console marker is written last, so a half-built workspace stays unmarked and is refused, never reopened (agent pick (Q8), not a ruling)"
  - "an existing empty directory is adopted as a new workspace (agent pick (Q8), not a ruling)"
  - "links are checked on the workspace path and its created children only, not on every ancestor (agent pick (Q8), not a ruling)"
  - "a .git file (a linked worktree's pointer) is refused by the commit reader (agent pick (Q8), not a ruling)"
  - "a symbolic ref must sit under refs/ with no empty, . or .. part and no backslash or colon (agent pick (Q8), not a ruling)"
  - "the stage name of open_workspace is workspace (agent pick (Q8), not a ruling)"
  - "the link tests use junctions only; no symlink is created on this host (agent pick (Q8), not a ruling)"
  - "the new test file placed in shard-6 (agent pick (Q8), not a ruling)"
requirements-completed: []
requirements-contributed: [RCBND-02, RCBND-04]
duration: 25min
completed: 2026-12-16
---

# Phase 88 Plan 02: Console workspace, sandbox root and commit reader Summary

The first half of the impure console core is in place. `src/hayes_verify/demo6_console.py` opens a workspace from an
absolute path. It refuses empty, relative, linked, repository-overlapping and parent-missing paths, each with its own
code and with nothing created. It creates, reopens or adopts a workspace by the console marker, and it refuses foreign
directories and stores untouched. It builds a sandbox repository root that holds exactly the seven directories and the
six pinned files `main` reads. It reads the checkout's commit from `.git` as plain files. The module-count pin moved 68
to 69 and the test file joined shard-6, both in the commit that added them. All 16 tests were RED by assertion on that
commit. After the implementation commit, all 16 pass, and so do the 33 records tests (49).

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 (RED) | 0c4349257a | test(88-02): console core skeleton and RED workspace tests; module pin 68 to 69, shard-6 row (RCBND-02, RCBND-04; D88-01, D88-02, D88-03, D88-05, D88-14; OQ-9) |
| 2 (green) | 8a233fc8b7 | feat(88-02): console workspace, sandbox root and plain-file commit reader (RCBND-02; D88-01, D88-02, D88-03, D88-05, D88-07, D88-14) |
| SUMMARY | this commit | docs(88-02): summary |

BASE (HEAD at dispatch) = 7bf73f1e575d91c14d74355a73939d0de898ee0b (`C:/temp/v80-p88/88-02-base.txt`). The plan
file's sha256 was confirmed as `8ed071bde410d1a96ba9c714d0d868f16ed4aba65a61d72612d2dcd9a5d94c35` before Task 1.
N0 = 266 (`C:/temp/v80-p88/88-02-porc0.txt`), equal to the dispatch figure. `src/hayes_verify/demo6_console.py` did
not exist at BASE, and the pin read `len(outside) == 68`.

`git show --name-status` of 0c4349257a printed exactly `A src/hayes_verify/demo6_console.py`,
`M tests/suite_shards.json`, `M tests/test_demo1a_profile_boundaries.py`, `A tests/test_demo6_console_workspace.py`;
of 8a233fc8b7 exactly `M src/hayes_verify/demo6_console.py`. numstat against BASE: `tests/suite_shards.json` `3 2`,
`tests/test_demo1a_profile_boundaries.py` `6 2` (deletions `2`, as required).

## Decisions applied (verbatim from 88-CONTEXT.md)

- **D88-01:** The developer passes the workspace as an **absolute path at launch**. The core refuses each of these
  with a coded refusal:
  - a relative or empty path;
  - a link;
  - any path inside the real repository.

  The workspace holds the run store and the sandbox root. It always sits outside the repo, which keeps the credential
  sweep green. No machine path is hardcoded in src.
- **D88-02:** **Create the workspace and write a console marker.**
  - If the directory does not exist but its parent does, the core creates it and writes a console marker file.
  - A directory that already carries the marker is reopened.
  - A non-empty directory without the marker is refused with a code.

  The marker is also what D88-14 checks.
- **D88-03:** **One sandbox repository root per workspace**, built once at creation, next to a single run store. It is
  a src re-implementation of the tests' `_case` (`tests/test_run_service_entry.py:279-297`), with no `tests` import.
  It holds:
  - an empty `.git/`, plus `docs/`, `evidence/`, `generated/` and `.planning/`;
  - byte copies of the five bound demo3 files;
  - **also** `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`, because `main` reads the pinned applicability
    bytes from `--repository-root` (`run_service_entry.py:2264`). The tests' `_case` does not need this file because
    they call `run`. Research should confirm the full file list that `main` reads under the root.

  The store root must pass `store.store_root_refusal` against the sandbox root. If the real bound files later drift,
  the run service's own pinned check refuses the start, and that refusal is visible. The console does not re-copy.
- **D88-05:** `hayes_code_commit` is read from **the real repository's `.git` as plain files**, with no subprocess:
  - read `HEAD`;
  - then read the ref file, or `packed-refs` when there is no loose ref;
  - a value that is not 40 lowercase hex, or a ref that cannot be resolved, refuses the start with a code.

  The run records the commit the console actually ran from. The core's closure must still contain no `*_git_reader`
  module (RCBND-01 denylist).
- **D88-07:** **The core catches every exception at each stage boundary** and returns a coded result in the C7 form
  `error <stage>: <ExcType>` (`.planning/v7.2-CLOSE-RULINGS.md:126-135`). The result carries no traceback, path or
  value. Phase 89 and Phase 90 render these results, so the core's contract is fixed in Phase 88.
- **D88-14:** **Foreign stores are refused with a code.** Only a workspace that carries the console marker (D88-02) is
  opened. Any other store is refused, including the sealed v6.7 store.

RCBND-02 completes in 88-03, which adds the start-side sandbox guard and its named test. RCBND-04 completes in 88-04.
This plan contributes to both and completes neither.

## Pre-registered figures, checked

All matched; none was measured first.

| Figure | Pre-registered | Seen |
|---|---|---|
| module-count pin after 88-01 | `68` | `1586:    assert len(outside) == 68` |
| shard-6 `collected` / `unsharded_collected` after 88-01 | `1746` / `10150` | `shard-6 1746 10150` |
| `tests/test_demo6_console_workspace.py` collected | `16` | `16 tests collected in 0.25s` (`88-02-collect.txt`) |
| shard-6 / unsharded after Task 1 | `1762` / `10166` | `shard-6 1762 10166 True 1` |
| Task 1 RED run | exit `1`, `16 failed` | exit `1`, `16 failed in 0.35s` |
| Task 2 green run | `49 passed` | exit `0`, `49 passed in 0.73s` |
| sandbox listing | 7 directories, 6 files | asserted by `test_console_sandbox_holds_exactly_the_files_main_reads` (green) |
| real `.git/HEAD` | `ref: refs/heads/planning/aa4-d8-milestone`, loose ref and `packed-refs` present | identical (`cat .git/HEAD`; `.git/refs/heads/planning/aa4-d8-milestone` and `.git/packed-refs` present) |
| N0 | 266 | 266 |

## RED evidence (`C:/temp/v80-p88/88-02-red.txt`, exit `1`; copied in `88-02-red-evidence.txt`)

All pytest runs had `COLUMNS=250` exported in the shell from the start, as in 88-01 deviation 1. Without it, pytest
drops the ` - <reason>` suffix of the FAILED lines. The commands themselves begin with `./.venv/Scripts/python.exe`.

Summary line: `16 failed in 0.35s`. `^FAILED ` count `16`; non-assertion FAILED count `0`; the forbidden-failure grep
(ImportError, ModuleNotFoundError, NameError, AttributeError, KeyError, TypeError, FileNotFoundError, collection error,
`ERROR`, `DID NOT RAISE`) printed `0`. This run is against the final committed test file and the committed skeleton
(see deviation 2). Each FAILED line and its first `E` line:

```
FAILED tests/test_demo6_console_workspace.py::test_workspace_path_refusals[empty] - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORKSPACE_PATH_EMPTY'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORKSPACE_PATH_EMPTY'
FAILED tests/test_demo6_console_workspace.py::test_workspace_path_refusals[relative] - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PATH_RELATIVE'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PATH_RELATIVE'
FAILED tests/test_demo6_console_workspace.py::test_workspace_path_refusals[drive_relative] - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PATH_RELATIVE'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PATH_RELATIVE'
FAILED tests/test_demo6_console_workspace.py::test_workspace_path_refusals[rooted_without_drive] - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PATH_RELATIVE'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PATH_RELATIVE'
FAILED tests/test_demo6_console_workspace.py::test_workspace_path_refusals[repository_root] - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PS_REPOSITORY'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PS_REPOSITORY'
FAILED tests/test_demo6_console_workspace.py::test_workspace_path_refusals[inside_repository] - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PS_REPOSITORY'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PS_REPOSITORY'
FAILED tests/test_demo6_console_workspace.py::test_workspace_path_refusals[ancestor_of_repository] - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PS_REPOSITORY'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PS_REPOSITORY'
FAILED tests/test_demo6_console_workspace.py::test_workspace_path_refusals[parent_missing] - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...ARENT_MISSING'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...ARENT_MISSING'
FAILED tests/test_demo6_console_workspace.py::test_a_junction_workspace_is_refused - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORKSPACE_PATH_LINK'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORKSPACE_PATH_LINK'
FAILED tests/test_demo6_console_workspace.py::test_workspace_create_reopen_and_foreign_directory - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED tests/test_demo6_console_workspace.py::test_a_foreign_store_is_refused_and_left_untouched - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORKSPACE_FOREIGN'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORKSPACE_FOREIGN'
FAILED tests/test_demo6_console_workspace.py::test_console_sandbox_holds_exactly_the_files_main_reads - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED tests/test_demo6_console_workspace.py::test_the_commit_reader_cases - AssertionError: assert None == 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
E   AssertionError: assert None == 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
FAILED tests/test_demo6_console_workspace.py::test_the_real_checkout_commit_reads - AssertionError: assert <class 'NoneType'> is str
E   AssertionError: assert <class 'NoneType'> is str
FAILED tests/test_demo6_console_workspace.py::test_the_workspace_path_guard_is_load_bearing - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PS_REPOSITORY'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_WORK...PS_REPOSITORY'
FAILED tests/test_demo6_console_workspace.py::test_a_linked_sandbox_or_store_is_refused_on_reopen - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
E   AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
```

## GREEN and verify sets

- Green (`88-02-green.txt`, exit `0`): `49 passed in 0.73s`. The output has `RED workspace_path_guard AssertionError`
  once and `RED sandbox_guard_on_open AssertionError` once, plus the five RED lines of the 88-01 records legs.
- Post-commit pin and shard run after Task 1 (`88-02-post1.txt`, exit `0`): `17 passed in 17.76s`.
- Verify set (`88-02-set.txt`, exit `0`, run in the background): `188 passed in 88.12s (0:01:28)`. This is the 88-01
  node list with `tests/test_demo6_console_workspace.py` added and `tests/test_demo1a_adoption_manifest.py` and
  `tests/test_aa4_one_run_authorization_artifact.py` dropped.
- Extra check, not in the plan (`88-02-lint.txt`, exit `0`): `tests/test_aa4_suite_lint.py` `12 passed`. It pins the
  suppression comments across the AA4 lint surface, and it stays green with the new `# noqa: BLE001` (deviation 3).
- Walk (`88-02-walk.txt`): `DANGLING 0`.
- ruff on `src/hayes_verify/demo6_console.py`, `tests/test_demo6_console_workspace.py` and
  `tests/test_demo1a_profile_boundaries.py`: `All checks passed!`.
- Module greps: skeleton `0`; dynamic or I/O call `0`; import lines `7`; `records.stage_error("workspace", error)`
  `1`; hardcoded machine path `0`; tab or non-ASCII `0`; over-100-column lines `0`. The forbidden-name grep printed
  `1`, for line 102 only (deviation 4). `subprocess` and `git_reader` both count `0`.
- Test-file `tmp_path` grep: `0`.
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Porcelain after each commit: `266` (N0 `266`). `REPO_ROOT/console-ws-never-created` does not exist after the runs.

## Deviations from Plan

1. **[Orchestrator correction] `requirements-contributed: [RCBND-02, RCBND-04]` sits next to
   `requirements-completed: []`.** The plan says to write `requirements-completed: []` and to put no `contribut` in the
   frontmatter. That cannot pass the ruled forward check
   `tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list` (R-SUM). That
   check reports every plan `requirements:` id that neither list carries as `uncovered:`. This is the same defect as
   88-01-SUMMARY.md deviation 4, and the dispatch applied the same correction. It is an orchestrator pick, not a
   ruling. The plan's frontmatter `partial|not complete|contribut` grep therefore prints `1`, for that line only.
2. **[Rule 1 - Bug] Two defects in the new test file, each folded into the Task 1 commit by amend before Task 2.**
   (a) The docstring said "pytest's `tmp_path`", so the plan's `tmp_path` grep printed `1`. It was reworded and now
   prints `0`. (b) `test_a_linked_sandbox_or_store_is_refused_on_reopen` removed its junction with a bare `os.rmdir`
   but left it in `_LINKS`. The `finally` cleanup then tried to `os.rmdir` the real, non-empty `sandbox` directory after
   the rename back, and failed with WinError 145 in the first green run (`1 failed, 48 passed`). The test now removes
   the link through `_remove_registered_links(_LINKS)` and asserts it is gone. The contract assertions did not change.
   Both fixes went into the unpushed Task 1 commit with `git commit --amend`, so Task 2 stays a module-only commit
   (`HEAD~1` = `M src/hayes_verify/demo6_console.py`). Its sha went from 4c3dbe5c8a to f837862f14, and then to
   0c4349257a. The RED run was repeated against the final test file and the committed skeleton. For that run, the
   implementation was set aside in `C:/temp/v80-p88/88-02-impl.py`, and the skeleton was written back from
   `git show HEAD:` with `git diff --quiet` confirming it. The post1 run was also repeated, and both runs above come
   from that final state. No forbidden git verb was used.
3. **[Rule 3 - Blocking] ruff 0.16.3 selects BLE001 by default.** The plan says "no `# noqa`: BLE is not selected".
   `pyproject.toml` only extends the defaults with E501, but this ruff's default set includes `blind-except (BLE001)`
   (`ruff check --show-settings`). It flagged the `except Exception` that D88-07 requires. Narrowing the clause would
   break D88-07, which says every exception. So the line carries `# noqa: BLE001 -- D88-07: every exception is the C7
   form`, in the form of the existing src precedent (`run_service_entry.py:634,1366,1612,1809,2298`;
   `demo5_report.py:635,656`). The AA4 suppression pin (`tests/test_aa4_suite_lint.py`) stays green, 12 passed. This
   is the module's only `noqa`.
4. **Forbidden-name grep prints `1`, not `0`.** The plan's grep is case-insensitive and includes `REPOSITORY_ROOT`, so
   it matches the keyword `repository_root=` in
   `store.store_root_refusal(store_root=workspace.store, repository_root=workspace.sandbox)` (line 102). The plan's own
   Task 2 action requires that call, and `store_root_refusal` takes keyword-only arguments. No constant named
   `REPO_ROOT` or `REPOSITORY_ROOT` exists; the real root is `_REAL_ROOT`. The keyword was not disguised to satisfy the
   grep. Plan 88-03's grep has the same pattern and will meet the same line.
5. **Small private helpers beyond the plan's list:** `_refused`, `_ref_is_safe` and `_packed_value`, plus four fixed
   detail constants for `_sandbox_problem` and two pattern constants. No Task 1 name, constant or signature changed.
   On reopen, the marker is also refused as MARKER_INVALID when it is a link or not a file. This reading of "bad
   marker" is an agent pick (Q8), not a ruling.

## Threat register notes

Every `mitigate` row's named check ran green: T-88-18 to T-88-25 and T-88-29 to T-88-34, through the green run, the
verify set, post1, the walk, the greps and the interpreter line. Two qualifications apply. For T-88-26, the
`subprocess|git_reader` part of the grep is `0`, but the plan's combined grep line prints `1` (deviation 4). T-88-27's
grep prints `1`, as required. T-88-21 and T-88-28 stay `accept`.

## Known Stubs

None. Every skeleton body was replaced (grep `# 88-02 skeleton\|CONSOLE_SKELETON` prints `0`).

## Self-Check: PASSED

- Commits 0c4349257a and 8a233fc8b7 exist on the branch. Each `git show --name-status` printed exactly its path list,
  and porcelain stayed `266` after each commit.
- The created files exist. The evidence files are in `C:/temp/v80-p88/88-02-*`.
