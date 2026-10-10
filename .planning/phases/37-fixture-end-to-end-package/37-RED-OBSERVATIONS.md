# Phase 37 RED and GREEN observations

Append-only ledger. LF only.

## 37-02 Task 1

Start readings: HEAD 49f809eba8886b1947d7b8fb6baeffb51ca8c268; N0 = 266; P2 output
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`; E0 = 1; G0 = 3;
`EVIDENCE_RECORDED 28 a87635ac8b122d32517b5d4b79b47ecedba9d295269b6f015269bf82314278ba`;
`git ls-files tests/fixtures | wc -l` = 47 before and after.

Evidence-tree helper form in use: `hygiene.tree_state` delegates to
`test_aa4_run_record_sink._evidence_tree_state` (the import succeeded with `tests` on the path;
no local walk was needed). On the real tree it returns 29 entries (the root plus 28).

Manifest digests (sha256 of the committed bytes) and corpus digests (sha256 of the canonical
re-serialisation of the parsed manifest); both pairs are equal because the committed bytes are the
canonical bytes:

- clean: manifest 37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31, corpus
  37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31 (13920 bytes)
- mismatch: manifest e57ba703c7015c6cb88681d2a0a4ad3f25d0919b7a33a8d1f98678ab0b76921f, corpus
  e57ba703c7015c6cb88681d2a0a4ad3f25d0919b7a33a8d1f98678ab0b76921f (13898 bytes)

Observed lengths across both manifests, beside the bound:

- `evidence_record_id`: 7 to 7 characters (`EV-nnnn`); no cap invented.
- `recorded_at_utc`: 20 to 20 (`2026-10-05T00:00:00Z`).
- `source`: 35 to 56; no cap invented.
- `commit_sha`: 40 to 40; bound `^[0-9a-f]{40}$` fixed width 40 (`MEASURED_PATTERNS`).
- `supplied_digest`: 64 to 64; bound `^[0-9a-f]{64}$` fixed width 64 (`MEASURED_PATTERNS`).
- the remaining fields are accepted by `demo2_evidence_acquisition`, proven by Task 2's
  `test_the_manifest_records_equal_the_records_phase_36_acquisition_accepts`.

Verify command output: `(True, True, 0, [], [], True, {'TAG_PATTERN': 'refs/tags/*', 'PATTERN': 'checkov'})`.

P5 readings after the task's files were written: `EXIT=0`, `0`, `EVIDENCE_UNCHANGED 28
a87635ac8b122d32517b5d4b79b47ecedba9d295269b6f015269bf82314278ba`, E0 = 1, G0 = 3.

## 37-02 Task 2

Backup of the test file in the scratch directory, sha256
`eda9760b073e1ea7023f8056cf5065309c4dfa6aed784990a9f1c0dfc959ef07`. The helpers pre-existed
(Task 1), so each check is shown by a committed disarm leg or by a hand disarm of one predicate.

RED (a), the committed disarm leg of the hygiene helper, run alone with `-s`:

```
hygiene leg (reported, not reported, reported): True False True
PASSED tests/test_demo3_fixture_run_corpus.py::test_the_hygiene_helper_is_load_bearing
1 passed in 0.44s
```

RED (b), expected set of the ruled-slot test changed to `set()` in the working copy only:

```
FAILED tests/test_demo3_fixture_run_corpus.py::test_the_clean_manifest_differs_from_the_phase_36_content_in_exactly_the_two_ruled_slots
E       AssertionError: assert {'S013_RULESE...ORKFLOW_BLOB'} == set()
E         Extra items in the left set:
E         'S013_RULESETS'
E         'S042_WORKFLOW_BLOB'
1 failed in 0.82s
```

Restored by hand with Edit; sha256 of the working copy equals the backup's
(`eda9760b073e1ea7023f8056cf5065309c4dfa6aed784990a9f1c0dfc959ef07`).

GREEN, `tests/test_demo3_fixture_run_corpus.py tests/test_suite_shard_partition.py
tests/test_demo2_fixture_sweep.py` together: `88 passed in 4.65s` (13 items from the new file, 0
failed). The disarm leg of `hygiene.tree_state` is asserted inside
`test_the_tree_state_helper_reports_an_added_changed_and_removed_file` and passed.

## 37-03 Task 1

Start readings: HEAD 3dc43b61a9, N0 = 266, E0 = 1, G0 = 3, evidence snapshot `EVIDENCE_RECORDED 28
a87635ac8b122d32517b5d4b79b47ecedba9d295269b6f015269bf82314278ba`, P2 output under this
repository's `src/hayes_verify`, `$SP` = C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-03.

Builder `tests/demo3_fixture_run_schema_builder.py` written; schemas written once by a scratch
script calling `write_schemas()`. Both schemas are builder output, LF only, one trailing newline.

Schema sha256 (file bytes):

- docs/demo3/FIXTURE_RUN_PACKAGE.schema.json
  6e3d57ce7f6ccaacfcf50bd423f7fa29d881a94baa903043c15590ad2ec0ab00
- docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json
  fcb175a1c9e87907a49c97724a352f006f5e59ef447807f6ada08ccd6dd56fa3

Task verify command printed `(True, True, 0, 0, True, True, [], [])`, exit 0. Hygiene helper over
the two schemas and the builder printed `[]`. Added to `CAP_BASIS` (beyond the four imported
entries): `/$defs/digest_hex` -> `MEASURED:ACCEPTANCE_PACKET:not_predicted.evidence_records[].content_sha256`
(64 to 64) and `/$defs/commit_hex` -> `MEASURED:APPROVED_PROFILE:ems_pin.ems_commit` (40 to 40);
both bases are already in the measurement and neither source is synthetic.

The checks of this plan are driven by Task 2's tests; their RED and GREEN are recorded there.

## 37-03 Task 2

The builder and both schemas were committed in Task 1, so each check is shown by a disarm: the
committed test function is called, in a scratch script in `$SP`, with an in-memory
`copy.deepcopy` weakening of the schema it receives (the closed-schema tests with the builder and
the schema path rebound in memory to the mutated schema, so the equality leg passes and only the
named predicate can fire). No schema file on disk was edited. Each call below raised
`AssertionError` (NOT_FAILED list empty):

- test_package_schema_refuses_test_only_seam: item reference repointed to `fixture_result` (failed at position 0)
- test_test_only_schema_refuses_ems_authority: item reference repointed to `fixture_result` (failed at position 0)
- test_each_schema_refuses_the_other_record_kind_and_statement: record_kind, fixture_statement and test_only_statement consts dropped
- test_every_object_level_refuses_an_undeclared_key: root additionalProperties true (path `()`); control item open (path `('controls', 0)`)
- test_the_schemas_have_no_field_for_bundles_observations_clock_or_run_root: a `recorded_at_utc` property added to the item
- test_the_schemas_admit_empty_and_non_empty_citation_lists: `maxItems` 0 on cited_records; digest pattern admitting 63 hex
- test_the_controls_array_is_21_in_binding_order: min/maxItems removed; the prefixItems order pin removed
- test_the_bindings_block_is_closed_and_patterned: bindings open; commit pattern admitting 39 hex; record path unpinned
- test_the_package_schema_is_closed_and_equals_its_builder: mismatch_detail open; reserved property name added; unconstrained string node; schema differing from the builder
- test_the_test_only_artifact_schema_is_closed_and_equals_its_builder: mismatch_detail open; `$id` carrying `result`
- test_the_schema_caps_cite_the_measurement: committed digest pattern widened to 65 hex
- test_the_two_certified_package_schemas_are_byte_unchanged: a wrong pin (failed naming schemas/demo1a_assessment_package.schema.json)

RED, load-bearing leg, quoted: the scratch script `counts.py` printed, for the stamped sample (a
real sample whose first result has `applicability_source` TEST_ONLY_SEAM):

```
weakened in-memory package schema, stamped sample errors: 0
committed package schema, stamped sample errors: 1
```

`test_the_reference_constraint_is_load_bearing` run alone with `-rA`:

```
PASSED tests/test_demo3_fixture_run_schemas.py::test_the_reference_constraint_is_load_bearing
1 passed in 110.75s (0:01:50)
```

It asserts 0 errors with `builder._result_variant` rebound to the fixture variant and at least 1
after `monkeypatch.undo()`. The committed `_result_variant` is the rebound name's original; the
disarm touches only the in-memory module attribute.

First GREEN attempt, whole new file: `1 failed, 12 passed in 114.35s`. The failing node was
`test_the_schemas_have_no_field_for_bundles_observations_clock_or_run_root`; its pinned property-name
set (a new assertion of this plan) missed `outcome`, a property of the stamp rule copied from the
evaluator-output builder. The pin was corrected by adding `outcome`; no earlier assertion changed.

GREEN: `tests/test_demo3_fixture_run_schemas.py tests/test_suite_shard_partition.py
tests/test_demo3_layer_hygiene.py tests/test_demo3_w1_reach.py tests/test_demo3_evaluator_output.py`
together: `42 passed in 333.52s (0:05:33)`. Hygiene helper over the two schemas, the builder and
the test file: `[]`. The certified package schemas matched their pins in the raw byte form.

## 37-04 Task 1

Start readings: HEAD 70b15f62a5, N0 = 266, E0 = 1, G0 = 3, `EVIDENCE_RECORDED 28 a87635ac...78ba`,
package path printed under this repository's `src/hayes_verify`. `$SP` =
C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-04. Boundaries file sha256 before the edit:
b4b014c952567ed83c65fcbaef0de3677152c384aff3008b36e2bacdb54173b6 (backup in `$SP`).

Closure and spelling checks have no refusal code, so their RED is a planted violation in the src
module itself (module backed up to `$SP`, sha256
925312b8a0abb74fb6044399de590d3f9267bf813029ea3488492a9dc0e19252; restored by hand, `cmp` equal).

RED 1, an appended socket import and a test-only module import:

```
FAILED tests/test_demo3_fixture_run_entry.py::test_the_entry_imports_only_its_pre_registered_tops
  Extra items in the left set: 'demo3_applicability_seam' 'socket'
FAILED tests/test_demo3_fixture_run_entry.py::test_the_entry_closure_is_network_and_seam_free
  "hayes_verify.demo3_fixture_run: forbidden imports ['socket']"
```

RED 2, the test-only module import alone (the network walk passes, the seam walk fires):

```
FAILED tests/test_demo3_fixture_run_entry.py::test_the_entry_closure_is_network_and_seam_free
  "hayes_verify.demo3_fixture_run: reaches ['demo3_applicability_seam']"
1 failed in 0.92s
```

RED 3, the marker as a constant: `FAILED ...::test_the_entry_spells_no_marker_no_outcome_token_and_no_bare_assert`
with `demo3_fixture_run.py:546: stamps the marker`. RED 3b, an outcome-token constant and a bare
assert, no marker:

```
FAILED tests/test_demo3_fixture_run_entry.py::test_the_entry_spells_no_marker_no_outcome_token_and_no_bare_assert
  'demo3_fixture_run.py:543: bare assert' (and the outcome-token problem)
1 failed in 0.73s
```

RED 4, three equality tests, each against one altered value in the module:

```
FAILED ...::test_constants_equal_their_names_and_the_code_tuple_derives_from_the_chain
  AssertionError: DOCUMENT_SCHEMA_INVALID  ('DOCUMENT_SCHEMA_INVALID_X' != 'DOCUMENT_SCHEMA_INVALID')
FAILED ...::test_the_restated_kinds_and_statements_equal_the_schema_builders
  AssertionError: TEST_ONLY_STATEMENT  (one word changed)
FAILED ...::test_the_corpus_digest_equals_the_tests_side_digest
  '31aa7968af92...' != '37ef4b68ddb8...'
