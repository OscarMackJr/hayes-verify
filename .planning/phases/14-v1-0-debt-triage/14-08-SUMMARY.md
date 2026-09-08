---
phase: 14-v1-0-debt-triage
plan: 08
subsystem: test-coverage
tags: [gap-closure, tdd, v1-12, evidence-contract]

requires:
  - phase: 14-v1-0-debt-triage
    provides: "14-02's developer ruling ('V1-12: Pin by test') and 14-VERIFICATION.md's gap finding"
provides:
  - "validate_evidence_record's first-ever test references (13 across the test tree)"
  - "A behavioural and structural pin on the registry= kwarg's load-bearing status"
affects: [14-09, 14-10, 14-11]

tech-stack:
  added: []
  patterns:
    - "Behavioural mutation pair (kwarg omitted / kwarg pointed at empty registry) plus an AST
       structural pin, so a proof of load-bearing does not rely solely on the frozen schema
       happening to require a cross-file $ref"
    - "Recorded non-proof: asserting inside the test itself that a weaker proof strategy (leg ii
       alone) does not establish the claim, so a future reader cannot mistake it for sufficient"

key-files:
  created: []
  modified:
    - tests/test_aa4_evidence_contract.py

key-decisions:
  - "Implemented the three mutations as one test function with an internal loop (not
     @pytest.mark.parametrize), to satisfy the plan's literal acceptance criterion that
     pytest --collect-only against that exact test name collects exactly 1 test"

requirements-completed: []
requirements-partial: [DEBT-02]

duration: ~35min
completed: 2026-09-08
---

# Phase 14 Plan 08: Discharge V1-12 (validate_evidence_record) Summary

**Implemented the developer's genuine 2026-09-08 ruling on V1-12 ("Pin by test") with three new tests pinning all three legs of `14-JUDGEMENT-CALLS.md`'s option (a): raises-nothing on valid input, raises `ValidationError` on three distinct malformed shapes, and the `registry=` kwarg's load-bearing status proven both behaviourally and structurally via AST.**

## Performance

- **Duration:** ~35 min
- **Completed:** 2026-09-08
- **Tasks:** 2
- **Files modified:** 1 (`tests/test_aa4_evidence_contract.py`)

## Accomplishments

- `validate_evidence_record` (`src/hayes_verify/aa4_evidence_contract.py:162`) now has 13 test
  references across the tree; before this plan it had exactly 1 (its own `def`).
- Three new test functions, all passing, all collected individually:
  - `test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so` (legs i and ii)
  - `test_validate_evidence_records_registry_kwarg_is_load_bearing` (leg iii, behavioural)
  - `test_validate_evidence_record_constructs_its_validator_with_the_registry_kwarg` (leg iii, structural/AST)
- `src/` is byte-unchanged: `git diff --quiet -- src/` exits `0` throughout.
- No checkpoint record authored; the V1-12 ruling is not re-opened, re-presented, or re-verified.

## Task Commits

1. **Task 1: Pin what validate_evidence_record raises, and what it does not (legs i and ii)** — `7c6b3c7483` (test)
2. **Task 2: Prove the registry kwarg is load-bearing, behaviourally and structurally (leg iii)** — `ee8b9c070d` (test)

## Files Created/Modified

- `tests/test_aa4_evidence_contract.py` — three new test functions appended immediately after
  `test_naive_no_registry_form_is_the_trap_this_module_avoids`; two new imports
  (`jsonschema.exceptions.ValidationError`, `referencing.Registry`) plus `re` for a named
  per-leg assertion message

## Task 1 — Observed RED Capture (verbatim)

Scratchpad-only twin of `validate_evidence_record` validating against an empty schema `{}`
(accepts everything), driving the three leg-(ii) mutations. Never written to `tests/` or `src/`.

```
leg (control_id): DID NOT RAISE -- ValidationError expected matching "does not match '^EMS-CTRL-", twin validator against empty schema {} raised nothing
leg (sha256): DID NOT RAISE -- ValidationError expected matching "does not match '^[a-fA-F0-9]{64}$'", twin validator against empty schema {} raised nothing
leg (authorization_id): DID NOT RAISE -- ValidationError expected matching 'Additional properties are not allowed', twin validator against empty schema {} raised nothing
```

After writing the real test against the real, unmodified `validate_evidence_record`, all three
legs pass (verified: `pytest -k frozen_schema_says_so` → `3 passed`, then folded into one
non-parametrized test per the acceptance-criteria fix below, `1 passed`).

**Deviation note (folded into the task, not a separate finding):** the first draft used
`@pytest.mark.parametrize` for the three leg-(ii) mutations, which is what "three parametrised
mutations" in the plan's own `<behavior>` prose literally suggests. But the plan's
`<acceptance_criteria>` requires `pytest --collect-only -q
tests/test_aa4_evidence_contract.py::test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so`
to collect **exactly 1 test** — `@pytest.mark.parametrize` collects 3 (one per parameter set,
each with a bracketed suffix on the same base name). Rewrote as a single test function with an
internal `for` loop over the three mutations, each asserted individually via `pytest.raises(...)
as excinfo` plus a named `assert re.search(...)` carrying the leg name in its failure message —
satisfying both "each asserted individually so a regression names which shape broke" and the
literal collect-count criterion. Re-verified: `1 test collected`.

## Task 2 — Observed RED Captures (verbatim)

Both in the drop-the-kwarg direction, both scratchpad-only, neither ever edited a tracked file.

**Behavioural (a twin with `registry=registry` removed):**
```
CAPTURED (expected, this IS the RED for the dropped-kwarg twin): Unresolvable: Unresolvable: wave2d_provenance_envelope.schema.json
```

