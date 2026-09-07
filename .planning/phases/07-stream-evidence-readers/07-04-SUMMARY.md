---
phase: 07-stream-evidence-readers
plan: 04
subsystem: evidence-readers
tags: [pure-adapter, PORT_AA4, ADAPT-03, D7-07, D7-08, D7-09, D7-11, D7-13, read-dont-recompute]

requires:
  - phase: 07-stream-evidence-readers plan 01
    provides: schemas/stream_portfolio_envelope.schema.json, schemas/stream_manifest.json
  - phase: 07-stream-evidence-readers plan 02
    provides: src/hayes_verify/stream_git_object_provider.py (StreamObjectSnapshotProvider)
  - phase: 07-stream-evidence-readers plan 03
    provides: tests/test_stream_git_object_provider.py (real-git + confinement fixture suite), tests/test_stream_phase_governance.py
provides:
  - src/hayes_verify/stream_adapter_aa4.py (the AA4 stream adapter -- pure decision module, one portfolio envelope)
  - tests/test_stream_adapter_aa4.py (ADAPT-03's behaviour gates, 15 tests)
affects: [phase 07 plans 05-10 (07-05/07-06 reproduce this exact shape for Ruby/C++; 07-07 adds the continuous purity/non-import gates cited here by forward citation; 07-08/07-09/07-10 wire this adapter into the reader)]

tech-stack:
  added: []
  patterns:
    - "PORT_<STREAM>_-namespaced reason vocabulary with a frozen PRIMARY_REASON_PRECEDENCE tuple, iterated to build reasons -- ordering structural, not incidental (mirrors aa4_real_evidence.py:836-842)"
    - "Pinned commit and artifact paths declared as the adapter's own Final constants, deliberately duplicating schemas/stream_manifest.json's data rather than reading it (this module is pure); cross-checked against the manifest by a dedicated test"
    - "read_state derived solely from whether any reason is present, never consulting stream_recorded_state -- the D7-08 conflation guard, observed red before being believed"
    - "_walk_dotted_field distinguishes 'field present with a falsy value' from 'field absent' by key membership, never truthiness -- required for consumed: false and executions: 0 to transcribe correctly"

key-files:
  created:
    - src/hayes_verify/stream_adapter_aa4.py
    - tests/test_stream_adapter_aa4.py

key-decisions:
  - "PINNED_COMMIT and ARTIFACT_PATHS declared as literal Final constants inside the pure adapter, matching schemas/stream_manifest.json's own aa4 entry but not derived from it -- the adapter cannot read files, so this is deliberate, checked duplication, not drift. test_module_constants_match_the_manifest_pinned_values is the added cross-check."
  - "anchor_status's two manifest-pinned fields (anchoring_worktree, anchoring_worktree_measured_utc) are read from the same snapshot['anchor'] dict the seam returns, rather than from a second seam or a direct file read -- the test's _real_seam() wrapper injects them into the real provider's own anchor dict before handing it to the adapter, keeping the adapter's Protocol contract at exactly one zero-argument seam."
  - "Detail accumulation per reason code uses a list-valued dict (via a local _record helper) rather than aa4_real_evidence.py's dict-additive _merge_detail, since this adapter has no per-check identity to merge across -- multiple artifacts or fields contributing the same code append to that code's own list instead of overwriting."
  - "The module docstring's early draft named the sibling provider module by its literal filename; Task 1's own acceptance criterion (grep -c stream_git_object_provider prints 0) caught this in self-verification and it was rephrased to describe the module by role only, before the task's commit."

requirements-completed: [ADAPT-03]

duration: 55min
completed: 2026-09-01
---

# Phase 7 Plan 04: The AA4 Stream Adapter Summary

**The AA4 stream adapter reads 0 executions, an expired/unconsumed authorization, and D8's five
gap dispositions (including the one still explicitly open) straight from the committed git objects
at the pinned commit, transcribing every value with no recomputation, no internal-consistency
check, and no curation -- and its own `read_state` stays `RESOLVED` even while every recorded value
it carries says the stream itself is blocked by design.**

**Note on requirements:** per this plan's own frontmatter and the orchestrator's bookkeeping rule,
`ADAPT-03` is a requirement this plan *contributes to*, not one it completes -- it is also carried
by plan 07-07. `REQUIREMENTS.md` is left untouched (no `[x]` marks); completion is settled at phase
verification once every contributing plan has landed.

## Performance

- **Duration:** ~55 min
- **Tasks:** 2
- **Files created:** 2

## Accomplishments

- `src/hayes_verify/stream_adapter_aa4.py` created: a pure decision module whose transitive import
  closure is exactly `{__future__, typing}` (`assert_pure` verbatim), declaring six `PORT_AA4_`
  reason codes with a frozen precedence tuple and transcribing five named `(artifact_path,
  field_path)` pairs -- including the one `explicitly still open` gap disposition -- with no
  comparison, arithmetic, or internal-consistency assertion against any of them (D7-13).
- `tests/test_stream_adapter_aa4.py` created: 15 tests, 8 driven by the real
  `StreamObjectSnapshotProvider` against the live object store (no monkeypatch) and 6 driven by
  hand-built snapshot dicts, one per `PORT_AA4_` code, each asserting the exact `primary_reason`
  string.
- The D7-08 conflation guard (`read_state` must never be derived from `stream_recorded_state`) was
  observed genuinely RED against a deliberately conflating variant of the adapter before the module
  was restored exactly and the guard test was believed.

## Task Commits

1. **Task 1: Author the AA4 stream adapter** - `5f3693def5` (feat)
2. **Task 2: Gate ADAPT-03's behaviour** - `bd6229c49d` (test)

## Files Created

- `src/hayes_verify/stream_adapter_aa4.py` -- `build_aa4_stream_envelope`, six `PORT_AA4_` reason
  constants, `PRIMARY_REASON_PRECEDENCE`, `RECORDED_STATE_SOURCES`, `PINNED_COMMIT`,
  `ARTIFACT_PATHS`, `StreamSnapshotSeam` Protocol
- `tests/test_stream_adapter_aa4.py` -- positive-path tests against the real provider, six
  one-per-code BLOCKED tests, a manifest cross-check test, and a precedence-set self-check

## Decisions Made

See frontmatter `key-decisions`. The two worth restating in prose:

- **The pinned commit and four artifact paths are the adapter's own literal constants**, not read
  from `schemas/stream_manifest.json` -- this module cannot read files at all, by design (D7-09).
  `test_module_constants_match_the_manifest_pinned_values` closes the gap that duplication would
  otherwise open, asserting the two copies agree.
- **`anchoring_worktree` / `anchoring_worktree_measured_utc` arrive through the same snapshot dict**
  the seam returns, injected into the real provider's own `anchor` sub-dict by the test's
  `_real_seam()` wrapper (a `git worktree` read is deliberately never on this phase's git-verb
  allowlist -- D7-02/D7-10's own rationale). The adapter's `Protocol` stays exactly one
  zero-argument callable; no second seam was added.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] Module docstring named the sibling provider module by its literal
filename, tripping this plan's own no-literal-mention acceptance criterion**

- **Found during:** Task 1's own acceptance-criteria self-verification
  (`grep -v '^#' src/hayes_verify/stream_adapter_aa4.py | grep -c "stream_git_object_provider"`
  printed `1`, not the required `0`).
- **Issue:** The first docstring draft read "It never imports
  `src/hayes_verify/stream_git_object_provider.py` -- the sibling module that is this phase's one
  deliberately impure provider -- by name or otherwise," which names the provider's exact filename
  in prose. This is the same D3-13/CR-03 lesson `aa4_real_evidence.py`'s own docstring names: an
  offender-literal sweep greps the whole file's text, not only its import statements, so naming a
  forbidden module in prose fails identically to a real import.
- **Fix:** Rephrased to describe the sibling module by role only ("this phase's one deliberately
  impure sibling provider module"), with no filename. Re-ran the grep: `0`.
- **Files modified:** `src/hayes_verify/stream_adapter_aa4.py` (before Task 1's own commit -- no
  separate commit needed).
- **Commit:** `5f3693def5`.

---

**Total deviations:** 1 auto-fixed (Rule 3, self-caught during the task's own acceptance-criteria
verification, landed before that task's commit). No architectural changes, no package installs, no
auth gates encountered.

## Issues Encountered

None beyond the one auto-fixed item above.

## RED Observation (this plan's own required non-vacuity demonstration)

**`test_the_recorded_state_being_blocked_does_not_make_the_read_state_blocked`, observed RED
against a deliberately conflating variant of the adapter (Task 2's own acceptance criterion):**

A branch was added, via `Edit`, directly after `read_state`'s real derivation in
`src/hayes_verify/stream_adapter_aa4.py`:

```python
read_state = "RESOLVED" if not reasons else "BLOCKED"
for _entry in stream_recorded_state:  # TEMP-RED-OBSERVATION
    if _entry["field_path"] == "status" and _entry["value"] == "expired":
        read_state = "BLOCKED"
```

Run in isolation (`-v`), the test **failed**:

```
AssertionError: assert 'BLOCKED' == 'RESOLVED'
  - RESOLVED
  + BLOCKED
tests\test_stream_adapter_aa4.py:211: AssertionError
```

The branch was removed immediately after via a second `Edit` restoring the exact prior text;
`git diff --quiet -- src/hayes_verify/stream_adapter_aa4.py` confirmed exact restoration against
the committed Task 1 state before Task 2's commit was made.

## Verification Performed

**Full-suite baseline, re-measured before editing:** 850 passed, 0 failed, 0 skipped (matching
07-03's own post-plan count exactly). **After both tasks:** **865 passed, 0 failed, 0 skipped**
(850 + 15, exactly the new test file's own count).

**Task-scoped runs, all confirmed passing:**
- `tests/test_stream_adapter_aa4.py -x` -> **15 passed** (floor was 13).
- `tests/test_stream_adapter_aa4.py tests/test_stream_phase_governance.py -x` -> **17 passed**
  (floor was 15).
- `tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py
  tests/test_aa4_suite_offline.py -x` -> **46 passed** (unaffected by the new files, per the D5-16
  naming discipline both new filenames were chosen against).

**Acceptance-criteria commands, all confirmed:**
- `assert_pure(Path('src/hayes_verify/stream_adapter_aa4.py'), 'hayes_verify.stream_adapter_aa4')`
  prints `pure`.
- `PRIMARY_REASON_PRECEDENCE` has length `6`, all entries `PORT_AA4_`-prefixed: `6 True`.
- `grep -v '^#' src/hayes_verify/stream_adapter_aa4.py | grep -c "stream_git_object_provider"`
  prints `0` (after the one auto-fix above).
- All six `PORT_AA4_` codes confirmed by inspection to appear in a positive `==` equality
  assertion in `tests/test_stream_adapter_aa4.py` (never only inside a negated one); grep count of
  the `PORT_AA4_` substring is `12`.

**D-01 pin:** `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0 -- no
dependency added, no config changed.

**Ruff:** `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/stream_adapter_aa4.py` and the
same command against `tests/test_stream_adapter_aa4.py` both report `All checks passed!`. Neither
`ruff check --fix` nor a repo-wide `ruff check src tests` was run at any point (T-1-11).

**Interpreter binding:** every command in this plan invoked `./.venv/Scripts/python.exe` explicitly;
no bare `python` was run (T-1-28).

**Protected-worktree baseline:** `git status --porcelain | wc -l` measured **255** both before this
plan's first edit and after its final task commit (7 modified tracked, 248 untracked Wave 2D
paths) -- unchanged, matching every prior plan's own attestation in this phase.

## Known Stubs

None. Both hand-built synthetic snapshots in the test file drive the real adapter code path with
real (if minimal) field values matching what the committed records actually carry; no placeholder
assertions, no hardcoded empty expected values in the source module.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern, or schema
change at a trust boundary beyond what its own `<threat_model>` already registers (T-7-35, T-7-36,
T-7-37, T-7-14, T-7-15, T-7-21, T-7-38, T-7-13), all disposed above with named enforcing checks that
now genuinely exist in the tree, most already observed failing first per this plan's own
requirement.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- `src/hayes_verify/stream_adapter_aa4.py` and `tests/test_stream_adapter_aa4.py` establish the
  exact shape plans 07-05 (Ruby) and 07-06 (C++) copy: the `StreamSnapshotSeam` Protocol, the
  `PORT_<STREAM>_` reason vocabulary and precedence-tuple discipline, the `_walk_dotted_field`
  key-membership-not-truthiness pattern, and the envelope-construction shape substituting
  `RESOLVED`/`BLOCKED` for `aa4_real_evidence.py`'s `READY_STATIC`/`BLOCKED`.
- Two forward citations are now live in this module's docstring, matching plan 06-03's precedent
  for citing a not-yet-existing gate in exact `path::name` notation:
  `tests/test_stream_adapters_purity.py::test_stream_adapter_aa4_import_closure_is_allowlisted` and
  `::test_the_adapters_do_not_import_the_provider`, both to be created by plan 07-07 Task 1. Task
  1's own acceptance criteria independently proved both underlying facts today
  (`assert_pure` verbatim; zero literal mentions of the provider module), so the forward citation
  describes a continuous form of an already-true claim, not an unverified promise.
- No blockers. Full suite green at 865, 0 failed, 0 skipped. Protected-worktree baseline unchanged
  at 255.

## Self-Check

- FOUND: `src/hayes_verify/stream_adapter_aa4.py`
- FOUND: `tests/test_stream_adapter_aa4.py`
- FOUND: commit `5f3693def5`
- FOUND: commit `bd6229c49d`

## Self-Check: PASSED

---
*Phase: 07-stream-evidence-readers*
*Completed: 2026-09-01*
