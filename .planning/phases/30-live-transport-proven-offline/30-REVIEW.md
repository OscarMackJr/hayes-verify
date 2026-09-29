---
phase: 30-live-transport-proven-offline
reviewed: 2026-09-29T11:40:00Z
depth: standard
files_reviewed: 18
files_reviewed_list:
  - src/hayes_verify/demo1b_github_transport.py
  - src/hayes_verify/demo1b_live_target_resolution.py
  - src/hayes_verify/demo1b_live_repository_evidence_provider.py
  - src/hayes_verify/demo1b_live_platform_evidence_provider.py
  - src/hayes_verify/demo1b_retained_response_writer.py
  - src/hayes_verify/demo1b_retained_response_replay_provider.py
  - src/hayes_verify/demo1b_evidence_acquisition.py
  - tests/test_demo1b_github_transport.py
  - tests/test_demo1b_phase30_governance.py
  - tests/test_demo1b_live_target_resolution.py
  - tests/test_demo1b_live_repository_evidence_provider.py
  - tests/test_demo1b_live_platform_evidence_provider.py
  - tests/test_demo1b_retained_response_writer.py
  - tests/test_demo1b_retained_response_replay_provider.py
  - tests/test_demo1b_evidence_acquisition.py
  - tests/test_demo1b_live_assessment_run.py
  - tests/demo1b_recorded_github.py
  - tests/test_demo1a_profile_boundaries.py
findings:
  critical: 5
  warning: 7
  info: 5
  total: 17
status: issues_found
---

# Phase 30: Code Review Report

**Reviewed:** 2026-09-29T11:40:00Z
**Depth:** standard, plus a mutation pass on 30-03/30-04 and six demonstration probes (D1-D3, D5-D7)
**Files Reviewed:** 18. For `tests/test_demo1a_profile_boundaries.py`, only the Phase 30 hunk
(`git diff 40f3ae0819 HEAD`) was reviewed.
**Status:** issues_found

## Summary

The transport core holds up under review. It is GET-only, admits only the four ruled URL patterns
by `fullmatch` on the whole URL, never follows a redirect, validates the token and reads it only
after admission, filters response headers to an allowlist, and hashes every blob against its SHA.
The resolver's five-code chain is well defended: 19 of 21 resolver mutants were killed, and every
refusal code has a test that kills a weakening of it.

The defects are in the run composition that 30-07 added and in the gaps between the tests:

- **The run level breaks TRANSPORT-05.** Suppose an evidence read is rate-limited, forbidden,
  truncated or drifted after the target has resolved. `run_live_assessment` still exits `0`. It
  writes a package that carries no trace of the failure, and the test named for this case is
  vacuous (CR-01).
- **The D30-11 earning test cannot see in-place outcome rewriting.** A mutant that rewrote all 21
  outcomes survived every test (CR-02).
- **Refusal and read-error mutants survived.** The platform provider's never-a-ref rule, the
  missing-`truncated` classification and one substitution weakening all survived the whole demo1b
  suite (CR-03..CR-05).

All demonstrations ran in the scratchpad, over the recorded corpus, with an in-process socket
block. No repo file was modified, and porcelain stayed at 265 throughout.

### Mutation pass (30-03, 30-04), with transport read-error classes

Each mutant was applied in memory: only the one mutated function was exec'd into the live module.
Each ran against its own module's test file. Every survivor was then re-run against all nine
demo1b test files, including `test_demo1b_live_assessment_run.py` and the governance file.

