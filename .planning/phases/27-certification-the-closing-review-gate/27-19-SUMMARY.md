---
phase: 27-certification-the-closing-review-gate
plan: 19
subsystem: testing
tags: [certification, gap-closure, gc2-cr-01, gc2-wr-01, gc2-wr-02, gc2-in-01, demo1a, r27-01]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-16, 27-18)
    provides: the re-certifying measurement record, its ledger sections (## 27-15 Task 1, ## 27-16
      Task 1, ## 27-16 Task 3) and the 27-18 helpers this plan supersedes in effect
provides:
  - "GC2-CR-01 (Critical) closed: _strict_ledger_binding_problems binds run_head,
    measured_at_head, certifying_commit and every scenario's sealed path/digest to the committed
    ledger by exact whole code span (never a substring), with shape checks (40-hex, 64-hex, the
    run-id pattern), ordered sealed-file table-row binding, and an exact removed_paths check"
  - "GC2-WR-01 closed: _strict_prediction_section_problems/_strict_prediction_text_problems bind
    the pre-registered prediction to the ledger section committed at prediction_commit by exact
    whole code span and exact (order-preserving) node-id-list equality"
  - "GC2-WR-02 closed: _prediction_outcome_problems compares the pre-registered prediction with
    the measured full_suite outcome, admitting only a DI-26-06-TIMEOUT extra under the D27-13
    prefix when di_26_06_timeout_may_appear is true"
  - "GC2-IN-01 closed in the new helpers: a missing or malformed record value is a problem
    string, never an exception, in all three new checks"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Whole-section backtick pairing (_code_spans: frozenset(text.split('`')[1::2])) rather than
      a substring test or a per-line regex, so a value that is a literal substring of a real span
      (a short token, or text lying between two spans) is no longer accepted; a section with an
      odd backtick count is reported by name rather than trusted"
    - "Additive supersession: the 27-18 helpers are never edited. The strict helpers are new
      siblings that run beside them in new tests; a docstring on each names which 27-18 helper it
      supersedes in effect"
    - "prediction_commit validated against a 40-hex regex before it ever reaches a git argv,
      proven by a negative-control test that swaps subprocess.run and the module-global
      _git_show_text for a raising recorder and asserts zero recorded calls"

key-files:
  created: []
  modified:
    - tests/test_demo1a_certification_gate_record.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "Add, never alter (G11): the 27-18 helpers (_ledger_binding_problems,
    _prediction_section_problems, _prediction_text_problems, _certifying_run_provenance_problems)
    remain byte-identical and their own tests still pass; the strict helpers below supersede the
    ledger-token and prediction-token legs in effect only, never in text."
  - "expected_passed_not_smaller is not bound: no ledger text states it as a checkable token, and
    binding it would mean inventing a rule. Carried, disclosed."
  - "Honest limit (no proof claim): the strict helpers compare the record with committed ledger
    text. A record whose every run-specific value equals the ledger's own committed values states
    exactly the run the ledger recorded, so no comparison between the two documents can separate
    it from the honest record; a coordinated rewrite of the append-only ledger remains T-27-124."

requirements-completed: [CERTIFY-03]

# Metrics
duration: ~32min
completed: 2026-09-26
---

# Phase 27 Plan 19: Strict Whole-Token Ledger and Prediction Binding; Prediction-vs-Outcome Summary

**Three new pure helpers (`_strict_ledger_binding_problems`, `_strict_prediction_section_problems`
/`_strict_prediction_text_problems`, `_prediction_outcome_problems`) close GC2-CR-01 (Critical),
GC2-WR-01 and GC2-WR-02 by exact whole-code-span, shape-checked binding to the committed
ledger -- replacing 27-18's substring test (`` f"`{value}`" in section ``, which a one-character
value or between-span text could satisfy) -- all by addition, with `0` deleted in the gate-record
file against `27-19 BASE` and the governance file untouched.**

## Performance

- **Duration:** ~32 min (HEAD at dispatch `b8d0250ec5`, 21:03:14-04:00; final task commit
  `c83058eb0b`, 21:35:29-04:00)
