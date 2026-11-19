# Phase 55 -- RED and GREEN observations

Status: written by Phase 55 executors from tool output, copied verbatim. This ledger rules on nothing;
every ruling of the phase is the developer's and lives in its own record.

## 55-01 Task 1

D55-01 / T-50-98 / KROUTE-01. PLAN_BASE `b0be645bc6f0309add93785e17742d7015838c1f`, N0 268.

Pre-registered figures reproduced at PLAN_BASE: blob `db840b02bed00e42dce4fc5e424cf408165fbc64`
(3942 lines); `--collect-only` 127; floor probe `shard-6 recorded 1735 floor 1732 margin 3`.

RED (in memory, scratch `55-01-red-t5098.py`: the new function's body run with the module's
`namespace_binding_problems` replaced in memory by a stub returning `[]`; nothing written):

```
RED AssertionError: AssertionError('function variant not reported bound twice')
```

GREEN (the function appended after the last line of `tests/test_run_service_store_gates.py`):

```
tests/test_run_service_store_gates.py::test_a_store_side_global_or_nonlocal_namespace_binding_is_reported_bound_more_than_once
1 passed in 0.49s
```

Whole file:

```
128 passed in 37.72s
```

Ruff on the file: `All checks passed!`

## 55-01 Task 2

D55-02 / R53-01 / KGATE-02. Pre-registered figures reproduced at PLAN_BASE: blobs
`eb9a62051bf8a5cbfee2bcb29010fa39acc15ddd` (`scripts/suite_shard_tools.py`, 977 lines) and
`896aafe009a4a616d5d311c70e7135d15c1c9ecd` (`tests/test_suite_shard_six_tools.py`, 1619 lines);
`--collect-only` 42.

RED: the three tests appended to `tests/test_suite_shard_six_tools.py` and run against the
unchanged script (each fails inside its own body; none is an ImportError or collection error):

```
tests\test_suite_shard_six_tools.py:1642: test_union_check_under_expected_v62_passes_the_nine_and_v61_reports_the_four
>       assert TOOLS["main"](argv + ["--expected", "v62"]) == 0, "the nine refused under v62"
message = '__main__.py: error: unrecognized arguments: --expected v62\n'
E       SystemExit: 2

tests\test_suite_shard_six_tools.py:1673: test_measure_record_under_expected_v62_records_the_nine_and_rechecks_pass_two
>       assert TOOLS["main"](_record_argv(plant, out) + flag) == 0, "pass 1 refused under v62"
message = '__main__.py: error: unrecognized arguments: --expected v62\n'
E       SystemExit: 2

tests\test_suite_shard_six_tools.py:1720: test_the_expected_option_defaults_to_v61_and_refuses_other_values
>           assert "invalid choice: 'v63'" in capsys.readouterr().err, argv[0]
E           AssertionError: union-check

3 failed in 0.77s
```

GREEN after the `scripts/suite_shard_tools.py` change (`--expected` with `choices=("v61", "v62")`,
default `v61`, on `union-check` and `measure-record`; `measurement_record(..., expected_failed=None)`):

```
3 passed in 0.69s
```

Whole file `tests/test_suite_shard_six_tools.py`:

```
45 passed in 9.65s
```

`tests/test_suite_shard_completeness.py`, `tests/test_suite_shard_partition.py`,
`tests/test_suite_shard_signed_list.py`, `tests/test_suite_shard_six_measurement.py` as one run:

```
42 passed in 42.97s
```

Ruff on both edited files: `All checks passed!`

## 55-02 Task 1

D55-05 / R55-01 / KCARRY-01 / KROUTE-01. PLAN_BASE `37308948290eba92b1c8a337da53bbf9c2bd1323`, N0 268.

Pre-registered figures reproduced at PLAN_BASE: the carry scan finds 20 ids at `7531fa7bdf`
(V50R3-01 `52-03-SUMMARY.md:51`; R52-01, R52-02 `52-RULINGS-PLAN.md:49`; W52-01, R52-03 `:69`;
R53-01, R53-04 `53-RULINGS-PLAN.md:58`; R53-05, R53-06, R53-07 `:84`; R54-01..R54-10
`54-RULINGS-PLAN.md:36, 51, 66, 80, 92, 104, 122, 138, 159, 173`) and 27 at P0 and at HEAD;
`cr5129_ids_at("63e3e95675")` gives the 41 ids in the planned order; floor probe
`shard-3 recorded 1151 floor 792 margin 359`; `tests/v61_closing_gate.py` blob
`ec4ed8f081e5ab1b7cbbc27ff57247be4eb71b35` at HEAD and at `8e8c6c0773`.

