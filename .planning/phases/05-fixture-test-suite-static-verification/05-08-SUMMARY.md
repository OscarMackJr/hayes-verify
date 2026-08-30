---
phase: 05-fixture-test-suite-static-verification
plan: 08
subsystem: testing
tags: [pytest, credential-sweep, regex, gap-closure, git-subprocess]

# Dependency graph
requires:
  - phase: 05-fixture-test-suite-static-verification
    provides: "tests/test_aa4_suite_credential_sweep.py (D5-11/D5-12) from plan 05-05: the
      repository-wide sweep, its pinned five-entry exclusion set, and _is_offender/_scan_matches"
provides:
  - "TOKEN_PATTERN widened to gh[pousr]_ -- all five GitHub token prefixes (ghp_/gho_/ghu_/ghs_/ghr_),
    payload-length floor unchanged"
  - "PEM_PATTERN with an optional key-type segment -- bare PKCS#8 now matches -- while keeping the
    \\1 back-reference that refuses a mismatched header/footer pair"
  - "12 new parametrized real-shaped controls (5 token prefixes + 6 PEM key types + 1
    mismatched-header/footer negative) proving the widening rather than trusting pattern text alone"
  - "_scan_surface_collecting_skips: the single shared code path for offender scoring and
    skip accounting, replacing two independent silent-continue loops (WR-07)"
  - "-z / NUL-delimited git ls-files parsing, replacing splitlines()"
  - "a control proving the skip accounting fires on a genuinely unreadable path"
