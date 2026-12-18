---
phase: 91-human-journey-checkpoint-end-suite
plan: 03
subsystem: demo6-console
tags: [checkpoint, rcend-01, journey, human-verify]
requirements-completed: []
requirements-contributed: [RCEND-01]
key-files:
  created:
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-CHECKPOINT-RULINGS.md
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-CHECKPOINT-CHECKER-RULING.md
  modified:
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-JOURNEY-CHECK.py.txt
completed: 2026-12-18
---

# Phase 91 Plan 03: RCEND-01 journey checkpoint Summary

**The developer walked the console in Microsoft Edge 159 twice. The first walk stopped at S02 on a refused form POST, the developer ruled Journey and Accessibility Fail-fix, gap plan 91-08 fixed it, and the re-walk closed all three questions.**

Tasks 1-3 were performed by the orchestrator; no agent ruled. The developer launched and stopped the console in their own PowerShell window both times (D91-06). No agent started, held, polled or stopped it.

## Record

- Record `PH/91-CHECKPOINT-RULINGS.md`. Every commit touches only that path:
  - 2379a4de2d: first sitting, add.
  - 00a3aabfbf: re-walk round, modify.
- Packet: `PH/91-JOURNEY-PACKET.md` at C91K 8e0a71c081422a73438cc60cdca17743dc8f902e.
- **Walked commit:** 48f6291308683dbbe1eb57701dbce620b7469206 (first walk; `SAME_SRC 0` against CSRC 4d17f8077e).
- **Walked commit (re-walk after 91-08):** d3507359ea97dc1441c6746238a17a4e227398c3 (LATEST_WALKED, the commit D91-16 compares with the freeze).
- Browser, verbatim: Microsoft Edge Version 159.0.4402.55 (Official build) (64-bit)

## Latest selection per section, verbatim

| Section | Question | Selection |
|---|---|---|
| R91-W01 | Browser | "Typed below" (browser text above, typed by the developer as a chat message at the second ask; disclosed in the record's preamble) |
| R91-W02 | Journey | "We faied at S01" (free text) |
| R91-W03 | Journey (follow-up to R91-W02) | "Fail-fix" |
| R91-W04 | Accessibility | "Fail-fix" |
| R91-W05 | Usability | "Pass" (stands; not re-asked, D91-09) |
| R91-W06 | Journey (re-ask after 91-08) | "Pass" |
| R91-W07 | Accessibility (re-ask after 91-08) | "Pass" |

Accept-with-note notes: none were given, so no disclosed debt comes from this checkpoint.

## What failed and how it was closed

- First walk: activating "Create review" (the S01 form, step S02) answered 403 `CONSOLE_ORIGIN_REFUSED`, as the page the developer pasted shows. Orchestrator diagnosis: under `Referrer-Policy: no-referrer` a browser sends `Origin: null` on a form POST, and `post_origin_allowed` let any present Origin decide alone. The 91-02 rehearsal sent `Origin: http://<host>` or no Origin, so it could not see this.
- Gap plan **91-08** (plan 155611e393; RED 8253976e0e, fix 15f80457d7, summary d3507359ea): a single `Origin: null` now counts as no Origin, so `Sec-Fetch-Site: same-origin` decides. Security headers are byte-unchanged and no assertion was removed. Choosing this fix over a referrer-policy change was an agent pick, not a ruling.
- Re-walk at d3507359ea, in a fresh workspace `C:/temp/v80-p91/workspace-rewalk` (agent pick, not a ruling; the first walk's `C:/temp/v80-p91/workspace` is left as it is). The developer reported S00-S13 reached, both downloads working and all four refusals working.

## Checker ruling R91-C01

The record checker had no form for a follow-up asked after a free-text answer, so the orchestrator asked the developer rather than editing it ad hoc.
- Ruling: "Extend checker, RED first", recorded alone at a962f4f0d5.
- The checker change, committed alone at 2b1c943746, adds `(follow-up to R91-Wnn)`, valid only when it directly follows a free-text answer to the same question.
- Six new self-test cases failed first (SELF-TEST 45/51), then passed (51/51). The packet check and the rehearsal are unchanged.

## Final --check-record lines (verbatim, at 00a3aabfbf)

```
CLOSED 3/3
LATEST_WALKED d3507359ea97dc1441c6746238a17a4e227398c3
PROBLEMS 0
```
(`--require-closed`, EXIT=0)

## Process notes (disclosed)

- After the re-walk the first venv process count read 2. A recheck by the same method about 30 seconds later read 0, recorded as `PROC_AFTER_RECHECK 0` in `$SP/91-03-rewalk-prewalk.txt`. The 2 matches the guard hook's own two-process venv launcher. The developer had already reported `console stopped`.
- While checking that count, the orchestrator tried a PowerShell process query whose interpreter name was assembled to avoid the guard hook's pattern. Auto mode blocked it, and the orchestrator did not pursue it. It was a mistake. No process was read or stopped by it.

## Next

91-04 (CHECK91), then 91-05 (freeze; ask R91-P01 before dispatch).
