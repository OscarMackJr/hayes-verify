---
phase: 71
slug: carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-04
---

# Phase 71 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `71-RESEARCH.md` § Validation Architecture and § Security Domain. Task IDs are bound by the planner; rows
> below are keyed by requirement until plans exist.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest, venv Python 3.12.10 (`./.venv/Scripts/python.exe` only; never bare `python`, T-1-28) |
| **Config file** | `pyproject.toml` (not edited in this phase) |
| **Quick run command** | targeted node selection per requirement (table below), always with `-p tests.aa4_suite_netblock -q` |
| **Full suite command** | not run in Phase 71 (v6.7 start ruling Q4: the governed suite runs once, in Phase 72) |
| **Estimated runtime** | targeted selections: seconds to a few minutes; `tests/test_ems_v2_output_regen.py` is long, run it in the background |

---

## Sampling Rate

- **After every task commit:** run that task's targeted selection (its `<automated>` verify).
- **After every plan:** run the requirement row(s) the plan covers, plus the seam check
  (`./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt` → `PROBLEMS 0`; `--self-test` → `SELF-TEST 70/70`).
- **After any edit to `src/hayes_verify/run_service_entry.py`:** every `tests/test_run_service_*.py` that calls `entry.main`,
  plus `tests/test_run_service_entry_gates.py` and `tests/test_run_service_applicability_pin.py`.
- **After any node is added or renamed:** `--collect-only -q` before/after on the touched file; update
  `tests/suite_shards.json` in the same plan; run `tests/test_suite_shard_completeness.py` and `tests/test_suite_shard_partition.py`.
- **Before `/gsd-verify-work`:** all requirement rows green at phase end (no full suite).
- **Max feedback latency:** one targeted selection per task; long selections backgrounded, never judged from a piped exit code.
- **One pytest at a time:** check `ps -W | grep -i venv | grep -ic "pytho[n]"` is 0 before starting one.

---

## Per-Requirement Verification Map

| Req | Plan / Task | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|-----|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| RDEBT-01 | TBD (planner) | T-71-03, T-71-04, T-71-05 | gate-record tests fail on an absent or substituted record; RGATE helpers refuse "Go" without owner approval / amendment | unit (in-memory forms) + byte pin | `./.venv/Scripts/python.exe -m pytest tests/test_v66_gate_records.py tests/test_v67_gate_records.py -p tests.aa4_suite_netblock -q` | `t_gate` ✅ / `test_v67_gate_records.py` ❌ W0 | ⬜ pending |
| RDEBT-02 | TBD (planner) | T-71-07 | fetch retry/cleanup legs and v67 package checks are load-bearing; harness reports malformed tables as TableError | unit | `./.venv/Scripts/python.exe -m pytest tests/test_riskmvp_fetch.py tests/test_v67_run_package.py -p tests.aa4_suite_netblock -q`; then `./.venv/Scripts/python.exe -m pytest tests/test_ems_v2_output_regen.py -k "table_69 or chain" -p tests.aa4_suite_netblock -q` | ✅ | ⬜ pending |
| RDEBT-03 | TBD (planner) | T-71-06, T-71-07 | ruled-reds/repin/pin record checks refuse planted malformed rows; entry gates stay clean | unit + AST gates | `./.venv/Scripts/python.exe -m pytest tests/test_v66_ruled_reds.py tests/test_v67_repin.py tests/test_run_service_applicability_pin.py tests/test_run_service_entry_gates.py tests/test_demo1a_profile_boundaries.py -p tests.aa4_suite_netblock -q` | ✅ | ⬜ pending |
| RDEBT-04 | TBD (planner) | T-71-01, T-71-02, T-71-06 | store/retained overlap refused (exit 35, `SVC_STORE_RETAINED_OVERLAP`) for Win32-equivalent spellings; CLAUDE.md pinned at 8091 B until Phase 73 | unit + load-bearing disarm | `./.venv/Scripts/python.exe -m pytest tests/test_v67_run_package.py tests/test_v61_closing_packet.py tests/test_ems_v2_decision_reader_purity.py -p tests.aa4_suite_netblock -q` | ✅ | ⬜ pending |
| Seam | every plan | T-71-07 | no file outside the Phase 71 seam, no frozen / byte-pinned / regen-candidate file, no new `run_service_*` module | dispatch check | `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt` (PROBLEMS 0) and `--self-test` (70/70) | ✅ | ⬜ pending |
| Shards | plans adding nodes | — | manifest totals equal collected nodes | unit | `./.venv/Scripts/python.exe -m pytest tests/test_suite_shard_completeness.py tests/test_suite_shard_partition.py -p tests.aa4_suite_netblock -q` | ✅ | ⬜ pending |
| Lint | every plan | T-1-11 | only touched files linted; E501 carve-outs held | lint | `./.venv/Scripts/python.exe -m ruff check <touched files>` then the line-length regression gate test | ✅ | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_v67_gate_records.py` — new (seam `new` line); RGATE-01..03 helpers rehearsed over answered in-memory forms
      (D71-04), v6.6 blob byte pins by full SHA (D71-05). Must not contain the token `ems_v2_decision_reader`. Joins shard-6.

*Everything else uses existing infrastructure.*

---

## Pre-registered ground truth (do not derive in the executor)

- `HEAD:CLAUDE.md`: 8091 B, sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2` (D71-03).
- v6.6 owner-approval record blob `bc00f8ef1a2b248a9ea47a509029109a046adce4` (1650 B, "Approve the run package");
  go/no-go blob `24dbfe1c27f4b6e29e485a3111f2b7cc99030314` (1345 B, "Go") (D71-05).
- Synthetic-label control ids: EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062, EMS-CTRL-075 (CR69-IN-05).
- `CLAUDE_PRE_SWAP_COMMIT` = `1673c996d801602c33cd48438fcc0d44299df653` = parent of `e1d67fed21` (CR70-IN-02).
- Shard baseline: shard-6 collected 3506, unsharded 9556 (6c649c0d95).

---

## Manual-Only Verifications

All phase behaviors have automated verification. No checkpoint in Phase 71 (fixture-only; no run, fetch or full suite).

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Every in-memory disarm leg uses `pytest.MonkeyPatch.context() as patch` and its RED is an AssertionError, not ImportError
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
