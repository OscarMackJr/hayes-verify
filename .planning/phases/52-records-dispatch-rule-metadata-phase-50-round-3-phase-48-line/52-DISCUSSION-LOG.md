# Phase 52: Records -- Dispatch Rule, Metadata, Phase 50 Round 3 & Phase 48 Line - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-11-17
**Phase:** 52-records-dispatch-rule-metadata-phase-50-round-3-phase-48-line
**Relay path:** three questions asked through the orchestrator's own `AskUserQuestion` in the main
session, in one call, `multiSelect` false; no subagent sat between any question and its answer. Under
start ruling Q8 ("Item forks now, sub-forks later (Recommended)") only sub-forks were asked. An option
marked "(Recommended)" was the orchestrator's recommendation.

---

## D52-01 -- Which file (KMETA-01)

**Question as asked:** KMETA-01 sub-fork (Q15): which SUMMARY gets each of the 27 missing v6.1 ids in its `requirements-completed`? Precedent: v6.0's back-fill (D47-05, HGOV-03) put each id into the one SUMMARY that its REQUIREMENTS.md traceability row and its phase VERIFICATION name as completing it (usually the phase's last plan), insert-only. Checked: the v6.1 packet quotes 50-14/15/16-SUMMARY.md by start/end marker, so a frontmatter insert leaves those quotes valid.

| Option | Description | Selected |
|--------|-------------|----------|
| The earning SUMMARY (Recommended) | As D47-05: one SUMMARY per id, the one its traceability row and phase VERIFICATION name as completing it; insert-only, by hand; a scratch check proves all 31 v6.1 ids covered. | ✓ |
| Every SUMMARY naming it | Each id goes into every SUMMARY whose plan's `requirements:` lists it (more lines, more files). | |

**Option selected (verbatim):** "The earning SUMMARY (Recommended)"

## D52-02 -- Key form (KMETA-01)

**Question as asked:** KMETA-01 sub-fork (Q15): HGOV-01..03 sit in Phase 47 SUMMARYs under the non-standard key `requirements:` (47-01: [HGOV-01, HGOV-02]; 47-02: [HGOV-03]). How should those two files carry the standard key?

| Option | Description | Selected |
|--------|-------------|----------|
| Add beside (Recommended) | Insert `requirements-completed: [...]` next to the existing `requirements:` line; nothing removed (insert-only, as D47-05). | ✓ |
| Replace the key | Rename `requirements:` to `requirements-completed:` in place (line-neutral, but edits an existing line). | |

**Option selected (verbatim):** "Add beside (Recommended)"

## D52-03 -- If round 3 finds something (KWR-05)

**Question as asked:** KWR-05 sub-fork (Q13): the round-3 re-verification of Phase 50 (new file, round-2 file unedited) may find something new, e.g. in 418bf1eaee, which landed after round 2. What happens if it does?

| Option | Description | Selected |
|--------|-------------|----------|
| Record, carry to gate (Recommended) | Any finding is recorded in the round-3 file and carried to the Phase 55 gate as an item; Phase 52 changes no code (it is records-only). | ✓ |
| Stop for a ruling | Any finding stops Phase 52 and is put to you before the phase closes (you may then route a fix into Phase 53). | |

**Option selected (verbatim):** "Record, carry to gate (Recommended)"

**Free-text notes (all three):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-17; not relayed through any subagent.

## Claude's Discretion

- Round-3 file name and verifier prompt; KREC-01 record location; KMETA check script form; plan count and
  executor choice.

## Deferred Ideas

None.
