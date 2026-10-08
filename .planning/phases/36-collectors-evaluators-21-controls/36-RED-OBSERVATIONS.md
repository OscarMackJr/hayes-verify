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

## 36-03 Task 1

Method: each RED selects one node id and runs it with a scratch pytest plugin that lives outside the
repository (`red_plugin.py` in the scratchpad, loaded with `-p red_plugin`, case chosen by the
`RED_CASE` environment variable). The plugin rebinds one attribute in memory after collection and
edits no repository file, so no `src` file was disarmed and there is nothing to back up or restore;
`git diff --quiet HEAD -- src` printed `EXIT=0` after the REDs.

Known defect, first run before any repair (`tests/test_demo3_comparison_kinds.py` and
`tests/test_demo3_synthetic_criteria_sweep.py`): `3 failed, 22 passed in 3.27s`. Failing node ids:
`tests/test_demo3_comparison_kinds.py::test_each_kind_returns_its_verdict_on_synthetic_criteria[ARTIFACT_PRESENT-MATCH-9]`
(`assert 'NOT_COMPARABLE' == 'MATCH'`, line 110);
`tests/test_demo3_comparison_kinds.py::test_each_kind_returns_its_verdict_on_synthetic_criteria[ARTIFACT_PRESENT-MISMATCH-10]`
(`assert 'NOT_COMPARABLE' == 'MISMATCH'`, line 110);
`tests/test_demo3_comparison_kinds.py::test_the_kinds_are_pure` (`assert 'NOT_COMPARABLE' == 'MATCH'`,
line 232, the same row). Reason: the two `KIND_CASES` rows carry criterion `{}` and
`demo3_comparison_kinds.artifact_present` requires `criterion["expected"] == "present"`.

Helper repair under S4 (`tests/demo3_synthetic_criteria.py`, backup sha256
`eae26ef9e17f58018d5d7fe10045aff0d858f1cc656cba94f592a307b1c0688e`):
removed `("ARTIFACT_PRESENT", SYNTHETIC_ONLY_VALUE_A, {}, MATCH),` and
`("ARTIFACT_PRESENT", None, {}, MISMATCH),`; added
`("ARTIFACT_PRESENT", SYNTHETIC_ONLY_VALUE_A, {"expected": "present"}, MATCH),` and
`("ARTIFACT_PRESENT", None, {"expected": "present"}, MISMATCH),`. The two-line comment above
`KIND_CASES` was rewritten (it said the non-scalar row "may be repaired there under S4"; it now says
the ARTIFACT_PRESENT rows carry the design record's own `expected` value `present` and that the last
ARTIFACT_PRESENT row is NOT_COMPARABLE because its criterion lacks that value). The third row
(`{"unreadable": ...}`, criterion `{}`, NOT_COMPARABLE) is unchanged: on the contract's terms its
NOT_COMPARABLE comes from the criterion lacking `expected`, which is correct.
After the repair: the two files `25 passed in 0.31s`.

Stop and ruling. The repair made `tests/test_demo3_fixture_content.py::test_every_synthetic_string_carries_the_sentinel_prefix`
fail (`['present', 'present']` unprefixed, line 219; set run `1 failed, 57 passed in 81.52s (0:01:21)`).
That is a forced change to an existing assertion, so execution stopped (D36-17). The developer ruled
R36-E1 in `36-EXECUTION-RULINGS.md`, committed alone at `202d2794c7`; selected (verbatim):
"Narrow the assertion (Recommended)".

R36-E1 edit, `tests/test_demo3_fixture_content.py` (before, then after):

    before:  for value in criterion.values():
                 strings.extend(value if isinstance(value, list) else [value])
    after:   for key, value in criterion.items():
                 if kind == "ARTIFACT_PRESENT" and key == "expected" and value == kinds.PRESENT:
                     continue  # R36-E1: the engine's own fixed token, not a synthetic value
                 strings.extend(value if isinstance(value, list) else [value])

plus one import line `import hayes_verify.demo3_comparison_kinds as kinds`. Nothing else in that file
changed; `len(sc.SYNTHETIC_VALUES) == 5` and the other assertion lines are as they were.

RED observations (node id, what was rebound, result, reason):

RED 1 - dispatch. Node
`tests/test_demo3_comparison_kinds.py::test_compare_dispatches_through_module_globals`; `kinds.compare`
rebound to a version that resolved every kind function once, before the test. `1 failed in 0.42s`;
`assert 'MATCH' == 'MISMATCH'` (line 207): the stubbed `field_equals` was not observed.

RED 2 - bool guard. Node
`tests/test_demo3_comparison_kinds.py::test_the_typed_reading_of_a_recorded_expected_string_is_pinned`;
`kinds.field_equals` rebound to a copy comparing `observed == value` without the type check.
`1 failed in 0.30s`; `assert 'MATCH' == 'MISMATCH'` (line 149, the integer 1 against `"true"`).

RED 3 - empty collection. Node
`tests/test_demo3_comparison_kinds.py::test_aggregation_over_an_empty_collection_never_matches`;
`kinds.aggregate` rebound to return MATCH for an empty EVERY. `1 failed in 0.24s`;
`assert 'MATCH' == 'MISMATCH'` (line 182).

RED 4 - totality. Node `tests/test_demo3_comparison_kinds.py::test_every_kind_is_total_on_hostile_input`;
`kinds.text_pattern_present` rebound to raise on None. `1 failed in 0.16s`; `ValueError: planted: a
kind that raises on None`.

RED 5 - planted sentinel. Node
`tests/test_demo3_synthetic_criteria_sweep.py::test_the_synthetic_sweep_fires_on_a_planted_file`;
`synthetic_value_problems` rebound to return `[]`. `1 failed in 0.13s`; `'.../planted_0.txt:SYNTHETIC_ONLY_VALUE_A' in []`
(line 56).

R36-E1 REDs (the narrowed node, `tests/test_demo3_fixture_content.py::test_every_synthetic_string_carries_the_sentinel_prefix`,
with `sc.KIND_CASES` replaced in memory by the scratch plugin):

RED 6 - a different unprefixed `expected` on an ARTIFACT_PRESENT row (`present_but_different`).
`1 failed`; `AssertionError ... ['present_but_different'] == []`, "Left contains one more item:
'present_but_different'".

RED 7 - the token `present` planted as `expected` on a FIELD_EQUALS row. `1 failed`;
`AssertionError ... ['present'] == []`, "Left contains one more item: 'present'".

GREEN for both: the same node, unplugged: `1 passed in 0.27s`.

GREENs: `tests/test_demo3_comparison_kinds.py tests/test_demo3_synthetic_criteria_sweep.py` `25 passed in 0.31s`.
Full Phase 36 set after the R36-E1 edit (fixture_content, module_surface, comparison_kinds, sweep) with
`tests/test_suite_shard_partition.py`: `58 passed in 123.51s (0:02:03)`. Task 1 commit `9f042dcba5`;
`tests/test_lint_line_length_regression.py` after it: `8 passed in 2.95s`.

## 36-03 Task 2

Method: as in Task 1, each RED selects one node id of `tests/test_demo3_control_collectors.py` and runs
it with the scratch plugin (`-p red_plugin`, `RED_CASE`); the plugin rebinds one attribute in memory
and edits no repository file, so no `src` file was disarmed, nothing needed a backup, and
`git diff --quiet HEAD -- src tests/demo3_fixture_content.py` printed `EXIT=0` after the REDs.

RED 1 - collector rebinding leg. Node
`tests/test_demo3_control_collectors.py::test_every_collector_is_resolved_through_module_globals`;
`collectors.collect_every_control` rebound to a version that resolved the 21 collector functions once,
before the test. `1 failed in 0.15s`; the stubbed `collector_ems_ctrl_009` was not observed (the real
bundle came back where the marker bundle was expected), line 525.

RED 2 - digest check bypassed. Node
`tests/test_demo3_control_collectors.py::test_the_injected_content_is_verified_against_the_phase_35_digest`;
`collectors.hashlib` replaced by a stub whose `sha256(data).hexdigest()` returns the observation digest
of the clean bytes that differ from `data` in at most one byte. `1 failed in 0.19s`; the repository
class case reports `set()` where `{('EMS-CTRL-009', 'S009_BRANCH_PROTECTION')}` was expected (the
changed byte passed verification), line 220.

RED 3 - planted extra key read. Node
`tests/test_demo3_control_collectors.py::test_collectors_read_only_phase_35_schema_fields`;
`undeclared_reads` rebound to return `[]`. `1 failed in 1.20s`; the planted reads of
`not_a_phase_35_field`, `not_a_record_field` and `not_a_top_level_field` through the recording mapping
were not reported (`assert [] == [('class', 'not_a_phase_35_field'), ...]`), line 426.

RED 4 - one changed expected fact. Node
`tests/test_demo3_control_collectors.py::test_each_collector_extracts_its_read_fact[EMS-CTRL-010]`;
the table entry for EMS-CTRL-010 changed from 2 to 3 in memory. `1 failed in 0.30s`; `assert 2 == 3`,
line 339.

Supplied-bytes note: the opaque bytes are non-JSON and non-UTF-8 (`\xff\xfe` prefix), built through
`build_case` with `demo2_fixture_corpus.artifact_bytes` and `sidecar` patched for the call so the
seam's digest is of those bytes; the seam refuses a `bytes` subclass, so the recording subclass
replaces the plain bytes in `observed_content` only after acquisition.

GREENs: `tests/test_demo3_control_collectors.py` `32 passed in 1.73s` (12 test functions, 21 parametrised extraction cases); the five Phase 36 test files with `tests/test_suite_shard_partition.py` `90 passed in 84.57s (0:01:24)`. Task 2 commit recorded in the plan summary.

## 36-04 R36-E2

The first 36-04 executor stopped before writing or committing anything (HEAD `660412b249`). The plan's
Task 1 says `test_no_presence_only_control_emits_pass` drives control 033 with a hypothetical test
criterion, after rebinding `_recorded_reason` to never apply, and that the outcome set is a subset of
{HUMAN_REVIEW_REQUIRED, FAIL}. A read-only probe (`probe1.py`, scratchpad) measured, for 033 under the
hypothetical entry (kind `TEXT_PATTERN_PRESENT`, expected `lockfile-pinned install command`,
`ruled_values` `{}`, ADMITTED): clean case UNSUPPORTED / `COMPARISON_NOT_COMPARABLE`; mismatch case
UNSUPPORTED / `COMPARISON_NOT_COMPARABLE`. The same probe measured the clean table as the plan states it
(PASS for 009, 010, 012, 013, 014, 015, 018, 019, 022, 039; HUMAN_REVIEW_REQUIRED for 011, 017, 020, 021,
042, 079; UNSUPPORTED with the recorded reason for 030, 033, 052, 062, 075), the 16 mismatch cases (ten
FIELD controls FAIL / `FIELD_VALUE_MISMATCH` with a detail, six presence controls FAIL /
`ARTIFACT_NOT_OBSERVED`), and the presence-only set {011, 017, 020, 021, 033, 042, 079}.

The developer ruled R36-E2, committed alone at `478fb7cfc8` in `36-EXECUTION-RULINGS.md`; selected
verbatim "Spy the comparison (Recommended)". Its recorded scope: only the 033 leg of
`test_no_presence_only_control_emits_pass`; in addition to the plan's rebinding of `_recorded_reason`,
the comparison is rebound in memory to return MATCH and then MISMATCH; a forced MATCH gives
HUMAN_REVIEW_REQUIRED and never PASS, a forced MISMATCH gives FAIL, the plan's subset assertion stands
over those forced results, and the unforced result, UNSUPPORTED with `COMPARISON_NOT_COMPARABLE`, is
asserted as well. No `src` file is edited. The test as committed rebinds `kinds.compare` through a
`pytest.MonkeyPatch.context()` inside the 033 leg only.

## 36-04 Task 1

Method: each RED selects one node id of `tests/test_demo3_control_evaluators.py` and runs it with the
scratch plugin (`-p red_plugin`, `RED_CASE`, `PYTHONPATH` the scratchpad); the plugin rebinds one
attribute in memory after collection and edits no repository file, so no `src` file was disarmed, no
backup or restore was needed, and `git diff --quiet HEAD -- src` printed `EXIT=0` after the REDs. The
REDs ran against the file holding all fifteen tests; the Task 1 commit holds the first eight, whose
code is identical.

RED 1 - `_is_presence_only` disarmed for the six asked presence controls. Node
`tests/test_demo3_control_evaluators.py::test_no_presence_only_control_emits_pass`. `1 failed in 0.47s`;
`assert {'FAIL', 'HUMAN_REVIEW_REQUIRED', 'PASS'} <= {'FAIL', 'HUMAN_REVIEW_REQUIRED'}` (the subset
assertion, line 246), extra item `'PASS'`. The test's own in-test leg (predicate always False, then
`pass_emitters` reports the six, then undone and it reports none) is green in the GREEN run.

RED 2 (R36-E2 second RED) - `_is_presence_only` disarmed for control 033 only, with the comparison
forced to MATCH by the test's 033 leg. Same node. `1 failed in 0.40s`;
`assert ('PASS', ['CRITERION_MATCHED']) == ('HUMAN_REVIEW_REQUIRED', ['PRESENCE_OBSERVED_HUMAN_REVIEW'])`
(line 235): 033 emits PASS.

RED 3 - `_threshold_not_ruled` never applies. Node
`tests/test_demo3_control_evaluators.py::test_an_unruled_value_emits_its_distinct_reason`.
`1 failed in 0.66s`; 010 reaches the comparison:
`('UNSUPPORTED', ['COMPARISON_NOT_COMPARABLE']) == ('UNSUPPORTED', ['THRESHOLD_NOT_DEVELOPER_RULED'])`
(line 326).

RED 4 - `_outcome_for_verdict` maps MISMATCH to PASS. Node
`tests/test_demo3_control_evaluators.py::test_a_clean_field_mismatch_is_fail_with_its_field_expected_and_observed[EMS-CTRL-009]`.
`1 failed in 0.27s`; `('PASS', ['CRITERION_MATCHED']) == ('FAIL', ['FIELD_VALUE_MISMATCH'])` (line 190).

GREEN: the same nodes unplugged inside the file runs below. `tests/test_demo3_control_evaluators.py` with
`tests/test_suite_shard_partition.py` for the Task 1 slice: `63 passed in 1.60s`. Task 1 commit
`af34d7e1d3` (the test file and `tests/suite_shards.json`).

## 36-04 Task 2

Same method. The plan names the predicate `_not_resolved_applicable`; the module's predicate is
`_applicability_not_resolved`, and that is the one disarmed.

RED 5 - `_applicability_unstamped` never applies. Node
`tests/test_demo3_control_evaluators.py::test_an_unstamped_or_unknown_stamped_record_is_refused`.
`1 failed in 76.31s`; the real records, unstamped, fall through to the next check:
`['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] != ['APPLICABILITY_SOURCE_UNSTAMPED']`
(line 488).

RED 6 - `_applicability_not_resolved` never applies. Node
`tests/test_demo3_control_evaluators.py::test_real_ems_authority_refuses_every_control_at_applicability`.
`1 failed in 78.34s`; `('PASS', ['CRITERION_MATCHED']) == ('UNSUPPORTED', [... 'RULE_ABSENT'])`: the
evaluators are called under real authority and the outcome is not the refusal.

RED 7 - the evaluator rebinding leg: `_evaluator_answer` rebound to a version that resolved the 21
evaluator functions once, before the test. Node
`tests/test_demo3_control_evaluators.py::test_every_evaluator_is_resolved_through_module_globals`.
`1 failed in 0.23s`; the rebound marker is not observed:
`('PASS', ['CRITERION_MATCHED']) == ('HUMAN_REVIEW_REQUIRED', ['REBOUND_MARKER'])` (line 691).

Test-side corrections before the GREEN (no src or earlier-test change): two assertions in
`test_evaluators_never_raise_on_hostile_input` were mine and wrong for the code's contract as 36-02
states it, and were corrected in the new file before its first commit: (a) a bundle naming another
control is refused by `evaluate_every_control` (filed under a different key), while `evaluate_control`
takes the control from the bundle itself; (b) a mapping entry that is a non-dict reads as
`CRITERIA_MALFORMED`, not as an absent entry. Runs before the fix: `1 failed, 58 passed in 81.90s` and
`1 failed, 58 passed in 79.57s`.

GREENs: `tests/test_demo3_control_evaluators.py` `59 passed in 79.92s (0:01:19)` (15 test functions; 21
cases of the first, 10 of the second, 16 of the fifth). The setup of the real-authority fixture is 78.87s
(the git reader over the EMS pin). The Phase 36 set (fixture_content, module_surface, comparison_kinds,
synthetic_criteria_sweep, control_collectors, control_evaluators), `tests/test_demo3_w1_reach.py` and
`tests/test_suite_shard_partition.py`: `154 passed in 235.19s (0:03:55)`. Task 2 commit `4a7cbf69be`.

## 36-05 R36-E3

Ruling record: `36-EXECUTION-RULINGS.md`, R36-E3, committed alone at `3a72e7d429`; selected verbatim
"Fix the module (Recommended)". The plan pre-registers that each value code, disarmed, falls to
`COMPARISON_NOT_COMPARABLE`.

