---
phase: 04-run-orchestration
plan: 07
subsystem: testing
tags: [pytest, jsonschema, aa4, run-orchestration, threat-model, non-vacuity]

# Dependency graph
requires:
  - phase: 04-run-orchestration (04-01 through 04-06)
    provides: >
      the widened governed-result check enum (04-01), aa4_sealed_run_record.schema.json (04-02),
      the six committed envelope fixtures plus the synthetic consumed-authorization grant
      (04-03), aa4_run_record_sink.py (04-04), aa4_run_orchestration.py's decision module and its
      29 ORCH_ codes (04-05), and the ORCH-01/02/03 test harness plus golden sealed record
      (04-06) this plan reuses unchanged
provides:
  - "ORCH-04 proved falsifiable: PASS proved reachable (pure function and end to end) before any
     suppression assertion, a 9-case suppression matrix, the sealing refusal under its own code
     with no downgrade, the tier boundary in three directions, tier-completeness against all
     three upstream modules' declared vocabularies, and the frozen required-underlying set"
  - "ORCH-05 proved: expiry named as the primary reason on the committed AA4-BLUTO-ONE-RUN-002
     record; already-consumed refused under a distinct code on plan 04-03's synthetic fixture;
     status/window independence across all four combinations; the Z-vs-+00:00 offset-form hazard
     pinned onto the committed window's own boundary; a broken clock never yields an
     authorization pass"
  - "ORCH-06 proved: every stopping gate names itself and a non-empty unmet prerequisite; the
     gate trail always carries one entry per gate including NOT_REACHED; the derived-consequence
     code never displaces a real cause; the record's own trail and the envelope's resolved trail
     are two complete, agreeing views; the gate vocabulary matches the schema enum exactly"
