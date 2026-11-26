# Requirements: Hayes Verify — EMS 2.0.3 Wiring

**Defined:** 2026-11-22
**Milestone:** v6.5 EMS 2.0.3 Wiring
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v6.4 requirements are archived at `.planning/milestones/v6.4-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v6.5 start rulings Q0-Q10, `.planning/v6.5-MILESTONE-START-RULINGS.md` (7f408e4c3e Q0-Q8, c0256d6476 Q9-Q10) | **Binding.** A milestone, not a quick task (Q0). Fixture-only, with no run request (Q1). Only the run service is wired (Q2). 2.0.3 replaces v1 in the run service (Q3). Profile `347364b8` is kept and the profile/authority split is ruled (Q4). An offline `ems_v2_` builder writes the same 8-key records (Q5). Every changed output is ruled per file at a blocking checkpoint (Q6). v6.4 Q5/Q8/Q9 are superseded within the seam only (Q7). Phases 62/63/64 (Q8). The summary is confirmed (Q9). Research is done per phase (Q10) |
| The code scoping pass (a read-only Explore subagent at `b44670ea8d`; the orchestrator re-checked the records-file and control-id claims) | Design input only. The forks it found were ruled at Q2-Q7 |
| The v6.4 records: start rulings Q1-Q15, content rulings E1-E5, close rulings C1-C4 (21c43436d8), audit 43a18d3870 | **Not edited.** v6.4 Q5, Q8 and Q9 are superseded for v6.5 by Q7, within the Q2 seam only |
| CLAUDE.md § Scope (unamended) | **Binding.** No live run, live acquisition, run request, push, merge, dispatch, activation or promotion in any phase |

**Each requirement implements a named ruling.** The ruling is cited in brackets at the end of each requirement. Where a
ruled option left a choice to the phase, the requirement says so and picks nothing further. Any existing test whose
outcome changes against the baseline is put to the developer for a ruling, never repaired silently.

**Ids.** v6.5 ids carry a `W` prefix: WGOV, WBLD, WREC, WBIND, WSPLIT, WGATE, WOUT and WREG. None is used anywhere in
the tree.

**Seam (Q2, Q7).** These paths may be edited:

- `src/hayes_verify/run_service_entry.py` and `src/hayes_verify/run_service_request.py`
- `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`
- the tests of those three files
- `tests/test_ems_v2_decision_reader_purity.py` (the not-wired gate)
- the expected and golden outputs that change, each accepted under WOUT-01

New files carry an `ems_v2_` prefix. These are never edited: the 45 files byte-pinned by `tests/test_run_service_pins.py`,
any `demo1a_*`/`demo1b_*` module, the approved profile `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, and
`.gitignore`.

## v6.5 Requirements

### WGOV — Governance (Phase 62)

- [x] **WGOV-01**: `.planning/v6.5-DISPATCH-RULE.md` records the seam above and the rule that an existing file is
  edited only when the plan that edits it lists it. A committed check asserts two things:
  - every v6.5 plan carries a permitted-paths section;
  - every existing-file path that section lists lies inside the seam.

  A baseline of the WREG-01 test set is measured before the first edit. [Q2, Q7]

### WBLD / WREC — Translation (Phase 62)

- [x] **WBLD-01**: A new module `src/hayes_verify/ems_v2_run_records.py` turns the v6.4 reader's decisions for the 21
  `APPROVED_CONTROL_IDS` into the existing closed 8-key applicability record. Each record carries:
  - a citation to commit `1544dc19ba235d732c832d1651895550ed5a265d`, path
    `registry/archive_assessment_applicability_authority_v2.json` and blob `e8637ed0aa`;
  - a new `applicability_source` stamp;
  - a `code` mapped from the decision.

  The exact `decision_state` -> `code` mapping and the stamp value are put to the developer at the phase, never
  chosen by an agent. A decision that is not APPLICABLE never becomes `RESOLVED_APPLICABLE`. It is pure bytes-in,
  with no git, subprocess or environment access. [Q3, Q5]
- [x] **WREC-01**: The builder's output replaces `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`. A test
  re-derives the file byte-for-byte from the vendored copy and the classification record, and asserts that all 21
  records are uniformly stamped and that their ids equal `APPROVED_CONTROL_IDS`. The v1 file's bytes stay recoverable
  from git history, plus the R63-01 negative-control fixture copy (`docs/ems_v2/ems_v2_run_records_v1_negative_control.json`). [Q5; R63-01]

### WBIND / WSPLIT / WGATE — Binding switch (Phase 63)

- [x] **WBIND-01**: The run service binds applicability only to 2.0.3: the sha pin in `run_service_entry.py` and
  `tests/test_run_service_applicability_pin.py`, and the citation identity checked in `run_service_request.py` and in
  `_applicability_bound`. A records file citing 62a8955 or blob 26197f68 is refused, with a committed negative
  control. The run-service import closure and the crash-matrix module lists are unchanged. [Q3, Q5]
