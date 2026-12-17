---
phase: 89-server-preparation-screens
plan: 01
subsystem: demo6-console
tags: [RCPREP-01, RCPREP-02, RCBND-02, RCBND-04, D89-01]
requires:
  - "88-06: demo6_console.py (_sandbox_problem, _refused, open_workspace, create_review, approve_review, _start_checked, start_run, list_runs) and tests/test_demo6_console_core.py (15 tests)"
  - "88-CHECKPOINT-CLOSE.md R88-C4 (CR88-WR-02..04 carried to Phase 89)"
  - "89-CONTEXT.md D89-01"
provides:
  - "src/hayes_verify/demo6_console.py: _workspace_problem guard (type, layout, marker, sandbox legs) first in create_review, approve_review, _start_checked, list_runs, read_review and pinned_package_kind; _write_once over _open_exclusive for the approval and the marker; CONSOLE_ENVELOPE_MALFORMED keeps the exit code; read_review; pinned_package_kind"
  - "tests/test_demo6_console_core.py: 9 new tests (24 collected), three new in-memory RED lines, the 88 sandbox-guard test edited and given an all-legs-armed final leg"
  - "tests/suite_shards.json: shard-6 1818, unsharded_collected 10222"
affects: [89]
tech-stack:
  added: []
  patterns:
    - "one workspace guard, called by bare module-global name as the first statement of every core entry"
    - "write-once records through one exclusive handle; the create stays outside the try so another writer's file is never unlinked"
    - "each guard leg proved load-bearing by an in-memory disarm"
key-files:
  created:
    - .planning/phases/89-server-preparation-screens/89-01-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console.py
    - tests/test_demo6_console_core.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosure 1: read_review lives in the core, so the adapter never reads reviews/ itself (agent pick (Q8), not a ruling)"
  - "Disclosure 2: pinned_package_kind reads the sandbox byte copy of PINNED_APPLICABILITY_RECORDS.json, stage name workspace (agent pick (Q8), not a ruling)"
  - "Disclosure 3: type, layout and marker failures answer CONSOLE_WORKSPACE_MARKER_INVALID with three fixed details; a _sandbox_problem detail answers CONSOLE_SANDBOX_REFUSED; no new result code (agent pick (Q8), not a ruling)"
  - "Disclosure 4: test_console_sandbox_guard_is_load_bearing holds the layout leg off in memory; its all-legs-armed final leg was added in Task 2 step 0 under a fresh stub (agent pick (Q8), not a ruling; the move to step 0 is the developer's ruling 'Amend it')"
  - "Disclosure 5: _open_exclusive returns io.BufferedWriter(io.FileIO(path, 'x')); no call named open is added (agent pick (Q8), not a ruling)"
  - "Disclosure 6: T-88-45 in the closed 88-03 plan is not edited; the _start_checked docstring carries the corrected wording (agent pick (Q8), not a ruling)"
  - "read_review's two new approval details are fixed module constants: 'the approval is not a plain file' and 'the approval is not this review's approval' (agent pick (Q8), not a ruling)"
  - "the 9 tests: test_a_malformed_capture_still_reports_the_exit_code, test_a_failed_approval_write_leaves_no_file_and_a_second_approve_succeeds, test_a_failed_marker_write_leaves_no_marker, test_reviews_junction_swap_is_refused_by_create_and_approve, test_a_foreign_store_workspace_is_refused_by_start_run_and_list_runs, test_workspace_guard_is_load_bearing, test_the_workspace_guard_legs_are_load_bearing, test_read_review_returns_the_review_and_its_approval, test_pinned_package_kind_reads_the_sandbox_copy (agent pick (Q8), not a ruling)"
requirements-completed: []
requirements-contributed: [RCPREP-01, RCPREP-02, RCBND-02]
duration: 75min
completed: 2026-12-17
---

# Phase 89 Plan 01: Core workspace guard, write-once records, WR-02 exit code, guarded reads Summary

Every core entry of the console (`create_review`, `approve_review`, `start_run` through `_start_checked`,
`list_runs`, and the new `read_review` and `pinned_package_kind`) now runs one guard, `_workspace_problem`, first.
It checks the type, the layout derived from the root, the marker bytes and then `_sandbox_problem`, so a stale or
hand-built `Workspace` is refused before any write or any call of `main`. The approval and the workspace marker are
written once through one exclusive handle (`_write_once` over `_open_exclusive`), and a failed write leaves no
partial file. A malformed capture now answers `CONSOLE_ENVELOPE_MALFORMED` with `{"exit_code": <code>, "envelope":
None}`, because `main` was called. Nine tests ran RED by assertion first; the core file is 24 passed. The plan stopped
three times on planning defects, and each was settled by a genuine developer ruling (below).

