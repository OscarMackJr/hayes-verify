---
phase: 85
slug: suite-precheck-code-fixes
status: draft
nyquist_compliant: true
wave_0_complete: false
created: 2026-12-12
---

# Phase 85 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `85-RESEARCH.md` § Validation Architecture. The planner fills the per-task map.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest `>=8,<9`; the DEBT72 and SIT84 checkers have their own `--self-test` |
| **Config file** | `pyproject.toml` (it owns `--basetemp=.pytest-temp`; never pass `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock <file>[::node]` |
| **Full suite command** | none in this phase (v7.2 Q5: the one governed suite is Phase 86's end suite) |
| **Estimated runtime** | seconds per file (read model ~3 s, driver ~3 s, recurrence ~12.5 s, purity ~0.3 s); crash matrix ~264 s, run once in the background at the phase gate |

---

## Sampling Rate

- **After every task commit:** the touched file's own test file, plus RED/GREEN evidence for that task saved in the scratchpad.
- **After every plan:** that plan's requirement rows below, plus `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`, plus `tests/test_suite_shard_partition.py`, plus `ruff check` on the edited files only.
- **Phase gate:**
  - the D5GOV-01 four, the line-length regression gate and the recurrence test;
  - both checkers, run with `--self-test` and with `--check-record` (`PROBLEMS 0`);
  - `git diff --quiet` over the frozen Phase 84 and v7.1 records;
  - the committed walk printing `DANGLING 0`.
- **Never in this phase:** the full suite.
- **One pytest process at a time.** The guard enforces this.

---

## Per-Task Verification Map

Plans run strictly in sequence (one pytest process at a time; `use_worktrees` false): 85-01 to
85-08, waves 1-8. Test commands use the prefix `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock`;
checkers run as `./.venv/Scripts/python.exe -B <checker> ...`. RED evidence goes to
`C:/temp/v72-p85/85-NN-red.txt`.

| Task ID | Plan | Wave | Requirement | Decisions / findings | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|----------------------|-----------|-------------------|-------------|--------|
| 85-01-01 | 01 | 1 | CDFIX-01 | D85-12, D85-13 | unit (fixture trees, injected runner) | `tests/test_suite_precheck_scripts.py` (13 named behaviour tests and 13 in-memory `test_each_precheck_check_is_load_bearing` controls; disarm RED evidence `$SP/85-01-disarm.txt`) plus partition, six-tools, line-length | W0 (created) | pending |
| 85-01-02 | 01 | 1 | CDFIX-01 | D85-11 (AUD71-5) | unit, RED first | `tests/test_v67_consumption_record.py::test_the_aud71_5_test_leaves_no_dangling_link`, then the file plus `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` | W0 (new node) | pending |
| 85-01-03 | 01 | 1 | CDFIX-01 | D85-11..13, SC4 | gate | light set (D5GOV-01 four, sweeps, line-length, credential sweep), crash matrix (background), `scripts/suite_dangling_walk.py` -> `DANGLING 0`, `scripts/suite_precheck.py` smoke | yes | pending |
| 85-02-01 | 02 | 2 | CDFIX-02 | D85-10 | unit, RED first | `tests/test_demo5_read_model.py -k "missing_run_record_key or deeply_nested_consumption"` (6 failed by AssertionError) | W0 (new nodes) | pending |
| 85-02-02 | 02 | 2 | CDFIX-02 | D85-08, D85-09, D85-10 | unit + structural | `tests/test_demo5_read_model.py tests/test_demo5_purity.py tests/test_demo1a_profile_boundaries.py` | yes | pending |
| 85-03-01 | 03 | 3 | CDFIX-03 | D85-05, D85-07 | unit over fixture stores, RED first | the five new legs of `tests/test_demo5_real_render_driver.py` (5 failed by AssertionError) | W0 (new nodes) | pending |
| 85-03-02 | 03 | 3 | CDFIX-03 | D85-05, D85-06, D85-07 | unit + structural | `tests/test_demo5_real_render_driver.py` plus the three source nodes of `tests/test_demo5_real_render.py` (never the real-render pin, D78-10) | yes | pending |
| 85-04-01 | 04 | 4 | CDFIX-04 | WR-05, WR-06, WR-07, IN-05 (D85-02) | checker self-test, RED first | DEBT72 `--self-test` -> `SELF-TEST 25/30`, 5 FAIL, 0 Traceback | yes | pending |
| 85-04-02 | 04 | 4 | CDFIX-04 | same | checker self-test + record | DEBT72 `--self-test` -> `30/30`; `--check-record` -> `PROBLEMS 0`; `--measure` V71 line unchanged | yes | pending |
| 85-05-01 | 05 | 5 | CDFIX-04 | WR-03, WR-04, IN-03, IN-05 (D85-02) | checker self-test, RED first | SIT84 `--self-test` -> `SELF-TEST 40/46`, 6 FAIL, 0 Traceback | yes | pending |
| 85-05-02 | 05 | 5 | CDFIX-04 | same | checker self-test + record | SIT84 `--self-test` -> `46/46`; `--check-record` -> `PROBLEMS 0` | yes | pending |
| 85-06-01 | 06 | 6 | CDFIX-04 | WR-01, IN-01, CR84G-IN-01, CR84G2-WR-01, CR84G2-WR-02 | unit, RED first + mutant | `tests/test_planning_record_frontmatter.py` (2 failed by AssertionError) and `C:/temp/v72-p85/85-06-mutant.py` | yes | pending |
| 85-06-02 | 06 | 6 | CDFIX-04 | same | unit + rehearsal | `tests/test_planning_record_frontmatter.py` (11 passed); rehearsal before/after identical | yes | pending |
| 85-07-01 | 07 | 7 | CDFIX-04 | WR-02, IN-02 | unit, RED first | `tests/test_planning_record_frontmatter.py` (2 failed by AssertionError) | yes | pending |
| 85-07-02 | 07 | 7 | CDFIX-04 | same | unit + rehearsal | `tests/test_planning_record_frontmatter.py` (11 passed); rehearsal identical, HEAD 0 problems | yes | pending |
| 85-08-01 | 08 | 8 | CDFIX-04 | IN-04, CR84G2-WR-03, CR84G2-IN-01, CR84G2-IN-02 | unit, seam then RED + mutant | `tests/test_planning_record_frontmatter.py` (seam 11 passed; RED 3 failed) and `C:/temp/v72-p85/85-08-mutant.py` | yes | pending |
| 85-08-02 | 08 | 8 | CDFIX-04 | same | unit + rehearsal | `tests/test_planning_record_frontmatter.py` (15 passed) | yes | pending |
| 85-08-03 | 08 | 8 | CDFIX-04 (completes), SC4 | D85-03, D85-04 | gate | manifest gates; light set; crash matrix (background); both checkers; V71 and FROZEN84 diffs; walk `DANGLING 0` | yes | pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `scripts/suite_dangling_walk.py`, `scripts/suite_precheck.py`, `tests/test_suite_precheck_scripts.py` (shard-1, with an estimates row)
- [ ] RED evidence directory in the scratchpad: one file per finding, with its AssertionError/FAIL count and a grep showing zero tracebacks
- [ ] Extract-then-plant seams land as commits that do not change behaviour, before their plants

---

## Manual-Only Verifications

All phase behaviors have automated verification.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 300s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
