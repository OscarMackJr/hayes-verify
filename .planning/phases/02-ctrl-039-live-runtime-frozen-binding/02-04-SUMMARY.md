---
phase: 02-ctrl-039-live-runtime-frozen-binding
plan: 04
subsystem: testing
tags: [pytest, jsonschema, governed-envelope, frozen-binding, ctrl-039, d2-04, fixture-suite]
dependency-graph:
  requires:
    - "schemas/aa4_ctrl039_target_binding.json (plan 02-01) -- the committed frozen tuple + reviewer identity read by the single pinning test"
    - "schemas/aa4_governed_result.schema.json's widened check enum (plan 02-01) -- every record in this suite validates against it"
    - "hayes_verify.aa4_git_object_provider.GitObjectSnapshotProvider (plan 02-02) -- injected, unstubbed, only in the pinning test"
    - "src/hayes_verify/aa4_live_runtime.py (plan 02-03) -- the full public surface under test"
  provides:
    - "tests/test_aa4_live_runtime.py -- 63 tests proving RUNTIME-01..06, D2-03, and D-11 behaviourally"
    - "the phase's single D2-04 pinning test, test_frozen_binding_matches_target_tuple"
  affects:
    - "plan 02-05 (structural gates: import-closure purity, no-target-literal sweep in the runtime module, and test_target_literals_confined_to_the_single_pinning_test which reads THIS file with ast and enforces the D2-04 boundary permanently)"
    - "plan 02-06 (the RUNTIME-02 code-inspection checkpoint reads this suite's test_binding_and_live_source_are_not_interchangeable and test_binding_and_live_source_share_no_mutable_state as its fixture-half evidence)"
tech-stack:
  added: []
  patterns:
    - "_build(**overrides) single call site validates every returned record with Draft202012Validator before returning, so 'schema-valid before field assertions' is true by construction, matching tests/test_aa4_github_app_launcher.py:101-110's idiom"
    - "_fixture_snapshot(**overrides)/_fixture_target(**overrides) carry obviously-synthetic defaults (REPO-999, example-org/example-repo, forty 'a' characters, FIXTURE_SCOPE, fixture-reviewer) so every test but one proves round-trip against values that differ from the tuple of record"
    - "parametrize with an (input, expected_outcome) tuple rather than a bare input list, when a non-vacuity control must be pytest's own reported passed-count rather than an in-body assertion (test_operator_reviewer_collision_blocks)"
key-files:
  created:
    - tests/test_aa4_live_runtime.py
  modified:
    - src/hayes_verify/aa4_live_runtime.py
decisions:
  - "_check_revision_match's malformed-revision guard changed from a bare truthiness check (not supplied_revision) to a stripped-truthiness check (not supplied_revision.strip()), matching the sibling _check_identity_collision's own .strip() pattern -- a whitespace-only supplied_revision was being classified as a verified RUNTIME_TARGET_REVISION_MISMATCH rather than the could-not-verify RUNTIME_SUPPLIED_REVISION_MALFORMED, which is exactly the D-11 conflation this project exists to catch (Rule 1 bug fix, discovered while writing this plan's own explicitly-specified test_malformed_supplied_revision_is_its_own_code)"
  - "test_operator_reviewer_collision_blocks parametrized over (operator_login, expect_collision) tuples including a fifth, non-colliding control case, rather than a bare 4-value list plus an in-body control assertion -- makes the plan's 'reported as at least 5 passed' criterion literally pytest's own collected/passed count, not something a reader has to infer from reading the test body"
  - "module docstring rephrased to describe D2-04's boundary without repeating the literal target values -- the values belong only inside test_frozen_binding_matches_target_tuple's own docstring and body, per the plan's own AST confinement acceptance criterion"
metrics:
  duration: 21min
  tasks_completed: 3
  files_changed: 2
  completed: 2026-08-28
---

# Phase 2 Plan 4: CTRL-039 Behavioural Fixture Suite Summary

Wrote `tests/test_aa4_live_runtime.py` (725 lines, 63 tests): the behavioural fixture suite proving
every governed-stop path RUNTIME-01 through RUNTIME-06 must take, containing the phase's single
D2-04 pinning test that reads this repository's own committed blob through the real
`GitObjectSnapshotProvider`, and every other test proving round-trip/fail-closed behaviour against
synthetic fixture tuples only. Discovered and fixed one genuine D-11-class bug in
`aa4_live_runtime.py` along the way: a whitespace-only supplied revision was being reported as a
verified mismatch rather than a could-not-verify malformed-input stop.

## What Was Built

