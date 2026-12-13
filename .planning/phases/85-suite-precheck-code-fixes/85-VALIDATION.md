---
phase: 85
slug: suite-precheck-code-fixes
status: approved
nyquist_compliant: true
wave_0_complete: true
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
85-08, waves 1-8, then gap plans 85-09 and 85-10 (R85-E3), waves 9-10. Test commands use the prefix `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock`;
checkers run as `./.venv/Scripts/python.exe -B <checker> ...`. RED evidence goes to
`C:/temp/v72-p85/85-NN-red.txt`.

| Task ID | Plan | Wave | Requirement | Decisions / findings | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|----------------------|-----------|-------------------|-------------|--------|
| 85-01-01 | 01 | 1 | CDFIX-01 | D85-12, D85-13 | unit (fixture trees, injected runner) | `tests/test_suite_precheck_scripts.py` (13 named behaviour tests and 13 in-memory `test_each_precheck_check_is_load_bearing` controls; disarm RED evidence `$SP/85-01-disarm.txt`) plus partition, six-tools, line-length | W0 (created) | green (a7b5348c3c; 85-01-SUMMARY.md; gap legs added by 85-09) |
| 85-01-02 | 01 | 1 | CDFIX-01 | D85-11 (AUD71-5) | unit, RED first | `tests/test_v67_consumption_record.py::test_the_aud71_5_test_leaves_no_dangling_link`, then the file plus `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` | W0 (new node) | green (RED b59206c173, fix fa8b36230e; 85-01-SUMMARY.md) |
| 85-01-03 | 01 | 1 | CDFIX-01 | D85-11..13, SC4 | gate | light set (D5GOV-01 four, sweeps, line-length, credential sweep), crash matrix (background), `scripts/suite_dangling_walk.py` -> `DANGLING 0`, `scripts/suite_precheck.py` smoke | yes | green (85-01-SUMMARY.md; walk `DANGLING 0`) |
| 85-02-01 | 02 | 2 | CDFIX-02 | D85-10 | unit, RED first | `tests/test_demo5_read_model.py -k "missing_run_record_key or deeply_nested_consumption"` (6 failed by AssertionError) | W0 (new nodes) | green (RED e82dd68e32; 85-02-SUMMARY.md) |
| 85-02-02 | 02 | 2 | CDFIX-02 | D85-08, D85-09, D85-10 | unit + structural | `tests/test_demo5_read_model.py tests/test_demo5_purity.py tests/test_demo1a_profile_boundaries.py` | yes | green (fix e50e3cd215; 85-02-SUMMARY.md) |
| 85-03-01 | 03 | 3 | CDFIX-03 | D85-05, D85-07 | unit over fixture stores, RED first | the five new legs of `tests/test_demo5_real_render_driver.py` (5 failed by AssertionError) | W0 (new nodes) | green (seam 630a9bd796, RED d2b39d587c; 85-03-SUMMARY.md) |
| 85-03-02 | 03 | 3 | CDFIX-03 | D85-05, D85-06, D85-07 | unit + structural | `tests/test_demo5_real_render_driver.py` plus the three source nodes of `tests/test_demo5_real_render.py` (never the real-render pin, D78-10) | yes | green (fix 90d4285222; 85-03-SUMMARY.md; line form `error <stage>: <ExcType>`, OQ1 agent pick) |
| 85-04-01 | 04 | 4 | CDFIX-04 | WR-05, WR-06, WR-07, IN-05 (D85-02) | checker self-test, RED first | DEBT72 `--self-test` -> `SELF-TEST 25/30`, 5 FAIL, 0 Traceback | yes | green (RED f2bb0e870f; 85-04-SUMMARY.md; re-run by the verifier, 25/30) |
| 85-04-02 | 04 | 4 | CDFIX-04 | same | checker self-test + record | DEBT72 `--self-test` -> `30/30`; `--check-record` -> `PROBLEMS 0`; `--measure` V71 line unchanged | yes | green (fix 76a3b480e0; 85-04-SUMMARY.md; 30/30, PROBLEMS 0) |
| 85-05-01 | 05 | 5 | CDFIX-04 | WR-03, WR-04, IN-03, IN-05 (D85-02) | checker self-test, RED first | SIT84 `--self-test` -> `SELF-TEST 40/46`, 6 FAIL, 0 Traceback | yes | green (RED ffbcc3f7ab; 85-05-SUMMARY.md; re-run by the verifier, 40/46) |
| 85-05-02 | 05 | 5 | CDFIX-04 | same | checker self-test + record | SIT84 `--self-test` -> `46/46`; `--check-record` -> `PROBLEMS 0` | yes | green (fix 482c3fa490; 85-05-SUMMARY.md; 46/46, PROBLEMS 0) |
| 85-06-01 | 06 | 6 | CDFIX-04 | WR-01, IN-01, CR84G-IN-01, CR84G2-WR-01, CR84G2-WR-02 | unit, RED first + mutant | `tests/test_planning_record_frontmatter.py` (2 failed by AssertionError) and `C:/temp/v72-p85/85-06-mutant.py` | yes | green (RED c20de77528; 85-06-SUMMARY.md; mutant evidence in scratch `85-06-mutant.py`) |
| 85-06-02 | 06 | 6 | CDFIX-04 | same | unit + rehearsal | `tests/test_planning_record_frontmatter.py` (11 passed); rehearsal before/after identical | yes | green (fix 2cd2adc755; 85-06-SUMMARY.md) |
| 85-07-01 | 07 | 7 | CDFIX-04 | WR-02, IN-02 | unit, RED first | `tests/test_planning_record_frontmatter.py` (2 failed by AssertionError) | yes | green (RED c06cee9061; 85-07-SUMMARY.md) |
| 85-07-02 | 07 | 7 | CDFIX-04 | same | unit + rehearsal | `tests/test_planning_record_frontmatter.py` (11 passed); rehearsal identical, HEAD 0 problems | yes | green (fix aa25804fe3; 85-07-SUMMARY.md; rehearsal judged by outcome lines, R85-E2, not full-output identity) |
| 85-08-01 | 08 | 8 | CDFIX-04 | IN-04, CR84G2-WR-03, CR84G2-IN-01, CR84G2-IN-02 | unit, seam then RED + mutant | `tests/test_planning_record_frontmatter.py` (seam 11 passed; RED 3 failed) and `C:/temp/v72-p85/85-08-mutant.py` | yes | green (seam 4c32b597ed, RED f4e1b050c0; 85-08-SUMMARY.md; CR84G2-WR-03 mutant kill evidenced in scratch `85-08-mutant.py` only, no committed test runs it: open item in 85-VERIFICATION.md) |
| 85-08-02 | 08 | 8 | CDFIX-04 | same | unit + rehearsal | `tests/test_planning_record_frontmatter.py` (15 passed) | yes | green (fix d07c465c69; 85-08-SUMMARY.md) |
| 85-08-03 | 08 | 8 | CDFIX-04 (completes), SC4 | D85-03, D85-04 | gate | manifest gates; light set; crash matrix (background); both checkers; V71 and FROZEN84 diffs; walk `DANGLING 0` | yes | green (73b367e209; 85-08-SUMMARY.md) |
| 85-09-01 | 09 | 9 | CDFIX-01 | R85-E3: CR85-WR-01, CR85-WR-02, CR85-IN-01, CR85-IN-02 | unit, RED first + in-memory disarms | `tests/test_suite_precheck_scripts.py` (5 failed by AssertionError, 31 passed) | yes | green (RED 79a66ed0fa; 85-09-SUMMARY.md) |
| 85-09-02 | 09 | 9 | CDFIX-01 | same | unit + disarm + smoke | `tests/test_suite_precheck_scripts.py` (36 passed); `$SP/85-09-disarm.txt` 5 ARMED PASSED / 5 DISARMED AssertionError; usage smoke exit 2; light set | yes | green (fix 28dfcb427b; 85-09-SUMMARY.md; `chdir` grep value 1 accepted as a plan-check defect, orchestrator pick, not a ruling) |
| 85-10-01 | 10 | 10 | CDFIX-03 | R85-E3: CR85-WR-03; D82-02 | unit, RED first | `tests/test_demo5_real_render_driver.py` (1 failed by AssertionError, then 21 passed) | yes | green (RED 74d1b70821, fix d5b0f19ab4; 85-10-SUMMARY.md) |
| 85-10-02 | 10 | 10 | CDFIX-02 | R85-E3: CR85-WR-04; D85-08 | unit, mutant RED first | `tests/test_demo5_read_model.py` (1 failed by AssertionError, then 63 passed) | yes | green (RED bb4f521ade, fix b6746c6115; 85-10-SUMMARY.md) |
| 85-10-03 | 10 | 10 | CDFIX-01..03, SC4 | shard counts | gate | manifest gates (61 passed); gap gate (205 passed); walk `DANGLING 0` | yes | green (25839e429f; 85-10-SUMMARY.md) |

