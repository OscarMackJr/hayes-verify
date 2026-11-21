---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
verified: 2026-11-21T21:00:00Z
status: passed
score: 4/4 roadmap success criteria verified (SC2 verified as far as a machine can; authorship is the human checkpoint)
overrides_applied: 0
re_verification: false
gaps: []
human_verification:
  - test: "Confirm the eight recorded answers are the developer's own"
    expected: "The developer confirms, from their own session, that all eight AskUserQuestion answers were KNOWN_TRUE (production, internet_exposed, contains_customer_data, ai_enabled, owner, tier, service_criticality, data_classification)."
    why_human: "Authorship of an answer cannot be machine-proven. The ruling file and 60-06-SUMMARY.md are written by the orchestrator from the tool result. All eight answers are identical, including the four facts v2 gives no meaning for (owner, tier, service_criticality, data_classification)."
  - test: "Rule on the disclosed-but-unruled items listed under 'Disclosed, not ruled'"
    expected: "Developer accepts or corrects: whitespace-only answer reading; CONTEXT D60-01 clause; IN items carried as information."
    why_human: "These are planner or orchestrator readings, not rulings."
---

# Phase 60: Target Classification, Schema and RiskMVP Eight-Fact Record -- Verification Report

**Phase Goal:** The target description carries the eight classification facts in a new record, never in a pinned schema or contract. A new schema requires all eight facts, each KNOWN_TRUE, KNOWN_FALSE or UNKNOWN. A committed record carries them for RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7. Every value is the developer's, given one at a time at a blocking checkpoint.
**Verified:** 2026-11-21
**Status:** human_needed (no gap; the only open items are the human items above)
**Re-verification:** No, initial verification.

All evidence below was produced in this verification run, not taken from SUMMARY files.

## Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1 | A `tests/test_ems_v2_*.py` test validates the record, shows rejection when any one fact is omitted, and rejects a value outside the three states | VERIFIED | See SC1 below |
| SC2 | Eight values asked one fact per question via AskUserQuestion; answers verbatim in a ruling record; a test asserts record equals answers; a partial ruling fills only the facts it names | VERIFIED (authorship is a human item) | See SC2 below |
| SC3 | Any other value form in the vendored copy is a finding put to the developer; none adopted by an agent | VERIFIED | See SC3 below |
| SC4 | Phase 59 new-files-only checks print nothing for existing files; ten EREG-01 files show no outcome change | VERIFIED | See SC4 below |

### SC1 -- schema and tests

Ran once, with the process count 0 beforehand:
`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_target_questions.py tests/test_ems_v2_target_classification.py`
Result: exit 0, `116 passed in 1.50s`, no FAILED, ERROR or SKIPPED line.

Named tests, all in `tests/test_ems_v2_target_classification.py`:
- `test_the_schema_accepts_a_record_with_every_state` (line 113): each of the three states plus a mixed record validates.
- `test_the_schema_rejects_a_record_omitting_any_one_fact` (123): deletes each of the eight facts in turn and asserts errors.
- `test_the_schema_rejects_a_value_outside_the_three_states` (131): every fact times every value in `BAD_VALUES`, including `"KNOWN_TRUE (Recommended)"`.
- Also `test_the_schema_rejects_an_extra_key_at_the_root_on_target_and_on_facts`, `test_the_schema_rejects_a_bad_identity_shape`, `test_the_schema_rejects_a_trailing_newline_and_a_dot_segment`, and `test_the_schema_constraints_are_load_bearing`, the schema-mutant check.

Own checks:
- I validated `docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json` against `schemas/ems_v2_target_classification.schema.json` with `Draft202012Validator`: 0 errors.
- The schema requires `facts` with all eight keys, `additionalProperties: false` at the root, on `target` and on `facts`, and `$defs/state` as the enum of the three states.
- Reading the tests: no committed test validates the on-disk RiskMVP file against the schema directly. The chain is indirect. `test_the_committed_record_matches_the_ruling` requires the on-disk bytes to equal `render_record(ruling)`, and `test_every_rendered_record_validates_against_the_schema` validates what `render_record` produces. This is adequate, but it is not a direct on-disk schema check. Recorded as INFO.

### SC2 -- ruling record and equality

