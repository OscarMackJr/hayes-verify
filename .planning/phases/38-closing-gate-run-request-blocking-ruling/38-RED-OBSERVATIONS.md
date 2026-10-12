# Phase 38 RED / GREEN observations

This ledger is append-only and LF-only. It holds verbatim RED and GREEN summary lines and the
disarm-and-restore record. It holds no developer ruling.

Start: N0 = 267 (git status --porcelain | wc -l), H0 = 19dcf96036.

## 38-01 Task 1 -- RED

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_live_reachable_rule.py`

Summary line: `3 failed, 2 passed in 0.85s`

FAILED tests/test_demo3_live_reachable_rule.py::test_no_applicability_stop_is_counted_as_live_reachable
- AssertionError: assert {'reason': 'A...'value': True} == {'reason': 'A...value': False}

FAILED tests/test_demo3_live_reachable_rule.py::test_a_planted_malformed_stop_leaves_the_live_reachable_count_at_zero
- AssertionError: assert 1 == 0

FAILED tests/test_demo3_live_reachable_rule.py::test_the_stop_rule_is_load_bearing
- AssertionError: assert True is False

Passing: test_the_existing_reason_rows_still_hold, test_a_planted_malformed_stop_halts_the_writer_before_any_write.

`_reach_offenders` on the new file: `{}`. The new test file is uncommitted at this point (no commit is red).

## 38-01 Task 2 -- GREEN

Fix commit: a20fab42f41f9c2e47c26690ba0f03828361bbc0 (builder, new test file, tests/suite_shards.json).

1. `tests/test_demo3_live_reachable_rule.py` with `-rA`: `5 passed in 0.67s`; all five Task 1 node ids on PASSED lines.
2. comparison, goldens, file_hygiene, shard_partition, consumption_record files: `71 passed in 154.18s (0:02:34)`.
3. `git diff --quiet` on FIXTURE_RUN_COMPARISON .json/.md/.schema.json: EXIT=0. sha256 json `63c1234309362989051ed1f973794082ba6776960079c7b5d538fc5b08a55dcf`; md `20a3ba11ec5c617ad115a7599e2b9162689ccf7fd70104328113bddb0ad4080a`; schema `040a0318f4028880e14575d6a6a6136ec4af00e5b7b1089ddfb7e211a6e2db62`.
4. ruff on the two edited files: `All checks passed!`
5. `tests/test_lint_line_length_regression.py` after commit: `8 passed in 8.20s`.
6. reason_vocabulary intersect APPLICABILITY_CODES[:3]: `[]`.

## 38-01 Task 2 -- disarm and restore

- Backup sha256 of the builder: 4a73728b117c6ea65b8721e753641759b9e4c3c79bc4ef93a08c004538075e0c
- Disarm: `stops = []`. Node `test_no_applicability_stop_is_counted_as_live_reachable`: `1 failed in 0.29s`
  - AssertionError: assert {'reason': 'A...'value': True} == {'reason': 'A...value': False}
- Restored sha256: 4a73728b117c6ea65b8721e753641759b9e4c3c79bc4ef93a08c004538075e0c (equal to backup)
- `git diff --quiet -- tests/demo3_fixture_run_comparison_builder.py`: EXIT=0
- Re-run of the node: `1 passed in 0.23s`

## 38-02 start

N0 = 267 (git status --porcelain | wc -l), H0 = 42720a0fa2. Transport sha256 47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0 and design record sha256 275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60 both equal the pre-registered values.

## 38-02 Task 1 -- RED

Leg 1 (on disk), reader fail-closed branch for an unknown f-string name.
- Backup sha256 of tests/demo3_run_request_endpoints.py: ef1a6e5e0fa374969568abc9a923482c2dd868dc5eec1c796f9e8c7df7725f1a
- Disarm: the `else: raise` branch replaced by `text += ast.unparse(part)`.
- Node `tests/test_demo3_run_request_endpoints.py::test_the_reader_fails_closed_on_an_unknown_node`: `1 failed in 0.31s`
  - `Failed: DID NOT RAISE <class 'demo3_run_request_endpoints.AllowlistUnreadableError'>`
- Restored sha256: ef1a6e5e0fa374969568abc9a923482c2dd868dc5eec1c796f9e8c7df7725f1a (equal to backup)

Leg 2 (import_problems rule (b), transport reach): the on-disk disarm was DENIED by the runtime.
- Denied action: Edit of tests/demo3_run_request_imports.py, `if TRANSPORT_MODULE in parts:` to `if False and TRANSPORT_MODULE in parts:`.
- Verbatim denial: `Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Security Test Removal].`
- The orchestrator did not authorise the edit. Both files' sha256 were confirmed equal to their backups (endpoints ef1a6e5e..., imports 571341fafabd11c74d2e03333ba534c354914581364ca5bc6c795128b5c75970).
- Substitution for the on-disk leg: `test_the_transport_reach_rule_is_load_bearing` blinds `TRANSPORT_MODULE` in memory through the monkeypatch fixture, asserts the planted import is not reported, undoes, asserts it is reported. It did not exist before this plan; it was written with the rule and passes: `PASSED tests/test_demo3_run_request_endpoints.py::test_the_transport_reach_rule_is_load_bearing`.

## 38-02 Task 1 -- GREEN

`tests/test_demo3_run_request_endpoints.py` with `-rA`: `7 passed in 1.04s`; all six behavior-block nodes and the load-bearing node on PASSED lines. ruff on the three files: `All checks passed!`. `_reach_offenders` on each: `{}`. Commit ed1b1fd2d2 lists the three new files and tests/suite_shards.json; porcelain count 267.

## 38-02 Task 2 -- RED

- Backup sha256 of tests/demo3_run_request_endpoints.py: 2dc7aab4a5d7a6f215c2fdd9eb4a53dfd9738c0baea54ab2ce6639301afe9a3d
- Disarm: the unknown-code refusal replaced by `continue`.
- Node `tests/test_demo3_run_request_endpoints.py::test_an_unknown_or_missing_source_code_is_refused`: `1 failed in 0.18s`
  - `Failed: DID NOT RAISE <class 'demo3_run_request_endpoints.UnknownSourceCodeError'>`
- Restored sha256: 2dc7aab4a5d7a6f215c2fdd9eb4a53dfd9738c0baea54ab2ce6639301afe9a3d (equal to backup)

## 38-02 Task 2 -- GREEN

- `tests/test_demo3_run_request_endpoints.py` with `-rA`: `14 passed in 0.50s`; every behavior-block node on a PASSED line.
- Measured against pre-registered: 21 rows, 24 slots, 11 codes; slot counts REPOSITORY_BLOB_AT_PINNED_SHA 5, GITHUB_REST_BRANCH_PROTECTION 4, SUPPLIED_DIGEST_BOUND_ARTIFACT 4, GITHUB_REST_REPOSITORY_METADATA 3, GITHUB_REST_VULNERABILITY_ALERTS 2, the other six 1 each; groups 1 / 1 / 9; six row classes; longest code 33. All equal.
- Acceptance command printed `11 24 [('DEVELOPER_SUPPLIED_ARTIFACT', 1), ('LIST_B_NOT_BUILT', 9), ('SERVED_BY_LIST_A', 1)] 6`.
- Pin run (shard_partition, consumption_record, lint_line_length_regression, demo3_w1_request, demo2_layer_confinement, run_request_endpoints): `84 passed in 37.25s`, 0 failed.
- `git diff --quiet 42720a0fa2 HEAD -- src docs .gitignore pyproject.toml CLAUDE.md`: EXIT=0. Task 2 commit 6b7c5f3ca5; porcelain count 267.

## 38-03 Task 1 -- RED

- Backup sha256 of tests/demo3_run_request_builder.py: 79789dddb3918fbc2942ef51220f55c01ae68c9cb13878701d0bf027988435d0
- Disarm: `_agree` returns instead of raising `SourceDisagreementError`.
- Node `tests/test_demo3_run_request.py::test_the_builder_refuses_disagreeing_sources`: `1 failed in 0.22s`
  - `Failed: DID NOT RAISE <class 'demo3_run_request_builder.SourceDisagreementError'>` (on the changed-target-id case; the changed-commit case is also refused by the separate CLAUDE.md commit check, which the disarm leaves armed, so it printed `refused: commit` first)
- Restored sha256: 79789dddb3918fbc2942ef51220f55c01ae68c9cb13878701d0bf027988435d0 (equal to backup); `git diff --quiet -- docs/demo3` EXIT=0.

## 38-03 Task 1 -- GREEN

- `tests/test_demo3_run_request.py` with `-rA`: `8 passed in 4.85s`; all eight behavior-block nodes on PASSED lines.
- Measured against pre-registered (all equal): the eight digests (EXPECTED_COUNTS ae2c49c0..., POST_CRITERIA 8c42d504..., PACKAGE 94826fc0..., TEST_ONLY a11b01b2..., COMPARISON 63c12343..., DESIGN_RECORD 275c8f5c..., W1 3791ab58..., transport 47b45c97...); live_reachable 0 and 0 with 21 of EMS_NOT_APPLICABLE_RULE_ABSENT; fixture_evaluable 0 and 16; count pairs DIFFER/AGREE/AGREE/AGREE with 0/16, 16/16, 0/0, 0/0 expected/observed; differ_marks 18 and 0; control_total 21; four limitation codes; target https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7, TARGET-riskmvp-live, labels `Full profile: 21 controls` and `All six classes`; pinned_on 2026-09-27; row-class control counts 15, 2, 1, 1, 1, 1.
- File sha256: RUN_AUTHORIZATION_REQUEST.json 7571ec3cc64d0d558117f4164a2d27a130e4756f003ce778dcac3899ff2d9cf0; .schema.json 36fda2f607d95163390be6ce64579f66aef6c36d57d4d0b1abb0cd66da6ac4c2; .md ac82120864dc7bff688b4a88eb15ecbe11a34fdcb61d3e4797d89df622679394.
- ruff on the two Python files: `All checks passed!`; `_reach_offenders` on each: `{}`. Commit 0ba871f83a; porcelain count 267.

## 38-03 Task 2 -- RED

Backup sha256 of tests/demo3_run_request_builder.py before both disarms: 79789dddb3918fbc2942ef51220f55c01ae68c9cb13878701d0bf027988435d0

Disarm (1): `authorizing_text_problems` returns `[]`.
- Node `tests/test_demo3_run_request.py::test_the_request_states_that_no_run_is_authorized`: `1 failed in 0.23s`
  - `AssertionError: is hereby` / `assert [] == ['term present: is hereby']`
- Restored sha256: 79789dddb3918fbc2942ef51220f55c01ae68c9cb13878701d0bf027988435d0 (equal to backup); `git diff --quiet -- docs/demo3` EXIT=0.

Disarm (2): `approval_text_problems` returns `[]`.
- Node `tests/test_demo3_run_request.py::test_the_request_holds_no_words_of_approval`: `1 failed in 0.18s`
  - `assert 0 == 1` on `len(b.approval_text_problems(raw + "\n" + sentence[0], claude)) == 1`
- Restored sha256: 79789dddb3918fbc2942ef51220f55c01ae68c9cb13878701d0bf027988435d0 (equal to backup); `git diff --quiet -- docs/demo3` EXIT=0.

Both on-disk disarms were permitted by the runtime; no substitution was needed.

## 38-03 Task 2 -- GREEN

- `tests/test_demo3_run_request.py` with `-rA`: `17 passed in 5.56s`; all nine Task 2 nodes and the eight Task 1 nodes on PASSED lines.
- Measured against pre-registered: the undeclared-key sweep covers 57 object nodes (measured, pinned in the test); longest source_code 33 and longest limitation code 56, both members of schema enums; schema has no maxLength.
- ruff on both Python files: `All checks passed!`; `_reach_offenders` on each: `{}`.
- Pin run (run_request, run_request_endpoints, w1_reach, w1_request, demo2_layer_confinement, suite_shard_partition, demo1b_consumption_record, lint_line_length_regression, aa4_suite_credential_sweep, demo3_fixture_run_file_hygiene): `145 passed in 220.54s (0:03:40)`, 0 failed; includes test_no_hayes_ems_value_on_the_live_path, test_the_phase_37_file_list_is_complete, test_no_test_writes_the_real_consumption_record.
- Acceptance command printed `[] True 2`. Request files unchanged since Task 1 (sha256 7571ec3c..., 36fda2f6..., ac821208...).

## 38-04 Task 1 -- RED

CLAUDE.md pre-registration re-measured from `git show HEAD:CLAUDE.md`: 9477 bytes, sha256 615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1, 0 CR bytes (equal to the plan). `git status --porcelain -- CLAUDE.md | wc -l` printed 0. N0 = 267 at HEAD 139e4e687d.

Backup sha256 of tests/demo3_run_request_draft.py before the disarm: 9fe216b93b2776bea88b9c76f1b4f6e48f909ba021838946c719e679e2377b05

Disarm: `slot_problems` returns `[]`.
- Node `tests/test_demo3_run_request_draft.py::test_the_draft_amendment_is_marked_not_adopted_and_authorizes_no_run`: `1 failed in 0.42s`
  - `AssertionError: assert [] == ['slot <OWNER as ruled> occurs 0 times']`
- Restored by hand-edit; sha256: 9fe216b93b2776bea88b9c76f1b4f6e48f909ba021838946c719e679e2377b05 (equal to backup).

The runtime permitted the on-disk disarm; no in-memory substitution was needed.

## 38-04 Task 1 -- GREEN

- `tests/test_demo3_run_request_draft.py` with `-rA`: `8 passed in 0.73s`; all eight behavior-block nodes on PASSED lines.
- Draft file docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md sha256 031b91d33b1613bafb1bd09434951b62064c6611453c643f60111dd0ff3630ae; request record digest cited in it 7571ec3cc64d0d558117f4164a2d27a130e4756f003ce778dcac3899ff2d9cf0 (equal to the 38-03 record). `git check-ignore` EXIT=1.
- My own first draft of `test_the_carried_over_clauses_occur_in_the_v41_amendment` altered a clause by replacing the word "the", which not every clause contains; corrected in the test before the first commit (not a plan figure).
- ruff on the two Python files: `All checks passed!`; `_reach_offenders` on each: `{}`. Commit acc85a117f; porcelain count 267.

## 38-04 Task 2 -- RED

Backup sha256 of tests/demo3_run_request_draft.py before both disarms: ca6154bc4b746b571ebd1ac1554f5bba125731a874562b79f64761db77fab308

Disarm (1): `applied_problems` returns `[]`.
- Node `tests/test_demo3_run_request_draft.py::test_the_draft_amendment_is_not_applied_to_claude_md`: `1 failed in 0.39s`
  - `assert 'draft marker present: ## Scope amendment -- DEMO-3 one-run request (draft DEMO3-SCOPE-DRAFT-001)' in []`
- Restored by hand-edit; sha256 ca6154bc4b746b571ebd1ac1554f5bba125731a874562b79f64761db77fab308 (equal to backup). `git status --porcelain -- CLAUDE.md | wc -l` printed 0.

Disarm (2): `claude_prefix_problems` returns `[]`.
- Node `tests/test_demo3_run_request_draft.py::test_claude_md_is_unedited_in_place`: `1 failed in 1.05s`
  - `AssertionError: assert [] != []` on the copy with one byte changed inside the prefix.
- Restored by hand-edit; sha256 ca6154bc4b746b571ebd1ac1554f5bba125731a874562b79f64761db77fab308 (equal to backup). `git status --porcelain -- CLAUDE.md | wc -l` printed 0.

Both on-disk disarms were permitted by the runtime; no in-memory substitution was needed.

## 38-04 Task 2 -- GREEN

- `tests/test_demo3_run_request_draft.py` with `-rA`: `10 passed in 0.68s`; all ten nodes on PASSED lines.
- The not-applied comparison removes all whitespace from both sides (not only collapsing runs), so a paste broken at a hyphen by a wrapper is still found; this is stricter than the plan's "collapsed form" and loosens nothing.
- Measured CLAUDE.md prefix: length 9477, sha256 615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1 (equal to the pre-registration). Acceptance command printed `[] [] 9477 True`; `git diff --quiet -- CLAUDE.md` EXIT=0.
- ruff on both Python files: `All checks passed!`; `_reach_offenders` on each: `{}`. Commit 1ff4c65722; porcelain count 267.
- Pin run (draft, run_request, w1_reach, w1_request, demo1a_phase28_governance, suite_shard_partition, demo1b_consumption_record, lint_line_length_regression, demo3_fixture_run_file_hygiene): `377 passed in 511.88s (0:08:31)`, 0 failed.

## 38-05 Task 1 -- RED

Backup of `tests/demo3_run_request_gate.py` taken before the first disarm; sha256 0889d2afaa9f10a0872cd31d96f6468151a3c253cd7d4e33c2f6db65b0b179c8.

Disarm (1): one word of the OWNER question changed on disk ("approval" to "consent" in "holds words of approval before you give them").
- Node `tests/test_demo3_run_request_gate.py::test_questions_are_pinned_neutral_and_within_tool_limits` failed on its own assertion: `AssertionError: assert {'CARRIED_COD...s item.', ...} == {'CARRIED_COD...s item.', ...}`, differing item `OWNER`. The summary line was cut from the captured output by a filter (only `E` lines and `-q` lines were kept); it was not read verbatim. A later re-run of the same disarm, to capture it, was denied (below).
- Restored by hand-edit; sha256 equal to the backup (0889d2af...179c8).

Disarm (2), on disk, was DENIED by the runtime. Verbatim denial: `Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Security Test Removal].` It was not retried in any form (dispatch rule 3 leg 3). The file's sha256 after the denial equals the backup's.

Substitution (dispatch rule 3): in-memory load-bearing tests committed in the test file, through the `monkeypatch` def parameter:
- `test_label_promise_rule_is_load_bearing` blinds `LABEL_PROMISE_WORDS` (the one constant the label rule keys on); a planted label `Adopt with edits` on SCOPE is reported, is not reported while blinded, and is reported again after `monkeypatch.undo()`.
- `test_question_pin_is_load_bearing` blinds `EXPECTED_QUESTIONS` (the one constant the pin keys on) for a planted reworded OWNER question: reported as `['OWNER']`, `[]` while blinded, `['OWNER']` after undo.
- The pinned-question test also gained, by orchestrator instruction after the stop on the OWNER description, an `authorizing_text_problems` assertion over every question, label and description, with a planted control: `Recorded as a ruling that no owner approval is given.` is reported as `term present: approval is given`.
- The plan's "at least 6 passed" floor is raised by the two added tests to at least 8.

## 38-05 Task 1 -- GREEN

- `tests/test_demo3_run_request_gate.py` with `-rA`: `8 passed in 0.50s`; all six behavior-block nodes and both load-bearing nodes on PASSED lines.
- QUESTIONS_DIGEST measured from the tables as they stand: 71b0b29320ad196bdf905fa3827ee33668aabebc4f2d589e05a9b5118a4f3e4c.
- ruff on both Python files: `All checks passed!`; `_reach_offenders` on each: `{}`; no line over 100 columns.

## 38-05 Task 2 -- RED

No on-disk disarm was attempted for Task 2. The runtime had denied the Task 1 on-disk disarm (2) as `[Security Test Removal]` (see Task 1), and dispatch rule 3 forbids retrying that class of action on disk. All three legs were replaced by in-memory load-bearing tests through the `monkeypatch` def parameter, each blinding exactly one constant or one helper, never a whole function:
- (1) `test_notes_quote_escape_is_load_bearing` blinds the constant `_ENCODE_ESCAPES` (the double-quote entry removed). Because this leg checks a generator, not a detector, the sense is inverted: with the entry removed the encoding check reports `an unescaped double quote`; after `monkeypatch.undo()` it reports nothing.
- (2) `test_free_text_never_maps_onto_an_option_is_load_bearing` sets the constant `FREE_TEXT_RECORDED` to `APPROVAL_DECLINED`, a mutant mapping an Other answer on OWNER onto an option value (generator-type, inverted sense): the check `_other_maps_onto_option` reads True, and False again after undo.
- (3) `test_ruled_item_is_never_overwritten_is_load_bearing` blinds the one helper `_is_unruled` (patched to return True): an attempt to overwrite a ruled OWNER item, refused before, is then NOT refused (the text changes); after undo it is refused again. This leg has the detector sense the dispatch rule describes.
- `_is_unruled` was extracted from `apply_answers` before the Task 1 commit so the guard could be blinded without rewriting the function.
- The plan's "at least 15 passed" floor is raised by the five load-bearing tests added across both tasks to at least 20.

## 38-05 Task 2 -- GREEN

- `tests/test_demo3_run_request_gate.py`: `20 passed in 1.32s`.
- ruff on the test file: `All checks passed!`; `_reach_offenders` on both files: `{}`; no line over 100 columns, no tab, no non-ASCII character.
- Background run of the six files (gate, criteria gate, design gate, suite shard partition, consumption record, line-length regression): `95 passed in 253.53s (0:04:13)`, 0 failed. Commit f68abc27e1; porcelain count 267.

## 38-06 Task 1 -- RED

Both planned on-disk disarms of the gate module were attempted in the same way. Before the first, the module was copied to the scratchpad and its sha256 recorded: cf4e865e77a17f9fb17c67fe44b3b3f6bafb74da04d01a3056f9aef46339b82e, equal for the copy. The first edit (the refusal condition in `write_skeleton` replaced by `False and (...)`) was DENIED by the runtime, verbatim: `Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Security Test Removal].` The edit was not applied (the file's sha256 stayed equal to the backup's). It was not retried in any form, and the second on-disk disarm (`checkpoint_state` returning `NOT_PERFORMED` unconditionally) was not attempted. Dispatch rule 3 substitution, in memory through the `monkeypatch` def parameter, blinding one name each:
- (1) `test_the_ruling_overwrite_refusal_is_load_bearing` blinds the one helper `checkpoint_state` (patched to return `NOT_PERFORMED`): `write_skeleton` over a ruled file, refused before, then overwrites it with the skeleton; after `monkeypatch.undo()` the ruled bytes are written back and it is refused again.
- (2) `test_the_performed_state_reading_is_load_bearing` blinds the one helper `_item_bodies` (patched to return the sentinel for every item): a ruled form reads `NOT_PERFORMED` while blinded and `PERFORMED` before and after the undo.
- The plan's `22 passed` floor is raised by the two added tests to at least 24 (nine new tests in all over the 20 of plan 38-05).

## 38-06 Task 1 -- GREEN

- `tests/test_demo3_run_request_gate.py` with `-rA`: `29 passed in 1.93s`; all seven behavior-block nodes and both load-bearing nodes on PASSED lines.
- Verify command output: `(True, 'NOT_PERFORMED', [], True, True, 0, 17)`.
- Record sha256 at writing: 108b06ee0ba55eeb6e45ae74fe9d6344edb33fcd7e19e016dfca994e2e14d5c0; eleven `**Question as asked:** NOT YET ASKED` lines; 0 carriage returns.
- ruff on both Python files: `All checks passed!`; `_reach_offenders` on each: `{}`; no line over 100 columns. Commit 1900894a98; porcelain count 267.

## 38-06 Task 2 -- RED

No on-disk disarm was attempted for Task 2: the runtime had denied the Task 1 on-disk disarm as `[Security Test Removal]` earlier in this plan, and dispatch rule 3 forbids retrying that class of action on disk. The leg was replaced by an in-memory test, `test_the_exactly_once_requirement_is_load_bearing`, which blinds the one helper `_matching` (patched to return only its first match, so a marker that matches eight lines reads as unique). Detector sense: the ambiguous start marker `### CR37-W` is refused with `QuoteMarkerError` before; while blinded `slice_quote` returns a slice starting `### CR37-W1:`; after `monkeypatch.undo()` it is refused again. The plan's `4 passed` floor is raised by the one added test to at least 5.

