---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 06
subsystem: reconciliation-tooling
tags: [demo0-summary, demo0-report, terminal-refusal-grid, mutation-testing, jsonschema, phase-19]

requires:
  - phase: 19-01
    provides: hayes_verify.demo0_summary (load_summary_inputs, control_id_integrity, REQUIRED_INPUTS, INPUT_MISSING/INPUT_UNPARSEABLE), hayes_verify.demo0_report (load_narrative, Demo0ReportRefusedError, main), schemas/demo0_summary.schema.json
  - phase: 19-03
    provides: control_id_integrity's DUPLICATED/UNKNOWN/NOT_COVERED order, per-key provenance
  - phase: 19-04
    provides: tests/test_demo0_summary_mutation_kills.py's harness shape (Mutant, apply_constant_mutant, LEDGER_PATH, observe_red), 19-MUTATION-LEDGER.md (M19-01..M19-18)
  - phase: 19-05
    provides: hayes_verify.demo0_report's fifteen section builders, the artifact inventory, claim_mismatches/text_outside_generated_regions
provides:
  - "The seven-input by six-defect refusal grid (tests/test_demo0_terminal_refusals.py) proving both builders refuse a malformed, missing, empty, schema-invalid or contradictory input against their OWN input surface, never by citing a Phase 15-18 test as if it covered Phase 19's code"
  - "hayes_verify.demo0_summary: INPUT_ROOT_NOT_OBJECT, INPUT_REQUIRED_FIELD_ABSENT, INPUT_REQUIRED_FIELD_EMPTY, INPUT_SCHEMA_INVALID, INPUT_DEFECT_ORDER, INPUT_SCHEMAS, INPUT_REQUIRED_FIELDS, INPUT_CONTRADICTION_CHECKS and seven per-input contradiction checks, wired into a rewritten load_summary_inputs"
  - "hayes_verify.demo0_report: SUMMARY_MISSING/SUMMARY_UNPARSEABLE/SUMMARY_SCHEMA_INVALID/SUMMARY_SEMANTICALLY_CONTRADICTORY via load_summary, reusing demo0_summary's own schema and _semantic_contradictions rather than retyping either"
  - "Thirteen refusal-branch mutants (M19-19..M19-31), including two disclosed 'surviving' findings where a committed schema shadows the declared contradiction check, and one (M19-26) corrected from an initial, unverified 'surviving' belief to a genuine kill after direct schema measurement"
  - "The section 14 arm mapping (SECTION_FOURTEEN_ARM_MAP) and the eight-row prior-test adequacy audit in 19-RECONCILIATION-DECISIONS.md section 4"
affects: [19-07, 19-08, 19-09]

actuals:
  tokens: 23800
  tasks: 2
  commits: 5
  plan_head_before: 0ad7399620ac4394d834aab063d6b3b5fe5ce5e2

tech-stack:
  added: []
  patterns:
    - "load_summary_inputs applies one input's full INPUT_DEFECT_ORDER sequence (missing, unparseable, root-not-object, required-absent, required-empty, schema-invalid, semantically-contradictory) before moving to the next input in REQUIRED_INPUTS order -- the tie-break for both edge cases (one input with two defects; two inputs both defective) falls out of this loop structure rather than a separate rule"
    - "A narrow, hand-declared INPUT_REQUIRED_FIELDS pointer table (fields Phase 19 code actually indexes) runs BEFORE the input's full JSON Schema validation -- the two layers are deliberately non-redundant: the narrow table catches what Phase 19 code itself would crash on, the full schema catches everything else"
    - "Mutating a dict-valued module constant (INPUT_CONTRADICTION_CHECKS) requires swapping the WHOLE dict, never one function object the dict's own entries were bound to at import time -- a lesson the M19-20..26 mutants had to discover empirically before trusting them"
    - "A 'surviving' mutant kind, alongside input/ordering/function: when a committed schema structurally shadows a contradiction check, the mutation-kill harness proves and records that fact rather than picking an artificial scenario to force a kill"

key-files:
  created:
    - tests/test_demo0_terminal_refusals.py
  modified:
    - src/hayes_verify/demo0_summary.py
    - src/hayes_verify/demo0_report.py
    - tests/test_demo0_summary_mutation_kills.py
    - generated/demo/demo_0_summary.json
    - docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md

