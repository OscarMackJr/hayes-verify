---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-27T23:30:00Z
depth: standard
scope: gap-closure commit 024fe80430 (closes CR44-01 from 44-REVIEW.md)
files_reviewed: 2
files_reviewed_list:
  - src/hayes_verify/run_service_entry.py
  - tests/test_run_service_resume.py
findings:
  critical: 0
  warning: 1
  info: 2
  total: 3
status: issues_found
cr44_01: closed
---

# Phase 44: Gap-Closure Code Review Report (commit 024fe80430)

**Reviewed:** 2026-10-27T23:30:00Z
**Depth:** standard
**Files Reviewed:** 2 (plus `tests/suite_estimates.json` from the same commit, read in passing)
**Status:** issues_found (no Critical; CR44-01 is closed)

## Summary

The commit adds a digest condition to `_finishable`
(`src/hayes_verify/run_service_entry.py:751-770`). It also adds two tests: a named refusal test and
an in-memory load-bearing control (`tests/test_run_service_resume.py:952-1046`). The code is the fix
44-REVIEW.md proposed, unchanged. I traced it against `_on_disk_state`, `terminal.seal_problems`,
`chain._canonical_document`, `store.read_sealed_files`, the FINISH_SEAL call site and crash-matrix
rows 20-21. I found no new Critical and no new fail-open path. One Warning remains: the fix copies
the predicate instead of sharing it, and no test pins the two copies to each other. Two Info items.

None of WR44-01..09 or IN44-01..06 is made worse by this commit.

## Answers to the four questions

**1. Does `_finishable` refuse every unmatched-digest finish, and still accept every legitimate
one?** Yes to both.

- **It refuses every unmatched-digest finish.** After the append, `_on_disk_state` (`:719-732`)
  would compute `seal_intact` over the stored events plus the new final event. FINISH_SEAL builds
  that event with `chain.event_for` from the same sequence and previous-hash inputs that
  `store.append_event` derives. Over those events, `seal_intact` requires:
  - `verify_chain == ()`, which is the first check inside `seal_problems`;
  - a final last state, which `seal_problems` enforces through `_is_final` and the
    last-position check;
  - `seal_problems == ()`;
  - `record is not None and (package is None or record.package_sha256 == sha256(package))`.

  `_finishable` now evaluates exactly that conjunction, on the same terminal and package bytes, with
  the would-be event appended. So FINISH_SEAL appends only when the next call's `seal_intact` would
  be True. The CR44-01 residue (SEALED record citing X, `package.json` holding Y, sha256(Y) != X)
  returns False at `:768-770`. The call site then returns `not_intact` at `:1006-1007` before
  `store.append_event` at `:1008`.
- **It still accepts every legitimate finish.**
  - **SEALED.** `_seal` builds `package_sha256 = sha256(record_bytes(package))`
    (`run_service_terminal.py:351`). The main path publishes `record_bytes(document)` (`:1187`) and
    then calls `_seal(package=document)` (`:1196-1202`). VERIFY_PACKAGE_THEN_SEAL calls `_seal` only
    after `record_bytes(rebuilt) == found["package"]` (`:1031`). In both cases the cited digest
    equals sha256 of the on-disk bytes.
  - **FAILED or BLOCKED.** The terminal has no package. `package is None`, so the new leg is True.
  - **Crash-matrix rows 20-21** (`tests/test_run_service_crash_matrix.py:190-191`, crash after
    `terminal.json` / before `0007-SEALED.json`) leave the matching package on disk and still
    finish SEALED, exit 0.
  - **Positive control:** `test_a_terminal_record_without_its_final_event_is_finished` (`:427`)
    finishes a matching package with `_checker(state) == ()`.

**2. Can the fix raise?** No. The "Never raises" docstring holds.

- `chain._parsed_dict` (`run_service_chain.py:307-317`):
  - returns None for non-bytes;
  - catches `UnicodeDecodeError`, `ValueError` and `RecursionError` from `json.loads`, which
    covers the 3.12 int-digit limit, a ValueError;
  - returns None for any non-dict.
- `_canonical_document` (`:320-330`) catches `TypeError`, `ValueError` and `RecursionError` from
  `record_bytes`. A NaN literal is ValueError. A lone surrogate raises `UnicodeEncodeError` on
  `.encode("utf-8")`, which is a ValueError subclass.
- `record.get` runs only when `record` is a dict, because the `record is not None` test
  short-circuits first.
- `chain.sha256_hex(package)` runs only when `package` is not None. `store.read_sealed_files`
  (`run_service_store.py:677-693`) returns only `bytes | None`.
- `seal_problems` is documented and implemented as total.

