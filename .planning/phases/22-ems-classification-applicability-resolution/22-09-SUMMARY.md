---
phase: 22-ems-classification-applicability-resolution
plan: 09
subsystem: applicability-resolution
tags: [gap-closure, in-01, d22-04, d22-07, d22-08, precedence, tdd, tests-only]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-08's module and test file: RESOLUTION_CODES (sixteen), applicability_refusal, _document_refusal, _entry_refusal and its predicates, _matching_control_entry, _throwaway_repository_with_registry_entry, the stand-in guard; 22-REVIEW.md IN-01"
provides:
  - "_PRECEDENCE_STAGES: RESOLUTION_CODES minus RESOLVED_APPLICABLE as eleven stages, and _EXCLUSIVE_GROUPS, the three groups whose members cannot co-occur"
  - "_adjacent_stage_pairs, _PEEL_INPUTS and _stage_pair_problems: nineteen peel inputs, one per adjacent-stage pair, observed through the real module"
  - "test_the_precedence_stage_table_matches_the_declared_code_tuple, test_every_adjacent_precedence_stage_is_observed_in_order (19 items), test_the_stage_chain_fires_on_an_installed_reorder"
  - "A closure audit: every test named in 22-05..22-09's artifacts tables is a top-level function (45 names, none missing)"
