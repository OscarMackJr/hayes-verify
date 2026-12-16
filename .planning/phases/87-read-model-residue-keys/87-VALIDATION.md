---
phase: 87
slug: read-model-residue-keys
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-16
---

# Phase 87 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `87-RESEARCH.md` § Validation Architecture. The planner fills the per-task map.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest `>=8,<9` |
| **Config file** | `pyproject.toml` (it owns `--basetemp=.pytest-temp`; never pass `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo5_read_model.py tests/test_demo5_purity.py` |
| **Full suite command** | none in this phase (v8.0 Q7: the one governed suite is Phase 91's end suite) |
| **Estimated runtime** | ~8 seconds (baseline 77 passed in 7.47 s at ae0141e705) |

---

## Sampling Rate

- **After every task commit:** Run the quick run command. Task 1 expects the RED set (11 parametrised cases plus the two legs failing by `AssertionError`); Task 2 expects green.
- **After the plan:** Run the D87-08 set: `tests/test_demo5_read_model.py`, `tests/test_demo5_purity.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo5_report*.py`, `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`, `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`; plus ruff on the two edited files only (never repo-wide, never `--fix`).
- **Before `/gsd-verify-work`:** the D87-08 set green. `test_the_real_render_matches_the_pinned_sha256` stays out (D78-10). No full suite.
- **Max feedback latency:** ~10 seconds

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| *(planner fills)* | | | | | | | | | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] The 11 plants and their table entries in `tests/test_demo5_read_model.py` (Task 1, the RED task)
- [ ] RED evidence under the scratchpad, per plant, hand-recorded (the TDD gate cannot parse pytest)

*No framework install and no new fixture: `plain` already provides 21 accounting rows, 21 package controls and a package.*

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Residue beyond the 11 listed by name, one-to-one with research § 3 plus the D87-06 wrong-typed class | RCKEY-02 | D87-05: a written record, no pinning test | Read the plan SUMMARY "Carried" section against `.planning/research/v8.0/RESEARCH.md` § 3 |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 10s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