## Commits

BASE (dispatch HEAD) = `7ec3c5eb13d97023d6028ec0792cf7b08767662a`.

| Step | Commit | Message |
|---|---|---|
| Task 1 (RED) | `2ea8780168` | test(89-01): unwired workspace guard and write-once helpers, 9 RED core tests, shard-6 row (D89-01: CR88-WR-02/03/04; RCBND-04) |
| Plan amendment (orchestrator, ruling 2) | `a807906a91` | docs(89-01): correct Task 2 step 0 RED figure to 10 failed, 14 passed |
| Task 2 step 0 (RED) | `88cb6bb4cf` | test(89-01): all-legs-armed final leg of the sandbox-guard test, under a fresh stub (RED until the guard is wired) |
| Plan amendment (orchestrator, ruling 3) | `31cac1a58d` | docs(89-01,89-02): noqa figure 5 -> 7 |
| Task 2 (GREEN) | `5c76685fc0` | fix(89-01): workspace guard on every core entry, write-once approval and marker, exit code kept on a malformed capture, read_review and pinned_package_kind (D89-01: CR88-WR-02/03/04) |
| SUMMARY | this commit | docs(89-01): summary |

`git show --name-status --format=` per commit: `2ea8780168` exactly `M src/hayes_verify/demo6_console.py`,
`M tests/suite_shards.json`, `M tests/test_demo6_console_core.py`; `88cb6bb4cf` exactly
`M tests/test_demo6_console_core.py`; `5c76685fc0` exactly `M src/hayes_verify/demo6_console.py`.

## STOPs and developer rulings

All three rulings are genuine developer rulings, given in-session to the orchestrator on 2026-12-17.

1. **First attempt, STOP at Task 1** (first executor; nothing committed; tree restored to 266). The Task 1 RED run
   gave `10 failed, 14 passed`: the Disclosure-4 edit's all-legs-armed final leg asserted Task 2 behaviour, and its
   `fresh.calls == []` after `monkeypatch.undo()` checked no stub. Ruling: **"Amend it"**. Amendment commit
   `7ec3c5eb13`: the final leg moves to Task 2 step 0, under a fresh stub `last`.
2. **Step-0 STOP** (this executor). The amended step 0 expected `1 failed, 23 passed`, but the nine Task 1 tests are
   still RED there because the wiring comes later in Task 2; the run gave `10 failed, 14 passed`, all assertions.
   Ruling: **"10 failed, 14 passed"**. Amendment commit `a807906a91`.
3. **Lint STOP** (this executor, before the module commit). The pinned figures "noqa 5 ... ruff selects no BLE rule"
   and "ruff `All checks passed!`" could not both hold: the `.venv` ruff enables BLE001 (`--show-settings`), and the
   two new D88-07 catch-alls with a plain comment gave 2 x BLE001. Ruling: **"Add noqa, figure 5 to 7"**. Amendment
   commit `31cac1a58d` (89-01 and 89-02 figures).

First-attempt scratch is kept as "first attempt, STOP" in `C:/temp/v80-p89/89-01-STOP.txt`, `89-01-stop-*.txt` and
`89-01-attempt1-*`; this executor's STOP records are `89-01-STOP2.txt` and `89-01-STOP3.txt`.

## D89-01 (verbatim, 89-CONTEXT.md)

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

This plan's scope is CR88-WR-02, WR-03 and WR-04, plus `read_review` and `pinned_package_kind`. CR88-IN-01..03 and
G2W/G2I are 89-02's; CR88-IN-04 and G2I-03 are carried by D89-02.

## Disclosures (agent picks under v8.0 Q8, not developer rulings)

1. `read_review` lives in the core (research open question 2).
2. `pinned_package_kind` lives in the core and reads the sandbox's byte copy of the pinned applicability records.
3. Guard codes: `CONSOLE_WORKSPACE_MARKER_INVALID` with three fixed details for type, layout and marker;
   `CONSOLE_SANDBOX_REFUSED` for a sandbox detail. No new result code.
4. The 88 sandbox-guard test holds the layout leg off in memory; its final all-legs-armed leg is in Task 2 step 0
   (placement by ruling 1).
5. Write seam `_open_exclusive` = `io.BufferedWriter(io.FileIO(path, "x"))`; no call named `open`.
6. T-88-45 in 88-03 is not edited; the `_start_checked` docstring carries the corrected wording.

