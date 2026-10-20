# Phase 42 — round-6 review ruling (R6 warnings)

Recorded 2026-10-20. The selection below was made by the developer at the orchestrator's own
AskUserQuestion. Source report: `42-REVIEW-6.md` (commit 082c0c566e). Before asking, the
orchestrator reproduced R6-WR42-01 (two variants), R6-WR42-02 and R6-WR42-03 over `_CLEAN_STORE`
(`record_mutation_problems` returned 0 problems for each), and confirmed by AST walk that
`src/hayes_verify/run_service_store.py` has no `import` or `from ... import` outside module level.
R6-IN42-01..03 carry no ruling.

## Q1, header "R6 warnings" (verbatim)

**Question:** Round 6 review of 42-08: 0 critical, 3 warnings, 3 info. The store itself is clean,
and I reproduced all three warnings (0 problems each). WR-01 (inside your Q1 class): `class H: import
tempfile` then `H.tempfile._shutil.copyfile(...)` passes, because an import in a class body escapes
the new rules. WR-02: the same class-body trick works for os (`class H: import os as o`, then
`H.o.system(...)`), a gap in the old R3 Q1 os allowlist. WR-03: `getattr(Path(p), 'open')('w')`
passes, because 'open' as a literal getattr key was never asked about; T-42-52 accepts only a
renamed open. The real store has no import anywhere except at module level. How should these be
handled?

**Options offered:** "Close all 3 test-only, then close (Recommended)" / "Close WR-01 only, accept
02/03" / "Accept all 3, close now" / "Close all 3, review again"

**Selection (verbatim):** "Close all 3 test-only, then close (Recommended)"

Meaning of the selected option as offered: One small plan, 42-09. Rule (g): the store may import
only at module level, so any import in a class or function body fails, which closes WR-01 and WR-02
together. Plus 'open' joins the literal getattr exact-name list (WR-03). Each gets a planted example
and an in-memory disarm leg, with no src changes. Phase 42 then closes on the phase files and my own
reproduction, with no seventh review round. The info items are left as recorded.
