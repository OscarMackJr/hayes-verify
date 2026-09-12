# Phase 18: AA4 Reuse & Runtime Gap Classification - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-12
**Phase:** 18-AA4 Reuse & Runtime Gap Classification
**Areas discussed:** Binding § 9's fourteen to artifacts; The reuse yardstick; D8 closure vs § 10
gap status; Non-vacuity checks for REUSE-02/03

**Area selection.** Four gray areas were presented; the developer selected all four.

---

## Binding § 9's fourteen to artifacts

### Q1 — How should the fourteen § 9 concepts be bound to repository artifacts?

| Option | Description | Selected |
|--------|-------------|----------|
| Extend Phase 15's discovery machinery | A new `DECLARED_COMPONENTS`-style table of 14 signatures discovered independently and pinned `==`, reusing Phase 15's status vocabulary. Mechanically re-runnable. Cost: some § 9 concepts have no crisp signature | ✓ |
| Cited mapping table, recorded as a judgement | A written mapping per concept with cited paths, `15-COMPONENT-INVENTORY.md` style, plus a check that every row has a resolvable path. Cost: a mapping nobody can re-run | |
| Hybrid: mechanical where a signature exists, judgement where it doesn't | An explicit `resolution_kind` field per row. Follows the D15-14 / component-16 precedent of labelling a judgement as a judgement | |

**User's choice:** Extend Phase 15's discovery machinery → **D18-01**
**Notes:** The known cost — that diffuse concepts may resolve `signature_ambiguous` — was stated
before the choice and accepted as a visible result rather than a hidden judgement.

### Q2 — Two § 9 concepts land on `aa4_live_runtime.py` and two on `aa4_run_record_sink.py`. How should signatures handle that?

| Option | Description | Selected |
|--------|-------------|----------|
| Anchor each signature to a distinct symbol | Signatures resolve to a symbol, not a file, so two rows sharing a file stay distinguishable. Precedent: D15's component-2 resolution killed a three-way filename collision the same way | ✓ |
| Allow shared carriers, record a `shared_carrier` field | Simpler signatures; overlap visible. Cost: identical evidence tends to produce identical classifications — the collapse D15-14 refused | |
| One artifact, one concept — forbid sharing | Cleanest matrix. Cost: the tree genuinely puts two capabilities in one module, forcing an artificial split | |

**User's choice:** Anchor each signature to a distinct symbol → **D18-02**

### Q3 — What surface do the fourteen signatures search, given § 9 asks about AA4 components specifically?

| Option | Description | Selected |
|--------|-------------|----------|
| Search broadly, label whether the carrier is in the AA4 surface | No concept recorded `absent` on a narrow search (D15-16); an explicit in-AA4-surface field per row. `GitHub read-only client` then resolves to a real path with the field `false`, which is itself the evidence | ✓ |
| AA4 surface only, with an adjacent-carrier note | Keeps the matrix strictly about AA4. Cost: `absent` for a capability that demonstrably exists reads wrong without the near-miss field | |
| Search broadly, no AA4-surface label | Simplest. Cost: the classification would rest on an unstated judgement | |

**User's choice:** Search broadly, label whether the carrier is in the AA4 surface → **D18-03**
**Notes:** Measured during the discussion and presented with the options — the only GitHub-client
code in the tree is three `gh`-CLI shells (`pilots/github_collectors.py:17`,
`evaluator_families/github_branch_policy.py:17`, `evaluator_families/github_security_monitoring.py:17`),
all outside the AA4 surface and the latter two untracked.

### Q4 — § 9 says "At minimum reconcile" the fourteen. Does the matrix carry exactly fourteen rows?

| Option | Description | Selected |
|--------|-------------|----------|
| Exactly fourteen, with the "at minimum" reading written down | The fourteen and no more; the record states that § 9 permits additions this phase declines to make. Same shape as D17-14 narrowing a spec permission and recording it | ✓ |
| Fourteen required rows plus a separate labelled addendum | Nothing hidden, fourteen stay clean. Cost: invites scope drift into an AA4 inventory | |
| Fourteen, with absent concepts still carrying a row | Same as exactly-fourteen, stated explicitly for the genuinely-absent `live evaluator` | |