RED (the five tests run against `tests/v62_closing_gate.py` holding the Task 1 tables with
`carried_ids`, `committed_carry_texts`, `carried_at`, `carry_pin_commit`, `cr5129_ids`,
`cr5129_ids_at` and `inventory_problems` as stubs returning empty values, and `REPO_ROOT` copied
as `Path(str(g61.REPO_ROOT))` instead of imported; each fails inside its own body, none is an
ImportError or collection error):

```
>       assert g.carry_pin_commit() == P0_COMMIT
E       AssertionError: assert '' == 'b0be645bc6f0...42d7015838c1f'
>       assert g.carried_ids(texts) == expected
E       AssertionError: assert [] == [('R70-01', '...', 'b.md', 2)]
>       assert g.inventory_problems(planted, g.COVERS) == ["R99-99: carried, covered by no item"]
E       AssertionError: assert [] == ['R99-99: car...d by no item']
>       assert len(derived) == 41 and len(set(derived)) == 41
E       assert (0 == 41)
>           assert getattr(g, name) is getattr(g61, name), name
E           AssertionError: REPO_ROOT
5 failed in 0.36s
```

Disclosure: the first RED run (`5 failed in 0.38s`) failed the first test at its own wrongly
inverted per-item loop (`AssertionError: G_CR5129` / `assert 41 == 1`); the loop was corrected to
"every item but G_CR5129 covers one id" before the run above.

GREEN (the scan, the CR5129 derivation and the inventory rule implemented; run again after the
ruff FURB188 change to `_lines`, which the estimate row records):

```
5 passed in 11.87s
5 passed in 11.98s
```

`tests/test_suite_shard_partition.py` and
`tests/test_suite_shard_six_tools.py::test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line`
after the shard-3 path and the estimate row were added:

```
12 passed in 1.60s
```

Ruff on both new files: `All checks passed!`

## 55-02 Task 2

KGATE-03 / D55-05 / R55-07. Base: the Task 1 commit `baffc86737`.

RED (the five tests appended and run against `tests/v62_closing_gate.py` with the Task 2 tables,
labels, values and descriptions in place, `QUESTIONS` holding an empty string per item,
`ask_payload` returning `[]` and `no_action_problems` still bound to v6.1's (not yet
copy-adapted); each fails inside its own body, none is an ImportError or collection error; the
five Task 1 tests pass):

```
>       assert payload_digest() == PINNED_TEXT_SHA256
E       AssertionError: assert '4d417efac518...1af198cfb7a8a' == '000000000000...0000000000000'
>           assert g.QUESTIONS[item] == g.item_question(item), item
E           AssertionError: R55_01
>       assert all(g.QUESTIONS[item] for item in g.ITEM_IDS)
E       assert False
>       assert g.no_action_problems([], [description], []) == [
E       assert [] == ["description...ds 'request'"]
>       assert [len(call) for call in payloads] == [4] * 10
E       assert [0, 0, 0, 0, 0, 0, ...] == [4, 4, 4, 4, 4, 4, ...]
5 failed, 5 passed in 14.15s
```

GREEN (QUESTIONS built by `item_question`, `ask_payload` and the copy-adapted
`no_action_problems` implemented; `PINNED_TEXT_SHA256` computed once from the module and pasted
as a literal):

```
PINNED_TEXT_SHA256 = 553a878f6c19808a5632c0d0dff4c1936253f738f55632b0c4fb69852ff2bc06
10 passed in 12.06s
```

No title or text tripped a sweep: `(Recommended)`, PREFERENCE_RE, AGENT_CONCLUSION_PATTERN and
`wider_action_hits` give no hit over the 40 headers, titles, questions, labels and descriptions.

`tests/test_lint_line_length_regression.py`: `8 passed in 2.58s`. Floor probe:
`shard-3 recorded 1151 floor 802 margin 349`. Ruff on both files: `All checks passed!`

