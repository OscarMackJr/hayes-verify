# Phase 75: Disclosure & Semantics Gate - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-12-06
**Phase:** 75-disclosure-semantics-gate
**Areas discussed:** Disclosure test inputs, Draft table form, Drafting stance, Checkpoint shape (plus follow-ups:
Partial ruling, Placement)

**Relay path.** Every question was asked by the orchestrator's own `AskUserQuestion` in the main session, with no
subagent in between, in three calls:
1. area selection (multiSelect, all four areas selected);
2. four questions;
3. two questions.

"(Recommended)" marks the orchestrator's recommendation. No free-text notes were given. These are discuss-phase
implementation choices. They are not the D5SEM-02 ruling.

---

## Disclosure test inputs

**Question:** Disclosure test inputs: the D5DIS-01 test has to re-derive the 13 synthetic-only controls. The committed
fixture manifest lists 20 slot-keyed synthetic records plus 4 supplied records. Which slots the v6.7 fetch replaced
with RiskMVP responses (033, 039 workflow, 042) is known from the fetch/retained code's slot constants, or from the
real retained set outside the repo. What should the test read?

| Option | Description | Selected |
|--------|-------------|----------|
| Fixture + code constants (Recommended) | Fixture manifest plus the retained-slot constants imported from the fetch/retained modules, with no file outside the repo. Every machine reproduces it. The real-set cross-check is left to Phase 78's render, which Q10 covers. | ✓ |
| Also a skip-when-absent real leg | As above, plus a leg that reads C:/temp/v67-run/retained-parent read-only when present, following the test_v67_outcome_record precedent. This widens Q10, which granted that read to the render only, so I'd record it as your ruling. | |
| Fixture manifest only | Pin the three retained slots as literals in the test, with no import from the fetch code. Simpler, but the pin can drift from the code silently. | |

**User's choice:** Fixture + code constants (Recommended)

---

## Draft table form

**Question:** Draft table form (D5SEM-01): what unit does the draft map, and in what form is it committed in Phase
75? This is before any ruling, and no renderer code is involved.

| Option | Description | Selected |
|--------|-------------|----------|
| JSON pairs + completeness test (Recommended) | Rows keyed by field plus value, with outcome × condition_code pairs where the code decides the category (UNSUPPORTED with Gate-1 vs Gate-3). Drafted as JSON in the phase dir with a Markdown rendering for you to read. A named test enumerates the vocabulary from the code constants and asserts every value has exactly one row. | ✓ |
| Per-field values, Markdown | One row per value per field, in a Markdown table only. Completeness is checked by the plan-checker and by you at the gate. No test until Phase 76 makes it data. | |
| JSON per-field, no pairs | Machine-checkable, but UNSUPPORTED maps to one category whatever its condition code. That forecloses the unsupported-vs-unassessed split in research §1.3. | |

**User's choice:** JSON pairs + completeness test (Recommended)

---

## Drafting stance

**Question:** Drafting stance: how far may the agent's draft go beyond the six roadmap words (unassessed,
unsupported, unresolved, blocked, failed, criterion matched) plus 'no category'?

| Option | Description | Selected |
|--------|-------------|----------|
| Separate axes, flagged (Recommended) | Control outcome categories use the six words. Run-level state (SEALED/BLOCKED/FAILED) and evidence origin are drafted as separate axes, so a failed run is never mixed up with a FAIL control. Each departure from the six-word frame is marked PROPOSAL for you to accept or reject. | ✓ |
| Six words + no category only | Everything, including run-level states and NOT_APPLICABLE, goes into the six words or 'no category'. No new axis is proposed. | |
| Mirror research §1.3 | Transcribe the research mapping as-is and add the unmapped items as 'no category' with reasons. You do all the re-shaping at the gate. | |

**User's choice:** Separate axes, flagged (Recommended)

---

## Checkpoint shape

**Question:** Checkpoint shape (D5SEM-02): how should the blocking ruling be asked? You will see the full drafted
table first in every case.

| Option | Description | Selected |
|--------|-------------|----------|
| Per contested cluster (Recommended) | One question per contested cluster: HRR vs D21-04 'unresolved'; Gate-2 evidence stops; AUTHORITY_GAP/NOT_APPLICABLE; COMPARISON_NOT_COMPARABLE/EVALUATOR_BINDING_ABSENT; run FAILED/BLOCKED naming. Then a final 'adopt the uncontested rows as drafted'. A partial ruling closes only the clusters answered. | ✓ |
| One whole-table question | Adopt as drafted / Amend (free text) / Reject. Faster, but an Amend has to be turned into rows, and the free text needs your confirmation before it counts. | |
| Row by row | Every row is asked. Most granular, but it means about 60+ questions across many calls. | |

**User's choice:** Per contested cluster (Recommended)

---

## Partial ruling (follow-up)

**Question:** If your ruling at the semantics checkpoint is partial (some clusters answered, others amended or left
open), what happens to Phase 75?

| Option | Description | Selected |
|--------|-------------|----------|
| Phase stays open (Recommended) | Answered clusters are recorded and closed. The agent redrafts only the open ones and asks again at a second sitting. Phase 75 closes only when every row is ruled, so Phase 76 never starts on an unruled row. | ✓ |
| Close, carry the open rows | Phase 75 closes with the open rows recorded as unruled. Phase 76 must refuse to put them in the data file and must re-ask them at its own checkpoint. | |

**User's choice:** Phase stays open (Recommended)

---

## Placement (follow-up)

**Question:** The D5SEM-01 completeness test and the D5DIS-01 disclosure test are new test files, and shard 6 has
about 250 s of headroom. Where should Phase 75's draft table and its tests live?

| Option | Description | Selected |
|--------|-------------|----------|
| Phase dir + fast tests (Recommended) | The draft JSON and the Markdown live in .planning/phases/75-*/ (Phase 76 moves the ruled table to a data file). Both tests are pure-read, well under a second, and assigned to a shard in suite_shards.json by the plan that creates them, by measured duration (pick P4). | ✓ |
| docs/demo5/ from the start | The draft is written straight to its eventual data location under docs/demo5/ and marked DRAFT until ruled. Phase 76 edits it in place. | |

**User's choice:** Phase dir + fast tests (Recommended)

---

## Claude's Discretion

- File names of the disclosure record, the draft and the checkpoint record.
- Disclosure wording, within D5DIS-01.
- JSON row shape, within the fields listed in CONTEXT.md.
- Test names.
- Plan split.

## Deferred Ideas

- D5SEM-03 data file, unknown-token refusal and the "compliant" sweep: Phase 76.
- Real-retained-set cross-check of the disclosure list: Phase 78 (Q10).
- Why the run service bound synthetic records: DEMO-8 readiness (Q7).
