# Phase 40 — Developer ruling on the plan gates' decoding (CR40R7-01)

Asked 2026-10-14 by the orchestrator's own AskUserQuestion in the main session, after
`40-REVIEW-R7.md` was committed at `2706f78531` (0 Critical, 1 Warning, 3 Info). One question;
the answer is an offered label. This record does not edit any earlier Phase 40 record.

## Question, header "Plan gates" (verbatim)

Round 7 (CR40R7-01): the tool fix holds, but two commands in 40-07-PLAN.md that I run myself still open shard outputs as strict UTF-8: the 3600 s route command (line 197) and Task 2's verify (line 253). If a cp1252 byte appears again, union-check and measure-record now succeed, but the route command crashes, exits 1, and the plan treats that as a stop for you. Nothing passes wrongly. What should those two commands do?

## Options offered

1. "Decode with replace (Recommended)": Change only the file-open in those two plan commands to read bytes and decode UTF-8 with replacement, matching the tool. Line-neutral edit to 40-07-PLAN.md, committed alone before the freeze. The per-shard summarize stays strict as you ruled; its refusal is answered by reading the summary line directly.
2. "Leave strict, a stop": No change. A non-UTF-8 byte in any shard output stops the measurement at the route command, and you decide then.

## Selection (verbatim)

"Decode with replace (Recommended)"

## What it routes to (orchestrator's reading)

In `40-07-PLAN.md`, line 197 (the route command) and line 253 (Task 2's verify), each
`open(<shard output>,encoding='utf-8').read()` becomes
`open(<shard output>,'rb').read().decode('utf-8','replace')`. Nothing else in either command
changes, and no line is added or removed.
