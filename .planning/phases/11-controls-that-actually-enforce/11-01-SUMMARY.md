---
phase: 11-controls-that-actually-enforce
plan: 01
subsystem: testing
tags: [ast, pytest, static-analysis, portfolio, stream-adapters, threat-model]

# Dependency graph
requires:
  - phase: 10-envelope-boundary-agreement
    provides: "10-06's _called_names_within call-graph-closure pattern and the derive-then-pin-== house idiom this plan follows for the prefix oracle"
provides:
  - "_common_prefix_of / _structural_prefix_of / _derived_reason_prefix: a two-derivation, independently-computed reason-code prefix oracle in tests/test_stream_portfolio_reader.py"
  - "test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes: pins reader_module._REASON_PREFIX_BY_STREAM == the derived prefix for aa4/ruby/cpp3, by ==, plus a key-set assertion"
  - "Two observed-firing non-vacuity legs: a mutation control (singly- and uniformly-mutated synthetic PRIMARY_REASON_PRECEDENCE tuples) and a degeneracy control (single-code tuple)"
  - "test_the_reason_vocabularies_do_not_overlap_across_streams re-pointed at the derivation (D11-03 leg 2), while remaining WARNING-1's real historical negative-leg fixture for plan 11-03"
affects: [11-03-controls-that-actually-enforce, 11-05-controls-that-actually-enforce]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Two independent derivations of the same fact, pinned == to each other before either is compared to the declared value (10-06's house idiom, applied to a string prefix instead of a call-graph closure)"
    - "In-test synthetic-tuple mutation for a non-vacuity control, never editing a real module (D11-13/T-1-11)"

key-files:
  created: []
  modified:
    - tests/test_stream_portfolio_reader.py

key-decisions:
  - "D11-01/D11-02/D11-03 implemented exactly as locked in 11-CONTEXT.md: no re-derivation of scope was needed"
  - "Task 3's docstring avoids the literal string _REASON_PREFIX_BY_STREAM (paraphrased as 'the reader module's own dict-literal prefix table') because the acceptance criteria's AST source-segment check greps that exact identifier inside the function body -- writing it verbatim in the docstring would have broken the historical-fixture proof it was documenting"

patterns-established:
  - "Non-vacuity leg is its own adjacent test_ function, never inlined into the positive test (Task 2 follows this exactly, per CLAUDE.md and 11-PATTERNS.md's house rule)"

requirements-completed: [CONTROL-01]

# Metrics
duration: 34min
completed: 2026-09-04
---

# Phase 11 Plan 01: CONTROL-01 Prefix Cross-Check Summary

**A two-derivation reason-code prefix oracle (`_derived_reason_prefix`) pins `stream_portfolio_reader._REASON_PREFIX_BY_STREAM` `==` to a value independently computed twice from each adapter's own `PRIMARY_REASON_PRECEDENCE`, with both derivations and the equality pin itself observed to fail on synthetic mutations.**

## Performance

- **Duration:** 34 min (19:02:02 → 19:36:20, from commit timestamps)
- **Started:** 2026-09-04T19:02:02-04:00
- **Completed:** 2026-09-04T19:36:20-04:00
- **Tasks:** 3
- **Files modified:** 1 (`tests/test_stream_portfolio_reader.py`)

## Accomplishments

- Built the independent oracle WARNING-1 lacked: `_common_prefix_of` (longest-common-prefix) and `_structural_prefix_of` (regex-structural extraction) are pinned `==` to each other inside `_derived_reason_prefix` *before* either is compared to the reader's table — the exact "pinned equal to each other before either is compared to anything" shape D11-02 specifies.
- `test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes` replaces the false comment's unread citation with a real equality pin, plus a key-set assertion so a table that lost a stream entry cannot pass by having the remaining entries agree.
- Both non-vacuity legs were run and their failure **observed directly**, not merely asserted to exist (see below) — satisfying the plan's phase-specific requirement that a control never seen to fail proves nothing.
- `test_the_reason_vocabularies_do_not_overlap_across_streams` (WARNING-1's own cited-but-silent test) now derives its three prefixes from the same oracle instead of hand-typed literals, while two AST source-segment checks confirm it — and `_derived_reason_prefix` itself — still contain no reference to `_REASON_PREFIX_BY_STREAM`, preserving it intact as plan 11-03's real historical fixture.

## Task Commits

Each task was committed atomically:

1. **Task 1: Add the two-derivation prefix oracle and pin it to the reader's table** — `3600771266` (test)
2. **Task 2: Add the two non-vacuity legs — mutation control and degeneracy control** — `caf2066495` (test)
3. **Task 3: Re-point the three hard-coded prefix literals at the derivation (D11-03 leg 2)** — `f3b5177f2a` (test)

_No TDD RED/GREEN split — this plan's tasks add test-tier oracle code plus tests, not production behavior, and the plan itself marks Tasks 1-2 `tdd="true"` as documentation of the behavior-first discipline; the helpers and their pinning test were written and verified together, matching the plan's `<action>` instructions._

## Files Created/Modified

- `tests/test_stream_portfolio_reader.py` — added `import re`, `from typing import Final`; added `_common_prefix_of`, `_STRUCTURAL_PREFIX_PATTERN`, `_structural_prefix_of`, `_derived_reason_prefix`, and three new tests (`test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes`, `test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code`, `test_the_structural_prefix_derivation_rejects_a_degenerate_single_code_stream`); modified `test_the_reason_vocabularies_do_not_overlap_across_streams` to derive its three prefixes instead of hard-typing them.

## Non-Vacuity Controls — Observed, Not Asserted

Per the phase's own directive ("Every gate you write must carry a non-vacuity control that you actually observe firing"), each control below was run directly and its failure/success watched, not inferred:

1. **Mutation control, leg 1 (internal disagreement).** Ran `_derived_reason_prefix` on a synthetic aa4 tuple with only the first code's `PORT_AA4_` prefix replaced with `PORT_AA5_`. Observed: raises `AssertionError` inside `_structural_prefix_of` because the structural regex now finds two distinct groups (`PORT_AA5_` and `PORT_AA4_`) across the tuple. Verified via `pytest.raises(AssertionError)` in `test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code`, and independently by hand-running the acceptance-criteria `-c` script for the single-code case (below).
2. **Mutation control, leg 2 (equality pin itself).** Ran `_derived_reason_prefix` on a *uniformly* re-prefixed synthetic aa4 tuple (`PORT_AA5_` throughout — both internal derivations agree). Observed: returns `"PORT_AA5_"` cleanly, and `"PORT_AA5_" != reader_module._REASON_PREFIX_BY_STREAM["aa4"]` (`"PORT_AA4_"`) holds — proving the *equality pin* in the positive test, not merely the internal-agreement assert, is capable of failing.
3. **Degeneracy control.** Ran `_common_prefix_of(("PORT_AA4_PROVIDER_UNAVAILABLE",))` directly at the shell: observed `AssertionError: common-prefix derivation needs at least 2 codes...`. Ran `_structural_prefix_of` on the same single-code tuple: observed it returns `"PORT_AA4_"` correctly — demonstrating the structural derivation is the one that survives degeneracy, exactly as D11-02 claims.
4. **Acceptance-criteria commands, run directly (not assumed):**
   - `./.venv/Scripts/python.exe -c "...t._derived_reason_prefix(('PORT_AA4_A','PORT_AA4_B'))..."` → printed `PORT_AA4_`.
   - `./.venv/Scripts/python.exe -c "...t._common_prefix_of(('PORT_AA4_ONLY',))"` → exited 1 with `AssertionError` printed to stderr.
   - Both AST source-segment historical-fixture checks (below) → printed `False`, `False`.

## Decisions Made

- Followed D11-01 through D11-04 exactly as locked; no scope re-derivation needed.
- Task 3's docstring paraphrases the reader's table rather than naming `_REASON_PREFIX_BY_STREAM` literally, because the identical string inside the function's own AST source segment would have broken the very historical-fixture property the acceptance criteria measure (`'_REASON_PREFIX_BY_STREAM' in ast.get_source_segment(...)` must print `False`). This was caught before committing by running the check locally, not discovered by a later gap.

## Deviations from Plan

None — plan executed exactly as written. One near-miss is worth recording: an early draft of Task 3's docstring text (referencing the plan's own load-bearing-constraint sentence) accidentally spelled out `_REASON_PREFIX_BY_STREAM` verbatim, which would have failed the plan's own acceptance criterion checking the function's AST source segment. Caught and reworded before the commit; the docstring now describes the table without naming the constant, and the acceptance-criteria commands were re-run and confirmed `False`/`False` before committing.

## Issues Encountered

- The full-suite run (`./.venv/Scripts/python.exe -m pytest -q`) took ~29.5 minutes (1769s) on this run, well above the `11-VALIDATION.md` estimate of ~510s. Backgrounded and polled to completion rather than left running unmonitored; result was `1266 passed`, exactly matching the plan's stated expectation (`1263` baseline + 3 new tests from Tasks 1-2; Task 3 added none). No failures, no change in test count between the file-level run and the full-suite run beyond the expected delta.

## Worktree Preservation (T-1-11)

Verified before and after all three commits: `git status --porcelain` shows exactly **8 modified tracked** (`.planning/STATE.md`, already modified from the phase's own context-gathering session, plus the 7 pre-existing Wave 2D paths) and **249 untracked**, unchanged across the whole plan. `git diff --diff-filter=D --name-only HEAD~3 HEAD` — empty; no file was deleted by any of the three commits. Task 2's acceptance criterion `git status --porcelain=v1 -- src/` printed two `??` lines (`src/hayes_verify/evaluator_families/`, `src/hayes_verify/evaluator_registry.py`) rather than nothing — both are pre-existing untracked Wave 2D paths already counted in the unchanged 249-untracked baseline, not files this task modified or created; no tracked file under `src/` was touched by any task in this plan.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- CONTROL-01's oracle is real and enforced: `_REASON_PREFIX_BY_STREAM` is pinned `==` to a doubly-derived value, the pin has been observed to fail on a mutated adapter code, and D11-02's named degeneracy fragility carries its own demonstration.
- `test_the_reason_vocabularies_do_not_overlap_across_streams` is confirmed intact and reference-free with respect to `_REASON_PREFIX_BY_STREAM` — plan 11-03 can use it as WARNING-1's real historical negative-leg fixture exactly as `11-CONTEXT.md`/`11-PATTERNS.md` describe.
- The production comment at `src/hayes_verify/stream_portfolio_reader.py:123-127` still names the old, now-corrected-by-substance-not-yet-by-text citation (`test_the_reason_vocabularies_do_not_overlap_across_streams`) — this plan deliberately did not touch production comment text; that correction (naming the new `test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes` pin instead) is in scope for a later plan in this phase (D11-04's discretion notes the corrected comment should cite the new test by symbol).
- No blockers for CONTROL-02 or CONTROL-03 plans.

---
*Phase: 11-controls-that-actually-enforce*
*Completed: 2026-09-04*

## Self-Check: PASSED

- FOUND: `tests/test_stream_portfolio_reader.py`
- FOUND: `.planning/phases/11-controls-that-actually-enforce/11-01-SUMMARY.md`
- FOUND: commit `3600771266` (Task 1)
- FOUND: commit `caf2066495` (Task 2)
- FOUND: commit `f3b5177f2a` (Task 3)
