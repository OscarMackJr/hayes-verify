---
phase: 85-suite-precheck-code-fixes
plan: 10
subsystem: demo5-driver-and-read-model
tags: [CDFIX-02, CDFIX-03, R85-E3, CR85-WR-03, CR85-WR-04, gap-closure]
requires: [85-09]
provides:
  - "scripts/demo5_real_render.py: the output-dir emptiness probe is wrapped; a raise prints `error resolve: <ExcType>` and returns 7, never a traceback or a path"
  - "tests/test_demo5_real_render_driver.py: test_an_unlistable_output_dir_exits_7_without_a_traceback; DT collects 21"
  - "tests/test_demo5_read_model.py: EXPECTED_MISSING_KEY_DETAIL, one added per-plant equality assertion, test_the_missing_key_details_are_load_bearing; RT collects 63"
  - "tests/suite_shards.json: shard-1 collected 377, unsharded_collected 10072"
affects: [86]
tech-stack:
  added: []
  patterns:
    - "an in-memory Path.iterdir stand-in armed for one directory only, as armed_rglob is"
    - "a merged-check mutant of _records_shape_problem run through the per-plant test body, survivors collected"
key-files:
  created:
    - .planning/phases/85-suite-precheck-code-fixes/85-10-SUMMARY.md
  modified:
    - scripts/demo5_real_render.py
    - tests/test_demo5_real_render_driver.py
    - tests/test_demo5_read_model.py
    - tests/suite_shards.json
key-decisions:
  - "Planner pick per the review text (not a ruling): the output-dir probe counts as stage resolve with code 7; no new code (D85-05)"
requirements-completed: []
requirements-contributed: [CDFIX-02, CDFIX-03]
duration: 25min
completed: 2026-12-13
---

# Phase 85 Plan 10: Driver probe and missing-key detail gap closure (CR85-WR-03, CR85-WR-04) Summary

The driver's output-directory emptiness probe no longer escapes as a traceback that prints the path:
a raise there is a resolve hit, `error resolve: <ExcType>`, exit 7, nothing written (D82-02,
D85-05..07). Each CDFIX-02 missing-key plant now pins its own refusal detail, enforced by one added
assertion and shown load-bearing by the review's merged-check mutant, which survived all five plants
before the assertion and dies on the four non-control plants after it (D85-08). Both fixed RED
first and additively under R85-E3. No `src/` change.

## Commits

| Task | Commit | Message |
|---|---|---|
| 1 RED | 74d1b70821 | test(85-10): unlistable output dir leg for CR85-WR-03, RED (CDFIX-03; R85-E3, D82-02) |
| 1 fix | d5b0f19ab4 | fix(85-10): output-dir probe is a resolve hit with code 7, never a traceback (CDFIX-03; CR85-WR-03, D82-02) |
| 2 RED | bb4f521ade | test(85-10): merged-detail mutant leg for CR85-WR-04, RED (CDFIX-02; R85-E3, D85-08) |
| 2 fix | b6746c6115 | fix(85-10): each missing-key plant pins its own refusal detail (CDFIX-02; CR85-WR-04, D85-08) |
| 3 | 25839e429f | chore(85-10): reconcile shard-1 collected count after the Phase 85 gap tests (CDFIX-01, CDFIX-02, CDFIX-03) |

## Findings

| Finding | RED commit | Fixing commit | Named test |
|---|---|---|---|
| CR85-WR-03 | 74d1b70821 | d5b0f19ab4 | tests/test_demo5_real_render_driver.py::test_an_unlistable_output_dir_exits_7_without_a_traceback |
| CR85-WR-04 | bb4f521ade | b6746c6115 | tests/test_demo5_read_model.py::test_the_missing_key_details_are_load_bearing; test_a_missing_run_record_key_refuses_with_a_code (added assertion) |

WR-03 stage and code: planner pick per the review text (not a ruling). The probe sits in the
path-resolution step between the two guarded resolve calls, so it is stage `resolve`, code 7. D85-05
keeps codes 7-10 and none is added. `main`'s docstring now says the output-directory probe counts as
resolve (7).