affects: [23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 10100
  tasks: 2
  commits: 2
  plan_head_before: 1f19b68114b4364d011e91c74f57377983983106

tech-stack:
  added: []
  patterns:
    - "A precedence order is proven by a stage table asserted equal to the declared tuple, with one peel input per adjacent-stage pair, so a code added later without a peel input fails a named test"
    - "Members that cannot co-occur are declared as exclusive groups and asserted equal to the table's multi-member stages, so an exemption cannot be added silently"

key-files:
  created:
    - .planning/phases/22-ems-classification-applicability-resolution/22-09-SUMMARY.md
  modified:
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "No production edit. IN-01 covers an order the module already has, and all 21 new items passed on the committed module."
  - "test_the_refusal_precedence_is_first_match_wins was left exactly as the review found it. Task 1's diff is one hunk, appended after line 3490, with 0 deleted lines."
  - "The reorder variant is a module-level test function built from the module's own predicates. It is installed with monkeypatch.setattr(r, \"_entry_refusal\", ..., raising=True)."
  - "Row 19's resolving answer is named by the module's own _entry_resolution_record when the walk returns None. The pure walk returns only a refusal or None."

patterns-established:
  - "_PRECEDENCE_STAGES is the single statement of the refusal order in the test file. A new code needs a stage, and a peel input for each new adjacent pair"

requirements-completed: [APPLIC-02]

duration: about 50 min
completed: 2026-09-19
---

# Phase 22 Plan 09: IN-01 Precedence Chain Gap Closure Summary

**What changed.** The refusal precedence is now proven across all fourteen refusal members, not
four. Eleven precedence stages give nineteen adjacent-stage pairs. For each pair, one input carries
both causes and reports the earlier member, and removing that one cause reports the later member.
The three groups whose members cannot co-occur are declared, and a named test pins them. An
installed reorder is caught: it checks authority presence before rule-shape recognition. The old
four-member proof passes against that reorder, and the new chain reports exactly one pair for it.
This plan edits tests only.

## Performance

- **Duration:** about 50 min, including a 12.1-min glob and a 23.6-min DEMO-0 regression
- **Started:** 2026-09-19T04:00:49Z (UTC)
- **Completed:** 2026-09-19T04:51Z (UTC)
- **Tasks:** 2
- **Files modified:** 2 (plus this SUMMARY)

## Task Commits

| Task | Commit | Files (`git show --name-status --format= HEAD`) |
|------|--------|--------------------------------------------------|
| 1 -- stage table, nineteen-pair chain, reorder leg | `86fcf46ef0` | `M tests/test_demo1a_applicability_resolution.py` |
| 2 -- RED records (closure audit and glob run, record-only) | `2bc7c7e6bd` | `M .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md` |

`commits: 2` is measured as `git rev-list --count 1f19b68114..HEAD` before this SUMMARY's own
commit.

## RED, against the pre-registered figures

| Pre-registered | Measured | Source |
|----------------|----------|--------|
| Old precedence test under the reorder plugin: `1 passed` | `1 passed, 203 deselected in 6.53s` (`EXIT=0`) | `22-RED-OBSERVATIONS.md` § 22-09 Task 1 |
| New items, committed module: `21 passed` | `21 passed, 204 deselected in 16.24s` (`EXIT=0`) | § 22-09 Task 2 |
| New items, `g9_reorder`: `2 failed, 19 passed`, meaning row 15 and the reorder leg at its baseline | `2 failed, 19 passed, 204 deselected in 10.43s`: `[row15-EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED-EMS_NOT_APPLICABLE_AUTHORITY_ABSENT]` and `test_the_stage_chain_fires_on_an_installed_reorder` at `assert _stage_pair_problems(pairs, tmp_path) == []` | same |
| New items, `g9_stub` (constant `r.EMS_NOT_APPLICABLE_RULE_ABSENT`): `18 failed, 3 passed`, the three being rows 6 and 9 and the stage-table test | `18 failed, 3 passed, 204 deselected in 12.40s`, the passing three being exactly `row06`, `row09` and `test_the_precedence_stage_table_matches_the_declared_code_tuple`; the reorder leg's baseline reads `Left contains 17 more items` | same |

Every figure matched. Each run's failing ids were saved beside its summary line in the session
scratchpad (`g9_new_committed.txt`, `g9_new_reorder.txt`, `g9_new_stub.txt`,
`g9_red_old_under_reorder.txt`). Row 15 under the reorder, verbatim:

```
E       AssertionError: assert ('EMS_NOT_APP...ORITY_ABSENT') == ('EMS_NOT_APP...ORITY_ABSENT')
E         At index 0 diff: 'EMS_NOT_APPLICABLE_AUTHORITY_ABSENT' != 'EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED'
```

## Verification (summary lines verbatim)

| Run | Summary line |
|-----|--------------|
| Task 1 verify, applicability file (backgrounded) | `225 passed in 156.01s (0:02:36)` |
| Task 1 second verify | `(True, 19, True, 3)` then `EXIT=0` |
| Line-length gate after Task 1 | `1 failed, 7 passed in 1.47s`; `arrived:` names only `src/hayes_verify/demo1a_reconciliation.py`, `left: []` (override 25 baseline) |
| Ruff, `tests/test_demo1a_applicability_resolution.py` | `All checks passed!`, after fixing two findings of its own (see Deviations) |
| Task 2 closure audit | `45 []` then `EXIT=0` |
| `tests/test_demo1a_phase22_governance.py`, before the Task 2 commit | `6 passed in 0.14s` |
| Plan-end glob, 22 `tests/test_demo1a_*.py` files (backgrounded) | `898 passed in 726.12s (0:12:06)` |
| DEMO-0 regression (`tests/test_demo0_*.py`, 31 files, + `tests/test_portfolio_enforced_claim_gate.py`), backgrounded after both commits | `1133 passed in 1413.07s (0:23:33)` |
| `tests/test_demo1a_phase22_governance.py`, with this SUMMARY on disk | `6 passed in 0.10s` |

The applicability file collects 225 items: 204 at plan start plus 21. The glob collects 898: 877
plus 21. Both match the plan's predictions and the orchestrator's pre-registered 204 and 877.
`RESOLUTION_CODES` is still 16 members. The 22-08 stand-in guard,
`::test_no_load_bearing_leg_defines_a_stand_in_it_never_installs`, passed in the 225 run. D22-08's
reachability legs pass inside every run above:
`::test_a_synthetic_rule_reaches_not_applicable`, `::test_a_synthetic_rule_reaches_applicable` and
`::test_the_phase_closes_with_both_resolving_branches_still_reachable`. So does D22-07's
`::test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable`. Peel row 19
itself drives the fixture to `RESOLVED_NOT_APPLICABLE`.

## Closure audit: finding to tests

The audit reads every backticked `test_...` name from the "Artifacts this plan produces" table of
22-05..22-09. It asserts each one is a top-level function in
`tests/test_demo1a_applicability_resolution.py`, found with `ast`. Output: `45 []`, `EXIT=0`. The
orchestrator pre-registered at least 40, and the plan planned 45. Separately, every test named in
the table below was checked the same way: 46 names, none missing. That list includes
`test_an_unrecognised_rule_shape_refuses_rather_than_guessing` and
`test_an_unrecognised_classification_vocabulary_refuses`, which the artifacts tables cite only as
"cases".

| Finding | Plan | Reproduction test(s) | Load-bearing leg(s) |
|---------|------|----------------------|---------------------|
| CR-01 | 22-06 | `test_an_unrecognised_not_applicable_authority_refuses` | `test_the_not_applicable_authority_recognition_check_is_load_bearing` |
| CR-02 | 22-06 | `test_an_unrecognised_rule_shape_refuses_rather_than_guessing` (seven added `_UNRECOGNISED_RULE_SHAPES` cases) | `test_the_rule_key_set_check_is_load_bearing` |
| CR-03 | 22-05 | `test_duplicate_control_ids_refuse_as_ambiguous_in_both_entry_points` | `test_the_control_id_sharing_check_is_load_bearing` |
| CR-04 | 22-05 | `test_the_review_malformed_entries_reproduction_refuses_as_malformed`, `test_every_malformed_element_kind_refuses_as_malformed`, `test_a_requested_control_id_that_is_not_a_non_empty_string_raises` | `test_the_control_entry_well_formedness_check_is_load_bearing`, `test_the_requested_control_id_precondition_is_load_bearing` |
| CR-05 | 22-05 | `test_a_sweep_with_no_enumerable_population_returns_one_cited_refusal`, `test_a_sweep_over_a_refused_source_returns_one_uncited_refusal` | `test_the_population_refusal_is_load_bearing` |
| WR-01 | 22-06 | `test_a_rule_naming_an_unknown_state_or_an_undeclared_field_is_unrecognised` | `test_the_known_state_check_on_a_rule_is_load_bearing`, `test_the_declared_field_check_is_load_bearing` |
| WR-02 | 22-08 | `test_a_citation_that_is_not_the_authority_shape_is_reported_uncited`, `test_every_citation_the_uncited_check_accepts_validates_against_the_shipped_definition` | `test_the_citation_shape_check_is_load_bearing` |
| WR-03 | 22-07 | `test_a_malformed_target_classification_raises_the_precondition_error`, `test_the_pure_walk_treats_a_non_string_fact_as_unknown`, `test_a_deeply_nested_registry_document_refuses_as_unreadable` | `test_the_target_classification_precondition_is_load_bearing`, `test_the_pure_walk_fact_type_check_is_load_bearing`, `test_the_document_parse_catch_is_load_bearing` |
| WR-04 | 22-07 | `test_a_git_read_failure_after_the_precondition_raises_rather_than_refusing` | `test_the_read_failure_raise_is_load_bearing`, `test_the_blob_read_wrap_is_load_bearing` |
| WR-05 | 22-07 | `test_a_non_regular_tree_entry_at_the_authority_path_is_refused_as_authority`, `test_an_executable_regular_file_at_the_authority_path_is_admitted` | `test_the_regular_file_mode_check_is_load_bearing` |
| WR-06 | 22-08 | the six rewritten legs: `test_the_pin_equality_check_is_load_bearing`, `test_the_document_unreadable_check_is_load_bearing`, `test_the_entry_absent_check_is_load_bearing`, `test_the_rule_shape_recognition_check_is_load_bearing`, `test_the_not_applicable_authority_absent_check_is_load_bearing`, `test_a_non_bool_flag_is_not_coerced_by_truthiness_is_load_bearing` | `test_no_load_bearing_leg_defines_a_stand_in_it_never_installs`, `test_the_stand_in_guard_fires_on_a_planted_leg` |
| WR-07 | 22-06 | `test_an_unrecognised_classification_vocabulary_refuses` (seven added vocabulary cases) | `test_the_classification_vocabulary_key_set_check_is_load_bearing`, `test_the_classification_fields_check_is_load_bearing` |
| IN-01 | 22-09 | `test_every_adjacent_precedence_stage_is_observed_in_order` (19 items), `test_the_precedence_stage_table_matches_the_declared_code_tuple` | `test_the_stage_chain_fires_on_an_installed_reorder` |

**Still open, not claimed closed by this plan or by the gap closure:**

- **IN-02**: duplicate JSON keys resolve last-wins, and `NaN`/`Infinity` are accepted.
- **IN-03**: passthrough fields are recorded unvalidated, even under a semantics refusal.
- **IN-04**: the test helper `_with` shadows the imported `copy` module.
- **IN-05**: three consecutive blank lines before the 22-04 section.
- **IN-06**: the governance reach check declares only the four original plans, so 22-05..22-09 are
  scanned by the glob but not reach-asserted. Its withheld-plan leg also tests set subtraction, not
  the scanner.
- **22-08 planner observation**: an `EMS_SOURCE_REFUSED_AS_AUTHORITY` record carrying a citation is
  never reported by `uncited_resolutions`.

## Deviations from Plan

**1. [Scope of a stated guard] The 22-08 stand-in guard does not scan the reorder leg**
- The plan says the variant "is installed into the module, never merely defined, and the 22-08
  stand-in guard checks that shape." But the guard scans only top-level functions whose names end
  in `_is_load_bearing`, and the plan names this leg
  `test_the_stage_chain_fires_on_an_installed_reorder`. So the guard never scans it.
- The shape the guard forbids is absent anyway, and the committed test shows it. The variant,
  `_authority_presence_before_rule_shape`, is a module-level function, not a nested one. The leg
  installs it with `monkeypatch.setattr(r, "_entry_refusal", ..., raising=True)`. The `g9_reorder`
  run shows the installed variant changes what the chain observes.
- The name the plan fixed was kept. Renaming the leg to bring it under the guard would break the
  plan's `contains:` artifact and the T-22-83 row. Neither the guard nor the leg was changed.

**2. [Rule 1 - lint] Two ruff findings in the new code, fixed before the first test run**
- `RUF007` asked for `itertools.pairwise` in `_adjacent_stage_pairs` in place of
  `zip(_PRECEDENCE_STAGES, _PRECEDENCE_STAGES[1:])`. Same pairs, same order.
- `E501`: one docstring line was 101 columns and was split.
- After both fixes ruff reported `All checks passed!` before any pytest run, and the line-length
  gate held its baseline.

**3. [Ordering] The committed-module run of the 21 new items was a foreground run**
- It was a `-k` run of 21 items and took 16.24s. The reorder and stub runs were backgrounded
  together. Every run longer than a minute was backgrounded (override 24).

**4. [Ordering] Task 2 was committed before the plan-end glob finished**
- The plan's Task 2 action runs the glob and then commits. Hard rule 3 of the dispatch says to
  commit each finished, green task before any long regression. Task 2's RED append was committed
  once `tests/test_demo1a_phase22_governance.py`, which sweeps it, read `6 passed`. The glob was
  already running at that point. The commit changed no working-copy bytes, and the glob later read
  `898 passed`.

**5. [Beyond the plan] A DEMO-0 regression was run although override 6 is not triggered**
- This plan changes no module or schema, so the plan does not require the run and cites 22-08's
  `1133 passed in 1391.65s (0:23:11)` as the last run the gap closure owes. The dispatch's success
  criteria asked for a backgrounded DEMO-0 regression, so one was run after both commits. The
  result is in the table above.

## Threat Register Closure (this plan's rows)

- **T-22-83 (IN-01).** Closed by `::test_every_adjacent_precedence_stage_is_observed_in_order`
  (19 items) and `::test_the_stage_chain_fires_on_an_installed_reorder`. Against the reorder, the
  first reports row 15 alone and the second reports exactly row 15. The reorder is one the old
  proof passes (`1 passed`).
- **T-22-84.** `::test_the_precedence_stage_table_matches_the_declared_code_tuple` asserts that the
  multi-member stages equal `_EXCLUSIVE_GROUPS`. The second verify prints `(True, 19, True, 3)`.
- **T-22-85.** The same test asserts that the flattened table equals `RESOLUTION_CODES[:-1]`, and
  that `set(_PEEL_INPUTS)` equals the nineteen derived pairs.
- **T-22-86.** Closure audit `45 []`, `EXIT=0`.
- **T-22-87.** `git diff --quiet -- src/ schemas/ pyproject.toml` printed `EXIT=0` after Task 1 and
  at plan end. Task 1's diff is one hunk, `@@ -3488,3 +3488,427 @@`, with 0 deleted lines. It has
  no hunk inside `test_the_refusal_precedence_is_first_match_wins` (lines 1248-1286).
- **T-22-88.** D22-08's reachability legs and D22-07's eighty-control leg pass in the 225 and 898
  runs.
- **T-22-89.** Porcelain was 265 at start and after each commit, with `diff` against the start
  snapshot empty. `../ems` gave `EXIT=0` and 116 at start, after Task 1 and after Task 2. The RED
  numstat reads `90	0`: 0 deleted lines. There are 20 `## 22-` sections and `CR 0`. Each commit
  lists exactly its one file. `git diff --quiet` over STATE.md, ROADMAP.md, REQUIREMENTS.md,
  22-CONTEXT.md and 22-REVIEW.md printed `EXIT=0`.

## Known Stubs

None. The input-ignoring stub `g9_stub` and the reorder plugin `g9_reorder` are scratch pytest
plugins in the session scratchpad and were never committed.

## Threat Flags

None. No production file changed.

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_applicability_resolution.py` (`_PRECEDENCE_STAGES`, `_EXCLUSIVE_GROUPS`, `_adjacent_stage_pairs`, `_PEEL_INPUTS`, `_stage_pair_problems`, the three new tests)
- FOUND: `22-RED-OBSERVATIONS.md` sections `22-09 Task 1` and `22-09 Task 2`
- FOUND: commits `86fcf46ef0`, `2bc7c7e6bd`
- No STATE.md, ROADMAP.md or REQUIREMENTS.md edit, and no state/roadmap/requirements helper call. That tracking is the orchestrator's.
