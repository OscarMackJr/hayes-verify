---
phase: 14-v1-0-debt-triage
plan: 06
subsystem: testing
tags: [pytest, ast, run-orchestration, tier-classification, red-green]

requires:
  - phase: 14-01
    provides: "the 19-row `14-DEBT-TRIAGE.md` census and its V1-02/V1-04/V1-05 row classifications this plan discharges"
  - phase: 14-03
    provides: "the shared `tests/test_aa4_run_orchestration.py` state this plan appends to, left undisturbed"
provides:
  - "V1-02 (W1) discharged: an AST-and-behaviour gate proving seal_blocked_run's single record-construction site is adjacent to its single validation site, and that gate-unmet paths genuinely leave sealed_record None"
  - "V1-04/V1-05 (W3/W4) discharged together: an interlock test pinning that Phase 4's tier-two codes[0] arm is order-dependent, and that Phase 3's PRIMARY_REASON_PRECEDENCE ordering is what makes the real-world result correct"
affects: [14-07]

tech-stack:
  added: []
  patterns:
    - "AST-and-behaviour two-leg gate shape for a single-validation-site totality claim (Leg 1 structural, Leg 2 behavioural, Leg 3 positive-path)"
    - "Reversed-order control as the load-bearing leg of an interlock test: the forward-order assertion alone would be indistinguishable from an arm that computes precedence itself"

key-files:
  created: []
  modified:
    - tests/test_aa4_run_orchestration.py

key-decisions:
  - "Task 1's Leg 2 does not drive 'gate 1 unmet' or 'gate 2 unmet' as the plan's <behavior> block assumed. Re-measured against the live tree: neither gate, by itself, forces sealed_record to None -- ORCH-01/ORCH-03 require the record to seal *regardless* of the upstream-results (gate 1) and authorization (gate 2) outcomes, confirmed by this file's own pre-existing test_absent_authorization_still_seals_a_complete_record (gate 2 maximally unmet, record still built) and test_required_underlying_result_set_is_frozen_at_three (gate 1 maximally unmet -- all three providers raising -- record still built). The three paths that actually leave sealed_record None are gate 3 (result_aggregation) refusing a computed PASS aggregate, a failed clock seam, and a failed provenance seam -- all three used instead, named individually rather than silently substituting the plan's assumed pair. Per binding_constraints \"Measurement beats this plan\", this disagreement is recorded here rather than adopted silently."
  - "Task 1's Leg 2 RED capture used the 'stronger control' variant named in the plan (a real production mutation observed to fail), not the fallback synthetic-SealedRunOutcome variant -- substituting the plan's assumed 'gate-1 path' mutation with a mutation of the actual blocking condition (`if pass_refused or not clock_usable or provenance_seam_failed:`), since gate 1 was never the blocking condition to begin with (see decision above)."

patterns-established: []

requirements-completed: []

duration: 40min
completed: 2026-09-08
---

# Phase 14 Plan 06: W1 and W3/W4 Missing-Assertion Closure Summary

**Added an AST-and-behaviour totality gate for `seal_blocked_run`'s single validation site (V1-02) and a five-leg interlock test pinning Phase 4's `codes[0]` arm to Phase 3's reason-code ordering (V1-04/V1-05), both RED-observed against real production and test-fixture mutations before being believed; no production file changed.**

## Performance

- **Duration:** ~40 min
- **Tasks:** 2 completed
- **Files modified:** 1 (`tests/test_aa4_run_orchestration.py`; `git diff --quiet -- src/` exits `0`)

## Accomplishments

- `tests/test_aa4_run_orchestration.py::test_every_sealed_record_passed_through_the_single_validation_site`
  discharges V1-02 (W1): an AST leg proves `seal_blocked_run` is single-exit with exactly one
  `record` assignment and exactly one `_call_record_validator` call site (in the function and in
  the whole module); a behavioural leg drives three real gate-unmet paths and asserts
  `sealed_record is None` on each; a positive-path leg proves a built record demonstrably reached
  gate 4 rather than being an empty dict.
