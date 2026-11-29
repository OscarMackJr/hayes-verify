---
phase: 67
slug: full-2-0-3-re-pin-request-profile-ruled-outputs
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-11-29
---

# Phase 67 — Validation Strategy

> This is the per-phase validation contract, used for feedback sampling during execution. It is derived from
> `67-RESEARCH.md` § Validation Architecture (bdb230a6fc) and the plan-time rulings `67-PLAN-RULINGS.md` (e59a6ca457).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2, Python 3.12, invoked only as `./.venv/Scripts/python.exe` |
| **Config file** | `pyproject.toml` (frozen; it owns `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_request.py tests/test_run_service_authorization.py tests/test_run_service_chain.py tests/test_run_service_store_journal.py tests/test_run_service_applicability_pin.py tests/test_run_service_entry_sources.py tests/test_run_service_identity.py tests/test_v67_repin.py` |
| **Regen harness** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py` (~31 s, background) |
| **Dispatch gate** | `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` prints `PROBLEMS 0`; `--self-test` all PASS |
| **Full suite command** | not in this phase (Phase 69: six serial shards, ~5.5 h) |
| **Estimated runtime** | ~26 s quick; crash matrix alone ~280 s (background only) |

---

## Sampling Rate

- **After every task commit:** run the test files that task edits, plus the dispatch gate.
- **After every plan wave:** run the quick run command and the regen harness, in the background, one pytest process
  at a time.
- **Phase gate:** a background targeted run of every file named in RESEARCH §§ 5-6, compared node by node with
  BASE65 (D66-06 shape).
- **Max feedback latency:** 60 s for foreground runs. Anything longer goes to the background.

---

## Per-Task Verification Map

The planner fills in the Task IDs. Each row's requirement-to-test mapping is fixed by research:

| Requirement | Behavior | Test Type | Automated Command / Check | File Exists | Status |
|-------------|----------|-----------|---------------------------|-------------|--------|
| DPIN-01 | request schema + module accept only the v2 path / 2.0.3 pin (R67-04: stage 1 + stage 2) | unit | `tests/test_run_service_request.py::test_hand_checks_agree_with_the_request_schema`; new schema-pin test | partly ❌ W0 | ⬜ pending |
| DPIN-01 | old commit, old blob and both (each with the new path) → `SVC_EMS_PIN_SUPERSEDED`; the full old triple → `SVC_EMS_AUTHORITY_PATH_INVALID` | unit | new SC1 control in `tests/test_v67_repin.py` | ❌ W0 | ⬜ pending |
| DPIN-01 | the superseded check is load-bearing (in-memory disarm/restore) | unit | new `test_the_superseded_check_is_load_bearing` | ❌ W0 | ⬜ pending |
| DPIN-01 | the stop is in the journal vocabulary (21 codes; name kept, R67-10) | unit | `tests/test_run_service_store_journal.py` stage-map test + schema enum equality | ✅ update | ⬜ pending |
| DPIN-02 | digest constant equals the new profile file (canonical + raw) | unit | new profile-tie test | ❌ W0 | ⬜ pending |
| DPIN-02 | the DEMO-1A profile is byte-unchanged | unit | restructured `test_the_approved_profile_is_byte_unchanged` | ✅ update | ⬜ pending |
| DPIN-02 | file choice + digest approval recorded verbatim, not agent-authored | record test + checkpoint | new record test + checkpoints 1 and 2 (blocking `checkpoint:human-verify`) | ❌ W0 | ⬜ pending |
| SC3 | one 2.0.3 pin governs control selection and applicability (rebinding leg, R67-03) | unit | new `test_one_2_0_3_pin_governs_control_selection_and_applicability` | ❌ W0 | ⬜ pending |
| SC3 | WSPLIT-01 retired by `docs/ems_v2/ems_v2_pin_split_retired_record.md` (R67-09) | record test | new retirement-record test | ❌ W0 | ⬜ pending |
| DOUT-01 | every admitted output equals a fresh regeneration; unruled files unchanged (R67-06 generation 2) | unit | `tests/test_ems_v2_output_regen.py` (extended) | ✅ red until extended | ⬜ pending |
| DOUT-01 | per-file rulings recorded verbatim | record test + checkpoint | new rulings-record test + output checkpoint | ❌ W0 | ⬜ pending |
| SC5 | no unnamed outcome change vs BASE65 | compare | phase-end node-by-node compare script under `.planning/phases/67-*/` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_v67_repin.py`: the SC1 control, the load-bearing leg, the SC3 one-pin test, the profile ties, and
      the record tests
- [ ] the format of the Phase 67 rulings record and edits file (modelled on `64-WOUT-RULINGS.md` and `64-WOUT-EDITS.json`)
- [ ] the pre-registration record of RESEARCH §§ 5.2, 5.4 and 6, re-measured with the real digest after checkpoint 2
- [ ] the harness generation-2 extension and its self-tests (load-bearing legs)
- [ ] the Phase 67 seam section appended to `.planning/v6.6-DISPATCH-RULE.md` (R67-01), with a `--self-test` rehearsal

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Profile file choice (checkpoint 1) | DPIN-02 | developer judgement (D67-01) | blocking `checkpoint:human-verify`, run by the orchestrator through AskUserQuestion; never auto-approved |
| Profile digest approval (checkpoint 2) | DPIN-02 | developer judgement (D67-01) | same; shown with the profile diff |
| Per-file output rulings | DOUT-01 | developer judgement (D67-02) | same; one ruling per file, and every "keep old" option restates D67-03 (R67-07) |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
