---
phase: 84-records-recurrence-check-disposition-sitting
plan: 01
subsystem: planning-records
tags: [CDREC-01, recurrence-check, frontmatter, R-SUM, R-VAL, R-INST, shard-1]
requires: []
provides:
  - "tests/test_planning_record_frontmatter.py: R-SUM, R-VAL, R-INST over committed history, floor 84"
  - "in-memory load-bearing legs over real values at the v7.1 close commit 7a31b0fd21"
  - "shard-1 and estimates entries for the new file"
affects: [84-02, 84-03, 84-04, 85, 86]
tech-stack:
  added: []
  patterns:
    - "judge(commit, floor, rules, overlay): rules tuple, legs take rules=RULES as a defaulted keyword"
    - "one git log history pass plus batched cat-file; tree from walk_blobs/read_blob_bytes"
key-files:
  created:
    - tests/test_planning_record_frontmatter.py
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-01-SUMMARY.md
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
key-decisions:
  - "R-INST (b) uses the setter search of D84-04, a refinement of the CDREC-01 text"
requirements-completed: [CDREC-01]
duration: 40min
completed: 2026-12-12
---

# Phase 84 Plan 01: Forward recurrence check (CDREC-01) Summary

**`tests/test_planning_record_frontmatter.py` judges every phase >= 84 over committed blobs for
R-SUM (requirements-completed flow list, ids checked at the SUMMARY's add commit), R-VAL (passed
phase has a compliant VALIDATION) and R-INST (a/b/c instants), and each rule is shown load-bearing
in memory over the real v7.1 values at `7a31b0fd21`.**

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | `a9caac1cb3` test(84-01): forward recurrence check R-SUM/R-VAL/R-INST, floor 84 (CDREC-01) | `A tests/test_planning_record_frontmatter.py` |
| 2 | `30a6c959fa` chore(84-01): shard-1 and estimates entries for the recurrence check (CDREC-01) | `M tests/suite_estimates.json`, `M tests/suite_shards.json` |
| 3 | this commit, docs(84-01): summary | `A 84-01-SUMMARY.md` |

The test file's add commit (`a9caac1cb3`) precedes this SUMMARY's add commit; this SUMMARY is the
first file the test judges (D84-13, D84-14).

## Decisions honoured (verbatim from 84-CONTEXT.md)

D84-01. R-SUM uses two keys. `requirements-completed: [...]` lists only the requirements a plan finished. An optional `requirements-contributed: [...]` lists the ones it only contributed to. Both are flow lists, with no free text and no inline `#` comment. Every id must exist in `.planning/REQUIREMENTS.md` at that commit and appear in the plan's own `requirements:` list. The free-text "contributes; not complete" form is not allowed from phase 84 on.

D84-02. R-VAL covers every passed phase, with no exemption by kind. Every phase N >= 84 whose committed VERIFICATION is `status: passed` must have `<N>-VALIDATION.md` with `status` other than `draft`, `nyquist_compliant: true` and `wave_0_complete: true`. This includes record-only phases such as 84. Their validation map names the `.py.txt` checks and the recurrence test. There is no "not applicable" marker.

D84-03. R-INST clause (c) checks every cited sha. A `verified:`/`reviewed:` instant must not be earlier than the committer time of every 10-40-hex sha that the file's body cites and that resolves. This is not limited to the newest cited sha.

D84-04. R-INST clause (b) is bounded by the commit that last set the line. The upper bound is the committer time of the latest commit that changed that `verified:`/`reviewed:` line (for example via `git log -L` or a pickaxe on the line), not of the commit that added the file. A re-verification that rewrites VERIFICATION.md is then judged correctly. Clause (a) is unchanged: the instant is a full ISO-8601 instant and does not end in `T00:00:00Z`.

D84-05. The test reads HEAD blobs. It follows the `tests/test_demo3_debt_records.py:1143-1180` pattern. Uncommitted in-flight files are not judged, and the end suite reads its frozen commit.

D84-13 (84-01 part). 84-01 (executor): the recurrence test file alone. It includes: an estimates entry from the file's single-file run, assigned to the lowest shard (shard-1, 545.67 s), by SUITE-SHARD-PROCEDURE.md § "A new test file between measurements"; the D5GOV-01 verify-set four. Its test commit comes before `84-01-SUMMARY.md`, and that SUMMARY is the first file the test judges.

D84-14. The recurrence test is in every verify set that commits a record. Every v7.2 plan that writes a SUMMARY, VALIDATION, VERIFICATION or REVIEW names `tests/test_planning_record_frontmatter.py` in its verify set. It runs after that commit, because the test reads HEAD.

## Test names (REQUIREMENTS § Enforcement)

No rename; the names are those of 84-CONTEXT § Claude's Discretion and the plan (10 collected):

