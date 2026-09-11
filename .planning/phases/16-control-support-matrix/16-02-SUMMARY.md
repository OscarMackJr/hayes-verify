---
phase: 16-control-support-matrix
plan: 02
subsystem: reconciliation-tooling
tags: [demo0, control-support-matrix, pytest, machine-support-state, blocking-reason]

requires:
  - phase: 16-control-support-matrix
    plan: "01"
    provides: "src/hayes_verify/demo0_control_support_matrix.py (loader, ten-condition evaluator,
      D16-12 state reducer, row builder, writer), the committed
      generated/demo/demo_0_control_support_matrix.json, and the test file's own
      _real_sources/_committed_matrix/_synthetic/_set_ems_entry_field helpers"
provides:
  - "13 new tests in tests/test_demo0_control_support_matrix.py pinning D16-01, D16-02, D16-03,
    D16-11, D16-12, D16-13, and the CTRL-02/CTRL-03 reducer edges against both the real registry
    data and synthetic condition maps"
  - "_first_real_supported_row_control_id, _admitted_code_entry, _condition, _full_conditions
    test-file helpers reusable by later 16-xx plans"
affects: [16-03, 16-04, 16-05, 16-06, 19-demo0-summary-and-report]

actuals:
  tokens: 5300
  tasks: 2
  commits: 2
  plan_head_before: "2a5b7b7b5b"

tech-stack:
  added: []
  patterns:
    - "Live-measurement guard before asserting a real-data-dependent fact: pytest.fail (not a
       silent pass) if evaluator_registry.py's classification or the test-evidence admission set
       has drifted from the D16-01/D16-11 assumption the test relies on"
    - "Exhaustive itertools.product sweep over the reducer's boolean-relevant inputs (3^6 statuses
       x 2 human flags x 2 runtime flags = 2916 calls) to pin an iff property, rather than sampling
       a handful of cases"

key-files:
  modified:
    - tests/test_demo0_control_support_matrix.py

key-decisions:
  - "No enforced-by marker added to MACHINE_SUPPORT_STATE_PRECEDENCE or
     MACHINE_SIDE_CONDITION_KEYS: neither constant's attached comment uses any of the ten frozen
     claim-vocabulary stems test_portfolio_enforced_claim_gate.py scans for, so per the plan's own
     instruction the module is left untouched -- src/hayes_verify/demo0_control_support_matrix.py
     carries zero diff in this plan"
  - "Task 1's tracer test and Task 2's remaining tests were written as one pass but split into two
     separate commits by restoring the pre-edit file, applying Task 1's addition alone, running
     its own <verify>/<acceptance_criteria>/wider-regression gate, committing, then reapplying the
     Task 2 additions on top and repeating the gate -- preserves the plan's one-commit-per-task
     contract even though both tasks' test bodies were drafted together"
  - "test_evaluator_code_must_be_published_for_condition_five's synthetic arm holds the real
     registry rows and the real header-vs-row disagreement data structurally intact, mutating only
     implementation_state_counts (to remove the D16-02 contradiction) and evaluator_code (to admit
     it) -- so the DEMONSTRATED result is reached by satisfying both of condition 5's real gates,
     not by replacing the row itself with a synthetic one"
  - "test_published_mode_admits_only_tracked_test_modules's synthetic test-evidence entries use a
     fabricated tests/test_synthetic_evaluator.py path rather than an existing tracked test file,
     since _evaluate_test_evidence_condition never checks file existence -- only the family lookup
     table, the entry's admitted flag, and the test-name pattern match govern the result"

requirements-completed: [CTRL-02, CTRL-03, CTRL-05]

