---
phase: 90-inspection-screens
verified: 2026-12-18T14:40:21Z
status: passed
score: 3/3 roadmap success criteria verified; 103/103 plan must-have truths verified (87 from 90-01..09, 7 from 90-10, 9 from 90-11)
overrides_applied: 0
re_verification:
  previous_status: human_needed
  previous_score: 3/3 roadmap success criteria; 87/87 plan must-have truths
  previous_report: ed081831a0
  gaps_closed:
    - "CR90-WR-01: the Export page no longer offers downloads while the results step refuses (90-10, R90-C1)"
    - "CR90-WR-02 (Run Status part): a CONSOLE_RUN_NOT_FIXTURE run's Run Status is the 409 coded view with no manifest and no events (90-10, R90-C1)"
    - "CR90-WR-03: a recorded approval is checked before the approver, so a refused approver on an approved review answers CONSOLE_APPROVAL_EXISTS (90-10, R90-C1)"
    - "CR90G-WR-01: the Export page withholds a refused report link and shows its code (and the mismatch count), and results.json stays offered (90-11, R90-C2 read per R90-C6)"
  gaps_remaining: []
  regressions: []
  dispositions:
    - "CR90G-WR-02, including the runs-index residue of CR90-WR-02: accepted and disclosed under R90-C3"
    - "90-11 Disclosure 3 (the race between the run_status and report_download reads): recorded agent pick, disclosed, not tested"
    - "CR90G2-IN-01 and CR90G2-IN-02: Info, disclosed and carried under R90-C4"
    - "CR90-IN-01..09 and CR90G-IN-01..03: carried to Phase 91 under R90-C5"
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
**Verified:** 2026-12-18T14:40:21Z (initial verification 2026-12-18T04:39:18Z, ed081831a0)
**Status:** passed
**Re-verification:** Yes. This follows gap plans 90-10 (R90-C1) and 90-11 (R90-C2 read per R90-C6), and the two gap
re-reviews 90-REVIEW-GAPS.md (9dee4fbbbd) and 90-REVIEW-GAPS2.md (5d07fdd748). See § Re-verification below. The
sections from § Goal Achievement through § Gaps Summary are the initial report, kept in full. Where the re-verification
changes a judgement, a dated note is added and the original text is left in place.
**Scope (initial):** The source surface is `git diff --name-only 37dda54ee9 645649b8ab -- . ':!.planning'`, 14 files:
5 under `src/hayes_verify/demo6_console*.py` and 9 under `tests/`. The review commit is e1d915d453. The working tree
porcelain count is 266, equal to N0, and none of the 14 files is modified in the working tree.
**Scope (re-verification):** `git diff --name-status 645649b8ab HEAD -- . ':!.planning'` at HEAD 5d07fdd748 lists 7
files: `demo6_console.py`, `demo6_console_server.py`, `demo6_console_views.py`, `tests/suite_shards.json` and the
inspection, core and server test files. They are touched only by e365a4d4aa, 07b1f1fac0, 830df3f31a and 44269a60f9.
The porcelain count is 266 before and after this re-verification, and none of the 7 files is modified in the working
tree.

## Re-verification (2026-12-18T14:40:21Z)

### What I checked, and how

I did not rely on the SUMMARYs. For each disposition I read the code at HEAD 5d07fdd748 and the named tests, and I ran
the tests myself with `./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock`. I ran one pytest at a time,
with no `--basetemp`, and not the full suite (v8.0 Q7). Outputs are in
`C:/Users/OMack/AppData/Local/Temp/claude/s/830551175274/scratchpad/`.

| Run | Files | Result |
|---|---|---|
| The 90-10/90-11 verify set (`rv-set.txt`) | every `tests/test_demo6_console_*.py`, `test_demo1a_profile_boundaries.py`, `test_lint_line_length_regression.py`, `test_demo0_component_discovery.py`, `test_demo0_execution_path_reconciliation.py`, the two `test_run_service_crash_matrix.py` dynamic-name nodes, `test_suite_shard_partition.py`, `test_suite_shard_completeness.py`, `test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` | **364 passed in 111.24s**, exit 0, read from the pytest summary line. This matches the 90-11 pre-registered `364`. |
| Inspection, views, server and core (`rv-four.txt`) | the four files | **129 passed in 23.70s**, exit 0 |
| Per-file collection (`--co -q`) | the eight demo6 files | inspection **25**, views **13**, server **48**, core **43**, pages 22, records 34, boundary 21, workspace 55. The total is **261**, matching the 90-11 figure `259 -> 261`. |
| `tests/test_planning_record_frontmatter.py` | run after this file was written | see § Post-write check |

