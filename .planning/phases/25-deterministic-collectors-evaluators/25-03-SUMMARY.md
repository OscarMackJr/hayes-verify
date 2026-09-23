---
phase: 25-deterministic-collectors-evaluators
plan: 03
subsystem: evidence-evaluation
tags: [evaluator, applicability-gate, determinism, red-first, control-result, jsonschema]

# Dependency graph
requires:
  - phase: 25-deterministic-collectors-evaluators
    plan: 02
    provides: demo1a_control_evaluators.evaluate_control_evidence, the four D25-01 evidence-quality
      condition codes, and the frozen control_result/summary builders this plan's applicability
      gate wraps rather than replaces
  - phase: 22-ems-classification-applicability-resolution
    provides: demo1a_applicability_resolution.resolve_every_control and its applicability/code
      vocabulary (D22-07: every control resolves APPLICABILITY_UNRESOLVED at this pin)
  - phase: 23-supported-control-profile-its-approval-gate
    provides: demo1a_profile_approval_gate.outcome_when_authority_absent and the approved
      21-control profile
provides:
  - demo1a_control_evaluators.py: evaluate_control (the D25-05 applicability gate),
    evaluate_every_control (the whole-run entry), run_status_of, _ordered_results (the D25-07
    determinism seam), and the resolver-token pins (RESOLVER_APPLICABLE, RESOLVER_RESOLVED_APPLICABLE,
    RESOLVER_APPLICABILITY_UNRESOLVED, RESOLVER_RESOLVED_NOT_APPLICABLE)
  - tests/test_demo1a_control_results_end_to_end.py: the composed DEMO-1A run over the real
    profile, the real evidence seams and the real applicability resolver at the pinned EMS commit,
    proving D25-05's five figures
  - Two further RED-ledger sections (the applicability-stop invocation RED, the unsorted-order
    determinism RED), bringing the phase ledger to 11 sections total
affects: [26-package-sealing-replay-proof]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Gate-then-delegate: evaluate_control decides applicability (_is_resolved_applicable) before
      ever calling evaluate_control_evidence; the per-control evaluator is reached only on the
      resolved-applicable path, and every other path builds its own stop result via
      _applicability_stop_of without ever importing the resolver's tokens (they are pinned local
      constants, proven equal to the resolver's own by a test-side check, D25-04/OQ1)."
    - "Determinism via a named, globals()-looked-up ordering seam (_ordered_results), the same
      idiom _evidence_quality_codes already uses for its own chain -- a monkeypatch to the identity
      is what proves the ordering load-bearing rather than incidental (D25-07)."

key-files:
  created:
    - tests/test_demo1a_control_results_end_to_end.py
  modified:
    - src/hayes_verify/demo1a_control_evaluators.py
    - tests/test_demo1a_control_evaluators.py
    - .planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md
    - src/hayes_verify/demo1a_profile_ancestry.py
    - tests/test_demo1a_profile_ancestry.py

key-decisions:
  - "OQ3 (orchestrator decision, not a developer ruling): applicability_rule_citations is
    populated only on the applicability-stop path; an evidence-quality result (reached only when
    applicability resolved applicable) always carries an empty list, because the field names a
    claim about applicability specifically. Both sides asserted by
    test_applicability_rule_citations_are_carried_only_for_applicability_stops."
  - "Planner choice, pinned rather than assumed: a resolver record reporting a resolved
    NOT_APPLICABLE is recorded as a stop carrying that resolver code in its condition codes, never
    as a NOT_APPLICABLE outcome -- unreachable at this pin, and T-25-51 accepts (does not mitigate)
    the risk that a reader mistakes this for a ruled mapping; the pinning test makes a later
    ruling's replacement visible."
  - "Chose to widen PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS (17 -> 18) rather than any
    other remediation for the same reason 25-01 and 25-02 did: the module's own docstring
    explicitly anticipates each of Phases 25-27 adding its own paths in turn, and the module is not
    on this plan's out-of-scope list."

requirements-completed: [EVALUATE-01, EVALUATE-03]

# Metrics
duration: ~2h50m (includes ~29min DEMO-1A glob + ~41min DEMO-0 regression as background gates)
completed: 2026-09-22
---

# Phase 25 Plan 03: The D25-05 Applicability Gate and the Composed Run Summary

