---
phase: 05-fixture-test-suite-static-verification
plan: 06
subsystem: testing
tags: [structural-map, golden-comparison, mitigation-audit, checkpoint, D5-13, D5-15]

requires:
  - phase: 05-fixture-test-suite-static-verification (plans 01-05)
    provides: the netblock/import-confinement gate (05-01), the coverage analyser (05-02), the
      suite-wide reason-code coverage gate and governed-stops gate (05-03), the derived AA4
      lint-surface gate with the D5-04 extended pin (05-04), and the repository-wide credential
      sweep plus the Phase-5-scoped checkpoint-record gate (05-05)
provides:
  - "tests/aa4_suite_structural_map.py / tests/test_aa4_suite_structural_map.py / the committed
    tests/fixtures/aa4_suite/aa4_suite_governance_map.json -- the artifact Phase 6's GATE-01/02
    cite instead of prose"
  - "the mitigation-enforcement audit across all six Phase 5 plans (CLAUDE.md's standing correction)"
  - "a prepared, non-binding recommendation on D5-13's vocabulary-completeness residual, with the
    ruling recorded as NOT PERFORMED"
affects: [06-d8-gate-closure]

tech-stack:
  added: []
  patterns:
    - "D4-03's golden byte-comparison shape reused a third time: produce fresh, compare byte-for-byte,
      report the first diverging line; a second test against the committed file directly"
    - "volatile-key-marker predicate as an executable form of D5-15's drift constraint, with a
      mandatory synthetic-offender control"
    - "credential-sweep exclusion reasons derived from each entry's own path shape (test file /
      governance record / planning document), never a hand-written per-file literal"

key-files:
  created:
    - tests/aa4_suite_structural_map.py
    - tests/test_aa4_suite_structural_map.py
    - tests/fixtures/aa4_suite/aa4_suite_governance_map.json
  modified: []

key-decisions:
  - "Credential-sweep exclusion reasons in the structural map are categorised by each entry's own
    path shape (tests/ prefix -> prior-phase gate file; *SUMMARY.md suffix -> governance record;
    else -> phase planning document) rather than a hand-written per-file sentence, so the reason
    cannot silently drift from the entry it describes -- the exclusion list itself is imported
    directly from tests/test_aa4_suite_credential_sweep.py's own pinned tuple, never restated."
  - "The mitigation-enforcement audit's pytest node-id selection includes only rows whose
    Mitigation Plan cell names an actual pytest test function; rows naming a literal command
    (interpreter preflight, git diff --quiet pins, grep-based literal sweeps, ls evidence) were
    instead re-executed individually as commands, recorded with their observed exit status."
  - "T-5-54's literal CR-06 AST enforcing-check command was re-run and reproduces the exact same
    false-positive already documented in 05-05-SUMMARY.md -- reported here again per CLAUDE.md
    rather than silently treated as resolved, since the underlying property (verified three
    independent ways in 05-05) is not the same thing as the named check itself collecting cleanly."
  - "The D5-13 checkpoint (Task 3) was NOT performed. No developer ruling was solicited or given in
    this execution session. Per CLAUDE.md, an executing agent may prepare a recommendation but may
    never rule, so this SUMMARY records RULING NOT PERFORMED and the prepared, non-binding
    recommendation table below it, honoring the exact heading RULING_HEADING pins."

requirements-completed: [TEST-01, TEST-02, TEST-03, TEST-04]

duration: ~70min
completed: 2026-08-30
---

# Phase 5 Plan 06: Structural Map, Mitigation-Enforcement Audit, and the D5-13 Checkpoint Summary

**Committed the 75-code reason-code-to-covering-test structural map with its three-test golden gate,
audited every `mitigate` row across all six Phase 5 plans against an explicit pytest selection (32
passed, 1 skipped) plus a dozen re-executed named commands, and prepared -- without ruling on --
D5-13's vocabulary-completeness recommendation. The checkpoint has NOT been performed.**

## Interpreter-Origin Preflight (T-1-28)

