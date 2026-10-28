---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-27T00:00:00Z
depth: standard
files_reviewed: 22
files_reviewed_list:
  - schemas/run_service_consumption_record.schema.json
  - schemas/run_service_terminal_record.schema.json
  - src/hayes_verify/run_service_chain.py
  - src/hayes_verify/run_service_entry.py
  - src/hayes_verify/run_service_recovery.py
  - src/hayes_verify/run_service_store.py
  - src/hayes_verify/run_service_terminal.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_run_service_command.py
  - tests/test_run_service_consumption.py
  - tests/test_run_service_crash_matrix.py
  - tests/test_run_service_duplicate.py
  - tests/test_run_service_entry.py
  - tests/test_run_service_entry_gates.py
  - tests/test_run_service_identity.py
  - tests/test_run_service_ledger.py
  - tests/test_run_service_recovery.py
  - tests/test_run_service_recovery_gates.py
  - tests/test_run_service_replay.py
  - tests/test_run_service_resume.py
  - tests/test_run_service_single_use.py
  - tests/test_run_service_terminal.py
findings:
  critical: 1
  warning: 9
  info: 6
  total: 16
status: issues_found
---

# Phase 44: Code Review Report

**Reviewed:** 2026-10-27
**Depth:** standard (diff `411138a622^..HEAD`, the 14 phase commits only)
**Files Reviewed:** 22
**Status:** issues_found

## Summary

I reviewed the ledger (chain builder/checker, store publish/read), the pure recovery table, the
existing-run, resume and recovery wiring in `run_service_entry`, the new SVC codes and schema
deltas, and the phase's tests. I did not run pytest, per the orchestrator. Everything here comes
from reading the source and from `git diff`.

The at-most-once core holds. The ledger file is named for the authorization id, so a second
publish of the same id is refused by `os.link` (`STORE_RECORD_EXISTS`), and I found no recovery
row that writes a ledger record or acquires after consumption. The decision table is
hand-written and first-match, and its fallback refuses.

There is one fail-open. The FINISH_SEAL recovery path seals a run SEALED (exit 0) and appends a
durable final event when `package.json` does not match the package the terminal record cites.
This is the 44-05 `_finishable` flag. I assessed it as **Critical**: it is the only recovery path
that writes without the package-digest check the duplicate path applies, and the run it seals is
reported not intact (33) on every later call.

The warnings fall into three groups:
- liveness and finality gaps in the recovery paths;
- a crash-matrix "second consumption" invariant that cannot fail as written;
- a completeness test that covers only the clean SEALED path's publishes.

Several items are consequences of developer rulings (R44-02, R44-08, R44-09, R44-11). They are
recorded as Info or as residuals with no threat row. None of them reopens its ruling.

## Critical Issues

### CR44-01: FINISH_SEAL appends a final SEALED event over a package the terminal record does not cite (`_finishable` checks presence, not digest)

