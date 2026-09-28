---
phase: 28-w1-diagnosis-blocking-ruling
fixed_at: 2026-09-27T23:59:00Z
review_path: .planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW.md
iteration: 1
findings_in_scope: 12
fixed: 12
skipped: 0
held_for_developer: 0
status: all_fixed
---

# Phase 28: Code Review Fix Report

**Fixed at:** 2026-09-27T23:59:00Z
**Source review:** .planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW.md
**Iteration:** 1

**Summary:**
- Findings in scope: 12 (CR-01, WR-01..WR-11; Info findings out of scope)
- Fixed: 12
- Skipped: 0
- Held for developer: 0

Every fix is additive. The round adds functions, constants, tests and negative controls. No existing
assertion, expected value or pinned constant was removed, loosened or rewritten.
`git diff 6b5b96f68c HEAD -- tests/` shows removed lines only in three places: one module
docstring, the one-line body of `scan_source`, and `scan_declared_surface`, which now also iterates
the new declared-function table and runs the added sweeps. No off-limits file was touched: the
checkpoint record, the prediction JSON/MD, `src/`, `schemas/`, `tests/fixtures/`, `evidence/`,
`docs/demo1a/`, STATE/ROADMAP/REQUIREMENTS. `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` was narrowed only
where the review showed a claim to be over-stated, and every required statement and citation is
still present (checked by `test_diagnosis_record_*`).

**Isolation note:** the fixes were made in the main working tree, not a separate git worktree. The
developer constraints are framed against that tree (a baseline of 265 porcelain entries, checked
after each commit), and `.venv` plus the guard hook live there. So no recovery sentinel was written
and no temp branch exists. After every commit the porcelain count was 265. With this uncommitted
file it is 266.

**Classification:** CR-01, WR-01, WR-05, WR-07, WR-08 and WR-10 add or widen detection logic.
Each one carries its own negative controls that go red, so they are marked `fixed`. The developer
should still read CR-01's allowlist (`ALLOWED_HAYES_ATTRIBUTES`) as a reviewed statement of the
read-only `hayes_verify` surface.

## Fixed Issues

### CR-01: The D28-06 no-write sweep is fail-open for any write reached through an imported helper

**Files modified:** `tests/test_demo1a_phase28_governance.py`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** c831bf3958
**Applied fix:** Added two sweeps. `scan_source` and `scan_declared_surface` now apply both,
alongside the unchanged `write_capable_sites`.
- `indirect_write_sites` catches:
  - `replace` called with any keyword;
  - `Path.replace(p, x)`;
  - a call whose callee is a call, subscript or lambda (`getattr(p, "write_text")("y")`,
    `helpers["x"](...)`);
  - a call chain rooted at a forbidden import root (`io.FileIO`,
    `sys.modules["subprocess"].run`);
  - `getattr` with a computed or forbidden name;
  - the new, separately pinned `EXTRA_FORBIDDEN_IMPORT_ROOTS` and `EXTRA_FORBIDDEN_CALL_NAMES`.
- `imported_surface_problems` enforces these pinned allowlists:
  - `ALLOWED_HAYES_ATTRIBUTES`, measured from the surface. `demo1a_run_entrypoint` is admitted for
    `EXIT_OK` only, so `entrypoint.main(...)` goes red.
  - `WRITE_CAPABLE_TEST_HELPERS`, which names `_throwaway_git`, `_init_throwaway` and
    `_commit_files_in_throwaway`.
  - `PURE_TEST_HELPER_IMPORTS` and `TEST_MODULE_ATTRIBUTE_READS`.
- At every call to a sanctioned write helper, or to a same-module function taking `tmp_path`:
  - `tmp_path` must be the bare name `tmp_path`, never rebound and never defaulted;
  - the repository argument may not be derived from `EMS_ROOT` or `REPO_ROOT`, tracked through
    assignments, loops, `with` and walrus. The only exemption is a pinned refusal-probe test that
    monkeypatches `subprocess.run` and sits inside `pytest.raises(AssertionError)`;
  - `_init_throwaway`'s directory name must be a separator-free constant;
  - a write helper may only be named as the callee of a direct call, which catches aliasing.
- A declared function is now scanned together with every same-module helper it names.

New tests:
- `test_no_write_scan_fires_on_each_indirect_shape`: 27 negative controls, covering every shape the
  review listed plus aliasing, splats, rebinding, defaults, unlisted helpers and misplaced probes.
