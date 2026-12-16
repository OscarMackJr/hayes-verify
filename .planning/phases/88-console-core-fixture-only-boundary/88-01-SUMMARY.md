---
phase: 88-console-core-fixture-only-boundary
plan: 01
subsystem: demo6-console
tags: [RCBND-03, RCBND-04, console-records, closed-schema, spent-id, C7, OQ-9]
requires: []
provides:
  - "src/hayes_verify/demo6_console_records.py: pure console records (22 CONSOLE_* result codes, ConsoleResult, STAGES, review/approval builders and hand checks, id formatting, spent_id_problem with four load-bearing checks, build_request, build_authorization, stage_error, record_bytes, MARKER_BYTES)"
  - "schemas/console_approval.schema.json: closed draft 2020-12 console approval record schema (D88-12)"
  - "tests/test_demo6_console_records.py: 33 collected tests, three in-memory load-bearing legs printing 5 RED lines"
affects: [88-02, 88-03, 88-04, 89, 90]
tech-stack:
  added: []
  patterns:
    - "schema and src hand check fed the same 19 records and asserted to agree; the hand check imports no jsonschema"
    - "spent-id predicate as four module-global checks called by bare name, each disarmed in memory by monkeypatch.setattr"
key-files:
  created:
    - src/hayes_verify/demo6_console_records.py
    - schemas/console_approval.schema.json
    - tests/test_demo6_console_records.py
    - .planning/phases/88-console-core-fixture-only-boundary/88-01-SUMMARY.md
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
key-decisions:
  - "two-module split of the core, records module named demo6_console_records.py (agent pick (Q8), not a ruling)"
  - "the 22-code CONSOLE_* result-code set and ConsoleResult(code, detail, value) (agent pick (Q8), not a ruling)"
  - "the stage names workspace, review, approval, start, listing, one per public core function (agent pick (Q8), not a ruling)"
  - "the seven-field review record shape REVIEW_FIELDS (agent pick (Q8), not a ruling)"
  - "the workspace marker name console-workspace.json and kind CONSOLE_WORKSPACE (agent pick (Q8), not a ruling)"
  - "the v4.1 route: no v4.1 literal exists, so every id that is not console-minted is refused by structure (agent pick (Q8), not a ruling)"
  - "the review and approval hand checks and the schema accept any id of the general authorization pattern; the console rule lives only in the spent-id predicate (agent pick (Q8), not a ruling)"
  - "review ids of the form ^REVIEW-<yyyymmddThhmmss>-<8 uppercase hex>$ (agent pick (Q8), not a ruling)"
  - "the v6.6 draft id literal built from fragments and checked against its home (agent pick (Q8), not a ruling)"
  - "the one-hour constant named APPROVAL_WINDOW_SECONDS (agent pick (Q8), not a ruling)"
  - "the new test file placed in shard-6 (agent pick (Q8), not a ruling)"
  - "datetime.UTC in place of timezone.utc, because ruff UP017 flags timezone.utc (agent pick (Q8), not a ruling)"
requirements-completed: []
requirements-contributed: [RCBND-03, RCBND-04]
duration: 40min
completed: 2026-12-16
---

# Phase 88 Plan 01: Console records and the closed approval schema Summary

The pure half of the Phase 88 console core is in place. `src/hayes_verify/demo6_console_records.py` holds the record
shapes, the hand checks, id formatting, the spent-id predicate, the C7 error form and the result-code contract that
Phases 89 and 90 render. `schemas/console_approval.schema.json` is the closed approval record (D88-12), and its src
hand check agrees with `Draft202012Validator` on all 19 cases. The module-count pin moved 67 to 68 and the test file
joined shard-6, both in the commit that added the files. 27 tests were RED by assertion on that commit; all 33 are
green after the implementation commit.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 (RED) | a9c49aa519 | test(88-01): console records skeleton, closed approval schema, RED tests; module pin 67 to 68, shard-6 row (RCBND-03, RCBND-04; D88-07..D88-13; OQ-9) |
| 2 (green) | 66699c751e | feat(88-01): console records, approval hand check, spent-id predicate, C7 form (RCBND-03; D88-07..D88-13) |
| SUMMARY | this commit | docs(88-01): summary |

