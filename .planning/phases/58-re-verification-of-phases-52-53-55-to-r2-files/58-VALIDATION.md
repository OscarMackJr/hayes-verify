---
phase: 58
slug: re-verification-of-phases-52-53-55-to-r2-files
status: validated
nyquist_compliant: true
wave_0_complete: true
created: 2026-11-19
---

# Phase 58 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `58-RESEARCH.md` § Validation Architecture. Records-only phase (Q6): no test is added. The checks are the
> committed `58-R2-CHECK.py.txt` (created in this phase), the existing Phase 56/57 record checks, and the single
> D58-01 pytest run (evidence, not a new test).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 on CPython 3.12.10 (`./.venv/Scripts/python.exe`), plugin `tests.aa4_suite_netblock`, for the D58-01 run only; record checks are committed `.py.txt` scripts |
| **Config file** | `pyproject.toml` (never edited; owns basetemp) |
| **Quick run command** | `./.venv/Scripts/python.exe -B .planning/phases/58-re-verification-of-phases-52-53-55-to-r2-files/58-R2-CHECK.py.txt --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD --pending-ok` |
| **Full suite command** | none (the governed suite is excluded by Q2/Q4). Phase gate: strict `58-R2-CHECK.py.txt`, `56-DISPATCH-CHECK.py.txt`, `57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed`, `57-NA-CHECK.py.txt --end HEAD` |
| **Estimated runtime** | D58-01 run about 250 s (measured 250.6 s and 253.15 s earlier; one outlier 495.88 s) |

Every `--base` argument is the full sha `d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae`. The short form makes
`57-NYQUIST-CHECK` print `PROBLEM M2` (corrected in Phase 57 at b09e182116).

---

## Sampling Rate

- **After every task commit:** the quick command (`--pending-ok`) and `56-DISPATCH-CHECK.py.txt`; porcelain equals 268 plus only files under the 58 directory.
- **After every plan wave:** both, plus `git diff --name-only | wc -l` prints 9.
- **Phase gate:** strict `58-R2-CHECK.py.txt`; the SC1 and SC4 diffs; the Phase 57 SC3 gate with `--require-performed`.
- **Max feedback latency:** 60 seconds for record checks; the D58-01 run goes in the background.

---

## Per-Task Verification Map

Requirement-level map (task ids are bound by the plans).

| Req / SC | Behavior | Test Type | Automated Command | File Exists | Status |
|----------|----------|-----------|-------------------|-------------|--------|
| LVER-01 / SC1 | three -R2 files in the 58 directory, goal-backward, each naming the last Phase 56 commit `bc6046c19550108de2b09e039019331df801c314` and the last Phase 57 commit (pinned at planning) in full; the originals unchanged | record check + git | `58-R2-CHECK.py.txt` legs R1, R2; `git diff --quiet d37e54d481 HEAD -- .planning/phases/5[235]-*/5?-VERIFICATION.md` exits 0 | ✅ | ✅ green |
| LVER-01 / SC2 | the 52 item-2 transcript at a named HEAD: the 5-line header with worktree lines, `# pytest_exit:` read from pytest, the summary lines, `# final:` | record check | leg R7 | ✅ | ✅ green |
| LVER-01 / SC3 | each HEAD-red check named with its ruling (52-RECORDS 2 by R52-03; 53-XF 7 by C4; 55-GATE 1 by the post-REC ruling); any other red check listed as a developer finding | record check | leg R3 | ✅ | ✅ green |
| LVER-01 / SC4 | no code, schema, test, script or CLAUDE.md change | git | `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts CLAUDE.md` exits 0 (leg R8 and the gate) | ✅ | ✅ green |
| D58-02 | `status: passed` only if every human item cites a committed ruling (quote a byte substring of `git show <commit>:<path>`) or the measured green run; R58-01/R58-02 cited for 52-1 and 55-1 | record check | legs R4, R6 | ✅ | ✅ green |
| Disclosures | no disclosure of an original dropped (token counts) | record check | leg R5 | ✅ | ✅ green |
| Dispatch | every Phase 58 PLAN carries the permitted-paths section | record check | `56-DISPATCH-CHECK.py.txt` -> `PROBLEMS 0` | ✅ | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `58-R2-CHECK.py.txt` with legs R1-R8 and a self-test with a negative control per leg (58-01, a1115c6913; gap-closed by 58-07 at 17af230a82, SELF-TEST 43/43 under R58E-02/R58E-03)
- Framework install: none.

Pre-registered before the first -R2 is written:
- human-item counts 2 / 2 / 1 (52 / 53 / 55);
- 79 nodes collected by the D58-01 run;
- HEAD-red counts 2 / 7 / 1;
- the two last-commit hashes;
- residuals 16 = 7 (53) + 9 (55);
- worktree header 9 paths, sha `d84eeab9...`;
- porcelain 268.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Rulings that settle each human item | LVER-01 / D58-02 | only the developer rules; the agent cites | Already given: the item rulings listed in `58-RESEARCH.md` § 1, plus R58-01/R58-02 (`58-RULINGS-PLAN.md`); any red check outside SC3 is put to the developer as a finding |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s for record checks
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** validated 2026-11-20 by the orchestrator from the gate re-run `58-GATE-RUN-R2.txt` (41b87d0cf1): every row below is green by its named command. Not a developer ruling.
