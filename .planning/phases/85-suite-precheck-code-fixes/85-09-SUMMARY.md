---
phase: 85-suite-precheck-code-fixes
plan: 09
subsystem: suite-precheck
tags: [CDFIX-01, R85-E3, CR85-WR-01, CR85-WR-02, CR85-IN-01, CR85-IN-02, gap-closure]
requires: [85-08]
provides:
  - "scripts/suite_precheck.py: usage check requires a 40-lowercase-hex frozen sha and ASCII-digit N0 (exit 2 before any command); head and porcelain honour git return codes; OSError around the head, porcelain and diff runner calls fails that check"
  - "tests/test_suite_precheck_scripts.py: five gap behaviour tests and GAP_LOAD_BEARING_CASES (5 in-memory load-bearing ids); T collects 36"
affects: [86]
tech-stack:
  added: []
  patterns:
    - "_guarded turns an escaped exception into a compared value, so a pre-fix escape is RED by AssertionError"
    - "disarmed stand-ins neutralise one input (return code zeroed, argument replaced) and call the real main"
key-files:
  created:
    - .planning/phases/85-suite-precheck-code-fixes/85-09-SUMMARY.md
  modified:
    - scripts/suite_precheck.py
    - tests/test_suite_precheck_scripts.py
key-decisions:
  - "Planner pick (not a ruling): the head CHECK line keeps its print-then-compare order; a non-zero rev-parse prints CHECK head then PRECHECK_FAIL head"
  - "Planner pick (not a ruling): a non-zero git status fails porcelain before counting, with no CHECK porcelain line"
requirements-completed: []
requirements-contributed: [CDFIX-01]
duration: 30min
completed: 2026-12-13
---

# Phase 85 Plan 09: Precheck gap closure (CR85-WR-01, WR-02, IN-01, IN-02) Summary

The precheck's verdict now depends on git having answered. A failing `git status` or `git rev-parse`
fails its own check. A malformed frozen sha or a non-ASCII N0 is refused with the usage line and
exit 2 before any command runs. A git that cannot be run ends `PRECHECK_FAIL <check>` with no
traceback. All four were fixed RED first and additively under R85-E3.

## Commits

| Task | Commit | Message |
|---|---|---|
| 1 | 79a66ed0fa | test(85-09): precheck gap legs for CR85-WR-01, WR-02, IN-01, IN-02, RED (CDFIX-01; R85-E3) |
| 2 | 28dfcb427b | fix(85-09): precheck honours git return codes, refuses a non-40-hex frozen sha and a non-ASCII N0, fails closed when git cannot run (CDFIX-01; CR85-WR-01, WR-02, IN-01, IN-02) |

## Findings

| Finding | RED commit | Fixing commit | Named test | Load-bearing id |
|---|---|---|---|---|
| CR85-WR-01 | 79a66ed0fa | 28dfcb427b | test_a_failing_git_status_fails_porcelain | porcelain-rc |
| CR85-WR-02 | 79a66ed0fa | 28dfcb427b | test_a_failing_rev_parse_fails_head; test_a_frozen_sha_that_is_not_40_hex_is_a_usage_error | head-rc; frozen-usage |
| CR85-IN-01 | 79a66ed0fa | 28dfcb427b | test_a_missing_git_fails_its_check_without_a_traceback | git-missing |
| CR85-IN-02 | 79a66ed0fa | 28dfcb427b | test_a_non_ascii_digit_n0_is_a_usage_error | n0-ascii |

Planner picks (not rulings): (1) the head CHECK line keeps print-then-compare order; (2) a non-zero
git status fails porcelain before counting, with no CHECK porcelain line.

CR85-IN-03..08 carry to Phase 86's disposition table per R85-E3; this plan does not fix them.

The 13 existing behaviour tests, the 13 `test_each_precheck_check_is_load_bearing` ids and
`LOAD_BEARING_CASES` are untouched (removed-assert count 0); the change to T is additive plus one
module-docstring bullet.

## Evidence (C:/temp/v72-p85)

Collection at dispatch (85-09-collect.txt): `26 tests collected in 0.13s`.

RED (85-09-red.txt, exit 1): `5 failed, 31 passed in 0.34s`; FAILED = the five gap tests; raw-exception
grep 0; gap load-bearing PASSED 5; existing load-bearing PASSED 13; `NONASCII 0 LONG 0`; forbidden-token
grep 0. E-lines verbatim:

