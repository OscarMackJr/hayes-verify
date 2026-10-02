---
phase: 32
slug: demo-1-acceptance-certification
status: draft
nyquist_compliant: true
wave_0_complete: false
created: 2026-10-02
---

# Phase 32 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: 32-RESEARCH.md
> § Validation Architecture. Test names below are the research's proposals; the planner finalises them.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (configured in `pyproject.toml` `[tool.pytest.ini_options]`) |
| **Config file** | `pyproject.toml` (`testpaths=["tests"]`, `addopts="--basetemp=.pytest-temp"`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <the one file the task touched>`, run in the background if it may take over ~1 min |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock`, always in the background, launched by the orchestrator only, never piped |
| **Estimated runtime** | quick: under 5 min per file; full: 1-8 h (1 h 45 min in Phase 31) |

Never bare `python` (T-1-28). Never two pytest processes at once. Never `--basetemp` on the command line.
Never judge pass or fail from a piped command's exit code.

---

## Sampling Rate

- **After every task commit:** the one new or edited test file, then `tests/test_demo1b_phase30_governance.py`,
  `tests/test_demo1b_consumption_record.py` and `tests/test_lint_line_length_regression.py`, one at a time.
- **After every plan wave:** add `tests/test_demo1a_profile_boundaries.py`, `tests/test_aa4_run_record_sink.py`,
  `tests/test_aa4_suite_credential_sweep.py`, `tests/test_demo1a_certification.py`, and every
  `tests/test_demo0_*.py` (backgrounded, sequential).
- **Phase gate:** the full suite once, backgrounded, against the pre-registered line. The only expected
  failures are the known nine: the three DEMO-1A certification tests carried under DI-31-SUITE-01, and the six
  older ones (DI-26-01/02 and DI-28-SUITE-01's four). Expected skipped: 1 on this tree (the package is
  present, so the new real-package tests run).
- **Max feedback latency:** 600 s for any foreground agent run. Anything longer runs in the background.

---

## Per-Task Verification Map

To be filled per task by the planner (each plan's tasks and `<verify>` fields). By requirement:

| Requirement | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|-------------|-----------------|-----------|-------------------|-------------|--------|
| ACCEPT-01 | The mechanism reproduces a synthetic run byte for byte, package and retained set, with the clock and HEAD injected (D32-03, D32-19) | integration | `... tests/test_demo1b_live_package_replay.py` | ❌ W0 | ⬜ pending |
| ACCEPT-01 | The real package replays under strict identity: `package.json`, 12 `.json`, 12 `.body`; 12 consumed once; netblock on | integration (skips only if the run directory is absent) | `... tests/test_demo1b_live_package_replay.py` | ❌ W0 | ⬜ pending |
| ACCEPT-01 | The skip is reachable only on absence; a present-but-wrong directory fails (D32-01) | unit | `... tests/test_demo1b_live_package_replay.py` | ❌ W0 | ⬜ pending |
| ACCEPT-01 | The replay writes outside the repository and `evidence/` and leaves nothing behind | unit | `... tests/test_demo1b_live_package_replay.py` | ❌ W0 | ⬜ pending |
| ACCEPT-01 | The replay record is digest-only, closed, pinned to the printed output, and names the injected inputs (D32-02, D32-19) | unit | `... tests/test_demo1b_live_package_replay.py` | added with the record | ⬜ pending |
| ACCEPT-02 | The packet validates against the closed schema; an undeclared key is refused at every level | unit | `... tests/test_demo1b_acceptance_packet.py` | ❌ W0 | ⬜ pending |
| ACCEPT-02 | The committed packet equals a rebuild from the sealed package (skips if absent); digest pin (D32-07) | integration | `... tests/test_demo1b_acceptance_packet.py` | ❌ W0 | ⬜ pending |
| ACCEPT-02 | Comparison rows: one per control per registered field, three states (D32-10, D32-18), no summary verdict; "not predicted" separate | unit | `... tests/test_demo1b_acceptance_packet.py` | ❌ W0 | ⬜ pending |
| ACCEPT-02 | The three run observations are re-derived from the package (3 + 4 + 5, five records, tree-listing absence) (D32-09) | unit | `... tests/test_demo1b_acceptance_packet.py` | ❌ W0 | ⬜ pending |
| ACCEPT-02 | No retained body bytes in the packet; planted control always runs (D32-05) | unit | `... tests/test_demo1b_acceptance_packet.py` | ❌ W0 | ⬜ pending |
| ACCEPT-02 | No score and no compliance claim: schema keys, all text with counted exceptions, numeric allowlist (D32-08) | unit | `... tests/test_demo1b_acceptance_packet.py` | ❌ W0 | ⬜ pending |
| ACCEPT-02 | The `.md` equals the one renderer's output and the test fires on an edit (D32-06) | unit | `... tests/test_demo1b_acceptance_packet.py` | ❌ W0 | ⬜ pending |
| ACCEPT-02 | Every required disclosure is present and cited (W1, W2-W5, four classes, pass criterion, one copy, injected inputs, workflow wording with `1e53ee1c3b`) | unit | `... tests/test_demo1b_acceptance_packet.py` | ❌ W0 | ⬜ pending |
| ACCEPT-03 | The gate record keeps its shape over unruled and ruled; never auto-approvable; no preference (D32-13, D32-14) | governance | `... tests/test_demo1b_acceptance_gate_record.py` | ❌ W0 | ⬜ pending |
| ACCEPT-03 | An accepted record without the verbatim ruling is refused by the closed schema (D32-15) | unit | `... tests/test_demo1b_acceptance_gate_record.py` | ❌ W0 | ⬜ pending |
| ACCEPT-03 | Acceptance is a function of the ACCEPTANCE item alone; a mutant reading the limbs is caught (D32-13) | unit | `... tests/test_demo1b_acceptance_gate_record.py` | ❌ W0 | ⬜ pending |
| ACCEPT-03 | The acceptance record binds to the ruling commit, packet, replay record, consumption record and package digest when present | integration | `... tests/test_demo1b_acceptance_gate_record.py` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo1b_live_package_replay.py`: mechanism, real-package replay, skip predicate, output location
- [ ] `tests/test_demo1b_acceptance_packet.py`: schema, builder, comparison, observations, sweeps, renderer, disclosures
- [ ] `tests/test_demo1b_acceptance_gate_record.py`: gate record shape, acceptance-record schema, derivation
- [ ] `tests/demo1b_acceptance_builder.py` (or the planner's name): the tests-resident pure builder and renderer
- [ ] `tests/demo1b_sealed_package.py`: the sealed path, the absence predicate, the pinned skip reason and the
      leak-scope and skip-site checkers (added by the plans, 32-01)
- [ ] An additive entry per new file in `tests/test_demo1b_phase30_governance.py::_SANCTIONED_TEST_HELPER_IMPORTS`,
      in the same commit as the file it admits (18 -> 20 -> 22 -> 23 across 32-01, 32-03, 32-06)
- [ ] Closed schemas, the pinned disclosure file, the packet, its `.md` and the replay record under `docs/demo1b/`
- [ ] Gate constants: items ACCOUNTED, TRACEABLE, ACCEPTANCE; options Meets / Does not meet / Not ruling now

**As planned (11 plans, 2026-10-02):** 95 new tests -- `tests/test_demo1b_live_package_replay.py` 25,
`tests/test_demo1b_acceptance_packet.py` 39, `tests/test_demo1b_acceptance_gate_record.py` 31. Phase-end
regression sampling (32-07 Task 3) expects 589 passed across the demo1b files (495 measured today by collection,
plus 94), 590 after 32-09. Pre-registered full-suite line for the close, derived and to be re-counted after
review fixes: `9 failed, 4964 passed, 1 skipped`, the known nine.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The acceptance ruling | ACCEPT-03 | CLAUDE.md § Human checkpoints: never auto-approved, never agent-authored | The orchestrator asks ACCOUNTED, TRACEABLE and ACCEPTANCE through its own AskUserQuestion, one call each, and commits the verbatim rulings alone |
| A "different" comparison row | ACCEPT-02 | D32-11: only the developer rules how a divergence is presented | The phase stops and shows the rows as measured; none is expected (orchestrator pre-registration, 32-CONTEXT.md § Specific Ideas) |
| A byte difference under the injected replay | ACCEPT-01 | D32-19: a developer-ruling stop | The phase stops before the replay record is committed |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 600 s (foreground)
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** plan-time compliant 2026-10-02 (plan-checker iteration 3, VERIFICATION PASSED, 0 blockers; its two
warnings W-1 and W-2 were then addressed by targeted edits to 32-10, 32-01 and 32-04 that the orchestrator diffed
and audited, with no further checker round). wave_0_complete stays false until the Wave 0 test files exist.