### Disposition of each Warning, probed in the code

| Finding | Ruling | Disposition | Evidence at HEAD |
|---|---|---|---|
| CR90-WR-01 | R90-C1 (gap plan) | **FIXED** by 90-10 | `_get_run_export` (server:861-882): after the `sealed` check, a `results_code` other than `CONSOLE_OK` goes to `_refuse_view` with that code (server:870-873). `test_the_export_page_refuses_when_the_results_step_refuses` (inspection:963) covers a clean positive control (200 with the report link), then two plants: the `READ_CONTROL_SET_DIFFERS` store plant (proved first by `plant_and_assert`) and the label plant (`CONSOLE_RUN_NOT_FIXTURE`). Each plant asserts its `run_status` preconditions, then a 409 coded `/export` with no `/export/report.md` and no `/export/results.json`, both downloads 409 with the code, and Run Status with no Export link. It passes. |
| CR90-WR-02, Run Status part | R90-C1 (gap plan) | **FIXED** by 90-10 | `_get_run_status` (server:820-831) sends `CONSOLE_RUN_NOT_FIXTURE` to `_refuse_view`. `test_a_non_fixture_run_status_is_refused_without_its_manifest` (inspection:1004) proves the four needles on a clean page. It shows that the scope leg (`READ_CONTROL_SET_DIFFERS`) is still 200 inline. On the label leg it asserts 409, `_coded`, and that none of the needles, the target repository or `unmatched` appears. It passes. |
| CR90-WR-02, runs-index residue | R90-C3 (accept and disclose) | **ACCEPTED**, not fixed. See CR90G-WR-02 below. | `_get_runs` and `list_runs` are unchanged. The index still prints manifest rows inside the fixture-banner frame. |
| CR90-WR-03 | R90-C1 (gap plan) | **FIXED** by 90-10 | `approve_review` (core:581-586): the `path.is_symlink() or path.exists()` → `CONSOLE_APPROVAL_EXISTS` check now comes before `records.approver_problem`. `test_a_recorded_approval_wins_over_a_refused_approver` (core:1421) covers `""`, `"   "`, `"Ada\x01"` and `"Ada\u200bLovelace"`, each `CONSOLE_APPROVAL_EXISTS`, with the bytes unchanged and the approver read back. `test_a_refused_approver_on_an_approved_review_answers_approval_exists` (server:1499) asserts 409, the code and its explanation, no `name="approver"`, no `\x01` or `\u200b`, and the bytes unchanged. The Authorization page still shows the approver and `Approved at`. Both pass. |
| CR90G-WR-01 | R90-C2, read per R90-C6 ("Per-download") | **FIXED** by 90-11 | `_get_run_export` calls `console.report_download` after the results check (server:876). `CONSOLE_OK` renders the unchanged page. Any other code renders `views.render_export(subject, report_code=..., count=...)` at **200**, with `count` only for `CONSOLE_REPORT_MISMATCH` (server:877-882). `render_export` (views:384-412) withholds the report link when `report_code` is set, shows `REPORT_WITHHELD_TEXT`, `_code_block` and the optional `Mismatched claims`, and always keeps results.json, Run status and Runs. `test_the_export_page_withholds_a_refused_report_link` (inspection:1053) and `test_the_export_page_shows_the_mismatch_count_in_place_of_the_report_link` (inspection:1116) both pass. The page remains 200 (not 409), which matches R90-C6. |
| CR90G-WR-02 | R90-C3 (accept and disclose) | **ACCEPTED** (disposition, not a gap) | See § Dispositions. |

### Plan must-have truths, 90-10 (7) and 90-11 (9)

