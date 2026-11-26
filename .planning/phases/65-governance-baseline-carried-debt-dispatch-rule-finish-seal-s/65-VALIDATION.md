---
phase: 65
slug: governance-baseline-carried-debt-dispatch-rule-finish-seal-s
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-11-26
---

# Phase 65 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Derived from `65-RESEARCH.md`
> § Validation Architecture and `65-PLAN-RULINGS.md` (R65-01..03).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest in the project venv, `-p tests.aa4_suite_netblock` |
| **Config file** | `pyproject.toml`; `tests/suite_shards.json` (shard manifest) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_applicability_pin.py` |
| **Full suite command** | six governed shards per `SUITE-SHARD-PROCEDURE.md`, orchestrator only, `run_in_background`, never in an executor |
| **Estimated runtime** | quick ~60 s; all `tests/test_run_service_*.py` ~7 min; full suite ~5.5 h |

---

## Sampling Rate

- **After every task commit:** quick run command, plus single-file `ruff check <edited file>`, plus
  `tests/test_run_service_entry_sources.py tests/test_run_service_entry_gates.py` (background if near 60 s).
- **After every plan wave:** all `tests/test_run_service_*.py` in the background (after the src edit is committed),
  then `tests/test_lint_line_length_regression.py`.
- **Phase gate:** the Phase 65 baseline is the full-suite evidence; the end-of-milestone full run is Phase 69.
- **Max feedback latency:** ~420 s (run-service set).

---

## Per-Task Verification Map

| Req | Behavior | Test Type | Automated Command | File Exists | Status |
|-----|----------|-----------|-------------------|-------------|--------|
| DGOV-01 | permitted-paths section in every v6.6 plan; existing paths inside the seam; refuses out-of-seam; refuses CLAUDE.md (R65-03) | script self-test + run | `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py --self-test`; `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py` → `PROBLEMS 0` | ❌ W0 | ⬜ pending |
| DGOV-01 | check is lint-clean, E501 pins unmoved | pytest | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py` | ✅ | ⬜ pending |
| DREG-01 (baseline) | 15 F641 reds pre-registered alone; six shards; Kernel-Power reads; classified; committed before first DDEBT commit | script + git order | classifier `--self-test`; classifier run `FINDINGS 0` or per-test rulings; `git log` order check | ❌ W0 | ⬜ pending |
| DDEBT-01 | FINISH_SEAL refuses a non-2.0.3 set on both arms (exit 34, run left open); bound set finishes; load-bearing leg; stop precedes both arms | named pytest | `... tests/test_run_service_applicability_pin.py -k "finish"` | ❌ W0 | ⬜ pending |
| DDEBT-01 | only the 35 named crash-matrix nodes change, and are re-greened by the row 46/47/101/102 edit (R65-01) | existing pytest | `... tests/test_run_service_crash_matrix.py` (background) | ✅ | ⬜ pending |
| DDEBT-02 | dict subclass with lying `.get` refused through `run()`; exact-type leg load-bearing | named pytest | `... tests/test_run_service_applicability_pin.py -k "subclass or exact_type"` | ❌ W0 | ⬜ pending |
| DDEBT-02 | launcher agreement unchanged | existing pytest | `... tests/test_run_service_entry_sources.py -k "agrees_with_the_launcher"` | ✅ | ⬜ pending |
| DDEBT-03 | clause-specific disarm, 1 call with `(records, manifest, CLEAN_DIRECTORY)`, `rebuilt == [1]`, golden bytes | named pytest | `... tests/test_run_service_applicability_pin.py -k "load_bearing"` | ✅ (rewrite) | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `.planning/v6.6-DISPATCH-CHECK.py` with its self-test (DGOV-01)
- [ ] `65-WREG-EXPECTED.txt`, `65-WREG-CLASSIFY.py.txt` (DREG-01)
- [ ] Named DDEBT-01/02 tests and the `_verify_over_miscited(records=...)` helper edit in
      `tests/test_run_service_applicability_pin.py`

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Per-test ruling on each baseline divergence | DREG-01 | D65-09 requires a developer ruling | blocking checkpoint, one test at a time |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 420s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
