---
phase: 86
slug: end-suite-disposition-closure
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-13
---

# Phase 86 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `86-RESEARCH.md` § Validation Architecture. Round 1 (D86-11) covers plans 86-01..86-04; round 2 rows
> (fix plan, pre-registration and freeze, governed run, table) are added when round 2 is planned.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | each `.py.txt` checker's own `--self-test`; pytest `>=8,<9` only for `tests/test_planning_record_frontmatter.py` in round 1 |
| **Config file** | `pyproject.toml` (it owns `--basetemp=.pytest-temp`; never pass `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -B <checker>.py.txt --self-test` |
| **Full suite command** | none in round 1 (v7.2 Q5: the one governed suite is the round-2 end suite) |
| **Estimated runtime** | seconds per checker; frontmatter test about 12.5 s |

---

## Sampling Rate

- **After every task commit:** the touched checker's `--self-test`; `git diff --quiet 7a31b0fd21 HEAD --` over CHECK83 and ENDCHK (both exit 0); the full porcelain count compared with N0.
- **After every plan:** the above plus `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py`, and `ruff check` on the edited files only.
- **Round-1 gate:** every checker's `--self-test` full; both byte-identity commands exit 0; SIT86 over the committed sitting record prints `PROBLEMS 0`.
- **Never in round 1:** the full suite. One pytest process at a time.

---

## Per-Task Verification Map

*The planner fills this from the round-1 plans. Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|

---

## Wave 0 Requirements

- [ ] `86-SITTING-CHECK.py.txt` and `86-SITTING-PACKET.md` (86-01)
- [ ] `86-PREREG-CHECK.py.txt` and its scratch RED harness (86-03)
- [ ] `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` and its scratch RED harness (86-04)

No framework install.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Every sitting answer is the developer's own selection | CDEND-03 (D86-01) | No machine check can prove who answered | Blocking `checkpoint:human-verify`: the orchestrator asks each question through `AskUserQuestion` in the main session; never auto-approved, never agent-authored |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s per task
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
