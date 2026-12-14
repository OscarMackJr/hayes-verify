---
phase: 86-end-suite-disposition-closure
review: 86-REVIEW-R4.md (b0f7cb095e)
ruled: 2026-12-14
---

# Phase 86 round-4 review route rulings (86-R4-ROUTE-RULINGS.md; named outside the REVIEW* record family)

The developer gave these rulings through AskUserQuestion on 2026-12-14. They answer the route questions about
86-REVIEW-R4.md. Each selection below is copied verbatim. The orchestrator wrote only the questions and the
recommendations, and it did not rule on anything.

Before asking, the orchestrator reproduced R4-WR-01 and R4-WR-02 by re-running the reviewer's probe
`C:/temp/v72-p86/review86r4/r4_check86.py` to `C:/temp/v72-p86/orch-r4-check86.out`. The output equalled the
reviewer's saved output once runs of four or more digits were normalized. It shows mutants M1 and M2 at
`SELF-TEST 131/137` with `FAIL(non-T) []`, and T2a/T2b (`--classify` proceeds, `rc 1`, with six off-pin sources) and
T3 (`FREEZE_OK`, `pinprobs 6`).

## R86-R4-V01 R4-WR-01 (CHECK86: the default-path SOURCE_PINS enforcement is pinned by no committed case)

Selection: "Gap plan (Recommended)"

Recommendation as offered: "New gap plan 86-14 adds self-test cases that run the default path (pins=None) with
tampered sources and want P86.pin lines. Disarms M1/M2 must be KILLED."

## R86-R4-V02 R4-WR-02 (CHECK86: T-86-153 marked mitigate for a chosen limit; --classify skips the derivation pins)

Selection: "Gap plan: enforce (Recommended)"

Recommendation as offered: "The same gap plan runs derive_pin_problems in --freeze --pass 2 and in --classify, both
refusing when a source is off its pin. This closes the gap, so the mitigate row becomes true."

## R86-R4-V03 R4-IN-01, R4-IN-02, R4-IN-03 and R4-IN-04

Selection: "IN-01/02 to gap, carry rest (Recommended)"

Recommendation as offered: "IN-01 (pin-value cases) and IN-02 (correct the header text) go into the same gap plan as
WR-01, which touches that code. IN-03 and IN-04 are carried."

## R86-R4-V04 86-13 agent pick A1 (enforced pins lock the six derivation sources)

Selection: "Intended, disclose (Recommended)"

Recommendation as offered: "Fail-closed is the point. A plan that edits a pinned source must re-pin CHECK86 in the same
plan, and the disposition record says so."

## Not ruled

The reviewer also raised the 86-13 agent picks A1 sub-id (reusing `P86.pin`, the same subject as R4-IN-04, carried),
A1 new pin (79-PREREG.json), A2 (`baseline_refusal` alone is no longer a complete binding) and A4 (CDEND-03 added to
the contributed requirements). No question was asked about them; they stay agent picks, open. R3-IN-01/02/03/05,
86-REVIEW.md IN-01..IN-08 and 86-REVIEW-R2.md R2-IN-01/R2-IN-03 stay carried. R86-G01, R86-G02 and R86-R2-G01 stand.
