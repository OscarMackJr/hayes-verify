---
phase: 05-fixture-test-suite-static-verification
plan: 15
subsystem: testing
tags: [ast-analysis, coverage-gate, pytest, static-verification, gap-closure]

# Dependency graph
requires:
  - phase: 05-fixture-test-suite-static-verification
    provides: "tests/aa4_suite_coverage_analyser.py (CR-01's connectedness rule, from plan 05-07); plans 05-13/05-14's lint/credential widenings"
provides:
  - "CR-G01's closure: the @pytest.mark.parametrize path is subject to the same connectedness and
    polarity rules as the assert path, via _parametrize_bound_param_names and the narrowed
    _function_named_codes"
  - "WR-G01's closure: connectedness is decided within one ast.Compare node, not anywhere in
    stmt.test -- the one-token whole-expression re-credit hole is closed"
  - "WR-G02's closure: _own_parameter_names and the | param_names term are deleted -- measured
    inert (75/75 unchanged) and the widest remaining weakening of the rule"
  - "WR-G04's closure: the analyser test module's docstring no longer claims to be unchanged when
    it was widened, and no longer quotes a stale count"
  - "A regenerated tests/fixtures/aa4_suite/aa4_suite_governance_map.json with exactly one changed
    attribution"
affects: [06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "per-Compare connectedness: a positive reference counts only when a connected name sits in
      the same ast.Compare node as the reference, not anywhere in the enclosing assert or function"
    - "decorator-as-comparison-subject: a parametrize decorator's bound parameter names are treated
      as ordinary reference subjects and run through the identical _polarity_refs machinery the
      assert path uses, rather than being granted a separate exemption"

key-files:
  created: []
  modified:
    - tests/aa4_suite_coverage_analyser.py
    - tests/test_aa4_suite_analyser.py
    - tests/test_aa4_suite_governed_stops.py
    - tests/fixtures/aa4_suite/aa4_suite_governance_map.json

key-decisions:
  - "The tightened rule's real red set (1 code, ORCH_AUTHORIZATION_NOT_ACTIVE) is far smaller than
    the plan's own illustrative measurement (13 codes, derived by monkeypatching
    _is_parametrize_decorator to return False entirely, which removes ALL decorator credit rather
    than narrowing the exemption to what the real case needs). The narrower rule -- gating a
    decorator's codes on a genuine connected positive reference to one of its own bound parameter
    names -- recognises that 12 of the 13 illustrative codes already have that genuine reference in
    the shipped tests; only the code whose sole prior credit came from a decorator column asserted
    present in one parametrized row and absent in another failed to survive"
  - "ORCH_AUTHORIZATION_NOT_ACTIVE triaged as Class B (no editable dedicated test survives the
    tightened rule; its one crediting location is in a prior-phase file D5-04 forbids editing) and
    closed with a new dedicated test in tests/test_aa4_suite_governed_stops.py"
  - "The module docstring's stale counts (test_aa4_suite_analyser.py's 'six synthetic cases' and
    'one of these six') were dropped from prose entirely rather than updated to a new number, per
    WR-G04's own recommendation, so the same staleness class cannot recur"

requirements-completed: [TEST-02]

# Metrics
duration: ~70min
completed: 2026-08-30
---

# Phase 5 Plan 15: Close CR-G01, WR-G01, WR-G02, WR-G04 (Parametrize-Path Connectedness) Summary

**Extended CR-01's connectedness and polarity rules to the `@pytest.mark.parametrize` decorator
path (17% of the gate's vocabulary), narrowed connectedness from whole-assert to a single
`ast.Compare` node, deleted the measurably-inert function-parameter term, and closed the single
real red code the tightening produced with a dedicated test.**

## Performance

- **Duration:** ~70 min (investigation, implementation across three tasks, verification)
- **Tasks:** 3 completed
- **Files modified:** 4

## Interpreter-Origin Preflight (T-1-28)

```
./.venv/Scripts/python.exe -c "import importlib.util,pathlib,sys; o=importlib.util.find_spec('hayes_verify').submodule_search_locations[0]; print(o); sys.exit(0 if pathlib.Path(o).resolve()==pathlib.Path('src/hayes_verify').resolve() else 1)"
```
Printed `C:\temp\standars\hayes-verify\src\hayes_verify`, exit 0. Run before every gate/suite
invocation in this plan.

**Baseline measured at plan start:** `698 passed`, matching the orchestrator's stated floor exactly
(no re-derivation needed).

## Observed Failing (Task 1, verbatim)

After Task 1's three changes (parametrize connectedness+polarity, per-Compare connectedness,
deleted parameter term) and before any closing work:

