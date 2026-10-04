# Phase 34: Per-Control Evidence Design, W1 Request & Blocking Design Ruling - Context

**Gathered:** 2026-10-04
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 34 delivers, in this order (ROADMAP § Phase 34):
1. **DESIGN-04**: real value lengths and shapes are measured before any schema caps a field, and every
   cap is pinned by a named test against the measured values.
2. **DESIGN-01 / DESIGN-02**: a 21-row per-control evidence-design record (Hayes proposals) and one
   derivation function that gives every control a state and reason, with the counts summing to 21.
3. **W1-01 / W1-02**: a W1 request to EMS for `not_applicable_rule`, filed but not transmitted, and a
   named test showing that under real EMS authority all 21 controls still refuse at applicability.
4. **DESIGN-03**: a blocking `checkpoint:human-verify` gate on the open design forks.
5. The expected counts, pre-registered after the ruling and before Phase 36.

**This discussion ruled no DESIGN-03 fork.** It decided only *how* the phase builds its records and
*how* the checkpoint is run. The forks remain open for the checkpoint itself: the test-only
applicability seam; whether criteria are developer-ruled or Hayes-proposed, and what a control with
no ruled criterion emits; the outcome vocabulary and whether presence-only controls count; how
EMS-class evidence is acquired; and CTRL-033. No answer in this file, and nothing in
`34-DISCUSSION-LOG.md`, may be read as a ruling on any of them. The run-mode choice (D34-21) is not a
DESIGN-03 ruling either.

Fixed before this discussion and not re-opened:
- The 21 control ids and their evidence classes come from
  `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` (start ruling Q2). Every profile row
  has `human_review_triggers: []` and `when_authority_absent: UNSUPPORTED`.
- Layering is additive: new `demo2_*` / `demo3_*` modules and sibling schemas only. Certified and
  pinned demo1a/demo1b code, schemas and records stay byte-stable, as do `.gitignore`, `pyproject.toml`
  and `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md`. No dependency is added, no network-capable
  import, no transport allowlist growth (REQUIREMENTS.md § design decisions).
- A control whose real evidence shape is unknown is recorded UNSUPPORTED with that reason and never
  given an invented shape. The support count is always two numbers, never the bare word "supported".
- Hayes files requests and never sets EMS values (start ruling Q5).
- CLAUDE.md § Scope governs v5.0 unamended: no live run, no live acquisition, no credential use.

Out of scope: acquisition seams (Phase 35), collectors and evaluators (Phase 36), the observations
channel and the package schema (Phases 35/37), and any answer to a DESIGN-03 fork.
</domain>

<decisions>
## Implementation Decisions

All D34-01..21 were selected by the developer at the orchestrator's own AskUserQuestion in the main
session on 2026-10-04 (verbatim selections in `34-DISCUSSION-LOG.md`). Every selection was the option
marked "(Recommended)". Rationale text is the option description as offered, not the developer's words.

### Measurement (DESIGN-04)
- **D34-01 Sealed package: lengths only.** The measurement script reads the sealed v4.1 package
  (`evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698`) read-only and commits only per-field statistics:
  minimum and maximum length, character class, count. It commits no value and no content. It also
  reads committed sources: the approved profile, EMS catalog reads at pin `62a8955d…` through the git
  reader, the recorded transport corpus, and DEMO-0 records. It writes nothing under `evidence/`
  (`evidence/` is digest-pinned in `tests/test_aa4_run_record_sink.py`). RiskMVP is private.
- **D34-02 No exemplar means no cap, recorded unknown.** A field with no real exemplar anywhere (for
  example service, organizational or EMS-class evidence) gets no measured cap, at most a structural
  bound. The measurement record lists it as "no real exemplar", and the pinning test asserts that
  list. No invented cap is allowed (the Phase 32 31-character lesson).
- **D34-03 Scope: this phase's schemas plus a reusable table.** Caps are pinned for every schema
  Phase 34 writes (design record, W1 request, ruling record, counts record). The measurement is
  committed as a field-length table, and Phases 35-37 must cite it by test when they add caps.
- **D34-04 Location: `docs/demo3/` JSON plus a committed script.** The measurement JSON records, per
  source and per field: minimum and maximum length, character class, count and source digest. It is
  produced by a committed, re-runnable script. A test pins the caps against the JSON.

### Design record (DESIGN-01)
- **D34-05 Format: JSON, closed schema and rendered `.md`.** The record is JSON under `docs/demo3/`.
  Its closed sibling schema uses `additionalProperties: false`, puts a `const` "Hayes proposal" label
  on every row, and has negative controls. One renderer produces a `.md` view, checked against the
  JSON, following the Phase 32 packet pattern. The developer reads the `.md` at DESIGN-03.
