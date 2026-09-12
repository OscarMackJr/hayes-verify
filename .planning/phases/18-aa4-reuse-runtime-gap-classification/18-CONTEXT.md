# Phase 18: AA4 Reuse & Runtime Gap Classification - Context

**Gathered:** 2026-09-12
**Status:** Ready for planning

<domain>
## Phase Boundary

A *ledger*, not a capability. Three deliverables, and none of them changes a line of AA4:

- **REUSE-01** — spec § 9's fourteen AA4 components classified `REUSE_AS_IS` / `GENERALIZE` /
  `REFERENCE_PATTERN_ONLY` / `SUPERSEDED` / `BLOCKED_PENDING_AUTHORITY` / `NOT_RELEVANT_TO_DEMO`,
  each with a cited source path and the evidence the classification rests on, enforced by a check
  that refuses an uncited classification.
- **REUSE-02** — spec § 10's three runtime gaps (authorization-aware GitHub App launcher, mixed
  typed-source representation, complete fail-closed blocked-run persistence) each statused
  `RESOLVED` / `PARTIALLY_RESOLVED` / `UNRESOLVED` / `SUPERSEDED` **from current repository
  evidence**, with a check proving no status cites the September roadmap as its source.
- **REUSE-03** — AUTH-02's published/candidate distinction applied to the AA4 surface specifically,
  with a named test proving no AA4 candidate or proposed artifact is classified as published
  authority.

Outputs: `generated/demo/demo_0_component_reuse_matrix.json` and
`generated/demo/demo_0_runtime_gap_matrix.json`, each with its own schema, beside Phase 15's
authority record, Phase 16's matrix, and Phase 17's two artifacts. Phase 19 validates and consumes
both.

**Not this phase.** **No correction is implemented for any of the three gaps** — spec § 10, "Do not
implement a correction during DEMO-0", restated by REQUIREMENTS.md's Out of Scope. No AA4 module,
schema, test, or generated record is edited. No candidate is published. No ruling is given on
D4-15 or on any other unperformed checkpoint. No `demo_0_summary.json`, no report, no terminal
state (Phase 19). Nothing external is contacted — including the two AA4 candidate contracts that
exist only at a GitHub URL.

**Expected outcome, stated so it is not mistaken for a target.** Under the decisions below, the
strict reuse test (D18-06) and the re-derivation of gap status against § 10's own wording (D18-09)
both point away from the favourable values: most AA4 components are expected to land `GENERALIZE`
or `REFERENCE_PATTERN_ONLY` rather than `REUSE_AS_IS`, and the three gaps are expected to land
`PARTIALLY_RESOLVED` or `UNRESOLVED` rather than `RESOLVED`. Every value must be **derived or cited
by the tooling**, never asserted, and no decision here may be tuned to move one. If a measurement
disagrees with this expectation, the measurement wins and the difference is written down.

</domain>

<decisions>
## Implementation Decisions

### Binding § 9's fourteen concepts to artifacts (REUSE-01)

