# Phase 28: W1 Diagnosis & Blocking Ruling - Context

**Gathered:** 2026-09-27
**Status:** Ready for planning

<domain>
## Phase Boundary

A fixture-only diagnosis names the exact applicability-refusal chain the ruled target
(`https://github.com/oscarmackjr-twg/RiskMVP` at `42aa362c76980a934fbaa470e603b48c7ef4b0b7`) would
hit for each of the 21 approved controls. It classifies every candidate path to resolving
applicability as EMS-governance action or Hayes code, commits a digest-pinned pre-registered
prediction of the live run's per-control outcome before any transport code exists, and stops at a
blocking `checkpoint:human-verify gate="blocking"` for the developer's two rulings: whether v4.1
proceeds to the transport, and whether declaring a per-control pass criterion is within Hayes's own
authority.

Requirements: DIAG-01, DIAG-02, DIAG-03, DIAG-04.

**Out of scope, do not let planning reopen:**
- Any live network action, any GitHub API call, any transport or live-provider code (Phases 29-30),
  and any run. CLAUDE.md § Scope and § Scope amendment: every v4.1 phase before the go/no-go
  checkpoint is fixture-only.
- Setting, inferring or editing any EMS value, and writing anything under `../ems` (`AUTHORITY.md`;
  v4.0 start ruling Q3). Reading the EMS repository through the existing git-reader pattern is how
  the resolver works and is permitted.
- Answering either gate question. This phase prepares the packet; the developer rules at the
  checkpoint.
- Re-asking anything the Phase 27 gate or the v4.1 start rulings Q1-Q11 settled: target, SHA, owner
  approval, profile "Full profile: 21 controls", classes "All six classes", AUTHZ, SCOPE, expiry, who
  starts the run, the four seamless classes staying UNSUPPORTED.
- Per-control evidence design, and seams for the four classes without acquisition (REQUIREMENTS.md §
  Future).
- Amending `demo1a_target_contract.schema.json` (Path C is classified here, never built here).
- Wave 2D paths (protected worktree, T-1-11).
</domain>

<decisions>
## Implementation Decisions

All decisions below were given by the developer on **2026-09-27**. Each is a named option selection
in the orchestrator's own `AskUserQuestion` in the main session, **not relayed through any
subagent**. Option labels are quoted verbatim. Each option marked "(Recommended)" was the
orchestrator's own recommendation, labelled "Agent recommendation" in its description; selecting it
is the developer's ruling. These are LOCKED. **None of them is a ruling on either gate item.** Both
gate items are asked later, at the checkpoint.

### Diagnosis reach & EMS pin (DIAG-01)

- **D28-01:** Selected verbatim: **"Resolver + fallback (Recommended)"**.
  The offline diagnosis test resolves each of the 21 profiled controls at the EMS pin with
  `target_classification=None`, because the ruled tuple's target contract cannot carry
  classification (D22-07, D23-20). It then applies the approved profile's
  `outcome_when_authority_absent` mapping. For each control it names file:function and the code at
  every step, down to the terminal `UNSUPPORTED`. It does not run the entry point. (An entry-point run
  with the ruled SHA is impossible offline: target resolution is local-git-shaped, and no local
  commit can carry that SHA.)
- **D28-02:** Selected verbatim: **"Both legs (Recommended)"**.
  The test carries two in-memory counterfactual legs, and neither writes any EMS file.
  **Leg 1:** all eight classification facts supplied as known; every control still refuses at
  position 4. That proves Path C alone moves nothing.
  **Leg 2:** an in-memory rule of the Hayes-hypothetical shape (`HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1`,
  D22-08) moves a control past position 4. That shows Path A is the lever. This leg is a Hayes
  hypothetical, never EMS data, and the record must say so.
- **D28-03:** Selected verbatim: **"Pin + recorded HEAD note (Recommended)"**.
  Tests assert only at the confirmed pin `62a8955dc28d9458cd1167fad314926e057c31fc`
  (`CONFIRMED_EMS_PIN`, what the approved profile binds to). The diagnosis record also carries a
  dated, one-time measurement: whether local `../ems` HEAD differs from the pin, and whether any
  `not_applicable_rule` is non-null there. That measurement is a recorded observation, not a test
  assertion, because HEAD moves.

