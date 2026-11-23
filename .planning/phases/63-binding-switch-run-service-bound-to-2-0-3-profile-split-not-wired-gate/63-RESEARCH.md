# Phase 63: Binding Switch -- Run Service Bound to 2.0.3, Profile Split & Not-Wired Gate - Research

**Researched:** 2026-11-23
**Domain:** edits to the run service's applicability binding (pin + citation), a pin-split record and test, a narrowed not-wired gate, carried review fixes
**Confidence:** HIGH on the measurements (run, not recalled); MEDIUM on the packet-test prediction (one node measured, others masked by copy artifacts)
**Base:** HEAD `4c6411f1ca4f8a5ac6429edbcca1f62ea2639718`, branch `planning/aa4-d8-milestone`

<user_constraints>
## User Constraints (from 63-CONTEXT.md)

### Locked Decisions
- **D63-01** "Pin stays profile; 2.0.3 as constants (Recommended)". `ems_authority_pin` keeps 62a8955 / `registry/archive_assessment_applicability_authority.json` / 26197f68 and now means the profile's `ems_pin`. `schemas/run_service_manifest.schema.json`, `schemas/run_service_request.schema.json`, `src/hayes_verify/run_service_chain.py` and the request field are not edited. `CONFIRMED_EMS_COMMIT`, `CONFIRMED_AUTHORITY_BLOB`, `AUTHORITY_PATH` stay; `_ems_pin_matches` (`run_service_request.py:206`) still checks the profile pin against them. New 2.0.3 constants (commit, v2 path, blob) go in `run_service_request.py`, never a new module. `_pinned_records_bound` and `_applicability_bound` compare each record's one citation to the new constants, not to the manifest's `ems_authority_pin`. WSPLIT-01 named test shows each pin is checked in its own place, with load-bearing legs (swapping either pin is refused by its own check, and only by that check); a committed record states the split as ruled at Q4 and cites D63-01.
- **D63-02** "Both legs, existing stop code (Recommended)". Leg 1: the real v1 bytes (sha256 `149c4187faf3...`) are refused by the sha pin; no git at test time; the source of the bytes goes to the developer. Leg 2: the staged 2.0.3 records with the citation swapped to the measured v1 triple, sha monkeypatched to match, refused by the citation check. Existing codes, no new refusal code, refusal-code tuples do not move. Each leg load-bearing, disarmed and restored in memory.
- **D63-03** "Measure first, then ask per test (Recommended)". Researcher measures swap drift outside the tree; each red test is named in a Phase 63 plan and put to the developer per test (carry red to Phase 64, or another disposition). "Every phase end stays green" is read as "green except the reds the developer ruled". No golden regenerated or accepted in 63 unless the developer rules it for that file. R62-B1 demo0 reds are already ruled and are not part of this question.
- **D63-04** "Fix WR in 63, carry Info (Recommended)". One plan fixes CR62R3-WR-01..03 in the builder's scope gate: a node-type allowlist refusing `Match`, `Global`/`Nonlocal` and attribute stores (other than a `self.problems`-style accumulator), and the nine writer-only names pinned in the disjointness test. Only `ems_v2_` files change; staged 2.0.3 bytes do not change. CR62-IN-01..07, CR62R2-IN-01..04, CR62R3-IN-01 carry to Phase 64 or the audit.
- **D63-05** "Exact path allowlist (Recommended)". The set of files admitted as naming `ems_v2_decision_reader` is a frozen set of exact paths (src: the reader and `src/hayes_verify/ems_v2_run_records.py`; tests: the named builder tests that exist today plus the reader's own tests; planner settles the exact test list by measurement). A new file that names the reader turns the test red until a plan adds it. Load-bearing: a planted extra module is refused. A separate assertion with its own load-bearing leg shows the reader is outside every `run_service_*` import closure.
- Closures unchanged: `RUN_SERVICE_IMPORT_CLOSURE`, `ENTRY_FIRST_PARTY`, `MEASURED_CLOSURE`, the crash-matrix module lists. Profile `347364b8` and its ruling record byte-unchanged. Fixture-only; no run, no run request.

### Claude's Discretion
- Names of the new 2.0.3 constants in `run_service_request.py` (D63-01).
- Location and file name of the WSPLIT-01 committed record (a `.planning/` record or an `ems_v2_`-prefixed doc; a new file is not an edit to the profile or its ruling record).
- How the WSPLIT-01 and WBIND-01 tests are split across the six R62-03 seam test files, or into new `tests/test_ems_v2_*.py` files (new test files need an R62-01 shard row).

### Deferred Ideas (OUT OF SCOPE)
- Recording the 2.0.3 authority in the run manifest (a second pin field).
- Info debt CR62-IN-01..07, CR62R2-IN-01..04, CR62R3-IN-01: Phase 64 or the v6.5 audit.
- Regenerating and ruling the goldens: Phase 64 (Q6), unless the developer rules otherwise per file under D63-03.

### Open items the planner must put to the developer, not decide
- The source of the leg-1 v1 bytes, and whether a fixture copy is consistent with WREC-01 "git history only" (D63-02).
- The per-test disposition of every test the swap turns red (D63-03).
- Any edit outside the seam (dispatch rule `.planning/v6.5-DISPATCH-RULE.md:155`).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| WBIND-01 | Run service binds applicability only to 2.0.3: sha pin in `run_service_entry.py` and the pin test; citation identity in `run_service_request.py` and `_applicability_bound`; a v1-citing file refused with a committed negative control; closures and crash-matrix lists unchanged | Swap simulated and measured (below): closures/lists stay green; exact edit sites; codes for the two legs; the outside-seam helper `_changed_blob_bytes` |
| WSPLIT-01 | Profile `347364b8` and ruling record unchanged; committed record states the split; binding check enforces each pin in its own place; named test | Profile sha measured; ruling record = `23-CHECKPOINT-PROFILE-REVIEW.md` (commit 3c8e899f0c); test shape and legs below |
| WGATE-01 | Not-wired gate narrowed; reader named only by the builder and its tests; reader outside every `run_service_*` closure; both with a load-bearing leg | Exact path list measured (5 test files + 2 src files); closure walker facts |
| WREG-01 | Outcome changes against the Phase 62 baseline are named by a plan or put to the developer per test | 106 green-to-red nodes measured, with the golden each compares against |
| WREC-01 (install half) | Staged 2.0.3 bytes installed over `PINNED_APPLICABILITY_RECORDS.json` (D62-03) | Sizes/shas measured; byte-equality test shape |
</phase_requirements>

## Summary

The Phase 63 source change is small and closure-neutral: three string constants added to `run_service_request.py`, one sha literal changed, and two citation sites in `run_service_entry.py` re-pointed. Applied in a scratch copy, it leaves every closure walker, every module-name list and all 9 `test_run_service_pins.py` nodes green. The drift is not small: installing the 2.0.3 records turns all 21 controls APPLICABLE (the v1 file has `APPLICABILITY_UNRESOLVED` on all 21, the staged file `APPLICABLE` on all 21), so evaluators run and every package/terminal digest changes. Measured: **106 nodes green in CONTROL and red in SWAPPED**, in 14 test files, of which only 15 nodes sit in files the seam allows editing. 91 are in test files outside the seam (mostly hard-coded sha constants), plus one more green-to-red node in `tests/test_v62_closing_packet.py` that pins the blob id of `run_service_entry.py` in a closed milestone's packet.

Three of these reds are not drift to carry but breaks the binding switch itself causes outside the seam: `tests/test_run_service_command.py::_changed_blob_bytes` searches the installed bytes for the v1 blob (`CONFIRMED_AUTHORITY_BLOB`), finds nothing, and breaks 4 nodes that include the existing pinned-file legs. That file is not one of the six R62-03 files. It is a dispatch-rule stop the plan must surface.

**Primary recommendation:** Put the order of work as (1) independent plans first: D63-04 builder-gate fixes and D63-05 gate narrowing, both green and swap-independent; (2) the atomic swap plan only after the developer has ruled the 106+1 reds per test and the outside-seam stops (below); (3) the WSPLIT-01 test/record and the WBIND-01 legs inside the six seam files, with no new `tests/test_ems_v2_*.py` file (so no shard row).

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Records-file sha pin and citation check | run service entry (`run_service_entry.py`) | request contract (`run_service_request.py`) for the constants | The entry reads the file and runs `_PINNED_CHECKS`; the constants belong with the other pins in the request module (D63-01) |
| Profile pin (`ems_pin` 62a8955) | request contract (`_ems_pin_matches`) | chain builds the manifest field (not edited) | Stays as is |
| Install of staged bytes | Storage (committed file) | tests assert byte equality with staged | One atomic change with pin and citation (D62-03) |
| Not-wired gate | test tier (`tests/test_ems_v2_decision_reader_purity.py`) | none | A test walks disk; no src change |
| Builder scope gate (D63-04) | test tier (`tests/test_ems_v2_run_records_purity.py`) | none | The gate is test code; the builder src is not edited |

## Measurements

### Method (verified, all outside the tree)

- **Copies.** `git clone -c core.autocrlf=false` of the repo into the scratchpad three times: CONTROL (`ctl`, HEAD `4c6411f1ca`, 0 porcelain lines), SWAPPED (`swp`), BYTES-ONLY (`swb`). A first attempt without `-c core.autocrlf=false` inherited the global `autocrlf=true`, rewrote the records file to CRLF (sha `4856babb...`) and broke byte pins; it was discarded. [VERIFIED: sha256 of `ctl/docs/run_service/PINNED_APPLICABILITY_RECORDS.json` = `149c4187...`]
- **Imports come from the copy.** The venv's editable install is a `.pth` pointing at the real `src`. A wrapper script (`p63r_run.py` in the scratchpad) inserts the copy's `src` and root at `sys.path[0]`, then calls `pytest.main`. Its first output line is `HAYES_VERIFY_FILE ...\scratchpad\ctl\src\hayes_verify\__init__.py` (and `...\swp\...` for the swap). The launcher begins with the interpreter path, as the guard requires. [VERIFIED: printed in every output file]
- **Live EMS sibling.** Tests resolve `REPO_ROOT.parent / "ems"`. A junction in the scratchpad points at the live clone so those tests behave as in the real tree. The first CONTROL run lacked it (45 failed, 20 errors); files that failed were rerun with it (38 failed, all explained below). Nodes that passed without the junction are treated as passing with it.
- **SWAPPED was committed in the scratch repo** (`9fe732f8`, scratch only) after a first run showed `test_every_swept_src_file_matches_its_head_blob` red only because the scratch tree was dirty; that is a copy artifact and is excluded.
- **Selection rule and count.** Union of: the 47 pre-registered files (`grep -lE "run_service_entry|run_service_command|run_service_replay|from hayes_verify import run_service|hayes_verify\.run_service" tests/*.py`, reproduced at 47); files naming `PINNED_APPLICABILITY|TERMINAL_RECORD_GOLDEN|PINNED_RECORDS|docs/run_service|fixture_package_launcher|resolve_real_applicability|ems_v2_run_records`; and the 52 test files of the Phase 62 baseline run A. Result: **64 files, 60 collectable `test_*.py`, 2055 nodes** (`tests/run_service_retained_stage1.py`, `tests/demo3_fixture_run_driver.py`, `tests/v6_closing_packet.py`, `tests/v62_closing_packet.py` are helpers, collected through their tests). Command shape per run: `<wrapper> <copy> <filelist> -q -rA -p tests.aa4_suite_netblock --continue-on-collection-errors`.
- **Additional set.** The 19 files of baseline run B (shards, lint, line-length regression, credential sweep, consumption-record sweep, closing packets) were run in SWAPPED (425 nodes), and the 3 files with reds were rerun in CONTROL. Baseline run C (30 demo0 files, about 30 minutes, contains the ruled R62-B1 reds) was not run; see Open Question 8.
- **Not touched.** The real tree was not modified; `git status --porcelain | wc -l` was 268 before and after the measurements.

### The simulated change (diff applied to SWAPPED only)

```
docs/run_service/PINNED_APPLICABILITY_RECORDS.json   <- bytes of docs/ems_v2/ems_v2_run_records_2_0_3.json
                                                        (15340 B, sha256 f1570977...ccc6; v1 was 13711 B, 149c4187...)
src/hayes_verify/run_service_request.py   after CONFIRMED_AUTHORITY_BLOB (:94):
+APPLICABILITY_EMS_COMMIT: Final[str] = "1544dc19ba235d732c832d1651895550ed5a265d"
+APPLICABILITY_AUTHORITY_PATH: Final[str] = (
+    "registry/archive_assessment_applicability_authority_v2.json"
+)
+APPLICABILITY_AUTHORITY_BLOB: Final[str] = "e8637ed0aa94f616be1edcb96edb65a4d5a6843e"
src/hayes_verify/run_service_entry.py
 :221  PINNED_APPLICABILITY_SHA256 = "149c4187...ed61d"  ->  "f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6"
 :578-585 (_applicability_bound)  the `pin = manifest.get("ems_authority_pin") ...` block becomes
          `if not isinstance(manifest, dict): return False` and `wanted` = the three new constants
          (the `manifest` argument stays: :596 still reads manifest.get("control_ids"))
 :864-870 (_pinned_records_bound) `wanted` uses the three new constants instead of
          CONFIRMED_EMS_COMMIT / AUTHORITY_PATH / CONFIRMED_AUTHORITY_BLOB
tests/test_run_service_applicability_pin.py:51  PINNED_RECORDS_SHA256 -> f1570977...ccc6   (length :53 NOT changed)
```

The full 73-line diff is `scratchpad/p63r_swap.diff`. The test pin's length constant (`13711`) and its triple comparison were deliberately left unpatched so their reds are visible.

### Drift table (D63-03): green in CONTROL, red in SWAPPED -- 106 nodes

Cause tags: **B** = binding-inherent (the node asserts the v1 identity or v1 bytes); **H** = helper that searches for the v1 blob; **T** = `TERMINAL_RECORD_GOLDEN.json` / terminal sha `991ca255...` now `06fbadbd...`; **P** = clean-run package golden `docs/demo3/FIXTURE_RUN_PACKAGE.json` / package sha `94826fc0...` now `500a8e73...`; **R** = retained-replay package sha `89c5f652...` now `4c98135d...`; **D** = DISARMED/A2 package shas (`09f45171...` now `afa44cfd...`); **V** = durable-package verify path (rebuild no longer equals the stored golden package; stops `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`); **M** = `MASKED_ROW` expectation (rows now evaluate to PASS/UNSUPPORTED instead of the masked outcome); **O** = row 0 now evaluated. The failing line is the first assertion that failed (`--tb=line`).

Files in the seam (15 nodes):

### tests/test_run_service_applicability_pin.py (3) -- in seam
- test_the_pinned_file_digest_is_the_constant | B: `:76 assert 15340 == 13711` (PINNED_RECORDS_LENGTH)
- test_the_pinned_records_are_bound_to_the_confirmed_triple | B: `:101` compares citations to `CONFIRMED_*`/`AUTHORITY_PATH` (v1)
- test_the_pinned_records_equal_a_fresh_resolution | B: `:112` `resolve_real_applicability` at 62a8955 gives v1 bytes (this is the 62-second live-EMS test)

### tests/test_run_service_entry_sources.py (5) -- in seam
- test_the_applicability_check_agrees_with_the_launcher_original | B: `:264` entry check now True, pinned launcher `_citations_bound` (v1 triple) still False; the agreement the test asserts is gone by design
- test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record | drop_every_repository_record | drop_the_first_record | every_minimum_count_99] (4) | M: `:210/:213` rows are `EVALUATED` with outcome PASS/UNSUPPORTED, expected `MASKED_ROW`

