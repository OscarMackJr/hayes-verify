# Phase 55: Closing Gate -- Review Packet, Governed Suite & Blocking Ruling - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-11-18
**Phase:** 55-closing-gate-review-packet-governed-suite-blocking-ruling
**Relay path:** five questions asked through the orchestrator's own `AskUserQuestion` in the main session, in two
calls (four, then one), `multiSelect` false; no subagent sat between any question and its answer. Under start ruling
Q8 only sub-forks were asked. An option marked "(Recommended)" was the orchestrator's recommendation. Free-text
notes: none for all five.

---

## D55-01 -- T-50-98

**Question as asked:** KROUTE-01 sub-fork (your Q16 left it to this phase): T-50-98 is a namespace call assigned under a global/nonlocal declaration on the store side of rule (c). It fails closed today as 'bound more than once' (measured in Phase 50), but no committed test case pins that, and its 'accept' was an agent reading, never your ruling. Besides putting it to you at the gate, should Phase 55 add a committed fail-closed test case for it?

- `Add the fail-closed case (Recommended)` -- "One test case in the existing rule-(c) test file (shard-listed, no src change) asserting that shape is reported 'bound more than once'; you still rule T-50-98 itself at the gate."
- `Gate item only` -- "No new test; the gate asks you to rule on the measured-but-untested fail-closed behaviour as it stands."

**Option selected (verbatim):** "Add the fail-closed case (Recommended)"

## D55-02 -- Expected set

**Question as asked:** R53-01 (your 'Wire it in Phase 55') needs its form ruled before freeze F: union-check and measure-record in scripts/suite_shard_tools.py still compare against V61_EXPECTED_FAILED_IDS (13 ids), so with #8-#11 now passing they would refuse the governed run. How should they select the v6.2 nine-id set?

- `--expected v62 option (Recommended)` -- "Add an --expected {v61,v62} option to union-check and measure-record, V61 stays the default (v6.1 records and the v6.1 packet are unaffected); the v6.2 gate passes --expected v62. A scripts/ change named and pinned by tests."
- `Default to V62` -- "Change both defaults to V62_EXPECTED_FAILED_IDS; any v6.1-era use must then pass V61 explicitly, and tests pinning the V61 default change (assertion changes authorized by this option)."

**Option selected (verbatim):** "--expected v62 option (Recommended)"

## D55-03 -- Timeout

**Question as asked:** The DEMO-0 determinism test #11 used 560 s of its 780 s timeout in shard-3 run 3 (72%), and the build has slowed every phase. How should the governed six-shard run at F treat that risk?

- `Run as is, report (Recommended)` -- "No change before F; if #10/#11 time out, the failed set differs from the nine and is reported to you at the gate as measured, never adjusted or re-run."
- `Re-time and raise first` -- "One more timed build in Phase 55 and the timeout recomputed by the D53-04 formula before F (a one-line change to tests/test_demo0_terminal_determinism.py:33, authorized by this option)."

**Option selected (verbatim):** "Run as is, report (Recommended)"

## D55-04 -- Keep awake

**Question as asked:** The governed six-shard suite runs serially for roughly 5-6 hours. Standby invalidated a shard run in Phase 53. How should the machine be kept awake for it?

- `Keep-awake helper (Recommended)` -- "The orchestrator runs a small keep-awake process outside the repo (Windows SetThreadExecutionState) only for the run's duration; it does not stop a lid-close or power-button sleep; Kernel-Power events are still checked per shard."
- `No helper` -- "You keep the machine awake yourself; any shard with a standby event is reported as measured and put to you."

**Option selected (verbatim):** "Keep-awake helper (Recommended)"

## D55-05 -- Gate shape

**Question as asked:** The Phase 55 closing gate must put every carried item to you. Besides the CR5129* group, T-50-98 and NEXT/NEXT_NONE (already ruled as gate items), the carried disclosures include: EMS Records 1/2/3 differing (Phase 53), V50R3-01 and W52-01 (Phases 50/52), the #11 timeout headroom, and Phase 54's warnings W1/W2/W4, plus planning picks marked 'Carried to the packet'. How should the gate ask about them?

- `One question per item (Recommended)` -- "Each carried item is its own gate question with fixed options, so a partial ruling closes exactly the items it names; likely 15-25 questions in calls of four."
- `Grouped by source phase` -- "One question per source (Phase 50, 52, 53, 54 sets), plus the CR5129* group, T-50-98 and NEXT/NEXT_NONE singly; fewer questions, but each answer closes a whole group."

**Option selected (verbatim):** "One question per item (Recommended)"

## D55-06 -- EMS bracket (asked 2026-11-18 after 55-RESEARCH.md left it open)

**Question as asked:** The governed six-shard run at F includes the DEMO-0 tests that read the live EMS repository (#12 and #13 are expected failures because of that). In Phase 53, EMS HEAD moved during a shard run and caused an extra failure (#11). v6.1's gate bracketed its governed run with EMS records taken by you. Should Phase 55 do the same?

- `Bracket with your ! records (Recommended)` -- "You run the same EMS command with ! immediately before the first shard and after the last; both printed blocks are recorded verbatim; if they differ, it goes to you at the gate as its own item. Please leave EMS untouched during the run."
- `No bracket` -- "No EMS records; if an EMS-reading test fails unexpectedly, that is reported as measured with no record of whether EMS moved."

**Option selected (verbatim):** "Bracket with your ! records (Recommended)"

Relay path: the orchestrator's own `AskUserQuestion`, one question, `multiSelect` false. Free-text notes: none.

## D55-07 -- Gate size (asked 2026-11-18 after plan-check round 1 found 40 questions)

**Question as asked:** Your D55-05 'One question per item' was asked with my estimate 'likely 15-25 questions'. Planned faithfully it comes to 40 questions in 10 calls of four: 13 findings/items (EMS, #11 headroom, V50R3-01, W52-01, Phase 54 W1/W2/W4, the four run items, T-50-98, the CR5129* group) + NEXT and NEXT_NONE + 27 planning picks marked 'Carried to the packet' (R52-01..03, R53-01/04-07, R54-01..10, R55-01..07). How should the gate be sized?

- `40, one per item, as ruled (Recommended)` -- "Keep every carried id its own question; the gate-shape picks (R55-01, R55-05, R55-07) move to call 1 so a 'Reopen' comes first, not after 32 answers."
- `Group picks by phase` -- "Findings, run items, T-50-98, CR5129* and NEXT/NEXT_NONE stay one question each; the 27 planning picks become one question per phase (R52, R53, R54, R55) -- about 19 questions; each pick answer closes that phase's whole set."

**Option selected (verbatim):** "40, one per item, as ruled (Recommended)"

Relay path: the orchestrator's own `AskUserQuestion`, one question, `multiSelect` false. Free-text notes: none.

## Deferred Ideas

None.