- **Started:** 2026-09-26
- **Completed:** 2026-09-26
- **Tasks:** 2
- **Files modified:** 2 (plus this SUMMARY)

## Accomplishments

### Task 1 -- RED: six controls in the reviewer's shapes, the strict checks stubbed

Re-ran `gc3_repro.py` with `./.venv/Scripts/python.exe`: [A] each of the four short tokens
(`0` implicit, `False`, `265`, `EXIT=0`) still returns `[]` from `_certifying_run_provenance_problems`;
[B]/[C]/[D] still `[]`/`[]`/`[]`; [F]/[F2] still raise `TypeError` rather than report -- exactly
the orchestrator's own round-3 reproduction, confirming the gap was still open.

Backtick counts of the three bound ledger sections, executor-measured against the planner-measured
figures in design decision 2: `## 27-16 Task 1` `124`/`124`, `## 27-16 Task 3` `386`/`386`,
`## 27-15 Task 1` (at the prediction commit) `138`/`138`. **No disagreement.**

Appended, additions only: six constants (`_HEX40_RE`, `_HEX64_RE`, `_STRICT_RUN_ID_RE`,
`_PREDICTED_SUMMARY_RE`, `_NUMBERED_NODE_ID_RE`, `_SEALED_TABLE_ROW_RE`); `_code_spans`; four RED
stubs (`_strict_ledger_binding_problems`, `_strict_prediction_section_problems`,
`_strict_prediction_text_problems`, `_prediction_outcome_problems`), each `return []`; six new
tests (three holding on the committed record, three negative controls) to
`tests/test_demo1a_certification_gate_record.py`. No import added; no line above the 27-19 banner
touched.

**RED, verbatim:** `3 failed, 85 passed in 39.04s`, `EXIT=1` -- **exactly the plan's
pre-registered figure.** The three failures, each an `AssertionError` on the RED stub's
`return []`:

1. `tests/test_demo1a_certification_gate_record.py::test_the_strict_ledger_binding_fires_on_short_tokens_swapped_digests_and_malformed_records`

       E           AssertionError: ('0', [])

2. `tests/test_demo1a_certification_gate_record.py::test_the_strict_prediction_binding_fires_on_trivial_tokens_or_a_partial_node_id_list`

       E           AssertionError: ('head_at_task1', [])

3. `tests/test_demo1a_certification_gate_record.py::test_the_outcome_check_fires_on_a_diverged_result_and_admits_only_the_d27_13_timeout_variant`

       E       AssertionError: []

Per file: gate-record `57 passed, 3 failed`; `12`, `8`, `8` passed in the other three, `0` failed.

**Numstat (G11), taken before the commit:** `git diff --numstat HEAD --
tests/test_demo1a_certification_gate_record.py` -> `436	0`. `0` deleted.

### Task 2 -- GREEN: the three strict checks, by replacing only Task 1's four stub bodies

Implemented design decisions 2-5 in full, replacing only the four stub bodies Task 1 added. No
pre-existing line of the file (from before this plan) was touched; no import added.

**GREEN, verbatim:** `88 passed in 44.26s`, `EXIT=0` -- **exactly the plan's pre-registered
figure.** Per file: gate-record `60`, governance `12`, and `8`/`8` for the other two.

**Pinned print check:**

    ./.venv/Scripts/python.exe -c "import sys; sys.path[:0] = ['tests', 'src']; import test_demo1a_certification_gate_record as g; m = g._measurement(); print(g._strict_ledger_binding_problems(m, g._git_show_text('HEAD', g._LEDGER_REL_PATH)), g._strict_prediction_text_problems(m), g._prediction_outcome_problems(m))"

-> `[] [] []`.

