# Phase 30 -- RED and GREEN observations

## 30-01 Task 1 -- RED

The 21 tests of `tests/test_demo1b_github_transport.py` were written together with
`src/hayes_verify/demo1b_github_transport.py` and `tests/demo1b_recorded_github.py` (the test
double), since the plan's own pre-registered interface fully specifies the module's public shape.
The first real run against that first-draft implementation was genuinely red -- two production
bugs in `src/hayes_verify/demo1b_github_transport.py` were caught by the test suite itself, not
hand-inspected away, before any commit:

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py`

Summary line (verbatim): `3 failed, 18 passed in 0.63s`

Failures observed (both Rule-1 bugs, fixed inline, re-verified before commit):
1. `test_the_request_carries_the_pinned_headers_and_the_injected_token` -- the test's own capturing
   opener looked up the `X-GitHub-Api-Version` request header via `request.get_header` using a
   case that does not match `urllib.request.Request.add_header`'s `str.capitalize()`-normalised
   storage key (`get_header` does no case-folding of its own, unlike `add_header`). Fixed by
   looking the header up under its exact stored form, `"X-github-api-version"`.
2. `test_an_http_error_is_converted_from_status_and_headers_only` and
   `test_the_recorded_headers_are_an_allowlist_never_the_request` -- `_filter_recorded_headers` in
   `src/hayes_verify/demo1b_github_transport.py` referenced a local `kept` dict that was never
   initialised (`NameError: name 'kept' is not defined`), a genuine bug in the transport module
   itself. Fixed by adding `kept: dict[str, str] = {}` before the loop that populates it.

## 30-01 Task 1 -- GREEN

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py`

Summary line (verbatim): `21 passed in 0.81s`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `23 passed in 2.72s`

Command: `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo1b_github_transport.py tests/demo1b_recorded_github.py tests/test_demo1b_github_transport.py tests/test_demo1a_profile_boundaries.py`

Output (verbatim): `All checks passed!`

## 30-05 Task 1 -- RED

The 13 tests of `tests/test_demo1b_retained_response_writer.py` were written together with
`src/hayes_verify/demo1b_retained_response_writer.py`, since the plan's own pre-registered design
fully specifies the module's public shape (the same 30-01 pattern). The first real run against
that first-draft implementation was fully green (`13 passed in 0.43s`) -- no organic bug was
caught. Per this plan's HARD ACCEPTANCE CONDITION, a module-absent `ImportError` is not acceptable
RED evidence, and a vacuously-green first run is not RED evidence either: each of the writer's
five refusal codes was therefore disarmed one at a time, its own named test run to confirm a real
failure, and then restored by hand with the Edit tool before the next disarm. Every restoration
was re-verified by the full 13-test GREEN run recorded below.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_writer.py`

Summary line (verbatim, first-draft, fully green): `13 passed in 0.43s`

1. `PATH_SEGMENT_MALFORMED` disarmed (`_segment_is_malformed` forced to `return False`).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_writer.py -k test_a_malformed_segment_is_refused_before_any_filesystem_call`
   Summary line (verbatim): `1 failed, 12 deselected in 0.21s` -- `Failed: DID NOT RAISE <class
   'hayes_verify.demo1b_retained_response_writer.RetainedWriteRefusedError'>`. Restored; re-verified GREEN.

2. `PATH_OUTSIDE_ROOT` disarmed (the parents-membership raise replaced with `if False:`).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_writer.py -k "test_a_path_outside_the_root_is_refused or test_the_confinement_uses_parents_membership_never_a_string_prefix"`
   Summary line (verbatim): `2 failed, 11 deselected in 0.24s` -- both `Failed: DID NOT RAISE
   <class 'hayes_verify.demo1b_retained_response_writer.RetainedWriteRefusedError'>`. Restored;
   re-verified GREEN.

3. `PATH_IS_LINK` disarmed (the root/component link checks removed, falling through to `return
   resolved_target`).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_writer.py -k test_a_linked_component_is_refused`
   Summary line (verbatim): `1 failed, 12 deselected in 0.32s` -- `Failed: DID NOT RAISE <class
   'hayes_verify.demo1b_retained_response_writer.RetainedWriteRefusedError'>`. Restored;
   re-verified GREEN.

4. `ARTIFACT_ALREADY_EXISTS` disarmed (`_write_new_file`'s `path.open("xb")` changed to
   `path.open("wb")`, so an existing artifact is silently overwritten instead of refused).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_writer.py -k "test_an_existing_artifact_is_never_overwritten or test_a_retention_failure_is_raised_never_silent"`
   Summary line (verbatim): `2 failed, 11 deselected in 0.41s` -- both `Failed: DID NOT RAISE
   <class 'hayes_verify.demo1b_retained_response_writer.RetainedWriteRefusedError'>`. Restored;
   re-verified GREEN.

5. `LIVE_PACKAGE_INVALID` disarmed (`write_live_package`'s `if problems:` raise replaced with `if
   False:`).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_writer.py -k test_write_live_package_refuses_an_invalid_package`
   Summary line (verbatim): `1 failed, 12 deselected in 0.26s` -- `Failed: DID NOT RAISE <class
   'hayes_verify.demo1b_retained_response_writer.RetainedWriteRefusedError'>`. Restored;
   re-verified GREEN.

## 30-05 Task 1 -- GREEN

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_writer.py`

Summary line (verbatim): `13 passed in 0.46s`

## 30-05 Task 2 -- RED

The 9 tests of `tests/test_demo1b_retained_response_replay_provider.py` were written together
with `src/hayes_verify/demo1b_retained_response_replay_provider.py`, since the plan's own
pre-registered design fully specifies the module's public shape.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_replay_provider.py`

Summary line (verbatim, first-draft): `1 failed, 8 passed in 0.49s`

Genuine organic bug caught by the suite itself (Rule 1, fixed inline, re-verified before
continuing): `test_every_declared_capability_control_names_a_gate_that_exists` failed with
`AssertionError: unconsumed_artifact_ids -- assert False -- where False = hasattr(replay_module,
'unconsumed_artifact_ids')`. `CAPABILITY_CONTROL_GATES` named the bare method name
`unconsumed_artifact_ids`, but it is a method of `RetainedResponseReplay`, not a module-level
attribute -- `hasattr(module, capability.split(".")[0])` needs the class name first. Fixed by
renaming the gate entry to `"RetainedResponseReplay.unconsumed_artifact_ids"`, matching the
`"RetainedResponseReplay.__call__"` entry already in the same tuple.

