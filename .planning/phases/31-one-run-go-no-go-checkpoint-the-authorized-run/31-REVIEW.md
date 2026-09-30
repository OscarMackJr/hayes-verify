---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
reviewed: 2026-09-30T19:30:00Z
depth: deep
files_reviewed: 6
files_reviewed_list:
  - src/hayes_verify/demo1b_run.py
  - tests/test_demo1b_consumption_record.py
  - tests/test_demo1b_run.py
  - tests/test_demo1b_go_no_go_gate_record.py
  - tests/test_demo1b_phase30_governance.py
  - tests/test_demo1a_profile_boundaries.py
findings:
  critical: 2
  warning: 5
  info: 4
  total: 11
status: issues_found
---

# Phase 31: Code Review Report

**Reviewed:** 2026-09-30T19:30:00Z
**Depth:** deep (cross-module into `demo1b_evidence_acquisition`, `demo1b_github_transport`,
`demo1b_live_target_resolution`, `demo1b_retained_response_writer`, `demo1a_git_reader`)
**Files Reviewed:** 6 (scope: `git diff 2e75b9b0ac HEAD -- src tests`, HEAD 3c1e38f7ba)
**Status:** issues_found
**Finding-ID prefix:** `P31-` (so re-reviews do not collide with other phases' IDs)

## Summary

`demo1b_run.py` gets the core mechanics right. The consumption record is published with
`mkstemp` and then `os.link`, which is exclusive on Windows (`CreateHardLinkW` raises
`FileExistsError`). The temporary file is always removed. The close marker is checked before the
record. `STARTED_POINT = None` refuses with exit 22 before any write. The token is read once, in
`main`. Every test that calls `main` runs under `redirected_run_paths`. The governance widenings are
exact and land in the same commit as their module.

The two Criticals are both about the single-use property:

- **P31-CR-01.** The credential's *shape* is checked only inside `github_get`, which runs after the
  record is written, at both started points. A token with a trailing space, CR or LF uses up the
  one-run authorization with **zero requests sent**. Reproduced at both points: exit 14, record
  written, 0 requests.
- **P31-CR-02.** At the "Before any request" point, `run_live_assessment`'s own pre-GET checks
  (EMS applicability, the acquisition-path constructor, the HEAD read, the run root, the start
  clock) run *after* the record is written. A missing or mis-pinned `../ems` uses up the
  authorization with zero requests. Reproduced: exit 14, record written, 0 requests.

Both contradict the go/no-go packet's own statement that "Every local refusal comes before any
record or request" (31-GO-NO-GO-PACKET.md § Command). The developer is about to rule on that
packet.

**Mutation pass:** 40 in-memory mutants were run against the three Phase 31 test files; 36 were
killed and 4 survived. The survivors are one untested consumption branch (M03), one untested
ordering claim (M38), the missing whitespace-token coverage (M36) and fsync (M06). The table is at
the end.

## Critical Issues

### P31-CR-01: A malformed token uses up the one-run authorization with zero requests, at both started points

**File:** `src/hayes_verify/demo1b_run.py:447-449` (with `demo1b_github_transport.py:251`,
`demo1b_evidence_acquisition.py:1064`)

**Issue:** `main` checks only `if not token:`. The transport's own shape rule is
`_require_valid_token`: printable ASCII `!`..`~`, so no whitespace, CR or LF. That rule runs inside
`github_get`, on the first fetch call, which comes after:

- at `BEFORE_ANY_REQUEST`: step 7's `consume_before_any_request`;
- at `AT_FIRST_REQUEST`: `consuming_fetch`'s record write, which happens before it delegates.

The `TransportPreconditionError` then propagates through `RetainingFetch` and the resolver into
`run_live_assessment`'s catch-all at `demo1b_evidence_acquisition.py:1064`. The result is
`EXIT_RUN_FAILED` (14) and a governed package in the run directory. No request is ever sent.

This is a realistic failure on this platform. `export HAYES_DEMO1B_GITHUB_TOKEN=$(cat token.txt)`
over a CRLF file keeps the `\r`, and a pasted token commonly picks up a trailing space.

A reviewer probe (scratch `probe_test_run.py`, all calls under `redirected_run_paths`) reproduced
it for suffixes `" "`, `"\r"` and `"\n"` at both points. Every case gave `exit=14`, record written,
`requests=0`, a package written, and the report line `(written)`.

At `AT_FIRST_REQUEST` this also contradicts the packet's STARTED option text, which is what the
developer rules on: "A run that stops before any request has not consumed the authorization."

Mutant M36 (`token_provider` returning `token.strip()`) **survived**. No test feeds `main` a
malformed token.

**Fix:** In step 4, before anything is consumed, validate the token with the transport's own rule
and refuse with a new, disjoint exit code. Widen the import allowlist row in
`test_demo1b_phase30_governance.py` for the imported name in the same commit.

```python
# 4. The one credential read (D31-03, P30-H13): never printed, logged or written.
token = os.environ.get(demo1b_github_transport.CREDENTIAL_ENV_VAR_NAME)
if not token:
    return _refused(CREDENTIAL_ABSENT, EXIT_CREDENTIAL_ABSENT)
try:
    demo1b_github_transport.require_valid_token(token)  # public alias of _require_valid_token
except demo1b_github_transport.TransportPreconditionError:
    return _refused(CREDENTIAL_MALFORMED, EXIT_CREDENTIAL_MALFORMED)  # e.g. 27
```

Add `test_a_malformed_credential_is_refused_before_any_record_or_request`, parametrized over
`" "`, `"\r"` and `"\n"` suffixes and both started points. It must assert the new exit code, no
record, `opener.requests == []` and no run directory. Add the new code to the exit-disjointness
test and to `_EXIT_PATH_IDS`.

### P31-CR-02: At "Before any request", the run's own pre-GET refusals come after the record is written

**File:** `src/hayes_verify/demo1b_run.py:463-479` (with `demo1b_evidence_acquisition.py:971-1042`)

**Issue:** Step 7 writes the record, then step 8 calls `assess`. `run_live_assessment` then runs
its own network-free refusals, all before its first GET:

- start clock raising or malformed (exit 14/10);
- `live_target_contract_errors` (exit 4);
- `_run_root_is_available` (a non-empty run root);
- `resolve_head_commit` (exit 14);
- `require_approved_profile`;
- the `LiveRepositoryEvidenceSource` constructor over the acquisition paths;
- `_resolve_profiled_applicability(ems_repository_root=../ems)` (exit 14).

At `BEFORE_ANY_REQUEST` each of these consumes the authorization with no request sent. The EMS
applicability check in particular is not pre-checked by `main` at all. A reviewer probe with
`EMS_REPOSITORY_ROOT` pointed at a missing directory gave `exit=14`, record written, `requests=0`,
and no package.

31-GO-NO-GO-PACKET.md § Command states "Every local refusal comes before any record or request".
Its STARTED text says the record is written "once every local check has passed". Both are false
for this path. `main`'s docstring (lines 431-432) makes the same claim. The developer's STARTED
ruling depends on this statement.

**Fix:** Run the same network-free checks in `main` before step 7, using the same code the run
uses, and map any failure to `EXIT_RUN_INPUT_REFUSED`. Two ways to do that:

1. Expose a `preflight_inputs(**run_inputs)` from `demo1b_evidence_acquisition` that performs
   exactly steps 971-1042 without a fetch, and call it at step 6.
2. At minimum, call `_resolve_profiled_applicability(profile, ems_repository_root=EMS_REPOSITORY_ROOT)`
   and the `LiveRepositoryEvidenceSource` constructor inside `build_run_inputs`' try.

Then add `test_a_missing_ems_root_is_refused_before_any_record_or_request` at
`BEFORE_ANY_REQUEST`. Until one of these is done, correct the packet's claim before the developer
rules. This is agent-prepared text, so it must not be presented as ruled.

## Warnings

### P31-WR-01: At "At first request", a consumption refusal is swallowed into a written package (exit 14), and the next start is then blocked by exit 24

**File:** `src/hayes_verify/demo1b_run.py:305-315, 456-462, 479` (with
`demo1b_evidence_acquisition.py:1064-1072`)

**Issue:** `consuming_fetch` raises `ConsumptionRefusedError` when the record already exists (a
race), when the close marker has appeared, or when the write fails. It raises from inside
`run_live_assessment`'s resolver `try`, and the `except Exception` at 1064 classifies that as
`RUN_UNCLASSIFIED_FAILURE`. The consequences:

- `main` never maps it to 20, 21 or 26;
- a governed package is written into `RUN_DIRECTORY`;
- `main` exits 14.

The run directory now exists, so the next start is refused with `RUN_DIRECTORY_PRESENT` (24) even
though nothing was consumed. Both effects were reproduced by probe: a write failure gave
`exit=14 record=False requests=0 package=True`, then the second start gave `exit=24`.

In the race case (a record planted after step 1), the report prints `(written)` for a record this
run did not write. The fail-closed property holds, since no request is sent. What is lost is the
classification and the ability to retry an unconsumed authorization.

**Fix:** Make the wrapper's refusal visible to `main`. Either:

- record the refusal on a side channel, e.g. `consuming_fetch(...)` returns `(fetch, state)` with
  `state.refusal`, and after `assess` return `_refused(state.refusal.code,
  _consumption_exit_code(...))`; or
- raise a `BaseException` subclass that `run_live_assessment`'s `except Exception` does not catch,
  and handle it in `main`.

Add a `main`-level test at `AT_FIRST_REQUEST` with `os.link` patched to raise, asserting exit 26,
no request, and no run directory.

### P31-WR-02: `GitReadError` (and any non-OSError/ValueError from the profile route) escapes `main` unclassified

**File:** `src/hayes_verify/demo1b_run.py:366-375`

**Issue:** `build_run_inputs` converts `ProfileApprovalRefusedError`, `OSError` and `ValueError`
only. `demo1a_git_reader.GitReadError` subclasses `RuntimeError`. Raised from
`resolve_head_commit`, it propagates out of `main` with a traceback and no `refusal:` line. Probe:
`RAISED GitReadError`, stdout empty, record not written, 0 requests.

Nothing is consumed, at either point. But the developer gets a traceback instead of the documented
exit 25, and the report's `consumption_record` line is never printed. The 31-02 executor flagged
this under "Observations for review"; it was not actioned.

**Fix:** Add `demo1a_git_reader.GitReadError` to the `except` tuple at line 374 (same
`type(exc).__name__` detail). Also add a `main` test that monkeypatches `resolve_head_commit` to
raise and asserts exit 25, no record and no request. The import allowlist already names
`resolve_head_commit`, so widen it by `GitReadError`.

### P31-WR-03: The v4.1 expiry marker is a single root path that the milestone-complete tooling moves away

**File:** `src/hayes_verify/demo1b_run.py:67, 221-226`

**Issue:** Expiry is refused only while `.planning/v4.1-MILESTONE-AUDIT.md` exists at the root.
In this repository:

- v1.0, v2.0 and v2.1 audits live under `.planning/milestones/`, because `milestone.complete`
  archives them there;
- v3.0 and v4.0 stayed at the root only because those closes were done by hand.

If v4.1 is closed with the tooling, or its audit is archived later, the marker disappears and a
start after v4.1 closes is no longer refused. That fails open on start ruling Q3. Nothing tests
the archived location.

**Fix:** Refuse on any of these:

- `.planning/v4.1-MILESTONE-AUDIT.md`;
- `.planning/milestones/v4.1-MILESTONE-AUDIT.md`;
- a v4.1 close-rulings file, `.planning/v4.1-CLOSE-RULINGS.md` (the v4.0 precedent).

Add the matching `test_a_start_after_v41_closes_is_refused` parametrization, and update the
pinned-path test.

### P31-WR-04: Surviving mutants on the consumption checks (M03, M38)

**File:** `src/hayes_verify/demo1b_run.py:223, 221-231`

**Issue:** There are two survivors on the consumption checks:

- **M03** drops `or close_marker_path.is_symlink()` and all 77 tests pass. The dangling-symlink
  branch of the expiry check is unexercised; the record-side symlink branch is similarly untested.
- **M38** swaps the order so the record check runs before the close-marker check, and all 77 tests
  still pass. The docstring's "checked first" and the brief's "refusal after v4.1 closes is checked
  before any consumption" are therefore unproven when both files exist, which is the normal
  situation after the run once v4.1 closes.

**Fix:** Add a test that plants a dangling symlink at the marker, and one at the record path
(skip-free: use `os.symlink` only where permitted, or monkeypatch `Path.is_symlink`). Also add a
test that plants both the marker and the record and asserts `AUTHORIZATION_EXPIRED` / exit 20.

### P31-WR-05: The preflight's "without consuming the authorization" assertion is vacuous

**File:** `tests/test_demo1b_run.py:958-1000` (also `1172-1204`)

**Issue:** `test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization` calls
only `build_run_inputs` and `assess` over a `RecordedFetch`. Those functions never reference
`CONSUMPTION_RECORD_PATH`, so `assert not record_path.exists()` cannot fail under any mutation of
the consumption code. The test also bypasses:

- `main`;
- the started points;
- `make_fetch`/`github_get`, including the token-shape check behind P31-CR-01;
- `utc_clock`.

The packet quotes this test as evidence that the preflight "checks exactly what the live run
checks" (D31-05, "drives the real entry path"). It does not check the entry's own steps. Those are
covered only by the separate `test_main_consumes_*` tests.

**Fix:** Either rename the test and restate the packet's claim, or add a companion that drives
`main` at both points over the preflight corpus and asserts the record appears exactly at the
point's boundary. The existing `test_the_preflight_absent_path_makes_no_consumption_difference`
is close to this. Keep the vacuous assertion only alongside a spy proving that
`consume_before_any_request` and `consuming_fetch` were never called.

## Info

### P31-IN-01: fsync is unproven (M06 survived); no directory fsync

**File:** `src/hayes_verify/demo1b_run.py:263`

**Issue:** Removing `os.fsync` survives every test, and the parent directory is not synced after
`os.link`. After a power loss the record's durability rests on NTFS metadata journaling. This is
acceptable in practice but untested.

**Fix:** Accept this explicitly in the threat register, or add a spy test that asserts `os.fsync`
is called on the temporary file's fd before `os.link`.

### P31-IN-02: `.planning/.consumption-*.tmp` is not gitignored

**File:** `src/hayes_verify/demo1b_run.py:253-255`

**Issue:** If the process is killed between `mkstemp` and the `finally`, a temporary file is left
in `.planning/`. `git check-ignore` does not ignore it. A later `gsd commit` with empty `--files`
would sweep it into history (see the memory note on that sweep).

**Fix:** Add `.planning/.consumption-*.tmp` to `.gitignore`, or place the temporary file under
the gitignored `evidence/` tree on the same volume.

### P31-IN-03: The report's record line reports existence, not authorship

**File:** `src/hayes_verify/demo1b_run.py:412-414`

**Issue:** `_record_line` prints `(written)` whenever the file exists. On exit 21 or in the WR-01
race it reports a record written by someone else. After an unexpected exception at step 8, no
record line is printed at all, only a traceback.

**Fix:** Pass the state explicitly, as `written_by_this_run`, `pre-existing` or `not written`.
Wrap step 8 in `try/finally` so the record line is always emitted before the exception propagates.

### P31-IN-04: The real-path guard detects after the fact and does not cover `RUN_DIRECTORY`

**File:** `tests/test_demo1b_run.py:82-88`, `tests/test_demo1b_consumption_record.py:68-78`

**Issue:** The autouse fixtures snapshot and compare only the record and the marker, at teardown.
A mis-redirected test would already have created the real record. That fails closed (exit 21 on
the real run) but needs a hand deletion.

A test that creates `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698` is not detected at all,
and would make the real run refuse with exit 24. The static sweep
`test_no_test_writes_the_real_consumption_record` is the actual preventive control.

**Fix:** Add `RUN_DIRECTORY` to the autouse snapshot, and have the fixture fail at setup if any of
the three real paths exists before a test.

## Checked and found sound

- **Exclusive publish.** `mkstemp` (O_CREAT|O_EXCL) then `os.link`, which raises `FileExistsError`
  on Windows. A partial write leaves no record, and the temporary file is always removed.
- **Retry and pre-existing records.** A failed publish never lets a later `consuming_fetch` call
  delegate (M12 and M14 killed), and a record found at publish time is never overwritten (M04
  killed).
- **Refusal order.** Close marker, then record, then started point, then run directory, then
  credential, then contract/profile: all before any write or request (M16-M24 killed).
- **Unruled started point.** `STARTED_POINT = None` gives exit 22 with nothing written.
- **The one-line post-ruling edit.** 31-06 pins it with `git diff --numstat` `1 1` and a grep. The
  value is pinned by `test_the_started_point_is_the_ruled_value` (M30 killed).
- **Pinned inputs.**
  - Contract sha `5a5aebce...54d2`: M29 killed.
  - Repository id 1147623580: M31 killed.
  - The four Q6 paths in order: M35 killed.
  - Run directory `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698`, which is gitignored.
  - EMS root `REPOSITORY_ROOT.parent / "ems"`.
- **Import binding.** The venv's editable install resolves `hayes_verify` to this repository's
  `src`.
- **Token handling.**
  - One `os.environ.get`, in `main` only (AST-pinned).
  - Never printed; M25 was killed by the exact-output test.
  - Record and package sweeps are present, and the exception-traceback test is present.
  - Refusal details carry type names only (M09 killed).
- **Tests.** No skip or xfail. Every `main` call is under `redirected_run_paths`. The static sweep
  forbids a `main` call without it.
- **Governance widenings.**
  - The environment carve-out is an exact per-occurrence tuple, with negative controls.
  - The outside-glob count goes from 43 to 44, naming `demo1b_run.py`.
  - The import row is exact.
  - Each lands in the same commit as the module change that needs it (6a6d54f67d, c055369432,
    460ce8c491).

## Mutation Table

The mutants were run in memory: a scratch pytest plugin exec'd the mutated source under the real
`__file__` and pointed `test_demo1b_run.MODULE_PATH` at the scratch copy, so the AST tests saw the
mutant too. The tracked source was never edited.

Command: `-p tests.aa4_suite_netblock -x` over `test_demo1b_consumption_record.py`,
`test_demo1b_run.py` and `test_demo1b_go_no_go_gate_record.py`, one process at a time. The baseline
was 77 passed in 73.39s.

After every mutant, the real record, the real marker and `evidence/demo1a_runs` were checked to be
absent. They were absent after all 40.

| ID | Mutant | Result | First killing test |
|---|---|---|---|
| M01 | close-marker check removed | KILLED | test_a_start_after_v41_closes_is_refused |
| M02 | record-exists check removed | KILLED | test_a_second_start_is_refused_when_the_record_exists |
| M03 | marker check drops `is_symlink()` | **SURVIVED** | -- (P31-WR-04) |
| M04 | `os.link` -> `os.replace` (overwrite) | KILLED | test_a_record_appearing_before_publish_is_refused_never_overwritten |
| M05 | temp-file cleanup removed | KILLED | test_the_record_is_published_exclusively_as_canonical_lf_json |
| M06 | `os.fsync` removed | **SURVIVED** | -- (P31-IN-01) |
| M07 | FileExistsError -> WRITE_FAILED | KILLED | test_a_record_appearing_before_publish_is_refused_never_overwritten |
| M08 | publish OSError swallowed | KILLED | test_a_record_write_failure_leaves_no_record_and_no_temporary_file |
| M09 | write-failed detail carries `str(exc)` | KILLED | test_a_record_write_failure_leaves_no_record_and_no_temporary_file |
| M10 | point A: no re-check before write | KILLED | test_a_second_start_is_refused_when_the_record_exists |
| M11 | point B: no re-check before write | KILLED | test_a_second_start_is_refused_when_the_record_exists |
| M12 | point B: mark recorded before write | KILLED | test_consuming_fetch_never_requests_when_the_record_cannot_be_written |
| M13 | point B: write after the request | KILLED | test_a_second_start_is_refused_when_the_record_exists |
| M14 | point B: delegate despite refusal | KILLED | test_a_second_start_is_refused_when_the_record_exists |
| M15 | point B: write on every call | KILLED | test_consuming_fetch_writes_the_record_immediately_before_the_first_request |
| M16 | main: step 1 removed | KILLED | test_an_expired_authorization_is_refused_before_any_record_or_request |
| M17 | main: started-point check removed | KILLED | test_an_unruled_started_point_is_refused_before_any_record_or_request |
| M18 | main: run-directory check removed | KILLED | test_a_present_run_directory_is_refused_before_any_record_or_request |
| M19 | main: `if token is None` | KILLED | test_an_absent_credential_is_refused_before_any_record_or_request |
| M20 | main: credential check removed | KILLED | test_an_absent_credential_is_refused_before_any_record_or_request |
| M21 | main: point B not wrapped | KILLED | test_main_consumes_at_the_first_request |
| M22 | main: point A never consumes | KILLED | test_a_consumed_authorization_is_refused_before_any_record_or_request |
| M23 | main: point A consumes before input load | KILLED | test_a_consumed_authorization_is_refused_before_any_record_or_request |
| M24 | main: point A refusal swallowed | KILLED | test_a_consumed_authorization_is_refused_before_any_record_or_request |
| M25 | report line carries the token | KILLED | test_main_prints_exactly_the_exit_code_package_path_sha256_and_record_path |
| M26 | record line always "(written)" | KILLED | test_a_first_request_start_is_not_consumed_by_a_pre_request_refusal |
| M27 | ALREADY_EXISTS -> exit 26 | KILLED | test_a_consumed_authorization_is_refused_before_any_record_or_request |
| M28 | EXPIRED -> exit 21 | KILLED | test_an_expired_authorization_is_refused_before_any_record_or_request |
| M29 | contract sha check removed | KILLED | test_a_changed_target_contract_is_refused_before_any_record_or_request |
| M30 | `STARTED_POINT` set without a ruling | KILLED | test_the_started_point_is_the_ruled_value |
| M31 | repository id 1147623581 | KILLED | test_the_record_names_the_authorization_the_target_and_the_start_instant |
| M32 | instant regex `match` not `fullmatch` | KILLED | test_the_record_names_the_authorization_the_target_and_the_start_instant |
| M33 | record drops `started_at_utc` | KILLED | test_the_record_names_the_authorization_the_target_and_the_start_instant |
| M34 | input refusal not caught | KILLED | test_a_changed_target_contract_is_refused_before_any_record_or_request |
| M35 | acquisition paths trimmed to 3 | KILLED | test_build_run_inputs_supplies_exactly_the_eight_run_parameters |
| M36 | `token_provider` returns `token.strip()` | **SURVIVED** | -- (no malformed-token test; P31-CR-01) |
| M37 | `utc_clock` emits `+00:00` | KILLED | test_a_consumed_authorization_is_refused_before_any_record_or_request |
| M38 | record check before marker check | **SURVIVED** | -- (P31-WR-04) |
| M39 | reported package path wrong | KILLED | test_main_prints_exactly_the_exit_code_package_path_sha256_and_record_path |
| M40 | reported sha forced to `none` | KILLED | test_main_prints_exactly_the_exit_code_package_path_sha256_and_record_path |

36 killed and 4 survived.

## Reviewer Probes

All of these ran under `redirected_run_paths` from the scratch file `probe_test_run.py`. The real
paths were asserted absent after each one.

| Probe | exit | record | requests | package |
|---|---|---|---|---|
| token + `" "` / `"\r"` / `"\n"`, BEFORE_ANY_REQUEST | 14 | written | 0 | written |
| token + `" "` / `"\r"` / `"\n"`, AT_FIRST_REQUEST | 14 | written | 0 | written |
| AT_FIRST_REQUEST, `os.link` raises | 14 | not written | 0 | written |
| same, second start | 24 | not written | 0 | (present) |
| AT_FIRST_REQUEST, record planted after step 1 | 14 | (planted) | 0 | written |
| BEFORE_ANY_REQUEST, EMS root missing | 14 | written | 0 | none |
| `resolve_head_commit` raises GitReadError | raised | not written | 0 | none |

---

_Reviewed: 2026-09-30T19:30:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
