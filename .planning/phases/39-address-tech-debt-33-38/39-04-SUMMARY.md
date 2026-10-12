---
phase: 39-address-tech-debt-33-38
plan: 04
requirements: [TD-02]
key-files:
  created: [tests/test_demo3_debt_reader_callers.py, tests/test_demo3_debt_security_rows.py]
  modified: [tests/suite_shards.json]
---

# Phase 39 Plan 04: Reader-caller digest binding (D39-07) and two 37-SECURITY rows (D39-08) Summary

Every direct caller of the certified reader's `read_blob_bytes` is placed in a BINDINGS or RECORDS_ONLY
table and checked with `ast`, a planted replace ref shows both the exposure and the digest refusal, and
the Phase 37 loopback flag and T-37-90 each gain an enforcing test.

## Commits

- fad1a2f649c1e5c7e756b3d23e30a76b3df9c3ca (Task 1): `M tests/suite_shards.json`, `A tests/test_demo3_debt_reader_callers.py`
- c376152b3e6e0555c8e7a2bc04ed691daf3ca883 (Task 2): `M tests/suite_shards.json`, `A tests/test_demo3_debt_security_rows.py`

## BINDINGS (hashing function / comparing function / pin)

| Reading function | Hashing | Comparing | Pin |
|---|---|---|---|
| fixture_package_launcher.py::_authority_bytes_bound | itself | itself | BOUND_AUTHORITY_BLOB |
| test_demo3_criteria_gate.py::test_design_record_digest_is_pinned | itself | itself | PINNED_DIGEST |
| test_demo3_fixture_run_launcher.py::_genuine_authority_bytes | test_the_bound_authority_blob_is_the_committed_basis | same | BOUND_AUTHORITY_BLOB |
| test_demo3_run_request.py::_head_blob_sha256 | _head_blob_sha256 | test_request_digests_equal_committed_files | digest |
| test_demo3_run_request_endpoints.py::_head_blob_sha256 | _head_blob_sha256 | test_the_transport_digest_is_bound | TRANSPORT_SHA256 |
| test_demo3_w1_request.py::_head_blob_sha256 | _head_blob_sha256 | test_request_digests_equal_committed_files | digest |
| test_demo3_w1_request.py::_head_blob_sha256 | _head_blob_sha256 | test_the_authority_register_is_byte_stable | REGISTER_SHA256 |
| test_demo3_debt_reader_callers.py::(the planted replace-ref test) | itself | itself | original_id |

Eleven sites in all (seven BINDINGS keys, four RECORDS_ONLY keys).

My reading, as the orchestrator directed: where a reading helper hashes and a same-file caller holds the
comparison, both functions are named in the entry (a triple). That differs from the plan's single
"hashing function holds a hash call and a comparison" wording in exactly three cases: the three
`_head_blob_sha256` helpers (run_request, endpoints, w1), whose hash is in the helper and whose
comparison is in the named test. The comparison check is structural: it shows a comparison and the pin
name occur in the comparing function, not that the comparison is of that digest with that pin. For
endpoints, the head digest is compared with `bound["sha256"]`, which the preceding line asserts equal to
`TRANSPORT_SHA256`; for run_request and w1, `digest` is the request record's cited digest.
No `HASH_CALLEES` addition was made (sha256, _sha, _git_blob_id, sha256_hex, file_sha256).

## RECORDS_ONLY (not claimed as bound; carried to plan 39-07 as a stated limit, T-39-80)

| Reading function | Hashing function | Reason |
|---|---|---|
| tests/demo3_criteria_builder.py::blob_bytes_at | build_from_commits | records checkpoint and packet digests; compares none with a pin |
| tests/demo3_ruling_builder.py::blob_bytes_at | build_from_commits | same |
| tests/demo3_run_request_ruling_builder.py::blob_bytes_at | build_from_commits | records four digests; compares none with a pin |
| tests/demo3_field_measurement.py::ems_documents_at_pin | build_committed_sources_measurement | records each source digest; compares none with a pin |

## Orchestrator decision on a plan defect (not a developer ruling)

Task 2's behavior text, "bound to a parameter default or keyword argument named host", could not see
the sixth host site, where the host is spelled inside a share-path literal. 39-RESEARCH.md Q7 measured
six sites. The floor stays 6 and `host_literals` was widened: (a) the plan's default and keyword forms,
and (b) the host segment of every string constant that begins with two backslashes (an extended
`\\?\UNC\` prefix yields the segment after it; a device prefix yields nothing); docstrings are not
counted. The plan's behavior wording was narrower than the registered figure.

Measured host sites, exactly six: seal 898 (localhost), 906 (localhost), 919 (localhost), 939
(127.0.0.1), 1036 (localhost); launcher 671 (localhost). A control for form (b) was added beside the
`default` and `keyword` controls (`test_a_planted_remote_host_is_refused[share_literal]`) and a
docstring control (`test_a_docstring_is_not_counted`).

## Other measurements

- `git rev-parse 0f6c249522~1` = 787de8ac71f0fd1f268cd2bb9b7f277784a1d092; `git rev-list HEAD | grep -cx` it = 1; the four sweep modules unchanged from it to HEAD (EXIT=0).
- Ten pre-registered call sites matched exactly; the new file is the eleventh. No `demo2_*`/`demo3_*` src module calls the reader.
- D39-07 no-replace branch: not achievable without a ruled edit to the certified reader
  (`ALLOWED_GIT_ENV_NAMES` has no replace name, `GIT_CONFIG_OVERRIDES` no replace setting);
  `test_no_caller_can_set_a_no_replace_environment` records the limit.
- Replace-ref premise held: the reader returned the replacement's bytes (no R9 stop).

## Verification

- `test_demo3_debt_reader_callers.py`: 8 passed (task run 1.05s after the good-plant fix).
- `test_demo3_debt_security_rows.py`: 7 passed (1.45s).
- Callers + security rows + `test_suite_shard_partition.py` together: 26 passed in 4.40s.
- Manifest numstat `1 0` per commit, no CR byte. ruff check clean on both files. No line over 100, no tab.
- Imports of the callers file: `__future__ ast hashlib hayes_verify pathlib pytest test_demo3_fixture_run_launcher typing`; of the security file: `__future__ ast demo3_run_request_ruling_builder hayes_verify pathlib pytest typing`.
- Line-length node after Task 1: 1 passed in 0.68s.

## Deviations

- The good-plant control initially failed (my planted table named the wrong hasher); corrected in the test before the commit.
- A first Bash call contained a stray bare interpreter token and was denied by the guard; nothing ran, and the task was resumed on the orchestrator's instruction.
- The widening above (orchestrator decision).
- The planned `test_a_caller_without_a_binding_is_reported` has four forms with the ids `read_without_a_hash`, `table_entry_names_a_missing_function`, `read_site_absent_from_both_tables`, `binding_without_a_comparison`; the plan's fourth form name is kept.
- `ruff format` was not applied.

## Self-Check: PASSED (both commits present, both files exist)
