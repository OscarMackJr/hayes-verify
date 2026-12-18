---
phase: 90-inspection-screens
verified: 2026-12-18T04:39:18Z
status: human_needed
score: 3/3 roadmap success criteria verified; 87/87 plan must-have truths verified
overrides_applied: 0
human_verification:
  - test: "Dispose of the three open code-review Warnings CR90-WR-01, CR90-WR-02 and CR90-WR-03 (90-REVIEW.md, e1d915d453)"
    expected: "A developer ruling for each one: fix it in a gap plan, carry it to a named later phase, or accept it with a rationale. Until that ruling exists, each stays open. This report does not accept or resolve any of them."
    why_human: "The developer has not ruled on these Warnings. Each one is confirmed present in the code at 645649b8ab, but none breaks a roadmap success criterion or a plan must-have as written. Whether each one blocks Phase 90 is a judgement for the developer, and an agent may not record a ruling (CLAUDE.md § Human checkpoints)."
deferred:
  - truth: "The inspection screens look right and are usable in a real browser (visual appearance, accessibility, the full journey)"
    addressed_in: "Phase 91"
    evidence: "Phase 91 SC1: 'The checkpoint record holds the developer's verbatim ruling on the journey, accessibility and usability' (RCEND-01)"
  - truth: "The full governed suite runs green against the v7.2 baseline after Phase 90"
    addressed_in: "Phase 91"
    evidence: "Phase 91 SC2: 'Pre-registration is committed alone before the suite runs; classification shows no unregistered red against FINDINGS 0' (RCEND-02; v8.0 Q7)"
  - truth: "The shard-6 seconds figure is re-measured after 64 new tests (CR90-IN-08 / CR89-IN-13)"
    addressed_in: "Phase 91"
    evidence: "ROADMAP Phase 89 close note: 'Carried to Phase 91: ... the CR89-IN-13 shard-6 re-measure'"
---

# Phase 90: Inspection Screens Verification Report

**Phase Goal:** Run Status, Results, Control Detail and Export render from the store, the read model, the label and
citation helpers and the report. Every screen carries the fixture-run label, and every refusal shows a coded-refusal
view instead of a traceback (Q3).
**Verified:** 2026-12-18T04:39:18Z
**Status:** human_needed
**Re-verification:** No. This is the initial verification.
**Scope:** The source surface is `git diff --name-only 37dda54ee9 645649b8ab -- . ':!.planning'`, 14 files:
5 under `src/hayes_verify/demo6_console*.py` and 9 under `tests/`. The review commit is e1d915d453. The working tree
porcelain count is 266, equal to N0, and none of the 14 files is modified in the working tree.

## Goal Achievement

### Roadmap Success Criteria

| # | Success criterion | Status | Evidence |
|---|---|---|---|
| SC1 | Socketless handler tests render each inspection screen over a fixture run and show the fixture-run label (RCVIEW-01). | VERIFIED | `test_every_inspection_screen_shows_the_fixture_label` drives `/runs`, `/runs/<id>`, `/runs/<id>/results` and `/runs/<id>/controls/<c>` over a real sealed fixture run through `server.make_handler`. It asserts 200, the label `pages.escape(labels.RUN_LABEL_FIXTURE)`, each security header exactly once, the 21 control links, and the manifest target, commit and count. `test_the_export_page_offers_two_downloads` covers Export (200 and the label). The label is printed by `pages._page` (demo6_console_pages.py:211), and every view goes through it; `test_every_view_has_lang_title_one_h1_and_the_fixture_label` checks this. All of these tests pass in my run. |
| SC2 | A planted refusal for each read-model and report refusal class renders the coded-refusal view (RCVIEW-01). | VERIFIED (with a note) | `test_every_planted_refusal_renders_the_coded_view` covers READ (READ_RECORDS_UNREADABLE and READ_CONTROL_SET_DIFFERS), ORIGIN (ORIGIN_NO_EVIDENCE_CITED and ORIGIN_FIXTURE_NOT_BOUND), SEMANTICS (UNKNOWN_TOKEN_CODE), LABEL (LABEL_CONSUMPTION_TARGET_DIFFERS), CONSOLE_RUN_NOT_FIXTURE and STORE_LOG_NOT_INTACT. Each case is 409 and shows the code, its fixed explanation, the label and both links. `test_each_store_plant_reaches_its_intended_code` first proves that each store plant reaches its code at the real `build_results`. REPORT is covered by `test_a_report_refusal_renders_the_coded_view`: a backtick in fixture_statement reaches REPORT_VALUE_UNSAFE at the real `render_report`. `test_the_coded_view_echoes_nothing_from_the_store` shows no path, detail, planted value, "Traceback" or "error " reaches the page. Every demo5 code has a fixed explanation, swept by value from the five modules (`test_every_demo5_refusal_code_has_a_fixed_explanation`). **Note:** CITATION renders as its own coded row inside a 200 Control Detail page, as D90-09 specifies, not as a full-page view (`test_control_detail_resolves_each_citation_over_http`). That row fires only under a monkeypatched `resolve_store_citation`, because the resolution is self-referential on real bytes (CR90-IN-04, Info). |
| SC3 | Export returns the `render_report` Markdown with `claim_mismatches == []` and the results JSON, writing no file (RCVIEW-02). | VERIFIED | `report_download` (demo6_console.py:1010-1043) renders the report once and runs `report.claim_mismatches` against the run's own records map. It returns CONSOLE_OK only when the list is empty; otherwise it returns CONSOLE_REPORT_MISMATCH with the count. `test_the_downloads_are_served_unaltered_with_attachment_headers` checks that report.md equals the core value encoded UTF-8, as `text/markdown; charset=utf-8` with an attachment disposition. It also checks results.json against `results_download`, which returns `records.record_bytes(build_results)`, and that two downloads are byte-equal. `test_a_claim_mismatch_refuses_only_the_report_download` and the core's `test_the_claim_check_is_load_bearing` show the mismatch check is not vacuous. `test_no_file_is_written_during_a_download` spies on builtins.open, io.open, Path.open and os.open, has a positive control, and checks the workspace digest listing is unchanged. |