| Mutant | Branch weakened | Result | Killing test |
|---|---|---|---|
| R1 | `TARGET_SHA_TOO_SHORT` predicate returns True | KILLED | `test_the_target_sha_too_short_refusal_is_load_bearing` |
| R2 | unregistered key falls through as registered | KILLED | `test_the_target_repository_not_registered_refusal_is_load_bearing` |
| R2b | `isinstance(registration, LiveTargetRegistration)` removed | **SURVIVED** (141 tests) | none (WR-05) |
| R2c | `repository_id <= 0` admitted | KILLED | `test_a_malformed_contract_or_registry_is_a_precondition_error_not_a_refusal` |
| R2d | `bool` repository_id admitted | KILLED | same |
| R3a | redirect raises Unavailable instead of refusing | KILLED | `test_the_target_repository_substituted_refusal_is_load_bearing` |
| R3a2 | redirect admitted | KILLED | same |
| R3b | `full_name` comparison removed | KILLED | same |
| R3c | `id` comparison removed | KILLED | same |
| R3d | `bool` exclusion on the observed `id` removed | **SURVIVED** (141 tests) | none (CR-05) |
| R4a | 422 no longer `TARGET_OBJECT_MISSING` | KILLED | `test_the_target_object_missing_refusal_is_load_bearing` |
| R4b | `TARGET_OBJECT_MISSING` disabled | KILLED | same |
| R4c | commit-read unavailable swallowed | KILLED | `test_a_forbidden_or_rate_limited_read_is_unavailable_never_a_refusal` |
| R4d | commit drift reported as missing | KILLED | `test_the_target_ref_moved_refusal_is_load_bearing` |
| R5a | commit drift admitted | KILLED | same |
| R5b | tree drift admitted | KILLED | same |
| R5c | tree-read unavailable swallowed | KILLED | `test_a_forbidden_or_rate_limited_read_is_unavailable_never_a_refusal` |
| R5d | tree-read unavailable folded into `TARGET_REF_MOVED` | KILLED | same |
| R6a | repository-read unavailable folded into SUBSTITUTED | KILLED | same |
| R6b | repository-read unavailable admitted | KILLED | same |
| R6c | Unavailable `read_error` re-worded | KILLED | same |
| T1 | 403 + `X-RateLimit-Remaining: 0` classified Forbidden | KILLED | `test_acquisition_incomplete_rate_limit_is_a_read_error_never_absence` |
| T2 | 429 classified success | KILLED | same |
| T3 | 404 classified success | KILLED | `test_acquisition_incomplete_forbidden_and_not_found_are_read_errors` |
| T4 | 403 classified success | KILLED | same |
| T5a | tree with no `truncated` key admitted (`is True` instead of `is not False`) | **SURVIVED** (191 tests) | none (CR-04) |
| T5b | truncation check removed | KILLED | `test_acquisition_incomplete_truncated_tree_is_a_read_error_never_missing_paths` |
| T6 | non-object JSON admitted | KILLED | `test_acquisition_incomplete_malformed_body_is_a_read_error` |
| T6b | undecodable JSON read as `{}` | KILLED | same |
| T7/T8 | blob encoding / size checks removed | KILLED | same |
| T9 | blob content-hash check removed | KILLED | `test_acquisition_incomplete_sha_drift_is_a_target_ref_moved_read_error` |
| T10 | blob sha-drift check removed | KILLED | same |
| T11 | commit tree-sha validation removed | KILLED | `test_demo1b_github_transport.py::test_the_recorded_fetch_serves_only_recorded_urls` only |
| T12/T13 | commit / tree sha-drift removed | KILLED | `test_acquisition_incomplete_sha_drift_is_a_target_ref_moved_read_error` |
| T14 | tree-entries list check removed | KILLED | `test_the_recorded_fetch_serves_only_recorded_urls` only |
| P1/P2 | commit / tree `read_error` guard removed | KILLED | `test_acquisition_incomplete_rate_limit_is_a_read_error_never_absence` |
| P3 | blob read error recorded as a missing path | KILLED | same |
| P3b | blob read error keeps partial records in the envelope | **SURVIVED** (143 tests) | none (WR-06) |
| P3c | blob read error skipped silently | KILLED | `test_acquisition_incomplete_rate_limit_is_a_read_error_never_absence` |
| P4 | non-`blob` tree entry read as a blob | **SURVIVED** (143 tests) | none (IN-04, not a weakening) |
| P5a | ref / short sha accepted (never-a-ref) | KILLED | `test_a_ref_name_or_short_sha_is_refused_at_construction` |
| P6/P7 | catch-all / `TransportRefusedError` catch removed | KILLED | `test_the_seam_never_raises_for_any_classified_failure` |
| P8 | `..` path segment admitted | KILLED | `test_a_ref_name_or_short_sha_is_refused_at_construction` |
| L1 | CTRL-022 repository `read_error` guard removed | KILLED | `test_acquisition_incomplete_rate_limit_forbidden_and_not_found_are_read_errors` |
| L2/L3 | commit / tree guard removed | KILLED | same |
| L4 | workflow blob error skipped | KILLED | same |
| L5a/b/c | CTRL-022 or partial records kept on a later error | KILLED | same |
| L6a | platform `commit_sha` length check removed | **SURVIVED** (142 tests) | none (CR-03) |
| L6b | platform `commit_sha` hex check removed | **SURVIVED** (142 tests) | none (CR-03) |
| L7/L7b | CTRL-042 / CTRL-022 stamped `EMS_REPOSITORY_EVIDENCE` | KILLED | `test_ctrl_042_evidence_source_class_is_platform_not_repository` |
| L8/L9/L10 | workflow subdir / suffix / non-blob admitted | KILLED | `test_only_workflow_yaml_files_directly_under_the_workflows_directory_are_read` |
| L11 | CTRL-022 record dropped | KILLED | `test_the_recorded_responses_yield_the_ctrl_022_and_ctrl_042_records` |
| L12 | CTRL-022 digest not taken over the document | KILLED | same |
| L13 | catch-all removed | KILLED | `test_the_seam_never_raises_for_any_classified_failure` |
| E1 | run appends a condition code to every result in place | **SURVIVED** (15 tests) | none (CR-02) |
| E2 | run rewrites every outcome to `HUMAN_REVIEW_REQUIRED` in place | **SURVIVED** (15 tests) | none (CR-02) |

