# Phase 23: Supported-Control Profile & Its Approval Gate - Research

**Researched:** 2026-09-19
**Domain:** Per-control eligibility derivation at a pinned external git commit, a human-gated approval
record, and a consumption gate bound to the ruled content (all in-repo; no new packages)
**Confidence:** HIGH for every measured figure (each reproduced this session from committed objects);
MEDIUM for the membership-rule recommendation (it is a reading of D23-08, and the developer rules on it)

## Summary

Every figure below was measured this session from committed objects only: `../ems` at
`62a8955dc28d9458cd1167fad314926e057c31fc` through `demo1a_git_reader` and the Phase 22 adapter, and
Hayes at HEAD `cb2b78e83c9ad10f309b6a3513f3cbaef1fe3f95` through the same reader. DEMO-0's seven
`_evaluate_*` functions were fed a sources mapping built from those reads, and condition 2 came from
`resolve_every_control` at the pin. The per-control map over the 80 controls is:

| Cond | DEMONSTRATED | NOT_DEMONSTRATED | FAILED | Reason codes (count) |
|------|-------------:|-----------------:|-------:|----------------------|
| 1 identity | 80 | 0 | 0 | `IDENTITY_CONFIRMED` 80 |
| 2 applicability | 0 | 80 | 0 | resolver `EMS_NOT_APPLICABLE_RULE_ABSENT` 80, all `APPLICABILITY_UNRESOLVED`, `uncited_resolutions` = 0 |
| 3 evidence defined | 66 | 0 | 14 | `EVIDENCE_AUTHORITY_AGREED` 66, `EVIDENCE_AUTHORITY_SOURCES_DISAGREE` 14 |
| 4 collector route | 0 | 80 | 0 | `ROUTE_NO_ADMITTED_RULES_FILE` 80 (no `registry/<family>_rules.json` is tracked at Hayes HEAD) |
| 5 evaluator | 0 | 24 | 56 | `REGISTRY_DECLARES_UNSUPPORTED` 56; `REGISTRY_HEADER_CONTRADICTS_ROWS` + `EVALUATOR_CODE_NOT_ADMITTED` + `EVALUATOR_FAMILY_MODULE_ABSENT` 24 |
| 6 target technology | 0 | 80 | 0 | `TARGET_CLASS_UNDEFINED` 80 |
| 7-10 named tests | 0 | 80 each | 0 | `NO_ADMITTED_NAMED_TEST` 80 each |

[VERIFIED: scratchpad `r23_measure.py` output, 2026-09-19]

**No control meets all ten conditions from EMS authority as it stands: 0 of 80.** Condition 2 alone
excludes all 80, as D22-07 predicted. Conditions 4, 6 and 7-10 also fail for all 80. So any
membership rule that requires every condition DEMONSTRATED, or requires condition 2 DEMONSTRATED,
**predicts an empty candidate (0)**. Under D23-08's recommended starting shape, which admits a
control when every blocker has an owner, the candidate is not empty. It is **21** if any FAILED
condition excludes a control. It narrows to **17** or **15** if condition 4 must also be buildable
inside v4.0's fixture acquisition scope. It is **66** if a FAILED condition 5 counts as Hayes build
work. These figures are pre-registered in § Pre-registered ground truth below. At status level, the
DEMO-0 cross-check disagrees with the map in **0 of 800** cells.

The Phase 21 profile schema cannot hold an honest candidate, for three measured reasons:
`controls` has `minItems: 1`, `approval` is required, and `control_version` must be a semver
string. EMS supplies only the catalog-level `version: 2A-1.0`, and no per-control version exists.
That is why D23-10 keeps the candidate as a separate record. The Phase 21 gate composes cleanly, but
it passes any record in which every `### Developer Ruling` section is non-empty and ruled, whatever
option was chosen. The D23-16 wrapper must therefore add three refusals: the pinned approving option
(parsed from `**Option selected (verbatim):**`), the digest of the candidate controls (parsed from
`**Question as asked:**`), and the pin.

**Primary recommendation:** build one new pin-bound condition-map module. It composes the Phase 22
resolver for condition 2, `classify_ems_source_at_pin` for the EMS reads, a commit-only Hayes
adapter, and DEMO-0's `_evaluate_{identity,evidence,route,evaluator,target_technology,test_evidence}_condition`
unchanged. Then state the membership rule as a named function and present its measured output at a
checkpoint that copies 21-08 exactly. Put three pre-registered alternatives before the developer:
0, 21 and 17. Do not choose between them.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

#### Developer rulings that bind this phase (verbatim, never re-opened)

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

(CONTEXT.md's closing orchestrator provenance note, appended 2026-09-19, supersedes only the word
"relayed" above: the orchestrator received the 2026-09-18 refinement directly from the developer, and
its effect is unchanged. It does not authorise ruling, pre-deciding or auto-approving the Phase 23
checkpoint.)

#### Agent decisions (made under --auto; none is a developer ruling)

##### Area A — Where each condition's facts come from (PROFILE-01, criterion 1)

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

##### Area B — How the candidate is bounded (PROFILE-02, criterion 2)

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

##### Area C — Profile field values EMS does not supply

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

##### Area D — The approval gate and its enforcement (PROFILE-02, criterion 2)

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

##### Area E — EMS authority requests and the ../ems boundary (PROFILE-03, criterion 3)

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

##### Area F — The never-inferred fallback (PROFILE-04, criterion 4)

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

##### Area G — Phase governance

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

### Open for the developer — not decided here, never pre-filled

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

### Deferred Ideas (OUT OF SCOPE)

- **Registering GC2-WR-01.** The lone-surrogate `control_id` finding is unregistered, per
  22-SECURITY.md. It is reachable only with Hayes-hypothetical shapes. A Phase 23 plan consuming
  resolver output may register it in its threat model. Fixing it is not this phase's scope.
- **The line-length carve-out drift** is carried debt, per the developer ruling "Carry as disclosed
  debt". It is not this phase's scope.
- **Live or platform evidence classes, and the target's technology class,** belong to DEMO-1B and
  the Phase 27 gate.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| PROFILE-01 | The ten DEMO-0 eligibility conditions are re-derived per control against the developer-confirmed EMS pin, producing a per-control condition map. DEMO-0's matrix is used as a cross-check and never as authority. | § Condition derivation table (source, EMS field, coverage, owner per condition); § Pre-registered ground truth (per-condition counts, 0/800 status disagreement with DEMO-0); § Pattern 1 (pin-bound map composing resolver + `classify_ems_source_at_pin` + DEMO-0 pure evaluators) |
| PROFILE-02 | A bounded candidate profile is proposed, naming the failing conditions of every excluded control, and put to the developer at a human checkpoint. Only a developer-approved profile is consumed. | § Membership rule and measured candidate sizes (0 / 21 / 17 / 15 / 66); § Schema vs honest candidate; § Phase 21 gate API and the D23-16 wrapper; § 21-08 checkpoint mechanics; § Pattern 4 (Phase 24-27 ancestry by composition) |
| PROFILE-03 | Every EMS-side authority gap blocking a candidate control is written as a request to EMS governance, naming the control, the condition, the missing authority and the evidence. A named check proves Hayes writes nothing to `../ems`. | § EMS request register — measured gaps (six distinct asks with blob citations); § ../ems no-write proof (porcelain sha256 measured) |
| PROFILE-04 | A control in the approved scope whose authority does not arrive resolves `UNSUPPORTED` or `HUMAN_REVIEW` in every run; it is never inferred. | § Pattern 5 (the pure fallback function over `unresolved_fallback_outcome`); § when_authority_absent measurement (no EMS per-control human-review call among the four admitted sources) |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat models:** every `mitigate` row names an executable check that exists already or is created
  by a task in the same plan, whose Mitigation Plan cell names that task. Otherwise the row is
  `accept` with a rationale. Prose that asserts a gate is not a gate. The plan-checker reports a
  `mitigate` row with no named check.