### Request register handling (DIAG-02)

- **D28-04:** Selected verbatim: **"No change, proven (Recommended)"**.
  `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` stays byte-stable, and
  `test_the_ems_request_register_equals_its_regeneration` stays green. A new named test asserts that
  each of the 21 profiled controls has an `EMSREQ-APPLIC-RULES` row. The path table cites that row.
  The diagnosis record states "no new or changed request" with its reason.
- **D28-05:** Selected verbatim: **"Classify + mark non-viable (Recommended)"**.
  Path B (EMS republishes `default_applicability_result`) stays in the table classified as "EMS
  governance". The table records that the Hayes resolver refuses it at position 3
  (`EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`) under EMS's own
  `not_applicable_semantics.requires_explicit_controlled_rule`. A counterfactual assertion proves it.
  B is not requested of EMS. (This corrects `.planning/research/v4.1/ARCHITECTURE.md:79`, which
  presents B as a viable deeper version of A.)
- **D28-06:** Selected verbatim: **"Named AST/no-write test (Recommended)"**.
  A named test inspects the phase's new test and source files for any write-capable call reaching the
  EMS root: open-for-write, `write_text`/`write_bytes`, and subprocess git write verbs.
  Counterfactual legs mutate only in-memory copies, as T-22-23 already does. This is the enforcing
  check the threat model's `../ems` row must name.

### Prediction form (DIAG-03)

- **D28-07:** Selected verbatim: **"Per-control + run-level (Recommended)"**.
  The prediction commits to the following:
  - For each of the 21 controls: its predicted terminal state, reason code and refusal position.
  - For the run: `per_state_counts` and the expected exit code.
  - A stated list of the conditions that would falsify it. One example is an acquisition read error
    producing a governed stop instead.

  A mismatch at Phase 32 is a divergence to report, never something to explain away.
- **D28-08:** Selected verbatim: **"JSON + prose, digest-pinned (Recommended)"**.
  The prediction is a machine-readable JSON, so Phase 32 (ACCEPT-02) can compare it mechanically,
  plus a short dated prose record. A named test pins the JSON's sha256, so no later phase can quietly
  edit the prediction.
- **D28-09:** Selected verbatim: **"Named commit-order test (Recommended)"**.
  A named test asserts that the commit introducing the prediction is an ancestor of every commit that
  touches a transport/live module path. It holds vacuously at Phase 28 and stays enforced through
  Phases 29-31. The prediction is committed alone, in its own commit.
- **D28-10:** Selected verbatim: **"Before the checkpoint (Recommended)"**.
  The prediction is committed and digest-pinned before the gate, and the packet presents it. If the
  gate's outcome later changes what a run would do (for example, EMS publishes rules), a new
  prediction is a new, separately committed record. The original is never edited.

### Checkpoint packet shape (DIAG-04)

- **D28-11:** Selected verbatim: **"Measured options, no label (Recommended)"**.
  This follows Phase 23/27 (D27-05). Each gate item offers concrete alternatives, each with its
  measured consequence. For the transport item those include proceed, hold for a new EMS pin, and end
  v4.1 at W1 letting the authorization lapse. **No option carries a recommendation label.**
- **D28-12:** Selected verbatim: **"Independent (Recommended)"**.
  The two items are asked and recorded separately. A partial ruling closes only its own item
  (CLAUDE.md § Human checkpoints). The pass-criterion answer is recorded even if the developer rules
  not to proceed.
