# Phase 42 — round-5 review ruling (R5 os forms)

Recorded 2026-10-19. The selection below was made by the developer at the orchestrator's own
AskUserQuestion. Source report: `42-REVIEW-5.md` (commit ff3c6ec12a). Before asking, the
orchestrator reproduced `getattr(tempfile, '_os').system('del ' + path)` and
`globals()['os'].system('del ' + path)` returning `[]` from `record_mutation_problems`. R5-WR42-03
(rule (c) refusals with no planted example) is implementation of rulings already given (R4 Q1/Q2),
so it was not asked as a new decision; the question states that it will be done. R5-IN42-01..03
carry no ruling.

## Q1, header "R5 os forms" (verbatim)

**Question:** Round 5 (0 critical, 3 warnings): the store is clean, but `getattr(tempfile,
'_os').system(...)` and `globals()['os'].system(...)` both return [] (I reproduced both). The
reviewer also found that a store written with `import os.path` instead of `import os` escapes the os
allowlist. Separately, two of rule (c)'s refusals have no planted example, which I'll add either way
since you already ruled those. How should the os findings be handled?

**Options offered:** "Close them, test-only (Recommended)" / "Reword the rows only" / "Add them to the
T-42-52 accept"

**Selection (verbatim):** "Close them, test-only (Recommended)"

Meaning of the selected option as offered: Rule (b) also fails a literal lookup key of `os` or `_os`
(getattr second argument or namespace subscript), and the os allowlist treats `import os.path` as
binding `os`. Each gets a planted example and the restated T-42-49 matches. One small plan; after
that, the six-shard suite.
