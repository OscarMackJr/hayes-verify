---
phase: 90-inspection-screens
plan: 03
subsystem: demo6-console
tags: [RCVIEW-01, D90-03, CR89G-IN-02, R90-P1]
requires:
  - "90-02: server collects 46, pages 22; shard-6 1914 / unsharded 10318; pages.EXPLANATIONS 31"
provides:
  - "src/hayes_verify/demo6_console_records.py: import unicodedata, CONSOLE_APPROVER_INVALID, _has_control_or_format, approver_problem"
  - "src/hayes_verify/demo6_console.py: approve_review calls records.approver_problem"
  - "src/hayes_verify/demo6_console_server.py: 422 field error APPROVER_CHARACTER_ERROR, value not echoed"
  - "src/hayes_verify/demo6_console_pages.py: APPROVER_CHARACTER_ERROR and the CONSOLE_APPROVER_INVALID explanation"
  - "tests: 4 new tests (records 1, core 2, server 1), result-code pin 24, four closure pins gain unicodedata; shard-6 1918, unsharded 10322"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "approver check by Unicode category (Cc, Cf) in the core; the adapter's extra tops unchanged"
key-files:
  created:
    - .planning/phases/90-inspection-screens/90-03-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console_records.py
    - src/hayes_verify/demo6_console.py
    - src/hayes_verify/demo6_console_pages.py
    - src/hayes_verify/demo6_console_server.py
    - tests/test_demo6_console_records.py
    - tests/test_demo6_console_core.py
    - tests/test_demo6_console_server.py
    - tests/test_demo6_console_boundary.py
    - tests/suite_shards.json
key-decisions:
  - "Developer ruling R90-P1 applied: the Cc/Cf check lives in demo6_console_records with unicodedata"
  - "Disclosures 2-5 of 90-03-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCVIEW-01]
duration: about 30 min
completed: 2026-12-17
---

# Phase 90 Plan 03: Approver Cc/Cf refusal Summary

An approver name that holds an invisible or control character is now refused. The core check
`records.approver_problem` refuses any character whose `unicodedata.category` is `Cc` or `Cf` with the new code
`CONSOLE_APPROVER_INVALID`. Over HTTP the refusal is a 422 field error beside the approver input, and the refused value
is not echoed back. Under R90-P1, `unicodedata` is imported only by the core module `demo6_console_records`. Exactly
four closure pins gain it, and `ADAPTER_EXTRA_TOPS` is unchanged.

BASE = `621c2a56ce63f120efc75de3bd770017f51f9df3`. Plan commit cc2e57f13d, plan sha256
`ad84d5c9c08e18db278830fe6e0b12c9f1630887f5c1af4e240a2202fc8ff277` (confirmed before Task 1).
`grep -c "port == 80" src/hayes_verify/demo6_console_server.py` printed `1`.

## Commits

| Commit | Kind | Content |
|---|---|---|
| c4980641a0 | test (Task 1, RED) | `CONSOLE_APPROVER_INVALID` (RESULT_CODES 24), inert `_has_control_or_format` (`return False  # 90-03 skeleton`), `approver_problem`, `APPROVER_CHARACTER_ERROR` and explanation (EXPLANATIONS 32), 4 RED tests, result-code test 23 -> 24, shard row |
| 6573ebe205 | fix (Task 2) | `import unicodedata` and the category check in records, `approve_review` via `records.approver_problem`, server 422 re-render, four closure pins gain `unicodedata` |
| (this commit) | docs | 90-03-SUMMARY.md |

`git show --name-status --format=`: c4980641a0 lists exactly `M` of the two modules, three test files and
`tests/suite_shards.json`. 6573ebe205 lists exactly `M` of `demo6_console.py`, `demo6_console_records.py`,
`demo6_console_server.py` and `tests/test_demo6_console_boundary.py`.

## Decision honoured (verbatim from 90-CONTEXT.md)

- **D90-03: CR89G-IN-02. The approver check refuses** any character whose `unicodedata.category` is `Cc` or `Cf`
  (for example zero-width space, RLO, `\x01`). The refusal is a field error beside the input. Named test, RED first.

## Developer ruling R90-P1 (quoted from 90-CHECKPOINT-PLAN-RULINGS.md; a developer ruling, not an agent pick)

**Question as asked:** "R90-P1: D90-03 (refuse approver names containing Cc/Cf characters) needs the `unicodedata`
module, a new import top, and R89-P1 says a new top is a STOP. How should it be done?"

**Selection (verbatim):** "unicodedata in core (Recommended)"

**Effect:**
- The Cc/Cf approver check lives in the core, in `demo6_console_records` or another core module the plan names, and
  imports `unicodedata`.
