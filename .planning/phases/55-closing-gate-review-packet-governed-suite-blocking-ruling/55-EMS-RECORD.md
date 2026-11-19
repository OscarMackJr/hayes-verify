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

- Date: 2026-11-18
- This repository's HEAD when the record was taken: `92996e7f34932e4a5d73e2f72b659e26263e92f2`
- Source: the developer's own PowerShell terminal, pasted into the main session. One `!` attempt first failed with
  a Git Bash start-up crash (`add_item ... errno 1`) and printed nothing; nothing from it is recorded. The line
  count comes from `Measure-Object -Line` instead of `wc -l`.

Command, exactly as the developer ran it:

```
git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse HEAD; git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse --abbrev-ref HEAD; (git --no-optional-locks -C 'C:\temp\standars\ems' status --porcelain | Measure-Object -Line).Lines
```

Printed lines, exactly as printed:

```
b8a5a9a518187a09287ce959105ce03d8bad8b5d
feature/ems-aa3-archive-applicability-authority
143
```

## Record 2

- Date: 2026-11-19
- This repository's HEAD when the record was taken: `1d72f59bc3df708494286bfb4a204f90714f120b`
- Source: the developer's own PowerShell terminal, pasted into the main session after shard 6 ended. The line
  count comes from `Measure-Object -Line` instead of `wc -l`.

Command, exactly as the developer ran it:

```
git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse HEAD; git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse --abbrev-ref HEAD; (git --no-optional-locks -C 'C:\temp\standars\ems' status --porcelain | Measure-Object -Line).Lines
```

Printed lines, exactly as printed:

```
4782e4adab3d71cf56538f8446bdeaceb5fe7f07
feature/ems-aa3-archive-applicability-authority
143
```
