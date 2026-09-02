---
phase: 8
slug: identity-preservation-non-substitution
status: approved
nyquist_compliant: true
wave_0_complete: false
created: 2026-09-01
---

# Phase 8 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `08-RESEARCH.md` § Validation Architecture.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (sole framework; 946 tests collected at Phase 7 close) |
| **Config file** | `pyproject.toml` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest tests/test_stream_<touched_file>.py -x` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Estimated runtime** | ~single-module quick run: seconds; full suite: re-measure at first Wave 0 commit |

**Interpreter binding (CLAUDE.md, threat T-1-28):** every command above uses
`./.venv/Scripts/python.exe`. Bare `python` resolves against a sibling worktree at
`C:\temp\standars\hayes-aa4-runtime-promotion\src` that shadows `hayes_verify`, and will silently
test the wrong repository. Never substitute it.

**Protected worktree (CLAUDE.md, threat T-1-11):** lint only the files the current task edits.
Never run `ruff check --fix` or repo-wide `ruff check src tests`.

**Concurrency caution (MEMORY.md):** `--basetemp` is fixed, so two pytest runs in this tree delete
each other's live `tmp_path`. Phase 8's REF-03 mutation-proof test builds a scratch git repo under
`tmp_path` — check for a second pytest process before blaming that test for a failure.

---

## Sampling Rate

- **After every task commit:** the touched file's own test module, in isolation, with `-x`.
- **After every plan wave:** the phase's derived surface (`tests/test_stream_*.py` plus
  `tests/test_stream_phase_governance.py`'s derived-surface sweeps) plus the four Phase-5 suite-wide
  gates — `test_aa4_suite_structural_map.py`, `test_aa4_suite_lint.py`, `test_aa4_suite_offline.py`,
  `test_aa4_suite_credential_sweep.py`. This is the same wave-boundary set Phase 7 used.
- **Before `/gsd:verify-work`:** full suite green — `./.venv/Scripts/python.exe -m pytest -q`,
  expecting ≥946 passed / 0 failed. Re-measure the exact new total once Phase 8's tests exist.
- **Max feedback latency:** single-module quick run — target < 30s.

---

## Per-Task Verification Map

Task IDs are assigned by the planner. This table carries the per-**requirement** contract each task
must map onto; the executor fills `Task ID` / `Plan` / `Wave` / `Threat Ref` / `Status` as plans
land.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | IDENT-01 | TBD | Every identity value is byte-comparable to its source artifact via independent re-read (2 legs) | unit/integration, against real git objects | `./.venv/Scripts/python.exe -m pytest tests/test_stream_adapter_aa4.py tests/test_stream_adapter_ruby.py tests/test_stream_adapter_cpp3.py -k identity -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | IDENT-02 | TBD | Negative control fails on MERGED / AVERAGED / COLLAPSED identity — three offenders, each observed RED first | unit | `./.venv/Scripts/python.exe -m pytest tests/test_stream_portfolio_reader.py -k "collapse or provenance or arithmetic or vocabulary" -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | IDENT-03 | TBD | A claim citing RB6G18's `aa4_state_remains_frozen` as AA4 authority fails, driven live against the real Ruby envelope | unit | `./.venv/Scripts/python.exe -m pytest tests/test_stream_identity_authority.py -x` | ❌ W0 (new file + new module) | ⬜ pending |
| TBD | TBD | TBD | REF-02 | TBD | Layer writes nothing into any stream's record — capability leg (shipped `ALLOWED_GIT_VERBS` whitelist) + observation leg (new before/after) | unit + integration | `./.venv/Scripts/python.exe -m pytest tests/test_stream_git_object_provider.py -k allowed_verbs -x` (capability, existing) plus the new observation test | Capability ✓ shipped · Observation ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | REF-03 | TBD | All 18 objects byte-identical after a full run; comparator observed RED against a real mutation | integration, throwaway git repo under `tmp_path` | `./.venv/Scripts/python.exe -m pytest tests/test_stream_portfolio_reader.py -k mutation_proof -x` | ❌ W0 (new test + scratch-repo fixture helper) | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

No existing test infrastructure covers any of this phase's five requirements. Every gap below is
genuinely new, though each extends an established convention in an existing test file rather than
introducing a new testing pattern.

- [ ] `tests/test_stream_identity_authority.py` — new file, covers IDENT-03 (D8-10/11/12/13). The
      module it tests (`stream_identity_authority.py`, or the planner's chosen name) does not exist
      yet either.
- [ ] Identity-map tests in `tests/test_stream_adapter_{aa4,ruby,cpp3}.py` — covers IDENT-01
      (D8-02/03/05).
- [ ] Collapse-control tests in `tests/test_stream_portfolio_reader.py` — covers IDENT-02
      (D8-06/07/08/09), including the AST no-arithmetic gate and the vocabulary-disjointness
      extension.
- [ ] Schema `identity` `$def` and its negative controls in
      `tests/test_stream_portfolio_envelope_schema.py` — covers D8-04.
- [ ] CR-01 regression extension in `tests/test_stream_adapter_cpp3.py` — covers D8-01.
- [ ] Mutation-proof scratch-repo fixture helper + tests in `tests/test_stream_portfolio_reader.py`
      (or a new sibling test file) — covers the REF-02 observation leg and REF-03 in full
      (D8-14/15/16/17).
- [ ] Framework install: **none required** — pytest and jsonschema are installed and working.

**Non-vacuity is a Wave 0 obligation, not a later refinement.** Every absence-asserting gate this
phase adds (AST no-arithmetic, no-import-of-provider) must first be driven against a synthetic
offender and observed to fire, before it is trusted against real adapter source. A gate that has
never been shown to detect a violation is the CR-01 failure class this phase exists to close.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Protected-worktree attestation baseline (D8-14) | REF-03 | The baseline is a live property of this working tree, not a fixture — it drifts with unrelated Wave 2D work and cannot be asserted as a constant | Re-measure immediately before editing, per CONTEXT.md's explicit instruction: `git status --porcelain \| wc -l` and `git for-each-ref \| wc -l`. Research recorded 255 / 77 on 2026-09-01; do **not** treat those as current. |
| Fixture-only IDENT-03 predicate arms for CPP3 and AA4 | IDENT-03 | CPP3 and AA4 declare no cross-stream assertions, so only the Ruby arm has live data. CONTEXT.md forbids fabricating data to close the gap. | The plan must state explicitly, in writing, why a fixture-only arm is acceptable for those two streams. This is a written-record verification, not a test. |

---

## Validation Sign-Off

Signed off against the plan set `08-01-PLAN.md` … `08-07-PLAN.md` (7 plans, 7 waves, 19 tasks),
after `gsd-plan-checker` returned VERIFICATION PASSED on 2026-09-01.

- [x] All tasks have `<automated>` verify or Wave 0 dependencies — all 19 tasks carry an
      `<automated>` verify command
- [x] Sampling continuity: no 3 consecutive tasks without automated verify — 100% coverage, so
      trivially satisfied
- [x] Wave 0 covers all MISSING references — every gap in § Wave 0 Requirements is claimed by a
      named task; see `wave_0_complete` note below
- [x] Every absence-asserting gate has a non-vacuity control **planned** — each is a named
      acceptance criterion, not prose. Plan `08-05` Task 1 drives the AST gate against six
      synthetic offenders *before* Task 2 points it at real source. The RED **observation** itself
      is an execution-time event and is not claimed here.
- [x] No watch-mode flags — none appear in any plan
- [x] Feedback latency < 30s for per-task quick runs — every per-task command targets a single test
      module with `-x`. Structural, not stopwatch-measured; re-check at the first task commit.
- [x] `nyquist_compliant: true` set in frontmatter

**`wave_0_complete` remains `false`, deliberately.** This phase has no separate Wave 0. Every gap in
§ Wave 0 Requirements is closed *inside* plans `08-01`..`08-07`, and none of those test files exists
in the tree yet. The flag flips when they do. Marking it complete now would assert infrastructure
that has not been built — the exact failure class CLAUDE.md § Threat models exists to prevent.

**Approval:** approved 2026-09-01 — plan-set contract only. This sign-off certifies that the plans
satisfy the Nyquist contract; it certifies nothing about executed code.
