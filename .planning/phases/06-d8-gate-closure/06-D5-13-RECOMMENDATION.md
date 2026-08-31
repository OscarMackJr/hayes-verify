---
phase: 06-d8-gate-closure
document: inspection recommendation
status: RECOMMENDATION ONLY — NOT A RULING
prepared: 2026-08-31
prepared_by: Claude (/gsd:execute-phase 06)
gate: 06-07-PLAN.md Task naming D5-13's checkpoint:human-verify (blocking, non-auto-approvable)
---

# D5-13 — Reason-Vocabulary Completeness: Recommendation

## What this document is, and what it is not

This is **preparation for** the blocking human gate in `06-07-PLAN.md`. It is not the gate, and it
does not close it. It must not be cited as the human half of ROADMAP Phase 6 success criterion 2,
and it must not be quoted as an approval. Where this document says "recommend", that is a reading
of the evidence offered to be checked and overridden — not a verdict. The gate stays open until a
developer reads the material below and responds.

This document re-presents the same judgement `05-06-SUMMARY.md` § Checkpoint already asked. On
2026-08-30 the developer was presented with that prepared recommendation and **explicitly chose to
leave the checkpoint unperformed** rather than rule on the substance. Per `.planning/STATE.md`, that
choice is an acceptance of the recorded absence, **not** an approval of the recommendation's
substance, and nothing in this document treats that prior decline as either an approval or a refusal
of the underlying question. Re-presenting it here is correct because GATE-02 is formally where this
judgement comes due, not because the prior decline settled anything.

**D4-15 is a separate judgement, prepared in a separate document
(`06-D4-15-RECOMMENDATION.md`).** A response on this document settles nothing about D4-15, and
nothing here should be read as touching it.

## How I checked

I read `05-06-SUMMARY.md` § Checkpoint in full, `docs/aa4-d8-implementation-review.md` § "The
Eight-Conditions Determination (D6-07)" (produced earlier in this same phase), and
`tests/fixtures/aa4_suite/aa4_suite_governance_map.json`. Everything cited below by
`tests/<file>.py::<test_name>` was independently confirmed present in the live tree, read-only,
under `./.venv/Scripts/python.exe -m pytest --collect-only`; nothing ran against a live installation,
no secure-edit helper was invoked, and no network request was issued.

## The residual this judgement concerns

The coverage gate
(`tests/test_aa4_suite_coverage.py::test_all_reason_codes_are_behaviour_coupled_covered`) proves
every code the four modules **named** is behaviour-coupled-asserted — 75/75, 0 uncovered, per the
committed structural map. It structurally cannot see a governed-stop condition that no module ever
gave a code to. The question below is on exactly that residual: **does the union of the four
modules' reason vocabularies cover every governed-stop condition Phases 1-4's success criteria
name?**

## The eight-condition coverage table

`.planning/ROADMAP.md`'s own Phase 5 criterion 2 (line 175) names eight specific conditions. For
each, the code(s) and covering test are taken directly from the committed governance map, reproduced
from `05-06-SUMMARY.md`'s own table:

| # | Condition (ROADMAP's own wording) | Code(s) | Covering test | Code exists? |
|---|---|---|---|---|
| 1 | Launcher permission refusal: shortfall, over-grant, level escalation, unrecognized level; installation-scope refusal | `LAUNCH_PERMISSION_SHORTFALL`, `LAUNCH_PERMISSION_OVER_GRANT`, `LAUNCH_PERMISSION_LEVEL_ESCALATED`, `LAUNCH_PERMISSION_UNRECOGNIZED`, `LAUNCH_SCOPE_UNBOUNDED`, `LAUNCH_SCOPE_NOT_TARGET_LIMITED` | `tests/test_aa4_github_app_launcher.py::test_permission_compound_deviation_reports_all_classes`, `::test_permission_deviation_classes`, `::test_primary_reason_precedence_is_frozen` | YES, all six |
| 2 | Launcher credential-provisioning failure, including DPAPI `0x8009000B` (LAUNCH-06) | `LAUNCH_CREDENTIAL_PROVISIONING_FAILED` | `tests/test_aa4_github_app_launcher.py::test_dpapi_failure_blocks` | YES |
| 3 | Runtime target-revision mismatch | `RUNTIME_TARGET_REVISION_MISMATCH` | `tests/test_aa4_live_runtime.py::test_record_never_discloses_frozen_values_the_caller_did_not_supply` | YES |
| 4 | Runtime non-GET evidence-request refusal | `RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED` | `tests/test_aa4_live_runtime.py::test_non_get_request_rejected` | YES |
| 5 | Runtime operator/reviewer identity collision | `RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION` | `tests/test_aa4_live_runtime.py::test_operator_reviewer_collision_blocks` | YES |
| 6 | Evidence authorization absent, and evidence authorization expired | `EVIDENCE_AUTHORIZATION_ABSENT`, `EVIDENCE_AUTHORIZATION_EXPIRED` | `tests/test_aa4_real_evidence.py::test_absent_authorization_is_a_tier_one_governed_stop`, `::test_acquisition_not_attempted_never_outranks_its_cause` | YES, both |
| 7 | Orchestration refusal to reuse an expired authorization, with expiry named | `ORCH_AUTHORIZATION_EXPIRED`; also `ORCH_AUTHORIZATION_ALREADY_CONSUMED` for the distinct reuse case | `tests/test_aa4_run_orchestration.py::test_expired_committed_authorization_is_refused_by_name`, `::test_consumed_authorization_is_refused_distinctly_from_expired` | YES, both |
| 8 | Orchestration's always-complete gate-stop trail naming the gate and the unmet prerequisite | `ORCH_GATE_NOT_REACHED` | `tests/test_aa4_run_orchestration.py::test_not_reached_gates_are_marked_in_the_checks_array_too` | YES |

