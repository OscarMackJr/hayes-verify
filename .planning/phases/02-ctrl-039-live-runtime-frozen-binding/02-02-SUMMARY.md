---
phase: 02-ctrl-039-live-runtime-frozen-binding
plan: 02
subsystem: infra
tags: [git-plumbing, subprocess, provider-seam, jsonschema]

# Dependency graph
requires: []
provides:
  - "src/hayes_verify/aa4_git_object_provider.py — the sole Phase 2 module permitted to import subprocess"
  - "GitObjectSnapshotProvider — a real, zero-argument implementation of the GitObjectProvider seam plan 02-03 will define and inject into aa4_live_runtime.py"
  - "ALLOWED_GIT_VERBS three-verb read-only allowlist, proved to sit above the module's only subprocess.run call site"
affects: [02-03, 02-04, 02-05]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Read-only verb allowlist checked with `in` before any subprocess.run call (D2-08), not a denylist"
    - "Provider re-executes git on every call — no module-level mutable state, no memoization (D2-03)"
    - "committed_blob_present (cat-file -e) kept structurally separate from worktree_matches_head (status --porcelain), since the latter cannot distinguish absent/ignored/clean paths"

key-files:
  created:
    - src/hayes_verify/aa4_git_object_provider.py
    - tests/test_aa4_git_object_provider.py
  modified: []

key-decisions:
  - "read functions take (path, repository_root) with repository_root always last/explicit — no implicit global state consulted at call time except via the class's stored constructor defaults"
  - "_run_git's allowlist check is its literal first statement, verified by AST to sit on a strictly lower line number than its only subprocess.run call"

patterns-established:
  - "Impure capability module isolated to a single auditable file the pure runtime module's purity gate can assert non-import of (D2-07)"

requirements-completed: [RUNTIME-01, RUNTIME-03]

# Metrics
duration: 25min
completed: 2026-08-28
---

# Phase 2 Plan 2: Impure Git Object Provider Summary

**Read-only git plumbing provider (`cat-file`/`rev-parse`/`status`) behind a three-verb allowlist proved by AST to sit above its only `subprocess.run` call site, with 19 fixture tests proving refusal, non-vacuous admission, no memoization, and absent-vs-clean classification.**

## Performance

- **Duration:** ~25 min
- **Completed:** 2026-08-28
- **Tasks:** 2 completed
- **Files modified:** 2 (both new)

## Accomplishments
- `src/hayes_verify/aa4_git_object_provider.py` created as the single Phase 2 module permitted to import `subprocess` (D2-07), with `ALLOWED_GIT_VERBS = frozenset({"cat-file", "rev-parse", "status"})` (D2-08) checked as the literal first statement of `_run_git`, before the module's only `subprocess.run` call.
- `GitObjectSnapshotProvider` implements the zero-argument `GitObjectProvider` seam contract plan 02-03 will define: `artifact_path`, `artifact_source_ref`, `head_revision`, `committed_blob_present`, `committed_blob_parsed`, `committed_blob_parse_error`, `worktree_matches_head` — exactly seven keys, verified by test and by the Task 1 verify command.
- `committed_blob_present` (from `git cat-file -e`) is kept structurally separate from `worktree_matches_head` (from `git status --porcelain`), because the latter returns identical empty/exit-0 output for a clean tracked file, a nonexistent path, and a gitignored path (measured in 02-RESEARCH). Verified against `schemas/does_not_exist.json`: `committed_blob_present is False` while `worktree_matches_head is True`.
- No memoization anywhere: `test_provider_never_memoizes_git_results` wraps the real `subprocess.run` with a counting shim and proves two `GitObjectSnapshotProvider()` calls double the call count. Task 1's companion AST check independently proves no module-level `Dict`/`List`/`Set` assignment exists (the `_DEFAULT_BRANCH_CACHE` anti-pattern).
- 19 tests in `tests/test_aa4_git_object_provider.py` prove: 4 mutating verbs (`checkout`/`reset`/`clean`/`stash`) plus 6 further non-allowlisted verbs (`push`/`merge`/`commit`/`rm`/`config`/`fetch`) are refused by name with a `pytest.fail` `subprocess.run` sentinel armed (the refusal is proven to happen *before* the call, not merely to return quickly); the three allowlisted verbs reach `subprocess.run` with the exact expected argv (`["git", "-C", <root>, <verb>, *args]`, `capture_output=True`, `check=False`) — the mandatory non-vacuity control; a committed blob's raw bytes round-trip with no `\r` byte (confirms `core.autocrlf=true` does not affect blob content read via `cat-file`); and an unparsable committed blob (`CLAUDE.md`) is classified via `committed_blob_parse_error` rather than raised.
- Full suite: 156 → 175 passed. Zero new dependencies (`git diff --quiet -- pyproject.toml` exits 0). Protected worktree unchanged: 7 modified / 249 untracked (248 pre-existing + this plan's own untracked `STATE.md` at repo root, unrelated to this plan's files).

