---
phase: 16-control-support-matrix
plan: "04"
subsystem: reconciliation-tooling
tags: [demo0, control-support-matrix, ctrl-05, candidate-shadow, mutation-testing, roadmap-sc4]

requires:
  - phase: 16-control-support-matrix
    plan: "03"
    provides: "The six-mutant harness (M16-01..M16-06), the _all_green_sources/_demonstrated_
      target/_first_control_id_with_family helpers this plan's isolation test's synthetic
      favourable-candidate builder mirrors and generalises from one control to every control"
provides:
  - "src/hayes_verify/demo0_control_support_matrix.py -- the D16-04 candidate shadow pass:
    _attach_candidate_classification, _load_candidate_json_source, _registry_comparison_entry,
    _build_candidate_source_ledger, wired into build_control_support_matrix after the published
    rows/validation/derived_counts are already fixed"
  - "schemas/demo0_control_support_matrix.schema.json -- $defs.candidate_block and
    $defs.candidate_ledger_entry, both structurally enforcing the candidate_ prefix invariant via
    propertyNames; candidate_classification required on every row, candidate_source_ledger and
    candidate_delta_summary required at root"
  - "generated/demo/demo_0_control_support_matrix.json -- regenerated with per-row candidate
    blocks; every published field byte-identical to the prior committed artifact except
    hayes_verify_commit"
  - "tests/test_demo0_control_support_matrix.py -- test_candidate_isolation_holds (T-16-20),
    test_candidate_reads_are_labelled_working_tree (T-16-21),
    test_the_candidate_ledger_is_classified_by_the_shared_classifier (T-16-23),
    test_candidate_field_diffs_follow_declared_field_order (CTRL-05 ordering)"
  - "tests/test_demo0_control_support_matrix_mutation_kills.py -- M16-07 and M16-08, the two
    D16-04 leak mutants, killed by test_candidate_isolation_holds (imported by basename)"
  - ".planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md -- extended to eight
    mutants"
  - ".planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md -- appended with the
    Plan 16-04 Task 2 candidate-isolation RED captures"
affects: [16-05, 16-06, 19-demo0-summary-and-report]

actuals:
  tokens: 524026
  tasks: 2
  commits: 2
  plan_head_before: "1a1b1cca74d94867a7759143a396bb1a12105fac"

