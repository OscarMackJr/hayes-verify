# Phase 51: Closing Gate -- Review Packet, Governed Suite & Blocking Ruling - Discussion Log

> **Audit trail only.** Not consumed by downstream agents. Decisions are in `51-CONTEXT.md`.

**Date:** 2026-11-07
**Phase:** 51-closing-gate-review-packet-governed-suite-blocking-ruling
**Instruction (verbatim):** "/gsd-discuss-phase 51". It rules no fork.
**Relay path:** every question was asked through the orchestrator's own `AskUserQuestion` in the main
session:
- call 0: area selection;
- call 1: three questions;
- call 2: four questions;
- call 3: four questions;
- call 4: two questions;
- call 5: one confirmation question.

No subagent sat between any question and its answer. The orchestrator re-read the cited facts at HEAD
`5e125e911c` before asking. No free-text note was given on any question.

---

## Call 0 -- Area selection (multi-select)

**Question as asked:** Which areas do you want to discuss for the Phase 51 closing gate?

| Option | Description | Selected |
|---|---|---|
| Self-key Critical | R50-27 carried the self-key rule-(c) escape here as an open Critical, with an allowlist proposal 'for you to scope there'. Do we fix it in 51 before the gate (an allowlist redesign in tests/test_run_service_store_gates.py), or put it to you at the gate as an item whose outcome is still open? | ✓ |
| Governed suite run | When the six-shard suite runs relative to the packet and the freeze commit, whether an EMS ! record is taken first (the demo0 provenance tests read the live EMS HEAD), and what happens if failed ids differ from the 13 V61 ids or a shard goes over 3600 s. | ✓ |
| Gate item shape | How 'each carried item's outcome' is asked: per item, or grouped with only the open or accepted ones asked singly (the D46-05 precedent). Also, whether the gate carries a next-steps item, as v6.0's did. | ✓ |
| Q11 picks | How the 8 R44-95 picks (QR44-01..04, R44-98/101/102/118) are put to you, and what 'reopen' means in v6.1: recorded only, or a gap plan. | ✓ |

**Selection (verbatim):** "Self-key Critical, Governed suite run, Gate item shape, Q11 picks"

---

## Call 1 -- Self-key Critical

### Self-key
**Question as asked:** The self-key rule-(c) escape (R50-27) is an open Critical carried to Phase 51 along with an allowlist proposal. How should Phase 51 handle it?

| Option | Description | Selected |
|---|---|---|
| Allowlist before the gate (Recommended) | A Phase 51 plan replaces rule (c)'s shape denylist with an allowlist: the store module may use a namespace only in the exact shapes it uses today, and anything else fails. It adds must-fail plants for all six known families, self-key included. Review rounds finish before the freeze commit, and the packet then quotes the item as fixed. This follows your 'gap-close a Critical' rule and ends the round-by-round widening. | ✓ |
| Ask at the gate, no fix | No code in Phase 51. The packet quotes the item as an open Critical, and you rule on it at the checkpoint: accept, or fix in a later milestone. HTST-04 stays open into the milestone close. | |
| One more fail-closed check | Add a refusal for a literal subscript key that equals a namespace-bound name, and refuse locals()/vars(). This is the denylist route R50-27 declined; expect another review round and possibly a seventh family. | |

**Selection (verbatim):** "Allowlist before the gate (Recommended)"

### Allowlist
**Question as asked:** If an allowlist is built, which modules does it bind?

| Option | Description | Selected |
|---|---|---|
| Store module only (Recommended) | Same target as rule (c) today, run_service_store.py. The researcher measures the exact namespace shapes it uses and pins them. The smallest change that closes the Critical. | ✓ |
| Every run_service_* module | Wider: every run_service_* module is limited to its measured shapes. Note the crash matrix pins run_service module names in 4 lists (R45-04), so this reaches more pinned surfaces. | |
| Not applicable | Pick this if you chose no allowlist above. | |

**Selection (verbatim):** "Store module only (Recommended)"

### HTST-04
**Question as asked:** How should HTST-04 be ticked?