### tests/test_run_service_entry.py (7) -- in seam
- test_a_clean_run_is_sealed_with_21_evaluated_rows | P+T `:568` package bytes vs `docs/demo3/FIXTURE_RUN_PACKAGE.json`, terminal sha
- test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record | P `:688`
- test_a_second_seal_is_refused | T `:815`
- test_the_bound_file_recheck_is_load_bearing | D `:1047`
- test_the_document_bindings_check_is_load_bearing | D `:1125` (DISARMED and A2 package shas)
- test_the_pre_run_applicability_check_is_load_bearing | T `:1246`
- test_the_run_bound_file_check_has_one_load_bearing_leg | D `:981`

Files outside the seam (91 nodes; each needs a developer ruling, and editing any of them is a stop):

### tests/test_run_service_command.py (7)
- test_a_duplicate_whose_pinned_files_changed_exits_34_and_writes_nothing | H `:186 assert 0 == 1`
- test_every_pinned_file_check_has_exactly_one_leg | H
- test_the_command_reads_no_environment_variable_at_run_time | H
- test_the_pinned_applicability_file_is_checked_before_submission | H
- test_every_bound_file_check_has_exactly_one_leg | D `:831`
- test_every_command_outcome_prints_one_json_envelope | T `:526`
- test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing | T `:1225`