- `test_no_write_scan_fires_on_each_extra_forbidden_name`: generated from the new sets.
- `test_no_write_scan_passes_each_sanctioned_indirect_use`: positive controls.
- `test_no_write_every_write_capable_helper_refuses_this_repository_and_the_ems_root`: runtime,
  with `subprocess.run` monkeypatched to fail.
- `test_no_write_the_write_capable_helpers_route_every_git_call_through_throwaway_git`: AST read
  of each helper's source.
- `test_no_write_every_allowlisted_pure_test_helper_is_write_free`
- `test_no_write_the_closure_follows_same_module_helpers`
- `test_no_write_the_hayes_allowlist_admits_no_writer`

The diagnosis record's no-write paragraph now states exactly what the static check proves. It
does not trace into `hayes_verify`; that surface is the pinned allowlist. The record cites the new
tests.
**RED evidence:** the old `write_capable_sites` returned `[]` for all 27 of the 27 new negative
controls, and the new `scan_source` reports each one. With `ALLOWED_HAYES_ATTRIBUTES` empty,
`scan_declared_surface()` reports every current `hayes_verify` use. With the measured allowlist it
returns `{}` for all three declared files and both declared functions.

### WR-01: The no-write sweep's completeness test misses a file Phase 28 edited

**Files modified:** `tests/test_demo1a_phase28_governance.py`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** a93a6b9d58
**Applied fix:** `tests/test_demo1a_profile_ancestry.py::test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`
is now declared in a new `PHASE_TWENTY_EIGHT_ADDITIONAL_SCANNED_FUNCTIONS` table, so the original
table is unchanged. Added `test_no_write_every_phase_twenty_eight_python_change_is_scanned`, built
on these new helpers: `commits_after`, `first_parent_changes`, `unscanned_python_changes` and
`PHASE_TWENTY_EIGHT_COMMIT_SUBJECT_RE`. It reads every `(28)`/`(28-NN)`-scoped commit since the
phase base. For each `.py` file those commits changed under `tests/` or `src/`, it requires one of
two things: the file is fully scanned, or every changed top-level `def` is declared. A changed
`src/` file, or a changed class, is always reported. Negative control:
`test_no_write_the_history_derived_surface_fires_on_an_undeclared_edit`.
**RED evidence:** with the additional table emptied, the history test fails naming
`tests/test_demo1a_profile_ancestry.py::test_the_declared_..._at_head: changed but never scanned`.

### WR-02: "Never edited since the prediction commit" is checked only at the endpoints

**Files modified:** `tests/test_demo1a_phase28_governance.py`
**Commit:** 4c6cdfdb0c
**Applied fix:** Added `commits_touching` and
`test_prediction_files_are_never_touched_after_the_prediction_commit`. No commit after
`PREDICTION_COMMIT`, on any merged branch, may touch either prediction file. Negative control:
`test_prediction_edit_then_revert_is_reported` builds a throwaway P -> edit -> revert -> H history.
It asserts that the endpoint blobs are equal, which is exactly what the old check sees, and that
both the edit and the revert are reported.

### WR-03: The predicted refusal position and refusing check are committed but never verified

**Files modified:** `tests/test_demo1a_phase28_governance.py`
**Commit:** 29f6c02e95
**Applied fix:** Added `test_prediction_refusal_position_check_profile_path_and_target_are_pinned`,
which checks for each control:
- `predicted_refusal_position` indexes `_return_names(r._entry_refusal)` at the predicted code, and
  that code occurs exactly once;
- `predicted_refusing_check` names that function, and its source file is
  `src/hayes_verify/demo1a_applicability_resolution.py`.

For the whole prediction:
- `approved_profile.path` equals `gate.APPROVED_PROFILE_PATH`;
- `target` equals the ruled URL and SHA. The test also asserts that CLAUDE.md's scope amendment
  carries both strings verbatim.

`_return_names` is imported from `test_demo1a_w1_diagnosis` and admitted to the pure-helper
allowlist. The allowlist test proves it write-free. Negative control:
`test_prediction_position_check_fires_on_a_wrong_position`.
**RED evidence:** four in-memory mutants each turn the test red: position 5, a wrong check path, a
wrong profile path and a wrong target SHA. The honest prediction stays green.

### WR-04: The golden-package agreement never checks that the golden run had the same EMS pin and profile

