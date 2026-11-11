---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 26
subsystem: closing-gate
tags: [gap-closure, fig-source, tdd, short-blob-id]
requires: [51-25]
provides: [suite and EMS FIG sources cite short blob ids, RED test, in-memory disarm leg]
affects: [51-28, 51-29, 51-10]
key-files:
  created: []
  modified:
    - tests/v61_closing_packet.py
    - tests/test_v61_closing_packet.py
    - tests/suite_estimates.json
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
requirements-completed: []
duration: about 17 min (executor)
completed: 2026-11-11
---

# Phase 51 Plan 26: FIG sources cite short blob ids (R51-94, G1) Summary

The suite (`_measured_figs`) and EMS (`_ems_figs`) FIG lines now cite `<path>@<10-char blob id>`
through `_fig_source`, gated by `FIG_SOURCE_SHORT_ARMED`, so they match `fig_source_problems` and
every other citation in the packet; no checker changed.

Authorization: R51-94 (gap fix for the EMS FIG blob id) and R51-99 (F1, "Both renderers + both
values"). First command: `F1 RULING True`.

- RED: `1 failed in 2.01s`; 49 items (48 MEASURED citing bfeae462a476b69531b16076cfbabf64623de4a2,
  1 EMS citing c3dd0dbaaa9d61599c9ce73db1384c8880e5d7a3), no import or collection error. The count
  equals the planner's prediction and G1.
- Forced failures before the authorized change: `2 failed, 38 passed in 159.58s (0:02:39)`, at
  `tests\test_v61_closing_packet.py:314` and `:451`; under R51-99 only lines 312 and 450 changed to
  `packet46.short(...)`.
- Final lines: verify `5 passed in 16.29s` (after the commit `5 passed in 16.19s`); packet file
  `41 passed in 166.90s (0:02:46)`; gate file `38 passed in 16.91s`; line-length regression plus the
  estimates node `9 passed in 2.62s`; consumption-record sweep
  (`test_no_test_writes_the_real_consumption_record`) `1 passed in 21.85s`; ruff on the two files
  `All checks passed!`.
- Proofs (`-B`): items check `PROBLEMS 0` in all three modes; 51-20 and 51-22 `REHEARSAL OK`; 51-21
  `REHEARSAL FAIL` with output byte-identical to P0 (see Deviations).
- Packet unchanged: sha256 d46766034996d356b389a78c02a4e676c5d56d15b476eeff15cc08cb851216ae; render
  equals file; `write_packet()` not run.
- Commit: b12d8f7a1ea695eb242bd5b43097eb4af38d27fa `fix(51-26): suite and EMS FIG sources cite short
  blob ids; RED, disarm leg and the two authorized expected values (R51-94, G1)`; numstat 85/0
  (ledger), 2/2 (estimates), 82/2 (test file), 13/2 (module); removed lines are exactly old lines
  312 and 450 of the test file and the two old `source = ...` lines of the module.
- Estimate row: `{"path": "tests/test_v61_closing_packet.py", "seconds": 166.90, "summary_line": "41 passed in 166.90s"}`.
- Tests added: `test_rendered_suite_and_ems_figures_trace_to_their_sources`,
  `test_fig_source_short_ids_is_load_bearing` (in-memory disarm: exactly 49 full-id problems;
  undone: `[]`).
- Porcelain 268; `git diff --quiet P0 HEAD -- src scripts schemas tests/v61_closing_gate.py` exit 0.

## Deviations

1. Two non-test helpers, `_ems_records()` and `_serve(monkeypatch, served)`, were appended with the
   two tests; no existing line moved and no line was removed beyond the two authorized ones.
2. One non-ASCII character in the ledger section was replaced before the commit; the ledger stays
   ASCII.
3. **51-21 rehearsal fails at P0 and after, identically.** `51-21-REHEARSAL.py.txt` prints
   `REHEARSAL FAIL` (exit 1) because its GROWN leg appends a synthetic `### R51-97, header
   "rehearsal one"` to the real rulings file in memory, and the real `### R51-97, header "M19-34
   call"` (committed at a7a53eb4dd, the orchestrator's R51-96..98 append) now opens a second block:
   it prints `coarse 3` where the script expects `coarse 2`. Every test line inside it passes; 51-22's
   rehearsal uses R51-997/R51-998 and passes. Reproduced by the orchestrator (exit 1). The script is
   outside 51-26's permitted paths and was not edited. No test and no later gap plan runs it
   (grep over `tests/` and 51-27..51-30). Carried to the 51-29 review as a finding for the developer
   to dispose; the plan's acceptance "REHEARSAL OK, as at P0" is not met for 51-21, and P0 did not
   meet it either.

Ruling citations: later text cites R51-100..R51-104 by their own ids, never R51-99 for F2-F5;
`51-RULINGS-EXECUTE.md` is never rewritten.

## Next

51-27 (M19-34 evidence and the blocking defect/stall checkpoint, R51-95, R51-97).
