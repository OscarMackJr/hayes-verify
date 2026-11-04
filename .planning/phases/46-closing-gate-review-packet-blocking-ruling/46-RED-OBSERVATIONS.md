# Phase 46 -- RED and GREEN observations

Append-only, LF-only. Pytest output verbatim. No line here is a developer ruling.

## 46-01 Task 1

RED. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`,
with `QUESTIONS_DIGEST = "0" * 64` in the test file.

Failing node `tests/test_v6_closing_gate.py::test_questions_are_pinned_neutral_and_within_tool_limits`,
on its digest assertion (every sweep assertion above it passed):

```
>       assert questions_digest() == QUESTIONS_DIGEST
E       AssertionError: assert 'df1f70d67d8d...4c0cba8aeb68b' == '000000000000...0000000000000'
tests\test_v6_closing_gate.py:190: AssertionError
FAILED tests/test_v6_closing_gate.py::test_questions_are_pinned_neutral_and_within_tool_limits
1 failed, 4 passed in 0.53s
```

Digest measured separately with `./.venv/Scripts/python.exe` over the ordered (item, header, title,
question, labels, descriptions, multiSelect) rows, `sort_keys=True`, separators `(",", ":")`:
`df1f70d67d8d9b74561d2b930837ca7769959ad8826e21d89494c0cba8aeb68b`. Its first 12 and last 13 hex digits
equal the truncated value the RED run printed. Pinned as `QUESTIONS_DIGEST`.

GREEN. Same command, after the pin and the lint fix to `tests/v6_closing_gate.py` (final file):

```
5 passed in 0.40s
```

Shard checks before the Task 1 commit. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_suite_shard_completeness.py`, with the shard-6 row and the provisional estimate row in place:

```
46 passed in 34.74s
```

## 46-01 Task 2

T-46-06, explicit base `068b5237e1` (the commit that created this plan). Command:
`git diff --quiet 068b5237e1 HEAD -- 'tests/demo3_run_request_*.py' 'tests/test_demo3_run_request_*.py' 'tests/test_demo3_debt_*.py' tests/demo3_design_gate.py tests/demo3_criteria_gate.py; echo EXIT=$?`

```
EXIT=0
```

Command:
`git status --porcelain -- 'tests/demo3_run_request_*.py' 'tests/test_demo3_run_request_*.py' 'tests/test_demo3_debt_*.py' tests/demo3_design_gate.py tests/demo3_criteria_gate.py`

```
 M tests/demo3_run_request_draft.py
```

Single-file run. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`

```
5 passed in 0.41s
```

It differs from the provisional row (`5 passed in 0.40s`), so that row's `seconds` and
`summary_line` were updated to 0.41 and the line above.

Shard checks. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_suite_shard_completeness.py`

```
41 passed in 30.71s
```

## 46-02 Task 1

RED. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`,
over a first draft of `tests/v6_closing_gate.py` with four checks absent: the header without the
two SGATE-02 / D46-03 statements, `checkpoint_state` without the misplaced-ruling-line reading,
`record_problems` without the carriage-return check, `write_skeleton` without its refusal.
Each test failed on its own assertion:

```
>           assert header.count(statement) == 1, statement
E           AssertionError: No answer starts or prepares a run, edits CLAUDE.md or changes the transport allowlist.
E           assert 0 == 1
>       assert g.checkpoint_state(in_header) == "PERFORMED"
E       AssertionError: assert 'NOT_PERFORMED' == 'PERFORMED'
>           assert problem in g.record_problems(form), label
E           AssertionError: a carriage return
E           assert 'record: carriage return present' in []
>       with pytest.raises(g.RulingPresentError):
E       Failed: DID NOT RAISE <class 'v6_closing_gate.RulingPresentError'>
FAILED tests/test_v6_closing_gate.py::test_the_skeleton_header_carries_every_pinned_statement
FAILED tests/test_v6_closing_gate.py::test_checkpoint_state_is_not_performed_until_a_ruling_exists
FAILED tests/test_v6_closing_gate.py::test_a_damaged_record_reads_malformed
FAILED tests/test_v6_closing_gate.py::test_the_skeleton_writer_refuses_to_overwrite_a_ruling
4 failed, 6 passed in 0.66s
```

An earlier RED run over the same draft failed the state test sooner, on a real defect: the header
named the ruling heading in backticks, so the skeleton held `### Developer Ruling` 15 times, not
14. The header now says "the body under its Developer Ruling heading". That run:

```
E       AssertionError: assert 15 == 14
4 failed, 6 passed in 0.70s
```

The import check (`test_the_gate_module_imports_nothing_network_capable`) was already clean over
the module. Its RED is the same `import_problems` call over a copy of the module with
`import urllib.request` appended under a temporary root, asserted `== []` by a scratchpad script
run with `./.venv/Scripts/python.exe`:

```
AssertionError: ['v6_closing_gate.py: network-capable import urllib']
```

The test keeps that planted copy as its own negative control.

GREEN. Same command, final module:

```
10 passed in 0.58s
```

Acceptance one-liner: `[] NOT_PERFORMED 14 False`.

## 46-02 Task 2

RED. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`,
over a first draft of `tests/v6_closing_gate.py` whose `apply_answers` returned its input
unchanged (no fill, no refusal). Each new test failed on its own assertion:

```
>       assert g.checkpoint_state(ruled) == "PERFORMED"
E       AssertionError: assert 'NOT_PERFORMED' == 'PERFORMED'
>           assert g.decoded_notes(applied, item) == typed, item
E           AssertionError: NEXT_NONE
>       assert g.ruled_selection(text)["DEBT_T45_62"] == "Other"
E       AssertionError: assert None == 'Other'
>       with pytest.raises(g.AnswerRefusedError):
E       Failed: DID NOT RAISE <class 'v6_closing_gate.AnswerRefusedError'>
>       assert g.asked_question(clean, item) == g.QUESTIONS[item]
E       AssertionError: assert None == 'How do you rule on debt item T-43-63 (GC43-IN-06), quoted from its source record in the review packet section � DEBT_...on names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.'
FAILED tests/test_v6_closing_gate.py::test_apply_answers_refuses_what_it_cannot_store
FAILED tests/test_v6_closing_gate.py::test_typed_text_round_trips_exactly - A...
FAILED tests/test_v6_closing_gate.py::test_free_text_is_never_mapped_onto_an_option
FAILED tests/test_v6_closing_gate.py::test_a_ruled_item_is_never_overwritten_is_load_bearing
FAILED tests/test_v6_closing_gate.py::test_asked_item_checks_fire_on_an_altered_question_or_unoffered_selection
5 failed, 10 passed in 0.74s
```

(The `�` above is the console's rendering of the section sign; the test text holds `chr(0xA7)`.)

The refusal test's RED above landed on its precondition. A second draft removed only the two
lines of the multi-select refusal from the final module. Command: the same, with node
`tests/test_v6_closing_gate.py::test_apply_answers_refuses_what_it_cannot_store`:

```
answers = {'NEXT': ('request a new run authorization in a later milestone', None)}
>       with pytest.raises(g.AnswerRefusedError):
E       Failed: DID NOT RAISE <class 'v6_closing_gate.AnswerRefusedError'>
1 failed in 0.45s
```

Load-bearing leg, in memory: `test_a_ruled_item_is_never_overwritten_is_load_bearing` sets
`_is_unruled` to always-True with the `monkeypatch` fixture, asserts the ruled item is
overwritten, then `monkeypatch.undo()` and asserts the refusal again.

GREEN. Same command, final module (sha256 `1e8d2c4a2f33e5dad71bb4205ca580fa49e60627b953d32999240d32144772c6`
restored from the scratchpad copy before this run):

```
15 passed in 0.79s
```

## 46-03 Task 1

S12 stop first (HEAD 75427a7917, 0 edits): Task 1's ACCEPT_WHY condition conflicted with the 46-02
tests at `tests/test_v6_closing_gate.py` L494-546. Ruled by the developer as R46-04 ("Amend 46-02
inputs (Recommended)") and R46-05 ("Use that reading"), recorded in `46-RULINGS-EXECUTE.md` at
d5e340e799. Nothing in this ledger is a ruling.

Conflict observed with the final module and the 46-02 tests unamended. Command:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`

```
E               v6_closing_gate.AnswerRefusedError: ACCEPT_WHY: asked without ACCEPT recorded as 'Do not accept'
FAILED tests/test_v6_closing_gate.py::test_apply_answers_refuses_what_it_cannot_store
FAILED tests/test_v6_closing_gate.py::test_typed_text_round_trips_exactly - v...
FAILED tests/test_v6_closing_gate.py::test_free_text_is_never_mapped_onto_an_option
3 failed, 12 passed in 0.78s
```

46-02 lines changed under R46-04 (HEAD-at-d5e340e799 line numbers; nothing outside L494-546):
- L495 `g.apply_answers(skeleton, {"ACCEPT_WHY": ("Other", nbsp)}, ...)` now applies
  `_with_trigger("ACCEPT_WHY", "Other", nbsp)`; the NBSP `__cause__` assertion is unchanged.
- L498 `recorded = _applied("ACCEPT_WHY", "Other", nbsp, not_representable=flagged)` now an
  `apply_answers` call over `_with_trigger(...)` with the same flag; the NOT REPRESENTABLE,
  selection_kind, ruled_value and record_problems assertions are unchanged.
- L504, L505 the two flagged refusals now pass `_with_trigger(...)` answers, so each is refused for
  its own notes reason and not for the condition.
- L515 and L524 (`test_typed_text_round_trips_exactly`) and L543
  (`test_free_text_is_never_mapped_onto_an_option`): `_applied(...)` became
  `_applied_with_trigger(...)`; every assertion in those loops is unchanged.
- Added: one comment line after L493; the helpers `_with_trigger` and `_applied_with_trigger` after
  L508; after L528, `every["ACCEPT"] = ("Do not accept", None)`. The 13-provenance count at L532 stands
  unchanged, because all 13 single-select items are still applied.

RED. First draft = the final module with the four Task 1 checks absent (`_duplicate_labels`
returns [], `_is_contradictory` returns False, `_check_conditions` and `_conditional_problems`
no-ops); final sha256 `46c4cb6bdb0e0ad25dac4e43f4d4404c8ef24de1be7951d4b2a1481620cb42d5`, draft
`aaa4a18c629f94b68dbe3b3f21a95dfe06c80023755063470bbf60462c4a84f3`. Same command:

```
>       with pytest.raises(g.AnswerRefusedError):
E       Failed: DID NOT RAISE <class 'v6_closing_gate.AnswerRefusedError'>
        answers = {"NEXT": ((STEPS[2],), None), "NEXT_NONE": (NONE_NOW, None)}
>       assert g.pair_state(pair) == "CONTRADICTORY"
E       AssertionError: assert 'CONSISTENT' == 'CONTRADICTORY'
FAILED tests/test_v6_closing_gate.py::test_multi_select_round_trips_and_refuses
FAILED tests/test_v6_closing_gate.py::test_the_next_pair_reads_contradictory_and_stays_not_ruled
FAILED tests/test_v6_closing_gate.py::test_accept_why_is_conditional_on_do_not_accept
FAILED tests/test_v6_closing_gate.py::test_the_multi_select_rule_is_load_bearing
4 failed, 15 passed in 1.05s
```

Load-bearing legs, in memory (`monkeypatch` fixture parameter): `_duplicate_labels` disarmed to
`[]` lets the planted duplicate apply and the planted duplicate record pass record_problems;
`_is_contradictory` disarmed to False makes the planted pair read CONSISTENT; `undo()` restores
both.

Module lines removed, each inside an extended function: `asked_item_problems` (docstring line, the
multi-select sentinel-only line), `record_problems` (the unruled-differs condition),
`selection_kind` (docstring line), `ruled_value` (docstring line), `apply_answers` (signature
annotation, docstring line, the multi-select refusal, the notes-line call, the body call).
`MULTI_SELECT_BODY_PROBLEM`, `MULTI_SELECT_REFUSAL` and `_RULING_LINE_PREFIXES` stay byte-identical;
the tuple gains one inserted line.

GREEN. Final module restored (sha256 equal to the backup above). Same command:

```
19 passed in 0.85s
```

## 46-03 Task 2

Both files additive in this task (`git diff --numstat`: module 206/0, tests 151/0). Command for every
run below: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`

RED, draft A: the final module (sha256
`cf906bcae99e88106bf334ae6eb75d2c9fbcf9a4ec86a043f7ca666e94e79ca2`) with `_unasked_problems`,
`_condition_gate_problems` and `_provenance_problems` returning `[]` (draft sha256
`639a9b11be702e6bfbc43048ea686720cb812165dbcaea464391c15cee112d3c`):

```
>       assert g.gate_problems(skeleton) == [f"{item}: not asked" for item in g.REQUIRED_ITEMS]
E       AssertionError: assert [] == ['NEXT: not a...t asked', ...]
>       assert g.gate_problems(planted) == [problem]
E       assert [] == ['NEXT: prove...a valid date']
FAILED tests/test_v6_closing_gate.py::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer
FAILED tests/test_v6_closing_gate.py::test_gate_problems_is_load_bearing - as...
2 failed, 21 passed in 1.00s
```

RED, draft B: the final module with the rehearsal planted, so `rehearse` returns CRLF text and
`REHEARSAL_FORM_NAMES` lacks `next_all_four` (draft sha256
`f476c1866c316f9dfbecfc5cdb6a64d8662bc8b34233f0d00755d633d55582b9`):

```
>               assert g.gate_problems(g.rehearse(name)) == [], name
E               AssertionError: all_accept
>           assert g.record_problems(form) == [], name
E           AssertionError: all_accept
>       assert old in text
>       assert g.REHEARSAL_FORM_NAMES == EXPECTED_FORM_NAMES
E         At index 7 diff: 'next_other_text' != 'next_all_four'
FAILED tests/test_v6_closing_gate.py::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer
FAILED tests/test_v6_closing_gate.py::test_every_record_check_holds_over_every_rehearsed_form
FAILED tests/test_v6_closing_gate.py::test_gate_problems_is_load_bearing - as...
FAILED tests/test_v6_closing_gate.py::test_rehearsal_covers_every_required_form
4 failed, 19 passed in 1.00s
```

Load-bearing legs, in memory (`monkeypatch` fixture parameter):
- `_provenance_problems` disarmed to `[]` lets a provenance line that names AskUserQuestion but is
  not the orchestrator's sentence pass `gate_problems`; `undo()` restores the problem.
- The removed-provenance form stays caught under that disarm, because removing the line also
  breaks the 46-02 three-line grammar that `record_problems` checks.
- `_unasked_problems` disarmed to `[]` makes `gate_problems(skeleton) == []`; `undo()` restores
  the 13 problems.

Acceptance one-liner: `./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import v6_closing_gate as g; s=g.render_checkpoint_skeleton(); r={n: g.gate_problems(g.rehearse(n)) for n in g.REHEARSAL_FORM_NAMES}; print(len(g.gate_problems(s)), sorted(n for n, p in r.items() if p))"`

```
13 ['do_not_accept_without_reason', 'partial_call_1']
```

Rehearsal: `record_problems == []` over all 13 forms; 0 failed. GREEN, final module restored (sha256
equal to the backup above):

```
23 passed in 1.08s
```

## 46-03 Task 3

The record was written by code only:
`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import v6_closing_gate as g; g.write_skeleton()"`.
The file did not exist before. It is the unruled skeleton: no ruling line, no selection, no typed
text. Check:

```
True 0 NOT_PERFORMED
```

