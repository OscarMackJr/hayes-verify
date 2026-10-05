---
phase: 35
slug: acquisition-for-the-four-classes
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-05
---

# Phase 35 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: `35-RESEARCH.md`
> § Validation Architecture. Test names there are proposals; the plans fix the spellings.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | repository pytest config; `tests/aa4_suite_netblock.py` loaded with `-p` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo2_*.py` |
| **Full suite command** | three serial shards per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` |
| **Estimated runtime** | quick run under 120 s; each shard about 40 min |

---

## Sampling Rate

- **After every task commit:** the quick run, plus `tests/test_demo1a_profile_boundaries.py`,
  `tests/test_demo3_w1_reach.py`, `tests/test_suite_shard_partition.py` and
  `tests/test_lint_line_length_regression.py` after any task that adds a module or test file.
- **After every plan wave:** the quick run, `tests/test_demo0_*.py` (background) and all
  `tests/test_demo3_*.py`.
- **Before `/gsd-verify-work`:** all three shards green. Read pytest's own summary line, never a piped
  exit code.
- **Max feedback latency:** 120 seconds for the quick run.

---

## Per-Task Verification Map

Filled by the plans. Every task carries an `<automated>` verify. The requirement-to-test map is in
`35-RESEARCH.md` § Validation Architecture (ACQ-01..05, SC1-SC4, D35-04/08/09/11/12/13/14/15).

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `src/hayes_verify/demo2_supplied_artifact_seam.py`, `src/hayes_verify/demo2_evidence_acquisition.py`
  (exactly two modules; R35-P1)
- [ ] `tests/test_demo2_*.py` modules, assigned in `tests/suite_shards.json`
- [ ] `tests/fixtures/demo2/{service,organizational,application,ems}/` inert placeholders
- [ ] `docs/demo3/ACQUISITION_OUTPUT.schema.json`
- [ ] SEC-23-01 bump 45→47 in the commit that creates the modules (R35-P1)

---

## Manual-Only Verifications

All phase behaviours have automated verification. There is no human-verify checkpoint in this phase.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 120s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
