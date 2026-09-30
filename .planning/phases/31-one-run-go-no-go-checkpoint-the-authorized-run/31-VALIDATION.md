---
phase: 31
slug: one-run-go-no-go-checkpoint-the-authorized-run
status: draft
nyquist_compliant: true
wave_0_complete: false
created: 2026-09-30
---

# Phase 31 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: 31-RESEARCH.md
> § Validation Architecture.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (configured in `pyproject.toml` `[tool.pytest.ini_options]`) |
| **Config file** | `pyproject.toml` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <the file(s) the task touched>`, run in the background if it may take over ~1 min |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests`, always in the background and launched by the orchestrator only |
| **Estimated runtime** | quick: under 5 min; full: 1-8 h (53 min to 1 h 26 min in Phase 30) |

Never bare `python` (T-1-28). Never two pytest processes at once. Never `--basetemp` on the command line.

---

## Sampling Rate

- **After every task commit:** the quick run command, scoped to the files the task touched.
- **After every plan wave:** `tests/test_demo1b_*.py`, `tests/test_demo1a_profile_boundaries.py`,
  `tests/test_aa4_suite_credential_sweep.py`, `tests/test_aa4_suite_offline.py`, and both lint gates
  (`tests/test_lint_line_length_regression.py`, `tests/test_aa4_suite_lint.py`).
- **Phase gate, before the go/no-go packet:** the full suite. The only expected failures are the six
  already disclosed: DI-26-01/02 and DI-28-SUITE-01's four.
- **Max feedback latency:** 600 s for any foreground agent run. Anything longer runs in the background.

---

## Per-Task Verification Map

To be filled per task by the planner (each plan's tasks and `<verify>` fields). By requirement:

| Requirement | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|-------------|-----------------|-----------|-------------------|-------------|--------|
| ONERUN-01 | The preflight runs the full pipeline over recorded responses (id 1147623580), writes no consumption record, and gives exit 0 with 21 UNSUPPORTED | integration | `... -p tests.aa4_suite_netblock tests/test_demo1b_run.py -k preflight` | ❌ W0 | ⬜ pending |
| ONERUN-02 | The go/no-go record keeps its shape, and no ruling is agent-authored | governance | `... -p tests.aa4_suite_netblock tests/test_demo1b_31_gate_record.py` (planner names it) | ❌ W0 | ⬜ pending |
| ONERUN-03 | The record is written at the ruled point; a second start is refused; a start after the v4.1 close is refused | unit | `... -p tests.aa4_suite_netblock tests/test_demo1b_consumption_record.py` | ❌ W0 | ⬜ pending |
| ONERUN-04 | Exactly one sealed package plus the consumption record, after the developer's run | manual / post-hoc inspection | `git status --porcelain --untracked-files=all -- evidence` and a file-presence check | N/A | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo1b_run.py`: the entry module and the preflight
- [ ] `tests/test_demo1b_consumption_record.py`: write, refuse, and refuse after close, each with a redirected record path
- [ ] A preflight corpus around 1147623580, as a new file, never an edit to the 999999999 corpus
- [ ] Governance widenings, each in the same commit as the module it admits:
  - the SEC-23-01 count, 43 → 44;
  - the Phase 30 module-set and import-allowlist rows;
  - a `_SANCTIONED_DEMO1B_ENVIRONMENT_READERS`-shaped carve-out naming only the entry module;
  - the test-helper import pins
- [ ] The go/no-go gate record-shape tests (Phase 27/29 pattern)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The one live run | ONERUN-04 | CLAUDE.md § Scope amendment: only the developer starts it; no automated test may perform a live run | After the developer's `!` command: exactly one run directory under `evidence/demo1a_runs/` (untracked, gitignored), and the consumption record present |
| The go/no-go ruling | ONERUN-02 | CLAUDE.md § Human checkpoints: never auto-approved, never agent-authored | The orchestrator asks through its own AskUserQuestion and commits the verbatim ruling alone |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 600 s (foreground)
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** plan-time compliant 2026-09-30 (plan-checker iteration 2, VERIFICATION PASSED; Dimension 8a-8d). wave_0_complete stays false until the Wave 0 test files exist.
