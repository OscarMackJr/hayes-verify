# Phase 44 review rulings (R44-25)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-28, after the code review
`44-REVIEW.md` was committed alone at `ba3a60db2f`. The question and selection below are verbatim.
The selection was the first option, marked "(Recommended)" by the orchestrator; selecting it is the
developer's ruling. No free-text note was given. This record adds nothing beyond what was selected.

Before asking, the orchestrator checked CR44-01 against source:
- `seal_problems` documents "Only presence is judged here, never the package's content"
  (`src/hayes_verify/run_service_terminal.py:587-588`).
- `_inspect` compares `package_sha256` against the stored package (`run_service_entry.py:729-732`).
- `_finishable` (`run_service_entry.py:751`) does not.

## R44-25, header "CR44 close" (verbatim)

**Question (verbatim):** The Phase 44 code review (44-REVIEW.md, ba3a60db2f) found 1 Critical, 9
Warnings and 6 Info. I confirmed the Critical from source. CR44-01: `_finishable`
(run_service_entry.py:751) relies on `seal_problems`, which by its own docstring checks only that the
package is present, never its digest. So FINISH_SEAL can append a durable 0007-SEALED and exit 0 over
a package.json that doesn't match the terminal record's package_sha256, and every later call then
exits 33 for good. The duplicate check at :729-732 does compare the digest. The headline Warnings:
WR44-01, an uncaught exception in a recovery path leaves a consumed run unsealed with no envelope;
WR44-04, the crash matrix's 'second consumption' check cannot fail, because ledger files are keyed by
authorization id; WR44-08, the two stale docstrings, confirmed. How should Phase 44 close?

**Options offered:**
- "Gap plan: CR44-01 only (Recommended)": Plan and execute one gap plan, 44-10, that adds the digest
  condition to `_finishable` and a named test with an in-memory disarm leg, then re-review that fix.
  The 9 Warnings and 6 Info get a disposition table carried into the Phase 44 verification, each
  asked separately later. No Warning is fixed now.
- "Gap plans: CR44-01 + Warnings": Plan gap plans for CR44-01 and the Warnings that need code or test
  changes (WR44-01..05, 07, 08, 09). WR44-06 is a consequence of R44-08 and goes to you separately.
  Longer close, with more review rounds likely.
- "Walk each finding first": Before any planning, I put each of the 16 findings to you one at a time,
  or in small batches, for a fix/accept/defer ruling.
- "Stop here": Leave Phase 44 open with the review committed. Nothing else is done this session.

**Selection (verbatim):** "Gap plan: CR44-01 only (Recommended)"

**Scope.**
- Rules: one gap plan, 44-10, for CR44-01 only, with a named test that has an in-memory disarm leg,
  followed by a re-review of that fix.
- Rules: no Warning is fixed now. WR44-01..09 and IN44-01..06 go into a disposition table carried
  into the Phase 44 verification.
- Does not rule: the disposition of any individual Warning or Info finding. Each is to be asked
  separately.