```
total 75, covered 74, uncovered 1
```

**Sorted uncovered list (1 code), verbatim:**
```
ORCH_AUTHORIZATION_NOT_ACTIVE
```

**`negative_only` (26), as first observed:**
```
EVIDENCE_AUTHORIZATION_EXPIRED
EVIDENCE_AUTHORIZATION_MALFORMED
EVIDENCE_AUTHORIZATION_NOT_ACTIVE
EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE
LAUNCH_CREDENTIAL_PROVISIONING_FAILED
LAUNCH_CREDENTIAL_VERDICT_MALFORMED
LAUNCH_INSTALLATION_STATE_MALFORMED
LAUNCH_PERMISSION_SHORTFALL
LAUNCH_PROVENANCE_MALFORMED
LAUNCH_SCOPE_NOT_TARGET_LIMITED
ORCH_AUTHORIZATION_ABSENT
ORCH_AUTHORIZATION_ALREADY_CONSUMED
ORCH_AUTHORIZATION_EXPIRED
ORCH_AUTHORIZATION_MALFORMED
ORCH_AUTHORIZATION_NOT_ACTIVE
ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED
ORCH_RESULT_STATE_SUBSTITUTION_REFUSED
ORCH_SINK_PATH_REFUSED
ORCH_SINK_WRITE_FAILED
ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED
ORCH_UNDERLYING_RESULT_FAILED
RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT
RUNTIME_EVIDENCE_REQUEST_MALFORMED
RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED
RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION
RUNTIME_TARGET_REVISION_MISMATCH
```

**`named_but_not_driven` (0), as first observed:** empty.

**Why the observed red set (1 code) is smaller than the plan's own illustrative 13-code
measurement.** The plan's `<measured_starting_point>` derived its 13-code list by monkeypatching
`_is_parametrize_decorator` to return `False`, which strips *all* decorator credit unconditionally
-- a cruder probe than the actual fix. The real fix narrows the exemption rather than removing it:
a decorator's codes still count as positive when one of the decorator's own bound parameter names
is genuinely referenced under positive polarity inside a connected comparison. Checked individually
against the live tree, 12 of the 13 illustrative codes (`EVIDENCE_CLOCK_MALFORMED`,
`EVIDENCE_CLOCK_UNAVAILABLE`, `LAUNCH_IDENTITY_INSTALLATION_MISMATCH`,
`LAUNCH_PERMISSION_UNRECOGNIZED`, `LAUNCH_SCOPE_NOT_TARGET_LIMITED`, `ORCH_CLOCK_MALFORMED`, and the
six `ORCH_{EVIDENCE,LAUNCHER,RUNTIME}_ENVELOPE_{MALFORMED,PROVIDER_UNAVAILABLE}` codes) already have
that genuine reference in the shipped tests and remain covered under the narrowed rule with no
change to their attribution. Only `ORCH_AUTHORIZATION_NOT_ACTIVE` -- hole (b)'s real instance, named
in the plan's own text -- failed to survive, because its sole prior credit was a decorator column
asserted present in one parametrized row and absent in another, never a genuine connected positive
reference to the bound parameter itself. This is a real, narrower, correctly-observed red set, not a
loosened one; `tests/test_aa4_suite_coverage.py` failed with exactly the two assertions the plan's
own precedent (05-07) predicted would fail (`test_all_reason_codes_are_behaviour_coupled_covered`,
`test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name`).

## Triage (Task 2)

