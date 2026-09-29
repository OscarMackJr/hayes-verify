---
phase: 30-live-transport-proven-offline
fixed_at: 2026-09-29T12:24:54Z
review_path: .planning/phases/30-live-transport-proven-offline/30-REVIEW.md
iteration: 1
findings_in_scope: 12
fixed: 12
skipped: 0
held_for_developer: 0
status: all_fixed
---

# Phase 30: Code Review Fix Report

**Fixed at:** 2026-09-29T12:24:54Z
**Source review:** .planning/phases/30-live-transport-proven-offline/30-REVIEW.md
**Iteration:** 1
**Base:** HEAD 59804e8587 (porcelain 265). **After the fixes:** HEAD 6e1656edb9, 12 commits.

**Summary:**
- Findings in scope: 12 (CR-01..CR-05, WR-01..WR-07). Info findings are listed at the end only.
- Fixed: 12
- Skipped: 0
- Held for the developer: 0. No existing assertion's expected value was changed or loosened.
  The only edits to existing tests make them stricter: CR-01 adds assertions to test 6, and
  CR-02 makes the spy deep-copy and adds one assertion.

**Status labels.** "fixed" means the change adds tests only. "fixed: requires human
verification" means the change alters production behaviour: refusal logic, exception
handling, or call ordering. Those passed syntax checks, the named tests and the mutant
re-runs, but a developer should confirm the logic.

## Fixed Issues

### CR-01: An evidence-read failure after target resolution exits 0 and leaves no trace

