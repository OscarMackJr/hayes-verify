# Phase 18 Plan 03: Section 10 Reconciliation Decisions

Written by plan `18-03` (REUSE-02's pre-registration plan), pinned `==` in both directions against
`hayes_verify.demo0_runtime_gap_matrix.GAP_LIST_RECONCILIATION` and `WORDING_RECONCILIATION` by
`tests/test_demo0_runtime_gap_matrix.py::test_the_reconciliation_record_matches_the_declared_reconciliations`.
Plan `18-07` appends the phase's measured outcomes to this file; this record does not pre-empt that.

## R1 — Three versus four versus three

`handoff.md` line 24, quoted verbatim inside the tracked D8 record
(`docs/aa4-d8-corrected-readiness-declaration.md:36-38`):

> D8 is the current implementation/readiness gate. Known gaps: no dedicated GitHub App launcher;
> CTRL-039 needs both a live environment source and a frozen local binding object while the
> collector supports GET only; persistence cannot seal a complete blocked run.

That sentence names three items. `.planning/ROADMAP.md`'s Phase 6 success criterion 3 names four --
a strict decomposition of those three, transcribed at
`docs/aa4-d8-corrected-readiness-declaration.md:40-51`: dedicated launcher; CTRL-039 dual-source
binding; GET-only evidence; blocked-run sealing. Spec section 10
(`DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md:236-255`) names
three: authorization-aware GitHub App launcher; mixed typed-source representation; complete
fail-closed blocked-run persistence.

**Section 10's three are not `handoff.md`'s three.** Section 10 has no GET-only-evidence item, and
it carries a mixed-typed-source item that neither `handoff.md` nor the ROADMAP decomposition
carries.

- **handoff.md line 24 count:** 3
- **ROADMAP Phase 6 criterion 3 count:** 4
- **Spec section 10 count:** 3

**Per-gap nearest-D8-gap mapping and mismatch, one row per section 10 gap:**

| Gap | Phrase | Nearest D8 gap | Disposition | Mismatch |
|---|---|---|---|---|
| 1 | authorization-aware GitHub App launcher | `dedicated_launcher` | closed | D8 asked whether a dedicated launcher exists; section 10 asks whether it is authorization-aware. The launcher is network-incapable and issues no token, so D8's evidence does not answer "validates authorization before token issuance". |
| 2 | mixed typed-source representation | none | both `ctrl039_dual_source_binding` and `get_only_evidence` are closed, but adjacent | No D8 gap is about mixed typed sources; the two adjacent D8 gaps answer different questions. The yardstick has a hole exactly where the question is hardest. |
| 3 | complete fail-closed blocked-run persistence | `sealed_blocked_record_persistence` | explicitly still open | The D8 disposition is itself split into a shipped capability half and an unperformed scope-judgement half (D4-15) -- the closest match of the three, and still not a `RESOLVED` answer. |

## R2 — Representation versus support

Spec section 10 says *"mixed typed-source **representation**"*
(`DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md:241`). Four other
documents say *"support"* instead:

- `.planning/REQUIREMENTS.md:105`
- `.planning/ROADMAP.md:797`
- `.planning/PROJECT.md:47`
- `LLM Prompt — Execute EMS-Hayes DEMO-0 from hayes-verify.md:179`

The spec's wording governs, per `.planning/REQUIREMENTS.md`'s own source-authority table (the spec
ranks above the requirement decomposition). This divergence is recorded so a later reader does not
treat the requirement's phrasing as the criterion this phase's module actually checks.

- **Spec word:** representation
- **Requirement documents word:** support

## R3 — § 9's "at minimum" versus ROADMAP SC1's "all fourteen"

Plan `18-01` already wrote this reconciliation into
`generated/demo/demo_0_component_reuse_matrix.json`'s `section_nine_at_minimum_reconciliation`
block (mirrored in `hayes_verify.demo0_component_reuse_matrix.SECTION_NINE_AT_MINIMUM_RECONCILIATION`).
Restated here in one paragraph so a reader of this record alone is not missing it: spec section 9
lists its fourteen components as *"At minimum reconcile"*, which permits additions beyond the
fourteen named; Phase 18 declines every such addition (the Phase 7 stream adapters, the portfolio
certification layer, and the D8 closure record itself all deliberately carry no row of their own).
ROADMAP success criterion 1's *"all fourteen"* and section 9's own *"at minimum"* are reconciled by
taking the narrower reading: exactly fourteen rows, no more.

## Pre-registration baseline

- **Task 1 commit SHA:** `c548e0769c9b41b248b9d8ca5d4caabdc72bc8aa`
- **`RUNTIME_GAP_CRITERIA_DIGEST`:** `1c3947e5c642d2a3c64b64715991514f13fdee1580e6acd2026a2ab1514138d6`

This is the only baseline a Phase 19 re-check can use (D18-11's reversibility note): the
pre-registration commit above contains the criteria and nothing that derives, returns, stores, or
names a section 10 status.

## Measured outcomes at phase close

Written by plan `18-07` at phase close, 2026-09-13. Full detail, every command and its verbatim
output, lives in `18-CLOSE-MEASUREMENTS.md`; this section carries the values themselves and a
pointer, per Task 1 § G. Nothing above this heading is edited by this section.

**The three gap statuses**, unchanged since plan `18-04`:

| gap_number | status | status_arm |
|---|---|---|
| 1 | PARTIALLY_RESOLVED | SOME_SATISFIED |
| 2 | RESOLVED | ALL_SATISFIED |
| 3 | PARTIALLY_RESOLVED | RULING_OPEN_CAPS_AT_PARTIAL |

**The six-state reuse distribution**, unchanged since plan `18-01`: `REUSE_AS_IS` 3, `GENERALIZE`
2, `REFERENCE_PATTERN_ONLY` 4, `BLOCKED_PENDING_AUTHORITY` 5, `SUPERSEDED` 0,
`NOT_RELEVANT_TO_DEMO` 0.

**The AA4 candidate surface**, unchanged since plan `18-05`: 5 members, drift `((), ())` in both
directions, every member `authority_admitted: false`.

**Criteria disagreements:** `[]` (empty; auto-populated, unchanged since plan `18-04`).

**A criteria disagreement found by inspection rather than by the auto-populated field:** gap 2's
criterion `G2-C1` carries a `reason` string ("a git-object-reconstructed frozen target binding and
a live environment source") that names a different pair of combined typed sources than its own
`facts.combined_in` field (`["EvidenceRequest", "LiveEnvironmentSource"]`). Measured against
`src/hayes_verify/aa4_live_runtime.py::build_ctrl039_runtime_binding` this session
(`18-CLOSE-MEASUREMENTS.md` § C6 has the full derivation): the `reason` prose is the
code-accurate one -- the function's returned record carries `FrozenTargetBinding` and
`LiveEnvironmentSource` as two distinctly-typed, separately-keyed fields
(`detail["binding"]`/`detail["live_source"]`), while `EvidenceRequest` is consumed only as a
validation input and never carried as its own typed field the same way. `facts.combined_in`'s
extraction logic (a source-text substring scan over the combining function's own body) misses
`FrozenTargetBinding` because it arrives only through an indirectly-called helper function, and
over-counts `EvidenceRequest` because that name appears literally in a parameter annotation.
`G2-C1`'s `SATISFIED` outcome and gap 2's `RESOLVED` status are unaffected under either reading
(`len(combined_in) >= 2` holds both ways) and are unchanged by this finding. Correcting the
extraction logic touches `src/hayes_verify/demo0_runtime_gap_matrix.py` and would require
regenerating `generated/demo/demo_0_runtime_gap_matrix.json`, both outside plan `18-07`'s declared
file scope; left for a future gap-closure plan, per the same "record, do not silently regenerate"
precedent Task 1 § A applies to the absence re-check.

**Pointer:** `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CLOSE-MEASUREMENTS.md`
carries every re-measurement command and its verbatim output in full, including § A (the absence
re-check), § B (the candidate surface), § C (all fourteen reuse rows and all nine criterion
outcomes), § D (the phase surface diff, `FORBIDDEN_TOUCHED []`), and § E (both rulings
byte-unchanged).

## CR-1 correction — G2-C3's fact function de-tautologized (2026-09-13)

Corrective work authorized by the developer on 2026-09-13, following `18-REVIEW.md`'s code review
(`CR-01`, Critical). Orchestrator-directed, scoped to this one finding; not a new plan.

**What was wrong.** `representation_reachable_from_aa4_governed_surface` (`G2-C3`, "is it reachable
from inside the AA4 governed surface rather than only from a Phase 7 adapter outside it?") computed
`reachable` by comparing a hand-typed literal (`module_rel_path = "src/hayes_verify/aa4_live_
runtime.py"`) against its own prefix, never threading through the actual carrier `G2-C1`/`G2-C2`
found. `reachable` was fixed `True` at author time whenever the literal file existed and was
admitted authority: the criterion's own `NOT_SATISFIED` branch was unreachable by construction --
dead code. `G2-C3` is one of three criteria whose unanimous `SATISFIED` produces gap 2's
`ALL_SATISFIED` arm, the phase's only `RESOLVED` gap. The existing mutant `M18-19` did not catch
this: it only force-flips the criterion's already-derived *outcome value* through `_FACT_FUNCTIONS`
and never asks whether the real fact function could produce that value on its own from repository
state.

**What it was corrected to.** `representation_reachable_from_aa4_governed_surface` now calls a new
function, `_discover_representation_combiner_path`, which walks every `.py` file under
`src/hayes_verify` (via the module's own sanctioned `_walk_repository_files` helper -- `os.walk`,
GC2-WR-03, never `rglob` or a `**` glob) in sorted order and returns the first file whose own
module body genuinely combines two or more `NamedTuple`-based typed-source classes inside one
function (`_combines_two_or_more_typed_sources`) -- the same structural question
`representation_carries_two_or_more_typed_sources` (`G2-C1`) answers for the one file it checks,
asked here over the whole surface instead of asserted by a literal. The discovered path (or
`None`, if no file under the walked surface qualifies) is what `G2-C3` now classifies against
`AA4_SURFACE_PREFIXES`. A combiner discovered outside the AA4 surface, or no combiner discovered at
all, now genuinely reaches `NOT_SATISFIED` -- the branch is reachable from repository state, not
merely declared. `RUNTIME_GAP_CRITERIA`, `GAP_STATUS_RULE`, `GAP_STATUS_RULE_ARMS` and
`RUNTIME_GAP_CRITERIA_DIGEST` were not touched; `criteria_digest() == RUNTIME_GAP_CRITERIA_DIGEST`
holds unchanged.

**Gap 2's status, before and after.** Measured, not asserted, both times:

| | Gap 2 status | Gap 2 arm | `G2-C3` outcome | `G2-C3` facts.path |
|---|---|---|---|---|
| Before (CR-1's tautology) | `RESOLVED` | `ALL_SATISFIED` | `SATISFIED` | `src/hayes_verify/aa4_live_runtime.py` (hand-typed literal) |
| After (corrected discovery) | `RESOLVED` | `ALL_SATISFIED` | `SATISFIED` | `src/hayes_verify/aa4_live_runtime.py` (discovered fresh via `_discover_representation_combiner_path`) |

**Gap 2's status did not change.** The genuine, repository-wide discovery independently finds the
same file G2-C1/G2-C2 already examine (`aa4_live_runtime.py`'s `build_ctrl039_runtime_binding`
combines two `NamedTuple`-based typed-source classes), and that file is inside the AA4 governed
surface, so `G2-C3` still reaches `SATISFIED` and gap 2 still reaches `RESOLVED`/`ALL_SATISFIED`.
This is recorded as measured, not assumed: the corrected measurement happens to agree with the
prior (tautological) one on today's tree, but it is no longer guaranteed to agree by construction --
a future combiner that moved outside the AA4 surface, or disappeared entirely, would now change
`G2-C3`'s outcome, which the pre-correction literal could never do. Re-running
`./.venv/Scripts/python.exe -m hayes_verify.demo0_runtime_gap_matrix` after the fix changed exactly
one string in `generated/demo/demo_0_runtime_gap_matrix.json` -- `G2-C3`'s own `reason` text, now
describing the discovered-and-classified path rather than the asserted-and-classified one. No other
field in the artifact changed; the artifact was re-derived through the module's own writer, never
hand-edited, and re-validates with `ERRORS 0` and `CONTRADICTIONS []`.

**Mutation coverage.** A new mutant, `M18-28` (kind `discovery`, target
`_discover_representation_combiner_path`), was added to
`tests/test_demo0_runtime_gap_matrix_mutation_kills.py` and `18-MUTATION-LEDGER.md`, continuing the
phase-wide `M18-` id namespace. It forces the discovery step to return `src/hayes_verify/
stream_adapter_aa4.py` (a real, tracked file outside every `AA4_SURFACE_PREFIXES` member -- this
module's own `G2-C3` docstring already names it as the contrasting Phase 7 adapter outside the AA4
surface) and asserts the REAL `representation_reachable_from_aa4_governed_surface`, called
directly rather than through a `_FACT_FUNCTIONS` outcome-forcing wrapper, now reports
`NOT_SATISFIED`. Observed RED (`18-MUTATION-LEDGER.md` has the full traceback): `AssertionError:
G2-C3 discovery: expected 'SATISFIED' (recorded real outcome), got 'NOT_SATISFIED' --
facts={'path': 'src/hayes_verify/stream_adapter_aa4.py', 'reachable': False}`. `M18-01`..`M18-27`
are unchanged.

**Out of scope, left as disclosed debt.** `18-REVIEW.md`'s second Critical (`CR-02`,
`demo0_component_reuse_matrix.py`'s `row_inputs` using only `discovered_paths[0]` for a
`cardinality="set"` row) and its five Warnings and one Info are not addressed by this correction.
`18-CHECKPOINT-D18-15.md`'s developer ruling was not touched, re-verified, or re-ruled.

## CR-2 correction -- set-cardinality rows aggregated over every carrier (2026-09-13)

Gap-closure work by plan `18-08`, closing `18-REVIEW.md`'s second Critical (`CR-02`).

**What was wrong.** `row_inputs` in `src/hayes_verify/demo0_component_reuse_matrix.py` computed
every governance-relevant predicate input -- `carrier_classification`,
`carrier_authority_admitted`, `aa4_governed_surface`, and `hard_bound_to_frozen_target` -- from a
single path: `carrier_path = discovered_paths[0] if discovered_paths else None`. This is correct
for a `cardinality="one"` declaration, but spec item 4 ("GitHub read-only client") is declared
`cardinality="set"` with three real, independent carrier files, and `discovered_paths` is sorted,
so `carrier_path` was silently pinned to whichever of the three sorted first -- the other two
members of the declared set were never inspected for any of these facts. The defect was
structural, not data-dependent: none of the three files hits `FROZEN_TARGET_TOKENS` today, so the
row's `BLOCKED_PENDING_AUTHORITY` classification happened to be correct either way, but a future
hard-binding or a differing git classification/authority-admission state in either later-sorting
member would have kept reporting only the first member's facts, with no test catching it.

**What it was corrected to.** Three module-level functions, each closing CR-02 by name in its own
docstring:

- `carrier_facts(discovered_paths, *, repository_root)` -- one `{"path", "classification",
  "authority_admitted", "aa4_governed_surface"}` dict per discovered path, sorted by `path`,
  routed through `demo0_source_classifier`'s existing `_classify_path`/
  `eligibility_authority_admission` (D18-14), never a second classifier.
- `frozen_binding_facts_over_set(discovered_paths, *, repository_root)` -- the union of the
  existing `frozen_binding_facts` over every discovered path, each fact extended with its own
  `"path"`, calling the module-global `frozen_binding_facts` by its bare name so mutant `M18-13`
  keeps biting through the union.
- `aggregate_carrier_inputs(facts, frozen_facts)` -- a pure function of its two arguments
  computing `carrier_authority_admitted` (the conjunction over the set), `aa4_governed_surface`
  (the disjunction), `hard_bound_to_frozen_target` (true if any carrier hits a frozen-target
  token), and `carrier_classification` (the first non-admitted carrier's classification in sorted
  path order, or the first carrier's classification if all are admitted, or `None` with no
  carrier).

`row_inputs` now computes `facts`/`frozen`/`aggregated` through these three functions and returns
a new `"carrier_facts"` key alongside the four aggregates; `carrier_path` is retained only as the
representative anchor for `derive_component_reuse_state`'s no-carrier refusal arm (D18-07 arm 4),
with its docstring stating no governance value is derived from it. `build_component_reuse_matrix`
writes `carrier_facts` into every row (immediately after `governing_authority_admitted`) and
replaces the single-path `frozen_binding_facts` computation with
`frozen_binding_facts_over_set`. `_semantic_contradictions` re-derives the conjunction and
disjunction from each row's own recorded `carrier_facts` and refuses a record whose stored
scalar disagrees, and also refuses a record whose `carrier_facts` paths do not equal
`sorted(discovered_paths)`, or whose `frozen_binding_facts` names a path outside
`discovered_paths`.
`schemas/demo0_component_reuse_matrix.schema.json` requires `carrier_facts` on every component
(a closed, `additionalProperties: false` object per entry) and a `path` on every
`frozen_binding_facts` entry. `derive_component_reuse_state`, `PRECEDENCE_ARMS`, and every
declaration were untouched.

**Item 4's row, before and after.** Measured, not asserted, both times:

| | carrier_classification | carrier_authority_admitted | aa4_governed_surface | hard_bound_to_frozen_target | carrier_facts |
|---|---|---|---|---|---|
| Before (CR-02's defect) | `CANDIDATE` (from `discovered_paths[0]` alone) | `False` (from `discovered_paths[0]` alone) | `False` (from `discovered_paths[0]` alone) | `False` (from `discovered_paths[0]` alone) | not recorded |
| After (set aggregation) | `CANDIDATE` (worst-case: first non-admitted carrier, sorted) | `False` (conjunction over all three) | `False` (disjunction over all three) | `False` (union over all three) | 3 entries: `github_branch_policy.py` (`CANDIDATE`, not admitted), `github_security_monitoring.py` (`CANDIDATE`, not admitted), `pilots/github_collectors.py` (`PUBLISHED`, admitted) |

Item 4's classification (`BLOCKED_PENDING_AUTHORITY`) and precedence arm (`AUTHORITY_BLOCKED`)
did not change -- the worst-case answer over the set is identical to the first member's answer on
today's tree, because all three carriers agree on the governance-relevant facts that matter here
(none inside `AA4_SURFACE_PREFIXES`, none hard-bound). This is recorded as measured, not assumed:
the two later-sorting carriers are now genuinely load-bearing (`test_a_non_first_carrier_alone_
changes_the_row_inputs` proves this directly against synthetic carrier sets), and a future
divergence in either one would now move the row's aggregates, which the pre-correction code could
never do.

**All fourteen rows, before and after.** Measured directly this session: the fourteen
`(spec_item, classification, precedence_arm)` triples are byte-identical before and after this
correction --

`REUSE_AS_IS` 3, `GENERALIZE` 2, `REFERENCE_PATTERN_ONLY` 4, `BLOCKED_PENDING_AUTHORITY` 5,
`SUPERSEDED` 0, `NOT_RELEVANT_TO_DEMO` 0

-- exactly the pre-registered prediction in `18-08-PLAN.md`'s own `<pre_registered_measurements>`
block. Every prediction in that block was confirmed, not contradicted: the one
`cardinality="set"` row (spec item 4) and the twelve single-carrier rows; item 4's three carriers'
classifications and admissions (`CANDIDATE`/`False`, `CANDIDATE`/`False`, `PUBLISHED`/`True`); no
row's classification or arm moved; and the seven rows carrying frozen-binding facts (item 1: 6,
item 2: 1, item 3: 1, item 5: 2, item 6: 3, item 8: 6, item 11: 1 -- each fact gained a `path` key,
none was added or lost). The total `carrier_facts` count across all fourteen rows is 15 (twelve
single-carrier rows + item 4's three carriers + item 13's zero, the one genuinely absent
component).

**Mutation coverage.** Two new mutants, `M18-29` and `M18-30`, continuing the phase-wide `M18-`
id namespace after plan `18-06`'s `M18-28` (both in `tests/test_demo0_component_reuse_matrix_
mutation_kills.py` and `18-MUTATION-LEDGER.md`):

- `M18-29` swaps `row_inputs` for a version that reduces every row to its first discovered path
  only -- the exact pre-CR-02 defect. Its killer asserts a `carrier_facts` entry count equal to
  the number of discovered paths for spec item 4; observed RED (verbatim): `AssertionError:
  expected 3 carrier_facts entries, got ({'path': 'src/hayes_verify/evaluator_families/
  github_branch_policy.py', 'classification': 'CANDIDATE', 'authority_admitted': False,
  'aa4_governed_surface': False},)`.
- `M18-30` swaps `aggregate_carrier_inputs` for a version computing `carrier_authority_admitted`
  with `any()` instead of `all()`. Its killer asserts item 4's real row still classifies
  `BLOCKED_PENDING_AUTHORITY` (the worst-case/conjunction answer); observed RED (verbatim):
  `AssertionError: expected BLOCKED_PENDING_AUTHORITY, got {'classification': 'REUSE_AS_IS', 'arm':
  'UNMODIFIED_AGAINST_NON_AA4_TARGET', 'rationale': 'no authority block, reuse-context relevant, a
  real carrier, not design-value-only, not hard-bound to the frozen target'}`.

`M18-01`..`M18-28` are unchanged.

**The wave-3 pre-registered yardstick was not touched.**
`src/hayes_verify/demo0_runtime_gap_matrix.py` was not opened at any point in this plan;
`git diff --quiet -- src/hayes_verify/demo0_runtime_gap_matrix.py` exits 0 throughout.

**The interpreter-binding gate's true history (recorded here in substance, per this plan's own
`<gate_history>`, so no later reader infers a false correction narrative).** The gate
(`test_no_phase_eighteen_plan_invokes_a_bare_python`) was measured RED by the planner at plan time
on 2026-09-13, on one line of `18-VERIFICATION.md`'s `Behavioral Spot-Checks` table. That line was
repaired by the orchestrator at commit `54d882140a`, before this plan (`18-08`) was executed --
not by this plan. This plan's own contribution to that gate is coverage only: it adds two new
documents (`18-08-PLAN.md`, `18-09-PLAN.md`) to the gate's scan surface, and both are confirmed
offender-free (`test_no_phase_eighteen_plan_invokes_a_bare_python` and `test_every_phase_eighteen_
document_is_reached_by_the_scanner` both pass with `18-08-PLAN.md` and `18-09-PLAN.md` present on
disk).

**Out of scope, left as disclosed debt.** `18-REVIEW.md`'s five Warnings and one Info are not
addressed by this correction. `18-CHECKPOINT-D18-15.md`'s developer ruling was not touched,
re-verified, or re-ruled.
