---
phase: 84-records-recurrence-check-disposition-sitting
plan: 04
subsystem: planning-records
tags: [CDREC-02, CDDISP-01, CDDISP-02, debt-record, routing, validation]
requires:
  - phase: 84-03
    provides: "84-SITTING-RULINGS.md, 16 developer rulings R84-01..R84-16 (C84-S 93e438c85c)"
provides:
  - ".planning/v7.2-RECORD-DEBT-RULINGS.md finalised: AUD71-1..4 RETIRED from R84-01..R84-04 (C84-D2 1d6ed5a44f)"
  - "REQUIREMENTS.md Enforcement sentence: Phase 84 names as built, D84-04 bound, DEBT72 judging modes"
  - "84-VALIDATION.md compliant (approved/true/true) before any verification (C84-V 442f21e7ab)"
affects: [85, 86]
tech-stack:
  added: []
  patterns:
    - "tracking files edited only by a venv Python script over bytes with line-ending invariants asserted"
key-files:
  created:
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-04-SUMMARY.md
  modified:
    - .planning/v7.2-RECORD-DEBT-RULINGS.md
    - .planning/REQUIREMENTS.md
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-VALIDATION.md
key-decisions:
  - "Each AUD71-n state taken only from its own ruling's last section: R84-01..R84-04 all Accept, so all four RETIRED"
  - "ROUTES 0 = INDEPENDENT_ROUTES 0: no declined item, so no CDFIX-04/05 or CDEND-04 id and ROADMAP.md byte-unchanged"
requirements-completed: [CDREC-02, CDDISP-01, CDDISP-02]
duration: 15min
completed: 2026-12-12
---

# Phase 84 Plan 04: Records finalised, routing, validation Summary

**The debt record now carries `RETIRED` for AUD71-1..AUD71-4, each from its own ruling R84-01..R84-04, cited by id;
both checks print `PROBLEMS 0` over the committed records; the sitting declined nothing (`ROUTES 0`), so only the
REQUIREMENTS.md § Enforcement sentence changed; 84-VALIDATION.md is compliant before any verification.**

## Commits

| Task | Commit | Message | Name-status |
|------|--------|---------|-------------|
| 1 (C84-D2) | `1d6ed5a44f` | docs(84-04): record-only debt retirement record, states from R84-01..R84-04 (CDREC-02) | `M .planning/v7.2-RECORD-DEBT-RULINGS.md` |
| 2 (C84-R) | `ce511e7d8a` | docs(84-04): route declined items to Phases 85/86 and record Phase 84 enforcement names (CDDISP-02) | `M .planning/REQUIREMENTS.md` |
| 3 (C84-V) | `442f21e7ab` | docs(84-04): validation contract compliant before verification (D84-02) | `M PH/84-VALIDATION.md` |
| 3 | this commit | docs(84-04): summary | `A PH/84-04-SUMMARY.md` |

Porcelain count after each commit: 266 (PORC0 266). `C84D2 1d6ed5a44f` appended to `C:/temp/v72-p84/84-02-start.txt`.

## Task 1: checks and the debt record

Start (`C:/temp/v72-p84/84-04-start.txt`): `PORC0 266`, `HEAD 702e7882fd`, plan sha256
`82567cd2e9959f78a2c041cb8c37b41cc54cffeae95b68feb22ea9c5c71e52b0` (equal to dispatch), `RM0 bareLF 0 bareCR 2`,
`RQ0 CR 0`.

Pre (`C:/temp/v72-p84/84-04-pre.txt`), verbatim:

```
KDIFF=0
SDIFF=0
SITCHECK_EXIT=0 UNRULED 0 | PROBLEMS 0
ROUTES_EXIT=0 ROUTES 0
SECTION_NUMBERS 16 WITH_SELECTION 16
INDEPENDENT_ROUTES 0
SIT_SELFTEST_EXIT=0 SELF-TEST 33/33
DEBT_SELFTEST_EXIT=0 SELF-TEST 23/23
```

The independent count (script `C:/temp/v72-p84/84-04-pre.py`) split the committed sitting record on `## R84-`
headings, kept the last section per P84 number (follow-ups `R84-NNa` included) and counted selections starting
`Decline`: 0 of 16. SIT84 `--check-record` tally: `ACCEPT 16`, `DECLINE 0`, `ROUTE85 0`, `ROUTE86 0`, `SECTIONS 16`,
`UNRULED 0`, `PROBLEMS 0`. `--routes` printed no ROUTE line and `ROUTES 0`.

The record: four `**Ruling:** R84-0n` lines unchanged, four `**State:** RETIRED` (each of R84-01..R84-04's last
section starts `Accept`); the draft-state wording removed; a disclosure that retirement is by ruling only; `## Measured
at` names parent `702e7882fd1ccf1279e39f48782fe8dfb5eacd01`. No selection line and no quoted selection text.

