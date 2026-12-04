# Requirements: Hayes Verify — EMS 2.0.3 Live Demo Readiness

**Defined:** 2026-11-26
**Milestone:** v6.6 EMS 2.0.3 Live Demo Readiness
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v6.5 requirements are archived at `.planning/milestones/v6.5-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v6.6 start rulings Q1-Q10, `.planning/v6.6-MILESTONE-START-RULINGS.md` (238d6bab2b) | **Binding.** Live run via the run service (Q1), ending at a go/no-go gate (Q2); owner approval asked at a gate (Q3); debt first: FINISH_SEAL, CR641-W1/W2, the 15 reds, the re-pin (Q4); a separate fetch command (Q5); the four supplied controls kept and labelled synthetic (Q6); a full re-pin of request and profile (Q7); the full suite as a baseline and once at the end (Q8); summary confirmed (Q9); research skipped (Q10) |
| The scoping pass (a read-only Explore subagent at `ad8ab9ecd3`; the orchestrator re-checked the import, "no fetch" and `NO_RUN_AUTHORIZED` claims) | Design input only |
| The v6.5 records: archive, both audits, the R2 rulings and the close rulings C1-C4 | **Not edited.** WSPLIT-01 is superseded by Q4/Q7. The FINISH_SEAL (R2-3) and CR641 (R641-E2) carries become work items |
| CLAUDE.md § Scope (unamended in v6.6) | **Binding.** No live run, live acquisition, network, push, merge, dispatch, activation or promotion in any phase. The fetch command is proven against a recorded opener only |

**Each requirement implements a named ruling.** The ruling is cited in brackets at the end. Where a ruled option left a
choice to the phase, the requirement says so and picks nothing further. Any existing test whose outcome changes
against the baseline is put to the developer for each test, never repaired silently.

**Ids.** v6.6 ids carry a `D` prefix: DGOV, DDEBT, DRED, DPIN, DOUT, DFETCH, DE2E, DSYN, DPKG, DGATE and DREG. None is
used anywhere in the tree.

## v6.6 Requirements

### DGOV — Governance

- [x] **DGOV-01**: `.planning/v6.6-DISPATCH-RULE.md` records the v6.6 seam: which existing files each requirement may
  edit, and the rule that an existing file is edited only when the plan that edits it lists it. A committed check
  asserts that every v6.6 plan carries a permitted-paths section and that every existing-file path it lists is
  inside the seam. These are never edited: the `demo1a_*`/`demo1b_*` modules, the DEMO-1A/1B chain, `.gitignore`,
  the v4.1 consumption record and audit marker, and the first 8091 bytes of CLAUDE.md. [Q1, Q5, Q7]

### DDEBT — Carried debt

- [x] **DDEBT-01**: FINISH_SEAL refuses an applicability set that does not bind to the 2.0.3 triple, as VERIFY and
  RESUME already do. A named test shows the refusal, and an in-memory load-bearing leg shows the clause matters.
  Neither an existing refusal code nor an existing outcome changes beyond what this test names. [Q4; v6.5 R2-3]
- [x] **DDEBT-02**: CR641-W1 is closed. A dict subclass whose `.get` is overridden cannot pass the binding check
  through `run()`. A named test uses such a subclass. [Q4; 64.1-REVIEW.md CR641-W1]
- [x] **DDEBT-03**: CR641-W2 is closed. The load-bearing leg for the 64.1 binding clause is clause-specific: it
  disarms only that clause, asserts the call count, and adds the assertions the review found missing. [Q4;
  64.1-REVIEW.md CR641-W2]

### DRED — The 15 reds

- [x] **DRED-01**: Each of the 15 tests that were red at both F (Phase 64) and F641 (Phase 64.1) is diagnosed, then
  either fixed or re-baselined. Every re-baseline is ruled by the developer, one test at a time. Recorded
  environmental causes, such as the DEMO-0 provenance tests that read live `../ems` HEAD, are named as such. No
  agent decides that a red is expected. [Q4]

### DPIN / DOUT — Full re-pin to EMS 2.0.3

- [x] **DPIN-01**: The run request carries only the 2.0.3 authority: `ems_authority_pin` cites commit `1544dc19ba235d732c832d1651895550ed5a265d`,
  path `registry/archive_assessment_applicability_authority_v2.json` and blob `e8637ed0aa`, in
  `schemas/run_service_request.schema.json` and in `run_service_request.py`. A request citing 62a8955 or blob 26197f68
  is refused by a named stop with a committed negative control. [Q4, Q7]
- [x] **DPIN-02**: The run service's approved profile pins EMS 2.0.3, which gives a new profile digest. The developer
  approves it at a blocking checkpoint, and the approval is recorded verbatim. The phase puts one choice to the
  developer: whether this is a new profile file (leaving the DEMO-1A profile and its 45 byte pins untouched) or an
  edit to the existing one. A committed record states that the profile/authority split (v6.5 WSPLIT-01) is retired,
  and a named test proves that one pin governs both control selection and applicability. [Q7]
- [x] **DOUT-01**: Every expected or golden output that changes anywhere in v6.6 -- because of DPIN-01/02, DDEBT,
  DE2E-01 or DSYN-01 -- is regenerated by a committed script. Each is shown as a before/after diff at a blocking `checkpoint:human-verify`, with one ruling per
  file, recorded verbatim. No output is ever accepted by an agent. [Q7]

### DFETCH / DE2E / DSYN — Fetch and end to end

- [x] **DFETCH-01**: A new fetch command, whose prefix is not `run_service_*`, fetches RiskMVP at `42aa362c` over
  read-only GitHub (GET only, an allowlist limited to that repository and commit, the token read from the
  developer's environment) and writes a retained set in the exact form `--retained-set` accepts. It is proven only
  against a recorded opener; no test reaches the network. LIVE-04, the run-service no-network gates and the
  crash-matrix module lists stay unchanged, with named tests. [Q1, Q5]
- [x] **DE2E-01**: The 2.0.3-pinned run service consumes a retained set produced by the fetch command through the
  recorded opener, and produces a sealed terminal record and assessment package offline, end to end, in a named
  test. The package states its evidence source plainly (recorded, not live). [Q1, Q5]
- [x] **DSYN-01**: Controls 030, 052, 062 and 075 keep their synthetic supplied placeholders. The package, the
  terminal record and the walkthrough each label them synthetic in words, and a named test asserts the label. [Q6]

### DPKG / DGATE — Run package and gates

- [x] **DPKG-01**: A run package is drafted, and nothing in it is applied. It contains:
  - the run request (RiskMVP @ `42aa362c`, the 2.0.3 profile and the 21 controls);
  - an `RSA-` authorization record draft, scoped to that target, commit and profile, with its window left for the
    developer;
  - the exact `!` commands for the fetch and the run;
  - the text of a CLAUDE.md one-run amendment, to be appended past byte 8091 only when a later milestone opens for
    the run;
  - a demo walkthrough.

  A committed check validates the request and authorization drafts against their schemas. [Q1, Q2, Q3]
- [x] **DGATE-01**: Two blocking checkpoints, each answered by the developer and recorded verbatim, never
  auto-approved:
  - **owner approval** for a live run against RiskMVP, which supersedes nothing until given;
  - **go/no-go** on the run package.

  The milestone ends at the go/no-go gate whatever its answer. No run starts in v6.6. [Q2, Q3]

### DREG — Regression

- [x] **DREG-01**: The full governed six-shard suite runs as a baseline before the first source edit, and once at
  the end, before the go/no-go gate. Both runs are in the background with Kernel-Power reads. An existing test may
  change outcome against the baseline only if a v6.6 plan names it, a DOUT-01 ruling covers it, or a DRED-01 ruling
  covers it. Any other change is put to the developer for each test. Targeted tests run at each phase end. [Q4, Q8]

## Out of Scope

| Item | Why |
|---|---|
| Any live run, live fetch or network access; any CLAUDE.md edit or Scope amendment (the amendment is drafted text only) | Q2; CLAUDE.md § Scope |
| A live mode in `run_service_entry` or any `run_service_*` module; any change to LIVE-04 or to the no-network gates | Q5 |
| Reusing or editing `demo1b_github_transport` or any `demo1a_*`/`demo1b_*` module | Q5 |
| Real artifacts for controls 030/052/062/075 | Q6 |
| Owner approval or a go/no-go answer inferred or recorded by an agent | Q3; CLAUDE.md human checkpoints |
| Editing the v6.5 records (archive, audits, rulings) | Start rulings, scope note |
| Touching `.gitignore`, the v4.1 consumption record or audit marker, or the first 8091 bytes of CLAUDE.md | Pinned paths |
| Push, merge, workflow dispatch, binding activation, evidence promotion or target mutation | CLAUDE.md § Scope |
| The developer's uncommitted CLAUDE.md swap and the other modified tracked paths | The developer's own, left uncommitted |
| Any agent command or change in the `../ems` sibling tree | CLAUDE.md; v6.4 E1 |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| DGOV-01 | Phase 65 | Complete (SC1 under the OQ4 reading, R65-E4) |
| DDEBT-01 | Phase 65, gaps G1/G2 in Phase 65.1 | Complete |
| DDEBT-02 | Phase 65 (CR65-W2 leg in Phase 65.1) | Complete |
| DDEBT-03 | Phase 65 | Complete |
| DRED-01 | Phase 66 | Complete |
| DPIN-01 | Phase 67 | Complete (67-06 C67-P 321e9d0a4f: one 2.0.3 source, SVC_EMS_PIN_SUPERSEDED stage-2 stop with negative control; 67-COMPARE REAL_OK) |
| DPIN-02 | Phase 67 | Complete (CP1 C67-R1 d3d1d04f9a new profile file; CP2 C67-R2 e02f8faa8d digest approved, both verbatim; WSPLIT-01 retirement record and one-pin test 67-07 C67-T 2df4ee02fc) |
| DOUT-01 | Phase 67 (governs Phases 68-69 too) | Complete (Phase 67: 13 files ruled per file, 67-WOUT-RULINGS.md + X13 re-ask 67-WOUT-RULINGS-X13R.md, applied C67-A 3f6ced1ebf; Phase 68: no golden moved; Phase 69: Y01..Y10 ruled per file, 69-WOUT-RULINGS.md, applied C69-A f3eb710b1d; 69-VERIFICATION.md passed 5/5, 32c23b0982) |
| DFETCH-01 | Phase 68 | Complete (riskmvp_fetch.py C68-M 75e438a280; 37 named tests C68-T 1583556607 + C68-G e8abacaee7; 68-VERIFICATION.md SC1-SC3 verified, re-verification 95d5fd1dd0) |
| DE2E-01 | Phase 68 | Complete (offline seal test C68-T 1583556607, chain asserted per R68-02; 68-04 REAL_OK; 68-VERIFICATION.md SC4 verified, re-verification 95d5fd1dd0) |
| DSYN-01 | Phase 69 | Complete (label in run package, terminal record and walkthrough; package.json stays unlabelled per R69-01; tests/test_v66_run_package.py; 69-VERIFICATION.md SC2) |
| DPKG-01 | Phase 69 | Complete (docs/v66_run_package/ 5 files, nothing applied, window unset; 69-VERIFICATION.md SC1; CR69-WR-03 byte-8091 wording carried to the next milestone) |
| DREG-01 | Phase 69 | Complete (final suite at FROZEN f82ae03ab0, 9535 nodes, FINDINGS 1 = R69-07 GONE node (R69-17), judge REAL_OK; 69-COMPARE.md f03b4a4b5a; 69-VERIFICATION.md SC3) |
| DGATE-01 | Phase 69 | Complete (owner "Approve the run package" bc00f8ef1a; go/no-go "Go" 24dbfe1c27; both verbatim, orchestrator AskUserQuestion; no run in v6.6) |

---
*Requirements defined: 2026-11-26 under the v6.6 start rulings Q1-Q10. The wording is the orchestrator's, presented
to the developer for approval. DOUT-01 widened to every v6.6 golden at the roadmap approval (Q12).*
