---
phase: 90-inspection-screens
plan: 08
subsystem: demo6-console
tags: [RCVIEW-01, D90-05, D90-08, D90-09, D90-10, SC1, SC2, RCBND-04]
requires:
  - "90-05: run_status, run_results, list_runs core reads and the console codes"
  - "90-06: control_detail with per-citation codes"
  - "90-07: demo6_console_views renderers and explanation tables; module-count pin 72"
provides:
  - "src/hayes_verify/demo6_console_server.py: GET /runs, /runs/<run_id>, /runs/<run_id>/results, /runs/<run_id>/controls/<control_id>; _RUN_ROUTE_PATTERN, _CONTROL_ROUTE_PATTERN; route subjects; _refuse_view; STATUS_OF run/control unknown 404"
  - "tests/test_demo6_console_inspection.py: 12 socketless handler tests over a real fixture run, plant helpers and plant_and_assert; shard-6 1959, unsharded 10363"
  - "CLOSURE_PINS['demo6_console_server']['first_party'] 27 -> 28 (hayes_verify.demo6_console_views)"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "route subjects: None, a review id, a run id, or a (run id, control id) pair; route_path rebuilds only from full-matched ids"
    - "in-memory store plants through a pass-through wrapper on store.read_sealed_files, each proved at the real build_results first"
key-files:
  created:
    - tests/test_demo6_console_inspection.py
    - .planning/phases/90-inspection-screens/90-08-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console_server.py
    - tests/test_demo6_console_server.py
    - tests/test_demo6_console_boundary.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosures 1-6 of 90-08-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCVIEW-01]
duration: about 45 min
completed: 2026-12-17
---

# Phase 90 Plan 08: Inspection routes and planted coded refusals Summary

The console now serves the runs index, Run Status, Results and Control Detail. Each page reads through the core
(`console.list_runs`, `run_status`, `run_results`, `control_detail`) and renders through the 90-07 views. A run id
and a control id are full-matched by the route pattern before any store read. Every non-OK inspection code renders
`views.render_coded_refusal` through one `_refuse_view`. Twelve socketless handler tests drive these routes over a
real clean fixture run in a `tempfile` workspace. They prove SC1 for the four screens and SC2 for every refusal class
except REPORT, which needs the 90-09 export route.

BASE = `f1edcf95079111fca7ffa37f2ec6d4df49cb9786`. Plan commit cc2e57f13d, plan sha256
`8290bd6271428dfd54ee748b46a486fff2fed587eca7223b9763dd0f58e7722d`. Both were confirmed before Task 1, as were
`ls src/hayes_verify/demo6_console_views.py` and `len(outside) == 72` count 1.

## Commits

| Commit | Kind | Content |
|---|---|---|
| 05bedfa412 | test (Task 1, RED) | server: imports of `demo5_citations` and `run_service_request`, plus the two route patterns (2 `# 90-08 skeleton` lines). New `tests/test_demo6_console_inspection.py` (12 tests). Header test: `CASE_KEYS` +4, and it drives `/runs` and the three run routes over an absent id. Shard row. |
| f9e70c26cf | feat (Task 2) | the views import; `match_route`, `route_path` and `_INSPECTION_KEYS`; the `STATUS_OF` entries; `_refuse_view` and the four handlers; `ROUTES` +4; second-argument annotations `object`; skeleton comments removed; Phase 90 docstring paragraph. Boundary pin: the server's `first_party` gains `demo6_console_views`. |
| (this commit) | docs | 90-08-SUMMARY.md |

`git show --name-status`: 05bedfa412 lists `M src/hayes_verify/demo6_console_server.py`, `M tests/suite_shards.json`,
`A tests/test_demo6_console_inspection.py` and `M tests/test_demo6_console_server.py`, and nothing else. f9e70c26cf
lists exactly `M src/hayes_verify/demo6_console_server.py` and `M tests/test_demo6_console_boundary.py`.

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

