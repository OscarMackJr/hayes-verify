---
phase: 90-inspection-screens
plan: 07
subsystem: demo6-console
tags: [RCVIEW-01, RCVIEW-02, D90-05, D90-08, D90-09, D90-10, D90-11, OQ-9, RCBND-04]
requires:
  - "90-06: core collects 42, boundary 21; shard-6 1934 / unsharded 10338; control_detail, run_status, list_runs value shapes"
provides:
  - "src/hayes_verify/demo6_console_views.py: render_coded_refusal, render_runs_index, render_run_status, render_results, render_control_detail, render_export; DEMO5_EXPLANATIONS (25), STORE_EXPLANATIONS (8), explanation, capped_json, CAP_BYTES 4096, TRUNCATED_NOTE"
  - "tests/test_demo6_console_views.py: 13 pure view tests; shard-6 1947, unsharded 10351"
  - "module-count pin 71 -> 72; CORE_MODULES and CLOSURE_PINS name demo6_console_views"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "views call pages.escape and the pages frame helpers as module attributes at call time: one escaping home, one frame"
    - "explanation tables keyed by module constants; a value sweep over the five demo5 modules proves completeness"
key-files:
  created:
    - src/hayes_verify/demo6_console_views.py
    - tests/test_demo6_console_views.py
    - .planning/phases/90-inspection-screens/90-07-SUMMARY.md
  modified:
    - tests/test_demo6_console_boundary.py
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
key-decisions:
  - "OQ-9 (a v8.0 research ruling) applied as worded: the pin goes 71 -> 72 and the module is named, in the commit that adds it"
  - "Disclosures 1-8 of 90-07-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCVIEW-01, RCVIEW-02]
duration: about 35 min
completed: 2026-12-17
---

# Phase 90 Plan 07: Inspection views, explanation tables and the display cap Summary

The phase's one new module, `src/hayes_verify/demo6_console_views.py`, renders every inspection screen and the
coded-refusal view as pure functions. Those screens are the runs index, Run Status, Results, Control Detail and
Export. Every view is framed by `pages._page` and escapes through `pages.escape`, both called at call time. Each demo5
refusal code (25) and each store read code (8) has one fixed plain explanation. A resolved value is shown as sorted,
indented ASCII JSON in an escaped `<pre>`, cut at 4096 bytes with a visible note. The module is named in every pin in
the commit that adds it, and the module count moves from 71 to 72.

BASE = `64e2afe958f4272adee9b387527758d15e532f92`. Plan commit cc2e57f13d, plan sha256
`57680d0cd684152254fd29929a431bb8e8b373745b1be3d122febd4d12c53720` (confirmed before Task 1).
`grep -c "def control_detail" src/hayes_verify/demo6_console.py` printed `1`.

## Commits

| Commit | Kind | Content |
|---|---|---|
| ebb3b74309 | test (Task 1, RED) | skeleton views module (10 `# 90-07 skeleton` lines); the demo1a pin 71 -> 72, with the module in `new_since_phase_23` and a Phase 90 docstring paragraph; `CORE_MODULES` and `CLOSURE_PINS["demo6_console_views"]`, with a boundary docstring line; 13 view tests; shard row |
| a0829b279d | feat (Task 2) | the two tables, `explanation`, `capped_json` and the six renderers; skeleton lines removed; `json` and `re` imported; one closing docstring line naming the cap |
| (this commit) | docs | 90-07-SUMMARY.md |

`git show --name-status --format=` output: ebb3b74309 lists `A src/hayes_verify/demo6_console_views.py`,
`A tests/test_demo6_console_views.py` and `M` for `tests/suite_shards.json`,
`tests/test_demo1a_profile_boundaries.py` and `tests/test_demo6_console_boundary.py`, and nothing else. a0829b279d
lists exactly `M src/hayes_verify/demo6_console_views.py`.

## Decisions honoured (verbatim from 90-CONTEXT.md)

- (D90-09) **Display:** each resolved value is JSON with sorted keys, indented, in an escaped `<pre>`. It is capped at a fixed
  byte size, the planner names the figure, and a visible "truncated at N bytes" note is shown. The full value is in
  the results JSON export.
- **D90-10: The coded-refusal view shows the code and a fixed explanation** (the same form as D89-08). Every refusal
  class has a fixed, plain explanation: `READ_*`, `ORIGIN_*`, `LABEL_*`, `SEMANTICS_*`, `REPORT_*` and `CITATION_*`,
  plus the console's own codes. The view also shows:
  - the fixture-run label;
  - links to Run Status and the runs index.

  It shows no detail text, path, raw value or traceback. SC2 is proved by a planted refusal for each class, and the
  plan names the class-to-test map.