**User's choice:** Exactly fourteen, with the "at minimum" reading written down → **D18-04**
**Notes:** The third option's substance was recorded as an entailment rather than re-asked —
fourteen rows means the absent `live evaluator` still carries a row, since dropping it would leave
thirteen. Its *classification* remains open for the planner.

---

## The reuse yardstick

### Q1 — What is the reuse target these six states are relative to?

| Option | Description | Selected |
|--------|-------------|----------|
| An external-codebase demo against an unfrozen target | A single `reuse_context` field at the artifact root, pointing at spec § 12's user journey. Consequence: anything hard-bound to the frozen AA4 target is `GENERALIZE` at best | ✓ |
| DEMO-0's own reconciliation tooling | Narrow and immediately checkable. Cost: nearly every AA4 runtime component becomes `NOT_RELEVANT_TO_DEMO` | |
| Two contexts per row | Richer for Phase 19's report. Cost: doubles the surface, and § 9 asks for one value — two invites quoting the favourable one | |

**User's choice:** An external-codebase demo against an unfrozen target → **D18-05**

### Q2 — What does REUSE_AS_IS mean for modules whose value is their design?

| Option | Description | Selected |
|--------|-------------|----------|
| Strict: usable unmodified against a non-AA4 target | Design-valuable modules → `REFERENCE_PATTERN_ONLY`; parameterisable ones → `GENERALIZE`. Matches D17-08's strict reading | ✓ |
| Strict, but artifact-kind-aware | Same test plus a mandatory `artifact_kind` field making the module-versus-schema asymmetry visible | |
| Concept-transfer reading | Would put most of AA4 in the favourable state. Cost: makes `REUSE_AS_IS` and `REFERENCE_PATTERN_ONLY` near-synonyms | |

**User's choice:** Strict: usable unmodified against a non-AA4 target → **D18-06**
**Notes:** `artifact_kind` is therefore offered-and-declined as a *mandate*; CONTEXT.md records it
as available descriptive metadata that must not soften the strict test.

### Q3 — Which state wins when a component is technically reusable but its authority is expired or absent?

| Option | Description | Selected |
|--------|-------------|----------|
| `BLOCKED_PENDING_AUTHORITY` wins, by a pinned derived predicate | Declared precedence order computed from inputs, mutation-tested so no input is inert. Mirrors CTRL-04 / D17-12 "output, never target" | ✓ |
| Two independent axes | Technical state plus a separate `authority_blocker` field. Cost: a reader quoting only the reuse column sees `REUSE_AS_IS` for something nobody may run | |
| Per-row judgement with cited reasoning | Most faithful to messy cases. Cost: no predicate means no mutation test — nothing fails if a later edit softens a row | |

**User's choice:** `BLOCKED_PENDING_AUTHORITY` wins, by a pinned derived predicate → **D18-07**
**Notes:** Live cases named in the question, not hypothetical — `AA4-BLUTO-ONE-RUN-002` expired with
`granted_to` null; reviewer authority is an untracked `.candidate.json`; the launcher/typed-source
recovery contract is not in this tree.

### Q4 — When is a § 9 component SUPERSEDED?

| Option | Description | Selected |
|--------|-------------|----------|
| Only by a `PUBLISHED` later artifact in this tree, cited by path | A `CANDIDATE` can never supersede — REUSE-03 as an enforceable matrix rule, with a natural RED-first observation. Copy-and-scope descendants do not supersede ancestors | ✓ |
| Also by EMS-side authority | Broader. Cost: EMS supersession of Hayes code is a judgement this phase has no authority to make | |
| Only where explicitly retired | Most conservative; likely leaves the state unoccupied, needing the D15-09 empty-partition test | |

**User's choice:** Only by a `PUBLISHED` later artifact in this tree, cited by path → **D18-08**
**Notes:** The D15-09 empty-partition treatment is carried into CONTEXT.md as the fallback if the
partition does end up empty.

---

## D8 closure vs § 10 gap status

Context presented before the questions: a measured three-row table showing that § 10's three gaps
and the D8 record's four gaps are **not the same list** — D8 gap 1 asks about a *dedicated* launcher
where § 10 asks about an *authorization-aware* one; § 10's mixed-typed-source gap has no D8
counterpart; and D8's `sealed_blocked_record_persistence` is `explicitly still open`.

