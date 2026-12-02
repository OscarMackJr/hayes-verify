---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 02
subsystem: run-service terminal record / DOUT-01 pre-registration
tags: [dout-01, dsyn-01, p69-a1, r69-02, r69-03, pre-registration]
requires:
  - "C69-S (69-01): the Phase 69 seam in .planning/v6.6-DISPATCH-RULE.md"
provides:
  - "69-WOUT-SCHEMA.py.txt: the committed DOUT-01 producer for the terminal-record schema (C69-W)"
  - "69-PREREG.md: label, schema digests, the moved set, three R69-03 HAND lines, expected reds and greens (C69-R)"
affects: [69-03, 69-04, 69-05, 69-06, 69-07]
tech-stack:
  added: []
  patterns: [in-memory rehearsal with a named MonkeyPatch and undo in finally, ground truth committed before the change]
key-files:
  created:
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-WOUT-SCHEMA.py.txt
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-PREREG.md
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-02-SUMMARY.md
  modified: []
decisions:
  - "R69-03 (developer ruling, 69-EXECUTE-RULINGS.md at cc28d54ac3): the two non-harness literals in tests/test_run_service_terminal.py are admitted as HAND lines"
  - "Agent pick (not a ruling): field name synthetic_controls_label and the LABEL wording"
  - "Agent pick (not a ruling): the rehearsal recompiles terminal_record_for from its own source with one extra key"
metrics:
  completed: 2026-12-02
  tasks: 3
  files: 3
---

# Phase 69 Plan 02: Phase 69 label ground truth pre-registered Summary

Before any source edit, the terminal-schema producer was committed and its after-digest fixed (C69-W). Then the moved
set of the `synthetic_controls_label` terminal field was measured in memory with the real harness and committed alone
(C69-R). The label moves 59 harness sites in 9 seam test modules plus `docs/run_service/TERMINAL_RECORD_GOLDEN.json`
(whole): 10 files, all on the Phase 69 seam's existing line. The package golden, run IDs and manifest shas are unmoved.
The probe also found two literals in `tests/test_run_service_terminal.py` that no harness producer regenerates. Under
the plan that was a STOP. The developer then ruled R69-03, which admits them as HAND lines.

Cited rule: `.planning/v6.6-DISPATCH-RULE.md`.

## Fixed values

- P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`
- PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`
- PLAN_BASE = `96da2271a8b8f3f8a37915868dfdef18b866acc1`
- C69-W = `1ee398278cb0e00025f1e6ea695a495128b8bb7b` (`docs(69-02): committed terminal-schema producer (DOUT-01)`)
- R69-03 ruling record (orchestrator) = `cc28d54ac39cc5a51cc724912d962779178ff1c7`
- C69-R = `95b8b6ab088db1b2ac9c499f25ac557e606d6e0d` (`docs(69-02): pre-register the Phase 69 label ground truth (C69-R)`)
- 69-02-PLAN.md sha256 = `8b50f50f181de1529f10f2b5884887503689c694a04bfd9f83771a06af1da3fa` (equals the dispatch value)

## Measured against pre-registered figures

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| Ancestry / C69-S ancestor / commit window at start | 1 / 1 / 0 | 1 / 1 / 0 |
| `69-WOUT-SCHEMA.py.txt` sha256 | `3a29448d...c999` | `3a29448d649c5e2c444e250dd5c205cb21faecc06d3cc2f1aacd2d89c98bc999` |
| `--dry` | `DRY 90742 5ef57beb...29f8`, `SCHEMA_OK` | same; SCHEMAS_UNTOUCHED; schema still `6dd01bfa...7222` |
| After-schema facts | four helpers `[]`, 67 nodes, canonical | `[]` x4, 67, canonical True, field in all 3 variants |
| Label token scan | `[]`, `[]`, no live or supported | `[]`, `[]`, False, False |
| Package golden / run IDs / manifest shas | unmoved | unmoved (run_id 0/9, manifest_sha256 0/4, manifest_length 0/1, consumed 0/1, package_sha256 0/26 moved/unmoved) |
| Moved paths outside the seam | none (STOP otherwise) | none: all 10 on the existing line |
| Probe tail, exit | `MOVED_FILES n`, `UNCOVERED 0`, `PROBE_OK`, 0 | `MOVED_FILES 10`, `UNCOVERED 0`, `PROBE_OK`, 0 |
| `grep -c '^UNCOVERED [^0-9]'` | 0 | 0 |
| `grep -c '^HAND '` 69-PREREG.md | 0 | **3** (R69-03; see Deviations) |
| Five headings | 5 | 5 |
| `../ems` in SCRATCH scripts | 0 | 0 (probe, nodes, schemacheck, prereg) |
| Porcelain over src, tests, schemas, docs | 1 | **18** (see Deviations; unchanged from before) |

Probe last three lines (`69-02-probe.txt`, sha256 `0d37dbbec4915b31873c54049db9ad6a53bbfd205d28ce1da30905a4d1709031`):

```text
MOVED_FILES 10
UNCOVERED 0
PROBE_OK
```

69-PREREG.md sha256 `74fc0d2cdaa509f42fccd38ca4899b245bbb1086c8904857e18933da9dc00de2` (40624 B, LF).

## Moved and unmoved seam files

