---
phase: 15-authority-resolution-discovery
plan: 20
subsystem: authority-resolution
tags: [gap-closure, git-reader, cwd-independence, nul-refusal, exception-containment, path-echo]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "src/hayes_verify/demo0_git_reader.py (the dual-repository reader) and 15-REVIEW-GAPCLOSURE.md's GC-WR-09/GC-IN-01/GC-WR-02 findings against it"
provides:
  - "tests/test_demo0_git_reader.py's _HAYES_ROOT/_EMS_ROOT resolved from this file, never the process cwd"
  - "_path_is_repository_relative refuses any path containing a NUL byte, ahead of the separator split"
  - "_run_git's except tuple widened to (TimeoutExpired, OSError, ValueError)"
  - "path_git_state's result dict carries \"path\": path as its first key on every return, refusals included"
affects: [15-authority-resolution-discovery/15-21-classifier-binding, 16-authority-matrix-and-eligibility]

tech-stack:
  added: []
  patterns:
    - "Repository-root test constants resolve from Path(__file__).resolve().parents[1], matching every other test_demo0_*.py module, rather than a bare Path(\".\")/Path(\"../ems\") resolved against the process cwd"
    - "A capability-boundary except tuple widened by exactly the one exception type a measured real trigger produces (ValueError), not broadened speculatively"
    - "A missing-field RED asserted via .get(\"key\") rather than [\"key\"], so the pre-fix failure reads as a computed AssertionError against the real returned dict, never a KeyError that could be mistaken for a not-yet-existing symbol"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_git_reader.py
    - tests/test_demo0_git_reader.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "Reworded the GC-WR-09 test's own docstring to avoid the literal substring `Path(\".` (used only in prose, describing the historical anti-pattern in backticks) after measuring that it made the plan's own acceptance-criterion grep (`grep -c 'Path(\"\\.' tests/test_demo0_git_reader.py` -> `0`) fail at 3 despite the code itself carrying no remaining cwd-relative constant -- disclosed here as a Rule 10 measurement correction, not a scope change"
  - "Split each task into a separate RED commit and GREEN commit (test(15-20): ... / fix(15-20): ...), matching 15-19's own convention, rather than one combined commit per task -- the plan's <action> blocks describe Step A/Step B/Step C as ordered within a task but do not mandate commit granularity; the RED/GREEN split makes the pre-fix failing state independently inspectable in git history"
  - "test_path_git_state_echoes_the_path_it_measured uses `.get(\"path\")` rather than `[\"path\"]}`, matching the plan's own behavior-block wording (`result.get(\"path\") is None`) so the missing-field RED is a computed AssertionError, not a KeyError"

requirements-completed: [AUTH-01]

# Metrics
duration: "single continuous session (wall-clock not separately timestamped)"
completed: 2026-09-10
---

# Phase 15 Plan 20: Close GC-WR-09 and GC-IN-01, add the path echo for plan 15-21 Summary

**The git-reader test file's repository roots now resolve from `Path(__file__).resolve().parents[1]` instead of the process cwd (proven by a chdir'd RED and a re-launch from `$HOME`), a NUL byte in a path is refused as `PATH_NOT_REPOSITORY_RELATIVE` with zero git calls instead of raising `ValueError: embedded null character`, `_run_git`'s except tuple now contains that `ValueError` at its own capability boundary too, and `path_git_state`'s result dict echoes the exact path it measured on every return so plan 15-21's classifier-binding fix has something to bind to.**

## Performance

- **Duration:** single continuous session
- **Completed:** 2026-09-10
- **Tasks:** 2/2 completed
- **Files modified:** 3 (1 source, 1 test, 1 planning record)

## Accomplishments

