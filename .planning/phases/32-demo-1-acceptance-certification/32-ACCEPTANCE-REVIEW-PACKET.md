**Prepared by an agent. It rules on nothing.** This is Phase 32's review packet for its blocking acceptance gate (ACCEPT-03): three independent items, so that each can be ruled on from the committed acceptance packet, the committed replay record and the ledger rather than from an agent's summary of them. Every figure below is generated from `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json` and `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json`, and `tests/test_demo1b_acceptance_gate_record.py` proves each one equal to the committed value.

**How to read it.** The section Questions as they will be asked holds each item exactly as the orchestrator will ask it, header, question and option labels included. The sections before it hold the material: Already ruled, not asked again; The package; Replay; Comparison; Observations; Disclosures; and What this packet cannot tell you. The sections after it, ACCOUNTED, TRACEABLE and ACCEPTANCE, point at the material each item names. The two slots under Replay that are marked for the orchestrator's own runs are open.

**The item list, in the order asked:** ACCOUNTED, TRACEABLE, ACCEPTANCE.

**No option label carries a preference.** Every option is yours to choose; none is preferred, suggested or defaulted. **No agent conclusion is offered on any item.** Where this packet repeats a ruling, it quotes the ruling and says whose it is.

**Independence.** ACCOUNTED, TRACEABLE and ACCEPTANCE are asked and recorded separately, each in its own AskUserQuestion call. A partial ruling closes only its own item. Nothing is inferred from the answer on one item about another. The acceptance state follows the ACCEPTANCE item alone (D32-13).

**The gate is reached, not performed, until you rule.** This checkpoint carries gate=blocking and is never auto-approved: not by workflow.auto_advance, not by workflow._auto_chain_active, not by workflow.human_verify_mode, and not by D32-17, all of which stop at this gate. An agent may prepare and present; it may not rule, and it may not record a ruling that was not given.

**Where the ruling is recorded:** `.planning/phases/32-demo-1-acceptance-certification/32-CHECKPOINT-ACCEPTANCE-GATE.md`, which at the time of writing records all three items as NOT YET ASKED and NOT YET RULED. Only the orchestrator writes it, verbatim, and commits it alone.

## Already ruled, not asked again

These are your own earlier rulings, and earlier decisions this phase inherits. This gate does not re-open any of them.

