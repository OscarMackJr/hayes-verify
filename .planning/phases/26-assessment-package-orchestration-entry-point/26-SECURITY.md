---
phase: 26-assessment-package-orchestration-entry-point
audited: 2026-09-27
auditor: gsd-security-auditor (retroactive, v4.0 close ruling C4)
audit_head: 78b9c2be54
threats_total: 150
threats_closed: 150
threats_open: 0
mitigate_rows: 130
accept_rows: 20
transfer_rows: 0
blockers: 0
warnings: 5
unregistered_flags: 0
asvs_level: not declared for this phase
status: secured
row_status:
  T-26-01: closed
  T-26-02: closed
  T-26-03: closed
  T-26-04: closed
  T-26-05: closed (accepted)
  T-26-06: closed
  T-26-07: closed
  T-26-08: closed
  T-26-09: closed
  T-26-10: closed
  T-26-11: closed
  T-26-12: closed
  T-26-13: closed
  T-26-14: closed
  T-26-15: closed
  T-26-16: closed
  T-26-17: closed
  T-26-18: closed
  T-26-19: closed
  T-26-20: closed
  T-26-21: closed (accepted)
  T-26-22: closed
  T-26-23: closed
  T-26-24: closed
  T-26-25: closed
  T-26-26: closed
  T-26-27: closed
  T-26-28: closed
  T-26-29: closed
  T-26-30: closed
  T-26-31: closed
  T-26-32: closed
  T-26-33: closed (accepted)
  T-26-34: closed
  T-26-35: closed
  T-26-36: closed
  T-26-37: closed
  T-26-38: closed
  T-26-39: closed
  T-26-40: closed
  T-26-41: closed
  T-26-42: closed
  T-26-43: closed (accepted)
  T-26-44: closed (accepted)
  T-26-45: closed (accepted)
  T-26-46: closed (accepted)
  T-26-47: closed
  T-26-48: closed
  T-26-49: closed
  T-26-50: closed
  T-26-51: closed
  T-26-52: closed
  T-26-53: closed
  T-26-54: closed
  T-26-55: closed
  T-26-56: closed
  T-26-57: closed
  T-26-58: closed
  T-26-59: closed
  T-26-60: closed (accepted)
  T-26-61: closed (accepted)
  T-26-62: closed
  T-26-63: closed
  T-26-64: closed
  T-26-65: closed (accepted)
  T-26-66: closed
  T-26-67: closed
  T-26-68: closed (accepted)
  T-26-69: closed (accepted)
  T-26-70: closed
  T-26-71: closed
  T-26-72: closed
  T-26-73: closed
  T-26-74: closed
  T-26-75: closed
  T-26-76: closed
  T-26-77: closed
  T-26-78: closed (accepted)
  T-26-79: closed
  T-26-80: closed
  T-26-81: closed
  T-26-82: closed
  T-26-83: closed
  T-26-84: closed
  T-26-85: closed
  T-26-86: closed (accepted)
  T-26-87: closed
  T-26-88: closed
  T-26-89: closed
  T-26-90: closed
  T-26-91: closed
  T-26-92: closed
  T-26-93: closed
  T-26-94: closed (accepted)
  T-26-95: closed
  T-26-96: closed
  T-26-97: closed
  T-26-98: closed
  T-26-99: closed
  T-26-100: closed
  T-26-101: closed
  T-26-102: closed
  T-26-103: closed
  T-26-104: closed
  T-26-105: closed
  T-26-106: closed
  T-26-107: closed
  T-26-108: closed
  T-26-109: closed
  T-26-110: closed
  T-26-111: closed
  T-26-112: closed
  T-26-113: closed
  T-26-114: closed
  T-26-115: closed (accepted)
  T-26-116: closed
  T-26-117: closed
  T-26-118: closed
  T-26-119: closed
  T-26-120: closed
  T-26-121: closed
  T-26-122: closed
  T-26-123: closed
  T-26-124: closed (accepted)
  T-26-125: closed
  T-26-126: closed
  T-26-127: closed
  T-26-128: closed
  T-26-129: closed
  T-26-130: closed
  T-26-131: closed
  T-26-132: closed
  T-26-133: closed
  T-26-134: closed
  T-26-135: closed
  T-26-136: closed (accepted)
  T-26-137: closed
  T-26-138: closed
  T-26-139: closed
  T-26-140: closed
  T-26-141: closed
  T-26-142: closed
  T-26-143: closed
  T-26-144: closed
  T-26-145: closed (accepted)
  T-26-146: closed (accepted)
  T-26-147: closed
  T-26-148: closed
  T-26-149: closed
  T-26-150: closed
---
# Phase 26 -- Retroactive Security Audit

Retroactive audit run under the developer's v4.0 close ruling C4 (`.planning/v4.0-CLOSE-RULINGS.md`, "Close process gaps first (Recommended)"), closing the gap recorded in `.planning/v4.0-MILESTONE-AUDIT.md` (no SECURITY.md for phase 26). No implementation file was modified. The developer's rulings in `26-DECISION-RUN-ID.md` (`## Developer ruling`) and `26-CLOSE-RULINGS.md` (R26-01..R26-06) are treated as genuine and were not re-ruled.

## Method

