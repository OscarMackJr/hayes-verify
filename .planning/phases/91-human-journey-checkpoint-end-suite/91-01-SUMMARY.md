---
phase: 91-human-journey-checkpoint-end-suite
plan: 01
subsystem: demo6-console
tags: [console, fix-plan, D91-11, tdd, carried-info]
requires:
  - "R91-F01 ruling record (42547d1ee5)"
provides:
  - "the seven D91-11 carried Info items closed additively, each with a test committed RED first"
affects:
  - src/hayes_verify/demo6_console_records.py
  - src/hayes_verify/demo6_console_server.py
  - src/hayes_verify/demo6_console_views.py
  - src/hayes_verify/demo6_console_pages.py
tech-stack:
  added: []
  patterns: ["keyword-with-default additions so every existing caller's bytes are unchanged"]
key-files:
  created: []
  modified:
    - tests/test_demo6_console_records.py
    - tests/test_demo6_console_core.py
    - tests/test_demo6_console_inspection.py
    - tests/test_demo6_console_server.py
    - tests/test_demo6_console_views.py
    - tests/suite_shards.json
    - src/hayes_verify/demo6_console_records.py
    - src/hayes_verify/demo6_console_server.py
    - src/hayes_verify/demo6_console_views.py
    - src/hayes_verify/demo6_console_pages.py
decisions:
  - "CR90G-IN-01 fixed under R91-F01 option (a): only the CONSOLE_RUN_NOT_FIXTURE Run Status branch drops the self-link"
requirements-completed: []
requirements-contributed: [RCEND-01]
metrics:
  completed: 2026-12-18
  tasks: "2 executed (Task 1 performed by the orchestrator)"
---

# Phase 91 Plan 01: D91-11 carried Info items fix plan Summary

The seven walk-visible and behaviour Info items D91-11 names are closed. Each change is additive, with a
keyword default that keeps every existing caller's output. Every item had a test committed RED by
AssertionError before any src change. CR90G-IN-01 was fixed under the developer's R91-F01 ruling.

## Ruling applied

R91-F01 selection (verbatim, from `91-CHECKPOINT-FIX-RULING.md`, committed alone at 42547d1ee5):
"Fix, replacing the :1040 self-link assertion with its negation". So OPTION = a. Free-text notes: none.

The only existing assertion changed is the ruled statement in
`test_a_non_fixture_run_status_is_refused_without_its_manifest`.
`_coded(body, records.CONSOLE_RUN_NOT_FIXTURE, run_id)` became `_coded(body, records.CONSOLE_RUN_NOT_FIXTURE, None)`,
followed by `assert 'href="/runs/' + run_id + '"' not in body`. Nothing else in that test changed.

## Commits

| Step | Commit | Content |
|------|--------|---------|
| RED | f65d7c493d | `test(91-01): RED tests for the seven carried Info items (D91-11)`: six M paths (five test files + `tests/suite_shards.json`) |
| Fix | 4d17f8077e | `fix(91-01): close the carried Info items additively (D91-11)`: four M paths (console src only) |
| SUMMARY | this commit | `docs(91-01): summary` |

## Step 0 (`C:/temp/v80-p91/plan/91-01-start.txt`)

The plan's sha256 matched b82eca6e.... Step 0 recorded: PLAN_BASE 42547d1ee5c011e57bfe04df7ddf9ee530c19127, N0 266,
CODEDIFF 0, OPTION a, PROC 0, counts records 16 / core 43 / inspection 25 / server 48 / views 13, SHARD6 1974 /
UNSHARDED 10378, and `STEP0 OK`.

## RED evidence (`91-01-red.txt`, `.exit` EXIT=1; 9 failed, 173 passed)

There were 9 FAILED lines (8 new functions plus the ruled :1040 test). 0 of them end in something other than
`- AssertionError` or `- assert`, and there are 0 ERROR, ImportError, AttributeError, TypeError or NameError lines.
The lines, verbatim (long reprs cut at 200 characters):

