# Phase 23: Supported-Control Profile & Its Approval Gate - Context

**Gathered:** 2026-09-19
**Status:** Ready for planning
**Mode:** `/gsd-discuss-phase 23 --auto`, run by a subagent the orchestrator dispatched

**Who decided what.** This document has three kinds of content. Keep them apart. Never cite one as
another.

1. **Developer rulings.** These are quoted verbatim with their provenance, and they are never
   paraphrased or re-opened. They are collected in the "Developer rulings that bind this phase"
   section.
2. **Agent decisions (D23-01..D23-26).** Each was made in `--auto` mode by picking the recommended
   option for its gray area. They are made under the developer's standing ruling that Phase 23 is
   discussed, planned and executed unattended **up to** its blocking gate. **None of them is a
   developer ruling.** A planner may revise one on better evidence, but must say so in writing. No
   plan may cite one as the developer's decision.
3. **Items left for the developer.** These are listed in "Open for the developer". No agent decides
   them, and no agent pre-fills them.

**What this document does not do.** It selects no control as approved, and it does not decide what
the developer will rule at the Phase 23 checkpoint. It designs the gate; it does not pre-decide the
gate. It proposes no target count for the profile (DEMO-0 spec § 7: "Do not select a target number
of controls in advance.").

<domain>
## Phase Boundary

**Goal (ROADMAP § Phase 23).** Derive a bounded candidate supported-control profile per control
from the developer-confirmed EMS pin. Write every EMS-side authority gap as a request, never as a
value Hayes sets. Only a developer-approved profile can be consumed by any later phase.

**Requirements:** PROFILE-01, PROFILE-02, PROFILE-03, PROFILE-04.

**Success criteria (verbatim from ROADMAP.md § Phase 23):**
1. The ten DEMO-0 eligibility conditions are re-derived per control against the developer-confirmed
   EMS pin, producing a per-control condition map that uses DEMO-0's matrix only as a cross-check,
   never as authority.
2. A bounded candidate profile, naming the failing conditions of every excluded control, is put to
   the developer at a human checkpoint; a check proves only a developer-approved profile can be
   consumed by Phase 24 onward, and the checkpoint is never auto-approved.
3. Every EMS-side authority gap blocking a candidate control is written as a request to EMS
   governance naming the control, the condition, the missing authority and the evidence, and a
   named check proves Hayes writes nothing to `../ems`.
4. A control in the approved scope whose authority does not arrive resolves `UNSUPPORTED` or
   `HUMAN_REVIEW` in every run, proven never inferred by a named test.

**Criterion 2 is a BLOCKING human checkpoint.** It is the phase's single stop. Phase 23 runs
unattended up to it, presents the candidate profile, and stops for the developer's own ruling. The
checkpoint is never auto-approved: not by `workflow.auto_advance`, not by
`workflow._auto_chain_active`, not by `workflow.human_verify_mode`, and not by the standing
unattended ruling, which says to stop *at* this gate. An agent may prepare the candidate and a
recommendation. It may not rule, and it may not record a ruling that was not given.

**Out of this phase.** Target resolution and fixture acquisition (Phase 24). Collector and
evaluator implementation (Phase 25). The assessment package and entry point (Phase 26). Naming any
target (Phase 27, start ruling Q2). Anything live (CLAUDE.md § Scope). Any write to `../ems`.

</domain>

<decisions>
## Developer rulings that bind this phase (verbatim, never re-opened)

These are quoted from their committed records. Nothing in this section is an agent decision.

- **Start ruling Q3, the supported-control profile** (`.planning/v4.0-MILESTONE-START-RULINGS.md`
  § Question 3, 2026-09-15; asked by the orchestrator's own AskUserQuestion, no subagent relay).
  Selected, verbatim: **`Bounded set, EMS asks (Recommended)`**. The option as offered read: "a
  first phase maps the ten conditions per control and proposes a small candidate profile for
  developer approval; EMS-side gaps become written requests to EMS governance, never values set by
  Hayes; controls whose authority does not arrive resolve UNSUPPORTED or HUMAN_REVIEW in the run".
  The option was the orchestrator's recommendation; selecting it is the developer's ruling.
- **Start ruling Q2, target selection.** Selected, verbatim: **`Name it at a human gate
  (Recommended)`**. No target is named, contacted or authorized in v4.0.
- **Start ruling Q12, the EMS commit pin.** Selected, verbatim: **`Re-measure, you confirm
  (Recommended)`**.
- **Contracts review D1, the EMS commit pin**
  (`.planning/phases/21-contracts-the-contracts-review-gate/21-CHECKPOINT-CONTRACTS-REVIEW.md` § D1,
  2026-09-17, orchestrator's own AskUserQuestion, not relayed). Option selected, verbatim: "A1 — Pin
  re-measured HEAD (Recommended)". The pinned commit is
  `62a8955dc28d9458cd1167fad314926e057c31fc`, per `21-DECISION-RECORD.md` § D1. It is
  `CONFIRMED_EMS_PIN` in `src/hayes_verify/demo1a_applicability_resolution.py`.
- **Contracts review C2, the supported-control profile contract and its consumption gate** (same
  record § C2). Option selected, verbatim: "Approve". This approves
  `schemas/demo1a_supported_control_profile.schema.json` and
  `src/hayes_verify/demo1a_profile_consumption_gate.py` as they stood.
- **Contracts review D2..D7** (same record). They were selected verbatim as "A1 — fixture: prefix
  (Recommended)", "A1 — Exact pointer set (Recommended)", "A1 — tests/fixtures + evidence/
  (Recommended)", "A1 — Reference no bundle (Recommended)", "A1 — Draw on no row (Recommended)" and
  "A1 — sort_keys=True form (Recommended)". **D6 was asked about the contracts only.** Phase 22
  (D22-05) declined to widen it to implementation, and this phase does the same.
- **D22-07** (`22-CONTEXT.md`, 2026-09-18, orchestrator's own AskUserQuestion, not relayed). Option
  selected, verbatim: "Build it; unresolved is the honest result". The C1-approved target contract
  is not re-opened. "A later phase that finds itself wanting to change this must ask the developer
  afresh; this ruling authorises building, not re-opening."
- **D22-08** (same record). Option selected, verbatim: "Throwaway fixture proving reachability".
- **Standing unattended ruling, 2026-09-17**, cited as recorded in `22-CONTEXT.md`'s preamble:
  phases 22, 24, 25 and 26 run unattended, and execution stops only at the blocking human gates in
  Phase 23 and Phase 27. **Its 2026-09-18 refinement** is known to this subagent only through the
  project memory file `unattended-stop-only-at-blocking-gates.md` and `.planning/STATE.md` line 47.
  It is not in a committed verbatim ruling record. The memory file quotes the developer as: "if you
  get through 22 and the verifications and audits, start 23 via same automated procedure". It is
  cited here as relayed, and its only effect is to authorise starting Phase 23 unattended. It does
  not reach the checkpoint.

## Agent decisions (made under --auto; none is a developer ruling)

### Area A — Where each condition's facts come from (PROFILE-01, criterion 1)

- **D23-01: The derivation binds `CONFIRMED_EMS_PIN` and refuses any other EMS commit.** This is
  carried forward as a locked requirement. The Phase 22 verifier's Info note
  (`22-VERIFICATION.md` § Info) says: `resolve_control_applicability` and `resolve_every_control`
  "read from whichever `ems_commit` the caller passes … the resolver does not refuse a different
  commit, and no `src/` caller exists yet. The first consumer is Phase 23 … That phase should pass
  `CONFIRMED_EMS_PIN`, or refuse any other commit, with a named test."
  Phase 23's condition-map entry point takes no free EMS commit. It uses `CONFIRMED_EMS_PIN`, or it
  raises on any other value before any git read. It is enforced by a named test the first plan
  creates, e.g. `test_the_condition_map_refuses_an_ems_commit_other_than_the_confirmed_pin`. That
  test needs a load-bearing leg that fails when the refusal is neutralised. D22-08's synthetic
  reachability still needs non-pin commits, so synthetic legs drive a lower-level pure function
  over already-read sources. They never use a pin-bypass parameter on the git-reading entry point.
  — **Reversibility:** costly — every Phase 24-26 consumer inherits the binding.
- **D23-02: Condition 2 comes only from Phase 22's resolver.** It is `resolve_every_control` at
  `CONFIRMED_EMS_PIN`, and the resolver's `code` and `applicability_rule_citations` are carried
  into the map. DEMO-0's `_evaluate_applicability_condition` is not used, because the ROADMAP says
  the applicability resolver "feeds the profile's condition 2". **Honest consequence, carried from
  D22-07:** against the real pin, every control resolves `APPLICABILITY_UNRESOLVED`. The measured
  code is `EMS_NOT_APPLICABLE_RULE_ABSENT` for all 80 (22-VERIFICATION truth 4). So condition 2
  cannot be demonstrated for any control from EMS authority as it stands. The condition map and
  the candidate profile must state this outright. Neither may infer, default or paper over it. The
  map's condition-2 figure must be read from the resolver at run time, never written as a constant.
- **D23-03: EMS-side facts come from committed objects at the pin only.** These are conditions 1
  and 3, and the EMS half of any other condition. They are read through `demo1a_git_reader`'s
  unwidened four verbs, with admission delegated to the unmodified AUTH-02
  `demo0_source_classifier`, exactly as D22-01 does. DEMO-0's loaders read `../ems`'s **working
  tree** for classification (22-CONTEXT, "What the codebase already provides"), so they are not
  reused for any EMS read.
- **D23-04: Hayes-side facts come from committed Hayes objects only.** These are conditions 4, 5
  and 7-10: registry, evaluator code and named tests. They are read at a caller-named Hayes commit,
  never from untracked files. The evaluator registry module and several evaluator families exist
  here only as **untracked** Wave 2D files (start rulings addendum Q7-Q8, "Evaluator code"), so
  they are not admitted. Conditions resting on them are recorded NOT_DEMONSTRATED or FAILED with
  that reason; they are not quietly counted. The origin/main copies are not drawn on either
  (D23-26).
- **D23-05: Condition 6 is owned by the Phase 27 gate.** Condition 6 is "required technology is
  supported for the intended demo target class". v4.0 names no target and no target class (start
  ruling Q2). Condition 6 is therefore NOT_DEMONSTRATED for every control, with a distinct reason
  naming the Phase 27 gate as the only place a target is named. It is neither an EMS request nor a
  Hayes build gap, and the map must not blur those.
- **D23-06: DEMO-0 is a cross-check only, and that is proven.** The derivation module never reads
  `generated/demo/demo_0_control_support_matrix.json`. That is enforced by a named AST or import
  test over the Phase 23 derivation module, plus a planted-read negative leg. A separate cross-check
  artifact compares the map with DEMO-0 per control and per condition. It records and explains
  every disagreement and never resolves one toward DEMO-0. DEMO-0 artifacts stay byte-unchanged,
  enforced by the existing `tests/test_demo1a_demo0_byte_unchanged.py`. DEMO-0 modules may be
  **imported** only for evaluator functions that are pure over a sources mapping. The researcher
  measures which of the `_evaluate_*` functions qualify. No DEMO-0 module is modified.
- **D23-07: Every non-demonstrated condition gets exactly one owner.** The owner comes from a closed
  vocabulary: EMS authority (becomes a request), Hayes build (Phase 24-26 scope), or target gate
  (Phase 27). A named test proves that every non-DEMONSTRATED cell in the map has exactly one owner
  and that the vocabulary is closed.

### Area B — How the candidate is bounded (PROFILE-02, criterion 2)

- **D23-08: The candidate rule is mechanical and pre-registered, but its outcome is not
  pre-decided.** This phase fixes only the constraints on the membership rule:
  - It is written down, as a named function, before the map is computed over the real data.
  - It is mechanical: the same map always gives the same candidate set.
  - It fixes no count in advance.
  - It takes no input from DEMO-0's matrix, from origin/main's 46/34 capability figures, or from any
    candidate or working-tree source.
  - Every excluded control names **every** failing or non-demonstrated condition, with its owner.
    Naming only the first is not enough.

  The rule itself is presented at the checkpoint as part of what the developer rules on. Which
  controls it admits is measured, not chosen here. The planner states the concrete rule in
  RESEARCH/PLAN, along with the measured population it yields. The obvious shape is: admit a control
  when every blocker is owned by EMS authority or the target gate, or by Hayes build work already
  inside Phase 24-26's scoped requirements. That shape is a starting recommendation only.
- **D23-09: An empty candidate is reported, never padded.** The profile schema requires `controls`
  `minItems: 1`. If the rule admits zero controls, no schema-valid profile can exist. The plan must
  not add a control to satisfy the schema. The candidate record then states zero, the checkpoint
  still happens, and what follows is the developer's call (see "Open for the developer").
- **D23-10: The candidate is a record, not a profile.** A candidate has no approval, so it cannot be
  a schema-valid profile: the schema requires `approval`, and the Phase 21 gate refuses
  `PROFILE_APPROVAL_ABSENT`. The candidate is written as its own committed record at a non-ignored
  path. `docs/demo1a/` follows the Phase 20 precedent; `generated/` is ignored and cannot classify
  as a candidate source. The candidate record carries the canonical digest (D7's `sort_keys=True`
  form) of the exact `controls` array proposed. The approved profile is produced only after the
  ruling, as a mechanical projection of the candidate restricted to what the ruling approved.
  D23-16 is what proves the projection equals what was ruled.

### Area C — Profile field values EMS does not supply

- **D23-11: `control_version` has no EMS source, and that is recorded.** Measured 2026-09-19 at the
  pin: `registry/control_catalog.yaml` carries only a catalog-level `version: 2A-1.0`. That value
  is not a semantic version, and no per-control version exists. The schema requires a
  `semantic_version` per profiled control. The candidate must not invent one silently. The gap is
  written as an EMS request. How the approved profile fills the field is put to the developer as
  its own checkpoint item (see "Open for the developer").
- **D23-12: Evidence-source classes are a small closed vocabulary with a stated source.** The schema
  leaves the values to Phase 23. Each declared class names the EMS source text it maps from, which
  is the catalog's `evidence_authority` at the pin. The vocabulary describes evidence *kinds*, not
  acquisition rights: v4.0 stays fixture-only (the D2 `fixture:` marker, ACQUIRE-03), and DEMO-1B's
  classes are approved only at the Phase 27 gate. No class is taken from origin/main or from the
  DEMO-0 matrix.
- **D23-13: Collector and evaluator ids are forward declarations.** `collector_id` and
  `evaluator_id` are Hayes-owned binding ids in a namespace distinct from the fixture profile's
  `fixture.` ids. Phase 25 implements them. A binding with no committed implementation shows up in
  the map as condition 4/5 non-demonstrated, owned by Hayes build. No id may contain a banned
  discovery token (D23-22).
- **D23-14: `when_authority_absent` defaults to `UNSUPPORTED`.** A control gets
  `HUMAN_REVIEW_REQUIRED` only where EMS authority at the pin itself calls for human judgement for
  that control, and the source is cited. The value is never chosen to make a control's outcome look
  better. `human_review_triggers` are closed condition codes, each with its source. Both are
  presented for approval as part of the profile.

### Area D — The approval gate and its enforcement (PROFILE-02, criterion 2)

- **D23-15: The checkpoint mirrors 21-08's mechanics.**
  - A plan carries a `checkpoint:human-verify gate="blocking"` task. The executor that reaches it
    halts and returns. It does not call AskUserQuestion, and it does not write the record.
  - An executor writes a skeleton record,
    `.planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md`,
    with every item `NOT YET ASKED` or `NOT YET RULED`. The material goes in a separate review
    packet.
  - The **orchestrator**, never a subagent, asks each item through its own AskUserQuestion in the
    main session. It writes each `### Developer Ruling` section verbatim, with a provenance line.
  - The record is committed alone, before any tracking file is touched.
  - A partial ruling closes only what it covers, and approval of the remainder is never inferred.
  - Every item is asked separately. The planner fixes the item list, which at minimum is: the
    membership rule and candidate set, `control_version` fill, the evidence-source class
    vocabulary, and the `when_authority_absent` and `human_review_triggers` assignments. The
    approving option for each item is pinned in the plan's objective, never restated in the record.
- **D23-16: The ruling is bound to the profile's content.** This closes T-21-18 and strengthens
  T-21-98. The Phase 21 gate proves only that *a* ruling was recorded. It never reads what the
  ruling says, which is the accepted row T-21-18: "Phase 23's profile approval gate (PROFILE-02)
  owns content, and must close this with its own named check" (`21-02-PLAN.md` threat register).
  Phase 23 closes it mechanically, without interpreting prose:
  - The membership question as asked carries the candidate `controls` digest.
  - A **new** Phase 23 approval-gate module composes `profile_consumption_refusal` unchanged. On top
    of it, the module refuses when any of these holds:
    - the cited record's ruling section for the membership item does not select the pinned
      approving option verbatim;
    - the digest in that item's question does not equal the canonical digest of the profile's
      `controls`;
    - `ems_pin.ems_commit` is not `CONFIRMED_EMS_PIN`. The Phase 21 gate does not check the pin;
      `profile_semantic_problems` has no pin check.

  Each refusal has a named test and a load-bearing leg, and each is bound through a
  `CAPABILITY_CONTROL_GATES`-style AST check. The planner names the tests.
- **D23-17: The Phase 21 contract and gate stay byte-unchanged.**
  `schemas/demo1a_supported_control_profile.schema.json`, `schemas/demo1a_contract_defs.schema.json`
  and `src/hayes_verify/demo1a_profile_consumption_gate.py` were approved at C2. Changing them
  would re-open an approved contract, which D22-07's wording forbids without a fresh developer
  question. Enforced by `git diff --quiet` over those paths, which must exit 0, in every task's
  acceptance criteria, plus a named test pinning their blob ids. New refusal codes live only in the
  new module.
- **D23-18: "Only an approved profile is consumed by Phase 24 onward" is proven two ways.**
  - (a) A standing named test sweeps every `src/hayes_verify/demo1a_*.py`. Any module that loads a
    supported-control profile, or names the approved-profile path, must do so only through the
    Phase 23 approval gate. The test works by AST, not substring, and has a planted-consumer
    negative leg. It fires the moment Phase 24 adds a consumer that bypasses the gate.
  - (b) An ancestry check in the D21-12 pattern: every commit touching a Phase 24-27 path descends
    from the Phase 23 ruling-record commit. It is decided by `is_ancestor` alone, never by
    timestamps.

  `demo1a_checkpoint_ancestry.py` pins a 22-27 pattern and must not be modified. The planner either
  reuses its caller-supplied `ruling_commit` functions with a new Phase 24-27 path predicate in a
  new module, or states why not.
- **D23-19: A fixture-approved profile can never pass.** This is already enforced by
  `PROFILE_APPROVAL_IS_FIXTURE_MARKER` and its tests. Phase 23 adds a test that the approved-profile
  path, once written, carries `DEVELOPER_RULING_RECORD` citing the Phase 23 record. Before the
  ruling, the test asserts that no approved profile exists. It never asserts an approval that has
  not happened.

### Area E — EMS authority requests and the ../ems boundary (PROFILE-03, criterion 3)

- **D23-20: One request row per control and condition, grouped by gap.** The register is a
  committed Hayes-side record under `docs/demo1a/`. Each row names the control, the condition, the
  missing authority and the evidence, with the evidence cited as EMS commit, path and blob. Rows
  with an identical gap share a request id, so EMS governance sees distinct asks rather than 80
  copies. **The condition-2 rows must state the D22-07 fact in full.** Resolving applicability
  needs EMS rules that do not exist at the pin. It *also* needs eight classification inputs, which
  are production, internet_exposed, contains_customer_data, ai_enabled, owner, tier,
  service_criticality and data_classification. The C1-approved target contract cannot carry those
  (`additionalProperties: false`). That second half is a Hayes-side contract fact, not an EMS ask.
  It is recorded as such and not re-opened. A request is a written ask, and Hayes sets no EMS value
  anywhere.
- **D23-21: Hayes writes nothing to `../ems`, proven two ways.**
  - (a) A named AST test over every new Phase 23 module asserts three things: no `subprocess`
    import; no write-capable call (`open` in a write mode, `write_text`, `write_bytes`, `os`
    mutation, `shutil`); and git access only through `demo1a_git_reader`, whose
    `ALLOWED_GIT_VERBS` stays the four read verbs.
  - (b) Each task's acceptance criteria compare `git -C ../ems rev-parse HEAD` against the pin.
    They also compare the **sha256 of the full output** of `git --no-optional-locks -C ../ems status
    --porcelain` against a value the orchestrator pre-registers before Wave 1. Measured today:
    HEAD equals the pin, 116 lines, EXIT=0.

  Point (b) closes the residual that 22-SECURITY.md recorded for its count-based rows, "a count of
  116 cannot see a content change inside an already-dirty path", at least for status-visible
  changes. Transmitting the requests to EMS governance is not Hayes's act (see "Open for the
  developer").

### Area F — The never-inferred fallback (PROFILE-04, criterion 4)

- **D23-22: One pure function decides the outcome when authority is absent.** It maps (a profiled
  control, an authority-absent reason) to that control's `when_authority_absent`. A named test runs
  it over every in-scope control and every authority-absent reason. The test proves the outcome is
  always `UNSUPPORTED` or `HUMAN_REVIEW_REQUIRED` (the schema's `unresolved_fallback_outcome`),
  never PASS, FAIL, NOT_APPLICABLE or any other token. Non-vacuity: a D22-08-style synthetic
  authority-present case must reach a different branch, so the function is not constant. It is
  registered in a `CAPABILITY_CONTROL_GATES` tuple. A standing AST test requires every later
  `demo1a_*` module that assigns a per-control outcome to route the absent-authority case through
  it, with a planted-bypass negative leg. "In every run" holds because the function is a
  deterministic function of the profile and the authority state. Phase 26's replay test covers the
  package level.
- **Naming constraint for this area and every new name in the phase.** New module names, field
  names and schema `$id`s avoid `applicability_state`, `run_evaluation`, `EvaluatorRegistry`,
  `collect_repository_evidence` and `live_evaluat`. No new schema `$id` contains `result` or
  `evidence` (D22-03; memory: the Phase 15 discovery token collision). After adding any module or
  schema, run `tests/test_demo0_*.py` and `tests/test_demo1a_reconciliation.py` in full.

### Area G — Phase governance

- **D23-23: The first plan creates the Phase 23 governance sweep.** It is
  `tests/test_demo1a_phase23_governance.py`, the same shape as the Phase 22 sweep. It imports the
  shared detectors from `test_demo0_phase_governance` rather than reimplementing them, and covers
  every `23-*.md`. It has an empty exclusion set, asserted empty, and reach legs that observe the
  scanner over a constructed directory, not the IN-06 subtract-a-name pattern. It also has a
  zero-CR-byte assertion. This CONTEXT.md was written LF-only, with no control or line-separator
  characters, and was checked against those detectors before hand-off.
- **D23-24: Every threat-model row obeys CLAUDE.md § Threat models.** Every `mitigate` row names an
  existing or same-plan-created executable check. The orchestrator audits every row by script, not
  a sample (memory: the plan-checker samples threat rows). Accepting a risk rated high or above is
  the developer's call. The orchestrator does not accept it.
- **D23-25: The repository overrides carry unchanged.** These are `21-01-PLAN.md` § Repository
  overrides, as Phase 22 carried them:
  - the bound interpreter `./.venv/Scripts/python.exe`;
  - the protected worktree, with no forbidden git undo and the hand-revert path named in dispatch
    prompts;
  - explicit-path commits, with no tracking helpers (`state.*`, `roadmap.*`, `requirements.*`,
    `phase.complete`);
  - one pytest process at a time, with no `--basetemp`;
  - every long run in the background;
  - the DEMO-0 regression after any module or schema change;
  - the full `tests/test_demo1a_*.py` glob at plan end;
  - RED records appended, never reflowed;
  - "measurement wins over a pre-registered literal".
- **D23-26: No origin/main row is drawn on.** Each considered row is recorded with the reason. This
  is the agent's own decision, on the same grounds as D22-05, and not an extension of D6. The
  nearest rows are `schemas/effective_applicability_snapshot.schema.json` (final_state **adapt**,
  per the correction in 22-CONTEXT) and the onboarding capability inventory's 46/34 figures, which
  carry no authority (start rulings Q7-Q8). Drawing on any row is a fresh developer question.

### Claude's Discretion

The planner and researcher decide:
- module and file names, within the D23-22 naming constraint;
- the concrete refusal-code tuples and their precedence;
- the exact wording of the membership rule within D23-08's constraints;
- the request-id scheme;
- whether the cross-check artifact is JSON, Markdown or both.

</decisions>

<open_for_developer>
## Open for the developer — not decided here, never pre-filled

1. **The Phase 23 checkpoint ruling itself.** This covers the membership rule and the candidate
   set, and which controls, if any, are approved. It also covers the evidence-source class
   vocabulary, the `when_authority_absent` and `human_review_triggers` assignments, and each other
   item the plan pins. The ruling is asked only by the orchestrator's own AskUserQuestion, and only
   in the main session.
2. **How `control_version` is filled** when EMS supplies no per-control version (D23-11). Candidate
   options for the plan to offer: a Hayes profile-local version labelled as such; or no profile
   until EMS publishes one. No option is recommended here as settled.
3. **What happens if the candidate is empty** (D23-09). No schema-valid profile can exist then, and
   Phases 24-26 would have no consumable profile. That is a milestone-level question.
4. **Whether condition 6's ownership by the Phase 27 gate (D23-05) is acceptable** as part of the
   membership rule. It is presented inside item 1, not decided.
5. **Whether and to whom the EMS request register is transmitted.** Hayes writes it; sending it is
   not Hayes's act.
6. **Carried from Phase 22:** whether any later phase may draw on an origin/main row (D22-05 scope
   note), and whether `RECORDED_EMS_PIN` should be retired in favour of a single milestone-wide pin
   record.
7. **Any risk acceptance rated high or above** that a Phase 23 plan would otherwise need.

</open_for_developer>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Governing rulings and scope
- `CLAUDE.md` — § Threat models, § Human checkpoints (never agent-satisfied, never auto-approvable,
  a partial ruling closes only its part), § Environment invariants (T-1-28, T-1-11), § Scope, and
  § Critical anti-patterns.
- `.planning/v4.0-MILESTONE-START-RULINGS.md` — the charter, and Q1-Q15, especially Q2, Q3, Q7-Q8
  and Q12.
- `.planning/ROADMAP.md` § Phase 23 — the goal and the four success criteria.
- `.planning/REQUIREMENTS.md` — PROFILE-01..04, the APPLIC-01..03 derivations, and the Out of
  Scope table.

### Phase 21 contracts and rulings
- `.planning/phases/21-contracts-the-contracts-review-gate/21-CHECKPOINT-CONTRACTS-REVIEW.md` — the
  verbatim rulings C1-C3, R1-R5, D1-D7 and J1-J5. It is also the model for the Phase 23 checkpoint
  record's form.
- `.planning/phases/21-contracts-the-contracts-review-gate/21-DECISION-RECORD.md` § D1 — the pin's
  measured facts, and the sentence "no DEMO-1A module reads `../ems`'s working tree".
- `.planning/phases/21-contracts-the-contracts-review-gate/21-08-PLAN.md` — the blocking-checkpoint
  plan pattern, including pinned approving options in the objective table.
- `.planning/phases/21-contracts-the-contracts-review-gate/21-02-PLAN.md` threat row T-21-18, and
  `21-11-PLAN.md` threat row T-21-98 — the obligations Phase 23's gate must close or strengthen.
- `schemas/demo1a_supported_control_profile.schema.json` and `schemas/demo1a_contract_defs.schema.json`
  — the profile shape, including `unresolved_fallback_outcome`, `evidence_source_class`,
  `condition_code` and `ruling_record_citation`. Byte-unchanged.
- `src/hayes_verify/demo1a_profile_consumption_gate.py` — `REFUSAL_CODES`,
  `profile_consumption_refusal`, `require_consumable_profile` and `CAPABILITY_CONTROL_GATES`.
  Byte-unchanged; compose it, never edit it.
- `src/hayes_verify/demo1a_contracts.py` — `profile_semantic_problems`, `canonical_json_bytes` and
  `definition_errors`.
- `src/hayes_verify/demo1a_checkpoint_ancestry.py` — the D21-12 ancestry pattern for D23-18(b).
- `tests/fixtures/demo1a/contracts/supported_control_profile.fixture_approved.json` — the fixture
  profile, which is synthetic, uses EMS-CTRL-901..906 and is fixture-marked.

### Phase 22 resolver and carried findings
- `.planning/phases/22-ems-classification-applicability-resolution/22-CONTEXT.md` — D22-01..D22-08,
  the D22-07 and D22-08 verbatim rulings, and the D22-05 correction.
- `.planning/phases/22-ems-classification-applicability-resolution/22-VERIFICATION.md` § Info — the
  caller-side pin binding that D23-01 closes.
- `.planning/phases/22-ems-classification-applicability-resolution/22-SECURITY.md` § Residuals on
  closed rows — the count-based `../ems` residual (D23-21), and the unregistered GC2-WR-01.
- `src/hayes_verify/demo1a_applicability_resolution.py` — `CONFIRMED_EMS_PIN`,
  `resolve_every_control`, `resolve_control_applicability`, `RESOLUTION_CODES`,
  `uncited_resolutions` and `CAPABILITY_CONTROL_GATES`.
- `src/hayes_verify/demo1a_git_reader.py` — the four-verb read-only reader. It is never widened.
- `tests/test_demo1a_phase22_governance.py` — the model for D23-23.

### DEMO-0 (a cross-check only, never authority)
- `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` § 7 — the ten
  eligibility conditions, verbatim, and "Do not select a target number of controls in advance."
  (The file is untracked at the repository root.)
- `src/hayes_verify/demo0_control_support_matrix.py` — `CONDITION_KEYS`, `evaluate_conditions`,
  the per-condition reason codes and `MACHINE_SIDE_CONDITION_KEYS`. Its loaders read working-tree
  state and are not reused for EMS (D23-03).
- `generated/demo/demo_0_control_support_matrix.json` — the cross-check input only (D23-06).
- `src/hayes_verify/demo0_source_classifier.py` — AUTH-02, delegated to and never reimplemented.

### EMS at the pin (read-only; committed objects only)
- `../ems` at `62a8955dc28d9458cd1167fad314926e057c31fc`:
  `registry/archive_assessment_applicability_authority.json`, `registry/control_catalog.yaml`,
  `registry/control_scope_registry.yaml` and `registry/wave2d/scope.json`.

</canonical_refs>

<code_context>
## Existing Code Insights

### Measured facts (2026-09-19, read-only)
- `../ems` HEAD is `62a8955dc28d9458cd1167fad314926e057c31fc` and equals the pin. The lock-free
  porcelain gives 116 lines, EXIT=0; the output was redirected to the session scratchpad.
- The EMS catalog at the pin has a single catalog-level `version: 2A-1.0`, with no per-control
  version (D23-11). Its rows carry `classification_status: PROVISIONAL` and an `evidence_authority`
  text such as "Organizational evidence".
- The DEMO-0 matrix, as a cross-check only: 80 rows. Per condition:
  - condition 1: DEMONSTRATED ×80;
  - condition 2: NOT_DEMONSTRATED ×80;
  - condition 3: DEMONSTRATED ×66, FAILED ×14;
  - conditions 4 and 6-10: NOT_DEMONSTRATED ×80;
  - condition 5: FAILED ×56, NOT_DEMONSTRATED ×24.

  DEMO-0's condition 1 was derived from EMS working-tree state, so Phase 23 must re-derive it at
  the pin and not inherit it.
- The Phase 22 resolver at the real pin gives 80 records, every one `EMS_NOT_APPLICABLE_RULE_ABSENT`
  and `APPLICABILITY_UNRESOLVED`, each citing blob `26197f68f4d6…` of the authority document
  (22-VERIFICATION truths 3-4).

### Reusable Assets
- `demo1a_applicability_resolution.resolve_every_control`: condition 2, bound to the pin by D23-01.
- `demo1a_profile_consumption_gate.profile_consumption_refusal`: composed by the Phase 23 approval
  gate (D23-16).
- `demo1a_contracts.canonical_json_bytes`: the D7 form, used for the candidate digest.
- `demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits`: it takes a caller-supplied
  `ruling_commit` (D23-18b).
- `demo0_source_classifier.classify_source` and `eligibility_authority_admission`: EMS source
  admission.
- The `_throwaway_git` test helper: synthetic repositories for reachability and ancestry legs.

### Established Patterns
- Closed, ordered refusal-code tuples with first-match-wins precedence. A `raise` for a caller
  precondition failure is kept distinct from a returned refusal. A `CAPABILITY_CONTROL_GATES` tuple
  is AST-checked against real test names.
- Every sweep has a planted-failure leg, and every refusal has a `*_is_load_bearing` partner.
- A checkpoint record is a skeleton with `NOT YET RULED`. The orchestrator alone writes verbatim
  rulings, and the record is committed alone before tracking.
- Records live under `docs/demo1a/`, which is tracked and not ignored. Golden packages live under
  `tests/fixtures/demo1a/golden/`.

### Integration Points
- Phase 24 (target resolution) and Phase 25 (collectors and evaluators) are the first consumers of
  the approved profile, through the Phase 23 gate only (D23-18a).
- Phase 26's package cites the profile, and its outcomes use the D23-22 fallback.
- Phase 27's certification packet cites the approved profile and the EMS request register.

</code_context>

<specifics>
## Specific Ideas

- The candidate record should read so that a developer can rule on it without opening code. For
  each control it shows the ten conditions, each with its status, reason, owner and cited source.
  For each excluded control it lists every failing condition. It carries the D22-07 fact in plain
  words. It carries the candidate `controls` digest.
- The review packet should put DEMO-0's cross-check beside the map and never above it, and label it
  "cross-check, not authority".

</specifics>

<deferred>
## Deferred Ideas

- **Registering GC2-WR-01.** The lone-surrogate `control_id` finding is unregistered, per
  22-SECURITY.md. It is reachable only with Hayes-hypothetical shapes. A Phase 23 plan consuming
  resolver output may register it in its threat model. Fixing it is not this phase's scope.
- **The line-length carve-out drift** is carried debt, per the developer ruling "Carry as disclosed
  debt". It is not this phase's scope.
- **Live or platform evidence classes, and the target's technology class,** belong to DEMO-1B and
  the Phase 27 gate.

</deferred>

---

*Phase: 23-supported-control-profile-its-approval-gate*
*Context gathered: 2026-09-19 (discuss-phase --auto; agent decisions only; no developer ruling
made or recorded here)*

## Orchestrator provenance note (appended 2026-09-19)

The subagent that wrote this document cited the 2026-09-18 refinement of the standing unattended ruling as
relayed, because it could see it only through project memory and STATE.md. The orchestrator received it
directly from the developer in its own session (typed messages, not a subagent relay, not an
AskUserQuestion selection). Verbatim, in order:

- "keep going, run unattended through phase 22"
- "if you get through 22 and the verifications and audits, start 23 via same automated procedure"

Its effect is unchanged from what the section above states: it authorises starting Phase 23 unattended. It
does not authorise ruling, pre-deciding or auto-approving the Phase 23 checkpoint; the orchestrator stops at
that checkpoint and asks the developer. Nothing above is edited; this note supersedes only the word
"relayed".
