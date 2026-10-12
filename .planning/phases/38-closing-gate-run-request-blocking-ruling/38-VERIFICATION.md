---
phase: 38-closing-gate-run-request-blocking-ruling
verified: 2026-10-12T00:00:00Z
status: passed
score: 3/3 success criteria verified; 2/2 requirements (GATE-01, GATE-02) satisfied
re_verification: false
gaps: []
---

# Phase 38: Closing gate -- run request and blocking ruling -- Verification Report

**Phase Goal:** A prepared run-authorization request and a draft Scope amendment name the target, every endpoint and evidence class a live run could reach, and the pre-registered live-reachable count, and state that they authorize no run. A blocking checkpoint then records the developer's own ruling on the request, which is only a decision whether to request a new authorization.
**Status:** passed. Initial verification, not a re-verification.

## Verified by running something (this session)

| Check | Command / result |
|---|---|
| Phase 38 test files, one process | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <nine files>` ended `143 passed in 74.57s`. No failures. Pytest's own summary line was read. 0 pytest processes were running beforehand. |
| R is an ancestor of HEAD | `git rev-list HEAD \| grep -cx d667f67b...` printed 1 |
| R has one parent and one changed path | Parent is `be787d6991`. `--name-status` shows only `M .planning/phases/38-.../38-CHECKPOINT-RUN-REQUEST-GATE.md` |
| Commits between K and R | Exactly one other commit, `be787d6991` ("task 1 ledger -- gate reached, not performed"), touching only `38-RED-OBSERVATIONS.md` |
| Record on disk equals its blob at R | `git show d667f67bda:<record> \| cmp - <record>` is identical. Only one commit (`d667f67bda`) changes the record after the skeleton `1900894a98`. |
| CLAUDE.md unchanged | `git status --porcelain -- CLAUDE.md` is empty. `git diff --quiet 19dcf96036 HEAD -- CLAUDE.md` exits 0. |
| Scope diff | `git diff --quiet 19dcf96036 HEAD -- src pyproject.toml .gitignore CLAUDE.md evidence` exits 0. |
| Files changed since 19dcf96036 | Outside `.planning`, only `docs/demo3/RUN_*` (6 files) and `tests/*` (builders, nine test files, `suite_shards.json`, and a small edit to `tests/demo3_fixture_run_comparison_builder.py`). That edit adds the `not stops` clause, which is CR37-W7's closure in 38-01. |
| Pins | `FIXTURE_RUN_COMPARISON.json` sha256 begins `63c1234309362989051ed1f9`, as required. The diff of the Phase 37 directory and the Phase 27/34/36 checkpoint records against 19dcf96036 is empty. |
| Environment | The ruling record JSON loads. `authorization_status` is `NO_RUN_AUTHORIZED`. The `bound_draft` status is `NOT_APPLIED`. The text says "NOT ADOPTED ... authorizes no run". |

## Success criteria

**SC1 (request and draft name the contents and state no run is authorized): VERIFIED.**
- I read `RUN_AUTHORIZATION_REQUEST.json`.
  - Target: repository, commit `42aa362c...`, labelled "PROPOSAL -- NOT CONFIRMED".
  - Endpoints: List A (host `api.github.com`, GET only, four path names/templates), with source entries in groups. The grouping is labelled "AGENT INTERPRETATION OF D38-10".
  - Evidence classes: six class names with counts, plus the profile digest.
  - Counts: pre-registered `phase_34` and `post_criteria` live_reachable counts, each 0 with 21 reason-coded refusals. Each carries a path and sha256. The observed fixture_evaluable 16 is reported separately from live_reachable.
  - Statements: `no_run`, `gate_scope`, `no_live_entry`.
- Named tests, run and passing:
  - `test_the_request_states_that_no_run_is_authorized`
  - `test_the_request_holds_no_words_of_approval`. It has a planted-sentence control (the CLAUDE.md approval sentence appended must yield exactly 1 problem) and a control against a mismatched CLAUDE.md.
  - `test_the_draft_amendment_is_marked_not_adopted_and_authorizes_no_run`
  - `test_the_draft_holds_no_words_of_approval`
  - `test_the_draft_amendment_is_not_applied_to_claude_md`. It plants every marker, a re-wrapped copy, and the draft id, and also asserts that an unrelated section raises nothing (a negative control).
  - `test_claude_md_is_unedited_in_place`. It plants a bit flip at byte 100, a truncation and CRLF, each of which must be refused, and asserts that append-only growth is accepted.
  - `test_the_allowlist_is_read_from_the_transport_source_text`, `test_a_planted_source_changes_the_reading`, `test_the_transport_digest_is_bound`, `test_list_a_is_pinned_to_the_proposed_repository`, `test_no_source_code_is_dropped`, `test_every_source_code_is_in_exactly_one_pinned_group`, `test_the_request_digests_equal_committed_files`.
- CLAUDE.md is byte-unchanged in git (above).

**SC2 (packet carries Phase 37 figures unchanged, no agent conclusion): VERIFIED.**
- `test_review_packet_is_the_renderers_output` and `test_every_quote_block_in_the_packet_equals_its_source` passed.
- `test_the_packet_carries_the_phase_37_figures_unchanged` compares the four count pairs, `differ_marks` {18, 0} and the control total against the source comparison record. It calls `figure_problems` and then plants drifts. Example: the 16/16 pair planted as 16/17.
- `test_review_packet_carries_no_agent_conclusion` is load-bearing. A planted "This weakness is acceptable." outside a quote block is caught. The same sentence inside a quote block is caught by `packet_quote_problems`. A planted preference and "(Recommended)" are caught.
- Also passing: `test_each_quote_equals_an_independent_slice_of_its_source`, `test_a_changed_source_changes_the_quote`, `test_the_weakness_section_holds_only_quotes`.

**SC3 (ruling verbatim, committed alone, record bound to the ruling commit): VERIFIED structurally from git and by test.**
- R is a single-parent commit that changes one path. The record on disk equals its blob at R. The ruling record was built after R: `RUN_REQUEST_RULING_RECORD.json` carries the checkpoint binding and the 11 asked items (REQUEST, TARGET, SHA, OWNER, SCOPE, W1, and the five CARRIED items). I read the items' structure, not the answers.
- The binding is enforced by `test_the_binding_check_refuses_a_commit_that_is_not_the_ruling_commit` and `test_the_changed_path_comparison_is_load_bearing`. The unperformed and malformed cases are refused by `test_the_ruling_builder_refuses_an_unperformed_checkpoint`, `..._refuses_a_malformed_checkpoint`, `..._refuses_a_malformed_record_state`, and `test_the_unperformed_refusal_is_load_bearing`. Item shapes, free-text mapping and OWNER binding each have a `..._is_load_bearing` test.
- `test_the_ruled_item_is_never_overwritten...` and `test_the_skeleton_writer_refuses_to_overwrite_a_ruling` guard the record against replacement.
- I did not re-rule, question or restate any answer. The checkpoint was genuinely performed (standing fact). Per CLAUDE.md I did not classify it `human_needed`.

## Requirements

| ID | Plans | Verdict | Evidence |
|---|---|---|---|
| GATE-01 | 8 plan mentions | SATISFIED | SC1 and SC2 above. REQUIREMENTS.md line 103 is ticked `[x]` and its traceability row says Complete. |
| GATE-02 | 11 plan mentions | SATISFIED | SC3 above. REQUIREMENTS.md line 106 is ticked and its traceability row says Complete. |

No orphaned requirement: REQUIREMENTS.md maps only these two IDs to Phase 38.

## Must-haves table

| Must-have | Status | Basis |
|---|---|---|
| Request names target, List A, source codes in groups, six classes, both live_reachable counts with digests | VERIFIED | Read JSON, plus passing tests |
| No-run statement and no-approval-word assertions with negative controls | VERIFIED | Tests read and run |
| Draft absent from CLAUDE.md, CLAUDE.md unedited | VERIFIED | Tests plus git diff |
| Packet equals renderer output, fidelity with planted drift, no-conclusion scan load-bearing | VERIFIED | Tests read and run |
| Ruling committed alone and bound, builder refuses unperformed or malformed | VERIFIED | git plus tests |
| No live run, network access, allowlist change, W1 transmission or push | VERIFIED | `src`, `pyproject.toml`, `.gitignore`, `evidence` and CLAUDE.md diff is empty. The record states `NOT_TRANSMITTED` for W1. `test_the_request_builder_imports_no_network_capable_module` and `test_the_endpoint_modules_import_no_network_capable_module` pass. `test_each_file_check_is_load_bearing[NETWORK_IMPORT_REACHED]` passes. |
| Threat-model mitigations name tests that exist | VERIFIED (spot-check) | The `_is_load_bearing`, hygiene, gate, builder and packet tests named above are all in the tree and passed. |

I did not read the 38-CONTEXT D38-01..17 items one by one. I sampled D38-10 (grouping labelled as an interpretation) and found it honored and disclosed.

## Not run, taken from records

- The full suite, shards and DEMO-0 tests were not run. The suite result (11 failed / 6880 passed / 1 skipped, the 11 being the known ids) is taken from `38-SUITE-RUN.md`.
- The pre-commit verify failure, the rulings' provenance fields and the orchestrator's AskUserQuestion exchange are taken from the checkpoint record and 38-10-SUMMARY.
- I did not run `git log 19dcf96036..HEAD` message by message. I checked that the count is 67 and that the changed-file list is only the phase surface.

## Disclosures

1. On-disk disarm-and-restore legs were denied by the runtime's auto-mode classifier in plans 38-02 (one leg), 38-05, 38-06, 38-08 and 38-09. They were replaced by in-memory `..._is_load_bearing` tests (developer instruction 2026-10-11, "leave it as is, keep going"). Review finding CR38-W6 says several of those tests blind a whole predicate rather than one rule. I confirmed the substitute tests exist and pass. I did not confirm that CR38-W6 is closed. It is not.
2. Carried, not fixed: CR38-W2, CR38-W3, CR38-W6, CR38-W8, CR38R2-W1 (= CR38R3-W1), CR38R2-W2's residue if any, CR38R3-W2, CR38R3-W3, and the Info items of all three reviews.
3. CR38R2-C1 (Critical, found in the first fix round's own fix) was closed at 5a0c75f32e before the gate.
4. Orchestrator decisions made without a developer instruction:
   - The 38-01 writer-halt test was corrected to plant the stop alone (d132440435).
   - The OWNER option description was reworded off an authorizing term (f6c99fef04).
   - The packet lists the carried Warnings by id only.
   - CR38-W8 was left unfixed because a fix would force a change to an existing assertion.
   - Free-text choices (adopt with edits, another target or SHA, overrule) were given under Other rather than as labels.
   - List B is shown in three labelled groups as an interpretation of D38-10.
   - The CARRIED_WARNINGS question names seven Warnings because 38-01 closes CR37-W7.
5. One pre-commit verify failure at the gate (`test_the_binding_check_refuses_a_commit_that_is_not_the_ruling_commit`, record written but not yet committed) was shown to the developer, who selected "Commit, then re-run (Recommended)". The test passed after R, and passes now. The plan's step order is the defect.
6. RED-evidence gaps recorded in the ledger: the 38-05 Task 1 disarm whose failing line was never captured, and two fix-round tests whose RED was not observed separately.
7. All three shards measured over 3600 s. The manifest's `seconds` and `collected` figures were not updated. The 11 known failures remain.
8. `38-VALIDATION.md` is still `status: draft` and has not been audited by validate-phase. No `38-SECURITY.md` exists yet (secure-phase not run).
9. `.planning/STATE.md` and `.planning/ROADMAP.md` still show Phase 38 as executing / 9 of 11 at the time of verification. The orchestrator writes the close tracking by hand after this report. REQUIREMENTS.md already shows GATE-01 and GATE-02 ticked and Complete.

## Anti-patterns

I did not run a repository-wide scan. None of the phase's new files were flagged by the passing hygiene and bare-word tests. No debt marker scan was run beyond those tests.

## Gaps

None blocking. The carried Warnings and the open items in Disclosures 1, 2, 7 and 8 are non-blocking and are disclosed.

_Verified: 2026-10-12_
_Verifier: Claude (gsd-verifier)_
