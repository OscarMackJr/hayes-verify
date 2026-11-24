---
phase: 64
slug: outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-11-24
---

# Phase 64 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: 64-RESEARCH.md § Validation
> Architecture; planning rulings R64-01..04 (64-RULINGS-PLAN.md, `7f8b165470`).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` (owns `--basetemp`; never pass it) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_<name>.py tests/test_ems_v2_run_records_purity.py` |
| **Carried-node command** | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <the R63-02 98 node ids>` (~58 s at HEAD) |
| **Full suite command** | six shards per SUITE-SHARD-PROCEDURE.md, orchestrator-run, `run_in_background` only |
| **Estimated runtime** | quick ~60 s; phase set ~400 s (background); full suite ~5.5 h |

---

## Sampling Rate

- **After every task commit:** the quick command for the edited files; `./.venv/Scripts/python.exe -m ruff check <edited files>` (never `--fix`, never repo-wide); then `tests/test_lint_line_length_regression.py`.
- **After every plan wave:** the carried-node command; `tests/test_run_service_pins.py`; the Phase 64 dispatch check `--end HEAD` -> `PROBLEMS 0`.
- **Phase gate:** the full governed suite once (Q12), classified by a pre-registered committed classifier, with per-test asks (D64-14); the dispatch check `--self-test`.
- **Max feedback latency:** 120 s for the quick command; longer runs background.

---

## Per-Task Verification Map

Filled by the planner per task. Requirement -> test map (from research):

| Requirement | Behavior | Test Type | Automated Command | File Exists |
|-------------|----------|-----------|-------------------|-------------|
| WOUT-01 | each accepted output equals a fresh regeneration; two regenerations identical; flipped byte reported | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_<name>.py` | ❌ W0 |
| WOUT-01 | the accepted files' reading tests pass | unit | carried-node command; only Keep-old / STOP / R64-02 Keep-red nodes red | ✅ |
| WOUT-01 | only ruled files/lines changed; every admission cites its ruling (incl. D10 revision per R64-04) | script | `./.venv/Scripts/python.exe -B .planning/phases/64-*/64-DISPATCH-CHECK.py.txt --end HEAD` -> `PROBLEMS 0`; `--self-test` all OK | ❌ W0 |
| WOUT-01 | each ruling verbatim, one per file/node, none agent-authored | record + human | `64-WOUT-RULINGS.md` committed alone; `checkpoint:human-verify` | ❌ W0 |
| WREG-01 | pinned set, demo1a/1b, profile, `.gitignore` unchanged (SC5) | command | `git diff --quiet f46c390cc9 HEAD -- <pinned set>` exits 0, and the worktree form | ✅ |
| WREG-01 | 45 pins | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_pins.py` | ✅ |
| WREG-01 | phase-end comparison vs EV62-B baseline | script | `62-WREG-COMPARE.py.txt` then a committed Phase 64 classifier (CR stripped) | ✅ / ❌ W0 |
| WREG-01 / D64-09 | shard floor and counts | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py` | ✅ |
| WREC-01 | amendment present, ticked with derivation | command | byte check of `.planning/REQUIREMENTS.md` (CR count unchanged, one line changed) | ✅ |
| D64-08 | RV24 wording | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_run_records_purity.py tests/test_lint_line_length_regression.py` | ✅ |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_ems_v2_<name>.py` — generator + D64-03 determinism tests, with its R62-01 shard-3 row (shard row under D64-09)
- [ ] `64-DISPATCH-CHECK.py.txt` — 63's check plus ruled-output legs (R64-01 new golden path, R64-04 D10 revision) and mutants
- [ ] phase-end full-run classifier — pre-registered, committed before shard 1

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Per-file Accept / Keep old / Stop ruling | WOUT-01 | Developer-owned judgement (Q6, D64-05) | Committed packet; orchestrator's own AskUserQuestion, batches of ≤4; record verbatim |
| Per-node Rewrite / Keep red / Stop for the 7 logic nodes | WOUT-01 (R64-02) | Test-logic change is a STOP (D64-01) | Packet shows measured outcome and proposed rewrite; one question per node |
| Shard manifest change | D64-09 | Developer ruling before the run | Show the exact diff; edit only on ruling |
| Full-run outcome changes | WREG-01 (D64-14) | Developer ruling per test | Grouped by file, one question per file |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 120 s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
