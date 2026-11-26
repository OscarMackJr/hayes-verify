# Phase 65 -- Plan-time rulings (R65-01..03)

**Date:** 2026-11-26
**Source:** the developer's selections in the main session's own `AskUserQuestion` during `/gsd-plan-phase 65`,
after `65-RESEARCH.md` raised OQ1, OQ3 and OQ5. Options marked "(Recommended)" were the orchestrator's
recommendation. No free-text notes were given. Questions and selected options are verbatim.

## R65-01 (OQ1) -- crash-matrix outcomes under D65-02

**Question:** "Rehearsing D65-02 in memory (the FINISH_SEAL NOT_BOUND stop on both arms) turns 35 existing nodes red,
all of them in tests/test_run_service_crash_matrix.py: rows 46, 47, 101 and 102, plus 17 meta-tests that enumerate
those rows. Those rows finish a BLOCKED SVC_APPLICABILITY_NOT_BOUND record while still supplying the unbound
TEST_ONLY_SEAM records, so the stop refuses them with exit 34 where the matrix expects exit 30. That conflicts with
DDEBT-01/SC3 ('no existing outcome changes beyond what the test names'). How should Phase 65 resolve it?"

**Selected:** "A: edit the 4 rows (Recommended)" -- "Keep D65-02 as ruled. The finishing invocation of rows
46/47/101/102 supplies the bound set, while the invocation that builds the BLOCKED record keeps the seam set.
crash_matrix.py joins the Phase 65 seam, and the plan names all 35 nodes."

**Not ruled:** options B (exempt stored NOT_BOUND) and C (carry 35 reds) were not selected. Any node beyond the 35
that changes outcome is not covered by this ruling and goes back to the developer per test.

## R65-02 (OQ3) -- "the DEMO-1A/1B chain"

**Selected:** "Adopt as proposed (Recommended)" -- "Never-edited = the 45 pinned files + demo1a/demo1b docs and
schemas + the demo1a_*/demo1b_* modules + .gitignore + the v4.1 consumption record and audit marker + CLAUDE.md."
The proposal is `65-RESEARCH.md` § 4 (the 45 files byte-pinned by `tests/test_run_service_pins.py`, `docs/demo1a/**`,
`docs/demo1b/**`, `schemas/demo1a_*`, `schemas/demo1b_*`).

## R65-03 (OQ5) -- CLAUDE.md

**Selected:** "Refuse any plan listing it (Recommended)" -- "The rule names 'the first 8091 bytes of the CLAUDE.md
the developer swaps in (sha256 0555b210…)', the check refuses any v6.6 plan that lists CLAUDE.md, and no bytes are
asserted against HEAD."

## Not asked (orchestrator defaults, marked as agent picks)

- OQ2: D65-05's `.planning/v6.6-DISPATCH-CHECK.py` name stands. If `tests/test_lint_line_length_regression.py`
  goes red after its commit, the developer is asked before any rename. [agent pick, per research]
- OQ4: D65-07 governs; SC1's "all 14 requirements" reads as the Phase 65 seam plus the never-edited set, with 66-69
  listed as "to be appended by ruling". [agent pick, per research]
- OQ6: the `str`-subclass residual is not folded in; it is surfaced as possible new debt after Phase 65. [agent pick]
- OQ7: the Phase 65 plans are checked by hand at plan time; the scripted check runs as the first act of 65-01.
  [agent pick]
