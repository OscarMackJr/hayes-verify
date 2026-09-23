---
phase: 26
slug: assessment-package-orchestration-entry-point
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-09-23
---

# Phase 26 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `26-RESEARCH.md` § Validation Architecture.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (already configured) |
| **Config file** | `pyproject.toml` — **FROZEN**, out of scope this phase, and hook-denied for writes |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py tests/test_demo1a_run_entrypoint.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` |
| **Estimated runtime** | quick ~30-60s · DEMO-1A glob ~27-44 min · DEMO-0 regression ~41-52 min · full suite 8.5-50 min (measured range on this tree) |

**Execution rules that override the template's defaults, each from a measured incident:**
- **Background every run over ~1 minute.** The executor watchdog kills an agent after ~600s of
  silence; Phase 25 lost work this way. Never run a long suite in the foreground.
- **Never judge pass/fail from a piped command's exit code** — it is the last pipeline stage's, not
  pytest's. A `2 failed` run has reported exit 0 through `| tail`. Redirect to a file and read
  pytest's own summary line.
- **One pytest at a time.** A PreToolUse hook denies a second concurrent `-m pytest` and fails
  closed on a process-query timeout.
- **Never pass `--basetemp`** — hook-denied; an in-repo basetemp breaks the credential sweep.

---

## Sampling Rate

- **After every task commit:** quick run command, backgrounded.
- **After every plan wave:** full suite, backgrounded.
- **Before phase verification:** full suite green, **or** failing only with the known pre-existing
  residuals inherited from Phase 25 — DI-25-01 (×2), DI-25-02 (×1), DI-25-03 (×1). Those four are
  not Phase 26's and must not be "fixed" here; DI-25-03 was ruled to stand by the developer
  2026-09-22.
- **Max feedback latency:** ~60s for the quick command.

---

## Per-Task Verification Map

Task IDs are provisional until the planner assigns them; the Req/behaviour/command columns are the
binding part.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 26-01-xx | 01 | 1 | PACKAGE-01 | T-26-xx | Writer refuses a path-traversal target rather than writing outside the confined root | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py -k traversal` | ❌ W0 | ⬜ pending |
| 26-01-xx | 01 | 1 | PACKAGE-01 | T-26-xx | Writer refuses a **case-variant junction** escape (the GC-WR-01 pattern for this new writer) | unit | `… tests/test_demo1a_assessment_package_writer.py -k junction` | ❌ W0 | ⬜ pending |
| 26-01-xx | 01 | 1 | PACKAGE-01 | T-26-xx | Writer refuses a **symlink cycle** — **mechanism NOT YET CHOSEN, see the blocking gap below** | unit | `… tests/test_demo1a_assessment_package_writer.py -k cycle` | ❌ W0 | ⬜ pending |
| 26-01-xx | 01 | 1 | PACKAGE-01 | T-26-xx | Seal is atomic: a failed write leaves no partial package under the root | unit | `… tests/test_demo1a_assessment_package_writer.py -k atomic` | ❌ W0 | ⬜ pending |
| 26-02-xx | 02 | 2 | PACKAGE-02 | T-26-xx | Golden packages live under the tracked fixtures path and the credential sweep reaches them | integration | `… tests/test_demo1a_golden_package_sweep_coverage.py` | ⚠️ exists, `EXPECTED_GOLDEN_FILES` pinned to 1, needs widening to 4 | ⬜ pending |
| 26-02-xx | 02 | 2 | PACKAGE-02 | T-26-xx | Run output lands under the **gitignored** `evidence/demo1a_runs/` root and is off the sweep surface | integration | `… tests/test_demo1a_golden_package_sweep_coverage.py -k ignored_run_root` | ✅ exists | ⬜ pending |
| 26-03-xx | 03 | 3 | PACKAGE-03 | T-26-xx | Two runs over unchanged fixtures are byte-identical except the three allowlisted pointers | integration | `… tests/test_demo1a_run_entrypoint.py -k determinism` | ❌ W0 | ⬜ pending |
| 26-03-xx | 03 | 3 | PACKAGE-03 | T-26-xx | **Non-vacuity:** at least one allowlisted pointer actually differs between two runs | integration | `… tests/test_demo1a_run_entrypoint.py -k non_vacuous` | ❌ W0 | ⬜ pending |
| 26-03-xx | 03 | 3 | PACKAGE-03 | T-26-xx | Unsorted-order **RED leg** — the determinism check fires against a deliberately unsorted emission | integration | `… tests/test_demo1a_run_entrypoint.py -k unsorted` | ❌ W0 | ⬜ pending |
| 26-03-xx | 03 | 3 | ENTRY-01 | T-26-xx | `src/hayes_verify/cli.py` and `src/hayes_verify/orchestration.py` are byte-unchanged against a pinned revision | governance | `… tests/test_demo1a_run_entrypoint.py -k byte_unchanged` | ❌ W0 | ⬜ pending |
| 26-03-xx | 03 | 3 | ENTRY-01 | T-26-xx | Entry point emits schema-valid machine-readable JSON to stdout and to the run root | integration | `… tests/test_demo1a_run_entrypoint.py -k json_output` | ❌ W0 | ⬜ pending |
| 26-03-xx | 03 | 3 | ENTRY-02 | T-26-xx | Replay **re-executes** from the manifest and reproduces results under PACKAGE-03's rule | integration | `… tests/test_demo1a_run_entrypoint.py -k replay` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## BLOCKING validation gap — PACKAGE-01's cycle refusal has no mechanism