## 55-03 Task 1

KGATE-03 / SC5 / D55-05. Base: PLAN_BASE `a9e3ae3874`; N0 268.

RED (in memory, `$SCRATCH/55-03-red-t1.py`: the nine new tests run with `gate_problems` replaced
by a stub returning `[]` and `apply_answers` by a stub returning its input, through
`pytest.MonkeyPatch` on the imported module; nothing written to disk; no ImportError). The header
test uses neither stub, so its own RED replaces `_skeleton_header` in memory with v6.1's:

```
FAIL test_checkpoint_state_is_not_performed_until_a_ruling_exists: AssertionError at line 532: assert g.checkpoint_state(answered) == "PERFORMED"
FAIL test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer: AssertionError at line 559: assert g.gate_problems(skeleton) == unasked
FAIL test_a_partial_ruling_closes_only_the_ids_it_names: AssertionError at line 623: assert g.closed_ids(partial) == _covered(answered)
FAIL test_not_ruling_now_closes_nothing: AssertionError at line 656: assert g.selection_kind(form, item) == "NOT_RULING_NOW", item -- R55_01
FAIL test_a_typed_answer_is_recorded_verbatim_and_closes_nothing: AssertionError at line 678: assert g.decoded_notes(typed_form, "R53_04") == typed
FAIL test_apply_answers_refuses_what_it_cannot_store: AssertionError at line 710: assert g.checkpoint_state(ruled) == "PERFORMED"
FAIL test_a_ruled_item_is_never_overwritten_is_load_bearing: Failed at line 177: raise Failed(msg=reason, pytrace=pytrace) -- DID NOT RAISE <class 'v61_closing_gate.AnswerRefusedError'>
FAIL test_every_rehearsed_form_passes_every_record_check: AssertionError at line 789: assert form != skeleton, name -- all-first
STUBBED: 8 failed, 1 passed
HEADER-STUB FAIL test_the_skeleton_header_carries_every_pinned_statement: AssertionError at line 453: assert header.split("\n")[0] == SKELETON_TITLE
```

The same script without stubs: `REAL: 0 failed, 9 passed`.

Pre-registered rehearsal figures (D55-07 / W3), reproduced in memory before any test was run:

```
40 R55_01: not asked NOT_PERFORMED
[0, 0, 0, 32, 28] [80, 80, 0, 8, 11] 78 ['R53_04'] True
```

GREEN: `tests/test_v62_closing_gate.py` whole file, `19 passed in 15.20s`. Ruff on both files:
`All checks passed!`

## 55-03 Task 2

KGATE-03 / SC5 / R55-06. Base: the Task 1 commit `1de38fe5f6`.

RED (in memory, `$SCRATCH/55-03-red-t2.py`, through `pytest.MonkeyPatch` on the imported modules;
nothing written to disk; no ImportError). Leg STUBBED replaces `post_freeze_chain_problems` and
`kept_rulings_problems` by stubs returning `[]` and `committed_checkpoint_text` by one returning
an empty string; leg CLAUDE-PIN-STUB moves `g61.CLAUDE_COMMITTED_SHA256` to 64 zeros, in memory
(the two CLAUDE.md tests read `g61.claude_md_problems`, which no v6.2 stub reaches):

```
STUBBED FAIL test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it: AssertionError at line 850: assert _on_disk_problems() == []
STUBBED FAIL test_the_post_freeze_chain_rule_is_load_bearing: AssertionError at line 967: assert len(g.post_freeze_chain_problems(rows)) == 1, name -- a row between REC and R
CLAUDE-PIN-STUB FAIL test_claude_md_is_unchanged_over_committed_trees: AssertionError at line 888: assert g61.claude_md_problems(g61.OPENING_COMMIT, "HEAD") == []
CLAUDE-PIN-STUB FAIL test_the_claude_md_pin_is_load_bearing: AssertionError at line 907: assert g61.claude_md_problems(opening, "HEAD") == []
```

Before the skeleton commit the on-disk test cannot read HEAD (`CarryScanError ... git show exited
128`, the record is not yet committed); that is not recorded as RED. Its pre-commit rehearsal,
with the reader patched in memory to the written file's bytes, passed.

