---
phase: 35-acquisition-for-the-four-classes
plan: 09
subsystem: acquisition
tags: [gap-closure, R35-G4, CR35R2-W3, CR35R2-W4, scanners, phase-gate]
requires: ["35-08"]
provides: ["state/self reach scan for the artifact bytes", "non-JSON sweep forms", "round-2 phase gate"]
affects:
  - tests/test_demo2_supplied_artifact_seam.py
  - tests/test_demo2_fixture_sweep.py
  - src/hayes_verify/demo2_supplied_artifact_seam.py
key-files:
  modified:
    - tests/test_demo2_supplied_artifact_seam.py
    - src/hayes_verify/demo2_supplied_artifact_seam.py
    - tests/test_demo2_fixture_sweep.py
    - .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md
requirements: [ACQ-01, ACQ-02, ACQ-03, ACQ-04, ACQ-05]
metrics:
  tasks: 3
  completed: 2026-10-06
---

# Phase 35 Plan 09: Gap closure for CR35R2-W3 and CR35R2-W4, then the phase gate Summary

The D35-05 artifact-byte scan can no longer be bypassed through the shared `state` dict or through
`self`, and the D35-08 fixture sweep now reads non-JSON class declarations, JSON-shaped and YAML
block-form EMS issuers, and record-like keys in non-JSON text. The round-2 phase gate reads the
pre-registered figures.

## Commits

- `8fbcf94695` `test(35-09): state and self reach scan for the artifact bytes (CR35R2-W3)`
- `26521ebe86` `test(35-09): sweep reads non-JSON declarations, issuers and keys (CR35R2-W4)`
- `b78fdf05f0` `test(35-09): phase gate after round-2 gap closure`

## What changed

**Task 1 (W3).** `_state_and_self_reach_problems` in the seam test file, built from five
single-rule helpers: `_state_use_is_allowed` (R1), `_self_use_is_allowed` (R2),
`_is_dunder_attribute` (R3), `_is_forbidden_reach_call` (R4) and
`_chain_predicate_parameter_problems` (R5). 17 planted forms (the review's six plus eleven more) in
`_PLANTED_REACH_FORMS`, four tests (`test_the_artifact_bytes_are_unreachable_through_state_or_self`,
`test_the_reach_scan_fires_on_each_indirect_form`,
`test_the_reach_scan_passes_a_constant_key_planted_use`,
`test_the_reach_scan_fires_on_a_chain_predicate_with_another_parameter`). The seam module changed in
its docstring only (D35-05 paragraph names the three enforcing tests plus one sentence). The real
source reads: problems `[]`, 14+ allowed `state` uses, 29+ allowed `self` uses, 7 registered
predicates.

**Task 2 (W4).** Four constants (`_VALUE_LEAD`, `_ISSUER_TEXT_ANY_FORM`, `_EMS_CLASS_TEXT`,
`_TEXT_KEY`), the three authorised helper edits (`_is_ems_class_fixture`,
`fixture_sweep_problems`, `fixture_sweep_census`; 7 removed lines, the cap) and four new tests (15
cases). The real tree still reads `[]` and census `{json_files: 34, ems_class_fixture_files: 2}`.

**Task 3.** Gate only, ledger only.

## W3 observation (CR35R2-W3 reproduced)

For each of the review's six forms the 35-07 `_artifact_byte_use_problems` reads `[]` (the finding)
and the new reach scan reports 1-2 problems. Seam module file printed under this repository (T-1-28).

## Results (verbatim pytest summary lines)

- seam file alone `120 passed in 0.47s`; sweep file alone `49 passed in 0.50s`
- nine demo2 files after Task 1 `432 passed in 10.08s`; after Task 2 `447 passed in 11.42s`
- (a) nine demo2 files `447 passed in 11.18s`
- (b) demo3 files `100 passed in 444.77s (0:07:24)`
- (c) governance subset `1 failed, 249 passed in 472.46s (0:07:52)`, failed id exactly
  `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
- (d) DEMO-0 `2 failed, 1117 passed in 3798.59s (1:03:18)`, failed ids exactly S13's two
  (`test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`,
  `test_a_non_volatile_or_sibling_difference_between_builds_is_detected`)
- line-length gate `8 passed` after each of Tasks 1 and 2; S5 `EXIT=0` after every commit; schema and
  builder `EXIT=0` since `d945bebbca`; schema sha256 `fbd90ebe...babc`; demo2 module count `2`

## Removed-line audit (`git diff d945bebbca HEAD --numstat`, plan pair)

acquisition_output 0, chain_load_bearing 0, evidence_acquisition 0, supplied_artifact_seam 0,
fixture_sweep 7 (cap 7). Seam module diff is the single docstring hunk `@@ -17,3 +17,6 @@`.

## Disarm / restore REDs

Task 1: R-W3a..R-W3e, each failing for its own reason, sha256 equal after every restore
(`e51bc79f...00da`). Task 2: R-W4a..R-W4d, sha256 equal after every restore (`7c056082...ba68`).
Test-first REDs (stub scan; unchanged helpers) recorded in `35-RED-OBSERVATIONS.md` (append-only,
0 removed lines across the plan).

## Deviations from Plan

**1. [Planner prediction not met, R-W4a] Disarm node differs.** Disarming both `.lower()` suffix
tests, the plan's named node `...issuer_outside_a_json_file[uppercase-json-suffix]` still PASSES,
because the file is then read as text and `_ISSUER_TEXT_ANY_FORM` reports the same issuer message
(double coverage). The disarm is killed instead by
`...recognises_an_ems_class_declared_outside_a_json_file[uppercase-json-suffix]` on its census
assertion (`{'json_files': 0} != {'json_files': 1}`). No test, figure or helper was changed to fit;
the real-tree test passed during the leg. Recorded in the ledger. The developer may wish to note
that the issuer `[uppercase-json-suffix]` case kills no mutant on its own.

**2. [Wording] R-W3e fails on its own assertion** `assert any("_planted_predicate" in problem ...)`
(value `[]`), not literally `!= []`; same check, stronger form.

**3. [Hunk header] ** git headed the hunk that removes the `def _is_ems_class_fixture` line with
`_parsed` (the preceding function); the removed line is the authorised def line. Total removed 7.

**4. [Process, S3] ** Two nine-file runs (Task 1 GREEN and Task 2 first GREEN) ran in the
foreground (10 s each) before the rule was applied by me to subsequent runs; all later nine-file
and gate runs were backgrounded.

## Denials

One: a `ps -ef | grep ... ; powershell Get-CimInstance ...` command (issued to find a stray polling
loop) was denied by the guard hook ("never bare pytest" pattern). Not retried in another form. The
stray busy-poll loop of my own was stopped by its background time limit.

## Known Stubs

None.

## Threat Flags

None. All T-35-98..T-35-111 mitigations name tests created in this plan; T-35-112 is `accept`.

## Self-Check: PASSED

Commits `8fbcf94695`, `26521ebe86`, `b78fdf05f0` present; porcelain 265 = N0; STATE.md, ROADMAP.md,
REQUIREMENTS.md untouched.
