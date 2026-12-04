---
phase: 70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba
plan: 01
subsystem: governance
tags: [dispatch-rule, dispatch-check, RGOV-01, seam]
requires: []
provides:
  - .planning/v6.7-DISPATCH-RULE.md (v6.7 seam, never-edited set, plan section format, stop sentence)
  - .planning/v6.7-DISPATCH-CHECK.py.txt (milestone-level dispatch check with in-memory self-test)
affects: [70-02, 70-03, 70-04, phases 71-74]
tech-stack:
  added: []
  patterns: [append-only rule with length+sha256 prefix pin, existence judged at pinned base never HEAD]
key-files:
  created:
    - .planning/v6.7-DISPATCH-RULE.md
    - .planning/v6.7-DISPATCH-CHECK.py.txt
  modified: []
decisions:
  - "R70-01..R70-04 and D70-02 encoded exactly (developer rulings; nothing else ruled)"
  - "Agent picks (a)-(e) recorded in the rule's agent-reading section, each an agent pick (not a ruling)"
requirements: [RGOV-01]
metrics:
  completed: 2026-12-04
  tasks: 3
  files: 3
---

# Phase 70 Plan 01: v6.7 Dispatch Rule and Check Summary

The v6.7 dispatch rule (R70-04 Phase 70 seam, never-edited set with the five R70-03 frozen-by-record modules and
the D70-02 v66 package, CLAUDE.md refused per seam under R70-02) and its check, adapted from v6.6, committed alone
as C70-RULE before any v6.7 source edit; self-test 70/70, default run PLANS 4 / PROBLEMS 0.

## Commits

- **C70-RULE** `35b1578a6e89a0cd8e66776323183004418152db` -- `docs(70-01): v6.7 dispatch rule and check (RGOV-01, R70-01..04)`.
  `git show --name-status --format=`:
  ```
  A	.planning/v6.7-DISPATCH-CHECK.py.txt
  A	.planning/v6.7-DISPATCH-RULE.md
  ```
- This SUMMARY, committed alone as `docs(70-01): summary`.

## Start facts (measured at Task 1 start, HEAD `9b4c2253d4d481a97aba74070c28609ebc657701`)

All pre-registered facts matched; none differed.

- `git rev-list HEAD | grep -cx e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1` -> `1`.
- `git diff --name-only e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1 HEAD -- . ':!.planning'` -> 0 lines.
- Base listing (`git ls-tree -r --name-only -z` at e1d67fed21): 3856 paths.
- Glob counts at the base: `src/hayes_verify/aa4_*.py` 8, `demo1a_*.py` 19, `demo1b_*.py` 9, `demo2_*.py` 2,
  `demo3_*.py` 5, `docs/demo1a/*` 24, `docs/demo1b/*` 12, `schemas/demo1a_*` 6, `schemas/demo1b_*` 2,
  `docs/v66_run_package/*` 5.
- Present never-edited paths at the base: 13 of 13 (fixture_package_launcher.py, aa4_sealed_run_record.schema.json,
  .gitignore, v4.1 consumption record, v4.1 audit marker, tests/test_v66_run_package.py, 69-CHECKPOINT-OWNER.md,
  69-CHECKPOINT-GONOGO.md, the five R70-03 modules). `.planning/milestones/v4.1-MILESTONE-AUDIT.md` absent.
- All six R70-04 existing seam paths present at the base; none of the four R70-04 new paths present.
- v6.6 self-test at HEAD: `COVERAGE OK`, `SELF-TEST 58/58`.

## Rule file measurement (= RULE_PREFIX_LENGTH / RULE_PREFIX_SHA256)

- Length 11827 bytes; sha256 `86f3004818c9c0cdb5550a1352fd4b6ddea47ce71f5837f3e600eb03ef57e7b0`; CR 0; tab 0;
  ends with exactly one newline; the only `## Seam -- Phase ` line is `## Seam -- Phase 70`.
- The four `## R70-0N` sections were spliced in from `70-PLAN-RULINGS.md` by bytes (not retyped); each is a
  byte-equal substring of the source (four `True`).
- Both exact seam lines grep to 1; all 16 requirement ids are present in `## Seam per requirement` (16 `True`);
  the 8091-B prefix sha256, `tests/test_v62_closing_packet.py`, `docs/v66_run_package/*` and
  `69-CHECKPOINT-GONOGO.md` each occur.

## Check outputs

Self-test (`./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt --self-test`), exit 0, tail:

