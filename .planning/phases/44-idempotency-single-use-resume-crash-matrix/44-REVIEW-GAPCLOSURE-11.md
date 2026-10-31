---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-31T00:00:00Z
depth: deep
scope: gap plan 44-23 (commits e5b08c431f, a5b53403f9; diff 1be40f4b67..a5b53403f9)
finding_id_prefix: SR44-
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/run_service_entry.py
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 3
  info: 5
  total: 8
status: issues_found
---

# Phase 44: Code Review Report, gap closure 11 (plan 44-23)

**Reviewed:** 2026-10-31
**Depth:** deep
**Files Reviewed:** 3
**Status:** issues_found

## Summary

I reviewed the R44-106 src fix (`_finishable_beside_stray_package` and its FINISH_SEAL call site)
and the 44-23 test commit against `44-23-PLAN.md`, `44-23-SUMMARY.md` and rulings R44-13 and
R44-106..R44-109. I traced the helper through `_on_disk_state`, `recovery.RULES` (R5),
`_sealed_consistent`, `terminal.seal_problems`, `_bound_problems` and `_package_presence_ok`, and
through the `_residue` builder T2 uses.

I mechanically confirmed these points:
- The edits are exactly the plan's. The crash-matrix sha256 goes from `04a2bc69…` to `7d30fb26…`,
  and entry is `033f8ea8…` at both commit S and HEAD.
- The `-U0` hunk lists match the plan's ten crash-matrix hunks and three entry hunks.
- The numstats are `44 2`, `233 54` and `2 2`. The non-additive edits do not go beyond
  R44-109's E1-E8.
- The `elif` change (E7) adds only rows 84-85 and weakens no other row.
- `SC5_UNRULED_EXCEPTION_ROWS = ()` only removes exemptions.
- `EXTRA_SEAL_NEXT` changes only rows 84-85.
- Rows 84-85's next-invocation publishes are still compared exactly
  (`test_extra_seal_matrix_rows`, `driven["published"] == published`), so an extra publish on the
  new path would still be caught.

