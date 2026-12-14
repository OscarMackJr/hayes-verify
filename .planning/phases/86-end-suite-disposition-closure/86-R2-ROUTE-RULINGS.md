---
phase: 86-end-suite-disposition-closure
review: 86-REVIEW-R2.md (f41f72cc18)
ruled: 2026-12-14
---

# Phase 86 round-2 review route rulings (86-R2-ROUTE-RULINGS.md; named outside the REVIEW* record family)

The developer gave these rulings through AskUserQuestion on 2026-12-14. They answer the route questions about
86-REVIEW-R2.md. Each selection below is copied verbatim. The orchestrator only wrote the questions and the
recommendations; it did not rule on anything.

Before asking, the orchestrator reproduced R2-CR-01 and R2-CR-02. It re-ran the reviewer's probes
`C:/temp/v72-p86/review86r2/r2_end72.py` and `r2_check86.py`, and both outputs were byte-identical to the reviewer's
saved outputs (probes E1/E1b and Q1/Q1c/Q2).

## R86-R2-V01 R2-CR-01 (END72: an all-six pass 2 followed by a partial pass 3 brings back a pass-1 PASSED)

Selection: "Gap plan in Ph 86 (Recommended)"

## R86-R2-V02 R2-CR-02 (CHECK86: a pass-1 record self-declares a red through a scope other than `pass-1`)

Selection: "Gap plan in Ph 86 (Recommended)"

## R86-R2-V03 R2-WR-01, R2-WR-02 and R2-WR-03

Selection: "All three to gap plan (Recommended)"

This sends WR-01 (END72 run-header range and form), WR-02 (END72 self-test does not pin `input_equal=head_equal`) and
WR-03 (CHECK86 `--classify --baseline` is caller-chosen) to the gap plan.

## R86-R2-V04 R2-IN-01, R2-IN-02 and R2-IN-03

Selection: "IN-02 gap, IN-01/03 carry (Recommended)"

This sends IN-02 (the duplicated rename rule in `run_freeze_pass2`; T-86-96's "D5 KILLED" is false as written) to the
gap plan. IN-01 (malformed run-ruling headings silently ignored) and IN-03 (gone79 "function still defined" over-flags,
fails closed) are carried.

## Not ruled

No question was asked about 86-REVIEW.md IN-01..IN-08 in this sitting; they stay open as before. R86-G01 and R86-G02
stand as ruled; R2-CR-01 is a separate defect outside R86-G01's partial-pass-2 limit.