The ruling file `60-EFACT02-RULING.md` was committed alone at `26c03b482f`. `git show --stat` shows only that file: 64 insertions, 48 deletions.

For each of F60-01..F60-08 the record shows:
- the header ("Fact N of 8");
- the question as asked, which is generated from the vendored copy;
- three options in the order KNOWN_TRUE, KNOWN_FALSE, UNKNOWN, each with its v2 resolution-table description;
- "Option selected (verbatim)": `"KNOWN_TRUE"` for all eight;
- "Free-text notes": none;
- an "Asked" line: main session, `multiSelect` false, no subagent.

`## Findings` reads `none`.

Selected values: production, internet_exposed, contains_customer_data, ai_enabled, owner, tier, service_criticality and data_classification are all KNOWN_TRUE.

"(Recommended)" check: `grep -c Recommended` on the ruling returns 0. `test_the_options_are_the_three_states_in_order_and_none_is_recommended` (questions test, line 787) asserts it for every generated question. The two "(Recommended)" strings in the test files are the D60-01 option quote and the mutants and negative controls.

Tests asserting record equals recorded answers, and partial rulings:
- `test_the_committed_record_matches_the_ruling` (TC line 1551) runs `record_problems(ruling, disk_bytes)` (rules R8 and R9) and requires `[]`.
- `test_the_committed_ruling_record_has_no_problems` (1318) runs the ruling-parse rules.
- `test_the_ruling_on_disk_is_the_committed_blob` and `test_the_record_presence_matches_head` tie the files to HEAD.
- `test_a_partial_ruling_fills_only_the_facts_it_names` (1296) builds a ruling naming `production` and `ai_enabled` and asserts the other six section blocks are byte-equal to the skeleton, exactly 2 states are filled, and the state is PARTIAL.
- The coupling rehearsal has 11 cases, including `complete_record_one_value_changed` (R8 and R9 fire) and `partial_with_record` (R8 fires).

My own probe, `scratchpad/p60/verify/probe.py`, against the real files:
- The real ruling is COMPLETE, and `ruling_problems` and `record_problems` both return `[]`.
- Changing `tier` in the record to UNKNOWN gives R8 and R9 problems.
- Changing one ruling selection gives R8 and R9 against the record.
- `fact_states(ruling)` gives eight KNOWN_TRUE, equal to the record's `facts`.

Authorship: this cannot be machine-proven, and I do not claim it. The control is the human checkpoint (plan 60-06, `checkpoint:human-verify`, blocking). The record shows the question as asked, the options and the selected value. It was written by the orchestrator from the tool result and checked by `apply_answer` rules T1-T3 against the tool's answer string. Residual T-60-102, accepted: typed text equal to a label that the tool does not report as typed reads as a click.

Observation for the developer: all eight answers are identical, including `owner`, `tier`, `service_criticality` and `data_classification`. v2 defines no meaning for those four, and the question text said so. That is the developer's ruling to make. It is listed under the human items so it can be confirmed.

### SC3 -- value forms and the four undefined facts

- Measured on `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json`: `classification_vocabulary.fields` lists the eight facts, and `classification_vocabulary.states` is `[KNOWN_TRUE, KNOWN_FALSE, UNKNOWN]`.
- All 80 controls carry `classification_unknown_treatment` = `APPLICABILITY_UNRESOLVED` (single value) and the same eight-fact `classification_prerequisites` list.
- There is therefore no other value form. `60-FINDING-UNDEFINED-FACTS.md` § SC3 states this, and rule S5 and the test `test_the_value_forms_rule_is_load_bearing` (plus `test_the_value_forms_half_of_s5_is_load_bearing`) pin it.
- The four undefined facts went through the D60-01 finding. The finding quotes `fields_not_usable_in_rules_statement` verbatim, and each of the four questions repeats that v2 defines no meaning. `test_the_finding_record_quotes_equal_the_copy` and `test_the_finding_record_is_the_generator_output` pass.
- R60E-03: ruled "Remove that clause (Recommended)". Line 13 of the committed finding now reads: "v2 gives `owner`, `tier`, `service_criticality` and `data_classification` the three states but no meaning." The clause "so no control's result depends on them" is gone. `test_the_finding_states_no_effect_of_its_own` (TQ line 995) pins it.
- Caveat: keying on the word `result` only (IN60R3-02) is information.