Scripts: `mutants.py`, `mutrun.py`, `runall.sh` and `runsurv.sh` in the session scratchpad.
Per-mutant logs are in `scratchpad/results/`.

### Answers to the three directed questions

- **Q2: widening the `registry` annotation to `object` (30-07).** In itself this is cosmetic.
  Python never enforces annotations at runtime. The only runtime type check is the
  `isinstance(..., LiveTargetRegistration)` in
  `demo1b_live_target_resolution._repository_is_registered:173`, and the widening does not touch
  it. The real gaps sit next to it:
  - that check is untested: mutant R2b survived all 141 demo1b tests;
  - its `LiveTargetResolutionPreconditionError` escapes `run_live_assessment` uncaught (probe D5).

  See WR-01 and WR-05.
- **Q3: the governance import row for `demo1b_evidence_acquisition.py`.** Every one of the 12
  submodule rows' attributes is read in source. I checked each one by hand against lines 706-1098.
  The row's own stale-attribute check (`_module_import_problems:446-448`) also enforces this, so
  at attribute granularity the row is exact, neither wider nor narrower. It is not a capability
  bound, though. See IN-03.
- **Q1: mutation pass.** See the table above. Of 66 mutants, 57 were KILLED and 9 SURVIVED: 7 in the transport, resolver and provider modules, and the 2 run-composition mutants E1 and E2.
  Four of the survivors weaken a refusal or read-error path: L6a, L6b, T5a and R3d. They are
  CR-03, CR-04 and CR-05.

## Critical Issues

### CR-01: An evidence-read failure after target resolution exits 0 and leaves no trace in the written package (TRANSPORT-05/06, D30-05)

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1001-1044, 1088-1100`; `tests/test_demo1b_live_assessment_run.py:315-332`
**Issue:** `run_live_assessment` reads `acquisition_result["primary_reason"]` into the return dict
and then does nothing with it:
- `stage_exit_code` and `stage_refusal` are never set on an acquisition refusal;
- no known limitation is added;
- collection, evaluation and the package write go ahead as if the run had succeeded.

This applies to every provider `read_error`: 401/403/404/422/429, rate limit, a truncated tree,
a malformed body, `TransportRefused`, `ProviderFailure`. It also covers two cases that matter
especially:
- **D30-05's blob half.** `read_blob`'s `TARGET_REF_MOVED: blob ...` surfaces only inside the
  provider, so blob drift is swallowed here too.
- **A retention failure inside a provider.** `RetainingFetch` raises inside the provider, the
  provider's catch-all turns that into `ProviderFailure`, and the run exits 0 with a gap in the
  retained set. That breaks TRANSPORT-06.

Demonstrated (scratchpad `demos.py`, recorded corpus, socket-blocked):
```
D1 baseline      exit 0 stage None acq None                                    evidence_records 3
D1 rate_limited  exit 0 stage None acq EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE evidence_records 0
   known_limitations (both) ['LIVE_PACKAGE_NOT_PROMOTED', 'PLATFORM_ALERT_FLAG_MAY_BE_ABSENT']
   EMS-CTRL-009/022 condition codes identical in both packages (APPLICABILITY_UNRESOLVED, ...)