- `test_new_summaries_carry_a_requirements_completed_list`
- `test_closed_new_phases_have_a_compliant_validation`
- `test_new_verified_and_reviewed_instants_are_real`
- `test_the_recurrence_floor_is_pinned`
- `test_r_sum_is_load_bearing`
- `test_r_val_is_load_bearing`
- `test_r_inst_is_load_bearing[a]`, `[b]`, `[c]`
- `test_the_floor_is_load_bearing`

R-INST clause (b) uses the setter search (D84-04): the upper bound is the committer time of the
latest commit in the path's history whose `verified:`/`reviewed:` line value differs from the
next-older version. This refines the CDREC-01 text "the commit that added the file", recorded here
under REQUIREMENTS § Enforcement.

## Agent picks (not rulings)

- agent pick (not a ruling): problem strings take the form `<rule_id> <path>: <message>`; R-INST
  messages begin `(a)`, `(b)` or `(c)`; R-SUM kinds are `form:`, `not-in-requirements:` and
  `not-in-plan:`.
- agent pick (not a ruling): an unparseable instant is reported by (a) and also by (b) and (c)
  (fail closed), so dropping one clause does not hide it.
- agent pick (not a ruling): a primary `<N>-VERIFICATION.md` / `<N>-REVIEW.md` with zero or several
  key lines is an (a) problem.
- agent pick (not a ruling): the judged R-INST set is the `<N>-VERIFICATION*` / `<N>-REVIEW*` `.md`
  names (prefix match); the coarse count in the floor test is the substring match `-VERIFICATION`
  or `-REVIEW` over `.md` names, so a differently-prefixed record name in a dir >= 84 turns the
  floor test red instead of escaping.
- agent pick (not a ruling): the overlay plants put `requirements-completed` text at the real
  `83-06-SUMMARY.md` path; the `[CLEND-09]` plant shows `not-in-requirements` (it also shows
  `not-in-plan`, which is correct, so the leg asserts presence of the named kind).
- agent pick (not a ruling): the estimates entry takes the official single run (12.47 s); an earlier
  development run (11.82 s) is not used.

## Verification (verbatim)

Disarm (`C:/temp/v72-p84/84-01-disarm.txt`, in memory, script `C:/temp/v72-p84/84-01-disarm.py`):

```
DISARM sum PRESENT 24 DROPPED 0
DISARM val PRESENT 3 DROPPED 0
DISARM inst_a PRESENT 5 DROPPED 0
DISARM inst_b PRESENT 2 DROPPED 0
DISARM inst_c PRESENT 6 DROPPED 0
```

Legs (`C:/temp/v72-p84/84-01-legs.txt`, each rule replaced by a no-op in a copy of RULES):

```
LEG sum RED AssertionError
LEG val RED AssertionError
LEG inst_a RED AssertionError
LEG inst_b RED AssertionError
LEG inst_c RED AssertionError
```

No problem fell outside the pre-registered target files (the script printed no EXTRA line).

| Run | Exit | Summary line |
|-----|------|--------------|
| single (Task 1) | 0 | `10 passed in 12.47s` |
| collect-only (Task 1) | 0 | `10 tests collected in 0.13s` |
| t2: partition + six-tools (Task 2) | 0 | `56 passed in 21.94s` |
| light set (Task 3) | 0 | `99 passed in 94.81s (0:01:34)` |
| heavy: crash matrix (Task 3) | 0 | `696 passed in 273.15s (0:04:33)` |

Light = 10 + 89. ruff on the new file: `All checks passed!`. Forbidden-fragment grep `0`;
working-tree-read grep `0`; `walk_blobs(` present.

Estimates entry as written (`tests/suite_estimates.json`):

```
    {
      "path": "tests/test_planning_record_frontmatter.py",
      "seconds": 12.47,
      "summary_line": "10 passed in 12.47s"
    },
```

Shard-1: file inserted after `tests/test_demo5_semantics_table.py`; `collected` 311 -> 321;
`unsharded_collected` 10005 -> 10015; `seconds` stays 545.67.

V71 command (`C:/temp/v72-p84/84-01-v71.txt`):

```
V71_DIFF=0
38
FROZEN_DIFF=0
```

All pre-registered figures matched; none was measured before the check.

## Deviations from Plan

None - plan executed exactly as written. Ticks nothing; no tracking helper called.

## Threat notes

T-84-11 (accepted): the history pass has no `--full-history`; the branch is linear since v7.2
opened.

## Self-Check: PASSED

`tests/test_planning_record_frontmatter.py`, `tests/suite_shards.json` and
`tests/suite_estimates.json` are at HEAD; commits `a9caac1cb3` and `30a6c959fa` exist.