### Q1 — Can a published D8 `closed` disposition carry a § 10 gap to RESOLVED?

| Option | Description | Selected |
|--------|-------------|----------|
| No — D8 dispositions are inputs; status is re-derived from the evidence they cite | The D8 record is a source and its named tests are the evidence, but status is derived against § 10's own wording | ✓ |
| Yes — a published record's `closed` is evidence on its face | Defensible: tracked, schema-pinned, the repository's own finding. Cost: answers § 10 with D8's question | |
| A declared mapping with residual demotion | Mechanical and testable. Cost: presumes the two gap lists are the same list | |

**User's choice:** No — D8 dispositions are inputs → **D18-09**

### Q2 — Where does each gap's definition come from?

| Option | Description | Selected |
|--------|-------------|----------|
| § 10's own three phrases, expanded into explicit criteria in this phase | Spec is normative; D8 and `handoff.md` become `named_in` citations only, mirroring D17-14. Forces the "representation" vs "support" reconciliation to be written down | ✓ |
| The D8 record's four-gap decomposition supplies the criteria | Tracked, schema-pinned, carries enforcing evidence. Cost: a hole exactly where the question is hardest (no mixed-typed-source counterpart) | |
| `handoff.md:24`'s three items | Closest to "previously identified". Cost: self-labelled non-authority, untracked, and again not § 10's three | |

**User's choice:** § 10's own three phrases → **D18-10**

### Q3 — How is the criteria expansion protected from being tuned toward a favourable status?

| Option | Description | Selected |
|--------|-------------|----------|
| Pre-register the criteria in their own commit, pin them, then derive and mutation-test | Criteria committed by a task that derives no status; status task may not edit them; mutation test proves each criterion is load-bearing. Tuning becomes visible in the diff | ✓ |
| Derive together, prove with a mutation test | Fewer tasks; still catches decorative criteria. Cost: nothing separates writing a criterion from knowing its answer | |
| Criteria ruled at a blocking human checkpoint before status derivation | Valid per CLAUDE.md and never auto-approvable. Cost: a blocking gate mid-phase for what evidence can discipline | |

**User's choice:** Pre-register, pin, then derive and mutation-test → **D18-11**

### Q4 — What status does an unperformed human ruling produce for § 10 gap 3?

| Option | Description | Selected |
|--------|-------------|----------|
| `PARTIALLY_RESOLVED`, with the unperformed ruling as a mandatory first-class field | States the split as the D8 record states it: capability shipped and proved, scope unruled. Row names D4-15, its record, and that only a developer can give it | ✓ |
| `UNRESOLVED` | Most conservative. Cost: discards the proved capability half and the D8 record's careful split | |
| A fifth state for governance-blocked | Honest about the blocker's shape. Cost: extends a closed normative vocabulary, needing the D15-11 treatment | |

**User's choice:** `PARTIALLY_RESOLVED` with the unperformed ruling as a mandatory field → **D18-12**
**Notes:** CONTEXT.md records the binding constraint in both CLAUDE.md directions — no agent rules
on D4-15, no ruling that was not given is recorded, and no genuinely-given ruling is re-opened. It
also records that the *value* is still derived by D18-11's criteria; D18-12 fixes the answer's shape.

---

## Non-vacuity checks for REUSE-02/03

Context presented before the questions: the September roadmap is untracked (`CANDIDATE`), **and so
is the governing spec itself**, and so is `handoff.md`. Only the D8 record and its schema are
tracked — so a blanket "all cited paths must be `PUBLISHED`" would refuse the spec that supplies the
criteria.

### Q1 — What shape is REUSE-02's anti-roadmap check?

| Option | Description | Selected |
|--------|-------------|----------|
| Role-typed citations: `evidence` allowlisted to `PUBLISHED`, `criteria_source` and `named_in` exempt | Structural rather than string-matching; survives a rename. RED observation: point an evidence field at the roadmap and watch it refuse | ✓ |
| Explicit denylist on the roadmap | Legible and pinned to the named adversary. Cost: breaks silently on a rename; says nothing about other non-normative sources | |
| Both, with a RED observation each | Strongest coverage. Cost: two checks where one may do; the denylist arm never fires against live data | |