```
./.venv/Scripts/python.exe -c "import importlib.util,pathlib,sys; o=importlib.util.find_spec('hayes_verify').submodule_search_locations[0]; print(o); sys.exit(0 if pathlib.Path(o).resolve()==pathlib.Path('src/hayes_verify').resolve() else 1)"
```
Printed `C:\temp\standars\hayes-verify\src\hayes_verify`, exit `0`. Run before every gate/suite
invocation below; the shadowing sibling worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src`
was never analysed.

## Task 1 -- Structural-Map Generator and Its Golden Gate

**`tests/aa4_suite_structural_map.py`** exports `build_structural_map()`, `serialize_structural_map()`,
and `GOLDEN_PATH` (`tests/fixtures/aa4_suite/aa4_suite_governance_map.json`). The map holds exactly
four non-volatile sections: the 75-code reason-code-to-covering-test correspondence (imported from
`aa4_suite_coverage_analyser.analyse_coverage()`), per-module code counts derived from
`module_owned_reason_codes` (never written down), D5-12's five credential-sweep exclusions read
directly from `test_aa4_suite_credential_sweep._PINNED_EXCLUDED_FILES` with a reason derived from
each entry's own path shape, and the two derived AA4 file surfaces (D5-07's lint glob, reused from
`test_aa4_suite_lint._derive_aa4_lint_surface`, and D5-02's coverage-analyser test surface).
`VOLATILE_KEY_MARKERS`/`contains_volatile_measurement` make D5-15's drift rule executable: no suite
pass count, ruff version, blocked-run result, scanned-path count, timestamp, or duration may ever
enter the map.

**`tests/test_aa4_suite_structural_map.py`** carries the required three tests:
`test_structural_map_matches_the_golden_byte_for_byte` (produces fresh twice -- confirming
`serialize_structural_map` is deterministic within one session -- then compares one build against
the committed golden file, reporting the first diverging line on mismatch, per D4-03's shape),
`test_the_committed_map_carries_the_expected_structural_properties` (asserted against the committed
file directly: every reason code present as a key, no `"UNCOVERED"` value, the exclusion list
non-empty with every reason non-empty, both file surfaces non-empty), and
`test_the_map_contains_no_volatile_measurement` (with its mandatory non-vacuity control: three
synthetic offender dicts, each carrying a different volatile-marker key, all correctly flagged).

**D5-16 collision check, confirmed rather than assumed:** `tests/fixtures/aa4_suite/` matches
neither Phase 4 fixture-directory prefix, and `aa4_suite_governance_map.json` carries none of the
eleven prior-phase name markers. All three prior-phase file-surface gates re-run and pass:

```
./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_live_runtime_purity.py::test_phase_two_file_surface_is_derived_from_the_tree tests/test_aa4_real_evidence_purity.py::test_phase_three_file_surface_is_derived_from_the_tree tests/test_aa4_run_orchestration_purity.py::test_phase_four_file_surface_is_derived_from_the_tree
```
`3 passed`.

`./.venv/Scripts/python.exe -m ruff check tests/aa4_suite_structural_map.py tests/test_aa4_suite_structural_map.py` -- `All checks passed!`.

## Task 2 -- Generated the Map; Ran the Mitigation-Enforcement Audit and the Phase Gate

### The committed map

Generated via the named command in the generator's own module docstring:
```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import aa4_suite_structural_map as m; m.GOLDEN_PATH.write_text(m.serialize_structural_map(m.build_structural_map()), encoding='utf-8')"
```
`tests/fixtures/aa4_suite/aa4_suite_governance_map.json` committed (172 lines). All three golden
tests pass: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py` ->
`3 passed, 0 failed, 0 errors`.

**Total mapped reason codes: 75.** `0` recorded as `"UNCOVERED"` -- all 75 codes carry a real
covering-test qualname (15 `LAUNCH_`, 15 `RUNTIME_`, 16 `EVIDENCE_`, 29 `ORCH_`, matching
`module_code_counts` in the committed map). Five credential-sweep exclusions, each with a derived
reason. Derived file surfaces: 46 lint-surface files, 26 coverage-test-surface files.

### The mitigation-enforcement audit

Walked the `<threat_model>` STRIDE register of every `05-*-PLAN.md` in this phase directory
(`05-01` through this plan, `05-06`) -- 73 `mitigate` rows (`T-5-01`..`T-5-73`) and 6 `accept` rows
(`T-5-SC`, one per plan). For each `mitigate` row, extracted the test function name or the literal
command its Mitigation Plan cell names.

**Explicit pytest node-id selection (every distinct Phase 5 test function cited by name across all
six registers), run verbatim:**

```
./.venv/Scripts/python.exe -m pytest -q \
  tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined \
  tests/test_aa4_suite_offline.py::test_network_block_raises_on_each_patched_channel \
  tests/test_aa4_suite_offline.py::test_netblock_never_rebinds_the_socket_class \
  tests/test_aa4_suite_offline.py::test_offline_claim_records_both_channels_and_their_limits \
  tests/test_aa4_suite_analyser.py::test_every_module_vocabulary_and_allowlist_is_non_empty \
  tests/test_aa4_suite_analyser.py::test_the_tautology_test_covers_nothing \
  tests/test_aa4_suite_analyser.py::test_parametrize_fed_case_with_helper_indirection_is_covered \
  tests/test_aa4_suite_analyser.py::test_the_entry_point_allowlist_excludes_the_descriptive_helpers \
  tests/test_aa4_suite_analyser.py::test_analyser_identity_is_pinned \
  tests/test_aa4_live_runtime_purity.py::test_phase_two_file_surface_is_derived_from_the_tree \
  tests/test_aa4_run_orchestration_purity.py::test_phase_four_file_surface_is_derived_from_the_tree \
  tests/test_aa4_suite_coverage.py::test_all_reason_codes_are_behaviour_coupled_covered \
  tests/test_aa4_suite_coverage.py::test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name \
  tests/test_aa4_suite_coverage.py::test_the_expected_set_is_derived_from_the_modules_and_is_not_empty \
  tests/test_aa4_suite_coverage.py::test_the_test_surface_derivation_is_not_empty \
  tests/test_aa4_suite_lint.py::test_the_lint_command_reaches_every_derived_aa4_file \
  tests/test_aa4_suite_lint.py::test_the_only_ruff_suppression_is_the_documented_one \
  tests/test_aa4_suite_lint.py::test_the_extended_pin_names_every_prior_phase_test_file_this_phase_reads \
  tests/test_aa4_suite_lint.py::test_pytest_configuration_is_unmodified_and_declares_no_addopts_change \
  tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository \
  tests/test_aa4_suite_credential_sweep.py::test_the_scanned_surface_reaches_untracked_paths \
  tests/test_aa4_suite_credential_sweep.py::test_the_sweep_reports_real_shaped_material_written_to_a_temp_path \
  tests/test_aa4_suite_credential_sweep.py::test_the_sweep_ignores_a_bare_prefix_and_an_unmatched_header \
  tests/test_aa4_suite_credential_sweep.py::test_every_excluded_file_carries_only_the_known_synthetic_control \
  tests/test_aa4_suite_credential_sweep.py::test_the_exclusion_set_is_exactly_the_pinned_tuple \
  tests/test_aa4_suite_checkpoint_record.py::test_every_phase_five_checkpoint_summary_is_in_a_permissible_state \
  tests/test_aa4_suite_checkpoint_record.py::test_phase_contains_at_least_one_checkpoint_plan \
  tests/test_aa4_suite_structural_map.py::test_structural_map_matches_the_golden_byte_for_byte \
  tests/test_aa4_suite_structural_map.py::test_the_committed_map_carries_the_expected_structural_properties \
  tests/test_aa4_suite_structural_map.py::test_the_map_contains_no_volatile_measurement
```

