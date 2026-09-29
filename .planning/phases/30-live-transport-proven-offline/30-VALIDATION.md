---
phase: 30
slug: live-transport-proven-offline
status: draft
nyquist_compliant: false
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
| **Estimated runtime** | quick: under 60 s; full suite: 1-8 h |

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

| Req / Decision | Behavior | Automated Command | File Exists | Status |
|----------------|----------|-------------------|-------------|--------|
| TRANSPORT-01 | commit → tree → blob at the pinned SHA; never a ref or branch | `tests/test_demo1b_live_repository_evidence_provider.py` | ❌ W0 | ⬜ pending |
| TRANSPORT-02 | CTRL-022 via repo `security_and_analysis`; CTRL-042 via workflow files | `tests/test_demo1b_live_platform_evidence_provider.py` | ❌ W0 | ⬜ pending |
| TRANSPORT-03 | GET-only, ruled host and paths only, refused before any socket opens | `tests/test_demo1b_github_transport.py -k verb_allowlist` | ❌ W0 | ⬜ pending |
| TRANSPORT-04 | No `github_pat_`/`ghp_`-shaped string in any exception, log, package or record | `tests/test_demo1b_github_transport.py -k redaction` | ❌ W0 | ⬜ pending |
| TRANSPORT-05 | 403/404/rate-limit/truncation classified, never retried, never read as absence | the provider test files, `-k acquisition_incomplete` | ❌ W0 | ⬜ pending |
| TRANSPORT-06 | Raw responses retained with URL, status, digest and time; replay serves the seams | `tests/test_demo1b_retained_response_writer.py`, `..._replay_provider.py` | ❌ W0 | ⬜ pending |
| TRANSPORT-07 | Offline proof; demo1b network-import confinement (D30-07) | `tests/test_demo1b_phase30_governance.py` | ❌ W0 | ⬜ pending |
| D30-05/D30-10 | Live resolver: 5 refusal codes including SHA drift and substitution | `tests/test_demo1b_live_target_resolution.py` | ❌ W0 | ⬜ pending |
| D30-09 | Orchestrator end to end on recorded responses → a valid live package | the orchestrator's test file | ❌ W0 | ⬜ pending |
| D30-06 | SEC-23-01 count and name set equal the pre-registered module list | `tests/test_demo1a_profile_boundaries.py` | ✅ | ⬜ pending |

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

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
