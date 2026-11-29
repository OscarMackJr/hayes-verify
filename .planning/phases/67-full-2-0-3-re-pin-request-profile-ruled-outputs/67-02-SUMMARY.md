---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 02
subsystem: governance / pre-registration
tags: [pre-registration, re-pin, regen-harness, BASE65, DPIN-01, DPIN-02, DOUT-01]
requires: ["67-01 seam (C67-S fad346c69f)"]
provides: ["67-PREREG.md: moved harness sites, derived literals, red nodes keyed to BASE65", "67-FILESET.txt: phase-end compare file set (86 paths)"]
affects: [67-03, 67-04, 67-05, 67-06, 67-07, 67-08, 67-09, 67-10, 67-11, 67-12]
tech-stack:
  added: []
  patterns: ["constants moved in memory by a SCRATCH pytest plugin; every with-plugin run has a without-plugin control", "record written by code from SCRATCH outputs"]
key-files:
  created:
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-PREREG.md
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-FILESET.txt
  modified: []
decisions:
  - "No ruling was made or needed; the placeholder digest approves nothing"
  - "X67-02 (919fe5cc5e), X67-03 and X67-04 (814e467061) applied as disclosed below"
metrics:
  tasks: 3
  files: 3
  completed: 2026-11-29
---

# Phase 67 Plan 02: pre-registration with the placeholder digest -- Summary

I moved the 2.0.3 constants in memory only, using a SCRATCH pytest plugin with a placeholder profile digest, and ran
each of the five groups twice: once without the plugin (the control) and once with it. I also ran the regen harness
as a script twice, once plain and once wrapped with the same rebinding. The record of moved harness sites, derived
literals and red nodes is keyed to BASE65. It was committed as C67-PR, together with the phase-end compare file
set, before any Phase 67 change outside `.planning/`. The 20 / 29 / W02 / W01 site split and the 175-of-696
crash-matrix residual (24 functions) reproduce RESEARCH exactly.

**No ruling was made or needed; the placeholder digest approves nothing.**

## Values

- Cited rule: `.planning/v6.6-DISPATCH-RULE.md` (18511 B, sha256 `2b91fb94...4330`, matched at dispatch)
- P0 = `bed63b0bfd852f8ff650ecaa330dcc268aa5b18d`
- PLANS_COMMIT = `89b2ffca2d11ae7fc6c98de17ebf10d5991eeb76`
- C67-S = `fad346c69f5b9b9dcf8ef542f69fba9ef8454dfd`
- PLAN_BASE = `a687a9f5d9bb7507b12fc7057833f4aa1709696d`
- PLAN sha256 = `5c089c1ea7356413f3c9e2a873f6597e3648b72d106fd49bf7cd345e857db941` (matches dispatch)
- C67-PR = `6546d86c1c46f58fdf3b492091d339025b97da0a`. Its name-status lists exactly
  `A .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-FILESET.txt` and
  `A .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-PREREG.md`
- 67-PREREG.md: 204869 B, sha256 `829fcf4fcab58cb9814e838ec83d7d003e9026761a46925ed1d3a42ce6457403`, LF, 0 CR
- 67-FILESET.txt: 86 lines, sha256 `829f76c838ad574dd07dc67d71d410dfa247afcd1252bba6a32ab00ec79a2f84`, sorted, LF.
  It contains `tests/test_v67_repin.py` once, and its globs were listed with `git ls-files` at PLAN_BASE
- Commits between PLANS_COMMIT and C67-PR: a90b71c574 (tracking), fad346c69f (C67-S), 919fe5cc5e and 814e467061
  (rulings records), a687a9f5d9 (67-01 summary). All of them touch `.planning/` only

## Per-group counts

A cell reads "red with the plugin, of all nodes run". Every node counted red was PASSED in its control run.

| Group | Research | Measured | Seconds control / moved |
|-------|----------|----------|-------------------------|
| G1 request..store_sealed (9 files) | 52 of 214 | 52 of 205 | 25 / 22 |
| G2 replay..terminal (6 files) | 12 of 119 | 12 of 119 | 41 / 41 |
| G3 resume, command, retained_seal, retained_entry | 44 of 104 with store_sealed | 42 of 92; with store_sealed 44 of 104 | 41 / 69 |
| G4 crash matrix, plain plugin (real-tree expectation) | none | 581 of 696 | 897 / 971 |
| G4 crash matrix, run id re-pointed | 175 of 696 | 175 of 696 (24 functions) | 298 |
| G5 regen harness | 3 of 18 | 3 of 18 | 56 / 33 |
| Harness as a script, plain / wrapped | 20 changed sites in 8 modules, 29 unchanged, W02 changed, W01 unchanged | the same | 21 / 21 |

