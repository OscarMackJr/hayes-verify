# Phase 69 plan-time rulings

These are developer selections made through the orchestrator's own AskUserQuestion on 2026-12-02, after
69-RESEARCH.md reported Open Question 1 (BLOCKER-class) and Pitfall 5 (the seam must be ruled before the first
plan). Each is recorded verbatim. Agent text never rules. Items marked "Agent pick (not a ruling)" are taken
under X66-U1 (`.planning/v6.6-EXECUTION-RULINGS.md`) and are not rulings.

## R69-01 -- Package half of the DSYN-01 label (69-RESEARCH.md Open Question 1)

**Question (verbatim):** "Research found a conflict in D69-02. DSYN-01 says 'the package, the terminal record and the walkthrough' must each label controls 030/052/062/075 as synthetic. The assessment package JSON is built by src/hayes_verify/demo3_fixture_run.py. That file is byte-pinned and on the R65-02 never-edited list, its schema is sha-pinned (the run command exits 34 if it changes), and the same function produces the v5.0 goldens. D69-02 named pin updates for schemas and tests, not that src module. How should the package half of the label be done?"

**Options offered, in order:** `Run package + terminal only (Recommended)`; `Run-service-side label`; `Lift R65-02 for that file`.

**Selected (verbatim):** "Run package + terminal only (Recommended)" -- "Read 'the package' in DSYN-01 as the Phase 69 run package (docs/v66_run_package/). The label goes in that package, the terminal record (new const field) and the walkthrough. The run's package.json stays unlabelled, and the phase record says so. R65-02 and the v5.0 goldens stay untouched. This is the smallest scope, but it narrows the reading in D69-02."

**Effect:**
- DSYN-01's three labelled outputs are: the Phase 69 run package (`docs/v66_run_package/`), the terminal record
  (a new required `const` field in `schemas/run_service_terminal_record.schema.json` and
  `src/hayes_verify/run_service_terminal.py`), and the walkthrough (`docs/v66_run_package/WALKTHROUGH.md`).
- The assessment `package.json` built by `demo3_fixture_run.py` stays unlabelled. The phase record states this.
- `src/hayes_verify/demo3_fixture_run.py`, `docs/demo3/FIXTURE_RUN_PACKAGE.schema.json`, the v5.0 goldens,
  `docs/ems_v2/ems_v2_run_service_package_golden.json` and R65-02 stay unchanged.
- D69-02 is narrowed accordingly. Its DOUT-01 per-file ruling requirement for every moved golden stands.

## R69-02 -- Phase 69 seam (D65-07; 69-RESEARCH.md Pitfall 5)

**Question (verbatim):** "Phase 69 needs its seam section ruled before its first plan (D65-07). The draft below follows your package-label ruling (terminal record + run package only; R65-02 is untouched). The existing line holds the terminal module, its schema and golden, output_regen, suite_shards and the 10 test modules that carry the terminal digest or fields. The new line holds the run package under docs/v66_run_package/ and two new test files. A CHECK66 rehearsal parsed it with 0 errors, no never-edited path and no new run_service_* module, and SELF-TEST is 58/58. A seam path is a ceiling, not a permission: each plan lists only what its ruled work edits. Should it be appended verbatim?"

**Options offered, in order:** `Adopt seam (Recommended)`; `Plan first, ask after`.

**Selected (verbatim):** "Adopt seam (Recommended)" -- "Append '## Amendment -- Phase 69 seam' citing this ruling, followed by the three-line seam section, verbatim, to .planning/v6.6-DISPATCH-RULE.md before any Phase 69 plan runs. If a moved digest turns up in a module not listed here, that needs a separate seam amendment ruling."

**Ruled text (the preview shown with the selected option):**

```
## Seam -- Phase 69
- existing: tests/suite_shards.json,
  src/hayes_verify/run_service_terminal.py,
  schemas/run_service_terminal_record.schema.json,
  docs/run_service/TERMINAL_RECORD_GOLDEN.json,
  tests/test_ems_v2_output_regen.py,
  tests/test_run_service_terminal.py,
  tests/test_run_service_terminal_gates.py,
  tests/test_run_service_entry.py,
  tests/test_run_service_replay.py,
  tests/test_run_service_resume.py,
  tests/test_run_service_crash_matrix.py,
  tests/test_run_service_retained_seal.py,
  tests/test_run_service_command.py,
  tests/test_run_service_duplicate.py,
  tests/test_run_service_ledger.py
- new: docs/v66_run_package/RUN_REQUEST_DRAFT.json,
  docs/v66_run_package/RUN_AUTHORIZATION_DRAFT.json,
  docs/v66_run_package/RUN_PACKAGE.md,
  docs/v66_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md,
  docs/v66_run_package/WALKTHROUGH.md,
  tests/test_v66_run_package.py,
  tests/test_v66_gate_records.py
```