tech-stack:
  added: []
  patterns:
    - "One code path, one flag (D16-04): the candidate pass calls load_matrix_sources,
      classify_control_rows, and compute_derived_counts through the exact same functions the
      published pass uses, only with mode=CANDIDATE_SHADOW_MODE -- no candidate-specific
      evaluator or reducer exists anywhere in the module"
    - "A row-merge function (_attach_candidate_classification) returns a NEW dict via
      {**published_row, 'candidate_classification': ...} rather than mutating published_row in
      place, so the published rows list computed before the candidate pass is provably untouched
      by construction, not merely by discipline"
    - "Isolation proved by building the matrix TWICE in the same test -- once over real inputs,
      once with every candidate input independently made maximally favourable across all 80
      controls (generalising plan 16-03's single-control _all_green_sources) -- rather than by
      inspecting the code for the absence of a write path"
    - "A leak mutant's message_substring is chosen to be identical across both leak channels
      ('published field', shared by M16-07 and M16-08) because both leaks are instances of the
      same invariant violation, proved by the same killer"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_control_support_matrix.py
    - schemas/demo0_control_support_matrix.schema.json
    - generated/demo/demo_0_control_support_matrix.json
    - tests/test_demo0_control_support_matrix.py
    - tests/test_demo0_control_support_matrix_mutation_kills.py
    - .planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md
    - .planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md

key-decisions:
  - "The candidate source ledger is assembled from THREE different provenances, not one uniform
    reclassification pass: the governing candidate registry and the draft registry go through a
    dedicated working-tree loader (_load_candidate_json_source) since the draft is never loaded by
    load_matrix_sources at all; rules-file and evaluator-code entries reuse the classification and
    admission load_matrix_sources's own CANDIDATE_SHADOW_MODE call already computed (no re-read);
    test_evidence entries are independently re-admitted under CANDIDATE_SHADOW_MODE inside the
    ledger builder itself, because _load_test_evidence is not mode-aware and always carries the
    published-mode admission -- reusing its 'admitted' field verbatim would have silently mislabeled
    every candidate test module's admitted_in_candidate_mode value"
  - "test_candidate_isolation_holds was strengthened, before its first RED capture, with an
    explicit compute_derived_counts(matrix_b['rows']) recomputation check beyond the plan's five
    enumerated assertion steps. The per-row and top-level comparisons alone (steps 3-4) do not
    exercise the code path M16-08 attacks: compute_derived_counts is only ever called on
    candidate_classification-carrying rows inside _semantic_contradictions (invoked by the writer,
    which this test never calls), never inside build_control_support_matrix itself. The added
    recomputation reproduces that exact call shape directly inside the test, which is what let
    M16-08 actually surface a genuine AssertionError instead of surviving unnoticed."
  - "The top-level key comparison (step 4) excludes 'rows' explicitly, not only keys starting with
    candidate_ -- 'rows' is a published-named top-level key whose VALUE is expected to differ
    between the two builds (each row's own candidate_classification sub-block), so comparing it
    whole would fail on every run, real leak or not. Per-row published-field equality is already
    fully covered by step 3's loop, which excludes only the nested candidate_classification key."
  - "v1_8_draft is loaded once via _load_candidate_json_source and its result reused for both the
    candidate ledger entry and the candidate_registry_comparison entry, rather than reading it
    twice -- the governing v1_8 registry is never re-read this way since load_matrix_sources's own
    sources['registry'] already carries everything needed for its ledger and comparison entries."

patterns-established:
  - "A candidate-mode measurement that is not consulted for row-building (v1_8_draft) still goes
    through the same two-function classifier (path_git_state + classify_from_git_state) as every
    consulted source -- 'measured but not authoritative' is not an excuse to skip the shared
    classifier."

requirements-completed: [CTRL-05]

coverage:
  - id: D1
    description: "The candidate shadow pass runs through the same functions as the published
      pass (one code path, one flag), attaching a per-row candidate_classification block with
      candidate state, eligibility, blocking reason, condition map, human-review requirement, and
      declared-order field diffs against the published row"
    requirement: "CTRL-05"
    verification:
      - kind: unit
        ref: "generated artifact schema validation: ERRORS 0, BLOCKS True, PREFIXED True,
          PUBLISHED_UNCHANGED True (Task 1 <verify>)"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_candidate_field_diffs_follow_declared_field_order"
        status: pass
    human_judgment: false
  - id: D2
    description: "No candidate value can reach demo_eligible, machine_support_state, or any
      published-side count (T-16-20) -- proved by a headline isolation test, observed RED against
      two independent leak defects (a row-attachment-time leak and a count-time leak) before being
      trusted"
    requirement: "CTRL-05"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_candidate_isolation_holds"
        status: pass
      - kind: other
        ref: "16-RED-OBSERVATIONS.md Plan 16-04 Task 2 -- observe_red('M16-07') and
          observe_red('M16-08'), both EXIT=1 with 'published field' in the traceback"
        status: pass
    human_judgment: false
  - id: D3
    description: "Candidate content is read from the working tree and labelled read_mode
      working_tree; published Hayes registry content stays read from the blob (RESEARCH Pitfall 7,
      T-16-21)"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_candidate_reads_are_labelled_working_tree"
        status: pass
    human_judgment: false
  - id: D4
    description: "Every candidate_source_ledger entry's classification is produced by the same
      path_git_state + classify_from_git_state pair the module uses everywhere else -- no second
      classifier for candidate paths (T-16-23)"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_the_candidate_ledger_is_classified_by_the_shared_classifier"
        status: pass
    human_judgment: false
  - id: D5
    description: "v1_8 governs candidate mode; v1_8_draft is classified and counted in
      candidate_registry_comparison but never consulted for rows"
    verification:
      - kind: unit
        ref: "manual command: candidate_registry_comparison lists PUBLISHED_REGISTRY_PATH,
          CANDIDATE_REGISTRY_PATH, CANDIDATE_DRAFT_REGISTRY_PATH in that order, each with its own
          classification/content_declared_status/supported_row_count (verbatim recorded below)"
        status: pass
    human_judgment: false
  - id: D6
    description: "The schema structurally rejects an unprefixed key inside candidate_classification
      or at the top level of the candidate pass's own additions (propertyNames pattern
      ^candidate_), not merely by prose convention (T-16-24)"
    verification:
      - kind: unit
        ref: "Task 1 acceptance: negative-control command mutating
          rows[0].candidate_classification.machine_support_state prints True (schema rejects it)"
        status: pass
    human_judgment: false

duration: ~50min
completed: 2026-09-11
status: complete
---

# Phase 16 Plan 04: Control Support Matrix -- Candidate Shadow Pass and Isolation Proof Summary

**The same classifier now runs a second time with the untracked Hayes candidate set (v1_8, the
untracked registry rules files, untracked evaluator code, untracked family tests) admitted,
recording a separately labelled `candidate_classification` block plus field diffs on every row and
a top-level `candidate_source_ledger`/`candidate_delta_summary` -- and `test_candidate_
isolation_holds` proves, RED-first against two independent leak defects, that none of it ever
reaches a published field, state, or count.**

## Performance

- **Duration:** ~50 min
- **Started:** 2026-09-11 (task 1 commit 12:12:53-04:00)
- **Completed:** 2026-09-11T16:36:15Z (task 2 commit)
- **Tasks:** 2
- **Files modified:** 7 (0 created, 7 modified)

## Accomplishments

- `src/hayes_verify/demo0_control_support_matrix.py`: `build_control_support_matrix` now runs the
  candidate pass after the published rows/validation/derived_counts are already fixed.
  `_attach_candidate_classification` returns a new dict (`{**published_row, "candidate_
  classification": ...}`) carrying every published key/value unchanged plus one final prefixed
  block: `candidate_registry_path`, `candidate_machine_support_state`, `candidate_demo_eligible`,
  `candidate_blocking_reason`, `candidate_eligibility_conditions`, `candidate_requires_human_
  review`, and `candidate_field_diffs` (a list of `{field, published_value, candidate_value}`,
  iterating `SPEC_ROW_FIELDS + RECORDED_ROW_ADDITIONS` in declared order, control_id excluded, one
  entry per differing field). Two top-level additions: `candidate_source_ledger` (sorted by path,
  covering the governing candidate registry, the draft registry, every on-disk rules file, every
  evaluator-code entry, and every family-importing test module -- every classification from
  `path_git_state` + `classify_from_git_state`, never a second classifier) and `candidate_delta_
  summary` (the three candidate-side counts from `compute_derived_counts`, `candidate_rows_with_
  field_diffs`, `candidate_registry_header_findings`, and a three-way `candidate_registry_
  comparison` across the published, candidate, and draft registries -- candidate content read from
  the working tree, published content read from its blob).
- `_semantic_contradictions` gained two candidate-side checks: `candidate_delta_summary`'s three
  counts must equal a recomputation over the rows' `candidate_classification` blocks, and each
  row's `candidate_demo_eligible` must equal `derive_demo_eligible` over its own `candidate_
  eligibility_conditions`.
- `schemas/demo0_control_support_matrix.schema.json`: `$defs.candidate_block` and `$defs.
  candidate_ledger_entry`, both `additionalProperties: false`; `candidate_block` and the root-level
  `candidate_delta_summary` def additionally carry `propertyNames: {"pattern": "^candidate_"}`, so
  an unprefixed key anywhere in the candidate pass's own additions is a structural schema
  violation, not a documentation promise. `candidate_classification` is required on every row;
  `candidate_source_ledger`/`candidate_delta_summary` are required at root.
- Regenerated `generated/demo/demo_0_control_support_matrix.json`. Measured, not targeted:
  `candidate_demo_eligible_count: 0` and `candidate_machine_ready_count: 0` (condition 6 stays
  `NOT_DEMONSTRATED` in every mode per D16-09 -- no demo target class exists yet -- so `demo_
  eligible` cannot reach `True` in either mode against the real, unpatched evaluator; only the
  isolation test's synthetic condition-6 override demonstrates non-vacuous candidate eligibility).
  `candidate_machine_support_state_counts`: `AUTHORITY_GAP=49, UNSUPPORTED=27, HUMAN_REVIEW_
  REQUIRED=4`, all other states `0`. `candidate_rows_with_field_diffs: 80` (every row's candidate
  classification differs from its published one in at least one field). `candidate_registry_
  comparison`: v1_5 (`PUBLISHED`, `CANDIDATE_FROZEN`, 24 supported rows), v1_8 (`CANDIDATE`,
  `CANDIDATE_FROZEN`, 41 supported rows), v1_8_draft (`CANDIDATE`, `DRAFT_IMPLEMENTATION_UPDATE`,
  34 supported rows) -- see `## candidate_delta_summary (verbatim)` below for the full JSON.
- `tests/test_demo0_control_support_matrix.py`: `test_candidate_isolation_holds` (T-16-20) builds
  the matrix twice -- once over real inputs, once with `load_matrix_sources` wrapped so every
  candidate-side input is made maximally favourable across all 80 controls (`_make_candidate_
  maximally_favourable`, generalising plan 16-03's single-control `_all_green_sources`) and
  `_evaluate_target_technology_condition` replaced by a mode-aware function DEMONSTRATED only in
  candidate mode. Asserts every published row field (except `candidate_classification`) and every
  published top-level field (except keys starting `candidate_` and `rows` itself) stay identical
  between the two builds; recomputes `compute_derived_counts` over the merged (candidate-carrying)
  rows and requires it to still equal the stored `derived_counts`; and proves non-vacuity
  (`candidate_demo_eligible_count` increases, at least one row's candidate block differs).
  `test_candidate_reads_are_labelled_working_tree` (Pitfall 7, T-16-21), `test_the_candidate_
  ledger_is_classified_by_the_shared_classifier` (T-16-23, also asserts sort-by-path), and `test_
  candidate_field_diffs_follow_declared_field_order` (CTRL-05 ordering, recomputes the whole diff
  list from a fresh candidate-mode `classify_control_rows` pass, not from the artifact's own
  numbers) round out the four new tests.
- `tests/test_demo0_control_support_matrix_mutation_kills.py`: M16-07 (`_attach_candidate_
  classification` swapped for a defect that calls through to the real function and then also
  overwrites the published `machine_support_state` and `demo_eligible` with the candidate row's own
  values) and M16-08 (`compute_derived_counts` swapped for a defect that substitutes a row's own
  `candidate_classification.candidate_demo_eligible` for its `demo_eligible` before counting, when
  present). Both call through to the pre-swap original function (captured at module import time,
  before any mutant is ever applied) to avoid infinite recursion. Both killed by `test_candidate_
  isolation_holds`, imported by basename (`import test_demo0_control_support_matrix as
  unit_tests`) and registered in `_KILLERS`.
- `.planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md`: extended to eight mutants
  (self-count `8 8`), with a new "What each mutant attacks" bullet for M16-07 and M16-08.
- `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md`: appended (never rewritten)
  with the `## Plan 16-04 Task 2 -- D16-04 candidate isolation` section -- the `-k
  candidate_isolation` single-selection collect-only line, verbatim `observe_red` tracebacks for
  M16-07 and M16-08 (both `EXIT=1`, both containing `published field`), and the unmutated `1
  passed` line.

## candidate_delta_summary (verbatim)

Recorded as a measurement, not a target, per the plan's own instruction:

```json
{
  "candidate_registry_path": "registry/wave2d_evaluator_registry_v1_8.json",
  "candidate_demo_eligible_count": 0,
  "candidate_machine_ready_count": 0,
  "candidate_machine_support_state_counts": {
    "AUTHORITY_GAP": 49,
    "UNSUPPORTED": 27,
    "EVALUATOR_GAP": 0,
    "COLLECTOR_GAP": 0,
    "RUNTIME_ROUTE_GAP": 0,
    "DETECTOR_QUALITY_GAP": 0,
    "HUMAN_REVIEW_REQUIRED": 4,
    "PARTIAL": 0,
    "MACHINE_READY": 0
  },
  "candidate_rows_with_field_diffs": 80,
  "candidate_registry_header_findings": [
    {
      "source_path": "registry/wave2d_evaluator_registry_v1_8.json",
      "field": "implementation_state_counts.IMPLEMENTED",
      "header_value": 3,
      "row_count": 41
    },
    {
      "source_path": "registry/wave2d_evaluator_registry_v1_8.json",
      "field": "implementation_state_counts.PLANNED_AUTOMATED",
      "header_value": 44,
      "row_count": 7
    },
    {
      "source_path": "registry/wave2d_evaluator_registry_v1_8.json",
      "field": "implementation_state_counts.PLANNED_HYBRID",
      "header_value": 28,
      "row_count": 27
    }
  ],
  "candidate_registry_comparison": [
    {
      "path": "registry/wave2d_evaluator_registry_v1_5.json",
      "classification": "PUBLISHED",
      "content_declared_status": "CANDIDATE_FROZEN",
      "supported_row_count": 24
    },
    {
      "path": "registry/wave2d_evaluator_registry_v1_8.json",
      "classification": "CANDIDATE",
      "content_declared_status": "CANDIDATE_FROZEN",
      "supported_row_count": 41
    },
    {
      "path": "registry/wave2d_evaluator_registry_v1_8_draft.json",
      "classification": "CANDIDATE",
      "content_declared_status": "DRAFT_IMPLEMENTATION_UPDATE",
      "supported_row_count": 34
    }
  ]
}
```

## Task Commits

1. **Task 1: Tracer -- run the candidate pass through the same code path and attach it per row** -
   `9af7dd4c38` (feat)
2. **Task 2: The D16-04 isolation test, observed RED against two leak mutants first** -
   `38a9cd8b6a` (test)

_Note: Task 1 carries `type="tracer"` (a single production-quality commit, its own `<verify>`
re-run before expansion per the tracer feedback gate -- both verify commands passed on first
attempt, `ERRORS 0`/`BLOCKS True`/`PREFIXED True`/`PUBLISHED_UNCHANGED True`, so Task 2 proceeded
without a HALT). Task 2 is a single test-only commit -- `src/` and `schemas/` were not touched in
Task 2._

## Files Created/Modified

- `src/hayes_verify/demo0_control_support_matrix.py` - the candidate shadow pass (Task 1)
- `schemas/demo0_control_support_matrix.schema.json` - `$defs.candidate_block`,
  `$defs.candidate_ledger_entry`, root additions (Task 1)
- `generated/demo/demo_0_control_support_matrix.json` - regenerated with per-row candidate blocks
  (Task 1)
- `tests/test_demo0_control_support_matrix.py` - four new tests (Task 2)
- `tests/test_demo0_control_support_matrix_mutation_kills.py` - M16-07, M16-08 (Task 2)
- `.planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md` - extended to eight mutants
  (Task 2)
- `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md` - appended (Task 2)

## Decisions Made

See `key-decisions` in frontmatter. In summary: the candidate ledger draws its per-entry
classification/admission from three different provenances rather than one uniform reclassification
pass (documented per-kind, since `_load_test_evidence` is not mode-aware and its `admitted` field
cannot be reused for `admitted_in_candidate_mode`); `test_candidate_isolation_holds` was
strengthened beyond the plan's five enumerated steps with an explicit `compute_derived_counts`
recomputation over the merged rows, because the per-row/top-level comparisons alone do not exercise
the exact call shape M16-08 attacks (`compute_derived_counts` is otherwise only ever called on
candidate-carrying rows inside the writer's `_semantic_contradictions`, which this test never
invokes); the top-level comparison explicitly excludes `rows` (not only `candidate_`-prefixed
keys), since `rows`' own value is expected to differ between the two builds by construction.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `test_candidate_isolation_holds`'s first draft compared the whole `rows` list
at the top level, failing on every run**
- **Found during:** Task 2, first local run of the new test (before any mutant was applied)
- **Issue:** The top-level comparison loop (`for key in matrix_a: ... assert matrix_a[key] ==
  matrix_b[key]`) initially skipped only keys starting with `candidate_`, so it still compared the
  entire `rows` list value-for-value. Since each row's own `candidate_classification` sub-block is
  *expected* to differ between the real-input build and the favourable-candidate build, this failed
  immediately and unconditionally -- not a real leak, a test bug in the newly-written assertion's
  own scope.
- **Fix:** Added `key == "rows"` to the same skip condition. Per-row published-field equality
  (excluding only the nested `candidate_classification` key) is already fully covered by the
  preceding per-row loop, so no coverage is lost.
- **Files modified:** `tests/test_demo0_control_support_matrix.py`
- **Verification:** Re-ran `pytest -k candidate` (4 passed); confirmed via `observe_red` that both
  M16-07 and M16-08 still fail this test for the correct, named reason after the fix.
- **Committed in:** `38a9cd8b6a` (Task 2 commit) -- found and fixed before any commit, never shipped
  broken.

---

**Total deviations:** 1 auto-fixed (1 test-authoring bug in this plan's own new code, caught before
commit). **Impact:** none on delivered scope -- the fix narrowed an over-broad assertion to what
the plan's own five-step design intended; no coverage was removed.

## Issues Encountered

None beyond the deviation above. The tracer feedback gate (Task 1's own `<verify>` re-run) passed
on the first attempt against the real, regenerated artifact -- both `ERRORS 0`/`BLOCKS True`/
`PREFIXED True`/`PUBLISHED_UNCHANGED True` and the four acceptance-criteria commands passed without
a fix-attempt cycle, so Task 2 proceeded without a HALT.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `generated/demo/demo_0_control_support_matrix.json` now carries a per-row `candidate_
  classification` block, a `candidate_source_ledger`, and a `candidate_delta_summary` -- available
  for Phase 19's summary/report to read the published/candidate delta without re-deriving it.
- `test_candidate_isolation_holds` and its two leak mutants (M16-07, M16-08) are now part of the
  permanent kill sweep -- any future change to `_attach_candidate_classification`, `compute_
  derived_counts`, or the candidate pass's wiring in `build_control_support_matrix` is re-checked
  for the same leak class automatically.
- Nothing under `registry/` was staged or modified: `git ls-files -- registry/` still reports `20`
  tracked files, and `git diff --cached --name-only -- registry/` is empty after every commit in
  this plan.
- No blockers for `16-05` or `16-06`.

## Self-Check: PASSED

- `src/hayes_verify/demo0_control_support_matrix.py` - FOUND, candidate pass present
  (`_attach_candidate_classification` defined)
- `schemas/demo0_control_support_matrix.schema.json` - FOUND, valid JSON Schema
  (`Draft202012Validator.check_schema` passed)
- `generated/demo/demo_0_control_support_matrix.json` - FOUND, validates against the schema
  (`ERRORS 0`)
- `tests/test_demo0_control_support_matrix.py` - FOUND, 36 tests collected
- `tests/test_demo0_control_support_matrix_mutation_kills.py` - FOUND, 13 tests collected, 8
  mutants registered
- `.planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md` - FOUND, 8 rows, self-count
  `8 8`
- `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md` - FOUND, Plan 16-04 Task 2
  section appended, all prior sections unchanged
- Commit `9af7dd4c38` - FOUND in `git log --oneline --all`
- Commit `38a9cd8b6a` - FOUND in `git log --oneline --all`
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py
  tests/test_demo0_control_support_matrix_mutation_kills.py
  tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp` - 63 passed (plan-level
  `<verification>`)
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py
  tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py
  --basetemp=.pytest-temp` - 279 passed, 0 failed (wider regression, orchestrator override #5;
  baseline 275 + 4 new tests)
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo0_control_support_matrix.py
  tests/test_demo0_control_support_matrix.py tests/test_demo0_control_support_matrix_mutation_kills.py`
  - All checks passed
- Line-length check (`len(l) > 100` over all four edited/created Python files) - `[]` for each
- CR-byte count over both `.planning/*.md` files touched - `0` for each
- `git ls-files -- registry/ | wc -l` - `20` (unchanged)
- `git diff --cached --name-only -- registry/` - empty after every commit in this plan

---
*Phase: 16-control-support-matrix*
*Completed: 2026-09-11*
