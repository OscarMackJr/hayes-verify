# Requirements: Hayes Verify — DEMO-1B One-Run Acceptance

**Defined:** 2026-09-27
**Milestone:** v4.1 DEMO-1B — One-Run Acceptance
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

## Where these come from

| Source | What is drawn from it |
|---|---|
| The DEMO-1 charter, verbatim in `.planning/v4.0-MILESTONE-START-RULINGS.md` | **Governing.** The transaction, the exclusions, and the acceptance criterion, which DEMO-1B is where it is met or not |
| Phase 27 gate rulings, `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` | **Binding, not re-opened.** Target, SHA, owner approval, profile "Full profile: 21 controls", classes "All six classes", AUTHZ and SCOPE "Adopt as drafted" |
| v4.1 start rulings Q1-Q10, `.planning/v4.1-MILESTONE-START-RULINGS.md` | **Binding.** Diagnose W1 first (Q1); four seamless classes UNSUPPORTED, disclosed (Q2); expiry at v4.1 close (Q3); developer starts the run (Q4); live mirror of the fixture evidence shape (Q6); live platform provider (Q7); the four safeguards (Q8); this list (Q10) |
| CLAUDE.md § Scope amendment — v4.1 DEMO-1B one-run acceptance | **Binding.** The one permitted run and its bounds |
| `.planning/research/v4.1/SUMMARY.md` and its four research files | Design input only. Open forks it names are put to the developer, never settled by it |
| `.planning/v4.0-MILESTONE-AUDIT.md` W1-W5 | Carried, disclosed limitations |

**Authority domain.** Every requirement is satisfied **offline, on fixtures and recorded responses**, except
ONERUN-04, which is the one live run the Scope amendment permits, started by the developer after the blocking
go/no-go checkpoint. No agent holds the credential, opens a network connection to GitHub or the target, or starts
the run.

**The organising principle.** The likely outcome of the one run is 21 of 21 controls UNSUPPORTED (W1: EMS's schema
pins `not_applicable_rule` to null; no per-control pass criterion exists). The failure this milestone must prevent
is not a crash. It is a green pipeline read as acceptance, a spent authorization on a misconfiguration, or a
partial acquisition read as absence of evidence. Every mitigation names the executable check that enforces it
(CLAUDE.md § Threat models); a check a requirement names is created by a task in the phase that owns it.

## v4.1 Requirements

### W1 Diagnosis — start ruling Q1

- [x] **DIAG-01**: A fixture-only diagnosis record traces, for each of the 21 approved controls, the applicability
      refusal chain a run against the ruled target would take, naming the refusing check (file:function) and its
      code. It is measured by a test that runs the resolver on the ruled target tuple offline.
- [x] **DIAG-02**: Every candidate path to resolving applicability is classified as EMS-governance action or
      Hayes code, and the EMS authority request register records any new or changed request. Hayes sets no EMS
      value.
- [x] **DIAG-03**: The predicted per-control outcome of the live run is committed before any transport code exists
      (pre-registered prediction, Q8).
- [x] **DIAG-04**: A blocking W1 checkpoint: the developer rules whether v4.1 proceeds to the transport, and
      whether declaring a per-control pass criterion is within Hayes's authority. Each ruling is recorded
      verbatim; the checkpoint is never auto-approved.

### Live Contracts

- [x] **LCONTRACT-01**: The assessment-package schema admits a distinct live source marker alongside `fixture:`,
      with the fixture rules unchanged. Negative controls prove a fixture-marked record in a live package, and a
      live-marked record in a fixture package, are both refused.
- [x] **LCONTRACT-02**: The target contract admits exactly the ruled live GitHub target tuple shape (repository,
      full 40-hex commit SHA, owner-approval reference, authorization reference), keeping
      `additionalProperties: false`; the fixture constants still refuse a live tuple, proven by a negative control.

### Live Transport — proven offline; start rulings Q6, Q7

- [x] **TRANSPORT-01**: A live repository evidence provider acquires the fixture-shaped repository evidence at the
      pinned SHA (commit, then its tree, then blobs) and never resolves a branch or ref name.
- [x] **TRANSPORT-02**: A live platform evidence provider serves EMS-CTRL-022 and EMS-CTRL-042. The endpoint for
      each is put to the developer at this phase, with the narrowest token permissions unless the developer grants
      more.
- [x] **TRANSPORT-03**: The transport issues GET requests only, and only to the ruled repository's API paths; any
      other verb or host is refused, proven by a named test.
- [x] **TRANSPORT-04**: The credential is read only in the command the developer runs. No token-shaped string
      reaches any package, evidence record, log or error message, proven by a named test.
