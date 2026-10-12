---
phase: 38
slug: closing-gate-run-request-blocking-ruling
status: validated
nyquist_compliant: true
wave_0_complete: true
created: 2026-10-11
audited: 2026-10-12
---

# Phase 38 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: `38-RESEARCH.md`
> § Validation Architecture, re-keyed to the task ids and test files of plans 38-01 to 38-11.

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

Task ids are `plan-task`. Threat refs are in each plan's threat register (T-38-01 to T-38-122) and
are not repeated here. Every new test file is created by the plan that first names it, RED-first, so
no task depends on a file from a later wave.

| Task ID | Plan | Wave | Requirement | Secure Behavior | Test Type | Automated Command | Status |
|---------|------|------|-------------|-----------------|-----------|-------------------|--------|
| 38-01-1 | 01 | 1 | D38-04 | RED: five driving tests fail on their own assertions before the rule changes | unit | `tests/test_demo3_live_reachable_rule.py` | ✅ green |
| 38-01-2 | 01 | 1 | D38-04 | tightened `observed_reason`; committed comparison bytes unchanged; disarm and restore | unit + rebuild | `tests/test_demo3_live_reachable_rule.py`, `tests/test_demo3_fixture_run_comparison.py` | ✅ green |
| 38-02-1 | 02 | 2 | GATE-01 / D38-09 | List A read by `ast` from source text; no network-capable import in the closure | unit | `tests/test_demo3_run_request_endpoints.py` | ✅ green |
| 38-02-2 | 02 | 2 | GATE-01 / D38-10, D38-11 | eleven source codes in three labelled groups, tied to the design record | unit / fidelity | `tests/test_demo3_run_request_endpoints.py` | ✅ green |
| 38-03-1 | 03 | 3 | GATE-01 / D38-01..08, D38-12 | request record built by code; fidelity against sources; rebuild equals committed | unit / fidelity | `tests/test_demo3_run_request.py` | ✅ green |
| 38-03-2 | 03 | 3 | GATE-01 SC1 | closed schema; caps from the measurement; states that no run is authorized | unit | `tests/test_demo3_run_request.py` | ✅ green |
| 38-04-1 | 04 | 4 | GATE-01 / D38-07 | draft amendment built by code, headed `AGENT DRAFT -- NOT ADOPTED`, no words of approval | unit | `tests/test_demo3_run_request_draft.py` | ✅ green |
| 38-04-2 | 04 | 4 | GATE-01 SC1 | draft not applied to CLAUDE.md; CLAUDE.md unedited in place; negative control each | unit | `tests/test_demo3_run_request_draft.py` | ✅ green |
| 38-05-1 | 05 | 5 | GATE-02 / D38-13, D38-14 | eleven items pinned; at most 4 per call; `Not ruling now` last; no recommendation | unit | `tests/test_demo3_run_request_gate.py` | ✅ green |
| 38-05-2 | 05 | 5 | GATE-02 | checkpoint grammar; quote-safe free text round-trips; a ruled item is never overwritten | unit | `tests/test_demo3_run_request_gate.py` | ✅ green |
| 38-06-1 | 06 | 6 | GATE-02 SC3 | skeleton reads NOT YET ASKED / NOT YET RULED; state not performed | unit | the plan's `-c` skeleton check; `tests/test_demo3_run_request_gate.py` | ✅ green |
| 38-06-2 | 06 | 6 | GATE-01 SC2 / D38-16 | weakness and carried-item quotes sliced verbatim from committed Phase 37 records | fidelity | `tests/test_demo3_run_request_packet.py` | ✅ green |
| 38-07-1 | 07 | 7 | GATE-01 SC2 | packet built by code; committed bytes equal the renderer | rebuild | the plan's `-c` packet check; `tests/test_demo3_run_request_packet.py::test_review_packet_is_the_renderers_output` | ✅ green |
| 38-07-2 | 07 | 7 | GATE-01 SC2 | Phase 37 figures unchanged against source records; no agent conclusion | fidelity | `tests/test_demo3_run_request_packet.py` | ✅ green |
| 38-08-1 | 08 | 8 | GATE-02 SC3 | ruling builder refuses an unperformed or malformed checkpoint; verbatim transcription | unit | `tests/test_demo3_run_request_ruling_builder.py` | ✅ green |
| 38-08-2 | 08 | 8 | GATE-02 SC3 | closed ruling schema; structural binding check to R | unit / structural | `tests/test_demo3_run_request_ruling_builder.py`; `tests/test_demo3_run_request_ruling_record.py::test_each_history_limb_of_the_binding_check_is_load_bearing` | ✅ green |
| 38-09-1 | 09 | 9 | GATE-01, GATE-02 | pinned Phase 38 file list; no file matches a Phase 37 discovery glob | unit | `tests/test_demo3_run_request_hygiene.py` | ✅ green |
| 38-09-2 | 09 | 9 | GATE-01, GATE-02 | token and import-closure checks, a load-bearing leg per check | unit | `tests/test_demo3_run_request_hygiene.py` | ✅ green |
| 38-10-1 | 10 | 10 | GATE-02 | pre-gate: record unruled, unchanged since K, no ruling record exists | command | the plan's `-c` pre-gate check; `tests/test_demo3_run_request_gate.py`, `tests/test_demo3_run_request_hygiene.py`, `tests/test_demo3_run_request_ruling_builder.py` | ✅ green |
| 38-10-2 | 10 | 10 | GATE-02 | the developer's ruling | manual-only | see Manual-Only Verifications | manual-only; performed, ruling commit `d667f67bda` |
| 38-11-1 | 11 | 11 | GATE-02 SC3 | ruling record built from the blob at R and bound to R, or nothing built and the refusal shown | structural | the plan's `-c` branch check; `tests/test_demo3_run_request_ruling_record.py` (performed branch only), including `test_each_history_limb_of_the_binding_check_is_load_bearing` | ✅ green |
| 38-11-2 | 11 | 11 | GATE-01, GATE-02 | close-out targeted run; requirement ticks by hand with derivations | command | the plan's `-c` REQUIREMENTS check | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