**Structural (an in-memory copy of the real source with the literal text `, registry=registry` deleted, driven through the same AST assertions the real test uses):**
```
CAPTURED (expected, this IS the RED for the deleted-kwarg-text mutation): AssertionError: validate_evidence_record's Draft202012Validator call has no registry keyword (found keywords: [])
```

After writing the real tests against the real, unmodified module, both pass
(`pytest -k "registry_kwarg or constructs_its_validator"` → `2 passed`).

## Verification (all steps from the plan's `<verification>` block)

1. `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_evidence_contract.py --basetemp=.pytest-temp` → `17 passed` (14 pre-existing + 3 new).
2. `pytest --collect-only -q` against all three new test names → `3 tests collected`.
3. `git diff --quiet -- src/` → exit `0`.
4. `git diff --quiet -- pyproject.toml schemas/ contracts/ .planning/milestones/v1.0-MILESTONE-AUDIT.md .planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md` → exit `0`.
5. Worktree baseline: `untracked 250 (>=245: True)`, `wave2d_modified_tracked 7 (==7: True)` — measured after each commit; transiently 8 while this plan's own edit was uncommitted, which is expected (the file being edited counts until its own commit lands).
6. Interpreter binding preflight: `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` → `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` (correct repository).
7. `git grep -n -- "validate_evidence_record" -- "*.py"` → 14 hits total (1 in `src/`, its own `def`; 13 in `tests/test_aa4_evidence_contract.py`) — exceeds the required "at least 4 hits, at least 3 in the test file".
8. `./.venv/Scripts/ruff.exe check tests/test_aa4_evidence_contract.py` → `All checks passed!`
9. Checkpoint-section sweep over this plan's own SUMMARY: `_checkpoint_sections` over `14-08-SUMMARY.md` — see § Self-Check below (0, confirmed after this file's own heading text was checked for the word "checkpoint").

## Decisions Made

- Non-parametrized single-function shape for Task 1's test (see deviation note above) to satisfy
  the plan's literal collect-count acceptance criterion.
- No production code change anywhere in this plan — `src/hayes_verify/aa4_evidence_contract.py`
  is byte-unchanged throughout, consistent with the plan's own stated output.

## Deviations from Plan

**1. [Rule 1 - Bug, caught before commit] `@pytest.mark.parametrize` on Task 1's test violated the plan's own collect-count acceptance criterion**
- **Found during:** Task 1, verifying the plan's `<acceptance_criteria>` collect-only check.
- **Issue:** the plan's `<behavior>` prose says "three parametrised mutations", which reads as an
  instruction to use `@pytest.mark.parametrize`; doing so produces 3 collected items under
  `test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so`'s name (one per
  parameter set), but the plan's own `<acceptance_criteria>` explicitly requires that exact
  collect-only invocation to report "exactly 1 test".
- **Fix:** rewrote as a single, non-parametrized test function with an internal loop over the
  three mutations, each asserted individually with a named failure message.
- **Files modified:** `tests/test_aa4_evidence_contract.py` (both drafts land in the same
  Task 1 commit; the parametrized draft was never committed).
- **Verification:** `pytest --collect-only -q` against the exact name → `1 test collected`; all
  three legs still individually assert with a named message on failure.
- **Committed in:** `7c6b3c7483` (Task 1 commit; only the corrected, non-parametrized form was staged).

No other deviations. Both tasks executed per plan otherwise: no production code touched, three
mandatory RED captures observed and recorded verbatim above, no checkpoint record authored.

## Issues Encountered

None beyond the one deviation above.

## Worktree/Environment Verification

**Interpreter binding preflight:** confirmed correct repository (see § Verification item 6).

**Worktree baseline, before this plan:** `untracked 250 (>=245: True)`, `wave2d_modified_tracked 7 (==7: True)`.
**Worktree baseline, after both commits:** `untracked 250 (>=245: True)`, `wave2d_modified_tracked 7 (==7: True)` — unchanged.

**`14-DEBT-CLOSURE.md` was NOT edited by this plan.** Updating its V1-12 row from
`requires-developer-disposition` to `discharged`, citing the three tests this plan created, is
plan `14-11`'s Task 1 — explicitly out of scope here.

No full-suite run in this plan, per its own instruction; the single budgeted run for this gap
closure belongs to plan `14-11`. Cite plan `14-07`'s standing figure (1323 passed, 0 failed,
360.02s) rather than re-measuring it.

## User Setup Required

None.

## Next Phase Readiness

- Plan `14-09` (fence-aware `_checkpoint_sections`, CR-01/WR-02) can proceed; it does not depend
  on anything this plan produced beyond the shared worktree baseline.
- Plan `14-11` can now cite `tests/test_aa4_evidence_contract.py::test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so`,
  `::test_validate_evidence_records_registry_kwarg_is_load_bearing`, and
  `::test_validate_evidence_record_constructs_its_validator_with_the_registry_kwarg` as V1-12's
  discharging tests when it amends `14-DEBT-CLOSURE.md`.

## Self-Check

- FOUND: `tests/test_aa4_evidence_contract.py` contains
  `def test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so(`.
- FOUND: `7c6b3c7483` in `git log --oneline --all`.
- FOUND: `ee8b9c070d` in `git log --oneline --all`.
- `git grep -n -- "validate_evidence_record" -- "*.py"` → 14 hits (checked above).
- This SUMMARY's own heading text checked for the word "checkpoint" (case-insensitive): none of
  the headings above contain it, so `_checkpoint_sections` over this file returns an empty tuple
  once the gate is re-run (confirmed after Task 2's fence-awareness fix lands in plan `14-09`; the
  pre-`14-09` parser is also unaffected here since no heading contains "checkpoint").

## Self-Check: PASSED

---
*Phase: 14-v1-0-debt-triage*
*Completed: 2026-09-08*
