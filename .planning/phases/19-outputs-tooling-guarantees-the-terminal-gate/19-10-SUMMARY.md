---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 10
subsystem: reconciliation-tooling
tags: [demo0-summary, cr-02, terminal-refusal-grid, mutation-testing, null-legitimacy-audit, gap-closure]

requires:
  - phase: 19-06
    provides: tests/test_demo0_terminal_refusals.py's refusal grid shape (inject_field, run_summary, SECTION_FOURTEEN_ARM_MAP), tests/test_demo0_summary_mutation_kills.py's harness (Mutant, apply_constant_mutant, observe_red, LEDGER_PATH), 19-MUTATION-LEDGER.md (M19-01..M19-31)
  - phase: 19-01
    provides: hayes_verify.demo0_summary (INPUT_REQUIRED_FIELDS, _is_empty_value, _required_field_defects, _validate_input_schema, load_summary_inputs, main)
provides:
  - "CR-02 closed: a present null at any of the 31 declared required-field pointers, and a non-list evaluator_code_manifest.files, are refused before anything is written -- except the one audited legitimate null (authority_record's /ems/latest_tag, D15-18, a tagless repository)"
  - "hayes_verify.demo0_summary: INPUT_NULL_PERMITTED_POINTERS (new), _evaluator_code_manifest_structure_problems (extracted, now refuses non-list files), _is_empty_value (None now empty), _required_field_defects (consults both), _validate_input_schema (delegates the schema-less branch by module-global name)"
  - "tests/test_demo0_terminal_refusals.py: 37 new grid nodes -- 31 null-field cases, 5 non-list-files cases, 1 schema-measured null-permission pin -- inserted alongside the 99 existing cases (136 total), plus a new SECTION_FOURTEEN_ARM_MAP entry"
  - "tests/test_demo0_summary_mutation_kills.py: M19-32..M19-34, three genuine (kind: function) mutation kills proving the null check, the non-list-files check and the null-permitted exception are none of them inert"
  - "19-RECONCILIATION-DECISIONS.md section 5: the written null-legitimacy audit (5.1, 31 pointer rows) and the section 14 malformed-registry arm addendum (5.2)"
affects: [19-11, 19-12, 19-13]

actuals:
  tokens: 12203
  tasks: 2
  commits: 2
  plan_head_before: 0c02a69a82

tech-stack:
  added: []
  patterns:
    - "A present null is refused through the SAME _is_empty_value gate as an empty string/list/dict, never a second independent null check -- so a single mutant (M19-32) proves the null branch is not inert, and an empty_permitted pointer is never null-permitted merely because it is empty-permitted (empty_permitted admits [] and never None)"
    - "A schema-less input's structural check (_evaluator_code_manifest_structure_problems) is extracted as its own named function specifically so a later plan's mutation-kill harness can swap exactly that one branch via apply_constant_mutant, not the whole of _validate_input_schema"
    - "The null-legitimacy audit (which pointers may measure a genuine null) is written and measured BEFORE any implementation line changes it governs -- the audit becomes the fix's own inline comment citation, not the reverse"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_summary.py
    - tests/test_demo0_terminal_refusals.py
    - tests/test_demo0_summary_mutation_kills.py
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md

key-decisions:
  - "The null-legitimacy audit (section 5.1) was measured before any implementation edit, against the unmodified module at HEAD d626dcdc6b: for all 31 declared (input, pointer) pairs, only authority_record's /ems/latest_tag accepts a null under its own JSON Schema (jsonschema.Draft202012Validator, zero errors) or, for the two schema-less evaluator_code_manifest pointers, under their producer's own writer code (no null-producing path). The measurement matched this plan's own pre-registered prediction exactly -- no override-15 disagreement to record."
  - "empty_permitted never extends to None: D19-27 declared an empty CONTAINER ([] at /candidates and /derived_counts/demo_eligible_control_ids) a measured result because 0 is an output, but a null is not an empty container and both schemas measurably reject it -- so _required_field_defects refuses a present null at an empty_permitted pointer unless that exact pointer is separately declared in INPUT_NULL_PERMITTED_POINTERS."
  - "The out-of-scope file_count: 11.0 finding (11.0 != 11 evaluates False in Python, so a float file_count silently passes the contradiction check) was measured against the unfixed module and recorded in section 5.1, per this plan's own G-6 scope boundary (no file_count type check the developer did not authorize) -- not fixed."
  - "Per an initial self-caught deviation: the executor began implementing the fix in demo0_summary.py before writing the RED-first grid tests, in violation of this task's own tdd=\"true\" RED-before-implementation ordering. The premature edit was reverted by hand (git checkout -- was denied by the runtime's own destructive-command classifier, so the two edited regions were restored to their exact prior text via Edit) and the file was confirmed byte-identical to HEAD (git status --porcelain and git diff --stat both empty) before the tests were written and RED was observed for real. No commit exists of the premature edit; it never reached git history."

