---
phase: 26-assessment-package-orchestration-entry-point
plan: 14
subsystem: demo1a-assessment-package
tags: [run-root, confinement, links, junctions, R26-05, gap-closure]
requires:
  - "26-13: RUN_OUTPUT_ROOT, _run_output_root() and _run_root_segments, and the autouse test redirect"
  - "26-08: the writer's link-following confinement walk, and its reparse-tag value"
  - "26-10: the stdout/stderr contract and the named exit codes"
provides:
  - "_require_unlinked_output_root(output_root): refuses PATH_OUTSIDE_ROOT unless the run-output root and every existing ancestor are not links and resolve to themselves"
  - "A call to it first inside _run_pipeline's seal try, covering run_assessment, replay_sealed_package and main, default and explicit run roots"
affects:
  - src/hayes_verify/demo1a_run_entrypoint.py
  - tests/test_demo1a_run_entrypoint.py
tech-stack:
  added: []
  patterns:
    - "A per-component ancestor walk: islink, the junction reparse tag, and realpath equality, over existing components only"
    - "Link-building tests create every link under tmp_path, pointing inside tmp_path, and remove only the link in a finally block"
key-files:
  created:
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-14-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_run_entrypoint.py
    - tests/test_demo1a_run_entrypoint.py
    - .planning/phases/26-assessment-package-orchestration-entry-point/26-RED-OBSERVATIONS.md
decisions:
  - "Planner decision 1: every ancestor up to and including the drive root is checked, the literal reading."
  - "Planner decision 2: the predicate is islink, or the junction reparse tag, or realpath differing from abspath, per existing component."
  - "Planner decision 3: components that do not exist yet are skipped; the writer's mkdir creates real directories."
  - "Planner decision 4: the check lives first in _run_pipeline's seal try and reuses PATH_OUTSIDE_ROOT with EXIT_SEAL_REFUSED."
  - "Planner decision 5: tests never make the real evidence/ a link; every link is under tmp_path."
  - "Planner decision 6: the writer, cli.py, orchestration.py, pyproject.toml, schemas and the goldens stay byte-unchanged."
metrics:
  duration: "about 25 minutes (08:03 to 08:28 local)"
  completed: 2026-09-25
  tasks: 3
  files: 4
---

# Phase 26 Plan 14: A linked run-output root or ancestor is refused (R26-05)

Plan 26-14 implements R26-05, the developer's ruling recorded in `26-CLOSE-RULINGS.md` (selected
verbatim: "Gap-close it (Recommended)"). This SUMMARY cites the ruling by id and does not restate or
widen it. The run-output root, and each existing ancestor of it up to and including the drive
root, must now not be a link and must resolve to itself. Otherwise the seal is refused
`PATH_OUTSIDE_ROOT` with `EXIT_SEAL_REFUSED`, before any segment is computed or anything is
written. The refusal covers the default per-run directory and an explicit run root, through
`run_assessment`, `replay_sealed_package` and `main` alike. A stage refusal's exit code still
governs. A plain root still seals, whether it exists beforehand or is created by the first seal.

Design decisions 1 to 6 of `26-14-PLAN.md` are planner decisions implementing R26-05, not
developer rulings. They are listed in the frontmatter.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 (RED) | `28d606be5e` | test(26-14): add failing tests for the R26-05 linked run-output root |
| 2 (GREEN) | `d45ccb5246` | feat(26-14): refuse a linked run-output root or ancestor (R26-05) |
| 3 (close-out) | recorded in the completion report | docs(26-14): close-out ledger section and SUMMARY |

## The check

`_require_unlinked_output_root(output_root: Path) -> None` sits beside `_run_root_segments`. For
each path in `[abspath(output_root), *abspath(output_root).parents]` for which `os.path.lexists`
is true, it raises `PackageSealRefusedError(PATH_OUTSIDE_ROOT, "... (R26-05)")` when any of these
holds:

- (a) `os.path.islink(path)`;
- (b) `getattr(os.lstat(path), "st_reparse_tag", 0) == _WINDOWS_MOUNT_POINT_TAG`, with the constant
  `0xA0000003`, the value the writer checks, because `islink` is False for a junction;
- (c) `os.path.normcase(os.path.realpath(path)) != os.path.normcase(os.path.abspath(path))`.

