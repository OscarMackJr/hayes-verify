---
phase: 09-coverage-matrix-portfolio-certification-gate
plan: 02
subsystem: portfolio-coverage-matrix
tags: [pure-module, json-schema, jsonschema-validation, purity-gate, D9-01, D9-02, D9-03, D9-04, D9-05, CERT-01]

# Dependency graph
requires:
  - phase: 09-coverage-matrix-portfolio-certification-gate
    plan: 01
    provides: tests/test_portfolio_phase_governance.py's interpreter-binding, PORT_ non-widening, D5-16 name-marker, and CPP3 approver-identifier gates, which this plan's new files are subject to
  - phase: 08-identity-preservation-non-substitution
    provides: src/hayes_verify/stream_identity_authority.py's pure-module docstring shape, duplicate-then-cross-check discipline, and classify-never-raise precedent (D8-10/D8-13), which this plan copies rather than reimplements
  - phase: 07-stream-evidence-readers
    provides: src/hayes_verify/stream_portfolio_reader.py::read_all_streams and the three stream adapters' envelopes this module consumes as plain arguments
provides:
  - "schemas/portfolio_coverage_matrix.schema.json -- the matrix's own JSON Schema, additionalProperties:false at the root and every $def, per-stream provenance pinned by const"
  - "src/hayes_verify/portfolio_coverage_matrix.py::build_coverage_matrix -- pure, closure exactly {__future__, typing}, three envelopes in, a matrix dict or None out"
  - "The matrix artifact plan 09-03's fusion/vocabulary gates and plan 09-04's certification gate assert over"
affects: [09-03, 09-04, 09-05, 09-06, 09-07]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Structural anti-fusion via per-stream allOf/const binding $defs (column_is_aa4/ruby/cpp3), the schema-tier half of D9-02; the derivational half (no cross-stream arithmetic) is plan 09-03's AST gate"
    - "Boundary-check-first, classify-never-raise entry point (D-05's classify branch), mirroring stream_identity_authority.derive_authority_stream's isinstance-guard-first shape"
    - "Duplicate-then-cross-check for STREAM_IDS/MODULE_NAME_BY_STREAM/ENVELOPE_SCHEMA_VERSION, cross-checked against the three adapters' own constants by a dedicated equality test rather than imported (keeps the exact-set closure claim literally {__future__, typing})"
    - "Module-scoped real-envelope fixture (read_all_streams() called once per test session) shared across the behavioural test file, mirroring tests/test_stream_portfolio_reader.py's precedent"

key-files:
  created:
    - schemas/portfolio_coverage_matrix.schema.json
    - src/hayes_verify/portfolio_coverage_matrix.py
    - tests/test_portfolio_coverage_matrix_schema.py
    - tests/test_portfolio_coverage_matrix.py
    - tests/test_portfolio_purity.py
  modified: []

key-decisions:
  - "B.2 (raise-or-classify): classify, never raise -- build_coverage_matrix returns None for any of the three envelope arguments that fails a fixed-order boundary check (not a dict; schema_version drift; wrong stream_id for argument position; wrong module; read_state outside the two-member enum; identity/citations/stream_recorded_state/anchor_status not of the required shape), mirroring derive_authority_stream's isinstance-guard-first shape and CR-03's fix precedent"
  - "B.3 (schema_version pin): pinned at 1.1.0 and checked before every other field read, since no import jsonschema exists anywhere in src/hayes_verify/ and nothing else sits between the adapters and this module at run time"
  - "A3 (duplicate vs import): duplicate-then-cross-check, following stream_identity_authority.py's own precedent verbatim -- STREAM_IDS/MODULE_NAME_BY_STREAM/ENVELOPE_SCHEMA_VERSION are re-declared locally and cross-checked by test_the_matrix_tables_match_the_adapters, keeping the exact-set closure claim {__future__, typing} literally true rather than true by transitivity"
  - "The identity boundary check requires the full five-kind covering (isinstance list of exactly 5 entries, each label in IDENTITY_LABELS exactly once, each presence in PRESENCE_STATES) regardless of read_state -- stricter than the envelope schema itself (which permits an empty identity list on a BLOCKED envelope), because the matrix cell cannot be honestly built without all five labels mapped; not exercised by the real data today since all three streams currently report read_state RESOLVED with full identity"
  - "Docstring wording changed from 'no Protocol is declared here' to 'no injectable interface of any kind is declared here' to satisfy this plan's own acceptance criterion that the module file must not contain the literal string 'Protocol' anywhere, including in prose"

requirements-completed: []

# Metrics
duration: 70min
completed: 2026-09-02
---