- **Human checkpoints:** a checkpoint is never satisfied by agent-authored text. It is never
  auto-approvable, whatever `workflow.auto_advance` says. A partial ruling closes only its part.
  An unperformed checkpoint is recorded as unperformed.
- **Interpreter binding (T-1-28):** only `./.venv/Scripts/python.exe`. A sibling worktree shadows
  `hayes_verify` on the system interpreter. This session confirmed that the bound interpreter
  imports `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- **Protected worktree (T-1-11):** never `git clean`, `reset`, `stash` or `checkout --`. Never
  `ruff check --fix` or a repo-wide ruff run. Lint only the files a task edits. Porcelain measured
  this session: 265 lines.
- **Scope:** nothing live, and no write, push or dispatch against a target. Every criterion must be
  checkable by fixture test, code inspection or written record.
- **Critical anti-patterns:** never re-open the 02-06 checkpoint ruling. Use absolute paths, or
  re-pin the working directory, in verification commands. Scope code review explicitly.
- **CLAUDE.md edits are append-only** (memory: Lane E). Phase 23 has no reason to edit it.

## Architectural Responsibility Map

All tiers are in-process library tiers. There is no UI, server, network or database.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| EMS fact reads (conditions 1, 3; condition 2 via resolver) | Read-only git object layer (`demo1a_git_reader` through `classify_ems_source_at_pin`) | AUTH-02 classifier (admission) | D22-01/D23-03: committed objects at the pin only |
| Hayes fact reads (conditions 4, 5, 7-10) | Read-only git object layer at a named Hayes commit | AUTH-02 classifier | D23-04: tracked-only; untracked Wave 2D files never admitted |
| Per-condition evaluation | Pure functions over a sources mapping (DEMO-0 `_evaluate_*`, imported unchanged) | Phase 23 map module (owner assignment) | D23-06: reuse only pure evaluators |
| Membership rule, candidate digest | Pure function in the Phase 23 module | `demo1a_contracts.canonical_json_bytes` | D23-08/D23-10 |
| Approval gate | New Phase 23 gate module | Phase 21 `profile_consumption_refusal` (composed, unchanged) | D23-16/D23-17 |
| Consumer discipline, ancestry | Standing AST test; new ancestry module composing `pre_ruling_phase_artifact_commits` | — | D23-18 |
| Absent-authority fallback | Pure function | Schema `unresolved_fallback_outcome` | D23-22 |
| Records (candidate, cross-check, request register) | Committed files under `docs/demo1a/` (verified not ignored: `git check-ignore` exit 1) | — | D23-10/D23-20 |
| Ruling | The developer, through the orchestrator's own AskUserQuestion | — | CLAUDE.md § Human checkpoints |

## Condition derivation: definitions, sources, coverage, owner

Spec definitions, quoted verbatim from `DEMO-0 Current Authority and Supported-Control Reconciliation
Specification.md` lines 160-173, § 7 [VERIFIED: Read, this session]:

> 1. Current EMS control identity is known.
> 2. Applicability can be resolved without inventing policy.
> 3. Required evidence is sufficiently defined.
> 4. An appropriate collector/evidence route exists.
> 5. An evaluator with defensible control-specific semantics exists.
> 6. Required technology is supported for the intended demo target class.
> 7. Missing or malformed evidence fails closed.
> 8. Evidence provenance can be retained.
> 9. The evaluator does not convert unsupported conditions into PASS.
> 10. The result can be explained to a human reviewer.

Operational definitions in `src/hayes_verify/demo0_control_support_matrix.py`, [VERIFIED: Read,
lines 863-1251]. `CONDITION_KEYS` is `tuple(str(n) for n in range(1, 11))`, at line 100.

| # | Operational definition (DEMO-0 fn, lines) | Field(s) read | Source at pin / commit | Supplied for 80? | Measured at pin | Owner when not DEMONSTRATED (D23-07) |
|---|---|---|---|---|---|---|
| 1 | `_evaluate_identity_condition` 863-906: catalog `control_name` == wave2d scope `control_name`, both non-blank | `control_name` | EMS `registry/control_catalog.yaml` blob `03c9faa4…`; EMS `registry/wave2d/scope.json` blob `c91ef2de…` | yes, 80/80 in each; 80 distinct ids each | DEM 80 | (EMS authority) — never needed |
| 2 | **Phase 22 resolver** (D23-02), not DEMO-0 909-966 | `default_applicability_result`, `not_applicable_rule`, `not_applicable_authority` + target classification | EMS `registry/archive_assessment_applicability_authority.json` blob `26197f68…` | entry 80/80, but `not_applicable_rule` null 80/80, `not_applicable_authority` null 80/80, `default_applicability_result` `APPLICABILITY_UNRESOLVED` 80/80 | ND 80 (`EMS_NOT_APPLICABLE_RULE_ABSENT`) | EMS authority (rules), plus the recorded Hayes-contract fact about the eight classification inputs (D23-20) |
| 3 | `_evaluate_evidence_condition` 969-1024: catalog and scope-registry agree on `scope` AND `evidence_authority` | `scope`, `evidence_authority` | EMS catalog; EMS `registry/control_scope_registry.yaml` blob `9e896688…` | yes, 80/80 both fields in both | DEM 66, FAILED 14 | EMS authority (the two EMS documents disagree; Hayes cannot pick) |
| 4 | `_evaluate_route_condition` 1027-1091: registry row family → admitted `registry/<family>_rules.json` entry, `supported: true`, non-empty `evidence_type` and `checks` | Hayes registry `family`; rules entries | Hayes `registry/wave2d_evaluator_registry_v1_5.json` (tracked) + rules files (none tracked) | family 80/80; rules files 0 tracked | ND 80 (`ROUTE_NO_ADMITTED_RULES_FILE`) | Hayes build (Phase 24 ACQUIRE / Phase 25 EVALUATE-01) — see the evidence-class caveat below |
| 5 | `_evaluate_evaluator_condition` 1094-1180: row `supported is True`, `implementation_state == "IMPLEMENTED"`, header agrees, registry module + family module admitted and present | `supported`, `implementation_state`, header counts, code paths | Hayes registry v1_5; `src/hayes_verify/evaluator_registry.py` and `evaluator_families/*` (untracked) | rows 80/80 | FAILED 56, ND 24 | Hayes build (both). The 56 FAILED are Hayes's own registry declaring `supported: false` |
| 6 | `_evaluate_target_technology_condition` 1183-1191: always ND | — | none | n/a | ND 80 (`TARGET_CLASS_UNDEFINED`) | Target gate (Phase 27) — D23-05 |
| 7-10 | `_evaluate_test_evidence_condition` 1194-1237: an admitted `tests/test_*.py` importing the family module has a test name matching `CONDITION_TEST_NAME_PATTERNS[k]` (lines 246-251) | test names | tracked Hayes tests | 0 tracked tests import `hayes_verify.evaluator_families` | ND 80 each | Hayes build (Phase 25 EVALUATE-02/03) |

[VERIFIED: `r23_measure.py` + `r23_fields.py` output this session; blob ids from `git -C ../ems ls-tree` at the pin]

**Which DEMO-0 functions qualify under D23-06.** All seven `_evaluate_*` functions, and
`evaluate_conditions`, read only `control_id`, the `sources` dict and module constants. None of them
makes a git call, file read or subprocess call. That was verified by reading lines 863-1251 and by
running all seven over a hand-built sources dict with no loader invoked. The loaders
`load_matrix_sources`, `_load_ems_source`, `_load_registry_source`, `_load_evaluator_code`,
`_load_rules_files` and `_load_test_evidence` read working-tree state (`path_git_state`,
`glob`, `read_text`) and must never be called. Use `_evaluate_identity_condition`,
`_evaluate_evidence_condition`, `_evaluate_route_condition`, `_evaluate_evaluator_condition`,
`_evaluate_target_technology_condition` and `_evaluate_test_evidence_condition`. Do not use
`_evaluate_applicability_condition` (D23-02), or `evaluate_conditions`, which calls it.
[VERIFIED: Read 418-1251]

**Sources-dict shape each evaluator needs** (keys read, verified from the function bodies):
- `sources["ems_sources"][path]` → `{"admitted": bool, "parsed": obj, "refusal_reason": str|None}`
  for the four `PUBLISHED_EMS_SOURCE_PATHS` (lines 80-85).
- `sources["registry"]` → `{"path", "admitted", "refusal_reason", "parsed"}`.
- `sources["registry_header_findings"]` → `registry_header_findings(parsed, source_path=...)`, which
  is pure (lines 572-604).
- `sources["evaluator_code"]` → `{"registry_module", "package_init", "family_modules": {family:
  entry}}`, where each entry has `path`, `exists`, `admitted` and `refusal_reason`.
- `sources["rules_files"]["by_family"]` (entries carry `admitted` and `parsed`) and
  `["published_paths"]`.
- `sources["test_evidence"]["by_family"][family]` → a list of `{"path", "admitted", "test_names"}`.

**A reason-level divergence the cross-check must explain.** Status agreement is 800 of 800 cells.
Reason codes differ in two places, and neither is resolved toward DEMO-0:
1. **Condition 2, all 80 controls.** DEMO-0 records `APPLICABILITY_CLASSIFICATION_PROVISIONAL`,
   `APPLICABILITY_AUTHORITY_ARCHIVE_SCOPED` and `APPLICABILITY_REQUIRES_TARGET_CLASSIFICATION`. The
   map records the resolver's `EMS_NOT_APPLICABLE_RULE_ABSENT`.
2. **Condition 5, 24 controls.** A commit-only adapter sets `exists` to "present at the commit", so
   `EVALUATOR_FAMILY_MODULE_ABSENT` is added. DEMO-0 omitted it because its loader checked the
   working tree, where the untracked family files exist.

DEMO-0's matrix records `ems_commit` `62a8955d…`, the same pin. [VERIFIED: DEMO-0 JSON read this
session]

## Pre-registered ground truth (measured 2026-09-19; the orchestrator should re-measure before Wave 1)

Inputs: EMS pin `62a8955dc28d9458cd1167fad314926e057c31fc`; Hayes HEAD
`cb2b78e83c9ad10f309b6a3513f3cbaef1fe3f95`, which has 1559 blobs.

- **Per-condition counts:** as in the Summary table.
- **Non-DEMONSTRATED signatures:** `{2,4,5,6,7,8,9,10}` × 66; `{2,3,4,5,6,7,8,9,10}` × 14. No control
  has fewer than eight non-demonstrated conditions.
- **FAILED signatures:** none × 21; `{5}` × 45; `{3,5}` × 11; `{3}` × 3.
- **All ten DEMONSTRATED: 0.** Conditions 1 and 3 both DEMONSTRATED: 66.
- **Condition 3 FAILED (14):** EMS-CTRL-001, 002, 003, 004, 005, 006, 008, 016, 055, 056, 057, 058,
  059, 060. In every case both `scope` and `evidence_authority` differ between the catalog and the
  scope registry. Examples: 001 is ORGANIZATION/"Organizational evidence" in the catalog and
  EMS/"EMS evidence" in the scope registry. 055-060 are ORGANIZATION in the catalog and PLATFORM in
  the scope registry. EMS's own `registry/automated_scope_review_model.json` lists all 14 in its
  `defer` array, together with 007, 022, 023 and 024 (18 in total). That is independent EMS-side
  corroboration that these 14 are unsettled.
- **Condition 5 at Hayes HEAD:** the `registry/wave2d_evaluator_registry_v1_5.json` rows show
  `supported: true` + `IMPLEMENTED` × 24 and `supported: false` × 56. Its own header claims
  `IMPLEMENTED: 3`, which is why `REGISTRY_HEADER_CONTRADICTS_ROWS` fires on all 24. The registry's
  own `status` is `CANDIDATE_FROZEN`. The 24 are EMS-CTRL-003, 009, 010, 011, 012, 013, 014, 015,
  017, 018, 019, 020, 021, 022, 030, 033, 039, 042, 052, 055, 058, 062, 075 and 079.
- **Status disagreements with DEMO-0: 0 of 800 cells.**

### Membership rule and measured candidate sizes

Each rule is a pure function of the map. The figures are the populations each rule yields on the
map above. **They are predictions for the developer to rule on, not a choice.**

| Rule | Text | Predicted size | Members |
|------|------|---------------:|---------|
| R0 | Admit iff all ten DEMONSTRATED (DEMO-0 `derive_demo_eligible`) | **0** | — |
| R4 | Admit iff no non-DEMONSTRATED condition is owned by EMS authority | **0** | condition 2 is EMS-owned for all 80 |
| R1 | Admit iff no condition is FAILED, and every NOT_DEMONSTRATED condition carries exactly one owner in {EMS_AUTHORITY, HAYES_BUILD, TARGET_GATE} | **21** | 009, 010, 011, 012, 013, 014, 015, 017, 018, 019, 020, 021, 022, 030, 033, 039, 042, 052, 062, 075, 079 |
| R2 | R1, plus condition 4 is buildable inside v4.0's acquisition scope: catalog `evidence_authority` is "Repository evidence" (ACQUIRE-01) or "Platform evidence" (ACQUIRE-02) | **17** | R1 minus 030 (Service), 052 (Organizational), 062 (Application), 075 (EMS) |
| R2' | R2 restricted to "Repository evidence" only | **15** | R2 minus 022 and 042 (Platform) |
| R3 | R1, but a condition-5 FAILED (Hayes registry `supported: false`) is treated as a Hayes-build blocker | **66** | every control whose condition 3 is DEMONSTRATED |

The R1 members are the 24 registry-supported controls minus 003, 055 and 058, whose condition 3
FAILED. R1 has 15 Repository, 2 Platform, 1 Service, 1 Organizational, 1 Application and 1 EMS
controls. [VERIFIED: `r23_fields.py` table this session]

**Recommendation to the planner (agent's, labelled as such).** Implement R1 as the named rule
function, and have the same pure function report R2 and R0 as labelled variants. Present R1's 21
controls as the candidate. Present R2's 17 and R0's 0 beside them as the pre-registered
alternatives the developer can select instead. D23-08's own phrase is "Hayes build work already
inside Phase 24-26's scoped requirements". Read strictly, that phrase is R2. Whether EMS's
"Platform evidence" (022 Security Advisory Monitoring, 042 IaC Security Scanning; scope PLATFORM)
is the same kind of thing as ACQUIRE-02's platform fixture responses is **[ASSUMED]**. That is why
R2' is also listed. R3 is not recommended: it would propose 45 controls that Hayes's own committed
registry declares unsupported.

### What R1 predicts for the profile's other fields

- **`control_version`:** no EMS source for any control. The catalog and the scope registry each
  carry only a top-level `version: 2A-1.0`, and no per-control key contains "version" (0 of 80).
  [VERIFIED: `r23_fields.py`]
- **`evidence_source_classes`:** the catalog's `evidence_authority` takes six distinct texts:
  Organizational 27, Repository 27, EMS 10, Platform 8, Service 6, Application 2. The scope
  registry's distribution differs: Repository 28, Organizational 15, EMS 14, Platform 14, Service 7,
  Application 2. A text such as `"Repository evidence"` fails the schema pattern
  `^[A-Z][A-Z0-9_]{2,63}$`, so each class token must be a Hayes-declared mapping, for example
  `EMS_REPOSITORY_EVIDENCE` from "Repository evidence". Avoid the word `RESULT`, and note that
  D23-22's `$id` ban does not cover these tokens. Membership uses R1: six classes. Under R2: two.
- **`when_authority_absent`:** none of the four admitted EMS sources carries a per-control field
  calling for human judgement. The catalog entry keys are `control_id`, `control_name`, `scope`,
  `scope_owner`, `inheritance_allowed`, `evidence_authority`, `rationale`, `classification_status`,
  and, for 15 controls, `description`, `definition_recovery_source` and
  `definition_recovery_confidence`. The archive entries carry 15 keys, and none of them concerns
  human review. So D23-14's default predicts `UNSUPPORTED` for all 21. The only EMS-side human-review
  data at the pin come from other files:
  - `registry/wave2d/applicability_review_decisions.csv`: 60 completed `HUMAN_REPOSITORY_EVIDENCE_REVIEW`
    rows over 11 controls. They are target-specific, covering Wave 2D's named repositories, and they
    include 042 and 062.
  - The scope-review `defer` list, which includes 022.

  Neither file is among the four admitted sources, and neither is a call for human judgement about
  an unnamed DEMO target. Present them as evidence for the developer, not as assignments.
  **[VERIFIED data; the interpretation is the developer's]**
- **`human_review_triggers`:** predicted `[]` for all 21. No EMS source names a trigger condition.
- **`collector_id` / `evaluator_id`:** forward declarations (D23-13). They must match
  `^[a-z][a-z0-9_.]{2,127}$`; `demo1a-collector` is rejected. They need a prefix distinct from
  `fixture.`. The EMS-side collector hints are `wave1_evidence_strategies.yaml` (24 controls) and
  `higher_scope_collector_families.json` (29 controls). They cover 53 controls, including 16 of the
  21 R1 controls. They are EMS routing hints, not Hayes bindings.

## Schema vs an honest candidate — where the shipped profile schema rejects it

Probed in memory against `supported_control_profile_errors`
[VERIFIED: `r23_schema_probe.py`, this session]. Schema file blob `645b68a7…`; defs blob `7797a652…`.

| Honest candidate shape | Rejected? | Error |
|---|---|---|
| `controls: []` (empty candidate) | yes | `$.controls: [] should be non-empty` (root `minItems: 1`, schema line 43) |
| no `approval` (any candidate before ruling) | yes | `$: 'approval' is a required property` (line 16) |
| `control_version: "2A-1.0"` (EMS catalog version copied) | yes | pattern `^(0\|[1-9][0-9]*)[.](0\|[1-9][0-9]*)[.](0\|[1-9][0-9]*)$` |
| `control_version` absent or `null` | yes | required property / not string |
| per-control `evidence_source_classes: []` | yes | `minItems: 1` (line 66) |
| class `"Repository evidence"` verbatim | yes | `^[A-Z][A-Z0-9_]{2,63}$` |
| `when_authority_absent: "PASS"` | yes | enum `['UNSUPPORTED', 'HUMAN_REVIEW_REQUIRED']` |
| extra `candidate_status` on a control | yes | `additionalProperties: false` |
| extra key in `ems_pin` (e.g. a blob) | yes | `additionalProperties: false`; `ems_pin` holds only `ems_commit` |
| real id `EMS-CTRL-009` | **no** | accepted; the `control_id` pattern is `^EMS-CTRL-[0-9]{3}$` |

So the candidate record (D23-10) must be its own format. Recommend a JSON record with its own
`record_kind`, checked by a Phase 23 test, not by a new schema. A new schema is allowed, but its
`$id` may not contain `result` or `evidence`, and the DEMO-0 regression must be run after adding it.
The candidate's `controls` array can still be built in exactly the `$defs.profiled_control` shape,
with `control_version` and `approval` left open. Build it that way so the approved profile is a
mechanical projection. Its digest is `canonical_json_bytes(controls)`. The function is typed
`dict`, but it delegates to `json.dumps(record, indent=2, sort_keys=True) + "\n"`
(`aa4_run_record_sink.py:101-109`), which serialises a list too; this was verified by calling it on
the fixture's `controls` list. **Pitfall:** the digest changes if `control_version` is filled after
the ruling. Digest what is ruled on, which is the controls array with every field the ruling
covers, and have D23-16 compare the approved profile's `controls` after projection. Pin the exact
projection rule, for example "digest over the controls array with `control_version` omitted" or
"with the ruled fill applied", in the plan before the checkpoint.

## Phase 21 consumption gate: API, and what the D23-16 wrapper adds

`src/hayes_verify/demo1a_profile_consumption_gate.py` (blob `b8789686…`) [VERIFIED: Read full file]:
- `profile_consumption_refusal(profile: dict, *, repository_root: Path, reachable_from: str) -> str | None`.
  `reachable_from` is required and has no default. The refusal-code order, from lines 93-102, is
  `PROFILE_APPROVAL_ABSENT`, `PROFILE_APPROVAL_MALFORMED`, `PROFILE_APPROVAL_IS_FIXTURE_MARKER`,
  `PROFILE_SCHEMA_INVALID`, `PROFILE_SEMANTICALLY_INVALID`,
  `PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE`, `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT`,
  `PROFILE_APPROVAL_RECORD_NOT_RULED`.
- `require_consumable_profile(...)` raises `ProfileConsumptionRefusedError(code, detail=...)`.
- `ruling_record_problems(text) -> list[str]` is pure. It finds every line matching
  `^#{2,4} Developer Ruling[ \t]*$` (line 133) and returns problems, one per section:
  `NO_RULING_SECTION`, `RULING_SECTION_EMPTY: <n>`, or `RULING_SECTION_NOT_YET_RULED: <n>` when a
  section contains `NOT YET RULED`. **It never reads which option was selected.** A record whose
  every section says "Reject" passes it.
- `blob_at_commit(commit, path, *, repository_root)` and
  `ruling_commit_is_recorded(commit, *, repository_root, reachable_from)` are both reusable.
- `CAPABILITY_CONTROL_GATES` (lines 115-128) is AST-checked against the real test names in
  `tests/test_demo1a_profile_consumption_gate.py`. Measured this session: the gate file and the
  Phase 22 governance file pass 35 tests in 7.80s.

`demo1a_contracts.profile_semantic_problems` checks only three things: duplicate ids, sort order,
and undeclared classes (lines 186-224). **No check anywhere in Phase 21 reads `ems_pin`.**

**What the Phase 23 wrapper must add** (compose; never edit the Phase 21 gate — D23-17):
1. Call `profile_consumption_refusal` first and return its code unchanged if it is not `None`.
2. `…_EMS_PIN_NOT_CONFIRMED`: refuse if `profile["ems_pin"]["ems_commit"] != CONFIRMED_EMS_PIN`.
   Import the constant, never retype it.
3. `…_RULING_RECORD_NOT_PHASE_23`: refuse if `approval.ruling_record.path` is not exactly the Phase
   23 record path. Without this, any fully ruled record passes, including Phase 21's own.
4. `…_MEMBERSHIP_NOT_APPROVED`: read the cited blob, which is already proven to exist, through
   `blob_at_commit` + `read_blob_bytes`. Locate the membership item's `## <Id> — …` section and
   its `### Developer Ruling` body. Require the line `**Option selected (verbatim):** "<pinned
   approving label>"` exactly. Pin the label in the plan objective and in the module as a constant.
5. `…_DIGEST_MISMATCH`: require that the membership item's `**Question as asked:**` line contains
   the 64-hex digest, and that it equals `sha256(canonical_json_bytes(projected controls))`.
6. **Recommended extension (planner's call; revising D23-16 in writing):** apply the same
   approving-option check to every item whose content lands in the profile, namely the
   `control_version` fill, the class vocabulary and the fallback assignments. As written, D23-16
   binds only the membership item. A "Reject" on the class vocabulary would therefore still let a
   profile carrying those classes pass rule 4.

Precedence: Phase 21 codes, then pin, then record path, then membership option, then digest. The
first match wins, so a profile that is wrong in several ways reports its most fundamental failure.
Pair every code with a `*_is_load_bearing` leg, and register each in a `CAPABILITY_CONTROL_GATES`
tuple.

**Fact the plan must respect:** `ruling_record_problems` fails any record with **any** unruled
section. A partial ruling therefore makes no profile consumable at all, which fails closed
correctly. Measured: a two-section record with one section still `NOT YET RULED` returns
`['RULING_SECTION_NOT_YET_RULED: 2']`.

## 21-08 checkpoint mechanics (the D23-15 model)

[VERIFIED: Read `21-08-PLAN.md` lines 1-130, 200-440, and `21-CHECKPOINT-CONTRACTS-REVIEW.md`]
- **Plan shape:** `autonomous: false`, 3 tasks. Task 1 writes the record skeleton and
  `tests/test_demo1a_checkpoint_record.py`. Task 2 writes the review packet and fidelity tests.
  Task 3 is `<task type="checkpoint:human-verify" gate="blocking">`, where an executor subagent only
  returns `## CHECKPOINT REACHED`. The halt is made structural three ways, because
  `.planning/config.json` has no `workflow.human_verify_mode` (confirmed this session) and the GSD
  default does not halt mid-flight.
- **Objective table:** one row per item, with columns `Id | Header (≤12 chars) | Question (asked
  verbatim) | Options, in order | Approving option`. Only decision-type items carry an
  "(Recommended)" option. Items that ask for approval of the agent's own work carry none.
- **Skeleton item format:** `## <Id> — <title>`, then `**Presented in:** <packet> § <Id>`, then
  `**Question as asked:** NOT YET ASKED`, then `**Options offered, in order:** NOT YET ASKED`, then
  `### Developer Ruling` with the body `NOT YET RULED`. The header must not contain a line matching
  the Developer Ruling heading pattern. After the last item comes
  `## Disposition derivation (orchestrator, mechanical)` with the body `NOT YET DERIVED`.
- **Post-ruling body, written by the orchestrator:** `**Option selected (verbatim):** "<label>"`,
  `**Free-text notes (verbatim):** none|"…"`, and `**Provenance:** Asked by the orchestrator's own
  AskUserQuestion in the main session on <date>; not relayed through any subagent.` The disposition
  table has the columns `Item | Selected option (verbatim) | Pinned approving option | Disposition`.
- **Tests:** `ITEM_IDS`, `_ruling_sections`, `_unruled_item_ids`, and
  `test_the_consumption_gate_reads_exactly_the_unruled_items_as_not_yet_ruled`. That test holds
  before and after the ruling, with an in-memory variant in which exactly one item is unanswered.
  Synthetic ruling labels such as `"SYNTHETIC-OPTION"`, never real ones.
- **Commit discipline:** the record is committed alone. `git show --name-status --format= HEAD`
  lists one file. There must be no tracking write before it, which the `git merge-base
  --is-ancestor` check at 21-08 step 6 enforces.
- **Phase 23 adaptation:** put the candidate digest inside the membership item's question text,
  because D23-16 parses it from there. Recommend item ids `M1` (membership rule + candidate set,
  options offered as R1 / R2 / R0 / "Amend"), `V1` (`control_version` fill), `E1` (class
  vocabulary), `F1` (`when_authority_absent` + `human_review_triggers`), and `X1` (the
  empty-candidate path, asked only if the ruled rule yields 0). Deciding the list and the pinned
  options is the planner's job. None is pre-filled here.

## Architecture Patterns

### System architecture (data flow)

```
../ems @ CONFIRMED_EMS_PIN ──walk_blobs/read_blob_bytes──> classify_ems_source_at_pin ──> AUTH-02 admission
      │                                                                       │
      └─> resolve_every_control (cond 2, cited)                               v
                                                        EMS sources dict (catalog, scope.json, scope registry)
Hayes @ named commit ──walk_blobs──> commit-only Hayes adapter ──> Hayes sources dict (registry, code, rules, tests)
                                                                      │
             DEMO-0 pure _evaluate_* (1,3,4,5,6,7-10) <───────────────┘
                              │
                              v
             condition map (status, reasons, evidence, OWNER per non-DEM cell)
                  │                 │                         │
                  v                 v                         v
        membership rule fn   cross-check vs DEMO-0      EMS request register
        (R1 + labelled       (records disagreements)    (docs/demo1a/, EMS commit/path/blob)
         variants)
                  │
                  v
        candidate record (docs/demo1a/, controls digest) ──> review packet + skeleton ──> BLOCKING CHECKPOINT
                                                                                            │ (orchestrator only)
                                                                                            v
                                                              ruling-record commit ──> projection ──> approved profile
                                                                                                          │
                                        Phase 24+ consumer ──> Phase 23 approval gate (Phase 21 gate + pin + record + option + digest)
```

### Recommended structure (names are the planner's; examples only)
```
src/hayes_verify/demo1a_profile_conditions.py      # pin-bound map, adapters, owner vocab, membership rule, fallback fn
src/hayes_verify/demo1a_profile_approval_gate.py   # D23-16 composition
src/hayes_verify/demo1a_profile_ancestry.py        # D23-18(b) by composition (see Pattern 4)
tests/test_demo1a_profile_conditions.py
tests/test_demo1a_profile_approval_gate.py
tests/test_demo1a_profile_consumers.py             # D23-18(a) standing AST sweep + D23-22 routing sweep
tests/test_demo1a_phase23_governance.py
tests/test_demo1a_profile_checkpoint_record.py
docs/demo1a/DEMO_1A_PROFILE_CONDITION_MAP.json
docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json
docs/demo1a/DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md
docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md
```
Avoid names containing `applicability_state`, `run_evaluation`, `EvaluatorRegistry`,
`collect_repository_evidence` and `live_evaluat`. The DEMO-0 discovery test scans `src/hayes_verify`
for `applicability_state` as a source token (`demo0_component_discovery.py`, the `source_token`
declaration). [VERIFIED: grep + Read]

### Pattern 1: Pin-bound entry point, with a pure core
**What:** the public entry point takes no `ems_commit`. It reads `CONFIRMED_EMS_PIN` and a
caller-named `hayes_commit`, builds the sources dicts, then calls a pure
`condition_map_from_sources(ems_sources, hayes_sources, resolver_records)`. Synthetic D22-08-style
legs drive the pure core only (D23-01).
**Reuse:** `classify_ems_source_at_pin(path, *, ems_commit, ems_repository_root)` returns the
classifier dict plus `blob`. Pass it to `classifier.eligibility_authority_admission(...)`, then call
`reader.read_blob_bytes(blob, ...)`. This is exactly how `_read_admitted_authority` works in
`demo1a_applicability_resolution.py:1186-1223`.
**Commit-only Hayes adapter:** mirror `classify_ems_source_at_pin`. Set
`exists = tracked = path in walk_blobs(hayes_commit)`, `modified = ignored = False`, and
`draft_named = classifier.is_draft_named(path)`. Admission goes through
`eligibility_authority_admission`. Collect test evidence by parsing committed
`tests/test_*.py` blobs with `ast` (see the DEMO-0 logic at lines 716-772). Record `hayes_commit`
inside the map, so the checkpoint rules on a fixed map. A later Phase 25 commit that adds
evaluators will change conditions 4, 5 and 7-10.

### Pattern 2: Owner vocabulary as a closed tuple
`CONDITION_OWNERS = ("EMS_AUTHORITY", "HAYES_BUILD", "TARGET_GATE")`. A pure
`owner_for(condition_key, status, reason_codes)` covers every reason code the map can emit:
- condition 1 or 3 non-DEM → EMS_AUTHORITY;
- condition 2 → EMS_AUTHORITY;
- condition 4, 5 or 7-10 → HAYES_BUILD;
- condition 6 → TARGET_GATE.

Make it raise on an unknown code, so it can never default. The D23-07 test asserts that every
non-DEM cell has exactly one owner in the tuple, and that a planted unknown reason raises.

### Pattern 3: The membership rule as a named, pre-registered function
`candidate_control_ids(condition_map, *, rule)` returns a sorted tuple. `rule` is one of a closed
tuple (`R1`, `R2`, `R0`). Commit the function and its synthetic tests **before** running it on the
real data, and quote the RED record. A test asserts that the function's AST names no DEMO-0 matrix
path, no origin/main path and no working-tree read (D23-08). Excluded controls get the full list of
non-DEMONSTRATED conditions with owners, never only the first. DEMO-0's `render_blocking_reason`
(lines 1310-1324) already follows the every-condition, declared-order discipline, but it emits a
string; build a structured list.

### Pattern 4: D23-18(b) ancestry by composition, with no edit to the Phase 21 module
`demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits(*, repository_root, base_commit,
ruling_commit, head_commit, pinned_paths=...)` returns `({"commit", "paths"}, ...)`
[VERIFIED: Read lines 202-275]. Its path predicate is fixed to `2[2-7]` directories, plus
`demo1a_*` paths outside `pinned_paths`. The Phase 24-27 predicate is: a `2[4-7]` directory, OR a
`demo1a_*` path outside P20 ∪ P21 ∪ the Phase 22 paths ∪ the Phase 23 declared paths. It is a
**subset** of the 22-27 predicate. So calling the existing function and filtering each finding's
`paths` through the new predicate, dropping commits left empty, gives exactly the Phase 24-27
answer. The Phase 22 `demo1a_` paths at HEAD are measured as exactly four:
`src/hayes_verify/demo1a_applicability_resolution.py`,
`tests/test_demo1a_applicability_resolution.py`,
`tests/test_demo1a_applicability_working_tree.py` and `tests/test_demo1a_phase22_governance.py`.
There are 113 commits since `PHASE_TWENTY_ONE_BASE_COMMIT`.

### Pattern 5: The fallback as a pure, non-constant function (D23-22)
`outcome_when_authority_absent(profiled_control, reason)` returns
`profiled_control["when_authority_absent"]`, after asserting that `reason` is in a closed
authority-absent tuple and that the value is in `UNRESOLVED_FALLBACK_OUTCOMES`. That tuple is
derived from `demo1a_contracts` or from the defs schema, never retyped. An authority-present input
must take a different branch (the D22-08 synthetic case), so the function is not constant.

### Anti-Patterns to Avoid
- **Calling any DEMO-0 loader.** `load_matrix_sources` and every `_load_*` classify `../ems` by
  working-tree `path_git_state`, as in lines 418-420 and 480 [VERIFIED].
- **`evaluate_conditions(...)`** — it runs DEMO-0's condition 2 (D23-02).
- **A pin parameter with a default.** Use the constant, and refuse anything else before any git read.
- **Retyping `CONFIRMED_EMS_PIN` or refusal-code literals** in the new module. Import them.
- **Reading `generated/demo/*.json` from the derivation module** (D23-06). Only the separate
  cross-check may read it.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| EMS source admission at a commit | a new classifier | `classify_ems_source_at_pin` + `eligibility_authority_admission` | already the verified D22-01 adapter; it handles symlinks and gitlinks |
| Git reads | `subprocess` | `demo1a_git_reader` (`walk_blobs`, `read_blob_bytes`, `read_commit`, `is_ancestor`) | four-verb allowlist, pinned by D20-17 |
| Conditions 1, 3-10 logic | re-derivation | DEMO-0 `_evaluate_*` (pure) | keeps status parity with DEMO-0; 0 of 800 status disagreements measured |
| Condition 2 | DEMO-0 or ad hoc | `resolve_every_control` | D23-02; it is cited, and `uncited_resolutions` is checkable |
| Ruling-section parsing | a new heading regex | `RULING_SECTION_HEADING_PATTERN`, `ruling_record_problems`, `blob_at_commit` | the same parser the Phase 21 gate uses |
| Canonical digest | `json.dumps` inline | `demo1a_contracts.canonical_json_bytes` / `document_sha256` | D7 form, single serializer |
| Ancestry walk | a new walker | `pre_ruling_phase_artifact_commits` + a filter | subset predicate (Pattern 4) |
| Interpreter/runner sweep | a new regex | `test_demo0_phase_governance._line_has_offending_{interpreter,runner}` | shared detectors (D23-23) |
| Throwaway repositories | new helpers | `_commit_files_in_throwaway` (`test_demo1a_profile_consumption_gate.py:97`), `_throwaway_repository_with_registry_entry` (`test_demo1a_applicability_resolution.py:226`) | proven patterns |

## Runtime State Inventory

Not a rename or refactor phase. For the ../ems boundary: **Stored data:** none written. **Live
service config:** none. **OS-registered state:** none. **Secrets/env vars:** none. **Build
artifacts:** none. Verified by D23-21's design; the measured baseline is below.

## Common Pitfalls

### Pitfall 1: YAML duplicate keys are read last-wins
**What goes wrong:** `yaml.safe_load("a: 1\na: 2\n")` returns `{'a': 2}` (PyYAML 6.0.3, measured).
The catalog and the scope registry are YAML. Phase 22 hardened only JSON (22-10 GC-CR-01).
**How to avoid:** load the two YAML sources with a strict loader that raises on a repeated mapping
key, and route that to a named refusal. Measured at the pin: 0 duplicate keys in either YAML file,
and 0 in `scope.json` and the archive JSON. So the strict loader changes no real figure. Give it a
planted-duplicate leg.

### Pitfall 2: Condition 2 inherited from DEMO-0, or written as a constant
DEMO-0's condition 2 used different reason codes, all 80 of them. The map must call the resolver
at run time (D23-02). Assert `n == 80` and `uncited_resolutions(records) == ()`.

### Pitfall 3: "exists" read from the working tree
The untracked `src/hayes_verify/evaluator_families/*.py` files exist on disk. A working-tree
`exists` hides `EVALUATOR_FAMILY_MODULE_ABSENT`. At the commit, `exists` is membership in
`walk_blobs`.

### Pitfall 4: Treating the Phase 21 gate as content approval
It passes a record in which every section reads "Reject" (T-21-18). Only the D23-16 wrapper binds
the content.

### Pitfall 5: Digest drift between ruling and projection
Define exactly which fields are digested before the checkpoint. Pitfall example: filling
`control_version` after the ruling changes the digest.

### Pitfall 6: Phase 22 command traps (22-SECURITY § Residuals; SUMMARY deviations)
- `grep -c "^-"` over a diff counts the `--- a/` header. Use `grep -c "^-[^-]"` or
  `git show --numstat`.
- `git diff -- ../ems` exits 128. Never name `../ems` in a Hayes git command; use `git -C ../ems`.
- A first-match `<threat_model>` parse returns too few rows when a verify one-liner contains the
  tag. Split with `rsplit("<threat_model>", 1)`, and assert the row count against the ID range.
- Editing tools inserted a raw U+2028 (22-12 SUMMARY deviation 2). Check the raw bytes for NUL,
  U+2028 and CR after every edit.
- A "load-bearing" stand-in that is never installed into the module (22-08 WR-06) proves nothing.
  Use `monkeypatch.setattr` on the module, and observe the module's own output change.
- Six of twelve Phase 22 SUMMARYs lacked a `## Threat Flags` section.

### Pitfall 7: The porcelain count cannot see a content change
Use the sha256 of the full porcelain (D23-21b). Measured this session:
`git --no-optional-locks -C ../ems status --porcelain` gives EXIT=0 and 116 lines, with sha256
`cc2f26e3afde18dbedd1b73a71d99857e48daf3ac777abdcd24997a6e3accbe7`. This is the redirected file's
bytes, with bash LF output. `git -C ../ems rev-parse HEAD` equals the pin. **The orchestrator must
re-measure and pre-register its own value**, using the same command and the same redirection.

### Pitfall 8: One pytest at a time; the basetemp trap
`pyproject.toml` sets `addopts = "--basetemp=.pytest-temp"`, and `.pytest-temp/` is ignored
(`.gitignore:9`). Two concurrent runs delete each other's `tmp_path`. Never pass `--basetemp`.

### Pitfall 9: Blocking checkpoint auto-passing
`workflow._auto_chain_active` is false in `.planning/config.json`. No `human_verify_mode` is set, so
the halt must be structural, as in 21-08.

## EMS request register — measured gaps (for D23-20)

Each gap cites the EMS commit, path and blob at the pin. Suggested request ids (the scheme is the
planner's call):

| Req | Gap | Rows (R1 candidate) | Rows (all 80) | Evidence (path @ blob) |
|-----|-----|---------------------|---------------|------------------------|
| EMSREQ-APPLIC-RULES | `not_applicable_rule` and `not_applicable_authority` are null, and `default_applicability_result` is `APPLICABILITY_UNRESOLVED`, for every entry. The EMS schema locks these values (`schemas/archive_assessment_applicability_authority.schema.json` at the pin). `unresolved_reason` = `CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED` × 80. Plus the Hayes-contract half (eight inputs), recorded as not-an-ask | 21 (cond 2) | 80 | `registry/archive_assessment_applicability_authority.json` @ `26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b` |
| EMSREQ-SCOPE-EVIDENCE | catalog vs scope-registry disagreement on `scope` + `evidence_authority` | 0 | 14 (cond 3) | `registry/control_catalog.yaml` @ `03c9faa44af37860fe268a74bcb4468e8bfd34c4`; `registry/control_scope_registry.yaml` @ `9e896688c58eedd9930f1f5a11acc48d14458934`; corroborated by `registry/automated_scope_review_model.json` @ `79a36029…` `defer` |
| EMSREQ-CONTROL-VERSION | no per-control version; catalog-level `version: 2A-1.0` is not semver | 21 | 80 | catalog @ `03c9faa4…` |
| EMSREQ-CATALOG-STATUS | catalog `classification_status: PROVISIONAL` × 80, while scope registry `APPROVED` × 80 (DEMO-0 used this in its condition 2; the map's condition 2 does not) | 21 (informational) | 80 | catalog; scope registry |
| EMSREQ-CATALOG-LINEAGE | the archive authority's `source_lineage.catalog_reference.sha256` = `edd9b7c3…` ≠ the sha256 of the catalog blob at the pin, `12bb1a9d…` (measured this session; also recorded in `demo1a_applicability_resolution.py:81-91`) | 21 (informational) | 80 | archive @ `26197f68…`; catalog @ `03c9faa4…` |

Whether EMSREQ-CATALOG-STATUS and EMSREQ-CATALOG-LINEAGE block conditions 1 and 3 is **the
planner's decision, to be stated in writing**. The DEMO-0 condition-3 function does not read
`classification_status`, so under D23-06 parity they are recorded as asks, not as condition
failures.

## Code Examples

### Reading one EMS source at the pin (the verified pattern)
```
# Source: src/hayes_verify/demo1a_applicability_resolution.py:358-425, 1186-1223 (Read this session)
from hayes_verify import demo0_source_classifier as classifier
from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_applicability_resolution import CONFIRMED_EMS_PIN, classify_ems_source_at_pin

source = classify_ems_source_at_pin(path, ems_commit=CONFIRMED_EMS_PIN, ems_repository_root=ems_root)
admission = classifier.eligibility_authority_admission(source["classification"], source_path=path)
raw = reader.read_blob_bytes(source["blob"], repository_root=ems_root) if admission["admitted"] else None
```

### Feeding a DEMO-0 pure evaluator
```
# Source: demo0_control_support_matrix.py:863-1024 (keys read: "admitted", "parsed", "refusal_reason")
from hayes_verify import demo0_control_support_matrix as d0
sources = {"ems_sources": {p: {"admitted": ..., "parsed": ..., "refusal_reason": ...}
                           for p in d0.PUBLISHED_EMS_SOURCE_PATHS}}
c1 = d0._evaluate_identity_condition(control_id, sources)
c3 = d0._evaluate_evidence_condition(control_id, sources)
```

### Composing the Phase 21 gate
```
# Source: demo1a_profile_consumption_gate.py:303-358
from hayes_verify.demo1a_profile_consumption_gate import profile_consumption_refusal
code = profile_consumption_refusal(profile, repository_root=root, reachable_from=trusted_head)
if code is not None:
    return code
# then: pin, record path, membership option, digest (see the section on the D23-16 wrapper)
```

## State of the Art

| Old approach | Current approach | When changed | Impact |
|---|---|---|---|
| DEMO-0 classifies `../ems` by working-tree state | Committed objects at a confirmed pin (D22-01) | Phase 22 | Phase 23 must not call any DEMO-0 loader |
| Count-based `../ems` guard (116 lines) | sha256 of full porcelain | D23-21 | closes the count residual for status-visible changes |
| First-match threat-register parse | Last-block parse + row-count assertion | Phase 22 security audit | audit scripts use `rsplit` |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | EMS "Platform evidence" (022, 042) is the kind ACQUIRE-02's recorded platform fixture responses can serve | Membership rule R2 | R2 would be 15, not 17; the developer rules on it anyway |
| A2 | The Service, Organizational, Application and EMS evidence classes have no acquisition route inside v4.0's Phase 24 scope | Membership rule R2 | R2 undercounts; the membership ruling absorbs it |
| A3 | Digesting the controls array with `control_version` handled per a pinned projection rule avoids digest drift | Schema vs candidate | a mismatch refusal on a genuinely approved profile; fails closed |
| A4 | The Hayes commit for conditions 4, 5 and 7-10 should be fixed in the map, not read as HEAD at consumption | Pattern 1 | if read live, the map drifts after Phase 25 commits and the ruled digest no longer matches |

## Open Questions

1. **Which rule becomes M1's options?** Known: R0 = 0, R1 = 21, R2 = 17, R2' = 15, R3 = 66.
   Unclear: whether the developer wants FAILED Hayes-registry rows excluded (R1) or scoped for build
   (R3). Recommendation: offer R1 / R2 / R0 / Amend, with R1 or R2 labelled as the agent's
   recommendation. The planner picks the label, and the developer rules.
2. **Should D23-16 bind every profile-content item, or only membership?** Recommendation: every
   profile-content item (see the wrapper section, point 6), stated in writing as a revision of
   D23-16.
3. **Do EMSREQ-CATALOG-STATUS and EMSREQ-CATALOG-LINEAGE fail condition 1 or 3?** Recommendation:
   no. Keep DEMO-0 status parity, and record them as asks.
4. **What if the developer rules R0?** Then the candidate is empty (D23-09, open item 3), and a
   milestone-level question follows. The planner must include the `X1` item, or a follow-up path.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| Bound interpreter `./.venv/Scripts/python.exe` | everything | ✓ | imports repo `src/hayes_verify` | — |
| pytest | tests | ✓ | 8.4.2 | — |
| PyYAML | EMS YAML parse | ✓ | 6.0.3 | — |
| jsonschema | schema checks | ✓ | (in venv; used by `demo1a_contracts`) | — |
| git | reader | ✓ | 2.54.0.windows.1 | — |
| `../ems` at the pin | all EMS reads | ✓ | HEAD = pin; porcelain 116 lines | none; blocking if moved |

No new package is installed, so there is no Package Legitimacy Audit to run. **Packages removed:**
none. **Flagged:** none.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 with the `tests.aa4_suite_netblock` plugin |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_conditions.py` (the per-file name is the planner's) |
| Full suite command | not run in this phase; plan-end gate is the `tests/test_demo1a_*.py` glob, backgrounded |

### Phase Requirements → Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| PROFILE-01 | map binds the pin; refuses others before any git read | unit + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_conditions.py -k pin` | ❌ Wave 0 |
| PROFILE-01 | real-pin figures equal the pre-registered counts (Summary table) | integration (real git) | same file, `-k real_pin` | ❌ Wave 0 |
| PROFILE-01 | derivation never reads the DEMO-0 matrix (AST + planted read) | structural | same file, `-k demo0` | ❌ Wave 0 |
| PROFILE-01 | every non-DEM cell has exactly one owner; the vocabulary is closed | unit | same file, `-k owner` | ❌ Wave 0 |
| PROFILE-02 | membership rule is mechanical; excluded controls list every failing condition | unit + real | same file, `-k membership` | ❌ Wave 0 |
| PROFILE-02 | approval gate refusals (pin, record path, option, digest), each load-bearing | unit + throwaway git | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_approval_gate.py` | ❌ Wave 0 |
| PROFILE-02 | no `demo1a_*` module consumes a profile except through the gate (AST, planted consumer) | structural | consumers test file | ❌ Wave 0 |
| PROFILE-02 | Phase 24-27 commits descend from the ruling commit | ancestry (throwaway + live after ruling) | ancestry test file | ❌ Wave 0 |
| PROFILE-02 | checkpoint record shape; unruled items read NOT YET RULED | record | checkpoint-record test file | ❌ Wave 0 |
| PROFILE-02 | Phase 21 files byte-unchanged (blob pins `645b68a7…`, `7797a652…`, `b8789686…`) | structural | approval-gate test file + `git diff --quiet -- <3 paths>` | ❌ Wave 0 |
| PROFILE-03 | register rows name control, condition, missing authority, and evidence commit/path/blob | record | register test | ❌ Wave 0 |
| PROFILE-03 | no subprocess, no write call, git only via reader (AST) | structural | conditions test file `-k no_write` | ❌ Wave 0 |
| PROFILE-03 | `../ems` HEAD = pin; porcelain sha256 = pre-registered value | command | `git -C ../ems rev-parse HEAD`; `git --no-optional-locks -C ../ems status --porcelain > <scratch>` then sha256 | n/a (acceptance criteria) |
| PROFILE-04 | fallback returns only UNSUPPORTED or HUMAN_REVIEW_REQUIRED for every control × reason; non-constant | unit | `-k fallback` | ❌ Wave 0 |
| PROFILE-04 | later outcome-assigning modules route through the fallback (AST, planted bypass) | structural | consumers test file | ❌ Wave 0 |
| D23-23 | `23-*.md` interpreter sweep, empty exclusion, reach legs, 0 CR | governance | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase23_governance.py` | ❌ Wave 0 |

### Sampling Rate
- **Per task commit:** the task's own test file(s), plus `tests/test_demo1a_phase23_governance.py`.
  Measured: the gate file plus the Phase 22 governance file took 7.80s.
- **After any module or schema is added:** `tests/test_demo0_*.py` and
  `tests/test_demo1a_reconciliation.py`, **backgrounded**. Memory records the DEMO-0 regression
  alone at 608.94s, and the executor watchdog kills at 600s of silence.
- **Per plan end:** the `tests/test_demo1a_*.py` glob, backgrounded. One process at a time.
- **Phase gate:** the full demo1a glob green, plus the DEMO-0 regression green, before
  `/gsd-verify-work`. **Never judge pass or fail from a piped exit code.** Read pytest's own summary
  line (memory).

### Wave 0 Gaps
- [ ] `tests/test_demo1a_phase23_governance.py` — D23-23 (first plan)
- [ ] condition-map test file — PROFILE-01, the no-write AST, the fallback
- [ ] approval-gate test file — PROFILE-02 refusals and blob pins
- [ ] consumers/routing sweep test file — D23-18(a), D23-22
- [ ] checkpoint-record test file — D23-15
- No framework install is needed.

## Security Domain

`security_enforcement` is absent from `.planning/config.json`, so it is treated as enabled.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V1 Architecture | yes | read-only boundaries: the four-verb reader; no working-tree reads |
| V2 Authentication | no | — |
| V3 Session Management | no | — |
| V4 Access Control | yes | the approval gate: only a ruled, content-bound profile is consumable (D23-16/18) |
| V5 Input Validation | yes | strict JSON (22-10 pattern) and a strict YAML loader (Pitfall 1); schema validation via `demo1a_contracts` |
| V6 Cryptography | yes (integrity only) | `hashlib.sha256` via `document_sha256`; never hand-rolled |
| V10 Malicious code / integrity | yes | pin-bound reads; blob ids cited; byte-unchanged pins on the Phase 21 files |
| V12 Files and resources | yes | no write to `../ems` (AST test + porcelain sha256) |

### Known Threat Patterns for this stack
| Pattern | STRIDE | Standard Mitigation (named check to create) |
|---------|--------|---------------------------------------------|
| An agent-authored or relayed ruling recorded as the developer's | Spoofing | `autonomous: false` blocking task; a record-shape test, as in 21-08 `test_every_ruling_section_is_unruled_or_carries_verbatim_provenance` |
| A profile approved by a "Reject" or other non-approving option | Elevation | the D23-16 option check + load-bearing leg |
| Ruled content swapped after the ruling | Tampering | the digest-equality refusal + leg |
| Non-pin EMS commit substituted | Tampering | pin refusal in the map entry point and in the gate |
| Consumer bypassing the gate | Elevation | the D23-18(a) AST sweep with a planted consumer |
| Duplicate-key YAML/JSON read ambiguously | Tampering | strict loaders + planted duplicate |
| Write reaching `../ems` | Tampering | D23-21 AST test + porcelain sha256 |
| Working-tree EMS file admitted | Spoofing | commit-only adapter; the existing `tests/test_demo1a_applicability_working_tree.py` pattern |
| GC2-WR-01, a lone surrogate in `control_id` (carried) | Tampering | may be registered in a threat row (Deferred); do not fix |

## Sources

### Primary (HIGH confidence — read or executed this session)
- `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` lines 158-177
- `src/hayes_verify/demo0_control_support_matrix.py` lines 56-1331
- `src/hayes_verify/demo1a_applicability_resolution.py` lines 1-460, 905-1234
- `src/hayes_verify/demo1a_profile_consumption_gate.py` (full); `demo1a_contracts.py` lines 186-236, 515-530; `aa4_run_record_sink.py` lines 101-116
- `src/hayes_verify/demo1a_checkpoint_ancestry.py` lines 1-275; `demo1a_git_reader.py` lines 95-174
- `schemas/demo1a_supported_control_profile.schema.json`, `schemas/demo1a_contract_defs.schema.json` (full)
- `21-08-PLAN.md` lines 1-130, 200-460; `21-CHECKPOINT-CONTRACTS-REVIEW.md` lines 1-40, 69-91, 381-411
- `tests/test_demo1a_phase22_governance.py` (full); `22-SECURITY.md` lines 14-20, 189-215; 22-02/03/04/08/12 SUMMARY deviations
- `../ems` at the pin: `registry/` tree listing; the catalog, scope registry, wave2d scope, archive authority, automated scope review model, evaluation waves, wave1 strategies, higher-scope families, and the wave2d review CSVs, all via `git show <pin>:<path>` and `demo1a_git_reader`
- Scratchpad scripts `r23_scan.py`, `r23_measure.py`, `r23_fields.py` and `r23_schema_probe.py` (read-only; outputs quoted above)

### Secondary
- Project memory: threat-model last-block parse; basetemp collision; executor watchdog; piped exit
  codes; the Phase 15 discovery-token collision.

## Metadata

**Confidence breakdown:**
- Measured figures: HIGH. Every count was reproduced from committed objects this session, and the
  status parity with DEMO-0 (0/800) independently cross-checks the harness.
- Architecture: HIGH. Every reused function was read, and composition was exercised in scratch.
- Membership-rule recommendation: MEDIUM. It reads D23-08, and A1 and A2 are assumptions. The
  developer rules on it.

**Research date:** 2026-09-19
**Valid until:** the next commit to `../ems`, or any Hayes commit that tracks a rules file, an
evaluator module or an evaluator-family test. Those change conditions 4, 5 and 7-10. Re-measure
before Wave 1 regardless.