An `OSError` from `os.lstat`, caught by name, is the same refusal. The call
`_require_unlinked_output_root(_run_output_root())` is the first statement of `_run_pipeline`'s
seal `try`, so the existing `except` maps the refusal to a seal record and to `EXIT_SEAL_REFUSED`.
Nothing else in that block changed. `SEAL_REFUSAL_CODES` stays at 8, and the exits stay
`(0, 6, 7, 8, 9, 10)`.

## The ancestor measurement

The planner measured the real chain on 2026-09-25. This plan's Task 1 baseline reproduced it,
before any edit, with a bound-interpreter script file. `evidence/demo1a_runs` and `evidence` are
absent. `C:\temp\standars\hayes-verify`, `C:\temp\standars`, `C:\temp` and `C:\` are each not a
link and not a junction, with reparse tag `0x0`, and each resolves to itself. So the literal
reading refuses no legitimate run today. The real-process test, which seals under the real
`evidence/demo1a_runs/`, passed at GREEN through the new check.

## Test evidence

The entry-point file collected 49 tests before this plan and 61 after it: seven new test functions,
twelve cases.

- **Baselines (Task 1, before any edit):** porcelain 265; `evidence/` absent; the ledger 101912
  bytes with 0 CR and its reviewed prefix hashing to the pinned `97505d59…`; the line-length gate
  failing on exactly `test_no_tracked_python_file_carries_an_over_length_line` and
  `test_the_gate_surface_and_the_ruff_config_reach_agree` (2 failed, 6 passed).
- **RED (Task 1):** 10 failed, 50 passed, 1 skipped in 210.30s. The failing set is exactly the ten
  planned cases: four linked-root cases, two linked-ancestor cases, the stage-refused case, the
  `main` case, the replay case, and the pure-function case. Nine sealed a package through the
  link into `outside/`. The pure-function case raised `AttributeError`, because the helper did not
  exist yet. Each failure, with where the package landed, is quoted in the ledger section
  `## 26-14 Task 1 -- R26-05 linked run-output root, RED`. Both plain-root controls passed.

      ./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py

- **GREEN (Task 2):** 2 failed, 181 passed, 1 skipped in 230.90s, over 184 collected. Per file:
  entry point 60 passed and 1 skipped (the pre-existing skip); golden 13 of 13; phase-26
  governance 18 of 18; phase governance 8 of 8; profile boundaries 23 of 23; writer 34 of 34;
  run-record sink 19 of 19; line-length 6 passed and 2 failed, on the baseline ids only.

      ./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase26_governance.py tests/test_demo1a_phase_governance.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_assessment_package_writer.py tests/test_aa4_run_record_sink.py tests/test_lint_line_length_regression.py

- **Task 3 verify, with this SUMMARY in place:** see `## Close-out` below.

## Counted pins that did not move

- `SEAL_REFUSAL_CODES` stays at 8, and the exit codes stay `(0, 6, 7, 8, 9, 10)`.
- D3 stays at 3 pointers, and `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` stays at 24.
- `_PLAN_FILES` stays at `range(1, 6)`, `EXPECTED_GOLDEN_FILES` stays at 4, and the ledger prefix
  pin stays at 39569 bytes, re-checked by hash before and after each of the three appends.
- `git diff --quiet -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml schemas tests/fixtures/demo1a/golden src/hayes_verify/demo1a_assessment_package_writer.py tests/test_demo1a_golden_package_sweep_coverage.py`
  exits 0.
- No file was added apart from this SUMMARY.

## Close-out

- Porcelain read 265 after the Task 2 commit, equal to the baseline, with no path this plan
  modified among the entries.
- `evidence/` was absent at the baseline and is absent now (`exists` and `lexists` both False).
- The repository root is not a link and not a junction, with reparse tag `0x0`, and resolves to
  itself. This plan created no link in the real repository.
- The ledger grew from 101912 to 110537 bytes over three appended sections, with 0 deleted lines
  and 0 CR bytes.

The Task 3 verify command, with this SUMMARY in place:

    ./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py tests/test_aa4_run_record_sink.py tests/test_lint_line_length_regression.py

    2 failed, 43 passed in 4.14s

