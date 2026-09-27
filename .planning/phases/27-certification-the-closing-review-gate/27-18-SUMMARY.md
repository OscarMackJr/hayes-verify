---
phase: 27-certification-the-closing-review-gate
plan: 18
subsystem: testing
tags: [certification, gap-closure, gc-cr-01, gc-wr-01, gc-wr-02, gc-in-02, wr-08, demo1a, r27-01]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-16, 27-17)
    provides: the re-certifying measurement record, its ledger sections (## 27-15 Task 1, ## 27-16
      Task 1, ## 27-16 Task 3) and the 27-REVIEW-GAPCLOSURE.md findings this plan closes
provides:
  - "GC-CR-01 (Critical) closed: _certifying_run_provenance_problems/_ledger_binding_problems
    bind the certifying run's run_head and the replay's measured_at_head to ancestry,
    reachability, an unchanged digested-path diff since certifying_commit, a run-id time window,
    and the committed ledger's own 27-16 Task 1/Task 3 sections -- a pre-fix or transplanted
    replay (including one whose run ids and sealed paths are rewritten into the real window) is
    now reported"
  - "GC-WR-01 closed: _classification_label_problems binds every failed node id's classification
    label to the certification's own failure_id, and the pinned window node id to
    MEASUREMENT-RECORD-PENDING exclusively"
  - "GC-WR-02 closed: _prediction_text_problems/_prediction_section_problems bind the
    pre-registered prediction to the text committed at preconditions.prediction_commit"
  - "GC-IN-02 closed: replay.exit_line/full_suite.exit_line checked against full_suite.failed,
    folded into _certifying_run_provenance_problems"
  - "WR-08's pinned half closed: _pinned_demo0_diff_exit gains the -c core.autocrlf=<autocrlf>
    pair and is proven load-bearing under a fresh scratch index; the ambient
    test_no_demo0_artifact_has_changed_since_v3_0 is carried unchanged"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A separate provenance helper (_certifying_run_provenance_problems), never folded into the
      existing _recertification_measurement_problems, so every pre-existing function and test in
      both files stays byte-identical (G11) while the new checks still run inside the same
      _measurement()/_certification() call sites"
    - "Ledger-binding legs isolated into a pure helper (_ledger_binding_problems(measurement,
      ledger_text)) so each leg can be exercised by a single str.replace over the committed
      ledger text, without a second git read per test"
    - "A run's own run_id (RUN-<started_at_utc>-<suffix>) used as a time-boxed binding to
      measured_at_head's committer time and the next first-parent commit's committer time --
      catching a transplanted replay whose run ids and sealed paths were rewritten into the real
      window, which the existing content-only checks cannot see"

