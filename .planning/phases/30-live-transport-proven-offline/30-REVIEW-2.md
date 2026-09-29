---
phase: 30-live-transport-proven-offline
reviewed: 2026-09-29T13:20:20Z
depth: standard
round: 2
verifies: .planning/phases/30-live-transport-proven-offline/30-REVIEW-FIX.md
diff_base: 59804e8587
files_reviewed: 11
files_reviewed_list:
  - src/hayes_verify/demo1b_evidence_acquisition.py
  - src/hayes_verify/demo1b_github_transport.py
  - src/hayes_verify/demo1b_live_platform_evidence_provider.py
  - src/hayes_verify/demo1b_live_target_resolution.py
  - src/hayes_verify/demo1b_retained_response_replay_provider.py
  - tests/test_demo1b_github_transport.py
  - tests/test_demo1b_live_assessment_run.py
  - tests/test_demo1b_live_platform_evidence_provider.py
  - tests/test_demo1b_live_repository_evidence_provider.py
  - tests/test_demo1b_live_target_resolution.py
  - tests/test_demo1b_retained_response_replay_provider.py
findings:
  critical: 0
  warning: 2
  info: 3
  total: 5
status: issues_found
---

# Phase 30: Code Review Report, Round 2 (verification only)

**Reviewed:** 2026-09-29T13:20:20Z
**Depth:** standard, plus a re-run of round 1's probes and surviving mutants, and 12 new
fix-mutants (F1-F12)
**Files Reviewed:** 11, the `git diff --name-only 59804e8587 HEAD` surface without the fix report
**Status:** issues_found

## Summary

This round verifies the 12 fix commits (5e3c8c55cf..6e1656edb9) against round 1's findings. I did
not look for new bypass classes. The accepted residual T-28-48 applies.

**Verdict.**
- All five Critical findings are CLOSED.
- Of the seven Warnings, six are CLOSED and WR-01 is PARTIAL.
- There is no Critical regression, and no legitimate use is refused:
  - A clean recorded run still exits 0 with 21 `UNSUPPORTED`.
  - Replay of that run is still byte-identical.
  - `tests/test_demo1b_*.py` plus `tests/test_demo1a_profile_boundaries.py` passed: 316 tests,
    pytest exit 0.

**Two Warnings remain, both about the new `EXIT_RUN_FAILED` catch-all:**
- It never turns a failure into exit 0. But three post-acquisition exception sites sit outside
  every catch-all. Each one crashes after all 10 GETs and writes no package (R2-WR-01).
- The write-stage catch-all's non-zero exit is not pinned by any test. Mutant F6, which makes it
  exit 0, survives all 24 run tests (R2-WR-02).

**How the evidence was produced.**
- Every probe and mutant ran from the scratchpad with `./.venv/Scripts/python.exe -B`, under an
  in-process socket block or `-p tests.aa4_suite_netblock`.
- Only one Python process ran at a time.
- Porcelain was 265 before and after, and no repo file was modified.

**Scratchpad artifacts:**
- `demos.py`, unchanged from round 1.
- `r2v_probe.py` and `r2v_probe2.py`, new probes.
- `r2v_mutrun.py` and `r2v_runall.sh`. These reuse round 1's `mutants.py` and `mutrun.apply`
  unchanged, and add the F-mutants.
- `r2v_results/summary.txt` and `r2v_suite.log`, the results.

## Q1: Round-1 finding dispositions

### Probe re-runs (`demos.py`, unchanged)

