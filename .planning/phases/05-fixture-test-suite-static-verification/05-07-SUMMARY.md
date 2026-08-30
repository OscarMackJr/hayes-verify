---
phase: 05-fixture-test-suite-static-verification
plan: 07
subsystem: testing
tags: [ast-analysis, coverage-gate, pytest, static-verification, gap-closure]

# Dependency graph
requires:
  - phase: 05-fixture-test-suite-static-verification
    provides: "tests/aa4_suite_coverage_analyser.py (analyse_coverage, MODULE_ENTRY_POINTS) from plan 05-02; the coverage gate and governed-stop tests from plan 05-03; the committed governance map from plan 05-06"
provides:
  - "CR-01's connectedness rule in tests/aa4_suite_coverage_analyser.py: a code counts positive only when the same assert's test expression references a name bound (directly or transitively) from an entry-point-driving call, or a function parameter"
  - "CoverageReport.covered_by -- every crediting location per code, not only the first hit (WR-08)"
  - "WR-01's fix: _called_names no longer walks into a defined-but-never-invoked nested function"
  - "WR-02's fix: test_aa4_suite_governed_stops.py's tier-two default code is deterministic (min(), not hash-order next(iter(...)))"
  - "A regenerated tests/fixtures/aa4_suite/aa4_suite_governance_map.json whose attributions name genuine dedicated tests, not the launcher tautology"
affects: [06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "connectedness-over-co-residence: naming and driving are unified into one predicate (a bound-name reference inside the same assert), not two independent whole-function checks"
    - "transitive local dataflow to a fixpoint, bounded to one function body, for recognising the codes = _extract(outcome) shape"
    - "Class C resolution: a governed-stop code produced only by a guard function no public entry point can reach is closed by widening the allowlist to the guard itself, in the same commit that removes it from the descriptive-helper exclusion set"

key-files:
  created: []
  modified:
    - tests/aa4_suite_coverage_analyser.py
    - tests/test_aa4_suite_analyser.py
    - tests/test_aa4_suite_governed_stops.py
    - tests/fixtures/aa4_suite/aa4_suite_governance_map.json

key-decisions:
  - "All three codes in the observed red set (ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED, ORCH_RESULT_STATE_SUBSTITUTION_REFUSED, RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED) triaged as Class C, matching the plan's own prediction exactly -- each is produced only by a guard function (describe_execution_state, describe_result_state, describe_frozen_target_binding) that no public governed entry point can reach, and each already had a shipped test binding the guard's own return value to a local name"
  - "Connectedness is evaluated per owning module inside analyse_coverage, not once per function, because a single test function's bound-name set depends on the allowlist of the code's own owning module"
  - "min(frozenset) used instead of the plan's literal sorted(...)[0] for WR-02's fix, because ruff's FURB192 rule flags sorted(...)[0] as the wrong idiom for a minimum; both are equally deterministic"

requirements-completed: [TEST-02]

# Metrics
duration: ~90min
completed: 2026-08-30
---

# Phase 5 Plan 07: Close CR-01 (Coverage-Analyser Connectedness) Summary

**Coupled the coverage analyser's naming and driving predicates via bound-name connectedness with transitive local dataflow, dropping the launcher tautology's credit from 15 codes to 1, then closed the resulting 3-code red set by widening the entry-point allowlist to three guard functions no public entry point can reach.**

## Performance

- **Duration:** ~90 min (investigation, implementation, and verification across three tasks)
- **Tasks:** 3 completed
- **Files modified:** 4

## Accomplishments

- Implemented CR-01's connectedness rule: a positive assert reference now counts only when the
  same assert's test expression also references a name bound (directly or transitively, to a
  fixpoint) from an entry-point-driving call, or one of the function's own parameters
- Fixed WR-01 (nested-scope drive), WR-08 (first-hit-only tautology check), WR-12(1) (dead
  assertion), and WR-12(3) (redundant diagnostic-bucket subtraction) in the same task
- Observed the tightened gate go genuinely red -- 72/75 covered, a real 3-code uncovered set --
  before writing any closing code, and recorded it verbatim below
