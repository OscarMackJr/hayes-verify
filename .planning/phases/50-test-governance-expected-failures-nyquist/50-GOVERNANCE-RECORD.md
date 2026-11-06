# Phase 50 -- governance record (D50-08 addendum, accept rows, HTST-04 id map)

**Status.** Written by an agent (plan 50-06 Task 3) from the phase's rulings (`50-CONTEXT.md`,
`50-RULINGS-PLAN.md`, `50-RULINGS-EXECUTE.md`) and the 50-01..50-05 SUMMARYs, with each `path:line`
re-read at HEAD after the 50-06 Task 2 commit `0f57cb40f1`. This record rules on nothing. It quotes
the rulings verbatim and states what they rule. It edits no completed phase's file: in particular
`44-SECURITY.md`, `45-04-PLAN.md` and `45-08-PLAN.md` are not edited. It feeds the Phase 51 packet.
Every agent reading in it is labelled "agent reading, not a ruling". Its check is
`50-RECORD-CHECK.py.txt` in this directory. Plan start `P0` is `a48c96d781`; the phase's first commit
`Q0` is `2815128e88` (the commit that added `50-PREREGISTRATION.md`).

## Rulings quoted (verbatim)

Each quote is copied from the bytes of its source line. "(Recommended)" marks the orchestrator's
recommendation; selecting it is the developer's ruling.

- D50-01 (`50-CONTEXT.md:51`): "Phase 50 may list the tool (Recommended)"
- D50-05 (`50-CONTEXT.md:105`): "Fail closed (Recommended)"
- D50-06 (`50-CONTEXT.md:115`): "Widen, accept the rest (Recommended)"
- D50-07 (`50-CONTEXT.md:127`): "Allowlist the seven (Recommended)"
- D50-08 (`50-CONTEXT.md:151`): "Addendum: accept 5, re-point 2 (Recommended)"
- D50-09 (`50-CONTEXT.md:161`): "Additive, exits unchanged (Recommended)"
- D50-10 (`50-CONTEXT.md:176`): "Record as single-use limits (Recommended)"
- D50-11 (`50-CONTEXT.md:181`): "Additive fixes + two renames (Recommended)"
- D50-12 (`50-CONTEXT.md:199`): "Strip all four, text only (Recommended)"
- R50-01 (`50-RULINGS-PLAN.md:23`): "Print only when they differ (Recommended)"
- R50-02 (`50-RULINGS-PLAN.md:34`): "New test, extend recorder; src read is a stop (Recommended)"
- R50-03 (`50-RULINGS-PLAN.md:45`): "Scope both, keep :1826 leg (Recommended)"
- R50-04 (`50-RULINGS-PLAN.md:55`): "Rewrite to match (Recommended)"
- R50-08 (`50-RULINGS-PLAN.md:100`): "Rewrite to match, as R50-04 (Recommended)"

## UR44-07 addendum (D50-08)

D50-08 rules this addendum. It re-dispositions five UR44-07 rows as `accept` and re-points two.
`44-SECURITY.md` is not edited (D50-08), because `tests/v6_closing_packet.py:2348-2365` quotes its
rows. Each row below cites its line in
`.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md` at HEAD; a reader of
that row follows this addendum.

| Row | 44-SECURITY.md line | Phase 50 disposition | Rationale or check |
|-----|---------------------|----------------------|--------------------|
| T-44-54f | `44-SECURITY.md:367` | accept | one-time edit-scope and RED-reason properties of executed plans, which no test can re-check (D50-08) |
| T-44-54g | `44-SECURITY.md:388` | accept | one-time edit-scope and RED-reason properties of executed plans, which no test can re-check (D50-08) |
| T-44-74d | `44-SECURITY.md:368` | accept | one-time edit-scope and RED-reason properties of executed plans, which no test can re-check (D50-08) |
| T-44-74e | `44-SECURITY.md:389` | accept | one-time edit-scope and RED-reason properties of executed plans, which no test can re-check (D50-08) |
| T-44-134 | `44-SECURITY.md:382` | accept | one-time edit-scope and RED-reason properties of executed plans, which no test can re-check (D50-08) |
| T-44-89d | `44-SECURITY.md:372` | mitigate, re-pointed | `tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling` (`tests/test_suite_shard_partition.py:407`) and `tests/test_suite_shard_phase45_measurement.py::test_the_phase_45_ceiling_list_is_truthful` (`tests/test_suite_shard_phase45_measurement.py:140`) |
| T-44-89e | `44-SECURITY.md:393` | mitigate, re-pointed | `tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling` (`tests/test_suite_shard_partition.py:407`) and `tests/test_suite_shard_phase45_measurement.py::test_the_phase_45_ceiling_list_is_truthful` (`tests/test_suite_shard_phase45_measurement.py:140`) |

