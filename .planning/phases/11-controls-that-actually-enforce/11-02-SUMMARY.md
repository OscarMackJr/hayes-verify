---
phase: 11-controls-that-actually-enforce
plan: 02
subsystem: testing
tags: [ast, static-analysis, claim-vocabulary, regex, pytest]

# Dependency graph
requires:
  - phase: 11-01
    provides: CONTROL-01's two-derivation prefix oracle, the discipline this plan's discovery pin and vocabulary pin both follow
provides:
  - "CONTROL-03's gate file (tests/test_portfolio_enforced_claim_gate.py), new: the eight-module discovery pin (D11-14), the module-level-constant plus attached-claim-text analyser, the frozen ten-stem claim-phrase vocabulary (D11-09), and the `# enforced-by:` marker parser"
  - "A real-tree measurement, independently reproduced: 115 module-level constants across the eight swept modules, 12 of them carrying an unmarked claim phrase"
  - "A proven word-boundary regression guard: the claim vocabulary does not self-match this project's own package name `hayes_verify`, nor a path containing it"
affects: [11-03, 11-04, 11-05, 11-06, 11-07, 11-08]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Contiguous-comment-block extraction keyed off ast.Assign/AnnAssign .lineno, widened from the one-line-above _literal_is_exempt precedent to an arbitrary-length walk that stops at the first non-'#' line"
    - "Comment lines are collected with their '#' marker intact so a downstream marker parser can still find an '# enforced-by:' citation inside the extracted claim text, and joined by a single space (not concatenated) so a hyphen-wrapped claim word across two comment lines still reads as a separate token to a word-boundary regex"
    - "Frozen historical-claim-text fixtures, transcribed once and never re-read from the tree, so a later reword of the real source cannot silently defeat the vocabulary's own regression test"

key-files:
  created: []
  modified:
    - tests/test_portfolio_enforced_claim_gate.py

key-decisions:
  - "Marker spelling: '# enforced-by: tests/<module>.py::<test_name>' -- explicit file plus test name, one test per marker line, repeatable. Chosen over a bare-name form because the file half makes resolution unambiguous, and over a comma-separated list because no measured constant cites more than one test."
  - "Vocabulary: the ten word-boundary-anchored stems 11-RESEARCH.md validated, adopted verbatim (cross-check\\w*, duplicat\\w*, enforc\\w*, prove[sd]?, proven, proving, verif\\w*, guarant\\w*, assert(?:ed|s)?, consumed). Re-measured 2026-09-04 during planning at 12 hits over 115 constants; re-measured again during this plan's own execution at the identical 115/12. 'pinned' and 'checked' were deliberately excluded -- they widen to 19 hits with weaker signal, describing a value's provenance rather than asserting a check exists; disclosed here, not left silent."
  - "No exemption logic. Every hit is dispositioned by adding a marker or rewording the comment; the gate carries no negation detector and no per-constant allowlist, since either would be new logic needing its own non-vacuity control."
  - "Comment-block lines are collected with their leading '#' preserved (not stripped), because _enforced_by_markers_in is applied to the same extracted claim_text and its pattern requires a literal '#' to recognize a marker -- stripping it at extraction time would have made no marker ever detectable inside a claim block."

patterns-established:
  - "Derive-from-tree, assert-non-empty, pin == to a hand-declared oracle: applied a second time in this plan (the discovery pin in Task 1), and now the model for the vocabulary pin in Task 2 -- a tuple typed out again inside the test, not re-imported, so the test itself is the only thing that can assert the vocabulary was not narrowed."
  - "Every synthetic non-vacuity leg in this plan is an in-test Python source string, never tmp_path (D11-13) -- confirmed with grep -c tmp_path printing 0."

requirements-completed: [CONTROL-03]

duration: ~45min (Task 2 only; Task 1 completed in a prior session)
completed: 2026-09-05
---

# Phase 11 Plan 02: CONTROL-03's Claim-Text Analyser, Frozen Vocabulary and Marker Parser Summary

**A module-level constant is now paired with the whole prose attached to it -- comment block above, attribute docstring below -- against a ten-stem, word-boundary-anchored claim vocabulary frozen by `==`, proven to fire on four frozen historical claim texts and proven not to self-match this project's own package name `hayes_verify`.**

## Performance

- **Duration:** ~45 min for Task 2 (this session); Task 1 was completed and committed in a prior session
- **Completed:** 2026-09-05T00:25:19Z
- **Tasks:** 2 (Task 1 resumed-confirmed only, not redone; Task 2 executed this session)
- **Files modified:** 1 (`tests/test_portfolio_enforced_claim_gate.py`)

## Accomplishments

