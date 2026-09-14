---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 01
subsystem: reconciliation-tooling
tags: [jsonschema, demo0, terminal-gate, no-ruling-guard, phase-19]

requires:
  - phase: 15-authority-resolution-discovery
    provides: demo_0_authority_record.json, demo0_component_discovery, demo0_git_reader
  - phase: 16-control-support-matrix
    provides: demo_0_control_support_matrix.json (80-row matrix, derived_counts, validation)
  - phase: 17-execution-path-external-target-reconciliation
    provides: demo_0_execution_path_reconciliation.json, demo_0_external_target_criteria.json, demo_0_evaluator_code_manifest.json, the tracked-closure and manifest-check functions
  - phase: 18-aa4-reuse-runtime-gap-classification
    provides: demo_0_component_reuse_matrix.json, demo_0_runtime_gap_matrix.json
provides:
  - "hayes_verify.demo0_summary: builds generated/demo/demo_0_summary.json from the seven closed-phase inputs plus two live Git identity reads"
  - "hayes_verify.demo0_report: builds docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md, a fifteen-section report generated from the spec and the summary, with three merged narrative blocks"
  - "schemas/demo0_summary.schema.json: structurally reached-not-performed gate record, no field a ruling could occupy"
  - "The enforced-claim gate widened to twenty swept modules"
affects: [19-02, 19-03, 19-04, 19-05, 19-06, 19-07, 19-08, 19-09]

actuals:
  tokens: 32645
  tasks: 2
  commits: 2
  plan_head_before: 06df1e406715ae77a4afa93a8cbd1534cbc132a5

tech-stack:
  added: []
  patterns:
    - "Load order is refusal order: REQUIRED_INPUTS is one ordered tuple; a missing/unparseable input refuses before any derivation runs (D19-07)"
    - "Total state-to-list mapping over MACHINE_SUPPORT_STATES x (True, False), 18 entries, with a REFUSE_CONTRADICTION sentinel for every (state, True) except (MACHINE_READY, True) -- D19-31/D19-32/D19-34"
    - "Writer runs three independent guards in order -- schema validation, cross-field re-derivation, ruling-vocabulary sweep -- and writes only when all three are empty"
    - "Report content mapping is keyed by spec section ordinal, but the section headings themselves are parsed from spec text, never retyped (D19-01)"

key-files:
  created:
    - src/hayes_verify/demo0_summary.py
    - src/hayes_verify/demo0_report.py
    - schemas/demo0_summary.schema.json
    - docs/demo/DEMO_0_REPORT_NARRATIVE.json
    - docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md
    - generated/demo/demo_0_summary.json
    - tests/test_demo0_summary_schema.py
    - tests/test_demo0_terminal_gate_no_ruling.py
    - tests/test_demo0_summary.py
    - tests/test_demo0_report.py
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md
  modified:
    - tests/test_portfolio_enforced_claim_gate.py

key-decisions:
  - "Measured DEMO_0_STATUS=BLOCKED, BLOCKING_REASON=LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED, matching the plan's pre-registered prediction exactly -- SOURCE_CONTROL_SEMANTICS_CHANGED measured 0 via Phase 17's two re-run checks, so the first firing precedence arm is the second counter's UNRESOLVED state"
  - "reconciliation_evidence.ems_identity uses the key phase_fifteen_record (per plan text), not phase_fifteen -- the schema was corrected to match the Python code rather than the other way around"
  - "The report does not regenerate when only Task 2's writer guards were added to demo0_summary.py -- docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md is not in Task 2's declared file set, so it was reverted to its Task 1 committed bytes rather than re-committed with a shifted hayes_verify_commit citation"
  - "partition_mapping's per-entry list field carries the actual control IDs in that (state, eligibility) bucket, not a list-name string -- Claude's discretion within D19-32's declared-mapping requirement"

requirements-completed: [OUT-01, OUT-02, OUT-03, OUT-04, AUTH-01]