- **D34-06 Criteria as structured fields plus prose.** Each criterion has closed fields (the
  observation read, the comparison kind, the expected value or shape) and a short prose statement. Any
  threshold not yet ruled (freshness window, sample size, review count, tag pattern) is listed
  explicitly as `unruled`, so an invented threshold is visible. Phase 36 evaluators are checked field
  by field against these fields.
- **D34-07 Unsupported reason as a closed code enum plus a note.** The reason codes form a closed set
  pinned by an equality test (illustrative: `SHAPE_UNKNOWN`, `OWNER_ISSUED_RECORD_ONLY`,
  `EMS_ISSUED_RECORD_ONLY`, `NO_OBSERVABLE_CONTENT`; the planner fixes the final set). Each carries a
  free-text note. The derivation counts controls by reason.
- **D34-08 Named slots per control.** Each row lists its named evidence slots: slot id, evidence class,
  source, and a minimum count that is measured or declared. This replaces the invented
  `EVIDENCE_MINIMUM_RECORD_COUNT = 2`. The CTRL-052 catalog/scope evidence-authority disagreement is
  recorded on its row as found, never remapped.
- **D34-09 Fork dependencies tagged, proposals neutral.** Each row carries a closed list of the
  DESIGN-03 fork ids it depends on (for example `SEAM`, `CRITERIA_SOURCE`, `NO_CRITERION_OUTCOME`,
  `VOCABULARY`, `PRESENCE_ONLY`, `EMS_ACQUISITION`, `CTRL_033`). Rows propose without presuming any
  fork's answer. The checkpoint packet groups rows by fork.
- **D34-10 The record is frozen at the ruling.** The pre-ruling record is committed and digest-pinned
  as exactly what the developer ruled on. The ruling's effect lives in a separate ruling record and in
  the counts record, both citing that digest. Rows are never amended in place to reflect the ruling.

### Derivation (DESIGN-02)
- **D34-11 The ruling is an explicit input.** `derive(rows, ruling)` is written and tested before the
  checkpoint. The ruling is a closed, typed input in which each fork is an admitted value or
  `NOT_RULED`. `NOT_RULED` always resolves to the conservative state, never toward evaluable. After
  DESIGN-03, the recorded ruling is fed in and the counts are committed.
- **D34-12 The packet shows computed per-fork consequences.** Figures such as "admitting the seam moves
  fixture-evaluable from X to Y" are produced by the derivation function and checked by a fidelity
  test. The packet carries no agent-authored figure and no agent conclusion.
- **D34-13 Location: a new pure `src/hayes_verify/demo3_*` module** (for example
  `demo3_support_derivation.py`). It has no I/O beyond its arguments, an import-closure test, and a
  SEC-23-01 outside-glob row pre-registered for it. After adding it, run the Phase 15 discovery-token
  check (`tests/test_demo0_*.py`). Phase 37 reuses it for the comparison.
- **D34-14 A state and reason per control, and two counts.** Each control gets `fixture_evaluable`
  (boolean plus reason code) and `live_reachable` (boolean plus reason code). Each count plus its
  complement sums to 21, asserted. The bare word "supported" is never used.
- **D34-15 `live_reachable` comes from the real applicability result.** The input is the W1-02 result:
  the existing demo1a applicability resolution run at the confirmed EMS pin. Today that gives false
  for all 21, with `EMS_NOT_APPLICABLE_RULE_ABSENT`, as a measured figure rather than a constant. A
  future EMS rule would change it without any edit to the function.
- **D34-16 The pre-registered counts record is built by code.** It is JSON plus `.md` under
  `docs/demo3/`, built by the derivation from the frozen record and the ruling record. It cites both
  digests and the ruling commit, and holds each control's state and reason and the two counts. It
  states that the figures are an expectation, not a measurement. A binding test ties it to the ruling
  commit. It is committed after the ruling and before Phase 36; Phase 37 compares against it.

### W1 (W1-01, W1-02)
- **D34-17 The request is JSON plus `.md` under `docs/demo3/`.** Its closed schema holds: a request id;
  the 21 control ids, read from the profile; `transmission_status` const `NOT_TRANSMITTED`; and a
  no-answer statement. It cites `EMSREQ-APPLIC-RULES` by reference and never edits
  `DEMO_1A_EMS_AUTHORITY_REQUESTS.md`. A sweep test proves the not-transmitted marker is present and
  that no answer or EMS-value text appears. Transmitting the request is the developer's act.