requirements-completed: [TEST-02]

coverage:
  - id: D1
    description: "The exact CR-02 record (files null, file_count 0) is refused end to end: exit 6, `evaluator_code_manifest: INPUT_REQUIRED_FIELD_EMPTY: /files` on stderr, no summary written -- closing T-19-38 and T-19-39"
    requirement: TEST-02
    verification:
      - kind: integration
        ref: "CR-02 tracer one-liner (Task 1's first <verify>), run before the fix (EXIT_CODE 0 STDERR  WRITTEN True) and after (EXIT_CODE 6 STDERR Demo0SummaryRefusedError: evaluator_code_manifest: INPUT_REQUIRED_FIELD_EMPTY: /files WRITTEN False)"
        status: pass
    human_judgment: false
  - id: D2
    description: "All 31 declared required-field pointers refuse a present null with the correct reason (ABSENT naming the first declared child for a null parent, EMPTY at the pointer for a null leaf), except the one audited legitimate null at authority_record's /ems/latest_tag, which is accepted"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted (31 cases, all pass)"
        status: pass
    human_judgment: false
  - id: D3
    description: "A non-list evaluator_code_manifest.files (string, object, int, bool) is refused with INPUT_SCHEMA_INVALID / \"files is not a list\", and writes nothing -- no uncaught TypeError reaches main"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_refusals.py::test_a_non_list_manifest_files_value_is_refused_and_writes_nothing (5 cases, all pass)"
        status: pass
    human_judgment: false
  - id: D4
    description: "The measured null-legitimate set equals the literal pin {(\"authority_record\", \"/ems/latest_tag\")} and equals INPUT_NULL_PERMITTED_POINTERS flattened -- re-measured at test time, not merely asserted once at audit time"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_refusals.py::test_null_is_permitted_only_where_the_input_schema_accepts_null"
        status: pass
    human_judgment: false
  - id: D5
    description: "No existing grid case, parametrize table or assertion was removed, renamed or relaxed while adding the 37 new nodes -- the 99 existing cases pass beside the 37 new ones (136 total)"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_refusals.py full file: 136 passed"
        status: pass
      - kind: other
        ref: "git diff --no-color d626dcdc6b -- tests/test_demo0_terminal_refusals.py: REMOVED_ASSERTING_LINES 0"
        status: pass
    human_judgment: false
  - id: D6
    description: "Every new case (32 nodes: 26 leaf-null cases refused under a different pre-fix reason, 3 manifest cases that wrote a summary, 2 manifest cases that raised uncaught, 1 absent-symbol schema-pin failure) was observed RED against the unfixed module -- pytest's real summary line (32 failed, 104 passed) and every FAILED line captured verbatim, before any production change existed"
    requirement: TEST-02
    verification:
      - kind: integration
        ref: ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md 'Plan 19-10 Task 1' section, verbatim command and output"
        status: pass
    human_judgment: false
  - id: D7
    description: "The null check, the non-list files check, and the null-permitted exception are each proven non-inert by a named mutant (M19-32, M19-33, M19-34) killed by its named grid case -- all three genuinely observed RED before being trusted, none forced or recorded surviving without cause"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-32], [M19-33], [M19-34]"
        status: pass
      - kind: integration
        ref: "Ledger verify one-liner: LEDGER 34 M19-34 NEW_KINDS ['function','function','function'] OBSERVED_RED ['M19-32','M19-33','M19-34'] NEW_OK True ADDENDUM True CR 0"
        status: pass
    human_judgment: false
  - id: D8
    description: "The section 14 'malformed registry' arm cites the CR-02 case, both in SECTION_FOURTEEN_ARM_MAP and in 19-RECONCILIATION-DECISIONS.md section 5.2, without editing section 4.1"
    requirement: TEST-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_terminal_refusals.py::test_every_section_fourteen_arm_maps_to_collected_cases"
        status: pass
      - kind: manual_procedural
        ref: ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md section 5.2"
        status: pass
    human_judgment: false
  - id: D9
    description: "Regression: no existing DEMO-0 or portfolio-gate test broke across either commit. DEMO-0 regression (two-pass, per orchestrator note): terminal_determinism alone 14 passed; the other 31 test_demo0_*.py files plus test_portfolio_enforced_claim_gate.py 1108 passed (1071 baseline + 37 new grid nodes). Line-length regression gate 8 passed after each task. ruff clean on every edited .py file."
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_terminal_determinism.py: 14 passed in 84.17s"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py <30 other test_demo0_*.py files>: 1108 passed in 613.47s"
        status: pass
    human_judgment: false

