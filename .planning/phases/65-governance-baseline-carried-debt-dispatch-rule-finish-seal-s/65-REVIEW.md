---
phase: 65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s
reviewed: 2026-11-27T02:09:43Z
depth: deep
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/run_service_entry.py
  - tests/test_run_service_applicability_pin.py
  - tests/test_run_service_crash_matrix.py
findings:
  critical: 0
  warning: 2
  info: 5
  total: 7
status: issues_found
---

# Phase 65: Code Review Report

**Reviewed:** 2026-11-27T02:09:43Z
**Depth:** deep
**Files Reviewed:** 3
**Status:** issues_found

Scope: `git diff 5d681a0817860c82775469376aec2196f809d400 379812a7cc2656b3ef341aaf356de0364cd40f38 -- src tests`.
That is commits 375367d930, 0192df5e88, edc3132a4c, 77ef5316e9 and fa08296818. The commit-message fallback was not used.

Already ruled and not re-reported: the `test_ems_v2_output_regen.py` byte-pin red (R65-E1/R65-E2, gap Phase 65.1),
CR641-I1..I4 (D65-04), and the `str`-subclass residual (OQ6). The residual's reachability is noted in IN-01 only, as the
caller asked.

## Summary

Evidence gathered (read-only):

- `ruff check` passes on each of the three files, run one at a time.
- `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_applicability_pin.py`
  gave `24 passed in 14.92s` (EXIT=0). Before the run, the check for a running venv python printed 0.
- Two in-memory probes, kept in the session scratchpad. They are not part of the repository, and no file in the tree
  was mutated:
  - `probe65.py` drives `_applicability_bound` with odd element types.
  - `probe65b.py` exec's copies of `_applicability_bound` with one exact-type clause loosened at a time.

**The FINISH_SEAL stop (DDEBT-01) is correct on every path that reaches it.**
- It is the first statement of the branch. It is evaluated before `_canonical_document`, `event_for` and both arms.
- It returns the existing `SVC_APPLICABILITY_NOT_BOUND` envelope, which maps to exit 34, and writes nothing.
- It uses the stored manifest.
- `run()` calls `_existing_run` before `_pre_run_applicability_refusal`, so on an existing run the refusal can only come
  from this stop.
- RESUME is unaffected: it goes through `_run_opened`, then `_INPUT_CHECKS`. VERIFY keeps its 64.1 clause, and replay
  keeps its own call.

**The exact-type predicate (DDEBT-02) closes CR641-W1.** For plain `json.loads` input the outcome is unchanged on every
call site.

**The disarms follow the repository rules.** Every one is `pytest.MonkeyPatch()` with `undo()` in `finally`, or an
exec'd copy. There is no `with ... as monkeypatch`, and there is no on-disk mutant.

**The crash-matrix override is confined to rows 46/47.** Row ids are globally unique: SEAL 45-62, FRESH_FAILED 63-82,
EXTRA 83-104. The `finish_blocked` set-up now returns `{}`, so rows 101/102 finish with the bound set, while the
BLOCKED-building invocation keeps the seam set. `_r44_106_drive` only drives EXTRA rows 84-86 (`verify_failed`, whose
overrides are `{}`), so it needed no edit.

No critical defect was found. Two warnings remain:

- **CR65-W1.** The new FINISH_SEAL call site lets an exception escape `run()` where it should refuse. This was measured.
- **CR65-W2.** The exact-type load-bearing leg proves the five clauses only together. Three of them are each the sole
  guard against a distinct plant that no behavioural test drives. This was measured.

## Warnings

### CR65-W1: `_applicability_bound` is documented "Never raises" but raises; at the new FINISH_SEAL stop the exception escapes `run()` instead of refusing exit 34

**File:** `src/hayes_verify/run_service_entry.py:577`, `:596`, `:599-602`, `:1438-1447`

**Issue.** The predicate catches only `TypeError` around `sorted(applicability_records)`. It catches nothing around
`citations[0] != wanted` or `control_ids != manifest.get("control_ids")`. The exact-type checks cover the containers
only; the keys and citation values may be any object.

Measured in memory with `probe65.py`, starting from the pinned records:

- A citation value `Boom(str)` whose `__eq__` raises: `RuntimeError` escaped the predicate.
- A record key `BadLt(str)` whose `__lt__` raises `ValueError`: `ValueError` escaped, because only `TypeError` is caught.