## 38-06 Task 2 -- GREEN

- `tests/test_demo3_run_request_packet.py` with `-rA`: `5 passed in 0.41s`; all four behavior-block nodes and the load-bearing node on PASSED lines.
- Acceptance command: `13 10 [] 1`. `git diff --quiet 293c49892d HEAD -- .planning/phases/37-fixture-end-to-end-package`: EXIT=0 (checked below).
- ruff on both files: `All checks passed!`; `_reach_offenders` on each: `{}`; no line over 100 columns.
- Background run (gate, packet, shard partition, consumption record, line-length regression, criteria gate): `94 passed in 142.25s (0:02:22)`, 0 failed. Commit 1ce74fdcf8; porcelain count 267.

### Quote digests (figures for plan 38-07 to compare; lines, sha256 of the UTF-8 text; no quote text here)

| Quote id | Lines | sha256 |
|----------|-------|--------|
| CR37-W2 | 26 | 8c8d6673d28567dd9cd894d2dca3b3fba1d1e61d14dda721e0c01c7674459066 |
| CR37-W3 | 28 | 989153b4c5a20f6018885f024e57dacda4be63d11d39bf107ee3d306cf77251b |
| CR37-W7 | 26 | 590dbf76f724b94411a5d68ce77c9e38a6724a21bb69a7a2ea0ece7b1d2cac31 |
| KNOWN-ITEMS | 12 | 05f4b920842c27554ce3bee52c82d35f07f7ef8d06bb736aee85f84b79bf0469 |
| CR37G-W1 | 45 | 7911715d14045b0fc7ebf4986273102ca6dd18ebaf8033a7048ed39103cb6a3f |
| CR37G-I3 | 19 | af6cfe1e3f94fe414e2f38ab485de675468df504dc3bff5027ac6277274b8fd4 |
| G5-CARRIED | 11 | 2a043609c14f0d4b0fa0937eaa04c36f15a51bc517d48a46dcb0f983c40467b6 |
| E4 | 18 | 32194322fffccbcd501991ced4e280bde28261e00f302231fa51aa809643101b |
| ORCHESTRATOR-DECISIONS | 11 | 88ab6f3f179d17de3ebcee1a3d9b58dac7cee26f560eda93f92a8eca1681ebb2 |
| SUITE-RESULTS | 16 | 3f6c5e068c362f8910f330c5ae7eb605b2c672b6927dc828fd888640b692af5c |
| KNOWN-FAILURES | 22 | efcf2f6353c69f68d9d9873af6725baf8520a91ac4ace1d0ed9a5f7f137bd53d |
| REPAIR-NOTE | 16 | 40c97ac95945aafe948dfac99748964c91444d382c126f56179e9fd111a43a55 |
| RESHARD-NOTE | 11 | d5b50131ea00c3452d33cff165a8ef349f79727058c67f41acf91164e76db99a |