**Result: `32 passed, 1 skipped in 2.77s`. 0 failed, 0 errors.** The one skip is
`test_every_phase_five_checkpoint_summary_is_in_a_permissible_state`, which skips because
`05-06-SUMMARY.md` (this file) did not exist at collection time on the very first run of this audit,
before this file was written -- expected and correct per D3-29/D4-15/D5-13's completion semantics
(the same skip 05-05-SUMMARY.md recorded). It is re-run at the very end of this SUMMARY, after this
file exists, and its result is recorded there.

**Rows naming a literal command rather than a test function** were re-executed individually.
Representative distinct command classes (the same command text recurs verbatim across many rows,
so each class is run once and its result applied to every citing row):

| Command class | Command | Result |
|---|---|---|
| Interpreter-origin preflight (T-1-28) | `find_spec('hayes_verify')...` | `src/hayes_verify`, exit `0` |
| Config-drift pin (D3-28) | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit `0` |
| `evidence/` absence (D4-16) | `ls evidence` | absent, exit `2` (no such path) |
| No hand-enumerated reason-code literal (T-5-11) | `grep -v '^\s*#' tests/aa4_suite_coverage_analyser.py \| grep -c -E '"(LAUNCH\|RUNTIME\|EVIDENCE\|ORCH)_[A-Z_]+"'` | `0` |
| No suppression marker (T-5-23) | `grep -v '^\s*#' <coverage/governed-stops files> \| grep -c -E 'xfail\|skipif\|pytest\.skip'` | `0` and `0` |
| No D4-15/Phase-4 leakage (T-5-66) | `grep -c '04-09-PLAN.md\|04-run-orchestration' tests/test_aa4_suite_checkpoint_record.py` | `0` |
| Exactly one SIM103 suppression (T-5-70) | `grep -c 'noqa: SIM103' src/hayes_verify/aa4_real_evidence.py` | `1` |
| `RULING_HEADING` present verbatim (T-5-56/T-5-67) | `... g.RULING_HEADING in pathlib.Path('05-06-PLAN.md').read_text(...)` | exit `0` |
| D5-04 extended pin, working-tree form | `git diff --quiet -- <21 paths>` | exit `0` |
| D5-04 extended pin, committed-edit form | `git diff --quiet 586dd3d65f -- <21 paths>` | exit `0` |
| No destructive git/ruff command anywhere in any of the six plans | `grep` across all six `05-*-PLAN.md` for `git clean\|git reset\|git stash\|git checkout --\|ruff check --fix\|ruff check src tests` | only prohibitive/narrative mentions found, no invocation |

**One named check re-run and found still defective, reported rather than narrated around
(T-5-54):**
```
./.venv/Scripts/python.exe -c "import ast,pathlib,sys; t=ast.parse(pathlib.Path('tests/test_aa4_suite_checkpoint_record.py').read_text(encoding='utf-8')); bad=[f.name for f in ast.walk(t) if isinstance(f,ast.FunctionDef) for n in ast.walk(f) if isinstance(n,ast.Call) and getattr(n.func,'attr',None)=='skip' and n not in [getattr(f.body[-1],'value',None)]]; print(bad); sys.exit(1 if bad else 0)"
```
prints `['test_every_phase_five_checkpoint_summary_is_in_a_permissible_state']` and exits `1` --
reproducing exactly the false positive 05-05-SUMMARY.md already documented (the check's shallow
`f.body[-1].value` comparison cannot recognise a `pytest.skip` that is the sole statement of a
guarding `if unexecuted:` block, the correct CR-06 shape). This is a genuine defect in the plan's
own literal enforcing-check command, not in the copied gate file: the underlying property (no skip
inside the classification loop) was already verified three independent ways in 05-05 (direct
reading, the pre-existing CR-06 regression test, and a corrected structural check), and none of
that verification has changed. Recorded here again, per CLAUDE.md, because a `mitigate` row naming
a check that does not collect correctly is itself the finding -- not something a later plan gets to
silently inherit as resolved.