key-files:
  created: []
  modified:
    - tests/test_demo1a_certification_gate_record.py
    - tests/test_demo1a_phase27_governance.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "Every git read inside the new helpers uses check=False and inspects the exit code/output
    directly, so an unresolvable revision or malformed record is reported as a problem string,
    never an uncaught CalledProcessError (Task 1's leg (6): run_head = 'f'*40)."
  - "_prediction_section_problems takes an already-read section/parent_section pair rather than a
    commit, so its six isolating text legs (Task 1's test) never need a second real git read --
    only _prediction_text_problems performs the git show/parent lookups."

requirements-completed: [CERTIFY-03]

# Metrics
duration: ~36min
completed: 2026-09-26
---

# Phase 27 Plan 18: GC-CR-01 Provenance Binding, GC-WR-01/GC-WR-02 Text Binding, WR-08's Pinned DEMO-0 Read Summary

**A pre-fix or transplanted certifying run/replay -- including one whose run ids and sealed paths
are rewritten into the real 19:47Z window, which the existing checks report `[]` for -- is now
caught by a new `_certifying_run_provenance_problems`/`_ledger_binding_problems` pair bound to git
ancestry and the committed ledger; failure labels and the pre-registered prediction are bound to
the certification and to `27-RED-OBSERVATIONS.md`'s own committed text; and WR-08's pinned
`-c core.autocrlf=true` DEMO-0 read is proven load-bearing under a fresh scratch index -- all by
addition, with `0` deleted in both test files against `27-18 BASE`.**

## Performance

- **Duration:** ~36 min (HEAD at dispatch `3add4494b7`, 19:40:48-04:00; final commit
  `c9fe7f415c`, 20:16:48-04:00)
- **Started:** 2026-09-26
- **Completed:** 2026-09-26
- **Tasks:** 2
- **Files modified:** 3 (plus this SUMMARY)

## Accomplishments

### Task 1 -- RED: seven controls in the reviewer's shapes, the new checks stubbed

Re-measured every `<measured_ground_truth>` figure in `27-18-PLAN.md` (ancestry via
`git rev-list --count`, the 25-path digested diff via a Python `subprocess.run` argv-list call,
committer times, and ledger occurrence counts) -- **every figure executor-measured exactly matches
the planner-measured figure; no divergence.** One artifact worth recording: a bash word-split/array
expansion of the same 25-path list intermittently mis-reported `EXIT=0` for `074858bff6`/
`f8d913d32d` on this Windows Git-Bash host, where the argv-list `subprocess.run` form (the same
form the new helper itself uses) reported the true `EXIT=1` every time -- a shell-only artifact of
ad hoc bash verification, not of git history or of any test code.

Re-ran both reviewer scripts with `./.venv/Scripts/python.exe`:

    pre-fix replay record, _replay_output_problems: []
    transplant, _measurement_problems: []
    transplant, _recertification_measurement_problems: []
    run_head=074858bff6, both checks: [] []

and `gc_repro.py` [B]/[B2]/[D] each still read `[]` from the existing checks, confirming the gaps
GC-WR-01/GC-WR-02 name are still open going into this plan.

Appended, additions only: five stubs (`_certifying_run_provenance_problems`,
`_ledger_binding_problems`, `_classification_label_problems`, `_prediction_text_problems`,
`_prediction_section_problems`), `_ledger_section`, `_git_rev_list_or_none`, five constants
(`_LEDGER_REL_PATH`, `_PREDICTION_SECTION_HEADING`, `_RUN_RESULT_SECTION_HEADING`,
`_REPLAY_SECTION_HEADING`, `_RUN_ID_RE`) and six new tests to
`tests/test_demo1a_certification_gate_record.py`; `_fresh_scratch_index`, a stub
`_pinned_demo0_diff_exit` and one new test, plus two pure import insertions (`import os` below
`import ast`, `import tempfile` below `import subprocess`), to
`tests/test_demo1a_phase27_governance.py`.

**RED, verbatim:** `4 failed, 78 passed in 27.26s`, `EXIT=1` -- **exactly the plan's pre-registered
figure.** The four failures, each an `AssertionError`:

1. `tests/test_demo1a_certification_gate_record.py::test_the_provenance_check_fires_on_a_pre_fix_run_or_a_transplanted_replay`

       E       AssertionError: []

2. `tests/test_demo1a_certification_gate_record.py::test_the_label_check_fires_on_a_swapped_or_invented_label`

       E       AssertionError: []

3. `tests/test_demo1a_certification_gate_record.py::test_the_prediction_check_fires_on_a_rewritten_prediction`

       E       AssertionError: []

4. `tests/test_demo1a_phase27_governance.py::test_the_pinned_demo0_check_holds_under_a_fresh_index_and_is_load_bearing`

       E           AssertionError: assert 1 == 0

   -- fails on the fresh-scratch-index `== 0` leg, because the stub ignores `autocrlf` and reads
   the ambient (`core.autocrlf=false`) config, exactly as the plan predicted.

Per-file split: gate-record file `51 passed, 3 failed`; governance file `11 passed, 1 failed`;
`test_demo1a_phase_governance.py` and `test_lint_line_length_regression.py` `8`/`8` each.

**Numstat (G11), taken before the commit:**

    git diff --numstat HEAD -- tests/test_demo1a_certification_gate_record.py tests/test_demo1a_phase27_governance.py

->

    347	0	tests/test_demo1a_certification_gate_record.py
    85	0	tests/test_demo1a_phase27_governance.py

`0` deleted on both.

### Task 2 -- GREEN: the three checks and the pinned DEMO-0 read, by replacing only this plan's stubs

Implemented design decisions 2-7 in full, replacing only the six stub bodies Task 1 added, plus one
pure import insertion (`from datetime import UTC, datetime`, directly above `from pathlib import
Path`). No pre-existing line of either file (from before this plan) was touched.

**GREEN, verbatim:** `82 passed in 34.96s`, `EXIT=0` -- **exactly the plan's pre-registered
figure.** Per file: gate-record `54`, governance `12`, and `8`/`8` for the other two.

**Pinned print check (acceptance criteria):**

    ./.venv/Scripts/python.exe -c "import sys; sys.path[:0] = ['tests', 'src']; import test_demo1a_certification_gate_record as g; m, c = g._measurement(), g._certification(); print(g._measurement_problems(m, c), g._recertification_measurement_problems(m, c), g._certifying_run_provenance_problems(m), g._classification_label_problems(m, c), g._prediction_text_problems(m))"

-> `[] [] [] [] []`.

**Confirm script (`p2718_confirm.py`, session scratchpad), output verbatim:**

    === baseline (healthy record) ===
    provenance: []
    label: []
    prediction: []

    === gc_repro2.py legs ===
    transplant, provenance: ["certifying_commit '11fbac04aa88ff26ef69806fbf4600dddcc2a601' is not an ancestor of run_head 'f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc'", "run_head: digested path(s) changed since certifying_commit: ['tests/test_demo1a_certification_replay.py']", "certifying_commit '11fbac04aa88ff26ef69806fbf4600dddcc2a601' is not an ancestor of measured_at_head 'f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc'", "measured_at_head: digested path(s) changed since certifying_commit: ['tests/test_demo1a_certification_replay.py']", "run_id 'RUN-20260925T210056Z-55fedd9c': instant is at or after the first-parent successor's committer time", "run_id 'RUN-20260925T210101Z-7c71f659': instant is at or after the first-parent successor's committer time", "run_id 'RUN-20260925T210105Z-4b18b075': instant is at or after the first-parent successor's committer time", "run_head 'f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc' is not bound in backticks to '## 27-16 Task 1 -- re-certifying run, result'", "sealed_path_under_run_output_root 'RUN-20260925T210056Z-55fedd9c/package.json' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "replayed_canonical_sha256 'e5959cb8aa5e1862921263ec9d1cf58332bcb847832137357fe975fec7c46606' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "sealed_path_under_run_output_root 'RUN-20260925T210101Z-7c71f659/package.json' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "replayed_canonical_sha256 'e97ac837449d996785e74e3eff00b53f79e7c35c84ec1e3f953abcda3ec2405c' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "sealed_path_under_run_output_root 'RUN-20260925T210105Z-4b18b075/package.json' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "replayed_canonical_sha256 '8b2cc2398141206287144b1da49442eea63b94bc5d7091541d82c546fdf63e5f' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'"]
    run_head=074858bff6, provenance: ["certifying_commit '11fbac04aa88ff26ef69806fbf4600dddcc2a601' is not an ancestor of run_head '074858bff62f56de2a72e249abe578b896afa23b'", "run_head: digested path(s) changed since certifying_commit: ['tests/test_demo1a_certification_replay.py']", "run_head '074858bff62f56de2a72e249abe578b896afa23b' is not bound in backticks to '## 27-16 Task 1 -- re-certifying run, result'"]

    === gc_repro.py legs ===
    [A] run_head=measured_at_head=074858bff6, provenance: ["certifying_commit '11fbac04aa88ff26ef69806fbf4600dddcc2a601' is not an ancestor of run_head '074858bff62f56de2a72e249abe578b896afa23b'", "run_head: digested path(s) changed since certifying_commit: ['tests/test_demo1a_certification_replay.py']", "certifying_commit '11fbac04aa88ff26ef69806fbf4600dddcc2a601' is not an ancestor of measured_at_head '074858bff62f56de2a72e249abe578b896afa23b'", "measured_at_head: digested path(s) changed since certifying_commit: ['tests/test_demo1a_certification_replay.py']", "run_id 'RUN-20260926T194742Z-55fedd9c': instant is at or after the first-parent successor's committer time", "run_id 'RUN-20260926T194746Z-7c71f659': instant is at or after the first-parent successor's committer time", "run_id 'RUN-20260926T194751Z-4b18b075': instant is at or after the first-parent successor's committer time", "run_head '074858bff62f56de2a72e249abe578b896afa23b' is not bound in backticks to '## 27-16 Task 1 -- re-certifying run, result'"]
    [A2] run_head=f8d913d32d, provenance: ["certifying_commit '11fbac04aa88ff26ef69806fbf4600dddcc2a601' is not an ancestor of run_head 'f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc'", "run_head: digested path(s) changed since certifying_commit: ['tests/test_demo1a_certification_replay.py']", "run_head 'f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc' is not bound in backticks to '## 27-16 Task 1 -- re-certifying run, result'"]
    [B] labels swapped, label problems: ["tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries: classified 'DI-26-02', certification names 'DI-26-01'", "tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module: classified 'DI-26-01', certification names 'DI-26-02'"]
    [B2] DI-26-01 relabelled ANYTHING, label problems: ["tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries: classified 'ANYTHING', certification names 'DI-26-01'"]
    [D] prediction rewritten, prediction problems: ["predicted_summary_line '0 failed, 1 passed' is not in the section verbatim", 'expected_failed_node_ids is empty']

    === replay-only transplant (gc_repro2 leg 4 shape) ===
    replay-only transplant, provenance: ["run_id 'RUN-20260925T210056Z-55fedd9c': instant precedes measured_at_head's committer time", "run_id 'RUN-20260925T210101Z-7c71f659': instant precedes measured_at_head's committer time", "run_id 'RUN-20260925T210105Z-4b18b075': instant precedes measured_at_head's committer time", "sealed_path_under_run_output_root 'RUN-20260925T210056Z-55fedd9c/package.json' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "replayed_canonical_sha256 'e5959cb8aa5e1862921263ec9d1cf58332bcb847832137357fe975fec7c46606' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "sealed_path_under_run_output_root 'RUN-20260925T210101Z-7c71f659/package.json' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "replayed_canonical_sha256 'e97ac837449d996785e74e3eff00b53f79e7c35c84ec1e3f953abcda3ec2405c' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "sealed_path_under_run_output_root 'RUN-20260925T210105Z-4b18b075/package.json' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "replayed_canonical_sha256 '8b2cc2398141206287144b1da49442eea63b94bc5d7091541d82c546fdf63e5f' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'"]

    === rewritten-run-id transplant (leg 10) ===
    existing _replay_output_problems on transplant: []
    rewritten-run-id transplant, provenance: ["replayed_canonical_sha256 'e5959cb8aa5e1862921263ec9d1cf58332bcb847832137357fe975fec7c46606' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "replayed_canonical_sha256 'e97ac837449d996785e74e3eff00b53f79e7c35c84ec1e3f953abcda3ec2405c' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'", "replayed_canonical_sha256 '8b2cc2398141206287144b1da49442eea63b94bc5d7091541d82c546fdf63e5f' is not bound in backticks to '## 27-16 Task 3 -- fresh replay and the re-certifying measurement record'"]

Every reviewer leg and the rewritten-run-id transplant produce a non-empty problem list. The
rewritten-run-id transplant is the one the reviewer's checker predicted the *existing*
`_replay_output_problems` cannot see (confirmed above: `[]`); the new provenance check reports it
by `replayed_canonical_sha256` -- the leg design decision 3 added specifically because run ids and
sealed paths alone can be rewritten into the real time window, but the canonical digest of the
actual (superseded, pre-fix) replay output cannot.

**Numstat against `27-18 BASE` (`3add4494b76ca3c62e5b2b083493bbffda08431f`), taken after the GREEN
commit:**

    git diff --numstat 3add4494b76ca3c62e5b2b083493bbffda08431f d0976aa056 -- tests/test_demo1a_certification_gate_record.py tests/test_demo1a_phase27_governance.py

->

    640	0	tests/test_demo1a_certification_gate_record.py
    92	0	tests/test_demo1a_phase27_governance.py

`0` deleted on both -- R27-01/G11 satisfied for the whole plan.

**Design decision 3's replay binding (as GC-CR-01 closes it).** The replay is bound to
`measured_at_head` by its own run ids' time window (at or after `measured_at_head`'s committer
time, before the first-parent successor's) and by the committed ledger's `## 27-16 Task 3` section
naming `measured_at_head`, every sealed path and every `replayed_canonical_sha256` in backticks.

**Honest limit (no proof claim).** The run ids and committer times are clocks the record itself
states, and the ledger legs compare the record with another committed document. Together they
catch a replay transplanted from another run, re-dated into this window, or made at another HEAD
of this branch -- unless the ledger at HEAD is rewritten as well (a coordinated rewrite of an
append-only ledger, which is visible in its own history; T-27-124). They cannot show that the
working tree held no uncommitted edit at replay time. No committed artifact can; the ledger's own
porcelain baseline (`265`) is the only evidence of that, and this plan re-confirmed it unchanged at
the start and end of both tasks.

## Task Commits

Each task was committed atomically:

1. **Task 1: RED provenance, label, prediction and pinned DEMO-0 controls** - `99ea58d20e` (test)
2. **Task 2: GREEN bind the certifying run and replay; labels, prediction text, pinned DEMO-0 read** - `d0976aa056` (test)
2a. **Task 2 follow-up: numstat confirms 0 deleted** - `c9fe7f415c` (docs, ledger only)

**SUMMARY commit:** committed separately, alone -- this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md/27-CHECKPOINT-DEMO1B-GATE.md/27-REVIEW-PACKET.md/
27-CLOSE-RULINGS.md/docs/src/schemas updates and every `gsd-sdk` state/roadmap/requirements/phase
helper call.

## Files Created/Modified

- `tests/test_demo1a_certification_gate_record.py` -- `_certifying_run_provenance_problems`,
  `_ledger_binding_problems`, `_classification_label_problems`, `_prediction_text_problems`,
  `_prediction_section_problems`, `_ledger_section`, `_git_rev_list_or_none`; five new constants
  (`_LEDGER_REL_PATH`, `_PREDICTION_SECTION_HEADING`, `_RUN_RESULT_SECTION_HEADING`,
  `_REPLAY_SECTION_HEADING`, `_RUN_ID_RE`); one import insertion (`from datetime import UTC,
  datetime`); six new tests. `0` deleted against `27-18 BASE`.
- `tests/test_demo1a_phase27_governance.py` -- `_fresh_scratch_index`, `_pinned_demo0_diff_exit`;
  two import insertions (`import os`, `import tempfile`); one new test. `0` deleted against
  `27-18 BASE`.
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` -- two new
  sections (`## 27-18 Task 1`, `## 27-18 Task 2`), append-only.

## Decisions Made

See key-decisions above: a separate provenance helper rather than folding into
`_recertification_measurement_problems` (keeps every existing function/test byte-identical, per
the plan's own design decision 1); `_ledger_binding_problems` and `_prediction_section_problems`
built as pure functions over already-read text so each isolating test leg needs only a single
`str.replace`, never a second git read.

## Deviations from Plan

### Auto-fixed Issues

None -- both new functions and both new tests were implemented exactly to the plan's design
decisions and behavior spec; every pre-registered figure (RED `4 failed, 78 passed`; GREEN
`82 passed`) matched on the first run, with no adjustment.

### Disclosed tooling observation (not a defect in the written record or the plan)

During Task 1's re-measurement, a bash word-split/array expansion of the 25-path
`EXPECTED_GROUP_PATHS` list intermittently reported `git diff --quiet`'s exit code as `0` for
`074858bff6`/`f8d913d32d` on this Windows Git-Bash host, where the same git invocation made
through a Python `subprocess.run` argv list (the form the new `_certifying_run_provenance_problems`
helper itself uses, and the form used to re-confirm the figure) reported the true `EXIT=1` every
time, matching the plan's own planner-measured figure exactly. This is recorded here because the
plan's own Task 1 step 1 requires disclosing any re-measurement disagreement verbatim; this was a
transient artifact of ad hoc bash verification tooling, never of git history, of the committed
record, or of any test code -- the test code itself never constructs a git argv list through a
bash array, so this artifact cannot reach it.

## Issues Encountered

None beyond the disclosed tooling observation above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

GC-CR-01 (Critical) is closed: R27-01's "The certifying run is repeated at the resulting HEAD" now
has an enforcing check for both the suite run and the replay, bound to git history and the
committed ledger, with the stated honest limit. GC-WR-01, GC-WR-02, GC-IN-02 and WR-08's pinned
read are closed by addition. Nothing under `docs/`, `27-CLOSE-RULINGS.md` or
`27-CHECKPOINT-DEMO1B-GATE.md` changed.

## Carried

Disclosed and not implemented, per the plan's own `<output>` spec:

- **GC-IN-01, GC-IN-04, GC-IN-05, GC-IN-06, GC-IN-08** -- info-level findings from
  `27-REVIEW-GAPCLOSURE.md`, none a fail-open today; each needs either a scope decision
  (GC-IN-01's `main()` exit contract) or an assertion change no ruling covers (GC-IN-04's `None`
  handling, GC-IN-05's whole-section pin, GC-IN-06's exact-dict pin, GC-IN-08's duplicate-check
  removal and docstring update).
- **Round-1 IN-01..IN-05 and IN-07** (`27-REVIEW.md`) -- carried by design since round 1: the
  reconciliation test file, two files' own general shape, `blob_by_path`'s record-derivation,
  `_defined_test_names`'s full walk, the notes regex, and `governance.py`'s `path::name` key are
  all unchanged.
- **WR-09's clean-run half** -- `_SUMMARY_LINE_RE` still requires `N failed`; carried by design
  (`27-REVIEW-GAPCLOSURE.md`, WR-09 row).
- **WR-08's ambient `test_no_demo0_artifact_has_changed_since_v3_0`** -- still stat-cache
  dependent (`governance.py:285-288`'s own ambient `_git_diff_quiet` call, unchanged). It would
  turn red on an index refresh and recreate DI-25-01. Changing the call itself would edit an
  existing assertion's operand, which no ruling covers; this plan added the pinned-read control
  (`test_the_pinned_demo0_check_holds_under_a_fresh_index_and_is_load_bearing`) beside it, never
  in place of it.

**Observations for the developer on ruled items (not fixes; R27-04 (A); R27-03 (1) and R27-04),**
quoted from `27-REVIEW-GAPCLOSURE.md` § GC-IN-03 and § GC-IN-07, with no recommendation:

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

None. This plan introduces no new network endpoint, auth path, file-access pattern or schema
change at a trust boundary. Every new function is a pure or read-only-git helper applied to
already-committed records (`_measurement()`, `_certification()`, `_git_show_text`); the WR-08
control writes only its own scratch index files under `tempfile.TemporaryDirectory()`, confirmed
outside `REPO_ROOT` and confirmed not to alter the repository's own index bytes.

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_certification_gate_record.py`
  (`def _certifying_run_provenance_problems` present)
- FOUND: `tests/test_demo1a_phase27_governance.py`
  (`def _pinned_demo0_diff_exit` present, `-c core.autocrlf=` present)
- FOUND: `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`
  (`## 27-18 Task 2` present)
- FOUND commit `99ea58d20e` (Task 1, RED)
- FOUND commit `d0976aa056` (Task 2, GREEN)
- FOUND commit `c9fe7f415c` (Task 2 follow-up, numstat)

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-26*
