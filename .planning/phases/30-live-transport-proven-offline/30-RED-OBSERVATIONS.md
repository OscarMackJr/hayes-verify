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
