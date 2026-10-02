# Phase 32: DEMO-1 Acceptance Certification - Context

**Gathered:** 2026-10-02
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 32 certifies the one sealed DEMO-1B package and puts the charter's acceptance criterion to the
developer (ACCEPT-01..03). It has three parts:

- a named replay proof that the real sealed package reproduces from its own retained responses, with no
  network access, under the PACKAGE-03 byte-identity rule;
- an acceptance packet presenting per-state counts, the actual outcome against the pre-registered
  prediction, and every disclosure, with no aggregate score and no compliance claim;
- a blocking acceptance checkpoint that only the developer rules, with a structural test that a sealed
  package is never recorded as accepted without that verbatim ruling.

The run is already made and the authorization is consumed (2026-10-01, exit 0, 21 UNSUPPORTED,
`NO_CONTROL_RESOLVED`, package sha256 `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`,
consumption record committed alone at `a0117dfbeb`).

Out of scope for this phase:
- a second run, or any invocation of `hayes_verify.demo1b_run` (CLAUDE.md § Scope amendment);
- any network action by anyone, and any write under `evidence/`;
- any copy, commit or promotion of the package or of retained evidence content;
- any edit to the approved demo1b schemas or contract fixtures (frozen at `9674daa5e1`);
- any edit to a certified DEMO-1A file, including to turn the three carried red tests green
  (DI-31-SUITE-01);
- any per-control evidence design, any seam for the four seamless classes, any EMS value;
- the v4.1 milestone close itself.

**No agent rules the acceptance checkpoint, and no agent records a ruling that was not given.**

</domain>

<decisions>
## Implementation Decisions

Every decision below is the developer's own selection, made through the orchestrator's own
AskUserQuestion in the main session on 2026-10-02. The verbatim record is in 32-DISCUSSION-LOG.md.