| Probe | Round 1 | Round 2 (fixed code) |
|---|---|---|
| D1 rate-limited README blob | exit 0, no trace | exit 13, stage `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`, extra known limitation, `control_results` 0 vs 21 |
| D2 `body_file: ../../outside_secret.txt` | served as 200 | `ReplayUnavailable: RetainedSetMalformed` |
| D2 `RESP-0005.json` claiming `RESP-0001` | served | `ReplayUnavailable: RetainedSetMalformed` |
| D3 malformed commit body | `AttributeError` escaped, no package | exit 11 `TARGET_RESOLUTION_UNAVAILABLE`, package written |
| D3 raising fetch (`TimeoutError`) | escaped | exit 14 `RUN_UNCLASSIFIED_FAILURE`, package written |
| D5 tuple registry entry / list registry | `LiveTargetResolutionPreconditionError` escaped | exit 14 / exit 14 |
| D6 replay with last artifact dropped | exit 0 | exit 13 `EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE`, package bytes differ |
| D7 retention failure at RESP-0006 | exit 0 | exit 13, statement names `ProviderFailure: RetainedWriteRefusedError` |

There is no D4. Round 1 ran D1-D3 and D5-D7.

### Surviving-mutant re-runs

Round 1's 9 survivors were re-run. The seven module mutants ran against all nine demo1b test
files; E1 and E2 ran against the run file only.

| Mutant | Round 1 | Round 2 | Killing test |
|---|---|---|---|
| R2b | SURVIVED | KILLED | `test_a_registry_entry_that_is_not_its_own_keys_registration_is_a_precondition_error` (+ `test_an_unclassified_failure_is_a_governed_stop_never_a_crash`) |
| R3d | SURVIVED | KILLED | `test_a_bool_repository_id_is_substituted_even_when_the_registered_id_is_one` |
| T5a | SURVIVED | KILLED | `test_acquisition_incomplete_tree_without_a_boolean_false_truncated_is_a_read_error` |
| P3b | SURVIVED | KILLED | `test_a_later_blob_failure_keeps_no_partial_records_and_no_missing_paths` |
| L6a / L6b | SURVIVED | KILLED | `test_a_ref_name_or_short_sha_is_refused_at_construction` (platform) |
| E1 / E2 | SURVIVED | KILLED | `test_the_run_assigns_no_outcome_of_its_own` |
| P4 | SURVIVED | SURVIVED (146 passed) | none. This is IN-04, stricter rather than weaker, and outside the fix scope. |

### Dispositions

| Finding | Disposition | Evidence |
|---|---|---|
| CR-01 | **CLOSED** | D1, D6, D7 and 13 failure classes in `r2v_probe.py cr01` (see Q2). F2 (refusal ignored), F3 (exit left 0) and F12 (read error dropped from the limitation) each fail 6-7 tests. The formerly vacuous test now asserts exit, stage and limitation. |
| CR-02 | **CLOSED** | E1 and E2 are killed. The positive control proves that the aliasing spy sees nothing and the snapshot goes red. |
| CR-03 | **CLOSED** | L6a and L6b are killed, and the gate tuple entry was added. |
| CR-04 | **CLOSED** | T5a is killed. The test covers the key being absent, `"false"`, `null` and `0`. |
| CR-05 | **CLOSED** | R3d is killed, with the `id: 1` positive control present. |
| WR-01 | **PARTIAL** | D3 and D5 are now governed. F4, F5 and F7 are each killed. Exceptions at `demo1b_evidence_acquisition.py:1130`, `:1135` and `:1137` still escape after all GETs (R2-WR-01). The write catch-all's exit is unpinned (R2-WR-02). |
| WR-02 | **CLOSED** | F11 (the pre-fix shape) is killed by `test_read_commit_is_total_over_a_malformed_commit_or_tree_block`. The D3 malformed commit now gives exit 11 with a package. |
| WR-03 | **CLOSED** | D2's traversal and its stem mismatch are refused. F9 (binding removed) and F10 (contiguity removed) are each killed. D6 is refused through CR-01. |
| WR-04 | **CLOSED** | F1 (order reverted) is killed by `test_a_profile_refusal_is_reached_before_any_fetch`, which asserts `fetch.urls == []`. |
| WR-05 | **CLOSED** | R2b and F8 (key binding removed) are killed. The host-vs-`REPOSITORY_HOST` omission is justified by the contract schema pin. |
| WR-06 | **CLOSED** | P3b is killed. |
| WR-07 | **CLOSED** (the test is adequate only through its AST half; see Q4 and R2-IN-01) | `r2v_probe.py proxy`: with `https_proxy` set, the fixed construction has no `ProxyHandler` and the default construction has one. |