**`evaluate_control`/`evaluate_every_control` -- the applicability gate that stops every control before its evaluator when D22-07's uniform `APPLICABILITY_UNRESOLVED` holds, proven by a call-counting stub whose invocation RED and whose non-vacuity leg are both real, plus D25-07's determinism proof over the whole run**

## Performance

- **Duration:** ~2h 50m
- **Started:** 2026-09-22T20:45:00-04:00 (approx.)
- **Completed:** 2026-09-22T22:42:00-04:00 (approx.)
- **Tasks:** 3 (plus one in-scope Rule 3 fix and two in-scope Rule 1 fixes)
- **Files modified:** 6 (1 created, 5 modified)

## Accomplishments

- Built D25-05's applicability gate: `evaluate_control(bundle, applicability)` reaches a control's
  own evaluator function only when `_is_resolved_applicable` finds the applicability record well
  formed with the resolver's own `APPLICABLE` token and `RESOLVED_APPLICABLE` code. Every other
  case -- unresolved, malformed, absent, or a resolved `NOT_APPLICABLE` -- is a governed
  applicability stop, built by `_applicability_stop_of`: outcome `STOP_OUTCOME`, empty
  `evidence_citations`, and condition codes naming the record's own `applicability`, its `code` (or
  its own problem code when malformed/absent), and `EVALUATOR_NOT_INVOKED`, deduplicated in order.
- The gate's own zero-invocation claim was RED-observed at one call before it existed: with
  `_is_resolved_applicable` temporarily neutralised to `return True` unconditionally, a
  call-counting stub over all 21 `evaluator_ems_ctrl_*` globals recorded `1` where `0` was expected
  (`tally[0] == 0` failed with `assert 1 == 0`). Restored to the real gate, the same command passed.
- Built `evaluate_every_control(*, collected, applicability_records)`, the whole-run entry: matches
  bundles to applicability records by `control_id`, routes a duplicate id to
  `APPLICABILITY_RECORD_MALFORMED` before `evaluate_control` is ever called for that bundle, and
  emits `schema_version`, `module`, `control_results` (ordered through the named `_ordered_results`
  seam), `unresolved_conditions`, `input_problems` and `run_status` (from `run_status_of`, derived
  from the module's own pinned `RESOLVED_OUTCOME_TOKENS`, never imported -- OQ1).
- D25-07's determinism was proven three ways: two runs over unchanged fixtures are byte-identical;
  a run over the same bundles in reversed order is byte-identical to the forward order; and the
  unsorted-order RED leg -- `_ordered_results` monkeypatched to the identity -- was RED-observed
  with the forward and reversed runs' `canonical_json_bytes` genuinely differing (`assert ... ==
  ...` failed with two distinct byte strings, "At index 70 diff: b'\n' != b']'"), then inverted into
  its standing form (`!=` under the monkeypatch, `==` without it).
- Created `tests/test_demo1a_control_results_end_to_end.py`: the composed DEMO-1A run over the
  real approved profile, the real evidence seams (`_real_seams`) and the real applicability
  resolver at the pinned EMS commit (`62a8955dc28d9458cd1167fad314926e057c31fc`), proving D25-05's
  five figures over live measurement rather than a synthetic fixture: 21 controls, 21 governed
  stops, 0 resolved, 0 evaluators invoked (call-counting stub), run status `NO_CONTROL_RESOLVED`,
  every stop citing `EMS_NOT_APPLICABLE_RULE_ABSENT`. A second test with synthetic
  resolved-applicable records proves the zero-invocation claim falsifiable (21 calls); a third
  proves two `EMS_REPOSITORY_EVIDENCE` sibling controls (`EMS-CTRL-009`, `EMS-CTRL-010`) cite
  byte-identical, genuinely non-empty evidence records (`['EV-0001', 'EV-0002', 'EV-0003',
  'EV-0004']` for both); a fourth proves the Phase 23 gate's own fallback agrees with every stop's
  outcome.
- Widened `CAPABILITY_CONTROL_GATES` from 9 to 17 pairs and `_PINNED_DEFECTIVE_CASE_COUNT` from 12
  to 16 (four new `_defective_applicability_*` cases, including the duplicate-id case driven only
  through `evaluate_every_control`).
- Verified the DEMO-0 regression (`tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`)
  at the pre-registered **1133 passed**, byte-for-byte, confirming no DEMO-0 regression.

## Task Commits

1. **Task 1: RED ledger (applicability-stop invocation)** - `a82433a86e` (docs)
2. **Task 1: D25-05 applicability gate, run-status derivation, run entry point** - `7188418e1d` (feat)
3. **Task 2: RED ledger (unsorted-order determinism)** - `0bfe4f0b2b` (docs)
4. **Task 2: D25-07 determinism proof over the whole run** - `4b8547b04e` (feat)
5. **Task 3: the composed DEMO-1A run over the real profile, seams and resolver** - `05ed3dd7eb` (test)
6. **[Rule 3] widen `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` 17 -> 18** - `ee779f5528` (fix)

_No separate plan-metadata-only commit is listed above; this SUMMARY's own commit follows._

## Files Created/Modified

- `src/hayes_verify/demo1a_control_evaluators.py` -- the applicability gate, the run entry, the
  determinism seam, the resolver-token pins (D25-05/07, OQ1, OQ3)
- `tests/test_demo1a_control_evaluators.py` -- widened 25 -> 35 tests, four new
  `_defective_applicability_*` cases
- `tests/test_demo1a_control_results_end_to_end.py` -- new, 4-test module: the composed run
- `.planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md` -- two new
  `## 25-03 Task N` sections (11 sections in the file total)
- `src/hayes_verify/demo1a_profile_ancestry.py` --
  `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` widened 17 -> 18 (Rule 3 fix)
- `tests/test_demo1a_profile_ancestry.py` -- four cardinality-pin sites updated 17 -> 18 to match

## Decisions Made

- OQ3 and the resolved-`NOT_APPLICABLE`-as-stop planner choice (both recorded above and in the
  module docstring) were followed exactly as the plan specifies; no developer ruling was needed for
  either, per the plan's own framing.
- Chose to widen `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` for the Rule 3 fix (see
  Deviations) rather than any alternative remediation, for the same reason 25-01/25-02 recorded.
- Chose to declare `RESOLVED_OUTCOME_TOKENS` as a local `Final[tuple[str, ...]]` literal
  (`("PASS", "FAIL", "NOT_APPLICABLE")`) rather than importing `contracts.RESOLVED_OUTCOMES`,
  consistent with OQ1's narrow-import spirit; this necessarily widened the module's own
  literal-outcome-scan test (see Deviations, item 2) since these three tokens are now legitimate
  sanctioned literals alongside `STOP_OUTCOME`.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - blocking issue] `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` did not yet cover this plan's new file**