BASE (HEAD at dispatch) = c954971cfc1c2e64b48353a37d8e23fb93f855f1 (`C:/temp/v80-p88/88-01-base.txt`). The plan
file's sha256 was confirmed as `84718bc771d6c8ad5aedff9809154c072fffdb5d3ce50ef73725427d52b84f30` before Task 1.
N0 = 266 (`C:/temp/v80-p88/88-01-porc0.txt`), equal to the orchestrator's figure. No `demo6` name existed under src,
tests, scripts, schemas or docs at BASE (grep printed nothing).

`git show --name-status` of a9c49aa519 printed exactly `A schemas/console_approval.schema.json`,
`A src/hayes_verify/demo6_console_records.py`, `M tests/suite_shards.json`, `M tests/test_demo1a_profile_boundaries.py`,
`A tests/test_demo6_console_records.py`; of 66699c751e exactly `M src/hayes_verify/demo6_console_records.py`.
numstat against BASE: `tests/suite_shards.json` `3 2`, `tests/test_demo1a_profile_boundaries.py` `7 2`.

## Decisions applied (verbatim from 88-CONTEXT.md)

- **D88-07:** **The core catches every exception at each stage boundary** and returns a coded result in the C7 form
  `error <stage>: <ExcType>` (`.planning/v7.2-CLOSE-RULINGS.md:126-135`). The result carries no traceback, path or
  value. Phase 89 and Phase 90 render these results, so the core's contract is fixed in Phase 88.
- **D88-08:** **A fresh authorization id is minted for each review** when the review is created, in the form
  `RSA-CONSOLE-<UTC yyyymmddThhmmss>-<8 random hex>`. It must match `AUTHORIZATION_ID_PATTERN`
  (`RSA-[A-Z0-9][A-Z0-9-]{2,62}`), so the hex is uppercase. Because the id is new for each review, the console never
  meets `RUN_EXISTS` for a new review.
- **D88-09:** **Spent-id refusal before any start.** The core refuses an id that:
  - equals the v6.7 id `V67_RUN_AUTHORIZATION_ID` (read from `run_service_entry`);
  - equals the v4.1 id;
  - is already in the workspace store's ledger (`store.read_consumed_ids`).

  Its named test is `test_console_refuses_the_spent_authorization_ids` (RCBND-03). The v4.1 id must be sourced
  without importing `demo1b_*`, which is on the RCBND-01 denylist. Research picks the route and records it, for
  example a literal checked by a test against its home.
- **D88-10:** **The approver name is typed in with the approve action.** It is required, non-empty, and stored as
  given. Phase 89 escapes it at render. The core reads no environment and no OS account.
- **D88-11:** **The authorization window is 1 hour.** `window_start_utc` is the approval instant and `window_end_utc`
  is one hour later, using the schema's field names in `schemas/run_service_authorization.schema.json`. The run
  service's own start-inclusive, end-exclusive check refuses a late start. The console adds no window logic of its
  own beyond building the record.
- **D88-12:** **A new closed JSON schema for the console approval record.**
  - Fields: `record_kind` (a console approval kind), `approver`, `approved_at`, `review_id`, `authorization_id`.
  - `additionalProperties: false`, with a negative-control test proving that rejection fires.
  - The record is **write-once per review**: a second approve is refused with a code.
  - A start without an approval record is refused. The negative test for that belongs here or in Phase 89
    (RCPREP-02); the planner places it.
  - The authorization schema is unchanged.

  Research must check whether any test pins the population of `schemas/` or `docs/`, before the planner picks the
  schema's home.
- **D88-13:** **Both corpora, clean and mismatch.** The reviewer picks one at review creation, and the review records
  the choice. The run reads the corpus **from the real repo's path**, `tests/demo3_run_fixtures/<name>`, passed as
  `--fixture-dir`. This follows the precedent of `scripts/demo5_real_render.py:51`. The core never imports `tests` and
  never spells a `tests/demo3_*.py` stem (governance item 9).