The red nodes fall into four causes: SEMANTIC 11, SCHEMA 7, DERIVED 669 and HARNESS 3. None is `cause=UNLISTED`.
Every control run passed in full, with no node FAILED. No node is GONE against BASE65, and no node's outcome
differs from BASE65.

The derived-literal grep found 62 hex lines in the crash matrix, holding 22 distinct values:

| Class | Lines |
|-------|-------|
| unchanged package sha | 10 |
| non-digest ids (3 zero hashes, 1 baseline run id) | 4 |
| harness sites, all CHANGED | 12 |
| other terminal digests (16 distinct values) | 36 |

That leaves exactly the 36 terminal digests RESEARCH § 5.4 inferred, now measured. The harness sites were found at
48 of 49 PLAN_BASE lines; W03:56 is the re-point site and has no literal.

## DIVERGES_FROM_RESEARCH

- `DIVERGES_FROM_RESEARCH G1 research 52 of 214 measured 52 of 205`
- `DIVERGES_FROM_RESEARCH resume research 36 measured 39` (recorded by X67-04)

## SCRATCH scripts

The SCRATCH directory is
`C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/e7e42d13-c828-455c-87fc-77b371d941de/scratchpad/ph67`.
Each script below was scanned with `grep -c '\.\./ems'` and printed 0.

| Script | sha256 |
|--------|--------|
| repin67_plugin.py | `c694fe0f4cb76484282fd4c2335bc310dac9901bdf4e15e605fcdce43bf85c24` |
| repin67_runid_plugin.py | `7139416dfa8c23d9e23fa4c3f4217ba596f29424acaa7d077ba6c9c29f65e5cc` |
| 67-02-run.py | `4a51ec781568bdf303a8465b18c2d89fc154b26b68171177e4162faa329b4425` |
| 67-02-regen-wrap.py | `21de0e6540063acf62b6113165c99375dc00d1bbc9ed07c6a5712bad4debfa5f` |
| 67-02-group.sh | `1ec1e5a2068ca8ade594f1f7f11e0e5d00944a0d67b41741ed58d76f8fc6fda1` |
| 67-02-regen.sh | `54e58a6e08e2cfc899136e9a70c805246770cdec61afe76d3188d494373b417f` |
| 67-02-parse.py | `6b4276dec40f0ba2fb60b1d4fc4627816bd963715c5a0210f300e562eb8f8043` |
| 67-02-classify.py | `31cca3ba8c54473f04393b63c37632c8cb77bf9faec4ce3411e89459c551292d` |
| 67-02-literals.py | `de91497e8b49f8c1d5acb68eb69e54613952053659e0b675f75cb851fa0e5343` |
| 67-02-regen-compare.py | `9d51cbde29b30f20204addd2890c24cd284b8e6b32c58fa52ceee52f75ee7740` |
| 67-02-fileset.py | `178d7ca0ea323633d57f7c1a3785957c6819c7b66115dba4935cb4e5919d03a8` |
| 67-02-prereg.py | `a7e0f4d17458fe31430b029cfc22c76aef0d2fb1deef7eb22ea0340f1af9bc2a` |

## Delta checks

- CHECK66 printed `PLANS 34` / `PROBLEMS 0` at setup.
- Every run printed `PORC_RUN_SAME`: its porcelain snapshots before and after were identical.
- Porcelain before the plan and after C67-PR is byte-identical: `PORC_SAME`, 268 lines.
- `REFS_SAME` for `refs/remotes/origin/main`.
- Paths outside `.planning/` changed since PLANS_COMMIT: `0`.
- `git diff --name-only HEAD -- src tests schemas docs` prints only `tests/demo3_run_request_draft.py` (X67-02, below).
- No tracked file was written. No git undo verb was used. No venv python process was left running.

## Deviations from Plan (disclosed)

**1. X67-02 (919fe5cc5e): pre-existing modified path.** The 67 § Common check
`git diff --name-only HEAD -- src tests schemas docs` prints only ` M tests/demo3_run_request_draft.py`. That path
was already modified before Phase 67 began, and its porcelain line is unchanged (PORC_SAME). By X67-02 the check
therefore passes.

