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
