---
phase: 66
slug: the-15-reds-diagnose-fix-or-re-baseline-per-test
status: planned
nyquist_compliant: true
wave_0_complete: false
created: 2026-11-27
---

# Phase 66 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Derived from 66-RESEARCH.md
> § Validation Architecture; the planner fills the per-task map with the fixed task ids. Plans 66-01..03 run before
> the per-test checkpoint; the fix, registry and compare plans are planned after its rulings (D66-04), so their rows
> below are marked "post-checkpoint" and their Wave 0 items stay open until those plans exist.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 in `./.venv` (Python 3.12.10), plugin `-p tests.aa4_suite_netblock` |
| **Config file** | `pyproject.toml`, which owns basetemp. Never pass `--basetemp`. |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <edited file>` (background if over 60 s) |
| **Full suite command** | Not run in this phase (D66-06; Phase 69). The phase gate is one background TARGETED66 run compared with BASE65. |
| **Estimated runtime** | CHECK66 under 10 s; the 66-02 clone base run over 958 nodes and the fix runs are backgrounded; the 15-node run took 527 s. |

---

## Sampling Rate

- **After every task commit:** the task's own check (CHECK66 gate, extraction digests, diagcheck, parse), and for any
  later test edit the edited file alone plus `tests/test_demo1b_consumption_record.py`. One venv python at a time.
- **After every plan:** CHECK66 default run `PLANS 16` / `PROBLEMS 0` (more once later plans exist) and `--self-test`
  `SELF-TEST 58/58`; the delta worktree checks `SRCTESTS_SAME`, `SRCDIFF_SAME`, `REFS_SAME`.
- **Phase gate:** the TARGETED66 compare `COMPARE_OK` / `EXPECT_OK` (post-checkpoint plan), before verify.
- **Max feedback latency:** 60 s in the foreground; anything longer runs in the background, unpiped.

---

## Per-Task Verification Map

| Req / SC | Behavior | Test Type | Automated Command | File Exists |
|----------|----------|-----------|-------------------|-------------|
| CHECK66 (R66-01, R66-02) | Phase 66 seam appended; seam-appending self-test cases use a computed free id; duplicate-heading control | script | `66-01-gate.py after` (`GATE_OK`: default = `gate-output`, self-test = `selftest-after`, 58/58) and `66-01-control.py` (`CONTROL_OK`) | edited in 66-01 T1 |
| SC1 | 15 rows, F/F641/BASE65 failure and cause each, environmental named | record + script | `66-02-diagcheck.py` in the five-argument form of 66-02 Task 3's verify (record, elines, questions, clean-part output, clean-collect count) prints `DIAG_OK`; `66-03-rulings.py fillcheck` prints `FILLCHECK_OK`; `66-02-recordcheck.py` prints `RECORDCHECK_OK` | created in 66-02 T3 |
| SC1 (evidence) | E lines read on `E` lines from sha256-pinned outputs | script | `66-02-elines.py` equals the `elines-output` block (sha256 `ef39c708...14ae`) | 66-02 T1 |
| D66-03 / D66-05 | each fix exact, rehearsed against whole files and every reader, bytes bound to the record | clone runs + script | `66-02-judge.py faithful` (958) and 8 `delta` runs `DELTA_OK`; `66-02-applied.py` `APPLIED_OK` | 66-02 T1-T3 |
| SC2 (ruling half) | one verbatim ruling per test, per-file items, unruled -> pause | checkpoint + script | blocking `checkpoint:human-verify` (66-03 T2); `66-03-rulings.py parse` `PARSE_OK`, `PHASE PROCEED` or `PHASE PAUSE <ids>`; `RENDER_STABLE` | 66-03 T2-T3 |
| SC2 (answered forms) | the record parses once answered (Phase 39 lesson) | script | `66-03-rulings.py rehearse` sha256 `658db18c...1727`, `REHEARSE_OK` (66-02 T3, 66-03 T1) | rehearsed in 66-02 T3 |
| SC2 (fixed half) | fixed nodes PASSED at the phase end | targeted + compare | post-checkpoint fix plans; TARGETED66 compare CHANGED = the FIXED rows | post-checkpoint |
| SC3 | 15 registry rows, each fixed or with a ruling id; no "expected" without one | unit | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_v66_ruled_reds.py` | post-checkpoint (registry plan) |
| SC4 | no `../ems` command; no un-named outcome change | scan + compare | `../ems` count over each plan's authored scripts prints 0; demo0 outcome lines only in `66-02-vv-out.txt`; TARGETED66 compare GONE 0, CHANGED = FIXED rows | 66-01..03 verifies; compare post-checkpoint |
| lint | line length of edited files | gate | `ruff check --config pyproject.toml` on scratch copies (66-02 T2); `tests/test_lint_line_length_regression.py` after C66-C (66-01 T1) | exists |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

Fixed task ids (planner, 2026-11-27): 66-01 T1 (gate before, apply, gate after, CONTROL_OK, C66-C, lint) / T2
(SUMMARY); 66-02 T1 (gate, pins, readers, elines, vv, clone legs, clean figures, overlay, base FAITHFUL) / T2 (fix pairs,
8 delta runs, APPLIED lines, lint) / T3 (record, APPLIED_OK, rehearse, DIAG_OK, C66-D, SUMMARY); 66-03 T1 (gate, fill,
rehearse, batches) / T2 (checkpoint) / T3 (render, parse, C66-R, SUMMARY).

---

## Wave 0 Requirements

- [x] The CHECK66 self-test change (R66-02): planned as 66-01 T1, rehearsed in memory (58/58, CONTROL_OK).
- [x] The diagnosis checker, judge, readers, applied and rulings tools: exact blocks in 66-02 / 66-03 with
      pre-registered digests.
- [ ] `tests/test_v66_ruled_reds.py` (SC3): the registry plan, planned after the 66-03 rulings.
- [ ] `.planning/v6.6-RULED-REDS.json`: generated by the registry plan from `66-RULINGS-CHECKPOINT.md`.
- [ ] `66-NN-compare.py` / `expect.py`, derived from 65.1-08's: the TARGETED66 compare plan.

*Existing infrastructure covers the framework.*

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Per-test disposition of each of the 15 reds | DRED-01, D66-04, SC2 | Only the developer may decide a red is expected or permit a fix | 66-03 T2: one AskUserQuestion question per test, then the per-file items and R66-D13; answers recorded verbatim; never auto-approved |
| A STOP (any unexpected CHANGED node, a pre-registered figure that differs, a check problem) | stop sentence of `.planning/v6.6-DISPATCH-RULE.md` | Only the developer can rule on it | The orchestrator asks one test per question and records the answer verbatim |

---

## Validation Sign-Off

- [x] All tasks have an `<automated>` verify step or a Wave 0 dependency (66-01..03: 8/8 tasks)
- [x] Sampling continuity: no 3 consecutive tasks without an automated verify
- [ ] Wave 0 covers all MISSING references (three items open until the post-checkpoint plans exist)
- [x] No watch-mode flags
- [x] Feedback latency < 60 s, or the run is backgrounded
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** pending plan-checker round 2.