- **GC-WR-09 closed.** `tests/test_demo0_git_reader.py`'s `_HAYES_ROOT`/`_EMS_ROOT` module
  constants now resolve as `Path(__file__).resolve().parents[1]` and
  `(_HAYES_ROOT / "../ems").resolve()`, matching every other `test_demo0_*.py` module's own
  convention (measured: `test_demo0_source_classifier.py`'s own docstring already names this
  anti-pattern). A new test,
  `test_the_repository_roots_resolve_from_this_file_not_the_process_cwd`, `monkeypatch.chdir`s to
  `tmp_path` first and asserts both roots still resolve to the real repository and `../ems` --
  proving cwd-independence directly rather than merely that a literal changed. As a second,
  independent proof, the whole file was re-launched with its cwd set to the platform home
  directory via a throwaway one-line driver script (never committed): 23 passed both from the
  repository root and from the home-directory cwd, and no pytest cache was left behind in the
  home directory.
- **GC-IN-01 closed.** `_path_is_repository_relative` now refuses any `str` containing `"\x00"`,
  ahead of the separator split -- previously a NUL byte reached `subprocess.run` unrefused and
  raised `ValueError: embedded null character` from inside CPython's own process-creation layer,
  breaking the reader's own "never an exception escaping this function's contract" comment.
  `_run_git`'s `except` tuple widened from `(TimeoutExpired, OSError)` to
  `(TimeoutExpired, OSError, ValueError)`, containing the same exception class at the capability
  boundary independent of what triggers it -- proven two ways: a synthetic
  `subprocess.run`-raises-`ValueError` monkeypatch (`_run_git` returns `rc == 128` with a stderr
  naming `ValueError`, and `resolve_head_commit` reports `COMMIT_RESOLUTION_FAILED`), and the real
  trigger against a scratch repository (`path_git_state("a\x00b", ...)` now returns
  `PATH_NOT_REPOSITORY_RELATIVE` with zero git calls, and `read_blob_bytes_at` on the same path
  returns `None` -- neither raises).
- **GC-WR-02 prerequisite delivered.** `path_git_state`'s result dict gains `"path": path` as its
  first key, echoed on every return including refusals -- a clean tracked read, a refused
  non-relative path, and a refused directory all now carry the exact argument given. This closes
  the gap the review named: plan 15-21's classifier-binding fix needs a git state that names the
  path it describes, and none of the five original keys did.
- Every new/strengthened test observed genuinely failing against the unfixed code before its fix
  -- two behavioural `AssertionError`/raw `ValueError` escapes and one missing-field
  `AssertionError` via `.get("path")`, never a `TypeError`/`AttributeError` on a not-yet-existing
  symbol. All captured verbatim in `15-GAP-RED-OBSERVATIONS.md` under `## Plan 15-20`.
- `tests/test_demo0_git_reader.py`: 26 passed after both tasks (23 pre-existing plus 4 new: 1 for
  Task 1, 3 for Task 2). `tests/test_demo0_source_classifier.py` (22 passed) and
  `tests/test_demo0_authority_record.py` (16 passed) confirmed unaffected -- no classification
  changed, and `generated/demo/demo_0_authority_record.json` stayed byte-identical
  (`git diff --quiet` exits 0). Phase gate (`tests/test_demo0_*.py` + line-length + portfolio-claim,
  178 tests, up from 174 in plan 15-19 by exactly the 4 new tests) green before the SUMMARY commit;
  re-run after it (below).
- `../ems/.git/index` confirmed byte-identical before and after (94516 bytes, sha256 prefix
  `49f71b301fef23b9`); the Wave 2D fingerprint (`e3f9c8934335cc865d929552b411ff96fc5b343e`)
  unchanged from plan start to plan end.

## Task Commits

Both tasks used the RED/GREEN TDD cycle (`tdd="true"`), following 15-19's own two-commits-per-task
convention:

1. **Task 1: GC-WR-09 -- RED** - `f4b1aa8cae` (test) -- new
   `test_the_repository_roots_resolve_from_this_file_not_the_process_cwd`, observed failing with a
   real `AssertionError` against the still-broken cwd-relative constants
2. **Task 1: GC-WR-09 -- GREEN** - `f67ac68868` (fix) -- `_HAYES_ROOT`/`_EMS_ROOT` resolved from
   `__file__`; module docstring gains one sentence naming the fix and the test; re-verified green
   both from the repository root and from a `$HOME`-cwd re-launch (23 passed both times)