### Plan must-have truths (87 across 9 plans)

I read the `must_haves.truths` of every plan. The table summarises them by plan. A truth counts as VERIFIED when its
named test exists, passes in my run, and the code path it names is present at 645649b8ab. For the RED-discipline
truths, I checked the commit order: each plan has a `test(90-0N)` commit before its `fix`/`feat` commit. I did not
re-execute the RED runs; their figures rest on the SUMMARY record.

| Plan | Truths | Status | Key evidence (code read and test passing) |
|---|---|---|---|
| 90-01 (D90-01/02/04: same-origin POST, cookie cases) | 8 | VERIFIED | `post_origin_allowed`, `_origin_matches` and `_fetch_site_same_origin` (server:218-241) are called before `_read_form` (server:544-551). The load-bearing legs `same_origin_rule`, `same_origin_origin` and `same_origin_fetch_site` are present. Under R90-E1, commit 0b91697d96 is exactly a one-line `Origin:` addition and nothing else. T-90-03 is an `accept` row with a rationale, superseding T-89-81. |
| 90-02 (CR89-IN-01..04, CR89G-IN-05) | 9 | VERIFIED | HEAD has no body, a 405 carries `Allow` built from ROUTES (server:564-567), port 80 is refused, a bind failure writes `console refused: CONSOLE_BIND_FAILED` and returns 2 (server:915-919), and the Target refusal page carries links. |
| 90-03 (D90-03 Cc/Cf approver, R90-P1) | 9 | VERIFIED | `import unicodedata` is in records, and `approver_problem` and `_has_control_or_format` are present. Commit c4980641a0 raises the `def test_` counts records 15→16, core 26→28 and server 46→47. That is +1/+2/+1, which reconciles Disclosure 2. |
| 90-04 (CR89-IN-07..10) | 8 | VERIFIED | A FileExistsError maps to APPROVAL_EXISTS (core:594-595), `_write_once` handles review.json, and `_review_problem_for` and `_NOT_THIS_REVIEW_DETAIL` are present. |
| 90-05 (core inspection reads, 5 refusal classes) | 12 | VERIFIED | `_read_run` checks the shape before any store read (core:849-868). `_build_results` passes the explicit keywords only and catches `_REFUSALS` as codes. `_label_problem` produces CONSOLE_RUN_NOT_FIXTURE, the stage-error form is present, and `test_console_inspection_passes_no_retained_set_and_no_consumption` passes (see CR90-IN-07 for its gap). |
| 90-06 (control_detail, review_run_id, R90-P2) | 9 | VERIFIED | `_cited_entries` and `store.read_consumption` take exactly the three keywords (core:1093-1097). The core test asserts `total == 24` cited entries (test_demo6_console_core.py:1347), which settles Disclosure 4. `test_the_only_consumption_reach_is_the_read_only_ledger_call` passes. |
| 90-07 (views module, explanations, 4096 cap) | 11 | VERIFIED | `demo6_console_views.py` is 388 lines of pure renderers, using `pages.escape` and `pages._page`. Its `def test_` count is 13. The profile-boundary pin `len(outside) == 72` names the module (test_demo1a_profile_boundaries.py:1601-1605). |
| 90-08 (runs index, Status, Results, Control Detail routes) | 11 | VERIFIED | `_RUN_ROUTE_PATTERN` and `_CONTROL_ROUTE_PATTERN` are full-match. Four GET routes are in ROUTES (server:883-886), and each calls the core and goes through `_refuse_view` → `views.render_coded_refusal`. `test_demo6_console_inspection.py` has 21 tests after 90-09. |
| 90-09 (ledger link, Start redirect, Export) | 10 | VERIFIED | `_redirect_run_id` → 303 to `run_status` (server:728-769), and `_run_line` goes through `console.review_run_id`. Export holds three routes (server:887-889), and `_download` uses the fixed filenames. In `tests/suite_shards.json`, shard-6 is 1968 and unsharded is 10372. |