- **The Phase 45 ceiling checks.** `grep -n "^def test_" tests/test_suite_shard_phase45_measurement.py`
  lists six tests (`:116`, `:140`, `:164`, `:176`, `:216`, `:253`). Of them, only
  `test_the_phase_45_ceiling_list_is_truthful` (`tests/test_suite_shard_phase45_measurement.py:140`)
  asserts the 3600-second ceiling in its body, through `six.CEILING_SECONDS`
  (`tests/test_suite_shard_six_measurement.py:49`, `3600`). Each re-point target is a `def` found
  exactly once under `tests/`, checked by `50-RECORD-CHECK.py.txt`.
- **What each target asserts (agent reading, not a ruling).** The partition test asserts that every
  shard's recorded seconds in the manifest is under 3600 (`ceiling_problems`), with planted
  controls at 3600.0 and 3599.9. It judges the last recorded measurement, not a live run
  (`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:263`). The Phase 45 test asserts that the
  Phase 45 record's `shards_at_or_over_ceiling` list is truthful against each shard's seconds; it
  does not itself require a shard to be under the ceiling. Two other tests in the file reach the
  ceiling only indirectly: `test_planted_phase_45_record_defects_are_reported` through its
  `ceiling_name_dropped` plant (`tests/test_suite_shard_phase45_measurement.py:231-234`), and
  `test_the_phase_45_record_is_canonical_and_holds_six_shards` through `record_problems`'s
  `ceiling_seconds` field (`tests/test_suite_shard_phase45_measurement.py:63`). They are not named
  as re-point targets.
- **UR44-07 parts 1-2, already done.** The SR44-07 re-point and T-44-122's correction are recorded
  in `44-SECURITY.md:97-110`. They are closed by record (D50-08); nothing in Phase 50 re-does them.

## Accept rows (Phase 50)

| Threat | Residual | Disposition | Ruling and rationale |
|--------|----------|-------------|----------------------|
| T-50-20 | a frame field reached through a string held in a variable (QR44-04, the R44-82 class) | accept | D50-06, "Widen, accept the rest (Recommended)": the developer's ruling accepts the variable-held field-string residual. The AST sweep cannot follow a value through a variable. From `50-03-PLAN.md:436`; the widened rules are at `tests/test_run_service_crash_matrix.py:9110-9113` (50-03 SUMMARY ledger row 5) |
| T-50-43 | the transport gate's `from ... import` branches are unproven by its disarm leg (CR45R2-I3) | accept | D50-11 rules a docstring sentence only, not a new leg. The gate's own positive plant (`45-REVIEW-2.md:356-357`) covers those branches. From `50-05-PLAN.md:385`; the sentence is at `tests/test_run_service_retained_gates.py:538-539` |

## HTST-04 id map

The 34 HTST-04 ids of `50-RESEARCH.md:679-688`, then IN41-05. Every HEAD `path:line` was re-read at
`0f57cb40f1`. Commits: 50-03 `33e369cce0`, `bd54f9159b`, `66140ce14d`, `ab55473886`; 50-04
`9d373614b9` (tool), `b36cc8b8e3` (tests), `2c479d6588`, `0f54309502`; 50-05 `7706484edd`,
`fa2be5a67d`, `5dcdd7ff7a`, `20c2e40361`; 50-06 `831d11536d` (docstrings), `0f57cb40f1`
(procedure).

