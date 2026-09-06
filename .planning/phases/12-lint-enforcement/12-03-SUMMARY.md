---
phase: 12-lint-enforcement
plan: 03
subsystem: linting
tags: [ruff, e501, aa4, hand-reflow, structural-map, citation-repair]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    plan: 02
    provides: "36 of the AA4 lint-surface group's E501 violations corrected across four src/ modules; running total 234 -> 198"
provides:
  - "All 35 E501 violations in the AA4 suite's structural-map generator, its coverage analyser, its golden-comparison gate, and the netblock support module corrected by hand"
  - "Repository-wide running total dropped from 198 to exactly 163, independently confirmed"
  - "The frozen structural-map golden proven byte-identical after its own generator was reflowed"
  - "One line-number citation (tests/aa4_suite_coverage_analyser.py -> test_aa4_live_runtime_purity.py:265), invalidated by this plan's own reflow, repaired to symbol form (_PHASE_TWO_IGNORED_DIRS)"
affects: [12-04, 12-05]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Docstring/comment paragraph rewrap: rejoin a wrapped prose paragraph and re-wrap at a word boundary so no physical line exceeds 100 columns, never altering the words themselves"
    - "Shell-command bash line-continuation inside a docstring code fence: a `python -c \"...; \\` backslash-newline inside a double-quoted argument is removed by bash before execution, so a long semicolon-joined one-liner can be wrapped across physical lines with byte-identical resulting command text -- verified directly in this shell before use"
    - "Adjacent-string-literal splitting at a natural word or `::` boundary for an assert-message or dict-value string too long to fit on one line, always re-verified by direct concatenation equality against the original literal"
    - "Comment-citation rewrap with a reduced hanging-indent (`#` + single space instead of the block's `#     ` indent) for an already-symbol-form `module.py::test_name` citation line that does not fit even after removing the leading prose"

key-files:
  modified:
    - tests/aa4_suite_coverage_analyser.py
    - tests/aa4_suite_structural_map.py
    - tests/test_aa4_suite_structural_map.py
    - tests/aa4_suite_netblock.py

key-decisions:
  - "The generator's own docstring code-fence command (a single 206-character shell one-liner) was wrapped using bash backslash-newline continuation inside the double-quoted python -c argument, rather than restructuring the python statements themselves -- verified in this shell that backslash-newline inside double quotes is removed before execution, so the resulting command text is byte-identical to the original single-line form"
  - "One line-number citation (aa4_suite_coverage_analyser.py's derive_test_surface docstring, citing tests/test_aa4_live_runtime_purity.py:265) was invalidated by nothing this plan did -- it already cited an unstable line number -- and was converted to symbol form (_PHASE_TWO_IGNORED_DIRS) while the line was already being rewrapped for length, per reflow_rules item 6 (D12-18/D11-04)"
  - "A mid-plan self-correction: an early rewrap of the GOLDEN_PATH collision-check paragraph in aa4_suite_structural_map.py transcribed one of the eleven prior-phase name markers as aa4_governed_real_evidence instead of the original aa4_governed_result. Caught and corrected before commit by direct comparison against the pre-edit text; the final diff carries the original marker unchanged. Recorded here as a caution for a future hand-reflow of any comma-separated literal-tuple prose: verify each element against the original after any wrap, not just the line lengths"

requirements-completed: [LINT-02]

# Metrics
duration: ~40min
completed: 2026-09-05
---

# Phase 12 Plan 03: AA4 Reflow Batch 2 (structural-map generator, coverage analyser, golden gate, netblock) Summary

**All 35 E501 violations across the AA4 suite's map-producing support modules and the golden-comparison gate that consumes them corrected by hand, with the frozen structural map proven byte-identical to its golden after its own generator was reflowed; repository-wide running total confirmed at exactly 163.**

## Performance

- **Duration:** ~40 min
- **Tasks:** 2 completed
- **Files modified:** 4 (`tests/aa4_suite_coverage_analyser.py`, `tests/aa4_suite_structural_map.py`,
  `tests/test_aa4_suite_structural_map.py`, `tests/aa4_suite_netblock.py`)

## Accomplishments

- **Task 1** — Reflowed all 16 violations in `tests/aa4_suite_coverage_analyser.py` (docstring
  prose rewraps, two bracket-structure call/comprehension breaks, and a comment-block citation
  rewrap splitting a two-test "driven by both ... and ..." attribution across separate `#` lines)
  and all 8 in `tests/aa4_suite_structural_map.py` (docstring prose rewraps, one dict-value
  adjacent-string-literal split, and the module's own code-fence generation command wrapped via
  bash backslash-newline continuation inside its double-quoted `python -c` argument). Verified the
  golden map unmoved: `test_structural_map_matches_the_golden_byte_for_byte` and 43 other tests in
  the targeted run all pass.
- **Task 2** — Reflowed all 10 violations in `tests/test_aa4_suite_structural_map.py` (conditional-
  expression parenthesization, assert-message adjacent-string-literal splits, a call-argument
  bracket break, and two dict-literal value splits for the test-node-id and credential-sweep-reason
  string constants — each concatenation re-verified equal to the original literal before commit)
  and the single violation in `tests/aa4_suite_netblock.py` (a docstring prose rewrap). The two
  named `lint_surface` members and the non-empty-plus-named-members assertion shape at
  `tests/test_aa4_suite_structural_map.py:257-261` (post-reflow line numbers) are unchanged.
- **Running total confirmed exactly 163** via
  `git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --no-cache`
  — 198 minus this plan's 35, with no violation missed and none newly introduced.