- Closed all three codes by Class C resolution (allowlist widening to the sole-producing guard
  function), proven by re-running the CR-01 criterion after closing: it still prints `1`, not `15`
- Fixed WR-02 (hash-order nondeterminism in the governed-stops default tier-two code)
- Regenerated the committed governance map; the three attributions 05-REVIEW.md named as wrong now
  name genuine dedicated tests
- Full suite: 650 passed (baseline 623 + 27 new/expanded tests), 0 failed, under both the plain and
  the D5-10 offline named commands

## Interpreter-Origin Preflight (T-1-28)

```
./.venv/Scripts/python.exe -c "import importlib.util,pathlib,sys; o=importlib.util.find_spec('hayes_verify').submodule_search_locations[0]; print(o); sys.exit(0 if pathlib.Path(o).resolve()==pathlib.Path('src/hayes_verify').resolve() else 1)"
```
Printed `C:\temp\standars\hayes-verify\src\hayes_verify`, exit 0. Run before every gate/suite
invocation in this plan; the shadowing sibling worktree was never analysed.

## Observed Failing (Task 1, verbatim)

Before Task 1's connectedness rule, the CR-01 measurement was reproduced exactly as
`05-REVIEW.md` states it: `test_primary_reason_precedence_is_frozen` credited all 15
`aa4_github_app_launcher` codes. After implementing the connectedness rule, the same command
prints `1` -- the tightening changed the verdict, proving it did something real.

Running `analyse_coverage()` against the tightened analyser (before any Task 2 closing work):

```
total 75, covered 72, uncovered 3
```

**Sorted uncovered list (3 codes), verbatim:**
```
ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED
ORCH_RESULT_STATE_SUBSTITUTION_REFUSED
RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED
```

This is identical, code-for-code, to the plan's own prototype measurement in
`<measured_starting_point>` under the transitive-dataflow rule (72 covered, 3 uncovered), and
`tests/test_aa4_suite_coverage.py` failed with exactly two assertions red
(`test_all_reason_codes_are_behaviour_coupled_covered`,
`test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name`), 2 passed.

**`negative_only` (26), as first observed** included both
`ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED` and `ORCH_RESULT_STATE_SUBSTITUTION_REFUSED` (each has
a negated reference in `tests/test_aa4_run_orchestration.py::test_sealed_record_states_come_
through_the_guards`, which asserts the codes are absent from a compliant run), plus 24 other codes
whose only negative-polarity assert reference does not by itself indicate a gap (each of the 24
also has a genuine positive dedicated test elsewhere, confirmed by the diagnostic-bucket-closure
gate below).

