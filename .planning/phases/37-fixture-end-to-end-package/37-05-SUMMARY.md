---
phase: 37-fixture-end-to-end-package
plan: 05
subsystem: testing
tags: [demo3, fixture-run, sealing, output-confinement, end-to-end]
requires: ["37-04"]
provides: ["output_refusal", "seal_document", "run_fixture", "OUTPUT_REFUSAL_CODES", "RUN_REFUSAL_CODES", "OUTPUT_LEGS"]
affects: ["37-06", "37-07", "37-08"]
key-files:
  created:
    - tests/test_demo3_fixture_run_seal.py
    - tests/test_demo3_fixture_run_end_to_end.py
  modified:
    - src/hayes_verify/demo3_fixture_run.py
    - tests/test_demo3_fixture_run_entry.py
    - tests/suite_shards.json
    - .planning/phases/37-fixture-end-to-end-package/37-RED-OBSERVATIONS.md
requirements: [EVAL-04]
completed: 2026-10-09
---

# Phase 37 Plan 05: Sealing half of the fixture entry and the SC1 end-to-end test Summary

`run_fixture` now writes one canonical file per run (package or test-only artifact) into an
existing directory, refuses protected, linked and absent output locations with three named codes
before reading any fixture, and `test_the_entry_runs_all_21_controls_into_a_valid_package` passes.

## Commits

- b190bfb4f9 Task 1: `M src/hayes_verify/demo3_fixture_run.py`, `M tests/test_demo3_fixture_run_entry.py`,
  `A tests/test_demo3_fixture_run_seal.py`, `M tests/suite_shards.json` (+1, 0 removed),
  `M ...37-RED-OBSERVATIONS.md` (+179, 0 removed)
- 7d12b618e6 Task 2: `A tests/test_demo3_fixture_run_end_to_end.py`, `M tests/suite_shards.json`
  (+1, 0 removed), `M ...37-RED-OBSERVATIONS.md` (+106, 0 removed)

## Sealed documents (sha256 of file bytes, each written twice into different directories)

| Document | Bytes | sha256 (both runs) |
|---|---|---|
| clean / real authority, `FIXTURE_RUN_PACKAGE.json` | 33734 | 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 |
| clean / test-only seam, `FIXTURE_RUN_TEST_ONLY_ARTIFACT.json` | 29012 | a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf |

## Mismatch fixture, observed (not pre-registered)

Through the same entry under the stand-in records: 3 FAIL, 8 PASS, 5 HUMAN_REVIEW_REQUIRED, 5
UNSUPPORTED. FAIL: EMS-CTRL-009 `FIELD_VALUE_MISMATCH`, EMS-CTRL-013 `FIELD_VALUE_MISMATCH`,
EMS-CTRL-042 `ARTIFACT_NOT_OBSERVED`, each with a non-null `mismatch_detail`; this equals the set
the plan expected. Under real authority the mismatch package has no FAIL. Nothing was adjusted.

## Test runs (each run's own final summary line)

- `tests/test_demo3_fixture_run_seal.py`, first run: `2 failed, 14 passed in 111.68s` (two mistakes in
  the new test, repaired in the new file); then `16 passed in 103.23s (0:01:43)`.
- Six-file run (seal, entry, seam isolation, layer confinement, profile boundaries, shard
  partition): `1 failed, 108 passed in 315.43s (0:05:15)`; the one failure was the partition gate
  seeing the Task 2 file before its row existed. With that file moved out, the partition file alone:
  `11 passed in 1.26s`.
- `tests/test_lint_line_length_regression.py` after each commit: `8 passed in 3.56s`, `8 passed in 3.51s`.
- `tests/test_demo3_fixture_run_end_to_end.py` plus the partition file, `-rA -s`:
  `18 passed in 100.38s (0:01:40)`; the SC1 test is on a `PASSED` line.
- `tests/test_demo3_fixture_run_schemas.py` and `tests/test_demo3_fixture_run_corpus.py` after the
  module commit: `26 passed in 102.80s (0:01:42)`.