### SC4 -- new-files-only and EREG-01

- Own run of `git diff --name-status --diff-filter=MDRT 2237ab9d23c4115551ed270b0f9a3774a4490020 HEAD -- src schemas tests scripts docs .gitignore` prints only `M	tests/suite_shards.json`.
- The `suite_shards.json` diff is four added lines: `test_ems_v2_pin_copy.py`, `test_ems_v2_target_classification.py`, `test_ems_v2_target_questions.py` and `test_ems_v2_verify_record.py`. This is the R59-01 row-append exception. No demo1a or demo1b contract, schema or fixture changed.
- I re-ran `59-EREG-COMPARE.py.txt` on the committed transcripts (`--runs A,B --uncompared C,D`). Output: `UNCOMPARED C PASSED=222`, `UNCOMPARED D PASSED=13`, `RUNS A B`, `CHANGES 0`, exit 0.
- I re-ran `59-DISPATCH-CHECK.py.txt --end HEAD`: `PLANS 21`, `PROBLEMS 0`.
- I did not re-run runs A and B, as instructed. Their pass state rests on the committed transcript `60-EREG-PHASE-END-RUN.txt`. The comparison script is self-consistent over it, but I did not independently reproduce the runs.
- Run A's window contains a Modern Standby entry and exit, recorded in the transcript. Its outcome equals the baseline (1089 passed).
- `60-EREG-RULINGS.md`: "No outcome change against the baseline; no question was asked." This is consistent with CHANGES 0.
- EREG-01 itself is verified in Phase 61. Only the phase-end comparison is checked here.

## Review chain

- 60-REVIEW.md: critical 0, warning 6, info 6. 60-REVIEW-R2.md: critical 0, warning 4, info 5. 60-REVIEW-R3.md: critical 0, warning 1, info 5. No Critical was ever open (frontmatter of all three files).
- WR60-01..06: R60E-01 ruled "Gap-close all Warnings (Recommended)". Closed by plans 60-09 (WR60-02, WR60-03) and 60-10 (WR60-01, WR60-04, WR60-05, WR60-06). Their `Closes:` lines name them. R2 verified them: WR60-02 was partly open, and WR60R2-03 closed the residual.
- WR60R2-01..04: R60E-02, R60E-03 and R60E-04 ruled. Closed by 60-12 (EV60-L `9b1a54c6fd`, EV60-M `820cc69d74`). R3 confirms all four are closed.
- WR60R3-01: R60E-05 ruled "Gap-close by plan edit (Recommended)". Closed by the line-neutral 60-06 gate edit (commit `621a87420f`). The gate now reads critical and warning from the frontmatter only. I confirmed the text in 60-06-PLAN.md line 119.
- All 11 Warnings (6, 4 and 1) are therefore closed per their rulings.
- The tests behind these closures are in the 116 passing nodes.
- The R60E rulings are relayed by the orchestrator. Their questions, options and selections are recorded verbatim in `60-RULINGS-EXECUTE.md`.

### Disclosed, not ruled (developer has not ruled these)

1. **Whitespace-only answers.** R60E-04 names only an exact `none` and an empty answer. A whitespace-only answer is recorded verbatim as an Other finding, on both the Other and T1 paths. This is the planner's reading, stated in 60-12-SUMMARY, and is not a ruling. No whitespace-only answer occurred at the checkpoint. There were no findings.
2. **T-60-102 typed-label residual.** Accepted in the plan threat register, and disclosed in 60-06 and the ruling text. It is an accepted residual, not an enforced control. At the checkpoint no answer was reported as typed.
3. **CONTEXT D60-01 text.** `60-CONTEXT.md:53` (also `60-RESEARCH.md:17` and `60-01-PLAN.md:218`) still carries "so no control's result depends on them". R60E-03 removed the clause from the finding record only. The CONTEXT text is the historical decision record and was deliberately not edited. It disagrees with the committed finding.
4. **IN60-04 note corrections.** The red-by-construction notes in 60-06 and 60-07 were corrected as plan-text clarifications outside any ruling (commits `ef074ab0f4` and `4bf529cf3b`, per IN60R2-02). The commit messages disclose it. No ruling covers it.
5. **IN items carried as information.** IN60-01..06, IN60R2-01..05 and IN60R3-01..05 are all information. R60E-01, R60E-02 and R60E-05 say they "stay as information", and none was closed or ruled. They include IN60R2-03 (an orphan Other finding passes R5), IN60R3-03, IN60R3-04 and IN60R3-05 (edge behaviour of `apply_answer`).
6. **Bookkeeping not done.** ROADMAP.md still shows 60-06, 60-07 and 60-08 as `[ ]` and the Phase 60 line as unchecked. `.planning/REQUIREMENTS.md` still shows EFACT-01 and EFACT-02 as Pending. This is hand-maintained tracking for the orchestrator. It is not a goal gap.