**2. X67-03 (814e467061): the 900 s run limit.** The first with-plugin G4 run took **971 s** on battery: pytest
reported `581 failed, 115 passed in 970.01s` against the plan's 900 s limit. The power state read
`PowerOnline False` and `Discharging True`, with the CPU at 2200 / 2200 MHz. The G4 control run before it took
897 s (`696 passed in 895.75s`). I stopped and committed nothing. By X67-03 the limit stays, and that run's
outcomes stand as measured. On resume the orchestrator connected mains power and verified it. I recorded
`PowerOnline=True Charging=True` before each of the five later runs, and each finished well under 900 s:

| Run | Seconds |
|-----|---------|
| G4 run id | 298 |
| G5 control | 56 |
| G5 moved | 33 |
| harness, plain | 21 |
| harness, wrapped | 21 |

Power was not recorded per run before X67-03. It was measured, on battery, only during the G4 control run and just
before the G4 with-plugin run.

**3. X67-04 (814e467061): 12 resume red nodes.** Twelve red nodes in `tests/test_run_service_resume.py` fall
outside the five function families that RESEARCH § 6.3 names. They are recorded as `cause=DERIVED
basis=6.3-resume-file-level-outside-the-named-families`, and the count gap is recorded as `DIVERGES_FROM_RESEARCH
resume research 36 measured 39`.

**4. G1 count divergence.** As listed under DIVERGES_FROM_RESEARCH, G1 has 205 nodes where research gives 214. The
red count matches, at 52. Under the plan this is a recorded divergence, not a STOP.

**5. 30 applicability_pin control nodes added after F65.** These control nodes are PASSED but absent from BASE65,
because they were added after F65. Each is listed in 67-PREREG.md § Controls versus BASE65 with the commit that
added it:

| Commit | Nodes |
|--------|-------|
| 375367d930 (65-04, FINISH_SEAL binding stop) | `test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms`, `test_the_finish_seal_applicability_stop_is_load_bearing`, `test_the_finish_seal_stop_precedes_both_arms` |
| 77ef5316e9 (65-05, exact-type binding) | `test_a_dict_subclass_with_an_overridden_get_is_refused_through_run`, `test_applicability_bound_uses_no_isinstance_on_its_inputs`, `test_the_verify_binding_clause_sits_only_in_verified_rebuild`, `test_the_exact_type_check_is_load_bearing[broad_except, citation0_type, citations_type, field_str, key_str, record_key_str, record_pair, records_type, stamp_str, value_str]` (10) |
| e9e8bcbe84 (65.1-03, never-raises and exact str) | `test_a_str_subclass_citation_is_refused_through_run`, `test_finish_seal_over_hostile_applicability_records_is_refused_not_raised[raising_eq_stamp, raising_eq_value, raising_lt_key]` (3) |
| 534a7d5922 (65.1-04, one leg per clause) | `test_each_exact_type_plant_is_refused_through_run[liar_field, liar_key, liar_record_key, liar_stamp, liar_value, lying_get, lying_list, ne_dict, raising_eq_stamp, values_override]` (10) |

The commit is attributed by function name, through `git log -S 'def <fn>('`. Some parameter ids were added later:
`liar_stamp` and `stamp_str` came with 65.1-07 (41d44af2be), and `liar_record_key` and `record_key_str` with
65.1-08 (b11a5877e5). Separately, `tests/test_ems_v2_output_regen.py::test_the_admission_chain_is_load_bearing`
is also absent from BASE65. It was added by e2ee743f1f (65.1-02).

**6. The record was written by code.** 67-PREREG.md was written by `67-02-prereg.py`, not by the Write tool, to
avoid hand-copying about 1400 lines. The orchestrator accepted this. The script's sha256 is in the record's
`## Method`. The first generated file carried a power note that claimed more than was measured for G1-G3, so I
deleted that uncommitted file and regenerated the record before C67-PR.

**7. Extra helper scripts.** I added helper scripts beyond the four the plan names: `67-02-group.sh`,
`67-02-regen.sh`, the parse, classify, literals and compare scripts, `67-02-fileset.py` and `67-02-prereg.py`.
They take the per-run porcelain snapshots, the power notes and the classification, and their hashes are listed
above.

## Known Stubs

None.

## Self-Check: PASSED

- 67-PREREG.md and 67-FILESET.txt exist and are in C67-PR `6546d86c1c`.
- Each of the nine headings counts 1.
- CHANGED lines: 67 (at least 21 required).
- `cause=UNLISTED`: 0.
- The GONE node is named.