- **The Scope amendment** (CLAUDE.md, Scope amendment for v4.1 DEMO-1B one-run acceptance), adopted at the Phase 27 closing review gate, record `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`, ruling commit `e92a5c7ad69653a36d3b977fa19e79033edbba5c` (the SCOPE and AUTHZ items, each "Adopt as drafted"). It permitted exactly one DEMO-1B run against `https://github.com/oscarmackjr-twg/RiskMVP` at commit `42aa362c76980a934fbaa470e603b48c7ef4b0b7`. That run was made, and the consumption record, committed at `a0117dfbeb998b9ab98c88c49b53ba5a0414d120`, records the authorization as consumed. There is no second run.
- **Phase 28 W1 gate**, record `.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md`, ruling commit `68e88ab4f38139dca5d61cc6b36e20ed6d67c1ef`: "Proceed to transport" and "Only as a request to EMS".
- **Phase 29 contract-review gate**, record `.planning/phases/29-live-contracts-schema-widening/29-CHECKPOINT-CONTRACTS-GATE.md`, ruling commit `9674daa5e1dd840ca81d33225881b3cb5c2b2020`: both items ruled "Approve".
- **Phase 31 go/no-go gate**, record `.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-CHECKPOINT-GO-NO-GO-GATE.md`, ruling commit `7e0c5e413e7c4ef4ac3e904ef98ee98348c2ec0f`: "Go", "Before any request" and "Within amendment".
- **The workflow-file wording ruling** of 2026-10-01, at commit `1e53ee1c3bc50bf31d068c367f5132058fc09bd4`: "the wording doesn't matter to my Go ruling, record that". The record states its own limit: "not an acceptance of the run's result (Phase 32)". It covers the wording gap only.
- **Phase 32 decisions D32-01 to D32-21**, each the developer's own selection, recorded verbatim in `.planning/phases/32-demo-1-acceptance-certification/32-DISCUSSION-LOG.md`:
  - D32-01 "Skip, named reason (Recommended)" -- on a tree without the package the replay test skips with a named reason.
  - D32-02 "Digest-only JSON record (Recommended)" -- the certifying replay is recorded in a committed, digest-only JSON record.
  - D32-03 "Package and retained set (Recommended)" -- identity covers the package and the retained set.
  - D32-04 "Stays one copy, disclosed (Recommended)" -- the package stays one copy, and that is disclosed.
  - D32-05 "Identifiers and digests only (Recommended)" -- the packet carries identifiers and digests only.
  - D32-06 "JSON + schema + rendered .md (Recommended)" -- JSON, a closed schema, and a rendered .md.
  - D32-07 "Built by code from the sealed package (Recommended)" -- the packet is built by code from the sealed package.
  - D32-08 "Schema keys and all text (Recommended)" -- the no-score, no-compliance check covers schema keys and all text.
  - D32-09 "Re-derived by the builder (Recommended)" -- the builder re-derives the three Phase 31 observations from the sealed package.
  - D32-10 "Every field the prediction registered (Recommended)" -- the comparison covers every field the prediction registered.
  - D32-11 "Stop for your ruling first (Recommended)" -- any different row stops for the developer before the gate.
  - D32-12 "Yes, as a disclosure with the ruling cited (Recommended)" -- the workflow-file wording gap is a disclosure, with the ruling cited.
  - D32-13 "Three: each limb, then acceptance (Recommended)" -- three items, asked and recorded separately.
  - D32-14 "Meets / Does not meet / Not ruling now (Recommended)" -- each item offers three options, with no preference marked when asked.
  - D32-15 "Checkpoint .md plus a closed JSON acceptance record (Recommended)" -- the record is the checkpoint file plus a closed JSON acceptance record.
  - D32-16 "Any recorded Meets or Does not meet (Recommended)" -- the phase closes on a recorded ruling on ACCEPTANCE, whichever way it goes.
  - D32-17 "Unattended to the gate (Recommended)" -- the phase runs unattended to this gate and stops there.
  - D32-18 "Third status: not carried by the package" -- a predicted field the package does not carry has a third status.
  - D32-19 "Strict, with disclosed injection" -- the certifying replay is recorded under strict identity, with its injected inputs disclosed.
  - D32-20 "Not carried by the package (Recommended)" -- the run exit code is marked not carried by the package.
  - D32-21 "Equal, each naming its rule (Recommended)" -- a row compared through a mapping may be marked equal, and names its rule.

What these leave open, and what this gate asks, is the three items below and nothing else.

## The package

The sealed DEMO-1B package, as the committed acceptance packet records it. Each line is generated from the committed JSON.

- package sha256: `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`
- package kind: `DEMO1B_LIVE_ASSESSMENT_PACKAGE`
- target id: `TARGET-riskmvp-live`
- target commit: `42aa362c76980a934fbaa470e603b48c7ef4b0b7`
- run status: `NO_CONTROL_RESOLVED`
- control count: `21`
- controls AUTHORITY_GAP: `0`
- controls FAIL: `0`
- controls HUMAN_REVIEW_REQUIRED: `0`
- controls NOT_APPLICABLE: `0`
- controls PASS: `0`
- controls UNSUPPORTED: `21`

The package is one copy on this machine; the replay can be performed again only while that copy exists.

## Replay

The certifying replay record is `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json`, and the acceptance packet cites it. Each line is generated from the committed record.

- replay record sha256: `71d73e2c4fe1795a0dc09c0db0d5fde32c1f5364f3082df692c96edc6ac78082`
- output sha256: `ca8e761febd7ee64921f0a6baab1e424dd884ea9aa48f625a2e4b8671d1c106c`
- sealed package sha256: `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`
- replayed package sha256: `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`
- retained files compared: `24`
- artifacts consumed: `12`
- measured at head: `8d8ff98f62afd5854cb86c59e3db20d41eb3399d`