| Code | Class | Evidence | Resolution |
|---|---|---|---|
| `ORCH_AUTHORIZATION_NOT_ACTIVE` | B | Sole prior crediting location: `tests/test_aa4_run_orchestration.py::test_status_and_window_are_evaluated_independently`'s `@pytest.mark.parametrize` decorator, which names the code in one row's `expect_present` tuple and another row's `expect_absent` tuple. That whole-function credit does not survive CR-G01's tightened rule (the decorator's own bound parameter names -- `fixture_name`, `clock_instant`, `expect_present`, `expect_absent` -- are never themselves positively and connectedly referenced; the code is only ever a *value inside* those tuples, iterated over in a `for` loop, never named as the decorator's own bound-name subject of a `Compare`). D5-04 forbids editing that file. | Added `test_authorization_status_not_active_is_a_governed_stop` to `tests/test_aa4_suite_governed_stops.py`, driving `seal_blocked_run` (via the file's own `_seal` helper) with a non-`"active"` authorization status inside the valid window (isolating the check from `ORCH_AUTHORIZATION_EXPIRED`) and asserting the code positively against the codes bound from the returned envelope. |

**Post-close verification:**
```
covered 75 uncovered 0
negative_only - covered: []
named_but_not_driven - covered: []
```

**Reverse-controls re-run after the close (all three, verbatim):**
```
hole (a): positive set() negative_only set() drives True    -- exit 0
hole (b): positive set() negative_only {'EVIDENCE_SYNTHETIC_CODE'} drives True  -- exit 0
case  E : positive set() drives True                        -- exit 0
```
All three still hold, proving the close was by writing a genuinely driving test, never by
loosening the rule.

**Full suite after Task 2:** 699 passed (698 baseline + 1 new test), 0 failed. The golden
structural-map comparison (`test_structural_map_matches_the_golden_byte_for_byte`) was red at this
commit boundary as expected -- Task 3 regenerates it.

## Task 3: Negative Controls, Docstring Corrections, Map Regeneration

**Four new standing negative controls** added to `tests/test_aa4_suite_analyser.py` (the
parametrize path previously carried only positive controls -- the asymmetry that let CR-01 ship
green):

- `test_synthetic_parametrize_disconnected_shape_assertion_is_not_covered` -- hole (a) verbatim
- `test_synthetic_parametrize_negative_only_reference_is_not_credited_as_positive` -- hole (b)
  verbatim
- `test_synthetic_tautology_with_a_trailing_bound_name_is_not_covered` -- WR-G01's case E
- `test_synthetic_fixture_parameter_does_not_connect_a_shape_assertion` -- WR-G02's control

All four pass; `grep -c 'def test_synthetic_parametrize'` (comment-filtered) prints `3` (the
existing positive control plus the two new parametrize-specific negatives; case E and the fixture
control are not parametrize-named but exercise the same two rules).

**WR-G04 corrections:**
- The module docstring's "No allowlist widening ... unchanged from Task 1" sentence, which by this
  plan's time directly contradicted the in-file comment recording 05-07 Task 2's three-guard-
  function widening, was rewritten to state that history explicitly and to note the widening came
  from 05-07's own triage, not from the Open Question 2 validation.
- `test_the_entry_point_allowlist_excludes_the_descriptive_helpers`'s docstring, which quoted "one
  of these six" against a three-entry set, had the count dropped entirely (not updated to "three")
  -- a hand-maintained count in prose is the same class of artifact this phase exists to remove.
  The "six synthetic cases" sentence at the top of the file was corrected the same way.
- Both stale-phrase greps print `0`.

**Accepted-limitations sentence** added to `aa4_suite_coverage_analyser.py`'s module docstring:
connectedness is a within-comparison rule evaluated without regard to statement order, so the
review's shapes C (`result = drive(); result = PRECEDENCE_TUPLE; assert CODE in result`) and D
(`codes = _describe(outcome); outcome = drive(); assert CODE in codes`) remain credited. Stated
plainly as an accepted bound, not claimed as dataflow analysis. `grep -c -i 'statement order'`
prints `1`.

**Governance map regeneration.** Regenerated with the named command in
`tests/aa4_suite_structural_map.py`'s own docstring; two successive runs produced byte-identical
output. Exactly one attribution changed against the pre-plan committed file:

| Code | Before | After |
|---|---|---|
| `ORCH_AUTHORIZATION_NOT_ACTIVE` | `tests/test_aa4_run_orchestration.py::test_status_and_window_are_evaluated_independently` | `tests/test_aa4_suite_governed_stops.py::test_authorization_status_not_active_is_a_governed_stop` |

**No other attribution moved.** The 12 codes the plan's illustrative measurement flagged as
decorator-only were already genuinely connected under the narrowed rule and kept their existing
attributions unchanged.

## Governance Map Post-State (for plans 05-16 and 05-17)

- `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` retains its existing schema shape: a
  75-entry `reason_code_coverage` map (code -> `"tests/<file>.py::<test>"` or `"UNCOVERED"`), the
  per-module derived code counts, the D5-12 credential-sweep exclusion set with per-entry reasons,
  and the two derived AA4 file surfaces (lint glob, coverage-analyser test surface).
- **Entry count is unchanged: 75 codes, 0 `"UNCOVERED"` entries, both before and after this plan.**
  This plan changed one code's *attribution* (which test is credited), not the covered/uncovered
  partition.
- The map remains fully derived and deterministic -- no plan downstream of this one should hand-edit
  it; regenerate with the named command in `tests/aa4_suite_structural_map.py`'s own docstring if a
  later plan's own test additions require it, and confirm two-run byte-identity before committing,
  exactly as this plan did.
- No changes were made to `MODULE_ENTRY_POINTS`, `MODULE_REASON_PREFIXES`, or the per-module code
  vocabularies in this plan -- the four modules' frozen reason-code sets are exactly as 05-14 left
  them.

## Final Verification

| Check | Result |
|---|---|
| `analyse_coverage()` | `covered 75, uncovered 0`; `negative_only - covered` and `named_but_not_driven - covered` both empty |
| Reverse-control (hole a) | `positive set() negative_only set() drives True` -- exit 0 |
| Reverse-control (hole b) | `positive set() negative_only {'EVIDENCE_SYNTHETIC_CODE'} drives True` -- exit 0 |
| Reverse-control (case E) | `positive set() drives True` -- exit 0 |
| Real case still credited (`test_broken_clock_never_reports_unexpired`) | `['tests/test_aa4_real_evidence.py::test_broken_clock_never_reports_unexpired']` -- exit 0 |
| WR-G02 closed | `grep -c '_own_parameter_names'` prints `0` in both files |
| `_parametrize_bound_param_names` present | `grep -c` prints `4` in the analyser |
| `pytest -q tests/test_aa4_suite_analyser.py` | 26 passed, 0 failed |
| `pytest -q tests/test_aa4_suite_coverage.py tests/test_aa4_suite_governed_stops.py tests/test_aa4_suite_analyser.py` | all passed, 0 failed |
| `pytest -q tests/test_aa4_suite_structural_map.py` | 5 passed, 0 failed |
| Two-run byte-identity on the map generator | Confirmed identical |
| `ruff check` (all three touched Python files) | All checks passed |
| Observed `ruff --version` (D5-06) | `ruff 0.16.3` |
| `pytest -q` (full suite) | **703 passed**, 0 failed |
| `pytest -q -p tests.aa4_suite_netblock` (D5-10 offline) | **703 passed**, 0 failed -- identical count |
| Prior-phase file-surface gates (D5-16): `test_aa4_live_runtime_purity.py`, `test_aa4_real_evidence_purity.py`, `test_aa4_run_orchestration_purity.py` | 32 passed, 0 failed |
| `git diff --quiet` over four prior-phase test files (D5-04) | exit 0 -- none modified |
| `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit 0 |
| `ls evidence` | absent (D4-16 intact) |
| No suppression marker introduced (`xfail`/`skipif`/`pytest.skip`/`KNOWN_UNCOVERED`/`ALLOWED_UNCOVERED`) | `0` in every touched file |

**Arithmetic:** 698 (measured floor) + 1 (Task 2's `test_authorization_status_not_active_is_a_governed_stop`)
+ 4 (Task 3's four new synthetic negative controls) = 703, matching the observed full-suite count
exactly.

## Task Commits

1. **Task 1: Apply connectedness+polarity on parametrize path, narrow to per-Compare, delete parameter term** - `28b510ca30` (test)
2. **Task 2: Triage the observed 1-code red set and close it with a dedicated Class B test** - `cf638d96f9` (test)
3. **Task 3: Land negative controls, correct stale docstrings, regenerate the governance map** - `7b0b9d5b82` (test)

## Files Created/Modified

- `tests/aa4_suite_coverage_analyser.py` - added `_parametrize_bound_param_names`; restructured
  `_polarity_refs` to compute connectedness per-`ast.Compare` node and to be reusable for both
  code-name and decorator-bound-parameter-name subjects; rewrote `_function_named_codes` to route
  decorator codes through the identical polarity/connectedness machinery instead of an unconditional
  update; deleted `_own_parameter_names` and the `| param_names` union in `analyse_coverage`;
  rewrote the CR-01 and negative-polarity module-docstring paragraphs; added the accepted-limitations
  statement-order sentence
- `tests/test_aa4_suite_analyser.py` - updated `_analyse_synthetic` to drop the deleted
  parameter-name term; added four new synthetic negative controls; corrected the stale
  "unchanged from Task 1" and "one of these six"/"six synthetic cases" docstring claims
- `tests/test_aa4_suite_governed_stops.py` - added `test_authorization_status_not_active_is_a_governed_stop`
- `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` - regenerated; one attribution changed

## Decisions Made

See `key-decisions` in the frontmatter. In summary: the genuinely observed red set (1 code) is
smaller than the plan's own illustrative measurement (13 codes) because the real fix narrows the
exemption rather than removing decorator credit wholesale, and 12 of the 13 illustrative codes
already have a genuine connected reference in the shipped tests; the one surviving gap
(`ORCH_AUTHORIZATION_NOT_ACTIVE`) was Class B and closed with a new dedicated test; stale docstring
counts were dropped from prose entirely per WR-G04's own preferred fix.

## Deviations from Plan

### Auto-fixed Issues

None requiring a Rule 1/2/3 fix beyond what the plan itself directed. The one notable divergence
from the plan's own illustrative measurement (13 codes vs. the observed 1) is documented above under
"Observed Failing" and "key-decisions" -- it is a more precise observation from the actual narrowed
rule, not a deviation from the plan's instructions, which explicitly required observing (not
assuming) the real red set.

**Total deviations:** 0 requiring the Rule 1/2/3 fix-and-track protocol.
**Impact on plan:** None -- the plan's own text anticipated that the real closure work "may be
smaller (or larger)" than the illustrative measurement and required observing the true set, which
this plan did.

## Issues Encountered

None beyond the documented divergence between the plan's illustrative 13-code measurement and the
genuinely observed 1-code red set, explained above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- CR-G01, WR-G01, WR-G02, and WR-G04 from `05-REVIEW-GAP.md` are all closed.
- The parametrize path now carries controls of both signs; no reference form in the analyser is
  exempt from the connectedness or polarity rule.
- The governance map plans 05-16 and 05-17 will read is unchanged in shape and entry count (75
  codes, 0 uncovered); only one attribution moved, to a Phase-5-owned dedicated test.
- Accepted, stated bound: connectedness remains flow-insensitive (review shapes C and D). This is
  recorded in the analyser's own module docstring and is not this plan's to close (T-5-179 in the
  05-15 threat register, disposition `accept`).
- CR-G02, CR-G03, WR-G03, WR-G05 through WR-G08 remain open from `05-REVIEW-GAP.md`, tracked by
  their own gap-closure plans per the phase's reconciliation record.

## Self-Check: PASSED

- `tests/aa4_suite_coverage_analyser.py` - FOUND
- `tests/test_aa4_suite_analyser.py` - FOUND
- `tests/test_aa4_suite_governed_stops.py` - FOUND
- `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` - FOUND
- Commit `28b510ca30` - FOUND in `git log --oneline --all`
- Commit `cf638d96f9` - FOUND in `git log --oneline --all`
- Commit `7b0b9d5b82` - FOUND in `git log --oneline --all`

---
*Phase: 05-fixture-test-suite-static-verification*
*Completed: 2026-08-30*