- Moved (10): `docs/run_service/TERMINAL_RECORD_GOLDEN.json` (whole, 7374 B `6a9c2aa3...` -> 7649 B `c039470a...`),
  `tests/test_run_service_command.py` 2, `tests/test_run_service_crash_matrix.py` 48, `tests/test_run_service_duplicate.py` 1,
  `tests/test_run_service_entry.py` 2, `tests/test_run_service_ledger.py` 1, `tests/test_run_service_replay.py` 2,
  `tests/test_run_service_resume.py` 1, `tests/test_run_service_retained_seal.py` 1, `tests/test_run_service_terminal.py` 1
  (plus 3 R69-03 HAND lines).
- Unmoved seam existing-line paths: `tests/suite_shards.json`, `src/hayes_verify/run_service_terminal.py`,
  `schemas/run_service_terminal_record.schema.json`, `tests/test_ems_v2_output_regen.py`,
  `tests/test_run_service_terminal_gates.py`.
- Expected reds at 69-03 and greens at 69-07: 64 nodes. 6 are harness nodes measured in memory and 58 are seam-module
  nodes from a static AST closure, which is an upper bound for the crash matrix. The list includes the R69-03 node
  `test_the_builder_agrees_with_the_schema`.

## Agent picks (not rulings)

- Field name `synthetic_controls_label`. Agent pick (not a ruling).
- LABEL wording (69-PREREG.md § Label). Agent pick (not a ruling).
- HAND scan method: a static read of `tests/test_run_service_terminal.py`, `tests/test_run_service_terminal_gates.py`
  and the moved modules for a literal 13, a literal field-name list or set, or a module public-name pin, plus a grep
  for literals derived from the field count. It found the `== 47` pair. Agent pick (not a ruling).
- Rehearsal mechanism. Agent pick (not a ruling). The plan says to wrap `terminal_record_for` so that its returned
  dict gains the key. That cannot work: once `TERMINAL_FIELDS` is patched, the original builder's own
  `terminal_record_problems` call rejects its 13-key record with ValueError. The probe instead recompiles
  `terminal_record_for` from its own source with one extra record entry. The recompiled function takes the live
  module dict as its globals and is set through the `disarm` MonkeyPatch. `TERMINAL_FIELDS`,
  `SYNTHETIC_CONTROLS_LABEL` and the `_scalars_ok` wrapper are patched as planned. `disarm.undo()` runs in a finally
  block and the restore is asserted (`DISARM_UNDONE True`). The labelled golden minus the field equals the plain one.
- Probe re-run. Agent pick (not a ruling). Run 1 classified generation-1 keys wrongly (their site dicts carry no
  `key`), so its key counts and length sweep were empty. Run 2 reads the keys from `OUTPUTS` and also measures the
  unit sealed record's length. Its moved list is identical to run 1. Run 2 is the committed evidence, and run 1's
  output is kept in SCRATCH.
- Node probe `69-02-nodes.py`. Agent pick (not a ruling). The plan did not name a method for the harness reds, so
  I measured them in memory. The six harness reds include one ERROR(ApplyRefused) form,
  `test_apply67_writes_only_admitted_ids`. pytest would report it as failed, but it is not an AssertionError.

## Deviations from Plan

1. **STOP, then the R69-03 ruling.** Task 2 stopped on two literals in `tests/test_run_service_terminal.py`.
   The first is `:86` `SEALED_RECORD_LENGTH` 9862 -> 10137, a length with no harness site. The second is `:427-428`,
   `== 47` -> 48 in two places, a mutation count derived from the field count. I committed nothing further and
   reported. The developer ruled R69-03, "Admit as ruled hand edits (Recommended)" (`69-EXECUTE-RULINGS.md`,
   cc28d54ac3). 69-PREREG.md now carries them as three `HAND` lines (86, 427, 428), each with old and new values and
   each citing R69-03. 69-07 applies them under `tests/test_run_service_terminal.py`'s own per-file 69-06 ruling. As
   a result the plan's verify `grep -c '^HAND '` reads **3**, not 0. No other HAND site or UNCOVERED literal exists.
2. **Porcelain count over src, tests, schemas, docs: 18, not 1.** The plan's figure counted only the tracked
   ` M tests/demo3_run_request_draft.py`. The other 17 lines are pre-existing untracked Wave 2D paths, such as
   `?? src/hayes_verify/evaluator_registry.py` and `?? tests/test_evaluator_registry.py`. The same 18 lines are in
   `69-02-porc-before.txt`, and the full porcelain before and after is byte-equal (PORC_SAME). Nothing was written.
   This is reported for the orchestrator; I did not adjudicate it.
3. The rehearsal mechanism, the probe re-run and the node probe are listed under Agent picks above.

## Delta checks at close

- `git show --name-status HEAD` (this commit): exactly `A .planning/.../69-02-SUMMARY.md`
- Commit window `git log --format=%s "$PLANS_COMMIT..HEAD" | grep -vcE ...`: 0
- Paths outside `.planning/` changed since PLANS_COMMIT: 0
- `git diff --name-only HEAD -- src tests schemas docs`: only `tests/demo3_run_request_draft.py`
- PORC_SAME, REFS_SAME (`ee9aa255451591e1e64c611b2ffbcb6e60e43ede`), SCRIPTS_SAME (three P0 sha256 unchanged)
- No STATE.md, ROADMAP.md or REQUIREMENTS.md write; no gsd-sdk state, roadmap, requirements or phase helper was called.

## Threat Flags

None. No network, run, token or tracked write. The probes ran offline with the netblock installed (`NETBLOCK True`).

## Self-Check: PASSED

- 69-WOUT-SCHEMA.py.txt, 69-PREREG.md and this file exist; C69-W `1ee398278c` and C69-R `95b8b6ab08` are in `git log`.