## 38-07 start

N0 = 267 (git status --porcelain | wc -l), H0 = 96386f175c. All thirteen quote digests re-measured from the committed sources before the packet was rendered: each line count and sha256 equals the 38-06 table above.

## 38-07 Task 1 -- RED

- Backup sha256 of tests/demo3_run_request_packet.py: 6cce783ef032a348aa1ea01bd52f33f74d54d867bbccddc776bece35e023b75e. Packet sha256 before the disarm: c93cc469173f7d777bc3ffdf026ada21663474385ce5b87832f1dd18887328a2.
- Disarm (on disk, permitted by the runtime): the renderer's candidate-run table prints the Run A value in the Run B column for every row.
- Node `tests/test_demo3_run_request_packet.py::test_the_packet_shows_both_runs_with_the_same_rows`: `1 failed in 0.23s`
  - `AssertionError: run_id` / `assert ['RUN_A', 'RUN_A'] == ['RUN_A', 'RUN_B']`
- Restored by hand-edit; module sha256 6cce783ef032a348aa1ea01bd52f33f74d54d867bbccddc776bece35e023b75e (equal to backup); packet sha256 c93cc469173f7d777bc3ffdf026ada21663474385ce5b87832f1dd18887328a2 (equal to the pre-disarm value).
- The plan says the disarm prints Run A values for "one row"; the disarm made the change for every row, which fails the same assertion on the first row. The test reads the table of the committed packet and of the renderer's fresh output, so a renderer disarm is seen without rewriting the packet.