**Score:** 3/3 roadmap success criteria and 87/87 plan must-have truths verified.

### Required Artifacts

| Artifact | Expected | Status | Details |
|---|---|---|---|
| `src/hayes_verify/demo6_console.py` | Guarded inspection reads, control_detail, review_run_id, report and results downloads | VERIFIED | 1148 lines; wired from the server's inspection handlers |
| `src/hayes_verify/demo6_console_views.py` | Pure inspection renderers, explanation tables, display cap | VERIFIED | 388 lines; imported by the server (`views.render_*`) |
| `src/hayes_verify/demo6_console_server.py` | Same-origin rule, 7 new GET routes, export, redirect | VERIFIED | 933 lines; ROUTES holds the inspection and export keys |
| `src/hayes_verify/demo6_console_pages.py` | RUNS_PATH, refusal links, RUN_NOT_STARTED_TEXT, the fixture label in `_page` | VERIFIED | Used by both the views and the server |
| `src/hayes_verify/demo6_console_records.py` | Cc/Cf approver check, new result codes | VERIFIED | `import unicodedata`; approver_problem is wired from approve_review |
| `tests/test_demo6_console_inspection.py` | Socketless handler tests for SC1/SC2/SC3 | VERIFIED | 21 tests, all passing |
| `tests/test_demo6_console_views.py` | Pure view tests | VERIFIED | 13 tests, all passing |

### Key Link Verification

| From | To | Via | Status |
|---|---|---|---|
| ConsoleHandler POST branch | `post_origin_allowed` | called before `_read_form` | WIRED (server:544) |
| `_get_run_status` / `_get_run_results` / `_get_control_detail` / `_get_runs` | `console.run_status` / `run_results` / `control_detail` / `list_runs` | core calls with `state.workspace` and `real_root` | WIRED (server:796-831) |
| `_refuse_view` | `views.render_coded_refusal` | every non-OK inspection code | WIRED (server:788-793) |
| Export handlers | `console.report_download` / `results_download` | bytes served unaltered | WIRED (server:854-870) |
| `report_download` | `report.render_report` → `report.claim_mismatches` → `_claim_problem` | one render, one check | WIRED (core:1026-1040) |
| `_build_results` | `read_model.build_results` | keywords package, manifest, terminal, events and fixture_manifest only | WIRED (core:916-922) |
| `review_run_id` | `store.read_consumption` | one call with three keywords | WIRED (core:1093) |
| `_post_start` | `route_path("run_status", run_id)` | 303 when `_redirect_run_id` gives an id | WIRED (server:765-767) |
| `approve_review` | `records.approver_problem` | core call | WIRED (core:579) |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|---|---|---|---|---|
| Run Status view | manifest, event_states, run_label | `store.read_run` and `read_sealed_files` → `_build_results` | Yes: the tests use a real sealed fixture run (7 events, 21 controls) | FLOWING |
| Results view | `build_results` dict | `read_model.build_results` over the store bytes | Yes | FLOWING |
| Control Detail | row and cited entries | `build_results` row, `labels.cited_record_origins`, `citations.resolve_store_citation` | Yes (24 entries resolved) | FLOWING. The resolved value is the package's own descriptor, a self-referential resolution (CR90-IN-04). |
| report.md / results.json | text and bytes | `render_report` / `record_bytes(build_results)` | Yes; byte-equal to the core | FLOWING |
| Authorization and Result run line | run_id | store ledger via `read_consumption` | Yes; survives a restart (`test_a_review_links_to_its_run_after_a_restart`) | FLOWING |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| The phase's named test set | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock` over the 13 named files plus `test_demo0_component_discovery.py` and `test_planning_record_frontmatter.py` (output in C:/temp/v80-p90/90-verify-pytest.txt) | `328 passed in 72.77s`, EXIT=0, read from the pytest summary line itself | PASS |
| VALIDATION phase-wide extra file | `pytest ... tests/test_demo0_execution_path_reconciliation.py` (C:/temp/v80-p90/90-verify-reconciliation.txt) | `34 passed in 25.67s`, EXIT=0 | PASS |
| R90-E1 amendment scope | `git show --stat 0b91697d96` | 1 file, 1 insertion (`"Origin: http://" + HOST + "\r\n"`) | PASS |
| 90-03 derived baseline | `grep -c "^def test_"` at 621c2a56ce and at c4980641a0 | records 15→16, core 26→28, server 46→47 | PASS |
| 90-07 needle (lowercase) | `grep -cE "retained\|consumption\|publish_v67"` on the views module | 0 (case-insensitive: 5, all upper-case refusal-code constants) | PASS (see CR90-IN-01) |
| Shard figures | `grep` in `tests/suite_shards.json` | shard-6 collected 1968, unsharded_collected 10372 | PASS |