key-decisions:
  - "Two of the seven per-input contradiction checks are structurally unreachable through a schema-valid record: external_target_criteria's schema locks external_target_class to const:BLOCKED and candidates to maxItems:0 (TGT-01's no-target guarantee); component_reuse_matrix const-pins component_count AND pins every component's spec_item to a const tied to its exact array position. Implemented the checks exactly as specified (defense in depth against a future schema loosening), but the grid's own contradictory case for these two inputs observes INPUT_SCHEMA_INVALID, not INPUT_SEMANTICALLY_CONTRADICTORY -- recorded as measured, and the corresponding mutation-kill mutants (M19-23, M19-25) are recorded as kind=surviving rather than forced to pass against a scenario that does not reflect real runtime behavior"
  - "CORRECTED 2026-09-14 (orchestrator measurement + developer ruling 'kill M19-26'): runtime_gap_matrix was originally believed to be a third schema-shadowed input, on the unverified assumption that gap_number is position-pinned the same way component_reuse_matrix's spec_item is. Direct measurement against schemas/demo0_runtime_gap_matrix.schema.json found gap_number is a bare enum:[1,2,3] with no uniqueItems on the gaps array and no per-position const -- only gap_count's own const:3 and the array's minItems/maxItems:3 are locked. A record with gaps[1].gap_number set equal to gaps[0].gap_number (gap numbers [1,1,3]) validates with zero schema errors and IS caught by _runtime_gap_matrix_contradictions's own duplicate-gap_number check. The runtime_gap_matrix contradictory grid case was corrected to build exactly this record (asserting its own schema-validity inline, so the fact cannot silently regress), M19-26 was reclassified from kind=surviving to kind=function, and both RED (check neutralised) and GREEN (real check) were observed before trusting it -- see 19-RED-OBSERVATIONS.md's 'Plan 19-06 correction' section"
  - "control_id_integrity is now also invoked inside load_summary_inputs, ahead of the new full-schema validation, for control_support_matrix specifically -- a genuine regression this plan's own schema-validation addition introduced against three pre-existing plan 19-03 tests (a dropped/duplicated/unknown-ID row also changes len(rows) away from 80, which the matrix schema now also catches, and schema validation ran first). Fixed by running the more specific check first when every row is well-shaped enough to read control_id from; a genuinely malformed row still falls through to the schema check"
  - "_parse_input_bytes (demo0_summary) and _validate_summary_schema (demo0_report) were extracted as their own named functions -- not inlined -- specifically so Task 2's M19-28 and M19-31 mutants could swap exactly one branch via the existing apply_constant_mutant harness, rather than swapping an entire multi-purpose function wholesale. Pure refactors; the full DEMO-0 regression (1068 tests) was unchanged before and after"
  - "The mutation-kill harness's Mutant dataclass gained an optional target_module field (default None meaning hayes_verify.demo0_summary) so M19-30/M19-31 could target hayes_verify.demo0_report's own attributes through the same apply_mutant/observe_red machinery, rather than duplicating the harness for a second module"
  - "message_substring for the new function-kind mutants is always something the killer's own AssertionError message is GUARANTEED to echo back (the input_name or defect-type string literal from the grid test's own assert tuples), never the semantic reason string that fails to appear once a DIFFERENT, earlier-ranked check catches the same corruption under mutation -- discovered empirically via observe_red before trusting any of the thirteen new mutants"

requirements-completed: [TEST-02]