**Files modified:** `tests/test_demo1a_phase28_governance.py`
**Commit:** dd2ca22bce
**Applied fix:** Added `golden_binding_problems` and
`test_the_phase26_golden_package_binds_the_predictions_pin_and_profile`. The test requires the
same `ems_commit`, the same `supported_control_profile_sha256` and the same control-id set, and
records that the golden package has no `exit_code`. Negative control:
`test_the_golden_binding_check_fires_on_another_pin_profile_or_control_set`.

### WR-05: `test_legs_leave_the_admitted_document_unmutated` tests only its own deep copies

**Files modified:** `tests/test_demo1a_w1_diagnosis.py`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** b3171e1ea9
**Applied fix:** This uses the reviewer's AST alternative, which leaves the existing leg tests
unrefactored. Added `mutation_target_problems` and `test_legs_every_mutation_runs_on_a_deep_copy`
over `LEG_MUTATING_TESTS` (Leg 2, Path B, unmutated), read from the file's own source. It checks:
- every subscript or attribute store, `del`, and mutating method call has a base that is a
  `copy.deepcopy` result or an `_entry(<such>, ...)` result;
- each test makes at least one deep copy and one subscript store.

Negative control: `test_legs_deep_copy_check_fires_on_a_mutation_of_the_admitted_document`. The
record now cites the new test and says the unmutated test alone cannot see the other tests.
**RED evidence:** deleting `copy.deepcopy` in memory from the Path B test, or from the Leg 2 test,
makes `mutation_target_problems` report `stores into ...` and `no copy.deepcopy`.

### WR-06: The ruling-shape check's negative control bypasses the function under test

**Files modified:** `tests/test_demo1a_w1_gate_record.py`
**Commit:** 68719188c6
**Applied fix:** Added `test_checkpoint_record_shape_check_fires_on_a_malformed_ruled_record`. It
builds whole in-memory ruled records with three defects: a missing Provenance line, an unquoted
selection and a missing notes line. Each record goes through `_record_shape_problems` itself.
**RED evidence:** substituting the review's mutant (`if body.strip(): continue`) for
`_record_shape_problems` gives these results:
- the two existing tests survive: `..._is_unruled_or_carries_verbatim_provenance` and
  `..._fires_on_a_malformed_ruling`;
- the new test kills the mutant.

### WR-07: An `Other` selection is never required to carry its free-text notes

**Files modified:** `tests/test_demo1a_w1_gate_record.py`, `tests/test_demo1a_phase28_governance.py`
**Commit:** 8da6f8764d
**Applied fix:** `_asked_item_problems` now imports `ruled_notes`. It adds a problem when
`selected == "Other"` and the notes are `none`; its existing checks are unchanged. `ruled_notes` is
admitted to the sweep's `PURE_TEST_HELPER_IMPORTS`, where it is proven write-free. Negative
controls: `test_checkpoint_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other`. It
checks an unoffered label (2 problems), a bare `Other` (2 problems) and `Other` with notes (clean).
The committed record still passes: both rulings are offered labels.
**RED evidence:** the pre-fix `_asked_item_problems` returned `[]` for the bare-`Other` record,
while the fixed version reports both items.

### WR-08: Packet header and question fidelity match by substring

**Files modified:** `tests/test_demo1a_w1_gate_record.py`
**Commit:** 5cacaa4bad
**Applied fix:** `_gate_packet_fidelity_problems` keeps its substring checks and additionally calls
`_whole_line_problems`, which checks three things:
- the header and question lines are exactly the pinned lines;
- no other `**Header:**` or `**Question:**` line is present;
- each presented header is at most 12 characters.

Added `test_checkpoint_every_packet_header_is_at_most_twelve_characters` over the real packet, and
`test_checkpoint_packet_fidelity_check_fires_on_appended_header_or_question_text`, which covers
appended header text, appended question text and a second header line.
**RED evidence:** the pre-fix function returned `[]` for `**Header:** Transport and live run` and
for an appended question. The fixed function reports both.

### WR-09: The run-level claim cites a test that asserts neither `run_status` nor `per_state_counts`

**Files modified:** `tests/test_demo1a_phase28_governance.py`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** 7303674553
**Applied fix:** Added `test_an_all_unsupported_run_reports_the_same_status_as_a_run_with_no_results`.
- It pins `RESOLVED_OUTCOME_TOKENS == ("PASS", "FAIL", "NOT_APPLICABLE")`.
- It derives `NO_CONTROL_RESOLVED` from the golden package's 21 `UNSUPPORTED` results, and from an
  empty result set.