**File:** `src/hayes_verify/run_service_entry.py:751-763`, `:976-1009`; consult
`src/hayes_verify/run_service_terminal.py:577-607` (the `seal_problems` docstring: "Only presence is
judged here, never the package's content").

**Issue:** Recovery rule R5 (`run_service_recovery.py:121`) sends any `_PRE_OR_POST` run with a
terminal record and no final event to FINISH_SEAL, whatever the package state. `_finishable`
delegates entirely to `terminal.seal_problems`. That function checks the chain, the record against
the manifest, the citation, the state, reason, instant and stopped_at, and **only the presence** of
`package.json`. It never compares `sha256(package.json)` with the record's `package_sha256`.

Trace the residue "EVALUATING, terminal SEALED citing package X, `package.json` holding bytes Y
(sha256 ≠ X)". The next invocation does three things:
1. R5 decides FINISH_SEAL.
2. `_finishable` returns True.
3. `store.append_event` writes `0007-SEALED.json`, and the envelope reports SEALED, exit 0, with
   `package_sha256 = X`, a package that is not on disk.

The invocation after that computes `seal_intact` with the digest check (`:729-732`), gets False,
and R4 returns `STORE_LOG_NOT_INTACT`, exit 33, permanently. So one call reports success and writes
a record that cannot be undone, and the next call reports the same run not intact.

The duplicate path (D44-08) and VERIFY_PACKAGE_THEN_SEAL (byte comparison at `:1024`) both guard
this. FINISH_SEAL is the only writing path that does not. No test plants a mismatched package
beside a durable SEALED terminal record. `test_the_finish_check_is_load_bearing`
(`tests/test_run_service_resume.py:499`) uses a stopped_at inconsistency, which `seal_problems`
already catches.

**Fix:** Apply the same digest condition `_on_disk_state` uses, before anything is written:
```python
def _finishable(state: dict, event_bytes: bytes, event_name: str) -> bool:
    if terminal.seal_problems(
        manifest_bytes=state["manifest_bytes"],
        events=(*state["events"], (event_name, event_bytes)),
        terminal_bytes=state["terminal"],
        package_bytes=state["package"],
    ) != ():
        return False
    record = chain._canonical_document(state["terminal"])
    package = state["package"]
    return record is not None and (
        package is None or record.get("package_sha256") == chain.sha256_hex(package)
    )
```
Add a named test, for example `test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished`.
It should check four things: exit 33, `STORE_LOG_NOT_INTACT`, a byte-identical store, and no
`0007-SEALED.json`. Disarm the new leg in memory to show it is load-bearing.

## Warnings

### WR44-01: An exception on the recovery paths escapes `run()`: no envelope, no exit code, and the run is stuck at every later call

**File:** `src/hayes_verify/run_service_entry.py:1010-1047`

**Issue:** `_existing_run` catches only `store.StoreRefusedError` (`:1044`). VERIFY_PACKAGE_THEN_SEAL
catches only `fixture_run.FixtureRunRefusedError` around `_rebuild_document` (`:1019`). Any other
exception reaches `run()` and `main()` as a traceback, with no JSON envelope and an exit status
outside the D43-17 table. This includes:
- a `KeyError`, `OSError` or `TypeError` from demo3;
- a `TypeError` from `chain.record_bytes(rebuilt)`;
- a `ValueError` from `terminal.terminal_record_for` inside `_seal` (`:1029`).

The residue does not change, so every later invocation takes the same path and raises again. This
is a consumed run left with no terminal outcome (IDEM-06). On the fresh path the same failures are
sealed FAILED by the `except Exception` in `_run_opened` (`:1198`, R43-04). The fresh path also
pre-builds the SEALED record with `_sealed_record_for` before publishing, and the recovery seal
does not.

**Fix:** On VERIFY_PACKAGE_THEN_SEAL, treat any uncoded exception from the rebuild or the SEALED
record build as "not verified", so the run seals FAILED interrupted. Mirror the R43-04 handler with
`except Exception` around the rebuild and the comparison, plus a `_sealed_record_for` pre-check
before `_seal(SEALED)`. Pin it with a named test that plants a `KeyError` in `_rebuild_document`.

### WR44-02: A wrong or unreadable `--fixture-dir` on resume becomes a permanent BLOCKED "drift" instead of the fresh path's exit 35

**File:** `src/hayes_verify/run_service_entry.py:782-788`

**Issue:** `_resume_drift` substitutes `"0" * 64` when `_acceptance_digest` returns None. An
unreadable fixture manifest therefore reads as a changed `fixture_corpus_sha256` binding, and the
run seals BLOCKED `SVC_RESUME_INPUT_CHANGED` / `FIXTURE_CORPUS_SHA256`. Under Q10 that is final:
the request identity, and the authorization for it, are burned by a path typo or a transient read
failure.

On the fresh path the same condition writes nothing and exits 35 (R43-03). The existing-run probe
runs before `run()`'s `_acceptance_digest` check (`:1235-1250`), so the 35 never fires on a resume.
D44-10 rules that a changed input seals BLOCKED. An input that cannot be read is not the same as a
changed one, and no ruling I found says otherwise.

**Fix:** When `_acceptance_digest(fixture_directory)` is None on RESUME, return
`_envelope(reason_code=terminal.SVC_FIXTURE_MANIFEST_UNREADABLE)` (exit 35) before any append. If
the developer prefers the current behaviour, record it as an `accept` row. Either way, add a named
test.

### WR44-03: VERIFY_PACKAGE_THEN_SEAL seals FAILED beside a valid package when the supplied inputs merely fail to reproduce it

**File:** `src/hayes_verify/run_service_entry.py:1013-1036`

**Issue:** D44-14 states "no run ends FAILED beside a valid package". The rebuild uses the
*supplied* `--fixture-dir` and applicability records. Any of the following seals the run FAILED
`SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` beside a `package.json` that may be perfectly valid:
- a demo3 refusal, including an unreadable or missing fixture directory;
- a different corpus;
- a bound-file mismatch (in the library `run`; `main` exits 34 first).

Per R44-13 every later duplicate of that run then answers 33. The code treats "could not rebuild
with today's inputs" the same as "package does not match".

**Fix:** Distinguish the two cases. If the supplied inputs do not bind to the manifest (corpus digest
≠ `manifest["fixture_corpus_sha256"]`, or `_acceptance_digest` is None), return an exit-33 or
exit-35 envelope and leave the run for the next invocation. Seal FAILED only when a rebuild from
manifest-bound inputs produces different bytes. If this reading is not wanted, raise it as a
developer stop, because the current behaviour contradicts D44-14's literal text.

### WR44-04: The crash matrix's "second consumption" invariant cannot fail

**File:** `tests/test_run_service_crash_matrix.py:501-503`, `:592`, `:656`; `tests/test_run_service_resume.py:664`

**Issue:** `observed["ledger"]` is `len(store.read_consumed_ids(...))`. Ledger files are keyed by
authorization id, and every row uses the single id `RSA-PHASE41-TEST-01`, so the count is 0 or 1 by
construction. A second consumption of the same id cannot create a second file. The check
`ledger > 1 → "SC5 ledger: a second consumption"` and `max(item["ledger"]) == 1` therefore cannot
detect a double spend. The planted control at `:640` (`("ledger", 2)`) injects a value the real
system cannot produce.

The real guards are elsewhere: the acquisition counters, and the chain fold, which rejects a second
CONSUMED. The named SC5 assertion is vacuous for the property it names.

**Fix:** Measure consumption as the run records it. Count `*-CONSUMED.json` events in the run log
(`<= 1`), and assert that the ledger record's `run_id` equals `BASELINE_RUN_ID`. Optionally count
run directories under `runs/` (`== 1`). Keep the in-memory planted control, but plant a second
CONSUMED event in the observed event list instead.

### WR44-05: The completeness test covers only the publishes of a clean SEALED run, not every run path

**File:** `tests/test_run_service_crash_matrix.py:266-277`, `:303-308`

**Issue:** `observed_boundaries` records publishes from one clean SEALED run and one refused request.
The following publishes are never observed, so they need no row:
- the terminal record and final event of a BLOCKED seal (input check, resume drift, resume
  authorization, ledger-race loser);
- the publishes of a FAILED seal;
- the recovery paths' own publishes: R10's CONSUMED append, RESUME's accept appends, and the
  terminal record and final event written by SEAL_FAILED_INTERRUPTED, SEAL_BLOCKED_SPENT and
  VERIFY_PACKAGE_THEN_SEAL.

The docstring says that adding a publish without a row fails the test. That holds only for publishes
added to the SEALED happy path. A crash between a recovery seal's terminal record and its final
event is probably handled by R5, but no row asserts it.

**Fix:** Extend the observed set with at least one BLOCKED-seal run and one recovery seal (for
example the R10 residue), and add rows for their boundaries. If that is ruled out of scope, narrow
the docstring and the SC5 claim to "every publish of a clean SEALED run" and record an `accept` row.

### WR44-06: A legacy-consumed authorization never enters the ledger and remains spendable by a different request

**File:** `src/hayes_verify/run_service_recovery.py:122`, `:127`; `src/hayes_verify/run_service_store.py:764-786`

**Issue:** R44-08 and R44-12 rule that no retroactive ledger record is written. `read_consumed_ids`
is built only from `consumed/`. The authorization of a pre-Phase-44 run that reached CONSUMED is
therefore absent from `consumed_ids`. A *different* request naming that id has a new identity: it
passes stage 3, wins `publish_consumption`, and consumes the authorization a second time.

`LEDGER_LIMITATION` discloses this on the legacy record. The only Phase 44 threat row I found
(T-44-19, `44-05-PLAN.md:452`) covers resuming or back-filling the legacy run itself, not reuse by
another request.

**Fix:** Do not change the code against R44-08. Add an `accept` threat row that names this residual
and cites R44-08 and `LEDGER_LIMITATION`. Alternatively, raise a developer stop on whether
`read_consumed_ids` should also derive ids from CONSUMED events in `runs/`, which is read-only and
writes no ledger record.

### WR44-07: The ledger record's `manifest_sha256` is never checked when the record is read

**File:** `src/hayes_verify/run_service_entry.py:712-718`; `src/hayes_verify/run_service_store.py:739-761`

**Issue:** D44-04 binds `manifest_sha256` into the ledger record. `_on_disk_state` classifies
`LEDGER_THIS_RUN` from `run_id` alone, and no reader compares the record's `manifest_sha256` with
`sha256(manifest.json)`. A ledger record whose manifest binding does not match drives R10, R11 and
R6 as though it were this run's own. The binding is written and never enforced. This is the
missing-field class.

**Fix:** In `_on_disk_state`, classify a record whose `run_id` matches but whose `manifest_sha256`
≠ `chain.sha256_hex(manifest_bytes)` as not intact, so that R4 or the fallback refuses it. Add a
planted-mismatch test.

### WR44-08: Two "What this proves" docstrings now state false claims

**File:** `tests/test_run_service_command.py:19-20`; `tests/test_run_service_duplicate.py:22-23`

**Issue:** Both flags are confirmed. The command test's header still says "the command passes an
empty `frozenset` of consumed ids, and a second request with the same identity is refused by the
store". The test now asserts the opposite on both counts: `main` reads the ledger (D44-03), and a
same-identity request is the duplicate (D44-05). The duplicate test says unsealed runs are "still
handed to the Phase 43 fresh path". Since 44-05 and 44-07, they go to resume or recovery.

This repository's audits read these headers as the record of what is proven, so a false header
misstates the record. These are Warnings rather than Info for that reason.

**Fix:** Rewrite both bullets to cite D44-03, D44-05 and D44-17 (command) and D44-09..14
(duplicate). Make the edits additive and change no assertion.

### WR44-09: The identity "load-bearing" control disarms a test-local helper, so it cannot catch a production regression

**File:** `tests/test_run_service_identity.py:62-64`, `:153-164`

**Issue:** `test_the_volatile_member_detector_is_load_bearing` rebinds this file's own
`volatile_members` and asserts that this file's own wrapper `identity_is_free_of_volatile_members`
follows it. The wrapper is used nowhere else. The test therefore proves the wrapper calls the
helper, not that any production check is load-bearing.

Separately, `identity_stable_across` calls the pure `run_id_for` on an unchanged request.
`identity_of` takes no instant, so stability "across times" is guaranteed by the function's
signature, and only a planted global can break it. The real evidence is the end-to-end
byte-identical manifest leg (`:107-121`).

**Fix:** Point the stability claim at the end-to-end leg. Either drop the wrapper-disarm test, or
make the detector guard a real assertion over `request_contract.identity_of` output and disarm
that.

## Info

### IN44-01: The crash-matrix `action` column is predicted from the residue, not observed

**File:** `tests/test_run_service_crash_matrix.py:555-561`

**Issue:** The test derives `action` by calling `entry._on_disk_state` and `recovery.decide`
itself. It is not the branch the entry dispatched. Rows 1 and 2 to 9 (START_FRESH and RESUME) agree
on every other column.

**Fix:** Record the dispatched action through a counting wrapper over `recovery.decide` as the
entry calls it.

### IN44-02: `read_consumption` and `read_consumed_ids` disagree about a non-regular entry at the ledger path

**File:** `src/hayes_verify/run_service_store.py:753-754` vs `:771-786`

**Issue:** If a directory sits at `consumed/<id>.json`, `read_consumption` returns None (absent),
while `read_consumed_ids` refuses with `STORE_LEDGER_NOT_INTACT`. The outcome downstream is
fail-closed: the publish fails, `_spent_by_another_run` returns False, and the result is exit 33.
The behaviour is still inconsistent.

**Fix:** Refuse with `STORE_LEDGER_NOT_INTACT` when the path exists but is not a file.

### IN44-03: Private helpers are reached across modules

**File:** `src/hayes_verify/run_service_entry.py:729`, `:875`, `:980`, `:925`

**Issue:** The entry calls `chain._canonical_document` and `request_contract._matches`.

**Fix:** Export public names for these helpers.

### IN44-04: Resume writes VALIDATED and AUTHORIZED at the resume instant before re-checking the authorization

**File:** `src/hayes_verify/run_service_entry.py:930-965`

**Issue:** Resume and SEAL_BLOCKED_SPENT append the missing accept events first. The log can then
record AUTHORIZED at an instant when the authorization is expired, changed or spent, immediately
followed by BLOCKED. This is ruled (R44-09, "Append, then drift, then auth"), so it is recorded
only. Any reader of the log should treat AUTHORIZED on a resumed run as "accepted at submission",
not "valid at this instant".

### IN44-05: The first clause of `LEDGER_LIMITATION` is false for ledgered runs

**File:** `src/hayes_verify/run_service_terminal.py:155-159`

**Issue:** "recorded as consumed only by this run's CONSUMED event" is untrue for any run that
consumed from Phase 44 on. The text is kept byte-unchanged by R44-02, so this is recorded only.

### IN44-06: The schema accepts a cause on a non-caused BLOCKED code

**File:** `schemas/run_service_terminal_record.schema.json:1048-1055`

**Issue:** BLOCKED `cause_code` is now string-or-null for every BLOCKED reason. The hand checker
`_cause_ok` stays stricter. This is ruled and pinned (R44-11, `HAND_STRICTER` `cause_code:set`), so
it is recorded only. External schema-only validators will accept a cause on, for example,
`SVC_APPLICABILITY_NOT_BOUND`.

---

_Reviewed: 2026-10-27_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
