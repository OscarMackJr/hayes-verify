# Phase 19 Plan 04 Mutation Ledger

Pinned by `tests/test_demo0_summary_mutation_kills.py::test_the_mutation_ledger_matches_the_registry`,
which parses this table and asserts it cannot drift from that file's own `_MUTANTS` registry. Do
not edit one without the other.

All eighteen mutants swap a real attribute of `hayes_verify.demo0_summary`
(`derive_terminal_status`, `TERMINAL_BLOCKING_REASONS`, or `_semantic_contradictions`) via
`apply_constant_mutant`, restored in a `finally`. `M19-01`..`M19-12` are `kind` `input`: the killer
returns the observed `BLOCKING_REASON` (or, for `M19-12`, a marker naming which exception path
fired), and the test asserts the unmutated call equals the expected reason while the mutated call
differs from it. `M19-13`..`M19-18` are `kind` `ordering`/`function`: the killer asserts internally
and is expected to pass unmutated and raise `AssertionError` under the mutation.

| id | kind | target | mutation | killer | message substring |
|----|------|--------|----------|--------|--------------------|
| M19-01 | `input` | `derive_terminal_status` | `control_population forced to the complete value regardless of the caller's argument` | `_kill_m19_01` | `CONTROL_POPULATION_INCOMPLETE` |
| M19-02 | `input` | `derive_terminal_status` | `counters['SOURCE_CONTROL_SEMANTICS_CHANGED'] forced to 0 regardless of the caller's arg` | `_make_nonzero_killer('SOURCE_CONTROL_SEMANTICS_CHANGED')` | `SOURCE_CONTROL_SEMANTICS_CHANGED_NONZERO` |
| M19-03 | `input` | `derive_terminal_status` | `counters['LIVE_ASSESSMENTS_EXECUTED'] forced to 0 regardless of the caller's argument` | `_make_nonzero_killer('LIVE_ASSESSMENTS_EXECUTED')` | `LIVE_ASSESSMENTS_EXECUTED_NONZERO` |
| M19-04 | `input` | `derive_terminal_status` | `counters['EXTERNAL_REPOSITORIES_MODIFIED'] forced to 0 regardless of the caller's arg` | `_make_nonzero_killer('EXTERNAL_REPOSITORIES_MODIFIED')` | `EXTERNAL_REPOSITORIES_MODIFIED_NONZERO` |
| M19-05 | `input` | `derive_terminal_status` | `counters['PUSHES'] forced to 0 regardless of the caller's argument` | `_make_nonzero_killer('PUSHES')` | `PUSHES_NONZERO` |
| M19-06 | `input` | `derive_terminal_status` | `counters['MERGES'] forced to 0 regardless of the caller's argument` | `_make_nonzero_killer('MERGES')` | `MERGES_NONZERO` |
| M19-07 | `input` | `derive_terminal_status` | `counters['SOURCE_CONTROL_SEMANTICS_CHANGED'] forced to 0 regardless of the caller's arg` | `_make_unresolved_killer('SOURCE_CONTROL_SEMANTICS_CHANGED')` | `SOURCE_CONTROL_SEMANTICS_CHANGED_UNRESOLVED` |
| M19-08 | `input` | `derive_terminal_status` | `counters['LIVE_ASSESSMENTS_EXECUTED'] forced to 0 regardless of the caller's argument` | `_make_unresolved_killer('LIVE_ASSESSMENTS_EXECUTED')` | `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED` |
| M19-09 | `input` | `derive_terminal_status` | `counters['EXTERNAL_REPOSITORIES_MODIFIED'] forced to 0 regardless of the caller's arg` | `_make_unresolved_killer('EXTERNAL_REPOSITORIES_MODIFIED')` | `EXTERNAL_REPOSITORIES_MODIFIED_UNRESOLVED` |
| M19-10 | `input` | `derive_terminal_status` | `counters['PUSHES'] forced to 0 regardless of the caller's argument` | `_make_unresolved_killer('PUSHES')` | `PUSHES_UNRESOLVED` |
| M19-11 | `input` | `derive_terminal_status` | `counters['MERGES'] forced to 0 regardless of the caller's argument` | `_make_unresolved_killer('MERGES')` | `MERGES_UNRESOLVED` |
| M19-12 | `input` | `derive_terminal_status` | `isinstance(value, int) replaces type(value) is int, admitting False as a valid counter` | `_kill_m19_12` | `Demo0SummaryInvalidError` |
| M19-13 | `ordering` | `TERMINAL_BLOCKING_REASONS` | `reversed end to end (shared with M19-14, M19-15, M19-16)` | `_kill_m19_13_population_outranks_nonzero` | `CONTROL_POPULATION_INCOMPLETE` |
| M19-14 | `ordering` | `TERMINAL_BLOCKING_REASONS` | `reversed end to end (shared with M19-13, M19-15, M19-16)` | `_kill_m19_14_nonzero_outranks_unresolved` | `MERGES_NONZERO` |
| M19-15 | `ordering` | `TERMINAL_BLOCKING_REASONS` | `reversed end to end (shared with M19-13, M19-14, M19-16)` | `_kill_m19_15_tier_order_follows_section_seventeen` | `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED` |
| M19-16 | `ordering` | `TERMINAL_BLOCKING_REASONS` | `reversed end to end (shared with M19-13, M19-14, M19-15)` | `test_the_terminal_precedence_order_is_pinned` | `TERMINAL_BLOCKING_REASONS precedence order changed` |
| M19-17 | `function` | `derive_terminal_status` | `wholesale reimplementation that never inspects control_population` | `_kill_m19_01_assertion` | `CONTROL_POPULATION_INCOMPLETE` |
| M19-18 | `function` | `_semantic_contradictions` | `forced to always return [] (no contradiction is ever reported)` | `_kill_m19_18_writer_disagreement_guard` | `DID NOT RAISE` |