- `ADAPTER_EXTRA_TOPS` stays exactly `{"html","http","urllib"}`, so R89-P1 is unchanged.
- Each core or downstream closure/tops pin that gains `unicodedata` is named in the plan, and is updated in the same
  plan, with that pin's figure stated.

How it was applied: the check is in `demo6_console_records`. `str.isprintable` is not used anywhere. `unicodedata`
appears in no server, pages or adapter source (count 0 in each). The schema `schemas/console_approval.schema.json` is
not edited.

## Agent picks (Q8), not rulings

These are Disclosures 2-5 of 90-03-PLAN.md.

2. **A new code.** This is agent pick (Q8), not a ruling. `CONSOLE_APPROVER_INVALID` is added to
   `records.RESULT_CODES` (pin 23 -> 24), with a pages explanation, so the server can choose the right field error. A
   blank approver stays `CONSOLE_APPROVER_MISSING`.
3. **No echo.** This is agent pick (Q8), not a ruling. The 422 re-render passes `approver_value=""` for the invalid
   case.
4. **`approval_problem` unchanged.** This is agent pick (Q8), not a ruling. It mirrors
   `schemas/console_approval.schema.json` by hand, and the schema is not edited here.
5. **The core leg is a module-attribute call.** This is agent pick (Q8), not a ruling. The core calls
   `records.approver_problem(approver)`, and inside records `approver_problem` calls `_has_control_or_format` by its
   bare global name. So `monkeypatch.setattr(records, "_has_control_or_format", ...)` disarms it in memory.

Executor-level picks (Q8), not rulings:
- The server test also asserts that `"\x01"` is absent from the 422 page, in addition to the planned `"\u200b"`
  assertion.