The command it was measured by: `./.venv/Scripts/python.exe -m pytest -q -s -p tests.aa4_suite_netblock "tests/test_demo1b_live_package_replay.py::test_the_sealed_live_package_replays_byte_identically_from_its_retained_responses"`

The record's two pinned statements. What it proves: Given the two injected clock readings and the injected HEAD identity, the run reproduces the sealed package.json and all 24 retained files byte for byte from the retained responses alone, with no network access. What it does not prove: It does not independently reproduce the two instants or the HEAD identity; they are read from the sealed package and supplied. It is not acceptance and it says nothing about the target repository.

The injected inputs, which the record names: the sealed start instant 2026-10-01T22:22:30Z, the sealed finish instant 2026-10-01T22:22:40Z and the sealed HEAD identity 016d0e73d8e6e69054dd2dc7c1e4c0b89b0d2e54. The identity rule is D32-19, "Strict, with disclosed injection": no pointer is stripped and no allowlist is used.

### Executor's run (32-02)

Run by the 32-02 executor and recorded in `32-RED-OBSERVATIONS.md` under 32-02 Task 2: the summary line `1 passed in 8.09s`, exit code 0, measured at HEAD 8d8ff98f62afd5854cb86c59e3db20d41eb3399d.

### Orchestrator's own certifying replay

Run by the orchestrator in the main session at the first parent of the commit that adds this text (the review packet is committed alone; the full hash is in 32-RED-OBSERVATIONS.md), with the command above: the summary line `1 passed in 7.53s`, exit code 0, one BEGIN and one END marker. The text between the markers, CRLF normalised to LF with each line LF-terminated, has sha256 `ca8e761febd7ee64921f0a6baab1e424dd884ea9aa48f625a2e4b8671d1c106c`, equal to the committed record's `output_sha256`. 0 `demo1b-replay-*` directories were left in the temp directory and the porcelain count was unchanged at 265.

### Orchestrator's own packet rebuild and sweeps