The full suite was not run. Under v8.0 Q7, Phase 91 owns it.

### Probe Execution

No probe is declared by any 90 plan or SUMMARY, and this phase is not a migration or tooling phase. Probe step: not
applicable.

### Threat-model audit (CLAUDE.md rule)

I parsed the **last** `<threat_model>` block of each of the nine PLAN.md files with a script, covering every row
rather than a sample. The script is at
`C:\Users\OMack\AppData\Local\Temp\claude\s\868834545744\scratchpad\threat_audit.py`.

- It found 77 rows (T-90-01..77): 74 `mitigate` and 3 `accept` (T-90-03, T-90-29 and T-90-47).
- Each accept row carries a rationale.
- Every `mitigate` row names either a `test_` function that exists in `tests/` or a concrete command.
- No row names a missing test, and no row lacks a named check.

### Requirements Coverage

| Requirement | Source plans | Description | Status | Evidence |
|---|---|---|---|---|
| RCVIEW-01 | 90-01..09 (`requirements:`; every SUMMARY has `requirements-contributed`) | Run Status, Results and Control Detail render from the store, `build_results` and the helpers, show the fixture label on every screen, and show a coded-refusal view for every read-model and report refusal. | SATISFIED (code); the box is unticked, which is correct until close | SC1 and SC2 above |
| RCVIEW-02 | 90-05, 90-07, 90-09 | Export serves `render_report` Markdown (with `claim_mismatches == []`) and the results JSON as downloads, writing no file. | SATISFIED (code); the box is unticked, which is correct until close | SC3 above |

Carried-findings work maps onto RCVIEW-01 through the plans' frontmatter:

- CR89G-WR-01/02 and CR89G-IN-01/02/03/05;
- CR89-IN-01..04 and CR89-IN-07..10.

REQUIREMENTS.md maps no other ID to Phase 90, so there are no orphaned requirements. Every SUMMARY's
`requirements-completed` is `[]`. REQUIREMENTS.md lines 87 and 90 are still `[ ]` and the traceability rows still read
"Pending". Ticking them is a close-time step, by hand.

### Anti-Patterns Found

The debt-marker scan (TBD/FIXME/XXX/TODO/HACK/placeholder) over the 14 files found nothing.

| File | Line | Pattern | Severity | Impact |
|---|---|---|---|---|
| demo6_console_server.py | 842-851 | CR90-WR-01: Export page offered (200, two links) for a sealed run whose results step refuses; both downloads then 409; Run Status hides Export in the same case | WARNING (open, unruled) | The screens disagree; the refusal code is hidden behind an offer |
| demo6_console_views.py / pages.py | 268-297 / 211 | CR90-WR-02: `_page` prints RUN_LABEL_FIXTURE unconditionally; a CONSOLE_RUN_NOT_FIXTURE run's Run Status renders its manifest under the fixture banner | WARNING (open, unruled) | The SC1 refusal case is still labelled fixture; this is defence in depth (the console passes no replay set) |
| demo6_console.py / server.py | 579-584 / 703-717 | CR90-WR-03: approver check precedes the existence check, so a blank or Cc/Cf approver posted to an approved review renders an empty form (422) that hides the recorded approver | WARNING (open, unruled) | Misreports the approval state |
| views / pages / core / tests | — | CR90-IN-01..09 (needle case-sensitivity, dead ENVELOPE_MALFORMED branch, hard-coded 4096, self-referential citation resolution, stored Cc/Cf approver unchecked, bare run_note code, keyword-only replay-set check, shard seconds, no link back to the start result) | INFO | Carried; none breaks an SC |