**Fail-open analysis of the helper.** With `package=None`, `_sealed_consistent` runs every
`seal_problems` check except package presence. Those checks are: chain intact, the single final
event last, citation, state, reason, instant, `stopped_at` against the log,
`terminal_record_problems`, and the manifest/run_id/request_digest binding. So the helper finishes
exactly what `_finishable` would finish if `package.json` were absent, restricted to:
- a FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` record with a null cause;
- ledger this run or absent;
- a log at EVALUATING, held jointly by the last_state and `stopped_at` checks (see SR44-01).

The only thing no check covers is the package itself: its bytes and its provenance (SR44-04).
That matches what the uncrashed VERIFY arm does, which also seals FAILED beside whatever package it
could not verify. The only final event the helper can ever produce is a FAILED event already
committed to by a durable record bound to this run's manifest. The run's later duplicates still go
to R4 REFUSE_NOT_INTACT, exit 33. I found no shape for which the helper yields SEALED, BLOCKED, a
foreign-manifest record, another run's ledger record, or a different reason. The exit code (31 for
FAILED) and `submission` RUN_OPENED follow the existing FINISH_SEAL convention. I found no
Critical.

**Defects found:**
- One load-bearing claim in the plan, the SUMMARY and threat row T-44-122 is false; I checked it
  in memory (SR44-01).
- The fix leaves a sibling record shape in the same defect class, and T2 pins it as intended
  (SR44-02).
- T2's refused legs do not prove that the helper was consulted (SR44-03).
- Docstring, record and dead-code items (SR44-04..08).

## Narrative Findings (AI reviewer)

## Warnings

### SR44-01: The "last_state is redundant because `_sealed_consistent` also refuses ACQUIRING" claim is false. last_state and `stopped_at` are jointly load-bearing.

**File:** `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-23-SUMMARY.md:95-97`.
The same claim appears in `44-23-PLAN.md:121-123`, in must_haves `44-23-PLAN.md:18` ("planner's
reading 2"), and in threat row T-44-122 at `44-23-PLAN.md:571`. Code:
`src/hayes_verify/run_service_entry.py:807-821`.

**Issue:** The SUMMARY says the last_state check is redundant because "every residue it refuses (a
log at ACQUIRING) is also refused by the `stopped_at` check and by `_sealed_consistent`". The
second half is false. T2's ACQUIRING leg is built by `_residue` with `stopped_at` defaulting to
the log's last state, so it is a log through ACQUIRING with a FAILED interrupted record whose
`stopped_at` is ACQUIRING. That record is fully consistent once the package is left out:
`_bound_problems` derives `expected_stopped_at` from `current_state(events[:-1])`, which is
ACQUIRING, and ACQUIRING is in `FAILED_STOPPED_AT`.

I checked this in memory with no store and no file written: `./.venv/Scripts/python.exe`,
building the manifest, events and record with `chain`/`terminal`, entry module resolved from this
repository. Result:

```
ACQUIRING ACQUIRING SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION sealed_consistent(pkg=None): True seal_problems none: () with pkg: ('TERMINAL_PACKAGE_PRESENCE_MISMATCH',)
CONSUMED  CONSUMED  SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION sealed_consistent(pkg=None): True ...
```

So for a log at ACQUIRING or CONSUMED with a self-consistent record beside a package, only the
last_state guard and the `stopped_at` guard refuse. Each is redundant only while the other is
present. The single-removal mutation design (S-state, S-stopped each "returned") cannot see this:
removing both makes the helper finish a FAILED record at ACQUIRING or CONSUMED beside a package.
Today only T2's ACQUIRING leg would catch that.

The record therefore tells a future maintainer two things that are not true: that last_state is
covered by `_sealed_consistent`, and that the seven guards can each be dropped. It also overstates
the "three independently load-bearing checks" framing used in T-44-122's mitigation.

**Fix:**
- Correct the record without editing the ruled src or test bytes. In the next review-disposition
  or secure-phase record, restate reading 2 as follows: "last_state and `stopped_at` are a jointly
  load-bearing pair; the ACQUIRING leg of `test_the_stray_package_finish_is_narrow_under_r44_106`
  kills their joint removal; `_sealed_consistent` does not refuse a log at ACQUIRING or CONSUMED
  whose record agrees with it".
- Optionally add a pair mutant (S-state+S-stopped, expected killed by T2 at the refused-leg
  assertion) to the 44-23 RED harness evidence.
- Changing the SUMMARY or plan text needs the orchestrator's or developer's call, because R44-109
  closes the edit list.

### SR44-02: The fix covers only `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`. A FAILED `SVC_RUN_RAISED_UNEXPECTEDLY` record beside a package still ends with no final event, and T2 pins that as intended.

**File:** `src/hayes_verify/run_service_entry.py:814` (reason check),
`src/hayes_verify/run_service_entry.py:1302-1327` (`_run_opened`: `publish_package`, then
`_seal(SEALED)`, then `except Exception` sealing FAILED RAISED), and
`tests/test_run_service_crash_matrix.py:9257` (T2 refused leg).

**Issue:** In `_run_opened`, the package is published at :1302 before `_seal(SEALED)` runs. Any
non-`StoreRefusedError` exception raised inside that `_seal` before its terminal publish lands in
the `except Exception` at :1320. Examples are a `MemoryError`, or a non-store exception escaping
`store.read_run`. That handler seals FAILED `SVC_RUN_RAISED_UNEXPECTEDLY` (null cause,
`stopped_at` EVALUATING) beside the already-published package.

A crash between that record's publish and its final event then leaves the same thing rows 84-85
used to leave: a consumed run with a durable FAILED record beside a package and no final event.
`_finishable` fails on TERMINAL_PACKAGE_PRESENCE_MISMATCH, and the helper refuses on the reason
check. The answer is STORE_LOG_NOT_INTACT, exit 33, forever. That is the SC5 failure R44-106 was
raised to remove.

T2's refused leg `("EVALUATING", "this", "SVC_RUN_RAISED_UNEXPECTEDLY", "EVALUATING", False)` now
pins that outcome as desired behaviour, and the M-reason mutant is counted as a kill. Reaching it
needs a fault after the package publish, and the crash matrix has no row for it: its `raised` and
`finish_failed` paths are package-free. So it is outside R44-106's literal question ("the
FAILED-interrupted seal of VERIFY_PACKAGE_THEN_SEAL"), but in its class.

**Fix:** Do not widen the reason check unilaterally; R44-106 scopes the src change "for this
purpose only". Record the residual and put it to the developer: either accept it, citing the
fault-only reachability, or widen the reason set to `{INTERRUPTED, RAISED_UNEXPECTEDLY}` and turn
the T2 leg into a finished leg. If it is accepted, the T2 leg's docstring should say that the
refusal is a ruled residual, not a safety property.

### SR44-03: T2's refused legs pass vacuously if the residue is refused before the helper. The in-tree tests never show that the helper was consulted.

**File:** `tests/test_run_service_crash_matrix.py:9238-9303`
(`test_the_stray_package_finish_is_narrow_under_r44_106`) and `:9306-9324`
(`test_the_stray_package_finish_is_load_bearing`).

**Issue:**
- Each refused leg asserts only `reason_code == "STORE_LOG_NOT_INTACT"`, exit 33 and an unchanged
  store. Those are also exactly the outcomes of any refusal before FINISH_SEAL. Examples are
  `_on_disk_state` raising STORE_LEDGER_NOT_INTACT, R2 or R4, or an earlier `not_intact` return in
  the FINISH_SEAL `try` at :1101-1114.
- If a later change moved any of these residues onto an earlier refusal, T2 would stay green. The
  helper's ledger, reason and `_sealed_consistent` checks would then have no in-tree test.
- Evidence that each refused leg reaches the helper (`FIRED CHECK: PASS 17/17`, the M-ledger,
  M-reason and M-consistent kills) exists only in the scratch harness `44-23-red.py`. That harness
  is not in the repository and does not run in the full suite.
- T3 disarms only the whole helper (to False). It cannot check the narrowness half.

**Fix:** In a later permitted test edit, wrap the helper with a delegating spy inside T2:

```python
calls: list[bool] = []
original = entry._finishable_beside_stray_package
def spy(state, event_bytes, event_name):
    answer = original(state, event_bytes, event_name)
    calls.append(answer)
    return answer