# Phase 9 Plan 2: Coverage Matrix & Portfolio Certification Gate — Coverage Matrix Module & Schema Summary

**Built CERT-01's reporting artifact: a pure module (`build_coverage_matrix`, closure exactly `{__future__, typing}`) that turns the three shipped portfolio envelopes into a stream-indexed coverage matrix with no portfolio-level row or column, plus its own JSON Schema whose structural half of D9-02's anti-fusion property pins every cell's provenance by `const`.**

## Performance

- **Duration:** ~70 min
- **Started:** 2026-09-02T22:10Z (approx, continuing the same session as 09-01)
- **Completed:** 2026-09-02
- **Tasks:** 3
- **Files created:** 5

## Accomplishments

- `schemas/portfolio_coverage_matrix.schema.json`: `additionalProperties: false` at the root and every `$def`; root names exactly `schema_version`/`matrix_kind`/`streams`; `streams` names exactly the three columns, each an `allOf` of a shared `stream_column` shape and a per-stream `column_is_{aa4,ruby,cpp3}` binding that pins that column's own `stream_id` and every one of its five cells' `stream_id`/`declared_by` by `const` — the structural half of D9-02's anti-fusion property. Every cell value is pinned by a closed `enum`/typed shape, never a permissive bare string (D9-05's positive leg). Every `$def` description names its own negative-control test.
- `tests/test_portfolio_coverage_matrix_schema.py`: one hand-built schema-conformant fixture plus 8 named negative controls, each proving a `jsonschema.ValidationError` genuinely fires (10 tests total).
- `src/hayes_verify/portfolio_coverage_matrix.py`: `build_coverage_matrix(aa4_envelope, ruby_envelope, cpp3_envelope) -> dict | None`. Never raises — three fixed-order boundary checks per argument (dict type, `schema_version` pin, `stream_id`/`module`/`read_state` agreement, and the five-kind identity covering plus `citations`/`stream_recorded_state`/`anchor_status` shape) refuse with `None` rather than propagating an exception. A private per-stream column builder is the only place a cell is constructed, setting `stream_id` and `declared_by` from its own arguments only — no shared or accumulated variable can leak a second stream's provenance into a cell. `len()` over one stream's own list is the only counting performed; no arithmetic operator or cross-stream comparison appears anywhere.
- `tests/test_portfolio_coverage_matrix.py`: 11 tests (7 named plus 5 parametrized cases under `test_a_malformed_envelope_is_refused_rather_than_raising`) against the three real envelopes obtained via `read_all_streams()`, proving the per-stream column/cell shape, the measured cross-stream asymmetry (citation counts, anchor durability, at least one differing identity label), the three-state presence vocabulary's survival, the malformed/version-drifted refusal path, and the duplicated-table cross-check against the adapters' own constants.
- `tests/test_portfolio_purity.py`: 5 tests — `assert_pure`/`import_closure` imported verbatim (never copied, with its own assembled-fragment guard); the subset closure pin (`assert_pure`) and the exact-set closure pin (`tops == frozenset({"__future__", "typing"})`) for the new matrix module; the mandatory non-vacuity control proving the purity gate can genuinely reject something impure (`stream_portfolio_reader.py`); and the schema round-trip proving the matrix built from the three real envelopes validates against its own schema.

## Task Commits

Each task was committed atomically:

1. **Task 1: The matrix JSON Schema and its negative controls** — `4387abf072` (feat)
2. **Task 2: The pure coverage-matrix module and its behavioural gates** — `8422bef4c5` (feat)
3. **Task 3: Purity pins for the matrix module, and the schema round-trip** — `3e9e96b132` (test)

**Plan metadata:** commit staged with this SUMMARY (see below)

## Files Created/Modified

- `schemas/portfolio_coverage_matrix.schema.json` — the matrix's own JSON Schema
- `src/hayes_verify/portfolio_coverage_matrix.py` — `build_coverage_matrix`, `CELL_KEYS`, `IDENTITY_LABELS`, `PRESENCE_STATES`, `READ_STATES`, `ENVELOPE_SCHEMA_VERSION`, `MATRIX_SCHEMA_VERSION`, `MATRIX_KIND`, `STREAM_IDS`, `MODULE_NAME_BY_STREAM`
- `tests/test_portfolio_coverage_matrix_schema.py` — schema-tier positive fixture + 8 negative controls
- `tests/test_portfolio_coverage_matrix.py` — module-tier behavioural gates against the three real envelopes
- `tests/test_portfolio_purity.py` — purity pins + schema round-trip

## Decisions Made