Each call site handles the exception differently:

- **FINISH_SEAL stop (new in this phase, `:1441`).** It sits inside a `try` that catches only `store.StoreRefusedError`
  (`:1534`). The exception therefore propagates out of `_existing_run` and out of `run()`. Before this phase,
  FINISH_SEAL never read the applicability records, so this is a new raise on that path.
- **VERIFY (`_verified_rebuild`).** Wrapped in `except Exception`, so the run fails closed and seals FAILED.

**Failure scenario.** An in-process caller of `run()` finishes a crashed run, passing records whose key type has a
raising `__lt__`. `run()` raises `ValueError`. It does not return the D65-01 envelope (`SVC_APPLICABILITY_NOT_BOUND`,
exit 34, run left open). Nothing is written, so this is fail-closed and not fail-open. But it breaks the predicate's
"Never raises" contract and the D65-01 outcome.

`main` is not affected, because it passes only `json.loads` output. Reachability is the same as CR641-W1:
in-process `run()` only.

**Fix.** Make the predicate total. Exact-type-check every element it compares, or catch broadly at the comparisons:

```python
for record in applicability_records.values():
    ...
    try:
        if (
            type(citations) is not list
            or len(citations) != 1
            or type(citations[0]) is not dict
            or any(type(v) is not str for v in citations[0].values())
            or citations[0] != wanted
        ):
            return False
    except Exception:  # noqa: BLE001 -- the predicate never raises
        return False
try:
    if any(type(key) is not str for key in applicability_records):
        return False
    control_ids = sorted(applicability_records)
except Exception:  # noqa: BLE001
    return False
```

Add a FINISH_SEAL test with a raising key or value that asserts the exit-34 envelope and an unchanged store. The
`type(v) is not str` / `type(key) is not str` checks would also close the OQ6 residual (IN-01). That fold needs a
ruling first (OQ6).

### CR65-W2: the exact-type load-bearing leg proves the five clauses only together; three are each the sole guard against an undriven plant

**File:** `tests/test_run_service_applicability_pin.py:813-823`, `:841-870` (EXACTLEG), `:784-810` (SUBTEST)

**Issue.** EXACTLEG reverts all five `EXACT_TYPE_LOOSENINGS` at once and shows that `_LyingRecord` reaches SEALED. The
plant only exercises the record-level pair. `probe65b.py` loosened one clause at a time against four plants. The grid
below shows `True` where the plant passes, i.e. is accepted:

| Loosened clause | lying `.get` record | lying `list` citations | `__ne__` dict citation | `values()`-override records |
|---|---|---|---|---|
| none (real) | False | False | False | False |
| `type(applicability_records)` | False | False | False | **True** |
| `type(record)` | False | False | False | False |
| `dict.get(record, ...)` | False | False | False | False |
| `type(citations)` | False | **True** | False | False |
| `type(citations[0])` | False | False | **True** | False |
| all five | True | True | True | True |

What the grid shows:

- **Top-level records clause.** It alone stops a records subclass whose `values()` returns bound records over miscited
  storage. No test drives that plant.
- **Citations-list clause.** It alone stops a `list` subclass whose `__getitem__`/`__len__` lie. No test drives that
  plant.
- **`citations[0]` clause.** It alone stops a `dict` subclass with `__ne__` returning False. No test drives that plant.
- **`type(record)` and `dict.get(record, ...)`.** They are redundant with each other against the one plant that is
  driven, so neither is shown to matter on its own.

EXACTAST (`:873`) pins the text of all five, so a literal revert is caught. But a semantic weakening is not. For
example, `type(citations) not in (list, LyingList)` passes EXACTAST, because it is no longer a single `IsNot`
compare, so the subject drops out of `exact`. The assertion `EXACT_TYPE_SUBJECTS <= exact` would catch that one. A
weakening that keeps the `is not` compare and adds an `and False` after it would not be caught. No behavioural test
would fail in either case.

**Failure scenario.** A later edit shortens the citations check to `isinstance(citations, list)` and rewrites the
compare so that EXACTAST still matches the shape it looks for. SUBTEST and EXACTLEG stay green, and the lying-list
bypass reopens on VERIFY.

**Fix.** Replace the all-at-once leg with a parametrised one: one plant per clause (the four above), each with only
its own clause loosened. Assert SEALED when the clause is loosened and FAILED interrupted when it is restored. Add
these plants to SUBTEST's fresh-run and VERIFY legs.