affects: [04-08-implementation-review, 06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Positive-control-before-suppression ordering for aggregation-style vocabulary claims (D4-13)"
    - "In-test envelope derivation from committed fixtures (mutate a copy's reasons/state) rather
       than authoring new fixture files, when the derivation logic is itself the thing under test"
    - "expected_stopped-set assertions per gate-trail scenario, naming the full set of gates
       expected to STOP rather than asserting only the target gate, so structural couplings
       between gates (e.g. gate1 PASSED implies gate3 STOPPED in this module) are surfaced rather
       than papered over"

key-files:
  created: []
  modified:
    - tests/test_aa4_run_orchestration.py

key-decisions:
  - "Task1's positive-control end-to-end arm uses plan 04-03's synthetic consumed authorization
     fixture (per the plan's own interfaces text); the sealing-refusal test uses Phase 3's
     genuinely clean sibling fixture instead, since ORCH_AUTHORIZATION_ALREADY_CONSUMED outranks
     ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING in PRIMARY_REASON_PRECEDENCE and would otherwise
     become the primary_reason instead of the code under test"
  - "The offset-form hazard test pins the clock digit-for-digit onto the committed record's own
     window_start_utc boundary (not window_end): only at the start boundary does a naive
     '+00:00' vs 'Z' string comparison introduce a spurious ORCH_AUTHORIZATION_EXPIRED, which is
     what the required non-vacuity demonstration (raw-string-comparison substitution) confirmed"
  - "Gate-trail scenarios assert an exact expected_stopped set per case rather than asserting
     'no other gate stopped' unconditionally: this module's design makes gate1 PASSED and gate3
     STOPPED mutually exclusive-yet-coupled (aggregate is PASS iff all three underlying results
     are PASS, and a PASS aggregate is always refused at gate 3), so the run_authorization,
     record_conformance, and record_persistence scenarios necessarily co-stop gate1 alongside the
     gate under test; only the underlying_results and result_aggregation scenarios stop exactly
     one gate. Documented in the test's own docstring rather than silently asserted"
  - "unmet_prerequisite is asserted to be a non-empty string for every stopping gate (matching the
     module's own actual behaviour) rather than universally asserting it is 'not a bare code' --
     for run_authorization/result_aggregation/record_conformance/record_persistence the module's
     shipped 04-05/04-06 implementation legitimately surfaces the ORCH_ code itself (byte-pinned
     by the D4-03 golden fixture), which was left untouched per this plan's file scope; only
     gate1's composed 'module:classification' format was asserted to differ structurally from a
     bare code, since that is the one gate whose format is genuinely distinct"

patterns-established:
  - "For a pure aggregation function that legitimately CAN return a value later refused at a
     higher layer (PASS here), assert reachability of that value directly, before any suppression
     test, and require the removal-of-the-value non-vacuity demonstration to show that the
     positive-control test (and only it, plus its sealing-refusal counterpart) fails while the
     suppression matrix stays green"

requirements-completed: [ORCH-04, ORCH-05, ORCH-06]

# Metrics
duration: 45min
completed: 2026-08-29
---

# Phase 04 Plan 07: ORCH-04/05/06 behavioural proofs Summary

**Appended 34 tests (50 collected cases) to `tests/test_aa4_run_orchestration.py` proving PASS is
reachable-yet-always-refused, expiry and consumption are named distinctly, and every gate stop
leaves a complete, self-naming trail — with all four required non-vacuity demonstrations observed
failing under a real perturbation and then restored green.**

## Performance

- **Duration:** ~45 min
- **Tasks:** 3
- **Files modified:** 1 (`tests/test_aa4_run_orchestration.py`)
- **Suite:** 498 → 532 passed (whole suite); 16 → 50 passed (this file); 0 failed, 0 errors

## Accomplishments

- **ORCH-04 made falsifiable.** `test_aggregation_returns_pass_on_an_all_clean_input` asserts
  `aggregate_underlying_results(("PASS","PASS","PASS")) == "PASS"` and, end to end, that a sealed
  attempt over the all-clean set records a computed aggregate of `PASS` in its envelope detail —
  written and asserted *before* the 9-case suppression matrix
  (`test_pass_is_suppressed_when_any_underlying_result_is_not_clean`), so the suppression tests
  mean something. `test_pass_aggregate_is_refused_at_sealing_under_its_own_code` proves the
  refusal is a refusal (own code, `sealed_record is None`, nothing written) rather than a
  downgrade. Tier boundary proved in three directions
  (`test_tier_one_maps_to_unresolved_and_tier_two_maps_to_fail`), tier-completeness proved by
  importing all three upstream modules and checking their whole declared
  `PRIMARY_REASON_PRECEDENCE` tuples are covered
  (`test_upstream_tier_sets_classify_every_code_each_module_declares`), malformed-envelope and
  unclassified-code stops proved (`test_malformed_upstream_envelope_is_a_tier_one_stop`), and the
  required set proved frozen at three with no caller lever
  (`test_required_underlying_result_set_is_frozen_at_three`).
- **ORCH-05 proved.** Expiry is the committed record's `primary_reason`
  (`test_expired_committed_authorization_is_refused_by_name`); already-consumed is refused under a
  distinct code on plan 04-03's synthetic fixture
  (`test_consumed_authorization_is_refused_distinctly_from_expired`); status and window are proved
  independent across all four combinations
  (`test_status_and_window_are_evaluated_independently`); the `Z`/`+00:00` hazard is proved
  guarded, pinned onto the committed window's own start boundary
  (`test_timestamp_offset_form_does_not_change_the_refusal`); a broken clock never yields a pass
  (`test_broken_clock_never_reports_an_authorization_pass`).
- **ORCH-06 proved.** Every stopping gate names itself and a non-empty unmet prerequisite
  (`test_gate_trail_names_the_gate_and_the_unmet_prerequisite`, 5 scenarios); the trail always
  carries all five gates including `NOT_REACHED`, on both a stopping and a
  four-of-five-passed path (`test_gate_trail_is_complete_including_not_reached_gates`); the
  derived-consequence code never displaces a real cause
  (`test_not_reached_gates_are_marked_in_the_checks_array_too`); the record's own trail and the
  envelope's resolved trail are two complete, agreeing views
  (`test_sealed_record_trail_and_envelope_trail_are_both_complete`); the gate vocabulary matches
  the schema enum exactly (`test_every_gate_name_appears_in_the_schema_enum`).
- **All four required non-vacuity demonstrations performed and recorded** (see below), each
  restored by direct re-edit, never a destructive git verb.

## Task Commits

All three tasks were committed together in a single commit, matching plan 04-06's own documented
precedent (the file was authored in one cohesive pass reusing the same unchanged harness across
all three tasks):

1. **Tasks 1–3: ORCH-04, ORCH-05, ORCH-06 test suites** - `41c5a105ac` (test)

**Plan metadata:** committed separately as part of this summary/state update.

## Files Created/Modified

- `tests/test_aa4_run_orchestration.py` - 34 new test functions (50 collected cases with
  parametrization), plus new module-level helpers (`_reason`, `_load_envelope_payload`,
  `_classify`, `_clean_authorization_provider`, `_non_clean_envelope` and its lookup tables,
  `_raising_envelope_provider`, `_invalid_verdict_validator`, clock-failure stub functions) --
  all additive; the 04-06 harness (`_launcher`, `_runtime`, `_evidence`,
  `_committed_authorization`, `_consumed_authorization`, `_seal`, `PINNED_INSTANT`, `PINNED_SHA`,
  `_codes`, `_gate`, `_check`) was reused unchanged, per the plan's `<interfaces>` block.

## Decisions Made

See `key-decisions` in the frontmatter above. In addition:

- No change was made to `src/hayes_verify/aa4_run_orchestration.py`. The plan's `files_modified`
  scoped this plan to the test file only, and every acceptance criterion was met against the
  module exactly as shipped by plan 04-05/04-06 — including the four required non-vacuity
  demonstrations, each of which required a *temporary* source perturbation (reverted immediately,
  confirmed by `git diff --stat` showing no residual change).

## Deviations from Plan

None — plan executed exactly as written. All `must_haves`, task actions, and acceptance criteria
were implemented as specified; the choices documented under `key-decisions` above are exercises of
the discretion the plan explicitly left open (e.g., "Claude's discretion" equivalents for which
concrete fixture backs an abstract requirement like "a genuinely active authorization"), not
departures from the plan's instructions.

## Non-Vacuity Demonstrations (required, observed, and recorded)

**1. ORCH-04 positive control.** Temporarily changed
`AGGREGATE_PRECEDENCE = ("UNRESOLVED", "EXECUTION_BLOCKED", "FAIL", "PASS")` to
`("UNRESOLVED", "EXECUTION_BLOCKED", "FAIL")` (removing `"PASS"`). Ran the whole ORCH-04 group:

```
FAILED tests/test_aa4_run_orchestration.py::test_aggregation_returns_pass_on_an_all_clean_input
FAILED tests/test_aa4_run_orchestration.py::test_pass_aggregate_is_refused_at_sealing_under_its_own_code
2 failed, 9 passed, 39 deselected in 0.69s
```

Exactly the two tests naming `PASS` directly failed; the 9-case suppression matrix
(`test_pass_is_suppressed_when_any_underlying_result_is_not_clean`) stayed green — precisely the
vacuity this positive control exists to detect. Restored by re-editing the tuple literal back to
include `"PASS"`; whole file re-verified green (50 passed).

**2. Tier-completeness proof.** Temporarily removed `"EVIDENCE_ACQUISITION_NOT_ATTEMPTED"` from
`UPSTREAM_TIER_TWO_REASON_CODES`. Ran
`test_upstream_tier_sets_classify_every_code_each_module_declares`:

```
AssertionError: hayes_verify.aa4_real_evidence declares codes not covered by either tier set: ['EVIDENCE_ACQUISITION_NOT_ATTEMPTED']
```

Failed naming the module and the uncovered code, exactly as required. Restored by re-editing;
confirmed green again.

**3. Offset-form hazard guard.** Temporarily replaced the normalized-instant window comparison
in `evaluate_run_authorization` with a raw-string comparison against `metadata["window_end_utc"]`
/ `metadata["window_start_utc"]`. Ran `test_timestamp_offset_form_does_not_change_the_refusal`:

```
AssertionError: assert {'ORCH_AUTHOR...ESULT_FAILED'} == {'ORCH_AUTHOR...ESULT_FAILED'}
Extra items in the right set:
'ORCH_AUTHORIZATION_EXPIRED'
1 failed
```

The `+00:00`-suffixed clock spuriously gained `ORCH_AUTHORIZATION_EXPIRED` relative to the
`Z`-suffixed clock at the identical instant, confirming the hazard is genuinely guarded rather
than incidentally avoided. Restored by re-editing; confirmed green again.

**4. Gate-trail completeness.** Temporarily changed `seal_blocked_run`'s envelope gate-trail
construction to omit the `record_persistence` entry whenever its outcome is `NOT_REACHED`. Ran
`test_gate_trail_is_complete_including_not_reached_gates`:

```
AssertionError: assert 4 == 5
```

Failed on the five-entry assertion exactly as required. Restored by re-editing; confirmed green
again.

All four restorations were confirmed by `git diff --stat -- src/hayes_verify/aa4_run_orchestration.py`
producing no output (no residual change) before the final commit.

## Committed-Authorization Attestation

```
$ ./.venv/Scripts/python.exe -c "import json, pathlib; r = json.loads(pathlib.Path('schemas/aa4_one_run_authorization.json').read_text(encoding='utf-8-sig')); print(r['status'], r['consumed'])"
expired False
```

`git diff --quiet -- schemas/aa4_one_run_authorization.json pyproject.toml src/hayes_verify/contracts.py`
exits 0 — the ledger artifact and the pinned files are unchanged.

## Acceptance-Criteria Command Outputs (verbatim)

```
$ ./.venv/Scripts/python.exe -c "from hayes_verify import aa4_run_orchestration as o; print(o.aggregate_underlying_results(('PASS','PASS','PASS'))); print(o.REQUIRED_UNDERLYING_MODULES)"
PASS
('aa4_github_app_launcher', 'aa4_live_runtime', 'aa4_real_evidence')

$ ...::test_aggregation_returns_pass_on_an_all_clean_input -x -q       -> 1 passed
$ ...::test_pass_is_suppressed_when_any_underlying_result_is_not_clean -x -q -> 9 passed
$ ...::test_pass_aggregate_is_refused_at_sealing_under_its_own_code ...::test_tier_one_maps_to_unresolved_and_tier_two_maps_to_fail ...::test_upstream_tier_sets_classify_every_code_each_module_declares ...::test_required_underlying_result_set_is_frozen_at_three -q -> 4 passed
$ ...::test_expired_committed_authorization_is_refused_by_name -x -q   -> 1 passed
$ ...::test_consumed_authorization_is_refused_distinctly_from_expired -x -q -> 1 passed
$ ...::test_status_and_window_are_evaluated_independently ...::test_timestamp_offset_form_does_not_change_the_refusal ...::test_broken_clock_never_reports_an_authorization_pass -q -> 8 passed
$ ...::test_gate_trail_names_the_gate_and_the_unmet_prerequisite -x -q -> 5 passed
$ ...::test_gate_trail_is_complete_including_not_reached_gates -x -q   -> 1 passed
$ ./.venv/Scripts/python.exe -c "import json, pathlib; from hayes_verify import aa4_run_orchestration as o; s = json.loads(...); print(list(o.GATE_NAMES) == s['$defs']['gate_trail_entry']['properties']['gate']['enum'])"
True
```

`./.venv/Scripts/python.exe -m ruff check tests/test_aa4_run_orchestration.py` exits 0.
`git status --porcelain evidence/` prints nothing.
`./.venv/Scripts/python.exe -m pytest -q` reports `532 passed` (0 failed, 0 errors).
`./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py -q` reports `50 passed`.

## Phase-Boundary Attestation

- AA4 executions: `0` (unchanged).
- `AA4-BLUTO-ONE-RUN-002`: `expired`, `consumed: False` (unchanged — attested above, byte-diff
  clean).
- No live run, live evidence acquisition, result persistence, GitHub App use, workflow dispatch,
  push, merge, or binding activation was performed. Every write this plan's tests perform lands
  under pytest's own `tmp_path` fixture; `git status --porcelain evidence/` is empty.

## Known Stubs

None. Nothing in this plan's changes flows to UI rendering or leaves a placeholder; it is a test
file only.

## Threat Flags

None. This plan introduces no new network endpoints, auth paths, file-access patterns, or schema
changes at a trust boundary — it appends tests exercising surface plan 04-05 already built, and
its own STRIDE register (T-4-48 through T-4-58, plus T-1-27/T-1-28/T-1-11/T-1-25/T-1-09/T-4-SC) is
fully addressed by the tests and commands enumerated above.

## Issues Encountered

- The record-persistence gate-trail scenario in `test_gate_trail_names_the_gate_and_the_unmet_prerequisite`
  initially constructed `sink.RunRecordSink(blocked_root)` through an intermediate variable,
  which does not satisfy `tests/test_aa4_run_record_sink.py::test_full_suite_never_writes_the_real_evidence_root`'s
  D4-16 grep gate (it requires the literal `RunRecordSink(...)` call's own source text to contain
  the substring `tmp_path`). Fixed by constructing the sink directly from
  `sink.RunRecordSink(tmp_path / "blocked")` inline (Rule 3 — blocking issue, fixed inline, full
  suite re-verified green at 532 passed).

## Next Phase Readiness

- Phase 4's ORCH-01 through ORCH-06 requirements are now all behaviourally proved by
  `tests/test_aa4_run_orchestration.py` (50 collected test cases: 16 from plan 04-06 plus 34 new
  functions from this plan, several parametrized). Plans 04-08 and 04-09 (implementation review,
  import-purity gates, D8 readiness) can proceed against this file as the behavioural baseline.
- No blockers. No deferred items introduced by this plan.

---
*Phase: 04-run-orchestration*
*Completed: 2026-08-29*

## Self-Check: PASSED

- FOUND: `tests/test_aa4_run_orchestration.py`
- FOUND: `.planning/phases/04-run-orchestration/04-07-SUMMARY.md`
- FOUND: commit `41c5a105ac` in `git log --oneline --all`
