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
