---
phase: 05-fixture-test-suite-static-verification
plan: 13
subsystem: fixture-test-suite (TEST-04, gap closure)
tags: [lint-gate, noqa-scanner, tokenize, gap-closure]
dependency-graph:
  requires: []
  provides:
    - "widened _NOQA_DIRECTIVE (ruff|flake8 prefix, code-token codes group, named prefix capture)"
    - "_noqa_codes_in_comment_tokens (tokenize.COMMENT-scoped scan)"
    - "_carrier_line_indices / _carrier_lines / _adjacent_comment_block (carrier-line rationale check)"
  affects:
    - "tests/test_aa4_suite_lint.py's suppression gate (test_the_only_ruff_suppression_is_the_documented_one)"
tech-stack:
  added: ["tokenize", "io (StringIO)"]
  patterns:
    - "comment-token scanning via tokenize.generate_tokens instead of raw-text regex scanning"
    - "carrier-line / adjacent-comment-block rationale localisation instead of whole-file substring search"
key-files:
  created: []
  modified:
    - tests/test_aa4_suite_lint.py
decisions:
  - "Re-derived suppression set after both widenings: unchanged, 10 entries (8 pre-existing + 2 phase-added) across 47 files -- no pinned constant edit required"
  - "Widened the plan's literal 'one adjacent line' rationale allowance to 'the contiguous comment block immediately above the directive' (_adjacent_comment_block), since aa4_real_evidence.py's real SIM103 rationale is a four-line prose paragraph, not one line; still strictly adjacent, never file-wide, and pinned by its own boundary reverse-control"
  - "Restructured the flake8-coded-to-blanket branch as `raw is None or is_flake8_coded_blanket` (a named boolean) rather than two separate elif branches with duplicate bodies, after ruff's own SIM114 flagged the duplicate-body two-branch form on this file -- the file's own self-reference constraint forbids a literal noqa suppression comment as the alternative fix"
metrics:
  duration: ~55min
  completed: 2026-08-30
  tasks: 2
  files_modified: 1
---

# Phase 5 Plan 13: Close CR-G02, WR-G06, WR-G07 in the lint suppression gate Summary

Widened the ruff-suppression scanner in `tests/test_aa4_suite_lint.py` to detect the flake8-compatibility
blanket form, match rule codes as tokens rather than slurped spans, scan comment tokens instead of raw
text, and check each phase-added suppression's rationale on its own carrier line instead of anywhere in
the file — closing CR-G02, WR-G06, and WR-G07 from `05-REVIEW-GAP.md`.

## What Was Built

**Task 1 — flake8 detection and code-token matching (commit `0ad6056753`).**

- `_NOQA_DIRECTIVE`'s prefix group widened from `ruff` alone to an alternation over `ruff` and
  `flake8`, captured under a named `prefix` group.
- The codes group narrowed from `[A-Za-z0-9,\s]+` (a slurping span class) to
  `[A-Za-z]+[0-9]+(?:\s*,\s*[A-Za-z]+[0-9]+)*` (comma-separated code tokens), so a rationale with no
  punctuation separator after the code yields the code alone.
- `_noqa_codes_in_source` gained an explicit, named branch (`is_flake8_coded_blanket`) mapping a coded
  `flake8:` directive to `_BLANKET_SUPPRESSION_SENTINEL` rather than the named code — matching ruff's
  own measured semantics (a coded flake8-compatibility directive suppresses the whole file, not one
  rule).
- Four new inline controls added to `test_the_only_ruff_suppression_is_the_documented_one`, each built
  through `_assemble_directive` per the self-reference constraint: bare flake8 blanket, coded flake8
  blanket, no-separator rationale, dash-separator rationale (regression pin for the shipped style).
- Module docstring's D5-05 paragraph rewritten to enumerate exactly the forms the controls exercise,
  replacing the false "recognises every directive form ruff itself honours" sentence.
- Re-derived the suppression set against the live tree after the widening: **unchanged**, 10 entries
  (8 pre-existing BLE001 + 2 phase-added: SIM103 and BLE001) across the 47-file surface — no repository
  file carries a flake8-form directive today, so widening detection added no new pinned entries.