### Replay proof (ACCEPT-01)
- **D32-01 On a tree without the package, the replay test skips with a named reason** ("Skip, named
  reason (Recommended)"). `pytest.skip` with a pinned reason string: the proof was not performed here, and
  the test says so. It never passes without the package. The always-on mechanism test over the synthetic
  corpus (`test_the_live_package_replays_from_retained_responses_alone`) stays green on every tree.
- **D32-02 The certifying replay is recorded in a committed, digest-only JSON record** ("Digest-only JSON
  record (Recommended)"). Under `docs/demo1b/`, in the `DEMO_1A_CERTIFYING_MEASUREMENT.json` pattern: the
  commit it was measured at, the exact command, the sealed and replayed package sha256, the 12 retained
  artifact digests, exit codes, netblock on. No evidence bytes. The acceptance packet cites it, and a test
  pins the record to the digests the run printed.
- **D32-03 Identity covers the package and the retained set** ("Package and retained set (Recommended)").
  `package.json` byte-identical; every re-retained `RESP-nnnn` `.json` and `.body` byte-identical to the
  sealed one; every retained artifact consumed exactly once. Reproducing `package.json` under PACKAGE-03's
  rule is the minimum Success Criterion 1 names; the retained-set comparison is added on top of it. See
  § Specific Ideas for how PACKAGE-03's volatile allowlist bears on "byte-identical".
- **D32-04 The package stays one copy, and that is disclosed** ("Stays one copy, disclosed (Recommended)").
  Nothing copies the package anywhere. The packet discloses that the proof is re-performable only on this
  machine while the copy exists; the committed digest record is what survives its loss. No agent duplicates
  private content.
- **D32-19 The certifying replay is recorded under strict identity with disclosed injection** ("Strict,
  with disclosed injection"). Ruled 2026-10-02 during planning, after research verified in source that a
  replay at a later HEAD differs at `run_id`, `started_at_utc`, `finished_at_utc` and `hayes_commit`
  (`demo1b_evidence_acquisition.py` reads HEAD at run time; `hayes_commit` is outside PACKAGE-03's three
  volatile pointers). The replay test injects a clock returning the sealed start and finish instants and
  patches the HEAD read to return the sealed `hayes_commit`, then requires `package.json` byte-identical.
  The record names both injected inputs and says this proves the run is deterministic given them; it does
  not independently reproduce them. No pointer is stripped and no allowlist is used or widened. This
  settles the point flagged under § Specific Ideas. If the injected replay still shows any byte
  difference, that is a developer-ruling stop.

### Acceptance packet (ACCEPT-02)
- **D32-05 The packet carries identifiers and digests only** ("Identifiers and digests only
  (Recommended)"). Control ids, states, stage and limitation codes, evidence record ids, repository paths,
  sha256 digests, counts. No retained response body, file content or excerpt. A named test sweeps the
  packet for any retained body bytes.
- **D32-06 JSON, a closed schema, and a rendered .md** ("JSON + schema + rendered .md (Recommended)").
  `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json` (the planner may finalise the name), validated by a new
  closed schema with `additionalProperties: false` at every level, plus a `.md` rendered from it for the
  developer to read at the gate, with a test that the `.md` says nothing the JSON does not. Mirrors
  `DEMO_1A_CERTIFICATION.json` / `.md`.
- **D32-07 The packet is built by code from the sealed package** ("Built by code from the sealed package
  (Recommended)"). A pure builder derives it from `package.json`, the committed prediction, the
  consumption record and the replay record. The committed packet is pinned by digest. Where the package
  is present a test rebuilds it and requires byte equality; where it is absent that test skips with the
  same named reason as D32-01. Disclosures come from a pinned, cited list.
- **D32-08 The no-score, no-compliance check covers schema keys and all text** ("Schema keys and all text
  (Recommended)"). Three parts:
  1. a walk of the closed schema proving no property name is score-, grade-, percentage- or
     compliance-shaped;
  2. a sweep of every string value in the JSON and every line of the rendered `.md` for a pinned
     vocabulary (compliant, compliance, score, grade, percent, %, pass rate, certified), with pinned,
     counted exceptions such as the "not a compliance claim" statement itself;
  3. no numeric field other than the per-state counts and listed totals.

### Run observations and the comparison (ACCEPT-02)
- **D32-09 The builder re-derives the three Phase 31 observations from the sealed package** ("Re-derived
  by the builder (Recommended)"): the retained-request ledger grouped by stage (3 + 4 + 5), the evidence
  record list (five records, `EV-1003` included), and each ruled path without a record shown against the
  retained tree listing. Tests pin the figures. The Phase 31 ledger is cited as the earlier reading, not
  as the source.
- **D32-10 The comparison covers every field the prediction registered** ("Every field the prediction
  registered (Recommended)"). One row per control comparing each field the committed prediction actually
  carries (state, refusing check, code), each marked equal or different by a test, with no summary
  verdict. Anything the prediction never registered (evidence record set, request count, absent paths)
  goes in a separate "not predicted" section and is never shown as a match.
- **D32-11 Any "different" row stops for the developer's ruling before the gate** ("Stop for your ruling
  first (Recommended)"). It is a developer-ruling trigger: the phase stops, shows the rows as measured,
  and the developer rules how the packet presents them before the acceptance gate is prepared. No agent
  explains a divergence away.
- **D32-12 The workflow-file wording gap is a disclosure, with the developer's ruling cited** ("Yes, as a
  disclosure with the ruling cited (Recommended)"). One disclosure entry: what the go/no-go packet said
  ("the workflow file", singular), what the run read (two workflow files), and the developer's 2026-10-01
  ruling quoted verbatim with its commit (`1e53ee1c3b`) and its stated limit -- it is not an acceptance
  of the run's result. It is not a separate gate item.
- **D32-18 A predicted field the package does not carry gets a third status** ("Third status: not carried
  by the package"). Ruled 2026-10-02 during planning, after the orchestrator measured that the prediction
  registers `predicted_refusal_position` and `predicted_refusing_check` per control and the sealed package
  carries neither. Rows for these two fields are marked "not carried by the package": neither equal nor
  different, never shown as a match, and not a D32-11 stop. The packet says plainly that the run cannot
  confirm or refute them. Nothing is derived from source in their place. This refines D32-10; only a
  field the package carries can be "equal" or "different".
- **D32-20 `run.exit_code` is marked not carried by the package** ("Not carried by the package
  (Recommended)"). Ruled 2026-10-02 during planning. The prediction registers `run.exit_code` (0) and the
  sealed package has no exit-code key. The row gets the D32-18 treatment: neither equal nor different,
  never shown as a match, not a D32-11 stop. It is not compared with the developer's recorded run output
  or with the certifying replay's exit code; the packet's comparison rests on the package alone.
- **D32-21 A row compared through a mapping may be "equal", and names its rule** ("Equal, each naming its
  rule (Recommended)"). Ruled 2026-10-02 during planning, for the three predicted fields that have no
  same-named field in the package: the refusal code (membership in the control's
  `rationale.condition_codes`), applicability (the control's `unresolved_conditions[].condition_code`),
  and the target repository (the URL composed from `repository_host`, `repository_owner` and
  `repository_name`). Each may be "equal" or "different", and every row states its rule and the exact
  package source it read, so a membership or composition match is not presented as an identical-field
  match. A "different" under any rule is still a D32-11 stop.

### Acceptance gate (ACCEPT-03)
- **D32-13 Three items: each limb, then acceptance** ("Three: each limb, then acceptance (Recommended)").
  ACCOUNTED (every control in the declared assessment scope accounted for), TRACEABLE (every machine
  conclusion traceable to authoritative EMS semantics and retained evidence) and ACCEPTANCE, each its own
  AskUserQuestion call and its own verbatim ruling. Only the ACCEPTANCE item can record the package as
  accepted; it is never inferred from the two limb rulings, and a test proves that.
- **D32-14 Each item offers Meets / Does not meet / Not ruling now** ("Meets / Does not meet / Not ruling
  now (Recommended)"). No option carries a preference when asked. Other records a free-text condition
  verbatim. "Not ruling now" leaves that item unruled and recorded as such; nothing is inferred from it.
- **D32-15 The record is the checkpoint .md plus a closed JSON acceptance record** ("Checkpoint .md plus a
  closed JSON acceptance record (Recommended)"). The checkpoint record (Phase 27/31 pattern) holds the
  verbatim rulings and is committed alone. A `docs/demo1b/` JSON record, written only after that commit,
  binds the package sha256, the consumption record commit, the packet and replay-record digests and the
  ruling commit. Its closed schema makes the verbatim option text and provenance required, and negative
  controls prove an "accepted" record without them is refused.
- **D32-16 The phase closes on any recorded Meets or Does not meet for ACCEPTANCE** ("Any recorded Meets
  or Does not meet (Recommended)"). ACCEPT-03 is satisfied by the developer's verbatim ruling on
  ACCEPTANCE being recorded, whichever way it goes. "Does not meet" is recorded as not accepted and the
  phase closes; no rework, no second run. "Not ruling now" or an unresolved Other on ACCEPTANCE keeps the
  phase open at the gate.

### How far unattended
- **D32-17 Unattended to the gate** ("Unattended to the gate (Recommended)"). As D30-08 and D31-06:
  research, planning, execution, review and fix rounds, the certifying replay and building the packet run
  without stopping.
  - **Stops:** the blocking acceptance gate; any "different" comparison row (D32-11); and the usual
    developer-ruling triggers -- a forced assertion change, an off-limits file, an unlisted SEC-23-01
    trip, a review loop producing new Criticals inside earlier fixes, or an open threat row the
    orchestrator cannot close.

### Fixed by requirement or earlier ruling, not discussed
- The gate is a `checkpoint:human-verify gate="blocking"`: an unruled record, a packet, the
  orchestrator's own AskUserQuestion (one call per item), and a ruling commit made alone. It is never
  auto-approved and never answered by agent-authored text (CLAUDE.md § Human checkpoints).
- The disclosures the packet must carry: W1, the four seamless classes, the absent per-control pass
  criterion, and W2-W5 (ROADMAP Phase 32 criterion 2; start rulings Q1, Q2, Q6).
- The replay runs under `-p tests.aa4_suite_netblock` and writes nowhere under the run directory or
  anywhere else under `evidence/`, which is digest-pinned in `tests/test_aa4_run_record_sink.py`.
- The three DEMO-1A certification tests stay red while `evidence/` exists (DI-31-SUITE-01,
  `b4e853cb38`); no certified file is edited.
- Acceptance is the developer's ruling on the run package, never a compliance conclusion about the
  target (start rulings, "What the rulings say").

### Claude's Discretion
- Exact module, schema, record and file names under `src/hayes_verify/`, `docs/demo1b/` and the phase
  directory; the pinned skip-reason string; the JSON shapes beyond what D32-02, D32-06 and D32-15 name.
- Who launches the certifying replay and how its output is quoted (the D31-05 precedent is a named test
  the orchestrator runs), and where the replayed run writes, provided it is outside `evidence/` and its
  output, which holds private content, is not left in the tree or committed.
- How the review packet presents the material for each limb, provided it adds no option preference and
  no agent conclusion on any item.
- The pinned exception list for the D32-08 vocabulary sweep, provided each exception is counted.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Authority and scope
- `CLAUDE.md` § Scope, § Scope amendment -- v4.1 DEMO-1B one-run acceptance, § Threat models, § Human
  checkpoints, § Environment invariants, § Critical anti-patterns.
- `.planning/v4.0-MILESTONE-START-RULINGS.md` § The DEMO-1 description -- the charter, verbatim, ending in
  the acceptance criterion the gate's three items are built from; Q9 (no aggregate score).
- `.planning/v4.1-MILESTONE-START-RULINGS.md` -- Q1-Q11; Q8 names live-package replay as a safeguard;
  "What the rulings say" fixes acceptance as the developer's ruling, never a compliance conclusion.
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` and
  `27-REVIEW-PACKET.md` -- the ruled target tuple, profile, classes, AUTHZ and SCOPE; the gate-record and
  review-packet pattern.

### Requirements and roadmap
- `.planning/REQUIREMENTS.md` -- ACCEPT-01..03; § Out of Scope.
- `.planning/ROADMAP.md` § Phase 32 -- goal and three success criteria.
- `.planning/milestones/v4.0-REQUIREMENTS.md` -- PACKAGE-03, the byte-identity rule criterion 1 cites.
- `.planning/v4.0-MILESTONE-AUDIT.md` -- W1-W5, the carried limitations the packet discloses.

### The run and its records
- `.planning/v4.1-DEMO1B-CONSUMPTION.json` -- the consumption record (committed alone at `a0117dfbeb`).
- `.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-06-SUMMARY.md` -- the
  developer's run output verbatim, the post-run inspection, and the three observations.
- `.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-RED-OBSERVATIONS.md`
  § 31-06 follow-up -- the three open observations (12 = 3 + 4 + 5; `SECURITY.md` and `CODEOWNERS` absent
  from the tree; why `deploy.yml` was read) and § developer ruling on the packet's workflow-file wording
  (`1e53ee1c3b`, verbatim, with its stated limit); § DI-31-SUITE-01 (the three carried red tests).
- `.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-CHECKPOINT-GO-NO-GO-GATE.md` and
  `31-GO-NO-GO-PACKET.md` -- the gate-record skeleton and packet this phase's gate follows.
- `.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-CONTEXT.md` -- D31-01..06.
- `.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-SECURITY.md` and
  `31-VERIFICATION.md` -- accepted residuals and carried disclosures.

### The prediction
- `docs/demo1b/DEMO_1B_W1_PREDICTION.json` and `DEMO_1B_W1_PREDICTION.md` -- the pre-registered
  prediction (sha256 `33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`); the fields it
  carries define D32-10's comparison.
- `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` -- the W1 refusal chain per control.
- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-02-SUMMARY.md` -- how the prediction was registered.

### Patterns to mirror
- `docs/demo1a/DEMO_1A_CERTIFICATION.json`, `DEMO_1A_CERTIFICATION.md`,
  `DEMO_1A_CERTIFYING_MEASUREMENT.json` -- the JSON-plus-render and measurement-record pattern
  (`not_a_compliance_claim`, `replay_proof`). Read only; no certified file is edited.
- `.planning/phases/30-live-transport-proven-offline/30-CONTEXT.md` -- D30-06 (SEC-23-01
  pre-registration per new module), D30-07 (demo1b network-import gate), D30-11 (routing exemptions).
- `.planning/phases/29-live-contracts-schema-widening/29-CONTEXT.md` -- the closed demo1b schemas and
  the frozen bytes at `9674daa5e1`.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `src/hayes_verify/demo1b_retained_response_replay_provider.py::RetainedResponseReplay`: serves a run
  directory's retained responses as the fetch seam; refuses a tampered body by its recorded digest, an
  out-of-sequence URL, and a non-contiguous or unbound retained set; `unconsumed_artifact_ids()`.
- `src/hayes_verify/demo1b_evidence_acquisition.py::run_live_assessment`: takes an injected fetch, clock,
  registry, profile, target contract, run root and EMS root. The replay drives it with the replay
  provider as fetch.
- `src/hayes_verify/demo1b_retained_response_writer.py`: `RETAINED_RESPONSES_DIRNAME`,
  `PROVENANCE_FIELDS` (the re-retained set D32-03 compares).
- `src/hayes_verify/demo1b_run.py`: the pinned target, SHA, repository id `1147623580`, profile and run
  directory. Read its constants; never invoke the module.
- `tests/test_demo1b_live_assessment_run.py::test_the_live_package_replays_from_retained_responses_alone`:
  the mechanism test over the synthetic corpus, in `tmp_path`.
- `tests/aa4_suite_netblock.py`: the socket block every replay runs under.
- `tests/test_demo1a_certification_replay.py` and `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`: the
  DEMO-1A replay driver and its measurement record.

### Established Patterns
- **Blocking gates** (Phases 21/27/28/29/31): an unruled record, a packet, the orchestrator's own
  AskUserQuestion, a ruling commit made alone, record-shape tests that hold over both the unruled and
  the ruled record.
- **SEC-23-01 pre-registration per new module** (D30-06), routing exemptions earned by a test (D30-11),
  the demo1b network-import gate (D30-07).
- **Closed schemas**: `additionalProperties: false` with negative controls proving rejection fires.
- **Tracking is written by hand.** The guard hook denies the `state.`, `roadmap.` and `requirements.`
  helpers.

### Integration Points
- `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/`: `package.json` and `retained_responses/`
  `RESP-0001..0012` (`.json` and `.body`), 25 files. Gitignored (`.gitignore:12`), untracked, one copy,
  private content. `.gitignore` is a pinned population path and is not edited.
- `tests/test_aa4_run_record_sink.py`: pins the `evidence/` tree state by digest, before and after the
  suite. Any write under `evidence/` turns it red.
- New records land under `docs/demo1b/`; the checkpoint record and review packet land in the phase
  directory.

</code_context>

<specifics>
## Specific Ideas

- The skip of D32-01 must be reachable only when the package is absent. A package that is present but
  does not reproduce is a failure, never a skip. (Follows from the selected option's "It never passes
  without the package"; the planner names the test that proves it.)
- **Not ruled, flagged by the orchestrator after the discussion.** PACKAGE-03 as written
  (`.planning/milestones/v4.0-REQUIREMENTS.md`) is "byte-identical canonical JSON except fields on an
  exactly pinned, non-vacuous volatile allowlist". The option the developer selected for D32-03 said
  "package.json byte-identical" and did not mention the allowlist. The demo1b mechanism test asserts
  strict byte equality with an injected clock. The researcher establishes from source whether the real
  package reproduces under strict equality. If it does, the replay record says so. If it reproduces only
  under the allowlist, or would need any field added to it, that is put to the developer before the
  certifying replay is recorded; it is not settled by an agent.
  **Ruled 2026-10-02: see D32-19.** The paragraph above is left as written.
- D32-03 asks for byte-identical re-retained `.json` records, which carry a retrieval time. The
  researcher confirms from source that the replayed run reproduces those bytes. If it cannot by
  construction, that is a developer-ruling trigger, not a reason to narrow D32-03.
- **Measured by the orchestrator on 2026-10-02, read-only, before planning** (the figures the plans are
  checked against):
  - The prediction registers, per control: `predicted_outcome`, `predicted_applicability`,
    `predicted_condition_codes`, `predicted_refusal_code`, `predicted_refusal_position`,
    `predicted_refusing_check`; and at run level: `exit_code`, `per_state_counts`, `run_status`. It also
    carries seven `falsifiers`, an `ems_pin` and an approved-profile `document_sha256`.
  - Against the sealed package: 21 of 21 outcomes equal; `control_results[].rationale.condition_codes`
    equals `predicted_condition_codes` for 21 of 21 (ordered compare); the predicted refusal code is among
    every control's condition codes; `per_state_counts`, `run_status`, the EMS pin and the profile sha256
    are equal. No "different" row was found on any field the package carries.
  - **The actual condition codes must be read from `control_results[].rationale.condition_codes`.**
    `unresolved_conditions[].condition_code` holds only `APPLICABILITY_UNRESOLVED` per control; comparing
    against it shows 21 false "different" rows.
  - The package carries no refusal position and no refusing check (D32-18).
  - `run_manifest` records `hayes_commit` `016d0e73d8e6e69054dd2dc7c1e4c0b89b0d2e54`, `run_id`
    `RUN-20261001T222230Z-73fa37d7`, start `2026-10-01T22:22:30Z`, finish `2026-10-01T22:22:40Z`; the 12
    retained records carry 5 distinct `retrieved_at_utc` instants. `package.json` is 40403 bytes, LF only.
  - `known_limitations` codes: `LIVE_PACKAGE_NOT_PROMOTED`, `PLATFORM_ALERT_FLAG_MAY_BE_ABSENT`. Evidence
    records: `EV-0001`, `EV-0002`, `EV-1001`, `EV-1002`, `EV-1003`. `evidence_citations` is empty for 21
    of 21 controls.
- D32-08 part 3 and D32-09 meet: the request-ledger figures (3 + 4 + 5) and the evidence record count are
  "listed totals". The planner pins exactly which numeric fields the schema admits.
- The acceptance JSON record of D32-15 is written only after the ruling commit, and it must be able to
  record "not accepted" and "not ruled" as faithfully as "accepted".

</specifics>

<deferred>
## Deferred Ideas

None -- discussion stayed within phase scope.

</deferred>

---

*Phase: 32-demo-1-acceptance-certification*
*Context gathered: 2026-10-02*