OQ-9 (a binding v8.0 research ruling): "bump the module-count pin per plan and name each module". Applied: 71 -> 72,
with `demo6_console_views.py` named in `new_since_phase_23`, and `CORE_MODULES` and `CLOSURE_PINS` changed in the
same commit as the module (ebb3b74309).

Class-to-test map for this plan's half of SC2: every code of each of the six demo5 classes and the store class is
a key of its table (`test_every_demo5_refusal_code_has_a_fixed_explanation`). The view of a READ, a STORE, a console
and an unknown code shows the code, its text and the two links only
(`test_the_coded_refusal_view_shows_code_explanation_and_links_only`). A CITATION code is shown on its own
Control Detail row (`test_the_control_detail_view_shows_each_citation_row_and_its_code`). Planted refusals through
the server belong to the later route plan.

## Agent picks (Q8), not rulings

These are Disclosures 1-8 of 90-07-PLAN.md, as implemented:
1. One new module, `demo6_console_views.py`, with no `run_service_`, `demo5_` or `aa4_` prefix.
2. The views call `pages.escape`, `_page`, `_heading`, `_definitions`, `_link` and `_sentence` as module
   attributes. They do not import `html`, and pages is not edited.
3. `CAP_BYTES = 4096`. `TRUNCATED_NOTE` is "Value truncated at 4096 bytes; the full value is in the results JSON
   export."
4. There is one plain sentence per code. No text contains `\ / { } < >`, `Traceback`, `error `, `retained` or
   `consumption`; "replay set" and "ledger entry" are used instead.
5. The store table is keyed by the `run_service_store` constants (`STORE_CODES`), never by retyped strings.
6. Run Status shows an ordered list of `<sequence> <STATE>`. For a sealed run with a run label, it then shows the
   label text and the Results and Export links. Otherwise it shows the results step's code inline as a coded notice.
7. A runs-index row whose refusal is not a `STORE_*` code is the fixed sentence "A directory in the store is not a
   run directory.", with no name and no link.
8. `row["outcome"]` and `row["outcome_display"]` are rendered verbatim. The module spells no outcome literal.

Executor-level picks (Q8), within the plan's contract:
- The fixed texts are: the empty-index sentence "No run is in this workspace's store.", the explanation fallback
  "The console refused this request." (the pages fallback), and the Run Status line "The recorded events are listed
  as the store holds them; the list is not a verified chain." (D90-08). A `None` field shows as "Not given".
- Run Status decides on `sealed is True` and a run label that is a dict. The core sets the label only when the
  results step answered `CONSOLE_OK`, so the views need no import of the records module.
- The paths under a run that the server has already matched are built as `"/runs/" + run_id + suffix` and escaped by
  `_link`. Only the coded-refusal view checks the shape (`_run_path`, `citations.RUN_ID_PATTERN`), because it is the
  only view that receives a run id that may not have been checked.