affects: [06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "payload-shape parametrization: prefix/key-type fragments declared once as a tuple, consumed
      by both the pattern-widening control and (implicitly) any future narrowing detector"
    - "shared skip-collecting scan function consumed by both the real gate and its own control, so
      a control proves the same code path the real scan runs (never a parallel reimplementation)"
    - "NUL-delimited (-z) git ls-files parsing as the hardened default over splitlines()"

key-files:
  created: []
  modified:
    - tests/test_aa4_suite_credential_sweep.py

key-decisions:
  - "Kept _derive_offender_set's external signature (returns set[str]) so test_the_exclusion_set_is_exactly_the_pinned_tuple
    and the acceptance-criteria one-liner needed no change; internally it now delegates to the new
    shared _scan_surface_collecting_skips helper."
  - "Read-majority threshold for WR-07's non-degenerate-read assertion set at >=90% of the derived
    surface (measured today: 983/992, ~99%) -- loose enough not to break on routine .vs/ IDE-index
    churn, tight enough that a future breakage dropping most of the tree cannot pass."
  - "Named the new negative control test_a_mismatched_pem_header_and_footer_do_not_match rather than
    folding it into the existing ignores test, since it targets a distinct property (the \\1
    back-reference) that the widening specifically put at risk."
  - "Skip-accounting control constructs its missing path from tmp_path's own name rather than a
    hardcoded literal, so the test can never coincidentally pass because a real file of that name
    exists under REPO_ROOT."

requirements-completed: [TEST-03]

# Metrics
duration: ~25min
completed: 2026-08-30
---

# Phase 5 Plan 08: Close CR-03 and WR-07 (Credential Sweep Pattern Widening and Visible Skips) Summary

**Widened the credential sweep's TOKEN_PATTERN to all five GitHub token prefixes and PEM_PATTERN to make the key-type segment optional (closing CR-03's bare-PKCS#8 and gho_/ghu_/ghr_ blind spots), added 12 parametrized real-shaped controls proving it, and replaced two silent skip-and-continue loops with a single shared accounting path that reports every unreadable surface entry (WR-07) -- offender set and pinned exclusions unchanged.**

## Performance

- **Duration:** ~25 min
- **Tasks:** 2 completed
- **Files modified:** 1

## Accomplishments

- **CR-03 closed.** `TOKEN_PATTERN` widened from `gh[ps]_` to `gh[pousr]_`, covering `gho_`
  (OAuth), `ghu_` (App user-to-server -- this milestone's own subject matter), and `ghr_`
  (refresh) alongside the already-covered `ghp_`/`ghs_`. The `{36,}` payload-length floor was left
  untouched, since the floor -- not the prefix -- is what buys discrimination.
- **CR-03 closed.** `PEM_PATTERN`'s key-type segment made optional
  (`(?:[A-Z ]+ )?PRIVATE KEY`), so a bare PKCS#8 header (`-----BEGIN PRIVATE KEY-----`, the
  modern default form the committed pattern structurally could not match) now matches. The `\1`
  back-reference was kept unchanged, so a header naming one key type still cannot pair with a
  footer naming a different one.
- Replaced the single mandatory real-shaped control with 12 parametrized controls: five token
  prefixes and six PEM key-type fragments (including the empty fragment for bare PKCS#8), each
  written to a `tempfile.TemporaryDirectory()` path and asserted through the same `_is_offender`
  predicate the real scan calls -- plus a new negative control proving a mismatched
  header/footer pair does not match, so a future accidental drop of the `\1` back-reference would
  be caught by name.
- Re-derived the offender set under the widened patterns and confirmed it is still exactly the
  five-entry `_PINNED_EXCLUDED_FILES` tuple -- the widening was not bought back with a longer
  exemption list, and `_PINNED_EXCLUDED_FILES` itself carries zero diff lines.
- **WR-07 closed.** `_run_git_ls_files` now passes `-z` and splits on NUL rather than
  `splitlines()`. Built `_scan_surface_collecting_skips` as the single shared code path for both
  offender scoring and skip accounting (used by `_derive_offender_set` and the main sweep test),
  replacing two independent silent-`continue` loops. The main sweep test now asserts no skipped
  path lies under a protected source directory (`src/`, `tests/`, `schemas/`, `scripts/`,
  `pilots/`, `.planning/`) and that reads remain a non-trivial (>=90%) majority of the surface.
- Added a control proving the skip accounting actually fires: a synthetic surface entry pointing
  at a path guaranteed not to exist under `REPO_ROOT` is reported as skipped by the exact shared
  code path the real gate uses, without creating any file anywhere.
- Confirmed this file did not become a sixth offender under its own widened patterns -- the
  self-reference constraint's two permitted construction techniques (fragment assembly,
  `{key_type}`-placeholder f-strings) were reused, never a third technique invented.

## Task Commits

1. **Task 1: Widen the token and PEM patterns and prove the widening with parametrized real-shaped controls** - `f933b868a8` (test)
2. **Task 2: Make the sweep's silent skips visible and assert nothing under a source directory is dropped** - `b434e3618d` (test)

## Files Created/Modified

- `tests/test_aa4_suite_credential_sweep.py` (now 448 lines, from 313) -- widened `TOKEN_PATTERN`
  and `PEM_PATTERN`, added `_scan_surface_collecting_skips` and
  `_PROTECTED_SOURCE_DIRECTORY_PREFIXES`, 13 new/replaced test functions (18 collected total after
  parametrization), and an updated module docstring describing both widenings.

## Observed Measurements (recorded per plan's `<output>` block)

**Interpreter-origin preflight (T-1-28), run first:** resolved `hayes_verify` package location is
this repository's `src/hayes_verify`; exit 0.

**Re-derived offender set under the widened patterns (unchanged from 05-05's five):**

- `.planning/phases/04-run-orchestration/04-08-SUMMARY.md`
- `.planning/phases/05-fixture-test-suite-static-verification/05-PATTERNS.md`
- `.planning/phases/05-fixture-test-suite-static-verification/05-RESEARCH.md`
- `tests/test_aa4_launcher_purity.py`
- `tests/test_aa4_run_orchestration_purity.py`

`_derive_offender_set() == set(_PINNED_EXCLUDED_FILES)` -- exit 0. `git diff -U0 -- tests/test_aa4_suite_credential_sweep.py | grep '^[+-]' | grep -c '_PINNED_EXCLUDED_FILES'` prints `0`.

**CR-03 widening proof (eleven-row command from the plan's acceptance criteria):** prints five
`True` (ghp_/gho_/ghu_/ghs_/ghr_, each with a 36-char payload) then six `True` (bare/RSA/EC/DSA/
OPENSSH/ENCRYPTED, each as a complete BEGIN/payload/END block) and exits 0.

**Discrimination preserved:** bare prefix in prose, unmatched header, and mismatched BEGIN/END
pair (RSA header / EC footer, fragmented as `'-----END EC PRIVATE'+' KEY-----'` per the plan's
own self-reference note) all remain clean -- command exits 0.

**Self-reference check:** `_is_offender` against this file's own current source returns `False` --
exit 0. The file is not a sixth offender under its own widened patterns.

**Scanned surface, before/after the `-z` change (measured at Task 2, after both commits):**

| Measurement | Observed |
|---|---|
| `git ls-files` (tracked) | 720 |
| `git ls-files --others --exclude-standard` (untracked) | 272 |
| Sorted union (the scanned surface) | 992 |
| Skipped (unreadable: not `is_file()` or undecodable UTF-8) | 9 (all `.vs/` binary IDE-index files, per 05-05's original measurement) |
| Actually read | 983 |
| Skipped under a protected source directory (`src/`, `tests/`, `schemas/`, `scripts/`, `pilots/`, `.planning/`) | 0 |

`-z` and `splitlines()` were confirmed to produce the same surface shape this session (surface
grew from 05-05's 980 to 992 due to intervening 05-06/05-07 commits adding tracked files, not due
to the `-z` change itself -- no quoted or newline-bearing path exists in this tree today).

**noqa check:** `git diff -U0 -- tests/test_aa4_suite_credential_sweep.py | grep '^+' | grep -ci noqa` prints `0` -- no new suppression introduced.

**Lint:** `ruff check tests/test_aa4_suite_credential_sweep.py` -- "All checks passed!", exit 0.
Observed `ruff --version`: `ruff 0.16.3` (D5-06).

**Structural map / config drift:**
- `pytest -q tests/test_aa4_suite_structural_map.py` -- 3 passed, 0 failed.
- `git diff --quiet -- tests/fixtures/aa4_suite/aa4_suite_governance_map.json` -- exit 0 (byte-unchanged, since `_PINNED_EXCLUDED_FILES` did not change).
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` -- exit 0, both tasks.

**Full suite:** `662 passed, 0 failed, 0 errors` (baseline 650 per the dispatch context + 12 new
controls from Task 1's parametrization; Task 2 added no new test count, only restructured the
existing skip accounting plus one new named control already included in the 662).

**Preservation attestation (T-1-11):** `git status --porcelain | wc -l` -- 255 before this plan's
first task, 256 transiently after each task's edit and before its commit, 255 again after both
task commits. No `git clean`, `reset`, `stash`, `checkout --`, `ruff check --fix`, or repo-wide
`ruff check src tests` was run. Only `tests/test_aa4_suite_credential_sweep.py` was staged, in
both commits. No deletions in either commit (`git diff --diff-filter=D --name-only HEAD~1 HEAD`
empty both times).

## Deviations from Plan

None -- plan executed exactly as written. Both tasks' acceptance criteria commands were run
verbatim and all passed on the first attempt; the offender set did not change, so no
stop-and-report was triggered.

## Issues Encountered

One transient `ruff check` failure (`I001`, import-block ordering) immediately after adding
`import pytest` in Task 1, caused by `pytest` and the local `from test_aa4_launcher_purity import
REPO_ROOT` import needing to share one un-blank-line-separated group under this tree's default
isort settings (neither is classified as first-party by ruff's default heuristics). Fixed by
removing the blank line between them -- a one-line, same-task fix, not a deviation from the plan's
scope.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

CR-03 and WR-07 are both closed. TEST-03's enforcing check (this sweep) now actually matches the
artefact shapes it claims to detect -- the WR-04 / T-1-19 shape the objective named is resolved
for this gate. `_PINNED_EXCLUDED_FILES` and the committed governance map are both unchanged, so
plan 05-06's checkpoint-record gate and plan 05-07's coverage gate are unaffected. No blockers for
plan 05-09 (`tests/aa4_suite_netblock.py` / `tests/test_aa4_suite_offline.py`, disjoint file
scope) or for Phase 6.

No blockers.

---
*Phase: 05-fixture-test-suite-static-verification*
*Completed: 2026-08-30*

## Self-Check: PASSED

- FOUND: `tests/test_aa4_suite_credential_sweep.py`
- FOUND commit: `f933b868a8` (Task 1)
- FOUND commit: `b434e3618d` (Task 2)
- FOUND commit: `b23d2541fa` (this SUMMARY)
- Re-ran `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_credential_sweep.py` after
  writing this SUMMARY: 18 passed, 0 failed.
- Re-ran `./.venv/Scripts/python.exe -m pytest -q`: 662 passed, 0 failed, 0 errors.
- Confirmed `_is_offender` returns `False` against this SUMMARY.md's own text -- it is not a
  sixth offender.
