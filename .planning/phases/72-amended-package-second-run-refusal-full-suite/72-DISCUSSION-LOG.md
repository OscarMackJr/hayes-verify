# Phase 72: Amended Package, Second-Run Refusal & Full Suite - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-12-04
**Phase:** 72-amended-package-second-run-refusal-full-suite
**Areas discussed:** Consumption record, Package drafts, CR71 carried debt, Suite run and comparison

All questions were asked through the orchestrator's own AskUserQuestion in the main session. Area selection:
"Which areas do you want to discuss for Phase 72 (Amended Package, Second-Run Refusal & Full Suite)?" -- all four
selected. No free-text notes were given.

---

## Consumption record

**Q (D72-01):** "Where should the v6.7 consumption record live? The run service already keeps a write-once ledger
for each authorization id, but only inside the store root you choose. A run pointed at a fresh store root would
not see it, and the fetch has no store root."

| Option | Description | Selected |
|--------|-------------|----------|
| Repo path (Recommended) | A fixed file in the repository, e.g. .planning/v6.7-RISKMVP-CONSUMPTION.json, published once and never overwritten, as v4.1 did (D31-01). Both the fetch and the run service check it. The store-root ledger stays as it is. | ✓ |
| Store-root ledger only | Reuse the existing ledger. No new file, but a fresh store root bypasses it and the fetch cannot check it, so RREC-01's fetch refusal would need the store root passed to the fetch. | |

**Q (D72-02):** "When does the run 'start' for the consumption record? RREC-01 says the record is written when the
first run starts, whatever its outcome."

| Option | Description | Selected |
|--------|-------------|----------|
| Run service consumption point (Recommended) | The run service writes it where it already consumes (D44-02): after its input checks pass, before it reads target material. A run refused for a mistyped path or a bad request consumes nothing and can be corrected; anything after that point consumes, whatever the outcome. | ✓ |
| Run service entry | Written the moment the run service starts, before any check. Strictest: even a start refused for a typo consumes the one run. | |
| Fetch start | Written when the fetch makes its first request. The run service would then need a two-stage record (fetched, then run), so this is more machinery. | |

**Q (D72-03):** "Can the fetch be repeated before the run starts? The start ruling's plan is 'fetch + run service
once each', and a fetch can fail partway (network, the D70-03 cleanup)."

| Option | Description | Selected |
|--------|-------------|----------|
| Until the run starts (Recommended) | The fetch only reads the target, and the run binds the retained set's digest itself. The fetch is refused once the run's consumption record exists. 'Once each' stays a walkthrough instruction for the fetch, and the walkthrough says so. | ✓ |
| Once, with its own marker | The fetch also publishes a fetch marker when it starts, and a second fetch is refused. A failed fetch would then block the run, and recovering would need a ruling. | |

**Q (D72-04):** "Should every start also be refused once the v6.7 milestone is closed? v4.1 did this with its
milestone audit file (D31-02), so an unused authorization could not be used after the close."

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, refuse after close (Recommended) | The fetch and the run service refuse when the v6.7 milestone audit file exists, at .planning/ or archived. No clock involved. Same pattern as D31-02. | ✓ |
| No | Only the consumption record refuses. Whether the authorization expires is left to the Phase 73 amendment wording. | |

Continue check: "Next area".

---

## Package drafts

**Q (D72-05):** "Which authorization id should the v6.7 drafts carry? The v6.6 drafts use
RSA-V66-RISKMVP-42AA362C. That id was approved by the v6.6 owner approval (bc00f8ef1a), which does not authorize
the amended package."

| Option | Description | Selected |
|--------|-------------|----------|
| New RSA-V67-RISKMVP-42AA362C (Recommended) | A new id, so nothing can read the v6.6 approval as covering this package, and the run service's per-id ledger starts empty. The request's run_authorization_id matches it. Phase 73's owner approval approves it. | ✓ |
| Keep the V66 id | Byte-closer to what v6.6 approved, but the same id then names two different approvals. | |

**Q (D72-06):** "Apart from the id, how should the request's other values be set (commit, 21 control ids, EMS
authority pin, profile digest, target)?"