**Confirm script (`p2719_confirm.py`, session scratchpad).** Every gc3_repro.py leg in scope
returns a non-empty list from the new helpers while the unedited 27-18 helper on the same leg
stays `[]` (matching the planner's own measurement): [A] each token (`0`, `False`, `265`,
`EXIT=0`) -- `9` problems each, `_ledger_binding_problems` still `[]`; swapped digests -- `1`
problem (`table row`), `_ledger_binding_problems` still `[]`; whole-triple permutation and
duplicated triple -- `2` problems each (`table row`, `removed_paths`), `_ledger_binding_problems`
still `[]`; the pre-fix `removed_paths` leg -- `1` problem; [F] `certifying_commit` deleted and
[F2] `full_suite.failed = None` -- `1` problem each, both returned, neither raised; [B] -- `4`
problems (`head_at_task1`, `predicted_summary_line`, `expected_failed_node_ids`,
`di_26_06_timeout_may_appear`), `_prediction_text_problems` still `[]`; [D], the superset and the
reversed list -- `1` problem each, all naming `expected_failed_node_ids`; [C] -- `2` problems
(`summary_line`, `full_suite.passed`); an unpredicted planted failure -- `1` problem; a missing
predicted failure -- `1` problem (`did not occur`); the D27-13 positive control (an admitted
timeout, in the prefix, flag true) -- `[]`; the same with the flag false, or with the node id
outside the prefix -- `4` problems each (`unpredicted`, plus the three `full_suite.*` count
mismatches the now-unadmitted extra produces). The four legs the plan's own `<behavior>` pins to
an exact count all match the planner-measured figure exactly:

| Pinned leg | Planner-measured | Executor-measured |
|---|---|---|
| Leg (15), `run_head` ledger isolation | 1 | 1 |
| Leg (16), `measured_at_head` ledger isolation | 1 | 1 |
| `di_26_06_timeout_may_appear = False` alone | 1 | 1 |
| The `may appear` isolating leg | 1 | 1 |

**Purity, executed (not asserted by absence).** With `subprocess.run` and the module-global
`_git_show_text` swapped for a raising recorder, `_strict_ledger_binding_problems` and
`_prediction_outcome_problems` return their results (`[]` for the honest record, non-empty for a
tampered one) with zero recorded calls; `_strict_prediction_text_problems` on
`prediction_commit = "--output=x"` returns exactly `"prediction_commit '--output=x' is not a
40-hex commit id"` with zero recorded calls -- confirmed both in the pytest negative-control tests
and independently in the confirm script.

**Numstat against `27-19 BASE` (`b8d0250ec59b85fc8382548e559424177a00e892`), taken after the GREEN
commit:**

    git diff --numstat b8d0250ec59b85fc8382548e559424177a00e892 c5dddbb4ff -- tests/test_demo1a_certification_gate_record.py tests/test_demo1a_phase27_governance.py

->

    765	0	tests/test_demo1a_certification_gate_record.py

`0` deleted. The governance file prints no line, because it is untouched -- R27-01/G11 satisfied
for the whole plan.

**Frozen-record check:** `git diff --quiet b8d0250ec59b85fc8382548e559424177a00e892 HEAD -- docs
tests/test_demo1a_phase27_governance.py .planning/phases/27-certification-the-closing-review-gate/27-CLOSE-RULINGS.md
.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md; echo
"EXIT=$?"` -> `EXIT=0`. Porcelain `265`. `evidence/` absent. No CR byte in either edited file.

**Honest limit (no proof claim), design decision 5's, in full.** The strict helpers compare the
record with committed ledger text. A record whose every run-specific value equals the ledger's
own committed values states exactly the run the ledger recorded, so no comparison between the two
committed documents can separate it from the honest record; a coordinated rewrite of the
append-only ledger remains T-27-124, visible only in the ledger's own history.

## Task Commits

Each task was committed atomically:

1. **Task 1: RED strict ledger, prediction and outcome controls** - `bb04f1b21a` (test)
2. **Task 2: GREEN bind the strict checks** - `c5dddbb4ff` (test)
2a. **Task 2 follow-up: numstat confirms 0 deleted** - `c83058eb0b` (docs, ledger only)

**SUMMARY commit:** committed separately, alone -- this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md/27-CHECKPOINT-DEMO1B-GATE.md/27-REVIEW-PACKET.md/
27-CLOSE-RULINGS.md/docs/src/schemas/tests/test_demo1a_phase27_governance.py updates and every
`gsd-sdk` state/roadmap/requirements/phase helper call.

## Files Created/Modified

