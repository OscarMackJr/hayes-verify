# Phase 57 -- developer rulings during execution

Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-19; not relayed through any
subagent. Recorded verbatim. The option marked "(Recommended)" was the orchestrator's recommendation.

## R57E-01 -- disposition of the round-2 review Warnings (57-REVIEW-R2.md, b349be1186)

**Question as asked:** Phase 57 round-2 code review (57-REVIEW-R2.md, b349be1186): 0 Critical, 4 Warning, all reproduced by me. CR57R2-01/02/03: the new self-test cases s28, c16 and c17 test the helpers, not the call sites. Remove the MW call in run_map, the render_guard call plus 'xb' in run_render, or require_performed's problem lines, in memory, and the self-tests stay 29/29 and 17/17 while the overwrite or false PROBLEMS 0 returns. The real code at HEAD refuses all three correctly. CR57R2-04: no committed gate calls --require-performed yet (57-VALIDATION.md:50, 57-06-PLAN.md:177 still name the default mode). How should these four Warnings be handled before Phase 57 closes?

**Options offered, in order:**
- `Gap-close all four (Recommended)` -- "One more additive gap plan, 57-09. It adds call-site self-test cases for R2-01..03, and records --require-performed as the SC3 gate in a new Phase 57 record (57-VALIDATION.md is updated at validate-phase). Then a round-3 review of just that diff. Costs about one more plan and review round."
- `Gap-close R2-01..03; R2-04 at verification` -- "57-09 adds only the call-site self-test cases. CR57R2-04 is handled by running --require-performed in the phase verification and naming it in 57-VERIFICATION.md, without a separate record."
- `Carry all four as disclosed debt` -- "No more code changes. The four Warnings are listed open in 57-VERIFICATION.md and carried to the v6.3 milestone audit. I still run --require-performed at verification, as a measurement only."

**Option selected (verbatim):** "Gap-close all four (Recommended)"

**Free-text notes:** none.

**Scope of the ruling:** CR57R2-01..04 only. CR57R2-05..12 (Info) and CR57-08..16 (Info) are not covered by it.

## R57E-02 -- disposition of the round-3 review Warning (57-REVIEW-R3.md, 9a77bf7def)

**Question as asked:** Phase 57 round-3 review (57-REVIEW-R3.md, 9a77bf7def): 0 Critical, 1 Warning, reproduced by me. CR57R3-01: self-test cases c19/c20 never use a world where the default checkpoint check itself reports a problem, so a mutant of --require-performed that prints PROBLEMS {len(rp)} instead of {n0 + len(rp)} survives at SELF-TEST 20/20 and exits 0 while a default PROBLEM line is printed above it. The real code at HEAD is correct (PROBLEMS 1, exit 1 in that world). The fix is one more leg in c19/c20 (the existing c12 'pair' world). Your ruling R57E-01 covered only CR57R2-01..04. How should CR57R3-01 be handled?

**Options offered, in order:**
- `Gap-close it, no further review (Recommended)` -- "One small additive plan, 57-10: add the pair-world leg to c19/c20 (SELF-TEST stays 20/20, the mutant goes red). I verify its RED and the unchanged outputs myself; no round-4 review, so the review loop stops here."
- `Gap-close it, then a round-4 review` -- "Same plan 57-10, followed by another review round of just that diff. Most thorough, and it may surface yet another test-wiring Warning."
- `Carry it as disclosed debt` -- "No more code changes. CR57R3-01 is listed open in 57-VERIFICATION.md and carried to the v6.3 milestone audit; the real gate code is correct today."

**Option selected (verbatim):** "Gap-close it, no further review (Recommended)"

**Free-text notes:** none.

**Scope of the ruling:** CR57R3-01 only. CR57R3-02..05 (Info) are not covered by it.