- [x] **WSPLIT-01**: The approved profile `347364b8` and its ruling record are unchanged. A committed record states
  that the profile's `ems_pin` (62a8955) governs control selection and that the applicability authority (2.0.3) is
  bound separately. The binding check enforces each pin in its own place, and a named test proves it. [Q4]
- [x] **WGATE-01**: The not-wired gate is narrowed. `ems_v2_decision_reader` may be named only by
  `ems_v2_run_records.py` and its tests, and the reader stays outside every `run_service_*` import closure. Both
  points are asserted by `tests/test_ems_v2_decision_reader_purity.py` with a load-bearing leg. [Q5, Q7]

### WOUT — Outcomes (Phase 64)

- [x] **WOUT-01**: Every expected or golden output that changes because the 21 controls now reach their evaluators
  is regenerated by script, for example `EXPECTED_COUNTS*.json`, `docs/run_service/TERMINAL_RECORD_GOLDEN.json` and
  the fixture-run goldens. Each is shown as a before/after diff at a blocking `checkpoint:human-verify`, with one
  ruling per file, recorded verbatim. It is never accepted by an agent or auto-advanced. A file left unruled stays
  unchanged, and the phase pauses. [Q6]

### WREG — Regression (each phase; verified in Phase 64)

- [x] **WREG-01**: An existing test may change outcome against the WGOV-01 baseline only in two cases: a test named
  by a WBIND/WGATE/WOUT plan, or a golden accepted under WOUT-01. Any other change is put to the developer for each
  test. These hold at every phase end:
  - `git diff --quiet` over the 45 byte-pinned files, the `demo1a_*`/`demo1b_*` modules, the approved profile and
    `.gitignore`;
  - `tests/test_run_service_pins.py` passes.

  Each phase end runs the targeted tests. The full governed six-shard suite runs once, in the background, in Phase 64
  after the WOUT-01 rulings and before the audit, and any outcome change it shows is put to the developer. [Q2, Q7, Q12]

## Out of Scope

