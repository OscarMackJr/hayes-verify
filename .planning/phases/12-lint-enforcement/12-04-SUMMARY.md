---
phase: 12-lint-enforcement
plan: 04
subsystem: linting
tags: [ruff, e501, aa4, hand-reflow, offline-gate, checkpoint-classifier, credential-sweep]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    plan: 03
    provides: "All 35 E501 violations in the AA4 structural-map generator, coverage analyser, golden gate and netblock module corrected by hand; running total 198 -> 163"
provides:
  - "All 28 E501 violations in the six remaining tests/test_aa4_suite_*.py gate files corrected by hand"
  - "Repository-wide running total dropped from 163 to exactly 135, independently confirmed"
  - "_SANCTIONED_NETWORK_CAPABLE_IMPORTS (D12-19) proven unwidened after test_aa4_suite_offline.py was opened for the first time this phase; test_aa4_suite_lint.py proven to import no subprocess"
  - "The shipped four-glob AA4 lint command, _LINT_COMMAND_PATTERNS (D12-13), and the credential-sweep pattern/token constants proven byte-identical"
affects: [12-05]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Python backslash-newline string continuation inside a docstring, used exactly once (test_aa4_suite_offline.py), to split a physical source line without changing the parsed string's value -- required because the D12-19-gated claim substring (test_offline_claim_records_both_channels_and_their_limits) is checked by containment against __doc__ with no tolerance for an inserted newline, and the claim text alone is 128 characters, longer than the 100-column limit"
    - "Extracting a repeated f-string/dict-comprehension expression into a named local variable immediately before the assert that consumes it, rather than wrapping the expression itself across more bracket lines, when the expression is itself already at or near the width limit inside an f-string interpolation"
    - "Markdown-bullet paragraph rewrap: preserve the '- '/'  ' indentation discipline while rejoining and rewrapping the bullet's own prose, corrected one pre-existing line-wrap artifact in passing (an identifier split across a line boundary in prose, not in a live check) since fixing it was strictly safer than reproducing the split"

key-files:
  modified:
    - tests/test_aa4_suite_lint.py
    - tests/test_aa4_suite_offline.py
    - tests/test_aa4_suite_credential_sweep.py
    - tests/test_aa4_suite_analyser.py
    - tests/test_aa4_suite_checkpoint_record.py
    - tests/test_aa4_suite_coverage.py

key-decisions:
  - "test_aa4_suite_offline.py's paragraph containing the 128-character D12-19-gated claim sentence was NOT rewrapped with an ordinary line break, because __doc__-containment checks (test_offline_claim_records_both_channels_and_their_limits) compare against the parsed string value, where an ordinary source line break becomes a real newline character inside the claim, breaking the substring match. Used a Python backslash-newline continuation instead, which the interpreter removes entirely at parse time, leaving the docstring's string value byte-identical to before this plan while still splitting the physical source line under 100 columns. Verified directly: `assert claim in this_doc` passes and the full pytest run for this file (38 tests including this one) is green."
  - "In test_aa4_suite_credential_sweep.py's docstring prose, a pre-existing line-wrap artifact (the identifier `_control_as_embedded_in_source` split across a hard line break as `_control_as_embedded_` / `in_source` with no continuation) was corrected to keep the identifier contiguous during the required rewrap. Confirmed by grep that no test asserts this docstring substring, so this is a same-line correction incidental to the mandatory reflow, not a scope violation -- and reproducing a corrupted identifier while reflowing would have been worse than leaving it, per rule 5 (meaning must not change)."
  - "Two long f-string dict-comprehension expressions inside test_aa4_suite_offline.py's assert message (test_suite_wide_network_capable_imports_are_confined) were extracted into two named local variables (unsanctioned_offenders, stale_sanctioned_entries) immediately above the assert, rather than further bracket-splitting the f-string interpolation itself -- the interpolated dict comprehension was already near the 100-column limit on its own and could not be split inside an f-string without changing its meaning."

requirements-completed: [LINT-02]

# Metrics
duration: ~55min
completed: 2026-09-05
---

# Phase 12 Plan 04: AA4 Reflow Batch 3 (lint/offline governance gates, credential sweep, analyser, checkpoint record, coverage) Summary

**All 28 E501 violations across the two governance-sensitive AA4 gate files (the shipped lint-command pin and the network-capable-import confinement gate) and the four remaining suite support/gate files corrected by hand, with every named shipped constant (`_LINT_COMMAND_PATTERNS`, `_SANCTIONED_NETWORK_CAPABLE_IMPORTS`) proven byte-identical and unwidened; repository-wide running total confirmed at exactly 135.**

## Performance