## 38-07 Task 1 -- GREEN

- `tests/test_demo3_run_request_packet.py` with `-rA`: `11 passed in 0.41s`; all six behavior-block nodes on PASSED lines.
- Verify command output: `(True, 0, True, True)`, EXIT=0.
- ruff on the two Python files: `All checks passed!`; `_reach_offenders` on each: `{}`; no line over 100 columns, no tab, no non-ASCII character. Commit 9891cc901f; porcelain count 267.

## 38-07 Task 2 -- stop and orchestrator decision

The first Task 2 run failed `test_the_packet_passes_the_wording_sweeps` with `['scanned.txt: bare word']`: the list of the eight `### CR37-W` heading lines (outside any quote block) carried the CR37-W6 title, which holds the swept bare word. The executor stopped and reported. Orchestrator decision: list the eight carried Warnings by id only (`WARNING_IDS_TEMPLATE`, `WARNING_TITLES_LINE`), derived by code from the review's headings; no title text outside a quote block; no sweep loosened. The packet was re-rendered; its sha256 changed from c93cc469173f7d777bc3ffdf026ada21663474385ce5b87832f1dd18887328a2 to 57d0cbe617a4a4056a6ca58642ad03d547d56e8c0b23962927c1c25950ce4602. The test `test_the_carried_warnings_are_listed_by_id_only` (added) includes a planted control: the CR37-W6 title as a packet line outside a quote block is reported by `hygiene_problems`.

