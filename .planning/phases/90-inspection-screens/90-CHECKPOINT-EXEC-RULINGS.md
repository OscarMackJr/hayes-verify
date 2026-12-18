# Phase 90 — execution checkpoint rulings

Rulings given by the developer during `/gsd-execute-phase 90`. Each entry records the question exactly as it was
asked and the option the developer selected. Nothing in this file was ruled by an agent.

## R90-E1 — 90-01 Task 2 green-run STOP (2026-12-17)

**What stopped.** The 90-01 executor's Task 2 green run returned `1 failed, 41 passed` (exit 1) against the
pre-registered `42 passed`. HEAD was the Task 1 commit `f556885373` and the porcelain count was 266 (= N0). The
orchestrator reproduced the cause. `test_an_oversized_or_malformed_body_is_refused`
(tests/test_demo6_console_server.py, the `no_length` case) builds its POST bytes by hand instead of through
`request_bytes`, so it carries no default Origin. With the rule wired, the request is refused 403
`CONSOLE_ORIGIN_REFUSED` before `_read_form`, and never reaches the expected 400. Disclosure 4 and Pitfall 2 of
90-01-PLAN.md assumed that every POST test goes through `request_bytes`. The uncommitted Task 2 edit is saved at
`C:/temp/v80-p90/90-01-task2-uncommitted.patch`.

**Question asked.** "Plan 90-01 stopped at Task 2. One existing test, test_an_oversized_or_malformed_body_is_refused,
builds its no_length POST by hand without an Origin header. The new same-origin rule refuses it (403 instead of the
expected 400), so the green run is 1 failed, 41 passed instead of 42 passed. How should 90-01 proceed?"

**Options offered.**
- Amend Task 1 (Recommended): add the line "Origin: http://" + HOST to the hand-built no_length bytes as its own
  test commit before the fix. Re-apply the saved Task 2 patch; green must then be exactly 42 passed. Record it as
  ruling R90-E1.
- Fold into Task 2: make the same one-line test edit inside the Task 2 commit and record it as a SUMMARY deviation.
- Stop and replan: leave 90-01 at f556885373 and revise the plan.

**Ruling.** "Amend Task 1 (Recommended)".

**Scope.** This ruling covers only the one-line Origin header added to the `no_length` bytes, committed as its own
test commit before Task 2, and the 42-passed green figure. It does not amend any other pre-registered figure or task
in 90-01 or in any later plan.