| Id | Ruling | Outcome | Plan, commit | HEAD path:line |
|----|--------|---------|--------------|----------------|
| CR40-09 | D50-09 | fixed: xfail and xpass ids outside the expected set are reported, test `test_union_check_reports_xfail_and_xpass_ids`; the skip half is closed by record (below) | 50-04, `9d373614b9`, `b36cc8b8e3` | `scripts/suite_shard_tools.py:432-435`; `tests/test_suite_shard_six_tools.py:429`; skip half `scripts/suite_shard_tools.py:423-431` |
| CR40R4-08 | D50-09, R50-01 | fixed: a `duplicates N` problem line only when the whole repeats an id, test `test_union_check_prints_a_duplicates_problem_only_when_the_whole_repeats_an_id` | 50-04, `9d373614b9`, `b36cc8b8e3` | `scripts/suite_shard_tools.py:642-644`; `tests/test_suite_shard_six_tools.py:717` |
| CR40R4-15 | D50-09 | code half fixed: `collect-check` reports an empty whole, test `test_collect_check_reports_an_empty_whole`; procedure half recorded: the stated-limits sentence | 50-04, `9d373614b9`, `b36cc8b8e3`; 50-06, `0f57cb40f1` | `scripts/suite_shard_tools.py:628-629`; `tests/test_suite_shard_six_tools.py:737`; `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:288` |
| CR40R5-04 | D50-09 | fixed: `commit_ok` requires type `commit` and drops `GIT_*`, test `test_commit_ok_refuses_an_annotated_tag_and_ignores_git_dir` | 50-04, `9d373614b9`, `b36cc8b8e3` | `scripts/suite_shard_tools.py:678-690`; `tests/test_suite_shard_six_tools.py:1057` |
| CR40R5-06 | D50-09 | fixed: the tool's docstring says "Launches no test run", test `test_the_tool_docstring_says_it_launches_no_test_run` | 50-04, `9d373614b9`, `b36cc8b8e3` | `scripts/suite_shard_tools.py:1`; `tests/test_suite_shard_six_tools.py:242` |
| CR40R7-02 | D50-09 | fixed: the collect-only output is read once, test `test_measure_record_reads_the_collect_only_file_once` | 50-04, `9d373614b9`, `b36cc8b8e3` | `scripts/suite_shard_tools.py:721`; `tests/test_suite_shard_six_tools.py:1354` |
| CR40-20 | D50-09 (tool half), D50-11 (test half) | tool half fixed: a repeated junit stem is refused, test `test_the_junit_helpers_refuse_two_known_files_with_one_stem`; test half fixed: the stray text goes straight to `file_case_counts_from_xml` in `test_merged_junit_seconds_equal_the_sum_of_the_inputs` | 50-04, `9d373614b9`, `b36cc8b8e3` | tool `scripts/suite_shard_tools.py:95-108`; `tests/test_suite_shard_six_tools.py:223`; test half `tests/test_suite_shard_six_tools.py:210` (in `:192`) |
| CR40R4-09 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:266` |
| CR40R4-10 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:269` |
| CR40R4-11 | D50-09 | recorded: procedure stated limit; `CEILING` keeps exit 1 | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:273` |
| CR40R4-12 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:275` |
| CR40R4-13 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:277` |
| CR40R4-14 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:280` |
| CR40R5-03 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:283` |
| CR40R4-17 | D50-09 | recorded: procedure sentence holding `a signed manifest edit` | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:286` |
| CR40-04 | D50-10 | recorded: limit in `gate_plan_problems`'s docstring | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:1271` (function `:1268`) |
| CR40-05 | D50-10 | recorded: limit in `touched_paths`'s docstring | 50-06, `831d11536d` | `tests/test_suite_shard_completeness.py:69` (function `:64`) |
| CR40-06 | D50-10 | recorded: limit in `manifest_change`'s docstring | 50-06, `831d11536d` | `tests/test_suite_shard_completeness.py:209` (function `:206`) |
| CR40-14 | D50-10 | recorded: limit in `record_answer`'s docstring | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:1157` (function `:1140`) |
| CR40-15 | D50-10 | recorded: limit in `preamble_digest`'s docstring (placement: see Agent readings) | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:989` (function `:982`) |
| CR40-16 | D50-10 | recorded: limit in `_valid_date`'s new docstring | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:912` (function `:909`) |
| CR40-17 | D50-10 | recorded: limit in `record_answer`'s docstring: an empty typed answer counts as asked | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:1160` (function `:1140`) |
| CR40-18 | D50-10 | recorded: limit in `record_answer`'s docstring | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:1161` (function `:1140`) |
| CR43-11 | D50-11, R50-02 | fixed: the five undriven exits are driven under a recorder that also sees `values` and `len`, test `test_the_five_undriven_exits_read_no_environment_variable_at_run_time`; no environment read was found | 50-05, `7706484edd`, `20c2e40361` | `tests/test_run_service_command.py:894`; `UNDRIVEN_OUTCOMES` `tests/test_run_service_command.py:245`; recorder `tests/test_run_service_command.py:472-479` |
| R5-IN42-02 | D50-11, R50-03 | fixed: loads and `_bindings_of` resolve in the binding scope, tests `test_a_namespace_name_is_resolved_in_its_binding_scope` and `test_the_namespace_scope_rule_is_load_bearing` | 50-05, `fa2be5a67d` | `tests/test_run_service_store_gates.py:668` (`_resolving_scope`); `tests/test_run_service_store_gates.py:649` (`_bindings_of`); tests `tests/test_run_service_store_gates.py:1915`, `:1929` |
| R5-IN42-03 | D50-11, R50-03 | fixed: one report per name, asserted by the bound-twice leg of `test_a_namespace_name_is_resolved_in_its_binding_scope` | 50-05, `fa2be5a67d` | `tests/test_run_service_store_gates.py:716`; `tests/test_run_service_store_gates.py:1915` |
| CR45R2-I1 | D50-11 | fixed: renamed to `test_replay_of_a_failed_retained_run_keeps_its_bound_cause` (see the rename section) | 50-05, `5dcdd7ff7a` | `tests/test_run_service_retained_recovery.py:296` |
| CR45R2-I3 | D50-11 | fixed in part: the docstring sentence says the `from ... import` branches are unproven; in part closed by record (the existing comment, below); residual accepted as T-50-43 | 50-05, `5dcdd7ff7a` | `tests/test_run_service_retained_gates.py:538-539`; comment `tests/test_run_service_retained_gates.py:540-541` |
| CR40R7-03 | D50-11 | fixed: two plants, the byte in a `FAILED ... -` tail and inside an id, test `test_a_non_utf8_byte_in_a_failed_tail_parses_and_in_an_id_fails_closed` (a pinning test, no RED, as predicted) | 50-04, `b36cc8b8e3` | `tests/test_suite_shard_six_tools.py:1319` |
| CR40-19 | D50-11 | fixed: the nine are pinned by literal `KNOWN_NINE`; the test name is kept (D40-07) | 50-04, `b36cc8b8e3` | `tests/test_suite_shard_six_tools.py:77`; assert `tests/test_suite_shard_six_tools.py:449` in `:445` |
| CR40R8-02 | D50-11 | fixed: the local `eleven` is renamed `expected` | 50-04, `b36cc8b8e3` | `tests/test_suite_shard_six_tools.py:1193` (in `:1181`) |
| UR44-07 | D50-08 | recorded: this record's UR44-07 addendum (five accept, two re-pointed); parts 1-2 closed by record | 50-06, this record's commit | `44-SECURITY.md:97-110`; rows `44-SECURITY.md:367`, `:368`, `:372`, `:382`, `:388`, `:389`, `:393` |
| CR40R7-04 | none (closed by record, `50-CONTEXT.md:240-247`) | closed by record: the review's fix is "None required. Disclose" | none | `40-REVIEW-R7.md:139-150` |
| CR40R5-09 | none (closed by record, `50-CONTEXT.md:240-247`) | closed by record: the review rates the deviation "acceptable" | none | `40-REVIEW-R5.md:325-340` |
| IN41-05 | D50-07 | fixed: the HEAD leg, test `test_every_pinned_file_has_its_opening_blob_at_head` | 50-03, `bd54f9159b` | `tests/test_run_service_pins.py:233` |

