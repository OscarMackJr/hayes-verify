---
phase: 5
slug: fixture-test-suite-static-verification
status: complete
nyquist_compliant: true
wave_0_complete: true
created: 2026-08-30
reconciled: 2026-08-30
audited: 2026-08-30
plans_covered: 17
---

# Phase 5 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `05-RESEARCH.md` § Validation Architecture (line 717) and `05-CONTEXT.md` D5-06/D5-07/D5-09/D5-10/D5-14.
>
> **Audited post-execution on 2026-08-30 against the live tree.** Every number below is a fresh
> measurement taken by running the command in the row, not a figure carried forward from a plan or a
> SUMMARY. The file previously described **6** plans with every row `⬜ pending` and every Wave-0 path
> `❌ W0`; the phase actually shipped **17** plans (an initial six-plan build plus three gap-closure
> rounds, 05-07..05-17) and every path now exists. `wave_0_complete` is now `true`.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 on Python 3.12.10 — project's existing pin, **not** re-pinned by this phase (D5-06) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`. **Byte-unchanged under D-01/D3-28; `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0, re-measured 2026-08-30.** |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_*.py` — **637 passed, ~28s** (measured 2026-08-30) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` — **711 passed, ~22.5s** (measured 2026-08-30) |
| **Offline-proof command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` — **711 passed, ~20.7s**. Identical count to the plain run: this equality *is* the D5-10 invariant, and it is re-measured here rather than quoted. |
| **Lint command** | `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py tests/test_aa4_*.py tests/aa4_*.py tests/fixtures/aa4_*/**/*.py` → `All checks passed!`, exit 0 — **scoped four-pattern glob only; never repo-wide, never `--fix` (T-1-11)** |
| **Ruff version** | **0.16.3** (D5-06 documentary pin, observed 2026-08-30) |
| **Derived lint surface** | **47 files**, re-derived by `tests/test_aa4_suite_lint.py` rather than enumerated |
| **Interpreter** | `./.venv/Scripts/python.exe` — **never bare `python` (T-1-28)** |
| **Feedback latency** | ~22.5s full suite; every individual Phase-5 gate file runs in **under 7 seconds**. Within D5-10's 30s budget. |

> **Plan-time correction, now carried out.** D5-07's glob as originally written in `05-CONTEXT.md` and
> `05-RESEARCH.md:727` reached neither `tests/aa4_suite_netblock.py` nor
> `tests/aa4_suite_coverage_analyser.py`, because neither carries the `test_` prefix. Plan 05-04 added
> the fourth pattern `tests/aa4_*.py`, and ships
> `test_the_lint_command_reaches_every_derived_aa4_file` asserting the four patterns cover the whole
> tree-derived AA4 surface with a non-vacuity control. Verified live: the derived surface is 47 files.
>
> Note also (measured, so nobody "fixes" it): `tests/fixtures/aa4_*/**/*.py` does not expand under Git
> Bash, but ruff expands it itself. Both forms reach the same files.

---

## Sampling Rate

- **After every task commit:** the scoped command for that task's own gate. Every Phase-5 gate file is
  under 7 seconds, well inside the 30-second target.
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q` — must show the full baseline
  count or higher, **never fewer**. The D3-30 floor was 554 at plan time; **the phase closed at 711**,
  so 711 is the floor any later phase inherits.
- **Before `/gsd:verify-work`:** offline-proof command + scoped `ruff check` (exit 0) + golden
  byte-comparison, all green. All three were run and green on 2026-08-30.
- **Max feedback latency:** 30 seconds per task; ~22.5 seconds for the full suite.

### D5-14 exception — the deliberately-red gate

One gate per relevant plan was **designed to start red**. Task 1 built it and recorded the exact red
set **verbatim** in the SUMMARY; later tasks in that **same plan** closed the gap; the plan's final
`verify` was all-green. This never conflicted with the D3-30 floor: the floor governs *pre-existing*
tests, and the observed red set of a newly-added gate is the phase's non-vacuity proof, not a
regression. **No plan ended red** — confirmed: the full suite is 711 passed, 0 failed, 0 skipped.

The largest instance: `tests/test_aa4_suite_coverage.py` (05-03) arrived red against a genuine
**19-code** gap, which `tests/test_aa4_suite_governed_stops.py` closed in the same plan.