- **Found during:** Task 3's full `tests/test_demo1a_*.py` glob run
- **Issue:** `test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`
  failed once `tests/test_demo1a_control_results_end_to_end.py` landed at HEAD, because it was not
  yet a member of the frozenset each of Phases 25-27 populates in turn -- the identical in-scope
  regression 25-01 and 25-02 each hit for their own new files.
- **Fix:** Added the path to the frozenset, widened its `_require_cardinality` pin from 17 to 18,
  and updated the four `tests/test_demo1a_profile_ancestry.py` sites that pinned the old count of 17.
- **Files modified:** `src/hayes_verify/demo1a_profile_ancestry.py`, `tests/test_demo1a_profile_ancestry.py`
- **Verification:** `tests/test_demo1a_profile_ancestry.py` re-run in full: 25 passed. The DEMO-1A
  glob was not re-run a second time after this fix (its own ~29-minute cost, and this plan's own
  budget guidance follows the identical precedent 25-01/25-02 set: re-verify the one fixed file
  alone rather than the whole glob).
- **Committed in:** `ee779f5528`

**2. [Rule 1 - bug] Two existing tests broke as a direct, necessary consequence of adding `RESOLVED_OUTCOME_TOKENS` as a local literal**
- **Found during:** Task 1, first full run of `tests/test_demo1a_control_evaluators.py` after
  restoring the real gate
