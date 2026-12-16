# Phase 88 — close sitting (developer rulings)

The developer answered four questions on 2026-12-16 (answers received about 21:03Z). The orchestrator asked them with
AskUserQuestion after `88-VERIFICATION.md` (914d8ac84a, `status: human_needed`). Each answer below is the developer's
selection, quoted as given. Every option the developer chose was the one marked "(Recommended)". The agent prepared the
options and the developer ruled. A ruling covers only what its question named.

## R88-C1 — RCBND-01 disclosure

Question (it quotes the 88-04-SUMMARY § `RCBND-01: met with two narrowings (disclosure, not a ruling)`): narrowing (1),
the full denylist applies only to direct first-party imports, and the closure admits `aa4_run_record_sink` and
`run_service_retained`; narrowing (2), the adapter's `{"http", "urllib"}` tops pin is carried to Phase 89.

**Ruling: "Accept both (Recommended)".** RCBND-01 may be ticked as met, with both narrowings on the record. The
`{"http", "urllib"}` tops pin is a named Phase 89 item.

## R88-C2 — CR88-WR-01 (the workspace path guard compares text only)

**Ruling: "Gap plan now (Recommended)".** A small 88-05 gap plan is to compare resolved paths and to add a test for
the 8.3 short-name and junction bypass. Phase 88 closes after that plan.

## R88-C3 — v4.1 route for D88-09

**Ruling: "Yes, adopt it (Recommended)".** The structural rule refuses every id the console did not mint, and it is
adopted as the developer's ruling for D88-09's v4.1 clause and SC3's "spent v4.1 id". This replaces the earlier
"agent pick (Q8)" status of Disclosure 1 and T-88-17.

## R88-C4 — CR88-WR-02, WR-03, WR-04 and IN-01..04

**Ruling: "Carry to Phase 89 (Recommended)".** These are to be named in the Phase 89 context as must-consider items.

## Not ruled

- Nothing about the content of the 88-05 gap plan beyond R88-C2's wording. Its planner's choices stay agent picks.
- The phase is not closed. ROADMAP, REQUIREMENTS and STATE are not ticked until 88-05 is executed and verified.
