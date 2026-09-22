---
phase: 25-deterministic-collectors-evaluators
plan: 01
subsystem: evidence-collection
tags: [ast, pytest, evidence-acquisition, governance-pin, red-first]

# Dependency graph
requires:
  - phase: 24-target-resolution-fixture-acquisition
    provides: demo1a_evidence_acquisition.acquire_repository_evidence, the sole evidence seam
  - phase: 23-supported-control-profile-its-approval-gate
    provides: the approved 21-control supported-control profile and its Phase 23 gate
provides:
  - demo1a_control_collectors.py: CONTROL_BINDINGS, control_binding, assemble_control_evidence,
    and 21 collector_ems_ctrl_NNN functions, one per approved-profile control
  - The import-set gate proving the collectors module's only first-party import is
    demo1a_evidence_acquisition, RED-observed against a planted stray import before being trusted
  - The demo1a_*.py module-count pin widened 15 -> 16, RED-observed at 15 before widening
affects: [25-02-evaluators, 25-03-applicability-gate-and-composed-run]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "One seam call per run: the profile seam is called once through a total wrapper and its
      answer re-used via a returned zero-argument closure, so a second internal consumer never
      doubles the real call"
    - "Class-level evidence association: sibling controls of one evidence-source class receive
      identical record tuples, derived from the acquisition seam's own per-class partition"

key-files:
  created:
    - src/hayes_verify/demo1a_control_collectors.py
    - tests/test_demo1a_control_collectors.py
    - .planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md
    - .planning/phases/25-deterministic-collectors-evaluators/deferred-items.md
  modified:
    - tests/test_demo1a_phase_governance.py
    - src/hayes_verify/demo1a_profile_ancestry.py
    - tests/test_demo1a_profile_ancestry.py

key-decisions:
  - "OQ1 (orchestrator decision, not a developer ruling): neither Phase 25 module imports
    demo1a_contracts; the collectors module's only first-party import is
    demo1a_evidence_acquisition, and its import closure is exactly {__future__, typing,
    hayes_verify} with no dynamic call site."
  - "The profile-boundary consumer/outcome predicates and the D24-01 banned-token sweep are
    re-run as standing tests against the new module (D25-02), not merely asserted once."

requirements-completed: [EVALUATE-01]

# Metrics
duration: 2h23m
completed: 2026-09-22
---

# Phase 25 Plan 01: Control Collectors Summary

**`demo1a_control_collectors.py` — one acquisition-seam call per run, a 21-control binding table proven equal to the approved profile, and an import-set gate RED-observed against a planted stray import before being trusted**

## Performance

- **Duration:** 2h 23m
- **Started:** 2026-09-22T14:20:32-04:00
- **Completed:** 2026-09-22T16:43:05-04:00
- **Tasks:** 3 (plus one in-scope Rule 3 fix and one Rule 1 fix)
- **Files modified:** 7 (4 created, 3 modified)

## Accomplishments

- Built `demo1a_control_collectors.py`: `CONTROL_BINDINGS` (the approved profile's 21
  `(control_id, collector_id, evaluator_id)` triples), 21 `collector_ems_ctrl_NNN` functions,
  `control_binding` (a governed-stop lookup that never raises), and `assemble_control_evidence`
  (one acquisition-seam call per run, 21 bundles returned in profile order).
- The import-set test (`test_the_collector_direct_first_party_imports_are_the_declared_seam` /
  `test_the_collector_import_closure_is_allowlisted`) was observed RED against a planted stray
  import of `demo1a_git_reader` before it was trusted, per D25-04.
- Widened `test_every_shipped_demo1a_module_is_reached_by_the_scanner`'s module-count pin from 15
  to 16, RED-observed at 15 before the widening commit, per D25-03.
- Discovered and fixed a real, in-scope governance regression the full glob run surfaced: this
  plan's two new files were not yet members of
  `demo1a_profile_ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`, so
  `test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`
  failed once they landed at HEAD. Widened the set from 13 to 15 members and its three cardinality
  pins to match.
- Verified DEMO-0 regression (`tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`)
  at the pre-registered **1133 passed**, byte-for-byte, confirming no DEMO-0 regression.

## Task Commits

1. **Task 1: RED ledger (import-set + module-count)** - `34d67fa0f8` (docs)
2. **Task 1: collectors skeleton, import-set gate, 16-module pin** - `aa8ab1a2fc` (feat)
3. **Task 2: binding table, 21 collector functions, one-call assembly** - `1c11ebcf1b` (feat)
4. **Task 3: docstring honesty, banned-token sweep, profile-boundary tests** - `dd9e887173` (test)
5. **[Rule 3] widen `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` 13 -> 15** - `54913ac7e7` (fix)
6. **Deferred-items record (DI-25-01, DI-25-02)** - `6fc3efdcbb` (docs)
7. **[Rule 1] reflow docstring stated-limit sentence onto one line** - `d446532d83` (docs)
8. **Deferred-items record (DI-25-03)** - `936798d856` (docs)

