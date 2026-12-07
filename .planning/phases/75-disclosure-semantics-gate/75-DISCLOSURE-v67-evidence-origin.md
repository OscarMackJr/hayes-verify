# Phase 75 -- v6.7 evidence-origin disclosure (D5DIS-01)

**Date:** 2026-12-06

## What this record is

This is the dated disclosure that v7.0 start ruling Q7 asked for. Q7's selection, verbatim: "Disclose + label per
control (Recommended)". Q11's selection, verbatim: "Named list governs (Recommended)" (commit 04769e1eae).

The record is appended. 74-OUTCOME.md, `docs/v67_run_package/WALKTHROUGH.md` and every other v6.7 record stay
byte-unchanged; `tests/test_demo5_disclosure_record.py::test_the_v67_records_are_byte_unchanged` checks them against
the v6.7 close commit and against HEAD.

## How the origin is derived

`tests/test_demo5_disclosure_record.py::derive_origins` reads three in-repo inputs:

- the committed fixture `tests/demo3_run_fixtures/clean/manifest.json` (20 `records[]`, each sourced
  `fixture:synthetic/...`, and 4 `supplied[]` with `provenance.issuer` FIXTURE_SYNTHETIC);
- `hayes_verify.run_service_retained.WORKFLOW_SLOTS` (S033, S039 and S042 workflow blobs), imported;
- `hayes_verify.demo3_control_collectors.CONTROL_SLOTS` (each control's slot ids), imported.

A control named in `supplied[]` with the synthetic issuer is a **supplied placeholder**. For every other control, the
origin follows from how many of its slots are workflow slots, which the v6.7 run took from RiskMVP: all of them gives
**target-fetched**, some gives **mixed**, and none gives **synthetic fixture**. The test asserts that the derived map
equals the table below (`::test_the_disclosure_record_matches_the_committed_fixture`).

The cross-check against the real retained set belongs to the Phase 78 render, which Q10 covers. This record and its
test read nothing outside the repository (D75-02).

## Evidence origin per control

| Control | v6.7 outcome | Evidence origin | Cited evidence |
|---------|--------------|-----------------|----------------|
| EMS-CTRL-009 | PASS | synthetic fixture | S009_BRANCH_PROTECTION |
| EMS-CTRL-010 | PASS | synthetic fixture | S010_BRANCH_PROTECTION |
| EMS-CTRL-011 | HUMAN_REVIEW_REQUIRED | synthetic fixture | S011_CODEOWNERS_BLOB, S011_BRANCH_PROTECTION |
| EMS-CTRL-012 | PASS | synthetic fixture | S012_BRANCH_PROTECTION |
| EMS-CTRL-013 | PASS | synthetic fixture | S013_RULESETS |
| EMS-CTRL-014 | PASS | synthetic fixture | S014_PULL_REQUESTS |
| EMS-CTRL-015 | PASS | synthetic fixture | S015_REPOSITORY_METADATA |
| EMS-CTRL-017 | HUMAN_REVIEW_REQUIRED | synthetic fixture | S017_STANDARD_BLOB |
| EMS-CTRL-018 | PASS | synthetic fixture | S018_REPOSITORY_METADATA |
| EMS-CTRL-019 | PASS | synthetic fixture | S019_VULNERABILITY_ALERTS |
| EMS-CTRL-020 | HUMAN_REVIEW_REQUIRED | synthetic fixture | S020_LICENSE |
| EMS-CTRL-021 | HUMAN_REVIEW_REQUIRED | synthetic fixture | S021_SBOM |
| EMS-CTRL-022 | PASS | synthetic fixture | S022_REPOSITORY_METADATA, S022_VULNERABILITY_ALERTS |
| EMS-CTRL-030 | UNSUPPORTED | supplied placeholder | supplied[] (S030_DR_TEST_RECORD) |
| EMS-CTRL-033 | UNSUPPORTED | target-fetched | S033_WORKFLOW_BLOB |
| EMS-CTRL-039 | PASS | mixed | S039_ENVIRONMENTS (synthetic), S039_WORKFLOW_BLOB (target) |
| EMS-CTRL-042 | FAIL | target-fetched | S042_WORKFLOW_BLOB |
| EMS-CTRL-052 | UNSUPPORTED | supplied placeholder | supplied[] (S052_ATTRIBUTION_RECORD) |
| EMS-CTRL-062 | UNSUPPORTED | supplied placeholder | supplied[] (S062_SCHEMA_INVENTORY) |
| EMS-CTRL-075 | UNSUPPORTED | supplied placeholder | supplied[] (S075_EMS_SCAN_RECORD) |
| EMS-CTRL-079 | HUMAN_REVIEW_REQUIRED | synthetic fixture | S079_COMMUNITY_PROFILE |

**Synthetic-fixture controls:** 14

Totals: synthetic fixture 14, target-fetched 2 (033, 042), mixed 1 (039), supplied placeholder 4 (030, 052, 062,
075); 21 controls. Outcomes: PASS 10, HUMAN_REVIEW_REQUIRED 5, UNSUPPORTED 5, FAIL 1.

## Statement

The PASS and HUMAN_REVIEW_REQUIRED results this record lists for the synthetic-fixture controls describe the
committed fixture tests/demo3_run_fixtures/clean/manifest.json, not RiskMVP.

They are not findings about the target repository. Only 033 and 042, and the workflow slot of 039, cite RiskMVP
material.

## What the earlier disclosures covered

v6.6 start ruling Q6, the terminal record's `synthetic_controls_label` and 74-OUTCOME.md disclosed only 030, 052,
062 and 075 as synthetic. None of them disclosed that the 14 synthetic-fixture controls above rest only on
`fixture:synthetic` records.

## Count correction (Q11)

**Dated:** 2026-12-06

The v7.0 start-rulings prose (`v7.0-MILESTONE-START-RULINGS.md`), `PROJECT.md`, the pre-Q11 text of
`REQUIREMENTS.md`, `75-CONTEXT.md` and the v7.0 research (`RESEARCH.md`) wrote "13" for the same 14-ID list Q7
names. Q11 ruled that the named list governs, so this record states 14. Those records stay byte-unchanged.

## Follow-up

Why the run service bound synthetic records for these controls is DEMO-8 readiness work (Q7).
