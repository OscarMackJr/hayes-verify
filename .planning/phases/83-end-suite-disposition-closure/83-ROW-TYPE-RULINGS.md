# Phase 83 row-type rulings

Recorded verbatim from the developer's answers in the Phase 83 row-type sitting (plan 83-09, CLEND-02, D83-06).

## R83-T01 -- OA-SUITE

**Question as asked:** "How should OA-SUITE be typed in the v7.1 disposition table?"

**Options offered, in order:**
- "FIXED by the end suite (Recommended)" -- "Typed FIXED; commit C83-R (49616e7869d009a05ee3975e10cfaa2b1b8895b0); named tests: the 34 CLD5, CLDRV and CLRS tests, each PASSED in 83-WREG-END.txt."
- "ACCEPTED by this ruling" -- "Typed ACCEPTED; the table cites R83-T01 and this selection verbatim."

**Selection (verbatim):** "FIXED by the end suite (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-T02 -- SHARD3-RESHARD

**Question as asked:** "How should SHARD3-RESHARD be typed in the v7.1 disposition table?"

**Options offered, in order:**
- "ACCEPTED citing R80-39 (Recommended)" -- "Typed ACCEPTED; the table cites R80-39 and its selection 'Close (Recommended)' verbatim; the END check accepts a Close selection for this row only, because this ruling names it."
- "FIXED by measurement" -- "Typed FIXED; commit 56115cdeb7; named test tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling, PASSED in 83-WREG-END.txt."

**Selection (verbatim):** "ACCEPTED citing R80-39 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
