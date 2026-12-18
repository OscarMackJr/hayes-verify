---
phase: 90-inspection-screens
plan: 05
subsystem: demo6-console
tags: [RCVIEW-01, RCVIEW-02, D90-05, D90-08, D90-10, D90-12, D90-13, RCBND-03, RCBND-04]
requires:
  - "90-04: core collects 32; shard-6 1922 / unsharded 10326; RESULT_CODES 24; EXPLANATIONS 32"
provides:
  - "src/hayes_verify/demo6_console.py: RunRecords, read_run_records, run_status, run_results, results_download, report_download and their private helpers (_run_id_problem, _fixture_for, _read_run, _records_map, _event_states, _claim_problem, _label_problem, _build_results, _guarded_read)"
  - "src/hayes_verify/demo6_console_records.py: CONSOLE_RUN_UNKNOWN, CONSOLE_RUN_NOT_SEALED, CONSOLE_CONTROL_UNKNOWN, CONSOLE_REPORT_MISMATCH, CONSOLE_RUN_NOT_FIXTURE; stage 'inspection'"
  - "src/hayes_verify/demo6_console_pages.py: five fixed explanations"
  - "tests: 7 core tests, 1 boundary test; core and server closure pins gain the demo5 modules; shard-6 1930, unsharded 10334"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "every inspection read runs the workspace guard, then a run-id shape check, before any store read"
    - "each demo5 refusal class is returned as its own code with an empty detail"
key-files:
  created:
    - .planning/phases/90-inspection-screens/90-05-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console.py
    - src/hayes_verify/demo6_console_records.py
    - src/hayes_verify/demo6_console_pages.py
    - tests/test_demo6_console_core.py
    - tests/test_demo6_console_records.py
    - tests/test_demo6_console_boundary.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosures 1-10 of 90-05-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCVIEW-01, RCVIEW-02]
duration: about 35 min
completed: 2026-12-17
---

# Phase 90 Plan 05: Guarded inspection reads in the console core Summary

The console core now reads a run through the store under the workspace guard. It answers Run Status data, the
`build_results` view, the canonical results JSON bytes and the report text behind `claim_mismatches`. Each refusal
comes back as a code with no detail. The adapter and the views (90-07..09) never read the store or call demo5
themselves.

BASE = `7b04d8bbc37834fd785dc6882a25027fc69c60de`. Plan commit cc2e57f13d, plan sha256
`a10ab36943929735e76cd1df3bf05aea7eea75fe68c4e0d91b86765424273698` (confirmed before Task 1).
`grep -c "_review_problem_for(" src/hayes_verify/demo6_console.py` printed `4`.

## Commits

| Commit | Kind | Content |
|---|---|---|
| 6fbbc9506c | test (Task 1, RED) | five codes and explanations; stage `inspection`; five inert public reads and two inert helpers, each marked `# 90-05 skeleton`; 7 RED core tests and 1 RED boundary test; result-code pin 24 -> 29; shard row 1922 -> 1930, unsharded 10326 -> 10334 |
| 61741e15aa | feat (Task 2) | the guarded reads and the demo5 pipeline; five demo5 imports; skeleton comments removed; `demo6_console` and `demo6_console_server` closure pins gain the demo5 modules |
| (this commit) | docs | 90-05-SUMMARY.md |

`git show --name-status --format=`: 6fbbc9506c lists exactly `M` of the seven Task 1 files. 61741e15aa lists exactly
`M src/hayes_verify/demo6_console.py` and `M tests/test_demo6_console_boundary.py`.

## Decisions honoured (verbatim from 90-CONTEXT.md)

- **D90-05: Store-backed run routes.**
  - `/runs` is the index, built from `list_runs`. A run the store refuses is listed with its code, never hidden.
  - `/runs/<run_id>`: Run Status.
  - `/runs/<run_id>/results`: Results.
  - `/runs/<run_id>/controls/<control_id>`: Control Detail.
  - `/runs/<run_id>/export`, plus the two downloads (D90-11).

  A run id and a control id are shape-checked by the route pattern before any store read. A control id must be one of
  the run's manifest controls. Every new route goes into `ROUTES`, and the every-route security-header test covers
  it. GET never changes state.