- The core tests use a local helper `_core_review_id` (a fresh created review's id), placed after them in the file.

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| dispatch | HEAD 621c2a56ce, plan sha256 ad84..f277, `port == 80` 1 | as pre-registered |
| porcelain N0 | 266 | 266 at dispatch and after each commit |
| process check | 0 | 0 before every run |
| records / core / server collected after | 34 / 28 / 47 | 34 / 28 / 47 |
| records / core / server collected before | 33 / 26 / 46 | not run before the edits (see Deviation 1); the after counts minus the 1 / 2 / 1 added non-parametrized tests give 33 / 26 / 46 |
| shard-6 / unsharded | 1914 / 10318 -> 1918 / 10322 | `shard-6 1918 10322` |
| Task 1 RED | records `1 failed, 33 passed`; core `2 failed, 26 passed`; server `1 failed, 46 passed`; exits 1 | as pre-registered; exits 1, 1, 1 |
| non-assertion FAILED / forbidden-failure grep | 0 / 0 | 0 / 0 |
| `len(RESULT_CODES)`, `len(EXPLANATIONS)` after Task 1 | 24, 32 | `24 32` |
| records import lines | 6 -> 7 | 6 (Task 1), 7 (Task 2) |
| skeleton count Task 1 / Task 2 | 1 / 0 | 1 / 0 |
| closure tops | demo6_console 19 -> 20; records 7 -> 8; pages 15 -> 16; server 22 -> 23; each gains exactly `unicodedata` | measured exactly so (below) |
| first_party and dynamic sets | unchanged in all four | unchanged (empty symmetric difference in all four) |
| `ADAPTER_EXTRA_TOPS` | exactly `{"html", "http", "urllib"}` | `frozenset({"html", "http", "urllib"})`, unedited |
| `unicodedata` in `tests/test_aa4_suite_offline.py` | absent | count 0 |
| Task 2 green | `128 passed`, RED line count 1 | exit 0, `128 passed in 9.55s`; `RED approver_cc_cf AssertionError` count 1 |
| `"unicodedata"` in boundary test / `records.approver_problem(` in core / server noqa | 4 / 1 / 0 | 4 / 1 / 0 |

Closure measurement (`C:/temp/v80-p90/90-03-measure.txt`, every stem in `CLOSURE_PINS`; the file holds exactly these
four stems):

```
FOUR demo6_console tops 19 -> 20 added ['unicodedata'] removed [] first_party_diff [] dynamic_diff []
FOUR demo6_console_pages tops 15 -> 16 added ['unicodedata'] removed [] first_party_diff [] dynamic_diff []
FOUR demo6_console_records tops 7 -> 8 added ['unicodedata'] removed [] first_party_diff [] dynamic_diff []
FOUR demo6_console_server tops 22 -> 23 added ['unicodedata'] removed [] first_party_diff [] dynamic_diff []
ADAPTER_EXTRA_TOPS ['html', 'http', 'urllib']
```

## Evidence lines

- RED (`C:/temp/v80-p90/90-03-red-{records,core,server}.txt`; copied by hand to `90-03-red-evidence.txt`):
  - `FAILED tests/test_demo6_console_records.py::test_approver_problem_refuses_cc_and_cf_only - AssertionError: Ada\u200bLovelace`
  - `FAILED tests/test_demo6_console_core.py::test_an_approver_with_a_control_or_format_character_is_refused - AssertionError: Ada\u200bLovelace`
  - `FAILED tests/test_demo6_console_core.py::test_the_approver_character_check_is_load_bearing - AssertionError: assert 'CONSOLE_OK' == 'CONSOLE_APPROVER_INVALID'`
  - `FAILED tests/test_demo6_console_server.py::test_an_approver_with_a_control_or_format_character_shows_a_field_error - AssertionError: b'approver=Ada%E2%80%8BLovelace'`
- post1 (partition, pages, boundary on the RED commit): exit 0, `52 passed in 6.03s`.
- green (records, core, server, boundary): exit 0, `128 passed in 9.55s`.
- verify set (16 nodes, per Task 2): exit 0, `332 passed in 74.92s (0:01:14)`, with no `failed` or `error` line. No
  figure was pre-registered for this total.
- walk: `DANGLING 0`.
- ruff on every edited `.py` file: `All checks passed!`. No edited source or test holds a new non-ASCII character.
- post2 (`tests/test_planning_record_frontmatter.py`) runs after this commit; its result is reported to the
  orchestrator.

## Threat rows (90-03-PLAN.md T-90-18..24)

Each `mitigate` row names a test that exists in the tree at 6573ebe205 and passed in the verify set:
- `test_approver_problem_refuses_cc_and_cf_only` (T-90-18, T-90-22 accepted cases);
- `test_an_approver_with_a_control_or_format_character_is_refused` (T-90-18);
- `test_the_approver_character_check_is_load_bearing` (T-90-19, RED line `approver_cc_cf`);
- `test_an_approver_with_a_control_or_format_character_shows_a_field_error` (T-90-20);
- `test_console_core_closure_matches_its_pin`, `test_console_adapter_closure_is_confined` and
  `test_console_adapter_extra_tops_pin_is_load_bearing`, plus the measurement above (T-90-21);
- `test_a_non_ascii_approver_round_trips_and_invalid_utf8_is_refused` (T-90-22).

T-90-23 and T-90-24 are covered by the counts in the figures table: non-assertion 0, forbidden grep 0, porcelain 266,
exact name-status and `shard-6 1918 10322`.

## Deviations from Plan

1. **[Process] collect0 not run before the first edit.** Task 1 says to run collect-only of the three files into
   `$SP/90-03-collect0.txt` before any edit. I made the source edits first and did not take that baseline. The
   after-collection gave exactly the pre-registered 34 / 28 / 47. The tests added were 1 / 2 / 1 and none is
   parametrized, so the before figures 33 / 26 / 46 are derived, not measured. `90-03-collect0.txt` does not exist.
2. **[Rule 3 - Blocking] `\u` escapes written as literal characters.** The Edit tool stored the test strings' `\u`
   escapes as the literal characters. Ruff then reported PLE2515 and PLE2502 (the RLO and LRI characters) in the three
   test files. The plan requires ASCII source with `\u` escapes. A scratch script
   (`C:/temp/v80-p90/90-03-escape.py`) rewrote only the affected lines (core 904/917, records 394-397/403, server 970)
   with lowercase `\uXXXX` escapes. I re-ran the RED runs afterwards, with the same results as pre-registered. The two
   pre-existing non-ASCII lines in the server test (an accented approver name, present at BASE) were not touched.
3. **[Rule 3] No `_red` helper in the core test file.** The plan's core test calls `_red(capsys, "approver_cc_cf")`,
   but `tests/test_demo6_console_core.py` has no such helper. Only the server and boundary files have one. I wrote the
   same line inline in the server helper's form (`with capsys.disabled(): print("\nRED approver_cc_cf AssertionError")`),
   so the green grep `RED approver_cc_cf AssertionError$` counts 1.
4. **[Line length] R90-P1 comment in the boundary test.** The plan asked for one comment line above `CLOSURE_PINS`. As
   one line it would be over 100 columns, so it is two lines with the same words.

No other deviation. No STOP was reached.

## Known Stubs

None. The Task 1 skeleton is removed (count 0).

## Self-Check: PASSED

- Files exist: all nine modified paths and this SUMMARY.
- Commits exist: c4980641a0, 6573ebe205.
