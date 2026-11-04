# Requirements: Hayes Verify — DEMO-4 Generalized Assessment Run Service

**Defined:** 2026-10-13
**Milestone:** v6.0 DEMO-4 — Generalized Assessment Run Service
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v5.0 requirements are archived at `.planning/milestones/v5.0-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v6.0 start rulings Q1-Q12, `.planning/v6.0-MILESTONE-START-RULINGS.md` (ba327723bc, b8cacba65a) | **Binding.** Re-sharding is the first phase (Q1); fixture-only, the GATE-02 draft amendment not appended (Q2); all four DEMO-4 parts (Q3); a library with one CLI entry, no listener (Q4); end at a blocking gate (Q6); the live entry is "retain, then evaluate" (Q9); BLOCKED and FAILED both final (Q10); hash-chained event log, rejected-request journal, closing re-measurement and crash matrix in scope (Q11); every other design fork ruled at its phase (Q12) |
| Re-sharding rulings RS1-RS4, `.planning/RESHARD-RULINGS-2026-10-13.md` (f798092f00) | **Binding, not re-opened.** Six shards (RS2); Phase 39 close-run timings, no new unsharded baseline (RS3) |
| `.planning/research/v6.0/SUMMARY.md` and its four research files (94365b3c10) | Design input only. Its fifteen disagreements and its open items are not decided here; each is put to the developer in its phase (Q12) |
| CLAUDE.md § Scope (unamended) | **Binding.** No live run, live acquisition, push, merge, dispatch, activation or promotion in any phase |
| The 2026-09-09 roadmap's DEMO-4 section | Planning context, non-normative. Its exit criteria are restated below as requirements where the rulings adopt them |

**Requirements scoping.** Categories and optional items were selected by the developer (Q3, Q9-Q11).
The wording of each requirement is the orchestrator's and is presented to the developer for approval.

**Written to state behaviour, not mechanism (Q12).** No requirement below fixes the request identity
model, the run-store location, the state or accounting vocabulary, the exact consumption boundary,
the module names or count, or how a pinned assertion is superseded. Each is a developer ruling in its
phase. An edit to any existing pinned assertion or certified file is a named developer stop.

**Two meanings of "authority", kept apart.** *Run authorization* is the permission to run (SVC-04,
IDEM-03). *EMS authority* is the pinned EMS source that applicability is read from (SVC-01). Neither
stands in for the other.

## v6.0 Requirements

### Re-sharding — start ruling Q1; RS1-RS4

- [x] **SHARD-01**: The governed full suite runs as six serial shards from one committed manifest. Every
      collected test file is assigned to exactly one shard, and a named test fails on a dropped or a
      duplicated file.
- [x] **SHARD-02**: Shard assignment uses the Phase 39 close-run timings (RS3). Every test file with no
      measured time carries a recorded estimate under one stated rule, and assignment refuses an untimed
      file that has no estimate.
- [x] **SHARD-03**: All six shards are measured at one frozen commit, each under 3600 s, with the failed
      ids equal to the known failing ids. The result is a new measurement record;
      `SUITE-MEASURE-PHASE-39.json` is byte-unchanged.
- [x] **SHARD-04**: Every existing pinned assertion, procedure document or record the six-shard change
      touches is named in the plan and superseded under a recorded developer ruling. The Phase 39
      measurement record, `39-DISPOSITION.md` and the GATE-02 record stay byte-identical.
- [x] **SHARD-05**: After the last build phase and before the closing gate, all six shards are measured
      again at one frozen commit with their own record (Q11). A shard over 3600 s is reported to the gate
      as measured, never adjusted.

### Service contract and entry — start rulings Q3, Q4

- [x] **SVC-01**: A run request has one closed schema. It binds the target repository, an exact 40-hex
      commit SHA, the profile digest, the EMS authority pin and the run authorization id. A request with
      any of these missing or empty is refused with that field's own reason code.
- [x] **SVC-02**: The service is a Python library with exactly one `-m` command and JSON output. It opens
      no network listener and adds no dependency (`pyproject.toml` byte-unchanged).
- [x] **SVC-03**: The requested profile and control set are validated against the approved 21-control
      profile before any side effect. A mismatch is refused with its own reason code.
- [x] **SVC-04**: A run authorization that is absent, malformed, expired, out of scope for the request, or
      already consumed is refused, each with a distinct reason code. EMS applicability authority is checked
      separately and is never read as run authorization.
- [x] **SVC-05**: Every new service module is swept by a network-import gate and a purity gate created in
      the same plan as the module. The AA4 sealed-record schema, the `aa4_*` modules and the certified
      demo1a, demo1b, demo2 and demo3 code are byte-unchanged, each proven by a named pin test.

### Run lifecycle and store — start rulings Q3, Q11

- [x] **LIFE-01**: A run has a declared set of states and legal transitions. An illegal transition is
      refused, and the current state is derived from the run's write-once records, never from a mutable
      status file.
- [x] **LIFE-02**: An immutable run manifest is written once when a request is accepted. It binds the
      digest of every input the run reads; a second write of the manifest is refused.
- [x] **LIFE-03**: Lifecycle events form an append-only, hash-chained log (Q11). A verification function
      reports a removed, reordered or altered event.
- [x] **LIFE-04**: The run store root is an explicit argument. The service refuses a root inside a
      protected tree, tests use temporary directories only, and a named test proves a test run leaves no
      file in the repository.
- [x] **LIFE-05**: A request refused before a run exists is recorded in an append-only rejected-request
      journal with its reason code (Q11). A journal entry is never a run and consumes no authorization.

### Terminal records and accounting — start ruling Q3

- [x] **TERM-01**: Every accepted run ends in exactly one terminal record — completed, blocked or failed —
      sealed once. A second seal is refused.
- [x] **TERM-02**: Every terminal record accounts for each of the 21 profile controls exactly once, built
      from the profile and not from whatever results exist. A control that was not evaluated carries a
      state distinct from every evaluator outcome.
- [x] **TERM-03**: A blocked record and a failed record are distinguishable by a field, and each carries
      its reason code and the stage it stopped at. A missing source appears as a named condition; it is
      never absent from the record and never PASS or FAIL.
- [x] **TERM-04**: A completed run's sealed package replays byte for byte from its manifest. No terminal
      record carries an aggregate score or a compliance claim.

### Idempotency, single use, retry and resume — start rulings Q3, Q10, Q11

- [x] **IDEM-01**: A request's identity is derived from every field the run decision reads and from no
      volatile field. A named test changes each bound field in turn and shows a different identity, and
      shows the same identity across two submissions at different times.
- [x] **IDEM-02**: A duplicate request returns the existing run's record and creates no new record, no
      second consumption and no other side effect.
- [x] **IDEM-03**: A run authorization is consumed at most once, by a record that cannot be overwritten.
      An expired or consumed authorization cannot start a run, and a run blocked before consumption
      consumes nothing.
- [x] **IDEM-04**: BLOCKED and FAILED are both final for their request (Q10). A further attempt is a new
      request with a new identity, and a failed run's authorization is spent.
- [x] **IDEM-05**: A run may be resumed only before its authorization is consumed. Resume re-verifies
      every digest bound in the manifest and refuses if any input has changed.
- [x] **IDEM-06**: A crash matrix stops a run at every write boundary and asserts, for each, what is left
      on disk and what the next invocation does (Q11). No crash point yields a second consumption or a
      run with no terminal outcome on the next invocation.

### Live entry for the demo3 layer, on recorded responses only — start rulings Q3, Q9

- [x] **LIVE-01**: Stage 1 reads repository and platform evidence through the existing transport's fetch
      seam and retains each response with its content. The transport's method and path allowlist is
      byte-unchanged.
- [x] **LIVE-02**: Stage 2 evaluates the retained copy with the demo3 chain unchanged. Each record it
      evaluates is bound one-to-one to a retained response, with digest equality proven by a named test.
- [x] **LIVE-03**: The service manifest records the true origin of the evidence and the digest of the
      retained set. The inner fixture-run document is never emitted without that outer record.
- [x] **LIVE-04**: The recorded-response proof runs the same code path a live read would run below the
      opener seam. A named gate proves no network call is reachable in tests, and the one `-m` command has
      no mode that starts a live read. The four classes with no live transport stay supplied artifacts,
      disclosed as such.

### Closing gate — start ruling Q6

- [x] **SGATE-01**: A review packet is prepared for the developer: the service as built, every measured
      figure with the command that measured it, the forks ruled in each phase, and the debt carried. It is
      labelled as agent-prepared and holds no ruling.
- [x] **SGATE-02**: The blocking checkpoint is performed by the developer and its record is committed
      alone. No answer starts a run, edits CLAUDE.md or changes the transport allowlist.

## Future Requirements

- **The three Hayes-side EMS changes** — supplying the classification facts, reading the new
  not-applicable rule shape, and re-pinning the EMS authority — in the Hayes milestone after v6.0
  (developer, 2026-10-13). Nothing in v6.0 assumes the unpublished shape.
- **A live run** — only under a CLAUDE.md Scope amendment appended at a later opening, with owner
  approval, expiry and milestone given by the developer then.
- **Transport allowlist growth** and **a live transport for the service, organizational, application
  and EMS classes** — with a run.
- **Retry of a failed run** under the same identity — ruled out for v6.0 (Q10).
- **A local HTTP API** and the **DEMO-6 review console** — ruled out for v6.0 (Q4).
- **AA4/Bluto runtime recovery** — under its own approved scope.
- **DEMO-5..9** and the **D9 Request Package** — still deferred.

## Out of Scope

| Excluded | Why |
|---|---|
| Any live run, live acquisition, push, merge, dispatch, activation or promotion | CLAUDE.md § Scope, unamended (start ruling Q2) |
| Appending the GATE-02 draft Scope amendment to CLAUDE.md, or changing the two tests that pin its absence | Start ruling Q2 |
| Hayes setting any EMS value, or assuming the unpublished not-applicable rule shape | Hayes files requests, never values; EMS has published nothing new |
| Editing certified, digest-pinned or ruled files (demo1a/demo1b/demo2/demo3 code, schemas and records, the AA4 sealed-record schema, the approved profile, `.gitignore`, `pyproject.toml`, any `conftest.py`) | Extend by adding files; a forced change is a developer ruling |
| Adding a dependency, a database or a network listener | Research found none needed; start ruling Q4 |
| Changing AA4's exact-cardinality contract | DEMO-4 exit criterion; the service uses its own record kind |
| An aggregate score, a compliance claim, or treating artifact presence as effectiveness | Standing anti-feature |
| Re-opening RS2 or RS3, or the GATE-02 answers | Recorded rulings |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| SHARD-01 | Phase 40 | Complete (2026-10-17, by hand: six-shard manifest at 40-05; `tests/test_suite_shard_partition.py` planted dropped and doubled files; fifth pass union equals collect-only, `PROBLEMS 0`) |
| SHARD-02 | Phase 40 | Complete (2026-10-17, by hand: close-run junit timings plus `tests/suite_estimates.json`; `tests/test_suite_shard_six_tools.py` refuses an untimed file with no estimate) |
| SHARD-03 | Phase 40 | Complete (2026-10-17, by hand: `SUITE-MEASURE-PHASE-40.json` at f632eedfac, six shards at 0ea7d9c5b2, slowest 3586.83 s; failed ids the 13 of `EXPECTED_FAILED_IDS`, the 11 known plus the 2 DEMO-0 provenance ids by developer ruling `40-RULINGS-EXPECTED-IDS.md`; Phase 39 record unchanged) |
| SHARD-04 | Phase 40 | Complete (2026-10-17, by hand: signed list R40 c9efeddc27; `tests/test_suite_shard_completeness_bound.py` at BOUND e052f4612d; `40-SHARD-SUPERSESSION.md` under G5; 39-DISPOSITION and GATE-02 unchanged) |
| SHARD-05 | Phase 45 | Complete (2026-11-01, by hand: SC5: `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` at 34b8330f96, six shards, union-check PROBLEMS 0, max 1901.88 s, no ceiling; judge `tests/test_suite_shard_phase45_measurement.py` (7de4ee0494); accepted with the dirty-tree disclosure under R45-08; 45-VERIFICATION.md passed 5/5) |
| SVC-01 | Phase 41 | Complete (2026-10-18, by hand: closed `schemas/run_service_request.schema.json`; `tests/test_run_service_request.py::test_each_field_degenerate_value_is_refused_with_its_own_code`; 41-VERIFICATION.md SC1) |
| SVC-02 | Phase 43 | Complete (2026-10-24, by hand: one `-m` command (`run_service_entry.py` the only `__main__` guard), one JSON envelope per outcome, closure gates for no network/process and no environment read, plus the run-time zero-`os.environ` test; `git diff --quiet -- pyproject.toml` exit 0; 43-VERIFICATION.md SC5; full suite 43-FULL-SUITE.md (f61267fc27)) |
| SVC-03 | Phase 41 | Complete (2026-10-18, by hand: stage 2 `SVC_PROFILE_DIGEST_MISMATCH` / `SVC_CONTROL_SET_MISMATCH`; `::test_no_refusal_path_creates_a_file`; 41-VERIFICATION.md SC2) |
| SVC-04 | Phase 41 | Complete (2026-10-18, by hand: five codes, `tests/test_run_service_authorization.py::test_five_defects_give_five_distinct_codes`, EMS-as-authorization refused, CR41-01 per-scope-member test; 41-VERIFICATION.md SC3) |
| SVC-05 | Phase 41 | Complete (2026-10-18, by hand: gates for both Phase 41 modules created in their plans; `tests/test_run_service_pins.py` 45 files byte-unchanged at ba327723bc; 41-VERIFICATION.md SC5. Every later `run_service_*` module must keep the rule: `tests/test_run_service_gates.py` sweeps the glob) |
| LIFE-01 | Phase 41 | Complete (2026-10-18, by hand: nine states, 12 legal pairs, 81-pair totality test, `derive_state` fold, no status field; 41-VERIFICATION.md SC4. The write-once records the fold reads arrive in Phase 42 (LIFE-02..05)) |
| LIFE-02 | Phase 42 | Complete (2026-10-19, by hand: `manifest_for` binds every input digest, exclusive `os.link` publish refuses a second write byte-identically; 42-VERIFICATION.md Truth 1; R2-WR42-03 closed by making `_write_manifest` private (da5c1cb18e); full suite 42-FULL-SUITE.md at 6aba3568b4) |
| LIFE-03 | Phase 42 | Complete (2026-10-19, by hand: `verify_chain` reports removed, reordered and altered events (`test_verify_chain_reports_each_planted_defect_with_its_own_code`); 42-VERIFICATION.md Truth 2; full suite 42-FULL-SUITE.md at 6aba3568b4) |
| LIFE-04 | Phase 42 | Complete (2026-10-19, by hand: keyword-only `store_root`, protected-tree refusals, temporary-dir tests and the named no-new-file test; 42-VERIFICATION.md Truth 3 clauses (a)-(c); full suite 42-FULL-SUITE.md at 6aba3568b4) |
| LIFE-05 | Phase 42 | Complete (2026-10-19, by hand: refusal leg writes one `journal/` entry, never a run, consumes no authorization, past entries not rewritable; 42-VERIFICATION.md Truth 4; full suite 42-FULL-SUITE.md at 6aba3568b4) |
| TERM-01 | Phase 43 | Complete (2026-10-24, by hand: `test_every_stop_path_seals_exactly_once` over the 17-row MATRIX, second seal refused, no-op `_seal` plant gives `TERMINAL_RUN_UNSEALED`; 43-VERIFICATION.md SC1; T-43-12 and T-43-52 accepted and deferred to Phase 44; full suite 43-FULL-SUITE.md (f61267fc27)) |
| TERM-02 | Phase 43 | Complete (2026-10-24, by hand: schema `control_accounting` minItems/maxItems 21 with profile-ordered `prefixItems`, 20-/22-row and swapped plants rejected, EVALUATED/NOT_EVALUATED outside `CONTROL_OUTCOMES`; 43-VERIFICATION.md SC2; full suite 43-FULL-SUITE.md (f61267fc27)) |
| TERM-03 | Phase 43 | Complete (2026-10-24, by hand: `terminal_state` BLOCKED/FAILED, each with `reason_code` and an event-log-derived `stopped_at`; missing-source clause met under R43-02 (three tests, masking accepted as T-43-13); 43-VERIFICATION.md SC3; full suite 43-FULL-SUITE.md (f61267fc27)) |
| TERM-04 | Phase 43 | Complete (2026-10-24, by hand: `test_a_sealed_run_replays_byte_for_byte` against the package and terminal goldens (unchanged), planted `score`/`compliance_percent` rejected; 43-VERIFICATION.md SC4; full suite 43-FULL-SUITE.md (f61267fc27)) |
| IDEM-01 | Phase 44 | Complete (2026-10-31, by hand: `test_each_bound_field_changes_the_identity_end_to_end`, `test_the_identity_is_the_same_across_two_submissions_at_different_times`, planted volatile member caught by `test_a_planted_volatile_identity_member_is_detected`; 44-VERIFICATION.md (passed 5/5, 49afb934c6) SC1; full suite 44-FULL-SUITE-3.md (be19be222f)) |
| IDEM-02 | Phase 44 | Complete (2026-10-31, by hand: `test_a_duplicate_leaves_the_store_byte_identical_and_publishes_nothing`, `test_a_duplicate_of_a_sealed_run_returns_the_existing_record`, `test_the_duplicate_check_is_load_bearing`; 44-VERIFICATION.md (passed 5/5, 49afb934c6) SC2; full suite 44-FULL-SUITE-3.md (be19be222f)) |
| IDEM-03 | Phase 44 | Complete (2026-10-31, by hand: `test_a_second_consumption_of_one_authorization_is_refused_whichever_run_attempts_it`, `test_sc3_a_second_consumption_attempt_leaves_the_ledger_byte_identical`, under R44-03; legacy-consumed reuse (WR44-06) accepted under developer ruling R44-32; 44-VERIFICATION.md (passed 5/5, 49afb934c6) SC3; full suite 44-FULL-SUITE-3.md (be19be222f)) |
| IDEM-04 | Phase 44 | Complete (2026-10-31, by hand: `test_blocked_and_failed_are_final_for_their_request`, `test_a_failed_run_spends_its_authorization_and_a_further_attempt_is_a_new_request`; 44-VERIFICATION.md (passed 5/5, 49afb934c6) SC3; full suite 44-FULL-SUITE-3.md (be19be222f)) |
| IDEM-05 | Phase 44 | Complete (2026-10-31, by hand: `test_resume_refuses_a_changed_binding`, `test_the_drift_check_is_load_bearing`, `test_resume_after_consumption_seals_failed_interrupted_without_acquiring`; 44-VERIFICATION.md (passed 5/5, 49afb934c6) SC4; full suite 44-FULL-SUITE-3.md (be19be222f)) |
| IDEM-06 | Phase 44 | Complete (2026-10-31, by hand: `test_every_write_boundary_has_two_rows`, `test_the_completeness_check_fires_when_a_row_is_dropped`, rows 84-85 by `test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106` and `test_no_row_is_exempted_from_the_final_event_check_under_r44_106` under R44-106/R44-108/R44-110, R44-120 residual accepted; 44-VERIFICATION.md (passed 5/5, 49afb934c6) SC5; full suite 44-FULL-SUITE-3.md (be19be222f)) |
| LIVE-01 | Phase 45 | Complete (2026-11-01, by hand: SC1: transport sha256 47b45c97...e6f0 pinned by `test_the_transport_is_byte_unchanged`; stage 1 via `tests/run_service_retained_stage1.py` (RecordedOpener into make_fetch); 45-VERIFICATION.md passed 5/5) |
| LIVE-02 | Phase 45 | Complete (2026-11-01, by hand: SC2: `test_retained_body_digest_equals_stored_bytes`-class equalities, planted record refused, FAILED retained replay over another set `REPLAY_CORPUS_MISMATCH` (CR45-C2, CR45R2-C1 closed); 45-VERIFICATION.md passed 5/5) |
| LIVE-03 | Phase 45 | Complete (2026-11-01, by hand: SC3: thirteenth manifest field `retained_set_sha256`, `_seal` outer-record refusal, fixture-only run over retained aliases refused (CR45-C1 closed; CR45R3-W1 carried under R45-07); 45-VERIFICATION.md passed 5/5) |
| LIVE-04 | Phase 45 | Complete (2026-11-01, by hand: SC4: `tests/test_run_service_retained_gates.py` 12 tests (no network, closed 8-flag set, no mode, transport importers pinned, four classes FIXTURE_SUPPLIED); 45-VERIFICATION.md passed 5/5) |
| SGATE-01 | Phase 46 | Complete (2026-11-03, by hand: SC1: `46-REVIEW-PACKET.md` (sha256 df0901b3...52a4) labelled agent-prepared, every figure with its command, forks, rulings and debt; no-ruling and unmeasured-number sweeps in `tests/test_v6_closing_packet.py` (`test_the_committed_packet_passes_every_sweep`); unchanged K..R; review closed at round 9, 0 Critical) |
| SGATE-02 | Phase 46 | Complete (2026-11-03, by hand: SC2/SC3: checkpoint performed by the developer through the orchestrator's own AskUserQuestion; record committed alone at R c89791251b (K 06438fc021, L 58f4ac8268 the only commit between); gate_problems [], pair_state CONTRADICTORY (NEXT/NEXT_NONE stay NOT YET RULED); `git diff --quiet ba327723bc HEAD -- CLAUDE.md` EXIT=0, transport pins pass, 115 passed after R; no answer starts a run) |

**Coverage:** 31/31 requirements mapped, none orphaned, none duplicated. Per phase: Phase 40 = 4,
Phase 41 = 5, Phase 42 = 4, Phase 43 = 5, Phase 44 = 6, Phase 45 = 5, Phase 46 = 2 (total 31).
