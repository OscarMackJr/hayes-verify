---
phase: 16-control-support-matrix
plan: "03"
subsystem: reconciliation-tooling
tags: [demo0, control-support-matrix, mutation-testing, ctrl-03, roadmap-sc2]

requires:
  - phase: 16-control-support-matrix
    plan: "02"
    provides: "13 tests pinning D16-01, D16-02, D16-03, D16-11, D16-12, D16-13 and the
      CTRL-02/CTRL-03 reducer edges, plus the _condition/_full_conditions/_admitted_code_entry/
      _first_real_supported_row_control_id helpers this plan builds alongside (not on top of --
      this plan's own harness is a fresh module)"
provides:
  - "tests/test_demo0_control_support_matrix_mutation_kills.py -- a fresh mutation-kill harness
    (apply_mutant, Mutant, _REAL_SOURCES, _fresh_sources, _all_green_sources,
    _demonstrated_target, _MUTANTS (M16-01..M16-06), _KILLERS, _DRIVING_TEST_NAMES, observe_red)
    proving D16-07's rename/absence arm, both CTRL-03 inversions, and every live-uniform
    condition arm by mutation or synthetic opposite-arm construction"
  - ".planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md -- the six-mutant registry,
    pinned to _MUTANTS by a parsing test"
  - ".planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md -- appended: verbatim
    collect-only, observe_red and passing-runner captures for CTRL-03's two inversions"
affects: [16-04, 16-05, 16-06, 19-demo0-summary-and-report]

actuals:
  tokens: 13257
  tasks: 3
  commits: 3
  plan_head_before: "1e68c92a248d72286d2e410eb6e12f29e66a468b"

tech-stack:
  added: []
  patterns:
    - "A fresh, self-contained mutation-kill harness per phase/module, reproducing
      test_demo0_population_gate_mutation_kills.py's shape (apply_mutant, frozen Mutant
      dataclass, a parsed-and-pinned Markdown ledger) without importing it -- the two module
      surfaces share no code, per that file's own sweep-and-scope convention"
    - "Explicit plain-string assert messages in every killer, never a raw dict/list object --
      pytest's assertion-rewrite machinery runs a non-string assert message through saferepr
      (sorts dict keys, truncates dicts/strings), which silently breaks any code that expects a
      mutant's message_substring to be reliably present in str(exc)"

key-files:
  created:
    - tests/test_demo0_control_support_matrix_mutation_kills.py
    - .planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md
  modified:
    - .planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md