D88-12's write-once and start-without-approval refusals, and D88-09's named test
`test_console_refuses_the_spent_authorization_ids`, belong to the impure core (Plans 88-02 to 88-04). This plan
provides the result codes (`CONSOLE_APPROVAL_EXISTS`, `CONSOLE_APPROVAL_MISSING`, `CONSOLE_AUTHORIZATION_SPENT`) and
the pure predicate they use.

## Disclosure: "the v4.1 id" (agent pick (Q8), not a developer ruling)

D88-09 and RCBND-03 name "the v4.1 id", and D88-09 left the sourcing route to research. Research measured that the
v4.1 DEMO-1B authorization carries **no** `RSA-` authorization id. Its consumption record has no `authorization_id`,
and a search of the repository finds only `RSA-V66-RISKMVP-42AA362C` and `RSA-V67-RISKMVP-42AA362C` (the planner
re-measured 818 files at bb70d42185). There is therefore no v4.1 literal, and this plan invents none.

The route adopted is an agent pick (Q8). The spent-id predicate `spent_id_problem` refuses, in order:

- (a) the v6.7 id, passed in from `run_service_entry.V67_RUN_AUTHORIZATION_ID` (`_is_v67_id`);
- (b) the v6.6 draft id `V66_DRAFT_AUTHORIZATION_ID`, a literal checked by `test_the_v66_draft_id_matches_its_home`
  against `docs/v66_run_package/RUN_AUTHORIZATION_DRAFT.json` (`_is_v66_draft_id`);
- (c) by structure, any id that does not fullmatch `RSA-CONSOLE-[0-9]{8}T[0-9]{6}-[0-9A-F]{8}`, which no id from
  outside the console can match, the v4.1 authorization included (`_is_not_console_minted`). Its detail says so in
  words: "not a console-minted id; this covers the v4.1 authorization, which carries no id";
- (d) any id in the workspace ledger (`_is_ledgered`).

The developer may revisit this at any later checkpoint. If a literal is wanted, that needs a ruling that names it.

A second agent pick (Q8) follows from it. The review and approval hand checks, and the approval schema, accept any id
of the general authorization pattern, so the console-specific rule lives in one place only, the spent-id predicate.
`test_the_review_check_refuses_each_defect` asserts that a review carrying the v6.7 id passes `review_problem`.

Threat T-88-17 records this as `accept`.

## Pre-registered figures, checked

All matched; none was measured first.

| Figure | Pre-registered | Seen |
|---|---|---|
| module-count pin at BASE | `assert len(outside) == 67` at `:1581` | `1581:    assert len(outside) == 67` |
| shard-6 `collected` / `unsharded_collected` at BASE | `1713` / `10117` | `shard-6 1713 10117` |
| `tests/test_demo6_console_records.py` collected | `33` | `33 tests collected in 0.19s` (`88-01-collect.txt`) |
| shard-6 / unsharded after Task 1 | `1746` / `10150` | `shard-6 1746 10150 True 1` |
| Task 1 RED run | exit `1`, `27 failed, 6 passed` | exit `1`, `27 failed, 6 passed in 0.40s` |
| Task 2 green run | `33 passed` | exit `0`, `33 passed in 0.22s` |
| records-module import closure | tops `['__future__', 'datetime', 'hashlib', 'hayes_verify', 'json', 're', 'typing']`, first-party `['hayes_verify', 'hayes_verify.demo6_console_records', 'hayes_verify.run_service_request']`, dynamic `[]` | identical, all three lines (`88-01-closure.txt`) |
| RSA ids in the repository | the v6.6 and v6.7 ids only | not re-measured (a planner figure the plan only cites) |
| N0 | 266 | 266 |

## RED evidence (`C:/temp/v80-p88/88-01-red.txt`, exit `1`; copied in `88-01-red-evidence.txt`)