The export route and its two downloads (D90-05's last line, D90-11) belong to 90-09 and are not in this plan.

## Class-to-test map, with each plant's reach

The direct reach proof is `test_each_store_plant_reaches_its_intended_code`, which passed on the RED commit and in
green. `plant_and_assert` inside the route tests repeats the proof before each in-memory store plant is driven.

| Class | Code | Plant | Reach at the demo5 function | Route answer (test) |
|---|---|---|---|---|
| READ | `READ_RECORDS_UNREADABLE` | terminal bytes `b"not json"` (in-memory store plant) | `build_results` raises it | results 409 coded (`test_every_planted_refusal_renders_the_coded_view`) |
| READ | `READ_CONTROL_SET_DIFFERS` | terminal `control_accounting.pop()` (in-memory) | `build_results` raises it | results 409 coded (same) |
| ORIGIN | `ORIGIN_NO_EVIDENCE_CITED` | package control 0 `cited_records = []`, digest recomputed (in-memory) | `build_results` raises it | results 409 coded (same) |
| ORIGIN | `ORIGIN_FIXTURE_NOT_BOUND` | injection: `labels.cited_record_origins` raiser | real `LabelRefused` from the real constant | control detail 409 coded (same) |
| LABEL | `LABEL_CONSUMPTION_TARGET_DIFFERS` | injection: `read_model.build_results` raiser | real `LabelRefused` | results 409 coded (same) |
| SEMANTICS | `SEMANTICS_UNKNOWN_TOKEN` | package control 0 `applicability_source = "BOGUS_SOURCE"`, digest recomputed (in-memory) | `build_results` raises it | results 409 coded (same) |
| CITATION | `CITATION_POINTER_INVALID` | injection: first `resolve_store_citation` call raises | direct calls: `POINTER_INVALID`, `NOT_IN_RUN_RECORDS`, `RECORD_UNREADABLE`, `FORM_INVALID` each reached | control detail 200 with a coded row (`test_control_detail_resolves_each_citation_over_http`) |
| STORE | `STORE_RUN_ABSENT` | on disk: empty `runs/SVC-b*64` | store refusal | `/runs` row with code; `/runs/SVC-b*64` 404 `CONSOLE_RUN_UNKNOWN` (`test_the_runs_index_lists_every_run_and_refused_rows_by_code`) |
| STORE | `STORE_LOG_NOT_INTACT` | on disk: real run copied as `runs/SVC-c*64` | store refusal | `/runs` row; `/runs/SVC-c*64` 409 coded (both tests above) |
| CONSOLE | `CONSOLE_RUN_NOT_SEALED` | on disk: terminal, package and `0007-SEALED.json` deleted | core | status 200 with six states and the notice; results and control 409 (`test_an_unsealed_run_shows_status_and_refuses_the_rest`) |
| CONSOLE | `CONSOLE_RUN_NOT_FIXTURE` | injection: `build_results` wrapper sets the label case to `unmatched` | core label check | results 409 coded (`test_every_planted_refusal_renders_the_coded_view`) |
| REPORT | `REPORT_VALUE_UNSAFE`, `CONSOLE_REPORT_MISMATCH` | 90-09 | n/a | 90-09 |

No plant missed its code.

## Agent picks (Q8), not rulings

Disclosures 1-6 of 90-08-PLAN.md, as implemented:
1. Route shapes: `/runs`, `/runs/(<RUN_ID_PATTERN>)(/results)?` and
   `/runs/(<RUN_ID_PATTERN>)/controls/(<CONTROL_ID_PATTERN>)`, held in `_RUN_ROUTE_PATTERN` and
   `_CONTROL_ROUTE_PATTERN`. `match_route` reads both as module globals at call time, and tries the control pattern
   first.
2. Subjects: `match_route` returns `(key, subject)`. `route_path` rebuilds each new key only from full-matched ids,
   and otherwise returns `"/"`. The path for each new key is built in a private `_inspection_path`, selected by
   `_INSPECTION_KEYS`.
3. Statuses: `CONSOLE_RUN_UNKNOWN` and `CONSOLE_CONTROL_UNKNOWN` are 404 and `CONSOLE_STAGE_ERROR` is 500. Every
   other inspection code is 409.
4. `_refuse_view(handler, code, run_id, *, count=None)` serves the inspection routes. The review routes keep
   `_refuse`.
5. Plants: as in the map above. Store-byte plants are in memory through a pass-through wrapper on
   `store.read_sealed_files`, and the terminal's `package_sha256` is recomputed whenever the package changes. Every
   re-serialised document uses `run_service_chain.record_bytes`.
6. Run Status answers 200 for any `CONSOLE_OK` status, with a results-step refusal shown inline.

Executor-level picks (Q8), within the plan's contract:
- The inspection tests import `_core_approved` and `_red` from the server tests as well as the listed helpers, and
  copy neither. Their own refusal-class tuple `REFUSALS` lists the five demo5 classes, so the tests do not reach the
  core's private `_REFUSALS`.
- `_store_plant` takes the run's `RunRecords` as a positional argument: `_store_plant(monkeypatch, found,
  mutate_package, mutate_terminal)`. Each mutator maps bytes to bytes.
- Test 10 uses the first control with at least **two** citations. With only one, "still holds the other entries'
  values" would assert nothing. Such a control is also "a control with at least one citation".
- Test 11, leg `control_route_shape`: "the run pattern" is read as `"/runs/(" + RUN_ID_PATTERN + ")"`, without the
  optional `/results` group. That makes the loosened pattern's second group the control id. The disarmed request then
  reaches the core and answers `CONSOLE_CONTROL_UNKNOWN`, not `CONSOLE_ROUTE_UNKNOWN`.
- Test 9 adds the needle `unmatched` (the CONSOLE_RUN_NOT_FIXTURE plant value) to the plan's list.
- Test 2 also checks that each code sits in its own run's `<li>` row and that the index has exactly 4 rows.
- Test 12 also checks the bare Run Status path.
- The header test unpacks `CASE_KEYS[:9]` and `CASE_KEYS[9:]` on two lines, and drives the control route with
  `EMS-CTRL-001` over the absent id, before the pinned-copy corruption.
- The route handlers' second parameter is annotated `object`. The review handlers keep the name `review_id`.

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| dispatch | HEAD f1edcf9507, plan sha256 8290..722d, views module present, `len(outside) == 72` 1 | as pre-registered |
| porcelain N0 | 266 | 266 at dispatch, after 05bedfa412 and after f9e70c26cf |
| starting points | shard-6 1947 / 10351; core 42, boundary 21, records 34, server 47, pages 22, views 13; RESULT_CODES 29; EXPLANATIONS 37; tops console 20, records 8, pages 16, server 23; `consumption` in core 1; ADAPTER_EXTRA_TOPS {html, http, urllib} | all as stated (`90-08-collect0.txt`, `90-08-measure0.txt`) |
| inspection collected | 12 | `12 tests collected` |
| server collected | 47 | `47 tests collected` |
| shard-6 / unsharded | 1959 / 10363, file in shard-6 | `shard-6 1959 10363 True` |
| Task 1 RED | inspection `11 failed, 1 passed`; server `1 failed, 46 passed`; exits 1, 1 | exits 1, 1; `11 failed, 1 passed in 4.63s`; `1 failed, 46 passed in 1.72s` |
| non-assertion / forbidden grep / direct-reach in FAILED | 0 / 0 / 0 | 0 / 0 / 0 |
| skeleton count Task 1 / Task 2 | 2 / 0 | 2 / 0 |
| `demo6_console_views` in server, Task 1 | 0 | 0 |
| post1 | exit 0 | exit 0, `37 passed` |
| server `first_party` | 27 -> 28 | 28; measurement differs only by `hayes_verify.demo6_console_views` (`90-08-measure.txt`) |
| server tops / ADAPTER_EXTRA_TOPS | 23 unchanged / unchanged | 23 / `['html', 'http', 'urllib']` |
| server import lines | +3 | +3 (`demo5_citations`, `run_service_request`, `demo6_console_views`) |
| clean run | 21 controls, 24 cited entries, 7 events | 21 controls asserted; plants reach their codes on the real 7-event run (the unsealed test sees the first 6 states) |
| Task 2 green | 12 + 47 + 21 = `80 passed`; RED lines `route_shape`, `control_route_shape` once each | exit 0, `80 passed in 23.93s`; 1 / 1 |
| verify set | exit 0 | exit 0, `345 passed in 95.73s`; no FAILED or ERROR line |
| walk | `DANGLING 0` | `DANGLING 0` |
| Task 2 greps | noqa 0; store import 0; `retained|consumption|publish_v67` (case-insensitive) 0; `views.render_coded_refusal(` 1 | 0 / 0 / 0 / 1 |

The 24-cited-entries figure was not counted separately. The tests assert per-control citation behaviour, not the
total.

## Evidence lines

- RED (`C:/temp/v80-p90/90-08-red-inspection.txt`, `90-08-red-server.txt`): every FAILED line is an assertion. For
  example, `test_the_runs_index_lists_every_run_and_refused_rows_by_code - assert 404 == 200` and
  `test_every_route_response_carries_the_security_headers - AssertionError: assert {...} == {...}`.
  `test_each_store_plant_reaches_its_intended_code` passed.
- Green: `90-08-green.txt`. Set: `90-08-set.txt`. Walk: `90-08-walk.txt`. Measure: `90-08-measure.txt`.
- ruff check on every edited `.py` file: `All checks passed!`. `ruff format --diff` reports both edited `.py` files
  already formatted. Both are ASCII with no line over 100 columns.
- post2 (`tests/test_planning_record_frontmatter.py`) runs after this commit, and its result goes to the
  orchestrator.

## Threat rows (90-08-PLAN.md T-90-58..67)

Each `mitigate` row names a test that is in the tree at f9e70c26cf and passed in green and in the verify set:
T-90-58 (`test_a_malformed_run_or_control_id_never_reaches_the_store`,
`test_a_control_id_outside_the_manifest_is_refused_without_echo`), T-90-59 (`test_the_route_shape_check_is_load_bearing`,
RED lines printed), T-90-60 (`test_the_coded_view_echoes_nothing_from_the_store`), T-90-61
(`test_each_store_plant_reaches_its_intended_code`, `plant_and_assert`), T-90-62
(`test_every_inspection_screen_shows_the_fixture_label`), T-90-63 (`test_no_inspection_get_changes_state`), T-90-64
(`test_every_route_response_carries_the_security_headers`, whose keys equal `set(server.ROUTES)`), T-90-65
(`test_an_unsealed_run_shows_status_and_refuses_the_rest`), T-90-66 (boundary closure tests in the set; store-import
grep 0), T-90-67 (porcelain 266, exact name-status, shard one-liner).

## Deviations from Plan

None that change a figure or a contract. The executor-level picks above are interpretations within the plan's text,
disclosed as picks. One Task 2 edit-script run aborted before writing, on a docstring anchor mismatch caught by its
own count assert, and touched nothing. The rerun (`C:/temp/v80-p90/90-08-edit2.py`) also applied the two single-line
wraps that `ruff format --diff` asked for.

## Known Stubs

None. Both Task 1 skeleton markers are removed (count 0).

## Self-Check: PASSED

- Files exist: `src/hayes_verify/demo6_console_server.py`, `tests/test_demo6_console_inspection.py`, this SUMMARY.
- Commits exist: 05bedfa412, f9e70c26cf.
