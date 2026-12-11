---
phase: 83-end-suite-disposition-closure
plan: 05
requirements: [CLEND-01, CLEND-02]
status: contributes; not complete
---

# Phase 83 Plan 05: R83-15, R83-16, R83-17 test-only fixes Summary

Three test-only tests, each RED first by an in-memory disarm or mutant; no src, scripts or schema edit.

- PLAN_BASE b76bd65f79ee02444373075d971508946487e548 (= C83-FR, the R83-F01 record); plan sha256 26994fedd5f485cfefd0220ae23be29b97c2e3d9966c5cca8dd0db8b6b15a571; N0 = 266; BASE C83-F5 2db26cf0a7 (BASE_OK).
- R83-F01 selection (verbatim): "Co-fire stated (Recommended)", notes none. Checker unchanged.

## Commits
- C83-F6 `d48debbd99a0e62ae6e64cddaac1cf5169338f75`: tests/test_demo5_real_render_driver.py (R83-15, R83-16)
- C83-F7 `2dc058fcee512bb665baaa95bf651b8f5546774f`: tests/test_run_service_retained_gates.py (R83-17)
- LASTFIX 2dc058fcee512bb665baaa95bf651b8f5546774f (recorded in $SP/83-05-start.txt)

## RED / GREEN ($SP = C:/temp/v71-p83)
- P83-15: RED (83-05-red-P83-15.txt, EXIT=1): `AssertionError: assert ['StoreRefuse...RefusedError'] == [5, 5, 5]`, `At index 0 diff: 'StoreRefusedError' != 5`, `1 failed`. A1 held: the clean-layout main on the sibling layout returned 0 and wrote one file (the RED run reached its final assertion). GREEN: `1 passed`.
- P83-16: RED (83-05-red-P83-16.txt, EXIT=1): `AssertionError: assert ['.r.md.partial'] == []`, `1 failed` (Path.unlink a no-op, Path.replace failing). GREEN: `1 passed`; whole driver file `15 passed`.
- P83-17: RED (83-05-red-P83-17.txt, EXIT=1): `assert ["rule 1: exp...ay'], got []"] == []` with exactly one mismatch, `1 failed`. GREEN: `1 passed`; whole gates file `16 passed`.
- LV-A: `841 passed in 619.92s`, EXIT=0. LV-B pin: `1 passed`, EXIT=0, PASSED count 1, PIN_LAST, GOV_DIFF=0.

## Measured plant lists (P83-17, the real checker; all matched expectation, no stop)
rule 1: one "imports run_service_retained another way" line; rule 2: "0 aliased imports of run_service_retained, not one"; rule 3: one "is not a read" line; rule 4: one "calls retained.WORKFLOW_SLOTS" line; rule 5a: one "reads [4 names], not [3]" line; rule 5b: one "reads [2 names], not [3]" line; rule 6: one "uses retained other than as a read" line; rule 8: one "calls build_document" line; rule 7+8 (per R83-F01, comment in test): exactly "builds the demo3 document in ['_sneak']" then "line N: calls build_document". Each per-rule filtering mutant names exactly its own plants (rule 8's also names 7+8).

## Agent picks
Sibling layout by copytree of retained_parent/"set" (needs `import shutil`, added); P83-16 errors-only result via `_replace(errors=...)`, `Path.replace` raising OSError, `sha256="0"*64`, disarm/restore legs via monkeypatch (def-parameter) with `monkeypatch.undo()`; P83-17 mutants are filtering wrappers passed as parameters, plus `from collections.abc import Callable`.

## Deviations
- Runtime denial: while appending the P83-16 RED-form test, the auto-mode classifier denied the Edit ("Destructive or Unwanted Actions"). Execution stopped and reported. The orchestrator relayed the developer's ruling "Resume, I'll allow it"; the same Edit was re-attempted once in the same in-memory form and succeeded. P83-15 had been done before the stop.
- Git Bash start-up crash (exit 5, add_item) once; nothing ran; relaunched.
- An early append to 83-05-start.txt merged two lines; the orchestrator's well-formed file replaced it.
- Plan note: "P83-15 each leg RED" recorded as one combined outcomes assertion (all three roots, first shown truncated by pytest).

## Checks
Porcelain 266 after each commit and after LV (SUMMARY adds 1); baseline diff EXIT=0; no conftest/__init__; BANNED_ADDED 0 both files; `fixture_run.build_document(` literal count 0; ruff clean on both files; no line over 100.

## Self-Check: PASSED
