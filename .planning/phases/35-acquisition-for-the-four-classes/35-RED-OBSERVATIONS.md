# Phase 35 RED observations (append-only)

## 35-01 Task 1

Check: `evidence_authority_disclosure` computes the agreement from its four inputs (T-35-03).
Disarm: in `src/hayes_verify/demo2_supplied_artifact_seam.py` the line
`"evidence_authority_agreement": AGREE if agree else DISAGREE,` was changed to always answer `AGREE`.

- Backup sha256 before the disarm (scratchpad copy equal to the file):
  `d418ce7279ad6abe71ccd0bd8a258c81597b2d0dd6eb793cbfee610e4624a741`

RED, node
`tests/test_demo2_supplied_artifact_seam.py::test_the_authority_disclosure_reports_disagree_for_differing_values`:

```
>           assert disclosure["evidence_authority_agreement"] == "DISAGREE", variant
E           AssertionError: {'catalog_evidence_authority': 'Alpha evidence', 'catalog_scope': 'ORGANIZATION', 'premise_codes': ('PREMISE_X',), 'scope_registry_evidence_authority': 'Beta evidence', ...}
E           assert 'AGREE' == 'DISAGREE'
FAILED tests/test_demo2_supplied_artifact_seam.py::test_the_authority_disclosure_reports_disagree_for_differing_values
1 failed in 0.38s
```

Restore: file copied back from the backup; sha256 after restore
`d418ce7279ad6abe71ccd0bd8a258c81597b2d0dd6eb793cbfee610e4624a741` (equal).

GREEN, same node plus the whole file: `65 passed in 0.32s` (the node id was listed alongside the
file, so one test ran twice; the file alone is 64 tests, `64 passed in 0.43s`).

## 35-01 Task 2

Check: `observation_binding_problems` detects an observation that does not bind its record (T-35-08).
Disarm: in `src/hayes_verify/demo2_evidence_acquisition.py` a `return []` was inserted as the first
statement of `observation_binding_problems`.

- sha256 of the module before the disarm (scratchpad backup equal to the file):
  `3c3576f6230b165ef07ece45bc7e08c395920bed4ee8f539c0c223fb5379726d`

RED, node
`tests/test_demo2_evidence_acquisition.py::test_every_kept_record_has_a_digest_bound_observation_reference`:

```
>       assert acquisition.observation_binding_problems(tampered) != []
E       AssertionError: assert [] != []
FAILED tests/test_demo2_evidence_acquisition.py::test_every_kept_record_has_a_digest_bound_observation_reference
1 failed in 0.55s
```

Restore: file copied back from the backup; sha256 after restore
`3c3576f6230b165ef07ece45bc7e08c395920bed4ee8f539c0c223fb5379726d` (equal).

GREEN, `tests/test_demo2_evidence_acquisition.py`: `49 passed in 0.53s`. Both test files together:
`113 passed in 1.06s`.

## 35-01 Task 3

Tripwire RED (both new modules on disk, `tests/test_demo1a_profile_boundaries.py` unedited), node
`tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`,
pre-registered as `assert len(outside) == 45` with 47:

```
>       assert len(outside) == 45
E       AssertionError: assert 47 == 45
FAILED tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set
1 failed in 0.65s
```

GREEN after the R35-P1 edit (landing commit 7ce67c2e2e), summary lines verbatim:

- `tests/test_demo1a_profile_boundaries.py`: `23 passed in 7.13s`
- `tests/test_suite_shard_partition.py`: `11 passed in 1.99s`
- `tests/test_demo3_w1_reach.py`: `5 passed in 84.81s (0:01:24)`
- `tests/test_lint_line_length_regression.py` (after the landing commit): `8 passed in 7.58s`
- S5 command after the landing commit: `EXIT=0`; porcelain count 265 equals N0.
- `git diff --numstat HEAD~1 HEAD -- tests/test_demo1a_profile_boundaries.py`: `9 2` (the two
  removed lines are the `== 45` assertion and the docstring closing line).

DEMO-0 run (`tests/test_demo0_*.py`, step 7): NOT COMPLETED. Two background launches were stopped
by the harness at its background time limit before pytest printed a final summary line. The second
launch (timeout argument 7200000 ms) was stopped after the progress line reached 90% and showed
two `F` marks, at about 83 to 84%; no failed node id was printed because `-rA` output appears only
at the end. This is a cut-off run (template rule 14): it is not a result, the S13 id comparison was
not performed, and the Phase 15 token check (T-35-12) is therefore unverified by this plan.

## 35-01 Task 3 step 7 (orchestrator rerun after the developer ruling)

Developer ruling, 2026-10-05, on the cut-off DEMO-0 run above: "Rerun with a 2 h timeout
(Recommended)". The orchestrator reran the exact step 7 command with no other test process
running (`ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0` before and after), started
17:38 EDT, as a background run with a 7200000 ms limit:

`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo0_*.py`

Final summary line, verbatim:

```
1119 passed in 3687.55s (1:01:27)
```

S13 id comparison: no `FAILED` or `ERROR` line in the output; failed ids = {} (empty), a subset
of the two S13 ids. Neither S13 id failed in this run. Phase 15 token check (T-35-12): no DEMO-0
discovery test failed with both demo2 modules present at HEAD 5ac769b3c7.

## 35-02 Task 1

Leg file: `tests/test_demo2_chain_load_bearing.py`. 20 parametrised legs
(`test_the_check_is_load_bearing`, ids equal to the codes) plus four chain-integrity tests. Each leg:
refused with its own code and its check answering False; the one predicate rebound to a neutral
`True`; the pre-registered follow-on; `monkeypatch.undo()`; refused again. Every measured follow-on
equals the pre-registered table (no leg differed). Class legs also assert the other five classes
stay `ACQUIRED` through the disarm.

Leg run, final summary line verbatim:

```
24 passed in 0.58s
```

Out-of-test file disarms (S8). Each disarm backed the module up to the scratchpad first; sha256 of
`demo2_evidence_acquisition.py` before and after every restore:
`3c3576f6230b165ef07ece45bc7e08c395920bed4ee8f539c0c223fb5379726d` (equal);
`demo2_supplied_artifact_seam.py`:
`d418ce7279ad6abe71ccd0bd8a258c81597b2d0dd6eb793cbfee610e4624a741` (equal).

RED 1. `_class_seam_answered` made to `return True` first.
Node `tests/test_demo2_evidence_acquisition.py::test_a_seam_that_raises_is_source_unavailable_not_missing`
(all six parametrised cases) fails on its own status assertion:

```
>       assert entry["status"] == "SOURCE_UNAVAILABLE"
E       AssertionError: assert 'EVIDENCE_SUP...ATA_MALFORMED' == 'SOURCE_UNAVAILABLE'
6 failed in 0.28s
```

RED 2. `_every_class_record_carries_this_class` made to `return True` first.
Node `tests/test_demo2_evidence_acquisition.py::test_a_wrong_class_record_refuses_only_its_own_class`:

```
>       assert entry["status"] == "EVIDENCE_WRONG_CLASS"
E       AssertionError: assert 'ACQUIRED' == 'EVIDENCE_WRONG_CLASS'
5 failed in 0.25s
```

RED 3. `_class_acquisition_is_complete` made to `return True` first.
Node `tests/test_demo2_evidence_acquisition.py::test_an_unreadable_declared_item_is_incomplete_not_missing`:

```
>           assert entry["status"] == "ACQUISITION_INCOMPLETE", (cls, kept)
E           AssertionError: ('EMS_REPOSITORY_EVIDENCE', 0)
E           assert 'EVIDENCE_MISSING' == 'ACQUISITION_INCOMPLETE'
1 failed in 0.24s
```

RED 4. `_recomputed_digest_matches` (in `demo2_supplied_artifact_seam.py`) made to `return True` first.
Node `tests/test_demo2_supplied_artifact_seam.py::test_a_digest_mismatch_is_refused_for_every_supplied_class[EMS_SERVICE_EVIDENCE]`:

```
>       assert result["refused"] == "SUPPLIED_ARTIFACT_DIGEST_MISMATCH"
E       AssertionError: assert None == 'SUPPLIED_ARTIFACT_DIGEST_MISMATCH'
1 failed in 0.19s
```

GREEN after the last restore: `git diff --quiet -- src; echo EXIT=$?` printed `EXIT=0`, and the two
35-01 test files with the new leg file read `137 passed in 1.55s`.

Partition gate (`tests/test_suite_shard_partition.py`) after the shard row: `11 passed in 7.37s`.

## 35-02 Task 2

Test file: `tests/test_demo2_seam_contracts.py` (six tests; `_real_seams` is imported from
`test_demo1a_evidence_acquisition`, never copied). First run, final summary line verbatim:

```
6 passed in 5.09s
```

Scanner disarms (S8). The new test file was backed up to the scratchpad first; sha256 before and
after both restores: `7dfd2fed85b7ba9820ebbeadb9241d388175a578dcc65cd5835f1f9f48b6ff5b` (equal to
the backup). `git diff --quiet -- src; echo EXIT=$?` printed `EXIT=0` after the restores.

RED 1. `_seam_signature_offenders` made to `return []` first.
Node `tests/test_demo2_seam_contracts.py::test_the_signature_check_fires_on_a_planted_one_argument_seam`
fails on its planted assertion:

```
>       assert _seam_signature_offenders(fake_module) == ["PlantedSeam"]
E       AssertionError: assert [] == ['PlantedSeam']
1 failed in 0.23s
```

RED 2. `_forbidden_imports` made to `return set()` first.
Node `tests/test_demo2_seam_contracts.py::test_the_import_scan_fires_on_a_planted_provider_import`
fails on its planted assertion:

```
>       assert _forbidden_imports(plain, host, _FORBIDDEN_IMPORTS) == {git_reader}
E       AssertionError: assert set() == {'hayes_verif...a_git_reader'}
1 failed in 0.26s
```

GREEN after both restores: see the summary lines below.

Rerun after restores: `6 passed in 4.44s`. Partition gate (`tests/test_suite_shard_partition.py`): `11 passed in 0.93s`.

## 35-03 Task 1

Fixture-tamper RED (S8). `tests/fixtures/demo2/service/artifact.txt` was backed up to the scratchpad
first; one byte (`x`) was appended; the sidecar digest was kept. sha256 before the disarm and after
the restore: `9362419e2348a310d360540e111a92ede9e47a7cf575c1cc6352c9faac089092` (equal to the backup).

Node `tests/test_demo2_recorded_fixtures.py::test_each_recorded_fixture_is_ingested_by_its_class_seam[EMS_SERVICE_EVIDENCE]`
fails on its own assertion (digest mismatch, zero records):

