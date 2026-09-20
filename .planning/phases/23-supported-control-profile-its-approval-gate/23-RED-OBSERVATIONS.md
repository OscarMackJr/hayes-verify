# Phase 23 RED observations

This file is Phase 23's record of every negative control observed failing before its production
code existed or while its check was neutralised: for each task that adds one, the command, the
test runner's own summary line, one failing assertion verbatim and, for a load-bearing leg, every
scratch-plugin run with its install line. The scratch plugins live only in the executor's session
scratchpad, never in this repository.

The file is append-only (23-01-PLAN.md override 34). A later task adds a dated
`## 23-NN Task M -- <test names>` section at the end and never edits an earlier one; each commit's
`git show --format= --numstat HEAD -- <this file>` deleted-lines column reads `0`.

## 23-01 Task 1 -- tracer items

Date: 2026-09-19. Executor: gsd-executor for plan 23-01, HEAD `37be01906e` before the task.

The eleven Task 1 items were written in `tests/test_demo1a_profile_conditions.py` before
`src/hayes_verify/demo1a_profile_conditions.py` existed, and the file was run against the tree
with the module absent.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_conditions.py

The runner's own summary line:

    1 error in 0.31s

The failing collection, verbatim:

    E   ImportError: cannot import name 'demo1a_profile_conditions' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)

**Measured against pre-registered (override 13).** The plan pre-registered `1 error` naming
`ModuleNotFoundError` for `hayes_verify.demo1a_profile_conditions`. The count matches: `1 error`,
a collection error, caused by the absent module. The exception label differs: the test file's
`from hayes_verify import demo1a_profile_conditions as conditions` form makes the runner report
`ImportError: cannot import name ...`, the error Python raises for a `from package import name`
whose submodule cannot be found. The test was not edited to make the label match. The cause was
corroborated separately, without the test runner, by importing the dotted module path:

    ./.venv/Scripts/python.exe -c "import hayes_verify.demo1a_profile_conditions"

which exited 1 with its last line:

    ModuleNotFoundError: No module named 'hayes_verify.demo1a_profile_conditions'

After the module was written, the same command over the test file together with
`tests/test_demo1a_phase_governance.py` (module pin moved 8 to 9) read:

    19 passed in 0.40s

## 23-01 Task 2 -- owner closure and exclusion completeness

Date: 2026-09-19. Tests:
`test_every_non_demonstrated_condition_gets_exactly_one_owner_from_the_closed_vocabulary`,
`test_an_unknown_reason_or_condition_raises_rather_than_defaulting`,
`test_the_owner_reason_closure_is_load_bearing`,
`test_the_membership_rule_is_mechanical_over_row_order`,
`test_the_membership_rule_takes_only_the_map_and_a_closed_rule_id`,
`test_every_excluded_control_names_every_non_demonstrated_condition_with_its_owner`,
`test_every_ems_evidence_authority_text_maps_to_one_schema_valid_class`,
`test_the_controls_digest_moves_when_any_ruled_field_moves`.

The eight items were appended to `tests/test_demo1a_profile_conditions.py` and run against the
module as Task 1 committed it (`e9a588a4fb`), before any production edit; every attribute the
committed module lacked was referenced only inside a test body.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_conditions.py

The runner's own summary line, matching the pre-registered `4 failed, 15 passed`:

    4 failed, 15 passed in 0.25s

The four failing ids, as pre-registered (items 7, 8, 9 and 12; items 10, 11, 13 and 14 passed):

    FAILED tests/test_demo1a_profile_conditions.py::test_every_non_demonstrated_condition_gets_exactly_one_owner_from_the_closed_vocabulary
    FAILED tests/test_demo1a_profile_conditions.py::test_an_unknown_reason_or_condition_raises_rather_than_defaulting
    FAILED tests/test_demo1a_profile_conditions.py::test_the_owner_reason_closure_is_load_bearing
    FAILED tests/test_demo1a_profile_conditions.py::test_every_excluded_control_names_every_non_demonstrated_condition_with_its_owner

One failing assertion each, verbatim:

    E       AttributeError: module 'hayes_verify.demo1a_profile_conditions' has no attribute 'KNOWN_NON_DEMONSTRATED_REASONS'
    E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_profile_conditions.ProfileConditionError'>
    E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_profile_conditions.ProfileConditionError'>
    E       AttributeError: module 'hayes_verify.demo1a_profile_conditions' has no attribute 'excluded_controls'

After `KNOWN_NON_DEMONSTRATED_REASONS`, `_reason_known`, the reason check in `owner_for` and
`excluded_controls` were added, the same command read:

    19 passed in 0.17s

**Scratch-plugin legs (override 30).** Three plugins in the session scratchpad, loaded with
`PYTHONPATH=<scratchpad>` and `-p <plugin>`, each installing its rebinding at session start and
printing its install line. Each run used:

    PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        -p <plugin> tests/test_demo1a_profile_conditions.py \
        -k "test_the_owner_reason_closure_is_load_bearing or test_every_excluded_control_names_every_non_demonstrated_condition_with_its_owner"

