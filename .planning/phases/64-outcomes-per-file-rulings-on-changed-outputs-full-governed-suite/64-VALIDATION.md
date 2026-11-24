---
phase: 64
slug: outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
status: planned
nyquist_compliant: true
wave_0_complete: false
created: 2026-11-24
---

# Phase 64 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: 64-RESEARCH.md § Validation
> Architecture; planning rulings R64-01..04, R64-06 and R64-07 (64-RULINGS-PLAN.md, `7f8b165470`, `13e96bccce`,
> `8defba8343`).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` (owns `--basetemp`; never pass it) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py tests/test_ems_v2_run_records_purity.py` |
| **Carried-node command** | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <the R63-02 98 node ids>` (~58 s at HEAD) |
| **Full suite command** | six shards per SUITE-SHARD-PROCEDURE.md, orchestrator-run, `run_in_background` only |
| **Estimated runtime** | quick ~60-240 s; phase set ~400 s (background); full suite ~5.5 h |

---

## Sampling Rate

- **After every task commit:** the quick command for the edited files; `./.venv/Scripts/python.exe -m ruff check <edited files>` (never `--fix`, never repo-wide); then `tests/test_lint_line_length_regression.py`.
- **After every plan wave:** the Phase 64 dispatch check `--end HEAD` -> `PROBLEMS 0` (every plan's last verify); the carried-node command and `tests/test_run_service_pins.py` where the plan moves outputs (64-07, 64-10).
- **Phase gate:** the full governed suite once (Q12), classified by a pre-registered committed classifier, with per-file questions giving a ruling per test (D64-14); the dispatch check `--self-test` (64-10).
- **Max feedback latency:** 240 s for the quick command; longer runs background.

---

## Per-Task Verification Map

| Plan / Task | Requirement / decision | Behavior verified | Type | Automated command (from the task's `<verify>`) | Status |
|-------------|------------------------|-------------------|------|-----------------------------------------------|--------|
| 64-01 T1 | WOUT-01, D64-09, R64-01/04/06 | rule appended verbatim; CHECK64 D7/D10 revisions with `control-D7-ruled` and mutants; P0 is exactly 10 plans + 2 planning-doc modifications | script | `RULE_APPEND_OK`; `P0_OK`; `64-DISPATCH-CHECK.py.txt --self-test` -> `COVERAGE OK`, `SELF-TEST n/n` | ⬜ |
| 64-01 T2 | WOUT-01, D64-01, R64-04 | D11 legs: positional edits, whole-id per-path content (any subset, ruled-but-unapplied, partial apply), completeness from 64-APPLY-RESULT.md; `control-R64` / `control-dup-lines` / `control-subset` / `control-ruled-unapplied` / `control-partial-apply`; `mutant-half-id` / `mutant-split-id` / `mutant-incomplete-at-apply-result` / `mutant-noop-edit` | script | `--self-test` (6 controls OK, 4 mutants) and `--end HEAD` -> `PROBLEMS 0`, `INFO D11 not yet applicable` | ⬜ |
| 64-01 T3 | D64-08 | RV24 wording only | unit + script | `$SCRATCH/64-01-rv24check.py` -> `RV24_OK`; `tests/test_ems_v2_run_records_purity.py` 0 failed | ⬜ |
| 64-02 T1 | D64-09, R64-05 | S1 row bytes; D7.ruled_row rehearsed | script | `$SCRATCH/64-02-rehearse.py` -> `REHEARSE OK` x3, `ROW_BYTES_OK` | ⬜ |
| 64-02 T2 | D64-09 | S1 ruled verbatim | human + record | checkpoint:human-verify; one `## S1 -- ` section; `--end HEAD` `PROBLEMS 0` | ⬜ |
| 64-03 T1 | WOUT-01, D64-02 | generator from E63 start bytes, real code path, in-repo `--out` refused | script | `main --out` -> `SITES 49`, `DISTINCT_POSITIONS 49`, `CM_94826FC0 10`, `NEWGOLD 28818 500a8e73`, `TERMINAL 7374 06fbadbd`, `INREPO_EXIT=2` | ⬜ |
| 64-03 T2 | WOUT-01, D64-03 | 12 named REGEN tests incl. any-subset, duplicate-line and helper-source-independence tests (children: `netblock_installed` true, `hayes_verify_file` under REPO_ROOT/src; `NoOpEdit` refused); shard/sweep set | unit | `pytest ... tests/test_ems_v2_output_regen.py` (<=240 s); shard/sweep run incl. `test_no_test_writes_the_real_consumption_record` | ⬜ |
| 64-04 T1 | WOUT-01, D64-06 | positioned W edits at E63, counts, `unattributed` listed | script | `$SCRATCH/64-04-build.py --check-only` -> `EDITS 49 FILES 12 WHOLE 2 POSITIONS 49`, no `NOOP` line | ⬜ |
| 64-04 T2 | R64-02 | off-tree probes A/B, N rewrites as positioned edits; REGEN's fresh-regeneration node red by construction off-tree (no rulings record in the clone) | script | `HAYES_VERIFY_FILE` inside the clone; probe summary lines; `TREE_UNCHANGED` | ⬜ |
| 64-04 T3 | WOUT-01 | edits table committed and frozen | script | `EDITS_OK 22`; `FINAL_CHECK_EXIT=0`; `--end HEAD` `PROBLEMS 0` | ⬜ |
| 64-05 T1 | WOUT-01, D64-04, D64-06 | packet sections, flags first, closed label sets, diff shas | script | `$SCRATCH/64-05-render.py --check` -> `PACKET OK 22`; `--check --self-test` -> `NEGATIVE CONTROLS 3/3` | ⬜ |
| 64-05 T2 | WOUT-01 | packet committed alone | script | C64-5 name-status; `--end HEAD` `PROBLEMS 0`; REGEN `PYTEST_EXIT=0` | ⬜ |
| 64-06 T1 | WOUT-01 | full `leg_d11` and REGEN's reader rehearsed on answered, unapplied and batch-1-applied forms of the real questions | script | `$SCRATCH/64-06-rehearse.py` -> `REHEARSE OK` x4; `BATCHES 6 [4, 4, 4, 4, 4, 2]` | ⬜ |
| 64-06 T2 | WOUT-01, D64-05 | 22 verbatim rulings, one commit per batch | human + record | checkpoint:human-verify; anchored `Not ruled.` count 0; `--end HEAD` `PROBLEMS 0`; `NO_OUTPUT_CHANGED` | ⬜ |
| 64-07 T1 | WOUT-01, D64-07, R64-04 | only admitted ids written, one commit per batch | script | `--end HEAD` `PROBLEMS 0` after each apply commit; `PROTECTED_UNCHANGED`; `RUFF_EXIT=0` | ⬜ |
| 64-07 T2 | WOUT-01, WREG-01, D64-03 | real-tree outcomes equal the rulings; determinism over the admitted subset | script + unit | `$SCRATCH/64-07-judge.py --self-test` -> `JUDGE SELF-TEST 3/3`; judge -> `JUDGE_OK`, `CUT` 0; `WREG_PIN_OK` | ⬜ |
| 64-08 T1 | D64-09 | S2 options with bytes, items and measured consequences; D7 rehearsed | script | `$SCRATCH/64-08-counts.py` -> `REHEARSE OK` >= 5; 3 consequence lines; `MANIFEST_UNTOUCHED` | ⬜ |
| 64-08 T2 | D64-09, D64-14 | S2/B1/B2 ruled verbatim | human + record | checkpoint:human-verify; anchored `Not ruled.` count 0 | ⬜ |
| 64-08 T3 | D64-09, WREG-01 | ruled manifest bytes; shard tests equal printed consequences | unit + script | `pytest ... test_suite_shard_partition.py test_suite_shard_completeness.py`; `collect-check`; `--end HEAD` `PROBLEMS 0` | ⬜ |
| 64-09 T1 | WREG-01, D64-11 | classifier pre-registered; ASK_IF_RED; `CLASS.rerun_unclean`; `control-crlf` | script | `64-WREG-CLASSIFY.py.txt --self-test` -> `COVERAGE OK`, `control-crlf OK`, `SELF-TEST n/n` | ⬜ |
| 64-09 T2 | WREG-01, D64-13 | six shards, Kernel-Power, re-runs complete, unclean re-runs flagged | script | `$SCRATCH/64-09-rerun-check.py` -> `RERUN SELF-TEST 3/3`, `RERUN_OK`, any `RERUN_UNCLEAN` recorded; `FROZEN_HEAD_OK` | ⬜ |
| 64-09 T3 | WREG-01 (SC3) | run record and WREG-01 result for 62/63/64 | script | classifier `FINDINGS <n>`; three `## Phase 6x` sections; six shard sections | ⬜ |
| 64-09 T4 | WREG-01, D64-14 | per-file questions in the R64-07 pair form, a ruling per test (single-select answers also write their `**Ruling for**` line) | human + record | checkpoint:human-verify; `SETS_EQUAL` (ruled node set equals FINDING node set), `NONODE 0`; anchored `Not ruled.` count 0 | ⬜ |
| 64-10 T1 | WREC-01, D64-12 | one-line amendment, not ticked | command | `WREC_OK [64]`; `FIXTURE_PRESENT` | ⬜ |
| 64-10 T2 | WOUT-01, WREG-01 (SC2, SC5) | phase-end checks; every red mapped to a ruling | script + unit | CHECK64 `--end HEAD` `PROBLEMS 0` and `--self-test`; `WREG_PIN_COMMITTED_OK` / `WREG_PIN_WORKTREE_OK`; `$SCRATCH/64-10-closemap.py` -> `CLOSEMAP SELF-TEST 5/5`, `CLOSE_OK`; `DEBT_LINE` (D64-08 debt verbatim in the SUMMARY) | ⬜ |