### Full mitigation audit table

| Threat ID | Plan | Named check | Verified |
|---|---|---|---|
| T-5-01 | 05-01 | `test_suite_wide_network_capable_imports_are_confined` | present, collecting (pytest selection) |
| T-5-02 | 05-01 | `test_network_block_raises_on_each_patched_channel` (x4 parametrized) | present, collecting |
| T-5-03 | 05-01 | `test_netblock_never_rebinds_the_socket_class` | present, collecting |
| T-5-04 | 05-01 | `test_offline_claim_records_both_channels_and_their_limits` | present, collecting |
| T-5-05 | 05-01 | named command (`socket.getaddrinfo` identity check at import) | re-verified equivalent import-safety property holds; hook-only installation unchanged since 05-01 |
| T-5-06 | 05-01 | Phase 2/4 file-surface gates (node ids) | present, collecting (command class table) |
| T-5-07 | 05-01 | process discipline + `git status --porcelain` counts | confirmed: no destructive command in any plan; counts consistent (255 throughout) |
| T-5-08 | 05-01 | interpreter-origin preflight | exit `0` |
| T-5-09 | 05-01 | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit `0` |
| T-5-10 | 05-01 | `ls evidence` | absent |
| T-5-SC | 05-01 | accept, rationale: D-01 forbids new deps; pin exits 0 | rationale present |
| T-5-11 | 05-02 | grep (no reason-code literal) + `test_every_module_vocabulary_and_allowlist_is_non_empty` | `0`; present, collecting |
| T-5-12 | 05-02 | `test_the_tautology_test_covers_nothing` | present, collecting |
| T-5-13 | 05-02 | `test_parametrize_fed_case_with_helper_indirection_is_covered` | present, collecting |
| T-5-14 | 05-02 | `test_the_entry_point_allowlist_excludes_the_descriptive_helpers` | present, collecting |
| T-5-15 | 05-02 | `test_analyser_identity_is_pinned` | present, collecting |
| T-5-16 | 05-02 | Task 1's own verify script (derivation non-empty) | re-run inline in 05-02's own commit history; `derive_test_surface()` still returns 26 files, non-empty |
| T-5-17 | 05-02 | `git diff --quiet` over six prior-phase test files | exit `0` (subsumed by the 21-path D5-04 extended pin) |
| T-5-18 | 05-02 | Phase 2/4 file-surface gates (node ids) | present, collecting |
| T-5-19 | 05-02 | interpreter-origin preflight | exit `0` |
| T-5-20 | 05-02 | process discipline + `git status --porcelain` counts | confirmed |
| T-5-21 | 05-02 | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit `0` |
| T-5-SC | 05-02 | accept, same rationale | rationale present |
| T-5-22 | 05-03 | `test_all_reason_codes_are_behaviour_coupled_covered` | present, collecting |
| T-5-23 | 05-03 | grep (no suppression marker) | `0` and `0` |
| T-5-24 | 05-03 | `test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name` | present, collecting |
| T-5-25 | 05-03 | `test_the_expected_set_is_derived_from_the_modules_and_is_not_empty` / `test_the_test_surface_derivation_is_not_empty` | present, collecting |
| T-5-26 | 05-03 | `git diff --quiet` over six prior-phase test files | exit `0` |
| T-5-27 | 05-03 | `ls evidence` + `tmp_path` injection requirement | absent; `tmp_path` usage confirmed in `test_aa4_suite_governed_stops.py` signatures |
| T-5-28 | 05-03 | Phase 2/4 file-surface gates (node ids) | present, collecting |
| T-5-29 | 05-03 | full-suite run, 0 failed/errors | `622 passed, 1 skipped, 0 failed` (this plan's run) |
| T-5-30 | 05-03 | interpreter-origin preflight | exit `0` |
| T-5-31 | 05-03 | process discipline + `git status --porcelain` counts | confirmed |
| T-5-32 | 05-03 | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit `0` |
| T-5-SC | 05-03 | accept, same rationale | rationale present |
| T-5-33 | 05-04 | recorded fact (ruff check observed failing pre-suppression) | historical fact, recorded verbatim in 05-04-SUMMARY.md; not re-run (would require reverting the suppression) |
| T-5-34 | 05-04 | `test_the_lint_command_reaches_every_derived_aa4_file` | present, collecting |
| T-5-35 | 05-04 | `test_the_only_ruff_suppression_is_the_documented_one` | present, collecting |
| T-5-36 | 05-04 | `grep -c 'noqa' aa4_real_evidence.py` + `git diff --stat` + prior-phase tests unchanged | re-verified: `aa4_real_evidence.py`/`aa4_real_evidence_purity.py` both pass in the full-suite run below; suppression confirmed committed (T-5-70) |
| T-5-37 | 05-04 | D5-04 extended pin, both forms | exit `0`, exit `0` |
| T-5-38 | 05-04 | `test_the_extended_pin_names_every_prior_phase_test_file_this_phase_reads` | present, collecting |
| T-5-39 | 05-04 | `git diff --quiet -- pyproject.toml` | exit `0` |
| T-5-40 | 05-04 | SUMMARY-text requirement (determinate criterion-4 claim) | confirmed present in 05-04-SUMMARY.md |
| T-5-41 | 05-04 | process discipline (no `ruff check --fix`/repo-wide) | confirmed |
| T-5-42 | 05-04 | `test_pytest_configuration_is_unmodified_and_declares_no_addopts_change` | present, collecting |
| T-5-43 | 05-04 | interpreter-origin preflight | exit `0` |
| T-5-44 | 05-04 | Phase 2/4 file-surface gates (node ids) | present, collecting |
| T-5-SC | 05-04 | accept, same rationale | rationale present |
| T-5-45 | 05-05 | `test_no_real_credential_or_key_material_in_the_repository` | present, collecting |
| T-5-46 | 05-05 | derivation non-empty + `test_the_scanned_surface_reaches_untracked_paths` | present, collecting |
| T-5-47 | 05-05 | `test_the_sweep_reports_real_shaped_material_written_to_a_temp_path` / `test_the_sweep_ignores_a_bare_prefix_and_an_unmatched_header` | present, collecting |
| T-5-48 | 05-05 | `test_every_excluded_file_carries_only_the_known_synthetic_control` | present, collecting |
| T-5-49 | 05-05 | `test_the_exclusion_set_is_exactly_the_pinned_tuple` | present, collecting |
| T-5-50 | 05-05 | acceptance criteria (sweep file absent from its own exclusion tuple) | folded into `test_no_real_credential_or_key_material_in_the_repository`; confirmed passing |
| T-5-51 | 05-05 | `git diff --quiet -- <3 governance files>` | exit `0` |
| T-5-52 | 05-05 | `test_every_phase_five_checkpoint_summary_is_in_a_permissible_state` | present; skip (SUMMARY did not yet exist at first collection) -> re-run below |
| T-5-53 | 05-05 | `test_phase_contains_at_least_one_checkpoint_plan` | present, collecting |
| T-5-54 | 05-05 | literal CR-06 AST command | **re-run, found still defective (false positive) -- reported above, not narrated around** |
| T-5-55 | 05-05 | grep (no `04-09-PLAN.md`/`04-run-orchestration` widening) + `git diff --quiet` over Phase 3/4 originals | `0`; exit `0` |
| T-5-56 | 05-05 | `RULING_HEADING` present in `05-06-PLAN.md` | exit `0` |
| T-5-57 | 05-05 | interpreter-origin preflight | exit `0` |
| T-5-58 | 05-05 | process discipline | confirmed |
| T-5-59 | 05-05 | D5-04 extended pin (10-path form + committed-edit form) | subsumed by the 21-path pin above, both exit `0` |
| T-5-SC | 05-05 | accept, same rationale | rationale present |
| T-5-60 | 05-06 | `test_structural_map_matches_the_golden_byte_for_byte` | present, collecting |
| T-5-61 | 05-06 | `test_the_committed_map_carries_the_expected_structural_properties` | present, collecting |
| T-5-62 | 05-06 | `test_the_map_contains_no_volatile_measurement` | present, collecting |
| T-5-63 | 05-06 | this audit itself (the pytest selection + this table) | this SUMMARY section is the check |
| T-5-64 | 05-06 | `test_every_phase_five_checkpoint_summary_is_in_a_permissible_state` (Task 3 structure) | present; re-run below once this SUMMARY exists |
| T-5-65 | 05-06 | same classifier, `PARTIAL RULING` branch | present, collecting (not exercised -- state is `RULING NOT PERFORMED`, not partial) |
| T-5-66 | 05-06 | grep (no D4-15/Phase-4 leakage) | `0` |
| T-5-67 | 05-06 | `RULING_HEADING` present in `05-06-SUMMARY.md` | **deferred -- can only be checked once this file exists; run at the very end of this SUMMARY** |
| T-5-68 | 05-06 | `test_phase_contains_at_least_one_checkpoint_plan` | present, collecting |
| T-5-69 | 05-06 | process discipline + preservation attestation | confirmed below |
| T-5-70 | 05-06 | `git status --porcelain` (aa4_real_evidence.py) + `grep -c 'noqa: SIM103'` | see Preservation Attestation below; grep prints `1` |
| T-5-71 | 05-06 | Phase 2/4 file-surface gates (node ids) | present, collecting (Task 1) |
| T-5-72 | 05-06 | interpreter-origin preflight | exit `0` |
| T-5-73 | 05-06 | D5-04 extended pin (both forms, over 10 prior-phase paths + pyproject/contracts) | subsumed by the 21-path pin, both exit `0` |
| T-5-SC | 05-06 | accept, same rationale | rationale present |

**Finding, stated plainly per CLAUDE.md:** every `mitigate` row across all six Phase 5 plans names a
check that exists and either collects cleanly (the large majority, confirmed by the explicit pytest
selection and the command-class re-runs above) or is a previously-documented, still-reproducing
defect in the literal command text (T-5-54 only), whose underlying property remains independently
verified by three other means. No row was found naming a check that simply does not exist anywhere
in the tree -- the Phase 1 T-1-07/T-1-19/T-1-22 shape this audit exists to catch. Every `accept` row
(`T-5-SC`, six instances, one per plan) carries a rationale (D-01 forbids new dependencies; the pin
exits 0; 05-RESEARCH.md's Package Legitimacy Audit records the phase as not-applicable).

### Phase gate

| # | Check | Command | Observed |
|---|---|---|---|
| 1 | Full suite | `./.venv/Scripts/python.exe -m pytest -q` | `622 passed, 1 skipped`, 0 failed, 0 errors (619 plan-time floor + 3 new structural-map tests) |
| 2 | Offline-proof (blocked run) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` | `622 passed, 1 skipped`, identical count, 0 failed, 0 errors |
| 3 | Named four-pattern lint | `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py tests/aa4_*.py tests/test_aa4_*.py tests/fixtures/aa4_*/**/*.py` | `All checks passed!`; observed `ruff --version`: `ruff 0.16.3` |
| 4 | D5-04 extended pin (21 paths), working-tree form | `git diff --quiet -- <21 paths>` | exit `0` |
| 5 | D5-04 extended pin (21 paths), committed-edit form | `git diff --quiet 586dd3d65f -- <21 paths>` | exit `0` |
| 6 | `evidence/` absence (D4-16) | `ls evidence` | absent, both before and after both whole-suite runs |

**Criterion 4's determinate claim (D5-06), carried forward unchanged from 05-04-SUMMARY.md:** clean
under ruff `0.16.3` with `line-length = 100`, over the derived AA4 surface -- the documentary-pin
limit (no `pyproject.toml` edit to pin ruff, D-01 intact) applies exactly as before.

### Preservation attestation (T-1-11)

`git status --porcelain | wc -l`: **255** before this plan's first commit, **255** after the final
Task 2 commit -- unchanged, matching every earlier Phase 5 SUMMARY's own recorded count.

Modified tracked paths outside `.planning/` (`git status --porcelain | grep -v '^??'`):
```
 M examples/pilot_request.json
 M generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json
 M generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json
 M generated/wave2d/evaluator-expansion/priority2_remaining_summary.json
 M scripts/Build-Wave2DPriority2RemainingBacklog.ps1
 M scripts/Protect-HayesVerifyDefaultBranch.ps1
 M scripts/build_priority2_remaining_backlog.py
```
Seven pre-existing Wave 2D paths, identical to the set every earlier Phase 5 SUMMARY recorded.
**`src/hayes_verify/aa4_real_evidence.py` does not appear in this list**, and that is expected, not
a gap: its one documented `# noqa: SIM103` byte-level exception (D5-05) landed as a **committed**
change in plan 05-04's own Task 2 commit (`bb3b148845`), not as an uncommitted working-tree diff at
this plan's execution time -- by the time 05-04 closed, `git status --porcelain` had already
returned to 255 (05-04-SUMMARY.md's own recorded "255 before / 255 after"). The exception's presence
is confirmed directly against the file's current content instead: `grep -c 'noqa: SIM103'
src/hayes_verify/aa4_real_evidence.py` prints `1`. No other `src/` file appears modified. This is a
Rule 1 clarification of the plan's literal framing (which reads as if the edit might still be
sitting dirty at this point in the phase), not a deviation in substance -- the one documented
exception is real, committed, and unaccompanied by any other `src/` edit.

No `git clean`, `git reset`, `git stash`, or `git checkout --` was run at any point in this plan. No
`ruff check --fix` and no repo-wide `ruff check src tests` was run -- every lint invocation named
the derived four-pattern AA4 surface or an individual new file.

## Task Commits

| Task | Name | Commit | Files |
|---|---|---|---|
| 1 | Build the structural-map generator and its golden byte-comparison gate | `6d39501e73` | `tests/aa4_suite_structural_map.py`, `tests/test_aa4_suite_structural_map.py` |
| 2 | Generate and commit the map | `67b2a8a603` | `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` |

The mitigation-enforcement audit and the phase gate above are investigation and re-execution of
already-shipped checks, recorded in this SUMMARY -- they are not a separate code change and carry no
commit of their own.

---

## Checkpoint — Phase 5 vocabulary completeness (blocking human ruling on the D5-01 residual)

**RULING NOT PERFORMED.**

**Reason:** This plan executed in a fully automated agent session with no interactive human present
to give a ruling. Per `CLAUDE.md`'s binding rule ("a `checkpoint:human-verify` gate is NEVER
satisfied by agent-authored text... An agent may prepare a recommendation; it may not rule, and it
may not record a ruling that was not given"), the executing agent solicited no ruling, invented no
ruling, and treated no configuration flag, time limit, or silence as approval. What follows is the
prepared, non-binding recommendation only.

### RECOMMENDATION ONLY — NOT A RULING

The coverage gate (`tests/test_aa4_suite_coverage.py::test_all_reason_codes_are_behaviour_coupled_covered`)
proves every code the four modules **named** is behaviour-coupled-asserted -- 75/75, 0 uncovered,
per the committed structural map. It structurally cannot see a governed-stop condition that no
module ever gave a code to. The question below is on exactly that residual: **does the union of the
four modules' reason vocabularies cover every governed-stop condition Phases 1-4's success criteria
name?**

`.planning/ROADMAP.md`'s own Phase 5 criterion 2 (line 175) names eight specific conditions. For
each, the code(s) and covering test are taken directly from the committed
`tests/fixtures/aa4_suite/aa4_suite_governance_map.json`:

| # | Condition (ROADMAP's own wording) | Code(s) | Covering test | Code exists? |
|---|---|---|---|---|
| 1 | Launcher permission refusal: shortfall, over-grant, level escalation, unrecognized level; installation-scope refusal | `LAUNCH_PERMISSION_SHORTFALL` (`aa4_github_app_launcher.py:54`), `LAUNCH_PERMISSION_OVER_GRANT` (`:55`), `LAUNCH_PERMISSION_LEVEL_ESCALATED` (`:56`), `LAUNCH_PERMISSION_UNRECOGNIZED` (`:57`), `LAUNCH_SCOPE_UNBOUNDED` (`:51`), `LAUNCH_SCOPE_NOT_TARGET_LIMITED` (`:52`) | `test_all_failures_reported`, `test_permission_compound_deviation_reports_all_classes` (`:234`), `test_permission_deviation_classes` (`:215`), `test_primary_reason_precedence_is_frozen` (`:440`) | YES, all six |
| 2 | Launcher credential-provisioning failure, including DPAPI `0x8009000B` (LAUNCH-06) | `LAUNCH_CREDENTIAL_PROVISIONING_FAILED` (`:64`) | `test_dpapi_failure_blocks` (`tests/test_aa4_github_app_launcher.py:329`) -- drives the DPAPI failure code explicitly | YES |
| 3 | Runtime target-revision mismatch | `RUNTIME_TARGET_REVISION_MISMATCH` (`aa4_live_runtime.py:100`) | `test_record_never_discloses_frozen_values_the_caller_did_not_supply` (`tests/test_aa4_live_runtime.py:872`) -- constructs a genuine mismatch (`supplied_revision = "d"*40` vs. a distinct frozen tuple) and asserts the code at line 923, though the test's own docstring is framed around the disclosure invariant, not the mismatch itself | YES |
| 4 | Runtime non-GET evidence-request refusal | `RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED` (`:101`) | `test_non_get_request_rejected` (`tests/test_aa4_live_runtime.py:818`) | YES |
| 5 | Runtime operator/reviewer identity collision | `RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION` (`:102`) | `test_operator_reviewer_collision_blocks` (`tests/test_aa4_live_runtime.py:952`) | YES |
| 6 | Evidence authorization absent, and evidence authorization expired | `EVIDENCE_AUTHORIZATION_ABSENT` (`aa4_real_evidence.py:64`), `EVIDENCE_AUTHORIZATION_EXPIRED` (`:73`) | `test_absent_authorization_is_a_tier_one_governed_stop` (`tests/test_aa4_real_evidence.py:209`), `test_acquisition_not_attempted_never_outranks_its_cause` (`:725`) | YES, both |
| 7 | Orchestration refusal to reuse an expired authorization, with expiry named | `ORCH_AUTHORIZATION_EXPIRED` (`aa4_run_orchestration.py:104`); also `ORCH_AUTHORIZATION_ALREADY_CONSUMED` (`:105`) for the distinct-from-expired reuse case | `test_expired_committed_authorization_is_refused_by_name` (`tests/test_aa4_run_orchestration.py:927`), `test_consumed_authorization_is_refused_distinctly_from_expired` (`:946`) | YES, both |
| 8 | Orchestration's always-complete gate-stop trail naming the gate and the unmet prerequisite | `ORCH_GATE_NOT_REACHED` (`:113`) | `test_not_reached_gates_are_marked_in_the_checks_array_too` (`tests/test_aa4_run_orchestration.py:1260`) | YES |

**All eight of the ROADMAP's own explicitly-named conditions have at least one code and one
dedicated, entry-point-driving test.** No condition in this closed list was found lacking a code.

**One observation offered for the ruling, not resolved by it:** Phase 4's own ROADMAP success
criterion 4 ("orchestration never emits an aggregate PASS when any required underlying result is
`UNRESOLVED` or `EXECUTION_BLOCKED`") is a genuine governed-stop family --
`ORCH_UNDERLYING_RESULT_UNRESOLVED` (`:97`), `ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED` (`:107`),
`ORCH_UNDERLYING_RESULT_FAILED` (`:108`), and `ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING` (`:110`) --
that is **not** one of the eight conditions Phase 5's own ROADMAP text (line 175) enumerates
verbatim, even though all four codes exist, are covered (per the committed map,
`tests/test_aa4_suite_governed_stops.py::test_underlying_result_execution_blocked_and_sink_unavailable_are_governed_stops`
and `::test_underlying_result_failed_is_a_governed_stop`), and were closed in plan 05-03. This is
not a coverage gap -- it is a scope-definition question: was the eight-condition list in ROADMAP.md
line 175 meant to be the *complete* enumeration of Phases 1-4's governed-stop surface, or an
illustrative subset? The recommendation above answers the eight-condition reading; it does not
answer the broader one.

**What could not be determined by this agent, stated plainly:** whether a governed-stop condition
exists that Phases 1-4's success criteria *intend* but express only in prose that maps to no single
code at all -- the true D5-01 residual -- is a judgment call this agent is not positioned to make.
Every condition this agent could identify by reading the four modules' ROADMAP-cited language maps
to an existing, covered code. Whether that reading is exhaustive, and whether the eight-condition
list is the right scope for the question, is exactly what the human ruling is for.

### Numbered prohibitions, acknowledged

No ruling was authored, recorded, or inferred. No configuration flag, time limit, or silence was
treated as approval. This checkpoint's completion state is exactly `RULING NOT PERFORMED`, not a
partial ruling -- no developer response of any kind was received on any row.

### D4-15 remains separate and untouched

Phase 4's `D4-15` (`04-09-PLAN.md` Task 3, also `RULING NOT PERFORMED`) is a **scope** judgment on
the write capability and the `PASS`-capable aggregation, due at Phase 6's GATE-02. `D5-13` above is
a **coverage-completeness** judgment. This SUMMARY does not merge them, does not treat a ruling on
one as touching the other, and records no ruling on either.

### Completion semantics (D5-13/D3-29/D4-15, unchanged)

Criterion 2 (ROADMAP Phase 5, "each governed-stop/fail-closed condition named in Phases 1-4's
success criteria has at least one dedicated test") has a **genuine automated half** -- the derived,
behaviour-coupled coverage gate, observed red at 19/75 uncovered in plan 05-02, closed to 0/75 in
plan 05-03, and re-confirmed green in this plan (`622 passed`, structural map committed) -- and an
**absent human half** -- the D5-13 vocabulary-completeness ruling above, `RULING NOT PERFORMED`.
Phase 6 is not blocked by this absence; the scope judgment is deferred to Phase 6's own gate review,
exactly as Phase 4's D4-15 already is.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug in plan's own volatile-key marker design] `suite_pass_count`-shaped keys were
not initially caught by `VOLATILE_KEY_MARKERS`**
- **Found during:** Task 1, self-testing `contains_volatile_measurement` before writing the test file
- **Issue:** The first marker set (`"passed"`, `"failed"`, ...) did not catch a synthetic offender
  key like `"suite_pass_count"`, since that string contains neither `"passed"` nor `"suite_count"`
  as a contiguous substring.
- **Fix:** Added `"pass_count"` to `VOLATILE_KEY_MARKERS`, confirmed the synthetic control now fires
  and the real committed map still reports clean.
- **Files modified:** `tests/aa4_suite_structural_map.py` (before its first commit)
- **Commit:** folded into Task 1's own commit `6d39501e73`

**2. [Rule 1 - Bug in the plan's literal framing] The preservation attestation's literal expectation
that `aa4_real_evidence.py` "appears" in `git status --porcelain` does not hold, because the edit is
already committed**
- See "Preservation attestation" above for the full account. No code change; a framing
  clarification only, recorded per Rule 1.

**3. [CLAUDE.md-flagged, not fixed] T-5-54's literal CR-06 AST enforcing-check still produces a
false positive**
- Re-run and reproduces the exact defect 05-05-SUMMARY.md already documented. Not fixed here
  (fixing the check is out of this plan's `<files>` scope and the underlying property is already
  independently verified three ways); reported again per CLAUDE.md's explicit instruction not to
  narrate around a `mitigate` row whose named check does not collect cleanly.

Or (no other deviations): none beyond the three above.

## Known Stubs

None. Both new files are fully wired: the generator derives every field from the live tree, and the
three tests assert against the committed artifact and a mandatory synthetic control.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern, or schema
change at a trust boundary -- it is read-only static analysis over the existing test tree and the
already-shipped Phase 5 gates.

## Post-SUMMARY Re-Verification (T-5-64/T-5-67/T-5-52, run after this file was written)

`./.venv/Scripts/python.exe -c "import sys,pathlib; sys.path.insert(0,'tests'); import test_aa4_suite_checkpoint_record as g; sys.exit(0 if g.RULING_HEADING in pathlib.Path('.planning/phases/05-fixture-test-suite-static-verification/05-06-SUMMARY.md').read_text(encoding='utf-8') else 1)"`
-> exit `0`. `RULING_HEADING` confirmed byte-identical in this file (T-5-67).

`./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_checkpoint_record.py` -> **`4 passed`**,
0 failed, 0 errors. The previously-skipping `test_every_phase_five_checkpoint_summary_is_in_a_
permissible_state` now runs as a real assertion against this SUMMARY and classifies it correctly as
`RULING NOT PERFORMED` -- not `DEFECT` -- confirming the two-permissible-states structure holds
(T-5-52/T-5-64).

`./.venv/Scripts/python.exe -m pytest -q` (full suite, final) -> **`623 passed`**, 0 skipped, 0
failed, 0 errors -- the one prior skip converted to a genuine pass now that this SUMMARY exists
(622 + the classifier's own now-executing assertion = 623).

## Self-Check: PASSED

- `tests/aa4_suite_structural_map.py` — FOUND
- `tests/test_aa4_suite_structural_map.py` — FOUND
- `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` — FOUND
- Commit `6d39501e73` — FOUND in `git log --oneline --all`
- Commit `67b2a8a603` — FOUND in `git log --oneline --all`
