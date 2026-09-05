---
phase: 11-controls-that-actually-enforce
plan: 03
subsystem: testing
tags: [ast, static-analysis, call-graph-closure, citation-resolution, pytest]

# Dependency graph
requires:
  - phase: 11-02
    provides: "The gate file's discovery pin, constant-plus-claim-text analyser, frozen ten-stem vocabulary, and # enforced-by: marker parser (MarkerCitation, _enforced_by_markers_in)"
  - phase: 10-06/10-08
    provides: "_called_names_within (call-graph closure) and the citation-resolution trio (_test_module_stems, _cited_test_names, _collected_test_function_names), imported bare rather than re-derived"
provides:
  - "_marker_resolution_failure / _resolution_cache_for: a marker's file and test-name halves both resolved against the real collected test surface, with three distinguishable outcomes"
  - "_constant_is_referenced_by (D11-10): the constant-name reference walk over _called_names_within's transitive closure, matching both ast.Name and ast.Attribute forms"
  - "The real historical WARNING-1 citation demonstrated to resolve cleanly and still be caught by the reference walk -- discharging 11-VALIDATION.md's first historical regression case"
  - "10-08's four non-vacuity legs re-pinned at this gate's own boundary, since the imported helpers live in a file this phase does not own"
affects: [11-04, 11-05, 11-06, 11-07, 11-08]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Marker resolution as two independently-checkable halves (file-exists, name-in-collected-set), each producing its own distinguishable failure message rather than one collapsed boolean"
    - "Reference walk built directly on 10-06's _called_names_within closure: parse, build the same top-level def table, compute the closure from the named test, then ast.walk every function in that closure matching either ast.Name.id or ast.Attribute.attr against the constant name -- never a string-literal search"
    - "The real historical citation (test_the_reason_vocabularies_do_not_overlap_across_streams / _REASON_PREFIX_BY_STREAM) used as the negative-leg fixture instead of a synthetic stand-in, because it is stronger evidence and was already available"

key-files:
  created: []
  modified:
    - tests/test_portfolio_enforced_claim_gate.py

key-decisions:
  - "Three distinguishable _marker_resolution_failure outcomes (None / missing-file / present-file-name-not-found), not four -- 'real test in the wrong file' and 'invented test name' both collapse to the same present-file-name-not-found message, which the plan's own action text anticipates ('a present file whose collected names do not include the cited test')"
  - "_marker_resolution_failure makes its own direct path.is_file() check rather than inferring file-existence from _resolution_cache_for's empty-frozenset return, because a real file with zero test_ functions would otherwise be indistinguishable from a missing file"
  - "The inherited _called_names_within limit (does not follow ast.Attribute calls or descend into class-scoped methods) is disclosed in _constant_is_referenced_by's own docstring and given T-11-03-j's accept disposition, per D11-10/D11-09's own precedent of disclosing rather than silently absorbing a known limit"

patterns-established:
  - "Re-pin an imported prior-phase helper's contract at the importing file's own boundary when that prior-phase file is not frozen (test_the_imported_citation_helpers_still_behave_as_this_gate_assumes) -- re-running 10-08's four legs here rather than trusting Phase 10's own passing test"

requirements-completed: []
# CONTROL-03 spans plans 11-02 through 11-07 (ROADMAP.md); this plan builds resolution and the
# reference walk but not the real-surface enforcing sweep (11-07's half). Per CLAUDE.md's non-
# negotiable invariant #6 for this plan, no REQUIREMENTS.md checkbox is ticked here.

# Metrics
duration: ~35min
completed: 2026-09-05
---

# Phase 11 Plan 03: Marker Resolution and the Constant-Name Reference Walk (D11-10) Summary

**A `# enforced-by:` marker is now satisfied only when its named test both resolves against the real collected test surface and genuinely references the constant by name (directly or through a called helper) -- proven against the real historical WARNING-1 citation, which resolves cleanly and is still caught.**

## Performance

- **Duration:** ~35 min (task commits span 20:38:45 → 20:45:24 -04:00; full session, including full-suite run, longer)
- **Completed:** 2026-09-05T00:45:24Z
- **Tasks:** 2
- **Files modified:** 1 (`tests/test_portfolio_enforced_claim_gate.py`)

## Accomplishments

