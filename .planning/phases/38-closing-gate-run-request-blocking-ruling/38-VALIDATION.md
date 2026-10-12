---
phase: 38
slug: closing-gate-run-request-blocking-ruling
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-11
---

# Phase 38 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: `38-RESEARCH.md`
> § Validation Architecture. Test and file names there are proposals; the plans fix them, and this
> map is re-keyed to plan-task ids once the plans exist.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2, always through `./.venv/Scripts/python.exe -m pytest` (never bare `python` or `pytest`) |
| **Config file** | `pyproject.toml` (byte-pinned, no edits); no `conftest.py`; never pass `--basetemp` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_<module>.py` |
| **Full suite command** | the three serial shards of `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`; never the unsharded run |
| **Estimated runtime** | quick: seconds to about two minutes per module; each shard over 3600 s |

---

## Sampling Rate

- **After every task commit:** the one new or edited test file, plus lint of only the files that task
  edited, plus `tests/test_lint_line_length_regression.py`. For the D38-04 plan also
  `tests/test_demo3_fixture_run_comparison.py` and `tests/test_demo3_fixture_run_file_hygiene.py`.
- **After every plan wave:** the Phase 38 test files plus the pin modules:
  `tests/test_demo2_layer_confinement.py`, `tests/test_demo3_w1_request.py`,
  `tests/test_suite_shard_partition.py` and `tests/test_demo1b_consumption_record.py` (it walks every
  tests file).
- **Phase gate, before the verifier:** the three shards (orchestrator, background) and
  `tests/test_demo0_*.py`, compared against the 11 known failures at `abbba1edb9`; no new failure id.
- **Run discipline:** one pytest process at a time; any run over a minute goes to the background via
  `run_in_background`; pass or fail is read from pytest's own summary line, never from a piped exit code.
- **Max feedback latency:** about 120 seconds for a per-task sample.

---

## Per-Task Verification Map

Rows are keyed by requirement or decision until the plans assign task ids.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | 01 | 1 | D38-04 | TBD | tightened live_reachable rule; committed comparison bytes unchanged | unit + rebuild | `tests/test_demo3_live_reachable_rule.py`, `tests/test_demo3_fixture_run_comparison.py` | ❌ W0 / ✅ | ⬜ pending |
| TBD | TBD | TBD | GATE-01 | TBD | request names target, List A, List B, both pre-registrations and the observed figure; fidelity against sources | unit / fidelity | `tests/test_demo3_run_request.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | GATE-01 | TBD | List A read from source text; builder imports no network-capable module; transport digest bound | unit | `tests/test_demo3_run_request.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | GATE-01 SC1 | TBD | request and draft state that no run is authorized; heading `AGENT DRAFT -- NOT ADOPTED` | unit | `tests/test_demo3_run_request.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | GATE-01 SC1 | TBD | draft is not applied to CLAUDE.md; CLAUDE.md unedited in place; negative control each | unit | `tests/test_demo3_run_request_gate.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | GATE-01 SC2 | TBD | packet carries Phase 37 figures unchanged and no agent conclusion; quotes equal sources | fidelity | `tests/test_demo3_run_request_gate.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | GATE-02 | TBD | questions and options pinned; at most 4 per call; `Not ruling now` offered; no recommendation label | unit | `tests/test_demo3_run_request_gate.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | GATE-02 SC3 | TBD | skeleton reads NOT YET ASKED / NOT YET RULED; state not performed; never auto-approvable | unit | `tests/test_demo3_run_request_gate.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | GATE-02 SC3 | TBD | no ruling record while unperformed; record bound to R; R holds only the checkpoint record; rebuild equal | structural | `tests/test_demo3_run_request_ruling_record.py` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo3_live_reachable_rule.py` — D38-04 RED/GREEN with a disarm and restore leg
- [ ] `tests/demo3_run_request_builder.py`, `tests/test_demo3_run_request.py` — GATE-01 request, AST allowlist, fidelity, caps
- [ ] `tests/demo3_run_request_gate.py`, `tests/test_demo3_run_request_gate.py` — packet, draft, skeleton, parser, pinned questions
- [ ] `tests/demo3_run_request_ruling_builder.py`, `tests/test_demo3_run_request_ruling_record.py` — GATE-02 binding (record half after R)
- [ ] `tests/test_demo3_run_request_hygiene.py` — Phase 38 file list; globs that do not match the Phase 37 ones
- [ ] `tests/suite_shards.json` — every new `test_*` file assigned to a shard, list sorted
- [ ] Framework install: none needed

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The developer's ruling on each GATE-02 item | GATE-02 | A `checkpoint:human-verify` gate, blocking, never auto-approvable and never answered or recorded by agent text (CLAUDE.md § Human checkpoints) | The orchestrator asks each item through its own AskUserQuestion, writes each answer verbatim into the checkpoint record, and commits that record alone. If not performed, the record says it has not been performed. |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 120s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