Command (re-run after the fix): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_replay_provider.py`

Summary line (verbatim): `9 passed in 0.30s`

Per this plan's HARD ACCEPTANCE CONDITION, the organic bug above covers only the capability-gate
plumbing, not either of the two named replay integrity checks -- so each was disarmed in turn,
its own named test run to confirm a real failure, then restored by hand with the Edit tool:

1. Sequence check (`RetainedArtifactTampered`'s sibling: the url-mismatch branch) disarmed (the
   `if record.get("url") != url:` guard's body replaced with `if False:`, so an out-of-sequence
   artifact would silently serve its recorded status/body instead of `ReplayMismatch`).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_replay_provider.py -k test_a_url_out_of_sequence_is_a_replay_mismatch_error_never_a_raise`
   Summary line (verbatim): `1 failed, 8 deselected in 0.24s` -- `assert None ==
   'ReplayMismatch: next retained artifact is for another url'` (the call returned the tree
   response's actual status/body instead of the mismatch classification). Restored; re-verified
   GREEN.

2. Digest check disarmed (the `if hashlib.sha256(body_bytes).hexdigest() != record.get
   ("body_sha256"):` guard's body replaced with `if False:`).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_replay_provider.py -k test_a_tampered_body_is_refused_by_its_recorded_digest`
   Summary line (verbatim): `1 failed, 8 deselected in 0.27s` -- `assert None ==
   'RetainedArtifactTampered: body digest mismatch'` (the call returned the tampered bytes with
   `error=None` instead of refusing them). Restored; re-verified GREEN.

## 30-05 Task 2 -- GREEN

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_replay_provider.py tests/test_demo1b_retained_response_writer.py`

Summary line (verbatim): `22 passed in 0.44s`

D30-06 pin bump and governance rows added (SEC-23-01 40 -> 42), then the full Task 2 verification
set:

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_replay_provider.py tests/test_demo1b_retained_response_writer.py tests/test_demo1b_phase30_governance.py`

Summary line (verbatim): `30 passed in 1.27s` (9 + 13 + 8)

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `23 passed in 2.50s`

Command: `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo1b_retained_response_writer.py src/hayes_verify/demo1b_retained_response_replay_provider.py tests/test_demo1b_retained_response_writer.py tests/test_demo1b_retained_response_replay_provider.py tests/test_demo1a_profile_boundaries.py tests/test_demo1b_phase30_governance.py`

First output (verbatim): two findings -- `I001 Import block is un-sorted or un-formatted` in the
writer module (the two separate `from hayes_verify import ...` lines), and `SIM102 Use a single
`if` statement instead of nested `if` statements` in the replay test file's import-root walk.
Both fixed by hand with the Edit tool (never `--fix`, per P30-H4): the writer's two `from
hayes_verify import` lines combined onto one (`from hayes_verify import demo1b_contracts,
demo1b_github_transport`); the test file's nested `if` collapsed to `elif isinstance(node,
ast.ImportFrom) and node.module:`.

Command (re-run after the fixes): same six-file ruff check.

Output (verbatim): `All checks passed!`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_replay_provider.py tests/test_demo1b_retained_response_writer.py tests/test_demo1b_phase30_governance.py tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `53 passed in 3.34s`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py`

Summary line (verbatim): `8 passed in 2.88s`

## 30-05 Task 3 -- wave 5 sampling

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_live_target_resolution.py tests/test_demo1b_live_repository_evidence_provider.py tests/test_demo1b_live_platform_evidence_provider.py tests/test_demo1b_retained_response_writer.py tests/test_demo1b_retained_response_replay_provider.py`

Summary line (verbatim): `93 passed in 2.03s` (21 + 8 + 13 + 15 + 14 + 13 + 9)

P30-H9 frozen-bytes commands:

Command: `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`

Output (verbatim): `EXIT=0`

Command: `git diff --name-only 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'tests/test_demo1a_*'`

Output (verbatim): `tests/test_demo1a_profile_boundaries.py`

Command: `git diff --quiet 9674daa5e1 -- schemas/demo1b_live_target_contract.schema.json schemas/demo1b_live_assessment_package.schema.json tests/fixtures/demo1b/contracts; echo EXIT=$?`

Output (verbatim): `EXIT=0`

Command: `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- src/hayes_verify/demo1b_contracts.py tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_review_gate_record.py tests/test_aa4_suite_offline.py tests/aa4_suite_netblock.py; echo EXIT=$?`

Output (verbatim): `EXIT=0`

Porcelain: `git status --porcelain | wc -l` printed `265` before this section was appended.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py tests/test_demo1a_profile_boundaries.py tests/test_lint_line_length_regression.py`

Summary line (verbatim): `52 passed in 5.44s`

Corpus byte-pin check, `./.venv/Scripts/python.exe -c "import hashlib,pathlib;print(hashlib.sha256(pathlib.Path('tests/fixtures/demo1b/transport/recorded_responses.json').read_bytes()).hexdigest())"`:
`378770e7e4a9cd7ccc002e9d52c97b57f183c2428f346554a17e33cb1a5dfdc9` (matches the plan's
pre-registered value; the corpus is also 4710 bytes, matching the pre-registered byte count).

## 30-01 Task 2 -- wave 1 sampling

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py`
(the five Phase 29 files plus the new transport file, one invocation)

Summary line (verbatim): `168 passed in 4.66s`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py`

Summary line (verbatim): `8 passed in 0.64s` (0 failed, 0 errors; the module count stays 19)

Command (backgrounded per P30-H6): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py`

Summary line (verbatim): `17 passed in 7.08s` (0 failed, 0 errors)

P30-H9 frozen-bytes commands, all four run against phase base commit `40f3ae0819056bac4569b641d20b7454f3c965a2` (or the `9674daa5e1` WR-01 pin where named):

1. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
2. `git diff --name-only 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'tests/test_demo1a_*'`
   Output (verbatim): `tests/test_demo1a_profile_boundaries.py`
3. `git diff --quiet 9674daa5e1 -- schemas/demo1b_live_target_contract.schema.json schemas/demo1b_live_assessment_package.schema.json tests/fixtures/demo1b/contracts; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
4. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- src/hayes_verify/demo1b_contracts.py tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_review_gate_record.py tests/test_aa4_suite_offline.py tests/aa4_suite_netblock.py; echo EXIT=$?`
   Output (verbatim): `EXIT=0`

SEC-23-01 figures, read directly from `tests/test_demo1a_profile_boundaries.py`'s own helpers
(`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import
test_demo1a_profile_boundaries as m; outside = set(m._outside_glob_module_names());
new_since_phase_23 = frozenset({'demo1b_contracts.py', 'demo1b_github_transport.py'});
print(len(outside)); print(sorted(new_since_phase_23))"`):

```
37
['demo1b_contracts.py', 'demo1b_github_transport.py']
```

Matches the pre-registered `37` and the two names exactly. DEMO-1A and Phase 29 bytes are
unchanged; the only demo1a edit in this wave is the D30-06 pin in
`tests/test_demo1a_profile_boundaries.py`.

## 30-02 Task 1 -- RED

`tests/test_demo1b_phase30_governance.py` was written with its four "checker" functions
(`_offending_targets`, `_module_import_problems`, `_environment_or_log_problems`,
`_docstring_names_the_netblock_flag`) stubbed to return a vacuous-pass value (an empty
set/list, or `True`) before any real checking logic was implemented. The surrounding
derivation functions (`_import_targets`, `_derive_demo1b_surface`,
`_derive_demo1b_surface_by_listing`, `_sibling_test_helper_imports`) and the measured data
tables (`_PHASE_30_MODULE_IMPORTS`, `PHASE_30_MODULES_LANDED`,
`_SANCTIONED_TEST_HELPER_IMPORTS`, `_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS`) were written
to their real, final values from the start.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py`

Summary line (verbatim): `5 failed, 3 passed in 0.45s`

Failing tests (verbatim from the run): `test_demo1b_network_capable_imports_are_confined`,
`test_the_network_import_gate_fires_on_planted_sources`,
`test_the_import_allowlist_check_fires_on_planted_reaches`,
`test_no_demo1b_module_reads_the_environment_logs_or_prints`,
`test_every_demo1b_test_file_names_the_netblock_flag`. This is a superset of the plan's named
positive controls (tests 2, 5, 6 and 7): the vacuous `_offending_targets` stub also makes
`test_demo1b_network_capable_imports_are_confined` (test 1) genuinely fail, since the real
`src/hayes_verify/demo1b_github_transport.py` really does import `urllib` and the stubbed
gate reports no offenders at all, disagreeing with the non-empty
`_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS` map. `test_the_demo1b_surface_derivation_is_
independent_and_non_vacuous` (test 3), `test_every_phase_30_module_imports_only_its_pinned_
allowlist` (test 4) and `test_the_test_helper_imports_are_pinned` (test 8) passed even against
the stubs, since none of the three depends on a stubbed function for its assertions.

## 30-02 Task 1 -- GREEN

The four checker functions were implemented to this plan's own § Pre-registered design.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py`

Summary line (verbatim): `8 passed in 0.29s`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_aa4_suite_offline.py -k test_suite_wide_network_capable_imports_are_confined`

Summary line (verbatim): `1 passed, 27 deselected in 0.57s` (the aa4 gate stays green and
unedited -- D30-07 is additive)

Command: `./.venv/Scripts/python.exe -m ruff check tests/test_demo1b_phase30_governance.py`

Output (verbatim, after fixing one `E501` on the module docstring's line 11 by rewording it):
`All checks passed!`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py`

Summary line (verbatim): `8 passed in 2.55s`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `23 passed in 3.12s` (no module added this plan; the SEC-23-01 count
stays 37)

## 30-02 Task 2 -- wave 2 sampling

Command (P30-H5, one invocation): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py`

Summary line (verbatim): `176 passed in 5.99s` (the six Phase 29/30-01 files' 168, collected at
`4b01ca0e25`, plus the new governance file's 8)

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py tests/test_demo1b_github_transport.py`

Summary line (verbatim): `29 passed in 0.72s` (matches this task's own `<verify>`)

P30-H9 frozen-bytes commands, all four run against phase base commit
`40f3ae0819056bac4569b641d20b7454f3c965a2` (or the `9674daa5e1` WR-01 pin where named):

1. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
2. `git diff --name-only 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'tests/test_demo1a_*'`
   Output (verbatim): `tests/test_demo1a_profile_boundaries.py`
3. `git diff --quiet 9674daa5e1 -- schemas/demo1b_live_target_contract.schema.json schemas/demo1b_live_assessment_package.schema.json tests/fixtures/demo1b/contracts; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
4. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- src/hayes_verify/demo1b_contracts.py tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_review_gate_record.py tests/test_aa4_suite_offline.py tests/aa4_suite_netblock.py; echo EXIT=$?`
   Output (verbatim): `EXIT=0`

All four match their pre-registered output exactly. DEMO-1A and Phase 29 bytes are unchanged
at the close of Wave 2; the only demo1a edit across the whole phase remains the D30-06 pin in
`tests/test_demo1a_profile_boundaries.py`, made in 30-01. This governance file (30-02) added no
new `src/hayes_verify/demo1b_*` module, so the SEC-23-01 pin stays at 37, unchanged from 30-01.

## 30-03 Task 1 -- RED

The 13 tests of `tests/test_demo1b_live_target_resolution.py` were written against
`src/hayes_verify/demo1b_live_target_resolution.py` in its final, real form (the plan's own
§ Pre-registered design fully specifies the module's public shape, the same discipline 30-01 and
30-02 used). Since a first real run against the completed module and test file together produced
no failures (the implementation was correct on the first pass), genuine RED was produced instead
by temporarily moving the module out of `src/hayes_verify/` (to the session scratchpad, never
`git rm`/`git clean`) and running the real, unmodified 13 tests against its absence -- an honestly
observed collection failure, not a synthesized transcript.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_target_resolution.py`
(with `src/hayes_verify/demo1b_live_target_resolution.py` temporarily absent)

Output (verbatim, tail):
```
ImportError while importing test module 'C:\temp\standars\hayes-verify\tests\test_demo1b_live_target_resolution.py'.
...
E   ImportError: cannot import name 'demo1b_live_target_resolution' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py). Did you mean: 'demo1a_target_resolution'?
=========================== short test summary info ===========================
ERROR tests/test_demo1b_live_target_resolution.py
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
```

Summary line (verbatim): `1 error in 0.28s`

The module was then restored (moved back from the scratchpad to `src/hayes_verify/`, byte-identical
to what the RED run's absence was measured against) and the suite re-run for GREEN below.

## 30-03 Task 1 -- GREEN

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_target_resolution.py`

Summary line (verbatim): `13 passed in 0.13s`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_target_resolution.py tests/test_demo1b_phase30_governance.py`

Summary line (verbatim): `21 passed in 0.36s` (matches this task's own `<verify>`, 13 + 8)

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `23 passed in 2.65s` (the SEC-23-01 pin now reads 38)

Command: `./.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'src');from hayes_verify import demo1b_live_target_resolution as r;print(r.LIVE_TARGET_RESOLUTION_REFUSAL_CODES)"`

Output (verbatim): `('TARGET_SHA_TOO_SHORT', 'TARGET_REPOSITORY_NOT_REGISTERED', 'TARGET_REPOSITORY_SUBSTITUTED', 'TARGET_OBJECT_MISSING', 'TARGET_REF_MOVED')`
(matches the pre-registered 5-tuple exactly)

Command: `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo1b_live_target_resolution.py tests/test_demo1b_live_target_resolution.py tests/test_demo1a_profile_boundaries.py tests/test_demo1b_phase30_governance.py`

Output (verbatim): `All checks passed!`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py`

Summary line (verbatim): `8 passed in 1.75s` (0 failed; no new file needed a single-token carve-out)

SEC-23-01 figures: `demo1b_live_target_resolution.py` is the second of the seven pre-registered
modules (P30-H15), landing in this same commit as its pin bump: `new_since_phase_23` now holds
`{"demo1b_contracts.py", "demo1b_github_transport.py", "demo1b_live_target_resolution.py"}`, and
`len(outside)` reads 38, matching D30-06/P30-H15's pre-registered figure for 30-03 exactly.

## 30-03 Task 2 -- wave 3 sampling

Command (P30-H5, one invocation): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py`

Summary line (verbatim): `189 passed in 5.93s` (the six 30-01/30-02 files' 176, collected at
`fd963c5d6a`, plus the new resolver file's 13)

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_target_resolution.py tests/test_demo1b_github_transport.py tests/test_demo1b_phase30_governance.py`

Summary line (verbatim): `42 passed in 0.50s` (matches this task's own `<verify>`, 13 + 21 + 8)

P30-H9 frozen-bytes commands, all four run against phase base commit
`40f3ae0819056bac4569b641d20b7454f3c965a2` (or the `9674daa5e1` WR-01 pin where named):

1. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
2. `git diff --name-only 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'tests/test_demo1a_*'`
   Output (verbatim): `tests/test_demo1a_profile_boundaries.py`
3. `git diff --quiet 9674daa5e1 -- schemas/demo1b_live_target_contract.schema.json schemas/demo1b_live_assessment_package.schema.json tests/fixtures/demo1b/contracts; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
4. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- src/hayes_verify/demo1b_contracts.py tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_review_gate_record.py tests/test_aa4_suite_offline.py tests/aa4_suite_netblock.py; echo EXIT=$?`
   Output (verbatim): `EXIT=0`

SEC-23-01 figures, read directly from `tests/test_demo1a_profile_boundaries.py`'s own helpers
(`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import
test_demo1a_profile_boundaries as m; outside = set(m._outside_glob_module_names());
new_since_phase_23 = frozenset({'demo1b_contracts.py', 'demo1b_github_transport.py',
'demo1b_live_target_resolution.py'}); print(len(outside)); print(sorted(new_since_phase_23))"`):

```
38
['demo1b_contracts.py', 'demo1b_github_transport.py', 'demo1b_live_target_resolution.py']
```

Matches the pre-registered `38` and the three names exactly. All four P30-H9 commands match their
pre-registered output exactly; DEMO-1A and Phase 29 bytes are unchanged at the close of Wave 3.
The only demo1a edit across the whole phase remains the D30-06 pin in
`tests/test_demo1a_profile_boundaries.py` (37 -> 38 this wave, made in 30-03 Task 1). Nothing
frozen (demo1a bytes, approved demo1b schemas/fixtures, or the 30-01/30-02 surface) changed.

## 30-04 Task 1 -- RED

The 15 tests of `tests/test_demo1b_live_repository_evidence_provider.py` were written against
`src/hayes_verify/demo1b_live_repository_evidence_provider.py` in its final, real form (the
plan's own § Pre-registered design fully specifies the module's public shape, the same
discipline 30-01/30-02/30-03 used). The first real run against the completed pair passed
outright (`15 passed in 0.31s`) -- after one self-caught defect in the test file itself (the
schema-validation test's first draft handed a base-less `$defs/evidence_record` sub-schema
straight to `Draft202012Validator`, which is `Unresolvable` for its own `$ref` into
`demo1a_contract_defs.schema.json#/$defs/evidence_record_id` without a base URI; fixed by
wrapping the def in an absolute `{"$ref": f"{package_schema_id}#/$defs/evidence_record"}"}`
resolved through the registry -- a test-file fix, not a production bug, and observed before any
commit). Since the module and tests were correct together on the first pass, genuine RED was
produced the same way 30-03 recorded it: by temporarily moving the completed module out of
`src/hayes_verify/` (to the session scratchpad, never `git rm`/`git clean`) and running the real,
unmodified 15 tests against its absence.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_repository_evidence_provider.py`
(with `src/hayes_verify/demo1b_live_repository_evidence_provider.py` temporarily absent)

Output (verbatim, tail):
```
ImportError while importing test module 'C:\temp\standars\hayes-verify\tests\test_demo1b_live_repository_evidence_provider.py'.
...
E   ImportError: cannot import name 'demo1b_live_repository_evidence_provider' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)
=========================== short test summary info ===========================
ERROR tests/test_demo1b_live_repository_evidence_provider.py
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
```

Summary line (verbatim): `1 error in 0.32s`

The module was then restored (moved back from the scratchpad to `src/hayes_verify/`,
byte-identical to what the RED run's absence was measured against).

## 30-04 Task 1 -- GREEN

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_repository_evidence_provider.py`

Summary line (verbatim): `15 passed in 0.22s`

No commit was made by Task 1, per the plan's own instruction: Task 2 commits both provider
modules together with the SEC-23-01 pin, so the count is exact at the commit that lands it
(P30-H15).

## 30-04 Task 2 -- RED

The 14 tests of `tests/test_demo1b_live_platform_evidence_provider.py` were written against
`src/hayes_verify/demo1b_live_platform_evidence_provider.py` in its final, real form. The first
real run against the completed pair passed outright (`14 passed in 0.26s`, no bug found). Genuine
RED was produced the same way as Task 1: temporarily moving the completed module out of
`src/hayes_verify/` (to the session scratchpad, never `git rm`/`git clean`) and running the real,
unmodified 14 tests against its absence.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_platform_evidence_provider.py`
(with `src/hayes_verify/demo1b_live_platform_evidence_provider.py` temporarily absent)

Output (verbatim, tail):
```
ImportError while importing test module 'C:\temp\standars\hayes-verify\tests\test_demo1b_live_platform_evidence_provider.py'.
...
E   ImportError: cannot import name 'demo1b_live_platform_evidence_provider' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)
=========================== short test summary info ===========================
ERROR tests/test_demo1b_live_platform_evidence_provider.py
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
```

Summary line (verbatim): `1 error in 0.24s`

The module was then restored (moved back from the scratchpad to `src/hayes_verify/`,
byte-identical to what the RED run's absence was measured against), and both the D30-06 pin edit
and the two governance rows (§ below) were added in the same working tree before GREEN.

## 30-04 Task 2 -- GREEN

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_platform_evidence_provider.py tests/test_demo1b_live_repository_evidence_provider.py tests/test_demo1b_phase30_governance.py`