Skeleton: written by `write_skeleton()` only; 14103 bytes, equal to
`render_checkpoint_skeleton().encode("utf-8")`, sha256
`8fab1661e6a65d72ba374717418103495b738fecbbac1e6774090d24991e54c1`; LF only; non-ASCII
characters only U+2014 (the 40 item headings) and U+00A7 (the `Presented in` lines, `SECTION`
bound from v6.1 by identity, as the v6.1 record has it); no line starts with the carry phrase;
`checkpoint_state` NOT_PERFORMED; `gate_problems` 40 lines.

## 55-04 Task 1

KGATE-01 / Q11. Base: PLAN_BASE `82c4f7ca352897625d25f19dd7cb256c574df113`; N0 268.

Pre-registered figures reproduced before any code was written: blobs
`575c90f0439f03c3107548ac50ff247b6ec79aa9` (`run_service_terminal.py`) and
`25030a9006435b6fc89a2a2de419ba467c04bc07` (`run_service_entry.py`); the four commands print
`14`, `True`, `0,30,31,32,33,34,35,36`, `8`; `hayes_verify.__file__` is this repository's `src`;
last src commit `f63bf1d4c4`.

RED (in memory, `$SCRATCH/55-04-red-t1.py`, through `pytest.MonkeyPatch` on the imported module;
nothing written to disk; no ImportError). Leg STUBBED replaces `code_figure_lines` by a stub
returning `[]`, `code_figure_problems`, `number_problems` and `packet_problems` by stubs returning
`[]`, and `COPY_ADAPTED` by an empty table; leg CHECK-STUB replaces `code_figure_problems` alone:

```
STUBBED FAIL test_the_packet_primitives_are_imported_not_copied: AssertionError at line 178: assert name in p.COPY_ADAPTED, name -- number_problems
STUBBED FAIL test_the_seal_and_exit_figures_equal_the_code_two_ways: AssertionError at line 219: assert len(lines) == 4 --
STUBBED FAIL test_the_code_figure_check_is_load_bearing: AssertionError at line 158: assert len(lines) == 4 and lines[0].startswith("FIG seal_finding_code_count = 14 |") --
STUBBED FAIL test_a_figure_without_a_command_is_a_problem: AssertionError at line 303: assert "fig: line 1: FIG line without a command" in _problems(_with_code(NO_COMMAND_FIG)) --
STUBBED FAIL test_a_number_outside_a_fig_line_is_a_problem: AssertionError at line 310: assert _problems(_with_code(opening + "\n\n" + PROSE_NUMBER)) == [ --
STUBBED FAIL test_each_packet_sweep_is_load_bearing: AssertionError at line 348: assert _problems(text) == expected, flag -- FIG_ARMED
STUBBED: 6 failed, 0 passed
CHECK-STUB FAIL test_the_code_figure_check_is_load_bearing: AssertionError at line 271: assert len(found) == 1 and "seal_finding_code_count" in found[0], found -- []
CHECK-STUB FAIL test_each_packet_sweep_is_load_bearing: AssertionError at line 348: assert _problems(text) == expected, flag -- CODE_FIGURES_ARMED
CHECK-STUB: 2 failed, 4 passed
```

The same script without stubs: `REAL: 0 failed, 6 passed`.

GREEN: `tests/test_v62_closing_packet.py` whole file, `6 passed in 5.12s` (the estimate row's
summary line). Ruff on both files: `All checks passed!`. Manifest and estimate:
`tests/test_suite_shard_partition.py` with the six_tools estimates node `12 passed in 1.51s`;
`tests/test_aa4_suite_offline.py` with `tests/test_aa4_suite_lint.py` `40 passed in 1.03s`.

## 55-04 Task 2

KGATE-01 / KGATE-02 / D55-04 / D55-06 / R55-06. Base: the Task 1 commit `d6efe0e00e`.

RED (in memory, `$SCRATCH/55-04-red-t2.py`, through `pytest.MonkeyPatch` on the imported modules;
nothing written to disk; no ImportError). Before the commit the two new 55 files are not at HEAD,
so both legs serve `blob_at(root, "HEAD", <that path>)` from the written file's bytes, in memory.
Leg STUBBED replaces the three `render_*_section` functions by stubs returning an empty string,
`suite_figure_problems`, `ems_figure_problems`, `run_figure_problems` and `run_record_problems` by
stubs returning `[]`, and the test module's `_load_wrapper` by a stub wrapper whose `check_record`
returns an empty report:

