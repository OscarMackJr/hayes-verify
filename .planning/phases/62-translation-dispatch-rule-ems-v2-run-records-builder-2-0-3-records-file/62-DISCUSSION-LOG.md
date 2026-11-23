# Phase 62: Translation - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in `62-CONTEXT.md`; this log preserves the questions and options.

**Date:** 2026-11-22
**Phase:** 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
**Relay path:** every question was asked through the orchestrator's own `AskUserQuestion` in the main session; no
subagent sat between any question and its answer. "(Recommended)" marks the orchestrator's recommendation.

**Facts measured by the orchestrator before asking** (HEAD dcf21385f0, `.venv` interpreter): the reader returns all
21 approved controls APPLICABLE (18 `NO_RULE_WILL_BE_PUBLISHED`/`ALWAYS`, 3 `RULE_PUBLISHED`/
`ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET`); `demo3_control_evaluators.py:64-66` accepts only
`EMS_AUTHORITY`/`TEST_ONLY_SEAM`; the 2.0.3 copy carries `unresolved_reason` and `required_non_repository_authority`
for 80/80 controls and no `rule_kind`/`authority_kind`.

---

## Area selection

**Question as asked:** Phase 62 (Translation): which of these areas do you want to discuss before planning? Context: the 21 approved controls all resolve APPLICABLE under 2.0.3 (18 NO_RULE_WILL_BE_PUBLISHED, 3 RULE_PUBLISHED/not-all-conditions-met). The byte-pinned demo3 evaluators accept only applicability_source EMS_AUTHORITY or TEST_ONLY_SEAM.

**Options (multiSelect):**
- `Stamp vs evaluator gate` -- "WBLD-01 says 'a new applicability_source stamp', but demo3_control_evaluators.py:64-66 (byte-pinned, can't be edited) rejects any stamp other than EMS_AUTHORITY or TEST_ONLY_SEAM. A new stamp means all 21 records stop at APPLICABILITY_SOURCE_UNSTAMPED. Do we keep EMS_AUTHORITY (and amend WBLD-01), or something else?"
- `62/63 pin sequencing` -- "Replacing PINNED_APPLICABILITY_RECORDS.json in 62 breaks the sha pin (run_service_entry.py:221 and test_run_service_applicability_pin.py). The v1 citation check stays in place until 63. Does 62 also move the sha pin, or does it leave the pin red until 63 and name the break?"
- `Non-citation record fields` -- "The values for ems_unresolved_reason, ems_required_non_repository_authority and resolution_basis on a 2.0.3 APPLICABLE record. In v1 a RESOLVED_APPLICABLE record carries a resolution_basis mapping. What does it carry now: null, or the decision_state/condition from the reader?"
- `Mapping & checkpoint timing` -- "The decision_state→code mapping, which covers the non-APPLICABLE states even though none of the 21 hit them today. Do you rule it here, now, or at the blocking checkpoint inside the plan (SC2)? And does the builder refuse a non-APPLICABLE decision, or emit a non-resolved code for it?"

**Selected (verbatim):** "Stamp vs evaluator gate, 62/63 pin sequencing, Non-citation record fields, Mapping & checkpoint timing"

---

## Stamp (D62-01)

