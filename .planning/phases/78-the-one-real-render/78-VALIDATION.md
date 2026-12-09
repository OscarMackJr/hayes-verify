---
phase: 78
slug: the-one-real-render
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-08
---

# Phase 78 — Validation Strategy

> This is the per-phase validation contract for feedback sampling during execution. It is derived from
> `78-RESEARCH.md` § Validation Architecture, and the task IDs are filled in once the plans exist.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.x (`pyproject.toml`) |
| **Config file** | `pyproject.toml` (it owns `--basetemp`; never pass `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_real_render.py` |
| **Full suite command** | Not run in this phase (it takes hours; Q4 short route, as in Phases 76/77). Background only, one pytest process at a time. |
| **Estimated runtime** | Under 60 seconds for the quick set |

---

## Sampling Rate

- **After every task commit:**
  - run the new test file;
  - run `tests/test_suite_shard_partition.py` and `tests/test_suite_shard_six_tools.py`;
  - run the two consumption sweeps: `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` and
    `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`;
  - run `tests/test_aa4_suite_credential_sweep.py`.
- **After every plan wave:** add `tests/test_lint_line_length_regression.py` (after `git add`),
  `tests/test_run_service_pins.py`, `tests/test_demo0_component_discovery.py`, `tests/test_demo5_purity.py` and
  `tests/test_demo5_report_hygiene.py`.
- **R75-01b / D78-10:** once the plan that pins the test has run, the render-reading test leaves every later verify set.
- **Before `/gsd-verify-work`:** the verify set above must be green, and the one real render must have been performed
  with its before/after evidence. The full suite is deferred, and that deferral is disclosed.
- **Max feedback latency:** 120 seconds

---

## Per-Task Verification Map

| Req / SC | Behavior | Test Type | Automated Command | File Exists | Status |
|----------|----------|-----------|-------------------|-------------|--------|
| D5REAL-01 / SC2 | The re-render matches the pinned sha256 when the store is present; otherwise the test skips with a stated reason | store leg | `...::test_the_real_render_matches_the_pinned_sha256` | ❌ W0 | ⬜ pending |
| D5REAL-01 / SC2 | The record cites the pinned sha256 | unit | `...::test_the_record_cites_the_pinned_render` | ❌ W0 | ⬜ pending |
| D5REAL-01 / SC1 | The store and retained-set listing digests are unchanged | store leg | `...::test_the_inputs_are_unchanged_by_the_render` | ❌ W0 | ⬜ pending |
| D5REAL-01 / SC1 | The porcelain count is equal before and after, and no store byte is in the repo | task command | porcelain count equality + `git show --name-status` audit | n/a | ⬜ pending |
| D5REAL-01 / SC3 | No fetch, run, network access or promotion | sweeps + import allowlist | consumption sweeps, credential sweep, driver import-allowlist test | partly ❌ W0 | ⬜ pending |
| CR77-WR-02 / D5RED-01 | Redaction and no-percentage checks on real text, each with a planted control | unit | `...::test_each_detector_fires_on_a_plant_and_passes_the_fixture_renders` | ❌ W0 | ⬜ pending |
| VER77-W-1 | Section, limitation and membership checks, each load-bearing in memory | unit | `...::test_the_membership_check_is_load_bearing` and the others | ❌ W0 | ⬜ pending |
| D5DET-01 (real) | Two real renders are byte-equal | store leg | `...::test_two_real_renders_are_byte_identical` | ❌ W0 | ⬜ pending |
| D5GOV-01 | The new file sits in exactly one shard | existing | `tests/test_suite_shard_partition.py` | ✅ | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `scripts/demo5_real_render.py`: the driver
- [ ] `tests/test_demo5_real_render.py`:
  - pinned path constants;
  - skip-when-absent legs;
  - load-bearing plants;
  - the record-citation test.
- [ ] `tests/suite_shards.json`: place the file in shard-1; bump `collected` and `unsharded_collected`
- [ ] `tests/suite_estimates.json`: an estimate entry
- [ ] Pre-registered figures, set in the plan before the render:
  - SEALED;
  - 21 controls;
  - origin split 14/2/1/4;
  - categories 10/5/5/1.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Ruling on a refusal or detector hit on the real render | D78-06 | Developer judgement. A blocking checkpoint, never auto-approved. | The STOP report gives codes and counts only. The developer rules: a gap plan, accept, or record. |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 120s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
