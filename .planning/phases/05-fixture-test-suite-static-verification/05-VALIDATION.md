---
phase: 5
slug: fixture-test-suite-static-verification
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-08-30
---

# Phase 5 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `05-RESEARCH.md` § Validation Architecture (line 717) and `05-CONTEXT.md` D5-06/D5-07/D5-09/D5-10/D5-14.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest — project's existing pin, **not** re-pinned by this phase (D5-06) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`. **Byte-unchanged under D-01/D3-28; TEST-04 requires it stay unmodified.** |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_*.py` (480 AA4 tests, ~11s measured 2026-08-30) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` (554 total, ~13s measured 2026-08-30) |
| **Offline-proof command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.<netblock-plugin-module>` (554, ~11–12s under the research prototype) |
| **Lint command** | `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py tests/test_aa4_*.py tests/fixtures/aa4_*/**/*.py` — **scoped glob only; never repo-wide, never `--fix` (T-1-11)** |
| **Interpreter** | `./.venv/Scripts/python.exe` — **never bare `python` (T-1-28)** |
| **Estimated runtime** | ~13s full suite; ~11s AA4-only; well under 30s per task per D5-10 |

---

## Sampling Rate

- **After every task commit:** the scoped command for that task's own gate (analyser unit tests, socket-block non-vacuity test, sweep control test). Target well under 30 seconds.
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q` — must show the full baseline count or higher, **never fewer** (D3-30 carried forward: 554 is a floor, re-measure at plan time; no regression is ever absorbed or explained away).
- **Before `/gsd:verify-work`:** offline-proof command + scoped `ruff check` (exit 0) + golden byte-comparison, all green.
- **Max feedback latency:** 30 seconds per task; ~13 seconds for the full suite.

### D5-14 exception — the deliberately-red gate

One gate per relevant plan is **designed to start red**. Task 1 builds it and records the exact red set **verbatim** in the SUMMARY; later tasks in that **same plan** close the gap; the plan's final `verify` is all-green. This does not conflict with the D3-30 floor: the floor governs *pre-existing* tests, and the observed red set of a newly-added gate is the phase's non-vacuity proof, not a regression. **No plan may end red.**

---

## Per-Task Verification Map

*Task rows are filled in once plans exist. The requirement-level map below is the contract each task row must trace back to.*

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | TEST-01 | T-5-xx | Full suite passes with every network channel blocked in-process; no unmocked network call attempted | integration (whole-suite) | `./.venv/Scripts/python.exe -m pytest -q -p tests.<netblock-plugin>` asserts full baseline passed | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TEST-01 | T-5-xx | The block itself raises on a real connection attempt (non-vacuity, **mandatory**, always-running) | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_offline.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TEST-02 | T-5-xx | Every module-owned reason code is behaviour-coupled-covered per D5-03, or recorded as an observed gap closed in the same plan | static analysis (custom AST gate) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_coverage.py` | ❌ W0 (**starts red** — D5-14) | ⬜ pending |
| TBD | TBD | TBD | TEST-02 | T-5-xx | The analyser itself is correct: the tautology test scores **not covered**, the `parametrize`-fed case scores **covered** | unit (analyser's own tests) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_coverage.py -k analyser` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TEST-03 | T-5-xx | Repository-wide sweep: zero non-excluded matches; excluded set asserted to be **exactly three**; each exclusion contains the known synthetic control **and nothing else matching** | unit + fixture | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_credential_sweep.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TEST-03 | T-5-xx | A real-shaped key written to a temp path **is** reported as an offender (non-vacuity, **mandatory**) | unit | same file, dedicated control test | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TEST-04 | T-5-xx | `ruff check` over the derived AA4 glob exits 0 after D5-05's scoped `# noqa: SIM103` | command | `./.venv/Scripts/python.exe -m ruff check <D5-07 glob>` exits 0 | ✓ command exists | ⬜ pending |
| TBD | TBD | TBD | TEST-04 | T-5-xx | The observed ruff version is recorded, making the claim determinate (D5-06, documentary pin) | command | `./.venv/Scripts/python.exe -m ruff --version`, recorded in SUMMARY | ✓ | ⬜ pending |
| TBD | TBD | TBD | TEST-04 | T-5-xx | pytest configuration and all pinned prior-phase files are byte-unchanged | structural | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py <D5-04 extension>` exits 0 | ✓ | ⬜ pending |
| TBD | TBD | TBD | (all) | T-5-xx | The committed structural map matches a freshly regenerated one, byte-for-byte (D5-15 / D4-03 shape) | golden comparison | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TEST-02 | T-5-xx | D5-13's checkpoint record is in one of exactly two permissible states, with a non-vacuity guard against an empty set | structural (Phase-5-scoped copy of Phase 4's gate) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_checkpoint_record.py` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

