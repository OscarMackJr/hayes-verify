---
phase: 82-driver-run-service-test-hardening
verified: 2026-12-10T23:50:00Z
status: passed
score: 7/7 must-haves verified
overrides_applied: 0
---

# Phase 82: Driver & Run-Service Test Hardening Verification Report

**Phase Goal:** The real-render driver fails closed and its exit codes are tested over fixture stores, never the real
store. The real-render test checks what it claims. The CR72 run-service and governance-test gaps are closed
(CLDRV-01, CLDRV-02, CLRS-01, CLRS-03).
**Verified:** 2026-12-10
**Status:** passed
**Re-verification:** No, this is the initial verification. Gap plan 82-04 (R82-E1) ran before this report.

Phase surface: commits 52855c89f1, 7a62d306bf, 03b9dc720a (82-01); 92fee813dc, ce3bf29d4e, 99e83a8083 (82-02);
44e3040529, f23c8d9a6b (82-03); 7b10162d99, cca898e64a (82-04). The code diff `bb177324a2..15eba784ff -- scripts src tests`
touches 11 files. One file is added (`tests/test_demo5_real_render_driver.py`). No file is deleted or renamed, and
`CLAUDE.md`, `.gitignore` and `pyproject.toml` are unchanged.

The requirement set is taken from ROADMAP § Phase 82: CLDRV-01, CLDRV-02, CLRS-01 and CLRS-03. CLGOV-01 belongs to
Phase 81 and is already complete. It binds this phase as a constraint and is checked as truth 7.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | SC1: `tests/test_demo5_real_render_driver.py` holds the six CLDRV-01 tests, including `test_main_exit_codes_and_fail_closed_order` over exits 0/2/3/4/5/6. The file is in shard-1 with an estimates entry and reads no real store. | VERIFIED | The file has 9 tests: the six named ones, `test_a_prefixed_output_dir_inside_an_input_root_is_refused` (82-04) and the two T-82-07 guards. `test_main_exit_codes_and_fail_closed_order` (:352) asserts each exit: 0 with the file written and its sha printed; 2 for an unstable render; 3 for a figure off by one; 4 for a store written during the render; 5 for a non-empty output dir and for an output dir inside the store; 6 for a foreign `__file__`. It also checks the order: 6 beats a non-empty dir, and an overlap refuses before any listing or render (`writer_calls == []`). Every `main` call goes through `_run_main`, which always passes the fixture roots. `test_no_driver_main_call_reads_the_real_store` and `test_no_driver_test_reads_a_module_root` enforce that by AST, with positive plants. `suite_shards.json` lists the file in shard-1, and `suite_estimates.json` has its entry. |
| 2 | SC2: `test_the_inputs_are_unchanged_by_the_render` renders between its before- and after-listings, and `test_each_imported_detector_is_called` passes (CLDRV-02). | VERIFIED | The diff in `tests/test_demo5_real_render.py` takes the before-listings, calls `_real_result()`, asserts `refusal is None`, takes the after-listings, then asserts after == before for both roots. The store leg passed once as the D82-05 probe (`82-01-probe`: exit 0, `1 passed`). `test_each_imported_detector_is_called` has two halves. The AST half reports `percent_problems` once its `_guarded` call is removed in memory. The runtime half wraps 11 detectors and requires each count to be at least 1. It passed in this run. |
| 3 | SC3: each CLRS-01 test passes, and a `run_service_entry.py` edit is followed by green runs of the crash matrix, entry gates, output regen and applicability pin. | VERIFIED | The `ß`/`SS` row (expected False) is in `OVERLAP_TABLE`, and the table now has 27 rows. The single-stray plant is in `test_the_remove_temporary_allowlist_admits_only_the_two_named_callers`, and the `len(remove_calls) > 1 and` guard is gone (`test_run_service_store_gates.py:1011`). `test_a_non_utf8_test_file_is_reported_not_raised` passes, and the sweep test asserts `unreadable == []`. `_draft_bytes` reads `blob_at(REPO_ROOT, "HEAD", ...)`; `test_a_working_tree_only_draft_change_does_not_pass` plants a bad draft in the working tree, checks that HEAD's draft is still returned, and checks that OSError gives None, which makes `_draft` raise AssertionError. `test_no_untracked_module_bypasses_the_fallback` exists, and its docstring states the Wave 2D exposure. All passed in this run. The entry was edited in 82-02 and again in 82-04, and both heavy sets ran the crash matrix, output regen, applicability pin, command and closing packets: `82-02-heavy` and `82-04-heavy` were each `1 failed, 897 passed`, and the one failure is the pre-registered R71-E1 node. The entry gates ran green in the 82-04 light set (exit 0, `180 passed`). |
| 4 | SC4: the four CLRS-03 nodes pass with their stale pins updated (R80-33..R80-36). | VERIFIED (at HEAD; the Phase 83 suite pass is CLEND-01's evidence) | R66-C07: 62 -> 67, with the five demo5 modules pinned by name and the commit that added each. R66-C08: 11 -> 13, with `demo5_read_model.py` and `demo5_semantics.py` admitted by name. RSG-STAGE-TWO: `importers == ['demo5_labels.py']`, plus `labels_retained_use_problems == []`, which pins the read set to the three R82-P2 constants, allows no calls and no build. That helper is shown to be load-bearing by four in-memory plants (`test_the_labels_retained_use_check_is_load_bearing`). RSG-GATE passes. All 4 nodes, and the load-bearing test, passed in this run. `82-03-red` shows RSG-STAGE-TWO red before the fix. |
| 5 | CR82-CR-01 (critical, R82-E1) is closed by a named test. | VERIFIED | `output_overlap_problems` (`scripts/demo5_real_render.py:447-468`) adds `_NOT_DRIVE_LETTER` when the output dir's lexical drive or resolved drive is not a plain `X:`. `test_the_output_dir_may_not_overlap_an_input_root` has these legs: verbatim, device and UNC for each of the 3 roots (`missed == []`); a rooted path that is allowed; a patched `Path.resolve` that proves the resolved branch; and a junction. `test_a_prefixed_output_dir_inside_an_input_root_is_refused` checks at `main` level: exit 5, no listings, nothing created. Before the fix, `82-04-t1-red` failed with the six missed spellings. Both passed in this run. |
| 6 | CR82-CR-02 (critical, R82-E1) is closed by a named test. | VERIFIED | `_fold` (`run_service_entry.py:979`) falls back to a one-code-point title case. `test_every_titlecase_partner_folds_to_one_directory` derives all 27 partners from `range(0x110000)`, requires each to overlap in both directions, and checks that U+00DF is kept. `test_the_titlecase_fold_is_load_bearing` disarms the fold both ways in memory. Before the fix, `82-04-t2-red` failed with all 27 missed. Both passed in this run. |
| 7 | CLGOV-01 constraints hold over the phase (no new or renamed `run_service_*` module, no `CLAUDE.md`/`.gitignore` edit, the new test file assigned to shard-1). | VERIFIED | `git diff --name-status --diff-filter=ADR bb177324a2 15eba784ff -- src scripts tests` shows only `A tests/test_demo5_real_render_driver.py`, and `git diff --name-only` over `CLAUDE.md .gitignore pyproject.toml` is empty. The partition suite passed in this run (12 tests, including `test_every_test_file_is_assigned_to_exactly_one_shard` and the collected-sum/AST-floor test). Debt-marker grep over the added lines found none. |

**Score:** 7/7 truths verified

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `scripts/demo5_real_render.py` | check-then-write, overlap refusal, guarded steps, injectable `main` | VERIFIED | The one `deliver` call comes after every `listing` call and every `return 2/3/4`, which `test_a_failed_input_check_leaves_no_render` asserts by AST. `deliver` writes to `.partial`, re-hashes, then calls `Path.replace`. `main` has keyword parameters for the roots, run id, figures, module file and render function, and the shadow check stays bound to `REPO_ROOT`. |
| `tests/test_demo5_real_render_driver.py` | 6 CLDRV-01 tests and the T-82-07 guards | VERIFIED | 9 tests, all substantive, all passing. |
| `tests/test_demo5_real_render.py` | WR-05 reorder, IN-02 test, R82-P1 helpers | VERIFIED | Diff reviewed. The 15 non-store tests pass. |
| `src/hayes_verify/run_service_entry.py` | one-to-one `_fold` with the titlecase fallback | VERIFIED | `path_key` folds the drive and every part. |
| `tests/test_v67_run_package.py`, `tests/test_v67_consumption_record.py`, `tests/test_run_service_store_gates.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_run_service_retained_gates.py` | CLRS-01 and CLRS-03 legs | VERIFIED | See truths 3 and 4. |
| `tests/suite_shards.json`, `tests/suite_estimates.json` | shard-1 assignment and estimates entry | VERIFIED (counts lag; see Observations) | |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| driver tests | `main` | `_run_main` always passes the fixture roots | WIRED. The AST guards prove no other call path exists. |
| `main` | `output_overlap_problems` | called before any listing | WIRED. The order is asserted at `main` level. |
| `check_counts` | 11 detectors | `_guarded(...)` and the runtime counting wrappers | WIRED |
| `paths_overlap` / `path_key` | `_fold` | drive and parts | WIRED. The load-bearing disarm proves it. |
| stage-two gate test | `labels_retained_use_problems` | called on the real `demo5_labels.py` source | WIRED |
| v6.7 sweep test | `_swept_sources` | `unreadable == []` | WIRED |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| The phase's tests at HEAD | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` over the driver file, `test_demo5_real_render.py`, 6 run-package nodes, 2 consumption nodes, 3 profile-boundary nodes, 3 retained-gate nodes and `test_suite_shard_partition.py`, with `-k "not real_render_matches and not two_real_renders and not inputs_are_unchanged"` | `C:/temp/v71-p82/82-verify-focused.exit` = 0; `49 passed, 3 deselected in 21.69s` | PASS |
| Executor evidence | `.exit` files in `C:/temp/v71-p82/` | Every GREEN, light and probe run has exit 0. Every RED run has exit 1, by assertion. Both heavy sets have exit 1, with only the R71-E1 node failing. | PASS |

### Requirements Coverage

| Requirement | Source Plan | Status | Evidence |
|-------------|-------------|--------|----------|
| CLDRV-01 | 82-01, 82-04 | SATISFIED | Truths 1 and 5 |
| CLDRV-02 | 82-01 | SATISFIED (the suite run is CLEND-01's) | Truth 2 |
| CLRS-01 | 82-02, 82-04 | SATISFIED | Truths 3 and 6 |
| CLRS-03 | 82-03 | SATISFIED (the Phase 83 suite pass is CLEND-01's) | Truth 4 |

No requirement is orphaned. The REQUIREMENTS.md boxes are still unticked, and ticking them is left to the orchestrator.

### Threat-model audit (CLAUDE.md rule)

I parsed the last `<threat_model>` block of each of the four plans and checked every row: 59 rows in all, 58 `mitigate`
and 1 `accept` (T-82-29). Every `mitigate` row names either a test function or a named command. Every named test
function exists in `tests/`. The only names the script flagged were test module names, which it mismatched against
`def` lines.

### Anti-Patterns Found

The added lines in `scripts src tests` carry no TBD, FIXME, XXX, TODO or HACK marker. The `except Exception` lines carry
`# noqa: BLE001`, which is a recorded agent pick and is the behavior D82-02 requires.

### Observations (not gaps; no ruling covers them)

- **OBS82-V-01 (info):** the shard records lag the tree. `tests/suite_estimates.json` says the driver file gave
  `8 passed in 2.70s`, and `tests/suite_shards.json` records shard-1 as `collected: 311`. 82-04 added a ninth test
  to that file, and its plan forbade touching either JSON (GOV_DIFF=0). The partition test checks only the sum and
  the AST floor, so it stays green. Other new tests from 82-02 and 82-04 are not reflected in the counts either. No
  success criterion depends on these counts. The Phase 83 end suite re-measures, and the orchestrator may want to add
  this to the Phase 83 table.

### Human Verification Required

None. Every criterion can be checked by fixture test, code inspection or written record.

## Carried to Phase 83 (routed, not failed)

| Item | Ruling |
|------|--------|
| CR82-WR-01 (`deliver` failures and a file-valued `--output-dir` escape the exit set with a path-bearing traceback) | R82-E2 |
| CR82-WR-02 (unguarded statements around the detectors; unreachable guarded `derived_figures` step) | R82-E2 |
| CR82-WR-03 (nested fixture roots cannot tell roots apart in the `main`-level legs) | R82-E2 |
| CR82-WR-04 (`.partial` cleanup and the errors-only refusal in `deliver` are not exercised) | R82-E2 |
| CR82-WR-05 (`labels_retained_use_problems`: 8 rules, 4 proven by plants) | R82-E2 |
| CR82-IN-01..05 | R82-E2 |
| K-1 (`claim_values(text)` evaluated outside `_guarded`, `scripts/demo5_real_render.py:292`) | R82-E2 |
| K-2 (stale `_two_caller_store` docstring) | R82-E2 |
| CR82G-WR-01 (the drive-letter rule covers the output dir only; a non-plain root spelling fails open inside `output_overlap_problems`) | R82-E3 |
| CR82G-IN-01..05 | R82-E4 |
| Checker W-1 for 82-04 (a durable driver import-allowlist assertion) | agent pick, not a ruling (82-EXECUTION-RULINGS.md) |
| A3 (uncaught `build_inputs`/`listing` failures) | out of scope by R82-P4; not asked |

## Disclosures

- **Pre-registered red:** `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`
  (R71-E1) is the only FAILED line in `82-02-heavy` and `82-04-heavy` (each `1 failed, 897 passed`). It is expected.
- **Store legs:** `test_the_inputs_are_unchanged_by_the_render` ran once only, as the 82-01 D82-05 probe
  (`1 passed`). I did not re-run it, nor the other two real-store nodes. Their suite pass belongs to Phase 83.
- **Agent picks, recorded in the SUMMARYs as not rulings:**
  - 82-01: the `.partial` temp name and `Path.replace`; step exceptions counted under `figures`; the IN-02 AST and
    runtime halves; the shard bump of +8; `figures=None` on a `_REFUSALS` in the helper; `# noqa: BLE001`; the
    T-82-07 split into two guards.
  - 82-02: `_fold` as a module-private helper that also folds the drive; the PACKAGE_DIR patch in the
    working-tree-only leg; `_swept_sources` returning `(sources, problems)`; the `_two_caller_store` docstring left
    unedited, which is K-2; the CR72-WR-03 docstrings.
  - 82-03: the helper `labels_retained_use_problems` and the wording of the exemption comment. The `GOV_DIFF=1` was
    taken as met on the committed-tree diff (82-EXECUTION-RULINGS.md).
  - 82-04: P1-P10 and the inline drive test.
- **Checker W-1 carry:** routed to the Phase 83 table as an agent pick. No ruling covers it.
- **Verifier run:** one focused pytest (output `C:/temp/v71-p82/82-verify-focused.txt` and `.exit`). It deselected
  the three real-store nodes and did not run the full suite or the heavy set. No file other than this report was
  written in the repository.

---

_Verified: 2026-12-10_
_Verifier: Claude (gsd-verifier)_
