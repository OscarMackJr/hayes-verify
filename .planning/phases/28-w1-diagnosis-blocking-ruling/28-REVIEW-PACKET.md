**Prepared by an agent. It rules on nothing.** This is Phase 28's packet for the blocking W1 gate:
the two items the developer must rule on before v4.1 can proceed past its first phase, so they can
be ruled on from the committed diagnosis record and prediction rather than from an agent's summary
of them. Every figure below comes from `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`,
`docs/demo1b/DEMO_1B_W1_PREDICTION.json` and the tests they cite, and
`tests/test_demo1a_w1_gate_record.py` fails if a question, label or description here is dropped or
altered. Nothing here is a ruling, a recommendation or a default.

**How to read it.** § Questions as they will be asked holds each item exactly as the orchestrator
will ask it, header, question and option labels included. The sections after it hold the material
each item names. The ruling itself is recorded, verbatim and by the orchestrator alone, in
`.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md`, which today records
both items as NOT YET ASKED and NOT YET RULED.

**The item list, in the order asked:** TRANSPORT, CRITERION.

**No option label carries a recommendation.** Every option is yours to choose; none is preferred,
suggested or defaulted.

**Independence (D28-12).** TRANSPORT and CRITERION are asked and recorded separately. A partial
ruling closes only its own item: CRITERION is asked and recorded even if TRANSPORT is ruled not to
proceed, and neither item's answer changes how the other is asked or recorded.

**The gate is reached, not performed, until the developer rules.** This checkpoint carries
`gate="blocking"` and is never auto-approved: not by `workflow.auto_advance`, not by
`workflow._auto_chain_active`, not by `workflow.human_verify_mode`, and not by D28-14 or the
standing unattended ruling of 2026-09-17 (run continuously, stop only at blocking gates), which
stop at this gate.

**Where the ruling is recorded:**
`.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md`.

## Already ruled, not asked again

These are the developer's own earlier rulings, and prior orchestrator decisions this phase
inherits without re-opening. This checkpoint does not re-open any of them.

