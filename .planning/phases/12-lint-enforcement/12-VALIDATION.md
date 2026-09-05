---
phase: 12
slug: lint-enforcement
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-09-05
---

# Phase 12 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
>
> Derived from `12-RESEARCH.md` § Validation Architecture (measured 2026-09-05, ruff 0.16.3,
> pytest 8.4.2). Every command below is written with the T-1-28 interpreter binding —
> `./.venv/Scripts/python.exe`, never bare `python`. A bare `python` here would analyse the
> sibling worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src`, which was measured.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (`pytest>=8,<9`, `[project.optional-dependencies].dev`) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py -q` (substitute the task's own test file) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Estimated runtime** | Quick: seconds. **Full: 8.5–30 minutes** — measured 3.5× apart in this same tree on the same day. Budget pessimistically. |

**Basetemp hazard.** `--basetemp=.pytest-temp` is fixed, not per-run. Two concurrent pytest
processes in this tree delete each other's live `tmp_path`. Before blaming a fixture failure,
check for a second pytest process.

---

## Sampling Rate

- **After every task commit:** `./.venv/Scripts/python.exe -m pytest <the file(s) this task touched> -q`
- **After every reflow group:** full suite. D12-09 locks this at **five full runs** — one per each of
  the four D12-07 groups, plus one final. Four group boundaries means a breakage is attributable to
  the group that caused it.
- **Before `/gsd:verify-work`:** full suite green, **plus** the human-run documented ruff command
  reporting `All checks passed!` against the tracked-files-only surface.
- **Max feedback latency:** seconds per task; up to 30 minutes per group boundary.

---

## Per-Task Verification Map

*Populated by the planner — one row per task, once `12-*-PLAN.md` files exist. The requirement →
behavior → command mapping below is the contract those rows must satisfy.*

| Req ID | Behavior | Test Type | Automated Command | File Exists |
|--------|----------|-----------|-------------------|-------------|
| LINT-01 | `pyproject.toml` selects E501 via `extend-select`, additive to ruff's default `E4`/`E7`/`E9`/`F` set | unit — static config read via `tomllib` | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py -k test_ruff_configuration -q` | ❌ Wave 0 — new pin (D12-01/02/03/04) beside `:257` |
| LINT-01 | The pin cannot pass vacuously | unit — synthetic non-vacuity control (D12-03) | same file; feeds a synthetic config dict and asserts the predicate flags it, per the template at `tests/test_aa4_suite_lint.py:274-277` | ❌ Wave 0 |
| LINT-01 | The 0→N transition is real, not merely asserted | **manual, human-run command** | `git ls-files -- 'src/*.py' 'tests/*.py' \| xargs ./.venv/Scripts/python.exe -m ruff check --select E501` — captured verbatim **before** the config change (expect 0) and **after** (expect 234) | N/A — documented-command evidence in `12-LINT-MEASUREMENT.md` |
| LINT-02 | Every real E501 violation in the 234-line / 53-file scope is corrected, less D12-20's three | unit (in-suite regression guard) + manual command | Automated: the new pure-Python line-length gate (D12-15/16) in a **non-`aa4_`-prefixed** file per D12-19. Manual: the same ruff command, re-run after fixes | ❌ Wave 0 — new file |
| LINT-02 | The gate cannot pass vacuously | unit — synthetic offender proving the 100-column assertion fires | in the new gate file (D12-15, mandatory per D10-04/D11-02) | ❌ Wave 0 |
| LINT-02 | No repo-wide `--fix`, no formatter, no Wave 2D path touched (T-1-11) | code inspection + written record | `git status --porcelain` before/after — the delta must show only in-scope tracked files edited, with the Wave 2D untracked baseline unchanged | N/A — written record in `12-LINT-MEASUREMENT.md` (D12-06) |
| LINT-02 | No new `# noqa: E501` anywhere (D12-08) | unit — **already shipped** | `test_the_only_ruff_suppression_is_the_documented_one` (D5-05, T-5-35/36/122) — stays green; it is the enforcing check, not new work | ✅ exists |
| LINT-03 | The ungated 52-file tracked set is gated; `_derive_aa4_lint_surface()` is **not** widened (still 47) | unit — new sibling gate (D12-14/15/16) | `./.venv/Scripts/python.exe -m pytest <new gate file> -q` | ❌ Wave 0 |
| LINT-03 | The new gate's surface is derived from `git ls-files`, never a filesystem walk (D12-16) | structural — `git ls-files` cannot return an untracked path | property of the gate's construction; assert the derivation shells to `git ls-files` | ❌ Wave 0 |
| LINT-03 | W6 is re-measured against the live tree, not quoted from the v1.0 audit | written record | none — human-authored analysis in `12-LINT-MEASUREMENT.md` citing `12-RESEARCH.md`'s real-ruff figures (D12-17) | N/A |

---

## Wave 0 Requirements

- [ ] **E501 config pin + synthetic control** in `tests/test_aa4_suite_lint.py`, beside
      `test_ruff_configuration_carries_no_repository_wide_suppression_key` (`:257`). Uses `tomllib`
      only — imports no `subprocess`, so it is unaffected by the D12-19 naming decision.
- [ ] **New line-length regression gate file**, name NOT beginning `aa4_` / `test_aa4_` (D12-19), with
      its `git ls-files` surface derivation and its mandatory synthetic non-vacuity control.
- [ ] **`12-LINT-MEASUREMENT.md`** — the written record (D12-06 / D12-12 / D12-17 / D12-20). Not a
      test file, but a Wave 0 deliverable in the sense that later plans and the phase SUMMARY cite it.
- [ ] No framework install needed — pytest 8.4.2 already present.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| `ruff` actually reports E501 violations where it previously reported none | LINT-01 | **By design, not by omission.** D12-01 explicitly rejected an in-suite ruff subprocess: `tests/aa4_suite_structural_map.py:88-92` lists `ruff_version` in `VOLATILE_KEY_MARKERS` and excludes it from the frozen map precisely because ruff's output moves with its version. No automated gate can retroactively prove "was zero before" either. | Run `git ls-files -- 'src/*.py' 'tests/*.py' \| xargs ./.venv/Scripts/python.exe -m ruff check --select E501` once **before** the `pyproject.toml` change and once **after**. Record both verbatim — output and exit status — with the observed `ruff --version`, in `12-LINT-MEASUREMENT.md`. Commit the before-capture in a commit strictly earlier than the first reflow commit (T-12-6). |
| No repo-wide `--fix` or formatter ran; no Wave 2D path was touched | LINT-02 | Process discipline (CLAUDE.md § Protected Worktree, T-1-11), not a code-level control. No executable gate can prevent a future agent from running a forbidden command. | `git status --porcelain` before and after; confirm the modified-path delta contains only in-scope tracked files and the untracked Wave 2D baseline is unchanged. Record the confirmation in `12-LINT-MEASUREMENT.md`. |
| The three D12-20 lines are dispositioned, not silently skipped | LINT-02 | An `accept` disposition is a written judgement, not a testable predicate. | `12-LINT-MEASUREMENT.md` must name `tests/test_portfolio_envelope_boundary_agreement.py:343`, `:791`, `:1350`, give the measured rationale (bare `def <name>():` = 107/105/104 chars), and state that ROADMAP SC2 has exactly three named exceptions. |
| W6's re-derivation is honest | LINT-03 | Judgement about a governance record's accuracy. | `12-LINT-MEASUREMENT.md` must state the 52-file corrected count, that the audit's "six" understated the ungated set by 8.7×, and that W6's "no debt, only no gate" clause stopped being true the moment E501 was selected (25 real over-length lines across those six files). |

**Honest split — required by 12-CONTEXT.md § Specific Ideas.** The suite-side automation is the
D12-15/16 regression guard, which enforces the same 100-column invariant by an independent
pure-Python route. The *ruff command itself is never automated by this phase's design.* Any threat
register, docstring, or record describing this phase must say a human runs the documented command
and records its output — never imply a gate that exists in the suite. That is the exact failure
shape CLAUDE.md's threat-model rule was written for.

---

## Validation Sign-Off

- [ ] All tasks have an automated `verify` or a named Wave 0 dependency
- [ ] Sampling continuity: no 3 consecutive tasks without an automated verify
- [ ] Wave 0 covers all ❌ references above
- [ ] No watch-mode flags
- [ ] Every manual-only row above is named as manual in the plan that owns it — never described as a gate
- [ ] Full-suite budget honours D12-09's five runs at up to 30 min each
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