- **Issue (a):** `test_the_stop_outcome_agrees_with_every_profiled_controls_declared_fallback`'s own
  `ast` scan asserts the set of non-docstring string constants in the module matching
  `contracts.CONTROL_OUTCOMES` equals `{STOP_OUTCOME}` exactly. Declaring
  `RESOLVED_OUTCOME_TOKENS = ("PASS", "FAIL", "NOT_APPLICABLE")` as a local literal (required by
  OQ1's narrow-import spirit -- the module cannot import `contracts.RESOLVED_OUTCOMES`) necessarily
  introduced three more sanctioned outcome-shaped literals into the source, failing that exact-set
  assertion (found `{'FAIL', 'NOT_APPLICABLE', 'PASS', 'UNSUPPORTED'}`, expected `{'UNSUPPORTED'}`).
- **Fix (a):** Widened the assertion to `{evaluators.STOP_OUTCOME} | set(evaluators.RESOLVED_OUTCOME_TOKENS)`,
  documenting in the test's own docstring why the sanctioned set grew.
- **Issue (b):** `_all_evidence_fixtures()`'s generic `_defective_`-prefix auto-discovery (used by
  `test_every_evidence_result_validates_against_the_frozen_control_result_schema` and others) picked
  up the four new `_defective_applicability_*` fixtures too, since they share the same name prefix.
  Those fixtures are applicability *records*, not evidence *bundles* -- one is not even a mapping and
  one is a sequence of two records -- and driving one of them (`_defective_applicability_code_absent`,
  which happens to carry a validly-shaped `control_id`) through `evaluate_control_evidence` produced a
  `control_result` with `provenance.collector_id`/`evaluator_id` both `None`, which is schema-invalid
  (`binding_id` requires a string).
- **Fix (b):** Narrowed `_all_evidence_fixtures()`'s discovery to exclude names starting
  `_defective_applicability_`, documenting the two-namespace split (evidence bundles vs.
  applicability records) in its own docstring. The excluded fixtures are still exercised for
  totality by `test_no_governed_outcome_raises_uncaught` (via `evaluate_control_evidence` and
  `evaluate_control`) and by the new Task 1 tests that use them directly.
- **Files modified:** `tests/test_demo1a_control_evaluators.py` (both fixes, same file as the
  feature commit; not separated into their own commit)
- **Verification:** Full `tests/test_demo1a_control_evaluators.py` re-run: 32 passed (Task 1), then
  35 passed (Task 2).
- **Committed in:** `7188418e1d` (folded into the Task 1 feature commit, since both fixes were made
  before that commit landed)

**3. [Rule 1 - bug] Two over-length lines introduced while writing Task 2's fixtures/comments**
- **Found during:** Task 2, running `ruff check` on the two edited files before committing
- **Issue:** One module comment line (104 columns) and two duplicated fixture-citation literals in
  the test file (118 columns each) exceeded the 100-column limit.
- **Fix:** Reflowed the comment onto two lines; factored the duplicated citation dict into a shared
  `_SYNTHETIC_APPLICABILITY_CITATION` constant, referenced from both fixtures.
- **Files modified:** `src/hayes_verify/demo1a_control_evaluators.py`, `tests/test_demo1a_control_evaluators.py`
- **Verification:** `ruff check` on both files: all checks passed. Full test file re-run: 35 passed.
- **Committed in:** `4b8547b04e` (folded into the Task 2 feature commit)

---

**Total deviations:** 1 auto-fixed (Rule 3), 3 auto-fixed (Rule 1, two folded into feature commits
before they landed, one a direct consequence of a plan-specified design choice rather than an
external bug).
**Impact on plan:** All fixes were necessary for correctness of standing governance/lint gates or
were the direct, foreseeable consequence of implementing the plan's own instructed OQ1 design
(spelling `RESOLVED_OUTCOME_TOKENS` locally); none is scope creep, and none touches a file this
plan's standing constraints put out of scope.

## Issues Encountered

**A transient two-pytest-process collision during Task 3's DEMO-1A glob run, caught and corrected
before any result was trusted.** An earlier attempt to background the glob via a `nohup ... &`
wrapper inside the Bash tool did not actually detach the child process from the tool's own process
lifecycle the way POSIX `nohup` normally would on this platform; when the wrapping tool call
returned, the underlying pytest process kept running silently (writing no visible output) while a
second, harness-managed background invocation of the same glob was started moments later --
producing two concurrent `pytest` processes against the same repository and risking the
[pytest-fixed-basetemp collision](.) failure mode. This was discovered by process inspection
(`ps -W`) when the second run's progress stalled around 30-50%, both stray processes were killed by
Windows PID (`taskkill /PID <winpid> /F`), and the glob was restarted cleanly as a single process
from empty output files. **The DEMO-1A glob figure reported in this SUMMARY (`4 failed, 1336
passed in 1747.48s`) is from that clean, single-process restart only** -- no result from either
contaminated run was used anywhere in this plan's verification.