Run by the orchestrator in the main session at the first parent of the commit that adds this text (the review packet is committed alone; the full hash is in 32-RED-OBSERVATIONS.md): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_acceptance_packet.py` read `39 passed in 2.30s`. That file rebuilds the packet from the sealed package and pins it by digest, checks the view is the renderer's output, and runs the body-byte, vocabulary and integer sweeps.

## Comparison

The pre-registered prediction is `docs/demo1b/DEMO_1B_W1_PREDICTION.json`, sha256 `33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`, committed in Phase 28 before the run. The comparison below is the committed acceptance packet's, row by row.

Each row is marked by code and names its rule and the package source it read. There is no summary and no verdict. A row marked NOT_CARRIED_BY_THE_PACKAGE is neither a match nor a divergence: the run cannot confirm or refute that predicted field. A row whose rule is IS_MEMBER_OF, EQUALS_MAPPED_FIELD or EQUALS_COMPOSED_REPOSITORY_URL is compared through that rule; EQUAL on such a row is a match under the rule, not an identical-field match.

- per-control rows EQUAL: `84`
- per-control rows NOT_CARRIED_BY_THE_PACKAGE: `42`
- run-level rows EQUAL: `7`
- run-level rows NOT_CARRIED_BY_THE_PACKAGE: `1`

A count is not a verdict.

The refusal position and the refusing check of each control (D32-18), and the run exit code (D32-20), carry the status NOT_CARRIED_BY_THE_PACKAGE. The package does not hold them, so the run cannot confirm or refute them, and nothing was read in their place. The developer's selections were "Third status: not carried by the package" for D32-18 and "Not carried by the package (Recommended)" for D32-20.

Three rows are compared through a rule (D32-21, selected as "Equal, each naming its rule (Recommended)"): predicted_refusal_code by IS_MEMBER_OF over the control's condition codes; predicted_applicability by EQUALS_MAPPED_FIELD against the control's unresolved-condition code; and target.repository by EQUALS_COMPOSED_REPOSITORY_URL. EQUAL on such a row means equal under that rule, not an identical field.

The run-level rows, in full:

| field | predicted | observed | rule | status | observed source |
|---|---|---|---|---|---|
| run.exit_code | 0 | null | NOT_COMPARED | NOT_CARRIED_BY_THE_PACKAGE | null |
| run.per_state_counts | {"AUTHORITY_GAP":0,"FAIL":0,"HUMAN_REVIEW_REQUIRED":0,"NOT_APPLICABLE":0,"PASS":0,"UNSUPPORTED":21} | {"AUTHORITY_GAP":0,"FAIL":0,"HUMAN_REVIEW_REQUIRED":0,"NOT_APPLICABLE":0,"PASS":0,"UNSUPPORTED":21} | EQUALS | EQUAL | per_state_counts |
| run.run_status | "NO_CONTROL_RESOLVED" | "NO_CONTROL_RESOLVED" | EQUALS | EQUAL | run_status |
| ems_pin | "62a8955dc28d9458cd1167fad314926e057c31fc" | "62a8955dc28d9458cd1167fad314926e057c31fc" | EQUALS | EQUAL | authority_binding.ems_commit |
| approved_profile.document_sha256 | "347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74" | "347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74" | EQUALS | EQUAL | authority_binding.supported_control_profile_sha256 |
| target.commit | "42aa362c76980a934fbaa470e603b48c7ef4b0b7" | "42aa362c76980a934fbaa470e603b48c7ef4b0b7" | EQUALS | EQUAL | target_binding.target_contract.repository.commit_sha |
| target.repository | "https://github.com/oscarmackjr-twg/RiskMVP" | "https://github.com/oscarmackjr-twg/RiskMVP" | EQUALS_COMPOSED_REPOSITORY_URL | EQUAL | target_binding.target_contract.repository.{repository_host,repository_owner,repository_name} |
| controls[].control_id | ["EMS-CTRL-009","EMS-CTRL-010","EMS-CTRL-011","EMS-CTRL-012","EMS-CTRL-013","EMS-CTRL-014","EMS-CTRL-015","EMS-CTRL-017","EMS-CTRL-018","EMS-CTRL-019","EMS-CTRL-020","EMS-CTRL-021","EMS-CTRL-022","EMS-CTRL-030","EMS-CTRL-033","EMS-CTRL-039","EMS-CTRL-042","EMS-CTRL-052","EMS-CTRL-062","EMS-CTRL-075","EMS-CTRL-079"] | ["EMS-CTRL-009","EMS-CTRL-010","EMS-CTRL-011","EMS-CTRL-012","EMS-CTRL-013","EMS-CTRL-014","EMS-CTRL-015","EMS-CTRL-017","EMS-CTRL-018","EMS-CTRL-019","EMS-CTRL-020","EMS-CTRL-021","EMS-CTRL-022","EMS-CTRL-030","EMS-CTRL-033","EMS-CTRL-039","EMS-CTRL-042","EMS-CTRL-052","EMS-CTRL-062","EMS-CTRL-075","EMS-CTRL-079"] | ORDERED_LIST_EQUALS | EQUAL | control_results[].control_id |

The six row statuses of each control, in the pinned field order predicted_outcome, predicted_applicability, predicted_condition_codes, predicted_refusal_code, predicted_refusal_position, predicted_refusing_check:

- EMS-CTRL-009: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-010: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-011: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-012: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-013: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-014: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-015: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-017: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-018: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-019: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-020: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-021: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-022: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-030: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-033: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-039: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-042: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-052: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-062: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-075: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`
- EMS-CTRL-079: `EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE`

The seven falsifiers, as registered in the prediction, with no status beside them:

- Any control's outcome is other than UNSUPPORTED.
- Any control's refusal code is other than EMS_NOT_APPLICABLE_RULE_ABSENT, or its condition codes differ from the three predicted.
- per_state_counts is other than UNSUPPORTED 21 with every other state 0.
- run_status is other than NO_CONTROL_RESOLVED, or the exit code is other than 0.
- An acquisition read error (403, 404, rate limit, truncated or paginated-away listing) produces a governed stop instead of a sealed package.
- Applicability is resolved at an EMS commit other than ems_pin, or against a profile whose document_sha256 differs from approved_profile.document_sha256.
- The run's control set differs from the 21 control ids named here.

## Observations

Nothing in this section was registered by the prediction. None of it is compared with the prediction and none of it is shown as a match.

- requests TARGET_RESOLUTION: `3`
- requests REPOSITORY_PROVIDER: `4`
- requests PLATFORM_PROVIDER: `5`
- requests total: `12`
- evidence record ids: `EV-0001, EV-0002, EV-1001, EV-1002, EV-1003`
- evidence records: `5`
- README.md listed in retained tree: `true`
- SECURITY.md listed in retained tree: `false`
- CODEOWNERS listed in retained tree: `false`
- .github/workflows/ci.yml listed in retained tree: `true`
- retained tree entries: `488`
- retained tree truncated: `false`

Measured in the sealed package: evidence_citations is empty for 21 of 21 control results. The committed packet shows the same as an empty evidence_citation_ids list on each of its 21 controls.

## Disclosures

The thirteen entries of the committed acceptance packet, by id, title and statement, in the packet's order.

### W1 -- Evaluators were never exercised on real inputs through the entry point

The v4.0 milestone audit records "W1: evaluators never exercised on real inputs through the entry point -- every real run stops all 21 controls at APPLICABILITY_UNRESOLVED (disclosed known limitation KL-RESULT-02-UNREACHABLE / KL-ALL-CONTROLS-UNSUPPORTED); EVALUATE-01..03, RESULT-02/04, PROFILE-04, ENTRY-01". The start ruling on that audit item selected "Diagnose first, then gate (Recommended)". All 21 controls resolved UNSUPPORTED at applicability in this run.

### W2 -- The certification replay compared more loosely than the package contract

The v4.0 milestone audit records "W2: certification replay compares via _golden_reproduces, which also ignores /run_manifest/hayes_commit and amends known_limitations -- looser than PACKAGE-03's pinned 3-pointer rule; disclosed only in the measurement record". This phase's replay strips no pointer and uses no allowlist; it injects instead (see REPLAY_INJECTED_INPUTS).

### W3 -- The committed goldens are amended entry-point output

The v4.0 milestone audit records "W3: committed goldens are amended entry-point output (FIXTURE_RUN_NOT_A_REAL_ASSESSMENT appended by test code), not raw sealed bytes". Carried from the v4.0 audit; it concerns the DEMO-1A goldens, not this package.

### W4 -- The profile-refusal flow has no golden or replay proof

The v4.0 milestone audit records "W4: the profile-refusal flow (exit 7) has no golden or replay proof; unit tests only". Carried from the v4.0 audit.

### W5 -- A replay trusts caller-supplied registry, seams and EMS root

The v4.0 milestone audit records "W5: replay trusts caller-supplied registry/seams/ems_repository_root (accepted by R26-04, T-26-94)". Carried from the v4.0 audit; this phase's replay also takes its registry, seams and EMS root from the run's own pinned inputs.

### SEAMLESS_CLASSES -- Four evidence classes have no acquisition seam

The start ruling on the four evidence classes without an acquisition seam selected "Leave UNSUPPORTED, disclosed (Recommended)". The service, organizational, application and EMS evidence classes have no acquisition seam. The run acquired repository and platform evidence only.

### NO_PER_CONTROL_PASS_CRITERION -- No per-control pass criterion exists

The start ruling on what the live transport acquires selected "Live mirror of fixture shape (Recommended)". The ruling on whether declaring a per-control pass criterion is within Hayes's own authority selected "Only as a request to EMS". No per-control pass criterion exists. Hayes sets no EMS value.

### WORKFLOW_FILE_WORDING -- The go/no-go packet's wording about the workflow file