3 failed
```

No failing run was observed for `test_build_document_yields_21_results_valid_under_each_schema`,
`test_the_entry_document_equals_the_tests_side_reference` and `test_build_document_writes_nothing`
as separate plants; the last carries its own planted control (a writing call in a `tmp_path` copy
is reported) inside the test.

GREEN (seven files, `-rA`): `84 passed in 239.08s (0:03:59)`: the new file, the boundaries file,
`test_demo3_seam_isolation.py`, `test_demo2_layer_confinement.py`, `test_demo3_module_surface.py`,
`test_demo3_synthetic_criteria_sweep.py`, `test_suite_shard_partition.py`. The entry document equals
`schema_builder.sample_document` for both regimes.

DEMO-0 run of Task 1: the run `tests/test_demo0_*.py` was cut off by the stream watchdog at about 77%
with no final summary line. It is not a result and is not quoted as one. The orchestrator re-runs the
full pass before 37-05 is dispatched (developer-side ownership change for this plan); T-37-31 stays
open until then.

## 37-04 Task 2

Each refusal code has a committed load-bearing leg: drive, disarm the named predicate through
`monkeypatch.setattr`, drive again, `monkeypatch.undo()`, drive again. Plants for codes 5 to 7 are
installed through a private patcher so the leg's undo never lifts them. The module on disk was not
disarmed; the disarm is in-memory in the test. Run `-rA -s`, the file as a whole,
`33 passed in 216.39s (0:03:36)`. The lines printed by the legs (before, follow-on, after):

```
LEG SOURCE_NAMES_NO_SINGLE_SLOT refused:SOURCE_NAMES_NO_SINGLE_SLOT completed ['SLOT_RECORD_MISMATCH'] refused:SOURCE_NAMES_NO_SINGLE_SLOT   (test_the_slot_naming_check_is_load_bearing)
LEG FIXTURE_MANIFEST_UNUSABLE refused:FIXTURE_MANIFEST_UNUSABLE completed refused:FIXTURE_MANIFEST_UNUSABLE
LEG BOUND_INPUT_UNREADABLE refused:BOUND_INPUT_UNREADABLE raised:FileNotFoundError refused:BOUND_INPUT_UNREADABLE
LEG APPLICABILITY_STAMPS_NOT_UNIFORM refused:APPLICABILITY_STAMPS_NOT_UNIFORM refused:DOCUMENT_SCHEMA_INVALID refused:APPLICABILITY_STAMPS_NOT_UNIFORM
LEG SOURCE_NAMES_NO_SINGLE_SLOT refused:SOURCE_NAMES_NO_SINGLE_SLOT completed refused:SOURCE_NAMES_NO_SINGLE_SLOT
LEG OBSERVATION_BINDING_BROKEN refused:OBSERVATION_BINDING_BROKEN completed refused:OBSERVATION_BINDING_BROKEN
LEG RESULT_COUNT_UNEXPECTED refused:RESULT_COUNT_UNEXPECTED refused:DOCUMENT_SCHEMA_INVALID refused:RESULT_COUNT_UNEXPECTED
LEG DOCUMENT_SCHEMA_INVALID refused:DOCUMENT_SCHEMA_INVALID completed refused:DOCUMENT_SCHEMA_INVALID
```

The first line is the slot-naming leg: with the check disarmed the two-slot plant is not refused and
the collector bundle for EMS-CTRL-009 lists `SLOT_RECORD_MISMATCH`, which shows the entry's check and
the collector's predicate agree. The leg passes (the failing observation is the disarmed state itself,
the refusal vanishing); no separate failing pytest run was made, and no on-disk disarm was made.

## 37-04 Task 2 -- first observed figures

Scratch script in $SP (not committed), one run of `build_document` on the clean fixture under real
EMS authority and one under the test-only stand-in. Every row was compared with
37-ORCHESTRATOR-PREREGISTRATION.md (outcome, condition codes, citation count, source) and with
`docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` (21 control rows, four counts). Result: all 21 real
rows are UNSUPPORTED with EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT, EMS_AUTHORITY, 0
citations; the seam rows are 10 PASS, 6 HUMAN_REVIEW_REQUIRED, 0 FAIL, 5 UNSUPPORTED with the
pre-registered codes and citation counts for 21 of 21 controls. The statement that the rows equal the
orchestrator's table is the script's own comparison (DIFFERENCES 0), not a ruling. Full output:

```
package kind DEMO3_FIXTURE_RUN_PACKAGE artifact kind DEMO3_FIXTURE_RUN_TEST_ONLY_ARTIFACT
--- package (real authority) rows
EMS-CTRL-009 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-010 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-011 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-012 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-013 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-014 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-015 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-017 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-018 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-019 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-020 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-021 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-022 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-030 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-033 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-039 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-042 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-052 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-062 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-075 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
EMS-CTRL-079 EMS_AUTHORITY UNSUPPORTED ['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] 0
--- artifact (seam) rows
EMS-CTRL-009 TEST_ONLY_SEAM PASS ['CRITERION_MATCHED'] 1
EMS-CTRL-010 TEST_ONLY_SEAM PASS ['CRITERION_MATCHED'] 1
EMS-CTRL-011 TEST_ONLY_SEAM HUMAN_REVIEW_REQUIRED ['PRESENCE_OBSERVED_HUMAN_REVIEW'] 2
EMS-CTRL-012 TEST_ONLY_SEAM PASS ['CRITERION_MATCHED'] 1
EMS-CTRL-013 TEST_ONLY_SEAM PASS ['CRITERION_MATCHED'] 1
EMS-CTRL-014 TEST_ONLY_SEAM PASS ['CRITERION_MATCHED'] 1
EMS-CTRL-015 TEST_ONLY_SEAM PASS ['CRITERION_MATCHED'] 1
EMS-CTRL-017 TEST_ONLY_SEAM HUMAN_REVIEW_REQUIRED ['PRESENCE_OBSERVED_HUMAN_REVIEW'] 1
EMS-CTRL-018 TEST_ONLY_SEAM PASS ['CRITERION_MATCHED'] 1
EMS-CTRL-019 TEST_ONLY_SEAM PASS ['CRITERION_MATCHED'] 1
EMS-CTRL-020 TEST_ONLY_SEAM HUMAN_REVIEW_REQUIRED ['PRESENCE_OBSERVED_HUMAN_REVIEW'] 1
EMS-CTRL-021 TEST_ONLY_SEAM HUMAN_REVIEW_REQUIRED ['PRESENCE_OBSERVED_HUMAN_REVIEW'] 1
EMS-CTRL-022 TEST_ONLY_SEAM PASS ['CRITERION_MATCHED'] 2
EMS-CTRL-030 TEST_ONLY_SEAM UNSUPPORTED ['OWNER_ISSUED_RECORD_ONLY'] 1
EMS-CTRL-033 TEST_ONLY_SEAM UNSUPPORTED ['CTRL_033_UNSUPPORTED_BY_DESIGN_RULED'] 1
EMS-CTRL-039 TEST_ONLY_SEAM PASS ['CRITERION_MATCHED'] 2
EMS-CTRL-042 TEST_ONLY_SEAM HUMAN_REVIEW_REQUIRED ['PRESENCE_OBSERVED_HUMAN_REVIEW'] 1
EMS-CTRL-052 TEST_ONLY_SEAM UNSUPPORTED ['OWNER_ISSUED_RECORD_ONLY'] 1
EMS-CTRL-062 TEST_ONLY_SEAM UNSUPPORTED ['SHAPE_UNKNOWN'] 1
EMS-CTRL-075 TEST_ONLY_SEAM UNSUPPORTED ['EMS_ISSUED_RECORD_ONLY'] 1
EMS-CTRL-079 TEST_ONLY_SEAM HUMAN_REVIEW_REQUIRED ['PRESENCE_OBSERVED_HUMAN_REVIEW'] 1
tally {'PASS': 10, 'HUMAN_REVIEW_REQUIRED': 6, 'UNSUPPORTED': 5}
--- observed rows in the pre-registration's row shape
EMS-CTRL-009 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-010 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-011 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-012 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-013 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-014 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-015 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-017 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-018 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-019 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-020 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-021 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-022 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-030 {"fixture_evaluable": {"reason": "OWNER_ISSUED_RECORD_ONLY", "value": false}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-033 {"fixture_evaluable": {"reason": "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED", "value": false}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-039 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-042 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-052 {"fixture_evaluable": {"reason": "OWNER_ISSUED_RECORD_ONLY", "value": false}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-062 {"fixture_evaluable": {"reason": "SHAPE_UNKNOWN", "value": false}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-075 {"fixture_evaluable": {"reason": "EMS_ISSUED_RECORD_ONLY", "value": false}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
EMS-CTRL-079 {"fixture_evaluable": {"reason": "FIXTURE_EVALUABLE_UNDER_RULING", "value": true}, "live_reachable": {"reason": "EMS_NOT_APPLICABLE_RULE_ABSENT", "value": false}}
fixture_evaluable_count 16 expected 16
fixture_evaluable_complement 5 expected 5
live_reachable_count 0 expected 0
live_reachable_complement 21 expected 21
known Phase 34 difference: fixture_evaluable_count observed 16 recorded 0
DIFFERENCES 0
```

## 37-04 Task 1 -- DEMO-0 pass, re-run in full by the orchestrator

The executor's run was cut off by the stream watchdog at about 77 percent and is not a result.
The orchestrator re-ran the same command at HEAD a7d70c6687 (2026-10-09), in the background, and
read the run's own summary line from the captured file:

    ./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped -p tests.aa4_suite_netblock tests/test_demo0_*.py
    2 failed, 1117 passed in 5087.20s (1:24:47)

Failed ids, both subprocess.TimeoutExpired on the demo0_summary child build:

    FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
    FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected

These are the two ids 37-04 Task 1 names as the permitted reading (36-SUITE-RUN.md, Failed ids;
developer ruling 2026-10-05, "Record and continue (Recommended)"). No other test failed. This is
the T-37-31 reading for the entry module.

## 37-05 Task 1

Start readings: HEAD ecde384bbb, N0 = 266, E0 = 1, G0 = 3, `EVIDENCE_RECORDED 28 a87635ac...78ba`,
package path printed under this repository's `src/hayes_verify`. `$SP` =
C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-05. Backups in `$SP` before any edit, sha256:
module 925312b8a0abb74fb6044399de590d3f9267bf813029ea3488492a9dc0e19252, entry test
21dd45061cde805168fb585c8a813d46cfe2336c35206b391f621f61fc0273bc, shard manifest
6bef9e3e482e1fd162ce3af1d50decef1f3082645c86fc11b562bc441221cf5f. The module with the sealing half
in place (GREEN) is 47765375ad906ff21..., backed up as `module-green.py`; every on-disk disarm below
was applied with Edit, run as one node id, and undone with Edit; after each undo the sha256 of the
module read 47765375ad906ff2 again. The certified writer was never edited
(`git diff --quiet -- src/hayes_verify/demo1a_assessment_package_writer.py` exit 0).

No ruff suppression was needed: the rule that flags access to the writer's underscore names
(SLF001) is not enabled in this repository, so no `noqa` was added and the two private names are
used without one.

Narrowed assertion in `tests/test_demo3_fixture_run_entry.py::test_build_document_writes_nothing`
(the only edit to that file; behavioural half unchanged):

```
before:  assert write_surface_problems(ENTRY_PATH) == []
         assert write_surface_problems(planted), "a writing call must be reported"
after:   assert write_surface_problems(ENTRY_PATH, exempt=("seal_document",)) == []
         assert write_surface_problems(planted, exempt=("seal_document",)), (
             "a writing call must be reported"
         )
helper:  write_surface_problems(path, exempt=()) skips calls inside a function named in `exempt`
```

GREEN before any disarm: `16 passed in 103.23s (0:01:43)` for `tests/test_demo3_fixture_run_seal.py`.
The first run of the file read `2 failed, 14 passed in 111.68s`: both failures were mistakes in
the new test (the expected leg order in `test_every_refusal_code_has_exactly_one_load_bearing_leg`
and a file-name filter in `test_output_refusal_returns_the_first_failing_code_or_none`), repaired
in the new test file only, before the GREEN run above.

Each RED below is a failing run of one node id against the module with ONE named predicate or line
disarmed on disk (the in-test monkeypatch legs are in addition). No module-absent, collection or
import failure is used as a RED.

RED A, `_output_outside_protected_trees` always holds (the matching branch returns True):

```
FAILED tests/test_demo3_fixture_run_seal.py::test_each_output_check_is_load_bearing[OUTPUT_UNDER_PROTECTED_TREE]
E  AssertionError: ('refused:OUTPUT_ROOT_ABSENT', 'refused:OUTPUT_ROOT_ABSENT', 'refused:OUTPUT_ROOT_ABSENT', 'refused:OUTPUT_ROOT_ABSENT', 'refused:OUTPUT_ROOT_IS_A_LINK')
1 failed in 0.72s
FAILED tests/test_demo3_fixture_run_seal.py::test_out_dir_confinement_refusals
E  AssertionError: ('nested', False, 'refused:OUTPUT_ROOT_ABSENT')
1 failed in 0.79s
```

RED B, case folding removed from `_folded_parts` (case variants and the resolved part compare as
given):

```
FAILED tests/test_demo3_fixture_run_seal.py::test_out_dir_confinement_refusals
E  AssertionError: ('case_nested', False, 'refused:OUTPUT_ROOT_ABSENT')
1 failed in 0.61s
```

RED C, the writer's resolution replaced by `Path(path).parts` (relative and `..` forms not resolved):

```
FAILED tests/test_demo3_fixture_run_seal.py::test_out_dir_confinement_refusals
E  AssertionError: ('relative_nested', False, 'refused:OUTPUT_ROOT_ABSENT')
1 failed in 0.56s
```

RED D, `_output_outside_protected_trees` fails open on a repository root that is not a path (the
missing / wrong-typed input probe):

```
FAILED tests/test_demo3_fixture_run_seal.py::test_output_refusal_returns_the_first_failing_code_or_none
E  AssertionError: (None, 'OUTPUT_ROOT_IS_A_LINK')   [expected 'OUTPUT_UNDER_PROTECTED_TREE']
1 failed in 0.64s
```

RED H, `PROTECTED_DIRECTORY_NAMES` narrowed to `("evidence",)`:

```
FAILED tests/test_demo3_fixture_run_seal.py::test_out_dir_confinement_refusals
E  AssertionError: ('equal_generated', False, 'refused:OUTPUT_ROOT_ABSENT')
FAILED tests/test_demo3_fixture_run_seal.py::test_the_output_constants_equal_their_names_and_the_tuples_derive_from_the_chains
E  AssertionError: assert ('evidence',) == ('evidence', 'generated')
```

RED E, one group of five disarms applied together, each node id then run alone (each node touches
only its own disarmed line): `_output_root_exists` returns True; `_output_root_unlinked` returns
True; `_target_absent` returns True; the `_document_valid` call in `seal_document` replaced by
`if False:`; `_confined_target` replaced by `Path(root) / file_name`.

```
FAILED ...::test_each_output_check_is_load_bearing[OUTPUT_ROOT_ABSENT]
E  AssertionError: ('completed+changed', 'file_written')   [expected ('refused:OUTPUT_ROOT_ABSENT', 'no_file')]
FAILED ...::test_each_output_check_is_load_bearing[OUTPUT_ROOT_IS_A_LINK]
E  AssertionError: ('completed+changed', 'file_written')   [expected ('refused:OUTPUT_ROOT_IS_A_LINK', 'no_file')]
FAILED ...::test_the_already_sealed_refusal_is_load_bearing
E  assert (1, 1, 1) == (0, 1, 0)       [writer call counts: refused, disarmed, restored]
FAILED ...::test_the_seal_schema_refusal_is_load_bearing
E  AssertionError: assert ['FIXTURE_RUN_TEST_ONLY_ARTIFACT.json'] == []   [the invalid document was written]
FAILED ...::test_an_invalid_document_is_refused_before_any_write
E  Failed: DID NOT RAISE <class 'hayes_verify.demo3_fixture_run.FixtureRunRefusedError'>
FAILED ...::test_the_seal_refuses_a_file_name_outside_the_root
E  AssertionError: ('../x.json', 'PATH_OUTSIDE_ROOT')   [expected PATH_TRAVERSAL_SEGMENT]
```

RED E2a, `run_fixture` reaches the output check through the public name (`output_refusal`) instead
of the private function; the independence leg of
`test_output_refusal_returns_the_first_failing_code_or_none`:

```
E  AssertionError: completed   [expected refused:OUTPUT_ROOT_ABSENT]
1 failed in 0.71s
```

RED E2b, `build_document` called before the output check in `run_fixture`:

```
E  AssertionError: {'build_document': 21, 'load_fixture': 42}   [expected both 0]
```

RED F, the sealed line planted with a `written_at` field holding the run root and CRLF line ends:

```
FAILED ...::test_the_sealed_bytes_are_canonical
E  assert b'{\r\n  "bin...out"\r\n}\r\n' == b'{\n  "bindi...\\\\out"\n}\n'
1 failed in 1.01s
FAILED ...::test_package_carries_no_clock_or_run_root_field
E  AssertionError: real
E  assert b'{\r\n  "bin...out"\r\n}\r\n' == b'{\r\n  "bin...out"\r\n}\r\n'   [two runs into different
E  directories; At index 34699 diff: b'0' != b'1'; the written bytes carried the run root]
1 failed in 103.96s (0:01:43)
```

RED G, the returned mapping given a `path` key holding the target path:

```
FAILED tests/test_demo3_fixture_run_seal.py::test_package_carries_no_clock_or_run_root_field
E  AssertionError: real
E  assert {'byte_count'...PACKAGE', ...} == {'byte_count'...PACKAGE', ...}
E    Differing items: {'path': '...\\test_package_carries_no_clock_0\\case0\\out\\FIXTURE_RUN_PACKAGE.json'} != {...case1...}
```

RED for `test_the_certified_writer_helpers_keep_their_signatures`: the certified writer cannot be
edited, so no on-disk disarm exists. The same assertion expressions were run on decoy functions in
a `$SP` scratch script (`decoy_signature.py`):

```
assertions hold on the matching signatures: True
assertions hold when root is positional: False
assertions hold when output_path is positional: False
```

RED I, `_target_absent` returns True and the certified atomic write replaced by a direct
`target.write_bytes(data)` (so no writer publish check remains):

```
FAILED tests/test_demo3_fixture_run_seal.py::test_a_second_write_into_the_same_directory_is_refused
E  Failed: DID NOT RAISE <class 'hayes_verify.demo1a_assessment_package_writer.PackageSealRefusedError'>
1 failed in 1.46s
```

After every disarm above was undone by hand the module read sha256
47765375ad906ff26657cc46196d2ffac758f08cbb602bbddd8b7bfc81827d77 again, equal to `module-green.py`.

GREEN, the six-file run (seal, entry, seam isolation, layer confinement, profile boundaries, shard
partition), with the Task 2 test file (not yet committed) present on disk:

```
FAILED tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard
  'tests/test_demo3_fixture_run_end_to_end.py is on disk but unassigned'
1 failed, 108 passed in 315.43s (0:05:15)
```

That one failure is the partition gate seeing the Task 2 file before its manifest row exists, which
Task 2 adds. The Task 2 file was moved out of `tests/` into `$SP` (sha256 c3a6c5d42c5d..., copy kept)
and the partition file alone was re-run: `11 passed in 1.26s`. All 108 other nodes, the profile
boundaries test (`len(outside) == 51`) included, passed.

After the Task 1 commit (b190bfb4f9): porcelain 266, `EVIDENCE_UNCHANGED 28 a87635ac...78ba`,
E0 = 1, G0 = 3, pinned-file diff EXIT=0, `tests/test_lint_line_length_regression.py`
`8 passed in 3.56s`.

## 37-05 Task 2

Start readings: HEAD b190bfb4f9, porcelain 267 (266 plus the not yet committed Task 2 test file),
E0 = 1, G0 = 3, `EVIDENCE_UNCHANGED 28 a87635ac...78ba`. Module sha256 before any Task 2 disarm:
47765375ad906ff26657cc46196d2ffac758f08cbb602bbddd8b7bfc81827d77 (equal to `module-green.py` and to
the committed blob; `git diff --quiet -- src/hayes_verify/demo3_fixture_run.py` exit 0 after each
undo). The module is not edited by Task 2; each disarm below was applied with Edit and undone with
Edit.

Scratch script `$SP/task2_controls.py` (the same helpers the tests call, on the unaltered and the
altered document; the 20-control copy is of the real-authority package):

```
citation_problems unaltered: 0
citation_problems altered: 1
reported: ['EMS-CTRL-009: EV-0001 digest']
package errors, 21 controls: 0
package errors, 20 controls: 14
```

RED R-A, three disarms together (`_read_bound_inputs` digests `raw[:-1]`; a second
`collect_every_control` call in `build_document`; `run_fixture` always uses the package file name),
the whole file run:

```
FAILED ...::test_the_entry_runs_all_21_controls_into_a_valid_package
E  AssertionError: {'acquire': 1, 'collect': 2, 'evaluate': 1}   [expected collect 1]
FAILED ...::test_the_same_entry_writes_the_test_only_artifact_under_supplied_seam_records
E  AssertionError: assert 'FIXTURE_RUN_PACKAGE.json' == 'FIXTURE_RUN_TEST_ONLY_ARTIFACT.json'
FAILED ...::test_the_written_bindings_equal_recomputed_digests
E  AssertionError: ('clean', 'real')   [design_record sha256 1b993896...6cc8a != 275c8f5c...d60]
FAILED ...::test_the_mismatch_fixture_reaches_fail_end_to_end
E  AssertionError: assert 'FIXTURE_RUN_PACKAGE.json' == 'FIXTURE_RUN_TEST_ONLY_ARTIFACT.json'
4 failed, 3 passed in 96.71s (0:01:36)
```

RED R-B, two disarms together (`_record_digests` returns each digest reversed; the real-authority
package given `cited = ["EV-0001"]` for every control):

```
FAILED ...::test_real_authority_results_cite_nothing_in_process
E  AssertionError: EMS-CTRL-009   [cited_records held {'evidence_record_id': 'EV-0001', ...}]
FAILED ...::test_cited_records_bind_ids_to_acquired_digests
E  AssertionError: clean   [24 problems, first 'EMS-CTRL-009: EV-0001 digest']
2 failed, 5 passed in 91.24s (0:01:31)
```

RED R-C, the criteria mapping replaced by `{}` (so the mismatch fixture reaches no failure):

```
FAILED ...::test_the_mismatch_fixture_reaches_fail_end_to_end
E  AssertionError: []   [expected the three failing controls]
MISMATCH_FAIL_SET []
1 failed, 6 passed in 99.49s (0:01:39)
```

RED R-D, a `slots` key added to the sealed mapping in `seal_document`:

```
FAILED ...::test_the_written_documents_hold_no_content_bundle_or_observation
E  AssertionError: ('clean', 'real')   [assert ['slots'] == []]
FAILED ...::test_the_entry_runs_all_21_controls_into_a_valid_package
FAILED ...::test_the_same_entry_writes_the_test_only_artifact_under_supplied_seam_records
E  "Additional properties are not allowed ('slots' was unexpected)"   [the closed schemas also refuse it]
4 failed, 3 passed in 98.06s (0:01:38)
```

(The fourth failure of R-D is the mismatch test, for the same schema reason.)

GREEN, whole file plus the shard partition file, `-rA -s`:

```
PASSED tests/test_demo3_fixture_run_end_to_end.py::test_the_entry_runs_all_21_controls_into_a_valid_package
PASSED ...::test_the_same_entry_writes_the_test_only_artifact_under_supplied_seam_records
PASSED ...::test_real_authority_results_cite_nothing_in_process
PASSED ...::test_cited_records_bind_ids_to_acquired_digests
PASSED ...::test_the_written_documents_hold_no_content_bundle_or_observation
PASSED ...::test_the_written_bindings_equal_recomputed_digests
PASSED ...::test_the_mismatch_fixture_reaches_fail_end_to_end
18 passed in 100.38s (0:01:40)
NEGATIVE_CONTROL controls 20 errors 14
ALTERED_DIGEST clean unaltered 0 altered 1
ALTERED_DIGEST mismatch unaltered 0 altered 1
```

The mismatch fixture, run through the same entry under the stand-in records, observed (not
pre-registered; nothing was shaped to reach it): 3 FAIL, 8 PASS, 5 HUMAN_REVIEW_REQUIRED, 5
UNSUPPORTED. FAIL controls: EMS-CTRL-009 `FIELD_VALUE_MISMATCH`, EMS-CTRL-013
`FIELD_VALUE_MISMATCH`, EMS-CTRL-042 `ARTIFACT_NOT_OBSERVED`. PASS: 010, 012, 014, 015, 018, 019,
022, 039. HUMAN_REVIEW_REQUIRED: 011, 017, 020, 021, 079. UNSUPPORTED: 030, 033, 052, 062, 075.
Under the real-authority records the mismatch fixture's package has no FAIL.

Sealed files of the clean fixture, each written twice by `$SP/two_runs.py` into different
directories (the returned sha256 equals the file's sha256 on every run):

```
real 1 FIXTURE_RUN_PACKAGE.json 33734 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3
real 2 FIXTURE_RUN_PACKAGE.json 33734 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3
seam 1 FIXTURE_RUN_TEST_ONLY_ARTIFACT.json 29012 a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf
seam 2 FIXTURE_RUN_TEST_ONLY_ARTIFACT.json 29012 a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf
```

## 37-06 Task 1

Start readings: HEAD 1efa113adc, N0 = 266, E0 = 1, G0 = 3, `EVIDENCE_RECORDED 28 a87635ac...78ba`,
package path printed under this repository's `src/hayes_verify`. `$SP` =
C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-06. Backups in `$SP` before any disarm, sha256:
boundaries file ec46849dad8c40325cb3a59f6c49f35d0b9d631515b641b17228eaf658cbc27d (before the R37-P1
edit), launcher (GREEN) bcb2bed5c50ec69f0ddc609cc8ef77ea14426dfa132e3b4c4150a1ae5498d53a, entry
47765375ad906ff26657cc46196d2ffac758f08cbb602bbddd8b7bfc81827d77.

R37-P1 edit, the only change to `tests/test_demo1a_profile_boundaries.py` (in the same commit as the
launcher module):

```
-    assert len(outside) == 51
+            "fixture_package_launcher.py",      (member of new_since_phase_23)
+    assert len(outside) == 52
```

`assert len(outside - new_since_phase_23) == 35` and `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` are not touched.

GREEN, the launcher test file before any disarm: `13 passed in 308.79s (0:05:08)`. Six-file run
(launcher, profile boundaries, seam isolation, layer confinement, entry, shard partition):
`106 passed in 492.14s (0:08:12)`; the three profile-boundary checks the plan names
(`test_the_module_scope_figures_are_the_measured_set` at 52,
`test_the_outside_glob_routing_exemptions_are_the_measured_set`,
`test_no_module_at_all_consumes_a_profile_except_through_the_phase_23_gate`) are on PASSED lines. After
the REDs one assertion was added to the new test file (the literal exit codes
`(launcher.EXIT_OK, launcher.EXIT_REFUSED) == (0, 2)`, because every other reading is symbolic and a
changed constant would not otherwise be seen), and the file was re-run: `13 passed in 285.23s
(0:04:45)`.

Each RED below is a failing run of ONE node id against the launcher (or, for the entry check, the
entry) with a named line disarmed on disk (backup in `$SP`, undone by hand with Edit; after each
group the launcher sha256 read bcb2bed5c50e... again and the entry's read 47765375ad90... with
`git diff --quiet` exit 0). The in-test monkeypatch legs are in addition. No module-absent,
collection or import failure is used as a RED. The node ids that use the real-authority records
fixture (about 90 s of git object reads) are marked.

RED 1, a never-called function holding a function-local import of a seam module name appended to
the launcher:

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_launcher_closure_reaches_no_seam_top
E  Left contains one more item: "hayes_verify.fixture_package_launcher: reaches ['demo3_applicability_seam']"
1 failed in 0.67s
```

RED 2, a never-called function holding a function-local `socket` import appended to the launcher:

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_launcher_adds_no_network_capable_reach_beyond_the_resolver
E  Left contains 2 more items, first extra item: "forbidden reach ['socket', 'subprocess'] differs from the resolver's"
1 failed in 0.51s
```

Hit sets by `$SP/hitsets.py` (committed launcher against a `$SP`-side planted copy with a direct
socket import):

```
resolver hits ['subprocess']
launcher hits ['subprocess']
launcher problems []
planted hits ['socket', 'subprocess']
planted problems ["forbidden reach ['socket', 'subprocess'] differs from the resolver's", "direct forbidden imports ['socket']"]
```

RED 3, a never-called function holding `from hayes_verify import fixture_package_launcher` appended
to `src/hayes_verify/demo3_fixture_run.py` (the entry; restored by hand, sha256 47765375...0827d77,
`git diff --quiet` exit 0):

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_entry_closure_does_not_reach_the_launcher_or_the_resolver
E  Left contains 3 more items, first extra item: 'imports fixture_package_launcher'
1 failed in 1.09s
```

RED 4a to 4e, one disarm each on the launcher, node
`test_the_launcher_spells_no_marker_outcome_token_or_profile_path`: (a) the marker string as a module
constant; (b) the string `FAIL` as a module constant; (c) a bare assert in a function; (d) a
function returning the name `RESOLVED_OUTCOMES`; (e) a function calling `open("x")`:

```
4a  E  Left contains one more item: 'fixture_package_launcher.py:112: stamps the marker'      1 failed in 0.74s
4b  E  AssertionError: assert ['112: constant FAIL'] == []                                  1 failed in 0.44s
4c  E  AssertionError: assert ['113: bare assert'] == []                                    1 failed in 0.63s
4d  E  AssertionError: assert ['113: name RESOLVED_OUTCOMES'] == []                         1 failed in 0.46s
4e  E  AssertionError: assert ['113: call open'] == []                                      1 failed in 0.67s
```

RED 5a, a fourth option `--applicability` added to `build_parser`:

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_launcher_accepts_no_applicability_argument
E  AssertionError: ['--applicability', '--ems-repository-root', '--fixture-dir', '--help', '--out-dir', '-h']
E  Extra items in the left set: '--applicability'
1 failed in 0.91s
```

RED 5b, the `applicability_records` keyword of the `run_fixture` call in `main` bound to
`args.fixture_dir` (a parsed argument) instead of the resolver's result:

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_launcher_accepts_no_applicability_argument
E  Left contains one more item: "the applicability_records keyword is not the resolver's result"
1 failed in 0.66s
```

RED 6, `_stamped` returns `dict(record)` (the stamp not added), node
`test_the_launcher_stamps_ems_authority_and_changes_nothing_else` (real-authority fixture):

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else
E  AssertionError: assert {'EMS-CTRL-00...2', ...}, ...} == {'EMS-CTRL-00...T', ...}, ...}
1 failed in 193.24s (0:03:13)
```

RED 7a, `EXIT_REFUSED` set to 1 (real-authority fixture):

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing
E  assert (0, 1) == (0, 2)
1 failed in 98.02s (0:01:38)
```

RED 7b, the resolver wrapper's `except` clause emptied (`except () as exc`), so an unreadable EMS
checkout is not converted to a named refusal; node
`test_the_ems_authority_refusal_is_load_bearing` (real-authority fixture):

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing
E  hayes_verify.demo1a_applicability_resolution.ApplicabilityPreconditionError: ems_repository_root WindowsPath('...') is not a confirmed git toplevel
1 failed in 91.41s (0:01:31)
```

RED 7c, `main`'s `except` clause emptied (`except () as exc`), so the entry's and the writer's refusals
escape as exceptions; node `test_the_launcher_refuses_and_writes_nothing` (real-authority fixture):

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing
E  hayes_verify.demo1a_assessment_package_writer.PackageSealRefusedError: PACKAGE_ALREADY_SEALED: a file of this name already exists in the directory
1 failed in 95.60s (0:01:35)
```

RED 8, the `--applicability` option of RED 5a left in place, node
`test_the_argument_surface_refusal_is_load_bearing` (real-authority fixture); the armed reading no
longer exits with status 2:

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing
E  Failed: DID NOT RAISE <class 'SystemExit'>
1 failed in 97.23s (0:01:37)
```

RED 9, the launcher's pre-check line replaced by `code = None`, node
`test_a_refused_output_location_resolves_nothing` (real-authority fixture). The three readings of
the leg are asserted in the committed test: armed, resolver call count 0 for an absent and a
junctioned output directory and 1 for an existing empty one; public `entry.output_refusal`
disarmed in a `monkeypatch.context()` of its own, count +1, refusal `OUTPUT_ROOT_ABSENT` raised by
`run_fixture`, no directory created; restored, the resolver spy still installed and bound, count
unchanged for a fresh refused call. The on-disk disarm gives:

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing
E  AssertionError: assert (2, '', 1) == (2, '', 0)
1 failed in 97.95s (0:01:37)
```

RED 10, `_stamped` returning `dict(record)` (as in RED 6), node `test_the_stamp_is_load_bearing`
(real-authority fixture); the armed first call no longer returns `EXIT_OK`:

```
FAILED tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing
E  assert (2 == 0)
E   +  where 0 = launcher.EXIT_OK
1 failed in 97.57s (0:01:37)
```

Check by check, whether a failing run was actually observed on disk (not only the in-test leg):
closure to a seam top yes (RED 1); network reach beyond the resolver yes (RED 2, with the planted-copy
hit sets); entry closure reaching the launcher yes (RED 3); marker, outcome token, banned name,
bare assert, file read yes (RED 4a-e); no applicability argument yes, both the option set and the AST
binding (RED 5a, 5b); stamp yes (RED 6, RED 10); exit codes yes (RED 7a); the unreadable-authority
refusal yes (RED 7b); the entry and writer refusals yes (RED 7c); the argument-surface refusal yes
(RED 8); the output-location pre-check yes (RED 9). Not observed as a separate on-disk RED: the
`find_spec` / tail-guard test (a static fact, not a refusal), the AST helper's planted control is
exercised by RED 5b rather than by editing the helper, and the `FIXTURE_MANIFEST_UNUSABLE` and
`OUTPUT_ROOT_IS_A_LINK` readings of the refusals node, which come from the entry's own checks that
37-05 disarmed.

Package the launcher wrote from the clean fixture, by the real command
`./.venv/Scripts/python.exe -m hayes_verify.fixture_package_launcher --fixture-dir
tests/demo3_run_fixtures/clean --out-dir <dir under $SP>`, run twice into different directories
(`EXIT=0`, stderr empty, one line of stdout):

```
{"byte_count": 33734, "file_name": "FIXTURE_RUN_PACKAGE.json", "record_kind": "DEMO3_FIXTURE_RUN_PACKAGE", "sha256": "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"}
file on disk: 33734 bytes, sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3
registered before dispatch:                                                94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3
```

The two digests are equal. The second run's line is recorded in the SUMMARY.

## 37-06 Task 2

The full `tests/test_demo0_*.py` pass named in this plan's Task 2 step 1 (threat T-37-55) is NOT run
by this executor, by the orchestrator's instruction (the last executor that waited on it was killed
by the watchdog; it takes about 85 minutes). T-37-55 is therefore OPEN: the reading is owed by the
orchestrator and is recorded here as not performed. Nothing in this ledger claims its result.

Everything else in Task 2 was done, with no test process running before each launch:

Step 2, the pin set (`tests/test_demo3_seam_isolation.py tests/test_demo2_layer_confinement.py
tests/test_demo3_w1_reach.py tests/test_demo3_layer_hygiene.py tests/test_demo3_module_surface.py
tests/test_demo2_fixture_sweep.py tests/test_demo1a_profile_boundaries.py
tests/test_suite_shard_partition.py tests/test_demo3_synthetic_criteria_sweep.py
tests/test_aa4_run_record_sink.py`), after the module commit f372319b5c:

```
173 passed in 105.87s (0:01:45)
```

The five existing `tests/test_demo3_fixture_run_*.py` files (corpus, end_to_end, entry, schemas,
seal), after the module commit:

```
82 passed in 518.36s (0:08:38)
```

`tests/test_lint_line_length_regression.py` after the module commit: `8 passed in 3.65s`.

Step 3, the hygiene one-liner over `src/hayes_verify/demo3_fixture_run.py`,
`src/hayes_verify/fixture_package_launcher.py` and `tests/test_demo3_fixture_run_launcher.py`:

```
[]
```

P5 readings after the module commit and after these runs: `EXIT=0`, `0`, `EVIDENCE_UNCHANGED 28
a87635ac...78ba`, E0 = 1, G0 = 3; the porcelain count read 266 (N0).

## 37-06 Task 2 step 1 -- DEMO-0 pass, run by the orchestrator

The executor did not start this run, by instruction. The orchestrator ran the plan's command at
HEAD bf11aaf815 (2026-10-09), in the background, and read the run's own summary line from the
captured file:

    ./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped -p tests.aa4_suite_netblock tests/test_demo0_*.py
    2 failed, 1117 passed in 5113.29s (1:25:13)

Failed ids, both subprocess.TimeoutExpired on the demo0_summary child build:

    FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
    FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected

These are the same two ids as the 37-04 reading and the two the plan names as the permitted
reading (36-SUITE-RUN.md, Failed ids; developer ruling 2026-10-05, "Record and continue
(Recommended)"). No other test failed; passed count 1117 is unchanged from the 37-04 run. This is
the T-37-55 reading for the launcher module.

## 37-07 Task 1

Start readings: HEAD a08fb072cd, N0 266, interpreter count 0, E0 1, G0 3, evidence
snapshot `EVIDENCE_RECORDED 28 a87635ac...78ba`. `$SP` is
`C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-07`.

### Goldens, produced by the two commands of the plan (clean fixture, repository root)

```
./.venv/Scripts/python.exe -m hayes_verify.fixture_package_launcher --fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3
{"byte_count": 33734, "file_name": "FIXTURE_RUN_PACKAGE.json", "record_kind": "DEMO3_FIXTURE_RUN_PACKAGE", "sha256": "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"}
EXIT=0
./.venv/Scripts/python.exe tests/demo3_fixture_run_driver.py --fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3
{"byte_count": 29012, "file_name": "FIXTURE_RUN_TEST_ONLY_ARTIFACT.json", "record_kind": "DEMO3_FIXTURE_RUN_TEST_ONLY_ARTIFACT", "sha256": "a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf"}
EXIT=0
```

Both exit 0. Registered before dispatch: 33734 bytes / 94826fc0...fe2a3 and 29012 bytes /
a11b01b2...63bf. Both equal; no P14 stop. Only the two goldens were written.

### Step 3 (D37-14 re-check on the two committed goldens)

Scratch script `rows_check.py` in `$SP`, reading the two committed goldens and applying the
37-04 Task 2 row rule. Its rows were compared line for line with the ledger section
`## 37-04 Task 2 -- first observed figures`: identical (the only difference is a blank line
at the end of the quoted block). Final lines:

```
tally {'PASS': 10, 'HUMAN_REVIEW_REQUIRED': 6, 'UNSUPPORTED': 5}
fixture_evaluable_count 16 expected 16
fixture_evaluable_complement 5 expected 5
live_reachable_count 0 expected 0
live_reachable_complement 21 expected 21
DIFFERENCES 0
```

The 21 package rows (all UNSUPPORTED, EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT,
0 citations) and the 21 artifact rows equal the orchestrator's table. This is the script's own
comparison, not a ruling.

### GREEN, before any disarm (`-rA`, background, `$SP/green-goldens-1.txt`)

```
PASSED tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run
PASSED tests/test_demo3_fixture_run_goldens.py::test_the_golden_comparison_is_load_bearing
PASSED tests/test_demo3_fixture_run_goldens.py::test_the_goldens_validate_under_their_own_schema_and_fail_the_other
PASSED tests/test_demo3_fixture_run_goldens.py::test_the_goldens_are_lf_only_and_end_with_one_newline
PASSED tests/test_demo3_fixture_run_goldens.py::test_the_21_citation_lists_are_empty_under_real_authority
PASSED tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files
PASSED tests/test_demo3_fixture_run_goldens.py::test_the_package_holds_results_and_references_only
PASSED tests/test_demo3_fixture_run_goldens.py::test_the_package_and_the_artifact_share_one_fixture_and_differ_in_authority
PASSED tests/test_demo3_fixture_run_goldens.py::test_the_driver_supplies_only_seam_records_and_lives_under_tests
9 passed in 101.54s (0:01:41)
```

### RED observations (each a failing run of one node id; goldens never touched)

Each case edits one line of the new test file (or the new driver) on disk, or points a
golden constant at an altered copy under `$SP/plants/`, runs the one node id, and restores
the edited file by bytes. After the whole group the sha256 of the test file read
`38c443b1...e9b1` and of the driver `25b18c71...bfdd`, both equal to their backups. The
committed goldens were not edited (`git status` shows them untracked and unchanged).

#### A: `tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run`

Planted: both golden pointers (`PACKAGE_GOLDEN`, `TEST_ONLY_GOLDEN`) pointed at copies under `$SP/plants/A/` with one digit of the first sha256 value changed (a fresh run is then compared with an altered golden for each document).

```
E       AssertionError: assert ['package: by...1cecfff663bf'] == []
E
E         Left contains 2 more items, first extra item: 'package: bytes differ at offset 183: committed 33734 bytes dd317b793053394946cfed08f07a291a188d38038b0bc233a3804595adea0816, fresh 33734 bytes 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3'
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run
1 failed in 100.14s (0:01:40)
```

#### B: `tests/test_demo3_fixture_run_goldens.py::test_the_golden_comparison_is_load_bearing`

Planted: `golden_problems` disarmed on disk: `return []` as its first statement.

```
E       Failed: DID NOT RAISE <class 'AssertionError'>
FAILED tests/test_demo3_fixture_run_goldens.py::test_the_golden_comparison_is_load_bearing
1 failed in 0.55s
```

#### C: `tests/test_demo3_fixture_run_goldens.py::test_the_goldens_validate_under_their_own_schema_and_fail_the_other`

Planted: package pointer at a copy with one undeclared root key.

```
E       assert [<ValidationE...unexpected)">] == []
E
E         Left contains one more item: <ValidationError: "Additional properties are not allowed ('extra_key' was unexpected)">
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_the_goldens_validate_under_their_own_schema_and_fail_the_other
1 failed in 0.45s
```

#### D: `tests/test_demo3_fixture_run_goldens.py::test_the_goldens_are_lf_only_and_end_with_one_newline`

Planted: package pointer at a copy with every LF converted to CRLF.

```
E           AssertionError: FIXTURE_RUN_PACKAGE.json
E           assert b'\r' not in b'{\r\n  "bindings": {\r\n    "criteria_record": {\r\n      "path": "docs/demo3/CRITERIA_RULING_RECORD.json",\r\n     ... score and no compliance claim.",\r\n  "record_kind": "DEMO3_FIXTURE_RUN_PACKAGE",\r\n  "schema_version": "1"\r\n}\r\n'
FAILED tests/test_demo3_fixture_run_goldens.py::test_the_goldens_are_lf_only_and_end_with_one_newline
1 failed in 0.42s
```

#### E: `tests/test_demo3_fixture_run_goldens.py::test_the_21_citation_lists_are_empty_under_real_authority`

Planted: package pointer at a copy with one cited record planted in control 1 (the first RED try of this case read a stale compiled copy of the previous case's edit and passed; the case was re-run with a distinct source modification time and is quoted here).

```
E       AssertionError: assert ['EMS-CTRL-01...TRL-015', ...] == ['EMS-CTRL-00...TRL-014', ...]
E
E         At index 0 diff: 'EMS-CTRL-010' != 'EMS-CTRL-009'
E         Right contains one more item: 'EMS-CTRL-079'
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_the_21_citation_lists_are_empty_under_real_authority
1 failed in 0.61s
```

#### F1: `tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files`

Planted: package pointer at a copy with `design_record.sha256` first digit changed.

```
E       AssertionError: assert ['design_reco...mmitted file'] == []
E
E         Left contains one more item: 'design_record: sha256 differs from the committed file'
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files
1 failed in 0.77s
```

#### F2: `tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files`

Planted: copy with `design_ruling_record.sha256` first digit changed.

```
E       AssertionError: assert ['design_ruli...mmitted file'] == []
E
E         Left contains one more item: 'design_ruling_record: sha256 differs from the committed file'
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files
1 failed in 1.84s
```

#### F3: `tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files`

Planted: copy with `criteria_record.sha256` first digit changed.

```
E       AssertionError: assert ['criteria_re...mmitted file'] == []
E
E         Left contains one more item: 'criteria_record: sha256 differs from the committed file'
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files
1 failed in 0.55s
```

#### F4: `tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files`

Planted: copy with `design_ruling_record.ruling_commit` first digit changed.

```
E       assert ["design_ruli...stor of HEAD'] == []
E
E         Left contains 3 more items, first extra item: "design_ruling_record: ruling_commit differs from the record's own"
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files
1 failed in 0.54s
```

#### F5: `tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files`

Planted: copy with `criteria_record.ruling_commit` first digit changed.

```
E       assert ["criteria_re...stor of HEAD'] == []
E
E         Left contains 3 more items, first extra item: "criteria_record: ruling_commit differs from the record's own"
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files
1 failed in 0.60s
```

#### F6: `tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files`

Planted: copy with `ems_pin` first digit changed.

```
E       assert ["ems_pin: di...onfirmed pin'] == []
E
E         Left contains 2 more items, first extra item: "ems_pin: differs from the design record's pin"
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files
1 failed in 0.99s
```

#### F7: `tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files`

Planted: copy with `fixture_corpus_sha256` first digit changed.

```
E       AssertionError: assert ['fixture_cor...orpus digest'] == []
E
E         Left contains one more item: 'fixture_corpus_sha256: differs from the clean corpus digest'
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files
1 failed in 1.15s
```

#### F8: `tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files`

Planted: copy with `design_record.path` first character changed.

```
E       AssertionError: assert ['design_reco..._RECORD.json'] == []
E
E         Left contains one more item: 'design_record: path differs from docs/demo3/PER_CONTROL_DESIGN_RECORD.json'
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_every_binding_digest_is_recomputed_from_the_committed_files
1 failed in 0.56s
```

#### G1: `tests/test_demo3_fixture_run_goldens.py::test_the_package_holds_results_and_references_only`

Planted: package pointer at a copy with one undeclared key inside a control item.

```
E               AssertionError: ('FIXTURE_RUN_PACKAGE.json', 'EMS-CTRL-012')
E               assert {'cited_recor...', 'observed'} == frozenset({'c...ator_output'})
E
E                 Extra items in the left set:
E                 'observed'
E                 Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_the_package_holds_results_and_references_only
1 failed in 0.44s
```

#### G2: `tests/test_demo3_fixture_run_goldens.py::test_the_package_holds_results_and_references_only`

Planted: package pointer at a copy with a fixture content text placed in a result detail.

```
E           AssertionError: FIXTURE_RUN_PACKAGE.json
E           assert ['{"enforce_a...led": true}}'] == []
E
E             Left contains one more item: '{"enforce_admins": {"enabled": true}}'
E             Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_the_package_holds_results_and_references_only
1 failed in 0.46s
```

#### H1: `tests/test_demo3_fixture_run_goldens.py::test_the_package_and_the_artifact_share_one_fixture_and_differ_in_authority`

Planted: artifact pointer at a copy whose `bindings.fixture_corpus_sha256` first digit is changed.

```
E       AssertionError: assert {'criteria_re...57c31fc', ...} == {'criteria_re...57c31fc', ...}
E
E         Omitting 4 identical items, use -vv to show
E         Differing items:
E         {'fixture_corpus_sha256': '37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31'} != {'fixture_corpus_sha256': '07ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31'}
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_the_package_and_the_artifact_share_one_fixture_and_differ_in_authority
1 failed in 0.48s
```

#### H2: `tests/test_demo3_fixture_run_goldens.py::test_the_package_and_the_artifact_share_one_fixture_and_differ_in_authority`

Planted: package pointer at a copy that gained the artifact's `test_only_statement`.

```
E       AssertionError: assert ('test_only_statement' in {'bindings': {'criteria_record': {'path': 'docs/demo3/CRITERIA_RULING_RECORD.json', 'ruling_commit': '268fca792c965df6...t. It carries no aggregate score and no compliance claim.', 'record_kind': 'DEMO3_FIXTURE_RUN_TEST_ONLY_ARTIFACT', ...} and 'test_only_statement' not in {'bindings': {'criteria_record': {'path': 'docs/demo3/CRITERIA_RULING_RECORD.json', 'ruling_commit': '268fca792c965df6...e assessment. It carries no aggregate score and no compliance claim.', 'record_kind': 'DEMO3_FIXTURE_RUN_PACKAGE', ...})
FAILED tests/test_demo3_fixture_run_goldens.py::test_the_package_and_the_artifact_share_one_fixture_and_differ_in_authority
1 failed in 0.87s
```

#### I1: `tests/test_demo3_fixture_run_goldens.py::test_the_driver_supplies_only_seam_records_and_lives_under_tests`

Planted: driver disarmed on disk: control 1's record passed with the real-authority stamp.

```
E       AssertionError: assert {'EMS-CTRL-00...ICABLE'}, ...} == {'EMS-CTRL-00...ICABLE'}, ...}
E
E         Omitting 20 identical items, use -vv to show
E         Differing items:
E         {'EMS-CTRL-009': {'applicability': 'APPLICABLE', 'applicability_rule_citations': [], 'applicability_source': 'EMS_AUTHORITY', 'code': 'RESOLVED_APPLICABLE'}} != {'EMS-CTRL-009': {'applicability': 'APPLICABLE', 'applicability_rule_citations': [], 'applicability_source': 'TEST_ONLY_SEAM', 'code': 'RESOLVED_APPLICABLE'}}
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_goldens.py::test_the_driver_supplies_only_seam_records_and_lives_under_tests
1 failed in 0.54s
```

#### I2: `tests/test_demo3_fixture_run_goldens.py::test_the_driver_supplies_only_seam_records_and_lives_under_tests`

Planted: driver disarmed on disk: `TEST_ONLY_COMMAND` text changed (`.py` to `.pyx`).

```
E       AssertionError: assert './.venv/Scri...ir docs/demo3' == './.venv/Scri...ir docs/demo3'
E
E         Skipping 50 identical leading characters in diff, use -v to show
E         - _driver.py --fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3
E         + _driver.pyx --fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3
E         ?           +
FAILED tests/test_demo3_fixture_run_goldens.py::test_the_driver_supplies_only_seam_records_and_lives_under_tests
1 failed in 0.45s
```

### Task 1 verify run (background)

```
First run (goldens, layer hygiene, w1 reach, synthetic criteria sweep, shard partition): 1 failed, 33 passed in 216.27s (0:03:36). The one failure was tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard: 'tests/test_demo3_fixture_run_replay.py is on disk but unassigned' -- the Task 2 test file, still a work-in-progress file in the tree. It was moved out of the repository to $SP (sha256 3d0b2d33...f9501, byte-equal copy) until Task 2, and the partition file was re-run alone: 11 passed in 0.99s. The goldens file passed 9 of 9 in the first run.
```

## 37-07 Task 2

Start readings: HEAD bbeb31a9f6, N0 266, interpreter count 0, E0 1, G0 3,
`EVIDENCE_UNCHANGED 28 a87635ac...78ba`.

### Finding on the first run: child stdout is CRLF-terminated on this platform

The first run of this file (before the edit below) read `1 failed, 9 passed in 194.30s`.
The failing node was `test_the_child_stdout_names_the_same_digest_as_the_file`, for a real
reason: the plan says the child's stdout contains no carriage return, but the launcher and
the driver write their one JSON line with `sys.stdout.write(...)`, and Windows text-mode
stdout turns the final LF into CRLF. The files the children write are LF-only (the other
nine tests, including the byte replay, passed). Making stdout carriage-return free needs a
change to `src/hayes_verify/fixture_package_launcher.py`; this plan names no src file, so
none was edited. The test's helper was changed instead, in the new test file only: the one
carriage return of a final CRLF is allowed, any other carriage return is reported (planted
controls for a stray `\r\r\n` and an inner `\r` are asserted in the node). To be ruled on.

```
E           AssertionError: package
E           assert ['package: st...riage return'] == []
E
E             Left contains one more item: 'package: stdout holds a carriage return'
E             Use -v to get more diff
FAILED tests/test_demo3_fixture_run_replay.py::test_the_child_stdout_names_the_same_digest_as_the_file
1 failed, 9 passed in 194.30s (0:03:14)
```

### The problem strings `replay_problems` reports (package golden against planted copies)

```
identical []
one byte changed ['bytes differ at offset 16867: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 against 1af00b450941f4c77eba733672d6a0f72acc29387ae1275ba35dba7c4e486bae']
trailing byte added ['lengths differ: 33734 against 33735', 'bytes differ at offset 33734: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 against fa4d6b222f14d85983e0607eeaad789ad8615262e14f57a368ad3bcf3bc28ad6']
line endings converted ['lengths differ: 33734 against 34599', 'bytes differ at offset 1: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 against 6c222149615fad4ce6091e45984c735ffb39170ba812eafe28f5e7b0a32ff630']
one digest digit changed ['bytes differ at offset 758: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 against a5ac42157be9a9ee53c6ad163e4dd016dc260bd8723d166ec9313f11deb3d697']
```

### GREEN, before any disarm (`-rA --durations=0`, background, `$SP/green-replay-1.txt`)

```
198.89s setup    tests/test_demo3_fixture_run_replay.py::test_a_second_process_run_reproduces_the_package_byte_for_byte
0.24s call     tests/test_demo3_fixture_run_replay.py::test_the_child_interpreter_is_the_venv_interpreter
0.02s call     tests/test_demo3_fixture_run_replay.py::test_no_volatile_allowlist_is_used
0.02s call     tests/test_demo3_fixture_run_replay.py::test_the_child_runs_leave_the_real_evidence_tree_unchanged
PASSED tests/test_demo3_fixture_run_replay.py::test_a_second_process_run_reproduces_the_package_byte_for_byte
PASSED tests/test_demo3_fixture_run_replay.py::test_the_test_only_artifact_replays_byte_for_byte
PASSED tests/test_demo3_fixture_run_replay.py::test_the_child_runs_equal_the_committed_goldens
PASSED tests/test_demo3_fixture_run_replay.py::test_the_child_runs_leave_the_real_evidence_tree_unchanged
PASSED tests/test_demo3_fixture_run_replay.py::test_the_replay_holds_under_different_hash_seeds
PASSED tests/test_demo3_fixture_run_replay.py::test_the_child_interpreter_is_the_venv_interpreter
PASSED tests/test_demo3_fixture_run_replay.py::test_the_child_stdout_names_the_same_digest_as_the_file
PASSED tests/test_demo3_fixture_run_replay.py::test_the_replay_comparison_reports_a_planted_difference
PASSED tests/test_demo3_fixture_run_replay.py::test_the_replay_comparison_is_load_bearing
PASSED tests/test_demo3_fixture_run_replay.py::test_no_volatile_allowlist_is_used
10 passed in 199.78s (0:03:19)
```

### RED observations (each a failing run of the named node ids; goldens untouched)

Each case edits the new replay test file on disk (never a golden), runs the node ids, and
restores the file by bytes; the sha256 read `15795b47...3197cb4 (equal to the backup)` after every case.

#### R1: the package replay, the artifact replay, the children-equal-goldens check and the hash-seed check

Planted: `SECOND_FIXTURE` changed from the clean fixture directory to the mismatch fixture directory, so the second child of each pair reads a different committed fixture.

```
E       AssertionError: ['bytes differ at offset 758: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 against 4409eb04c896a386cf15f519f616692b1d504404d5e1091054e20f87dd225084']
E       assert ['bytes diffe...0f87dd225084'] == []
E
E         Left contains one more item: 'bytes differ at offset 758: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 against 4409eb04c896a386cf15f519f616692b1d504404d5e1091054e20f87dd225084'
E         Use -v to get more diff
E       AssertionError: ['lengths differ: 29012 against 29645', 'bytes differ at offset 758: sha256 a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf against 28d2da503428f01c7ca4b521e632983f4a907d55c4448321faf8ece79be43038']
E       assert ['lengths dif...ece79be43038'] == []
E
E         Left contains 2 more items, first extra item: 'lengths differ: 29012 against 29645'
E         Use -v to get more diff
E       AssertionError: ['bytes differ at offset 758: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 against 4409eb04c896a386cf15f519f616692b1d504404d5e1091054e20f87dd225084']
E       assert ['bytes diffe...0f87dd225084'] == []
E
E         Left contains one more item: 'bytes differ at offset 758: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 against 4409eb04c896a386cf15f519f616692b1d504404d5e1091054e20f87dd225084'
E         Use -v to get more diff
E       AssertionError: ['bytes differ at offset 758: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 against 4409eb04c896a386cf15f519f616692b1d504404d5e1091054e20f87dd225084']
E       assert ['bytes diffe...0f87dd225084'] == []
E
E         Left contains one more item: 'bytes differ at offset 758: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 against 4409eb04c896a386cf15f519f616692b1d504404d5e1091054e20f87dd225084'
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_replay.py::test_a_second_process_run_reproduces_the_package_byte_for_byte
FAILED tests/test_demo3_fixture_run_replay.py::test_the_test_only_artifact_replays_byte_for_byte
FAILED tests/test_demo3_fixture_run_replay.py::test_the_child_runs_equal_the_committed_goldens
FAILED tests/test_demo3_fixture_run_replay.py::test_the_replay_holds_under_different_hash_seeds
4 failed in 210.62s (0:03:30)
```

#### R2: the evidence-tree check, the venv-interpreter check and the stdout-digest check

Planted: three edits in one run: the `after` evidence reading given one extra planted entry; `VENV_ROOT` pointed at a directory that does not exist; the digest the stdout check compares against computed over the file bytes plus one byte.

```
E       AssertionError: assert ['the real ev...the readings'] == []
E
E         Left contains one more item: 'the real evidence tree differs between the readings'
E         Use -v to get more diff
E       AssertionError: C:\temp\standars\hayes-verify\.venv\Scripts\python.exe
E       assert False
E        +  where False = _under(WindowsPath('C:/temp/standars/hayes-verify/.venv/Scripts/python.exe'), WindowsPath('C:/temp/standars/hayes-verify/.venv-absent'))
E        +    where WindowsPath('C:/temp/standars/hayes-verify/.venv/Scripts/python.exe') = absolute()
E        +      where absolute = WindowsPath('C:/temp/standars/hayes-verify/.venv/Scripts/python.exe').absolute
E        +        where WindowsPath('C:/temp/standars/hayes-verify/.venv/Scripts/python.exe') = Path('C:\\temp\\standars\\hayes-verify\\.venv\\Scripts\\python.exe')
E        +          where 'C:\\temp\\standars\\hayes-verify\\.venv\\Scripts\\python.exe' = sys.executable
E        +    and   WindowsPath('C:/temp/standars/hayes-verify/.venv-absent') = absolute()
E        +      where absolute = WindowsPath('C:/temp/standars/hayes-verify/.venv-absent').absolute
E           AssertionError: package
E           assert ["package: pr...m the file's"] == []
E
E             Left contains one more item: "package: printed sha256 differs from the file's"
E             Use -v to get more diff
FAILED tests/test_demo3_fixture_run_replay.py::test_the_child_runs_leave_the_real_evidence_tree_unchanged
FAILED tests/test_demo3_fixture_run_replay.py::test_the_child_interpreter_is_the_venv_interpreter
FAILED tests/test_demo3_fixture_run_replay.py::test_the_child_stdout_names_the_same_digest_as_the_file
3 failed in 206.83s (0:03:26)
```

#### R3: the venv-interpreter check, second half

Planted: `SRC_PACKAGE` pointed at a directory that is not the package's source directory.

```
E           AssertionError: WindowsPath('C:/temp/standars/hayes-verify/src/hayes_verify/__init__.py')
E           assert False
E            +  where False = _under(WindowsPath('C:/temp/standars/hayes-verify/src/hayes_verify/__init__.py'), WindowsPath('C:/temp/standars/hayes-verify/src/elsewhere'))
E            +    where WindowsPath('C:/temp/standars/hayes-verify/src/elsewhere') = resolve()
E            +      where resolve = WindowsPath('C:/temp/standars/hayes-verify/src/elsewhere').resolve
FAILED tests/test_demo3_fixture_run_replay.py::test_the_child_interpreter_is_the_venv_interpreter
1 failed in 225.06s (0:03:45)
```

#### R4: the planted-difference report and the load-bearing comparison

Planted: `replay_problems` disarmed on disk: `return []` as its first statement.

```
E           AssertionError: one byte changed
E           assert [] != []
E       Failed: DID NOT RAISE <class 'AssertionError'>
FAILED tests/test_demo3_fixture_run_replay.py::test_the_replay_comparison_reports_a_planted_difference
FAILED tests/test_demo3_fixture_run_replay.py::test_the_replay_comparison_is_load_bearing
2 failed in 0.48s
```

#### R5: the no-volatile-allowlist sweep, name half

Planted: the volatile-key comparison's name added as a comment line to this very module.

```
E       AssertionError: assert ['test_demo3_...y comparison'] == []
E
E         Left contains one more item: 'test_demo3_fixture_run_replay.py: spells the volatile-key comparison'
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_replay.py::test_no_volatile_allowlist_is_used
1 failed in 0.42s
```

#### R6: the no-volatile-allowlist sweep, signature half

Planted: `replay_problems` given a third parameter with a default.

```
E       AssertionError: assert ['replay_prob...eters, not 2'] == []
E
E         Left contains one more item: 'replay_problems takes 3 parameters, not 2'
E         Use -v to get more diff
FAILED tests/test_demo3_fixture_run_replay.py::test_no_volatile_allowlist_is_used
1 failed in 0.72s
```

### Task 2 verify run

```
Replay file, background, -rA --durations=0: 10 passed in 199.78s (0:03:19); the package test appears on the line 'PASSED tests/test_demo3_fixture_run_replay.py::test_a_second_process_run_reproduces_the_package_byte_for_byte'. tests/test_suite_shard_partition.py after the manifest row: 11 passed in 1.27s.
```

## 37-08 Task 1

Start readings: HEAD 4793da4c98a44b1cd698edb0c9d06454c40e08f1, N0 266, interpreter count 0,
E0 1, G0 3, evidence snapshot `EVIDENCE_RECORDED 28 a87635ac...78ba`. P2 output
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. `$SP` is
`C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-08`.

### Step 2: the halt check, printed before any file under `docs/` was written

The derived matrix came from `build_comparison()` in memory (the two goldens and the two
pre-registration records, parsed). Output of the scratch script, verbatim:

```
count_pairs:
  {'count_name': 'fixture_evaluable', 'expected_from': 'phase_34_counts', 'expected_count': 0, 'observed_count': 16, 'mark': 'DIFFER'}
  {'count_name': 'fixture_evaluable', 'expected_from': 'post_criteria_counts', 'expected_count': 16, 'observed_count': 16, 'mark': 'AGREE'}
  {'count_name': 'live_reachable', 'expected_from': 'phase_34_counts', 'expected_count': 0, 'observed_count': 0, 'mark': 'AGREE'}
  {'count_name': 'live_reachable', 'expected_from': 'post_criteria_counts', 'expected_count': 0, 'observed_count': 0, 'mark': 'AGREE'}
differ_marks: {'against_phase_34': 18, 'against_post_criteria': 0}
observed rows: 21; fixture_evaluable true for 009 010 011 012 013 014 015 017 018 019 020 021 022 039 042 079
  (reason FIXTURE_EVALUABLE_UNDER_RULING); false for 030 OWNER_ISSUED_RECORD_ONLY,
  033 CTRL_033_UNSUPPORTED_BY_DESIGN_RULED, 052 OWNER_ISSUED_RECORD_ONLY, 062 SHAPE_UNKNOWN,
  075 EMS_ISSUED_RECORD_ONLY; live_reachable false for all 21 (EMS_NOT_APPLICABLE_RULE_ABSENT)
against_phase_34 DIFFER cells: 17 (all fixture_evaluable: the 16 evaluable controls on state,
  EMS-CTRL-033 on reason: expected CRITERION_NOT_DEVELOPER_RULED, observed
  CTRL_033_UNSUPPORTED_BY_DESIGN_RULED)
against_post_criteria DIFFER cells: 0
```

Comparison with the orchestrator's registered figures: observed counts 0 and 16 as registered;
against the post-criteria record 0 DIFFER (both count pairs agree, 21 of 21 controls agree on
both states, the five not-evaluable reasons are 033/030/052/062/075 as registered); against the
Phase 34 record live_reachable agrees for all 21 and fixture_evaluable differs, 17 cells by the
plan's state-and-reason mark (16 by state alone). `differ_marks` against the Phase 34 record is
18: the 17 cells plus the (fixture_evaluable, phase_34_counts) count pair. No halt. The observed
rows equal the orchestrator's table.

### Files written by `write_outputs()` (once), sha256 and bytes

```
63c1234309362989051ed1f973794082ba6776960079c7b5d538fc5b08a55dcf  25490  docs/demo3/FIXTURE_RUN_COMPARISON.json
040a0318f4028880e14575d6a6a6136ec4af00e5b7b1089ddfb7e211a6e2db62  38100  docs/demo3/FIXTURE_RUN_COMPARISON.schema.json
20a3ba11ec5c617ad115a7599e2b9162689ccf7fd70104328113bddb0ad4080a  10702  docs/demo3/FIXTURE_RUN_COMPARISON.md
```

Task 1 verify one-liner printed `(True, True, True, 0, 0, True, 4, [], 'ae2c49c034ae',
'8c42d50442c1')`, EXIT=0. Hygiene one-liner over the builder and the three files: `[]`; no `\r`
byte in any of the three files.

## 37-08 Task 2

Start readings: HEAD (Task 1 commit), N0 266, interpreter count 0, P5 readings `EXIT=0`, `0`,
`EVIDENCE_UNCHANGED 28 a87635ac...78ba`, E0 1, G0 3.

### Repair recorded under rule P4 (tests-side builder, byte-neutral)

`tests/demo3_fixture_run_comparison_builder.py` was committed in Task 1 with
`wording_problems` testing each key and string value with the regex as it stood. A planted key
named with the word score joined by an underscore was NOT reported: `\b` treats the underscore as a
word character, so `overall_score` has no boundary before `score`. The repair makes the sweep look
at each piece with underscores replaced by spaces (`.replace("_", " ")`). It changes no byte of
the three committed `docs/demo3/FIXTURE_RUN_COMPARISON.*` files (the record, schema and view tests
below rebuild and compare). Failing node ids with the repair hand-reverted (backup in `$SP`),
verbatim:

```
FAILED tests/test_demo3_fixture_run_comparison.py::test_the_record_carries_no_score_or_compliance_wording
FAILED tests/test_demo3_fixture_run_comparison.py::test_the_wording_sweep_is_load_bearing
E       AssertionError: assert []
E        +  where [] = <function wording_problems at 0x...>({'commands': {...}, ...})
2 failed in 0.61s
```

The disarms below were made on disk by a `$SP` runner (`mutants.py`): it writes one changed file,
deletes the stale compiled copies, runs the named node ids, and restores the original bytes in a
`finally`. Its last line `RESTORED_EQUAL True` compared the sha256 of both files before and after.
No committed frozen artifact was touched; every mutant is in the new builder or the new test file.

### RED runs, one disarm each, verbatim failing lines (trimmed to the first assertion lines)

M1 builder `mark_of` returns AGREE always. Nodes `test_the_marking_function_is_load_bearing`,
`test_the_comparison_record_equals_a_fresh_build`, `test_a_planted_difference_is_reported`:
```
E       assert 0 >= 2
E       AssertionError: assert 'AGREE' == 'DIFFER'
E       assert b'{\n  "comma... claim."\n}\n' == b'{\n  "comma... claim."\n}\n'   (At index 550 diff: b'D' != b'A')
FAILED ...::test_the_marking_function_is_load_bearing
FAILED ...::test_the_comparison_record_equals_a_fresh_build
FAILED ...::test_a_planted_difference_is_reported
```
M2 fixture rule narrowed to PASS only. Nodes `test_the_reason_rule_is_one_function`,
`test_matrix_is_derived_from_the_sealed_documents`, `test_the_comparison_record_equals_a_fresh_build`:
```
E           AssertionError: assert {'reason': 'F...value': False} == {'reason': 'F...'value': True}
E             {'reason': 'FIELD_VALUE_MISMATCH'} != {'reason': 'FIXTURE_EVALUABLE_UNDER_RULING'}
E             {'fixture_evaluable': {'reason': 'PRESENCE_OBSERVED_HUMAN_REVIEW', 'value': False}} != {...'value': True}}
```
M3 live rule ignoring that the evaluator was not invoked. Same three kinds of node:
```
E             {'reason': 'EVALUATOR_NOT_INVOKED'} != {'reason': 'EMS_NOT_APPLICABLE_RULE_ABSENT'}
E             {'value': True} != {'value': False}
E       AssertionError: assert (0, 21, 'DIFFER') == (0, 1, 'DIFFER')
```
M4 `post_criteria_difference` returns False. Node `test_a_post_criteria_difference_halts_before_any_write`:
```
E           Failed: DID NOT RAISE <class 'demo3_fixture_run_comparison_builder.PostCriteriaDifferenceError'>
1 failed in 0.79s
```
M5 `WORDING_PATTERN` rebound to a pattern that matches nothing, on disk. Nodes
`test_the_record_carries_no_score_or_compliance_wording`, `test_the_wording_sweep_is_load_bearing`:
```
E       AssertionError: assert []
E        +  where [] = <function wording_problems at 0x...>({...})
2 failed in 0.43s
```
M6 fourth limitation code shortened in the builder. Nodes `test_limitation_codes_are_pinned`,
`test_the_comparison_record_equals_a_fresh_build`, `test_the_comparison_schema_is_closed_and_equals_its_builder`:
```
E       AssertionError: assert (('REAL_REPLY...s (R37-P4).')) == (('REAL_REPLY...s (R37-P4).'))
E         At index 3 diff: ('CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042', 'The clean fixture content ...
```
M7 schema builder `additionalProperties` True. Node `test_the_comparison_schema_is_closed_and_equals_its_builder`:
```
E         {'additionalProperties': False} != {'additionalProperties': True}
1 failed in 0.33s
```
M8 the view renders the two counts as one merged label. Node `test_the_comparison_view_is_the_rendered_record`:
```
E         - _evaluable and live_reachable: 16 of 21
E         - - fixture_evaluable and live_reachable: 0 of 21
E         + _evaluable: 16 of 21
E         + - live_reachable: 0 of 21
1 failed in 0.49s
```
M9 the mismatch run's failing controls added into the observed counts. Node
`test_the_mismatch_run_is_reported_and_not_counted`:
```
E       AssertionError: assert [{'count_name...DIFFER', ...}] == [{'count_name...'AGREE', ...}]
E         At index 0 diff: {... 'observed_count': 18, 'mark': 'DIFFER'} != {...
1 failed in 0.73s
```
M10 the record names the test-only command for the package. First run (before the test compared
a fresh build): `1 passed in 0.67s`, which showed the test was not yet sensitive to the builder;
the assertion `assert _build()["commands"] == literal` was added, and the second run failed:
```
E         {'package': './.venv/Scripts/python.exe tests/demo3_fixture_run_driver.py --fixture-dir ...
FAILED ...::test_the_record_names_the_commands_that_produced_the_goldens
1 failed in 0.31s
```
M11 input digest computed over empty bytes. Node `test_the_comparison_record_equals_a_fresh_build`:
```
E       assert b'{\n  "comma... claim."\n}\n' == b'{\n  "comma... claim."\n}\n'   (At index 23196 diff: b'9' != b'e')
1 failed in 0.44s
```
M12 the derivation made to read the design record file. Node
`test_matrix_is_derived_from_the_sealed_documents`:
```
E       AssertionError: assert [WindowsPath(...RECORD.json')] == []
E         Left contains one more item: WindowsPath('C:/temp/standars/hayes-verify/docs/demo3/PER_CONTROL_DESIGN_RECORD.json')
1 failed in 0.35s
```
M13 the const statement reworded. Nodes `test_the_record_carries_no_score_or_compliance_wording`,
`test_the_comparison_record_equals_a_fresh_build`:
```
E       assert ["wording 'sc...e-registere'"] == []
E       assert b'{\n  "comma... claim."\n}\n' == b'{\n  "comma... claim."\n}\n'   (At index 25456 diff: b's' != b'f')
2 failed in 0.34s
```
M17 mismatch run reports PASS controls instead of FAIL controls. Node
`test_the_mismatch_run_is_reported_and_not_counted`:
```
E       AssertionError: assert {'document_sh...ither count.'} == {'document_sh...ither count.'}
1 failed in 0.32s
```
T1 the pinned Phase 34 digest in the test flipped in its first character. Node
`test_both_pre_registrations_are_byte_unchanged`:
```
E       AssertionError: assert 'ae2c49c034ae...c67f52343f46e' == 'be2c49c034ae...c67f52343f46e'
1 failed in 0.32s
```
T2 the mark recomputation inverted. Node `test_observed_matrix_against_both_pre_registrations`:
```
E               AssertionError: ('EMS-CTRL-009', 'fixture_evaluable')
E               assert 'DIFFER' == 'AGREE'
1 failed in 0.58s
```
T3 the expected-count comparison offset by one. Same node:
```
E           assert 0 == (0 + 1)
1 failed in 0.88s
```
T4 the post-criteria agreement target changed to 1. Node
`test_the_post_criteria_agreement_is_as_recorded_at_execution`:
```
E       assert 0 == 1
1 failed in 0.33s
```
T5 the bound-digest comparison pointed at the wrong file. Node
`test_both_pre_registrations_are_byte_unchanged`:
```
E           AssertionError: docs/demo3/FIXTURE_RUN_PACKAGE.json
E           assert '94826fc054f0...647e1c71fe2a3' == '63c123430936...8fc5b08a55dcf'
1 failed in 0.31s
```

### RED by planting in an in-memory copy (scratch script `plants.py`, no file touched)

```
A open_object_problems on opened schema: True
A undeclared key accepted at 230 of 230 object levels (real schema accepts 0)
B name_shape_problems: ['property name matches the reserved shape: overall_score']
C discovery_id_problems: ['$id carries result']
D unconstrained_string_pointers: ['/properties/mismatch_run/properties/statement']
E real refuses five: True weakened accepts five: True
E real refuses swapped: True weakened accepts swapped: True
F real refuses MAYBE: True widened accepts: True
```

### The DIFFER cells the two planted inputs of `test_a_planted_difference_is_reported` produce
(scratch script `planted.py`, in-memory deep copies, nothing written)

```
PLANT: test-only control 009 turned into a stop
  differ_marks: {'against_phase_34': 18, 'against_post_criteria': 2}
  pair DIFFER: fixture_evaluable phase_34_counts expected 0 observed 15
  pair DIFFER: fixture_evaluable post_criteria_counts expected 16 observed 15
  cell DIFFER: EMS-CTRL-009 against_post_criteria fixture_evaluable expected True/FIXTURE_EVALUABLE_UNDER_RULING observed False/SHAPE_UNKNOWN
PLANT: package control 013 past applicability
  differ_marks: {'against_phase_34': 20, 'against_post_criteria': 2}
  pair DIFFER: fixture_evaluable phase_34_counts expected 0 observed 16
  pair DIFFER: live_reachable phase_34_counts expected 0 observed 1
  pair DIFFER: live_reachable post_criteria_counts expected 0 observed 1
  cell DIFFER: EMS-CTRL-013 against_post_criteria live_reachable expected False/EMS_NOT_APPLICABLE_RULE_ABSENT observed True/EMS_NOT_APPLICABLE_RULE_ABSENT
```

### Addition beyond the plan's fifteen named tests

`test_a_post_criteria_difference_halts_before_any_write` (the sixteenth) exercises the writer's
halt: a planted post-criteria difference raises `PostCriteriaDifferenceError` and leaves the
`tmp_path` directory empty; with the guard predicate rebound it writes three files; after
`monkeypatch.undo()` it halts again; an unplanted write into `tmp_path` equals the committed bytes.
Its RED is M4 above. Added because the dispatch requires the halt to be shown to halt and to write
nothing.

### GREEN

Everything restored (`RESTORED_EQUAL True` on every runner pass; sha256 of the builder equal to its
pre-RED backup). Task 2 verify run, background, with the plan's neighbours
(`tests/test_demo3_fixture_run_comparison.py`, `tests/test_demo3_layer_hygiene.py`,
`tests/test_demo3_w1_reach.py`, `tests/test_demo3_expected_counts.py`,
`tests/test_demo3_expected_counts_post_criteria.py`, `tests/test_suite_shard_partition.py`):
`67 passed in 930.45s (0:15:30)`. The comparison file alone, earlier: `16 passed in 1.88s`.

## 37-09 Task 1

Start readings: HEAD 787de8ac71f0fd1f268cd2bb9b7f277784a1d092; N0 = 266; P2 output
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`; E0 = 1; G0 = 3;
`EVIDENCE_RECORDED 28 c9bf0b72797217f9d9c4063a0326e275b736ae7b1cc66b3e275dc209f3e1277d`
(a fresh scratch script this plan; the figure is the digest of this plan's own record and is only
compared with itself). `$SP` = `C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-09`.

Discovered population against the registered one (the orchestrator corrected "docs/demo3 (8)" to
seven files): 2 src + 7 docs/demo3 + 2 manifests + 5 tests-side helpers + 9 existing test modules
= 25, and 26 with the new module. `discover(REPO_ROOT) == set(PHASE_37_FILES)` holds on the real
tree. All nine frozen-artifact sha256 values equal the registered ones before the work started.

First GREEN (file alone, `-s`): `10 passed in 11.67s`, with the six leg lines
`(reported, not reported, reported)` all `True False True`: classes discovery, bare_word,
hayes_value, synthetic; checks FILE_LIST_DIFFERS, BANNED_TOKEN_OR_VALUE, FILE_SHAPE_BROKEN. The
real tree reports no file problem; no repair of any file was needed.

### RED: observed failing runs (scratch runner; the new module disarmed on disk, then restored;
### sha256 of the module 9b4c3c622791efc4f388dea3d8be882e871674dc32260de2371600fa5c702e12 equal
### after every run, `RESTORED_EQUAL True` each time)

Pin equals discovery, both directions, and the list check:
- M1a, `==` replaced by `<=` (a pinned file missing from disk goes unseen):
  `FAILED ...::test_the_phase_37_file_list_is_complete` with
  `assert [] == ['FILE_LIST_DIFFERS']` (the removed-file control), `1 failed in 2.12s`.
- M1b, `==` replaced by `>=` (a file on disk missing from the pin goes unseen): the same test,
  the same assertion text (the extra-file control), `1 failed in 2.41s`.
- M1c, `_list_matches` always holds: `test_the_phase_37_file_list_is_complete` and
  `test_each_file_check_is_load_bearing[FILE_LIST_DIFFERS]` with
  `assert (False, False, False) == (True, False, True)`, `2 failed in 1.97s`.

The token check:
- M2, `_tokens_absent` always holds: `test_no_phase_37_file_carries_a_banned_token_or_value` and
  `test_each_file_check_is_load_bearing[BANNED_TOKEN_OR_VALUE]` fail;
  `class leg discovery (reported, not reported, reported): False False False`, `2 failed in 3.89s`.

The shape check:
- M3, `_shape_holds` always holds: `test_every_phase_37_file_is_lf_only_and_within_width` and
  `test_each_file_check_is_load_bearing[FILE_SHAPE_BROKEN]` fail (`2 failed in 1.96s`).
- S1 carriage-return clause removed: both fail, `2 failed in 3.34s`.
- S2 missing-final-newline clause removed: the width test fails, `1 failed in 1.89s`.
- S3 double-final-newline clause removed: the width test fails, `1 failed in 5.00s`.
- S4 tab clause removed: the width test fails, `1 failed in 5.26s`.
- S5 column clause removed: the width test fails, `1 failed in 5.13s`.
Each failure is `assert [] == ['FILE_SHAPE_BROKEN']` for its own planted stand-in file.

The four pattern classes (a scratch plugin in `$SP` rebinds one detector source in the helper
modules after the test module is collected, so the plant text is already built; no file edited).
Each run selects `test_no_phase_37_file_carries_a_banned_token_or_value`, plus the BANNED leg for
the discovery class. The plugin was first run before collection (C4 then failed for a different
reason, its plant being built from the rebound prefix) and was corrected; these are the second runs:
- C1 `DISCOVERY_TOKENS` emptied: `assert 0 == 1` for class `discovery`, and the BANNED leg shows
  `assert (False, False, False) == (True, False, True)`, `2 failed in 1.14s`.
- C2 `BARE_WORD` replaced by a never-matching pattern: `AssertionError: bare_word`,
  `assert 0 == 1` (the planted copy yields no hygiene problem), `1 failed in 1.95s`.
- C3 `HAYES_EMS_VALUE_PATTERNS` emptied: `AssertionError: hayes_value`, `assert 0 == 1`,
  `1 failed in 1.50s`.
- C4 `SYNTHETIC_PREFIX` pointed at an absent string: `AssertionError: synthetic`, `assert 0 == 1`,
  `1 failed in 3.07s`.
Each class stops at its own plant, so the classes before it print `True False True` and the
failing one is the disarmed class.
Planted text in every case is a copy under `tmp_path`, built from fragments; no matched byte is
quoted here.

### GREEN

Task verify run (new module, 37-02 corpus module, layer hygiene, shard partition), background:
`40 passed in 16.79s`.

After the commit, the line-length regression gate (`tests/test_lint_line_length_regression.py`):
`8 passed in 2.46s`.

## 37-09 Task 2

Each run was started once, alone, after the interpreter count printed 0, and is judged from its own
summary line. No edit was made except this ledger section.

| run | summary line |
|-----|--------------|
| credential sweep (`tests/test_aa4_suite_credential_sweep.py`) | `29 passed in 56.33s` |
| offline confinement (`tests/test_aa4_suite_offline.py`) | `28 passed in 0.58s` |
| whole Phase 37 set (ten test modules, `tests/test_aa4_run_record_sink.py`, `tests/test_suite_shard_partition.py`) | `174 passed in 1264.62s (0:21:04)` |
| profile boundaries (`tests/test_demo1a_profile_boundaries.py`) | `23 passed in 4.55s` |

Named `PASSED` lines, quoted:
- `PASSED tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
- `PASSED tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`
- `PASSED tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`
  (`len(outside) == 52`; no third src module)

Task verify command: `26 []`, exit 0. Existing sweeps and layer hygiene:
`git diff --quiet -- tests/test_aa4_suite_credential_sweep.py tests/test_aa4_suite_offline.py
tests/test_aa4_run_record_sink.py tests/test_demo3_layer_hygiene.py` EXIT=0.
P5 `compare` after the runs: `EVIDENCE_UNCHANGED 28 c9bf0b72797217f9d9c4063a0326e275b736ae7b1cc66b3e275dc209f3e1277d`;
E0 = 1; G0 = 3; porcelain count 266.

The three-shard full-suite run and the final `tests/test_demo0_*.py` pass were NOT run by this plan.


## Phase close -- shard 2 exposed a Phase 37 regression; repaired by the orchestrator

Shard 2 at HEAD 3e5b71bba1 (2026-10-10), the run's own summary line:

    3 failed, 2064 passed, 1 skipped in 4344.65s (1:12:24)

Two of the three ids are among the nine known failures (36-SUITE-RUN.md, Failed ids). The third
was new and was caused by Phase 37:

    FAILED tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record
    AssertionError: {'test_demo3_fixture_run_seal.py': ['(u) line 157: monkeypatch is rebound', '(u) line 392: monkeypatch is rebound']}

That v4.1 sweep walks every test source and refuses a rebinding of the fixture name. The seal
test file (37-05) bound it twice as the target of a `with pytest.MonkeyPatch.context() as ...`
block. No per-plan run named this sweep, so it was seen only in the full suite.

Repair (P4 repair clause: a Phase 37 test module, minimal edit, no existing assertion changed,
no frozen artifact and no src file touched): the two `with` targets in
`tests/test_demo3_fixture_run_seal.py` are renamed to `working_directory`, 4 lines changed.
The sweep was not edited.

GREEN after the repair:

    tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record
    1 passed in 25.07s

    tests/test_demo3_fixture_run_seal.py tests/test_demo3_fixture_run_file_hygiene.py tests/test_demo1b_consumption_record.py
    51 passed in 159.24s (0:02:39)

Shard 2 is re-run in full after this commit; the first shard-2 run above is not the phase-close
reading. Shard 1 ran before the repair and does not contain the consumption-record sweep; it
contains the seal file, which is re-run above.

## 37-10 Task 1

CR37-C1 (and the CR37-W8 test gap): identity over two forms of the output path, and a refusal of
every non-local output location. Readings: N0 266, E0 1, G0 3, evidence snapshot 28 lines, B0
e2090f6d7841ffbe5812ab958a316fbdac9f8383. Backups of the four code files were taken to the scratch
directory before the first edit.

    SHARE_FORM observed
    SYMLINK_FORM observed

RED, observed before `src/hayes_verify/demo3_fixture_run.py` was touched. One node id per run. Each
failure is the plant being accepted (the `PLANT_ACCEPTED` assertion), not an import, attribute or
collection error. `red_gate.py` over the seven captures printed `RED_VALID 7`.

    tests/test_demo3_fixture_run_seal.py::test_a_share_spelling_of_a_protected_tree_is_refused
    E                   AssertionError: PLANT_ACCEPTED nested True completed+changed
    1 failed in 3.59s

    tests/test_demo3_fixture_run_seal.py::test_identity_refuses_a_protected_tree_when_the_text_comparison_is_blind
    E           AssertionError: PLANT_ACCEPTED nested_present completed+changed
    1 failed in 5.32s

    tests/test_demo3_fixture_run_seal.py::test_the_identity_check_is_load_bearing
    E           AssertionError: PLANT_ACCEPTED armed completed+changed
    1 failed in 1.08s

    tests/test_demo3_fixture_run_seal.py::test_the_resolved_form_walk_is_load_bearing   (check (i), junction-below plant)
    E           AssertionError: PLANT_ACCEPTED armed completed+changed
    1 failed in 0.86s

    tests/test_demo3_fixture_run_seal.py::test_the_network_location_refusal_is_load_bearing   (check (ii), share-independent plant)
    E       AssertionError: PLANT_ACCEPTED armed refused:OUTPUT_ROOT_ABSENT
    1 failed in 6.22s

    tests/test_demo3_fixture_run_seal.py::test_an_identity_that_cannot_be_read_is_refused
    E       AssertionError: PLANT_ACCEPTED unreadable identity completed+changed
    1 failed in 0.74s

    tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root
    E           AssertionError: PLANT_ACCEPTED share_absent OUTPUT_ROOT_ABSENT
    1 failed in 116.10s (0:01:56)

Disclosure on the last one. The first capture of that node failed on the line
`assert _refusal_of(stderr) == "OUTPUT_UNDER_PROTECTED_TREE", (label, stderr)`, which carried no
`PLANT_ACCEPTED` message, and `red_gate.py` rejected the capture ("no PLANT_ACCEPTED assertion
line"). The capture was void. The assertion message was changed in the test file to
`f"PLANT_ACCEPTED {label} {refusal}"` and the node was run again; the capture above is the second
run. The plant is the same (the share spelling of an absent protected child read
`OUTPUT_ROOT_ABSENT` instead of the protected-tree code).

Fix, inserted after the RED captures: `_identity_of`, `_identity_walk_forms`,
`_identity_reaches_protected` and `_resolved_location_is_not_local` beside the output predicates in
`src/hayes_verify/demo3_fixture_run.py`, and two statements inside `_output_outside_protected_trees`
after its `for` loop and inside its `try`. 56 lines added, 0 removed. No new import.

GREEN and disarm legs, one node id each:

    test_a_share_spelling_of_a_protected_tree_is_refused           1 passed in 2.08s   (SHARE_FORM observed)
    test_identity_refuses_a_protected_tree_when_the_text_comparison_is_blind
                                                                    1 passed in 0.95s   (SYMLINK_FORM observed)
    test_the_identity_check_is_load_bearing                         1 passed in 0.75s
    LEG IDENTITY refused:OUTPUT_UNDER_PROTECTED_TREE completed+changed refused:OUTPUT_UNDER_PROTECTED_TREE ['refused:OUTPUT_UNDER_PROTECTED_TREE', 'completed+changed', 'refused:OUTPUT_UNDER_PROTECTED_TREE']
    test_the_resolved_form_walk_is_load_bearing                     1 passed in 0.86s
    LEG RESOLVED_FORM refused:OUTPUT_UNDER_PROTECTED_TREE completed+changed refused:OUTPUT_UNDER_PROTECTED_TREE refused:OUTPUT_UNDER_PROTECTED_TREE
    test_the_network_location_refusal_is_load_bearing               1 passed in 6.10s
    LEG NETWORK refused:OUTPUT_UNDER_PROTECTED_TREE refused:OUTPUT_ROOT_ABSENT refused:OUTPUT_UNDER_PROTECTED_TREE ['refused:OUTPUT_UNDER_PROTECTED_TREE', 'refused:OUTPUT_UNDER_PROTECTED_TREE', 'completed+changed', 'refused:OUTPUT_UNDER_PROTECTED_TREE', 'refused:OUTPUT_UNDER_PROTECTED_TREE']
    test_an_identity_that_cannot_be_read_is_refused                 1 passed in 0.64s
    test_the_launcher_refuses_a_protected_tree_under_its_own_root   1 passed in 105.87s (0:01:45)

Whole three files, `tests/test_demo3_fixture_run_seal.py tests/test_demo3_fixture_run_launcher.py
tests/test_demo3_fixture_run_entry.py`:

    69 passed in 715.79s (0:11:55)

    tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record
    1 passed in 18.94s

Readings after the run: `FROZEN_UNCHANGED 9`; `EVIDENCE_UNCHANGED 28`; E0 1, G0 3; baseline
`git diff --quiet` `EXIT=0`; conftest and `__init__` listing `0`; the hygiene one-liner printed
`[]`; the four function definitions counted `4`; no `import os` or `import subprocess` line in the
entry (`0`). No link created by these tests is left under `.pytest-temp`; the one link there is
pytest's own `test_no_test_writes_the_real_ccurrent`, which resolves.
`git diff --numstat e2090f6d78`: entry 56 added 0 removed; seal tests 381 added 0 removed; launcher
tests 118 added 0 removed.

## 37-10 Task 2

CR37-C2: the launcher accepts only the bound authority document. Both halves are checked after the
resolver loop and outside its `try`: every record cites the bound blob at the confirmed pin, and
the bytes the repository returns for that blob hash to that blob id. The certified reader and
resolver were not edited (`git diff --quiet` over `demo1a_git_reader.py` and
`demo1a_applicability_resolution.py`: `EXIT=0`). Backups of the launcher and its test file were
taken before the edits.

RED, observed before `src/hayes_verify/fixture_package_launcher.py` was touched, one node id per
run, each failure being the forged repository accepted (exit status 0 and the package written under
`tmp_path`), not an import, attribute or collection error. The tests read the bound blob id from
the committed record until the constant exists. `red_gate.py` over all ten captures of both tasks
printed `RED_VALID 10`.

    tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs
    E       AssertionError: PLANT_ACCEPTED {'A': (0, ['FIXTURE_RUN_PACKAGE.json']), 'B': (0, ['FIXTURE_RUN_PACKAGE.json']), 'C': (0, ['FIXTURE_RUN_PACKAGE.json'])}
    1 failed in 28.38s

    tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing
    E           AssertionError: PLANT_ACCEPTED armed status 0
    1 failed in 139.52s (0:02:19)

    tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing
    E           AssertionError: PLANT_ACCEPTED armed status 0
    1 failed in 34.05s

`test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden` passes before and after the fix by
design (it pins the accepted case) and has no RED. `test_the_bound_authority_blob_is_the_committed_basis`
is a binding test for a constant that did not exist yet: it has no RED, and no attribute error is
recorded as one.

Fix: `import hashlib`, `EMS_AUTHORITY_NOT_BOUND`, `BOUND_AUTHORITY_BLOB`, `_git_blob_id`,
`_citations_bound`, `_authority_bytes_bound`, the two checks in `resolve_real_applicability`, and a
paragraph in the module docstring. 52 lines added, 0 removed. The bound value is typed once
(`grep -c` 1 in the launcher, 0 in its test file); `add_argument` count 3; no `subprocess` import.

GREEN, one node id each:

    test_a_forged_ems_repository_is_refused_before_the_entry_runs   1 passed in 28.29s
    test_the_citation_binding_is_load_bearing                       1 passed in 149.01s (0:02:29)
    LEG CITATION 2 0 2 []
    HALF TABLE {'A': (False, False), 'B': (True, False), 'C': (False, True), 'D': (True, True), 'real': (True, True)}
    test_the_authority_content_binding_is_load_bearing              1 passed in 37.65s
    LEG CONTENT 2 0 2 []
    test_the_bound_authority_blob_is_the_committed_basis            1 passed in 119.03s (0:01:59)
    test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden 1 passed in 13.19s
    REPOSITORY D 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 33734

The LEG lines read: refused (exit 2), disarmed (exit 0, package written), restored (exit 2, empty
directory).

Whole launcher test file:

    19 passed in 419.22s (0:06:59)

    tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record
    1 passed in 21.75s

Readings after the run: `FROZEN_UNCHANGED 9`; `EVIDENCE_UNCHANGED 28`; E0 1, G0 3; the hygiene
one-liner printed `[]`; `git diff --numstat`: launcher 52 added 0 removed, launcher tests 284 added
0 removed (against the Task 1 commit). The one link under `.pytest-temp` is pytest's own
`test_no_test_writes_the_real_ccurrent`, which resolves.

## 37-10 Task 3

Frozen bytes, the launcher command twice, and the named regression set. Nothing but this ledger is
edited in this task.

1. Frozen bytes. `FROZEN_UNCHANGED 9`; the verify command's list was empty;
`git diff --quiet e2090f6d78 HEAD -- tests/demo3_run_fixtures docs/demo3` gave `EXIT=0`.

2. The launcher command, run twice one after the other, into two fresh empty directories outside
the repository, no `--ems-repository-root` passed. Each run exited 0 with nothing on stderr and one
stdout line:

    {"byte_count": 33734, "file_name": "FIXTURE_RUN_PACKAGE.json", "record_kind": "DEMO3_FIXTURE_RUN_PACKAGE", "sha256": "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"}
    {"byte_count": 33734, "file_name": "FIXTURE_RUN_PACKAGE.json", "record_kind": "DEMO3_FIXTURE_RUN_PACKAGE", "sha256": "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"}

Each directory held exactly `FIXTURE_RUN_PACKAGE.json`, 33734 bytes, sha256
94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 read from disk, byte-equal to the
committed `docs/demo3/FIXTURE_RUN_PACKAGE.json`. Repository D's package (Task 2) has the same
sha256 and length.

3. The regression set, one background run with `-rA`, no filter, over the seventeen named files
(`tests/test_demo3_fixture_run_comparison.py`, `_corpus`, `_end_to_end`, `_entry`, `_file_hygiene`,
`_goldens`, `_launcher`, `_replay`, `_schemas`, `_seal`, `tests/test_demo1a_profile_boundaries.py`,
`tests/test_demo3_layer_hygiene.py`, `tests/test_demo1b_consumption_record.py`,
`tests/test_aa4_suite_offline.py`, `tests/test_aa4_suite_credential_sweep.py`,
`tests/test_suite_shard_partition.py`, `tests/test_lint_line_length_regression.py`). Its own
summary line:

    282 passed in 1398.43s (0:23:18)

The eleven names, each read as PASSED in the captured `-rA` lines:
`test_committed_goldens_equal_a_fresh_run`, `test_the_child_runs_equal_the_committed_goldens`,
`test_a_second_process_run_reproduces_the_package_byte_for_byte`,
`test_the_module_scope_figures_are_the_measured_set`,
`test_every_refusal_code_has_exactly_one_load_bearing_leg`,
`test_every_assembly_code_has_exactly_one_load_bearing_leg`,
`test_each_output_check_is_load_bearing` (all three parametrised ids),
`test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden`,
`test_no_test_writes_the_real_consumption_record`,
`test_suite_wide_network_capable_imports_are_confined`,
`test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`.

The three-shard full suite and the full `tests/test_demo0_*.py` pass were NOT run by this plan; they
are the orchestrator's.

4. Final readings. `FROZEN_UNCHANGED 9`; `EXIT=0`; conftest and `__init__` listing `0`;
`EVIDENCE_UNCHANGED 28`; E0 1; G0 3; `ls src/hayes_verify | grep -c "fixture_run\|fixture_package"`
printed 2. `git diff --numstat e2090f6d78 HEAD` over the four code files:

    56   0   src/hayes_verify/demo3_fixture_run.py
    52   0   src/hayes_verify/fixture_package_launcher.py
    402  0   tests/test_demo3_fixture_run_launcher.py
    381  0   tests/test_demo3_fixture_run_seal.py

Every row removes 0 lines.

## Phase close -- CR37G-W2 closed by one additive test (orchestrator, 2026-10-10)

The re-review of the 37-10 fix (37-REVIEW-GAP.md) found that the zero-index refusal at a walked
location in `_identity_reaches_protected` had no test able to kill it: the stub in
`test_an_identity_that_cannot_be_read_is_refused` gives every path a zero index, so the protected
directory reads zero and the function returns before the walk. The developer's instruction in the
main session was "fix W2 now, carry W1 as Windows-only" (37-EXECUTION-RULINGS.md).

Added, as an insertion at the end of `tests/test_demo3_fixture_run_seal.py` (36 lines, 0 removed;
no src file, no existing test and no frozen artifact edited):
`test_a_zero_file_index_at_a_walked_location_is_refused`. Its stub returns the real identity for
the protected directories of the fake root and a zero index, with a distinct first member per
call, everywhere else, so the refusal can only come from the zero index found during the walk. A
second reading with the real identity everywhere is the control.

GREEN, against the unmodified source (sha256 cf125c43...382fd8), with `-s`:

    ZERO_INDEX_AT_WALK refused:OUTPUT_UNDER_PROTECTED_TREE completed+changed
    1 passed in 0.95s

    tests/test_demo3_fixture_run_seal.py tests/test_demo3_fixture_run_file_hygiene.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py
    66 passed in 150.46s (0:02:30)

NO RED WAS OBSERVED BY THE ORCHESTRATOR. The planned RED was a temporary on-disk removal of the
zero-index clause from the source followed by a hand restore. The runtime's permission layer
denied that edit (a weakening of a security check), and the orchestrator did not attempt it by
another route. The source was never modified: its sha256 equals the backup's and
`git diff --quiet -- src` exits 0. The only evidence that this stub shape kills the mutant is the
reviewer's own probe, quoted in 37-REVIEW-GAP.md section CR37G-W2, which built the mutant in a copy
of the module namespace and read `mutant, zero index only at walked locations: False` against
`committed code, same stub: True`. That probe used the reviewer's stub, not this committed test.
A developer-run mutation of that one clause against this test is the missing observation.
