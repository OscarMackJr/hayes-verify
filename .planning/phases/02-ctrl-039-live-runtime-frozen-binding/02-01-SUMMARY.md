---
phase: 02-ctrl-039-live-runtime-frozen-binding
plan: 01
subsystem: schemas
tags: [json-schema, governed-envelope, frozen-binding, ctrl-039]
dependency-graph:
  requires: []
  provides:
    - "widened schemas/aa4_governed_result.schema.json check enum (8 values)"
    - "schemas/aa4_ctrl039_target_binding.schema.json (shape-only Draft 2020-12 schema)"
    - "schemas/aa4_ctrl039_target_binding.json (committed frozen target tuple + reviewer identity)"
  affects:
    - "plan 02-02 (aa4_git_object_provider.py reads the committed artifact via git cat-file)"
    - "plan 02-03 (aa4_live_runtime.py reconstructs FrozenTargetBinding from this artifact)"
    - "plan 02-04 (test_aa4_live_runtime.py's single pinning test asserts against this artifact)"
tech-stack:
  added: []
  patterns:
    - "shape-only JSON Schema (no target-value const) so round-trip fixtures with different values still validate"
    - "additive enum widening on a shared envelope schema, proved backward-compatible by re-running the pre-existing test file"
key-files:
  created:
    - schemas/aa4_ctrl039_target_binding.schema.json
    - schemas/aa4_ctrl039_target_binding.json
    - tests/test_aa4_ctrl039_target_binding_schema.py
  modified:
    - schemas/aa4_governed_result.schema.json
    - tests/test_aa4_governed_result_schema.py
decisions:
  - "Followed the plan's explicit design_decision: the new binding schema constrains shape only (patterns, required keys, additionalProperties: false) with no target-value const, so mechanism/round-trip tests in later plans never need to name the real tuple (D2-04)."
metrics:
  duration: 25min
  tasks_completed: 3
  files_changed: 5
  completed: 2026-08-28
---

# Phase 2 Plan 1: Envelope Widening and Frozen Binding Artifact Summary

Widened the shared D-15 AA4 governed-result envelope to accept Phase 2's four check names, and
committed the frozen CTRL-039 target-tuple-plus-reviewer binding artifact as a new, non-gitignored,
shape-only-validated JSON data file under `schemas/`, readable through git plumbing at `HEAD`.

## What Was Built

**Task 1 — Widen the shared envelope's check enum.** `schemas/aa4_governed_result.schema.json`'s
`$defs/check/properties/check/enum` grew from `["identity", "scope", "permissions", "credential"]`
to the same four values followed by `"tuple_reconstruction"`, `"revision_match"`,
`"request_method"`, `"identity_collision"` — eight values total, in that exact order. This is the
only line that changed in the file (`git diff --stat` confirms 1 insertion, 1 deletion).
`tests/test_aa4_governed_result_schema.py` gained one new test,
`test_phase_two_check_names_validate`, which asserts the four new names are a subset of the
schema's own enum array and then validates a minimal Phase-2-shaped `READY_STATIC` record (module
`aa4_live_runtime`) carrying one `checks[]` entry per new name. All five pre-existing tests in that
file still pass unchanged.

**Task 2 — Author and commit the frozen binding artifact.** `schemas/aa4_ctrl039_target_binding.schema.json`
is a new Draft 2020-12 schema constraining only shape: `additionalProperties: false` at both the
root and the nested `target` object, `const` on `artifact_id`/`schema_version` (Phase 2's own
identity, not narrative-sourced target material), and `pattern` constraints on
`repository_registry_identity` (`^REPO-[0-9]{3}$`), `repository_identity`
(`^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+$`), `immutable_repository_revision`
(`^[0-9a-f]{40}$`), `scope` (`^[A-Z][A-Z0-9_]+$`), and `reviewer_identity`
(`^[A-Za-z0-9-]{1,39}$`). Deliberately no `const` on any target value, per the plan's
`no-target-consts-in-the-new-schema` design decision — this is what lets a differently-valued
fixture record validate, which downstream round-trip tests (plan 02-04) depend on.
`schemas/aa4_ctrl039_target_binding.json` carries the actual frozen tuple: `artifact_id`
`"AA4-CTRL039-TARGET-BINDING-1.0.0"`, `schema_version` `"1.0.0"`, `target.repository_registry_identity`
`"REPO-001"`, `target.repository_identity` `"OscarMackJr/bluto"`,
`target.immutable_repository_revision` `"7d3e12a2f7804041efd2840268f4d3d46f4266f9"`,
`target.scope` `"CONTROLLED_NON_PRODUCTION"`, `reviewer_identity` `"jo2082"`. Both files were
confirmed non-gitignored via `git check-ignore -v` (empty output, non-zero exit) before committing,
and confirmed present at `HEAD` via `git cat-file -e` after committing.