*Status: green = run and passing at the commit named; the evidence is in the named SUMMARY and in 85-VERIFICATION.md (passed 5/5, 6d91203ace).*

---

## Wave 0 Requirements

- [x] `scripts/suite_dangling_walk.py`, `scripts/suite_precheck.py`, `tests/test_suite_precheck_scripts.py` (shard-1, with an estimates row) (85-01, `a7b5348c3c`; the estimates row still says 26 passed, the file now has 36: open item in 85-VERIFICATION.md)
- [x] RED evidence directory in the scratchpad: one file per finding, with its AssertionError/FAIL count and a grep showing zero tracebacks (`C:/temp/v72-p85/85-NN-red*.txt`, quoted in each SUMMARY; FAILED lines carry no ` - AssertionError` suffix on this host, so the `E` lines are the evidence)
- [x] Extract-then-plant seams land as commits that do not change behaviour, before their plants (85-03 `630a9bd796`, 85-08 `4c32b597ed`; the 85-04 `measure(git_fn=None)` seam landed in its plant commit `f2bb0e870f`, as 85-04-SUMMARY.md records)

---

## Manual-Only Verifications

All phase behaviors have automated verification.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 300s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** validation contract complete (Phase 85 close, orchestrator, 2026-12-13); this is not a developer ruling
