# Phase 18: AA4 Reuse & Runtime Gap Classification - Research

**Researched:** 2026-09-12
**Domain:** Governance/reconciliation tooling — pure-Python discovery, publication-status
classification, and derived-predicate ledger construction over this repository's own tree (no
external services, no new frameworks).
**Confidence:** HIGH for the reusable module/schema/test shape (verified against the actual Phase
15/16/17 modules this session); MEDIUM/LOW for a few load-bearing points inside `18-CONTEXT.md`'s
own decisions, which this research **measured against the real tree and found to disagree with**
— see `## Critical Finding` immediately below the summary.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

#### Binding § 9's fourteen concepts to artifacts (REUSE-01)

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

#### The reuse yardstick (REUSE-01)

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

#### D8 closure versus § 10 gap status (REUSE-02)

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

#### The checks that make REUSE-02 and REUSE-03 non-vacuous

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

  > **Research note (this session, see `## Critical Finding` above the Summary):** the named real
  > adversary above was run against the actual production classifier this session and observed
  > `UNRESOLVED`/`SOURCE_PATH_GITIGNORED`, not `CANDIDATE` — it is gitignored (`.gitignore:11:
  > generated/`), and `classify_source`'s precedence order checks `ignored` before `not tracked`.
  > A genuine, verified `CANDIDATE` example does exist in the AA4 surface instead:
  > `schemas/aa4_release_approver_authority.schema.json` (untracked, confirmed `?? ` in
  > `git status --porcelain` this session). This decision's literal text is preserved verbatim here
  > per CONTEXT.md's own provenance rules; the discrepancy is flagged, not silently resolved, in
  > `## Critical Finding` and `## Open Questions` above.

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

### Deferred Ideas (OUT OF SCOPE)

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

</user_constraints>

## Summary

Phase 18 adds no new technology. It is the fourth member of a family of pure-Python
`demo0_*` modules (`demo0_component_discovery.py`, `demo0_source_classifier.py`,
`demo0_control_support_matrix.py`, `demo0_execution_path_reconciliation.py`,
`demo0_external_target_criteria.py`) that Phases 15–17 already built, each following the identical
shape: declare a closed vocabulary and a fact table as module-level constants, derive every
answer from AST-walked or git-read facts (never hand-typed), validate the result against a
Draft-2020-12 JSON Schema with `additionalProperties: false`, write it atomically, and gate every
claim with a named pytest function. Phase 18's job is to reuse this shape twice: once for
REUSE-01's fourteen-row component-reuse matrix (extending `demo0_component_discovery`'s
declare/discover/pin pattern with a new table), and once for REUSE-02's three-row runtime-gap
matrix (following `demo0_execution_path_reconciliation`'s derived-answer-with-citations shape).
REUSE-03 is not a third module — it is a test that reuses `demo0_source_classifier`'s existing
`PUBLISHED`/`CANDIDATE`/`ACTIVATED`/`UNRESOLVED` vocabulary and
`eligibility_authority_admission`/`ADMISSIBLE_AUTHORITY_CLASSIFICATIONS` gate, applied to whatever
candidate surface Phase 18 discovers.

The one genuinely new piece of engineering is `D18-07`'s derived precedence predicate (mirroring
`demo0_control_support_matrix`'s `_admission_info`/mode-aware admission and
`demo0_execution_path_reconciliation`'s `ANSWER_PREDICATES`) and `D18-11`'s pre-registered,
mutation-tested runtime-gap criteria (mirroring the same file's `DEMO_READY_ANSWERS` polarity
table and its `test_each_answer_agrees_with_its_evidence`-style non-vacuity legs). Every other
piece — the writer's three-guard shape (schema validate → semantic self-check → atomic
`.tmp` + `os.replace`), the `SCHEMA_PATH`/`DEFAULT_OUTPUT_PATH` constant pair, the
`schemas/demo0_<name>.schema.json` + `tests/test_demo0_<name>.py` /
`test_demo0_<name>_schema.py` / `test_demo0_<name>_mutation_kills.py` triad — is copy-and-scope
from a module already in this tree.

