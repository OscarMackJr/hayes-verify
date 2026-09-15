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
| M19-19 | `function` | `_validate_input_schema` | `replaced with a no-op that always returns []` | `_kill_m19_19` | `control_support_matrix` |
| M19-20 | `function` | `INPUT_CONTRADICTION_CHECKS` | `authority_record's entry replaced by a function that always returns []` | `_make_contradiction_killer('authority_record')` | `authority_record` |
| M19-21 | `function` | `INPUT_CONTRADICTION_CHECKS` | `control_support_matrix's entry replaced by a function that always returns []` | `_make_contradiction_killer('control_support_matrix')` | `control_support_matrix` |
| M19-22 | `function` | `INPUT_CONTRADICTION_CHECKS` | `execution_path_reconciliation's entry replaced by a function that always returns []` | `_make_contradiction_killer('execution_path_reconciliation')` | `execution_path_reconciliation` |
| M19-23 | `surviving` | `INPUT_CONTRADICTION_CHECKS` | `external_target_criteria's entry replaced by a function that always returns []` | `_make_contradiction_killer('external_target_criteria')` | `INERT: schema locks external_target_class const/candidates maxItems:0 -- the contradictory grid case is already INPUT_SCHEMA_INVALID before this check runs` |
| M19-24 | `function` | `INPUT_CONTRADICTION_CHECKS` | `evaluator_code_manifest's entry replaced by a function that always returns []` | `_make_contradiction_killer('evaluator_code_manifest')` | `evaluator_code_manifest` |
| M19-25 | `surviving` | `INPUT_CONTRADICTION_CHECKS` | `component_reuse_matrix's entry replaced by a function that always returns []` | `_make_contradiction_killer('component_reuse_matrix')` | `INERT: schema pins component_count and each component's spec_item by array position -- the contradictory grid case is already INPUT_SCHEMA_INVALID before this check runs` |
| M19-26 | `function` | `INPUT_CONTRADICTION_CHECKS` | `runtime_gap_matrix's entry replaced by a function that always returns []` | `_make_contradiction_killer('runtime_gap_matrix')` | `runtime_gap_matrix` |
| M19-27 | `function` | `_required_field_defects` | `replaced with a no-op that always returns []` | `_kill_m19_27` | `authority_record` |
| M19-28 | `function` | `_parse_input_bytes` | `an unparseable input silently becomes {} instead of raising` | `_kill_m19_28` | `authority_record` |
| M19-29 | `function` | `control_id_integrity` | `replaced with a no-op that never raises` | `_kill_m19_29` | `control_support_matrix` |
| M19-30 | `function` | `_DIGIT_PATTERN` | `replaced with a pattern that never matches (demo0_report)` | `_kill_m19_30` | `narrative` |
| M19-31 | `function` | `_validate_summary_schema` | `replaced with a no-op that always returns [] (demo0_report)` | `_kill_m19_31` | `summary` |
| M19-32 | `function` | `_is_empty_value` | `None no longer treated as empty (the pre-gap-closure body)` | `_kill_m19_32` | `evaluator_code_manifest` |
| M19-33 | `function` | `_evaluator_code_manifest_structure_problems` | `a non-list files value raises no problem (the pre-gap-closure body)` | `_kill_m19_33` | `files-string-length-equal-to-file_count` |
| M19-34 | `function` | `INPUT_NULL_PERMITTED_POINTERS` | `emptied, so the audited null at /ems/latest_tag is refused` | `_kill_m19_34` | `authority_record` |
| M19-35 | `function` | `CITATION_FORBIDDEN_PATH_CHARACTERS` | `emptied, so a backslash in the path half is no longer refused (demo0_report)` | `_kill_m19_35` | `DID NOT RAISE` |
| M19-36 | `function` | `_citation_resolves_inside_citable_dir` | `replaced with a function that always returns True (demo0_report)` | `_kill_m19_36` | `DID NOT RAISE` |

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
- **M19-19..M19-31** (plan 19-06, TEST-02, T-19-40): the refusal branches Task 1 added. Each
  swaps a real `hayes_verify.demo0_summary`/`hayes_verify.demo0_report` attribute and invokes a
  Task 1 grid case (or, for M19-29, a bespoke scenario built from the grid's own helpers,
  reproducing `tests/test_demo0_summary.py::test_an_unknown_control_id_is_refused` without that
  test's `capsys` fixture, which a plain interpreter call cannot supply) from
  `tests/test_demo0_terminal_refusals.py` as its killer.
  - **M19-19**: `_validate_input_schema` forced to always return `[]` -- a schema-only defect
    (an unexpected extra top-level key) then goes fully undetected, and the build proceeds to a
    real, successful write instead of refusing.
  - **M19-20, M19-21, M19-22, M19-24** (`authority_record`, `control_support_matrix`,
    `execution_path_reconciliation`, `evaluator_code_manifest`): each input's own
    `INPUT_CONTRADICTION_CHECKS` entry forced to always return `[]`. Measured directly this
    session: for all four, nothing else in the pipeline reads the specific field the disabled
    check would have caught, so the build proceeds to a real, successful write.
  - **M19-23, M19-25** (`external_target_criteria`, `component_reuse_matrix`) -- **`kind:
    surviving`, a disclosed finding, not a kill.** Each of these two inputs' own committed schema
    locks EXACTLY the field(s) its contradiction check reads (`external_target_class` `const:
    BLOCKED` and `candidates` `maxItems: 0`; `component_count` `const: 14` with each component's
    `spec_item` `const`-pinned to its array position) -- so the grid's own `contradictory` case
    for these two inputs is already refused as `INPUT_SCHEMA_INVALID`, by
    `_validate_input_schema`, before `INPUT_CONTRADICTION_CHECKS` is ever consulted. Disabling the
    check changes nothing this killer can observe. Measured directly this session via
    `observe_red`: the killer runs to completion with no exception, both unmutated and under the
    mutation. Per the plan's own instruction ("A mutant whose killer does not go RED is a
    finding... do not change the mutant to make it die"), these two branches remain genuinely
    inert against this specific killer and are recorded as such rather than swapped for an
    artificial passing scenario.
  - **M19-26** (`runtime_gap_matrix`) -- **corrected 2026-09-14, a genuine kill.** Originally
    believed to belong to the surviving set above, on the assumption that `gap_number` is
    position-pinned like `component_reuse_matrix`'s `spec_item`. The orchestrator measured
    `schemas/demo0_runtime_gap_matrix.schema.json` directly: `gap_number` is a bare `enum: [1, 2,
    3]` with no `uniqueItems` on the `gaps` array and no per-position `const` -- only `gap_count`
    itself is `const`-pinned. A record with `gaps[1].gap_number` set equal to
    `gaps[0].gap_number` (gap numbers `[1, 1, 3]`) validates with zero schema errors and IS caught
    by `_runtime_gap_matrix_contradictions`'s own duplicate-`gap_number` check. Per the
    developer's ruling ("kill M19-26"), `tests/test_demo0_terminal_refusals.py`'s
    `runtime_gap_matrix` `contradictory` injector was corrected to build exactly this record
    (asserting its own schema-validity inline), and this mutant is now `kind: function`, a
    genuine kill -- see `19-RED-OBSERVATIONS.md`'s "Plan 19-06 correction" section for the
    verbatim RED/GREEN evidence.
  - **M19-27**: `_required_field_defects` forced to always return `[]` -- an absent required
    field (`authority_record`'s `/ems`) then goes undetected by the narrow check, but the FULL
    JSON Schema (run next) still refuses it as `INPUT_SCHEMA_INVALID` -- a different reason than
    the grid case's own `INPUT_REQUIRED_FIELD_ABSENT` expectation, so the assertion on the
    specific reason string still fails and the mutant is still caught.
  - **M19-28**: the extracted `_parse_input_bytes` helper forced to swallow a JSON decode
    failure and return `{}` instead of raising -- the build then proceeds past the parse step
    with an empty record, which the (still-active) required-field check catches as
    `INPUT_REQUIRED_FIELD_ABSENT` instead of the grid case's expected `INPUT_UNPARSEABLE` --
    again a different reason, still caught.
  - **M19-29**: `control_id_integrity` forced to never raise -- an unknown control ID injected as
    an extra row is no longer caught by name, but the row-count mismatch it also produces (81
    rows against a `validation.DISCOVERED_CONTROL_COUNT` of 80) is still caught by the
    (unmutated) `_control_support_matrix_contradictions` as `INPUT_SCHEMA_INVALID` before that --
    a different specific reason than `CONTROL_ID_UNKNOWN`, still caught.
  - **M19-30**: `demo0_report._DIGIT_PATTERN` (shared by `load_narrative`'s per-block check and
    `build_report`'s own generated-region sweep -- disabling it removes both) forced to never
    match -- a digit typed into a narrative block then survives all the way into the written
    report, which builds and writes successfully instead of refusing.
  - **M19-31**: the extracted `demo0_report._validate_summary_schema` forced to always return
    `[]` -- a schema-only defect in the summary copy (an unexpected extra top-level key) then
    goes undetected, and the report build proceeds to a real, successful write instead of
    refusing.
- **M19-32, M19-33, M19-34** (plan 19-10, CR-02, T-19-38, T-19-39): the three refusal branches
  this gap-closure plan added, each restored to its exact pre-gap-closure (buggy) body and killed
  by a Task 1 grid case.
  - **M19-32**: `_is_empty_value` forced back to its pre-gap-closure body (`None` never treated as
    empty) -- a null `evaluator_code_manifest.file_count` then goes undetected by the required-
    field check, but the (still-active) contradiction check still refuses it, under a DIFFERENT
    reason (`INPUT_SEMANTICALLY_CONTRADICTORY`, not the grid case's expected
    `INPUT_REQUIRED_FIELD_EMPTY`) -- still caught by the killer's exact-reason assertion.
  - **M19-33**: `_evaluator_code_manifest_structure_problems` forced back to its pre-gap-closure
    body (a non-list `files` value raises no problem) -- the CR-02 defect itself: a string `files`
    whose length equals `file_count` now goes fully undetected, and the build proceeds to a real,
    successful write instead of refusing.
  - **M19-34**: `INPUT_NULL_PERMITTED_POINTERS` emptied to `{}` -- the one audited legitimate
    null, `authority_record`'s `/ems/latest_tag` (D15-18, a tagless repository), is then refused
    instead of accepted, proving the null-permitted exception is load-bearing and not vacuous.
- **M19-35, M19-36** (plan 19-11, CR-01): the two refusal branches this gap-closure plan added to
  `demo0_report.resolve_citation`, each disabled independently and killed by a Task 1 test from
  `tests/test_demo0_report.py`.
  - **M19-35**: `CITATION_FORBIDDEN_PATH_CHARACTERS` emptied to `()` -- a backslash in a
    citation's path half (`generated/demo/.\demo_0_summary.json#/DEMO_0_STATUS`) then goes
    unrefused by the separator rule, and the killer's own `pytest.raises` observes `DID NOT
    RAISE` instead of `Demo0ReportRefusedError`.
  - **M19-36**: `_citation_resolves_inside_citable_dir` replaced with a function that always
    returns `True` -- no textual payload can reach this branch once the separator rule exists
    (every backslash is already refused before this check runs), which is why its killer is the
    link test: a directory junction under `generated/demo/` resolving into `generated/demo-sibling`
    then goes unrefused, and the killer observes `DID NOT RAISE` in the same way.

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
M19-19: AssertionError: ('control_support_matrix', 'schema_invalid', 0, '')
M19-20: AssertionError: ('authority_record', 'contradictory', 0, '')
M19-21: AssertionError: ('control_support_matrix', 'contradictory', 0, '')
M19-22: AssertionError: ('execution_path_reconciliation', 'contradictory', 0, '')
M19-24: AssertionError: ('evaluator_code_manifest', 'contradictory', 0, '')
M19-26: AssertionError: ('runtime_gap_matrix', 'contradictory', 0, '')
M19-27: AssertionError: ('authority_record', '/ems', "Demo0SummaryRefusedError: authority_record: INPUT_SCHEMA_INVALID: $: 'ems' is a required property\n")
M19-28: AssertionError: ('authority_record', 'unparseable', 'INPUT_UNPARSEABLE', 'Demo0SummaryRefusedError: authority_record: INPUT_REQUIRED_FIELD_ABSENT: /ems\n')
M19-29: AssertionError: Demo0SummaryRefusedError: control_support_matrix: INPUT_SCHEMA_INVALID: $.rows: [...] is too long
M19-30: AssertionError: ('narrative', 'digit', 0, '')
M19-31: AssertionError: ('summary', 'schema_invalid', 0, '')
M19-32: AssertionError: ('evaluator_code_manifest', '/file_count', 'Demo0SummaryRefusedError: evaluator_code_manifest: INPUT_SEMANTICALLY_CONTRADICTORY: file_count does not equal len(files)\n')
M19-33: AssertionError: ('files-string-length-equal-to-file_count', 0, '')
M19-34: AssertionError: ('authority_record', '/ems/latest_tag', 6, 'Demo0SummaryRefusedError: authority_record: INPUT_REQUIRED_FIELD_EMPTY: /ems/latest_tag\n')
M19-35: AssertionError: DID NOT RAISE Demo0ReportRefusedError: DID NOT RAISE <class 'hayes_verify.demo0_report.Demo0ReportRefusedError'>
M19-36: AssertionError: DID NOT RAISE Demo0ReportRefusedError: DID NOT RAISE <class 'hayes_verify.demo0_report.Demo0ReportRefusedError'>
```

**M19-26's own RED, observed with `INPUT_CONTRADICTION_CHECKS['runtime_gap_matrix']` neutralised
(the same mutation), captured separately during the 2026-09-14 correction because the case it
kills (`runtime_gap_matrix-contradictory`) did not exist in this schema-valid form until then --
see `19-RED-OBSERVATIONS.md`'s "Plan 19-06 correction" section for the full command and reading.**

**M19-23, M19-25 (`kind: surviving`) -- observed to NOT go red, per mutant, both unmutated and under the mutation:**

```
$ ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_summary_mutation_kills as k; k.observe_red('M19-23'); print('NO_EXCEPTION_RAISED')"
NO_EXCEPTION_RAISED
$ ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_summary_mutation_kills as k; k.observe_red('M19-25'); print('NO_EXCEPTION_RAISED')"
NO_EXCEPTION_RAISED
```

`observe_red` applies the mutation and calls the killer WITHOUT catching, exactly as for every other mutant; for these three, the killer's own assertions (the Task 1 grid case) hold under the mutation exactly as they hold without it -- the documented, measured, disclosed finding, not an assumption.
