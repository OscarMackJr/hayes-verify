---
phase: 88-console-core-fixture-only-boundary
plan: 04
subsystem: demo6-console
tags: [RCBND-01, RCBND-03, RCBND-04, console-core, fixture-only, boundary, closure-pin, recorders]
requires:
  - "88-01: demo6_console_records.py (spent_id_problem, V66_DRAFT_AUTHORIZATION_ID, the SPENT_* details, build_review, record_bytes)"
  - "88-02: demo6_console.py part 1 (Workspace, open_workspace, the sandbox), module pin 69"
  - "88-03: demo6_console.py part 2 (create_review, approve_review, start_run, list_runs, _spent_id_problem), shard-6 at 1777 / 10181"
provides:
  - "tests/test_demo6_console_boundary.py: 14 boundary tests (RCBND-01, RCBND-03, RCBND-04) with 19 in-memory RED legs"
  - "tests/suite_shards.json: the new file in shard-6, collected 1791, unsharded 10195"
affects: [89, 90]
tech-stack:
  added: []
  patterns:
    - "recording (not raising) stubs on socket connect, create_connection, getaddrinfo, urlopen and Popen, installed with monkeypatch.setattr before any planted call"
    - "denylist rules passed as a tuple of (id, function) pairs, so each leg drops one rule in memory"
    - "a forbidden-reach sweep over names, attributes, keywords, arguments, aliases, definitions and string constants, one problem per needle"
key-files:
  created:
    - tests/test_demo6_console_boundary.py
    - .planning/phases/88-console-core-fixture-only-boundary/88-04-SUMMARY.md
  modified:
    - tests/suite_shards.json
key-decisions:
  - "Disclosure 1: the v4.1 authorization carries no RSA id, so it is refused by the structural console-id rule, not by a literal; the repository-wide id test scans the top-level .planning/*.json records without naming any file (agent pick (Q8), not a ruling)"
  - "Disclosure 2: the full denylist (the aa4_ prefix and run_service_retained) applies to direct imports; the whole closure admits aa4_run_record_sink and run_service_retained, which the run service brings in, and the test asserts both are present (agent pick (Q8), not a ruling)"
  - "Disclosure 3: the adapter's extra tops http and urllib are not pinned in Phase 88; Phase 89 extends the pin (agent pick (Q8), not a ruling)"
  - "Disclosure 4: the test names are the RCBND proposals, unrenamed (agent pick (Q8), not a ruling)"
  - "the forbidden-reach sweep reports one problem per needle, and each leg checks only its own needle's problems, because the publish plant also contains the consumption needle (agent pick (Q8), not a ruling)"
  - "each RED line is printed after a newline, so it starts its own output line and the anchored RED grep sees all 19 (agent pick (Q8), not a ruling)"
requirements-completed: [RCBND-01, RCBND-03, RCBND-04]
duration: 40min
completed: 2026-12-16
---

# Phase 88 Plan 04: Console fixture-only boundary Summary

`tests/test_demo6_console_boundary.py` proves the console core's fixture-only boundary with 14 named tests and 19
in-memory load-bearing legs. The static side is tested three ways: the closure reaches no network top and no dynamic
call; the direct and closure denylists hold; and the closure matches its exact pre-registered pin. The runtime side
runs a whole console journey, sealing a real fixture run, with recording stubs on the five network and process entry
points. Every recorder stays empty. A spent id (the v6.7 id, the v6.6 draft id, a non-console id and a ledgered id) is
refused before `main`. A spy on `run_service_entry.run` sees no retained set and no consumption. The core names no
forbidden reach. Every RSA id spelled in the repository is refused. The demo6 module set is pinned to its two modules.
All 14 passed on the first run against the committed core. No src file changed.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 | 90fb71c83b | test(88-04): console fixture-only boundary: closure pin, journey recorders, spent ids, run spy, module set (RCBND-01, RCBND-03, RCBND-04; D88-04, D88-09) |
| 2 | this commit | docs(88-04): summary |