- `tests/test_aa4_run_orchestration.py::test_the_tier_two_primary_reason_rests_on_phase_threes_ordering`
  discharges V1-04 (W3) and V1-05 (W4) together: it pins the symptom's tier-2-only placement, pins
  that the symptom is last in `aa4_real_evidence.PRIMARY_REASON_PRECEDENCE`, drives the tier-2 arm
  with the real Phase-3 order (cause wins) and the reversed order (symptom wins, proving order
  dependence), and contrasts the tier-1 arm's order-independence.
- Four RED captures taken and recorded verbatim below, each against a real, unrepaired condition
  (two production-file mutations for Task 1, two test-file monkeypatches for Task 2), each
  reverted before the next step and confirmed reverted by `git diff --quiet -- src/` / a clean
  `git diff --stat` on the test file.
- `git diff --quiet -- src/` exits `0` after both tasks; no production file changed for the whole
  plan.
- `seal_blocked_run`'s actual shape was re-derived rather than trusted from the plan's
  `<interfaces>` block, and one further correction was found and recorded (see § Deviations):
  the plan's own `<behavior>` text ("gate 1, gate 2 or gate 3 is unmet") does not match the live
  tree for gates 1 and 2.

## Task Commits

Each task was committed atomically:

1. **Task 1: W1 -- prove every returned record passed through the single validation site** - `4533c3bd08` (test)
2. **Task 2: W3/W4 -- pin the interlock between Phase 4's codes\[0\] and Phase 3's ordering** - `8777d5ccce` (test)

_Both tasks are pure test additions; no `feat`/`refactor` commit exists because no production file
was touched (see § RED Captures for why the reverts left no trace)._

## Files Created/Modified

- `tests/test_aa4_run_orchestration.py` -- added
  `test_every_sealed_record_passed_through_the_single_validation_site` (116 added lines) and
  `test_the_tier_two_primary_reason_rests_on_phase_threes_ordering` (94 added lines). Both diffs
  are additions-only; every pre-existing line, including Wave 3's
  `test_upstream_tier_sets_classify_no_code_no_module_declares`, is byte-identical to its
  pre-plan form.

## Measured Shape of `seal_blocked_run` (V1-02 / W1)

Re-derived directly against the live tree via `ast`, not quoted from the audit or from this
plan's `<interfaces>` block:

```
returns 1
record assigns 1
validator calls in func 1
validator calls in module 1
```

This matches `14-06-PLAN.md`'s own `<interfaces>` re-derivation exactly: `seal_blocked_run` is
single-exit, `record` is assigned exactly once (inside a guarded block), and
`_call_record_validator` (the sole validation seam) has exactly one call site, immediately after
the assignment with no intervening branch, return, or raise. **This does not match the audit's
own characterisation** ("Phase 4 has ~32 `_seal` paths and one validated") -- there are not ~32
validated-or-not return arms; there is one record-construction site adjacent to one validation
site, and every other code path in the function leaves `record` as `None`. The plan's own
`<interfaces>` block had already flagged this discrepancy for re-derivation; this task confirms it
by direct AST measurement rather than by reading the plan's prose.

A second, independent discrepancy was found in the plan's own `<behavior>` block (not flagged in
`<interfaces>`), detailed next.

## Correction: which gates actually force `sealed_record` to `None`

The plan's Task 1 `<behavior>` states: *"When gate 1, gate 2 or gate 3 is unmet, `seal_blocked_run`
returns `sealed_record is None`."* Measured against the live tree, this is **not correct for gates
1 and 2**:

