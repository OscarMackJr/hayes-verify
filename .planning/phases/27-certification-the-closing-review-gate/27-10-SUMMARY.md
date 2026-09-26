---
phase: 27-certification-the-closing-review-gate
plan: 10
subsystem: testing
tags: [certification-gate, gap-closure, measurement-consistency, replay-verification, pytest]

requires:
  - phase: 27-certification-the-closing-review-gate
    provides: "27-REVIEW.md's Critical findings CR-01, CR-02, CR-03 and Warning WR-09, and the
      committed tests/test_demo1a_certification_gate_record.py this plan extends"
provides:
  - "_measurement_problems binds full_suite.failed_node_ids to the summary line's own failed
    count and distinctness (CR-01), and binds v3_0_bar to certification.suite_bar (CR-02)"
  - "_replay_output_problems: a new pure helper checking hayes_verify_origin_in_repository,
    ignored_pointers, and per-scenario reproduces/sealed/replay_exit_code/stripped-digest
    agreement (CR-03's measurement-check half)"
  - "_summary_line_problems / _summary_clauses: WR-09's clause half (unknown pytest summary-line
    clause words reported by name)"
  - "Four new tests, each RED-first against the reviewer's own reproduction shape"
affects: [27-11, 27-12, 27-14, 27-16]

tech-stack:
  added: []
  patterns:
    - "In-memory deep-copy tampering (json.loads(json.dumps(...))) to prove a check fires,
      never writing a tampered record to disk"
    - "RED stubs (G8) that model today's absence of a check with the pre-existing behaviour it
      replaces, so the RED failure is an AssertionError, never a NameError"

key-files:
  created: []
  modified:
    - tests/test_demo1a_certification_gate_record.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "expected_outside reads classification.get(n) rather than classification[n] (a defensive
    change beyond the plan's literal text) so a failed id already reported by the existing
    'not attributed' leg cannot instead raise KeyError out of the new CR-02 comparison"
  - "WR-09's clean-run half (a summary line with no failed clause) is not implemented: it would
    change what the existing _parse_summary_counts assertion and _SUMMARY_LINE_RE accept, and
    neither R27-01 nor R27-03 authorises that change (G11); disclosed and carried"

patterns-established:
  - "Per-field replay tampering via _mutated_replay(mutate): a helper that deep-copies the
    committed replay record, applies one mutation to its output dict, and recomputes
    output_sha256 to match -- isolating exactly one tampered field per assertion"

requirements-completed: [CERTIFY-03]

duration: 20min
completed: 2026-09-26
---

# Phase 27 Plan 10: CR-01/CR-02/CR-03 (measurement-check half) and WR-09 (clause half) Summary

**Closed four measurement-check gaps the Phase 27 review reproduced in memory -- an omittable
certifying failure, a self-certified v3.0 residual set, an unenforced replay origin/reproduction
check, and an unparseable clean summary line's sibling gap (unknown clause words) -- by adding
legs to the existing `_measurement_problems` helper and a new `_replay_output_problems` helper,
with zero pre-existing lines removed or changed.**

## Performance

- **Duration:** ~20 min
- **Started:** 2026-09-26T15:24:10Z
- **Completed:** 2026-09-26T15:43:48Z
- **Tasks:** 2 completed
- **Files modified:** 2

## Accomplishments

- CR-01: a certifying-suite failure can no longer be silently omitted from
  `full_suite.failed_node_ids` -- the count and distinctness of the listed ids are now checked
  against the summary line's own parsed `failed` count.
- CR-02: the "only the two D2 residuals" v3.0 bar is no longer self-certified -- `v3_0_bar`'s
  failed-id list, `v3_0_passed`, a `certification.suite_bar`-derived `passed_not_smaller`, and
  `failures_outside_the_d2_residuals` are all now bound to `certification["suite_bar"]`.
- CR-03 (measurement-check half): a replay record from a shadowed interpreter or a
  non-reproducing scenario is now rejected -- `_replay_output_problems` checks
  `hayes_verify_origin_in_repository`, `ignored_pointers`, and, per scenario, `reproduces`,
  `sealed`, `replay_exit_code`'s shape, and the stripped-digest agreement against a fresh strip
  of the committed golden.
- WR-09 (clause half): an `error`, `xfailed`, `xpassed` or `deselected` clause in a certifying
  summary line is now reported by name, rather than passing unremarked.
- Every one of the four new tests failed first, on the reviewer's own in-memory reproduction
  shape (RED), before the corresponding legs were added (GREEN).

## Task Commits

Each task was committed atomically:

1. **Task 1: RED -- four failing controls in the reviewer's reproduction shape** -
   `713cef508a` (test)
2. **Task 2: GREEN -- the measurement and replay checks bind what the reviewer showed they did
   not, by additions only** - `6ea5bca315` (test)

**Plan metadata:** none committed by this executor (H3: tracking is the orchestrator's, by
hand; STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched).

## RED, verbatim

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_demo1a_certification_gate_record.py`

Summary line: `4 failed, 30 passed in 3.20s`

First `E ` assertion line of each failing test:

- `test_the_measurement_check_fires_on_an_omitted_certifying_failure`: `E       AssertionError: []`
- `test_the_measurement_check_fires_on_a_self_supplied_residual_set`: `E       AssertionError: []`
- `test_the_replay_output_check_fires_on_a_shadowed_or_non_reproducing_output`:
  `E       AssertionError: assert [] != []`
- `test_the_summary_line_grammar_flags_unknown_clauses`:
  `E           AssertionError: 1 failed, 2 passed, 1 error in 3.00s`

Every failure was an `AssertionError` on the tampered/stub input, never a `NameError` (G8).

## GREEN, verbatim

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_demo1a_certification_gate_record.py`