**3. Can the tests fail, and is the in-memory leg load-bearing?** Yes to both.

- **The refusal test can fail.**
  `test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished` asserts exit 33,
  `STORE_LOG_NOT_INTACT`, a byte- and mtime-identical store, no publish, and last event
  `0006-EVALUATING.json`.
  - Under the pre-fix body, the same residue produces SEALED, exit 0 and `0007-SEALED.json`. The
    disarmed leg of the companion test demonstrates exactly that, so the refusal test is not
    vacuous.
  - `names == []` means something. `store.append_event` writes through `_publish_exclusive`
    (`run_service_store.py:610`), which `_record_publishes` records.
- **The in-memory leg is load-bearing.** It differs from WR44-09. The production call site invokes
  `globals()["_finishable"](...)` (`run_service_entry.py:1006`), so `monkeypatch.setattr(entry,
  "_finishable", pre_fix)` rebinds the exact name production resolves.
  - `pre_fix` is byte-for-byte the removed body from the diff.
  - Each leg builds a fresh case directory, because `_case` uses a `_UNIQUE` counter.
  - The disarmed leg asserts SEALED, exit 0 and `0007-SEALED.json`, then exit 33 on the next call.
    That reproduces CR44-01 end to end.
  - The restored leg asserts refusal again, with the store byte-identical.

**4. Does the fix introduce a new fail-open path?** No.

- The change only adds a conjunct after an existing `!= () -> False` gate, so it can only turn True
  into False. FINISH_SEAL's refusal outcome is the pre-existing `not_intact` envelope, which writes
  nothing.
- No routing in `run_service_recovery.decide` changed.

## Warnings

### GC44-01: The digest predicate is copied, not shared, and no test pins `_finishable` to `seal_intact` (WARNING)

**File:** `src/hayes_verify/run_service_entry.py:729-732` and `:766-770`

**Issue:** CR44-01 existed because FINISH_SEAL's admission predicate had drifted from the
`seal_intact` predicate that the next call judges by. The fix restores agreement by pasting a second
copy of the same expression:
`record is not None and (package is None or record.get("package_sha256") == chain.sha256_hex(package))`.

Nothing ties the two copies together. A future change to one copy would reopen the
one-call-SEALED-then-permanent-33 failure without failing any test, for example a content check,
a different digest field, or a normalisation. The only guard on the relation is that the two
functions happen to look alike today. The new tests pin one residue, not the equivalence.

**Fix:** Make both call sites use one helper. The two copies then cannot diverge:
```python
def _sealed_consistent(*, manifest_bytes, events, terminal_bytes, package) -> bool:
    """seal_problems is () and, when a package is present, the record cites its sha256 (D44-08)."""
    if terminal.seal_problems(
        manifest_bytes=manifest_bytes, events=events,
        terminal_bytes=terminal_bytes, package_bytes=package,
    ) != ():
        return False
    record = chain._canonical_document(terminal_bytes)
    return record is not None and (
        package is None or record.get("package_sha256") == chain.sha256_hex(package)
    )
```
`_on_disk_state` would call it with the stored events. `_finishable` would call it with
`(*state["events"], (event_name, event_bytes))`. Alternatively, keep the copies and add a test
asserting, for every FINISH_SEAL residue in the resume and crash-matrix fixtures, that
`_finishable(...)` equals the post-append `seal_intact`.

## Info

### GC44-02: `record is not None` is unreachable as a refusal once `seal_problems == ()` (INFO)

**File:** `src/hayes_verify/run_service_entry.py:768`

**Issue:** When `seal_problems` returns `()`, its `_bound_problems` branch has already accepted the
terminal bytes as the canonical record bound to the final event. So `_canonical_document` cannot
return None at that point, and the conjunct never decides the result. It is harmless
defense-in-depth, mirrored from `:729-730`, but no test can make it load-bearing.

**Fix:** None required. If GC44-01's helper is adopted, add a one-line comment there that it is
defensive.

### GC44-03: The resume estimate halved while the test count grew (INFO)

**File:** `tests/suite_estimates.json:122-123` (same commit, outside the declared file list)

**Issue:** The estimate went from `31 passed in 17.76s` to `33 passed in 8.23s`. Two tests were
added, each building three or two fresh stores, yet the time halved. The new figure reflects
machine conditions rather than the suite. Shard planning runs close to the 3600 s bound (project
memory notes shard 4 finished 13 s under it), and an optimistic estimate moves weight
toward an already-full shard.

**Fix:** Record the larger of the old and new measurements, or re-measure under the shard
conditions, before the next shard rebalance.

---

_Reviewed: 2026-10-27T23:30:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
