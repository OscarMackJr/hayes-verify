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