## Q2: CR-01 and the `EXIT_RUN_FAILED` catch-all

**Q2a: Does every acquisition failure class differ from a clean run in exit code and package,
using only schema fields? Yes.**

The clean run gives exit 0 and a package with:
- known limitations `[LIVE_PACKAGE_NOT_PROMOTED, PLATFORM_ALERT_FLAG_MAY_BE_ABSENT]`;
- 21 `control_results`;
- 3 `evidence_records`.

These classes were probed (`r2v_probe.py cr01`), and each exited 13 with `written=True` and
`live_assessment_package_problems == 0`:
- 401, 403, 403 with `X-RateLimit-Remaining: 0`, 404, 422, 429 and 500;
- `URLError`, a truncated tree and a malformed body;
- a platform-side 429 on the last GET.

The committed tests add blob sha drift, blob content-hash drift and a retention failure. Replay
exhaustion (D6) is also covered.

Each of these packages:
- carries a third known limitation whose `limitation_code` is the chain's primary code. Every
  such code matches `^[A-Z][A-Z0-9_]{2,63}$`; the longest is 40 characters;
- has a statement naming the provider's classified `read_error`;
- has `control_results == []`, `evidence_records == []` and zeroed `per_state_counts`.

**A caveat on `run_status`.** It is `NO_CONTROL_RESOLVED` in both the clean package and the
refused one. The difference is carried by `known_limitations`, `control_results`,
`per_state_counts` and `evidence_records`, not by `run_status`. All of those fields are
schema-admitted.

`primary_reason` is non-`None` exactly when the state is `REFUSED`
(`demo1b_evidence_acquisition.py:582-586`). So `str(acquisition_primary_reason)` at `:1114` can
never produce `"None"`.

**Q2b: Is `EXIT_RUN_FAILED` fail-safe? Partly.**

*It never turns a failure into exit 0.* Every catch-all sets a non-zero code:
- `:959` returns 14 immediately;
- `:999` and `:1086-1091` set `stage_exit_code = 14`;
- `:1188-1191` sets `seal_exit_code = 14`.

`exit_code` at `:1193` takes the stage code whenever it is non-zero.

Probed:

| Case | Exit | Package written |
|---|---|---|
| `acquire_live_evidence` raises | 14 | yes |
| the evaluator raises | 14 | yes |
| the fetch raises | 14 | yes |
| `write_live_package` raises `RuntimeError` | 14 | no (correct: the write is what failed) |

*It does not always write a package where it can.* The `else:` success tail (`:1127-1132`), the
package assembly (`:1134-1175`) and the finish clock (`:1137`) all lie outside every catch-all.
See R2-WR-01.

*The fail-safe property of the write catch-all is not enforced by a test.* See R2-WR-02.

The `resolve_head_commit` failure path at `:958-961` writes nothing. That is acceptable: it runs
before any fetch, and the package needs `hayes_commit`.

## Q3: Regressions

- **No existing check was broken or made vacuous.**
  - The 316-test run is green.
  - `test_the_urllib_call_site_is_single_and_catches_http_error_before_url_error` still pins
    `_urllib_open`'s handler list, because the WR-01 wrapper sits in `github_get`.
  - `test_an_unstubbed_fetch_is_refused_by_the_netblock` still expects
    `URLError: NetworkAccessBlockedError`. `NetworkAccessBlockedError` is an `OSError`, so urllib
    wraps it before the new catch-all can see it. The netblock signal is unchanged.
  - The E1/E2 anchor line is byte-identical at `:1129`.
- **No legitimate use is refused.**
  - A clean recorded run gives exit 0, 21 results, all `UNSUPPORTED`.
  - Replay of it gives exit 0, and `package.json` is byte-identical (`r2v_probe.py replay`).
