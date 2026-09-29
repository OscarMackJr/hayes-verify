---
phase: 30
slug: live-transport-proven-offline
status: draft
nyquist_compliant: true
wave_0_complete: false
created: 2026-09-28
---

# Phase 30 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (stdlib only; no new dependency) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]`; the netblock is opt-in and always passed |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_<module>.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests` (orchestrator only, backgrounded) |
| **Estimated runtime** | quick: under 60 s, except `tests/test_demo1b_live_assessment_run.py`, which is backgrounded by design (P30-H6); full suite: 1-8 h |

Before any run, `ps -W | grep -i venv | grep -ic "pytho[n]"` must print 0. One test process at a
time. Background runs go only through `run_in_background`, never `nohup` or `&`. Never judge from a
piped exit code. **Every test runs under `-p tests.aa4_suite_netblock`, and no test opens a network
connection (TRANSPORT-07).**

---

## Sampling Rate

- **After every task commit:** the new or touched `tests/test_demo1b_*.py` file(s), plus
  `tests/test_lint_line_length_regression.py`.
- **After every wave that adds or edits a `src/hayes_verify` module:**
  - all `tests/test_demo1b_*.py`;
  - `tests/test_demo1a_profile_boundaries.py` (the SEC-23-01 count, updated per D30-06 to exactly
    the pre-registered module set);
  - `tests/test_demo1a_certification.py` (demo1a byte-identical);
  - `tests/test_demo1a_phase_governance.py` (module count 19);
  - every `tests/test_demo0_*.py` (Phase 15 discovery tokens; about 45-120 min, backgrounded).
- **Before verification:** the orchestrator's full-suite run. Its failures must be exactly the
  known set: DI-26-01, DI-26-02 and DI-28-SUITE-01's four. A git-subprocess `TimeoutExpired` of the
  DI-26-06 kind is re-run on its own and disclosed.

---

## Per-Task Verification Map

The planner fills this in, one row per task. Required coverage:

| Task | Req / Decision | Behavior | Automated Command (collected) | File Exists | Status |
|------|----------------|----------|-------------------------------|-------------|--------|
| 30-01 T1 | TRANSPORT-03/04/07, D30-01/02/06 | GET-only, ruled paths, no redirect/retry, token only in the request, netblock refuses an unstubbed fetch; pin 37 | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py` (21) | ❌ W0 | ⬜ pending |
| 30-01 T2 | D30-06, frozen bytes | certification, governance 19, P30-H9 | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py` | ✅ | ⬜ pending |
| 30-02 T1 | TRANSPORT-07, D30-07, TRANSPORT-04 | demo1b network-import gate (one sanctioned entry), exact import rows, env/log ban, netblock docstrings | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py` (8) | ❌ W0 | ⬜ pending |
| 30-02 T2 | frozen bytes | wave sampling | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py tests/test_demo1b_github_transport.py` (29) | ❌ W0 | ⬜ pending |
| 30-03 T1 | D30-05, D30-10, TRANSPORT-01/05 | five refusal codes; SHA drift; substitution; unavailable is never a refusal; pin 38 | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_target_resolution.py` (13) | ❌ W0 | ⬜ pending |
| 30-03 T2 | frozen bytes | wave sampling | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` three demo1b files (42) | ❌ W0 | ⬜ pending |
| 30-04 T1 | TRANSPORT-01/05 | commit -> tree -> blob at the pinned SHA; `acquisition_incomplete` read errors | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_repository_evidence_provider.py` (15) | ❌ W0 | ⬜ pending |
| 30-04 T2 | TRANSPORT-02/05, D30-03/04, D30-06 | CTRL-022 via repository metadata; CTRL-042 via workflow blobs; pin 40 | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_platform_evidence_provider.py` (14) | ❌ W0 | ⬜ pending |
| 30-04 T3 | frozen bytes | wave sampling | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` five demo1b files (71) | ❌ W0 | ⬜ pending |
| 30-05 T1 | TRANSPORT-06, TRANSPORT-04 | every response retained with provenance; confined writes; valid-only package write | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_writer.py` (13) | ❌ W0 | ⬜ pending |
| 30-05 T2 | TRANSPORT-06, Q8 replay, D30-06 | replay serves the seams byte-identically, digest- and sequence-checked; pin 42 | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_replay_provider.py` (9) | ❌ W0 | ⬜ pending |
| 30-05 T3 | frozen bytes | wave sampling | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` seven demo1b files (93) | ❌ W0 | ⬜ pending |
| 30-06 T1 | D30-09 (chain), TRANSPORT-05, D30-06 | live-marked records only; read error is a governed stop; pin 43 | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_evidence_acquisition.py` (20) | ❌ W0 | ⬜ pending |
| 30-06 T2 | frozen bytes | wave sampling | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` eight demo1b files (113) | ❌ W0 | ⬜ pending |
| 30-07 T1 | D30-09 (run), D30-11, TRANSPORT-04/05/06/07 | end-to-end live package, 10 retained responses, byte-identical replay, redaction sweep over both token shapes | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_run.py` (15, backgrounded) | ❌ W0 | ⬜ pending |
| 30-07 T2 | frozen bytes | wave sampling (Phase 30 set 128) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py tests/test_demo1b_evidence_acquisition.py` (28) | ❌ W0 | ⬜ pending |
| 30-08 T1 | Phase 15 lesson, DEMO-1A certified, TRANSPORT-07 | all 31 `tests/test_demo0_*.py`, certification, governance, adoption manifest, aa4 gate, all demo1b (275) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py tests/test_demo1a_profile_boundaries.py` | ✅ | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] The transport, repository, platform, target-resolution, writer, replay and orchestrator test
  files, and the Phase 30 governance test file
- [ ] `tests/fixtures/demo1b/transport/` — synthetic recorded GitHub REST responses (none fetched
  live)

---

## Manual-Only Verifications

*None. All phase behaviors have automated verification; the live run itself is Phase 31.*

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s (the one backgrounded run is named above)
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** plan-checker 2026-09-28: 1 documentation blocker and 3 warnings, all closed by this edit (no plan content changed)