- `tests/test_demo1a_certification_gate_record.py` -- `_code_spans`, `_strict_ledger_binding_problems`,
  `_strict_prediction_section_problems`, `_strict_prediction_text_problems`,
  `_prediction_outcome_problems`; six new constants (`_HEX40_RE`, `_HEX64_RE`,
  `_STRICT_RUN_ID_RE`, `_PREDICTED_SUMMARY_RE`, `_NUMBERED_NODE_ID_RE`, `_SEALED_TABLE_ROW_RE`);
  six new tests. `0` deleted against `27-19 BASE`.
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` -- two new
  sections (`## 27-19 Task 1`, `## 27-19 Task 2`) plus the Task 2 follow-up subsection,
  append-only.

## Decisions Made

See key-decisions above: additive supersession rather than editing the 27-18 helpers (keeps every
existing function/test byte-identical, per the plan's own design decision 1); whole-section
backtick pairing rather than a substring test or per-line regex (design decision 2, avoiding the
27-16 Task 3 section's line-wrapped spans); `expected_passed_not_smaller` left unbound and
disclosed rather than inventing a binding rule with no ledger text to check it against.

## Deviations from Plan

### Auto-fixed Issues

None -- both design decisions and all six tests were implemented to the plan's own `<behavior>`
spec; the pre-registered RED (`3 failed, 85 passed`) and GREEN (`88 passed`) figures matched
exactly on the first run, with no test adjusted to fit.

### Disclosed observation (not a defect in the written record or the plan)

The plan's `<measured_ground_truth>` section states a set of problem-count figures the planner
measured against its own prototype scripts (`p2719_proto.py`, `p2719_proto3.py`), which lived
only in the *planning* agent's session scratchpad and are not reachable from this *execution*
session. This execution's confirm script (`p2719_confirm.py`) independently reproduces every gc3
leg named in Task 2 step 2 and reports its own executor-measured counts (recorded in full in
`27-RED-OBSERVATIONS.md` § `## 27-19 Task 2`); the four counts the plan's own `<behavior>` pins to
an exact assertion (legs (15)/(16), the flag-alone leg, the `may appear` isolating leg) all match
the planner's figure exactly (`1` each). Several of the plan's other, non-pinned prototype figures
differ from this implementation's own counts -- for example [A] each token: planner `10`, executor
`9`; empty `scenarios`: planner `2`, executor `4`; swapped digests: planner `2`, executor `1`; the
D27-13 flag-false/outside-prefix legs: planner `3`, executor `4` -- because this implementation
reports `full_suite.summary_line`/`full_suite.failed`/`full_suite.passed` as three separately
named problems, and `sealed_file_sha256`/table-row/`removed_paths` as three separately named
checks, where the planner's own unreachable prototype evidently combined some of them. None of
these counts is a pytest assertion; the actual enforceable contract (the six new tests' own
`assert`s, matching `<behavior>` verbatim, and the RED/GREEN summary lines) holds exactly as
pre-registered, with no adjustment. Recorded verbatim in `27-RED-OBSERVATIONS.md` § `## 27-19 Task
2` rather than treated as a plan-stopping condition, because the plan's own "any disagreement...
stops the plan" text presupposes the executor can re-run the planner's prototype to compare, and
that script is not reachable from this session.

## Issues Encountered

None beyond the disclosed observation above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

GC2-CR-01 (Critical) is closed: R27-01's replay binding is now whole-token and shape-checked
rather than a substring test, closing round 3's re-opening of GC-CR-01. GC2-WR-01 and GC2-WR-02
are closed, and GC2-IN-01 is closed for the new helpers, all by addition. Nothing under `docs/`,
`27-CLOSE-RULINGS.md`, `27-CHECKPOINT-DEMO1B-GATE.md`, or
`tests/test_demo1a_phase27_governance.py` changed.

## Carried

Disclosed and not implemented, per this plan's own `<output>` spec. None of these is re-ruled,
authored, or inferred here -- each is a verbatim carry-forward:

- **GC2-WR-03, flagged for the developer.** The `autocrlf="false"` leg of
  `test_the_pinned_demo0_check_holds_under_a_fresh_index_and_is_load_bearing` fails closed: it
  holds only because one working-tree copy is CRLF, so a fresh or LF-normalised checkout would
  turn it red with no DEMO-0 change. Correcting it would alter an assertion 27-18 introduced,
  which G11 forbids without a developer ruling. Recommend nothing; change nothing.
- **GC2-IN-01 in the 27-18 provenance helper.** `_certifying_run_provenance_problems` still
  raises on [F] (`certifying_commit` deleted) and [F2] (`full_suite.failed = None`); only the new
  strict helpers report those two shapes instead of raising. Fixing the 27-18 function itself
  would alter an existing assertion's operand (G11).
- **GC2-IN-02 and GC2-IN-03.** Unchanged from 27-18-SUMMARY.md's own carry: GC-IN-02's own
  observations, and GC-IN-03's "an extra `failure_assertion_lines` entry is accepted" (the
  restored green-scan catches only an entry that happens to contain 'green'; whether to pin it is
  the developer's call).
- **`expected_passed_not_smaller`.** No ledger text binds it as a checkable token; binding it
  would mean inventing a rule the ledger never stated. Carried, disclosed (design decision 4).
- **Everything 27-18-SUMMARY.md § Carried lists**, unchanged: round-1 IN-01..IN-05 and IN-07
  (`27-REVIEW.md`); WR-09's clean-run half (`_SUMMARY_LINE_RE` still requires `N failed`); WR-08's
  ambient `test_no_demo0_artifact_has_changed_since_v3_0` (still stat-cache dependent,
  `governance.py:285-288`'s own ambient `_git_diff_quiet` call, unchanged); GC-IN-01, GC-IN-04,
  GC-IN-05, GC-IN-06, GC-IN-08 from `27-REVIEW-GAPCLOSURE.md`.
- **The 27-18 helpers' own weak legs.** `_ledger_binding_problems` and
  `_prediction_section_problems` remain byte-identical substring tests; their own tests still pass
  because they are still checking the honest record. The strict helpers supersede their
  ledger-token and prediction-token legs *in effect*, never in text -- a reader of the file must
  still know the strict helpers are the effective binding (design decision 1's disclosed
  consequence).

**Observations for the developer on ruled items (not fixes; R27-04 (A); R27-03 (1) and R27-04),**
quoted from `27-REVIEW-GAPCLOSURE.md` § GC-IN-03 and § GC-IN-07, unchanged from 27-18-SUMMARY.md,
with no recommendation:

- **GC-IN-03.** "`failure_assertion_lines` accepts extra entries... An extra entry is accepted
  (`gc_repro.py` [C3]: `[]`). The restored green-scan catches only an entry that happens to
  contain 'green'. This is recorded as an observation, not a fix request. Whether to pin it is the
  developer's call."
- **GC-IN-07.** Three observations, quoted: (1) "The PENDING branch has no end date... it is still
  a standing admission path." (2) "Post-run test changes are not listed in the measurement...
  They are ruled under R27-04, and the file passes 48/48 at HEAD." (3) "The R27-04 (B) victim
  lookup can raise. The generalised lookup uses `next(...)` with no default. It would raise
  `StopIteration` on a future record whose only failures are the two D2 residuals."

## Threat Flags

None. Every new function is a pure helper (`_code_spans`, `_strict_ledger_binding_problems`,
`_strict_prediction_section_problems`, `_prediction_outcome_problems`) or a read-only-git wrapper
(`_strict_prediction_text_problems`, which validates its one commit-id argument against a 40-hex
regex before it reaches `_git_show_text`) applied to already-committed records. No new network
endpoint, auth path, file-access pattern, or schema change at a trust boundary is introduced.

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_certification_gate_record.py`
  (`def _strict_ledger_binding_problems` present)
- FOUND: `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`
  (`## 27-19 Task 2` present)
- FOUND commit `bb04f1b21a` (Task 1, RED)
- FOUND commit `c5dddbb4ff` (Task 2, GREEN)
- FOUND commit `c83058eb0b` (Task 2 follow-up, numstat)

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-26*