D7 retention failure at RESP-0006: exit 0, written True, retained RESP-0001..0005, 0007..0010
```
The rate-limited package differs from the successful one only in having zero evidence records.
On disk, "the API refused us" and "there is no evidence" are indistinguishable. That is exactly
the absence-reading TRANSPORT-05 forbids. The package is also the only durable artifact of a
one-run authorization that the first run consumes.

The test that claims this case,
`test_an_acquisition_failure_is_a_governed_stop_never_absence`, asserts only `"PASS" not in
outcomes` and `"FAIL" not in outcomes`. `demo1a_control_evaluators.STOP_OUTCOME` is
`"UNSUPPORTED"` for every result, so those assertions hold for any input. The test is vacuous. It
never checks `exit_code`, `stage_refusal` or `known_limitations`.

**Fix:**
```python
EXIT_ACQUISITION_REFUSED: Final[int] = 13
...
acquisition_primary_reason = acquisition_result["primary_reason"]
if acquisition_result["state"] == ACQUISITION_STATE_REFUSED:
    stage_exit_code = EXIT_ACQUISITION_REFUSED
    stage_refusal = acquisition_primary_reason
    reasons = "; ".join(acquisition_result["reasons"])
    known_limitations.append(_refusal_known_limitation(acquisition_primary_reason, reasons))
    # and carry the provider read_error text into the limitation detail
else:
    ...collect / evaluate as now...
```
Then make the test assert `result["exit_code"] == EXIT_ACQUISITION_REFUSED`, the
`stage_refusal`, and a known limitation naming the read error. Add one case for a blob sha drift
and one for a retention failure raised inside a provider.

### CR-02: The D30-11 earning test cannot detect a run that rewrites outcomes in place

**File:** `tests/test_demo1b_live_assessment_run.py:394-420` (exercising `src/hayes_verify/demo1b_evidence_acquisition.py:1026-1041`)
**Issue:** The spy stores the evaluator's own return object: `captured["result"] = outcome`. The
package's `control_results` are the same dict objects. If `run_live_assessment` mutates a result
after evaluation, the spy's copy mutates with it, so `package == spy` still holds. The independent
tally is computed from those same mutated dicts.

Two mutants demonstrate this, each surviving all 15 tests in the file:
- **E2** sets `_r['outcome'] = 'HUMAN_REVIEW_REQUIRED'` on every result after
  `control_results = evaluated_results`. It still writes a schema-valid package with exit 0.
- **E1** appends a condition code to every result.

This test is the only enforcing check the developer's D30-11 ruling names for exempting this
module from SEC-23-01's routing sweep. Because it passes on a module that does assign outcomes,
the exemption is currently unearned. This is not T-28-48's adversarial-test-code class: the
mutated code is the production module, and an in-place rewrite is an ordinary bug shape.
**Fix:** Snapshot the evaluator's answer before the run can touch it, and compare against the
snapshot:
```python
import copy
def _spy(**kwargs):
    outcome = real_evaluate(**kwargs)
    captured["result"] = copy.deepcopy(outcome)
    return outcome
```
Add a mutation self-check, in the style of the governance planted-source tests. Monkeypatch a
wrapper that rewrites one outcome in place, and assert the comparison goes red.

### CR-03: The platform provider's never-a-ref precondition is untested (mutants L6a and L6b survived)

**File:** `src/hayes_verify/demo1b_live_platform_evidence_provider.py:56-65`; `tests/test_demo1b_live_platform_evidence_provider.py` (no case)
**Issue:** Removing the length check (L6a) or the hex check (L6b) leaves all 142 demo1b tests
green. The repository provider has
`test_a_ref_name_or_short_sha_is_refused_at_construction`; the platform provider has no
equivalent. With either mutant, `LivePlatformEvidenceSource(commit_sha="main")` constructs.
`__call__` then issues the repository-metadata GET, a real network reach in Phase 31, before
`commit_url` refuses the ref. `LivePlatformEvidencePreconditionError` is a declared refusal with
no gate. Note also that `CAPABILITY_CONTROL_GATES` in this module (`:197-210`) omits it, while
the repository provider's gates list includes its own counterpart.
**Fix:** Add a test mirroring the repository provider's:
```python
def test_a_ref_name_or_short_sha_is_refused_at_construction() -> None:
    for bad_sha in ("main", "HEAD", double.COMMIT_SHA[:39], double.COMMIT_SHA.upper(), "g" * 40):
        fetch = double.RecordedFetch()
        with pytest.raises(provider.LivePlatformEvidencePreconditionError):
            provider.LivePlatformEvidenceSource(fetch=fetch, commit_sha=bad_sha)
        assert fetch.urls == []
