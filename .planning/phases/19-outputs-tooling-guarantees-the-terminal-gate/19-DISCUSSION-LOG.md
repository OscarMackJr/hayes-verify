# Phase 19: Outputs, Tooling Guarantees & the Terminal Gate - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-12
**Phase:** 19-Outputs, Tooling Guarantees & the Terminal Gate
**Areas discussed:** Report authorship & claim citation · The terminal verdict predicate · Counters
& the no-ruling guard · Artifact set, paths & the 18/19 line · Summary population & AUTH-01 ·
Determinism proof shape (TEST-01) · Fail-closed arms: re-prove or cite (TEST-02) · Baseline
comparison & suite budget (TEST-03) · The control-ID partition (raised after the first eight)

All eight initially-offered areas were selected, then a ninth was opened when the disjointness
decision collided with the human-review source decision.

---

## Report authorship & claim citation (OUT-02)

**How is the 15-section report produced?**

| Option | Description | Selected |
|--------|-------------|----------|
| Generated skeleton + authored narrative | Module emits all fifteen headers, tables and numbers; authored prose confined to digit-free narrative blocks; a test asserts no numeral outside a generated region | ✓ |
| Fully generated, no authored prose | Trivially strong enforcement; reads as a data dump in the three judgement sections | |
| Authored prose + claims gate | Best prose; the gate must parse free text — the weakest enforcement surface available | |

**What does "names the command or file it was measured from" resolve to?**

| Option | Description | Selected |
|--------|-------------|----------|
| Per-claim inline citation token | Repo-relative artifact path + JSON pointer, or the exact command; every claim self-resolving | ✓ |
| Claim IDs + generated registry | Readable report, machine-checkable appendix; one indirection | |
| Section-level provenance header | Lightest; a number can drift from its stated source unnoticed | |

**What check enforces the citation rule, and what is its RED control?**

| Option | Description | Selected |
|--------|-------------|----------|
| Claim-resolution test | Every claim resolves to a live pointer whose current value equals the printed value; RED by repointing at a stale value | ✓ |
| Round-trip regeneration test | Strongest, but forbids authored prose the generator does not own | |
| Numeral-outside-generated-block test | Proves nothing about whether generated numbers are correct | |

**Add the numeral-outside-block test as a companion?**

| Option | Description | Selected |
|--------|-------------|----------|
| Yes — both, they catch different things | Two named checks, two RED controls; without it an authored number in narrative prose is invisible | ✓ |
| No — claim-resolution only | One enforcement surface; a known hole | |
| Yes, but as a lint-style warning | An advisory gate is not a mitigation under CLAUDE.md § threat models | |

**How do the generated and authored halves stay in sync?**

| Option | Description | Selected |
|--------|-------------|----------|
| Separate narrative source, merged at build | Report is a pure build output; a round-trip test can prove the committed copy matches a fresh build | ✓ |
| In-place refresh between sentinel markers | A lost marker silently drops a generated region | |
| Generated once, then hand-maintained | An artifact change strands the report with no mechanical route back | |

**What does "recommended demo control profile" contain, with 0 of 80 eligible?**

| Option | Description | Selected |
|--------|-------------|----------|
| Empty profile + the conditions that would have to change | Derived from the matrix, not written | ✓ |
| Empty + a labelled candidate-set projection | The candidate set also measures 0 today | |
| Nearest-miss ranking of controls | Edges toward a target profile CTRL-04 exists to prevent | |

**Notes:** The recommendation offered was the skeleton+narrative option, on the grounds that it buys
real prose while keeping a structurally checkable rule; the user took it, and then took the
companion-guard option that closes its one hole.

---

## The terminal verdict predicate (OUT-04)

**Does `demo_eligible_count > 0` belong in the READY predicate?**