---

## Per-Task Verification Map

*Reconciled against all **17** committed plans and re-run against the live tree on 2026-08-30. Every
row's per-task threat reference lives in that plan's own `<threat_model>` STRIDE register — each row
naming an executable check or carrying `accept` with a rationale, per CLAUDE.md's
mitigation-enforcement rule. `05-VERIFICATION.md` must-have 8 audited those registers across the
round-3 plans and found every named check present.*

### Round 1 — initial build (05-01 .. 05-06)

| Plan | Wave | Requirement | Secure Behavior | Test Type | Automated Command | Status |
|------|------|-------------|-----------------|-----------|-------------------|--------|
| 05-01 | 1 | TEST-01 | Full suite passes with every in-process socket channel replaced by a raising stub; the socket **class** is never rebound, only methods and module-level functions | integration (whole-suite) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` → 711 passed | ✅ green |
| 05-01 | 1 | TEST-01 | The block itself raises on a real connection attempt (non-vacuity, **mandatory**, always-running); the subprocess channel is bounded by the import-confinement gate, **not** by the socket block — each mechanism's limit asserted, not narrated | unit + AST gate | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_offline.py` → 28 passed | ✅ green |
| 05-02 | 1 | TEST-02 | The analyser scores the pre-written false green (`test_reason_vocabulary_is_internally_consistent`) as **not covered**, and the `parametrize`-fed case at `tests/test_aa4_real_evidence.py:296-319` as **covered** | unit (analyser's own tests) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_analyser.py` → 30 passed | ✅ green |
| 05-02 | 1 | TEST-02 | The entry-point allowlist is validated **empirically** against the existing AA4 tests, not assumed; expected set derived from the modules at run time and asserted non-empty | unit | same file | ✅ green |
| 05-03 | 2 | TEST-02 | Every module-owned reason code is behaviour-coupled-covered per D5-03 | static analysis (AST gate) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_coverage.py` → 5 passed | ✅ green (**started red by design against a 19-code gap, D5-14**) |
| 05-03 | 2 | TEST-02 | The observed red set is closed by dedicated governed-stop tests **in this same plan**; plan ends all-green, no `xfail` | unit (new Phase-5-owned file) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_governed_stops.py` → 44 passed | ✅ green |
| 05-04 | 3 | TEST-04 | The lint command is run and **observed failing** on the real SIM103 in shipped code, output recorded verbatim, before the suppression is added | command | `./.venv/Scripts/python.exe -m ruff check <4-pattern glob>` → `All checks passed!`, exit 0 | ✅ green |
| 05-04 | 3 | TEST-04 | The four lint patterns reach every tree-derived AA4 file, asserted non-empty with the observed count recorded; the suppression set is pinned by equality | structural gate | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_lint.py` → 9 passed | ✅ green |
| 05-04 | 3 | TEST-04 | The observed ruff version is recorded (D5-06); pytest config and all pinned prior-phase files byte-unchanged; no `conftest.py`, no `tests/__init__.py` | command + structural | `ruff --version` → 0.16.3; `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` → exit 0 | ✅ green |
| 05-05 | 4 | TEST-03 | Repository-wide shape-tightened sweep over every tracked-plus-untracked path, read-only; prose discussing a token prefix stops matching **by construction**, not by exclusion | unit + fixture | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_credential_sweep.py` → 29 passed | ✅ green |
| 05-05 | 4 | TEST-03 | The exclusion set is **re-derived at execution time** and pinned by equality (**5 entries**); every excluded file asserted to contain only the synthetic control; a real-shaped key at a temp path **is** reported as an offender (**mandatory** control) | unit | same file | ✅ green |
| 05-05 | 4 | TEST-02 | D5-13's checkpoint record is in one of exactly two permissible states, with all non-vacuity controls and the guard against passing over an empty set | structural (Phase-5-scoped **copy** of Phase 4's gate) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_checkpoint_record.py` → 4 passed, **0 skipped** | ✅ green |
| 05-06 | 5 | (all four) | The committed structural map matches a freshly regenerated one, byte-for-byte (D5-15 / D4-03 shape); volatile counts stay in the SUMMARYs | golden comparison | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py` → 8 passed | ✅ green |
| 05-06 | 5 | (all four) | Every `mitigate` row across the plans names a check that actually exists **and actually collects** — audited by an explicit pytest selection, not narrated around | structural audit | same file | ✅ green |
| 05-06 | 5 | TEST-02 | **D5-13's blocking human ruling.** See Manual-Only Verifications below. | manual | *(none — no automated command can satisfy this)* | ⬜ **NOT PERFORMED** (deferral accepted, see below) |