```
STUBBED FAIL test_the_suite_section_renders_each_state_and_fails_closed: AssertionError at line 524: assert pending_section == f"{SUITE}\n\n{p.PENDING_LINE}" --
STUBBED FAIL test_the_suite_figure_judge_is_load_bearing: AssertionError at line 585: assert len(p.suite_figure_problems(pending, measured_json, None)) == 1 --
STUBBED FAIL test_the_ems_section_reads_the_55_record_through_the_51_check: AssertionError at line 630: assert p.render_ems_section("PENDING", data) == pending_text --
STUBBED FAIL test_the_ems_check_wrapper_reports_the_committed_55_record: AssertionError at line 698: assert [line[: len("RECORD 1 ")] for line in report[:2]] == ["RECORD 1 ", "RECORD 2 "] --
STUBBED FAIL test_the_run_record_grammar_accepts_the_template_and_refuses_defects: AssertionError at line 737: assert len(found) == 1, (name, found) -- ('missing shard-4', [])
STUBBED FAIL test_the_run_conditions_section_is_pending_until_the_suite_is_measured: AssertionError at line 748: assert p.render_run_section("PENDING", None) == pending_text --
STUBBED: 6 failed, 0 passed
```

The same script without stubs (HEAD serving only): `REAL: 0 failed, 6 passed`. The Task 1 script
over the grown module: `STUBBED: 6 failed, 0 passed`, `CHECK-STUB: 2 failed, 4 passed`,
`REAL: 0 failed, 6 passed`.

Section statements pinned: of the nine section texts, only the EMS difference statement (an item
id with digits) and the run-conditions pending line (the event ids) are reported by the number
sweep unpinned; `SECTION_PINNED_LINES` holds those two and nothing else.

EMS record skeleton: written by `$SCRATCH/55-04-ems-skeleton.py` (Write tool) from the bytes of the
committed 53 record's one fenced command block, 1168 bytes, LF only, ASCII, two `Not performed.`
lines. The wrapper over it: `RECORD 1 NOT PERFORMED`, `RECORD 2 NOT PERFORMED`, `PROBLEMS 0`,
exit 0; `--self-test`: `SELF-TEST 12/12`; `--require-taken 1`: `PROBLEMS 1`, exit 1.

Ruff on both Python files: `All checks passed!`. The whole test file runs after the commit, since
the wrapper test reads HEAD.

## 55-05 Task 1

KGATE-01 / KROUTE-01 / R55-05. PLAN_BASE `d3c4b2367c14e1c1bf61cee0ea0f18ad97beab3f`; N0 268.

RED (in memory, `$SCRATCH/55-05-red-t1.py`, through `pytest.MonkeyPatch` on the imported module;
nothing written to disk; no ImportError). Leg STUBBED replaces `render_item_section` by a stub
returning an empty string:

```
STUBBED FAIL test_every_item_section_quotes_its_source_and_states_one_outcome_per_id: AssertionError at line 853: assert section_problems(item, _section_of(text, item)) == [], item -- R55_01
STUBBED FAIL test_every_quote_block_equals_its_source: AssertionError at line 911: assert [block.ident for block in blocks] == [ --
STUBBED FAIL test_the_questions_appear_exactly_as_pinned: AssertionError at line 977: assert question_problems(item, _section_of(text, item)) == [], item -- R55_01
STUBBED FAIL test_the_pick_display_is_the_packets_pick_sections_verbatim: AssertionError at line 1016: assert text.split("\n").count(p.SECTION_HEADING_PREFIX + item) == 1, item -- R55_01
STUBBED: 4 failed, 0 passed
```

The same script without the stub: `REAL: 0 failed, 4 passed`. GREEN, the whole file:
`16 passed in 15.48s`.

Quote markers: every start marker is unique in its source. Three sources gained text after the
commit that first holds a start marker, so the slice there differed from HEAD; each was fixed by a
longer or narrower marker in the same source, never by another source: the R52-02 and R53-04
sections end through their own carry line (the next heading was added by a later commit), and each
of NEXT and NEXT_NONE is quoted as its heading line alone (skeleton commit) plus its answered part
from its question line (answer commit), as v6.1's `_gate46` quotes v6.0 gate items.