- [x] **TRANSPORT-05**: Any acquisition failure (403, 404, rate limit, truncated or paginated-away listing) becomes
      a classified read error and a governed stop. It is never read as absence of evidence, and nothing is retried.
- [x] **TRANSPORT-06**: Every raw response is retained with its provenance (URL, status, digest, retrieval time)
      under the run's package directory.
- [x] **TRANSPORT-07**: The transport is proven entirely against recorded responses; no test opens a network
      connection, including through a subprocess client. The client shape (stdlib `urllib` or a `gh api`
      subprocess) is put to the developer at this phase.

### One Run — start rulings Q3, Q4, Q8

- [x] **ONERUN-01**: A network-free preflight runs the full pipeline on recorded responses for the ruled target
      tuple and does not consume the authorization.
- [x] **ONERUN-02**: A go/no-go packet presents the pre-registered prediction, the preflight result, the exact
      command, the token permissions, and what the run can and cannot conclude. It ends at a blocking checkpoint
      where the developer also rules what counts as "started" for consumption.
- [x] **ONERUN-03**: A dated consumption record is written when live acquisition starts, whatever the outcome. A
      second start is refused, and any start after v4.1 closes is refused, each proven by a named test.
- [x] **ONERUN-04**: The developer starts the run with the prepared `!` command. It produces exactly one local
      assessment package under `evidence/demo1a_runs/`, never committed and never promoted.

### Acceptance — the charter's acceptance criterion

- [x] **ACCEPT-01**: The live package replays from its retained responses with no network access and reproduces
      the sealed package (live-package replay, Q8).
- [x] **ACCEPT-02**: The acceptance packet presents per-state counts, actual against predicted per-control outcome,
      and every disclosure: W1, the four classes without acquisition, the absent per-control evidence design, and
      W2-W5. It carries no aggregate score and no compliance claim about the target.
- [x] **ACCEPT-03**: A blocking DEMO-1 acceptance checkpoint records the developer's ruling verbatim. A structural
      test proves a sealed package is never recorded as accepted without that ruling.

## Future Requirements

- **Per-control evidence design** — mapping each repository and platform control to specific GitHub evidence
  (not v4.1, start ruling Q6). Any such mapping is a Hayes proposal, never EMS authority.
- **Acquisition for the service, organizational, application and EMS classes** (start ruling Q2).
- **Applicability resolution for external targets** — depends on EMS governance publishing
  `not_applicable_rule`; Hayes files requests, never values.
- **DEMO-2..9** — runtime recovery and reusable acquisition, generalized run service, results and reporting
  contract, review console, human review and disposition, independent external pilot, release baseline.
- **D9 Request Package** — still deferred.

## Out of Scope

| Excluded | Why |
|---|---|
| A second run, or any run after the authorization is consumed or expired | CLAUDE.md § Scope amendment; start ruling Q3 |
| Push, merge, workflow dispatch, binding activation, evidence promotion, target mutation | Charter exclusions; CLAUDE.md § Scope amendment |
| Any live network action before the go/no-go checkpoint, or by an agent at any time | Start rulings Q1, Q4; CLAUDE.md § Scope |
| Setting, inferring or editing any EMS value, or writing anything to `../ems` | `AUTHORITY.md`; v4.0 start ruling Q3 |
| Unsupported-control inference; PASS or FAIL without evidence and a declared criterion | Core value; charter exclusion |
| Aggregate score, grade, percentage, or compliance conclusion about the target | v4.0 start ruling Q9; charter exclusion |
| UI implementation | Charter exclusion |
| Merging, checking out, fetching or cherry-picking `origin/main` | v4.0 start ruling Q7 |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| DIAG-01 | Phase 28 | Complete |
| DIAG-02 | Phase 28 | Complete |
| DIAG-03 | Phase 28 | Complete |
| DIAG-04 | Phase 28 | Complete |
| LCONTRACT-01 | Phase 29 | Complete |
| LCONTRACT-02 | Phase 29 | Complete |
| TRANSPORT-01 | Phase 30 | Complete |
| TRANSPORT-02 | Phase 30 | Complete |
| TRANSPORT-03 | Phase 30 | Complete |
| TRANSPORT-04 | Phase 30 | Complete |
| TRANSPORT-05 | Phase 30 | Complete |
| TRANSPORT-06 | Phase 30 | Complete |
| TRANSPORT-07 | Phase 30 | Complete |
| ONERUN-01 | Phase 31 | Complete |
| ONERUN-02 | Phase 31 | Complete |
| ONERUN-03 | Phase 31 | Complete |
| ONERUN-04 | Phase 31 | Complete |
| ACCEPT-01 | Phase 32 | Complete |
| ACCEPT-02 | Phase 32 | Complete |
| ACCEPT-03 | Phase 32 | Complete |
