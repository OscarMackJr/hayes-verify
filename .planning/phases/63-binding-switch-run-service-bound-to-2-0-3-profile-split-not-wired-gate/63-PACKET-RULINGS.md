# Phase 63 -- packet rulings (R63-04 further red nodes)

Written and committed alone by the orchestrator, from its own AskUserQuestion, outside any plan (63-04-PLAN.md
§ Dispatch). Each section records one node the 63-04 judge stopped on, with the question, options and the developer's
selection verbatim. Plan 63-06 reads this record.

Context: plan 63-04 Task 3, judge `--stage post`, after C63-4 `9478bbf5ce72a866d1b93a78a540279bc1add1d3`, printed
`STOP_R63_04_FURTHER_PACKET_RED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`.
pcommit run: `2 failed, 72 passed in 276.93s`; the other failed node, `test_the_committed_packet_passes_every_sweep`,
is the one known node already carried under R63-04. Both nodes were PASSED at pbefore and pafter (uncommitted swap).

## P1 -- tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs

**Asked:** 2026-11-23, by the orchestrator's own AskUserQuestion.

**Question as asked (verbatim):** "R63-04 packet node P1: tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs went red after the binding-switch commit C63-4 (9478bbf5ce). It was green before the commit and with the swap still uncommitted. Re-rendering the closed packet 55-REVIEW-PACKET.md from HEAD now cites run_service_entry.py@970ce0fdc8 instead of the pinned @25030a9006 at :28-29 (fails at byte 2006, '2' != '9'). This is the same cause as the one known node (test_the_committed_packet_passes_every_sweep, already ruled carried). The closed packet was not edited. How should this node be handled?"

**Options offered, in order:**

- `Carry red to Ph 64 (Recommended)` -- "Treat it like the known node: leave the closed packet unedited and carry this node red to Phase 64 by name. 63-04 then finishes (packet result record, summary) and 63-06 classifies it as ruled."
- `Record a supersession` -- "Permit a recorded amendment of the closed packet's pinned entry blob (25030a9006 -> 970ce0fdc8), as a separate ruled corrective commit."
- `Stop the phase` -- "Halt execution here for replanning; C63-4 stays committed."

**Option selected (verbatim):** "Carry red to Ph 64 (Recommended)"

**Free-text notes (verbatim):** none