```
FAILED tests/test_demo6_console_records.py::test_an_approval_with_a_control_or_format_approver_is_a_problem - AssertionError: 'Ada\u200bLovelace'
FAILED tests/test_demo6_console_core.py::test_a_planted_approval_with_a_format_character_is_refused_by_the_start - AssertionError: assert 'CONSOLE_RUN_ANSWERED' == 'CONSOLE_APPROVAL_INVALID'
FAILED tests/test_demo6_console_core.py::test_the_stored_approval_character_check_is_load_bearing - AssertionError: assert 'CONSOLE_RUN_ANSWERED' == 'CONSOLE_APPROVAL_INVALID'
FAILED tests/test_demo6_console_inspection.py::test_the_ledger_run_line_explains_a_refused_ledger_read - AssertionError: authorize
FAILED tests/test_demo6_console_inspection.py::test_run_status_links_back_to_the_held_start_result - assert 'href="/reviews/REVIEW-20261218T182040-A9C0A44F/result"' in '<!DOCTYPE html>\n<html lang="en
FAILED tests/test_demo6_console_inspection.py::test_a_non_fixture_run_status_is_refused_without_its_manifest - assert 'href="/runs...44af3ac3e46"' not in '<!DOCTYPE h...>\n</html>\n'
FAILED tests/test_demo6_console_server.py::test_a_refused_approver_on_an_approved_review_links_back_to_authorization - AssertionError: b'approver='
FAILED tests/test_demo6_console_server.py::test_a_just_read_approval_on_the_approver_refusal_path_answers_approval_exists - assert 422 == 409
FAILED tests/test_demo6_console_views.py::test_the_export_view_offers_the_report_for_an_ok_report_code - assert '<!DOCTYPE ht...y>\n</html>\n' == '<!DOCTYPE ht...y>\n</html>\n'
```

Matching E lines from the first RED run: `E   AssertionError: 'Ada\u200bLovelace'` / `E   assert None is not None`;
`E   AssertionError: assert 'CONSOLE_RUN_ANSWERED' == 'CONSOLE_APPROVAL_INVALID'` (both core tests);
`E   assert 'The store&#x27;s ledger is not intact.' in '<!DOCTYPE html>...<dd>STORE_LEDGER_NOT_INTACT</dd>...'`;
`E   assert 'href="/reviews/REVIEW-.../result"' in '...<a href="/runs">Runs</a>...'`;
`E   assert 'href="/runs...' not in '...'` with `'href="/runs/SVC-2a...0e07846546a09dad91"' is contained here`;
`E   AssertionError: b'approver='` / `E   assert 'href="/reviews/REVIEW-.../authorize"' in '...CONSOLE_APPROVAL_EXISTS...'`;
`E   assert 422 == 409`; and the views diff (`- <p>The report and the results JSON...` /
`+ <p><code>CONSOLE_OK</code></p>`). The tdd-red-evidence gate cannot parse pytest, so these are the real lines.

Ruff on the five test files: EXIT=0. Shard bump: `SHARD6 1982 UNSHARDED 10386 SECONDS 1747.43` (shard-6 `collected`
1974 -> 1982, `unsharded_collected` 10378 -> 10386; `seconds` untouched).

## GREEN and verify set

- GREEN (`91-01-green.txt`, EXIT=0): `182 passed in 25.06s`.
- Verify set (`91-01-vset.txt`, EXIT=0): `372 passed in 133.04s (0:02:13)`, no failed, no error.
- Ruff on the four src files (`91-01-ruff-fix.exit`): EXIT=0.
- `EXPORT_DEFAULT` before (Step 0): `8c303aad5605ea61b042f758657b0ac54b32c2319bbb76fa51bf309e8a6f7043`.
  After the fix: `8c303aad5605ea61b042f758657b0ac54b32c2319bbb76fa51bf309e8a6f7043` (unchanged).
- `src/hayes_verify/demo6_console.py` byte-unchanged; `git diff --quiet HEAD~1 HEAD -- tests` exited 0 on the fix
  commit. No new src module, closure top, route or store reach.