## What each mutant simulates

- **M19-01** (D19-06): a defect where `control_population` is never actually consulted --
  `control_population` is silently forced back to the complete value before the real predicate
  runs, so an incomplete population would never block.
- **M19-02..M19-06** (D19-06, per-counter): a defect where one counter's positive-integer value is
  never actually consulted -- that counter is silently forced to `0` before the real predicate
  runs, so a genuinely nonzero counter would never fire its `_NONZERO` reason.
- **M19-07..M19-11** (D19-06, per-counter): the identical override as M19-02..M19-06 (forcing the
  counter to `0`), proven against the `UNRESOLVED` scenario instead -- a genuinely `UNRESOLVED`
  counter would never fire its `_UNRESOLVED` reason either.
- **M19-12** (D19-06): a defect using `isinstance(value, int)` instead of `type(value) is int` --
  `isinstance(False, int)` is `True` in Python, so a `bool` counter would silently be accepted as a
  valid integer instead of raising `Demo0SummaryInvalidError`.
- **M19-13, M19-14, M19-15** (D19-09): three distinct precedence claims -- population outranks a
  nonzero counter, a nonzero counter outranks an unresolved counter, and within a tier section 17's
  declared counter order decides -- all three proven false under the SAME reversed-order mutation
  M19-16 declares. Measured directly this session (see each killer's own docstring in
  `tests/test_demo0_summary_mutation_kills.py` for the exact reversed-order trace); each of the
  three genuinely resolves to a DIFFERENT wrong reason under the reversal, not merely "some other
  string".
- **M19-16** (D19-09): the precedence order itself, pinned against a literal 11-tuple. A reversed
  `TERMINAL_BLOCKING_REASONS` is caught directly by comparing the live constant to the pinned
  literal, independent of any predicate call.
- **M19-17** (D19-06): a wholesale reimplementation of `derive_terminal_status` that never inspects
  `control_population` at all -- structurally different from M19-01's narrow forward-and-override
  wrapper, proving M19-01's own assertion generalises across two different ways the population
  conjunct could be dropped, not tied to one code shape.