Summary line: `34 passed in 3.18s`

Combined verification command: `./.venv/Scripts/python.exe -m pytest -q -p
tests.aa4_suite_netblock tests/test_demo1a_certification_gate_record.py
tests/test_demo1a_phase_governance.py tests/test_demo1a_phase27_governance.py
tests/test_lint_line_length_regression.py`

Summary line: `58 passed in 21.84s` (34 + 8 + 8 + 8; 0 failed in every file).

Numstat against `27-10 BASE` (`961711d5d29628f3f0d7898e0069882bbddfd3e1`), taken after the Task 2
commit: `git diff --numstat 961711d5d29628f3f0d7898e0069882bbddfd3e1 HEAD --
tests/test_demo1a_certification_gate_record.py` -> `281   0
tests/test_demo1a_certification_gate_record.py` -- **0 deleted**.

Sanity check: `./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import
test_demo1a_certification_gate_record as g; print(g._measurement_problems(g._measurement(),
g._certification()), g._replay_output_problems(g._measurement()['replay']))"` -> `[] []`: the
committed measurement is unchanged and passes every new check.

## Each 27-REVIEW.md repro, reported after this plan

- **CR-01** (a certifying failure omitted; `_measurement_problems == []` before this plan): now
  reported. The reviewer's hidden-failure shape produces `failed_node_ids has 2 ids (2 distinct);
  summary says 3 failed`.
- **CR-02** (the v3.0 bar self-certified; `_measurement_problems == []` before this plan): now
  reported. The widened / zeroed / cleared legs each produce a problem naming
  `v3_0_failed_node_ids`, `v3_0_passed` and `failures_outside_the_d2_residuals` respectively.
- **CR-03** (a shadowed/non-reproducing replay output; every assertion of the digest test held
  before this plan): now reported. The reviewer's shadow shape (origin `false`; scenario 0
  `reproduces=false`, `replayed_stripped_sha256="0"*64`, `replay_exit_code=3`, `sealed=false`) is
  non-empty under `_replay_output_problems`, and the digest test now also asserts
  `_replay_output_problems(replay) == []` over the committed replay.
- **WR-09** (clause half; an `error`/`xfailed`/`xpassed`/`deselected` clause passing unremarked):
  now reported, naming the clause word, via `_summary_line_problems`.

## Files Created/Modified

- `tests/test_demo1a_certification_gate_record.py` - four new tests; `_replay_output_problems`,
  `_mutated_replay`, `_summary_clauses`, `_summary_line_problems` added; CR-01/CR-02 legs and the
  WR-09 clause-half leg inserted into `_measurement_problems`; one inserted assertion line in the
  pre-existing digest test. Net new test count: 4 (30 -> 34).
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - two
  append-only sections: `## 27-10 Task 1 -- measurement-check Criticals, RED` and
  `## 27-10 Task 2 -- measurement-check Criticals, GREEN`.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `expected_outside` reads `classification.get(n)` rather than
`classification[n]`**
- **Found during:** Task 2 (writing the CR-02 `failures_outside_the_d2_residuals` leg)
- **Issue:** The plan's literal spec (`[classification[n] for n in failed_node_ids if n not in
  v3_0_failed]`) indexes `classification` directly. A failed id absent from
  `failure_classification` -- already reported by the existing "not attributed" leg earlier in
  the same function -- would raise an uncaught `KeyError` out of this new comparison instead of
  contributing a normal `problems` entry, on any tampered or malformed record where the missing
  id is not also a `v3_0_failed` id.
- **Fix:** `classification.get(n)` (returns `None` for a missing id, which then simply fails the
  equality comparison and is reported as a normal problem).
- **Verification:** `test_the_measurement_check_fires_on_a_planted_inconsistency`'s
  `unattributed` variant (which pops an arbitrary classification entry) still passes; its popped
  victim happens to be a `v3_0_failed` id in the committed record, so `classification[n]` would
  not have raised for that specific input either -- but the `.get` form is unconditionally safe,
  where `classification[n]` was not.
- **Files modified:** `tests/test_demo1a_certification_gate_record.py`
- **Commit:** `6ea5bca315`

Every other line of the plan's `<action>` text was implemented as written; no other deviation.

## Authentication Gates

None.

## Known Stubs

None. Both RED-phase stubs (`_replay_output_problems`, `_summary_line_problems`) were replaced
with their full implementations in Task 2, per the plan's own design (G8).

## Threat Flags

None. This plan's changes are additive legs inside an existing test file's pure helpers; no new
network endpoint, auth path, file-access pattern, or schema change at a trust boundary was
introduced. The threat register in `27-10-PLAN.md` (T-27-69..T-27-72) covers exactly this
surface.

## Denied Commands

None encountered. No bare `python`, no forbidden git verb, no `--basetemp`, no repo-wide ruff,
and no state/roadmap/requirements/phase helper was invoked.

## Self-Check: PASSED

- `tests/test_demo1a_certification_gate_record.py` exists and contains `_replay_output_problems`:
  confirmed by grep during editing and by the passing test run.
- Commit `713cef508a` found in `git log --oneline --all`.
- Commit `6ea5bca315` found in `git log --oneline --all`.
- Final porcelain count: `265` (matches the plan's start-of-dispatch baseline).
- `evidence/` absent at plan end.
- No `.venv` interpreter process running at plan end.