The go/no-go packet's token section reads "including the workflow file (EMS-CTRL-042, D30-04)". The developer ruled, on 2026-10-01, "the wording doesn't matter to my Go ruling, record that", and the record states the limit of that ruling: "not an acceptance of the run's result (Phase 32)". The go/no-go packet said "the workflow file", singular. The run read two workflow files, .github/workflows/ci.yml and .github/workflows/deploy.yml. The developer's ruling covers that wording gap only.

### ONE_COPY -- The package is one copy

The developer's selection on the replay proof's durability was "Stays one copy, disclosed (Recommended)". The package is one copy on this machine, gitignored and uncommitted. The replay can be performed again only while that copy exists. The committed replay record is what survives its loss.

### REPLAY_INJECTED_INPUTS -- The replay was given its clock readings and HEAD identity

The developer's selection on the replay identity rule was "Strict, with disclosed injection". The replay was given the sealed start and finish instants and the sealed HEAD identity. It proves the run is deterministic given them; it does not independently reproduce them.

### PREDICTED_FIELDS_NOT_CARRIED -- Predicted fields the package does not carry

The developer's selection for the refusal position and refusing check (D32-18) was "Third status: not carried by the package". The developer's selection for the run exit code (D32-20) was "Not carried by the package (Recommended)". The prediction registers a refusal position and a refusing check per control (D32-18), and a run exit code (D32-20). The package carries none of them. The run cannot confirm or refute them. Nothing was derived from source in their place, and the exit code is not compared with the recorded run output or with the replay.

### ROWS_COMPARED_THROUGH_A_RULE -- Three rows are compared through a rule

The developer's selection for rows compared through a mapping (D32-21) was "Equal, each naming its rule (Recommended)". Three predicted fields have no same-named field in the package and are compared through a rule (D32-21): the refusal code by membership in the control's condition codes, applicability against the control's unresolved-condition code, and the target repository against the address composed from host, owner and name. Each such row names its rule and the package source it read. EQUAL on these rows is a match under the rule, not an identical-field match.

### REPLAY_AND_EXIT_ARE_NOT_ACCEPTANCE -- A replay, an exit code and a sealed package are not acceptance

The committed prediction's reading rule says "a green pipeline is not acceptance". Exit code 0, a byte-identical replay and a sealed package are not acceptance.

## What this packet cannot tell you

- Exit code 0, a byte-identical replay and a sealed package are not acceptance.
- It is not a compliance conclusion about the target.
- Whether a recorded ruling is authentic is not something any test can prove; that is what the human checkpoint is for (CLAUDE.md, Human checkpoints). The tests named here prove this packet's figures and wording, and nothing about its rulings.

## Questions as they will be asked

### ACCOUNTED

**Header:** Accounted

**Question:** The DEMO-1 charter's acceptance criterion has two limbs. This item asks the first only. For the one sealed DEMO-1B package (sha256 7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e): is every control in the declared assessment scope accounted for? § ACCOUNTED presents, as measured, the 21 control results, the per-state counts and the comparison with the pre-registered prediction. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim. Your answer here decides nothing about TRACEABLE or ACCEPTANCE. (32-ACCEPTANCE-REVIEW-PACKET.md § ACCOUNTED)

- Meets -- Recorded as: this limb is met. The record states only that; it decides nothing about TRACEABLE or ACCEPTANCE.
- Does not meet -- Recorded as: this limb is not met. The record states only that; it decides nothing about TRACEABLE or ACCEPTANCE.
- Not ruling now -- This limb stays recorded as not ruled. Nothing is inferred from it.

### TRACEABLE

**Header:** Traceable

**Question:** This item asks the second limb only. For the same sealed package: is every machine conclusion traceable to authoritative EMS semantics and retained evidence? § TRACEABLE presents, as measured, each control's condition codes and applicability-rule citation, the evidence records and which controls cite them, the retained-request ledger, the certifying replay record and the disclosures. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim. Your answer here decides nothing about ACCOUNTED or ACCEPTANCE. (32-ACCEPTANCE-REVIEW-PACKET.md § TRACEABLE)