BASE = 953fbd4b55fffa2fcaedeea3536b3b11815b2c20 (`C:/temp/v80-p88/88-04-base.txt`). The plan file's sha256
`a78b7bf3898c77f39c6f32b6ca8b10fc7c96a92161996e7033c9a54a945db7c5` was confirmed before Task 1. N0 = 266
(`C:/temp/v80-p88/88-04-porc0.txt`), equal to the dispatch figure. The pytest process check was `0` before each run.

`git show --name-status --format= 90fb71c83b` printed exactly `M tests/suite_shards.json` and
`A tests/test_demo6_console_boundary.py`. numstat BASE..90fb71c83b `tests/suite_shards.json` was `3 2`.
`git diff --quiet BASE HEAD -- src` gave `src-unchanged 0`.

Earlier plans of the phase:

- 88-01: a9c49aa519, 66699c751e, 883905a529, and 7bf73f1e57 (the orchestrator's frontmatter correction).
- 88-02: 0c4349257a, 8a233fc8b7 and a4e8f98ef1.
- 88-03: f4ba5e3faf, fcf93e64b4, 8cc74975b2 (fix) and 953fbd4b55.

## Disclosures (agent picks under Q8, not developer rulings), verbatim from the plan

1. **The v4.1 id.** As 88-01 § Disclosure: the v4.1 authorization has no `RSA-` id, so it is refused by the
   structural console-id rule, not by a literal. `test_every_repository_authorization_id_is_refused_by_the_console`
   scans the top-level `.planning/*.json` records (where the v4.1 consumption record lives) without naming any file,
   and the spent-id test's docstring says so. The developer may revisit; a literal would need a ruling naming it.
2. **The denylist is narrowed where the run service forces it.** RCBND-01 lists the `aa4_` prefix and
   `run_service_retained` as denied. The run service's own closure contains `aa4_run_record_sink` and
   `run_service_retained` (`run_service_entry.py:181`, `demo3_fixture_run.py:34`; research Pitfall 2). So the full
   denylist applies to the demo6 modules' **direct** imports, and to the **whole closure** with those two names
   admitted. The test asserts both names are present in the closure, so the narrowing is visible, not silent.
3. **The adapter's extra tops** (`{"http", "urllib"}` in RCBND-01) belong to the Phase 89 adapter, which does not
   exist yet. This plan pins the core; Phase 89 extends the pin (ROADMAP Phase 89 SC5).
4. **Test names** are the RCBND proposals, unrenamed.

## RCBND-01: met with two narrowings (disclosure, not a ruling)

RCBND-01 is met with two narrowings. (1) The full denylist of RCBND-01 (the `aa4_` prefix and
`run_service_retained`) applies only to the core's direct first-party imports, and the closure admits
`aa4_run_record_sink` and `run_service_retained`, which the run service itself brings in (Disclosure 2, T-88-59).
(2) The adapter's `{"http", "urllib"}` tops pin is not in Phase 88 and is carried to Phase 89 (Disclosure 3,
T-88-69).

This goes to the developer at phase close as a disclosure. No agent has ruled on it, and no agent records a ruling on
it. The `requirements-completed` value of this SUMMARY and the RCBND-01 entry of the requirement map below are to be
read with this section. Until the developer answers, the record is that the disclosure has not been answered.

## Requirement map

| Requirement | Enforcing tests (node ids) | ROADMAP Phase 88 SC |
|---|---|---|
| RCBND-01 | `tests/test_demo6_console_boundary.py::test_console_core_closure_reaches_no_network`, `::test_console_core_closure_matches_its_pin`, `::test_console_core_closure_is_load_bearing`, `::test_console_denylist_is_load_bearing`, `::test_console_journey_opens_no_connection_and_starts_no_process`, `::test_console_journey_recorders_are_load_bearing`. Read with the section "RCBND-01: met with two narrowings (disclosure, not a ruling)" above. | SC1 |
| RCBND-02 (completed by 88-03) | `tests/test_demo6_console_core.py::test_console_sandbox_root_is_never_the_repository`, `::test_console_sandbox_guard_is_load_bearing`; the workspace refusals of `tests/test_demo6_console_workspace.py` | SC2 |
| RCBND-03 | `tests/test_demo6_console_boundary.py::test_console_journey_passes_no_retained_set_and_no_consumption`, `::test_console_refuses_the_spent_authorization_ids`, `::test_console_spent_id_refusal_is_load_bearing`, `::test_every_repository_authorization_id_is_refused_by_the_console`, `::test_console_core_never_names_the_forbidden_reach`, `::test_the_forbidden_reach_sweep_is_load_bearing`; also `tests/test_demo6_console_core.py::test_a_second_start_of_a_review_is_refused_as_spent` and `tests/test_demo6_console_records.py::test_the_spent_id_predicate_refuses_each_spent_id` | SC3 |
| RCBND-04 | `tests/test_demo6_console_boundary.py::test_the_demo6_module_set_is_the_expected_one`, `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` (pin 69), `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_completeness.py` | SC4 |