## What changed per item

- **CR90-IN-05:** `records.approval_problem` returns "the approver holds a control or format character" through
  `_has_control_or_format(approver)`. One docstring sentence notes that the hand check is stricter than the schema.
  `AGREEMENT_CASES` is untouched.
- **CR90-IN-06:** server `_run_line` adds `run_explanation=views.explanation(code)` on the two refused-code returns
  only. `pages.render_authorize` / `render_result` take `run_explanation=None`, and `pages._run_line` renders it with
  `_sentence` after the Run definition.
- **CR90-IN-09:** `_held_result_path(state, run_id)` reads `state.results` under `state.results_lock` only.
  `views.render_run_status(..., result_path=None)` and `views.render_coded_refusal(..., links=())` carry the link.
  `_get_run_status` supplies it on its 200 and on both refusal branches.
- **CR90G-IN-02 / CR90G-IN-03:** `_refuse_approval_exists(handler, review_id)` is used when the core answers
  `CONSOLE_APPROVAL_EXISTS`, and on the approver-refusal path when `read_review` returns a stored approval.
- **CR90G2-IN-01:** `render_export` treats `report_code == records.CONSOLE_OK` as the OK answer. Views now imports
  records, which was already in its closure pin.
- **CR90G-IN-01 (option a):** `render_coded_refusal(..., self_link=True)`. Only the `CONSOLE_RUN_NOT_FIXTURE` branch
  of `_get_run_status` passes `self_link=False`. `STORE_LOG_NOT_INTACT` for a copied run id keeps its self-link.

## Agent picks (not rulings)

- Helper names `_held_result_path`, `_refuse_approval_exists` and the test helper `_planted_format_approval`: agent
  pick (not a ruling).
- The link label "Start result" on Run Status and the coded view: agent pick (not a ruling).
- Where the explanation goes: a `_sentence` right after the `<dl>` Run definition, and only for a refused code. The
  not-started text is never explained: agent pick (not a ruling).
- When several held results carry the same run id, the most recently held one wins: agent pick (not a ruling).
- The CONSOLE_RUN_UNKNOWN run note (the second code return) is also explained, as the plan's :761 names: agent
  pick (not a ruling) on reading.
- The Cc/Cf literals in the new tests are built with `chr()`, not `\u` escapes: agent pick (not a ruling). The Edit
  tool turned `\u200b` into a literal character, and ruff refused that (PLE2515/PLE2502).

## Deviations from Plan

- **[Rule 3 - Blocking] The RED run was re-run with `COLUMNS=400`.** At the default 80-column width, pytest cut the
  `- AssertionError ...` text off the FAILED summary lines, so the plan's verify grep could not see it. The failures
  were the same assertion failures both times. Only the second run's output is kept in `91-01-red.txt`, and the
  GREEN and verify-set runs used the same setting.
- **[Rule 3 - Blocking] The non-ASCII literals were rewritten as `chr()` before the RED commit** (see the agent
  picks). Lint then passed (EXIT=0).

No other deviations. No existing assertion was removed, merged or weakened except the ruled :1040 statement.

## Carried, not fixed (D91-11; disclosed for the v8.0 close)

- CR90-IN-01
- CR90-IN-02
- CR90-IN-03
- CR90-IN-04
- CR90-IN-07
- CR90G2-IN-02

(CR90G-IN-01 is not carried: it was fixed under R91-F01 option (a).)

**Not touched (already ruled to the v8.0 close):** CR89-IN-05, CR89-IN-06, CR89-IN-11, CR89G-IN-04

**Accepted (R90-C3):** CR90G-WR-02

**Closed later by the end suite (D91-12):** CR89-IN-13 / CR90-IN-08

## Next

The orchestrator's D91-13 `gsd-code-review` round over the fix commit's src files and the five test files.

## Self-Check: PASSED

- RED commit f65d7c493d and fix commit 4d17f8077e exist; the four src files and six test/manifest paths are on disk.
- Porcelain count 266 after the fix commit.
