---
phase: 07-stream-evidence-readers
plan: 03
subsystem: evidence-readers
tags: [real-git-confinement, citation-resolution, hash-identity, phase-governance, D7-16, D7-17, D7-12, D7-14, T-7-20]

requires:
  - phase: 07-stream-evidence-readers plan 02
    provides: src/hayes_verify/stream_git_object_provider.py, tests/test_stream_git_object_provider.py (capability-boundary half)
provides:
  - tests/test_stream_git_object_provider.py (real-git resolution, hash-identity, and the three confinement gates -- now the complete fixture suite for the provider)
  - tests/test_stream_phase_governance.py (Phase 7's own governance surface, created by this plan)
affects: [phase 07 plans 04-10 (every adapter and reader is now proven against a real-git-verified provider)]

tech-stack:
  added: []
  patterns:
    - "Manifest-derived parametrization: every citation/commit/artifact/abbreviation test is generated from schemas/stream_manifest.json at module-import time, not hand-copied as literals (T-7-33)"
    - "Copy-and-scope-to-the-phase governance surface, mirroring test_aa4_suite_offline.py's sanctioned-import map but scoped to stream_* files, since the four aa4_/test_aa4_-prefixed sweeps never reach this phase (T-7-20)"

key-files:
  created:
    - tests/test_stream_phase_governance.py
  modified:
    - tests/test_stream_git_object_provider.py

key-decisions:
  - "Confinement decoy tests use the AA4 stream's own artifact path and pinned commit (schemas/aa4_one_run_authorization.json @ c40a4eb8) rather than a synthetic path, since AA4's artifacts exist identically at HEAD and at the pinned commit, giving the strongest possible non-vacuity baseline for the redirect comparison"
  - "test_confinement_failure_yields_a_governed_read_never_a_payload asserts REPOSITORY_CONFINEMENT_FAILED on commit_resolution[provider_error] and on each artifact's own provider_error field, since StreamObjectSnapshotProvider's top-level return dict carries no single top-level provider_error key of its own"
  - "_PHASE_SANCTIONED_IMPORTS pins exactly the two files D7-10 named (the provider and its own test file); the third stream_-stemmed file this phase already has, tests/test_stream_portfolio_envelope_schema.py, was independently confirmed to import no network-capable module and is correctly absent from the map"

requirements-completed: []

duration: 70min
completed: 2026-09-01
---

# Phase 7 Plan 03: Real-Git Confinement, Citation Resolution and Phase Governance Summary

**All nine D7-16 citations, three pinned stream commits and six abbreviated OIDs now resolve
through the real provider against this repository's live object store, the RB6G18 hash-identity
claim is proven byte-for-byte, the three CR-02/CR-03-style confinement gates both fired their
positive controls with zero skips, and a new phase-scoped governance file closes the gap the four
`aa4_`-prefix-scoped Phase 5 sweeps leave open for this phase's `stream_*` surface.**

**Note on requirements:** per the orchestrator's correction mid-plan, this plan's frontmatter
`requirements: [ADAPT-01, REF-01]` names requirements this plan *contributes to*, not requirements
it completes. Neither is marked `[x]` in `REQUIREMENTS.md`. Per `07-VALIDATION.md`, ADAPT-01 is
carried by plans 02, 03, 07, 08 and 10; REF-01 by plans 01, 02, 03, 05, 06, 08, 09 and 10.
Completion is settled at phase verification once every contributing plan has landed, not per-plan.

## Performance

- **Duration:** ~70 min
- **Tasks:** 3
- **Files modified:** 2 (1 extended, 1 created)

## Accomplishments

- `tests/test_stream_git_object_provider.py` grown from 29 to 61 tests: 32 new real-git tests
  (Tasks 1 and 2), all passing, all driven against `REPOSITORY_ROOT` with no monkeypatch and no
  decoy repository for the resolution/hash tests, and real decoy repositories under
  `.pytest-temp/` for the three confinement gates.
- `tests/test_stream_phase_governance.py` created: 2 tests, deriving Phase 7's own `stream_*`
  surface from the tree and pinning exactly two sanctioned `subprocess` importers.
- Every parametrization in Task 1 is manifest-derived (read once at module level into
  `_MANIFEST_DATA` and its four derived lists), so a manifest edit that drops a citation shrinks
  the collected test count visibly rather than silently (T-7-33).
- Both confinement-gate positive controls (ambient `GIT_DIR` redirect, injected `core.fsmonitor`
  program execution) fired genuinely in this environment -- 0 skipped across the full 63-test
  combined run.
- The confinement-failure gate and the third-importer gate were each independently demonstrated
  RED against a real, temporarily-defective artifact before being believed, then restored exactly.

## Task Commits

1. **Task 1: Real-git resolution, blob reads and hash identity** - `91ccd9044e` (test)
2. **Task 2: The three confinement gates** - `9b80b77929` (test)
3. **Task 3: Create the phase governance file with the subprocess-confinement gate** - `f9facd952a` (test)

## Files Created/Modified

- `tests/test_stream_git_object_provider.py` -- extended with real-git resolution (9 functions,
  several parametrized), the RB6G18 hash-identity gate, the working-tree-absence gate, and the
  three CR-02/CR-03-style confinement gates
- `tests/test_stream_phase_governance.py` -- new: `_derive_phase_seven_surface`,
  `_PHASE_SANCTIONED_IMPORTS`, two test functions

## Decisions Made

- **Confinement decoys anchor on the AA4 stream, not Ruby/C++.** The AA4 artifact
  (`schemas/aa4_one_run_authorization.json`) exists both at `HEAD` and at the pinned commit
  `c40a4eb8...`, giving `test_ambient_git_dir_cannot_redirect_the_stream_read` a genuine
  independent baseline read to compare the redirected read against, and giving the fsmonitor gate
  a real artifact path to construct the decoy commit against.
- **The confinement-failure test's `provider_error` assertions target the per-field locations that
  actually exist** in `StreamObjectSnapshotProvider`'s return contract
  (`commit_resolution["provider_error"]` and each `artifacts[path]["provider_error"]`), since the
  top-level dict itself carries no single `provider_error` key -- verified by reading the module's
  own `__call__` implementation rather than assumed from the plan text's phrasing.
- **The governance file's derived surface currently includes a third file that carries no
  sanctioned capability**: `tests/test_stream_portfolio_envelope_schema.py` (from plan 07-01)
  matches the `test_stream_` prefix and is correctly picked up by `_derive_phase_seven_surface`,
  but imports no network-capable module, so it does not appear in `_PHASE_SANCTIONED_IMPORTS` --
  confirming the non-vacuity/equality discipline works both ways (a legitimate non-offender is
  silently excluded, not silently admitted).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `PERF102` ruff violation in the confinement-failure test's artifact loop**
- **Found during:** Task 2's own ruff verification step.
- **Issue:** `for artifact_path, artifact_result in snapshot["artifacts"].items():` iterated the
  dict's keys and values but only ever used the value, which ruff's `PERF102` flags.
- **Fix:** Changed to `for artifact_result in snapshot["artifacts"].values():`, matching the
  project's existing lint-clean convention; behavior unchanged.
- **Files modified:** `tests/test_stream_git_object_provider.py` (prior to Task 2's commit -- no
  separate commit needed).
- **Commit:** `9b80b77929`.

**2. [Rule 3 - Blocking] Unused imports (`REPOSITORY_CONFINEMENT_FAILED`, `repository_root_confirmed`) added ahead of Task 2, tripping Task 1's own ruff gate**
- **Found during:** Task 1's own ruff verification step.
- **Issue:** Both names were imported in the same edit pass as Task 1's other test additions,
  anticipating Task 2's confinement gates, but Task 1 alone does not use either -- ruff `F401`.
- **Fix:** Removed both from the import block for Task 1's commit; re-added them when Task 2's
  tests were written, at which point both were genuinely used.
- **Files modified:** `tests/test_stream_git_object_provider.py`.
- **Commit:** `91ccd9044e` (removed), `9b80b77929` (re-added, now used).

---

**Total deviations:** 2 auto-fixed (Rule 1 lint fix, Rule 3 import-ordering correction), both
self-caught during each task's own verification step, both landed before that task's own commit.
**Impact on plan:** Neither changes behavior, scope, or test coverage. No architectural changes,
no package installs, no auth gates encountered.

## Issues Encountered

None beyond the two auto-fixed items above. One environment note: a bare
`./.venv/Scripts/python.exe -c "..."` one-liner used during the RED-observation step was blocked
by the sandbox's auto-mode classifier when chained with a `cp` command in one compound Bash call;
the RED observations were instead performed with the `Edit` tool directly against the source file
(disable-observe-restore), which produced the same evidence with no loss of rigor.

## RED Observations (ROADMAP criterion 3 / CLAUDE.md's "observed red before believed")

**1. The nine-citation parametrized test, observed RED against a single-character manifest mutation
(Task 1's own acceptance criterion):**

- `schemas/stream_manifest.json`'s `cpp3` stream's `review_git_blob_oid` citation `object_name` was
  changed by one trailing character (`...fe4291` -> `...fe4292`), leaving `recorded_form`
  untouched.
- `tests/test_stream_git_object_provider.py::test_every_manifest_citation_resolves_with_the_recorded_object_type`
  was run in isolation with `-v` and observed: **8 passed, 1 failed** -- the failing instance was
  exactly `[cpp3:review_git_blob_oid]`, with the assertion diff showing the mutated digit.
- The manifest was restored immediately after; `git diff --quiet -- schemas/stream_manifest.json`
  confirmed exact restoration before either was committed.

**2. `test_confinement_failure_yields_a_governed_read_never_a_payload`, observed RED against the
provider with its `repository_root_confirmed` guard removed (Task 2's own acceptance criterion):**

- The guard's `if not repository_root_confirmed(repository_root):` line was changed to
  `if False:  # TEMP-RED-OBSERVATION` at both call sites the test's assertions depend on
  (`resolve_object` and `read_blob_at`, inside `src/hayes_verify/stream_git_object_provider.py`).
- Run in isolation, the test **failed**: `AssertionError: assert None == 'REPOSITORY_CONFINEMENT_FAILED'`
  at the `commit_resolution["provider_error"]` assertion -- with the guard gone, `resolve_object`
  against a non-repository directory returned `NOT_FOUND`/`provider_error: None` instead of
  classifying the confinement failure.
- Both guards were restored immediately after; `git diff --quiet -- src/hayes_verify/stream_git_object_provider.py`
  confirmed exact restoration before either was committed.

**3. The subprocess-confinement gate, observed RED against a third importer (Task 3's own
acceptance criterion):**

- A temporary file, `src/hayes_verify/stream_scratch_control.py`, containing only
  `import subprocess`, was created (no `stream_*` file besides the two sanctioned ones existed on
  the phase surface at the time, per the plan's own contingency instruction).
- `tests/test_stream_phase_governance.py::test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module`
  was run in isolation and **failed**:
  `AssertionError: ... Newly found or widened: {'src/hayes_verify/stream_scratch_control.py': frozenset({'subprocess'})}`.
- The scratch file was deleted immediately after; `git status --porcelain -- src/hayes_verify/stream_scratch_control.py`
  confirmed it was gone before either test file was committed.

## Verification Performed

**Full-suite baseline, re-measured before editing:** 816 passed, 0 failed (matching 07-02's own
post-plan count exactly). **After all three tasks:** **850 passed, 0 failed, 0 skipped**
(816 + 34: 32 from Task 1/2's provider extensions, 2 from Task 3's new governance file).

**Task-scoped runs, all confirmed passing:**
- `tests/test_stream_git_object_provider.py -x` -> **61 passed** (floor was 51 after Task 2; 58
  after Task 1 alone, floor was 48).
- `tests/test_stream_git_object_provider.py::test_every_manifest_citation_resolves_with_the_recorded_object_type -x`
  -> exactly **9 passed**, one per D7-16 citation, individually named.
- `tests/test_stream_git_object_provider.py::test_the_ruby_cited_blob_hash_matches_the_hash_that_record_states -x`
  -> **1 passed**.
- `tests/test_stream_phase_governance.py -x` -> **2 passed** (floor was 2).
- `tests/test_stream_git_object_provider.py tests/test_stream_phase_governance.py -x` -> **63
  passed** (floor was 53).

**Zero skips, both positive controls fired:** `pytest -rs tests/test_stream_git_object_provider.py`
reported **0 skipped** across all 61 tests -- both
`test_ambient_git_dir_cannot_redirect_the_stream_read`'s and
`test_injected_fsmonitor_config_cannot_execute_a_program`'s positive controls genuinely fired in
this environment (neither reported "gate unprovable"), unlike Phase 2's own equivalent gate, which
`.planning/STATE.md`'s W-1 records skipping once in four full-suite runs. This plan's own
combined and full-suite runs (above) also show 0 skipped.

**Working-tree absence, confirmed not merely asserted:**
`git ls-files --error-unmatch generated/ruby-benchmark/rb6g18/certification/rb6g18_final_closure_certification.json`
returned exit **1** (`error: pathspec ... did not match any file(s) known to git`), and a direct
`ls` on both non-AA4 artifact paths confirmed neither exists under `REPOSITORY_ROOT` at `HEAD`.
`test_a_stream_artifact_is_not_read_from_the_working_tree` then confirms the pinned-commit reads
still succeed for both.

**RB6G18 hash identity, independently re-measured outside the test too:**
`git cat-file blob 19dea0ade119f5ae04f29240300bd2177493f38b | sha256sum` ->
`cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76`, matching both the record's own
`published_closure.raw_git_blob_sha256` field and the plan's literal expected digest exactly.

**Phase 2/5 golden-artifact sweep, confirmed unaffected by the new files:**
`tests/test_aa4_git_object_provider.py tests/test_aa4_suite_structural_map.py
tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -x` -> **69 passed**.

**D-01 pin:** `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0 -- no
dependency added, no config changed.

**No stray subprocess import:** `grep -v '^#' tests/test_stream_phase_governance.py | grep -c "^import subprocess"`
-> `0`.

**Ruff:** `./.venv/Scripts/python.exe -m ruff check tests/test_stream_git_object_provider.py` and
the same command against `tests/test_stream_phase_governance.py` both report `All checks passed!`
(after the one PERF102 auto-fix above). Neither `ruff check --fix` nor a repo-wide
`ruff check src tests` was run at any point (T-1-11).

**Protected-worktree baseline:** `git status --porcelain | wc -l` measured **255** both before this
plan's first edit and after its final commit (7 modified tracked, 248 untracked Wave 2D paths) --
unchanged, matching every prior plan's own attestation in this phase.

**No file written outside `.pytest-temp/`:** `git status --porcelain -- .pytest-temp` printed
nothing tracked at any point during Task 2's confinement-gate work.

## Known Stubs

None. Every test added is a real, driving test against real code and (for the confinement gates)
real throwaway git repositories under `.pytest-temp/`. No placeholder assertions, no hardcoded
empty expected values.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, or file-access pattern beyond what
its own `<threat_model>` already registers (T-7-03, T-7-04, T-7-05, T-7-32, T-7-06, T-7-20, T-7-33,
T-7-31, T-7-13, T-7-34), all of which are disposed above with named enforcing checks that now
genuinely exist in the tree and were, where the plan required it, observed failing first.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- `src/hayes_verify/stream_git_object_provider.py`'s fixture suite is now complete: capability
  boundary (07-02) plus real-git resolution, hash identity, and confinement (07-03). Plans 07-04
  through 07-08's three pure adapters can wire against it with full confidence in the provider's
  own correctness.
- `tests/test_stream_phase_governance.py` exists for plans 07-06, 07-09 and 07-10 to extend as the
  phase's `stream_*` surface grows; each should re-derive the surface and re-check the pinned
  sanctioned-imports mapping rather than hand-editing a count.
- No blockers. Full suite green at 850, 0 failed, 0 skipped.

## Self-Check

- FOUND: `tests/test_stream_git_object_provider.py`
- FOUND: `tests/test_stream_phase_governance.py`
- FOUND: commit `91ccd9044e`
- FOUND: commit `9b80b77929`
- FOUND: commit `f9facd952a`

## Self-Check: PASSED

---
*Phase: 07-stream-evidence-readers*
*Completed: 2026-09-01*