**All eight of ROADMAP's own explicitly-named conditions have at least one code and one dedicated,
entry-point-driving test.** No condition in this closed list was found lacking a code.

## The observation offered for the ruling, not resolved by it

Phase 4's own ROADMAP success criterion 4 ("orchestration never emits an aggregate PASS when any
required underlying result is `UNRESOLVED` or `EXECUTION_BLOCKED`") is a genuine governed-stop
family — `ORCH_UNDERLYING_RESULT_UNRESOLVED`, `ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED`,
`ORCH_UNDERLYING_RESULT_FAILED`, and `ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING` — that is **not** one
of the eight conditions Phase 5's own ROADMAP text (line 175) enumerates verbatim, even though all
four codes exist and are covered (per the committed map,
`tests/test_aa4_suite_governed_stops.py::test_underlying_result_execution_blocked_and_sink_unavailable_are_governed_stops`
and `::test_underlying_result_failed_is_a_governed_stop`).

`docs/aa4-d8-implementation-review.md` § "The Eight-Conditions Determination (D6-07)" separately
answers a related but distinct question — whether ROADMAP line 175's eight-condition list was meant
as the complete enumeration or an illustrative subset — and determines it is **illustrative**. **That
determination is not a ruling on D5-13 and does not substitute for one.** It answers "was the
eight-condition list meant to be exhaustive"; D5-13 asks "does the union of the four modules' reason
vocabularies cover every governed-stop condition Phases 1-4's criteria *intend*, including ones
expressed only in prose that maps to no single code at all." The two are different questions and
neither settles the other.

## What could not be determined by this agent, stated plainly

Whether a governed-stop condition exists that Phases 1-4's success criteria *intend* but express only
in prose that maps to no single code at all — the true D5-01 residual — is a judgement call this
agent is not positioned to make. Every condition this agent could identify by reading the four
modules' ROADMAP-cited language maps to an existing, covered code. Whether that reading is
exhaustive is exactly what the human ruling is for.

## The 2026-08-30 decline, restated

On 2026-08-30 the developer was presented with this recommendation (as it stood in
`05-06-SUMMARY.md`) and explicitly chose to leave the checkpoint unperformed. Per
`.planning/STATE.md` § Blockers/Concerns, this is an acceptance of the recorded absence, not an
approval of the substance. Re-presenting the recommendation here, unchanged in substance, is correct
because GATE-02 is formally where D5-13 comes due — it is not a resubmission implying the prior
decline was procedural rather than substantive, and nothing here treats the prior decline as either
an approval or a refusal of the underlying question.

## What I recommend you do

1. **Read the coverage table yourself**, and `tests/fixtures/aa4_suite/aa4_suite_governance_map.json`
   if you want the underlying structural map rather than this document's reproduction of it.
2. **Rule on whether the eight named conditions are covered** — my recommendation is yes, all eight
   have at least one code and one dedicated test.
3. **Rule on the broader question** — whether the four modules' reason vocabularies cover every
   governed-stop condition Phases 1-4's criteria *intend*, not only the eight ROADMAP names verbatim.
   This is the part no test can settle.
4. Have the ruling recorded verbatim in `06-07-SUMMARY.md`, under the D5-13 ruling heading, per that
   plan's own acceptance criteria.

Until that ruling is recorded, this judgement stays open,
`docs/aa4-d8-implementation-review.md` § Outstanding Human Rulings continues to report its currently
recorded state as unperformed, and that is the correct and expected state — not a defect in this
phase's own completion.

**D5-13 and D4-15 are separate judgements.** A response recorded here settles nothing about D4-15,
prepared separately in `06-D4-15-RECOMMENDATION.md`.