coverage:
  - id: D1
    description: "Every one of the seven summary inputs refuses on each of six defect classes (missing, unparseable, root-not-object, empty-object, schema-invalid-beyond-the-narrow-check, and its own declared semantic contradiction) with its own exact reason on stderr, the refused exit code, and no output file written -- proven against Phase 19's OWN builder, not a Phase 15-18 test"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_refusals.py::test_a_defective_summary_input_is_refused_and_writes_nothing (42 parametrized cases, all pass)"
        status: pass
    human_judgment: false
  - id: D2
    description: "Every declared required field (INPUT_REQUIRED_FIELDS, 31 pointers across the seven inputs) refuses INPUT_REQUIRED_FIELD_ABSENT when removed; where emptiness is not declared permitted, an empty value refuses INPUT_REQUIRED_FIELD_EMPTY; where permitted (candidates, demo_eligible_control_ids), an empty value is accepted and the build succeeds"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_absent_is_refused_and_writes_nothing (31 cases, all pass)"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_empty_is_refused_unless_emptiness_is_permitted (17 cases, all pass)"
        status: pass
    human_judgment: false
  - id: D3
    description: "The report refuses on its own two inputs' defects: a missing/unparseable/schema-invalid/contradictory summary copy (SUMMARY_* reasons, reusing demo0_summary's own schema and _semantic_contradictions), and a missing/empty/digit-carrying/ruling-vocabulary-carrying narrative block (plan 19-05's own reasons)"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_refusals.py::test_a_defective_report_input_is_refused_and_writes_nothing (8 cases, all pass)"
        status: pass
    human_judgment: false
  - id: D4
    description: "The entire 99-case grid was written before any of its satisfying production branches existed and observed a genuine, uncaught collection-level AttributeError against the tracer's loader before implementation began; the two pre-existing tests the section 14 arm map cites (unresolvable-EMS, unknown-control-ID) were independently confirmed already green"
    requirement: TEST-02
    verification:
      - kind: integration
        ref: ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md 'Plan 19-06 Task 1' section, verbatim command and output"
        status: pass
    human_judgment: false
  - id: D5
    description: "The four section 14 arms (malformed registry, missing required source, unknown control ID, unparseable catalog) are each mapped in writing onto Phase 19's real input surface, with every cited case verified collected/existing by test_every_section_fourteen_arm_maps_to_collected_cases"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_refusals.py::test_every_section_fourteen_arm_maps_to_collected_cases"
        status: pass
      - kind: manual_procedural
        ref: ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md section 4.1"
        status: pass
    human_judgment: false
  - id: D6
    description: "Thirteen refusal-branch mutants (M19-19..M19-31) prove no new refusal branch is inert, each genuinely observed RED (or, for two disclosed exceptions, genuinely observed to survive) via observe_red before being trusted, and recorded in the ledger with the registry test enforcing they stay in sync. M19-26 (runtime_gap_matrix) was corrected from an initial, unverified 'surviving' belief to a genuine kill after the orchestrator's direct schema measurement and a developer ruling"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control (31 cases, all pass)"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary_mutation_kills.py::test_the_mutation_ledger_matches_the_registry"
        status: pass
      - kind: integration
        ref: "acceptance command: AUDIT True LEDGER 31 M19-31"
        status: pass
    human_judgment: false
  - id: D7
    description: "The eight prior tests named in this plan's interfaces (Phase 15's population-gate refusal tests and mutation-kill file, Phase 16's authority-population loader test) are audited in writing and found NOT to be what TEST-02 rests on for Phase 19 -- each operates on a different builder's own surface, and none is edited (all three files' last commit remains an ancestor of 1f1d46ed45)"
    requirement: TEST-02
    verification:
      - kind: integration
        ref: "acceptance command: git merge-base --is-ancestor <last-commit> 1f1d46ed45 for all three prior-test files, all exit 0"
        status: pass
      - kind: manual_procedural
        ref: ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md section 4.2"
        status: pass
    human_judgment: false
  - id: D8
    description: "Regression: no existing DEMO-0 or portfolio-gate test broke across either task's commit. 1055 passed after Task 1 (a genuine 3-test regression was found and fixed before that commit), 1068 passed after Task 2; line-length regression gate 8 passed after each task; ruff clean on every edited .py file. Post-close: the M19-26 correction re-ran tests/test_demo0_terminal_refusals.py + tests/test_demo0_summary_mutation_kills.py in full (140 passed) and the line-length gate (8 passed); no full-suite re-run was requested or performed for the correction itself"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --basetemp=.pytest-temp-19"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_terminal_refusals.py tests/test_demo0_summary_mutation_kills.py --basetemp=.pytest-temp-19 (post-correction)"
        status: pass
    human_judgment: false

duration: ~365min
completed: 2026-09-14
status: complete
---

# Phase 19 Plan 06: The Terminal Refusal Grid and Its Mutation Proof Summary

**A 99-case refusal grid proves `demo0_summary` and `demo0_report` refuse every missing, malformed, empty, schema-invalid and semantically-contradictory input against their own seven-artifact surface -- observed RED before any of it existed -- and thirteen mutation kills prove none of the new refusal branches is inert, with two inputs' contradiction checks honestly recorded as schema-shadowed rather than force-passed (a third, initially misjudged the same way, was corrected to a genuine kill after direct measurement).**

## Performance

- **Duration:** ~365 min plus a post-close correction round (session dominated by full DEMO-0
  regressions: three runs at 992s, 1032s and 1289s, plus five mutation-kill runs at
  267s/404s/392s/505s/490s and six grid-only runs at ~126-139s each; all launched
  `run_in_background: true` and polled, per the orchestrator's own note about prior plans'
  watchdog interruptions)
- **Tasks:** 2
- **Files created:** 1 (`tests/test_demo0_terminal_refusals.py`)
- **Files modified:** 7
- **Commits:** 5 (`4c32cf4071`, `6f37513503`, `cb7ed05c46`, `a50960fae5`, plus this correction's
  own docs commit)

## Accomplishments