- Each test sample is an in-memory module constant built from real names. There is no workspace and no run.

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| dispatch | HEAD 64e2afe958, plan sha256 5768..3720, `def control_detail` 1 | as pre-registered |
| porcelain N0 | 266 | 266 at dispatch, after ebb3b74309 and after a0829b279d |
| demo6 modules before | 4 | 4 |
| `len(outside)` before | 71 | 71 |
| shard-6 / unsharded before | 1934 / 10338 | `shard-6 1934 10338` |
| views collected | 13 | `13 tests collected` |
| shard-6 / unsharded after | 1947 / 10351, file in shard-6 | `shard-6 1947 10351 True` |
| Task 1 RED | exit 1, `12 failed, 1 passed` | exit 1, `12 failed, 1 passed in 0.31s` |
| non-assertion / forbidden grep | 0 / 0 | 0 / 0 |
| pins run (boundary alone) | exit 0 | exit 0, `21 passed in 5.90s` |
| closure measurement | `[]` | `[]`; tops 16, first_party 23, dynamic `{aa4_run_record_sink:open}`, both before the Task 1 commit and after Task 2 |
| skeleton count Task 1 / Task 2 | 10 / 0 | 10 / 0 |
| `len(outside) == 72` / module name in demo1a | 1 / at least 1 | 1 / 1 |
| post1 (partition, completeness, module scope, demo0 discovery) | exit 0 | exit 0, `29 passed in 19.48s`; no reclassification |
| `len(outside - new_since_phase_23)` | 35 | 35 (the module-scope test asserts it, and it passed in post1 and in the set) |
| `CORE_MODULES` / `EXPECTED_MODULES` | 4 / 5 | 4 / 5 |
| demo5 codes swept by value | 25 | 25 (the test's first assertion passed on the skeleton) |
| store read codes | 8 | 8 |
| Task 2 green (views + boundary + pages) | `56 passed`, RED line `views_escape` 1 | exit 0, `56 passed in 6.03s`; 1 |
| verify set | exit 0 | exit 0, `333 passed in 79.28s`; no `FAILED` or `ERROR` line |
| walk | `DANGLING 0` | `DANGLING 0` |
| other pins | unchanged | unchanged: `demo6_console*.py` other than views are byte-identical to BASE; pages EXPLANATIONS 37, RESULT_CODES 29, `consumption` in the core 1 |

## Evidence lines

- RED (`C:/temp/v80-p90/90-07-red.txt`): all 12 failures are assertions, for example
  `test_the_view_explanations_are_fixed_plain_text - assert 0 == 25` and
  `test_the_export_view_offers_two_download_links - AssertionError: assert [] == ['/runs/SVC-a...results.json']`.
  `test_the_views_module_has_one_escaping_home_and_no_outcome_literal` passed on the skeleton, as planned.
- Green: `C:/temp/v80-p90/90-07-green.txt`. Set: `90-07-set.txt`. Measure: `90-07-measure.txt` and
  `90-07-measure2.txt`.
- ruff check on every edited `.py` file: `All checks passed!`. The views module is ASCII and has no line over
  100 columns.
- Task 2 greps on the module: skeleton 0, `^import html|^from html` 0, `noqa` 0, `pages.escape(` 4. The
  case-sensitive count of `retained|consumption|publish_v67` is 0. For the case-insensitive count, see the deviation
  below.
- post2 (`tests/test_planning_record_frontmatter.py`) runs after this commit, and its result goes to the
  orchestrator.

## Threat rows (90-07-PLAN.md T-90-50..57)

Each `mitigate` row names a test that is in the tree at a0829b279d and passed in the green run and the verify set:
- T-90-50: `test_every_view_escapes_its_values`, `test_the_view_escaping_is_load_bearing` (RED line
  `views_escape`) and `test_the_views_module_has_one_escaping_home_and_no_outcome_literal`.
- T-90-51: `test_the_coded_refusal_view_shows_code_explanation_and_links_only` and
  `test_the_runs_index_view_names_refusals_without_echoing_non_run_names`.
- T-90-52: `test_every_demo5_refusal_code_has_a_fixed_explanation`.
- T-90-53: `test_every_view_has_lang_title_one_h1_and_the_fixture_label`.
- T-90-54: `test_a_value_over_the_cap_is_truncated_with_a_note`.
- T-90-55: the boundary closure, network, module-set and forbidden-reach tests, and
  `test_the_module_scope_figures_are_the_measured_set`. All of them are in the verify set.
- T-90-56 and T-90-57: covered by the figures table (non-assertion 0, forbidden grep 0, porcelain 266, exact
  name-status, shard `1947 10351 True`).

## Deviations from Plan

1. **[Rule 3 - plan contradiction] The case-insensitive forbidden-substring grep reads 5, not 0.** Task 2's action
   requires `DEMO5_EXPLANATIONS` to be keyed by the module constants. It gives `labels.ORIGIN_RETAINED_NOT_BOUND`
   as an example and says "never by retyped strings". It also forbids only *lowercase* `retained` and `consumption`.
   Five of the 25 constants have uppercase `RETAINED` or `CONSUMPTION` in their names:
   `ORIGIN_RETAINED_WITHOUT_DIGEST`, `ORIGIN_RETAINED_NOT_BOUND`, `ORIGIN_RETAINED_DISAGREES`,
   `LABEL_CONSUMPTION_TARGET_DIFFERS` and `REPORT_RETAINED_DIGEST_DIFFERS`. The verify line's
   `grep -ciE "retained|consumption|publish_v67"` therefore counts those 5 key lines. No honest implementation
   can meet both the action and that grep, because a retyped key would still contain the substring. The action was
   followed. The lowercase count is 0. The RCBND-03 sweep (`test_console_core_never_names_the_forbidden_reach`,
   case-sensitive) passes, because the module is now in `EXPECTED_MODULES`. No figure was pre-registered for this
   grep, so this is not a STOP.
2. **[Rule 3] Docstring re-wrap.** The skeleton docstring wrapped "do not / import html" so that a line began with
   `import html`. That tripped the `^import html` grep (count 1), although the AST test showed there is no import.
   In Task 2 the line was re-wrapped to "never import html" (count 0).
3. `capped_json` and the measure script are as planned. The measure file holds one extra line (the sizes) after the
   `[]` line.

## Known Stubs

None. All 10 Task 1 skeleton markers are removed (count 0).

## Self-Check: PASSED

- Files exist: `src/hayes_verify/demo6_console_views.py`, `tests/test_demo6_console_views.py`, this SUMMARY.
- Commits exist: ebb3b74309, a0829b279d.