Added `_check_record_text`, `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` (reads
`g.CHECKPOINT_PATH`; no CR, `record_problems == []`, state in NOT_PERFORMED / PERFORMED, header
equal to the skeleton's, and equal to the skeleton while NOT_PERFORMED) and its in-memory twin
`test_the_committed_record_check_holds_over_a_rehearsed_form`, parametrised over the 13
REHEARSAL_FORM_NAMES. No test applies `gate_problems` to the record on disk (R46-02). Test file
additive in this task.

Summary line, `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`:

```
37 passed in 1.22s
```

Credential sweep with the record present, `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_aa4_suite_credential_sweep.py`:

```
29 passed in 48.94s
```

## 46-04 Task 1

Both files additive in this task (`git diff --numstat`: module 30/0, tests 124/0). N0 = 268 at
dispatch and when re-measured first; HEAD e4255090c5.

Re-measured before pinning:

```
$ git show ba327723bc:CLAUDE.md | sha256sum
615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1 *-
$ git show ba327723bc:CLAUDE.md | wc -c
9477
$ git show ba327723bc:src/hayes_verify/demo1b_github_transport.py | sha256sum
47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0 *-
```

Both equal the plan's values. PLANTED_COMMIT measured:

```
$ C=$(git log -1 --format=%H ba327723bc -- CLAUDE.md); echo C=$C
C=de26f2aedd0b7a595b0aa0d4c909744db2a4c687
$ git rev-parse "$C~1"
cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43
$ git diff --quiet "$C~1" "$C" -- CLAUDE.md; echo EXIT=$?
EXIT=1
```

PLANTED_COMMIT = `cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43` (its CLAUDE.md: 7646 bytes, sha256
`942fa129db3a74d873dea349671cfe24909998e07b5b43c74cf57f41ccfa9ca3`; the transport file is absent
there). The ledger holds no freeze line, so K resolves to HEAD until plan 46-08 records it.

Command for every run below: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py tests/test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged tests/test_demo3_run_request_endpoints.py::test_the_transport_digest_is_bound`

RED. Drafts = the final files with the checks absent and K planted: in the module `freeze_commit`
is an unanchored `re.search` with no repeat refusal; in the test file `_freeze_commit_for_test`
returns PLANTED_COMMIT. Final module sha256
`57115d00b95945cf490a684653d92edf915e097ca8d796ac481e8dce989c8e6d`, draft
`5e5a2e86845bade0b3770c17dc6dc405846fd1b9f2d06989cc0f18d7bbfc0925`; final test file
`dbfcfc315dd8b1778059f15f560f7a3719542a515dc51ce6ae78b20bff8072a0`, draft
`cd88eb18624ca5c60175c061a00cd434ed6c8c43d3ba93a055491d57374bd151`.

```
>           assert g.freeze_commit(f"before\n{planted}\nafter\n") is None, name
E           AssertionError: indented
>       assert reader.is_ancestor(g.OPENING_COMMIT, freeze, repository_root=g.REPO_ROOT)
E       AssertionError: assert False
>       assert _freeze_commit_for_test() != PLANTED_COMMIT
E       AssertionError: assert 'cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43' != 'cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43'
>       assert _pin_problems(freeze, g.TRANSPORT_PATH, g.TRANSPORT_SHA256) == []
E         Left contains one more item: 'src/hayes_verify/demo1b_github_transport.py: absent at cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43'
FAILED tests/test_v6_closing_gate.py::test_the_freeze_commit_line_is_read_exactly
FAILED tests/test_v6_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees
FAILED tests/test_v6_closing_gate.py::test_the_claude_md_pin_is_load_bearing
FAILED tests/test_v6_closing_gate.py::test_the_transport_allowlist_is_unchanged_over_committed_trees
4 failed, 39 passed in 6.01s
```

The CLAUDE.md test failed first on its ancestry assertion (the planted commit precedes the opening
commit); its blob, digest and size assertions follow, and the load-bearing test pins all three
problems at the planted commit.

Load-bearing leg, in memory (`monkeypatch` fixture parameter): `_freeze_commit_for_test` set to
return PLANTED_COMMIT makes `_claude_problems` report the blob difference, the digest and the size
(7646 against 9477); `monkeypatch.undo()` restores K and the problems are `[]`.

GREEN. Final files restored (sha256 equal to the saved finals above). Same command:

```
43 passed in 7.39s
```

`grep -c "open(.CLAUDE.md\|Path(.CLAUDE.md\|ROOT / .CLAUDE.md" tests/test_v6_closing_gate.py tests/v6_closing_gate.py`:

```
tests/test_v6_closing_gate.py:0
tests/v6_closing_gate.py:0
```

S9: `_reach_offenders` over both files returns `{}`; longest line 100 columns, no tab, no CR, one
trailing LF.

## 46-04 Task 2

Test file additive in this task (`git diff --numstat`: 103/0). Command for every run below:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`

RECORD_FIELD_LABELS measured before pinning: the `**...:**` field labels of
`render_checkpoint_skeleton()` are `Options offered, in order:`, `Presented in:` and
`Question as asked:`; the 13 rehearsed forms add `Free-text notes (verbatim):`,
`Option selected (verbatim):`, `Options selected (verbatim):` and `Provenance:` (all in the
first form, none in the other 12). None matches `(?i)target|commit sha|owner|approval|scope:`.
No INTENT_VALUES member carries a FORBIDDEN_VALUE_TOKENS token; the token list is as the plan
names it, unwidened and unnarrowed.

RED. Draft = the final test file with `_action_problems` returning `[]`. Final sha256
`d699ce75ce93a9d1b1f2b02882f8209678f184db760bdbb1684b8ff23af05610`, draft
`142d6f36a0914e42ca061e5d4d6a148358aa2e4c85c3fd26e466a28e53b3286b`.

```
>       assert _action_problems(planted_value, labels, g.HEADER_STATEMENTS) == [
E       AssertionError: assert [] == ['value RUN_S...arries START']
>       assert _action_problems(planted, RECORD_FIELD_LABELS, g.HEADER_STATEMENTS) == caught
E       AssertionError: assert [] == ['value RUN_S...arries START']
FAILED tests/test_v6_closing_gate.py::test_no_answer_value_starts_a_run - Ass...
FAILED tests/test_v6_closing_gate.py::test_the_no_action_rule_is_load_bearing
2 failed, 41 passed in 3.11s
```

Load-bearing leg, in memory (`monkeypatch` fixture parameter): FORBIDDEN_VALUE_TOKENS set to `()`
silences the planted value `RUN_STARTED`; `monkeypatch.undo()` restores the report. The planted
field `**Target:**` and a header without the no-action sentence are each reported.

GREEN. Final file restored (sha256 equal to the saved final above). Same command:

```
43 passed in 3.11s
```

S9: `_reach_offenders` over both files returns `{}`; longest line 100 columns, no tab, no CR, one
trailing LF.

## 46-05 Task 1

N0 = 268 at dispatch and re-measured first (HEAD e879385f49). Command for the single-file runs:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py`

Opening texts swept before pinning (PREFERENCE_RE, AGENT_CONCLUSION_PATTERN,
`builder.authorizing_text_problems`, BARE_WORD, DISCOVERY_TOKENS, a digit search outside TITLE):
5 texts, 0 hits. None was reworded.

RED. Draft = the final module with the CR refusal removed from `slice_quote` and the
OPENING_STATEMENTS loop removed from `render_review_packet`. Final module sha256
`be6a7cfba964e8f45bf38f56dc15fc254da09289c686dd3e24b4bfb3b8f1f13d` saved outside the repository,
draft `f8875acb0d9bdcf19c74748be1c1fdbd9f9a71bda9164a8fc0d5c3760a251b73`.

```
>       with pytest.raises(p.QuoteMarkerError, match="carriage return"):
E       Failed: DID NOT RAISE <class 'v6_closing_packet.QuoteMarkerError'>
>       assert _opening_problems(rendered) == []
E       AssertionError: assert ['missing bef...nt-prepared.'] == []
FAILED tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source
FAILED tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared
2 failed in 1.08s
```

GREEN. Final module restored (sha256 equal to the saved final above). Same command:

```
2 passed in 1.01s
```

After the ruff fixes made by hand (import form, `functools.cache`, parenthesised literals; no text
changed), same command: `2 passed in 0.99s`. That line is the provisional estimate row.

Shard row: `tests/test_v6_closing_packet.py` added to shard-6 (lowest recorded seconds, 2923.06)
after `tests/test_v6_closing_gate.py`; no `collected` or `seconds` edit. Shard tests, with the new
file, run in the background:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_suite_shard_completeness.py`

```
43 passed in 31.80s
```

## 46-05 stop and resumption

After the Task 1 commit (34e1bef397), while the DEMO-0 batch ran in the background, one command
the plan does not need was denied by the guard hook. That stopped the plan under S12. The denied
command, verbatim:

```
cd /c/temp/standars/hayes-verify && git log -1 --format=%H -- tests/test_demo0_summary.py; ls ../ems 2>/dev/null | head -2; ps -W | grep -i venv | grep -ic "pytho[n]"
```

The denial text, verbatim:

```
PreToolUse:Bash hook error: ["C:/temp/standars/hayes-verify/.venv/Scripts/python.exe" "C:/temp/standars/hayes-verify/scripts/claude_hooks/guard.py"]: DENIED: Never touch ../ems from a command.
```

resumed at Task 2 by orchestrator decision 2026-11-01; the denied probe is abandoned, not retried

## 46-05 Task 2

HEAD 34e1bef397 and N0 268. The porcelain count is 269 at the start because 46-05-SUMMARY.md is
uncommitted. Command for every run below:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py`

RED. The draft is the Task 2 module with four checks absent:
- the command check of `_fig_problems`
- the value check of `_fig_problems`
- the digit check of `unmeasured_number_problems`
- the RULING_CLAIM_RE line of `ruling_text_problems`

The draft's final module had sha256
`7df9d2e9b24696d18395f9907dae5036eaee375c71046d1432e53c30e9ce42a1`, saved outside the repository;
the draft itself had `1ab0b2589eaf9bb6fe23cbcb70c58936269a803b61763cdd1216eca57fe9668f`.

```
E               AssertionError: ('planted_py', 'value', [])
E           AssertionError: The service has 12 modes.
E           AssertionError: SGATE-01
FAILED tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source
FAILED tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure
FAILED tests/test_v6_closing_packet.py::test_each_packet_sweep_is_load_bearing
3 failed, 2 passed in 2.81s
```

First GREEN attempt, with the final module restored (sha256 equal to the saved final above):

```
E           AssertionError: GC43-IN-06
E           assert ['line 1: unm...-IN-06 here.'] == []
FAILED tests/test_v6_closing_packet.py::test_each_packet_sweep_is_load_bearing
1 failed, 4 passed in 3.91s
```

Cause: the requirement-id shape ran before the finding-id shape and took `IN-06` out of
`GC43-IN-06`, which left `GC43-`. Fix: the finding shape now runs first, and ID_SHAPE_PLANTS was
reordered with it. No shape was widened or narrowed; only the order changed.

GREEN. The module sha256 after the reorder is
`e895d0d17aac3adad7e79c966a9a8c38786a6e74cc5ea572fd71ed03afb6c135`:

```
5 passed in 3.84s
```

Load-bearing legs, all in memory through the `monkeypatch` fixture parameter:
- Each ID_SHAPES entry removed in turn makes its planted token reported (10 tokens), and
  `monkeypatch.undo()` restores the removal.
- RULING_CLAIM_RE set to a never-matching pattern silences
  `The developer accepted the service.`; undo restores the report.
- DIGIT_RE set to a never-matching pattern silences `The service has 12 modes.`; undo restores
  the report.

Each figure drift is reported with its FIG id named, for each of the six locator kinds: value,
commit, command and kind (24 legs).

Acceptance checks:
- `grep -c "eval(" tests/v6_closing_packet.py` prints 0.
- CLAUDE.md is read only as `blob_at(root, g.OPENING_COMMIT, CLAUDE_PATH)` (`git show`).
- There is no `open(` or `Path(` in the module.

S9: `_reach_offenders` returns `{}`. The longest line is 99 columns; LF, ASCII, no tab.

## 46-05 Task 3

Command for the single-file runs:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py`

RED. The draft is the final Task 3 module with the `_service`, `_criteria` and `_shard` calls left
out of `render_review_packet`; the test file is the final one. Final module sha256
`6cde7b45e5155c60640b86dbab1d1c6df512e7fd6071bc50d08bbd5aeab4afb6` was saved outside the
repository; the draft had `3f7a7b7aa93edb11f63388df60d460f1142c6d3facda55cc4e86b2f74b44021a`.

```
>       assert set(expected) <= set(figs), sorted(set(expected) - set(figs))
>       assert p.HEADING_CRITERIA in rendered.split("\n")
>       assert p.HEADING_SHARD in rendered.split("\n")
3 failed, 5 passed in 4.01s
```

First GREEN attempt, with the final module restored (sha256 equal to the saved final above):

```
E         Left contains 8 more items, first extra item: 'quote SVC-COMMAND: not in the quote table'
FAILED tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source
1 failed, 7 passed in 17.59s
```

Cause: the Task 1 test passed a quote table holding only the planted quote, so once the packet
carries real quotes, each of them reads "not in the quote table". The input became
`{**p.QUOTES, "PLANTED-Q": PLANTED_QUOTE}`.

Second attempt:

```
E       AssertionError: assert ['derived STA...ecomputation'] == ['derived PLA...ecomputation']
1 failed, 7 passed in 17.80s
```

Cause: the drift leg changed the first `> RECEIVED`, which now sits in the rendered STATES block
and not in the planted block. It now changes the last occurrence, which is in the planted block.
The expected report is unchanged. Neither fix loosens an assertion; both are to this plan's own
test inputs.

GREEN:

```
8 passed in 17.48s
```

Measured, with each figure derived by code and recomputed by the test through an import:

| Figure | Value |
|--------|-------|
| lifecycle states | 9 |
| BLOCKED / FAILED / STOP codes | 6 / 5 / 11 |
| validator / seal finding codes | 6 / 13 |
| replay finding codes | 13 |
| applicability-file codes | 3 |
| request-side refusal codes | 21 / 12 / 3 / 6 |
| `-m` flags | 8 |
| run_service schema files | 7 |

The exit codes are shown by name, all seven constants: EXIT_RUN_SEALED 0, then the six non-zero
exits 30 to 35 (BLOCKED, FAILED, REQUEST_JOURNALED, STORE_REFUSED, APPLICABILITY_FILE_REFUSED,
ARGUMENTS_REFUSED). The plan's Task 3 behaviour line reads "the five non-zero exits 30-35"; the
range holds six, and all six are shown.

Every count matches the 46-RESEARCH.md table. SHARD-05 reads unsharded_collected 8586,
known_failed_ids 13, ceiling_seconds 3600 and run commit 34b8330f96, at the record's last-touch
commit 7de4ee0494.

Quotes:
- Each of Phases 41-45 has one quote. Their test tokens number 20, 15, 22, 26 and 2.
  UNRESOLVED_TEST_NAMES is measured as `()`.
- The Phase 42 start marker is the full row-1 prefix through `| VERIFIED (regression)`, because
  the report was regenerated after its first version (earliest holding commit 45389ab883).
- The Phase 44 start marker is `| # | Criterion (ROADMAP.md, Phase 44)`.
- The `--retained-set` paragraph is quoted on its own (b3ac4bc5e4).

Acceptance checks:
- quote blocks 8;
- `figure_problems`, `unmeasured_number_problems` and FIG count print `0 0 25`;
- there is no packet file on disk.

Estimate row refreshed from `2 passed in 0.99s` to `8 passed in 17.48s`. Shard tests, with the new
file, run in the background:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_suite_shard_completeness.py`

```
49 passed in 51.77s
```

S9: `_reach_offenders` returns `{}`. The longest line is 99 columns; LF, ASCII, no tab.

## 46-06 Task 1 -- present tracked-modified set

The output of `git status --porcelain --untracked-files=no`, recorded at HEAD 0fdd730016 before
any 46-06 edit, verbatim:

```
 M CLAUDE.md
 M examples/pilot_request.json
 M generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json
 M generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json
 M generated/wave2d/evaluator-expansion/priority2_remaining_summary.json
 M scripts/Build-Wave2DPriority2RemainingBacklog.ps1
 M scripts/Protect-HayesVerifyDefaultBranch.ps1
 M scripts/build_priority2_remaining_backlog.py
 M tests/demo3_run_request_draft.py
```

End of present tracked-modified set.

## 46-06 Task 1

RED: the three new tests ran against the module with `_forks`, `_ruled` and `_disclosures`
written but not called from `render_review_packet`. Each failed on its own first assertion, that
its section heading is in the packet:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` with the three node ids
`test_the_forks_ruled_are_listed_for_each_phase`, `test_the_ruled_items_are_cited_not_asked` and
`test_the_disclosures_are_quoted_not_assessed`.

```
FAILED tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase
FAILED tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked
FAILED tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed
3 failed in 2.40s
```

The sections were then wired into the renderer. Before this commit, the whole file cannot pass,
because the present-set quote above is sliced at the earliest commit holding its start marker and
no commit holds it yet. Unpatched, every test raised `no commit holds '## 46-06 Task 1 -- present
tracked-modified set'`: `10 failed, 1 passed in 10.14s`.

Pre-commit check, not a GREEN: a scratch plugin outside the repository made the packet module, and
only the module, read the uncommitted ledger from its working file under a fake commit. The two
failures are the tests' own `git log -S` route to the same uncommitted marker:

```
FAILED tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source
FAILED tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed
2 failed, 9 passed in 69.10s (0:01:09)
```

The GREEN run over the committed tree is recorded under `## 46-06 Task 2`, before any Task 2 edit.

Machinery added for the new quotes, all in the packet module and the same file's tests:
- `QUOTE_COMMITS` pins a quote to a named commit. The CLAUDE.md quotes are pinned to the v6.0
  opening commit (D46-09); `RULED-R44-32` is pinned to the re-verified Phase 44 report
  49afb934c6, because the first line of its bullet predates the closure text it now holds.
- End modes `ONE_LINE`, `PARAGRAPH` and `through(marker)`, for a table row, a paragraph, and a
  section that a later commit extended.
- Derived-only kinds `regex_ids` (distinct, numeric order) and `present` (tokens found verbatim).
  They are not FIG kinds; `LOCATOR_KINDS` is unchanged.
- The 46-05 test helper `_check_quote` reads a pinned commit from `QUOTE_COMMITS`, and its glob
  recomputation walks a nested directory path. No assertion was changed.

S9: `_reach_offenders` returns `{}` for both files; the longest line is 99; LF, ASCII, no tab;
`as monkeypatch:` occurs 0 times. `ruff check` over the two files: `All checks passed!`.

## 46-06 Task 1 -- GREEN after its commit

The Task 1 commit is ec9552bb9a. Run over the committed tree, before any Task 2 edit:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py`

```
11 passed in 73.09s (0:01:13)
```

`tests/test_lint_line_length_regression.py` after the commit: `8 passed in 2.42s`.

## 46-06 Task 2

RED: the three new tests ran against the module with `_how`, `_items` and `_questions` written
but not called from `render_review_packet`. Each failed on its own assertion that its sections
exist, with the three node ids `test_the_debt_section_separates_ruled_asked_and_listed`,
`test_every_item_has_its_presented_in_section` and `test_the_questions_appear_exactly_as_pinned`:

```
FAILED tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed
FAILED tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section
FAILED tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned
3 failed in 9.79s
```

Sweep finding before any pin, recorded as found. Written as plain lines, the pinned gate texts of
the nine debt items trip `unmeasured_number_problems`: each item id, for example `DEBT_CR45_W2`,
holds digits after an underscore, which no ID_SHAPES entry removes. The first draft reported 72
lines, all inside the questions and option descriptions that `tests/v6_closing_gate.py` pins. No
pinned text was reworded and ID_SHAPES was not widened. Instead, every question, every label with
its description, and every call entry is rendered as a derived block recomputed by code from the
gate module (derived-only kind `gate`, bound to the module's last-touch commit with the file clean
against HEAD). Read raw, the same texts give `[]` from `ruling_text_problems` and
`assessment_problems`.

The orchestrator's sentence PAIR_RULE_DISCLOSURE and the eight HOW_STATEMENTS were run through
`ruling_text_problems`, `unmeasured_number_problems` and `assessment_problems` before they were
pinned: 0 hits each.

GREEN, after the sections were wired into the renderer:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py`

```
14 passed in 140.98s (0:02:20)
```

One test line was then wrapped to 100 columns (no assertion changed), and the file re-ran:

```
14 passed in 142.52s (0:02:22)
```

Acceptance command (the plan's Task 2 one-liner over the rendered packet): `True 0`.

Categories: `category_problems()` and `listed_presence_problems()` both return `[]`. The
items that the 44-VERIFICATION developer-rulings list names (GR44-03..06, IN44-02/03, GC44-02/03,
the helper limits, UR44-01..06) are cited under RULED_CITATIONS and not listed, so that no id is in
two categories; UR44-07 stays listed. GC43-IN-06 (asked) is not listed. The R44-95 delegated
selections are listed one id at a time, without the asked R44-98, R44-101, R44-102, R44-104 and
R44-118.

S9: `_reach_offenders` returns `{}` for both files; the longest line is 99 in the module and
100 in the test file; LF, ASCII, no tab; `as monkeypatch:` occurs 0 times. `ruff check`:
`All checks passed!`.

## 46-06 Task 3

The Task 2 commit is de31554e56. After it, `tests/test_lint_line_length_regression.py`:
`8 passed in 2.64s`.

Pre-write run, as the plan names it (not counted as a RED: a missing file is never a RED). The two
new tests ran before the packet existed and failed on their first assertion,
`46-REVIEW-PACKET.md is not on disk`: `2 failed in 0.70s`.

RED: a scratch script outside the repository wrote the packet as the renderer's output plus one
agent line, `The service has 12 modes.`, a stale packet holding an unmeasured number. Both tests
then failed on their own assertions: the byte equality, and `unmeasured_number_problems` reporting
the planted line.

```
FAILED tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output
FAILED tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep
2 failed in 48.01s
```

The packet was then written only through `write_packet()`:
`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import v6_closing_packet as p; p.write_packet()"`.
It is 157903 bytes and 2156 lines, holds 0 CR bytes, and its first three lines are the title, a
blank line and `Prepared by an agent. It rules on nothing.`

GREEN, both files together:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py`

```
59 passed in 187.78s (0:03:07)
```

That is 16 from the packet file and 43 from the gate file, the 46-04 count.

`ruff check` over the two edited Python files: `All checks passed!`. S9 holds: the longest lines
are 99 and 100.

## Round-1 review fix CR46-01 -- a rehearsed form is no ruling

Finding: `gate_problems` and the committed-record check passed `rehearse("all_accept")`, a record
built by code alone and dated `SYNTHETIC_PROVENANCE_DATE`; any calendar date passed too.

Fix: `rehearsal_problems(text)` reports an answered item dated `SYNTHETIC_PROVENANCE_DATE`, an
answered item dated outside `[PHASE_OPENING_DATE, today]` (`PHASE_OPENING_DATE = 2026-11-01`, the
date of the context commit 67d7f1d1e5; today is the later of the local and the UTC date), and the
`REHEARSAL_TEXT` tag anywhere. `gate_problems(text)` appends it; `gate_problems(text,
rehearsal=True)` is the in-memory rehearsal's reading and drops it. The committed-record check
asserts `rehearsal_problems(text) == []` on the record on disk. The rehearsal tests now call the
rehearsal reading explicitly. The skeleton still gives 13 problems.

RED: the two new tests and the twin's new negative leg ran over a draft whose
`rehearsal_problems` returned `[]` (the check absent). Each failed on its own assertion, for
example `assert [] != []` in the twin:

```
15 failed, 30 passed in 3.19s
```

GREEN, `tests/test_v6_closing_gate.py` alone:

```
45 passed in 3.21s
```

Load-bearing legs, in memory through the `monkeypatch` fixture parameter: `rehearsal_problems`
disarmed lets `rehearse("all_accept")` pass `gate_problems`; `SYNTHETIC_PROVENANCE_DATE` disarmed
turns its 13 marks into 13 window marks; `PHASE_OPENING_DATE` set to the rehearsal date as well
silences them; `REHEARSAL_TEXT` disarmed silences the tag mark on `other_text_edges`; each `undo()`
restores the marks. No record was written; every date in a test is `2026-01-01` or a planted
out-of-window date. `ruff check`: `All checks passed!`. Widest line 100 in both files.

## Round-1 review fix IN46-03 -- apply_answers bounds its date

Fix: `apply_answers` refuses an `asked_on` that is neither `SYNTHETIC_PROVENANCE_DATE` nor inside
`[PHASE_OPENING_DATE, today]`. The rehearsal's date stays writable in memory, and CR46-01 refuses
it on any record read as a ruling.

RED: `test_apply_answers_bounds_its_date` over the module without the bound:

```
E       Failed: DID NOT RAISE <class 'v6_closing_gate.AnswerRefusedError'>
1 failed in 0.59s
```

GREEN: the node `1 passed in 0.40s`; `tests/test_v6_closing_gate.py` alone `46 passed in 3.29s`.
Load-bearing leg, in memory: `PHASE_OPENING_DATE` set to the planted `1900-01-01` lets that date
through; `undo()` refuses it again. `ruff check`: `All checks passed!`.

## Round-1 review fix CR46-02 -- a ruled item's asked lines are the skeleton's

Finding: for a ruled item, the lines between its item heading and its ruling heading were checked
only for the first question line, the first options line and the ruling-line labels; agent prose,
an unpinned heading, a second question, a deleted or redirected `Presented in` line all passed.

Fix: `record_problems` compares a ruled item's lines before its ruling heading with
`asked_head(item)`, the skeleton's lines with the question and options lines in the form
`apply_answers` writes, and reports `ASKED_HEAD_PROBLEM` on any difference.

RED: the two new tests over a draft whose `_ruled_head_problems` returned `[]`, each failing on
its own assertion, for example
`assert "ACCEPT: ruled item's lines before its ruling heading differ from the asked skeleton's" in []`:

```
2 failed, 46 passed in 3.37s
```

GREEN, `tests/test_v6_closing_gate.py` alone:

```
48 passed in 3.36s
```

All six planted rows of the review's table are reported on `rehearse("all_accept")`, in memory.
Every rehearsed form still passes `record_problems`. Load-bearing leg: `_ruled_head_problems`
disarmed through the `monkeypatch` fixture parameter lets the planted prose pass both
`record_problems` and `gate_problems(..., rehearsal=True)`; `undo()` reports it again.
`ruff check`: `All checks passed!`.

## Round-1 review fix WR46-01 -- the skeleton writer overwrites only the skeleton

Fix: `write_skeleton` keeps its two refusals and adds a third: an existing file that is not
`render_checkpoint_skeleton()` byte for byte (`_is_skeleton_bytes`) raises `RulingPresentError`
and is left untouched. Exercised under `tmp_path` only; the record on disk was not written.

RED: `test_the_skeleton_writer_refuses_to_overwrite_a_ruling` with the three new planted forms
(prose before DEBT_ALL's ruling heading, a replaced header, a trailing line) over the module
without the byte check:

```
E           Failed: DID NOT RAISE <class 'v6_closing_gate.RulingPresentError'>
1 failed in 0.61s
```

GREEN, `tests/test_v6_closing_gate.py` alone: `49 passed in 3.58s`. Load-bearing leg:
`_is_skeleton_bytes` disarmed through the `monkeypatch` fixture parameter lets the planted file be
overwritten; after `undo()` it is refused and its bytes are unchanged. `ruff check`:
`All checks passed!`.

## Round-1 review fix IN46-02 -- stale and dead text in the gate module

Fix: the comment and `MULTI_SELECT_BODY_PROBLEM` no longer name plan 46-03 as pending (the
message now reads `multi-select ruling body is neither the sentinel nor an Options selected
line`); the unused `MULTI_SELECT_REFUSAL` is removed; `_is_ruling_line`'s docstring names four
labels. No test referenced either constant's text.

RED: `test_the_gate_messages_name_no_pending_plan` over the unedited module:

```
E       AssertionError: assert ['MULTI_SELEC...LECT_REFUSAL'] == []
1 failed in 0.65s
```

GREEN, `tests/test_v6_closing_gate.py` alone: `50 passed in 3.42s`. Planted leg, in memory: a
`MULTI_SELECT_BODY_PROBLEM` naming plan 46-03 set through the `monkeypatch` fixture parameter is
reported; `undo()` clears it. `ruff check`: `All checks passed!`.

## Round-1 review fixes -- packet re-rendered after the gate-module fixes

The packet's 42 `gate` derived blocks cite the last commit touching `tests/v6_closing_gate.py`. A
commit cannot carry a packet that cites its own hash, so the five gate-module fix commits
(88df23502f, b221f41ae0, b985fb9887, 4ef042ac68, 0e301e84da) left the committed packet citing
b9a2582024, and `test_v6_closing_packet.py` read it as stale from 88df23502f until this commit.
`write_packet()` was re-run; the diff is exactly those 42 marker lines, now citing 0e301e84da
(`git diff --numstat`: 42 added, 42 removed). No other packet line changed.

Both Phase 46 files, with the re-rendered packet on disk, before this commit:

```
66 passed in 156.88s (0:02:36)
```

## Round-1 review fix WR46-02 -- K must hold the frozen surface

Finding: the SC3 tests accepted any K reaching HEAD with the opening commit as an ancestor, so
K = the opening commit compared the opening blob with itself.

Fix: `_freeze_surface_problems(K)` in `tests/test_v6_closing_gate.py` reports a K equal to
`OPENING_COMMIT`, a K at which the committed packet (`FROZEN_PATHS`) is absent or differs from its
blob at HEAD, and a K at which the record is absent or is not the unruled skeleton byte for byte.
`test_the_freeze_commit_holds_the_frozen_surface` applies it to the K the SC3 tests use (HEAD
until plan 46-08 records K). Every planted K is read by `freeze_commit` from an in-memory ledger
text; the ledger on disk holds no freeze line.

RED: both new tests over a draft whose `_freeze_surface_problems` returned `[]`, each failing on
its own assertion (`assert [] == ['the freeze ...6cd445424098']` for K = the opening commit):

```
2 failed in 0.82s
```

GREEN, `tests/test_v6_closing_gate.py` alone: `52 passed in 6.59s`. Planted K values and their
problems: the opening commit (opening, packet absent, record absent; `_claude_problems` of it is
`[]`, the vacuous case); 40eeeb21cf (packet absent, record absent); 9fcba6807a (the packet before
the round-1 fixes: differs from HEAD). Load-bearing leg: `FROZEN_PATHS` set to `()` through the
`monkeypatch` fixture parameter lets 9fcba6807a pass; `undo()` reports it again. `ruff check`:
`All checks passed!`.

## Round-1 review fix WR46-03 -- the pinned gate texts are swept for assessment and ruling claims

Finding: the packet renders every question, label and description as a `gate` derived block,
which `scannable_text` drops, and the gate test's own sweeps did not include the assessment words
or the ruling-claim sweep.

Fix: `test_questions_are_pinned_neutral_and_within_tool_limits` now also asserts
`_assessing_problems(_all_texts()) == []`, which runs the packet's `assessment_problems` and
`ruling_text_problems` (with CLAUDE.md as committed at the opening commit) over all 126 pinned
texts. No pinned text was reworded; `QUESTIONS_DIGEST` is unchanged.

RED: `test_each_assessing_sweep_is_load_bearing_over_pinned_text` over a draft whose
`_assessing_problems` returned `[]`, failing on its own assertion
(`assert 'assessment_problems: DEBT_ALL is recorded as let stand, as listed. This is low risk and harmless.' in []`):

```
1 failed in 0.68s
```

GREEN, `tests/test_v6_closing_gate.py` alone: `53 passed in 6.48s`. Load-bearing legs, in memory:
each of the two sweeps removed from `ASSESSING_SWEEPS` through the `monkeypatch` fixture parameter
silences its planted description (`This is low risk and harmless.`, `The developer accepted the
service.`); `undo()` reports it again. `ruff check`: `All checks passed!`.

## Round-1 review fix WR46-04 -- the assessment sweep runs over the whole packet

Finding: `assessment_problems` was asserted only over the Disclosures section, the ten DEBT
sections and the How statements, so a renderer edit adding an assessment elsewhere passed.

Fix: `_agent_text_problems` (number, ruling and assessment sweeps together) is asserted `[]` over
the whole scannable text in `test_the_packet_carries_no_ruling_and_no_unmeasured_figure` (the
rendered packet) and in `test_the_committed_packet_passes_every_sweep` (the committed bytes), each
with the review's two plants outside the covered sections: after `RULED_INTRO` and after
`SHARD_POSTDATE_STATEMENT`. The committed packet is unchanged by this fix.

RED: both tests with `_agent_text_problems` lacking the assessment sweep, each failing on its own
assertion (`assert [[], []] == [['assessment...word: minor']]`):

```
2 failed in 46.42s
```

GREEN, `tests/test_v6_closing_packet.py` alone:

```
17 passed in 154.36s (0:02:34)
```

Load-bearing leg (`test_the_whole_packet_assessment_sweep_is_load_bearing`): `ASSESSMENT_WORDS` set
to `()` through the `monkeypatch` fixture parameter silences the planted sentence; `undo()`
reports `low risk` and `harmless` again. `ruff check`: `All checks passed!`.

## Round-1 review fix WR46-05 -- four routes around the number sweep closed

Finding: a planted figure passed `unmeasured_number_problems` inside a code span holding `/` or a
file suffix anywhere, on a heading, inside a fenced block, and as the free-text locator of a
derived block's begin marker.

Fix, in `tests/v6_closing_packet.py`:

1. A code span is removed only when the whole span is a repository path (rooted at `.planning`,
   `tests`, `src`, `schemas`, `scripts` or `docs`, with an optional node id) or a bare file name
   holding a letter (`_REFERENCE_SPAN_RE`, full match). `13/14` and `9 of 14 items.md` stay.
2. Heading lines are swept, once `HEADING_SHAPES` are removed: `Phases NN-NN`, `Call N` and an
   item id.
3. A fence line in agent-prepared text is a problem of its own (`FENCE_PROBLEM`), and the lines
   after it are swept. The renderer writes no fence outside a quote body.
4. A derived block whose kind and locator are not in `derived_table()` (built from the pinned
   constants: the flag, exit and heading patterns, the py constants, the schema glob, the known
   failed ids, the decision-id patterns, the gate fields per item and the listed-debt tokens per
   source), or whose path matches none of that entry's patterns, is reported
   (`DERIVED_TABLE_PROBLEM`); so is a derived block with an empty body
   (`DERIVED_EMPTY_PROBLEM`).

Measured before the edit, with the new rules applied in a scratch script to the committed packet:
0 problems; 46 code spans removed, 3 kept (the labels `Do not accept`, `None now -- close v6.0
only`, `Not ruling now`). `write_packet()` after the edit left the packet byte-identical (no
packet change to commit). The derived table equals the set of (kind, locator) pairs of the
committed packet's derived blocks.

One 46-06 assertion was extended, not weakened: the planted present-block locator
`... ; CR45R9-W9` in `test_the_debt_section_separates_ruled_asked_and_listed` is now also reported
as outside the derived table, before the recomputation problem it already reported.

RED: the two new tests and the extended 46-06 test over a draft with the old span rule, the old
heading and fence skips and both derived checks returning `None`, each failing on its own
assertion (`assert [] == ['line 1: unm...4 items.md`.']`, `assert [] == ['derived PLA...ody is
empty']`):

```
3 failed in 41.38s
```

GREEN, `tests/test_v6_closing_packet.py` alone:

```
19 passed in 174.18s (0:02:54)
```

Load-bearing legs, in memory through the `monkeypatch` fixture parameter: each `HEADING_SHAPES`
entry removed reports its planted heading (`## Success criteria of Phases 41-45`, `### Call 1`,
`#### DEBT_T45_62`); `_REFERENCE_SPAN_RE` widened to any span silences the `13/14` plant;
`_derived_table_problem` disarmed lets the real-token present block pass and leaves the free one
reported only as empty; `_derived_empty_problem` disarmed as well lets it pass; each `undo()`
restores the report. `ruff check`: `All checks passed!`. Widest line 100.

## Round-1 review fix WR46-06 -- py and gate values bound to this repository and recomputed apart

Finding: `block_problems` recomputed a `gate` block with the renderer's own `gate_value` on the
same imported module, py FIGs and blocks read the same imported objects in the test, and nothing
bound an imported module's `__file__` to the cited path (T-1-28, a shadowing worktree).

Fix:

1. `tests/v6_closing_packet.py`: `_bound_problem(module, path, root)` requires
   `Path(module.__file__).resolve() == (root / path).resolve()`; `_py_value` and `gate_value`
   raise `LocatorError` otherwise, so a shadowed module is reported by `figure_problems` and
   `block_problems`, and the renderer refuses to render from it. `locate` passes its
   `repository_root` through.
2. `tests/test_v6_closing_packet.py`: `test_py_and_gate_values_recompute_from_the_committed_blobs`
   executes each cited module afresh from its blob at the cited commit (read by the repository's
   git reader, written under `tmp_path`, loaded under a name of its own, never the imported
   object), and compares every py and gate derived block and every py FIG line of the committed
   packet with it: 72 values (11 py blocks, 42 gate blocks, 19 py FIG lines), over the 4 service
   modules and the gate module.

Not changed: a py FIG `command` still imports the installed package; its binding to the cited
commit remains the clean-against-HEAD and last-touch checks, and IN46-06 now runs it.

RED (1): `test_py_and_gate_values_are_bound_to_this_repository` over a draft whose
`_bound_problem` returned `None` (the check absent):

```
E       assert [] == ["FIG planted...repository's"]
1 failed, 1 passed in 5.47s
```

RED (2): the recompute test with its two comparisons disarmed (`if False:`), failing on its
planted drift (`assert [] == ['derived STA...cycle_states']`); restored from the scratch copy,
sha256 equal (73db889a...ab83a):

```
1 failed in 5.34s
```

`write_packet()` after the edit left the packet byte-identical.

GREEN, `tests/test_v6_closing_packet.py` alone:

```
21 passed in 285.97s (0:04:45)
```

Load-bearing legs, in memory through the `monkeypatch` fixture parameter: a shadow module object
(file under a sibling `shadowing-worktree` directory) set in `PY_MODULES` makes the planted py FIG
report the binding problem; `_bound_problem` disarmed lets it pass; the gate module's `__file__`
set to the shadow makes a planted gate block report it; each `undo()` restores the clean reading.
`ruff check`: `All checks passed!`. Widest line 100.

## Round-1 review fix WR46-07 -- quotes of this phase's own files are swept

Finding: quote bodies are exempt from every sweep, but `46-RED-OBSERVATIONS.md` and
`46-CONTEXT.md` are written by this phase's own agents, so an executor's sentence written between
a quote's markers reached the developer as quoted and unswept.

Fix: `agent_quote_problems` runs `assessment_problems` and `ruling_text_problems` over the body of
every quote whose path lies under `AGENT_RECORDED_PREFIXES` (the Phase 46 directory: the quotes
DISC-D46-08 and DISC-PRESENT-SET), and holds DISC-PRESENT-SET to its pinned frame: the heading,
the blank line, the two intro lines, the blank line and the opening fence, then only porcelain
lines, then the closing fence and nothing after (`present_set_problems`). `_quote_block_problems`
appends it, so `block_problems` reports it. Both committed bodies pass; the packet re-rendered
byte-identical.

RED: `test_agent_recorded_quotes_are_swept` over a draft whose `agent_quote_problems` returned `[]`
for every path, failing on its own assertion
(`assert [] == ['quote DISC-...pinned frame']`):

```
1 failed in 0.54s
```

GREEN: the node `1 passed in 1.23s`. Planted legs, in memory: the review's executor sentence after
the fence (assessment word and frame), a plain executor line after the fence (frame only), a
non-porcelain line inside the fence, and a ruling claim added to DISC-D46-08 are each reported;
the same assessing text in a Phase 45 quote is not this check's. Load-bearing leg:
`AGENT_RECORDED_PREFIXES` set to `()` through the `monkeypatch` fixture parameter silences the
planted body; `undo()` reports it again. `ruff check`: `All checks passed!`.

GREEN, `tests/test_v6_closing_packet.py` alone:

```
22 passed in 284.74s (0:04:44)
```

## Round-1 review fix IN46-05 -- the root-level restriction of the dirty-lists comparison is stated

Finding: `summary_paths` reads only paths with a directory part, so a root-level porcelain path
(here `CLAUDE.md`) can never be matched, and the comparison could never read "equal" for a set
that holds one.

Fix: the comparison is unchanged. `root_level_paths(porcelain_body)` computes the porcelain paths
with no directory part, and when there is one the packet adds `ROOT_LEVEL_STATEMENT` after the
computed statement: `A path with no directory part is matched on the porcelain side only: the
paths named in the prose disclosure are read with a directory part. The present set holds such a
path.` It passes the number, ruling and assessment sweeps. `write_packet()` re-run: the packet
gains exactly that line and one blank line (`git diff --numstat`: 2 added, 0 removed).

RED: `test_the_root_level_restriction_is_stated` over a draft that never renders the statement,
failing on its own assertion (`assert 'A path with no directory part ...' in ['## Disclosures',
...]`):

```
1 failed in 1.47s
```

Load-bearing leg: `root_level_paths` returning `frozenset()` through the `monkeypatch` fixture
parameter drops the statement from the rendered Disclosures section; `undo()` restores it.

GREEN, `tests/test_v6_closing_packet.py` alone, with the re-rendered packet on disk:

```
23 passed in 291.87s (0:04:51)
```

`ruff check`: `All checks passed!`. Widest line 100.

## Round-1 review fix IN46-06 -- a FIG command of each kind is run

Finding: `_check_fig` compared a FIG's `command` with the same generator that wrote it, so no test
showed that a command reproduces anything.

Fix: `test_one_figure_command_of_each_kind_reproduces_its_value` takes the first FIG line of each
of the six locator kinds (the committed packet's lines, then the six planted FIG lines for the two
kinds the packet does not use), splits its command with `shlex` (it must be the venv interpreter,
`-I`, `-c` and one program), runs it without a shell from the repository root with the venv
interpreter's full path, and requires its output to equal the FIG value; a value drifted by one is
not reproduced. The FIG commands themselves are unchanged.

RED: the test over a draft whose command runner returned `0` instead of running the command,
failing on its own assertion (`AssertionError: ('regex', 'command_flags')`, `assert '0' == '8'`):

```
1 failed in 1.66s
```

GREEN: the node `1 passed in 3.93s`. `ruff check`: `All checks passed!`. Widest line 100.

Both Phase 46 files together, before this commit:

```
77 passed in 314.67s (0:05:14)
```

## Round-2 review fix CR46R2-01 -- the packet cites content ids and is evaluated at K once recorded

Finding: every derived block and FIG line cited the last-touch commit of its source and required
the working file clean against HEAD, so a commit touching a cited path could not carry its own
re-render, and after K the packet test and the frozen-surface test could not both pass.

Fix: a derived block or FIG line now cites the git object id of its source's content (a blob, or
a tree for a directory), never a commit. The evaluation point is `evaluation_commit(root)`: K once
the ledger on disk records it, else the working tree. Before K, content ids are computed from the
working bytes as git computes them (`blob_id`, `tree_id` over the index's entries), and every
check also requires the cited content to equal HEAD's (`head_binding_problem`). From K on, every
read is of K's objects alone; a py or gate value is read from the imported module only while that
module's file is K's blob (`frozen_code_problem`). FIG commands read the cited object by its id
(`git cat-file blob <id>`, `git ls-tree -r --name-only <id>`). Only calls naming a full commit or
an object id are cached; HEAD, the index, the ledger and working bytes are read once per top-level
call (`snapshot`). Quotes are unchanged: each still cites the earliest commit holding its start
marker, now searched from the evaluation commit, and is compared there and at its cited commit.

RED: `test_sources_are_cited_by_content_not_by_commit` over the committed packet before the fix,
failing on its own assertion (`AssertionError: derived FLAGS`, `assert 'c89ef03c78' ==
'280b7e233a'`):

```
1 failed in 0.65s
```

Legs: `test_a_cited_edit_and_its_re_render_can_share_one_commit` plants a working-tree edit of the
gate module in memory: the re-render cites `git hash-object --stdin` of the edited bytes, and the
check reports `differs from HEAD` until it is committed; `head_binding_problem` disarmed through
the `monkeypatch` fixture parameter silences it, and `undo()` restores the report.
`test_from_k_on_the_packet_is_evaluated_at_k_alone` sets K in memory with HEAD moved and every
`.planning` source edited in the working tree: the render equals the committed packet and both
sweeps are empty; with K unset the same FIG line moves. A working edit of the gate module is
refused from K on; `frozen_code_problem` disarmed silences it, `undo()` restores it. A stale K
(9fcba6807a) reports both the id and the module difference.

GREEN, both Phase 46 files with the re-rendered packet on disk:

```
80 passed in 178.97s (0:02:58)
```

## Round-2 review fix WR46R2-01 -- a FIG command is regenerated before it runs

Finding: the IN46-06 test ran the command string read from the committed packet, and the checks
that compare it with the generator ran later in the file.

Fix: the test runs only `_checked_command(fig)`, which regenerates the command with
`fig_command(kind, locator, path, id)` and refuses, before anything runs, a FIG whose command is
not that one. `fig_command` itself now refuses a `py` locator naming a module outside
`PY_MODULES`, so a generated command imports only a listed src module.

RED: `test_a_figure_command_is_regenerated_before_it_runs` over a draft whose `_checked_command`
returned the packet's command unchanged, failing on its own assertion (`Failed: DID NOT RAISE
<class 'AssertionError'>`):

```
1 failed in 0.65s
```

Load-bearing leg: `_checked_command` replaced through the `monkeypatch` fixture parameter by one
returning the packet's command lets the planted command through (it is compared, never run);
`undo()` refuses it again. The planted `py` locators `os.path.SEP` and `len(json.decoder.NAN)`
raise `LocatorError`.

GREEN, `tests/test_v6_closing_packet.py` alone:

```
28 passed in 173.80s (0:02:53)
```

## Round-2 review fix WR46R2-02 -- the remaining routes around the number sweep are closed

Finding: a code span shaped like a path or a file name was removed whether or not it named
anything; an end marker with no open block was skipped by the number sweep and ignored by the
block reader; FIG ids were never pinned. Found while fixing, of the same shape: a derived block's
id was not pinned either.

Fix:
- A code span is removed only when it has the reference shape and names something tracked at the
  evaluation commit: a rooted path or directory (a node id after `::` aside), or the bare name of
  a tracked file (`References`, `_known_reference`).
- `find_quote_blocks` raises on an end marker outside any block (`ORPHAN_END_PROBLEM`), so
  `block_problems` reports it.
- `fig_table()` pins every FIG row the renderer writes, (id, kind, locator, path), from the same
  row constants the renderer now uses; `figure_problems` reports a line that is not one row
  (`FIG_TABLE_PROBLEM`). A caller may pass `figs=` for planted rows.
- `derived_id(kind, locator, path)` gives the one id a pinned derived block may carry;
  `block_problems` reports any other (`DERIVED_ID_PROBLEM`).

Phase 46's own test inputs changed with it, none of them an assertion of a test that existed
before Phase 46: the planted derived blocks are now named as their locators give (`STATES`,
`ITEM-QUESTION-ACCEPT`), the planted FIG lines pass their own table, and the `_REFERENCE_SPAN_RE`
disarm leg now plants a tracked name outside the span shape (`19-V2_1-NODE-IDS.txt`), since an
untracked span is kept by the existence check whatever the shape rule says.

RED: `test_the_round_two_routes_around_the_number_sweep_are_closed` over the code before the fix,
failing on its own assertion (`AssertionError: The gate holds `tests/13-of-14` answers.`, `assert
[] == ['line 1: unm...14` answers.']`):

```
1 failed in 0.62s
```

Load-bearing legs, each through the `monkeypatch` fixture parameter and restored by `undo()`:
`_known_reference` returning True lets the three span plants through; `_fig_table_problem`
returning None lets the FIG id plant through; `_derived_id_problem` returning None lets the
derived id plant through. Each orphan end marker is reported alone and appended to the committed
packet. The committed packet's FIG rows equal `fig_table()`, and each derived block's id equals
`derived_id(...)`.

GREEN, both Phase 46 files (the packet re-rendered, unchanged):

```
82 passed in 185.50s (0:03:05)
```

## Round-2 review fix WR46R2-04 -- the present set holds tracked paths, and agent-written quotes carry no free figure

Finding: the present-set fence accepted any text as a porcelain line, and the quotes of this
phase's agent-written files were never swept for numbers.

Fix:
- A porcelain line now holds one path, bare or double-quoted, and nothing else
  (`_PORCELAIN_LINE_RE`), and each fenced path must be tracked at the HEAD the frame records,
  `PRESENT_SET_COMMIT` = 0fdd730016 (`_tracked_at`, `git cat-file -e`).
- `agent_quote_problems` runs the number sweep over each line of every agent-written quote but
  the present set (`_agent_number_problems`). The D46-08 context entry carries four lines with
  figures (the opening commit, the start rulings Q1-Q8, the CLAUDE.md sizes and digests); the
  review's statement that ID_SHAPES removes them all did not hold when measured. Those four lines
  are pinned by sha256 in `AGENT_QUOTE_NUMBER_LINES`; any other line with a figure is reported.

RED: `test_agent_recorded_quotes_carry_no_figure_and_only_tracked_paths` over the code before the
fix, failing on its own assertion (`assert [] == ['quote DISC-... items fixed']`):

```
1 failed in 0.68s
```

Load-bearing legs, each through the `monkeypatch` fixture parameter and restored by `undo()`:
`_tracked_at` returning True lets an untracked fenced path through; `_agent_number_problems`
returning [] lets a planted `  - 13 of 14 items are closed.` through; an empty
`AGENT_QUOTE_NUMBER_LINES` reports the four measured lines of the committed entry.

GREEN, both Phase 46 files (the packet re-rendered, unchanged):

```
83 passed in 181.71s (0:03:01)
```

## Round-2 review fix WR46R2-03 -- the record branch has a negative control, and K is bounded above

Finding: no test made the record branch of `_freeze_surface_problems` report anything, and any K
from ea55457627 onward was accepted.

Fix, in `tests/test_v6_closing_gate.py`:
- The record branch is `_record_problems(freeze)`. `test_the_frozen_record_branch_is_load_bearing`
  plants a changed skeleton in memory (`render_checkpoint_skeleton` through the `monkeypatch`
  fixture parameter): the committed record at K is reported as not the unruled skeleton.
- `_freeze_line_problems(freeze)` bounds K above: once a commit records the K line, that commit
  is a child of K alone and touches only the ledger; while no commit records it, K is HEAD. It
  holds at every later commit, since both commits are fixed history.
  `test_the_freeze_commit_is_the_one_before_its_ledger_commit` runs it over the real state and
  over planted cases built from real commits of this phase: cb088f279a, which added
  46-REVIEW-R2.md alone on 3c4940438e (holds); the same line with K 96171947e8 (parent problem);
  the CR46R2-01 ledger heading, added by 916f675306 with three other files (files problem); an
  unrecorded K that is not HEAD.

RED: both tests over a draft whose `_record_problems` and `_freeze_line_problems` returned [],
each failing on its own assertion (`assert [] == ['.planning/p...b0187fe1eb26']` and `assert [] ==
['cb088f279a:...1947e8 alone']`, the second from a draft wording since shortened):

```
2 failed in 1.44s
```

Load-bearing legs: `_record_problems` returning [] silences the planted skeleton; `_parents`
returning the planted K silences the parent problem; `undo()` restores both reports.

GREEN, `tests/test_v6_closing_gate.py` alone (the packet module and the packet are unchanged):

```
55 passed in 10.40s
```

## Round-2 review fix IN46R2-01 -- the ruling commit's place in the sequence is a committed check

Finding: one edit to the date makes a rehearsed form pass the strict gate; the text alone cannot
tell agent text from a relayed answer, and the 46-08 step-8 commands were the only sequence check.

Fix, in `tests/test_v6_closing_gate.py`: `_ruling_commit_problems(freeze)` turns step 8 into a
committed check. While the record at HEAD is the skeleton it reports nothing. Otherwise R, the
last commit touching the record, must touch the record alone, and its only parent must be the
ledger commit that recorded K. This makes a wrong ruling commit a red test. It is not proof that a
developer ruled, and the record still carries no ruling written by any agent.

RED: `test_the_ruling_commit_follows_the_freeze_ledger_commit` over a draft whose
`_ruling_commit_problems` returned [], failing on its own assertion (`assert [] ==
['cb088f279a:... recording K']`):

```
1 failed in 0.70s
```

Planted cases, real commits of this phase: c635466962 recorded 46-RULINGS-EXECUTE.md alone on
cb088f279a, which recorded the stand-in ledger line (holds); cb088f279a as R (both problems).
Load-bearing leg: `_commit_files` and `_parents` replaced through the `monkeypatch` fixture
parameter silence both problems; `undo()` restores them.

GREEN, `tests/test_v6_closing_gate.py` alone (the packet module and the packet are unchanged):

```
56 passed in 11.03s
```

## Round-2 review fix IN46R2-02 -- a ruled item's heading line and body are compared

Finding: a ruled item's `### Developer Ruling` line could be written at another heading level or
with a trailing tab, and a whitespace-only line could be added to its body, with
`record_problems` empty.

Fix, in `tests/v6_closing_gate.py`: `_ruled_shape_problems(item, block)` rebuilds a ruled item's
block from its ruling heading on as `apply_answers` writes it, from its own non-blank body lines:
`["### Developer Ruling", "", *body_lines, ""]`, and reports any difference
(`RULED_SHAPE_PROBLEM`). `record_problems` runs it beside `_ruled_head_problems`. Every rehearsed
form still gives no problem.

RED: `test_a_ruled_block_has_the_shape_apply_answers_writes` over the code before the fix,
failing on its own assertion (`AssertionError: level two`, `assert [] != []`):

```
1 failed in 0.47s
```

Load-bearing leg: `_ruled_shape_problems` returning [] through the `monkeypatch` fixture
parameter lets all four plants through; `undo()` reports each again.

This commit edits the gate module, which the packet cites, and carries the packet's re-render
(`write_packet()`: 42 lines changed, the gate blocks' cited blob id, nothing else). Before the
commit the packet tests that bind the cited content to HEAD are red by construction (the working
gate module is not HEAD's blob); the GREEN that counts is the run at this commit, recorded with
the next fix.

GREEN, `tests/test_v6_closing_gate.py` alone, before the commit:

```
57 passed in 10.40s
```

## Round-2 review fix IN46R2-03 -- the skeleton writer refuses non-UTF-8 bytes as no skeleton

At-commit run of the IN46R2-02 commit 50425a04aa (it edited the gate module and carried the
packet's re-render), both Phase 46 files:

```
87 passed in 184.39s (0:03:04)
```

Finding: `write_skeleton` decoded an existing file before its byte check, so non-UTF-8 bytes
raised `UnicodeDecodeError` instead of `RulingPresentError` (the file was left untouched).

Fix, in `tests/v6_closing_gate.py`: `_existing_text(data)` decodes and turns a decode error into
`RulingPresentError`; the file is still left untouched.

RED: `test_the_skeleton_writer_refuses_bytes_that_are_not_utf8` over the code before the fix,
failing on its own assertion (`assert <class 'UnicodeDecodeError'> is <class
'v6_closing_gate.RulingPresentError'>`):

```
1 failed in 0.76s
```

Load-bearing leg: `_existing_text` replaced through the `monkeypatch` fixture parameter by a bare
decode lets the `UnicodeDecodeError` through; `undo()` refuses with `RulingPresentError` again;
the planted bytes are unchanged throughout.

This commit edits the gate module and carries the packet's re-render (42 lines, the gate
blocks' cited blob id). GREEN, `tests/test_v6_closing_gate.py` alone, before the commit:

```
58 passed in 11.06s
```

## Round-2 review fix IN46R2-04 -- the shared dependencies of the re-executed blobs are stated

At-commit run of the IN46R2-03 commit fade5c1ffd (it edited the gate module and carried the
packet's re-render), both Phase 46 files:

```
88 passed in 183.57s (0:03:03)
```

Finding: the freshly executed gate blob imports `demo3_run_request_gate` from `sys.modules`, so a
shadowed or edited dependency moves the renderer and the recomputation together.

Disposition: the review's second option, a stated limit. The docstring of
`test_py_and_gate_values_recompute_from_the_committed_blobs` names the dependencies each executed
blob shares with the renderer: for the gate blob `demo3_run_request_gate` (g38),
`demo3_run_request_builder` and `hayes_verify.demo1a_profile_consumption_gate`; for the terminal
and entry blobs the other `hayes_verify.run_service_*` modules they import, and for the entry blob
`hayes_verify.demo3_fixture_run`. Measured while stating it: the review's remark that the
run_service modules import only the standard library holds for the lifecycle and request modules,
not for the terminal and entry modules. No check is added, so there is no RED; no assertion
changes.

The node, alone:

```
1 passed in 1.39s
```

## Round-2 review fix CR46R2-01, follow-up -- the independent service figures are read at K too

Final runs at b26330bb54 before this follow-up: `tests/test_v6_closing_packet.py` alone, `30
passed in 181.07s (0:03:01)`; `tests/test_v6_closing_gate.py` alone, `58 passed in 11.13s`.

Finding, found by auditing every test read of a path outside the frozen surface after the
CR46R2-01 commit: `_service_expected` counted the schema files with `git ls-files`, from the
index. A later commit adding a schema outside the frozen surface (`schemas` is not in it) would
have turned `test_service_figures_are_derived_by_code` red after K, against property (b).

Fix: the count is read from the tree at the evaluation commit (K, else HEAD).

RED: `test_the_service_figures_are_read_at_k_alone`, which plants a later schema in memory in the
index and at a moved HEAD, over the code before the fix, failing on its own assertion
(`{'schema_files': 8} != {'schema_files': 7}`):

```
1 failed in 0.66s
```

Load-bearing leg: the evaluation commit moved to the planted HEAD through the `monkeypatch`
fixture parameter makes the planted schema count; `undo()` restores the pinned figures.

GREEN, `tests/test_v6_closing_packet.py` alone (the packet re-rendered, unchanged):

```
31 passed in 172.92s (0:02:52)
```

## Round-3 review fix CR46R3-01 -- the record-branch leg reads K, and the K and R tests are rehearsed over a ruled HEAD

Finding: `test_the_frozen_record_branch_is_load_bearing` planted K as the live HEAD, so its first
assertion required the record at HEAD to be the unruled skeleton. That holds before R only.

Fix: the leg reads K as the other K tests do (`_freeze_commit_for_test()`). New check:
`test_the_k_and_r_tests_hold_over_a_ruled_head` plants, in memory, whatever of the 46-08 sequence
does not exist yet (the ledger commit L recording K alone on K; R holding a ruled record alone on
L), routes the readers the tests use through the plant, and runs the nine tests that read K, R,
HEAD or the record on disk. The ruled record is the rehearsed `all_accept` form, dated
SYNTHETIC_PROVENANCE_DATE, read with the ruling window moved onto that date. `_ruling_commit_problems`
now reads R through `_last_touch`, so the plant can route it. Nothing is written.

RED: the new test over the unfixed leg, failing on its own assertion (`{'test_the_frozen_record_branch_is_load_bearing': ...} == {}`); the eight other rehearsed tests passed:

```
1 failed, 1 passed in 8.47s
```

Load-bearing leg: `test_the_ruled_head_rehearsal_is_load_bearing` plants the skeleton in place of
the ruled record through the `monkeypatch` fixture parameter; the old K-is-HEAD leg then reads
`[]`; after `undo()` and the ruled plant it is red again.

GREEN, the three nodes, then `tests/test_v6_closing_gate.py` alone:

```
3 passed in 12.00s
60 passed in 19.33s
```

## Round-3 review fix WR46R3-01 -- 46-08 Task 1 step 2 excludes the S13 re-pin

Finding: step 2's `git diff --quiet -- src tests $PH/46-REVIEW-PACKET.md $REC` exits 1 while S13
holds, because `tests/demo3_run_request_draft.py` stays ` M`.

Fix, in `46-08-PLAN.md` line 120 and the acceptance line 143, line-neutral (345 lines before and
after): the pathspec carries `':(exclude)tests/demo3_run_request_draft.py'`, and a separate
`git status --porcelain -- tests/demo3_run_request_draft.py` must print
` M tests/demo3_run_request_draft.py`. No other `git diff --quiet` in the plan compares the
working tree with HEAD over `tests`: lines 145, 175, 177 and 271 compare `"$K" HEAD`, and line
173 compares the record alone. No check is added to a test file, so there is no RED.

Measured at 82f167b841, with the plan edit uncommitted:

```
EXIT=0
 M tests/demo3_run_request_draft.py
OLD_EXIT=1
```

## Round-3 review fix WR46R3-02 -- from K on, code values are read from K's own tree

Finding: from K on every `py` and `gate` value required the imported module's working bytes to
equal its blob at K (`frozen_code_problem`), so any later byte change to a cited run_service
module or `tests/v6_closing_gate.py`, a comment included, turned the packet tests red for good.

Fix: before K nothing changes (the imported module, bound to this repository's file). From K on,
`frozen_report(root, K)` writes every blob of K under `src`, `tests`, `schemas` and `docs` (the
gate module reads the last two at import) to a temporary directory outside the repository, each
file's bytes checked against its blob id (`write_frozen_tree`); one isolated run of the venv
interpreter (`-I -B -c FROZEN_PROGRAM`) imports the four run_service modules and the gate module
from that tree alone and reports their constants; `frozen_binding_problems` refuses the report
when a module was not imported from its path in that tree, or when any module came from this
repository's own `src` or `tests`. `frozen_code_problem` and `_code_problem` are removed. The
report is cached per full commit. Test changes, all in Phase 46 tests: the second half of
`test_from_k_on_the_packet_is_evaluated_at_k_alone` now holds that a working edit of the gate
module moves nothing from K on (it held the refusal); `test_py_and_gate_values_are_bound_to_this_repository`
pins the before-K path, the one it tests.

RED: `test_a_later_code_edit_moves_no_k_value` over the code before the fix (the working bytes of
every code path edited and a shadow module object planted, in memory), failing on its own
assertion (`'FIG lifecycle_states: ... the imported module differs from its blob at d3629171a0'`):

```
1 failed in 1.49s
```

RED: `test_k_values_are_bound_to_ks_own_tree` and `test_the_tree_of_k_holds_ks_blobs` over a draft
with both checks absent (binding problems `[]`, no blob-id comparison), failing on their own
assertions (`assert [] == [...]`; `DID NOT RAISE`); the module was restored from its scratchpad
copy and its sha256 compared equal (a455bbdf...0441):

```
2 failed in 4.58s
```

Load-bearing legs, through the `monkeypatch` fixture parameter: a program that puts this
repository's own `src` and `tests` first is refused, passes with `frozen_binding_problems`
disarmed, and is refused again after `undo()`; a blob altered in memory is refused, passes with
`blob_id` disarmed for it, and is refused again after `undo()`.

GREEN, `tests/test_v6_closing_packet.py` alone (the packet re-rendered by `write_packet()`, bytes
unchanged), then `tests/test_v6_closing_gate.py` alone:

```
34 passed in 187.18s (0:03:07)
60 passed in 19.27s
```

## Round-3 review fix WR46R3-03 -- a node id after `::` must name a test defined in its file

Finding: a code span `<tracked path>::<any word>` was removed whole before the digit check, so a
figure carried in the node suffix passed every sweep.

Fix: `References` also holds `nodes`, the (path, name) of every `def test_...` under tests/ at the
evaluation commit (`git grep` at that commit). A span with a node id is removed only when its
path is tracked and `_known_node` finds that test in that file; otherwise the whole span stays in
the swept line. Test input changed, in a Phase 46 test: `REFERENCE_SPANS` named the node
`test_x`, which is defined nowhere; it now names `test_the_freeze_commit_line_is_read_exactly`,
which is defined in that file. Its assertion is unchanged.

RED: `test_a_node_id_names_a_test_defined_in_its_file` over the code before the fix, failing on its
own assertion (`[] == ['line 1: unmeasured number: Closed: ...::items_13_of_14`.']`):

```
1 failed in 0.59s
```

Legs: a real node with digits (`test_the_shard_05_record_is_cited_with_its_figures` in its own
file) is removed; the same name under the other Phase 46 test file stays and is reported; the
plant after `RULED_INTRO` in the committed packet is reported. Load-bearing leg: `_known_node`
disarmed through the `monkeypatch` fixture parameter lets both plants through; after `undo()`
both are reported.

GREEN, `tests/test_v6_closing_packet.py` alone (the packet re-rendered, bytes unchanged), then
`tests/test_v6_closing_gate.py` alone:

```
35 passed in 178.63s (0:02:58)
60 passed in 19.07s
```

## Round-3 review fix WR46R3-04 -- the ruling-claim sweep catches an intervening word, the passive and "chose"

Finding: `RULING_CLAIM_RE` needed the verb right after "the developer", had no passive form, and
had no "chose".

Fix: up to two words may stand between "the developer" and the verb; `<verb> by the developer` is
caught; the verbs gain `chooses`, `chose` and `chosen`. The verb set is otherwise the round-1 set:
the assessment words and the further verbs the review proposed (`pick`, `agree`) are outside the
forms R46-10 named and are not added.

RED, each form through `ruling_text_problems` over the pattern before the fix (a scratchpad probe,
read-only), every one returning `[]`:

```
'The developer has accepted the service.' []
'The developer would have accepted the service.' []
'The developer already approved the debt.' []
'Accepted by the developer on the day.' []
'The option was chosen by the developer.' []
'Ruled by the developer.' []
'The developer chose Accept as built.' []
```

RED: `test_every_ruling_claim_form_is_caught` over the pattern before the fix, failing on its own
assertion (`[] == ['ruling claim: The developer has accepted']`):

```
1 failed in 0.70s
```

Load-bearing leg: the round-1 pattern restored through the `monkeypatch` fixture parameter lets
all seven plants through; after `undo()` each is caught. The plant after `RULED_INTRO` in the
committed packet is caught.

Self-trip check, the widened pattern over: the 126 pinned texts, the how statements and the
pair-rule disclosure, the header statements, the skeleton and the committed packet's scannable
text: no match in any. In quote bodies of the whole packet it matches twice ("the developer
ruled", "ruled by the developer"), both in Phase 43 quotes, which are not agent-recorded and so
not swept.

GREEN, `tests/test_v6_closing_packet.py` alone (the packet re-rendered, bytes unchanged), then
`tests/test_v6_closing_gate.py` alone:

```
36 passed in 178.38s (0:02:58)
60 passed in 19.07s
```

## Round-3 review fix IN46R3-02 -- committed bytes are read with `git cat-file blob`

Finding: `blob_at` ran `git show <rev>:<path>`, which stats its argument as a worktree path and
fails under a long checkout path on Windows.

Fix: `blob_at` runs `git cat-file blob <rev>:<path>`. The two `rev-parse <rev>:<path>` calls (in
`content_id` and in `test_sources_are_cited_by_content_not_by_commit`) gain `--verify`. No check is
added, so there is no test RED. Evidence instead, from a scratchpad probe over a `git clone
--shared` of 62fe496ffb whose path to the Phase 45 report is 232 characters, with
`core.longpaths false`, the code before the fix (the clone's own tests) and after it (this
working tree):

```
== old code (clone's tests, at 62fe496ffb)
full path length 232
blob_at ERROR git show exited 128 | git show exit 128
content_id OK a5e979c3c7
== new code (repo working tests)
full path length 232
blob_at OK 9290
content_id OK a5e979c3c7
```

GREEN, `tests/test_v6_closing_packet.py` alone (the packet re-rendered, bytes unchanged), then
`tests/test_v6_closing_gate.py` alone:

```
36 passed in 182.96s (0:03:02)
60 passed in 19.36s
```

## Round-3 review fix IN46R3-03 -- the packet and the record on disk are their committed copies

Finding: no test compared the working packet or the working record with its blob at HEAD, so an
uncommitted packet edit made with the renderer, or an uncommitted ruled record, passed.

Fix: `test_the_packet_and_record_on_disk_are_their_committed_copies`. The packet on disk must be
its blob at HEAD always; the record on disk must be its blob at HEAD once the record at HEAD is not
the skeleton (from R on). Before R the record is not compared with HEAD, because between writing
the answers and R it differs by design (gate-plan trap 2); there it is held to the skeleton or a
ruled form by `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`. The test is added
to the ruled-HEAD rehearsal of CR46R3-01, so it is also run over a planted R. Correction to the
round-2 fix record: "no call reads HEAD, the index or the working bytes of a non-code path" was
not true of the two files the tests open; this test now names that read.

RED: the test over a draft with the comparison absent (`_disk_copy_problems` returning `[]`),
failing on its own assertion (`[] == ['...46-REVIEW-PACKET.md: the copy on disk differs from its
blob at HEAD']`):

```
1 failed in 0.62s
```

Legs, in memory: a packet altered on disk is reported; a ruled record at HEAD with the skeleton on
disk is reported; the same ruled record on disk is not. Load-bearing leg: `DISK_COPIES` emptied
through the `monkeypatch` fixture parameter lets the altered packet through; after `undo()` it
is reported.

GREEN, `tests/test_v6_closing_gate.py` alone:

```
61 passed in 24.12s
```

## Round-3 review fix IN46R3-04 -- a stated limit: stage, then write the packet

Finding: before K a cited directory's id is built from the index, so a new file under a cited
directory that is not yet staged is left out of the id that `write_packet()` cites.

Measured before choosing: `git ls-files --others --exclude-standard -- schemas` names two
untracked files in this tree (`schemas/aa4_release_approver_authority.schema.json`,
`schemas/ctrl018_ems_return_envelope.schema.json`), outside every commit and protected by T-1-11.
Building the id from the working tree (tracked and untracked-not-ignored) would make the
`schemas` id differ from HEAD's in this tree until K, and refusing to write while such files
exist would refuse always. Neither is taken. Fix: the limit and the order (stage, then
`write_packet()`, then commit) are stated in the `write_packet` docstring. No check is added, so
there is no RED.

GREEN, `tests/test_v6_closing_packet.py` alone (the packet re-rendered, bytes unchanged):

```
36 passed in 181.99s (0:03:01)
```

## Round-3 review fix IN46R3-01 -- the digit sweep reads a decimal digit of any script

Finding: `DIGIT_RE` was `[0-9]`, so fullwidth digits passed the number sweep; a figure spelled in
words passes any digit sweep.

Fix: `DIGIT_RE` is `\d`, every Unicode decimal digit. Figures spelled in words are not swept; that
part is not fixed, and it is stated in the new test's comment and in the fix record. The packet's
scannable text holds no non-ASCII digit (the re-render and the committed packet tests are green).

RED: `test_a_digit_of_any_script_is_swept` (the planted line is written with `１`-style
escapes, so the source stays ASCII) over the pattern before the fix, failing on its own assertion
(`[] == ['line 1: unmeasured number: ...']`):

```
1 failed in 0.78s
```

Load-bearing leg: `DIGIT_RE` set back to `[0-9]` through the `monkeypatch` fixture parameter lets
the plant through; after `undo()` it is reported.

GREEN, `tests/test_v6_closing_packet.py` alone (the packet re-rendered, bytes unchanged), then
`tests/test_v6_closing_gate.py` alone:

```
37 passed in 184.02s (0:03:04)
61 passed in 22.06s
```

## Round-4 review fix CR46R4-01 -- no R is planted past L, and the decline is rehearsed

Finding: `_plant_ruled_sequence` planted a ruled R whenever the record at HEAD was the skeleton,
so once HEAD is past L with the record unruled (the decline, 46-08 step 13: the SUMMARY is
committed after L), the planted R's parent is not L and
`test_the_k_and_r_tests_hold_over_a_ruled_head` fails for good.

Fix: the rule is a named predicate, `_r_can_follow`: R is planted only when the top of the
sequence is L (the real ledger commit, or the planted one). The plant takes `after_l` (the
decline commits SIM_SUMMARY_COMMIT and SIM_STATE_COMMIT, planted between L and the R decision)
and `later` (one later commit touching tracking and appending to the ledger). The ruled-head test
and its load-bearing leg return early on the declined state, and the ruled-head test also runs
the ten K, R and HEAD tests over a later commit past R. New:
`test_the_k_and_r_tests_hold_after_a_decline` and its leg
`test_the_decline_rehearsal_is_load_bearing`.

RED: `test_the_k_and_r_tests_hold_after_a_decline` with `_r_can_follow` returning True (the
round-3 rule), failing on its own assertion (`assert _sim_failures() == {}`):

```
{'test_the_ruling_commit_follows_the_freeze_ledger_commit': 'assert '
                                                            "['2e2e2e2e2e:... "
1 failed in 11.11s
```

Load-bearing leg: `_r_can_follow` set to `lambda sequence, holder: True` through the `monkeypatch`
fixture parameter puts R on the decline's last commit, and the rehearsal reports exactly
`test_the_ruling_commit_follows_the_freeze_ledger_commit` with RULING_PARENT_PROBLEM; after
`undo()` no R is planted and nothing fails.

GREEN, the four rehearsal tests, then each file alone:

```
4 passed in 48.91s
63 passed in 59.47s
37 passed in 198.47s (0:03:18)
```

## Round-4 review fix IN46R4-05 -- 46-07's fix-commit rule states the staging order

Finding: the 46-07-PLAN.md line 53 rule said a fix "re-runs `write_packet()` and commits the
packet in the same commit", without "stage first" (IN46R3-04's order).

Fix: line 53 now reads "stages its files first, then re-runs `write_packet()`, then commits the
packet in the". Line-neutral: `git diff --numstat` gives `1 1`; the plan holds 189 lines, 0
carriage returns and the same 10 non-ASCII bytes before and after. No check is added, so there is
no RED.

## Round-4 review fix WR46R4-01 -- from K on the independent routes read K's own tree

Finding: after K, `_service_expected`, `_independent_value` (`_import`), the `STATES` legs and
the py FIG commands read the live modules, so a later change to a cited value turned the packet
tests red for good.

Fix (`tests/test_v6_closing_packet.py` only; the packet module and the packet are unchanged):

- `_code_value` reads a service-module constant by direct import before K, as before, and from K
  on from `_k_values(K)`. `_service_expected`, `_independent_value` and the four `STATES` legs
  (`_states()`) go through it; the entry text for `command_flags` is its blob at K from K on.
- `_k_values` is a route of this file alone: `_write_src` writes K's `src` through the
  repository's git reader, one tree and one blob at a time, recomputing each blob id;
  `K_VALUES_PROGRAM` runs under `-I -B`; `_k_binding_problems` refuses a service module not
  imported from its file in that tree, or any module from this repository's `src` or `tests`.
  It shares nothing with `FROZEN_PROGRAM`, `write_frozen_tree` or `frozen_report`.
- From K on, a py FIG command's own program runs over K's `src` (`_k_command_output`), with
  its module's file checked against that tree.

RED: `test_a_later_value_change_moves_no_independent_route` with `_code_value` reading the
imports at every point, failing on its own assertion (`_service_expected() == SERVICE_FIGURES`
at a planted K, with the later values planted in memory):

```
E     {'exit_arguments_refused': 36} != {'exit_arguments_refused': 35}
E     {'stop_codes': 12} != {'stop_codes': 11}
E     {'lifecycle_states': 10} != {'lifecycle_states': 9}
E     {'refusal_codes': 22} != {'refusal_codes': 21}
1 failed in 1.05s
```

Load-bearing legs (`test_the_k_route_is_load_bearing`, `monkeypatch` fixture parameter):
`_code_value` set to the import route lets the later refusal code through at K, and after `undo()`
it is not read; a planted live lifecycle file is refused by `_k_binding_problems`, passes with
`SERVICE_MODULES` emptied, and is refused again after `undo()`; with `K_COMMAND_PREFIX` emptied
the py command imports this repository's module and is refused, and after `undo()` it reproduces
the FIG value. Before K the same plant moves every route, so they stay apart from the renderer.

GREEN, the two new tests, then each file alone:

```
2 passed in 20.43s
39 passed in 206.62s (0:03:26)
63 passed in 59.97s
```

## Round-4 review fix WR46R4-02 -- the ruling-claim sweep is sentence-scoped

Finding: `RULING_CLAIM_RE` allowed at most two bare words between "the developer" and the verb,
so a comma, three words, a possessive, a missing "the", "signed off" and "opted for" passed.

Fix: the review's sentence-scoped pattern, adapted. "developer" (with or without "the", or as
"developer's") and a ruling verb later in the same sentence, up to 60 characters on; the passive
(a verb, then "by", then "developer", within the sentence); and "the developer's ruling is|was".
Verbs gain `opts`, `opted` and `signed off`. Adaptations, each measured: `pick` and `agree` are
left out (R46-12 named the forms it covers); bare "ruling" is not a verb, only the named form
"developer's ruling is"; verbs match in lower or initial-capital case only. With the review's
pattern as written the whole skeleton gave 4 matches (`developer's ruling`, `developer ruling`,
`Developer Ruling`, and `developer does not answer stays ... NOT YET RULED`); with the adapted
one it gives 0.

RED per form (`probe_claim.py`, in memory): each of the seven forms gives no match under the
round-3 pattern (`current: False`) and one claim under the new one. RED of the new test
`test_every_round_four_claim_form_is_caught` over the module before the fix, failing on its own
assertion at the first form:

```
C:\temp\standars\hayes-verify\tests\test_v6_closing_packet.py:785: AssertionError: The developer's ruling is Accept as built.
1 failed in 0.66s
```

Self-trip proof, in the same test and in the probe: 0 matches over the committed packet's
agent-prepared text, the 152 pinned gate texts, the whole skeleton, and, for each of the 13
rehearsed answered forms (`g.REHEARSAL_FORM_NAMES`), its agent-authored parts and its 322 answer
values. Load-bearing leg: `RULING_CLAIM_RE` set to the round-3 pattern through the `monkeypatch`
fixture parameter lets every form through; after `undo()` each is reported.

GREEN, after staging and `write_packet()` (packet bytes unchanged, sha256 `963a3155...1c4b`),
each file alone:

```
40 passed in 206.48s (0:03:26)
63 passed in 60.48s (0:01:00)
```

## Round-4 review fix IN46R4-02 -- the frozen tree and report take a full commit id alone

Finding: `frozen_report` and `write_frozen_tree` accepted `HEAD` or a short id, and the report
cache would then hold a stale tree once HEAD moved.

Fix: `FULL_COMMIT_RE` (40 lowercase hex) is checked by `_full_commit` at the start of
`write_frozen_tree` and in `frozen_report` before its cache (`_frozen_report_at`) is reached.

RED: `test_the_frozen_tree_takes_a_full_commit_alone` over the module before the fix, failing on
its own assertion:

```
C:\temp\standars\hayes-verify\tests\test_v6_closing_packet.py:2194: Failed: DID NOT RAISE <class 'v6_closing_packet.LocatorError'>
1 failed in 1.45s
```

Load-bearing leg: `FULL_COMMIT_RE` set to `.+` through the `monkeypatch` fixture parameter lets
`HEAD` write a tree; after `undo()` it is refused.

GREEN, after staging and `write_packet()` (packet bytes unchanged), each file alone:

```
1 passed in 1.39s
41 passed in 204.22s (0:03:24)
63 passed in 60.04s (0:01:00)
```

## Round-4 review fix IN46R4-03 -- the frozen subprocess no longer runs with `cwd=tree`

Finding: CreateProcess refuses a working directory past MAX_PATH, so `cwd=tree` failed closed
(WinError 267) once the temp root was long.

Fix: `build_frozen_report` runs the subprocess with `cwd=tree.anchor`, the drive root, which holds
none of this repository's files (`C:\src`, `C:\tests`, `C:\schemas`, `C:\docs` and
`C:\.planning` are absent, measured). `-I` keeps the working directory off `sys.path`, and a
relative read at import would fail rather than read the repository. The test file's own K route
(WR46R4-01) uses the same working directory. Behaviour is otherwise unchanged; every binding
check still refuses. No check is added, so there is no RED; the probe below is the evidence.

Probe `probe_longtemp.py` (scratchpad only; `tempfile.tempdir` set to a 298-character directory
inside the scratchpad, removed afterwards), before and after the fix:

```
temp root 298 ERROR NotADirectoryError [WinError 267] The directory name is invalid
temp root 298 tree 317 OK 201 modules loaded
```

GREEN, after staging and `write_packet()` (packet bytes unchanged), each file alone:

```
41 passed in 208.77s (0:03:28)
63 passed in 59.09s
```

## Round-4 review fix IN46R4-04 -- the frozen subprocesses load no socket, ssl, http or asyncio module

Finding: the frozen subprocess runs outside the netblock, and nothing tested that it loads no
network module.

Fix: `test_the_frozen_subprocesses_load_no_network_module` reads the loaded-file lists of both
frozen subprocesses (the renderer's `frozen_report` and this file's `_k_report`) and refuses any
`socket.py`, `ssl.py`, `_ssl` extension, or file of the `http` or `asyncio` packages
(`NETWORK_FILE_RE`). The subprocesses stay outside the netblock: that is disclosed, not changed.

Measured, differing from the review: the C extension `_socket.pyd` IS loaded, at import, by
`typing_extensions`, through `hayes_verify.demo3_fixture_run > jsonschema > jsonschema._format >
jsonschema.exceptions > referencing.exceptions > referencing._core > typing_extensions`
(`probe_socket.py`, scratchpad). `socket.py`, `ssl`, `http` and `asyncio` are not loaded. The
first draft of the pattern also matched `_socket` and failed on the real report:

```
E   AssertionError: assert (['C:\\Users\\...\_socket.pyd'] == []
1 failed in 6.20s
```

The pattern was narrowed to the four modules the item names; the `_socket` load is stated, not
checked.

RED, in memory: the planted `socket.py` and `http/client.py` are reported while armed
(`armed True`) and pass with the pattern disarmed (`disarmed, planted reported: []`). The test's
load-bearing leg does the same through the `monkeypatch` fixture parameter and is caught again
after `undo()`.

GREEN, each file alone:

```
1 passed in 7.46s
42 passed in 211.08s (0:03:31)
63 passed in 59.51s
```

## Round-4 review fix IN46R4-01 (in part) -- non-decimal numerals are swept

Finding: `\d` does not match Unicode No and Nl numerals (circled digits, superscripts, Roman
numerals), and made-up id shapes (`FIXED-13`, `v13.14`) are removed whether or not the id exists.

Fix, the cheap half only: `_holds_numeral` reports a line holding a `\d` digit or any character
of category No or Nl (`NUMERAL_CATEGORIES`). The committed packet's agent-prepared text holds no
such character (measured: none). Made-up id shapes are not fixed; they are a stated limit in the
new test's comment and the fix record.

RED: `test_a_non_decimal_numeral_is_swept` (plants written as `\u` escapes, so the source stays
ASCII) over the module before the fix, failing on its own assertion:

```
C:\\temp\\standars\\hayes-verify\\tests\\test_v6_closing_packet.py:793: AssertionError: assert [] == ['line 1: unm...d: \u2460\u2462 of \u2460\u2463.']
1 failed in 0.78s
```

Load-bearing leg: `NUMERAL_CATEGORIES` set to `()` through the `monkeypatch` fixture parameter
lets every plant through; after `undo()` each is reported.

GREEN, after staging and `write_packet()` (packet bytes unchanged), each file alone:

```
2 passed in 2.27s
43 passed in 224.97s (0:03:44)
63 passed in 67.44s (0:01:07)
```

## Round-4 fix-up to WR46R4-01 -- the new legs compare with the live values, not K's

Found by the clone sequence, step E (a later commit V changing cited values after R, clone only):
`test_the_k_route_is_load_bearing` asserted, under its disarm leg, that the import route reads
`SERVICE_FIGURES["refusal_codes"] + 1`. That holds only while the live value is K's; after V the
live count is 22 and the planted count 23. The before-K leg of
`test_a_later_value_change_moves_no_independent_route` made the same assumption. This was the
trap the finding names, inside the test that closes it.

RED, clone step E, both Phase 46 files in one process:

```
E   assert 23 == (21 + 1)
FAILED tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing - as...
1 failed, 105 passed in 225.51s (0:03:45)
```

Fix: the disarm leg asserts that the planted module is read
(`== len(request.REFUSAL_CODES) != SERVICE_FIGURES["refusal_codes"]`); the before-K leg compares
with the values read before the plant. No other assertion changes.

GREEN: the two tests at clone state E (fixed file copied in, then restored from its blob), then
this repository, each file alone:

```
2 passed in 20.41s
43 passed in 216.80s (0:03:36)
63 passed in 60.66s (0:01:00)
```

## Round-5 review fix WR46R5-01 -- the later-value plant is K's value and one more

Finding: `_later_values` built its plant from the live modules (`request.REFUSAL_CODES` and the
others) plus one item, and `test_the_k_route_is_load_bearing` compared it with the live count.
A later commit that removes one refusal code leaves the plant equal to K's count, so the test
went red for good (review row E2: `assert 21 != 21`). A later rename of a planted name raised
`AttributeError` in both tests that call `_later_values`.

Fix (`tests/test_v6_closing_packet.py` only; the packet module and the packet are unchanged):

- `_later_shadow(alias)` builds each planted module from the values the routes check. Every
  name the service figures read (`SERVICE_COUNTS`, `SERVICE_EXITS`) and each planted name
  (`LATER_ITEMS`) comes through `_code_value`: K's value from K on, the import before K. The
  live module adds only its other upper-case names, read with `dir()`, which never raises.
- `test_the_k_route_is_load_bearing` sets K before it plants, so the plant is K's value and one
  more, and its disarm leg asserts `moved == SERVICE_FIGURES["refusal_codes"] + 1`.
- A new leg in the same test deletes `terminal.STOP_CODES` in memory (`monkeypatch.delattr`), as
  a later rename would leave it. The K route still gives `SERVICE_FIGURES`, and the import route
  reads the plant, K's stop codes and one more.
- Phase 46 assertion changed (none older): the disarm leg's
  `moved == len(request.REFUSAL_CODES) != SERVICE_FIGURES["refusal_codes"]`.

RED 1, the round-4 code, with one refusal code removed in memory from the imported module (scratch
plugin `r5_live_removal`, no file written), the two tests by node id:

```
E   AssertionError: assert 21 != 21
FAILED tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing - As...
1 failed, 1 passed in 8.37s
```

RED 2, the new disarm assertion with the round-4 helper rebound in memory (scratch plugin
`r5_old_later`) and the same removal:

```
E   assert 21 == (21 + 1)
1 failed in 0.77s
```

RED 3, the new rename leg with the round-4 helper rebound in memory. This RED is the defect's own
exception, raised in the round-4 helper, not an assertion of the leg:

```
E   AttributeError: module 'hayes_verify.run_service_terminal' has no attribute 'STOP_CODES'
FAILED tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing - At...
1 failed in 4.48s
```

Load-bearing leg: the existing disarm (`_code_value` set to `_imported_value` through the
`monkeypatch` fixture parameter) reads the plant at K, and after `undo()` the K route reads
`SERVICE_FIGURES`. The rename leg runs under the same disarm.

GREEN, the two tests by node id, then the same with the in-memory removal, then each file alone:

```
2 passed in 21.78s
2 passed in 21.59s
43 passed in 236.53s (0:03:56)
63 passed in 68.60s (0:01:08)
```

## Round-5 review fix WR46R5-02 -- the ruling-claim pattern is no narrower than round 3's

Finding: two round-4 adaptations made `RULING_CLAIM_RE` narrower than the round-3 pattern. Verbs
matched in lower or initial-capital case only, so an all-capitals claim passed. The sentence gap
excluded `\n`, so a claim broken across a line passed. The gap also excluded every ".", so a
claim with `v6.0` or a `.md` name inside the sentence passed.

Fix (`tests/v6_closing_packet.py`, the review's candidate pattern, measured):

- `RULING_VERBS` matches in any case. `signed off` takes `\s+` between its words.
- The record's status token `NOT YET RULED` is kept out by the lookbehind ``(?<!`NOT YET )``
  instead of by case.
- `_SENTENCE_GAP` is `(?:[^.;\n]|\.(?=\w)|\n(?!\s*\n))`: a "." followed by a word character and
  one line break (not a blank line) stay inside the sentence.
- `_POSSESSIVE` takes a typographic apostrophe (`\u2019`, written as an escape) as well as `'`.

Test (`tests/test_v6_closing_packet.py`): `test_every_round_five_claim_form_is_caught`.

- `CLAIM_FORM_PLANTS_R5`: ten forms, each reporting exactly its claim. Three are all capitals,
  three are broken across a line, three hold a "." inside the sentence, and one has a
  typographic apostrophe.
- `CLAIM_STOP_PLANTS`: a blank line, a full stop before a space and a semicolon each end the
  sentence (no claim).
- `_narrowed_plants()`: every plant the round-3 pattern catches is caught by the module's
  pattern, so a later narrowing goes red.
- The lookbehind is load-bearing: without it the skeleton gives one match.
- The sweep over every text the pattern must not trip stays in
  `test_every_round_four_claim_form_is_caught`, which reads the module's pattern.

RED, the new test against the module before the fix, failing on its own assertion:

```
E   AssertionError: THE DEVELOPER ACCEPTED THE SERVICE.
E   assert [] == ['ruling clai...PER ACCEPTED']
1 failed in 0.71s
```

RED for each new form, in memory, `p.ruling_text_problems(plant, claude)` over the module before
the fix, and the narrowed plants:

```
RED 'THE DEVELOPER ACCEPTED THE SERVICE.' []
RED 'The developer ACCEPTED the service.' []
RED 'ACCEPTED BY THE DEVELOPER.' []
RED 'The developer\naccepted the service as built.' []
RED 'The developer has\naccepted the service.' []
RED 'Accepted by\nthe developer on review.' []
RED 'The developer, for v6.0, accepted the service.' []
RED 'The developer, per 46-RULINGS-EXECUTE.md, accepted the service.' []
RED 'Accepted (v6.0) by the developer.' []
RED 'The developer\u2019s ruling is Accept as built.' []
narrowed ["'THE DEVELOPER ACCEPTED THE SERVICE.'", "'The developer ACCEPTED the service.'", "'ACCEPTED BY THE DEVELOPER.'", "'The developer\\naccepted the service as built.'", "'The developer has\\naccepted the service.'", "'Accepted by\\nthe developer on review.'"]
```

Load-bearing legs (`monkeypatch` fixture parameter): with `RULING_CLAIM_RE` set to the round-4
pattern (`ROUND_FOUR_CLAIM_RE`) every round-5 form gives `[]` and six plants are narrowed; after
`undo()` every form is caught and none is narrowed. With the lookbehind removed the skeleton
gives one match; after `undo()` it gives none.

Measured in memory with the fixed module (0 matches in every set; the skeleton holds `NOT YET
RULED` 17 times):

```
packet texts 1 matches 0
pinned texts 152 matches 0
skeleton texts 1 matches 0
agent-authored texts 13 matches 0
answers texts 322 matches 0
agent-quote-bodies texts 2 matches 0
gate-all-texts texts 126 matches 0
skeleton holds NOT YET RULED: 17
```

GREEN, the four claim tests by node id, then each file alone:

```
4 passed in 2.21s
44 passed in 267.59s (0:04:27)
63 passed in 77.14s (0:01:17)
```

## Round-5 review fix IN46R5-01 -- the K command route holds under a non-ASCII temp path

Finding: `_k_command_output` runs its child under `-I`, which ignores `PYTHONUTF8` and
`PYTHONIOENCODING`, so the child printed the module path in the console code page and this file
decoded it as UTF-8. Under a temp root holding an accented letter the parent raised
`UnicodeDecodeError`; with CJK characters too the child raised `UnicodeEncodeError`.

Fix (`tests/test_v6_closing_packet.py` only): the child runs with `K_COMMAND_OPTIONS`, `-X utf8`.
That is a command-line option, which `-I` does not ignore. The two JSON routes are unchanged.

Test: `test_the_k_command_route_holds_under_a_non_ascii_temp_path` sets `tempfile.tempdir` to
each of `NON_ASCII_TEMP_NAMES` (written as escapes) under `tmp_path`, and the py FIG command
reproduces its value. Load-bearing leg: with `K_COMMAND_OPTIONS` set to `()` through the
`monkeypatch` fixture parameter the route raises; after `undo()` it reproduces the value again.
The leg runs only where the code page is not already UTF-8 (`locale.getencoding()`), because
there the option changes nothing. Here it is `cp1252`.

The roots sit under a system temp directory (`K_EXPORT_PREFIX`) that the test removes, never in
the repository's basetemp: whole-repository walkers read `.pytest-temp`. The first draft used
`tmp_path`; it was moved before the commit, and the RED below was observed on that draft. Its
assertion is unchanged, and the disarm leg reproduces the same failure in memory.

RED, the new test with the option defined but not passed to the child, failing on its own
assertion:

```
E   AssertionError: 't\xe9mp'
E   assert 'raised UnicodeDecodeError' == '9'
1 failed in 3.75s
```

Probe (`probe_nonascii_temp.py` in the session scratchpad), before and after:

```
before:
't\xe9mp' renderer report OK 201
't\xe9mp' test-file report OK 160
't\xe9mp' test-file command ERROR UnicodeDecodeError "'utf-8' codec can't decode byte 0xe9 in position 130: invalid continuation byte" b''
't\xe9mp-\u65e5\u672c' renderer report OK 201
't\xe9mp-\u65e5\u672c' test-file report OK 160
't\xe9mp-\u65e5\u672c' test-file command ERROR CalledProcessError "Command '['C:\\\\temp\\\\standars\\\\hayes-verify\\\\.venv\\\\Scripts\\\\python.exe', '-I', '
  (child stderr: UnicodeEncodeError: 'charmap' codec can't encode characters in position 131-132: character maps to <undefined>)
after:
't\xe9mp' renderer report OK 201
't\xe9mp' test-file report OK 160
't\xe9mp' test-file command OK True
't\xe9mp-\u65e5\u672c' renderer report OK 201
't\xe9mp-\u65e5\u672c' test-file report OK 160
't\xe9mp-\u65e5\u672c' test-file command OK True
```

GREEN, the new test by node id, then each file alone:

```
1 passed in 18.33s
45 passed in 292.82s (0:04:52)
63 passed in 73.74s (0:01:13)
```

## Round-5 review fix IN46R5-03 -- 46-07's rehearsal step selects both K and R hold rehearsals

Finding: 46-07 Task 1 step 2's `-k "rehears or gate_fails or record_is_the_skeleton"` deselects
`test_the_k_and_r_tests_hold_over_a_ruled_head` and `test_the_k_and_r_tests_hold_after_a_decline`.
T-46-61's row names the same expression.

Fix (`46-07-PLAN.md` only, line-neutral): both places now read
`-k "rehears or gate_fails or record_is_the_skeleton or k_and_r"`. No test reads the plan.

Measured with `--collect-only` over `tests/test_v6_closing_gate.py`:

```
before: -k "rehears or gate_fails or record_is_the_skeleton"
21/63 tests collected (42 deselected) in 0.43s
after:  -k "rehears or gate_fails or record_is_the_skeleton or k_and_r"
23/63 tests collected (40 deselected) in 0.43s
added:
tests/test_v6_closing_gate.py::test_the_k_and_r_tests_hold_over_a_ruled_head
tests/test_v6_closing_gate.py::test_the_k_and_r_tests_hold_after_a_decline
```

Line shift: none. `git diff --numstat` gives `2 2`: lines 92 and 182 changed in place. The plan
holds 189 lines before and after, with 0 carriage returns and the same 10 non-ASCII bytes.

## Round-5 review fix IN46R5-04 -- the number sweep's limits are stated in the packet; CJK numerals are swept

Finding: CJK numerals (category Lo) and Roman numerals written in ASCII letters pass the number
sweep, and the words and invented-id limits were stated only in a test comment and the fix
records, not in the packet the developer reads.

Fix (`tests/v6_closing_packet.py`, with the packet re-rendered in the same commit):

- `NUMBER_SWEEP_LIMITS` is rendered right after the opening statements, before the first
  section:

  > The number sweep over agent-prepared lines does not catch a number spelled out in words, a
  > number inside a token shaped like a listed id whether or not that id exists, or a Roman
  > numeral written in ASCII letters.

- `_holds_numeral` also reports a letter of category Lo that has a numeric value
  (`_has_numeric_value`), which is how the CJK numerals are coded. The check is limited to Lo, so
  `NUMERAL_CATEGORIES` stays the only rule for No and Nl and its existing disarm leg is unchanged.
- Measured: the packet's characters outside ASCII are U+00A7, U+00D7, U+0430 and U+2026, none of
  category Lo.

Tests:

- `test_the_packet_states_the_number_sweep_limits`: the statement is in the committed and the
  rendered packet's head, and names the three limits. Load-bearing leg: with the statement
  removed the head check reports it; with `NUMBER_SWEEP_LIMITS` set to `PACKET_OPENING` through
  the `monkeypatch` fixture parameter the same text passes; after `undo()` it is reported again.
- `test_a_cjk_numeral_is_swept`: `CJK_NUMERAL_PLANTS` (escapes) are each reported. Load-bearing
  leg: with `_has_numeric_value` returning False they pass; after `undo()` they are reported.

RED, each test over the module before the change (the statement defined but not rendered; the
plants with no Lo rule), failing on its own assertion:

```
tests\test_v6_closing_packet.py:188: in test_the_packet_states_the_number_sweep_limits
E   assert ['the number ...irst section'] == []
tests\test_v6_closing_packet.py:837: in test_a_cjk_numeral_is_swept
E   AssertionError: assert [] == ['line 1: unm...ed: \u4e09 of \u5341\u56db.']
2 failed in 0.94s
```

GREEN, after staging and `write_packet()`, with the re-rendered packet staged in the same commit
(sha256 `290fa945...dc8f`, was `963a3155...1c4b`; one line and one blank line added after the
opening statements). The two new tests, the numeral, opening and byte-binding tests by node id,
then the packet file alone:

```
5 passed in 9.95s
47 passed in 272.68s (0:04:32)
```

The gate file, run before the commit with the re-rendered packet staged, read
`4 failed, 59 passed in 46.51s`. Every failure is the IN46R3-03 check
`test_the_packet_and_record_on_disk_are_their_committed_copies` (`46-REVIEW-PACKET.md: the copy on
disk differs from its blob at HEAD`), directly and through the three rehearsals that run it. That
check passes only once the packet is committed, so this finding's GREEN for both files is run at
the commit and recorded in the next ledger section.

## Round-5 review fix IN46R5-04 -- GREEN at its commit (ledger-only follow-up)

Run at 103f5ead4a, the IN46R5-04 commit, each file alone, then the line-length regression test.
This section is committed alone, after that commit, because the re-rendered packet makes the gate
file's on-disk check red until the packet is committed (previous section):

```
63 passed in 74.60s (0:01:14)
47 passed in 280.46s (0:04:40)
8 passed in 2.54s
```

## Round-5 fix-up to WR46R5-01 -- the rename leg tolerates a real later rename

Found by the clone sequence, pass 1, row E3 (clone only): after R and the later commits of row D, a
commit V3 renames `STOP_CODES` in `run_service_terminal.py` (`HALT_CODES = STOP_CODES`, then
`del STOP_CODES`). The new rename leg of `test_the_k_route_is_load_bearing` called
`monkeypatch.delattr(terminal, "STOP_CODES")`, which raises when the name is already gone. So the
leg written to prove that a later rename is harmless was itself red after a real one. This is
the round's own trap, in the leg that closes it.

RED, clone pass 1, row E3, both Phase 46 files in one process:

```
tests\test_v6_closing_packet.py:1555: in test_the_k_route_is_load_bearing
E   AttributeError: STOP_CODES
FAILED tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing - At...
2 failed, 108 passed in 254.37s (0:04:14)
```

Fix: `monkeypatch.delattr(terminal, "STOP_CODES", raising=False)`. No assertion changes.

The second E3 failure is not this round's code: `test_a_later_code_edit_moves_no_k_value`
(WR46R3-02) pins the before-K renderer route in its last leg, and the renderer reads
`terminal.STOP_CODES` from the live module there:

```
tests\v6_closing_packet.py:618: in _py_value
E   AttributeError: module 'hayes_verify.run_service_terminal' has no attribute 'STOP_CODES'
```

It is stated as a limit in the round-5 fix record, not fixed.

Check in the clone at E3, the fixed file copied in and then written back from its blob:

```
nodes: test_the_k_route_is_load_bearing, test_a_later_code_edit_moves_no_k_value,
       test_a_later_value_change_moves_no_independent_route
.F.                                                                      [100%]
FAILED tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value
1 failed, 2 passed in 33.49s
```

GREEN in this repository, the test by node id, then each file alone:

```
1 passed in 18.29s
47 passed in 253.87s (0:04:13)
63 passed in 65.74s (0:01:05)
```

## Round-6 review fix WR46R6-01 -- a cited name its module lacks is a problem, not an escape

`_py_value` reads the cited name through `_py_attribute`, which raises `LocatorError` when the
module no longer defines it. `_fig_problems`, `figure_problems` and `block_problems` already turn a
`LocatorError` into a problem. New test `test_a_cited_name_its_module_lacks_is_a_problem` deletes,
in memory, all 18 names the py FIG rows outside the lifecycle module cite, and asserts each of the
18 FIG lines and each of the 10 py derived blocks outside lifecycle reports its own problem.

RED, the new test by node id, with the renderer before the fix (the test failing on its own first
assertion):

```
tests\test_v6_closing_packet.py:2392: in test_a_cited_name_its_module_lacks_is_a_problem
    assert figs <= set(_outcome(p.figure_problems, text)), _outcome(p.figure_problems, text)
E   AssertionError: ["raised AttributeError: module 'hayes_verify.run_service_terminal' has no attribute 'BLOCKED_CODES'"]
1 failed in 1.01s
```

Load-bearing leg, in memory, in the same test: with `_py_attribute` set to a bare `getattr`, both
checks raise `AttributeError` again; after `monkeypatch.undo()` both report every problem.

The packet is re-rendered after staging and its bytes are unchanged:
`290fa945f7fbd634e6e3449169be3f3064c122a1a611642ab63ea6ec1e7edc8f`.

GREEN in this repository, the new test and `test_a_later_code_edit_moves_no_k_value` by node id,
then each file alone, then the line-length regression test:

```
2 passed in 17.46s
48 passed in 252.14s (0:04:12)
63 passed in 72.79s (0:01:12)
8 passed in 2.66s
```

## Round-6 review fix WR46R6-02 -- the binding test survives a later rename of STATES

`test_py_and_gate_values_are_bound_to_this_repository` sets its before-K pin through
`_bound_plant`, at the start and again after each `monkeypatch.undo()`. From K on, the plant is a
lifecycle module built from `_states()` (K's STATES) with this repository's file, and the lifecycle
file's working bytes read as its blob at HEAD. Before K the plant adds nothing: the live module and
the working file are read as before, so nothing the test proves before K changes. The shadow's
STATES is `_states()` (the live value before K). No assertion changed.

This is a test setup change, not a new check. Its RED and GREEN were measured by a scratch pytest
plugin, in memory, that plants K as HEAD (`_freeze`) and then makes the later change in memory:
`e4` deletes `STATES` from the imported lifecycle module; `f` reads the lifecycle file's working
bytes as HEAD's plus one line (IN46R5-02). The `-old` modes restore the round-5 setup. The test by
node id, at ec94e87ee6 plus this edit:

```
e4-old: C:\temp\standars\hayes-verify\tests\v6_closing_packet.py:626: v6_closing_packet.LocatorError: py locator len(hayes_verify.run_service_lifecycle.STATES): hayes_verify.run_service_lifecycle defines no STATES
e4-old: 1 failed in 0.71s
e4:     1 passed in 5.41s
f-old:  C:\temp\standars\hayes-verify\tests\test_v6_closing_packet.py:1170: AssertionError: assert ['FIG planted...rs from HEAD'] == []
f-old:  1 failed in 0.60s
f:      1 passed in 5.46s
```

The e4-old RED is the defect's own error (`LocatorError` since WR46R6-01), not an assertion of the
test, and is disclosed as such. The f-old RED is the test's own assertion: the planted
`working_bytes` closes IN46R5-02's row F, because the before-K "differs from HEAD" check reads the
working file through `p.working_bytes` (`head_binding_problem` -> `content_id` ->
`_working_blob_id`). The scratch clone measures both rows on real commits.

GREEN in this repository, each file alone, then the line-length regression test:

```
48 passed in 265.30s (0:04:25)
63 passed in 65.50s (0:01:05)
8 passed in 2.68s
```

## Round-6 review fix IN46R6-02 -- the number sweep's limits name the id shapes

As ruled in R46-17 ("State the limits only"): no matching code changed. `NUMBER_SWEEP_LIMITS` keeps
its round-5 sentence and adds one naming the shapes it skips, one per `ID_SHAPES` entry, in words
and letters only (N for a digit, L for a capital letter): a date, `Phase N`, a version, a hex
token, a threat id `T-N-N`, a decision or ruling id, `DEMO-N`, `SHARD-NN`, a word of capitals, a
hyphen and two digits, and the finding and review id shapes. The statement holds 0 decimal digits and 0
non-ASCII characters; in memory, the number, ruling and claim sweeps give `[]` on it.

New test `test_the_number_sweep_limits_name_every_id_shape`: one phrase per `ID_SHAPES` entry
(`len(ID_SHAPE_WORDS) == len(p.ID_SHAPES)`), each in the statement, and no decimal digit in it.
Load-bearing leg, in memory: with the statement cut to its round-5 sentence, all ten phrases are
reported missing; after `monkeypatch.undo()`, none.

RED, the new test by node id, with the round-5 statement:

```
tests\test_v6_closing_packet.py:223: in test_the_number_sweep_limits_name_every_id_shape
    assert _unstated_shapes(p.NUMBER_SWEEP_LIMITS) == []
E   AssertionError: assert ['LLNNLNN-NN'..., 'vN.N', ...] == []
1 failed in 0.73s
```

The packet was re-rendered after staging (stage, `write_packet()`, commit): one line changed,
sha256 `290fa945...dc8f` to
`44513b7a04260e1e05bb64e1d87c2fc8702f763e63d2e6fd8a92ea3d79cae3c8`, 0 CR.

GREEN before the commit, by node id (the new test, the round-5 limits test, the committed-packet
sweep test and the opening test), then the packet file:

```
4 passed in 46.75s
49 passed in 272.16s (0:04:32)
```

The gate file is run at the commit itself (its on-disk check compares the packet with HEAD), and
those lines are recorded in the next section.

## Round-6 review fix IN46R6-02 -- GREEN at its commit

Run at 1332fdb906, the IN46R6-02 commit, the gate file, the line-length regression test, then the
packet file:

```
63 passed in 70.03s (0:01:10)
8 passed in 11.08s
49 passed in 256.42s (0:04:16)
```

## Round-6 review fix IN46R6-01 -- the ruling-claim sweep's limits are stated in the packet

As ruled in R46-17 ("State the limits only"): `RULING_CLAIM_RE` is unchanged. A new statement,
`CLAIM_SWEEP_LIMITS`, is rendered as its own line after `NUMBER_SWEEP_LIMITS`, before the first
section. It names the forms round six measured the sweep passing: a noun (decision, choice,
approval, sign-off), developers in the plural, a soft hyphen or a modifier-letter apostrophe inside
a word, a semicolon between the developer and the verb, and a verb outside its list. It holds 0
decimal digits and 0 non-ASCII characters; in memory, the number, ruling and claim sweeps give `[]`
on it, and `test_the_committed_packet_passes_every_sweep` passes on the re-rendered packet.

New test `test_the_packet_states_the_claim_sweep_limits`, the shape of the round-5 limits test:
the statement is a line before the first section of the committed and the rendered packet, holds
each of the nine `CLAIM_LIMIT_WORDS` and no decimal digit; without the line, a problem. Load-bearing
leg, in memory: with `CLAIM_SWEEP_LIMITS` set to `PACKET_OPENING`, the packet without the line
passes; after `monkeypatch.undo()`, the problem is back.

RED, the new test by node id, with the statement defined and not yet rendered:

```
tests\test_v6_closing_packet.py:251: in test_the_packet_states_the_claim_sweep_limits
    assert _claim_limits_problems(committed) == []
E   assert ['the ruling-...irst section'] == []
1 failed in 0.79s
```

The packet was re-rendered after staging (stage, `write_packet()`, commit): two lines added (the
statement and a blank line), sha256 `44513b7a...e3c8` to
`417407f1458ed5f0f97f142a6c16af8827e3dfa104b7d640bbbdc232a5b3b44e`, 0 CR.

GREEN before the commit, by node id (the two new limit tests, the round-5 limits test, the
committed-packet sweep test and the opening test), then the packet file:

```
5 passed in 45.79s
50 passed in 265.75s (0:04:25)
```

The gate file is run at the commit itself, and those lines are recorded in the round-6 fix record.

## Round-7 review fix WR46R7-01 -- the number sweep's limits state each width in words

As ruled in R46-18 ("Reword both, then round 8 (Recommended)"): text only, no matching code.
`ID_SHAPES`, `HEADING_SHAPES` and `unmeasured_number_problems` are byte-unchanged.
`NUMBER_SWEEP_LIMITS` keeps its round-5 sentence. Its second sentence is reworded:

- each width is in words, as the regex has it ("one or two digits", "one or more digits", "two or
  three digits"), not one letter per digit;
- this phase's review id shape is stated as measured over the `46-REVIEW*.md` finding headings
  (two capitals, two digits, a capital, a digit, a hyphen and two digits; round one without the
  capital and digit between);
- the optional capital before the closing digits of the finding shape is stated;
- the heading shapes are stated (a phase range, a call number, an item id);
- both lists are said to be "among others", shapes observed, not a complete list.

The statement holds 0 decimal digits and 0 non-ASCII characters. In memory the number, ruling,
claim and assessment sweeps give `[]` on it.

The Phase 46 pin `ID_SHAPE_WORDS` (in `tests/test_v6_closing_packet.py`) is changed before K to
the new phrases, and joined by `HEADING_SHAPE_WORDS` and `LIMIT_SCOPE_WORDS`. The test
`test_the_number_sweep_limits_name_every_id_shape` now also checks each stated width against its
regex: per `ID_SHAPES` and `HEADING_SHAPES` entry, tokens at the stated widths are removed whole by
that regex and pass the sweep, and tokens just past them are reported (`ID_SHAPE_WIDTHS`,
`HEADING_WIDTHS`, `_width_problems`). Load-bearing legs, in memory through the `monkeypatch`
fixture parameter: the statement cut to its round-5 sentence reports all seventeen phrases missing;
the Phase regex widened by one digit reports the width past the statement, narrowed to one digit
reports the stated width not skipped; after each `monkeypatch.undo()`, none.

RED, the new test by node id, with the round-6 statement:

```
tests\test_v6_closing_packet.py:288: in test_the_number_sweep_limits_name_every_id_shape
    assert _unstated_shapes(p.NUMBER_SWEEP_LIMITS) == []
E   AssertionError: assert ['ending in a... digits', ...] == []
1 failed in 0.75s
```

RED of the width assertion, in memory, by the scratch plugin `fix-r7\plug\r7fix_widen.py`
(writes no file), which widens or narrows the Phase regex before the test runs:

```
tests\test_v6_closing_packet.py:290: in test_the_number_sweep_limits_name_every_id_shape
E   AssertionError: assert ['width past ...d: Phase 123'] == []
1 failed in 4.00s
tests\test_v6_closing_packet.py:290: in test_the_number_sweep_limits_name_every_id_shape
E   AssertionError: assert ['stated widt...ed: Phase 12'] == []
1 failed in 3.40s
```

The packet was re-rendered after staging (stage, `write_packet()`, commit): one line changed,
sha256 `417407f1...b44e` to
`f9c6483a2dde0e981dc43514046bea02a8d0341a5f11d75a44a1712d3e2847d5`, 0 CR.

GREEN before the commit, by node id (the changed test, the two other limit tests, the
committed-packet sweep test and the sweep load-bearing test), then the packet file:

```
5 passed in 54.02s
50 passed in 304.31s (0:05:04)
```

## Round-7 review fix WR46R7-02 -- the ruling-claim sweep's limits cover the measured classes

As ruled in R46-18 ("Reword both, then round 8 (Recommended)"): text only, no matching code.
`RULING_CLAIM_RE` is byte-unchanged. `CLAIM_SWEEP_LIMITS` is reworded to say it lists what the
sweep misses "among others", and adds the classes round seven measured passing, described
abstractly, with no example claim sentence:

- a claim whose subject is not the word developer (the second person, the owner, the user);
- a long gap between the developer and the verb, or between a passive verb and by;
- a verb placed before the developer without by;
- a full stop as well as a semicolon between the developer and the verb;
- any other look-alike or invisible character inside a word, beside the soft hyphen and the
  modifier-letter apostrophe.

The statement holds 0 decimal digits and 0 non-ASCII characters. In memory the number, ruling,
claim and assessment sweeps give `[]` on it.

The Phase 46 pin `CLAIM_LIMIT_WORDS` gains eight phrases. The test
`test_the_packet_states_the_claim_sweep_limits` now also checks the statement against the sweep:
one planted claim per stated class (`CLAIM_LIMIT_FORMS`, in the test file only, never in the
packet, non-ASCII written as escapes), each of which `RULING_CLAIM_RE` passes while the plain
control is caught (`_caught_limit_forms`). Load-bearing leg, in memory through the `monkeypatch`
fixture parameter: `RULING_CLAIM_RE` set to a pattern matching any word character reports every
class; after `monkeypatch.undo()`, none.

RED, the changed test by node id, with the round-6 statement. It was measured before two
byte-only edits of the test file: five literal non-ASCII characters the Edit tool wrote were
rewritten as escapes, and one tuple entry was wrapped in parentheses for ruff (ISC004). Line
numbers after line 336 moved by two:

```
tests\test_v6_closing_packet.py:375: in test_the_packet_states_the_claim_sweep_limits
E   AssertionError: does not catch, among others:
1 failed in 9.70s
```

RED of the stated-class assertion, in memory, by the scratch plugin `fix-r7\plug\r7fix_claim.py`
(writes no file), which widens `RULING_CLAIM_RE` to a second-person subject before the test runs:

```
tests\test_v6_closing_packet.py:380: in test_the_packet_states_the_claim_sweep_limits
E   AssertionError: assert ['second person'] == []
1 failed in 9.40s
```

The packet was re-rendered after staging (stage, `write_packet()`, commit): one line changed,
sha256 `f9c6483a...47d5` to
`7320cc513731a6c06a9d36f0462ceb89fda585eda7efc7596fee2264d0f817c2`, 0 CR.

GREEN before the commit, by node id (the two limit tests of this round, the round-5 limits test,
the committed-packet sweep test and the sweep load-bearing test), then the packet file:

```
5 passed in 64.04s (0:01:04)
50 passed in 322.76s (0:05:22)
```

## Round-7 review fix IN46R7-01 -- the binding test's reach from K on is stated

As ruled in R46-19 ("State both as limits"): a docstring statement in `_bound_plant` only, no
code change. From K on the plant hides a shadowing lifecycle module (the T-1-28 case), so the
binding test then proves `_bound_problem`'s logic only; packet values come from K's tree, bound
by `test_k_values_are_bound_to_ks_own_tree`. No check is added, so there is no RED.

GREEN before the commit, the packet file:

```
50 passed in 331.67s (0:05:31)
```

## Round-7 review fix IN46R7-02 -- the gate file's reach from K on is stated

As ruled in R46-19 ("State both as limits"): a docstring statement in `_bound_plant` only, no
code change. The plant covers the lifecycle file only; from K on, an uncommitted edit of
`tests/v6_closing_gate.py` still turns the binding test red until it is committed (it fails
closed). IN46R5-02's closure by measurement holds for the four src modules row F edits, not
for the gate file. No check is added, so there is no RED.

GREEN before the commit, the packet file:

```
50 passed in 325.86s (0:05:25)
```

## Round-8 review fix WR46R8-01 -- the full-stop and look-alike clauses state only what is missed

As ruled in R46-20 ("Fix, light round 9 (Recommended)"): `CLAIM_SWEEP_LIMITS` qualifies two
clauses. The full-stop clause now names only a full stop followed by a space or a line end (a full
stop followed by a word character is spanned by `_SENTENCE_GAP`). The look-alike clause now names
only a character inside the word developer or its possessive, inside the verb, or inside ruling or
by. `RULING_CLAIM_RE` and `_SENTENCE_GAP` are byte-unchanged. The `CLAIM_LIMIT_WORDS` pin (a Phase
46 pin) follows. `CLAIM_LIMIT_FORMS` gains three missed forms (a full stop then a line end; a
look-alike inside ruling; one inside by). `CLAIM_CAUGHT_FORMS` holds the caught controls, each
asserted caught: `The developer.Accepted as built.`, a Cyrillic e inside "service", and a soft
hyphen inside "service". In-memory legs: the sweep with `|\.(?=\w)` removed from its gap reports
the full-stop control only; a sweep that catches nothing reports all three; after each
`monkeypatch.undo()`, none.

RED, the changed test by node id, with the round-7 statement:

```
tests\test_v6_closing_packet.py:398: in test_the_packet_states_the_claim_sweep_limits
    assert words in p.CLAIM_SWEEP_LIMITS, words
E   AssertionError: a semicolon, or a full stop followed by a space or a line end, between the developer and
1 failed in 8.69s
```

The packet was re-rendered after staging (stage, `write_packet()`, commit): one line changed,
sha256 `7320cc51...17c2` to
`5806d698486e33873fb5a84b0ce44ea94827cebf9195db831ad5a02f2b2d83eb`, 0 CR. The changed line holds
0 digits and 0 non-ASCII characters.

GREEN before the commit, by node id (the claim limits test, the number limits test, the id-shape
width test, the committed-packet sweep test and the sweep load-bearing test), then the packet
file:

```
5 passed in 60.92s (0:01:00)
50 passed in 280.38s (0:04:40)
```

## Round-8 review fix IN46R8-01 -- a token past each letter class, case and lower bound

As ruled in R46-21 ("Fix all three"): `ID_SHAPE_WIDTHS` gains one "outside" token past each
stated letter class, case and lower bound: `AB12-XY3` (the finding shape's optional capital),
`A-12` (two to eight capitals), `X12-34` (D or R), `T-1-2Z` (an optional small letter),
`phase 12` (Phase) and `ABCDEF1` (a lower-case hex token). Each is reported by the sweep today.
`ID_SHAPES` is byte-unchanged. In-memory legs (`WIDENINGS`, through the `monkeypatch` fixture
parameter, no on-disk disarm) apply the five widenings review round 8 measured green, plus the
lower bound widened to one capital; each turns `_width_problems()` red with exactly its token
(the lower bound also with `stated width not skipped: T-12-345a`), and after each
`monkeypatch.undo()`, nothing is reported. No packet text changed.

RED, the changed test by node id, in memory, by the scratch plug-in `fix-r8\plug\r8fix_tokens.py`
(writes no file), which drops the six new tokens from `ID_SHAPE_WIDTHS` before the test runs, so
that the new widening legs meet the round-7 token set:

```
tests\test_v6_closing_packet.py:328: in test_the_number_sweep_limits_name_every_id_shape
E   AssertionError: \b[A-Z]{2}[0-9]{2}[A-Z0-9]*(?:-[A-Z]{2})?-[A-Z]{0,2}[0-9]{1,2}\b
1 failed in 11.37s
```

GREEN before the commit, by node id (the id-shape width test and the number limits test), then
the packet file:

```
2 passed in 34.22s
50 passed in 296.85s (0:04:56)
```

## Round-8 review fix IN46R8-02 -- the review-id clause holds for any round number

As ruled in R46-21 ("Fix all three"), by the reword the brief prefers: `NUMBER_SWEEP_LIMITS`
states this phase's review ids as "two capitals, two digits, optionally a capital and one or more
digits, a hyphen and two digits", as the finding shape's run of capitals and digits has it, so
that the clause stays true from round ten on. `ID_SHAPES` is byte-unchanged. The
`LIMIT_SCOPE_WORDS` pin (a Phase 46 pin) follows, split into two phrases to stay within the line
length, and `CR46R10-01` joins the finding shape's covered tokens. Over the `46-REVIEW*.md` files,
62 distinct `### ID:` finding headings were read, and 0 fall outside the reworded form.

RED, the changed test by node id, with the round-7 statement:

```
tests\test_v6_closing_packet.py:307: in test_the_number_sweep_limits_name_every_id_shape
E   AssertionError: assert ['optionally ... two digits.'] == []
1 failed in 0.87s
```

The packet was re-rendered after staging (stage, `write_packet()`, commit): one line changed,
sha256 `5806d698...83eb` to
`df0901b366c4b9cccc2ef44d3e9aa49bcf2e0bf336ba1942aa969a1517a852a4`, 0 CR. The changed line holds
0 digits and 0 non-ASCII characters.

GREEN before the commit, by node id (the claim limits test, the number limits test, the id-shape
width test, the committed-packet sweep test and the sweep load-bearing test), then the packet
file:

```
5 passed in 74.55s (0:01:14)
50 passed in 299.57s (0:04:59)
```

## Round-8 review fix IN46R8-03 -- the width probe runs no git

As ruled in R46-21 ("Fix all three"): `_width_problems` passes an empty
`p.References(frozenset(), frozenset(), frozenset())` as `known` to each
`p.unmeasured_number_problems` call. No probe line holds a code span, so the result is the same.
No check is added, so there is no RED. Measured in memory by the scratch probe `fix-r8\nogit.py`
(writes no file), which counts calls to `p.references` and to `subprocess.Popen.__init__` during
one `_width_problems()` call: with the round-8 base test file (a copy of HEAD's blob in the
scratchpad), `{'references': 56, 'subprocess': 58}`; with this change,
`{'references': 0, 'subprocess': 0}`. Both returned `[]`.

GREEN before the commit, the id-shape width test by node id, then the packet file:

```
1 passed in 0.69s
50 passed in 275.65s (0:04:35)
```

## 46-07 Task 1 -- ready to freeze

N0 (`git status --porcelain | wc -l`, before any edit): `268`. HEAD at start: `2e78fd1d53`.

(1) Review rounds. `ls $PH/46-REVIEW*.md`:

```
46-REVIEW-FIX-R2.md
46-REVIEW-FIX-R3.md
46-REVIEW-FIX-R4.md
46-REVIEW-FIX-R5.md
46-REVIEW-FIX-R6.md
46-REVIEW-FIX-R7.md
46-REVIEW-FIX-R8.md
46-REVIEW-FIX.md
46-REVIEW-PACKET.md
46-REVIEW-R2.md
46-REVIEW-R3.md
46-REVIEW-R4.md
46-REVIEW-R5.md
46-REVIEW-R6.md
46-REVIEW-R7.md
46-REVIEW-R8.md
46-REVIEW-R9.md
46-REVIEW.md
```

Review rounds: `46-REVIEW.md` and `46-REVIEW-R2.md` .. `46-REVIEW-R9.md` (nine rounds).
`NEWEST=$(ls $PH/46-REVIEW-R*.md | sort -V | tail -1)` names
`.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-R9.md`.

```
$ grep -c '^  critical: ' "$NEWEST"
1
$ grep -cx '  critical: 0' "$NEWEST"
1
```

Critical counts per round (`grep '^  critical: '`): round 1 `2`, R2 `1`, R3 `1`, R4 `1`, R5 to R9 `0`.
Each earlier Critical and its fix commit, from the `46-REVIEW-FIX*.md` tables; every commit is an
ancestor of HEAD (`git rev-list HEAD | grep -c <full sha>` printed `1` for each):

| Critical | Fix file | Fix commit(s) |
|----------|----------|---------------|
| CR46-01 | 46-REVIEW-FIX.md | 88df23502f |
| CR46-02 | 46-REVIEW-FIX.md | b985fb9887 |
| CR46R2-01 | 46-REVIEW-FIX-R2.md | 916f675306, cbb70f7c26 (follow-up) |
| CR46R3-01 | 46-REVIEW-FIX-R3.md | 82f167b841 |
| CR46R4-01 | 46-REVIEW-FIX-R4.md | 075d3f62ac |

(2) Rehearsal,
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py -k "rehears or gate_fails or record_is_the_skeleton or k_and_r"`
(backgrounded), final line:

```
23 passed, 40 deselected in 62.29s (0:01:02)
```

(3) Wave-merge set of 46-VALIDATION.md Sampling Rate, one backgrounded process over the ten
named targets, final line:

```
226 passed in 376.40s (0:06:16)
```

(4) Single-file runs, each backgrounded and alone:

```
tests/test_v6_closing_gate.py: 63 passed in 72.36s (0:01:12)
tests/test_v6_closing_packet.py: 50 passed in 270.05s (0:04:30)
```

Both differed from their estimate rows (`5 passed in 0.41s`, `8 passed in 17.48s`; IN46-01,
IN46R2-06), so the two rows of `tests/suite_estimates.json` were updated, `seconds` and
`summary_line` only: gate `0.41` to `72.36`, packet `17.48` to `270.05`.

Task verify,
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_six_tools.py tests/test_suite_shard_partition.py`,
after the estimate edit, final line:

```
37 passed in 12.86s
```

## 46-07 Task 2 -- phase-gate targeted pass

Per D46-13: no full suite; Phase 45's SHARD-05 record stands. Before each launch
`ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0`.

Standalone first,
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -rfE tests/test_demo0_summary.py`
(backgrounded), final lines:

```
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
2 failed, 42 passed in 1088.92s (0:18:08)
```

Both are the two EMS-HEAD provenance tests and are members of `known_failed_ids` (T-46-66).

Phase-gate pass. File count: 72 (39 `tests/test_run_service_*.py`, 31 `tests/test_demo0_*.py`,
`tests/test_v6_closing_gate.py`, `tests/test_v6_closing_packet.py`). One backgrounded process,
one attempt (the output file grew from launch; no relaunch), exact command:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -rfE tests/test_run_service_*.py tests/test_demo0_*.py tests/test_v6_closing_gate.py tests/test_v6_closing_packet.py > $SP/46-phase-gate.txt 2>&1
```

Failed lines and pytest's own final summary line, verbatim:

```
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
4 failed, 2567 passed in 5875.87s (1:37:55)
```

No `tests/test_v6_closing_*.py` node failed. Checker
`./.venv/Scripts/python.exe "$SP/46_phase_gate_check.py" "$SP/46-phase-gate.txt"` (reads
`known_failed_ids` from `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` with `json.loads`;
exit 0 only when both lists are empty and a pytest final line is present), output, exit 0:

```
UNEXPECTED []
ERRORS []
```

Checker negative controls, in the scratchpad: a planted unknown `FAILED` and `ERROR` printed both
ids and exited 1; a file with no final summary line printed `NO_FINAL_LINE` and exited 1.

T-46-64:

```
$ git diff --quiet 068b5237e1 HEAD -- .planning/suite-runtime; echo EXIT=$?
EXIT=0
$ git status --porcelain -- .planning/suite-runtime
```

The second command printed nothing. Process count after the run: `0`.

## 46-08 Task 1 -- the gate is reached and not performed

**Freeze commit K:** 06438fc02185ee76e77ce4476b0fd15030d7c3d7

N0 (`git status --porcelain | wc -l`, recorded first): `268`. K is `git rev-parse HEAD` at the
start of this task.

Step 2, each command and its output verbatim (`$PH` and `$REC` as defined in 46-08-PLAN.md):

```
$ git ls-files --error-unmatch $PH/46-07-SUMMARY.md; echo EXIT=$?
.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-07-SUMMARY.md
EXIT=0
$ git diff --quiet -- src tests ':(exclude)tests/demo3_run_request_draft.py' $PH/46-REVIEW-PACKET.md $REC; echo EXIT=$?
EXIT=0
$ git status --porcelain -- tests/demo3_run_request_draft.py
 M tests/demo3_run_request_draft.py
```

S13:

```
$ sha256sum CLAUDE.md
0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2 *CLAUDE.md
$ git status --porcelain -- CLAUDE.md tests/demo3_run_request_draft.py
 M CLAUDE.md
 M tests/demo3_run_request_draft.py
$ git diff --quiet ba327723bc HEAD -- CLAUDE.md; echo EXIT=$?
EXIT=0
```

Step 3, launched in the background after `ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0`,
output redirected to `$SP/46-08-step3.txt`, with this section's freeze line already on disk:

```
$ ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py tests/test_v6_closing_packet.py tests/test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged tests/test_demo3_run_request_endpoints.py::test_the_transport_digest_is_bound
```

pytest's own final line, verbatim:

```
115 passed in 337.00s (0:05:37)
```

Process count after the run: `0`.

Step 4, this task's verify command and its output (exit 0):

```
$ ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import v6_closing_gate as g; t = g.CHECKPOINT_PATH.read_bytes().decode('utf-8'); led = g.LEDGER_PATH.read_bytes().decode('utf-8'); row = (g.record_problems(t), g.checkpoint_state(t), t == g.render_checkpoint_skeleton(), len(g.gate_problems(t)), g.freeze_commit(led) is not None); print(row); raise SystemExit(0 if row == ([], 'NOT_PERFORMED', True, 13, True) else 1)"
([], 'NOT_PERFORMED', True, 13, True)
```

`g.freeze_commit(led)` printed `06438fc02185ee76e77ce4476b0fd15030d7c3d7`, equal to K.

Step 5, tracking:

```
$ T=$(git log -1 --format=%H -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md)
T=06438fc02185ee76e77ce4476b0fd15030d7c3d7
$ git rev-list --count "$K..$T"
0
```

Step 6, the asks printed from code:

```
$ ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import v6_closing_gate as g, test_v6_closing_gate as t; print(g.ASK_CALLS, g.CONDITIONAL_ITEMS, t.QUESTIONS_DIGEST)"
(('NEXT', 'NEXT_NONE', 'ACCEPT'), ('DEBT_CR45_W2', 'DEBT_T45_62', 'DEBT_T43_63', 'DEBT_T43_64'), ('DEBT_CR43_07', 'DEBT_T44_119', 'DEBT_T44_120', 'DEBT_T44_118'), ('DEBT_T44_136', 'DEBT_ALL')) {'ACCEPT_WHY': ('ACCEPT', 'Do not accept')} df1f70d67d8d9b74561d2b930837ca7769959ad8826e21d89494c0cba8aeb68b
```

The record is the unruled skeleton. The checkpoint has not been performed. This section records
no answer, and no ruling.