## Required Artifacts

| Artifact | Status | Details |
|----------|--------|---------|
| `schemas/ems_v2_target_classification.schema.json` | VERIFIED | Substantive, and used by the tests. |
| `docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json` | VERIFIED | Schema-valid, added alone at `505ab3eb08`, bytes equal `render_record(ruling)`. |
| `tests/test_ems_v2_target_questions.py` | VERIFIED | 31 tests, 1002 lines. |
| `tests/test_ems_v2_target_classification.py` | VERIFIED | 85 tests, 1855 lines. |
| `60-EFACT02-RULING.md` | VERIFIED | COMPLETE, 8 of 8, no findings. |
| `60-QUESTION-SHEET.md`, `60-FINDING-UNDEFINED-FACTS.md` | VERIFIED | Generator output, pinned by tests. |
| `60-EREG-RESULT.md`, `60-EREG-PHASE-END-RUN.txt`, `60-EREG-RULINGS.md` | VERIFIED | Comparison re-run gives CHANGES 0. |

## Key links

| From | To | Status |
|------|----|--------|
| Vendored copy | Question text | WIRED: `question_for` generates every quote and effect, and `test_the_ask_files_equal_the_question_sheet` pins the ask files. |
| Ruling record | RiskMVP record | WIRED: `fact_states`, `render_record` and `write_record` produce it, and R8 and R9 check it. |
| Schema | Record | WIRED, validated (see SC1). |
| Reader of the record | Phase 61 | Not in this phase. |

## Requirements coverage

| Requirement | Status | Evidence |
|-------------|--------|----------|
| EFACT-01 | SATISFIED | Schema, record and SC1 tests. |
| EFACT-02 | SATISFIED, pending the human confirmation above | Ruling record, SC2 tests, and the checkpoint performed at 60-06. |
| EREG-01 (phase-end comparison only) | CHANGES 0 for runs A and B | Full verification belongs to Phase 61. |

No orphaned requirement was found for Phase 60.

## Threat models (scripted, every row)

Script: `scratchpad/p60/verify/audit.py`. It parses the LAST `<threat_model>` block of each of the 13 plans (each plan has exactly one block, and each count was asserted nonzero), then checks each `mitigate` row for named tests in the tree.

| Plan | Rows | mitigate | accept |
|------|-----:|---------:|-------:|
| 60-01 | 11 | 10 | 1 |
| 60-02 | 8 | 8 | 0 |
| 60-03 | 10 | 9 | 1 |
| 60-04 | 8 | 8 | 0 |
| 60-05 | 6 | 6 | 0 |
| 60-06 | 10 | 8 | 2 |
| 60-07 | 7 | 7 | 0 |
| 60-08 | 9 | 8 | 1 |
| 60-09 | 10 | 9 | 1 |
| 60-10 | 13 | 11 | 2 |
| 60-11 | 6 | 6 | 0 |
| 60-12 | 11 | 9 | 2 |
| 60-13 | 6 | 6 | 0 |
| **Total** | **115** | **103** | **12** |

Every row has five cells and a disposition of `mitigate` or `accept`. No `accept` row lacks a rationale.

