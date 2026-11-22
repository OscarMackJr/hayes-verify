# Requirements: Hayes Verify — EMS 2.0.3 Decision Reader

**Defined:** 2026-11-20
**Milestone:** v6.4 EMS 2.0.3 Decision Reader
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v6.3 requirements are archived at `.planning/milestones/v6.3-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| The EMS-2.0.3 re-pin rulings E1-E5, `.planning/EMS-2.0.3-REPIN-RULING.md` (aca959a35f E1-E3, b3246a3762 E4-E5) | **Binding.** Re-pin `62a8955` -> `1544dc19ba235d732c832d1651895550ed5a265d` only once the notice's three verify steps print PASS, the output recorded first (E1), the condition kept (E5); open v6.4 for it (E2); read the published v2 shape, apply the three consumption rules and carry the eight classification facts, each value the developer's (E4). E3 is superseded by E4 and kept as history |
| v6.4 start rulings Q1-Q13, `.planning/v6.4-MILESTONE-START-RULINGS.md` (c5f4072703 Q1-Q4, 5739ec097e Q5-Q12, deda78fbbe Q13) | **Binding.** Fixture-only (Q1); named "v6.4 EMS 2.0.3 Decision Reader" (Q2); targeted tests + audit, no gate packet and no full governed suite (Q3); the code scoped first (Q4); a new 2.0.3 pin + reader, v1 chain unedited (Q5); the developer shows the v2 content and a copy is vendored (Q6); a new target classification record (Q7); a committed decision view, not wired in (Q8); new files only (Q9); verbatim verify record + check (Q10); red tests to the developer one by one (Q11); phases 59-61 (Q12); the summary confirmed (Q13) |
| The code scoping pass (read-only Explore subagent at c5f4072703; load-bearing claims re-checked by the orchestrator) | Design input only. The forks it found were ruled at Q5-Q12 |
| The v6.3 close rulings (df1d4aaa43) and audit (`.planning/v6.3-MILESTONE-AUDIT.md`, c49c9f0cf0) | **Binding, not edited, re-opened or re-ruled.** NEXT and NEXT_NONE keep the v6.0 selections |
| CLAUDE.md § Scope (unamended) | **Binding.** No live run, live acquisition, run request, push, merge, dispatch, activation or promotion in any phase |

**Each requirement implements a named ruling.** The ruling is cited in brackets at the end of each
requirement. Where a ruled option left a choice to the phase, the requirement says so and picks
nothing further. An edit to an existing file, or an existing test a new file turns red, is a finding
for the developer, never fixed silently (Q9, Q11).

**Ids.** v6.4 ids carry an `E` prefix (EGOV, EVER, EPIN, EFACT, EREAD, EVIEW, EREG) so that none
collides with an earlier milestone's ids (the earlier `E` ids ENTRY, EVAL and EXEC are distinct); the
re-pin rulings E1-E5 are cited as rulings, not requirement ids.

**Paths (Q9).** New files only: `src/hayes_verify/ems_v2_decision_reader.py`,
`schemas/ems_v2_*.schema.json`, `tests/test_ems_v2_*.py`, `tests/fixtures/ems_v2/` and `docs/ems_v2/`,
plus `.planning/` records. No existing `src/`, `schemas/`, `tests/` or `scripts/` file is edited, and
`.gitignore` is never touched.

## v6.4 Requirements

### EGOV / EVER / EPIN — Verify and vendor (Phase 59)

- [x] **EGOV-01**: `.planning/v6.4-DISPATCH-RULE.md` records the v6.4 dispatch rule, stating Q9 "New
  files only" with the exact permitted paths above (any edit to an existing file, or any existing test a
  new file turns red, is a finding for the developer) and Q11 (a baseline measured before the first
  edit; any test whose outcome changes against it put to the developer per test, never repaired
  silently); a committed check asserts that every v6.4 plan carries its permitted-paths section.
  [Q9, Q11]
- [x] **EVER-01**: The output of the developer's three EMS verify steps (`--validate --at-pin` at
  `1544dc1`; plain `--validate` at `87a46d1` or later; the notice check, per EMS
  `docs/DEMO3_W1_REQ_001_NOTICE_2_0_3.md` "How to verify"), run by the developer with `!` and never by
  an agent, is committed verbatim by script in a Phase 59 record; a committed check asserts three PASS
  results and the pin sha `1544dc19ba235d732c832d1651895550ed5a265d`. A non-PASS stops for the
  developer. [E1, E5, Q10]
- [x] **EPIN-01**: Only after EVER-01's check passes: a byte-copy of the 2.0.3 authority, shown by the
  developer with `!`, is committed under `tests/fixtures/ems_v2/` with its git blob id; a test checks it
  against `../ems` at the pin when pytest runs; and a committed pin record under `docs/ems_v2/` declares
  `1544dc19ba235d732c832d1651895550ed5a265d` the current Hayes applicability pin. The shipped v1 chain
  (approved profile, run service, goldens, `CONFIRMED_EMS_PIN`, `RECORDED_EMS_PIN`) keeps `62a8955`
  unedited. [Q5, Q6, E1]

### EFACT — Target classification (Phase 60)

- [x] **EFACT-01**: A new schema `schemas/ems_v2_target_classification.schema.json` requires all eight
  facts (`production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`,
  `service_criticality`, `data_classification`), each `KNOWN_TRUE`, `KNOWN_FALSE` or `UNKNOWN`, and a
  committed record carries them for RiskMVP at `42aa362c76980a934fbaa470e603b48c7ef4b0b7`. No pinned
  schema or contract is edited. If the vendored v2 document gives a fact another value form, that is a
  finding for the developer at the phase, not an agent choice. [Q7, E4]
- [x] **EFACT-02**: Each of the eight values is given by the developer one at a time at a blocking human
  checkpoint, never auto-approved, and recorded verbatim; no agent infers or defaults a value; a fact
  left `UNKNOWN` keeps a rule-based control at `APPLICABILITY_UNRESOLVED`. [E4, Q7]

### EREAD / EVIEW — Decision reader (Phase 61)

- [x] **EREAD-01**: A new module `src/hayes_verify/ems_v2_decision_reader.py` reads the v2 authority
  shape at the pin and applies the three consumption rules exactly: `NO_RULE_WILL_BE_PUBLISHED` is a
  decision, never "not applicable"; `NOT_YET_DECIDED` shows as undecided; `UNKNOWN` never resolves to
  not-applicable. It takes the EFACT-01 record as input. Tests use synthetic throwaway repos (the D22-08
  precedent) and the vendored copy. [E4, Q6, Q7]
- [x] **EVIEW-01**: A committed decision view under `docs/ems_v2/` over the 80 controls shows each
  control's decision state, and is regenerated and checked by a test; it is not wired into the
  evaluators or the run service. [Q8]

### EREG — Regression (each phase; verified in Phase 61)

- [x] **EREG-01**: No existing test changes outcome against a baseline measured before the first edit.
  Each phase runs its own tests plus the pin, applicability, demo1a/1b and run_service pin tests:
  `tests/test_run_service_pins.py`, `tests/test_demo1a_applicability_resolution.py`,
  `tests/test_run_service_applicability_pin.py`, `tests/test_demo3_w1_reach.py`,
  `tests/test_demo1a_w1_diagnosis.py`, `tests/test_run_service_crash_matrix.py`,
  `tests/test_demo1a_target_allowlist_pins.py`, `tests/test_demo3_debt_pins.py`,
  `tests/test_demo1a_certification.py` and `tests/test_v62_closing_packet.py`. Any change is put to
  the developer per test. The milestone ends with the audit and close rulings, with no gate packet and
  no full governed suite. [Q11, Q3]

## Out of Scope

| Item | Why |
|---|---|
| Any live run, live acquisition or run request; any CLAUDE.md edit or Scope amendment | Q1; CLAUDE.md § Scope |
| Moving `CONFIRMED_EMS_PIN`, `RECORDED_EMS_PIN` or any v1 constant, the approved profile, `PINNED_APPLICABILITY_RECORDS.json`, a golden or any pinned record | Q5: the v1 chain keeps `62a8955` as recorded history until a later ruling rewires it |
| Wiring the reader or the decision view into the evaluators or the run service | Q8 |
| Editing any existing `src/`, `schemas/`, `tests/` or `scripts/` file; touching `.gitignore` | Q9: new files only |
| Any pin write, vendored copy or pin record before the three verify steps PASS | E1, E5, Q10 |
| A gate packet or the full governed six-shard suite | Q3: targeted tests + audit |
| NEXT/NEXT_NONE | Start rulings, "Relation to earlier records": they keep the v6.0 selections |
| Editing the v6.3 close rulings, the v6.3 audit or the E1-E5 record | Start rulings, "Relation to earlier records" |
| Push, merge, workflow dispatch, binding activation, evidence promotion or target mutation | CLAUDE.md § Scope |
| The developer's uncommitted CLAUDE.md swap and the `tests/demo3_run_request_draft.py` re-pin | The developer's own; not agent work, left uncommitted |
| Any agent command or change in the `../ems` sibling tree | E1 (the verify steps are the developer's, run with `!`); Q6 |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| EGOV-01 | Phase 59 | Complete (c7fb8fe14d: v6.4-DISPATCH-RULE.md; 59-DISPATCH-CHECK PLANS 8 PROBLEMS 0, SELF-TEST 99/99 at e99e08733c) |
| EVER-01 | Phase 59 | Complete (42d8dc050d: 59-EVER01-RECORD.md, paste disclosed under D59-01; b550b89523: tests/test_ems_v2_verify_record.py) |
| EPIN-01 | Phase 59 | Complete (544f011779: copy, blob e8637ed0aa, sidecar and pin record under docs/ems_v2/ per R59-02; dc362449fb: tests/test_ems_v2_pin_copy.py) |
| EFACT-01 | Phase 60 | Complete (f28e3aceec + 147ea67e89: schemas/ems_v2_target_classification.schema.json and tests/test_ems_v2_target_classification.py; 505ab3eb08: docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json; 60-VERIFICATION.md SC1 verified) |
| EFACT-02 | Phase 60 | Complete (26c03b482f: 60-EFACT02-RULING.md, eight answers through the orchestrator's own AskUserQuestion, committed alone; authorship confirmed by the developer at V60-01, a1865c6373; test_the_committed_record_matches_the_ruling) |
| EREAD-01 | Phase 61 | Complete (75980ad9d9: src/hayes_verify/ems_v2_decision_reader.py and tests/test_ems_v2_decision_reader.py; e76eff2c36: tests/test_ems_v2_decision_reader_purity.py; review gap closures 8e1211d468, 28ef73d410, 9abc2bf555, 91fb0e36ca, 134967be60, d391c484ed; fifth review 0C/0W a14026f69e; 61-05 run C 289 passed, ea9e1b5b0d) |
| EVIEW-01 | Phase 61 | Complete (4b01d7bb52: docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md and tests/test_ems_v2_decision_view.py, byte-regenerated; not wired: `git grep -l ems_v2_decision_reader -- src` lists only the module, 61-EREG-RESULT.md, ea9e1b5b0d) |
| EREG-01 | Phases 59-61 (verified in Phase 61) | Complete (9ee825e38b: 61-EREG01-RECORD.md, RUNS A B / CHANGES 0 for Phases 59 (59-EREG-SC5-RESULT.md), 60 and 61; no finding in any phase, the rulings records 59/60/61-EREG-RULINGS.md say no question was asked) |

---
*Requirements defined: 2026-11-20 under the EMS-2.0.3 re-pin rulings E1-E5 and the v6.4 start rulings
Q1-Q13; wording is the orchestrator's, presented to the developer for approval.*