- Hygiene helper over the module and the three entry test files: `[]`.
- The full `tests/test_demo0_*.py` pass and the three-shard run were not started (orchestrator's).

## RED observations (all in 37-RED-OBSERVATIONS.md, verbatim)

Every RED below is a failing run of the named node id against the module with the named predicate
or line disarmed on disk (backup in `$SP`, restored by hand with Edit, sha256 equal to the green
module and `git diff --quiet` exit 0 after each). Several disarms of different lines were applied
together and each node was then run alone; the Task 2 runs ran the whole file (one run per group of
disjoint disarms). An in-test monkeypatch leg exists in addition for each refusal.

| Check | Node id | Failing run observed |
|---|---|---|
| OUTPUT_UNDER_PROTECTED_TREE | `test_each_output_check_is_load_bearing[OUTPUT_UNDER_PROTECTED_TREE]`, `test_out_dir_confinement_refusals` | yes |
| relative / `..` / case-variant resolution | `test_out_dir_confinement_refusals` (casefold removed; resolution removed) | yes, both |
| protected names narrowed | `test_out_dir_confinement_refusals`, `test_the_output_constants_equal_...` | yes |
| OUTPUT_ROOT_ABSENT | `test_each_output_check_is_load_bearing[OUTPUT_ROOT_ABSENT]` | yes |
| OUTPUT_ROOT_IS_A_LINK | `test_each_output_check_is_load_bearing[OUTPUT_ROOT_IS_A_LINK]` | yes |
| missing / wrong-typed output inputs | `test_output_refusal_returns_the_first_failing_code_or_none` (fail-open on a non-path root) | yes |
| public name independent of `run_fixture` | same node (public name used by `run_fixture`) | yes |
| output check before any fixture read | same node (build before check) | yes |
| schema validation before any write | `test_the_seal_schema_refusal_is_load_bearing`, `test_an_invalid_document_is_refused_before_any_write` | yes, both |
| already sealed (writer call counts 0, 1, 0) | `test_the_already_sealed_refusal_is_load_bearing` read (1, 1, 1) | yes |
| second write refused | `test_a_second_write_into_the_same_directory_is_refused` (no writer, no pre-check) | yes |
| file name confined | `test_the_seal_refuses_a_file_name_outside_the_root` | yes |
| no clock / run root, byte-identical replay | `test_package_carries_no_clock_or_run_root_field` (run root in bytes; `path` key in result) | yes, both |
| canonical bytes | `test_the_sealed_bytes_are_canonical` (CRLF) | yes |
| certified helper signatures | `test_the_certified_writer_helpers_keep_their_signatures` | NO on-disk failing run: the certified writer is not edited; the same assertions were run on decoy functions in a scratch script and read False for each wrong signature |
| bindings equal recomputed digests | `test_the_written_bindings_equal_recomputed_digests` | yes |
| three stage spies | SC1 test (second `collect_every_control` call) | yes |
| test-only artifact name | `test_the_same_entry_writes_the_test_only_artifact_...` | yes |
| real authority cites nothing | `test_real_authority_results_cite_nothing_in_process` | yes |
| cited id bound to digest | `test_cited_records_bind_ids_to_acquired_digests` (digests reversed) | yes |
| mismatch reaches FAIL | `test_the_mismatch_fixture_reaches_fail_end_to_end` (criteria dropped) | yes |
| no content / bundle / observation | `test_the_written_documents_hold_no_content_bundle_or_observation` (`slots` key) | yes |
| SC1 negative control, altered-digest control | scratch script: 21 controls 0 errors, 20 controls 14 errors; unaltered 0 problems, altered 1 | shown by script, as the plan asks |
| `test_every_refusal_code_has_exactly_one_load_bearing_leg` | its two negative controls (duplicate, missing) are inside the test | in-test controls only; no on-disk disarm of a table |
| `test_no_seal_test_call_changes_the_real_evidence_tree` | control over a stand-in tree reports a planted file | in-test control only |

## Deviations from Plan

- No ruff suppression was needed: the rule for underscore access (SLF001) is not enabled here, so no
  `noqa` was added; the two private writer names are used without one.
- The 37-04 assertion narrowing is exactly as the plan asks (a helper parameter `exempt`, applied to
  `seal_document`); before and after text are in the ledger. No other 37-04 assertion changed.
- `test_package_carries_no_clock_or_run_root_field` also scans the parsed keys for volatile-looking
  names and checks the result mapping has exactly four keys.
- The Task 2 test file existed on disk during the Task 1 six-file run, so the shard partition gate
  failed on it; it was moved to `$SP` by hand (sha256 recorded) while Task 1 was committed and moved
  back before Task 2. Porcelain read 266 after the Task 1 commit with the file absent, 267 with it back.
- Two mistakes in the new seal test were found by its first run and repaired in that file before
  commit (expected leg order; a file-name filter that matched the copied schema).
- Several disarms were applied at once and each node run alone, rather than one disarm per run.
- A foreground `sleep` command was attempted once and blocked by the tool; I did not retry it. Waiting
  used a bounded `tail -f | grep -m1` on the output file instead.
- A transient edit during the casefold/names RED (an Edit that dropped a trailing space) was undone;
  the sha256 check afterwards equalled the green module.

## Known Stubs

None.

## Threat Flags

None. The new write path goes only through the certified atomic writer into a caller-chosen, existing,
unlinked directory outside `evidence/` and `generated/`; no network, credential or live-run surface.

## Final readings

HEAD 7d12b618e6; porcelain 266 after the Task 2 commit (267 with this SUMMARY); E0 = 1, G0 = 3;
`EVIDENCE_UNCHANGED 28 a87635ac...78ba`; pinned-file `git diff --quiet` EXIT=0; conftest/`__init__`
count 0; frozen manifests and schemas equal their registered sha256 prefixes; no interpreter running.
`$SP` = C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-05.

## Self-Check: PASSED

Both commits, the module, the two new test files and the ledger exist on the branch; this SUMMARY is
uncommitted by design.
