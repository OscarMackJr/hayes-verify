# Phase 18 Plan 02 Mutation Ledger

Pinned by `tests/test_demo0_component_reuse_matrix_mutation_kills.py::
test_the_mutation_ledger_matches_the_registry`, which parses this table and asserts it cannot
drift from that file's own `_MUTANTS` registry. Do not edit one without the other.

| id | kind | target | mutation | killer | message substring |
|----|------|--------|----------|--------|--------------------|
| M18-01 | `input` | `derive_component_reuse_state` | `superseded_by_admitted: True -> False` | `_kill_m18_01` | `ComponentReuseMatrixRefusedError` |
| M18-02 | `input` | `derive_component_reuse_state` | `carrier_authority_admitted: True -> False` | `_kill_m18_02` | `BLOCKED_PENDING_AUTHORITY` |
| M18-03 | `input` | `derive_component_reuse_state` | `governing_authority_admitted: True -> False` | `_kill_m18_03` | `BLOCKED_PENDING_AUTHORITY` |
| M18-04 | `input` | `derive_component_reuse_state` | `reuse_context_relevant: True -> False` | `_kill_m18_04` | `NOT_RELEVANT_TO_DEMO` |
| M18-05 | `input` | `derive_component_reuse_state` | `discovery_status -> absent, carrier_path -> None` | `_kill_m18_05` | `ComponentReuseMatrixRefusedError` |
| M18-06 | `input` | `derive_component_reuse_state` | `design_value_only: False -> True` | `_kill_m18_06` | `REFERENCE_PATTERN_ONLY` |
| M18-07 | `input` | `derive_component_reuse_state` | `hard_bound_to_frozen_target: False -> True` | `_kill_m18_07` | `GENERALIZE` |
| M18-08 | `input` | `derive_component_reuse_state` | `superseded_by: None -> docs/aa4-d8-corrected-readiness-declaration.md (PUBLISHED, admitted)` | `_kill_m18_08` | `SUPERSEDED` |
| M18-09 | `input` | `derive_component_reuse_state` | `superseded_by: None -> schemas/aa4_release_approver_authority.schema.json (CANDIDATE, not admitted)` | `_kill_m18_09` | `schemas/aa4_release_approver_authority.schema.json` |
| M18-10 | `ordering` | `derive_component_reuse_state` | `carrier_authority_admitted=False AND design_value_only=True together` | `test_the_authority_arm_outranks_the_design_arm` | `BLOCKED_PENDING_AUTHORITY` |
| M18-11 | `ordering` | `derive_component_reuse_state` | `design_value_only=True AND hard_bound_to_frozen_target=True together` | `test_the_design_arm_outranks_the_hard_bound_arm` | `REFERENCE_PATTERN_ONLY` |
| M18-12 | `ordering` | `derive_component_reuse_state` | `admitted superseded_by AND carrier_authority_admitted=False together` | `test_the_supersession_arm_outranks_the_authority_arm` | `SUPERSEDED` |
| M18-13 | `constant` | `frozen_binding_facts` | `forced to always return no hits, simulating FROZEN_TARGET_TOKENS being decorative` | `test_the_frozen_target_token_set_is_load_bearing` | `FROZEN_TARGET_TOKENS` |

## What each mutant simulates

- **M18-01, M18-09** (D18-08): `derive_component_reuse_state` with `superseded_by_admitted`
  forced `True` regardless of the real value -- a defect that would let a non-admitted
  (`CANDIDATE`/`UNRESOLVED`) `superseded_by` silently reach `SUPERSEDED` instead of raising.
- **M18-02, M18-03** (D18-07 arm 2): `carrier_authority_admitted` / `governing_authority_admitted`
  each forced `True` -- a defect that would let an authority-blocked row reach a favourable
  technical state.
- **M18-04** (D18-07 arm 3): `reuse_context_relevant` forced `True` -- a defect that would let a
  row genuinely outside the reuse context reach a favourable state instead of
  `NOT_RELEVANT_TO_DEMO`.