- **D90-08: An unsealed run** (no package or terminal yet, for example after a crash mid-run):
  - Run Status shows the manifest, the events recorded so far with their lifecycle states, and a coded "run not
    sealed" notice.
  - Results, Control Detail and Export refuse it with that code.
  - There is no polling, because start blocks (D89-12).
- **D90-10: The coded-refusal view shows the code and a fixed explanation** (the same form as D89-08). Every refusal
  class has a fixed, plain explanation: `READ_*`, `ORIGIN_*`, `LABEL_*`, `SEMANTICS_*`, `REPORT_*` and `CITATION_*`,
  plus the console's own codes. The view also shows:
  - the fixture-run label;
  - links to Run Status and the runs index.

  It shows no detail text, path, raw value or traceback. SC2 is proved by a planted refusal for each class, and the
  plan names the class-to-test map.
- **D90-12: A claim mismatch refuses only the report.**
  - `claim_mismatches(...)` runs before the report is served. A non-empty result refuses the report download with a
    coded view that shows the mismatch count, not the lines.
  - The results JSON is still offered, because `build_results` checked its own schema.
  - Refusal is per download.
- **D90-13: The results JSON is canonical.** The `build_results` dict is serialized as UTF-8 JSON with sorted keys, in
  the same form as the console's other records, so two downloads of one run are byte-equal. A test pins this.

This plan delivers the core half of each. The routes, views and route-pattern checks are 90-06..09. RCBND-03 holds:
"consumption= and retained_set_directory are never passed".

## Agent picks (Q8), not rulings

These are Disclosures 1-10 of 90-05-PLAN.md, as implemented. Each is an agent pick (Q8), not a ruling.

1. **Module split.** The store reads and the demo5 pipeline live in the core `demo6_console.py`. There is no new read
   module.
2. **New codes** in `records.RESULT_CODES`: `CONSOLE_RUN_UNKNOWN`, `CONSOLE_RUN_NOT_SEALED`, `CONSOLE_CONTROL_UNKNOWN`
   (for 90-06), `CONSOLE_REPORT_MISMATCH`, `CONSOLE_RUN_NOT_FIXTURE`. Their explanations are in `pages.EXPLANATIONS`.
3. **Sealed** means the terminal from `read_sealed_files` is not `None`.
4. **Store refusals.** A malformed id, a `ValueError` from the store and `STORE_RUN_ABSENT` answer
   `CONSOLE_RUN_UNKNOWN`. Any other `StoreRefusedError` answers its own `STORE_*` code with an empty detail.
5. **Fixture manifest.** The corpus manifest for which `labels.fixture_manifest_bound` is true. If none is, the first
   corpus's, so that the read model refuses it.
6. **Event states** come from the event file names. A non-matching name shows as `("----", "UNRECOGNISED")`.
7. **Run Status** stays `CONSOLE_OK` for a readable run and carries the results step's code in `results_code`.
8. **Records map** is rebuilt in the core from `citations.store_citation(...)`, after
   `tests/demo5_report_support.py`, which src never imports. Its local name is `run_records`.
9. **Claim and label checks** are the private helpers `_claim_problem` and `_label_problem`, each called by bare
   global name.
10. **Refusal tuple** `_REFUSALS` holds the five demo5 classes. A refusal returns `ConsoleResult(code, "", None)`.

Executor-level picks (Q8), not rulings:
- One private `_guarded_read(workspace, run_id, real_root)` runs the guard and then `_read_run`. Each public read
  calls it inside its own `try` with the C7 arm.
- The core test file had no `_red` helper. A local `_red(capsys, label)` was added with the same form as the boundary
  file's.