## Pre-registered figures, as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| core file collected before / after | 15 / 24 | 15 (first attempt, same test blob d7af205a7a) / 24 |
| shard-6 / unsharded after | 1818 / 10222 | `shard-6 1818 10222` |
| Task 1 RED | exit 1, `9 failed, 15 passed` | exit 1, `9 failed, 15 passed`; 9 FAILED, all AssertionError; forbidden grep 0 |
| Task 2 step 0 RED (ruling 2) | exit 1, `10 failed, 14 passed` | exit 1, `10 failed, 14 passed`; the nine of `89-01-red.txt` plus `::test_console_sandbox_guard_is_load_bearing` |
| Task 2 green | `24 passed` | `24 passed` |
| import lines BASE / Task 1 / Task 2 | 13 / 13 / 14 | 13 / 13 / 14 |
| `noqa` Task 1 / Task 2 (ruling 3) | 5 / 7 | 5 / 7 |
| closure pin | unchanged | `test_demo6_console_boundary.py` green in the set |
| porcelain N0 | 266 | 266 after every commit |

## Evidence

- **RED (Task 1)**, `89-01-red-evidence.txt`: the nine FAILED lines with their first `E` line, e.g.
  `test_a_malformed_capture_still_reports_the_exit_code - AssertionError: assert None == {'envelope': None, 'exit_code': 7}`,
  `test_a_foreign_store_workspace_is_refused_by_start_run_and_list_runs - AssertionError: assert 'CONSOLE_RUN_ANSWERED' == 'CONSOLE_WORK...ARKER_INVALID'`,
  `test_pinned_package_kind_reads_the_sandbox_copy - AssertionError: assert 'CONSOLE_STAGE_ERROR' == 'CONSOLE_OK'`.
  The TDD gate cannot parse pytest; this file is the evidence and the gate is not marked satisfied another way.
- **post1**: exit 0, `16 passed`.
- **RED (step 0)**, `89-01-red2.txt`: `10 failed, 14 passed`; the tenth is
  `test_console_sandbox_guard_is_load_bearing - AssertionError: assert 'CONSOLE_SANDBOX_REFUSED' == 'CONSOLE_WORK...ARKER_INVALID'`.
- **Green**, `89-01-green.txt`: exit 0, `24 passed`; `RED workspace_guard AssertionError`,
  `RED workspace_guard_layout AssertionError`, `RED workspace_guard_marker AssertionError`,
  `RED sandbox_guard_on_start AssertionError` each printed once.
- **Verify set**, `89-01-set.txt`: exit 0, `169 passed in 35.46s`; the 40 lines matching `failed|error` are all
  in-memory `RED ... AssertionError` lines.
- **Walk**, `89-01-walk.txt`: `DANGLING 0`.
- **Greps on the module**: skeleton 0; guard calls `_workspace_problem(workspace, real_root)` 6; `_write_once(` 3;
  touch/print/open 0; forbidden substrings 0.
- **ruff** on `demo6_console.py` and `tests/test_demo6_console_core.py`: `All checks passed!`.
- **Interpreter**: `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

## Deviations from Plan

1. **Three STOPs, each settled by a developer ruling** (above). No other change to scope.
2. **Commit order vs the Task 2 verify audit (consequence of ruling 3).** The amendment commit `31cac1a58d` sits
   between the step-0 test commit and the module commit, so `HEAD~2` after the SUMMARY commit is that docs commit, not
   the test commit. The test commit is audited by sha instead: `git show --name-status --format= 88cb6bb4cf` prints
   exactly `M tests/test_demo6_console_core.py`.
3. **Reuse of the first attempt's Task 1 work.** The saved copies were applied and checked against the amended plan;
   the old final leg (`monkeypatch.undo()`, the `MARKER_INVALID` assert and the trailing `fresh.calls == []`) was
   removed before the Task 1 commit.
4. **Pre-edit collect order slip.** The edits were applied before the pre-edit `--collect-only`; the first attempt's
   `15 tests collected` is cited, the test blob being byte-identical (d7af205a7a) at a8aad54710 and BASE.
5. **Hand-reverts.** After STOP 2, the step-0 test edit was reverted with the Edit tool; after STOP 3 the module was
   restored by copying the saved `git show 88cb6bb4cf:src/hayes_verify/demo6_console.py` output over it (a file copy,
   not the Write tool). Each ended with `git update-index -q --refresh` and `git diff --quiet` exit 0. No forbidden
   git command was used.

## Known Stubs

None. Both `# 89-01 skeleton` lines were removed in `5c76685fc0`.