I confirmed by reading the code at 645649b8ab that all three Warnings are present. No test pins the behaviours the
reviewer reproduced.

### Orchestrator-noted disclosures (each judged)

1. **R90-E1.** The 90-01 Task 2 green STOP (1 failed, 41 passed) was resolved by the developer-ruled Task 1 amendment,
   commit 0b91697d96. The ruling is recorded in 90-CHECKPOINT-EXEC-RULINGS.md. The amendment commit is exactly the
   one-line Origin header the ruling scopes, and it sits before the fix commit 0bff98099b. Judged: genuine developer
   ruling; the scope is respected.
2. **90-03 skipped its pre-edit collect baseline; the before-counts were derived.** I cross-checked independently: the
   `def test_` counts at 621c2a56ce against c4980641a0 are +1/+2/+1 (records/core/server), matching the plan's figures.
   Judged: a process deviation, but the figures are reconciled.
3. **90-07 needle grep.** The case-insensitive count is 5 and the lowercase count is 0. All five hits are upper-case
   refusal-code constants used as explanation-table keys, not reaches. Judged: acceptable as code. The sweep blind spot
   remains open as CR90-IN-01.
4. **90-08 did not count the 24 cited entries separately.** The 90-06 core test asserts `total == 24`
   (test_demo6_console_core.py:1347), and it passes in my run. Judged: covered by a test.
5. **90-09 followed Disclosure 4 over Task 2's "byte-identical" sentence.** The Start result page gains a `/runs` link,
   as D90-07 requires, and no test pins the old bytes. The residue is CR90-IN-02, the dead ENVELOPE_MALFORMED branch
   that lacks the link. Judged: acceptable deviation, disclosed in the SUMMARY.
6. **CR90-WR-01..03 are open and undisposed.** They are recorded above as open WARNINGs and routed to the developer as
   the one human-verification item. They are **not** accepted or resolved here.
7. **90-VALIDATION.md is still `status: draft`, with the latency box unticked and `wave_0_complete: false`.** The full
   suite was not run; v8.0 Q7 defers it to Phase 91. Judged: a record item to fix before or at close. Closing the phase
   activates the VALIDATION-draft rule, so the status should be finalised in the close commit. This is not a goal gap.

### Human Verification Required

#### 1. Disposition of review Warnings CR90-WR-01, CR90-WR-02 and CR90-WR-03

**Test:** Read 90-REVIEW.md § Warnings and rule on each Warning: fix it in a gap plan, carry it to a named phase, or
accept it with a rationale.
**Expected:** A recorded developer ruling per Warning. A partial ruling closes only the Warnings it names.
**Why human:** No success criterion or must-have fails as written, but each Warning is a real, reproduced behaviour on
an inspection or authorization screen:

- WR-01: an Export offer contradicts Run Status.
- WR-02: the fixture banner appears over a run the core refuses as non-fixture.
- WR-03: a recorded approval is hidden.

Whether they block the phase is the developer's call. An agent may not rule.

The browser journey (visual appearance, accessibility, usability) also needs a human. It is deferred to Phase 91
(RCEND-01), so it is listed under `deferred` and not repeated here.

### Gaps Summary

No goal gap was found. The three roadmap success criteria hold in the code and in passing tests:

- 328 named tests passed, plus 34 reconciliation tests.
- All 87 plan must-have truths are backed by named tests that exist and pass.
- Every one of the 77 threat rows names an existing enforcing check, or is an `accept` with a rationale.

The status is `human_needed`, not `passed`, because three reviewer Warnings (CR90-WR-01..03) are confirmed present and
have no developer disposition. Two of them bear on the phase goal's own terms:

- WR-02 concerns the fixture-run label "everywhere".
- WR-01 concerns the coded refusal versus the Export offer.

Other open items:

- 90-VALIDATION.md is still a draft. It should be finalised at close.
- REQUIREMENTS.md RCVIEW-01/02 should be ticked by hand at close.

---

_Verified: 2026-12-18T04:39:18Z_
_Verifier: Claude (gsd-verifier)_
