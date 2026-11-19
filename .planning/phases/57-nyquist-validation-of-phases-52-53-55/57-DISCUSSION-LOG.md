# Phase 57: Nyquist Validation of Phases 52, 53 & 55 - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-11-19
**Phase:** 57-nyquist-validation-of-phases-52-53-55
**Relay path:** Three questions were asked through the orchestrator's own `AskUserQuestion` in the main session, in
one call, `multiSelect` false. No subagent sat between the questions and their answers. Under start ruling Q7, only
the sub-forks found by the orchestrator's research were asked; the item fork is Q10. The option marked
"(Recommended)" was the orchestrator's recommendation. Free-text notes: none.

---

## D57-01 -- Passing-result evidence

**Question as asked:** Phase 57 sub-fork (Q10): SC2 maps a 53/55 VALIDATION row to 'an existing test node with its passing result at a recorded commit'. Where does that passing result come from? Phase 54 re-ran its mapped nodes and committed the transcripts (54-RUN-NODES.txt at a run commit). The governed suite at F 1d72f59bc3 committed only its 9 failed ids, not per-node results, and tests/test_v62_closing_packet.py changed after F (7475a20f81). Running existing tests edits nothing, so Q6 allows it.

- `Re-run at a v6.3 commit (Recommended)` -- "As Phase 54: the orchestrator runs every mapped node once at a recorded v6.3 commit, in the background and unpiped, and commits the transcripts under the Phase 57 directory. Each row cites its node's PASSED line from them."
- `Governed run at F` -- "Cite the six-shard run at F: a node counts as passing if it was collected and is not among the 9 recorded failures. Nothing is re-run. Weaker: the per-node results are not committed, and one test file changed after F."

**Option selected (verbatim):** "Re-run at a v6.3 commit (Recommended)"

---

## D57-02 -- One-time-event rows

**Question as asked:** Phase 57 sub-fork (Q10): some 53/55 rows describe a one-time event no test at HEAD can repeat: EMS Records 1/2 from your own ! output, the shard-3 run and the governed six-shard run, the timed build sample, the RED observation (53-05-01), and the gate ruling at R. Most have a committed record that a committed check reads. Phase 54 ruled this as R54-01(b) and R54-02(b), both ratified at the v6.2 gate. How should these rows be classed?

- `As Phase 54 (Recommended)` -- "R54-01(b)/R54-02(b): a row maps through a committed record check only when the row's own command is that re-runnable check. A row whose stated run, observation or ruling cannot be repeated is a residual for you, even if its record check passes. For a mixed row, only the part no test at HEAD settles is residual."
- `Record check settles it` -- "R54-01(a): a row maps whenever a committed record check over its committed record passes, including runs and rulings that cannot be repeated. Fewer residuals; only rows with no committed check go to you."

**Option selected (verbatim):** "As Phase 54 (Recommended)"

---

## D57-03 -- Residual question options

**Question as asked:** Phase 57 sub-fork (SC3): each residual row is asked one question at a time. In v6.3 the 53/55 VALIDATION files are not edited (SC4, Q12), so a row's status lives in the v6.3 map, not in the VALIDATION file. Phase 54 offered 'Accept as ruled residual' / 'Do not accept; carry open to Phase 55'. Phase 58 and the v6.3 audit come after this phase. What options should each residual question offer?

- `Accept / carry to audit (Recommended)` -- "Two options, as Phase 54: 'Accept as ruled residual', or 'Do not accept; carry open to the v6.3 milestone audit'. A carried row stays open and is listed in Phase 58's re-verification and in the audit."
- `Add 'Not ruling now'` -- "Three options, as the v6.2 gate: accept, carry open to the v6.3 milestone audit, or 'Not ruling now' (the row stays NOT_RULED and open, and a partial ruling closes only the rows answered)."

**Option selected (verbatim):** "Accept / carry to audit (Recommended)"

---

## Claude's Discretion

The records' file names and layout in this phase directory, the plan split (the checkpoint plan orchestrator-run and
not autonomous), and the classing of rows whose command names no node, stated in the map under D57-02.

## Deferred Ideas

None.