**Task 3 — Conformance test for the binding schema.** `tests/test_aa4_ctrl039_target_binding_schema.py`
mirrors `tests/test_aa4_governed_result_schema.py`'s structure: `test_schema_is_itself_valid`,
`test_committed_artifact_validates`, `test_fixture_record_with_other_values_validates` (the
non-vacuity control proving the schema is shape-only, using `REPO-999`/`example-org/example-repo`/
forty `0` characters/`FIXTURE_SCOPE`/`fixture-reviewer`), and a six-way parametrized
`test_schema_rejects_malformed_record` covering: missing `target`, missing `reviewer_identity`,
a 39-character (wrong-length) revision, a revision with a non-hex character, a stray root-level
key, and a stray key inside `target`. Every mutation transforms a deep copy of the committed
artifact; no target literal is ever spelled as a source-code string in this file (verified by a
literal-absence sweep).

## Verification Results

- `./.venv/Scripts/python.exe -m pytest -q` → 156 passed (146 baseline + 1 Task 1 test + 9 Task 3 tests).
- `$defs/check/properties/check/enum` equals `['identity', 'scope', 'permissions', 'credential', 'tuple_reconstruction', 'revision_match', 'request_method', 'identity_collision']`.
- Schema self-validity and artifact conformance both confirmed via `Draft202012Validator`.
- `git check-ignore -v schemas/aa4_ctrl039_target_binding.json schemas/aa4_ctrl039_target_binding.schema.json` → empty output, non-zero exit (not ignored).
- `git cat-file -e HEAD:schemas/aa4_ctrl039_target_binding.json` → exit 0.
- `git cat-file -e HEAD:schemas/aa4_ctrl039_target_binding.schema.json` → exit 0.
- `git status --porcelain -- schemas/aa4_ctrl039_target_binding.json` → empty (working tree matches committed blob).
- Differently-valued fixture record validated against the new schema → `ROUNDTRIP_FIXTURE_VALID`.
- No target literal (`oscarmackjr`, `bluto`, `controlled_non_production`, `7d3e12a2`, `jo2082`, `repo-001`) found in the new schema file; no target literal found in the new test file.
- `./.venv/Scripts/python.exe -m ruff check` over both edited/new test files → all checks passed.
- `git diff --quiet -- pyproject.toml` → exit 0 (byte-unchanged, zero packages installed).

**Commit that first carried the artifact into `HEAD`:** `3957d78a3e`

## Deviations from Plan

None — plan executed exactly as written. All three tasks matched their `<action>` specifications
and every named acceptance criterion passed on first attempt.

## Threat Model Enforcement Check

- **T-2-01** (repudiation, committed artifact placement): enforced by the `git check-ignore -v`
  check run in Task 2 before committing — empty output, non-zero exit, confirmed above.
- **T-2-04** (repudiation, on-disk-but-not-HEAD): enforced by `git cat-file -e HEAD:...` (exit 0)
  paired with `git status --porcelain` (empty), both confirmed above.
- **T-2-02** (tampering, Phase 1 invalidation): enforced by the fixed eight-element enum check and
  the full pre-existing `test_aa4_governed_result_schema.py` suite passing unchanged (5 pre-existing
  tests + 1 new).
- **T-2-03** (tampering, const-pinning defeats round-trip): enforced by the literal-absence sweep on
  the schema file and by `test_fixture_record_with_other_values_validates`, both confirmed above.
- **T-1-28** (interpreter binding): every command run in this plan used
  `./.venv/Scripts/python.exe` exclusively.
- **T-1-11** (protected worktree): no `git clean`/`reset`/`stash`/`checkout --` was run; `ruff
  check` was scoped to exactly the two test files this plan edited, never repo-wide.
- **T-2-SC** (package installs): zero packages installed; `git diff --quiet -- pyproject.toml`
  confirmed byte-unchanged.
- **T-2-20** (transcription error in the target tuple): explicitly out of scope for this plan per
  the threat register's own text — the sole enforcing check is
  `tests/test_aa4_live_runtime.py::test_frozen_binding_matches_target_tuple`, created by plan 02-04.

## Self-Check: PASSED

- FOUND: schemas/aa4_ctrl039_target_binding.schema.json
- FOUND: schemas/aa4_ctrl039_target_binding.json
- FOUND: tests/test_aa4_ctrl039_target_binding_schema.py
- FOUND: commit 85c5796f8d (Task 1)
- FOUND: commit 3957d78a3e (Task 2)
- FOUND: commit 55a41304f5 (Task 3)
