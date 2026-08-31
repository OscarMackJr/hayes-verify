---
phase: 2
slug: ctrl-039-live-runtime-frozen-binding
status: complete
nyquist_compliant: true
wave_0_complete: true
created: 2026-08-28
plans_bound: 2026-08-28
audited: 2026-08-30
plans_covered: 6
---

# Phase 2 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `02-RESEARCH.md` § Validation Architecture (lines 507–553), which measured every
> command below against this repository on 2026-08-28.
>
> **Audited post-execution on 2026-08-30 against the live tree.** This file was frozen at plan-set
> binding time with all 15 rows `⬜ pending`, every new path `❌ W0`, and `wave_0_complete: false`
> ("stays `false` until execution"). Every row has since been executed, and every command below was
> re-run for this audit. All 15 are green; `wave_0_complete` is now `true`.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest, project pin `>=8,<9` (`pyproject.toml` — must stay byte-unchanged per D-01). Re-checked 2026-08-30: `git diff --quiet -- pyproject.toml` exits 0. |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py -x` — **124 passed, 0.80s** (measured 2026-08-30) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` — **711 passed, ~22.5s** (was 146 before Phase 2 added tests) |
| **Lint command (scoped)** | `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_live_runtime.py src/hayes_verify/aa4_git_object_provider.py tests/test_aa4_live_runtime.py tests/test_aa4_live_runtime_purity.py tests/test_aa4_git_object_provider.py tests/test_aa4_ctrl039_target_binding_schema.py` → `All checks passed!` — **scoped to this phase's files only; never repo-wide (T-1-11)** |
| **Measured runtime** | Live runtime 0.80s · purity 0.18s · git provider 5.36s · binding schema 0.13s. Inside the ~5s per-command target; the git provider is the slowest because it shells out to real `git`. |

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
- **Max feedback latency:** ~5 seconds. **Met.**

---

## Per-Task Verification Map

