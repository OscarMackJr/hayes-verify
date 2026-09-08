---
phase: 14-v1-0-debt-triage
plan: 03
subsystem: testing
tags: [pytest, tier-classification, evidence-envelope, tdd, red-green]

requires:
  - phase: 14-01
    provides: "the 19-row `14-DEBT-TRIAGE.md` census and its V1-11/V1-16 row classifications this plan discharges"
provides:
  - "V1-11 (N3) discharged: a reverse-direction tier-set assertion pins that no Phase 4 tier set can carry a code no upstream module declares"
  - "V1-16 (T-3-37) discharged: a test reading envelope['detail']['by_code'] for the first time, proving _merge_detail's additive merge is load-bearing"
affects: [14-07]

tech-stack:
  added: []
  patterns:
    - "Floor-plus-two-sided-set-difference-plus-mandatory-non-vacuity gate shape, applied to N3's reverse direction"
    - "Two-mutation RED discipline (last-write-wins, key-kept-values-discarded) to prove a second assertion is load-bearing beyond the first"

key-files:
  created: []
  modified:
    - tests/test_aa4_run_orchestration.py
    - tests/test_aa4_real_evidence.py

key-decisions:
  - "N3's reverse leg is a sibling function (test_upstream_tier_sets_classify_no_code_no_module_declares), not a second leg inside the forward test, per 14-PATTERNS.md's own naming guidance and the plan's action text"
  - "T-3-37's test reads the real D3-04 envelope for the shared-code shape (Part 1) but drives _merge_detail directly for the value-survival assertion (Part 2), because the real D3-04 path hard-codes {} as every dependent check's detail (aa4_real_evidence.py:760-763) and cannot itself distinguish a values-discarded mutation from correct behavior"

patterns-established: []

requirements-completed: [DEBT-02]

duration: 30min
completed: 2026-09-08
---

# Phase 14 Plan 03: N3 and T-3-37 Missing-Assertion Closure Summary

**Added a reverse-direction tier-set assertion (V1-11/N3) and a first-ever read of `envelope['detail']['by_code']` (V1-16/T-3-37), both RED-observed against real production mutations before being believed; no production file changed.**

## Performance

- **Duration:** ~30 min
- **Tasks:** 2 completed
- **Files modified:** 2 (both test files; `git diff --quiet -- src/` exits `0`)

## Accomplishments

- `tests/test_aa4_run_orchestration.py::test_upstream_tier_sets_classify_no_code_no_module_declares`
  discharges V1-11 (N3): proves every code in either Phase 4 tier set is declared by at least one
  of the three upstream modules, with a mandatory synthetic non-vacuity control.
- `tests/test_aa4_real_evidence.py::test_envelope_by_code_keeps_every_contributing_checks_detail`
  discharges V1-16 (T-3-37): reads `envelope['detail']['by_code']` for the first time anywhere
  under `tests/`, proving `_merge_detail`'s additive per-code merge is load-bearing against two
  distinct mutations.
- Three RED captures taken and recorded verbatim below, each against a real unrepaired condition.
- `git diff --quiet -- src/` exits `0` after both tasks; no production file changed for the whole
  plan.

## Task Commits

Each task was committed atomically:

1. **Task 1: N3 — the reverse-direction tier-set assertion** - `d22e31def9` (test)
2. **Task 2: T-3-37 — read envelope['detail']['by_code'] and make `_merge_detail` load-bearing** - `03b81f4ab8` (test)

_Both tasks are pure test additions; no `feat`/`refactor` commit exists because no production file
was touched (see § Named Non-Actions and the RED-capture record below for why the reverts left no
trace)._

## Files Created/Modified

- `tests/test_aa4_run_orchestration.py` — added
  `test_upstream_tier_sets_classify_no_code_no_module_declares`, a sibling to the existing forward
  leg. Diff is additions-only (35 lines); the pre-existing forward leg's body is byte-identical.
- `tests/test_aa4_real_evidence.py` — added
  `test_envelope_by_code_keeps_every_contributing_checks_detail`. Diff is additions-only
  (61 lines).

## Decisions Made

