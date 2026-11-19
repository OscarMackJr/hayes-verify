# Phase 55 -- EMS records (D55-06)

Status: each record below is written by the orchestrator from the developer's own `!` output in the
main session, verbatim, and committed alone. This file rules on nothing and interprets nothing. No agent
runs the command. The skeleton was written by an agent (plan 55-04 Task 2) with both records unperformed.

Record 1 is taken immediately before shard 1 of the governed run; the commit that records it is F (R55-06).
Record 2 is taken after shard 6 and committed alone. If the two printed blocks differ, the packet discloses
it, and the difference is put to the developer as item EMS55. `55-EMS-CHECK.py.txt` applies the committed
`51-EMS-CHECK.py.txt` to this file.

## Command prepared for the developer (agent-prepared text)

Quoted verbatim from 53-EMS-RECORD.md, as D55-06 names it. The developer types it after `!`; no agent runs it.

```
git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse HEAD; git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse --abbrev-ref HEAD; git --no-optional-locks -C 'C:\temp\standars\ems' status --porcelain | wc -l
```

## Record 1

Not performed.

## Record 2

Not performed.