| Plan | Truth (short) | Status | Evidence |
|---|---|---|---|
| 90-10 | CR90-WR-01 Export refuses a refusing results step | VERIFIED | above; the test passes |
| 90-10 | CR90-WR-02 Run Status refuses `CONSOLE_RUN_NOT_FIXTURE` with no manifest; other codes still inline | VERIFIED | above; the test passes |
| 90-10 | CR90-WR-03 a recorded approval wins, in the core and through the handler | VERIFIED | above; both tests pass. The handler test covers blank, Cc and Cf; whitespace is covered by the core test. |
| 90-10 | Every existing demo6 test passes unchanged | VERIFIED | all 261 demo6 tests pass in the 364 set |
| 90-10 | RED discipline (2/1/1 failed by assertion) | VERIFIED (order); counts rest on the SUMMARY | test commit e365a4d4aa precedes fix 07b1f1fac0; e365a4d4aa touches only tests and shards; I did not re-execute RED |
| 90-10 | Figures 21→23, 42→43, 47→48; shard 1972/10376; no pin moves | VERIFIED, superseded by 90-11 | inspection is now 25 (+2 from 90-11), core 43, server 48. `RESULT_CODES` 29 and `EXPLANATIONS` 37, measured in-process. |
| 90-10 | Scope fence: no CR90-IN item touched | VERIFIED | 07b1f1fac0 touches only the core and the server, at the three fix sites. The CR90-IN residues (for example IN-02's dead branch and IN-01's needle) are still present. |
| 90-11 | `REPORT_VALUE_UNSAFE`: 200, no report link, code shown, results.json once, no echo; report.md 409, results.json 200 | VERIFIED | `test_the_export_page_withholds_a_refused_report_link` passes, including the plant proof, the preconditions, `BACKTICK not in body` and the restoration leg with an equal `_digest_listing` |
| 90-11 | `CONSOLE_REPORT_MISMATCH`: 200, count shown, never a line, results.json once | VERIFIED | the mismatch test passes. In-process I also found the exact pair `<dt>Mismatched claims</dt>\n<dd>2</dd>` in `render_export(..., report_code=CONSOLE_REPORT_MISMATCH, count=2)`, which is tighter than the test's `">2<"` (CR90G2-IN-02). |
| 90-11 | Clean run unchanged; default `render_export` sha256 `8c303aad...7043` | VERIFIED | I computed `sha256(render_export("SVC-" + "a"*64))` = `8c303aad5605ea61b042f758657b0ac54b32c2319bbb76fa51bf309e8a6f7043` from `src/` of this repository (module `__file__` checked) |
| 90-11 | The 90-10 results-step refusal is unchanged | VERIFIED | `test_the_export_page_refuses_when_the_results_step_refuses` passes; server:870-873 is unchanged |
| 90-11 | The docstring states the true invariant; the false 90-10 clause is gone | VERIFIED | `grep -c "never offers a download that would refuse"` on the server is 0. The plan 11 paragraph (server docstring) states the two-step rule and names the race (Disclosure 3). `CR90G-WR-01` appears 2 times. |
| 90-11 | Adapter only: core, pages and records byte-unchanged since BASE; no import added | VERIFIED | `git diff --quiet 57927244f1 HEAD --` on the three files exits 0. 44269a60f9 touches only the server and the views. |
| 90-11 | RED discipline (2 failed at `report link offered`) | VERIFIED (order); counts rest on the SUMMARY | 830df3f31a (tests and shards only) precedes 44269a60f9. The assertion message `"report link offered"` is present in both tests. |
| 90-11 | Figures: inspection 25; shard-6 1974, unsharded 10378; set 364 | VERIFIED | collection 25; `suite_shards.json` shard-6 `collected` 1974, `unsharded_collected` 10378, 65 files; set 364 passed |
| 90-11 | Scope fence: CR90G-WR-02 and the Info items untouched | VERIFIED | `_get_runs` is unchanged. `render_coded_refusal` still adds the self-link (CR90G-IN-01). The `_post_approve` refusal still has `links=()` (CR90G-IN-02). |

**Score:** 3/3 roadmap success criteria, and 103/103 plan must-have truths (87 + 7 + 9).

### Success criteria after the gap plans

- **SC1** still holds. The fixture-run label test passes. For the label case, Run Status is now the coded view, which
  carries the label through `_page` (D90-10), so it is still labelled.
- **SC2** still holds. `test_every_planted_refusal_renders_the_coded_view` and
  `test_a_report_refusal_renders_the_coded_view` pass.
- **SC3** is strengthened. Export now offers report.md only when `report_download`, including `claim_mismatches == []`,
  answers OK. Results.json is served unaltered, and `test_no_file_is_written_during_a_download` passes.

### Threat-model audit of 90-10 and 90-11 (CLAUDE.md rule)

I parsed the **last** `<threat_model>` block of both plans with a script, covering every row rather than a sample. The
script is `C:/Users/OMack/AppData/Local/Temp/claude/s/830551175274/scratchpad/threat_audit_rv.py`.

- There are 16 rows, T-90-78..93, and all are `mitigate`.
- Every row names either an existing `test_` function or a concrete command (`git diff --quiet`, porcelain, sha256,
  `cmp`, greps).