## 38-07 Task 2 -- RED

Backup sha256 of tests/demo3_run_request_packet.py before both disarms: bf2302679e9fc627426e8240d56fc9d8b71a83680acfbc3315d8ed2330209827. Both on-disk disarms were permitted by the runtime; no substitution was needed.
- Disarm (1): `figure_problems` returns `[]`. Node `tests/test_demo3_run_request_packet.py::test_the_packet_carries_the_phase_37_figures_unchanged`: `1 failed in 0.42s`; `AssertionError: count pair fixture_evaluable post_criteria_counts` / `assert ([])`. Restored by hand-edit.
- Disarm (2): `scannable_text` returns the empty string. Node `tests/test_demo3_run_request_packet.py::test_review_packet_carries_no_agent_conclusion`: failed on `assert g.AGENT_CONCLUSION_PATTERN.search(p.scannable_text(outside)) is not None` (`assert None is not None`, searched text `''`). Restored by hand-edit.
- After both restores: module sha256 bf2302679e9fc627426e8240d56fc9d8b71a83680acfbc3315d8ed2330209827 (equal to backup); packet sha256 57d0cbe6... unchanged; `git diff --quiet` on the packet-adjacent skeleton record and docs: EXIT=0.

## 38-07 Task 2 -- GREEN

- `tests/test_demo3_run_request_packet.py` with `-rA`: `18 passed in 0.73s` (plan floor 16, plus the by-id test); the six Task 2 nodes and the Task 1 disclosure node on PASSED lines.
- Acceptance command output: `[] None None False` (figure_problems, AGENT_CONCLUSION_PATTERN, PREFERENCE_RE, "(Recommended)" in the scannable text).
- ruff on both files: `All checks passed!`; `_reach_offenders` on each: `{}`; no line over 100 columns, no tab, no non-ASCII character.
- Skeleton record sha256 108b06ee0ba55eeb6e45ae74fe9d6344edb33fcd7e19e016dfca994e2e14d5c0 unchanged; `record_problems` on it returns `[]`.
- Background run (packet, gate, draft, run_request, endpoints, live_reachable_rule, shard partition, consumption record, line-length regression, criteria gate, design gate): `168 passed in 245.12s (0:04:05)`, 0 failed. Commit aa9b02a164 (module, test file and re-rendered packet together); porcelain count 267.

## 38-08 start

N0 = 267 (git status --porcelain | wc -l), H0 = c1bf785909. Checkpoint record sha256 begins 108b06ee0ba55eeb6e45 and packet sha256 begins 57d0cbe617a4a4056a6c, both unchanged. No ruling record or ruling schema file exists under docs/demo3/.

## 38-08 Task 1 -- RED

