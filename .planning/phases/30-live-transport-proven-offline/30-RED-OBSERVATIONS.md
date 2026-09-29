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
