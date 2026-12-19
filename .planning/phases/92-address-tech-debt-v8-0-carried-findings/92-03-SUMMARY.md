---
phase: 92-address-tech-debt-v8-0-carried-findings
plan: 03
subsystem: demo5-read-model
tags: [D92-09, AUD80-6, RCKEY-02, carried-list, pin-test]
requires: ["92-02"]
provides:
  - "RCKEY02_CARRIED (15 measured plants) and test_the_rckey02_carried_sites_still_escape_uncoded"
  - "RCKEY02_SWEEP_RAW (7 pairs), RCKEY02_SWEEP_RAW_DELETIONS (135) and test_every_unguarded_key_deletion_is_coded_or_pinned"
  - "test_the_rckey02_pins_are_load_bearing (two in-memory legs)"
  - "test_the_rckey02_wrong_typed_keys_beyond_the_two_are_coded (row 9's coded half)"
affects:
  - tests/test_demo5_read_model.py
tech-stack:
  added: []
  patterns: ["measured-first pin (scratch probe, then constant)", "in-memory load-bearing legs (monkeypatch), no on-disk disarm"]
key-files:
  created: []
  modified:
    - tests/test_demo5_read_model.py
decisions:
  - "agent pick (not a ruling): the sweep pin is kind-level (7 (record kind, key) pairs) plus the raw deletion count 135, not 135 indexed pairs; a fix at one index shrinks the count and fails"
  - "agent pick (not a ruling): the sweep also covers the package top-level keys and every event's keys, beyond the plan's list, so row 6 is inside the sweep"
  - "agent pick (not a ruling): coded = the five demo5 refusal classes the console maps (demo6_console._REFUSALS), not only ReadModelRefused and UnknownToken; no plant in the probe raised LabelRefused, CitationRefused or ReportRefused, so the measured sets are the same under either definition"
  - "agent pick (not a ruling): a fourth test pins row 9's other half, that the nine other residue keys wrong-typed are coded"
  - "agent pick (not a ruling): row 8's key text is pinned as a template runs/{run_id}/... filled from the plain run's manifest"
requirements-completed: []
metrics:
  completed: 2026-12-19
  tasks: 2
  files: 1
---

# Phase 92 Plan 03: RCKEY-02 Carried list pinned by tests Summary

The Phase 87 RCKEY-02 Carried list is now held by named tests (D92-09, AUD80-6). The read model is unchanged. A
scratch probe measured every row and a 417-deletion sweep of the plain run first. The tests pin what the probe
printed. If a carried row gets fixed, or a new uncoded site appears, a test goes red. Both pins are shown to be
load-bearing in memory. `demo5_read_model.py`, `demo5_labels.py` and `demo5_report.py` are byte-unchanged from
PLAN_BASE (`SRC_DIFF=0`).

## Commits

| Id | Hash | Subject | Files |
|----|------|---------|-------|
| C92-09 | 7f542ecd10f964ab269fecf5c4a63f97e960a61c | test(92-03): pin the RCKEY-02 carried sites and the uncoded deletion set (D92-09) | M tests/test_demo5_read_model.py |

Task 1 (the probe) edited nothing in the repository, so it has no commit.

## Evidence (scratch under C:/temp/v80-p92/plan)

- Plan sha256 760a55accb0908b1a1a07e0eb5904614fc2cf97618493e75831b0ebfaf5058e8 matched the dispatch value.
- Step 0 (`92-03-start.txt`): HEAD fa903a5655, N0 266, PROC 0, ADDITIVE_SHA_OK 1, DEFS 53, SRC_CLEAN 0, 92-02's
  SUMMARY commit is on HEAD's ancestry (`git rev-list HEAD`), `STEP0 OK`.
- Probe `92-03-sweep-probe.py`, run with `./.venv/Scripts/python.exe -I -B`. Output is in `92-03-sweep-probe.txt`
  (EXIT=0, last line `PROBE_DONE`). Porcelain was 266 after the probe, so it wrote nothing in the repository. The
  first run treated "the build returned a value" as raw. The probe was corrected so only an uncoded exception counts
  as raw, re-run, and the file holds the re-run's output.
- Probe ROW lines, verbatim:

```
ROW 1 control_result KeyError control_result
ROW 2 unresolved_condition KeyError unresolved_condition
ROW 3 mismatch_detail KeyError mismatch_detail
ROW 4 input_problem KeyError input_problem
ROW 5 applicability_source KeyError applicability_source
ROW 6 event0_entered_state KeyError entered_state
ROW 7 cited_evidence_record_id KeyError evidence_record_id
ROW 6b last_event_entered_state ReadModelRefused READ_RECORDS_NOT_BOUND
ROW 8 run_inputs_no_terminal KeyError runs/SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3/terminal.json
ROW 8 run_inputs_no_manifest KeyError runs/SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3/manifest.json
ROW 8c run_inputs_full ('value', 'dict', '')
```

- WRONGTYPE summary: 33 plants, which are the 11 residue keys times the values 5, [1] and {"a": 1}.
  - `package_control.evaluator_output` gives TypeError, TypeError and KeyError `control_result`.
  - `package_control.cited_records` gives TypeError for all three values.
  - The other nine keys are all coded. `terminal.reason_code`, `stopped_at`, `cause_code` and
    `accounting_row.accounting_state` give UnknownToken SEMANTICS_UNKNOWN_TOKEN.
  - `terminal.known_limitations`, `accounting_row.reason_code` and `package.fixture_statement` give
    READ_OUTPUT_INVALID.
  - `accounting_row.outcome` and `unresolved_condition` give READ_ACCOUNTING_DISAGREES.
  - `ROW9_RAW_KEYS package_control.cited_records package_control.evaluator_output`.
