---
phase: 35-acquisition-for-the-four-classes
verified: 2026-10-07T00:00:00Z
status: passed
score: 4/4 must-haves verified
overrides_applied: 0
---

# Phase 35: Acquisition for the Four Classes Verification Report

**Phase Goal:** Four typed seams (CTRL-030, 052, 062, 075) ingest supplied digest-bound artifacts with provenance on recorded fixtures only; a six-class `demo2_*` orchestrator keeps unavailable and incomplete distinct from missing; demo1a/demo1b orchestrators byte-stable.
**Verified:** 2026-10-07 at HEAD 6e9d647fbc. **Re-verification:** No.

## Observable Truths

| # | Truth | Status | Evidence |
|---|---|---|---|
| 1 | Service/org/application fixtures ingested; digest mismatch and missing provenance refused; org seam discloses authority disagreement without remapping | VERIFIED | `test_each_recorded_fixture_is_ingested_by_its_class_seam`, `test_a_tampered_recorded_fixture_is_refused_for_every_class`, `test_a_recorded_fixture_without_provenance_is_refused` (tests/test_demo2_recorded_fixtures.py); `test_a_digest_mismatch_is_refused_for_every_supplied_class`, `test_missing_or_empty_provenance_is_refused` (seam tests). `test_the_052_seam_never_remaps_the_evidence_class` plants a differing scope authority, asserts `DISAGREE` and the class unchanged; `test_the_authority_disclosure_reports_disagree_for_differing_values` also exists. |
| 2 | EMS seam takes the DESIGN-03 form; named sweep shows no fabricated EMS-issued record | VERIFIED | `test_the_supplied_form_is_the_ruled_design_03_value` asserts `SUPPLIED_DIGEST_BOUND_ARTIFACT` equals the ruling record and every design slot. `test_no_fixture_carries_an_ems_issued_record` asserts zero problems and a pinned census over the fixture tree, with about 15 negative-control tests that plant issuer, key and encoding variants and show the sweep fires. |
| 3 | Six-class orchestrator returns distinct unavailable / incomplete / missing; refuses wrong-class evidence | VERIFIED | `test_unavailable_incomplete_and_missing_are_pairwise_distinct` asserts `SOURCE_UNAVAILABLE`, `ACQUISITION_INCOMPLETE` and `EVIDENCE_MISSING` in order; `test_a_seam_that_raises_is_source_unavailable_not_missing`, `test_an_unreadable_declared_item_is_incomplete_not_missing`, `test_a_clean_empty_answer_is_evidence_missing`, `test_a_wrong_class_record_refuses_only_its_own_class`. |
| 4 | Import-closure test proves no network module; `git diff --quiet` on demo1a/1b orchestrators exits 0 | VERIFIED | `test_every_demo2_and_demo3_module_closure_is_network_free` (also asserts pinned top-level sets), with planted-import negative controls. `test_git_diff_reports_both_orchestrators_unchanged` plus a sha256 pin test. I ran `git diff --quiet` on the demo1a and demo1b orchestrator paths and it exited 0. |

**Score:** 4/4

## Behavioral Spot-Checks and Suite Evidence

| Check | Result |
|---|---|
| `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo2_*.py` (run by me, process count 0 beforehand) | `525 passed in 15.69s` |
| Phase-close suite (35-SUITE-RUN.md, taken not re-run) | 11 failed, 5608 passed, 1 skipped. All 11 are the nine known ids plus the two S13 ids, covered by the 2026-10-05 ruling. None are in `tests/test_demo2_*.py`. |
| Debt markers (TBD/FIXME/XXX) in demo2 src and tests | none |
| Uncommitted changes in demo2 src, tests or fixtures | none |

## Requirements Coverage

| ID | Plans | Status | Evidence |
|---|---|---|---|
| ACQ-01 | 35-01, 02, 03, 04, 06, 09 and others | SATISFIED | Truth 1, service class |
| ACQ-02 | 35-01, 03, 04, 06, 09 | SATISFIED | Truth 1, disclosure tests |
| ACQ-03 | 35-01, 03, 04, 06, 09 | SATISFIED | Truth 1, application class |
| ACQ-04 | 35-01, 02, 03, 04, 05, 07 | SATISFIED | Truth 2 |
| ACQ-05 | 35-01, 02, 04, 05, 06, 07, 08, 09 | SATISFIED | Truths 3 and 4 |

All five IDs are declared in plan frontmatter and map to Phase 35 in REQUIREMENTS.md. No orphans. The ticks at 6e9d647fbc are earned.

## Disclosures (recorded debt, not gaps)

- **Measured agreement is AGREE.** The recorded 052 fixture discloses `AGREE` (`test_the_organizational_fixture_discloses_the_measured_agreement`). The disagreement path is proven only by planted facts, not by a recorded fixture. This is consistent with the criterion, which requires disclosure rather than remapping, but the disagreement is not exhibited in recorded data.
- **Review round 4 (35-REVIEW-R4.md):** 0 Critical, 2 Warning, 4 Info. 35-VERIFY-R4FIX.md reports no Critical or Warning defects in the fixes and 2 Info items: CR35V-I1 (the static byte scan is blind to `locals()` and frame capture, so the run-time test is the only guard) and CR35V-I2 (the memo-hit claim can be falsified by mid-copy mutation). I did not independently audit the R4 Warning disposition beyond reading these headers.
- **Known failures:** nine pre-existing ids plus two S13 timeouts, all outside this phase's tests.
- **Shard 2 runtime:** 3119 s, below the 3600 s re-sharding threshold, flagged to the developer.
- Verifier limitation (per memory): the verifier probes values, not missing fields, and was not used to settle refusal-path questions beyond the named tests above. Those tests were read for what they assert, and they do assert refusal outcomes.

## Anti-Patterns

None blocking.

## Human Verification

None required. Everything is checkable by fixture test.

## Gaps

None.

_Verifier: Claude (gsd-verifier)_