| Option | Description | Selected |
|---|---|---|
| By hand after fix + verify (Recommended) | Tick it by hand, with a written derivation, once the fix is verified and review shows 0 Critical. It is not ticked by requirements.mark-complete. The gate packet quotes the tick commit. | ✓ |
| Only on your gate ruling | HTST-04 stays unticked until you rule the item's outcome at the checkpoint, and only then is it ticked by hand. | |

**Selection (verbatim):** "By hand after fix + verify (Recommended)"

---

## Call 2 -- Governed suite run

### Freeze
**Question as asked:** Where does the frozen commit F for the governed six-shard suite sit in Phase 51?

| Option | Description | Selected |
|---|---|---|
| After all code + gate tests (Recommended) | F comes after the allowlist fix, the packet and gate tests, and every review and fix round. The six shards run serially at F (about 2.6 h). Only a records commit (the measurement record and the packet's suite figures) follows F, and it comes before the checkpoint. The suite then covers everything Phase 51 adds. | ✓ |
| After the code fix only | F comes right after the allowlist fix is reviewed. The packet and gate tests come later and are checked by targeted runs only, as D46-13 did. That is an earlier measurement, but the gate files are not in the governed run. | |

**Selection (verbatim):** "After all code + gate tests (Recommended)"

### EMS record
**Question as asked:** Do the demo0 provenance tests need an EMS record around the suite run?

| Option | Description | Selected |
|---|---|---|
| Your ! record before and after (Recommended) | As D50-14: you run an agent-prepared `!` command before shard 1 and after shard 6 to record the EMS branch, HEAD and exact untracked counts. The orchestrator writes each record verbatim and commits it alone. A difference between the two records is disclosed in the packet. | ✓ |
| No EMS record | Compare only the failed-id set against the 13. If EMS moves, the 2 provenance nodes still fail as kept, but nothing proves EMS did not move mid-run. | |

**Selection (verbatim):** "Your ! record before and after (Recommended)"

### Mismatch
**Question as asked:** If the failed-id set differs from the 13 V61 ids, what happens?

| Option | Description | Selected |
|---|---|---|
| Developer stop, recorded as measured (Recommended) | The record shows the measured ids as they are. The orchestrator stops and asks you whether to diagnose, fix and re-run, or carry it. There is no silent re-run and no list edit. | ✓ |
| One diagnosed re-run allowed | The orchestrator diagnoses the difference and may re-run the affected shard once at F, with both runs recorded. It stops only if the re-run also differs. | |

**Selection (verbatim):** "Developer stop, recorded as measured (Recommended)"

### Ceiling
**Question as asked:** A shard over 3600 s is reported as measured (roadmap SC2). Is it also a stop?

| Option | Description | Selected |
|---|---|---|
| Reported, not a stop (Recommended) | The figure goes into the record and the packet exactly as measured and is quoted at the gate. Nothing is adjusted or re-sharded in Phase 51. The roadmap requires only that it is reported. | ✓ |
| Reported and a stop | Any shard over 3600 s halts the phase for your ruling before the packet is finalised. | |

**Selection (verbatim):** "Reported, not a stop (Recommended)"

---

## Call 3 -- Gate item shape

### Granularity
**Question as asked:** HGATE-04 says the checkpoint rules on each carried item's outcome. How are the items asked?

| Option | Description | Selected |
|---|---|---|
| Open items singly, rest by phase (Recommended) | Any item whose outcome is still open or accepted only by an agent gets its own question; R50-30's scratch rows are one example. Items already fixed, or recorded under one of your rulings, are listed by source phase (47-50 plus the v6.0 carried lists), with one ratify question per group. A ruling covers only what its question names. | ✓ |
| Every item singly | One question per carried item, in batches of 4 per AskUserQuestion call. This is the most explicit, and likely means dozens of questions. | |
| One question per source list | One question each for the nine gate items, DEBT_ALL, C4, Nyquist and the v6.1 carries. The fewest questions; free text reopens a single item. | |

**Selection (verbatim):** "Open items singly, rest by phase (Recommended)"

### Outcomes
**Question as asked:** What answer options does each item carry?

| Option | Description | Selected |
|---|---|---|
| Accept / Fix later / Not ruling (Recommended) | 'Accept the outcome as recorded', 'Fix in a later milestone', 'Not ruling now', with Other for free text. 'Not ruling now' leaves the item NOT YET RULED and carried forward, as D46-04 did. | ✓ |
| Accept / Reject only | Two options plus Other. Simpler, but there is no explicit way to defer. | |

**Selection (verbatim):** "Accept / Fix later / Not ruling (Recommended)"

### Rejection
**Question as asked:** If you reject or reopen an item at the gate, what does Phase 51 do?

| Option | Description | Selected |
|---|---|---|
| Record only, no gap plan (Recommended) | As D46-02 and D38-15: the answer is recorded verbatim and carried to the next milestone's opening. Phase 51 and v6.1 close honestly with it open. | ✓ |
| Gap plan in Phase 51 | A rejected item spawns a gap plan inside Phase 51. That means a new freeze and a new suite run before close. | |

**Selection (verbatim):** "Record only, no gap plan (Recommended)"

### Next steps
**Question as asked:** Does the v6.1 gate also ask what comes next, as v6.0's D46-01 did?

| Option | Description | Selected |
|---|---|---|
| Outcomes only (Recommended) | The gate rules carried-item outcomes and the Q11 picks only. What comes next is asked at /gsd-new-milestone. This keeps clear of NEXT/NEXT_NONE, which this milestone's out-of-scope table leaves NOT YET RULED. | ✓ |
| Add an intent-only next-steps item | A multi-select like D46-01, intent only with no run particulars (D46-03). It does not re-open NEXT or NEXT_NONE, and nothing is started or appended. | |

**Selection (verbatim):** "Outcomes only (Recommended)"

---

## Call 4 -- Q11 picks

### Q11 shape
**Question as asked:** How are the eight Q11 picks (QR44-01..04, R44-98, R44-101, R44-102, R44-118) put to you?

| Option | Description | Selected |
|---|---|---|
| One question each (Recommended) | Eight questions in two calls of four, each with 'Ratify' / 'Reopen' / 'Not ruling now' plus Other. Each quotes the original question, options and the orchestrator's selection verbatim, marked as an orchestrator pick under R44-95, with no assessment. HGATE-03 says each is put to you. | ✓ |
| One ratify-all question | A single question listing all eight, with 'Ratify all' / 'Reopen some' (name them under Other) / 'Not ruling now'. | |

**Selection (verbatim):** "One question each (Recommended)"

### Q11 reach
**Question as asked:** Which picks does the Q11 item cover?

| Option | Description | Selected |
|---|---|---|
| Only the eight named (Recommended) | Exactly what Q11's option named. Other R44-95-era selections are not swept in, because a ruling covers only what its question named. If research finds further agent-only picks, it lists them in the packet as a disclosure, not as a question. | ✓ |
| The eight, plus any found | The researcher sweeps Phase 44-45 for every other orchestrator-only selection under R44-95, and each one found is also put to you to ratify or reopen. | |

**Selection (verbatim):** "Only the eight named (Recommended)"

---

## Call 5 -- Done

**Question as asked:** We've discussed the self-key Critical, the governed suite, the gate item shape and the Q11 picks. Do any gray areas remain unclear?

| Option | Description | Selected |
|---|---|---|
| I'm ready for context | Write 51-CONTEXT.md and the discussion log, then commit them alone. | ✓ |
| Explore more gray areas | For example: run mode and stops, the packet and record file layout, or how R50-30's 'commit scripts mitigate rows rely on' applies to Phase 51's own plans. | |

**Selection (verbatim):** "I'm ready for context"

---

## Claude's Discretion

These are named in `51-CONTEXT.md`: file names and layout, the exact gate wording (it must pass the
phase's own sweeps), the grouping boundaries under D51-08, and the plan breakdown.

## Deferred Ideas

- Extending the allowlist to every run_service_* module (not chosen, D51-02).
- A next-steps item at the gate (not chosen, D51-11).