- The only tokens not found as `def test_` are test-file names: `test_demo1a_profile_boundaries`,
  `test_suite_shard_partition` and `test_suite_shard_completeness`. Each exists as a file under `tests/` and ran in
  the set.

### Dispositions (recorded as dispositions, not gaps)

1. **CR90G-WR-02, accepted under R90-C3** ("Accept and disclose (Recommended)").
   - The runs index (`GET /runs`) still shows a non-fixture run's target repository and commit under the fixture-run
     label.
   - So does Run Status when the results step refuses with a code other than `CONSOLE_RUN_NOT_FIXTURE`, for example an
     unsealed run or a `READ_*` code.
   - Per the ruling's scope, this also covers the runs-index residue of CR90-WR-02.
   - In practice the console passes no replay set or ledger value, so every stored run is labelled fixture. The
     defence-in-depth gap is accepted, not fixed.
2. **90-11 Disclosure 3 race, disclosed.**
   - `_get_run_export` reads twice: `run_status`, then `report_download`.
   - If the store changes between the two reads, a results-level code (`STORE_*`, `CONSOLE_STAGE_ERROR`) can be shown
     in place of the report link on a 200 page, while results.json stays linked and its download re-checks on its own
     (a refused download, never a wrong byte).
   - The reviewer's probe P3 reproduced exactly this. It is named in the server docstring.
   - It is an agent pick (Q8), not a ruling, and it is not tested. The docstring's "offers no download that would
     refuse" holds except for this disclosed race.
3. **CR90G2-IN-01, Info, carried under R90-C4.** `render_export` treats any non-None `report_code`, `CONSOLE_OK`
   included, as a refusal. I confirmed in-process that `render_export(rid, report_code=CONSOLE_OK)` withholds the
   report link. The only caller branches on OK first, so nothing ships wrong.
4. **CR90G2-IN-02, Info, carried under R90-C4.** The mismatch test's `">2<"` assertion is loose. The generic
   report-step refusal path (`CONSOLE_STAGE_ERROR`) has no test, though the reviewer's probe P2 shows it is correct.
5. **CR90-IN-01..09, carried to Phase 91 under R90-C5.** They are needle case-sensitivity, the dead
   ENVELOPE_MALFORMED branch, the hard-coded 4096, the self-referential citation resolution, the stored Cc/Cf approver
   left unchecked, the bare run_note code, the keyword-only replay-set check, the shard seconds, and no link back to
   the start result.
6. **CR90G-IN-01..03, carried to Phase 91 under R90-C5.**
   - IN-01: the Run Status refusal links to itself.
   - IN-02: the APPROVAL_EXISTS page has no Authorization link.
   - IN-03: the narrow concurrent-approve 422 form race.
   None is fixed in Phase 90, and none is in 90-11.

R90-C4 ("One more round max") is satisfied. The 90-11 re-review covered only the 90-11 diff, found 0 Critical and
0 Warning, and its two Info items are disclosed and carried above. No further gap plan is due.

### Status decision (re-verification)

Every Warning is now either fixed or ruled:

- CR90-WR-01: fixed.
- CR90-WR-02: the Run Status part is fixed; the runs-index residue is accepted under R90-C3.
- CR90-WR-03: fixed.
- CR90G-WR-01: fixed per R90-C6.
- CR90G-WR-02: accepted under R90-C3.

Every Info item is carried by R90-C4 or R90-C5. All three SC and all 103 truths are verified. The only human-only item,
the browser journey, is deferred to Phase 91 (RCEND-01). The status is therefore **passed**. The initial report's one
human-verification item, the disposition of CR90-WR-01..03, was performed by the developer as R90-C1
(90-CHECKPOINT-CLOSE-RULINGS.md), and no agent ruled it.

The close-time record items from the initial report are still open and are not goal gaps:

- 90-VALIDATION.md is still `status: draft` with `wave_0_complete: false`.
- REQUIREMENTS.md RCVIEW-01/02 (lines 87 and 90) are still `[ ]` and "Pending".

Both are for the hand close.

### Post-write check

`tests/test_planning_record_frontmatter.py` was run after this file was written: **15 passed in 17.14s**. The
re-verification debt-marker scan of `git diff 645649b8ab HEAD -- src tests` added lines found 0 TBD/FIXME/XXX/TODO/HACK,
and neither WR-03 test file holds a literal U+200B byte (count 0 each).

---

## Goal Achievement

### Roadmap Success Criteria