- Confirmed Task 1's committed code (`fac409678e`) genuinely meets its own acceptance criteria before building on it (see "Task 1 Re-Verification" below)
- Built `_module_level_constants` / `ModuleConstant`: a by-index (never `ast.walk`) top-level `Assign`/`AnnAssign` sweep that keeps only `UPPER_SNAKE` or leading-underscore-upper `Name` targets, correctly excluding function- and class-scoped assignments and lowercase module-level names
- Built `_contiguous_comment_block_above`, a genuinely new capability in this codebase (per 11-PATTERNS.md's own assessment): widens the closest shipped precedent, `_literal_is_exempt`'s one-line-above substring check, to an arbitrary-length upward walk that stops at the first non-`#` line -- proven against a real six-line block (`stream_identity_authority.py`'s `MODULE_NAME_BY_STREAM`) and a real blank-line boundary (`REASON_PREFIX_BY_STREAM` in the same file, immediately following, separated by one blank line)
- Built `_attribute_docstring_below`, covering the zero-instances-today bare-string-literal claim form so ROADMAP criterion 3's "by comment *or* docstring" cannot be evaded by moving a claim one line down
- Froze `_CLAIM_PHRASE_STEMS` (ten stems) and `_CLAIM_PHRASE_PATTERN` (word-boundary-anchored, case-insensitive), proven both to fire on four frozen `_HISTORICAL_CLAIM_TEXTS` and not to self-match `hayes_verify` or a path containing it
- Built `_ENFORCED_BY_PATTERN` / `MarkerCitation` for the `# enforced-by: tests/<module>.py::<test_name>` marker
- Wrote all three Task 2 non-vacuity legs as in-test Python source strings (D11-13), each proven to fire before being trusted, per this repo's house rule

## Task Commits

1. **Task 1: Create the gate file and pin the swept-module discovery set (D11-14)** — `fac409678e` (test) — completed in a prior session; re-verified this session, not redone
2. **Task 2: Build the constant plus attached-claim-text analyser, the frozen vocabulary and the marker parser** — `754b330fd9` (feat)

**Plan metadata:** committed separately below, alongside STATE.md/ROADMAP.md updates

## Task 1 Re-Verification

Read the committed file in full before starting Task 2, per the resume instructions. All four of Task 1's stated acceptance criteria hold:

- `pytest tests/test_portfolio_enforced_claim_gate.py -q` collected 3 tests, 0 failed (confirmed again at session start, before any Task 2 edit)
- `_swept_module_files()` returns 8 paths — confirmed by direct probe: prints `8`
- `_discovery_drift(frozenset(p.stem for p in _swept_module_files()), _SWEPT_MODULE_STEMS)` returns `(frozenset(), frozenset())` — confirmed by direct probe
- `_discovery_drift(_SWEPT_MODULE_STEMS - {"stream_portfolio_reader"}, _SWEPT_MODULE_STEMS)` reports `stream_portfolio_reader` as the sole missing entry — confirmed by direct probe: prints `['stream_portfolio_reader']`
- `test_the_gate_file_name_clears_every_prior_phase_name_marker` passes and correctly imports `_PRIOR_PHASE_NAME_MARKERS` bare from `test_aa4_suite_lint`

No shortfall found. Task 1's committed code is accepted as-is; Task 2 builds directly on top of it.

## Files Created/Modified

- `tests/test_portfolio_enforced_claim_gate.py` — appended `ModuleConstant`, `_CLAIM_PHRASE_STEMS`/`_CLAIM_PHRASE_PATTERN`, `_HISTORICAL_CLAIM_TEXTS`, `_ENFORCED_BY_PATTERN`/`MarkerCitation`, `_contiguous_comment_block_above`, `_attribute_docstring_below`, `_module_level_constants`, `_claim_phrases_in`, `_enforced_by_markers_in`, and three tests. Also folds in a small pre-existing uncommitted change from the interrupted prior session: the `import ast`, `import re`, and `NamedTuple` (added to the `typing` import) that Task 2's declarations require.

## Decisions Made

See `key-decisions` in frontmatter above for the three Claude's-Discretion decisions this plan makes real (marker spelling, vocabulary, no-exemption-logic), each with its rationale, recorded here for plan 11-08's decision record to draw on. One additional decision surfaced during Task 2's own construction, not anticipated in the plan text verbatim but required to make the marker parser actually work: `_contiguous_comment_block_above` collects each comment line with its `#` marker preserved (not stripped) — see `key-decisions` for the reasoning.

## Deviations from Plan

None — plan executed exactly as written. The two frozen historical-claim-text transcriptions were built line-for-line from the real source files as directed (with `#` markers kept and lines joined by a single space, matching what the extractor itself would produce), and the extraction/vocabulary logic was implemented exactly to the action spec's stated shape (by-index `tree.body` walk, `\b`-anchored regex, the ten stems in the stated order).

### Rule 1 fix (auto-fixed, within Task 2, before commit)

**1. [Rule 1 - Bug] `ruff check` flagged ISC004 (unparenthesized implicit string concatenation in a collection) on all four `_HISTORICAL_CLAIM_TEXTS` entries**
- **Found during:** Task 2, immediately after writing the code, running the plan's own required `ruff check tests/test_portfolio_enforced_claim_gate.py` acceptance check
- **Issue:** Each of the four historical claim texts was written as several adjacent string literals directly inside the outer tuple literal, with no enclosing parentheses — ruff's `ISC004` rule (Bugbear-derived) flags this shape because an accidentally-missing comma inside a collection would otherwise silently merge two list/tuple elements into one string
- **Fix:** Wrapped each of the four multi-literal claim texts in its own parenthesized group inside the tuple
- **Files modified:** `tests/test_portfolio_enforced_claim_gate.py`
- **Verification:** `ruff check tests/test_portfolio_enforced_claim_gate.py` exits 0; re-ran `pytest tests/test_portfolio_enforced_claim_gate.py -q` (still 6 passed) and the real-tree probe (still prints `115 12`) after the fix, to confirm the parenthesization changed no string content
- **Committed in:** `754b330fd9` (part of the Task 2 commit — the fix was made before the commit, not as a follow-up)

---

**Total deviations:** 1 auto-fixed (Rule 1 — lint bug, zero behavior change)
**Impact on plan:** Purely a lint-compliance fix with no semantic effect; the four frozen strings are byte-identical before and after, just grouped differently. No scope creep.

### CLAUDE.md-driven correction (state-update step, not a code deviation)

**`requirements.mark-complete CONTROL-03` checked `.planning/REQUIREMENTS.md`'s CONTROL-03 box `[x]`, and was reverted back to `[ ]` before this plan's final commit.** The standard state-update step instructs marking every requirement ID in the plan's frontmatter complete after the plan finishes; `11-02-PLAN.md`'s frontmatter names `requirements: [CONTROL-03]`. But CONTROL-03 spans five plans in this phase (11-02 through 11-07 per `ROADMAP.md`), and this plan's own module docstring states plainly what it does **not** yet build: marker resolution against the real collected test surface, the name-reference call-graph walk, and the real-surface enforcing sweep. Marking the requirement's checkbox complete after only the analyser half would itself be exactly the class of claim-with-no-enforcing-check this phase exists to close — an unconditional "done" asserted while the gate cannot yet enforce anything against a real module. CLAUDE.md's directive that project instructions override default tool behavior applies directly here, so the checkbox was reverted to `[ ]` (confirmed by `git diff .planning/REQUIREMENTS.md` showing no net change) and the requirement will be marked complete only when the plan that actually finishes CONTROL-03 (11-07, per the phase's own plan sequence) lands. `CONTROL-01` (fully closed in a single plan, 11-01) is unaffected and correctly remains `[x]`.

## Issues Encountered

None. The real-tree probe (`115 12`) matched 11-RESEARCH.md's independently-measured blast radius exactly on the first run, with no tuning of the vocabulary or the extraction logic required to reach it.

## Non-Vacuity Controls Observed to Fire (this session, verbatim commands and results)

- **Real-tree analyser probe:**
  `./.venv/Scripts/python.exe -c "...print(len(cs), sum(1 for c in cs if g._claim_phrases_in(c.claim_text)))"` → **`115 12`** — matches 11-RESEARCH.md's measured blast radius exactly, both before and after the Rule 1 lint fix
- **Word-boundary regression case:**
  `_claim_phrases_in("Copied verbatim from src/hayes_verify/aa4_git_object_provider.py")` → **`frozenset()`**
- **Vocabulary stem count:** `len(_CLAIM_PHRASE_STEMS)` → **`10`**
- **D11-13 no-tmp_path check:** `grep -c "tmp_path" tests/test_portfolio_enforced_claim_gate.py` → **`0`**
- **File-level test run:** `pytest tests/test_portfolio_enforced_claim_gate.py -q` → **`6 passed`**
- **Lint:** `ruff check tests/test_portfolio_enforced_claim_gate.py` → **exit 0** (after the one Rule 1 fix above)
- **Full suite (run once, at the end, per stall-avoidance guidance):** `pytest -q` → **`1272 passed, 0 failed`** in `300.74s` (baseline 1266 + Task 1's 3 + Task 2's 3 = 1272, exactly as expected)
- **Protected-worktree invariant, checked before and after commit:** 249 untracked both before and after; 8 modified tracked before commit (7 unrelated baseline + this file), **7** modified tracked after commit (back to the unrelated baseline exactly) — matches the plan's stated post-commit acceptance criterion precisely
- **Interpreter binding:** every command in this session used `./.venv/Scripts/python.exe`; no bare `python` was run

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- CONTROL-03's analyser half (discovery, constant/claim-text extraction, vocabulary, marker parser) is complete and proven to fire on both real historical fixtures and synthetic in-test offenders. Not yet built, by explicit plan scope: marker *resolution* against the real collected test surface, the name-reference call-graph walk proving a cited test actually references the constant, and pointing the analyser at the real eight-module surface as an enforcing (not merely measuring) sweep — these are plan 11-03's and plan 11-07's halves, as this plan's own module docstring already states.
- No blockers identified for 11-03.

---
*Phase: 11-controls-that-actually-enforce*
*Completed: 2026-09-05*

## Self-Check: PASSED

- `FOUND: 11-02-SUMMARY.md`
- `FOUND: 754b330fd9` (Task 2 commit)
- `FOUND: fac409678e` (Task 1 commit)