duration: ~115min
completed: 2026-09-15
status: complete
---

# Phase 19 Plan 10: The CR-02 Null-and-Non-List Refusal Fix Summary

**A written, measured null-legitimacy audit over all 31 declared required-field pointers (exactly one -- authority_record's /ems/latest_tag -- accepts a null) drives a two-line fix (`_is_empty_value` treats `None` as empty; a non-list `evaluator_code_manifest.files` is refused) proven by 37 new RED-first grid nodes and three genuine mutation kills, closing CR-02 / T-19-38 / T-19-39.**

## Performance

- **Duration:** ~115 min (dominated by three multi-minute background pytest runs: the RED grid
  167.40s, the GREEN grid 93.65s, the DEMO-0 regression pass-2 613.47s, and the combined
  mutation+grid verify 298.82s -- all launched `run_in_background: true` and polled per G-3)
- **Started:** 2026-09-15 (session start)
- **Completed:** 2026-09-15T06:24:02Z
- **Tasks:** 2
- **Files modified:** 6 (0 created)

## Accomplishments

- **Task 1 -- the null-legitimacy audit, the RED-first grid, and the fix.**
  `19-RECONCILIATION-DECISIONS.md` section 5.1 measures, against the unmodified module at HEAD
  `d626dcdc6b`, all 31 `(input, pointer)` pairs in `INPUT_REQUIRED_FIELDS`: only
  `authority_record`'s `/ems/latest_tag` accepts a null under its own JSON Schema; every other
  schema-backed pointer rejects it (measured with `jsonschema.Draft202012Validator`), and the two
  schema-less `evaluator_code_manifest` pointers are judged by their producer (no null-producing
  path). This measurement matched the plan's own pre-registered prediction exactly. Wrote 37 new
  grid nodes in `tests/test_demo0_terminal_refusals.py` (31 null-field cases, 5 non-list-`files`
  cases, 1 schema-measured null-permission pin) by insertion only, then observed genuine RED
  against the unfixed module: `32 failed, 104 passed in 167.40s` -- an exact match to the
  pre-registered prediction, captured verbatim in `19-RED-OBSERVATIONS.md` with every `FAILED`
  line, the tracer's pre-fix printed line, and a classification table (`WROTE_A_SUMMARY` /
  `RAISED_UNCAUGHT` / `REFUSED_UNDER_ANOTHER_REASON` / absent-symbol). Implemented the fix in
  `src/hayes_verify/demo0_summary.py`: `INPUT_NULL_PERMITTED_POINTERS` (new), `_is_empty_value`
  now treats `None` as empty, `_required_field_defects` consults both (skipping only a declared
  null-permitted pointer; refusing a null even at an `empty_permitted` pointer everywhere else),
  and `_evaluator_code_manifest_structure_problems` (extracted from `_validate_input_schema`'s
  former schema-less branch) refuses a non-list `files`. GREEN: `136 passed in 93.65s`. DEMO-0
  regression (two-pass per orchestrator note): `tests/test_demo0_terminal_determinism.py` alone
  `14 passed`; the other 31 `test_demo0_*.py` files plus
  `tests/test_portfolio_enforced_claim_gate.py`: `1108 passed` (1071 baseline + 37 new). Line-length
  gate `8 passed`. Committed `cafca14b45`.
- **Task 2 -- mutation kills and the section 14 addendum.** Three new mutants in
  `tests/test_demo0_summary_mutation_kills.py`: `M19-32` (restores `_is_empty_value`'s
  pre-gap-closure body), `M19-33` (restores `_evaluator_code_manifest_structure_problems`'s
  pre-gap-closure body -- the CR-02 defect itself), `M19-34` (empties
  `INPUT_NULL_PERMITTED_POINTERS`). All three genuinely observed RED via `observe_red` before
  being trusted, and all three killers confirmed to PASS unmutated. All `kind: function` -- no new
  `surviving` mutant. The registry's id range became `range(1, 35)` and the `"function"` kind
  count became `16` (13 + 3). `19-MUTATION-LEDGER.md` gained three table rows, three "what each
  mutant simulates" bullets, and three Observed RED lines, all after the `M19-31` anchors per G-8.
  `19-RECONCILIATION-DECISIONS.md` section 5.2 maps the CR-02 case onto the section 14
  "malformed registry" arm without editing section 4.1. Combined verify (mutation file + grid
  file): `180 passed in 298.82s` (44 + 136). Line-length gate `8 passed`. Committed `21fed0fbd5`.

