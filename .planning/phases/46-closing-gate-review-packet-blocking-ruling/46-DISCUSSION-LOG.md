# Phase 46: Closing Gate -- Review Packet & Blocking Ruling - Discussion Log

> **Audit trail only.** Do not use as input to planning, research or execution agents.
> Decisions are captured in CONTEXT.md; this log preserves the alternatives considered.

**Date:** 2026-11-01
**Phase:** 46-closing-gate-review-packet-blocking-ruling
**Areas discussed:** The gate's decision items, Carried debt at the gate, CLAUDE.md swap vs SC3, Packet shape and run mode

**Relay path:** every question was asked through the orchestrator's own AskUserQuestion in the main
session, and no subagent sat between any question and its answer. "(Recommended)" marks the
orchestrator's recommendation; selecting it is the developer's ruling. The developer gave no free-text
notes.

**Area selection (multi-select):** the developer selected all four areas offered: "The gate's decision
items", "Carried debt at the gate", "CLAUDE.md swap vs SC3" and "Packet shape and run mode".

---

## The gate's decision items

**Q (Core item):** Start ruling Q6 says the gate is where you 'decide what is next (a run, the amendment, DEMO-5)'. How should the core next-step question be framed?

| Option | Description | Selected |
|--------|-------------|----------|
| Multi-select of next steps (Recommended) | One multi-select question: 'request a new run authorization in a later milestone', 'take up the Scope amendment in a later milestone', 'open DEMO-5 next', 'fix carried debt first', plus 'None now -- close v6.0 only'. Each selection is recorded verbatim. None of them starts, prepares or appends anything in v6.0. | ✓ |
| Single choice of one next milestone | Choose exactly one direction for the next milestone: run request, amendment, DEMO-5, debt, or none. | |
| Accept the service only | Ask only whether you accept the run service as built. What comes next is decided at the next milestone's opening. | |