Backup sha256 of tests/demo3_run_request_ruling_builder.py before any disarm: e7607e893a65bcfbf382382b45a9349c6a80e43754268670e830ffab00e23d4f. Disarm (3) of the plan was not attempted after (1) and (2) were denied (same class of edit).
- Disarm (1) (not-performed refusal removed, on disk): the Edit was denied verbatim: `Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Security Test Removal].` Not applied, not retried in any form.
- Disarm (2) (OWNER slot bound from Decline to give approval, on disk): denied with the same verbatim text `Reason: [Security Test Removal].` Not applied, not retried.
- File sha256 after both denials: e7607e893a65bcfbf382382b45a9349c6a80e43754268670e830ffab00e23d4f (equal to backup).
- Substitution (dispatch rule 3, developer-confirmed 2026-10-11): three in-memory load-bearing tests through the monkeypatch def parameter, each blinding one helper or constant, asserting the planted property, calling monkeypatch.undo(), and asserting it again:
  - `test_the_unperformed_refusal_is_load_bearing` blinds the helper `checkpoint_state` (refusal gone while blinded, back after undo); replaces disarm (1).
  - `test_the_owner_binding_rule_is_load_bearing` blinds the constant `TYPED_KINDS` (the kinds whose typed text binds a slot; module constant added to the builder so the predicate is a named constant): Decline then binds the OWNER slot, after undo it reads UNBOUND; replaces disarm (2).
  - `test_the_free_text_mapping_rule_is_load_bearing` blinds the constant `FREE_TEXT_RECORDED` to an offered value: an Other answer then reads as a mapped option value, after undo it does not; replaces disarm (3).
- A first attempt at the OWNER substitution patched the gate constant OTHER_FREE_TEXT; it failed because the builder's ambiguity refusal fired on the resulting entry (a different guard). It was replaced by the TYPED_KINDS constant above; no assertion of a planned test changed.

## 38-08 Task 1 -- GREEN

- `tests/test_demo3_run_request_ruling_builder.py` with `-rA`: `9 passed in 1.17s` (6 planned plus 3 load-bearing; floor raised to 9); all six behavior-block nodes and the three load-bearing nodes on PASSED lines.
- Acceptance command output: `refused False`. `_reach_offenders` on both files: `{}`. ruff on both files: `All checks passed!`; no line over 100 columns, no tab, no non-ASCII character.
- `test -e docs/demo3/RUN_REQUEST_RULING_RECORD.json; echo EXIT=$?` printed `EXIT=1`. Commit c275b8ac85; porcelain count 267.

## 38-08 Task 2 -- RED

Both on-disk disarms of the plan (binding_problems no longer comparing the changed paths with the checkpoint path; the oneOf of one item replaced by a permissive shape) belong to the class the runtime denied twice in Task 1 (`Reason: [Security Test Removal]`). They were not attempted and not retried; no on-disk disarm was applied in Task 2, and the builder file was not edited for a disarm.
- Substitution (dispatch rule 3): two in-memory load-bearing tests through the monkeypatch def parameter:
  - `test_the_changed_path_comparison_is_load_bearing` blinds the one helper `_other_paths` (the comparison of changed paths with the checkpoint path; the helper was split out of `binding_problems` for this, behaviour unchanged): the Phase 36 ruling commit is no longer reported as having changed a path other than the checkpoint record; after undo it is reported again. Replaces disarm (1); the planned node `test_the_binding_check_refuses_a_commit_that_is_not_the_ruling_commit` passes on its own.
  - `test_the_ruling_item_shapes_are_load_bearing` blinds the one helper `_shape` to constrain only the selection kind (the pairing of kind with label, notes, value and provenance is what rejects the mutant): the mutant `NOT_RULING_NOW beside an option value` is then admitted by the schema; after undo it is rejected. Replaces disarm (2).
- Mutant check (read once, not a RED): each of the ten mutants of `test_the_ruling_schema_rejects_an_incoherent_item` is rejected for its own reason (item shape for the item-level mutants, a root coupling branch for the listing and OWNER-slot mutants, a const for the status mutants, maxItems for the twelfth item).

## 38-08 Task 2 -- GREEN

- `tests/test_demo3_run_request_ruling_builder.py` with `-rA`: `17 passed in 12.55s` (12 planned, 5 load-bearing in total; floor raised to 17; plan 38-10 floor of 12 met).
- Acceptance: `test -e` on the ruling record and on the ruling schema each printed `EXIT=1`; `git diff --quiet c1bf785909 HEAD -- src docs CLAUDE.md <Phase 34 dir> <Phase 36 dir> <checkpoint record> <packet>` printed `EXIT=0`.
- Background run (ruling builder, gate, criteria ruling record, design ruling record, shard partition, consumption record, line-length regression): `116 passed in 57.95s`, 0 failed, 0 errors; `test_criteria_record_binds_to_the_ruling_commit` on a PASSED line.
- ruff on both files: `All checks passed!`; `_reach_offenders` on each: `{}`; no line over 100 columns, no tab, no non-ASCII character. Commits c275b8ac85 (Task 1) and d221485b09 (Task 2); porcelain count 267.

## 38-09 Task 1 -- GREEN

- `tests/test_demo3_run_request_hygiene.py` with `-rA`: `4 passed in 3.58s`; the four behavior-block nodes are on PASSED lines. Phase 37 `test_the_phase_37_file_list_is_complete` and `test_every_test_file_is_assigned_to_exactly_one_shard`: `2 passed in 2.19s`.
- Acceptance command: `21 3 True True`. Measured tree equals the plan's list: 21 files, 3 ruling files; no file added or dropped.
- Finding (not a RED): the plan's glob `tests/test_demo3_run_request_*.py` does not match `tests/test_demo3_run_request.py` (no underscore after `request`); the first run of the list test failed on exactly that file (`Extra items in the right set: 'tests/test_demo3_run_request.py'`). The exact path was added to `DISCOVERY_PATTERNS_38` beside the other exact paths; the pinned list is unchanged.
- `_reach_offenders` on the file: `{}`. ruff: `All checks passed!`. Commit d340c3ba13 (`tests/suite_shards.json`, `tests/test_demo3_run_request_hygiene.py`); porcelain count 267.

## 38-09 Task 2 -- RED

- Backup of `tests/test_demo3_run_request_hygiene.py` before the disarm: sha256 `086da1284ea8bc03643c9b673b982ce5f0c08a1dae6aaecc80d86594c834206d` (14 tests, green).
- Disarm attempted as the plan says (`_check_text` returns the empty string for the packet): the Edit was denied verbatim: `Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Security Test Removal].` Not applied, not retried in any form; the file on disk was not changed by it.
- Substitution (dispatch rule 3, developer-confirmed 2026-10-11): `test_the_packet_text_selection_is_load_bearing`, through the `monkeypatch` def parameter, blinds the one helper `packet.scannable_text` (to return the empty string): a discovery token planted in the packet's agent-authored text is then NOT reported; after `monkeypatch.undo()` it IS reported. Observed leg line: `packet text leg (reported, not reported, reported): True False True`. Floor raised from 14 to 15.

## 38-09 Task 2 -- GREEN

- `tests/test_demo3_run_request_hygiene.py` with `-rA`: `15 passed in 27.20s`; every node of the behavior block on a PASSED line, including the five parametrised legs (each `True False True`).
- Acceptance command: `file_problems_38(...)` printed `[]` for the real tree and the chain order is the plan's five codes. `_reach_offenders`: `{}`. ruff: `All checks passed!`. No line over 100 columns. Commit 5d107a3633; porcelain count 267.