| # | Success criterion | Status | Evidence |
|---|---|---|---|
| SC1 | Socketless handler tests render each inspection screen over a fixture run and show the fixture-run label (RCVIEW-01). | VERIFIED | `test_every_inspection_screen_shows_the_fixture_label` drives `/runs`, `/runs/<id>`, `/runs/<id>/results` and `/runs/<id>/controls/<c>` over a real sealed fixture run through `server.make_handler`. It asserts 200, the label `pages.escape(labels.RUN_LABEL_FIXTURE)`, each security header exactly once, the 21 control links, and the manifest target, commit and count. `test_the_export_page_offers_two_downloads` covers Export (200 and the label). The label is printed by `pages._page` (demo6_console_pages.py:211), and every view goes through it; `test_every_view_has_lang_title_one_h1_and_the_fixture_label` checks this. All of these tests pass in my run. |
| SC2 | A planted refusal for each read-model and report refusal class renders the coded-refusal view (RCVIEW-01). | VERIFIED (with a note) | `test_every_planted_refusal_renders_the_coded_view` covers READ (READ_RECORDS_UNREADABLE and READ_CONTROL_SET_DIFFERS), ORIGIN (ORIGIN_NO_EVIDENCE_CITED and ORIGIN_FIXTURE_NOT_BOUND), SEMANTICS (UNKNOWN_TOKEN_CODE), LABEL (LABEL_CONSUMPTION_TARGET_DIFFERS), CONSOLE_RUN_NOT_FIXTURE and STORE_LOG_NOT_INTACT. Each case is 409 and shows the code, its fixed explanation, the label and both links. `test_each_store_plant_reaches_its_intended_code` first proves that each store plant reaches its code at the real `build_results`. REPORT is covered by `test_a_report_refusal_renders_the_coded_view`: a backtick in fixture_statement reaches REPORT_VALUE_UNSAFE at the real `render_report`. `test_the_coded_view_echoes_nothing_from_the_store` shows no path, detail, planted value, "Traceback" or "error " reaches the page. Every demo5 code has a fixed explanation, swept by value from the five modules (`test_every_demo5_refusal_code_has_a_fixed_explanation`). **Note:** CITATION renders as its own coded row inside a 200 Control Detail page, as D90-09 specifies, not as a full-page view (`test_control_detail_resolves_each_citation_over_http`). That row fires only under a monkeypatched `resolve_store_citation`, because the resolution is self-referential on real bytes (CR90-IN-04, Info). |
| SC3 | Export returns the `render_report` Markdown with `claim_mismatches == []` and the results JSON, writing no file (RCVIEW-02). | VERIFIED | `report_download` (demo6_console.py:1010-1043) renders the report once and runs `report.claim_mismatches` against the run's own records map. It returns CONSOLE_OK only when the list is empty; otherwise it returns CONSOLE_REPORT_MISMATCH with the count. `test_the_downloads_are_served_unaltered_with_attachment_headers` checks that report.md equals the core value encoded UTF-8, as `text/markdown; charset=utf-8` with an attachment disposition. It also checks results.json against `results_download`, which returns `records.record_bytes(build_results)`, and that two downloads are byte-equal. `test_a_claim_mismatch_refuses_only_the_report_download` and the core's `test_the_claim_check_is_load_bearing` show the mismatch check is not vacuous. `test_no_file_is_written_during_a_download` spies on builtins.open, io.open, Path.open and os.open, has a positive control, and checks the workspace digest listing is unchanged. |

Line references in this initial section are at 645649b8ab. After 90-10 and 90-11 some server and views line numbers
have moved; the re-verification section cites HEAD.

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

**Score (initial):** 3/3 roadmap success criteria and 87/87 plan must-have truths verified. With 90-10 and 90-11, the
re-verification score is 103/103; see above.

### Required Artifacts

