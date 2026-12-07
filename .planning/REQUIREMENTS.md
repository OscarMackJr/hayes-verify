# Requirements: Hayes Verify — RiskMVP One Live Run

**Defined:** 2026-12-04
**Milestone:** v6.7 RiskMVP One Live Run
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v6.6 requirements are archived at `.planning/milestones/v6.6-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v6.7 start rulings Q1-Q7, `.planning/v6.7-MILESTONE-START-RULINGS.md` (Q1-Q6 at fc5b22c89a; Q7 with this file) | **Binding.** The one run (Q1); debt CR69-WR-02, CR69-IN-01..07, WR66/IN66/IN67/CR651 (Q2); the amendment appended after the developer's 8091-B swap (Q3); the full suite once before go/no-go (Q4); summary confirmed (Q5); research skipped (Q6); requirements approved (Q7) |
| v6.6 close ruling C8 (`9c9c4ff436`) | **Binding.** CR69-WR-01/03/04 are fixed first, and owner approval of the amended package is asked again before any run |
| v6.6 records: archive, audit, close rulings C1-C8, `69-REVIEW.md`, `docs/v66_run_package/` | **Not edited**, except the package files RPKG-01 names, if the phase rules to edit them in place. The v6.6 owner approval (`bc00f8ef1a`) and Go (`24dbfe1c27`) stand for v6.6 and do not authorize the amended package |
| CLAUDE.md § Scope | **Binding** until the adopted amendment is appended (RAMD-01). After that it is binding in everything the amendment does not permit |

**Each requirement implements a named ruling.** The ruling is cited in brackets at the end. Where a ruled option left a
choice to the phase, the requirement says so and picks nothing further. Any existing test whose outcome changes
against the v6.6 final suite is put to the developer for each test, never repaired silently.

**Ids.** v6.7 ids carry an `R` prefix: RGOV, RFIX, RDEBT, RREG, RPKG, RGATE, RAMD, RRUN and RREC. None was used
anywhere in the tree at 2026-12-04.

## v6.7 Requirements

### RGOV — Governance

- [x] **RGOV-01**: `.planning/v6.7-DISPATCH-RULE.md` records the v6.7 seam: which existing files each requirement may
  edit, and the rule that an existing file is edited only when the plan that edits it lists it. A committed check
  asserts that every v6.7 plan carries a permitted-paths section and that every existing-file path it lists is inside
  the seam. These are never edited: the `demo1a_*`/`demo1b_*` modules and the DEMO-1A/1B chain, `.gitignore`, the
  v4.1 consumption record and audit marker, the v6.6 gate records (`69-CHECKPOINT-OWNER.md`,
  `69-CHECKPOINT-GONOGO.md`), and the first 8091 bytes of CLAUDE.md. [Q1, Q3]

### RFIX — C8 fixes

- [x] **RFIX-01** (CR69-WR-01): when the fetch's rename retries are exhausted, the command refuses and leaves no
  `<out>.partial` sibling. If the cleanup is itself blocked, the refusal names the leftover path instead of hiding
  it. A named test shows this, and an in-memory load-bearing leg shows the clause matters. [Q1; C8]
- [x] **RFIX-02** (CR69-WR-03): the amendment draft, the walkthrough and the package tests name the amendment base
  as the committed 8091-B CLAUDE.md by length and sha256
  (`0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`), not by a bare byte offset. The developer
  commits the swap first, together with the `tests/demo3_run_request_draft.py` re-pin. No agent edits the first
  8091 bytes. A test fails if the committed base differs. [Q3; C8]
- [x] **RFIX-03** (CR69-WR-04): the two `!` commands use distinct placeholders for the fetch output, the store root
  and the retained set. A check refuses the pair when the run's `--retained-set` is not the fetch's `--out`. A named
  test and a load-bearing leg back it. [Q1; C8]

### RDEBT — Carried debt

- [x] **RDEBT-01** (CR69-WR-02): the gate-record tests fail when a ruled record is missing, and they cross-check the
  owner-approval and go/no-go selections. The v6.7 gate records (RGATE-01..03) get the same treatment. [Q2]
- [x] **RDEBT-02**: CR69-IN-01..07 are each fixed, with one named test or edit per item. [Q2]
- [x] **RDEBT-03**: WR66-01..11, IN66-01..03, IN67-01..05 and the 9 CR651 items (CR651-W1/W2/I1..I3,
  CR651R2-W2/I1/I2, CR651R3-I1), 28 in all, are each fixed. An item whose fix would leave the seam or change a
  byte-pinned file is put to the developer one item at a time. [Q2]
- [x] **RDEBT-04** (added by D71-01): the Phase 70 review debt, CR70-WR-01..04 and CR70-IN-01..07, is fixed
  with one named test or edit per item. WR-01 becomes a run-service refusal of an overlapping store root and
  retained set (D71-02), and WR-03 a whole-file CLAUDE.md pin held until Phase 73 (D71-03). An item whose fix
  would leave the seam or change a byte-pinned file is put to the developer one item at a time. [D71-01]

### RREG — Regression

- [x] **RREG-01**: the full governed six-shard suite runs once, after RFIX and RDEBT and before the gates. It runs in
  the background with Kernel-Power reads, and its ground truth is pre-registered before dispatch. An existing test
  may change outcome against the v6.6 final suite only if a v6.7 plan names it. Any other change is put to the
  developer for each test. Targeted tests run at each phase end. [Q4]

### RPKG — Run package

- [x] **RPKG-01**: the run package is amended for RFIX-02/03: the request, the `RSA-` authorization draft, both `!`
  commands, the amendment draft and the walkthrough. The phase rules whether this is a new directory or an in-place
  edit of `docs/v66_run_package/`. Nothing in it is applied, and no slot is filled by an agent. [Q1; C8]

### RGATE — Gates

Each gate is a blocking `checkpoint:human-verify`. It is asked through the orchestrator's own `AskUserQuestion` and
recorded verbatim. It is never auto-approved, and no agent records a ruling that was not given. A partial ruling closes
only the part it names.

- [x] **RGATE-01**: owner approval of the amended package, asked again under C8. [Q1; C8]
- [x] **RGATE-02**: adoption of the amendment wording, including the owner-approval and run-authorization slot
  values. [Q1, Q3]
- [x] **RGATE-03**: the go/no-go. No run starts before it is performed. [Q1]

### RAMD — Amendment

- [x] **RAMD-01**: the adopted wording is appended to CLAUDE.md after the 8091-B base, append-only. A test asserts
  that the first 8091 bytes keep sha256 `0555b210…` and that the appended text equals the RGATE-02 ruling byte for
  byte. [Q1, Q3]

### RRUN — The run

- [x] **RRUN-01**: the developer runs the fetch command and then the run service, once each, with `! <command>`,
  holding the read-only credential in the developer's own environment. No agent holds the credential or starts
  either command. [Q1]

### RREC — Records

- [x] **RREC-01**: before the run, and on fixtures, a check refuses any fetch or run start once a v6.7 consumption
  record exists, and a named test shows it. The consumption record is written when the first run starts, whatever its
  outcome. [Q1]
- [x] **RREC-02**: after the run, an outcome record cites the sealed local package (not promoted), its terminal state
  and the consumption record. No result is promoted. [Q1]

## Out of Scope

| Item | Why |
|---|---|
| A second run, a re-fetch after the consumption record exists, or any run before RGATE-03 | Q1; CLAUDE.md human checkpoints |
| Push, merge, workflow dispatch, binding activation, evidence promotion or target mutation | Q1; CLAUDE.md § Scope |
| An agent holding the credential, or starting the fetch or the run | Q1; v4.1 precedent |
| An agent editing the first 8091 bytes of CLAUDE.md, or making the developer's swap | Q3 |
| Owner approval, amendment wording or a go/no-go inferred, carried over from v6.6, or recorded by an agent | C8; CLAUDE.md human checkpoints |
| META-66 and the Nyquist frontmatter | Carried as debt (C5, C6) |
| A live mode in any `run_service_*` module; any change to LIVE-04 or to the no-network gates | v6.6 Q5 |
| Reusing or editing `demo1b_github_transport` or any `demo1a_*`/`demo1b_*` module | v6.6 Q5 |
| Real artifacts for controls 030/052/062/075 (they stay labelled synthetic) | v6.6 Q6 |
| Touching `.gitignore`, the v4.1 consumption record or audit marker, or the v6.6 gate records | Pinned paths |
| The other modified tracked paths and the Wave 2D work | The developer's own, left uncommitted |
| Any agent command or change in the `../ems` sibling tree | CLAUDE.md; v6.4 E1 |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| RGOV-01 | Phase 70 | Complete |
| RFIX-01 | Phase 70 | Complete |
| RFIX-02 | Phase 70 | Complete |
| RFIX-03 | Phase 70 | Complete |
| RDEBT-01 | Phase 71 | Complete |
| RDEBT-02 | Phase 71 | Complete |
| RDEBT-03 | Phase 71 | Complete |
| RDEBT-04 | Phase 71 | Complete |
| RREG-01 | Phase 72 | Complete |
| RPKG-01 | Phase 72 | Complete |
| RGATE-01 | Phase 73 | Complete |
| RGATE-02 | Phase 73 | Complete |
| RGATE-03 | Phase 73 | Complete |
| RAMD-01 | Phase 73 | Complete |
| RRUN-01 | Phase 74 | Complete |
| RREC-01 | Phase 72 | Complete |
| RREC-02 | Phase 74 | Complete |

---
*Requirements defined: 2026-12-04 under the v6.7 start rulings Q1-Q7. The wording is the orchestrator's, presented
to the developer for approval (Q7).*
*RDEBT-04 added 2026-12-04 by the developer's Phase 71 discussion ruling D71-01
(`.planning/phases/71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651/71-CONTEXT.md`).*
