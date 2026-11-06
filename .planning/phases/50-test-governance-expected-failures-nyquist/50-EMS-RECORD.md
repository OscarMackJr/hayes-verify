# Phase 50 -- EMS records (R50-05, D50-14)

Status: written by the orchestrator from the developer's own `!` output in the main session. It
rules on nothing and interprets nothing. No agent ran the command, and no agent tool call named
the EMS tree.

## Record 1

- Date: 2026-11-06
- This repository's HEAD when the record was taken: `c6c5117b8ad59145b48fb6ecf96c8c4acb53f7da`
- The developer's first attempt printed only a Git Bash start-up crash (`add_item ... errno 1`).
  Nothing ran, so nothing was recorded from it. The command below is the second attempt.

Command, exactly as the developer ran it:

```
git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse HEAD; git --no-optional-locks -C  'C:\temp\standars\ems' rev-parse --abbrev-ref HEAD; git --no-optional-locks -C  'C:\temp\standars\ems' status --porcelain | wc -l
```

Printed lines, exactly as printed:

```
953901077f2a04fb3c7e335dfce392ca89950d3e
feature/ems-aa3-archive-applicability-authority
118
```

## Record 2

- Date: 2026-11-06
- This repository's HEAD when the record was taken: `4139816e66a8e2ac4a513f909bf0e211847185dc`
- Taken after the D50-15 gate (50-09, 6cba95c0d3), as R50-11 orders. The developer's first attempt
  ran; there was no Git Bash start-up crash.

Command, exactly as the developer ran it:

```
git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse HEAD; git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse --abbrev-ref HEAD; git --no-optional-locks -C 'C:\temp\standars\ems' status --porcelain | wc -l
```

Printed lines, exactly as printed:

```
953901077f2a04fb3c7e335dfce392ca89950d3e
feature/ems-aa3-archive-applicability-authority
118
```