### tests/test_run_service_crash_matrix.py (53) -- all hard-coded T/P/V digest constants (`TERMINAL_SHA256`, `VERIFY_TERMINAL_SHA256`, `VERIFY_PACKAGE_SHA256`, ...)
- test_crash_matrix_rows[20-terminal.json-after | 21-0007-SEALED.json-before | 22-0007-SEALED.json-after] (3)
- test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_changed | assembly_refused | bound_changed | finish | input | package_refused | race | raised | resume_auth | spent] (10)
- test_each_moved_run_opened_seal_site_is_load_bearing[resume] (1)
- test_every_extra_seal_write_boundary_has_two_rows, test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked, test_every_seal_write_boundary_has_two_rows, test_every_verify_seal_write_boundary_has_two_rows (4)
- test_extra_seal_matrix_rows[100-resume-0007-SEALED.json-after | 83-verify_failed-terminal.json-before | 87-resume-RSA-PHASE41-TEST-01.json-before | 96-resume-package.json-after | 97-resume-terminal.json-before | 98-resume-terminal.json-after | 99-resume-0007-SEALED.json-before] (7)
- test_extra_seal_matrix_rows_with_the_tree_checked[the same seven ids] (7)
- test_seal_matrix_rows[61-finish-0007-SEALED.json-before | 62-finish-0007-SEALED.json-after] (2)
- test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_blocked | finish_failed | resume | verify_failed] (4)
- test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_changed | assembly_refused | bound_changed | package_refused | raised] (5)
- test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish | input | race | resume_auth | spent] (5)
- test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish (1)
- test_verify_matrix_rows[41-verify-terminal.json-before | 42-verify-terminal.json-after | 43-verify-0007-SEALED.json-before | 44-verify-0007-SEALED.json-after] (4)

### Other out-of-seam files (31 nodes)
- tests/test_run_service_duplicate.py: test_a_duplicate_of_a_sealed_run_returns_the_existing_record | T `:178`
- tests/test_run_service_ledger.py: test_a_run_publishes_its_ledger_record_before_consumed | T `:495`
- tests/test_run_service_replay.py: test_a_sealed_run_replays_byte_for_byte | P+T `:137` (package golden, `TERMINAL_RECORD_GOLDEN.json`); test_replay_reports_each_planted_difference | O `:232`; test_the_sealed_replay_bound_file_check_is_load_bearing | D `:522`
- tests/test_run_service_resume.py (7), all V: test_a_durable_package_is_verified_by_rebuilding_and_sealed; test_a_failure_in_each_existing_run_seal_is_never_recoded_raised[verify_sealed]; test_no_recovery_path_writes_a_second_package_or_rewrites_a_record; test_verify_over_a_different_corpus_refuses_and_leaves_the_run_open; test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open; test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open; test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open
- tests/test_run_service_retained_entry.py (2): test_a_retained_replay_seals_over_the_materialised_manifest | R; test_the_stage_two_swap_is_load_bearing | P
- tests/test_run_service_retained_gaps.py (5): test_the_rebuild_target_backstop_is_load_bearing, test_the_rebuild_target_recheck_is_load_bearing, test_the_retained_alias_refusal_is_load_bearing, test_the_stage_two_target_recheck_is_load_bearing | R; test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open | V
- tests/test_run_service_retained_gaps_two.py (1): test_source_names_retained_is_load_bearing | R (variant package)
- tests/test_run_service_retained_recovery.py (3): test_a_retained_run_rebuilds_through_the_uncounted_seam, test_drift_names_the_retained_set_digest, test_verify_with_another_retained_set_refuses_and_leaves_the_run_open | R
- tests/test_run_service_retained_seal.py (8): test_a_fixture_only_binding_refusal_replays_as_stop_differs, test_a_retained_binding_refusal_leaves_no_package_beside_its_record, test_an_inner_document_without_the_outer_record_is_refused, test_the_next_invocation_after_an_outer_record_refusal_is_a_failed_duplicate, test_the_outer_record_check_is_load_bearing, test_the_pre_publish_binding_check_is_load_bearing | R; test_a_fixture_only_seal_is_unchanged | T; test_a_package_whose_retained_binding_differs_is_failed | P

Plus one node from the additional set:
- tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep | green in CONTROL, red in SWAPPED: `code figure exit_codes ... not exactly the line computed from HEAD`. The committed `.planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-REVIEW-PACKET.md:28-29` holds `FIG exit_codes ... source: src/hayes_verify/run_service_entry.py@25030a9006`; any edit to `run_service_entry.py` changes that blob id. This is not a swap effect but an edit effect, so it applies to every plan that edits the entry file. Further nodes in that file and in `tests/test_v6_closing_packet.py` probably go red the same way (see Open Question 7); they are red in CONTROL in the copy for copy reasons, so they could not be measured.

**Tally.** CONTROL 2055 nodes: 2017 passed, 38 red. SWAPPED: 1910 passed, 145 red. Green-to-red: **107 in the first run, 106 after committing the scratch swap** (the 107th was the dirty-tree artifact). Red-to-green: 0. Nodes only in one side: 0. By cause: binding-inherent B 4 (3 pin + 1 `agrees`), H 4, golden/digest-driven 98. By seam: 15 in-seam, 91 out-of-seam.

### Red in both CONTROL and SWAPPED (38): copy artifacts or pre-existing, not swap drift
- tests/test_v6_closing_packet.py (29) and tests/test_v62_closing_packet.py (4): the copy cannot reproduce them (`git show` of carried paths exits 128; the packet test spawns `<repo>/.venv/Scripts/python.exe`, absent in the copy). Real-tree baseline run B passed these (pytest_exit 0). [VERIFIED: baseline header, `62-WREG-BASELINE-RUN.txt:1822`]
- tests/test_demo1a_profile_boundaries.py (2): `test_the_module_scope_figures_are_the_measured_set` (`assert 61 == 60`) and `test_the_outside_glob_routing_exemptions_are_the_measured_set` (extra item `ems_v2_decision_reader.py`). These reds are about `ems_v2_*` src modules existing at HEAD, not about the swap; they are likely already red at HEAD in the real tree (the file is not in baseline runs A/B/C). Not Phase 63 drift. [VERIFIED in the copy; the real-tree state is not measured]
- tests/test_demo3_fixture_run_replay.py::test_the_child_interpreter_is_the_venv_interpreter, tests/test_run_service_retained_gaps.py::test_a_retained_response_with_a_forged_method_is_refused, tests/test_run_service_store.py::test_junction_relative_and_share_spellings_are_refused_against_the_real_root (1 each): copy artifacts (no repo `.venv`, junction/path spellings). All three passed in baseline run A on the real tree.
- Set B, in both: `tests/test_aa4_suite_credential_sweep.py` (2: unreadable-path set and untracked-path surface differ in a clone), `tests/test_suite_shard_partition.py` (2: clone lacks untracked test files that the manifest counts), `tests/test_v62_closing_packet.py` (4). All passed in baseline run B on the real tree.
- Cross-check against `62-WREG-RESULT.md`: run N 22 passed, CHANGES 0 and the three R62-B1 demo0 reds are in baseline run C, which this measurement did not run; none of the 106 nodes overlaps R62-B1.