## Closed by record

Listed by `50-CONTEXT.md:240-247`; no fork was asked for these. Evidence re-read at HEAD.

- **CR40R7-04:** the review's fix is "None required. Disclose", `40-REVIEW-R7.md:139-150`.
- **CR40R5-09:** the review rates the `RUN_COMMIT` deviation "acceptable", `40-REVIEW-R5.md:325-340`.
- **UR44-07 parts 1-2:** the SR44-07 re-point and T-44-122's correction, `44-SECURITY.md:97-110`
  (D50-08).
- **The GC43B/C/D overlap:** closed in Phase 49 under D49-08, `49-HARDENING-RECORD.md:109-127`
  (GC43B-IN-01 to GC43D-IN-04).
- **CR40-09's skip half:** the `known_skips` loop, `scripts/suite_shard_tools.py:423-431`.
- **CR45R2-I3, in part:** the existing comment, `tests/test_run_service_retained_gates.py:540-541`.
  The rest is the D50-11 docstring sentence at `:538-539`.

## Renamed test, old to new (CR45R2-I1)

`test_replay_of_a_failed_retained_run_rederives_its_cause` ->
`test_replay_of_a_failed_retained_run_keeps_its_bound_cause`, renamed at `5dcdd7ff7a` (D50-11). The
new def is at `tests/test_run_service_retained_recovery.py:296`.

