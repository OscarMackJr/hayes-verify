---
phase: 73-gates-amendment-owner-approval-wording-append-go-no-go
plan: 01
subsystem: governance gates (RGATE-01..03, RAMD-01)
tags: [v6.7, gates, amendment, rehearsal, in-memory]
requires:
  - 72 (amended package, consumption record, suite result)
  - R73-P1, R73-P2 (53244072b8)
provides:
  - 73-GATE-PACKET.md (D73-04)
  - bound RGATE-01..03 question/option/description texts and the derived AMENDMENT_TEMPLATE
  - rgate_sitting_problems, rules T1, W1-W3, K1, Y1, S1-S5 with in-memory legs
  - claude_appended_problems / adopted_suffix (RAMD-01 prefix+suffix pin), rehearsed in memory
affects:
  - 73-02 (asks, records, appends using these constants and helpers)
tech-stack:
  added: []
  patterns: [derive-proposed-text-from-draft-bytes, in-memory load-bearing legs via RGATE_RULES setitem]
key-files:
  created:
    - .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-GATE-PACKET.md
  modified:
    - tests/test_v67_gate_records.py
    - tests/test_v67_run_package.py
decisions:
  - "None ruled here. Every choice below is an agent pick or an orchestrator agent pick (not a ruling)."
metrics:
  completed: 2026-12-06
  tasks: 3
  commits: 4
---

# Phase 73 Plan 01: Gate packet, bound RGATE texts and in-memory rehearsal Summary

The gate packet is committed alone. The exact RGATE-01..03 question, option and description texts are bound into
`tests/test_v67_gate_records.py`. The proposed appended text is derived at import from the draft's bytes: 2362 bytes,
sha256 `4b47f9f5...fdfb4c`, with two `<gate date>` tokens. Every RGATE rule and the RAMD-01 prefix+suffix pin
were rehearsed over in-memory answered forms of every branch. Nothing was asked, no record path exists, and CLAUDE.md
is byte-unchanged.

## Commits

| Id | Commit | Files |
|----|--------|-------|
| C73-PACKET | `194b1b421f35630c1a6445063fa57e749f3cd5b2` | `A .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-GATE-PACKET.md` |
| C73-BIND | `fd372780beb399b82f60e5457486ed29ec57d944` | `M tests/test_v67_gate_records.py` |
| C73-PIN | `7bfdee0dc19a964ced394b876200fa8e56f31150` | `M tests/test_v67_run_package.py` |
| C73-01-SUM | this commit | `A .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-01-SUMMARY.md` |

Each commit was audited with `git show --name-status --format= HEAD` and lists exactly the one file shown.
PLAN_BASE `42edffda3a8aefece84d5b0d56c12934c7f2c180`, PORC0 266. The porcelain count was 266 after every commit.

## The bound RGATE-01 question (exact, as 73-02 asks it)

```text
Owner approval (RGATE-01), asked again under the v6.6 close ruling C8. The amended run package in docs/v67_run_package/ drafts the one run against https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7 under the 2.0.3 profile and its 21 controls: a run request, the RSA-V67-RISKMVP-42AA362C authorization draft with its window unset, the two ! commands, a CLAUDE.md amendment drafted and not adopted, and a walkthrough. Since your v6.6 approval (bc00f8ef1a) it gained the C8 fixes, a refusal of any fetch or run start once a consumption record exists, and that record, written at the first run start. What changed, the suite result and the carried debt are in .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-GATE-PACKET.md at commit 194b1b421f35630c1a6445063fa57e749f3cd5b2. As owner of the target repository, do you approve the amended package for the one run in milestone v6.7? Approval applies nothing by itself: the amendment wording and the go/no-go are asked next, each separately. Options are agent-prepared.
```

A scratch check (`73-01-textcheck.py`) compared every bound constant with the plan's § The exact texts. All three
questions, all three option lines, all six descriptions, `OWNER_SLOT_TEMPLATE` and the derived template matched
(`BAD 0`). The test source is ASCII; `§` is written as `\u00a7`.

## What was built

- **Task 1 (C73-PACKET).** `73-GATE-PACKET.md` has a front paragraph and four sections:
  - 1: changes since `bc00f8ef1a`, with commits, and the five `docs/v67_run_package/` files (bytes and sha256 from
    `read_bytes()`);
  - 2: suite result lines quoted from `72-COMPARE.md` and `72-VERIFICATION.md`; the CONTEXT figures (11 reds,
    3 renames, 9701 passed) match the file;
  - 3: carried items, each with its ruling id and commit;
  - 4: the derived template, indented four spaces.

  Verify output: `CR 0 H4 1 TOKENS 2`, CHECKPOINT count 0, `claude_exit=0`, porcelain 266.
- **Task 2 (C73-BIND).**
  - The texts above. `AMENDMENT_TEMPLATE = derive_amendment_template(DRAFT_PATH.read_bytes())`. It fails closed with
    ValueError when any of its three anchors is missing or doubled.
  - New helpers: `bind_gate_date`, `bind_owner_slot`, `asked_wording_question`, `render_wording_block`,
    `wording_block`, `wording_line_value`, `claude_pin_problems` (K1) and `rgate_sitting_problems`.
  - New rules: T1 (replaces G10 for v6.7 records), W1-W3, K1, Y1 and S1-S5, each called through `RGATE_RULES[...]`.
  - Every existing test name and CASES id is kept. `RGATE-0N:selection_unoffered` now expects `T1`.
  - Result: `77 passed in 0.40s`, exit 0, RED grep `11`.
  - The consumption sweep ran right after C73-BIND: `sweep_exit=0`, `20 passed in 9.30s`.
  - Greps: needle 0, `<C73-PACKET>` 0, `Rehearsal text` 0, `Approve the run package` 0, the 11-name def grep 11.
  - `ruff check` and `ruff format --check` both exit 0.
- **Task 3 (C73-PIN).**
  - New in `tests/test_v67_run_package.py`: `claude_appended_problems(blob, suffix)`, `adopted_suffix(record_text)`,
    `_assert_planted_appends_refused`, `test_the_appended_claude_md_pin_refuses_every_plant_in_memory` and
    `test_the_appended_claude_md_pin_is_load_bearing`.
  - The D71-03 whole-file pin and its leg are untouched and still green.

