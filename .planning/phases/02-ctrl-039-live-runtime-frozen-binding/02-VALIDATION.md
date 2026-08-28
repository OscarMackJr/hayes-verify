---
phase: 2
slug: ctrl-039-live-runtime-frozen-binding
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-08-28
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

Task IDs are assigned when plans are written; the requirement→test binding below is fixed now so
the planner must satisfy it rather than invent its own.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | RUNTIME-01 | — | Frozen binding reconstructed from the committed Git blob equals the target tuple; the **one** pinning test permitted to name the literals (D2-04) | unit + pinning | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_frozen_binding_matches_target_tuple -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RUNTIME-01, RUNTIME-03 | T-1-28 | Runtime module is capability-free — imports only `__future__`/`typing`, never `aa4_git_object_provider`, reaching git solely through the injected Protocol (D2-05, D2-07) | structural (AST) | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RUNTIME-02 | — | Binding and live source are distinct frozen types with no shared mutable state; neither substitutes for the other, failing by name (D2-11) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_binding_and_live_source_are_not_interchangeable -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RUNTIME-02 | — | Code inspection of the "distinct constructs, no shared mutable state" claim | manual | `checkpoint:human-verify` — see **Manual-Only Verifications** below | N/A (record) | ⬜ pending |
| TBD | TBD | TBD | RUNTIME-03 | — | No public build-function parameter accepts the target tuple — it cannot enter from a caller | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_build_function_signature_has_no_tuple_parameter -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RUNTIME-04 | — | Caller-supplied revision differing from the frozen binding emits a named governed stop at the single comparison boundary (D2-12) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_revision_mismatch_blocks_with_named_reason -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RUNTIME-05 | — | Non-GET evidence request refused by name before any dispatch; parametrized over `POST`/`PUT`/`DELETE`/`PATCH` plus lowercase `"get"` as a case-sensitivity control (D2-09, D2-10) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_non_get_request_rejected -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RUNTIME-06 | — | Operator/reviewer collision blocks by name — case-insensitive, whitespace-trimmed; absent/empty/non-string operator identity is its own could-not-verify code ranked above every verified-and-failed code (D2-14, D-11) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_operator_reviewer_collision_blocks -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D2-08 | T-1-11 | Read-only verb allowlist refuses `checkout`/`reset`/`clean`/`stash` **before** `subprocess.run` is reached (monkeypatched sentinel fails the test if called) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_git_object_provider.py::test_verb_allowlist_refuses_mutating_verbs -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D2-04 | T-1-19 (Phase-2-scoped analog) | Runtime module source never carries the target literals outside the one pinning test; ships with its own non-vacuity synthetic control | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime_purity.py::test_no_target_literal_in_runtime_module -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D2-02 | — | Committed binding artifact's own schema is self-valid, with parametrized malformation negatives (mirrors `test_aa4_governed_result_schema.py`) | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_ctrl039_target_binding_schema.py -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D-15 | — | Shared envelope accepts Phase 2's check names — **blocked** until `schemas/aa4_governed_result.schema.json`'s `checks[].check` enum is widened past Phase 1's four values | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_governed_result_schema.py -x` | ✅ exists, needs extension | ⬜ pending |
| TBD | TBD | TBD | D2-03 | — | Dirty-check pairs `git status --porcelain -- <path>` with `git cat-file -e HEAD:<path>` — measured: clean/nonexistent/gitignored paths all yield identical empty output, so porcelain alone is not an existence check | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py::test_artifact_drift_between_head_and_worktree_blocks -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D-01 | — | `pyproject.toml` byte-unchanged across the whole phase | command | `git diff --quiet -- pyproject.toml` (exit 0) | ✅ exists | ⬜ pending |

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

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 5s
- [ ] Every command in this file invokes `./.venv/Scripts/python.exe`, never bare `python` (T-1-28)
- [ ] No command in this file is `git clean`/`reset`/`stash`/`checkout --`, `ruff check --fix`, or repo-wide `ruff check src tests` (T-1-11)
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