| Option | Description | Selected |
|--------|-------------|----------|
| No — § 17's literal conditions | 80_OF_80 plus the five zero counters; 0 eligible is a reported finding | ✓ |
| Yes — a zero profile cannot be specified | BLOCKED with the zero named as its reason | |
| Neither literal — add an inputs-complete conjunct | Catches a summary assembled over a missing input | |

**If a required upstream input is missing or invalid?**

| Option | Description | Selected |
|--------|-------------|----------|
| Refuse to emit: governed stop, no artifact | RefusedError, nothing written; matches the matrix's refusal path and AUTH-03 | ✓ |
| Emit with BLOCKED + exact reason | Leaves an inspectable record; also leaves something citable as "the reconciliation" | |
| Emit with the field UNRESOLVED + BLOCKED | Most granular, most surface to get wrong | |

**How is the predicate proven non-inert?**

| Option | Description | Selected |
|--------|-------------|----------|
| Mutation kill per conjunct | Flip each input, assert status or reason changes; every arm RED first | ✓ |
| Positive control + per-conjunct negatives | A conjunct can be satisfied for the wrong reason | |
| Fixture table over both polarities | Coverage is whatever the author enumerated | |

**Shape of BLOCKING_REASON when several conditions fail?**

| Option | Description | Selected |
|--------|-------------|----------|
| First failure under a pinned precedence order | One exact reason as § 17 asks; the D16-12 mechanism | ✓ |
| All failures, ordered, in one string | Nothing hidden; reads as a list rather than an exact reason | |
| One primary reason + a full failures array | Satisfies § 17 and loses nothing; one more field to keep in sync | |

**Notes:** The first and second answers appear to conflict and do not — recorded as D19-07. The
inputs-complete check is a *load-time* refusal that runs before the predicate, so the predicate
never sees a partial input set and needs no inputs conjunct.

---

## Counters & the no-ruling guard (OUT-04)

**What makes a counter "measured"?**

| Option | Description | Selected |
|--------|-------------|----------|
| Structural gate → git-derived count → UNRESOLVED | Never a bare 0; D15-11's fourth state where neither rung is available | ✓ |
| All five computed from git facts | Uniform; forces a count for PUSHES where no clean local fact exists | |
| All five declared with cited evidence | The "prose asserting a control" shape; would need `accept` dispositions | |

**What measures SOURCE_CONTROL_SEMANTICS_CHANGED = 0?**

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 17's two checks, re-run and recorded | The tracked-closure test plus the `--manifest-check` D17-03 already schedules | ✓ |
| Widen to the whole tracked src/ surface | A new check with a new exclusion list | |
| Closure checks plus contracts and registry data | Risks going red on legitimate Wave 2D work | |

**What structurally prevents a ruling being recorded?**

| Option | Description | Selected |
|--------|-------------|----------|
| Schema refusal + content sweep, both with RED controls | Structure and content, two independent surfaces | ✓ |
| Schema refusal only | Nothing stops a ruling in an allowed free-text field — how Phase 1's happened | |
| Content sweep only | A field added later sits outside the sweep's enumeration | |

**What else does the gate record carry?**

| Option | Description | Selected |
|--------|-------------|----------|
| A clearly-labelled prepared recommendation | CERT-03 precedent; RECOMMENDATION_PREPARED states only that one is prepared | ✓ |
| Only the reached-not-performed fact | Zero conflation risk; no prepared analysis for the reviewer | |
| Recommendation in a separate artifact | Physical separation; one more artifact to explain | |

---

## Artifact set, paths & the 18/19 line (OUT-01)

**Where does the report live?**

| Option | Description | Selected |
|--------|-------------|----------|
| `docs/demo/` — the spec's own path | No deviation note needed for the .md at all | ✓ |
| `docs/` flat, matching existing convention | A documented deviation for tidiness alone | |
| Under the phase directory | The report is a product of the milestone, not planning about it | |