### Rounds 2 and 3 — gap closure (05-07 .. 05-17)

*These eleven plans created no new files. Each tightened a gate that round 1 had shipped too loose,
so each row's verification is the same gate file, re-run after the tightening, plus that plan's own
new reverse-controls. `05-REVIEW-GAP.md`'s CR-01..CR-04 and the WR-G series are all closed —
confirmed by `05-VERIFICATION.md`'s 8/8 must-have score.*

| Plan | Wave | Requirement | What it tightened | Automated Command | Status |
|------|------|-------------|-------------------|-------------------|--------|
| 05-07 | 1 | TEST-02 | CR-01's connectedness rule — a code counts positive only when the same assert references a name bound from an entry-point-driving call; `covered_by` records every crediting location (WR-08); WR-01/WR-02 fixes | `pytest -q tests/test_aa4_suite_analyser.py tests/test_aa4_suite_coverage.py` → 35 passed | ✅ green |
| 05-08 | 2 | TEST-03 | Token pattern widened to all five `gh[pousr]_` prefixes; PEM pattern accepts bare PKCS#8 while keeping the `\1` back-reference; 12 new parametrized real-shaped controls; `_scan_surface_collecting_skips` unifies the two silent-continue loops (WR-07); NUL-delimited `git ls-files -z` parsing | `pytest -q tests/test_aa4_suite_credential_sweep.py` → 29 passed | ✅ green |
| 05-09 | 2 | TEST-01 | Idempotent `install_network_block`/`restore_network_block` driven from `_PATCH_TARGETS`; docstring scope narrowed to match delivered patches; `importlib.import_module`/`__import__` detection closes WR-05's dynamic hole | `pytest -q tests/test_aa4_suite_offline.py` → 28 passed | ✅ green |
| 05-10 | 3 | TEST-02, TEST-03 | `_classify_credential_sweep_exclusion` derives each exclusion's reason from its own phase, raising on an unclassifiable entry (WR-09); volatility predicate extended to string values — ISO-8601 timestamps and hex SHAs (WR-10) | `pytest -q tests/test_aa4_suite_structural_map.py` → 8 passed | ✅ green |
| 05-11 | 4 | TEST-04 | Suppression scanner detects every noqa form ruff honours; `[tool.ruff]` config gate; scan driven by the full 47-file derived surface instead of an 8-file `src/` subset (CR-04); pin corrected to **8 pre-existing + 2 phase-added** | `pytest -q tests/test_aa4_suite_lint.py` → 9 passed | ✅ green |
| 05-12 | 1 | TEST-01 | CR-G03: installed-state flag anchored on `sys`, so it holds across the two module identities `-p` creates; target count derived from `len(_PATCH_TARGETS)` = **7** (WR-G12); offline claim narrowed with the retired sentence asserted absent (WR-G13); `_sanctioned_capability_of` fixpoint closure, **20-entry** map (WR-G14) | `pytest -q -p tests.aa4_suite_netblock` → 711 passed | ✅ green |
| 05-13 | 1 | TEST-04 | CR-G02/WR-G06/WR-G07: `_noqa_codes_in_comment_tokens` scans `tokenize.COMMENT` tokens instead of raw text; `_carrier_lines`/`_adjacent_comment_block` localise the rationale check, with a boundary reverse-control | `pytest -q tests/test_aa4_suite_lint.py` → 9 passed | ✅ green |
| 05-14 | 1 | TEST-03 | WR-G08/WR-G09: PEM fence widened on three independent axes (digit-bearing key type, `BLOCK` suffix, case-insensitive); `surrogateescape` round-trippable git `-z` decode; the 0.9 proportional read floor replaced by exact equality against `_PINNED_UNREADABLE_PATHS` | `pytest -q tests/test_aa4_suite_credential_sweep.py` → 29 passed | ✅ green |
| 05-15 | 2 | TEST-02 | CR-G01: the `@pytest.mark.parametrize` path is now subject to the same connectedness and polarity rules as the assert path; WR-G01: connectedness decided within one `ast.Compare`, closing the whole-expression re-credit hole; WR-G02: the inert `param_names` term deleted | `pytest -q tests/test_aa4_suite_analyser.py` → 30 passed | ✅ green |
| 05-16 | 3 | TEST-02 | WR-G03: `_entry_point_bound_names` seeds from five binding forms (Assign/AnnAssign, walrus, for/async-for, `with ... as`) through one shared `_target_names` extractor, with the four still-unrecognised forms stated and pinned by a standing negative control; WR-G05: `_diagnostic_buckets` gives the bucket floors an independently-failable assertion | `pytest -q tests/test_aa4_suite_coverage.py` → 5 passed | ✅ green |
| 05-17 | 4 | TEST-02, TEST-03 | WR-G10: `_value_looks_volatile` recognises numeric-offset and space-separated timestamp forms and one continuous hex-id range with no 13–39-character hole; WR-G11: `_first_differing_line_index` extracted with an explicit `None` default plus reverse-control, ordinary-case and ragged-length controls | `pytest -q tests/test_aa4_suite_structural_map.py` → 8 passed | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

