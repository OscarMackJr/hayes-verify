---
phase: 72
slug: amended-package-second-run-refusal-full-suite
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-04
---

# Phase 72 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: 72-RESEARCH.md § Validation
> Architecture, plus rulings R72-01..10 (72-PLAN-RULINGS.md).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest via `./.venv/Scripts/python.exe -m pytest` (never bare python/pytest) |
| **Config file** | `pyproject.toml` (owns basetemp; never pass `--basetemp`; byte-frozen) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q tests/test_v67_consumption_record.py tests/test_v67_run_package.py` |
| **Full suite command** | six serial governed shards per 69-11 / 69-COMPARE.md, background only, one pytest at a time |
| **Estimated runtime** | quick < 120 s (background if over 60 s); full suite ~5.5 h |

---

## Sampling Rate

- **After every task commit:** the touched test file(s), plus
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` for any test-file edit,
  plus the entry/store gate files for any `src/` edit. One pytest at a time; background anything over a minute.
- **After every plan wave:** every test row in the map below.
- **Phase gate:** the one full six-shard suite, last (D72-11), after review and gap fixes, against a pre-registered
  expected set committed before shard 1 (RREG-01).
- **Max feedback latency:** 120 s per task check (the suite excepted).

---

## Per-Task Verification Map

Filled by the planner per task. The required rows are:

| Requirement / item | Secure behaviour | Test type | Command (named check) | Exists |
|---|---|---|---|---|
| RREC-01 | fetch refused when the v6.7 record exists | unit | `tests/test_v67_consumption_record.py -k fetch_refuses` | ❌ W0 |
| RREC-01 | run start refused when the record or a close marker exists, marker first | unit | `-k run_refuses` / `-k close_marker` | ❌ W0 |
| RREC-01 / R72-03 | duplicate/resume answered from stored files still works after the record exists | unit | named test in the RREC-01 test task | ❌ W0 |
| RREC-01 | record written once at the D44-02 point, whatever the outcome | unit | `-k record_written_once` | ❌ W0 |
| RREC-01 | no test writes the real v6.7 record or marker | sweep | `-k no_test_writes_the_real_v67_record` | ❌ W0 |
| RREC-01 | each refusal clause is load-bearing (in-memory) | unit | `test_<rule>_is_load_bearing` | ❌ W0 |
| RPKG-01 | drafts equal the v6.6 values with id RSA-V67-RISKMVP-42AA362C; digest recomputed; schemas validate | unit | `tests/test_v67_run_package.py` | extend |
| RPKG-01 | owner/authorization/window slots unfilled; CLAUDE.md and docs/v66_run_package byte-unchanged | unit + command | `git diff --quiet -- CLAUDE.md docs/v66_run_package tests/test_v66_run_package.py` | extend |
| D72-09 (IN-06) | overlap refused in main(), run() and replay() | unit | one named test per entry | ❌ W0 |
| WR-03/04/05 | dynamic/aliased/untracked plants surfaced (in-memory legs) | unit | `tests/test_demo1a_profile_boundaries.py` | extend |
| R72-01 / R72-02 | WR-07 row binding; IN-04 TableError shapes | unit | `tests/test_ems_v2_output_regen.py` (named legs) | extend |
| R72-04..07, R72-09 | IN-01, IN-02, IN-03, IN-05, IN-08 | unit | the named test file per item | extend |
| RREG-01 | classifier verdict over six shards equals the pre-registered set | record | 69-WREG classifier command | ❌ W0 |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_v67_consumption_record.py` (new, in seam).
- [ ] Scratch-copy measurement of the crash-matrix / entry / command red set from the record write (research Open
  Question 1). Red outside the seam is a STOP.
- [ ] `recorded_fetch` fixture redirect of the fetch's new record/marker constants.
- [ ] The expected-set pre-registration file, committed before shard 1.
- [ ] `tests/suite_shards.json` rows for new tests, recorded once before the suite plan.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Unnamed suite outcome change | RREG-01 / D72-12 | a ruling per test | STOP; ask the developer per test; a fix lands in a gap plan |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 120s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