| Artifact | Expected | Status | Details |
|---|---|---|---|
| `src/hayes_verify/demo6_console.py` | Guarded inspection reads, control_detail, review_run_id, report and results downloads | VERIFIED | 1148 lines; wired from the server's inspection handlers. Re-verification: `approve_review` existence-before-approver order (90-10). |
| `src/hayes_verify/demo6_console_views.py` | Pure inspection renderers, explanation tables, display cap | VERIFIED | 388 lines; imported by the server (`views.render_*`). Re-verification: `render_export(run_id, *, report_code=None, count=None)` and `REPORT_WITHHELD_TEXT` (90-11). |
| `src/hayes_verify/demo6_console_server.py` | Same-origin rule, 7 new GET routes, export, redirect | VERIFIED | 933 lines; ROUTES holds the inspection and export keys. Re-verification: the `_get_run_export` results and report checks, and the `_get_run_status` label refusal (90-10, 90-11). |
| `src/hayes_verify/demo6_console_pages.py` | RUNS_PATH, refusal links, RUN_NOT_STARTED_TEXT, the fixture label in `_page` | VERIFIED | Used by both the views and the server; unchanged by 90-10 and 90-11 |
| `src/hayes_verify/demo6_console_records.py` | Cc/Cf approver check, new result codes | VERIFIED | `import unicodedata`; approver_problem is wired from approve_review; unchanged by 90-10 and 90-11 |
| `tests/test_demo6_console_inspection.py` | Socketless handler tests for SC1/SC2/SC3 | VERIFIED | 21 tests at the initial verification; **25** at re-verification, all passing |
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
| `approve_review` | `records.approver_problem` | core call | WIRED (core:579; at HEAD core:584, after the existence check) |
| `_get_run_export` (90-10) | `status.value["results_code"]` → `_refuse_view` | a non-OK results code refuses the page | WIRED (HEAD server:870-873) |
| `_get_run_status` (90-10) | `_refuse_view(handler, records.CONSOLE_RUN_NOT_FIXTURE, subject)` | the label code only | WIRED (HEAD server:826-828) |
| `_get_run_export` (90-11) | `console.report_download` → `views.render_export(report_code=, count=)` | a refusing report step withholds only the report link | WIRED (HEAD server:876-882) |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|---|---|---|---|---|
| Run Status view | manifest, event_states, run_label | `store.read_run` and `read_sealed_files` → `_build_results` | Yes: the tests use a real sealed fixture run (7 events, 21 controls) | FLOWING |
| Results view | `build_results` dict | `read_model.build_results` over the store bytes | Yes | FLOWING |
| Control Detail | row and cited entries | `build_results` row, `labels.cited_record_origins`, `citations.resolve_store_citation` | Yes (24 entries resolved) | FLOWING. The resolved value is the package's own descriptor, a self-referential resolution (CR90-IN-04). |
| report.md / results.json | text and bytes | `render_report` / `record_bytes(build_results)` | Yes; byte-equal to the core | FLOWING |
| Authorization and Result run line | run_id | store ledger via `read_consumption` | Yes; survives a restart (`test_a_review_links_to_its_run_after_a_restart`) | FLOWING |
| Export page report slot (90-11) | `report_answer.code` / `.value` | `console.report_download` over the store bytes | Yes: real REPORT plant and in-memory mismatch plant, each proved first | FLOWING |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| The phase's named test set | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock` over the 13 named files plus `test_demo0_component_discovery.py` and `test_planning_record_frontmatter.py` (output in C:/temp/v80-p90/90-verify-pytest.txt) | `328 passed in 72.77s`, EXIT=0, read from the pytest summary line itself | PASS |
| VALIDATION phase-wide extra file | `pytest ... tests/test_demo0_execution_path_reconciliation.py` (C:/temp/v80-p90/90-verify-reconciliation.txt) | `34 passed in 25.67s`, EXIT=0 | PASS |
| R90-E1 amendment scope | `git show --stat 0b91697d96` | 1 file, 1 insertion (`"Origin: http://" + HOST + "\r\n"`) | PASS |
| 90-03 derived baseline | `grep -c "^def test_"` at 621c2a56ce and at c4980641a0 | records 15→16, core 26→28, server 46→47 | PASS |
| 90-07 needle (lowercase) | `grep -cE "retained\|consumption\|publish_v67"` on the views module | 0 (case-insensitive: 5, all upper-case refusal-code constants) | PASS (see CR90-IN-01) |
| Shard figures | `grep` in `tests/suite_shards.json` | shard-6 collected 1968, unsharded_collected 10372 | PASS (initial; now 1974 / 10378 after 90-10 and 90-11) |
| Re-verification verify set | the 90-11 verify set, see § Re-verification (`rv-set.txt`) | `364 passed in 111.24s`, exit 0 | PASS |
| Re-verification four files | inspection, views, server, core (`rv-four.txt`) | `129 passed in 23.70s`, exit 0 (25 + 13 + 48 + 43) | PASS |
| Default Export bytes | in-process `sha256(views.render_export("SVC-" + "a"*64))` | `8c303aad5605ea61b042f758657b0ac54b32c2319bbb76fa51bf309e8a6f7043` | PASS |
| False docstring clause | `grep -c "never offers a download that would refuse"` on the server | 0 | PASS |
| Adapter only (90-11) | `git diff --quiet 57927244f1 HEAD --` core, pages, records | exit 0 | PASS |
| Shard figures (re-verification) | `json.load(tests/suite_shards.json)` | shard-6 1974, unsharded 10378, 65 files | PASS |

