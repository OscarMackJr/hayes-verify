# Phase 16: Control Support Matrix - Context

**Gathered:** 2026-09-11
**Status:** Ready for planning

<domain>
## Phase Boundary

`generated/demo/demo_0_control_support_matrix.json`: exactly one row per current EMS control (80),
each carrying all nineteen spec § 5 fields, classified against the nine-state § 6 machine-support
vocabulary, with `demo_eligible` **derived** from the ten § 7 conditions — an output, never a target.
The published/candidate Hayes split is reconciled in both directions (eligibility decided against
published authority only; the candidate delta measured and separately labelled), and the seven § 12
concepts are carried as distinct fields.

Requirements: CTRL-01..CTRL-06. Consumes Phase 15's `generated/demo/demo_0_authority_record.json`
(population gate result, classified source ledger, component inventory).

**Not this phase.** No CLI reconciliation (Phase 17), no external target class defined (Phase 17,
TGT-01), no AA4 reuse classification (Phase 18), no `demo_0_summary.json`, report, or terminal-state
recording (Phase 19). Nothing is published, committed to `registry/`, or changed in `../ems`.

**Expected outcome, stated so it is not mistaken for a target.** Under the decisions below, the
published-authority classification very likely yields `demo_eligible_count = 0` and
`machine_ready_count = 0` (the evaluator code is untracked; all 80 catalog rows are `PROVISIONAL`;
no target class exists). That is a legitimate DEMO-0 result per spec § 7 ("the actual supported
count is a DEMO-0 result") and § 17. It must be **computed by the tooling**, never asserted, and no
decision here may be tuned to move it.

</domain>

<decisions>
## Implementation Decisions

### Published evaluator surface (§ 7 conditions 4 and 5; CTRL-05)

- **D16-01: A row passes #4/#5 only when the registry row AND the code it resolves to are both
  `PUBLISHED`.** A committed `wave2d_evaluator_registry_v1_5.json` row with `supported: true` is
  necessary, not sufficient: the evaluator/collector code must also be tracked.
  `src/hayes_verify/evaluator_registry.py` and `src/hayes_verify/evaluator_families/` are untracked
  on this branch (component inventory rows 4 and 5; PROJECT.md amendment 2026-09-11), so #5 is
  expected to fail on every row against published authority.
  **Why:** D15-06 makes `PUBLISHED` a git fact; admitting a committed row whose executing code is
  candidate would treat candidate code as published by proxy — the inversion AUTH-02 forbids.
  — **Reversibility:** costly — it sets the published-authority predicate every downstream count
  (Phase 19 summary, report) is derived from.

- **D16-02: `v1_5`'s rows govern; its header/row contradiction is a computed, blocking finding.**
  `implementation_state_counts.IMPLEMENTED` is `3` but 24 rows are `IMPLEMENTED` with
  `supported: true`. The tooling computes the header-vs-rows comparison and emits it; any row whose
  support rests on the contradicted count carries it in `blocking_reason`. Same
  fail-closed-on-self-inconsistency shape as D15-17's corroborator arm. Also record `v1_5`'s
  self-declared `status: "CANDIDATE_FROZEN"` as its content-declared status (D15-06 two-field rule).

- **D16-03: CTRL-05's "tracked rules files" are recorded as a measured absence.** On
  `planning/aa4-d8-milestone` there are **zero** tracked `registry/*_rules*.json` files — all 11
  are untracked. The matrix records the published rules-file set as empty, **derived from
  `git ls-files` at run time, not asserted**; every rule-dependent field resolves to "no published
  source". The rules files go into the candidate delta. REQUIREMENTS.md CTRL-05 is not amended.

- **D16-04: The candidate delta is a full shadow classification.** The same classifier runs a second
  time with candidate sources admitted (`v1_8`, `v1_8_draft`, the untracked `registry/` files,
  untracked evaluator code, untracked tests), producing a separately labelled `candidate_*` block per
  row — state, eligibility, `blocking_reason`, condition map — plus per-field diffs against the
  published classification. One code path, one flag. **A named test proves no `candidate_*` value
  feeds `demo_eligible`, `machine_support_state`, or any published-side count**, observed RED first.
  Publishing the delta is out of scope; measuring it is the deliverable.

### EMS-side identity and classification (§ 7 conditions 1–3; deferred from D15-06)

- **D16-05: `classification_status: PROVISIONAL` fails condition #2, not #1.** Identity (#1) is
  control ID + name, already gated by the Phase 15 population gate and corroborated by
  `wave2d/scope.json` at published blobs. In `control_catalog.yaml`, `PROVISIONAL` qualifies the
  **scope classification** ("Wave 2A seed classification: ORGANIZATION-scoped…"), which feeds
  applicability — so #2 is not demonstrated on any row while the catalog is `PROVISIONAL`, with a
  reason naming the field and source. This settles the question D15-06 deferred.

- **D16-06: Disagreement between the two published EMS sources on scope / `evidence_authority`
  fails condition #3 for that row.** Both `control_catalog.yaml` (`PROVISIONAL`, real names) and
  `control_scope_registry.yaml` (`APPROVED`, placeholder names) are read. Where they agree, both are
  cited in `evidence_authority_source`; where they disagree, #3 is `FAILED` with a `blocking_reason`
  naming both paths and both values. No silent pick — the same rule as D15-05/D15-17.
  **Measured at the pin: 14 of 80 controls disagree** (on scope and on `evidence_authority`, the same
  14).

- **D16-07: A per-row control-name mismatch between `control_catalog.yaml` and
  `wave2d/scope.json` fails condition #1 for that row.** This takes up the name comparison Phase 15
  deferred. **Measured at the pin: 0 mismatches** — so the live data never exercises the arm, and the
  planner must prove it fires by mutation (a renamed control in a mutated catalog kills #1), per
  D15-08's mutation-kill discipline. A green run over real data is not evidence the arm works.

### Conditions with no target (§ 7 conditions 2, 6, 7–10)

- **D16-08: The ten § 7 conditions are an explicit ten-key map per row, tri-state.** Each row
  carries an `eligibility_conditions` object with exactly ten keys, each
  `DEMONSTRATED` / `NOT_DEMONSTRATED` / `FAILED` plus cited evidence (path, test name, or measured
  value). `demo_eligible` is computed as "all ten `DEMONSTRATED`" — this is what makes CTRL-04's
  "derived from the rows" checkable. `NOT_DEMONSTRATED` (cannot be shown with current published
  evidence) and `FAILED` (evidence shows it false) never collapse.
  **This is a field added beyond § 5's nineteen and must be written down as a recorded addition**,
  citing D15-11 as precedent. — **Reversibility:** costly — the row shape is consumed by Phase 19's
  summary and report and by the schema's negative controls.

- **D16-09: #6 (technology supported for the demo target class) is `NOT_DEMONSTRATED` on every row,
  with a fixed reason naming the undefined target class.** Phase 17 writes target criteria only; no
  class exists. No class is assumed (spec § 17: do not fabricate missing information to avoid
  `BLOCKED`). `supported_technologies` is still populated from published sources where they exist.

- **D16-10: The AA3 archive applicability authority is cited, and its semantic fit is part of #2's
  evidence.** `applicability_authority_source` =
  `../ems registry/archive_assessment_applicability_authority.json`
  (`EMS-AA3-ARCHIVE-APPLICABILITY-AUTHORITY-1.0.0`). #2's cited evidence also states that its
  semantics are `CURRENT_POLICY_AGAINST_HISTORICAL_SNAPSHOT` (archive-scoped) and that it requires a
  target classification whose unknown state resolves to `APPLICABILITY_UNRESOLVED`. #2 is
  `NOT_DEMONSTRATED` with both reasons (this and D16-05). Nothing is invented.

- **D16-11: #7–#10 are `DEMONSTRATED` only by a named, committed test.** Fails-closed on missing
  evidence, provenance retained, unsupported never converted to PASS, explainable to a reviewer — each
  requires a **tracked** test exercising that evaluator's behaviour, cited by name. Otherwise
  `NOT_DEMONSTRATED`. Agent code inspection does not count (it is prose asserting a control — the
  CLAUDE.md rule applied at row level). Untracked tests count only in the D16-04 shadow
  classification.

### State and reason precedence (§ 6, § 12; CTRL-02, CTRL-03, CTRL-06)

- **D16-12: `machine_support_state` is chosen by one pinned, ordered precedence constant, most
  fundamental gap first:** `AUTHORITY_GAP` → `UNSUPPORTED` → `EVALUATOR_GAP` → `COLLECTOR_GAP` →
  `RUNTIME_ROUTE_GAP` → `DETECTOR_QUALITY_GAP` → `HUMAN_REVIEW_REQUIRED` → `PARTIAL` →
  `MACHINE_READY`. First matching state wins; every gap stays visible in the D16-08 condition map.
  Mirrors the population gate's single ordered refusal-code constant; a test pins the tuple's exact
  value. The registry's self-declared `implementation_state` is evidence feeding the predicates, never
  a seed for the state.

- **D16-13: `MACHINE_READY` is defined by the machine-side subset of § 7.** A row is `MACHINE_READY`
  iff conditions #3 (evidence defined), #4 (route), #5 (evaluator), #7 (fail-closed), #8
  (provenance), and #9 (no unsupported→PASS) are all `DEMONSTRATED`. So
  `machine_ready_count ≥ demo_eligible_count` and they are distinct numbers, as § 13's summary
  expects. CTRL-03 inversion test: an unsupported evaluator can never reach `MACHINE_READY` — observed
  RED first. — **Reversibility:** costly — `machine_ready_count` in Phase 19's summary is defined
  by it.

- **D16-14: `HUMAN_REVIEW_REQUIRED` is kept, and defined narrowly as a Machine Support value:** "the
  machine cannot decide this control; decision capability rests with a human." Human Review is a
  separate § 12 field (requirement/status; never performed in DEMO-0). The CTRL-06 check asserts the
  seven concept vocabularies are disjoint and records this single shared token as a **documented,
  test-pinned exception** — so the overlap is a recorded decision, not an unnoticed collision.

- **D16-15: The seven § 12 concepts are seven fields with closed, pairwise-disjoint vocabularies.**
  Applicability, Machine Support (= `machine_support_state`), Evidence Sufficiency, Machine Result,
  Human Review, Final Acceptance, Evidence Promotion. The three run-dependent ones carry an explicit
  `NOT_PRODUCED` / `NOT_PERFORMED`-class value naming "DEMO-0 executes no run" — never `null`, never
  absent. **One named check proves the seven vocabularies are pairwise disjoint and that no field
  accepts another's values**; the same check discharges CTRL-02 (no machine-support value can appear
  in a result-shaped field). — **Reversibility:** costly — it fixes the schema vocabularies Phase 19
  and any DEMO-1 consumer read.

### Claude's Discretion

- **`blocking_reason` rendering.** Lists every condition that is not `DEMONSTRATED`, in condition
  order (#1..#10), rendered deterministically from the D16-08 map (no set/dict iteration order), each
  naming its cited path or value. Satisfies CTRL-03's "names which condition failed"; the full detail
  lives in the map.
- **Exact vocabulary tokens** for the non-Machine-Support § 12 fields and for the
  `NOT_PRODUCED`/`NOT_PERFORMED` values, within D16-15's disjointness constraint.
- **Schema placement** — whether the matrix gets its own `schemas/demo0_*.schema.json` following
  the `demo0_authority_record.schema.json` precedent (negative control per structural constraint),
  and how the candidate block nests.
- **Full-suite run budget** — carried from Phase 15: suite runtime measured 8.5–30 min in this tree,
  concurrent pytest unsafe (fixed `--basetemp`), so any full run must be explicitly budgeted in the
  plan; prefer per-file runs.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Normative — the governing specification

- `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` (repository root)
  — `EMS-HAYES-DEMO-0-SPEC-1.0.0`. Phase 16 rests on § 5 (the nineteen row fields), § 6 (the
  nine-state vocabulary, "SHALL NOT be emitted as EMS control assessment results"), § 7 (the ten
  eligibility conditions; "Do not select a target number"; smaller defensible profile preferred),
  § 12 (the seven concepts, "never collapsed into a single status"), § 13 (the matrix's seven
  validation assertions), § 14 (required tests), § 15 (prohibited actions), § 17 (do not fabricate
  to avoid `BLOCKED`).
- `.planning/REQUIREMENTS.md` — CTRL-01..CTRL-06 in full, and the Out of Scope list (notably:
  publishing the untracked Hayes candidate set is not a DEMO-0 deliverable).

### Planning — this milestone

- `.planning/ROADMAP.md` § "Phase 16: Control Support Matrix" — the five success criteria this phase
  is graded against.
- `.planning/PROJECT.md` — the two 2026-09-11 amendments: `v1_8` is untracked on this branch; and
  `evaluator_registry.py` / `evaluator_families/` are untracked (the basis of D16-01).
- `.planning/phases/15-authority-resolution-discovery/15-CONTEXT.md` — D15-01..D15-19, especially
  D15-02 (per-row blocking), D15-05 (primary + corroborator), D15-06 (git fact vs content-declared
  status — its deferral is closed by D16-05), D15-08 (mutation kill), D15-11 (`UNRESOLVED`, and the
  recorded-addition precedent D16-08 cites).
- `.planning/phases/15-authority-resolution-discovery/15-AUTHORITY-DECISIONS.md` — the classifier
  decision record the matrix's source classification must agree with.
- `.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md` — components 4
  and 5 (evaluator registry, evaluator families: found on disk, not committed).

### Explicitly non-normative — must never be cited as evidence

- `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` — planning context
  only, non-normative by its own Part 04.

### Project constraints — binding on every task

- `CLAUDE.md` — interpreter binding (`./.venv/Scripts/python.exe`, T-1-28), protected worktree
  (no `clean`/`reset`/`stash`/`checkout --`, lint only edited files, T-1-11), every `mitigate`
  threat row names an executable check, human-checkpoint rules.

### Phase 15 outputs this phase consumes

- `generated/demo/demo_0_authority_record.json` — population gate result, the 11-entry classified
  source ledger, the 17-component inventory. The matrix reads it; it does not re-derive authority.
- `schemas/demo0_authority_record.schema.json` — the schema-with-negative-controls precedent.
- `src/hayes_verify/demo0_source_classifier.py`, `demo0_population_gate.py`, `demo0_git_reader.py`,
  `demo0_component_discovery.py`, `demo0_authority_record.py` — the modules the matrix builds on.

### Hayes-side sources (this repository)

- `registry/wave2d_evaluator_registry_v1_5.json` — **tracked**; the published registry. Row keys:
  `control_id`, `control_name`, `family`, `implementation_state`, `supported`, `decision_source`,
  `decision_owner`, `decision_rationale`, `priority2_expansion_state`, `verification_batch_id`. **No
  `collector`, `evaluator`, or version fields** — those § 5 fields have no published source.
- `registry/wave2d_evaluator_registry_v1_8.json`, `…_v1_8_draft.json`, and the other untracked
  `registry/` files — candidate set for D16-04's shadow classification.
- `src/hayes_verify/evaluator_registry.py`, `src/hayes_verify/evaluator_families/` — untracked;
  candidate-only code.

### EMS-side sources (`../ems` @ `62a8955dc28d9458cd1167fad314926e057c31fc`, blobs only)

- `registry/control_catalog.yaml` — population primary; real names; all 80 `PROVISIONAL` (D16-05).
- `registry/wave2d/scope.json` — corroborator; `controls[].control_name` is the D16-07 comparand.
- `registry/control_scope_registry.yaml` — all 80 `APPROVED`, placeholder names; scope /
  `evidence_authority` comparand for D16-06.
- `registry/archive_assessment_applicability_authority.json` — the only published applicability
  authority; D16-10.

</canonical_refs>

<code_context>
## Existing Code Insights

### Measurements taken during this discussion (2026-09-11) — use these, do not re-derive blindly

| Fact | Value |
|---|---|
| `v1_5` `status` (content-declared) | `CANDIDATE_FROZEN` |
| `v1_5` header `implementation_state_counts.IMPLEMENTED` | 3 |
| `v1_5` rows `IMPLEMENTED` and `supported: true` | 24 (EMS-CTRL-003, 009–015, 017–022, 030, 033, 039, 042, 052, 055, 058, 062, 075, 079) |
| `v1_8` rows `supported: true` (untracked) | 41 |
| `v1_8_draft` rows `supported: true` (untracked) | 34 |
| Tracked `registry/*_rules*.json` files | 0 (11 untracked) |
| `registry/` files | 20 tracked, 50 untracked |
| Catalog `classification_status` | `PROVISIONAL` × 80 |
| Scope registry `classification_status` | `APPROVED` × 80 |
| Catalog vs scope registry: scope / `evidence_authority` disagreements | 14 / 14 (same controls) |
| Catalog vs `wave2d/scope.json` control-name mismatches | 0 |
| Authority record population gate | `READY_FOR_SPECIFICATION`, 80/80 |

### Reusable Assets

- **`demo0_population_gate.py`** — the single ordered refusal-code constant is the shape D16-12's
  precedence tuple follows.
- **`demo0_source_classifier.py`** — the `PUBLISHED`/`CANDIDATE`/`ACTIVATED`/`UNRESOLVED` classifier
  and the admission gate; the matrix must route every cited path through it, not re-classify.
- **`tests/test_demo0_population_gate_mutation_kills.py`** — the mutation-kill harness pattern
  D16-07's name arm (and the other refusal arms) should extend.
- **`schemas/demo0_authority_record.schema.json` + `tests/test_demo0_authority_record_schema.py`**
  — schema with a negative control per structural constraint.

### Established Patterns

- **Prove by mutation kill, never by a count of forms** (D15-08, plan 14-14). Especially needed where
  live data never exercises an arm (D16-07's 0 mismatches).
- **Observed RED first.** SC2's two inversions (unsupported evaluator → `MACHINE_READY`; no evidence
  authority → `demo_eligible`) and D16-04's candidate-isolation test must each be seen failing
  against the defect before being trusted.
- **Where two documents disagree, write the reconciliation down** (15-CONTEXT specifics). Applied
  here: D16-02 (header vs rows), D16-03 (CTRL-05 wording vs tree), D16-08 (field added beyond 19),
  D16-14 (shared `HUMAN_REVIEW_REQUIRED` token).
- **CTRL-04's literal check needs care**: `80` legitimately appears in the population gate. The
  check must prove no literal 15/20/25/80 governs *eligibility* specifically, not ban the integer
  from the module.

### Integration Points

- New `src/hayes_verify/demo0_*.py` modules are auto-enrolled in the enforced-claim gate (widened in
  Phase 15, D15-12) and the line-length gate.
- Output: `generated/demo/demo_0_control_support_matrix.json`, beside the authority record.
- Phase 19 reads the matrix to build `demo_0_summary.json` (`machine_ready_count`,
  `demo_eligible_count`, `demo_eligible_control_ids`, `human_review_control_ids`,
  `unsupported_for_demo`).

</code_context>

<specifics>
## Specific Ideas

- **A zero is a result, not a failure.** The developer chose the strict reading at every fork
  (row + code committed, named-test demonstration, no assumed target class). The ledger's value is
  that every `false` names exactly why — and the shadow classification shows exactly what publishing
  the candidate set would change, which is the actionable output for whoever reviews DEMO-0.
- **Arms the live data never exercises must be proved by mutation.** D16-07 (0 name mismatches) is
  the known instance; the planner should look for others (e.g. any condition that is uniformly
  `NOT_DEMONSTRATED` across all 80 rows can pass vacuously).

</specifics>

<deferred>
## Deferred Ideas

- **Amending REQUIREMENTS.md CTRL-05's "tracked rules files" wording** — offered and declined
  (D16-03 records the absence in the artifact instead).
- **Assuming a working target class to let #6 discriminate** — declined; the target class is
  Phase 17's criteria and a later DEMO-1 decision.
- **Publishing the untracked Hayes candidate set to close the delta** — out of scope per
  REQUIREMENTS.md; a separate authorized act.

</deferred>

---

*Phase: 16-Control Support Matrix*
*Context gathered: 2026-09-11*
