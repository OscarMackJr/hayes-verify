# Phase 36 append-only RED/GREEN observation ledger (S8)

## 36-01 Task 1

Supplied-class two-record probe (2026-10-07): acquire_six_class_evidence returned status ACQUIRED for
each of EMS_SERVICE_EVIDENCE, EMS_ORGANIZATIONAL_EVIDENCE, EMS_APPLICATION_EVIDENCE and
EMS_EMS_EVIDENCE when that class carried two records with distinct ids and distinct digests (run
accepted). Two records sharing one id read EVIDENCE_RECORD_ID_NOT_UNIQUE. The four supplied
conflicting constructions are therefore content-level (second record, differing bytes); no
status-level conflicting construction is used.

## 36-01 Task 2

Method: each RED selects one node id. REDs 1, 2, 4, 5 disarm one named predicate of the test module
with a scratch pytest plugin (outside the repository) that replaces it by a function returning
`[]`; the planted negative control inside the test then fails for its own reason. RED 3 edits the
helper under a scratchpad backup. Each GREEN is the same node, unmodified, in the file run
`tests/test_demo3_fixture_content.py`: `10 passed in 83.28s (0:01:23)`.

RED 1 - schema planted key. Node
`tests/test_demo3_fixture_content.py::test_every_constructed_acquisition_output_validates_against_the_phase_35_schema`,
predicate `_schema_errors` disarmed. Result: `1 failed in 1.46s`; reason
`AssertionError: assert [] != []` (the planted undeclared class key was not rejected).

RED 2 - digest planted byte. Node
`tests/test_demo3_fixture_content.py::test_the_clean_case_binds_every_slot_by_digest`, predicate
`_digest_problems` disarmed. Result: `1 failed in 0.35s`; reason `assert [] != []` (the entry with
one appended byte was not detected).

RED 3 - EXPECTED_STATUS disarm. Node
`tests/test_demo3_fixture_content.py::test_each_construction_produces_its_pre_registered_phase_35_status`.
Backup sha256 `aee0326398e6e0842cdd53831477fc6b6b9bd349390cc7073d679039ab212296`; edit: the
`unsupported` expectation in `_expected_status_for` changed from SOURCE_UNAVAILABLE to
ACQUISITION_INCOMPLETE. Result: failed, `AssertionError: ('EMS-CTRL-009', 'unsupported')` with
`{'EMS_REPOSITORY_EVIDENCE': 'SOURCE_UNAVAILABLE'} != {'EMS_REPOSITORY_EVIDENCE':
'ACQUISITION_INCOMPLETE'}`. Restored by hand; sha256 after restore equal to the backup; GREEN of the
same node: `1 passed in 0.61s`.

RED 4 - unstamped seam record. Node
`tests/test_demo3_fixture_content.py::test_seam_records_are_stamped_test_only`, predicate
`_seam_problems` disarmed. Result: `1 failed in 0.22s`; reason `AssertionError: assert [] != []`
(the record with `applicability_source` deleted was not reported).

RED 5 - non-prefixed synthetic value. Node
`tests/test_demo3_fixture_content.py::test_every_synthetic_string_carries_the_sentinel_prefix`,
predicate `_unprefixed` disarmed. Result: `1 failed in 0.20s`; reason
`AssertionError: assert [] != []` (the planted `a plain value` was not reported).

Shard partition after the shard-3 row was added (`tests/suite_shards.json`, one added line, no
change to `collected`, `seconds`, `measured`, `manifest_version` or `unsharded_collected`):
`tests/test_suite_shard_partition.py` - `11 passed in 0.99s`.

Regression runs after commit 5d6d217159 (final summary lines, read from the output files):
`tests/test_lint_line_length_regression.py` - `8 passed in 2.32s`;
`tests/test_demo2_layer_confinement.py tests/test_demo3_w1_reach.py` -
`18 passed in 79.69s (0:01:19)`.

## 36-02 Task 3

Method: each RED selects one node id of `tests/test_demo3_module_surface.py` and runs it with a scratch
pytest plugin that lives outside the repository (`red_plugin.py` in the scratchpad, loaded with
`-p red_plugin`, case chosen by the `RED_CASE` environment variable). The plugin rebinds one attribute
in memory after collection and edits no repository file, so there is no file to back up or restore;
each RED therefore leaves the working tree byte-identical (porcelain count unchanged). Every GREEN is
the same node, unmodified and un-plugged, inside the file run
`tests/test_demo3_module_surface.py`: `12 passed in 1.48s` (module commit 493273afa2).

Disarm and planted RED observations (node id, what was rebound, result, reason):

RED 1 - planted extra import. Node
`tests/test_demo3_module_surface.py::test_the_three_modules_import_only_their_pre_registered_tops`;
`_import_problems` rebound to return `[]`. `1 failed in 0.26s`; `AssertionError: a planted extra
import must be reported`.

RED 2 - planted outcome literal. Node
`tests/test_demo3_module_surface.py::test_the_comparison_and_collector_modules_assign_no_outcome`;
`_assigners` rebound to return `[]`. `1 failed in 0.27s`; `assert [] == ['planted_collectors']`.

RED 3 - cardinality guard, short table. Node
`tests/test_demo3_module_surface.py::test_the_binding_cardinality_guard_raises_on_a_short_and_a_long_table`;
`collectors._require_binding_cardinality` rebound to a guard that raises only for a long table.
`1 failed in 0.21s`; `Failed: DID NOT RAISE ControlBindingCardinalityError` (the 20-row table).

RED 4 - cardinality guard, long table. Same node; the guard rebound to raise only for a short table.
`1 failed in 0.23s`; `Failed: DID NOT RAISE ControlBindingCardinalityError` (the 22-row table).

