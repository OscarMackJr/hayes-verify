# Phase 58 -- developer rulings during execution

Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-20, not relayed through any subagent.
Recorded verbatim. The option marked "(Recommended)" was the orchestrator's recommendation. Append-only.

## R58E-01 -- Phase 52 SC4 scope diff (plan 58-03)

Arose from the read-only gsd-verifier's draft of `58-52-VERIFICATION-R2.md` (one FINDING, SC4 UNCERTAIN), reproduced by
the orchestrator at b4f4a9f116325df9218e535757c3fd1f8a0aae80 before asking: `git diff --quiet
3c698a02d19c17778fa5a493c7e0d95c22a69932 HEAD -- src schemas tests scripts pyproject.toml .gitignore` exits 1 (13
paths); the same at 994578fbfe40ddd9c9d671077957f51be61c4ecd exits 0; `git log 3c698a02d1..994578fbfe` over those
paths prints nothing.

**Question as asked:** Phase 58 / plan 58-03, Phase 52 SC4. SC4 ends with `git diff --quiet <phase-start 3c698a02d1> HEAD -- src schemas tests scripts pyproject.toml .gitignore` exits 0. Measured now: exit 1 at HEAD (b4f4a9f116): 13 paths differ, all from 22 later Phase 53-55 commits (first fix(53-02), last test(55-08)). Exit 0 at the Phase 52 complete commit 994578fbfe; no commit between 3c698a02d1 and 994578fbfe touches those paths. The Phase 48 line, line-count and record parts of SC4 hold at HEAD. Phase 53's analogue was ruled 'Judged at its phase end' (C4); no ruling covers Phase 52's. How is Phase 52 SC4's scope diff read in the 52 -R2?

**Options offered, in order:**
- `Judged at Phase 52's end (Recommended)` -- "SC4's 'HEAD' is read as Phase 52's end, 994578fbfe, where the command exits 0. SC4 is VERIFIED, and the 52 -R2 reads passed, 4/4, findings 0. It states the HEAD measurement (exit 1, 13 paths, later phases) and cites this ruling. The ruling is recorded verbatim in 58-RULINGS-EXECUTE.md and committed alone before the -R2."
- `Keep it a finding` -- "The 52 -R2 is committed as the verifier drafted it: human_needed, 3/4, SC4 UNCERTAIN, one FINDING, both human items closed. The SC4 reading is carried to the milestone audit for you."

**Option selected (verbatim):** "Judged at Phase 52's end (Recommended)"

**Free-text notes:** none.

**Scope:** R58E-01 covers Phase 52 SC4's scope-diff clause only. It does not touch the human items 52-1 and 52-2, or
any Phase 53 or 55 criterion.

## R58E-02 -- the 58-R2-CHECK code review (58-REVIEW.md)

Arose from `58-REVIEW.md` (committed alone at ded49ab1fa7940ca8f4998fed9bf269d0e83dfd8); CR58-01 reproduced by the
orchestrator before asking (the reviewer's case A: `check()` returns `[]`). CR58-01 is gap-closed under the developer's
standing rule (a Critical is always gap-closed before a phase closes); the question asked only about the Warnings.

**Question as asked:** Phase 58 code review of 58-R2-CHECK.py.txt (58-REVIEW.md, ded49ab1fa). All three committed -R2 files comply: 0 cite lines inside the disclosures section, and every token line of each original carried. Under your standing rule, the Critical CR58-01 is gap-closed: R5 counts cite lines inside the section, so moving the pinned cite lines there escapes the section scoping; I reproduced it. The Warnings: WR58-01, R5 counts tokens but never checks that the original lines were carried; WR58-02, four R6 status clauses (k==n, findings==0, the human_verification key, refusing human_needed when all conditions hold) are driven by no mutant; WR58-03, seven sub-legs (the R7 basetemp scan, the R7 needle loop, R3 end-is-HEAD, the R8 55-directory name-status, R4 q-uniqueness, R7 nonzero exit with an all-passed final, the R2 sha256 pin) can be deleted with 29/29 still printed. The fix is additive: new gap plan 58-07, new legs and mutants, the pinned self-test total rises, and the three -R2 files are re-checked unchanged. Which Warnings are gap-closed with CR58-01?

**Options offered, in order:**
- `Gap-close all three (Recommended)` -- "One gap plan 58-07 closes CR58-01 and WR58-01..03 additively: refuse cite lines in the section and count only `> ` lines, require each original token line as `> `+line, and add a mutant for every undriven clause. The new self-test total is pinned in the plan. The -R2 files are re-checked, not rewritten. The gate is re-run. No further review round."
- `Critical only` -- "58-07 closes CR58-01 alone. WR58-01..03 are carried to the milestone audit as open Warnings."

**Option selected (verbatim):** "Gap-close all three (Recommended)"

**Free-text notes:** none.

**Scope:** R58E-02 covers WR58-01, WR58-02 and WR58-03 (with CR58-01 under the standing rule), by one gap plan 58-07,
with no further review round. It does not cover the Info findings IN58-01..05, which stay open as information.
