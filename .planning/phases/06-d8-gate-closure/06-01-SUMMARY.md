---
phase: 06-d8-gate-closure
plan: 01
subsystem: testing
tags: [jsonschema, ast-import-closure, governance-record, d8-gate-closure, pin-and-derive]

# Dependency graph
requires:
  - phase: 05-fixture-test-suite-static-verification
    provides: the four per-module purity/import-closure gates, the two checkpoint-state classifiers (D4-15, D5-13), and the aa4_suite_structural_map generator/volatility-guard shape this plan copies
provides:
  - "schemas/aa4_d8_closure_record.schema.json — the JSON Schema closing the D8 closure record's shape (additionalProperties: false everywhere, disposition/state enums, minLength 1 on enforcing_evidence, residuals required)"
  - "tests/d8_closure_structural_map.py — the generator: derived module-scope/authorization/checkpoint-state sections plus the three pinned human-judgement literals (PINNED_LEDGER_COUNTERS, PINNED_GAP_DISPOSITIONS, PINNED_SCOPE_CONFIRMATION) and the assembly/serialization entry points"
affects: [06-02-committed-artifact-and-gates, 06-03-implementation-review-record, 06-04-corrected-readiness-declaration, 06-05-records-gate, 06-06-checkpoint-classifiers]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "generator/golden-comparison/volatility-guard triad copied from tests/aa4_suite_structural_map.py"
    - "pin-by-equality: human judgements as Python literals in the generator module, cross-checked against a derived counterpart by a future divergence gate (plan 06-02)"
    - "reuse the proved AST import-closure analyser (import_closure/ALLOWED_IMPORTS/FIRST_PARTY) rather than re-implementing it"

key-files:
  created:
    - schemas/aa4_d8_closure_record.schema.json
    - tests/d8_closure_structural_map.py
  modified: []

key-decisions:
  - "Scoped the ALLOWED_IMPORTS identity/enforcement check to only the four modules whose own gate name contains import_closure_is_allowlisted, excluding aa4_run_record_sink.py — its own enforcing gate (test_sink_module_is_the_only_writer_in_phase_four) asserts sole-writer status, not import purity, and it is not one of the four handoff.md:25 static-only modules"
  - "Interpreted the acceptance criterion 'the first line of the file is from __future__ import annotations' as the first line of the imports section (first statement after the module docstring), matching this repository's own docstring-first convention used by every existing tests/*.py file, including the direct analog aa4_suite_structural_map.py"
  - "Added two module-level identity/consistency assertions (ALLOWED_IMPORTS == frozenset({'__future__','typing'}); contains_volatile_measurement on a synthetic window_start_utc value) so ALLOWED_IMPORTS and contains_volatile_measurement are genuinely used rather than imported-but-unused, keeping ruff F401 clean while giving both imports real, checkable purpose"

requirements-completed: [GATE-02, GATE-03, GATE-04]

# Metrics
duration: 40min
completed: 2026-08-31
---

# Phase 6 Plan 1: D8 Closure Substrates Summary

**JSON Schema plus generator module for Phase 6's D8 closure record — five reviewed modules' import closures derived via the proved AST analyser, the authorization ledger's structured fields read from the frozen authorization record, two prior checkpoints' states read via their own classifiers, and the four gap dispositions / three scope-confirmation claims / four ledger counters pinned as Python literals with a schema that structurally enforces GATE-03's non-vacuous shape.**

## Performance

- **Duration:** ~40 min
- **Completed:** 2026-08-31T16:30:22Z
- **Tasks:** 3
- **Files modified:** 2 (both newly created)