- **The Phase 27 gate rulings**
  (`.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`) --
  target `https://github.com/oscarmackjr-twg/RiskMVP`, commit
  `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, owner approval "Developer is the sole owner and
  committer; approval is this ruling. Dated.", profile "Full profile: 21 controls", classes "All
  six classes", AUTHZ and SCOPE "Adopt as drafted".
- **The v4.1 start rulings Q1-Q11** (`.planning/v4.1-MILESTONE-START-RULINGS.md`) -- especially
  **Q1** ("Diagnose first, then gate", the source of this phase and this gate), **Q2** (the four
  seamless classes -- service, organizational, application, EMS -- stay UNSUPPORTED, disclosed;
  no new seams built), **Q3** (the authorization expires at the close of milestone v4.1, used or
  not), and **Q4** (the developer starts the run, via a `!` command, once the go/no-go gate is
  passed).
- **D28-01 through D28-14** (`.planning/phases/28-w1-diagnosis-blocking-ruling/28-CONTEXT.md`) --
  the diagnosis's reach and EMS pin (D28-01..03), the register handling (D28-04..06), the
  prediction's form (D28-07..10) and this checkpoint's own shape (D28-11..14). None of these
  rulings rules on either item below: they govern how the diagnosis and this packet were built,
  not what the developer decides now.
- **CLAUDE.md's protected 02-06 ruling is protected as recorded** (CLAUDE.md § Critical
  anti-patterns, "Never re-open a genuinely-performed checkpoint"): it is not re-ruled,
  re-verified or re-opened by anything in this phase.

## What the diagnosis found

Measured fixture-only, offline, at EMS pin `62a8955dc28d9458cd1167fad314926e057c31fc`, with
`target_classification=None` because the ruled target contract cannot carry classification
(D22-07, D23-20). Full record: `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`.

- **All 21 approved-profile controls refuse identically.** Each resolves through
  `demo1a_applicability_resolution.py:_entry_refusal` position 4, code
  `EMS_NOT_APPLICABLE_RULE_ABSENT` (applicability `APPLICABILITY_UNRESOLVED`), then falls back
  through `demo1a_profile_approval_gate.py:outcome_when_authority_absent` to outcome
  `UNSUPPORTED`. One distinct tuple across all 21 controls.
- **Leg 1** (all eight classification facts supplied as known) still refuses at position 4 for
  every control: Path C alone moves nothing.
- **Leg 2** (an in-memory rule of the `HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1` shape, injected
  only into a deep copy) moves one control past position 4 once a matching fact is supplied. This
  rule is a Hayes hypothetical, never EMS data: no entry at the pin carries a non-null
  `not_applicable_rule`.
- **Path B** (EMS republishing `default_applicability_result` instead of publishing a real rule)
  is refused at position 3, code `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`, under EMS's own
  `not_applicable_semantics.requires_explicit_controlled_rule`; it is non-viable and not requested
  of EMS.
- **No new or changed EMS authority request.** Every one of the 21 profiled controls already has
  an `EMSREQ-APPLIC-RULES` row in `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md`; the register is
  byte-unchanged.
- **The run-level reading.** A fully-sealed run against the 21 approved controls reports
  `per_state_counts` UNSUPPORTED 21 with every other state 0, together with `run_status
  NO_CONTROL_RESOLVED` and `exit_code 0` -- all at once, never one without the other.
  A green pipeline is not acceptance.
- **The pre-registered prediction.** `docs/demo1b/DEMO_1B_W1_PREDICTION.json`, sha256
  `33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`, was committed alone at
  `bb3c009e3a385d1e6a369ffb99964934f5a84704`, before any transport/live code exists.
  `TRANSPORT_LIVE_PATH_PATTERNS` (`tests/test_demo1a_phase28_governance.py`) constrains Phases
  29-30's module naming so no transport/live commit can precede it.
- **Local EMS HEAD note (2026-09-27, an observation, not a test assertion), quoted verbatim from
  28-04-SUMMARY.md:**
  `{'ems_head': '62a8955dc28d9458cd1167fad314926e057c31fc', 'confirmed_pin':
  '62a8955dc28d9458cd1167fad314926e057c31fc', 'head_differs_from_pin': False,
  'non_null_rule_control_ids': []}`. Local `../ems` HEAD equalled the confirmed pin, and no
  profiled control carried a non-null `not_applicable_rule` there either: this session found no
  divergence from the pin to weigh under TRANSPORT.

Full record, every position and per-control table, every citation: `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`.

## Questions as they will be asked

### TRANSPORT

**Header:** Transport

**Question:** Should v4.1 proceed to the live transport (Phases 29-31)? § TRANSPORT gives the diagnosis, the pre-registered prediction and each option's measured consequence. No option carries a preference. Your answer does not change how the other item is asked or recorded. (28-REVIEW-PACKET.md § TRANSPORT)

- Proceed to transport -- Phases 29-31 build and prove the live transport offline; the run itself waits for Phase 31's blocking go/no-go checkpoint. The pre-registered prediction is 21 of 21 UNSUPPORTED, run_status NO_CONTROL_RESOLVED with exit code 0. The single-use authorization is consumed by the first run started under it, whatever its outcome.
- Hold for new EMS pin -- No transport work starts. The approved profile and the prediction both bind EMS pin 62a8955dc28d9458cd1167fad314926e057c31fc; a new pin needs a new, separately committed prediction (D28-10). The authorization still expires at the close of v4.1, used or not.
- End v4.1 at W1 -- No transport is built and no run happens; the authorization lapses unused at the close of v4.1. The diagnosis and the prediction stand as committed records.

### CRITERION

**Header:** Criterion

**Question:** Is declaring a per-control pass criterion within Hayes's own authority? § CRITERION states what exists today and each option's consequence. No option carries a preference. This item is asked and recorded whatever you ruled on TRANSPORT (D28-12). (28-REVIEW-PACKET.md § CRITERION)

- Within Hayes's authority -- Recorded as within Hayes's own authority. v4.1 declares no criterion: per-control evidence design is a Future requirement. The prediction does not change: every control stops at applicability before any evaluator runs (EVALUATOR_NOT_INVOKED).
- Only as a request to EMS -- Hayes may draft a criterion only as a request in the EMS authority request register, never as a value; it has no effect unless EMS adopts it. The prediction does not change.
- Not Hayes's authority -- Recorded as outside Hayes's own authority. The prediction does not change.

## TRANSPORT

Whether v4.1 proceeds to the live transport (Phases 29-31), given the diagnosis above.

- **Proceed to transport.** Phases 29-31 build and prove the live transport offline; the run
  itself waits for Phase 31's blocking go/no-go checkpoint. The pre-registered prediction is 21 of
  21 UNSUPPORTED, run_status NO_CONTROL_RESOLVED with exit code 0. The single-use authorization
  (CLAUDE.md § Scope amendment) is consumed by the first run started under it, whatever its
  outcome, and expires at the close of v4.1, used or not; the developer starts the run.
- **Hold for new EMS pin.** No transport work starts. The approved profile and the prediction both
  bind EMS pin `62a8955dc28d9458cd1167fad314926e057c31fc`; a new pin needs a new, separately
  committed prediction (D28-10). The authorization still expires at the close of v4.1, used or
  not.
- **End v4.1 at W1.** No transport is built and no run happens; the authorization lapses unused at
  the close of v4.1. The diagnosis and the prediction stand as committed records.

**The single-use authorization's rules (CLAUDE.md § Scope amendment).** Exactly one DEMO-1B run,
consumed by the first run started under it whatever its outcome, expiring at the close of v4.1
used or not; the developer runs the agent-prepared command with `! <command>` and supplies the
read-only credential in the developer's own environment; no agent holds the credential or starts
the run. What counts as started is a question Phase 31 asks; this packet does not answer it.

## CRITERION

Whether declaring a per-control pass criterion is within Hayes's own authority.

**What exists today.** `src/hayes_verify/demo1a_control_evaluators.py`'s own module docstring
states, verbatim: "No per-control pass criterion is declared anywhere in this milestone's source
artifacts." Per-control evidence design -- mapping each repository and platform control to
specific GitHub evidence -- is a Future requirement in `.planning/REQUIREMENTS.md` § Future
Requirements, not v4.1 (start ruling Q6). No criterion of any kind is declared in this milestone's
source, and none is proposed by this packet.

- **Within Hayes's authority.** Recorded as within Hayes's own authority. v4.1 declares no
  criterion: per-control evidence design stays a Future requirement. The prediction does not
  change: every control stops at applicability before any evaluator runs
  (EVALUATOR_NOT_INVOKED).
- **Only as a request to EMS.** Hayes may draft a criterion only as a request in the EMS authority
  request register, never as a value; it has no effect unless EMS adopts it. The prediction does
  not change.
- **Not Hayes's authority.** Recorded as outside Hayes's own authority. The prediction does not
  change.

This item is recorded even if TRANSPORT is ruled not to proceed (D28-12): whether Hayes may
declare a pass criterion is a question about Hayes's own authority, independent of whether v4.1's
one run ever happens.