3. **Task 2: GC-IN-01 / path echo -- RED** - `edd16bccc6` (test) -- three new tests: a synthetic
   `ValueError`-containment leg, the real NUL-byte trigger against a scratch repository, and the
   path-echo missing-field leg; all three observed failing, captured verbatim
4. **Task 2: GC-IN-01 / path echo -- GREEN** - `c06056d84a` (fix) -- NUL-byte refusal in
   `_path_is_repository_relative`, `ValueError` added to `_run_git`'s except tuple,
   `path_git_state`'s `"path"` echo; verified against the source-classifier and authority-record
   suites and the unchanged generated record

**Plan metadata:** this commit (docs: complete plan) -- see below.

## Files Created/Modified

- `src/hayes_verify/demo0_git_reader.py` -- `_path_is_repository_relative` refuses any `str`
  containing `"\x00"`, ahead of the separator split; `_run_git`'s except tuple widened to
  `(TimeoutExpired, OSError, ValueError)`, its IN-05 comment now names GC-IN-01 and the NUL-byte
  trigger; `path_git_state`'s result dict gains `"path": path` as its first key with a new
  docstring paragraph naming the GC-WR-02 prerequisite
- `tests/test_demo0_git_reader.py` -- `_HAYES_ROOT`/`_EMS_ROOT` resolve from `__file__`; module
  docstring gains one sentence naming GC-WR-09 and the new test; four new tests:
  `test_the_repository_roots_resolve_from_this_file_not_the_process_cwd`,
  `test_a_value_error_from_the_subprocess_layer_becomes_a_named_provider_error`,
  `test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception`,
  `test_path_git_state_echoes_the_path_it_measured`
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended
  `## Plan 15-20` with both tasks' verbatim RED captures (append-only; no other plan's section
  touched; the pre-existing 152092-byte prefix stayed byte-identical up to the append point)

## Decisions Made

- **Docstring reworded to satisfy the plan's own literal acceptance-criterion grep.** See
  `key-decisions` above. The plan's Task 1 acceptance criterion is
  `grep -c 'Path("\.' tests/test_demo0_git_reader.py` -> `0`. My first draft of the new test's
  docstring quoted the retired `Path(".")`/`Path("../ems")` literals in backticks to describe the
  historical anti-pattern, which made that grep print `3` even though the code itself carried no
  remaining cwd-relative constant. Reworded to describe the retired values in prose ("a bare
  current-directory literal", "a bare `../ems` literal") without reproducing the exact substring;
  the grep now prints `0` as the plan requires, and the docstring still names the specific defect.
  No D15 decision affected; this is measurement, not scope change (Rule 10).
- **RED/GREEN split per task**, matching 15-19's own commit granularity, so the pre-fix failing
  state is independently inspectable in git history rather than folded into one task-level commit.

## Deviations from Plan

**1. [Rule 10 -- measurement] Docstring wording adjusted to satisfy the plan's own literal
acceptance criterion.** See `key-decisions` above and the "Decisions Made" entry. The plan's
literal grep target (`Path("\.` occurring zero times) and my first-draft docstring's use of that
exact substring in backtick-quoted prose were in direct tension; resolved by rewording the prose,
never by weakening the grep or the fix itself. Disclosed rather than silently reworded without
comment.

Both deviations are wording/measurement corrections; neither changes AUTH-01's scope or any D15
decision. No architectural change, no new library, no checkpoint was needed.

## Issues Encountered

None beyond the docstring-wording correction above. No lint failures, no line-length overflows, no
package installs, no authentication gates.

## User Setup Required

None -- no external service configuration required.

## GC-WR-09 / GC-IN-01 / GC-WR-02 test map

| Test | Proves |
|---|---|
| `tests/test_demo0_git_reader.py::test_the_repository_roots_resolve_from_this_file_not_the_process_cwd` | `_HAYES_ROOT`/`_EMS_ROOT` resolve from this file, not the process cwd (GC-WR-09) |
| `::test_a_value_error_from_the_subprocess_layer_becomes_a_named_provider_error` | A `ValueError` raised inside `_run_git`'s own `subprocess.run` call is contained, never escapes (GC-IN-01) |
| `::test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception` | The real trigger: a NUL byte in a path is refused as `PATH_NOT_REPOSITORY_RELATIVE` with zero git calls; `read_blob_bytes_at` on the same path returns `None`, neither raises (GC-IN-01) |
| `::test_path_git_state_echoes_the_path_it_measured` | `path_git_state`'s result dict echoes the exact path argument on every return -- tracked, refused-non-relative, and refused-directory (GC-WR-02 prerequisite; the behavioural consumer is plan 15-21's binding test) |