- A one-resolved control proves the derivation is not constant.

The record's run-level paragraph now cites what each test actually asserts, and says plainly that
no single cited test asserts counts, `run_status` and `exit_code` on one run.

**Why this finding was narrowed rather than given a single-run conjunction test:** a single-run
conjunction test would have to call `test_demo1a_run_entrypoint._drive_fixture_run` from a scanned
file. That function writes a sealed package and fixture repositories under whatever `tmp_path` it
receives, and it has no runtime refusal of this repository's root or the EMS root. Admitting it
would break the CR-01 rule that every sanctioned write helper refuses both roots. Putting the test
in `test_demo1a_run_entrypoint.py` instead would make that file a Phase 28-edited file whose new
function the WR-01 history check must scan, with the same result. If the developer wants the
single-run test, the option is to admit `_drive_fixture_run` as a tmp_path-bound write helper
without a runtime root refusal. That is a policy decision for the developer.

### WR-10: The position table claims its predicates are asserted, but only return order is checked

**Files modified:** `tests/test_demo1a_w1_diagnosis.py`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** bfc45f6e14
**Applied fix:** Added `_guard_return_pairs` and a pinned `ENTRY_REFUSAL_GUARDS`, which holds the
guarding `if` test for each position, including the `when = ...` assignment for position 5 and the
`for` header for position 9. Added two helpers, `position_table_rows` and
`position_table_problems`. `test_reach_position_table_predicates_match_the_entry_refusal_guards`
reads each numbered row of the record's table and checks the predicate against the guard and the
code against the returned code. Negative control:
`test_reach_position_table_check_fires_on_a_swapped_predicate`, which swaps the position-4
predicate and the position-3 code. The record now says which test asserts which column.

### WR-11: "Phase 28 files no new or changed request" has no byte-stability check

**Files modified:** `tests/test_demo1a_phase28_governance.py`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** 7a59928ddc
**Applied fix:** Added `phase_commits_touching` and
`test_no_phase_twenty_eight_commit_touches_the_ems_request_register`. No `(28)`-scoped commit since
the phase base may touch `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md`, even transiently. This
deliberately does not use the reviewer's endpoint blob comparison against HEAD, because that would
go red on a later phase's reviewed register change. Negative control:
`test_a_phase_twenty_eight_register_edit_is_reported`. Its throwaway history contains a
`docs(28)` edit, a `docs(28-04)` restore and a `docs(29)` edit; the first two are reported and the
third is not. The record cites the new test. The existing docstring of
`test_demo1a_profile_records.py::test_every_profiled_control_has_an_applic_rules_request_row`
("the register stays byte-stable") was left unedited: it is an older file, and the claim is now
enforced by the new test.

## Skipped Issues

None.

## Held for developer

None. No fix needed a changed assertion or a changed pinned constant. See the WR-09 note above
for the one design choice the developer may want to revisit.

## Verification (final runs, one file at a time, each final line verbatim)

Lint: `./.venv/Scripts/python.exe -m ruff check` on each edited `.py` file printed
`All checks passed!`. No edited file contains a CR byte.

- `tests/test_demo1a_phase28_governance.py`: `160 passed in 132.22s (0:02:12)`
- `tests/test_demo1a_w1_diagnosis.py`: `13 passed in 153.14s (0:02:33)`
- `tests/test_demo1a_w1_gate_record.py`: `19 passed in 0.20s`
- `tests/test_demo1a_profile_ancestry.py`: `25 passed in 286.24s (0:04:46)`
- `tests/test_demo1a_phase_governance.py`: `8 passed in 0.44s`
- `tests/test_governance_gate_mutation_kills.py`: `1 failed, 3 passed in 1.71s`. The one failure
  is `test_the_mutation_harness_is_not_vacuous_and_restores_every_module`, the accepted residual
  DI-26-02. Nothing else failed.
- `tests/test_lint_line_length_regression.py`: `8 passed in 1.72s`

The known environmental failures (DI-28-SUITE-01) were not run and not touched:
`tests/test_demo1a_readonly_proof.py` (3 tests) and
`tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`.

---

_Fixed: 2026-09-27T23:59:00Z_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 1_