- **Citation repair (reflow_rules item 6, D12-18/D11-04).** `aa4_suite_coverage_analyser.py`'s
  `derive_test_surface` docstring cited `tests/test_aa4_live_runtime_purity.py:265` while being
  rewrapped for length; read that line in the live tree (`_PHASE_TWO_IGNORED_DIRS`, a module-level
  constant) and converted the citation to symbol form rather than leaving a line-number reference on
  a line already being touched.

## Task Commits

Each task was committed atomically, staged by explicit path only:

1. **Task 1: Reflow aa4_suite_coverage_analyser.py (16) and aa4_suite_structural_map.py (8)** -
   `c242aa3eea` (fix)
2. **Task 2: Reflow test_aa4_suite_structural_map.py (10) and aa4_suite_netblock.py (1)** -
   `391f09e59e` (fix)

## Files Modified

- `tests/aa4_suite_coverage_analyser.py` — 16 E501 violations reflowed; one line-number citation
  repaired to symbol form
- `tests/aa4_suite_structural_map.py` — 8 E501 violations reflowed, including the module's own
  code-fence generation command
- `tests/test_aa4_suite_structural_map.py` — 10 E501 violations reflowed; the golden-comparison
  gate itself, proven still passing (byte-identical golden) after its own generator's reflow
- `tests/aa4_suite_netblock.py` — 1 E501 violation reflowed (docstring prose)

## Decisions Made

- **The code-fence shell command was wrapped, not restructured** (this plan's own, applying
  D12-18's discretion): `aa4_suite_structural_map.py`'s documented regeneration command is a single
  206-character `python -c "...; ...; ..."` one-liner inside a markdown code fence. Rather than
  changing the python statements' shape, the double-quoted argument was split across three physical
  lines using bash's own backslash-newline continuation (verified directly in this shell before
  applying it: a backslash immediately before a newline inside a double-quoted bash string is
  removed, so the argument bash actually passes to `python -c` is byte-identical to the original
  single-line form). This is copy-paste-safe in Git Bash, the shell this project's own
  `12-LINT-MEASUREMENT.md` records as canonical for its own commands.
- **Two string-literal dict values in `test_aa4_suite_structural_map.py`'s non-vacuity controls
  (a test node id and a credential-sweep reason sentence) were split via adjacent-literal
  concatenation at natural word/`::` boundaries, each verified equal to the original literal by
  direct Python string-concatenation comparison before commit** — these values are compared against
  live derivations elsewhere in the suite and must not silently drift.
- **The `driven by both ... and ...` two-test citation comment in `aa4_suite_coverage_analyser.py`
  was restructured into three separate lines (attribution, first citation, "and", second citation)
  rather than reworded**, preserving both `module.py::test_name` citations verbatim while fitting
  each under 100 columns.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug, self-caught] Transcription error introduced during a paragraph rewrap**
- **Found during:** Task 1, while reflowing `aa4_suite_structural_map.py`'s `GOLDEN_PATH` collision-
  check paragraph
- **Issue:** The eleven-marker prior-phase name list was rewrapped by hand and one element
  (`aa4_governed_result`) was mistakenly retyped as `aa4_governed_real_evidence` — a value change,
  which the reflow rules forbid (rule 4: string values must not change; here, prose content).
- **Fix:** Caught before running ruff/pytest by re-reading the rewrapped paragraph against the
  original text; corrected the element back to `aa4_governed_result` and re-verified the full
  eleven-marker list matches the pre-edit content exactly.
- **Files modified:** `tests/aa4_suite_structural_map.py` (corrected within the same Task 1 commit,
  not a separate commit — the error never reached a commit)
- **Commit:** `c242aa3eea` (Task 1; the corrected version is what was committed)

No other deviations. No `# noqa` of any form was added (D12-08 respected); no formatter or `--fix`
was invoked at any point (D12-10 respected); every ruff invocation named explicit tracked paths or
was `git ls-files`-driven; no identifier was renamed anywhere in either task's diff (confirmed by
`git diff -U0` inspection against both task's files).

## Issues Encountered

None beyond the self-caught transcription slip documented above, which was found and corrected
before any test or lint run, let alone a commit.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- Repository-wide E501 running total is **163**, confirmed by direct re-measurement — the correct
  starting point for plan `12-04`'s next reflow batch (Phase 9 portfolio group, per D12-07).
- All four files named in this plan's `<must_haves>` are E501-clean; the AA4 lint-surface group's
  remaining violations (130 total minus 36 from `12-02` minus 35 from this plan = 59) live in the
  remaining `tests/test_aa4_*.py` files not yet reflowed, assigned to later plans in this phase.
- The structural-map golden (`test_structural_map_matches_the_golden_byte_for_byte`) is unmoved,
  confirming no reason-code, fixture-path, or marker string constant changed value under any split
  in this plan — direct evidence that reflowing both the generator and its gate in the same plan
  did not silently move the artifact they together define.
- `lint_surface`'s non-empty-plus-named-members assertion shape (never a frozen-set equality) is
  unchanged, preserving the room plan `12-09`'s differently-named gate file depends on.
- Worktree preserved: Wave 2D baseline unchanged at 24 untracked `.py` paths under `src/`/`tests/`;
  no `git clean`/`reset`/`stash`/`checkout --` was run at any point.

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-05*

## Self-Check: PASSED

- FOUND: `tests/aa4_suite_coverage_analyser.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/aa4_suite_structural_map.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_aa4_suite_structural_map.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/aa4_suite_netblock.py` (E501-clean, confirmed by ruff)
- FOUND commit `c242aa3eea` (Task 1)
- FOUND commit `391f09e59e` (Task 2)
- CONFIRMED: repository-wide running total `Found 163 errors.`
- CONFIRMED: Wave 2D baseline unchanged (24 untracked `.py` paths)