- **Task 1 -- the refusal grid, written first, observed RED, then satisfied.**
  `tests/test_demo0_terminal_refusals.py` (99 collected cases): a seven-input by six-defect grid
  (`test_a_defective_summary_input_is_refused_and_writes_nothing`, 42 cases), the required-field
  absent/empty edges (`test_a_required_field_that_is_absent_is_refused_and_writes_nothing`
  /`test_a_required_field_that_is_empty_is_refused_unless_emptiness_is_permitted`, 31+17 cases),
  the report's own two-input grid (`test_a_defective_report_input_is_refused_and_writes_nothing`,
  8 cases), the `SECTION_FOURTEEN_ARM_MAP` and its own mapping test. Written completely BEFORE
  `src/hayes_verify/demo0_summary.py`'s Part C additions existed; running it produced a genuine
  collection-level `AttributeError` (recorded verbatim in `19-RED-OBSERVATIONS.md`). Implemented
  `INPUT_ROOT_NOT_OBJECT`, `INPUT_REQUIRED_FIELD_ABSENT`, `INPUT_REQUIRED_FIELD_EMPTY`,
  `INPUT_SCHEMA_INVALID`, `INPUT_DEFECT_ORDER`, `INPUT_SCHEMAS`, `INPUT_REQUIRED_FIELDS`,
  `INPUT_CONTRADICTION_CHECKS` and seven per-input `_..._contradictions` functions, and rewrote
  `load_summary_inputs` to apply the full defect order per input before moving to the next.
  `hayes_verify.demo0_report` gained `SUMMARY_MISSING`/`SUMMARY_UNPARSEABLE`/
  `SUMMARY_SCHEMA_INVALID`/`SUMMARY_SEMANTICALLY_CONTRADICTORY` via a new `load_summary`, reusing
  `demo0_summary.SCHEMA_PATH` and `_semantic_contradictions` rather than retyping either check.
  Fixed a genuine regression the new schema validation introduced against three pre-existing
  plan 19-03 tests (a dropped/duplicated/unknown control-ID row also changes the matrix's own row
  count, which the new schema check now also catches, ahead of `control_id_integrity`'s more
  specific diagnosis) by running `control_id_integrity` first when rows are well-shaped enough to
  check. Regenerated `generated/demo/demo_0_summary.json` and
  `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` -- the only diff was the expected
  `hayes_verify_commit`/`built_at_utc` drift since plan 19-05's last regeneration (373 vs 367
  commits walked), matching override 16's regeneration rule.
- **Task 2 -- mutation kills, the arm mapping, and the prior-test audit.** Thirteen new mutants
  (`M19-19`..`M19-31`) in `tests/test_demo0_summary_mutation_kills.py`, extending the plan 19-04
  harness (`Mutant`, `apply_constant_mutant`, `observe_red`) with a new `target_module` field so
  two mutants (`M19-30`, `M19-31`) could target `hayes_verify.demo0_report`'s own attributes.
  Two mutants (`M19-23`, `M19-25`, over `external_target_criteria`, `component_reuse_matrix`)
  were measured, via `observe_red`, to survive their own named killer -- each of these two
  inputs' committed schema locks exactly the field its contradiction check reads, so the grid's
  own `contradictory` case for these two is already refused as `INPUT_SCHEMA_INVALID` before
  `INPUT_CONTRADICTION_CHECKS` is ever consulted. Recorded as `kind: surviving` in both the
  registry and the ledger, per the plan's own instruction not to force a kill. A third mutant,
  `M19-26` (`runtime_gap_matrix`), was ORIGINALLY classified `kind: surviving` on the same
  unverified assumption -- corrected the same day: the orchestrator measured
  `schemas/demo0_runtime_gap_matrix.schema.json` directly and found `gap_number` is a bare
  `enum: [1, 2, 3]` with no `uniqueItems` on the array and no per-position `const` (only
  `gap_count` itself is locked), so a duplicate `gap_number` IS schema-valid and IS caught by
  `_runtime_gap_matrix_contradictions`. Per the developer's ruling ("kill M19-26"), the
  `runtime_gap_matrix` `contradictory` grid case was rebuilt around exactly that record (with an
  inline schema-validity assertion so the fact cannot silently regress), `M19-26` was
  reclassified `kind: function`, and both RED (with the check neutralised) and GREEN were
  observed before trusting it. `19-RECONCILIATION-DECISIONS.md` section 4 reproduces
  `SECTION_FOURTEEN_ARM_MAP` as a written table (4.1) and audits eight prior tests named in this
  plan's interfaces (4.2), finding none of them is what TEST-02 rests on for Phase 19 -- each
  operates on a different builder's own surface (Phase 15's population gate, Phase 16's
  authority-population loader), and one asserts only the exception TYPE with no reason-string
  check at all. No prior test file was edited (verified: each of the three files' last commit is
  an ancestor of `1f1d46ed45`).

## Task Commits

1. **Task 1: The refusal grid -- written first, observed RED, then satisfied** - `4c32cf4071`
   (feat)
2. **Task 2: Refusal-branch mutation kills, the section 14 arm mapping, and the written audit
   of prior tests** - `6f37513503` (feat)
3. **Plan close (SUMMARY.md)** - `cb7ed05c46` (docs)
4. **Post-close correction: kill M19-26** (orchestrator measurement + developer ruling,
   2026-09-14) - `a50960fae5` (fix)
5. **This SUMMARY correction** - committed alongside this section's own final state (docs)