Every table row of the LAST `<threat_model>` block of 26-01..26-14 PLAN.md (including gap-closure plans) was parsed by script: 150 rows, 150 unique IDs (per plan 5/17/13/11/15/9/9/8/10/10/9/9/13/12). For each `mitigate` row every `test_*` name was resolved against `git grep '^\s*def test_' HEAD -- tests` and `git ls-tree HEAD tests`; three stale or unnamed citations were resolved by hand to their successor tests (see warnings). All resolved checks plus those successors were executed in one targeted pytest process (`./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider <120 node ids/modules>`): **152 passed, 1 skipped, exit 0 (419.73s)**; the one skip is T-26-24's control (W-26-5). The named tests plant the offending input and assert the refusal (the phase-26 governance file carries explicit negative controls, e.g. `test_the_phase_twenty_six_sweep_fires_on_an_injected_line`, `test_the_raw_byte_check_fires_on_a_planted_carriage_return`), so each can fail on its threat; no additional per-row mutation control was run (disclosed). Rows naming per-task commands (scoped `git show --name-status`, porcelain 265, `git diff --quiet -- pyproject.toml`, `.gitattributes` pin counts, 26-01's `<automated>` heading/CR checks) satisfy CLAUDE.md's named-command clause; re-checked at HEAD: none of the 51 phase-26 commits touches `pyproject.toml`, `git diff --quiet -- pyproject.toml` exits 0, and `26-DECISION-RUN-ID.md` carries `## Provenance`, `## Agent analysis (NOT a ruling)`, `## Developer ruling` and 0 CR bytes.

## Results

150/150 closed, 0 open. 130 `mitigate` rows closed; 20 `accept` rows carry a rationale. None declares a severity column; by rationale none is high/critical (they are local-actor TOCTOU lineage T-26-21/78/136/145/146, process/attribution repudiation, and injected-seam design choices). The TOCTOU lineage was put to the developer in R26-05 ("Gap-close it (Recommended)"), which 26-14 implemented; the residual window (T-26-145) remains an accepted, disclosed risk. No accept was ruled by this auditor.

## Warnings (non-blocking)

- **W-26-1** T-26-12 cites `test_a_dangling_self_referential_symlink_is_refused_as_path_link_unresolvable`, removed by 26-08; successor `test_a_self_referential_symlink_is_refused_as_path_link_cycle` (tests/test_demo1a_assessment_package_writer.py:225) exists and passed. The stale citation is itself registered and accepted as T-26-86.
- **W-26-2** T-26-55 cites `test_no_phase_twenty_six_document_invokes_an_unbound_interpreter_outside_the_pinned_exemptions`, which never existed; the real gate is `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387) with negative control `test_the_phase_twenty_six_sweep_fires_on_an_injected_line` (:413), both passed. Already disclosed as DI-26-05 in 26-VERIFICATION.md; 26-05-SUMMARY's Threat Flags claim that every row names an existing test is therefore inaccurate for this row.
- **W-26-3** T-26-110 names 'the committer-instant leg of the rewritten acceptance test' without a function name (CLAUDE.md register defect). The leg is present: the `git log -1 --format=%ct` measurement at tests/test_demo1a_run_entrypoint.py:537-547, exercised by `test_no_evidence_timestamp_is_read_from_the_run_clock` (:617), which passed.
- **W-26-4** No `accept` row in this phase declares a severity; not-high classification is the auditor's reading of the rationale, not a declared rating.
- **W-26-5** T-26-24's only named check, `test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed` (tests/test_demo1a_run_entrypoint.py:200), SKIPS at HEAD by design: `src/hayes_verify/cli.py` and `src/hayes_verify/orchestration.py` were introduced in the root commit and never changed, so no parent revision exists to plant against. The in-tree control therefore never fires. This auditor ran an in-memory negative control on the same detector: `_git_diff_quiet(<oldest of 8 commits touching tests/test_demo1a_run_entrypoint.py>, ('tests/test_demo1a_run_entrypoint.py',))` returned 1 (fires on a real difference) and returned 0 for both pinned paths. Closed on that auditor-run control; the in-tree test remains unable to fail at HEAD.

## Open threats

- none

## Unregistered flags

none unmapped: SUMMARY `## Threat Flags` sections present in 26-02..05 and 26-09..11 all read None; the other seven SUMMARY files have no such section, so the register itself was audited in full.

## Threat verification register