**Phase-5-owned test total: 157** (28 offline + 30 analyser + 5 coverage + 44 governed-stops + 9 lint
+ 29 credential-sweep + 4 checkpoint-record + 8 structural-map). Full suite 711, 0 failed, 0 skipped.

*All twelve paths were checked against the full **11 name markers + 2 fixture-directory prefixes**
(D5-16) by both the pattern mapper and the plan-checker, independently. Zero collisions — confirmed
post-execution: the three prior phases' surface gates are still green inside the 711.*

---

## Wave 0 Requirements

*Twelve paths, all created during execution. **All complete** — verified present on disk 2026-08-30.*

- [x] `tests/aa4_suite_netblock.py` (05-01, tightened by 05-09/05-12) — the `-p`-loaded socket-block plugin (D5-08/09/10). Patches the **methods** `socket.socket.connect` / `connect_ex` and the module-level `socket.create_connection` / `socket.getaddrinfo`; **never replaces the `socket.socket` class**. 7 patch targets, derived and asserted.
- [x] `tests/test_aa4_suite_offline.py` (05-01, tightened by 05-09/05-12) — the mandatory always-running non-vacuity test, the no-class-rebinding AST gate, the suite-wide import-confinement gate with a 20-entry sanctioned map, and the two-limits record
- [x] `tests/aa4_suite_coverage_analyser.py` (05-02, tightened by 05-07/05-15/05-16) — the behaviour-coupled analyser. Matches all three AST node forms (`Constant`, `Attribute`, `Name`); see the correction note below.
- [x] `tests/test_aa4_suite_analyser.py` (05-02, tightened by 05-07/05-15/05-16) — the analyser's own tests against both real in-tree cases plus synthetic controls
- [x] `tests/test_aa4_suite_coverage.py` (05-03, tightened by 05-16) — the suite-wide coverage gate. Started red against a **19-code** gap (D5-14), recorded verbatim in `05-03-SUMMARY.md`, closed in the same plan. Now **75/75 covered, 0 uncovered, 0 negative_only, 0 named_but_not_driven**.
- [x] `tests/test_aa4_suite_governed_stops.py` (05-03, touched by 05-07/05-15) — the dedicated tests closing the observed red set, in the same plan
- [x] `tests/test_aa4_suite_lint.py` (05-04, tightened by 05-11/05-13) — the derived-lint-surface gate, suppression-set gate, ruff-config gate, and pytest-config-unmodified gate
- [x] `src/hayes_verify/aa4_real_evidence.py` (05-04) — **the one permitted `src/` edit**: a scoped `# noqa: SIM103` with its four-line rationale
- [x] `tests/test_aa4_suite_credential_sweep.py` (05-05, tightened by 05-08/05-14) — repository-wide shape-tightened sweep, exclusion set re-derived at execution time and pinned by equality at **5 entries**, mandatory real-shaped-key control
- [x] `tests/test_aa4_suite_checkpoint_record.py` (05-05) — Phase-5-scoped **copy** of `tests/test_aa4_run_orchestration_checkpoint_record.py`, carrying the four-state classifier and the non-vacuity guard. No D4-15/Phase-4 leakage (grep count 0).
- [x] `tests/aa4_suite_structural_map.py` + `tests/test_aa4_suite_structural_map.py` + `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` (05-06, tightened by 05-10/05-17) — the generator, the golden byte-comparison gate, and the committed 15,052-byte artifact Phase 6's GATE-01/02 cite (D5-15)
- [x] Framework install: **none** — zero new dependencies (D-01), confirmed by the unchanged `pyproject.toml`