Summary line: `27 failed, 6 passed in 0.40s`. `^FAILED ` count `27`; non-assertion FAILED count `0`; the
forbidden-failure grep (ImportError, ModuleNotFoundError, NameError, AttributeError, KeyError, TypeError,
FileNotFoundError, collection error, `ERROR`, `DID NOT RAISE`) printed `0`. Each of the six named passing ids printed a
FAILED count of `0`: `test_the_approval_schema_is_closed_and_well_formed`,
`test_the_approval_schema_and_hand_check_agree[valid]`,
`test_the_approval_schema_and_hand_check_agree[valid_unicode_approver]`, `test_the_v66_draft_id_matches_its_home`,
`test_the_corpus_names_are_the_two_tracked_corpora`, `test_the_result_codes_are_distinct_and_named`.

Each FAILED line and its first `E` line, verbatim:

```
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[extra_key] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[missing_record_kind] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[missing_approver] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[missing_approved_at] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[missing_review_id] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[missing_authorization_id] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[wrong_kind] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[empty_approver] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[blank_approver] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[approver_not_string] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[instant_date_only] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[instant_offset] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[instant_not_string] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[review_id_lowercase] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[authorization_id_lowercase] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[authorization_id_newline] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_schema_and_hand_check_agree[not_an_object] - AssertionError: assert (None is None) is False
E   AssertionError: assert (None is None) is False
FAILED tests/test_demo6_console_records.py::test_the_approval_closed_key_check_is_load_bearing - AssertionError: assert None is not None
E   AssertionError: assert None is not None
FAILED tests/test_demo6_console_records.py::test_the_approval_keeps_the_approver_as_given - assert {} == {'approved_at...PPROVAL', ...}
E   assert {} == {'approved_at...PPROVAL', ...}
FAILED tests/test_demo6_console_records.py::test_the_authorization_window_is_one_hour - AssertionError: assert set() == frozenset({'a...iew_id', ...})
E   AssertionError: assert set() == frozenset({'a...iew_id', ...})
FAILED tests/test_demo6_console_records.py::test_the_console_ids_have_the_minted_shape - AssertionError: assert '' == '20261216T101500'
E   AssertionError: assert '' == '20261216T101500'
FAILED tests/test_demo6_console_records.py::test_the_spent_id_predicate_refuses_each_spent_id - AssertionError: assert None == 'the v6.7 authorization id'
E   AssertionError: assert None == 'the v6.7 authorization id'
FAILED tests/test_demo6_console_records.py::test_each_spent_id_check_is_load_bearing - AssertionError: assert None == 'the v6.7 authorization id'
E   AssertionError: assert None == 'the v6.7 authorization id'
FAILED tests/test_demo6_console_records.py::test_the_stage_error_is_the_c7_form - AssertionError: assert '' == 'error workspace: OSError'
E   AssertionError: assert '' == 'error workspace: OSError'
FAILED tests/test_demo6_console_records.py::test_the_built_request_passes_the_request_check - AssertionError: assert set() == frozenset({'a...iew_id', ...})
E   AssertionError: assert set() == frozenset({'a...iew_id', ...})
FAILED tests/test_demo6_console_records.py::test_the_review_check_refuses_each_defect - AssertionError: assert set() == frozenset({'a...iew_id', ...})
E   AssertionError: assert set() == frozenset({'a...iew_id', ...})
FAILED tests/test_demo6_console_records.py::test_the_record_bytes_are_sorted_ascii_json - assert b'' == b'{\n  "a": "...  "b": 1\n}\n'
E   assert b'' == b'{\n  "a": "...  "b": 1\n}\n'
```

## GREEN and verify sets

- Green (`88-01-green.txt`, exit `0`): `33 passed in 0.22s`. The output carries the five RED lines of the three
  in-memory legs: `RED approval_closed_keys AssertionError`, `RED spent_is_v67_id AssertionError`,
  `RED spent_is_v66_draft_id AssertionError`, `RED spent_is_not_console_minted AssertionError`,
  `RED spent_is_ledgered AssertionError`.