- **D18-01: Extend Phase 15's discovery machinery — a new declared-signature table for the
  fourteen.** A `DECLARED_COMPONENTS`-style table of fourteen signatures in a new `demo0_*` module,
  each discovered independently and pinned `==` against its declared path(s), reusing Phase 15's
  status vocabulary (`found` / `moved` / `absent` / `folded-into-sibling` / `unresolved` /
  `signature_ambiguous`). The binding is mechanically re-runnable, not a mapping a reader must take
  on trust.

  **Why this over a written mapping:** spec § 4's own instruction — *"Do not assume these exact
  paths still exist"* — is the same discipline § 9 needs, and `15-COMPONENT-INVENTORY.md` shows the
  declared-discover-pin shape working against this exact tree, including one genuine absence and
  one fold-into-sibling that a path ledger would have reported wrongly in both directions.

  **The known cost, accepted:** some § 9 concepts ("run-consumption semantics", "evidence
  acquisition contract") have no crisp signature and may resolve `signature_ambiguous` or need a
  carefully-argued one. That is a visible result, not a hidden judgement — which is the point.
  — **Reversibility:** costly — the fourteen signatures define the reuse matrix's row identity, and
  Phase 19's report § 10 and the `reusable_aa4_components` summary key are built from those rows.

- **D18-02: Signatures anchor to a distinct symbol, not to a file.** Two pairs of § 9 concepts
  currently resolve to the same module — `target binding` and `runtime binding` both land on
  `src/hayes_verify/aa4_live_runtime.py`; `blocked-run persistence` and `evidence/result
  persistence` both land on `src/hayes_verify/aa4_run_record_sink.py`. Each signature therefore
  names the symbol (and, where one exists, the schema) that distinguishes it: `target binding` →
  `reconstruct_frozen_target_binding` plus `schemas/aa4_ctrl039_target_binding.json`; `runtime
  binding` → `build_ctrl039_runtime_binding`; `blocked-run persistence` → the sealed-record writer
  plus `schemas/aa4_sealed_run_record.schema.json`; `evidence/result persistence` → the
  serializer/digest surface.

  **Why:** two rows citing identical evidence will tend to receive identical classifications, which
  collapses two § 9 answers into one — the exact collapse D15-14 refused for the four AA4 modules.
  **Precedent:** D15's component-2 resolution anchored its signature to the symbol `cli.py`
  actually imports, specifically to kill a three-way filename collision among
  `orchestration.py`, `pilots/orchestration.py`, and `aa4_run_orchestration.py`.

- **D18-03: Discovery searches broadly; each row labels whether its carrier is inside the AA4
  governed surface.** The search covers `src/`, `schemas/`, `contracts/`, and `generated/` — so no
  concept can be recorded `absent` on the strength of a narrow search (D15-16's lesson, which cost
  Phase 15 a four-leg re-search). Each row then carries an explicit field stating whether the
  resolved carrier sits inside the AA4 governed surface (`aa4_*` modules, `schemas/aa4_*`,
  `generated/aa4/`, `tests/test_aa4_*`).

  **The live case this decides:** `GitHub read-only client` has no AA4 carrier. The only
  GitHub-client code in the tree is three `gh`-CLI shells — `src/hayes_verify/pilots/
  github_collectors.py:17`, `src/hayes_verify/evaluator_families/github_branch_policy.py:17`, and
  `src/hayes_verify/evaluator_families/github_security_monitoring.py:17` — all outside the AA4
  surface, and the latter two in an untracked package. The row resolves to a real path with the
  AA4-surface field `false`, which *is* the evidence for its classification rather than an
  unstated judgement hidden behind an `absent`.

- **D18-04: Exactly fourteen rows, with § 9's "at minimum" reading written down.** The matrix is
  § 9's fourteen names and no more. The record states plainly that § 9's *"At minimum reconcile"*
  permits additions this phase declines to make, so a later auditor does not read the absence of a
  stream-adapter or portfolio row as an oversight.

  **Precedent for narrowing a spec permission:** D17-14 did the same where TGT-01's stricter
  reading narrowed § 11's Telerik permission, and wrote the reconciliation into the artifact.

  **Entailment, recorded rather than re-asked:** fourteen rows means the genuinely-absent `live
  evaluator` still carries a row — dropping it would leave thirteen. Phase 15 already measured that
  absence across four independent legs including a full 809-line read of `aa4_live_runtime.py`
  (`15-COMPONENT-INVENTORY.md` § 1). Its *classification* is an open question for the planner; the
  existence of its row is not.

### The reuse yardstick (REUSE-01)

- **D18-05: The reuse target is an external-codebase demo against an unfrozen target, recorded once
  as a single `reuse_context` field at the artifact root.** It points at spec § 12's user journey
  (Select Target → Freeze Revision → Classify → Determine Applicability → Determine Machine Support
  → Review Assessment Plan → Run → Collect → Evaluate → Review Results → Human Disposition).

  **Why:** § 9's own framing is that AA4 *"contains important reusable patterns but is currently
  bounded to a specific controlled target and control population"* — the classification is
  meaningless without naming what it is reusable *for*, and the spec names it.

  **Consequence, stated so it is not mistaken for a target:** anything hard-bound to the frozen AA4
  target, its source set, or its thirteen-record cardinality is `GENERALIZE` at best.
  — **Reversibility:** one-way — every one of the fourteen classifications is relative to this
  context; changing it invalidates the whole matrix and Phase 19's report § 10 with it.

- **D18-06: `REUSE_AS_IS` means usable unmodified against a non-AA4 target.** The artifact itself —
  module, schema, or contract — works against a target that is not the frozen AA4 one, with no
  edit. A module whose value is its *design* (capability-by-absence, injected Protocol seams, verb
  allowlists, governed-stop envelopes) is `REFERENCE_PATTERN_ONLY`. A module that would work after
  parameterisation is `GENERALIZE`.

  **Why the strict reading:** it matches D17-08 (*"`YES` only when the path does the thing against
  the right authority"*) and keeps the six states genuinely distinct. A concept-transfer reading
  would make `REUSE_AS_IS` and `REFERENCE_PATTERN_ONLY` near-synonyms and produce a matrix that
  reads as more reusable than the tree is — the failure mode REQUIREMENTS.md's organising principle
  names by name.

  **Offered and declined:** a mandatory `artifact_kind` field (module / schema / contract /
  generated record / test) making the module-vs-schema asymmetry explicit. The planner may carry it
  as descriptive metadata if it helps a reader, but it must not soften D18-06's test.

- **D18-07: `BLOCKED_PENDING_AUTHORITY` wins over a favourable technical state, by a pinned derived
  predicate.** A declared precedence order computes each row's state from its inputs; no state is
  written by hand. A mutation test proves that flipping any single input changes the outcome, so no
  input is inert.

  **Why:** a component nobody may lawfully use is not `REUSE_AS_IS`, whatever its code says. The
  live cases are real, not hypothetical — `AA4-BLUTO-ONE-RUN-002` is expired and `granted_to` is
  explicitly null; `reviewer authority` resolves to an untracked `.candidate.json`; the
  launcher/typed-source recovery contract is not in this tree at all.

  **Precedent:** CTRL-04 and D17-12 — derived, never written; *"output, never target"*.
  — **Reversibility:** costly — the predicate defines the matrix's values and the
  `reusable_aa4_components` summary key Phase 19 emits.

- **D18-08: `SUPERSEDED` requires naming a superseding artifact by path, and that path must
  classify `PUBLISHED`.** A `CANDIDATE` can never supersede — which is REUSE-03 expressed as a rule
  the matrix itself enforces, and a natural RED-first observation (point the field at the untracked
  reviewer-authority candidate and watch it refuse).

  **What this settles in this tree:** copy-and-scope descendants do **not** supersede their
  ancestors. The hardened git-reader pattern now exists three times
  (`aa4_git_object_provider.py` → `stream_git_object_provider.py` → `demo0_git_reader.py`) and
  Phase 7's stream adapters sit over parts of the AA4 surface; none of that is supersession unless
  the ancestor is genuinely retired by a published artifact that says so.

  **If the partition ends up empty,** apply the D15-09 treatment: record in writing that no
  component is superseded, and back it with a named test asserting the partition is empty — a test
  that fails the moment anything claims the state.

### D8 closure versus § 10 gap status (REUSE-02)

- **D18-09: The D8 dispositions are inputs, not answers. Each § 10 status is re-derived from the
  evidence D8 cites, against § 10's own wording.** `docs/aa4-d8-corrected-readiness-declaration.md`
  is cited as a source and its named enforcing tests are read as the actual evidence, but a D8
  `closed` never carries a § 10 gap to `RESOLVED` on its face.

  **Why, by measurement rather than preference — the two lists are not the same list:**

  | § 10 gap | Nearest D8 gap | D8 disposition | The mismatch |
  |---|---|---|---|
  | authorization-aware GitHub App launcher | `dedicated_launcher` | `closed` | D8 asked whether a *dedicated* launcher exists. § 10 asks whether it is *authorization-aware*. `aa4_github_app_launcher.py` is network-incapable and issues no token, so "validates authorization before token issuance" is not answered by D8's evidence |
  | mixed typed-source representation | none; `ctrl039_dual_source_binding` and `get_only_evidence` are adjacent | both `closed` | Neither D8 gap is about mixed typed sources. The yardstick has a hole exactly where the question is hardest |
  | complete fail-closed blocked-run persistence | `sealed_blocked_record_persistence` | **`explicitly still open`** | Capability half shipped and proved; scope half is D4-15's unperformed ruling, and WR-06's cited reach control never fires |

  **The three-versus-four-versus-three reconciliation must be written down.** `handoff.md:24` names
  three gaps; ROADMAP Phase 6 criterion 3 names four (a strict decomposition of those three); spec
  § 10 names three — *and § 10's three are not `handoff.md`'s three*. § 10 has no "GET-only
  evidence" item and has a "mixed typed-source" item that neither other list carries. Precedent for
  writing it down rather than smoothing it: D15-14, D15-07, D15-11, D17-01, D17-14.

- **D18-10: The gap definitions come from § 10's own three phrases, expanded into explicit criteria
  in this phase.** The spec is normative (REQUIREMENTS.md's "Where these come from" table ranks it
  above the requirement decomposition), so its three phrases are the yardstick. This phase expands
  each into checkable criteria — e.g. *"authorization-aware"* → does any launcher path validate an
  authorization record before producing a credential or token? — and records that expansion as its
  own decision.

  **Citation roles are typed.** The D8 record and the `handoff.md:24` sentence it quotes verbatim
  are cited only as *where the gap was previously named* — a `named_in` citation, never evidence.
  Same split D17-14 used for the four external-target names.

  **The wording reconciliation this forces, and it must be written down:** spec § 10 says *"mixed
  typed-source **representation**"*; REQUIREMENTS.md, ROADMAP.md, PROJECT.md and `LLM Prompt —
  Execute EMS-Hayes DEMO-0 from hayes-verify.md` all say *"mixed typed-source **support**"*. The
  spec's wording governs; the divergence is recorded so a later reader does not treat the
  requirement's phrasing as the criterion.

- **D18-11: The criteria are pre-registered in their own commit, pinned, and only then used to
  derive status — which is mutation-tested.** Three steps, in order:

  1. A task that derives **no** status writes the criteria for all three gaps and commits them,
     pinned by a declared constant with a drift assertion so any later edit is a deliberate, visible
     change in the diff.
  2. The status-deriving task reads those criteria and **may not edit them**.
  3. A mutation test proves each criterion is load-bearing — flipping any one changes its gap's
     status.

  **Why:** the criteria expansion is the load-bearing judgement of this phase; whoever writes
  *"authorization-aware"* into checkable form largely determines the status. Pre-registration makes
  tuning visible in the diff rather than invisible inside a judgement, and the mutation test catches
  decorative criteria that no status depends on. Combines CTRL-04's *"output, never target"* with
  the pre-registration discipline.
  — **Reversibility:** costly — the commit point is the only baseline a Phase 19 re-check could use;
  moving it later means the pre-registration no longer covers the derivation.

- **D18-12: Gap 3 is `PARTIALLY_RESOLVED`, with the unperformed ruling as a mandatory first-class
  field.** This states the split exactly as the published D8 record states it: the **capability**
  half is shipped and proved (ORCH-01..06 satisfied, golden sealed-record comparison green,
  `tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four`
  proving the sink is the only writer); the **scope** half is D4-15's judgement, and that judgement
  has not been given.

  The row must name the unperformed ruling (D4-15), where its record lives
  (`.planning/phases/04-run-orchestration/04-09-SUMMARY.md`, at `RULING NOT PERFORMED`), that it was
  re-presented at Phase 6 GATE-02, and that only a developer can give it.

  **Binding constraint, both directions (CLAUDE.md § Human checkpoints and § Never re-open a
  genuinely-performed checkpoint):** no agent rules on D4-15, no ruling that was not given is
  recorded, and no genuinely-given ruling elsewhere in the record is re-opened or discarded. If the
  status derivation appears to need a ruling, the correct record is that it has not been performed.

  **Note for the planner:** the status value itself is still derived by the D18-11 criteria, not
  written. D18-12 fixes the *shape* of the answer (the split is stated, the unperformed ruling is a
  mandatory field); if the pre-registered criteria produce a different value, the criteria win and
  the difference is written down.

### The checks that make REUSE-02 and REUSE-03 non-vacuous

- **D18-13: Citations are role-typed; the `evidence` role is allowlisted to `PUBLISHED`.** Every
  citation carries a role:
  - `evidence` — must classify `PUBLISHED` through `demo0_source_classifier`. This structurally
    excludes the September roadmap without any string matching, and survives the file being renamed.
  - `criteria_source` — may be the governing spec.
  - `named_in` — may be the roadmap, recording only *where a gap or artifact was named*.

  **The measurement that makes role-typing necessary rather than tidy:** the September roadmap is
  untracked (`CANDIDATE` by D15-06's git rule) — **but so is the governing spec itself**, and so is
  `handoff.md`. Only `docs/aa4-d8-corrected-readiness-declaration.md` and
  `schemas/aa4_d8_closure_record.json` are tracked. A blanket "all cited paths must be `PUBLISHED`"
  would refuse the spec that supplies the criteria.

  **RED observation required:** point an `evidence` field at
  `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` and observe the
  refusal fire before the check is believed.

  **Offered and declined:** an explicit denylist on the roadmap's filename and tokens, and the
  belt-and-braces both-checks option. Role-typing is structural; a string denylist breaks silently
  on a rename and says nothing about any other non-normative source.

- **D18-14: The `PUBLISHED`-evidence allowlist binds gap status only. Reuse rows may cite a path in
  any classification, provided the classification is carried.** REUSE-02 is where the requirement
  demands the allowlist. Reuse rows cite any resolvable path, and every citation carries its
  `PUBLISHED` / `CANDIDATE` / `UNRESOLVED` classification from `demo0_source_classifier` — with a
  `CANDIDATE` carrier feeding D18-07's predicate toward `BLOCKED_PENDING_AUTHORITY`.

  **Why:** this is REUSE-03 working as intended. Candidates stay visible and labelled, which is the
  only way a check can prove none was treated as published authority. A uniform allowlist would
  leave rows whose carrier is genuinely a candidate with no citable evidence, falling to
  `UNRESOLVED` — hiding the very artifacts REUSE-03 exists to surface.

- **D18-15: REUSE-03's named test discovers the AA4 candidate surface mechanically and pins it `==`,
  failing on drift in both directions.** The surface is derived at test time (e.g. `*.candidate.json`
  under `generated/`, plus untracked paths inside the AA4 surface) and pinned `==` against a declared
  list, so the test fails when a candidate appears **or** disappears. Every member must classify
  `CANDIDATE` and must not occupy any row's published-authority position.

  **The real adversary, per D15-10 — not a synthetic fixture:**
  `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json`
  is a genuine untracked candidate already in this tree (Phase 15 component 15).

  **Why declared-list-only was rejected:** a candidate added later would be invisible to the test,
  so the gate silently narrows over time — *"nothing failed"* is not evidence that a control works.
  **Why property-only was rejected:** it passes vacuously if no row happens to cite a candidate.

- **D18-16: The two roadmap-named AA4 candidate contracts absent from this tree are recorded
  `UNRESOLVED`, named but never fetched.**
  `contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json`
  and `contracts/authority_candidates/aa4/aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json`
  appear only in the non-normative roadmap, as GitHub URLs at commit `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
  The directory `contracts/authority_candidates/` does not exist in this working tree.

  Both are named in the candidate surface with classification `UNRESOLVED` per D15-11 (a cited path
  that does not exist), with a `named_in` citation recording the roadmap as the only reference, and
  with an explicit record that they were deliberately **not fetched**.

  **Their absence is itself evidence bearing on § 10 gaps 1 and 2:** no launcher/typed-source
  recovery contract is published in this repository. Omitting them would be the one place a reader
  could mistake *"not present"* for *"does not exist"*.

  **Why not fetch, although spec § 3 permits a read-only GitHub read:** it conflicts with D17-16's
  no-network import-closure allowlist on every `demo0_*` module and with TGT-01's check proving
  nothing external was contacted, and CLAUDE.md § Scope authorizes no GitHub App use in any phase of
  this milestone.

### Claude's Discretion

Not raised with the developer; the planner decides, subject to the decisions above.

- **Module split** — one `demo0_*` module producing both matrices, or two. Either way, see the
  discovery-token hazard under Integration Points: a new module naming Phase 15's discovery
  signatures can silently reclassify an AUTH-04 component.
- **Exact field names and tokens** in both artifacts, within D18-05's `reuse_context`, D18-07's
  predicate, D18-13's citation roles, and § 9 / § 10's closed vocabularies.
- **Schema placement and file names** under `schemas/`, following the
  `demo0_authority_record.schema.json` + `tests/test_demo0_authority_record_schema.py`
  negative-control precedent.
- **Whether `artifact_kind` is carried** as descriptive metadata (D18-06, offered and declined as a
  mandate — it must not soften the strict test).
- **How the three-versus-four-versus-three gap-list reconciliation and the
  representation-versus-support wording reconciliation are recorded** — in the artifacts, in a phase
  document, or both. That they are recorded is not discretionary (D18-09, D18-10).
- **Full-suite run budget.** Carried from Phases 15, 16, and 17: runtime measured between 8.5 and 30
  minutes in this same tree on the same day, and concurrent pytest is unsafe here (fixed
  `--basetemp` collides). Any full run must be explicitly budgeted in the plan; prefer targeted
  per-file runs, and **always run every `tests/test_demo0_*.py`** after adding a module.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Normative — the governing specification

- `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` (repository root)
  — `EMS-HAYES-DEMO-0-SPEC-1.0.0`. The sections this phase rests on:
  - **§ 9** (lines 200–232) — the six-state reuse vocabulary, the fourteen components to reconcile
    *"at minimum"*, and the closing sentence *"Candidate/proposed AA4 artifacts SHALL NOT be treated
    as published authority."*
  - **§ 10** (lines 236–255) — the three runtime gaps, the four-state status vocabulary, *"Provide
    exact evidence"*, and *"Do not implement a correction during DEMO-0."*
  - **§ 12** (lines 280–295) — the user journey D18-05's `reuse_context` points at.
  - **§ 13** (lines 315–388) — the two artifacts this phase emits, and the summary keys
    `reusable_aa4_components` and `runtime_gaps_to_close` that Phase 19 populates from them.
  - **§ 15** Prohibited Actions, **§ 16** Worktree Safety, **§ 17** Completion States (*"do not
    fabricate missing information to avoid `BLOCKED`"*).
  - **Note:** this file is **untracked**, therefore `CANDIDATE` by D15-06's git rule. It is
    nonetheless normative by REQUIREMENTS.md's source-authority table. D18-13's `criteria_source`
    citation role exists precisely so this can be cited without violating the `evidence` allowlist.
- `.planning/REQUIREMENTS.md` — REUSE-01, REUSE-02, REUSE-03 in full; the "Where these come from"
  source-authority table; and the Out of Scope entry *"Implementing a correction for any of the
  three runtime gaps"*.

### Planning — this milestone

- `.planning/ROADMAP.md` § "Phase 18: AA4 Reuse & Runtime Gap Classification" (lines 782–802) — the
  three success criteria this phase is graded against.
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CONTEXT.md` — **D19-15 is
  binding on this phase**: Phase 18 emits `demo_0_component_reuse_matrix.json` and
  `demo_0_runtime_gap_matrix.json` with their own schemas; a backfill-if-absent fallback in Phase 19
  was explicitly rejected. See also D19-14 (report path) and D19-16 (artifact inventory).
- `.planning/phases/15-authority-resolution-discovery/15-CONTEXT.md` — D15-06 (`PUBLISHED` is a git
  fact), D15-07 (draft-naming demotes), D15-09 (a provably-empty partition needs a test), D15-10
  (use the real candidate as the RED adversary), D15-11 (`UNRESOLVED`), D15-12 (`demo0_*.py` modules
  and the enforced-claim gate), D15-13 (standalone precursor artifacts), D15-14 (17-vs-14),
  D15-15 (declare, discover, pin `==`), D15-16 (absence must be measured).
- `.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md` — the seventeen
  § 4 components as measured, the four-leg `live evaluator` absence record (§ 1), the six discovery
  statuses (§ 3), and the disclosure that three `found` paths are untracked (§ 4).
- `.planning/phases/15-authority-resolution-discovery/15-AUTHORITY-DECISIONS.md` — the classifier
  record any source citation must agree with.
- `.planning/phases/16-control-support-matrix/16-CONTEXT.md` — D16-01 (row + code both published),
  D16-04 (candidate shadow, one code path one flag), D16-09 (no target class).
- `.planning/phases/17-execution-path-external-target-reconciliation/17-CONTEXT.md` — D17-06
  (closed vocabulary, every answer cites something, uncited answers refused), D17-08 (strict
  reading), D17-12 (derived, never written; mutation-tested), D17-14 (`named_in` versus evidence;
  narrowing a spec permission and recording it), D17-16 (the no-network import-closure allowlist and
  `-p tests.aa4_suite_netblock`).
- `.planning/PROJECT.md` — the AA4 reuse matrix and runtime-gap target-feature paragraph (lines
  ~43–48); the note that the netblock plugin is not installed under the baseline test command.

### The D8 record — cited as `named_in`, and as the source of enforcing-test names

- `docs/aa4-d8-corrected-readiness-declaration.md` — **tracked**. § "The Prior D8 Gap List, Three
  Versus Four" (lines 32–58) and § "Gap Dispositions" (lines 65–170). Its four gaps:
  `dedicated_launcher` (closed), `ctrl039_dual_source_binding` (closed),
  `get_only_evidence` (closed), `sealed_blocked_record_persistence` (**explicitly still open**).
  Read the disposition *rationale* paragraphs, not only the disposition values — the residuals and
  the capability/scope split are where the substance is.
- `schemas/aa4_d8_closure_record.json` and `schemas/aa4_d8_closure_record.schema.json` — **tracked**.
  The `disposition` enum is exactly `closed` | `explicitly still open`.
- `docs/aa4-d8-implementation-review.md` — **tracked**. Background on the same surface.
- `.planning/phases/04-run-orchestration/04-09-SUMMARY.md` — D4-15's scope judgement at
  `RULING NOT PERFORMED`, the record D18-12's mandatory field must name. **Read it; do not rule on
  it.**

### Explicitly non-normative — never cite as `evidence`

- `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` (repository root) —
  **untracked**, planning context only, non-normative by its own Part 04. REUSE-02 exists
  specifically to forbid citing its conclusions. It may appear **only** in a `named_in` citation.
  Relevant locations, for the `named_in` citations and for nothing else: line 58–62 (the three
  explicit run-002 gaps), lines 102 and 587–588 (the two AA4 candidate-contract GitHub URLs),
  lines 269 and 365–367 (the recovery framing).
- `handoff.md` (repository root) — **untracked**, and self-labelled *"a recovery and migration aid,
  not authority"*. Its line 24 sentence is quoted verbatim inside the tracked D8 record; cite that
  quotation, not the file.
- `LLM Prompt — Execute EMS-Hayes DEMO-0 from hayes-verify.md` (repository root) — execution
  framing, consistent with the spec, **adds no authority**. Note its § 10 item 2 says "support"
  where the spec says "representation" (D18-10).

### Project constraints — binding on every task

- `CLAUDE.md`:
  - **§ Threat models** — every `mitigate` row names the executable check that enforces it, or
    carries `accept` with a rationale. A named test, a schema constraint, or a named command with
    its assertion.
  - **§ Human checkpoints** and **§ Never re-open a genuinely-performed checkpoint** — both
    directions. Binding on D18-12.
  - **§ Environment invariants** — `./.venv/Scripts/python.exe`, never bare `python` (T-1-28); no
    `git clean`/`reset`/`stash`/`checkout --`, no `ruff check --fix`, no repo-wide
    `ruff check src tests` (T-1-11).
  - **§ Scope** — no live run, evidence acquisition, result persistence, GitHub App use, workflow
    dispatch, push, merge, or binding activation in any phase of this milestone.

### The AA4 surface being classified (read, never modified)

- `src/hayes_verify/aa4_github_app_launcher.py` — § 9 "GitHub App launcher"; § 10 gap 1. Pure,
  frozen, network-incapable; `READY_STATIC` is explicitly non-authorizing.
- `src/hayes_verify/aa4_live_runtime.py` — § 9 "target binding" **and** "runtime binding" (D18-02
  splits them by symbol): `build_ctrl039_runtime_binding`, `reconstruct_frozen_target_binding`,
  `build_live_environment_source`, `build_evidence_request`, plus two `describe_*` helpers.
- `src/hayes_verify/aa4_real_evidence.py` — § 9 "evidence acquisition contract". Its real-world
  answer against `AA4-BLUTO-ONE-RUN-002` is `BLOCKED` with `EVIDENCE_AUTHORIZATION_EXPIRED` **and**
  `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE`.
- `src/hayes_verify/aa4_git_object_provider.py` — § 9 "frozen local Git-object evidence". Verb
  allowlist `{cat-file, rev-parse, status}` checked before `subprocess.run`.
- `src/hayes_verify/aa4_evidence_contract.py` — the evidence-record validator over the frozen
  contracts schemas.
- `src/hayes_verify/aa4_fixture_evidence_provider.py` — the deliberately-impure Phase 3 capability
  holder.
- `src/hayes_verify/aa4_run_orchestration.py` — § 9 "run-consumption semantics" candidate carrier;
  `RUN_STATE_FROZEN_VOCABULARY_MAP` at lines ~293–297 binds its run states to
  `contracts/registry/evaluation_status_vocabulary.json`.
- `src/hayes_verify/aa4_run_record_sink.py` — § 9 "blocked-run persistence" **and** "evidence/result
  persistence" (D18-02 splits them by symbol). The only writer in the Phase 4 surface.
- `schemas/aa4_ctrl039_target_binding.json`, `schemas/aa4_ctrl039_target_binding.schema.json`,
  `schemas/aa4_governed_result.schema.json` (§ 9 "governed result contract"),
  `schemas/aa4_sealed_run_record.schema.json`, `schemas/aa4_one_run_authorization.json` +
  `.schema.json` (§ 9 "one-run authorization"; `record_kind: AUTHORIZATION_OF_RECORD`, expired,
  `granted_to` null), `schemas/aa4_release_approver_authority.schema.json` (§ 9 "reviewer
  authority").
- `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json`
  — **untracked**. D18-15's real RED adversary.
- `generated/aa4/d2-reviewer-authority-preparation/aa4_d1_reviewer_identity_and_access_verification.json`
- `src/hayes_verify/pilots/github_collectors.py:17`,
  `src/hayes_verify/evaluator_families/github_branch_policy.py:17`,
  `src/hayes_verify/evaluator_families/github_security_monitoring.py:17` — the only GitHub-client
  code in the tree, all outside the AA4 surface, the latter two untracked. D18-03's live case.
- `src/hayes_verify/stream_adapter_aa4.py`, `stream_adapter_cpp3.py`, `stream_adapter_ruby.py` —
  Phase 7's typed-source readers; relevant to § 10 gap 2 and to D18-08's non-supersession finding.
- `contracts/registry/evaluation_status_vocabulary.json` — the frozen status vocabulary.

### Phase 15/16/17 modules and artifacts this phase builds on

- `src/hayes_verify/demo0_component_discovery.py` — the `DECLARED_COMPONENTS` /
  `discover_all_components` pattern D18-01 extends, and the module whose signatures D18's new module
  must not perturb.
- `src/hayes_verify/demo0_source_classifier.py` — owns `PUBLISHED` / `CANDIDATE` / `ACTIVATED` /
  `UNRESOLVED`. D18-13, D18-14, D18-15 and D18-16 all route through it; do not re-derive it.
- `src/hayes_verify/demo0_git_reader.py` — the only sanctioned `subprocess` route, with its verb
  allowlist (D17-16).
- `generated/demo/demo_0_authority_record.json`, `demo_0_control_support_matrix.json`,
  `demo_0_execution_path_reconciliation.json`, `demo_0_external_target_criteria.json`,
  `demo_0_evaluator_code_manifest.json` — the existing artifact set the two new matrices join.
- `schemas/demo0_authority_record.schema.json` + `tests/test_demo0_authority_record_schema.py` —
  the schema-with-negative-controls precedent.
- `tests/test_portfolio_enforced_claim_gate.py` — `_SWEPT_MODULE_STEM_GLOBS` already widened to
  `demo0_*.py` by D15-12, so a new module is auto-enrolled; `_discovery_drift` is the
  declared-versus-discovered pattern D18-01 and D18-15 follow.
- `tests/test_lint_line_length_regression.py` — new `src/` modules auto-enroll at 100 columns.
- `tests/aa4_suite_netblock.py` — the socket-blocking plugin; pass `-p tests.aa4_suite_netblock`
  explicitly (D17-16).

</canonical_refs>

<code_context>
## Existing Code Insights

### Measurements taken during this discussion (2026-09-12). Use these; do not re-derive them blindly.

| Fact | Value |
|---|---|
| AA4 modules in `src/hayes_verify/` | 8: `aa4_evidence_contract`, `aa4_fixture_evidence_provider`, `aa4_git_object_provider`, `aa4_github_app_launcher`, `aa4_live_runtime`, `aa4_real_evidence`, `aa4_run_orchestration`, `aa4_run_record_sink` |
| Untracked modules in `src/hayes_verify/*.py` | exactly one: `evaluator_registry.py` (plus the untracked `evaluator_families/` package) |
| § 9 concepts colliding on one module | 2 pairs: target/runtime binding → `aa4_live_runtime.py`; blocked-run/evidence-result persistence → `aa4_run_record_sink.py` |
| GitHub-client code in the tree | 3 `gh`-CLI shells, all outside the AA4 surface: `pilots/github_collectors.py:17`, `evaluator_families/github_branch_policy.py:17`, `evaluator_families/github_security_monitoring.py:17` |
| `contracts/authority_candidates/` | **does not exist** in this working tree |
| `*.candidate.json` under `generated/` | exactly one: `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json` (untracked) |
| `docs/aa4-d8-corrected-readiness-declaration.md` | **TRACKED** |
| `schemas/aa4_d8_closure_record.json` | **TRACKED** |
| `DEMO-0 … Specification.md` (the normative spec) | **UNTRACKED** |
| `EMS_Hayes_Verify_…_Demo_Roadmap_2026-09-09.md` | **UNTRACKED** |
| `handoff.md` | **UNTRACKED** |
| D8 dispositions | 3 × `closed`, 1 × `explicitly still open` (`sealed_blocked_record_persistence`) |
| `schemas/` AA4 files | 9: `aa4_ctrl039_target_binding{,.schema}.json`, `aa4_d8_closure_record{,.schema}.json`, `aa4_governed_result.schema.json`, `aa4_one_run_authorization{,.schema}.json`, `aa4_release_approver_authority.schema.json`, `aa4_sealed_run_record.schema.json` |

### Reusable Assets

- **`demo0_component_discovery.py`** — `DECLARED_COMPONENTS` plus `discover_all_components`, and the
  six-status vocabulary. D18-01 extends this shape with a new fourteen-row table; it does not edit
  Phase 15's closed module.
- **`demo0_source_classifier.py`** — every path citation in both new matrices routes through it.
  Do not re-derive `PUBLISHED` / `CANDIDATE` / `UNRESOLVED`.
- **`tests/test_portfolio_enforced_claim_gate.py`** — `_discovery_drift` is the pin-`==`-and-fail-on-
  drift-both-ways pattern D18-15's candidate-surface test follows.
- **`schemas/demo0_authority_record.schema.json` + its schema test** — the negative-control-per-
  structural-constraint precedent for the two new schemas.
- **Phase 16's candidate shadow in `demo0_control_support_matrix.py`** — the one-code-path-one-flag
  pattern, if the planner needs a published/candidate split inside a row.

### Established Patterns

- **Declare, discover independently, pin `==`, fail on drift both ways** (D15-15). D18-01 and
  D18-15 both follow it.
- **Prove by mutation kill, never by a count of forms** (D15-08, after three consecutive overclaims
  in plans `14-09`/`14-10`/`14-12`). D18-07 and D18-11 both depend on it, and it matters most where
  live data will never exercise an arm.
- **Observed RED first.** Required for D18-13's roadmap-citation refusal, D18-08's candidate-cannot-
  supersede arm, and D18-15's candidate-surface drift.
- **Derived, never written** (CTRL-04, D17-12). D18-07's predicate and the D18-11 status derivation.
- **Where two documents disagree, write the reconciliation down** (D15-14, D15-07, D15-11, D17-01,
  D17-14). This phase owes three: three-versus-four-versus-three gap lists, "representation" versus
  "support", and § 9's "at minimum" versus ROADMAP SC1's "all fourteen".
- **Every plan owns its own wave.** Concurrent pytest is unsafe here — the fixed
  `--basetemp=.pytest-temp` collides across sessions.

### Integration Points and hazards

- **Discovery-token hazard — the one most likely to bite this phase.** Phase 15's
  `demo0_component_discovery.py` matches source-code signatures across `src/`, including
  `applicability_state` (component 3), `EvaluatorRegistry` (4), `collect_repository_evidence` (6),
  and the `aa4_*` module stems (7, 8, 10). **A Phase 18 module that classifies the AA4 surface will
  naturally name those exact stems in its own source** — which is precisely how Phase 16's
  `applicability_state` field silently reclassified an AUTH-04 component. Keep cited identifiers in
  data rather than Python source where possible; the fix, if one is needed, goes on the Phase 18
  side, never in Phase 15's closed module. Guard precedent:
  `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery`. **Run every
  `tests/test_demo0_*.py` after adding a module.**
- New `src/hayes_verify/demo0_*.py` modules are auto-enrolled in the enforced-claim gate (D15-12,
  already widened) and in the line-length regression gate. Ruff-clean long string literals go red
  only in `tests/test_lint_line_length_regression.py` — run it after lint, and lint only the files
  the task edits (T-1-11).
- Outputs go in `generated/demo/`, beside the five artifacts already there. New schemas under
  `schemas/`.
- Phase 19 consumes both matrices for report §§ 10 and 11 and for the summary keys
  `reusable_aa4_components` and `runtime_gaps_to_close` (D19-15). It validates; it does not backfill.
- `git status` in this tree is dominated by unrelated Wave 2D paths. Stage explicit paths on every
  commit; never pass an argument-less `--files`.

</code_context>

<specifics>
## Specific Ideas

- **The favourable answer is the one to distrust.** Every fork in this discussion was taken toward
  the stricter reading: `REUSE_AS_IS` means the bytes work unmodified (D18-06); a published `closed`
  disposition does not carry a gap to `RESOLVED` (D18-09); an authority blocker outranks a
  technical assessment (D18-07). The ledger's value is that each `GENERALIZE` or `PARTIALLY_RESOLVED`
  names exactly what is missing and cites where.
- **A candidate that is absent must still be visible.** D18-16 is the one place in this phase where
  omission would read as a measurement. "Not in this tree" and "does not exist" are different facts,
  and only one of them is true of the two AA4 recovery contracts.
- **Do not let the D8 record be either dismissed or deferred to.** It is a carefully-made published
  finding whose rationale paragraphs are more useful than its disposition values — particularly
  `sealed_blocked_record_persistence`'s capability/scope split, which D18-12 adopts wholesale. The
  error would be reading its four `closed`/`open` values as answers to § 10's three questions.
- **`aa4_github_app_launcher.py` is the hardest row in the phase.** It is network-incapable *by
  design* and issues no token at all, so "validates authorization before token issuance" has no
  code path to inspect. Whether that reads as `RESOLVED` (nothing can leak) or `UNRESOLVED` (the
  capability was never built) is exactly what D18-11's pre-registered criteria must settle *before*
  anyone looks at the answer.

</specifics>

<deferred>
## Deferred Ideas

- **Implementing a correction for any of the three runtime gaps** — spec § 10, *"Do not implement a
  correction during DEMO-0."* Recorded here because this phase's whole output is a list of what is
  missing, which is the most tempting place in the milestone to fix one.
- **Performing D4-15's scope judgement** — a developer ruling, not an agent's. Re-presented at
  Phase 6 GATE-02 and still unperformed. D18-12 records it as unperformed; it does not seek it.
- **Publishing the two AA4 recovery candidate contracts, or the in-tree reviewer-authority
  candidate** — a separate authorized act, not a DEMO-0 deliverable.
- **Fetching the absent candidates over the network** (spec § 3's read-only GitHub option) —
  offered and declined (D18-16), on the no-contact constraints.
- **A mandatory `artifact_kind` field on reuse rows** — offered and declined as a mandate (D18-06);
  available as descriptive metadata at the planner's discretion.
- **Adding a fifth runtime-gap state for governance-blocked** — offered and declined (D18-12);
  `PARTIALLY_RESOLVED` plus a mandatory unperformed-ruling field carries the same information
  without extending a normative vocabulary.
- **An addendum of AA4 artifacts beyond § 9's fourteen** (stream adapters, the portfolio
  certification layer, the D8 closure record itself) — offered and declined (D18-04).
- **Extracting a shared hardened git-reader core** — carried forward unchanged from 15-CONTEXT. The
  tree now holds the pattern three times. A genuine refactor candidate; out of scope in a milestone
  whose thesis is measuring rather than changing.

</deferred>

---

*Phase: 18-AA4 Reuse & Runtime Gap Classification*
*Context gathered: 2026-09-12*
