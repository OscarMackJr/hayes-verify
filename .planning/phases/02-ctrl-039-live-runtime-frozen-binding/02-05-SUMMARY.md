---
phase: 02-ctrl-039-live-runtime-frozen-binding
plan: 05
subsystem: testing
tags: [ast-gate, purity-analyser, ctrl-039, d2-04, mitigation-enforcement]
dependency-graph:
  requires:
    - "tests/test_aa4_launcher_purity.py's assert_pure/import_closure (Phase 1) -- imported directly, not copied"
    - "src/hayes_verify/aa4_live_runtime.py (plan 02-03) -- the module under analysis"
    - "src/hayes_verify/aa4_git_object_provider.py (plan 02-02) -- the module the runtime must not import"
    - "tests/test_aa4_live_runtime.py (plan 02-04) -- the file whose pinning-test span this gate derives via ast"
  provides:
    - "tests/test_aa4_live_runtime_purity.py -- the eight structural gates plans 02-01..02-04 named in their threat models as the enforcing check, now real"
    - "test_runtime_import_closure_is_allowlisted, test_no_target_literal_in_runtime_module, test_target_literals_confined_to_the_artifact_and_the_single_pinning_test, test_phase_two_files_exist_and_carry_no_key_material -- exact names cited by prior plans' threat registers"
  affects:
    - "plan 02-06 (phase gate / closure) -- reads this file's PHASE_TWO_FILES_OWNED enumeration and green suite as its own evidence"
tech-stack:
  added: []
  patterns:
    - "cross-test-file import of a proved analyser, with a named identity check (test_purity_analyser_is_the_launcher_gates_analyser) guarding against a future silent substitution with an unproved copy"
    - "ast.FunctionDef line-span derivation for a literal-confinement gate, rather than a hardcoded line range, so a renamed/deleted pinning test fails the gate instead of passing vacuously"
key-files:
  created:
    - tests/test_aa4_live_runtime_purity.py
  modified: []
decisions:
  - "Imported assert_pure/import_closure from tests/test_aa4_launcher_purity.py rather than copying -- tests/ carries no __init__.py and pyproject.toml sets no importmode, so pytest's default prepend mode resolves `from test_aa4_launcher_purity import ...` without incident. The fallback (byte-identity copy via inspect.getsource) was not needed."
  - "test_runtime_does_not_import_the_git_provider's assertion is AST-based (no import target of RUNTIME_MODULE equals or starts with hayes_verify) rather than the plan's literally-specified raw substring-in-source scan for 'aa4_git_object_provider' -- see Deviations."
metrics:
  duration: 25min
  tasks_completed: 2
  files_changed: 1
  completed: 2026-08-28
---

# Phase 2 Plan 5: Structural Gates for the Runtime Module Summary

Wrote `tests/test_aa4_live_runtime_purity.py` (8 tests): the file that makes Phase 2's central
claims checkable instead of asserted. Every gate plans 02-01 through 02-04 cited by name in their
threat models as the enforcing check now exists under exactly that name, imports the same AST
analyser Phase 1 proved non-vacuous against nine fixtures rather than a copy, and ships a synthetic
non-vacuity control in its own body.

## What Was Built

**Task 1 — Import-closure purity gate and the analyser-identity check.**
`test_purity_analyser_is_the_launcher_gates_analyser` asserts `assert_pure.__module__` and
`import_closure.__module__` are both `"test_aa4_launcher_purity"` and that `ALLOWED_IMPORTS` is the
two-element frozenset — the check that fails loudly if a future executor "fixes" the cross-file
import by pasting a local copy. `test_runtime_import_closure_is_allowlisted` (the name
02-VALIDATION.md fixed) applies `assert_pure` to `aa4_live_runtime.py`. A module-level
`_import_targets(source_text) -> set[str]` helper parses source with `ast` and returns every
import target; `test_runtime_does_not_import_the_git_provider` uses it to state directly that no
import target of the runtime module equals or starts with `hayes_verify`.
`test_git_provider_module_is_the_only_subprocess_importer_in_phase_two` scans four Phase 2 Python
files (the runtime module, the git provider module, the behavioural fixture suite, and this file)
and asserts the set of files importing `subprocess` is exactly
`{"src/hayes_verify/aa4_git_object_provider.py"}`, documenting `tests/test_aa4_git_object_provider.py`'s
deliberate exclusion (it monkeypatches `subprocess.run`).