See `key-decisions` in the frontmatter above (B.2, B.3, A3, the stricter-than-the-envelope-schema identity boundary check, and the `Protocol`-string docstring rewording). None of these narrowed, weakened, or reworded anything this plan's own acceptance criteria require; the identity-boundary decision and the docstring rewording are both scoped adjustments discovered during Task 2's own self-verification against this plan's literal acceptance-criteria commands.

## Deviations from Plan

**1. [Rule 1 - self-caught during Task 2] Docstring wording adjusted to satisfy this plan's own literal acceptance criterion.**
- **Found during:** Task 2, running the acceptance-criteria command `grep -c "Protocol" src/hayes_verify/portfolio_coverage_matrix.py` before committing.
- **Issue:** The module docstring's first draft stated "no `Protocol` is declared here" (mirroring `stream_identity_authority.py`'s own docstring wording), but this plan's Task 2 acceptance criteria require the file to contain neither an import of any `hayes_verify` module *nor the literal string* `Protocol` — including in prose.
- **Fix:** Reworded to "no injectable interface of any kind is declared here", preserving the same claim (this module declares no `typing.Protocol`) without the literal token.
- **Files modified:** `src/hayes_verify/portfolio_coverage_matrix.py` (docstring only, before the first commit of Task 2 — no separate commit).
- **Commit:** folded into `8422bef4c5` (the string never appeared in any committed revision).

No other deviations. All three tasks' acceptance criteria and this plan's own `<verification>` block were satisfied without further correction. No architectural change, no missing critical functionality, and no blocking issue required Rule 2, 3, or 4.

## Issues Encountered

None. The one previously-documented flaky test (`tests/test_stream_adapter_ruby.py::
test_the_counts_and_negative_invariants_are_transcribed_intact`, noted in 09-01-SUMMARY.md and
`.planning/STATE.md` § Blockers/Concerns as tied to the unanchored Ruby/C++ commits' dependency on
the sibling worktree `C:/temp/hayes-rb0-benchmark`) did **not** recur in this plan's full-suite run.

## Known Stubs

None. No hardcoded empty value, placeholder text, or unwired data source was introduced by this
plan; `build_coverage_matrix` is exercised against the three real envelopes in every behavioural
test, and `test_the_built_matrix_validates_against_its_own_schema` proves the built artifact is
schema-conformant end to end.

## Threat Flags

None. Every file this plan created is read-only, capability-free (no I/O, no network, no
filesystem access beyond what pytest's own collection performs), and consumes only the three
already-provenance-verified envelopes `read_all_streams()` returns. No new network endpoint, auth
path, file-access pattern, or schema change at a trust boundary was introduced beyond what this
plan's own `<threat_model>` register already names.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- `build_coverage_matrix` and `schemas/portfolio_coverage_matrix.schema.json` are the artifact plan
  09-03's fusion/vocabulary-disjointness gates and plan 09-04's certification gate assert over.
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py schemas/stream_portfolio_envelope.schema.json` exits 0 — no Phase 7/8 file was touched, matching this plan's own environment invariant.
- No `import jsonschema` exists anywhere under `src/hayes_verify/` (the one textual match is this plan's own module docstring explaining that fact, not an import statement).
- Full suite re-measured at completion: **1085 passed, 0 failed** (`./.venv/Scripts/python.exe -m pytest -q`, 571.82s) — the 1059-passed baseline recorded in `09-01-SUMMARY.md` plus this plan's 26 new tests (10 schema + 11 module + 5 purity), with no regression.
- The protected-worktree baseline (7 modified tracked / untracked Wave 2D paths) was not touched: all `git add` calls in this plan staged only the explicit five files this plan's frontmatter names, never `git add -A`/`.`/`-a`.
- No blockers. `.planning/REQUIREMENTS.md`'s CERT-01/02/03 checkboxes are deliberately left untouched by this plan (matching 09-01's own precedent) — CERT-01 is not yet fully discharged; plans 09-03 and 09-04 still owe the fusion/vocabulary gates and the certification gate itself before that box can be marked complete.

---
*Phase: 09-coverage-matrix-portfolio-certification-gate*
*Completed: 2026-09-02*

## Self-Check: PASSED

- FOUND: `schemas/portfolio_coverage_matrix.schema.json`
- FOUND: `src/hayes_verify/portfolio_coverage_matrix.py`
- FOUND: `tests/test_portfolio_coverage_matrix_schema.py`
- FOUND: `tests/test_portfolio_coverage_matrix.py`
- FOUND: `tests/test_portfolio_purity.py`
- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-02-SUMMARY.md`
- FOUND: commit `4387abf072` (Task 1)
- FOUND: commit `8422bef4c5` (Task 2)
- FOUND: commit `3e9e96b132` (Task 3)
