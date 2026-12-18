# Phase 91: Human Journey Checkpoint & End Suite - Discussion Log

> **Audit trail only.** Do not use this as input to planning, research or execution agents.
> The decisions are captured in CONTEXT.md. This log keeps the alternatives that were considered.

**Date:** 2026-12-18
**Phase:** 91-human-journey-checkpoint-end-suite
**Areas discussed:** Journey packet & launch, Checkpoint shape, Carried Info items, Order & suite gating
(the developer selected all four)

---

## Journey packet & launch

| Question | Options | Selected |
|---|---|---|
| Workspace location | Fresh dir outside repo (Recommended) / Session scratchpad / You decide | Fresh dir outside repo |
| Script detail | Numbered steps + expected (Recommended) / Screen checklist only / Both | Numbered steps + expected |
| Refusal cases | Yes, a short set (Recommended) / Happy path only / Optional appendix | Yes, a short set |
| Browser | Your usual one, recorded (Recommended) / Two browsers / You decide | Your usual one, recorded |
| Rehearsal | Yes, socketless rehearsal (Recommended) / No, packet text only | Yes, socketless rehearsal |
| Stop | Ctrl+C in your terminal (Recommended) / Detached launch wrapper | Ctrl+C in your terminal |
| Launch (follow-up) | Your own terminal window (Recommended) / Detached via `!` | Your own terminal window |

**Notes:** The launch question was a follow-up. A foreground console under `!` would be killed by the session
timeout (Phase 74 finding), so the agent asked where "Ctrl+C" was meant to apply.

---

## Checkpoint shape

| Question | Options | Selected |
|---|---|---|
| Granularity | Three questions (Recommended) / One per screen + a11y + usability / One overall ruling | Three questions |
| Options per question | Pass / Fail-fix / Accept-with-note (Recommended) / Pass / Fail only | Pass / Fail-fix / Accept-with-note |
| Re-walk scope | Only the failed part (Recommended) / The whole journey | Only the failed part |
| Record | Verbatim + your notes (Recommended) / Selection only | Verbatim + your notes |

---

## Carried Info items

| Question | Options | Selected |
|---|---|---|
| The 14 carried items | Fix walk-visible + behaviour first (Recommended) / Fix all 14 before packet / Disposition sitting (D86-01 pattern) / Carry all to v8.0 close | Fix walk-visible + behaviour first |
| Shard-6 re-measure | The end suite is the measure (Recommended) / Measure before the freeze | The end suite is the measure |
| CR89-IN-05/06/11, CR89G-IN-04 | Leave for the milestone close (Recommended) / Fold into the fix plan | Leave for the milestone close |
| Fix-plan review | Yes, one review round (Recommended) / No separate review | Yes, one review round |

---

## Order & suite gating

| Question | Options | Selected |
|---|---|---|
| Order | Walk first, then freeze + suite (Recommended) / Suite first, then walk / In parallel | Walk first, then freeze + suite |
| Late fix after freeze | D86-06 touched-shard re-run (Recommended) / Full suite re-run | D86-06 touched-shard re-run |
| Same-code test | src diff empty (Recommended; `demo6_console*.py` glob) / Identical sha | src diff empty |
| Close | Verify, then stop at the v8.0 close (Recommended) / Run through the milestone audit | Verify, then stop at the v8.0 close |

---

## Claude's Discretion

- The exact workspace path, and the final refusal set (from D91-03's candidates).
- The rehearsal script's name and location (committed; never `.planning/*.py`).
- The names of the pre-registration and classification records, following the Phase 86 forms.

## Deferred Ideas

None.
