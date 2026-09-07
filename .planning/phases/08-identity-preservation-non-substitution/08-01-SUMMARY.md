---
phase: 08-identity-preservation-non-substitution
plan: 01
subsystem: stream_adapter_cpp3 (CPP3 portfolio evidence adapter)
tags: [cr-01, fail-closed, regression-test, red-observation]
dependency-graph:
  requires: []
  provides:
    - "CR-01 closed: PORT_CPP3_CITATION_SET_DIVERGED fires when a CPP3 record drops review_git_blob_oid"
    - "Regression test observed RED against the unrepaired adapter, verbatim output recorded"
  affects:
    - "08-02 (CPP3 evidence identity binds to review_git_blob_oid): no longer inherits a fail-open arm"
tech-stack:
  added: []
  patterns:
    - "Derive declared_fields from the record via membership test, never assume a literal (mirrors required_evidence_commits' own derivation two lines above)"
key-files:
  created: []
  modified:
    - src/hayes_verify/stream_adapter_cpp3.py
    - tests/test_stream_adapter_cpp3.py
decisions:
  - "Task 1's new test's manifest_only assertion was written first as a direct `in` membership
     check, and corrected mid-plan (still inside Task 2) to the sibling test's own
     `any(... in entry for entry in manifest_only)` shape, once Task 2's repair revealed
     manifest_only entries are lists of lists (one list per contributing call to _record).
     The RED observation recorded below was captured before this correction and is unaffected --
     the failure it captured was on the earlier primary_reason assertion, never reached the
     manifest_only line."
requirements-completed: []
metrics:
  duration: ~35min
  completed: 2026-09-02
---

# Phase 8 Plan 01: Close CR-01 (CPP3 citation-set divergence fail-open arm) Summary

Repaired `stream_adapter_cpp3.py`'s `declared_fields` construction so that dropping
`review_git_blob_oid` from a CPP3 record now fires `PORT_CPP3_CITATION_SET_DIVERGED` -- a gate that
was measured structurally incapable of firing for that field before this plan, and is proven closed
by a regression test observed RED against the unrepaired adapter first.

## What Was Built

**Task 1** added `test_a_record_that_no_longer_declares_review_git_blob_oid_diverges` to
`tests/test_stream_adapter_cpp3.py`, a sibling of the existing
`test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges`. It deletes
`review_git_blob_oid` from `_good_snapshot()`'s parsed record (rather than a
`required_evidence_commits` key) and asserts `PORT_CPP3_CITATION_SET_DIVERGED` fires. Run in
isolation against the unrepaired adapter, it failed exactly as CR-01 predicted (`primary_reason`
resolved `None`, not the divergence code) -- see § RED Observation below. `src/hayes_verify/
stream_adapter_cpp3.py` was not touched in this task.

**Task 2** replaced the unconditional `{"review_git_blob_oid"}` literal in
`build_cpp3_stream_envelope`'s `declared_fields` union with a presence check against
`primary_record` -- membership, never truthiness -- mirroring the `required_evidence_commits`
derivation two lines above it in the same block. A comment immediately above the construction names
CR-01 and `07-VERIFICATION.md` § Post-Review Corrections as its origin and states the
membership-not-truthiness choice is deliberate. No new `PORT_` reason code was introduced; the
repaired arm reports through the existing `PORT_CPP3_CITATION_SET_DIVERGED`.

## RED Observation (Task 1's required non-vacuity demonstration)

**`test_a_record_that_no_longer_declares_review_git_blob_oid_diverges`, observed RED against the
unrepaired adapter (before any change to `src/hayes_verify/stream_adapter_cpp3.py`):**

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 23 items / 22 deselected / 1 selected

tests\test_stream_adapter_cpp3.py F

================================== FAILURES ===================================
_____ test_a_record_that_no_longer_declares_review_git_blob_oid_diverges ______

    def test_a_record_that_no_longer_declares_review_git_blob_oid_diverges():
        ...
        snapshot = _good_snapshot()
        parsed = snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]
        del parsed["review_git_blob_oid"]
        envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
>       assert envelope["primary_reason"] == module.PORT_CPP3_CITATION_SET_DIVERGED
E       AssertionError: assert None == 'PORT_CPP3_CITATION_SET_DIVERGED'
E        +  where 'PORT_CPP3_CITATION_SET_DIVERGED' = module.PORT_CPP3_CITATION_SET_DIVERGED