Probe figures (scratchpad probe, the pre-edit file against the edited one, each value's check rebound
in memory to never apply, the value set to `NOT_RULED`):

    before  013 TAG_PATTERN   FAIL         FIELD_VALUE_MISMATCH
    before  042 PATTERN       FAIL         ARTIFACT_NOT_OBSERVED
    before  010 REVIEW_COUNT  UNSUPPORTED  COMPARISON_NOT_COMPARABLE
    before  013 AGGREGATION   UNSUPPORTED  COMPARISON_NOT_COMPARABLE
    after   013 TAG_PATTERN   UNSUPPORTED  COMPARISON_NOT_COMPARABLE
    after   042 PATTERN       UNSUPPORTED  COMPARISON_NOT_COMPARABLE
    after   010 REVIEW_COUNT  UNSUPPORTED  COMPARISON_NOT_COMPARABLE
    after   013 AGGREGATION   UNSUPPORTED  COMPARISON_NOT_COMPARABLE

RED, with the plan's follow-on unchanged and the module as committed at `f2353ba4e8` (sha256
`18b23e23bb5e4a7f1287e488fa703431580a4c029a0e8178a4b0919c9b9d3b4f`). Node
`tests/test_demo3_chain_load_bearing.py::test_the_check_is_load_bearing[PATTERN_NOT_DEVELOPER_RULED]`:
`1 failed in 0.37s`;
`AssertionError: ('FAIL', ('ARTIFACT_NOT_OBSERVED',), 'UNSUPPORTED', ('COMPARISON_NOT_COMPARABLE',))`.
The whole file read `1 failed, 19 passed in 0.37s` at that point.

The edit (one statement in `_kind_criterion`, `src/hayes_verify/demo3_control_evaluators.py`):

    -    values = _ruled_values(criterion)
    +    values = {
    +        value_id: (None if isinstance(value, str) and value == NOT_RULED else value)
    +        for value_id, value in _ruled_values(criterion).items()
    +    }

New sha256 `3b996a485464ecb9db37a9003f33a61282042a1fcfe1ffb237121dc9450f5a4d`.

GREEN: the same node `1 passed in 0.15s`; the file `20 passed in 0.36s`. After the edit,
`tests/test_demo3_module_surface.py` with `tests/test_demo1a_profile_boundaries.py`: `35 passed in 4.13s`;
ruff on the edited src file: `All checks passed!`. The edit is its own commit, `823b041a6b`
(`fix(36-05)`), listing exactly that one file.

## 36-05 R36-E4

Ruling record: `36-EXECUTION-RULINGS.md`, R36-E4, committed alone at `3a72e7d429`; selected verbatim
"Drive it on 033 (Recommended)". Probe figures: control 030 with `_recorded_reason` rebound in memory to
never apply gives `CRITERION_NOT_DEVELOPER_RULED` with the clean case's criteria and `CRITERIA_MALFORMED`
with a test entry; control 033 with a test entry for its design kind gives `UNSUPPORTED`,
`COMPARISON_NOT_COMPARABLE`. The leg as committed in `tests/demo3_degraded_matrix.py`:

    ("criterion", evaluators.RECORDED_REASON, "_recorded_reason",
     _drive_recorded_reason, _follows(*_NOT_COMPARABLE)),

with `_drive_recorded_reason` driving control 033 with the entry
`{decision ADMITTED, comparison_kind and expected from CRITERION_DESIGN, ruled_values {}}`. Leg result in
the 20-item file run: passed (`20 passed in 0.32s`). No forced comparison.

## 36-05 Task 1

Method: working-tree disarm of `src/hayes_verify/demo3_control_evaluators.py` (post-R36-E3 file, sha256
`3b996a48...0f5a4d` backed up in the scratchpad before each), one chain position removed from
`_EVIDENCE_QUALITY_CHECKS`, one node id run, position restored by hand with the Edit tool, sha256 compared
equal to the backup and `git diff --quiet HEAD -- src` printed `EXIT=0` before the next disarm. Node
`tests/test_demo3_degraded_inputs.py::test_degraded_input_never_yields_a_positive_outcome[<id>]`.

- `[EMS-CTRL-009-missing]`: `1 failed in 0.13s`;
  `('UNSUPPORTED', ('COMPARISON_NOT_COMPARABLE',), 'EVIDENCE_MISSING')`.
- `[EMS-CTRL-013-malformed]`: `1 failed in 0.30s`;
  `('UNSUPPORTED', ('COMPARISON_NOT_COMPARABLE',), 'EVIDENCE_MALFORMED')`.
- `[EMS-CTRL-022-conflicting]`: `1 failed in 0.32s`;
  `('UNSUPPORTED', ('COMPARISON_NOT_COMPARABLE',), 'EVIDENCE_CONFLICTING')`.
- `[EMS-CTRL-039-insufficient]`: `1 failed in 0.31s`; the outcome is positive:
  `('PASS', ('CRITERION_MATCHED',), 'EVIDENCE_INSUFFICIENT')`.
- `[EMS-CTRL-052-unsupported]`: `1 failed in 0.14s`; the recorded reason is kept:
  `('UNSUPPORTED', ('OWNER_ISSUED_RECORD_ONLY',), 'EVIDENCE_UNSUPPORTED')`.
- `[EMS-CTRL-075-tampered]`: `1 failed in 0.36s`; the recorded reason is kept:
  `('UNSUPPORTED', ('EMS_ISSUED_RECORD_ONLY',), 'EVIDENCE_TAMPERED')`.

GREEN: `tests/test_demo3_degraded_inputs.py` with `tests/test_suite_shard_partition.py`:
`287 passed in 5.24s`. Collected: 126, 126 and 21 items for the three parametrised tests, 276 in the file.
Probe tallies over the 126 cases: 21 of each of the six codes; 126 legs: 105 CODE_CHANGED, 21 CLEAN, 0
mismatches. Task 1 commit `6ebd91f2f4`.

## 36-05 Task 2

- Planted extra leg row (one position duplicated, scratchpad plugin, node
  `tests/test_demo3_chain_load_bearing.py::test_every_chain_position_has_exactly_one_load_bearing_leg`):
  `1 failed in 0.21s`; the helper reports
  `'duplicated': [('EVALUATOR_NOT_INVOKED', '_applicability_not_resolved')]`.
- Planted leg missing one position (same node): `1 failed in 0.13s`; the helper reports
  `'unlegged': [('EVALUATOR_NOT_INVOKED', '_applicability_not_resolved')]`.
- Working-tree disarm, `_applicability_unstamped` removed from `_APPLICABILITY_CHECKS` (sha256 compared
  equal after the hand restore, `EXIT=0`); node
  `tests/test_demo3_chain_load_bearing.py::test_the_check_is_load_bearing[APPLICABILITY_SOURCE_UNSTAMPED]`:
  `1 failed in 0.12s`; the leg fails at its declared-position check,
  `('APPLICABILITY_SOURCE_UNSTAMPED', '_applicability_unstamped') not in` the three remaining positions.

GREEN: `tests/test_demo3_chain_load_bearing.py` `20 passed in 0.32s` (17 load-bearing items). Phase 36 set
(fixture_content, module_surface, comparison_kinds, synthetic_criteria_sweep, control_collectors,
control_evaluators, degraded_inputs, chain_load_bearing, w1_reach, shard partition): `450 passed in
266.97s (0:04:26)`. `tests/test_lint_line_length_regression.py`: `8 passed in 4.43s`. Surface and
boundaries after the commits: `35 passed in 4.57s`. Task 2 commit `d3402d6d8f`.

## 36-06 R36-E5

First stop (HEAD `f5460cdd54`, nothing written or committed). The plan's
`test_no_src_file_spells_a_test_only_module_name` forbids every `TEST_ONLY_TOPS` member in every position
across `src/hayes_verify/**/*.py`. A read-only scratchpad probe over 84 src files found 6 string constants
equal to `"tests"` (path segments, none an import: `aa4_fixture_evidence_provider.py` 53,
`aa4_run_record_sink.py` 57, `demo0_control_support_matrix.py` 725, `demo0_runtime_gap_matrix.py` 1461,
`demo1a_platform_evidence_provider.py` 65, `demo1b_run.py` 110) and 0 hits for the four seam-module names.
The closure walk over the four demo3 src modules found 0 dynamic sites and no `TEST_ONLY_TOPS` member; the
only exact `TEST_ONLY_SEAM` constant in src is `demo3_control_evaluators.py` line 64.

Ruling `R36-E5`, committed alone at `5f75342037` in `36-EXECUTION-RULINGS.md`, selected verbatim "Split by
position (Recommended)". The test is implemented as ruled: the four seam-module names in every position
across all src; `tests` in import positions across all src (import, import-from, alias, the literal first
argument of `import_module` or `__import__`) and in every position inside `demo3_*` modules. Its body holds
the four planted cases (non-demo3 `import tests` fires; non-demo3 `"tests"` path constant only does NOT fire,
the ruled boundary; demo3-named source with a `"tests"` constant fires; non-demo3 source with a seam-module
name as a string constant fires) plus five further import forms. The AST count is eight and the planted
parametrisation collects six, as pre-registered.

## 36-06 Stops and denials

1. R36-E5 stop, above.
2. A runtime denial of a Bash call by the guard hook, whose text was `DENIED: Use ./.venv/Scripts/python.exe,
   never bare python (T-1-28).` The call carried a stray trailing bare-interpreter probe line that was never
   part of the plan; the hook refused the whole call before anything ran. Not retried in any form.
3. R36-E6 stop (below).
4. A denial of an Edit by the auto-mode classifier on the new schema (below, R36-E7). The edit did not apply.
   A background test command issued in the same call ran against the unmodified schema: node
   `tests/test_demo3_evaluator_output.py::test_a_seam_stamped_result_is_rejected_where_a_live_result_is_required`,
   `1 passed in 91.71s`. That run is a run against the unmodified schema, not a RED.

## 36-06 Task 1

Commit `da0316cc5e` (`tests/test_demo3_seam_isolation.py`, `tests/suite_shards.json`). File alone `13 passed in
1.50s`; with the shard partition `24 passed in 2.43s`. REDs, all in-memory through a scratchpad plugin, one node
each. Planted import forms, tops and the widening emptied (`FORBIDDEN_DYNAMIC` also emptied for dynamic):
`[direct]` `1 failed in 0.35s`, `[aliased]` `1 failed in 0.31s`, `[function_local]` `1 failed in 0.15s`,
`[from_tests]` `1 failed in 0.13s`, `[transitive]` `1 failed in 0.13s`, each `AssertionError: <name>`.
Observation recorded as it happened: `[dynamic]` PASSED under the first disarm (the tops and the widening
emptied), because emptying the tops does not disarm the dynamic check; with `FORBIDDEN_DYNAMIC` also emptied it
reads `1 failed in 0.15s`, `AssertionError: dynamic`, `assert []`.
`test_no_src_file_spells_a_test_only_module_name`: import positions blinded `1 failed in 0.77s` ("import of the
tests package"); position-blind variant `1 failed in 0.49s` (`['planted_segment.py: blind'] == []`); demo3-named
problems filtered `1 failed in 0.52s` ("tests inside a demo3 module"); seam names emptied `1 failed in 0.46s`
("seam name as a string"). `test_no_src_module_stamps_the_seam_marker` with the check blind to non-src paths:
`1 failed in 0.55s` ("a second occurrence in the evaluators").

## 36-06 R36-E6

Stop (HEAD `da0316cc5e`, builder untracked, src unchanged). Pool of 3024 wrappers (clean 21 plus 16 mismatch
plus all 126 degraded cases evaluated over all 21 controls plus the real-authority run, outcomes PASS 1113,
HUMAN_REVIEW_REQUIRED 680, UNSUPPORTED 1215, FAIL 16): 1 invalid against the fixture variant, the control 042
mismatch FAIL, whose `observed` was the workflow file text with four newline characters. Live variant: 3003 of
3024 invalid (seam-stamped, as expected).

Ruling `R36-E6`, committed alone at `6c4c7b621b`, selected verbatim "Digest, not text (Recommended)".
Where `rationale.summary` takes its text from, checked before editing: `_control_result_of` calls
`_summary_of(..., detail)` with the dict `_mismatch_detail` returned, passed through `_evaluate`; the raw
observed value does not reach it separately, so one function covered both.

RED, before the edit, plan expectation unchanged: node
`tests/test_demo3_evaluator_output.py::test_every_evaluator_output_validates_against_the_fixture_variant`,
`1 failed, 6 passed in 81.53s`, `AssertionError: ('mismatch', 'EMS-CTRL-042', 'FAIL')`, `assert False`.
Edit: src sha256 before `3b996a485464ecb9db37a9003f33a61282042a1fcfe1ffb237121dc9450f5a4d`, after
`0721f18be7ba298ac0af5d83daac08aa3a4497aa553bd0265dcda5ed4330a48a`; the diff (`git diff -U0 -- src`):

    +def _single_line(text: str) -> str:
    +    """The text unchanged, or its JSON-escaped form when it carries a control character."""
    +    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in text):
    +        return kinds.json.dumps(text)
    +    return text
    +
    +
    +def _observed_text(control_id: object, observed: object) -> str:
    +    """The observed fact as text. File text (the read of a text-pattern control) is carried as its
    +    sha256 digest reference and never as the text (R36-E6)."""
    +    if _design_kind(control_id) == kinds.TEXT_PATTERN_PRESENT and isinstance(observed, str):
    +        data = observed.encode("utf-8", errors="surrogatepass")
    +        return "sha256:" + collectors.hashlib.sha256(data).hexdigest()
    +    return _single_line(kinds.canonical_text(observed))
    -        "expected": _clip(kinds.canonical_text(expected)),
    -        "observed": _clip(kinds.canonical_text(observed)),
    +        "expected": _clip(_single_line(kinds.canonical_text(expected))),
    +        "observed": _clip(_observed_text(control_id, observed)),

`hashlib` and `json` are reached through the sibling modules because the module surface test pins this
module's direct import tops. GREEN: the file `7 passed in 85.60s`. The 042 `mismatch_detail` after the edit:
`{'read': 'workflow file text at the pinned SHA', 'expected': '["SYNTHETIC_ONLY_SCANNER_TOKEN"]', 'observed':
'sha256:eb3bd5206161bf8431d71d9e81a50d184e7b7ec594fdd59825ca2bb0d3a8cdd6'}`.
In-memory REDs of the new branches (scratchpad plugin, same node): digest branch swapped for the escaped text
`1 failed in 87.51s` (`AssertionError: ('mismatch', 'EMS-CTRL-042', 'on: push')`); escape made the identity
`1 failed in 82.65s` (`assert 'first\nsecond\tthird' == '"first\\nsecond\\tthird"'`); wrong digest
`1 failed in 81.27s` (`sha256:58274...` != `sha256:eb3bd...`). Re-runs before the src commit: module surface,
boundaries, control_evaluators, degraded_inputs, chain_load_bearing `390 passed in 106.35s`. Src commit
`360cff3b4e` (`fix(36-06)`), that one file.

## 36-06 R36-E7

Stop on a classifier denial. The plan's two on-disk schema REDs: the first Edit (live `"const"` widened to an
enum) was refused: `Permission for this action was denied by the Claude Code auto mode classifier. Reason:
[Security Weaken].` The schema sha256 stayed `5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776`,
equal to the backup. Ruling `R36-E7`, committed alone at `4b84500e72`, selected verbatim "In-memory REDs".

Departure from the plan's "edited working tree" wording, under R36-E7 (commit `4b84500e72`): the two schema REDs
are in-memory. A scratchpad plugin rebinds the builder's schema path to an in-memory object serving a weakened
copy of the bytes; no file is written and the schema on disk is never weakened.
- Live const widened to admit the seam marker: node
  `test_a_seam_stamped_result_is_rejected_where_a_live_result_is_required`, `1 failed in 86.13s`,
  `AssertionError: PASS` (the seam-stamped PASS is no longer refused by the live variant).
- One changed byte (`EMS_AUTHORITY` to `EMS_AUTHORITX`): node `test_the_committed_schema_is_the_builders_output`,
  `1 failed in 0.24s`, `At index 9750 diff: b'X' != b'Y'`.
Planted undeclared key, performed as the plan writes it (the plant, not a schema weakening): the plant disarmed
in memory (`inject_at` returns an unchanged copy), node `test_every_object_level_rejects_an_undeclared_key`,
`1 failed in 85.94s`, `AssertionError: ()` (the unplanted document is valid). GREEN for all three: the file
`7 passed in 85.60s`.

## 36-06 Task 2

Commit `47881c7cbd`: builder, schema, test file, manifest. Schema: 17976 bytes, sha256
`5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776`, no carriage return, `$id`
`https://hayes-verify.example/demo3/evaluator_output.schema.json`. Shard partition, `tests/test_demo3_w1_reach.py`
and `tests/test_demo2_layer_confinement.py` together: `1 failed, 28 passed in 90.86s`; the one failure was the
partition naming `tests/test_demo3_layer_hygiene.py` as on disk and unassigned (Task 3's file, not yet
committed); after Task 3 the partition read `15 passed in 2.16s` with the hygiene file.

## 36-06 Task 3

Commit `fbdf93755b`: `tests/test_demo3_layer_hygiene.py`, manifest. REDs, in-memory, node
`test_the_phase_36_sweeps_fire_on_planted_files`: token sweep disarmed `1 failed in 1.24s`, bare-word sweep
disarmed `1 failed in 0.40s`, Hayes-value sweep disarmed `1 failed in 0.45s`, each `AssertionError: assert []`.
Known-failure script written afresh in the session scratchpad; planted-unknown file
`failed=1 parsed=1 unknown=['tests/test_planted.py::test_not_known'] errors=0` exit 1; planted-known file
`failed=2 parsed=2 unknown=[] errors=0` exit 0.
Regression sample: (1) the eleven Phase 36 test files `458 passed in 262.03s (0:04:22)`; (2) boundaries, layer
confinement, w1 reach, support derivation, expected counts, shard partition, line-length gate, credential sweep
`115 passed in 517.55s (0:08:37)`, check `failed=0 parsed=0 unknown=[] errors=0` exit 0; (3) every
`tests/test_demo0_*.py` `2 failed, 1117 passed in 4493.90s (1:14:53)`, check
`failed=2 parsed=2 unknown=[] errors=0` exit 0 (the two known determinism ids).