**Question as asked:** Stamp: which applicability_source should the 21 records carry? Context: demo3_control_evaluators.py:64-66 (byte-pinned, can't be edited) accepts only EMS_AUTHORITY or TEST_ONLY_SEAM. Any other value stops at APPLICABILITY_SOURCE_UNSTAMPED, so no evaluator runs. The 2.0.3 provenance is carried by the citation (1544dc1 / v2 path / e8637ed0aa) either way. Choosing EMS_AUTHORITY amends WBLD-01's 'a new stamp' wording; the amendment is recorded with this answer.

| Option | Description |
|---|---|
| EMS_AUTHORITY (Recommended) | The existing stamp. Evaluators run, and the milestone goal is met. WBLD-01's 'new stamp' wording is amended by this ruling, and the citation is what distinguishes 2.0.3 records from v1 ones. |
| New stamp, accept no evaluators | Keep WBLD-01 as written. All 21 records stop at APPLICABILITY_SOURCE_UNSTAMPED, and the run service never reaches an evaluator. That defeats v6.5's goal. |
| Rule at the plan checkpoint | Don't rule now. Phase 62's plan carries a blocking human-verify checkpoint where you give the stamp, and this conflict is put to you there. |

**Selected (verbatim):** "EMS_AUTHORITY (Recommended)"

## Sequencing (D62-03)

**Question as asked:** 62/63 sequencing: once PINNED_APPLICABILITY_RECORDS.json is replaced, the run service refuses every run until Phase 63 switches the binding. With the sha pin unmoved the stop is SVC_APPLICABILITY_FILE_DIGEST_MISMATCH; with it moved, the v1 citation check gives SVC_APPLICABILITY_FILE_NOT_BOUND. Either way, test_run_service_entry/command outcomes change in 62, and WREG-01 doesn't allow that for a Phase 62 plan. How should 62 hand off to 63?

| Option | Description |
|---|---|
| Stage in 62, swap in 63 (Recommended) | 62 commits the builder plus its output as a new ems_v2_-prefixed file, re-derived byte-for-byte. 63 copies it over PINNED_APPLICABILITY_RECORDS.json together with the sha pin and binding switch, in one atomic change. Every phase end stays green. The ROADMAP 62 goal/SC3 and WREC-01 are amended to say 'staged in 62, installed in 63'. |
| Replace in 62, rule the breaks | 62 replaces the file as the roadmap says and moves the sha pin. Each run-service test that changes outcome between 62 and 63 is put to you per test under WREG-01. |
| Pull the binding switch into 62 | 62 also moves the citation identity, which means WBIND-01 work shifts into 62. That re-splits the phases ruled at Q8. |

**Selected (verbatim):** "Stage in 62, swap in 63 (Recommended)"

## Fields (D62-04)

**Question as asked:** Non-citation fields: what should the three other record fields carry? In v1, every record copies ems_unresolved_reason and ems_required_non_repository_authority from its authority entry, and a RESOLVED_APPLICABLE record's resolution_basis is a {rule_kind, authority_kind, authority_ref} mapping. The 2.0.3 copy has unresolved_reason and required_non_repository_authority for all 80 controls, but no rule_kind/authority_kind.

| Option | Description |
|---|---|
| Copy 2.0.3 fields; basis names decision (Recommended) | The two ems_* fields are copied verbatim from the 2.0.3 control entry, which the builder parses itself; the reader is outside the seam. resolution_basis is a small mapping naming the reader's decision_state and resolution_condition. Nothing is invented. |
| Copy fields; basis null | The two ems_* fields are copied from 2.0.3, and resolution_basis is null. That's simpler, but the record no longer says why it resolved. |
| Researcher proposes, I rule | The phase researcher checks what each downstream reader of these fields tolerates and proposes values. You rule at the plan checkpoint. |

**Selected (verbatim):** "Copy 2.0.3 fields; basis names decision (Recommended)"

## Mapping (D62-02, the SC2 ruling)

**Question as asked:** Mapping and checkpoint: all 21 approved controls are APPLICABLE today, so 'APPLICABLE → applicability APPLICABLE, code RESOLVED_APPLICABLE' covers every record. What happens with a decision that is not APPLICABLE (NOT_APPLICABLE or APPLICABILITY_UNRESOLVED), and when is the mapping ruled (SC2)?

| Option | Description |
|---|---|
| Rule now; non-APPLICABLE refuses (Recommended) | This answer is the SC2 ruling, recorded verbatim. APPLICABLE → RESOLVED_APPLICABLE, and the builder refuses to build (writes nothing) if any of the 21 is not APPLICABLE. That way no code is invented for states that don't occur. A test proves only APPLICABLE yields RESOLVED_APPLICABLE. |
| Rule now; map all three states | APPLICABLE → RESOLVED_APPLICABLE, NOT_APPLICABLE → RESOLVED_NOT_APPLICABLE, APPLICABILITY_UNRESOLVED → TARGET_CLASSIFICATION_UNKNOWN (existing v1 codes). Every state has a record. |
| Rule at the plan checkpoint | The plan carries a blocking human-verify checkpoint with the mapping table prepared, and you rule there. |

**Selected (verbatim):** "Rule now; non-APPLICABLE refuses (Recommended)"

**Free-text notes for the four questions (verbatim):** none

---

## Close (D62-05)

**Question as asked:** Phase 62: I've captured four rulings. The stamp is EMS_AUTHORITY, which amends WBLD-01. The output is staged in 62 as a new ems_v2_ file and installed in 63, which amends ROADMAP 62 goal/SC3 and WREC-01. The two ems_* fields are copied from 2.0.3, and resolution_basis names the decision. APPLICABLE maps to RESOLVED_APPLICABLE, and the builder refuses otherwise; that is the SC2 ruling. One area is still open: what the WREG-01 baseline 'test set' is, i.e. which tests are measured before the first edit. Explore it, or write the context?

| Option | Description |
|---|---|
| Write context; planner defines set (Recommended) | The planner/researcher proposes the WREG-01 test set (the run_service_*, demo3 evaluator, ems_v2_* and pin tests) and records it with the baseline. Any outcome change is still ruled per test by you. |
| Discuss the test set now | Settle which tests make up the baseline before planning. |

**Selected (verbatim):** "Write context; planner defines set (Recommended)"

---

## Claude's Discretion

- The staged file's name and directory (`ems_v2_` prefix), its byte serialisation, the `resolution_basis` key names,
  and the thin writer. See `62-CONTEXT.md`.

## Found after the questions, not asked

- `tests/suite_shards.json` enumerates test files (`:110-116`) and is not in the v6.5 seam. It is recorded in
  `62-CONTEXT.md` as an open item that the planner must put to the developer.

## Deferred Ideas

- The install, sha pin and binding switch: Phase 63.
- The ROADMAP/REQUIREMENTS text edits that carry the D62-01/D62-03 amendments: via the dispatch-rule plan.