Per file: phase-26 governance 18 of 18, with 0 new exemptions, so
`PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` is still 24. The run-record sink passed 19 of 19, including
its `Path("evidence").exists() is False` assertion. The line-length gate had 6 passed and 2
failed, on the baseline ids only. The exit code is 1 by construction, and it was read without a
pipe.

## Accepted residuals

- **T-26-145 (accept).** A root or ancestor swapped for a link between
  `_require_unlinked_output_root` and the writer's create. This is T-26-136's lineage, the same
  local-tampering class R26-05's own question placed this finding in. It is already disclosed in
  every package as `PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED`. The root is not re-checked
  after the writer's `mkdir`.
- **T-26-146 (accept).** Leg (c) could refuse a legitimate root reached through an 8.3 short name
  or a `subst` drive. That refusal is fail-closed: it never writes outside. The measured chain has
  no such component, so no current run is refused. Narrowing leg (c) would weaken R26-05's
  "resolve to themselves", which this plan may not do.

## Deviations from Plan

1. **Extra assertions beyond the plan's list.** The stage-refused case also asserts
   `result["sealed"] is False`. That is the assertion that failed at RED: the exit code was already
   6, and the package had been sealed through the link. The replay case also asserts that the
   first, plain-root seal wrote `plain-runs/r/package.json`, so the replay is not refused merely
   because nothing was sealed first. The linked-ancestor case asserts, before the run, that
   `anc/runs` does not exist.
2. **Shared test helpers.** Besides `_make_symlink`, the test file gains `_make_link`,
   `_remove_link`, `_written_under` and `_assert_linked_root_refused`, so the refusal assertions and
   the `finally` removal are written once. `_remove_link` removes only the link, with `os.rmdir`
   for a junction and `os.unlink` for a symlink, and does nothing if the link is already gone.
3. **The stage-refused case uses the default run.** The plan does not name a mode for it. With no
   run root, it exercises the default per-run directory under the linked root.
4. **The pure-function test also asserts that `tmp_path / "plain"` was not created** by the
   positive leg.
5. **Porcelain between an edit and its commit read 266.** The edited file showed as a modified
   tracked path, and the count returned to 265 at each commit.
6. **Environment.** The first background launch of the Task 2 verify command died before it
   started, with Git Bash's known `add_item ... errno 1` error, and wrote no output. A process check
   found no test runner running, and the command was launched once more. The GREEN counts come from
   that single run.
7. **The formatter's check.** `ruff format --check` reports that the test file would be reformatted.
   Most of those spots predate this plan. The lint contract is `ruff check`, which passes on both
   edited files, and nothing was reformatted.

No deviation touched a frozen file, a golden, the ledger's reviewed prefix, or a tracking file.

## Threat register

| Threat | Enforcing check | Status |
|--------|-----------------|--------|
| T-26-139 | `test_a_linked_run_output_root_is_refused` (4 cases) | RED then GREEN |
| T-26-140 | `test_a_run_output_root_under_a_linked_ancestor_is_refused` (2 cases) | RED then GREEN |
| T-26-141 | `test_a_stage_refused_run_under_a_linked_run_output_root_keeps_the_stage_exit_code` | RED then GREEN |
| T-26-142 | `test_main_under_a_linked_run_output_root_refuses_and_prints_nothing` | RED then GREEN |
| T-26-143 | `test_replay_under_a_linked_run_output_root_is_refused` | RED then GREEN |
| T-26-144 | `test_a_plain_run_output_root_still_seals` (2 cases), and the positive leg of `test_the_output_root_link_check_refuses_without_writing` | controls GREEN throughout; pure-function test RED then GREEN |
| T-26-145 | accept | unchanged |
| T-26-146 | accept | unchanged |
| T-26-147 | `tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root` | GREEN; `evidence/` absent |
| T-26-148 | `test_the_seal_refusal_vocabulary_is_exactly_eight_codes`, `test_the_named_exit_codes_are_distinct_and_pinned` | GREEN, unedited |
| T-26-149 | the D3 pin, the golden reproduction test, and the `git diff --quiet` command | GREEN, exit 0 |
| T-26-150 | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` | GREEN over this SUMMARY and the ledger suffix |

## Known Stubs

None.

## Self-Check: PASSED

- Commits `28d606be5e` and `d45ccb5246` exist.
- The three modified files, and this SUMMARY, exist.
- `_require_unlinked_output_root(_run_output_root())` is present in the entry point's seal `try`.
