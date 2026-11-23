---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
plan: 01
subsystem: governance (v6.5 dispatch rule and check)
tags: [WBIND-01, R63-03, WGOV-01, dispatch-check]
requires: [62-DISPATCH-CHECK.py.txt, 63-RULINGS-PLAN.md § R63-03]
provides: [63-DISPATCH-CHECK.py.txt as the check of record for Phases 63-64, R63-03 recorded in .planning/v6.5-DISPATCH-RULE.md]
affects: [63-04 swap commit (tests/test_run_service_command.py one-line exception)]
key-files:
  created:
    - .planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-DISPATCH-CHECK.py.txt
  modified:
    - .planning/v6.5-DISPATCH-RULE.md
decisions:
  - "s56 retargeted to tests/test_run_service_entry_gates.py on the tests line (developer ruling 'Tests seam path (Recommended)', relayed)"
  - "D10.commit is evaluated whether or not the helper file differs from BASE (accepted by the orchestrator)"
metrics:
  completed: 2026-11-23
  tasks: 2
  commits: 2
---

# Phase 63 Plan 01: R63-03 dispatch rule and 63 dispatch check Summary

R63-03 is now recorded verbatim, append-only, in the v6.5 dispatch rule. A committed Phase 63 successor of the 62 dispatch check admits exactly one change to `tests/test_run_service_command.py`: the `_changed_blob_bytes` blob line swapped to `APPLICABILITY_AUTHORITY_BLOB`, in the single commit that installs the records file. It refuses any other change. Its self-test passes 93/93 in memory.

## Dispatch

This plan ran under `.planning/v6.5-DISPATCH-RULE.md` as a sequential executor dispatched by the orchestrator. Permitted paths were the rule, `63-DISPATCH-CHECK.py.txt` and this SUMMARY. No other path was written.
P0 = PLAN_BASE = `1010daedf47c41355ffbf9ae2263b774947093ba`.

## Commits

| Commit | Content |
|--------|---------|
| `978d97a95b6d60b55087f42689401c114a58d550` (C63-1) | `A 63-DISPATCH-CHECK.py.txt`, `M .planning/v6.5-DISPATCH-RULE.md`; parent = PLAN_BASE |
| this SUMMARY | committed alone |

## Task 1: rule append

- The rule's sha256 before the append was `5ff61be187f9ebfa200913bc00925f89afc73b969963e3c3e8a91dddd61acd54` (196 lines). After C63-1 it is `f1f3a8f78bfbe734f58c9b3aa441c742efae60854ac08e28714913fd209d8ada` (216 lines).
- Verify output: `APPEND_OK 216`, `TASK1_OK`. Lines 1-196 are byte-identical, so line 155 is still the stop sentence.

## Task 2: 63 check

- The check was derived from `62-DISPATCH-CHECK.py.txt` by asserted-unique replacements. Diff stat: `1 file changed, 110 insertions(+), 6 deletions(-)`, 1468 -> 1572 lines. sha256 `f496ab00f0d36f6e055ad9557d5aa02e8e5d9c471f52042836a9a6cd8455d87e`.
- The 62 check is not edited.
- Self-test (`--end 978d97a95b --self-test`, exit 0), tail:

```
control-A OK sha256 e3fe58a6c18a242da390521da7ae3da1278b5cb9006833ea97b97273740134c7 indexes [43, 44]
control-B OK ems_v2 rows at base 7
census-control OK
control-R63 OK
COVERAGE OK sub-rules=73 mutated=72 unreachable=1
SELF-TEST 93/93
```

  The new mutants each print `armed disarmed restored`: `s90 D2.r6303`, `s91 D4.r6303`, `s92 D10.content`, `s93 D10.commit`. So does the retargeted `s56 D4.unknown`. The worktree self-test before the commit gave identical figures.
- `--end HEAD` (63 check): `PLANS 14` / `PROBLEMS 0` (exit 0).
- The 62 check at `--end HEAD` was run once and recorded. Nothing was done about its output, which is the expected result that retires it as the check of record:

```
PLANS 14
PROBLEM D4 .planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-04-PLAN.md: 'tests/test_run_service_command.py' is neither a seam path nor an ems_v2_ new path [D4.new_glob]
PROBLEM D4 .planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-04-PLAN.md: 'tests/test_run_service_command.py' exists at f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c and is outside the seam (not new) [D4.new]
PROBLEMS 2
```

## Developer rulings on s56 (relayed by the orchestrator from its own AskUserQuestion, 2026-11-23)

The first attempt measured `SELF-TEST 92/93`. Existing mutant s56 removed `base_exists` for `src/hayes_verify/run_service_entry.py`, and plan 63-04 lists that path on its src line, so armed s56 gave `['D4.unknown', 'D4.unknown']`. The executor stopped and reverted by hand.

1. **Superseded.** Selected option: "Retarget s56 path (Recommended)". It was offered as: "In the 63 copy only, point s56 at a src path that exists at BASE and no v6.5 plan lists (e.g. src/hayes_verify/run_service_chain.py). Its sid and expected ['D4.unknown'] are kept, the target is 93/93, and the deviation is recorded in the SUMMARY."
   The premise failed. `run_service_chain.py` is not a seam path, so it also raised `D4.new_glob`: measured `SELF-TEST 92/93`, s56 armed `['D4.new_glob', 'D4.unknown']`. The executor stopped and reverted by hand again.
2. **In force.** Selected option: "Tests seam path (Recommended)". It was offered as: "Point s56 at the tests line: list_on('- tests/: ', 'tests/test_run_service_entry_gates.py') + be(same, None), keeping sid and expected ['D4.unknown']. That seam path is on no 62/63 plan's tests line today. If a Phase 64 plan lists it, the problem returns, and only a self-test re-run at phase end would catch it."

## Deviations from Plan

1. **s56 retargeted (developer ruling 2 above).** The plan said "The existing 89 mutants and three controls are unchanged." In the 63 copy only, s56 now targets `tests/test_run_service_entry_gates.py` on the tests line instead of `src/hayes_verify/run_service_entry.py` on the src line. Its sid `D4.unknown` and expected list `['D4.unknown']` are unchanged. A comment above s56 and the header paragraph name the ruling and say the earlier src retarget was superseded. The 62 check's s56 is untouched.
2. **D10.commit is always evaluated** (accepted by the orchestrator). The plan placed "Independently, if len(r6303_commits) > 1 ..." under `when r6303_rev != r6303_base`. `leg_d10` evaluates the commit test whether or not the file differs from BASE, which is stricter. For example, a change followed by a revert gives two touching commits, and that is flagged. s93 and control-R63 behave as specified.

## Fragility note (Phase 64)

s56 is load-bearing only while no v6.5 plan lists `tests/test_run_service_entry_gates.py`. If a Phase 64 plan lists it, armed s56 again yields two `D4.unknown` hits and the self-test drops to 92/93. Only a `--self-test` re-run at phase end would catch this, so Phase 64's close must re-run `63-DISPATCH-CHECK.py.txt --self-test`.

## Worktree (T-1-11)

Before-snapshots for this run: porcelain 268, `-uall` 292, diff sha256 `d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62`. The after-snapshots are compared by the Task 2 verify one-liner after this SUMMARY is committed. Scratch scripts and outputs live only in the session scratchpad (`.../scratchpad/p63/63-01-*`).

## Threat mitigations as built

- T-63-14: D10.content and D10.commit, with mutants s92 and s93 and control-R63.
- T-63-15: D4.r6303 and D2.r6303, with mutants s91 and s90; `--end` gives PROBLEMS 0.
- T-63-16: D1 with `RULED_SHA256["R63-03"]`, which passes at HEAD.
- T-63-17: Task 1 verify.
- T-63-18: the 62 check is unchanged; Task 2 verify runs `git diff --quiet`.
- T-63-19: snapshot `cmp`.

## Known Stubs

None.

## Self-Check: PASSED

- `63-DISPATCH-CHECK.py.txt` and `.planning/v6.5-DISPATCH-RULE.md` exist at `978d97a95b`.
- Commit `978d97a95b6d60b55087f42689401c114a58d550` exists, and its parent is PLAN_BASE.