**Who emits the reuse and runtime-gap matrices?**

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 18 emits both; Phase 19 reads them | The classifying phase owns its artifact and schema, as 15/16/17 each did | ✓ |
| Phase 19 emits both from Phase 18's records | Transcription is where a cited evidence link gets lost | |
| Phase 18 emits; Phase 19 backfills if absent | Contradicts the load-time refusal; moves REUSE-01/02 into Phase 19 | |

**How are the four unnamed precursor artifacts explained?**

| Option | Description | Selected |
|--------|-------------|----------|
| An artifact-inventory subsection in the report | Whole set explained in one place a reader can check | ✓ |
| A one-line note in report § 2 | Thin evidence that OUT-01's deviation clause was addressed | |
| A generated manifest artifact + a pointer | The inventory needs an entry for itself | |

**Phase 16's 2.7 MB matrix — consumed or rebuilt?**

| Option | Description | Selected |
|--------|-------------|----------|
| Consumed as-is, schema re-validated, digest recorded | Report numbers pinned to exact input bytes; closed-phase boundary respected | ✓ |
| Rebuilt as part of the determinism proof | Strongest determinism evidence; would have Phase 19 adjudicate a closed phase | |
| Consumed as-is, no re-check | A later edit silently invalidates the report with no gate firing | |

---

## Summary population & AUTH-01 (OUT-03, AUTH-01)

**How is AUTH-01 carried?**

| Option | Description | Selected |
|--------|-------------|----------|
| Add it to Phase 19's requirements and discharge it here | ROADMAP line and Traceability row both updated | ✓ |
| Carry it, tick only on full-text satisfaction | Partial satisfaction recorded as partial, EXEC-02 precedent | |
| Leave it with Phase 15, satisfied incidentally | A requirement discharged by coincidence is one nobody proved | |

**What proves no field sits at its template default?**

| Option | Description | Selected |
|--------|-------------|----------|
| Per-key provenance map | Distinguishes a measured 0 from an unpopulated 0, which a sentinel sweep cannot | ✓ |
| Provenance map + sentinel sweep | The sentinel half can only catch what provenance already catches | |
| Sentinel template sweep | Proves a sentinel was overwritten, not that what replaced it was measured | |

**EMS branch, tag and dirty count — pinned or re-measured?**

| Option | Description | Selected |
|--------|-------------|----------|
| Re-measure, record both, flag divergence | D15-04's resolve/record/flag, never refuse | ✓ |
| Read Phase 15's authority record only | Deterministic; would assert a dirty count with a short shelf life | |
| Re-measure and refuse on divergence | Contradicts D15-04; hostages the terminal state to a sibling repo's working tree | |

**What else goes in the summary?**

| Option | Description | Selected |
|--------|-------------|----------|
| Spec keys + § 17 block + separated provenance namespace | Spec shape preserved; evidence beside it, not mixed into it | ✓ |
| Spec keys + § 17 block only; provenance in a sibling | Evidence one file away from the claim | |
| Spec keys and § 17 block, nothing more | OUT-03's check would have no data to check against | |

---

## Determinism proof shape (TEST-01)

**What does "semantically equivalent" mean against re-measured state?**

| Option | Description | Selected |
|--------|-------------|----------|
| Equivalence modulo a pinned volatile-field allowlist | A second test asserts the allowlist is exactly that set | ✓ |
| Byte-identity, with volatility designed out | Strongest; would drop the drift detection just chosen | |
| Custom semantic comparator | A second implementation of the artifact's semantics | |

**How is non-vacuity proven?**

| Option | Description | Selected |
|--------|-------------|----------|
| PYTHONHASHSEED variation across subprocesses + a RED control | Both, because each alone has a known blind spot | ✓ |
| PYTHONHASHSEED variation only | Passes forever without ever having been seen to fail | |
| RED control only | Proves it fires against one injected defect, seed never varying | |