*File names above are the research's proposals and are subject to **D5-16's hard constraint**: no Phase 5 file may carry any prior-phase name marker, and Phase 4's gate also derives membership by fixture-directory prefix. Re-measure all three prior surface gates before committing any new filename.*

---

## Wave 0 Requirements

- [ ] `tests/aa4_suite_netblock.py` — the `-p`-loaded socket-block plugin (D5-08/09/10). Patch the **methods** `socket.socket.connect` / `connect_ex` and the module-level `socket.create_connection` / `socket.getaddrinfo`; **never replace the `socket.socket` class**.
- [ ] `tests/test_aa4_suite_offline.py` — the mandatory always-running non-vacuity test proving the block fires
- [ ] The behaviour-coupled coverage analyser + `tests/test_aa4_suite_coverage.py` — **expected to start red** (D5-14); the red set is unmeasured and must be measured by the analyser itself and recorded verbatim
- [ ] `tests/test_aa4_suite_credential_sweep.py` — repository-wide shape-tightened sweep, exactly-three-exclusions assertion, mandatory real-shaped-key control
- [ ] `tests/test_aa4_suite_structural_map.py` + the committed golden artifact (D5-15)
- [ ] `tests/test_aa4_suite_checkpoint_record.py` — Phase-5-scoped **copy** of `tests/test_aa4_run_orchestration_checkpoint_record.py`. **Copy, do not widen**; carry over the non-vacuity guard.
- [ ] Framework install: **none** — zero new dependencies (D-01)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Does the union of the four modules' reason vocabularies cover every governed-stop condition the Phases 1–4 success criteria name? (launcher permission/scope refusal and DPAPI `0x8009000B`; runtime revision mismatch / non-GET / reviewer collision; evidence authorization absent and expired; orchestration expired-reuse and the gate-stop trail) | TEST-02 | **D5-13, `checkpoint:human-verify gate="blocking"`.** The derived gate proves every code the modules *named* is behaviour-coupled-asserted; it structurally cannot see a governed-stop condition no module ever gave a code to. That residual is a human judgement. | An agent may prepare a recommendation **and may not rule**. Per `CLAUDE.md`: never satisfied by agent-authored text, never auto-approvable regardless of `workflow.auto_advance`, and a partial ruling closes only the part ruled on. The SUMMARY admits **exactly two** contents: the developer's response under `DEVELOPER RESPONSE (VERBATIM):`, or the literal line `RULING NOT PERFORMED` with a reason. **Status at plan time: NOT PERFORMED.** |

*Completion semantics (D3-29/D4-15, unchanged): if the ruling is never given, Phase 5 still **completes** with the `RULING NOT PERFORMED` record, and `05-VERIFICATION.md` reports criterion 2 as having a genuine automated half and an absent human half, in the `01-VERIFICATION.md:33,80` phrasing. Phase 6 is not blocked. Distinct from Phase 4's D4-15 scope ruling — do not merge them, and a ruling on one does not touch the other.*

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 30s
- [ ] Every gate ships with a control proving it can go red (intrinsic for the coverage gate, explicit and mandatory for the socket block and the credential sweep)
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