- **No new check fails open on its own input.**
  - `_record_is_bound_to_its_file` needs exact equality with a stem that already matched
    `RESP-[0-9]{4}`.
  - A non-dict record, or any load exception, is classified inside `_ensure_loaded`.
  - `_envelope_keeping_seam` only adds detail. The exit-13 decision comes from the chain's
    `state`, not from the envelopes.
  - The WR-05 tuple comparison runs after the `isinstance` pin.
  - The `github_get` catch-all maps every exception to a non-success classification.
- **Behaviour change, not a regression.** A retained set with a retention gap (the D7 shape) now
  replays as exit 11, because the whole set is refused by WR-03. Before the fix it replayed as a
  shifted set. This is correct.

## Q4: Disclosed departures

**WR-07: is the source-inspection test adequate? Yes for the regression it targets, but the
runtime half is vacuous on this host.**

The fixer's measurement is right: an empty `ProxyHandler` registers no `<scheme>_open` hook, so it
is never retained.

The AST check `_proxy_handler_is_explicitly_empty` is load-bearing, and its three planted controls
cover the realistic regressions:
- dropping the handler;
- `ProxyHandler()`;
- a non-empty mapping.

The two runtime assertions, however, pass even for the vulnerable default construction on a host
with no proxy configured. `r2v_probe.py proxy` measured this: with the environment clean,
`build_opener(_NoRedirectHandler)` has no `ProxyHandler` and `getproxies()` returns `{}`. See
R2-IN-01.

**WR-01: is `github_get` placement equivalent to `_urllib_open` placement? Yes, and its coverage
is a strict superset.**
- `_urllib_open` has exactly one caller, `github_get:262`.
- The wrapper catches everything `_urllib_open` could raise: from `getresponse()`, from `read()`
  inside the `with`, from `exc.read()` inside the `HTTPError` handler, and from `__exit__`.
- It also covers injected openers.
- It records only `type(exc).__name__`. The runtime test plants the token in the exception
  message and asserts it is absent from the response.
- F7 (catch removed) is killed by 2 tests.

The only gap is that the AST no-`str(exc)` sweep inspects `_urllib_open` alone, not the new
handler. The runtime token test covers this, so it is noted rather than raised as a finding.

## Warnings

### R2-WR-01: Exceptions after acquisition but before the write still escape, after every GET, with no package (WR-01 PARTIAL)

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1127-1137`
**Issue:** The WR-01 comment at `:1009-1010` says "everything after resolution runs inside one
catch-all". Three code sections sit outside it:
- the success tail `_split_conditions(control_results, evaluated["unresolved_conditions"])`
  (`:1130`);
- `run_status_of` (`:1135`);
- the run's own finish `clock()` (`:1137`).

The package assembly at `:1150-1175` is also outside it. `r2v_probe2.py` demonstrated three
escapes:
```
split_keyerror: RAISED KeyError; GETs retained=10; package written=False
run_status_raises: RAISED ValueError; GETs retained=10; package written=False
finish_clock_raises: RAISED RuntimeError; GETs retained=10; package written=False
```
Each escape comes after all 10 live GETs. Under the one-run authorization it would consume the run
with no governed record. That is the exact outcome WR-01 and `EXIT_RUN_FAILED`'s own comment at
`:644-646` say cannot happen.

A malformed (non-raising) finish instant is handled at `:1138`. A raising clock is not. The
docstring says this clock may be the same callable as the transport's.

The faults above were planted in dependencies, the same way the fixer's own evaluation-stage case
works. The outcome is fail-loud, not fail-open, which is why this is a Warning.

A start `clock()` that raises (`:935`) and a non-dict `profile` (the `_authority_binding_of`
`AttributeError`) also escape. Both happen before any fetch, so they consume nothing.

**Fix:** Move `:1127-1132` inside the late `try`. Then wrap the finish clock and the package
assembly: on an exception, set `stage_exit_code = EXIT_RUN_FAILED` and
`stage_refusal = RUN_UNCLASSIFIED_FAILURE`, append the limitation, and fall back to empty
`control_results`/`evidence_records` so a governed package is still written. For example:
```python
try:
    finished_at_utc = _valid_instant(clock())