## 55-05 Task 2

KCARRY-01 / SC1 / SC3 / R55-02 / R55-04. Base: the Task 1 commit `833740fde5`.

RED (in memory, `$SCRATCH/55-05-red-t2.py`, through `pytest.MonkeyPatch` on the imported module;
nothing written to disk; no ImportError). Leg STUBBED replaces `carry_problems` and `sc1_problems`
by stubs returning `[]`; the negative controls fail:

```
STUBBED FAIL test_every_carried_id_is_in_the_packet: AssertionError at line 1069: assert len(p.carry_problems("", texts)) == len(carried) --
STUBBED FAIL test_the_carry_guard_is_load_bearing: AssertionError at line 1099: assert p.carry_problems(removed, texts) == [ --
STUBBED FAIL test_the_v61_modules_differ_from_the_v62_opening_only_as_ruled: AssertionError at line 1130: assert len(found) == 1, found -- []
STUBBED FAIL test_the_sc1_line_rule_is_load_bearing: AssertionError at line 1145: assert len(found) == 1, (name, found) -- ('a third changed line', [])
STUBBED: 4 failed, 0 passed
```

The same script without the stubs: `REAL: 0 failed, 4 passed`. GREEN, the whole file:
`20 passed in 67.36s (0:01:07)`.

Measured in memory over the packet rendered from the records at HEAD: 27 carried ids, each with
one FIG line whose command reads the commit its source cites (seven distinct commits, each
carrying its id); the KCARRY guard `[]`; `sc1_problems` over the real blobs `[]`;
`v61_packet_changed_lines = 690,725`; `gate_item_kinds = finding:14,next_pair:2,pick:24`; no
line of the render starts with the carry phrase. The only sweep finding on the render before this
commit is the number sweep reading the SC1 test node, which is defined at HEAD only once this
commit lands.

## 55-05 Task 3

KGATE-01 / SC1. Base: the Task 2 commit `36bb33eac6`.

Packet written by `$SCRATCH/55-05-write-packet.py` (Write tool) from `render_packet` only, the
inputs built as `dict(head_inputs_without_carry(), carry_texts=committed_carry_texts("HEAD"))`
(WR2-2), encoded first, then a temp file, then replaced: `WRITTEN True 121674 bytes 1721 lines`,
`CR False`, `CARRY-LINE-STARTS 0`, `PACKET-PROBLEMS 0` (every sweep and the suite, EMS and run
judges), `CARRY []`, `SECTIONS 40`.

RED: the whole test file run before the packet is in HEAD (`committed_packet_text` returns empty
text; nothing stubbed); each failure is the test's own AssertionError on the empty committed
text, none an ImportError or the `head_inputs()` no-packet-commit error:

```
FAILED tests/test_v62_closing_packet.py::test_the_pick_display_is_the_packets_pick_sections_verbatim (line 1027: assert committed.startswith(p.PACKET_TITLE + "\n"), AssertionError)
FAILED tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet (line 1070: assert p.carry_problems(text, texts) == [], AssertionError, 27 more items)
FAILED tests/test_v62_closing_packet.py::test_the_packet_opens_as_agent_prepared (line 1232: assert opening_problems(text) == [], AssertionError)
FAILED tests/test_v62_closing_packet.py::test_the_disclosures_are_present (line 1283: assert disclosure_problems(text) == [], AssertionError, 22 more items)
FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs (line 1323: assert text.startswith(p.PACKET_TITLE + "\n"), AssertionError)
FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep (line 1349: assert p.packet_problems(text, inputs=inputs) == [], AssertionError)
6 failed, 18 passed in 23.92s
```

The whole file and `tests/test_v62_closing_gate.py` run after this commit, since every new test
reads the packet at HEAD.

After the packet commit `0c1d11be43`: `tests/test_v62_closing_gate.py` `23 passed in 15.84s`; the
packet test file `1 failed, 23 passed in 94.05s (0:01:34)`. The failure was the new test's own
planted leg, not the packet: `test_the_disclosures_are_present` cut the ceiling statement to its
first sixty characters, which also removed the `--write-manifest` token, so the helper reported
two problems where the leg expected one (`Left contains one more item: "token absent:
'`--write-manifest`'"`). Fixed in the test alone: the leg now drops the statement's last
character, so only the statement check reports. No module, packet or assertion of an earlier
plan changed; the packet's render is unchanged.

