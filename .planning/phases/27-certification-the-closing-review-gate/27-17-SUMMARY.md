---
phase: 27-certification-the-closing-review-gate
plan: 17
subsystem: governance
tags: [certification, checkpoint, r27-01, r27-03, r27-04, demo1a, ci]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-16)
    provides: the re-certifying measurement, superseding the f8d913d32d package by record
provides:
  - "One ledger section (`27-RED-OBSERVATIONS.md` § 27-17 Task 1) confirming the re-certified
    package is complete, the gate record unchanged since e92a5c7ad6, and no `## R27-02` section
    exists yet"
  - "The CERT-extension question and both option descriptions, filled from the committed records
    by a Write-tool scratch script, quoted verbatim in the ledger as an agent draft -- not asked,
    not a ruling"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "The question template is filled entirely by a Write-tool scratch script
      ($S/27-17-fill-question.py) reading docs/demo1a/DEMO_1A_CERTIFICATION.json and
      docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json -- no placeholder is filled by hand"
    - "The failure sentence is generated mechanically from `failure_classification`, walked in
      `full_suite.failed_node_ids` order, one `<classification> (<test function name>)` clause per
      id, joined by '; '"

key-files:
  created: []
  modified:
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "The question also states R27-04 (27-CLOSE-RULINGS.md, commit 07efa48c31) factually, in its
    own added sentence, even though 27-17-PLAN.md's own design decision 2 template -- drafted
    before R27-04 was ruled -- does not mention it. This is a Rule 2 addition (see Deviations):
    the checkpoint's own threat register (T-27-111) requires the question not to omit a
    since-ruled assertion change from what the developer needs to answer it. Nothing about R27-04
    is re-asked; only R27-01's CERT-extension question is asked."

requirements-completed: []

# Metrics
duration: ~30min
completed: 2026-09-26
---

# Phase 27 Plan 17: Task 1 -- CERT-Extension Question Drafted and Unasked Summary

**Confirmed the re-certified DEMO-1A package is complete and the gate record untouched since
e92a5c7ad6, then filled the R27-01/R27-03 CERT-extension question (plus a factual R27-04
disclosure) by scratch script and recorded it in the ledger as an unasked agent draft; Task 2's
blocking checkpoint is reached and returned, not executed.**

## Performance

- **Duration:** ~30 min
- **Started:** 2026-09-26
- **Completed:** 2026-09-26
- **Tasks:** 1 of 2 (Task 2 is `checkpoint:human-verify gate="blocking"`; an executor's only
  action there is to return)
- **Files modified:** 1 (plus this SUMMARY)

## Accomplishments

### Task 1 -- the extension question is ready and unasked

- G1 probe (`ps -W | grep -ci "\.venv"`) read `0` before the run; one background run of the eight
  files in this task's own `<verify>` read `151 passed in 94.12s (0:01:34)`, `EXIT=0`.
- `git diff --quiet e92a5c7ad69653a36d3b977fa19e79033edbba5c HEAD -- <gate record>` -> `EXIT=0`:
  `27-CHECKPOINT-DEMO1B-GATE.md` is unchanged since the CERT ruling.
- `grep -c "^## R27-02" 27-CLOSE-RULINGS.md` -> `0`: the extension has not yet been asked or
  recorded.
- Tracking order recorded: `T` (last `STATE.md`/`ROADMAP.md`/`REQUIREMENTS.md` touch) ->
  `d7bfdf599e28795c5830aaeb0b2cb5a3c0e4a751`; `K` (last `DEMO_1A_CERTIFYING_MEASUREMENT.json`
  touch, at this task's start, before this plan's own SUMMARY commit) ->
  `cbe8695fe2b6e61971eaa622c0abdd386b179139`; `git rev-list --count "$K..$T"` -> `0`. The
  orchestrator re-measures `K` after both this task's commits (ledger, then this SUMMARY) before
  its own ruling commit, per the plan.
- The extension question and both option descriptions filled from
  `docs/demo1a/DEMO_1A_CERTIFICATION.json` and `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`
  by `$S/27-17-fill-question.py` (a Write-tool scratch script, never filled by hand), written to
  `$S/27-17-question.txt` and quoted verbatim in the ledger, labelled "agent draft; not asked; not
  a ruling". All four required checks over that file passed: `grep -ci -e recommend -e prefer -e
  suggest` -> `0`; `grep -c "R27-03"` -> `1`; `grep -c "MEASUREMENT-RECORD-PENDING"` -> `1`;
  `grep -c "e92a5c7ad6"` -> `1`.
- `./.venv/Scripts/python.exe -c "...supersedes..."` printed
  `f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc` and the CERT ruling's pointer
  (`27-CHECKPOINT-DEMO1B-GATE.md`, item `CERT`, ruling commit `e92a5c7ad69653a36d3b977fa19e79033edbba5c`):
  the re-certified record names the accepted package as superseded and claims no acceptance of its
  own.

**Ledger committed alone:** `2f37839bca` (`.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`
only, `106` inserted, `0` deleted; `git status --porcelain | wc -l` read `265` before and after).

### Task 2 -- not executed by this executor

Task 2 is `checkpoint:human-verify gate="blocking"`. Per the plan, an executor reaching it does
nothing but confirm Task 1's ledger commit exists and return `## CHECKPOINT REACHED`, naming the
drafted question's location. No `AskUserQuestion` call was made, no file was edited, and no answer
is described anywhere in this SUMMARY. `27-CLOSE-RULINGS.md` was not touched.

## Task Commits

Only Task 1 was executed by this run:

1. **Task 1: the extension question is ready and unasked** - `2f37839bca` (docs, ledger only)