| Run | Exit | Last lines |
|-----|------|------------|
| DEBT72 `--check-record ... --sitting ...` before commit | 0 | `RETIRED 4 OPEN 0`, `ITEMS 4`, `PROBLEMS 0` |
| DEBT72 `--check-record ... --sitting ...` at C84-D2 | 0 | `RETIRED 4 OPEN 0`, `ITEMS 4`, `PROBLEMS 0` |
| DEBT72 `--measure` at C84-D2 | 0 | FIGURE lines equal `84-02-expected-figures.txt`: `MEASURE_EQUAL` |

Task 1 verify: sitcheck exit `0`, `UNRULED 0`, `PROBLEMS 0`, `ROUTES 0`, `INDEPENDENT_ROUTES 0`, `MEASURE_EQUAL`,
`RECORD_IS_HEAD`, name-status `M .planning/v7.2-RECORD-DEBT-RULINGS.md`, post exit `0`, `ITEMS 4`, `PROBLEMS 0`,
selection-line count `0`, State-line count `4`, draft-state count `0`.

## Task 2: routing

ROUTE lines: none (`ROUTES 0`). The script `C:/temp/v72-p84/84-04-route.py` asserted the invariants before and after
writing and printed `ROUTED 0`. Its one edit appends a sentence to the REQUIREMENTS.md § Enforcement paragraph: the
recurrence test's function names as built (no rename, per 84-01-SUMMARY.md), R-INST clause (b) bounded by the commit
that last set the line (D84-04) as a refinement of the CDREC-01 wording "the commit that added the file", and the
DEBT72 judging modes `--check-draft` and `--check-record <record> --sitting <sitting record>` where CDREC-02 says
`--check`. ROADMAP.md is byte-unchanged.

New ids: none used. CDFIX-04, CDFIX-05 and CDEND-04 (agent pick (not a ruling), from the plan's § Fixed values) were
not needed, so the id-collision `git grep` was not required and was not run.

Task 2 verify: `RM bareLF 0 bareCR 2`, `RQ CR 0`, `ROUTES 0`, `routed by R84-` count `0`, ROADMAP routed-line count
`0`, ticked-CD count `0`, HEAD name-status `M .planning/REQUIREMENTS.md`.

## Task 3: validation

84-VALIDATION.md: `status: approved`, `nyquist_compliant: true`, `wave_0_complete: true`; the map has a Plan column
(84-01..84-04) and names the recurrence test, the shard tests, the add-commit order check, DEBT72 `--check-record`
and `--self-test`, the V71 command, SIT84 `--check-record`, `--self-test` and `--routes`; Wave 0 ticked; the manual
row records the 84-03 sitting held by the orchestrator through its own AskUserQuestion (C84-S); sign-off ticked;
`**Approval:** validation contract complete (84-04); this is not a developer ruling`. No "not applicable" marker.

The add-commit order check, run for the map: test add commit `a9caac1cb3`; `git rev-list <A> | grep -cx <T>` printed
`1` for the add commits of 84-01 (`7baab62ea6`), 84-02 (`57e8cbd529`) and 84-03 (`702e7882fd`) SUMMARY; `DISTINCT`.

Post-VALIDATION recurrence run (`C:/temp/v72-p84/84-04-postval.txt`): exit `0`, `10 passed in 12.12s`.
Post-SUMMARY recurrence run and V71: recorded in `C:/temp/v72-p84/84-04-post.txt` and `84-04-v71.txt` after this
commit (the test reads HEAD, so it cannot be quoted here).

## Hand-off note for the orchestrator's verification step (R-INST, Pitfall 5)

84-VERIFICATION.md and any 84-REVIEW*.md must carry a full UTC instant written after every commit they cite, taken
from `date -u +%Y-%m-%dT%H:%M:%SZ` at writing time, never a `T00:00:00Z` placeholder. The recurrence test
(`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py`)
runs after each such commit (D84-14). No 84-VERIFICATION.md or REVIEW file was written by this plan.

## Deviations from Plan

None in substance. Process notes:

1. The `.exit` file for the pre-commit debt check was first written as `EXIT=0` and rewritten to `0` before the
   commit; the plan's verify reads only the post-commit `.exit`, written as `0`.
2. The Task 2 commit message is the plan's verbatim message ("route declined items to Phases 85/86 ..."), with a
   body line stating `ROUTES 0` and that ROADMAP.md is byte-unchanged.

No requirement box ticked; no tracking helper called; STATE.md, the sitting record, the packet, both checks,
84-CONTEXT.md and every v7.1 record and checker untouched.

## Self-Check: PASSED

`.planning/v7.2-RECORD-DEBT-RULINGS.md`, `.planning/REQUIREMENTS.md` and `PH/84-VALIDATION.md` are at HEAD; commits
`1d6ed5a44f`, `ce511e7d8a` and `442f21e7ab` are in `git log`.
