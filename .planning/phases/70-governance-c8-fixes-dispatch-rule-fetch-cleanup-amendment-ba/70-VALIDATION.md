---
phase: 70
slug: governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-04
---

# Phase 70 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `70-RESEARCH.md` § Validation Architecture. Rulings: `70-PLAN-RULINGS.md` (R70-01..04).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest in the repo venv (`./.venv/Scripts/python.exe -m pytest`) |
| **Config file** | `pyproject.toml` (owns `--basetemp`; never pass it yourself) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock <file>::<test>` |
| **Full suite command** | **Forbidden in this phase** (start ruling Q4: it runs once, in Phase 72) |
| **Estimated runtime** | single nodes seconds; whole `tests/test_v61_closing_packet.py` about 6 min (background) |

Before every pytest run, `ps -W | grep -i venv | grep -ic "pytho[n]"` must print 0. Never judge pass or fail from a
piped command's exit code. Redirect to a file and read the summary line.

---

## Sampling Rate

- **After every task commit:** the tests of the files that task touched (node ids or single files), plus the dispatch
  check's default run when the task adds a plan or a seam.
- **After every plan wave:** the 8 D70-01 nodes, `tests/test_riskmvp_fetch.py` (whole, in the background),
  `tests/test_v67_run_package.py`, `tests/test_suite_shard_partition.py` and
  `tests/test_lint_line_length_regression.py`.
- **Phase gate (targeted, no full suite):**
  - everything above;
  - the whole of `tests/test_v61_closing_packet.py`, `tests/test_v61_closing_gate.py` and
    `tests/test_v62_closing_gate.py`;
  - `tests/test_v66_run_package.py` and `tests/test_v66_gate_records.py`, which must be unchanged and green;
  - `tests/test_aa4_suite_credential_sweep.py`;
  - `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`;
  - a porcelain-count comparison.
- **Max feedback latency:** about 6 min, for the longest single file.

---

## Per-Task Verification Map

| Req | Behavior | Test Type | Automated Command | File Exists | Status |
|-----|----------|-----------|-------------------|-------------|--------|
| RGOV-01 | Every v6.7 plan has a permitted-paths section inside the seam. Negative controls refuse out-of-seam, never-edited and frozen paths. | script | `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt --self-test` and the default run (`PROBLEMS 0`, `PLANS >= 1`) | ❌ W0 | ⬜ pending |
| RGOV-01 | The check is committed before the first source edit. | git | `git log --format=%h --reverse` over the check versus `src tests docs` | n/a | ⬜ pending |
| RFIX-01 | An exhausted rename leaves no `.partial`. A blocked cleanup names the leftover. The next fetch names the leftover (D70-04). | unit | `tests/test_riskmvp_fetch.py::<new tests>` | ❌ W0 | ⬜ pending |
| RFIX-01 | The cleanup clause and the temp-sibling detail are load-bearing, shown in memory. | unit | `tests/test_riskmvp_fetch.py::*_is_load_bearing` | ❌ W0 | ⬜ pending |
| RFIX-02 | `HEAD:CLAUDE.md` first 8091 B has sha256 `0555b210…`. The draft and walkthrough name the base by length and sha256, never as a bare offset. | unit | `tests/test_v67_run_package.py::<base tests>` | ❌ W0 | ⬜ pending |
| RFIX-03 | The pair is refused on a mismatch or an overlap. The placeholders are distinct. Each clause is load-bearing. | unit | `tests/test_v67_run_package.py::<pair tests>` | ❌ W0 | ⬜ pending |
| SC5 / D70-01 | The 8 named tests are green. The 5 frozen modules (R70-03) are byte-identical. | unit + git | the 8 node ids; `git diff --quiet` over the frozen paths | ✅ | ⬜ pending |
| shard manifest | The new test file is assigned to a shard and the counts sum. | unit | `tests/test_suite_shard_partition.py` | ✅ | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `.planning/v6.7-DISPATCH-RULE.md` and `.planning/v6.7-DISPATCH-CHECK.py.txt`, committed before any source edit
- [ ] the new RED fetch tests in `tests/test_riskmvp_fetch.py`, failing on a real assertion and not on an ImportError
- [ ] `tests/test_v67_run_package.py` and `docs/v67_run_package/*`
- [ ] `tests/suite_shards.json` re-recorded

---

## Manual-Only Verifications

All phase behaviors have automated verification.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 400s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