- The boundary test calls the four reads first, then asserts the wrapper call counts, then that all four answered
  `CONSOLE_OK`.
- The `CLOSURE_PINS` comment sits once, on the `demo6_console` pin.

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| dispatch | HEAD 7b04d8bbc3, plan sha256 a10a..3698, `_review_problem_for(` 4 | as pre-registered |
| porcelain N0 | 266 | 266 at dispatch, after 6fbbc9506c and after 61741e15aa |
| process check | 0 | 0 before every run |
| core / boundary / records collected before | 32 / 19 / 34 | 32 / 19 / 34 (`90-05-collect0.txt`, before any edit) |
| core / boundary / records collected after | 39 / 20 / 34 | 39 / 20 / 34 (`90-05-collect.txt`) |
| shard-6 / unsharded | 1922 / 10326 -> 1930 / 10334 | `shard-6 1922 10326` before; 1930 / 10334 after |
| Task 1 RED core | exit 1, `7 failed, 32 passed` | exit 1, `7 failed, 32 passed in 5.81s` |
| Task 1 RED boundary | exit 1, `1 failed, 19 passed` | exit 1, `1 failed, 19 passed in 4.85s` |
| records + pages on the RED commit | `56 passed` | exit 0, `56 passed in 0.32s` |
| non-assertion / forbidden grep | 0 / 0 | 0 / 0 |
| skeleton count Task 1 / Task 2 | 7 / 0 | 7 / 0 |
| `len(RESULT_CODES)`, `len(STAGES)`, `len(EXPLANATIONS)` | 24 5 32 -> 29 6 37 | 24 5 32 -> 29 6 37 |
| core import lines | 14 -> 19 | 14 -> 19 |
| `demo6_console` first_party | 20 -> 25 | 20 -> 25 |
| `demo6_console_server` first_party | 23 -> 27 | 23 -> 27 |
| tops of every pin; dynamic sets | unchanged | unchanged: console 20, records 8, pages 16, server 23 |
| clean run events, controls | 7 (RECEIVED..SEALED), 21 | asserted by `test_run_inspection_reads_a_sealed_run_through_the_store` (green) |
| unsealed shape | 6 event states, `(None, None)` | asserted by `test_an_unsealed_run_reads_as_status_and_refuses_the_rest` (green) |
| `claim_mismatches` on the clean run | `[]` | `report_download` answers `CONSOLE_OK` on the clean run (green) |
| Task 2 green | `115 passed` | exit 0, `115 passed in 12.63s` |
| RED lines `claim_check` / `fixture_label` | 1 / 1 | 1 / 1 |
| `retained`/`consumption`/`publish_v67` in the three src files | 0 | 0 |
| `**` / `read_model.build_results(` / `report.render_report(` / `report.claim_mismatches(` | 0 / 1 / 1 / 1 | 0 / 1 / 1 / 1 |

`noqa` in `demo6_console.py` went from 7 to 12. These are the five new C7 arms, each with the module's precedent
comment. No figure was pre-registered for this count.

## Closure measurement (`C:/temp/v80-p90/90-05-measure.txt`, before the pin edit)

- `demo6_console`: tops 20 -> 20; first_party adds exactly `demo5_citations`, `demo5_labels`, `demo5_read_model`,
  `demo5_report`, `demo5_semantics`; dynamic unchanged.
- `demo6_console_server`: tops 23 -> 23; first_party adds exactly `demo5_citations`, `demo5_read_model`,
  `demo5_report`, `demo5_semantics`; dynamic unchanged.
- `demo6_console_pages` and `demo6_console_records`: no difference.
- `ADAPTER_EXTRA_TOPS` is still `html`, `http`, `urllib`.

The same script, run again after the pin edit, prints no difference for any of the four.

## Evidence lines

