---
phase: 84
slug: records-recurrence-check-disposition-sitting
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-12
---

# Phase 84 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> D84-02 (R-VAL): this file must be set to a non-draft `status`, `nyquist_compliant: true` and
> `wave_0_complete: true` **before** 84-VERIFICATION.md is committed as `status: passed`.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (venv) + standard-library `.py.txt` checks |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (frozen; `--basetemp` never overridden) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py` |
| **Full suite command** | not run in Phase 84 (v7.2 Q5: one end suite, Phase 86) |
| **Estimated runtime** | ~30 seconds (quick); per-plan verify sets a few minutes |

---

## Sampling Rate

- **After every commit that adds or changes a SUMMARY, VALIDATION, VERIFICATION or REVIEW** (D84-14): run the quick
  command after the commit (the test reads HEAD).
- **Per plan:** the plan's own verify set (84-01: shard/estimates/manifest tests, the D5GOV-01 four, both whole-tree
  sweeps, the line-length gate).
- **Phase gate:** the recurrence test, both `.py.txt` checks (`--self-test` and `--check-record`), the v7.1 frozen-file
  diff command and the sitting-record `cmp`, all green before verification.
- **Max feedback latency:** 120 seconds

---

## Per-Task Verification Map

| Req ID | Behavior | Test Type | Automated Command | File Exists | Status |
|--------|----------|-----------|-------------------|-------------|--------|
| CDREC-01 | R-SUM / R-VAL / R-INST at HEAD, floor literal 84, load-bearing legs | unit (git-reading) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py` | ❌ W0 (84-01) | ⬜ pending |
| CDREC-01 | file assigned to shard-1; estimates entry valid | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py` | ✅ | ⬜ pending |
| CDREC-01 | test commit precedes first `84-*-SUMMARY.md` commit | record | `git log` add-commit order (see 84-RESEARCH § Validation Architecture) | n/a | ⬜ pending |
| CDREC-02 | debt figures equal the record; `PROBLEMS 0` | record check | `./.venv/Scripts/python.exe -B .planning/v7.2-RECORD-DEBT-CHECK.py.txt --check-record .planning/v7.2-RECORD-DEBT-RULINGS.md` | ❌ W0 (84-02) | ⬜ pending |
| CDREC-02 | no v7.1 SUMMARY/VALIDATION/VERIFICATION/REVIEW file edited | command | `git diff --quiet 7a31b0fd21 HEAD -- <frozen pathspec>` exits 0 | n/a | ⬜ pending |
| CDDISP-01 | every row ruled verbatim with relay; `UNRULED 0`, `PROBLEMS 0` | record check | `./.venv/Scripts/python.exe -B .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt --check-record ...` | ❌ W0 (84-02) | ⬜ pending |
| CDDISP-02 | each Decline names Phase 85/86 and its fix | record check | same check, routing leg | ❌ W0 (84-02) | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_planning_record_frontmatter.py` — CDREC-01 (84-01)
- [ ] `tests/suite_shards.json` / `tests/suite_estimates.json` entries (84-01)
- [ ] `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` — CDREC-02 (84-02)
- [ ] `84-SITTING-CHECK.py.txt` — CDDISP-01/02 (84-02)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The developer's ruling on each of the 16 sitting rows | CDDISP-01 | A ruling is a human judgement; no test can settle it, and it is never agent-authored or auto-approved | 84-03 `checkpoint:human-verify`: orchestrator asks through its own `AskUserQuestion`, records verbatim |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 120s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