## Task Commits

Each task was committed atomically:

1. **Task 1: The impure git object provider with its read-only verb allowlist** - `84694e0149` (feat)
2. **Task 2: Prove the allowlist refuses mutating verbs before subprocess.run is reached** - `1d6641e46e` (test)

**Observed `head_revision` at time of run:** `1d6641e46eee8689434faef4676e36b77f2a8764` (after Task 2's commit; Task 1's own verify commands observed the pre-Task-2 HEAD, both 40-hex as required).

## Files Created/Modified
- `src/hayes_verify/aa4_git_object_provider.py` - The sole Phase 2 `subprocess` importer: `ALLOWED_GIT_VERBS`, `UnsupportedGitVerbError`, `_run_git`, four thin read functions, and `GitObjectSnapshotProvider`.
- `tests/test_aa4_git_object_provider.py` - 19 tests: allowlist refusal (10 verbs), non-vacuous positive-argv control, no-memoization proof, absent-vs-clean distinction, blob round-trip, unparsable-blob classification, and the seven-key contract check.

## Decisions Made
- Read functions (`committed_blob_exists`, `read_committed_blob_bytes`, `worktree_matches_head`) take `(path, repository_root)` — the plan specified "each taking `repository_root: Path`" without fixing full signature order, and this ordering keeps the path (the varying argument) first and the root (constant per provider instance) last, consistent with `_run_git`'s own `repository_root`-as-keyword-only convention.
- Docstring in the test file initially spelled out the literal path `schemas/aa4_ctrl039_target_binding.json` while explaining wave isolation — this tripped the plan's own wave-isolation acceptance check (a substring scan of the whole file), since the check cannot distinguish "explaining why this string is absent" from "the string being present." Reworded to describe the artifact without naming it. See Deviations below.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Test-file docstring accidentally violated the wave-isolation string check it was documenting**
- **Found during:** Task 2, running the wave-isolation acceptance command (`'aa4_ctrl039_target_binding' not in text`)
- **Issue:** The module docstring explained the wave-isolation rule by naming the forbidden artifact path literally (`schemas/aa4_ctrl039_target_binding.json`), which made the acceptance check's substring scan fail even though no test logic referenced the artifact.
- **Fix:** Reworded the docstring to describe "the Phase 2 binding artifact committed by the sibling plan" without spelling out its path.
- **Files modified:** `tests/test_aa4_git_object_provider.py`
- **Verification:** Re-ran the exact acceptance command; exits 0. Re-ran the full test file (19 passed) and `ruff check` (clean) to confirm the edit introduced no regression.
- **Committed in:** `1d6641e46e` (Task 2 commit — caught before commit, so no separate fix commit was needed)

---

**Total deviations:** 1 auto-fixed (1 bug, caught pre-commit)
**Impact on plan:** Cosmetic-only; no behavioral or coverage change. No scope creep.

## Issues Encountered
None beyond the deviation above.

## User Setup Required
None - no external service configuration required.

## Next Phase Readiness
- `GitObjectSnapshotProvider` is ready for plan 02-03 to inject as the real implementation behind `aa4_live_runtime.py`'s `GitObjectProvider` Protocol.
- The seven-key contract (`artifact_path`, `artifact_source_ref`, `head_revision`, `committed_blob_present`, `committed_blob_parsed`, `committed_blob_parse_error`, `worktree_matches_head`) is fixed and tested; plans 02-03/02-04 should read it by name via `.get()`, never restate it.
- `ALLOWED_GIT_VERBS = frozenset({"cat-file", "rev-parse", "status"})` is the frozen, tested allowlist; the ten refused verbs proved by name are `checkout`, `reset`, `clean`, `stash`, `push`, `merge`, `commit`, `rm`, `config`, `fetch`.
- No blocker for plan 02-01 (wave-isolation confirmed both ways: this plan never required 02-01's artifact to exist, and this plan's own artifact-path default argument is inert until a caller supplies a real path).

---
*Phase: 02-ctrl-039-live-runtime-frozen-binding*
*Completed: 2026-08-28*

## Self-Check: PASSED

- FOUND: src/hayes_verify/aa4_git_object_provider.py
- FOUND: tests/test_aa4_git_object_provider.py
- FOUND: 84694e0149 (Task 1 commit)
- FOUND: 1d6641e46e (Task 2 commit)
