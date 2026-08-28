---
phase: 2
slug: ctrl-039-live-runtime-frozen-binding
status: approved
nyquist_compliant: true
wave_0_complete: false
created: 2026-08-28
plans_bound: 2026-08-28
---

# Phase 2 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `02-RESEARCH.md` § Validation Architecture (lines 507–553), which measured every
> command below against this repository on 2026-08-28.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest, project pin `>=8,<9` (`pyproject.toml` — must stay byte-unchanged per D-01) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py -x` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Estimated runtime** | ~1 second (measured: `146 passed in 0.73s` before Phase 2 adds tests) |

**Interpreter binding is part of the contract (T-1-28).** Every command in this file invokes
`./.venv/Scripts/python.exe` explicitly. Bare `python` resolves `hayes_verify` from the sibling
worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` and silently tests the wrong
repository. A command in this file written as bare `python` is a defect in this file.

---

## Sampling Rate

- **After every task commit:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime*.py tests/test_aa4_git_object_provider.py -x`
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q` (full suite, offline)
- **Before `/gsd:verify-work`:** full suite green, scoped `ruff check` over Phase 2's new files only
  (never repo-wide — T-1-11), and `git diff --quiet -- pyproject.toml` exits 0
- **Max feedback latency:** ~5 seconds

---

## Per-Task Verification Map