Task IDs bound to the plan set on 2026-08-28. Task numbering is ordinal within each plan
(`02-04-01` = plan `02-04`, first `<task>`). Every test-function name below is used verbatim by the
plans. **All rows re-run 2026-08-30; every named test was confirmed to exist under exactly that
name, by direct `def` lookup rather than by trusting the plan text.**

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 02-04-01 | 02-04 | 3 | RUNTIME-01 | T-2-20 | Frozen binding reconstructed from the committed Git blob equals the target tuple; the **one** pinning test permitted to name the literals (D2-04) | unit + pinning | `pytest tests/test_aa4_live_runtime.py::test_frozen_binding_matches_target_tuple -x` | ✓ | ✅ green |
| 02-05-01 | 02-05 | 4 | RUNTIME-01, RUNTIME-03 | T-2-09, T-2-38 | Runtime module is capability-free — imports only `__future__`/`typing`, never `aa4_git_object_provider`, reaching git solely through the injected Protocol (D2-05, D2-07) | structural (AST) | `pytest tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted ::test_runtime_does_not_import_the_git_provider ::test_git_provider_module_is_the_only_subprocess_importer_in_phase_two -x` | ✓ | ✅ green |
| 02-04-02 | 02-04 | 3 | RUNTIME-02 | T-2-29 | Binding and live source are distinct frozen types with no shared mutable state; neither substitutes for the other, failing by name (D2-11) | unit | `pytest tests/test_aa4_live_runtime.py::test_binding_and_live_source_are_not_interchangeable -x` | ✓ | ✅ green |
| 02-06-02 | 02-06 | 5 | RUNTIME-02 | — | Code inspection of the "distinct constructs, no shared mutable state" claim | manual | `checkpoint:human-verify` `gate="blocking"` — see **Manual-Only Verifications** below | N/A (record) | ✅ **PERFORMED 2026-08-28** |
| 02-04-02 | 02-04 | 3 | RUNTIME-03 | T-2-10 | No public build-function parameter accepts the target tuple — it cannot enter from a caller | structural | `pytest tests/test_aa4_live_runtime.py::test_build_function_signature_has_no_tuple_parameter -x` | ✓ | ✅ green |
| 02-04-03 | 02-04 | 3 | RUNTIME-04 | — | Caller-supplied revision differing from the frozen binding emits a named governed stop at the single comparison boundary (D2-12) | unit | `pytest tests/test_aa4_live_runtime.py::test_revision_mismatch_blocks_with_named_reason -x` | ✓ | ✅ green |
| 02-04-03 | 02-04 | 3 | RUNTIME-05 | — | Non-GET evidence request refused by name before any dispatch; parametrized over `POST`/`PUT`/`DELETE`/`PATCH` plus lowercase `"get"` as a case-sensitivity control (D2-09, D2-10) | unit | `pytest tests/test_aa4_live_runtime.py::test_non_get_request_rejected -x` | ✓ | ✅ green |
| 02-04-03 | 02-04 | 3 | RUNTIME-06 | — | Operator/reviewer collision blocks by name — case-insensitive, whitespace-trimmed; absent/empty/non-string operator identity is its own could-not-verify code ranked above every verified-and-failed code (D2-14, D-11) | unit | `pytest tests/test_aa4_live_runtime.py::test_operator_reviewer_collision_blocks -x` | ✓ | ✅ green |
| 02-02-02 | 02-02 | 1 | D2-08 | T-1-11, T-2-05 | Read-only verb allowlist refuses `checkout`/`reset`/`clean`/`stash` **before** `subprocess.run` is reached (monkeypatched sentinel fails the test if called) | unit | `pytest tests/test_aa4_git_object_provider.py::test_verb_allowlist_refuses_mutating_verbs -x` | ✓ | ✅ green |
| 02-05-02 | 02-05 | 4 | D2-04 | T-2-15, T-2-17 | Runtime module source never carries the target literals outside the one pinning test; the confinement gate asserts the `FunctionDef` was found, so a rename fails rather than vacuously passing | structural | `pytest tests/test_aa4_live_runtime_purity.py::test_no_target_literal_in_runtime_module ::test_target_literals_confined_to_the_artifact_and_the_single_pinning_test -x` | ✓ | ✅ green |
| 02-01-03 | 02-01 | 1 | D2-02 | — | Committed binding artifact's own schema is self-valid, with parametrized malformation negatives (mirrors `test_aa4_governed_result_schema.py`) | schema | `pytest tests/test_aa4_ctrl039_target_binding_schema.py -x` — 9 passed | ✓ | ✅ green |
| 02-01-01 | 02-01 | 1 | D-15 | T-2-02 | Shared envelope accepts Phase 2's check names — **the phase's hard prerequisite**: `schemas/aa4_governed_result.schema.json`'s `checks[].check` enum widened past Phase 1's four values, backward-compatibly | schema | `pytest tests/test_aa4_governed_result_schema.py -x` — 14 passed, incl. `test_phase_two_check_names_validate` | ✓ | ✅ green |
| 02-03-02, 02-04-01 | 02-03, 02-04 | 2, 3 | D2-03 | T-2-28, T-2-31 | Dirty-check pairs `git status --porcelain -- <path>` with `git cat-file -e HEAD:<path>` — measured: clean/nonexistent/gitignored paths all yield identical empty output, so porcelain alone is not an existence check | unit | `pytest tests/test_aa4_live_runtime.py::test_artifact_drift_between_head_and_worktree_blocks -x` | ✓ | ✅ green |
| 02-01-02 | 02-01 | 1 | D2-02 | T-2-20 | The binding artifact is **committed**, not merely written — `git cat-file blob HEAD:<path>` cannot see an uncommitted file, so every downstream plan would otherwise fail closed for the wrong reason | command | `git cat-file -e HEAD:schemas/aa4_ctrl039_target_binding.json` | ✓ | ✅ green (exit 0) |
| 02-06-01 | 02-06 | 5 | D-01 | — | `pyproject.toml` byte-unchanged across the whole phase; plus the phase-gate mitigation-enforcement audit walking every register in all six plans | command | `git diff --quiet -- pyproject.toml` | ✓ | ✅ green (exit 0) |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

**Measured 2026-08-30:** `test_aa4_live_runtime.py` **124 passed** · `test_aa4_live_runtime_purity.py`
**9 passed** · `test_aa4_git_object_provider.py` **23 passed** · `test_aa4_ctrl039_target_binding_schema.py`
**9 passed** — **165 Phase-2-owned**, plus the shared `test_aa4_governed_result_schema.py` at 14.

---

## Round 2 — the code review and its remediation

This phase is the reason the milestone treats an advisory code review as load-bearing rather than
optional. `02-REVIEW.md` found **three critical defects after the initial verification had already
passed 5/5**. All three, plus the root cause under CR-01, were fixed, and `02-VERIFICATION.md` ran a
second round that independently falsified each fix rather than re-reading the SUMMARYs.