```
>       assert envelope["refused"] is None
E       AssertionError: assert 'SUPPLIED_ARTIFACT_DIGEST_MISMATCH' is None
tests\test_demo2_recorded_fixtures.py:61: AssertionError
1 failed in 0.22s
```

GREEN after the restore: `tests/test_demo2_recorded_fixtures.py` reads `44 passed in 0.21s`.

## 35-03 Task 2

Issuer-arm RED (S8). `tests/test_demo2_fixture_sweep.py` was backed up to the scratchpad first; the
`issuer` arm of `_walk_json` was disarmed (compared against a never-matching value). sha256 before the
disarm and after the restore: `4f59c6adefd2f2fce53c175be5d20c0cf9ec58709d2a9b6669bb58b37928443f`
(equal to the backup).

Node `tests/test_demo2_fixture_sweep.py::test_the_fixture_sweep_fires_on_a_planted_ems_issued_fixture`
fails on its planted assertion:

```
>       assert problems == [f"demo2/service/supplied.json: issuer is {EMS_ISSUER}"]
E       AssertionError: assert [] == ['demo2/servi...ssuer is EMS']
tests\test_demo2_fixture_sweep.py:136: AssertionError
1 failed in 0.17s
```

GREEN after the restore: `tests/test_demo2_fixture_sweep.py` reads `20 passed in 0.21s`; the measured
census equals the pre-registered `{"json_files": 34, "ems_class_fixture_files": 2}` (asserted by
`test_no_fixture_carries_an_ems_issued_record`). Partition gate `11 passed in 0.88s`.

## 35-04 Task 1

Open-object RED (S8). `docs/demo3/ACQUISITION_OUTPUT.schema.json` was backed up to the scratchpad
first; the `additionalProperties` key was deleted from the `provenance` object of
`EMS_SERVICE_EVIDENCE` and the file rewritten canonically. sha256 before the disarm and after the
restore: `b72dce1d8fb7d3df48b4f942d5dcbd93dc12da199b09465c1a56c3e558c42083` (equal to the backup).

Node `tests/test_demo2_acquisition_schema.py::test_the_acquisition_schema_is_closed_and_tightly_constrained`
fails on `open_object_problems`:

```
>       assert checks.open_object_problems(schema) == []
E       assert ["object node...ed', 'type']"] == []
E         Left contains one more item: "object node without additionalProperties:false: ['properties', 'required', 'type']"
tests\test_demo2_acquisition_schema.py:69: AssertionError
1 failed in 0.18s
```

GREEN after the restore: `tests/test_demo2_acquisition_schema.py` reads `13 passed in 0.22s`.

## 35-04 Task 2

Issuer-enum RED (S8). `docs/demo3/ACQUISITION_OUTPUT.schema.json` was backed up to the scratchpad
first; `"VENDOR"` was appended to the `EMS_SERVICE_EVIDENCE` issuer enum and the file rewritten
canonically. sha256 before the disarm and after the restore:
`b72dce1d8fb7d3df48b4f942d5dcbd93dc12da199b09465c1a56c3e558c42083` (equal to the backup).

Node `tests/test_demo2_acquisition_output.py::test_an_issuer_outside_the_enum_is_rejected` fails
because the widened enum accepts the foreign issuer (no error):

```
>           assert _errors(mutated) != [], cls
E           AssertionError: EMS_SERVICE_EVIDENCE
E           assert [] != []
tests\test_demo2_acquisition_output.py:145: AssertionError
1 failed in 0.26s
```

GREEN after the restore: `test_the_acquisition_schema_file_equals_its_builder` and the whole output
file read `10 passed in 2.02s`; `git diff --quiet -- docs/demo3/ACQUISITION_OUTPUT.schema.json` EXIT=0.
Full output file: `9 passed in 3.68s`. Measured: 10 of 10 malformed-record variants refused by the
orchestrator and rejected by the frozen record, none `ACQUIRED` (as pre-registered).

## 35-05 Task 1

Measured before writing: sha256 over CRLF-normalised bytes equals the pre-registered pins
(`demo1a_evidence_acquisition.py` `ecfbd3516a067ac288821b75ae3b12d98ddec11642cf38581b7f5351cdb67492`,
`demo1b_evidence_acquisition.py` `03bc36017d3c64c686d43b9e23ad27c8e1c3bc2ed0c8fe1aef49aeec1fb3e771`);
`git diff --quiet c5d7a56df4 HEAD -- <both>` EXIT=0. Closure tops of the three pre-registered modules
equal the pre-registered sets (asserted by the sweep test).

RED 1, transitive arm (S8). `tests/test_demo2_layer_confinement.py` backed up to the scratchpad
(sha256 `c16e68e59a48b910e141e0466c92b703e312151804f2a8b3367b0dc611eef0cc`); the single
`import_closure(path, module_name)` call in `network_reach_problems` was replaced by the module's own
`ast` imports only (no first-party recursion, no dynamic sites). Node
`tests/test_demo2_layer_confinement.py::test_the_network_sweep_fires_on_a_transitive_first_party_reach`
fails because the real `demo1a_git_reader` reach is no longer seen:

```
>       assert problems
E       assert []
tests\test_demo2_layer_confinement.py:132: AssertionError
1 failed in 0.35s
```

Restored; sha256 after restore equal (`c16e68e5...eef0cc`).

RED 2, planted `socket` (S8). `src/hayes_verify/demo2_evidence_acquisition.py` backed up (sha256
`3c3576f6230b165ef07ece45bc7e08c395920bed4ee8f539c0c223fb5379726d`); a function-local `import socket`
was appended (not committed). Node
`tests/test_demo2_layer_confinement.py::test_every_demo2_and_demo3_module_closure_is_network_free`
fails naming `socket`:

```
E       assert ["hayes_verif...s ['socket']"] == []
E         Left contains one more item: "hayes_verify.demo2_evidence_acquisition: forbidden imports ['socket']"
1 failed in 0.42s
```

Restored; sha256 after restore equal (`3c3576f6...79726d`); `git diff --quiet -- src; echo EXIT=$?`
prints `EXIT=0`.

GREEN after both restores: `tests/test_demo2_layer_confinement.py` reads `13 passed in 0.40s`;
`tests/test_suite_shard_partition.py` reads `11 passed in 1.19s`.

Post-commit line-length gate: `tests/test_lint_line_length_regression.py` reads `8 passed in 2.33s`.

## 35-05 Task 2 — phase gate

Preconditions: `ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0` before the runs; each run was
serial in the background; judged from pytest's own final summary line only.

- (a) all nine `tests/test_demo2_*.py` files: `242 passed in 8.23s` (0 failed).
- (b) every `tests/test_demo3_*.py` file: `100 passed in 413.97s (0:06:53)` (0 failed).
- (c) `test_demo1a_profile_boundaries`, `test_suite_shard_partition`,
  `test_lint_line_length_regression`, `test_aa4_suite_credential_sweep`,
  `test_demo1a_evidence_acquisition`, `test_demo1a_reconciliation`:
  `1 failed, 249 passed in 360.36s (0:06:00)`; the one failed id is
  `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`, the
  pre-registered known failure of `34-SUITE-RUN.md` (compared by id: equal).
- (d) `tests/test_demo0_*.py` with `-rA`: `1119 passed in 3700.82s (1:01:40)` (0 failed; within S13).

`git diff --quiet c5d7a56df4 HEAD -- "src/hayes_verify/demo1a_*.py" "src/hayes_verify/demo1b_*.py"
schemas .gitignore pyproject.toml docs/demo1a docs/demo1b; echo EXIT=$?` printed `EXIT=0`.
`git ls-files src/hayes_verify | grep -c "demo2_"` printed `2` (R35-P1).
The three-shard full suite is the orchestrator's phase-close step.

## 35-06 Task 1

Gap closure (R35-G1): structural values, empty-class provenance, refusal reasons (CR35-02, 05, 06,
07). Preconditions: N0 = 265 (`git status --porcelain | wc -l`); `ps -W | grep -i venv | grep -ic
"pytho[n]"` printed `0` before every run. Before: the three files read `137 passed`.

Harness note (recorded, not a deviation of the plan). The first R2-R4 pass was discarded: R3 and R4
insert the same number of bytes and ran within one second, so R4's disarm picked up R3's cached
bytecode and R4's node read `1 passed` (it measured R3's disarm, not R4's). The harness was then
changed to give each disarmed file a unique mtime and to run with `-B` and
`PYTHONDONTWRITEBYTECODE=1`; R1-R4 below are the re-run, all four. Each disarm inserts `return True`
as the first body statement of the named helper (file backup in the scratchpad before disarm; the
file is rewritten from the original bytes in a `finally`).

- R1 (seam `_value_is_structural` -> `return True`), node
  `tests/test_demo2_supplied_artifact_seam.py::test_provenance_with_edge_whitespace_or_a_control_character_is_refused[supplied_by-edge-leading]`
  fails on its own assertion: `AssertionError: assert None == 'SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE'`
  (`1 failed in 0.13s`). sha256 before = after =
  `4f51da103462383cc28caf8c39e00a7f74346d1bc4399e51da88aad921aa180b`.
- R2 (orchestrator `_value_is_structural` -> `return True`), nodes
  `tests/test_demo2_evidence_acquisition.py::test_provenance_that_is_not_structural_is_refused[supplied_by-edge-leading]`
  fails `assert 'ACQUIRED' == 'EVIDENCE_SUPPLIED_METADATA_MALFORMED'` (`1 failed in 0.22s`) and
  `...::test_a_declared_item_that_is_not_structural_is_source_unavailable` fails
  `assert 'ACQUISITION_INCOMPLETE' == 'SOURCE_UNAVAILABLE'` (`1 failed in 0.20s`).
- R3 (`_provenance_is_absent_or_sound` -> `return True`), node
  `...::test_provenance_on_an_empty_class_is_none_or_sound` fails
  `assert 'EVIDENCE_MISSING' == 'EVIDENCE_SUPPLIED_METADATA_MALFORMED'` (`1 failed in 0.26s`).
- R4 (`_refusal_reasons_are_empty` -> `return True`), node
  `...::test_refusal_reasons_without_a_refusal_are_refused` fails
  `assert 'ACQUIRED' == 'EVIDENCE_ARTIFACT_REFUSED'` (`1 failed in 0.44s`).
- R2, R3, R4 on `src/hayes_verify/demo2_evidence_acquisition.py`: sha256 before = after =
  `d44894c31416b5d959ca4aed936396e58ccb4d5d0970118dd75d3e5d2a0d68e2` for each.

GREEN after every restore: the three files read `176 passed in 0.45s`; the nine
`tests/test_demo2_*.py` files read `281 passed in 16.73s`.

## 35-06 Task 2

