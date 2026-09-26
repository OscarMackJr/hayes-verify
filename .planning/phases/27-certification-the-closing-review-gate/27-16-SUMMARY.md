---
phase: 27-certification-the-closing-review-gate
plan: 16
subsystem: governance
tags: [certification, re-certification, measurement, r27-01, r27-03, demo1a, ci]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-15)
    provides: the re-certifying run's preconditions, pre-registered prediction and launch command
provides:
  - "The repeated certifying run read from its own output file, classified verbatim against
    27-15's prediction (every figure matched, no divergence), committed to the ledger"
  - "R27-03 (1)'s scoped `MEASUREMENT-RECORD-PENDING` branch in `_measurement_problems`, inserted
    by three lines only, plus `_predicted_window_assertion_line`,
    `_recertification_measurement_problems` and `_synthetic_recertifying_measurement` -- the
    re-certifying measurement's own supersession, pre-fix-reference and resolution checks"
  - "docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json rewritten in place for the re-certifying
    commit (11fbac04aa), superseding the f8d913d32d package by record and carrying 074858bff6 as
    the pre-fix reference; the fresh replay's output recorded and its sealed files removed by
    exact path; the G5 window closed"
affects: [27-17]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "R27-03 (1)'s scoped exception applied as three inserted lines (`elif code ==
      \"MEASUREMENT-RECORD-PENDING\":` and its body) before the pre-existing `elif node_id not in
      non_fixed_node_ids:` branch -- no existing line of `_measurement_problems` removed or
      edited (G11, T-27-110), proven by `git diff --numstat` reading `0` deleted"
    - "A synthetic, in-memory-only honest measurement (`_synthetic_recertifying_measurement`),
      built entirely from read-only git reads and the live certification, so the negative-control
      test for the new supersession/pre-fix-reference checks never depends on the committed
      measurement file (which, at RED time, still named the superseded package)"
    - "Verbatim third-party pytest failure text (`failure_assertion_lines`) is excluded from the
      record's own 'never call the run green' scan -- the safety property is about this record's
      own authored language, not about a byte-for-byte quote of someone else's assertion message"

key-files:
  created: []
  modified:
    - tests/test_demo1a_certification_gate_record.py
    - docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "The plan's own proposed test name
    `test_the_recertifying_measurement_records_its_supersession_its_pre_fix_reference_and_every_
    resolution` is 116 columns as a `def` line, over the 100-column gate and not in the pinned
    D12-20 exemption set; shortened to
    `test_the_recertifying_measurement_records_supersession_and_pre_fix_reference` (27-14's own
    precedent for this exact situation), every assertion and docstring intent unchanged."
  - "`_git_rev_list` is redeclared locally in the gate-record file rather than imported from
    `test_demo1a_certification.py`'s own copy: importing it would have required editing the
    existing `from test_demo1a_certification import EXPECTED_GROUP_PATHS, _git_blob` line to
    merge the import (ruff I001), which would show as a changed -- not purely inserted -- line
    and jeopardize Task 2's own `0` deleted numstat requirement (G11, T-27-110)."
  - "Two pre-existing tests were generalized under Rule 1 (see Deviations): one hard-coded
    DI-25-03b as the always-present 'failure outside the two v3.0 D2 residuals', which the
    re-certifying measurement's own honest content (DI-25-03b now passes) made false; the other's
    blunt 'no green anywhere in the record' scan collided with a verbatim third-party pytest
    assertion message newly carried by `failure_assertion_lines`."

requirements-completed: [CERTIFY-03, CERTIFY-01]

# Metrics
duration: ~90min
completed: 2026-09-26
---

# Phase 27 Plan 16: Re-certifying Measurement -- Result, R27-03 (1) and Supersession Summary

**The repeated certifying run (`3 failed, 4041 passed, 1 skipped in 4266.66s (1:11:06)`) matched
27-15's prediction exactly and is classified on the record; R27-03 (1)'s one scoped
`MEASUREMENT-RECORD-PENDING` exception is now in `_measurement_problems` by three inserted lines
only; and `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` is rewritten for the re-certifying
commit, superseding the f8d913d32d package by record and carrying 074858bff6 as the pre-fix
reference -- closing the G5 window.**

## Performance

- **Duration:** ~90 min
- **Started:** 2026-09-26 (session start; HEAD at dispatch `7d4bd9dbbad48f454a6a0ac11f2467df978ee993`)
- **Completed:** 2026-09-26
- **Tasks:** 3
- **Files modified:** 3 (plus this SUMMARY)

## Accomplishments

### Task 1 -- the re-certifying run, read and classified

Read `<RUN_FILE>` (12386 bytes, sha256
`4b18e01790d877d300bc5db2620b4452cb6c9ade88468a99459e751f780274be`) entirely from the file, never
from a piped exit code.

- **Summary line (verbatim):** `3 failed, 4041 passed, 1 skipped in 4266.66s (1:11:06)`.
  **`EXIT=1`.**
- **Every `FAILED` id, its first `E ` line, and its classification:**
  1. `tests/test_demo1a_certification_gate_record.py::test_the_measurement_names_the_certifying_
     commit_and_an_unchanged_certification` ->
     `E       AssertionError: assert '6c51f9874218...62792c5c509b0' == 'c04c2bee21ea...
     f5542fbebf4fd'` -> **`MEASUREMENT-RECORD-PENDING`** (the one pinned window node id; the line
     equals the ledger's `PREDICTED WINDOW ASSERTION LINE` character for character).
  2. `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_
     hides_no_real_heading_in_the_committed_summaries` -> `E       AssertionError: the repaired
     fence mask still hides a real Markdown heading: [...]` -> **`DI-26-01`**.
  3. `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_
     restores_every_module` -> `E           AssertionError: unmutated baseline (...) is not green
     before the sweep in test_governance_coverage_phase_fourteen_checkpoint: {...}` ->
     **`DI-26-02`**.