**User's choice:** Role-typed citations → **D18-13**

### Q2 — Does the PUBLISHED-evidence allowlist apply to the reuse matrix too?

| Option | Description | Selected |
|--------|-------------|----------|
| Gap status only; reuse rows cite classified paths of any state | Candidates stay visible and labelled — the only way a check can prove none was treated as published authority. A `CANDIDATE` carrier feeds D18-07's predicate | ✓ |
| Both matrices require `PUBLISHED` evidence | Uniform, one check. Cost: hides the candidates REUSE-03 exists to surface | |
| Neither — role-typing alone carries it | Simplest schema. Cost: nothing structural stops a roadmap citation from sitting in an evidence field | |

**User's choice:** Gap status only → **D18-14**

### Q3 — What is REUSE-03's test surface and adversary?

| Option | Description | Selected |
|--------|-------------|----------|
| Discover the candidate surface mechanically, pin it `==`, drift both ways | Fails when a candidate appears *or* disappears. Real adversary per D15-10: the in-tree `ems_aa4_release_approver_authority_1.0.0.candidate.json` | ✓ |
| Declared list of known candidates | Simple and legible. Cost: a later candidate is invisible — the gate silently narrows | |
| Assert the property, don't enumerate the surface | Directly tests what REUSE-03 forbids. Cost: passes vacuously if no row cites a candidate | |

**User's choice:** Discover mechanically, pin `==`, drift both ways → **D18-15**

### Q4 — How are the two roadmap-named AA4 candidate contracts absent from this tree handled?

| Option | Description | Selected |
|--------|-------------|----------|
| Recorded as `UNRESOLVED`, named but never fetched | Named in the candidate surface per D15-11, with a `named_in` citation and an explicit record of non-fetching. Their absence is evidence bearing on § 10 gaps 1 and 2 | ✓ |
| Omit them | Keeps the surface to what is measurable here. Cost: the two artifacts most directly about gaps 1 and 2 vanish with no trace | |
| Fetch them read-only via spec § 3's GitHub option | § 3 permits it. Cost: conflicts with D17-16's no-network allowlist, TGT-01's no-contact check, and CLAUDE.md § Scope | |

**User's choice:** Recorded as `UNRESOLVED`, named but never fetched → **D18-16**

---

## Claude's Discretion

Not put to the developer; recorded in CONTEXT.md so they are not silently decided:

- Module split — one `demo0_*` module producing both matrices, or two.
- Exact field names and tokens in both artifacts, within the locked vocabularies and predicates.
- Schema placement and file names under `schemas/`, following the `demo0_authority_record` precedent.
- Whether `artifact_kind` is carried as descriptive metadata (declined as a mandate at Q2 of the
  yardstick area).
- Where the three reconciliations are recorded (artifact, phase document, or both) — *that* they are
  recorded is not discretionary.
- Full-suite run budget, carried forward from Phases 15–17 (8.5–30 min measured; concurrent pytest
  unsafe; always run every `tests/test_demo0_*.py` after adding a module).

## Deferred Ideas

- Implementing a correction for any of the three runtime gaps (spec § 10).
- Performing D4-15's scope judgement — a developer ruling, not an agent's.
- Publishing the two AA4 recovery candidate contracts or the in-tree reviewer-authority candidate.
- Fetching the absent candidates over the network (offered and declined at Q4 of the checks area).
- A mandatory `artifact_kind` field on reuse rows (offered and declined at Q2 of the yardstick area).
- A fifth runtime-gap state for governance-blocked (offered and declined at Q4 of the D8 area).
- An addendum of AA4 artifacts beyond § 9's fourteen (offered and declined at Q4 of the binding area).
- Extracting a shared hardened git-reader core — carried forward unchanged from 15-CONTEXT.

## Areas not raised

Offered at the closing check and declined in favour of proceeding to context: the module/artifact
split and the Phase 15 discovery-token perturbation hazard; the schema-and-negative-control shape
for the two new matrices; what Phase 19's report §§ 10–11 and the summary keys
`reusable_aa4_components` / `runtime_gaps_to_close` need from these artifacts; and the full-suite
run budget. All four are recorded in CONTEXT.md under Claude's Discretion or Integration Points.
