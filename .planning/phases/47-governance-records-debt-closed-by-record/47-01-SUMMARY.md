---
phase: 47-governance-records-debt-closed-by-record
plan: 01
subsystem: governance-records
tags: [hgov-01, hgov-02, dispatch-rule, debt-disposition]
requires: []
provides:
  - .planning/v6.1-DISPATCH-RULE.md (the v6.1 dispatch rule every later dispatch cites)
  - 47-DEBT-DISPOSITION.md (107 DEBT_ALL ids with disposition and owner)
  - 47-DEBT-ALL-CHECK.py.txt (id-equality and disposition-rule check, --self-test)
affects: [48, 49, 50, 51]
tech-stack:
  added: []
  patterns: [check run by path as .py.txt, in-memory mutation self-test]
key-files:
  created:
    - .planning/v6.1-DISPATCH-RULE.md
    - .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
    - .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-ALL-CHECK.py.txt
  modified: []
decisions:
  - "B11: T-43-12, T-43-14, T-43-52, R5-IN42-01 closed by record at HEAD 209ef83c27; CR43-09 OPEN, owner 48"
requirements: [HGOV-01, HGOV-02]
requirements-completed: [HGOV-01, HGOV-02]
metrics:
  completed: 2026-11-04
  tasks: 3
  files: 3
---

# Phase 47 Plan 01: Governance records (v6.1 dispatch rule, DEBT_ALL disposition) Summary

This plan writes two records and a check. The v6.1 dispatch rule records that the rule-4 exception
has lapsed under Q7, the per-plan permitted-path rule, the always-forbidden set and Q8; the template
is unchanged (blob 6de48d72...a85a7). The DEBT_ALL disposition covers all 107 ids. Four B11 ids are
closed by record after re-verification at HEAD, CR43-09 is re-opened against 48, and B6 and B12 stay
at the 51 gate. The executable check prints `PROBLEMS 0` and `SELF-TEST 5/5`.

Agent-written. It rules on nothing.

## N0

`git status --porcelain | wc -l` printed **268** at start. It printed 268 after each commit and
before the test launch. It reads 269 with this uncommitted SUMMARY.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 | 209ef83c27 | docs(47-01): record the v6.1 dispatch rule (HGOV-01, D47-01) |
| 2 | (none) | outputs in scratchpad only |
| 3 | 9c0c6d8b4d | docs(47-01): record the DEBT_ALL disposition and its id check (HGOV-02, D47-02..04) |

## Task 1

- Verify (run from `exec4701-task1-verify.py` under R47-01): `MISSING [] CR 0`, exit 0.
- Rule-4 quote equals template lines 24-27: `True`. S8: `0 67 True`.
- Template: both `git diff --quiet` checks print `EXIT=0`; `git hash-object` prints
  `6de48d7211c95dfedc017f5e04a99a8aa6ee85a7`.
- The three cited test lines (partition:489, completeness:583, signed_list:251) were re-read at
  HEAD. All three match the pre-registration.

## Task 2: B11 at HEAD 209ef83c27

- Every pre-registered `path:line` printed the pre-registered text. CR43-09: the module performs
  four reads (:420, :593, :788, :838). The read at :420 (`retained.INDEX_NAME` in
  `_expected_package_corpus`, called at :1139 and :1819) is not in the :5-8 list.
- Binding check: `hayes_verify.__file__` is `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
  The venv python count was 0 before and 0 after.
- Run (one background process, `-p tests.aa4_suite_netblock`, no basetemp): final line
  **`84 passed in 4.40s`**. All six node ids PASSED; the parametrized no-delete gate ran 79 cases,
  including `[vars_of_tempfile_os]`.
- Decisions: T-43-12, T-43-14, T-43-52 and R5-IN42-01 are **CLOSED BY RECORD** (owner 47).
  CR43-09 is **OPEN** (owner 48).

## Task 3: check outputs

```
ENTRIES packet=67 record=67 missing=0 extra=0
IDS expanded=107 record=107 missing=0 extra=0 duplicates=0
OWNERS 47 closed: 4; 47 open: 1; 48: 2; 49: 26; 50: 36; 51 gate: 35; 51 gate (no clear owner): 3; total 107
PROBLEMS 0
```

```
m1 caught: id missing: CR40-04
m2 caught: id extra: ZZ-00
m3 caught: D47-03: T-43-13 is not OPEN with Owner 51 gate
m4 caught: missing heading: ## Owner readings (agent reading, not a ruling)
m5 caught: D47-06: GC43-IN-08 is FIXED IN 47 but 43-VALIDATION.md is not in its post-state
SELF-TEST 5/5
```

Both runs exit 0. S8 measurements: the record is `0 344 True` and the check is `0 304 True`; no
tabs; the longest line of the check is 99 columns. The packet is unchanged: diff vs 829a95ebb3 prints
`EXIT=0`. `git diff --quiet 829a95ebb3 HEAD -- src schemas tests pyproject.toml .gitignore` prints
`EXIT=0`.

I also ran an extra scratch probe (`exec4701-poststate-probe.py`, not part of the plan). With the old
name replaced by the new one in memory, `post_state` is True, and the GC43-IN-08 FIXED row raises
no problem. So the record will still pass once plan 47-02 lands.

## Deviations from Plan

- **Stop and resume (rule 13 / S11).** The guard hook denied Task 1's verify one-liner
  (`DENIED: Never touch ../ems from a command.`) because it contains the literal. Developer ruling
  R47-01 "Checks run from script files (Recommended)" (5bd3afac91; plan note 59d5c0eb45) permitted
  running the unchanged one-liner from a scratchpad file. No other command was denied.
- The owner-readings section holds the six (*) readings. GC43-IN-05/07 and CR45-I3 are listed as two
  readings so the count is six.
- No measured figure differed from the pre-registration.

## Known Stubs

None. GC43-IN-08 is OPEN with owner 47 by design, until 47-02 Task 2 (D47-06).

## Self-Check: PASSED

- All three created files exist at HEAD. Both commits are in history: 209ef83c27 and 9c0c6d8b4d.
- `sha256sum CLAUDE.md` prints `0555b210...3ee2`. CLAUDE.md and tests/demo3_run_request_draft.py are
  ` M` and were never staged.