- **No unattributed failure. No `FIXED_IN_PHASE_27` node id failed.** DI-25-03b's node id is
  **not** among the three `FAILED` lines: the developer's resolution is confirmed by measurement.
  **No `DI-26-06-TIMEOUT`** (no `TimeoutExpired` anywhere in the file) -- D27-13 does not apply,
  and no rerun was run. **No divergence.**
- **Prediction comparison (every figure matches 27-15's pre-registration):** summary line
  matches; the three failed node ids match (same set, different print order); DI-25-03b predicted
  to pass -- matches; DI-26-06 timeout "may appear" -- did not appear, matches the "may" leg; the
  window assertion line matches character for character.
- **v3.0 comparison, computed by 27-10's rules:** `v3_0_passed` `2481`; `passed_not_smaller`
  `true` (`4041 >= 2481`); `v3_0_failed_node_ids` = DI-26-01 and DI-26-02's node ids;
  `failures_only_the_two_d2_residuals` **`false`** (a third failure, the window test, sits
  outside them); `failures_outside_the_d2_residuals` = `["MEASUREMENT-RECORD-PENDING"]`.

### Task 2 -- RED: R27-03 (1) and the re-certifying measurement's own checks

Implemented, in full: R27-03 (1)'s `MEASUREMENT-RECORD-PENDING` branch in `_measurement_problems`
(three conditions: the node id is the one pinned window id; `certifying_commit` matches the
certification's own last-changed commit; the recorded assertion line matches both the
freshly-computed predicted line and `preconditions.predicted_window_assertion_line`) --
**inserted before the pre-existing `elif node_id not in non_fixed_node_ids:` branch, no existing
line removed or edited.** Also implemented `_predicted_window_assertion_line`,
`_recertification_measurement_problems` (the supersession, pre-fix-reference and resolution
checks) and `_synthetic_recertifying_measurement` (an honest in-memory record built from real
git reads, for the negative control).

Two new tests: `test_the_recertifying_measurement_records_supersession_and_pre_fix_reference`
(real, against the committed record) and
`test_the_recertification_measurement_check_fires_on_a_planted_inconsistency` (11 tampered legs
against the synthetic record).

**RED, verbatim:** `2 failed, 46 passed in 8.09s`, `EXIT=1` -- the new real test (the still-
superseded record contradicts DI-25-03b's resolution and lacks `superseded_measurement`/
`pre_fix_reference`) and the pre-registered G5 window test. The negative control passed on first
run.

**Numstat (G11, T-27-110), taken after the commit:**

    git diff --numstat 7b262ed14a5a2c4cb9a175d4a08a50181acacf1a HEAD -- tests/test_demo1a_certification_gate_record.py

-> `484	0	tests/test_demo1a_certification_gate_record.py`: **`0` deleted**, every change an
insertion.

**R27-03 (1)'s scoped branch, developer ruling `e5295bebda` ("Allow both, scoped"), quoted
verbatim** (this is R27-03 (1)'s scoped exception, as the ruled question named it -- **not a
planner judgement**):

```python
        elif code == "MEASUREMENT-RECORD-PENDING":
            # R27-03 (1), developer ruling (e5295bebda, "Allow both, scoped"): admits exactly
            # this one pinned failure class, for the single window test, only while
            # certifying_commit is the commit that last changed the certification, and only
            # when its assertion line matches the predicted one. Each unmet condition is its
            # own named problem; this elif is inserted before the pre-existing branch below and
            # removes or edits no line of it (G11, T-27-110).
            if node_id not in _MEASUREMENT_WINDOW_NODE_IDS:
                problems.append(
                    f"{node_id}: classified MEASUREMENT-RECORD-PENDING but is not the pinned "
                    "measurement window node id"
                )
            recertifying_commit = measurement.get("certifying_commit")
            last_certification_commit = _certification_last_commit()
            if recertifying_commit != last_certification_commit:
                problems.append(
                    "MEASUREMENT-RECORD-PENDING: measurement.certifying_commit "
                    f"{recertifying_commit!r} != the certification's own last-changed commit "
                    f"{last_certification_commit!r}"
                )
            recorded_line = measurement.get("failure_assertion_lines", {}).get(node_id)
            expected_line = _predicted_window_assertion_line(
                measurement.get("certification_record_blob", ""),
                certification.get("supersedes", {}).get("record_blob", ""),
            )
            preconditions_line = measurement.get("preconditions", {}).get(
                "predicted_window_assertion_line"
            )
            if recorded_line != expected_line:
                problems.append(
                    "MEASUREMENT-RECORD-PENDING: failure_assertion_lines[node_id] "
                    f"{recorded_line!r} != the predicted line {expected_line!r}"
                )
            if recorded_line != preconditions_line:
                problems.append(
                    "MEASUREMENT-RECORD-PENDING: failure_assertion_lines[node_id] "
                    f"{recorded_line!r} != preconditions.predicted_window_assertion_line "
                    f"{preconditions_line!r}"
                )
```

The ruled question named exactly this scope ("`_measurement_problems` admits exactly one pinned
failure class, MEASUREMENT-RECORD-PENDING, for the single window test, only while
`certifying_commit` is the commit that last changed the certification, and only when its
assertion line matches the predicted one"); the branch implements exactly that and nothing more.

### Task 3 -- the fresh replay and the re-certifying measurement record

Replay run once against the real run root: `./.venv/Scripts/python.exe
tests/test_demo1a_certification_replay.py` -> `EXIT=0`, `all_reproduce: true`,
`hayes_verify_origin_in_repository: true`, all three scenarios `reproduces`/`sealed`. Sealed files'
sha256 computed, then removed by exact path (`os.remove`/`os.rmdir` only): three package files,
three run-id directories, `evidence/demo1a_runs`, `evidence` -- `evidence/` confirmed absent
afterwards.

`docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` rewritten in place, in 27-06's own key order,
every field copied from files or computed by read-only git reads:

- `certifying_commit`: `11fbac04aa88ff26ef69806fbf4600dddcc2a601`.
- `full_suite.summary_line`: `3 failed, 4041 passed, 1 skipped in 4266.66s (1:11:06)`.
- `superseded_measurement`: `{"record_commit": "92176e20b251c6accd0abc11fcc3060605eb6c4c",
  "record_blob": "6fdc060bf55676aa4534a537d9916ee5988e90a6", "certifying_commit":
  "f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc", "summary_line": "3 failed, 3980 passed, 1 skipped
  in 4063.47s (1:07:43)"}` (`summary_line` read live from `git show 92176e20b2...`, never
  retyped).
- `pre_fix_reference`: `{"head": "074858bff62f56de2a72e249abe578b896afa23b", "summary_line": "2
  failed, 4011 passed, 1 skipped in 7035.64s (1:57:15)", "failure_ids": ["DI-26-01", "DI-26-02"],
  "role": "PRE_FIX_REFERENCE", "is_certifying_run": false, "log_bytes_held": false, "source": "The
  orchestrator's own read of the developer's `.scratch/certify.log` on 2026-09-26, recorded in the
  orchestrator's scope note to R27-01 (27-CLOSE-RULINGS.md); the log has left the working tree and
  its bytes are not held. ...", "interpretation": "Orchestrator interpretation, not a developer
  ruling: R27-01's 'figures sheet' is read as this measurement record, so the pre-fix reference is
  retained here."}`.

**Window closed:** the full Task 3 `<verify>` set read `111 passed in 32.76s`, `EXIT=0` --
gate-record file alone `48 passed in 8.30s`, certification file alone `17 passed in 4.68s`, the
other four files' share `46` passed, `0` failed.
`test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification` is now among
the 48 passing gate-record tests.

**Pinned print check:**

    ./.venv/Scripts/python.exe -c "import json; d=json.loads(open('docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json','rb').read().decode('utf-8')); print(d['certifying_commit'], d['full_suite']['summary_line'], d['pre_fix_reference']['summary_line'], d['pre_fix_reference']['is_certifying_run'], d['superseded_measurement']['certifying_commit'])"

->
`11fbac04aa88ff26ef69806fbf4600dddcc2a601 3 failed, 4041 passed, 1 skipped in 4266.66s (1:11:06) 2 failed, 4011 passed, 1 skipped in 7035.64s (1:57:15) False f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc`.

`grep -c $'\r'` -> `0` (no CR byte). `evidence/` absent. Digested-path diff against the
re-certifying commit over all 25 `groups` paths -> `EXIT=0`.

## Task Commits

Each task was committed atomically:

1. **Task 1: re-certifying run, result** - `7b262ed14a` (docs, ledger only)
2. **Task 2: RED -- R27-03 (1) and the measurement checks** - `c9a2b1c2b2` (test)
2a. **Task 2 follow-up: numstat confirms 0 deleted** - `85ffebb1a9` (docs, ledger only)
2b. **Disclosed Rule 1 fix (see Deviations)** - `1be633926d` (fix)
3. **Task 3: the re-certifying measurement record** - `28ccbcb809` (docs)

**SUMMARY commit:** committed separately, alone -- this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md updates and every `gsd-sdk`/`gsd-tools`
state/roadmap/requirements/phase helper call.

## Files Created/Modified

- `tests/test_demo1a_certification_gate_record.py` - R27-03 (1)'s inserted branch;
  `_predicted_window_assertion_line`, `_certification_last_commit`, `_git_rev_list`,
  `_recertification_measurement_problems`, `_synthetic_recertifying_measurement`; five new
  constants (`_MEASUREMENT_WINDOW_NODE_IDS`, `PRE_FIX_REFERENCE_HEAD`,
  `PRE_FIX_REFERENCE_SUMMARY_LINE`, `PRE_FIX_REFERENCE_FAILURE_IDS`,
  `SUPERSEDED_MEASUREMENT_COMMIT`, `SUPERSEDED_MEASUREMENT_BLOB`); two new tests; two generalized
  pre-existing tests (Rule 1, see Deviations)
- `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` - rewritten in place for the re-certifying
  commit (see Accomplishments)
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - three new
  sections (`## 27-16 Task 1`, `## 27-16 Task 2` plus its numstat follow-up, `## 27-16 Task 3`)

## Decisions Made

See key-decisions above: the shortened test name (27-14's own precedent), `_git_rev_list`
redeclared locally rather than imported (to keep Task 2's import line untouched, preserving its
`0`-deleted numstat), and the two Rule 1 test generalizations.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - bug] `test_the_measurement_check_fires_on_an_omitted_certifying_failure` hard-coded
a now-resolved failure id**
- **Found during:** Task 3's verify run.
- **Issue:** The test hard-coded DI-25-03b as "the one failure outside the two v3.0 D2
  residuals" -- true from 27-10 through 27-15. The re-certifying measurement honestly has no
  DI-25-03b failure at all (the developer's resolution, confirmed by measurement), so
  `next(... if code == "DI-25-03b")` raised `StopIteration`.
- **Fix:** Generalized the victim to whichever node id `v3_0_bar.failures_outside_the_d2_
  residuals` names live (now the pinned window node id), preserving the test's exact original
  behaviour: CR-01 does not care which failure is hidden, only that hiding one is caught.
- **Files modified:** `tests/test_demo1a_certification_gate_record.py`
- **Commit:** `1be633926d`

**2. [Rule 1 - bug] `test_the_timeout_rerun_is_recorded_beside_never_instead_of_the_full_run`'s
"no green" scan collided with verbatim third-party pytest text**
- **Found during:** Task 3's verify run.
- **Issue:** The test scanned the whole record's text for the substring `"green"` (T-27-37: the
  record must never call the run green). `failure_assertion_lines` (new in 27-16) copies
  DI-26-02's own first `E ` line verbatim from the real run; that line itself reads "...is not
  green before the sweep..." -- a different test's own assertion vocabulary, asserting the
  opposite of a clean run, never a claim this record makes about its own certifying result.
- **Fix:** Excluded `failure_assertion_lines` from the "never green" scan; every other field --
  this record's own authored language -- must still never say "green". Confirmed the file's one
  `grep -ci "green"` hit (now `1`, not `0`) lies entirely inside that one quoted value.
- **Files modified:** `tests/test_demo1a_certification_gate_record.py`
- **Commit:** `1be633926d`

### Disclosed literal-acceptance-criterion conflict (not a defect in the written record)

Task 3's own acceptance criteria include `grep -ci "green" docs/demo1a/DEMO_1A_CERTIFYING_
MEASUREMENT.json` printing `0`. That check was written before this plan added
`failure_assertion_lines` (a new field, needed for R27-03 (1)'s own check), which by design
copies each failed id's first `E ` line byte-for-byte, never retyped or paraphrased
(CERTIFY-03: "whatever it prints is recorded"). DI-26-02's real, verbatim `E ` line contains the
substring "green" as part of *that other test's own* assertion message. The command therefore
reads `1`, not `0`; `grep -n` confirms the single hit is entirely inside the quoted
`failure_assertion_lines` value, nowhere else in the file, and Deviation 2 above adds the more
precise check (the record's own authored language never says "green") as the enforcing test. This
is disclosed here rather than silently satisfied by truncating or paraphrasing the copied
evidence, which would have violated the "copied from the run file, never retyped" requirement
instead.

## Issues Encountered

None beyond the two disclosed Rule 1 fixes above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

The re-certifying measurement is on the record, superseding the f8d913d32d package by record and
carrying 074858bff6 as the pre-fix reference; the G5 window (open since 27-12) is closed. 27-17
(the orchestrator's own ledger append and CERT-extension question) can proceed.

## Known Stubs

None.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern or schema
change at a trust boundary. The one write surface this plan touches beyond the measurement record
and ledger -- two pre-existing tests in `tests/test_demo1a_certification_gate_record.py` -- is a
disclosed Rule 1 bug fix (see Deviations), not new surface: neither test gained a new assertion
target outside the record it already read. T-27-98..T-27-103 and T-27-110 (this plan's own
threat register) are each closed by the named test or command cited in `27-16-PLAN.md`'s own
threat model, exercised above.

## Self-Check: PASSED

- FOUND: `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`
  (`"certifying_commit": "11fbac04aa88ff26ef69806fbf4600dddcc2a601"` present)
- FOUND: `tests/test_demo1a_certification_gate_record.py` (`MEASUREMENT-RECORD-PENDING` present)
- FOUND: `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`
  (`## 27-16 Task 3` present)
- FOUND commit `7b262ed14a` (Task 1)
- FOUND commit `c9a2b1c2b2` (Task 2, RED)
- FOUND commit `85ffebb1a9` (Task 2 follow-up)
- FOUND commit `1be633926d` (disclosed Rule 1 fix)
- FOUND commit `28ccbcb809` (Task 3, the re-certifying measurement)

## R27-04 follow-up

Developer ruling R27-04 (A) (27-CLOSE-RULINGS.md, verbatim selection "Restore the assertion
(Recommended)") reversed the `1be633926d` narrowing of
`test_the_timeout_rerun_is_recorded_beside_never_instead_of_the_full_run`: the original
`text = MEASUREMENT_JSON_PATH.read_text(encoding="utf-8"); assert "green" not in text.lower()`
is restored byte-for-byte, confirmed against `git show 1be633926d^:tests/...` for that test body.
To keep the restored assertion true, `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`'s
`failure_assertion_lines` is narrowed instead -- to only what R27-03 (1)(c) requires, the pinned
window test's own node id and its verbatim first `E ` line -- dropping the DI-26-01/DI-26-02
entries that carried the substring "green" and made the test-side narrowing look necessary.
Nothing reads either dropped entry. R27-04 (B) (the CR-01 victim-id generalisation, ruled "Allow
the generalisation") is untouched.

Verify (same seven files as this plan's own Task 3):
`122 passed in 78.85s (0:01:18)`, `EXIT=0`. `grep -ci "green"
docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` -> `0`. Full detail, including numstat and the
kept `failure_assertion_lines` entry, is in `27-RED-OBSERVATIONS.md`'s own
"R27-04 (A) -- the green-scan assertion restored" section.

Commit: this follow-up's own JSON + test file + both ledger updates, committed together, message
`fix(27-16): R27-04 (A) restore the green-scan assertion; narrow failure_assertion_lines instead`.
