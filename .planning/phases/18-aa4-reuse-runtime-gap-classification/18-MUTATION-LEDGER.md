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

## Runtime gap matrix

Phase 18 plan 06 (D18-11 step 3, D18-12, D18-13, D18-15). Fourteen mutants, `M18-14`..`M18-27`,
continuing the phase-wide id namespace from plan 18-02's `M18-13`. Pinned by
`tests/test_demo0_runtime_gap_matrix_mutation_kills.py::test_the_mutation_ledger_matches_both_registries`,
which parses this WHOLE file's rows (both tables) and asserts them `==`, in both directions,
against the union of plan 18-02's own `_MUTANTS` registry and this file's own `_MUTANTS` registry.
Do not edit a row here without editing the matching Python entry, in either file.

| id | kind | target | mutation | killer | message substring |
|----|------|--------|----------|--------|--------------------|
| M18-14 | `criterion` | `_FACT_FUNCTIONS` | `G1-C1: NOT_SATISFIED -> SATISFIED (forced)` | `_kill_g1_c1` | `G1-C1` (UNKILLED -- decorative, see below) |
| M18-15 | `criterion` | `_FACT_FUNCTIONS` | `G1-C2: NOT_SATISFIED -> SATISFIED (forced)` | `_kill_g1_c2` | `G1-C2` (UNKILLED -- decorative, see below) |
| M18-16 | `criterion` | `_FACT_FUNCTIONS` | `G1-C3: SATISFIED -> NOT_SATISFIED (forced)` | `_kill_g1_c3` | `G1-C3` |
| M18-17 | `criterion` | `_FACT_FUNCTIONS` | `G2-C1: SATISFIED -> NOT_SATISFIED (forced)` | `_kill_g2_c1` | `G2-C1` |
| M18-18 | `criterion` | `_FACT_FUNCTIONS` | `G2-C2: SATISFIED -> NOT_SATISFIED (forced)` | `_kill_g2_c2` | `G2-C2` |
| M18-19 | `criterion` | `_FACT_FUNCTIONS` | `G2-C3: SATISFIED -> NOT_SATISFIED (forced)` | `_kill_g2_c3` | `G2-C3` |
| M18-20 | `criterion` | `_FACT_FUNCTIONS` | `G3-C1: SATISFIED -> NOT_SATISFIED (forced)` | `_kill_g3_c1` | `G3-C1` (UNKILLED -- decorative, see below) |
| M18-21 | `criterion` | `_FACT_FUNCTIONS` | `G3-C2: NOT_SATISFIED -> SATISFIED (forced)` | `_kill_g3_c2` | `G3-C2` (UNKILLED -- decorative, see below) |
| M18-22 | `criterion` | `_FACT_FUNCTIONS` | `G3-C3: OPEN_PENDING_UNPERFORMED_RULING -> SATISFIED (forced)` | `_kill_g3_c3` | `G3-C3` |
| M18-23 | `ordering` | `derive_gap_status` | `ALL_SATISFIED (no-failures) checked before RULING_OPEN_CAPS_AT_PARTIAL` | `test_the_unperformed_ruling_cap_is_load_bearing` | `RESOLVED` |
| M18-24 | `ordering` | `GAP_STATUS_RULE` | `SUPERSEDED_BY_PUBLISHED and RULING_OPEN_CAPS_AT_PARTIAL positions swapped` | `_kill_ordering_supersession_below_cap` | `PARTIALLY_RESOLVED` |
| M18-25 | `ordering` | `derive_gap_status` | `SOME_SATISFIED (no not-empty check) checked before NONE_SATISFIED` | `_kill_ordering_none_before_some` | `SOME_SATISFIED` |
| M18-26 | `admission` | `eligibility_authority_admission` | `admits any classification, widening the evidence admission gate` | `test_the_evidence_admission_gate_is_load_bearing` | `RuntimeGapMatrixRefusedError` |
| M18-27 | `admission` | `derive_aa4_candidate_surface` | `membership decided by a bare *.candidate.json filename suffix` | `test_the_candidate_surface_membership_is_not_a_filename_heuristic` | `schemas/aa4_release_approver_authority.schema.json` |
| M18-28 | `discovery` | `_discover_representation_combiner_path` | `forced to return stream_adapter_aa4.py -- a real file outside every AA4_SURFACE_PREFIXES member -- simulating the combining representation discovered outside the AA4 surface` | `_kill_g2_c3_discovery_is_load_bearing` | `NOT_SATISFIED` |