_Note: both tasks carry `tdd="true"`; this repository's `workflow.tdd_mode` is not configured and
the plan's own frontmatter is `type: execute` (not `type: tdd`), so the formal `gsd_run check
tdd-red-evidence` plan-level gate does not apply -- the same disposition every prior Phase 19
SUMMARY recorded. Task 1's explicit RED-first requirement was followed literally, and the RED
evidence is recorded in `19-RED-OBSERVATIONS.md`; Task 2's thirteen new mutants were each run
through `observe_red` (or, for the two surviving ones, confirmed to NOT raise) before being
trusted, recorded in `19-MUTATION-LEDGER.md`'s Observed RED section. Both tasks' tests and
implementation were written and verified together in a single `feat` commit rather than split
into separate `test`/`feat` commits, matching every prior Phase 19 plan's disposition (no active
plan-level gate requires the split for a task-level, as opposed to plan-level, `tdd="true"`
attribute)._

## Files Created/Modified

- `tests/test_demo0_terminal_refusals.py` - the 99-case refusal grid, `inject`/`inject_field`,
  `run_summary`/`run_report`, `SECTION_FOURTEEN_ARM_MAP`
- `src/hayes_verify/demo0_summary.py` - the full defect-order pipeline in `load_summary_inputs`,
  seven new refusal-reason constants, `INPUT_SCHEMAS`, `INPUT_REQUIRED_FIELDS`,
  `INPUT_CONTRADICTION_CHECKS`, seven `_..._contradictions` functions, `_required_field_defects`,
  `_validate_input_schema`, `_parse_input_bytes`, the `control_id_integrity` ordering fix
- `src/hayes_verify/demo0_report.py` - `load_summary`, `_validate_summary_schema`, four new
  `SUMMARY_*` refusal-reason constants
- `tests/test_demo0_summary_mutation_kills.py` - thirteen new mutants M19-19..M19-31, the
  `target_module` field, the `surviving`-kind branch in the generic dispatcher test
- `generated/demo/demo_0_summary.json` - regenerated (volatile-field drift only)
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` - regenerated (volatile-field drift
  only, override 16's regeneration rule)
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` - new
  section "Plan 19-06 Task 1"
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md` - rows
  M19-19..M19-31, their "what each mutant simulates" prose, and the Observed RED section
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md`
  - section 4 appended (append-only; sections 1-3 unchanged)

## Decisions Made

See `key-decisions` in the frontmatter for the six decisions made during execution (the two
schema-shadowed contradiction checks and their disclosed `surviving` mutant classification, the
orchestrator-measured, developer-ruled correction of `M19-26` from a mistaken `surviving` belief
to a genuine kill, the `control_id_integrity` ordering fix for a genuine regression, the two
extracted helper functions, the `target_module` harness field, and the message-substring
selection discipline).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] The new per-input schema validation regressed three pre-existing plan 19-03
control-ID tests**
- **Found during:** Task 1, first full regression run after implementing Part C
- **Issue:** `load_summary_inputs`'s new full-schema-validation step for `control_support_matrix`
  now also enforces the matrix's own row-count/shape constraints. A dropped, duplicated, or
  unknown-control-ID row also changes `len(rows)` away from 80 (or introduces a schema-pattern
  edge), so the new schema check intercepted these three scenarios with a generic
  `INPUT_SCHEMA_INVALID` before `control_id_integrity`'s own, more specific
  `CONTROL_ID_DUPLICATED`/`CONTROL_ID_UNKNOWN`/`CONTROL_ID_NOT_COVERED` diagnosis ever ran --
  breaking `tests/test_demo0_summary.py::test_an_unknown_control_id_is_refused`,
  `::test_a_dropped_control_id_is_refused`, and `::test_a_duplicated_row_control_id_is_refused`
  (all three unmodified plan 19-03 tests).
- **Fix:** `load_summary_inputs` now calls `control_id_integrity` for `control_support_matrix`
  immediately after the required-field check and BEFORE the full schema-validation step, but only
  when every row is well-shaped enough to read `control_id` from (a genuinely malformed row still
  falls through to the schema check instead of a `KeyError`).
- **Files modified:** `src/hayes_verify/demo0_summary.py`
- **Verification:** all three previously-broken tests pass; the full 1068-test regression re-run
  afterward showed 0 failed
- **Committed in:** `4c32cf4071` (Task 1 commit)

**2. [Rule 3 - Blocking] `ISC004` unparenthesized implicit string concatenation in
`SECTION_FOURTEEN_ARM_MAP`'s original hand-written form**
- **Found during:** Task 1, first `ruff check` after writing the grid file
- **Issue:** Several multi-line string-literal concatenations inside the arm-map tuple literals
  triggered ruff's `ISC004` (ambiguous with a missing comma).
- **Fix:** Extracted a `_grid_case_id(name, defect)` helper and rewrote the arm map to call it,
  eliminating the concatenation entirely.
- **Files modified:** `tests/test_demo0_terminal_refusals.py`
- **Verification:** `ruff check` exits 0; `tests/test_lint_line_length_regression.py` (8 tests)
  passes
- **Committed in:** `4c32cf4071` (Task 1 commit)

**3. [Rule 1 - Bug] `output_exists` was trivially true for every summary-refusal grid case**
- **Found during:** Task 1, first grid run
- **Issue:** `_copy_inputs`'s original form also copied the committed `demo_0_summary.json` into
  `tmp_path/generated/demo/` -- the exact path `run_summary`'s `--output` writes to -- so
  `output_path.is_file()` was always `True` regardless of whether `main()` actually wrote
  anything, making every case's `assert not output_exists` fail even when the refusal itself was
  correct.
- **Fix:** `_copy_inputs` no longer copies `demo_0_summary.json`; a new `_copy_report_summary`
  helper adds it only for report-grid cases (which need it as an INPUT, never an output).
- **Files modified:** `tests/test_demo0_terminal_refusals.py`
- **Verification:** the grid's `output_exists` assertions now correctly distinguish refused-and-
  wrote-nothing from accepted-and-wrote
- **Committed in:** `4c32cf4071` (Task 1 commit)

**4. [Rule 1 - Bug] Three `contradictory`-defect injectors tripped schema validation before
reaching the intended contradiction check**
- **Found during:** Task 1, second full grid run
- **Issue:** The initial injectors for `authority_record` (flip `DEMO_0_STATUS` to `BLOCKED`) and
  `execution_path_reconciliation` (flip `generic_cli_demo_ready`) each also broke a SEPARATE
  schema-level `if`/`then` constraint the same field participates in (`BLOCKED` requires an empty
  `VALIDATED_CONTROL_IDS` and a non-null `BLOCKING_REASON`; `generic_cli_demo_ready=True` requires
  an empty `published_gap`), so both cases observed `INPUT_SCHEMA_INVALID` instead of the intended
  `INPUT_SEMANTICALLY_CONTRADICTORY`.
- **Fix:** `authority_record`'s injector now reverses `VALIDATED_CONTROL_IDS`' order (schema has
  no ordering constraint, but the contradiction check's exact-list-equality does notice);
  `execution_path_reconciliation`'s injector now sets every `answers[].answer` to its
  `DEMO_READY_ANSWERS` value while leaving the top-level `generic_cli_demo_ready` (and the
  schema-tied `published_gap`) untouched, so only the recomputed value disagrees.
- **Files modified:** `tests/test_demo0_terminal_refusals.py`
- **Verification:** both cases now observe `INPUT_SEMANTICALLY_CONTRADICTORY`; at this point in
  Task 1, the remaining three inputs (`external_target_criteria`, `component_reuse_matrix`,
  `runtime_gap_matrix`) were believed to have NO schema-compatible way to trip their own declared
  contradiction at all -- documented as a disclosed exception in the module docstring and in
  Deviations item 6 below. That belief was later corrected for `runtime_gap_matrix` specifically
  (see Deviation item 8) -- only `external_target_criteria` and `component_reuse_matrix` are
  genuinely irreducible
- **Committed in:** `4c32cf4071` (Task 1 commit)

**5. [Rule 3 - Blocking] `RET501`/`PLR1711` on an explicit `return None`**
- **Found during:** Task 2, `ruff check` after writing the thirteen new mutants
- **Issue:** `_control_id_integrity_noop`'s `return None` was flagged as both an unnecessary
  explicit `None` return and a useless trailing `return`.
- **Fix:** Removed the `return None` line.
- **Files modified:** `tests/test_demo0_summary_mutation_kills.py`
- **Verification:** `ruff check` exits 0
- **Committed in:** `6f37513503` (Task 2 commit)

### Disclosed (not bugs, but scope/design notes)

**6. Two per-input contradiction checks are structurally unreachable via a schema-valid record
(CORRECTED 2026-09-14 -- see item 8 below).** `_external_target_criteria_contradictions` and
`_component_reuse_matrix_contradictions` are each implemented exactly as plan 19-06 Task 1
specifies. For both inputs, the committed schema independently locks every field the check reads
(`external_target_class` `const`, `candidates` `maxItems: 0`; `component_count` `const`, plus
each component's `spec_item` `const`-pinned to its own array position) -- so any record that
would trip the contradiction check is ALSO schema-invalid, and `INPUT_DEFECT_ORDER` ranks schema
validation first. The grid's own `contradictory` case for these two inputs therefore observes
`INPUT_SCHEMA_INVALID`, and the corresponding mutation-kill mutants (`M19-23`, `M19-25`) are
recorded `kind: surviving` rather than force-passed against a fabricated scenario. This is
disclosed, not hidden, per CLAUDE.md's own rule that a claimed control must be shown to fire, not
merely asserted -- see the module docstring of `tests/test_demo0_terminal_refusals.py` and
`19-MUTATION-LEDGER.md`'s "What each mutant simulates" section for the full reasoning.

_This item originally also named `runtime_gap_matrix`/`M19-26` as a third schema-shadowed,
surviving case. That was an unverified assumption (that `gap_number` is position-pinned the same
way `component_reuse_matrix`'s `spec_item` is) that turned out to be wrong -- see item 8._

**7. `src/hayes_verify/demo0_summary.py` and `src/hayes_verify/demo0_report.py` were touched again
in Task 2's commit, outside that task's declared file set.** `_parse_input_bytes` (M19-28's
target) and `_validate_summary_schema` (M19-31's target) were extracted as their own named
functions specifically so the mutation-kill harness's existing `apply_constant_mutant` mechanism
could swap exactly one branch each, rather than swapping either multi-purpose function wholesale.
Both are pure refactors -- no behavior changed, confirmed by the unchanged 1068-passed full
regression before and after.

**8. [Correction] `runtime_gap_matrix`'s `contradictory` case was misjudged as schema-shadowed;
corrected to a genuine kill.** Found by the orchestrator's own direct measurement (not by this
executor), reported after this plan's first two commits (`4c32cf4071`, `6f37513503`) had already
landed. Deviation items 4 and 6 above, and the original `19-MUTATION-LEDGER.md`/
`tests/test_demo0_terminal_refusals.py` text, assumed `gap_number` is position-pinned by a
per-index `const` the same way `component_reuse_matrix`'s `spec_item` is. The orchestrator ran
`Draft202012Validator` directly against `schemas/demo0_runtime_gap_matrix.schema.json` with
`gaps[1].gap_number` set equal to `gaps[0].gap_number` (gap numbers `[1, 1, 3]`) and measured
**zero schema errors**: `gap_number` is a bare `enum: [1, 2, 3]`, the `gaps` array carries no
`uniqueItems`, and the schema's only per-array-position behavior is the `if gap_number == 3` arm
requiring two additional fields -- nothing about position 0 or 1 specifically. That record IS
caught by `_runtime_gap_matrix_contradictions`'s own duplicate-`gap_number` check
(`gaps has a duplicate gap_number: [1]`). The developer's ruling, relayed by the orchestrator from
its own `AskUserQuestion` result on 2026-09-14: "Resume 19-06, kill M19-26 (Recommended)".
- **Fix:** `tests/test_demo0_terminal_refusals.py`'s `runtime_gap_matrix` branch of
  `_apply_contradictory` now builds the duplicate-`gap_number` record above instead of
  incrementing `gap_count`, with an inline `_assert_schema_valid` call so this fact cannot
  silently regress; `_CONTRADICTORY_REASON_OVERRIDE`'s `runtime_gap_matrix` entry was removed.
  `tests/test_demo0_summary_mutation_kills.py`'s `M19-26` `Mutant` entry changed from
  `kind: "surviving"` to `kind: "function"` with `message_substring: "runtime_gap_matrix"`; the
  pinned `surviving` count assertion changed from 3 to 2 and `function` from 12 to 13.
  `19-MUTATION-LEDGER.md`'s `M19-26` row, its "what each mutant simulates" prose, and its Observed
  RED section were all corrected to match. `19-RED-OBSERVATIONS.md` gained a new "Plan 19-06
  correction" section with the verbatim RED (check neutralised, build succeeds instead of
  refusing) and GREEN (real check, `1 passed`) evidence, observed via `observe_red('M19-26')`
  before trusting the corrected case.
- **Files modified:** `tests/test_demo0_terminal_refusals.py`,
  `tests/test_demo0_summary_mutation_kills.py`, `19-MUTATION-LEDGER.md`,
  `19-RED-OBSERVATIONS.md`, and this SUMMARY (items 4, 6 above, this item, and the frontmatter/
  coverage/counts throughout)
- **Verification:** `tests/test_demo0_terminal_refusals.py` (99 cases) and
  `tests/test_demo0_summary_mutation_kills.py` (31 registered mutants, 41 total tests) both pass
  in full; the line-length regression gate (8 tests) and `ruff check` both pass; `19-RECONCILIATION
  -DECISIONS.md` section 4 does not name `M19-26`/`runtime_gap_matrix` as unreachable anywhere, so
  no correction was needed there
- **Committed in:** see Task Commits below

---

**Total deviations:** 5 auto-fixed (2 bugs, 3 blocking) plus 3 disclosed scope notes (one of which
is itself a correction of an earlier disclosed note).
**Impact:** All five auto-fixes were necessary for the plan's own stated behavior and lint gates
to hold; none expanded scope beyond what Task 1/Task 2 already declared in substance. The three
disclosed notes document, rather than hide, genuine structural findings, file-set additions, and
(item 8) a measurement correction to an earlier finding.

## Issues Encountered

- **Three full DEMO-0 regressions, watched via background polling.** All three
  `tests/test_portfolio_enforced_claim_gate.py` + `tests/test_demo0_*.py` runs (992s before the
  control-ID fix, 1032s after it, 1289s after Task 2) were launched with `run_in_background:
  true`, output redirected to a log file, and polled with repeated short `ps`/`tail` calls rather
  than blocking the tool call itself -- per the orchestrator's own note about prior plans'
  watchdog interruptions on multi-minute runs. No second pytest process was ever started against
  `.pytest-temp-19` while a background run was alive.
- **The PUSHES/MERGES commit walk makes every full `demo0_summary` build slow (~1 minute).**
  Confirmed empirically: five of the thirteen new mutants (`M19-19`..`M19-22`, `M19-24`) disable a
  check early enough that the mutated build proceeds all the way through a real, successful write
  -- meaning their `observe_red` and generic-dispatcher-test calls each cost the full walk once.
  Accepted as necessary to genuinely prove these five mutants' effect, rather than assumed.
- None beyond the five auto-fixed deviations above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Both DEMO-0 builders now refuse fully against their own seven-input (and, for the report,
  summary-plus-narrative) surface, with 99 collected grid cases and 31 total ledgered mutants
  (18 from plan 19-04, 13 from this plan) proving no refusal branch introduced across Phase 19 is
  inert -- except the two disclosed, schema-shadowed exceptions (`external_target_criteria`,
  `component_reuse_matrix`), which are load-bearing information for any later plan touching
  either input's own schema: loosening the locked constant/position those schemas currently
  enforce would make the corresponding contradiction check newly reachable, and its mutant should
  then be reclassified from `surviving` to a genuine kill -- exactly what happened to
  `runtime_gap_matrix`/`M19-26` this same session, once measurement (not assumption) showed its
  schema does not actually lock `gap_number`.
- `INPUT_REQUIRED_FIELDS` and `INPUT_CONTRADICTION_CHECKS` are the two tables a later plan adding
  a new required field or a new per-input semantic check should extend; both are declared,
  narrow, and independent of the full JSON Schema layer.
- No blockers. `.planning/STATE.md`, `.planning/ROADMAP.md`, and `.planning/REQUIREMENTS.md` were
  not touched by this plan, per repository override 7 and this execution's explicit instruction --
  the orchestrator owns those writes at phase close. No `state.*` helper, `roadmap.*` mutator,
  `requirements.mark-complete`, or `phase.complete` was called. No piped pytest judgement was used
  to determine pass/fail (pytest's own summary line was read from the redirected log file in
  every case). No full-suite run was performed (that belongs to plan `19-09` alone, per override
  3) -- all three regressions were scoped to `tests/test_portfolio_enforced_claim_gate.py` plus
  every `tests/test_demo0_*.py`. The closed Phase 15-18 surface (`demo0_git_reader.py`,
  `stream_git_object_provider.py`, and their pinned tests, plus this plan's own three audited
  prior-test files) is unchanged (`git log --oneline 1f1d46ed45..HEAD -- <those paths>` prints
  nothing for the git_reader/stream_git_object_provider set; the three audited files' own last
  commits are independently confirmed ancestors of `1f1d46ed45`). Nothing in `../ems` was written,
  staged, fetched, or configured. No checkpoint was presented, ruled on, or auto-approved.

## Self-Check: PASSED

- `tests/test_demo0_terminal_refusals.py` FOUND
- `src/hayes_verify/demo0_summary.py` FOUND
- `src/hayes_verify/demo0_report.py` FOUND
- `tests/test_demo0_summary_mutation_kills.py` FOUND
- `generated/demo/demo_0_summary.json` FOUND
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md` FOUND
- Commit `4c32cf4071` FOUND in `git log --oneline --all`
- Commit `6f37513503` FOUND in `git log --oneline --all`
- Commit `cb7ed05c46` FOUND in `git log --oneline --all`
- Commit `a50960fae5` FOUND in `git log --oneline --all`
- `git show --name-status --format= HEAD~1` (Task 2 commit, `6f37513503`) lists exactly five
  files, no deletions; Task 1 commit (`4c32cf4071`) lists exactly six files, no deletions; the
  `a50960fae5` correction commit lists exactly four files, no deletions
- CR bytes confirmed 0 in every file this plan wrote or modified, including this correction round
- `git status --porcelain --untracked-files=no` after both commits shows only the pre-existing,
  unrelated Wave 2D modifications (`examples/pilot_request.json`,
  `generated/wave2d/evaluator-expansion/*`, `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`,
  `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py`)
  -- none of this plan's own paths
- `git merge-base --is-ancestor <last-commit> 1f1d46ed45` exits 0 for all three audited prior-test
  files (`tests/test_demo0_population_gate.py`, `tests/test_demo0_population_gate_mutation_kills.py`,
  `tests/test_demo0_control_support_matrix.py`)

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-14*