monkeypatch.setattr(entry, "_finishable_beside_stray_package", spy)
...
assert calls == [leg in finished], (leg, calls)  # consulted exactly once, with the expected answer
```

Do not bind it with `with ... as monkeypatch`, because the consumption-record sweep refuses that.
Alternatively, assert the dispatched action with the existing `dispatch_recorder` and require
`FINISH_SEAL` for every leg.

## Info

### SR44-04: The helper's docstring overclaims its target. It cannot tell the VERIFY arm's record from R11's, and it never looks at the package.

**File:** `src/hayes_verify/run_service_entry.py:795-805`

**Issue:**
- The docstring says the helper is "True exactly when FINISH_SEAL may finish the record the
  FAILED-interrupted arm of VERIFY_PACKAGE_THEN_SEAL publishes". The SEAL_FAILED_INTERRUPTED tail
  (R11, log at EVALUATING, no package) publishes a record with the same shape: the same reason,
  null cause and `stopped_at` EVALUATING.
- The helper also accepts any bytes at `package.json`. Examples are an empty file, another run's
  package, or the run's own valid golden package; T2's finished legs use the valid golden package.
- So an R11 record that later gains a package is finished too. That can happen through a
  concurrent in-flight fresh-path writer, or a planted file.
- Before 44-23 such a store was a permanent STORE_LOG_NOT_INTACT. Now one invocation returns a
  normal-looking FAILED exit 31 and appends to the store. Every later invocation is exit 33 again.

This matches what the uncrashed arm would do (D44-14: the outcome is fixed by the durable record),
so it is not a defect in behaviour. The docstring is the problem.

**Fix:** When src is next opened, reword it to "True when the stored FAILED interrupted record at
EVALUATING would be seal-consistent without the stored package, whatever that package's bytes or
origin". Until then, note it in the 44-23 review disposition.

### SR44-05: The `_sealed_consistent` docstring is stale about its callers.

**File:** `src/hayes_verify/run_service_entry.py:762-766`

**Issue:** It still says "`_on_disk_state` and `_finishable` each call it". There is now a third
caller, `_finishable_beside_stray_package` at :822. R44-109's src permission (2 lines changed) did
not cover this line.

**Fix:** Add the new helper to the list the next time src is permitted to change.

### SR44-06: `SC5_UNRULED_EXCEPTION_PROBLEMS` and its branch are now dead and no longer pinned.

**File:** `tests/test_run_service_crash_matrix.py:4100-4103`, `:4517-4518`

**Issue:** With `SC5_UNRULED_EXCEPTION_ROWS == ()`, the first branch of `extra_seal_row_problems`
cannot run. The deleted 44-16 pin asserted the problems constant's value; T4 does not.
`SC5_UNRULED_EXCEPTION_ROWS == ()` in T4 still prevents any effect, so this does not weaken
anything.

**Fix:** None needed now. If the branch is ever re-armed, re-pin the problems constant in the same
edit.

### SR44-07: 44-SECURITY.md rows cite a test that no longer exists.

**File:** `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md` (rows
T-44-76, T-44-83, T-44-83b, T-44-83c, SC5-R44-56, per `44-23-SUMMARY.md:134-136`)

**Issue:** E8 deleted `test_sc5_is_not_met_for_rows_84_and_85_under_r44_56`. Until the next
gsd-secure-phase re-points these rows, each is a mitigation naming an enforcing check that is not
in the tree, which is the CLAUDE.md § Threat models failure class. R44-109 permits the order, so
this is a tracking note.

**Fix:** The next gsd-secure-phase must re-point every row to T4 or T1 before re-verification.
Check it with `grep -c test_sc5_is_not_met_for_rows_84_and_85_under_r44_56 44-SECURITY.md`, which
should print 0.

### SR44-08: Live test docstrings now state the opposite of tested behaviour.

**File:** `tests/test_run_service_crash_matrix.py:5051`, `:5755`, `:7246`, `:8574`

**Issue:** Four of the twelve "historical" texts R44-109 left unedited are docstrings of tests
that still run. They are not section comments. Each says "SC5 is not met for rows 84-85 under
R44-56", while those same tests now require rows 84-85 to end in their final event. The 44-23
block header at :9149-9161 says it supersedes them, but someone reading only one test's docstring
will not see that.

**Fix:** None under R44-109. Include these four in any future "update comments" ruling.

---

_Reviewed: 2026-10-31_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