The seam section is appended to `.planning/v6.6-DISPATCH-RULE.md` in the three-line CHECK66 form (heading,
`- existing:`, `- new:` on one line each, each path backticked and joined by `, `), preceded by an
`## Amendment -- Phase 69 seam` paragraph citing R69-01 and R69-02, following the Phase 66/67/68 precedent.
The rehearsed one-line form is:

```
## Seam -- Phase 69
- existing: `tests/suite_shards.json`, `src/hayes_verify/run_service_terminal.py`, `schemas/run_service_terminal_record.schema.json`, `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `tests/test_ems_v2_output_regen.py`, `tests/test_run_service_terminal.py`, `tests/test_run_service_terminal_gates.py`, `tests/test_run_service_entry.py`, `tests/test_run_service_replay.py`, `tests/test_run_service_resume.py`, `tests/test_run_service_crash_matrix.py`, `tests/test_run_service_retained_seal.py`, `tests/test_run_service_command.py`, `tests/test_run_service_duplicate.py`, `tests/test_run_service_ledger.py`
- new: `docs/v66_run_package/RUN_REQUEST_DRAFT.json`, `docs/v66_run_package/RUN_AUTHORIZATION_DRAFT.json`, `docs/v66_run_package/RUN_PACKAGE.md`, `docs/v66_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md`, `docs/v66_run_package/WALKTHROUGH.md`, `tests/test_v66_run_package.py`, `tests/test_v66_gate_records.py`
```

Rehearsal (orchestrator, 2026-12-02): `parse_seams` over the rule text plus this section returned no errors and
phases `65, 65.1, 66, 67, 68, 69`; 15 existing paths all present, 7 new paths all absent, none matching
`run_service_*.py`, none never-edited; `--self-test` printed `SELF-TEST 58/58`.

## Agent picks (not rulings), under X66-U1

- **P69-A1 (Open Question 2):** the DOUT-01 generation-3 pre-registration of expected derived literals comes
  before the per-file rulings, as in Phase 67 (`67-PREREG.md`), and each moved file gets one blocking
  `checkpoint:human-verify` ruling.
- **P69-A2 (Open Question 3):** the final-suite classifier is a copy of `65-WREG-CLASSIFY.py.txt` with its own
  pre-registered expected file, committed alone before shard 1 (65-02 precedent); `--baseline` stays
  `64.1-WREG-BASELINE-F.txt`, and `69-COMPARE.md` cites `65-WREG-BASELINE.txt` as BASE65, the Phase 65 baseline
  of SC3.
- **P69-A3 (Open Question 4):** the gate-record test file is written before the final suite run and is green
  both with the records absent and with them answered, so it falls inside the DREG-01 comparison.
- **P69-A4:** new test files are placed in shard 6 of `tests/suite_shards.json` (shard 4 is at 3586.83 s).

## Plan-checker round 1 (2026-12-02): VERIFICATION PASSED, 0 blockers, 3 warnings, 2 info

The checker audited every row of the last `<threat_model>` block of each plan by script, excluding the block
itself: 78 rows over 13 plans, 66 `mitigate`, 0 rows without a named enforcing check. It re-ran CHECK66 with
69-01's `rule-append` block appended in memory: `PLANS 54`, `PROBLEMS 0`.

Warnings handled as agent picks under X66-U1 (not rulings); no developer question was needed:
- **P69-W1** (69-07 file count, 12 files): accepted as is; the count follows from the ruled seam.
- **P69-W2** (T-69-01-05 and T-69-03-05 carried a literal `|` inside a table cell, and T-69-01-05 a raw CR byte):
  the two Mitigation Plan cells were reworded by the orchestrator to name the same Task 1 verify without a pipe.
  After the edit every `T-69-` row of all 13 plans has 6 pipes and no plan holds a CR byte.
- **P69-W3** (`$P0`, `$PLANS_COMMIT`, `$SCRATCH`, `$PH69` do not persist across shell calls): each execute-phase
  dispatch prompt carries the four values and tells the executor to set them in the same command as each verify.

Planner agent picks carried into the plans (not rulings): 13 plans (regen harness split as 67-08/67-09); the SC5
consumption-record and audit-marker check is a named command check in 69-13 Task 3, because the T-31-05 sweep in
`tests/test_demo1b_consumption_record.py` forbids tests that spell those paths (checker verified the sweep); the
owner-approval and go/no-go question texts are pinned in 69-09 with no option marked Recommended.
