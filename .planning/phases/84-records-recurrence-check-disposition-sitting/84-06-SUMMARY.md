---
phase: 84-records-recurrence-check-disposition-sitting
plan: 06
subsystem: planning-records
tags: [CDREC-01, gap-closure, recurrence-check, R84-E2]
requires:
  - phase: 84-05
    provides: "recurrence test with parsed midnight, coarse_verification and the floor guards (68f4c80464)"
  - phase: 84-review-gaps
    provides: "84-REVIEW-GAPS.md CR84G-CR-01, CR84G-WR-01, CR84G-IN-01 (96baee3596); execution ruling R84-E2 (26b4e71c82)"
provides:
  - "R-INST (a) judges midnight in the value's own offset or in UTC; plant inst-midnight-utc-in-offset (CR84G-CR-01)"
  - "the floor test counts passed VERIFICATIONs from frontmatter via coarse_verification (CR84G-WR-01)"
  - "84-VALIDATION.md recurrence row records the 84-06 fix commits"
affects: [84-verification, 85]
tech-stack:
  added: []
  patterns:
    - "one definition of passed: the floor count and the judged count both read frontmatter"
    - "before/after evidence for a test-body change by an in-memory probe that runs the real test over a simulated HEAD"
key-files:
  created:
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-06-SUMMARY.md
  modified:
    - tests/test_planning_record_frontmatter.py
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-VALIDATION.md
key-decisions:
  - "H1-H6 applied as the plan names them; each is an agent pick (not a ruling)"
  - "CR84G-IN-01 not fixed; carried to Phase 85 under R84-E2"
requirements-completed: [CDREC-01]
duration: 35min
completed: 2026-12-12
---

# Phase 84 Plan 06: Gap closure of CR84G-CR-01 and CR84G-WR-01 Summary

**R-INST (a) now refuses a UTC-midnight placeholder written in any offset (`2026-12-09T19:00:00-05:00`), proved by
the plant `inst-midnight-utc-in-offset`, which was RED at BASE by its AssertionError and is GREEN. The floor test now
counts passed VERIFICATIONs from frontmatter through `coarse_verification`, so a correctly judged `status: "passed"` or
a `gaps_found` report that quotes `status: passed` no longer turns it red. Its equality and unknown-status guards still
fire.**

## Commits

| Step | Commit | Message | Name-status |
|------|--------|---------|-------------|
| Task 1 (CR84G-CR-01) | `fa70ee54e4` | fix(84-06): R-INST (a) judges midnight as the UTC instant too (CDREC-01; CR84G-CR-01) | `M tests/test_planning_record_frontmatter.py` |
| Task 2 (CR84G-WR-01) | `5024138c03` | fix(84-06): floor test counts passed VERIFICATIONs from frontmatter (CDREC-01; CR84G-WR-01, R84-E2) | `M tests/test_planning_record_frontmatter.py` |
| Task 3 (VALIDATION) | `ad335e065f` | docs(84-06): validation recurrence row records the 84-06 fix commits (CR84G-CR-01, CR84G-WR-01) | `M PH/84-VALIDATION.md` |
| Task 3 (SUMMARY) | this commit | docs(84-06): summary | `A PH/84-06-SUMMARY.md` |

PH = `.planning/phases/84-records-recurrence-check-disposition-sitting`. BASE `5295e59566` (PLANS `76880cda9f`, plan
sha256 `87c55a9f51fd92941a34862163bf2f38c35612298cee21a668f6890f9be9a4a0`, matched at dispatch). Porcelain after
every commit: 266 (PORC0 266).

## Ruling carried out

R84-E2, selection (verbatim): "Gap plan 84-06 now (Recommended)". Option text (verbatim): "Stop before verification.
Next, /gsd-plan-phase 84 --gaps closes CR84G-CR-01 additively: it also tests the UTC instant and adds an
inst-midnight-utc-in-offset plant. The plan also replaces the WR-01 text-count line with a coarse_verification count;
this ruling authorises that one assertion change. Then verify. IN-01 goes to Phase 85."