- Closure (`88-01-closure.txt`): `['__future__', 'datetime', 'hashlib', 'hayes_verify', 'json', 're', 'typing']`,
  `['hayes_verify', 'hayes_verify.demo6_console_records', 'hayes_verify.run_service_request']`, `[]`. This equals the
  pre-registered closure.
- Post-commit pin and shard run after Task 1 (`88-01-post1.txt`, exit `0`): `17 passed in 17.78s`.
- Verify set (`88-01-set.txt`, exit `0`, run in the background): `215 passed in 117.63s (0:01:57)`. Its output also
  carries the five RED lines above, plus five `RED <name> AssertionError` lines from the existing mutation legs in
  `tests/test_demo1a_profile_boundaries.py` (`routing_population`, `untracked_population`, `reader_outcome_pin`,
  `reader_outcome_alias`, `reader_import`). These are expected and are not failures.
- Walk (`88-01-walk.txt`): `DANGLING 0`.
- ruff on the module and the two edited test files: `All checks passed!`.
- Module greps: skeleton comment `0`; dynamic or I/O call `0`; forbidden substrings (retained, consumption,
  publish_v67, jsonschema, DEMO-0 discovery tokens) `0`; outcome-word string constants `0`; import lines `6`.
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Porcelain after each commit: `266` (N0 `266`).

## Deviations from Plan

1. **[Rule 3 - Blocking] RED summary lines carried no failure reason at the default width.** The first RED run printed
   `27 failed, 6 passed` with every `E` line an assertion, but each short-summary `FAILED` line had no ` - <reason>`
   suffix. pytest drops the reason when a line already exceeds the 80-column width it uses for non-terminal output. As
   a result, the plan's literal non-assertion grep would have printed `27`, not `0`. The same pytest command was run
   again with `COLUMNS=250` exported in the shell. The command itself still begins with `./.venv/Scripts/python.exe`
   and was not changed. That run is the recorded `88-01-red.txt`; the first output is kept as
   `88-01-red-80col.txt`. No test or source changed between the two runs.
2. **[Rule 3 - Blocking] ruff UP017 and DTZ001 in the new test file.** The plan's test imports named
   `timezone`, and a naive `datetime(...)` call would have built the naive negative case. ruff flagged
   `timezone.utc` (UP017) and the naive constructor (DTZ001). The test now imports `UTC` and builds the naive value
   as `moment.replace(tzinfo=None)`. The module likewise uses `from datetime import UTC, datetime, timedelta` in
   place of `timezone`. The import-line count stays 6 and the closure is unchanged (top `datetime`). The RED run was
   repeated after the fix, and the recorded RED is from the committed test file.
3. **Three private helpers in the module beyond the plan's list:** `_require_utc`, `_require_stamp_and_suffix`
   and `_matches`. They keep the stated behaviour in one place; no constant, public name or signature from Task 1
   changed.
4. **Orchestrator correction after the SUMMARY commit (883905a529): `requirements-contributed: [RCBND-03, RCBND-04]`
   added.** The plan told the executor to write `requirements-completed: []` and to put no `contribut` in the
   frontmatter. That cannot pass the ruled forward check: `tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list`
   (R-SUM, v7.2 Q4 / D84-01 / D85-01) reports every id in the plan's `requirements:` list that neither list carries as
   `uncovered:`. post2 (`C:/temp/v80-p88/88-01-post2.txt`) was red for RCBND-03 and RCBND-04, and the executor stopped
   there. The ids are not complete in 88-01; 88-04 completes them. So the frontmatter records them in the one
   `requirements-contributed` line that R-SUM admits, and the plan's "no `contribut`" grep no longer holds for that
   line. This is an orchestrator pick, not a ruling. Plans 88-02 and 88-03 carry the same defect, and their dispatch
   applies the same correction.

## Known Stubs

None. The skeleton bodies were all replaced (grep `# 88-01 skeleton` prints `0`).

## Self-Check: PASSED

- Commits a9c49aa519 and 66699c751e exist on the branch. Each `git show --name-status` printed exactly its path
  list, and porcelain stayed `266` after each commit.
- The created files exist. The evidence files are in `C:/temp/v80-p88/88-01-*`.
