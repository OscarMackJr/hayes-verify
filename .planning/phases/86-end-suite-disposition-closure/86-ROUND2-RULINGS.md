---
phase: 86-end-suite-disposition-closure
ruled: 2026-12-15
---

# Phase 86 round-2 planning rulings (86-ROUND2-RULINGS.md; named outside the REVIEW* record family)

The developer gave this ruling through AskUserQuestion on 2026-12-15, before round 2 was planned. The selection is
copied verbatim. The orchestrator wrote only the question and the options, and it did not rule.

## R86-P2-01 Where the carried round-1 review findings appear in v7.2-DISPOSITION.md

Question as asked: "About 25 round-1 review findings are carried rather than fixed (86-REVIEW IN-01..08 and WR-05,
R2-IN-01/03, R3-IN-01/02/03/05, R4-IN-03/04, R5-IN-02..04, R6-WR-01, R6-IN-01/02, plus mutant R7). The rule you just
adopted says they are 'disclosed and carried into the disposition table'. END72 has the table's id set frozen at ROWS
62 plus EXTRA 6, and it checks each section's ids exactly. How should they appear in v7.2-DISPOSITION.md?"

Options offered:
- "Notes section (Recommended)": "An uncounted § E 'Carried review findings' lists each id with its review file and
  route ruling. ROWS 62 and EXTRA 6 are unchanged and END72 stays frozen. This is the same shape as D86-03's
  notes-not-rows."
- "New counted rows"
- "Run record only"

Selection: "Notes section (Recommended)"

Effect: v7.2-DISPOSITION.md gets an uncounted § E "Carried review findings". It lists every round-1 review finding
that is carried or disclosed rather than fixed, each with its review file and the route ruling that carried it.
`ROWS 62`, `EXTRA 6` and END72 (sha256 `ce4cfd065d873ed77258444ef5d5348815188665aac975b63752df3143da8e0e`) are
unchanged.

Not ruled: whether END72 `--check` accepts a § E section as it stands. If round-2 planning measures that it does not,
the measurement goes back to the developer as a question. It is not resolved by editing END72.