- **D34-18 Bound to v4.1 by digests and the pin.** The request cites:
  - the sha256 of `docs/demo1b/DEMO_1B_W1_PREDICTION.json` (`33228caa…`);
  - the sha256 of the DEMO-1 acceptance packet and acceptance record;
  - EMS pin `62a8955dc28d9458cd1167fad314926e057c31fc`;
  - the target tuple.
  A test recomputes each digest from the committed files.
- **D34-19 W1-02 rests on git reads at the pin plus a live-path sweep.** It uses the same reader basis
  as `tests/test_demo1a_w1_diagnosis.py`: `../ems` read only by git object at `CONFIRMED_EMS_PIN`,
  never its working tree, never written. It asserts 21/21 `EMS_NOT_APPLICABLE_RULE_ABSENT` through the
  real resolution. A second named test sweeps every new `demo2_*` / `demo3_*` module and fixture on the
  live path for any Hayes-supplied EMS value (for example `HAYES_HYPOTHETICAL_*`), and a planted
  negative control proves the sweep fires.

### DESIGN-03 checkpoint mechanics (not its answers)
- **D34-20 One question per fork, each offering "Not ruling now".** There are six questions: `SEAM`,
  `CRITERIA_SOURCE`, `NO_CRITERION_OUTCOME`, `VOCABULARY` / `PRESENCE_ONLY`, `EMS_ACQUISITION` and
  `CTRL_033`. Each has closed options plus "Not ruling now". They are asked only by the orchestrator's
  own AskUserQuestion in the main session, at most 4 per call, and never through a subagent. Each is
  recorded verbatim with the question and options exactly as asked. The checkpoint is never
  auto-approved and never answered by agent text.
  - **The record follows the Phase 32 pattern.** First the review packet is committed: the frozen rows
    grouped by fork, the computed per-fork consequences, and no agent conclusion. Next the checkpoint
    `.md` with the verbatim ruling is committed alone. Then a closed JSON ruling record is built by
    code and bound to that ruling commit; it is the derivation's `ruling` input. If the checkpoint has
    not been performed, the record says it has not been performed.
  - **A partial ruling closes only what it rules.** Counts are pre-registered with unruled forks as
    `NOT_RULED`, which resolves conservatively. Unruled forks are listed as open, and Phase 35/36 work
    that depends on them stays blocked: for example, no EMS-class seam form exists until
    `EMS_ACQUISITION` is ruled. The phase may close on the ruled part.
- **D34-21 Run mode: unattended to the gate.** Planning and execution of DESIGN-04, DESIGN-01/02 and
  W1 run without stopping, then stop at the DESIGN-03 checkpoint (precedent: Phases 28-32).
  Developer-decision stops that arise on the way (forced assertion changes, pinned-file edits) still
  stop.

### Claude's Discretion
- Exact file names under `docs/demo3/`, schema ids, the derivation module name, test module and
  function names. Keep new test modules outside the `test_demo1a_phase*_governance` glob families and
  check the Phase 15 discovery-token rule.
- The final reason-code set and the final fork-id set. Each fork id must map one-to-one to a DESIGN-03
  item named in REQUIREMENTS.md.
- The wording and option lists of each DESIGN-03 question, drawn from the research forks without
  presuming an answer. Any "(Recommended)" marker is labelled as the orchestrator's recommendation.
- How the measurement script handles absence of the sealed package. Follow the Phase 32 precedent: skip
  with a named reason, never fabricate.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Requirements and rulings
- `.planning/REQUIREMENTS.md` — DESIGN-01..04, W1-01, W1-02; design decisions; out-of-scope table
- `.planning/ROADMAP.md` — § Phase 34 (goal, human checkpoint, in-phase order, success criteria);
  § Phases 35-37 (what depends on DESIGN-03 and on the counts)
- `.planning/v5.0-MILESTONE-START-RULINGS.md` — Q2 (21-control profile), Q3, Q5 (W1 as request,
  applicability UNRESOLVED), Q10
- `./CLAUDE.md` — threat-model rule; § Human checkpoints; Environment invariants; Scope

### Research
- `.planning/research/v5.0/SUMMARY.md` — Forks 2, 3, 4, 8, 9, 12, 13 (the DESIGN-03 material, to be
  put to the developer, not decided); support-count definitions; do-not-touch list; per-phase pitfalls
- `.planning/research/v5.0/FEATURES.md` — per-control evidence proposals and realistic expectation
  (agent inference)