The full suite was not run. Under v8.0 Q7, Phase 91 owns it.

### Probe Execution

No probe is declared by any 90 plan or SUMMARY, and this phase is not a migration or tooling phase. Probe step: not
applicable. The same holds for 90-10 and 90-11.

### Threat-model audit (CLAUDE.md rule)

I parsed the **last** `<threat_model>` block of each of the nine PLAN.md files with a script, covering every row
rather than a sample. The script is at
`C:\Users\OMack\AppData\Local\Temp\claude\s\868834545744\scratchpad\threat_audit.py`.

- It found 77 rows (T-90-01..77): 74 `mitigate` and 3 `accept` (T-90-03, T-90-29 and T-90-47).
- Each accept row carries a rationale.
- Every `mitigate` row names either a `test_` function that exists in `tests/` or a concrete command.
- No row names a missing test, and no row lacks a named check.

Re-verification: T-90-78..93 (90-10 and 90-11) were audited the same way. All 16 are `mitigate`, and every one names
an existing check. See § Re-verification.

### Requirements Coverage

| Requirement | Source plans | Description | Status | Evidence |
|---|---|---|---|---|
| RCVIEW-01 | 90-01..10 (`requirements:`; every SUMMARY has `requirements-contributed`) | Run Status, Results and Control Detail render from the store, `build_results` and the helpers, show the fixture label on every screen, and show a coded-refusal view for every read-model and report refusal. | SATISFIED (code); the box is unticked, which is correct until close | SC1 and SC2 above; 90-10 strengthens the label case |
| RCVIEW-02 | 90-05, 90-07, 90-09, 90-10, 90-11 | Export serves `render_report` Markdown (with `claim_mismatches == []`) and the results JSON as downloads, writing no file. | SATISFIED (code); the box is unticked, which is correct until close | SC3 above; 90-10 and 90-11 remove the two offered-then-refused cases |

Carried-findings work maps onto RCVIEW-01 through the plans' frontmatter:

- CR89G-WR-01/02 and CR89G-IN-01/02/03/05;
- CR89-IN-01..04 and CR89-IN-07..10.

REQUIREMENTS.md maps no other ID to Phase 90, so there are no orphaned requirements. Every SUMMARY's
`requirements-completed` is `[]`, including 90-10 and 90-11. REQUIREMENTS.md lines 87 and 90 are still `[ ]` and the
traceability rows still read "Pending". Ticking them is a close-time step, by hand.

### Anti-Patterns Found

The debt-marker scan (TBD/FIXME/XXX/TODO/HACK/placeholder) over the 14 files found nothing.

| File | Line | Pattern | Severity | Impact |
|---|---|---|---|---|
| demo6_console_server.py | 842-851 | CR90-WR-01: Export page offered (200, two links) for a sealed run whose results step refuses; both downloads then 409; Run Status hides Export in the same case | WARNING (initial: open, unruled). **Re-verification: FIXED by 90-10 under R90-C1.** | The screens disagree; the refusal code is hidden behind an offer |
| demo6_console_views.py / pages.py | 268-297 / 211 | CR90-WR-02: `_page` prints RUN_LABEL_FIXTURE unconditionally; a CONSOLE_RUN_NOT_FIXTURE run's Run Status renders its manifest under the fixture banner | WARNING (initial: open, unruled). **Re-verification: the Run Status part is FIXED by 90-10 under R90-C1; the runs-index residue is ACCEPTED under R90-C3 as part of CR90G-WR-02.** | The SC1 refusal case is still labelled fixture; this is defence in depth (the console passes no replay set) |
| demo6_console.py / server.py | 579-584 / 703-717 | CR90-WR-03: approver check precedes the existence check, so a blank or Cc/Cf approver posted to an approved review renders an empty form (422) that hides the recorded approver | WARNING (initial: open, unruled). **Re-verification: FIXED by 90-10 under R90-C1.** | Misreports the approval state |
| views / pages / core / tests | — | CR90-IN-01..09 (needle case-sensitivity, dead ENVELOPE_MALFORMED branch, hard-coded 4096, self-referential citation resolution, stored Cc/Cf approver unchecked, bare run_note code, keyword-only replay-set check, shard seconds, no link back to the start result) | INFO | Carried; none breaks an SC. **Re-verification: carried to Phase 91 under R90-C5.** |
| demo6_console_server.py | HEAD 861-882 | CR90G-WR-01: Export offered report.md while only the report step refused | WARNING. **FIXED by 90-11 under R90-C2 read per R90-C6.** | An offered download that then refuses |
| demo6_console_server.py / views | `_get_runs`; Run Status for non-label codes | CR90G-WR-02: a non-fixture run's manifest under the fixture label wherever the label was never checked | WARNING. **ACCEPTED under R90-C3.** | Defence in depth; every stored run is fixture-labelled in practice |
| server / views | — | CR90G-IN-01..03 (Run Status refusal self-link, APPROVAL_EXISTS page without an Authorization link, concurrent-approve 422 form race) | INFO | **Carried to Phase 91 under R90-C5** |
| views / inspection tests | views:384-406 | CR90G2-IN-01 (`report_code=CONSOLE_OK` withholds the link) and CR90G2-IN-02 (loose `">2<"`; generic report-step code untested) | INFO | **Disclosed and carried under R90-C4** |

