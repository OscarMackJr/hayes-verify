---
phase: 31
slug: one-run-go-no-go-checkpoint-the-authorized-run
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-09-30
audited: 2026-10-03
audit_authority: "v4.1 close ruling C4 (.planning/v4.1-CLOSE-RULINGS.md) -- retroactive Nyquist audit"
---

# Phase 31 -- Validation Strategy

> Per-phase validation contract. Seeded as a draft on 2026-09-30; this is a **retroactive** audit
> written 2026-10-03 after the phase closed, under developer ruling C4 ("Close process gaps first
> (Recommended)"). It maps each requirement and ROADMAP success criterion to the automated test or
> recorded human action that covers it, and re-runs the phase's own test files. It re-rules nothing:
> the go/no-go ruling is cited from `31-CHECKPOINT-GO-NO-GO-GATE.md` (committed alone at
> `7e0c5e413e`), and the run was started by the developer. This audit did not start, replay or
> invoke the run, opened no network connection and wrote nothing under `evidence/`.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (`pyproject.toml` `[tool.pytest.ini_options]`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_run.py tests/test_demo1b_consumption_record.py tests/test_demo1b_go_no_go_gate_record.py tests/test_aa4_run_record_sink.py` (background it; about 4.5 min) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests` (background; 1-8 h; not run by this audit) |
| **Measured (audit)** | 200 passed in 274.48 s, one process, 2026-10-03 |

---

## Requirement Coverage

| Requirement | Verdict | Covering test(s) / record |
|-------------|---------|---------------------------|
| ONERUN-01 | COVERED | `tests/test_demo1b_run.py`: `test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization`, `test_the_preflight_matches_the_pre_registered_prediction`, `test_the_preflight_refuses_a_substituted_repository_id`, `test_the_preflight_is_unconditional`, `test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes`, `test_the_preflight_absent_path_makes_no_consumption_difference`; the "without consuming" half made non-vacuous by `test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record`. |
| ONERUN-02 | COVERED (automated structure) + recorded human ruling | `tests/test_demo1b_go_no_go_gate_record.py` (19 tests): `test_checkpoint_every_asked_item_records_its_pinned_question_and_options`, `test_checkpoint_packet_carries_every_required_statement` and its dropped-statement control, `test_checkpoint_record_states_it_is_never_auto_approvable`, `test_the_started_point_is_the_ruled_value`, `test_checkpoint_no_label_description_or_question_carries_a_recommendation`. Manual: GO_NO_GO "Go", STARTED "Before any request", ID_LOOKUP "Within amendment", asked by the orchestrator's own AskUserQuestion 2026-10-01, record committed alone at `7e0c5e413e`. Cited, never re-ruled. |
| ONERUN-03 | COVERED | `tests/test_demo1b_consumption_record.py`: `test_a_second_start_is_refused_when_the_record_exists`, `test_a_start_after_v41_closes_is_refused`, `test_a_start_after_v41_closes_is_refused_at_either_marker_path`, `test_consume_before_any_request_writes_the_record_at_its_point`, `test_the_started_points_are_exactly_the_two_pre_built_points`; `tests/test_demo1b_run.py`: `test_main_consumes_before_any_request_at_the_entry_point`, `test_main_consumes_at_the_first_request`, `test_an_expired_authorization_is_refused_before_any_record_or_request`, `test_a_consumed_authorization_is_refused_before_any_record_or_request`, `test_a_start_with_both_the_record_and_the_close_marker_is_refused_as_expired`. Each refusal disarmed and shown to fail in `31-VERIFICATION.md` § Refusal paths (cited, not repeated). |
| ONERUN-04 | COVERED (automated post-hoc pin) + MANUAL-ONLY (the run itself) | The run is the developer's, by CLAUDE.md § Scope amendment; no test may start it. Automated: `tests/test_aa4_run_record_sink.py::test_full_suite_never_writes_the_real_evidence_root` (the real `evidence/` holds exactly the one authorized run directory, whose `package.json` has sha256 `7b236e26...8e7e`, the digest the run printed) and `::test_the_real_evidence_check_reports_everything_but_the_authorized_run` (the predicate's controls). Read-only presence check at this audit: `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json` hashes to `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`; `.planning/v4.1-DEMO1B-CONSUMPTION.json` present (committed alone, `a0117dfbeb`); `git status --porcelain --untracked-files=all -- evidence` prints nothing (gitignored, untracked). |

## ROADMAP Success Criteria Coverage

| # | Criterion (short) | Verdict | Evidence |
|---|-------------------|---------|----------|
| 1 | Network-free preflight over recorded responses; no consumption record | COVERED | ONERUN-01 row |
| 2 | Blocking go/no-go packet and verbatim developer ruling, including "started" | COVERED (automated) + recorded human ruling | ONERUN-02 row |
| 3 | Dated record at the instant live acquisition starts; second start and post-close start refused | COVERED | ONERUN-03 row |
| 4 | Developer starts the run; record on disk and exactly one sealed package under `evidence/demo1a_runs/`, gitignored, never committed or promoted | COVERED (automated post-hoc pin) + MANUAL-ONLY | ONERUN-04 row. Per the ROADMAP, checkable only on disk; `31-VERIFICATION.md` § The record and the package carries the full inspection. |

---

## Per-Task Verification Map

| Plan | Requirement | Automated Command | Status |
|------|-------------|-------------------|--------|
| 31-01 | ONERUN-03 | `... tests/test_demo1b_consumption_record.py` | green (23) |
| 31-02 | ONERUN-03, run entry | `... tests/test_demo1b_run.py` | green |
| 31-03 | ONERUN-01 | `... tests/test_demo1b_run.py` (`-k preflight`) | green |
| 31-04 / 31-05 | ONERUN-02 | `... tests/test_demo1b_go_no_go_gate_record.py` + ruling record | green (19) + human ruling recorded |
| 31-06 | ONERUN-04 | `... tests/test_aa4_run_record_sink.py` + on-disk inspection | green (23) + manual-only |

`...` = `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`.

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements. `tests/test_demo1b_run.py`,
`tests/test_demo1b_consumption_record.py`, the preflight corpus (built in memory around repository id
1147623580), the governance widenings and the gate record-shape tests all exist and ran green.
This audit added no test.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Record |
|----------|-------------|------------|--------|
| The one live run | ONERUN-04 | CLAUDE.md § Scope amendment: only the developer starts it; no automated test may perform a live run | Started by the developer; consumption record `a0117dfbeb`; package digest pinned in `tests/test_aa4_run_record_sink.py`. Never repeated or replayed by this audit. |
| The go/no-go ruling | ONERUN-02 | CLAUDE.md § Human checkpoints: never auto-approved, never agent-authored | `31-CHECKPOINT-GO-NO-GO-GATE.md`, committed alone at `7e0c5e413e`. Performed 2026-10-01; cited, never re-ruled. |

---

## Validation Audit 2026-10-03

| Metric | Count |
|--------|-------|
| Requirements mapped | 4 (ONERUN-01 to ONERUN-04) |
| ROADMAP criteria mapped | 4 |
| COVERED | 8 |
| PARTIAL | 0 |
| MISSING | 0 |
| Tests added | 0 |

Re-run (one process, `-p tests.aa4_suite_netblock`, four phase test files): `200 passed in 274.48s (0:04:34)`.
No test in the Phase 31 set failed. The three DI-31-SUITE-01 tests (DEMO-1A certification files, which fail
because `evidence/` now exists) belong to Phase 27 and the DEMO-1A files; they were not run and are not
counted against this phase. The DEMO-0 regression is out of this audit's remit.

## Validation Sign-Off

- [x] All tasks have automated verify, or a recorded human action for the checkpoint and run tasks
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references (none)
- [x] No watch-mode flags
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** audited 2026-10-03 (retroactive, under ruling C4). Agent audit; not a developer ruling.