key-decisions:
  - "Assert messages in every killer function are explicitly composed plain strings (f-strings),
     never the raw row dict/list objects the plan's own prose implies passing directly -- found
     mid-execution that pytest's assertion-rewrite mechanism converts a non-string assert message
     via saferepr, which sorts dict keys alphabetically and truncates both dicts and long embedded
     strings (reprlib's maxdict/maxstring defaults), making 'is the mutant's message_substring
     present in str(exc)' depend on truncation-boundary luck rather than on what the code actually
     computed. M16-05/M16-06 (checking demo_eligible, an 'is' comparison with no pytest-generated
     diff text) failed under this until fixed; M16-03/M16-04 happened to pass only because their
     failing assertion was an '==' comparison whose own pytest-generated diff independently
     embedded the needed value. Fixed for all killers, not just the two that failed, since the
     M16-01/M16-02/M16-03/M16-04 passes were themselves fragile luck, not a genuine guarantee."
  - "_all_green_sources(control_id) is a single shared helper (not per-inversion), editing a
     _fresh_sources() deep copy so every condition except 6 is DEMONSTRATED -- condition 6 is
     replaced separately, only inside the eligibility inversion's own apply_mutant context, since
     D16-09 pins it constant and eligibility would otherwise be unreachable by any input"
  - "control_id for the CTRL-03 inversions and Task 3's reachability tests is computed once via
     _first_control_id_with_family() (first EXPECTED_CONTROL_IDS-order control whose real v1_5
     registry row carries a string family), never hard-coded, matching the plan's own instruction"
  - "Task 3's six reachability tests are not added to _DRIVING_TEST_NAMES: with one-killer-per-
     mutant sweeping, test_every_declared_mutant_is_killed_by_its_named_control only ever calls the
     two functions in _KILLERS, so none of the six is ever at risk of being mistaken for a killer"

patterns-established:
  - "Reachability-over-opposite-arm tests (Task 3): for every condition key the live data holds
     uniform, construct one synthetic source edit per possible non-live status/reason-code and
     assert the evaluator function returns it, rather than trusting a single green run"

requirements-completed: [CTRL-03]

coverage:
  - id: D1
    description: "D16-07's rename and absence arms, which have 0 live mismatches, are proved by
      mutation over a deep copy of the real sources: M16-01 (renamed control_name) and M16-02
      (absent control_name), both killed by test_every_real_row_confirms_identity walking every
      row from m.classify_control_rows"
    requirement: "CTRL-03"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_name_mismatch_mutant_kills_condition_one"
        status: pass
    human_judgment: false
  - id: D2
    description: "CTRL-03 inversion 1 (D16-13): an unsupported evaluator can never reach
      MACHINE_READY -- proved by two independent code-mutant adversaries (M16-03, M16-04), each
      observed RED against its own named defect via observe_red before being trusted"
    requirement: "CTRL-03"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_machine_ready_inversion_unsupported_evaluator"
        status: pass
      - kind: other
        ref: "16-RED-OBSERVATIONS.md Plan 16-03 Task 2 -- observe_red('M16-03') and observe_red('M16-04'), both EXIT=1"
        status: pass
    human_judgment: false
  - id: D3
    description: "CTRL-03 inversion 2: a control with no evidence authority can never reach
      demo_eligible -- proved by two independent code-mutant adversaries (M16-05, M16-06), each
      observed RED against its own named defect via observe_red before being trusted"
    requirement: "CTRL-03"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_eligibility_inversion_no_evidence_authority"
        status: pass
      - kind: other
        ref: "16-RED-OBSERVATIONS.md Plan 16-03 Task 2 -- observe_red('M16-05') and observe_red('M16-06'), both EXIT=1"
        status: pass
    human_judgment: false
  - id: D4
    description: "Every condition arm the live 80-row matrix holds uniform (2, 4, 6, 7, 8, 9, 10)
      is proved able to produce its opposite status on synthetic sources, except condition 6 which
      D16-09 pins constant and which is proved never DEMONSTRATED by the real evaluator; condition
      5's DEMONSTRATED arm (never reached live) is proved reachable in isolation alongside its
      other five arms"
    requirement: "CTRL-03"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_condition_two_reaches_demonstrated_only_when_cleared"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_condition_four_reaches_each_status"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_condition_five_reaches_each_status"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_conditions_seven_to_ten_reach_demonstrated"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_condition_six_is_never_demonstrated"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_the_all_green_row_is_partial_without_named_tests"
        status: pass
    human_judgment: false
  - id: D5
    description: "16-MUTATION-LEDGER.md lists exactly the registry's six mutant IDs and killers,
      pinned by a parsing test that asserts the (kind, swapped attribute, killer, message
      substring) tuple matches _MUTANTS exactly"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_the_mutation_ledger_matches_the_registry"
        status: pass
    human_judgment: false
  - id: D6
    description: "The harness restores every swapped module attribute, and every declared mutant
      is killed by its named control -- no mutant escapes its own apply_mutant context into a
      later test in the same session"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_the_harness_restores_every_swapped_attribute"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control"
        status: pass
    human_judgment: false

duration: ~55min
completed: 2026-09-11
status: complete
---

# Phase 16 Plan 03: Control Support Matrix -- Mutation-Kill Proofs Summary

**A fresh mutation-kill harness of six named mutants (M16-01..M16-06) proves D16-07's 0-live-mismatch
rename/absence arm and both CTRL-03 inversions -- an unsupported evaluator can never reach
MACHINE_READY, a control with no evidence authority can never reach demo_eligible -- each inversion
observed RED against two independent named defects before being trusted; six further tests prove
every live-uniform condition arm reachable to its opposite status.**

## Performance

- **Duration:** ~55 min
- **Started:** 2026-09-11 (task 1 commit 11:26:33-04:00)
- **Completed:** 2026-09-11T15:52:09Z (task 3 commit)
- **Tasks:** 3
- **Files modified:** 3 (2 created, 1 appended)

## Accomplishments

- New `tests/test_demo0_control_support_matrix_mutation_kills.py` (817 lines): a self-contained
  mutation-kill harness reproducing `test_demo0_population_gate_mutation_kills.py`'s shape fresh
  (`apply_mutant`, frozen `Mutant` dataclass, a parsed-and-pinned Markdown ledger) without
  importing it.
  - **M16-01/M16-02 (kind `input`, D16-07):** `load_matrix_sources` swapped for a wrapper
    returning a deep copy of the real sources with EMS-CTRL-042's catalog `control_name` either
    renamed (`" (renamed)"` suffix) or deleted entirely. Killed by
    `test_every_real_row_confirms_identity`, which walks every row from `m.classify_control_rows`
    and requires condition 1 DEMONSTRATED for all 80.
  - **M16-03/M16-04 (kind `code`, CTRL-03 inversion 1, D16-13):** `_evaluate_evaluator_condition`
    swapped to unconditionally confirm, and `select_machine_support_state` swapped to ignore
    condition 5 in its own precedence check. Both killed by
    `test_machine_ready_inversion_unsupported_evaluator`, which builds an all-green row
    (`_all_green_sources`), flips `supported` to `False`, and requires the state to stay
    `UNSUPPORTED` (never `MACHINE_READY`); a third leg (`PLANNED_AUTOMATED`, not `IMPLEMENTED`)
    asserts the same.
  - **M16-05/M16-06 (kind `code`, CTRL-03 inversion 2):** `_evaluate_evidence_condition` swapped
    to unconditionally agree, and `derive_demo_eligible` swapped to ignore condition key `"3"`.
    Both killed by `test_eligibility_inversion_no_evidence_authority`, which builds an all-green
    row (condition 6 separately replaced via a nested `apply_mutant` on
    `_evaluate_target_technology_condition`, since D16-09 otherwise pins it constant), then removes
    the evidence authority three different ways (deleted, source not admitted, values disagree)
    and requires `demo_eligible` to stay `False` and `blocking_reason` to name `#3` each time.
  - **Six reachability tests (Task 3, none a killer):** `test_condition_two_reaches_demonstrated_
    only_when_cleared` (the three live NOT_DEMONSTRATED reason codes -- measured via `Counter`
    over all 80 rows: `APPLICABILITY_CLASSIFICATION_PROVISIONAL`, `APPLICABILITY_AUTHORITY_
    ARCHIVE_SCOPED`, `APPLICABILITY_REQUIRES_TARGET_CLASSIFICATION`, each at count 80 -- cleared
    together give DEMONSTRATED, clearing any two leaves NOT_DEMONSTRATED with exactly the
    remaining one); `test_condition_four_reaches_each_status` (all four D16-03 route arms);
    `test_condition_five_reaches_each_status` (all six D16-01/D16-02 evaluator arms, isolated one
    reason code at a time); `test_conditions_seven_to_ten_reach_demonstrated` (D16-11's
    named-test admission plus both failure arms); `test_condition_six_is_never_demonstrated`
    (D16-09's constant arm, disclosed as such, no opposite arm to reach);
    `test_the_all_green_row_is_partial_without_named_tests` (PARTIAL reachable through the real
    row builder, not only through 16-02's synthetic condition-map reducers).
  - **Measured uniform-key set** (via
    `python -c "...{k: sorted({r['eligibility_conditions'][k]['status'] for r in m['rows']}) for k in [str(i) for i in range(1,11)]}"`
    over the committed 80-row matrix): `{'1': DEMONSTRATED, '2': NOT_DEMONSTRATED,
    '3': [DEMONSTRATED, FAILED], '4': NOT_DEMONSTRATED, '5': [FAILED, NOT_DEMONSTRATED],
    '6': NOT_DEMONSTRATED, '7'..'10': NOT_DEMONSTRATED}`. Uniform keys 1, 2, 4, 6, 7, 8, 9, 10 each
    map to one of the tests above (1 to the D16-07 mutation kills; 2, 4, 6, 7-10 to Task 3's own
    tests); non-uniform keys 3 and 5 already vary live (3 from Plan 16-01's identity-name work, 5
    from Plan 16-02's `test_evaluator_code_must_be_published_for_condition_five`), and 5's own
    never-live DEMONSTRATED arm is additionally covered by this plan's
    `test_condition_five_reaches_each_status`.
- `.planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md`: created in Task 1 with
  M16-01/M16-02, extended in Task 2 to all six mutants. Pinned to `_MUTANTS` by
  `test_the_mutation_ledger_matches_the_registry`.
- `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md`: appended (never rewritten)
  with the `## Plan 16-03 Task 2` section -- `--collect-only` single-selection lines for both
  inversion tests, verbatim `observe_red` tracebacks (all four `EXIT=1`) for M16-03..M16-06, and
  the unmutated-killers `2 passed` line.

## Task Commits

1. **Task 1: Tracer -- the harness plus one real input mutant (D16-07 rename) killed end to end** -
   `422a80cd66` (test)
2. **Task 2: The two CTRL-03 inversions, each observed RED against its named defect first** -
   `fce1b3ccfc` (test)
3. **Task 3: Prove every live-uniform condition arm can produce its opposite status** -
   `28933476fc` (test)

_Note: this plan is `type: execute`; Task 1 carries `type="tracer"` (a single production-quality
commit, its own `<verify>` re-run before expansion per the tracer feedback gate); Tasks 2 and 3 are
each a single test-only commit -- no `src/` change was required or made in any task._

## Files Created/Modified

- `tests/test_demo0_control_support_matrix_mutation_kills.py` - the mutation-kill harness (817
  lines, 13 tests, six mutants)
- `.planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md` - the mutant registry table
- `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md` - appended with Task 2's
  verbatim RED captures

## Decisions Made

See `key-decisions` in frontmatter. In summary: every killer's assert message is an explicitly
composed plain string rather than a raw dict/list, after discovering mid-execution that pytest's
assertion-rewrite machinery runs non-string assert messages through `saferepr` (dict-key sorting
plus dict/string truncation), which made two of the six killers' `message_substring` checks
fail non-deterministically depending on truncation boundaries rather than on the actual computed
defect; `_all_green_sources` is one shared helper across both inversions and Task 3's reachability
tests rather than one per inversion; `control_id` is always computed via
`_first_control_id_with_family()`, never hard-coded.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Assert messages using raw dict/list objects made two killers'
`message_substring` checks unreliable under pytest's assertion rewriter**
- **Found during:** Task 2, first run of `test_every_declared_mutant_is_killed_by_its_named_control`
  after adding M16-05/M16-06
- **Issue:** Passing a raw `row` dict (or `failures` list) as an `assert`'s message argument, as
  the plan's own prose implies ("Killer 2; substring 'demo_eligible'" checked against `str(exc)`),
  is unreliable under pytest: pytest's assertion-rewrite hook converts a non-string message via
  `saferepr`, which sorts dict keys alphabetically and truncates both dicts (`reprlib.maxdict`)
  and embedded strings (`reprlib.maxstring`) before constructing the `AssertionError`. M16-05 and
  M16-06's first failing assertion was `row["demo_eligible"] is False, row` -- an `is` comparison,
  so pytest generates no diff text embedding the key name, and `"demo_eligible"` (alphabetically
  the 8th key) fell outside `saferepr`'s truncated first ~4 sorted keys. Diagnosed by writing a
  throwaway script (not committed) that dumped the full, untruncated `AssertionError.args` to a
  file, which showed the message started mid-dict at `'applicability_authority_source'`
  (alphabetically first) rather than at `'control_id'` (insertion-order first) -- proving the
  `saferepr` conversion, not a logic bug in the mutants or killers themselves. M16-01..M16-04
  happened to pass only because their failing assertions used `==` (pytest's own generated
  diff for equality comparisons independently embeds both operand values, regardless of the
  custom message's truncation) -- a fragile coincidence, not a genuine guarantee.
- **Fix:** Rewrote every killer's assert messages (`test_every_real_row_confirms_identity`,
  `test_machine_ready_inversion_unsupported_evaluator`, `_assert_ineligible_condition_three`,
  `test_eligibility_inversion_no_evidence_authority`) to use explicitly composed f-string
  messages -- plain strings are used by pytest as-is, with no `saferepr` conversion -- so every
  mutant's `message_substring` is guaranteed present in `str(exc)` regardless of dict size, key
  order, or string length.
- **Files modified:** `tests/test_demo0_control_support_matrix_mutation_kills.py`
- **Verification:** `test_every_declared_mutant_is_killed_by_its_named_control` (all six mutants
  killed with their exact substrings), the four `observe_red` verbatim RED captures in
  `16-RED-OBSERVATIONS.md`, and the wider regression gate (275 passed).
- **Committed in:** `fce1b3ccfc` (Task 2 commit)

---

**Total deviations:** 1 auto-fixed (1 bug). **Impact:** the fix strengthens every killer in the
file, not just the two that visibly failed -- the M16-01..M16-04 passes were themselves fragile
luck rather than a guarantee, and the same defect class could have silently resurfaced on any
future killer whose failing assertion happened to be an `is`/`in`/boolean check rather than `==`.
No scope creep: the fix stays entirely inside this plan's own new test file.

## Issues Encountered

The tracer feedback gate (Task 1's own `<verify>` re-run) passed on first try against the real EMS
pin and Hayes registry, with no fix-attempt cycles needed. The Rule 1 deviation above was found and
fixed within Task 2's own verification loop, before that task's commit.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `src/hayes_verify/demo0_control_support_matrix.py` is byte-identical to its state at wave start
  (`git diff --quiet` clean throughout all three tasks) -- this plan added proof, not production
  code.
- The six-mutant ledger and the `_all_green_sources`/`_demonstrated_target`/
  `_first_control_id_with_family` helpers are available for any later phase-16 plan that needs a
  synthetic all-DEMONSTRATED control row.
- No blockers for `16-04`.

## Self-Check: PASSED

- `tests/test_demo0_control_support_matrix_mutation_kills.py` - FOUND, 13 tests collected, 13
  passed
- `.planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md` - FOUND, 6 rows, self-count
  `6 6`
- `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md` - FOUND, Task 2 section
  appended, historical Deviation-fix section unchanged
- Commit `422a80cd66` - FOUND in `git log --oneline --all`
- Commit `fce1b3ccfc` - FOUND in `git log --oneline --all`
- Commit `28933476fc` - FOUND in `git log --oneline --all`
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py
  tests/test_demo0_control_support_matrix.py --basetemp=.pytest-temp` - 45 passed (plan-level
  `<verification>`)
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py
  tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py
  --basetemp=.pytest-temp` - 275 passed, 0 failed (wider regression, orchestrator override #5)
- `./.venv/Scripts/python.exe -m ruff check tests/test_demo0_control_support_matrix_mutation_kills.py`
  - All checks passed
- Line-length check (`len(l) > 100` over the new test file) - `OVER []`
- CR-byte count over both `.planning/*.md` files touched - `0` for each
- `git diff --quiet -- src/hayes_verify/demo0_control_support_matrix.py` - clean, no diff
- `git status --short -- registry/` - unchanged from pre-plan baseline; no path under `registry/`
  staged or modified

---
*Phase: 16-control-support-matrix*
*Completed: 2026-09-11*
