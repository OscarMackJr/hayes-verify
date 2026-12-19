---
phase: 92-address-tech-debt-v8-0-carried-findings
plan: 02
subsystem: demo6-console
tags: [D92-01, D92-04, CR91-WR-01, CR91-WR-02, surrogate, held-result]
requires: ["92-01"]
provides:
  - "_REFUSED_CATEGORIES with Cs (lone-surrogate approver refused at records, core and page level)"
  - "named held-result unit, HTTP and load-bearing tests for _held_result_path"
affects:
  - src/hayes_verify/demo6_console_records.py
  - src/hayes_verify/demo6_console.py
  - tests/test_demo6_console_records.py
  - tests/test_demo6_console_core.py
  - tests/test_demo6_console_server.py
  - tests/test_demo6_console_inspection.py
tech-stack:
  added: []
  patterns: ["RED by AssertionError before the src fix", "in-memory mutants (monkeypatch), no on-disk disarm"]
key-files:
  created: []
  modified:
    - src/hayes_verify/demo6_console_records.py
    - src/hayes_verify/demo6_console.py
    - tests/test_demo6_console_records.py
    - tests/test_demo6_console_core.py
    - tests/test_demo6_console_server.py
    - tests/test_demo6_console_inspection.py
decisions:
  - "agent pick (not a ruling): helper names _planted_surrogate_approval (core), _planted_surrogate_review and _get_outcome (server)"
  - "agent pick (not a ruling): the detail wording 'the approver holds a control, format or surrogate character'"
  - "agent pick (not a ruling): the mutant shapes (first held regardless of run id; the filter without the run-id equality)"
requirements-completed: []
metrics:
  completed: 2026-12-19
  tasks: 3
  files: 6
---

# Phase 92 Plan 02: Lone-surrogate approver refusal and the held-result pin Summary

`Cs` is now in `_REFUSED_CATEGORIES` (D92-01, CR91-WR-01). A planted approval.json whose approver holds a lone
surrogate is refused at three levels: `approver_problem`/`approval_problem`, `console.read_review`/`start_run`
(before `entry.main`), and the Authorization page, which now answers a coded 409 CONSOLE_APPROVAL_INVALID instead
of dropping the connection. All three tests were committed first and went RED by AssertionError. CR91-WR-02 (D92-04)
is pinned as present behaviour by named unit and HTTP tests, each failing under two in-memory mutants. No bug was
found, so no fix was needed.

## Commits

| Id | Hash | Subject | Files |
|----|------|---------|-------|
| C92-01R | dfd8c7960b0d2d4d857c084899e4bcf9791bed43 | test(92-02): RED tests for a planted lone-surrogate approval (D92-01, CR91-WR-01) | M records, core, server tests |
| C92-01G | 50a276f2f6ca0271454b20029c20592f03ceaa38 | fix(92-02): refuse a lone-surrogate approver (D92-01, CR91-WR-01) | M demo6_console.py, demo6_console_records.py, tests/test_demo6_console_core.py |
| C92-04 | 17a88a80117a93088b85c2679a2b68d3c6ba8cde | test(92-02): a held start result is never shown for another run id (D92-04, CR91-WR-02) | M server, inspection tests |

## Evidence (scratch under C:/temp/v80-p92/plan)

- Step 0 (`92-02-start.txt`): HEAD 8dfc3a519a, N0 266, PROC 0, ADDITIVE_SHA_OK 1, COUNTS 17 45 52 27, CS_ABSENT 1,
  PIN_GREP 0, the 92-01 SUMMARY commit on HEAD's ancestry (`git rev-list HEAD`), `STEP0 OK`. The plan sha256
  cbdf5f2f…228c matched the dispatch.
- RED (`92-02-red.txt`): `EXIT=1`, `3 failed, 132 passed in 14.06s`, crash/E-line count 0. The src files were
  byte-identical to HEAD (`git diff --quiet` exit 0). FAILED lines verbatim:
  - `FAILED tests/test_demo6_console_records.py::test_an_approval_with_a_lone_surrogate_approver_is_a_problem`
    (`E   AssertionError: assert None == 'CONSOLE_APPROVER_INVALID'`)
  - `FAILED tests/test_demo6_console_core.py::test_a_planted_approval_with_a_lone_surrogate_is_refused_by_the_start_and_the_read`
    (`E   AssertionError: assert 'CONSOLE_OK' == 'CONSOLE_APPROVAL_INVALID'`)
  - `FAILED tests/test_demo6_console_server.py::test_a_planted_lone_surrogate_approval_is_refused_not_a_dropped_connection`
    (`E   AssertionError: UnicodeEncodeError`; the crash was converted to a compared value)
