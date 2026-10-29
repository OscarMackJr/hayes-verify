---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-29T03:11:00Z
depth: deep
scope: git diff cbde1d0759 92fd69d81b -- tests (gap plan 44-15)
files_reviewed: 3
files_reviewed_list:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
  - src/hayes_verify/run_service_entry.py
findings:
  critical: 0
  warning: 2
  info: 2
  total: 4
status: issues_found
---

# Phase 44: Gap-Closure Code Review 3 (plan 44-15)

**Reviewed:** 2026-10-29T03:11:00Z
**Depth:** deep
**Files Reviewed:** 3. The diff touches two files; `run_service_entry.py` is unchanged and was read
as the code under test.
**Status:** issues_found (no Critical)

## Summary

I reviewed the exact diff `git diff cbde1d0759 92fd69d81b -- tests/test_run_service_crash_matrix.py
tests/suite_estimates.json`: +1462/-0 on the crash matrix, and only the crash-matrix entry of the
estimates file changed. I traced every new helper against `_seal` (`run_service_entry.py:510-559`),
`_existing_run`'s RESUME, SEAL_BLOCKED_SPENT and FINISH_SEAL branches (`:995-1093`), and
`_run_opened`'s input-check, ledger-race and five FAILED seal call sites (`:1158-1285`).

**The central question.** Does each new completeness check fail when it should, for all six R44-51
paths? **Yes.** For each of the ten sources, I planted a write in memory **without** the 44-15 plant
wrapper, so the evidence does not rest on the matcher the tests themselves use. The plants were:
- a publish in the branch body before `_seal`;
- a publish after the seal;
- a dropped final event.

All twelve legs failed at the full completeness test's `observed == EXPECTED_...` line (probe leg A
below). These checks are sound for three reasons:
- The required set comes from the observed log (`log[prefix:]`).
- That log is compared against literal `EXPECTED_SEAL_BOUNDARIES` / `EXPECTED_FRESH_FAILED_BOUNDARIES`.
- The prefix is pinned to `EXPECTED_BOUNDARIES[:prefix]`.

Every store writer goes through `_publish_exclusive` (`run_service_store.py:383`, used at
`:562, :610, :649, :769, :822`), so the observation sees every write.

**Other things I checked and found no defect:**
- The SEAL and FRESH_FAILED checks do not blind each other.
- No row pins a value the code does not produce: the file reads `143 passed in 55.75s`.
- The AST by-hand checks and the dropped-row controls can fail. The executor's RED legs (iii) and
  (v) show this.
- `_seal_key` cannot fold two rows onto one key. The by-hand tests pin both the number range and
  the before/after parity.

**`globals()[...]` reliance.** Plain bare-name calls also look up module globals at call time, so a
`monkeypatch.setattr(entry, ...)` still reaches the seal and `_finishable` even if a refactor dropped
the `globals()[...]` form. Only an import-time alias or a local binding would stop the plant from
firing. In that case each phantom control fails loudly at its `== ["phantom.json", ...]` line, and
the frame-local lookup in the `finish` plant raises KeyError. I found no case where a refactor would
make a check pass silently.

**Findings.** Two Warnings concern claims that are stronger than what the controls enforce, not a
missed publish:
- **HR44-01.** The `spent` plant's 5-tuple also matches the resume-authorization call site.
- **HR44-02.** T-44-64's `_unfault_and_check` checks only the two attributes its own remover sets.
  The on-disk half of the `assembly_changed` and `bound_changed` faults does carry into the next
  invocation.

Two Info items follow.

**Not counted as new findings:** T-44-66's two paths, the VERIFY FAILED-interrupted arm and RESUME's
continuation to its seal, and the full-suite rerun. The plan lists them as not ruled, and the new
code does not make them worse.