```
Then add `("LivePlatformEvidencePreconditionError", "test_a_ref_name_or_short_sha_is_refused_at_construction")`
to the module's `CAPABILITY_CONTROL_GATES`.

### CR-04: A tree response that omits `truncated` is classified only by an untested branch (mutant T5a survived)

**File:** `src/hayes_verify/demo1b_github_transport.py:395`; `tests/test_demo1b_live_repository_evidence_provider.py:238-251`
**Issue:** `elif value.get("truncated") is not False` correctly treats a missing key as truncated.
Every test, however, sets `truncated: True` explicitly. Weakening the branch to `is True` survives
all 191 collected tests. Under that mutant, a tree listing with no `truncated` field is trusted
as complete. Every declared path it happens not to list then becomes a `missing_path`, which is
the absence-reading TRANSPORT-05 forbids, for a read-error class the prompt names.
**Fix:** Add a case that deletes the key:
```python
for entry in corpus["responses"]:
    if entry["url"] == transport.tree_url(tree_sha=double.TREE_SHA):
        del entry["body"]["truncated"]
...
assert result["read_error"] == "PaginationTruncated: tree truncated"
assert result["missing_paths"] == ()
```
Also add a `"truncated": "false"` (string) case.

### CR-05: A substitution-check weakening survives (mutant R3d)

**File:** `src/hayes_verify/demo1b_live_target_resolution.py:206-208`; `tests/test_demo1b_live_target_resolution.py:127-139`
**Issue:** Removing `or isinstance(observed_id, bool)` survives all 141 tests. The
`{"repo_id": True}` case is still refused under the mutant, but only because the synthetic
registration id is `999999999`, and `True == 999999999` is false. With a registration id of `1`,
which is legal (`repository_id > 0`), an API body carrying `"id": true` would pass
`TARGET_REPOSITORY_SUBSTITUTED`. The reach is narrow, but it is a surviving weakening of a
D30-10 refusal.
**Fix:** In the substitution scenarios, add a registry whose `repository_id` is `1` and drive the
`repo_id=True` body against it:
```python
registry_one = {_REGISTRY_KEY: m.LiveTargetRegistration("github.com", "oscarmackjr-twg", "RiskMVP", 1)}
fetch = RecordedFetch(overrides={transport.repository_url(): _repository_reply(repo_id=True)})
assert m.live_target_resolution(contract, registry=registry_one, fetch=fetch)["refusal"] == m.TARGET_REPOSITORY_SUBSTITUTED
```

## Warnings

### WR-01: Transport and parser exceptions escape the resolver and the run as raw exceptions, not a governed stop

**File:** `src/hayes_verify/demo1b_github_transport.py:310-323`; `src/hayes_verify/demo1b_evidence_acquisition.py:952-976`
**Issue:** `_urllib_open` catches only `HTTPError` and `URLError`. CPython's
`AbstractHTTPHandler.do_open` wraps only `h.request(...)` errors in `URLError`. Several errors
propagate raw, in both cases below:
- errors from `h.getresponse()`: `TimeoutError`, `http.client.RemoteDisconnected`,
  `ConnectionResetError`;
- errors from `response.read()` inside the `with` block: `IncompleteRead`, `TimeoutError`.

In the resolver these escape as-is, not as `LiveTargetResolutionUnavailableError`. That breaks
the module docstring's "a ... transport failure ... raises LiveTargetResolutionUnavailableError".
`run_live_assessment`'s `except` list then lets them out as well.

The same happens for four other exceptions:
- `AttributeError` from `read_commit` (WR-02);
- `LiveTargetResolutionPreconditionError`, from a bad registry (probe D5);
- `TransportPreconditionError`, from a bad clock inside `github_get`;
- any error from `resolve_head_commit`.

Demonstrated: probe D3 raised `AttributeError` after writing `RESP-0001..0002`, and raised
`TimeoutError`. In both cases no package was written. Under the one-run authorization, this
consumes the run with no governed record.
**Fix:** In `_urllib_open`, add `except (OSError, http.client.HTTPException) as exc: return
RawReply(None, (), b"", f"TransportFailure: {type(exc).__name__}")`. The import gate already
sanctions `urllib` for this module, so this needs `http.client` added to its row. Otherwise use
`except OSError` alone. In `run_live_assessment`, add a final `except Exception as exc` that
records `_refusal_known_limitation("RUN_UNCLASSIFIED_FAILURE", type(exc).__name__)` with a
named exit code and still writes the governed package.

### WR-02: `read_commit` is not total over a malformed body

**File:** `src/hayes_verify/demo1b_github_transport.py:380-381`
**Issue:** `tree.get("tree", {}).get("sha")` raises `AttributeError` when `commit.tree` is a
string, a list or a number. The docstring promises that bodies are classified as
`MalformedBody: ...`. The providers mask this as `ProviderFailure: AttributeError`; the resolver
and the run crash (probe D3).
**Fix:**
```python
commit_block = value.get("commit")
tree_block = commit_block.get("tree") if isinstance(commit_block, dict) else None
tree_sha = tree_block.get("sha") if isinstance(tree_block, dict) else None
```

### WR-03: Replay reads a `body_file` outside the retained set and does not bind or sequence artifacts

**File:** `src/hayes_verify/demo1b_retained_response_replay_provider.py:88-91, 114-116`
**Issue:** `body_file` is taken verbatim from the provenance JSON and joined onto
`root/retained_responses`. Probe D2 set `"body_file": "../../outside_secret.txt"` with a matching
`body_sha256`, and replay served that outside file as a `200` response. Three further gaps:
- **The artifact id is not bound to its file.** The record's `artifact_id` is never compared
  with its file stem. `RESP-0005.json` claiming `artifact_id: RESP-0001` is served as the first
  artifact (D2).
- **Gaps are not detected.** Contiguity (`RESP-0001..N`) is never checked.
- **A truncated set replays as success.** D6 dropped the last retained artifact; the replayed
  run then exited `0` (compounding CR-01), and only a byte comparison against the original
  package revealed the difference.

The writer confines paths carefully, but the reader does not mirror that confinement.
**Fix:** Require `body_file == f"{record['artifact_id']}.body"` and
`record["artifact_id"] == path.stem`, and refuse the whole set unless the sorted ids are exactly
`RESP-0001..RESP-{n:04d}`. Classify each violation as
`ReplayUnavailable: RetainedSetMalformed`.

### WR-04: Network reads happen before the local, network-free profile approval gate

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:952-958`
**Issue:** `require_resolved_live_target` issues 3 GETs through `RetainingFetch` before
`require_approved_profile` runs, and that check needs no network. An unapproved or mis-pinned
profile therefore reaches the live API, retains responses, and then refuses with exit 7. In
Phase 31 that consumes the one-run authorization on a condition knowable offline. The order is
the plan's design, not a developer ruling.
**Fix:** Call `require_approved_profile` before `RetainingFetch` is constructed, as an
`_immediate_refusal`-style stop that writes nothing and makes no fetch. Assert in a test that a
profile refusal leaves `fetch.urls == []`.