| Item | Why |
|---|---|
| Any live run, live acquisition or run request; any CLAUDE.md edit or Scope amendment | Q1; CLAUDE.md § Scope |
| Rewiring `demo1a_run_entrypoint`, `demo1b_evidence_acquisition` or any `demo1a_*`/`demo1b_*` module; moving `OPENING_COMMIT` or any of the 45 byte pins | Q2 |
| A dual v1/v2 path in the run service | Q3 |
| A new or re-approved profile; any change to `347364b8` or to the records that pin it | Q4 |
| Importing the reader at run time; any change to the run-service import closure or the crash-matrix lists | Q5 |
| Any output accepted without a per-file developer ruling | Q6 |
| Editing the v6.4 records (start, content and close rulings, the audit) | Start rulings, "Relation to earlier records" |
| Touching `.gitignore` | Q7; a pinned population path |
| Push, merge, workflow dispatch, binding activation, evidence promotion or target mutation | CLAUDE.md § Scope |
| The developer's uncommitted CLAUDE.md swap and the other modified tracked paths | The developer's own; not agent work, left uncommitted |
| Any agent command or change in the `../ems` sibling tree | CLAUDE.md; v6.4 E1 |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| WGOV-01 | Phase 62 | Complete (0dd8e0c735: .planning/v6.5-DISPATCH-RULE.md and 62-DISPATCH-CHECK.py.txt; self-test made tree-independent 1d8d508c3e (62-06); baseline EV62-B 22583c655c before the first source edit adcb1c1c74; --end HEAD PLANS 8 PROBLEMS 0, SELF-TEST 89/89; 62-VERIFICATION.md SC1 verified, 31d1b00923) |
| WBLD-01 | Phase 62 | Complete (adcb1c1c74: src/hayes_verify/ems_v2_run_records.py and tests/test_ems_v2_run_records.py, stamp EMS_AUTHORITY per D62-01; d747040751: tests/test_ems_v2_run_records_purity.py; review gap closures a459dfb9cc, 62e3cdd89e, a7148bd5d6; round-3 findings carried R62E-03; 62-VERIFICATION.md SC2/SC4 verified, 31d1b00923) |
| WREC-01 | Phase 62 | Complete (D62-03: staged in 62 as docs/ems_v2/ems_v2_run_records_2_0_3.json, 15340 B, sha256 f1570977, re-derived byte-for-byte by test_the_staged_records_equal_a_fresh_derivation; installed over PINNED_APPLICABILITY_RECORDS.json in Phase 63; not ticked after 62; Phase 63: installed by 9478bbf5ce (C63-4, PINNED_APPLICABILITY_RECORDS.json = f1570977), builder pinned by its parsed code and raw bytes (63-08 5291675111, 63-09 ca914aceb5; RV15/RV17); not ticked after 63: 63-VERIFICATION.md does not verify WREC-01, and its clause that the v1 bytes stay recoverable from git history only is not adjudicated against the R63-01 v1 fixture copy; Phase 64: requirement amended per D64-12 by 7e6bfc3242 (C64-W, 64-10) to read 'from git history, plus the R63-01 negative-control fixture copy (docs/ems_v2/ems_v2_run_records_v1_negative_control.json)'; fixture present at HEAD (FIXTURE_PRESENT); ticked by hand at the Phase 64 close before the verifier digest) |
| WBIND-01 | Phases 63, 64.1 (gap A1) | Complete (9478bbf5ce C63-4: PINNED_APPLICABILITY_RECORDS.json installed = f1570977, sha pins in run_service_entry.py and tests/test_run_service_applicability_pin.py, 2.0.3 APPLICABILITY_* constants in run_service_request.py, _applicability_bound/_pinned_records_bound switched; 5ae4d90626 negative control: v1 bytes 149c4187 refused SVC_APPLICABILITY_FILE_DIGEST_MISMATCH, v1 citation refused SVC_APPLICABILITY_FILE_NOT_BOUND, each load-bearing; closures and crash-matrix lists unchanged since f46c390cc9; 63-VERIFICATION.md passed 5/5, 1946c5bb47, SC1/SC4); Phase 64.1 (audit ruling A1 5f26a80403): VERIFY over a miscited applicability set seals FAILED interrupted (D64.1-01; C641-S 4925b5da4d, one _applicability_bound clause in _verified_rebuild; RESUME BLOCKED SVC_APPLICABILITY_NOT_BOUND), STOPTEST/LEGTEST/RESUMETEST in tests/test_run_service_applicability_pin.py; 64.1-VERIFICATION.md passed 4/4, ec13ee85f1; CR641-W1/W2, I1-I4 carried (R641-E2)) |
| WSPLIT-01 | Phase 63 | Complete (6ec911c75a: test_each_pin_is_checked_in_its_own_place, docs/ems_v2/ems_v2_pin_split_record.md, profile byte pin; bea0f18e08 (63-07, RV2): both profile-pin checks named and asserted, record 1ee1f2fc; profile 347364b8 and its ruling record unchanged since f46c390cc9; 63-VERIFICATION.md passed 5/5, 1946c5bb47, SC2) |
| WGATE-01 | Phase 63 | Complete (6e0797f7ae (63-03): exact five-path test-side list and the reader outside every run_service_* import closure in tests/test_ems_v2_decision_reader_purity.py, each with a load-bearing leg; 63-VERIFICATION.md passed 5/5, 1946c5bb47, SC3) |
| WOUT-01 | Phase 64 | Complete (every changed output ruled per file by the developer: 64-WOUT-RULINGS.md fe5497038f..6392f7550d, W01..W14 Accept, P01 Keep old, N01..N07 Rewrite; regenerated by the committed script REGEN tests/test_ems_v2_output_regen.py (1ba442ad05) and applied only by --apply in C64-A1..A6 0726c0d328..30c97d15eb; real-tree judge JUDGE_OK, 64-APPLY-RESULT.md f4620eebcf; CHECK64 D11 / CHECK64R2 (57ed81376b) PROBLEMS 0 over every commit; gap round 64-11..15 closed CR64-01 and WR64-01/02/03/06/07, IN64-04; carried: N07 miscite question, WR64-04/05 (G01/G02), WR64R2-01..04) |
| WREG-01 | Phases 62-64.1 (verified in Phases 64, 64.1) | Complete (Phase 62: baseline EV62-B 22583c655c, 3 demo0 reds accepted as reference R62-B1; phase end CHANGES 0, a286042bd9; no finding, c5b3102bae; Phase 63: phase end EV63-E 1b67a17ea3 CHANGES 126, findings F1-F6 and N1 ruled (63-WREG-RULINGS.md, 634c58d781); the whole-suite check after gap plans 63-07..10 is deferred to Phase 64 (Q12, 63-VERIFICATION.md); Phase 64: full governed suite once at F 2fa5dfca9d (64-RUN-RECORD.md, shards 1+3 re-run clean per D64-13), pre-registered classifier FINDINGS 11, all 11 ruled per test 'Accept the new outcome' (64-WREG-RULINGS.md 150eec8b07..2a9ca29744, SETS_EQUAL); result 64-WREG-RESULT.md 3905c43e15; offline re-check under CLASSIFY-R2 SAME_FINDINGS/SAME_COUNTS (64-WREG-RECHECK.md 2d03a1f3c0); WREG-PIN both forms exit 0); Phase 64.1: full governed suite once at F641 bd3d77e483 (64.1-RUN-RECORD.md, shards 2+3 re-run clean per D64-13, resumed under R641-E1), pre-registered CLASS641 FINDINGS 0, BASELINED 9387, NAMED 8 all PASSED, no question put (64.1-WREG-RESULT.md 1e26fc3199); WREG-PIN both forms exit 0; 64.1-VERIFICATION.md passed 4/4, ec13ee85f1) |

---
*Requirements defined: 2026-11-22 under the v6.5 start rulings Q0-Q10. The wording is the orchestrator's, presented
to the developer for approval.*
