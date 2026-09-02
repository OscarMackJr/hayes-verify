# Phase 9: Coverage Matrix & Portfolio Certification Gate - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-02
**Phase:** 9-coverage-matrix-portfolio-certification-gate
**Areas discussed:** Matrix shape & the fusion boundary, The no-PASS prohibition (executable),
Fail-closed with a permanently-blocked stream, The certification record & the ruling checkpoint

**Area selection:** all four offered gray areas were selected.

---

## Matrix shape & the fusion boundary

### Q1 — What does a per-stream coverage cell measure? (CERT-01 never defines coverage of what)

| Option | Description | Selected |
|--------|-------------|----------|
| Envelope dimensions the layer already reads (Recommended) | Cells derived from the shipped envelope: identity (5 kinds × 3 presence states), citations resolved vs pinned, recorded-state entries, anchor status, read_state. Nothing recomputed; keeps D7-11 and D7-12/13 intact | ✓ |
| Coverage of each stream's own governance content | CPP3's 22 controls, RB6G18's certification chain, AA4's D8 gap dispositions. Rejected as result adjudication | |
| v2.0 requirement coverage per stream | ADAPT/IDENT/REF mapped to per-stream evidence. Rejected as coverage of this milestone's own work, duplicating REQUIREMENTS.md traceability | |

**User's choice:** Envelope dimensions the layer already reads → **D9-01**

### Q2 — What structurally prevents the aggregate from being the fusion IDENT-02 forbids?

| Option | Description | Selected |
|--------|-------------|----------|
| Stream-indexed cells + a matrix-layer provenance gate (Recommended) | Cells keyed by stream_id carrying declared_by; a gate asserts no cell derives from more than one stream and vocabularies stay disjoint. D8-06 + D8-08 re-applied one layer up | ✓ |
| No persisted aggregate — render from the 3-tuple at report time | Fusion impossible by construction, but CERT-01 asks the matrix to *report*, and a report with no persisted shape gives Phase 9's gates nothing to assert over (D7-15's objection) | |
| Schema-enforced: the matrix schema forbids a cross-stream cell | A schema constrains shape, not derivation — averaged per-stream cells would validate cleanly, the AVERAGED verb D8-08 needed an AST gate for | |

**User's choice:** Stream-indexed cells + a matrix-layer provenance gate → **D9-02**

### Q3 — May the matrix carry any portfolio-level row or column?

| Option | Description | Selected |
|--------|-------------|----------|
| No summary row — per-stream only (Recommended) | Criterion 1 becomes trivially checkable; any set-level statement lives only in CERT-02's gate object, reinforcing the separation CERT-02 demands | ✓ |
| A counts-only summary, gated to integers and stream-id lists | A count is a fact not a verdict, but needs its own policing gate and "2 of 3 RESOLVED" reads like a score | |
| A summary that names the gate outcome too | Merges CERT-01's reporting surface with CERT-02's deciding surface — rejected on its face | |

**User's choice:** No summary row → **D9-03**

### Q4 — What form does the matrix ship as?

| Option | Description | Selected |
|--------|-------------|----------|
| Pure module + its own JSON Schema (Recommended) | Closure exactly `{__future__, typing}` under `assert_pure`; takes three envelopes as plain arguments; `schemas/portfolio_coverage_matrix.schema.json` with `additionalProperties: false`. D7-09/D8-13's shape | ✓ |
| Extend the existing envelope schema instead | A `coverage` block and a 1.2.0 bump. Rejected: makes the derived and the transcribed indistinguishable (the D-11 conflation class) | |
| A written governance document only | Cannot be gated for provenance or fusion; criterion 1 would rest on prose | |

**User's choice:** Pure module + its own JSON Schema → **D9-04**

**Notes:** User moved to the next area after four questions.

---

## The no-PASS prohibition, executable

### Q1 — How is "the matrix asserts no portfolio-level PASS" made executable?