except Exception as exc:  # noqa: BLE001
    finished_at_utc = None  # -> EXIT_RUN_CLOCK_REFUSED path, retained ids reported
```
Add the three probe2 cases to `test_an_unclassified_failure_is_a_governed_stop_never_a_crash`.

### R2-WR-02: The write-stage catch-all's non-zero exit is not pinned (mutant F6 survived)

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1188-1191`; `tests/test_demo1b_live_assessment_run.py` (no case)
**Issue:** Mutant F6 changes `seal_exit_code = EXIT_RUN_FAILED` to `seal_exit_code = EXIT_OK` in
the new `except Exception` around `write_live_package`. It survived all 24 run tests.

Under F6, a clean run whose write raises something other than `RetainedWriteRefusedError` returns
exit 0 with `written=False`: a successful exit with no package. That is precisely the "swallow
into exit 0" the catch-all exists to prevent. Every other new catch-all is killed (F4, F5, F7), so
this one is the gap.

The code is correct today (the probe gives exit 14). The property is unenforced.

**Fix:** Add a case that monkeypatches `writer.write_live_package` to raise `RuntimeError` on a
clean recorded run, and assert:
- `exit_code == EXIT_RUN_FAILED`;
- `stage_refusal == RUN_UNCLASSIFIED_FAILURE`;
- `written is False`.

Add a second case where an earlier stage refusal is present, asserting that the stage's own code
still governs.

## Info

### R2-IN-01: WR-07's runtime assertions are environment-dependent; only the AST half is load-bearing

**File:** `tests/test_demo1b_github_transport.py:498-557`
**Issue:**
- `not any(type(h).__name__ == "ProxyHandler" ...)` and the `https_proxy_open` check both hold
  for the vulnerable default `build_opener(_NoRedirectHandler)` on any host with no proxy
  configured. That was measured on this host.
- The AST helper stops at the first `_OPENER` assignment and the first `ProxyHandler` argument.
  So a later rebinding of `_OPENER`, or an `_OPENER.add_handler(ProxyHandler())`, would not be
  seen.

Neither gap is exploitable today.

**Fix:** Either build the opener in a small `_build_opener()` factory and assert on it under a
monkeypatched `https_proxy`, or reject any second `_OPENER` binding or `add_handler` call in the
AST sweep.

### R2-IN-02: A retention failure inside a provider is coded as provider-unavailable, and acquisition keeps fetching after it

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1099-1115`
**Issue:** The same retention failure is classified differently depending on where it happens:
- **During resolution:** `EXIT_SEAL_REFUSED` with the writer's own code.
- **During acquisition (D7):** exit 13 with
  `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`. Only the statement text,
  `ProviderFailure: RetainedWriteRefusedError`, tells it apart from a rate limit.

In addition, the platform provider still issues RESP-0007..0010 after RESP-0006 failed to be
retained. This is pre-existing behaviour, not a regression, and TRANSPORT-06's gap is now visible
in the package.

**Fix:** Consider a distinct limitation code when a provider's `read_error` names
`RetainedWriteRefusedError`. Also consider short-circuiting further GETs once `RetainingFetch` has
refused.

### R2-IN-03: P4 still survives (IN-04), as disclosed

**File:** `src/hayes_verify/demo1b_live_repository_evidence_provider.py:178`
**Issue:** Re-confirmed: 146 passed. The mutant is stricter, not weaker, and outside the fix
scope. This is recorded only to confirm that the fix report's 65/66 figure reproduces.

**Fix:** As in round 1's IN-04.

---

_Reviewed: 2026-09-29T13:20:20Z_
_Reviewer: Claude (gsd-code-reviewer), round 2, verification only_
_Depth: standard_