**Q (Accept item):** Should the gate also ask you to accept or reject the run service as built (SGATE-01's 'the service as built'), separately from what is next?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, a separate accept item (Recommended) | Options: 'Accept as built', 'Accept with the carried debt stated', 'Do not accept (free text why)', 'Not ruling now'. A non-acceptance is recorded and spawns no gap plan in v6.0, as D38-15 did. | ✓ |
| No, next-step only | Acceptance is implied by the next-step answer; no separate item. | |

**Q (Run details):** If a next-step answer names a run, should the gate also collect run particulars now (target, SHA, owner approval, scope), as GATE-02 did?

| Option | Description | Selected |
|--------|-------------|----------|
| No, intent only (Recommended) | The gate records only the direction. Target, SHA, owner approval and the Scope amendment wording all belong to the next milestone's opening, under CLAUDE.md § Scope. That keeps SGATE-02's 'no answer starts a run' trivially true. | ✓ |
| Yes, collect particulars | Ask for target and SHA confirmation and an owner-approval statement now, recorded verbatim and unverified, as at GATE-02. Nothing is acted on in v6.0. | |

**Q (Unruled):** If you answer 'Not ruling now' on any item, how should Phase 46 and v6.0 close?

| Option | Description | Selected |
|--------|-------------|----------|
| Close honestly, item carried (Recommended) | As D27-02, D27-03 and D38-15: once the gate is reached and every answer is recorded verbatim, the phase and milestone close. Unruled items stay NOT YET RULED and carry forward. | ✓ |
| Stay open until ruled | Phase 46 does not close until every item has a ruling. | |

**Continuation check:** the developer selected "Next area".

---

## Carried debt at the gate

**Q (Debt items):** v6.0 carries debt from Phases 40-45. Phase 45 alone carries CR45-W2 (a refused seal leaves the package file), CR45R3-W1 (look-alike alias spellings, R45-07), T-45-62 (a non-GET retained response still verifies), Info items across three review rounds, and the dirty-tree measurement disclosure (R45-08). Phases 40-44 carry their own disclosed Warnings. How should the gate treat this debt?

| Option | Description | Selected |
|--------|-------------|----------|
| Only fail-open items one by one (Recommended) | Ask a separate question (let stand / fix in the next milestone / Not ruling now) only for items that are a residual fail-open or a measurement caveat, e.g. CR45-W2, CR45R3-W1, T-45-62 and the R45-08 disclosure, and similar items from Phases 40-44. The researcher builds the exact list from the records. All other debt is listed in the packet under one overall 'debt as listed' question. | ✓ |
| Every Warning one item each | As D38-14: every carried Warning from Phases 40-45 gets its own question. That could be many questions. | |
| One question for all debt | The packet lists all debt, and one question accepts it as listed, carries it, or orders a fix milestone. | |

**Q (Re-ask):** Should items that you have already ruled be asked again at the gate (R45-07 carried CR45R3-W1; R45-08 accepted the dirty-tree measurement)?

| Option | Description | Selected |
|--------|-------------|----------|
| No, cite the ruling (Recommended) | The packet quotes R45-07 and R45-08 with their commit, and the gate does not re-ask them. A ruling stands unless you reopen it with free text on the overall debt question. | ✓ |
| Yes, ask again at the gate | Every carried item is put to you again at the closing gate, even if already ruled. | |

**Q (Debt detail):** How much should the packet say about each debt item?

| Option | Description | Selected |
|--------|-------------|----------|
| Quoted from its source, no assessment (Recommended) | As D38-16: each item is quoted from its source record (review file, ruling, threat row) with commit and file:line, and the agent adds no severity judgement or recommendation. | ✓ |
| Quoted plus an agent recommendation | Each item also carries a labelled agent recommendation (fix now / later / never). SGATE-01 still forbids a ruling in the packet. | |

**Continuation check (verbatim question):** "One reconciliation first. Your two answers overlap: CR45R3-W1 and the R45-08 disclosure are fail-open or measurement items, but you have already ruled them. I'll treat them as cited in the packet and not asked again, and ask one by one only about unruled fail-open items. More questions about carried debt, or move on? (Remaining: CLAUDE.md swap vs SC3, Packet shape and run mode)". The developer selected "Next area" ("Accept that reconciliation and move to the CLAUDE.md question.").

---

## CLAUDE.md swap vs SC3

Facts stated before asking:
- The working tree holds the developer's swap: 8091 bytes, sha256 `0555b210…`. It removes the 29-line "Never re-open a genuinely-performed checkpoint" entry.
- HEAD and the opening commit `ba327723bc` hold 9477 bytes, sha256 `615e609a…`.
- The `tests/demo3_run_request_draft.py` re-pin is uncommitted.
- Committing the swap is the developer's act.

**Q (CLAUDE.md):** SC3 requires `git diff --quiet <v6.0 opening commit> -- CLAUDE.md` to pass. That compares against the working tree, which now holds your uncommitted swap, so it fails today. How should Phase 46 handle this?

| Option | Description | Selected |
|--------|-------------|----------|
| Check committed trees, swap after v6.0 (Recommended) | SC3 is checked as `git diff --quiet ba327723bc HEAD -- CLAUDE.md` (committed trees), and the packet discloses the working-tree swap and re-pin. You commit the swap yourself after the v6.0 gate, at the next milestone's opening. No agent touches CLAUDE.md. | ✓ |
| You commit it before the gate | You commit the swap and re-pin before the packet is built. SC3 is reworded to 'CLAUDE.md differs from the opening commit only by the developer's own swap commit <sha>', and the packet records it. | |
| Ask about it at the gate | Add a gate item: commit the swap now, after v6.0, or abandon it. Its record is your answer. | |

**Q (Quote copy):** The swap changes which CLAUDE.md the packet's quotations cite (for example the Scope section and the threat-model rule). Which copy should the packet quote?

| Option | Description | Selected |
|--------|-------------|----------|
| Committed copy at HEAD (Recommended) | Quote CLAUDE.md from `git show HEAD:CLAUDE.md`, the governing committed text. Note that the swap touches only the removed entry, not § Scope or the threat-model rule. | ✓ |
| Working-tree copy | Quote the 8091-byte working-tree file the session actually loads. | |

**Continuation check:** the developer selected "Next area".

---

## Packet shape and run mode

**Q (Figures):** SC1 needs a named test that fails if the packet 'contains a ruling or an unmeasured figure'. How should figures be made checkable?

| Option | Description | Selected |
|--------|-------------|----------|
| Every figure cites a record (Recommended) | Each number in the packet sits in a structured line that names its source record file (and commit) or its command. The test re-reads each record and fails on any number it can't trace or that differs. The ruling check reuses the existing authorizing-term and agent-conclusion sweeps. | ✓ |
| Figures only from a generated table | A script builds the figures table from the records; the prose holds no numbers; the test regenerates the table and compares bytes. | |
| You decide | Leave the mechanism to research and planning, so long as SC1's test fails on a planted ruling and on a planted unmeasured figure. | |

**Q (Service view):** What should the packet show of 'the service as built'?

| Option | Description | Selected |
|--------|-------------|----------|
| Entry, contract, lifecycle, proofs (Recommended) | The `-m` command and its 8 flags, the request/manifest/terminal schemas, lifecycle states, the refusal and terminal codes with counts, the retained-replay path, and where each SC from Phases 41-45 is proven (test names). All quoted or derived by code. | ✓ |
| Summary only | A one-page description with links to the phase VERIFICATION files. | |

**Q (Run mode):** Run mode for Phase 46's planning and execution up to the gate?

| Option | Description | Selected |
|--------|-------------|----------|
| Unattended to the gate (Recommended) | As D38-17: run without stopping except at the blocking checkpoint itself, any forced change to an existing assertion, any edit to a pinned or certified file, and any Critical review finding (gap-closed before close). Before asking you anything, rehearse the gate tests over in-memory answered records and run review rounds. | ✓ |
| Stop after planning | Pause after the plans are checked, before execution. | |

**Q (Suite):** Should Phase 46 also run a full six-shard suite, or rely on Phase 45's SHARD-05 record?

| Option | Description | Selected |
|--------|-------------|----------|
| Rely on SHARD-05, targeted runs only (Recommended) | The roadmap put SHARD-05 in Phase 45 so the gate stays a pure checkpoint. Phase 46 adds only packet and gate files plus tests, verified by targeted runs; the packet cites the Phase 45 record and states that the gate files postdate it. | ✓ |
| Full six shards again | Re-measure after the gate files land (about 2.6 h). | |

**Final check:** "We've covered the decision items, carried debt, the CLAUDE.md swap, and the packet and run mode. Which gray areas remain unclear?" The developer selected "I'm ready for context".

---

## Claude's Discretion

- File names and layout of the packet, the record and the gate tests. The Phase 38 precedent is the default.
- The exact question and option wording, which must pass the phase's sweeps before it is pinned.
- The plan breakdown, run serially.

## Deferred Ideas

- Committing the CLAUDE.md swap and its re-pin. The developer does this at the next milestone's opening.
- Acting on any gate answer. This belongs to a later milestone.