- Meets -- Recorded as: this limb is met. The record states only that; it decides nothing about ACCOUNTED or ACCEPTANCE.
- Does not meet -- Recorded as: this limb is not met. The record states only that; it decides nothing about ACCOUNTED or ACCEPTANCE.
- Not ruling now -- This limb stays recorded as not ruled. Nothing is inferred from it.

### ACCEPTANCE

**Header:** Acceptance

**Question:** Does the one sealed DEMO-1B package meet the DEMO-1 charter's acceptance criterion: that an independently selected external codebase can be assessed end-to-end with every control in the declared assessment scope accounted for and every machine conclusion traceable to authoritative EMS semantics and retained evidence? This is your ruling on the run package; it is not a conclusion about the target repository. Exit code 0, a byte-identical replay and a sealed package are not acceptance, and nothing is inferred from your answers on ACCOUNTED or TRACEABLE. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the phase stays open until you resolve it. (32-ACCEPTANCE-REVIEW-PACKET.md § ACCEPTANCE)

- Meets -- Recorded as: the package meets the acceptance criterion. The acceptance record then states ACCEPTED, bound to this ruling's commit. Phase 32 can then close.
- Does not meet -- Recorded as: the package does not meet the acceptance criterion. The acceptance record then states NOT_ACCEPTED, bound to this ruling's commit. Phase 32 can then close; there is no rework and no second run.
- Not ruling now -- The item stays recorded as not ruled. The acceptance record then states NOT_RULED, and Phase 32 stays open at this gate.

## ACCOUNTED

> Its acceptance criterion is that an independently selected external codebase can be assessed end-to-end with every control in the declared assessment scope accounted for and every machine conclusion traceable to authoritative EMS semantics and retained evidence.

Where the material for this item is:

- The control list: the controls in `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json` and `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.md`, and the status line for each control under Comparison.
- The per-state counts: the lines under The package that begin with controls and a state name.
- The comparison with the pre-registered prediction `docs/demo1b/DEMO_1B_W1_PREDICTION.json`: the section Comparison, with its run-level table and its falsifiers.
- The rows that carry no comparison, and the rows compared through a rule: the two paragraphs on D32-18, D32-20 and D32-21 under Comparison.

## TRACEABLE

> Its acceptance criterion is that an independently selected external codebase can be assessed end-to-end with every control in the declared assessment scope accounted for and every machine conclusion traceable to authoritative EMS semantics and retained evidence.

Where the material for this item is:

- The condition codes and the applicability-rule citation paths of each control: `condition_codes` and `applicability_rule_citation_paths` in `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json`, and `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.md`.
- The evidence records and which controls cite them: the evidence record lines under Observations, and `evidence_citation_ids` per control in the packet JSON.
- The retained-request ledger: the request lines under Observations, and the ledger `32-RED-OBSERVATIONS.md`.
- The certifying replay record: the section Replay.
- The disclosures W1, SEAMLESS_CLASSES and NO_PER_CONTROL_PASS_CRITERION: the section Disclosures.

## ACCEPTANCE

> Its acceptance criterion is that an independently selected external codebase can be assessed end-to-end with every control in the declared assessment scope accounted for and every machine conclusion traceable to authoritative EMS semantics and retained evidence.

Where the material for this item is:

- The material under ACCOUNTED and under TRACEABLE above, read for what each limb names and for nothing it does not name.
- The section What this packet cannot tell you.
- The acceptance state follows this item alone (D32-13); nothing is carried over from the other two.

## After the ruling

The ruling is recorded verbatim in the checkpoint record and committed alone. Only then is `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json` built by code from the committed record. It states ACCEPTED, NOT_ACCEPTED, NOT_RULED or OTHER_UNRESOLVED from the ACCEPTANCE item alone (`test_the_acceptance_state_is_a_function_of_the_acceptance_item_alone`).

The phase can close on a recorded "Meets" or "Does not meet" for ACCEPTANCE and stays open on "Not ruling now" or an unresolved Other (D32-16).

Nothing follows for the target.