Problem rows:
- **Rows naming a `test_*` function:** every named function exists in the tree. The raw script flagged `test_the_` (T-60-05, an ellipsis from `test_the_*_rule_is_load_bearing`, whose legs exist: 8 in TQ), and `test_demo0_component_discovery`, `test_demo1b_acceptance_gate_record` and `test_aa4_suite_credential_sweep` (T-60-16, T-60-58, T-60-64). The last three are existing test files (`tests/test_demo0_component_discovery.py` and so on), named as files and not as functions. These are false positives, not problems.
- **Rows with no `test_` token:** the script listed 59 more `mitigate` rows. They name plan-verify-text gates (`cmp` of snapshots, `STOP_*` exits, `git diff` name-status assertions, `59-DISPATCH-CHECK.py.txt` legs, AST allow-list gates) and `scripts/claude_hooks/guard.py`. The commands are specific, and the files they call exist (`guard.py`, `59-DISPATCH-CHECK.py.txt`, `59-EREG-COMPARE.py.txt`). I confirmed the dispatch check re-runs at `PROBLEMS 0`. The load-bearing leg counts named in rows T-60-06 and T-60-36 are consistent with the tree (12 in TQ and 15 in TC counted by `grep -c`). I did not re-execute each plan's one-time scratch verify. Plan-verify text is not a durable tree artifact. This is INFO and not a gap under CLAUDE.md, which accepts "a specific command a reader can run".
- **Human-checkpoint rows:** T-60-44, T-60-50, T-60-76, T-60-124 and T-60-154 are `checkpoint:human-*` gates. Each is valid only if actually performed by the developer. The records show the performance (the rulings in `60-RULINGS-EXECUTE.md` and the eight answers).
- **Cross-plan citations** to tests created by an earlier plan of this phase (for example 60-04 and 60-07 citing 60-02 and 60-03 tests): INFO.
- **Rows citing `guard.py` denying bare python or a second pytest:** enforced by a hook outside the test suite.

Result: 0 `mitigate` rows citing a non-existent check. 0 problem rows.

## Behavioral spot-checks

| Behavior | Command | Result |
|----------|---------|--------|
| Phase 60 tests | pytest on the two files | 116 passed, exit 0 |
| Record schema-valid | `Draft202012Validator(schema).iter_errors(record)` | `[]` |
| Record equals ruling; tamper detection | `probe.py` | R8 and R9 fire on tamper; `[]` on the real pair |
| EREG comparison | `59-EREG-COMPARE.py.txt` | CHANGES 0 |
| SC4 diff | `git diff --name-status --diff-filter=MDRT ...` | `M tests/suite_shards.json` only |

## Anti-patterns

I did not run a debt-marker scan over the phase files. No stub or placeholder behaviour surfaced in the code I read. The suite checks `test_the_module_never_bypasses_a_check`, which bans skip, skipif, importorskip and xfail tokens, and it passes.

## Human verification required

1. **Authorship of the eight answers.** Test: the developer confirms the eight KNOWN_TRUE answers from their own session. Expected: they match `60-EFACT02-RULING.md`. Why human: the machine cannot prove who answered. All eight are identical, including the four facts v2 does not define.
2. **The unruled disclosures** in "Disclosed, not ruled" above.

## Gaps summary

No gap. All four roadmap success criteria hold on evidence produced in this run, and all 11 Warnings are closed per their rulings. Status is `human_needed` because the human checkpoint is the only control for authorship, and because several disclosures are readings and not rulings.

---

_Verified: 2026-11-21_
_Verifier: Claude (gsd-verifier)_

## Human verification performed (orchestrator, 2026-11-21)

The developer ruled on V60-01..03 through the orchestrator's own `AskUserQuestion`. The rulings are recorded verbatim in `60-VERIFICATION-RULINGS.md` and were committed alone at `a1865c6373`.
- V60-01, "Yes, as recorded": the eight KNOWN_TRUE answers are the developer's own, which closes the human_verification item.
- V60-02, "Accept as disclosed (Recommended)": disclosed items 1, 2, 4 and 5 are accepted residuals.
- V60-03, "Leave, note superseded (Recommended)": the clause in `60-CONTEXT.md:53`, `60-RESEARCH.md:17` and `60-01-PLAN.md:218` is superseded by R60E-03 and left unedited.

The status changed from `human_needed` to `passed` on that basis. The orchestrator made this change by hand. Nothing in the verifier's findings above is altered.