Gap closure (R35-G1): slot binding (CR35-01), disclosure and premise contract (CR35-03), agreement
recomputed (CR35-04), supplied form and class (CR35-07), and R35-G1's authorised BASELINE change.
`ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0` before every run.

BASELINE RED (the forced change, recorded before it was made). With the source changed and the test
file not yet edited, node `tests/test_demo2_evidence_acquisition.py::test_the_baseline_acquires_every_class`
failed as pre-registered:

```
E       AssertionError: assert {'EMS_APPLICA...CQUIRED', ...} == {'EMS_APPLICA...CQUIRED', ...}
E         Omitting 2 identical items, use -vv to show
E         Differing items:
E         {'EMS_SERVICE_EVIDENCE': 'EVIDENCE_SUPPLIED_METADATA_MALFORMED'} != {'EMS_SERVICE_EVIDENCE': 'ACQUIRED'}
E         {'EMS_ORGANIZATIONAL_EVIDENCE': 'EVIDENCE_SUPPLIED_METADATA_MALFORMED'} != {'EMS_ORGANIZATIONAL_EVIDENCE': 'ACQUIRED'}
E         {'EMS_APPLICATION_EVIDENCE': 'EVIDENCE_SUPPLIED_METADATA_MALFORMED'} != {'EMS_APPLICATION_EVIDENCE': 'ACQUIRED'}
E         {'EMS_EMS_EVIDENCE': 'EVIDENCE_SUPPLIED_METADATA_MALFORMED'} != {'EMS_EMS_EVIDENCE': 'ACQUIRED'}
1 failed in 0.33s
```

(The three files at that moment read `27 failed, 149 passed`: every failure is a consequence of the
one default slot line, the new Task 1 condition legs and the 20 existing legs driving the shared
`_seams_with` baseline; no existing assertion is edited by the one change below.) The one authorised
edit was then made: a module-level `_DESIGN_SLOT_BY_CLASS` literal above `_supplied_envelope`, and
the default line `"slot_id": "S_SYNTHETIC_SLOT",` became `"slot_id": _DESIGN_SLOT_BY_CLASS[cls],`.
GREEN: the same node reads `1 passed in 0.17s`; the three files read `176 passed in 0.51s` (no
existing test went red beyond the pre-registered node).

Disarm REDs (same harness as Task 1: unique mtime, `-B`, bytecode off; file rewritten from the
original bytes in a `finally`; sha256 before = after for each):

- R5 seam `_slot_is_bound_to_the_class` -> `return True`, node
  `tests/test_demo2_supplied_artifact_seam.py::test_a_slot_other_than_the_class_design_slot_is_refused[EMS_SERVICE_EVIDENCE]`
  fails `assert None == 'SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED'` (wrong slot `S052_ATTRIBUTION_RECORD`),
  `1 failed in 0.16s`; sha256 `ccab0d4c38abe0e6252d3e21b47ac6acda9a84db4a3acc0e6880abaa3091ef04`.
- R6 `_slot_is_the_design_slot` -> `return True`, node
  `tests/test_demo2_evidence_acquisition.py::test_a_slot_other_than_the_design_slot_is_refused[EMS_SERVICE_EVIDENCE]`
  fails `assert 'ACQUIRED' == 'EVIDENCE_SUPPLIED_METADATA_MALFORMED'`, `1 failed in 0.23s`.
- R7 `_envelope_is_the_supplied_form` -> `return True`, node
  `...::test_an_envelope_that_is_not_the_supplied_form_is_refused[EMS_EMS_EVIDENCE]` fails
  `assert 'ACQUIRED' == 'EVIDENCE_SUPPLIED_METADATA_MALFORMED'`, `1 failed in 0.25s`.
- R8 `_envelope_names_its_own_class` -> `return True`, the same node fails the same assertion,
  `1 failed in 0.22s` (a separate disarm; the form variant is the first broken envelope in R7 and the
  class variant is the third in R8).
- R9 `_disclosure_values_are_in_contract` -> `return True`, node
  `...::test_a_disclosure_value_outside_the_contract_is_refused[scope-over-cap]` fails
  `assert 'ACQUIRED' == 'EVIDENCE_SUPPLIED_METADATA_MALFORMED'`, `1 failed in 0.34s`.
- R10 `_premise_codes_are_codes` -> `return True`, node
  `...::test_a_premise_code_outside_the_code_shape_is_refused[lower]` fails the same assertion,
  `1 failed in 0.44s`.
- R11 `_agreement_matches_the_values` -> `return True`, node
  `...::test_an_agreement_that_contradicts_its_values_is_refused` fails the same assertion,
  `1 failed in 0.44s`.
- R6-R11 on `src/hayes_verify/demo2_evidence_acquisition.py`: sha256 before = after =
  `89b3768ba19153cf0811c7c3670e4e6cd73af5a5aecd680e7ca7025671a1f335` for each.

GREEN after every restore: the three files read `218 passed in 0.46s`; the nine
`tests/test_demo2_*.py` files read `323 passed in 7.28s`.

## 35-06 Task 3

Gap closure (R35-G2): two-pass record-id uniqueness (CR35-08) and the condition-leg integrity test.
`ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0` before the runs. Before the new tests the
three files still read `218 passed` with the restructured walk (the spy test and the two-keeper
collision test unchanged).

