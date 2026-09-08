---
phase: 14
slug: v1-0-debt-triage
status: draft
nyquist_compliant: true
wave_0_complete: true
created: 2026-09-08
---

# Phase 14 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `14-RESEARCH.md` § Validation Architecture. Every command below is written for
> `./.venv/Scripts/python.exe` per CLAUDE.md's interpreter-binding invariant (T-1-28) — a bare
> `python` here analyses the sibling worktree at
> `C:\temp\standars\hayes-aa4-runtime-promotion\src`, not this repository.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (pinned by `pyproject.toml`; unchanged since Phase 12) |
| **Config file** | `pyproject.toml` — `[tool.pytest.ini_options]`, `addopts` includes `--basetemp=.pytest-temp` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q <file>` (single file, scoped) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Estimated runtime** | Single file: ~1–20s. `--collect-only` per selector: ~0.2–1.3s. **Full suite: 214.42s at last measure (1307 passed / 0 failed, HEAD), but has ranged 8.5–30 min in this same tree on the same day — budget pessimistically.** |

**Concurrency hazard (binding).** `--basetemp=.pytest-temp` is a *fixed* path. Two pytest processes
in this tree share it and delete each other's live `tmp_path`. Never run two pytest invocations
concurrently — one plan per wave, sequential, exactly as Phases 12 and 13 ran.

**Full-suite budget for this phase: ONE run**, in the final plan, after the last code change.
Every other plan verifies with targeted per-file runs and cites the standing figure rather than
re-measuring it.

---

## Sampling Rate

- **After every task commit:** the targeted `pytest -q <file>` for the file that task touched, plus
  `ruff check <file>` scoped to that file only (never repo-wide — T-1-11).
- **After every plan wave:** the targeted runs for every file the wave touched, combined in one
  invocation.
- **Before phase verification:** the single budgeted full-suite run.
- **Max feedback latency:** ~20s for the per-task loop.

---

## Per-Task Verification Map

Populated 2026-09-08 from the seven plans' own `<verify>` blocks after planning completed (17 tasks
across 7 sequential waves). DEBT-01 is a re-derivation and disposition-record wave; DEBT-02 carries
the engineering. Every command below was extracted from the plan text, not transcribed by hand.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 14-01-01 | 01 | 1 | DEBT-01 | per-plan `<threat_model>` | Write the 19-row triage census | record | `./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('.planning/phases/14-v1-0-de...` | ✅ | ⬜ pending |
| 14-01-02 | 01 | 1 | DEBT-01 | per-plan `<threat_model>` | Correct the stale "11 remaining" in ROADMAP.md and REQUIREME | record | `./.venv/Scripts/python.exe -c "import pathlib; b=pathlib.Path('.planning/ROADMAP.md').read_by...` | ✅ | ⬜ pending |
| 14-02-01 | 02 | 2 | DEBT-01, DEBT-02 | per-plan `<threat_model>` | Build the four-state checkpoint-record gate, RED first | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_checkpo...` | ✅ | ⬜ pending |
| 14-02-02 | 02 | 2 | DEBT-01, DEBT-02 | per-plan `<threat_model>` | Write the three non-binding recommendations | record | `./.venv/Scripts/python.exe -c "..."` (multi-line inline script; see `14-02-PLAN.md` Task 2 `<verify>` for the full text) | ✅ | ⬜ pending |
| 14-02-03 | 02 | 2 | DEBT-01, DEBT-02 | per-plan `<threat_model>` | Developer disposition on the three judgement calls | checkpoint | `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_checkpo...` | ✅ | ⬜ pending |
| 14-03-01 | 03 | 3 | DEBT-02 | per-plan `<threat_model>` | N3 — the reverse-direction tier-set assertion | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "upstream_tier...` | ✅ | ⬜ pending |
| 14-03-02 | 03 | 3 | DEBT-02 | per-plan `<threat_model>` | T-3-37 — read envelope['detail']['by_code'] and make _merge_ | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_real_evidence.py -k "by_code" --basete...` | ✅ | ⬜ pending |
| 14-04-01 | 04 | 4 | DEBT-02 | per-plan `<threat_model>` | REVIEWED_MODULES totality against the live module population | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_d8_closure_structural_map.py --basetemp=.p...` | ✅ | ⬜ pending |
| 14-04-02 | 04 | 4 | DEBT-02 | per-plan `<threat_model>` | MODULE_ENTRY_POINTS totality against the same population | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_analyser.py --basetemp=.pytest-temp` | ✅ | ⬜ pending |
| 14-05-01 | 05 | 5 | DEBT-02 | per-plan `<threat_model>` | Give Phase 1 a CHECK_NAMES constant and derive its checks li | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_github_app_launcher.py tests/test_aa4_...` | ✅ | ⬜ pending |
| 14-05-02 | 05 | 5 | DEBT-02 | per-plan `<threat_model>` | The forward correspondence gate for Phase 1 | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_github_app_launcher.py --basetemp=.pyt...` | ✅ | ⬜ pending |
| 14-05-03 | 05 | 5 | DEBT-02 | per-plan `<threat_model>` | The reverse direction — every enum value is emitted by some  | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_analyser.py --basetemp=.pytest-temp` | ✅ | ⬜ pending |
| 14-06-01 | 06 | 6 | DEBT-02 | per-plan `<threat_model>` | W1 — prove every returned record passed through the single v | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "single_valida...` | ✅ | ⬜ pending |
| 14-06-02 | 06 | 6 | DEBT-02 | per-plan `<threat_model>` | W3/W4 — pin the interlock between Phase 4's codes[0] and Pha | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "phase_threes_...` | ✅ | ⬜ pending |
| 14-07-01 | 07 | 7 | DEBT-01, DEBT-02 | per-plan `<threat_model>` | Write the final disposition record | record | `./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('.planning/phases/14-v1-0-de...` | ✅ | ⬜ pending |
| 14-07-02 | 07 | 7 | DEBT-01, DEBT-02 | per-plan `<threat_model>` | Build the resolver that proves the closure record's citation | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_debt_cl...` | ✅ | ⬜ pending |
| 14-07-03 | 07 | 7 | DEBT-01, DEBT-02 | per-plan `<threat_model>` | The one budgeted full-suite run and the closing assertions | suite | `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp` | ✅ | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements — pytest, ruff and the venv interpreter are
already installed and in use across Phases 1–13. No framework install, no `conftest.py` creation,
no new dependency.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The `accept`-vs-discharge ruling on the three judgement-call items (Boundary 5's netblock plugin, N4's orphaned `validate_evidence_record`, the Phase 2 `fsmonitor` flake) | DEBT-02 | Per CLAUDE.md § Human checkpoints, an agent **may prepare a recommendation; it may not rule.** These three are dispositions, not defects with a correct answer — the judgement is the developer's. | Plan routes each to a `checkpoint:human-verify` gate with a prepared, explicitly non-binding recommendation. Record the response verbatim in the four-state (RULED / NOT PERFORMED / PARTIAL / DEFECT) shape. Never auto-approve regardless of `workflow.auto_advance`. |
| Whether the Phase 2 `fsmonitor` flake still reproduces non-deterministically | DEBT-01 | Confirming it would cost a full-suite run under load, for low value — `14-RESEARCH.md` Open Question 2 flags this explicitly rather than guessing. | Either accept the item's existing characterisation with that limitation stated in writing, or spend the budgeted run. Do not assert it is fixed without evidence. |

---

## Validation Sign-Off

- [x] All tasks have an `<automated>` verify or a named Manual-Only row above — 17/17 verified 2026-09-08
- [x] Sampling continuity: no 3 consecutive tasks without an automated verify — every task carries one
- [ ] Wave 0 covers all MISSING references *(n/a — existing infrastructure)*
- [x] No watch-mode flags — none present in any plan
- [x] Feedback latency < 20s for the per-task loop — all non-suite verifies are single-file or `-k`-scoped
- [x] Every disposition row names an enforcing check or carries `accept` with a rationale — plan-checker verified 48 `mitigate` / 24 `accept` across 7 plans
      (CLAUDE.md § "Threat models: a mitigation must name what enforces it")
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** approved 2026-09-08 (plan-checker: VERIFICATION PASSED, 0 blockers)