**`named_but_not_driven` (6), as first observed:** the six `EVIDENCE_` codes named only inside
`test_reason_vocabulary_is_internally_consistent`'s tier tuples -- unaffected by this plan, and
already closed elsewhere by plan 05-03's dedicated tests (confirmed: `named_but_not_driven -
covered == set()`).

## Triage (Task 2)

All three uncovered codes classified as **Class C** -- a defensive guard code produced only by a
function no public governed entry point can reach, where a genuine dedicated test already existed
driving the guard directly and binding its return value to a local name:

| Code | Sole producer | Driving test (already shipped) | Resolution |
|---|---|---|---|
| `ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED` | `aa4_run_orchestration.describe_execution_state` (`aa4_run_orchestration.py:404`) | `tests/test_aa4_run_orchestration.py::test_execution_state_and_result_state_are_not_interchangeable` (binds `result_where_execution_expected`) | Widened `MODULE_ENTRY_POINTS["aa4_run_orchestration"]` to include `describe_execution_state`; removed it from `_DESCRIPTIVE_HELPERS_EXCLUDED_FROM_EVERY_ALLOWLIST` in the same commit |
| `ORCH_RESULT_STATE_SUBSTITUTION_REFUSED` | `aa4_run_orchestration.describe_result_state` (`aa4_run_orchestration.py:415`) | Both `test_execution_state_and_result_state_are_not_interchangeable` (binds `execution_where_result_expected`) and `tests/test_aa4_suite_governed_stops.py::test_result_state_guard_refuses_a_non_result_state_value` (binds `refusal`) | Widened the same allowlist to include `describe_result_state`; removed it from the exclusion set in the same commit |
| `RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED` | `aa4_live_runtime.describe_frozen_target_binding` (`aa4_live_runtime.py:323`) | `tests/test_aa4_live_runtime.py::test_binding_and_live_source_are_not_interchangeable` (binds `refusal_two`) | Widened `MODULE_ENTRY_POINTS["aa4_live_runtime"]` to include `describe_frozen_target_binding`; removed it from the exclusion set in the same commit |

No new test was written for any of the three -- each already had a genuinely dedicated test that
bound the guard's own return value to a local name and asserted the refusal code against that
bound name. The connectedness rule was already satisfiable by the shipped tests; only the
allowlist itself was too narrow to recognise the drive.

**Post-close verification:**
```
covered 75 uncovered 0
negative_only - covered: []
named_but_not_driven - covered: []
```
CR-01's criterion re-run after closing still prints `1` (not `15`), proving the close was by
recognising existing coverage, never by loosening the connectedness rule.

**WR-02 fixed in the same task:** `_DEFAULT_TIER_TWO_CODE` in
`tests/test_aa4_suite_governed_stops.py` was `next(iter(orch_module.UPSTREAM_TIER_TWO_REASON_CODES))`
-- hash-order, nondeterministic across interpreter processes (confirmed: five invocations of
`min(...)` printed the same code five times, proving `min` is now the stable choice). Replaced
both occurrences (`:87` seeding the module constant, `:232` inside
`test_underlying_result_failed_is_a_governed_stop`) with `min(...)`, and parametrized that test
over all 24 sorted codes in `UPSTREAM_TIER_TWO_REASON_CODES` rather than exercising one at random.

## Governance Map Regeneration (Task 3)

Regenerated via the named command in `tests/aa4_suite_structural_map.py`'s own docstring. The
three attributions `05-REVIEW.md` named as wrong (`aa4_suite_governance_map.json:112,118,125`
under the pre-Task-1 file) are now corrected:

| Code | Before (wrong) | After (genuine) |
|---|---|---|
| `LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE` | `test_primary_reason_precedence_is_frozen` | `test_provider_exception_is_converted` |
| `LAUNCH_SCOPE_NOT_TARGET_LIMITED` | `test_primary_reason_precedence_is_frozen` | `test_scope_refusals` |
| `LAUNCH_INSTALLATION_STATE_UNAVAILABLE` | `test_primary_reason_precedence_is_frozen` | `test_primary_reason_precedence_is_frozen` (unchanged -- the one legitimate credit) |

Two further attributions changed as a direct consequence of Task 2's Class C widening (the guard
function itself is now the recognised entry point, and the shipped test that already bound its
return value becomes the credited location):

| Code | Before | After |
|---|---|---|
| `ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED` | `test_sealed_record_states_come_through_the_guards` | `test_execution_state_and_result_state_are_not_interchangeable` |
| `ORCH_RESULT_STATE_SUBSTITUTION_REFUSED` | `test_result_state_guard_refuses_a_non_result_state_value` | `test_execution_state_and_result_state_are_not_interchangeable` |

`RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED` did not change attribution
(`test_binding_and_live_source_are_not_interchangeable` both before and after) -- it was already
correctly attributed under the old whole-function-driving rule; only its temporary uncovered state
between Task 1 and Task 2 changed, not its final credited location.

Regeneration confirmed idempotent: running the generator command twice in succession produced
byte-identical output both times.

## Final Verification

| Check | Result |
|---|---|
| `analyse_coverage()` | `total 75, covered 75, uncovered 0, negative_only` and `named_but_not_driven` both fully subsumed by `covered` |
| CR-01 criterion (`covered_by` count for the launcher tautology) | `1`, both after Task 1 and after Task 2's close |
| `pytest -q tests/test_aa4_suite_analyser.py` | 22 passed, 0 failed |
| `pytest -q tests/test_aa4_suite_coverage.py tests/test_aa4_suite_governed_stops.py tests/test_aa4_suite_analyser.py` | 68 passed, 0 failed |
| `pytest -q tests/test_aa4_suite_structural_map.py` | 3 passed, 0 failed |
| `pytest -q` (full suite) | **650 passed**, 0 failed, 0 errors |
| `pytest -q -p tests.aa4_suite_netblock` (D5-10 offline) | **650 passed**, 0 failed, 0 errors -- identical count |
| `ruff check` (all four touched files) | All checks passed |
| Observed ruff version (D5-06) | `ruff 0.16.3` |
| Prior-phase file-surface gates (D5-16): `test_aa4_live_runtime_purity.py`, `test_aa4_real_evidence_purity.py`, `test_aa4_run_orchestration_purity.py` | 32 passed, 0 failed |
| `git diff --quiet` over eight prior-phase test files (D5-04) | exit 0 -- none modified |
| `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit 0 |
| `ls evidence` | absent (D4-16 intact) |
| No suppression marker introduced (`xfail`/`skipif`/`pytest.skip`/`KNOWN_UNCOVERED`/`ALLOWED_UNCOVERED`) | `0` in every touched file |
| No new `# noqa` introduced | `0` (checked via `git diff -U0 -- tests/ \| grep '^+' \| grep -ci noqa`) |
| `git status --porcelain \| wc -l` | 255 before this plan's own work -> 257 mid-plan (two more tracked files modified) -> 255 after final commit (all fully committed; matches the pre-plan baseline exactly) |