RED 5 - binding table drift. Node
`tests/test_demo3_module_surface.py::test_the_binding_table_equals_the_approved_profile`;
`collectors.CONTROL_BINDINGS` reversed. `1 failed in 0.46s`; index 0 differs (079 against 009).

RED 6 - design table drift. Node
`tests/test_demo3_module_surface.py::test_the_restated_design_tables_equal_the_design_record`;
`collectors.READ_DESCRIPTIONS` entry for 009 given a trailing space. `1 failed in 0.30s`; the
differing item is `EMS-CTRL-009`.

RED 7 - status drift. Node
`tests/test_demo3_module_surface.py::test_the_restated_phase_35_statuses_equal_the_acquisition_modules_own`;
`collectors.PHASE_35_STATUSES` short by its last member. `1 failed in 0.46s`; the right side holds
one more item, `CLASS_NOT_WALKED_RUN_REFUSED`.

RED 8 - resolver token drift. Node
`tests/test_demo3_module_surface.py::test_the_restated_outcome_and_resolver_tokens_match_their_sources`;
`evaluators.RESOLVER_APPLICABLE` rebound to a different string. `1 failed in 0.23s`;
`'APPLICABLE_DRIFTED' != 'APPLICABLE'`.

RED 9 - seam marker drift. Node
`tests/test_demo3_module_surface.py::test_the_seam_marker_and_value_ids_match_the_test_helpers`;
`evaluators.TEST_ONLY_SEAM` rebound to a different string. `1 failed in 0.22s`;
`'TEST_ONLY_SEAM_DRIFTED' != 'TEST_ONLY_SEAM'`.

RED 10 - constant not equal to its name. Node
`tests/test_demo3_module_surface.py::test_constants_equal_their_names_and_code_tuples_derive_from_their_chains`;
`evaluators.EVIDENCE_MISSING` rebound to a different string. `1 failed in 0.23s`; the problem list
names `EVIDENCE_MISSING = 'EVIDENCE_MISSING_DRIFTED'`.

RED 11 - code tuple not derived from its chain. Same node as RED 10;
`evaluators._EVIDENCE_QUALITY_CHECKS` reversed. `1 failed in 0.22s`; index 0 differs
(`EVIDENCE_UNSUPPORTED` against `EVIDENCE_INSUFFICIENT`).

RED 12 - bare assert. Node
`tests/test_demo3_module_surface.py::test_no_phase_36_module_carries_a_bare_assert`;
`_assert_lines` rebound to return `[]`. `1 failed in 0.42s`; `assert [] == [2]` (the planted source).

RED 13 - verify before use. Node
`tests/test_demo3_module_surface.py::test_digest_failed_content_is_never_parsed`;
`collectors.hashlib` replaced by a stub whose `sha256(data).hexdigest()` returns the sha256 of
`b"tampered"` for the clean bytes of slot S009_BRANCH_PROTECTION and the real digest otherwise, so
the tampered 009 bytes pass verification and are parsed. `1 failed in 0.79s`;
`AssertionError: ('EMS-CTRL-009', 'tampered')` with `['S009_BRANCH_PROTECTION'] == []`.

RED 14 - the earning test. Node
`tests/test_demo3_module_surface.py::test_every_emitted_outcome_is_a_chain_stop_or_the_verdict_mapping`;
`evaluators.evaluator_ems_ctrl_009` rebound to return PASS with CRITERION_MATCHED without calling the
comparison. `1 failed in 1.03s`; `('clean', 'EMS-CTRL-009', 'PASS', ('CRITERION_MATCHED',))` is not a
chain stop and has no spied mapping answer.

Clean-case tally (Task 2 verify): `{'HUMAN_REVIEW_REQUIRED': 6, 'PASS': 10, 'UNSUPPORTED': 5}`, every
`applicability_source` `TEST_ONLY_SEAM`. Probe outside the repository over the 16 mismatch cases: 16
FAIL; over the 126 degraded cases: 126 UNSUPPORTED (21 each of EVIDENCE_UNSUPPORTED, EVIDENCE_TAMPERED,
EVIDENCE_MISSING, EVIDENCE_CONFLICTING, EVIDENCE_MALFORMED, EVIDENCE_INSUFFICIENT).

Known-failure check (`check_failed_ids_known.py`, scratchpad). Planted-unknown file:
`failed=1 parsed=1 unknown=['tests/test_planted.py::test_not_known'] errors=0`, exit 1. Known-only file:
`failed=2 parsed=2 unknown=[] errors=0`, exit 0.

Regression runs after the module commit 493273afa2 (final summary lines, read from the output files):
`tests/test_demo2_layer_confinement.py tests/test_demo3_w1_reach.py tests/test_suite_shard_partition.py`
- `29 passed in 83.44s (0:01:23)` (run on the same tree before the commit);
`tests/test_demo1a_profile_boundaries.py` - `23 passed in 2.42s` after the commit (`23 passed in
3.84s` on the same tree before it);
`tests/test_lint_line_length_regression.py` - `8 passed in 11.71s`;
`tests/test_demo1b_phase30_governance.py tests/test_aa4_run_record_sink.py
tests/test_demo1a_run_entrypoint.py` - `92 passed, 1 skipped in 540.41s (0:09:00)`;
every `tests/test_demo0_*.py` (31 files) - `2 failed, 1117 passed in 4400.40s (1:13:20)`, and the
known-failure check on that output: `failed=2 parsed=2 unknown=[] errors=0`, exit 0 (the two failed
ids are the two `tests/test_demo0_terminal_determinism.py` ids of the eleven-id known set).
