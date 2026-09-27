---
phase: 27-certification-the-closing-review-gate
plan: 20
subsystem: testing
tags: [certification, gap-closure, gc3-wr-01, gc3-wr-02, t-27-129, demo1a, r27-01, d27-13]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-19)
    provides: the strict ledger/prediction/outcome helpers (_strict_ledger_binding_problems,
      _strict_prediction_text_problems, _prediction_outcome_problems) this plan runs beside,
      never edits, and the committed measurement record and ledger sections this plan binds to
provides:
  - "GC3-WR-02 closed and T-27-129's D27-13 half superseded by T-27-139: a new pure helper
    _timeout_admission_problems caps DI-26-06-TIMEOUT admissions at the pre-registered two,
    confines each to tests/test_demo0_terminal_determinism.py::, and requires the D27-13 rerun
    (command/summary_line/exit_line) whenever at least one admission exists"
  - "GC3-WR-01 closed: a new helper _head_at_task1_parent_problems shape-checks
    preconditions.prediction_commit and preconditions.head_at_task1 as 40-hex before any git
    call, then requires head_at_task1 == git rev-parse --verify <prediction_commit>^ via the new
    read-only wrapper _git_rev_parse_parent"
  - "Both new checks are additive: 0 deleted against 27-20 BASE in the gate-record file;
    _prediction_outcome_problems is not edited and tests/test_demo1a_phase27_governance.py is
    untouched"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Add, never alter (design decision 1): the reviewer's own fix for GC3-WR-02 edits
      _prediction_outcome_problems and 27-19's positive-control leg. This plan leaves both
      byte-identical and adds a sibling helper that runs beside it in its own tests, so G11's
      deleted count stays 0 with no judgement call. _prediction_outcome_problems alone still
      admits any count; the new helper is the effective cap."
    - "Shape-check before git argv (T-1-11): both preconditions.prediction_commit and
      preconditions.head_at_task1 are validated against _HEX40_RE.fullmatch before either
      reaches _git_rev_parse_parent's subprocess.run argv; any shape failure returns without
      calling git at all."

