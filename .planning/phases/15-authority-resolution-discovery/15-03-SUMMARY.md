---
phase: 15-authority-resolution-discovery
plan: 03
subsystem: infra
tags: [eligibility-gate, red-first, fail-closed, pure-function, authority-resolution]

# Dependency graph
requires: ["15-02"]
provides:
  - "src/hayes_verify/demo0_source_classifier.py::eligibility_authority_admission(classification, *, source_path) -> dict -- the gate Phase 16's row builder consumes rather than reimplements"
  - "ADMISSIBLE_AUTHORITY_CLASSIFICATIONS: Final[frozenset[str]] = {PUBLISHED, ACTIVATED} -- the single declared admissible set"
  - "AUTHORITY_REFUSED_CANDIDATE_SOURCE, AUTHORITY_REFUSED_UNRESOLVED_SOURCE, AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION, AUTHORITY_ADMITTED -- the four named reason constants"
  - ".planning/phases/15-authority-resolution-discovery/15-RED-OBSERVATIONS.md -- the mandated pre-fix RED capture, taken against D15-10's two real untracked ../ems onboarding files, plus the post-fix GREEN capture"
affects: [15-04, 15-05, 15-06, 15-07, 15-08, 15-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "RED-observation stand-in: the gate function is written first as a deliberately permissive body marked '# RED-OBSERVATION STAND-IN', the test is written against final intended behaviour, the failure is captured verbatim, then the stand-in is replaced -- so the RED capture is a real, unfabricated observation rather than reconstructed prose"
    - "Admissible-set-as-declared-constant: the gate reads ADMISSIBLE_AUTHORITY_CLASSIFICATIONS rather than duplicating {PUBLISHED, ACTIVATED} inline, proven by a monkeypatch-to-empty test that could not fire against a duplicated literal"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_source_classifier.py
    - tests/test_demo0_source_classifier.py
    - .planning/phases/15-authority-resolution-discovery/15-RED-OBSERVATIONS.md

key-decisions:
  - "Both Task 1's mandated pytest -k command (`-k candidate_cannot`) and Task 2's (`-k \"candidate_cannot or admitted or refused\"`) fail to select the test they name -- `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` does not contain the contiguous substring `candidate_cannot` (the name reads `..._source_cannot_be...`, not `..._candidate_cannot_be...`). Re-derived to `-k cannot_be_the_authority` (Task 1) and `-k \"cannot_be_the_authority or admitted or refused\"` (Task 2), each verified to select exactly the intended test(s). Disclosed in 15-RED-OBSERVATIONS.md itself, since accepting the literal command's exit 5 (\"no tests collected\") as a satisfied RED-first gate would have been exactly the fabricated-control-record failure this plan exists to prevent -- the named test never ran at all under the literal filter."
  - "eligibility_authority_admission needs a fifth, fail-closed default branch beyond the plan's literal four arms: when classification is in SOURCE_CLASSIFICATIONS but is neither CANDIDATE nor UNRESOLVED nor a member of ADMISSIBLE_AUTHORITY_CLASSIFICATIONS -- reachable only by monkeypatching the declared constant narrower than its real value, exactly what test_the_admission_gate_reads_its_admissible_set_from_the_declared_constant does -- the function refuses (reusing AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION) rather than raising an AssertionError. An unconditional raise would have made that acceptance-criterion test itself fail with an unhandled exception instead of asserting admitted is False."

requirements-completed: [AUTH-02]

# Metrics
duration: ~30min
completed: 2026-09-10
---

# Phase 15 Plan 03: Eligibility Authority Admission Gate Summary

**`eligibility_authority_admission` -- the fail-closed gate refusing `CANDIDATE` and `UNRESOLVED`
sources (each with its own path-naming reason) and admitting `PUBLISHED`/`ACTIVATED`, closed by a
pre-fix RED capture observed against D15-10's two real untracked `../ems` onboarding files before
the gate existed.**

## Performance

- **Duration:** ~30 min
- **Completed:** 2026-09-10T14:05:00Z (approx, session-relative)
- **Tasks:** 2 / 2
- **Files created:** 1 (`15-RED-OBSERVATIONS.md`)
- **Files modified:** 2 (`src/hayes_verify/demo0_source_classifier.py`,
  `tests/test_demo0_source_classifier.py`)

## Accomplishments

- **RED observed first, for real.** With `eligibility_authority_admission` existing only as the
  permissive stand-in (`return {"admitted": True, "refusal_reason": None}` unconditionally),
  `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` — driven against
  D15-10's two real untracked `../ems` files, each confirmed live `CANDIDATE` by the test's own
  preceding assertion — failed with
  `AssertionError: registry/real_repository_onboarding_pilot_authority.json was admitted as
  eligibility authority despite classifying CANDIDATE: {'admitted': True, 'refusal_reason': None}`.
  Captured verbatim in `15-RED-OBSERVATIONS.md`.
- **GREEN observed after the fix, same test unchanged.** After the stand-in was replaced by the
  four-arm gate, the same test passed with no edit to its own body; `15-RED-OBSERVATIONS.md`'s
  RED section is unedited (`git diff -U0` on the file shows deletion only on the GREEN
  placeholder line).
- `eligibility_authority_admission` refuses `CANDIDATE` (`AUTHORITY_REFUSED_CANDIDATE_SOURCE`) and
  `UNRESOLVED` (`AUTHORITY_REFUSED_UNRESOLVED_SOURCE`) with distinct reasons, each containing
  `source_path`; refuses unrecognised values (`AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION`),
  including the real EMS-side `classification_status` values `"PROVISIONAL"`/`"APPROVED"`
  D15-06 keeps as a separate field, plus `""` and `None`; admits `PUBLISHED` and `ACTIVATED`
  with `refusal_reason=None`.
- The always-refuse detector (`test_a_published_source_is_admitted_so_the_gate_is_not_an_
  always_refuse_detector`) and the duplicated-literal detector
  (`test_the_admission_gate_reads_its_admissible_set_from_the_declared_constant`, monkeypatching
  `ADMISSIBLE_AUTHORITY_CLASSIFICATIONS` to `frozenset()`) both exist and both pass.
- `tests/test_demo0_source_classifier.py` reports **15 passed, 0 failed** (10 from plan `15-02`
  + 5 new from this plan). `tests/test_demo0_git_reader.py` +
  `tests/test_demo0_source_classifier.py` together: **26 passed, 0 failed**.
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo0_source_classifier.py
  tests/test_demo0_source_classifier.py` — `All checks passed!`.
- Live constant check:
  `sorted(ADMISSIBLE_AUTHORITY_CLASSIFICATIONS) == ['ACTIVATED', 'PUBLISHED']`; a `CANDIDATE`
  classification for `registry/x.json` returns `admitted=False` with `'registry/x.json' in
  refusal_reason` — both confirmed live.

## Exact RED and GREEN pytest summary lines

**RED** (`-k cannot_be_the_authority`, stand-in in place):
```
F                                                                        [100%]
...
1 failed, 10 deselected in 0.18s
```
(exit code 1)

**GREEN** (`-k "cannot_be_the_authority or admitted or refused"`, gate implemented):
```
....                                                                     [100%]
4 passed, 11 deselected in 0.22s
```
(exit code 0)

Both captures used the re-derived `-k` filter (see Deviations below), not the plan's literal
`candidate_cannot` substring, which selects zero tests against the actual test name.

## The four refusal/reason codes, as shipped

- `AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION` — arm 1 (unrecognised value) and the fail-closed
  fifth/default arm (recognised value not currently in `ADMISSIBLE_AUTHORITY_CLASSIFICATIONS`,
  reachable only via monkeypatch).
- `AUTHORITY_REFUSED_CANDIDATE_SOURCE` — arm 2.
- `AUTHORITY_REFUSED_UNRESOLVED_SOURCE` — arm 3.
- `AUTHORITY_ADMITTED` — declared per the plan's literal list of four constants; not currently
  written into any returned dict (the admitted branch returns `refusal_reason=None` with no
  separate `reason` field, matching the plan's literal return-shape spec of exactly `admitted`,
  `refusal_reason`, `classification`, `source_path`). Kept as a named, documented constant for a
  future caller (Phase 16's row builder) that may want a positive-admission code to record
  alongside `admitted=True`.

## Task Commits

1. **Task 1: Observe and record the RED, before the gate exists** — `4f50da5bb7` (test)
2. **Task 2: Implement the admission gate, observe GREEN, and prove it is not an always-refuse
   detector** — `61aa0a3af0` (feat)

No separate plan-metadata commit in this run — STATE.md/ROADMAP.md/REQUIREMENTS.md are
orchestrator-owned per the repository overrides and are not touched by this executor.

## Files Created/Modified

- `src/hayes_verify/demo0_source_classifier.py` — added `ADMISSIBLE_AUTHORITY_CLASSIFICATIONS`,
  the four named reason constants, and `eligibility_authority_admission` (four documented arms
  plus a fail-closed default), replacing the Task 1 stand-in.
- `tests/test_demo0_source_classifier.py` — added
  `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`,
  `test_an_unresolved_source_is_refused_with_its_own_distinct_reason`,
  `test_a_published_source_is_admitted_so_the_gate_is_not_an_always_refuse_detector`,
  `test_an_unknown_classification_value_is_refused_not_admitted`,
  `test_the_admission_gate_reads_its_admissible_set_from_the_declared_constant`.
- `.planning/phases/15-authority-resolution-discovery/15-RED-OBSERVATIONS.md` — created in Task 1
  with the RED capture and placeholder GREEN section; GREEN section filled in Task 2. RED section
  and stand-in record byte-identical to Task 1's commit.

## Decisions Made

See `key-decisions` in the frontmatter — the `-k` filter re-derivation (disclosed inline in
`15-RED-OBSERVATIONS.md` itself, not only here) and the fail-closed fifth branch needed for the
declared-constant test to pass without an unhandled exception.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 / repository override 8 — measurement vs. plan-time claim] The plan's literal `-k`
filters (`candidate_cannot`) do not select the test they name**
- **Found during:** Task 1, Step B (attempting to run the mandated RED-capture command)
- **Issue:** `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` does not
  contain the contiguous substring `candidate_cannot` — the name reads
  `..._a_candidate_source_cannot_be...`, i.e. `source_cannot`, not `candidate_cannot`. Running
  `pytest -k candidate_cannot` against the file deselects all 11 (later 15) tests and pytest exits
  `5` ("no tests collected/selected") — a non-zero exit that could be misread as satisfying the
  plan's own acceptance criterion ("non-zero `PYTEST_EXIT=`"), but the named test never ran, so no
  RED was actually observed under that command.
- **Fix:** Re-derived the `-k` expression to `cannot_be_the_authority` (Task 1) and
  `"cannot_be_the_authority or admitted or refused"` (Task 2), each confirmed by direct
  measurement to select exactly the intended test(s) (`1 failed, 10 deselected` / `4 passed, 11
  deselected`). Disclosed prominently inside `15-RED-OBSERVATIONS.md` itself under "The command",
  not only in this SUMMARY, because a reader of the RED-capture record needs to know the plan's
  literal command does not reproduce it.
- **Files modified:** `.planning/phases/15-authority-resolution-discovery/15-RED-OBSERVATIONS.md`
  (disclosure only; no source or test file change caused by this deviation).
- **Verification:** both the literal and re-derived commands were run and their outputs compared;
  the literal command's `exit=5` with zero tests run is recorded alongside the re-derived
  command's genuine `1 failed`/`4 passed` results.
- **Committed in:** `4f50da5bb7` (Task 1), completed in `61aa0a3af0` (Task 2).

**2. [Rule 2 — missing correctness property, caught before commit] `eligibility_authority_admission`
needed a fifth, fail-closed default arm beyond the plan's literal four**
- **Found during:** Task 2, first run of
  `test_the_admission_gate_reads_its_admissible_set_from_the_declared_constant`
- **Issue:** The plan's four arms (unknown / `CANDIDATE` / `UNRESOLVED` / admissible-set) leave no
  explicit branch for a classification that is in `SOURCE_CLASSIFICATIONS`, is neither `CANDIDATE`
  nor `UNRESOLVED`, and is *not* in `ADMISSIBLE_AUTHORITY_CLASSIFICATIONS` — a state that cannot
  arise under the real declared constant (where it is always exactly `{PUBLISHED, ACTIVATED}`),
  but *is* deliberately reached by the plan's own mandated test, which monkeypatches the constant
  to `frozenset()` and asserts `PUBLISHED` is then refused. An initial implementation using a
  structural `raise AssertionError` backstop (mirroring `classify_source`'s own pattern) made that
  test fail with an unhandled exception instead of the required `admitted is False` assertion.
- **Fix:** Replaced the raise with a fail-closed return, reusing
  `AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION` as the reason code, documented in the function's own
  docstring as reachable only via a narrowed admissible set.
- **Files modified:** `src/hayes_verify/demo0_source_classifier.py` (same commit as Task 2, not a
  separate fix commit — caught before the task's single commit was made).
- **Verification:** `test_the_admission_gate_reads_its_admissible_set_from_the_declared_constant`
  passes; full file re-run — 15 passed, 0 failed.
- **Committed in:** `61aa0a3af0` (Task 2 commit).

---

**Total deviations:** 2, both auto-fixed/disclosed before their respective task commits under
Rules 1/2 and repository override 8. Neither affected scope, correctness, or the plan's stated
success criteria — the first is a disclosure-only correction to a broken `-k` filter (with the
genuine RED/GREEN captures still taken and recorded), and the second strengthens the gate's
fail-closed discipline rather than narrowing it.

## Confirmation: RED section not edited after Task 1

`git diff -U0 -- .planning/phases/15-authority-resolution-discovery/15-RED-OBSERVATIONS.md`
between Task 1's commit (`4f50da5bb7`) and Task 2's commit (`61aa0a3af0`) shows exactly one
changed hunk, replacing only the single placeholder line `Filled by Task 2 of this plan.` in the
"The GREEN output, verbatim" section. No line was added, removed, or altered inside "The RED
output, verbatim", "The adversary", "The command", or "What was in place when this was observed"
— all four sections Task 1 wrote are byte-identical to their Task 1 state.

## Issues Encountered

None beyond the two items above.

## Measured baseline (repository overrides item 3)

- `git status --porcelain | grep -c "^ M"` — **7** at the start of this plan, **7** after Task 1's
  commit, **7** after Task 2's commit (rose to 9 and then 10 transiently mid-task while this
  plan's own already-tracked files were edited but not yet committed — the same pattern
  `15-01-SUMMARY.md` and `15-02-SUMMARY.md` both disclosed; each task's own commit restores the
  baseline).
- `git status --porcelain | grep -c "^??"` — **255** throughout, unchanged.
- `git -C ../ems status --porcelain | wc -l` — **116**, unchanged. `../ems` was read-only for this
  plan; no write, commit, fetch, add, or working-tree change was made there.

## Self-Check

- `src/hayes_verify/demo0_source_classifier.py` — FOUND, contains `eligibility_authority_admission`
- `tests/test_demo0_source_classifier.py` — FOUND, 15 tests, 0 failed
- `.planning/phases/15-authority-resolution-discovery/15-RED-OBSERVATIONS.md` — FOUND
- Commit `4f50da5bb7` — present in `git log --oneline --all`
- Commit `61aa0a3af0` — present in `git log --oneline --all`

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

`eligibility_authority_admission` is ready for Phase 16's row builder (CTRL-03) to consume
directly rather than reimplement. `15-RED-OBSERVATIONS.md` stands as the recorded proof, per
AUTH-02/ROADMAP SC2, that the candidate-cannot-raise-eligibility control was observed to fail
before it was trusted. No blockers identified for the remainder of Phase 15.

---
*Phase: 15-authority-resolution-discovery*
*Plan: 03*
*Completed: 2026-09-10*
