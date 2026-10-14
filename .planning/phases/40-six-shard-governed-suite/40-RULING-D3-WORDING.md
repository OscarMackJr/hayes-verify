# Phase 40 — Developer ruling on the D3 template wording (plan 40-06 stop)

Asked 2026-10-14 by the orchestrator's own AskUserQuestion in the main session, after the plan
40-06 executor stopped at Task 2 with nothing committed (the tree byte-identical to HEAD
`a1114fc1f8`, porcelain 266). This record does not edit, re-rule or re-verify the checkpoint record
`40-CHECKPOINT-SHARD-EDITS.md` (R40 `c9efeddc27`); it settles only the wording question below,
which arose because the plan's Task 2 prescribes wording that the D3 question did not show.

## The stop, as found

- The executor: the plan's wording, re-wrapped to 100 columns, needs 7 added and 5 removed lines
  in `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md`, over the plan's bound of 6 and 6.
- The orchestrator, reading the record: D3's question showed different, shorter wording than
  the plan prescribes (block D3, line 83 of the record at R40).

## Question (verbatim)

Plan 40-06 stopped before committing. At D3 you approved 'Edit it' for the dispatch template, with the wording your question showed: rule 4 gains 'except an edit the signed record of Phase 40 names', and rules 1 and 15 say 'a collection or shard run' where they say baseline. The plan prescribes different, longer wording ('except an edit that a committed, developer-signed list names for the phase being executed (Phase 40: 40-CHECKPOINT-SHARD-EDITS.md)', and 'the first shard launch' in rule 15). That wording comes to 7 added lines, over the plan's own 6-line bound. Which wording goes into the template?

## Options offered

1. "Ruled wording (Recommended)": Apply exactly the text your D3 question showed: rule 1 'collection or shard run'; rule 4 '... except an edit the signed record of Phase 40 names'; rule 15 'Between a collection or shard run and the last shard'. About 4 lines in, 3 out, inside the bound. The plan's acceptance grep for 'developer-signed list' is recorded as superseded by your ruling, not met.
2. "Plan wording, bound 7": Use the plan's longer wording, wrapped to 100 columns, and raise the template bound from 6 to 7 added lines. Your D3 question did not show this wording, so this answer becomes the ruling for it.
3. "Stop here": Commit nothing more for 40-06. The phase stops before the code review and the 40-07 measurement until you decide the template.

## Developer's selection (verbatim)

"Ruled wording (Recommended)"

## What it routes to (orchestrator's reading; the selection above is the authority)

- Plan 40-06 Task 2 applies the D3 question's wording: rule 1 "collection, baseline or shard"
  becomes "collection or shard"; rule 4 gains "except an edit the signed record of Phase 40
  names" after "any existing file under `tests/` or `scripts/`"; rule 15 "Between a baseline
  launch and the last shard" becomes "Between a collection or shard run and the last shard".
  Only the lines those words are on are re-wrapped, to 100 columns.
- The plan's 6-added and 6-removed bound stands. The plan's acceptance check
  `grep -c "developer-signed list"` = 1 is superseded by this ruling and is recorded as not met.
- Task 1 (the procedure, E9) is unaffected.