**Files modified:** `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** 5e3c8c55cf
**Status:** fixed: requires human verification
**Applied fix:** `run_live_assessment` now treats an acquisition refusal
(`ACQUISITION_STATE_REFUSED`) as a governed stop:
- It gets a new exit code, `EXIT_ACQUISITION_REFUSED = 13`.
- `stage_refusal` is set to the chain's primary code. That is one of the existing
  acquisition codes, for example `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`.
- A known limitation is recorded in the frozen `known_limitation` shape. Its
  `limitation_code` is the primary code, and its statement names every failing chain code and
  each provider's own classified `read_error`. The provider envelopes are captured by a small
  pass-through seam wrapper.
- Collection and evaluation are skipped, exactly as they are for a target refusal. The
  governed package is still written, with `control_results == []` and
  `NO_CONTROL_RESOLVED`.

The frozen schema admits all of this: `limitation_code` is a `condition_code`
(`^[A-Z][A-Z0-9_]{2,63}$`), and no schema file was touched.

**Named tests.** There is one per failure class the reviewer probed. Each asserts:
- `exit_code == 13` and `!= clean` run's `0`;
- the stage refusal;
- a limitation that names the read error;
- a package whose `known_limitations` and `control_results` differ from a clean run's. The
  clean run is a module-scoped fixture.

The tests:
- rate limit (403 + `X-RateLimit-Remaining: 0` on the README blob; 429 on the CI blob):
  `test_an_acquisition_rate_limit_is_a_governed_stop_with_its_own_exit_code`
- 403 / 404: `test_an_acquisition_forbidden_or_not_found_read_is_a_governed_stop_with_its_own_exit_code`
- truncated tree: `test_an_acquisition_truncated_tree_is_a_governed_stop_with_its_own_exit_code`
- blob sha drift and blob content-hash drift (D30-05's blob half):
  `test_an_acquisition_blob_sha_drift_is_a_governed_stop_with_its_own_exit_code`
- retention failure inside a provider (at RESP-0006):
  `test_an_acquisition_retention_failure_is_a_governed_stop_with_its_own_exit_code`

The vacuous `test_an_acquisition_failure_is_a_governed_stop_never_absence` keeps every
original assertion. It gains strict assertions on the exit code, the stage refusal and the
limitation.

**Forced-assertion check:** no existing test asserted exit 0 on an acquisition-failure path.
Test 6 asserted no exit code at all, and the redaction sweep asserts none either. So nothing
had to be held. `EXIT_ACQUISITION_REFUSED` is gated in `RUN_CAPABILITY_CONTROL_GATES`.

### CR-02: The D30-11 earning test cannot detect a run that rewrites outcomes in place

**Files modified:** `tests/test_demo1b_live_assessment_run.py`
**Commit:** b2ef6ac8e4
**Status:** fixed
**Applied fix:**
- The spy in `test_the_run_assigns_no_outcome_of_its_own` now stores
  `copy.deepcopy(outcome)`, and the test asserts `_outcome_divergences(result, spy_result) == []`.
- New positive control, `test_the_earning_test_goes_red_on_an_in_place_outcome_rewrite`. It
  plants an in-place outcome rewrite (E2's shape) and an appended condition code (E1's shape)
  through `_split_conditions`. It proves the snapshot comparison goes red while an aliasing
  spy, the pre-fix shape, sees nothing.
- Mutants **E1 and E2 are now KILLED** by `test_the_run_assigns_no_outcome_of_its_own`.

### CR-03: The platform provider's never-a-ref precondition is untested

**Files modified:** `tests/test_demo1b_live_platform_evidence_provider.py`, `src/hayes_verify/demo1b_live_platform_evidence_provider.py` (gate tuple only)
**Commit:** e374c08bf0
**Status:** fixed
**Applied fix:**
- Added `test_a_ref_name_or_short_sha_is_refused_at_construction`. It covers `main`, `HEAD`,
  a 39-char sha, a 41-char sha, an upper-case sha, `g`*40 and `None`. Each is refused with
  `fetch.urls == []`.
- Added `("LivePlatformEvidencePreconditionError", ...)` to the module's
  `CAPABILITY_CONTROL_GATES`.
- Mutants **L6a and L6b are KILLED**.

### CR-04: A tree response that omits `truncated` is classified only by an untested branch

**Files modified:** `tests/test_demo1b_live_repository_evidence_provider.py`
**Commit:** 9fb45f9c7b
**Status:** fixed
**Applied fix:**
- Added `test_acquisition_incomplete_tree_without_a_boolean_false_truncated_is_a_read_error`.
  It covers four tree bodies: key absent, `"false"` (a string), `null` and `0`. README is
  removed from the listing.
- Each yields `PaginationTruncated: tree truncated`, with `missing_paths == ()`,
  `records == ()` and no blob fetch.
- Mutant **T5a is KILLED**.

### CR-05: A substitution-check weakening survives (mutant R3d)

**Files modified:** `tests/test_demo1b_live_target_resolution.py`
**Commit:** e74eb72325
**Status:** fixed
**Applied fix:** Added `test_a_bool_repository_id_is_substituted_even_when_the_registered_id_is_one`,
run against a registration whose `repository_id` is 1:
- a body with integer `id: 1` resolves (the positive control);
- a body with `"id": true` refuses `TARGET_REPOSITORY_SUBSTITUTED` after only the repository GET.

Mutant **R3d is KILLED**.

### WR-01: Transport and parser exceptions escape the resolver and the run as raw exceptions

**Files modified:** `src/hayes_verify/demo1b_github_transport.py`, `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_github_transport.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** afdcce3b1f
**Status:** fixed: requires human verification
**Applied fix:**

In the transport, `github_get` wraps the opener call. Any exception becomes
`RawReply(error="ResponseFailure: <TypeName>")`. The type name is recorded, never the
message, and nothing is retried. It then classifies as
`TransportFailure: ResponseFailure: <TypeName>`. This is adapted from the reviewer's
suggestion, which was to add handlers inside `_urllib_open`. The existing
`test_the_urllib_call_site_is_single_and_catches_http_error_before_url_error` pins that try's
handler list to exactly `[HTTPError, URLError]`, and adding a third handler would have forced
an assertion change. The wrapper therefore sits one level up, and no `http` import is added.

In the run:
- a `resolve_head_commit` failure is an immediate classified refusal, before any fetch;
- a last-resort `except Exception` follows the resolver/profile handlers;
- a catch-all surrounds acquisition, collection and evaluation;
- a catch-all surrounds the package write.

Each records `RUN_UNCLASSIFIED_FAILURE` with `EXIT_RUN_FAILED = 14`, names the exception type,
and still writes the governed package where it can. Precondition errors from a malformed
registry or a bad transport clock are covered by these catch-alls, so no new attribute is read
from `demo1b_live_target_resolution`. The governance import row is unchanged. The E1/E2 mutant
anchor line is kept byte-identical at its original indentation.