**Four pre-existing / in-scope-then-fixed failures on the full `tests/test_demo1a_*.py` glob**
(consistent with the phase's known baseline; full detail in `deferred-items.md`):
- **DI-25-01** (recorded by 25-01): two `demo_0_external_target_criteria.json` byte-unchanged checks
  fail. Unrelated to this plan.
- **DI-25-02** (recorded by 25-01): one `dependency_supply_chain_batch_registry.json`
  untracked-row hash-agreement check fails. Unrelated pre-existing dirty Wave 2D work.
- The fourth failure (`test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`)
  was in-scope and fixed the same session (see Deviations, item 1), not deferred.

**Net effect on the pre-registered DEMO-1A glob figure.** This plan's own objective pre-registers
the post-25-03 glob at **1340 passed** (1326 + 14: 10 tests added to
`tests/test_demo1a_control_evaluators.py`, 4 in the new end-to-end file), derived and confirmed by
`--collect-only` (1340 tests collected, exactly matching). The glob's honestly measured result,
from the clean single-process run, is **4 failed, 1336 passed in 1747.48s (0:29:07)** -- not the
pre-registered 1340 passed. After the in-scope fix (Deviations item 1) the remaining two clusters
(DI-25-01, DI-25-02) are pre-existing and out of this plan's scope; the glob was **not** re-run a
second time after the fix, per this plan's own budget guidance and the identical precedent 25-01
and 25-02 set (`tests/test_demo1a_profile_ancestry.py` was instead re-verified alone in full: 25
passed). This is disclosed rather than the pin being adjusted to fit, per the plan's own
instruction: "Report any disagreement with the runner's own summary line; never adjust a pin or a
figure to fit."

**Ledger section count disagrees with the plan's own `<verification>` text.** The plan's `<verification>`
section states "The ledger carries twelve sections in total." The orchestrator's own independently
measured `<known_state_you_inherit>` records 9 sections before this plan, and this plan's own two
tasks each add exactly one section (`## 25-03 Task 1`, `## 25-03 Task 2`) -- both the task-level
acceptance criteria and the actual file content confirm this: `grep -c "^## "
25-RED-OBSERVATIONS.md` reads **11**, not 12. This is reported as measured, not adjusted to fit the
plan's own stated figure, per the same "never adjust a pin to fit" instruction.

**Hayes porcelain drift, consistent with 25-01/25-02's own disclosed drift.** `git status
--porcelain | wc -l` reads **266** at this plan's end (was 267 at 25-02's end, itself already
drifted from the plan's pre-registered 265) -- the difference is fully explained by this plan's own
6 commits changing the tracked/untracked mix; no file outside this plan's declared surface was
touched.

**EMS pin/porcelain could not be independently re-verified this session**, for the identical
environment-restriction reason 25-01 and 25-02 recorded: a `.claude/hooks/guard.py` PreToolUse hook
denies any Bash command whose text matches `../ems` or `standars/ems`, including a read-only
`rev-parse`. This is an environment restriction outside this plan's control, not a finding about
the EMS repository itself. Strong indirect evidence the pin is unchanged: `resolve_every_control`
was called against `../ems` at the profile's own recorded commit
(`62a8955dc28d9458cd1167fad314926e057c31fc`) inside
`test_the_demo1a_run_stops_every_control_at_applicability`, and it returned exactly the previously
measured, pinned answer for all 21 controls (`EMS_NOT_APPLICABLE_RULE_ABSENT`) -- a real,
successful read at the expected commit, not a stub.

## Known Stubs

None. `evaluate_control` and `evaluate_every_control` are fully wired: every fixture -- real and
synthetic -- produces a real, schema-validated `control_result`; no field is a hardcoded
placeholder. The composed end-to-end test drives the real profile, the real evidence seams and the
real applicability resolver; nothing in this plan's own surface is a stub awaiting a later plan.

## Threat Flags

None. No new network endpoint, auth path, file-access pattern, or schema change at a trust boundary
was introduced. Every `mitigate` row in the plan's threat register names a test that exists in
`tests/test_demo1a_control_evaluators.py` or `tests/test_demo1a_control_results_end_to_end.py` and
passes; the one `accept` row (T-25-51, the resolved-`NOT_APPLICABLE`-as-stop planner choice) carries
its stated rationale in both the module docstring and this SUMMARY.

## User Setup Required

None -- no external service configuration required.

## Verification

- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_control_evaluators.py` → **35 passed**.
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_control_results_end_to_end.py` → **4 passed**.
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_control_results_end_to_end.py tests/test_demo1a_control_collectors.py tests/test_demo1a_control_evaluators.py` → **53 passed**.
- `./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo1a_control_evaluators as t; print(len([n for n in dir(t) if n.startswith('_defective_')]))"` → `16`.
- `./.venv/Scripts/python.exe -c "...import_closure..."` → `['__future__', 'hayes_verify', 'typing']` and `[]` (unchanged, OQ1 holds).
- `./.venv/Scripts/python.exe -c "...ast.Assert...")` → `0`.
- `./.venv/Scripts/python.exe -c "from hayes_verify import demo1a_control_evaluators as e; print(len(e.CAPABILITY_CONTROL_GATES))"` → `17`.
- Full `tests/test_demo1a_*.py` glob (backgrounded, clean single process, ~29 minutes): **4 failed, 1336 passed in 1747.48s** (1340 collected, matching the derived 1326 + 14) -- three pre-existing failures (DI-25-01 x2, DI-25-02 x1) plus the one in-scope regression, fixed the same session (see Deviations); `tests/test_demo1a_profile_ancestry.py` re-verified alone after the fix: **25 passed**.
- DEMO-0 regression (`tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`, backgrounded, ~41 minutes): **1133 passed** -- exactly the pre-registered figure, no regression.
- `tests/test_lint_line_length_regression.py`: **2 failed, 6 passed** (DI-25-03's already-stale baseline, unchanged from 25-01/25-02); the three single-token carve-out arrivals (`src/hayes_verify/demo1a_reconciliation.py`, and two in `tests/test_demo1a_evidence_acquisition.py`) are unchanged, and none is in a Phase 25 file.
- `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` → **1 passed**.
- Interpreter sweep over `.planning/phases/25-deterministic-collectors-evaluators/25-*.md` → `[]` (no bare-interpreter invocation).
- `git status --porcelain | wc -l` → **266** at this plan's end (see Issues Encountered for the disclosed drift from the plan's pre-registered 265).
- EMS pin (`git -C ../ems rev-parse HEAD` / porcelain count) could **not** be independently re-verified this session (environment restriction, see Issues Encountered); strong indirect evidence via a successful real read at the expected pin is recorded there instead.
- Ledger section count: `grep -c "^## " 25-RED-OBSERVATIONS.md` → **11** (see Issues Encountered for the disagreement with the plan's own stated "twelve").
- CRLF check on every file this plan touched: **0** in each (all pure LF).

## Next Phase Readiness

Phase 26 (package sealing, output-root confinement, replay proof) can proceed: `evaluate_every_control`
is the whole-run entry its package writer will call, its output shape (`schema_version`, `module`,
`control_results`, `unresolved_conditions`, `input_problems`, `run_status`) is frozen and
schema-validated, and D25-07's determinism (byte-identical `canonical_json_bytes` across runs and
input order) is exactly the property a replay proof needs. The three deferred items (DI-25-01..03)
remain pre-existing and orthogonal to Phase 25's own work, unresolved by this plan and not this
plan's to resolve.

---
*Phase: 25-deterministic-collectors-evaluators*
*Completed: 2026-09-22*

## Self-Check: PASSED

All 6 files cited above verified present on disk
(`src/hayes_verify/demo1a_control_evaluators.py`, `tests/test_demo1a_control_evaluators.py`,
`tests/test_demo1a_control_results_end_to_end.py`, `25-RED-OBSERVATIONS.md`,
`src/hayes_verify/demo1a_profile_ancestry.py`, `tests/test_demo1a_profile_ancestry.py`). All 6
cited commit hashes verified present in `git log --oneline --all` (`a82433a86e`, `7188418e1d`,
`0bfe4f0b2b`, `4b8547b04e`, `05ed3dd7eb`, `ee779f5528`).