## Task Commits

1. **Task 1: The CR-02 null-legitimacy audit, RED-first grid, and fix** - `cafca14b45` (fix)
2. **Task 2: Mutation kills for the null check, the non-list files check, and the
   null-permitted exception, plus the section 14 addendum** - `21fed0fbd5` (test)

_Both tasks carry `tdd="true"`; the plan's own frontmatter is `type: execute` (not `type: tdd`),
so the formal plan-level `gsd_run check tdd-red-evidence` gate does not apply -- the same
disposition every prior Phase 19 SUMMARY recorded. Task 1's RED-first requirement was followed
literally (see the self-caught deviation below), and its RED evidence is recorded verbatim in
`19-RED-OBSERVATIONS.md`. Task 2's three new mutants were each run through `observe_red` before
being trusted, recorded in `19-MUTATION-LEDGER.md`'s Observed RED section. Both tasks' tests and
implementation were committed in one commit per task (test+implementation together for Task 1
since it is `type="tracer"`, test-only changes for Task 2), matching every prior Phase 19 plan's
disposition._

## Files Created/Modified

- `src/hayes_verify/demo0_summary.py` - `INPUT_NULL_PERMITTED_POINTERS`, `_is_empty_value` (`None`
  now empty), `_required_field_defects` (consults both), `_evaluator_code_manifest_structure_
  problems` (extracted, refuses non-list `files`), `_validate_input_schema` (delegates)
- `tests/test_demo0_terminal_refusals.py` - `_null_pointer`, `inject_field`'s `"null"` mode,
  `_PINNED_NULL_PERMITTED`, `_first_declared_child`, `_NULL_FIELD_CASES`,
  `test_a_required_field_that_is_null_is_refused_unless_null_is_permitted` (31 cases),
  `_MANIFEST_FILES_CASES`, `_apply_manifest_files_case`, `_MANIFEST_FILES_EXPECTED`,
  `_manifest_files_case_id`, `test_a_non_list_manifest_files_value_is_refused_and_writes_nothing`
  (5 cases), `test_null_is_permitted_only_where_the_input_schema_accepts_null`, one new
  `SECTION_FOURTEEN_ARM_MAP` entry
