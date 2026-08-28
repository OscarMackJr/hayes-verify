---
phase: 01-github-app-launcher
plan: 01
subsystem: testing
tags: [ast, static-analysis, pytest, ruff, import-closure, structural-purity]

# Dependency graph
requires: []
provides:
  - "Eight purity fixture modules under tests/fixtures/aa4_purity/ (seven violators, one clean control)"
  - "Recursive AST import-closure analyser (import_closure, assert_pure) in tests/test_aa4_launcher_purity.py"
  - "_require_in_repo repo-root origin guard defeating the foreign-worktree .pth hazard"
  - "Two-directional non-vacuity proof (9 tests) pinning the checker before any launcher exists"
affects: [01-05-launcher-purity-assertions]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "AST-walk import-closure analyser scoped to first-party recursion + stdlib allowlist boundary (never full transitive closure)"
    - "assert_pure aggregates all findings into one list before a single AssertionError, so match= can discriminate branch"
    - "Fixtures read by ast.parse(path), never imported — tests/fixtures/aa4_purity/ has no __init__.py"

key-files:
  created:
    - tests/fixtures/aa4_purity/clean_control.py
    - tests/fixtures/aa4_purity/violator_toplevel_network.py
    - tests/fixtures/aa4_purity/violator_function_local_subprocess.py
    - tests/fixtures/aa4_purity/violator_transitive_first_party.py
    - tests/fixtures/aa4_purity/violator_aliased_from_import.py
    - tests/fixtures/aa4_purity/violator_dynamic_import.py
    - tests/fixtures/aa4_purity/violator_logging.py
    - tests/fixtures/aa4_purity/violator_file_write.py
    - tests/test_aa4_launcher_purity.py
  modified: []

key-decisions:
  - "Fixture module comment placement: `from __future__ import annotations`, blank line, then a `#` comment naming the mechanism, then the import block with no blank line in between — the only ordering ruff 0.16.3's I001 accepts without also demanding the comment be reordered"
  - "Test-file docstring (not comment) carries the three required disclosures (scoping, D-19 divergence, REPO_ROOT origin guard) so ast.get_docstring() can be asserted on structurally"

requirements-completed: [LAUNCH-05]

# Metrics
duration: 20min
completed: 2026-08-28
---

# Phase 01 Plan 01: AA4 Purity Fixtures and Import-Closure Analyser Summary

**Recursive AST import-closure analyser (`import_closure`/`assert_pure`) with a repo-root origin guard, pinned in both directions by seven violator fixtures and one clean-control fixture, before the launcher module it will later check exists.**

## Performance

- **Duration:** ~20 min
- **Started:** 2026-08-27T23:5X (approx, first commit 23:58:41 -0400)
- **Completed:** 2026-08-28T00:00:22 -0400
- **Tasks:** 2 completed
- **Files modified:** 9 (all new)

## Accomplishments
- Built eight fixture modules, each isolating exactly one violation mechanism (top-level network import, function-local subprocess import, transitive first-party violation anchored on real `hayes_verify.provenance`, aliased from-import, dynamic `import_module` call, `logging` import, and a builtin `open()` call site with no forbidden import at all) plus one clean control.
- Built `import_closure`/`assert_pure` in `tests/test_aa4_launcher_purity.py`: a worklist-based AST walker that recurses only into first-party `hayes_verify.*` modules, resolved via `importlib.util.find_spec`, and stops at the stdlib/third-party boundary — proving the scoped assertion from `<decisions_settled_here>` rather than the unsatisfiable literal form of D-02.
- Added `_require_in_repo`, a loud-failure guard asserting every first-party module origin resolves inside `REPO_ROOT`, defeating the measured foreign-worktree `.pth` hazard where bare `python` resolves `hayes_verify` into a sibling checkout.
- Pinned the checker in both directions with 9 tests: 7 parametrized rejections (one per fixture, each asserting the *specific* branch-level message via `match=`), 1 clean-control acceptance, and 1 origin-guard test with an in-repo positive control.

## Task Commits

Each task was committed atomically:

1. **Task 1: Create the eight purity fixture modules** - `0e411e9` (test)
2. **Task 2: Import-closure analyser, repo-root origin guard, and the two-directional non-vacuity proof** - `0bf4b0c` (test)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified
- `tests/fixtures/aa4_purity/clean_control.py` - imports only `__future__`/`typing`; the accept-direction control
- `tests/fixtures/aa4_purity/violator_toplevel_network.py` - top-level `import socket`
- `tests/fixtures/aa4_purity/violator_function_local_subprocess.py` - function-local `import subprocess`
- `tests/fixtures/aa4_purity/violator_transitive_first_party.py` - imports `hayes_verify.provenance`, which itself imports `subprocess`
- `tests/fixtures/aa4_purity/violator_aliased_from_import.py` - `from http import client as c`
- `tests/fixtures/aa4_purity/violator_dynamic_import.py` - `importlib.import_module(...)` call site
- `tests/fixtures/aa4_purity/violator_logging.py` - `import logging`
- `tests/fixtures/aa4_purity/violator_file_write.py` - builtin `open(..., "w")`, no forbidden import at all
- `tests/test_aa4_launcher_purity.py` - `import_closure`, `assert_pure`, `_require_in_repo`, `_spec_path`, `_targets`, and the 9 pinning tests

## Decisions Made
- Fixture module layout settled as `from __future__ import annotations` / blank / `# <comment>` / import block with no blank line between comment and import — the only arrangement ruff's `I001` accepts as already-organized without offering a conflicting auto-fix. Documented here since it deviates slightly from the plan's literal "docstring" wording (a real triple-quoted docstring placed after the future-import line is not recognized by `ast.get_docstring()` as the module docstring, and interacted worse with `I001`; a `#` comment achieves the same "name the mechanism" goal without that ambiguity).
- `_targets` uses loop variable `a` for aliases (`f"{head}.{a.name}"`), matching the plan's literal acceptance-criteria grep for `a.name`.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Fixed fixture header/comment ordering to satisfy ruff I001**
- **Found during:** Task 1 verification
- **Issue:** First draft placed the one-line module comment between `from __future__ import annotations` and a following blank line before the import block (`future` / blank / `# comment` / blank / `import ...`). Ruff 0.16.3's `I001` flagged this as an unsorted/unformatted import block on 6 of the 8 fixtures (the two fixtures with no top-level import after the future line were unaffected).
- **Fix:** Reordered to `future` / blank / `# comment` / `import ...` (no blank line between the comment and the import statement). Verified against a scratch file before applying to all fixtures.
- **Files modified:** `tests/fixtures/aa4_purity/clean_control.py`, `violator_toplevel_network.py`, `violator_aliased_from_import.py`, `violator_dynamic_import.py`, `violator_logging.py`, `violator_transitive_first_party.py`
- **Verification:** `./.venv/Scripts/python.exe -m ruff check tests/fixtures/aa4_purity/` exits 0 with no `I001`/`F401`
- **Committed in:** `0e411e9` (Task 1 commit — the corrected version is what was committed; no separate fix commit was needed since this was caught before the initial commit)

---

**Total deviations:** 1 auto-fixed (1 bug/formatting)
**Impact on plan:** Cosmetic fixture-layout correction only; no change to the mechanism each fixture demonstrates or to any acceptance-criteria semantics. No scope creep.

## Issues Encountered
None beyond the ruff formatting iteration documented above.

## User Setup Required
None - no external service configuration required.

## Next Phase Readiness
- The substrate LAUNCH-05 depends on is now trustworthy and non-vacuous in both directions: plan `01-05` can add `test_launcher_import_closure_is_allowlisted` (calling `assert_pure(LAUNCHER, ...)`) to this same file in wave 3 once `src/hayes_verify/aa4_github_app_launcher.py` exists, with confidence that a checker bug cannot produce a false PASS or false FAIL.
- No launcher-facing test was added in this plan (by design — the launcher module does not exist yet); `tests/test_aa4_launcher_purity.py` currently exposes only the analyser plumbing and its three pinning tests.
- `pyproject.toml` and `.github/workflows/ci.yml` are byte-unchanged (`git diff --quiet` confirmed). No pre-existing modified/untracked file changed state — only the 9 planned new paths were touched.

---
*Phase: 01-github-app-launcher*
*Completed: 2026-08-28*

## Self-Check: PASSED

All 9 created files verified present on disk (8 fixtures + `tests/test_aa4_launcher_purity.py`).
All 3 commits (`0e411e9`, `0bf4b0c`, `cd01b68`) verified present in `git log --oneline --all`.