Baseline check (D3-30): plan-time full-suite floor was 623 (measured fresh at the start of this
plan, matching the orchestrator's own pre-dispatch measurement at `427bf1ad44`). This plan adds 27
new/expanded tests: 3 new synthetic controls in Task 1
(`test_synthetic_tautology_plus_unrelated_drive_is_not_covered`,
`test_synthetic_nested_only_call_does_not_drive`,
`test_synthetic_transitively_bound_name_is_covered`), 1 new standing real-case control in Task 3
(`test_the_launcher_tautology_credits_only_the_one_code_it_genuinely_drives`), and 23 net new
parametrized instances from widening `test_underlying_result_failed_is_a_governed_stop` from one
hard-coded random code to all 24 sorted `UPSTREAM_TIER_TWO_REASON_CODES` cases in Task 2. 623 + 27
= 650, matching the observed full-suite count exactly.

## Task Commits

1. **Task 1: Connect naming to driving in the analyser, fix the nested-scope drive, and record the new red set verbatim** - `c068cfcbdd` (test)
2. **Task 2: Triage the observed red set and close every code in it** - `2c93e450bf` (test)
3. **Task 3: Generalise the tautology assertion over every crediting location, regenerate the governance map, and prove the whole suite green** - `2d641c430e` (test)

## Files Created/Modified

- `tests/aa4_suite_coverage_analyser.py` - added `_entry_point_bound_names`, `_call_drives_entry_point`, `_own_parameter_names`, `_assign_targets`; changed `_function_named_codes`'s signature and semantics for connectedness; fixed `_called_names` (WR-01); added `CoverageReport.covered_by` (WR-08); dropped the redundant diagnostic-bucket subtraction (WR-12(3)); widened `MODULE_ENTRY_POINTS` by three guard functions (Class C)
- `tests/test_aa4_suite_analyser.py` - updated `_analyse_synthetic` for the new connectedness-aware signature; fixed the dead assertion (WR-12(1)); added three new synthetic controls and one standing real-case control; narrowed `_DESCRIPTIVE_HELPERS_EXCLUDED_FROM_EVERY_ALLOWLIST` by the same three names removed in the analyser's own widening; generalised the tautology-covers-nothing assertion over `covered_by` (WR-08)
- `tests/test_aa4_suite_governed_stops.py` - fixed WR-02 (hash-order nondeterminism), parametrized `test_underlying_result_failed_is_a_governed_stop` over all 24 tier-two codes
- `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` - regenerated; five attributions changed, three of them the exact ones `05-REVIEW.md` named as wrong

## Decisions Made

See `key-decisions` in the frontmatter above. In summary: all three red-set codes were Class C
(guard functions no public entry point reaches, already driven by a shipped test); connectedness
is computed per owning module inside `analyse_coverage` rather than once per function; and
`min(frozenset)` was used in place of the plan's literal `sorted(...)[0]` for WR-02's fix because
ruff's FURB192 rule requires it, with identical determinism.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Lint] `min(...)` used instead of the plan's literal `sorted(orch_module.UPSTREAM_TIER_TWO_REASON_CODES)[0]` for WR-02's fix**
- **Found during:** Task 2, running `ruff check` before commit
- **Issue:** Ruff's `FURB192` rule flags `sorted(seq)[0]` as the wrong idiom for computing a minimum, requiring `min(seq)` instead. The plan's `<action>` text specified the `sorted(...)[0]` form literally.
- **Fix:** Used `min(orch_module.UPSTREAM_TIER_TWO_REASON_CODES)` at both sites instead. Functionally identical -- both are a deterministic, hash-order-independent selection of the lexicographically smallest code -- and the five-invocation determinism check (a plan-mandated acceptance criterion) passes identically either way.
- **Files modified:** `tests/test_aa4_suite_governed_stops.py`
- **Verification:** `ruff check` reports 0 findings; the five-invocation loop prints the same code five times; both affected tests pass.
- **Committed in:** `2c93e450bf` (folded into Task 2's own commit before it was made)

**2. [Rule 1 - Bug] Task 3's own docstring text matched the WR-08 acceptance criterion's literal grep target**
- **Found during:** Task 3, running the acceptance-criteria grep before commit
- **Issue:** The `test_the_tautology_test_covers_nothing` docstring explained the WR-08 fix by quoting the literal string `report.covered.values()` in prose, which the acceptance criterion `grep -v '^\s*#' tests/test_aa4_suite_analyser.py | grep -c 'report.covered.values()'` (requiring `0`) matched against -- exactly the hazard 05-03-SUMMARY.md's own equivalent deviation warned about.
- **Fix:** Reworded the sentence to describe the prior behavior ("the first-hit-only `covered` attribution") without spelling out the literal expression.
- **Files modified:** `tests/test_aa4_suite_analyser.py`
- **Verification:** Grep now prints `0`; the test's own assertions and docstring meaning are unaffected.
- **Committed in:** `2d641c430e` (folded into Task 3's own commit before it was made)

---

**Total deviations:** 2 auto-fixed (1 lint-idiom substitution required by the repository's ruff configuration, 1 self-reference matching a grep gate)
**Impact on plan:** Both were necessary to satisfy this same plan's own stated acceptance criteria (a clean `ruff check` and a `0`-count suppression/self-reference grep). Neither widened scope, weakened a gate, or touched a prior-phase file.

## Issues Encountered

None beyond the deviations above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- TEST-02 (ROADMAP criterion 2) remains fully closed, now on a genuinely connectedness-checked
  gate rather than one satisfiable by whole-function co-residence -- CR-01, WR-01, WR-02, and
  WR-08 from `05-REVIEW.md` are all closed.
- The committed governance map Phase 6 will read now attributes every one of the 75 codes to a
  test that genuinely drives it, not to a vocabulary-shape tautology.
- No blockers for subsequent Phase 5 plans or Phase 6 (D8 Gate Closure). This plan touched only
  test-tree files; no `src/hayes_verify/` module was modified.
- CR-02, CR-03, CR-04, WR-03 through WR-07, WR-09 through WR-11 remain open from `05-REVIEW.md`,
  each tracked by its own gap-closure plan per the phase's own reconciliation record.

## Self-Check: PASSED

- `tests/aa4_suite_coverage_analyser.py` - FOUND
- `tests/test_aa4_suite_analyser.py` - FOUND
- `tests/test_aa4_suite_governed_stops.py` - FOUND
- `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` - FOUND
- Commit `c068cfcbdd` - FOUND in `git log --oneline --all`
- Commit `2c93e450bf` - FOUND in `git log --oneline --all`
- Commit `2d641c430e` - FOUND in `git log --oneline --all`

---
*Phase: 05-fixture-test-suite-static-verification*
*Completed: 2026-08-30*