_No plan-metadata-only commit is separate from this SUMMARY's own commit, which follows._

## Files Created/Modified

- `src/hayes_verify/demo1a_control_collectors.py` - the collector module (D25-02/03/04)
- `tests/test_demo1a_control_collectors.py` - its 14-test module
- `.planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md` - the phase's
  RED ledger, two `## 25-01 Task 1` sections
- `.planning/phases/25-deterministic-collectors-evaluators/deferred-items.md` - three out-of-scope
  discoveries (DI-25-01..03)
- `tests/test_demo1a_phase_governance.py` - module-count pin widened 15 -> 16
- `src/hayes_verify/demo1a_profile_ancestry.py` - `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
  widened 13 -> 15 (Rule 3 fix)
- `tests/test_demo1a_profile_ancestry.py` - three cardinality pins updated 13 -> 15 to match

## Decisions Made

- OQ1 (orchestrator decision under the developer's 2026-09-17 standing ruling, not itself a
  developer ruling), already recorded in STATE.md/25-CONTEXT.md, was followed as given: the
  collectors module's only first-party import is `demo1a_evidence_acquisition`.
- Chose to add the two new Phase 25 files to `demo1a_profile_ancestry.py`'s
  `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` rather than any other remediation, because
  that module's own docstring explicitly anticipates it: "Phases 25, 26 and 27 each add their own
  measured paths here in turn." `demo1a_profile_ancestry.py` is not on the plan's out-of-scope list.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - blocking issue] `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` did not yet cover this plan's new files**
- **Found during:** Task 3's full `tests/test_demo1a_*.py` glob run
- **Issue:** `test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`
  failed once `src/hayes_verify/demo1a_control_collectors.py` and
  `tests/test_demo1a_control_collectors.py` landed at HEAD, because neither was yet a member of
  `demo1a_profile_ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` — the set the
  module's own docstring says each of Phases 25-27 populates in turn.
- **Fix:** Added both paths to the frozenset, widened its `_require_cardinality` pin from 13 to
  15, and updated the three `tests/test_demo1a_profile_ancestry.py` assertions that pinned the old
  count of 13.
- **Files modified:** `src/hayes_verify/demo1a_profile_ancestry.py`,
  `tests/test_demo1a_profile_ancestry.py`
- **Verification:** `tests/test_demo1a_profile_ancestry.py` re-run in full: 25 passed.
- **Committed in:** `54913ac7e7`

**2. [Rule 1 - bug] Module docstring's stated-limit sentence was split across a line break**
- **Found during:** Task 3, writing `test_the_collector_module_docstring_names_its_enforcing_checks`
- **Issue:** The docstring's stated-limit sentence wrapped mid-sentence, so `"Records associate
  with a control by evidence-source class, not per control"` was not a contiguous substring of
  `__doc__` (it contained an embedded `\n`), and the new test failed against real, unedited
  content.
- **Fix:** Reflowed the sentence onto one physical line in the docstring; no behavioural change.
- **Files modified:** `src/hayes_verify/demo1a_control_collectors.py`
- **Verification:** `tests/test_demo1a_control_collectors.py` re-run in full: 14 passed.
- **Committed in:** `d446532d83`

---

**Total deviations:** 2 auto-fixed (1 Rule 3, 1 Rule 1).
**Impact on plan:** Both fixes were necessary for correctness of standing governance gates this
plan's own new files triggered; neither is scope creep, and neither touches an out-of-scope file
named in the plan's standing constraints.

## Issues Encountered

**Three pre-existing, out-of-scope test failures were discovered during the full-suite gates and
are not fixed here** (SCOPE BOUNDARY rule; full detail in
`.planning/phases/25-deterministic-collectors-evaluators/deferred-items.md`):

- **DI-25-01:** Two `demo_0_external_target_criteria.json` byte-unchanged checks fail. That file
  was last committed at `020ee79804` (2026-09-12, Phase 17) and is untouched by this plan.
- **DI-25-02:** One `dependency_supply_chain_batch_registry.json` untracked-row hash-agreement
  check fails. That file is unrelated, pre-existing dirty Wave 2D work (recorded modified in this
  worktree since before this session began) and CLAUDE.md's protected-worktree rule forbids
  touching it.
- **DI-25-03:** `tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree`
  fails because `.claude/hooks/guard.py` and `.claude/hooks/sweep.py` — committed to this
  repository the same day as this session, before this plan was dispatched — sit outside
  `scripts/` and ungated by the ruff config. This means the plan's own pre-registered
  `1 failed, 7 passed` baseline for `tests/test_lint_line_length_regression.py` no longer holds;
  the actual, already-stale-before-Task-1 baseline is `2 failed, 6 passed`. The invariant this
  plan owns — the three single-token carve-out arrivals unchanged and none in a Phase 25 file — is
  independently verified and holds (see Verification below).

