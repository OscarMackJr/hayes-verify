# Phase 28 -- Red-Observations Ledger

Append-only. Each section is a record of measurements taken by an executor agent at the point it
was taken; nothing here is edited after the fact.

## 28-06 Task 1 -- the gate is reached and not performed

**Pytest process check (H5).** `ps -W | grep -ic "py[t]est"` printed `0` before the first
background run. (Note for future ledger entries: on this host `ps -W` does not display the
`python.exe` process's arguments, so a `pytest`-substring grep against it is a weak signal; a
`Scripts`-substring grep against the same `ps -W` output was used between runs as the stronger
completion check, alongside waiting for each background command's own completion notification.)

**Eight background test-file runs, one at a time, each logged to the session scratchpad, final
summary line recorded verbatim:**

1. `tests/test_demo1a_w1_gate_record.py` -> `15 passed in 0.26s`
2. `tests/test_demo1a_phase28_governance.py` -> `37 passed in 87.29s (0:01:27)`
3. `tests/test_demo1a_w1_diagnosis.py` -> `9 passed in 153.31s (0:02:33)`
4. `tests/test_demo1a_profile_records.py` -> `18 passed in 27.38s`
5. `tests/test_demo1a_phase_governance.py` -> `8 passed in 0.45s`
6. `tests/test_demo1a_profile_ancestry.py` -> `25 passed in 293.29s (0:04:53)` (expected count per
   orchestrator fact: after `a4fca61c79` (DI-28-03-01, developer-ruled "Test-only Phase 28 set" on
   2026-09-27) admitted `tests/test_demo1a_profile_ancestry.py` to T-23-52, the expected ancestry
   result is `25 passed`; this run reproduces it exactly)
7. `tests/test_demo1a_profile_boundaries.py` -> `23 passed in 2.53s`
8. `tests/test_lint_line_length_regression.py` -> `8 passed in 1.91s`

All eight files: 0 failed. The full suite is not run here; it is the orchestrator's own
phase-gate step (backgrounded, 1-8 h, read from its log's final summary line, never a piped exit
code).

**Unruled-state command (Task 1 `<verify>`), output recorded verbatim:**

```
(['RULING_SECTION_NOT_YET_RULED: 1', 'RULING_SECTION_NOT_YET_RULED: 2'], [('CRITERION', None), ('TRANSPORT', None)], [None, None])
EXIT=0
```

**Tracking order (T-28-44), without the forbidden merge verb:**

- `T=$(git log -1 --format=%H -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md)`
  -> `59b8e0913de764a1edefb9d2c8671c0d15903a49`
- `K=$(git log -1 --format=%H -- .planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-PACKET.md)`
  -> `14cb7155a4876c8a7b1c0278ee0959a9902d95bd` (the 28-05 packet commit)
- `git rev-list --count "$K..$T"` -> `0`

No tracking write (`.planning/STATE.md`, `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md`) has
landed since the packet commit `K`. The two non-tracking commits made after `K` --
`a4fca61c79` (`tests/test_demo1a_profile_ancestry.py` only, DI-28-03-01, developer-ruled
2026-09-27) and `10134215d4` (`deferred-items.md` only) -- touch none of the three tracking files,
consistent with `T` predating `K`.

**Prediction diff (unchanged since the prediction commit):**

```
git diff --quiet bb3c009e3a385d1e6a369ffb99964934f5a84704 HEAD -- docs/demo1b/DEMO_1B_W1_PREDICTION.json docs/demo1b/DEMO_1B_W1_PREDICTION.md; echo EXIT=$?
EXIT=0
```

**Item list, in order:** TRANSPORT, CRITERION.

**Conclusion.** The gate is reached and not performed: `28-CHECKPOINT-W1-GATE.md` carries both
items `NOT YET ASKED` / `NOT YET RULED` over the committed skeleton; no tracking write has landed
since the packet commit; the pre-registered prediction is byte-unchanged since its own commit.
Task 2 is a `checkpoint:human-verify gate="blocking"`; this executor does nothing there but
confirm this ledger's commit exists and return.