- Built `_resolution_cache_for` / `_marker_resolution_failure`: a marker's two halves -- its file and its test name -- both resolve against the real tree, with three distinguishable outcomes (`None`, a missing-file message, a present-file-name-not-found message) so plan 11-07's real-surface offender report is diagnosable
- Re-pinned 10-08's four citation-resolution non-vacuity legs at this gate's own boundary (`test_the_imported_citation_helpers_still_behave_as_this_gate_assumes`), since this file depends on helpers imported from a Phase 10 file that is not frozen
- Proved the file half of a marker is load-bearing, not decorative: a real test name in the wrong file fails resolution (`test_a_marker_naming_a_real_test_in_the_wrong_file_is_not_resolved`)
- Built `_constant_is_referenced_by` (D11-10): parses the test source, builds the same top-level def table `_called_names_within` builds, computes that helper's transitive closure from the named test, then walks every function in the closure matching an `ast.Name` or `ast.Attribute` against the constant name
- **Discharged D11-10's decisive negative leg against the real historical instance**: `tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_streams` resolves cleanly (`_marker_resolution_failure` returns `None`) and is still caught by the reference walk (`_constant_is_referenced_by(..., "_REASON_PREFIX_BY_STREAM")` returns `False`) -- a resolution-only gate would have certified WARNING-1 satisfied; only the reference walk catches it
- Proved the positive direction against real shipped code in both match forms: `PRIMARY_REASON_PRECEDENCE` via `ast.Attribute` (e.g. `aa4_module.PRIMARY_REASON_PRECEDENCE`) and `MODULE_NAME_BY_STREAM` via bare `ast.Name` in `tests/test_stream_identity_authority.py`
- Proved the helper-following closure is genuine, not file-wide presence: a synthetic test calling a helper that references the constant returns `True`; the identical helper left uncalled returns `False`
- Proved prose (docstring/assertion-message) mentions of the constant name never count -- only real `ast.Name`/`ast.Attribute` nodes do

## Task Commits

1. **Task 1: Resolve markers, and pin the imported citation helpers' contract at this file's boundary** -- `d1743f4be2` (test)
2. **Task 2: Build the constant-name reference walk and its two required directions** -- `96a6c9bac4` (feat)
3. **Deviation fix (Rule 1): correct the gate file's stale "not yet built" docstring claim** -- `b7ec51debe` (docs)

**Plan metadata:** committed separately below, alongside STATE.md/ROADMAP.md updates

## Files Created/Modified

- `tests/test_portfolio_enforced_claim_gate.py` -- added the bare import of `_called_names_within`, `_cited_test_names`, `_collected_test_function_names`, `_test_module_stems` from `test_portfolio_envelope_boundary_agreement` (deliberately excluding `_CITATION_SOURCE_FILES`); `_resolution_cache_for`, `_marker_resolution_failure`, `_constant_is_referenced_by`; six new tests; and a docstring correction

## Decisions Made