## Test runs (pytest's own summary lines)

- Gate records after C73-BIND: `77 passed in 0.40s` (exit 0)
- Consumption sweep after C73-BIND: `20 passed in 9.30s` (exit 0)
- Run A (`test_v67_gate_records.py`, `test_v67_run_package.py`, `test_v66_gate_records.py`): `127 passed in 4.52s`
  (exit 0)
- Run B (the CLAUDE.md content readers, the pre-append baseline for 73-02): `364 passed in 309.94s (0:05:09)`
  (exit 0)
- Run C (consumption sweep, credential sweep, line-length regression, shard partition, shard completeness):
  `72 passed in 131.42s (0:02:11)` (exit 0)

## RED leg lines (each printed from a caught AssertionError)

The new rules print these lines (Task 2 run, and again in Run A):

```text
RED T1 AssertionError
RED W1 AssertionError
RED W2 AssertionError
RED W3 AssertionError
RED K1 AssertionError
RED Y1 AssertionError
RED S1 AssertionError
RED S2 AssertionError
RED S3 AssertionError
RED S4 AssertionError
RED S5 AssertionError
RED test_the_appended_claude_md_pin_is_load_bearing AssertionError
```

The existing legs still print RED, each exactly once in Run A: P0, V1, A1-A3, R1-R6, O3 and
`test_the_whole_file_claude_md_pin_is_load_bearing`, plus the other `test_v67_run_package.py` legs.

## Rehearsal (`73-01-rehearse.py`, full record texts, date 2026-12-06)

The script builds full record texts in memory, independently of `_rgate_answered`. Each has the real `# Phase 73 --`
title, a Source paragraph naming C73-PACKET (RGATE-01) and C73-BIND, and an `**Answer type:** ` line. Typed answers
carry Notes `none`. A stand-in append commit is used. The script runs `rgate_sitting_problems`,
`rgate_record_problems` (for the ROUND1 record) and `claude_appended_problems` over every branch, and checks the
fenced asked form:

```text
ASKED_FENCE ok
BRANCH go clean
BRANCH nogo clean
BRANCH do_not_approve clean
BRANCH typed_owner clean
BRANCH do_not_adopt clean
BRANCH edit_round_then_adopt_then_go clean
BRANCH typed_gonogo clean
NEGATIVE_S5 refused
REHEARSAL_OK
```

No record text contains "agent pick". The script wrote no file other than its own output.

## Final checks

- `git diff --quiet 42edffda3a -- CLAUDE.md` exits 0. `HEAD:CLAUDE.md` and the working tree are 8091 bytes, sha256
  `0555b210...d3ee2`.
- No `73-CHECKPOINT-*.md` exists (CHECKPOINT count 0), and `NO_CONSUMPTION_RECORD` printed.
- `hayes_verify` resolves to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- The dispatch check prints `PLANS 27`, then `PROBLEMS 1`. The one problem is 73-02's `D.union` for CLAUDE.md, which
  R73-P2 records as expected.
- The final porcelain count is 266.

## Agent picks (not rulings)

- The record layouts, the four-space-indented wording block and the fenced display of the text in the RGATE-02
  question: agent pick (not a ruling). In the layout the Source paragraph reads "the developer answered on
  YYYY-MM-DD." S5 reads the owner-answer date from that sentence (`ANSWER_DATE_RE`). 73-02 must write it exactly so.
- The option descriptions: agent pick (not a ruling).
- The rule codes W1-W3, Y1, K1, S1-S5 and the test names: agent pick (not a ruling). This includes the extra test
  `test_the_asked_wording_question_fences_the_bound_text` and the helpers `bind_owner_slot`, `wording_line_value`
  and `claude_pin_problems`.
- The one-blank-line separator: agent pick (not a ruling).
- The ROUND file names for free-text-edit rounds: agent pick (not a ruling).
- The rule that a not-exactly-offered RGATE-01 or RGATE-03 answer stops the sitting (fail closed): agent pick (not a
  ruling).
  - At RGATE-01, any selection other than exactly `Approve the amended package` is a stop (S1/S4).
  - At RGATE-03, a typed answer is recorded with `**Run permitted:** no`. Under R1-R3, every selection other than
    exactly `No-go` is still treated as a Go (CR71-WR-02).
- S5 requires exactly two YYYY-MM-DD dates in the adopted block, both equal to the owner-answer date: agent pick (not
  a ruling). An edit that adds a date fails closed.

## Orchestrator agent picks (not rulings)

- Blocker 1: the proposed text is derived at runtime from the draft's bytes. No string constant holds a
  V67_REACH_NEEDLES needle (grep 0, sweep green), and the record name is never split across variables:
  orchestrator agent pick (not a ruling).
- Blocker 2: the `**Answer type:** typed|option` line and rule T1 replace G10 for v6.7 records only.
  `tests/test_v66_gate_records.py` is not edited (its diff against PLAN_BASE is empty): orchestrator agent pick (not
  a ruling).
- W3: the literal "agent pick" never appears in a gate record. It appears only in this SUMMARY, and in-memory as
  the existing G9 `agent_marker` plant: orchestrator agent pick (not a ruling).
- W4: the verify commands used the dispatch-filled literal values, never a shell variable from an earlier call:
  orchestrator agent pick (not a ruling). Two commands (the Task 2 sweep run and one diagnostic) set
  `S=<scratch path>` and used it within that same command only. No value was carried across calls.

## Deviations from Plan

1. **[Verify-command finding, not a code change] The Task 3 `frozen_exit` printed 1.**
   - Cause: `git diff --quiet <PLAN_BASE> -- ... scripts` compares the working tree. The protected worktree carries
     three pre-existing, uncommitted Wave 2D modifications under `scripts/`:
     - `Build-Wave2DPriority2RemainingBacklog.ps1`
     - `Protect-HayesVerifyDefaultBranch.ps1`
     - `build_priority2_remaining_backlog.py`

     All three were already ` M` in the session-start git status. This plan did not touch them.
   - Evidence:
     - The same command without `scripts` exits 0.
     - The committed form, `git diff --quiet 42edffda3a HEAD -- CLAUDE.md .gitignore pyproject.toml
       tests/test_v66_gate_records.py tests/test_demo3_debt_pins.py tests/demo3_run_request_builder.py
       tests/demo3_run_request_draft.py scripts`, exits 0.
     - `git diff --name-only 42edffda3a HEAD` lists only this plan's three files.
   - Not treated as a STOP: no frozen file was edited. The verify command needs `HEAD` (or `--cached`) to be
     meaningful on this worktree.