## 36-07 Task 2

Task 1 is commit `98f8539780`: `tests/demo3_criteria_gate.py`, the review packet (58236 bytes) and the unruled
record (9754 bytes), all `A`. Its verify printed `(25, 'NOT_PERFORMED', 25, 25, [4, 4, 4, 4, 4, 4, 1], 11)`,
exit 0; `(Recommended)` counts 0 and 0; the design record sha256 occurs in both; no carriage return in any of the
three files.

Method: every RED selects one node id of `tests/test_demo3_criteria_gate.py` and runs it with a scratch pytest
plugin that lives outside the repository (`red_plugin.py` in the scratchpad, loaded with `-p red_plugin`, case
chosen by the `RED_CASE` environment variable, `PYTHONPATH` the scratchpad). The plugin rebinds one attribute of
the gate helper in memory after collection and edits no repository file. Departure from the plan's wording: the
plan words two REDs as a disarm of `FROZEN_DESIGN_RECORD_SHA256` (one hex digit, restore) and a one-character
change to one value question, both with a restore; both are in-memory here, so no tracked file was weakened, no
backup or restore was needed, and the dispatch of this plan forbade an on-disk disarm of a tracked file. The
node ids are in `tests/test_demo3_criteria_gate.py`; each RED is `1 failed`; the GREEN for all of them is the
unmodified file run, `16 passed in 85.76s (0:01:25)` (and, with the shard partition, `27 passed in 84.91s`).

- Packet planted figure. Case `packet_planted` (`packet_problems` returns no problem). Node
  `test_review_packet_is_the_renderers_output`, `1 failed in 85.17s (0:01:25)`,
  `assert 0 == 1 where 0 = len([])` (the one-figure planted copy is no longer reported).
- Planted conclusion sentence. Case `conclusion_sentence` (the conclusion pattern never matches). Node
  `test_review_packet_carries_no_agent_conclusion`, `1 failed in 0.23s`, `assert None` (the sentence planted in
  the record header is not found).
- Its excluded twin. Case `twin_excluded` (`agent_authored_checkpoint_text` returns its input). Same node,
  `1 failed in 0.25s`, `assert 'We conclude...be admitted.' not in ...` (the free-text twin inside a ruled
  variant is no longer excluded from the scanned scope).
- Design record digest. Case `digest` (first hex digit `2` replaced by `0`). Node
  `test_design_record_digest_is_pinned`, `1 failed in 0.38s`, `'275c8f5c6bc4...' == '075c8f5c6bc4...'` fails.
- One changed character in one value question. Case `value_question` (`What minimum` to `What Minimum` in
  `REVIEW_COUNT_010`). Node `test_the_value_questions_are_the_plans_verbatim_text`, `1 failed in 0.24s`,
  `AssertionError: REVIEW_COUNT_010`.
- Asked-item altered question or label. Case `asked_check` (`asked_item_problems` returns no problem). Node
  `test_asked_item_check_fires_on_an_altered_question_or_label`, `1 failed in 0.26s`,
  `assert [] == ['CRITERION_009: recorded question does not match QUESTIONS']`.
- Asked-item unoffered selection or bare Other. Same case. Node
  `test_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other`, `1 failed in 0.25s`,
  `assert [] == ["CRITERION_009: selection 'Maybe' is not offered or Other"]`.
- Hypothetical views depend on the offered value. Case `views_value` (the pick-1 value for `REVIEW_COUNT_010`
  is a boolean). Node `test_the_hypothetical_views_do_not_depend_on_which_offered_value`,
  `1 failed in 85.11s (0:01:25)`, the views differ (`fixture_evaluable_count` 15, `CRITERIA_MALFORMED`).
- Packet reading computed from the constants. Case `slot_text` (`_slot_text` returns a fixed string). Node
  `test_the_packet_states_each_reading_from_the_evaluators_own_constants`, `1 failed in 83.54s (0:01:23)`,
  `assert rendered != expected_packet` (a planted slot constant no longer changes the rendered section).
- Row transform against the evaluators. Case `transform` (every asked control stripped of CRITERIA_SOURCE
  whatever its criterion gate code). Node `test_post_criteria_rows_agree_with_criterion_availability`,
  `1 failed in 87.71s (0:01:27)`, 196 further disagreements, first
  `EMS-CTRL-009 ('Do not admit',) code CRITERION_NOT_ADMITTED`.
- Questions neutral and pinned. Case `question_tail` (a preference word appended to one question). Node
  `test_questions_are_pinned_neutral_and_within_tool_limits`, `1 failed in 0.49s`, the question no longer ends
  with the common tail (`AssertionError: CRITERION_009`).
- Label to value mapping. Case `bool_count` (a boolean mapped for `REVIEW_COUNT_010` label `2`). Node
  `test_every_offered_label_maps_to_a_contract_value`, `1 failed in 0.25s`, `(<class 'bool'> is int)`.
- Targets. Case `target` (`LINK_MINIMUM_014` retargeted to control 033). Node
  `test_items_target_exactly_the_sixteen_controls_and_their_value_ids`, `1 failed in 0.22s`.
- Questions shown as asked. Case `packet_question` (one word of the `PATTERN_042` question changed). Node
  `test_the_packet_shows_the_questions_exactly_as_they_will_be_asked`, `1 failed in 0.23s`,
  `AssertionError: PATTERN_042`.
- Record shape. Case `ruled_variant` (returns its input). Node `test_checkpoint_record_shape_unruled_and_ruled`,
  `1 failed in 0.26s`, `assert None == 'Admit as proposed'`.
- Never auto-approvable. Case `header` (`checkpoint_header` returns an empty string). Node
  `test_checkpoint_record_states_it_is_never_auto_approvable`, `1 failed in 0.24s`,
  `assert 'has not been performed' in ''`.
- Not performed until a ruling exists. Case `state` (`checkpoint_state` always `PERFORMED`). Node
  `test_checkpoint_state_is_not_performed_until_a_ruling_exists`, `1 failed in 0.22s`,
  `assert 'PERFORMED' == 'NOT_PERFORMED'`.

Disclosure: the `conclusion_sentence`/`twin_excluded` pair and the `digest` RED were launched as two tool calls in
one block; each reports its own `1 failed` and no result is mixed. Every later test process was launched alone.

AST count of `tests/test_demo3_criteria_gate.py`: 16 top-level test functions. Shard-3 gains the file in sorted
position; `tests/test_suite_shard_partition.py` `11 passed`.

Commit `6f75f6adf3`: the test file, the manifest row and this section, listed `A`, `M`, `M`.

## 36-07 pre-gate regression sample

Questions digest (sha256 of the canonical JSON of the item ids, headers, questions, offered options and option
descriptions, as computed by `test_questions_are_pinned_neutral_and_within_tool_limits`):
`2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`.

Both runs one background process at a time, process count 0 before each launch; the known-failure check is the
session script run over each output file.
- (1) the twelve Phase 36 test files together (the eleven earlier files and `tests/test_demo3_criteria_gate.py`):
  `474 passed in 358.60s (0:05:58)`; check `failed=0 parsed=0 unknown=[] errors=0` exit 0.
- (2) `tests/test_demo3_design_gate.py`, `tests/test_demo3_design_ruling_record.py`,
  `tests/test_demo3_expected_counts.py`, `tests/test_demo3_support_derivation.py`,
  `tests/test_demo1a_profile_boundaries.py`, `tests/test_suite_shard_partition.py`,
  `tests/test_lint_line_length_regression.py`: `95 passed in 451.03s (0:07:31)`; check
  `failed=0 parsed=0 unknown=[] errors=0` exit 0, so the failed ids (none) are a subset of the known set.
`git diff --quiet c8f82276c4 HEAD -- src docs/demo3` printed `EXIT=0`; the porcelain count is 266 (N0).

## 36-12 Task 1 and Task 2

Gap closure PG-CR-01 and PG-WR-10 under R36-E8. N0 = 266. `git diff --quiet K HEAD -- src tests docs/demo3`
(K `b75c7036e8`) printed `EXIT=0` at the start. New file `tests/test_demo3_pregate_refusals.py`: four top-level test
functions, 171 items (168 in the first). The Task 1 verify command printed
`([('UNSUPPORTED', ('EVIDENCE_MALFORMED',))], 8, 6, 13, 17)` and exited 0.

RED-A, on the unfixed tree (HEAD `fadc034287`, test file and helper uncommitted), one node id each, each `1 failed`:
- `test_a_class_status_outside_the_contract_is_refused_for_every_control[EMS-CTRL-011-unknown]`,
  `1 failed in 0.17s`, `AssertionError: ('FAIL', ('ARTIFACT_NOT_OBSERVED',), 'EVIDENCE_MALFORMED')`.
- `test_the_collector_reports_a_class_status_outside_the_contract`, `1 failed in 0.14s`,
  `AssertionError: ('EMS-CTRL-009', 'absent', [])` and `assert 'ACQUISITION_OUTPUT_MALFORMED' in []`.
- `test_the_evaluators_require_an_admitted_class_status`, `1 failed in 0.19s`,
  `AssertionError: ('EMS-CTRL-009', 'deleted', (('PASS', ('CRITERION_MATCHED',), 'EVIDENCE_MALFORMED'),))`
  (the clean result).
- `test_hostile_acquisition_output_never_yields_a_finding`, `1 failed in 0.16s`, pass one, control
  `EMS-CTRL-011`, output `{'classes': {'EMS_REPOSITORY_EVIDENCE': {'observations': 5, 'records': 'x', 'status': 7}}}`
  with the clean content, `assert 'FAIL' == 'UNSUPPORTED'` (009 and 010 passed pass one at K).

GREEN after the fix: the new file `171 passed in 1.54s`.

Src commit `76aea3dbad` (`demo3_control_collectors.py`, `demo3_control_evaluators.py`, both `M`). Before commit the
Phase 36 set including the new file read `645 passed in 389.46s (0:06:29)`. G7 after the commit: boundaries
`23 passed in 3.60s`; line-length gate `8 passed in 3.07s`; ruff on the two modules `All checks passed!`. S5
`EXIT=0`, conftest check `0`, porcelain 268 (N0 plus the two uncommitted test-side files).

RED-B, in memory, plugin `red_plugin.py` in the session scratchpad loaded with `-p red_plugin`, case by `RED_CASE`,
`PYTHONPATH` the scratchpad; no tracked file edited (`git diff --quiet HEAD -- src` `EXIT=0`):
- `collector_status` (`collectors._status_in_contract` always True). Node
  `test_the_collector_reports_a_class_status_outside_the_contract`, `1 failed in 0.16s`,
  `AssertionError: ('EMS-CTRL-009', 'absent', [])`.
- `evaluator_status` (`evaluators._status_outside_allow_list` always False). Node
  `test_the_evaluators_require_an_admitted_class_status`, `1 failed in 0.15s`,
  `AssertionError: ('EMS-CTRL-009', 'deleted', (('PASS', ('CRITERION_MATCHED',), 'EVIDENCE_MALFORMED'),))`.
- `both_status` (both rebinds). Node
  `test_a_class_status_outside_the_contract_is_refused_for_every_control[EMS-CTRL-011-unknown]`,
  `1 failed in 0.30s`, `AssertionError: ('FAIL', ('ARTIFACT_NOT_OBSERVED',), 'EVIDENCE_MALFORMED')`; node
  `test_hostile_acquisition_output_never_yields_a_finding`, `1 failed in 0.17s`, pass one at `EMS-CTRL-011`,
  `assert 'FAIL' == 'UNSUPPORTED'`.
- Each layer holds without the other: with `collector_status` alone the 011 end-to-end node `1 passed in 0.18s`;
  with `evaluator_status` alone `1 passed in 0.12s`.
- `evaluator_009_pass` (`evaluators.evaluator_ems_ctrl_009` returns the pass outcome with `CRITERION_MATCHED`), after
  the pre-registered edit. Node `tests/test_demo3_control_evaluators.py::test_evaluators_never_raise_on_hostile_input`,
  `1 failed in 0.37s`, `AssertionError: {'control_id': 'EMS-CTRL-009', 'problems': 'x'}` at
  `assert body is None or body["outcome"] == "UNSUPPORTED", hostile` (`'PASS' == 'UNSUPPORTED'`).

GREEN, no plugin: the new file `171 passed in 2.25s`; `tests/test_demo3_control_evaluators.py`,
`tests/test_demo3_layer_hygiene.py` and `tests/test_suite_shard_partition.py` together `74 passed in 105.16s (0:01:45)`.
Pre-registered edits only: one additive two-line edit in the hostile evaluator test, the layer-hygiene stem line and
`== 21` at both sites, and the shard row `tests/test_demo3_pregate_refusals.py` in `shards[2].files`.
Tests commit `94d1a15041`. Line-length gate after it: `8 passed in 2.73s`.

## 36-13 Task 1

Gap closure PG-CR-02 (control 013) under R36-E8. N0 = 266. New test
`test_control_013_never_drops_a_tag_ruleset` in `tests/test_demo3_pregate_refusals.py`: fourteen labelled replies,
each under EVERY and ANY, wrapper outcome and codes first, collector bundle second.

RED-A, on the unfixed tree (HEAD `f9c3e20356`, test uncommitted), one node id, `1 failed in 0.21s`:
`AssertionError: (('good_and_tag_without_conditions', 'EVERY'), ('PASS', ('CRITERION_MATCHED',)),
('UNSUPPORTED', ('EVIDENCE_MALFORMED',)))` (the four rows before it kept their outcome at K).

GREEN after the fix (`_tag_includes_of` behind `_read_fact`): the node `1 passed in 0.49s`; ruff on the two files
`All checks passed!`. Phase 36 set including the new file, before the src commit: `646 passed in 380.47s (0:06:20)`.
Src commit `0783ef3b25` (`demo3_control_collectors.py`, `M`). G7 after the commit: boundaries `23 passed in 3.16s`;
line-length gate `8 passed in 2.55s`. S5 `EXIT=0`, conftest check `0`, porcelain 267 (N0 plus the one
uncommitted test file).