```
COVERAGE OK
SELF-TEST 70/70
```

n = 70, equal to the planner count (58 v6.6 cases + 8 never cases for the added glob and paths + 4 new cases).
`grep -c " FAIL$"` -> 0. Required cases present and `ok`: `CLAUDE.md in a Phase 70 plan -> D.seam, not D.never
(R70-02)`, `rule Phase 70 seam parses as R70-04`, `rule Phase 70 seam entry changed -> not pinned`,
`shape heading in a fenced block -> D.heading`, `census Phase 69 plan path -> D.census`, `real Phase 70 seam lists
no never-edited path`, and `never tests/v61_closing_gate.py`, `never tests/v61_closing_packet.py`,
`never tests/v62_closing_gate.py`, `never tests/v62_closing_packet.py`, `never tests/test_v62_closing_packet.py`,
`never tests/test_v66_run_package.py`.

Disarm/restore, in memory (check text read, compiled and exec'd into a dict; no on-disk edit):

```
D.seam armed=['D.seam'] off={D.seam}=[] ok
D.never armed=['D.never'] off={D.never}=['D.dir', 'D.new'] ok
D.heading armed=['D.heading'] off={D.heading}=[] ok
CLAUDE.md in NEVER_PATHS: False
DISARM OK
```

Default run (`./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt`), exit 0, verbatim:

```
PLAN .planning/phases/70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba/70-01-PLAN.md OK
PLAN .planning/phases/70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba/70-02-PLAN.md OK
PLAN .planning/phases/70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba/70-03-PLAN.md OK
PLAN .planning/phases/70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba/70-04-PLAN.md OK
PLANS 4
PROBLEMS 0
```

v6.6 check after the new files were written: `COVERAGE OK`, `SELF-TEST 58/58` (v6.6 files untouched).

## SC1 ordering and scope evidence

- `git diff --quiet e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1 35b1578a6e -- src tests docs schemas scripts CLAUDE.md .gitignore`
  -> exit 0.
- `git log --format=%H --reverse e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1..HEAD -- src tests docs` -> prints nothing
  (0 lines) after C70-RULE: no v6.7 source commit exists yet, so the check precedes every source edit.
- Porcelain count: 266 before (PORC0), 267 after Task 1, 268 before C70-RULE, 266 after C70-RULE; 266 expected
  after this SUMMARY commit.

## Rulings and agent picks

R70-01, R70-02, R70-03, R70-04 and D70-02 are the developer's rulings; this plan encodes them and nothing else was
ruled. Every other choice is an agent pick (not a ruling):

- (a) agent pick (not a ruling): check file name `.planning/v6.7-DISPATCH-CHECK.py.txt` and base `e1d67fed21`.
- (b) agent pick (not a ruling): "the DEMO-1A/1B chain" read as v6.6's R65-02 set (the 45 pinned files as globs and
  paths, `docs/demo1a/**`, `docs/demo1b/**`, `schemas/demo1a_*`, `schemas/demo1b_*`).
- (c) agent pick (not a ruling): RGATE-01..03 get the same "seam to be appended verbatim by ruling before that
  phase's first plan" line though R70-01's option text does not name RGATE. **Item for the developer.**
- (d) agent pick (not a ruling): the prefix pin covers the whole rule file as written by this plan (11827 bytes).
- (e) agent pick (not a ruling): two v6.7 self-test cases beyond the v6.6 set (fenced heading -> D.heading;
  Phase 69 plan path -> D.census).
- Executor picks within the plan's latitude, agent pick (not a ruling): the never-case line map adds `"tests/": 2`
  so test paths sit on the tests line (v6.6 defaulted them to docs); the v6.6 case names `rule appended Phase 66
  seam -> no problem` and `rule duplicated Phase 65 seam heading -> R.seam` became `rule appended free-phase seam ->
  no problem` and `rule duplicated Phase 70 seam heading -> R.seam` (the latter must name a phase the v6.7 seam regex
  accepts to stay meaningful); the changed-tail case inserts `` `x.py` `` at the start of the Phase 70 `- new: `
  line.

## Deviations from Plan

None beyond the executor picks listed above; no Rule 1-4 deviation, no STOP.

## Known Stubs

None.

## Self-Check: PASSED

- `.planning/v6.7-DISPATCH-RULE.md` and `.planning/v6.7-DISPATCH-CHECK.py.txt` exist and are committed in
  `35b1578a6e`, which carries exactly those two `A` paths.