Tests:
- `test_a_response_side_exception_is_a_classified_transport_failure_never_a_raise` covers
  `TimeoutError` and `ConnectionResetError` (the base of `RemoteDisconnected`) from `open`,
  `IncompleteRead`-like and `TimeoutError` from `read()`, and an injected opener.
- `test_an_unclassified_failure_is_a_governed_stop_never_a_crash` covers a raising fetch,
  tuple and non-mapping registries (probe D5), a bad transport clock, a malformed commit body
  (probe D3), an opener timeout, and an evaluation-stage failure. Each ends in a written,
  schema-valid package with a non-zero exit code.

### WR-02: `read_commit` is not total over a malformed body

**Files modified:** `src/hayes_verify/demo1b_github_transport.py`, `tests/test_demo1b_github_transport.py`
**Commit:** 17ac4d2100
**Status:** fixed: requires human verification
**Applied fix:** `read_commit` reads `commit` and `commit.tree` only when each is an object,
following the reviewer's shape. The T11/T12 mutant anchors are preserved. Added
`test_read_commit_is_total_over_a_malformed_commit_or_tree_block`, which covers six malformed
shapes plus the recorded positive control.

### WR-03: Replay reads a `body_file` outside the retained set and does not bind or sequence artifacts

**Files modified:** `src/hayes_verify/demo1b_retained_response_replay_provider.py`, `tests/test_demo1b_retained_response_replay_provider.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** e99f4b04ee
**Status:** fixed: requires human verification
**Applied fix:**

New checks:
- `_record_is_bound_to_its_file` requires `artifact_id == path.stem` and `body_file` exactly
  equal to the bare name `f"{artifact_id}.body"` (P30-H14(e)).
- The loaded set must be exactly `RESP-0001..RESP-n`.
- Any violation refuses the whole set as `ReplayUnavailable: RetainedSetMalformed`. It is
  raised and classified inside `_ensure_loaded`, and never propagated.

A dropped last artifact leaves the set contiguous, so the sequence check cannot see it. It is
refused through CR-01 instead: the replayed run's last read is `ReplayExhausted`, so the run
exits `EXIT_ACQUISITION_REFUSED` and its package differs from the original.

Tests:
- `test_a_retained_set_not_bound_to_its_files_or_not_contiguous_is_refused` covers probe D2's
  escaping `body_file` with a matching digest, another artifact's body, a renamed artifact, a
  gap, and a non-object record, with an intact positive control.
- `test_a_replay_of_a_retained_set_missing_its_last_artifact_is_refused` covers probe D6.

### WR-04: Network reads happen before the local, network-free profile approval gate

**Files modified:** `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** 789561a6e4
**Status:** fixed: requires human verification
**Applied fix:** The seam order allowed this without changing any assertion: no existing test
exercised a profile refusal in the run. `require_approved_profile` now runs before
`require_resolved_live_target`, inside the same `try`. The handlers, exit codes and the
governed package are unchanged, so a profile refusal still writes its governed package but
now makes no GET. Added `test_a_profile_refusal_is_reached_before_any_fetch`. It asserts
`EXIT_PROFILE_REFUSED`, `fetch.urls == []`, nothing retained and no `retained_responses/`
directory.

### WR-05: Registration shape is enforced only by an untested `isinstance`

**Files modified:** `src/hayes_verify/demo1b_live_target_resolution.py`, `tests/test_demo1b_live_target_resolution.py`
**Commit:** 1914b270e6
**Status:** fixed: requires human verification
**Applied fix:**
- `_repository_is_registered` now also requires the registration's own
  `(repository_host, repository_owner, repository_name)` to equal its key. Otherwise it
  raises `LiveTargetResolutionPreconditionError`.
- The key's host is not separately compared with `REPOSITORY_HOST`. The key comes from the
  contract, whose schema pins the host.
- Added `test_a_registry_entry_that_is_not_its_own_keys_registration_is_a_precondition_error`.
  It covers a bare tuple, a look-alike namedtuple, and another owner, name or host, each
  refused before any fetch.