> **Plan-time correction, confirmed correct.** `05-RESEARCH.md:351` and `05-PATTERNS.md:149` both stated
> that `EVIDENCE_CLOCK_MALFORMED` appears as an `ast.Constant` in its `parametrize` decorator. It does
> not: `tests/test_aa4_real_evidence.py:301` is `module.EVIDENCE_CLOCK_MALFORMED`, an `ast.Attribute`,
> and `tests/test_aa4_live_runtime.py:281` uses an `ast.Name`. An analyser matching only `Constant`
> would have reported nearly all 75 codes uncovered — a spectacular false red. Plan 05-02 required all
> three node forms; the shipped analyser reaches 75/75.

> **Superseded: the "exactly one `# noqa`" claim.** This file previously recorded that the phase would
> ship exactly one suppression. That premise did not survive contact with the tree. Plan 05-04 found
> pre-existing BLE001 suppressions, and plan 05-11 re-derived the true set across the full 47-file
> surface: **8 pre-existing + 2 phase-added**, held in the separate `_PRE_EXISTING_RUFF_SUPPRESSIONS`
> and `_PHASE_5_ADDED_RUFF_SUPPRESSIONS` constants so the phase's own claim stays literally true and
> checkable. `src/hayes_verify/aa4_real_evidence.py` carries 5 noqa directives, of which 1 is this
> phase's SIM103.

> **The exclusion count is re-derived, not fixed at three.** D5-12 named three exclusions and
> instructed "re-derive this list at plan time, do not copy it." It settled at **five** synthetic-control
> carriers, unchanged through 05-08 and 05-14. D5-12's *mechanism* holds at any N (pin by equality so a
> further exclusion needs a deliberate edit; assert each excluded file carries only the control; ship
> the real-key control). **Consequence, and it held:** Phase 5's own SUMMARYs *describe* the synthetic
> control and never reproduce it, so no SUMMARY became an offender.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Status |
|----------|-------------|------------|--------|
| Does the union of the four modules' reason vocabularies cover every governed-stop condition the Phases 1–4 success criteria name? (launcher permission/scope refusal and DPAPI `0x8009000B`; runtime revision mismatch / non-GET / reviewer collision; evidence authorization absent and expired; orchestration expired-reuse and the gate-stop trail) | TEST-02 | **D5-13, `checkpoint:human-verify gate="blocking"`.** The derived gate proves every code the modules *named* is behaviour-coupled-asserted; it structurally cannot see a governed-stop condition no module ever gave a code to. That residual is a human judgement. | **RULING NOT PERFORMED** — recorded as such in `05-06-SUMMARY.md` under the pinned `RULING_HEADING`, alongside a prepared, explicitly non-binding recommendation. The state is machine-checked by `test_every_phase_five_checkpoint_summary_is_in_a_permissible_state`, which passes (not skips). |