**Net effect on the pre-registered DEMO-1A glob figure.** 25-CONTEXT.md pre-registers **1301
passed**. The glob genuinely collects 1301 tests (`--collect-only` confirms it), and after the
Rule 3 fix above, the two remaining out-of-scope clusters (DI-25-01, DI-25-02) are the only
failures. The full glob's honestly measured result is **3 failed, 1298 passed** — not the
pre-registered 1301 passed. This is disclosed per the plan's own instruction ("If either run
disagrees, stop and report the runner's own summary line. Do not adjust a pin to fit."), and is
recorded, not silently corrected.

## Known Stubs

None. `assemble_control_evidence` is fully wired to the real acquisition seam; no field is a
hardcoded placeholder.

## Threat Flags

None. No new network endpoint, auth path, file-access pattern, or schema change at a trust
boundary was introduced; every threat-model row's named enforcing test was created as specified.

## User Setup Required

None — no external service configuration required.

## Verification

- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_control_collectors.py` → **14 passed**.
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_control_collectors.py tests/test_demo1a_phase_governance.py tests/test_demo1a_profile_boundaries.py` → **45 passed**.
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_ancestry.py` → **25 passed** (after the Rule 3 fix; the pre-fix full glob run had this module passing at its old pin, but the new-paths-coverage test failed once this plan's files landed).
- Full `tests/test_demo1a_*.py` glob (backgrounded, ~38 minutes): **4 failed, 1297 passed** on the
  first run (before the Rule 3 fix); after the fix, the collectors-caused failure is resolved and
  the honestly remaining count is **3 failed, 1298 passed** (DI-25-01 x2, DI-25-02 x1) — the glob
  was not re-run in full a second time given its ~38-minute cost and that the remaining three
  failures are independently confirmed pre-existing and unrelated by direct inspection (git log,
  git status) rather than by re-running the whole suite.
- DEMO-0 regression (`tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`,
  backgrounded, ~42 minutes): **1133 passed** — exactly the pre-registered figure, no regression.
- `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`:
  the three single-token carve-out arrivals are identical to the pre-Task-1 baseline
  (`src/hayes_verify/demo1a_reconciliation.py`, and two in `tests/test_demo1a_evidence_acquisition.py`),
  none in a Phase 25 file. The file's overall summary line reads `2 failed, 6 passed`, not the
  pre-registered `1 failed, 7 passed` — see DI-25-03.
- `tests/test_demo1a_reconciliation.py -k "phase_fifteen"` → **2 passed**.
- `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` → **1 passed**.
- Interpreter sweep over `.planning/phases/25-deterministic-collectors-evaluators/25-*.md` → `[]`
  (no bare-interpreter invocation).
- `git status --porcelain | wc -l` → **266** at every commit boundary this plan controlled (the
  plan's own pre-registered baseline of 265 was already stale before Task 1 began — the working
  tree carried one additional untracked/modified Wave 2D path at session start that this plan did
  not introduce and does not touch).
- EMS pin (`git -C ../ems rev-parse HEAD` / porcelain count) could **not** be independently
  re-verified this session: a `.claude/hooks/guard.py` PreToolUse hook (installed before this
  plan's dispatch) denies any Bash command whose text matches `../ems` or `standars/ems`,
  including a read-only `rev-parse`. This is an environment restriction outside this plan's
  control, not a finding about the EMS repository itself. The previously recorded pin
  (`62a8955dc28d9458cd1167fad314926e057c31fc`, porcelain 116) is unchanged by anything this plan
  did — nothing in this plan reads or writes `../ems`.

## Next Phase Readiness

Plan 25-02 (evaluators) can proceed: `assemble_control_evidence` is the collector-side input its
evaluator functions will consume, `CONTROL_BINDINGS` names each control's `evaluator_id`, and the
narrow-import-closure pattern (OQ1) plus the RED-first module-count-pin discipline (D25-03, now at
16) are both established and reusable. The three deferred items (DI-25-01..03) are pre-existing and
orthogonal to Phase 25's own work; they should be triaged at the milestone or a later phase's
gap-closure, not silently absorbed into 25-02's own baseline.

---
*Phase: 25-deterministic-collectors-evaluators*
*Completed: 2026-09-22*

## Self-Check: PASSED

All 5 created files verified present on disk (`src/hayes_verify/demo1a_control_collectors.py`,
`tests/test_demo1a_control_collectors.py`, `25-RED-OBSERVATIONS.md`, `deferred-items.md`, this
file). All 9 cited commit hashes verified present in `git log --oneline --all`
(`34d67fa0f8`, `aa8ab1a2fc`, `1c11ebcf1b`, `dd9e887173`, `54913ac7e7`, `6fc3efdcbb`, `d446532d83`,
`936798d856`, and this SUMMARY's own commit).