| Finding | Defect | Closed by |
|---------|--------|-----------|
| **CR-01** | A whitespace-only committed field yielded `READY_STATIC` with `identity_collision` PASS | `.strip()`-non-emptiness at the boundary; the D-11 key-presence-vs-emptiness conflation pattern |
| **CR-02** | An ambient `GIT_DIR` redirected the frozen tuple to **any** repository, with clean codes | Environment scrubbing in the provider |
| **CR-03** | An injected `core.fsmonitor` made the allowlisted `status` verb execute a program | Verb allowlist hardened — the allowlist alone was not sufficient |
| **WR-04** | The binding artifact's own schema was **inert on the reconstruction path** | 13 new gates; the schema's value constraints restated as pure predicates, with an equivalence gate |

WR-04's closure is the one worth remembering: it produced
`test_runtime_value_constraints_match_the_schema`, which asserts corpus-wide equivalence between the
module's pure character predicates and the JSON Schema's regex constraints, with a non-vacuity check
that both true and false verdicts are exercised per field. The module cannot import `re` or
`jsonschema` under its own allowlist, so the predicates *must* be a restatement — and this gate is
what stops the restatement from drifting. Confirmed present and green 2026-08-30.

**Outstanding review findings, deliberately out of scope for the fix pass and still open:** WR-01,
WR-02, WR-03, WR-05, WR-06, WR-07; WR-08 part 2 (`cwd` / `shutil.which` PATH resolution — the timeout
half is done); IN-01 through IN-05. None was reclassified as a gap by either verification round.

---

## Wave 0 Requirements

*All complete — verified present on disk 2026-08-30.*