### WR-05: Registration shape is enforced only by an untested `isinstance`, and the entry is never checked against its key (mutant R2b survived)

**File:** `src/hayes_verify/demo1b_live_target_resolution.py:168-187`; `src/hayes_verify/demo1b_evidence_acquisition.py:878`
**Issue:** Removing the `isinstance(registration, LiveTargetRegistration)` check survives all 141
tests, so after the 30-07 annotation widening nothing pins the registration type. In addition:
- the registration's own `repository_host`, `repository_owner` and `repository_name` are never
  compared with the key they are stored under;
- the key's host is never compared with `demo1b_github_transport.REPOSITORY_HOST`.

A registry mapping the RiskMVP key to a registration naming another repository is accepted; only
`repository_id` is consulted.
**Fix:** Add a test that passes a tuple-shaped or duck-typed entry and expects
`LiveTargetResolutionPreconditionError`. In `_repository_is_registered`, also require
`registration[:3] == key`.

### WR-06: Partial records on a blob failure are not pinned (mutant P3b survived)

**File:** `src/hayes_verify/demo1b_live_repository_evidence_provider.py:181-183`; `tests/test_demo1b_live_repository_evidence_provider.py:207-217`
**Issue:** Every failure test uses the single path `("README.md",)`. At the moment the blob fails,
no record has been built yet, so a mutant that returns the records gathered so far with the
`read_error` set is indistinguishable from the real behaviour. All 143 tests stay green. The
docstring's "no partial records" promise is unenforced for the second and later blob.
**Fix:** Add a two-path case, `(".github/workflows/ci.yml", "README.md")`, where the second blob
(README) fails, and assert `records == ()` and `missing_paths == ()`.