## 38-09 Task 2 -- pre-gate targeted run

- Nineteen files of the plan's list, one background run: `312 passed in 203.03s (0:03:23)`. 0 failed, 0 errors. No test process left running.
- Per file PASSED counts: live_reachable_rule 5, run_request 17, run_request_draft 10, run_request_endpoints 14, run_request_gate 29, run_request_hygiene 15, run_request_packet 18, run_request_ruling_builder 17. Named pins on PASSED lines: `test_only_the_four_ruled_repository_paths_are_admitted`, `test_the_http_verb_allowlist_is_pinned_to_exactly_get`, `test_no_real_credential_or_key_material_in_the_repository`, `test_the_phase_37_file_list_is_complete`; `tests/test_lint_line_length_regression.py` 8 PASSED.
- `git diff --quiet -- src docs/demo1a docs/demo1b .gitignore pyproject.toml CLAUDE.md; echo EXIT=$?` printed `EXIT=0`.
- `test -e docs/demo3/RUN_REQUEST_RULING_RECORD.json; echo EXIT=$?` printed `EXIT=1`. `git diff --quiet HEAD -- <checkpoint record> <packet>` printed `EXIT=0`; sha256 prefixes `108b06ee0ba55eeb6e45` and `57d0cbe617a4a4056a6c`.

## Pre-gate review-fix round (CR38-W1, W4, W5, W7, W8)

Natural REDs: each defect exists in the code today, so no disarm is used. Each entry is the named
node failing on its own assertion against the unfixed code, then passing after the fix.

### CR38-W1 (bound draft carries the typed text as typed)

RED, before the fix (`-rf --tb=no`, two node ids):
- `FAILED tests/test_demo3_run_request_ruling_builder.py::test_the_bound_draft_carries_each_typed_slot_text_as_typed`
  on `assert row["value"] == typed` (the slot read the escaped form beginning with a backslash and the letter s).
- `FAILED tests/test_demo3_run_request_ruling_builder.py::test_a_typed_slot_text_off_one_line_is_refused_not_bound`
  on the state assertion (BOUND_FROM_TYPED_TEXT where UNBOUND_VALUE_REFUSED is required).
- Summary line: `2 failed in 0.21s`.

GREEN, after the fix: `tests/test_demo3_run_request_ruling_builder.py` `19 passed in 14.30s`.

### CR38-W4 (checkpoint_state: MALFORMED)

RED, before the fix (`-rf --tb=short`):
- `FAILED tests/test_demo3_run_request_gate.py::test_a_damaged_record_reads_malformed_never_performed`
  on `assert g.checkpoint_state(form) == "MALFORMED", label` with label `empty text`
  (`assert 'PERFORMED' == 'MALFORMED'`). Summary line: `1 failed in 0.75s`.
- `test_the_ruling_builder_refuses_a_malformed_record_state` was added after the gate edit (a stray
  command in the same call was denied by the guard and the append did not run), so its RED was not
  observed on its own; its first assertion is the gate assertion that was observed failing above.
  The builder already raised CheckpointMalformedError for these forms through asked_item_problems.

GREEN, after the fix: `tests/test_demo3_run_request_gate.py` and
`tests/test_demo3_run_request_ruling_builder.py` together `50 passed in 14.45s`.

### CR38-W5 (asked_on: full match and a real calendar date)

RED, before the fix (`-rf --tb=short`):
- `FAILED tests/test_demo3_run_request_gate.py::test_apply_answers_refuses_a_malformed_or_impossible_date_before_rendering`
  at the first refusal case (`2026-10-12` followed by a line feed): `Failed: DID NOT RAISE
  <class 'demo3_run_request_gate.AnswerRefusedError'>`. Summary line: `1 failed in 0.37s`.

GREEN, after the fix: both touched test files together `51 passed in 14.84s`.

### CR38-W7 (the build path runs record_problems)

RED, before the fix (`-rf --tb=short`):
- `FAILED tests/test_demo3_run_request_ruling_builder.py::test_the_ruling_builder_runs_record_problems_before_building`
  on `assert _refusal_of(form) == "CheckpointMalformedError"` with label `crlf line endings`
  (`assert None == 'CheckpointMalformedError'`). Summary line: `1 failed in 0.32s`. The form list is
  ordered, so the altered-question form (already refused through asked_item_problems) passed first;
  the edited-header and edited-unruled-block forms were not reached before the fix and were first
  observed after it.

GREEN, after the fix: both touched test files together `52 passed in 14.45s`.

### CR38-W1 follow-up (edge-whitespace slot values refused)

RED, before the fix (`-rf --tb=short`, three nodes selected):
- `FAILED tests/test_demo3_run_request_ruling_builder.py::test_an_edge_whitespace_slot_value_is_refused_and_the_record_validates`
  at label `leading space`: `('BOUND_FROM_TYPED_TEXT', ...) != ('UNBOUND_VALUE_REFUSED', ...)`.
  Summary line: `1 failed, 2 passed in 0.53s`. The two passing nodes were the revised W1 test and the
  other-classes test, which were already green (no refusal found for accented, curly-quote, very
  long or interior no-break-space text).
- After the `_bind_one` fix, a first run failed the same node on the schema (the stored notes field
  of the no-break-space forms starts with a raw non-ASCII space, refused by the pinned pattern);
  the schema assertion was then limited to the two ASCII-space forms.

GREEN, after the fix: both touched test files together `54 passed in 15.29s`.

### CR38R2-C1 (non-ASCII edge whitespace refused at record time)

RED, before the fix (`-rf --tb=short`):
- `FAILED tests/test_demo3_run_request_ruling_builder.py::test_a_non_ascii_edge_space_is_refused_at_record_time_not_after_the_ruling`
  on the first assertion, `with pytest.raises(g.NotesNotRepresentableError): g.encode_notes(typed)`:
  `Failed: DID NOT RAISE <class 'demo3_run_request_gate.NotesNotRepresentableError'>`.
  Summary line: `1 failed, 25 passed in 14.80s`. The interior no-break-space control and the
  thirteen-class property test `test_every_recorded_typed_text_class_builds_and_validates_against_the_schema`
  were already green (they state the invariant; they were not expected to fail).
- The revision of `test_an_edge_whitespace_slot_value_is_refused_and_the_record_validates` was made
  together with the fix and its RED was not observed separately.

GREEN, after the fix: both touched test files together `57 passed in 19.27s`.

## 38-10 Task 1 -- the gate is reached and not performed

N0 = 267. K = 565dd1c750a6e01cd3d2d1096b522492d717193d.