- **D28-13:** Selected verbatim: **"Phase 21/23/27 pattern (Recommended)"**.
  The gate has two parts. The first is an agent-written packet ("Prepared by an agent. It rules on
  nothing."). The second is a skeleton record in which every item reads NOT YET ASKED / NOT YET RULED.

  At the gate, the orchestrator asks each item with its own `AskUserQuestion` in the main session.
  It writes only the verbatim answers and commits the record alone, before any tracking write.

  The gate is never auto-approved: not by `workflow.auto_advance`, not by
  `workflow._auto_chain_active`, not by `workflow.human_verify_mode`, and not by D28-14.
- **D28-14:** Selected verbatim: **"Yes, stop only at the gate (Recommended)"**.
  Phase 28 runs unattended through plan → execute → review/gap-close. It gap-closes any Critical
  before reaching the gate and stops at the blocking checkpoint. This matches the 2026-09-17 standing
  ruling for phases 22/24-26.

### Derived consequences the planner must handle (orchestrator analysis, NOT developer rulings)

- **Chain-position numbering must be defined once, in writing.** The roadmap and research say
  "position 4". That counts `_entry_refusal`'s checks: malformed 1, ambiguous 2, default 3, rule
  absent 4, and so on. The document half (`_document_refusal`) and entry-absent come before it in
  `applicability_refusal`. The record must state which walk the position numbers index, and the test
  must assert the code, not only the number.
- **The HEAD note can contradict D28-04's premise.** If `../ems` HEAD shows a non-null
  `not_applicable_rule` for any profiled control, the register still does not change in this phase:
  the profile binds to the pin. The finding goes into the packet as a measured fact the developer
  weighs under the transport item. It is never acted on by an agent.
- **Declared-paths widening.** `demo1a_profile_ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
  is where Phases 24-27 declared new tracked files. Research must establish whether Phase 28's new
  files must be declared there, or in a new v4.1 set, for the ancestry tests to stay green. Do not
  assume.
- **The commit-order test needs a defined path set.** "Transport/live module path" must be pinned
  as an explicit, tested pattern, e.g. `src/hayes_verify/demo1b_live_*`, `*_live_*` providers, or
  schema files Phase 29 widens. It needs a negative control proving that the test fails when a
  matching commit precedes the prediction. Phases 29-30 must name their modules to match it, or widen
  it in a reviewed change.
- **Threat model.** Every `mitigate` row names its test (CLAUDE.md § Threat models): the ../ems
  no-write test (D28-06), the register-coverage test (D28-04), the prediction digest pin (D28-08), and
  the commit-order test (D28-09). The checkpoint's never-auto-approved property needs a structural
  test in the Phase 23/27 checkpoint-record style.
- **Running the tests.** Tests reach `../ems` through the existing `EMS_ROOT = REPO_ROOT.parent / "ems"`
  pattern (`tests/test_demo1a_applicability_resolution.py:53`). guard.py denies any *command string*
  naming `../ems`, so no verification command may name it. Always use `./.venv/Scripts/python.exe -m
  pytest`. Never pass `--basetemp`. Never run two pytest processes at once.

### Claude's Discretion

- Module, test and record file names, and where the diagnosis record lives (phase dir vs
  `docs/demo1b/`), consistent with existing DEMO-1A naming.
- The JSON shape of the prediction record, subject to D28-07/D28-08.
- The exact option labels and consequence text for each gate item, subject to D28-11 (no
  recommendation labels) and to a test pinning the labels, as in Phase 23's `OFFERED_OPTIONS`.
- How the AST no-write test identifies "the phase's new files" (explicit list vs a declared set).
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings this phase inherits (closed; do not re-open)
- `.planning/v4.1-MILESTONE-START-RULINGS.md` -- Q1 "Diagnose first, then gate", Q2 (four classes
  UNSUPPORTED, disclosed), Q3 expiry, Q4 developer starts the run, Q6-Q8 (live mirror, live platform
  provider, the four safeguards incl. pre-registered prediction), and "What Q6-Q9 say", which leaves
  the pass-criterion question unruled.
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` -- target,
  SHA, owner, profile, classes, AUTHZ, SCOPE; plus the checkpoint-record pattern to mirror.
- `.planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md` -- the packet
  pattern and § CLASSES / § AUTHZ.
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-REVIEW-PACKET.md` and
  `23-CHECKPOINT-PROFILE-REVIEW.md` -- the no-recommendation-label packet and verbatim-record pattern.
- `.planning/phases/22-ems-classification-applicability-resolution/` -- D22-04 (precedence walk),
  D22-07 ("unresolved is the honest result"), D22-08 (Hayes-declared hypothetical rule shape);
  `22-RED-OBSERVATIONS.md` for the measured position-4 finding.

### The diagnosis subject
- `.planning/research/v4.1/ARCHITECTURE.md` Part 1 (lines ~30-98) -- the root cause and the Paths
  A-D table. Path B is corrected by D28-05.
- `.planning/research/v4.1/SUMMARY.md` -- the "21 of 21 UNSUPPORTED" measurement and the Phase-28
  sketch.
- `.planning/v4.0-MILESTONE-AUDIT.md` -- W1 (and W2-W5 carried disclosures).
- `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` § EMSREQ-APPLIC-RULES and § "Hayes-side contract
  fact" -- the register D28-04 keeps byte-stable.
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` -- the 21 controls and each one's
  `when_authority_absent`.

### Project governance
- `./CLAUDE.md` -- § Threat models, § Human checkpoints, § Environment invariants, § Scope, § Scope
  amendment (v4.1).
- `.planning/REQUIREMENTS.md` § "W1 Diagnosis" (DIAG-01..04) and § Out of Scope.
- `.planning/ROADMAP.md` § "Phase 28" -- the four success criteria.
</canonical_refs>

<code_context>
## Existing Code Insights

Measured 2026-09-27 at HEAD `ed7c164efa`.

### Reusable Assets
- `src/hayes_verify/demo1a_applicability_resolution.py` -- `applicability_refusal` (:733),
  `_document_refusal` (:802), `_entry_refusal` (:814; rule-absent check at :831-832),
  `resolve_control_applicability` (:911), `resolve_every_control` (:1014), `CONFIRMED_EMS_PIN` (:97),
  `RECOGNISED_NOT_APPLICABLE_RULE_KIND` (:128). The pure walk is built for in-memory neutralisation
  (T-22-23), which is the counterfactual legs' mechanism.
- `src/hayes_verify/demo1a_profile_approval_gate.py` -- `AUTHORITY_ABSENT_REASONS` (:302),
  `outcome_when_authority_absent` (:767), and `OFFERED_OPTIONS` (the pinned-labels pattern).
- `tests/test_demo1a_applicability_resolution.py` -- the `EMS_ROOT` pattern (:53) and existing
  pin-level assertions.
- `tests/test_demo1a_profile_records.py` -- `test_the_ems_request_register_equals_its_regeneration`
  (:466) and `test_every_ems_owned_gap_of_every_control_has_a_request_row` (:475), which D28-04's new
  coverage test sits beside.
- `tests/test_demo1a_certification_gate_record.py`, `tests/test_demo1a_profile_checkpoint_record.py`,
  `tests/test_demo1a_checkpoint_record.py`, `src/hayes_verify/demo1a_checkpoint_ancestry.py` -- the
  checkpoint-record machinery to mirror.

### Established Patterns
- The packet says "prepared by an agent, rules on nothing"; the skeleton records NOT YET ASKED / NOT
  YET RULED; the orchestrator alone writes rulings verbatim; the ruling commit contains only the
  record.
- Raise, never `assert`, for load-bearing pins, and every pin has a negative control.
- Append-only RED ledgers (`2N-RED-OBSERVATIONS.md`).
- Tracking by hand: guard.py denies the `state.*` / `roadmap.*` / `phase.*` helpers.

### Integration Points
- The prediction JSON is consumed by Phase 31's go/no-go packet and Phase 32's acceptance packet
  (ACCEPT-02).
- The commit-order test constrains Phase 29/30 module naming.
</code_context>

<specifics>
## Specific Ideas

- The packet's "Already ruled, not asked again" section lists the Phase 27 gate rulings, the v4.1
  start rulings Q1-Q11, and D28-01..14. It states plainly that the likely live outcome is 21/21
  UNSUPPORTED and that a green pipeline is not acceptance.
- The transport item's options must carry their measured consequence for the single-use
  authorization. It is consumed by the first run started, and it lapses at v4.1 close whether used
  or not.
</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within the phase scope. Per-control evidence design, seams for the four
classes, and any target-contract amendment (Path C) are already recorded in REQUIREMENTS.md § Future.
</deferred>

---

*Phase: 28-w1-diagnosis-blocking-ruling*
*Context gathered: 2026-09-27*