### WR-07: The authenticated opener honours ambient proxy settings, contrary to "never reads the environment"

**File:** `src/hayes_verify/demo1b_github_transport.py:296`
**Issue:** `urllib.request.build_opener(_NoRedirectHandler)` installs the default `ProxyHandler`.
At import time, that handler reads `HTTPS_PROXY`/`https_proxy`/`NO_PROXY`, and on Windows it
also reads the Internet Settings registry. The Bearer token then travels through whatever proxy
the ambient environment names. On a managed Windows host with TLS inspection (this repo runs on
Windows 11 Enterprise), that proxy can read the token. The module docstring and TRANSPORT-04
claim that credential handling is independent of the environment. Nothing tests this.
**Fix:** `_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirectHandler)`.
Add a test asserting that every `ProxyHandler` in `_OPENER.handlers` has `proxies == {}`.

## Info

### IN-01: Dead `ARTIFACT_ID_PATTERN` in the writer, and a silent id overflow

**File:** `src/hayes_verify/demo1b_retained_response_writer.py:37, 196`
**Issue:**
- `ARTIFACT_ID_PATTERN` is defined but never used, and `retain_response` accepts any
  `artifact_id`.
- `RetainingFetch` would emit `RESP-10000` at call 10000, and replay's `RESP-[0-9]{4}` filter
  silently skips it.
- Replay's `_ARTIFACT_ID_PATTERN` gate names
  `test_an_exhausted_or_missing_retained_set_is_classified`, but that test never places a
  non-matching file.

**Fix:** In `retain_response`, validate `artifact_id` with `ARTIFACT_ID_PATTERN.fullmatch`, and
have `RetainingFetch` refuse past 9999. Add a planted `RESP-1.json` case to the replay test.

### IN-02: The redirect test does not prove the default handler is absent

**File:** `tests/test_demo1b_github_transport.py:401-405`
**Issue:** The test asserts only that `_NoRedirectHandler` is present and returns `None`. That
holds today, because `build_opener` skips the default `HTTPRedirectHandler` for a subclass, but
it is not asserted.
**Fix:** Assert `not any(type(h) is urllib.request.HTTPRedirectHandler for h in transport._OPENER.handlers)`,
reading the class by name so the test file imports no `urllib`.

### IN-03: The import row is exact at attribute level, not at capability level

**File:** `tests/test_demo1b_phase30_governance.py:123-183`
**Issue:** All 12 rows are exact, as shown in the Q3 answer above. Even so, `demo1a_run_entrypoint`
is imported whole to reach two pure hash helpers. That module carries the fixture run pipeline
and its writer, and `demo1a_git_reader` brings `subprocess` into the closure. The row cannot
express that transitive reach, so "no wider than the module's real reach" holds for attribute
names but not for capability.
**Fix:** None needed now. Record it as a known bound of the row.

### IN-04: The branch that skips non-blob tree entries is untested (mutant P4 survived)

**File:** `src/hayes_verify/demo1b_live_repository_evidence_provider.py:178`
**Issue:** Dropping `entry.get("type") != "blob"` survives. The effect is stricter, not weaker:
a submodule or tree at a declared path becomes a read error instead of a missing path. Still, the
branch that decides "missing" for non-blob entries has no test.
**Fix:** Add a tree entry of type `tree` at a declared path, and assert that path lands in
`missing_paths` with no blob fetch.

### IN-05: `missing_paths` derives from a tree listing that is not bound to its SHA

**File:** `src/hayes_verify/demo1b_live_repository_evidence_provider.py:168-179`
**Issue:** Each blob is hash-verified against its SHA. The tree listing's entries are not
recomputed against the tree SHA, so "path absent" rests on trusting the server's listing. This
is acceptable for a GitHub-trusted read, but it is not disclosed next to TRANSPORT-05.
**Fix:** Disclose it in the module docstring or in a known limitation.

---

_Reviewed: 2026-09-29T11:40:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
