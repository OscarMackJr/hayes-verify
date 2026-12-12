# Phase 84: Records, Recurrence Check & Disposition Sitting - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-12-12
**Phase:** 84-records-recurrence-check-disposition-sitting
**Areas discussed:** Recurrence rule details, Sitting shape for the 15, Records and checks layout, Plan order

Every question was asked through the orchestrator's own `AskUserQuestion` in the main session. Every selection was
the Recommended option.

---

## Recurrence rule details

| Question | Options | Selected |
|---|---|---|
| R-SUM: how to record a partial contribution | Separate key (Recommended) / Completed list only | Separate key (Recommended) |
| R-VAL: cover record-only phases like 84 | Every passed phase (Recommended) / Exempt by a declared marker | Every passed phase (Recommended) |
| R-INST (c): which cited shas | Every resolving sha (Recommended) / Newest cited sha only | Every resolving sha (Recommended) |
| Read source | HEAD blobs (Recommended) / Working tree | HEAD blobs (Recommended) |
| R-INST (b): upper bound on re-verification | Commit that last set it (Recommended) / Add commit only | Commit that last set it (Recommended) |

**Notes:** the re-verification question was added after the first four, because phases 67, 71 and 76 rewrote their
VERIFICATION.md in a later commit.

---

## Sitting shape for the 15

| Question | Options | Selected |
|---|---|---|
| Carry D80-01..03 | Carry all three (Recommended) / Carry, but unmarked | Carry all three (Recommended) |
| CHECK83 REQUIREMENTS.md pin | Own question (Recommended) / Named inside V79-W1 | Own question (Recommended) |
| AUD71-7 sub-items | One question each (Recommended) / Group same-cause pairs | One question each (Recommended) |
| Declined AUD71-7b..e fix location | Phase 86 successor (Recommended) / You decide per item | Phase 86 successor (Recommended) |

**Notes:** the orchestrator recorded CHECK83-PIN as an extra ask (16th question), so the 15-item count and Phase 86's
`ROWS 32` are unchanged. Under the selected option, 7b/7c go to Phase 85 (commit the script as `.py.txt` with
disclosure), and 7d/7e go to the Phase 86 successor.

---

## Records and checks layout

| Question | Options | Selected |
|---|---|---|
| How many records and checks | Two records, two checks (Recommended) / One record, one check | Two records, two checks (Recommended) |
| Location | Records at root, sitting in phase dir (Recommended) / All in the phase directory | Records at root, sitting in phase dir (Recommended) |
| AUD71-1 count | State 6 and 8 by rule (Recommended) / One canonical figure | State 6 and 8 by rule (Recommended) |

---

## Plan order

| Question | Options | Selected |
|---|---|---|
| Plan shape | Four plans (Recommended) / Three plans, Phase 80 shape | Four plans (Recommended) |
| Recurrence test in verify sets | Yes, every such plan (Recommended) / Only at phase verification | Yes, every such plan (Recommended) |
| Packet review before the sitting | Straight to the sitting (Recommended) / Packet review first | Straight to the sitting (Recommended) |

---

## Claude's Discretion

- The test-function names (renames are recorded), the order of the sitting, the one-line "(Recommended)" reasons, and
  how clause (b) finds the commit that last set the line.

## Deferred Ideas

None.