| Finding | Requirement | Decision | Closed by |
|---------|-------------|----------|-----------|
| CR84G-CR-01 | CDREC-01 (R-INST bullet) | D84-04 clause (a) | `is_midnight` also judges `moment.astimezone(UTC)`; plant `inst-midnight-utc-in-offset`; docstrings corrected |
| CR84G-WR-01 | CDREC-01 (Floor bullet) | D84-02 | `coarse_passed = coarse_verification(head, FIRST_CHECKED_PHASE)[0]`; body-substring scan removed; `assert judged["val"] == coarse_passed` byte-identical |
| CR84G-IN-01 | - | - | NOT fixed: "IN-01 goes to Phase 85" (R84-E2) |

## Agent picks

- H1, `from datetime import UTC, datetime` and `moment.astimezone(UTC)`; only the `return` line of `is_midnight` replaced by an `any(...)` over `(moment, moment.astimezone(UTC))`: agent pick (not a ruling).
- H2, the new plant appended as the last tuple of `inst_plants`, after `inst-midnight-tenths-Z`: agent pick (not a ruling).
- H3, WR-01 edit shape (chained zero drops `coarse_passed`; loop header `for path in tree_at(head):`; two scan lines deleted; one new line before `assert judged["sum"] == coarse_summaries`; the 84-05 guard lines untouched, so `coarse_verification` is called twice): agent pick (not a ruling).
- H4, WR-01 evidence by the scratch probe `C:/temp/v72-p84/84-06-floor-probe.py`, no new test statement: agent pick (not a ruling).
- H5, only the recurrence-test row of 84-VALIDATION.md changes: agent pick (not a ruling).
- H6, `requirements-completed: [CDREC-01]`; no box ticked: agent pick (not a ruling).

## Pre-registered figures (orchestrator / planner vs executor)

Reproduced at BASE `5295e59566` before any edit.

| Figure | Pre-registered | Executor |
|--------|----------------|----------|
| RECUR whole file | `10 passed`, exit 0 | `10 passed in 16.03s`, exit 0 |
| DEBT72 `--self-test` | `SELF-TEST 24/24`, exit 0 | `SELF-TEST 24/24`, exit 0 |
| SIT84 `--self-test` | `SELF-TEST 39/39` | `SELF-TEST 39/39`, exit 0 |
| SIT84 `--check-record ... --packet PACKET` last seven lines | `ACCEPT 16`, `DECLINE 0`, `ROUTE85 0`, `ROUTE86 0`, `SECTIONS 16`, `UNRULED 0`, `PROBLEMS 0` | identical, exit 0 |
| porcelain | 266 | 266 |
| DEBT72 `--check-record REC72 --sitting PH/84-SITTING-RULINGS.md` | `RETIRED 4 OPEN 0`, `ITEMS 4`, `PROBLEMS 0` | identical, exit 0 |
| `hayes_verify.__file__` | this repository's src | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` |
| current `is_midnight("2026-12-09T19:00:00-05:00")`; suffix match | `False`; `False` | `False`; `False` |
| proposed rule on the seven values | `True`, `True`, `True`, `True`, `False`, `True`, `False` | identical |
| `judge(HEAD, 84)` current = proposed | 0 problems; `{'sum': 5, 'val': 0, 'inst_a': 2, 'inst_b': 2, 'inst_c': 2}`; unjudged `[]` | identical; new `[]`, gone `[]` |
| `judge(PINNED, 79)` current = proposed | 56 problems; `{'sum': 24, 'val': 5, 'inst_a': 10, 'inst_b': 10, 'inst_c': 10}`; unjudged `[83-REVIEW-RULINGS.md path]`; new `[]`, gone `[]`; inst_a files = `INST_TARGETS["a"]` `True` | identical |
| plant `inst-midnight-utc-in-offset`, only inst_a at PINNED/79 | current not caught; proposed caught, every problem `": (a) "` | identical |
| control `2026-12-10T00:00:01.000Z` | not caught under both | identical |
| floor probe at FIX1 / after | see Floor probe below | identical line for line |
| ruff on RECUR | `All checks passed!` | `All checks passed!` at FIX1 and FIX2 |
| RECUR line endings; longest line | 0 CR; 99 | 0 CR; 99 |

Rehearsal output, `C:/temp/v72-p84/84-06-rehearsal.txt` (exit 0):

