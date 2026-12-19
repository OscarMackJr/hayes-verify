# Requirements: Hayes Verify — DEMO-6 Review Console

**Defined:** 2026-12-16
**Milestone:** v8.0 DEMO-6 Review Console
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v7.2 requirements are archived at `.planning/milestones/v7.2-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v8.0 start rulings Q1-Q9, `.planning/v8.0-MILESTONE-START-RULINGS.md` (310fc6bf5d) | **Binding.** Q1: DEMO-6 Review Console. Q2: stdlib `http.server` bound to localhost, no new dependency, no `pyproject.toml` edit. Q3: all eight screens; Run starts the run service over fixture stores; Authorization records an approval and cannot unlock a live run. Q4: the 11 read-model residue keys first; R7-IN-01..06 and the 43 section-E ids stay carried. Q5: fixture-only, enforced by a named test. Q7: one governed suite at the end, v7.2 end suite as baseline. Q8: unattended, stop at gates |
| v8.0 research rulings OQ-1, OQ-4, OQ-9, `.planning/v8.0-RESEARCH-RULINGS.md` (a5c9668af4) | **Binding.** OQ-1: the console starts fixture runs in its own sandbox repository root, with a named test; no run-service change. OQ-4: a separate console approval record beside the unchanged authorization, ids that can never match a spent id, approve and start as two clicks. OQ-9: each phase that adds a src module bumps the `tests/test_demo1a_profile_boundaries.py` module-count pin and names the modules in its plan |
| `.planning/research/v8.0/RESEARCH.md` (0d79232cc4) | Agent-written and not binding. The code map (§ 1-4), the server approach (§ 5), the Q5 test design (§ 6), the 17 governance checks a new module trips (§ 7) and the phase sketch (§ 8). OQ-2, OQ-3, OQ-5..OQ-8, OQ-10 and OQ-11 are unruled; each plan that meets one resolves it as an agent pick or asks |
| CLAUDE.md § Scope | **Binding in full.** No run against a real target, fetch, network access, push, merge, dispatch, activation or evidence promotion. The v4.1 and v6.7 amendments are spent. § Scope is not amended |

**Done rule.** v8.0 is done when every requirement below is satisfied in a passed phase VERIFICATION, the developer
has performed the RCEND-01 human checkpoint, and the end suite shows no unregistered red.

**Ids.** v8.0 ids carry an `RC` prefix (`RCKEY`, `RCBND`, `RCSRV`, `RCPREP`, `RCVIEW`, `RCEND`). On 2026-12-16,
`git grep --untracked -nE '(^|[^A-Za-z0-9-])RC[A-Z0-9]*-[0-9]'` printed nothing.

**Enforcement.** Every requirement names the check that enforces it. If the check does not exist yet, the plan that
introduces the requirement creates it (CLAUDE.md threat-model rule). A name marked *(proposed)* comes from the
research; the plan may rename it, and must record the rename.

## v8.0 Requirements

### Read-model residue (Q4, first)

- [x] **RCKEY-01**: Each of the 11 residue keys (terminal `reason_code`, `stopped_at`, `cause_code`,
  `known_limitations`; accounting `accounting_state`, `outcome`, `unresolved_condition`, `reason_code`;
  package-control `evaluator_output`, `cited_records`; package `fixture_statement`) yields a coded
  `READ_RECORDS_UNREADABLE` refusal with a literal detail when missing, not an uncoded `KeyError`. Enforced by one
  in-memory plant per key added to the existing missing-key plant table in `tests/test_demo5_read_model.py`, each
  shown RED by `AssertionError` before the fix, and by the two existing load-bearing legs extended to cover them.
  The demo5 closure pins stay unchanged (no new import).
- [x] **RCKEY-02**: Uncoded `KeyError` sites beyond the 11 that the research recorded (§ 3) are listed by name in
  the phase record and carried, not fixed. Enforced by the phase VERIFICATION checking the list against RESEARCH § 3.

### Fixture-only boundary (Q5, OQ-1)

- [x] **RCBND-01**: No console code path reaches the network, a subprocess or a live acquisition. Enforced by
  `test_console_core_closure_reaches_no_network` *(proposed)*: static import closure through the existing
  `import_closure` / `network_reach_problems` helpers, a first-party denylist (`riskmvp_fetch`, `demo1b_` prefix,
  `aa4_` prefix, `fixture_package_launcher`, git readers, `provenance`, `cli`, `run_service_retained`), an exact
  closure pin, and the adapter's extra tops pinned to `{"http", "urllib"}`; and by
  `test_console_journey_opens_no_connection_and_starts_no_process` *(proposed)*: the whole journey in-process with
  recording (not raising) stubs on socket connect, `create_connection`, `getaddrinfo`, `urlopen` and
  `subprocess.Popen`, every recorder empty. Each has an in-memory `_is_load_bearing` leg.
- [x] **RCBND-02**: Runs start only in a console-built sandbox repository root (OQ-1), never in the real repository,
  and the real repository's v6.7 start refusal still fires. Enforced by `test_console_sandbox_root_is_never_the_repository`
  *(proposed)*, which also asserts `store.v67_consumption_record_exists(repository_root=<sandbox>)` is False after a run.
- [x] **RCBND-03**: The console never passes a `retained_set_directory`, never passes `consumption=` to the read model
  or report, never calls `publish_v67_consumption_record`, and never uses the v4.1 or v6.7 authorization ids or any
  ledgered id. Enforced by `test_console_refuses_the_spent_authorization_ids` *(proposed)* and a spy on
  `run_service_entry.run` in the RCBND-01 journey test.
- [x] **RCBND-04**: Every new src module is named in the module-count pin, bumped in the plan that adds it (OQ-9),
  and every new test file is placed in one shard of `tests/suite_shards.json`. Enforced by the existing
  `tests/test_demo1a_profile_boundaries.py` count assertion and `tests/test_suite_shard_partition.py`.

### Server (Q2)

- [x] **RCSRV-01**: The console is a new `python -m` module on stdlib `http.server`; `cli.py` and `pyproject.toml` are
  unedited. Enforced by `git diff --quiet <milestone-open>..HEAD -- pyproject.toml src/hayes_verify/cli.py` exiting 0
  and by the existing v2.1 byte pin in `tests/test_demo0_execution_path_reconciliation.py`.
- [x] **RCSRV-02**: The server binds loopback only and rejects a foreign Host header and a missing or wrong
  per-launch token. Enforced by `test_console_binds_loopback_only` and `test_console_rejects_a_foreign_host_header`
  *(proposed)*, driving the handler with no socket (the netblock blocks `bind`).
- [x] **RCSRV-03**: Every record value rendered into HTML is escaped. Enforced by
  `test_console_escapes_every_record_value` *(proposed)* with a planted `<script>` fixture value.

### Preparation screens (Q3, OQ-4)

- [x] **RCPREP-01**: New Review, Target/Classification and Review Plan screens render from the existing request
  shape, the 2.0.3 approved profile and pinned applicability records, and state on screen that the fixture corpus is
  evaluated regardless of the target typed. Enforced by named socketless handler tests in the plan.
- [x] **RCPREP-02**: The Authorization screen writes a separate console approval record (approver, time, review id)
  beside an unchanged authorization; ids carry a console prefix that cannot match a spent id; approve and start are
  two separate requests. Enforced by named tests in the plan, including one proving start without an approval
  record is refused.

### Inspection screens (Q3)

- [x] **RCVIEW-01**: Run Status, Results and Control Detail render from the store, `build_results` and the label and
  citation helpers, show the fixture-run label on every screen, and show a coded-refusal view for every read-model
  and report refusal instead of a traceback. Enforced by named socketless handler tests in the plan.
- [x] **RCVIEW-02**: Export serves the `render_report` Markdown (with `claim_mismatches == []`) and the results JSON
  as downloads, writing no file. Enforced by a named test in the plan.

### Close (Q7)

- [x] **RCEND-01**: A `checkpoint:human-verify` for the full browser journey, accessibility and basic usability,
  performed by the developer. Never auto-approved; an agent may prepare the packet but may not rule.
- [x] **RCEND-02**: One governed six-shard suite at a frozen commit, against the v7.2 end-suite baseline
  (`FINDINGS 0`, FROZEN_R 3186ef00ca), with no unregistered red. Enforced by the pre-registration and classification
  records the plan names.

## Out of Scope

| Item | Why |
|---|---|
| R7-IN-01..06, the 43 section-E ids of `.planning/v7.2-DISPOSITION.md` | Q4: stay carried |
| Any live run, fetch or target access; amending § Scope | Q5, CLAUDE.md § Scope |
| A web framework or any new dependency | Q2 |
| A run-service change for console starts | OQ-1 |
| An approver field in the authorization schema | OQ-4 |
| Opening stores the console did not create (e.g. the sealed v6.7 store) | Q3 "fixture stores"; OQ-7 is unruled, so the default is refusal |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| RCKEY-01 | 87 | Complete |
| RCKEY-02 | 87 | Complete |
| RCBND-01 | 88 | Complete |
| RCBND-02 | 88 | Complete |
| RCBND-03 | 88 | Complete |
| RCBND-04 | 88 | Complete |
| RCSRV-01 | 89 | Complete |
| RCSRV-02 | 89 | Complete |
| RCSRV-03 | 89 | Complete |
| RCPREP-01 | 89 | Complete |
| RCPREP-02 | 89 | Complete |
| RCVIEW-01 | 90 | Complete |
| RCVIEW-02 | 90 | Complete |
| RCEND-01 | 91 | Complete |
| RCEND-02 | 91 | Complete |