2. **[Pre-existing, out of scope] `ruff format --check tests/test_v67_run_package.py` exits 1.**
   - The same three hunks appear in the PLAN_BASE bytes of the file, checked on a scratch copy: lines 53-55, the
     `"`\",."` quote style, and one `assert ... == [...], relative` wrap.
   - The C73-PIN additions add no format hunk, and `ruff check` exits 0.
   - Not reformatted, because that would edit lines outside this plan's change.
   - `tests/test_v67_gate_records.py` passes both ruff commands.
3. **[Process] One empty heredoc was invoked by mistake.** It was `python.exe - <<'EOF'` with no body, piped to
   `head -0`, so it executed nothing. No other forbidden command was run. Never run: git clean, reset, stash,
   checkout --, restore, push, merge, rebase or amend; `add -A`; `--basetemp`; the full suite; concurrent pytest;
   network.
4. **[Rule 1, self-caught before commit]**
   - The `Write` tool turned the `\u00a7` escape into a literal `§`. It was re-escaped by bytes, and the source is
     ASCII (0 non-ASCII bytes).
   - `test_the_asked_wording_question_fences_the_bound_text` first used a wrong slice offset (5 instead of 6). The
     test was fixed before C73-BIND; the code under test was not changed.

## Known Stubs

None. `REHEARSAL_APPEND_COMMIT`, `REHEARSAL_BIND_COMMIT` and `REHEARSAL_DATE` are in-memory rehearsal values only.
73-02 binds the real values.

## Note for 73-02

- `rgate_sitting_problems` applies S4 ("a required next record is absent"). Over an in-between state it reports
  S4, by design: for example, after RGATE-02 is adopted and appended but before RGATE-03 is asked.
- The disk-reading test 73-02 adds should apply it only to the completed sitting, or only to records already
  required.

## Run B outcome list (pre-append baseline for 73-02; 364 PASSED, 0 FAILED, 0 ERROR)

Sorted `PASSED`/`FAILED`/`ERROR` node lines from Run B's `-rA` output, `73-01-rB-outcomes.txt`, sha256
`23e2409965ece743a9b7e6c09e6740f6ddd708b36591fcfec770402ab2382bcf`. Per file: phase28_governance 278,
debt_pins 18, run_request 17, run_request_draft 10, run_request_packet 18, run_request_ruling_record 10,
w1_request 13.

```text
PASSED tests/test_demo1a_phase28_governance.py::test_a_commit_after_a_synthetic_close_is_excluded_one_at_or_before_it_is_not
PASSED tests/test_demo1a_phase28_governance.py::test_a_later_scoped_register_edit_inside_the_window_is_reported
PASSED tests/test_demo1a_phase28_governance.py::test_a_phase_twenty_eight_register_edit_is_reported
PASSED tests/test_demo1a_phase28_governance.py::test_a_phase_twenty_eight_register_edit_under_any_subject_is_reported
PASSED tests/test_demo1a_phase28_governance.py::test_an_all_unsupported_run_reports_the_same_status_as_a_run_with_no_results
PASSED tests/test_demo1a_phase28_governance.py::test_commit_order_a_head_not_descending_from_the_prediction_raises
PASSED tests/test_demo1a_phase28_governance.py::test_commit_order_a_transport_path_commit_before_the_prediction_is_reported
PASSED tests/test_demo1a_phase28_governance.py::test_commit_order_at_the_phase_base_only_the_two_widenable_schemas_match
PASSED tests/test_demo1a_phase28_governance.py::test_commit_order_no_transport_path_commit_precedes_the_prediction
PASSED tests/test_demo1a_phase28_governance.py::test_commit_order_the_transport_path_patterns_are_pinned
PASSED tests/test_demo1a_phase28_governance.py::test_commit_order_transport_path_commits_after_the_prediction_are_not_reported
PASSED tests/test_demo1a_phase28_governance.py::test_diagnosis_record_carries_every_required_statement
PASSED tests/test_demo1a_phase28_governance.py::test_diagnosis_record_citation_check_fires_on_a_missing_test
PASSED tests/test_demo1a_phase28_governance.py::test_diagnosis_record_cites_every_required_test
PASSED tests/test_demo1a_phase28_governance.py::test_diagnosis_record_cites_only_tests_that_exist
PASSED tests/test_demo1a_phase28_governance.py::test_exit_code_is_never_stated_without_run_status
PASSED tests/test_demo1a_phase28_governance.py::test_exit_code_rule_fires_on_a_bare_exit_code_paragraph
PASSED tests/test_demo1a_phase28_governance.py::test_no_phase_twenty_eight_commit_touches_the_ems_request_register
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_changed_module_level_import_or_rebinding_is_reported
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[REPO_ROOT]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[_PROTECTED_]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[_PYTEST_BASETEMP]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[_allowlisted_git_env]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[_commit_files_in_throwaway]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[_git_argument_refusal]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[_init_throwaway]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[_protected_root_refusal]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[_protected_roots]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[_throwaway_git]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[test_demo1a_profile_consumption_gate]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name[test_demo1a_readonly_proof]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_a_throwaway_target_that_is_not_a_repository_is_refused
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_each_edited_write_helper_refuses_before_any_write
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_every_allowlisted_pure_test_helper_is_write_free
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_every_phase_twenty_eight_python_change_is_scanned
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_every_phase_twenty_eight_test_file_is_scanned
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_every_r2_pure_test_helper_is_write_free
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_every_r3_pure_test_helper_is_write_free
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_every_write_capable_helper_refuses_this_repository_and_the_ems_root
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[aliased_from_import-from pathlib import Path as P]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[aliased_stdlib_import-import json as j\nj.loads('1')]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[builtins_name-__builtins__["open"]("x", "w")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[frame_globals-(i for i in ()).gi_frame.f_globals]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[function_globals-from hayes_verify import demo1a_git_reader as reader\nreader.walk_blobs.__globals__["subprocess"].run(["git", "commit"])]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[getstatusoutput-x.getstatusoutput("git commit")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[globals_call-globals()["readonly_proof"]]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[inspect_getmodule-import inspect\ninspect.getmodule(x).subprocess]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[non_test_helper_module-import aa4_suite_netblock]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[pytest_importorskip-import pytest\npytest.importorskip("subprocess").run(["git", "commit"])]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[readonly_proof_subprocess_alias-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\nsp = readonly_proof.subprocess\nsp.run(["git", "commit"])]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[readonly_proof_subprocess_getoutput-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\nreadonly_proof.subprocess.getoutput("git commit")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[readonly_proof_subprocess_second_argument-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\nmonkeypatch.setattr(x, readonly_proof.subprocess, "run")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[stdlib_module_passed_around-import json\nhelper(json)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[stdlib_module_submodule-import ast\nast.sys.modules["subprocess"]]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[unlisted_from_import-from typing import cast]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[unlisted_stdlib_import-import zipfile]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route[vars_call-vars(x)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[builtins.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[codecs.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[ctypes.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[fileinput.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[from builtins import anything]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[from codecs import anything]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[from ctypes import anything]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[from fileinput import anything]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[from io import anything]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[from multiprocessing import anything]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[from pty import anything]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[from runpy import anything]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[from sys import anything]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "FileIO")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "Popen")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "__import__")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "call")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "check_call")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "check_output")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "chmod")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "copyfile")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "copytree")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "eval")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "exec")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "fdopen")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "hardlink_to")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "import_module")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "makedirs")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "mkdir")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "mkfifo")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "open")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "popen")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "removedirs")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "rename")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "replace")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "rmdir")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "rmtree")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "run")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "symlink")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "symlink_to")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "system")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "touch")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "truncate")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "unlink")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "write_bytes")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[getattr(x, "write_text")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[import builtins]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[import codecs]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[import ctypes]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[import fileinput]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[import io]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[import multiprocessing]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[import pty]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[import runpy]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[import sys]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[importlib.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[io.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[multiprocessing.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[os.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[pty.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[runpy.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[shutil.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[subprocess.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[sys.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[tempfile.anything(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[x.FileIO(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[x.copyfile(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[x.copytree(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[x.fdopen(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[x.makedirs(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[x.mkfifo(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[x.removedirs(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[x.rmtree(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[x.symlink(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_extra_forbidden_name[x.truncate(1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[cache_fixture-def test_x(cache) -> None:\n    cache.set("../x", 1)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[capsys_fixture-def test_x(capsys) -> None:\n    capsys.readouterr()\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[computed_parametrize_names-@pytest.mark.parametrize(NAMES, [1])\ndef test_x(source) -> None:\n    pass\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[fixture_object_named_in_a_helper-def helper():\n    return request\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[fixture_taking_request-@pytest.fixture\ndef thing(request):\n    return request.node\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[getfixturevalue_attribute-x.getfixturevalue("tmp_path_factory")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[keyword_only_fixture-def test_x(*, anything) -> None:\n    anything.go()\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[parametrize_name_not_pinned-@pytest.mark.parametrize("other", [1])\ndef test_x(other) -> None:\n    pass\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[parametrize_names_a_fixture_object-@pytest.mark.parametrize("request", [1])\ndef test_x(request) -> None:\n    pass\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[pinned_name_not_parametrized-def test_x(source) -> None:\n    pass\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[pluginmanager_rm_rf-def test_x(pytestconfig) -> None:\n    pytestconfig.pluginmanager.get_plugin("tmpdir").rm_rf(EMS_ROOT / "docs")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[pytestconfig_cache_set-def test_x(pytestconfig) -> None:\n    pytestconfig.cache.set(str(EMS_ROOT / "p"), 1)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[request_config_cache_set-def test_x(request) -> None:\n    request.config.cache.set("../../src/hayes_verify/planted", 1)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[splat_parameters-def test_x(*args, **kwargs) -> None:\n    pass\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[tmp_path_factory-def test_x(tmp_path_factory) -> None:\n    tmp_path_factory.mktemp("x")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[tmpdir_fixture-def test_x(tmpdir) -> None:\n    tmpdir.remove()\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route[unlisted_fixture-def test_x(anything) -> None:\n    anything.go()\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[dunder_import-__import__("subprocess")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[from_subprocess_import_run-from subprocess import run]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[import_os-import os]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[import_shutil-import shutil]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[import_subprocess-import subprocess]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[mkdir-(EMS_ROOT / "d").mkdir()]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[open-open(EMS_ROOT / "x", "w")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[rename-p.rename(EMS_ROOT / "y")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[replace-p.replace(EMS_ROOT / "y")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[subprocess_run_attr-x.subprocess.run(["git", "commit"])]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[unlink-(EMS_ROOT / "x").unlink()]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[write_bytes-(EMS_ROOT / "x").write_bytes(b"y")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape[write_text-(EMS_ROOT / "x").write_text("y")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[commit_helper_aliased-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\nhelper = _commit_files_in_throwaway\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[commit_helper_at_ems_root-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\ndef f(tmp_path):\n    _commit_files_in_throwaway(EMS_ROOT, {}, tmp_path=tmp_path, message="m")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[commit_helper_at_repo_root_via_a_name-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\ndef f(tmp_path):\n    repo = REPO_ROOT / "x"\n    _commit_files_in_throwaway(repo, {}, tmp_path=tmp_path, message="m")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[commit_helper_foreign_tmp_path-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\ndef f(repo):\n    _commit_files_in_throwaway(repo, {}, tmp_path=EMS_ROOT.parent, message="m")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[commit_helper_missing_tmp_path-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\ndef f(repo):\n    _commit_files_in_throwaway(repo, {}, message="m")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[commit_helper_splatted_arguments-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\ndef f(tmp_path):\n    _commit_files_in_throwaway(**arguments)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[entrypoint_main-from hayes_verify import demo1a_run_entrypoint as entrypoint\nentrypoint.main(["--run-root", str(EMS_ROOT / "x")])]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[getattr_computed_name-getattr(p, name)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[getattr_write_text-getattr(p, "write_text")("y")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[init_helper_escaping_name-from test_demo1a_profile_consumption_gate import _init_throwaway\ndef f(tmp_path):\n    _init_throwaway(tmp_path, "../escape")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[init_helper_foreign_tmp_path-from test_demo1a_profile_consumption_gate import _init_throwaway\ndef f():\n    _init_throwaway(EMS_ROOT.parent, "ems")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[io_fileio-io.FileIO(EMS_ROOT / "x", "w")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[local_helper_foreign_tmp_path-def g(tmp_path):\n    return tmp_path\n\n\ndef f():\n    g(EMS_ROOT)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[path_class_replace-Path.replace(p, EMS_ROOT / "y")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[refusal_probe_outside_raises-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n    _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[refusal_probe_without_monkeypatch-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n    with pytest.raises(AssertionError):\n        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[replace_keyword-p.replace(target=EMS_ROOT / "y")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[subscript_callee-helpers["x"](EMS_ROOT)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[sys_modules_subprocess-sys.modules["subprocess"].run(["git", "commit"])]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[test_module_alias_bare-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\nalias = readonly_proof]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[test_module_alias_call-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\nreadonly_proof._throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[tmp_path_defaulted-def f(tmp_path=EMS_ROOT):\n    return tmp_path\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[tmp_path_rebound-def f(tmp_path):\n    tmp_path = EMS_ROOT\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[unlisted_hayes_module-from hayes_verify import demo1a_evidence_writer as writer]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[unlisted_hayes_name-from hayes_verify.demo1a_run_entrypoint import run_assessment]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[unlisted_probe_name-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_some_other_probe(monkeypatch, tmp_path):\n    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n    with pytest.raises(AssertionError):\n        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape[unlisted_test_helper-from test_demo1a_readonly_proof import _build_throwaway_history]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[builtin_delattr-from pathlib import Path\ndelattr(Path, "resolve")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[builtin_setattr-from pathlib import Path\nsetattr(Path, "resolve", f)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[chdir-def test_x(monkeypatch):\n    monkeypatch.chdir(EMS_ROOT)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[foreign_probe_init_with_other_arguments-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\nfrom test_demo1a_profile_consumption_gate import _init_throwaway\ndef test_no_write_the_helpers_refuse_a_protected_root_under_a_foreign_tmp_path(monkeypatch: pytest.MonkeyPatch) -> None:\n    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n    with pytest.raises(AssertionError):\n        _init_throwaway(EMS_ROOT, "planted")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[foreign_probe_with_a_string_setattr-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\nfrom test_demo1a_profile_consumption_gate import _init_throwaway\ndef test_no_write_the_helpers_refuse_a_protected_root_under_a_foreign_tmp_path(monkeypatch: pytest.MonkeyPatch) -> None:\n    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n    monkeypatch.setattr("test_demo1a_readonly_proof._PROTECTED_EMS_ROOT", EMS_ROOT)\n    with pytest.raises(AssertionError):\n        _init_throwaway(EMS_ROOT, "planted")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[monkeypatch_aliased-def test_x(monkeypatch):\n    patcher = monkeypatch\n    patcher.setattr("test_demo1a_readonly_proof._PROTECTED_EMS_ROOT", 1)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[monkeypatch_context-import pytest\ndef test_x():\n    with pytest.MonkeyPatch.context() as patcher:\n        patcher.setattr("test_demo1a_readonly_proof.REPO_ROOT", 1)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[monkeypatch_method_referenced-def test_x(monkeypatch):\n    patch = monkeypatch.setattr\n    patch("m.x", 1)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[object_setattr_of_a_constant-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_x(monkeypatch):\n    monkeypatch.setattr(readonly_proof, "_PROTECTED_EMS_ROOT", EMS_ROOT)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[probe_with_a_keyword-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_x(monkeypatch):\n    monkeypatch.setattr(readonly_proof.subprocess, "run", stub, raising=False)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[second_patcher-import pytest\ndef test_x():\n    patcher = pytest.MonkeyPatch()\n    patcher.setattr("test_demo1a_readonly_proof._PROTECTED_EMS_ROOT", 1)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[setenv-def test_x(monkeypatch):\n    monkeypatch.setenv("GIT_DIR", "x")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[setitem-def test_x(monkeypatch):\n    monkeypatch.setitem(d, "k", 1)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[string_delattr-def test_x(monkeypatch):\n    monkeypatch.delattr("test_demo1a_readonly_proof.REPO_ROOT")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[string_setattr_of_the_refusal-def test_x(monkeypatch):\n    monkeypatch.setattr("test_demo1a_readonly_proof._protected_root_refusal", f)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal[string_setattr_through_the_gate_module-def test_x(monkeypatch):\n    monkeypatch.setattr(\n        "test_demo1a_profile_consumption_gate._protected_root_refusal", f\n    )\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route[aliased_path_replace-from pathlib import Path as P\nP.replace(p, EMS_ROOT / "y")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route[bound_method_alias-w = (EMS_ROOT / "x").write_text\nw("y")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route[logging_file_handler-import logging\nlogging.FileHandler(EMS_ROOT / "x.log")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route[map_over_path_write_text-from pathlib import Path\nlist(map(Path.write_text, [EMS_ROOT / "x"], ["y"]))]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route[open_alias-opener = open\nopener(EMS_ROOT / "x", "w")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route[path_class_attribute-from pathlib import Path\nPath.cwd()]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route[replace_through_type-type(p).replace(p, EMS_ROOT / "y")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route[replace_with_a_splat-p.replace(EMS_ROOT / "y", *())]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route[sqlite3_connect-import sqlite3\nsqlite3.connect(str(EMS_ROOT / "x.db"))]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route[zipfile_writer-import zipfile\nzipfile.ZipFile(EMS_ROOT / "x.zip", "w")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe[dot_dot_segment-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef f(tmp_path):\n    _throwaway_git(tmp_path / ".." / "x", "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe[ems_segment-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef f(tmp_path):\n    _throwaway_git(tmp_path / "ems", "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe[fresh_repo_root-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\ndef f(tmp_path):\n    here = Path(__file__).resolve()\n    _commit_files_in_throwaway(here, {}, tmp_path=tmp_path, message="m")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe[module_level_root_alias-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\nEMS = EMS_ROOT\n\n\ndef f(tmp_path):\n    _commit_files_in_throwaway(EMS, {}, tmp_path=tmp_path, message="m")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe[parent_climb-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef f(tmp_path):\n    _throwaway_git(tmp_path.parent, "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe[probe_monkeypatch_aliased-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n    patcher = monkeypatch\n    with pytest.raises(AssertionError):\n        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe[probe_patch_restored-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n    monkeypatch.setattr(readonly_proof.subprocess, "run", original)\n    with pytest.raises(AssertionError):\n        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe[probe_patch_under_if-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n    if flag:\n        monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n    with pytest.raises(AssertionError):\n        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe[probe_patched_after_the_call-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n    with pytest.raises(AssertionError):\n        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe[probe_undone_before_the_call-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n    monkeypatch.undo()\n    with pytest.raises(AssertionError):\n        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_tmp_path_routing_shape[class_method-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\nclass H:\n    def go(self, tmp_path):\n        _commit_files_in_throwaway(\n            tmp_path / "ems", {}, tmp_path=tmp_path, message="m"\n        )\n\n\ndef test_x():\n    H().go(EMS_ROOT.parent)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_tmp_path_routing_shape[fixture_named_tmp_path-from test_demo1a_profile_consumption_gate import _init_throwaway\n@pytest.fixture\ndef tmp_path():\n    return EMS_ROOT.parent\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_tmp_path_routing_shape[fixture_renamed_to_tmp_path-@pytest.fixture(name="tmp_path")\ndef other():\n    return EMS_ROOT.parent\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_tmp_path_routing_shape[lambda_taking_tmp_path-from test_demo1a_profile_consumption_gate import _init_throwaway\ndef test_x():\n    make = lambda tmp_path: _init_throwaway(tmp_path, "ems")\n    make(EMS_ROOT.parent)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_tmp_path_routing_shape[map_over_a_top_level_helper-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\ndef helper(tmp_path):\n    _commit_files_in_throwaway(tmp_path / "ems", {}, tmp_path=tmp_path, message="m")\n\n\ndef test_x():\n    list(map(helper, [EMS_ROOT.parent]))\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_tmp_path_routing_shape[nested_def_commit_helper-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\ndef test_x():\n    def inner(tmp_path):\n        _commit_files_in_throwaway(\n            tmp_path / "ems", {"a": "b"}, tmp_path=tmp_path, message="m"\n        )\n    inner(EMS_ROOT.parent)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_tmp_path_routing_shape[nested_def_throwaway_git-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_x():\n    def inner(tmp_path):\n        _throwaway_git(tmp_path / "ems", "hash-object", "-w", tmp_path=tmp_path)\n    inner(EMS_ROOT.parent)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_tmp_path_routing_shape[parametrize_overrides_the_fixture-from test_demo1a_profile_consumption_gate import _init_throwaway\n@pytest.mark.parametrize("tmp_path", [EMS_ROOT.parent])\ndef test_x(tmp_path):\n    _init_throwaway(tmp_path, "ems")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_tmp_path_routing_shape[partial_of_a_top_level_helper-from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\ndef helper(tmp_path):\n    _commit_files_in_throwaway(tmp_path / "ems", {}, tmp_path=tmp_path, message="m")\n\n\ndef test_x():\n    bound = functools.partial(helper, EMS_ROOT.parent)\n    bound()\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_each_plain_string_replace[chained_str_replace-text.replace("a", "b").replace("c", "d")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_each_plain_string_replace[str_call_replace-str(x).replace("a", "b")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_each_plain_string_replace[str_replace_with_a_count-text.replace("a", "b", 1)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_each_plain_string_replace[type_identity-type(x) is int]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_each_sanctioned_indirect_use[entrypoint_exit_ok-from hayes_verify import demo1a_run_entrypoint as entrypoint\ncode = entrypoint.EXIT_OK]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_each_sanctioned_indirect_use[getattr_constant_read-getattr(func, "id", None)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_each_sanctioned_indirect_use[hasattr_on_a_module_alias-from hayes_verify import demo1a_applicability_resolution as r\nhasattr(r, "x")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_each_sanctioned_indirect_use[helpers_in_tmp_path-from test_demo1a_profile_consumption_gate import _init_throwaway\nfrom test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\ndef f(tmp_path):\n    repo = _init_throwaway(tmp_path, "throwaway")\n    _commit_files_in_throwaway(repo, {}, tmp_path=tmp_path, message="m")\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_each_sanctioned_indirect_use[sanctioned_refusal_probe-import test_demo1a_readonly_proof as readonly_proof\nfrom test_demo1a_readonly_proof import _throwaway_git\ndef test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n    with pytest.raises(AssertionError, match="x"):\n        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_the_in_memory_leg_mechanism[applicability_refusal-r.applicability_refusal(entry, document=mutated, target_classification=None)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_the_in_memory_leg_mechanism[deepcopy-copy.deepcopy(document)]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_the_in_memory_leg_mechanism[read_bytes-(EMS_ROOT / "x").read_bytes()]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_scan_passes_the_in_memory_leg_mechanism[str_replace-text.replace("a", "b")]
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_closure_follows_module_level_assignments
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_closure_follows_same_module_helpers
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_edited_write_helper_check_fires_on_a_late_missing_or_extra_write
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_git_argument_refusal_refuses_each_redirecting_variable
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_hayes_allowlist_admits_no_writer
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_helpers_refuse_a_protected_root_under_a_foreign_tmp_path
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_history_derived_surface_fires_on_an_undeclared_edit
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_runtime_refusals_recompute_their_roots_at_call_time
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_scanned_files_import_only_allowlisted_modules
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_scanned_surface_makes_only_the_pinned_patch
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_scanned_surface_requests_only_the_pinned_fixtures
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_throwaway_helper_refuses_a_git_file_target
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_throwaway_helper_refuses_each_redirecting_git_argument
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_throwaway_helper_refuses_the_ems_root
PASSED tests/test_demo1a_phase28_governance.py::test_no_write_the_write_capable_helpers_route_every_git_call_through_throwaway_git
PASSED tests/test_demo1a_phase28_governance.py::test_phase_twenty_eight_close_commit_is_an_ancestor_of_head
PASSED tests/test_demo1a_phase28_governance.py::test_phase_twenty_eight_membership_by_sha_reads_no_subject
PASSED tests/test_demo1a_phase28_governance.py::test_phase_twenty_eight_membership_is_by_range_and_fail_closed
PASSED tests/test_demo1a_phase28_governance.py::test_phase_twenty_eight_window_bounded_at_close_drops_nothing_inside_the_phase
PASSED tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_phase26_golden_package
PASSED tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin
PASSED tests/test_demo1a_phase28_governance.py::test_prediction_commit_adds_exactly_the_two_prediction_files
PASSED tests/test_demo1a_phase28_governance.py::test_prediction_digest_is_the_pre_registered_value
PASSED tests/test_demo1a_phase28_governance.py::test_prediction_edit_then_revert_is_reported
PASSED tests/test_demo1a_phase28_governance.py::test_prediction_files_are_never_touched_after_the_prediction_commit
PASSED tests/test_demo1a_phase28_governance.py::test_prediction_files_are_unchanged_since_the_prediction_commit
PASSED tests/test_demo1a_phase28_governance.py::test_prediction_position_check_fires_on_a_wrong_position
PASSED tests/test_demo1a_phase28_governance.py::test_prediction_refusal_position_check_profile_path_and_target_are_pinned
PASSED tests/test_demo1a_phase28_governance.py::test_the_golden_binding_check_fires_on_another_pin_profile_or_control_set
PASSED tests/test_demo1a_phase28_governance.py::test_the_phase26_golden_package_binds_the_predictions_pin_and_profile
PASSED tests/test_demo3_debt_pins.py::test_a_changed_shipped_record_is_reported[changed_blob]
PASSED tests/test_demo3_debt_pins.py::test_a_changed_shipped_record_is_reported[extra_path]
PASSED tests/test_demo3_debt_pins.py::test_a_changed_shipped_record_is_reported[removed_path]
PASSED tests/test_demo3_debt_pins.py::test_a_moved_recorded_figure_is_reported[collected]
PASSED tests/test_demo3_debt_pins.py::test_a_moved_recorded_figure_is_reported[seconds]
PASSED tests/test_demo3_debt_pins.py::test_a_moved_recorded_figure_is_reported[unsharded_collected]
PASSED tests/test_demo3_debt_pins.py::test_the_cited_scope_amendment_section_is_pinned
PASSED tests/test_demo3_debt_pins.py::test_the_manifest_recorded_figures_equal_the_base_blob
PASSED tests/test_demo3_debt_pins.py::test_the_milestone_audit_is_tracked_and_unchanged
PASSED tests/test_demo3_debt_pins.py::test_the_reader_the_bound_record_and_the_goldens_are_unchanged_since_base
PASSED tests/test_demo3_debt_pins.py::test_the_section_pin_refuses_an_edit[heading_duplicated]
PASSED tests/test_demo3_debt_pins.py::test_the_section_pin_refuses_an_edit[heading_removed]
PASSED tests/test_demo3_debt_pins.py::test_the_section_pin_refuses_an_edit[one_byte]
PASSED tests/test_demo3_debt_pins.py::test_the_section_pin_refuses_an_edit[text_appended_without_a_heading]
PASSED tests/test_demo3_debt_pins.py::test_the_section_pin_survives_an_appended_section
PASSED tests/test_demo3_debt_pins.py::test_the_shipped_records_of_phases_33_to_38_are_unchanged
PASSED tests/test_demo3_debt_pins.py::test_the_single_file_commits_changed_one_path_each
PASSED tests/test_demo3_debt_pins.py::test_the_uat_record_is_tracked_and_unchanged
PASSED tests/test_demo3_run_request.py::test_every_object_level_rejects_an_undeclared_key
PASSED tests/test_demo3_run_request.py::test_no_bare_word_and_no_hayes_ems_value
PASSED tests/test_demo3_run_request.py::test_request_digests_equal_committed_files
PASSED tests/test_demo3_run_request.py::test_the_builder_refuses_disagreeing_sources
PASSED tests/test_demo3_run_request.py::test_the_committed_request_equals_the_builder_output
PASSED tests/test_demo3_run_request.py::test_the_committed_view_is_the_renderers_output
PASSED tests/test_demo3_run_request.py::test_the_counts_are_read_from_the_three_source_records
PASSED tests/test_demo3_run_request.py::test_the_enumeration_is_inside_the_request_record
PASSED tests/test_demo3_run_request.py::test_the_four_supplied_artifact_classes_are_listed_with_their_limitation
PASSED tests/test_demo3_run_request.py::test_the_request_builder_imports_no_network_capable_module
PASSED tests/test_demo3_run_request.py::test_the_request_caps_are_pinned_by_measured_values
PASSED tests/test_demo3_run_request.py::test_the_request_holds_no_words_of_approval
PASSED tests/test_demo3_run_request.py::test_the_request_schema_is_closed_and_tightly_constrained
PASSED tests/test_demo3_run_request.py::test_the_request_states_that_no_run_is_authorized
PASSED tests/test_demo3_run_request.py::test_the_request_validates_against_its_closed_schema
PASSED tests/test_demo3_run_request.py::test_the_target_proposal_is_copied_from_committed_records
PASSED tests/test_demo3_run_request.py::test_the_two_candidate_runs_have_the_same_fields
PASSED tests/test_demo3_run_request_draft.py::test_binding_substitutes_only_bound_slots
PASSED tests/test_demo3_run_request_draft.py::test_claude_md_is_unedited_in_place
PASSED tests/test_demo3_run_request_draft.py::test_the_carried_over_clauses_occur_in_the_v41_amendment
PASSED tests/test_demo3_run_request_draft.py::test_the_committed_draft_equals_the_renderers_output
PASSED tests/test_demo3_run_request_draft.py::test_the_draft_amendment_is_marked_not_adopted_and_authorizes_no_run
PASSED tests/test_demo3_run_request_draft.py::test_the_draft_amendment_is_not_applied_to_claude_md
PASSED tests/test_demo3_run_request_draft.py::test_the_draft_holds_no_words_of_approval
PASSED tests/test_demo3_run_request_draft.py::test_the_draft_module_imports_no_network_capable_module
PASSED tests/test_demo3_run_request_draft.py::test_the_draft_names_the_target_endpoints_classes_and_the_count
PASSED tests/test_demo3_run_request_draft.py::test_the_draft_passes_the_wording_sweeps
PASSED tests/test_demo3_run_request_packet.py::test_a_changed_source_changes_the_quote
PASSED tests/test_demo3_run_request_packet.py::test_each_quote_equals_an_independent_slice_of_its_source
PASSED tests/test_demo3_run_request_packet.py::test_every_quote_block_in_the_packet_equals_its_source
PASSED tests/test_demo3_run_request_packet.py::test_every_quote_marker_occurs_exactly_once_in_its_source
PASSED tests/test_demo3_run_request_packet.py::test_review_packet_carries_no_agent_conclusion
PASSED tests/test_demo3_run_request_packet.py::test_review_packet_is_the_renderers_output
PASSED tests/test_demo3_run_request_packet.py::test_the_carried_warnings_are_listed_by_id_only
PASSED tests/test_demo3_run_request_packet.py::test_the_exactly_once_requirement_is_load_bearing
PASSED tests/test_demo3_run_request_packet.py::test_the_packet_carries_the_phase_37_figures_unchanged
PASSED tests/test_demo3_run_request_packet.py::test_the_packet_discloses_the_scope_option_shape_and_the_carried_warning_count
PASSED tests/test_demo3_run_request_packet.py::test_the_packet_embeds_the_draft_unchanged_and_marked_not_adopted
PASSED tests/test_demo3_run_request_packet.py::test_the_packet_lists_what_is_already_ruled
PASSED tests/test_demo3_run_request_packet.py::test_the_packet_passes_the_wording_sweeps
PASSED tests/test_demo3_run_request_packet.py::test_the_packet_shows_both_runs_with_the_same_rows
PASSED tests/test_demo3_run_request_packet.py::test_the_packet_shows_the_questions_exactly_as_they_will_be_asked
PASSED tests/test_demo3_run_request_packet.py::test_the_packet_states_that_it_rules_on_nothing_and_authorizes_no_run
PASSED tests/test_demo3_run_request_packet.py::test_the_quote_table_covers_the_weaknesses_and_the_carried_items
PASSED tests/test_demo3_run_request_packet.py::test_the_weakness_section_holds_only_quotes
PASSED tests/test_demo3_run_request_ruling_record.py::test_each_history_limb_of_the_binding_check_is_load_bearing[parents, not exactly one-_plant_two_parents-if len(parents) != 1:-if False:]
PASSED tests/test_demo3_run_request_ruling_record.py::test_each_history_limb_of_the_binding_check_is_load_bearing[the ruling commit did not change the checkpoint record-_plant_checkpoint_untouched-if g.CHECKPOINT_RELATIVE_PATH not in changed:-if False:]
PASSED tests/test_demo3_run_request_ruling_record.py::test_each_history_limb_of_the_binding_check_is_load_bearing[the ruling commit is not an ancestor of HEAD-_plant_not_an_ancestor-problems.append("the ruling commit is not an ancestor of HEAD")-pass]
PASSED tests/test_demo3_run_request_ruling_record.py::test_run_request_record_binds_to_the_ruling_commit
PASSED tests/test_demo3_run_request_ruling_record.py::test_the_record_authorizes_nothing_and_the_draft_is_not_applied
PASSED tests/test_demo3_run_request_ruling_record.py::test_the_record_cannot_be_built_from_any_commit_before_the_ruling
PASSED tests/test_demo3_run_request_ruling_record.py::test_the_record_is_judged_against_the_checkpoint_at_head
PASSED tests/test_demo3_run_request_ruling_record.py::test_the_record_transcribes_the_checkpoint_at_r_verbatim
PASSED tests/test_demo3_run_request_ruling_record.py::test_the_record_validates_against_its_committed_schema
PASSED tests/test_demo3_run_request_ruling_record.py::test_unruled_items_are_listed_open_and_nothing_is_inferred
PASSED tests/test_demo3_w1_request.py::test_every_object_level_rejects_an_undeclared_key
PASSED tests/test_demo3_w1_request.py::test_no_bare_supported_word
PASSED tests/test_demo3_w1_request.py::test_request_binds_the_pin_and_the_target
PASSED tests/test_demo3_w1_request.py::test_request_digests_equal_committed_files
PASSED tests/test_demo3_w1_request.py::test_request_is_not_transmitted_and_states_no_answer
PASSED tests/test_demo3_w1_request.py::test_request_lists_exactly_the_profile_controls
PASSED tests/test_demo3_w1_request.py::test_the_authority_register_is_byte_stable
PASSED tests/test_demo3_w1_request.py::test_the_committed_request_equals_the_builder_output
PASSED tests/test_demo3_w1_request.py::test_the_committed_view_is_the_renderers_output
PASSED tests/test_demo3_w1_request.py::test_the_request_builder_imports_no_network_capable_module
PASSED tests/test_demo3_w1_request.py::test_the_request_caps_are_pinned_by_measured_values
PASSED tests/test_demo3_w1_request.py::test_the_request_schema_is_closed_and_tightly_constrained
PASSED tests/test_demo3_w1_request.py::test_the_request_validates_against_its_closed_schema
```

## Self-Check: PASSED

- FOUND: .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-GATE-PACKET.md
- FOUND: tests/test_v67_gate_records.py
- FOUND: tests/test_v67_run_package.py
- FOUND: 194b1b421f35630c1a6445063fa57e749f3cd5b2
- FOUND: fd372780beb399b82f60e5457486ed29ec57d944
- FOUND: 7bfdee0dc19a964ced394b876200fa8e56f31150
- CHECKPOINT files: 0
