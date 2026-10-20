# Phase 42 — re-verification ruling (SC3 residual)

Recorded 2026-10-20. The selection below was made by the developer at the orchestrator's own
AskUserQuestion. Source report: `42-VERIFICATION.md` (re-verification, commit 45389ab883,
status gaps_found 3/4). Before asking, the orchestrator reproduced all seven forms independently
over `_CLEAN_STORE` in a scratch directory: each gives `record_mutation_problems == []` (0
problems), while the `os.remove(p)` control gives 3.

## Q1, header "SC3 residual" (verbatim)

**Question:** Phase 42 SC3: the full suite passed (7508/13/1, PROBLEMS 0) and every form your
rulings named is caught. But the re-verification found seven delete/overwrite routes the AST gate
misses, and I reproduced all seven (0 problems each; the os.remove control gives 3). They reach
shutil, rmtree and FileIO through modules the store already imports:
tempfile._shutil.copyfile/.move/.copy2 (direct, from-import, or getattr),
tempfile.TemporaryDirectory._rmtree, and pathlib.io.FileIO / tempfile._io.FileIO opened 'w'. Three
really mutate files in a scratch directory. No ruling or accept row covers them. How should they be
handled?

**Options offered:** "Allowlist, test-only (Recommended)" / "Plant the seven forms only" / "Accept
with a threat row"

**Selection (verbatim):** "Allowlist, test-only (Recommended)"

Meaning of the selected option as offered: Give tempfile and pathlib the same attribute allowlist os
already has (R3 Q1). Any attribute the store takes from them that isn't on the list fails, so the
whole class is closed rather than these seven forms. Each of the seven gets a planted example, and
there are no src changes. Then a focused review of that one plan, and Phase 42 closes on its phase
files. The full suite isn't re-run; I'll ask about that separately if you want it.