- Mutant **R2b is KILLED**.

### WR-06: Partial records on a blob failure are not pinned

**Files modified:** `tests/test_demo1b_live_repository_evidence_provider.py`
**Commit:** 8ca9f6193b
**Status:** fixed
**Applied fix:** Added `test_a_later_blob_failure_keeps_no_partial_records_and_no_missing_paths`.
The declared paths are `.github/workflows/ci.yml`, `MISSING.md` and `README.md`. One blob is
read cleanly and one path is noted absent before README fails, with a 429 in one case and a
404 in the other. The test asserts `records == ()` and `missing_paths == ()`. Mutant **P3b is
KILLED**.

### WR-07: The authenticated opener honours ambient proxy settings

**Files modified:** `src/hayes_verify/demo1b_github_transport.py`, `tests/test_demo1b_github_transport.py`
**Commit:** 6e1656edb9
**Status:** fixed: requires human verification
**Applied fix:** `_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirectHandler)`.

What was measured: CPython's `OpenerDirector.add_handler` does not register a handler that
has no `<scheme>_open` hook, so an empty `ProxyHandler` is never added to `.handlers`. Its
presence still suppresses the default `ProxyHandler`, and the built opener carries no proxy
handler at all. The reviewer's suggested assertion, "every `ProxyHandler` in `.handlers` has
`proxies == {}`", would therefore be vacuous: there are none.

`test_the_opener_never_uses_an_ambient_proxy` instead makes three checks:
- An AST check that `_OPENER`'s `ProxyHandler` argument is exactly an empty dict. Planted
  positive controls cover the default construction and a non-empty mapping.
- A check that the built opener holds no `ProxyHandler`.
- A check that it holds no `https_proxy_open` hook.

The test file imports no `urllib` (D30-07).

## Mutant re-runs (the reviewer's `mutants.py` and `mutrun.py`, unchanged)

The full set of 66 was re-run with the per-module test files, as in the review. The result:
**65 KILLED, 1 SURVIVED, 0 apply errors.** The survivor is **P4**
(`P4_non_blob_entry_read exit=0 SURVIVED | | 17 passed in 0.24s`). It is intentionally left
surviving: the review classifies it as stricter, not weaker, and it is IN-04, which is out of
this run's `critical_warning` scope.

Verbatim lines for the named mutants, from `scratchpad/results_all_fix/summary.txt`:
```
E1_run_rewrites_outcomes_in_place exit=1 KILLED | FAILED tests/test_demo1b_live_assessment_run.py::test_the_run_assigns_no_outcome_of_its_own  | 1 failed, 23 passed in 129.00s (0:02:08)
E2_run_rewrites_outcome_value_in_place exit=1 KILLED | FAILED tests/test_demo1b_live_assessment_run.py::test_the_run_assigns_no_outcome_of_its_own  | 1 failed, 23 passed in 125.16s (0:02:05)
L6a_short_sha_accepted exit=1 KILLED | FAILED tests/test_demo1b_live_platform_evidence_provider.py::test_a_ref_name_or_short_sha_is_refused_at_construction  | 1 failed, 14 passed in 0.30s
L6b_non_hex_sha_accepted exit=1 KILLED | FAILED tests/test_demo1b_live_platform_evidence_provider.py::test_a_ref_name_or_short_sha_is_refused_at_construction  | 1 failed, 14 passed in 0.32s
T5a_truncated_missing_key_admitted exit=1 KILLED | FAILED tests/test_demo1b_live_repository_evidence_provider.py::test_acquisition_incomplete_tree_without_a_boolean_false_truncated_is_a_read_error  | 1 failed, 70 passed in 0.38s
R3d_id_bool_exclusion_removed exit=1 KILLED | FAILED tests/test_demo1b_live_target_resolution.py::test_a_bool_repository_id_is_substituted_even_when_the_registered_id_is_one  | 1 failed, 14 passed in 0.25s
R2b_registration_type_check_removed exit=1 KILLED | FAILED tests/test_demo1b_live_target_resolution.py::test_a_registry_entry_that_is_not_its_own_keys_registration_is_a_precondition_error  | 1 failed, 14 passed in 0.14s
P3b_blob_error_keeps_partial_records exit=1 KILLED | FAILED tests/test_demo1b_live_repository_evidence_provider.py::test_a_later_blob_failure_keeps_no_partial_records_and_no_missing_paths  | 1 failed, 16 passed in 0.18s
P4_non_blob_entry_read exit=0 SURVIVED |  | 17 passed in 0.24s
```