- **N3 shape:** sibling function, not a second leg inside
  `test_upstream_tier_sets_classify_every_code_each_module_declares` — the two directions fail for
  different reasons, and a reader looking at a red run should see which direction broke from the
  test name alone (per the plan's own action text and `14-PATTERNS.md`).
- **T-3-37 fixture construction — the escape hatch the plan itself names.** The natural D3-04
  fixture (`provider.CommittedAuthorizationSource()` + `_empty_evidence_seam()`, the same shape
  `test_acquisition_not_attempted_never_outranks_its_cause` already uses) genuinely produces a
  shared code — `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` under all four dependent checks
  (`provenance_stamp`, `contract_conformance`, `evidence_source`, `promotion_boundary`) — confirmed
  by a one-off `print(by_code)` probe before writing any assertion (see verbatim probe output
  below). But `acquire_governed_evidence` hard-codes every one of those four checks' detail to the
  literal `{}` on that path (`aa4_real_evidence.py:760-763`, by design — there is nothing to
  inspect when the fixture evidence seam is never called). A mutation that discards check-level
  detail values while keeping the key (`detail_by_code.setdefault(code, {})[check_name] = {}`)
  would therefore be **indistinguishable from correct behavior** on that fixture alone: real
  output is already `{}` for all four. Per the plan's own instruction — "If no existing fixture
  produces one, say so in the SUMMARY and construct the minimal input that does, using the same
  helper the file already uses" — the shipped test's Part 2 calls `module._merge_detail` directly
  (the same helper `acquire_governed_evidence` itself calls) with two checks contributing
  distinguishable, non-empty synthetic detail under the same shared code, which is what makes the
  key-kept-values-discarded mutation loud. Part 1 (the real envelope read) still discharges "nothing
  under tests/ reads `envelope['detail']['by_code']`" and proves the shared-code shape is real, not
  hypothetical; Part 2 is what proves its values survive.

## Deviations from Plan

None (Rules 1-4) — the fixture-construction note above is not a deviation from the plan; it is the
plan's own explicitly-anticipated branch ("If no existing fixture produces one, say so..."),
exercised because the natural fixture's hard-coded `{}` details cannot alone discriminate the
second mutation.

## RED Captures (verbatim)

### Capture 1 — N3, one-off monkeypatch (removed before shipping)

Command:
```
./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "no_code_no_module_declares" --basetemp=.pytest-temp
```
With a temporary `monkeypatch.setattr(module, "UPSTREAM_TIER_TWO_REASON_CODES", module.UPSTREAM_TIER_TWO_REASON_CODES | {"BOGUS_UNDECLARED_CODE"})` at the top of the test (removed before commit — the shipped test carries only the synthetic non-vacuity control, no monkeypatch):

```
F                                                                        [100%]
================================== FAILURES ===================================
_________ test_upstream_tier_sets_classify_no_code_no_module_declares _________
...
        stale = combined - declared_union
>       assert stale == set(), (
            f"tier sets classify codes no upstream module declares: {sorted(stale)}"
        )
E       AssertionError: tier sets classify codes no upstream module declares: ['BOGUS_UNDECLARED_CODE']
E       assert frozenset({'B...CLARED_CODE'}) == set()
E
E         Extra items in the left set:
E         'BOGUS_UNDECLARED_CODE'
E         Use -v to get more diff

tests\test_aa4_run_orchestration.py:987: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_aa4_run_orchestration.py::test_upstream_tier_sets_classify_no_code_no_module_declares
1 failed, 54 deselected in 1.18s
```

Failure message names `BOGUS_UNDECLARED_CODE` as required. After removing the monkeypatch, both
`upstream_tier_sets` tests pass:
```
./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "upstream_tier_sets" --basetemp=.pytest-temp
..                                                                       [100%]
2 passed, 53 deselected in 0.36s
```
`git diff --quiet -- src/` exit code after Task 1: **0**.

### Capture 2 — T-3-37, mutation 1 (last-write-wins), applied to `_merge_detail` then reverted

Mutation applied at `src/hayes_verify/aa4_real_evidence.py:514`:
`detail_by_code[code] = {check_name: check_detail}` in place of
`detail_by_code.setdefault(code, {}).setdefault(check_name, check_detail)`.

Command:
```
./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_real_evidence.py -k "by_code" --basetemp=.pytest-temp
```
```
F                                                                        [100%]
================================== FAILURES ===================================
________ test_envelope_by_code_keeps_every_contributing_checks_detail _________
...
        shared_code = module.EVIDENCE_ACQUISITION_NOT_ATTEMPTED
        assert shared_code in by_code
        # Literal, not derived from the same call that produced it (the tautology class this repo
        # has already shipped twice).
>       assert set(by_code[shared_code]) == {
            "provenance_stamp",
            "contract_conformance",
            "evidence_source",
            "promotion_boundary",
        }
E       AssertionError: assert {'promotion_boundary'} == {'contract_co...enance_stamp'}
E
E         Extra items in the right set:
E         'evidence_source'
E         'contract_conformance'
E         'provenance_stamp'
E         Use -v to get more diff

tests\test_aa4_real_evidence.py:1019: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_aa4_real_evidence.py::test_envelope_by_code_keeps_every_contributing_checks_detail
1 failed, 58 deselected in 0.34s
```
Fails on the check-name-set assertion, as expected — last-write-wins leaves only the last
contributor's key.

### Capture 3 — T-3-37, mutation 2 (key-kept-values-discarded), applied to `_merge_detail` then reverted

Mutation applied at `src/hayes_verify/aa4_real_evidence.py:514`:
`detail_by_code.setdefault(code, {})[check_name] = {}` in place of the real body.

Command:
```
./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_real_evidence.py -k "by_code" --basetemp=.pytest-temp
```
```
F                                                                        [100%]
================================== FAILURES ===================================
________ test_envelope_by_code_keeps_every_contributing_checks_detail _________
...
        assert set(synthetic_detail_by_code[shared_code]) == {"provenance_stamp", "evidence_source"}
>       assert synthetic_detail_by_code[shared_code]["provenance_stamp"] == {
            "marker": "PROVENANCE-ONLY"
        }
E       AssertionError: assert {} == {'marker': 'PROVENANCE-ONLY'}
E
E         Right contains 1 more item:
E         {'marker': 'PROVENANCE-ONLY'}
E         Use -v to get more diff

tests\test_aa4_real_evidence.py:1037: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_aa4_real_evidence.py::test_envelope_by_code_keeps_every_contributing_checks_detail
1 failed, 58 deselected in 0.37s
```
Fails at the **value-check** assertion (the discarded-values-specific leg), not at the earlier
check-name-set assertion (which still passed under this mutation) — proving the check-name
assertion alone would not have caught this mutation, exactly as the plan requires.

After both reverts, `_merge_detail`'s body is confirmed byte-identical to its pre-plan form and
`git diff --quiet -- src/` exit code after Task 2: **0**.

### Non-vacuity probe (informational, not a RED capture)

Before writing any assertion, a temporary probe printed the real D3-04 envelope's `by_code`
verbatim (removed before any committed test existed):
```
BY_CODE_PROBE={"EVIDENCE_ACQUISITION_NOT_ATTEMPTED": {"contract_conformance": {}, "evidence_source": {}, "promotion_boundary": {}, "provenance_stamp": {}}, "EVIDENCE_AUTHORIZATION_EXPIRED": {...}, "EVIDENCE_AUTHORIZATION_NOT_ACTIVE": {...}, "EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE": {...}}
```
This confirmed the shared-code shape (four check names under one code) is real, and confirmed
their detail values are hard-coded `{}` — the fact that drove the Part 2 decision documented
above.

## Enforcing Tests Now in the Tree

- **V1-11 (N3):** `tests/test_aa4_run_orchestration.py::test_upstream_tier_sets_classify_no_code_no_module_declares`
- **V1-16 (T-3-37):** `tests/test_aa4_real_evidence.py::test_envelope_by_code_keeps_every_contributing_checks_detail`

## Verification

- `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py --basetemp=.pytest-temp` → `55 passed`
- `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_real_evidence.py --basetemp=.pytest-temp` → `59 passed`
- `./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_aa4_run_orchestration.py tests/test_aa4_real_evidence.py` → `All checks passed!`
- `git diff --quiet -- src/; echo "src-unchanged-exit=$?"` → `0`
- `git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md; echo "audit-unchanged-exit=$?"` → `0`
- Worktree-baseline command (14-01-PLAN.md Task 2 shape): `untracked: 250 >=245: True`,
  `wave2d_modified_tracked: 7 ==7: True`
- The Wave 2 four-state record gate
  (`tests/test_governance_coverage_phase_fourteen_checkpoint.py`) still passes: `3 passed`. Not
  re-opened, not re-ruled, not re-verified — only re-run to confirm this plan did not disturb it.
- No full-suite run taken in this plan, per budget (`14-07` holds the one budgeted run).

## Known Stubs

None.

## Threat Flags

None — both tasks add pure assertion functions to existing test files, reading only module
constants and fixture-built envelopes already committed to this repository. No new network,
credential, or live-evidence surface.

## Self-Check: PASSED