## Info

### CR65-IN-01: the OQ6 `str`-subclass residual is reachable on every call site through in-process `run()`

**File:** `src/hayes_verify/run_service_entry.py:596`

**Issue.** Measured with `probe65.py`. A citation whose `ems_commit` is `Liar(str)` (`__eq__` → True, content
`"1"*40`) makes `_applicability_bound` return **True** over the miscited value. The predicate is shared, so the
bypass reaches:

- the fresh pre-run check;
- `_INPUT_CHECKS`, on the fresh tail and on RESUME;
- the VERIFY clause;
- the new FINISH_SEAL stop;
- replay.

It is not reachable through `main`, because `json.loads` yields plain `str`. Reported only as the caller asked; it
stays under OQ6/D65-04.

**Fix.** If ruled in: `type(v) is str` on each citation value and each key (see CR65-W1).

### CR65-IN-02: the subclass outcomes for RESUME, replay and FINISH_SEAL are named but not tested

**File:** `tests/test_run_service_applicability_pin.py:784-810`

**Issue.** 65-05-SUMMARY.md § Changed outcomes rows 2, 4, 5 and 6 come from call-site analysis. The SUMMARY says so;
only rows 1 and 3 are driven, by SUBTEST. Under CLAUDE.md's named-check rule, those four outcomes rest on reasoning
alone.

**Fix.** Extend SUBTEST with `_LyingRecord` legs:

- RESUME seals BLOCKED NOT_BOUND, exit 30;
- FINISH_SEAL refuses with exit 34 and leaves the store unchanged;
- replay of a SEALED run gives `REPLAY_APPLICABILITY_NOT_BOUND`.

### CR65-IN-03: `_existing_run` docstring does not mention the new FINISH_SEAL outcome

**File:** `src/hayes_verify/run_service_entry.py:1294-1297`

**Issue.** The docstring still says that FINISH_SEAL appends the final event when `_finishable` or
`_finishable_beside_stray_package` holds, "else `STORE_LOG_NOT_INTACT`". The exit-34 refusal that now precedes both
is missing.

**Fix.** Add: "FINISH_SEAL first refuses `SVC_APPLICABILITY_NOT_BOUND` (exit 34, nothing written, run left open) when
`_applicability_bound` does not accept the supplied set (D65-01, D65-02)".

### CR65-IN-04: the stop masks store-corruption diagnosis while the set is unbound

**File:** `src/hayes_verify/run_service_entry.py:1438-1447`

**Issue.** The stop runs before the `record[...]` / `event_for` reads and before both arms. A residue that is not
intact (a malformed terminal record, or one neither arm accepts) used to report `STORE_LOG_NOT_INTACT` (exit 33).
Supplied with an unbound set, it now reports exit 34. The operator then supplies the bound set and only then learns
that the store is corrupt.

This order is what D65-02 ruled ("before either arm"). Nothing is written, so it is recorded, not challenged.

**Fix.** None required. Optionally, state in the docstring that intactness is judged only after binding.

### CR65-IN-05: the R65-01 override and FINLEG rely on implicit invariants

**Files:**
- `tests/test_run_service_crash_matrix.py:2328`, `:2487`, `:5653`
- `tests/test_run_service_applicability_pin.py:615-670`, `:673-734`

**Issue.**

- **Crash-matrix override.** `row[0] in R65_01_BOUND_FINISH_ROWS` is tested without checking `table is SEAL_TABLE`.
  Confinement therefore depends on row ids staying unique across tables. That holds today (45-62 / 63-82 / 83-104).
  A future table numbered from 46 would silently drop its seam set.
- **FINLEG.** Its disarm is module-wide, not clause-specific. The armed legs cannot tell the stop's refusal from
  `_pre_run_applicability_refusal`, because both return the same envelope. Only `len(calls) == 1`, together with
  FINORDER, ties the call to the stop.
- **FINORDER.** It does not pin the test's polarity (`is not True`) or its arguments. Those are covered behaviourally,
  by FINTEST and FINLEG.

**Fix.**

- Crash matrix: guard with `table is SEAL_TABLE and row[0] in R65_01_BOUND_FINISH_ROWS`.
- FINLEG: record the caller frame (`sys._getframe(1).f_code.co_name == "_existing_run"`) in the counting stand-in.

---

_Reviewed: 2026-11-27T02:09:43Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
