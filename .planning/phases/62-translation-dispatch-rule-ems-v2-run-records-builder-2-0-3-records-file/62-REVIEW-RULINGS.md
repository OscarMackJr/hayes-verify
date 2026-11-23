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

## R62E-02 -- disposition of the round-2 review Warnings

Asked the same way (orchestrator's own AskUserQuestion, no subagent relayed), 2026-11-23, after 62-REVIEW-R2.md was
committed (e256f4d688).

**Question as asked:** Round-2 review of gap plan 62-07 (62-REVIEW-R2.md, e256f4d688): WR-01, WR-03 and WR-04 are closed. WR-02 (the 'only write_staged touches the filesystem' gate) is only partly closed. It is a denylist of names, and four in-memory plants still pass every gate: a decorator on write_staged, an aliased load_inputs called from translate, Path.home().expanduser() inside write_staged, and is_file/lstat/readlink. That gives three new Warnings, CR62R2-WR-01..03. The list is also too broad, so it refuses a harmless str.replace (Info). It is the same pattern as Phase 50, where a denylist leaked six escape families in six rounds. The builder's runtime behaviour is correct, with 0 Critical. How should these be handled before verification?

**Options offered, in order:**
- "Allowlist gap plan 62-08 (Recommended)" -- Gap plan 62-08 replaces the name denylist with an allowlist: outside write_staged's body, only explicitly allowed attribute/name references pass. Decorators and defaults count as outside, aliases are resolved, and write_staged gets its own small allowlist. Re-review once, then verify. The R2 Info findings are carried.
- "Patch the denylist" -- Gap plan 62-08 adds the missing names, resolves aliases, excludes decorators and defaults from the writer region, and closes the home/expanduser exemption. Smaller change, but the same leak-prone shape.
- "Carry, verify now" -- Record CR62R2-WR-01..03 and the Info findings as carried debt for Phase 63/64. WR-02 is noted as partly closed. Proceed to verification and close Phase 62.

**Option selected (verbatim):** "Allowlist gap plan 62-08 (Recommended)"

**Free-text notes (verbatim):** none

The ruling covers CR62R2-WR-01..03 (fixed in 62-08 by an allowlist) and CR62R2-IN-01..04 (carried). Nothing else.

## R62E-03 -- disposition of the round-3 review findings

Asked the same way (orchestrator's own AskUserQuestion, no subagent relayed), 2026-11-23, after 62-REVIEW-R3.md was
committed (bf09e491ed).

**Question as asked:** Round-3 review of gap plan 62-08 (62-REVIEW-R3.md, bf09e491ed) closed the round-2 escapes by name, but found three new Warnings and 0 Critical. CR62R3-WR-01: `match`/`case C(attr=p)` class patterns read attributes from strings the gate never sees, so contrived code using only allowlisted names can reach Path.home, write_bytes and os.environ/system. CR62R3-WR-02: write_staged can export a writer-only capability via `global` or attribute assignment. CR62R3-WR-03: the forbidden-name disjointness test omits write_bytes/replace/load_inputs, so it is weaker than it reads. The builder itself has none of these constructs; they are escapes a future edit could use. Your R62E-02 said 're-review once, then verify', but these new findings were not covered by it. How should they be handled?

**Options offered, in order:**
- "Carry R3, verify now (Recommended)" -- Hold to the one-re-review limit: carry CR62R3-WR-01..03 and IN-01 as debt to Phase 63 (with the suggested fix, a node-type allowlist that refuses match/global/attribute assignment), and proceed to verification and closing Phase 62. Each round so far has found a new escape class.
- "Gap plan 62-09, node allowlist" -- One more gap plan: the scope gate also allowlists AST node types (refusing Match, Global/Nonlocal and attribute stores other than self.problems) and pins the nine writer-only names in the disjointness test. Then one more review round before verifying.
- "Stop the phase" -- Leave Phase 62 open and stopped here; decide later.

**Option selected (verbatim):** "Carry R3, verify now (Recommended)"

**Free-text notes (verbatim):** none

The ruling covers CR62R3-WR-01..03 and CR62R3-IN-01 (carried to Phase 63 as debt). Nothing else.

## Carried debt (for Phase 63)

- CR62-IN-01..07 (R62E-01), CR62R2-IN-01..04 (R62E-02), CR62R3-WR-01..03 and CR62R3-IN-01 (R62E-03).