The analysers are imported, not copied: `::test_the_helpers_are_imported_not_copied` (T-88-67).

## Decision map

| Decision | Plan | Implementing tests |
|---|---|---|
| D88-01 | 88-02 | `tests/test_demo6_console_workspace.py::test_workspace_path_refusals`, `::test_a_junction_workspace_is_refused`, `::test_the_workspace_path_guard_is_load_bearing` |
| D88-02 | 88-02 | `tests/test_demo6_console_workspace.py::test_workspace_create_reopen_and_foreign_directory` |
| D88-03 | 88-02, 88-03 | `tests/test_demo6_console_workspace.py::test_console_sandbox_holds_exactly_the_files_main_reads`; `tests/test_demo6_console_core.py::test_each_sandbox_file_is_needed_by_main` |
| D88-04 | 88-03, 88-04 | `tests/test_demo6_console_core.py::test_start_uses_main_with_fourteen_tokens`; `tests/test_demo6_console_boundary.py::test_console_journey_passes_no_retained_set_and_no_consumption` |
| D88-05 | 88-02, 88-04 | `tests/test_demo6_console_workspace.py::test_the_commit_reader_cases`, `::test_the_real_checkout_commit_reads`; `tests/test_demo6_console_boundary.py::test_console_core_closure_reaches_no_network` (no `_git_reader`, no `subprocess` top) |
| D88-06 | 88-03 | `tests/test_demo6_console_core.py::test_start_is_busy_while_the_lock_is_held` |
| D88-07 | 88-01, 88-03 | `tests/test_demo6_console_records.py::test_the_stage_error_is_the_c7_form`; `tests/test_demo6_console_core.py::test_every_stage_returns_the_c7_form` |
| D88-08 | 88-01, 88-03 | `tests/test_demo6_console_records.py::test_the_console_ids_have_the_minted_shape`; `tests/test_demo6_console_core.py::test_create_review_records_the_corpus_choice_and_mints_fresh_ids` |
| D88-09 | 88-01, 88-03, 88-04 | `tests/test_demo6_console_records.py::test_the_spent_id_predicate_refuses_each_spent_id`, `::test_each_spent_id_check_is_load_bearing`, `::test_the_v66_draft_id_matches_its_home`; `tests/test_demo6_console_core.py::test_a_second_start_of_a_review_is_refused_as_spent`; `tests/test_demo6_console_boundary.py::test_console_refuses_the_spent_authorization_ids`, `::test_console_spent_id_refusal_is_load_bearing`, `::test_every_repository_authorization_id_is_refused_by_the_console` |
| D88-10 | 88-01, 88-03 | `tests/test_demo6_console_records.py::test_the_approval_keeps_the_approver_as_given`; `tests/test_demo6_console_core.py::test_approval_is_write_once_and_requires_an_approver` |
| D88-11 | 88-01, 88-03 | `tests/test_demo6_console_records.py::test_the_authorization_window_is_one_hour`; `tests/test_demo6_console_core.py::test_a_late_start_is_refused_by_the_service_window` |
| D88-12 | 88-01, 88-03 | `tests/test_demo6_console_records.py::test_the_approval_schema_is_closed_and_well_formed`, `::test_the_approval_schema_and_hand_check_agree`, `::test_the_approval_closed_key_check_is_load_bearing`; `tests/test_demo6_console_core.py::test_approval_is_write_once_and_requires_an_approver`, `::test_start_without_approval_is_refused` |
| D88-13 | 88-01, 88-03 | `tests/test_demo6_console_records.py::test_the_corpus_names_are_the_two_tracked_corpora`; `tests/test_demo6_console_core.py::test_corpus_choice_clean_and_mismatch_both_seal`, `::test_an_unknown_corpus_is_refused` |
| D88-14 | 88-02 | `tests/test_demo6_console_workspace.py::test_a_foreign_store_is_refused_and_left_untouched`, `::test_a_linked_sandbox_or_store_is_refused_on_reopen` |
| D88-15 | 88-03 | `tests/test_demo6_console_core.py::test_list_runs_reads_through_store_read_run` |