**What does the determinism test cover?**

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 19's outputs + an ordering sweep over prior artifacts | Full proof where Phase 19 owns the code, ordering evidence elsewhere | ✓ |
| Every demo0 builder re-driven | Broadest; rebuilds 2.7 MB per run and adjudicates closed phases | |
| Phase 19's own outputs only | TEST-01 reads as more than the last phase's assembler | |

**What is the ordering rule?**

| Option | Description | Selected |
|--------|-------------|----------|
| One pinned rule, enforced by a walker over every array | A new collection is covered the day it appears | ✓ |
| Per-field declared orderings | A collection with no table entry is silently unchecked | |
| Sorted keys throughout, including object keys | Flattens the § 17 block's meaningful spec order | |

---

## Fail-closed arms (TEST-02)

**Re-prove or cite the prior phases' gates?**

| Option | Description | Selected |
|--------|-------------|----------|
| Re-prove against Phase 19's builder + a written adequacy audit of cited tests | Guards "existence is not sufficiency" | ✓ |
| Re-prove all four fresh, cite nothing | Tests a thinner surface than where those inputs are actually read | |
| Cite existing tests with a resolution check | The exact shape Phase 1 shipped and the v1.0 audit caught | |

**How granular are the refusal arms?**

| Option | Description | Selected |
|--------|-------------|----------|
| Per-input × per-defect | Missing / unparseable / schema-invalid / semantically contradictory, each with its own reason | ✓ |
| Per-input, one arm each | Collapses four failure modes; empty-but-parseable is the one that slips | |
| One generic invalid-input arm | Puts § 17's exactness in free text rather than structure | |

**What does "unknown control ID" mean here?**

| Option | Description | Selected |
|--------|-------------|----------|
| Membership + coverage + disjointness | Three checks, three RED controls | ✓ |
| Membership + coverage | A control in two lists at once passes | |
| Membership only | Says nothing about a control missing from the ledger | |

**Where are RED observations recorded?**

| Option | Description | Selected |
|--------|-------------|----------|
| A dedicated observed-RED record in the phase | The Phase 12/13 gap-closure shape; survives frozen plans | ✓ |
| In the phase SECURITY.md threat rows | Written at close, so observations need capturing somewhere first | |
| In each plan task's verification output | Scattered, and frozen plans leave corrections nowhere to land | |

---

## Baseline comparison & suite budget (TEST-03)

**What is compared against the v2.1 baseline?**

| Option | Description | Selected |
|--------|-------------|----------|
| Passed ≥ 1305, every failure inside the recorded residual | PROJECT.md's own Phase 17 Key Decision, applied as the gate | ✓ |
| Strict: 0 failed, residual closed first | Reopens the developer's D2 acceptance; imports v2.1 debt | |
| Compare to Phase 17's 1936/3 | Ratchets the criterion the wrong way | |

**How is Phase 17's third failure handled?**

| Option | Description | Selected |
|--------|-------------|----------|
| Environment precondition, recorded and checked before the run | Residual stays at exactly its two named node IDs | ✓ |
| Add it to the accepted residual | The "smooth a failure into the accepted set" move Phase 17 refused | |
| Investigate and close it in Phase 19 | Would mean widening a credential sweep's allowlist to quiet a failure | |

**Full-suite run budget?**

| Option | Description | Selected |
|--------|-------------|----------|
| One at the phase gate, per-file runs throughout | Phase 17's pattern; always every `tests/test_demo0_*.py` after adding a module | ✓ |
| Two: one after the builder lands, one at the gate | Up to 30 extra minutes; superseded by the gate run | |
| One at the gate only, no per-file discipline | Re-opens the discovery-token trap | |

**What proves no test was relaxed or deleted?**

| Option | Description | Selected |
|--------|-------------|----------|
| Node-ID survival + a diff check over tests/ | Catches deletion, renaming, and silent weakening | ✓ |
| Node-ID survival only | A test can keep its ID and have its assertions gutted | |
| Diff check over tests/ only | Would need an exception list for legitimate strengthening | |

---

## The control-ID partition (opened after the first eight)