- R12 `_keeps_records_apart_from_uniqueness` -> `return True` (every class counted), node
  `tests/test_demo2_evidence_acquisition.py::test_a_class_that_drops_its_records_never_refuses_another_by_record_id[unavailable]`
  fails on its own assertion: `assert 'EVIDENCE_RECORD_ID_NOT_UNIQUE' == 'ACQUIRED'` (the repository
  is refused by the unavailable platform's record id), `1 failed in 0.23s`. sha256 before = after =
  `c44a9e7f35caf06141aab2e68f48d56f8d0f164575c1b759caf98efabcc601a7`. Same harness as Tasks 1-2.

GREEN after the restore: `tests/test_demo2_chain_load_bearing.py` alone reads `39 passed in 0.24s`
(its 24 pre-existing tests, including the spy test, unchanged); the three files read
`227 passed in 0.47s`; the nine `tests/test_demo2_*.py` files read `332 passed in 8.64s`.

Removed-line audit, `git diff fa57181963 HEAD --numstat` over the three test files (added, removed):
`244 0` chain, `421 1` evidence (the one removed line is the authorised
`"slot_id": "S_SYNTHETIC_SLOT",` default), `56 0` seam.

## 35-07 Task 1

Control-character guard in the contract (CR35-09, D35-14), masking fixture removed (CR35-01, test
layer), acceptance implies schema for supplied metadata (CR35-12). `ps -W | grep -i venv | grep -ic
"pytho[n]"` printed `0` before each run. Interpreter check printed
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. N0 = 265. Disarm harness: backup to
the scratchpad, sha256 recorded, exactly one replacement, a unique mtime, `-B` and
`PYTHONDONTWRITEBYTECODE=1`, restore in a `finally`, sha256 compared (the 35-06 staleness lesson).

### Test-first REDs (against the committed contract, which is the defect)

- `tests/test_demo2_acquisition_output.py::test_a_control_character_in_a_structural_field_is_rejected[supplied_by]`
  fails on its own assertion: `AssertionError: ('supplied_by', "'x\n'")`, `assert [] != []` (the
  contract accepts "x\n").
- `tests/test_demo2_acquisition_schema.py::test_every_structural_and_code_node_carries_the_control_character_guard`
  fails on its own assertion: `AssertionError: ('committed', {'maxLength': 23, ... 'type': 'string'})`,
  `assert None == [{'$ref': '#/$defs/no_control_characters'}]` (no node is guarded).
- Both nodes together: `2 failed in 0.37s`.

### Regeneration

`write_acquisition_schema.py` (scratchpad; asserts the package resolves under this repository's
`src/hayes_verify`) called `write_acquisition_schema()`. Measured against the pre-registered figures:
sha256 `fbd90ebeee8136c457bd3c3ee6a9dc47d2ac60a0037af530a347301a5714babc` (equal), 76521 bytes
(equal), `grep -c '"\$ref": "#/\$defs/no_control_characters"'` prints `43` (equal), `grep -c
'"additionalProperties": false'` prints `37` (equal), `grep -c $'\r'` prints `0`.
`schema_guard_diff.py` (base `fa57181963:docs/demo3/ACQUISITION_OUTPUT.schema.json`) printed
`ONLY_GUARDS_ADDED 40`.

GREEN after regeneration: schema and output files `48 passed in 3.23s`.

### Disarm REDs (sha256 before equal to after in every case)

- R-H builder: `"supplied_by": _guarded(...)` back to the bare node. Nodes
  `tests/test_demo2_acquisition_schema.py::test_every_structural_and_code_node_carries_the_control_character_guard`
  (`AssertionError: ('builder', {'pattern': ...` on the builder-side sweep) and
  `tests/test_demo2_acquisition_schema.py::test_the_acquisition_schema_file_equals_its_builder` both
  fail, `2 failed in 0.28s`. `tests/demo2_schema_builder.py` sha256 before = after =
  `d1f104a8b05a65aaa94539b3eed886e1076d135429d6547e72a6ef0734ab1384`.
- R-I orchestrator `_slot_is_the_design_slot` -> `return True`. Node
  `tests/test_demo2_acquisition_output.py::test_the_stub_envelopes_carry_the_design_slot_without_repair`
  fails: `assert 'ACQUIRED' == 'EVIDENCE_SUP...ATA_MALFORMED'` (the synthetic-slot stub is ACQUIRED),
  `1 failed in 0.27s`.
- R-J orchestrator `_value_is_structural` -> `return True`. Node
  `tests/test_demo2_acquisition_output.py::test_supplied_metadata_acceptance_implies_schema_acceptance[provenance-edge-space]`
  fails on its status assertion: `AssertionError: ('provenance-edge-space', 'ACQUIRED')`,
  `1 failed in 0.29s`.
- After R-I and R-J, `src/hayes_verify/demo2_evidence_acquisition.py` sha256 =
  `c44a9e7f35caf06141aab2e68f48d56f8d0f164575c1b759caf98efabcc601a7`, equal to both backups, and
  `git diff --quiet -- src; echo EXIT=$?` printed `EXIT=0`.

### GREEN and audits

Schema and output files `48 passed in 3.23s`; the nine `tests/test_demo2_*.py` files
`358 passed in 8.65s` (schema 14, output 34, as pre-registered). Lint of the three edited `.py`
files: `All checks passed!`. `git diff fa57181963 --numstat`: output test `219 15`, schema test
`30 0`; the 15 removed lines are the authorised fixture (all lines of the deleted autouse fixture and
its two trailing blank lines).

## 35-07 Task 2

Artifact-byte AST scan (CR35-10, D35-05) and the tightened fixture sweep (CR35-11, D35-08).
`ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0` before each run. Same disarm harness as
Task 1 (backup, sha256, one replacement, unique mtime, `-B`, restore in a `finally`, sha256
compared). The seam docstring edit changed only the D35-05 paragraph (two lines).

GREEN before the disarms: the two files `134 passed in 1.75s` (seam 100, sweep 34), real-tree sweep
and census `{"json_files": 34, "ems_class_fixture_files": 2}` unchanged.

- R-A (CR35-10's gap, recorded as evidence): in the seam module,
  `_recomputed_digest_matches` gained `if artifact[:4] == b"%PDF": return False`. Node
  `tests/test_demo2_supplied_artifact_seam.py::test_artifact_bytes_reach_only_the_digest_and_the_type_check`
  fails on its own assertion: `AssertionError: assert ['line 172: N... a Subscript'] == []` (the
  name bound to the artifact bytes is used by a Subscript), while
  `tests/test_demo2_supplied_artifact_seam.py::test_the_seam_never_parses_artifact_content` passes
  on the same plant: `1 failed, 1 passed in 0.16s`. sha256 before = after =
  `5c5670c5d8337fd3ff507eee8d707c026e9e7d3abb2694fb574086f81c7285bd`.
- R-B issuer comparison back to exact (`value == EMS_ISSUER`): node
  `tests/test_demo2_fixture_sweep.py::test_the_fixture_sweep_fires_on_a_case_or_whitespace_variant_issuer[ems]`
  fails: `assert [] == ['demo2/servi...ssuer is EMS']`, `1 failed in 0.17s`.
- R-C key comparison back to exact (`key in EMS_RECORD_LIKE_KEYS`): node
  `...::test_the_fixture_sweep_fires_on_a_case_variant_record_like_key[Findings]` fails:
  `assert [] == ['demo2/servi...key Findings']`, `1 failed in 0.14s`.
- R-D non-JSON text scan skipped (`if False and ...`): node
  `...::test_the_fixture_sweep_fires_on_an_ems_issuer_in_a_non_json_file[yaml]` fails:
  `assert [] == ['demo2/servi...ssuer is EMS']`, `1 failed in 0.16s`.
- R-E prefix rule back to "marker anywhere": node
  `...::test_the_fixture_sweep_requires_the_marker_as_a_prefix` fails:
  `assert [] == ['demo2/ems/a...s the marker']`, `1 failed in 0.20s`.
- R-F nested recognition back to top-level only: node
  `...::test_the_fixture_sweep_recognises_a_nested_ems_class_declaration` fails:
  `assert [] == ['other/neste...s the marker']`, `1 failed in 0.21s`.
- R-B..R-F: `tests/test_demo2_fixture_sweep.py` sha256 before = after =
  `414be21155f1b6ab48aac954b9c6a503f7a77e66a96ddfdd086a3da18735d38b` in each case.
  `git diff --quiet -- src/hayes_verify/demo2_evidence_acquisition.py; echo EXIT=$?` printed `EXIT=0`.

GREEN after the restores: the two files `134 passed in 1.06s`; the nine `tests/test_demo2_*.py`
files `385 passed in 9.25s`. Lint of the three edited `.py` files: `All checks passed!`.

Audits (`git diff fa57181963 --numstat`): seam tests `230 0`; sweep tests `115 6`, the six removed
lines in four hunks headed `_walk_json` (2), `_is_ems_class_fixture` (2) and
`fixture_sweep_problems` (2) (`git diff -U0`); `EXPECTED_CENSUS`, `EMS_RECORD_LIKE_KEYS` and every
existing test body are untouched. `git diff -U0 13de3398d9 -- src/hayes_verify/demo2_supplied_artifact_seam.py`
shows only the docstring paragraph.

## 35-07 Task 3 — phase gate after closure

No source edit. Porcelain count 265 (= N0) before every run; `ps -W | grep -i venv | grep -ic
"pytho[n]"` printed `0` before every run; one run at a time. Each line below is pytest's own final
summary line, read from the output file.

- (a) the nine `tests/test_demo2_*.py` files: `385 passed in 7.90s` (pre-registered 385).
- (b) `tests/test_demo3_*.py` (8 files): `100 passed in 420.58s (0:07:00)` (pre-registered 100).
- (c) the six governance files (`tests/test_demo1a_profile_boundaries.py`,
  `tests/test_suite_shard_partition.py`, `tests/test_lint_line_length_regression.py`,
  `tests/test_aa4_suite_credential_sweep.py`, `tests/test_demo1a_evidence_acquisition.py`,
  `tests/test_demo1a_reconciliation.py`): `1 failed, 249 passed in 355.62s (0:05:55)`; the one failed
  id is `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`, the
  pre-registered id exactly.
- (d) `tests/test_demo0_*.py`, `-rA`: `2 failed, 1117 passed in 3857.98s (1:04:17)` (1119 tests).
  Failed ids by id: `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
  and `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`
  (each `subprocess.TimeoutExpired` from the `hayes_verify.demo0_summary` subprocess). These are
  exactly S13's two ids, so the failed ids are a subset of S13's two; 35-05 had measured
  `1119 passed` (the two 180 s timeouts did not fire in that run).

Command outputs: `git diff --quiet c5d7a56df4 HEAD -- "src/hayes_verify/demo1a_*.py"
"src/hayes_verify/demo1b_*.py" src/hayes_verify/demo3_support_derivation.py schemas contracts
.gitignore .gitattributes pyproject.toml docs/demo1a docs/demo1b
docs/demo3/PER_CONTROL_DESIGN_RECORD.json docs/demo3/FIELD_LENGTH_MEASUREMENT.json
docs/demo3/DESIGN_RULING_RECORD.json; echo EXIT=$?` printed `EXIT=0`;
`git ls-files src/hayes_verify | grep -c "demo2_"` printed `2`.

Plan-wide removed-line audit, `git diff fa57181963 HEAD --numstat --` over the test files and the
builder (added, removed): output test `219 15`, schema test `30 0`, chain `244 0`, evidence `421 1`,
sweep `115 6`, seam `230 0`, builder `46 30`. The removals match the pre-registered figures (1
evidence, 15 output, 6 sweep helper lines) and the builder's 30 are the multi-line nodes re-indented
when wrapped in `_guarded(` (the builder is a Phase 35 file, not in the test-only audit's list of
zero-removal files; `schema_guard_diff.py` proved the output differs from the base by only the 40
guards).

## 35-08 Task 1

Intra-class uniqueness decided in pass A (R35-G4, CR35R2-W1, R35-G2). N0 = 265 at HEAD
`c245ad58c3`. Interpreter check printed this repository's `src/hayes_verify/__init__.py`. Starting
sha256 of the orchestrator `c44a9e7f35caf06141aab2e68f48d56f8d0f164575c1b759caf98efabcc601a7`;
schema `fbd90ebeee8136c457bd3c3ee6a9dc47d2ac60a0037af530a347301a5714babc` (untouched). Pre-run
collection of the three files read `240 passed` as registered.

Test-first RED (committed module is the defect), run with `-B`, two node ids:

- `tests/test_demo2_evidence_acquisition.py::test_a_class_that_drops_its_records_never_refuses_another_by_record_id[internal-duplicate]`
  failed on `assert statuses[_REPOSITORY] == repository`:
  `AssertionError: assert 'EVIDENCE_RECORD_ID_NOT_UNIQUE' == 'ACQUIRED'`.
- `tests/test_demo2_evidence_acquisition.py::test_an_internal_duplicate_never_refuses_another_class[EMS_PLATFORM_EVIDENCE]`
  failed on `assert others == dict.fromkeys(others, "ACQUIRED")`: differing item
  `{'EMS_REPOSITORY_EVIDENCE': 'EVIDENCE_RECORD_ID_NOT_UNIQUE'} != {'EMS_REPOSITORY_EVIDENCE': 'ACQUIRED'}`.
  Final line `2 failed in 0.67s`.

GREEN: three files `250 passed in 0.70s`; nine `tests/test_demo2_*.py` files `395 passed in 20.03s`.
Post-GREEN sha256 of the orchestrator
`95e1ee2a43ffd238ce2a1aac3d4935ec9e26edc9d5beb76954b524126d41dc2b`.

File disarms (each run with `-B`, a distinct mtime, restored by hand and sha256 re-measured equal to
the post-GREEN backup `95e1ee2a...dc2b` before the next):

- R-W1a, `_record_ids_are_unique_within` returns `True`: the `[internal-duplicate]` node failed with
  `assert 'EVIDENCE_RECORD_ID_NOT_UNIQUE' == 'ACQUIRED'` (`1 failed`), and the
  `test_an_internal_duplicate_never_refuses_another_class[EMS_PLATFORM_EVIDENCE]` node failed
  (`1 failed`). sha256 after restore equal.
- R-W1b, pass A only: `_record_ids_are_unique_within(state)` replaced with `True`: the same
  `[internal-duplicate]` node failed (`assert 'EVIDENCE_RECORD_ID_NOT_UNIQUE' == 'ACQUIRED'`), and
  `test_a_cross_class_record_id_collision_refuses_both_classes` passed (`1 passed`) on the same
  disarm: the pass-A clause is what closes W1; the predicate alone still refuses the twin. sha256
  after restore equal.
- R-K1 (kill-regression check of 35-06 R12), `_keeps_records_apart_from_uniqueness` returns `True`:
  `...[unavailable]` still failed (`assert 'EVIDENCE_RECORD_ID_NOT_UNIQUE' == 'ACQUIRED'`,
  `1 failed`). sha256 after restore equal.

After the series `git diff --quiet -- src; echo EXIT=$?` printed `EXIT=1` (the GREEN edit is
uncommitted) and the module sha256 equalled the post-GREEN backup. The chain-file legs
`test_each_35_08_condition_is_load_bearing` (2) and the AST-based
`test_every_35_08_condition_helper_is_legged_and_called_by_its_position` are inside the 250.

## 35-08 Task 2

Seam answers copied at the boundary, never a raise (R35-G4, CR35R2-W2, D35-10). Task 1 committed as
`c5838bf8fa`; line-length gate after it `8 passed in 7.97s` (0 failed). Starting orchestrator sha256
`95e1ee2a43ffd238ce2a1aac3d4935ec9e26edc9d5beb76954b524126d41dc2b`.

Test-first RED (the committed Task 1 module put back for the run, then the Task 2 module restored;
each run with `-B`):

- `...test_demo2_evidence_acquisition.py::test_a_hostile_declared_item_never_makes_the_acquisition_raise[raising-repr]`
  raised `RuntimeError: a hostile seam value was asked for something` from `_carried_item`
  (`demo2_evidence_acquisition.py:348`, reached through `_declared_items_of`,
  `_class_acquisition_is_complete`, `_walk_classes`, `acquire_six_class_evidence`).
- `...::test_a_hostile_declared_item_never_makes_the_acquisition_raise[deep-nesting]` raised
  `RecursionError: maximum recursion depth exceeded while getting the repr of an object` from the
  same `_carried_item` path.
- `...::test_a_hostile_seam_answer_never_makes_the_acquisition_raise[dict-subclass-envelope]` raised
  `RuntimeError: a hostile seam value was asked for something` from `_class_seam_answered`
  (`demo2_evidence_acquisition.py:489`, the subclass's `get`).

GREEN: three files `266 passed in 1.03s` (the first run read `266 passed in 1.51s`); output file
alone `35 passed in 3.96s`; nine `tests/test_demo2_*.py` files `412 passed in 8.19s`. Post-GREEN
orchestrator sha256 `b85c94696551d88dee644a23b874579186e4e01db3d61a3e6d35d193569f5707`; evidence
test file `f6a531de80345b5de148cab07c8b90cc16e9c45630e1c422e73d68433fa8610e`. The schema and the
seam module sha256 equal their registered values (`fbd90ebe...babc`, `5c5670c5...85bd`).

Observation, CR35R2-I2 (debt, not claimed): `$SP/i2_probe.py` (this repository's `src` first on
`sys.path`; printed module file
`C:\temp\standars\hayes-verify\src\hayes_verify\demo2_evidence_acquisition.py`, T-1-28 holds). The
review's probe 3 (an always-true `__eq__` object as `evidence_authority_agreement`) reads the
service status `EVIDENCE_SUPPLIED_METADATA_MALFORMED`; probe 3b (that object as both
`acquisition_form` and the envelope class) reads `EVIDENCE_SUPPLIED_METADATA_MALFORMED`. No I2 test
was added and I2 is not reported closed.

File disarms (each `-B`, distinct mtime, restored by hand, sha256 re-measured equal to
`b85c9469...5707` before the next):

- R-W2a, `_plain` returns `value`: `[dict-subclass-envelope]` failed with
  `RuntimeError: a hostile seam value was asked for something` (`1 failed`).
- R-W2b, `_carried_item` returns `repr(item)`: `[raising-repr]` failed on the carried-tuple assertion
  (`assert ('<hayes_verify.demo2_evidence_acquisition._Unrepresentable object at 0x...>',) ==
  ('<_RaisingRepr>',)`), and
  `test_the_orchestrator_never_calls_a_method_of_a_raw_seam_answer` failed with
  `Left contains one more item: 'line 423: repr called by name'` (each `1 failed`).
- R-W2c, `_call_seam` mapping test `issubclass(type(result), dict)` -> `isinstance(result, dict)`:
  `[raising-class-answer]` failed with
  `RuntimeError: a hostile seam value was asked for its class` (`1 failed`).
- R-W2d, `_type_name_of` returns `type(value).__name__`: `[hostile-metaclass-answer]` failed with
  `RuntimeError: a hostile metaclass was asked for its name` (`1 failed`).
- R-W2e, `_PLAIN_DEPTH_LIMIT` -> `10**9`: `[deep-nesting]` failed with
  `RecursionError: maximum recursion depth exceeded` (`1 failed`).
- R-K2 (kill-regression check of 35-06 R2), orchestrator `_value_is_structural` returns `True`:
  `test_a_declared_item_that_is_not_structural_is_source_unavailable` still failed on
  `assert 'ACQUISITION_INCOMPLETE' == 'SOURCE_UNAVAILABLE'` (`1 failed`).

After the series `git diff --quiet -- src; echo EXIT=$?` printed `EXIT=1` (the GREEN edit is
uncommitted) and the module sha256 equalled the post-GREEN backup. `grep -cE
"(^|[^._a-zA-Z])(repr|str)\(" src/hayes_verify/demo2_evidence_acquisition.py` printed `0`; the
import lines of the module are those of `d945bebbca`.

## 35-09 Task 1

CR35R2-W3 (D35-05), the state/self reach scan, under R35-G4. N0 = 265. Baseline: seam file alone
`100 passed in 0.32s`.

Test-first REDs (the scan function stubbed in the test file to return `([], {"state": 0, "self":
0}, [])`; not an ImportError; each `-B`, by node id):

- `tests/test_demo2_supplied_artifact_seam.py::test_the_reach_scan_fires_on_each_indirect_form[str-of-state]`:
  `AssertionError: str-of-state` / `assert [] != []` (`1 failed in 0.14s`).
- `...::test_the_artifact_bytes_are_unreachable_through_state_or_self`:
  `AssertionError: {'self': 0, 'state': 0}` / `assert 0 >= 14` (`1 failed in 0.14s`).

Observation, CR35R2-W3 reproduced (`$SP/w3_observation.py`; printed seam module file
`C:\temp\standars\hayes-verify\src\hayes_verify\demo2_supplied_artifact_seam.py`, T-1-28 holds). For
each of the review's six forms the 35-07 `_artifact_byte_use_problems` reads `[]` and the new reach
scan reports problems:

- values-iteration: 35-07 scan `[]`; reach scan 1 problem
- vars-of-self: 35-07 scan `[]`; reach scan 2 problems
- self-dunder-dict: 35-07 scan `[]`; reach scan 2 problems
- computed-subscript-key: 35-07 scan `[]`; reach scan 1 problem
- f-string-get-key: 35-07 scan `[]`; reach scan 1 problem
- str-of-state: 35-07 scan `[]`; reach scan 1 problem

GREEN: seam file alone `120 passed in 0.47s` (and `120 passed in 0.44s` after the docstring edit);
nine `tests/test_demo2_*.py` files `432 passed in 10.08s`. The seam module changed only inside its
module docstring (the D35-05 paragraph names three enforcing tests and adds the constant-key
sentence); `grep -c "test_the_artifact_bytes_are_unreachable_through_state_or_self"` on it prints `1`.

Disarm legs (each `-B`, a distinct backdated mtime, restored by hand from a `$SP` backup; test file
sha256 before and after `e51bc79fb2992051c81956afaec03b6c2473ce83a43819e7f139a420797700da`, equal
every time):

- R-W3a, `_state_use_is_allowed` body `return True`: `[str-of-state]` failed on
  `AssertionError: str-of-state` / `assert [] != []` (`1 failed`).
- R-W3b, `_self_use_is_allowed` body `return True`: `[self-alias]` failed on `assert [] != []`
  (`1 failed`).
- R-W3c, `_is_dunder_attribute` body `return False`: `[function-globals]` failed on `assert [] != []`
  (`1 failed`).
- R-W3d, `_is_forbidden_reach_call` body `return False`: `[locals-call]` and `[globals-call]` each
  failed on `assert [] != []` (`1 failed` each).
- R-W3e, `_chain_predicate_parameter_problems` body `return []`:
  `test_the_reach_scan_fires_on_a_chain_predicate_with_another_parameter` failed on its own
  assertion `assert any("_planted_predicate" in problem ...)` with `AssertionError: []`
  (`1 failed`; the plan's wording named a `!= []` assertion, this test asserts the problem names the
  predicate, which is the stronger form of the same check).

The real source reads: problems `[]`, `counts["state"] >= 14`, `counts["self"] >= 29`, registered
names equal to `seam._SEAM_CHECKS`.

## 35-09 Task 2

CR35R2-W4 (D35-08, SC2), the sweep outside a `.json` file, under R35-G4. Baseline: sweep file alone
`34 passed` (pre-registered; consistent with the 49 collected below less the 15 new cases).

Test-first REDs (the four constants and the 15 new cases added, helpers unchanged; each `-B`, by
node id; the full file read `14 failed, 35 passed in 0.96s`, the fifteenth new case being the clean
non-JSON tree, which already passes):

- `tests/test_demo2_fixture_sweep.py::test_the_fixture_sweep_fires_on_a_json_shaped_issuer_outside_a_json_file[jsonl]`:
  `assert [] == ['demo2/servi...ssuer is EMS']`, `Right contains one more item:
  'demo2/service/supplied.jsonl: issuer is EMS'` (`1 failed in 0.17s`).
- `...[uppercase-json-suffix]` of the same test: `assert [] == [...]`, `Right contains one more
  item: 'demo2/service/SUPPLIED.JSON: issuer is EMS'` (`1 failed in 0.14s`).
- `...::test_the_fixture_sweep_recognises_an_ems_class_declared_outside_a_json_file[yaml]`:
  `assert [] == ['other/x.yam...s the marker']`, `Right contains one more item:
  'other/x.yaml: EMS-class fixture lacks the marker'` (`1 failed in 0.12s`).
- `...::test_the_fixture_sweep_fires_on_a_record_like_key_outside_a_json_file[yaml]`:
  `assert [] == ['demo2/servi...key findings']`, `Right contains one more item:
  'demo2/service/x.yaml: EMS-record-like key findings'` (`1 failed in 0.13s`).

GREEN after the helper edits: sweep file alone `49 passed in 0.50s`; nine `tests/test_demo2_*.py`
files `447 passed in 11.42s` (background run). `git diff -U0 d945bebbca -- tests/test_demo2_fixture_sweep.py
| grep -c '^-[^-]'` printed `7` (the cap). The removed lines are: the `def _is_ems_class_fixture`
line and its `return` line; in `fixture_sweep_problems` the `.json` suffix line, the issuer
condition line and the `_is_ems_class_fixture(...)` call line; in `fixture_sweep_census` the suffix
line and the `_is_ems_class_fixture(...)` call line. Hunk headers: git names the preceding function for
a hunk that removes the `def` line itself, so the hunk at old line 104 is headed `_parsed`
although its one removed line is the `def _is_ems_class_fixture` line.

Disarm legs (each `-B`, a distinct backdated mtime, restored by hand from a `$SP` backup; sweep test
file sha256 before and after `7c05608207abea741ae7f8488768d3e4b1416415927fbadfa783618cb39aba68`,
equal every time; `test_no_fixture_carries_an_ems_issued_record` passed during every leg,
`1 passed`):

- R-W4a, both suffix tests back to `path.suffix == ".json"`: the plan's predicted node,
  `...issuer_outside_a_json_file[uppercase-json-suffix]`, PASSED (`1 passed in 0.22s`): with the suffix
  disarmed the file is read as text and `_ISSUER_TEXT_ANY_FORM` reports the same message, so the
  issuer case is covered twice over. The disarm is killed by
  `...::test_the_fixture_sweep_recognises_an_ems_class_declared_outside_a_json_file[uppercase-json-suffix]`
  on its census assertion: `{'json_files': 0} != {'json_files': 1}` (`1 failed in 0.15s`). No test
  or figure was changed; the divergence from the plan's prediction is recorded here and in the
  SUMMARY.
- R-W4b, the issuer condition back to `_ISSUER_TEXT` alone: `...issuer_outside_a_json_file[jsonl]`
  failed with `Right contains one more item: 'demo2/service/supplied.jsonl: issuer is EMS'`
  (`1 failed`).
- R-W4c, the text clause removed from `_is_ems_class_fixture`: `...declared_outside_a_json_file[yaml]`
  failed with `Right contains one more item: 'other/x.yaml: EMS-class fixture lacks the marker'`
  (`1 failed`).
- R-W4d, the record-like key loop removed: `...record_like_key_outside_a_json_file[yaml]` failed with
  `Right contains one more item: 'demo2/service/x.yaml: EMS-record-like key findings'`
  (`1 failed`).

## 35-09 Task 3 — phase gate after round-2 closure

No source edit. Each run was one at a time, with `ps -W | grep -i venv | grep -ic "pytho[n]"` printing
`0` before it, output to a file in `$SP`, judged from pytest's own final summary line.

- (a) the nine `tests/test_demo2_*.py` files: `447 passed in 11.18s` (equals the pre-registered 447).
- (b) every `tests/test_demo3_*.py` file: `100 passed in 444.77s (0:07:24)` (equals 100).
- (c) `tests/test_demo1a_profile_boundaries.py`, `tests/test_suite_shard_partition.py`,
  `tests/test_lint_line_length_regression.py`, `tests/test_aa4_suite_credential_sweep.py`,
  `tests/test_demo1a_evidence_acquisition.py`, `tests/test_demo1a_reconciliation.py`:
  `1 failed, 249 passed in 472.46s (0:07:52)`; the one failed id is exactly
  `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` (the
  pre-registered id).
- (d) `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo0_*.py`:
  `2 failed, 1117 passed in 3798.59s (1:03:18)` (1119 tests); the failed ids are exactly S13's two:
  `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
  and
  `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`.

Commands:

- S5 `git diff --quiet c5d7a56df4 HEAD -- ...; echo EXIT=$?` printed `EXIT=0`.
- `git diff --quiet d945bebbca HEAD -- tests/demo2_schema_builder.py docs/demo3/ACQUISITION_OUTPUT.schema.json; echo EXIT=$?`
  printed `EXIT=0`.
- `sha256sum docs/demo3/ACQUISITION_OUTPUT.schema.json`:
  `fbd90ebeee8136c457bd3c3ee6a9dc47d2ac60a0037af530a347301a5714babc` (the registered value).
- `git ls-files src/hayes_verify | grep -c "demo2_"` printed `2`.
- `git diff d945bebbca HEAD --numstat -- 'tests/test_demo2_*.py'` (added, removed): acquisition_output
  `9 0`, chain_load_bearing `87 0`, evidence_acquisition `269 0`, fixture_sweep `144 7`,
  supplied_artifact_seam `214 0`. Removed lines are 0 in every file but the sweep, 7 there (the cap).
- The seam module diff against `d945bebbca` is one hunk, `@@ -17,3 +17,6 @@`, inside the module
  docstring.
- Line-length gate after Task 1 and after Task 2: `8 passed` each time.

## R35-G5 correction (orchestrator, 2026-10-06)

R-W4a (35-09 Task 2) is killed by
`tests/test_demo2_fixture_sweep.py::test_the_fixture_sweep_recognises_an_ems_class_declared_outside_a_json_file[uppercase-json-suffix]`
(census `{'json_files': 0} != {'json_files': 1}`), not by the registered
`...::test_the_fixture_sweep_fires_on_a_json_shaped_issuer_outside_a_json_file[uppercase-json-suffix]`,
which still passes under the disarm through the text-path issuer rule. Recorded as measured under
developer ruling R35-G5 (`35-GAP-RULINGS.md`). No test or figure was changed.

## 35-10 Task 1

CR35R3-W1 (D35-10, R35-G2, R35-G4, R35-G6). Base B10 `b36682b273`. Interpreter
`./.venv/Scripts/python.exe -B`, one process at a time (`ps -W | grep -i venv | grep -ic "pytho[n]"`
printed `0` before each run). N0 = 265. Before any edit: nine files `447 passed in 20.87s`; the nine
sha256 values equal the B10 registered values.

Test-first REDs (tests appended, the module still the committed one, sha256 `b85c9469...f5707`),
each failing at its registered node for its registered reason:

- `tests/test_demo2_evidence_acquisition.py::test_a_shared_or_cyclic_seam_answer_is_copied_in_bounded_work[shared-dag-ignored-key]`:
  `1 failed`; `src\hayes_verify\demo2_evidence_acquisition.py:364: in _call_seam`;
  `E  test_demo2_evidence_acquisition._CopyWorkExceeded: 5001` (propagates out of
  `acquire_six_class_evidence`).
- `...[cyclic-list-twice]`: `1 failed`; same frame `_call_seam` at `:364`;
  `E  test_demo2_evidence_acquisition._CopyWorkExceeded: 5001`.
- `tests/test_demo2_evidence_acquisition.py::test_a_failure_inside_the_boundary_copy_never_makes_the_acquisition_raise[memory-error-service]`:
  `1 failed`; frame `_call_seam` at `:364`; `E  MemoryError: the boundary copy failed`.

Pre-registered non-REDs at B10 (both `1 passed`):
`...test_a_shared_or_cyclic_seam_answer_is_copied_in_bounded_work[cyclic-envelope]` and
`...test_a_plain_seam_answer_is_copied_unchanged[real-seam-envelope]`.

GREEN (module rewritten per decision 1; sha256
`3bef8ad1af621aecdf1344e51bc7201f044f878149db78d0d61f69ca4b8ba4c7`):

- evidence file alone: `151 passed in 0.59s`.
- output file alone: `36 passed in 5.00s`.
- seam, evidence, chain: `313 passed in 0.98s`.
- nine files: `475 passed in 11.81s`.

Count observation (`$SP/w1_counts.py`, `_plain` calls of the whole acquisition, equal to the
pre-registered figures): baseline 164; `shared-dag-ignored-key` 286; `shared-dag-declared-item` 286;
`shared-dag-records` 278; `shared-dict-dag` 286; `cyclic-list-twice` 291; `cyclic-envelope` 921;
`shared-dag-target` 286; `shared-dag-profile` 286.

File disarms (module backed up to `$SP`; each restored by hand with Edit; sha256 after every restore
equal to the post-GREEN `3bef8ad1...a4c7`; each disarmed file given a distinct mtime):

- R10-W1a (`if identity in copied:` -> `if False:`):
  `...test_a_shared_or_cyclic_seam_answer_is_copied_in_bounded_work[shared-dag-ignored-key]`:
  `E  assert 5004 <= 5000`, `1 failed`; `...[cyclic-list-twice]`: `E  assert 5004 <= 5000`,
  `1 failed`.
- R10-W1b (the `try`/`except` removed, leaving `return _plain(result, 0, {}), None`):
  `...test_a_failure_inside_the_boundary_copy_never_makes_the_acquisition_raise[memory-error-service]`:
  `E  MemoryError: the boundary copy failed`, `1 failed`.
- R-K3 (`_PLAIN_DEPTH_LIMIT` -> `10**9`; kill-regression check of 35-08 R-W2e under the new code):
  `...test_a_hostile_declared_item_never_makes_the_acquisition_raise[deep-nesting]`:
  `E  AssertionError: assert () == ('<list>',)`, `1 failed`. The `RecursionError` is now caught by the
  guard, so the kill node reads the `unreadable_items` assertion, by design (35-08 R-W2e read the
  `RecursionError`).

## 35-10 Task 2 halt and R35-G7 (orchestrator, 2026-10-06)

The 35-10 executor halted Task 2 before any repository edit. Measured with the registered
`([], 0)` stub, `...::test_the_dispatch_scan_fires_on_each_helper_reach_form[tuple-index-dispatch]`
failed on its precondition `assert ([], 0) == ([], 1)` and not on `!= []`.
`...::test_the_shared_state_reaches_only_the_registered_predicates` failed on `assert 0 == 1`,
as registered. The test file was restored to its B10 sha256
`e51bc79fb2992051c81956afaec03b6c2473ce83a43819e7f139a420797700da`.

Corrected registration, developer ruling R35-G7 (`35-GAP-RULINGS.md`):
- The `[tuple-index-dispatch]` test-first RED uses a `([], 1)` stub and fails on `!= []`.
- The count-node RED uses a `([], 0)` stub and fails on `0 == 1`.

## 35-10 Task 2

CR35R3-W2 (D35-05, R35-G6, R35-G7). Resumed after R35-G7; N0 = 265. Seam file alone before the edit:
`120 passed`. The draft helpers and rules R6-R8 were written first; only `_dispatch_reach_problems`
was a stub, per R35-G7's two stubs.

Test-first REDs (each a stub in the test file, never an ImportError):

- Stub `([], 1)`:
  `tests/test_demo2_supplied_artifact_seam.py::test_the_dispatch_scan_fires_on_each_helper_reach_form[tuple-index-dispatch]`:
  `E  AssertionError: tuple-index-dispatch`, `E  assert [] != []`, `1 failed`.
- Stub `([], 0)`:
  `...::test_the_shared_state_reaches_only_the_registered_predicates`:
  `>  assert dispatches == 1`, `E  assert 0 == 1`, `1 failed`.

Then the real body of `_dispatch_reach_problems`. GREEN:

- seam file alone: `135 passed in 1.05s`.
- nine files: `490 passed in 14.67s`.

Observation (`$SP/w2_observation.py`, the review's four forms; planted sources only in memory):

- `globals-namespace-dispatch`, `tuple-index-dispatch`, `module-table-dispatch`,
  `computed-key-helper`: `_artifact_byte_use_problems` `[]`, `_state_and_self_reach_problems(...)[0]`
  `[]`, the `test_the_seam_never_parses_artifact_content` attribute intersection `set()`, and
  `_dispatch_reach_problems(...)[0]` non-empty for all four. CR35R3-W2 reproduced and closed.
- Rule matrix measured in scratch before the resume (equal to the planner's): R6 alone on
  `tuple-index-dispatch`, `module-table-dispatch`, `computed-key-helper`,
  `dispatch-over-another-table`; R6 and R7 on `globals-namespace-dispatch`,
  `constant-key-at-the-dispatch`, `dispatch-outside-the-seam-call`; R7 alone on
  `rebound-loop-variable`, `second-globals-binding`, `seam-checks-rebound-in-a-function`; R8 alone on
  `decorated-predicate`, `rebound-predicate-name`. The real source reads `([], 1)`.

File disarms (test file backed up to `$SP`, distinct mtime, hand-restored with Edit; sha256 after each
restore equal to the post-GREEN
`fe8e1d2f541d2f4a7e983d0aa05ef8b9d994ffe40725d13d80f828b83abf9416`). During each, the node
`...::test_the_shared_state_reaches_only_the_registered_predicates` passed (`1 passed`).

- R10-W2a (`_state_argument_is_the_chain_dispatch` returns `True`):
  `...[tuple-index-dispatch]`: `E  AssertionError: tuple-index-dispatch`, `E  assert [] != []`.
- R10-W2b (`_dispatch_binding_problems` returns `[]`): `...[rebound-loop-variable]`:
  `E  AssertionError: rebound-loop-variable`, `E  assert [] != []`.
- R10-W2c (`_registered_predicate_binding_problems` returns `[]`): `...[decorated-predicate]`:
  `E  AssertionError: decorated-predicate`, `E  assert [] != []`.

## 35-10 — T-35-104 citation correction

35-09 T-35-104 (JSON-shaped or YAML block-form EMS issuer outside a `.json` file) cited disarm R-W4a.
R-W4a fails no T-35-104 node: the `[uppercase-json-suffix]` issuer case passes under it through the
text-path issuer rule (R35-G5; CR35R3-I4). T-35-104's enforcing checks are
`tests/test_demo2_fixture_sweep.py::test_the_fixture_sweep_fires_on_a_json_shaped_issuer_outside_a_json_file`
(6 cases) with disarm R-W4b. R-W4a stays cited under T-35-103 only, where
`...::test_the_fixture_sweep_recognises_an_ems_class_declared_outside_a_json_file[uppercase-json-suffix]`
kills it. The issuer case itself is unchanged (CR35R3-I4 is recorded debt under R35-G6).

## 35-11 Task 1

Base B10 `b36682b273`; sweep file sha256 before `7c05608207abea741ae7f8488768d3e4b1416415927fbadfa783618cb39aba68`
(pre-registered, equal); precondition `EXIT=0`; N0 265; sweep file alone `49 passed` before edits.

Test-first REDs (`-B`, node ids, constants and tests appended before any helper change):
- `test_the_fixture_sweep_fires_on_a_list_valued_ems_issuer[json-list]`: `assert [] == ['demo2/servi...ssuer is EMS']`, "Right contains one more item: 'demo2/service/a.json: issuer is EMS'".
- `...fires_on_a_list_valued_ems_issuer[yaml-flow]`: `assert [] == ['demo2/servi...ssuer is EMS']`, "'demo2/service/a.yaml: issuer is EMS'".
- `test_the_fixture_sweep_recognises_a_list_valued_ems_class_declaration[json-list]`: `assert [] == ['other/a.jso...s the marker']`, "'other/a.json: EMS-class fixture lacks the marker'".
- `...recognises_a_list_valued_ems_class_declaration[yaml-flow]`: `assert [] == ['other/a.yam...s the marker']`, "'other/a.yaml: EMS-class fixture lacks the marker'".
- Same run: `...recognises_a_list_valued_ems_class_declaration[yaml-block]` PASSED (pre-registered). Summary line `4 failed, 1 passed in 0.37s`.

GREEN: sweep file alone `64 passed in 0.66s`; nine files `505 passed in 11.17s`.
Sha256 of the edited file `4ebe5816912877aa83a0197cf1861dbb90f2e7eb3df3f1914c950a1d9ae8baf8` (backup equal).

Disarm REDs (backup, distinct mtime, `-B`, node id; real-tree node run during each):
- R11-W3a `_VALUE_LEAD` back to its B10 single line (mutated sha `40899560c809ae5187b277a62249492b6c279fc56b170a0bc37154c95ff19dc4`): `...fires_on_a_list_valued_ems_issuer[yaml-flow]` `1 failed` (`[] == [...issuer is EMS]`); `test_no_fixture_carries_an_ems_issued_record` `1 passed`; restored sha equal `4ebe5816...baf8`.
- R11-W3b `_walk_json` line back to B10 (mutated sha `a4fef20435a17f0d2bad1907c5a46b3f115713d7a4e9c9dbb3c4e9c2cca405e6`): `...fires_on_a_list_valued_ems_issuer[json-list]` `1 failed`; real-tree node `1 passed`; restored sha equal.
- R11-W3c `_declares_ems_class` line back to B10 (mutated sha `2af673ae134799c92d03f9c5187c8637bf107c7c2a515df34f9624691ec6e8f5`): `...recognises_a_list_valued_ems_class_declaration[json-list]` `1 failed` (`[] == [...lacks the marker]`); real-tree node `1 passed`; restored sha equal.

`git diff -U0 b36682b273 -- tests/test_demo2_fixture_sweep.py | grep '^-[^-]'` prints exactly:
```
-_VALUE_LEAD: Final[str] = r"[\"']?\s*[:=]\s*(?:[>|][-+]?\s*|-\s+)?[\"']?"
-            if declared and str(value).strip().upper() == EMS_CLASS:
-            if str(key).lower() == "issuer" and str(value).strip().upper() == EMS_ISSUER:
```
`grep -c "_names_the_value(value, EMS_"` prints `2`. Ruff check clean; lines over 100 columns: 0.
(`ruff format --check` flags a pre-existing B10 wrap at the `notes.txt` param, not touched here.)

## 35-11 Task 2 — phase gate after round-3 closure

No source edits. Process check printed `0` before each run; each run `-B`, `-p tests.aa4_suite_netblock`.

- (a) the nine `tests/test_demo2_*.py` files: `505 passed in 10.08s` (pre-registered 505).
- (b) the eight `tests/test_demo3_*.py` files: `100 passed in 439.67s (0:07:19)` (pre-registered 100).
- (c) the six governance files: `1 failed, 249 passed in 445.50s (0:07:25)`; failed id exactly
  `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` (pre-registered).
- (d) `tests/test_demo0_*.py` with `-rA`: `2 failed, 1117 passed in 4189.28s (1:09:49)` (1119 tests); failed ids, by node id:
  `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` and
  `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`,
  exactly S13's two; 1117 `PASSED` lines.

Command outputs:
- S5 `git diff --quiet c5d7a56df4 HEAD -- <S5 path list>; echo EXIT=$?` printed `EXIT=0`.
- `git diff --quiet b36682b273 HEAD -- tests/demo2_schema_builder.py docs/demo3/ACQUISITION_OUTPUT.schema.json; echo EXIT=$?` printed `EXIT=0`.
- `sha256sum docs/demo3/ACQUISITION_OUTPUT.schema.json`: `fbd90ebeee8136c457bd3c3ee6a9dc47d2ac60a0037af530a347301a5714babc` (pre-registered).
- `git ls-files src/hayes_verify | grep -c "demo2_"`: `2`.
- `git diff b36682b273 HEAD --numstat -- tests/test_demo2_*.py`:
  output 9/0, evidence 269/0, sweep 114/3, seam 338/0 (no other file appears).
- `git diff -U0 b36682b273 HEAD -- tests/test_demo2_fixture_sweep.py | grep '^-[^-]'` prints exactly the three authorised B10 lines.
- Seam module hunk: `@@ -20,3 +20,5 @@` (inside lines 1-39). Evidence module hunks (old side): 79, 330, 334, 343, 345, 355, 364 (inside 1-99 or 330-364).
- Final process check `0`; porcelain count 265 = N0.

## 35-12 Task 1

Base B12 `a20802c832`. Interpreter `./.venv/Scripts/python.exe`, import path checked under this
repository; process check `0` before each run; every run `-B`, `-p tests.aa4_suite_netblock`.
N0 = 265. Before any edit the nine demo2 files read `505 passed in 22.60s`, and the sha256 values of
the five edited files and the unchanged files equalled the B12 figures of 35-12 § Pre-registered.

Test-first RED (the tests were appended first; the module was the committed B12 module, sha256
`3bef8ad1af621aecdf1344e51bc7201f044f878149db78d0d61f69ca4b8ba4c7`). The six node ids, one command:
`6 failed in 0.42s`.
- `test_a_shared_container_keeps_its_status_whatever_its_first_depth[annex-first-self-holding-envelope]`:
  `>       assert _statuses(result) == dict.fromkeys(CLASSES, "ACQUIRED")`, differing item
  `{'EMS_SERVICE_EVIDENCE': 'EVIDENCE_RECORD_NOT_FIXTURE_MARKED'} != {'EMS_SERVICE_EVIDENCE': 'ACQUIRED'}`
- `...[records-aliased-62-deep-under-an-earlier-key]`: the same line, service
  `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`
- `...[disclosure-aliased-62-deep-under-an-earlier-key]`: the same line, service
  `EVIDENCE_SUPPLIED_METADATA_MALFORMED`
  (the count and run-state assertions before it passed in each)
- `test_the_boundary_copy_is_independent_of_key_order[annex-first-self-holding-envelope]` and its two
  siblings: each `>       assert forward == backward` with
  `AssertionError: assert {'classes': {...CEPTED'}, ...} == {'classes': {...CEPTED'}, ...}`
- Pre-registered non-RED at B12: `tests/test_demo2_acquisition_output.py::test_a_key_order_case_yields_a_contract_valid_output`
  `1 passed in 0.32s` (a guard).

Source edited (memo key, annotation, two docstring passages). GREEN: evidence and output files
`194 passed in 5.25s`; nine files `512 passed in 11.03s`. Ruff check clean on the three files.

Count observation (`$SP/p12_counts.py`, `-B`, `_plain` calls through the counting wrapper), equal to
35-12 § Pre-registered: baseline 164; shared-dag-ignored-key 286, shared-dag-declared-item 286,
shared-dag-records 278, shared-dict-dag 286, cyclic-list-twice 291, cyclic-envelope 1907,
shared-dag-target 286, shared-dag-profile 286; key order forward / reversed: annex-first 1907 / 1907,
records 228 / 228, disclosure 233 / 233.

Post-GREEN module sha256 `bfa0f849226ba25522020f8e387da667d281c16ee47abaca65b930ec75b2314f`.

Disarm REDs (backup in `$SP`, distinct mtime, `-B`, node id; restored by copying the backup back):
- R12-W1a `memo_key = (id(value), depth)` -> `memo_key = id(value)` (mutated sha
  `16731d10dd94bef56e52d8cfbe631cc56249cacd18095ff27b4d4433a3bec772`):
  `test_a_shared_container_keeps_its_status_whatever_its_first_depth[annex-first-self-holding-envelope]`
  failed at `assert _statuses(result) == dict.fromkeys(CLASSES, "ACQUIRED")` (service
  `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`), and
  `test_the_boundary_copy_is_independent_of_key_order[annex-first-self-holding-envelope]` failed at
  `assert forward == backward`; `2 failed in 0.34s`. Restored sha256 equal to the post-GREEN backup.
- R12-K1 `if memo_key in copied:` -> `if False:` (mutated sha
  `ceeca9c846a1705e0e8545debaf4b7fb245e13fce98135228551043aafe23310`):
  `test_a_shared_or_cyclic_seam_answer_is_copied_in_bounded_work[shared-dag-ignored-key]` failed at
  `assert 61 <= count <= _COPY_CALL_CEILING` with `assert 5004 <= 5000`; `1 failed in 0.28s`. Restored
  sha256 equal to the post-GREEN backup (`bfa0f849...2314f`).

## 35-12 Task 2

Seam module B12 sha256 `7f7c1dfa4ba4c7b0f98ea8869de4aed74d4a409e406fbb28098cec123459abba`, seam test
file B12 sha256 `fe8e1d2f541d2f4a7e983d0aa05ef8b9d994ffe40725d13d80f828b83abf9416` (both equal the
pre-registered values); the seam file alone read `135 passed` before the task. Process check `0`
before each run; every run `-B`, `-p tests.aa4_suite_netblock`.

Step 1, runtime test first (the stored bytes are the defect; seam module unchanged B12). The four node
ids `tests/test_demo2_supplied_artifact_seam.py::test_the_seam_holds_no_bytes_after_construction_or_call[<class>]`
for `EMS_SERVICE_EVIDENCE`, `EMS_ORGANIZATIONAL_EVIDENCE`, `EMS_APPLICATION_EVIDENCE` and
`EMS_EMS_EVIDENCE`: `4 failed in 0.22s`, each
`>       assert [key for key, value in seen[0].items() if _holds_bytes(value)] == []` with
`AssertionError: assert ['artifact_bytes'] == []`.

Step 2, the seam edit (the eight replacements of design decision 5, applied by `$SP/p12_apply_seam.py`
from the planner's `p12s_common.py`, each asserting an exactly-once match) and the one authorised
line `    assert allowed >= 6, allowed` -> `    assert allowed == 2, allowed`. Seam file alone
`139 passed in 0.75s` (135 + 4); no other existing test went red.

Step 3, static rules test-first. The two helpers carried `    return []  # 35-12 RED stub` as their first
statement and the two lines were inserted into `_scan_artifact_bytes`. Two nodes, one command,
`2 failed in 0.27s`:
- `test_the_artifact_byte_scan_fires_on_each_byte_route_form[registered-predicate-dict-rewrap]`: the
  precondition `_artifact_byte_use_problems(MODULE_SOURCE) == []` passed;
  `>       assert problems != [], form` with `assert [] != []`.
- `test_the_artifact_byte_scan_fires_on_each_byte_route_form[pf-1-attribute-target-alias]`: the same.
- Stub-state passes (`2 passed in 0.18s`):
  `test_no_dict_or_assignment_target_carries_the_artifact_bytes` and
  `test_the_artifact_byte_scan_passes_a_dict_and_an_attribute_without_the_bytes`.
The two stub lines were then deleted (`grep -c "RED stub"` prints `0`).

Ruff reported ISC004 for six planted-form tuples (unparenthesised implicit concatenation inside a
collection); each was wrapped in its own parentheses, a formatting-only change inside the new section.
Ruff check clean on both files.

GREEN: seam file alone `148 passed in 0.92s`; the four-file verify (seam, chain, recorded fixtures,
seam contracts) `240 passed in 6.27s`; nine files `525 passed in 11.82s`.
Post-GREEN sha256: seam module `2b7b31b35dca98814221834a981a7079a92d3cf3e8b10a5c5ef49b03f688ac37`,
seam test file `834847f02157fb3ab671ebfa0e4c01f8032113a799ba50afa2792029406166e8`.

Observation (i), `$SP/p12_status_compare.py` (B12 seam from `git show a20802c832:...`, sha256 checked,
vs the working seam, two in-memory modules): `inputs 73 x settings 8 = compared 584`,
`differences 0` (identical raise/no-raise outcomes included). Six-class acquisition over the recorded
fixtures equal before and after: all `ACQUIRED`, records equal; each class tampered with `+ b"x"`
reads `EVIDENCE_ARTIFACT_REFUSED` in both.

Observation (ii), `$SP/p12_byte_routes.py` (five named forms planted into the B12 and the new source):
- B12 source: the four static gates (`_dispatch_reach_problems(...)[0]`,
  `_state_and_self_reach_problems(...)[0]`, the parse-attribute intersection,
  `_artifact_byte_use_problems` with the committed rules only) read `([], [], [], [])` for all five
  forms; at run time `registered-predicate-dict-rewrap` and `...-alias-then-rewrap` read
  `b'%PDF-'->None`, `b'plain'->'X'`; `self-attribute-dict-rewrap`, `pf-1-attribute-target-alias`,
  `pf-2-subscript-target-rewrap` read `True` / `False`.
- New source: the two predicate forms raise `IndexError` on both artifacts, the three method forms
  raise `AttributeError` on both.
- New scan on the new source: `registered-predicate-dict-rewrap` line 426, `...-alias-then-rewrap`
  line 427 and `self-attribute-dict-rewrap` line 425 `a dict literal names the artifact key`;
  `pf-1-attribute-target-alias` `an assignment to a Attribute target carries the artifact bytes`
  (line 425); `pf-2-subscript-target-rewrap` `an assignment to a Subscript target carries the artifact
  bytes` (line 426); the other three gates read `[]`.
- `_scan_artifact_bytes(MODULE_SOURCE)` `([], 2)`; `_state_and_self_reach_problems(MODULE_SOURCE)[1]`
  `{'state': 14, 'self': 31}`; `_dispatch_reach_problems(MODULE_SOURCE)` `([], 1)`.

Disarm REDs (backup in `$SP`, distinct mtime, `-B`, node id; restored by copying the backup back,
sha256 equal each time). Seam module disarms against
`...::test_the_seam_holds_no_bytes_after_construction_or_call[EMS_SERVICE_EVIDENCE]`:
- R12-S1 `        self._artifact_bytes = artifact_bytes` after the fact line (mutated sha
  `8ae9d564f62f8118031f8188decb2fd5bde253519291af3d9786fbf8bc18b2fd`): failed at
  `>       assert [name for name, value in vars(instance).items() if _holds_bytes(value)] == []`,
  `assert ['_artifact_bytes'] == []`, `1 failed in 0.41s`. During it
  `...::test_no_dict_or_assignment_target_carries_the_artifact_bytes` failed at
  `assert _carrier_assignment_target_problems(tree, _tainted_names(tree)) == []` (line 355 problem),
  `1 failed in 0.15s`.
- R12-S2 `        self._kept = lambda: artifact_bytes` (mutated sha
  `a6a6cb5c042f0225abf3bcb0993de2d0341717fb16846ac9cce6cf3c0c009afe`): failed at
  `>       assert sys.getrefcount(artifact) == before`, `assert 4 == 3`, `1 failed in 0.16s`.
- R12-S3 state value `self._recomputed_digest.encode("ascii")` (mutated sha
  `fa3928a4781065ba3560af0ebee76e4ccdaa201403fdf22eb02f37c91fb319b2`): failed at the `seen[0]` state
  assertion, `assert ['recomputed_digest'] == []`, `1 failed in 0.15s`.
- After the series the seam module sha256 equals the post-GREEN `2b7b31b3...ac37`.
Test-file disarms (early `return []` as the first body statement):
- R12-W2a `_artifact_dict_handover_problems` (mutated sha
  `66424bebcdea9ebc0725c0e7ea66c94c8c28dbe3d5848f165962a994652528a1`):
  `...fires_on_each_byte_route_form[registered-predicate-dict-rewrap]` failed at
  `assert problems != [], form` (`assert [] != []`); the runtime node passed in the same run
  (`1 failed, 1 passed in 0.19s`).
- R12-W2b `_carrier_assignment_target_problems` (mutated sha
  `547ca8980441e62b0a9c88b9242a1ebb6034db1ca36841bd89d6a60cba81655f`):
  `...fires_on_each_byte_route_form[pf-1-attribute-target-alias]` failed at the same assertion; the
  runtime node passed (`1 failed, 1 passed in 0.19s`).
- After both, the seam test file sha256 equals the post-GREEN `834847f0...66e8`.

Audits: `git diff a20802c832 --numstat -- tests/test_demo2_supplied_artifact_seam.py` `187 1`; the one
removed line `-    assert allowed >= 6, allowed`; seam module `-U0` hunks (old side) at 17, 19, 22, 158, 171,
175, 177, 327, 348, 369, 387, 395 (inside 14-24, 156-177, 324-400); import lines unchanged;
`grep -c "self._artifact_bytes"` `0`, `grep -c '"artifact_bytes"'` `0`, `grep -c "hashlib.sha256("` `1`.

## 35-12 Task 3 — phase gate after round-4 closure

No source edits. Process check printed `0` before each run; each run `-B`, `-p tests.aa4_suite_netblock`.

- (a) the nine `tests/test_demo2_*.py` files: `525 passed in 10.69s` (pre-registered 525).
- (b) the eight `tests/test_demo3_*.py` files: `100 passed in 457.83s (0:07:37)` (pre-registered 100).
- (c) the six governance files: `1 failed, 249 passed in 377.17s (0:06:17)`; failed id exactly
  `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` (pre-registered).
- (d) `tests/test_demo0_*.py` with `-rA`: `2 failed, 1117 passed in 3849.56s (1:04:09)` (1119 tests);
  failed ids, by node id:
  `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` and
  `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`,
  exactly S13's two; 1117 `PASSED` lines.

Command outputs:
- S5 `git diff --quiet c5d7a56df4 HEAD -- <S5 path list>; echo EXIT=$?` printed `EXIT=0`.
- `git diff --quiet a20802c832 HEAD -- tests/demo2_schema_builder.py docs/demo3/ACQUISITION_OUTPUT.schema.json tests/demo2_fixture_corpus.py <the six unchanged test_demo2 files>; echo EXIT=$?` printed `EXIT=0`.
- `sha256sum docs/demo3/ACQUISITION_OUTPUT.schema.json`: `fbd90ebeee8136c457bd3c3ee6a9dc47d2ac60a0037af530a347301a5714babc` (pre-registered).
- `git ls-files src/hayes_verify | grep -c "demo2_"`: `2`.
- `git diff a20802c832 HEAD --numstat -- tests/test_demo2_*.py`: output 9/0, evidence 72/0, seam 187/1
  (no other file appears); the seam file's one removed line is `-    assert allowed >= 6, allowed`.
- Evidence module `-U0` hunks (old side): 79, 84, 335, 340, 343, 355, 368 (inside 76-88 or 335-369).
  Seam module hunks (old side): 17, 19, 22, 158, 171, 175, 177, 327, 348, 369, 387, 395 (inside 14-24,
  156-177 or 324-400).
- Final process check `0`; porcelain count 265 = N0.