- Deviation: ruff's own SIM114 flagged the initial two-`if`-branch flake8-blanket mapping as a
  duplicate-body pair that should combine. Restructured into one `if raw is None or
  is_flake8_coded_blanket:` condition with a named boolean, keeping the decision visible without
  triggering SIM114 (the file's self-reference constraint forbids suppressing it with a literal
  `noqa` comment).

**Task 2 — comment-token scanning and carrier-line rationale check (commit `60d303c441`).**

- New `_noqa_codes_in_comment_tokens(source_text)`: tokenizes the source with
  `tokenize.generate_tokens(io.StringIO(source_text).readline)` and applies `_noqa_codes_in_source` only
  to `tokenize.COMMENT` tokens' own strings. A directive quoted inside a string literal or docstring is
  a `STRING` token, never scored.
- `_find_ruff_suppressions` now calls this comment-token path exclusively. A file that cannot be
  tokenized raises a readable `AssertionError` naming the path and the tokenizer's own error
  (`tokenize.TokenizeError` / `SyntaxError`), never a silent skip.
- Re-derived the suppression set under comment-token scanning: **unchanged**, still 47 files / 10
  suppressions — none of the pinned suppressions' directives lived inside a string literal.
- Replaced the whole-file lower-cased substring rationale search with a carrier-line check:
  `_carrier_line_indices` finds the line(s) that both name the code and match `_NOQA_DIRECTIVE`,
  asserts there is exactly one, then searches `_adjacent_comment_block` (the carrier line plus the
  contiguous run of comment lines immediately above it) for each required rationale word.
- Replaced the `_SUPPRESSION_RATIONALE_WORDS[(entry, code)]` subscript with `.get(...)` plus a named
  assertion, so a third suppression pinned without a rationale entry now fails readably instead of
  raising `KeyError`.
- Added three reverse-controls, each pinning a difference that would silently regress if the mechanism
  reverted:
  - `test_quoted_directive_is_not_scored_by_the_comment_token_path` — a synthetic triple-quoted-string
    directive is reported by `_noqa_codes_in_source` (raw text) but not by
    `_noqa_codes_in_comment_tokens` (comment tokens only).
  - `test_carrier_line_rationale_check_rejects_a_rationale_present_elsewhere_in_the_file` — the strict
    `_carrier_lines` predicate reads only the directive's own line, not a comment sitting immediately
    above it.
  - `test_adjacent_comment_block_does_not_reach_past_a_non_comment_line` — the widened
    `_adjacent_comment_block` mechanism stops at the first non-comment line and never falls back to
    the whole file.
- Module docstring's D5-05 paragraph extended to state the scan reads comment tokens (with a
  tokenizer failure treated as a hard stop, not a skip) and that each phase-added suppression's
  rationale is checked on its own carrier line (or the contiguous comment block immediately above it),
  never anywhere else in the file.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Ruff SIM114 flagged the initial flake8-coded-blanket branch structure**
- **Found during:** Task 1, immediately after running the named lint command against the file.
- **Issue:** The first implementation used two separate `if`/`elif` branches (`raw is None` and the
  flake8-coded check) each with the identical body `codes.add(_BLANKET_SUPPRESSION_SENTINEL)`. Ruff's
  SIM114 ("Combine `if` branches using logical `or` operator") flagged this as combinable, and the
  file's own self-reference constraint forbids suppressing the finding with a literal `noqa` comment
  (which would also register as a new, unpinned suppression on this file, itself part of the 47-file
  lint surface).
- **Fix:** Combined into `if raw is None or is_flake8_coded_blanket:`, with `is_flake8_coded_blanket`
  as a named boolean computed on its own line immediately above, keeping the mapping visible as a
  decision rather than folding it into an opaque compound condition.
- **Files modified:** `tests/test_aa4_suite_lint.py`
- **Commit:** `0ad6056753`

**2. [Rule 1 - Bug] The plan's literal "one adjacent line" rationale allowance is too narrow for the real data**
- **Found during:** Task 2, running `test_the_only_ruff_suppression_is_the_documented_one` against the
  real tree.
- **Issue:** The plan's action text says: "If a phrase genuinely belongs on the comment line
  immediately above the directive rather than on it, allow that one adjacent line explicitly." Measured
  against `src/hayes_verify/aa4_real_evidence.py`, the SIM103 rationale is a **four-line** prose
  paragraph (lines 289-292) immediately above the directive (line 293); the required word
  `"deliberately uniform"` sits on the first of those four lines, not the one immediately adjacent to
  the directive. A single-line lookback made this genuinely correct, pre-existing suppression fail the
  rewritten gate.