## Final runs (one pytest process at a time, each with `-p tests.aa4_suite_netblock`)

These are the final summary lines, verbatim, from `scratchpad/fix_final/status.log`:
```
demo1b_all exit=0 :: 293 passed in 158.77s (0:02:38)
profile_boundaries exit=0 :: 23 passed in 2.51s
phase_governance exit=0 :: 8 passed in 0.79s
aa4_offline exit=0 :: 28 passed in 0.64s
line_length exit=0 :: 8 passed in 6.45s
certification exit=0 :: 17 passed in 6.32s
```
- `demo1b_all` is every `tests/test_demo1b_*.py`.
- `aa4_offline` is `tests/test_aa4_suite_offline.py`.
- `line_length` is `tests/test_lint_line_length_regression.py`.

`tests/test_demo1a_profile_boundaries.py` passed 23. Its bytes are unchanged since 59804e8587,
so SEC-23-01 stays pinned at `len(outside) == 43` (`:1084`) and
`len(_OUTSIDE_GLOB_ROUTING_EXEMPTIONS) == 9` (`:1045`).

Ruff reports "All checks passed!" on every edited file; only the edited files were linted. No
CR byte was found in any of the 11 edited files, in the working tree or in the HEAD blobs.

The P30-H9 frozen-bytes checks gave:
- `EXIT=0` for the demo1a check;
- exactly `tests/test_demo1a_profile_boundaries.py` for the `test_demo1a_*` name list;
- `EXIT=0` for the demo1b contract schemas and fixtures against 9674daa5e1;
- `EXIT=0` for the Phase 29 file list.

The recorded corpus, `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` and
`tests/test_demo1a_profile_boundaries.py` are unchanged since 59804e8587 (`EXIT=0`). No
`src/hayes_verify` module was added, and no schema or fixture was edited.

## Deviations from the fixer workflow (disclosed)

- **No separate git worktree.** The work was done directly in the main tree, on
  `planning/aa4-d8-milestone`. The developer's constraints are measured on this tree
  (porcelain 265 → 266), and the venv binding (T-1-28) points at this tree's `src`. A
  `/tmp` worktree would either lack `.venv` or test the wrong checkout. Therefore no sentinel
  or temp branch was created, and none is left behind.
- **Commits.** Commits used `git add -- <explicit paths>` and `git commit`, not
  `gsd-sdk query commit`. Three findings shared a test file with a later finding: CR-01/CR-02,
  CR-04/WR-06 and CR-05/WR-05. Each commit was kept atomic by staging a scratchpad-built blob
  (`git hash-object -w` plus `git update-index --cacheinfo`) that holds only that finding's
  hunks. No banned git verb was used, and no hunk was reverted in the working tree.
- **Hook.** The repository's PostToolUse sweep flagged the banned token `run_evaluation` in a
  `tmp_path` sub-directory name in a WR-01 draft. It was renamed to `run_late_stage` before
  commit. An added-line sweep for all five banned tokens across the 11 files returns 0.

## Info findings (out of scope for `critical_warning`, listed only)

- **IN-01:** the writer's `ARTIFACT_ID_PATTERN` is dead code, and `RetainingFetch` would
  overflow silently at `RESP-10000`.
- **IN-02:** the redirect test does not prove that the default `HTTPRedirectHandler` is absent.
- **IN-03:** the `demo1b_evidence_acquisition.py` import row is exact at the attribute level,
  not at the capability level.
- **IN-04:** the branch that skips non-blob tree entries is untested. Mutant P4 survives and is
  disclosed above.
- **IN-05:** `missing_paths` rests on a tree listing that is not bound to its SHA, and this is
  not disclosed next to TRANSPORT-05.

---

_Fixed: 2026-09-29T12:24:54Z_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 1_
