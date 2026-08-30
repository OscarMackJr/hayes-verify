---
phase: 5
slug: fixture-test-suite-static-verification
status: active
nyquist_compliant: true
wave_0_complete: false
created: 2026-08-30
reconciled: 2026-08-30
---

# Phase 5 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `05-RESEARCH.md` § Validation Architecture (line 717) and `05-CONTEXT.md` D5-06/D5-07/D5-09/D5-10/D5-14.
>
> **Reconciled against the six finished plans on 2026-08-30**, after `gsd-plan-checker` returned
> `VERIFICATION PASSED` and verified Nyquist checks 8a–8d directly against plan content: every task
> (including the D5-13 checkpoint) carries an `<automated>` verify, no watch-mode or E2E flags, full
> suite ~13s, no unreconciled Wave-0 placeholders. `wave_0_complete` stays `false` because the Wave 0
> files below do not exist yet — execution creates them.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest — project's existing pin, **not** re-pinned by this phase (D5-06) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`. **Byte-unchanged under D-01/D3-28; TEST-04 requires it stay unmodified.** |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_*.py` (480 AA4 tests, ~11s measured 2026-08-30) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` (554 total, ~13s measured 2026-08-30) |
| **Offline-proof command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.<netblock-plugin-module>` (554, ~11–12s under the research prototype) |
| **Lint command** | `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py tests/test_aa4_*.py tests/aa4_*.py tests/fixtures/aa4_*/**/*.py` — **scoped glob only; never repo-wide, never `--fix` (T-1-11)** |

> **Correction to the three-pattern glob (found at plan time, verified by the plan-checker).** D5-07's
> glob as written in `05-CONTEXT.md` and `05-RESEARCH.md:727` — and as this file originally recorded it —
> reaches neither `tests/aa4_suite_netblock.py` nor `tests/aa4_suite_coverage_analyser.py`, because
> both lack the `test_` prefix. D5-16 requires the module carrying the offline guarantee be linted, so
> plan 05-04 adds a **fourth** pattern, `tests/aa4_*.py`. Verified safe: no file under `tests/` carries
> the `aa4_` prefix without `test_` today, and every Wave 2D test file is `test_*.py`, so the widening
> cannot reach a Wave 2D path (T-1-11 holds). Plan 05-04 Task 1 ships
> `test_the_lint_command_reaches_every_derived_aa4_file`, asserting the four patterns cover the whole
> tree-derived AA4 surface, with a non-vacuity control.
>
> Note also (measured, so nobody "fixes" it): `tests/fixtures/aa4_*/**/*.py` does not expand under Git
> Bash, but ruff expands it itself. Both forms reach the same 36 files.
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

*Reconciled against the six committed plans. Every row's per-task threat reference lives in that plan's own `<threat_model>` STRIDE register — 79 rows across 6 plans, each naming an executable check or carrying `accept` with a rationale (spot-verified against source by the plan-checker under CLAUDE.md's mitigation-enforcement rule).*

| Plan | Wave | Requirement | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|------|------|-------------|-----------------|-----------|-------------------|-------------|--------|
| 05-01 | 1 | TEST-01 | Full suite passes with every in-process socket channel replaced by a raising stub; the socket **class** is never rebound, only methods and module-level functions | integration (whole-suite) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` | ❌ W0 | ⬜ pending |
| 05-01 | 1 | TEST-01 | The block itself raises on a real connection attempt (non-vacuity, **mandatory**, always-running); and the subprocess channel is bounded by the import-confinement gate, **not** by the socket block — each mechanism's limit asserted, not narrated | unit + AST gate | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_offline.py` | ❌ W0 | ⬜ pending |
| 05-02 | 1 | TEST-02 | The analyser scores the pre-written false green (`test_reason_vocabulary_is_internally_consistent`, names 16 codes, drives nothing) as **not covered**, and the `parametrize`-fed case at `tests/test_aa4_real_evidence.py:296-319` as **covered** | unit (analyser's own tests) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_analyser.py` | ❌ W0 | ⬜ pending |
| 05-02 | 1 | TEST-02 | The entry-point allowlist is validated **empirically** against the existing AA4 tests, not assumed; expected set derived from the modules at run time and asserted non-empty | unit | same file | ❌ W0 | ⬜ pending |
| 05-03 | 2 | TEST-02 | Every module-owned reason code is behaviour-coupled-covered per D5-03 | static analysis (AST gate) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_coverage.py` | ❌ W0 — **starts red by design (D5-14)** | ⬜ pending |
| 05-03 | 2 | TEST-02 | The observed red set is closed by dedicated governed-stop tests **in this same plan**; plan ends all-green, no `xfail` | unit (new Phase-5-owned file) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_governed_stops.py` | ❌ W0 | ⬜ pending |
| 05-04 | 3 | TEST-04 | The lint command is run and **observed failing** on the real SIM103 in shipped code, output recorded verbatim, before the suppression is added | command | `./.venv/Scripts/python.exe -m ruff check <4-pattern glob>` — exits non-zero, then exits 0 | ✓ command exists | ⬜ pending |
| 05-04 | 3 | TEST-04 | The four lint patterns reach every tree-derived AA4 file, asserted non-empty with the observed count recorded; exactly one `# noqa` exists | structural gate | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_lint.py` | ❌ W0 | ⬜ pending |
| 05-04 | 3 | TEST-04 | The observed ruff version is recorded (D5-06 documentary pin); pytest config and all pinned prior-phase files byte-unchanged; no `conftest.py`, no `tests/__init__.py` | command + structural | `./.venv/Scripts/python.exe -m ruff --version` recorded; `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py <D5-04 extension>` exits 0 | ✓ | ⬜ pending |
| 05-05 | 4 | TEST-03 | Repository-wide shape-tightened sweep over every tracked-plus-untracked path, read-only; prose discussing a token prefix stops matching **by construction**, not by exclusion | unit + fixture | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_credential_sweep.py` | ❌ W0 | ⬜ pending |
| 05-05 | 4 | TEST-03 | The exclusion set is **re-derived at execution time** and pinned by equality; every excluded file asserted to contain only the synthetic control; a real-shaped key at a temp path **is** reported as an offender (**mandatory** control) | unit | same file | ❌ W0 | ⬜ pending |
| 05-05 | 4 | TEST-02 | D5-13's checkpoint record is in one of exactly two permissible states, with all non-vacuity controls and the guard against passing over an empty set | structural (Phase-5-scoped **copy** of Phase 4's gate) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_checkpoint_record.py` | ❌ W0 | ⬜ pending |
| 05-06 | 5 | (all four) | The committed structural map matches a freshly regenerated one, byte-for-byte (D5-15 / D4-03 shape); volatile counts stay in the SUMMARYs | golden comparison | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py` | ❌ W0 | ⬜ pending |
| 05-06 | 5 | (all four) | Every `mitigate` row across all six plans names a check that actually exists **and actually collects** — audited by an explicit pytest selection, not narrated around | structural audit | same file | ❌ W0 | ⬜ pending |
| 05-06 | 5 | TEST-02 | **D5-13's blocking human ruling.** See Manual-Only Verifications below. | manual | *(none — no automated command can satisfy this)* | n/a | ⬜ **NOT PERFORMED** |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

