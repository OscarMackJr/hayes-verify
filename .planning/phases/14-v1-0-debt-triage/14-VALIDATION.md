---
phase: 14
slug: v1-0-debt-triage
status: draft
nyquist_compliant: false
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

Populated by the planner. DEBT-01 is a re-derivation and disposition-record wave; DEBT-02 carries
the engineering. Rows below are the contract each plan's tasks must satisfy.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| *pending* | — | — | DEBT-01 / DEBT-02 | — | — | — | — | — | ⬜ pending |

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

- [ ] All tasks have an `<automated>` verify or a named Manual-Only row above
- [ ] Sampling continuity: no 3 consecutive tasks without an automated verify
- [ ] Wave 0 covers all MISSING references *(n/a — existing infrastructure)*
- [ ] No watch-mode flags
- [ ] Feedback latency < 20s for the per-task loop
- [ ] Every disposition row names an enforcing check or carries `accept` with a rationale
      (CLAUDE.md § "Threat models: a mitigation must name what enforces it")
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
