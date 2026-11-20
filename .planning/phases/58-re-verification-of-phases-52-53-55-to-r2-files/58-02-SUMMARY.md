---
phase: 58-re-verification-of-phases-52-53-55-to-r2-files
plan: 02
subsystem: records
tags: [re-verification, pytest-run, evidence, LVER-01, D58-01]
provides: ["58-52-ITEM2-RUN.txt, the 52 item-2 re-run transcript (EV58)"]
affects: [58-03, 58-06]
key-files: {created: [58-52-ITEM2-RUN.txt, 58-02-SUMMARY.md], modified: []}
key-decisions: ["D58-01 run as-is in the dirty worktree, disclosed"]
requirements-completed: []
duration: 4min
completed: 2026-11-20
---

Dispatch rule: .planning/v6.3-DISPATCH-RULE.md (orchestrator-run, D58-01; no executor dispatched)

# Phase 58 Plan 02: the 52 item-2 re-run Summary

**The two v6.1 closing test files ran once at f80dfb3701, in the background and unpiped: pytest exit 0, `79 passed in
207.77s (0:03:27)`, 79 PASSED (41 packet, 38 gate), 0 FAILED, 0 ERROR -- the pre-registered result. The transcript was
written by code and committed alone as EV58.**

## Figures

- PLAN_BASE (the run commit): `f80dfb3701bd4d60f21330e982c38fd96facb4f8`. No commit landed between the launch and EV58.
- EV58: `3cad65bcb5d6fb1eb6ff947570fa3eb420709f72` (adds only `58-52-ITEM2-RUN.txt`).
- Command: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_v61_closing_packet.py tests/test_v61_closing_gate.py`
- Run window (UTC): 2026-11-20T12:59:40Z to 2026-11-20T13:03:09Z.
- Exit file: `PYTEST_EXIT=0` (written by the same background command, immediately after the unpiped pytest).
- Final line: `79 passed in 207.77s (0:03:27)`.
- Counts against the pre-registered 79/0/0: PASSED 79, FAILED 0, ERROR 0. Per file: `tests/test_v61_closing_packet.py` 41,
  `tests/test_v61_closing_gate.py` 38 (assumption A1, no parametrization, held).
- Process count `ps -W | grep -i venv | grep -ic "pytho[n]"`: 0 before launch, 0 after.
- Kernel-Power 506/507 over the run window: none (Get-WinEvent: No events were found that match the specified selection
  criteria).
- Task 1 and Task 2 verify one-liners printed `TASK2_OK` (Task 1's measures were taken individually: porcelain `-uall`
  identical to the before-snapshot, name list identical, `git diff` sha256 unchanged, process count 0).

Check at EV58, `58-R2-CHECK.py.txt --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end 3cad65bcb5d6fb1eb6ff947570fa3eb420709f72 --pending-ok`
(exit 0), verbatim:

```
INFO red 52 52-RECORDS-CHECK.py.txt exit 1 last PROBLEMS 2
INFO companion 52 52-METADATA-CHECK.py.txt --base 3c698a02d19c17778fa5a493c7e0d95c22a69932 exit 0 last PROBLEMS 0
INFO companion 52 52-R3-CHECK.py.txt exit 0 last PROBLEMS 0
INFO companion 52 57-NA-CHECK.py.txt --end HEAD exit 0 last PROBLEMS 0
INFO companion 52 56-ROADMAP-LINES.py.txt --check exit 0 last PROBLEMS 0
INFO red 53 53-XF-CHECK.py.txt exit 1 last PROBLEMS 7
INFO companion 53 53-XF-CHECK.py.txt --base 0b2b9d636da6d9a042c8c7daef7568b1caf4c7dd --end 91a02ba001 exit 0 last PROBLEMS 0
INFO companion 53 57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD exit 0 last PROBLEMS 0
INFO red 55 55-GATE-CHECK.py.txt exit 1 last PROBLEMS 1
INFO companion 55 55-GATE-CHECK.py.txt --end 1ec1ad6674 exit 0 last PROBLEMS 0
INFO companion 55 55-EMS-CHECK.py.txt exit 0 last PROBLEMS 0
INFO companion 55 57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD exit 0 last PROBLEMS 0
PENDING 58-52-VERIFICATION-R2.md absent
PENDING 58-53-VERIFICATION-R2.md absent
PENDING 58-55-VERIFICATION-R2.md absent
STATUS 52 absent 53 absent 55 absent
PROBLEMS 0
```

Before the commit the same check with `--end HEAD --pending-ok --from-worktree` also printed no `PROBLEM R7` line and
`PROBLEMS 0`.

## Dirty worktree at run time

Header lines 4-5 of the transcript, verbatim:

```
# worktree_diff_names: 9 CLAUDE.md examples/pilot_request.json generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json generated/wave2d/evaluator-expansion/priority2_remaining_summary.json scripts/Build-Wave2DPriority2RemainingBacklog.ps1 scripts/Protect-HayesVerifyDefaultBranch.ps1 scripts/build_priority2_remaining_backlog.py tests/demo3_run_request_draft.py
# worktree_diff_sha256: d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62
```

The result may depend on the developer's uncommitted bytes. `CLAUDE.md` is read by these tests only as committed
blobs. `tests/demo3_run_request_draft.py` is named by `tests/test_v61_closing_packet.py` and is imported at runtime
through `v6_closing_gate` -> `demo3_run_request_gate` -> `import demo3_run_request_draft as draft_module`, so its
working-tree bytes executed during this run; their effect is not known and is not assumed harmless. None of the nine
paths was staged, edited, stashed or reverted; the name list and the `git diff` sha256 are identical before and after.

## Deviations

- ROADMAP Phase 58 SC2's command lacks `-q -rA -p tests.aa4_suite_netblock`; the D58-01 ruled form was run (same two
  files), as planned.
- The run took 207.77 s, below the earlier 250.60 s and 253.15 s measures; recorded as measured.