- **M18-05** (D18-07 arm 4): `discovery_status`/`carrier_path` forced back to a found state -- a
  defect that would let a carrier-less concept silently reach `REUSE_AS_IS` instead of refusing.
- **M18-06** (D18-07 arm 5): `design_value_only` forced `False` -- a defect that would let a
  design-only artifact's stronger claim (`REUSE_AS_IS`) go unchallenged.
- **M18-07, M18-13** (D18-07 arm 6): `hard_bound_to_frozen_target` forced `False`
  (M18-07, direct input) or `frozen_binding_facts` forced to report no hits regardless of
  `FROZEN_TARGET_TOKENS` (M18-13, the constant behind that input) -- both defects would let a
  hard-bound row overclaim `REUSE_AS_IS`.
- **M18-08** (D18-07 arm 1): `superseded_by` forced `None` -- a defect that would let a genuinely
  superseded row fail to reach `SUPERSEDED` at all.
- **M18-10..M18-12** (D18-07's precedence order itself, T-18-13): each swaps
  `derive_component_reuse_state` for a version that, when two specific arms are simultaneously
  satisfiable, returns the LATER arm's answer instead of the earlier one -- proving the real
  function's own arm ordering (supersession before authority before design before hard-bound) is
  load-bearing, not merely documented in `PRECEDENCE_ARMS`.

## Deviation from the plan's literal harness description

`18-02-PLAN.md`'s Task 1 text describes mutants M18-01 through M18-12 as needing "no module
swap" -- a pure input-dict comparison. Implemented literally, that framing cannot produce a
genuine, non-fabricated RED observation: feeding a correctly-flipped input into the REAL, correct
predicate always returns the REAL, correct answer, so nothing ever fails, and this plan's own
prohibition forbids "a RED observation that was not run." Every mutant here therefore swaps a real
module attribute (`derive_component_reuse_state` for M18-01..M18-12, `frozen_binding_facts` for
M18-13) with a genuinely broken replacement, exactly like this repository's own Phase 16/17
mutation harnesses already do (`apply_constant_mutant`, restored in a `finally`). Every mutant
keeps its plan-mandated identity (one declared input, or one declared arm pair, or the one
declared constant, per mutant) -- only the mechanical means of producing a real, observable defect
changed. Disclosed in full in `18-02-SUMMARY.md`.

## Observed RED

The plan's own action text required at least these five; all thirteen were run this session for
full disclosure. Each was captured by running
`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import
test_demo0_component_reuse_matrix_mutation_kills as k; k.observe_red('<id>')"`, and the
traceback's final line is pasted verbatim below.

### Required minimum (plan's own five)

- **M18-02**: `AssertionError: expected BLOCKED_PENDING_AUTHORITY, got {'classification': 'REUSE_AS_IS', 'arm': 'UNMODIFIED_AGAINST_NON_AA4_TARGET', 'rationale': 'no authority block, reuse-context relevant, a real carrier, not design-value-only, not hard-bound to the frozen target'}`
- **M18-05**: `AssertionError: expected a ComponentReuseMatrixRefusedError (no carrier, no authority blocker -- NO_CARRIER_IN_TREE), got {'classification': 'REUSE_AS_IS', 'arm': 'UNMODIFIED_AGAINST_NON_AA4_TARGET', 'rationale': 'no authority block, reuse-context relevant, a real carrier, not design-value-only, not hard-bound to the frozen target'}`
- **M18-09**: `AssertionError: expected a ComponentReuseMatrixRefusedError naming 'schemas/aa4_release_approver_authority.schema.json', got {'classification': 'SUPERSEDED', 'arm': 'SUPERSEDED_BY_PUBLISHED', 'rationale': "superseded_by='schemas/aa4_release_approver_authority.schema.json' classifies admitted authority"}`
- **M18-11**: `AssertionError: expected REFERENCE_PATTERN_ONLY, got {'classification': 'GENERALIZE', 'arm': 'HARD_BOUND_TO_FROZEN_TARGET', 'rationale': 'BROKEN: hard-bound arm checked before the design arm'}`
- **M18-13**: `AssertionError: expected row 1's real carrier to hit FROZEN_TARGET_TOKENS, got {'discovery_status': 'found', 'carrier_path': 'src/hayes_verify/aa4_live_runtime.py', 'aa4_governed_surface': True, 'carrier_classification': 'PUBLISHED', 'carrier_authority_admitted': True, 'governing_authority_admitted': True, 'superseded_by': None, 'superseded_by_admitted': None, 'hard_bound_to_frozen_target': False, 'reuse_context_relevant': True, 'design_value_only': False}`

### The remaining eight, run for full disclosure

- **M18-01**: `AssertionError: expected a ComponentReuseMatrixRefusedError (superseded_by_admitted=False must never reach SUPERSEDED), got {'classification': 'SUPERSEDED', 'arm': 'SUPERSEDED_BY_PUBLISHED', 'rationale': "superseded_by='schemas/aa4_release_approver_authority.schema.json' classifies admitted authority"}`
- **M18-03**: `AssertionError: expected BLOCKED_PENDING_AUTHORITY, got {'classification': 'REUSE_AS_IS', 'arm': 'UNMODIFIED_AGAINST_NON_AA4_TARGET', 'rationale': 'no authority block, reuse-context relevant, a real carrier, not design-value-only, not hard-bound to the frozen target'}`
- **M18-04**: `AssertionError: expected NOT_RELEVANT_TO_DEMO, got {'classification': 'REUSE_AS_IS', 'arm': 'UNMODIFIED_AGAINST_NON_AA4_TARGET', 'rationale': 'no authority block, reuse-context relevant, a real carrier, not design-value-only, not hard-bound to the frozen target'}`
- **M18-06**: `AssertionError: expected REFERENCE_PATTERN_ONLY, got {'classification': 'REUSE_AS_IS', 'arm': 'UNMODIFIED_AGAINST_NON_AA4_TARGET', 'rationale': 'no authority block, reuse-context relevant, a real carrier, not design-value-only, not hard-bound to the frozen target'}`
- **M18-07**: `AssertionError: expected GENERALIZE, got {'classification': 'REUSE_AS_IS', 'arm': 'UNMODIFIED_AGAINST_NON_AA4_TARGET', 'rationale': 'no authority block, reuse-context relevant, a real carrier, not design-value-only, not hard-bound to the frozen target'}`
- **M18-08**: `AssertionError: expected SUPERSEDED, got {'classification': 'REUSE_AS_IS', 'arm': 'UNMODIFIED_AGAINST_NON_AA4_TARGET', 'rationale': 'no authority block, reuse-context relevant, a real carrier, not design-value-only, not hard-bound to the frozen target'}`
- **M18-10**: `AssertionError: expected BLOCKED_PENDING_AUTHORITY, got {'classification': 'REFERENCE_PATTERN_ONLY', 'arm': 'DESIGN_VALUE_ONLY', 'rationale': 'BROKEN: design arm checked before the authority arm'}`
- **M18-12**: `AssertionError: expected SUPERSEDED, got {'classification': 'BLOCKED_PENDING_AUTHORITY', 'arm': 'AUTHORITY_BLOCKED', 'rationale': 'BROKEN: authority arm checked before the supersession arm'}`

## Supersession partition

Measured this session against the committed `generated/demo/demo_0_component_reuse_matrix.json`:
zero of the fourteen rows carry `classification: SUPERSEDED`. `tests/test_demo0_component_reuse_matrix.py::test_the_superseded_partition_is_empty_and_stays_empty`
(added by this plan) is the named test backing that measured outcome -- it asserts no row carries
`SUPERSEDED` and fails the moment any row claims the state, per D15-09's own treatment for a
provably-empty partition. The copy-and-scope descendants (`aa4_git_object_provider.py` ->
`stream_git_object_provider.py` -> `demo0_git_reader.py`) and the Phase 7 stream adapters over
parts of the AA4 surface do not supersede their ancestors: supersession (D18-08) requires a
published artifact that genuinely retires the ancestor, and none does.