| Plugin | Install line | Summary line (pre-registered `1 failed, 1 passed`, 17 deselected) | Failing item and assertion |
|--------|--------------|--------------|--------------|
| `p2301_owner_stub.py` (entry point `owner_for` rebound to an input-ignoring function that raises `ProfileConditionError`, the real module's answer on the planted reason) | `[p23-01] installed owner_for stub (input-ignoring, always raises ProfileConditionError)` | `1 failed, 1 passed, 17 deselected in 0.14s` | `test_the_owner_reason_closure_is_load_bearing`: `E       hayes_verify.demo1a_profile_conditions.ProfileConditionError: stub: input ignored` |
| `p2301_owner_neutral.py` (predicate `_reason_known` rebound to accept every reason) | `[p23-01] installed _reason_known neutral (accepts every reason)` | `1 failed, 1 passed, 17 deselected in 0.10s` | `test_the_owner_reason_closure_is_load_bearing`: `E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_profile_conditions.ProfileConditionError'>` |
| `p2301_first_only.py` (`excluded_controls` rebound to keep only the first blocking condition) | `[p23-01] installed excluded_controls first-only (keeps only the first blocking condition)` | `1 failed, 1 passed, 17 deselected in 0.10s` | `test_every_excluded_control_names_every_non_demonstrated_condition_with_its_owner`: `E       AssertionError: assert 1 == 8` |

## 23-01 Task 3 -- the Phase 23 document sweep

Date: 2026-09-19. Tests (`tests/test_demo1a_phase23_governance.py`):
`test_no_phase_twenty_three_document_invokes_a_bare_python`,
`test_the_phase_twenty_three_sweep_carries_no_exclusion`,
`test_every_phase_twenty_three_plan_is_reached_by_the_scanner`,
`test_every_phase_twenty_three_record_document_is_reached_by_the_scanner`,
`test_the_scanner_reach_check_fires_on_a_withheld_plan`,
`test_the_scanner_reach_check_fires_on_a_record_renamed_out_of_the_glob`,
`test_the_bare_python_sweep_fires_on_an_injected_line`,
`test_the_bound_interpreter_is_not_flagged`,
`test_no_phase_twenty_three_document_carries_a_carriage_return_or_a_raw_separator`,
`test_the_raw_byte_check_fires_on_a_planted_carriage_return`.

Precondition: `git ls-files` over the phase directory listed exactly twelve `23-*.md` names (the
eight plans, `23-CONTEXT.md`, `23-DISCUSSION-LOG.md`, `23-RED-OBSERVATIONS.md`,
`23-RESEARCH.md`); no `23-VALIDATION.md` or `23-PATTERNS.md` was tracked, so the declared record
count stays at four.

Real run:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_phase23_governance.py

    10 passed in 1.14s

**Scratch-plugin legs (override 30).** Three plugins in the session scratchpad, each a
`pytest_collection_modifyitems` hook rebinding the collected governance module's attribute and
writing its install line through the terminal reporter. Each run:

    PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        -p <plugin> tests/test_demo1a_phase23_governance.py

| Plugin | Install line | Summary line | Pre-registered |
|--------|--------------|--------------|----------------|
| `p2301_gov_stub_scanner.py` (`_scanned_paths` ignores its argument and returns the real directory's `23-*.md` paths) | `[p23-01] installed _scanned_paths stub (ignores its directory, returns the real 23-*.md)` | `2 failed, 8 passed in 0.16s` | `2 failed, 8 passed` |
| `p2301_gov_neutral_unreached.py` (`_unreached` always returns `[]`) | `[p23-01] installed _unreached neutral (always returns [])` | `2 failed, 8 passed in 0.17s` | `2 failed, 8 passed` |
| `p2301_gov_neutral_bytes.py` (`_raw_byte_offences` always returns `[]`) | `[p23-01] installed _raw_byte_offences neutral (always returns [])` | `1 failed, 9 passed in 0.17s` | `1 failed, 9 passed` |

Under both reach plugins the two failing items were exactly
`test_the_scanner_reach_check_fires_on_a_withheld_plan` and
`test_the_scanner_reach_check_fires_on_a_record_renamed_out_of_the_glob`, each failing at its
altered-directory assertion (test file lines 198 and 214) after its complete-directory assertion
passed. One failing assertion from each plugin run, verbatim:

    p2301_gov_stub_scanner:      E       AssertionError: assert [] == ['23-03-PLAN.md']
    p2301_gov_neutral_unreached: E       AssertionError: assert [] == ['23-CONTEXT.md']
    p2301_gov_neutral_bytes:     E           AssertionError: CR

Under `p2301_gov_neutral_bytes.py` the one failing item was
`test_the_raw_byte_check_fires_on_a_planted_carriage_return`.

The completeness one-liner (23-01-PLAN.md Task 3, second verify), run before any SUMMARY existed:

    ./.venv/Scripts/python.exe -c 'import sys; sys.path.insert(0, "tests"); import test_demo1a_phase23_governance as g; names = {p.name for p in g._globbed_paths()}; declared = set(g._EXPECTED_PLAN_FILES) | set(g._EXPECTED_RECORD_DOCUMENTS); row = (len(g._EXPECTED_PLAN_FILES), len(g._EXPECTED_RECORD_DOCUMENTS), sorted(names ^ declared)); print(row); raise SystemExit(0 if row == (8, 4, []) else 1)'; echo "EXIT=$?"

    (8, 4, [])
    EXIT=0

## 23-02 Task 1 -- pin binding, strict loaders, real-pin map

Date: 2026-09-19. Executor: gsd-executor for plan 23-02, HEAD `477c540013` before the task.
Tests: `test_the_condition_map_refuses_an_ems_commit_other_than_the_confirmed_pin` (five
parametrized values), `test_the_confirmed_pin_refusal_is_load_bearing`,
`test_the_condition_map_entry_point_has_no_default_and_no_bypass_parameter`,
`test_condition_two_is_read_from_the_resolver_at_run_time`,
`test_the_module_carries_no_resolver_code_literal`,
`test_the_real_pin_map_reproduces_the_pre_registered_figures`,
`test_the_real_pin_membership_populations_are_the_pre_registered_figures`,
`test_the_hayes_side_reads_committed_objects_only`,
`test_a_duplicate_key_in_an_ems_yaml_source_refuses_the_source`,
`test_a_duplicate_member_or_non_standard_constant_in_a_json_source_refuses_the_source`,
`test_the_strict_yaml_duplicate_check_is_load_bearing`,
`test_every_declared_capability_control_names_a_gate_that_exists`.

The sixteen items were appended to `tests/test_demo1a_profile_conditions.py` and run against the
module as 23-01 committed it, before any production edit. Every attribute the committed module
lacked was referenced only inside a test body or the module-scoped `real_map` fixture.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_conditions.py

The runner's own summary line, matching the pre-registered `13 failed, 20 passed, 2 errors`:

    13 failed, 20 passed, 2 errors in 0.51s

The two errors were the two `real_map` items (setup error in the fixture); the thirteen failures
were the five parametrized refusals and items 2, 3, 4 and 8-12; item 5
(`test_the_module_carries_no_resolver_code_literal`) passed, as pre-registered. Every failure and
both errors were an `AttributeError` on the committed module. One failing assertion, verbatim:

    E       AttributeError: module 'hayes_verify.demo1a_profile_conditions' has no attribute 'condition_map_at_confirmed_pin'

GREEN, same command, backgrounded (the real map reads git):

    35 passed in 26.14s

The load-bearing legs (override 30), each run on `-k` of its own leg with its plugin loaded from
the session scratchpad:

    PYTHONPATH=<scratchpad> ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        -p <plugin> -k <leg> tests/test_demo1a_profile_conditions.py

| Plugin | Leg | Install line | Summary line | Pre-registered |
|--------|-----|--------------|--------------|----------------|
| `p2302_pin_stub.py` | `test_the_confirmed_pin_refusal_is_load_bearing` | `[p23-02] installed condition_map_at_confirmed_pin stub (input-ignoring, always raises ProfileConditionPreconditionError)` | `1 failed, 34 deselected in 0.21s` | `1 failed, 34 deselected` |
| `p2302_pin_neutral.py` | `test_the_confirmed_pin_refusal_is_load_bearing` | `[p23-02] installed _require_confirmed_pin neutral (no-op, refuses nothing)` | `1 failed, 34 deselected in 0.22s` | `1 failed, 34 deselected` |
| `p2302_yaml_stub.py` | `test_the_strict_yaml_duplicate_check_is_load_bearing` | `[p23-02] installed load_yaml_strictly stub (input-ignoring, always raises _NonInteroperableDocumentError)` | `1 failed, 34 deselected in 0.13s` | `1 failed, 34 deselected` |
| `p2302_yaml_neutral.py` | `test_the_strict_yaml_duplicate_check_is_load_bearing` | `[p23-02] installed _repeated_mapping_key neutral (always returns None)` | `1 failed, 34 deselected in 0.11s` | `1 failed, 34 deselected` |

One failing assertion from each plugin run, verbatim:

    p2302_pin_stub:     E       hayes_verify.demo1a_profile_conditions.ProfileConditionPreconditionError: stub: input ignored
    p2302_pin_neutral:  E       test_demo1a_profile_conditions._GitReadAttempted: repository_root_confirmed
    p2302_yaml_stub:    E       hayes_verify.demo1a_profile_conditions._NonInteroperableDocumentError: stub: input ignored
    p2302_yaml_neutral: E       Failed: DID NOT RAISE <class 'ValueError'>

Under the two stubs the leg failed at its second half (the neutralised call no longer behaves as
the real module's would: test file lines 767 and 1181); under the two neutral plugins it failed
at its first half, the real-module assertion (lines 760 and 1175).

## 23-02 Task 2 -- boundary sweeps

Date: 2026-09-19. Tests (all in the new `tests/test_demo1a_profile_boundaries.py`):
`test_no_phase_twenty_three_module_can_write_or_spawn`,
`test_the_write_and_spawn_check_fires_on_a_planted_module`,
`test_every_phase_twenty_three_module_is_declared`,
`test_the_phase_twenty_three_modules_reach_subprocess_only_through_the_git_reader`,
`test_the_git_reader_allowlist_is_still_the_four_read_verbs`,
`test_the_derivation_module_never_reads_the_demo0_matrix_or_a_working_tree_source`,
`test_the_demo0_read_check_fires_on_a_planted_read`.

The sweeps check modules that already exist, so the negative controls are the two planted legs,
each observed red under two scratch plugins (override 30). Both checkers' real answer over the
real modules is `[]`, so the neutral plugin neutralises both checkers in one run.

Command (real):

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_boundaries.py

Each plugin run adds `-p <plugin>` with `PYTHONPATH=<scratchpad>`.

| Run | Install line | Summary line | Pre-registered |
|-----|--------------|--------------|----------------|
| real | (none) | `7 passed in 1.37s` | `7 passed` |
| `p2302_bnd_stub_sources.py` (`_module_sources` ignores both arguments, returns the real declared modules' sources) | `[p23-02] installed _module_sources stub (ignores both arguments, returns the real declared modules' sources)` | `2 failed, 5 passed in 0.71s` | `2 failed, 5 passed` |
| `p2302_bnd_neutral_checks.py` (`_write_or_spawn_offences` and `_demo0_or_working_tree_reads` return `[]`) | `[p23-02] installed _write_or_spawn_offences and _demo0_or_working_tree_reads neutral (always return [])` | `2 failed, 5 passed in 0.41s` | `2 failed, 5 passed` |

Under both plugins the two failures were exactly the two planted legs,
`test_the_write_and_spawn_check_fires_on_a_planted_module` and
`test_the_demo0_read_check_fires_on_a_planted_read`. The five real-sweep items stayed green. The
failing assertions, verbatim (identical under both plugins):

    E       AssertionError: assert set() == {'planted_writer.py'}
    E       AssertionError: assert set() == {'planted_reader.py'}

## 23-03 Task 1 -- the map and candidate records

Date: 2026-09-19. Tests (the first seven items of the new `tests/test_demo1a_profile_records.py`):
`test_the_committed_condition_map_equals_its_regeneration_at_the_recorded_commits`,
`test_the_committed_candidate_equals_its_regeneration_from_the_committed_map`,
`test_the_candidate_rule_populations_and_digests_are_the_pre_registered_figures`,
`test_every_excluded_control_in_the_candidate_names_every_non_demonstrated_condition`,
`test_the_candidate_states_the_applicability_fact_in_full`,
`test_the_candidate_is_a_record_and_never_a_consumable_profile`,
`test_the_recorded_hayes_commit_is_the_pinned_ancestor_of_head`.

RED was run before any module or record change: the two records were absent and
`candidate_record` did not exist on the committed module.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_records.py

| Run | Summary line | Pre-registered |
|-----|--------------|----------------|
| RED | `7 failed in 0.33s` | `7 failed` |
| GREEN (backgrounded) | `7 passed in 25.00s` | `7 passed` |

Every RED failure was the absent record, raised before any assertion. One failing assertion,
verbatim (items 1, 2, 4, 5 and 7 read the map first; items 3 and 6 read the candidate first):

    E       FileNotFoundError: [Errno 2] No such file or directory: 'C:\temp\standars\hayes-verify\docs\demo1a\DEMO_1A_PROFILE_CONDITION_MAP.json'

No scratch plugin is run for this task: its items compare committed records with their
regeneration and carry no neutralisable predicate leg (override 30 applies to Task 2's item 15).

## 23-03 Task 1 (fix) -- the DEMO-0 regression caught an override-36 breach in the plan text

Date: 2026-09-19. After commit `4ae36efb35`, the DEMO-0 regression of override 36, backgrounded:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py

Summary line: `9 failed, 1124 passed in 1584.46s (0:26:24)` (pre-registered `1133 passed`). The
nine failures:
`tests/test_demo0_component_discovery.py::test_an_unreadable_folded_sibling_is_unresolved_not_absent`,
`tests/test_demo0_component_discovery.py::test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved`,
and the seven `*_does_not_perturb_phase_fifteen_component_discovery` items in
`test_demo0_component_reuse_matrix.py`, `test_demo0_control_support_matrix.py`,
`test_demo0_execution_path_reconciliation.py`, `test_demo0_external_target_criteria.py`,
`test_demo0_report.py`, `test_demo0_runtime_gap_matrix.py` and `test_demo0_summary.py`. Failing
assertions, verbatim:

    E       AssertionError: {'declared_paths': (), 'discovered_paths': ('src/hayes_verify/demo1a_profile_conditions.py',), 'search_commands': ("grep -r 'applicability_state' src/hayes_verify/**/*.py",), 'search_error': None, ...}
    E           AssertionError: (3, 'moved', 'folded-into-sibling')

Cause: 23-03-PLAN.md pins the function and candidate field name `applicability_statement`, which
contains the Phase 15 discovery source token `applicability_state`
(`src/hayes_verify/demo0_component_discovery.py` spec component 3). Override 36 forbids any new
name containing that token; the plan text breached it and the regression caught it. The executor
stopped under override 13.

Fix, authorised by the orchestrator as an implementation decision (not a developer ruling): the
function and the candidate field are renamed `applicability_fact`, in the module, the test file
and the regenerated candidate record. The map is byte-unchanged
(`document_sha256` `647c85385a31fcb8af25b0461085aad9979d82ad53aa82d91f794cdfc376c91a`) and every
rule digest is unchanged; the candidate's `document_sha256` moves from
`775da210ecc54ab713317be85c212330c296c05accfcd3286b5d55be3db0880f` to
`6ca3855c317fc5d696b2c35780db9e3c258fa96dc3832ebcbe22b1fad92cf305`. The committed plans are not
edited.

After the rename: `git grep -n -e <token>` over the module, the test file and both records printed
`EXIT=1` for each of the five override-36 tokens; `tests/test_demo0_component_discovery.py`
read `13 passed in 3.44s`, spec component 3 is `folded-into-sibling` again;
`tests/test_demo1a_profile_records.py` read `7 passed in 20.27s`.

## 23-03 Task 2 -- cross-check and request register

Date: 2026-09-19. Tests (items 8-16 appended to `tests/test_demo1a_profile_records.py`):
`test_the_crosscheck_equals_its_regeneration_and_records_every_divergence`,
`test_the_crosscheck_is_labelled_and_never_resolves_toward_demo0`,
`test_the_ems_request_register_equals_its_regeneration`,
`test_every_ems_owned_gap_of_every_control_has_a_request_row`,
`test_every_request_cites_the_ems_commit_path_and_blob`,
`test_catalog_status_and_lineage_are_requests_and_not_condition_failures`,
`test_the_register_carries_the_hayes_contract_fact_as_not_an_ems_ask`,
`test_the_register_row_check_fires_on_a_dropped_row`,
`test_every_phase_twenty_three_record_is_lf_only_and_free_of_raw_separators`.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_records.py

The plugin run adds `-s -p p2303_rows_neutral` with `PYTHONPATH=<scratchpad>`.

| Run | Install line | Summary line | Pre-registered |
|-----|--------------|--------------|----------------|
| RED (tests appended, module and records unchanged) | (none) | `9 failed, 7 passed in 20.34s` | `9 failed, 7 passed` |
| first GREEN (backgrounded) | (none) | `1 failed, 15 passed in 21.18s` | `16 passed` |
| GREEN after the harness fix | (none) | `16 passed in 21.25s` | `16 passed` |
| `p2303_rows_neutral.py` (`_register_row_problems` returns `[]`; the input-ignoring stub and the neutralised check coincide, so one plugin is run) | `[p23-03] installed _register_row_problems neutral (always returns [])` | `1 failed, 15 passed in 21.72s` | `1 failed, 15 passed` |

RED failures: five `AttributeError`s on the committed module (`crosscheck_markdown` once,
`ems_authority_request_rows` three times, `ems_authority_requests_markdown` once) and four
`FileNotFoundError`s for the two absent Markdown records (two each). One verbatim:

    E       AttributeError: module 'hayes_verify.demo1a_profile_conditions' has no attribute 'crosscheck_markdown'

First GREEN failure, verbatim (`test_the_crosscheck_is_labelled_and_never_resolves_toward_demo0`,
test line 448):

    E       ValueError: dictionary update sequence element #0 has length 3; 2 is required

Cause: a harness type error in the test's planted-disagreement half: `dict()` was applied to a
`findall` result carrying three capture groups. The committed-record half of the item had already
passed. The executor stopped under override 13. Fix, authorised by the orchestrator as a
test-harness bug fix (not a figure change, not a developer ruling), making the item assert more:
the planted table keeps both columns per control, asserts 80 rows, asserts the map column for
EMS-CTRL-009 equals the committed map's, and asserts at condition 4's index in
`d0.CONDITION_KEYS` (verified to be 3) that DEMO-0 shows `D` while the map keeps `N`.

Plugin leg failure, verbatim (exactly item 15):

    E       AssertionError: assert [] == ['no row for ... condition 2']
    E         Right contains one more item: 'no row for EMS-CTRL-001 condition 2'

## 23-04 Task 1 -- the Phase 21 gaps reproduced, then the composed gate

2026-09-19. `test_an_all_reject_ruling_record_passes_the_phase_21_gate`,
`test_a_profile_pinned_to_another_ems_commit_passes_the_phase_21_gate`,
`test_a_fully_approving_ruling_passes_the_phase_23_gate`,
`test_an_all_reject_ruling_record_is_refused_by_the_phase_23_gate`,
`test_a_non_approving_option_on_any_ruled_item_is_refused` (seven items),
`test_the_option_check_is_load_bearing`, `test_a_profile_pinned_to_another_ems_commit_is_refused`,
`test_the_pin_check_is_load_bearing`, `test_a_profile_citing_another_ruling_record_path_is_refused`,
`test_the_record_path_check_is_load_bearing`,
`test_the_ruled_option_parser_reads_exactly_the_verbatim_selection`,
`test_a_fixture_marked_profile_is_refused_by_the_phase_23_gate`.

Every record and profile is SYNTHETIC, built in memory and committed only into a throwaway
repository under `tmp_path` through `_throwaway_git`. D23-16 is revised in 23-04-PLAN.md as an
orchestrator decision (decision 2), an agent decision and not a developer ruling.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_approval_gate.py

Plugin runs add `-s -p <plugin> -k <leg test>` with `PYTHONPATH=<scratchpad>`; the stub plugin
reads `P2304_LEG`.

| Run | Install line | Summary line | Pre-registered |
|-----|--------------|--------------|----------------|
| Step 1: the two reproduction items only, importing nothing from the new module | (none) | `2 passed in 2.32s` | `2 passed` |
| Step 2: module-level import of the absent module added, with items 3-12 | (none) | `1 error in 0.28s` | `1 error` |
| GREEN (module written) | (none) | `18 passed in 17.01s` | `18 passed` |
| `p2304_gate_stub.py`, `P2304_LEG=option`, `-k test_the_option_check_is_load_bearing` | `[p23-04] installed approved_profile_refusal stub (input-ignoring, always PROFILE_RULED_OPTION_NOT_APPROVING)` | `1 failed, 17 deselected in 0.50s` | `1 failed, 17 deselected` |
| `p2304_option_neutral.py`, same `-k` | `[p23-04] installed _option_approving neutral (accepts every label)` | `1 failed, 17 deselected in 1.43s` | `1 failed, 17 deselected` |
| `p2304_gate_stub.py`, `P2304_LEG=pin`, `-k test_the_pin_check_is_load_bearing` | `[p23-04] installed approved_profile_refusal stub (input-ignoring, always PROFILE_EMS_PIN_NOT_CONFIRMED)` | `1 failed, 17 deselected in 0.69s` | `1 failed, 17 deselected` |
| `p2304_pin_neutral.py`, same `-k` | `[p23-04] installed _pin_confirmed neutral (accepts every pin)` | `1 failed, 17 deselected in 0.76s` | `1 failed, 17 deselected` |
| `p2304_gate_stub.py`, `P2304_LEG=path`, `-k test_the_record_path_check_is_load_bearing` | `[p23-04] installed approved_profile_refusal stub (input-ignoring, always PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE)` | `1 failed, 17 deselected in 0.51s` | `1 failed, 17 deselected` |
| `p2304_path_neutral.py`, same `-k` | `[p23-04] installed _record_path_is_phase_twenty_three neutral (accepts every path)` | `1 failed, 17 deselected in 0.79s` | `1 failed, 17 deselected` |
| Task verify: the gate, boundary and Phase 20 governance files (backgrounded) | (none) | `33 passed in 18.92s` | `33 passed` |

Step 2's collection error, verbatim:

    E   ImportError: cannot import name 'demo1a_profile_approval_gate' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)

Label-only difference, disclosed: the plan names the error `ModuleNotFoundError`. A
`from hayes_verify import <module>` of an absent submodule raises `ImportError: cannot import
name`; the count (`1 error`) and the cause (the module absent, `test -e` printed `EXIT=1` before
the module was written) are identical.

One verbatim failing assertion per leg (the stub keeps the real answer, so the neutralised
second assertion fails; the neutral changes the real answer, so the first assertion fails):

    E       AssertionError: assert 'PROFILE_RULED_OPTION_NOT_APPROVING' is None
    E       AssertionError: assert None == 'PROFILE_RULED_OPTION_NOT_APPROVING'
    E       AssertionError: assert 'PROFILE_EMS_PIN_NOT_CONFIRMED' is None
    E       AssertionError: assert None == 'PROFILE_EMS_PIN_NOT_CONFIRMED'
    E       AssertionError: assert 'PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE' is None
    E       AssertionError: assert None == 'PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE'

## 23-04 Task 2 -- digest, fill, classes, precedence, branch, projection

2026-09-19. `test_a_profile_whose_controls_differ_from_the_ruled_digest_is_refused`,
`test_the_digest_check_is_load_bearing`,
`test_a_question_without_the_selected_rule_digest_is_refused`,
`test_a_control_or_profile_version_other_than_the_ruled_fill_is_refused`,
`test_the_version_fill_check_is_load_bearing`,
`test_root_source_classes_other_than_the_ruled_projection_are_refused`,
`test_the_source_class_check_is_load_bearing`, `test_the_refusal_precedence_is_first_match_wins`,
`test_profile_branch_is_mechanical`,
`test_the_approved_profile_projection_is_schema_valid_and_digest_equal`,
`test_every_declared_capability_control_names_a_gate_that_exists`,
`test_the_c2_approved_contract_files_are_byte_unchanged`,
`test_the_gate_module_carries_no_outcome_or_resolver_code_literal`,
`test_load_approved_profile_refuses_an_absent_or_non_strict_document`.

Every record and profile is SYNTHETIC, in memory or in a throwaway repository under `tmp_path`;
the projection item reads the committed candidate record and writes nothing.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_approval_gate.py

Plugin runs add `-s -p <plugin> -k <leg test>` with `PYTHONPATH=<scratchpad>`; the stub plugin
reads `P2304_LEG`.

| Run | Install line | Summary line | Pre-registered |
|-----|--------------|--------------|----------------|
| Precondition: collect-only | (none) | `18 tests collected in 0.17s` | `18 tests collected` |
| RED (fourteen items appended, Task 1's module unchanged) | (none) | `12 failed, 20 passed in 29.97s` | `12 failed, 20 passed` |
| GREEN (module extended) | (none) | `32 passed in 37.68s` | `32 passed` |
| `p2304_gate_stub.py`, `P2304_LEG=digest`, `-k test_the_digest_check_is_load_bearing` | `[p23-04] installed approved_profile_refusal stub (input-ignoring, always PROFILE_CONTROLS_DIGEST_NOT_AS_RULED)` | `1 failed, 31 deselected in 2.25s` | `1 failed, 31 deselected` |
| `p2304_digest_neutral.py`, same `-k` | `[p23-04] installed _digest_as_ruled neutral (accepts every digest)` | `1 failed, 31 deselected in 0.85s` | `1 failed, 31 deselected` |
| `p2304_gate_stub.py`, `P2304_LEG=version`, `-k test_the_version_fill_check_is_load_bearing` | `[p23-04] installed approved_profile_refusal stub (input-ignoring, always PROFILE_VERSION_FILL_NOT_AS_RULED)` | `1 failed, 31 deselected in 0.50s` | `1 failed, 31 deselected` |
| `p2304_version_neutral.py`, same `-k` | `[p23-04] installed _version_fill_as_ruled neutral (accepts every version)` | `1 failed, 31 deselected in 0.78s` | `1 failed, 31 deselected` |
| `p2304_gate_stub.py`, `P2304_LEG=classes`, `-k test_the_source_class_check_is_load_bearing` | `[p23-04] installed approved_profile_refusal stub (input-ignoring, always PROFILE_SOURCE_CLASSES_NOT_AS_RULED)` | `1 failed, 31 deselected in 0.96s` | `1 failed, 31 deselected` |
| `p2304_classes_neutral.py`, same `-k` | `[p23-04] installed _source_classes_as_ruled neutral (accepts every class set)` | `1 failed, 31 deselected in 0.79s` | `1 failed, 31 deselected` |

The two items that pass at RED, as pre-registered: `test_the_c2_approved_contract_files_are_byte_unchanged`
and `test_the_gate_module_carries_no_outcome_or_resolver_code_literal` (they characterise).

RED causes, one line per failing item: seven `AssertionError`s where the Task 1 module returns
`None` for a digest, fill or class defect (items 13, 14, 16, 17, 18, 19 and 20, the last at its
digest-and-version case after its pin, schema, path and option cases passed), and five
`AttributeError`s for the absent `ruled_rule_digests`, `profile_branch`,
`approved_profile_from_candidate`, `CAPABILITY_CONTROL_GATES` and `load_approved_profile`. One
verbatim:

    E       AssertionError: assert None == 'PROFILE_CONTROLS_DIGEST_NOT_AS_RULED'

One verbatim failing assertion per leg:

    E       AssertionError: assert 'PROFILE_CONTROLS_DIGEST_NOT_AS_RULED' is None
    E       AssertionError: assert None == 'PROFILE_CONTROLS_DIGEST_NOT_AS_RULED'
    E       AssertionError: assert 'PROFILE_VERSION_FILL_NOT_AS_RULED' is None
    E       AssertionError: assert None == 'PROFILE_VERSION_FILL_NOT_AS_RULED'
    E       AssertionError: assert 'PROFILE_SOURCE_CLASSES_NOT_AS_RULED' is None
    E       AssertionError: assert None == 'PROFILE_SOURCE_CLASSES_NOT_AS_RULED'

## 23-05 Task 1 -- the fallback and the approved-profile state

2026-09-19. `test_the_fallback_never_returns_pass_fail_or_not_applicable_for_any_control_and_reason`,
`test_an_authority_present_case_takes_a_different_branch`,
`test_an_unknown_reason_or_an_out_of_subset_value_raises`,
`test_the_fallback_subset_check_is_load_bearing`,
`test_the_fallback_reasons_and_outcomes_are_derived_not_retyped`,
`test_no_approved_profile_exists_unless_the_phase_23_record_approves_it`,
`test_an_approved_profile_if_present_is_the_projection_of_the_ruled_candidate`,
`test_the_approved_profile_state_check_fires_on_a_planted_profile`.

Every record and profile is SYNTHETIC, built in memory or written under `tmp_path`; the
authority-present leg runs the real resolver over a D22-08 throwaway repository under `tmp_path`.
No approved profile exists and none is written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_approval_gate.py

Plugin runs add `-s -p <plugin> -k <leg test>` with `PYTHONPATH=<scratchpad>`.

| Run | Install line | Summary line | Pre-registered |
|-----|--------------|--------------|----------------|
| Precondition: collect-only | (none) | `32 tests collected in 0.16s` | `32 tests collected` |
| RED (eight items appended, 23-04's module unchanged) | (none) | `5 failed, 35 passed in 44.14s` | `5 failed, 35 passed` |
| GREEN (module extended) | (none) | `40 passed in 46.09s` | `40 passed` |
| `p2305_fallback_stub.py`, `-k test_the_fallback_subset_check_is_load_bearing` | `[p23-05] installed outcome_when_authority_absent stub (input-ignoring, always UNSUPPORTED)` | `1 failed, 39 deselected in 0.16s` | `1 failed, 39 deselected` |
| `p2305_fallback_neutral.py`, same `-k` | `[p23-05] installed _fallback_value_allowed neutral (accepts every value)` | `1 failed, 39 deselected in 0.15s` | `1 failed, 39 deselected` |
| `p2305_state_neutral.py`, `-k test_the_approved_profile_state_check_fires_on_a_planted_profile` | `[p23-05] installed _approved_profile_state_problems neutral (reports nothing)` | `1 failed, 39 deselected in 1.12s` | `1 failed, 39 deselected` |

For item 34 the stub and the neutral check coincide (a checker whose real answer over this
repository is `[]`), so one plugin is run, as the plan states.

The three items that pass at RED, as pre-registered: items 32-34 use the test-side
`_approved_profile_state_problems` and 23-04's `profile_branch` and `load_approved_profile`; no
profile exists.

RED causes: five `AttributeError`s, one per failing item, for the absent
`UNRESOLVED_FALLBACK_OUTCOMES`, `outcome_when_authority_absent`, `AuthorityReasonUnknownError`,
`AUTHORITY_ABSENT_REASONS` and `AUTHORITY_PRESENT_REASONS`. One verbatim:

    E       AttributeError: module 'hayes_verify.demo1a_profile_approval_gate' has no attribute 'UNRESOLVED_FALLBACK_OUTCOMES'

One verbatim failing assertion per leg (the stub and the neutral both leave the `PASS` control
unrefused, so the real-answer assertion fails; the state neutral reports nothing for every
planted root):

    E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_profile_approval_gate.ProfileApprovalPreconditionError'>
    E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_profile_approval_gate.ProfileApprovalPreconditionError'>
    E       AssertionError: {'approving': [], 'empty_rule': [], 'fixture': []}

## 23-05 Task 2 -- the fallback-routing sweep

2026-09-19. `test_every_outcome_assigning_module_routes_absent_authority_through_the_fallback`,
`test_the_routing_sweep_fires_on_a_planted_bypass`, `test_the_routing_allowlist_is_the_measured_set`.

The three planted modules are written under `tmp_path` only. The flagged-before-allowlist set over
the real `demo1a_*.py` modules was re-measured by a scratch script before the tests were written:
`demo1a_contracts.py` (21 hits), `demo1a_applicability_resolution.py` (1, the literal
`NOT_APPLICABLE`), `demo1a_profile_conditions.py` (1, the literal `UNSUPPORTED`); the other seven
modules, the Phase 23 gate among them, 0. That is the planner's three.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_boundaries.py

Plugin runs add `-s -p <plugin> -k test_the_routing_sweep_fires_on_a_planted_bypass` with
`PYTHONPATH=<scratchpad>`.

| Run | Install line | Summary line | Pre-registered |
|-----|--------------|--------------|----------------|
| Precondition: collect-only | (none) | `7 tests collected in 0.23s` | `7 tests collected` |
| Real (three items appended) | (none) | `10 passed in 2.82s` | `10 passed` |
| `p2305_route_stub.py` | `[p23-05] installed _module_sources stub (ignores both arguments, returns the real declared modules' sources)` | `1 failed, 9 deselected in 0.25s` | `1 failed, 9 deselected` |
| `p2305_route_neutral.py` | `[p23-05] installed _routes_through_the_fallback neutral (every source routes)` | `1 failed, 9 deselected in 0.22s` | `1 failed, 9 deselected` |

One verbatim failing assertion per leg (the stub hands the sweep the real Phase 23 modules, whose
flagged set is the allowlisted conditions module; the neutral lets both bypasses route):

    E       AssertionError: assert ['demo1a_prof...onditions.py'] == ['planted_byp...ed_routed.py']
    E       AssertionError: assert [] == ['planted_byp...pass_name.py']

## 23-06 Task 1 -- Phase 24-27 ancestry by composition

2026-09-19. `test_a_phase_24_directory_commit_before_the_profile_ruling_is_reported`,
`test_commits_after_the_profile_ruling_are_not_reported`,
`test_a_new_demo1a_path_before_the_profile_ruling_is_reported`,
`test_a_phase_22_or_23_path_before_the_profile_ruling_is_not_reported`,
`test_the_phase_24_to_27_predicate_is_load_bearing`,
`test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`,
`test_the_profile_ancestry_module_reaches_subprocess_only_through_the_git_reader`,
`test_every_declared_capability_control_names_a_gate_that_exists`.

Every history is a throwaway repository under `tmp_path`; every ruling commit in it is SYNTHETIC
and never a developer ruling. No ruling commit of this repository is pinned. Before the tests were
written, the `demo1a_` paths at HEAD `2abee8478d` outside the Phase 20-21 set of 52 were measured
by a scratch script through the four-verb reader: fifteen, the planner's four Phase 22 paths and
eleven of the fifteen declared Phase 23 paths (the ancestry module and test file, the checkpoint
record test and the approved profile do not exist yet).

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_ancestry.py

The GREEN row adds `tests/test_demo1a_profile_boundaries.py` and
`tests/test_demo1a_phase_governance.py`. Plugin runs add `-s -p <plugin> -k
test_the_phase_24_to_27_predicate_is_load_bearing` with `PYTHONPATH=<scratchpad>`.

| Run | Install line | Summary line | Pre-registered |
|-----|--------------|--------------|----------------|
| RED (test file only, no module) | (none) | `1 error in 0.35s` | `1 error` |
| GREEN (three files) | (none) | `26 passed in 14.70s` | `26 passed` (8 + 10 + 8) |
| `p2306_anc_stub.py`, first form | `[p23-06] installed pre_profile_ruling_phase_artifact_commits stub (input-ignoring, one Phase 24 finding)` | `1 failed, 7 deselected in 1.28s` | `1 failed, 7 deselected` |
| `p2306_anc_stub.py`, final form | `[p23-06] installed pre_profile_ruling_phase_artifact_commits stub (first real answer, then input-ignoring)` | `1 failed, 7 deselected in 2.84s` | `1 failed, 7 deselected` |
| `p2306_anc_neutral.py` | `[p23-06] installed is_phase_twenty_four_to_twenty_seven_path neutral (rejects every path)` | `1 failed, 7 deselected in 3.46s` | `1 failed, 7 deselected` |

The stub's first form returned a fixed all-zero commit id, so it failed at the leg's real-answer
assertion rather than at its neutralised one; a throwaway commit id cannot be known in advance.
The final form answers its first call for real and ignores its inputs afterwards, which is the
answer the real module gives, so it fails where the leg is meant to: the neutralised walk still
reports the finding. Both runs are recorded; the figure is the same.

RED cause, verbatim:

    E   ImportError: cannot import name 'demo1a_profile_ancestry' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)

One verbatim failing assertion per leg (final stub form, then neutral):

    E       AssertionError: assert ({'commit': '...tic/a.md',)},) == ()
    E       AssertionError: assert () == ({'commit': '...tic/a.md',)},)

## 23-06 Task 2 -- the consumer sweep

2026-09-19. `test_no_demo1a_module_consumes_a_profile_except_through_the_phase_23_gate`,
`test_the_consumer_sweep_fires_on_a_planted_consumer`,
`test_the_consumer_allowlist_is_the_measured_set`,
`test_the_ancestry_module_names_the_approved_profile_path_without_consuming_it`,
`test_the_ancestry_justification_check_fires_on_a_planted_read`.

The five planted modules are written under `tmp_path` only; the planted read is an in-memory copy
of the real ancestry module's source with a read appended, never a file in `src/`.

**The measured flag set is four, not the planner's three, and the task stopped for a ruling.**
Before writing any test, the plan's own consumer predicate was applied verbatim over every real
`demo1a_*.py` by a scratch script (`e236_consumer_measure.txt`, HEAD `d4772cdac6`):
`demo1a_contracts.py` (4 hits), `demo1a_profile_approval_gate.py` (7),
`demo1a_profile_consumption_gate.py` (5) and `demo1a_profile_ancestry.py` (1 -- the
approved-profile path literal at line 90, inside the pinned fifteen-path Phase 23 set that plan
23-06's own Task 1 requires). Every other module: 0. Task 1's module is therefore flagged by Task
2's predicate, so the planner's pre-registered three-name allowlist and `13 passed` could not both
hold. Under override 13 the executor stopped and reported rather than adjust a pinned measured set.

The orchestrator's design call (explicitly NOT a developer ruling; the phase's only checkpoint
remains 23-07 Task 3, unperformed) was to allowlist the ancestry module as a fourth name **and to
make that entry earned by a test rather than asserted in a comment**: items 12 and 13 above.

Two alternatives were available and are recorded as REJECTED:

- **Fragmenting the literal in the shipped module** (`"...DEMO_1A_APPROVED_" +
  "SUPPORTED_CONTROL_PROFILE.json"`), so the AST no longer carries the token contiguously and the
  sweep never flags the module. Refused: making a shipped module slip past a standing sweep by
  spelling is exactly the defect class CLAUDE.md § Threat models exists to prevent -- prose, or
  here a spelling, that reads like a control while no control fires. It was available; it was not
  taken.
- **Dropping the approved-profile path from the pinned Phase 23 set** (fourteen). Refused on
  measurement: `test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`
  would fail the moment 23-08's approved branch commits that document.

Counts derived before any run and then measured: the boundary file 10 + 5 = **15**; the plan-end
`tests/test_demo1a_*.py` glob 1083 (HEAD `2abee8478d`) + 8 (Task 1) + 5 (Task 2) = **1096** across
**29** files.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_boundaries.py

Plugin runs add `-s -p <plugin> -k <leg test>` with `PYTHONPATH=<scratchpad>`.

| Run | Install line | Summary line | Pre-registered |
|-----|--------------|--------------|----------------|
| Precondition: collect-only | (none) | `10 tests collected in 0.17s` | `10 tests collected` |
| Real (five items appended) | (none) | `15 passed in 0.92s` | `15 passed` (derived) |
| `p2306_con_stub.py`, `-k test_the_consumer_sweep_fires_on_a_planted_consumer` | `[p23-06] installed _module_sources stub (ignores both arguments, returns the real declared modules' sources)` | `1 failed, 14 deselected in 0.25s` | `1 failed, 14 deselected` |
| `p2306_con_neutral.py`, same `-k` | `[p23-06] installed _consumes_through_the_gate neutral (every source consumes through the gate)` | `1 failed, 14 deselected in 0.21s` | `1 failed, 14 deselected` |
| `p2306_just_neutral.py`, `-k test_the_ancestry_justification_check_fires_on_a_planted_read` | `[p23-06] installed _approved_path_consumption_offences neutral (reports nothing)` | `1 failed, 14 deselected in 0.30s` | `1 failed, 14 deselected` |

For items 12 and 13 the stub and the neutral coincide -- the justification checker's real answer
over the ancestry module is `[]` -- so one plugin is run, as override 30 allows and this record
states.

One verbatim failing assertion per leg (the stub hands the sweep the real Phase 23 modules, whose
flagged-and-unallowlisted set under the stub is the ancestry and approval-gate modules; the
neutral lets every planted bypass count as gated; the justification neutral reports nothing for
the planted read):

    E       AssertionError: assert ['demo1a_prof...oval_gate.py'] == ['planted_bot...validator.py']
    E       AssertionError: assert [] == ['planted_bot...validator.py']
    E       AssertionError: []
    E       assert 0 == 2

## 23-07 Task 1 -- the record skeleton and its shape checks

Observed 2026-09-19. The test file was written before
`23-CHECKPOINT-PROFILE-REVIEW.md` existed; every one of its seven items reads the record, so
every one fails. Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_checkpoint_record.py

The runner's own final summary line:

    7 failed in 0.43s

The seven failing ids, in the runner's own order:

    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_checkpoint_record_names_the_seven_pinned_items_exactly_once_in_order
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_every_item_has_exactly_one_developer_ruling_section
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_every_ruling_section_is_unruled_or_carries_verbatim_provenance
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_record_shape_check_fires_on_a_ruling_without_provenance
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_record_shape_check_accepts_a_fully_ruled_variant
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_consumption_gate_reads_exactly_the_unruled_items_as_not_yet_ruled
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_gate_parser_and_the_record_parser_agree_on_every_item

One failing assertion verbatim, from the first item:

    E       FileNotFoundError: [Errno 2] No such file or directory: 'C:\temp\standars\hayes-verify\.planning\phases\23-supported-control-profile-its-approval-gate\23-CHECKPOINT-PROFILE-REVIEW.md'

After the skeleton was written, the same command with
`tests/test_demo1a_phase23_governance.py` reads `17 passed in 0.26s` (7 + 10), and the plan's
second verify prints, over the committed skeleton:

    (7, ['RULING_SECTION_NOT_YET_RULED'], [], 'PROFILE_NOT_APPROVED')
    EXIT=0

No selection exists in the skeleton: the executor wrote none.

## 23-07 Task 2 -- the review packet and its fidelity checks

Observed 2026-09-19. The six packet items were appended before `23-REVIEW-PACKET.md` existed;
all six read the packet, and Task 1's seven items still pass. Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_checkpoint_record.py

The runner's own final summary line:

    6 failed, 7 passed in 0.36s

The six failing ids, in the runner's own order:

    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_review_packet_presents_every_item_with_its_question_and_options_verbatim
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_review_packet_lists_every_rule_with_its_members_and_digest
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_review_packet_names_every_blocking_condition_of_every_excluded_control
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_review_packet_places_the_demo0_crosscheck_beside_the_map_as_a_crosscheck_only
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_review_packet_records_every_considered_origin_main_row_and_draws_on_none
    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row

One failing assertion verbatim:

    E       FileNotFoundError: [Errno 2] No such file or directory: 'C:\temp\standars\hayes-verify\.planning\phases\23-supported-control-profile-its-approval-gate\23-REVIEW-PACKET.md'

### The observed leg (override 30)

Stub and neutral coincide for item 13 -- the real `_packet_fidelity_problems` returns `[]` on a
faithful packet -- so one plugin was run, as override 30 allows, and this section says so.
`p2307_packet_neutral.py` rebinds the collected module's `_packet_fidelity_problems` to an
input-ignoring function returning `[]`. Command:

    PYTHONPATH="$S" ./.venv/Scripts/python.exe -m pytest -q -s \
        -p tests.aa4_suite_netblock -p p2307_packet_neutral \
        tests/test_demo1a_profile_checkpoint_record.py \
        -k test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row

Its install line and the runner's own final summary line:

    [p23-07] installed neutral _packet_fidelity_problems in test_demo1a_profile_checkpoint_record
    1 failed, 12 deselected in 0.21s

So item 13 is not vacuous: with the checker neutralised, the four tampered packets stop being
reported and the item fails.

### Green, and two scoping corrections made before it

After the packet was generated, the same two-file command reads `23 passed in 0.39s` (13 + 10).

Two corrections were made to item 13 between RED and green, and neither weakens it. The dropped
member and the shortened blocking row were originally replaced over the whole packet with
`count=1`, which tampered with R1's and R0's earlier copies of the same line rather than with R2's
and R1's own. Both replacements are now scoped to the rule's own block, so the tamper lands where
the assertion looks.

### Disclosed substitution (hard rule 2)

`23-07-PLAN.md` line 303 names the candidate record's field `applicability_statement`. Plan 23-03
had already renamed that field, and the committed
`docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json` carries `applicability_fact`. The packet quotes
`applicability_fact` and says so in § The condition map at the pin. `applicability_state` is a
banned identifier token (override 36) and appears nowhere in either written file.

## 23-08 Task 1 -- the ruling commit, the live ancestry walk, the outcome record

Date: 2026-09-19. Executor: gsd-executor for plan 23-08, HEAD `29a4a807e8` before the task (the
test repair commit; see § The repair that preceded this task below).

Three items were added before `23-RULING-OUTCOME.md` existed:
`tests/test_demo1a_profile_ancestry.py::test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record`,
`::test_no_phase_24_to_27_artifact_predates_the_profile_ruling`, and
`tests/test_demo1a_profile_checkpoint_record.py::test_the_ruling_outcome_record_matches_the_mechanical_branch`.
The two ancestry items characterise this repository's real history and were expected to pass at
once; only the outcome-record item was expected to fail, because the document it reads did not
exist yet.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_ancestry.py tests/test_demo1a_profile_checkpoint_record.py

The runner's own summary line (pre-registered `1 failed, 23 passed`):

    1 failed, 23 passed in 82.23s (0:01:22)

The one failing item, verbatim:

    FAILED tests/test_demo1a_profile_checkpoint_record.py::test_the_ruling_outcome_record_matches_the_mechanical_branch

and its failing line, verbatim:

    E       FileNotFoundError: [Errno 2] No such file or directory: 'C:\temp\standars\hayes-verify\.planning\phases\23-supported-control-profile-its-approval-gate\23-RULING-OUTCOME.md'

No scratch plugin was needed. Neither new ancestry item is a `*_is_load_bearing` leg, and neither
claims non-vacuity from its own result: the pin item asserts three independently measured facts
(selections present at the commit, seven unruled sections at its first parent, a diff of exactly
the record), and the live walk's non-vacuity rests on the five throwaway histories in the same
file, four of which report findings from the same walker.

### Green

After `23-RULING-OUTCOME.md` was written, the same two-file command reads:

    24 passed in 79.00s (0:01:19)

### The repair that preceded this task

Two checks in `tests/test_demo1a_profile_checkpoint_record.py` pinned the pre-ruling state and
failed by construction once the developer's ruling was committed at `3c8e899f0c`. Measured per
file at HEAD `d92fe0d41f`, before any edit:

    2 failed, 11 passed in 0.25s

failing exactly
`::test_the_consumption_gate_reads_exactly_the_unruled_items_as_not_yet_ruled` and
`::test_the_gate_parser_and_the_record_parser_agree_on_every_item`, and no others, with these two
assertions verbatim:

    E       AssertionError: assert () == ('M2',)
    E       AssertionError: assert 'PROFILE_APPROVED' == 'PROFILE_NOT_APPROVED'

`23-07-PLAN.md` line 27 claims every check in that file holds before and after the ruling. Two did
not. **The defect was in the test code, not in the record**, and the record was not touched:
`git diff --quiet` over `23-CHECKPOINT-PROFILE-REVIEW.md` printed `EXIT=0` before and after the
repair, and the repair commit `29a4a807e8`'s `git show --name-status` lists only the test file.

- `_ruled_variant`'s `unrule` argument now **writes** `NOT YET RULED` into the named item instead
  of skipping it. Skipping left the item unruled only because the record was unruled; against the
  ruled record it left the item ruled, so `_unruled_item_ids` returned `()`.
- `_selected_options` and `_branch_from_record` were added: this module's own verbatim reading of
  each item's label, and its own mechanical derivation of the branch from the pinned sets. Item 7
  now compares `gate.profile_branch` against that derivation instead of asserting the constant
  `PROFILE_NOT_APPROVED`, and four in-memory legs prove the derivation reaches all three branches,
  so it is not a constant either.

After the repair the file reads `13 passed in 0.50s`.

## 23-08 Task 2 -- the branch acted on

Date: 2026-09-19. Executor: gsd-executor for plan 23-08, HEAD `8832ef6831` before the task.

**The branch is PROFILE_APPROVED**, derived in Task 1 from the committed record and recorded in
`23-RULING-OUTCOME.md`. That branch, and only that branch, authorises a profile, so the two new
items were run first with `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` still
absent (`test -e` printed `EXIT=1` immediately before).

Items added: `::test_the_profile_on_disk_matches_the_committed_branch` and
`::test_the_profile_on_disk_check_fires_on_a_planted_mismatch`, with the test-side checker
`_profile_on_disk_problems(root, record_text, candidate)`.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_checkpoint_record.py

The runner's own summary line (pre-registered `1 failed, 15 passed`):

    1 failed, 15 passed in 0.52s

The failing assertion, verbatim:

    >       assert _profile_on_disk_problems(REPO_ROOT, record, candidate) == []
    E       AssertionError: assert ['PROFILE_ABS...ILE_APPROVED'] == []
    E
    E         Left contains one more item: 'PROFILE_ABSENT_ON_PROFILE_APPROVED'

The planted-mismatch item passed in the same run, as it must: its four roots are built under
`tmp_path` and do not depend on this repository's own profile path. Its plants are the four
directions the checker has to fire in -- an approving record with no profile, a non-approving
record beside a planted profile, an approving record beside another rule's projection, and an
approving record beside a profile citing another commit -- so the checker's non-vacuity does not
rest on the repository's own state at any moment.

No scratch plugin was run for either item. Neither is a `*_is_load_bearing` leg, and neither
claims anything from a clean result alone: the first is paired with the four plants above, and the
planted legs assert an exact problem list, not merely a non-empty one.

### Green

The profile was then written by the scratch projection script `p2308_write_profile.py` in the
session scratchpad (never in this repository), which printed its own derivation:

    BRANCH PROFILE_APPROVED
    M2 SELECTION 'R1: 21 controls' RULE R1
    APPROVED_ON 2026-09-19
    CONTROLS 21 DIGEST fc4ba0cc30bd509127f917e77bc855f39874b0a4ab529d2ac8ed8a83aa6f51ff
    CANDIDATE DIGEST fc4ba0cc30bd509127f917e77bc855f39874b0a4ab529d2ac8ed8a83aa6f51ff
    WROTE C:/temp/standars/hayes-verify/docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json 8107 bytes

The same command then reads:

    16 passed in 1.03s

and, after one line was reflowed to clear an E501 the first form tripped, the identical run reads:

    16 passed in 1.06s

The Phase 23 approval-gate file, over the now-present profile:

    40 passed in 46.47s

### Disclosed substitution (override 13)

`23-08-PLAN.md` Task 2 pins the approval date's pattern as `on ([0-9]{4}-[0-9]{2}-[0-9]{2});` --
a semicolon immediately after the date, which is the shape `23-07-PLAN.md`'s own template
proposed for the provenance line. The committed record's provenance lines are worded differently:

    **Provenance:** asked and answered on 2026-09-19 through the orchestrator's own AskUserQuestion call in the main session; not relayed through any subagent; recorded verbatim, with no paraphrase, normalisation or translation.

The pinned pattern therefore matches nothing at all in the committed record. Measured, not fitted:
the date is read at a word boundary instead (`\bon (<date>)\b`), in the script and in
`_approved_on_from_record`, and both refuse rather than default when the item carries other than
exactly one provenance line or that line carries other than exactly one date. **The record was not
edited**, and no date was supplied from anywhere but the record: `git diff --quiet` over
`23-CHECKPOINT-PROFILE-REVIEW.md` printed `EXIT=0` before and after this task.

## 23-09 Task 1 -- the ruling record's commit, pinned

**Date:** 2026-09-20. **Plan:** 23-09, gap closure for `23-REVIEW.md` CR-01. **HEAD at the run:**
`f2f49cc0409fd6641afef387f56cabd4de76e8d7`.

Two items were appended to `tests/test_demo1a_profile_approval_gate.py` before
`PROFILE_RULING_RECORD_COMMIT`, `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT` or
`_record_commit_is_the_ruled_commit` existed anywhere in
`src/hayes_verify/demo1a_profile_approval_gate.py`:
`test_a_profile_citing_a_later_commit_of_the_same_record_is_refused` and
`test_the_ruling_commit_check_is_load_bearing`. Neither uses `_consumable_case`: both run against
this repository and its real committed profile, which is what makes them proof that the check
fires rather than proof that a synthetic fixture was built to fit it.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_approval_gate.py

The runner's own summary line:

    2 failed, 40 passed in 45.02s

Forty-two collected; the forty pre-existing items are untouched by this RED.

### The failing assertions, verbatim

`::test_a_profile_citing_a_later_commit_of_the_same_record_is_refused` fails on the pin's absence
from the module -- the whole of CR-01 in one line:

    >       assert profile["approval"]["ruling_record"]["commit"] == gate.PROFILE_RULING_RECORD_COMMIT
                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'hayes_verify.demo1a_profile_approval_gate' has no attribute 'PROFILE_RULING_RECORD_COMMIT'

`::test_the_ruling_commit_check_is_load_bearing` fails one step further in, and its failure **is**
the defect reproduced: the committed profile with its cited commit replaced by HEAD is consumed
today, refusal `None`.

    >       assert (
                gate.approved_profile_refusal(later, repository_root=REPO_ROOT, reachable_from=head)
                == _RULING_COMMIT_CODE
            )
    E       AssertionError: assert None == 'PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT'

### Scratch plugins (override 30)

None were needed for this RED. Override 30 requires a plugin run where a leg's real answer and its
neutralised answer coincide; here they do not. The load-bearing leg's two observations are made in
one process by `monkeypatch.setattr(gate, "_record_commit_is_the_ruled_commit", ..., raising=True)`
against the real module, with the un-neutralised refusal asserted first, and the RED above records
that same leg failing before the predicate exists at all.

### Measured divergence from the pre-registered green, and what caused it (override 13)

`23-09-PLAN.md` Task 1 part B enumerates the helper's call sites as **22 calls across 17 test
functions**, which is correct and was reproduced here with `ast` before the run: 17 functions, 22
calls, six already carrying `monkeypatch` and eleven gaining it, the two multi-call functions being
`::test_root_source_classes_other_than_the_ruled_projection_are_refused` (3) and
`::test_the_refusal_precedence_is_first_match_wins` (4). All 22 were rewired, and parts A and C
were applied exactly as written. The first green run then read, **measured, not fitted**:

    1 failed, 41 passed in 43.63s

with the one failure:

    >           assert _refusal(profile, repo, commit) == _DIGEST_CODE, name
    E           AssertionError: other_rule
    E           assert 'PROFILE_RULI..._RULED_COMMIT' == 'PROFILE_CONT..._NOT_AS_RULED'
    E
    E             - PROFILE_CONTROLS_DIGEST_NOT_AS_RULED
    E             + PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT

The cause is an enumeration gap in the plan, not in the fix. The item
`::test_a_question_without_the_selected_rule_digest_is_refused` is a twenty-third SYNTHETIC
deployment that does **not** come through `_consumable_case`: it needs a different record text
per case, so it calls
`_committed_record_repo` and `_synthetic_profile` directly and then asserts the digest code. With
the commit check armed against the real pin, the new code fires first, exactly as designed. The
plan's own `<behavior>` clause -- "Every synthetic case in the file reaches the refusal it reached
before, because a synthetic deployment's ruling commit is its own throwaway commit" -- is what that
case now satisfies: the pin is rebound to each case's own throwaway commit inside the loop, by the
same `monkeypatch.setattr(..., raising=True)` mechanism `_consumable_case` uses. An `ast` sweep
confirms this was the only `_refusal` caller outside the 17 rewired functions.

**This is a widening of the rewiring, never a weakening of the check.** The three items that arm
the real pin are untouched, and they are the only proof the check fires:
`::test_a_profile_citing_a_later_commit_of_the_same_record_is_refused`,
`::test_the_ruling_commit_check_is_load_bearing`, and the path-and-commit leg of
`::test_the_refusal_precedence_is_first_match_wins`. No record, no profile and no ruling was edited
to make anything green. After the twenty-third rebinding the same command reads:

    42 passed in 47.24s

which is the plan's pre-registered figure, reached by one disclosed deviation rather than by
fitting.

## 23-09 Task 2 -- the first-ruled-version check, asserted

**Date:** 2026-09-20. **Plan:** 23-09, gap closure for `23-REVIEW.md` IN-04. **HEAD at the run:**
`3ea6b00d16` (Task 1's commit).

IN-04 is CR-01's verification, weakened:
`::test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record` asserted
`any(label is not None for label in selections.values())` -- one ruled item satisfies it -- under a
name claiming the commit is the *first ruled version* of the record, and carried a comment
asserting that a history-listing command "lists exactly two commits", which nothing checked.

Two items were appended to `tests/test_demo1a_profile_ancestry.py` whose bodies call
`_first_ruled_version_problems`, which did not exist:
`::test_the_first_ruled_version_check_fires_on_a_planted_partial_ruling` and
`::test_the_first_ruled_version_check_is_load_bearing`. The measurement gatherer
`_measured_first_ruled_version_inputs` was appended with them, so that the RED fails on the absent
**check** rather than on absent scaffolding.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_ancestry.py

The runner's own summary line:

    2 failed, 10 passed in 86.68s (0:01:26)

Twelve collected. Both new items fail inside a test body, so this is a failure and not a
collection error -- which is what the plan pre-registered.

### The failing assertion, verbatim

    >       assert _first_ruled_version_problems(**_measured_first_ruled_version_inputs()) == []
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       NameError: name '_first_ruled_version_problems' is not defined

    tests\test_demo1a_profile_ancestry.py:403: NameError

### Scratch plugins (override 30)

None were needed. The load-bearing leg's real answer is `[]` and its neutralised answer is
non-empty, so the two do not coincide; override 30's clause for that case applies, and the leg
makes both observations in one process with
`monkeypatch.setattr(approval_gate, "ruled_options", ..., raising=True)` against the real module.
The RED above records the same leg failing before the check exists at all.

### Disclosed strengthening

`23-09-PLAN.md` Task 2's `<behavior>` names four planted legs and part A declares **five** problem
constants. A declared constant with no leg that fires it is the shape CLAUDE.md Section Threat
models forbids, so all five are planted, each asserting an exact one-element problem list. This
adds legs inside one existing test function; it adds no test item and changes no pre-registered
count.

## 23-10 Task 1 -- condition 2 refuses an unrecognised token

**Date:** 2026-09-20. **Plan:** 23-10, gap closure for `23-REVIEW.md` CR-02. **HEAD at the run:**
`23acbdaa4f` (plan 23-09's last commit).

`_condition_two` derived its status by negating a single token, so every applicability value that
was not `APPLICABILITY_UNRESOLVED` -- recognised or not -- read as `DEMONSTRATED`, the
authority-present claim, and `owner_for` returns before its reason closure on that branch, so the
reason was never checked there either. Measured independently by the orchestrator at
`23acbdaa4f` and by the planner at `59d381ec42`, calling the module's own function over a record
carrying `EMS_CONTROL_ENTRY_ABSENT`: `SOMETHING_ELSE_ENTIRELY`, the empty string,
`applicability_unresolved`, `APPLICABLE` and `NOT_APPLICABLE` all returned `DEMONSTRATED`, and
only `APPLICABILITY_UNRESOLVED` returned `NOT_DEMONSTRATED`.

Three items were appended to `tests/test_demo1a_profile_conditions.py`:
`::test_an_unknown_resolver_applicability_token_raises_rather_than_reading_demonstrated`,
`::test_a_resolved_applicability_with_a_non_resolving_reason_raises` and
`::test_the_condition_two_vocabulary_check_is_load_bearing`. All three are synthetic and reach the
module through the module object.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_conditions.py

The runner's own summary line:

    3 failed, 35 passed in 28.95s

Thirty-eight collected, which is what the plan pre-registered. All three fail inside a test body,
so these are failures and not collection errors.

### The failing assertion, verbatim

    def test_an_unknown_resolver_applicability_token_raises_rather_than_reading_demonstrated() -> None:
    ...
        for token in _UNRECOGNISED_APPLICABILITIES:
            record = _resolver_record("EMS-CTRL-901", applicability=token, code=_NON_RESOLVING_CODE)
    >       with pytest.raises(conditions.ProfileConditionError) as caught:
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_profile_conditions.ProfileConditionError'>

    tests\test_demo1a_profile_conditions.py:1229: Failed

### Scratch plugins (override 30)

Both were run, each selecting only the leg with
`-k test_the_condition_two_vocabulary_check_is_load_bearing`, loaded with `PYTHONPATH="$S"`, after
the fix was in place. The leg failed under each.

One: the entry point the leg exercises, rebound to an input-ignoring function returning the answer
the real module gives for the leg's first observation -- a refusal.

    PYTHONPATH="$S" ./.venv/Scripts/python.exe -m pytest -q -s -p tests.aa4_suite_netblock -p p2310_t1_entry -k test_the_condition_two_vocabulary_check_is_load_bearing tests/test_demo1a_profile_conditions.py

    [p23-10] installed an input-ignoring _condition_two that always refuses
    1 failed, 37 deselected in 0.11s

It fails inside the plugin's own raiser, at the leg's second observation:

    C:\...\scratchpad\p2310_t1_entry.py:13: ProfileConditionError

Two: the leg's predicate, rebound to its neutralised form for the whole process.

    PYTHONPATH="$S" ./.venv/Scripts/python.exe -m pytest -q -s -p tests.aa4_suite_netblock -p p2310_t1_predicate -k test_the_condition_two_vocabulary_check_is_load_bearing tests/test_demo1a_profile_conditions.py

    [p23-10] installed a neutralised _applicability_recognised that accepts everything
    1 failed, 37 deselected in 0.23s

It fails at the leg's first observation, which is the `pytest.raises` block:

    tests\test_demo1a_profile_conditions.py:1314: Failed

### Disclosed design choice

The leg requires that, with the vocabulary predicate neutralised, an unrecognised token reads
`DEMONSTRATED` again -- today's behaviour. That holds only if the resolved branch is the
*complement* of the unresolved token within the declared vocabulary rather than a direct test of
`_RESOLVED_APPLICABILITIES`; with a direct membership test, a neutralised vocabulary check would
send an unrecognised token to `NOT_DEMONSTRATED` and the leg would observe nothing. Both frozensets
are declared as the plan requires and both are used: `_UNRESOLVED_APPLICABILITIES` is derived as
`frozenset(EXPECTED_APPLICABILITY_VOCABULARY) - _RESOLVED_APPLICABILITIES`, so nothing is retyped
and a token added to the resolver's vocabulary lands in exactly one of the two sets. The reason is
recorded in a comment beside `_condition_two`.

The leg's record deliberately carries `RESOLVED_APPLICABLE` rather than `EMS_CONTROL_ENTRY_ABSENT`,
so the vocabulary check is the only gate between it and the authority-present branch and the leg
isolates that one check.

## 23-10 Task 2 -- the row-owner invariant and the pinned rule texts

**Date:** 2026-09-20. **Plan:** 23-10, gap closure for `23-REVIEW.md` WR-05. **HEAD at the runs:**
`6fdfacbe35` (Task 1's commit).

`_rule_one` and `_rule_three` pair their own predicate with `_not_demonstrated_owned`; `_rule_four`
does not, so an **unowned** blocking cell satisfied it vacuously and R4 admitted a control carrying
a gap nobody is responsible for. Reproduced in `23-REVIEW.md` over a hand-built row whose condition
4 is `NOT_DEMONSTRATED` with owner `None`: `R4 -> ('EMS-CTRL-901',)` where `R1 -> ()` and
`R3 -> ()`. The remedy here is a row invariant at the boundary every rule passes through, not a
rule rewrite: `MEMBERSHIP_RULE_TEXT` is quoted verbatim in the committed candidate record and in
`23-REVIEW-PACKET.md`, and override 39 freezes both.

Two items were appended to `tests/test_demo1a_profile_conditions.py` --
`::test_a_row_whose_blocking_cell_has_no_owner_is_refused_by_every_rule` and
`::test_the_row_owner_invariant_is_load_bearing` -- whose bodies call `row_owner_problems` and
`_require_owned_row`, neither of which existed.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_conditions.py

The runner's own summary line:

    2 failed, 38 passed in 30.43s

Forty collected, which is what the plan pre-registered.

### The failing assertion, verbatim

    >   assert conditions.row_owner_problems(unowned) == [
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            f"{conditions.UNOWNED_BLOCKING_CONDITION}: {_UNOWNED_ROW_ID} condition 4"
        ]
    E       AttributeError: module 'hayes_verify.demo1a_profile_conditions' has no attribute 'row_owner_problems'

    tests\test_demo1a_profile_conditions.py:1379: AttributeError

### The rule-text pin

One item was appended to `tests/test_demo1a_profile_records.py`,
`::test_the_membership_rule_texts_are_the_texts_the_candidate_record_carries`. It is written around
`_rule_text_problems`, a helper that did not exist anywhere in the tree, **because a naive form has
no RED**: `tests/test_demo1a_profile_records.py:172` already asserts the record's rule ids equal
`tuple(sorted(conditions.MEMBERSHIP_RULES))` and `:185` already asserts
`entry["text"] == conditions.MEMBERSHIP_RULE_TEXT[rule]` inside the loop over all six rules, and
nothing in this plan touches `MEMBERSHIP_RULE_TEXT`. An item restating those would have passed on
sight. Both existing assertions are left exactly as they are.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_records.py

The runner's own summary line:

    1 failed, 16 passed in 23.63s

Seventeen collected, which is what the plan pre-registered. The failing assertion, verbatim:

            candidate = _load_record(CANDIDATE_PATH)
    >       assert _rule_text_problems(candidate) == []
                   ^^^^^^^^^^^^^^^^^^^
    E       NameError: name '_rule_text_problems' is not defined

    tests\test_demo1a_profile_records.py:595: NameError

### Scratch plugins (override 30)

Both were run against
`-k test_the_row_owner_invariant_is_load_bearing`, loaded with `PYTHONPATH="$S"`, after the
invariant was in place. The leg failed under each.

One: the entry point the leg exercises, rebound to an input-ignoring refusal -- the answer the real
module gives for the leg's first observation.

    PYTHONPATH="$S" ./.venv/Scripts/python.exe -m pytest -q -s -p tests.aa4_suite_netblock -p p2310_t2_entry -k test_the_row_owner_invariant_is_load_bearing tests/test_demo1a_profile_conditions.py

    [p23-10] installed an input-ignoring candidate_control_ids that always refuses
    1 failed, 39 deselected in 0.29s

It fails inside the plugin's own raiser, at the leg's second observation:

    C:\...\scratchpad\p2310_t2_entry.py:12: ProfileConditionError

Two: the leg's predicate, rebound to its neutralised form for the whole process.

    PYTHONPATH="$S" ./.venv/Scripts/python.exe -m pytest -q -s -p tests.aa4_suite_netblock -p p2310_t2_predicate -k test_the_row_owner_invariant_is_load_bearing tests/test_demo1a_profile_conditions.py

    [p23-10] installed a neutralised _require_owned_row that checks nothing
    1 failed, 39 deselected in 0.11s

It fails at the leg's first observation, the `pytest.raises` block:

    tests\test_demo1a_profile_conditions.py:1436: Failed

### Every declared constant has a leg that fires it

Four constants are declared across the two helpers, and each has a leg asserting an exact
problem list rather than merely that something was reported:

- `UNOWNED_BLOCKING_CONDITION` -- a blocking cell with owner `None`, and again with an owner
  outside `CONDITION_OWNERS`; each a one-element list.
- `OWNER_NOT_A_SCALAR` -- a list-valued owner on a **DEMONSTRATED** cell; a one-element list,
  because the first check filters on `status != DEMONSTRATED` and cannot see it. A list-valued
  owner on a blocking cell fires both, and is asserted as the exact two-element list.
- `RULE_TEXT_DIFFERS` -- one rule's `text` reworded in memory; a one-element list.
- `RULE_ID_ON_ONE_SIDE_ONLY` -- one rule id dropped in memory; a one-element list.

No file on disk is planted by any of them.

### Disclosed behaviour change, wider than either remedy the review offered

`_require_owned_row` **raises** where `excluded_controls` would previously have reported the
unowned row among the excluded, so a `candidate_record` built over such a map aborts rather than
quietly excluding one control. That is the fail-closed direction and it is unreachable on real
data -- `_with_owner` gives every non-DEMONSTRATED cell an owner, and the committed records
regenerate byte-identical -- but it is a behaviour change a reader should not have to discover
from the diff.

## 23-11 Task 1 -- the profile's identity and its approval date, bound

**Date:** 2026-09-20. **Plan:** 23-11, gap closure for `23-REVIEW.md` WR-01. **HEAD at the run:**
`c687fadf403f38f596c0172746dda596753c2f5f`.

Four items were appended to `tests/test_demo1a_profile_approval_gate.py` before
`PROFILE_ID_NOT_AS_RULED`, `PROFILE_APPROVED_ON_NOT_AS_RULED`, `approved_on_from_record`,
`_profile_id_as_ruled` or `_approved_on_as_ruled` existed anywhere in
`src/hayes_verify/demo1a_profile_approval_gate.py`:
`test_a_profile_id_other_than_the_ruled_one_is_refused`,
`test_the_profile_id_check_is_load_bearing`,
`test_an_approved_on_other_than_the_record_date_is_refused` and
`test_the_approved_on_check_is_load_bearing`. The first, second and fourth run against THIS
repository and its real committed profile; the third does too for its date legs, and uses three
SYNTHETIC records in throwaway repositories under `tmp_path` for the malformed-provenance legs.
The developer's own record is read and never edited (override 39).

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_approval_gate.py

The runner's own summary line:

    4 failed, 42 passed in 49.35s

Forty-six collected; the forty-two pre-existing items are untouched by this RED.

### The record's own date, measured before anything was written (override 13)

The action required this measurement first, through the gate's own `_ruling_record_text` path at
`PROFILE_RULING_RECORD_COMMIT`, and it was made before a line of the fix was written. The M2
section's ruling body, exactly as the module's `_item_sections` and `_ruling_spans` return it
(seven lines, indices 0-6):

    0|
    1|**Option selected (verbatim):** "R1: 21 controls"
    2|
    3|**Free-text notes (verbatim):** none
    4|
    5|**Provenance:** asked and answered on 2026-09-19 through the orchestrator's own AskUserQuestion call in the main session; not relayed through any subagent; recorded verbatim, with no paraphrase, normalisation or translation.
    6|

Lines in that body beginning `**Provenance:** `: **1**. Dates in that line at the word boundary
after the word `on`: **`['2026-09-19']`**, exactly one.

**The two parsers agree, so no decision was needed.** The concern the action names -- that a
module-side reader built on `_ruling_spans` might see zero provenance lines where the test-side
`_approved_on_from_record` sees one -- was measured and did not arise. The test-side reading
(`_ruling_sections` plus `_PROVENANCE_LINE_RE`) and the module-side reading (`_item_sections`,
`_ruling_spans` and the `**Provenance:** ` prefix) return the **same single line**, and the
test-side `_approved_on_from_record` returned `2026-09-19` before the delegation was written.

Measured beside it: the committed profile's `profile_id` is `PROFILE-demo1a-supported-controls`
and the module's `PROFILE_ID` is the same string; the committed profile's `approval.approved_on`
is `2026-09-19`; the record carries seven provenance lines in all, every one of them the identical
text quoted above. The record's date and the profile's claim therefore already agreed, and this
task is a tightening that leaves the committed profile passing -- confirmed after the fix, refusal
`None`.

The module reader uses the `**Provenance:** ` prefix rather than the test tree's
`.*AskUserQuestion.*` pattern, deliberately: the SYNTHETIC records in the gate's test file carry a
provenance line that is explicitly *not* a developer ruling and must never mention
`AskUserQuestion`. Over the real record the two agree, which is what the measurement above shows.

### The failing assertions, verbatim

`::test_a_profile_id_other_than_the_ruled_one_is_refused` fails on the code's absence from the
module:

    >               == gate.PROFILE_ID_NOT_AS_RULED
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E           AttributeError: module 'hayes_verify.demo1a_profile_approval_gate' has no attribute 'PROFILE_ID_NOT_AS_RULED'. Did you mean: 'PROFILE_NOT_APPROVED'?

`::test_the_profile_id_check_is_load_bearing` fails one step further in, and its failure **is** the
first half of WR-01 reproduced: the committed profile with another `profile_id` is consumed today.

    >       assert (
                gate.approved_profile_refusal(document, repository_root=REPO_ROOT, reachable_from=head)
                == _PROFILE_ID_CODE
            )
    E       AssertionError: assert None == 'PROFILE_ID_NOT_AS_RULED'

`::test_an_approved_on_other_than_the_record_date_is_refused` fails on the reader's absence:

    >       assert gate.approved_on_from_record(record_text) == profile["approval"]["approved_on"]
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'hayes_verify.demo1a_profile_approval_gate' has no attribute 'approved_on_from_record'

`::test_the_approved_on_check_is_load_bearing` is the second half of WR-01 reproduced: a profile
claiming `1999-01-01`, a date long before the ruling commit, is consumed today.

    E       AssertionError: assert None == 'PROFILE_APPROVED_ON_NOT_AS_RULED'

### Scratch plugins (override 30)

Three runs, against the finished module, each loaded with `PYTHONPATH="$S"` and `-p <plugin>` and
scoped to the leg under observation with `-k`. Every run prints its install line first.

**One.** `p2311_entry_id.py` rebinds the entry point `::test_the_profile_id_check_is_load_bearing`
exercises to an input-ignoring function returning the answer the real module gives:

    [p23-11] installed input-ignoring approved_profile_refusal -> PROFILE_ID_NOT_AS_RULED
    E       AssertionError: assert 'PROFILE_ID_NOT_AS_RULED' is None
    1 failed, 45 deselected in 0.16s

The leg's second assertion -- the one that observes the neutralised predicate change the module's
own output -- can no longer be satisfied by a constant, which is what makes the first assertion
non-vacuous.

**Two.** `p2311_entry_date.py`, the same for `::test_the_approved_on_check_is_load_bearing`:

    [p23-11] installed input-ignoring approved_profile_refusal -> PROFILE_APPROVED_ON_NOT_AS_RULED
    1 failed, 45 deselected in 0.26s

**Three.** `p2311_neutral.py` installs both predicates in their neutralised form before any test
runs, so each leg fails on its FIRST assertion -- the check it is about is already gone:

    [p23-11] installed neutralised _profile_id_as_ruled and _approved_on_as_ruled
    E       AssertionError: assert None == 'PROFILE_ID_NOT_AS_RULED'
    E       AssertionError: assert None == 'PROFILE_APPROVED_ON_NOT_AS_RULED'
    2 failed, 44 deselected in 0.87s

The two plugin families do not coincide here: the real answer is a refusal code and the
neutralised answer is `None`, so both were run rather than one.

### Green, and the figures measured with it

    46 passed in 56.55s

for `tests/test_demo1a_profile_approval_gate.py`, and

    16 passed in 2.12s

for `tests/test_demo1a_profile_checkpoint_record.py`, whose `_approved_on_from_record` is now a
thin delegate to the module's `approved_on_from_record` and whose item count is unchanged. The
DEMO-0 regression of override 36 reads

    1133 passed in 1808.05s (0:30:08)

and the line-length gate reads the carried `1 failed, 7 passed`, its `arrived:` naming only
`src/hayes_verify/demo1a_reconciliation.py` (override 25).

### One pre-registered figure reached a step earlier than the plan places it (override 13)

`23-11-PLAN.md` Task 2 part B moves `::test_the_refusal_precedence_is_first_match_wins`'s literal
tuple of code names from nine entries to eleven. That literal had to gain the two codes in **Task
1**, not Task 2: Task 1 inserts both codes into `APPROVAL_GATE_REFUSAL_CODES`, so the first green
run of Task 1 read, measured and not fitted,

    1 failed, 45 passed in 53.50s

with the one failure the literal tuple's own:

    E         At index 5 diff: 'PROFILE_ID_NOT_AS_RULED' != 'PROFILE_RULED_OPTION_NOT_APPROVING'

The literal was extended to the eleven the plan pre-registers, in their chain positions, and the
run then read `46 passed`. It remains a literal -- it is the human-readable statement of the order
and must not become a tautology -- and Task 2's requirement that it compare against the *derived*
tuple is met there, when the derivation lands. Nothing was weakened: the same eleven names in the
same order are what Task 2's plan text asks for.

## 23-11 Task 2 -- one declared order, enforced

**Date:** 2026-09-20. **Plan:** 23-11, gap closure for `23-REVIEW.md` IN-01. **HEAD at the run:**
`f840b3a7c5` (Task 1's commit).

Two items were appended to `tests/test_demo1a_profile_approval_gate.py` before `_APPROVAL_CHECKS`
existed anywhere in `src/hayes_verify/demo1a_profile_approval_gate.py`:
`test_the_declared_refusal_order_is_the_enforced_order` and
`test_the_derived_chain_is_load_bearing`.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_approval_gate.py

The runner's own summary line:

    2 failed, 46 passed in 57.78s

Forty-eight collected; the forty-six items Task 1 left are untouched by this RED.

### The failing assertion, verbatim

Both items fail on the declaration's absence -- which is IN-01 itself: there was no single ordered
list, only an `if` chain and a hand-written tuple that nothing read.

    >       chain_codes = tuple(code for code, _name in gate._APPROVAL_CHECKS)
                                                        ^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'hayes_verify.demo1a_profile_approval_gate' has no attribute '_APPROVAL_CHECKS'

### Scratch plugins (override 30)

Two runs against the finished module, each loaded with `PYTHONPATH="$S"` and `-p <plugin>`.

**One.** `p2311_t2_entry.py` rebinds the entry point to an input-ignoring function returning the
answer the real module gives for the doubly-wrong profile:

    [p23-11] installed input-ignoring approved_profile_refusal -> PROFILE_ID_NOT_AS_RULED
    E       AssertionError: assert 'PROFILE_ID_NOT_AS_RULED' == 'PROFILE_APPR..._NOT_AS_RULED'
    1 failed, 47 deselected in 0.28s

A constant cannot change when the chain is reordered, so the leg's second observation fails --
which is what makes the first one worth asserting.

**Two.** `p2311_t2_reordered.py` installs `_APPROVAL_CHECKS` with the id and date checks exchanged
before any test runs, and leaves `APPROVAL_GATE_REFUSAL_CODES` as the module derived it at import.
This is IN-01's own drift, planted, and both items report it:

    [p23-11] installed _APPROVAL_CHECKS with the id and date checks exchanged
    E       AssertionError: assert ('PROFILE_DOC...S_RULED', ...) == ('PROFILE_DOC...S_RULED', ...)
    E       AssertionError: assert 'PROFILE_APPR..._NOT_AS_RULED' == 'PROFILE_ID_NOT_AS_RULED'
    2 failed, 46 deselected in 2.49s

### A call-shape change the plan asks for, and the sweep that bounded it

Task 2 part A requires one uniform call shape: every chain predicate takes `(profile, text)` and
the ones that ignore the text take it anyway. Five predicates therefore gained a `_text`
parameter, so five existing load-bearing legs whose neutralised form was `lambda _profile: True`
would have raised `TypeError` rather than observing anything. They were rewritten to
`lambda *_args: True` -- arity-agnostic, input-ignoring, and asserting exactly what they asserted
before. `::test_the_digest_check_is_load_bearing`'s `lambda _profile, _text: True` was rewritten
the same way for uniformity. Nothing about what any leg observes was changed.

Wave 9's lesson was that an `ast` sweep for callers of a shared *builder* misses call sites that
construct the same shape directly. The sweep here was over the **names themselves**, with `ast`,
across all of `src/` and `tests/`, counting attribute calls and bare calls alike, and it found
three direct one-argument call sites the `monkeypatch` sweep could not have:
`tests/test_demo1a_profile_approval_gate.py:717` (`_record_commit_is_the_ruled_commit`), and `:785`
and `:786` (`_version_fill_as_ruled`, `_source_classes_as_ruled`) inside
`::test_the_approved_profile_projection_is_schema_valid_and_digest_equal`. All three were given
the empty string as the text they ignore. Two of the three were caught by the green run first --

    2 failed, 46 passed in 62.16s (0:01:02)

    E           TypeError: _version_fill_as_ruled() missing 1 required positional argument: '_text'

-- and the sweep then proved there were no others.

### Green, and the figures measured with it

    48 passed in 66.58s (0:01:06)

The pinned counts, measured:

    11 9 15

for `len(APPROVAL_GATE_REFUSAL_CODES)`, `len(_APPROVAL_CHECKS)` and
`len(CAPABILITY_CONTROL_GATES)` -- the plan's pre-registered values exactly. The enforced order,
printed from `_APPROVAL_CHECKS` itself:

    0 PROFILE_EMS_PIN_NOT_CONFIRMED -> _pin_confirmed
    1 PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE -> _record_path_is_phase_twenty_three
    2 PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT -> _record_commit_is_the_ruled_commit
    3 PROFILE_ID_NOT_AS_RULED -> _profile_id_as_ruled
    4 PROFILE_RULED_OPTION_NOT_APPROVING -> _ruled_options_all_approving
    5 PROFILE_APPROVED_ON_NOT_AS_RULED -> _approved_on_as_ruled
    6 PROFILE_CONTROLS_DIGEST_NOT_AS_RULED -> _digest_as_ruled
    7 PROFILE_VERSION_FILL_NOT_AS_RULED -> _version_fill_as_ruled
    8 PROFILE_SOURCE_CLASSES_NOT_AS_RULED -> _source_classes_as_ruled

and the real committed profile's refusal is still `None`. The threat-row audit prints `(12, [])`
over six parsed STRIDE rows; the line-length gate reads the carried `1 failed, 7 passed`.

The DEMO-0 regression of override 36 and the plan-end glob of override 6, one pytest at a time,
each redirected to the session scratchpad:

    1133 passed in 1816.92s (0:30:16)

    1130 passed in 1198.85s (0:19:58)

the glob across thirty files, which is 1124 + Task 1's four + Task 2's two, exactly as
`23-11-PLAN.md` pre-registers.

## 23-12 Task 1 -- the builder raises what it documents, and checks the pin it projects

2026-09-20. Plan 23-12 Task 1 closes WR-02 of `23-REVIEW.md`:
`approved_profile_from_candidate` raised a bare `KeyError` where its own docstring documents
`ProfileApprovalPreconditionError`, and copied the candidate's `ems_commit` into the projected
`ems_pin` with no check that it is the confirmed pin. Three items were appended to
`tests/test_demo1a_profile_approval_gate.py` and run against the committed module first:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_approval_gate.py

The runner's own summary line, the plan's pre-registered `3 failed, 48 passed` exactly:

    3 failed, 48 passed in 64.72s (0:01:04)

    FAILED tests/test_demo1a_profile_approval_gate.py::test_a_malformed_candidate_raises_the_documented_precondition_error
    FAILED tests/test_demo1a_profile_approval_gate.py::test_a_candidate_pinned_elsewhere_is_refused_before_anything_is_built
    FAILED tests/test_demo1a_profile_approval_gate.py::test_the_candidate_pin_precondition_is_load_bearing

The first item's failing assertion, verbatim -- the committed module's own answer, not a
prediction:

    E               Failed: the candidate missing rules raised a bare KeyError KeyError('rules') where ProfileApprovalPreconditionError is documented

and the second item's, which carries the unchecked pin the review reproduced:

    E           Failed: a profile was built from a candidate pinned elsewhere: ems_pin {'ems_commit': '1111111111111111111111111111111111111111'}

and the leg's:

    E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_profile_approval_gate.ProfileApprovalPreconditionError'>

### The leg observed failing under both override-30 plugins

`::test_the_candidate_pin_precondition_is_load_bearing`, run alone under each scratch plugin in
the session scratchpad with `PYTHONPATH` set to it. One rebinds the entry point the leg exercises
to an input-ignoring function returning the answer the real module gives (a refusal); one rebinds
the leg's predicate to its neutralised form.

    [p23-12] installed an input-ignoring approved_profile_from_candidate that always refuses
    1 failed in 0.14s

    [p23-12] installed a neutralised _candidate_pin_confirmed that accepts every pin
    E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_profile_approval_gate.ProfileApprovalPreconditionError'>
    1 failed in 0.22s

Under the first plugin the leg's second half fails, because the rebound entry point ignores the
neutralised predicate; under the second it is the first half, because the module no longer
refuses. Neither run is green, so the leg is observing the module and not its own input.

### Green

    51 passed in 61.96s (0:01:01)

`len(CAPABILITY_CONTROL_GATES)` moved from 15 to 16 with the pair naming
`_candidate_pin_confirmed` and this leg.

## 23-12 Task 2 -- an unreadable EMS source refuses instead of reading empty

2026-09-20. Plan 23-12 Task 2 closes WR-03 of `23-REVIEW.md`: `ems_facts` and
`applicability_fact` degraded to empty rather than refusing when a source was unadmitted, so a
governance sentence the developer reads could say that zero further classification inputs were
needed when the truth was that the EMS archive authority could not be read. Three items were
appended to `tests/test_demo1a_profile_conditions.py` and run against the committed module first:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_conditions.py

The runner's own summary line, the plan's pre-registered `3 failed, 40 passed` exactly:

    3 failed, 40 passed in 32.43s

    FAILED tests/test_demo1a_profile_conditions.py::test_an_unadmitted_ems_source_refuses_the_facts_rather_than_reading_empty
    FAILED tests/test_demo1a_profile_conditions.py::test_applicability_fact_refuses_a_facts_mapping_naming_no_classification_input
    FAILED tests/test_demo1a_profile_conditions.py::test_the_unadmitted_source_refusal_is_load_bearing

The second item's failing assertion, verbatim -- the whole sentence the committed module rendered
over a facts mapping naming no classification input, carrying the fragment this fix makes
unreachable rather than reworded:

    E           Failed: applicability_fact rendered: 80 of 80 controls have condition 2 NOT_DEMONSTRATED at EMS commit 62a8955dc28d9458cd1167fad314926e057c31fc; the resolver codes read from the map's cells are EMS_NOT_APPLICABLE_RULE_ABSENT x80. EMS carries no applicability rule at the pin for any of them. Resolving applicability would also need the 0 classification inputs the EMS archive authority names (), and the C1-approved target contract cannot carry them (additionalProperties: false). That second half is a Hayes-side contract fact, not an EMS ask; it is recorded here and not re-opened (D22-07, D23-20).

and the leg's, which reached the same sentence from an unadmitted archive rather than from a
hand-emptied facts mapping:

    E           Failed: an unadmitted archive read as empty rather than refusing, and the sentence renders: Resolving applicability would also need the 0 classification inputs the EMS archive authority names (), and the C1-approved target contract cannot carry them (additionalProperties: false). That second half is a Hayes-side contract fact, not an EMS ask; it is recorded here and not re-opened (D22-07, D23-20).

The first item failed at `DID NOT RAISE` for the unadmitted catalog, the committed module having
returned the all-empty mapping instead.

### The leg observed failing under both override-30 plugins

`::test_the_unadmitted_source_refusal_is_load_bearing`, run alone under each scratch plugin in the
session scratchpad with `PYTHONPATH` set to it.

    [p23-12] installed an input-ignoring ems_facts that always refuses
    E       hayes_verify.demo1a_profile_conditions.ProfileConditionError: input-ignoring refusal (override 30 plugin)
    1 failed in 0.12s

    [p23-12] installed a neutralised _source_admitted that admits every source
    E           hayes_verify.demo1a_profile_conditions.ProfileConditionError: the EMS archive authority names no classification input, so the D22-07 sentence would tell the developer that zero further inputs are needed when the truth is that the authority could not be read
    1 failed in 0.20s

Under the first plugin the leg's second block fails: the rebound entry point ignores the
neutralised admission predicate and keeps refusing, so the all-empty mapping never returns. Under
the second the leg's first block fails, because the module no longer refuses the unadmitted
archive -- and the failure it fails *with* is the second guard, `_require_classification_inputs`,
refusing the sentence that the read-empty facts would otherwise have produced. That is the
independence the fix relies on: neutralising one control does not reopen the sentence, which is
why the leg has to neutralise both, in order, to observe the reproduced text.

### Green, and the scope of the guard

    43 passed in 32.43s

The committed-record comparison is the check that proves the admitted case did not move:

    17 passed in 23.12s

and `git diff --quiet -- docs/demo1a/` prints `EXIT=0`. `len(CAPABILITY_CONTROL_GATES)` moved from
8 to 9 with the pair naming `ems_facts` and this leg.

**The integer zero is not an empty reading.** `catalog_per_control_version_keys` measures `0` at
the confirmed pin and is the very gap `EMSREQ-CONTROL-VERSION` asks about. A "falsy means empty"
guard would have refused the committed register on it -- a fail-closed bug introduced while
fixing a fail-open one. `_require_rendered_facts` is scoped to an empty mapping or an empty list
and to nothing else, and
`::test_applicability_fact_refuses_a_facts_mapping_naming_no_classification_input` asserts the
register still renders `` `catalog_per_control_version_keys`: `0` ``.

## 23-13 Task 1 -- a declared home for Phase 24-27 paths

2026-09-20. Plan 23-13 Task 1 closes WR-04 of `23-REVIEW.md`:
`is_phase_twenty_four_to_twenty_seven_path` enumerated two shapes, and every one of the seven
`is_demo1a_artifact_path` patterns requires the literal `demo1a`, so a Phase 24-27 **source**
artifact named without that prefix escaped the pre-ruling walk whenever its commit did not also
touch the phase's planning directory. Two items were appended to
`tests/test_demo1a_profile_ancestry.py` and run against the committed module first:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_ancestry.py

The runner's own summary line, the plan's pre-registered `2 failed, 12 passed` exactly:

    2 failed, 12 passed in 87.59s (0:01:27)

    FAILED tests/test_demo1a_profile_ancestry.py::test_a_later_phase_source_path_outside_both_enumerated_shapes_is_reported_as_a_stated_limit
    FAILED tests/test_demo1a_profile_ancestry.py::test_the_phase_24_to_27_declared_path_set_ships_empty

The second item's failing assertion, verbatim -- the declared home did not exist:

    assert len(ancestry.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS) == 71
    >       assert hasattr(ancestry, "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS")
    E       AssertionError: assert False
    E        +  where False = hasattr(ancestry, 'PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS')

The first item's own failing line, after its first block had already passed -- that block is the
measurement of the escape itself, and it passed against the committed module because all six
shapes really are outside both enumerated forms:

    >           assert ancestry.is_phase_twenty_four_to_twenty_seven_path(
                    path, declared_paths=frozenset({path})
                ), path
    E           TypeError: is_phase_twenty_four_to_twenty_seven_path() got an unexpected keyword argument 'declared_paths'

### Green

    14 passed in 93.51s (0:01:33)

`len(CAPABILITY_CONTROL_GATES)` moved from 2 to 3 with the pair naming
`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` and the first item above, and the acceptance
one-liner prints `0 4 15 71`.

### The third item the plan drafted and deliberately did not write

A third item -- a throwaway history whose pre-ruling commit adds one of the six escaping shapes,
asserting the composed walk reports it once the path is declared -- **cannot pass**, and was
dropped on measurement rather than on difficulty.
`pre_profile_ruling_phase_artifact_commits` does not walk history: it calls the Phase 21 walker,
which builds `finding["paths"]` keeping only the paths `is_phase_twenty_two_to_twenty_seven_path`
accepts, and only then does the Phase 23 filter run over what is left. A downstream filter can
only narrow, never widen, and the upstream predicate drops all six shapes. It was not made green
by declaring a `.planning/phases/2[2-3]-*/` path as a Phase 24-27 declared path: that would be a
fabricated proof contradicting the item's own wording. T-23-105 carries `accept` for the same
reason, and the remedy -- a supplementary first-parent walk over the declared set inside this
module -- is Phase 24 work, recorded in `23-13-SUMMARY.md`.

## 23-13 Task 2 -- cardinality pins that survive optimisation

2026-09-20. Plan 23-13 Task 2 closes IN-06 of `23-REVIEW.md`: the 4, 15 and 71 path-set
cardinality pins in `src/hayes_verify/demo1a_profile_ancestry.py` were import-time `assert`
statements, which an optimised interpreter strips, and they are load-bearing -- the Phase 20-23
union is exactly the set `is_phase_twenty_four_to_twenty_seven_path` subtracts. Two items were
appended to `tests/test_demo1a_profile_ancestry.py` and run against the committed module first:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_ancestry.py

The runner's own summary line, the plan's pre-registered `2 failed, 14 passed` exactly:

    2 failed, 14 passed in 91.09s (0:01:31)

    FAILED tests/test_demo1a_profile_ancestry.py::test_the_path_set_cardinality_pins_survive_optimisation
    FAILED tests/test_demo1a_profile_ancestry.py::test_the_cardinality_pin_fires_on_a_planted_short_set

The first item's failing assertion, verbatim -- the three `Assert` nodes, at the line numbers
they stood on at the Task 1 commit:

    tree = ast.parse(ANCESTRY_SOURCE.read_text(encoding="utf-8"))
    asserts = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.Assert)]
    >       assert asserts == [], asserts
    E       AssertionError: [95, 119, 126]
    E       assert [95, 119, 126] == []

and the second item's, the pin helper not yet existing:

    >       assert issubclass(ancestry.PathSetCardinalityError, ValueError)
    E       AttributeError: module 'hayes_verify.demo1a_profile_ancestry' has no attribute 'PathSetCardinalityError'

### Green

    16 passed in 92.35s (0:01:32)

### Each raise observed firing under the optimisation flag, where its assert stood

Three scratch copies of the module, written to the session scratchpad and never to the
repository, each imported by `./.venv/Scripts/python.exe -O` in a fresh child process and
deleted afterwards:

    --- A_phase22_set_short (drop-member) ---
    returncode=1
    p2313_scratch_A_phase22_set_short.PathSetCardinalityError: PHASE_TWENTY_TWO_DEMO1A_PATHS holds 3 paths, expected 4
    --- B_phase23_pin_expected (replace) ---
    returncode=1
    p2313_scratch_B_phase23_pin_expected.PathSetCardinalityError: PHASE_TWENTY_THREE_DEMO1A_PATHS holds 15 paths, expected 16
    --- C_union_pin_expected (replace) ---
    returncode=1
    p2313_scratch_C_union_pin_expected.PathSetCardinalityError: PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS holds 71 paths, expected 72
    REMAINING_SCRATCH_COPIES=[]

**Why three copies and not one.** The pins run in source order, so a single shortened Phase 22
set observes only the first raise: under copy A the union pin would also have failed, at 70
rather than 71, but the Phase 22 raise pre-empts it and the union pin is never reached. That
intermediate state is recorded rather than glossed. Copies B and C move an expected value rather
than a set, so each later pin is reached and fires on its own -- which is what "the three raises
fire where the three asserts stood" means here.

### The counterfactual, measured rather than argued

The same Phase 22 mutation applied to the module's blob at the Task 1 commit, which still carried
the three asserts, read through `git show` and never the working tree:

    assert_statements_in_the_blob=3
    returncode=0
    IMPORTED CLEANLY 3 70

A stripped assert let the shortened module import cleanly under `-O`, reporting a Phase 22 set of
3 and a union of 70 where the pins claimed 4 and 71. That clean import is IN-06; the raise is
what removes it. The unmutated module under the same flag prints `4 15 71` and exits 0.