- RED (`C:/temp/v80-p90/90-05-red-evidence.txt`):
  - `FAILED tests/test_demo6_console_core.py::test_run_inspection_reads_a_sealed_run_through_the_store - AssertionError: assert 'CONSOLE_STAGE_ERROR' == 'CONSOLE_OK'`
  - `FAILED tests/test_demo6_console_core.py::test_an_unsealed_run_reads_as_status_and_refuses_the_rest - AssertionError: assert 'CONSOLE_STAGE_ERROR' == 'CONSOLE_OK'`
  - `FAILED tests/test_demo6_console_core.py::test_a_malformed_or_absent_run_id_is_unknown_before_any_store_read - AssertionError: ('read_run_records', 'SVC-xyz')`
  - `FAILED tests/test_demo6_console_core.py::test_a_claim_mismatch_refuses_only_the_report - AssertionError: assert 'CONSOLE_STAGE_ERROR' == 'CONSOLE_REPORT_MISMATCH'`
  - `FAILED tests/test_demo6_console_core.py::test_the_claim_check_is_load_bearing - AssertionError: assert 'CONSOLE_STAGE_ERROR' == 'CONSOLE_REPORT_MISMATCH'`
  - `FAILED tests/test_demo6_console_core.py::test_every_demo5_refusal_class_is_returned_as_its_code - AssertionError: ReadModelRefused`
  - `FAILED tests/test_demo6_console_core.py::test_a_non_fixture_run_label_is_refused - AssertionError: run_results`
  - `FAILED tests/test_demo6_console_boundary.py::test_console_inspection_passes_no_retained_set_and_no_consumption - assert 0 >= 1`
- post1 (`tests/test_suite_shard_partition.py tests/test_demo6_console_pages.py` on the RED commit): exit 0,
  `33 passed in 1.99s`.
- green (core, boundary, records, pages): exit 0, `115 passed in 12.63s`.
- verify set (the 15 nodes of Task 2): exit 0, `328 passed in 84.63s`, with no `FAILED` or `ERROR` line. No figure
  was pre-registered for this total.
- walk: `DANGLING 0`.
- ruff check on every edited `.py` file: `All checks passed!`. `demo6_console.py` holds no non-ASCII character, no
  tab and no line over 100 columns.
- post2 (`tests/test_planning_record_frontmatter.py`) runs after this commit. Its result goes to the orchestrator.

## Threat rows (90-05-PLAN.md T-90-32..41)

Each `mitigate` row names a test that exists in the tree at 61741e15aa and passed in the green run and the verify set:
- T-90-32: `test_a_malformed_or_absent_run_id_is_unknown_before_any_store_read`.
- T-90-33: `test_an_unsealed_run_reads_as_status_and_refuses_the_rest`.
- T-90-34: `test_a_claim_mismatch_refuses_only_the_report` and `test_the_claim_check_is_load_bearing`.
- T-90-35: `test_every_demo5_refusal_class_is_returned_as_its_code`.
- T-90-36: `test_a_non_fixture_run_label_is_refused`.
- T-90-37: `test_console_inspection_passes_no_retained_set_and_no_consumption`, plus
  `test_console_core_never_names_the_forbidden_reach` in the verify set.
- T-90-38: the boundary closure tests in the verify set, plus the measurement above.
- T-90-39: `test_run_inspection_reads_a_sealed_run_through_the_store`.

The figures table covers T-90-40 (non-assertion 0, forbidden grep 0) and T-90-41 (porcelain 266, exact name-status,
shard 1930 / 10334, `tests/test_demo6_console_workspace.py` in the verify set).

## Deviations from Plan

None that change behaviour or a figure. No STOP was reached. The executor-level picks above (`_guarded_read`, the
local `_red` helper in the core test file) fill gaps in the plan's wording. The plan's read_first names a `_red`
helper in the core test file, but no such helper existed there.

## Known Stubs

None. All seven Task 1 skeleton markers are removed (count 0).

## Self-Check: PASSED

- Files exist: the seven modified paths and this SUMMARY.
- Commits exist: 6fbbc9506c, 61741e15aa.