**The deferral is itself a recorded human decision, and is not an approval.** `STATE.md`'s Accumulated
Context (commit `04d2d2b55c`, authored by the developer, not an agent) records that the developer was
presented with the prepared recommendation and **explicitly chose to leave the checkpoint unperformed
rather than rule on the substance**. Per that record, the choice is *an acceptance of the recorded
absence, not an approval of the substance*. `05-VERIFICATION.md` carries it as a `deferred` truth
addressed in Phase 6 (ROADMAP Phase 6 Success Criterion #3).

Per `CLAUDE.md`: never satisfied by agent-authored text, never auto-approvable regardless of
`workflow.auto_advance`, and a partial ruling closes only the part ruled on. The SUMMARY admits
**exactly two** contents: the developer's response under `DEVELOPER RESPONSE (VERBATIM):`, or the
literal line `RULING NOT PERFORMED` with a reason. It carries the second.

*Completion semantics (D3-29/D4-15, unchanged): the ruling was not given, so Phase 5 **completes** with
the `RULING NOT PERFORMED` record, and `05-VERIFICATION.md` reports criterion 2 as having a genuine
automated half and an absent human half. Phase 6 is not blocked. Distinct from Phase 4's D4-15 scope
ruling — do not merge them, and a ruling on one does not touch the other. `test_aa4_suite_checkpoint_record.py`
contains zero references to `04-09-PLAN.md` or `04-run-orchestration`, asserted.*

### Accepted limitations (not gaps)

| Limitation | Threat | Disposition | Rationale |
|------------|--------|-------------|-----------|
| `named_but_not_driven`'s bucket floor is pinned at its own observed **0** — an empty bucket, so the floor is not a passing gate for that bucket | T-5-197 (05-16) | `accept` | Floors were chosen from a recorded measurement taken after 05-15, a little below each observed size, with the observed sizes recorded in `05-16-SUMMARY.md` next to the chosen floors so a reviewer can judge the margin. A tighter floor breaks on ordinary movement between buckets, which is the failure mode that gets a gate deleted. Recorded honestly rather than dressed as a passing gate; if a future plan populates the bucket, the floor should be raised to match. |
| The netblock does not cover `listen`/`accept`/`_socket.socket` | WR-G13 (05-12) | `accept` | The docstring names these as uncovered rather than overclaiming, and the retired overclaiming sentence is asserted absent from both docstrings. The subprocess channel is bounded by the separate import-confinement gate, not by the socket block — each mechanism's limit is asserted, not narrated. |
| `_entry_point_bound_names` does not recognise four binding forms (comprehension target, augmented assignment, `except ... as`, `match` capture) | WR-G03 (05-16) | `accept` | Stated in the module docstring and pinned by a standing negative control, so the boundary is executable rather than assumed. |

---

## Validation Sign-Off

*Audited post-execution 2026-08-30 by re-running every command in this file against the live tree.*

- [x] All 17 plans' tasks have `<automated>` verify — no task relies on narration
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 complete — all twelve paths exist, no unreconciled placeholders
- [x] No watch-mode flags
- [x] Feedback latency < 30s — full suite ~22.5s measured; every gate file under 7s
- [x] Every gate ships with a control proving it can go red — intrinsic for the coverage gate (it arrived red against a real 19-code gap) and the lint gate (a real SIM103 in shipped code); explicit and mandatory for the socket block and the credential sweep; reverse-controls added throughout rounds 2–3
- [x] Full suite green: **711 passed, 0 failed, 0 skipped**
- [x] Offline equality holds: plain and `-p` runs both 711
- [x] Lint clean: `All checks passed!` under ruff 0.16.3
- [x] Config pins hold: `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0
- [x] `nyquist_compliant: true` — every requirement (TEST-01..TEST-04) has automated verification that exists and runs green
- [x] The one manual-only item is recorded as **NOT PERFORMED**, not inferred as approved

**Approval:** audit performed 2026-08-30 by `/gsd:validate-phase`. This is a **coverage audit, not a
human ruling**, and must not be cited as one. The only human ruling this phase asks for is D5-13's,
which has **NOT** been performed — the developer's recorded choice to defer it is an acceptance of
that absence, and Phase 6's gate review carries it forward.

---

## Validation Audit 2026-08-30

| Metric | Count |
|--------|-------|
| Plans audited | 17 |
| Requirements audited | 4 (TEST-01..TEST-04) |
| Coverage gaps found (MISSING or PARTIAL) | 0 |
| Tests generated by this audit | 0 — none needed |
| Escalated to manual-only | 0 |
| Accepted limitations recorded | 3 |
| Manual-only items outstanding | 1 (D5-13, deferral recorded) |

**What this audit changed.** No test files. The file was frozen at plan time: it described 6 plans
with every row `⬜ pending` and every Wave-0 path `❌ W0`, quoted a 554-test baseline and a ~13s
runtime, and asserted the phase would ship exactly one `# noqa`. Rounds 2 and 3 (11 plans, all
gap-closure) were absent entirely. Reconciled against the live tree: 17 plans mapped, all statuses
re-measured green, Wave 0 marked complete, the baseline corrected to 711, the suppression claim
corrected to 8 pre-existing + 2 phase-added, and three accepted limitations surfaced from the plans'
STRIDE registers into a section of their own so they are not mistaken for passing gates.