**SUMMARY commit:** committed separately, alone -- this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md updates and every `gsd-sdk`/`gsd-tools`
state/roadmap/requirements/phase helper call for this task; those, and any `## R27-02` append to
`27-CLOSE-RULINGS.md`, are the orchestrator's own to make, after its own `AskUserQuestion` in the
main session.

## Files Created/Modified

- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - appended
  `## 27-17 Task 1 -- the extension question is ready and unasked`, an append-only RED-ledger
  section (no prior section edited)

## Decisions Made

See key-decisions above: the question adds a factual R27-04 disclosure beyond design decision 2's
own template (drafted before R27-04 existed), as a Rule 2 addition -- not a re-ask of R27-04, and
not a recommendation (confirmed by the `recommend`/`prefer`/`suggest` grep gate reading `0`).

## Deviations from Plan

### Auto-added Critical Functionality

**1. [Rule 2 - Missing Critical] The question also states R27-04 factually**
- **Found during:** Task 1, step 5 (filling the question).
- **Issue:** `27-17-PLAN.md`'s design decision 2 template names only R27-01 and R27-03. It was
  drafted before the developer's R27-04 ruling (27-CLOSE-RULINGS.md, commit 07efa48c31), which
  covers two further assertion changes 27-16 made outside R27-01/R27-03 (the restored "never
  green" assertion, and the CR-01 victim-id generalisation). Asking the CERT-extension question
  without disclosing R27-04 would omit a since-ruled assertion change from what the developer
  needs to answer it -- exactly the kind of omission this checkpoint's own threat register
  (T-27-111) treats as steering.
- **Fix:** Added one factual sentence naming R27-04's commit and both of its clauses (A and B),
  with no recommendation and no re-asking, before the closing question. Verified the addition
  introduces none of `recommend`/`prefer`/`suggest` (grep `-ci` over the filled file reads `0`)
  and that `R27-03`, `MEASUREMENT-RECORD-PENDING` and `e92a5c7ad6` each still appear at least once.
- **Files modified:** `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`
  (the quoted draft only; no source, schema or test file changed).
- **Commit:** `2f37839bca`

---

**Total deviations:** 1 auto-added (Rule 2, disclosure completeness).
**Impact on plan:** The addition changes only the drafted question's wording; it does not alter
Task 1's own verification commands, the ledger's structural sections, or any digested or tracked
file outside the ledger. No scope creep.

## Issues Encountered

None.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

Task 1 is complete: the re-certified package is confirmed complete, the gate record is confirmed
unchanged since the CERT ruling, and the extension question is drafted, verified against its four
grep gates, and recorded as unasked. Task 2 -- the blocking checkpoint itself -- is now reached.
Only the orchestrator's own `AskUserQuestion` in the main session may ask it; if answered, the
orchestrator appends `## R27-02` to `27-CLOSE-RULINGS.md` (committed alone, after re-checking the
tracking order with `K` = this SUMMARY's own commit), runs the Task 2 verify, and appends
`## Task 2 -- Checkpoint Status` to this file, labelling every orchestrator inference as such. If
the developer gives no answer, nothing is appended, and the extension stays unruled -- an equally
compliant outcome per the plan's own `<done>` criterion.

## Known Stubs

None.

## Carried

Items named in Task 2's own `<what-built>` as carried, not implemented, by plans 27-10..27-17:

- **WR-09's clean-run half** - not implemented: fixing it would change an existing assertion that
  no developer ruling covers (same category as R27-03/R27-04's own forced changes, but this one
  was never put to the developer).
- **IN-05** - not implemented: fixing it would likewise change an existing assertion no ruling
  covers.
- **IN-01** - not implemented: an Info finding outside the gap-closure scope.
- **IN-02** - not implemented: an Info finding outside the gap-closure scope.
- **IN-03** - not implemented: an Info finding outside the gap-closure scope.
- **IN-04** - not implemented: an Info finding outside the gap-closure scope.
- **IN-07** - not implemented: an Info finding outside the gap-closure scope.

## Threat Flags

None. This task's only write is one append-only ledger section (`27-RED-OBSERVATIONS.md`),
quoting a not-yet-asked question built entirely from already-committed, already-reviewed records.
It introduces no new network endpoint, auth path, file-access pattern, or schema change at a trust
boundary; `27-CHECKPOINT-DEMO1B-GATE.md`, `27-CLOSE-RULINGS.md`, `docs/demo1a/DEMO_1A_CERTIFICATION.json`
and `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` were read only, never written, in this task.

## Self-Check: PASSED

- FOUND: `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`
  (`## 27-17 Task 1 -- the extension question is ready and unasked` present)
- FOUND commit `2f37839bca` (Task 1, ledger only)
- CONFIRMED: `git status --porcelain | wc -l` reads `265` (matches the pre-task baseline)
- CONFIRMED: `grep -c "^## R27-02" 27-CLOSE-RULINGS.md` still reads `0` (unchanged by this task)

## Task 2 -- Checkpoint Status (orchestrator, appended after the ruling commit)

**Performed.** The extension question was asked by the orchestrator's own AskUserQuestion in the
main session on 2026-09-26, exactly as the filled question file held it. The developer selected
"Extends to re-certified". The answer is recorded verbatim as `## R27-02` in 27-CLOSE-RULINGS.md,
committed alone at dda9140d23bed6aa94edcddf0b555729c5f09544 (20 inserted / 0 deleted;
`git rev-list --count "$K..$T"` printed `0` immediately before it; the gate record is unchanged
since e92a5c7ad6). Task 2 verify: `48 passed`. Orchestrator inference, labelled as such: the
recorded CERT acceptance now covers the package certified at 11fbac04aa as a build record, and
nothing else was ruled by this answer.