1. Preconditions on K:
   - `git ls-files --error-unmatch $PH/38-09-SUMMARY.md` printed the path, EXIT=0.
   - `git diff --quiet -- src tests docs/demo3 $PH/38-REVIEW-PACKET.md $REC; echo EXIT=$?` -> `EXIT=0`.
   - `git status --porcelain -- CLAUDE.md | wc -l` -> `0`.
2. Targeted run (seven files, background, no other test process): `140 passed in 56.79s`.
3. Verify command output: `([], 'NOT_PERFORMED', [None, None, None, None, None, None, None, None, None, None, None], [None, None, None, None, None, None, None, None, None, None, None], True, False)`, EXIT=0.
4. No ruling record: RUN_REQUEST_RULING_RECORD.json EXIT=1; RUN_REQUEST_RULING_RECORD.schema.json EXIT=1; tests/test_demo3_run_request_ruling_record.py EXIT=1.
5. Tracking: K = 565dd1c750a6e01cd3d2d1096b522492d717193d, T = 565dd1c750a6e01cd3d2d1096b522492d717193d, `git rev-list --count "$K..$T"` -> `0`.
6. Ask calls: `(('REQUEST', 'TARGET', 'SHA', 'OWNER'), ('SCOPE', 'W1', 'CARRIED_RESHARD', 'CARRIED_CODE'), ('CARRIED_CRLF', 'CARRIED_WARNINGS', 'CARRIED_REPAIR'))`; QUESTIONS_DIGEST `71b0b29320ad196bdf905fa3827ee33668aabebc4f2d589e05a9b5118a4f3e4c`.

All eleven items read NOT YET ASKED and NOT YET RULED. This section records no ruling.

## 38-11 Task 1 -- branch

N0 = 267. H0 (Task 1 start) = 728b4d5aa483349173b1e18057af01cbf8aae00d.
Branch P (performed): the REQUEST command printed `PERFORMED REQUEST_RULED` with ruled ids
[REQUEST, TARGET, SHA, OWNER, SCOPE, W1, CARRIED_RESHARD, CARRIED_CODE, CARRIED_CRLF,
CARRIED_WARNINGS, CARRIED_REPAIR] and unruled ids []. Case P-ruled. This section quotes no answer.

Preflight (P1): `git rev-list HEAD | grep -cx $R` -> 1; `grep -cx $K` -> 1;
`git show --name-status --format= $R` -> one line, `M` on the checkpoint record only;
`git diff --quiet $R HEAD -- <record>` EXIT=0; `git diff --quiet $K HEAD -- src tests docs/demo3
<packet>` EXIT=0; the three RULING_FILES absent.

Build (P2): `write_outputs(ruling_commit=R, packet_commit=K)` from a scratchpad script; printed
`written`, EXIT=0, no refusal.
- docs/demo3/RUN_REQUEST_RULING_RECORD.json sha256
  38074b89a7cd0c744d1a3cfcaa5a117b2021ca044c0ff09d08e174d836549bf0
- docs/demo3/RUN_REQUEST_RULING_RECORD.schema.json sha256
  f2b20edc54d48a116508528d30e32040d156dbad930506931ba568de388d051b

Tests (P5): new file `7 passed in 21.99s` (all seven nodes on PASSED lines under -rA). Eight-file
background run (new file, ruling builder, hygiene, gate, w1 reach, shard partition, consumption
record, credential sweep): `149 passed in 270.32s (0:04:30)`.
Ruff check and format check on the new file: clean; `_reach_offenders` -> `{}`; 0 lines over 100.
Commit 92723e957c4c8cfc8536eb6150107315337f9d88 lists A record, A schema, M suite_shards.json,
A test file; porcelain 267. `tests/test_lint_line_length_regression.py`: `8 passed in 2.66s`.
No on-disk disarm: each test carries its own in-memory planted control.

## 38-11 Task 2 -- close-out targeted run

38-11 Task 2 H0: c1ff1e0a91041675ab008b07e1827b7542de3fd3

REQUEST command output (case P-ruled): `PERFORMED REQUEST_RULED` ruled ids [REQUEST, TARGET, SHA,
OWNER, SCOPE, W1, CARRIED_RESHARD, CARRIED_CODE, CARRIED_CRLF, CARRIED_WARNINGS, CARRIED_REPAIR],
unruled ids [].

Close-out targeted run (19 files, background): `307 passed in 252.87s (0:04:12)`; 0 failed.
Binding test file alone with -rA: `7 passed in 17.52s`, with
`PASSED tests/test_demo3_run_request_ruling_record.py::test_run_request_record_binds_to_the_ruling_commit`.
`git diff --quiet -- src CLAUDE.md .gitignore pyproject.toml docs/demo1a docs/demo1b
docs/demo3/FIXTURE_RUN_COMPARISON.json docs/demo3/FIXTURE_RUN_COMPARISON.md; echo EXIT=$?` -> `EXIT=0`.

## 38-11 Task 2 -- requirement derivations

GATE-01 (ticked): the request record, its closed schema and view, the draft amendment and the named
no-run and not-applied tests are carried by tests/test_demo3_run_request.py,
test_demo3_run_request_draft.py, test_demo3_run_request_endpoints.py,
test_demo3_run_request_packet.py, test_demo3_run_request_hygiene.py and
test_demo3_run_request_gate.py, all inside the close-out run above (`307 passed`, 0 failed);
the transport allowlist tests of tests/test_demo1b_github_transport.py are in the same run.

GATE-02 (ticked, case P-ruled): K = 565dd1c750a6e01cd3d2d1096b522492d717193d;
R = d667f67bdae58ed821e0758f7c6423d7d730e7a7; the ruling record is
docs/demo3/RUN_REQUEST_RULING_RECORD.json (sha256
38074b89a7cd0c744d1a3cfcaa5a117b2021ca044c0ff09d08e174d836549bf0), committed at
92723e957c4c8cfc8536eb6150107315337f9d88. The binding test file read `7 passed` (no failed, no
error) with test_run_request_record_binds_to_the_ruling_commit on a PASSED line. The REQUEST
command printed `PERFORMED REQUEST_RULED`. Items reading ruled: REQUEST, TARGET, SHA, OWNER, SCOPE,
W1, CARRIED_RESHARD, CARRIED_CODE, CARRIED_CRLF, CARRIED_WARNINGS, CARRIED_REPAIR. Items reading
open: none. All three tick conditions hold. No answer text is quoted here.

## 38-11 Task 2 -- ticks

REQUIREMENTS.md edited by hand on raw bytes (script in the scratchpad): the checkbox lines and the
traceability rows of GATE-01 and GATE-02. Line-ending counts before and after: 0 CRLF pairs, 155
bare LF, unchanged (the file measured all-LF at H0). `git diff --numstat` against H0: `4	4`.