- `.planning/research/v5.0/ARCHITECTURE.md` — `docs/demo3/` proposal record, observations beside
  records, layering
- `.planning/research/v5.0/PITFALLS.md` — Pitfalls 3, 4, 5, 7, 8 (fixtures shaped to fit, invented
  counts, presence as effectiveness, Hayes setting EMS values, editing pinned files)

### Inputs read by this phase
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` — the 21 control ids and classes
  (ruled, read-only)
- `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` — § EMSREQ-APPLIC-RULES, § EMSREQ-SCOPE-EVIDENCE
  (cite, never edit)
- `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`, `docs/demo1b/DEMO_1B_W1_PREDICTION.{json,md}` — the v4.1
  W1 measurement (position 4, 21/21)
- `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json`, `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json` — digests
  bound into the W1 request
- `src/hayes_verify/demo1a_applicability_resolution.py` — `_entry_refusal`, `CONFIRMED_EMS_PIN`
- `tests/test_demo1a_w1_diagnosis.py` — the git-reader basis for W1-02
  (`test_reach_every_profiled_control_refuses_rule_absent_and_falls_back_to_unsupported`)

### Pattern precedents
- `.planning/phases/32-demo-1-acceptance-certification/32-CONTEXT.md` — JSON + closed schema +
  rendered `.md`; review packet → ruling committed alone → record built by code, bound to the ruling
- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md` — blocking checkpoint
  record format
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` — how to run the full suite (three serial shards);
  `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` — standing executor rules, cited by dispatches

### Pins this phase must not break
- `tests/test_aa4_run_record_sink.py` — `evidence/` is digest-pinned (the measurement script writes
  nothing there)
- `tests/test_demo1a_reconciliation.py` — `.gitignore` is a pinned population path
- `tests/suite_shards.json` and its partition test — every new `tests/test_*.py` must be assigned to a
  shard
- The line-length carve-out pin, the credential sweep, the network-import confinement test, the
  SEC-23-01 outside-glob tripwire
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable assets
- `src/hayes_verify/demo1a_applicability_resolution.py`: the real applicability resolution at
  `CONFIRMED_EMS_PIN`; this is the W1-02 and `live_reachable` basis (call it, never edit it).
- `hayes_verify.demo1a_git_reader`: git object reads of `../ems` at the pin, as used by the W1
  diagnosis tests.
- The Phase 32 builders, renderers and closed-schema patterns under `tests/` (for example
  `tests/demo1b_acceptance_builder.py`) are patterns to copy; do not import or edit them.
- `tests/aa4_suite_netblock.py` is loaded with `-p` in every pytest command.

### Established patterns
- Records are JSON plus a closed schema with negative controls. A `.md` view comes from one renderer
  with a view check. Figures are populated by function, with fidelity tests.
- Blocking checkpoints follow one sequence: the review packet is committed first, then the verbatim
  ruling is committed alone, then the record is built by code and bound to the ruling commit.
- A new `src/hayes_verify` module needs a SEC-23-01 outside-glob pre-registration and an import-closure
  test. Run `tests/test_demo0_*.py` after adding it (the Phase 15 token collision).
- Long pytest runs go to the background. Read results from pytest's own summary line, never from a
  piped exit code. The full suite is the three serial shards.

### Integration points
- New: `docs/demo3/` (measurement, design record, W1 request, ruling record, counts record, schemas,
  renders), one `src/hayes_verify/demo3_*` derivation module, new `tests/test_demo3_*` modules
  assigned in `tests/suite_shards.json`, and the phase checkpoint `.md`.
- Additive-only edits to governance pins where a new module requires a row. Any forced change to an
  existing assertion is a developer stop.
</code_context>

<specifics>
## Specific Ideas

- The expected live result is `live_reachable` 0 of 21 while W1 stands. It is computed, not asserted:
  D34-15 derives it from the real resolution.
- Agent inference from research, never a target: config-state controls with a bounded path are 009,
  010, 012, 013, 018, 019, 020, 021, 022; presence-bound or definition-limited are 011, 014, 015, 017,
  039, 042, 079; likely unsupported live are 033, 030, 052, 062, 075. The derivation measures. Do not
  pre-register these numbers.
- The DESIGN-03 packet should show, per fork, which rows move and by how much. That is what D34-12's
  computed consequences are for.
</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within phase scope. The DESIGN-03 forks are not deferred: they belong to
this phase's own checkpoint.
</deferred>

---

*Phase: 34-per-control-evidence-design-w1-request-blocking-design-rulin*
*Context gathered: 2026-10-04*