```
current is_midnight 2026-12-09T19:00:00-05:00 False endswith False
proposed 2026-12-09T19:00:00-05:00 True
proposed 2026-12-10T00:00:00.000Z True
proposed 2026-12-10T00:00:00-00:00 True
proposed 2026-12-10T00:00:00.0Z True
proposed 2026-12-10T00:00:01.000Z False
proposed 2026-12-10T00:00:00+05:00 True
proposed 2026-12-12T20:37:34Z False
HEAD/84 current 0 {'sum': 5, 'val': 0, 'inst_a': 2, 'inst_b': 2, 'inst_c': 2} []
HEAD/84 proposed 0 {'sum': 5, 'val': 0, 'inst_a': 2, 'inst_b': 2, 'inst_c': 2} []
HEAD/84 new [] gone []
PINNED/79 current 56 {'sum': 24, 'val': 5, 'inst_a': 10, 'inst_b': 10, 'inst_c': 10} ['.planning/phases/83-end-suite-disposition-closure/83-REVIEW-RULINGS.md']
PINNED/79 proposed 56 {'sum': 24, 'val': 5, 'inst_a': 10, 'inst_b': 10, 'inst_c': 10} ['.planning/phases/83-end-suite-disposition-closure/83-REVIEW-RULINGS.md']
PINNED/79 new [] gone []
proposed inst_a == INST_TARGETS[a] True
plant 2026-12-09T19:00:00-05:00 current not caught all (a) []
plant 2026-12-09T19:00:00-05:00 proposed caught all (a) ['inst_a .planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md: (a) reviewed: 2026-12-09T19:00:00-05:00 is not an instant']
control 2026-12-10T00:00:01.000Z current not caught all (a) []
control 2026-12-10T00:00:01.000Z proposed not caught all (a) []
```

## RED (verbatim)

`C:/temp/v72-p84/84-06-recur-red.txt`, node `test_r_inst_is_load_bearing[a]` with only the plant added, exit 1,
`1 failed in 9.46s`, label grep 1, error-class grep 0:

```
E           AssertionError: plants not caught: ['inst-midnight-utc-in-offset']
```

## GREEN

| Run | Exit | Line |
|-----|------|------|
| RED node id after the fix (`84-06-recur-green.txt`) | 0 | `1 passed in 8.92s` |
| RECUR whole file at FIX1 (`84-06-recur-file1.txt`) | 0 | `10 passed in 15.04s` |
| RECUR `--collect-only` at FIX1 | 0 | `10 tests collected in 0.21s` |
| ruff RECUR at FIX1 (this file only, no `--fix`) | 0 | `All checks passed!` |
| RECUR whole file at FIX2 (`84-06-recur-file2.txt`) | 0 | `10 passed in 15.93s` |
| RECUR `--collect-only` at FIX2 | 0 | `10 tests collected in 0.18s` |
| ruff RECUR at FIX2 | 0 | `All checks passed!` |
| line-length regression gate (`84-06-e501.txt`) | 0 | `8 passed in 42.18s` |
| Light set (84-05 Task 3 command, `84-06-light.txt`) | 0 | `99 passed in 91.80s (0:01:31)` |
| RECUR after the VALIDATION commit (`84-06-postval.txt`) | 0 | `10 passed in 12.84s` |

Removed lines BASE..FIX1: exactly Fixed-values lines 1-4. Removed lines FIX1..FIX2: exactly lines 5-8. Removed-assert
count BASE..HEAD 0; pinned-constant diff count 0; `astimezone(UTC)` 1; `in any zone` 0;
`value.endswith(PLACEHOLDER_SUFFIXES)` 1; substring scan 0; the byte-identical `assert judged["val"] == coarse_passed`
line 1; forbidden-fragment greps 0 and 0; `SHARDS_DIFF=0`.

RECUR single-file runtime: `10 passed` in 15.04 s (FIX1), 15.93 s (FIX2) and 12.84 s (after the VALIDATION commit),
beside the 84-01 estimate of 12.47 s in `tests/suite_estimates.json` (not edited).

## Floor probe (verbatim)

`C:/temp/v72-p84/84-06-floor-before.txt`, at FIX1, exit 0:

```
floor bare-passed (control) PASS
floor quoted-passed FAIL assert judged["val"] == coarse_passed
floor gaps_found-body-quotes-passed FAIL assert judged["val"] == coarse_passed
floor unknown-complete FAIL assert unknown == []
floor disarm(raw passed_phases) quoted-passed FAIL assert judged["val"] == passed
floor real-head PASS
```

`C:/temp/v72-p84/84-06-floor-after.txt`, after the edit, exit 0:

```
floor bare-passed (control) PASS
floor quoted-passed PASS
floor gaps_found-body-quotes-passed PASS
floor unknown-complete FAIL assert unknown == []
floor disarm(raw passed_phases) quoted-passed FAIL assert judged["val"] == coarse_passed
floor real-head PASS
```

The two WR-01 shapes move from FAIL to PASS. The unknown-status guard and the equality guard still fire.

## Rules added

- RULE 1: R-INST (a) refuses a value that is midnight as a UTC instant, in any offset -> CR84G-CR-01
- RULE 2: the floor test counts passed VERIFICATIONs from frontmatter via coarse_verification, not a body substring -> CR84G-WR-01

## Pin census

Re-run at BASE into `C:/temp/v72-p84/84-06-pins.txt`: `64-WOUT-EDITS.json` 0 occurrences of
`test_planning_record_frontmatter`; `tests/test_ems_v2_output_regen.py` 0; references only
`tests/suite_shards.json:24` and `tests/suite_estimates.json:86` (not edited). The RECUR blob id
`119afeb4b5...` and sha256 `ac4a82bf61...` (full, 10 and 16 characters) each occur in one tracked file: 84-06-PLAN.md
itself. The plan was committed at PLANS `76880cda9f`, after the planner's census at `1640428ea9`, so this is the plan
quoting its own census and not a new pin. No other tracked file pins them.

## Carried, not fixed

- CR84G-IN-01 (`PLACEHOLDER_SUFFIXES` is dead weight in `rule_inst_a`) is NOT fixed. It goes to Phase 85 under R84-E2
  ("IN-01 goes to Phase 85"). The constant and the `value.endswith(PLACEHOLDER_SUFFIXES)` line are byte-identical.
- 84-REVIEW.md WR-01..07 and IN-01..05 remain carried to Phase 85 under R84-E1.

## Observation (reported, not fixed)

The rule also flags local-clock midnight in a non-zero offset, such as `2026-12-10T00:00:00+05:00`. This is unchanged
since 84-05 and fails closed. The review calls it harmless.

## Hand-off note for the orchestrator's verification step

This note supersedes disclosure (i) of 84-05-SUMMARY.md.

- After 84-06, a VERIFICATION spelled `status: "passed"`, or a `gaps_found` report whose body quotes `status: passed`,
  no longer fails the floor test.
- 84-VERIFICATION.md and any 84-REVIEW*.md carry a full UTC instant from `date -u +%Y-%m-%dT%H:%M:%SZ`, written after
  every commit they cite. Never use midnight in any spelling or offset.
- A secondary REVIEW/VERIFICATION file carries its `reviewed:`/`verified:` key.
- The VERIFICATION status is one of passed, gaps_found, human_needed.
- The recurrence test runs after each such commit (D84-14).

## Deviations from Plan

None. The plan was executed as written. The pin-census hits for the RECUR blob id and sha256 are in 84-06-PLAN.md
itself. Pin census above explains why this is not a new pin, so no STOP was raised.

No denied command and no forbidden command was attempted. No requirement box was ticked, and no tracking helper was
called. STATE.md, ROADMAP.md, REQUIREMENTS.md, DEBT72, SIT84, the sitting record, the packet, REC72, 84-CONTEXT.md,
84-05-SUMMARY.md and every v7.1 record and checker are untouched. No VERIFICATION or REVIEW file was written.

## Self-Check: PASSED

The test file and 84-VALIDATION.md are at HEAD with the edits above. Commits `fa70ee54e4`, `5024138c03` and
`ad335e065f` are in `git log`. The post-SUMMARY recurrence run, both self-tests and the V71 command are recorded after
this commit in `C:/temp/v72-p84/84-06-post.txt`. The test reads HEAD, so this file cannot quote them.