- `tests/test_demo0_summary_mutation_kills.py` - `_is_empty_value_ignoring_none`,
  `_evaluator_code_manifest_structure_problems_list_only`, `_kill_m19_32`, `_kill_m19_33`,
  `_kill_m19_34`, mutants `M19-32`..`M19-34`, updated registry-count asserts
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` - new
  section "Plan 19-10 Task 1"
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md`
  - section 5 appended (5.1 null-legitimacy audit, 5.2 section 14 addendum; append-only, sections
  1-4 unchanged)
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md` - rows,
  bullets and Observed RED lines for `M19-32`..`M19-34` (append-only, `M19-01`..`M19-31` unchanged)

## Decisions Made

See `key-decisions` in the frontmatter: the audit-before-fix measurement (matched the
pre-registered prediction exactly), `empty_permitted` never admitting a null, the recorded
out-of-scope `file_count: 11.0` finding, and the self-caught RED-ordering deviation (below).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug, self-caught process deviation] Implemented the fix before writing the
RED-first tests, violating this task's own TDD ordering**
- **Found during:** Task 1, immediately after the first two `Edit` calls to
  `src/hayes_verify/demo0_summary.py`
- **Issue:** The plan's own action steps are lettered A (baseline) - B (audit) - C (write tests) -
  D (observe RED) - E (implement) - F (green + commit). The executor jumped to implementing
  `_evaluator_code_manifest_structure_problems`, `INPUT_NULL_PERMITTED_POINTERS`, `_is_empty_value`
  and `_required_field_defects`'s new bodies (step E) before step B (the audit) or step C (the
  tests) existed -- a RED-first violation.
- **Fix:** Recognized the ordering violation before any commit. `git checkout --
  src/hayes_verify/demo0_summary.py` was attempted first but denied by the runtime's own
  destructive-Bash-command classifier (a blanket policy, not specific to this file's history).
  Reverted both edited regions by hand via `Edit`, restoring the exact prior text for
  `_validate_input_schema`, `_is_empty_value` and `_required_field_defects`. Confirmed the file
  was byte-identical to HEAD with `git status --porcelain -- src/hayes_verify/demo0_summary.py`
  (empty output) and `git diff --stat` (empty output) before proceeding to step B (the audit) and
  step C (the tests) in the plan's own order.
- **Files modified:** `src/hayes_verify/demo0_summary.py` (reverted, then correctly re-implemented
  after RED was observed)
- **Verification:** `git status --porcelain` empty before step B; RED genuinely observed at step D
  (`32 failed, 104 passed`, matching the pre-registered prediction) before the fix was
  re-implemented at step E
- **Committed in:** No commit exists of the premature implementation; it never reached git
  history. The correctly-ordered fix is part of `cafca14b45`.

---

**Total deviations:** 1 self-caught process deviation (Rule 1), corrected before any commit.
**Impact on plan:** None on the shipped result -- the premature edit was fully reverted and
re-implemented in the plan's own required order before RED was ever recorded. No scope creep, no
behavior difference from what the plan specified.

## Issues Encountered

- **Two multi-minute background pytest runs took longer than initial polling assumed
  (167.40s for the RED grid; 613.47s for the DEMO-0 regression pass 2; 298.82s for the combined
  Task 2 verify).** All were launched with `run_in_background: true`, output redirected to a file
  outside the repository, and polled repeatedly (never a foreground `sleep`, per the environment's
  own constraint) until pytest's own summary line appeared. No pytest run was ever judged by a
  piped exit code. No second pytest process was ever started while a background run was alive
  (confirmed via `tasklist` before each new invocation).
- None beyond the one self-caught process deviation above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- CR-02 is closed: T-19-38 and T-19-39 (the two blocking security threats named in the developer's
  2026-09-15 ruling) are addressed by this plan's fix, proven by 37 new grid nodes and three
  mutation kills.
- `INPUT_NULL_PERMITTED_POINTERS` is the one table a later plan adding a new required field with a
  legitimate null must extend -- narrow, declared, and independent of the JSON Schema layer, per
  the same pattern `INPUT_REQUIRED_FIELDS` and `INPUT_CONTRADICTION_CHECKS` already established.
- Out of scope, recorded and not fixed (per G-6, no developer authorization to go further): a
  `file_count` set to the float `11.0` (matching `len(files)` by numeric equality) still passes
  the contradiction check unrefused. Measured and cited in `19-RECONCILIATION-DECISIONS.md`
  section 5.1.
- No `state.*` helper, `roadmap.*` mutator, `requirements.mark-complete` or `phase.complete` was
  called by this plan (G-5). `.planning/STATE.md`, `.planning/ROADMAP.md`,
  `.planning/REQUIREMENTS.md` and `.planning/WINDOWS.md` are untouched by this plan; the
  orchestrator owns those writes. No `--basetemp` argument was passed in any pytest invocation
  (G-1). No full-suite run was taken (G-4; that belongs to plan `19-13` alone). Every commit used
  explicit paths (`git add --`) and was verified against `git show --name-status --format= HEAD`
  listing exactly its task's declared files (G-9). No pytest result was judged from a piped exit
  code (G-3). No python process was left running at any point this plan's own commands were not
  actively executing (verified via `tasklist` before Task 2's first pytest invocation and again at
  the end of the plan).
- Ready for plan `19-11` (CR-01 / T-19-35 / OUT-02).

## Self-Check: PASSED

- `src/hayes_verify/demo0_summary.py` FOUND
- `tests/test_demo0_terminal_refusals.py` FOUND
- `tests/test_demo0_summary_mutation_kills.py` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RED-OBSERVATIONS.md` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-RECONCILIATION-DECISIONS.md` FOUND
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-MUTATION-LEDGER.md` FOUND
- Commit `cafca14b45` FOUND in `git log --oneline --all`
- Commit `21fed0fbd5` FOUND in `git log --oneline --all`
- `git show --name-status --format= HEAD` (Task 2, `21fed0fbd5`) lists exactly three files, no
  deletions; `git show --name-status --format= HEAD~1` (Task 1, `cafca14b45`) lists exactly four
  files, no deletions
- `git rev-list --count 0c02a69a82..HEAD` measures `2` -- matches `actuals.commits`
- CR bytes confirmed `0` in every file this plan wrote or modified
- `git status --porcelain --untracked-files=no` after both commits matches this plan's own
  pre-task baseline exactly (override 16) -- only the pre-existing, unrelated Wave 2D
  modifications remain (`examples/pilot_request.json`,
  `generated/wave2d/evaluator-expansion/*`, `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`,
  `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py`)
  -- none of this plan's own paths
- `git status --porcelain -- generated/demo docs/demo` prints nothing after both commits -- no
  committed input or output changed

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-15*