Summary line (verbatim): `37 passed in 0.65s` (14 + 15 + 8, matches this task's own `<verify>`)

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `23 passed in 2.30s` (the SEC-23-01 pin now reads 40)

Command: `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo1b_live_repository_evidence_provider.py src/hayes_verify/demo1b_live_platform_evidence_provider.py tests/test_demo1b_live_repository_evidence_provider.py tests/test_demo1b_live_platform_evidence_provider.py tests/test_demo1a_profile_boundaries.py tests/test_demo1b_phase30_governance.py`

Output (verbatim, after fixing five `E501` line-too-long spots in
`tests/test_demo1b_live_platform_evidence_provider.py` by extracting a `_blob`/`_entry` helper and
splitting a tuple of two-tuples across lines -- test-file-only, no production code touched):
`All checks passed!`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py`

Summary line (verbatim): `8 passed in 1.83s` (0 failed; no new file needed a single-token
carve-out)

SEC-23-01 figures, read directly from `tests/test_demo1a_profile_boundaries.py`'s own helpers
(`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import
test_demo1a_profile_boundaries as m; outside = set(m._outside_glob_module_names());
new_since_phase_23 = frozenset({'demo1b_contracts.py', 'demo1b_github_transport.py',
'demo1b_live_target_resolution.py', 'demo1b_live_repository_evidence_provider.py',
'demo1b_live_platform_evidence_provider.py'}); print(len(outside)); print(sorted(new_since_phase_23))"`):

```
40
['demo1b_contracts.py', 'demo1b_github_transport.py', 'demo1b_live_platform_evidence_provider.py', 'demo1b_live_repository_evidence_provider.py', 'demo1b_live_target_resolution.py']
```

Matches the pre-registered `40` and the five names exactly -- both provider modules added in this
same commit as the pin bump (D30-06, P30-H15).

P30-H9 frozen-bytes commands, all four run against phase base commit
`40f3ae0819056bac4569b641d20b7454f3c965a2` (or the `9674daa5e1` WR-01 pin where named):

1. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
2. `git diff --name-only 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'tests/test_demo1a_*'`
   Output (verbatim): `tests/test_demo1a_profile_boundaries.py`
3. `git diff --quiet 9674daa5e1 -- schemas/demo1b_live_target_contract.schema.json schemas/demo1b_live_assessment_package.schema.json tests/fixtures/demo1b/contracts; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
4. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- src/hayes_verify/demo1b_contracts.py tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_review_gate_record.py tests/test_aa4_suite_offline.py tests/aa4_suite_netblock.py; echo EXIT=$?`
   Output (verbatim): `EXIT=0`

All four match their pre-registered output exactly; DEMO-1A, Phase 29 and the 30-01/30-02/30-03
surface are unchanged at the close of Wave 4's implementation task. The only demo1a edit across
the whole phase remains the D30-06 pin in `tests/test_demo1a_profile_boundaries.py` (38 -> 40
this wave, made in this Task 2 commit).

## 30-04 Task 3 -- wave 4 sampling

Command (P30-H5, one invocation): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py`

Summary line (verbatim): `218 passed in 6.01s`

Command (this task's own `<verify>`): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_live_target_resolution.py tests/test_demo1b_live_repository_evidence_provider.py tests/test_demo1b_live_platform_evidence_provider.py`

Summary line (verbatim): `71 passed in 0.63s` (matches the pre-registered 21 + 8 + 13 + 15 + 14)

P30-H9 frozen-bytes commands, all four run against phase base commit
`40f3ae0819056bac4569b641d20b7454f3c965a2` (or the `9674daa5e1` WR-01 pin where named):

1. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
2. `git diff --name-only 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'tests/test_demo1a_*'`
   Output (verbatim): `tests/test_demo1a_profile_boundaries.py`
3. `git diff --quiet 9674daa5e1 -- schemas/demo1b_live_target_contract.schema.json schemas/demo1b_live_assessment_package.schema.json tests/fixtures/demo1b/contracts; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
4. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- src/hayes_verify/demo1b_contracts.py tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_review_gate_record.py tests/test_aa4_suite_offline.py tests/aa4_suite_netblock.py; echo EXIT=$?`
   Output (verbatim): `EXIT=0`

Porcelain: `git status --porcelain | wc -l` prints `265`. All four P30-H9 commands match their
pre-registered output exactly; DEMO-1A and Phase 29 bytes remain unchanged at the close of Wave 4.
The only demo1a edit across the whole phase remains the D30-06 pin in
`tests/test_demo1a_profile_boundaries.py` (38 -> 40 this wave, made in 30-04 Task 2). Nothing
frozen (demo1a bytes, approved demo1b schemas/fixtures, or the 30-01/30-02/30-03 surface) changed.

## 30-06 Task 1 -- RED

The 20 collected tests of `tests/test_demo1b_evidence_acquisition.py` were written together with
`src/hayes_verify/demo1b_evidence_acquisition.py`, copying `demo1a_evidence_acquisition.py`'s
chain, seams, `_call_seam` and assembly helpers by pattern (never importing that module), and
replacing only the marker check (`EVIDENCE_RECORD_NOT_LIVE_MARKED` at chain position 7),
`MODULE_NAME` and `MODE`. The first real run against that first-draft implementation was fully
green -- no organic bug was caught.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_evidence_acquisition.py tests/test_demo1b_phase30_governance.py`

Summary line (verbatim, first-draft, fully green): `28 passed in 18.58s`

Per this plan's HARD ACCEPTANCE CONDITION, a module-absent `ImportError` is not acceptable RED
evidence and a vacuously-green first run is not RED evidence either: each of the ten chain
positions was therefore disarmed in turn (`if True: return True` at the top of its predicate,
never an `if False:` that would skip a `return` the function still needs), its own named test (or
tests) run to confirm a genuine failure, then restored by hand with the Edit tool before the next
disarm. The read-error governed-stop test (TRANSPORT-05) shares chain position 3's predicate and
was disarmed and restored together with it. Every restoration was re-verified by the full 28-test
GREEN run recorded below.

1. Position 1, `EVIDENCE_TARGET_NOT_RESOLVED` (`_target_resolved` disarmed).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_evidence_acquisition.py::test_each_refusal_code_is_load_bearing[target_not_resolved]"`
   Summary line (verbatim): `1 failed in 0.90s` -- `AssertionError: ACQUIRED == 'REFUSED'`.
   Restored; re-verified GREEN.

2. Position 2, `EVIDENCE_PROFILE_UNUSABLE` (`_profile_usable` disarmed).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_evidence_acquisition.py::test_each_refusal_code_is_load_bearing[profile_unusable]"`
   Summary line (verbatim): `1 failed in 0.58s` -- `AssertionError: ACQUIRED == 'REFUSED'`.
   Restored; re-verified GREEN.

3. Position 3, `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE` (`_repository_provider_answered`
   disarmed), run together with the TRANSPORT-05 read-error test since both exercise this same
   predicate.
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_evidence_acquisition.py::test_each_refusal_code_is_load_bearing[repository_provider_unavailable]" "tests/test_demo1b_evidence_acquisition.py::test_a_provider_read_error_is_a_governed_stop_never_absence"`
   Summary line (verbatim): `2 failed in 1.55s` -- the parametrized case reported
   `EVIDENCE_REPOSITORY_COMMIT_MISMATCH` instead of `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`
   (falling through to the next real chain position once position 3 was forced to pass); the
   read-error test reported `AssertionError: ACQUIRED == 'REFUSED'` -- the 403/`X-RateLimit-
   Remaining: 0` blob read error was silently treated as an empty-but-successful answer instead of
   the governed stop TRANSPORT-05 requires. Restored; re-verified GREEN.

4. Position 4, `EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE` (`_platform_provider_answered` disarmed).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_evidence_acquisition.py::test_each_refusal_code_is_load_bearing[platform_provider_unavailable]"`
   Summary line (verbatim): `1 failed in 0.93s` -- `AssertionError: ACQUIRED == 'REFUSED'`.
   Restored; re-verified GREEN.

5. Position 5, `EVIDENCE_REPOSITORY_COMMIT_MISMATCH` (`_repository_commit_matches_the_contract`
   disarmed).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_evidence_acquisition.py::test_each_refusal_code_is_load_bearing[repository_commit_mismatch]"`
   Summary line (verbatim): `1 failed in 1.01s` -- `AssertionError: ACQUIRED == 'REFUSED'`.
   Restored; re-verified GREEN.

6. Position 6, `EVIDENCE_NOTHING_ACQUIRED` (`_at_least_one_record_was_acquired` disarmed).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_evidence_acquisition.py::test_each_refusal_code_is_load_bearing[nothing_acquired]"`
   Summary line (verbatim): `1 failed in 0.90s` -- `AssertionError: ACQUIRED == 'REFUSED'`.
   Restored; re-verified GREEN.

7. Position 7, `EVIDENCE_RECORD_NOT_LIVE_MARKED` (`_every_record_is_live_marked` disarmed) -- the
   plan's minimum-required position, run together with its own dedicated test.
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_evidence_acquisition.py::test_each_refusal_code_is_load_bearing[record_not_live_marked]" "tests/test_demo1b_evidence_acquisition.py::test_a_fixture_marked_record_is_refused_as_not_live_marked"`
   Summary line (verbatim): `2 failed in 1.44s` -- both `AssertionError: ACQUIRED == 'REFUSED'`.
   Restored; re-verified GREEN.

8. Position 8, `EVIDENCE_RECORD_MALFORMED` (`_every_record_is_well_formed` disarmed).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_evidence_acquisition.py::test_each_refusal_code_is_load_bearing[record_malformed]"`
   Summary line (verbatim): `1 failed in 0.88s` -- `AssertionError: ACQUIRED == 'REFUSED'`.
   Restored; re-verified GREEN.

9. Position 9, `EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE` (`_every_record_class_is_in_scope` disarmed).
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_evidence_acquisition.py::test_each_refusal_code_is_load_bearing[record_class_out_of_scope]"`
   Summary line (verbatim): `1 failed in 1.05s` -- `AssertionError: ACQUIRED == 'REFUSED'`.
   Restored; re-verified GREEN.

10. Position 10, `EVIDENCE_RECORD_ID_NOT_UNIQUE` (`_every_record_id_is_unique` disarmed).
    Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_evidence_acquisition.py::test_each_refusal_code_is_load_bearing[record_id_not_unique]"`
    Summary line (verbatim): `1 failed in 0.85s` -- `AssertionError: ACQUIRED == 'REFUSED'`.
    Restored; re-verified GREEN.

Each disarm/restore cycle was a single targeted `if True: return True` inserted at the top of one
predicate and removed again with the Edit tool before the next cycle began; no two predicates were
ever disarmed at once, and `grep -n "RED-DISARM" src/hayes_verify/demo1b_evidence_acquisition.py`
found nothing once the last restoration was made.

## 30-06 Task 1 -- GREEN

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_evidence_acquisition.py tests/test_demo1b_phase30_governance.py`

Summary line (verbatim): `28 passed in 19.73s` (20 + 8, matches this task's own `<verify>`)

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `23 passed in 2.31s` (the SEC-23-01 pin now reads 43)

Command: `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo1b_evidence_acquisition.py tests/test_demo1b_evidence_acquisition.py tests/test_demo1a_profile_boundaries.py tests/test_demo1b_phase30_governance.py`

Output (verbatim): `All checks passed!`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py`

Summary line (verbatim): `8 passed in 2.34s` (0 failed; no new file needed a single-token
carve-out)

Command: `./.venv/Scripts/python.exe -c "import pathlib;print(sorted(p.name for p in pathlib.Path('src/hayes_verify').glob('demo1b_*.py')))"`

Output (verbatim): `['demo1b_contracts.py', 'demo1b_evidence_acquisition.py',
'demo1b_github_transport.py', 'demo1b_live_platform_evidence_provider.py',
'demo1b_live_repository_evidence_provider.py', 'demo1b_live_target_resolution.py',
'demo1b_retained_response_replay_provider.py', 'demo1b_retained_response_writer.py']` (exactly
the eight names: `demo1b_contracts.py` plus the seven of P30-H15)

SEC-23-01 figures: `demo1b_evidence_acquisition.py` is the seventh and last of the seven
pre-registered modules (P30-H15), landing in this same commit as its pin bump:
`new_since_phase_23` now holds all eight names, and `len(outside)` reads 43, matching D30-06's
pre-registered figure for 30-06 exactly; `len(outside - new_since_phase_23)` stays the legacy
floor, 35.

## 30-06 Task 2 -- wave 6 sampling

Command (P30-H5, one invocation): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_live_target_resolution.py tests/test_demo1b_live_repository_evidence_provider.py tests/test_demo1b_live_platform_evidence_provider.py tests/test_demo1b_retained_response_writer.py tests/test_demo1b_retained_response_replay_provider.py tests/test_demo1b_evidence_acquisition.py`

Summary line (verbatim): `113 passed in 20.33s` (93 + 20, matches the pre-registered figure and
this task's own `<verify>`)

P30-H9 frozen-bytes commands, all four run against phase base commit
`40f3ae0819056bac4569b641d20b7454f3c965a2` (or the `9674daa5e1` WR-01 pin where named):

1. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
2. `git diff --name-only 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'tests/test_demo1a_*'`
   Output (verbatim): `tests/test_demo1a_profile_boundaries.py`
3. `git diff --quiet 9674daa5e1 -- schemas/demo1b_live_target_contract.schema.json schemas/demo1b_live_assessment_package.schema.json tests/fixtures/demo1b/contracts; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
4. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- src/hayes_verify/demo1b_contracts.py tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_review_gate_record.py tests/test_aa4_suite_offline.py tests/aa4_suite_netblock.py; echo EXIT=$?`
   Output (verbatim): `EXIT=0`

Porcelain: `git status --porcelain | wc -l` printed `265` before this section was appended.

SEC-23-01 figures, read directly from `tests/test_demo1a_profile_boundaries.py`'s own helpers
(`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import
test_demo1a_profile_boundaries as m; outside = set(m._outside_glob_module_names());
new_since_phase_23 = frozenset({'demo1b_contracts.py', 'demo1b_github_transport.py',
'demo1b_live_target_resolution.py', 'demo1b_live_repository_evidence_provider.py',
'demo1b_live_platform_evidence_provider.py', 'demo1b_retained_response_writer.py',
'demo1b_retained_response_replay_provider.py', 'demo1b_evidence_acquisition.py'});
print(len(outside)); print(sorted(new_since_phase_23))"`):

```
43
['demo1b_contracts.py', 'demo1b_evidence_acquisition.py', 'demo1b_github_transport.py', 'demo1b_live_platform_evidence_provider.py', 'demo1b_live_repository_evidence_provider.py', 'demo1b_live_target_resolution.py', 'demo1b_retained_response_replay_provider.py', 'demo1b_retained_response_writer.py']
```

Matches the pre-registered `43` and the eight names exactly -- the seven-module SEC-23-01 set is
now complete (D30-06). All four P30-H9 commands match their pre-registered output exactly;
DEMO-1A and Phase 29 bytes remain unchanged at the close of Wave 6. The only demo1a edit across
the whole phase remains the D30-06 pin in `tests/test_demo1a_profile_boundaries.py` (42 -> 43
this wave, made in 30-06 Task 1). Nothing frozen (demo1a bytes, approved demo1b schemas/fixtures,
or the 30-01/30-02/30-03/30-04/30-05 surface) changed.

## 30-07 Task 1 -- RED

Precondition (D30-11): `grep -c "^- \*\*D30-11" .planning/phases/30-live-transport-proven-offline/30-CONTEXT.md`
printed `1` before any edit; the recorded selection is option A ("Exempt it, proven (Recommended)").

The 15 tests of `tests/test_demo1b_live_assessment_run.py` were written together with
`run_live_assessment` in `src/hayes_verify/demo1b_evidence_acquisition.py`, since the plan's own
§ Pre-registered design fully specifies the function's shape. The first real run against that
first-draft implementation was fully green -- no organic bug was caught.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_run.py`

Summary line (verbatim, first-draft, fully green): `15 passed in 104.29s (0:01:44)`

Per this plan's HARD ACCEPTANCE CONDITION, a vacuously-green first run is not RED evidence: each of
the four named checks was disarmed in turn, its own named test run to confirm a genuine failure,
then restored by hand with the Edit tool before the next disarm.

1. The no-outcome-of-its-own spy test: `control_results` forcibly rewritten (first result's
   `outcome` forced to `"PASS"`) immediately after `control_results = evaluated_results`.
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_live_assessment_run.py::test_the_run_assigns_no_outcome_of_its_own"`
   Summary line (verbatim): `1 failed in 6.93s` -- `assert 8 == 0` (`exit_code` fell to
   `EXIT_SEAL_REFUSED` because the forced `PASS` broke the package's own evidence-citation rule,
   itself proof the assembled package is checked, not merely asserted valid). Restored;
   re-verified GREEN.

2. The redaction sweep (the checker itself, `_sweep_directory_for_token_leaks` in the test file):
   all three of its detection branches (`token in text`, `"Bearer " in text`,
   `_TOKEN_SHAPE_RE.search(text)`) disarmed with `if False and ...:`.
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_live_assessment_run.py::test_the_token_sweep_fires_on_a_planted_token"`
   Summary line (verbatim): `1 failed in 0.43s` -- `AssertionError: assert () != ()` on the planted
   fine-grained-token file. Restored; re-verified GREEN.

3. Byte-identical replay: one extra `known_limitations` entry appended in `run_live_assessment`,
   naming `run_root` (which differs between the two runs `test_the_live_package_replays_from_
   retained_responses_alone` drives) in its `statement` text.
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_live_assessment_run.py::test_the_live_package_replays_from_retained_responses_alone"`
   Summary line (verbatim): `1 failed in 13.00s` -- `assert first_bytes == second_bytes` failed at
   a byte offset inside the differing `run1`/`run2` path text. Restored; re-verified GREEN.

4. The package-validity refusal: `LIVE_PACKAGE_KIND` temporarily suffixed `_RED_DISARM`, so the
   assembled `package_kind` disagrees with the frozen schema `const` and `write_live_package`
   refuses it.
   Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo1b_live_assessment_run.py::test_a_recorded_live_run_writes_a_valid_live_package"`
   Summary line (verbatim): `1 failed in 6.83s` -- `assert 8 == 0` (`exit_code` fell to
   `EXIT_SEAL_REFUSED`, proving `write_live_package`'s schema-validity refusal is genuinely
   load-bearing over this run's own assembled package, not merely assumed valid). Restored;
   re-verified GREEN.

`grep -n "RED-DISARM\|RED_DISARM" src/hayes_verify/demo1b_evidence_acquisition.py
tests/test_demo1b_live_assessment_run.py` found nothing once the last restoration was made.

Two further genuine defects were caught by the acceptance verification set (Rule 1/Rule 3 fixes,
both before any commit):

- `tests/test_demo1b_phase30_governance.py::test_every_phase_30_module_imports_only_its_pinned_allowlist`
  failed: `run_live_assessment`'s `registry` parameter was type-annotated
  `Mapping[tuple[str, str, str], demo1b_live_target_resolution.LiveTargetRegistration]`, reading
  the attribute `LiveTargetRegistration` -- not in the plan's own pre-registered reach list for
  `demo1b_live_target_resolution` (`LiveTargetResolutionRefusedError`,
  `LiveTargetResolutionUnavailableError`, `require_resolved_live_target` only). Fixed by widening
  the annotation to `Mapping[tuple[str, str, str], object]`, which needs no further reach.
- `tests/test_demo1b_phase30_governance.py::test_the_test_helper_imports_are_pinned` failed:
  `tests/test_demo1b_live_assessment_run.py` was missing from `_SANCTIONED_TEST_HELPER_IMPORTS`
  (Task 1 action 4 named this addition explicitly). Fixed by adding the entry
  (`{"demo1b_recorded_github", "test_demo1a_evidence_acquisition",
  "test_demo1a_applicability_resolution"}`).

## 30-07 Task 1 -- GREEN

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_run.py`

Summary line (verbatim): `15 passed in 105.24s (0:01:45)`

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py tests/test_demo1b_evidence_acquisition.py`

Summary line (verbatim): `28 passed in 20.80s` (matches this task's own `<verify>` and the plan's
acceptance criteria)

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `23 passed in 2.63s` (nine routing exemptions; the module-scope count
stays 43, unchanged -- this plan adds no new `src/hayes_verify/demo1b_*` module)

Command: `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo1b_evidence_acquisition.py tests/test_demo1b_live_assessment_run.py tests/test_demo1a_profile_boundaries.py tests/test_demo1b_phase30_governance.py`

Output (verbatim, after combining the twelve separate `from hayes_verify import <module>` lines
into one parenthesised `from hayes_verify import (...)` block -- I001, an AST-neutral change: the
governance checker reads one `ast.ImportFrom` node's `names` regardless of how many source lines
carry it -- reformatting two lines past 100 columns -- E501 -- and binding the token-sweep test's
loop variable with a default argument -- B023): `All checks passed!`

Command (re-run after the lint fixes, all four files together): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_run.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_evidence_acquisition.py tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `66 passed in 124.27s (0:02:04)` (15 + 28 + 23)

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py`

Summary line (verbatim): `8 passed in 2.80s` (0 failed; no new file needed a single-token
carve-out)

SEC-23-01 figures: `demo1b_evidence_acquisition.py` was already the seventh pre-registered module
(landed at 30-06); this plan adds no new `src/hayes_verify/demo1b_*` module, so `len(outside)`
stays `43`. D30-11 widens a *different* pinned set,
`_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` (`test_the_outside_glob_routing_exemptions_are_the_measured_
set`), from eight to nine: `run_live_assessment`'s own `per_state_counts` tally over
`demo1a_contracts.CONTROL_OUTCOMES` makes `demo1b_evidence_acquisition.py` an outside-glob outcome
assigner for the first time (it was not one at 30-06, before the run composition existed), and the
module is admitted to the exemption set on the developer's D30-11 ruling, earned by
`test_the_run_assigns_no_outcome_of_its_own`.

## 30-07 Task 2 -- wave 7 sampling

Command (P30-H5, one invocation): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py`

Summary line (verbatim): `275 passed in 127.84s (0:02:07)` (the five Phase 29 files' 147, collected
at `250414d560`, plus the Phase 30 demo1b set's 128)

The first attempt at this same command failed with the transient shell error P30-H notes
(`fatal error - add_item ("\??\C:\Program Files\Git", "/", ...) failed, errno 1`, exit `5`); it was
re-run once and produced the summary line above.

Command (this task's own `<verify>`): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py tests/test_demo1b_evidence_acquisition.py`

Summary line (verbatim): `28 passed in 20.80s`

Command (the Phase 30 demo1b set alone, for the pre-registered `128` figure): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_live_target_resolution.py tests/test_demo1b_live_repository_evidence_provider.py tests/test_demo1b_live_platform_evidence_provider.py tests/test_demo1b_retained_response_writer.py tests/test_demo1b_retained_response_replay_provider.py tests/test_demo1b_evidence_acquisition.py tests/test_demo1b_live_assessment_run.py`

Summary line (verbatim): `128 passed in 125.92s (0:02:05)` (matches the pre-registered figure
exactly: `113` at 30-06 plus this plan's own `15`). Together with the full-glob run's `275`, the
five Phase 29 files' own `147` (`275 - 128`) are additionally green, matching the acceptance
criteria's "with the five Phase 29 files additionally green".

P30-H9 frozen-bytes commands, all four run against phase base commit
`40f3ae0819056bac4569b641d20b7454f3c965a2` (or the `9674daa5e1` WR-01 pin where named):

1. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
2. `git diff --name-only 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'tests/test_demo1a_*'`
   Output (verbatim): `tests/test_demo1a_profile_boundaries.py`
3. `git diff --quiet 9674daa5e1 -- schemas/demo1b_live_target_contract.schema.json schemas/demo1b_live_assessment_package.schema.json tests/fixtures/demo1b/contracts; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
4. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- src/hayes_verify/demo1b_contracts.py tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_review_gate_record.py tests/test_aa4_suite_offline.py tests/aa4_suite_netblock.py; echo EXIT=$?`
   Output (verbatim): `EXIT=0`

Porcelain: `git status --porcelain | wc -l` printed `265` before this section was appended. All four
P30-H9 commands match their pre-registered output exactly; DEMO-1A and Phase 29 bytes remain
unchanged at the close of Wave 7. The only demo1a edit across the whole phase remains the D30-06
pin in `tests/test_demo1a_profile_boundaries.py` (unchanged this wave at 43; only the D30-11
routing-exemption set, a different pinned constant in the same file, widened 8 -> 9 in 30-07 Task
1). Nothing frozen (demo1a bytes, approved demo1b schemas/fixtures, or the
30-01/30-02/30-03/30-04/30-05/30-06 surface) changed. Wave 7 closes green with nothing frozen
changed.

## 30-08 Task 1 -- phase-end regression

Phase-end regression sampling (P30-H13, the Phase 15 lesson): every `tests/test_demo0_*.py` file
runs once all seven Phase 30 modules are on disk, then DEMO-1A certification and governance pins,
then the aa4 network gate, then every demo1b file, then the lint line-length regression, then the
P30-H9 frozen-bytes commands. One pytest process at a time (P30-H5); the long runs backgrounded
(P30-H6).

**1. DEMO-0 discovery set (31 files, backgrounded).**

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py`

Summary line (verbatim): `1119 passed in 3939.34s (1:05:39)`

0 failed, 0 errors. No new Phase 30 module reclassifies a DEMO-0 component.

**2. DEMO-1A certification (backgrounded).**

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py`

Summary line (verbatim): `17 passed in 7.50s`

0 failed, 0 errors.

**3. DEMO-1A phase governance, adoption manifest and profile boundaries (one invocation).**

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py tests/test_demo1a_adoption_manifest.py tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `66 passed in 77.36s (0:01:17)`

0 failed, 0 errors (module count stays 19; profile boundaries holds 23, nine routing exemptions).

**4. The aa4 suite-wide network gate (unedited).**

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_aa4_suite_offline.py`

Summary line (verbatim): `28 passed in 0.83s`

0 failed, 0 errors. D30-07 is additive; the gate is byte-unchanged.

**5. Every `tests/test_demo1b_*.py` (one invocation, backgrounded).**

The first attempt hit the transient shell error P30-H notes (Git Bash `fatal error - add_item
("\??\C:\Program Files\Git", "/", ...) failed, errno 1`, exit `5` -- no pytest output was produced,
the shell itself failed to start the process). Re-run once, per the known-transient-error
procedure, and it produced the summary line below.

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py`

Summary line (verbatim): `275 passed in 132.94s (0:02:12)`

Matches the pre-registered prediction exactly: the 128 Phase 30 tests plus the five Phase 29
files' 147 (17 + 15 + 33 + 59 + 23), collected at `40f3ae0819`.

**6. Lint line-length regression.**

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py`

Summary line (verbatim): `8 passed in 2.41s`

0 failed; no new file needed a single-token carve-out.

**7. The P30-H9 frozen-bytes commands, the profile-boundaries numstat, and the SEC-23-01/module-name one-liner.**

1. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
2. `git diff --name-only 40f3ae0819056bac4569b641d20b7454f3c965a2 -- 'tests/test_demo1a_*'`
   Output (verbatim): `tests/test_demo1a_profile_boundaries.py`
3. `git diff --quiet 9674daa5e1 -- schemas/demo1b_live_target_contract.schema.json schemas/demo1b_live_assessment_package.schema.json tests/fixtures/demo1b/contracts; echo EXIT=$?`
   Output (verbatim): `EXIT=0`
4. `git diff --quiet 40f3ae0819056bac4569b641d20b7454f3c965a2 -- src/hayes_verify/demo1b_contracts.py tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_review_gate_record.py tests/test_aa4_suite_offline.py tests/aa4_suite_netblock.py; echo EXIT=$?`
   Output (verbatim): `EXIT=0`

All four match their pre-registered output exactly.

Command: `git diff --numstat 40f3ae0819056bac4569b641d20b7454f3c965a2 -- tests/test_demo1a_profile_boundaries.py`

Output (verbatim): `38	7	tests/test_demo1a_profile_boundaries.py`

Command: `./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import test_demo1a_profile_boundaries as m; outside = set(m._outside_glob_module_names()); print(len(outside)); import pathlib; print(sorted(p.name for p in pathlib.Path('src/hayes_verify').glob('demo1b_*.py')))"`

Output (verbatim):
```
43
['demo1b_contracts.py', 'demo1b_evidence_acquisition.py', 'demo1b_github_transport.py', 'demo1b_live_platform_evidence_provider.py', 'demo1b_live_repository_evidence_provider.py', 'demo1b_live_target_resolution.py', 'demo1b_retained_response_replay_provider.py', 'demo1b_retained_response_writer.py']
```

Matches the pre-registered `43` and the eight names exactly (`demo1b_contracts.py` plus the seven
of P30-H15, all landed).

**This task's own `<verify>`.**

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py tests/test_demo1a_profile_boundaries.py`

Summary line (verbatim): `31 passed in 3.72s` (8 + 23)

0 failed, 0 errors.

**Porcelain.** `git status --porcelain | wc -l` printed `265` before this section was appended and
after every run above; no stray scratch file anywhere, including the repo root. No source or test
file was edited by this task.

**Close.** Every certified and governed pin is green with all seven Phase 30 modules on disk:
DEMO-0 (1119 passed), DEMO-1A certification (17 passed), phase governance/adoption
manifest/profile boundaries (66 passed), the aa4 network gate (28 passed), every demo1b file (275
passed, matching the pre-registered figure exactly), and the lint line-length regression (8
passed). TRANSPORT-07 holds across every Phase 30 test under `-p tests.aa4_suite_netblock`; no
test opened a network connection. The P30-H9 frozen-bytes commands print their pre-registered
outputs; DEMO-1A and Phase 29 bytes are unchanged across the whole phase, and the only demo1a
edits remain the D30-06 pin (37) and the D30-11 routing-exemption widening (8 -> 9), both made in
earlier waves.