| Option | Description | Selected |
|--------|-------------|----------|
| Copy v6.6, prove each (Recommended) | Copy the v6.6 values. A committed test proves each one still matches the code at HEAD (the profile digest recomputed, the EMS pin equal to the run service's pin, 21 controls) and validates both drafts against their schemas. If any value no longer matches, that is a STOP for you, not a silent update. | ✓ |
| Re-derive every value | Compute each value fresh from the code and write that, with no comparison against v6.6. | |

**Q (D72-07):** "Should the amendment draft, RUN_PACKAGE.md and the walkthrough also describe the consumption
record and the close-marker refusal decided above?"

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, all three (Recommended) | The amendment draft says the authorization is consumed by the first run start, whatever its outcome, and expires at the v6.7 close (as the v4.1 amendment did). RUN_PACKAGE.md and the walkthrough name the record path, when it is written, both refusals, and that the record is committed in Phase 74. Every owner-approval, authorization and window slot stays unfilled. | ✓ |
| Walkthrough and package only | Leave the amendment draft's wording as Phase 70 left it, and settle the consumption wording at the Phase 73 wording gate. | |

Continue check: "Next area".

---

## CR71 carried debt

**Q (D72-08):** "How should the 12 carried CR71 items (WR-03/04/05/07, IN-01..08, R71-E4) be handled in Phase 72?
Whatever is fixed goes in before the full suite, so the suite covers it."

| Option | Description | Selected |
|--------|-------------|----------|
| Fix warnings, ask Info per item (Recommended) | The four warnings are fixed in Phase 72, each with a named test and a load-bearing leg. The eight Info items are put to you one at a time at plan time, after research, as fix / carry / close (the D71-06..08 pattern). A fix that would leave the seam or change a byte-pinned file is also asked. | ✓ |
| Ask all 12 per item | Every item, warnings included, is asked at plan time as fix / carry / close. | |
| Fix all 12 | All twelve are fixed in Phase 72 with named tests. More plans before the suite; IN-08, for one, is a docstring wrap. | |
| Carry all past v6.7 | None are fixed in this milestone. They are recorded as known debt, and the suite runs on today's code. | |

**Q (D72-09):** "CR71-IN-06 matters to the run itself: the store/retained overlap refusal exists only in the `-m`
command's main(), not in run() or replay(), while RUN_PACKAGE.md says 'the run service itself refuses'. The
developer's run uses the `-m` command. How should it be handled?"

| Option | Description | Selected |
|--------|-------------|----------|
| Move into a shared guard (Recommended) | run() and replay() refuse overlapping roots too, with a test for each entry. The package wording then stays true for every entry. | ✓ |
| Fix the wording only | RUN_PACKAGE.md says 'the -m command refuses'. The code is unchanged, and the run you start uses -m anyway. | |
| Ask with the other Info | Put it with the other Info items, asked at plan time. | |

Continue check: "Next area".

---

## Suite run and comparison

**Q (D72-11):** "SC3 requires the suite to run after the last v6.7 code change. Phase 71's code review came after
its plans, and its fixes (71-11) changed code. How should Phase 72 order its review and the suite?"

| Option | Description | Selected |
|--------|-------------|----------|
| Review, fixes, then suite (Recommended) | Phase 72's code and package plans run first. Then the code review of those changes, with any gap fixes. The suite plan comes last, so it covers every change, review fixes included. The comparison record is the phase's last artifact. | ✓ |
| Suite, then review | Workflow order. Any review fix after the suite is a code change after it, which breaks SC3 unless the suite re-runs. | |

**Q (D72-12):** "If the one suite run shows an outcome change that no v6.7 plan names (a new red, or a flip), what
happens next?"

| Option | Description | Selected |
|--------|-------------|----------|
| Rule each; re-run touched shards (Recommended) | Each change is a STOP, put to you one test at a time: accept as a ruled red, or fix. A fix lands in a gap plan, and only the shards holding the changed files' tests are re-run. The comparison record cites both runs. A full re-run happens only if you rule one, e.g. when a src/ change is broad. | ✓ |
| Any fix means a full re-run | Strict 'once': any fix after the suite triggers a full six-shard re-run (about 5.5 h) and a fresh comparison. | |
| No fixes in Phase 72 | Unnamed changes are only ruled (accepted or carried). No code changes after the suite, so the one run stands as is. | |

Final check: "We've discussed the consumption record, package drafts, CR71 carried debt, and the suite run and
comparison. Is anything still unclear?" -- "I'm ready for context".

---

## Claude's Discretion

- The record's exact path name, fields and reason codes, and where the shared check lives.
- How the two-entry overlap guard is factored.
- The plan split and wave order, within D72-11's order.

## Deferred Ideas

None.
