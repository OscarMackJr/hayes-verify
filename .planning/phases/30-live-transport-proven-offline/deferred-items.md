# Phase 30 -- Deferred Items and Rulings

## DI-30-R2-01: a raising finish clock after every GET (review fix round 2)

Fix round 2 (`fdbcd303a6`, R2-WR-01) made a raising finish `clock()` write a package whose
`finished_at_utc` is the start instant, with a limitation disclosing the substitution. That
departs from round 1's rule never to substitute a time: a malformed but non-raising finish instant
still means `EXIT_RUN_CLOCK_REFUSED` with no package.

**Developer rulings, verbatim selections.** Both were asked through the orchestrator's own
AskUserQuestion in the main session on 2026-09-29.
- "No package, exit 14 (Recommended)": when the finish clock raises, the live run returns exit 14
  and writes no package. It never records a time that was not measured. The retained raw responses
  remain on disk. This is consistent with `EXIT_RUN_CLOCK_REFUSED`.
- "Yes, add follow-up (Recommended)": correct the run-status test's docstring, which overstates its
  coverage, and add an isolated test of a tally failure after a successful evaluation. Additive only.

**Applied by:** fix round 3 (see 30-REVIEW-FIX-3.md). The first ruling authorises changing the
assertion in `test_a_raising_finish_clock_is_a_governed_stop_after_every_get`, a test added in
round 2, from "package written" to "no package, exit 14".