**Evidence base.**
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
  tests/test_run_service_crash_matrix.py`, in the background: `143 passed in 55.75s`. Output:
  `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/hr44-cm.txt`.
- Probe script:
  `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/hr44-probe.py`.
  Output: `.../hr44-probe.txt`. The script:
  - installs the netblock and imports the test module as `cm`;
  - prints `entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py`,
    which is the right tree (T-1-28);
  - makes every rebinding through a `pytest.MonkeyPatch()` bound to `mp` and undoes it;
  - keeps its stores under the scratchpad with the prefix `hr44-` and removes them;
  - ends by printing `tracked files untouched: True`.

### Probe leg A (verbatim). Alternative plants, run against the full completeness tests

```
(A) input branch-body (_first_refusal) -> test_every_seal_write_boundary_has_two_rows: AssertionError at line 2556 ...: assert observed == EXPECTED_SEAL_BOUNDARIES
(A) resume_auth branch-body (_resume_authorization_refusal) -> ...: AssertionError at line 2556 ...
(A) spent branch-entry (decide) -> ...: AssertionError at line 2556 ...
(A) race branch-body (_spent_by_another_run) -> ...: AssertionError at line 2556 ...
(A) finish after final-event append (_envelope) -> ...: AssertionError at line 2556 ...
(A) assembly_changed branch-body -> test_every_fresh_failed_seal_write_boundary_has_two_rows: AssertionError at line 3199 ...: assert observed == EXPECTED_FRESH_FAILED_BOUNDARIES
(A) assembly_refused branch-body -> ...: AssertionError at line 3199 ...
(A) bound_changed branch-body -> ...: AssertionError at line 3199 ...
(A) package_refused after-seal -> ...: AssertionError at line 3199 ...
(A) raised after-seal -> ...: AssertionError at line 3199 ...
(A) BLOCKED final event missing -> test_every_seal_write_boundary_has_two_rows: AssertionError at line 2556 ...
(A) FAILED final event missing -> test_every_fresh_failed_seal_write_boundary_has_two_rows: AssertionError at line 3199 ...
```

## Warnings

### HR44-01: The `spent` phantom plant cannot tell SEAL_BLOCKED_SPENT from the resume-authorization seal. Both call sites produce the same 5-tuple, so "plants into that source's branch only" is not enforced (WARNING)

**File:** `tests/test_run_service_crash_matrix.py:2027-2040` (`SEAL_PLANTS["resume_auth"]`,
`["spent"]`) and `:2534-2546` (`sealing_publishing`); `src/hayes_verify/run_service_entry.py:1019-1024`
(the SEAL_BLOCKED_SPENT seal) and `:1040-1049` (the stage-3 refusal seal);
`44-15-PLAN.md:17` (must_haves truth) and `:911` (T-44-60, "each planting into that source only").

**Issue.**
- Both seals are called from `_existing_run`, with BLOCKED and `SVC_RESUME_AUTHORIZATION_REFUSED`,
  and with no exception being handled.
- The only part of the key that tells them apart is `cause_code`.
- `_resume_authorization_refusal` returns `SVC_AUTHORIZATION_ALREADY_CONSUMED` when the caller's
  `consumed_ids` holds the authorization id.
- So on a reachable input, the RESUME stage-3 seal produces exactly the `spent` key.

No test asserts that a plant is exclusive. Each control observes only its own path (`:2579`,
`:3223`). The planning probe `44-15-probe3` measured exclusivity once, and nothing re-checks it. The
completeness check itself is not weakened: it observes every publish whatever the matcher does.
What is overstated is the control's claim, which a mitigation cell names as its enforcing evidence.

**Repro (probe leg B, verbatim).** I installed `cm.install_seal_phantom(cm.SEAL_TABLE, "spent", mp)`.
I then started from `_crashed_case(4, "after")`, which holds no ledger record, and ran
`_run(..., consumed_ids=frozenset({AUTHORIZATION_ID}), now="2026-10-17T12:00:07Z")`:
```
(B) dispatched: ['RESUME']
(B) envelope: BLOCKED SVC_RESUME_AUTHORIZATION_REFUSED cause: SVC_AUTHORIZATION_ALREADY_CONSUMED
(B) ledger records: 0
(B) phantom.json published by the 'spent' plant at the RESUME site: True
```
The `spent` plant fired at the resume-authorization call site (`:1044`), not at SEAL_BLOCKED_SPENT.

**Fix.** Additive, test-only. Choose one or both:
- Put the caller's line in the key, so the two call sites are distinct. For example, take
  `sys._getframe(1).f_lineno` and check it against the line range of the matching `return
  globals()["_seal"](` statement. Find that range by AST over `inspect.getsource(entry._existing_run)`,
  not with a literal line number.
- Add an exclusivity assertion to each phantom control. Under the plant, observe **every** path of
  both tables, then assert `[p for p, names in observed.items() if "phantom.json" in names] ==
  [path]`. Add one extra leg for `spent` that drives the input above and asserts the phantom is
  absent.

Until then, T-44-60's "each planting into that source only" should cite the planning probe, not
the tests.

### HR44-02: T-44-64's `_unfault_and_check` asserts only what its own remover just set. The `assembly_changed` and `bound_changed` faults still carry into the next invocation, on disk (WARNING)

**File:** `tests/test_run_service_crash_matrix.py:3128-3162` (the faults; the on-disk writes are at
`:3140` and `:3147`), `:3165-3176` (`_remove_fresh_failed_fault`, `_unfault_and_check`);
`44-15-PLAN.md:917` (T-44-64: "a FAILED fault plant leaks into the next invocation, so a row
measures the plant instead of recovery", mitigated by `_unfault_and_check`).

**Issue.** There are two problems.
1. **The check is tautological against the real remover.** `_unfault_and_check` calls
   `_remove_fresh_failed_fault`, which unconditionally sets `fixture_run.build_document` and
   `store.publish_package`. It then asserts those same two attributes. It fails only if the remover
   itself is stubbed out, which is what red leg (vii) does. A fault that rebinds any other seam
   passes it.
2. **Half of two faults is not in memory at all.** The `assembly_changed` fault writes `b"{}"` into
   the case repository's `docs/demo3/CRITERIA_RULING_RECORD.json`, and the `bound_changed` fault
   appends `b"\n"` to it. Nothing reverts either write. The next invocation of rows 63-66 and 71-74
   therefore runs over a changed tree.

Today's recovery actions do not read the bound files, so the pinned rows are correct. But the threat
T-44-64 names is "a row measures the plant instead of recovery", and for these eight rows the
mitigation it cites cannot see the part of the plant that persists. Under CLAUDE.md's rule, that
mitigation cell is only partly backed by an executable check.

**Repro (probe legs D and D2, verbatim).**

Leg D runs `_seal_case` and then `_run_sealing` with `FRESH_FAILED_TABLE`, then reads the case's
criteria file:
```
(D) assembly_changed: in-memory originals back: True | criteria bytes unchanged: False | bound files unchanged per entry: False
(D) bound_changed: in-memory originals back: True | criteria bytes unchanged: False | bound files unchanged per entry: False
```

Leg D2 rebinds `FRESH_FAILED_TABLE["fault"]` in memory to the real fault plus a leaked
`entry._bound_files_unchanged = lambda *a, **k: False`, then runs
`test_fresh_failed_matrix_rows(row 79)`:
```
(D2) row 79 with a leaked _bound_files_unchanged: returned
```

**Fix.** Additive, test-only:
- Have `_unfault_and_check` compare a snapshot, not the remover's own targets. Snapshot the `entry`,
  `store` and `fixture_run` module dicts before the fault is installed, and assert they are equal
  (by identity) after removal.
- Take the bound-file bytes into the same check. Either restore the five bound files from
  `entry_tests.REPO_ROOT` after the sealing invocation and assert `_bound_files_unchanged(...)` is
  True, or record in T-44-64 and in the SUMMARY that rows 63-66 and 71-74 deliberately measure
  recovery over a changed tree.

The second option is a disclosure the developer should see. A real FAILED seal of either kind does
leave a changed tree behind.

## Info

### HR44-03: The FINISH_SEAL source's completeness and phantom control cover only its SEALED arm. A write on FINISH_SEAL over a BLOCKED or FAILED terminal record is caught only by the per-row literal next-publishes assertion (INFO)

**File:** `tests/test_run_service_crash_matrix.py:1890` (`SEAL_STARTS["finish"] = (10, "after")`),
`:1921`, `:2519-2531` (the `_finishable` plant), `:2658`; `src/hayes_verify/run_service_entry.py:1060-1093`.

**Issue.**
- The `finish` source starts only from row 20's residue, a SEALED terminal record.
- FINISH_SEAL also runs over every BLOCKED and FAILED terminal record that this plan introduces:
  rows 46, 47, 50, 51, 54, 55, 58, 59 and each FAILED path's two middle rows.
- A write in that branch that depends on the record's state is invisible to both new completeness
  tests and to the `finish` phantom control.
- It is caught, but only by `test_seal_matrix_rows` / `test_fresh_failed_matrix_rows` asserting
  `driven["published"]` literally. No control shows that this assertion is load-bearing.

**Repro (probe leg E, verbatim).** I rebound `entry._finishable` to publish `phantom.json` only when
it is True and the stored record's `terminal_state != "SEALED"`:
```
(E) seal completeness: returned
(E) fresh FAILED completeness: returned
(E) finish phantom control: returned
(E) seal row 46: AssertionError at line 2658 in test_seal_matrix_rows: assert driven["published"] == SEAL_NEXT_PUBLISHES[row[0]], driven["published"]
```

**Fix.** Either:
- add a `finish_blocked` start, for example row 46's residue, as a sixth SEAL_TABLE source; or
- add a control that plants this publish and asserts a named row test fails.

Then the "FINISH_SEAL as its own source" claim covers the branch, and not just its SEALED arm.

### HR44-04: No control asserts plant exclusivity among sibling sources. It holds today only by probe (INFO)

**File:** `tests/test_run_service_crash_matrix.py:3216-3250` (the FRESH_FAILED control observes only
`paths=[path]`), `:2572-2603` (the SEAL control: the same, and it also does not check that the
FRESH_FAILED check stays blind under a SEAL plant).

**Issue.**
- `assembly_changed` and `bound_changed` seal byte-identical records (`:2729-2731`). The only thing
  that tells them apart is the exception part of the plant key.
- The suite never shows that one FAILED plant leaves the other four FAILED paths alone.
- HR44-01 shows that the same weakness is real for a BLOCKED pair.

**Repro (probe leg C, verbatim).** Under each FAILED plant, I observed all five FAILED paths:
```
(C) plant assembly_changed: phantom observed at ['assembly_changed']
(C) plant assembly_refused: phantom observed at ['assembly_refused']
(C) plant bound_changed: phantom observed at ['bound_changed']
(C) plant package_refused: phantom observed at ['package_refused']
(C) plant raised: phantom observed at ['raised']
```
The plants are exclusive today, but no test pins it.

**Fix.** Apply the exclusivity assertion from HR44-01 in both controls, across both tables.

---

_Reviewed: 2026-10-29T03:11:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