I confirmed by reading the code at 645649b8ab that all three Warnings were present at the initial verification. No
test pinned the behaviours the reviewer reproduced at that time. At HEAD, each fixed behaviour is pinned by a named
test that passes (see § Re-verification). The re-verification debt-marker scan of the 90-10 and 90-11 diffs found no
TBD/FIXME/XXX.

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
   the one human-verification item. They are **not** accepted or resolved here. **Re-verification note:** the developer
   ruled R90-C1 ("Gap plan now, all three (Recommended)"). 90-10 fixed WR-01 and WR-03 and the Run Status part of
   WR-02, and R90-C3 accepted the runs-index residue. No agent ruled any of them.
7. **90-VALIDATION.md is still `status: draft`, with the latency box unticked and `wave_0_complete: false`.** The full
   suite was not run; v8.0 Q7 defers it to Phase 91. Judged: a record item to fix before or at close. Closing the phase
   activates the VALIDATION-draft rule, so the status should be finalised in the close commit. This is not a goal gap.
   **Re-verification note:** still `draft` at HEAD; unchanged judgement.

Re-verification additions, each judged:

8. **90-10 deviations** (90-10-SUMMARY § Deviations):
   - The Edit tool wrote a literal U+200B, which was replaced by the escape before the RED commit.
   - Two `ruff format` hunks were already present at BASE.
   - The plant proof is inlined.
   Judged: none changes a figure, contract or assertion. The test lines use the `\u200b` escape (confirmed in the
   server test source).
9. **90-11 deviations** (90-11-SUMMARY § Deviations 1-5):
   - The comment is wrapped.
   - The call goes through a local `page`.
   - The parenthesised literal is in place.
   - A self-introduced format hunk was corrected before commit.
   - The ancestry check used `git rev-list` because the guard denies `git merge-base`.
   Judged: cosmetic and process only. The server code and the default `render_export` sha256 confirm that the
   behaviour is unchanged.
10. **90-10 and 90-11 agent picks (Q8), not rulings.**
    - 90-10: Disclosures 1-4, which cover the adapter fix site, the WR-02 approach, the core WR-03 fix site and the
      test names.
    - 90-11: Disclosures 1-5. These include the Disclosure 3 race, recorded under § Dispositions.
    Judged: within the rulings' scope. R90-C6 explicitly chose the 200 per-download page.
11. **RED figures** for both gap plans rest on the SUMMARY record. I verified the commit order and file lists, not a
    re-execution, which is the same standard as the initial report.

### Human Verification Required

None open at re-verification.

The initial report's item, kept here as a record:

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

**Outcome:** The developer performed this item as R90-C1 (90-CHECKPOINT-CLOSE-RULINGS.md), with the follow-on
rulings R90-C2..C6. It is closed.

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

**Re-verification (2026-12-18T14:40:21Z):** There is still no goal gap, and the status is now `passed`.

- The 364-test verify set and the 129-test four-file run both pass.
- All 103 must-have truths hold.
- The 16 new threat rows all name existing checks.
- Every Warning is fixed or ruled: CR90-WR-01/03 fixed; CR90-WR-02 fixed for Run Status, with the runs-index residue
  accepted under R90-C3; CR90G-WR-01 fixed per R90-C6; CR90G-WR-02 accepted under R90-C3.
- All Info items are carried under R90-C4 and R90-C5.
- The 90-11 Disclosure 3 race is disclosed.

The two close-time record items above remain for the hand close.

---

_Verified: 2026-12-18T14:40:21Z (re-verification; initial 2026-12-18T04:39:18Z)_
_Verifier: Claude (gsd-verifier)_