Raised because the disjointness check requires the 80 controls to partition across § 13's three list
keys, and Phase 16's nine-state vocabulary does not obviously supply that. Measured first, from
`generated/demo/demo_0_control_support_matrix.json`.

**Which field feeds `human_review_control_ids`?**

| Option | Description | Selected |
|--------|-------------|----------|
| The § 12 concept field — 5 controls | `requires_human_review`; the field that means what the key's name says | ✓ |
| The Machine Support value — 4 controls | One field for all three lists; a control needing review would be absent from the list | |
| Both, as two clearly-distinct keys | Neither concept collapsed; one more key | |

**Does `unsupported_for_demo` swallow AUTHORITY_GAP?**

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, via a declared state→list mapping, distinction preserved in the matrix | Summary answers "which"; matrix answers "why"; report § 6 carries the 41/35 split | ✓ |
| Yes, plus a separate authority-gap key | Another key beyond § 13's set | |
| No — the 41 only | The 35 would appear in no list, failing coverage | |

**What is the partition check enforced over?**

| Option | Description | Selected |
|--------|-------------|----------|
| A declared total mapping from all nine states, tested three ways | Totality, faithful application, disjointness + coverage | ✓ |
| Over the three emitted lists directly | A mis-mapped state passes cleanly | |
| Mapping totality only | Proves the table is complete, not that the lists were built from it | |

**Where does a MACHINE_READY-but-ineligible row map?**

| Option | Description | Selected |
|--------|-------------|----------|
| To `unsupported_for_demo`, with blocking_reason carrying the why | Mapping stays total; no state left with nowhere to go | ✓ |
| Refuse — treat it as a contradiction | D16-13 makes the combination legitimate; a false fail-closed | |
| A fourth list for machine-ready-but-ineligible | Empty today; same move as the declined ranking | |

**Follow-up — the collision.** Drawing the human-review list from the § 12 field makes a three-way
disjoint partition arithmetically impossible: the 5th control is `AUTHORITY_GAP` by machine state
and would appear in two lists.

| Option | Description | Selected |
|--------|-------------|----------|
| Two-list partition + a cross-cutting human-review list | Preserves CTRL-06; the report must state that the list is cross-cutting | ✓ |
| Human review takes precedence; three lists partition | Imposes a precedence between two § 12 concepts CTRL-06 keeps separate | |
| Revisit: drive human review from the machine state | Reinstates the concern that made the § 12 field the better source | |

**Should the Machine Support HUMAN_REVIEW_REQUIRED projection (4) also be emitted?**

| Option | Description | Selected |
|--------|-------------|----------|
| Yes — its own key, report explains the difference | The 4-vs-5 discrepancy becomes visible data | ✓ |
| No — the matrix already carries it | A summary-only reader never learns the narrower 4 exists | |
| No key, but a report-level reconciliation note | Exists only in prose; no check keeps it true | |

---

## Claude's Discretion

- Module split — one Phase 19 module, or separate summary-builder and report-generator.
- Exact key names and token vocabularies, within the decided shapes.
- The provenance namespace key name, and the claim-citation token format.
- Schema placement and file names under `schemas/`.
- The narrative source file's format and location.
- The exact ranking inside the BLOCKING_REASON precedence constant.
- Whether the state→list mapping lives in data or in Python source (bears on the discovery-token
  hazard).
- Whether `docs/demo/` carries anything besides the report.

## Deferred Ideas

Nothing strayed outside phase scope. Three options were offered and declined, recorded so they are
not resurrected: a nearest-miss control ranking; a fourth summary list for machine-ready-but-
ineligible controls; closing the two permanently-red tests to reach a literal 0-failed baseline.

One decision is carried forward rather than deferred: Phase 18 owns
`demo_0_component_reuse_matrix.json` and `demo_0_runtime_gap_matrix.json` with their schemas, and
Phase 18's own discussion should start from that.