## Accomplishments
- `schemas/aa4_d8_closure_record.schema.json` closes the D8 closure record's shape: `additionalProperties: false` at the root and every nested object, `disposition` restricted to the exact two-value enum, `enforcing_evidence` never empty (`minLength: 1`), `residuals` a required key on every gap entry, and `gap_dispositions`/`scope_confirmation`/`prior_checkpoint_states` each capped to their exact expected cardinality via `minProperties`/`maxProperties`.
- `tests/d8_closure_structural_map.py` derives, fresh from the live tree every call: the five reviewed AA4 modules' import closures (via `import_closure`, never `assert_pure`, since `assert_pure`'s blanket rule raises on the orchestration module's one sanctioned first-party import); the authorization record's five structured fields (read-only); and D4-15/D5-13's prior recorded checkpoint states (via each phase's own classifier, never re-derived).
- The same module pins, as Python literals, the four gap dispositions (three `closed`, one `explicitly still open` — `sealed_blocked_record_persistence`, per D4-15's unperformed ruling), the three GATE-02 scope-confirmation claims (including the entailment-only note naming exactly `aa4_github_app_launcher.py` and `aa4_live_runtime.py`), and the four GATE-04 ledger counters (all zero, matching the frozen authorization note's free text).
- `build_d8_closure_record()` assembles all six sections into one dict; `serialize_d8_closure_record()` fixes the exact byte form. Two consecutive calls produce byte-identical output, and the assembled record validates cleanly against the new schema.

## Task Commits

Each task was committed atomically:

1. **Task 1: Write the D8 closure record JSON Schema** - `df02200d27` (feat)
2. **Task 2: Write the generator's derived half** - `9a14ffbd93` (feat)
3. **Task 3: Add the pinned half and the assembly/serialisation entry points** - `2fc25473d1` (feat)

_No plan-metadata commit yet — this SUMMARY.md and STATE.md updates are committed separately per the final-commit step._

## Files Created/Modified
- `schemas/aa4_d8_closure_record.schema.json` - JSON Schema constraining the D8 closure record's six top-level sections
- `tests/d8_closure_structural_map.py` - Generator: derivation functions, pinned literals, `build_d8_closure_record`/`serialize_d8_closure_record`

## Decisions Made
- Scoped the new `ALLOWED_IMPORTS` cross-check inside `_module_scope()` to only the four modules whose enforcing gate name contains `import_closure_is_allowlisted`, excluding `aa4_run_record_sink.py`. Discovered empirically: an unscoped check raised `AssertionError` on the sink module's real, legitimate imports (`hashlib`, `json`, `jsonschema`, `pathlib`), since that module's own enforcing gate asserts sole-writer status, not import purity, and it is explicitly not one of the four `handoff.md:25` static-only modules.
- Read the plan's acceptance criterion "the first line of the file is `from __future__ import annotations`" as referring to the first line of the imports section (i.e., the first statement after the module docstring), matching the docstring-first convention every existing file in this repository follows, including the plan's own direct analog `tests/aa4_suite_structural_map.py` (whose own `from __future__ import annotations` is at line 55, not line 1) and the plan's own action text, which mandates a 30–50 line module docstring as the file's very first content.
- Added two module-level identity/consistency assertions so `ALLOWED_IMPORTS` and `contains_volatile_measurement` — both required imports per the plan's `key_links` — are genuinely exercised rather than imported-but-unused. Without these, `ruff check` failed with `F401` on both names, since nothing in Task 2's or Task 3's own logic called them directly. The assertions mirror the "identity guard" convention already used by every sibling purity test file (`assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})`), and give both imports a real, checkable purpose: the first enforces the import-closure allowlist claim `_module_scope()`'s docstring makes; the second proves the volatility-guard exemption (`VOLATILE_GUARD_EXEMPT_KEYS`) targets a genuinely volatile-shaped value, so a future drift in `contains_volatile_measurement`'s own pattern would fail loudly at import time rather than silently invalidating the exemption's justification.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Scoped the import-closure allowlist assertion to exclude `aa4_run_record_sink.py`**
- **Found during:** Task 2 (writing `_module_scope()`)
- **Issue:** An initial unscoped `non_first_party_tops <= ALLOWED_IMPORTS` assertion applied to all five `REVIEWED_MODULES` raised `AssertionError` on `aa4_run_record_sink.py`, whose real, legitimate import closure includes `hashlib`, `json`, `jsonschema`, and `pathlib` — none of which belong to `ALLOWED_IMPORTS = {"__future__", "typing"}`.
- **Fix:** Introduced `_IMPORT_CLOSURE_ALLOWLISTED_MODULES`, derived from `REVIEWED_MODULES` itself (any entry whose `enforcing_gate` string contains `"import_closure_is_allowlisted"`), and scoped the assertion to only those four modules.
- **Files modified:** `tests/d8_closure_structural_map.py`
- **Verification:** `_module_scope()` runs cleanly against the live tree, returns 5 entries, and is byte-equal across two consecutive calls.
- **Committed in:** `9a14ffbd93` (Task 2 commit)

