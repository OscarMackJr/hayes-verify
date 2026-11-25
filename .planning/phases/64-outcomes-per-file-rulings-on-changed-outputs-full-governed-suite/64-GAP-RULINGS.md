# Phase 64 -- gap-round rulings (64-REVIEW.md)

## G00 -- gap-closure scope (64-REVIEW.md)

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "Phase 64 code review (64-REVIEW.md, 6b882d6e64): 1 critical, 7 warnings. CR64-01 (reproduced): CHECK64 ignores a rulings section whose heading uses a single hyphen or en dash instead of '-- ', so a Stop recorded under it would not halt later writes (D11.stop fails open). No such heading exists in this phase's records, so no outcome is affected, but fixing it means revising CHECK64. Your standing rule (2026-09-17) is to gap-close a Critical before closing a phase. WR64-04 (the ruled N02..N05 rewrites leave the 'masked' test name and assertions contradicting what it tests) and WR64-05 (CLEAN_DIGESTS still holds the old 94826fc0) are also real. How should Phase 64 close?"

**Options offered, in order:**

- `Gap-close CR64-01 first (Recommended)` -- "Pause before verification. Run /gsd-plan-phase 64 --gaps for CR64-01 (CHECK64 refuses any '## ' heading that is not exactly '## <ID> -- ', with a mutant) plus the warnings that need no new ruling (WR64-01/02/03/06/07, IN64-04). Execute it, re-review, then verify and close. WR64-04/05 go to you as their own questions in that gap plan."
- `Gap-close CR64-01 only` -- "Same, but the gap plan covers CR64-01 alone. Every warning is carried to the v6.5 milestone audit as named debt."
- `Verify now, carry all` -- "Run the verifier and close Phase 64 now. CR64-01 and every warning are carried to the milestone audit as named debt. This departs from the gap-close-Criticals rule for this one phase."

**Option selected (verbatim):** "Gap-close CR64-01 first (Recommended)"

**Free-text notes (verbatim):** none
