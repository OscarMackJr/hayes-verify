---
phase: 15-authority-resolution-discovery
plan: 05
subsystem: infra
tags: [population-gate, mutation-kill, fail-closed, mutation-testing, authority-resolution]

# Dependency graph
requires: ["15-04"]
provides:
  - "tests/test_demo0_population_gate_mutation_kills.py -- PM-01..PM-09 in-process mutation-kill harness (13 tests: 8 per-arm killers + 5 driving/ledger tests) proving all eight refusal arms of evaluate_population fire for the right reason, including both legs of arm 8's widened corroborator-disagreement condition"
  - ".planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md -- nine-row mutant ledger with verbatim observed kill messages, pinned == to _MUTANTS by a named test"
affects: [15-06, 15-07, 15-08, 15-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Mutation-of-the-loader, not mutation-of-the-gate: apply_mutant swaps ONLY load_population_sources (the module's one impure attribute) for a factory returning the real, once-loaded EMS sources with one deliberate corruption -- the REAL, unmutated evaluate_population then classifies the corrupted data, so a 'kill' proves the gate correctly refuses real-shaped corrupted data, not that a code mutant broke a passing test"
    - "Self-exclusion guard against harness self-recursion: _DRIVING_TEST_NAMES excludes this file's own three driving tests and two ledger tests from _module_level_test_names, so run_module_tests(this_module) -- required by the plan to run over the harness's OWN file -- can never re-enter the driving test that called it"
    - "Per-arm assertions sensitive to exactly one mutant: each killer test's assertion is true on the real catalog (so it is green standalone and at baseline) and false, naming the specific mutated ID/count, only when its own targeted corruption is present -- discriminating even under cross-contamination from OTHER mutants' concurrently-mutated load_population_sources during the same sweep, since the driving test only ever inspects its own target's named key in the merged failures dict"

key-files:
  created:
    - tests/test_demo0_population_gate_mutation_kills.py
    - .planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md
  modified: []

key-decisions:
  - "PM-09 carries TWO independently-killed MutantTargets under one Mutant('PM-09', ...) entry, not one -- required by the prior-wave deviation notice: plan 15-04 widened arm 8 (POPULATION_CORROBORATOR_DISAGREEMENT) to fire on EITHER ID-set disagreement OR declared-count disagreement (scope.json's own scope_count vs the catalog-derived count), both under the single reason code. A single mutant proving only one leg would leave the other unproven -- the exact 'one leg passes with the feature disabled' shape this plan exists to prevent. _shift_one_corroborator_id (leg a, killed by test_a_corroborator_that_disagrees_by_one_id_is_refused_by_its_own_arm) and _mismatch_corroborator_declared_count (leg b, killed by test_a_corroborator_declared_count_disagreement_is_refused_by_its_own_arm, a NEW test not named in the plan's literal text) each isolate their own condition -- leg a leaves scope_count untouched, leg b leaves the ID sets untouched -- so neither leg's mutant can accidentally be killed by the other's detection path. This widens the plan's literal 'nine distinct message substrings' acceptance bar to ten (measured: 9 Mutant entries, 10 MutantTargets, 10 distinct message_substring values), and the ledger keeps nine rows (one per Mutant) with PM-09's single row naming both legs' killer tests and both legs' verbatim messages."
  - "_DRIVING_TEST_NAMES self-exclusion guard, not present in the Phase 14 analog. Phase 14's harness only ever drives OTHER modules (four gate modules it imports), never itself, so run_module_tests never risked re-entering its own caller. Plan 15-05's Task 1 explicitly requires running run_module_tests 'over this module' (the harness file itself), since the population gate's killer tests live in test files, not in demo0_population_gate.py (which has zero test_* functions of its own). Without excluding this file's five infrastructure tests (three driving, two ledger) from discovery, test_every_declared_mutant_is_killed_by_its_named_control would call run_module_tests(this_module), which would re-run that same driving test, recursing without bound. Verified: the file runs and terminates in 0.4s across all 13 tests with no recursion."

requirements-completed: [AUTH-03]

# Metrics
duration: ~55min
completed: 2026-09-10
---

# Phase 15 Plan 05: Population Gate Mutation-Kill Proof Summary

**Nine PM-01..PM-09 mutants (ten independently-killed targets) prove all eight refusal arms of the
80-control population gate fire for the right reason against real-catalog-shaped corrupted data,
including both independently-fired conditions of arm 8's plan-`15-04`-widened corroborator check.**

## Performance

- **Duration:** ~55 min
- **Completed:** 2026-09-10 (session-relative)
- **Tasks:** 2 / 2
- **Files created:** 2 (`tests/test_demo0_population_gate_mutation_kills.py`,
  `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md`)
- **Files modified:** 0 -- `src/hayes_verify/demo0_population_gate.py` is byte-for-byte unchanged
  from plan `15-04`'s commit (`git diff --quiet` exits 0, confirmed both mid-plan and at close)

## Accomplishments

- **All ten mutant kills observed and verified**, verbatim, in one run (Step A capture, throwaway
  script kept in the scratchpad directory, never committed):

  | ID | Killer test | Observed message (lead sentence, verbatim) |
  |---|---|---|
  | PM-01 | `test_a_dropped_id_is_refused_as_a_short_population` | `PM-01 killer: EMS-CTRL-042 is missing from the population` |
  | PM-02 | `test_a_duplicated_id_is_refused_as_a_duplicate` | `PM-02 killer: EMS-CTRL-017 is duplicated in the population` |
  | PM-03 | `test_a_missing_endpoint_is_refused_by_name` | `PM-03 killer: EMS-CTRL-001 endpoint is missing` |
  | PM-04 | `test_a_missing_endpoint_is_refused_by_name` | `PM-04 killer: EMS-CTRL-080 endpoint is missing` |
  | PM-05 | `test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals` | `PM-05 killer: the 'controls' list is present but has length 0` |
  | PM-06 | `test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals` | `PM-06 killer: the 'controls' key is missing entirely from the parsed catalog` |
  | PM-07 | `test_an_eighty_first_control_is_refused_as_a_long_population` | `PM-07 killer: observed unique count 81 exceeds 80` |
  | PM-08 | `test_a_non_dict_catalog_is_refused_as_malformed` | `PM-08 killer: catalog is not a dict, observed type: list` |
  | PM-09a | `test_a_corroborator_that_disagrees_by_one_id_is_refused_by_its_own_arm` | `PM-09a killer: catalog/corroborator ID sets differ, symmetric difference ['EMS-CTRL-055', 'EMS-CTRL-999']` |
  | PM-09b | `test_a_corroborator_declared_count_disagreement_is_refused_by_its_own_arm` | `PM-09b killer: declared scope_count 79 disagrees with derived unique count 80` |

  Full captures (including the complete eleven-field `evaluate_population` result dict per kill)
  are in `15-MUTATION-LEDGER.md`'s "Full verbatim captures" section for two representative rows;
  every row's message column contains its declared `message_substring` (pinned by
  `test_the_mutation_kill_ledger_matches_the_registry`).

- **No mutant survived on first run.** All ten kills fired correctly the first time the sweep was
  run -- no gate fix was needed, unlike plan `15-04`'s own Task 2 (arm-8 widening). This plan only
  *proves* the gate plan `15-04` shipped; it made zero changes to `demo0_population_gate.py`.

- **Nine distinct message substrings widened to ten, disclosed** (see Deviations below):
  `len({t.message_substring for x in _MUTANTS for t in x.targets}) == 10`, all ten distinct,
  measured live.

- **`tests/test_demo0_population_gate.py` + `tests/test_demo0_population_gate_mutation_kills.py`:
  20 passed, 0 failed.** `tests/test_demo0_population_gate_mutation_kills.py` alone: **13 passed**
  (8 per-arm killer tests + 3 driving tests + 2 ledger tests), matching the plan's "at least 13"
  bar. `-k ledger` selects and passes exactly 2 tests.

- `./.venv/Scripts/python.exe -m ruff check tests/test_demo0_population_gate_mutation_kills.py` --
  `All checks passed!`.

- `grep -c "except BaseException" tests/test_demo0_population_gate_mutation_kills.py` -- `1`, with
  the GE-04 hardening comment block reproduced in full (pytest's own outcome exceptions derive
  from `BaseException`, not `Exception`).

- `grep -c "import test_governance_gate_mutation_kills"` -- `0`. The Phase 14 harness's shape is
  reproduced fresh, never imported, per D15-08 and 15-RESEARCH.md's own sweep-and-scope convention.

## Task Commits

1. **Task 1: Build the harness and the nine-mutant registry** -- `2dac097f85` (test) -- includes
   the ledger-pinning tests (`test_the_mutation_kill_ledger_matches_the_registry`,
   `test_the_ledger_parser_reports_a_missing_and_an_extra_row`), written in this task per Task 1's
   own acceptance criterion anticipating that choice ("if you write that test now"); run with
   `--deselect ...test_the_mutation_kill_ledger_matches_the_registry` for this task's own
   verification since the ledger did not exist yet.
2. **Task 2: Write the ledger from observed output and pin it to the registry** --
   `45890d6353` (docs) -- `15-MUTATION-LEDGER.md` only; no test-file changes were needed since
   Task 1 already carried the pinning tests (`git diff --quiet` on the test file between the two
   commits confirms no delta).

## Files Created/Modified

- `tests/test_demo0_population_gate_mutation_kills.py` -- `apply_mutant`, `run_module_tests`
  (with the `BaseException` hardening comment reproduced verbatim), `_module_level_test_names`
  (with `_DRIVING_TEST_NAMES` self-exclusion), `_requires_positional_args`,
  `_module_level_zero_arg_tests`, `MutantTarget`/`Mutant` frozen dataclasses, `_REAL_SOURCES`
  (module-scope, loaded once) and `_fresh_sources()`, nine mutant replacement factories, eight
  per-arm killer tests, `_MUTANTS` (nine `Mutant` entries, ten `MutantTarget`s),
  `_ALL_TARGET_MODULES`, the three driving tests, `_LEDGER_ROW_RE`/`_ledger_rows`, and the two
  ledger tests.
- `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md` -- nine-row table,
  "Why this document exists", "What SC3's five named arms map to" (including the PM-05/PM-06/PM-09
  additional-legs explanation), self-count, "How to add a mutant".

## Decisions Made

See `key-decisions` in the frontmatter: the PM-09 two-leg split (required by the prior-wave
deviation notice in this plan's own dispatch), and the `_DRIVING_TEST_NAMES` self-exclusion guard
(required to prevent the harness recursing into itself, since -- unlike Phase 14's analog, which
only ever drives modules other than itself -- this plan's own Task 1 requires running
`run_module_tests` over the harness's own file).

## Deviations from Plan

### Auto-fixed Issues

**None** -- no bug, missing functionality, or blocking issue was found in the shipped
`demo0_population_gate.py`; every one of the ten mutants killed on the first run.

### Necessary structural deviations, both disclosed and required for correctness

**1. [Rule 2 -- missing correctness property, required by explicit prior-wave dispatch] PM-09 needs
two independently-killed targets, not one, to cover plan 15-04's widened arm 8**
- **Found during:** Task 1, while reading this plan's own `<prior_wave_deviation_you_must_account_for>`
  dispatch block, which explicitly required this before any code was written.
- **Issue:** Plan `15-04` disclosed widening `POPULATION_CORROBORATOR_DISAGREEMENT` to fire on
  EITHER ID-set disagreement OR declared-count disagreement, both under one reason code. This
  plan's literal PM-09 table entry describes only "mutate the corroborator's ID set by one ID" --
  a single condition. A single mutant proving only that condition would leave the declared-count
  leg completely unproven by mutation kill, exactly the risk the dispatch block named.
- **Fix:** `Mutant("PM-09", "corroborator_disagrees", (target_a, target_b))` -- two
  `MutantTarget`s, `_shift_one_corroborator_id` (ID-set leg, isolated by leaving `scope_count`
  untouched) and `_mismatch_corroborator_declared_count` (declared-count leg, isolated by leaving
  the ID sets untouched), each with its own dedicated killer test.
- **Files modified:** `tests/test_demo0_population_gate_mutation_kills.py`,
  `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md` (both created in this
  plan, not pre-existing files edited).
- **Verification:** both legs' kills observed independently and verbatim (PM-09a and PM-09b rows
  above); `test_the_mutation_kill_ledger_matches_the_registry` passes, requiring the ledger's
  single PM-09 row to name both killer tests and contain both message substrings.
- **Committed in:** `2dac097f85` (Task 1, registry + tests), `45890d6353` (Task 2, ledger row).
- **Consequence for the plan's literal acceptance bar:** "nine distinct message substrings"
  becomes ten (measured: `len({t.message_substring for x in _MUTANTS for t in x.targets}) == 10`,
  all distinct). The ledger itself keeps exactly nine rows (`grep -cE "^\| PM-0[1-9] \|" ...` ==
  `9`), since PM-09 is still one `Mutant` entry with one row -- only its `targets` tuple, not the
  registry's or ledger's row count, widened.

**2. [Rule 3 -- blocking correctness issue, found while implementing Task 1's literal instruction]
`run_module_tests` over "this module" would recurse into its own calling test without a guard**
- **Found during:** Task 1, while implementing `test_every_declared_mutant_is_killed_by_its_named_control`
  per its literal instruction to "run `run_module_tests` over this module and over the plan-`15-04`
  test module."
- **Issue:** Unlike `tests/test_governance_gate_mutation_kills.py` (which only ever drives four
  OTHER gate modules, never itself), this plan's population-gate killer tests live in this same
  file (since `demo0_population_gate.py` itself has no `test_*` functions to drive). Calling
  `run_module_tests(sys.modules[__name__])` from inside `test_every_declared_mutant_is_killed_by_its_named_control`
  would discover that same driving test as a zero-arg `test_*` callable and call it again,
  recursing without bound.
- **Fix:** `_DRIVING_TEST_NAMES`, a `frozenset` naming this file's three driving tests and two
  ledger tests, excluded inside `_module_level_test_names` before any test is ever collected for
  `run_module_tests`. This is the only structural addition beyond the Phase 14 analog's own shape;
  every other harness primitive (`apply_mutant`, `run_module_tests`'s `BaseException` handling,
  the dataclass pair) is reproduced verbatim.
- **Files modified:** `tests/test_demo0_population_gate_mutation_kills.py` (created in this plan).
- **Verification:** the full file runs and terminates in `0.40s` across 13 tests with no
  `RecursionError` and no measurable slowdown versus a single-pass estimate.
- **Committed in:** `2dac097f85` (Task 1).

---

**Total deviations:** 2, both structural and required by explicit dispatch instructions or a
correctness constraint discovered while implementing the plan's own literal text -- neither
narrows the gate's proof; the first strengthens it (both of arm 8's conditions are now
independently proven rather than one silently assumed) and the second is a harness-internal fix
with no effect on any observed kill.

## Issues Encountered

None beyond the two items above.

## Measured baseline (repository overrides item 3)

- `git status --porcelain | grep -c "^ M"` -- **7** before this plan started, **7** after Task 1's
  commit, **7** after Task 2's commit. Unchanged throughout.
- `git status --porcelain | grep -c "^??"` -- **255** before this plan started, **256** transiently
  after Task 1's commit created the new (still-untracked-until-added) `15-MUTATION-LEDGER.md` file
  in Task 2's own working copy, **255** again after Task 2's commit.
- `git -C ../ems status --porcelain | wc -l` -- **116**, unchanged throughout. `../ems` was
  read-only for this plan (only read via the module-scope `load_population_sources` call); no
  write, commit, fetch, add, or working-tree change was made there.
- `git diff --diff-filter=D --name-only HEAD~1 HEAD` -- empty after both task commits; no
  unexpected deletions.
- `git diff --quiet -- src/hayes_verify/demo0_population_gate.py` -- exits `0` (clean, unchanged)
  at every checkpoint in this plan, confirmed against plan `15-04`'s commit.

## Self-Check

- `tests/test_demo0_population_gate_mutation_kills.py` -- FOUND, contains `apply_mutant`, 13 tests
- `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md` -- FOUND, contains
  `PM-01`, 9 table rows
- Commit `2dac097f85` -- present in `git log --oneline --all`
- Commit `45890d6353` -- present in `git log --oneline --all`

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

Every refusal arm of `evaluate_population`, including both independently-fired conditions of the
widened corroborator-disagreement arm, is now proven by observed mutation kill rather than by a
count of fixture forms -- AUTH-03 and ROADMAP SC3's "absence and emptiness of the fields it reads,
not only wrong values" requirement is satisfied structurally (PM-05/PM-06) and its corroborator
extension is satisfied structurally too (PM-09a/PM-09b). No blockers identified for the remainder
of Phase 15. Plans `15-06` through `15-09` can cite this plan's mutation-kill proof as AUTH-03's
enforcing mechanism without re-deriving it.

---
*Phase: 15-authority-resolution-discovery*
*Plan: 05*
*Completed: 2026-09-10*

## Self-Check: PASSED

- `tests/test_demo0_population_gate_mutation_kills.py` -- FOUND
- `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md` -- FOUND
- `.planning/phases/15-authority-resolution-discovery/15-05-SUMMARY.md` -- FOUND
- Commit `2dac097f85` -- FOUND in `git log --oneline --all`
- Commit `45890d6353` -- FOUND in `git log --oneline --all`