- **Gate 1 (`underlying_results`) unmet does not force `sealed_record is None`.** Confirmed by two
  pre-existing tests already in this file, neither disturbed by this plan:
  `test_absent_authorization_still_seals_a_complete_record`'s sibling
  `test_required_underlying_result_set_is_frozen_at_three` drives all three upstream providers
  raising (the most extreme gate-1-unmet case possible) and asserts `outcome.sealed_record is not
  None`. By design (ORCH-01's "persists ... rather than failing to persist"), the module exists
  specifically to seal *blocked* runs -- a gate-1 failure is exactly the condition the record is
  built to describe, not a condition that prevents building it.
- **Gate 2 (`run_authorization`) unmet does not force `sealed_record is None`.** Confirmed by the
  pre-existing `test_absent_authorization_still_seals_a_complete_record`: authorization absent
  (the worst gate-2 stop) still yields `outcome.sealed_record is not None` (ORCH-03 requires the
  authorization metadata on the sealed record *regardless* of the authorization outcome).
- **Gate 3 (`result_aggregation`) unmet genuinely does force `sealed_record is None`** -- this is
  the real blocking condition among the three the plan named, confirmed by the pre-existing
  `test_pass_aggregate_is_refused_at_sealing_under_its_own_code`.
- The other two genuine `sealed_record is None` paths are **not** gate 1/2/3 at all: a clock seam
  that cannot deliver a usable instant, and a provenance seam that fails. Both are evaluated
  *before* gate 4 and both are already covered by pre-existing tests
  (`test_raising_provenance_seam_names_its_own_code_and_blocks_sealing`,
  `test_malformed_provenance_seam_refuses_to_seal`) that this plan's Leg 2 reuses rather than
  duplicates.

Task 1's Leg 2 therefore drives **gate 3 (result_aggregation) unmet, a failed clock seam, and a
failed provenance seam** as its three named paths -- three genuinely distinct paths that leave
`record` as `None`, satisfying the acceptance criterion's "at least three distinct gate-unmet
paths" even though two of the plan's three named gates (1 and 2) turned out not to be
gate-unmet-forces-`None` paths at all. This is stated plainly here per binding_constraints
"Measurement beats this plan" rather than silently substituted.

## Leg 2's Control Choice (Task 1)

Per the plan's action text, Leg 2's RED capture offered two options: "monkeypatching the gate-1
path so it returns a record where it should not," or the fallback synthetic-`SealedRunOutcome`
assertion. Because gate 1 (and gate 2) are not blocking paths at all (see correction above),
the plan's literal gate-1 mutation does not apply. The **stronger control** was used instead,
adapted to the paths that are actually real: the guard condition
`if pass_refused or not clock_usable or provenance_seam_failed:` was temporarily replaced with
`if False:`, forcing all three of Leg 2's real paths to attempt record construction when they
should not. This is a real production mutation, observed to fail (see RED Capture 2 below), then
reverted -- the same class of control the plan asked for, substituting the actually-blocking
condition for the assumed one.

## RED Captures (verbatim)

### Capture 1 -- Task 1, Leg 1 (AST), a synthetic second `record` assignment

Mutation applied at `src/hayes_verify/aa4_run_orchestration.py` immediately after
`record: dict | None = None` (:1089):

```python
    record: dict | None = None
    if False:
        record = {"schema_version": "IMPOSSIBLE", "record_kind": "IMPOSSIBLE"}
```

Command:
```
./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "single_validation_site" --basetemp=.pytest-temp
```
```
        assert len(record_assigns) == 1, (
            f"expected exactly one `record` assignment in seal_blocked_run, found "
            f"{len(record_assigns)}"
        )
E       AssertionError: expected exactly one `record` assignment in seal_blocked_run, found 2
E       assert 2 == 1
E        +  where 2 = len([<ast.Name object at 0x0000018330C26B50>, <ast.Name object at 0x0000018330C3F990>])

tests\test_aa4_run_orchestration.py:1525: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_aa4_run_orchestration.py::test_every_sealed_record_passed_through_the_single_validation_site
1 failed, 56 deselected in 0.40s
```
Fails on the record-assignment count, naming `2`, as required. Reverted immediately after; `git
diff --quiet -- src/` exit code: **0**.

### Capture 2 -- Task 1, Leg 2 (behavioural), the blocking condition disabled

Mutation applied at `src/hayes_verify/aa4_run_orchestration.py:1106`:
`if pass_refused or not clock_usable or provenance_seam_failed:` replaced with
`if False:  # SYNTHETIC MUTATION -- was: pass_refused or not clock_usable or provenance_seam_failed`.

Command:
```
./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "single_validation_site" --basetemp=.pytest-temp
```
```
        gate3_outcome = _seal(
            tmp_path=tmp_path / "gate3",
            evidence_envelope_provider=_evidence("ready_static"),
            authorization_provider=_clean_authorization_provider(),
        )
>       assert gate3_outcome.sealed_record is None, "gate 3 (result_aggregation) unmet path"
E       AssertionError: gate 3 (result_aggregation) unmet path
E       assert {'aggregate_underlying_result': 'PASS', 'authorization': {'authorization_id': 'FIXTURE-NOT-A-GRANT-001', 'consumed': F...', 'unmet_prerequisite': None}, {'gate': 'record_persistence', 'outcome': 'ENTERED', 'unmet_prerequisite': None}], ...} is None
E        +  where {'aggregate_underlying_result': 'PASS', ...} = SealedRunOutcome(envelope={...}).sealed_record

tests\test_aa4_run_orchestration.py:1561: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_aa4_run_orchestration.py::test_every_sealed_record_passed_through_the_single_validation_site
1 failed, 56 deselected in 0.33s
```
Fails at Leg 2's first assertion (Path 1, gate 3), named by its own assertion message. Reverted
immediately after; `git diff --quiet -- src/` exit code: **0**.

### Capture 3 -- Task 2, Leg 2, `PRIMARY_REASON_PRECEDENCE` monkeypatched with the symptom moved first

Mutation applied as a one-off `monkeypatch.setattr` inside the test (removed before commit; the
shipped test carries no monkeypatch):
```python
monkeypatch.setattr(
    aa4_real_evidence,
    "PRIMARY_REASON_PRECEDENCE",
    ("EVIDENCE_ACQUISITION_NOT_ATTEMPTED",) + tuple(
        c for c in aa4_real_evidence.PRIMARY_REASON_PRECEDENCE
        if c != "EVIDENCE_ACQUISITION_NOT_ATTEMPTED"
    ),
)
```

Command:
```
./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "phase_threes_ordering" --basetemp=.pytest-temp
```
```
        precedence = aa4_real_evidence.PRIMARY_REASON_PRECEDENCE
>       assert precedence[-1] == symptom, "symptom must be the last entry in PRIMARY_REASON_PRECEDENCE"
E       AssertionError: symptom must be the last entry in PRIMARY_REASON_PRECEDENCE
E       assert 'EVIDENCE_PRO...ARKER_PRESENT' == 'EVIDENCE_ACQ...NOT_ATTEMPTED'
E         
E         - EVIDENCE_ACQUISITION_NOT_ATTEMPTED
E         + EVIDENCE_PROMOTION_MARKER_PRESENT

tests\test_aa4_run_orchestration.py:1616: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_aa4_run_orchestration.py::test_the_tier_two_primary_reason_rests_on_phase_threes_ordering
1 failed, 56 deselected in 0.44s
```
Fails on Leg 2's ordering assertion, as expected. Removed immediately after; the shipped test
carries no monkeypatch.

### Capture 4 -- Task 2, Leg 1, `UPSTREAM_TIER_ONE_REASON_CODES` monkeypatched to include the symptom

Mutation applied as a one-off `monkeypatch.setattr` inside the test (removed before commit):
```python
monkeypatch.setattr(
    module,
    "UPSTREAM_TIER_ONE_REASON_CODES",
    module.UPSTREAM_TIER_ONE_REASON_CODES | {"EVIDENCE_ACQUISITION_NOT_ATTEMPTED"},
)
```

Command:
```
./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "phase_threes_ordering" --basetemp=.pytest-temp
```
```
        # -- Leg 1: W4's placement. The symptom is tier-2, and never tier-1, in both directions.
        assert symptom in module.UPSTREAM_TIER_TWO_REASON_CODES, "symptom must be classified tier-2"
>       assert symptom not in module.UPSTREAM_TIER_ONE_REASON_CODES, "symptom must not be tier-1"
E       AssertionError: symptom must not be tier-1
E       assert 'EVIDENCE_ACQUISITION_NOT_ATTEMPTED' not in frozenset({'EVIDENCE_ACQUISITION_NOT_ATTEMPTED', 'EVIDENCE_AUTHORIZATION_ABSENT', 'EVIDENCE_AUTHORIZATION_MALFORMED', 'EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE', 'EVIDENCE_CLOCK_MALFORMED', 'EVIDENCE_CLOCK_UNAVAILABLE', ...})
E        +  where frozenset({...}) = module.UPSTREAM_TIER_ONE_REASON_CODES

tests\test_aa4_run_orchestration.py:1606: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_aa4_run_orchestration.py::test_the_tier_two_primary_reason_rests_on_phase_threes_ordering
1 failed, 56 deselected in 0.42s
```
Fails on Leg 1's placement assertion, as expected. Removed immediately after; the shipped test
carries no monkeypatch.

After all four reverts, both `git diff --quiet -- src/` (exit `0`) and a byte-diff of the test
file (`git diff --stat`, additions-only against each commit) confirm no synthetic mutation
survived into either commit.

## Enforcing Tests Now in the Tree

- **V1-02 (W1):** `tests/test_aa4_run_orchestration.py::test_every_sealed_record_passed_through_the_single_validation_site`
- **V1-04 (W3) and V1-05 (W4):** `tests/test_aa4_run_orchestration.py::test_the_tier_two_primary_reason_rests_on_phase_threes_ordering`

## Decisions Made

- See frontmatter `key-decisions` for the two load-bearing decisions (the gate-1/gate-2
  correction, and the Leg 2 RED-control substitution). Both are re-derivations required by the
  plan's own "measurement beats this plan" clause, not deviations under Rules 1-4.

## Deviations from Plan

**None under Rules 1-4** -- no bug fix, missing-functionality addition, blocking-issue fix, or
architectural change was made; both tasks are pure test additions and `git diff --quiet -- src/`
exits `0` throughout.

**Plan-text correction (explicitly authorised by binding_constraints "Measurement beats this
plan"):** Task 1's `<behavior>` block named "gate 1, gate 2 or gate 3 unmet" as the paths that
force `sealed_record is None`. Measured against the live tree, gates 1 and 2 do not have this
property (see § Correction above); gate 3, a clock-seam failure, and a provenance-seam failure do.
The shipped test drives the three paths that are actually real, and this document, the test's own
docstring/comments, and the frontmatter `key-decisions` all state the discrepancy plainly rather
than silently adopting the plan's assumed framing.

No gate-unmet path was silently dropped: all three paths the plan asked for in spirit (a totality
gate over the paths that leave `record` as `None`) are driven; only the literal gate names
differ from the plan's assumption, for the reason measured and recorded above.

## Issues Encountered

- **`requirements.mark-complete DEBT-02` ticked the box again, as anticipated.** Running the
  standard state-update step (this plan's frontmatter lists `requirements: [DEBT-02]`) flipped
  `.planning/REQUIREMENTS.md` line 119 to `- [x] **DEBT-02**`. Reverted by hand back to `- [ ]`
  immediately after, and the inline note beneath it (lines 123-129) was updated in place to name
  plan 14-06 instead of 14-05 and to record that this is the same known SDK behavior Wave 5 (plan
  14-05) already hit once (checking a multi-plan requirement box on the first contributing plan
  rather than the last). `.planning/REQUIREMENTS.md` stayed pure LF (no CRLF introduced) across
  the edit. Confirmed unticked after the revert: `grep -n "DEBT-02" .planning/REQUIREMENTS.md`
  shows `- [ ] **DEBT-02**` on line 119.
- **`.planning/ROADMAP.md` picked up one bare-LF regression from `roadmap.update-plan-progress`,**
  exactly as CLAUDE.md's § Environment invariants records has happened on every prior wave of this
  phase (five for five). The Phase 14 progress-table row (`| 14. v1.0 Debt Triage | v2.1 | 6/7 |
  In Progress|  |`) landed with a bare `\n` instead of `\r\n`. Repaired by a raw-byte replacement
  of that exact line; re-measured afterward: `CRLF 475, bareCR 2, bareLF 3` -- identical to the
  pre-edit baseline stated in CLAUDE.md, and the only two changed lines in the file (`git diff`
  confirms) are the `14-06-PLAN.md` checkbox and the progress-table row, both content changes, not
  line-ending damage.
- **`state.advance-plan` / `state.update-progress` produced a milestone-wide `percent: 100` /
  `completed_plans: 135` in `STATE.md`'s frontmatter,** even though `14-07-PLAN.md` has not been
  executed and the milestone is not complete. This is the SDK behavior already on record
  (`state.* SDK rederives progress from SUMMARY presence`): `total_plans: 135` in `STATE.md`
  appears to predate `14-07-PLAN.md`'s creation and was never bumped to `136` when all seven
  phase-14 plans were authored together in one planning session, so `completed_plans` reaching
  `135` reads as "100%" rather than "6 of 7 phase-14 plans, 14-07 still pending." This plan does
  not hand-correct `total_plans`/`completed_plans`/`percent` in `STATE.md`'s frontmatter: no prior
  phase-14 plan summary (14-01 through 14-05) recorded having corrected this same field, the
  milestone-wide true total cannot be re-derived from this plan's own surface without auditing
  every prior phase, and `status: executing` (not `complete`) and `Plan: 7 of 7` (the current
  position, correctly naming 14-07 as next) are both accurate and are the fields a reader should
  trust over the numeric `percent`. Flagged here per "re-read the frontmatter after every state
  call" so `14-07` (or verification) does not read `percent: 100` as evidence the milestone is
  done.

## User Setup Required

None -- no external service configuration required.

## Verification

- `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py tests/test_aa4_real_evidence.py --basetemp=.pytest-temp` → `116 passed`
- `./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_aa4_run_orchestration.py` → `All checks passed!`
- `git diff --quiet -- src/; echo "src-unchanged-exit=$?"` → `0`
- `git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md; echo "audit-unchanged-exit=$?"` → `0`
- Worktree-baseline command (`14-01-PLAN.md` Task 2 shape): `untracked: 250 >=245: True`,
  `wave2d_modified_tracked: 7 ==7: True`
- The Wave 2 four-state record gate (`tests/test_governance_coverage_phase_fourteen_checkpoint.py`)
  still passes: `3 passed`. Not re-opened, not re-ruled, not re-verified -- only re-run to confirm
  this plan did not disturb it.
- `.planning/REQUIREMENTS.md` line 119 reads `- [ ] **DEBT-02**` (unticked) as of this plan's
  close. The standard `requirements.mark-complete DEBT-02` state-update step did tick it (this
  plan's own frontmatter lists `requirements: [DEBT-02]`), and it was reverted by hand immediately
  after per CLAUDE.md's explicit override ("DO NOT MARK DEBT-02 COMPLETE") -- see § Issues
  Encountered for the full account.
- No full-suite run taken in this plan, per budget (`14-07` holds the one budgeted run).

## Known Stubs

None.

## Threat Flags

None -- both tasks add pure assertion functions to an existing test file, reading only module
constants, the module's own AST, and fixture-built or synthetic envelopes. No new network,
credential, or live-evidence surface. The two RED-capture mutations to `src/` were temporary,
reverted before commit, and confirmed reverted by `git diff --quiet -- src/`.

## Next Phase Readiness

- All three of this plan's items (V1-02, V1-04, V1-05) are discharged by name; `14-DEBT-TRIAGE.md`'s
  10 live rows are reduced by three, leaving seven for `14-07` to account for in its closing tally.
- `14-07` holds the phase's one budgeted full-suite run and should re-confirm `116` (or more) tests
  pass across both files touched here, alongside everything else the phase has changed.

## Self-Check: PASSED

- `FOUND: tests/test_aa4_run_orchestration.py`
- `FOUND: .planning/phases/14-v1-0-debt-triage/14-06-SUMMARY.md`
- `FOUND: 4533c3bd08` (Task 1 commit)
- `FOUND: 8777d5ccce` (Task 2 commit)

---
*Phase: 14-v1-0-debt-triage*
*Completed: 2026-09-08*
