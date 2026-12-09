# Requirements: Hayes Verify — DEMO-5 Report Contract

**Defined:** 2026-12-06
**Milestone:** v7.0 DEMO-5 Report Contract
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v6.7 requirements are archived at `.planning/milestones/v6.7-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v7.0 start rulings Q1-Q10, `.planning/v7.0-MILESTONE-START-RULINGS.md` (Q1-Q6 bb820eed7e; Q7-Q10, U1 and picks 672c308d98) | **Binding.** v7.0 (Q1); fixtures plus one real render outside the repo (Q2), reading the store and the retained set read-only (Q10); all DEMO-5 outputs except review supplements (Q3); the short-route done rule (Q4); synthetic-evidence disclosure and per-control origin labels (Q7); the six-category mapping ruled at a blocking checkpoint before any renderer code (Q8); "PASS (criterion matched)", never "compliant" (Q9) |
| Demo roadmap § DEMO-5 (`EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md`) | The outputs and the exit criterion: every displayed conclusion traceable to its source and measure; outcome dimensions kept distinct; no coverage percentage shown as compliance |
| `.planning/research/v7.0/RESEARCH.md` (943146fd8e) | Agent-written: vocabularies, traps and candidate checks. Not binding |
| CLAUDE.md § Scope | **Binding in full.** No run, fetch, network access, push, merge, dispatch, activation or evidence promotion |

**Done rule (Q4).** v7.0 is done when every requirement below is verified. Each phase gets one review round.
Findings that break no requirement are carried to a cleanup list, not fixed in v7.0.

**Ids.** v7.0 ids carry a `D5` prefix. None was used anywhere in the tree on 2026-12-06 (`git grep`).

**Enforcement.** Every requirement names the check that enforces it. The plan that introduces a requirement also
creates its check (CLAUDE.md threat-model rule).

## v7.0 Requirements

### D5DIS — Disclosure

- [x] **D5DIS-01**: a dated disclosure record in the Phase 75 directory lists, for each of the 21 v6.7 controls, the
  origin of its cited evidence:
  - target-fetched: 033 and 042;
  - mixed: 039;
  - synthetic fixture: the 14 controls Q7 names (corrected from 13 by Q11);
  - supplied placeholder: 030, 052, 062 and 075.

  The record states that the PASS and HUMAN_REVIEW_REQUIRED results it lists describe the committed fixture, not
  RiskMVP. 74-OUTCOME.md, the WALKTHROUGH and every v6.7 record stay byte-unchanged.

  Enforced by a named test that:
  - re-derives the synthetic-fixture list from the committed `tests/demo3_run_fixtures/clean/manifest.json`;
  - checks it against the record;
  - asserts `git diff --quiet` on the v6.7 records. [Q7]

### D5SEM — Report semantics

- [x] **D5SEM-01**: a semantics table maps every outcome, condition-code, terminal-state and reason-code value that a
  run-service package can carry to exactly one report category, or to "no category" with a reason. It covers the
  values that are schema-legal but never emitted. The agent drafts the table; it is not a ruling. [Q8]
- [x] **D5SEM-02**: the developer rules on the table at a blocking `checkpoint:human-verify`, asked by the
  orchestrator and recorded verbatim. The checkpoint is never auto-approved, even under U1. A partial ruling closes
  only what it rules. No renderer code is committed before the ruling. [Q8; CLAUDE.md human checkpoints]
- [x] **D5SEM-03**: the ruled table is committed as a data file that the report reads.
  - A named test asserts that every value has exactly one category.
  - A second test asserts that an unknown token is refused, not defaulted.
  - The report's category names follow the ruling, and PASS is shown as "PASS (criterion matched)". A named sweep
    asserts that no rendered output contains "compliant" (any case). [Q8, Q9]

### D5SCH — Results schema

- [x] **D5SCH-01**: the canonical results JSON has a Draft 2020-12 schema with `additionalProperties: false` at every
  object level. A named test enforces it, with a planted extra-property negative control. [Q3]
- [x] **D5SCH-02**: the schema admits no score, grade, percentage, ratio or coverage-as-compliance property, and the
  rendered Markdown shows no percentage next to an outcome or category word. A named test enforces each, with a
  planted control. [Q3; roadmap exit]

### D5READ — Read model

- [x] **D5READ-01**: the read model is a pure function of the run records:
  - the package, manifest, terminal record and events;
  - optionally, the retained set's materialised manifest and index, and the consumption record.

  Its rows follow `manifest.control_ids` in order. Enforced by a named test with a reordered-package negative
  control, and an import-closure purity test (no clock, no network, no write). [Q2, Q10]
- [x] **D5READ-02**: every source value is carried verbatim: outcome, condition codes, unresolved_condition,
  mismatch_detail, terminal_state, reason_code and cause_code. Enforced by a round-trip equality test over a fixture
  whose shapes and values are measured from the real v6.7 package. [Q2]

### D5LABEL — Labels

- [x] **D5LABEL-01**: the run-level live-or-fixture label is derived from `manifest.retained_set_sha256` and a match
  against a consumption record, never from `fixture_statement`. `fixture_statement` and `known_limitations` are shown
  verbatim as record text. Enforced by a named three-case test (null; non-null with no record; non-null with a
  matching record) and a load-bearing leg. [Q7; pick P1]
- [x] **D5LABEL-02**: each control and each conclusion shows its evidence origin: target-fetched, synthetic fixture,
  supplied placeholder or mixed. A result resting only on synthetic records is never presented as a finding about
  the target. Enforced by a named test over a fixture that reproduces the v6.7 split (14 synthetic-only, 2
  target-only of which 033 is UNSUPPORTED by design, 1 mixed, 4 placeholders; corrected by Q11). [Q7, Q11]
- [x] **D5LABEL-03**: the four supplied placeholders are labelled synthetic from the record data. A named test
  cross-checks them against the terminal record's `synthetic_controls_label`. [Q7]

### D5RPT — Report

- [x] **D5RPT-01**: the Markdown report contains:
  - an executive summary, with counts per ruled category and per evidence origin and no percentages;
  - a section for each ruled category;
  - control detail, with the support and applicability dimensions;
  - evidence and provenance links;
  - limitations.

  Enforced by a named test asserting each section's presence over every fixture render. Review supplements are out
  (Q3). [Q3]
- [x] **D5TRACE-01**: every number or outcome in the report is a citation into a store-relative record and JSON
  pointer that re-resolves to the printed value (the demo0_report `claim_mismatches` pattern). Enforced by a named
  test returning `[]`, with a planted-drift negative control. [roadmap exit]
- [x] **D5TRACE-02**: every cited evidence record shows `evidence_record_id`, `content_sha256`, origin and source
  class. When the retained set is supplied, its digest is re-verified. Enforced by a named test over the measured
  fixture. [Q10]
- [x] **D5LIM-01**: the limitations section always states:
  - the not-promoted statement;
  - "artifact presence is not operating effectiveness";
  - the synthetic-evidence counts;
  - the keyless-chain limit.

  Enforced by a named presence test. [Q7]
- [x] **D5RED-01**: the rendered output contains no absolute path, no store root and no token shape. The token
  patterns are imported from the existing sweep, not retyped. Enforced by a named test, with one planted control per
  class. [Q3]
- [x] **D5DET-01**: export is deterministic: two renders of the same inputs are byte-identical, with no clock read and
  no environment read. Enforced by a named double-render equality test. [Q3]

### D5REAL — The one real render

- [x] **D5REAL-01**: one read-only render of the v6.7 store and retained set is written outside the repository. A
  written record in the last phase cites the render's sha256 and the input digests. Its checks:
  - the git porcelain count is equal before and after;
  - no file under the store or the retained set changes (sha256 listing compared before and after);
  - no store byte is copied into the repository;
  - a named skip-when-absent test re-renders and compares the sha256 when the store is present. [Q2, Q10]

### D5GOV — Governance

- [x] **D5GOV-01**: no new module carries a pinned prefix (`run_service_`, `aa4_`, `demo1a_`, `demo1b_`, `demo2_`,
  `demo3_`) or the Phase 15 discovery tokens. Every new test file is assigned to a shard in `tests/suite_shards.json`
  by the plan that creates it. Enforced by the existing `test_run_service_pins.py`, the crash-matrix tests,
  `tests/test_demo0_component_discovery.py` and `test_suite_shard_partition.py`, each in the verify set of every
  plan that adds a module or a test file. [picks P3, P4]

## Out of Scope

| Item | Why |
|---|---|
| Review supplements, dispositions and finding owners | DEMO-7 (Q3) |
| The review console | DEMO-6 |
| Any run, fetch, network access, push, merge, dispatch, activation or evidence promotion | CLAUDE.md § Scope |
| Copying any store or retained-set byte into the repository, or committing the real render | Q2, Q10 |
| Changing `fixture_statement`, `known_limitations` or any `run_service_*`/`demo3_*` module | pick P1; the sealed v6.7 record must still validate |
| Editing 74-OUTCOME.md, the WALKTHROUGH or any other v6.7 record | Q7 (disclosure is appended, not edited in) |
| Why the run service bound synthetic records for 14 controls (count corrected under Q11) | DEMO-8 readiness (Q7) |
| Carried debt from v6.7 (CR72, AUD67-1..6) | The post-demo cleanup milestone |
| The Wave 2D paths and the developer's other modified tracked paths | The developer's own, left uncommitted |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| D5DIS-01 | Phase 75 | Complete |
| D5SEM-01 | Phase 75 | Complete |
| D5SEM-02 | Phase 75 | Complete |
| D5SEM-03 | Phase 76 | Complete |
| D5SCH-01 | Phase 76 | Complete |
| D5SCH-02 | Phase 76 (schema clause); Phase 77 (Markdown clause, R76-P4) | Complete |
| D5READ-01 | Phase 76 | Complete |
| D5READ-02 | Phase 76 | Complete |
| D5LABEL-01 | Phase 76 | Complete |
| D5LABEL-02 | Phase 76 | Complete |
| D5LABEL-03 | Phase 76 | Complete |
| D5GOV-01 | Phase 76 | Complete |
| D5RPT-01 | Phase 77 | Complete |
| D5TRACE-01 | Phase 77 | Complete |
| D5TRACE-02 | Phase 77 | Complete |
| D5LIM-01 | Phase 77 | Complete |
| D5RED-01 | Phase 77 | Complete |
| D5DET-01 | Phase 77 | Complete |
| D5REAL-01 | Phase 78 | Complete |

---
*Requirements defined: 2026-12-06 under the v7.0 start rulings Q1-Q10. The wording is the orchestrator's. It was
approved as drafted as an agent pick under the developer's instruction U1 ("continue unattended using
recommendations"), not by a developer ruling, and the developer can amend it.*