- **Duration:** ~55 min
- **Tasks:** 2 completed
- **Files modified:** 6 (`tests/test_aa4_suite_lint.py`, `tests/test_aa4_suite_offline.py`,
  `tests/test_aa4_suite_credential_sweep.py`, `tests/test_aa4_suite_analyser.py`,
  `tests/test_aa4_suite_checkpoint_record.py`, `tests/test_aa4_suite_coverage.py`)

## Accomplishments

- **Task 1** — Reflowed all 12 violations in the two governance-sensitive files:
  `tests/test_aa4_suite_lint.py` (8: five docstring-paragraph rewraps, one boolean-expression
  parenthesization, one assert-argument extracted to a local variable, one comment rewrap) and
  `tests/test_aa4_suite_offline.py` (4: one docstring-paragraph rewrap using a backslash-newline
  continuation to preserve the D12-19-gated claim substring, one type-annotated assignment
  parenthesization, and two f-string dict-comprehensions extracted to named locals). Verified:
  `_LINT_COMMAND_PATTERNS` byte-identical, no `subprocess` import added to `test_aa4_suite_lint.py`
  (AST-checked), `_SANCTIONED_NETWORK_CAPABLE_IMPORTS["tests/test_aa4_suite_lint.py"]` still
  `frozenset({"importlib"})` with the dict's key count unchanged at 20, and
  `git diff -U0 -- tests/test_aa4_suite_offline.py` shows no added/removed dict-key or
  frozenset-member line. 38 of 38 targeted tests passed, including
  `test_the_lint_command_reaches_every_derived_aa4_file`,
  `test_the_only_ruff_suppression_is_the_documented_one`,
  `test_ruff_configuration_selects_e501` (12-01's pin, unaffected), and
  `test_suite_wide_network_capable_imports_are_confined`.
- **Task 2** — Reflowed all 16 violations in the remaining four files: `credential_sweep.py` (6: two
  docstring-paragraph rewraps plus one docstring-delimiter move — no synthetic PEM control or token
  literal was split), `analyser.py` (5: one markdown-bullet rewrap, one function-call argument
  break, two docstring-delimiter moves), `checkpoint_record.py` (3: a ternary-return
  parenthesization, a two-line comment rewrap, an f-string assignment parenthesization — line 55's
  documented awk/ruff byte-vs-codepoint false positive left untouched, confirmed absent from ruff's
  own coordinate list both before and after), `coverage.py` (2: an adjacent-string-literal split,
  re-verified equal to the original concatenation by direct Python comparison, and an assert-message
  parenthesization). 77 of 77 targeted tests passed (the four files plus
  `test_aa4_suite_structural_map.py`'s golden).
- **Running total confirmed exactly 135** via
  `git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --no-cache`
  — 163 minus this plan's 28, with no violation missed and none newly introduced.
- **`_SANCTIONED_NETWORK_CAPABLE_IMPORTS` key count before this plan: 20. After: 20 (unwidened).**
  `tests/test_aa4_suite_lint.py`'s entry stays `frozenset({"importlib"})`.
- **`_LINT_COMMAND_PATTERNS`'s four glob strings confirmed byte-identical** (D12-13) — none of the
  8 `test_aa4_suite_lint.py` violations fell on a glob-string line.

## Task Commits

Each task was committed atomically, staged by explicit path only:

1. **Task 1: Reflow the two governance-sensitive gate files** - `370c1774c4` (fix)
2. **Task 2: Reflow the remaining four suite gate files** - `454cfc42dc` (fix)

## Files Modified

- `tests/test_aa4_suite_lint.py` — 8 E501 violations reflowed; `_LINT_COMMAND_PATTERNS` and the
  suppression-key enumeration untouched; no `subprocess` import added
- `tests/test_aa4_suite_offline.py` — 4 E501 violations reflowed; `_SANCTIONED_NETWORK_CAPABLE_IMPORTS`
  untouched at 20 entries; the D12-19-gated claim sentence preserved byte-identical via backslash-newline
  continuation
- `tests/test_aa4_suite_credential_sweep.py` — 6 E501 violations reflowed; the synthetic PEM control
  and real-shaped token constants untouched
- `tests/test_aa4_suite_analyser.py` — 5 E501 violations reflowed
- `tests/test_aa4_suite_checkpoint_record.py` — 3 E501 violations reflowed; line 55's awk-proxy false
  positive left untouched
- `tests/test_aa4_suite_coverage.py` — 2 E501 violations reflowed

## Decisions Made

- **The D12-19-gated claim in `test_aa4_suite_offline.py` was preserved with a Python
  backslash-newline continuation rather than an ordinary word-wrap.** The claim sentence
  (`test_offline_claim_records_both_channels_and_their_limits`'s
  `_OFFLINE_REQUIRED_CLAIMS[0]`) is checked by plain substring containment against the module's
  `__doc__`, and is itself 128 characters long — already longer than the 100-column limit on its
  own, so no ordinary word-wrap point exists that keeps the claim on one physical line. A backslash
  immediately before a source-level newline inside a triple-quoted string is removed by the
  interpreter with zero characters emitted, so the docstring's parsed value is unchanged while the
  physical source line is split. Verified directly: the resulting `__doc__` contains the full
  128-character claim contiguously (confirmed by re-running the pytest file, 38/38 passed) and ruff
  reports the file clean.
- **A pre-existing line-wrap artifact in `test_aa4_suite_credential_sweep.py`'s docstring was
  corrected in passing, not reproduced.** The identifier `_control_as_embedded_in_source` was
  already split across a hard line break (`_control_as_embedded_` / `in_source`) with no
  continuation mechanism, predating this plan. Confirmed by grep that no test performs a `__doc__`
  substring check against this text (unlike the offline.py claim above), so this is prose
  documentation only. Rewrapping required touching this exact text regardless; kept the identifier
  contiguous rather than re-splitting it at a different point, since reproducing a corrupted
  identifier spelling would itself be a meaning change (rule 5).
- **Two long f-string dict-comprehension expressions in `test_aa4_suite_offline.py`'s assert message
  were extracted into named local variables** (`unsanctioned_offenders`, `stale_sanctioned_entries`)
  rather than further bracket-splitting the interpolation itself — the comprehension was already
  near the 100-column limit standing alone inside `{ ... }` braces, and splitting an f-string
  interpolation expression across lines inside the braces is not syntactically available the same
  way a plain call argument list is.

## Deviations from Plan

None beyond the two same-scope corrections recorded above as Decisions Made (both fall under Rule 1
— a value-preserving hand correction of a defect the reflow touched directly, not a new one
introduced by it). No `# noqa` of any form was added (D12-08 respected); no formatter or `--fix` was
invoked at any point (D12-10 respected); every ruff invocation named explicit tracked paths;
`_LINT_COMMAND_PATTERNS`, `_SANCTIONED_NETWORK_CAPABLE_IMPORTS`, the credential-sweep pattern
constants, and the shipped suppression enumeration were all confirmed unchanged by direct diff
inspection.

## Issues Encountered

None. The one near-miss — my first rewrap of `test_aa4_suite_offline.py`'s opening paragraph broke
the D12-19-gated claim substring by inserting an ordinary line break inside it — was caught
immediately by the Task 1 pytest run (a real, observed RED against
`test_offline_claim_records_both_channels_and_their_limits`) before any commit, and fixed with the
backslash-newline continuation technique described above. No commit ever carried the broken form.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- Repository-wide E501 running total is **135**, confirmed by direct re-measurement — the correct
  starting point for plan `12-05`'s next reflow batch (per D12-07/12-CONTEXT.md's phase-9 portfolio
  group and the branch-selected residual arithmetic from Q12-A).
- All six files named in this plan's `<must_haves>` are E501-clean; the AA4 lint-surface group is
  now fully reflowed across plans `12-02`, `12-03`, and this plan (130 of 130 violations corrected).
- `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` (D12-19) confirmed unwidened at 20 entries despite
  `test_aa4_suite_offline.py` being opened for the first time this phase — direct evidence that a
  file this phase must edit for line length alone can be edited without touching its governance
  data.
- `_LINT_COMMAND_PATTERNS` (D12-13) confirmed byte-identical — the shipped four-glob AA4 lint command
  and its coverage gate (`test_the_lint_command_reaches_every_derived_aa4_file`) remain untouched.
- Worktree preserved: Wave 2D baseline unchanged at 24 untracked `.py` paths under `src/`/`tests/`;
  no `git clean`/`reset`/`stash`/`checkout --` was run at any point; no repo-wide `ruff check src
  tests` was run (only the `git ls-files`-piped form named in `12-LINT-MEASUREMENT.md`).

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-05*

## Self-Check: PASSED

- FOUND: `tests/test_aa4_suite_lint.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_aa4_suite_offline.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_aa4_suite_credential_sweep.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_aa4_suite_analyser.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_aa4_suite_checkpoint_record.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_aa4_suite_coverage.py` (E501-clean, confirmed by ruff)
- FOUND commit `370c1774c4` (Task 1)
- FOUND commit `454cfc42dc` (Task 2)
- CONFIRMED: repository-wide running total `Found 135 errors.`
- CONFIRMED: Wave 2D baseline unchanged (24 untracked `.py` paths)