**2. [Rule 3 - Blocking] Added genuine uses of `ALLOWED_IMPORTS` and `contains_volatile_measurement` to keep `ruff check` clean**
- **Found during:** Task 2 (running `./.venv/Scripts/python.exe -m ruff check tests/d8_closure_structural_map.py`)
- **Issue:** `ruff` reported `F401 imported but unused` for both `ALLOWED_IMPORTS` (from `test_aa4_launcher_purity`) and `contains_volatile_measurement` (from `aa4_suite_structural_map`) — both required by the plan's `key_links`, but neither called anywhere in Task 2's or Task 3's own logic as originally drafted.
- **Fix:** Added the import-closure allowlist enforcement inside `_module_scope()` (see deviation 1, which uses `ALLOWED_IMPORTS`) and a module-level identity assertion applying `contains_volatile_measurement` to a synthetic `window_start_utc` value, proving the volatility-guard exemption targets a real volatile shape.
- **Files modified:** `tests/d8_closure_structural_map.py`
- **Verification:** `./.venv/Scripts/python.exe -m ruff check tests/d8_closure_structural_map.py` exits 0.
- **Committed in:** `9a14ffbd93` (Task 2 commit)

---

**Total deviations:** 2 auto-fixed (1 bug, 1 blocking — both resolved within Task 2 before its commit)
**Impact on plan:** Both fixes were necessary to satisfy the plan's own stated import requirements without violating either correctness (Rule 1) or this repository's ruff-clean commit convention (Rule 3, `CLAUDE.md` environment invariant). No scope creep — no new file, no new dependency, no change to any file outside this plan's declared `files_modified`.

## Issues Encountered
None beyond the two auto-fixed deviations above.

## User Setup Required
None - no external service configuration required.

## Next Phase Readiness

Plan 06-02 (Wave 2) can now build the committed artifact and its gates on top of this plan's substrates:
- `SCHEMA_PATH`, `GOLDEN_PATH`, `build_d8_closure_record`, `serialize_d8_closure_record`, `counters_from_note`, `strip_exempt_keys`, and `VOLATILE_GUARD_EXEMPT_KEYS` are all present and importable from `tests/d8_closure_structural_map.py`, matching this plan's `must_haves.artifacts.exports` exactly.
- No artifact instance (`schemas/aa4_d8_closure_record.json`) exists yet — as required, plan 06-02 is the one that runs the generation command and commits the golden file.
- Full suite verified at 711 passed / 0 failed, identical under `-p tests.aa4_suite_netblock`; the F1 name-collision and credential-sweep gates are green; untracked-path count held at 248 (unchanged from the pre-plan baseline) — no blockers carried forward.

## Self-Check: PASSED

- FOUND: schemas/aa4_d8_closure_record.schema.json
- FOUND: tests/d8_closure_structural_map.py
- FOUND commit df02200d27
- FOUND commit 9a14ffbd93
- FOUND commit 2fc25473d1

---
*Phase: 06-d8-gate-closure*
*Completed: 2026-08-31*
