---
phase: 69
slug: run-package-final-suite-gates-owner-approval-and-go-no-go
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-02
---

# Phase 69 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Derived from 69-RESEARCH.md § Validation
> Architecture, narrowed by R69-01 (package half = the Phase 69 run package; `package.json` stays unlabelled) and
> R69-02 (the ruled seam). See 69-PLAN-RULINGS.md.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 with `-p tests.aa4_suite_netblock` |
| **Config file** | `pyproject.toml`; `tests/suite_shards.json` (shard manifest) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v66_run_package.py tests/test_v66_gate_records.py` |
| **Full suite command** | six serial background shards per `tests/suite_shards.json` (65-03 procedure), classified by the Phase 69 copy of the 65 classifier |
| **Estimated runtime** | quick ~30 s; full ~5.5 h (never foreground) |

---

## Sampling Rate

- **After every task commit:** the touched test file, plus `tests/test_suite_shard_partition.py` when a test file is added; lint only edited files, then `tests/test_lint_line_length_regression.py`.
- **After every plan wave:** the targeted set (`tests/test_v66_run_package.py`, `tests/test_v66_gate_records.py`, `tests/test_run_service_terminal.py`, `tests/test_run_service_terminal_gates.py`, `tests/test_run_service_pins.py`, `tests/test_ems_v2_output_regen.py` in the background, `tests/test_v66_ruled_reds.py`, `tests/test_v67_repin.py`, `tests/test_riskmvp_fetch.py`), one pytest process at a time.
- **Before either checkpoint:** the final six-shard run and `69-COMPARE.md` with `FINDINGS 0` (D69-03).
- **Max feedback latency:** 120 s for per-task checks (anything longer runs in the background).

---

## Per-Task Verification Map

Filled by the planner per task; the requirement-level map is:

| Req / SC | Behavior | Test Type | Automated Command | File Exists |
|----------|----------|-----------|-------------------|-------------|
| SC1 / DPKG-01 / D69-01 | request draft valid under `schemas/run_service_request.schema.json`; RSA- draft valid only under the in-memory derived schema; window keys absent; scope RiskMVP @ `42aa362c`, 2.0.3 profile, 21 controls; authorization schema byte-unchanged | unit | `tests/test_v66_run_package.py` (named tests per 69-RESEARCH.md) | ❌ W0 |
| SC1 | CLAUDE.md not in any phase commit; amendment exists only as banner-marked draft text | unit + command | `::test_the_amendment_draft_is_not_adopted`; `git diff --quiet <P0> HEAD -- CLAUDE.md` exits 0 | ❌ W0 |
| DPKG-01 commands | each `!` command line parses under the real argument parsers | unit | `::test_the_fetch_and_run_commands_parse_under_the_real_argument_parsers` | ❌ W0 |
| SC2 / DSYN-01 (R69-01) | run package, terminal record and walkthrough each label 030/052/062/075 synthetic in words | unit | `::test_each_output_labels_controls_030_052_062_075_synthetic` + `::test_the_label_check_is_load_bearing` | ❌ W0 |
| SC2 / DOUT-01 | every moved golden equals a fresh regeneration and is admitted per file | integration | `tests/test_ems_v2_output_regen.py` (generation 3, background) | ✅ (to extend) |
| SC3 / DREG-01 | final six-shard run classified `FINDINGS 0` against the pre-registered expected set | record | Phase 69 classifier copy exit 0; `69-COMPARE.md` | ❌ W0 |
| SC3 / CR68-IN-08 | shard-6 `seconds` re-measured | targeted | `tests/test_suite_shard_partition.py` | ✅ |
| SC4 / DGATE-01 | owner-approval and go/no-go records absent or verbatim, separate files, never agent-authored | unit | `tests/test_v66_gate_records.py` (absent and answered forms) | ❌ W0 |
| SC5 | consumption record and audit marker unchanged; phase surface equals the R69-02 seam | unit + command | `::test_the_v41_consumption_record_and_audit_marker_are_unchanged`, `::test_the_phase_surface_equals_the_ruled_seam` | ❌ W0 |
| Dispatch | every plan has a compliant permitted-paths section | command | `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` → `PLANS <n>` (n = plan count), `PROBLEMS 0` | ✅ |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `## Seam -- Phase 69` appended to `.planning/v6.6-DISPATCH-RULE.md` (R69-02), first plan
- [ ] `tests/test_v66_run_package.py`
- [ ] `tests/test_v66_gate_records.py`
- [ ] shard-6 rows for both files in `tests/suite_shards.json`, counts re-recorded in the same commit (R66-D13)
- [ ] generation-3 pre-registration, regeneration script and `tests/test_ems_v2_output_regen.py` extension (P69-A1)
- [ ] pre-registered expected file and classifier copy, committed alone before shard 1 (P69-A2)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Per-file DOUT-01 golden rulings | DOUT-01 / DSYN-01 | developer judgement; never agent-accepted | blocking `checkpoint:human-verify`, before/after diff per file, one verbatim ruling per file |
| Owner approval | DGATE-01 | developer decision | blocking checkpoint via the orchestrator's own AskUserQuestion; recorded verbatim in its own record |
| Go/no-go | DGATE-01 | developer decision | blocking checkpoint after owner approval; separate verbatim record; the milestone ends there |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 120s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