| Threat ID | Plan | Category | Disposition | Status | Evidence |
|---|---|---|---|---|---|
| T-26-01 | 26-01 | Spoofing | mitigate | closed | named command/automated criterion in plan task (Task 2's `<automated>` check requires either `## Agent analysis (NOT a ruling)` or `## NOT YET RULED` to be pr...) -- re-checked: heading present in 26-DECISION-RUN-ID.md |
| T-26-02 | 26-01 | Repudiation | mitigate | closed | named command/automated criterion in plan task (Task 2's `<automated>` check exits non-zero unless the file contains the literal heading `## Provenance`, so t...) -- re-checked: `## Provenance` present |
| T-26-03 | 26-01 | Tampering | mitigate | closed | named command/automated criterion in plan task (Task 2's `<automated>` check reads the file's raw bytes and exits non-zero if any `\r` is present....) -- re-checked: 0 CR bytes |
| T-26-04 | 26-01 | Tampering | mitigate | closed | named command/automated criterion in plan task (wc -l` to 265....) |
| T-26-05 | 26-01 | Elevation of Privilege | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-01-PLAN.md; not high/critical, no developer ruling required |
| T-26-06 | 26-02 | Tampering | mitigate | closed | `test_a_traversal_segment_is_refused_before_any_filesystem_call` (tests/test_demo1a_assessment_package_writer.py:160) |
| T-26-07 | 26-02 | Elevation of Privilege | mitigate | closed | `test_a_junction_escape_to_a_case_variant_sibling_is_refused_as_path_outside_root` (tests/test_demo1a_assessment_package_writer.py:171) |
| T-26-08 | 26-02 | Denial of Service | mitigate | closed | `test_a_junction_cycle_is_refused_as_path_link_cycle` (tests/test_demo1a_assessment_package_writer.py:197); `test_a_two_hop_traversal_of_a_cycle_pair_is_accepted` (tests/test_demo1a_assessment_package_writer.py:412) |
| T-26-09 | 26-02 | Denial of Service | mitigate | closed | `test_a_symlink_cycle_is_refused_as_path_link_cycle` (tests/test_demo1a_assessment_package_writer.py:211) |
| T-26-10 | 26-02 | Tampering | mitigate | closed | `test_the_reparse_link_predicate_sees_a_junction_and_a_symlink` (tests/test_demo1a_assessment_package_writer.py:127) |
| T-26-11 | 26-02 | Denial of Service | mitigate | closed | `test_the_hop_limit_fires_when_lowered_below_a_legitimate_traversal` (tests/test_demo1a_assessment_package_writer.py:448) |
| T-26-12 | 26-02 | Tampering | mitigate | closed | named command/automated criterion in plan task (The `PATH_LINK_UNRESOLVABLE` refusal in `_confined_target`, enforced by `test_a_dangling_self_referential_syml...) -- stale citation; successor passed (W-26-1) |
| T-26-13 | 26-02 | Tampering | mitigate | closed | `test_a_failed_replace_leaves_no_partial_package_and_no_tmp_sibling` (tests/test_demo1a_assessment_package_writer.py:507) |
| T-26-14 | 26-02 | Tampering | mitigate | closed | `test_a_second_seal_of_the_same_relative_path_is_refused_as_package_already_sealed` (tests/test_demo1a_assessment_package_writer.py:703) |
| T-26-15 | 26-02 | Tampering | mitigate | closed | `test_the_written_bytes_carry_no_carriage_return_and_end_with_one_lf` (tests/test_demo1a_assessment_package_writer.py:484) |
| T-26-16 | 26-02 | Information Disclosure | mitigate | closed | `test_a_schema_invalid_package_is_refused_before_the_filesystem_is_touched` (tests/test_demo1a_assessment_package_writer.py:494) |
| T-26-17 | 26-02 | Tampering | mitigate | closed | `test_the_refusal_code_cardinality_pin_rejects_a_short_and_a_long_tuple` (tests/test_demo1a_assessment_package_writer.py:719); `test_the_writer_module_carries_no_bare_assert` (tests/test_demo1a_assessment_package_writer.py:743) |
| T-26-18 | 26-02 | Tampering | mitigate | closed | `test_the_seal_writes_canonical_bytes_and_returns_their_digest` (tests/test_demo1a_assessment_package_writer.py:474) |
| T-26-19 | 26-02 | Tampering | mitigate | closed | named command/automated criterion in plan task (Task 2's acceptance criterion `git diff --quiet -- pyproject.toml` exits 0; a PreToolUse hook additionally den...) -- re-checked: 0/51 phase commits touch pyproject.toml |
| T-26-20 | 26-02 | Tampering | mitigate | closed | named command/automated criterion in plan task (wc -l == 265` in their acceptance criteria....) |
| T-26-21 | 26-02 | Tampering | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-02-PLAN.md; not high/critical, no developer ruling required |
| T-26-22 | 26-02 | Spoofing | mitigate | closed | named command/automated criterion in plan task (Every command in this plan invokes `./.venv/Scripts/python.exe` explicitly (T-1-28); the repository's PreToolU...) |
| T-26-23 | 26-03 | Tampering | mitigate | closed | `test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged` (tests/test_demo1a_run_entrypoint.py:195) |
| T-26-24 | 26-03 | Repudiation | mitigate | closed | `test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed` (tests/test_demo1a_run_entrypoint.py:202) -- in-tree control skips at HEAD; closed on auditor in-memory control (W-26-5) |
| T-26-25 | 26-03 | Tampering | mitigate | closed | named command/automated criterion in plan task (Task 2's acceptance criterion `git diff --quiet -- pyproject.toml` exits 0; a PreToolUse hook additionally den...) |
| T-26-26 | 26-03 | Denial of Service | mitigate | closed | `test_a_profile_consumption_refusal_seals_a_package_instead_of_raising` (tests/test_demo1a_run_entrypoint.py:318); `test_a_target_resolution_refusal_seals_a_package_instead_of_raising` (tests/test_demo1a_run_entrypoint.py:293) |
| T-26-27 | 26-03 | Tampering | mitigate | closed | `test_the_composition_never_catches_a_bare_exception` (tests/test_demo1a_run_entrypoint.py:353) |
| T-26-28 | 26-03 | Information Disclosure | mitigate | closed | `test_the_stdout_json_and_the_sealed_file_are_byte_identical` (tests/test_demo1a_run_entrypoint.py:241) |
| T-26-29 | 26-03 | Tampering | mitigate | closed | `test_the_stdout_json_and_the_sealed_file_are_byte_identical` (tests/test_demo1a_run_entrypoint.py:241) |
| T-26-30 | 26-03 | Tampering | mitigate | closed | `test_a_fixture_run_seals_a_schema_valid_package` (tests/test_demo1a_run_entrypoint.py:233) |
| T-26-31 | 26-03 | Spoofing | mitigate | closed | `test_the_run_id_derivation_cites_a_recorded_developer_ruling` (tests/test_demo1a_run_entrypoint.py:418) |
| T-26-32 | 26-03 | Tampering | mitigate | closed | `test_the_stdout_json_and_the_sealed_file_are_byte_identical` (tests/test_demo1a_run_entrypoint.py:241) |
| T-26-33 | 26-03 | Elevation of Privilege | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-03-PLAN.md; not high/critical, no developer ruling required |
| T-26-34 | 26-03 | Tampering | mitigate | closed | named command/automated criterion in plan task (wc -l == 265`....) |
| T-26-35 | 26-03 | Spoofing | mitigate | closed | named command/automated criterion in plan task (Every command uses `./.venv/Scripts/python.exe`; the module-execution test uses `sys.executable`, which under ...) |
| T-26-36 | 26-04 | Repudiation | mitigate | closed | `test_the_allowlist_is_non_vacuous_under_two_distinct_injected_instants` (tests/test_demo1a_run_entrypoint.py:512); `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist` (tests/test_demo1a_run_entrypoint.py:560) |
| T-26-37 | 26-04 | Tampering | mitigate | closed | `test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers` (tests/test_demo1a_run_entrypoint.py:501) |
| T-26-38 | 26-04 | Tampering | mitigate | closed | `test_stripping_raises_when_an_allowlisted_pointer_does_not_resolve` (tests/test_demo1a_run_entrypoint.py:706) |
| T-26-39 | 26-04 | Tampering | mitigate | closed | `test_the_determinism_check_fires_against_an_unsorted_emission` (tests/test_demo1a_run_entrypoint.py:687) |
| T-26-40 | 26-04 | Spoofing | mitigate | closed | `test_replay_re_executes_rather_than_re_reading_the_stored_results` (tests/test_demo1a_run_entrypoint.py:737) |
| T-26-41 | 26-04 | Tampering | mitigate | closed | `test_replay_of_a_sealed_package_reproduces_it_under_the_byte_rule` (tests/test_demo1a_run_entrypoint.py:718) |
| T-26-42 | 26-04 | Tampering | mitigate | closed | `test_the_determinism_check_fires_against_an_unsorted_emission` (tests/test_demo1a_run_entrypoint.py:687) |
| T-26-43 | 26-04 | Denial of Service | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-04-PLAN.md; not high/critical, no developer ruling required |
| T-26-44 | 26-04 | Repudiation | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-04-PLAN.md; not high/critical, no developer ruling required |
| T-26-45 | 26-04 | Tampering | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-04-PLAN.md; not high/critical, no developer ruling required |
| T-26-46 | 26-04 | Information Disclosure | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-04-PLAN.md; not high/critical, no developer ruling required |
| T-26-47 | 26-05 | Information Disclosure | mitigate | closed | `test_the_credential_sweep_covers_every_phase_twenty_six_fixture_directory` (tests/test_demo1a_phase26_governance.py:637); `test_the_fixture_coverage_check_would_miss_a_gitignored_directory` (tests/test_demo1a_phase24_governance.py:444) |
| T-26-48 | 26-05 | Information Disclosure | mitigate | closed | `test_the_ignored_run_root_is_off_the_sweep_surface` (tests/test_demo1a_phase26_governance.py:706) |
| T-26-49 | 26-05 | Tampering | mitigate | closed | `test_the_golden_package_root_holds_exactly_the_pinned_fixture_files` (tests/test_demo1a_golden_package_sweep_coverage.py:119) |
| T-26-50 | 26-05 | Spoofing | mitigate | closed | `test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` (tests/test_demo1a_golden_package_sweep_coverage.py:490) |
| T-26-51 | 26-05 | Spoofing | mitigate | closed | `test_the_golden_fixture_package_is_schema_valid` (tests/test_demo1a_golden_package_sweep_coverage.py:161) |
| T-26-52 | 26-05 | Tampering | mitigate | closed | named command/automated criterion in plan task (Task 1 appends one `.gitattributes` `-text` pin per golden and its acceptance criterion asserts each golden's ...) |
| T-26-53 | 26-05 | Elevation of Privilege | mitigate | closed | `test_the_evaluators_do_not_import_the_collectors_or_any_provider` (tests/test_demo1a_control_evaluators.py:150) |
| T-26-54 | 26-05 | Tampering | mitigate | closed | named command/automated criterion in plan task (Task 1's action forbids `* text=auto` explicitly (T-1-11) and its acceptance criterion counts exactly 3 new pi...) |
| T-26-55 | 26-05 | Repudiation | mitigate | closed | named command/automated criterion in plan task (`test_no_phase_twenty_six_document_invokes_an_unbound_interpreter_outside_the_pinned_exemptions` (Task 3) asse...) -- miscited (DI-26-05); successor gate + negative control passed (W-26-2) |
| T-26-56 | 26-05 | Spoofing | mitigate | closed | `test_the_five_plan_files_carry_zero_exemptions` (tests/test_demo1a_phase26_governance.py:469); `test_the_phase_twenty_six_sweep_fires_on_an_injected_line` (tests/test_demo1a_phase26_governance.py:413) |
| T-26-57 | 26-05 | Tampering | mitigate | closed | `test_the_four_source_documents_are_byte_unchanged_across_this_phase` (tests/test_demo1a_phase26_governance.py:536) |
| T-26-58 | 26-05 | Tampering | mitigate | closed | `test_no_phase_twenty_six_document_carries_a_raw_byte_offence` (tests/test_demo1a_phase26_governance.py:502) |
| T-26-59 | 26-05 | Tampering | mitigate | closed | named command/automated criterion in plan task (wc -l == 265` and Task 1 pins `git show --name-status HEAD`....) |
| T-26-60 | 26-05 | Denial of Service | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-05-PLAN.md; not high/critical, no developer ruling required |
| T-26-61 | 26-05 | Information Disclosure | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-05-PLAN.md; not high/critical, no developer ruling required |
| T-26-62 | 26-06 | Tampering | mitigate | closed | `test_no_phase_twenty_six_document_carries_a_raw_byte_offence` (tests/test_demo1a_phase26_governance.py:502); `test_the_raw_byte_sweep_fires_on_a_carriage_return_appended_to_the_ledger` (tests/test_demo1a_phase26_governance.py:804); `test_the_raw_byte_sweep_reads_the_append_only_ledger` (tests/test_demo1a_phase26_governance.py:819) |
| T-26-63 | 26-06 | Tampering | mitigate | closed | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387); `test_the_ledger_suffix_is_swept_for_unbound_commands` (tests/test_demo1a_phase26_governance.py:824) |
| T-26-64 | 26-06 | Tampering | mitigate | closed | `test_the_ledger_reviewed_prefix_is_byte_pinned` (tests/test_demo1a_phase26_governance.py:845) |
| T-26-65 | 26-06 | Repudiation | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-06-PLAN.md; not high/critical, no developer ruling required |
| T-26-66 | 26-06 | Tampering | mitigate | closed | `test_the_d26_05_ruling_record_is_byte_unchanged_since_it_was_recorded` (tests/test_demo1a_phase26_governance.py:867) |
| T-26-67 | 26-06 | Tampering | mitigate | closed | `test_gitattributes_is_lf_and_extends_the_pre_phase_blob` (tests/test_demo1a_phase26_governance.py:885) |
| T-26-68 | 26-06 | Tampering | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-06-PLAN.md; not high/critical, no developer ruling required |
| T-26-69 | 26-06 | Repudiation | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-06-PLAN.md; not high/critical, no developer ruling required |
| T-26-70 | 26-06 | Spoofing | mitigate | closed | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387) |
| T-26-71 | 26-07 | Elevation of Privilege | mitigate | closed | `test_a_planted_hard_link_at_the_old_temporary_name_is_never_written_through` (tests/test_demo1a_assessment_package_writer.py:530) |
| T-26-72 | 26-07 | Elevation of Privilege | mitigate | closed | `test_a_planted_file_symlink_at_the_old_temporary_name_is_never_written_through` (tests/test_demo1a_assessment_package_writer.py:563) |
| T-26-73 | 26-07 | Tampering | mitigate | closed | `test_a_package_sealed_concurrently_after_the_existence_check_is_never_overwritten` (tests/test_demo1a_assessment_package_writer.py:593) |
| T-26-74 | 26-07 | Tampering | mitigate | closed | `test_the_temporary_file_is_fsynced_before_it_is_published` (tests/test_demo1a_assessment_package_writer.py:626) |
| T-26-75 | 26-07 | Denial of Service | mitigate | closed | `test_a_failed_replace_leaves_no_partial_package_and_no_tmp_sibling` (tests/test_demo1a_assessment_package_writer.py:507); `test_an_intermediate_segment_that_is_a_regular_file_is_refused_as_package_write_failed` (tests/test_demo1a_assessment_package_writer.py:652) |
| T-26-76 | 26-07 | Repudiation | mitigate | closed | `test_a_cleanup_failure_after_publishing_is_reported_as_residue_not_refusal` (tests/test_demo1a_assessment_package_writer.py:667) |
| T-26-77 | 26-07 | Tampering | mitigate | closed | `test_the_refusal_code_cardinality_pin_rejects_a_short_and_a_long_tuple` (tests/test_demo1a_assessment_package_writer.py:719); `test_the_seal_refusal_vocabulary_is_exactly_eight_codes` (tests/test_demo1a_assessment_package_writer.py:695); `test_the_writer_module_carries_no_bare_assert` (tests/test_demo1a_assessment_package_writer.py:743) |
| T-26-78 | 26-07 | Tampering | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-07-PLAN.md; not high/critical, no developer ruling required |
| T-26-79 | 26-07 | Spoofing | mitigate | closed | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387) |
| T-26-80 | 26-08 | Denial of Service | mitigate | closed | `test_a_junction_cycle_is_refused_as_path_link_cycle` (tests/test_demo1a_assessment_package_writer.py:197) |
| T-26-81 | 26-08 | Denial of Service | mitigate | closed | `test_a_self_referential_symlink_is_refused_as_path_link_cycle` (tests/test_demo1a_assessment_package_writer.py:225); `test_a_symlink_cycle_is_refused_as_path_link_cycle` (tests/test_demo1a_assessment_package_writer.py:211) |
| T-26-82 | 26-08 | Repudiation | mitigate | closed | `test_a_forty_hop_traversal_of_a_link_pair_is_refused_as_path_link_hop_limit` (tests/test_demo1a_assessment_package_writer.py:277); `test_a_three_hop_traversal_of_a_link_pair_is_accepted` (tests/test_demo1a_assessment_package_writer.py:261) |
| T-26-83 | 26-08 | Denial of Service | mitigate | closed | `test_the_hop_limit_counts_each_link_followed_not_each_segment` (tests/test_demo1a_assessment_package_writer.py:296) |
| T-26-84 | 26-08 | Tampering | mitigate | closed | `test_a_dangling_symlink_to_a_missing_target_is_refused_as_path_link_unresolvable` (tests/test_demo1a_assessment_package_writer.py:242) |
| T-26-85 | 26-08 | Elevation of Privilege | mitigate | closed | `test_a_case_variant_root_confines_a_junction_to_the_on_disk_root` (tests/test_demo1a_assessment_package_writer.py:339); `test_the_case_variant_leg_fails_against_a_case_sensitive_containment_check` (tests/test_demo1a_assessment_package_writer.py:377) |
| T-26-86 | 26-08 | Repudiation | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-08-PLAN.md; not high/critical, no developer ruling required |
| T-26-87 | 26-08 | Spoofing | mitigate | closed | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387) |
| T-26-88 | 26-09 | Spoofing | mitigate | closed | `test_a_disagreeing_profile_or_target_seam_cannot_be_supplied` (tests/test_demo1a_run_entrypoint.py:848); `test_the_collectors_receive_seams_built_from_the_gated_documents` (tests/test_demo1a_run_entrypoint.py:908); `test_the_entry_point_accepts_no_caller_supplied_profile_target_or_applicability_seam` (tests/test_demo1a_run_entrypoint.py:823) |
| T-26-89 | 26-09 | Spoofing | mitigate | closed | `test_a_disagreeing_profile_or_target_seam_cannot_be_supplied` (tests/test_demo1a_run_entrypoint.py:848); `test_the_collectors_receive_seams_built_from_the_gated_documents` (tests/test_demo1a_run_entrypoint.py:908) |
| T-26-90 | 26-09 | Tampering | mitigate | closed | `test_the_evaluators_receive_applicability_derived_from_the_gated_profile_pin` (tests/test_demo1a_run_entrypoint.py:944) |
| T-26-91 | 26-09 | Spoofing | mitigate | closed | `test_replay_accepts_no_caller_supplied_profile_target_or_applicability_seam` (tests/test_demo1a_run_entrypoint.py:833) |
| T-26-92 | 26-09 | Elevation of Privilege | mitigate | closed | `test_the_authority_anchor_is_pinned_to_this_repository` (tests/test_demo1a_run_entrypoint.py:972) |
| T-26-93 | 26-09 | Spoofing | mitigate | closed | `test_a_repository_seam_bound_to_another_commit_refuses_the_acquisition` (tests/test_demo1a_evidence_acquisition.py:1068); `test_demo1a_evidence_acquisition` (tests/test_demo1a_evidence_acquisition.py) |
| T-26-94 | 26-09 | Tampering | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-09-PLAN.md; not high/critical, no developer ruling required |
| T-26-95 | 26-09 | Tampering | mitigate | closed | `test_demo1a_profile_boundaries` (tests/test_demo1a_profile_boundaries.py); `test_no_demo1a_module_consumes_a_profile_except_through_the_phase_23_gate` (tests/test_demo1a_profile_boundaries.py:996) |
| T-26-96 | 26-09 | Tampering | mitigate | closed | `test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged` (tests/test_demo1a_run_entrypoint.py:195) |
| T-26-97 | 26-09 | Spoofing | mitigate | closed | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387) |
| T-26-98 | 26-10 | Tampering | mitigate | closed | `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file` (tests/test_demo1a_run_entrypoint.py:1087) |
| T-26-99 | 26-10 | Spoofing | mitigate | closed | `test_a_stage_refusal_followed_by_a_seal_refusal_keeps_the_stage_exit_code_and_prints_nothing` (tests/test_demo1a_run_entrypoint.py:1143) |
| T-26-100 | 26-10 | Repudiation | mitigate | closed | `test_a_stage_refusal_followed_by_a_seal_refusal_keeps_the_stage_exit_code_and_prints_nothing` (tests/test_demo1a_run_entrypoint.py:1143) |
| T-26-101 | 26-10 | Tampering | mitigate | closed | `test_a_result_count_mismatch_refuses_the_run` (tests/test_demo1a_run_entrypoint.py:1254); `test_an_evaluation_input_problem_refuses_the_run_instead_of_sealing_a_short_result_set` (tests/test_demo1a_run_entrypoint.py:1242) |
| T-26-102 | 26-10 | Denial of Service | mitigate | closed | `test_a_malformed_run_clock_is_refused_with_its_own_exit_code` (tests/test_demo1a_run_entrypoint.py:1287) |
| T-26-103 | 26-10 | Denial of Service | mitigate | closed | `test_a_filesystem_write_failure_seals_nothing_and_exits_with_the_seal_code` (tests/test_demo1a_run_entrypoint.py:1307); `test_demo1a_assessment_package_writer` (tests/test_demo1a_assessment_package_writer.py) |
| T-26-104 | 26-10 | Repudiation | mitigate | closed | `test_a_head_resolution_failure_raises_before_anything_is_written` (tests/test_demo1a_run_entrypoint.py:1326) |
| T-26-105 | 26-10 | Tampering | mitigate | closed | `test_the_named_exit_codes_are_distinct_and_pinned` (tests/test_demo1a_run_entrypoint.py:382) |
| T-26-106 | 26-10 | Tampering | mitigate | closed | `test_the_composition_never_catches_a_bare_exception` (tests/test_demo1a_run_entrypoint.py:353) |
| T-26-107 | 26-10 | Spoofing | mitigate | closed | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387) |
| T-26-108 | 26-11 | Tampering | mitigate | closed | `test_no_evidence_timestamp_is_read_from_the_run_clock` (tests/test_demo1a_run_entrypoint.py:617); `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist` (tests/test_demo1a_run_entrypoint.py:560) |
| T-26-109 | 26-11 | Tampering | mitigate | closed | `test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers` (tests/test_demo1a_run_entrypoint.py:501) |
| T-26-110 | 26-11 | Spoofing | mitigate | closed | named command/automated criterion in plan task (The committer-instant leg of the rewritten acceptance test, created in Task 1. It compares each record against...) -- unnamed test; located and passed (W-26-3) |
| T-26-111 | 26-11 | Spoofing | mitigate | closed | `test_an_unresolvable_evidence_instant_never_yields_a_plausible_timestamp` (tests/test_demo1a_run_entrypoint.py:643) |
| T-26-112 | 26-11 | Tampering | mitigate | closed | `test_demo1a_git_reader` (tests/test_demo1a_git_reader.py); `test_read_commit_reports_the_committer_epoch` (tests/test_demo1a_git_reader.py:313) |
| T-26-113 | 26-11 | Elevation of Privilege | mitigate | closed | `test_the_allowlist_is_exactly_the_four_declared_verbs` (tests/test_demo1a_git_reader.py:142) |
| T-26-114 | 26-11 | Tampering | mitigate | closed | `test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed` (tests/test_demo1a_run_entrypoint.py:661) |
| T-26-115 | 26-11 | Repudiation | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-11-PLAN.md; not high/critical, no developer ruling required |
| T-26-116 | 26-11 | Spoofing | mitigate | closed | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387) |
| T-26-117 | 26-12 | Tampering | mitigate | closed | `test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` (tests/test_demo1a_golden_package_sweep_coverage.py:490); `test_the_golden_reproduction_ignores_exactly_four_pointers` (tests/test_demo1a_golden_package_sweep_coverage.py:555) |
| T-26-118 | 26-12 | Tampering | mitigate | closed | `test_the_phase_twenty_six_fixture_rebuild_is_deterministic_under_the_pinned_commit_clock` (tests/test_demo1a_golden_package_sweep_coverage.py:523) |
| T-26-119 | 26-12 | Tampering | mitigate | closed | `test_the_pinned_commit_clock_is_scoped_to_its_context` (tests/test_demo1a_golden_package_sweep_coverage.py:541) |
| T-26-120 | 26-12 | Spoofing | mitigate | closed | `test_every_real_package_discloses_the_seal_directory_swap_residual` (tests/test_demo1a_golden_package_sweep_coverage.py:580); `test_the_base_limitations_disclose_the_seal_directory_swap_residual` (tests/test_demo1a_golden_package_sweep_coverage.py:572); `test_the_golden_only_limitation_tuple_holds_exactly_one_entry` (tests/test_demo1a_golden_package_sweep_coverage.py:565) |
| T-26-121 | 26-12 | Spoofing | mitigate | closed | `test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` (tests/test_demo1a_golden_package_sweep_coverage.py:490) |
| T-26-122 | 26-12 | Tampering | mitigate | closed | `test_every_phase_twenty_six_golden_is_lf_and_ends_with_one_newline` (tests/test_demo1a_golden_package_sweep_coverage.py:595); `test_gitattributes_is_lf_and_extends_the_pre_phase_blob` (tests/test_demo1a_phase26_governance.py:885) |
| T-26-123 | 26-12 | Information Disclosure | mitigate | closed | `test_aa4_suite_credential_sweep` (tests/test_aa4_suite_credential_sweep.py); `test_no_real_credential_or_key_material_in_the_repository` (tests/test_aa4_suite_credential_sweep.py:351); `test_the_credential_sweep_covers_every_phase_twenty_six_fixture_directory` (tests/test_demo1a_phase26_governance.py:637) |
| T-26-124 | 26-12 | Repudiation | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-12-PLAN.md; not high/critical, no developer ruling required |
| T-26-125 | 26-12 | Spoofing | mitigate | closed | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387) |
| T-26-126 | 26-13 | Information Disclosure | mitigate | closed | `test_a_run_root_outside_the_run_output_root_is_refused` (tests/test_demo1a_run_entrypoint.py:1427); `test_the_run_root_check_refuses_a_tracked_repository_path_without_io` (tests/test_demo1a_run_entrypoint.py:1451) |
| T-26-127 | 26-13 | Elevation of Privilege | mitigate | closed | `test_a_link_under_the_run_output_root_that_escapes_it_is_refused` (tests/test_demo1a_run_entrypoint.py:1497) |
| T-26-128 | 26-13 | Tampering | mitigate | closed | `test_a_run_without_a_run_root_seals_under_the_run_output_root_by_run_id` (tests/test_demo1a_run_entrypoint.py:1377); `test_main_without_a_run_root_seals_under_the_run_output_root` (tests/test_demo1a_run_entrypoint.py:1396); `test_the_run_output_root_is_the_gitignored_run_root` (tests/test_demo1a_phase26_governance.py:725) |
| T-26-129 | 26-13 | Tampering | mitigate | closed | `test_a_package_sealed_concurrently_after_the_existence_check_is_never_overwritten` (tests/test_demo1a_assessment_package_writer.py:593); `test_two_same_second_default_runs_collide_and_the_second_is_refused` (tests/test_demo1a_run_entrypoint.py:1545) |
| T-26-130 | 26-13 | Denial of Service | mitigate | closed | `test_a_run_root_inside_the_run_output_root_is_accepted` (tests/test_demo1a_run_entrypoint.py:1526) |
| T-26-131 | 26-13 | Repudiation | mitigate | closed | `test_a_stage_refused_run_outside_the_run_output_root_keeps_the_stage_exit_code` (tests/test_demo1a_run_entrypoint.py:1465) |
| T-26-132 | 26-13 | Tampering | mitigate | closed | `test_aa4_run_record_sink` (tests/test_aa4_run_record_sink.py); `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file` (tests/test_demo1a_run_entrypoint.py:1087) |
| T-26-133 | 26-13 | Tampering | mitigate | closed | `test_the_run_output_root_is_the_gitignored_run_root` (tests/test_demo1a_phase26_governance.py:725) |
| T-26-134 | 26-13 | Tampering | mitigate | closed | `test_the_named_exit_codes_are_distinct_and_pinned` (tests/test_demo1a_run_entrypoint.py:382); `test_the_seal_refusal_vocabulary_is_exactly_eight_codes` (tests/test_demo1a_assessment_package_writer.py:695) |
| T-26-135 | 26-13 | Tampering | mitigate | closed | `test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` (tests/test_demo1a_golden_package_sweep_coverage.py:490); `test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged` (tests/test_demo1a_run_entrypoint.py:195); `test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers` (tests/test_demo1a_run_entrypoint.py:501) |
| T-26-136 | 26-13 | Tampering | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-13-PLAN.md; not high/critical, no developer ruling required |
| T-26-137 | 26-13 | Information Disclosure | mitigate | closed | `test_the_ignored_run_root_is_off_the_sweep_surface` (tests/test_demo1a_phase26_governance.py:706); `test_the_run_output_root_is_the_gitignored_run_root` (tests/test_demo1a_phase26_governance.py:725) |
| T-26-138 | 26-13 | Spoofing | mitigate | closed | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387) |
| T-26-139 | 26-14 | Elevation of Privilege | mitigate | closed | `test_a_linked_run_output_root_is_refused` (tests/test_demo1a_run_entrypoint.py:1623) |
| T-26-140 | 26-14 | Elevation of Privilege | mitigate | closed | `test_a_run_output_root_under_a_linked_ancestor_is_refused` (tests/test_demo1a_run_entrypoint.py:1648) |
| T-26-141 | 26-14 | Repudiation | mitigate | closed | `test_a_stage_refused_run_under_a_linked_run_output_root_keeps_the_stage_exit_code` (tests/test_demo1a_run_entrypoint.py:1672) |
| T-26-142 | 26-14 | Spoofing | mitigate | closed | `test_main_under_a_linked_run_output_root_refuses_and_prints_nothing` (tests/test_demo1a_run_entrypoint.py:1709) |
| T-26-143 | 26-14 | Elevation of Privilege | mitigate | closed | `test_replay_under_a_linked_run_output_root_is_refused` (tests/test_demo1a_run_entrypoint.py:1743) |
| T-26-144 | 26-14 | Denial of Service | mitigate | closed | `test_a_plain_run_output_root_still_seals` (tests/test_demo1a_run_entrypoint.py:1797); `test_the_output_root_link_check_refuses_without_writing` (tests/test_demo1a_run_entrypoint.py:1775) |
| T-26-145 | 26-14 | Tampering | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-14-PLAN.md; not high/critical, no developer ruling required -- residual after R26-05 gap-close (26-CLOSE-RULINGS.md) |
| T-26-146 | 26-14 | Denial of Service | accept | closed (accepted) | accept, severity undeclared; rationale present in 26-14-PLAN.md; not high/critical, no developer ruling required |
| T-26-147 | 26-14 | Tampering | mitigate | closed | `test_aa4_run_record_sink` (tests/test_aa4_run_record_sink.py); `test_sink_refuses_paths_outside_its_root` (tests/test_aa4_run_record_sink.py:96) |
| T-26-148 | 26-14 | Tampering | mitigate | closed | `test_the_named_exit_codes_are_distinct_and_pinned` (tests/test_demo1a_run_entrypoint.py:382); `test_the_seal_refusal_vocabulary_is_exactly_eight_codes` (tests/test_demo1a_assessment_package_writer.py:695) |
| T-26-149 | 26-14 | Tampering | mitigate | closed | `test_demo1a_golden_package_sweep_coverage` (tests/test_demo1a_golden_package_sweep_coverage.py); `test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` (tests/test_demo1a_golden_package_sweep_coverage.py:490); `test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers` (tests/test_demo1a_run_entrypoint.py:501) |
| T-26-150 | 26-14 | Spoofing | mitigate | closed | `test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions` (tests/test_demo1a_phase26_governance.py:387) |