```
E   AssertionError: ['CHECK head aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'CHECK venv 0', 'CHECK porcelain 0', 'CHECK diff 0', 'CHECK conftest 0', 'CHECK dangling DANGLING 0', ...]
E   assert ['PRECHECK_OK'] == ['PRECHECK_FAIL porcelain']
E   AssertionError: ['CHECK head aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'CHECK venv 0', 'CHECK porcelain 2', 'CHECK diff 0', 'CHECK conftest 0', 'CHECK dangling DANGLING 0', ...]
E   assert ['PRECHECK_OK'] == ['PRECHECK_FAIL head']
E   AssertionError: frozen shas not refused: [('', 0, ['CHECK head ', 'CHECK venv 0', 'CHECK porcelain 0', 'CHECK diff 0', 'CHECK conftest 0', 'CHECK dangling DANGLING 0', 'PRECHECK_OK']), ('abc', 1, ['CHECK head ', 'PRECHECK_FAIL head']), ('AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA', 1, ['CHECK head ', 'PRECHECK_FAIL head']), ('gggggggggggggggggggggggggggggggggggggggg', 1, ['CHECK head ', 'PRECHECK_FAIL head']), ('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 1, ['CHECK head ', 'PRECHECK_FAIL head']), ('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 1, ['CHECK head ', 'PRECHECK_FAIL head'])]
E   assert [('', 0, ['CH..._FAIL head'])] == []
E   AssertionError: N0 values not refused: [("'\\xb2'", 'ValueError', []), ("'\\u0663'", 1, ['CHECK head aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'CHECK venv 0', 'CHECK porcelain 2', 'PRECHECK_FAIL porcelain'])]
E   assert [("'\\xb2'", ... porcelain'])] == []
E   AssertionError: git checks not failed closed: [('head', 'FileNotFoundError', []), ('porcelain', 'FileNotFoundError', ['CHECK venv 0']), ('diff', 'FileNotFoundError', ['CHECK porcelain 2'])]
E   assert [('head', 'Fi...orcelain 2'])] == []
```

The ValueError and FileNotFoundError escapes were caught by `_guarded` and appear as compared values
inside the assertions; none escaped.

GREEN (85-09-green.txt, exit 0): `36 passed in 0.23s`

Disarm (85-09-disarm.txt):

```
ARMED porcelain-rc PASSED
DISARMED porcelain-rc AssertionError: ['CHECK head aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'CHECK venv 0', 'CHECK porcelain 0', 'CHECK diff 0', 'CHECK conftest 0', 'CHECK dangling DANGLING 0', 'PRECHECK_OK']
ARMED head-rc PASSED
DISARMED head-rc AssertionError: ['CHECK head aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'CHECK venv 0', 'CHECK porcelain 2', 'CHECK diff 0', 'CHECK conftest 0', 'CHECK dangling DANGLING 0', 'PRECHECK_OK']
ARMED frozen-usage PASSED
DISARMED frozen-usage AssertionError: frozen shas not refused: [('', 1, ['CHECK head ', 'PRECHECK_FAIL head']), ('abc', 1, ['CHECK head ', 'PRECHECK_FAIL head']), ('AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA', 1, ['CHECK head ', 'PRECHECK_FAIL head']), ('gggggggggggggggggggggggggggggggggggggggg', 1, ['CHECK head ', 'PRECHECK_FAIL head']), ('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 1, ['CHECK head ', 'PRECHECK_FAIL head']), ('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 1, ['CHECK head ', 'PRECHECK_FAIL head'])]
ARMED n0-ascii PASSED
DISARMED n0-ascii AssertionError: N0 values not refused: [("'\\xb2'", 0, ['CHECK head aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'CHECK venv 0', 'CHECK porcelain 2', 'CHECK diff 0', 'CHECK conftest 0', 'CHECK dangling DANGLING 0', 'PRECHECK_OK']), ("'\\u0663'", 0, ['CHECK head aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'CHECK venv 0', 'CHECK porcelain 2', 'CHECK diff 0', 'CHECK conftest 0', 'CHECK dangling DANGLING 0', 'PRECHECK_OK'])]
ARMED git-missing PASSED
DISARMED git-missing AssertionError: git checks not failed closed: [('head', 0, ['PRECHECK_OK']), ('porcelain', 0, ['PRECHECK_OK']), ('diff', 0, ['PRECHECK_OK'])]
```

Usage smoke (85-09-usage.txt, exit 2): `usage: suite_precheck.py <frozen sha> <N0>`

Real smoke (85-09-precheck.txt, exit 0); it ran before the fix commit, so porcelain 267 = PORC0 266
plus the then-uncommitted S edit:

```
CHECK head 79a66ed0fac52efeacffe1103fb466bd38d809df
CHECK venv 0
CHECK porcelain 267
CHECK diff 0
CHECK conftest 0
CHECK dangling DANGLING 0
PRECHECK_OK
```

Light (85-09-light.txt, exit 0): `70 passed in 67.22s (0:01:07)`; failed/error/skipped grep 0.
Walk (85-09-walk.txt): `DANGLING 0`.

ruff on S and T: `All checks passed!`. `[0-9a-f]{40}` grep 1; `isdigit` grep 0; scripts/tests/src
name list exactly S and T; `PINNED_DIFF=0`; interpreter
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`; porcelain 266 after each commit.

## Deviations from Plan

- [Rule 3] The Edit tool wrote the `\u00b2`/`\u0663` escapes as literal UTF-8 (NONASCII 4). They were
  restored to ASCII escapes byte-exactly before the RED commit (85-09-ascii-fix.py). RUF015 on
  `list(argv)[0]` was rewritten as `[*list(argv)[:1], str(N0)]`.
- Task 2 acceptance `chdir|^cd ` grep `0`: measured `1`. Orchestrator pick (not a developer ruling):
  accepted as a plan-check defect. The measured value 1 equals the BASE value. The match is the 85-01
  docstring line 7, which states there is no chdir. The tightened grep `os\.chdir|chdir\(|^\s*cd `
  prints no match.

## Self-Check: PASSED
