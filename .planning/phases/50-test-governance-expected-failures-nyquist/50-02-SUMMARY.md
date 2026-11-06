---
phase: 50-test-governance-expected-failures-nyquist
plan: 02
subsystem: test-governance
tags: [HXF-02, D50-03, R50-06, checkpoint]
requires: [50-01]
provides: [fix-or-keep question packet, record renderer and check]
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-CHECKPOINT-XF-PACKET.md
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-CHECKPOINT-XF-CHECK.py.txt
status: complete -- Task 1 by the executor; Task 2 performed by the developer, recorded by the orchestrator
---

# Phase 50 Plan 02: the fix-or-keep checkpoint

Status: COMPLETE. The Task 1 executor wrote this summary and the Task 1 sections. The orchestrator
replaced the Task 2 section after the developer's answers, and that section quotes only the
committed record. This summary rules on nothing.

## Baseline

- `P0` = `bb3f40f161`; `N0` = 268; 0 venv python processes at start.
- S1: `hayes_verify.__file__` = `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- S7: `sha256sum CLAUDE.md` = `0555b210...3ee2`; both developer files ` M`, never staged.

## Task 1 -- R50-06 measurement, packet and check

Commit: `82a1206d86` `docs(50-02): the fix-or-keep question packet and its record check (D50-03,
R50-06)`; `git show --name-status --format= HEAD` lists exactly the two `A` lines.

R50-06 measurement: a scratch pytest plugin (`p50_02_default_probe`, in the session scratchpad)
rebound, in memory only, `union_problems.__defaults__` and `EXPECTED_FAILED_IDS` in the tool
functions' globals. Seven background runs of `tests/test_suite_shard_six_tools.py`, one at a time:

| Run | Final summary line | FAILED |
|---|---|---|
| baseline | `26 passed in 13.15s` | none |
| drop cert | `12 failed, 14 passed in 8.13s` | the 12 below |
| drop reflog | `12 failed, 14 passed in 9.03s` | the 12 below |
| drop fence | `12 failed, 14 passed in 8.16s` | the 12 below |
| drop s13 | `12 failed, 14 passed in 9.77s` | the 12 below |
| drop prov | `12 failed, 14 passed in 14.97s` | the 12 below |
| drop all five | `12 failed, 14 passed in 12.97s` | the 12 below |

The 12 (all in `tests/test_suite_shard_six_tools.py`, identical in all six drop runs, sorted
lists sha256 `c92345df405f6037...`): `test_a_skipped_id_is_collected_in_its_shard_and_partitioned`,
`test_measure_record_phase_flag_defaults_to_40`,
`test_the_demo0_provenance_ids_rule_is_load_bearing`,
`test_the_measure_record_command_builds_a_canonical_record_from_the_outputs`,
`test_the_measure_record_command_refuses_a_bad_date_commit_order_or_pass_number`,
`test_the_measure_record_command_refuses_a_bad_union_and_holds_the_manifest_at_the_ceiling`,
`test_the_measure_record_command_refuses_a_prior_record_forged_in_one_limb`,
`test_the_measure_record_command_refuses_a_prior_record_that_does_not_recheck`,
`test_the_measure_record_command_refuses_shard_counts_that_miss_the_collect_only_count`,
`test_the_union_check_command_prints_problems_and_exits_one`,
`test_union_check_and_measure_record_read_a_non_utf8_byte_in_a_traceback_line`,
`test_union_check_refuses_a_skipped_id_outside_the_known_set`. No ERROR line in any file.

Packet: `## Call 1` holds four cluster questions (XF cert, XF reflog, XF fence, XF S13), `## Call
2` holds XF prov, and the R50-06 question (XF list, three options) is asked only if a fix option
is selected. Each cluster cause is quoted verbatim from `50-XF-DIAGNOSIS.md` with its line range
(13/13 fragments verified by script). The S13 question states the measured build, 333.37 s
against the 180 s bound (margin -153.37 s), and the `absent` rule. Agent recommendations, each
with its basis stated: Keep for cert, reflog and prov; none for fence and S13; "Re-point to the
historical 13" for XF list.

Check: `--self-test` prints `SELF-TEST 9/9`, exit 0. `--packet` prints `PROBLEMS 0`. A rehearsal
`--render` into the scratchpad printed `PROBLEMS 0`. Record mode with no record prints `PROBLEM
record missing: 50-CHECKPOINT-XF.md`, as expected before Task 2.

Post-commit: porcelain 268; `git diff --quiet P0 HEAD -- src schemas tests scripts` EXIT=0; the
working-tree diff of the tool and the six_tools test EXIT=0; S7 holds.

## Task 2 -- the developer's fix-or-keep ruling (orchestrator section)

Performed 2026-11-06 in the main session: the orchestrator's own AskUserQuestion, with the packet's
questions pasted unchanged. Call 1 held four questions (XF cert, XF reflog, XF fence, XF S13); call
2 held XF prov. No subagent asked or answered. The record `50-CHECKPOINT-XF.md` was rendered by
`--render` from `$SP/50-02/p50-02-answers.json` and committed alone at `f36c7e50d6`. The check
with no argument prints `PROBLEMS 0`, and `--self-test` prints `SELF-TEST 9/9`.

Status line: `PERFORMED`. Selected (verbatim):
- XF cert: "Keep as expected (Recommended)"
- XF reflog: "Keep as expected (Recommended)"
- XF fence: "Keep as expected"
- XF S13: "Keep as expected"
- XF prov: "Keep as expected (Recommended)"

No cluster's fix option was selected, so the R50-06 question was not asked (record: `Not asked: no
cluster's fix option was selected.`). All 13 ids stay expected. Per R50-06's option text, the new
D50-04 constant equals `EXPECTED_FAILED_IDS` in order, and nothing moves.

After the commit: porcelain 268 (269 with this SUMMARY uncommitted); `git diff --quiet bb3f40f161
HEAD -- src schemas tests scripts` EXIT=0.

## Re-plan

The HXF fix plans, the D50-04 constant, EMS record #2 (D50-14), the R50-07 run, the D50-15 gate
and the D50-13 Nyquist pass are planned in the re-plan from the Task 2 record.

## Deviations

- Scratch outputs live in `$SP/50-02/` (a subdirectory), as the dispatch prompt directed.
- Git Bash start-up crash (exit 5, "add_item") hit four consecutive commands while drafting;
  nothing ran; relaunched.
- The renderer counts a typed "Other" answer as answered for the status line (a record with all
  five questions answered, one typed, reads `PERFORMED`); the typed cluster still carries `Neither
  fix nor keep: re-asked in the re-plan.` Flagged for the orchestrator's review.