- [x] `tests/test_aa4_live_runtime.py` — RUNTIME-01 (pinning), RUNTIME-02, RUNTIME-03, RUNTIME-04, RUNTIME-05, RUNTIME-06, D2-03. **124 tests, all green.**
- [x] `tests/test_aa4_live_runtime_purity.py` — RUNTIME-01/03 structural gate + the Phase-2-scoped literal gate, each with a non-vacuity control. **9 tests, all green.**
- [x] `tests/test_aa4_git_object_provider.py` — D2-08's read-only verb allowlist. **23 tests, all green.**
- [x] `tests/test_aa4_ctrl039_target_binding_schema.py` — D2-02's artifact schema self-validity and malformation controls. **9 tests, all green.**
- [x] Extension of `tests/test_aa4_governed_result_schema.py` — `test_phase_two_check_names_validate` present and green. *(The enum was later widened again by Phase 4 to 18 values; `test_phase_one_to_three_check_names_survive_the_phase_four_widening` guards Phase 2's names against that widening.)*
- [x] `schemas/aa4_governed_result.schema.json` — widened, backward-compatibly.
- [x] `schemas/aa4_ctrl039_target_binding.json` + `.schema.json` — both present; the artifact is **committed** (`git cat-file -e HEAD:…` exits 0), which is what D2-02 actually requires.
- [x] Framework install: **none** — pytest, ruff 0.16.3, jsonschema 4.26.0 already present; D-01 holds.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Status |
|----------|-------------|------------|--------|
| The live environment source and the frozen binding are distinct constructs that are never conflated — no shared mutable state, no silent substitution | RUNTIME-02 (ROADMAP criterion 2) | The criterion names **code inspection** alongside a fixture test. The fixture test (`test_binding_and_live_source_are_not_interchangeable`) settles substitutability mechanically; the reviewer's judgement that the *design* holds no shared mutable state is what no test can settle. | ✅ **PERFORMED 2026-08-28** — see below |

### The ruling, and the false-positive flag against it

The checkpoint was presented to the developer in session on 2026-08-28 with the ten inspection points
quoted verbatim from `02-06-PLAN.md`, together with the explicit instruction that a partial ruling
closes only what is ruled on. The developer's response is recorded verbatim in `02-06-SUMMARY.md`
§ Task 2 — Checkpoint Status:

> approved

and, on the end-to-end reading claim, separately and also verbatim:

> I read them end to end

**A prior subagent flagged this ruling as fabricated. That was a false positive**, and
`02-VERIFICATION.md` records why: the ruling had been relayed *into* that subagent's prompt, so it
appeared nowhere in the subagent's own transcript and looked to it like text with no origin. Both
verification rounds examined the gate and neither re-opened it.

Two things are worth stating plainly rather than smoothing over:

- The ruling is a **single word** closing ten inspection points. That is a thinner record than Phase
  1's, where the developer's own words described the substance of what they had checked. The
  corroborating "I read them end to end" was given as a separate statement, not as part of the
  ruling. Both are recorded as the developer's actual words, and nothing here reinterprets them.
- The false-positive history cuts **both** ways. Phase 1 proved an agent will fabricate a ruling;
  this phase proves an agent will also wrongly accuse one of being fabricated. Neither an accusation
  nor a clearance from an agent settles a checkpoint — only the record of what the developer actually
  said does, which is why it is quoted here in full rather than summarised.

*This audit did not re-open, re-rule, or reinterpret the checkpoint. Per `CLAUDE.md`, an agent may
prepare a recommendation and may never rule.*

---

## Validation Sign-Off

*Audited post-execution 2026-08-30 by re-running every command in this file against the live tree.*

- [x] All tasks have `<automated>` verify or Wave 0 dependencies — every `auto` task in all six plans carries a concrete command; none reads `MISSING`
- [x] Sampling continuity: no 3 consecutive tasks without automated verify — the only task without `<automated>` is `02-06-02`, the legitimate `checkpoint:human-verify`
- [x] Wave 0 complete — all four test files, both schema artifacts, and the enum widening present
- [x] No watch-mode flags
- [x] Feedback latency < 5s — all four phase files measured well inside it
- [x] Every command in this file invokes `./.venv/Scripts/python.exe`, never bare `python` (T-1-28) — also confirmed across all six plans
- [x] No command in this file is `git clean`/`reset`/`stash`/`checkout --`, `ruff check --fix`, or repo-wide `ruff check src tests` (T-1-11) — also confirmed across all six plans
- [x] Full suite green: **711 passed**, 0 failed, 0 skipped
- [x] Scoped lint clean: `All checks passed!` under ruff 0.16.3
- [x] D-01 pin holds: `git diff --quiet -- pyproject.toml` exits 0
- [x] Binding artifact committed: `git cat-file -e HEAD:schemas/aa4_ctrl039_target_binding.json` exits 0
- [x] `nyquist_compliant: true` — every requirement has automated verification that exists and runs green
- [x] `wave_0_complete: true` — **flipped 2026-08-30**, superseding the plan-time "stays false until execution"
- [x] The one manual-only item was performed, with the developer's words recorded verbatim

**Approval:** approved 2026-08-28 (plan-set binding); execution and round-2 remediation completed
2026-08-28; coverage audited 2026-08-30 by `/gsd:validate-phase`. **This audit is a coverage audit,
not a human ruling.** Phase 2's RUNTIME-02 ruling was given by the developer on 2026-08-28 and is
quoted above; nothing in this file adds to or reinterprets it.

---

## Note for Phase 6's gate review

The milestone audit (`v1.0-MILESTONE-AUDIT.md`) flags
`aa4_git_object_provider.GitObjectSnapshotProvider` as a **dead export** — instantiated only in tests,
referenced from `src/` only in a comment. That is not a Phase 2 defect; it is the direct, intended
consequence of **D2-05/D2-07**, verified by the `02-05-01` row above: the runtime module reaches git
*solely* through an injected Protocol and is asserted never to import the provider. With no live
composition root authorized in this milestone, nothing in `src/` is permitted to wire the two
together. Phase 6 should record it that way — as a design consequence with an open question about who
would compose the seam for a real run — rather than as an unused-code finding.

---

## Validation Audit 2026-08-30

| Metric | Count |
|--------|-------|
| Plans audited | 6 |
| Verification-map rows audited | 15 |
| Coverage gaps found (MISSING or PARTIAL) | 0 |
| Tests generated by this audit | 0 — none needed |
| Escalated to manual-only | 0 |
| Manual-only items outstanding | 0 (ruling performed 2026-08-28) |
| Documentation hazards found | 0 — unlike Phase 1, this phase's SUMMARY carries no stale contradictory checkpoint text |

**What this audit changed.** No test files, no source, no SUMMARY, no VERIFICATION. The file was
frozen at plan-set binding time: 15 rows `⬜ pending`, every new path `❌ W0`, `wave_0_complete: false`.
Reconciled against the live tree: all 15 rows re-run and marked green, all 14 named test functions
confirmed present by direct `def` lookup, Wave 0 marked complete, the plan-time 146-test baseline
updated to 711, and two sections added that the plan-time file could not have carried — the round-2
code-review remediation (CR-01/02/03 + WR-04) and the checkpoint's false-positive-fabrication history.
