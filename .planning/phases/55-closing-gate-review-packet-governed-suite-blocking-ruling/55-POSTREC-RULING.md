# Phase 55 -- post-REC check failure and the developer's ruling on it

Status: written by the orchestrator. The question was asked through the orchestrator's own AskUserQuestion in
the main session on 2026-11-19, after REC (`658444f155`) and before the closing gate was asked. The selection
below is the developer's, quoted verbatim. It is committed after R (`1ec1ad6674`) because the post-F chain
(`post_freeze_chain_problems`) admits no commit between REC and R.

## What was measured

Plan 55-08 Task 2 step 6, at REC, `./.venv/Scripts/python.exe -m pytest -q tests/test_v62_closing_gate.py
tests/test_v62_closing_packet.py` printed `1 failed, 46 passed in 149.97s` (expected `47 passed`):

```
FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep
>       assert p.suite_state(inputs["record_json"], inputs["mismatch_text"]) == "PENDING"
E       AssertionError: assert 'MEASURED' == 'PENDING'
tests\test_v62_closing_packet.py:1352: AssertionError
```

The test's first assertion (`packet_problems(text, inputs=inputs) == []`, `:1349`) passed. The second post-REC
set printed `59 passed in 51.19s`, and the gate check printed `PROBLEMS 40` (all items NOT_ASKED), both as
pre-registered. Plan 55-08 makes a failing post-REC check a stop for the developer, never fixed by editing a
record, and disclosed at the gate.

## The question, as asked

> Post-REC check failed (55-08 Task 2, step 6), so this is a stop for you.
> tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep fails at :1352: `assert
> p.suite_state(...) == "PENDING"` now reads 'MEASURED'. That is by construction: the test pins the state before
> the run, and REC (658444f155) recorded the run. The test's own first check (packet_problems == []) passes. The
> other 46 v62 tests pass, the shard set reports 59 passed, and the gate check prints PROBLEMS 40 as expected.
> 55-08 forbids tests/ edits and requires no tests/ change since F, so a repair now would break that acceptance.
> How do you want it handled?

Options offered: `Disclose, repair after gate (Recommended)`; `Repair before the gate`; `Stop here`.

## Selection (the developer's, verbatim)

`Disclose, repair after gate (Recommended)` -- "Record the failure as measured, put it to you at the 55-09 gate,
and go on to the gate now. Repair the test in a small gap plan after your ruling, without touching any record."

## Orchestrator's note (rules on nothing)

`post_freeze_chain_problems` flags any commit after R that touches `tests/`. A repair commit therefore shows on
the gate check's chain leg when the check is run over a range that includes it; this is to be disclosed with the
repair. Not yet performed: the repair itself.

## Coverage ruling after verification (the developer's, verbatim)

Asked through the orchestrator's own AskUserQuestion on 2026-11-19, after 55-VERIFICATION.md (`4abea0e122`)
reported human_needed on this item. The question stated that the failure was told to the developer before gate
call 1 but was not one of the 40 gate items and is not in the packet, and that the repair `7475a20f81` was
committed directly with no gap PLAN file, leaving the gate check at HEAD at PROBLEMS 1 (PROBLEMS 0 judged at R).

Options offered: `Covered; close Phase 55`; `Write the gap plan record`; `Not covered; hold`.

Selection: `Covered; close Phase 55` -- "Record that the earlier selection covers both the pre-gate disclosure and
the direct repair commit, then close Phase 55 with the HEAD chain problem disclosed."