coverage:
  - id: D1
    description: "A real IMPLEMENTED, supported control-support-matrix row (selected in-test from
      the committed v1_5 registry, never hard-coded) is blocked at condition 5 by both the D16-02
      header contradiction and the D16-01 untracked-evaluator-code gate, lands AUTHORITY_GAP, and
      names both #5 and #6 in blocking_reason"
    requirement: "CTRL-05"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_a_real_supported_row_is_blocked_by_header_and_code"
        status: pass
    human_judgment: false
  - id: D2
    description: "The registry header/row contradiction (D16-02) is a computed finding, not an
      asserted one: it equals an in-test recomputation from the v1_5 blob, is empty on a
      consistent synthetic header, and every supported+IMPLEMENTED row whose count disagrees
      carries REGISTRY_HEADER_CONTRADICTS_ROWS while no other row does"
    requirement: "CTRL-05"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_every_supported_row_names_the_header_contradiction"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_the_registry_header_findings_are_computed_not_asserted"
        status: pass
    human_judgment: false
  - id: D3
    description: "Condition 5 requires the evaluator code itself to be PUBLISHED (D16-01): while
      evaluator_registry.py measures non-PUBLISHED, no real row reaches condition 5 DEMONSTRATED;
      a synthetic source set with admitted code and a consistent header does reach
      DEMONSTRATED/EVALUATOR_CONFIRMED. Every real row with supported not true FAILs condition 5
      with REGISTRY_DECLARES_UNSUPPORTED"
    requirement: "CTRL-05"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_evaluator_code_must_be_published_for_condition_five"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_unsupported_rows_fail_condition_five"
        status: pass
    human_judgment: false
  - id: D4
    description: "The published rules-file set (D16-03) is derived at run time from git state,
      not asserted, and equals the matrix's own published_rules_files.published_paths; while it
      is empty (measured: 0 of 11 on-disk registry/*_rules*.json files are tracked), every row's
      condition 4 is NOT_DEMONSTRATED ROUTE_NO_ADMITTED_RULES_FILE and every collector field is
      NO_SOURCE"
    requirement: "CTRL-05"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_the_published_rules_file_set_is_derived_at_run_time"
        status: pass
    human_judgment: false
  - id: D5
    description: "Conditions 7-10 (D16-11) require an admitted, named test: no real row reaches
      DEMONSTRATED while no PUBLISHED test module imports an evaluator family; a synthetic
      PUBLISHED entry whose test name matches condition 7's pattern reaches
      DEMONSTRATED/NAMED_TEST_ADMITTED and lists the node ID, while the same entry marked
      CANDIDATE stays NOT_DEMONSTRATED"
    requirement: "CTRL-02"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_published_mode_admits_only_tracked_test_modules"
        status: pass
    human_judgment: false
  - id: D6
    description: "MACHINE_SUPPORT_STATE_PRECEDENCE (D16-12) equals its literal declared order
      exactly, resolves two constructed ties (AUTHORITY_GAP over UNSUPPORTED,
      COLLECTOR_GAP over PARTIAL) in favor of the earlier arm, and every one of the nine states is
      reachable from some synthetic condition map"
    requirement: "CTRL-02"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_state_precedence_is_pinned"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_every_machine_support_state_is_reachable"
        status: pass
    human_judgment: false
  - id: D7
    description: "MACHINE_READY (D16-13) holds if and only if all six machine-side conditions are
      DEMONSTRATED, checked exhaustively over all 3^6 status combinations of the six keys crossed
      with both human-review flags and both runtime-evidence flags (2,916 calls)"
    requirement: "CTRL-02"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_machine_ready_iff_six_conditions"
        status: pass
    human_judgment: false
  - id: D8
    description: "demo_eligible and blocking_reason (CTRL-03) are total, ordered, deterministic
      functions of the ten-key condition map: any single non-DEMONSTRATED key (or a missing key)
      makes the map ineligible and names exactly that key; blocking_reason lists failing
      conditions in numeric order 1..10 (never dict/set order) and renders byte-identically for
      equal maps; every real row's machine_support_state, demo_eligible and blocking_reason
      re-derive exactly from that row's own emitted fields"
    requirement: "CTRL-03"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_nine_demonstrated_and_one_other_is_ineligible"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_blocking_reason_order_is_numeric"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_every_row_rederives_from_its_own_fields"
        status: pass
    human_judgment: false

duration: ~40min
completed: 2026-09-11
status: complete
---

# Phase 16 Plan 02: Control Support Matrix -- Reducer and Hayes-Side Predicate Tests Summary

**13 new tests pin D16-01/D16-02/D16-03/D16-11 against the real v1_5 registry and EMS blobs, plus D16-12's exact precedence tuple, D16-13's exhaustive MACHINE_READY iff (2,916 calls), and CTRL-03's ordered/deterministic blocking_reason -- no `src/` change needed since neither reducer constant carries a claim-vocabulary comment.**

## Performance

- **Duration:** ~40 min
- **Completed:** 2026-09-11T15:04:39Z
- **Tasks:** 2
- **Files modified:** 1 (`tests/test_demo0_control_support_matrix.py`)

## Accomplishments

- **Task 1 (tracer):** `test_a_real_supported_row_is_blocked_by_header_and_code` walks one real
  row end to end. `_first_real_supported_row_control_id` selects the first control, in
  `EXPECTED_CONTROL_IDS` order, whose v1_5 registry row (read via `read_blob_bytes_at` at the
  resolved Hayes HEAD) is `supported: true` and `implementation_state: IMPLEMENTED`, and whose
  EMS-side condition 3 (catalog/scope-registry agreement) is DEMONSTRATED -- computed, never
  hard-coded (the real answer at this pin is `EMS-CTRL-009`, matching 16-01-SUMMARY's own
  example, but the test never asserts that literal). The test then asserts condition 5 is
  NOT_DEMONSTRATED with both `REGISTRY_HEADER_CONTRADICTS_ROWS` and
  `EVALUATOR_CODE_NOT_ADMITTED`, that the evidence names
  `evaluator_registry.py` alongside an `AUTHORITY_REFUSED_*` reason, that the row's
  `machine_support_state` is `AUTHORITY_GAP`, that `blocking_reason` names both `#5` and `#6`,
  and that `demo_eligible` is `False`. Guarded on a live measurement of `path_git_state` +
  `classify_from_git_state` for `evaluator_registry.py`: `pytest.fail`s by name if the module has
  become `PUBLISHED`, rather than silently passing on stale data.
- **Task 2:** 12 further tests, in two groups.
  - **Remaining Hayes-side predicates** (D16-01, D16-02, D16-03, D16-11):
    `test_every_supported_row_names_the_header_contradiction` recomputes, in-test, which
    `implementation_state` values disagree between the v1_5 header and its own rows (measured:
    `IMPLEMENTED`, `PLANNED_AUTOMATED`, `PLANNED_HYBRID` all disagree at this pin, but only
    `IMPLEMENTED` is reachable through condition 5's own early-return gates) and asserts every
    row's `REGISTRY_HEADER_CONTRADICTS_ROWS` presence matches that recomputation exactly.
    `test_the_registry_header_findings_are_computed_not_asserted` asserts the matrix's top-level
    `registry_header_findings` field equals a fresh call to `registry_header_findings` over the
    same parsed blob, and that a synthetic registry with a corrected header returns `[]`.
    `test_evaluator_code_must_be_published_for_condition_five` asserts no real row reaches
    condition 5 DEMONSTRATED while the module is non-PUBLISHED (guarded the same way as Task 1),
    then constructs a synthetic source set -- real rows, corrected header, fully admitted
    evaluator code -- and shows it reaches DEMONSTRATED/`EVALUATOR_CONFIRMED`.
    `test_unsupported_rows_fail_condition_five` asserts every real `supported`-not-true row FAILs
    condition 5 with `REGISTRY_DECLARES_UNSUPPORTED` (measured: 56 of 80 rows).
    `test_the_published_rules_file_set_is_derived_at_run_time` recomputes the published
    rules-file set from `path_git_state`/`classify_from_git_state` over every on-disk
    `registry/*_rules*.json` match, asserts it equals the matrix's own
    `published_rules_files.published_paths`, and (the set is empty at this pin -- 0 of 11
    on-disk files tracked) asserts every row's condition 4 is
    `NOT_DEMONSTRATED`/`ROUTE_NO_ADMITTED_RULES_FILE` and every `collector` field is `NO_SOURCE`.
    `test_published_mode_admits_only_tracked_test_modules` asserts no real row reaches conditions
    7-10 DEMONSTRATED while no admitted (PUBLISHED) test module imports an evaluator family
    (measured: zero), then drives `_evaluate_test_evidence_condition` directly with a synthetic
    PUBLISHED entry (reaches DEMONSTRATED, lists the node ID) and the same entry marked CANDIDATE
    (stays NOT_DEMONSTRATED).
  - **The reducer's order, totality, iff and rendering** (D16-12, D16-13, CTRL-02/CTRL-03 edges):
    two new test-file helpers, `_condition` (a synthetic condition entry) and `_full_conditions`
    (all ten keys DEMONSTRATED, with overrides), back six new tests.
    `test_state_precedence_is_pinned` asserts `MACHINE_SUPPORT_STATE_PRECEDENCE` equals its
    literal order exactly, plus the two constructed ties from the plan's `<behavior>` block
    (`AUTHORITY_GAP` beats `UNSUPPORTED`; `COLLECTOR_GAP` beats `PARTIAL`).
    `test_every_machine_support_state_is_reachable` constructs one synthetic condition map per
    state and asserts each of the nine is actually selected.
    `test_machine_ready_iff_six_conditions` sweeps `itertools.product` over all `3**6 = 729`
    status combinations of the six machine-side keys, crossed with both human-review flags and
    both runtime-evidence flags (2,916 total calls), and asserts `MACHINE_READY` holds if and
    only if all six are DEMONSTRATED.
    `test_nine_demonstrated_and_one_other_is_ineligible` asserts, for every key and both
    non-DEMONSTRATED statuses, `demo_eligible` is `False` and `blocking_reason` names exactly
    that key; also that removing any one key gives `False`, and all ten DEMONSTRATED gives `True`
    with `blocking_reason is None`.
    `test_blocking_reason_order_is_numeric` asserts a map with keys `2` and `10` both
    non-DEMONSTRATED renders `#2` before `#10`, and that two deep-copied equal maps render
    byte-identical strings.
    `test_every_row_rederives_from_its_own_fields` recomputes `demo_eligible`,
    `machine_support_state` and `blocking_reason` from every real row's own
    `eligibility_conditions`/`requires_human_review`/`requires_runtime_evidence` fields and
    compares each to the stored value.
  - No `# enforced-by:` marker was added anywhere: neither `MACHINE_SUPPORT_STATE_PRECEDENCE`'s
    nor `MACHINE_SIDE_CONDITION_KEYS`' attached comment uses any of the ten frozen
    claim-vocabulary stems `test_portfolio_enforced_claim_gate.py` scans for, so per the plan's
    own instruction `src/hayes_verify/demo0_control_support_matrix.py` carries zero diff in this
    plan.

## Task Commits

1. **Task 1: Tracer -- one real supported row through condition 5, the reducer and
   blocking_reason** - `854aabc401` (test)
2. **Task 2: Pin the remaining Hayes-side predicates and the reducer's order, totality, iff and
   rendering** - `7c87b1e3f4` (test)

_Note: this plan is `type: execute`, not `type: tdd`; Task 1 carries `type="tracer"` (a single
production-quality commit, not a RED/GREEN pair) and Task 2 carries `tdd="true"` but is a single
test-only commit since no `src/` change was required -- there is no separate GREEN commit because
every test in Task 2 passed against the already-shipped 16-01 implementation without needing a
production-code change._

Both task commits were produced by writing the full Task 1 + Task 2 test content once, then
splitting it into the two commits above by restoring the pre-edit file via `git show HEAD:<path>`
(a read-only blob read, not `git checkout --`), applying Task 1's addition alone, running its own
`<verify>`/`<acceptance_criteria>`/wider-regression gate, committing, then reapplying the Task 2
additions on top and repeating the gate before the second commit -- preserving the
one-commit-per-task contract.

## Files Created/Modified

- `tests/test_demo0_control_support_matrix.py` - 13 new tests (1 in Task 1, 12 in Task 2), plus
  four new helpers (`_first_real_supported_row_control_id`, `_admitted_code_entry`, `_condition`,
  `_full_conditions`) and an `itertools` import

## Decisions Made

See `key-decisions` in frontmatter. In summary: no `src/` edit was needed (neither reducer
constant's comment trips the claim-vocabulary gate); the synthetic condition-5 arm mutates only
the header count and evaluator-code admission, leaving the real rows and the real header
disagreement intact; the synthetic test-evidence entries use a fabricated (never-existing) test
path since `_evaluate_test_evidence_condition` never checks file existence.

## Deviations from Plan

None - plan executed exactly as written. All choices made (the exact synthetic condition maps
used to hit each of the nine states in `test_every_machine_support_state_is_reachable`, the
fabricated test-evidence path, leaving `src/` untouched) fall within the plan's own `<action>`
text or Claude's-discretion rendering choices already recorded in `16-CONTEXT.md`.

## Issues Encountered

None. Task 1's tracer feedback gate (its own `<verify>` re-run) passed on first try against the
real EMS pin and Hayes registry; every real-data assumption used by a guard (`evaluator_registry.py`
non-PUBLISHED, zero published rules files, zero admitted test evidence) was independently measured
against the live tree before being relied on, and all measured as expected.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `tests/test_demo0_control_support_matrix.py` now pins every must-have truth this plan's
  frontmatter lists: D16-01, D16-02, D16-03, D16-11 against real data with synthetic opposite
  arms; D16-12's exact precedence and reachability; D16-13's exhaustive MACHINE_READY iff;
  CTRL-03's ordered, deterministic, self-rederiving `blocking_reason`/`demo_eligible`. No outcome
  count (eligible, machine-ready, or per-state) is pinned anywhere in this file, consistent with
  CTRL-04.
- Plan `16-03` (mutation-kill tests, per the phase's own artifact table) can build directly on
  this plan's `_condition`/`_full_conditions`/`_admitted_code_entry` helpers and the
  `_first_real_supported_row_control_id` selector rather than re-deriving synthetic condition
  maps from scratch.
- No blockers.

## Self-Check: PASSED

- `tests/test_demo0_control_support_matrix.py` - FOUND, 32 tests collected, 32 passed
- Commit `854aabc401` - FOUND in `git log --oneline --all`
- Commit `7c87b1e3f4` - FOUND in `git log --oneline --all`
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py
  tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py
  --basetemp=.pytest-temp` - 54 passed (plan-level `<verification>`)
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py
  tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py
  --basetemp=.pytest-temp` - 262 passed, 0 failed (wider regression, orchestrator override #5)
- `./.venv/Scripts/python.exe -m ruff check tests/test_demo0_control_support_matrix.py
  src/hayes_verify/demo0_control_support_matrix.py` - All checks passed
- Line-length check (`len(l) > 100` over both files) - `OVER []`
- `git status --short -- src/hayes_verify/demo0_control_support_matrix.py` - clean, no diff
- `git status --short -- registry/` - unchanged from pre-plan baseline; no path under `registry/`
  staged or modified

---
*Phase: 16-control-support-matrix*
*Completed: 2026-09-11*