**Task 1 — Scaffold, compliant control, the pinning test, and drift detection.** Module docstring
(mirroring `tests/test_aa4_github_app_launcher.py:1-12`'s framing, describing D2-04's boundary
without repeating the literal values), `_validator()` reusing the `encoding="utf-8-sig"` idiom,
`_fixture_target`/`_fixture_snapshot`/`_provider`/`_operator`/`_raising_provider`/
`_compliant_provenance` fixture builders, and `_build(**overrides)` — the single call site every
behavioural test uses, which validates the returned record against
`schemas/aa4_governed_result.schema.json` before returning it. Seven tests:
`test_compliant_inputs_yield_ready_static` (the suite-wide non-vacuity control),
`test_reconstruction_reports_whatever_is_committed` (round-trip against two differently-valued
synthetic snapshots), `test_frozen_binding_matches_target_tuple` (**the single D2-04 pinning
test**, injecting the real `GitObjectSnapshotProvider` with no stub),
`test_artifact_absent_from_head_blocks`, `test_artifact_drift_between_head_and_worktree_blocks`
and `test_unrelated_repository_dirt_is_not_a_stop` (both halves of D2-03), and
`test_unparsable_artifact_blocks` (six-way parametrized malformation coverage).

**Task 2 — RUNTIME-02/RUNTIME-03: distinct constructs, no dispatch, no tuple parameter.**
`test_binding_and_live_source_are_not_interchangeable` (both refusal directions, both acceptance
directions, disjoint field names — four independent assertions), `test_binding_and_live_source_
share_no_mutable_state` (no `__dict__`, `AttributeError` on `setattr`, no shared mutable member
across two independently-constructed instances of each type), `test_passing_a_binding_as_the_
live_source_blocks_by_name` (the governance-level consequence of substitution),
`test_dispatcher_is_never_invoked` (parametrized over six methods including the accepted `GET`
path, injecting a `pytest.fail`-raising dispatcher), `test_build_function_signature_has_no_tuple_
parameter` (exact six keyword-only parameter names, disjoint from nine tuple-bearing names), and
`test_supplied_revision_is_compared_never_adopted`.