tests\test_stream_adapter_cpp3.py:475: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_stream_adapter_cpp3.py::test_a_record_that_no_longer_declares_review_git_blob_oid_diverges
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!
====================== 1 failed, 22 deselected in 0.28s =======================
```

`primary_reason` resolved `None` -- with `review_git_blob_oid` deleted, the unrepaired
`declared_fields` set still equalled `pinned_fields` byte-for-byte (the unconditional literal
supplied the field regardless of its presence in the record), so the envelope resolved clean and
no reason fired at all. This is an assertion failure on `envelope["primary_reason"]`, not a
collection error, an import error, or a `KeyError` from a mistyped snapshot path -- exactly CR-01's
predicted failure mode. `git diff --quiet -- src/hayes_verify/stream_adapter_cpp3.py` confirmed the
adapter was untouched at this point.

## Verification Performed

**Full-suite baseline, measured immediately before Task 2's repair** (with Task 1's new failing
test already committed): **946 passed, 1 failed** (the new regression test), 156.71s.

**Full-suite, after Task 2's repair:** **947 passed, 0 failed**, 138.94s -- exactly 946 + 1, the
one previously-failing test now passing and nothing else regressed.

**Task-scoped runs, all confirmed passing after the repair:**
- `tests/test_stream_adapter_cpp3.py -x` -> **23 passed**, including both
  `test_a_record_that_no_longer_declares_review_git_blob_oid_diverges` and
  `test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges`.
- Wave-boundary sweep (`tests/test_stream_portfolio_reader.py tests/test_stream_phase_governance.py
  tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py
  tests/test_aa4_suite_offline.py tests/test_aa4_suite_credential_sweep.py -q`) -> **108 passed, 0
  failed**.

**Other acceptance-criteria checks:**
- `grep -n 'review_git_blob_oid' src/hayes_verify/stream_adapter_cpp3.py` shows the identifier
  inside a presence test against `primary_record` (`{"review_git_blob_oid"} if
  "review_git_blob_oid" in primary_record else set()`) and inside the repair's own explanatory
  comment -- not as a bare element of a set-literal union.
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/stream_adapter_cpp3.py
  tests/test_stream_adapter_cpp3.py` -> `All checks passed!`
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0 -- both files
  byte-unchanged.
- No new identifier matching `PORT_[A-Z0-9_]*` was added to `src/hayes_verify/
  stream_adapter_cpp3.py`; the repaired arm reports through the pre-existing
  `PORT_CPP3_CITATION_SET_DIVERGED`.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Task 1's own new test asserted membership against a list-of-lists, not a flat
list**
- **Found during:** Task 2, immediately after the repair, running `tests/test_stream_adapter_cpp3.py -x`
- **Issue:** The new test's original assertion (`assert "review_git_blob_oid" in manifest_only`)
  failed post-repair with `AssertionError: assert 'review_git_blob_oid' in
  [['review_git_blob_oid']]`. `_record`'s own accumulation shape (`entry.setdefault(key,
  []).append(value)`) makes each `detail_by_code[code][key]` entry a list of the *values passed at
  each call site*, and each call here passes `sorted(...)`, itself a list -- so `manifest_only` is a
  list containing one list, not a flat list of strings.
- **Fix:** Matched the plan's own cited precedent
  (`test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges`), which already
  handles this shape correctly: `assert any("review_git_blob_oid" in entry for entry in
  manifest_only)`.
- **Files modified:** `tests/test_stream_adapter_cpp3.py`
- **Commit:** `357b807582` (folded into Task 2's commit, since it is a fix to code introduced in
  this same plan and discovered while turning that code green -- not a separate deviation from
  shipped behavior)

No other deviations. `src/hayes_verify/stream_adapter_cpp3.py`'s repair matches the plan's action
text exactly: a presence check on `primary_record`, membership not truthiness, no new `PORT_` code,
comment naming CR-01 and `07-VERIFICATION.md`.

## Threat Model Resolution

| Threat ID | Disposition | Verified |
|---|---|---|
| T-8-01 | mitigate | `tests/test_stream_adapter_cpp3.py::test_a_record_that_no_longer_declares_review_git_blob_oid_diverges` created (Task 1), observed RED against the unrepaired adapter (§ RED Observation above), now green after Task 2's repair |
| T-8-02 | mitigate | `test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges` re-run in Task 2's verify command, still passes |
| T-8-03 | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0; no `git clean`/`reset`/`stash`/`checkout --`/repo-wide ruff was run in this plan |
| T-8-04 | mitigate | Every command in this plan used `./.venv/Scripts/python.exe`; the wave-boundary sweep included `tests/test_stream_phase_governance.py`'s interpreter-binding gate, still passing |
| T-8-05 | accept | Neither edited file touches `review_authorization.approver`; `tests/test_stream_phase_governance.py::test_no_phase_seven_file_carries_the_cpp3_approver_identifier` re-run in the sweep, still passing |
| T-8-SC | accept | No package installed; `pyproject.toml` byte-unchanged per T-8-03's check |

## Self-Check: PASSED

- `src/hayes_verify/stream_adapter_cpp3.py` -- FOUND
- `tests/test_stream_adapter_cpp3.py` -- FOUND
- Commit `46f85537ec` (Task 1) -- FOUND in `git log --oneline --all`
- Commit `357b807582` (Task 2) -- FOUND in `git log --oneline --all`