**Primary recommendation:** Do not design new machinery. Build two `demo0_*` modules (or one, per
Claude's Discretion) that import `demo0_component_discovery`, `demo0_source_classifier`, and
`demo0_git_reader` exactly as `demo0_execution_path_reconciliation.py` and
`demo0_external_target_criteria.py` already do, follow their writer/validator/CLI shape verbatim,
and spend the actual engineering effort on the derived predicates (D18-07, D18-11) and the citation
role-typing (D18-13/14), which are this phase's only load-bearing new logic.

## Critical Finding — D18-15's named RED adversary does not classify `CANDIDATE`

`18-CONTEXT.md`'s D18-15 names
`generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json`
as *"the real adversary... not a synthetic fixture"* for REUSE-03's candidate-surface test, and
requires *"Every member must classify `CANDIDATE`."*

**This session ran the actual production classifier against that actual file and it does not.**

```
$ ./.venv/Scripts/python.exe -c "
from pathlib import Path
from hayes_verify.demo0_git_reader import path_git_state
from hayes_verify.demo0_source_classifier import classify_from_git_state
p = 'generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json'
state = path_git_state(p, repository_root=Path('.').resolve())
print(state)
print(classify_from_git_state(p, state))
"
{'path': '...candidate.json', 'exists': True, 'tracked': False, 'modified': False, 'ignored': True, 'provider_error': None}
{'classification': 'UNRESOLVED', 'reason': 'SOURCE_PATH_GITIGNORED', 'facts': {...}}
```

`[VERIFIED: ran hayes_verify.demo0_git_reader.path_git_state + demo0_source_classifier.classify_from_git_state against the real file this session]`

The reason is `.gitignore:11` — a bare `generated/` line with no negation anywhere in the file
`[VERIFIED: .gitignore:11, confirmed via git check-ignore -v -- <path> returning
".gitignore:11:generated/	generated/aa4/d2-reviewer-authority-preparation/..." at exit 0]`.
`demo0_source_classifier.classify_source`'s own precedence order checks `ignored` (row 3) **before**
`not tracked` (row 5) `[VERIFIED: src/hayes_verify/demo0_source_classifier.py:325-402]`, so an
ignored-and-untracked path always lands `UNRESOLVED`/`SOURCE_PATH_GITIGNORED`, never `CANDIDATE`
— by design, per D15-11's own stated purpose (never conflate "unknown" with "candidate").

**This is not a fresh discovery Phase 18 would have to make blind.** Phase 15's own committed
`generated/demo/demo_0_authority_record.json` already recorded exactly this outcome for this exact
path:

```
"component_inventory[14].notes": "Git tracking status of discovered path(s), not
committed/published: generated/aa4/d2-reviewer-authority-preparation/
ems_aa4_release_approver_authority_1.0.0.candidate.json: UNRESOLVED (SOURCE_PATH_GITIGNORED,
via demo0_git_reader.path_git_state + demo0_source_classifier.classify_from_git_state)."
```

`[VERIFIED: generated/demo/demo_0_authority_record.json, component_inventory[14].notes, read this session]`

**A genuine, verified `CANDIDATE` example does exist in the AA4 governed surface**, and is a better
RED adversary than the gitignored file: `schemas/aa4_release_approver_authority.schema.json` — the
*schema itself* (not just component 15's instance) is untracked (`git status --porcelain` shows
`?? schemas/aa4_release_approver_authority.schema.json`) `[VERIFIED: git status --porcelain,
confirmed this session]`, and classifies:

```
{'classification': 'CANDIDATE', 'reason': 'SOURCE_UNTRACKED', ...}
```

`[VERIFIED: ran classify_from_git_state against schemas/aa4_release_approver_authority.schema.json this session]`

**What the planner should do with this, without re-ruling D18-15 unilaterally:**

1. Do not hand-pick the gitignored `.candidate.json` file as the sole RED-observation input for
   REUSE-03's "must classify `CANDIDATE`" leg — it will observe `UNRESOLVED`, not `CANDIDATE`, and
   a plan asserting otherwise will fail its own acceptance criterion the first time it is run
   (exactly the class of unearned-confidence failure CLAUDE.md's threat-model rule exists to catch).
2. Use `schemas/aa4_release_approver_authority.schema.json` (verified `CANDIDATE`/`SOURCE_UNTRACKED`
   this session) as the genuine RED adversary for any leg that needs a real `CANDIDATE` example.
3. Recommend restating D18-15's invariant from *"every member classifies `CANDIDATE`"* to *"no
   member classifies `PUBLISHED` or `ACTIVATED`"* — i.e., every member fails
   `eligibility_authority_admission` (`admitted: False`), which is what REUSE-03 actually requires
   (*"not classified as published authority"*) and is satisfied by a mix of `CANDIDATE` and
   `UNRESOLVED` members without contradiction. D18-16 already treats two `UNRESOLVED` members
   (the absent GitHub-URL contracts) as correct citizens of this same surface — the reframed
   invariant makes the gitignored file a correct, non-contradictory third `UNRESOLVED` member
   instead of a wrong prediction.
4. This is exactly the shape of disagreement `18-CONTEXT.md`'s own Phase Boundary section
   anticipates and pre-authorizes resolving in the artifact: *"If a measurement disagrees with this
   expectation, the measurement wins and the difference is written down."* Treat this the same way
   Phase 18 already treats D18-09's three-vs-four-vs-three gap-list mismatch: write the
   reconciliation into the artifact/decision record rather than silently substituting a different
   file and hoping no one asks why. If the planner or developer wants D18-15 re-worded before
   planning proceeds, that is a `checkpoint:human-verify` question, not something this research or
   an executor may decide unilaterally.

## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| REUSE-01 | All fourteen § 9 AA4 components classified into the six-state vocabulary, each with cited source path + evidence, enforced by an uncited-classification check | `demo0_component_discovery.py`'s declare/discover/pin/six-status shape (verified below) extends directly; `demo0_source_classifier.py` supplies the publication facts every citation needs |
| REUSE-02 | Three named runtime gaps statused from current-repository evidence, with a check proving no status cites the September roadmap as source | `demo0_execution_path_reconciliation.py`'s citation-role/derived-answer shape extends directly; `docs/aa4-d8-corrected-readiness-declaration.md` (tracked) supplies the `named_in`-only D8 evidence; `demo0_external_target_criteria.py`'s `roadmap_document_record`/`eligibility_authority_admission` pattern is the exact precedent for excluding a non-normative, untracked document from the `evidence` role |
| REUSE-03 | AUTH-02's published/candidate distinction applied to the AA4 surface; no AA4 candidate is classified published authority | `demo0_source_classifier.py`'s existing four-state vocabulary and `eligibility_authority_admission` gate is the entire mechanism; see `## Critical Finding` above for the one measured correction needed before a plan asserts a specific RED adversary |

## Architectural Responsibility Map

This repository has no browser/API/CDN tiers — it is a single-package CLI/library written in
Python, plus a generated-artifact + JSON-Schema + pytest governance layer. The template's web tiers are remapped
to this project's actual layers, verified from the modules this session read in full.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Fourteen-component signature discovery (REUSE-01) | Discovery/Analysis layer (`demo0_component_discovery`-shaped module) | Artifact layer (JSON row output) | Mirrors `demo0_component_discovery.discover_all_components` exactly — a pure filesystem/AST walk, never a live service call `[VERIFIED: src/hayes_verify/demo0_component_discovery.py:830-957]` |
| Publication-status citation (all three REUSE requirements) | Discovery/Analysis layer (`demo0_source_classifier`) | — | Already exists; Phase 18 is a consumer, never a re-implementer, per D18-13/14's own instruction ("do not re-derive it") |
| Runtime-gap criteria + derivation (REUSE-02) | Discovery/Analysis layer (new module, `demo0_execution_path_reconciliation`-shaped) | Artifact layer | AST/text facts in, derived answer out — same shape as `_answer_q1`..`_answer_q6` in `demo0_execution_path_reconciliation.py:1228-1263+` `[VERIFIED: read this session]` |
| Schema enforcement | Artifact/Schema layer (`schemas/demo0_*.schema.json`, Draft 2020-12, `additionalProperties: false`) | Test/Enforcement layer | Verified shape: `schemas/demo0_execution_path_reconciliation.schema.json:1-78` `[VERIFIED: read this session]` |
| Non-vacuity / mutation-kill proof (D18-07, D18-11) | Test/Enforcement layer (`tests/test_demo0_*_mutation_kills.py`) | — | Precedent: `tests/test_demo0_control_support_matrix_mutation_kills.py` (`test_every_declared_mutant_is_killed_by_its_named_control`, `test_the_mutation_ledger_matches_the_registry`) `[VERIFIED: grep this session, function names confirmed present]` |
| Discovery-token non-perturbation guard | Test/Enforcement layer | Discovery/Analysis layer | Precedent test `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery` exists verbatim in three sibling test files today `[VERIFIED: tests/test_demo0_control_support_matrix.py:1057-1071, read this session]` |
| Governance/decision record | Planning layer (`.planning/phases/18-.../`) | — | Not code; the reconciliation prose D18-09/D18-10 require |

## Standard Stack

No new external dependency is introduced by this phase. Every module Phase 18 builds imports only
what Phases 15–17 already imported.

### Core (already present, reused unchanged)
| Library | Version (installed) | Purpose | Why Standard Here |
|---------|---------|---------|--------------|
| `jsonschema` | 4.26.0 `[VERIFIED: ./.venv/Scripts/python.exe -c "import jsonschema; ..." this session]` | `Draft202012Validator` for every `schemas/demo0_*.schema.json` | Identical use in `demo0_execution_path_reconciliation.py:49` and `demo0_external_target_criteria.py:43` `[VERIFIED: read this session]` |
| stdlib `ast` | 3.12.10 (venv) | Mechanical closure/fact derivation, never a hand list | Same technique `derive_first_party_closure` and `extract_execution_path_facts` already use `[VERIFIED: demo0_execution_path_reconciliation.py:568-613, 1131-1219]` |
| stdlib `subprocess` (via `demo0_git_reader` only) | — | The one sanctioned git-read route, verb-allowlisted | `ALLOWED_GIT_VERBS = {"status","describe","rev-parse","cat-file","ls-files","check-ignore"}` `[VERIFIED: src/hayes_verify/demo0_git_reader.py:111-113]` |
| stdlib `hashlib`, `json`, `os`, `re`, `argparse` | 3.12.10 | Manifest hashing, JSON I/O, atomic writes, CLI | Identical use across all five existing `demo0_*` modules |

### Supporting (no action needed — do not add)
| Library | Purpose | When to Use |
|---------|---------|-------------|
| n/a | This phase needs no HTTP client, no new schema library, no new test framework | The scope explicitly forbids network contact of any kind (CLAUDE.md § Scope; D18-16) |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Reusing `demo0_source_classifier` | A fresh classifier scoped to "AA4 candidates" only | Rejected by D18-13/14's own text ("do not re-derive it") — a second classifier is exactly the kind of duplicated-rule drift `12-11`'s `_selects_e501` composition and `13-13`'s WR-01 finding both record as this repository's own prior failure mode |
| One combined `demo0_aa4_reuse.py` module for both matrices | Two separate modules, `demo0_component_reuse_matrix.py` + `demo0_runtime_gap_matrix.py` | Left to Claude's Discretion per `18-CONTEXT.md`; either way, the discovery-token hazard guard (below) must run against whichever module(s) exist |

**Installation:** none — no `pip install` is required for this phase.

## Package Legitimacy Audit

**Not applicable.** This phase installs no new external packages. `jsonschema` is already an
installed, imported dependency of three existing `demo0_*` modules in this tree
`[VERIFIED: read this session]`; no legitimacy check is required for an existing, already-used
dependency the phase does not newly introduce.

## Architecture Patterns

### System flow (both new modules, same shape)

```
Declared table (module-level constant, hand-typed from spec § 9 / § 10)
        │
        ▼
Independent discovery / fact extraction  ──►  demo0_component_discovery-style resolver
(filesystem walk, AST walk, or git read)       (REUSE-01)  or  AST-fact extractor
        │                                      (REUSE-02, mirrors _closure_forbidden_reach_fact
        │                                       / _evaluator_fixed_result_fact etc.)
        ▼
demo0_source_classifier.classify_from_git_state   ──►  PUBLISHED / CANDIDATE / ACTIVATED / UNRESOLVED
        │                                               + eligibility_authority_admission (admitted?)
        ▼
Derived predicate (D18-07 precedence order  /  D18-11 pre-registered criteria)
  — never hand-written per row —
        │
        ▼
Row/answer assembly with typed citations (D18-13: evidence / criteria_source / named_in)
        │
        ▼
jsonschema Draft202012Validator  ──►  refuse on schema violation
        │
        ▼
Semantic self-check (mirrors _semantic_contradictions)  ──►  refuse on contradiction
        │
        ▼
Atomic write: .tmp file → os.replace, unlink-on-failure
        │
        ▼
generated/demo/demo_0_component_reuse_matrix.json
generated/demo/demo_0_runtime_gap_matrix.json
```

A reader can trace REUSE-01 end to end: a § 9 phrase enters as a `ComponentDeclaration`-style row,
is independently searched for under `src/`, `schemas/`, `contracts/`, `generated/` (D18-03's
broadened search, unlike the SC4-narrow one Phase 15's own research corrected), the resolved
carrier's git state is classified, D18-06's strict `REUSE_AS_IS` test and D18-07's precedence
predicate turn those facts into one of the six states, and the row is written with its citation.

### Recommended Project Structure
```
src/hayes_verify/
├── demo0_component_reuse_matrix.py       # REUSE-01: fourteen-row DECLARED table + discovery + D18-06/07 predicate
├── demo0_runtime_gap_matrix.py           # REUSE-02: three-row criteria (D18-10/11) + derivation
schemas/
├── demo0_component_reuse_matrix.schema.json
├── demo0_runtime_gap_matrix.schema.json
tests/
├── test_demo0_component_reuse_matrix.py
├── test_demo0_component_reuse_matrix_schema.py
├── test_demo0_component_reuse_matrix_mutation_kills.py
├── test_demo0_runtime_gap_matrix.py
├── test_demo0_runtime_gap_matrix_schema.py
├── test_demo0_runtime_gap_matrix_mutation_kills.py
generated/demo/
├── demo_0_component_reuse_matrix.json
├── demo_0_runtime_gap_matrix.json
```
(Two modules shown per Claude's Discretion default; one combined module is equally valid — see
Alternatives Considered.)

### Pattern 1: Declare, discover independently, pin `==`, fail on drift both ways (D15-15)
**What:** A hand-typed constant table is never compared against a first run of its own discovery
function; the discovery function is run fresh and the two are diffed.
**When to use:** REUSE-01's fourteen § 9 rows.
**Example (the actual precedent, read in full this session):**
```python
# Source: src/hayes_verify/demo0_component_discovery.py:190-449 (DECLARED_COMPONENTS)
DECLARED_COMPONENTS: Final[tuple[ComponentDeclaration, ...]] = (
    ComponentDeclaration(
        spec_item=1,
        spec_phrase="CLI",
        signature_kind="module_symbol",
        signature=Signature(entry_point_script="hayes-verify"),
        cardinality="one",
        declared_paths=("src/hayes_verify/cli.py",),
        folded_into=None,
        notes=(...),
    ),
    # ... 16 more, spec_item 1..17 in order
)
assert len(DECLARED_COMPONENTS) == 17, (
    f"DECLARED_COMPONENTS lost or gained an entry -- found {len(DECLARED_COMPONENTS)}, "
    "expected exactly 17 (spec § 4's own count)"
)
```
`[VERIFIED: src/hayes_verify/demo0_component_discovery.py:190-448, read this session]` — Phase 18's
new table should carry the identical `assert len(DECLARED_COMPONENTS) == 14` guard (D18-04), and
D18-02's per-symbol anchoring (never per-file) for the two colliding pairs.

### Pattern 2: The three-guard writer (schema → semantic contradictions → atomic write)
**What:** Every `write_*` function in this module family validates against its schema first, then
runs a hand-written semantic self-check function returning a list of contradiction strings, then
writes via a `.tmp` file plus `os.replace`, unlinking the temp file on any exception.
**When to use:** Both new artifacts' writers.
**Example:**
```python
# Source: src/hayes_verify/demo0_external_target_criteria.py:533-561
def write_external_target_criteria(record: dict, *, output_path: Path) -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(record), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        raise ExternalTargetCriteriaInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(record)
    if contradictions:
        raise ExternalTargetCriteriaInvalidError(contradictions[0])

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as handle:
            json.dump(record, handle, indent=2, sort_keys=False, ensure_ascii=False)
            handle.write("\n")
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise
```
`[VERIFIED: src/hayes_verify/demo0_external_target_criteria.py:533-561, read this session]`

### Pattern 3: Typed citation roles, never a bare string (D18-13/14, precedent D17-14)
**What:** Every citation is `{"kind": "test" | "source_line", "ref": "..."}`, validated against a
pattern; Phase 18 adds a third role dimension (`evidence` / `criteria_source` / `named_in`) on top.
**Example:**
```python
# Source: src/hayes_verify/demo0_execution_path_reconciliation.py:190-192
CITATION_KINDS: Final[tuple[str, ...]] = ("test", "source_line")
TEST_CITATION_PATTERN: Final[str] = r"^tests/[A-Za-z0-9_]+\.py::test_[a-z0-9_]+$"
SOURCE_LINE_CITATION_PATTERN: Final[str] = r"^[A-Za-z0-9_./-]+:[0-9]+(-[0-9]+)?$"
```
`[VERIFIED: src/hayes_verify/demo0_execution_path_reconciliation.py:190-192, read this session]`
For D18-13's `evidence` role, gate admission through `eligibility_authority_admission`, exactly as
`demo0_external_target_criteria.roadmap_document_record` already gates the roadmap out:
```python
# Source: src/hayes_verify/demo0_external_target_criteria.py:316-335
def roadmap_document_record(*, repository_root: Path) -> dict:
    git_state = path_git_state(ROADMAP_DOCUMENT_PATH, repository_root=repository_root)
    classification = classify_from_git_state(ROADMAP_DOCUMENT_PATH, git_state)
    admission = eligibility_authority_admission(
        classification["classification"], source_path=ROADMAP_DOCUMENT_PATH
    )
    return {
        "path": ROADMAP_DOCUMENT_PATH,
        "classification": classification["classification"],
        "authority_admitted": bool(admission["admitted"]),
        "role": ("non-normative planning context (its own Part 04); cited only as where a "
                 "name appeared, never as evidence (D17-14)"),
    }
```
`[VERIFIED: src/hayes_verify/demo0_external_target_criteria.py:316-335, read this session]` — this
is the *exact* mechanism REUSE-02 needs for the September roadmap
(`EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md`, confirmed present at
repository root, untracked `[VERIFIED: git status --ignored / ls this session — file present,
`??` untracked]`): compute its classification, compute its `authority_admitted` (will be `False`,
since it is untracked), and structurally refuse to let any `evidence`-role citation point at it.

### Pattern 4: Derived, never written (CTRL-04, D17-12) — the shape D18-07 and D18-11 must follow
**What:** A precedence function reads already-classified facts and returns a value; no caller ever
assigns the output field a literal.
**Example (mode-aware admission, the direct precedent for D18-07's authority-outranks-technical-state predicate):**
```python
# Source: src/hayes_verify/demo0_control_support_matrix.py:423-440
def _admission_info(classification: object, *, source_path: str, mode: str) -> dict:
    if mode == PUBLISHED_AUTHORITY_MODE:
        return eligibility_authority_admission(classification, source_path=source_path)
    if mode == CANDIDATE_SHADOW_MODE:
        admitted = classification in {PUBLISHED, ACTIVATED, CANDIDATE}
        refusal_reason = (
            None if admitted else f"CANDIDATE_SHADOW_REFUSED_UNRESOLVED_SOURCE: {source_path}"
        )
        return {"admitted": admitted, "refusal_reason": refusal_reason, ...}
    raise ValueError(f"unknown matrix mode: {mode!r}")
```
`[VERIFIED: src/hayes_verify/demo0_control_support_matrix.py:423-440, read this session]`
**Example (declared answer predicate + polarity table, the direct precedent for D18-11's
pre-registered runtime-gap criteria and D18-12's PARTIALLY_RESOLVED split):**
```python
# Source: src/hayes_verify/demo0_execution_path_reconciliation.py:176-188
ANSWER_VALUES: Final[tuple[str, ...]] = ("YES", "NO", "PARTIAL")
DEMO_READY_ANSWERS: Final[dict[str, str]] = {
    "Q1": "YES", "Q2": "NO", "Q3": "YES", "Q4": "NO", "Q5": "NO", "Q6": "YES",
}
```
`[VERIFIED: src/hayes_verify/demo0_execution_path_reconciliation.py:176-188, read this session]`

### Anti-Patterns to Avoid
- **A second classifier for "AA4-only" candidates.** D18-13/14 forbid it explicitly, and this
  repository has already measured the cost of duplicated-rule drift twice (plan 12-11's
  `_selects_e501`, plan 13-13's WR-01).
- **Comparing a declared table to its own first discovery run.** `test_the_declared_table_is_not_
  derived_from_a_discovery_pass` exists precisely because a self-comparing pin proves nothing
  `[VERIFIED: src/hayes_verify/demo0_component_discovery.py:38-39, docstring cites this exact test]`.
- **A citation with no resolvable `ref`.** Every existing `TEST_CITATION_PATTERN`/`SOURCE_LINE_
  CITATION_PATTERN` is a regex checked at write time, not merely a convention.
- **Treating a `mitigate` threat-model row without a named check as acceptable.** CLAUDE.md's own
  rule (quoted in this repository's own project instructions) — a row needs either a named test/
  command/schema constraint or an `accept` disposition with rationale.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Determining whether a path is git-published, candidate, activated, or unresolved | A fresh classifier keyed off `.candidate.json` filenames or an "AA4-only" heuristic | `demo0_source_classifier.classify_from_git_state` / `classify_source` | Already handles draft-naming precedence, gitignore, activation records, and is the AUTH-02 gate every other Phase 15-17 module routes through — proven by the Critical Finding above, a second ad-hoc heuristic would have silently misclassified the gitignored file as `CANDIDATE` |
| Walking `src/hayes_verify/cli.py`'s import graph or an AA4 module's calls by hand | A hand-maintained module list | `ast.walk` over `ast.Import`/`ast.ImportFrom`, exactly as `derive_first_party_closure` already does | A hand list silently drifts when a module is renamed; the AST walk cannot |
| Reading git tracked/modified/ignored state | A raw `subprocess.run(["git", ...])` call | `demo0_git_reader.path_git_state` (the only sanctioned route, verb-allowlisted to `{status, describe, rev-parse, cat-file, ls-files, check-ignore}`) | `[VERIFIED: src/hayes_verify/demo0_git_reader.py:111-113]` — a fresh subprocess call bypasses `GIT_LITERAL_PATHSPECS`, the `--no-literal-pathspecs` `check-ignore` override, and the repository-relative-path confinement checks this module already hardens |
| Schema validation | Hand-written `if key not in obj: raise` chains | `jsonschema.Draft202012Validator` with `additionalProperties: false` | Every existing `demo0_*.schema.json` already does this; a hand-rolled check will miss an unexpected extra key silently |

**Key insight:** every "hard" problem in this phase (is this path authority? does this closure
reach a forbidden module? is this gap resolved?) already has a working, tested answer in this same
tree from three prior phases. The actual engineering risk is in the two places nothing already
answers: D18-07's precedence-over-technical-state predicate and D18-11's pre-registered runtime-gap
criteria — build those carefully and mutation-test them; reuse everything else verbatim.

## Common Pitfalls

### Pitfall 1: Asserting a specific file classifies `CANDIDATE` without running the classifier against it
**What goes wrong:** A plan or artifact states a RED-observation input and it turns out to observe
`UNRESOLVED` instead, exactly as this research measured for D18-15's named adversary.
**Why it happens:** `generated/` is a blanket `.gitignore` entry with no exceptions
`[VERIFIED: .gitignore:11]`; a file living under it can be simultaneously "the only
`*.candidate.json` in the tree" and "not a `CANDIDATE` under the classifier" if it is untracked
*and* ignored, since `ignored` outranks `not tracked` in `classify_source`'s precedence order.
**How to avoid:** Before writing any plan task that asserts a classification, run
`classify_from_git_state` against the real path and paste the actual output, exactly as this
research did. Never infer a classification from a filename convention (`*.candidate.json`) alone.
**Warning signs:** A plan citing a path under `generated/` as evidence of `CANDIDATE` without
having run `path_git_state` against it first.

### Pitfall 2: The discovery-token hazard (measured twice already in this tree)
**What goes wrong:** A new `demo0_*` module's own source code contains a literal string that
happens to match one of `demo0_component_discovery.DECLARED_COMPONENTS`'s signature tokens (e.g.
`applicability_state`, `EvaluatorRegistry`, an `aa4_*` module stem), which silently reclassifies an
unrelated component from `absent`/`folded-into-sibling` to `found`/`moved`.
**Why it happens:** Phase 16's `applicability_state` field name collided with component 3's
`source_token` signature this way; the actual fix and its guard test are already in the tree.
**How to avoid:** Add the guard test verbatim (confirmed present in three sibling files this
session, `[VERIFIED: tests/test_demo0_control_support_matrix.py:1057-1071]`) to every new test file
this phase adds, and run every `tests/test_demo0_*.py` after adding the module — not just the new
file — exactly as `18-CONTEXT.md`'s own Integration Points section instructs.
**Warning signs:** Component discovery drift observed in an unrelated component (e.g. component 3
or component 9) after adding a Phase 18 module, with no code change to that component's own files.

### Pitfall 3: Citing the D8 record's disposition value as if it answered § 10's question directly
**What goes wrong:** Reading `dedicated_launcher: closed` and `sealed_blocked_record_persistence:
explicitly still open` as if they were § 10's `RESOLVED`/`PARTIALLY_RESOLVED`/`UNRESOLVED`/
`SUPERSEDED` states.
**Why it happens:** The two vocabularies look similar and cover overlapping ground, but D8's four
gaps are not § 10's three gaps (D18-09's own three-vs-four-vs-three measurement) — verified this
session by reading `docs/aa4-d8-corrected-readiness-declaration.md` in full: its own § "The Prior
D8 Gap List, Three Versus Four" states the four-item ROADMAP list is *"a strict decomposition of
the three"* handoff.md items, and none of the four map cleanly onto "mixed typed-source
representation," which has **no** D8 analogue at all `[VERIFIED: docs/aa4-d8-corrected-readiness-declaration.md:32-52, read this session]`.
**How to avoid:** Read the D8 record's *rationale paragraphs*, not its disposition table, and
re-derive each § 10 status from the evidence D8 cites (the named tests
`test_launcher_import_closure_is_allowlisted`, `test_sink_module_is_the_only_writer_in_phase_four`,
etc. `[VERIFIED: docs/aa4-d8-corrected-readiness-declaration.md:112,159, read this session]`) against
§ 10's own wording, not against D8's disposition string.
**Warning signs:** A § 10 status field that is byte-identical in wording to a D8 disposition.

### Pitfall 4: Citing the D8 disposition/gap text without treating `enforcing_evidence` as `named_in`
**What goes wrong:** Treating `docs/aa4-d8-corrected-readiness-declaration.md`'s own prose as
`evidence`-role rather than `named_in`/`criteria_source`-role for a Phase 18 citation.
**Why it happens:** The D8 record is tracked (verified: it appears in `git ls-files` output
alongside `schemas/aa4_d8_closure_record.json`, both tracked, unlike the spec and roadmap) — so it
*could* pass the `evidence` role's `PUBLISHED`-only allowlist. But D18-09 requires each § 10 status
be re-derived from the evidence D8 *cites*, not from D8's own disposition value — the D8 record
itself should be cited as `named_in` for "where the gap was previously named," with the underlying
test names it points at (which are the real evidence) cited separately with `evidence` role.
**How to avoid:** Follow D18-10's citation-role split literally: D8 record and `handoff.md:24` are
`named_in` only, never `evidence`.
**Warning signs:** A runtime-gap row whose only `evidence`-role citation is the D8 record itself.

### Pitfall 5: Forgetting the AST/no-network import-closure discipline on a new module
**What goes wrong:** A new `demo0_*.py` module imports something that reaches a network-capable
module transitively, silently widening the no-contact proof's blast radius.
**Why it happens:** Easy to import a convenience helper from `pilots/` or `evaluator_families/`
without checking its own closure.
**How to avoid:** Import only `demo0_component_discovery`, `demo0_source_classifier`, and
`demo0_git_reader` (already-allowlisted, `subprocess`-confined) — the same three every existing
`demo0_*` module in this family imports. Run the new module's test file under
`-p tests.aa4_suite_netblock`, exactly as `18-CONTEXT.md`'s `NO_CONTACT_CHECKS` constant already
documents `[VERIFIED: src/hayes_verify/demo0_external_target_criteria.py:183-195]`.
**Warning signs:** A new module importing anything outside
`{demo0_component_discovery, demo0_source_classifier, demo0_git_reader}` plus stdlib.

## Code Examples

### Verified precedence-order docstring shape (copy for D18-07/D18-11)
```python
# Source: src/hayes_verify/demo0_source_classifier.py:293-360 (classify_source docstring, abridged)
"""Precedence order, applied top to bottom, first match wins ...
0. Any of the six facts is not exactly a `bool` -- UNRESOLVED / SOURCE_READ_FAILED
1. read_failed -- UNRESOLVED / SOURCE_READ_FAILED
2. not exists -- UNRESOLVED / SOURCE_PATH_ABSENT
3. ignored -- UNRESOLVED / SOURCE_PATH_GITIGNORED
4. draft_named -- CANDIDATE / SOURCE_DRAFT_NAMED
5. not tracked -- CANDIDATE / SOURCE_UNTRACKED
6. modified -- CANDIDATE / SOURCE_TRACKED_BUT_MODIFIED
7. otherwise -- PUBLISHED / SOURCE_COMMITTED_AND_CLEAN (or ACTIVATED per D15-19)
Rows 5, 6 and 7 partition the remaining space with no gap ...
"""
```
`[VERIFIED: src/hayes_verify/demo0_source_classifier.py:305-360, read this session]`

### Verified CLI entry-point shape (copy for both new modules)
```python
# Source: src/hayes_verify/demo0_external_target_criteria.py:569-600 (abridged)
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the ... artifact (...).")
    parser.add_argument("--output", default=None, help="... (default: DEFAULT_OUTPUT_PATH).")
    args = parser.parse_args(argv)
    output_path = Path(args.output) if args.output is not None else DEFAULT_OUTPUT_PATH
    try:
        record = build_external_target_criteria(repository_root=_REPOSITORY_ROOT)
    except ExternalTargetCriteriaRefusedError as exc:
        print(f"...: {exc}", file=sys.stderr)
        return EXIT_CRITERIA_REFUSED
    try:
        write_external_target_criteria(record, output_path=output_path)
    except ExternalTargetCriteriaInvalidError as exc:
        print(f"...: {exc}", file=sys.stderr)
        return EXIT_CRITERIA_INVALID
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```
`[VERIFIED: src/hayes_verify/demo0_external_target_criteria.py:569-600, read this session]`
Reproduction command convention (never a bare `python`, T-1-28):
`./.venv/Scripts/python.exe -m hayes_verify.demo0_<new_module>`.

## State of the Art

Not externally applicable — there is no upstream library version to track. Internally, the
`demo0_*` family has evolved once already in a way Phase 18 should know about: Phase 16 (`16-01`)
and Phase 17 (`17-01`, `17-04`) each added a module to the glob-matched
`_SWEPT_MODULE_STEM_GLOBS = ("portfolio_*.py", "stream_*.py", "demo0_*.py")` enforced-claim gate
without needing to widen the glob itself `[VERIFIED: tests/test_portfolio_enforced_claim_gate.py:99-184,
read this session — the glob was widened once, by Phase 15 plan 15-09 (D15-12), and has
auto-enrolled every demo0_*.py module added since]`. Phase 18's new module(s) are auto-enrolled the
same way; no gate-widening task is needed.

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|---------------|--------|
| Hand list of swept modules | Glob `demo0_*.py` under `_SWEPT_MODULE_STEM_GLOBS` | Phase 15 plan 15-09 (D15-12) | A new Phase 18 module is auto-covered by the enforced-claim gate; no widening task required |
| Bare truthiness guards on empty search results (`if not files: raise`) | Explicit `SEARCH_SPACE_EMPTY`-prefixed `search_error` string, checked not raised | Phase 15 (WR-09 / T-15-183 fix) | Any new resolver Phase 18 writes must return this shape, not `assert`, since assertions are stripped under `-O` |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Module split (one vs. two `demo0_*` modules for REUSE-01/REUSE-02) — left to Claude's Discretion per `18-CONTEXT.md`; this research recommends two, mirroring the one-artifact-per-module precedent of every existing `demo0_*` module | Architecture Patterns, Recommended Project Structure | Low — either way works; a combined module needs both artifacts' constants and writers in one file, which is more to keep straight but not structurally wrong |
| A2 | The recommended reframing of D18-15's invariant ("no member classifies PUBLISHED/ACTIVATED" instead of "every member classifies CANDIDATE") is presented as a research finding, not a ruling — a developer or the planner must decide whether to amend D18-15 or find a different real `CANDIDATE` adversary | Critical Finding | Medium — if unaddressed, a plan task asserting the gitignored file "must classify CANDIDATE" will fail on its own first RED-observation run |
| A3 | No new package needs to be installed — verified `jsonschema` 4.26.0 is already present in the venv this session, and no other new dependency is implied by any of the sixteen decisions | Package Legitimacy Audit | Low — if wrong, the plan-checker or executor would surface a missing-import error immediately, cheaply |

## Open Questions

1. **Does D18-15 need a fresh developer ruling before Phase 18 is planned, or can the planner apply
   the reframing (A2) unilaterally as "Claude's Discretion"?**
   - What we know: D18-15 is a locked decision in `18-CONTEXT.md`, not marked as Claude's
     Discretion; its stated rationale ("Every member must classify CANDIDATE") is measurably false
     for its own named adversary.
   - What's unclear: whether reframing a locked decision's enforcement detail (which invariant the
     test actually checks) while preserving its intent (no candidate is ever published authority)
     counts as implementing the decision or amending it.
   - Recommendation: the planner should flag this explicitly at plan-check time, or route it through
     `/gsd-discuss-phase` as a targeted follow-up question before the plan locks the test's literal
     assertion, per this milestone's own "the measurement wins and the difference is written down"
     principle stated in `18-CONTEXT.md`'s Phase Boundary section.

2. **Is `contracts/authority_candidates/`'s absence (confirmed this session: `ls contracts/
   authority_candidates` errors `No such file or directory`) durable across the plan's own
   execution window, or could an unrelated Wave 2D commit create it mid-phase?**
   - What we know: the directory does not exist today; D18-16 records both named GitHub-URL
     contracts as `UNRESOLVED`/`SOURCE_PATH_ABSENT` on that basis.
   - What's unclear: nothing structurally prevents an unrelated commit from creating the directory
     between planning and execution, which would flip both to a different git state.
   - Recommendation: re-run the absence check immediately before the phase's final full-suite
     verification, not only at plan time — cheap, and matches the "measure, never assume" discipline
     already established.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | every module/test this phase touches | Yes | 3.12.10 `[VERIFIED: ran this session]` | none needed |
| `pytest` (via the venv) | all test execution | Yes | 8.4.2 `[VERIFIED: ran this session]` | none needed |
| `jsonschema` (via the venv) | schema validation | Yes | 4.26.0 `[VERIFIED: ran this session]` | none needed |
| `git` on `PATH` | `demo0_git_reader`'s six allowlisted verbs | Yes | (used successfully this session for `check-ignore`, `ls-files`, `status`) | none needed |
| `tests/aa4_suite_netblock.py` plugin | no-network proof for any new module's test file | Yes — present in tree `[VERIFIED: cited and used by demo0_external_target_criteria.py's own NO_CONTACT_CHECKS constant]` | — | none needed; must be passed explicitly with `-p tests.aa4_suite_netblock`, it is not auto-loaded (`18-CONTEXT.md` § PROJECT.md note) |

**Missing dependencies with no fallback:** none.
**Missing dependencies with fallback:** none — every dependency this phase needs is already
present and already in use by sibling modules in this tree.

## Validation Architecture

`workflow.nyquist_validation` is absent from `.planning/config.json` `[VERIFIED: read this session
— file contains only `workflow.use_worktrees` and `workflow._auto_chain_active`]`, so validation is
treated as enabled per the standing default.

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2, via `./.venv/Scripts/python.exe -m pytest` `[VERIFIED this session]` |
| Config file | none dedicated to this phase — the existing `pytest.ini`/`pyproject.toml` config governs, unchanged |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py tests/test_demo0_runtime_gap_matrix.py --basetemp=.pytest-temp-18` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp-18` (budget per `18-CONTEXT.md`'s carried-forward 8.5–30 min range; run only once, per plan, per the fixed-`--basetemp` collision risk already recorded in project memory) |

### Phase Requirements → Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| REUSE-01 | Fourteen rows classified with cited evidence; no uncited row | unit | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_reuse_matrix.py -x` | ❌ Wave 0 — new file |
| REUSE-01 | Discovery-token non-perturbation of Phase 15's inventory | integration | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_reuse_matrix.py::test_matrix_module_does_not_perturb_phase_fifteen_component_discovery -x` | ❌ Wave 0 — new test, precedent exists in 3 sibling files |
| REUSE-01 | D18-07's precedence predicate is load-bearing on every input | unit (mutation) | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_reuse_matrix_mutation_kills.py -x` | ❌ Wave 0 — new file, precedent `test_demo0_control_support_matrix_mutation_kills.py` |
| REUSE-02 | Each gap statused from evidence, never citing the roadmap | unit | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_runtime_gap_matrix.py -x` | ❌ Wave 0 — new file |
| REUSE-02 | D18-11's criteria are load-bearing (mutation-tested) | unit (mutation) | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_runtime_gap_matrix_mutation_kills.py -x` | ❌ Wave 0 — new file |
| REUSE-02 | No `evidence`-role citation classifies other than `PUBLISHED` | unit | new test in the same file, mirroring `test_no_network_import_in_the_external_target_criteria_module`'s "prove the refusal fires" shape | ❌ Wave 0 |
| REUSE-03 | No AA4 candidate/proposed artifact reaches published-authority position | unit | new test, RED-observed against the *corrected* adversary (`schemas/aa4_release_approver_authority.schema.json`, verified `CANDIDATE` this session) | ❌ Wave 0 |
| REUSE-01/02/03 | Both schemas reject a near-miss / missing-key instance | schema (negative control) | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_reuse_matrix_schema.py tests/test_demo0_runtime_gap_matrix_schema.py -x` | ❌ Wave 0 — precedent `tests/test_demo0_authority_record_schema.py` |

### Sampling Rate
- **Per task commit:** the quick run command above, scoped to the two new test files.
- **Per wave merge:** full `tests/test_demo0_*.py` sweep (all now-nine-or-ten files), per
  `18-CONTEXT.md`'s own instruction to "always run every `tests/test_demo0_*.py` after adding one."
- **Phase gate:** one full-suite run before `/gsd-verify-work`, budgeted per the carried 8.5–30 min
  range; do not run a second full suite concurrently (fixed `--basetemp` collision, recorded in
  project memory).

### Wave 0 Gaps
- [ ] `tests/test_demo0_component_reuse_matrix.py` — covers REUSE-01
- [ ] `tests/test_demo0_component_reuse_matrix_schema.py` — covers REUSE-01's schema enforcement
- [ ] `tests/test_demo0_component_reuse_matrix_mutation_kills.py` — covers D18-07's predicate
- [ ] `tests/test_demo0_runtime_gap_matrix.py` — covers REUSE-02, REUSE-03
- [ ] `tests/test_demo0_runtime_gap_matrix_schema.py` — covers REUSE-02's schema enforcement
- [ ] `tests/test_demo0_runtime_gap_matrix_mutation_kills.py` — covers D18-11's criteria
- [ ] `schemas/demo0_component_reuse_matrix.schema.json` — new schema
- [ ] `schemas/demo0_runtime_gap_matrix.schema.json` — new schema
- [ ] Framework install: none — pytest, jsonschema already present

## Security Domain

`security_enforcement` is not present in `.planning/config.json`, so treated as enabled per the
standing default. This phase is a read-only analysis/classification tool over the local repository;
most ASVS categories that apply to network-facing applications do not apply here. What does apply
is CLAUDE.md's own project-specific threat-model rule (a `mitigate` row must name an executable
check) and the standing no-contact/no-write scope constraints.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V1 Architecture (governed-stop-never-inferred-pass) | Yes | Every derived predicate (D18-07, D18-11) must be a pure function of already-classified facts, never a hand-written literal — mirrors `demo0_control_support_matrix._admission_info` / `demo0_execution_path_reconciliation`'s answer predicates |
| V5 Input Validation | Yes | `jsonschema.Draft202012Validator` with `additionalProperties: false` on both new schemas |
| V7 Error Handling / fail-closed | Yes | `demo0_source_classifier`'s row-0 non-`bool` guard and `demo0_git_reader`'s three-way `check-ignore` exit-code handling — reused unchanged, never re-implemented |
| V12 File/path handling | Yes | `demo0_git_reader`'s repository-relative, `..`-escape, NUL-byte, and canonical-path checks — reused unchanged for every new citation's path |
| V2/V3/V4 (auth, session, access control) | No | This phase performs no authentication, session, or live access-control decision — it is a static classification of already-committed evidence |

### Known Threat Patterns for this stack
| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| A `CANDIDATE`/untracked artifact silently treated as published authority | Tampering/Repudiation | `eligibility_authority_admission` gate, reused unchanged; REUSE-03's named test (see Critical Finding for the corrected RED adversary) |
| A non-normative document (the September roadmap) cited as `evidence` | Repudiation | D18-13's role-typed citations, `evidence` role allowlisted to `PUBLISHED` only via `demo0_source_classifier` |
| A new module widening the no-network import closure | Elevation of Privilege (scope) | Import only the three already-allowlisted `demo0_*` modules; run under `-p tests.aa4_suite_netblock` |
| A discovery-token collision silently reclassifying an unrelated Phase 15 component | Tampering (of an unrelated ledger) | The discovery-token non-perturbation guard test (Pitfall 2), copied verbatim into the new test file |
| An agent auto-approving or fabricating D4-15's unperformed checkpoint ruling | Repudiation | CLAUDE.md § Human checkpoints — D18-12 requires naming the ruling as unperformed, never inferring one |

## Sources

### Primary (HIGH confidence — read or executed in full this session)
- `src/hayes_verify/demo0_source_classifier.py` — full read
- `src/hayes_verify/demo0_component_discovery.py` — full read
- `src/hayes_verify/demo0_execution_path_reconciliation.py` — partial read (first ~1260 of 1931 lines; sufficient to confirm the module shape, AST-fact pattern, and answer predicates)
- `src/hayes_verify/demo0_external_target_criteria.py` — full read
- `src/hayes_verify/demo0_git_reader.py` — targeted grep + read of `path_git_state`/`_check_ignore_state`
- `src/hayes_verify/demo0_control_support_matrix.py` — targeted grep of mode/admission/mutation-kill sections
- `docs/aa4-d8-corrected-readiness-declaration.md` — full read
- `schemas/demo0_execution_path_reconciliation.schema.json` — partial read (first 80 lines)
- Live execution of `classify_from_git_state`/`path_git_state` against real repository paths this session (the Critical Finding)
- `generated/demo/demo_0_authority_record.json` — queried programmatically this session
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CONTEXT.md` — full read
- `.planning/REQUIREMENTS.md`, `.planning/STATE.md` (first 309 lines), `.planning/config.json` — read this session

### Secondary (MEDIUM confidence)
- `tests/test_portfolio_enforced_claim_gate.py`, `tests/test_demo0_control_support_matrix.py` (targeted grep, function bodies partially read)
- `tests/test_demo0_control_support_matrix_mutation_kills.py` (grep of test function names only)

### Tertiary (LOW confidence — not independently re-verified this session, carried from CONTEXT.md)
- The exact contents of `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` §§ 9, 10, 12, 13 (untracked; cited verbatim in `18-CONTEXT.md` but not independently re-opened this session)
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CONTEXT.md`'s D19-15 (cited via `18-CONTEXT.md`, not independently re-opened this session)

## Metadata

**Confidence breakdown:**
- Standard stack / reusable module shape: HIGH — every pattern cited above was read or executed against the real files this session, not inferred from documentation
- Architecture (module/schema/test triad): HIGH — five sibling modules already exist and were inspected directly
- The D18-15 candidate-classification claim: LOW as stated in `18-CONTEXT.md`, corrected to HIGH by this session's direct execution against the real tree (see Critical Finding)
- Pitfalls: HIGH — three of five are measured this session (D18-15's classification, the D8 gap-list mismatch, the discovery-token guard's existing precedent); two are carried forward from `18-CONTEXT.md`'s own prior-phase measurements

**Research date:** 2026-09-12
**Valid until:** Until the next commit touches `.gitignore`, `generated/aa4/`, or
`schemas/aa4_release_approver_authority.schema.json`'s tracking status — the Critical Finding is a
point-in-time git-state measurement, not a stable fact about the spec. Re-run the reproduction
command in the Critical Finding immediately before the plan's own RED-observation task, not only at
research time.
