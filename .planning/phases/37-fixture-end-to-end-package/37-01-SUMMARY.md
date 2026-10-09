---
phase: 37-fixture-end-to-end-package
plan: 01
subsystem: confirmation
tags: [read-only, CR36-W1..W4, pre-flight]
requirements: [EVAL-04]
key-files:
  created: [.planning/phases/37-fixture-end-to-end-package/37-01-SUMMARY.md]
  modified: []
metrics:
  tasks: 2
  commits: 0
---

# Phase 37 Plan 01: CR36-W1..W4 confirmation and pre-flight Summary

Read-only plan. Nothing in the repository was edited and no commit was made. The only new path is this SUMMARY, left uncommitted.

Start readings: HEAD 8eda3d84787d355bd6d6ccca40a6549279f08eaa; N0 = 266; E0 = 1; G0 = 3; interpreter count 0.
P2: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
`$SP` = `C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-01` (outside the repository).
Snapshot record: `EVIDENCE_RECORDED 28 c9bf0b72797217f9d9c4063a0326e275b736ae7b1cc66b3e275dc209f3e1277d`.

## CR36-W1..W4 confirmation

D37-07 is met by plan 36-19, confirmed read-only under R37-P2; nothing was edited.

Step 1 final pytest line: `35 passed in 421.59s (0:07:01)` (`grep -cE "FAILED|ERROR"` on the output file printed 0).

```
PASSED tests/test_demo3_criteria_ruling_record.py::test_notes_beside_an_offered_selection_are_refused
PASSED tests/test_demo3_criteria_ruling_record.py::test_the_criteria_schema_rejects_an_incoherent_item
PASSED tests/test_demo3_expected_counts_post_criteria.py::test_the_counts_schema_rejects_an_incoherent_record
PASSED tests/test_demo3_layer_hygiene.py::test_no_synthetic_criterion_value_under_docs_demo3
```

Step 2 ancestry (`git rev-list HEAD | grep -cx <sha>`):
```
1b279feabe04bcedccc047baf491e12bbe47171c 1
05b4132c1d8eb727539dc801ae3c0f196e1a49be 1
2911ef2171e25e9375327915772fdd867d914904 1
c1bd7f87d15f76e9716b33bbc1f625af6fb31a97 1
```

Step 3: `git diff --quiet HEAD -- docs/demo3 src; echo EXIT=$?` printed `EXIT=0`.

Step 4 verify command (exit 0, `VERIFY_EXIT=0`):
```
ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e docs/demo3/EXPECTED_COUNTS.json
8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229 docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json
91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6 docs/demo3/CRITERIA_RULING_RECORD.json
275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60 docs/demo3/PER_CONTROL_DESIGN_RECORD.json
b18c3250c5ed63e061e198d4914c62478d94b2f667302e2227e99bf5f1ca54e9 docs/demo3/DESIGN_RULING_RECORD.json
5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776 docs/demo3/EVALUATOR_OUTPUT.schema.json
```

Task 1 compare: `EVIDENCE_UNCHANGED 28 c9bf0b72797217f9d9c4063a0326e275b736ae7b1cc66b3e275dc209f3e1277d`.

## Pre-flight measurements

1. `git check-ignore -v <seven candidate paths>; echo EXIT=$?` printed `EXIT=1` and no path line.
2. `ls <candidates> 2>&1 | grep -vc "No such file"` printed `0`; `ls tests | grep -c "fixture_run"` printed `0`.
3. Shard headroom (name, recorded collected, ast_floor, files == sorted(files)):
```
shard-1 1985 1292 True
shard-2 1443 1264 True
shard-3 1567 1110 True
```
   Shard-1 headroom 1985 - 1292 = 693 (matches the planning figure).
4. Writer helper signatures (verify exit 0, `VERIFY2_EXIT=0`):
   `(['segments', 'root'], ['data', 'output_path', 'root'], True, 'PACKAGE_ALREADY_SEALED')`
5. Real EMS authority through `demo3_design_gate.real_applicability_records`: count printed `21`; code set printed verbatim, not interpreted:
   `['EMS_NOT_APPLICABLE_RULE_ABSENT']`
6. `fixture_sweep_census(FIXTURE_TREE) == EXPECTED_CENSUS` printed `True`.

Final readings: `EVIDENCE_UNCHANGED 28 c9bf0b72797217f9d9c4063a0326e275b736ae7b1cc66b3e275dc209f3e1277d`; E0 reading 1; G0 reading 3; P5 `git diff --quiet` over the pinned paths `EXIT=0`; `ls conftest.py tests/conftest.py tests/__init__.py | grep -vc "No such file"` printed `0`; `git status --porcelain | wc -l` printed 266 before this SUMMARY was written (267 after it); `git log -1 --format=%H` = 8eda3d84787d355bd6d6ccca40a6549279f08eaa; interpreter count 0.

## Deviations from Plan

None. No stop, no denial. One foreground `sleep` was blocked by the harness (not a repository command) and replaced by an until-loop wait. No forbidden git command was attempted.

## Threat Flags

None.

## Self-Check: PASSED