key-files:
  created: []
  modified:
    - tests/test_demo1a_certification_gate_record.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "Add, never alter (G11): _prediction_outcome_problems and 27-19's positive-control leg remain
    byte-identical and their own tests still pass; _timeout_admission_problems supersedes the
    unbounded D27-13 admission in effect only, never in text -- a reader of the file must still
    know the new helper is the effective cap (design decision 1's disclosed consequence)."
  - "Honest limit, no proof claim (design decision 4): a timeout_rerun whose three fields are
    non-empty and whose command names the determinism file is accepted; the rerun's own output is
    not in the repository, so no committed comparison can prove the fields came from a real run
    (T-27-146). Recorded as a limit, never as a proof."
  - "The cap of two is bound to the ledger's own D27-13 note at the record's own
    prediction_commit by a holding-test assertion, not merely asserted in prose
    (test_the_timeout_admissions_hold_on_the_committed_record)."

requirements-completed: [CERTIFY-03]

# Metrics
duration: ~19min
completed: 2026-09-26
---

# Phase 27 Plan 20: Timeout-Admission Cap (T-27-129 -> T-27-139) and head_at_task1 Parent Binding

**Two new pure/read-only-git helpers (`_timeout_admission_problems`, `_head_at_task1_parent_problems`)
close GC3-WR-02 (superseding T-27-129's open D27-13 half as T-27-139) and GC3-WR-01, entirely by
addition -- `0` deleted in the gate-record file against `27-20 BASE`, `_prediction_outcome_problems`
untouched, `tests/test_demo1a_phase27_governance.py` untouched.**

## Performance

- **Duration:** ~19 min (HEAD at dispatch `ac6149cc6f`, 27-20 BASE timestamp
  2026-09-27T02:27:22Z; final task commit `59338afe8f` at 2026-09-27T02:46:07Z)
- **Started:** 2026-09-26 (dispatch), executed 2026-09-27 (UTC)
- **Completed:** 2026-09-27
- **Tasks:** 2
- **Files modified:** 2 (plus this SUMMARY)

## Accomplishments

### Task 1 -- RED: four tests in the reviewer's shapes, the two new checks stubbed

Measured, before writing anything: `git rev-parse --verify 4e5478e136bf5f4bcd0e60bc6396e894742c86a1^`
-> `ca2b3d18f2c4b96a795ce3a93a02abe13abfd6c3`, exactly equal to the committed record's own
`preconditions.head_at_task1` and to the planner's own figure. `git rev-parse --verify
c04c2bee21ea13ce853532ffe6af5542fbebf4fd^` and `git rev-parse --verify
6c51f98742186ed7d134754932f62792c5c509b0^` each exit `128` (`error: object <id> is a blob, not a
commit`), confirming `_git_rev_parse_parent` raises `subprocess.CalledProcessError` on a blob id,
as design decision 4 requires. No disagreement with `<measured_ground_truth>` anywhere.

Appended, additions only, after the file's then-current last line (4587 at `27-20 BASE`): the
27-20 banner; two constants (`_D27_13_TIMEOUT_PREFIX`, `_D27_13_MAX_TIMEOUT_ADMISSIONS`);
`_git_rev_parse_parent` in full (a read-only wrapper, not a check); two RED stubs
(`_timeout_admission_problems`, `_head_at_task1_parent_problems`), each `return []`; four new
tests to `tests/test_demo1a_certification_gate_record.py`. No import added.

**RED, verbatim:**

    2 failed, 90 passed in 36.31s
    EXIT=1

-- **exactly the plan's pre-registered figure.** The two failures, each an `AssertionError` on the
RED stub's `return []`:

    FAILED tests/test_demo1a_certification_gate_record.py::test_the_timeout_admission_check_caps_two_requires_the_prefix_and_the_rerun
    E       AssertionError: []
    E       assert 0 == 2

    FAILED tests/test_demo1a_certification_gate_record.py::test_the_head_at_task1_check_fires_on_a_non_parent_commit_or_an_unvalidated_value
    E       AssertionError: []
    E       assert 0 == 1

Per file: gate-record `64` collected, `62 passed, 2 failed` (60 existing plus the two holding
tests, which pass on the stubs); `12`, `8` and `8` passed in the other three files, `0` failed.

**Numstat (G11), taken before the commit:** `git diff --numstat -- tests/test_demo1a_certification_gate_record.py` -> `294	0`. `.planning/.../27-RED-OBSERVATIONS.md` -> `67	0`. Both `0` deleted.

### Task 2 -- GREEN: the two checks, by replacing only this plan's two stub bodies

Implemented design decisions 3 and 4 in full, replacing only the two stub bodies (and their stub
docstrings) Task 1 added. No line present at `27-20 BASE` (`ac6149cc6f67005126d37b3a3f384f7eec4ee7c7`)
was touched; `_prediction_outcome_problems` was not edited; no import added.

**GREEN, verbatim:**

    92 passed in 38.20s
    EXIT=0

-- **exactly the plan's pre-registered figure.** Per file: gate-record `64`, governance `12`, and
`8`/`8` for the other two, `0` failed.

**Pinned print check:**

    ./.venv/Scripts/python.exe -c "import sys; sys.path[:0] = ['tests', 'src']; import test_demo1a_certification_gate_record as g; m = g._measurement(); print(g._timeout_admission_problems(m), g._head_at_task1_parent_problems(m))"

-> `[] []`.

**Confirm script (`p2720_confirm.py`, session scratchpad), executor-measured, matching every
figure in the plan's own `<measured_ground_truth>` exactly:**

| Leg | `_timeout_admission_problems` | `_prediction_outcome_problems` | `_measurement_problems` |
|---|---|---|---|
| N-G2 (k=5, `timeout_rerun=None`) | 2 (`...exceed the pre-registered two`, `...timeout_rerun None is not recorded (D27-13)`) | `[]` | `[]` |
| k=3, full rerun | 1 (`...exceed the pre-registered two`) | `[]` | `[]` |
| k=5, full rerun | 1 (`...exceed the pre-registered two`) | `[]` | `[]` |
| k=1, `timeout_rerun=None` | 1 (`timeout_rerun None is not recorded (D27-13)`) | `[]` | `[]` |
| k=2, `timeout_rerun=None` | 1 (same) | `[]` | `[]` |
| k=1, full rerun (positive control) | `[]` | `[]` | `[]` |
| k=2, full rerun (positive control) | `[]` | `[]` | `[]` |

For each of the three `head_at_task1` values (the superseded pre-fix commit f8d913d32d, the
re-certifying commit 11fbac04aa, and a blob id), `_strict_prediction_text_problems` stayed `[]`
while `_head_at_task1_parent_problems` reported exactly one problem each
(`head_at_task1 '<value>' != prediction_commit^ 'ca2b3d18f2c4b96a795ce3a93a02abe13abfd6c3'`).
This is exactly the defect at HEAD the plan describes: the 27-19 whole-span check cannot bind
`head_at_task1`, since the `## 27-15 Task 1` section carries all three values as spans of its own
prediction text.

**T-27-129's shape, confirmed still reported after GREEN.** The reviewer's own `gc4_repro_b.py`
N-G2 shape (five planted `DI-26-06-TIMEOUT` failures, counts adjusted to match, `timeout_rerun =
None`) still passes `_prediction_outcome_problems` and `_measurement_problems` unchanged (`[]`,
`[]` -- the pre-existing defect, still present because neither function was edited), but now
fails `_timeout_admission_problems` with two named problems. `27-SECURITY.md` itself is not
edited (out of scope for this plan); a later audit re-reads it and finds the D27-13 half of
T-27-129 superseded in effect by T-27-139, named test and all.

**Numstat against `27-20 BASE`, taken after the GREEN commit:**

    git diff --numstat ac6149cc6f67005126d37b3a3f384f7eec4ee7c7 cce50ed201ab64a1f64f60bc037a1d5d1e95761f -- tests/test_demo1a_certification_gate_record.py tests/test_demo1a_phase27_governance.py

->

    382	0	tests/test_demo1a_certification_gate_record.py

`0` deleted. The governance file prints no line, because it is untouched -- R27-01/G11 satisfied
for the whole plan.

**Frozen-record check:** `git diff --quiet ac6149cc6f67005126d37b3a3f384f7eec4ee7c7 HEAD -- docs
tests/test_demo1a_phase27_governance.py .planning/phases/27-certification-the-closing-review-gate/27-CLOSE-RULINGS.md
.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md
.planning/phases/27-certification-the-closing-review-gate/27-SECURITY.md; echo "EXIT=$?"` ->
`EXIT=0`. Porcelain `265` at start and end. `evidence/` absent throughout. No CR byte in either
edited file. No stray python process running at any check.

**Honest limit (no proof claim), design decision 4's, in full.** A `timeout_rerun` whose three
fields are non-empty and whose command names the determinism file is accepted by
`_timeout_admission_problems`; the rerun's own output is not committed anywhere in this
repository, so no committed comparison can prove the fields came from a real run. The committed
record has zero admissions and `timeout_rerun` null, and no live run is authorised this
milestone (CLAUDE.md § Scope). This is recorded here as a limit, never as a proof -- tracked as
T-27-146 (`accept`, threat register).

## Task Commits

Each task was committed atomically:

1. **Task 1: RED timeout-admission cap and head_at_task1 parent controls** - `78f84701a3` (test)
2. **Task 2: GREEN timeout-admission cap (T-27-129) and head_at_task1 parent binding** - `cce50ed201` (test)
2a. **Task 2 follow-up: numstat confirms 0 deleted** - `59338afe8f` (docs, ledger only)

**SUMMARY commit:** committed separately, alone -- this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md/27-SECURITY.md/27-CHECKPOINT-DEMO1B-GATE.md/
27-REVIEW-PACKET.md/27-CLOSE-RULINGS.md/docs/src/schemas updates and every `gsd-sdk`
state/roadmap/requirements/phase helper call.

## Files Created/Modified

- `tests/test_demo1a_certification_gate_record.py` -- `_D27_13_TIMEOUT_PREFIX`,
  `_D27_13_MAX_TIMEOUT_ADMISSIONS`, `_git_rev_parse_parent`, `_timeout_admission_problems`,
  `_head_at_task1_parent_problems`; four new tests. `0` deleted against `27-20 BASE`.
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` -- two new
  sections (`## 27-20 Task 1`, `## 27-20 Task 2`) plus the Task 2 follow-up subsection,
  append-only.

## Decisions Made

See key-decisions above: additive supersession rather than editing `_prediction_outcome_problems`
(design decision 1, keeps every existing function/test byte-identical); shape-checking both
`prediction_commit` and `head_at_task1` before either reaches a git argv (design decision 4,
T-1-11); the D27-13 cap bound to the ledger's own note by a holding-test assertion rather than
typed into the test as a bare literal.

## Deviations from Plan

### Auto-fixed Issues

None -- both design decisions and all four tests were implemented to the plan's own `<behavior>`
spec; the pre-registered RED (`2 failed, 90 passed`) and GREEN (`92 passed`) figures matched
exactly on the first run, with no test adjusted to fit. The one operational correction made
during execution was to this session's own background-verify invocation (the first RED run was
launched via `nohup ... &` without an inline `echo "EXIT=$?"`, so a later, unrelated shell's `$?`
was mistakenly appended to the output file). This was caught before it was recorded in the
ledger, the erroneous line was never committed, and the RED command was re-run once, correctly,
producing the identical `2 failed, 90 passed` figure with `EXIT=1` captured inline. This is a
process correction to this execution session, not a deviation from the plan's own tasks, and
nothing in the committed ledger or test file reflects the mistaken run.

## Issues Encountered

None beyond the background-verify correction noted above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

GC3-WR-02 is closed and T-27-129's open D27-13 half is superseded by T-27-139, named test and
all: the D27-13 admission is now capped at the pre-registered two, confined to the determinism
file, and requires the recorded rerun. GC3-WR-01 is closed: `head_at_task1` must be git's own
parent of `prediction_commit`. Both by addition, each proven by a control that failed first.
Nothing under `docs/`, `27-CLOSE-RULINGS.md`, `27-CHECKPOINT-DEMO1B-GATE.md`, `27-SECURITY.md`, or
`tests/test_demo1a_phase27_governance.py` changed.

## Carried

Disclosed and not implemented, per this plan's own `<output>` spec. None of these is re-ruled,
authored, or inferred here -- each is a verbatim carry-forward:

- **`_prediction_outcome_problems` itself still admits an unbounded count.** Not edited by this
  plan (design decision 1); superseded in effect only by the new `_timeout_admission_problems`,
  which runs beside it in its own tests. A reader of the file must still know the new helper is
  the effective D27-13 cap.
- **27-19's own D27-13 positive-control leg keeps `timeout_rerun` null.** Unchanged; that leg
  tests `_prediction_outcome_problems`'s own (still-unbounded) admission path, not the new cap.
- **GC3-IN-01 and the other round-4 info items** (`27-REVIEW-GAPCLOSURE-3.md`), unchanged.
- **GC2-WR-03, flagged for the developer**, unchanged, no recommendation, no change: the
  `autocrlf="false"` leg of `test_the_pinned_demo0_check_holds_under_a_fresh_index_and_is_load_bearing`
  holds only because one working-tree copy is CRLF.
- **Everything 27-19-SUMMARY.md § Carried lists**, unchanged in full: GC2-IN-01 in the 27-18
  provenance helper; GC2-IN-02 and GC2-IN-03; `expected_passed_not_smaller` left unbound; the
  27-18 helpers' own weak (substring-test) legs, superseded in effect only by the 27-19 strict
  helpers; round-1 IN-01..IN-05 and IN-07; WR-09's clean-run half; WR-08's ambient
  `test_no_demo0_artifact_has_changed_since_v3_0`; GC-IN-04, GC-IN-05, GC-IN-06, GC-IN-08; and the
  quoted, unrecommended GC-IN-03/GC-IN-07 developer observations.
- **T-27-146 (accept, this plan's own threat register).** A `timeout_rerun` whose three fields
  are non-empty and whose command names the determinism file is accepted, with no committed proof
  that a real run produced it -- disclosed above as an honest limit, never a proof claim.

## Threat Flags

None beyond this plan's own threat register (T-27-139 through T-27-147, all disposed in
27-20-PLAN.md's `<threat_model>`). Every new function is a pure helper
(`_timeout_admission_problems`) or a read-only-git wrapper (`_git_rev_parse_parent`,
`_head_at_task1_parent_problems`) applied to already-committed records or shape-validated string
values; no new network endpoint, auth path, or schema change at a trust boundary is introduced.

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_certification_gate_record.py` (`def _timeout_admission_problems`
  present, real body, not the RED stub)
- FOUND: `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`
  (`## 27-20 Task 2` present)
- FOUND commit `78f84701a3` (Task 1, RED)
- FOUND commit `cce50ed201` (Task 2, GREEN)
- FOUND commit `59338afe8f` (Task 2 follow-up, numstat)

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-27*