## 55-06 Task 1

KGATE-03 / SC5 / R55-06. PLAN_BASE `6f679c6cc0467b7e9c3b526098a7bcd62b8a2733`, N0 268.

RED, in memory: `$SCRATCH/55-06-red-gate-check.py` (Write tool) loads `55-GATE-CHECK.py.txt`
as a module (its `main` does not run), replaces `record_gate_problems`, `chain_problems`,
`later_ruling_problems`, `carry_rule_problems` and `check` with stubs that return no problems,
and runs its self-test. Nothing on disk is stubbed or planted; no ImportError:

```
CASE 1 FAIL skeleton: 0 problems, 40 NOT_ASKED items
CASE 2 FAIL all-first read for real: 0 problems
CASE 3 PASS all-first read as rehearsal: 0 problems
CASE 4 FAIL partial: 0 not asked of 0 problems
CASE 5 FAIL typed: ['STOP typed answer R53_04'], CLOSED 11, 0 not asked, refusals (True, True, True)
CASE 6 PASS chain [E2, REC, R]: 0 problems
CASE 7 FAIL a row between REC and R: 0 problems
CASE 8 FAIL R with two files: 0 problems
CASE 9 FAIL R2 rewrites a ruled body: 0 problems, re-apply refused True
CASE 10 FAIL a merge row: 0 problems
CASE 11 PASS R2 fills only unasked items: 0 problems, 4 applied
CASE 12 FAIL carry rule: 0 before, 0 after adding R99-99
SELF-TEST 3/12
PROBLEMS 0
```

The three cases that pass under the stub are the ones whose expected count is zero; each fails
closed only through a sibling case that expects a positive count over the same rule.

GREEN, the committed script unstubbed: `SELF-TEST 12/12`; `REHEARSE 5/5` (closed 80, 80, 0, 8,
11, record_problems 0 for each form); the default at HEAD prints `STATE NOT_PERFORMED`, 40
`ITEM <item> NOT_ASKED` lines, `CLOSED 0`, `OPEN_AFTER_RULING 0`, 40 `PROBLEM <item>: not asked`
lines, `PROBLEM freeze: no measurement or mismatch record at HEAD`, `PROBLEMS 41`, exit 1;
`--payload 1` gives 4 entries, the first headed `R55-01`. Cases 5, 9 and 11 go through
`apply_objects`, the core of `--apply`: case 5 also proves three refusals (a working record that
differs from HEAD, an item outside its call, a re-answer of a ruled item). `--apply` is never run
against the real record in this plan.

## 55-06 Task 2

KGATE-02 / R55-06. Base: the Task 1 commit `7bbe8284287155b6649dcdce9c614cca51060b6f`.

Battery, each run alone in the background, last line as pytest printed it: B1 `23 passed in
16.24s`; B2 `24 passed in 96.35s (0:01:36)`; B3 `79 passed in 252.42s (0:04:12)`; B4 `173 passed
in 46.64s`; B5 `79 passed in 45.61s`; B6 `951 passed in 371.87s (0:06:11)`. B5 was first launched
before the estimate rows were refreshed (`79 passed in 45.52s`); the run recorded is the one
taken after the refresh.

Estimate rows refreshed by `$SCRATCH/55-06-estimates.py` (Write tool; encode, temp file,
replace): `tests/test_v62_closing_gate.py` 11.98 / `5 passed in 11.98s` to 16.24 / `23 passed
in 16.24s`; `tests/test_v62_closing_packet.py` 5.12 / `6 passed in 5.12s` to 96.35 / `24 passed
in 96.35s`. A JSON comparison with PLAN_BASE prints `TOP-LEVEL CHANGED [] ORDER SAME True` and
`OTHER ENTRIES CHANGED 0`.

Collections: whole tree `8989 tests collected in 11.98s`; shards 57, 1534, 1239, 1498, 1305,
3356; `collect-check` `PROBLEMS 0`. Floor margins 27, 707, 312, 600, 499, 2. Gate check at HEAD
`PROBLEMS 41`, exit 1. All are recorded in `55-PREREGISTRATION.md`.