### Bytes-only variant (swap with no code change), five files only
CONTROL vs bytes-swapped, files `applicability_pin`, `entry`, `entry_sources`, `command`, `replay`: 69 red, 24 green. The full swap in the same five files has 25 red. So 44 more nodes would be red if the bytes were installed without the sha pin and the citation edit (the run service refuses the file with `SVC_APPLICABILITY_FILE_DIGEST_MISMATCH`, exit 34). That is the reason the install, the sha pin and the citation switch must be one atomic change (D62-03). [VERIFIED: `scratchpad/p63r_out_swb.txt`]

### What stayed green in SWAPPED (SC4 evidence)
All 9 nodes of `tests/test_run_service_pins.py`; `test_the_run_service_import_closure_holds_only_tracked_src` (`RUN_SERVICE_IMPORT_CLOSURE`); `test_the_tracked_run_service_files_are_pinned` and the `RUN_SERVICE_MODULE_NAMES`/`RUN_SERVICE_REACH_NAMES` checks; `test_the_entry_first_party_imports_are_exactly_the_allowlist` and the `MEASURED_CLOSURE` checks in `tests/test_run_service_entry_gates.py`; the five `test_run_service_retained_closure.py` nodes; `test_the_request_module_imports_no_first_party_module`; every tracked-src crash-matrix sweep (dynamic name access, builtins reach, resolution reach, entry rebinding, entry reach, frame introspection); `test_no_other_src_module_names_the_decision_reader`; the lint and line-length nodes of set B. [VERIFIED: PASSED lines in `p63r_out_swp.txt` and `p63r_out_swpB.txt`]

## Measurement 2: the exact reader-naming list (D63-05)