Requirement -> test map (from research):

| Requirement | Behavior | Test Type | Automated Command | File Exists |
|-------------|----------|-----------|-------------------|-------------|
| WOUT-01 | each accepted output equals a fresh regeneration (any accepted subset); two regenerations identical; flipped byte reported | unit | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py` | ❌ W0 (64-03) |
| WOUT-01 | the accepted files' reading tests pass | unit | carried-node command; only Keep-old / STOP / R64-02 Keep-red nodes red (64-07 judge) | ✅ |
| WOUT-01 | only ruled files/lines changed; every admission cites its ruling (incl. D10 revision per R64-04) | script | `./.venv/Scripts/python.exe -B .planning/phases/64-*/64-DISPATCH-CHECK.py.txt --end HEAD` -> `PROBLEMS 0`; `--self-test` all OK | ❌ W0 (64-01) |
| WOUT-01 | each ruling verbatim, one per file/node, none agent-authored | record + human | `64-WOUT-RULINGS.md` committed alone; `checkpoint:human-verify` | ❌ W0 (64-06) |
| WREG-01 | pinned set, demo1a/1b, profile, `.gitignore` unchanged (SC5) | command | `git diff --quiet f46c390cc9 HEAD -- <pinned set>` exits 0, and the worktree form | ✅ |
| WREG-01 | 45 pins | unit | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_pins.py` | ✅ |
| WREG-01 | phase-end comparison vs EV62-B baseline | script | committed Phase 64 classifier `64-WREG-CLASSIFY.py.txt` (CR stripped) | ❌ W0 (64-09) |
| WREG-01 / D64-09 | shard floor and counts | unit | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py` | ✅ |
| WREC-01 | amendment present; tick by hand with derivation after verification | command | byte check of `.planning/REQUIREMENTS.md` (`WREC_OK [64]`) | ✅ |
| D64-08 | RV24 wording | unit | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_run_records_purity.py tests/test_lint_line_length_regression.py` | ✅ |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