**Task 2 — Target-literal gates and the Phase 2 file sweep.** `_TARGET_LITERALS` extends the
imported `_PHASE_TWO_TARGET_LITERALS` with `"jo2082"` (D2-15's reviewer identity, same artifact,
same discipline). `_contains_target_material` mirrors the launcher gate's exact case-insensitive
substring form, scanning raw source including comments. `_needle_lines` returns 1-based line
numbers of every needle occurrence, feeding the confinement gate.
`test_no_target_literal_in_runtime_module` (the name 02-VALIDATION.md fixed) proves the runtime
module carries none of the five needles, with the launcher gate's exact synthetic-uppercase
non-vacuity control. `PHASE_TWO_FILES_OWNED` enumerates the eight Phase 2 files verbatim from this
plan's `<interfaces>` block, with `assert len(...) == 8` immediately after.
`test_target_literals_confined_to_the_artifact_and_the_single_pinning_test` iterates that
enumeration plus `schemas/aa4_governed_result.schema.json`, skipping the committed binding
artifact entirely and this file itself (byte-content scan only); for
`tests/test_aa4_live_runtime.py` it derives `test_frozen_binding_matches_target_tuple`'s AST line
span via `_pinning_test_span` — asserting exactly one such `FunctionDef` exists, so a rename or
deletion fails the gate rather than passing vacuously — and confines every needle occurrence in
that file to that span; every other file must be needle-free. Two non-vacuity controls: the
synthetic-uppercase control, and a span control proving `_needle_lines` reports the correct line
number for a needle on a known line of a synthetic multi-line string.
`test_phase_two_files_exist_and_carry_no_key_material` sweeps all eight owned files with the
imported `_contains_key_material` detector (closing T-2-21, the residual risk plan 02-01's threat
register accepted pending this plan), with a synthetic control built from the imported
`_KEY_MATERIAL_PATTERNS`. `test_phase_two_owned_files_are_inside_the_repository_root` asserts each
of the eight paths resolves inside `REPO_ROOT` via the imported `_require_in_repo`.

## Analyser Reuse: Imported, Not Copied

The import route worked as `<analyser_reuse_decision>` predicted: `tests/` carries no
`__init__.py`, `pyproject.toml` sets no `importmode`, and pytest's default `prepend` mode put
`tests/` on `sys.path`, so `from test_aa4_launcher_purity import (...)` resolved without incident.
The byte-identity-copy fallback was never needed.

## The Eight-File Enumeration (verbatim)

```
schemas/aa4_ctrl039_target_binding.schema.json
schemas/aa4_ctrl039_target_binding.json
src/hayes_verify/aa4_git_object_provider.py
src/hayes_verify/aa4_live_runtime.py
tests/test_aa4_ctrl039_target_binding_schema.py
tests/test_aa4_git_object_provider.py
tests/test_aa4_live_runtime.py
tests/test_aa4_live_runtime_purity.py
```

All eight confirmed present on disk (`assert len(PHASE_TWO_FILES_OWNED) == 8` plus the CLI
acceptance check both report `8 []`).

## The Pinning Test's Observed Line Span

`_pinning_test_span` (AST-derived, not hardcoded) reports **(227, 248)** for
`test_frozen_binding_matches_target_tuple` in `tests/test_aa4_live_runtime.py` at time of writing —
matching the range 02-04-SUMMARY.md's authoring notes independently observed. The four target
needles in that file (`oscarmackjr`'s absence aside — only `bluto`, `7d3e12a2...`,
`controlled_non_production`, `jo2082` actually occur) sit at lines 242–245, inside this span.

## Collected Test Count

`./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime_purity.py -q` → **8 passed**
(the plan's own `min_lines: 120` artifact spec and "≥8 collected" verification criterion both met;
file is 251 lines).

## Verification Results

- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime_purity.py -q` → 8 passed.
- `./.venv/Scripts/python.exe -m pytest -q` → 246 passed (238 baseline + 8 new), after each task.
- `./.venv/Scripts/python.exe -m ruff check tests/test_aa4_live_runtime_purity.py` → clean, after
  each task.
- `test_runtime_import_closure_is_allowlisted` and `test_purity_analyser_is_the_launcher_gates_analyser`
  each pass in isolation under exactly their named forms.
- `tests/test_aa4_launcher_purity.py::test_purity_assertion_rejects_known_violation` +
  `::test_purity_assertion_accepts_clean_control` → 9 passed (the analyser's own non-vacuity
  precondition, asserted green rather than assumed).
- `import_closure` over the runtime module returns exactly
  `(frozenset({'__future__', 'typing'}), [])`.
- `_contains_target_material('FAKE = BLUTO')` → `['bluto']`; over the runtime module's own source →
  `[]`.
- `tests/test_aa4_live_runtime.py::test_frozen_binding_matches_target_tuple --collect-only` →
  1 test collected (the gate's own precondition that the pinning test still resolves).
- This file declares no key-material pattern literal of its own: the self-exclusion check against
  `_KEY_MATERIAL_PATTERNS` returns `[]`.
- `git diff --quiet -- pyproject.toml` → exit 0 (byte-unchanged, zero packages installed).
- Worktree baseline: 7 modified / 248 untracked, confirmed restored after each task's commit (a
  transient 8-modified count existed mid-Task-2 while this file was uncommitted, matching plan
  02-04's own documented precedent for the same transient state).
- No file deletions in either commit (`git diff --diff-filter=D` empty both times).

## Task Commits

1. **Task 1: Import-closure purity gate for the runtime module, and the analyser-identity check**
   — `eccdb788f0` (test)
2. **Task 2: The target-literal gates and the Phase 2 file sweep** — `b46c468bb3` (test)

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug in plan text] `test_runtime_does_not_import_the_git_provider`'s substring
assertion would false-positive against the runtime module's own legitimate documentation**
- **Found during:** Task 1, first test run
- **Issue:** The plan's `<action>` specified asserting "the literal substring
  `aa4_git_object_provider` appears nowhere in the module's source." `aa4_live_runtime.py`'s own
  module docstring (written in plan 02-03, frozen, not modifiable by this plan) legitimately names
  `src/hayes_verify/aa4_git_object_provider.py` in prose to document D2-07's deliberate module
  split — the exact same docstring that itself says "plan 02-05's
  `test_runtime_import_closure_is_allowlisted` asserts exactly that non-import." A blanket
  substring-in-source scan fails against that intentional, frozen documentation, and this plan's
  own scope forbids editing any source file.
- **Fix:** Kept the assertion strictly AST-based: no import target of `RUNTIME_MODULE` (via
  `_import_targets`) equals or starts with `hayes_verify`. This is the property that actually
  matters — capability, not textual mention — and is exactly what
  `test_git_provider_module_is_the_only_subprocess_importer_in_phase_two` complements from the
  `subprocess`-import direction. Removed the redundant substring check; kept the mandatory
  synthetic non-vacuity control (a synthetic source containing
  `import hayes_verify.aa4_git_object_provider` is still detected).
- **Files modified:** `tests/test_aa4_live_runtime_purity.py` (this plan's only file)
- **Verification:** `test_runtime_does_not_import_the_git_provider` passes; full suite green; no
  source file touched.
- **Committed in:** `eccdb788f0` (Task 1 commit)

**2. [Rule 3 - Blocking issue] Trimmed the plan's generic import list to what each task's own
tests actually use**
- **Found during:** Task 1, first `ruff check`
- **Issue:** The plan's `<action>` for Task 1 listed `ast`, `pathlib.Path`, `pytest`, and the full
  `<interfaces>`-block name list as "Imports" for the whole file. Importing names unused by a given
  task's own tests (`pytest`, `FORBIDDEN_CALLS`, `_contains_key_material`, `_require_in_repo`,
  `_KEY_MATERIAL_PATTERNS`, `_PHASE_TWO_TARGET_LITERALS` in Task 1; none of the file ever calls
  `pytest` directly, since no test here is parametrized) fails ruff's F401 unused-import rule,
  which is part of this project's default ruff selection with no per-file exemption.
- **Fix:** Followed the same incremental-import-block convention plan 01-04 and plan 02-04 already
  established in this repository ("Import block grown incrementally across the plan's own task
  commits"): Task 1's commit imports only `ast`, `Path`, and the five names Task 1's own tests use
  (`ALLOWED_IMPORTS`, `FIRST_PARTY`, `REPO_ROOT`, `assert_pure`, `import_closure`); Task 2's commit
  extends the same `from test_aa4_launcher_purity import (...)` statement with the four additional
  names it introduces (`_contains_key_material`, `_require_in_repo`, `_KEY_MATERIAL_PATTERNS`,
  `_PHASE_TWO_TARGET_LITERALS`). `pytest` itself is never imported, because no test in this file
  is parametrized or uses `pytest.raises`/`pytest.fail`.
- **Files modified:** `tests/test_aa4_live_runtime_purity.py`
- **Verification:** `ruff check tests/test_aa4_live_runtime_purity.py` exits 0 after both tasks.
- **Committed in:** `eccdb788f0` (Task 1), `b46c468bb3` (Task 2)

---

**Total deviations:** 2 auto-fixed, both scoped entirely to this plan's own single file, neither
touching any source module or requiring any architectural change.
**Impact on plan:** Both were caught and fixed before either task's commit landed with the defect
present. The plan's stated intent — the runtime module never imports the git provider, and this
file passes ruff clean — is satisfied by both fixes; only the literal wording of the plan's
`<action>` text was adjusted.

## Threat Model Enforcement Check

Per this plan's own `<threat_model>`, every `mitigate` row names an executable check. All named
checks exist in this plan's own file and pass:

- **T-2-17** (a gate that passes without checking anything): every gate in this file ships a
  synthetic control in its own body, confirmed above (`_contains_target_material`'s uppercase
  control, `_needle_lines`'s span control, `_contains_key_material`'s pattern-string control, and
  both import-target synthetic-source controls).
- **T-2-18** (a divergent copy of the analyser): `test_purity_analyser_is_the_launcher_gates_analyser`
  passes; the analyser was imported, never copied, so the byte-identity fallback test was not
  needed.
- **T-2-37** (the analyser's own non-vacuity assumed rather than checked):
  `test_purity_assertion_rejects_known_violation` + `test_purity_assertion_accepts_clean_control`
  report 9 passed, required and confirmed green as this plan's own precondition.
- **T-2-09** (the runtime module acquiring a capability): `test_runtime_import_closure_is_allowlisted`
  passes; `import_closure` confirmed to return exactly the two-element allowlist with no dynamic
  call sites.
- **T-2-38** (the impure surface spreading beyond one file):
  `test_git_provider_module_is_the_only_subprocess_importer_in_phase_two` passes.
- **T-2-15** (a second test naming the target values):
  `test_target_literals_confined_to_the_artifact_and_the_single_pinning_test` passes, with the
  `FunctionDef`-count assertion load-bearing against a renamed/deleted pinning test.
- **T-2-39** (target values relocated into the launcher): accepted disposition, unchanged by this
  plan; Phase 1's own `test_no_phase_two_target_material_in_launcher` remains part of the full
  green suite this plan re-runs.
- **T-2-21** (key material in a Phase 2 file): `test_phase_two_files_exist_and_carry_no_key_material`
  passes, closing the residual risk plan 02-01's threat register accepted pending this plan.
- **T-2-40** (a miscounted or drifting file enumeration): `assert len(PHASE_TWO_FILES_OWNED) == 8`
  passes; `test_phase_two_owned_files_are_inside_the_repository_root` passes.
- **T-2-41** (a gate "proved" by editing a real file to create a violation): every non-vacuity
  control in this file is a synthetic in-memory string; no test in this file writes to any tracked
  path, confirmed by the worktree-baseline check after each commit.
- **T-1-28** (interpreter binding): every command in this session used
  `./.venv/Scripts/python.exe` exclusively.
- **T-1-11** (protected worktree): no `git clean`/`reset`/`stash`/`checkout --` was run, no
  `ruff check --fix`, and `ruff check` was scoped to exactly this plan's one file; worktree
  modified/untracked counts returned to the 7/248 baseline after each commit.
- **T-2-SC** (package installs): zero packages installed; `git diff --quiet -- pyproject.toml`
  confirmed byte-unchanged.

## Self-Check: PASSED

- FOUND: tests/test_aa4_live_runtime_purity.py
- FOUND: commit eccdb788f0 (Task 1)
- FOUND: commit b46c468bb3 (Task 2)