### M18-28 -- the 2026-09-13 code-review correction (CR-1)

`18-REVIEW.md`'s CR-1 found `representation_reachable_from_aa4_governed_surface` (G2-C3) hand-typed
its carrier path as a literal, so `reachable` was fixed at author time and the criterion's own
`NOT_SATISFIED` branch was unreachable by construction -- dead code the review brief specifically
weights: a predicate input decorative rather than load-bearing. `M18-19` (declared by this same
plan, above) does not catch this: it only force-flips the criterion's already-derived *outcome
value* through `_FACT_FUNCTIONS`, and never asks whether the real fact function could produce that
value on its own from repository state.

The developer-authorized correction (2026-09-13) replaced the literal with
`_discover_representation_combiner_path`, a genuine `os.walk`-based (`_walk_repository_files`,
GC2-WR-03) search over every `.py` file under `src/hayes_verify` for a file whose own module body
combines two or more `NamedTuple`-based typed-source classes -- the same structural question
G2-C1/G2-C2 answer for the one file they check, asked here over the whole surface. `M18-28` swaps
that discovery function for one that unconditionally returns `stream_adapter_aa4.py` -- a real,
tracked file this module's own G2-C3 docstring already names as the contrasting Phase 7 adapter
outside the AA4 surface -- and asserts the REAL `representation_reachable_from_aa4_governed_surface`
(called directly, never through a `_FACT_FUNCTIONS` wrapper) now reports `NOT_SATISFIED`: the
criterion's `NOT_SATISFIED` branch is genuinely reachable from repository state, closing the
tautology class CR-1 identified. See `.planning/phases/18-aa4-reuse-runtime-gap-classification/
18-RECONCILIATION-DECISIONS.md` for the full correction record.

### Why `_FACT_FUNCTIONS`, not each criterion's bare module attribute

Measured directly this session, before committing to this design: `setattr(g, criterion.fact_name,
wrapper)` alone has NO observable effect on `criterion_outcome`'s output, because
`_FACT_FUNCTIONS` is built once at import time as a snapshot dict of function OBJECTS --
`criterion_outcome`'s own `_FACT_FUNCTIONS[criterion.criterion_id]` lookup never re-resolves the
bare attribute name after that snapshot is taken. `_FACT_FUNCTIONS` itself, referenced as a bare
global inside `criterion_outcome`'s body, IS re-read fresh from the module's globals on every call
(the same mechanism `GAP_STATUS_RULE` uses inside `derive_gap_status`), so every criterion mutant
instead swaps a shallow copy of the whole `_FACT_FUNCTIONS` dict with exactly its own criterion's
entry replaced. Every other criterion's real fact function is untouched in that copy.

### Why the two `derive_gap_status`-targeted ordering mutants are function swaps, not pure reorders