A byte search (the gate's own rule: `READER_TOKEN = "ems_v2_decision_reader"` in file bytes, `__pycache__` skipped) over the on-disk tree:

| Root | Exact files naming the reader | Count |
|------|-------------------------------|-------|
| `src/` | `src/hayes_verify/ems_v2_decision_reader.py`, `src/hayes_verify/ems_v2_run_records.py` | 2 |
| `tests/` (.py) | `tests/test_ems_v2_decision_reader.py`, `tests/test_ems_v2_decision_reader_purity.py`, `tests/test_ems_v2_decision_view.py`, `tests/test_ems_v2_run_records.py`, `tests/test_ems_v2_run_records_purity.py` | 5 |
| `tests/` (non-.py) | `tests/suite_shards.json` (rows for the five test paths; not seen by a `*.py` walk) | 1 |

`tests/test_ems_v2_run_records_purity.py` names it both by import and through `import test_ems_v2_decision_reader_purity as rp`. No other file under `src/`, `tests/` or `scripts/` holds the token or `decision_reader` alone. [VERIFIED: grep and `Grep` count over src and tests]

Current gate: `test_no_other_src_module_names_the_decision_reader` (`tests/test_ems_v2_decision_reader_purity.py:238-241`) is already an exact list for src: `hits == [MOD, "src/hayes_verify/ems_v2_run_records.py"]` with `scanned >= 80`. Its walk is `files_naming_the_reader(src_root)` (:116-128), which returns sorted posix paths relative to `src_root.parent`, so `files_naming_the_reader(REPO_ROOT / "tests")` returns `tests/...` paths directly. Its load-bearing test `test_the_not_wired_walk_is_load_bearing` (:244-257) plants an importer and a `__pycache__` decoy in a tmp tree. WGATE-01's new work is therefore the tests half and the closure assertion, not the src half.

Closure assertion facts: the entry's static closure (`crash._run_service_import_closure()`, `tests/test_run_service_crash_matrix.py:7969`, helper `_hayes_imports` at :7950) contains all eight `run_service_*` modules (`RUN_SERVICE_IMPORT_CLOSURE`, :7928-7947), so it is a superset of every one of their closures; asserting the reader is not in it, plus the existing assertion that the eight are in it, covers "every `run_service_*` import closure". `hayes_verify/__init__.py` is empty, so the package import adds nothing. The purity file already imports `test_run_service_crash_matrix as crash`.

## Measurement 3: closures (SC4)

- The four lists: `RUN_SERVICE_MODULE_NAMES` (`tests/test_run_service_crash_matrix.py:4804`), `RUN_SERVICE_REACH_NAMES` (:5406), `RUN_SERVICE_IMPORT_CLOSURE` (:7928), `TRACKED_RUN_SERVICE_FILES` (:8031); plus `ENTRY_FIRST_PARTY` (`tests/test_run_service_entry_gates.py:63`) and `MEASURED_CLOSURE` (:77). Pinned by `test_the_run_service_import_closure_holds_only_tracked_src` (:7996), `test_the_tracked_run_service_files_are_pinned`, `test_the_entry_first_party_imports_are_exactly_the_allowlist` (`entry_gates:481-489`).
- The new constants are string literals in `run_service_request.py`; the entry already imports the module (`request_contract`) and reads `request_contract.X` attributes. No import statement is added anywhere, so no closure walker sees a change. [VERIFIED: all of the above green in SWAPPED, which used exactly this shape]
- `_applicability_bound(applicability_records, manifest, fixture_directory)` keeps the same three-argument shape as `_fixture_readable` and `_corpus_matches`; all three run through `_first_refusal(_INPUT_CHECKS, applicability_records, manifest, fixture_directory)` (`run_service_entry.py:1555, 1967`). The `manifest` argument also still supplies `manifest["control_ids"]` (:596). Removing it is not closure-neutral in the sense that matters (it would change a shared predicate signature and three call sites, plus tests that monkeypatch it with `lambda *_arguments`). **Keep it.**
- 40-hex literals: `run_service_request.py` already holds two. The credential sweep's patterns are `gh[pousr]_...`, `github_pat_...` and PEM (`tests/test_aa4_suite_credential_sweep.py:144-146`), so the 1544dc1 commit and e8637ed0aa blob do not match. [VERIFIED by reading]
- Reader hygiene bans (`HEX40`, discovery tokens `applicability_state`, `live_evaluat`) apply to `ems_v2_decision_reader.py` only. The discovery signature in `demo0_component_discovery.py:298` is the token `live_evaluat`; none of the recommended names contains it.

## Standard Stack

No external packages are installed in this phase. Python 3.12 venv, pytest 8.4.2, existing helpers only.

| Item | Version/Source | Purpose |
|------|----------------|---------|
| `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` | pytest 8.4.2 [VERIFIED: pyc names in tests/__pycache__] | every test command; `-p tests.aa4_suite_netblock` blocks sockets |
| `chain.record_bytes`, `chain.sha256_hex` | `run_service_chain.py:148-155` | canonical bytes and sha for leg tests |
| `entry._first_refusal(entry._PINNED_CHECKS, data)` | `run_service_entry.py:665` | returns the refusal code for a records-file's bytes without a run harness |
| `PINNED_LEGS` / `leg_problems` pattern | `tests/test_run_service_command.py:637-715` | the repository's pattern for "each check has exactly one load-bearing leg" |

**Package Legitimacy Audit:** not applicable. No external package is recommended. slopcheck was not run because nothing is installed.

## Recommended names, codes and test placement

### Constants (Claude's discretion)

`APPLICABILITY_EMS_COMMIT`, `APPLICABILITY_AUTHORITY_PATH`, `APPLICABILITY_AUTHORITY_BLOB` in `src/hayes_verify/run_service_request.py`, directly after `CONFIRMED_AUTHORITY_BLOB` (:94). These are the names used in the simulation; no collision in `src/` or `tests/` (the only `APPLICABILITY_AUTHORITY_*` names are in `demo0_control_support_matrix.py` with different suffixes, and `EMS_APPLICABILITY_AUTHORITY_PATH` in `demo1a_applicability_resolution.py`). No token ban, no sweep and no lint node tripped on them in SWAPPED. A consistency test (in a seam test file) should assert they equal the builder's `EMS_COMMIT`, `AUTHORITY_PATH_IN_EMS` and `EXPECTED_BLOB` (`src/hayes_verify/ems_v2_run_records.py:36-39`), importing both from the test only. The run service must never import the builder (not-wired gate).

### Refusal codes for the two legs (correction to CONTEXT wording)

D63-02 names `SVC_BOUND_FILES_NOT_PINNED` / `SVC_APPLICABILITY_NOT_BOUND`. For the pinned records file the existing codes are different:

- sha mismatch: `SVC_APPLICABILITY_FILE_DIGEST_MISMATCH` (check `_pinned_file_digest_matches`, exit 34);
- citation not the confirmed triple: `SVC_APPLICABILITY_FILE_NOT_BOUND` (check `_pinned_records_bound`, exit 34);
- `SVC_APPLICABILITY_NOT_BOUND` is the in-memory `_applicability_bound` refusal that follows when `_pinned_records_bound` is disarmed (`PINNED_FOLLOW_ONS`, `tests/test_run_service_command.py:656-660`);
- `SVC_BOUND_FILES_NOT_PINNED` belongs to the R43-18 five-file bound chain (`docs/demo3/*`), which does not include the records file.

[VERIFIED: `run_service_entry.py:205-227, 297-302, 851-874`; `PINNED_APPLICABILITY_RECORDS.json` is not among `PINNED_BOUND_FILE_SHA256S`]. The tuples do not move either way. The plan should name these codes and say it is correcting the CONTEXT wording without changing the decision.

### Placement of tests (no new `tests/test_ems_v2_*.py` file)

| Test (proposed name) | Home (seam file) | Why |
|----------------------|------------------|-----|
| `test_the_installed_records_equal_the_staged_records_byte_for_byte` (+ the 21-record, ids, uniform-stamp assertions of D62-03 on the installed file) | `tests/test_run_service_applicability_pin.py` | it already owns the installed file, length, sha |
| `test_the_run_service_triple_equals_the_builder_triple` | same file | imports `ems_v2_run_records` constants from the test side only |
| leg 1: `test_the_real_v1_bytes_are_refused_by_the_sha_pin` and leg 2: `test_a_v1_citing_records_file_is_refused_by_the_citation_check`, each with in-memory disarm and restore | same file (needs `import hayes_verify.run_service_entry as entry`) | direct `entry._first_refusal(entry._PINNED_CHECKS, data)` calls need no run harness; leg 2 monkeypatches `entry.PINNED_APPLICABILITY_SHA256` through the `monkeypatch` fixture parameter |
| WSPLIT-01 `test_each_pin_is_checked_in_its_own_place` | `tests/test_run_service_entry_sources.py` (has `_bound_manifest`, `VALID_REQUEST`, `entry._applicability_bound`) | one place sees both `request_contract._ems_pin_matches` and `entry._applicability_bound` |
| WSPLIT-01 `test_the_approved_profile_is_byte_unchanged` | `tests/test_run_service_request.py` | `APPROVED_PROFILE_DIGEST` is `347364b827a0f602...` and `sha256(profile bytes)` matches it [VERIFIED: `sha256sum` prefix] |
| WSPLIT-01 record-text test | the same file as the split test | reads the committed record |
| WGATE-01 tests (tests-half of the exact list, closure assertion, each with a load-bearing leg) | `tests/test_ems_v2_decision_reader_purity.py` (seam) | |
| D63-04 builder gate fixes | `tests/test_ems_v2_run_records_purity.py` (a new path since the v6.5 base, editable when a plan lists it) | |

Sweep-safe monkeypatching: `tests/test_demo1b_consumption_record.py:924-925` bans rebinding the name `monkeypatch` anywhere except as a parameter (`with ... as monkeypatch:` is refused by rule (u)), and (w) bans the string `demo1b_run` outside named files. Use `monkeypatch: pytest.MonkeyPatch` as a test parameter, `pytest.MonkeyPatch.context() as patch` where a context is unavoidable. `test_no_test_writes_the_real_consumption_record` sweeps every `.py` under `tests/`.

If the developer prefers a new file anyway, it needs a shard-3 row (R62-01) added in the same commit, and `tests/test_suite_shard_partition.py` and `tests/test_suite_shard_completeness.py` must be run afterwards.

### WSPLIT-01 test shape

`test_each_pin_is_checked_in_its_own_place` builds from measured values (v1 triple from `CONFIRMED_*`/`AUTHORITY_PATH`, 2.0.3 triple from the new constants). Assertions and load-bearing legs:

1. Profile check: a request whose `ems_authority_pin` is the v1 triple passes `request_contract._ems_pin_matches`; a request whose pin is the 2.0.3 triple fails it (`SVC_EMS_PIN_MISMATCH`), and `entry._applicability_bound` on the 2.0.3 records is True regardless of that pin (the manifest pin is no longer read).
2. Authority check: 2.0.3 records bind (`_applicability_bound` True and `_pinned_records_bound` True); the same records with citations swapped to v1 do not (both False), and `_ems_pin_matches` stays True for the v1 profile pin.
3. Swapping either pin is refused by its own check only: swap the request pin, only `_ems_pin_matches` flips; swap the record citation, only `_applicability_bound`/`_pinned_records_bound` flip.
4. Legs: disarm `_ems_pin_matches` in memory (`monkeypatch.setattr(request_contract, "_ems_pin_matches", lambda *_a: True)`) and show the 2.0.3-pin request is then accepted by that check; disarm `entry._applicability_bound` and show the v1-citation records pass; restore and show both refused again.

Committed record. Recommended location `docs/ems_v2/ems_v2_pin_split_record.md` (a new path matching the `docs/ems_v2/ems_v2_*` glob, readable by a seam test), stating: profile `347364b8` with `ems_pin` 62a8955 governs control selection; applicability authority 2.0.3 (1544dc19ba235d732c832d1651895550ed5a265d / registry/archive_assessment_applicability_authority_v2.json / e8637ed0aa94f616be1edcb96edb65a4d5a6843e) is bound separately; ruled at v6.5 Q4 "Keep 347364b8, rule the split (Recommended)" (`.planning/v6.5-MILESTONE-START-RULINGS.md:81-90`) and D63-01; accepted consequence (manifest does not record the 2.0.3 authority; the records-file sha pin covers it). A `.planning/` record is the alternative; either is a developer-independent discretion choice. The profile's ruling record is `.planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md` (committed alone at `3c8e899f0c`). [VERIFIED: `git show --name-only 3c8e899f0c`]

## CR62R3-WR-01..03 fix shape (D63-04)

From `62-REVIEW-R3.md`. All edits are in `tests/test_ems_v2_run_records_purity.py` (`_scope_problems` :366-384, `OUTSIDE_ALLOWED` :306, `WRITER_ALLOWED` :321, `FORBIDDEN_SCOPE_NAMES` :327, `test_no_scope_allowlist_admits_a_forbidden_name` :396); the builder source is not edited, and the reader-side `environment_reach` (`tests/test_ems_v2_decision_reader_purity.py:95-113`) has the same blind spot (the review suggests the same refusal there; that file is in the seam).

- **WR-01** (class patterns `case object(attr=value)` reach any attribute through `ast.MatchClass.kwd_attrs`, bypassing the Name/Attribute gate): refuse `ast.Match`, `ast.MatchClass`, `ast.MatchMapping` in `_scope_problems`, and as a second layer check `kwd_attrs` against the allowlist. Add the five review plants (`match_home_in_translate`, `match_write_in_translate`, `match_os_environ_in_translate`, `match_os_system_in_translate`, `match_home_in_writer`) to the plant table; each must be red against the current gate first, then refused. The builder text contains no `match`, so the rule fails closed with no builder edit. [CITED: 62-REVIEW-R3.md:112-175]
- **WR-02** (writer exports a capability through `global` or an attribute store): refuse `ast.Global` and `ast.Nonlocal` anywhere; refuse an `ast.Attribute` in `Store`/`Del` context except the single `self.problems` target in `RunRecordsRefusal.__init__`; in the writer body allow `Store` targets only for `data`, `target`, `tmp`. Plants `smuggle_attr_store` and `smuggle_global`, one problem each. [CITED: :177-196]
- **WR-03** (disjointness test omits the I/O names): pin the nine writer-only names and assert `WRITER_ALLOWED - OUTSIDE_ALLOWED == WRITER_ONLY` and that `OUTSIDE_ALLOWED` shares nothing with `WRITER_ONLY | {write_text, rename, absolute, samefile}`. The nine, measured as `WRITER_ALLOWED - OUTSIDE_ALLOWED` from the current sets: `build_records_bytes`, `data`, `load_inputs`, `replace`, `repo_root`, `target`, `tmp`, `with_name`, `write_bytes`. [VERIFIED: set difference from `:306-326`; CITED: :198-227]

Order note: these fixes do not depend on the swap, so they should land first. The not-wired and closure tests also stay green throughout.

## Dispatch-rule position of every candidate edit

The seam (`.planning/v6.5-DISPATCH-RULE.md:125-135`): `run_service_entry.py`, `run_service_request.py`, `PINNED_APPLICABILITY_RECORDS.json`, the six R62-03 files, `tests/test_ems_v2_decision_reader_purity.py`, new `ems_v2_` paths. `tests/test_run_service_pins.py` pins only `aa4_*`, `demo1a_*`, `demo1b_*`, `demo2_*`, `demo3_*` src files, the AA4 sealed-record schema and `fixture_package_launcher.py` (45 files, `tests/test_run_service_pins.py:30-45`): it covers none of `run_service_entry.py`, `run_service_request.py`, `PINNED_APPLICABILITY_RECORDS.json` or `test_run_service_applicability_pin.py`, so no pin-driven stop exists. [VERIFIED: pin prefixes and named files read; all 9 nodes green in SWAPPED]

Outside-seam stops the plan must surface (not decide):

1. `tests/test_run_service_command.py::_changed_blob_bytes` (:179-187) plants a one-byte change by replacing `request_contract.CONFIRMED_AUTHORITY_BLOB` in the installed bytes. After the swap that string is absent, the helper's own assertion fails, and 4 nodes that include the pinned-file legs (`PINNED_LEGS`) cannot run. It needs a one-line change to use the new blob constant, in a file the seam does not list. Options: (a) a developer ruling adding `tests/test_run_service_command.py` to the seam for that helper only; (b) carry the 4 nodes red to Phase 64 with a ruling (the WBIND pin legs would then have no green host; the new leg tests in the pin file would be the live ones).
2. The 91 out-of-seam nodes hold hard-coded digest constants, not only files under `docs/`. REQUIREMENTS "Seam" and WOUT-01 speak of "expected and golden outputs"; they do not name constants inside test files outside the six. Either the Phase 64 ruling names these test files (extending the seam) or they stay red. This is a ruling, not a research recommendation.
3. `tests/test_v62_closing_packet.py` (and probably the v6 packet test) pin `run_service_entry.py`'s blob in `55-REVIEW-PACKET.md`. Editing the entry file cannot avoid that red; editing the packet is editing a closed milestone's record. Developer ruling.
4. `docs/run_service/TERMINAL_RECORD_GOLDEN.json` and `docs/demo3/FIXTURE_RUN_PACKAGE.json` are the files behind T and P (the latter holds `docs/demo3`'s clean-run package; its path is `PACKAGE_GOLDEN_PATH` in `tests/test_run_service_entry.py:56`). Neither is edited in 63 unless the developer rules that file.

## Architecture Patterns

### Data flow for the binding check

```
repo records file (docs/run_service/PINNED_APPLICABILITY_RECORDS.json)
   |  read bytes (main, :2066)
   v
_first_refusal(_PINNED_CHECKS, data)
   1 _pinned_file_readable          -> SVC_APPLICABILITY_FILE_UNREADABLE
   2 _pinned_file_digest_matches    -> SVC_APPLICABILITY_FILE_DIGEST_MISMATCH   (sha vs PINNED_APPLICABILITY_SHA256)
   3 _pinned_records_bound          -> SVC_APPLICABILITY_FILE_NOT_BOUND         (21 ids, package kind, citation == 2.0.3 triple)
   v
request validated: _ems_pin_matches (profile pin 62a8955 vs CONFIRMED_*)       (UNCHANGED, separate place)
   v
_pre_run_applicability_refusal -> _applicability_bound(records, manifest, dir)  -> SVC_APPLICABILITY_NOT_BOUND
        (citation == 2.0.3 triple from run_service_request constants; control_ids from the manifest)
```

### Anti-patterns to avoid
- A second consumer of the v1 triple in the entry: after the switch the entry reads `CONFIRMED_*`/`AUTHORITY_PATH` nowhere for citations. A test should assert that, not rely on reading the code.
- Planting leg 1 with a hand-built stand-in for the v1 file: the sha would not be `149c4187` and the test would not be the D63-02 leg.
- Repairing an out-of-seam red with an "equivalent" edit: a stop under the dispatch rule.

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| Refusal of a records file | a new checker | `entry._first_refusal(entry._PINNED_CHECKS, data)` | exactly the production path; codes already exist |
| Leg completeness | a new leg registry | the `PINNED_LEGS` / `leg_problems` pattern | existing convention |
| Reader-naming walk | a new walker | `files_naming_the_reader(root)` | already exact and load-bearing |
| Closure walk | a new AST walker | `crash._run_service_import_closure()` and `crash._hayes_imports` | already pinned by `RUN_SERVICE_IMPORT_CLOSURE` |
| Records bytes | hand-written JSON | `chain.record_bytes(json.loads(staged))` | canonical form |
| Compare after the phase | a new comparator | `62-WREG-COMPARE.py.txt` in the Phase 62 directory | reads the baseline file and run output node by node |

## Common Pitfalls

### Pitfall 1: Installing bytes without the pin and citation in the same change
The bytes-only variant has 69 red nodes in five files against 25 for the full swap. **Avoid:** one commit carries the file, the sha constant (`run_service_entry.py:221`), the pin test constants, and the citation switch.

### Pitfall 2: Treating the 106 as "goldens"
Most are sha constants inside test files outside the seam. **Avoid:** the plan lists each node by name and cause; it does not edit any of them; the developer rules each.

### Pitfall 3: The test pin's length and triple
`PINNED_RECORDS_LENGTH` (13711 to 15340), the `CONFIRMED_*` triple comparison and the fresh-resolution test (live EMS at the profile pin) are all v1-shaped. **Avoid:** edit them in the same commit; replace the fresh-resolution test by the byte-equality with the staged file plus the existing builder re-derivation (`test_the_staged_records_equal_a_fresh_derivation`).

### Pitfall 4: Agreement with the pinned launcher
`test_the_applicability_check_agrees_with_the_launcher_original` ties the entry's check to `fixture_package_launcher._citations_bound`, which is byte-pinned and wants the v1 triple. After D63-01 the two cannot agree on the real file. **Avoid:** rewrite it in the seam file as agreement of shape (same loop, different wanted triple) and pin the launcher's own triple as v1. Also `test_the_pinned_records_are_bound_to_the_confirmed_triple` calls `fixture_package_launcher._citations_bound(records)`; that line must go.

### Pitfall 5: The entry blob in a closed packet
See stop 3. A plan that edits `run_service_entry.py` goes red on `tests/test_v62_closing_packet.py` whatever it does.

### Pitfall 6: Shard files
Adding test functions to existing shard files raises the AST floor; baseline run B stayed green after Phase 62's additions, so this is a "run it after" check, not an expected failure.

### Pitfall 7: Working-tree reads by the gate
`files_naming_the_reader` reads files on disk (untracked included), so a scratch `.py` under `tests/` that names the reader fails the gate even before it is committed. The measurement found none today.

### Pitfall 8: Interpreter, concurrent pytest, basetemp
Every command starts with `./.venv/Scripts/python.exe`. One pytest at a time. `pyproject.toml` `addopts` supplies `--basetemp=.pytest-temp`; never pass a basetemp flag.

## Code Examples

Leg 2 construction (pure; sha and in-memory disarm):

```python
# tests/test_run_service_applicability_pin.py (sketch; names are proposals)
def _staged_with_v1_citation() -> bytes:
    records = json.loads(STAGED_PATH.read_bytes().decode("utf-8"))
    v1 = [{"blob": CONFIRMED_AUTHORITY_BLOB, "ems_commit": CONFIRMED_EMS_COMMIT, "path": AUTHORITY_PATH}]
    for record in records.values():
        record["applicability_rule_citations"] = copy.deepcopy(v1)
    return chain.record_bytes(records)

def test_a_v1_citing_records_file_is_refused_by_the_citation_check(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    data = _staged_with_v1_citation()
    monkeypatch.setattr(entry, "PINNED_APPLICABILITY_SHA256", chain.sha256_hex(data))
    assert entry._first_refusal(entry._PINNED_CHECKS, data) == "SVC_APPLICABILITY_FILE_NOT_BOUND"
    monkeypatch.setattr(entry, "_pinned_records_bound", lambda *_a: True)   # disarm in memory
    assert entry._first_refusal(entry._PINNED_CHECKS, data) is None          # follow-on happens at run time
    monkeypatch.undo()
    # restored: the real pin is back, so the digest check refuses these bytes first
    assert entry._first_refusal(entry._PINNED_CHECKS, data) == SVC_APPLICABILITY_FILE_DIGEST_MISMATCH
```

Source: pattern from `tests/test_run_service_command.py:619-634, 691-715`. A plan should also show, with the sha monkeypatched and the citation check armed, that restoring after the disarm returns `SVC_APPLICABILITY_FILE_NOT_BOUND`.

Not-wired tests-half sketch:

```python
READER_NAMERS_TESTS = (
    "tests/test_ems_v2_decision_reader.py", "tests/test_ems_v2_decision_reader_purity.py",
    "tests/test_ems_v2_decision_view.py", "tests/test_ems_v2_run_records.py",
    "tests/test_ems_v2_run_records_purity.py",
)
def test_no_other_test_module_names_the_decision_reader() -> None:
    hits, scanned = files_naming_the_reader(REPO_ROOT / "tests")
    assert hits == list(READER_NAMERS_TESTS), hits
    assert scanned >= 100, scanned     # measure the real figure at planning
```

## State of the Art

| Old | Current | When | Impact |
|-----|---------|------|--------|
| One `ems_authority_pin` field meant both profile pin and applicability authority | profile pin stays in the field; applicability authority is a constant triple | D63-01, 2026-11-23 | the manifest does not record 2.0.3 |
| v1 records: all 21 `APPLICABILITY_UNRESOLVED`, per-control `EMS_NOT_APPLICABLE_RULE_ABSENT`-style codes | 2.0.3 records: all 21 `APPLICABLE`, `RESOLVED_APPLICABLE` | staged in Phase 62 | evaluators run; digests change |

Measured v1/v2 difference: the four fields `applicability`, `applicability_rule_citations`, `code`, `resolution_basis` differ in all 21 records; keys and order are equal. v1 git blob id `e9f8a3946d025be09638d93138302f548455ebf8`; staged blob id `5f83df1abb7a430098108e9fb3569437914056ab`. [VERIFIED: script over `ctl`]

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The 38 red-in-both nodes are copy artifacts or pre-existing; only the ones that passed in baseline runs A/B are certain artifacts | Measurements | Low; none touches the swap files |
| A2 | `tests/test_demo1a_profile_boundaries.py` reds (61 vs 60, ems_v2 modules) are already red at HEAD in the real tree | Red in both | If green in the real tree, adding constants changes nothing there either; no effect on the plan |
| A3 | Further closing-packet nodes (v6, v62) go red when the entry blob changes | Drift table, stop 3 | Medium: the count of out-of-seam reds could be 3-4 higher; measure in the tree at the first source edit |
| A4 | Baseline run C (demo0) is unaffected by new constants in an existing module | Measurements | Low; discovery token `live_evaluat` not present in the names. Not run |
| A5 | The recommended record location `docs/ems_v2/ems_v2_pin_split_record.md` is acceptable | Placement | Low; a `.planning/` record works equally |

## Open Questions (for the developer; the planner puts these, does not decide)

1. **Leg-1 v1 bytes source (D63-02).** Facts: the only committed file with those bytes is the installed path itself (whole-file and a 200-byte slice search over all 3502 tracked files: one hit, `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`). After the swap the bytes live only in git history. The records cannot be rebuilt in memory from the staged ones (four fields differ per record, including per-control v1 `code` values). Options: (A) a committed `ems_v2_`-prefixed fixture copy of the 13711-byte file (for example `docs/ems_v2/ems_v2_run_records_v1_negative_control.json`), sha256 asserted `149c4187...`, never read by the run service; satisfies "no git at test time", is a second in-tree copy of the v1 bytes, so it needs the developer's reading of WREC-01 "git history only" (which speaks of the installed path). (B) read the bytes from git history at test time; D63-02 forbids git at test time. (C) assert refusal of the sha constant `149c4187...` over a stand-in; weak, not the real bytes. Recommendation: (A), with the fixture's own sha test and a test that the installed path no longer holds those bytes. Ask first.
2. **Per-test disposition of the 106 + 1 nodes** (D63-03). Options per test: carry red to the Phase 64 checkpoint (recommended for T, P, R, D, V, M, O: 87 digest-driven nodes outside the seam plus 11 in-seam); fix in 63 as the WBIND plan's own edit (B1-B4: 4 nodes); fix the helper outside the seam only after a ruling (H: 4 nodes). The plan lists nodes verbatim from the table above.
3. **Seam extension for the helper and the digest constants** (stops 1 and 2). Options: add `tests/test_run_service_command.py` (helper only) to the seam by ruling; or carry. For the 91 nodes: name the files in the Phase 64 WOUT-01 ruling, or carry them red past 64.
4. **`tests/test_v62_closing_packet.py` and the entry blob** (stop 3). Options: carry red with a ruling; or a ruling that permits a recorded supersession of the packet's pinned blob (editing a closed record, not recommended without a ruling).
5. **Name of the WSPLIT record and its location** (discretion): recommended `docs/ems_v2/ems_v2_pin_split_record.md`.
6. **Test home** (discretion): recommended the six seam files, no new `tests/test_ems_v2_*.py` file, so no R62-01 shard row.
7. **Packet tests unmeasured.** Only one packet node could be measured; v6 and the other v62 nodes are masked in the copy. Recommendation: the first plan that edits `run_service_entry.py` records the real-tree result of `tests/test_v6_closing_packet.py` and `tests/test_v62_closing_packet.py` before and after, and puts the extra nodes to the developer.
8. **Baseline run C and the rest of the suite.** Not run here. The phase-end WREG-01 comparison (runs A, B, C against the Phase 62 baseline) will show any node this measurement could not see.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | every command | yes | Python 3.12.10 (per `62-REVIEW-R3.md`), pytest 8.4.2 | none; bare python is denied by the guard |
| Live EMS clone (sibling `ems` of the repo root) | `test_the_pinned_records_equal_a_fresh_resolution` (62 s), demo0 reds | yes | present | the plan removes the fresh-resolution test; the builder re-derivation test covers it offline |
| Network | none | n/a | `-p tests.aa4_suite_netblock` blocks sockets | fixture-only phase |
| Run time | WREG run A | about 33 minutes for the 2055-node set in the copy; run A of 62-02 took about 9 minutes in the tree | | always `run_in_background` |

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 |
| Config file | `pyproject.toml` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_decision_reader_purity.py tests/test_ems_v2_run_records_purity.py` |
| Seam quick | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_applicability_pin.py tests/test_run_service_entry_sources.py tests/test_run_service_request.py tests/test_run_service_request_gates.py tests/test_run_service_pins.py` |
| Full phase set | the run A command at `62-WREG-BASELINE-RUN.txt:8` (52 files), in the background |

### Phase Requirements to Test Map
| Req ID | Behavior | Test type | Automated command | File exists? |
|--------|----------|-----------|-------------------|-------------|
| WBIND-01 | installed bytes equal staged; sha pin is the new constant; constants equal the builder's | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_applicability_pin.py` | Wave 0 (new tests) |
| WBIND-01 | leg 1 (real v1 bytes refused, `SVC_APPLICABILITY_FILE_DIGEST_MISMATCH`), leg 2 (v1 citation refused, `SVC_APPLICABILITY_FILE_NOT_BOUND`), each load-bearing | unit | same file | Wave 0 |
| WBIND-01 | closures and module lists unchanged | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_entry_gates.py tests/test_run_service_retained_closure.py tests/test_run_service_pins.py "tests/test_run_service_crash_matrix.py::test_the_run_service_import_closure_holds_only_tracked_src" "tests/test_run_service_crash_matrix.py::test_the_tracked_run_service_files_are_pinned"` | yes |
| WSPLIT-01 | each pin checked in its own place, with legs; profile bytes unchanged; record states the split | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_entry_sources.py tests/test_run_service_request.py` | Wave 0 |
| WSPLIT-01 | profile and ruling record byte-unchanged | command | `git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json .planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md` exits 0 | yes (command) |
| WGATE-01 | exact test-path list, planted extra file refused; reader outside every closure, planted import refused | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_decision_reader_purity.py` | Wave 0 |
| D63-04 | match/global/attribute-store plants refused; nine writer-only names pinned | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_run_records_purity.py` | Wave 0 |
| WREG-01 | no unnamed outcome change | script | `./.venv/Scripts/python.exe -B .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-COMPARE.py.txt --baseline <62-WREG-BASELINE-RUN.txt> --phase-end <63 run file>` plus the ruled list | yes (Phase 62 tool) |
| WREC-01 (install) | 21 records, ids equal `APPROVED_CONTROL_IDS`, uniform stamp on the installed file | unit | `tests/test_run_service_applicability_pin.py` and `tests/test_ems_v2_run_records.py` | partly |

### Sampling Rate
- **Per task commit:** the quick command for the files the task edits; lint only the edited files with `./.venv/Scripts/python.exe -m ruff check <edited files>` (never `--fix`, never repo-wide), then `tests/test_lint_line_length_regression.py`.
- **Per wave merge:** seam quick plus `tests/test_ems_v2_*.py` plus `tests/test_run_service_pins.py`, and the dispatch check `./.venv/Scripts/python.exe -B <62-DISPATCH-CHECK.py.txt> --end HEAD`.
- **Phase gate:** runs A, B and C of 62-02 in the background, compared node by node with the Phase 62 baseline, with every developer-ruled red listed; read the pytest summary line, never a piped exit code.

### Wave 0 Gaps
- [ ] the nine new tests above, each in an existing file; no new test file is required
- [ ] the WSPLIT record file
- [ ] the leg-1 bytes decision (Open Question 1)

## Security Domain

Fixture-only phase; no live run, request, network or credential. `security_enforcement` is not set to false.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V5 Input Validation | yes | the sha pin and the citation check on the records file; closed 8-key records |
| V6 Cryptography | yes (integrity only) | `hashlib.sha256` through `chain.sha256_hex`; no hand-rolled hash |
| V2/V3/V4 | no | no authentication, sessions or access control are touched |

## Threat-model input (candidate STRIDE rows; every `mitigate` names its enforcing check)

Checks marked **existing** were found in the tree; **new** must be created by a task in the same plan.

| ID | STRIDE | Threat | Disposition | Enforcing check |
|----|--------|--------|-------------|-----------------|
| T-63-01 | Tampering | records file replaced by other bytes (including the real v1 file) | mitigate | `test_the_real_v1_bytes_are_refused_by_the_sha_pin` (**new**, leg 1; load-bearing by disarming `_pinned_file_digest_matches` in memory); existing `test_the_pinned_applicability_file_is_checked_before_submission` is outside the seam (stop 1) |
| T-63-02 | Spoofing | a file with a matching sha but the v1 citation is accepted | mitigate | `test_a_v1_citing_records_file_is_refused_by_the_citation_check` (**new**, leg 2; disarm `_pinned_records_bound`) |
| T-63-03 | Tampering | installed bytes differ from the staged, builder-derived bytes | mitigate | `test_the_installed_records_equal_the_staged_records_byte_for_byte` (**new**); existing `test_the_staged_records_equal_a_fresh_derivation` (`tests/test_ems_v2_run_records.py:126`) |
| T-63-04 | Tampering | profile pin and authority pin conflated, so one check accepts the other's value | mitigate | `test_each_pin_is_checked_in_its_own_place` (**new**, legs disarm `_ems_pin_matches` and `_applicability_bound`) |
| T-63-05 | Tampering | approved profile or its ruling record edited | mitigate | `test_the_approved_profile_is_byte_unchanged` (**new**, sha256 equals `APPROVED_PROFILE_DIGEST`); command `git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- <profile> <23-CHECKPOINT-PROFILE-REVIEW.md>` exits 0 |
| T-63-06 | Elevation of privilege | the decision reader is wired into the run service | mitigate | `test_no_other_src_module_names_the_decision_reader` (**existing**, :238); `test_no_other_test_module_names_the_decision_reader` and `test_the_reader_is_outside_every_run_service_import_closure` (**new**, each with a load-bearing planted leg) |
| T-63-07 | Tampering | the import closure or module lists change through the new constants | mitigate | `test_the_run_service_import_closure_holds_only_tracked_src`, `test_the_tracked_run_service_files_are_pinned`, `test_the_entry_first_party_imports_are_exactly_the_allowlist`, `test_run_service_pins.py` (all **existing**, measured green in the swap) |
| T-63-08 | Repudiation | a golden or digest accepted silently by an agent | mitigate | `62-WREG-COMPARE.py.txt` run at phase end lists every outcome change; `git diff --quiet HEAD -- docs/run_service/TERMINAL_RECORD_GOLDEN.json docs/demo3/FIXTURE_RUN_PACKAGE.json` exits 0 after the plan; the developer's per-test ruling is recorded verbatim (a human checkpoint, never agent-written) |
| T-63-09 | Tampering | an outside-seam test is edited by an executor | mitigate | `62-DISPATCH-CHECK.py.txt --end HEAD` (D9.existing) prints `PROBLEMS 0` |
| T-63-10 | Tampering | builder scope gate misses `match`, `global` or attribute-store routes (WR-01/02) | mitigate | the new plant tests in `tests/test_ems_v2_run_records_purity.py`, each red against the old gate first |
| T-63-11 | Tampering | allowlist widened with writer-only names (WR-03) | mitigate | `test_no_scope_allowlist_admits_a_forbidden_name` extended with `WRITER_ONLY` (**new**) |
| T-63-12 | Information disclosure | a credential-shaped literal lands in src | mitigate | `test_no_real_credential_or_key_material_in_the_repository` (**existing**; patterns do not match the new 40-hex values) |
| T-63-13 | Tampering | a worktree-shadowed interpreter measures the wrong repository (T-1-28) | accept | CLAUDE.md invariant; every command starts with the venv interpreter; the guard denies bare python |

## Sources

### Primary (HIGH)
- Measurement runs in `scratchpad/`: `p63r_out_ctl.txt`, `p63r_out_ctl2.txt`, `p63r_out_swp.txt`, `p63r_out_swp2.txt`, `p63r_out_swpB.txt`, `p63r_out_ctlB.txt`, `p63r_out_swb.txt`, `p63r_diff_swp.txt`, `p63r_zip.txt`, `p63r_swap.diff`
- `src/hayes_verify/run_service_entry.py`, `run_service_request.py`, `ems_v2_run_records.py`
- `tests/test_run_service_*.py`, `tests/test_ems_v2_decision_reader_purity.py`, `tests/test_ems_v2_run_records*.py`, `tests/test_demo1b_consumption_record.py`, `tests/test_aa4_suite_credential_sweep.py`
- `.planning/v6.5-DISPATCH-RULE.md`, `.planning/REQUIREMENTS.md`, `.planning/phases/62-.../62-REVIEW-R3.md`, `62-WREG-RESULT.md`, `62-WREG-BASELINE-RUN.txt`, `.planning/phases/55-.../55-REVIEW-PACKET.md`

### Secondary / Tertiary
- None. No external documentation was needed; no web source used.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH (no external packages)
- Drift table: HIGH for the 106 (run, committed copy, rerun with failure lines); MEDIUM for completeness (the demo0 set C and the packet tests could not be fully measured)
- Architecture and placement: HIGH (read from source), recommendations MEDIUM
- Pitfalls: HIGH for 1-5, MEDIUM for 6-7

**Research date:** 2026-11-23
**Valid until:** until the next commit that touches `src/hayes_verify/run_service_*.py` or the seam tests (re-measure then)