D88-01 to D88-15 all hold at phase end: every test above is in the phase verify set, which is green.

## Pre-registered figures, checked

None was measured first.

| Figure | Pre-registered | Seen |
|---|---|---|
| shard-6 / unsharded after 88-03 | `1777` / `10181` | at BASE (the Edit replaced exactly these values) |
| `tests/test_demo6_console_boundary.py` collected | `14` | `14 tests collected in 0.41s` (`88-04-collect.txt`) |
| shard-6 / unsharded after Task 1 | `1791` / `10195` | `shard-6 1791 10195 True 1`; post1 green |
| first run of the new file | `14 passed`, 19 `RED ` lines | `14 passed` on the first run, all 19 legs red by AssertionError; 19 anchored lines after the printer change (deviation 1) |
| `run_service_entry` first-party closure (18) and the core pin (19 tops, 20 first-party, `hayes_verify.aa4_run_record_sink:open`) | as plan | `::test_console_core_closure_matches_its_pin` green against the pins as written |
| records pin (3 first-party, 7 tops, no dynamic) | as plan | same test, green |
| RSA ids before Phase 88 include both spent ids | `RSA-V66-RISKMVP-42AA362C`, `RSA-V67-RISKMVP-42AA362C` | non-vacuity assertion of `::test_every_repository_authorization_id_is_refused_by_the_console` green |
| phase verify-set demo6 total | `78` | `78 tests collected in 0.74s` (`88-04-collect4.txt`) |

## RED legs (`C:/temp/v80-p88/88-04-run.txt`, exit `0`, `14 passed in 2.92s`)

RED closure_network_top AssertionError
RED closure_dynamic_call AssertionError
RED closure_pin_tops_added AssertionError
RED closure_pin_first_party_missing AssertionError
RED closure_pin_dynamic_added AssertionError
RED closure_pin_unpinned AssertionError
RED deny_exact AssertionError
RED deny_prefix AssertionError
RED deny_suffix AssertionError
RED recorder_socket_connect AssertionError
RED recorder_create_connection AssertionError
RED recorder_getaddrinfo AssertionError
RED recorder_urlopen AssertionError
RED recorder_popen AssertionError
RED spent_id_guard AssertionError
RED reach_retained AssertionError
RED reach_consumption AssertionError
RED reach_publish_v67 AssertionError
RED reach_install_network_block AssertionError

The anchored grep `^RED [a-z0-9_]+ AssertionError$` printed `19`, and each of the 19 labels printed `1`.

## Runs and checks

- First run (`88-04-run-first.txt`, exit `0`): `14 passed in 3.00s`. All 19 RED lines were present, but five shared
  a line with pytest's progress dots, so the anchored grep printed `14` (deviation 1).
- Final run (`88-04-run.txt`, exit `0`): `14 passed in 2.92s`; anchored RED count `19`.
- post1 (`88-04-post1.txt`, exit `0`): `17 passed in 21.40s`.
- Phase verify set (`88-04-set.txt`, exit `0`, background): `278 passed in 133.81s (0:02:13)`. The real-render grep
  printed `0`; `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` was not run
  (D78-10). No full suite was run (Q7).