*All twelve new paths were checked against the full **11 name markers + 2 fixture-directory prefixes** (D5-16) by both the pattern mapper and the plan-checker, independently, by direct read of the three prior gate files. Zero collisions. A collision here breaks a **prior phase's** gate and surfaces mid-execution as "Phase 4 broke" — re-run all three prior surface gates before committing any new file anyway.*

---

## Wave 0 Requirements

*Twelve paths, all created during execution. Plan that creates each is named.*

- [ ] `tests/aa4_suite_netblock.py` (05-01) — the `-p`-loaded socket-block plugin (D5-08/09/10). Patch the **methods** `socket.socket.connect` / `connect_ex` and the module-level `socket.create_connection` / `socket.getaddrinfo`; **never replace the `socket.socket` class**.
- [ ] `tests/test_aa4_suite_offline.py` (05-01) — the mandatory always-running non-vacuity test, the no-class-rebinding AST gate, the suite-wide import-confinement gate, and the two-limits record
- [ ] `tests/aa4_suite_coverage_analyser.py` (05-02) — the behaviour-coupled analyser. **Must match three AST node forms** — `Constant`, `Attribute`, and `Name` — not `Constant` alone; see the correction note below.
- [ ] `tests/test_aa4_suite_analyser.py` (05-02) — the analyser's own tests against both real in-tree cases plus synthetic controls
- [ ] `tests/test_aa4_suite_coverage.py` (05-03) — the suite-wide coverage gate. **Expected to start red** (D5-14); the red set is unmeasured, must be measured by the analyser itself, and recorded verbatim in the SUMMARY.
- [ ] `tests/test_aa4_suite_governed_stops.py` (05-03) — the dedicated tests closing the observed red set, in the same plan
- [ ] `tests/test_aa4_suite_lint.py` (05-04) — the derived-lint-surface gate, single-suppression gate, and pytest-config-unmodified gate
- [ ] `src/hayes_verify/aa4_real_evidence.py` (05-04) — **the one permitted `src/` edit**: a scoped `# noqa: SIM103` with its rationale
- [ ] `tests/test_aa4_suite_credential_sweep.py` (05-05) — repository-wide shape-tightened sweep, exclusion set **re-derived at execution time** and pinned by equality, mandatory real-shaped-key control
- [ ] `tests/test_aa4_suite_checkpoint_record.py` (05-05) — Phase-5-scoped **copy** of `tests/test_aa4_run_orchestration_checkpoint_record.py`. **Copy, do not widen**; carry over the four-state classifier and the non-vacuity guard.
- [ ] `tests/aa4_suite_structural_map.py` + `tests/test_aa4_suite_structural_map.py` + `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` (05-06) — the generator, the golden byte-comparison gate, and the committed artifact Phase 6's GATE-01/02 cite (D5-15)
- [ ] Framework install: **none** — zero new dependencies (D-01)