No separate Wave 0: each plan creates its own test file before the code it drives. New files, by plan:

- [x] 38-01: `tests/test_demo3_live_reachable_rule.py`
- [x] 38-02: `tests/test_demo3_run_request_endpoints.py`
- [x] 38-03: `tests/test_demo3_run_request.py`
- [x] 38-04: `tests/test_demo3_run_request_draft.py`
- [x] 38-05: `tests/test_demo3_run_request_gate.py`
- [x] 38-06: `tests/test_demo3_run_request_packet.py`
- [x] 38-08: `tests/test_demo3_run_request_ruling_builder.py`
- [x] 38-09: `tests/test_demo3_run_request_hygiene.py`
- [x] 38-11: `tests/test_demo3_run_request_ruling_record.py` (performed branch only)
- [x] `tests/suite_shards.json` — each new test file assigned to shard 2 by the plan that creates it
- [x] Framework install: none needed

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The developer's ruling on each GATE-02 item | GATE-02 | A `checkpoint:human-verify` gate, blocking, never auto-approvable and never answered or recorded by agent text (CLAUDE.md § Human checkpoints) | The orchestrator asks each item through its own AskUserQuestion, writes each answer verbatim into the checkpoint record, and commits that record alone. If not performed, the record says it has not been performed. |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 120s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** audited 2026-10-12 by the orchestrator (agent). The developer chose "Fix all gaps" at
the gap gate; no other developer ruling was asked for or given at this step.

---

## Validation Audit 2026-10-12

| Metric | Count |
|--------|-------|
| Gaps found | 1 |
| Resolved | 1 |
| Escalated | 0 |

State A audit of the 2026-10-11 draft. The 22 rows were cross-referenced to named tests on disk:
COVERED 19, PARTIAL 2 (rows 38-08-2 and 38-11-1, one gap between them), MISSING 0, and one
manual-only row (38-10-2).

**The gap.** GATE-02 success criterion 3, the record's binding to the ruling commit. Of the four
limbs of `_history_problems` in `tests/demo3_run_request_ruling_builder.py`, only "changed a path
other than the checkpoint record" had a negative control. "Not an ancestor of HEAD", "not exactly
one parent" and "did not change the checkpoint record" had none (CR38R3-W2 in `38-REVIEW-R3.md`;
finding 3 in `38-SECURITY.md`). At the gap gate the developer selected "Fix all gaps".

**The fix.** gsd-nyquist-auditor added one parametrized test, three cases,
`test_each_history_limb_of_the_binding_check_is_load_bearing`, to the existing
`tests/test_demo3_run_request_ruling_record.py` (commit `8e4ff75af8`; 92 lines added, 0 removed; no
new file, no builder edit, no on-disk disarm). Each case plants one violation by wrapping one
`reader` function, asserts that limb's message is reported and the other two are not, and asserts
the committed record reads `[]` before and after.

**Runs, by pytest's own summary line, one process each.**

- Before the fix, at `2f2a06d4ee`, the nine Phase 38 test files: `143 passed in 77.09s`.
- After the fix, the ruling-record, hygiene and ruling-builder files with
  `tests/test_demo1b_consumption_record.py`, `tests/test_suite_shard_partition.py` and
  `tests/test_lint_line_length_regression.py`: `95 passed in 157.82s`, the three new cases each on a
  PASSED line. Ruff check and format check of the edited file are clean.

**Limits of this audit.**

- No full-suite run was made after the fix. The phase-close run in `38-SUITE-RUN.md` is at
  `5043876838` and predates the three new cases. Shard 2 collected 2211 there; 2214 is expected now,
  by arithmetic, not measured.
- The rows that cite a plan's `-c` check (38-06-1, 38-07-1, 38-10-1, 38-11-1, 38-11-2) were not
  re-run here. The 38-06-1 and 38-10-1 checks describe the record before the ruling and cannot hold
  now; their evidence is the plans' recorded results. Each such row also names a test file that ran
  green above, except 38-11-2, which is requirement bookkeeping.
- Row 38-10-2 is the developer's ruling. It was read only as performed or not; no answer was read
  out, restated or re-checked here.
- The new cases close the test half of CR38R3-W2 only. The other caveats listed in `38-SECURITY.md`
  § Findings (the import-closure denylist, the whole-function disarm substitutes, the working-tree
  rebuild, the future red at adoption) are unchanged and are not Nyquist gaps: each row has an
  automated check, of the strength that section states.
- Whether the step-5 leg of the new test (the limb removed in memory, the message gone) adds proof
  beyond the plant itself is open to review; the plant-and-specific-message assertions are the
  control.