- **Fix:** Implemented `_adjacent_comment_block`, which walks upward from the carrier line through the
  contiguous run of comment lines (stopping at the first non-comment line or the top of the file) and
  joins them with the carrier line for the rationale search. This stays strictly adjacent — it can
  never reach past a non-comment line, and never falls back to the whole file — while accommodating the
  real multi-line comment shape. Added a dedicated boundary reverse-control
  (`test_adjacent_comment_block_does_not_reach_past_a_non_comment_line`) proving the block stops at the
  first non-comment line.
- **Files modified:** `tests/test_aa4_suite_lint.py`
- **Commit:** `60d303c441`

## Re-derived Suppression Set

Measured after both Task 1 and Task 2's widenings, against the live tree:

```
47 files; 10 suppressions
```

Set (unchanged from 05-11/05-12's pinned constants — no entry moved, none added, none removed):

```
('src/hayes_verify/aa4_fixture_evidence_provider.py', 'BLE001')
('src/hayes_verify/aa4_git_object_provider.py', 'BLE001')
('src/hayes_verify/aa4_github_app_launcher.py', 'BLE001')
('src/hayes_verify/aa4_live_runtime.py', 'BLE001')
('src/hayes_verify/aa4_real_evidence.py', 'BLE001')
('src/hayes_verify/aa4_real_evidence.py', 'SIM103')
('src/hayes_verify/aa4_run_orchestration.py', 'BLE001')
('src/hayes_verify/aa4_run_record_sink.py', 'BLE001')
('tests/test_aa4_run_orchestration_checkpoint_record.py', 'BLE001')
('tests/test_aa4_suite_checkpoint_record.py', 'BLE001')
```

`_PRE_EXISTING_RUFF_SUPPRESSIONS` (8), `_PHASE_5_ADDED_RUFF_SUPPRESSIONS` (2), and both `assert
len(...)` lines are unchanged and still correct.

## Observed Command Output

**Ruff version:** `ruff 0.16.3`

**Named lint command** (`./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py
tests/aa4_*.py tests/test_aa4_*.py tests/fixtures/aa4_*/**/*.py`): `All checks passed!`, exit 0.

**`./.venv/Scripts/python.exe -m ruff check tests/test_aa4_suite_lint.py`**: `All checks passed!`, exit 0.

**CR-G02 reverse control** (both flake8 forms report the sentinel):
```
bare: {'*'} coded: {'*'}
exit=0
```

**WR-G06 reverse control** (code-token matching, no-separator vs dash-separator rationale):
```
{'SIM103'} {'BLE001'}
exit=0
```

**Suite counts:**
- `./.venv/Scripts/python.exe -m pytest -q` — `687 passed` (up from the 684 floor; 3 new reverse-control
  tests added in Task 2)
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` — `687 passed`, identical count
- `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_live_runtime_purity.py
  tests/test_aa4_real_evidence_purity.py tests/test_aa4_run_orchestration_purity.py` — `32 passed`

**Self-reference constraint** (no contiguous literal directive in the file's own source): `[]`, exit 0
— re-verified after both tasks.

**`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py`**: exit 0 (untouched).

**`_lint_surface_paths()` / `_find_ruff_suppressions()` total scan**: `47 files; 10 suppressions`, exit 0
— no file skipped by the tokenizer.

## Self-Check

- `tests/test_aa4_suite_lint.py` exists: FOUND
- Commit `0ad6056753` (Task 1): FOUND in `git log`
- Commit `60d303c441` (Task 2): FOUND in `git log`
- `tests/test_aa4_suite_lint.py -m pytest -q`: 9 passed, 0 failed
- Full suite: 687 passed, 0 failed (floor of 684 held and exceeded)
- No prior-phase file modified: `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py`
  exits 0
- No accidental deletions: `git diff --diff-filter=D --name-only HEAD~1 HEAD` empty after each commit

## Self-Check: PASSED

## Known Stubs

None — no stub patterns introduced.

## Threat Flags

None — this plan modifies only a fixture test file's internal scanning/checking logic; no new
network endpoint, auth path, file access pattern, or schema change at a trust boundary was
introduced. All six STRIDE rows in the plan's own `<threat_model>` are satisfied by the named tests
above.