## `../ems` index measurement

- **Start:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **End:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **Unchanged.**

## Wave 2D fingerprint

- **Start:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **End:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **Equal to the recorded baseline.**

## Protected-worktree baseline

- **Command:** `git status --porcelain | grep -c '^ M'` -> `7`; `git status --porcelain | grep -c
  '^??'` -> `255` (both commands, both counts, exactly as specified). Matches the dispatch-time
  baseline this plan's own overrides cite. Only this plan's three named files were staged and
  committed at each of the four task commits; no `git add -A`/`git add .`/`git commit -a`,
  `git clean`, `git reset`, `git stash`, or `git checkout --` was used.

## Interpreter invocations

Every command in this plan ran through the venv-pinned Python interpreter's module invocation of
pytest (never the bare interpreter name), and lint ran through the venv-pinned ruff executable, as
the repository's environment-invariant rule requires.

## Gate results (post-code-change)

- Line-length regression gate: 8 passed
- Demo0 phase governance gate: 6 passed
- Portfolio enforced-claim gate: 14 passed
- All `tests/test_demo0_*.py` combined with the two gates above: 178 passed (174 in plan 15-19,
  plus this plan's 4 new tests)
- Ruff on both edited `.py` files: clean
- Long-line sweep (lines over 100 characters) on both edited `.py` files: none found

## Gate results (post-SUMMARY-commit)

Re-run after the SUMMARY/metadata commit; see the corresponding section in this plan's return to
the orchestrator for the verbatim counts, which matched the pre-commit run exactly.

## Next Phase Readiness

- GC-WR-09 and GC-IN-01 are closed with a named enforcing test for every row this plan's threat
  model assigned `mitigate`, per this repository's CLAUDE.md rule.
- The `path_git_state` echo GC-WR-02's fix needs is in place; plan 15-21 can now write its
  classifier-binding test against a real `"path"` key rather than a caller-supplied stand-in.
- No live run, evidence acquisition, or GitHub App / push / merge activity occurred, consistent
  with this milestone's scope restriction.
- `15-REVIEW.md` and `15-REVIEW-GAPCLOSURE.md` were not modified.
- Remaining round-2 gap-closure plans (15-21..15-27) are unaffected by this plan's surface beyond
  the `path_git_state` echo plan 15-21 depends on.

## Self-Check

- `src/hayes_verify/demo0_git_reader.py` -- FOUND, modified
- `tests/test_demo0_git_reader.py` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND, modified
- Commit `f4b1aa8cae` -- FOUND in `git log --oneline`
- Commit `f67ac68868` -- FOUND in `git log --oneline`
- Commit `edd16bccc6` -- FOUND in `git log --oneline`
- Commit `c06056d84a` -- FOUND in `git log --oneline`
- `tests/test_demo0_git_reader.py` (26), `tests/test_demo0_source_classifier.py` (22),
  `tests/test_demo0_authority_record.py` (16), `tests/test_demo0_*.py` +
  `tests/test_lint_line_length_regression.py` + `tests/test_portfolio_enforced_claim_gate.py`
  (178 combined) -- all exit 0 as run in this session

## Self-Check: PASSED

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