- collect4 (`88-04-collect4.txt`): `78 tests collected in 0.74s`.
- Walk (`88-04-walk.txt`): `DANGLING 0`.
- ruff on `tests/test_demo6_console_boundary.py`: `All checks passed!`.
- Test-file greps: `install_network_block()` `0`; `repository_root=REPO_ROOT` `0`; `demo1b_run` `0`.
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Porcelain after the Task 1 commit: `266` (N0 `266`).
- No V67-id run was executed: in both spent-id tests, `entry.main` is a recording stub before any start that
  carries a spent id, and the sandbox `.planning/` was asserted empty.

## Deviations from Plan

1. **[Rule 1 - Bug] RED lines printed after pytest's progress dots.** On the first run all 14 tests passed and all 19
   legs printed their RED line. But five lines (`closure_network_top`, `deny_exact`, `recorder_socket_connect`,
   `spent_id_guard`, `reach_retained`) began with the progress dots of the tests before them, for example
   `..RED closure_network_top AssertionError`. So the plan's anchored grep counted `14`, not `19`. This came from the
   test's own printing, not from the core, and no leg or assertion was affected. `_red` now prints `"\nRED <label>
   AssertionError"`, so each line starts its own output line. The run was repeated before the commit, and the
   first-run output was kept as `88-04-run-first.txt` / `.exit`. Only the committed file was ever committed; there
   was no amend.
2. **[Rule 1 - Bug] The forbidden-reach leg checks its own needle.** The plan's publish plant,
   `s.publish_v67_consumption_record`, also contains the `consumption` needle. So dropping only `publish_v67` would
   still leave the plant flagged, and the plan's "not flagged" leg could not go red. `forbidden_reach_problems`
   starts each problem with its needle, and each leg checks only the problems of its own needle
   (`_needle_problems`). The sweep over the two demo6 modules is unchanged: any needle in any form is a problem.
3. **[Process] `ruff format` was applied to the new test file only.** The plan names ruff check only. The formatter
   was run on `tests/test_demo6_console_boundary.py` alone, before the first run, to fix a 101-column line. ruff's
   SIM114 was fixed by hand by joining the `ast.arg` and `ast.keyword` branches. No `--fix` was used, and no other
   file was linted or formatted.
4. **Small additions beyond the plan's list:** `_is_first_party`, `_recorder`, `_flagged_names`, `_needle_problems`,
   `_flag_values`, `_red` and the constants `APPROVER`, `CREATED_AT`, `SCANNED_DIRECTORIES` and
   `_RUN_SERVICE_FIRST_PARTY` (the 18 names written out literally). `direct_first_party` keeps only targets that
   `_spec_path` resolves, so a `from hayes_verify.x import NAME` name is never read as a module. `_StubMain` writes its
   envelope with `print` rather than `sys.stdout.write`, which keeps the import list to the plan's; it is captured
   by the core's `redirect_stdout` in the same way.

## Carried to Phase 89

- The adapter's extra tops pin, `{"http", "urllib"}` (RCBND-01, Disclosure 3, T-88-69; ROADMAP Phase 89 SC5).
- The stdout rule of research Pitfall 5: `contextlib.redirect_stdout` is process-global, so the adapter and its server
  must not write to stdout while a start holds `_START_LOCK` (88-03 note).
- Phase 89 must keep `tests/test_demo6_console_boundary.py` green with the adapter in place (ROADMAP Phase 89 SC5).
- The CONSOLE_ENVELOPE_MALFORMED branch for a capture that is not JSON (88-03 fix commit 8cc74975b2) still has no
  test. This plan names no task for it, so none was added.

## Threat register notes

Every `mitigate` row's named check ran green in the final run, post1 or the verify set: T-88-56 to T-88-58, T-88-60
to T-88-65, T-88-67, T-88-68 and T-88-70 to T-88-74. T-88-59 and T-88-69 stay `accept`, and are stated in the
RCBND-01 section above. T-88-66 stays `accept` (Disclosure 1).

## Known Stubs

None.

## Self-Check: PASSED

- Commit 90fb71c83b exists on the branch. Its `git show --name-status` printed exactly its two paths, and porcelain
  stayed `266` after it.
- `tests/test_demo6_console_boundary.py` exists. The evidence files are in `C:/temp/v80-p88/88-04-*`.
