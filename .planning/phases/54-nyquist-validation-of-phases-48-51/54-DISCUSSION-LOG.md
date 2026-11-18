# Phase 54: Nyquist Validation of Phases 48-51 - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-11-18
**Phase:** 54-nyquist-validation-of-phases-48-51
**Relay path:** four questions asked through the orchestrator's own `AskUserQuestion` in the main session,
in one call, `multiSelect` false; no subagent sat between any question and its answer. Under start ruling
Q8 only sub-forks of Q14 were asked. An option marked "(Recommended)" was the orchestrator's
recommendation. Free-text notes: none for all four.

---

## D54-01 -- Method

**Question as asked:** Phase 54 method (Q14 'Run validation' is ruled): how are phases 48-51 validated?

- `Map rows, test the gaps (Recommended)` -- "Each VALIDATION row is mapped to its named test at HEAD and run (targeted, backgrounded); a row with no passing test is a gap, closed by a new test or put to you as a residual. No gsd-nyquist-auditor."
- `gsd-validate-phase auditor` -- "Run the /gsd-validate-phase auditor per phase (48-51); it audits and generates tests for gaps itself; its output is reviewed before commit."

**Option selected (verbatim):** "Map rows, test the gaps (Recommended)"

## D54-02 -- Gap rule

**Question as asked:** When a VALIDATION row has no passing test, what decides between writing a test and ruling a residual?

- `Test what a test can settle (Recommended)` -- "Add a test (existing shard-listed files only, so the partition is unchanged) for every gap a fixture/unit test can close; only gaps no test can settle go to your residual checkpoint."
- `You pick per gap` -- "Every gap is listed at the checkpoint with 'add a test' or 'accept as residual'; tests are written only for the ones you pick (adds a round after the checkpoint)."
- `Residuals unless trivial` -- "Tests only where the gap is a one-assertion addition to an existing test; everything else goes to the checkpoint as a residual."

**Option selected (verbatim):** "Test what a test can settle (Recommended)"

## D54-03 -- Edit style

**Question as asked:** How are 48-51-VALIDATION.md updated? (v6.1 records cite them by line 9 times; Phase 50 kept 40-46 line-neutral.)

- `In place, line-neutral (Recommended)` -- "Status cells, boxes, flags and Approval changed in place; line count and every cited line kept, as D50-13 did for 40-46."
- `Append a v6.2 section` -- "Original rows left as written; a dated v6.2 validation section is appended per file with the mapping and sign-off; only the frontmatter flags change in place."

**Option selected (verbatim):** "In place, line-neutral (Recommended)"

## D54-04 -- Phase 47

**Question as asked:** Where is Phase 47's 'N/A, records-only' recorded (citing commits that show no src/, schemas/ or tests/ change)?

- `New 47-VALIDATION.md (Recommended)` -- "A short file in the Phase 47 directory: frontmatter marks it N/A records-only, body cites the commits and the empty diff; sits beside the others for later audits."
- `In a Phase 54 record` -- "A section of a Phase 54 record file; nothing added to the Phase 47 directory."

**Option selected (verbatim):** "New 47-VALIDATION.md (Recommended)"

## D54-05 -- Cited lines (sub-fork of D54-03, asked 2026-11-18 after 54-RESEARCH.md found the conflict)

**Question as asked:** D54-03 conflict: all 9 v6.1 citations of 48-51-VALIDATION.md point at exactly the lines D54-03 must change (the :5/:6 nyquist/wave_0 flags, the sign-off boxes, the Approval line). Your D54-03 option said 'line count and every cited line kept'; both can't hold. How should Phase 54 handle the cited lines?

- `Change them, record the drift (Recommended)` -- "Flags, boxes and Approval change in place (line count and line positions kept, so each citation still points at the same field); a Phase 54 record lists the 9 citations and what each line read before and after, as Phase 53 did for its 134 drifted citations."
- `Change them, no record` -- "Change in place, line count and positions kept; the 9 citations are treated as historical (true at the commit they were written) with no separate record."
- `Stop and re-plan D54-03` -- "Treat D54-03 as unworkable as written; the phase pauses so the edit style can be re-ruled."

**Option selected (verbatim):** "Change them, record the drift (Recommended)"

Relay path: the orchestrator's own `AskUserQuestion` in the main session, one question, `multiSelect` false. Free-text notes: none.

## Deferred Ideas

None.