coverage:
  - id: D1
    description: "One command builds generated/demo/demo_0_summary.json from the seven inputs plus two live Git identity reads; DEMO_0_STATUS/BLOCKING_REASON/CONTROL_POPULATION/the five counters/NEXT_GATE match the plan's pre-registered prediction exactly"
    requirement: OUT-03
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo0_summary"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_summary.py::test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery"
        status: pass
    human_judgment: false
  - id: D2
    description: "A second command builds the fifteen-section report at the spec's own path, generated skeleton from parsed spec titles, three digit-free narrative blocks merged in, every quantitative claim inline-cited"
    requirement: OUT-01
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo0_report"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_report.py::test_the_report_module_does_not_perturb_phase_fifteen_component_discovery"
        status: pass
    human_judgment: false
  - id: D3
    description: "The gate record is reached-and-not-performed by schema construction (no field a ruling could occupy), and no string in the committed summary carries ruling vocabulary, with the sweep proven non-vacuous across three container shapes"
    requirement: OUT-04
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary_schema.py::test_a_ruling_key_is_rejected_in_the_next_gate_record"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_gate_no_ruling.py::test_the_ruling_vocabulary_sweep_fires_on_an_injected_ruling"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_terminal_gate_no_ruling.py::test_the_writer_refuses_a_summary_carrying_ruling_vocabulary"
        status: pass
    human_judgment: false
  - id: D4
    description: "The enforced-claim gate covers both new demo0_* modules, widened from 18 to 20 swept module files in the same commit that adds them"
    verification:
      - kind: unit
        ref: "tests/test_portfolio_enforced_claim_gate.py::test_the_swept_module_surface_equals_the_declared_eight_modules"
        status: pass
    human_judgment: false
  - id: D5
    description: "Regression: no existing DEMO-0 test broke. 810 passed after Task 1, 852 passed after Task 2 (tests/test_portfolio_enforced_claim_gate.py plus every tests/test_demo0_*.py); line-length regression gate 8 passed"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --basetemp=.pytest-temp-19"
        status: pass
    human_judgment: false

duration: 83min
completed: 2026-09-14
status: complete
---

# Phase 19 Plan 01: Tracer -- Summary and Report Tooling, and the No-Ruling Gate Summary

**Two CLIs (`demo0_summary`, `demo0_report`) that turn seven closed-phase artifacts plus two live
Git reads into a fifteen-section report and a schema-locked summary whose gate record structurally
cannot carry a ruling -- measured terminal state `BLOCKED` / `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`,
exactly matching the plan's pre-registered prediction.**

## Performance

- **Duration:** ~83 min (session included one watchdog interruption after Task 1's tests file
  edits; resumed and continued from the same working tree, per the orchestrator's instruction)
- **Tasks:** 2
- **Files created:** 11
- **Files modified:** 1 (`tests/test_portfolio_enforced_claim_gate.py`)
- **Commits:** 2 (`30e3f25a4b`, `449db556ea`)

## Accomplishments

- `src/hayes_verify/demo0_summary.py`: loads the seven `generated/demo/demo_0_*.json` inputs in
  a fixed refusal order, re-measures both repository identities through `demo0_git_reader`,
  re-runs Phase 17's two existing checks for `SOURCE_CONTROL_SEMANTICS_CHANGED` (measured `0`),
  derives every § 13 list/count, the § 17 terminal predicate, and the § 18 gate record, and writes
  `generated/demo/demo_0_summary.json` only after schema validation, cross-field re-derivation,
  and a ruling-vocabulary sweep all pass empty.
- `src/hayes_verify/demo0_report.py`: parses the spec's own fifteen section-13 titles (never
  retyped), builds a generated skeleton with inline `**value** (source: path#pointer)` citations
  for thirteen of the fifteen sections, and merges three digit-free narrative blocks from
  `docs/demo/DEMO_0_REPORT_NARRATIVE.json` after sections 3, 13 and 15.
- `schemas/demo0_summary.schema.json`: Draft 2020-12, `additionalProperties: false` at every
  object level, `next_gate_record`'s every string-typed property carries `const`/`enum`/`pattern`
  -- proven by a dedicated schema-subtree walk test, not merely asserted.