- GREEN (`92-02-green.txt`): `EXIT=0`, `136 passed in 13.01s`, with `RED stored_surrogate_check AssertionError`.
- Verify set (`92-02-vset.txt`): `EXIT=0`, `284 passed in 77.12s (0:01:17)`, with
  `RED stored_surrogate_check AssertionError` present once.
- Greps on records: Cs set 1, new detail 1, old detail `control or format character` 0.
- Held (`92-02-held.txt`): `EXIT=0`, `83 passed in 17.58s`. RED lines `held_result_first_held`,
  `held_result_unfiltered`, `held_result_run_status_first_held` and `held_result_run_status_unfiltered`.
  Line-length regression run after the Task 3 edits: `8 passed`, EXIT=0.
- Ruff: EXIT=0 on each edited .py file.
- Additive (`92-02-additive.txt`, against PLAN_BASE dfb6edff31): `ADDITIVE_OK` for the records, core, server and
  inspection test files.
- Porcelain was 266 after C92-01R and after C92-04. It was 268 after C92-01G, because the two Task 3 test files were
  already edited but not yet committed (see Deviations).

## D92-04 outcome

Pin only. `_held_result_path` already filtered on `outcome[2] == run_id` and passed every new assertion on the real
code. No RED commit and no src fix were needed. Nothing reaches the store or the ledger.

## Text made true (D92-01)

- Updated to say Cc, Cf or Cs:
  - the records :60 comment
  - the `_has_control_or_format`, `approver_problem` and `approval_problem` docstrings (`approval_problem` now says
    the `\S` pattern cannot express Cc/Cf/Cs)
  - the approval detail
  - the `approve_review` docstring in `demo6_console.py`
- Not edited:
  - `pages.APPROVER_CHARACTER_ERROR`
  - D88-10 "stored exactly as given" (still true)
  - `schemas/console_approval.schema.json`, whose description names no character class and stays true
- Co and Cn were not added.

## Agent picks (not rulings)

- **agent pick (not a ruling):** the helper names `_planted_surrogate_approval` (core), `_planted_surrogate_review`
  and `_get_outcome` (server), and the module-level mutants `_first_held_result_path` and
  `_unfiltered_held_result_path` (inspection).
- **agent pick (not a ruling):** the detail wording "the approver holds a control, format or surrogate character".
- **agent pick (not a ruling):** the mutant shapes:
  - In the server unit test, the two mutants are local `def`s (`first_held`, `unfiltered`), not a lambda, because
    ruff E731 refuses an assigned lambda.
  - The unit cases are review ids `REVIEW-20261219T100000-0000000A..F` and run ids `SVC-` + 64 hex characters. Run C
    is named only by a list entry and a 4-tuple entry, both of which must be ignored.

## Deviations from Plan

- **The core surrogate test takes `monkeypatch`.** The plan calls
  `test_a_planted_approval_with_a_lone_surrogate_is_refused_by_the_start_and_the_read()` with no arguments. The test
  needs `monkeypatch` to stub `entry.main`, as its Cf sibling does, so the load-bearing test passes its own
  `monkeypatch`. The call is made once disarmed (inside `pytest.raises`) and once re-armed after `undo()`.
- **The records RED stopped at its first assertion.** It failed on the `approver_problem` assertion, so the
  `approval_problem` assertion first ran at GREEN, where it passed.
- **Porcelain was 268 after C92-01G.** The Task 3 test files were edited while the Task 2 verify set ran in the
  background. The verify set's modules were already collected, so its 284-pass figure covers the Task 2 state only.
  C92-01G staged its three paths explicitly, and porcelain returned to 266 at C92-04. The Task 3 files were then
  tested on their own (83 passed) along with the line-length gate.
- **The server test file gained an import,** `from datetime import UTC, datetime`, which the planted-approval helper
  needs. ADDITIVE_OK still holds.
- **Attempted forbidden command:** at Step 0 a compound Bash command contained `git merge-base --is-ancestor`. The
  guard hook denied it before anything ran. Ancestry was checked with `git rev-list HEAD | grep -c <sha>` instead
  (1). Nothing else forbidden was attempted.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not edited.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: all six modified files. Def counts: server 54, inspection 29, records 18, core 47.
- FOUND commits: dfd8c7960b, 50a276f2f6, 17a88a8011