- **M19-18** (D19-12/D19-13): `_semantic_contradictions` forced to report no problems ever --
  proven via `tests/test_demo0_terminal_gate_no_ruling.py`'s own writer-disagreement test, invoked
  in-process, so this mutant is caught by an INDEPENDENT test file's assertion rather than a
  same-file duplicate.

No test in this file names, publishes, or activates anything, and no test writes to `schemas/`,
`generated/`, `contracts/`, or `src/hayes_verify/` -- every mutation here is an in-process module
attribute swap, restored in a `finally`, and
`tests/test_demo0_summary_mutation_kills.py::test_the_mutation_harness_restores_every_attribute`
asserts the restoration held for every swapped target.

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo0_summary_mutation_kills.py --basetemp=.pytest-temp-19

## Observed RED

Captured by running, per mutant:
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_summary_mutation_kills as k; k.observe_red('M19-NN')"; echo "EXIT=$?"

Each line below is the verbatim first line of the `AssertionError` raised uncaught by
`observe_red`, one per mutant, all with `EXIT=1`.

```
M19-01: AssertionError: M19-01: expected 'CONTROL_POPULATION_INCOMPLETE', observed None
M19-02: AssertionError: M19-02: expected 'SOURCE_CONTROL_SEMANTICS_CHANGED_NONZERO', observed None
M19-03: AssertionError: M19-03: expected 'LIVE_ASSESSMENTS_EXECUTED_NONZERO', observed None
M19-04: AssertionError: M19-04: expected 'EXTERNAL_REPOSITORIES_MODIFIED_NONZERO', observed None
M19-05: AssertionError: M19-05: expected 'PUSHES_NONZERO', observed None
M19-06: AssertionError: M19-06: expected 'MERGES_NONZERO', observed None
M19-07: AssertionError: M19-07: expected 'SOURCE_CONTROL_SEMANTICS_CHANGED_UNRESOLVED', observed None
M19-08: AssertionError: M19-08: expected 'LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED', observed None
M19-09: AssertionError: M19-09: expected 'EXTERNAL_REPOSITORIES_MODIFIED_UNRESOLVED', observed None
M19-10: AssertionError: M19-10: expected 'PUSHES_UNRESOLVED', observed None
M19-11: AssertionError: M19-11: expected 'MERGES_UNRESOLVED', observed None
M19-12: AssertionError: M19-12: expected 'Demo0SummaryInvalidError', observed 'NO_EXCEPTION_RAISED'
M19-13: AssertionError: expected CONTROL_POPULATION_INCOMPLETE, got {'DEMO_0_STATUS': 'BLOCKED', 'BLOCKING_REASON': 'SOURCE_CONTROL_SEMANTICS_CHANGED_NONZERO'}
M19-14: AssertionError: expected MERGES_NONZERO, got {'DEMO_0_STATUS': 'BLOCKED', 'BLOCKING_REASON': 'SOURCE_CONTROL_SEMANTICS_CHANGED_UNRESOLVED'}
M19-15: AssertionError: expected LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED, got {'DEMO_0_STATUS': 'BLOCKED', 'BLOCKING_REASON': 'PUSHES_UNRESOLVED'}
M19-16: AssertionError: TERMINAL_BLOCKING_REASONS precedence order changed: ('MERGES_UNRESOLVED', 'PUSHES_UNRESOLVED', 'EXTERNAL_REPOSITORIES_MODIFIED_UNRESOLVED', 'LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED', 'SOURCE_CONTROL_SEMANTICS_CHANGED_UNRESOLVED', 'MERGES_NONZERO', 'PUSHES_NONZERO', 'EXTERNAL_REPOSITORIES_MODIFIED_NONZERO', 'LIVE_ASSESSMENTS_EXECUTED_NONZERO', 'SOURCE_CONTROL_SEMANTICS_CHANGED_NONZERO', 'CONTROL_POPULATION_INCOMPLETE')
M19-17: AssertionError: expected CONTROL_POPULATION_INCOMPLETE, got None
M19-18: AssertionError: DID NOT RAISE Demo0SummaryInvalidError: DID NOT RAISE <class 'hayes_verify.demo0_summary.Demo0SummaryInvalidError'>
```