**This must be closed by the planner before the phase can claim Nyquist compliance.**

`26-RESEARCH.md`'s original prescription — `Path.resolve(strict=True)` plus `except RuntimeError` —
was **refuted by measurement** (see the MEASUREMENT CORRECTION at the top of that document). On this
build a true 40-hop symlink cycle resolves cleanly under both `strict=False` and `strict=True`;
`RuntimeError` is never raised. The only exception observed is `FileNotFoundError`, which fires for
any absent leaf and says nothing about cycles.

So the row above marked "mechanism NOT YET CHOSEN" currently names **no enforcing check**. Under
CLAUDE.md's threat-model rule it must not be written as a `mitigate` row until one exists.

The plan must:
1. **Choose** a mechanism — a bounded hop limit, `is_symlink()` plus a visited set of resolved real
   paths, or `st_dev`/`st_ino` identity tracking (the last is unverified on Windows for the relevant
   path kinds and must be measured before being relied on).
2. **Name the test** that enforces it.
3. **Prove rejection fires** with a negative control, per this project's own standard — a pin with
   no negative control is not a control (`_require_cardinality` and `_require_binding_cardinality`
   both carry one).
4. **Decide the privilege question explicitly.** Creating a true symlink needed no elevation on the
   development account, but that must not be assumed for CI. A symlink-cycle test that silently
   skips where symlinks cannot be created is itself a vacuous control. Either require the
   capability and fail loudly without it, or test the junction leg (which needs no elevation) and
   state plainly that the symlink leg is unproven.

---

## Wave 0 Requirements

- [ ] `tests/test_demo1a_assessment_package_writer.py` — new; PACKAGE-01
- [ ] `tests/test_demo1a_run_entrypoint.py` — new; PACKAGE-03, ENTRY-01, ENTRY-02
- [ ] `tests/test_demo1a_phase26_governance.py` — new; per-phase governance convention
- [ ] Widen `EXPECTED_GOLDEN_FILES` in `tests/test_demo1a_golden_package_sweep_coverage.py` from 1 to 4
      (the existing Phase 21 sweep fixture plus this phase's three goldens under D26-01)
- [ ] Widen `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` in
      `src/hayes_verify/demo1a_profile_ancestry.py` — currently **18**, one widening per plan that
      adds tracked files, each with the RED at the old count observed and recorded first
- [ ] Add `.gitattributes` `-text` pins for the new golden `package.json` files. `core.autocrlf` is
      `false` here and `.gitattributes` already records three prior incidents (WR-02, N1, N2) of
      byte assertions passing or failing spuriously on line endings; Phase 21's D4 record
      explicitly anticipated Phase 26 needing this.
- [ ] Extend `_FORBIDDEN_PROVIDER_MODULES` (`tests/test_demo1a_control_collectors.py`) and
      `_FORBIDDEN_MODULES` (`tests/test_demo1a_control_evaluators.py`) to name the two new modules.
      These are hand-enumerated tuples that cannot know about modules not yet written, and the
      top-level-package check alone cannot discriminate submodules — so without this, a collector or
      evaluator importing the new filesystem-capable writer would **not** be caught.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| None identified | — | — | — |

*All phase behaviors have automated verification, subject to the blocking gap above being closed.*

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] **PACKAGE-01's cycle mechanism chosen, named, and proven to fire by a negative control**
- [ ] The symlink-privilege question decided explicitly, not left to silent skip
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s for the quick command
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