| Option | Description | Selected |
|--------|-------------|----------|
| Positive vocabulary pin + absence gate with a non-vacuity control (Recommended) | Two legs failing differently: enum sets asserted by `==` never containment; plus a token/AST sweep with a mandatory non-vacuity control (07-10's shape) | ✓ |
| Schema enum pin alone | Constrains only what validates — says nothing about a verdict computed on a path that never reaches the validator, which is how CR-04 went unenforced | |
| Absence gate alone | An absence says nothing about what the matrix *does* emit; a boolean `complete: true` would pass a vocabulary sweep untouched | |

**User's choice:** Positive vocabulary pin + absence gate with a non-vacuity control → **D9-05**

### Q2 — What outcome values may the certification gate hold?

| Option | Description | Selected |
|--------|-------------|----------|
| Refusal-only vocabulary — no affirmative value exists (Recommended) | `{BLOCKED, RECOMMENDATION_PREPARED}`. Makes criterion 4 structural: no affirmative verdict value exists for the layer to write | ✓ |
| PASS-capable, but only emittable with a non-null human ruling field | That object is a PASS-capable aggregation — D4-15's exact subject, terminally declined at GATE-02 on 2026-08-31 | |
| Three-valued: BLOCKED / INCOMPLETE / READY_FOR_RULING | A third state needing its own driving test, whose READY_FOR_RULING is unreachable while AA4 is blocked | |

**User's choice:** Refusal-only vocabulary → **D9-06**

### Q3 — What surface does the no-verdict sweep cover, given RB6G18's record legitimately says `result: PASS`?

| Option | Description | Selected |
|--------|-------------|----------|
| Code, schema, and matrix keys/labels — never transcribed values (Recommended) | Transcribed values are already protected: stream-indexed with declared_by, provenance-bound, byte-comparable by IDENT-01's independent re-read | ✓ |
| Sweep values too, with a measured exemption map pinned by equality | 08-05's `_ARITHMETIC_EXEMPTIONS` discipline. Strictly stronger but needs re-measuring whenever a stream's transcribed surface changes | |
| Sweep everything; no exemptions | Fires on correct behaviour; the only ways to green it edit what the record says (D7-11's violation) | |

**User's choice:** Code, schema, and matrix keys/labels → **D9-07**

### Q4 — What shape does the absence gate's non-vacuity offender take?

| Option | Description | Selected |
|--------|-------------|----------|
| In-test synthetic offender from fragments assembled at call time (Recommended) | T-7-18's shipped answer to the gate-sweeps-its-own-file problem; 07-10 carries the same control over five assembled markers. No filesystem, no basetemp exposure | ✓ |
| A scratch copy of the module under tmp_path with a verdict injected | `pyproject.toml` pins `--basetemp=.pytest-temp`; two pytest runs delete each other's live tmp_path | |
| Neutralise-and-restore against the real module in place | Mutates a tracked path in a worktree carrying 7 modified / 248 untracked Wave 2D paths (T-1-11) — the reason D8-07 moved away from it | |

**User's choice:** In-test synthetic offender from assembled fragments → **D9-08**

**Notes:** User moved to the next area after four questions.

---

## Fail-closed with a permanently-blocked stream

### Q1 — AA4 is BLOCKED forever, so the gate's non-blocked arm is fixture-only. How is that handled?

| Option | Description | Selected |
|--------|-------------|----------|
| Accept and disclose in writing, with a turns-red-on-change control (Recommended) | Written ruling in the module docstring + a non-vacuity test + a test asserting AA4 is BLOCKED today, so the gate turns red the day that changes. 08-06's shipped and verified shape | ✓ |
| Redefine the gate's blocked condition so it can pass | Fail closed only on unreadable, making the non-blocked arm live. But CERT-02 says "incomplete, unreadable, **or blocked**" — this narrows the requirement rather than implementing it | |
| Both conditions, reported separately, both failing closed | Preserves CERT-02's full text; noted as composing with option 1 rather than replacing it (and partly realised by D9-10) | |

**User's choice:** Accept and disclose, with a turns-red-on-change control → **D9-09**

### Q2 — Does the gate distinguish which of CERT-02's three refusal conditions fired?

| Option | Description | Selected |
|--------|-------------|----------|
| One reason code per condition, each with a dedicated driving test (Recommended) | AA4 blocked by its own record is a different fact from AA4 unreadable (D7-08). Verification reads CERT-02 clause by clause, as it did ROADMAP criterion 2's three verbs under D8-08 | ✓ |
| One refusal code, with a detail field naming the offending streams | The three conditions would differ only by a payload value (the D-11 conflation class); a "the gate refused" test passes identically whichever fired | |
| No differentiation — refused is refused | Discards the distinction CERT-02's own wording draws; leaves the certification record thin | |

**User's choice:** One reason code per condition → **D9-10**

### Q3 — What makes the gate executably distinct from every stream's own gate?

| Option | Description | Selected |
|--------|-------------|----------|
| Own module + own reason namespace + a bidirectional disjointness test (Recommended) | `test_the_reason_vocabularies_do_not_overlap_across_streams` extended to a fourth vocabulary — the mechanism proving distinctness is one the layer already runs | ✓ |
| Distinct by consuming only envelopes, never the object store | Proves the gate is *downstream* of the stream gates, not that its vocabulary is separate from theirs | |
| Distinct by a separate schema and separate artifact | Two schemas can carry the same enum values; nothing stops a certification outcome spelled `RESOLVED` | |

**User's choice:** Own module + own namespace + bidirectional disjointness → **D9-11**

### Q4 — What prefix do the certification codes carry, and does the `PORT_` coverage analyser reach them?

| Option | Description | Selected |
|--------|-------------|----------|
| Non-`PORT_` prefix, with Phase 9's own coverage assertion (Recommended) | Follows `stream_identity_authority`'s shipped precedent verbatim; Phase 9 owns a coverage assertion over its own namespace, parameterising or copy-and-scoping per 06-CONTEXT | ✓ |
| `PORT_CERT_` — join the existing analyser and namespace gates | Free enforcement, but widens a Phase 7 gate to cover a non-adapter module that emits no envelope — what `stream_identity_authority` deliberately stayed out of | |
| Reuse the three D7-07 stream namespaces | Putting a portfolio judgement in a stream's namespace is the authority substitution IDENT-03 exists to refuse | |

**User's choice:** Non-`PORT_` prefix with Phase 9's own coverage assertion → **D9-12**

**Notes:** User moved to the next area after four questions.

---

## The certification record & the ruling checkpoint

### Q1 — What is the `RULING NOT PERFORMED` record, concretely?

| Option | Description | Selected |
|--------|-------------|----------|
| v1.0's shipped form, copied and scoped to Phase 9 (Recommended) | Markdown record with the literal marker under its own heading, policed by the four-state gate copied from `test_d8_closure_checkpoint_d4_15.py` (verbatim / NOT PERFORMED / PARTIAL / DEFECT), continuous under D3-29 | ✓ |
| A JSON certification record with a `ruling` field | Criterion 3 names the *form* specifically, not just the words | |
| Both — prose record plus a machine mirror | A second home for the same governance fact, needing a divergence gate that passes when both are wrong | |

**User's choice:** v1.0's shipped form, copied and scoped → **D9-13**

### Q2 — Does Phase 9 present an actual blocking human checkpoint?

| Option | Description | Selected |
|--------|-------------|----------|
| Present it — blocking `checkpoint:human-verify` with a prepared, non-binding recommendation (Recommended) | `gate="blocking"`, `autonomous: false`, in 06-SIGNOFF-RECOMMENDATION.md's form; response recorded verbatim, nothing inferred. Presenting it *is* CERT-03 | ✓ |
| Ship `RULING NOT PERFORMED` from the start, no checkpoint task | Decides on the developer's behalf that the question is not worth asking; the record shows this developer wants these presented | |
| Present it only if the gate does not refuse | The gate always refuses while AA4 is blocked, so "conditional" resolves to "never" — a checkpoint that structurally cannot fire | |

**User's choice:** Present it, as a blocking checkpoint → **D9-14**

### Q3 — What proves "a test proves the layer cannot write a ruling"?

| Option | Description | Selected |
|--------|-------------|----------|
| Three legs — capability, anti-fabrication sweep, four-state record gate (Recommended) | Capability catches a widened capability at review time; anti-fabrication catches an authored ruling; the four-state gate catches a record in neither permissible state | ✓ |
| Capability leg alone | Says nothing about the *record* — a fabricated ruling in a SUMMARY needs no write capability at all, which is how Phase 1's checkpoint was defeated | |
| The four-state record gate alone | Validates the record's state, not its authorship; has no view on whether the layer's code could write one | |

**User's choice:** Three legs → **D9-15**

### Q4 — How does Phase 9's checkpoint relate to the three terminally-declined judgements?

| Option | Description | Selected |
|--------|-------------|----------|
| One new, strictly-scoped question; the three stay closed and are named as closed (Recommended) | The recommendation names D4-15/D5-13/D7-02 as terminally declined and records why D4-15 does not recur (D9-06 makes the gate refusal-only, so no PASS-capable aggregation is built) | ✓ |
| Re-present D4-15 as newly relevant | Re-presenting a declined question is re-opening it whatever the framing; the declining is itself a governance record (CLAUDE.md § Never re-open a genuinely-performed checkpoint) | |
| Mention none of them | Silence invites a future agent to re-raise the aggregation question | |

**User's choice:** One new, strictly-scoped question → **D9-16**

**Notes:** After the fourth area the user selected "I'm ready for context" rather than exploring
further gray areas.

---

## Claude's Discretion

The user selected the recommended option in all sixteen questions. No decision was delegated to
Claude's judgement. Downstream agents retain normal implementation latitude on module and file names,
the matrix key structure, the exact spelling of the two outcome enum members and the three refusal
codes, test function names, and plan/wave decomposition.

Three questions were raised during discussion and deliberately left as planner-level calls rather
than decided here — recorded in CONTEXT.md `<specifics>`:

1. What "incomplete" means precisely, given D7-12/D7-13 forbids judging a stream's own record.
2. Whether the certification gate raises or classifies under D-05 for a malformed envelope.
3. Whether the matrix pins envelope `schema_version` `1.1.0` and fails closed on drift (carried
   forward unresolved from 08-CONTEXT).

## Deferred Ideas

- Phase 7's three post-review Warnings (`07-VERIFICATION.md:160-164`) — still Phase 7 debt.
- 08-REVIEW.md's four Info-level findings (IN-01..04).
- D7-02's local anchor tags — presented 2026-09-02 and declined; terminal, not re-opened.
- D4-15 and D5-13 — presented at GATE-02 2026-08-31 and declined; terminal, named as closed only.
- A counts-only summary row on the matrix — considered under D9-03, rejected, kept as a shape a
  future consumer could revisit with its own policing gate.
- Sweeping transcribed values with a measured exemption map — considered under D9-07, rejected as
  higher-maintenance; necessary only if cells ever stop being provenance-bound.
- The milestone-level discharge of anchors PORT-01..04 — belongs to `/gsd:complete-milestone`.
- D9-01..03, the one-run request package — still deferred behind v2.0.