- Sweep: `CALLS 417 SECONDS 1.0`, `SWEEP_UNREAD 64`, `SWEEP_RAW_CLASSES ['KeyError']`, `SWEEP_RAW 135`. The 135
  break down as 105 `control[i].evaluator_output` (5 keys x 21 controls), 24 `control[i].cited_records[j]
  evidence_record_id`, and 6 `event[0..5] entered_state`. The last event is coded.
- Recorded in `92-03-start.txt`: `ROWS_AS_RESEARCH 1`, `ROW9_RAW_KEYS cited_records evaluator_output`,
  `SWEEP_RAW 135`, `SWEEP_BEYOND_ROWS none`.
- Pin run `92-03-pin.txt` / `.exit`: EXIT=0, `122 passed in 43.06s`. It ran the whole of
  `tests/test_demo5_read_model.py` plus `tests/test_lint_line_length_regression.py`,
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` and
  `tests/test_demo5_report_hygiene.py`, all with `-p tests.aa4_suite_netblock` in the background. No existing test
  failed.
- `ADDITIVE_OK tests/test_demo5_read_model.py` (92-additive.py against PLAN_BASE dfb6edff31). Ruff on the file
  reported "All checks passed!". `def test_` count went from 53 to 57. Porcelain was 266 after C92-09.

## What was pinned

- `RCKEY02_CARRIED` has 15 rows of `(label, class, key)`:
  - rows 1-5 as missing evaluator_output keys;
  - row 6 as the first event without `entered_state`;
  - row 7 as the first cited record without `evidence_record_id`;
  - row 8 twice, `demo5_report.run_inputs` with no manifest and with no terminal;
  - row 9 as the six measured raw wrong-typed plants.

  The parametrised `test_the_rckey02_carried_sites_still_escape_uncoded` calls each one through `_outcome` and
  asserts the exact class name. For KeyError it also asserts that `args` equals the pinned key.
- `test_every_unguarded_key_deletion_is_coded_or_pinned` runs the probe's sweep and asserts two things:
  - the set of raw `(record kind, key)` pairs equals `RCKEY02_SWEEP_RAW`, which holds 7 pairs;
  - the raw deletion count equals `RCKEY02_SWEEP_RAW_DELETIONS`, which is 135.
- `test_the_rckey02_pins_are_load_bearing` has two legs:
  - (a) It monkeypatches `read_model._package_outcome` to turn its KeyError into `ReadModelRefused`. It first shows
    that row 1 now gives `ReadModelRefused`. Then the shared row assertion raises AssertionError. After undo it
    passes.
  - (b) It wraps `read_model.build_results` so that deleting the unread key `terminal.sealed_at_utc` raises a raw
    KeyError. It shows that the new pair appears in the sweep. Then the sweep assertion raises AssertionError. After
    undo it passes.
- `test_the_rckey02_wrong_typed_keys_beyond_the_two_are_coded` asserts the 27 wrong-typed plants of the other nine
  keys are coded.

## Disclosures

- **Row 9 is overstated as worded.** The audit's row 9 says a wrong-typed value of any of the 11 keys escapes
  uncoded. That overstates the behaviour. Only `evaluator_output` and `cited_records` escape uncoded. The other nine
  keys give coded refusals. The pin holds the measured truth, not the audit's wording: the six raw plants in
  `RCKEY02_CARRIED`, and the 27 coded plants in their own test.
- **Nothing found beyond the Phase 87 list.** `SWEEP_BEYOND_ROWS` is none. Every raw deletion is explained by rows
  1-7.
- **Unread keys are not covered by these pins.** 64 deletions give back a normal value because the read model does
  not read those keys, for example `terminal.sealed_at_utc` and `manifest.hayes_code_commit`. These are not
  refusals and not raw exceptions. The pins neither count nor constrain them.
- **T-92-22 (accept, D92-09).** The 9 carried sites still escape uncoded. They are pinned, not fixed.

## Deviations from Plan

1. The sweep pin uses 7 kind-level pairs plus the count 135, not 135 indexed pairs, and the sweep also covers the
   package top-level keys and the event keys. Both are agent picks, listed in decisions. The type matches the plan
   (`frozenset[tuple[str, str]]`), and a fix at a single index still fails through the count.
2. A fourth new test, `test_the_rckey02_wrong_typed_keys_beyond_the_two_are_coded`, was added. It enforces the
   row-9 disclosure. Nothing was removed.
3. Two new imports were added to the test file, `demo5_citations as citations` and `demo5_report as report`. They
   are used for row 8 and for the coded class tuple.
4. The duplicated plant helpers from my first edit were folded into one `_rckey02_plant`. This was a single byte-exact
   span replacement by the scratch script `C:/temp/v80-p92/plan/92-03-replace-helpers.py`. The file stayed LF, and
   the script's temp file inside `tests/` was renamed over the target at once. Porcelain showed no stray file.
5. The verify set gained the consumption-record sweep node and `test_demo5_report_hygiene.py`, which imports from
   this file.

No forbidden command was attempted. No src file was edited. STATE.md, ROADMAP.md and REQUIREMENTS.md were not
touched.

## Self-Check: PASSED

- `tests/test_demo5_read_model.py` holds the three plan-named `def test_` lines (count 3).
- `git show --name-status --format= 7f542ecd10` gives exactly `M tests/test_demo5_read_model.py`.
- `C:/temp/v80-p92/plan/92-03-start.txt`, `92-03-sweep-probe.txt` and `92-03-pin.txt` exist.