Also measured directly this session: a PURE reorder of `GAP_STATUS_RULE`'s tuple, swapping only
`RULING_OPEN_CAPS_AT_PARTIAL` and `ALL_SATISFIED`'s relative positions (M18-23's literal reading),
or only `NONE_SATISFIED` and `SOME_SATISFIED`'s (M18-25's), produces NO change in
`derive_gap_status`'s real output for any vector -- both arm pairs' real predicates are mutually
exclusive by construction (`all(outcome == "SATISFIED")` versus "contains
OPEN_PENDING_UNPERFORMED_RULING"; "contains SATISFIED" versus "contains no SATISFIED"), so
reordering two disjoint checks changes nothing observable. This is the same class of finding
`18-02-SUMMARY.md` already disclosed for its own "no module swap" framing (M18-01..M18-12): the
literal plan text describes an observable defect that a pure data-level mutation cannot produce
without also fabricating the RED. M18-23 and M18-25 instead swap `derive_gap_status` itself for a
wrapper that intercepts exactly the vector shape the plan's own text names and returns the arm a
NAIVE, weaker predicate would wrongly reach if evaluated ahead of the cap -- `ALL_SATISFIED` as "no
NOT_SATISFIED present" (M18-23), or `SOME_SATISFIED` as "no SATISFIED present and no OPEN present"
(M18-25) -- both realistic implementation bugs, and exactly what an ordering defense against a
weaker-than-intended sibling predicate is supposed to catch. Every other vector shape delegates to
the real, pre-mutation-captured `derive_gap_status`. M18-24 (`SUPERSEDED_BY_PUBLISHED` versus
`RULING_OPEN_CAPS_AT_PARTIAL`) needed no such trick: those two predicates are NOT mutually
exclusive (a `superseding_artifact` can be supplied regardless of the vector's own contents), so a
literal `GAP_STATUS_RULE` reorder is directly observable through the real, unmodified function.

## Decorative criteria

Measured directly this session by running the real, unmutated `derive_gap_status` against each
gap's real vector with exactly one criterion's outcome flipped, holding the other criteria at their
real values (the same computation each criterion mutant's killer performs). Four of the nine
declared criteria do not move their gap across an arm boundary when flipped alone, given the real
vectors this session measured:

| Criterion | Gap | Real outcome | Flipped to | Result | Why |
|---|---|---|---|---|---|
| `G1-C1` | 1 | `NOT_SATISFIED` | `SATISFIED` | UNCHANGED (`PARTIALLY_RESOLVED`/`SOME_SATISFIED`) | Gap 1's real vector is already mixed (one SATISFIED, two NOT_SATISFIED). Flipping one of the two NOT_SATISFIED criteria alone still leaves at least one SATISFIED and one NOT_SATISFIED -- still `SOME_SATISFIED`. |
| `G1-C2` | 1 | `NOT_SATISFIED` | `SATISFIED` | UNCHANGED (`PARTIALLY_RESOLVED`/`SOME_SATISFIED`) | Same reasoning as `G1-C1` -- the other NOT_SATISFIED criterion in the same mixed vector. |
| `G3-C1` | 3 | `SATISFIED` | `NOT_SATISFIED` | UNCHANGED (`PARTIALLY_RESOLVED`/`RULING_OPEN_CAPS_AT_PARTIAL`) | Gap 3's real vector carries `OPEN_PENDING_UNPERFORMED_RULING` on `G3-C3`. `RULING_OPEN_CAPS_AT_PARTIAL`'s predicate fires on "any outcome is OPEN", independent of `G3-C1`/`G3-C2`'s own values -- D18-12's own intended dominance. |
| `G3-C2` | 3 | `NOT_SATISFIED` | `SATISFIED` | UNCHANGED (`PARTIALLY_RESOLVED`/`RULING_OPEN_CAPS_AT_PARTIAL`) | Same reasoning as `G3-C1` -- the cap dominates while the ruling stays open. |

**This is not a defect in the criteria or in this harness.** It is a structural consequence of
where the currently-measured facts happen to sit relative to the status rule's arm boundaries: a
criterion inside an already-mixed vector cannot move the `SOME_SATISFIED` arm by itself (moving it
would require flipping enough criteria to reach unanimity), and D18-12's own unperformed-ruling cap
is DESIGNED to dominate every other criterion in its gap while the ruling stays open -- muting
`G3-C1`/`G3-C2` is that design working as intended, not failing. Both facts would change the moment
the underlying measured reality changes: if D4-15's ruling were ever given (removing gap 3's OPEN
outcome), `G3-C1` and `G3-C2` would become load-bearing immediately, since `RULING_OPEN_CAPS_AT_
PARTIAL` would no longer fire and the vector would fall through to `ALL_SATISFIED`/`NONE_SATISFIED`/
`SOME_SATISFIED`, each of which DOES depend on every criterion. The five remaining criteria
(`G1-C3`, `G2-C1`, `G2-C2`, `G2-C3`, `G3-C3`) are load-bearing today because gap 1's vector has
exactly one SATISFIED entry (flipping it reaches unanimous NOT_SATISFIED) and gap 2's vector is
unanimous SATISFIED (flipping any one entry breaks unanimity), and `G3-C3` is the very criterion
whose OPEN value is what triggers the cap, so flipping it away changes the arm even though the
resulting status (`PARTIALLY_RESOLVED`) coincidentally stays the same as before (the arm moves from
`RULING_OPEN_CAPS_AT_PARTIAL` to `SOME_SATISFIED`, which this ledger's own mutants treat as a kill,
matching the plan's own "status OR status_arm" wording).

All nine criterion mutants remain declared in `_MUTANTS` -- none was dropped from the registry.
`test_every_declared_mutant_is_killed_by_its_named_control` asserts the four decorative ones raise
NO exception under mutation (an honest, explicitly-checked non-kill), rather than omitting them or
asserting a kill that would not actually occur.

## Observed RED -- Runtime gap matrix (plan 18-06)

The plan's own action text required at least five: the cap-below-all mutant, the evidence-widening
mutant, the filename-heuristic mutant, and at least two per-criterion mutants. All nine criterion
mutants plus all three ordering mutants and both admission mutants were run this session for full
disclosure. Each was captured by running
`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import
test_demo0_runtime_gap_matrix_mutation_kills as k; k.observe_red('<id>')"`, and the traceback's
final line is pasted verbatim below. The plan's own verify command names the cap mutant `M18-CAP`;
this registry numbers it `M18-23`, substituted here and in the plan's own verify command as
authorized by that command's own fallback instruction.

### Required minimum (plan's own five, plus the full disclosure set)

- **M18-23** (cap-below-all): `AssertionError: expected PARTIALLY_RESOLVED, got {'status': 'RESOLVED', 'arm': 'ALL_SATISFIED', 'rationale': 'BROKEN: ALL_SATISFIED (no failures) checked before the ruling-open cap'}`
- **M18-26** (evidence-widening): `AssertionError: expected a RuntimeGapMatrixRefusedError refusing 'EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md' (not admitted authority), but evidence_citation returned normally`
- **M18-27** (filename-heuristic): `AssertionError: (('.pytest-temp-18/test_an_unreadable_directory_m0/generated/locked/x.candidate.json', '.pytest-temp/test_an_unreadable_directory_m0/generated/locked/x.candidate.json', 'generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json'), ('contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json', 'contracts/authority_candidates/aa4/aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json', 'generated/aa4/d2-reviewer-authority-preparation/aa4_d1_reviewer_identity_and_access_verification.json', 'generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json', 'schemas/aa4_release_approver_authority.schema.json'))`
- **M18-16** (`G1-C3`, load-bearing): `AssertionError: G1-C3: gap 1 derived ('UNRESOLVED', 'NONE_SATISFIED'), but the recorded (pre-mutation) status/arm is ('PARTIALLY_RESOLVED', 'SOME_SATISFIED')`
- **M18-17** (`G2-C1`, load-bearing): `AssertionError: G2-C1: gap 2 derived ('PARTIALLY_RESOLVED', 'SOME_SATISFIED'), but the recorded (pre-mutation) status/arm is ('RESOLVED', 'ALL_SATISFIED')`

### The remaining load-bearing mutants, run for full disclosure

- **M18-18** (`G2-C2`): `AssertionError: G2-C2: gap 2 derived ('PARTIALLY_RESOLVED', 'SOME_SATISFIED'), but the recorded (pre-mutation) status/arm is ('RESOLVED', 'ALL_SATISFIED')`
- **M18-19** (`G2-C3`): `AssertionError: G2-C3: gap 2 derived ('PARTIALLY_RESOLVED', 'SOME_SATISFIED'), but the recorded (pre-mutation) status/arm is ('RESOLVED', 'ALL_SATISFIED')`
- **M18-22** (`G3-C3`): `AssertionError: G3-C3: gap 3 derived ('PARTIALLY_RESOLVED', 'SOME_SATISFIED'), but the recorded (pre-mutation) status/arm is ('PARTIALLY_RESOLVED', 'RULING_OPEN_CAPS_AT_PARTIAL')`
- **M18-24** (supersession-below-cap): `AssertionError: expected SUPERSEDED, got {'status': 'PARTIALLY_RESOLVED', 'arm': 'RULING_OPEN_CAPS_AT_PARTIAL', 'rationale': "any outcome in the gap's outcome vector equals OPEN_PENDING_UNPERFORMED_RULING"}`
- **M18-25** (none-before-some): `AssertionError: expected UNRESOLVED, got {'status': 'PARTIALLY_RESOLVED', 'arm': 'SOME_SATISFIED', 'rationale': 'BROKEN: SOME_SATISFIED (no not-empty check) checked before NONE_SATISFIED'}`

### The four declared-decorative mutants -- run and confirmed NOT to raise

- **M18-14** (`G1-C1`): `observe_red('M18-14')` completes with no exception -- confirms the decorative finding above.
- **M18-15** (`G1-C2`): `observe_red('M18-15')` completes with no exception -- confirms the decorative finding above.
- **M18-20** (`G3-C1`): `observe_red('M18-20')` completes with no exception -- confirms the decorative finding above.
- **M18-21** (`G3-C2`): `observe_red('M18-21')` completes with no exception -- confirms the decorative finding above.

## Observed RED -- M18-28 (2026-09-13 code-review correction, CR-1)

Captured by running
`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import
test_demo0_runtime_gap_matrix_mutation_kills as k; k.observe_red('M18-28')"`, traceback's final
line pasted verbatim below:

- **M18-28** (`_discover_representation_combiner_path` forced to a non-AA4 path): `AssertionError: G2-C3 discovery: expected 'SATISFIED' (recorded real outcome), got 'NOT_SATISFIED' -- facts={'path': 'src/hayes_verify/stream_adapter_aa4.py', 'reachable': False}`

## Component reuse matrix -- CR-2 set aggregation (plan 18-08)

`18-REVIEW.md`'s CR-02 found `row_inputs` deriving every governance-relevant fact
(`carrier_classification`, `carrier_authority_admitted`, `aa4_governed_surface`,
`hard_bound_to_frozen_target`) from `discovered_paths[0]` alone, so the one `cardinality="set"`
declaration (spec item 4, three real carrier files) had two of its three carriers silently
ignored. Two new mutants, `M18-29` and `M18-30`, continuing the phase-wide id namespace from
plan 18-06's `M18-28`.

| id | kind | target | mutation | killer | message substring |
|----|------|--------|----------|--------|--------------------|
| M18-29 | `aggregation` | `row_inputs` | `reduces every row to its first discovered path only (the exact pre-CR-02 behaviour)` | `_kill_m18_29_every_declared_carrier_is_derived` | `carrier_facts` |
| M18-30 | `aggregation` | `aggregate_carrier_inputs` | `carrier_authority_admitted computed with any() instead of all()` | `_kill_m18_30_the_set_admission_is_worst_case` | `BLOCKED_PENDING_AUTHORITY` |

### What each mutant simulates

- **M18-29** reproduces CR-02 itself: `row_inputs` is swapped for a version that reduces every
  row's carrier set to `discovered_paths[0]` alone -- the exact defect the review found. Its
  killer calls the real `row_inputs` for spec item 4 (the one `cardinality="set"` declaration,
  three real carriers) and asserts `len(carrier_facts) == len(discovered_paths)`; under the
  mutation, `carrier_facts` has exactly one entry regardless of how many paths were discovered.
- **M18-30** simulates the narrower defect of getting the aggregation direction backwards:
  `aggregate_carrier_inputs` is swapped for a version computing `carrier_authority_admitted` with
  `any()` instead of `all()`, so a single admitted carrier could carry an entire non-admitted set
  past the authority gate. Its killer builds item 4's row through the real pipeline (one admitted
  carrier, two non-admitted) and asserts the derived classification is `BLOCKED_PENDING_AUTHORITY`
  (the worst-case/conjunction answer) -- under the mutation it is not.
- **Why the existing `M18-02` could not have caught CR-02:** `M18-02` forces
  `derive_component_reuse_state`'s own `carrier_authority_admitted` *input* to `True` and asserts
  the predicate still refuses via `BLOCKED_PENDING_AUTHORITY`. It exercises whether the predicate
  *consumes* that input correctly, entirely downstream of, and blind to, how that input's value was
  *computed*. CR-02 was a defect in the computation (`row_inputs` reading only the first carrier),
  not in the predicate's consumption of the value once computed -- `M18-02`'s scenario is
  unaffected by whether the aggregation is correct, because it hand-supplies the input directly.

### Observed RED

Captured by running
`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import
test_demo0_component_reuse_matrix_mutation_kills as k; k.observe_red('<id>')"`, traceback's final
line pasted verbatim below.

- **M18-29**: `AssertionError: expected 3 carrier_facts entries, got ({'path': 'src/hayes_verify/evaluator_families/github_branch_policy.py', 'classification': 'CANDIDATE', 'authority_admitted': False, 'aa4_governed_surface': False},)`
- **M18-30**: `AssertionError: expected BLOCKED_PENDING_AUTHORITY, got {'classification': 'REUSE_AS_IS', 'arm': 'UNMODIFIED_AGAINST_NON_AA4_TARGET', 'rationale': 'no authority block, reuse-context relevant, a real carrier, not design-value-only, not hard-bound to the frozen target'}`

## Fact-function extraction (plan 18-09)

`18-REVIEW.md`'s WR-01, WR-02, WR-04 and WR-05 found `demo0_runtime_gap_matrix.py`'s G1-C1, G1-C2,
G3-C2 fact functions and its `_test_is_collectable` helper deciding their answer via brittle
whole-file substring/co-occurrence heuristics despite their own docstrings describing structural
tracing -- each was a future silent false-favourable, not a defect that mis-fired against the
measured tree today. Plan 18-09 replaced all of them with genuine `ast` structural extractors.
Three new mutants, `M18-31`..`M18-33`, continuing the phase-wide id namespace from plan 18-08's
`M18-30` (this file's own namespace continues from plan 18-06's `M18-28`; `M18-29`/`M18-30` belong
to the component reuse matrix's own mutation-kill file).

| id | kind | target | mutation | killer | message substring |
|----|------|--------|----------|--------|--------------------|
| M18-31 | `fact_function` | `_typed_sources_combined_in_function` | `replaced by one returning a single fabricated class name, never tracing references` | `_kill_m18_31_the_typed_source_extraction_is_load_bearing` | `G2-C1` |
| M18-32 | `fact_function` | `_unpersisted_blocked_run_paths` | `replaced by one returning an empty tuple unconditionally` | `_kill_m18_32_the_unpersisted_path_scan_is_load_bearing` | `G3-C2` |
| M18-33 | `fact_function` | `_test_is_collectable` | `replaced by one returning True unconditionally, regardless of nesting` | `_kill_m18_33_only_a_top_level_test_is_collectable` | `_test_is_collectable` |

### What each mutant simulates

The class of defect these three close is exactly the one the outcome-forcing criterion mutants
(`M18-14`..`M18-22`) can never prove: those mutants force a criterion's already-derived *outcome
value* through `_FACT_FUNCTIONS` and ask only whether the gap's status moves, never whether the
real fact-deriving *function itself* can produce anything other than its current answer from real
repository facts -- the same gap CR-1's `M18-28` closed for G2-C3's discovery step, extended here
to the three remaining unsound extractors WR-01/WR-02/WR-04/WR-05 replaced.

- **M18-31** swaps `_typed_sources_combined_in_function` (G2-C1's own structural reference tracer,
  also reused by G2-C2 and by G2-C3's own `_combines_two_or_more_typed_sources` discovery step)
  for one that always returns a single fabricated class name, never genuinely tracing references.
  Its killer calls the REAL `representation_carries_two_or_more_typed_sources` (G2-C1) directly --
  never through a `_FACT_FUNCTIONS` wrapper -- and asserts the outcome still equals the recorded
  real `SATISFIED`; under the mutation, `len(combined_in) >= 2` can never hold, and the real
  outcome genuinely flips to `NOT_SATISFIED`.
- **M18-32** swaps `_unpersisted_blocked_run_paths` (G3-C2's own branch-structure tracer) for one
  that always returns an empty tuple. Its killer calls the REAL `blocked_run_persistence_is_fail_
  closed` (G3-C2) directly and asserts the outcome still equals the recorded real `NOT_SATISFIED`;
  under the mutation, the criterion wrongly flips to `SATISFIED`.
- **M18-33** swaps `_test_is_collectable` (WR-04's own top-level-only search, and the D18-13
  guarantee every `test`-kind citation depends on) for one that reports collectable
  unconditionally. Its killer writes a throwaway module into a directory obtained from `tempfile`
  (never the pytest temporary-directory fixture, whose base is pinned repository-wide) containing
  the target test name only as a nested definition, and asserts the REAL `_test_is_collectable`
  reports it not collectable; under the mutation, it wrongly reports collectable.

### Observed RED

Captured by running
`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import
test_demo0_runtime_gap_matrix_mutation_kills as k; k.observe_red('<id>')"`, traceback's final line
pasted verbatim below.

- **M18-31**: `AssertionError: G2-C1: expected 'SATISFIED' (recorded real outcome), got 'NOT_SATISFIED' -- facts={'typed_source_classes': ['FrozenTargetBinding', 'LiveEnvironmentSource', 'EvidenceRequest'], 'combined_in': ['FABRICATED_TYPED_SOURCE']}`
- **M18-32**: `AssertionError: G3-C2: expected 'NOT_SATISFIED' (recorded real outcome), got 'SATISFIED' -- facts={'unpersisted_paths_found': False, 'unpersisted_paths': []}`
- **M18-33**: `AssertionError: _test_is_collectable: expected False for a nested-only definition, got True`

### Branch reachability across all nine criteria

Proved by one named counterfactual-tree test,
`tests/test_demo0_runtime_gap_matrix.py::
test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree` -- the systematic
form of the single check `M18-28` introduced: every criterion's other branch is reachable from
repository state, not merely from a forced outcome value. First column is a criterion id, never an
`M18-` id, so the ledger row parser above does not pick up this table.

| criterion | real outcome | counterfactual outcome | proving test |
|---|---|---|---|
| G1-C1 | `NOT_SATISFIED` | `SATISFIED` | `test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree` |
| G1-C2 | `NOT_SATISFIED` | `SATISFIED` | `test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree` |
| G1-C3 | `SATISFIED` | `NOT_SATISFIED` | `test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree` |
| G2-C1 | `SATISFIED` | `NOT_SATISFIED` | `test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree` |
| G2-C2 | `SATISFIED` | `NOT_SATISFIED` | `test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree` |
| G2-C3 | `SATISFIED` | `NOT_SATISFIED` | `test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree` |
| G3-C1 | `SATISFIED` | `NOT_SATISFIED` | `test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree` |
| G3-C2 | `NOT_SATISFIED` | `SATISFIED` | `test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree` |
| G3-C3 | `OPEN_PENDING_UNPERFORMED_RULING` | `NOT_SATISFIED` | `test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree` |