WR-04 fix: exactly one added line, the last line of `test_a_missing_run_record_key_refuses_with_a_code`:
`assert message[len(UNREADABLE_PREFIX) :] == EXPECTED_MISSING_KEY_DETAIL[plant], message`. The
removed-line count over BASE..HEAD of `RT` is 0; every existing assertion is byte-identical and in
order. `src/hayes_verify/demo5_read_model.py` is not edited (`SRC_DIFF=0`).

## RED and GREEN evidence (verbatim)

Task 1 RED (`C:/temp/v72-p85/85-10-wr03-red.txt`, exit 1):

```
FAILED tests/test_demo5_real_render_driver.py::test_an_unlistable_output_dir_exits_7_without_a_traceback
E   AssertionError: assert 'PermissionError' == 7
1 failed, 20 passed in 5.03s
```

Raw-exception grep: 0. Task 1 GREEN (`85-10-wr03-green.txt`, exit 0): `21 passed in 4.86s`; ruff
`All checks passed!`; `occupied = ` grep 1; forbidden-form grep 0; removed-assert count 0.

Task 2 RED (`C:/temp/v72-p85/85-10-wr04-red.txt`, exit 1):

```
FAILED tests/test_demo5_read_model.py::test_the_missing_key_details_are_load_bearing
E   AssertionError: mutant survives: ['terminal_no_manifest_sha256', 'terminal_no_package_sha256', 'terminal_no_terminal_state', 'accounting_row_no_control_id', 'package_control_no_control_id']
E   assert ['terminal_no...o_control_id'] == ['terminal_no...ifest_sha256']
1 failed, 62 passed in 5.19s
```

All four non-control plants NAMED; raw-exception grep 0. Task 2 GREEN (`85-10-wr04-green.txt`, RT
plus purity and hygiene, exit 0): `89 passed in 10.95s`; ruff `All checks passed!`; added-assertion
grep 1; forbidden-form grep 0.

## Collect and shard manifest

`--collect-only` (`85-10-collect.txt`): `test_suite_precheck_scripts 36`,
`test_demo5_real_render_driver 21`, `test_demo5_read_model 63` (120 collected), matching the
pre-registered figures. Dispatch-time figures also matched: DT 20 and RT 62 in the RED runs.

`tests/suite_shards.json`: shard-1 `collected` 365 -> 377 and `unsharded_collected` 10060 -> 10072,
the 12 gap nodes (10 precheck from 85-09, 1 driver, 1 read model). `seconds`, file lists and every
other shard unchanged; `tests/suite_estimates.json` unchanged. Manifest set (`85-10-manifest.txt`,
partition, six-tools, completeness, manifest-untracked pin): exit 0, `61 passed in 39.33s`.

## Gate and walk

Gap gate (`85-10-gate.txt`): exit 0, `205 passed in 84.60s (0:01:24)`, no failed, error or skipped.
Walk (`85-10-walk.txt`): `DANGLING 0`. Porcelain count 266 after every commit (PORC0 266).

## R85-E3 closing table

| Finding | Plan | RED commit | Fixing commit |
|---|---|---|---|
| CR85-WR-01 | 85-09 | 79a66ed0fa | 28dfcb427b |
| CR85-WR-02 | 85-09 | 79a66ed0fa | 28dfcb427b |
| CR85-WR-03 | 85-10 | 74d1b70821 | d5b0f19ab4 |
| CR85-WR-04 | 85-10 | bb4f521ade | b6746c6115 |
| CR85-IN-01 | 85-09 | 79a66ed0fa | 28dfcb427b |
| CR85-IN-02 | 85-09 | 79a66ed0fa | 28dfcb427b |

CR85-IN-03..08 carry to Phase 86's disposition table per R85-E3; this plan does not fix them.

## Deviations from Plan

1. Task 3 step 1 says to edit `tests/suite_shards.json` with the Edit tool. The two count lines were
   changed with an anchored `sed -i` substitution instead. The diff is exactly the two value lines,
   and LF endings and the trailing LF are kept. Recorded; no effect on content.

No STOP condition occurred.

## Known Stubs

None.

## Self-Check: PASSED

All five task commits exist in `git log`. The four modified files and this SUMMARY exist.