- T-45-29 at `45-04-PLAN.md:275` cites the old name; read it as `test_replay_of_a_failed_retained_run_keeps_its_bound_cause`.
- T-45-51 at `45-08-PLAN.md:511` cites the old name; read it as `test_replay_of_a_failed_retained_run_keeps_its_bound_cause`.

Those completed Phase 45 files are not edited. A reader of either row follows this mapping.

## Not in this record

Left to the re-plan made from the committed `50-CHECKPOINT-XF.md` (commit `f36c7e50d6`):
- the HXF clusters (50-02 kept all 13 expected failures);
- the D50-04 constant;
- EMS record #2 (D50-14, R50-05);
- the R50-07 extra run;
- the D50-15 gate;
- the D50-13 Nyquist pass and its end-of-phase checkpoint.

## Agent readings (agent reading, not a ruling)

Each item below is an agent reading, not a ruling, stated so it can be corrected.

- **50-03 ledger row 14:** the whole HEAD-blob loop moved into `_head_blob_drift`, not only the ruled
  comparison (50-03-SUMMARY.md, Deviations 1).
- **50-03 ledger row 15:** the crash matrix imports `test_run_service_pins as pins`.
- **50-04 ledger row 4:** the `duplicates N` line counts in `PROBLEMS`, so a duplicated whole exits 1.
- **50-04 ledger row 6:** the empty-whole problem is in the `collect-check` CLI only.
- **50-04 ledger row 7:** the stem refusal also applies to `file_seconds_from_xml`.
- **50-05:** the pre-run 35 driver is the empty fixture directory; two helpers replace
  `_drive_undriven`; R5-IN42-03's dedupe is keyed on the message already reported (50-05-SUMMARY.md,
  Deviations 1, 2 and 4).
- **50-03 ledger row 5** is named as an example in the 50-06 plan, but `50-03-PLAN.md` does not label
  it an agent reading; it carries D50-06 and is not listed as one here.
- **D50-10 function placement (50-06).** Rows 1, 2, 4, 5 and 6 of the 50-06 ledger are placed as the
  ledger names. CR40-15 is placed in `preamble_digest`, not `checkpoint_problems` (ledger row 3):
  the review's `File:` line names `:976-984`, which is `preamble_digest` at HEAD, as the plan's rule
  for a differing `File:` line directs. Its sentence also states the whitespace half that
  `checkpoint_problems` reports nothing for.
- **CR40R4-10 wording (50-06).** The procedure sentence does not say "nothing compares" the field:
  `test_union_check_and_measure_record_read_a_non_utf8_byte_in_a_traceback_line` compares each
  written value with its output file's bytes (`tests/test_suite_shard_six_tools.py:1305`, from
  `1ea7599cfc`). The stated limit is the remainder: a committed record's values are checked only as
  64 hex characters.
- **CR40R4-13 wording (50-06).** `measure-record` now takes `--phase` (default `40`), so the stated
  limit names the default and the fixed statements, not a fixed phase.
- **Phase 45 ceiling checks (50-06).** Only `test_the_phase_45_ceiling_list_is_truthful` is named,
  as the only test in the file whose body asserts the 3600-second ceiling.

## Check output

`./.venv/Scripts/python.exe .planning/phases/50-test-governance-expected-failures-nyquist/50-RECORD-CHECK.py.txt`
(exit 0):

```text
PROBLEMS 0
```

The same with `--self-test` (exit 0). The plan's text says "five in-memory cases" and then lists
six (m1-m6) and requires `SELF-TEST 6/6`; the check runs the six:

```text
baseline problems 0
m1 matched: quote missing from record: D50-08
m2 matched: item without file:line: CR40-17
m3 matched: re-point target not found once: test_every_measured_shard_is_under_the_sixty_minute_ceilinx
m4 matched: accept missing for: T-44-134
m5 matched: agent-readings heading missing
m6 matched: rename mapping missing: T-45-51
SELF-TEST 6/6
```
