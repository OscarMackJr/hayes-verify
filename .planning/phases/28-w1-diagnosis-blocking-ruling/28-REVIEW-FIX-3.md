---
phase: 28-w1-diagnosis-blocking-ruling
fixed_at: 2026-09-28T03:14:04Z
review_path: .planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-3.md
iteration: 3
findings_in_scope: 5
fixed: 5
skipped: 0
held_for_developer: 1
status: all_fixed
---

# Phase 28: Code Review Fix Report (Round 3, final bounded round)

**Fixed at:** 2026-09-28T03:14:04Z
**Source review:** .planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-3.md
**Iteration:** 3

**Summary:**
- Findings in scope: 5 (R3-CR-01, R3-CR-02, R3-CR-03, R3-WR-01, R3-WR-02)
- Fixed: 5
- Skipped: 0
- Held for developer: 1. This is not a skipped finding. R3-WR-01 is fixed in the enforcing
  checks, and one follow-on change that would alter pinned assertions is held; see below.

**Not addressed (Info, outside `critical_warning` scope, per the developer's instruction):**
- R3-IN-01: static root derivation does not follow function returns or a local rebinding of a
  module alias.
- R3-IN-02: the basetemp exception is hard-coded and depends on the invocation cwd.
- R3-IN-04: in the foreign probe, `_init_throwaway`'s `mkdir` relies on the runtime refusal alone.
  This was not addressed as its own item. The R3-CR-02 fix does apply the review's first
  suggestion under CR-02, which pins that call's arguments.
- R3-IN-03 (a `.git` file accepted) was folded into R3-CR-01 at the developer's direction, and is
  fixed there.

**Bound.** This was a bounded round. Only the five named findings were fixed. No new bypass
classes were hunted for.

**Off-limits files were not touched:**
- `28-CHECKPOINT-W1-GATE.md`
- the prediction JSON and MD
- the supersession JSON
- `src/`, `schemas/`, `tests/fixtures/`, `evidence/`, `docs/demo1a/`
- `pyproject.toml`
- STATE, ROADMAP and REQUIREMENTS
- every `28-REVIEW*.md` file, and `28-REVIEW-FIX.md` and `-2.md`

WR-09's `_drive_fixture_run` stays unadmitted.

**Isolation.** As in rounds 1 and 2, the fixes were made in the main working tree, not in a git
worktree. The reasons are the same: the porcelain baseline, `.venv`, the guard hook and the
`.pytest-temp` basetemp all belong to this tree. No sentinel or temp branch exists. Porcelain was
265 after every commit, and is 266 with this uncommitted report.

**Additive-only check.** No existing assertion, expected value or pinned table entry was removed,
loosened or rewritten. Every existing parametrize tuple and pinned table is byte-identical. The
changes to existing code were all stricter:
- `_protected_root_refusal`: `.exists()` became `.is_dir()`, and it now reads its roots through
  `_protected_roots()`.
- `_probe_precondition` gained an extra requirement.
- The WR-01 history test's filter moved from the subject-aware membership to the SHA-only one,
  which checks a superset of commits.
- The `_declared_functions`, `_allowed_imported_names` and `scan_module_scope` bodies each gained
  one entry or call.
- The import line gained `_git_argument_refusal`.

## Items the developer should read

These are new admissions or policy choices. Each is under its own enforcing check.

1. **`R3_PURE_TEST_HELPER_IMPORTS` admits `_git_argument_refusal`** to the governance file. It is a
   new table, and the existing tables are unchanged.
   - Why: the refusal's environment leg can't be reached through `_throwaway_git`, because that
     helper rebuilds the environment from an allowlist. It therefore needs a direct control.
   - Enforced by `test_no_write_every_r3_pure_test_helper_is_write_free`.
2. **`PHASE_TWENTY_EIGHT_R3_SCANNED_FUNCTIONS` declares `_git_argument_refusal` and
   `_protected_roots`.** Both are new pure defs in `tests/test_demo1a_readonly_proof.py`, so the
   history check requires them to be declared.
3. **Beyond the named shapes (all stricter):**
   - `--config-env`, `--separate-git-dir` and `--template` are refused alongside the named options
     (the same channel);
   - builtin `setattr`/`delattr` and a `pytest.MonkeyPatch` outside an annotation are reported;
   - the attributes `cache`, `config`, `pluginmanager`, `getfixturevalue` and `rm_rf` are reported.

   The monkeypatch rule reports *every* patch except the one pinned probe. That is stricter than
   "targets naming protected names", and the report still names each protected name the target
   carries.
4. **The `.git`-file control runs `git worktree add --detach linked <commit>` inside the throwaway
   repository**, which checks out one file under `tmp_path`.
   - Why: a scanned file may not write a file itself, and the natural producer,
     `--separate-git-dir`, is now refused.
   - The gitfile it creates names the throwaway's own git directory.
5. **Runtime root recomputation (R3-CR-02).** `_protected_roots()` recomputes the roots from
   `Path(__file__)` and refuses if `_PROTECTED_EMS_ROOT`, `REPO_ROOT` or `_PYTEST_BASETEMP` was
   rebound.
   - It is proved structurally by AST (`test_no_write_the_runtime_refusals_recompute_their_roots_at_call_time`).
   - It has no runtime test, because a scanned file can no longer patch the constants (that is
     the point of the fix).
   - Runtime evidence was recorded from a scratch probe instead; see R3-CR-02 below.

## Fixed Issues

### R3-CR-01: `_throwaway_git`'s `*args` are inspected by neither the static rule nor the runtime refusal

**Status:** fixed
**Files modified:** `tests/test_demo1a_readonly_proof.py`, `tests/test_demo1a_phase28_governance.py`
**Commit:** 64506cfac5
**Applied fix:** New pure `_git_argument_refusal(repo, git_args, env)`. `_throwaway_git` calls it
as a top-level statement right after `_protected_root_refusal(resolved, args)` and before
`subprocess.run`. It is a call, not an `assert`, so the pinned `len(guards) == 3` and the
edited-write-helper pins still hold. Before any git process starts, it refuses:
- any argument starting with `-C`, `--git-dir`, `--work-tree`, `--exec-path`, `--config-env`,
  `--separate-git-dir`, `--template`, `--output` or `-o`, in either the separate or the `=` form;
- `-c` with no setting, or with the key `core.worktree`, `core.hooksPath`, `include.*` or
  `includeIf.*` (compared case-insensitively);
- `init` or `clone` with any positional argument;
- any argument, or `--opt=` value, that is absolute, drive-qualified or has a `..` segment and
  resolves (against the target, as git would) inside or around the EMS root, or inside or around
  this repository outside `.pytest-temp`;
- `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY` or `GIT_COMMON_DIR` in the
  child environment.

R3-IN-03: `_protected_root_refusal` now requires the target's `.git` to be a directory.

Before pinning the refused set, it was checked against all 83 existing `_throwaway_git` call sites
(`scratchpad/r3_measure_calls.py`). None of them uses a refused shape. The only absolute argument
is `hash-object -w -- <scratch under tmp_path>`, which is allowed.

**New tests:**
- `test_no_write_the_throwaway_helper_refuses_each_redirecting_git_argument`: 21 argument shapes,
  including the review's five probe-1 tuples. It runs at a real throwaway repository, with
  `subprocess.run` patched to fail.
- `test_no_write_the_throwaway_helper_refuses_a_git_file_target`
- `test_no_write_the_git_argument_refusal_refuses_each_redirecting_variable`: all five variables.
  It also has positive controls for the shapes existing callers use.
- `test_no_write_every_r3_pure_test_helper_is_write_free`

**RED evidence** (`scratchpad/r3_red.py` at HEAD 76e458324e, output in `r3_red_output.txt`):
- all 19 argument shapes, and the gitfile target, reached `subprocess.run`.

**GREEN evidence** (`r3_green_output.txt`):
- 18 of the 19 scratch shapes and the gitfile target are refused.
- The 19th, the scratch probe's `..` climb, is correctly not refused. From the scratchpad's depth,
  that climb resolves to `C:\Users\temp\standars\ems`, which is not a protected root. The
  governance control computes a climb that does land in the EMS root, and that one is refused.

### R3-CR-02: string-form `monkeypatch.setattr` switches off the runtime refusal; the foreign probe admits it

**Status:** fixed
**Files modified:** `tests/test_demo1a_readonly_proof.py`, `tests/test_demo1a_phase28_governance.py`
**Commit:** 1a6fcfcb58
**Applied fix:**
- **Static.** New `monkeypatch_problems`, added to every scan.
  - `monkeypatch` may be named only as the receiver of exactly
    `monkeypatch.setattr(<alias of test_demo1a_readonly_proof>.subprocess, "run", <name>)`. This
    was measured as the only patch in the scanned surface: 4 uses.
  - Every other patch is reported, whether in object or dotted-string form, and whatever the method
    (setattr, delattr, setitem, setenv, chdir, context, undo, ...). The report names each
    `PROTECTED_REFUSAL_NAMES` entry the target carries: `_PROTECTED_*`, `_PYTEST_BASETEMP`,
    `REPO_ROOT`, the three refusals, the three helpers, `_allowlisted_git_env`, and both modules.
  - Aliasing or referencing `monkeypatch`, builtin `setattr`/`delattr`, and a second
    `pytest.MonkeyPatch` are also reported.
- **`_probe_precondition`.** The probe patch must now be the function's only `monkeypatch` call.
- **Foreign probe.** It may hand `_init_throwaway` only `(EMS_ROOT.parent, "ems")`.
- **Runtime.** New `_protected_roots()`. Both refusals read their roots only through it.

**New tests:**
- `test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal`: 16 controls, including the
  review's probe-2 source.
- `test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name`: 12 names × 4 forms.
- `test_no_write_the_scanned_surface_makes_only_the_pinned_patch`
- `test_no_write_the_runtime_refusals_recompute_their_roots_at_call_time`

**RED evidence:**
- Static: `scan_source` returned `[]` for all 10 R3-CR-02 probe sources in `r3_red.py` at
  76e458324e. All 10 fire now.
- Runtime (`scratchpad/r3_cr02_runtime.py`): with `_PROTECTED_EMS_ROOT` rebound to `ems/decoy`,
  the 64506cfac5 copy of `_protected_root_refusal(EMS/planted)` returned. The working tree's copy
  refuses with "a protected-root constant was rebound (R3-CR-02)".

### R3-CR-03: pytest fixtures are an unmodelled import channel

**Status:** fixed
**Files modified:** `tests/test_demo1a_phase28_governance.py`
**Commit:** 545b3c389d
**Applied fix:** New `fixture_parameter_problems`, added to every scan.
- A test (`def test*`) or fixture takes no `*`/`**` parameter.
- Each parameter must be in `ALLOWED_FIXTURE_PARAMETERS`, which is `{tmp_path, monkeypatch}`, or
  must be declared by the function's own `pytest.mark.parametrize` and be in
  `ALLOWED_PARAMETRIZE_NAMES`, which is `{name, source}`.
  - Measured: `tmp_path` 9, `monkeypatch` 4, `name` 9, `source` 10. There are no module-local
    fixtures.
- No `FORBIDDEN_FIXTURE_NAMES` name is named anywhere: `pytestconfig`, `request`, `cache`,
  `tmpdir`, `tmpdir_factory`, `tmp_path_factory`, `capsys`, … (18 in total). So no attribute of
  `pytestconfig` or `request` can be read.
- No `cache`/`config`/`pluginmanager`/`getfixturevalue`/`rm_rf` attribute is read.

**New tests:**
- `test_no_write_scan_fires_on_each_fixture_object_route`: 17 controls, including the review's
  three probe-3/4 sources.
- `test_no_write_the_scanned_surface_requests_only_the_pinned_fixtures`: asserts the requested
  set equals the pins, so the pins are a measurement.

**RED evidence:** at 76e458324e, `scan_source` returned `[]` for all 8 fixture sources in
`r3_red.py`. All 8 fire now.

### R3-WR-01: the later-phase exclusion is decided by subject text

**Status:** fixed (enforcing checks), with one follow-on change held for the developer
**Files modified:** `tests/test_demo1a_phase28_governance.py`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** aa6a24e937
**Applied fix:**
- New `is_phase_twenty_eight_commit_by_sha(commit, *, excluded=PHASE_TWENTY_EIGHT_EXCLUDED_COMMITS)`
  reads no subject. The pinned exclusion list is still empty.
- `test_no_write_every_phase_twenty_eight_python_change_is_scanned` now filters by it.
- `test_no_phase_twenty_eight_commit_touches_the_ems_request_register` gains a third assertion,
  through the new `phase_twenty_eight_commits_touching_by_sha`. Its two existing assertions are
  unchanged.
- The diagnosis record now states the SHA-only rule. It no longer cites
  `test_phase_twenty_eight_membership_is_by_range_and_fail_closed`, which is not a required
  citation.

**New tests:**
- `test_phase_twenty_eight_membership_by_sha_reads_no_subject`: `docs(29)`, `feat(30-01)`,
  `fix(280)`, `chore(99)` are all members.
- `test_a_later_scoped_register_edit_inside_the_window_is_reported`: throwaway history with a
  `docs(29)` edit, a `fix(280)` restore and a `chore(99)` edit. The R2-WR-03 range filter reports
  none of them; the SHA filter reports all three.

**RED evidence:** at 76e458324e, `is_phase_twenty_eight_commit` returned `False` (skipped) for
`fix(280): c`, `docs(29): a` and `chore(99): x`. The GREEN probe shows the same for the retained
function, which is expected.

**held_for_developer (exact proposed change).** The subject-aware `is_phase_twenty_eight_commit`
and its later-phase clause are kept only because two existing tests pin them:
- `test_phase_twenty_eight_membership_is_by_range_and_fail_closed` pins
  `for subject in ("docs(29): a", "feat(30-01): b", "fix(280): c"): assert not is_phase_twenty_eight_commit("a" * 40, subject), subject`;
- `test_a_phase_twenty_eight_register_edit_under_any_subject_is_reported` pins
  `assert {finding["commit"] for finding in by_range} == {tidy, restore, review}`.

Neither function is used by an enforcing check any more. The proposed change is:
1. Delete the `_SCOPED_SUBJECT_RE` clause, so `is_phase_twenty_eight_commit` returns
   `commit not in excluded` (or delete it and `phase_twenty_eight_commits_touching` in favour of
   the `_by_sha` pair).
2. Change the first assertion to `assert is_phase_twenty_eight_commit("a" * 40, subject), subject`.
3. Change the second to `== {tidy, restore, review, later}`.
4. Drop the R2-WR-03 range-scoped assertion in the register test, which is now redundant with the
   SHA-only one.

These changes rewrite pinned expected values, so they were not made.

### R3-WR-02: the diagnosis record's no-write paragraph claims more than the checks guarantee

**Status:** fixed
**Files modified:** `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** 8c41119298
**Applied fix:**
- The heading "Nothing writes to the EMS repository" became "No-write checks against the EMS
  repository: what is enforced". No test pins the heading.
- The section now opens by stating that it is a bounded claim. It says the checks guard against
  **accidental** writes by Phase 28 tests. It says they are not a guarantee against deliberately
  adversarial test code, which is an accepted residual whose disposition is recorded with the code
  review, not in the record.
- It then lists:
  - what the static sweep reports, including the new patch and fixture-parameter rules, with
    their tests, and the fact that the `repo` rule reads no git arguments;
  - what the runtime refusal refuses: target directory, `.git` directory, git options, `-c` keys,
    `init`/`clone` directories, resolving arguments, environment, and recomputed roots. Each item
    cites its test.
- All 17 required citations and all 13 required statements are unchanged and still pass. No
  required statement had to change, so nothing was held.

## Skipped Issues

None.

## Verification (final runs, one file at a time, each final line verbatim)

**Lint.** `./.venv/Scripts/python.exe -m ruff check tests/test_demo1a_readonly_proof.py tests/test_demo1a_phase28_governance.py`
printed `All checks passed!`, and no edited file contains a CR byte.

**How the files were chosen.** The set is every test module that transitively imports
`test_demo1a_readonly_proof` or `test_demo1a_profile_consumption_gate`, computed by AST over
`tests/*.py` (`scratchpad/r3_importers.py`). It has 22 modules, the same set as round 2. The rest
of the list below is `test_demo1a_w1_diagnosis.py`, `test_demo1a_phase_governance.py`, the two
named mutation-kill files and the line-length regression file. No other `*mutation_kills*` file
references a touched module. No two pytest processes ever ran at once.

- `tests/test_lint_line_length_regression.py`: `8 passed in 1.73s`
- `tests/test_demo1a_w1_gate_record.py`: `20 passed in 0.21s`
- `tests/test_demo1a_phase_governance.py`: `8 passed in 0.46s`
- `tests/test_demo1a_profile_consumption_gate.py`: `27 passed in 8.26s`
- `tests/test_demo1a_readonly_proof.py`: `3 failed, 30 passed in 23.51s`. These are the known
  DI-28-SUITE-01 failures:
  - `test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
  - `test_the_layers_hold_together_and_cover_what_they_claim`
  - `test_no_reflog_identity_enters_the_record`
- `tests/test_demo1a_phase28_governance.py`: `275 passed in 194.11s (0:03:14)`
- `tests/test_demo1a_w1_diagnosis.py`: `13 passed in 155.04s (0:02:35)`
- `tests/test_demo1a_applicability_resolution.py`: `295 passed in 233.97s (0:03:53)`
- `tests/test_demo1a_applicability_working_tree.py`: `2 passed in 4.99s`
- `tests/test_demo1a_certification.py`: `17 passed in 4.74s`
- `tests/test_demo1a_certification_gate_record.py`: `64 passed in 18.44s`
- `tests/test_demo1a_certification_replay.py`: `11 passed in 16.98s`
- `tests/test_demo1a_checkpoint_ancestry.py`: `24 passed in 174.58s (0:02:54)`
- `tests/test_demo1a_control_collectors.py`: `18 passed in 11.63s`
- `tests/test_demo1a_control_evaluators.py`: `36 passed in 1.49s`
- `tests/test_demo1a_control_results_end_to_end.py`: `4 passed in 15.07s`
- `tests/test_demo1a_evidence_acquisition.py`: `45 passed in 130.42s (0:02:10)`
- `tests/test_demo1a_golden_package_sweep_coverage.py`: `13 passed in 21.73s`
- `tests/test_demo1a_phase26_governance.py`: `18 passed in 2.65s`
- `tests/test_demo1a_profile_ancestry.py`: `25 passed in 303.81s (0:05:03)`
- `tests/test_demo1a_profile_approval_gate.py`: `51 passed in 62.76s (0:01:02)`
- `tests/test_demo1a_profile_checkpoint_record.py`: `16 passed in 1.37s`
- `tests/test_demo1a_repository_evidence_provider.py`: `23 passed in 11.47s`
- `tests/test_demo1a_run_entrypoint.py`: `60 passed, 1 skipped in 250.14s (0:04:10)`. The skip is
  the file's own designed skip leg, as in round 2.
- `tests/test_demo1a_target_resolution.py`: `21 passed in 21.27s`
- `tests/test_demo1a_reconciliation_mutation_kills.py`: `20 passed in 286.84s (0:04:46)`
- `tests/test_governance_gate_mutation_kills.py`: `1 failed, 3 passed in 1.63s`. The failure is
  `test_the_mutation_harness_is_not_vacuous_and_restores_every_module`, the known DI-26-02.

Every failure is on the known list. No new failure.

---

_Fixed: 2026-09-28T03:14:04Z_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 3_