**Task 3 — RUNTIME-04/05/06 and the precedence invariant.**
`test_revision_mismatch_blocks_with_named_reason` (mismatch plus a matching-revision
`READY_STATIC` control, and a check that the reason detail never restates the committed
revision), `test_malformed_supplied_revision_is_its_own_code` (six malformed shapes including
whitespace-only, which surfaced the bug fixed in this task), `test_non_get_request_rejected` (six
methods including lowercase `"get"`, plus a `GET` `READY_STATIC` control),
`test_malformed_evidence_request_is_its_own_code` (dict, tuple, and malformed-`EvidenceRequest`
shapes — never duck-typeable), `test_operator_reviewer_collision_blocks` (exact/case/whitespace/
both-differing collisions plus a distinct-operator control, parametrized to report five passed),
`test_operator_reviewer_identities_never_appear_verbatim_in_record`,
`test_absent_operator_identity_is_could_not_verify_not_a_pass` (six malformed-identity shapes,
each asserting the malformed code's precedence index is below every verified-and-failed code),
`test_git_object_provider_exception_is_converted` / `test_operator_identity_provider_exception_
is_converted` and their non-dict-result counterparts, `test_primary_reason_precedence_is_frozen`
(exact 10-entry could-not-verify / 4-entry verified-and-failed split), and
`test_simultaneous_stops_resolve_by_precedence` (four simultaneous stops resolved end to end).

## The One Bug Found and Fixed

`src/hayes_verify/aa4_live_runtime.py`'s `_check_revision_match` guarded against a malformed
`supplied_revision` with `not isinstance(supplied_revision, str) or not supplied_revision` —
truthiness, not `.strip()`. A whitespace-only string (`"   "`) is truthy, so it fell through to
the comparison branch and was reported as `RUNTIME_TARGET_REVISION_MISMATCH` (verified-and-failed)
rather than `RUNTIME_SUPPLIED_REVISION_MALFORMED` (could-not-verify) — the sibling
`_check_identity_collision` already used `.strip()` for exactly this reason. This surfaced while
writing this plan's own explicitly-specified `test_malformed_supplied_revision_is_its_own_code`
parametrization, which names `"   "` as one of its six cases. Fixed by changing the guard to
`not supplied_revision.strip()`, one line, verified against the full 238-test suite with no
regressions.

## Verification Results

- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py -q` → 63 passed (collected
  count exceeds the plan's ≥55 floor).
- `./.venv/Scripts/python.exe -m pytest -q` → 238 passed (175 baseline + 63 new), throughout every
  task and after the source fix.
- `./.venv/Scripts/python.exe -m ruff check tests/test_aa4_live_runtime.py
  src/hayes_verify/aa4_live_runtime.py` → clean, after every task.
- `test_frozen_binding_matches_target_tuple` passed against the real committed blob at HEAD via
  `GitObjectSnapshotProvider()` — `repository_registry_identity`, `repository_identity`,
  `immutable_repository_revision`, `scope`, and `reviewer_identity` all matched the tuple of
  record, and `binding_source_ref == "HEAD"`.
- AST confinement (this plan's own in-task enforcement of D2-04, re-run after every task): the
  five target-literal needles appear only inside `test_frozen_binding_matches_target_tuple`'s
  line span, **227–248** at time of writing. Two near-misses were caught and fixed during
  authoring: the module docstring originally repeated the literal values in prose (rephrased to
  avoid them), and one operator-identity malformation fixture originally used
  `["jo2082"]` as a non-string-login example (changed to `["fixture-reviewer"]`).
- `test_compliant_inputs_yield_ready_static` passed; `READY_STATIC` appears 6 times in the file
  (≥4 required).
- `test_dispatcher_is_never_invoked` reported 6 passed, including the accepted `"GET"` case.
- `test_non_get_request_rejected` reported 6 passed, including lowercase `"get"` as a distinct
  case from `"GET"`.
- `test_operator_reviewer_collision_blocks` reported 5 passed (exact/case/whitespace/both-differing
  collisions plus the distinct-operator `READY_STATIC` control, each its own parametrization).
- `test_absent_operator_identity_is_could_not_verify_not_a_pass` reported 6 passed.
- Both halves of D2-03 passed: `test_artifact_drift_between_head_and_worktree_blocks` and
  `test_unrelated_repository_dirt_is_not_a_stop`.
- No test wrote to the repository: `git status --porcelain -- schemas/aa4_ctrl039_target_binding.json`
  printed nothing after the full run, both mid-plan and after the final commit. Modified/untracked
  counts returned to exactly **7 modified / 248 untracked** (the pre-phase baseline) once all three
  task commits landed — the transient 8th/9th modified-file count observed mid-plan was the
  uncommitted source fix and the in-progress test file, both now committed.
- `git diff --quiet -- pyproject.toml` → exit 0 (byte-unchanged, zero packages installed).

## Task Commits

1. **Task 1: Suite scaffold, fixture builders, the compliant control, the single pinning test, and
   drift detection** — `6be3d8c73e` (test)
2. **Task 2: RUNTIME-02 and RUNTIME-03 — distinct constructs, no substitution, no dispatch, no
   tuple parameter** — `2decf3b1f7` (test)
3. **Task 3: RUNTIME-04, RUNTIME-05, RUNTIME-06 and the precedence invariant** — `3d1df76e49`
   (fix + test, combined because the source fix was required for this task's own
   `test_malformed_supplied_revision_is_its_own_code` to pass as the plan specifies it)

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Whitespace-only supplied revision misclassified as a verified mismatch**
- **Found during:** Task 3, while writing `test_malformed_supplied_revision_is_its_own_code`
- **Issue:** `_check_revision_match` used `not supplied_revision` (truthiness) rather than
  `not supplied_revision.strip()`, so `"   "` passed the malformed-input guard and was compared
  against the frozen revision, producing `RUNTIME_TARGET_REVISION_MISMATCH` instead of
  `RUNTIME_SUPPLIED_REVISION_MALFORMED` — a could-not-verify condition reported as verified-and-
  failed, the precise class of defect D-11 and Phase 1's Finding A exist to prevent.
- **Fix:** Changed the guard to `not isinstance(supplied_revision, str) or not
  supplied_revision.strip()`, matching the sibling `_check_identity_collision`'s existing pattern.
- **Files modified:** `src/hayes_verify/aa4_live_runtime.py` (one line)
- **Verification:** `test_malformed_supplied_revision_is_its_own_code[   ]` passes; full 238-test
  suite green; no other test's behaviour changed (no prior test exercised whitespace-only
  revisions).
- **Committed in:** `3d1df76e49` (Task 3 commit)

**2. [Rule 1 - Defect] D2-04 boundary violations caught and corrected during authoring, not after**
- **Found during:** Task 1 and Task 3, running this plan's own AST confinement acceptance
  criterion after each task
- **Issue:** The module docstring's first draft explained D2-04 by repeating the five literal
  target values in prose; and one `test_absent_operator_identity_is_could_not_verify_not_a_pass`
  parametrization used `["jo2082"]` as an example non-string login value. Both are occurrences of
  a target literal outside the single pinning test's line span, exactly what D2-04 forbids.
- **Fix:** Rephrased the docstring to reference "the tuple of record" without restating it
  (pointing readers to the pinning test's own docstring instead), and changed the fixture value to
  `["fixture-reviewer"]`, which exercises the identical non-string-login code path without
  spelling the reviewer identity.
- **Files modified:** `tests/test_aa4_live_runtime.py`
- **Verification:** The plan's own AST confinement command (re-run after every task) returned `[]`
  in the final state.
- **Committed in:** `6be3d8c73e` (docstring) and `3d1df76e49` (fixture value)

---

**Total deviations:** 2 auto-fixed (1 Rule 1 bug fix in source, 1 Rule 1 self-correction of the
new test file's own D2-04 compliance during authoring).
**Impact on plan:** Both were caught and fixed before any commit landed with the defect present;
neither required scope beyond this plan's own file list plus the one-line source correction the
plan's own explicitly-specified test required to pass honestly.

## Issues Encountered

None beyond the two items documented above as deviations.

## Threat Model Enforcement Check

Per this plan's own `<threat_model>`, every `mitigate` row names an executable check, all
confirmed present and passing in this plan's own file:

- **T-2-14** (vacuous governed-stop tests): `test_compliant_inputs_yield_ready_static` plus the
  in-test `READY_STATIC` controls in `test_revision_mismatch_blocks_with_named_reason`,
  `test_non_get_request_rejected`, and `test_operator_reviewer_collision_blocks` — 6 `READY_STATIC`
  occurrences total, ≥4 required.
- **T-2-15** (a second literal-naming test): the AST confinement check, re-run after every task,
  found and forced correction of two near-miss occurrences before they could land; final state is
  clean. Plan 02-05 makes this permanent.
- **T-2-16** (live run / network / GitHub App use): every provider in this file is a module-local
  closure except the one pinning test, which injects `GitObjectSnapshotProvider` — the only
  capability it has is the three read-only git verbs plan 02-02 already proved allowlisted.
- **T-2-34** (editing the committed artifact to construct drift): `git status --porcelain --
  schemas/aa4_ctrl039_target_binding.json` printed nothing after every task's full run and after
  the final commit; the drift condition is constructed as a stub snapshot dict throughout.
- **T-2-35** (unvalidated record asserted on): `_build` validates with `Draft202012Validator`
  before returning; every behavioural test obtains its record from `_build`.
- **T-2-11** (could-not-verify recorded as verified-and-failed or a pass):
  `test_absent_operator_identity_is_could_not_verify_not_a_pass` and
  `test_simultaneous_stops_resolve_by_precedence` prove the ordering end to end; this task also
  found and fixed a real instance of this exact defect class in the revision check (see
  Deviations above).
- **T-2-13** (evidence request reaching a dispatcher): `test_dispatcher_is_never_invoked` proved
  across six methods including the accepted `GET` path.
- **T-2-29** (binding/live-source substitution): `test_binding_and_live_source_are_not_
  interchangeable`, `test_binding_and_live_source_share_no_mutable_state`, and
  `test_passing_a_binding_as_the_live_source_blocks_by_name` all pass. The human half (RUNTIME-02's
  code-inspection checkpoint) remains plan 02-06's responsibility, not this plan's.
- **T-2-10** (target tuple entering via a caller parameter):
  `test_build_function_signature_has_no_tuple_parameter` and
  `test_supplied_revision_is_compared_never_adopted` both pass.
- **T-2-30** (information disclosure of the frozen tuple or a compared identity):
  `test_operator_reviewer_identities_never_appear_verbatim_in_record` and the revision-detail
  assertion in `test_revision_mismatch_blocks_with_named_reason` both pass.
- **T-1-28** (interpreter binding): every command in this session used
  `./.venv/Scripts/python.exe` exclusively.
- **T-1-11** (protected worktree): no `git clean`/`reset`/`stash`/`checkout --` was run; `ruff
  check` was scoped to exactly the two files this plan touched; modified/untracked counts returned
  to the 7/248 baseline after the final commit.
- **T-2-SC** (package installs): zero packages installed; `git diff --quiet -- pyproject.toml`
  confirmed byte-unchanged.

## Self-Check: PASSED

- FOUND: tests/test_aa4_live_runtime.py
- FOUND: commit 6be3d8c73e (Task 1)
- FOUND: commit 2decf3b1f7 (Task 2)
- FOUND: commit 3d1df76e49 (Task 3)