Task IDs bound to the plan set on 2026-08-28. Task numbering is ordinal within each plan
(`02-04-01` = plan `02-04`, first `<task>`). Every test-function name below is used verbatim by the
plans — the plan-checker confirmed no unexplained deviations.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 02-04-01 | 02-04 | 3 | RUNTIME-01 | T-2-20 | Frozen binding reconstructed from the committed Git blob equals the target tuple; the **one** pinning test permitted to name the literals (D2-04) | unit + pinning | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_frozen_binding_matches_target_tuple -x` | ❌ W0 | ⬜ pending |
| 02-05-01 | 02-05 | 4 | RUNTIME-01, RUNTIME-03 | T-2-09, T-2-38 | Runtime module is capability-free — imports only `__future__`/`typing`, never `aa4_git_object_provider`, reaching git solely through the injected Protocol (D2-05, D2-07) | structural (AST) | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted tests/test_aa4_live_runtime_purity.py::test_runtime_does_not_import_the_git_provider tests/test_aa4_live_runtime_purity.py::test_git_provider_module_is_the_only_subprocess_importer_in_phase_two -x` | ❌ W0 | ⬜ pending |
| 02-04-02 | 02-04 | 3 | RUNTIME-02 | T-2-29 | Binding and live source are distinct frozen types with no shared mutable state; neither substitutes for the other, failing by name (D2-11) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_binding_and_live_source_are_not_interchangeable -x` | ❌ W0 | ⬜ pending |
| 02-06-02 | 02-06 | 5 | RUNTIME-02 | — | Code inspection of the "distinct constructs, no shared mutable state" claim | manual | `checkpoint:human-verify` `gate="blocking"` — see **Manual-Only Verifications** below | N/A (record) | ⬜ pending |
| 02-04-02 | 02-04 | 3 | RUNTIME-03 | T-2-10 | No public build-function parameter accepts the target tuple — it cannot enter from a caller | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_build_function_signature_has_no_tuple_parameter -x` | ❌ W0 | ⬜ pending |
| 02-04-03 | 02-04 | 3 | RUNTIME-04 | — | Caller-supplied revision differing from the frozen binding emits a named governed stop at the single comparison boundary (D2-12) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_revision_mismatch_blocks_with_named_reason -x` | ❌ W0 | ⬜ pending |
| 02-04-03 | 02-04 | 3 | RUNTIME-05 | — | Non-GET evidence request refused by name before any dispatch; parametrized over `POST`/`PUT`/`DELETE`/`PATCH` plus lowercase `"get"` as a case-sensitivity control (D2-09, D2-10) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_non_get_request_rejected -x` | ❌ W0 | ⬜ pending |
| 02-04-03 | 02-04 | 3 | RUNTIME-06 | — | Operator/reviewer collision blocks by name — case-insensitive, whitespace-trimmed; absent/empty/non-string operator identity is its own could-not-verify code ranked above every verified-and-failed code (D2-14, D-11) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_operator_reviewer_collision_blocks -x` | ❌ W0 | ⬜ pending |
| 02-02-02 | 02-02 | 1 | D2-08 | T-1-11, T-2-05 | Read-only verb allowlist refuses `checkout`/`reset`/`clean`/`stash` **before** `subprocess.run` is reached (monkeypatched sentinel fails the test if called) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_git_object_provider.py::test_verb_allowlist_refuses_mutating_verbs -x` | ❌ W0 | ⬜ pending |
| 02-05-02 | 02-05 | 4 | D2-04 | T-2-15, T-2-17 | Runtime module source never carries the target literals outside the one pinning test; the confinement gate asserts the `FunctionDef` was found, so a rename fails rather than vacuously passing | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime_purity.py::test_no_target_literal_in_runtime_module tests/test_aa4_live_runtime_purity.py::test_target_literals_confined_to_the_artifact_and_the_single_pinning_test -x` | ❌ W0 | ⬜ pending |
| 02-01-03 | 02-01 | 1 | D2-02 | — | Committed binding artifact's own schema is self-valid, with parametrized malformation negatives (mirrors `test_aa4_governed_result_schema.py`) | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_ctrl039_target_binding_schema.py -x` | ❌ W0 | ⬜ pending |
| 02-01-01 | 02-01 | 1 | D-15 | T-2-02 | Shared envelope accepts Phase 2's check names — **the phase's hard prerequisite**: every schema-validating task below depends on `schemas/aa4_governed_result.schema.json`'s `checks[].check` enum being widened past Phase 1's four values, backward-compatibly | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_governed_result_schema.py -x` | ✅ exists, extended by this task | ⬜ pending |
| 02-03-02, 02-04-01 | 02-03, 02-04 | 2, 3 | D2-03 | T-2-28, T-2-31 | Dirty-check pairs `git status --porcelain -- <path>` with `git cat-file -e HEAD:<path>` — measured: clean/nonexistent/gitignored paths all yield identical empty output, so porcelain alone is not an existence check. `02-03-02` carries the in-plan stub assertion on `worktree_matches_head` (True / False / key-absent); `02-04-01` carries the end-to-end unit test | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_artifact_drift_between_head_and_worktree_blocks -x` | ❌ W0 | ⬜ pending |
| 02-01-02 | 02-01 | 1 | D2-02 | T-2-20 | The binding artifact is **committed**, not merely written — `git cat-file blob HEAD:<path>` cannot see an uncommitted file, so every downstream plan would otherwise fail closed for the wrong reason | command | `git cat-file -e HEAD:schemas/aa4_ctrl039_target_binding.json` (exit 0) | ❌ W0 | ⬜ pending |
| 02-06-01 | 02-06 | 5 | D-01 | — | `pyproject.toml` byte-unchanged across the whole phase; plus the phase-gate mitigation-enforcement audit walking every register in all six plans | command | `git diff --quiet -- pyproject.toml` (exit 0) | ✅ exists | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_aa4_live_runtime.py` — RUNTIME-01 (pinning), RUNTIME-02, RUNTIME-03, RUNTIME-04, RUNTIME-05, RUNTIME-06, D2-03
- [ ] `tests/test_aa4_live_runtime_purity.py` — RUNTIME-01/03 structural gate + the Phase-2-scoped literal gate, each with a non-vacuity control
- [ ] `tests/test_aa4_git_object_provider.py` — D2-08's read-only verb allowlist
- [ ] `tests/test_aa4_ctrl039_target_binding_schema.py` — D2-02's artifact schema self-validity and malformation controls
- [ ] Extension of `tests/test_aa4_governed_result_schema.py` — one positive control for a Phase-2-shaped `checks[].check` value
- [ ] `schemas/aa4_governed_result.schema.json` — widen the `checks[].check` enum (a schema task, not a test file, but a hard prerequisite for every schema-validation row above)
- [ ] Framework install: **none** — pytest, ruff 0.16.3, and jsonschema 4.26.0 are already present; D-01 holds

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The live environment source and the frozen binding are distinct constructs that are never conflated — no shared mutable state, no silent substitution | RUNTIME-02 (ROADMAP criterion 2) | The criterion names **code inspection** alongside a fixture test. The fixture test (`test_binding_and_live_source_are_not_interchangeable`) settles substitutability mechanically; the reviewer's judgement that the *design* holds no shared mutable state is what no test can settle. | A `checkpoint:human-verify` gate, `gate="blocking"`, using Phase 1's `01-06-PLAN.md` Task 2 as the structural template. Per `CLAUDE.md`: it is **never** satisfied by agent-authored text, **never** auto-approvable regardless of `workflow.auto_advance`, and a partial ruling closes only the part ruled on. An agent may prepare an inspection recommendation (see `01-INSPECTION-RECOMMENDATION.md` for the eight-point format); it may not rule, and it may not record a ruling that was not given. If the checkpoint has not been performed, the correct record is that it has not been performed. |

---

## Validation Sign-Off

Verified against the finished six-plan set by the gsd-plan-checker on 2026-08-28.

- [x] All tasks have `<automated>` verify or Wave 0 dependencies — every `auto` task in all six plans carries a concrete command; none reads `MISSING`
- [x] Sampling continuity: no 3 consecutive tasks without automated verify — continuity is effectively 100%; the only task without `<automated>` is `02-06-02`, the legitimate `checkpoint:human-verify`
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 5s
- [x] Every command in this file invokes `./.venv/Scripts/python.exe`, never bare `python` (T-1-28) — also confirmed across all six plans
- [x] No command in this file is `git clean`/`reset`/`stash`/`checkout --`, `ruff check --fix`, or repo-wide `ruff check src tests` (T-1-11) — also confirmed across all six plans
- [x] `nyquist_compliant: true` set in frontmatter
- [ ] `wave_0_complete` — stays `false` until execution: the four new test files and the schema
      widening in the Wave 0 list do not exist in the tree yet. The executor flips this.

**Approval:** approved 2026-08-28 (plan-set binding). Execution-time status columns above remain
`⬜ pending` until `/gsd:execute-phase 02` runs.