Created by plans, not yet present (so `wave_0_complete: false` until they land):

- [ ] `tests/test_ems_v2_output_regen.py` — generator + D64-03 determinism tests, with its R62-01 shard-3 row (S1 ruling, 64-02; created 64-03)
- [ ] `64-DISPATCH-CHECK.py.txt` — 63's check plus ruled-output legs (R64-01 new golden path, R64-04 D10 revision, D64-09 D7 revision) and mutants (64-01)
- [ ] phase-end full-run classifier `64-WREG-CLASSIFY.py.txt` — pre-registered, committed before shard 1 (64-09 Task 1)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Per-file Accept / Keep old / Stop ruling | WOUT-01 | Developer-owned judgement (Q6, D64-05) | Committed packet; orchestrator's own AskUserQuestion, batches of ≤4; record verbatim (64-06) |
| Per-node Rewrite / Keep red / Stop for the 7 logic nodes | WOUT-01 (R64-02, R64-06) | Test-logic change is a STOP (D64-01) unless ruled Rewrite | Packet shows measured outcome and the rewrite with its diff sha256; one question per node (64-06) |
| Shard row and manifest numbers | D64-09 | Developer ruling before the run | Exact bytes and measured consequences; edit only on ruling (64-02, 64-08) |
| Full-run outcome changes | WREG-01 (D64-14, D64-11) | Developer ruling per test | One question per file in the R64-07 pair form, a ruling per test, split into stated 'part i of m' questions for more than two nodes (64-09) |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 240 s (quick command; longer runs background)
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** pending (planner set the map; the plan-checker re-checks)
