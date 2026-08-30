---
phase: 05-fixture-test-suite-static-verification
plan: 11
subsystem: testing
tags: [ruff, static-analysis, suppression-gate, pytest, regex]

# Dependency graph
requires:
  - phase: 05-fixture-test-suite-static-verification (05-07..05-10)
    provides: the closed analyser/credential-sweep/netblock/structural-map gaps this plan's own
      full-suite green baseline depends on
provides:
  - a suppression scanner that detects every noqa directive form ruff itself honours (bare,
    file-level blanket, file-level coded, any case), reporting a codeless directive as a distinct
    sentinel
  - a ruff-configuration gate pinning pyproject.toml's [tool.ruff] table against repository-wide
    suppression keys
  - the suppression scan driven by the full derived AA4 lint surface (47 files) instead of an
    8-file src/ subset
  - the true, re-derived suppression pin: 8 pre-existing + 2 phase-added, both counts corrected
  - a corrected deviation record: the false "BLE001 is outside ruff's default rule selection"
    claim replaced with the measured true cause (existing suppressions, not rule exclusion)
affects: [06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Fragment-assembled control inputs for a self-scanning gate (_assemble_directive), mirroring
      the credential sweep's _control_as_embedded_in_source shape"
    - "Per-(file, code) rationale-word mapping, replacing a single shared rationale tuple, so each
      documented suppression's own explanation is checked independently"

key-files:
  created: []
  modified:
    - tests/test_aa4_suite_lint.py

key-decisions:
  - "Kept the plan's suggested sentinel value '*' for a codeless directive: non-alphanumeric, so it
    can never collide with a real rule code"
  - "Split _SUPPRESSION_RATIONALE_WORDS into a dict keyed by (file, code) rather than one shared
    tuple, since the two phase-added suppressions carry unrelated rationales (SIM103's 'deliberately
    uniform' / 900ecc7b10 vs. BLE001's 'pytest's own Skipped type')"
  - "Did not modify tests/test_aa4_suite_checkpoint_record.py: its existing suppression comment
    already carries an adequate inline rationale, so only the lint gate's pin needed to change"
  - "Recorded my own out-of-tree BLE001 probe result even though it differs from the planning
    session's note (see Deviations) rather than omitting or fabricating agreement"

requirements-completed: [TEST-04]

duration: ~50min
completed: 2026-08-30
---

# Phase 5 Plan 11: Ruff Suppression Gate Widened to Every Directive Form and the Full Lint Surface Summary

**Closed CR-02 (the noqa scanner missed bare/blanket/upper-case directives) and CR-04 (the pin
scanned 8 of 47 files and the "exactly one added suppression" claim was false); re-derived pin is
now 8 pre-existing + 2 phase-added, both counts corrected in code.**

## Performance

- **Duration:** ~50 min
- **Completed:** 2026-08-30T17:44:11Z
- **Tasks:** 2
- **Files modified:** 1 (`tests/test_aa4_suite_lint.py`)

## Accomplishments

- `_NOQA_DIRECTIVE` (replacing `_NOQA_PATTERN`) detects all five directive shapes ruff honours:
  bare `noqa`, file-level blanket, file-level coded, upper-case coded, and ordinary coded. A
  codeless directive reports `_BLANKET_SUPPRESSION_SENTINEL` (`"*"`) instead of an empty result.
- New `test_ruff_configuration_carries_no_repository_wide_suppression_key` pins `pyproject.toml`'s
  `[tool.ruff]` table against `exclude`, `extend-exclude`, `ignore`, `lint.ignore`, and
  `lint.per-file-ignores`, with a synthetic-config non-vacuity control.
- `test_the_only_ruff_suppression_is_the_documented_one` now scans `_derive_aa4_lint_surface()`
  (47 files) instead of `src/hayes_verify/aa4_*.py` (8 files), with a non-vacuity control requiring
  the surface to exceed 8 files and reach at least one `tests/` path.
- Re-derived and pinned the true suppression set: `_PRE_EXISTING_RUFF_SUPPRESSIONS` 7 → 8 (adds
  `tests/test_aa4_run_orchestration_checkpoint_record.py` BLE001, a Phase 4 file left unmodified
  per D5-04); `_PHASE_5_ADDED_RUFF_SUPPRESSIONS` 1 → 2 (adds
  `tests/test_aa4_suite_checkpoint_record.py` BLE001 -- CR-04's genuinely-missed second addition).
- Corrected the deviation comment's false claim that BLE001 sits outside ruff's default rule
  selection; the true cause (existing suppression comments, not rule exclusion) is now recorded
  with the two establishing commands named.
- Self-reference constraint upheld throughout: `tests/test_aa4_suite_lint.py`'s own source reports
  zero directives under its own widened scanner (`L._noqa_codes_in_source(<this file's text>) ==
  set()`), verified after every edit rather than assumed.

## Task Commits

1. **Task 1: Detect every directive form ruff honours, and pin ruff's configuration** - `f2cd0ed7f9` (feat)
2. **Task 2: Scan the whole lint surface, pin the true suppression set, and correct the false deviation record** - `d3da6c2478` (fix)

**Plan metadata:** (this commit) `docs(05-11): complete plan`

## Files Created/Modified

- `tests/test_aa4_suite_lint.py` - widened suppression scanner, ruff-config gate, full-surface scan, corrected pin, corrected deviation comment

## Re-derived Suppression Set (measured against the tree at this plan's completion)

Full derived AA4 lint surface: **47 files**. Suppressions found: **10 `(file, code)` pairs**,
matching the pin exactly (`found == _DOCUMENTED_RUFF_SUPPRESSIONS`).

**Pre-existing (8, predates this phase):**

| File | Code |
|---|---|
| `src/hayes_verify/aa4_fixture_evidence_provider.py` | BLE001 |
| `src/hayes_verify/aa4_git_object_provider.py` | BLE001 |
| `src/hayes_verify/aa4_github_app_launcher.py` | BLE001 |
| `src/hayes_verify/aa4_live_runtime.py` | BLE001 |
| `src/hayes_verify/aa4_real_evidence.py` | BLE001 |
| `src/hayes_verify/aa4_run_orchestration.py` | BLE001 |
| `src/hayes_verify/aa4_run_record_sink.py` | BLE001 |
| `tests/test_aa4_run_orchestration_checkpoint_record.py` | BLE001 |

**Phase-5-added (2):**

| File | Code |
|---|---|
| `src/hayes_verify/aa4_real_evidence.py` | SIM103 |
| `tests/test_aa4_suite_checkpoint_record.py` | BLE001 |

This matches the plan's `<measured_starting_point>` prediction exactly (8 pre-existing + 2 added),
re-derived independently against the tree as it stood after 05-07..05-10 rather than trusted from
the planner's pre-execution measurement.

## Corrected D5-05 Claim

**Before this plan:** "SIM103 is closed by exactly one line-scoped suppression, this phase's one
documented exception."

**Corrected:** This phase adds **two** documented suppressions, not one: `SIM103` on
`aa4_real_evidence.py`'s flagged `second` clause (rationale: "deliberately uniform", citing
`900ecc7b10`), and a suppression naming `BLE001` on
`tests/test_aa4_suite_checkpoint_record.py`'s broad catch, needed because that catch must also
observe pytest's own `Skipped` type (rationale words checked: "pytest's own", "skipped type"). Both
rationales are now checked independently via a `(file, code)`-keyed dictionary rather than a single
shared tuple, so stripping either explanation fails the gate.

## Corrected BLE001 Measurement (CR-04's second half)

**Before this plan**, the deviation comment asserted as measured fact that ruff's own error output
never reports rule BLE001 "because it is not in ruff's default rule selection." That claim is false.
Re-measured this session, both commands re-run and their output recorded here:

1. **`./.venv/Scripts/python.exe -m ruff check --show-settings src/hayes_verify/aa4_real_evidence.py`**
   — `linter.rules.enabled` lists `blind-except (BLE001)`. `grep -c 'BLE001'` on this output prints
   `2`.
2. **In-tree probe:** a throwaway file under the gitignored `.pytest-temp/` containing a bare
   `except Exception:` block, linted with the same command, reports exactly one `BLE001` finding
   (plus one unrelated `S110`, from the deliberately empty `pass` body). Exit code `1` (violations
   found).

The true reason ruff reports zero BLE001 findings on the AA4 surface is that the pinned suppression
comments already suppress it in every file that carries one — cause and effect inverted in the
original comment.

**A discrepancy from the planning session's own note, recorded honestly rather than glossed over.**
`05-11-PLAN.md`'s `<measured_starting_point>` states that a first probe against a temp file
*outside* the repository did **not** report BLE001, attributing this to a settings-resolution
artefact of running from an unrelated `cwd`. I reproduced the in-tree probe and the
`--show-settings` command above and both match the plan's expectation. I additionally ran the
out-of-tree probe myself, twice: once via `./.venv/Scripts/python.exe -m ruff check` invoked with
`cwd` set to a scratch directory entirely outside this repository and containing no `pyproject.toml`
anywhere in its ancestry (confirmed: `ruff check --show-settings` on that path prints no "Settings
path:" line at all, meaning zero configuration was discovered), and once with the machine's global
`ruff` executable (a separate installation, also version `0.16.3`) from the same location. **Both
of my out-of-tree runs reported the BLE001 finding**, contradicting the planning session's recorded
false-negative. I could not reproduce the specific artefact the plan describes in this environment
at this time. This does not weaken the correction — if anything it strengthens it, since it shows
BLE001 is enabled here even under ruff's own bare defaults with zero configuration discovered, not
merely by virtue of this repository's `pyproject.toml`. I am recording what I actually observed
rather than the plan's un-reproduced claim, per the instruction not to let a correction become
itself an unverifiable assertion.

## Decisions Made

- Sentinel value for a codeless directive: `"*"` (single non-alphanumeric character), matching the
  plan's suggested fix and satisfying the acceptance criterion that bare/blanket forms agree on one
  non-alphanumeric value.
- `_SUPPRESSION_RATIONALE_WORDS` restructured from a flat tuple to a `dict[(file, code), tuple[str,
  ...]]`, since the plan's two phase-added suppressions need independent rationale checks rather
  than one shared word list applied to both.
- Left `tests/test_aa4_suite_checkpoint_record.py` itself unmodified: its `# noqa: BLE001 -- must
  observe pytest's own Skipped type too` comment already carries an adequate inline rationale, so
  only the lint gate's own pin (in `tests/test_aa4_suite_lint.py`) needed to change to recognise it.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Self-reference regression introduced mid-edit, caught and fixed before commit**
- **Found during:** Task 2, while drafting the corrected `_PHASE_5_ADDED_RUFF_SUPPRESSIONS` comment
- **Issue:** An early draft of the comment explaining the second phase-added suppression wrote the
  directive literally as a backtick-quoted code span (a suppression comment naming BLE001, quoted
  with its comment marker), which the widened `_NOQA_DIRECTIVE` scanner would have matched as a
  live suppression on this file itself -- reintroducing exactly the self-reference hole
  `<self_reference_constraint>` requires closed.
- **Fix:** Reworded to describe the suppression by name ("a suppression comment naming BLE001")
  without writing the comment-marker-plus-directive as a contiguous literal, per the constraint's
  own prescribed technique.
- **Files modified:** `tests/test_aa4_suite_lint.py`
- **Verification:** Re-ran `L._noqa_codes_in_source(<this file's own source>)` after the fix and
  confirmed it returns the empty set, before including the edit in the Task 2 commit.
- **Committed in:** `d3da6c2478` (the corrected wording only -- the regression was never itself
  committed)

---

**Total deviations:** 1 auto-fixed (1 bug, caught pre-commit)
**Impact on plan:** No scope creep; the self-reference constraint's own verification step is what
caught this before it reached a commit.

## Issues Encountered

None beyond the deviation above and the recorded out-of-tree probe discrepancy (see "Corrected
BLE001 Measurement" -- not an issue requiring a fix, a measurement recorded honestly against the
plan's own un-reproduced claim).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Both CR-02 and CR-04 are closed. TEST-04's suppression gate now sees every directive form ruff
  honours, scans the full 47-file AA4 lint surface rather than an 8-file subset, and its pinned set
  is true against the tree as it stands after all five gap-closure plans (05-07 through 05-11).
- Phase 5's gap-closure work (05-07 through 05-11) is complete. Full suite: 672 passed, 0 failed,
  identical with and without the `tests.aa4_suite_netblock` plugin (up from the 671-passed baseline
  recorded immediately before this plan; the one new test is
  `test_ruff_configuration_carries_no_repository_wide_suppression_key`).
- `05-06-SUMMARY.md` (the D5-13 checkpoint record) remains byte-unchanged and still reads `RULING
  NOT PERFORMED` -- untouched by this plan, confirmed by `git diff --quiet` and by
  `tests/test_aa4_suite_checkpoint_record.py` staying green (4 passed).
- No blockers for Phase 6 (D8 Gate Closure) from this plan's own scope. The two open D5-13 questions
  recorded in `STATE.md` (vocabulary-completeness and the eight-condition list) remain Phase 6's to
  resolve; nothing in this plan touches them.

## Verification Record

- Interpreter-origin preflight: `src/hayes_verify` resolved, exit 0.
- `./.venv/Scripts/python.exe -m pytest -q` — 672 passed, 0 failed.
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` — 672 passed, 0 failed
  (identical to the run above).
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py tests/aa4_*.py
  tests/test_aa4_*.py tests/fixtures/aa4_*/**/*.py` — all checks passed, exit 0.
- `./.venv/Scripts/python.exe -m ruff --version` — `ruff 0.16.3` (D5-06).
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exit 0 (D-01 untouched).
- `git diff --quiet -- tests/test_aa4_run_orchestration_checkpoint_record.py` — exit 0 (D5-04).
- `git diff --quiet -- .planning/phases/05-fixture-test-suite-static-verification/05-06-SUMMARY.md`
  — exit 0 (D5-13 record untouched).
- `git status --porcelain | wc -l` — 255 before this plan's own work began, 255 at completion (the
  transient count of 256 observed mid-session was my own gitignored `.pytest-temp/` probe file,
  removed before the final measurement; no destructive git command was run; no unrelated Wave 2D
  path was touched).

## Self-Check

- FOUND: `tests/test_aa4_suite_lint.py` (modified, exists)
- FOUND: commit `f2cd0ed7f9` (Task 1)
- FOUND: commit `d3da6c2478` (Task 2)

## Self-Check: PASSED

---
*Phase: 05-fixture-test-suite-static-verification*
*Completed: 2026-08-30*