See `key-decisions` in frontmatter above. In addition: leg 4 of `test_the_imported_citation_helpers_still_behave_as_this_gate_assumes` (the stem-vs-function discrimination leg) and both of Task 2's real-code legs both depend on `test_stream_identity_authority.py`'s `MODULE_NAME_BY_STREAM` and `test_stream_portfolio_reader.py`'s `PRIMARY_REASON_PRECEDENCE`/`_REASON_PREFIX_BY_STREAM` remaining exactly as plan 11-01 left them; 11-01's own SUMMARY already flags `test_the_reason_vocabularies_do_not_overlap_across_streams` as this plan's fixture and its docstring explicitly warns a future author to re-point this plan's negative leg rather than delete it if that test is ever changed to read the table.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Stale "not yet built" docstring claim corrected after being made false by this plan's own work**
- **Found during:** immediately after Task 2's commit, while reviewing the file's module docstring before writing this summary
- **Issue:** The docstring's "What this plan builds, and what it does not" paragraph (written by plan 11-02) stated marker resolution and the name-reference walk were "not yet" built. Task 1 and Task 2 of this plan built exactly those, making the paragraph false the moment it was committed. An uncorrected false "not yet" claim in this exact gate's own docstring is the same class of stale-prose defect Phase 10's WR-05 closed elsewhere in this codebase, and this file exists specifically to catch this kind of unenforced/false claim.
- **Fix:** Rewrote the paragraph to describe what 11-02 built, what this plan (11-03) added (`_marker_resolution_failure`, `_constant_is_referenced_by`, and the WARNING-1 historical-regression discharge), and what remains for 11-07 (the real-surface enforcing sweep and this file's own bare-`python`/verdict-token disposition)
- **Files modified:** `tests/test_portfolio_enforced_claim_gate.py`
- **Verification:** `pytest tests/test_portfolio_enforced_claim_gate.py -q` still 12 passed, 0 failed after the edit; `ruff check` still exits 0
- **Committed in:** `b7ec51debe`

---

**Total deviations:** 1 auto-fixed (Rule 1 -- stale docstring claim, zero behavior change)
**Impact on plan:** Documentation-only correction; no code or test logic changed. No scope creep.

## Issues Encountered

None. Every acceptance-criteria probe in the plan matched its stated expected value on the first run, with no tuning of the reference walk or resolution logic required.

## Non-Vacuity Controls Observed to Fire (this session, verbatim commands and results)

- **Historical negative-leg probe (D11-10's decisive evidence), prints `False True` exactly as required:**
  ```
  ./.venv/Scripts/python.exe -c "import sys,pathlib;sys.path.insert(0,'tests');import test_portfolio_enforced_claim_gate as g;s=pathlib.Path('tests/test_stream_portfolio_reader.py').read_text(encoding='utf-8');print(g._constant_is_referenced_by(s,'test_the_reason_vocabularies_do_not_overlap_across_streams','_REASON_PREFIX_BY_STREAM'), g._marker_resolution_failure(g.MarkerCitation('tests/test_stream_portfolio_reader.py','test_the_reason_vocabularies_do_not_overlap_across_streams')) is None)"
  ```
  → **`False True`** -- the reference walk returns `False` (correctly catching the historical false claim) while resolution independently returns `None`/`True` (the citation genuinely resolves). This is the phase's central evidence: a resolution-only gate would have certified WARNING-1 satisfied.

- **Positive attribute-form probe, prints `True`:**
  ```
  ./.venv/Scripts/python.exe -c "...print(g._constant_is_referenced_by(s,'test_the_reason_vocabularies_do_not_overlap_across_streams','PRIMARY_REASON_PRECEDENCE'))"
  ```
  → **`True`**

- **Task 1 resolution probes:**
  - `_marker_resolution_failure` on the real file/real test pair → **`None`**
  - `_marker_resolution_failure` on the real test name in the wrong real file → **`True`** (is not `None`)

- **`grep -c "_CITATION_SOURCE_FILES" tests/test_portfolio_enforced_claim_gate.py` (non-comment lines):** → **`0`**
- **`grep -c "tmp_path" tests/test_portfolio_enforced_claim_gate.py`:** → **`0`**
- **`git status --porcelain=v1 -- src/` modified-file count:** → **`0`** (no production file touched)
- **File-level test run:** `pytest tests/test_portfolio_enforced_claim_gate.py -q` → **`12 passed`** (up from 11-02's 6; matches the plan's stated collection count exactly for both tasks)
- **Lint:** `ruff check tests/test_portfolio_enforced_claim_gate.py` → **exit 0** ("All checks passed!")
- **Full suite (run once, at the end, per stall-avoidance guidance):** `pytest -q` → **`1278 passed, 0 failed`** in `455.49s` (0:07:35) -- exactly the expected 1272 (11-02's baseline) + 6 (this plan's new tests: 2 from Task 1, 4 from Task 2)
- **Protected-worktree invariant, checked before and after every commit:** **7 modified tracked / 249 untracked**, unchanged throughout the session and confirmed again after the full suite run
- **Interpreter binding:** every command in this session used `./.venv/Scripts/python.exe`; no bare `python` was run

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- CONTROL-03's marker-resolution and reference-walk halves are complete and proven in both required directions against real historical code, not only synthetic fixtures. Not yet built, by explicit plan scope (per this file's own corrected docstring): running the full analyser-resolver-walk pipeline against the real eight-module surface as an *enforcing* (not merely measuring) sweep, and this file's own scoped bare-`python`/verdict-token disposition -- both plan 11-07's half.
- The inherited `_called_names_within` limit (does not follow `ast.Attribute` calls or class-scoped methods) is disclosed in `_constant_is_referenced_by`'s own docstring with `accept` disposition (T-11-03-j), carried forward for plan 11-08's decision record.
- No blockers identified for 11-04 (the blast-radius measurement plan, which runs the shipped analyser against the uncleaned tree and records per-hit dispositions -- it does not yet need resolution or the reference walk, since it measures unmarked claims first).

---
*Phase: 11-controls-that-actually-enforce*
*Completed: 2026-09-05*

## Self-Check: PASSED

- `FOUND: .planning/phases/11-controls-that-actually-enforce/11-03-SUMMARY.md`
- `FOUND: tests/test_portfolio_enforced_claim_gate.py`
- `FOUND: d1743f4be2` (Task 1 commit)
- `FOUND: 96a6c9bac4` (Task 2 commit)
- `FOUND: b7ec51debe` (docs deviation commit)