RED-B, in memory, plugin `red_plugin.py` in the session scratchpad loaded with `-p red_plugin`, case `tag_includes`
(`collectors._tag_includes_of` rebound to a stub with K's behaviour), `PYTHONPATH` the scratchpad; no tracked file
edited. Node `test_control_013_never_drops_a_tag_ruleset`, `1 failed in 0.14s`,
`AssertionError: (('good_and_tag_without_conditions', 'EVERY'), ('PASS', ('CRITERION_MATCHED',)),
('UNSUPPORTED', ('EVIDENCE_MALFORMED',)))`. GREEN without the plugin: `1 passed` (above).
Tests commit `4c713520b1` (the test file and this ledger; S5 `EXIT=0`, conftest check `0`, porcelain 266 = N0,
`git diff --quiet HEAD~1 HEAD -- src` `EXIT=0`). Line-length gate after it: `8 passed in 2.12s`.

## 36-13 Task 2

Gap closure PG-WR-01 (presence reads 020, 021, 079) under R36-E8. New test
`test_presence_reads_refuse_a_reply_of_the_wrong_shape`: 29 replies in two passes (pass one outcome and codes in the
table's order, pass two observed fact and slot problems), then the clean and mismatch cases of the three controls.

RED-A, on the unfixed tree (HEAD `4c713520b1`, test uncommitted), one node id, `1 failed in 0.17s`, pass one:
`AssertionError: (('EMS-CTRL-020', {}), ('FAIL', ('ARTIFACT_NOT_OBSERVED',)), ('UNSUPPORTED', ('EVIDENCE_MALFORMED',)))`
(the three 020 rows before it, MIT, `{"license": null}` and `{"license": {"spdx_id": null}}`, kept their outcome at K).

GREEN after the fix (`_presence_of` behind `_read_fact`, and exactly the four pre-registered edits to
`tests/test_demo3_control_collectors.py`): the new node and the collectors file `33 passed in 1.48s`; ruff on the three
edited files `All checks passed!`. Phase 36 set including the new file, before the src commit:
`647 passed in 348.68s (0:05:48)`. Src commit `55ccd91b0f` (`demo3_control_collectors.py` and
`tests/test_demo3_control_collectors.py`, both `M`); its removed test lines are exactly the four old lines of the
plan. G7 after the commit: boundaries `23 passed in 2.57s`; line-length gate `8 passed in 3.19s`. S5 `EXIT=0`,
conftest check `0`, porcelain 267 (N0 plus the one uncommitted test file).

RED-B, in memory, plugin `red_plugin.py`, case `presence` (`collectors._presence_of` rebound to a stub with K's
behaviour: the value at the path, or None when absent, never a problem), no tracked file edited. Node
`test_presence_reads_refuse_a_reply_of_the_wrong_shape`, `1 failed in 0.28s`,
`AssertionError: (('EMS-CTRL-020', {}), ('FAIL', ('ARTIFACT_NOT_OBSERVED',)), ('UNSUPPORTED', ('EVIDENCE_MALFORMED',)))`
in pass one. GREEN without the plugin: `33 passed in 1.48s` (above).
Tests commit `1153c64a65` (the test file and this ledger; S5 `EXIT=0`, conftest check `0`, porcelain 266 = N0,
`git diff --quiet HEAD -- src` `EXIT=0`). Line-length gate after it: `8 passed in 2.24s`.

## 36-13 Task 3

Gap closure PG-WR-02 (control 039) under R36-E8. New test `test_control_039_counts_only_published_shape_reviewers`:
twelve labelled replies; per row the wrapper's outcome and codes first, then the observed fact, then the
`S039_ENVIRONMENTS` slot problems (outcome first so that RED-A shows the PASS the plan pre-registers).

RED-A, on the unfixed tree (HEAD `1153c64a65`, test uncommitted), one node id, `1 failed in 0.17s`:
`AssertionError: ('reviewers_null_members', ('PASS', ('CRITERION_MATCHED',)), ('UNSUPPORTED', ('EVIDENCE_MALFORMED',)))`
(the six rows before it kept their outcome, observed fact and problems at K).

GREEN after the fix (`_reviewer_totals_of` behind `_read_fact`): the whole new file `174 passed in 3.20s`; ruff on the two
files `All checks passed!`. Phase 36 set including the new file, before the src commit:
`648 passed in 351.74s (0:05:51)`. Src commit `5ce315ca5a` (`demo3_control_collectors.py`, `M`). G7 after the
commit: boundaries `23 passed in 2.40s`; line-length gate `8 passed in 2.26s`. S5 `EXIT=0`, conftest check `0`,
porcelain 267 (N0 plus the one uncommitted test file).

RED-B, in memory, plugin `red_plugin.py`, case `reviewer_totals` (`collectors._reviewer_totals_of` rebound to a stub
with K's behaviour: the length of any `reviewers` list, 0 for anything else), no tracked file edited. Node
`test_control_039_counts_only_published_shape_reviewers`, `1 failed in 0.18s`,
`AssertionError: ('reviewers_null_members', ('PASS', ('CRITERION_MATCHED',)), ('UNSUPPORTED', ('EVIDENCE_MALFORMED',)))`.
`git diff --quiet HEAD -- src` `EXIT=0` after the disarm.

Final runs, no plugin: the whole new file `174 passed in 2.73s`; `tests/test_suite_shard_partition.py`
`11 passed in 1.03s`. The new file defines seven test functions (AST): the four of 36-12 and
`test_control_013_never_drops_a_tag_ruleset`, `test_presence_reads_refuse_a_reply_of_the_wrong_shape`,
`test_control_039_counts_only_published_shape_reviewers`.
Tests commit `8ca18fadc3`. Line-length gate after it: `8 passed in 2.82s`.

## 36-14 Task 1

Gap closure PG-WR-03 (slot ownership) under R36-E8. N0 = 266; HEAD at dispatch `d84332456a`. New test
`test_content_is_bound_to_the_slot_its_phase_35_record_names` in `tests/test_demo3_pregate_refusals.py`: the clean
case (all 21 bundles `problems == []`), then `rekey_published_shape`, `rekey_original_omitted`, `rekey_mirror`,
`source_names_no_slot`, `source_names_two_slots` and `supplied_entry_slot_replaced` (to `S052_ATTRIBUTION_RECORD` and to
None), each row asserting first that the re-keyed bytes reached neither `json.loads` (by identity, through a spy) nor
`decode`, then the named controls' wrapper and slot problems, then that every other control's wrapper equals the clean one.

RED-A, on the unfixed tree (HEAD `d84332456a`, test uncommitted), one node id, `1 failed in 0.15s`, at the first
assertion of `rekey_published_shape`: `AssertionError: ('rekey_published_shape', 'json.loads got the bytes')`
(the clean case passed; the re-keyed bytes verified by digest and reached `json.loads`). A first draft asserted the
decode first and failed at the same row on `('rekey_published_shape', 'the re-keyed bytes were decoded')` because
`json.loads` itself decodes bytes; the order was swapped so the failing assertion is the one the plan names.

GREEN after the fix (`SLOT_RECORD_MISMATCH`, `_slot_is_bound`, the token in the evaluators' `_CONFLICT_PROBLEMS`, and the
two pre-registered count edits in `tests/test_demo3_module_surface.py`, 13 to 14 and 6 to 7): the new node,
`tests/test_demo3_module_surface.py` and `tests/test_demo3_control_collectors.py` together `45 passed in 4.26s`; ruff on
the four edited files `All checks passed!`. Every pre-registered After value was reproduced at the first run.
Phase 36 set including the new file, before the src commit: `649 passed in 360.87s (0:06:00)`.
Src commit `5f76598a4a` (`demo3_control_collectors.py`, `demo3_control_evaluators.py`, `tests/test_demo3_module_surface.py`,
all `M`; the module-surface diff removes exactly the two pre-registered lines). G7 after the commit: boundaries
`23 passed in 3.00s`; line-length gate `8 passed in 2.04s`. S5 `EXIT=0`, conftest check `0`, porcelain 267 (N0 plus
the one uncommitted test file).

RED-B, in memory, plugin `red_plugin.py` in the session scratchpad loaded with `-p red_plugin`, case `slot_binding`
(`collectors._slot_is_bound` rebound to a stub that always answers True), `PYTHONPATH` the scratchpad; no tracked file
edited (`git diff --quiet HEAD -- src` `EXIT=0` after). Node
`test_content_is_bound_to_the_slot_its_phase_35_record_names`, `1 failed in 0.15s`,
`AssertionError: ('rekey_published_shape', 'json.loads got the bytes')`. GREEN without the plugin: `45 passed in 4.26s`
(above).
Tests commit `9a7b5ac6eb` (the test file and this section; S5 `EXIT=0`, conftest check `0`, porcelain 266 = N0).
Line-length gate after it: `8 passed in 2.32s`.

## 36-14 Task 2

Gap closure PG-WR-07 (repeated evidence record id) under R36-E8. New test
`test_a_repeated_record_id_in_a_class_entry_is_refused`: three rows on the `EMS_REPOSITORY_EVIDENCE` entry of the clean
case (a copy of the S009 record with the digest of `b"other"`, an exact copy of it, an exact copy of the S009
observation); the 15 repository-class controls (derived from `fx.CLASS_BY_CONTROL`, asserted to be 15) each asserted
for wrapper outcome and codes, then bundle `problems` and `observed`; the six others equal their clean wrapper.

RED-A, on the unfixed tree (HEAD `9a7b5ac6eb`, test uncommitted), one node id, `1 failed in 0.15s`:
`AssertionError: ('repeated_record_other_digest', 'EMS-CTRL-009', ('PASS', ('CRITERION_MATCHED',)),
('UNSUPPORTED', ('EVIDENCE_CONFLICTING',)))`.

GREEN after the fix (`RECORD_ID_NOT_UNIQUE`, `_repeated_record_id`, the class-level problem in `_collect`, the token in
the evaluators' `_CONFLICT_PROBLEMS`, and the pre-registered count edit `== 14` to `== 15`): the new node,
`tests/test_demo3_module_surface.py` and `tests/test_demo3_degraded_inputs.py` together `289 passed in 6.03s`; ruff on
the four edited files `All checks passed!`; the import-time counts print `15 7`. Phase 36 set including the new file,
before the src commit: `650 passed in 373.12s (0:06:13)`. Src commit `d9e92b53d6` (`demo3_control_collectors.py`,
`demo3_control_evaluators.py`, `tests/test_demo3_module_surface.py`, all `M`; the module-surface diff removes exactly the
`== 14` line). G7 after the commit: boundaries `23 passed in 2.55s`; line-length gate `8 passed in 2.03s`. S5
`EXIT=0`, conftest check `0`, porcelain 267 (N0 plus the one uncommitted test file).

RED-B, in memory, plugin `red_plugin.py`, case `repeated_id` (`collectors._repeated_record_id` rebound to a stub that
always answers False), no tracked file edited (`git diff --quiet HEAD -- src` `EXIT=0` after). Node
`test_a_repeated_record_id_in_a_class_entry_is_refused`, `1 failed in 0.13s`,
`AssertionError: ('repeated_record_other_digest', 'EMS-CTRL-009', ('PASS', ('CRITERION_MATCHED',)),
('UNSUPPORTED', ('EVIDENCE_CONFLICTING',)))`. GREEN without the plugin: `289 passed in 6.03s` (above).

## 36-14 Task 3

Gap closure PG-WR-06 (applicability record bound to its control, code and citations validated) under R36-E8. Three new
tests in `tests/test_demo3_pregate_refusals.py`:
`test_an_applicability_record_is_bound_to_its_control` (rows seam, bound, misbound_unknown, misbound_other,
ems_stamp_without_control, unknown_key, then the real records: real_filed_under_another and real_own for all 21),
`test_an_applicability_code_or_citation_is_validated_before_it_is_echoed` (free_text_code, lower_case_code,
citation_bad_commit, citation_path_traversal, citation_valid, then the equivalence with the frozen `condition_code` and
`applicability_rule_citation` definitions validated with `jsonschema` over a corpus of 19 codes and 57 citations), and
`test_the_real_resolver_records_carry_only_the_admitted_keys`. The real resolver records come from
`gate.real_applicability_records`, cached once per process (about 85 s).

RED-A, on the unfixed tree (HEAD `49c03eeecf`, tests uncommitted), one node id each:
- `test_an_applicability_record_is_bound_to_its_control`, `1 failed in 0.26s`:
  `AssertionError: ('misbound_unknown', ('PASS', ('CRITERION_MATCHED',)), ('UNSUPPORTED', ('APPLICABILITY_RECORD_MALFORMED',)))`
  (seam and bound passed at K).
- `test_an_applicability_code_or_citation_is_validated_before_it_is_echoed`, `1 failed in 0.40s`:
  `AssertionError: ('free_text_code', ('UNSUPPORTED', ('EVALUATOR_NOT_INVOKED', 'free text with<newline>newline')),
  ('UNSUPPORTED', ('APPLICABILITY_RECORD_MALFORMED',)))` (the echoed text; `<newline>` stands for the line break
  inside the quoted text).
- `test_the_real_resolver_records_carry_only_the_admitted_keys`, green before the fix: `1 passed in 87.01s (0:01:27)`.

GREEN after the fix (`_APPLICABILITY_RECORD_KEYS`, `_code_is_well_formed`, `_citation_is_well_formed`,
`_applicability_malformed`, `_applicability_misbound` called by `_evaluate` through `globals()`, evaluators module only,
and the pre-registered edit to the `records = ...` line of `tests/test_demo3_module_surface.py`): the new file and
`tests/test_demo3_module_surface.py` together `191 passed in 85.53s (0:01:25)`; ruff on the three edited files
`All checks passed!`. Every pre-registered After value was reproduced at the first run; the equivalence corpus agreed
with the frozen definitions in every case. Phase 36 set including the new file, before the src commit:
`653 passed in 445.42s (0:07:25)`. Src commit `0a9cb9fd71` (`demo3_control_evaluators.py`,
`tests/test_demo3_module_surface.py`, both `M`; the module-surface diff removes exactly the `dict.fromkeys` line).
G7 after the commit: boundaries `23 passed in 3.36s`; line-length gate `8 passed in 2.48s`. The import-time counts
print `4 17`.

RED-B, in memory, plugin `red_plugin.py`, no tracked file edited:
- `misbound` (`evaluators._applicability_misbound` always False). Node
  `test_an_applicability_record_is_bound_to_its_control`, `1 failed in 0.23s`,
  `AssertionError: ('misbound_unknown', ('PASS', ('CRITERION_MATCHED',)), ('UNSUPPORTED', ('APPLICABILITY_RECORD_MALFORMED',)))`.
- `record_keys` (`evaluators._APPLICABILITY_RECORD_KEYS` without `resolution_basis`). Node
  `test_the_real_resolver_records_carry_only_the_admitted_keys`, `1 failed in 85.80s (0:01:25)`,
  `AssertionError: ('EMS-CTRL-009', ('UNSUPPORTED', ('APPLICABILITY_RECORD_MALFORMED',)), ('UNSUPPORTED',
  ('EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT')))` (a real record refused as malformed).
- `code_shape` (`evaluators._code_is_well_formed` always True). Node
  `test_an_applicability_code_or_citation_is_validated_before_it_is_echoed`, `1 failed in 0.87s`,
  `AssertionError: ('free_text_code', ('UNSUPPORTED', ('EVALUATOR_NOT_INVOKED', 'free text with<newline>newline')), ...)`.
`git diff --quiet HEAD -- src` `EXIT=0` after the disarms.

Final runs, no plugin: the whole new file `179 passed in 88.51s (0:01:28)`; `tests/test_suite_shard_partition.py`
`11 passed in 1.02s`. The new file defines twelve test functions (AST): the seven of 36-12 and 36-13 and
`test_content_is_bound_to_the_slot_its_phase_35_record_names`,
`test_a_repeated_record_id_in_a_class_entry_is_refused`, `test_an_applicability_record_is_bound_to_its_control`,
`test_an_applicability_code_or_citation_is_validated_before_it_is_echoed`,
`test_the_real_resolver_records_carry_only_the_admitted_keys`.
Tests commits: Task 2 `49c03eeecf` (line-length gate after it `8 passed in 2.04s`), Task 3 `d09081aa3f` (the test file and
this ledger; S5 `EXIT=0`, conftest check `0`, porcelain 266 = N0, `git diff --quiet HEAD -- src` `EXIT=0`).
Line-length gate after the Task 3 tests commit: `8 passed in 2.14s`.

## 36-15 Task 1

PG-WR-04 (R36-E8): a FAIL's `mismatch_detail` always validates against its own schema. Test node
`tests/test_demo3_pregate_refusals.py::test_a_fail_detail_always_validates_against_its_own_schema`: seven control 018
rows in the order `empty`, `leading_space`, `trailing_space`, `no_break_space`, `clip_leaves_edge_space`, `plain`,
`control_character`; per row the assertion order is outcome and codes, validity under the fixture variant, then the
exact `mismatch_detail`.

RED-A on the unfixed tree (src at K plus 36-12..36-14), no plugin:
- `1 failed in 0.36s`: `AssertionError: ('empty', 'the wrapper does not validate', {...})` at the schema-validity
  assertion of the first row `""` (its outcome and codes already held: FAIL / FIELD_VALUE_MISMATCH).

Fix: `_needs_escape` (empty, first or last character whitespace by `str.isspace()`, or a character below U+0020 or
U+007F), `_single_line` resolves it through `globals()`, `_observed_text` no longer normalises, `_mismatch_detail`
clips `read`, `expected` and `observed` first and normalises second. Evaluators module only; ruff on it and the test
file `All checks passed!`.

GREEN: the node `1 passed in 0.22s`. Phase 36 set including the new node, before the src commit (G7 1):
`654 passed in 465.67s (0:07:45)`. Src commit `cbde0126a6` (`M src/hayes_verify/demo3_control_evaluators.py` only).
G7 after the commit: `tests/test_demo1a_profile_boundaries.py` `23 passed in 3.09s`;
`tests/test_lint_line_length_regression.py` `8 passed in 3.82s`. `git diff --quiet "$K" HEAD -- docs/demo3
src/hayes_verify/demo3_comparison_kinds.py` `EXIT=0`; S5 `EXIT=0`; conftest check `0`.

RED-B, in memory, plugin `red_plugin.py`, case `needs_escape` (`evaluators._needs_escape` rebound to K's rule, True only
for a control character): same node, `1 failed in 0.23s`,
`AssertionError: ('empty', 'the wrapper does not validate', {...})` at the first row on the validity assertion.
GREEN without the plugin: `1 passed in 0.23s`. `git diff --quiet HEAD -- src` `EXIT=0` after the disarm.
Tests commit `c863f7e444` (the test file and this ledger; porcelain 266 = N0); line-length gate after it
`8 passed in 2.83s`.

## 36-15 Task 2

PG-WR-05 under R36-E9 ("Digest these too"): for controls 013 and 079 only, a FAIL's observed value in
`mismatch_detail` (and so in the rationale summary) is the sha256 digest reference of its canonical form. Test node
`tests/test_demo3_pregate_refusals.py::test_controls_013_and_079_carry_a_digest_reference_for_the_observed_value`:
five rows in the plan's order: `fx.mismatch_case("EMS-CTRL-013")` first, 013 with a tag include of
`[SYNTHETIC_ONLY_VALUE_A, SYNTHETIC_ONLY_VALUE_B]`, `fx.mismatch_case("EMS-CTRL-079")`, the 009, 010, 014, 039 and 018
mismatch cases (canonical text unchanged), and the 042 mismatch case (the R36-E6 file-text digest, unchanged).
Assertion order within a row: outcome and codes, the exact `observed` text, no observed string in the detail or the
summary, `read` and `expected` unchanged.

RED-A on the tree as it stood (after `cbde0126a6`), no plugin: `1 failed in 0.48s`,
`AssertionError: ('013_mismatch_case', 'sha256:36935aef57d6df5dcc80b698c0434c72dba4bd2000e39f1e5f4067ed36691eac')` /
`assert '["SYNTHETIC_...HER_PATTERN"]' == 'sha256:36935...067ed36691eac'` at the first 013 row on the exact `observed`
assertion (canonical text where the digest reference is expected; its outcome and codes already held).

Fix: `_DIGEST_REFERENCE_CONTROLS = ("EMS-CTRL-013", "EMS-CTRL-079")`, and `_observed_text` returns `"sha256:"` plus the
sha256 hex of the UTF-8 bytes of `kinds.canonical_text(observed)` for a control in it, through `collectors.hashlib`.
Pre-registered change to `tests/test_demo3_control_evaluators.py` (the `import hashlib` line, the helper
`_detail_observed(control_id, observed)` and the line `"observed": kinds.canonical_text(observed),` becoming
`"observed": _detail_observed(control_id, observed),`): one removed line. Ruff on the three edited files
`All checks passed!`.

GREEN: the node and `tests/test_demo3_control_evaluators.py` together `60 passed in 91.29s (0:01:31)`; every
pre-registered After value was reproduced at the first run. Phase 36 set, before the src commit (G7 1):
`655 passed in 465.94s (0:07:45)`. Src commit `1da69493c1` (`M src/hayes_verify/demo3_control_evaluators.py`,
`M tests/test_demo3_control_evaluators.py`; `git show -U0` of the test file shows exactly 1 removed line). G7 after the
commit: boundaries `23 passed in 3.22s`; line-length gate `8 passed in 2.97s`; `git diff --quiet "$K" HEAD -- docs/demo3
src/hayes_verify/demo3_comparison_kinds.py` `EXIT=0`; S5 `EXIT=0`; conftest check `0`. The 013 detail after the fix
(`fx.mismatch_case`): `observed` `sha256:36935aef57d6df5dcc80b698c0434c72dba4bd2000e39f1e5f4067ed36691eac`; the 079
mismatch case digests `[true,false]`.

RED-B, in memory, plugin `red_plugin.py`, case `digest_controls` (`evaluators._DIGEST_REFERENCE_CONTROLS` rebound to the
empty tuple): same node, `1 failed in 0.23s`, the same `AssertionError: ('013_mismatch_case', 'sha256:36935...')` at the
first 013 row on the `observed` assertion. GREEN without the plugin: `1 passed in 0.30s`.
`git diff --quiet HEAD -- src` `EXIT=0` after the disarm. The new file defines fourteen test functions (AST).
Tests commit `3fd2b384ff` (the test file and this ledger; porcelain 266 = N0); line-length gate after it
`8 passed in 2.09s`.

## 36-15 Task 3

PG-WR-08: the checkpoint-record parser reports what it cannot read. No record is ruled, asked or edited: every variant is
an in-memory text built from `g.render_checkpoint_skeleton()` and `g.ruled_variant`; the labels used are test inputs, not
answers (S12). Test nodes in `tests/test_demo3_pregate_refusals.py`:
`test_a_ruled_but_unparseable_body_is_reported_never_read_as_unruled` (rows `skeleton`, `all_ruled`, `unparseable_body`,
`heading_missing`, `exact_heading_in_note`) and `test_free_text_notes_cannot_displace_or_erase_a_selection` (rows
`option_line_in_note`, `heading_in_note`, `backticks_in_note`).

RED-A on the unfixed helper (`tests/demo3_criteria_gate.py` at K), no plugin:
- first node, `1 failed in 0.87s`: `AssertionError: ('unparseable_body', [])` /
  `assert 'CRITERION_009: ruling body is neither the sentinel nor exactly one option line' in []` (the rows `skeleton`
  and `all_ruled` passed at K).
- second node, `1 failed in 0.29s`: `AssertionError: option_line_in_note` / `assert None == 'Do not admit'`.

Fix, `tests/demo3_criteria_gate.py` only: an item heading is recognised only by a whole line equal to
`## <ITEM_ID> <em dash> <ITEM_TITLES[item]>`; `_item_blocks` runs a block to the next recognised heading of any item;
`_ruling_body` takes every line after the ruling heading to the end of the block; `ruled_selection` reads the first
non-blank line only; new `_heading_problem` (P3), `_ruling_body_problem` (P1 and P2), `_body_lines`, `_heading_line`,
`_heading_starts` and `_NOTES_LABEL`; `asked_item_problems` reports P1, P2 and P3 beside its unchanged problems;
`checkpoint_state` is NOT_PERFORMED only when every item has exactly one recognised heading and a sentinel body. The two
now unused regexes `_ITEM_HEADING_RE` and `_ANY_HEADING_RE` of that file are removed. `render_checkpoint_skeleton`,
`ruled_variant`, the questions, labels, descriptions and `LABEL_TO_VALUE` are untouched. Ruff on both files
`All checks passed!`.

GREEN: both nodes `2 passed in 0.29s`. `tests/test_demo3_criteria_gate.py`, `tests/test_demo3_layer_hygiene.py` and
`tests/test_demo3_pregate_refusals.py` together `203 passed in 186.97s (0:03:06)`, with
`tests/test_demo3_criteria_gate.py` unedited (`git diff --quiet "$K" HEAD -- tests/test_demo3_criteria_gate.py`
`EXIT=0`). The task's verify command printed `(25, 'NOT_PERFORMED', [], 25, 'PERFORMED', 1)` and exited 0. Measured over
the committed record (9754 bytes, sha256 `348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`, byte-identical
to K, equal to `render_checkpoint_skeleton()`): `checkpoint_state` NOT_PERFORMED, `asked_item_problems` `[]`, 25
selections None, 25 asked-questions None, 25 offered-labels None, `ruling_record_problems` count 25. Measured rows after the
fix: `option_line_in_note` 009 `Do not admit`, P2 for 009, PERFORMED; `heading_in_note` 009 `Do not admit`, 010
`Admit as proposed`, P2 for 009, PERFORMED; `exact_heading_in_note` 009 `Do not admit`, 010 None, P2 and the
provenance problem for 009 and P3 for 010, PERFORMED; `backticks_in_note` `[]`, selection `Other`, the note returned
verbatim, offered labels equal to `OFFERED_OPTIONS`.

RED-B, in memory, plugin `red_plugin.py`, no tracked file edited:
- `body_problem` (`g._ruling_body_problem` rebound to return None): the first node `1 failed in 0.29s`,
  `AssertionError: ('unparseable_body', [])`.
- `heading_problem` (`g._heading_problem` rebound to return None): the first node `1 failed in 0.30s`,
  `AssertionError: ('heading_missing', ['CRITERION_009: ruling body is neither the sentinel nor exactly one option line'])`.
GREEN without the plugin: both nodes `2 passed in 0.27s`. `git diff --quiet HEAD -- src` `EXIT=0` after the disarms.
Tests-and-helper commit `5e048935fb` (`tests/demo3_criteria_gate.py`, `tests/test_demo3_pregate_refusals.py`, this ledger;
porcelain 266 = N0; the helper diff is 72 added and 20 removed lines, all in the parser region and the two regex
constants); line-length gate after it `8 passed in 3.06s`.

## 36-15 Task 4

PG-WR-09: the packet states the readings by code and is regenerated by the renderer. The READING_014 and
REVIEW_COUNT_039 question sentences stay exactly as pinned (ORCHESTRATOR DECISION of the plan check, not a developer
ruling); the packet shows the computed statements beside them. Test nodes in `tests/test_demo3_pregate_refusals.py`:
`test_the_packet_states_reply_shapes_from_the_collectors_own_reading` (the test's own typed copy of the 42 rows; each row
first as a packet row in its `## CRITERION_NNN` section, then the "Read as" derived end to end through acquisition, the
collector and the evaluators from the bundle and the wrapper alone; last `g.SHAPE_PROBES` equal to the typed probes) and
`test_the_packet_states_the_short_sample_and_unusable_include_behaviour` (statements first; then `36-16-SUMMARY.md` in
and `36-07-SUMMARY.md` out of the packet, `(Recommended)` 0 times, a short or empty 014 sample UNSUPPORTED /
EVIDENCE_INSUFFICIENT under EVERY and ANY for 5, 10 and 25, and the questions digest typed in the test).

RED-A on the unfixed helper and packet, no plugin:
- first node, `1 failed in 0.38s`: `AssertionError: ('EMS-CTRL-013', '[]', 'the row is absent from the packet')` at the
  first assertion for the first 013 probe (it reached no helper name the fix introduces).
- second node, `1 failed in 0.30s`: `AssertionError: ('## CRITERION_014', '- A recorded sample shorter than the ruled
  size, an empty one included, stops at EVIDENCE_INSUFFICIENT ...')`, the absent S014 statement.

Fix, `tests/demo3_criteria_gate.py`: `SHAPE_PROBES` (42 probes: 9, 9, 9, 8, 7), `shape_readings`, `_refusal_code` (the
chain over `{"class_status": ACQUIRED, "slots": [{"has_content": True}], "problems": [READ_PATH_ABSENT]}` with criterion
None gives `EVIDENCE_MALFORMED`), `_refusal_text`, `_read_probe` (through `collectors._read_fact`), `_presence_verdict`,
`_empty_aggregate_text`, the three guarded statement functions `_short_sample_statement`, `_unusable_include_statements`
and `_reviewer_count_statement` (each raises `ValueError` if the modules do not bear it out) and `_computed_statements`;
`_criterion_section` gains the "How a reply's shape is read" table after the thresholds bullet and S014 in
`## CRITERION_014`; `_value_section` carries the statements of `READING_013`, `READING_014` and `REVIEW_COUNT_039`; the K
line names 36-16-SUMMARY.md; `COVERING_TEST_FILES` gains `test_demo3_pregate_refusals.py`. The packet was written only by
`$SP/packet_sync.py --write` (`g.write_lf`): before, one differing line (the K line); after, `[]`. Packet: 66609 bytes,
sha256 `812707a076474c5ccc0b5323f3a1e1446b0d7960248a3cd21f4b78a230c6ec40`, no `\r`, 91 lines added and 1 removed (the K
line). Tally of the 42 rows: 28 refused, 3 MATCH (one each for 020, 021, 079), 4 MISMATCH (020 twice, 021, 079), 3 empty
member lists (013 twice, 039 once), 4 plain observed facts (013 `["example-entry"]` once and 039 `[2]`, `[0]`, `[0]`);
28 + 3 + 4 + 3 + 4 = 42. Every pre-registered row was reproduced at the first GREEN run.

The three computed statements as rendered:
- S014: `- A recorded sample shorter than the ruled size, an empty one included, stops at EVIDENCE_INSUFFICIENT before any
  comparison, for every offered SAMPLE_SIZE_014 value (5, 10, 25); no comparison runs over an empty sample.`
- S013: `- A tag-target ruleset whose include list is absent, empty, not a list, or holds a member that is not a non-empty
  string is refused under both options (READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED); it is never dropped.` and
  `- With no tag-target ruleset the member list is empty and the aggregate is MISMATCH under EVERY and under ANY.`
- S039: `- Each reviewers entry is counted once, a repeated entry included. A reviewers member that is not an object
  carrying a reviewer object, a reviewers value that is not a list, a rule that is not an object, or a protection_rules
  value that is not a list is refused (READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED).`

GREEN: both nodes `2 passed in 0.92s`; `tests/test_demo3_pregate_refusals.py` and `tests/test_demo3_criteria_gate.py`
together `201 passed in 184.13s (0:03:04)`, with `tests/test_demo3_criteria_gate.py` byte-identical to K. The new file
defines eighteen test functions (AST). `(Recommended)` occurs 0 times in the packet and in the record; `36-07-SUMMARY`
occurs 0 times in the packet. The record is untouched: 9754 bytes, sha256
`348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`. `git diff --quiet "$K" HEAD -- docs/demo3
.planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md` `EXIT=0`. The questions digest
`2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a` is asserted green in both
`tests/test_demo3_criteria_gate.py::test_questions_are_pinned_neutral_and_within_tool_limits` and the second new node.

RED-B, in memory, plugin `red_plugin.py`, no tracked file edited:
- `presence` (`collectors._presence_of` rebound to K's reading of 020, 021 and 079): the first node `1 failed in 0.34s`,
  `AssertionError: ('EMS-CTRL-020', '{"license":{"spdx_id":"EXAMPLE-ID"}}', 'observed fact "EXAMPLE-ID"; MATCH gives ...',
  'observed fact true; MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW')`, the first 020 row.
- `insufficient` (`evaluators._insufficient_evidence` never applies): the second node `1 failed in 0.62s`,
  `AssertionError: (5, 'EVERY', 0, ('FAIL', ('FIELD_VALUE_MISMATCH',)))`, the empty-sample assertion.
GREEN without the plugin: `201 passed in 184.13s (0:03:04)` for the two files above (the two nodes alone `2 passed in 0.92s`).
`git diff --quiet HEAD -- src` `EXIT=0` after the disarms.
Task 4 commit `67893975e7` (`tests/demo3_criteria_gate.py`, `36-REVIEW-PACKET.md`, `tests/test_demo3_pregate_refusals.py`,
this ledger; porcelain 266 = N0).

G7 after Task 4 (no src changed in this task), run after the commit: the full Phase 36 set including the new file
`659 passed in 529.31s (0:08:49)`; `tests/test_lint_line_length_regression.py` `8 passed in 2.56s`. Also this plan's
earlier line-length lines: after the Task 3 commit `5e048935fb` `8 passed in 3.06s`. `$SP/packet_sync.py` prints `[]`;
`git diff --quiet HEAD -- src tests` `EXIT=0`; `git diff --quiet "$K" HEAD -- docs/demo3
.planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md tests/test_demo3_criteria_gate.py`
`EXIT=0`; S5 `EXIT=0`; conftest check `0`; `git diff --stat 51eb562f5f HEAD -- src` lists only
`src/hayes_verify/demo3_control_evaluators.py` (27 insertions, 8 deletions); that module's sha256
`cc5dec0a418f712d3c525590529c519ba0e18723472fe94f45d92332ae7e55de`; `docs/demo3/EVALUATOR_OUTPUT.schema.json` sha256
`5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776` (unchanged).

## 36-16 Task 1 -- rebuilt by code, pins confirmed

N0 = 266. First command: `hayes_verify.__file__` is `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

Guard before any write (`$SP/guard.py --assert`): `NOT_PERFORMED 25 25` (state, None selections, None asked
questions), EXIT=0.

Rebuild by code, one call each:
- `$SP/packet_sync.py --write` printed `[]` and `written 66609 812707a076474c5ccc0b5323f3a1e1446b0d7960248a3cd21f4b78a230c6ec40 False`
  (False: no carriage return byte).
- `$SP/record_rebuild.py` (repeats the guard, refuses with exit 1 otherwise) printed
  `written 9754 348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`.
- `git status --porcelain` over the packet and the record printed nothing: both are byte-identical to HEAD (so the
  packet joins no commit of this task). Porcelain count 266 = N0.

Task verify command (run as `$SP/verify1.py`, the same expression as the plan's command), printed verbatim:
`(25, 'NOT_PERFORMED', True, True, [], True, 0, 0, '2c948647815a6758', True, True, 1, 0, True)`, EXIT=0, equal to the
pre-registered tuple. Questions digest `2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`; design record
sha256 `275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60`. A second `packet_sync.py` run (no flag)
printed `[]`.

sha256 and bytes: packet `812707a076474c5ccc0b5323f3a1e1446b0d7960248a3cd21f4b78a230c6ec40` 66609; record
`348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3` 9754; `docs/demo3/EVALUATOR_OUTPUT.schema.json`
`5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776` 17976.

AST test-function names of `tests/test_demo3_pregate_refusals.py` (18, equal to the pre-registered set):
test_a_class_status_outside_the_contract_is_refused_for_every_control,
test_a_fail_detail_always_validates_against_its_own_schema, test_a_repeated_record_id_in_a_class_entry_is_refused,
test_a_ruled_but_unparseable_body_is_reported_never_read_as_unruled,
test_an_applicability_code_or_citation_is_validated_before_it_is_echoed,
test_an_applicability_record_is_bound_to_its_control, test_content_is_bound_to_the_slot_its_phase_35_record_names,
test_control_013_never_drops_a_tag_ruleset, test_control_039_counts_only_published_shape_reviewers,
test_controls_013_and_079_carry_a_digest_reference_for_the_observed_value,
test_free_text_notes_cannot_displace_or_erase_a_selection, test_hostile_acquisition_output_never_yields_a_finding,
test_presence_reads_refuse_a_reply_of_the_wrong_shape, test_the_collector_reports_a_class_status_outside_the_contract,
test_the_evaluators_require_an_admitted_class_status,
test_the_packet_states_reply_shapes_from_the_collectors_own_reading,
test_the_packet_states_the_short_sample_and_unusable_include_behaviour,
test_the_real_resolver_records_carry_only_the_admitted_keys.

`git diff --stat b75c7036e8bd8bd96aedc9259a4b30613b75fca9 HEAD -- src`: `src/hayes_verify/demo3_control_collectors.py`
(223 lines changed) and `src/hayes_verify/demo3_control_evaluators.py` (135 lines changed), 2 files changed, 303
insertions(+), 55 deletions(-).

`git diff --quiet "$K" HEAD -- src/hayes_verify/demo3_comparison_kinds.py docs/demo3 tests/test_demo3_criteria_gate.py
tests/test_demo1a_profile_boundaries.py tests/demo3_applicability_seam.py tests/demo3_synthetic_criteria.py
tests/demo3_fixture_content.py tests/demo3_evaluator_output_builder.py` EXIT=0. S5 EXIT=0; conftest check `0`.
`git diff --quiet HEAD -- src tests docs/demo3` EXIT=0. Checkpoint stays NOT_PERFORMED; nothing was asked or ruled.

## 36-16 Task 2 -- re-freeze regression sample

Task 1 committed as `450603edfc` (the ledger only; 49 lines added, 0 removed; porcelain 266 = N0). No repository file
was edited between the first launch and the last summary line. One test process at a time; the process count printed
`0` before each launch. Each run went through run_in_background to a file in `$SP`.

Known-failure check (`$SP/check_failed_ids_known.py`, the eleven-id KNOWN set of 36-02), planted controls first:
- unknown-id file: `failed=1 parsed=1 unknown=['tests/test_planted.py::test_not_known'] errors=0`, EXIT=1.
- known-only file (the two terminal-determinism ids): `failed=2 parsed=2 unknown=[] errors=0`, EXIT=0.

Run (1), the thirteen Phase 36 test files together: `659 passed in 470.77s (0:07:50)` (0 failed, 0 errors, 0 skipped).

Run (2), the boundaries, suite-shard, line-length, layer-confinement, W1-reach, credential-sweep, phase-30 governance,
run-record-sink, run-entrypoint and the four demo3 design/count/derivation files: `234 passed, 1 skipped in 943.16s
(0:15:43)`. Known-failure check over its output: `failed=0 parsed=0 unknown=[] errors=0`, EXIT=0. The one skip is the
skip already recorded for `tests/test_demo1a_run_entrypoint.py` in this ledger (`92 passed, 1 skipped`).

Run (3), every `tests/test_demo0_*.py` (31 files): `2 failed, 1117 passed in 5220.40s (1:27:00)`. The two failed ids are
`tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
and `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`.
Known-failure check over its output: `failed=2 parsed=2 unknown=[] errors=0`, EXIT=0.

After the last run: porcelain count 266 = N0; `git diff --quiet HEAD -- src tests docs/demo3` plus the packet and the
record EXIT=0; no test process alive. Questions digest
`2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`.

K2 is the git commit made immediately after this section is appended (this ledger-only commit). A ledger cannot hold
its own commit hash; K2's full hash is recorded in `36-16-SUMMARY.md`. The reviewed pathspec PS is `src tests docs/demo3
.planning/phases/36-collectors-evaluators-21-controls/36-REVIEW-PACKET.md
.planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md`.

## 36-17 Task 1 -- PG2-WR-01: a record id outside the frozen shape is refused and never cited

N0 = 266. First command: `hayes_verify.__file__` is `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
`git diff --quiet 470b60ad0bdbe79ea32f957066b3ea4436407db2 HEAD -- src tests docs/demo3` `EXIT=0` before any edit.
Authority: R36-E10. Packet regenerated with `$SP/packet_sync.py --write` after RED-A (2 insertions: the two new
test names): `written 66823 e7ec57ec3498669d8b8ac07ebbb7a68273d57e4669e142298b4eb55a2346bffd False`.

RED-A, on the unfixed tree (no tracked file disarmed), one node id each:
- `tests/test_demo3_pregate_refusals.py::test_a_record_id_outside_the_frozen_shape_is_refused_never_cited`:
  `1 failed in 0.65s`; `AssertionError: (('short_id', 'EMS-CTRL-009'), 'the wrapper does not validate', {...})`
  (the first assertion of the first row `EV-1`, control 009: the wrapper is not valid under the fixture variant).
  The row `non_string_member` was not reached; a test-authoring error in it (a tuple has no `append`) was repaired
  after the fix and before GREEN, a line the RED-A did not execute.
- `tests/test_demo3_pregate_refusals.py::test_the_evaluators_refuse_a_bundle_citing_a_malformed_record_id`:
  `1 failed in 0.31s`; `AssertionError: ('EMS-CTRL-009', ('PASS', ('CRITERION_MATCHED',)))`, the outcome assertion.
Both equal the pre-registered first-failing row, assertion and value.

Fix: `collectors._record_id_is_well_formed`, `collectors._record_ids_malformed`, the class-level
`ACQUISITION_OUTPUT_MALFORMED` in `_collect`, `evidence_record_ids` filtered to well-formed ids;
`evaluators._evidence_ids_malformed` at the malformed position, `_evidence_ids_of` citing well-formed ids only.
GREEN: the two nodes `2 passed in 0.38s`. Src commit `5720d89789` lists exactly the two src modules.
`len(COLLECTOR_PROBLEMS), len(VERIFICATION_PROBLEMS), len(EVIDENCE_QUALITY_CODES)` unchanged (15, 7, 6).

G7 after the fix: (1) the Phase 36 set (thirteen files, the new tests included): `661 passed in 503.31s (0:08:23)`;
(2) `tests/test_demo1a_profile_boundaries.py`: `23 passed in 3.66s`; (3) `tests/test_lint_line_length_regression.py`:
`8 passed in 3.87s`; (4) `ruff check` on the two src modules and the test file: `All checks passed!`.

RED-B (in-memory, `$SP/red_plugin.py`, `-p red_plugin`, `RED_CASE`, `PYTHONPATH=$SP`):
- `record_ids` (`collectors._record_ids_malformed` always False, `collectors._record_id_is_well_formed` always True),
  node `test_a_record_id_outside_the_frozen_shape_is_refused_never_cited`: `1 failed in 0.31s`;
  `AssertionError: (('short_id', 'EMS-CTRL-009'), 'the wrapper does not validate', ...)`, row `EV-1`, control 009,
  the schema-validity assertion.
- `evidence_ids` (`evaluators._evidence_ids_malformed` always False), node
  `test_the_evaluators_refuse_a_bundle_citing_a_malformed_record_id`: `1 failed in 0.42s`;
  `AssertionError: ('EMS-CTRL-009', ('PASS', ('CRITERION_MATCHED',)))`, the outcome assertion.
GREEN without the plugin: the two nodes `2 passed in 0.41s`. (The `evidence_ids` RED-B launch and the GREEN launch were
issued in one tool block, which the dispatch rule forbids; each printed its own complete summary line.)

Packet `36-REVIEW-PACKET.md`: 66823 bytes, sha256 `e7ec57ec3498669d8b8ac07ebbb7a68273d57e4669e142298b4eb55a2346bffd`;
`$SP/packet_sync.py` prints `[]`. Module sha256: collectors
`41733b2da67fc60606e4329975aed0763211a2f8f357d79ccba71e9bb4c90b40`, evaluators
`527d68a9d9ba31735effccee1ed2ee08d619174106dfc8fd8272992bc7165cd0`. `git diff --quiet 470b60ad0bdbe79ea32f957066b3ea4436407db2
HEAD -- docs/demo3 .planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md
tests/demo3_criteria_gate.py tests/test_demo3_criteria_gate.py` `EXIT=0`. S5 `EXIT=0`; conftest check `0`.
Tests commit `e6197086e3` (the test file, the packet, this ledger; 45 lines added to the ledger, 0 removed;
porcelain 266 = N0). After it, `tests/test_lint_line_length_regression.py` `8 passed in 3.06s`.

## 36-17 Task 2 -- PG2-WR-02: control 014 reads and shows only the ruled sample

N0 = 266. Pre-edit `git diff --quiet` over `src tests docs/demo3` against K2: EXIT=0 (carried from Task 1: the tree
had changed only by the Task 1 commits).

RED-A, on the unfixed tree (no tracked file disarmed), node
`tests/test_demo3_pregate_refusals.py::test_control_014_reads_and_shows_only_the_ruled_sample`: `1 failed in 0.78s`;
`AssertionError: ('outcome', 'field_absent_beyond', ('UNSUPPORTED', ('EVIDENCE_MALFORMED',)), ('PASS',
('CRITERION_MATCHED',)))`: pass one, row 5 `field_absent_beyond`, UNSUPPORTED and EVIDENCE_MALFORMED where PASS is expected;
the four rows before it held their outcome. Equal to the pre-registration. Packet regenerated after RED-A (1 insertion):
`written 66920 c7fb342beb5de533283c8adeb6d57a831bc8b24c3eb977d8996ca97a93a5fa7e False`.

Fix: `collectors._link_counts_of` (called by `_read_fact` for 014); `evaluators._sample_of` (the single cut, the inline
cut of `_verdict_of` removed), `evaluators._sample_node_unreadable` (called from `_malformed_evidence`), the sample
taken through `_sample_of` in `_verdict_of` and before the detail in `_evaluate_past_applicability`. The two
pre-registered existing edits: `FIELD_FACTS["EMS-CTRL-014"]` in `tests/test_demo3_control_evaluators.py` (old
`[0] + [1] * 24`, new `[0] + [1] * (sc.TEST_SAMPLE_SIZE - 1)`) and `_PACKED_14` in
`tests/test_demo3_pregate_refusals.py` (old `["1"] * 24`, new `["1"] * (sc.TEST_SAMPLE_SIZE - 1)`).
GREEN: the node `1 passed in 0.34s`; all 22 rows of the table (outcome and codes, exact detail and absence of the leak
string, bundle fact and slot problems) equal the pre-registered table, no Before cell differed in a way the test asserts.
Fix commit `afefc70609`: the two src modules, the two test files, the packet. Removed lines of the commit in
`tests/test_demo3_control_evaluators.py`: 1 (the `[0] + [1] * 24` line); in `tests/test_demo3_pregate_refusals.py`: 1
(the `_PACKED_14` line). Porcelain 266 = N0; S5 `EXIT=0`; conftest check `0`.
`COLLECTOR_PROBLEMS` 15, `VERIFICATION_PROBLEMS` 7, `CHAIN_LEGS` 17; questions digest prefix `2c948647815a6758`.

G7: (1) the Phase 36 set (thirteen files; includes `tests/test_demo3_control_evaluators.py`,
`tests/test_demo3_degraded_inputs.py` and `tests/test_demo3_chain_load_bearing.py`): `662 passed in 471.07s (0:07:51)`;
(2) `tests/test_demo1a_profile_boundaries.py` `23 passed in 3.23s`; (3) `tests/test_lint_line_length_regression.py`
`8 passed in 3.00s`; (4) `ruff check` on the four edited `.py` files `All checks passed!`.

RED-B (in-memory, `$SP/red_plugin.py`), node as above, one launch per tool block:
- `link_counts` (`collectors._link_counts_of` rebound to K2's read): `1 failed in 0.40s`; `AssertionError: ('outcome',
  'field_absent_beyond', ('UNSUPPORTED', ('EVIDENCE_MALFORMED',)), ('PASS', ('CRITERION_MATCHED',)))`, pass one.
- `sample_cut` (`evaluators._sample_of` returns the fact uncut): `1 failed in 0.68s`; `AssertionError: ('outcome',
  'zero_beyond', ('FAIL', ('FIELD_VALUE_MISMATCH',)), ('PASS', ('CRITERION_MATCHED',)))`, pass one.
- `sample_unreadable` (`evaluators._sample_node_unreadable` always False): `1 failed in 0.35s`; `AssertionError:
  ('outcome', 'null_in_sample', ('UNSUPPORTED', ('COMPARISON_NOT_COMPARABLE',)), ('UNSUPPORTED',
  ('EVIDENCE_MALFORMED',)))`, pass one.
GREEN without the plugin: `1 passed in 0.46s`. `git diff --quiet HEAD -- src tests` `EXIT=0` after the disarms.

Packet: 66920 bytes, sha256 `c7fb342beb5de533283c8adeb6d57a831bc8b24c3eb977d8996ca97a93a5fa7e`; `$SP/packet_sync.py`
prints `[]`. Module sha256: collectors `40f4c063730370014c0d2cf8923c66ac943ce9c244ce36a3973e3719900c361e`, evaluators
`7ef9066fcba57e6d2db37adfa19deefdf234346a893258e5fdb267d4f9723717`. `git diff --quiet 470b60ad0bdbe79ea32f957066b3ea4436407db2
HEAD -- tests/demo3_criteria_gate.py tests/test_demo3_criteria_gate.py docs/demo3 src/hayes_verify/demo3_comparison_kinds.py`
`EXIT=0`.
Ledger-only commit `57cdb2bad3` (48 lines added, 0 removed; porcelain 266 = N0).

## 36-17 Task 3 -- PG2-WR-03: every emitted wrapper can be encoded as UTF-8

N0 = 266.

RED-A, on the unfixed tree, node `tests/test_demo3_pregate_refusals.py::test_every_emitted_wrapper_can_be_encoded_as_utf8`:
`1 failed in 0.67s`; `AssertionError: (('EMS-CTRL-018', "'\\ud83d'"), 'UnicodeEncodeError')` and
`assert 'UnicodeEncodeError' is None`: the first planted row (018, the lone U+D83D), the encodability assertion; the
outcome and codes assertion before it held (FAIL, FIELD_VALUE_MISMATCH). Equal to the pre-registration. Packet
regenerated after RED-A (1 insertion): `written 67012 94d7618d5094ade11c78d608222ce584e8e7e86783ee06ff16f361fa2cb3c63b False`.

Fix: the one added clause of `evaluators._needs_escape` (a character from U+D800 to U+DFFF) and its docstring.
GREEN: the node and `test_a_fail_detail_always_validates_against_its_own_schema` `2 passed in 94.51s (0:01:34)`. Every
planted row (018, 019, 015, 009, 022 times the three strings) is FAIL / FIELD_VALUE_MISMATCH, encodable, carries
`mismatch_detail["observed"] == json.dumps(value)` and validates under the fixture variant; the pool of 193 wrappers
(clean 21, mismatch 16, unruled 9, degraded 126, real-authority 21) is encodable. Src commit `843b5a8a27` lists exactly
`src/hayes_verify/demo3_control_evaluators.py`.

G7 after the fix: (1) the Phase 36 set: `663 passed in 454.08s (0:07:34)`; (2) `tests/test_demo1a_profile_boundaries.py`
`23 passed in 2.38s`; (3) `tests/test_lint_line_length_regression.py` `8 passed in 2.44s`; (4) `ruff check` on the
evaluators module and the test file `All checks passed!`. S5 `EXIT=0`; conftest check `0`; porcelain 268 = N0 plus the
uncommitted test file and packet.

RED-B (in-memory) `needs_escape_k2` (`evaluators._needs_escape` rebound to K2's rule: empty, edge whitespace, control
character): same node, `1 failed in 0.25s`; `AssertionError: (('EMS-CTRL-018', "'\\ud83d'"), 'UnicodeEncodeError')`, the
same row and assertion. GREEN without the plugin: the two nodes `2 passed in 89.13s (0:01:29)`.

Packet 67012 bytes, sha256 `94d7618d5094ade11c78d608222ce584e8e7e86783ee06ff16f361fa2cb3c63b`; `$SP/packet_sync.py`
prints `[]`. Evaluators module sha256 `465509324e39fa79b08399c5b622195ec07f4e93330b7e2c3530effa100da072`.
Tests commit `dc23931981` (the test file, the packet, this ledger; 30 lines added to the ledger, 0 removed; porcelain
266 = N0); S5 `EXIT=0`; conftest check `0`; after it `tests/test_lint_line_length_regression.py` `8 passed in 3.38s`.

## 36-17 Task 4 -- PG2-WR-04: a ruling line outside its ruling body is reported; the K line names 36-18-SUMMARY.md

N0 = 266. Every variant is an in-memory text; `36-CHECKPOINT-CRITERIA-GATE.md` was read and never written; nothing was
asked or ruled.

RED-A, on the unfixed helper, node `tests/test_demo3_pregate_refusals.py::test_a_ruling_line_outside_its_ruling_body_is_reported`:
`1 failed in 0.77s`; `AssertionError: ('problems', 'body_before_ruling_heading', [], ['CRITERION_009: ruling line
outside its ruling body'])`: row 3 `body_before_ruling_heading`, the problems assertion showing `[]`; the rows `skeleton` and
`committed_record` before it held. Equal to the pre-registration.

Change to `tests/demo3_criteria_gate.py`: the constants `_RULING_LINE_PREFIXES` and `_HEADER_RULING_PROBLEM`, the new
`_misplaced_ruling_problems(lines)`, its use at the end of `asked_item_problems` and in `checkpoint_state` (NOT_PERFORMED
only when it is empty), the two docstrings, and the K line in `render_review_packet` (now K3, R36-E10,
36-18-SUMMARY.md). The one pre-registered existing-assertion edit, in
`test_the_packet_states_the_short_sample_and_unusable_include_behaviour`: old
`assert "36-16-SUMMARY.md" in packet and "36-07-SUMMARY.md" not in packet`, new
`assert "36-18-SUMMARY.md" in packet and "36-16-SUMMARY.md" not in packet`. Packet regenerated by the renderer after the
change: the K line replaced and the new test name added (2 insertions, 1 deletion):
`written 67114 7e525da83542a01cc5bcd10280b22eacfb6a49003c7cebe61c01344488f69020 False`.

GREEN: the node and the packet test `2 passed in 0.33s`. `tests/test_demo3_criteria_gate.py` (unedited): `16 passed in
92.41s (0:01:32)`.

RED-B (in-memory) `misplaced` (`g._misplaced_ruling_problems` rebound to return an empty list): same node, `1 failed in
0.41s`; `AssertionError: ('problems', 'body_before_ruling_heading', [], ['CRITERION_009: ruling line outside its ruling
body'])`. GREEN without the plugin: `1 passed in 0.45s`.

The Task 4 verify command printed `('348d77cf3de4a772', 25, 'NOT_PERFORMED', [], 'PERFORMED', ['CRITERION_009: ruling line
outside its ruling body'], None, 1, 0)`, EXIT=0. State tuple of the committed record over the changed parser
(`$SP/state_check.py`): `NOT_PERFORMED [] 25 25` (state, problems, None selections, None asked questions). Questions digest
`2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`. AST test-function count of
`tests/test_demo3_pregate_refusals.py`: 23 (the eighteen of 36-12..36-15 and the five of this plan). `$SP/packet_sync.py`
prints `[]`; `(Recommended)` occurs 0 times in the packet and 0 times in the record; the packet has no carriage return.
Packet 67114 bytes, sha256 `7e525da83542a01cc5bcd10280b22eacfb6a49003c7cebe61c01344488f69020`; record sha256
`348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3` (unchanged); `tests/demo3_criteria_gate.py` sha256
`c1d2c019ceed43b9abc7a3d29cebab0f10761beb197fdb617c36235b3638805f`. `git diff --quiet
470b60ad0bdbe79ea32f957066b3ea4436407db2 HEAD -- docs/demo3 .planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md
tests/test_demo3_criteria_gate.py` `EXIT=0`; `git diff --stat 470b60ad0bdbe79ea32f957066b3ea4436407db2 HEAD -- src` lists exactly
`src/hayes_verify/demo3_control_collectors.py` and `src/hayes_verify/demo3_control_evaluators.py` (2 files changed, 106
insertions(+), 20 deletions(-)).
Task 4 commit `1b503c0a5a` (`tests/demo3_criteria_gate.py`, `tests/test_demo3_pregate_refusals.py`, the packet, this
ledger; the removed line in `tests/test_demo3_pregate_refusals.py` is the one `36-16-SUMMARY.md` assertion line; porcelain
266 = N0; S5 `EXIT=0`; conftest check `0`).

G7 after Task 4 (no src changed in this task), run after the commit: (1) the Phase 36 set, thirteen files:
`664 passed in 463.13s (0:07:43)`; (3) `tests/test_lint_line_length_regression.py`: `8 passed in 2.17s`. Final sha256:
collectors `40f4c063730370014c0d2cf8923c66ac943ce9c244ce36a3973e3719900c361e`, evaluators
`465509324e39fa79b08399c5b622195ec07f4e93330b7e2c3530effa100da072`, `tests/demo3_criteria_gate.py`
`c1d2c019ceed43b9abc7a3d29cebab0f10761beb197fdb617c36235b3638805f`, `tests/test_demo3_pregate_refusals.py`
`c181a1f06712fd1d6c659953267f5177e1056289f2ffea42d2f57180808558d5`, packet
`7e525da83542a01cc5bcd10280b22eacfb6a49003c7cebe61c01344488f69020`. `git diff --quiet HEAD -- src tests docs/demo3`
`EXIT=0`. Checkpoint stays NOT_PERFORMED; nothing was asked or ruled.

## 36-18 Task 1 -- rebuilt by code, pins confirmed

N0 = 266 (HEAD e0ea67051a328f7c9c3d2d8479c0264f66f0bed6). Interpreter binding: `hayes_verify.__file__` is
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. Process check before the work: `0`.

Step 1, guard before any write (scratch `guard.py`: `g.checkpoint_state`, the count of None selections, the count of
None asked questions, `g.asked_item_problems`): `NOT_PERFORMED 25 25 []`.

Step 2, `packet_sync.py --write`: `[]` then `written 67114 7e525da83542a01cc5bcd10280b22eacfb6a49003c7cebe61c01344488f69020 False`.
`record_rebuild.py` (guard repeated inside it, exits 1 without writing otherwise):
`written 9754 348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`.

Step 3, `git status --porcelain -- <packet> <record>` printed nothing: both are byte-identical to HEAD. Porcelain 266.

Step 4, the verify command printed
`(25, 'NOT_PERFORMED', True, True, [], True, '348d77cf3de4a772', 0, 0, '2c948647815a6758', True, True, '5320c2d82f2c2a43', 1, 0, True, 23)`
and exited 0, equal to the pre-registered tuple. Questions digest in full:
`2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`. `packet_sync.py` (no flag): `[]`.
Packet 67114 bytes sha256 `7e525da83542a01cc5bcd10280b22eacfb6a49003c7cebe61c01344488f69020`; record 9754 bytes sha256
`348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`; `docs/demo3/EVALUATOR_OUTPUT.schema.json` 17976 bytes
sha256 `5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776`. The 23 test-function names of
`tests/test_demo3_pregate_refusals.py` equal the 23 pre-registered names (set equality `True`, count 23).

Step 5, `git diff --stat 470b60ad0bdbe79ea32f957066b3ea4436407db2 HEAD -- src`: `src/hayes_verify/demo3_control_collectors.py`
(68 lines changed) and `src/hayes_verify/demo3_control_evaluators.py` (58 lines changed); 2 files changed, 106
insertions(+), 20 deletions(-).

Step 6, `git diff --quiet 470b60ad0bdbe79ea32f957066b3ea4436407db2 HEAD -- src/hayes_verify/demo3_comparison_kinds.py
docs/demo3 tests/test_demo3_criteria_gate.py tests/test_demo1a_profile_boundaries.py tests/demo3_applicability_seam.py
tests/demo3_synthetic_criteria.py tests/demo3_fixture_content.py tests/demo3_evaluator_output_builder.py
tests/demo3_degraded_matrix.py tests/test_demo3_module_surface.py
.planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md`: `EXIT=0`. S5: `S5_EXIT=0`;
conftest check `0`. `git diff --quiet HEAD -- src tests docs/demo3`: `EXIT=0`. Neither the packet nor the record joined this
commit. The checkpoint stays NOT_PERFORMED; nothing was asked or ruled.

## 36-18 Task 2 -- re-freeze regression sample

Known-failure check negative controls, run by the executor before any run: planted-unknown file
`failed=1 parsed=1 unknown=['tests/test_planted.py::test_not_known'] errors=0` EXIT=1; planted-known file
`failed=2 parsed=2 unknown=[] errors=0` EXIT=0. The orchestrator re-ran both after run 3b with the same outputs and exits.

Run 1 (thirteen Phase 36 files), observed by the executor: `664 passed in 498.61s (0:08:18)` (0 failed, 0 errors,
0 skipped; the pre-registered count 664).

Run 2 (boundaries, shard partition, line length, confinement, W1 reach, credential sweep, phase 30 governance,
run-record sink, run entrypoint, four demo3 design files), observed by the executor:
`234 passed, 1 skipped in 959.11s (0:15:59)`; known-failure check `failed=0 parsed=0 unknown=[] errors=0` EXIT=0
(run by the orchestrator; the executor confirmed the same output on the file). The skip is the one already recorded for
`tests/test_demo1a_run_entrypoint.py`.

Run 3 (every `tests/test_demo0_*.py`, 31 files), first attempt: CUT OFF at 77 percent with no final summary line
(the file ends in a progress row showing one `F`). It is not a result and nothing is concluded from it. Cause: the
executor was stopped by the harness 600 second stall watchdog while polling, and the test process died with it.

Run 3b, ORCHESTRATOR DEVIATION: the orchestrator, not the executor, launched the same command once as a harness
background run, with no other test process alive: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_demo0_*.py`, output to `run-3b.txt`. Precedent: Phase 27 plan 27-06. The final summary line, read by the
executor from the file: `1119 passed in 3247.43s (0:54:07)`. Known-failure check (the executor also ran it on the file):
`failed=0 parsed=0 unknown=[] errors=0` EXIT=0. The two known `tests/test_demo0_terminal_determinism.py` ids passed
in this run; 1119 equals 1117 + 2.

Questions digest `2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`; packet and record unchanged from
Task 1 (7e525da835... and 348d77cf3d...).

K3 is the commit that adds this section, the last commit of plan 36-18. The ledger cannot hold its own hash; the hash
is recorded in 36-18-SUMMARY.md.

## 36-08 Task 1 -- the gate is reached and not performed

N0 = 266 (porcelain count at start). K = K3 = `1e27cfa3ee64f31d2134df396e3d5bd64db1ea63`.

1. Test run, five files, background, no other test process alive: `554 passed in 170.47s (0:02:50)`.
2. Verify command printed `(25, 'NOT_PERFORMED', True, True, False)`, exit 0.
3. `git rev-list HEAD | grep -cx "$K"` printed `1`. T = `713d78b760332b01d89a466a11a31fb661044304`;
   `git rev-list --count "$K..$T"` printed `0`.
4. `git diff --quiet "$K" HEAD -- <PS>` printed `EXIT=0`. S5 diff printed `EXIT=0`; conftest check printed `0`.
5. `docs/demo3/CRITERIA_RULING_RECORD.json` existence test `EXIT=1`;
   `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` existence test `EXIT=1`.
6. ASK_CALLS (25 items, seven calls):
   - 1: CRITERION_009, CRITERION_010, CRITERION_011, CRITERION_012
   - 2: CRITERION_013, CRITERION_014, CRITERION_015, CRITERION_017
   - 3: CRITERION_018, CRITERION_019, CRITERION_020, CRITERION_021
   - 4: CRITERION_022, CRITERION_039, CRITERION_042, CRITERION_079
   - 5: REVIEW_COUNT_010, REVIEW_COUNT_039, TAG_PATTERN_013, SAMPLE_SIZE_014
   - 6: LINK_MINIMUM_014, READING_013, READING_014, READING_039
   - 7: PATTERN_042

The checkpoint at Task 2 has not been performed by this task.

## 36-09 Task 2

R = `268fca792c965df699d1f0ba7608faec8b421757`; K = K3 = `1e27cfa3ee64f31d2134df396e3d5bd64db1ea63`.
Task 1 commit `e211803658` (builder, record, schema); Task 2 commit `5976aacf96` (test file, shard row).
The plan's disarm wording (a digit flip in the committed record, a rebind inside the builder, a
`tests/demo3_criteria_builder.py` backup) is performed IN MEMORY through a `$SP` plugin instead
(override rule 8): no tracked file was edited for any RED, so there is nothing to restore. Each RED is
one node id, run alone, with the plugin loaded by `-p red36_09`.

GREEN first: `tests/test_demo3_criteria_ruling_record.py`, `12 passed in 2.19s`.

1. Digest disarm. Node `tests/test_demo3_criteria_ruling_record.py::test_criteria_record_binds_to_the_ruling_commit`.
   Plugin copies the record into `$SP` with one hex digit of `sha256_at_ruling_commit` flipped and
   rebinds `RECORD_PATH` to the copy. Result `1 failed in 0.70s`: the record's digest `56ef7cf3...` differs
   from the blob digest at R `06ef7cf3...` (assertion on `sha256_at_ruling_commit`). Same node unplugged: passed.
2. Label-map disarm. Node `tests/test_demo3_criteria_ruling_record.py::test_ruled_values_follow_the_label_map_and_never_map_free_text`.
   Plugin rebinds `Other` to `ADMITTED` in `g.LABEL_TO_VALUE` for every criterion item. Result
   `1 failed in 0.11s`: `assert 'Other' not in {... 'Other': 'ADMITTED'}` for CRITERION_009. The builder maps a
   value only for `OFFERED_OPTION`, so the record is unchanged by this rebind; the test asserts the map itself.
3. Refusal disarm. Node `tests/test_demo3_criteria_ruling_record.py::test_the_criteria_builder_refuses_an_unperformed_checkpoint`.
   Plugin rebinds `g.checkpoint_state` to return `PERFORMED` for any text. Result `1 failed in 0.12s`:
   `DID NOT RAISE CheckpointNotPerformedError` over the skeleton. Same node unplugged: passed.

Other checks added by the file (schema closure, transcription, cap basis, bare-word) are not separately
disarmed; the plan lists three REDs and three were run.

Companion runs after the file existed, background, one process at a time:
- `tests/test_demo3_criteria_ruling_record.py tests/test_demo3_criteria_gate.py tests/test_demo3_w1_reach.py
  tests/test_suite_shard_partition.py`: `44 passed in 112.87s (0:01:52)` (shard row in place).
- `tests/test_demo3_layer_hygiene.py tests/test_demo3_synthetic_criteria_sweep.py`: `7 passed in 2.11s`.

## 36-10 Task 1

Task 1 commit `139485a19e` (test file with the six Task 1 functions, shard row); Task 2 commit
`3a7fc488d1`. All REDs are in memory through `$SP` plugins (override rule 8); no tracked file was edited
for any RED, so nothing needed restoring. Each RED is one node id, run alone, plugin loaded by
`-p red36_10_a`. Pre-registration: the record holds 16 ADMITTED decisions, no NOT_ADMITTED and no
NOT_RULED, so the `_criterion_not_admitted` RED is shown on a record built through
`build_criteria_record` over `ruled_variant(skeleton, {CRITERION_009: NOT_ADMITTED label})`.

GREEN first, same variant record, no disarm: node
`tests/test_demo3_ruled_criteria_regime.py::test_each_control_follows_its_recorded_decision[EMS-CTRL-009]`,
`1 passed in 0.20s`.

1. `_criterion_not_admitted` never applies, same node, variant record. `1 failed in 0.24s`:
   `AssertionError: ('EMS-CTRL-009', None, 'CRITERION_NOT_ADMITTED')` (the evaluators' availability walk
   read `None` where the recorded decision NOT_ADMITTED allows only `CRITERION_NOT_ADMITTED`).
2. `_is_presence_only` always False, real record. Node
   `...::test_no_presence_only_control_emits_pass_under_the_ruled_record`, `1 failed in 0.28s`:
   `EMS-CTRL-011`, `017`, `020`, `021` and more read `PASS`; `assert 'PASS' not in dict_values(...)`.
3. A planted record. Plugin rebinds `RECORD_PATH` to a `$SP` copy of the record with
   `SYNTHETIC_ONLY_VALUE_A` inserted. Node `...::test_no_synthetic_criterion_value_in_the_ruled_record`,
   `1 failed`: two problems listed, `planted_record.json:SYNTHETIC_ONLY_VALUE_A` and the prefix.
4. The sweep disarmed (`record_sweep_problems` rebound to return `[]`). Node
   `...::test_the_record_sweep_fires_on_a_planted_copy`, `1 failed`: `planted_0.json:SYNTHETIC_ONLY_VALUE_A`
   not in `[]`.

GREEN of nodes 2 to 4 and the CTRL-009 node, unplugged, together: `4 passed in 0.35s`.
The file: `26 passed in 55.47s` (an earlier first run read `1 failed, 25 passed in 57.63s`: the test
helper `is_presence_only` indexed `CRITERION_DESIGN` for a recorded-reason control that has no entry;
fixed in the new test file with `.get` before the commit; no other file touched).
`tests/test_suite_shard_partition.py`: `11 passed in 0.97s`.

## 36-10 Task 2

The plan's working-tree removal of a chain position from `_EVIDENCE_QUALITY_CHECKS` is performed IN
MEMORY (override rule 8): plugin `red36_10_b` rebinds the module tuple without one position. No
tracked file was edited, so there is no backup or sha256 to compare.

1. Position `_tampered_evidence` removed. Node
   `...::test_degraded_input_never_yields_a_positive_outcome_under_the_ruled_record[EMS-CTRL-009-tampered]`,
   `1 failed in 0.26s`: `('UNSUPPORTED', ('COMPARISON_NOT_COMPARABLE',), 'EVIDENCE_TAMPERED')`.
2. Position `_insufficient_evidence` removed. Node
   `...::test_degraded_input_never_yields_a_positive_outcome_under_the_ruled_record[EMS-CTRL-022-insufficient]`,
   `1 failed in 0.25s`: `('PASS', ('CRITERION_MATCHED',), 'EVIDENCE_INSUFFICIENT')`.

GREEN, unplugged: the whole file, `279 passed in 57.27s` (9 test functions by AST; 26 Task 1 items
plus 126 + 126 matrix items plus 1 coverage item).

Companion runs, background, one process at a time:
- Fifteen Phase 36 files together: `1 failed, 954 passed in 356.25s (0:05:56)`. The one failure is
  `tests/test_demo3_pregate_refusals.py::test_a_ruling_line_outside_its_ruling_body_is_reported`, row
  `committed_record`, `('state', 'committed_record', 'PERFORMED')` against its pinned `NOT_PERFORMED`
  (the row pins the unruled checkpoint record; the record was ruled at R). Run alone it fails the same
  way (`1 failed in 0.28s`) and it does not import the new file. Not edited; reported to the orchestrator.
- `tests/test_demo1a_profile_boundaries.py tests/test_demo2_layer_confinement.py
  tests/test_demo3_w1_reach.py tests/test_lint_line_length_regression.py`: `49 passed in 58.71s`.

## 36-10 R36-E11

Ruling recorded at commit `fd4266a052` in `36-EXECUTION-RULINGS.md` (R36-E11), selected verbatim
"Pin both states (Recommended)". Test commit `3ec848f4eb`. REDs in memory through `$SP` plugin
`red36_11` (no tracked file edited). The checkpoint record is not edited:
`git diff --quiet 268fca792c965df699d1f0ba7608faec8b421757 HEAD -- <record>` exits 0.

Observation that forced the change, node
`tests/test_demo3_pregate_refusals.py::test_a_ruling_line_outside_its_ruling_body_is_reported`, before the edit:
`AssertionError: ('state', 'committed_record', 'PERFORMED')`, `assert 'PERFORMED' == 'NOT_PERFORMED'`,
`1 failed in 0.66s`.

Edit: the `committed_record` row reads `cb.blob_bytes_at(K3, checkpoint path)` instead of the working
tree and keeps every assertion (problems, state, selections, `_RECORD_SHA256`); the row count assertion
is untouched. After the loop, a helper asserts for the blob at R: its sha256 equals the digest in
`docs/demo3/CRITERIA_RULING_RECORD.json` checkpoint binding, the cited ruling commit equals R, the
working-tree record equals the blob, `asked_item_problems` is `[]`, state `PERFORMED`, 25 selections, none None.

GREEN, same node: `1 passed in 0.66s`.

1. RED (a), K3 read rebound to return the working-tree bytes. Same node: `1 failed in 0.56s`,
   `AssertionError: ('state', 'committed_record', 'PERFORMED')` (the row really reads K3).
2. RED (b), one byte appended to the bytes handed back for R. Same node: `1 failed in 0.83s`,
   `AssertionError: blob at R`.

Companion runs: fifteen Phase 36 files `955 passed in 390.85s (0:06:30)`;
`tests/test_suite_shard_partition.py tests/test_lint_line_length_regression.py`: `19 passed in 3.12s`.
Ruff check passes on the edited file; `ruff format --check` flags only a pre-existing line (516)
outside this edit.

## 36-11 Task 2

Plan: the post-criteria expected counts (`docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.*`, built by
`tests/demo3_post_criteria_builder.py`) and `tests/test_demo3_expected_counts_post_criteria.py`
(fourteen test functions). Built counts: fixture_evaluable 16 of 21 (complement 5), live_reachable
0 of 21 (complement 21). Every RED below is IN MEMORY through a scratchpad pytest plugin (override
rule 8): nothing on disk is disarmed, so the plan's "disarms restored" has nothing to restore;
`git diff --quiet HEAD -- docs/demo3 tests/demo3_post_criteria_builder.py src` exits 0 afterwards.

1. RED, one control's `fixture_evaluable.value` flipped in the bytes the committed JSON is read
   as. Two nodes, one run: `2 failed in 60.66s`.
   - `test_the_committed_counts_equal_derive_over_the_transformed_rows`: the rebuilt bytes differ
     from the read bytes at index 468 (`b'f' != b't'`).
   - `test_the_post_criteria_counts_agree_with_the_evaluators_under_the_ruled_record`:
     `AssertionError: EMS-CTRL-009`, `assert False == ('PASS' in ('PASS', 'FAIL', ...))`.
2. RED, `criteria_record.ruling_commit` read as a one-character flip.
   `test_post_criteria_counts_bind_to_the_criteria_ruling_commit`: `1 failed in 0.25s`,
   `AssertionError: assert '068fca792c96...' == '268fca792c96...'`.
3. RED, `post_criteria_rows` rebound to return the untransformed rows.
   `test_the_committed_counts_equal_derive_over_the_transformed_rows`: `1 failed in 56.03s`, bytes
   differ at index 418 (`b'F' != b'C'`).

GREEN: the file `14 passed` on the second run after one test repair (`1 failed, 13 passed in
234.59s` first: `blob_at_commit` returns a git object id, not text, so the HEAD-blob leg compares
the git blob id of the pinned bytes); then the file plus `tests/test_suite_shard_partition.py`
and `tests/test_demo3_layer_hygiene.py`: `29 passed in 287.84s (0:04:47)`.

Defect found in Task 1's schema by reading the cap gate (not by a failing run): the open-item
`control_id` pattern `^(EMS-CTRL-[0-9]{3})?$` is in no pinned pattern set. Repaired in the builder
as an enum of the record's own control ids plus the empty string; the schema was rebuilt by the
builder (record and view bytes unchanged), committed as `e2c6593b79`.

Post-ruling regression sample (one background run at a time, judged from pytest's own final line):

- Run (1), the sixteen Phase 36 test files together: `969 passed in 850.38s (0:14:10)`.
- Known-failure check negative controls: planted-unknown
  `failed=1 parsed=1 unknown=['tests/test_planted.py::test_not_known'] errors=0` EXIT=1; planted-known
  `failed=2 parsed=2 unknown=[] errors=0` EXIT=0.
- Run (2), the pin and src-walking sample (ten files): `142 passed in 544.00s (0:09:03)`; check
  `failed=0 parsed=0 unknown=[] errors=0` EXIT=0.
- Run (3), every `tests/test_demo0_*.py`: NOT RUN BY THIS EXECUTOR. It is due and will be launched
  by the orchestrator, and its result recorded here afterwards (ORCHESTRATOR DEVIATION; precedent
  27-06 and 36-18).

## 36-19 Task 1

Task 1 was started by one executor, which ran out of context, and finished by a second executor.
The precondition used the scoped form `git diff --quiet 298025a83e HEAD -- src tests docs/demo3`
(not H0), because the plan file itself was committed after H0 at 2c197f510f.

As observed by the first executor (the second re-read each final line from its output files):

- RED-A, unfixed tree, one node: `1 failed in 0.13s`; row `string_token`, control EMS-CTRL-009,
  pair assertion: `('PASS', ('CRITERION_MATCHED',))` where `('UNSUPPORTED', ('EVIDENCE_MALFORMED',))`
  was expected.
- GREEN after the fix: `2 passed in 0.65s` (the new test and `test_evaluators_never_raise_on_hostile_input`).
- Src commit debf5ae29d (the evaluators module alone).
- The seventeen Phase 36 files after the src commit: `970 passed in 975.50s (0:16:15)`.

As observed by the second executor (the unused `seam` import was removed from the new test file;
ruff clean; `tests/test_suite_shard_partition.py` `11 passed in 7.83s`):

- A8 digests before the RED-Bs: `git diff HEAD -- src tests docs/demo3 | sha256sum` =
  e98760041a361fa454a1deefb39edc474b8669ddc6436d6b139a63513dddb012; new test file sha256 =
  c34cabcb114a97ce099dbe4a0263cb332b5133985e2185cc6ed0ba987cde9633.
- RED-B `problems_shape` (`evaluators._problems_outside_contract` rebound to always False, in
  memory via a scratchpad plugin), node
  `tests/test_demo3_close_refusals.py::test_a_bundle_whose_problems_is_not_a_list_is_refused`:
  `1 failed in 0.33s`; row `string_token`, control EMS-CTRL-009, pair assertion, value
  `('PASS', ('CRITERION_MATCHED',))` against `('UNSUPPORTED', ('EVIDENCE_MALFORMED',))`, the same
  as RED-A. Digests after: identical to the above.
- RED-B `missing_leg` (`evaluators._missing_evidence` rebound to always False), same node:
  `1 failed in 0.35s`; row `slots_string`, control EMS-CTRL-009, pair assertion, shown
  `('PASS', ('CRITERION_MATCHED',))` against `('UNSUPPORTED', ('EVIDENCE_MISSING',))`. Digests
  after: identical to the above.
- GREEN without the plugin: `2 passed in 1.28s`.
- `tests/test_demo1a_profile_boundaries.py`: `23 passed in 3.54s`; `git diff --quiet HEAD -- src`
  EXIT=0.

## 36-19 Task 2

T-36-145: a ruling line is reported outside its ruling body whatever precedes its label. N0 = 266,
HEAD de0e3e44f2. New test
`tests/test_demo3_close_refusals.py::test_a_ruling_line_is_reported_whatever_precedes_its_label`.

- RED-A (unfixed `tests/demo3_criteria_gate.py`), that node: `1 failed in 0.79s`; row `two_spaces`,
  problems assertion, `assert [] == ['CRITERION_009: ruling line outside its ruling body']` (the
  seven rows before it, including `task_list_marker`, held).
- Fix: `_is_ruling_line` added, used in `_misplaced_ruling_problems`; the comment, the first
  docstring line and the `startswith` line changed (3 removed lines); ruff clean.
- GREEN, that node: `1 passed in 0.73s`.
- Four files (`test_demo3_criteria_gate.py`, `test_demo3_pregate_refusals.py`,
  `test_demo3_criteria_ruling_record.py`, `test_demo3_close_refusals.py`): `220 passed in 187.33s
  (0:03:07)`.
- A8 digest before RED-B: `git diff HEAD -- src tests docs/demo3 | sha256sum` =
  bf9fded24efcc6103af28ec380e9504a4631529768622fb7deba4d92cdac3927 (no untracked file created).
- RED-B `ruling_line_k3` (`g._is_ruling_line` rebound in memory to
  `line.startswith(g._RULING_LINE_PREFIXES)` via a scratchpad plugin), that node:
  `1 failed in 0.62s`; row `two_spaces`, problems assertion, `assert [] ==
  ['CRITERION_009: ruling line outside its ruling body']`. Digest after: identical to the above.
- The seventeen Phase 36 files after the commit 94dc1cf456: `971 passed in 1002.17s (0:16:42)`.
- `tests/test_lint_line_length_regression.py`: `8 passed in 2.39s`.

## 36-19 Task 3

CR36-W1: the criteria builder refuses notes beside an offered selection. N0 = 266, HEAD 6a68b7d8c2.

- RED-A (unfixed builder), node
  `tests/test_demo3_criteria_ruling_record.py::test_notes_beside_an_offered_selection_are_refused`:
  `1 failed in 0.60s`; row `offered_option_with_notes`, class-name assertion,
  `assert None == 'CheckpointMalformedError'`.
- Fix: `_notes_beside_selection_problems` and its use in `build_criteria_record`. Ruff on the two
  files: `All checks passed!`.
- GREEN, `tests/test_demo3_criteria_ruling_record.py`: `13 passed in 4.62s`.
- A8 digest of `git diff HEAD -- src tests docs/demo3 | sha256sum` before RED-B:
  `90ca540a6824866f17dfafeed10e20103b92c492b71039fad26b70fa94b7e8c3`; plugin sha256
  `44007f241476624e27b2fe0ab0e06a804e63903ba17af465cc9d4032c05685b9`.
- RED-B case `notes_check` (`cb._notes_beside_selection_problems` rebound to return an empty list
  via a scratchpad plugin), that node: `1 failed in 1.15s`; row `offered_option_with_notes`,
  `assert None == 'CheckpointMalformedError'`. Digest after: identical to the above.
- Commit 1b279feabe (builder, test file, ledger).
- `tests/test_lint_line_length_regression.py`: `8 passed in 3.13s`.
- `tests/test_demo3_criteria_gate.py -k test_review_packet_is_the_renderers_output`:
  `1 passed, 15 deselected in 90.26s (0:01:30)`.

## 36-19 Task 4

- N0 266; HEAD 80d93fafe9; A9 checks all as required.
- RED-A, `tests/test_demo3_criteria_ruling_record.py::test_the_criteria_schema_rejects_an_incoherent_item`
  against the committed schema: `1 failed in 0.29s`; `AssertionError: unasked_with_ruled_value`,
  `assert [] != []`.
- Fix: `tests/demo3_criteria_builder.py` (`_shape`, `_item_shapes`, `_item_schema`, `_coupling`,
  `build_criteria_schema`); schema rebuilt by `rebuild_criteria.py`: 281122 bytes, 0 CR, sha256
  `110d7ac99df59cd796039bc8a9da68b089a9a4bef1766636db4f4e4e4a62c446`. Record sha256 unchanged
  `91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6`.
- GREEN, the file: `14 passed in 5.41s`.
- A8 digest `git diff HEAD -- src tests docs/demo3 | sha256sum` before RED-B:
  `f871be27b02d4beaefc69d8c9b9f1dc99c4cafc8308c0b4a4bc0acfd83919ce5`; identical after each leg.
- RED-B `no_item_branches`: `1 failed in 0.36s`, `AssertionError: unasked_with_ruled_value`.
- RED-B `no_root_coupling`: `1 failed in 0.31s`, `AssertionError: criteria_decision_contradicts_item`.
- RED-B `no_ask_coupling`: `1 failed in 0.46s`,
  `AssertionError: unasked_kind_with_a_recorded_question`.
- Commit 05b4132c1d (builder, schema, test file, ledger).
- `tests/test_lint_line_length_regression.py`, `tests/test_demo3_w1_reach.py`,
  `tests/test_demo3_layer_hygiene.py`: `17 passed in 95.62s (0:01:35)`.
- Seventeen-file Phase 36 set: `973 passed in 953.42s (0:15:53)`.

## 36-19 Task 5

CR36-W3: the post-criteria counts schema constrains ids, coupling and counts. N0 = 266 at HEAD
f90fd559b4.

- RED-A (committed schema, one node
  `tests/test_demo3_expected_counts_post_criteria.py::test_the_counts_schema_rejects_an_incoherent_record`):
  `AssertionError: duplicated_control_id` / `assert [] != []`; `1 failed in 0.26s`.
- Rebuilt by `build_post_criteria_schema` via `write_outputs` (scratch script): record sha256
  `8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229` unchanged;
  `git diff --quiet HEAD -- docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.md`
  EXIT=0. Schema `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.schema.json`: 61098 bytes, sha256
  `6cec9e84fcbcf36f498aab47efb037dfb70b0feb8c9e5c6d63a50a19a53f0c5a` (plan simulation said about
  47 kB; recorded, not pre-registered).
- GREEN, whole file: `15 passed in 397.96s (0:06:37)`.
- A8 digest `git diff HEAD -- src tests docs/demo3 | sha256sum` before the first RED-B:
  `bce9458bae75b19a3a793417c2b62277dee6ffcdc3aef601a14ac15551a9febb`.
- RED-B `no_positions` (controls `allOf` deleted, in memory): `AssertionError: duplicated_control_id`;
  `1 failed in 0.23s`; digest after `bce9458bae75b19a3a793417c2b62277dee6ffcdc3aef601a14ac15551a9febb`.
- RED-B `no_counts` (root `allOf` deleted): `AssertionError: count_5`; `1 failed in 0.65s`; digest
  after `bce9458bae75b19a3a793417c2b62277dee6ffcdc3aef601a14ac15551a9febb`.
- RED-B `no_value_coupling` (`if`/`then`/`else` deleted from both states):
  `AssertionError: false_with_the_true_reason`; `1 failed in 0.30s`; digest after
  `bce9458bae75b19a3a793417c2b62277dee6ffcdc3aef601a14ac15551a9febb`.
- Commit 2911ef2171. Seventeen-file Phase 36 set plus `tests/test_demo3_w1_reach.py`,
  `tests/test_demo3_layer_hygiene.py` (already in the set) and
  `tests/test_lint_line_length_regression.py`: `987 passed in 1080.77s (0:18:00)`.

## 36-19 Task 6

CR36-W4. N0 = 266, HEAD at start 8b6a0dd430. Tree diff digest before the first RED-B
(`git diff HEAD -- src tests docs/demo3 | sha256sum`):
`7d5cfe36e905ae387db7cf60b041752ef8359ef73723cd3d239d9444070df313`.

- RED-A `tests/test_demo3_layer_hygiene.py::test_no_bare_supported_word_in_phase_36_files`, line
  290 of the post-criteria test unrepaired: count assertion (34) passed, hits assertion failed with
  exactly `['test_demo3_expected_counts_post_criteria.py: bare word']` (pytest: "Left contains one
  more item: 'test_demo3_expected_counts_post_criteria.py: bare word'"); `1 failed in 0.49s`.
- Pre-registered edits made: hygiene `_HELPER_STEMS` +3, `_TEST_STEMS` +5, `_RECORD_DOCS`, line
  57, the two `== 21` to `== 34`, `== 4` to `== 9`; post-criteria test line 290 from fragments.
  Removed lines vs H0: hygiene 4, post-criteria test 3.
- GREEN `tests/test_demo3_layer_hygiene.py`: `6 passed in 1.10s`.
- RED-B `stems_k` (`_TEST_STEMS` rebound to its twelve H0 entries):
  `test_no_bare_supported_word_in_phase_36_files` `AssertionError: assert (29 == 34)`;
  `1 failed in 0.47s`; tree digest after `7d5cfe36e905ae387db7cf60b041752ef8359ef73723cd3d239d9444070df313`.
- RED-B `docs_sweep` (`synthetic_value_problems` stubbed to return an empty list):
  `test_the_docs_sweep_fires_on_a_planted_file` fails on its first planted assertion,
  `AssertionError: SYNTHETIC_ONLY_VALUE_A`; `1 failed in 0.74s`; tree digest after
  `7d5cfe36e905ae387db7cf60b041752ef8359ef73723cd3d239d9444070df313`.
- Ruff: both edited files `All checks passed!`. Commit c1bd7f87d1 (two test files, ledger);
  `tests/test_lint_line_length_regression.py`: `8 passed in 2.26s`.

## 36-19 Task 6 -- closing regression

No repository file edited between the first launch and the last summary line.

- Rebuilds by code (`rebuild_criteria.py`, then `rebuild_post_criteria.py`): both `written`.
  Digests: `CRITERIA_RULING_RECORD.json`
  `91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6`;
  `EXPECTED_COUNTS_POST_CRITERIA.json`
  `8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229`;
  `EXPECTED_COUNTS_POST_CRITERIA.md`
  `d3eec72d882db51bfc71176010743c13b72c4e3364cbfb56706941f8fe149182` (all three unchanged);
  `CRITERIA_RULING_RECORD.schema.json`
  `110d7ac99df59cd796039bc8a9da68b089a9a4bef1766636db4f4e4e4a62c446` and
  `EXPECTED_COUNTS_POST_CRITERIA.schema.json`
  `6cec9e84fcbcf36f498aab47efb037dfb70b0feb8c9e5c6d63a50a19a53f0c5a` (both byte-identical to the
  committed files). `git diff --quiet HEAD -- docs/demo3` EXIT=0; no docs/demo3 path in porcelain.
- Run (1), the seventeen Phase 36 files: `976 passed in 1033.84s (0:17:13)`.
- Known-failure check controls: planted unknown exits 1 (`unknown=['tests/test_planted.py::test_not_known']`);
  planted known exits 0.
- Run (2), the ten-file pin sample: `142 passed in 681.32s (0:11:21)`; the check script
  `failed=0 parsed=0 unknown=[] errors=0`, EXIT=0.
- No `tests/test_demo0_*.py` and no suite shard was run: the orchestrator runs the three serial
  shards and the security re-audit after this plan (T-36-180 accepted).
- A2 (checkpoint record vs R) EXIT=0; A3 (packet vs K3) EXIT=0.
- Removed lines vs H0: hygiene 4, post-criteria test 3, ledger 0, `tests/suite_shards.json` 0.
  `git diff --stat 298025a83e HEAD -- src`: the evaluators module alone (15 insertions);
  11 paths changed under src, tests, docs. Porcelain 266.
