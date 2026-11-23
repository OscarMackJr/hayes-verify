# Phase 62 -- code review rulings

Written by the orchestrator. It rules on nothing; it records the developer's answer verbatim. Asked through the
orchestrator's own AskUserQuestion in the main session (no subagent relayed), 2026-11-23, after 62-REVIEW.md was
committed (49dd999a1d).

## R62E-01 -- disposition of the review Warnings

**Question as asked:** The Phase 62 code review (62-REVIEW.md, committed 49dd999a1d) found 0 Critical, 4 Warning and 7 Info. The four Warnings: WR-01, two 'load-bearing' legs in tests/test_ems_v2_run_records.py only assert that a mutated copy differs from the original, which is always true (confirmed). WR-02, the SC4 claim 'only write_staged touches the filesystem' has no gate behind it. WR-03, write_staged writes in place, so a failed write could leave a truncated staged file (confirmed). WR-04, after R62-02 nothing stops another src module, including a run_service_* one, from importing the builder. The fixes stay inside the new ems_v2_ files, and the staged 2.0.3 bytes would not change. How should the Warnings be handled before Phase 62 is verified and closed?

**Options offered, in order:**
- "Gap plan for 4 Warnings (Recommended)" -- Add gap plan 62-07 fixing WR-01..04 in the builder and its two new test files, with one shard row if a new test file is needed. Re-review the fixes, then verify. The Info findings are carried as debt.
- "Fix Warnings + Info" -- Gap plan 62-07 covers WR-01..04 and all seven Info findings (IN-01..07: untested refusal branches, subset/order docstring, commit/path binding, hygiene gaps). Larger plan, then re-review.
- "Carry all, verify now" -- Record every finding as carried debt (for Phase 63 or 64) and proceed straight to verification and closing Phase 62.

**Option selected (verbatim):** "Gap plan for 4 Warnings (Recommended)"

**Free-text notes (verbatim):** none

The ruling covers CR62-WR-01..04 (fixed in 62-07) and CR62-IN-01..07 (carried as debt). Nothing else.