- `tests/test_portfolio_enforced_claim_gate.py`: `demo0_summary` and `demo0_report` added to the
  swept-module surface; both `== 18` literals (and their f-string messages) moved to `== 20` in
  the same commit.
- Measured terminal state, recorded against the plan's pre-registered prediction: `DEMO_0_STATUS
  BLOCKED`, `BLOCKING_REASON LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`, `CONTROL_POPULATION 80_OF_80`,
  `human_review_control_ids` 5 (`EMS-CTRL-001, -007, -024, -051, -054`), `unsupported_for_demo` 80,
  `reusable_aa4_components` 5, `next_specifications` 9 -- an exact match to the plan's
  `must_haves.truths` prediction.

## Task Commits

1. **Task 1: Tracer -- seven inputs to a written summary to a fifteen-section report** -
   `30e3f25a4b` (feat)
2. **Task 2: The summary schema, a gate record no ruling can occupy, the ruling-vocabulary
   sweep, and the per-module discovery guards** - `449db556ea` (feat)

_Note: Task 2 carries `tdd="true"`; this repository's `workflow.tdd_mode` is not configured and
the plan's own frontmatter is `type: execute` (not `type: tdd`), so the formal `gsd_run check
tdd-red-evidence` plan-level gate does not apply here. The task's one explicit RED requirement --
"observed RED first" for `ruling_vocabulary_hits`'s non-vacuity leg -- was followed literally: the
function was run uncaught against the real committed summary with an injected ruling, across all
three container shapes, before the corresponding pytest assertions were written or trusted. That
command and its verbatim output are recorded in `19-RED-OBSERVATIONS.md`. The remaining Task 2
tests (schema negative controls, discovery guards) were written and implemented together as a
single `feat` commit rather than split into separate `test`/`feat` commits, since no active gate
requires the split for a task-level (as opposed to plan-level) `tdd="true"` attribute. Flagged
here per the executor's own deviation-honesty requirement._

## Files Created/Modified

- `src/hayes_verify/demo0_summary.py` - the summary builder, its writer guards, and the CLI (966 lines)
- `src/hayes_verify/demo0_report.py` - the report builder and its CLI (383 lines)
- `schemas/demo0_summary.schema.json` - the summary schema (466 lines)
- `docs/demo/DEMO_0_REPORT_NARRATIVE.json` - the three authored, digit-free narrative blocks
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` - the committed report (Task 1 build)
- `generated/demo/demo_0_summary.json` - the committed summary (Task 2 build, guards enforced)
- `tests/test_demo0_summary_schema.py` - twelve schema negative-control tests
- `tests/test_demo0_terminal_gate_no_ruling.py` - the six no-ruling tests
- `tests/test_demo0_summary.py` - discovery-perturbation and import-closure guards for the summary module
- `tests/test_demo0_report.py` - discovery-perturbation guard for the report module
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` - the ruling-vocabulary sweep's non-vacuity RED
- `tests/test_portfolio_enforced_claim_gate.py` - swept-module surface widened 18 -> 20

## Decisions Made

- **`phase_fifteen_record` key naming.** The schema was drafted first with `phase_fifteen`
  (matching `ems_identity_comparison`'s per-field shape) and then corrected to
  `phase_fifteen_record` once cross-checked against the plan's own literal text and the Python
  code's actual key -- the plan text is authoritative here, not the schema author's first guess.
- **`filtered_path_patterns` listified before schema validation.** `demo0_git_reader` returns this
  field as a `tuple`; jsonschema's Python-side `type: array` check requires a `list`, so
  `_ems_identity_for_evidence` now converts it explicitly rather than relying on JSON
  serialization to paper over the type difference before validation ever runs.
- **The report is not touched by Task 2.** Regenerating it after Task 2's writer-guard change
  would have shifted its `hayes_verify_commit` citation to a value outside Task 2's declared
  `<files>` list, which would have broken override 16's porcelain check. It was reverted to its
  Task 1 committed bytes with `git checkout --` on that one path.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `filtered_path_patterns` tuple failed schema type validation**
- **Found during:** Task 2, first CLI regeneration after adding the schema-validation guard
- **Issue:** `resolve_repository_identity`'s `filtered_path_patterns` is a Python `tuple`;
  `Draft202012Validator` rejects it against `"type": "array"` because it checks `isinstance(...,
  list)`, not `Sequence`
- **Fix:** `_ems_identity_for_evidence` now converts `filtered_path_patterns` to a `list` before
  the identity dict is embedded in `reconciliation_evidence`
- **Files modified:** `src/hayes_verify/demo0_summary.py`
- **Verification:** `write_summary` succeeds; schema validation reports zero errors
- **Committed in:** `449db556ea` (Task 2 commit)

**2. [Rule 3 - Blocking] The second `== 18` literal in the enforced-claim gate file**
- **Found during:** Task 1, widening the swept-module surface
- **Issue:** The plan's `<interfaces>` section named only line 208's `== 18` assertion (accurate
  at planning time); a second, independent `== 18` assertion in
  `test_every_claimed_module_level_constant_names_a_test_that_reads_it` also compares against
  `_swept_module_files()`'s length and would have failed once the surface widened to 20
- **Fix:** Moved both the assertion and its f-string message to `== 20`, and added a matching
  docstring narration sentence in the same style as the primary test's
- **Files modified:** `tests/test_portfolio_enforced_claim_gate.py`
- **Verification:** `tests/test_portfolio_enforced_claim_gate.py` collects and passes in full
- **Committed in:** `30e3f25a4b` (Task 1 commit)

---

**Total deviations:** 2 auto-fixed (1 bug, 1 blocking). **Impact:** Both were necessary for the
CLI and the widened gate to function; neither expanded scope beyond what Task 1/Task 2 already
declared.

## Issues Encountered

- **Background pytest watchdog interruption.** The orchestrator's stream watchdog killed the prior
  execution attempt after 600s of apparent silence while a large regression run (810 tests, ~8.4
  min) was legitimately still executing in the background. No commits existed at that point. This
  execution avoided the recurrence by running every multi-minute pytest invocation via
  `run_in_background: true` with output redirected to a file, polling the file rather than
  blocking in the foreground.
- **None** beyond the two auto-fixed deviations above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- The tracer proves the full path end to end: seven inputs -> summary -> report, with the gate
  record structurally unable to carry a ruling and a working ruling-vocabulary sweep.
- Plan `19-02` picks up the four still-`UNRESOLVED` counters
  (`LIVE_ASSESSMENTS_EXECUTED`, `EXTERNAL_REPOSITORIES_MODIFIED`, `PUSHES`, `MERGES`) with its own
  rung-1 evidence audit -- the ladder structure built here (`measure_counters`,
  `COUNTER_EVIDENCE_NOT_YET_AUDITED`) is final and is not expected to change shape.
- No blockers. `STATE.md`, `ROADMAP.md` and `.planning/REQUIREMENTS.md` were intentionally left
  untouched per this plan's repository overrides 7 and this execution's explicit instruction --
  the orchestrator owns those writes at phase close.

## Self-Check: PASSED

- `src/hayes_verify/demo0_summary.py` FOUND
- `src/hayes_verify/demo0_report.py` FOUND
- `schemas/demo0_summary.schema.json` FOUND
- `docs/demo/DEMO_0_REPORT_NARRATIVE.json` FOUND
- `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` FOUND
- `generated/demo/demo_0_summary.json` FOUND
- `tests/test_demo0_summary_schema.py` FOUND
- `tests/test_demo0_terminal_gate_no_ruling.py` FOUND
- `tests/test_demo0_summary.py` FOUND
- `tests/test_demo0_report.py` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` FOUND
- Commit `30e3f25a4b` FOUND in `git log --oneline --all`
- Commit `449db556ea` FOUND in `git log --oneline --all`

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-14*