> **Correction carried from plan time.** `05-RESEARCH.md:351` and `05-PATTERNS.md:149` both state that
> `EVIDENCE_CLOCK_MALFORMED` appears as an `ast.Constant` in its `parametrize` decorator. It does not:
> `tests/test_aa4_real_evidence.py:301` is `module.EVIDENCE_CLOCK_MALFORMED`, an `ast.Attribute`, and
> `tests/test_aa4_live_runtime.py:281` uses an `ast.Name`. Confirmed independently by the planner and
> the plan-checker by direct read. An analyser matching only `Constant` would report nearly all 75
> codes uncovered — a spectacular false red. Plan 05-02 carries a `<correction_to_research>` block
> requiring all three node forms.

> **The exclusion count is re-derived, not fixed at three.** D5-12 names three exclusions and
> instructs "re-derive this list at plan time, do not copy it." At plan time it is **five** —
> `05-PATTERNS.md` and `05-RESEARCH.md` have since landed on disk quoting the synthetic control. D5-12's
> *mechanism* holds unchanged at any N (pin by equality so a further exclusion needs a deliberate edit;
> assert each excluded file carries only the control; ship the real-key control), so plan 05-05 keeps
> the mechanism and makes the count an execution-time re-derivation. **Consequence:** Phase 5's own
> SUMMARYs must *describe* the synthetic control, never reproduce it, or they become offenders and turn
> the gate red in the plan that wrote them. Plans 05-05 and 05-06 both say so explicitly.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Does the union of the four modules' reason vocabularies cover every governed-stop condition the Phases 1–4 success criteria name? (launcher permission/scope refusal and DPAPI `0x8009000B`; runtime revision mismatch / non-GET / reviewer collision; evidence authorization absent and expired; orchestration expired-reuse and the gate-stop trail) | TEST-02 | **D5-13, `checkpoint:human-verify gate="blocking"`.** The derived gate proves every code the modules *named* is behaviour-coupled-asserted; it structurally cannot see a governed-stop condition no module ever gave a code to. That residual is a human judgement. | An agent may prepare a recommendation **and may not rule**. Per `CLAUDE.md`: never satisfied by agent-authored text, never auto-approvable regardless of `workflow.auto_advance`, and a partial ruling closes only the part ruled on. The SUMMARY admits **exactly two** contents: the developer's response under `DEVELOPER RESPONSE (VERBATIM):`, or the literal line `RULING NOT PERFORMED` with a reason. **Status at plan time: NOT PERFORMED.** |

*Completion semantics (D3-29/D4-15, unchanged): if the ruling is never given, Phase 5 still **completes** with the `RULING NOT PERFORMED` record, and `05-VERIFICATION.md` reports criterion 2 as having a genuine automated half and an absent human half, in the `01-VERIFICATION.md:33,80` phrasing. Phase 6 is not blocked. Distinct from Phase 4's D4-15 scope ruling — do not merge them, and a ruling on one does not touch the other.*

---

## Validation Sign-Off

*Checked 2026-08-30 against the six committed plans, following `gsd-plan-checker`'s `VERIFICATION PASSED`.*

- [x] All tasks have `<automated>` verify or Wave 0 dependencies — all 16 tasks across 6 plans
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references — no unreconciled placeholders
- [x] No watch-mode flags
- [x] Feedback latency < 30s — full suite ~13s measured
- [x] Every gate ships with a control proving it can go red — intrinsic for the coverage gate (it fails red on arrival against a real gap) and for the lint gate (a real SIM103 in shipped code); explicit and mandatory for the socket block and the credential sweep
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** approved 2026-08-30 (plan-checker verification; **not** a human ruling, and not to be
cited as one — the only human ruling this phase asks for is D5-13's, which has **NOT** been performed)
