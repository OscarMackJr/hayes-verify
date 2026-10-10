---
phase: 37-fixture-end-to-end-package
verified: 2026-10-10T00:00:00Z
status: passed
score: 12/12 must-haves verified
overrides_applied: 0
---

# Phase 37: Fixture End-to-End Package Verification Report

**Phase Goal:** One fixture entry runs all 21 controls through acquisition, collectors and evaluators into a package valid under a new sibling package schema, replays byte-identically, and yields a support matrix compared against the counts pre-registered in Phase 34, any difference being reported and not hidden.
**Verified:** 2026-10-10, repository HEAD 6414b1070b
**Status:** passed
**Re-verification:** No, initial verification

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1a | A named end-to-end test runs all 21 controls through acquisition, collectors and evaluators and validates the written package under the new sibling schema | VERIFIED | `tests/test_demo3_fixture_run_end_to_end.py::test_the_entry_runs_all_21_controls_into_a_valid_package`. Read in full. It wraps `acquire_six_class_evidence`, `collect_every_control` and `evaluate_every_control` with spies, calls `entry.run_fixture` once, and asserts `calls == {acquire:1, collect:1, evaluate:1}` and `bundle_count == 21`. It then reads the WRITTEN file back from disk (`written.read_bytes()`) and validates that document with `Draft202012Validator` against `entry.PACKAGE_SCHEMA_RELATIVE_PATH`. It checks 21 controls in binding order and the sha256 and byte count. A negative control deletes control 7 and asserts schema errors. Run by me: passes. |
| SC1b | The existing demo1a and demo1b package schemas are byte-unchanged | VERIFIED | `test_the_two_certified_package_schemas_are_byte_unchanged` (schemas test) checks sha256 pins for `schemas/demo1a_assessment_package.schema.json` and `schemas/demo1b_live_assessment_package.schema.json`, plus `git diff --quiet`. It passes. Independently, `git diff --stat 8eda3d8478 HEAD -- schemas ...` is empty. |
| SC2 | A named replay test shows a second run reproduces the package byte for byte | VERIFIED | `tests/test_demo3_fixture_run_replay.py::test_a_second_process_run_reproduces_the_package_byte_for_byte`. Read in full. Two child processes (`sys.executable -m hayes_verify.fixture_package_launcher`) with different `PYTHONHASHSEED` values, each into a separate `tmp_path_factory.mktemp` directory (`first.out_dir != second.out_dir` asserted). `replay_problems` compares raw bytes: length and `first != second`, with no strip step. `test_no_volatile_allowlist_is_used` guards against an allowlist. `test_the_child_runs_equal_the_committed_goldens` compares each child with the committed golden. Run by me: passes. |
| SC2b | Committed documents equal their registered digests | VERIFIED | `sha256sum`: FIXTURE_RUN_PACKAGE.json 94826fc0...1fe2a3 (33734 bytes), FIXTURE_RUN_TEST_ONLY_ARTIFACT.json a11b01b2...cecfff663bf, FIXTURE_RUN_COMPARISON.json 63c12343...55dcf. All three match the registered values. EXPECTED_COUNTS.json ae2c49c0...43f46e and EXPECTED_COUNTS_POST_CRITERIA.json 8c42d504...ea3229 also match and are unchanged since 8eda3d8478. |
| SC3a | A committed comparison record states the actual figures | VERIFIED | `docs/demo3/FIXTURE_RUN_COMPARISON.json` and `.md`. Count pairs table read: fixture_evaluable vs Phase 34, expected 0, observed 16, DIFFER. fixture_evaluable vs post-criteria, expected 16, observed 16, AGREE. live_reachable vs Phase 34, 0 vs 0, AGREE. live_reachable vs post-criteria, 0 vs 0, AGREE. |
| SC3b | Any difference is reported, not hidden | VERIFIED | The `.md` has a "Differences" section: "DIFFER marks against the Phase 34 record: 18" and "DIFFER marks against the post-criteria record: 0". 18 equals 16 fixture_evaluable per-control rows (009-015, 017-022, 039, 042, 079), plus control 033, plus the count-level pair. The mark function is pinned by `test_the_marking_function_is_load_bearing`, and a planted difference is reported (`test_a_planted_difference_is_reported`). |
| SC3c | No aggregate score and no compliance claim | VERIFIED | My own grep of the record `.json`, the rendered `.md` and the package `.json` for score, percent, %, complian, certif, pass rate. The only hits are the pinned negations ("It carries no aggregate score and no compliance claim."). `test_the_record_carries_no_score_or_compliance_wording` sweeps the record, schema and view and has load-bearing plants. The record holds per-control marks and the four limitation codes (REAL_REPLY_SHAPES_UNVERIFIED_079_013, SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075, FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM, CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042). |

**Score:** 12/12 (3 roadmap success criteria, split above, plus EVAL-04 and the plan-level constraint and artifact truths below).

### SC3 wording decision: "counts pre-registered in Phase 34"

The ROADMAP goal and SC3 name the Phase 34 pre-registration. The observed fixture_evaluable (16) differs from the Phase 34 record (0) by design, because the criteria rulings made after Phase 34 are what make 16 controls evaluable (D36-06 / D37-14). The record is compared against BOTH the Phase 34 record and the post-criteria record. I judge SC3 MET. The SC requires the comparison to be made and any difference reported, and it does not require agreement. The record quotes the difference on three lines:

- Count pairs row: `| fixture_evaluable | phase_34_counts | 0 | 16 | DIFFER |`
- `- DIFFER marks against the Phase 34 record: 18`
- Per-control rows against the Phase 34 record, for example `EMS-CTRL-009 | true FIXTURE_EVALUABLE_UNDER_RULING | false CRITERION_NOT_DEVELOPER_RULED | DIFFER`

The reason for the difference is carried by the per-control reason codes (CRITERION_NOT_DEVELOPER_RULED against FIXTURE_EVALUABLE_UNDER_RULING). Nothing is hidden. The post-criteria record agrees 16 vs 16, and the record says so. The reader should note that the expectation in the ROADMAP text was superseded by the criteria rulings and that the report of the difference is the delivered outcome.

### EVAL-04 clause by clause

| Clause | Satisfied by |
|--------|--------------|
| A fixture end-to-end entry | `src/hayes_verify/demo3_fixture_run.py` (`run_fixture`, `build_document`), launcher `src/hayes_verify/fixture_package_launcher.py`, tests-side driver `tests/demo3_fixture_run_driver.py`. |
| runs all 21 controls through acquisition, collectors and evaluators | The end-to-end test above (spies on all three stages, 21 bundles, 21 controls in the written file). |
| into a package valid under a new sibling package schema | `docs/demo3/FIXTURE_RUN_PACKAGE.schema.json`. The written file is validated, with a negative control; the schemas test covers the schema builder. |
| replays byte-identically | `test_a_second_process_run_reproduces_the_package_byte_for_byte`. |
| its derived support matrix is compared with the pre-registered counts | `tests/demo3_fixture_run_comparison_builder.py` reads the two committed pre-registrations plus the package and artifact (`read_bytes`). Record is `FIXTURE_RUN_COMPARISON.json` and `.md`, and `test_the_comparison_record_equals_a_fresh_build` passes. |
| a difference being reported | The "Differences" section and DIFFER marks quoted above. |

The REQUIREMENTS.md tick (checkbox and table row "Phase 37 / Complete") is EARNED by the evidence checked here. Note that I did not verify the orchestrator's edit mechanism, only that the content is supported.

### Required Artifacts

| Artifact | Status | Details |
|----------|--------|---------|
| `src/hayes_verify/demo3_fixture_run.py` (761 lines) | VERIFIED | Substantive. Calls acquisition at `_acquire`, `collect_every_control` at line 539 and `evaluate_every_control` at line 541. Used by the launcher, the driver and the tests. |
| `src/hayes_verify/fixture_package_launcher.py` (165 lines) | VERIFIED | Importable as `-m hayes_verify.fixture_package_launcher` (the replay test runs it as a child, return code 0). Calls `entry.run_fixture` with records it resolves itself. |
| `tests/demo3_fixture_run_driver.py` | VERIFIED | Calls `entry.run_fixture` and writes the test-only artifact. |
| `docs/demo3/FIXTURE_RUN_PACKAGE.json`, `FIXTURE_RUN_TEST_ONLY_ARTIFACT.json`, `FIXTURE_RUN_COMPARISON.json`, `.md`, three `.schema.json` | VERIFIED | Present; digests match. |
| `tests/demo3_fixture_run_comparison_builder.py` | VERIFIED | Reads the two committed pre-registrations and the two documents. |

### Constraint truths

| Truth | Status | Evidence |
|-------|--------|----------|
| Exactly two Phase 37 modules under src/hayes_verify | VERIFIED | `git diff --name-status 8eda3d8478 HEAD -- src` lists only `A demo3_fixture_run.py` and `A fixture_package_launcher.py`. |
| `len(outside) == 52` and `== 35` in test_demo1a_profile_boundaries.py | VERIFIED | Lines 1124 and 1127. |
| No certified or pinned file changed since 8eda3d8478 | VERIFIED | The full `git diff --stat` over the listed paths printed nothing. |
| Nothing under real `evidence/` or `generated/` changed | VERIFIED | `git diff --stat 8eda3d8478 HEAD -- evidence generated` is empty. |
| Both pre-registration records byte-unchanged | VERIFIED | Empty git diff and matching sha256, and `test_both_pre_registrations_are_byte_unchanged` passes. |

### Test run by me

`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` over test_demo3_fixture_run_end_to_end.py, _replay.py, _goldens.py, _comparison.py and _schemas.py: **55 passed in 540.31s**. I did not run the three-shard suite or the DEMO-0 tests; the suite evidence (11 failed, 6737 passed, 1 skipped, the 11 being the nine known plus two DEMO-0 timeouts) is taken from 37-SUITE-RUN.md and not re-measured.

### Requirements Coverage

| Requirement | Source Plans | Status | Evidence |
|-------------|--------------|--------|----------|
| EVAL-04 | 37-01 through 37-10 (all list `requirements: [EVAL-04]`) | SATISFIED | See clause table. REQUIREMENTS.md maps only EVAL-04 to Phase 37; no orphaned IDs. |

### CR37-C1 and CR37-C2 (gap plan 37-10)

- CR37-C1 (UNC spelling of a protected directory passed the output check): the code now has `_identity_reaches_protected`, `_identity_walk_forms` and `_resolved_location_is_not_local`; the launcher/entry tests are in `test_demo3_fixture_run_seal.py` and `_launcher.py`. 37-REVIEW-GAP.md measured many spellings (share, volume GUID, GLOBALROOT, 8.3, ADS, junction, symlink) and judged it "closed for the launcher and for the entry as called with a local root".
- CR37-C2 (launcher stamped `EMS_AUTHORITY` over a repository that did not hold the pin): `_citations_bound` and `_authority_bytes_bound` exist in the launcher and are called outside the `try`, so the refusal keeps `EMS_AUTHORITY_NOT_BOUND`. The gap reviewer judged it "closed for the launcher".
- **Refusal-path adequacy is reviewed by code review (37-REVIEW.md, 37-REVIEW-GAP.md), not independently proven by this verifier.** I read the code and confirmed that the checks and the tests exist; I did not probe forged repositories or alternative spellings.

### Disclosed, not closed (carried debt; each checked against the files)

- a. 37-REVIEW.md Warnings CR37-W1..W8 and Info CR37-I1..I10 are carried as debt, not fixed, except the CR37-W8 test gap, closed by 37-10. CR37-W1: `seal_document` has no location check, and `run_fixture` does not re-check before the write. CR37-W2: a package is sealed over an acquisition run that was refused. CR37-W5: the stamp-enforcing schema is read from a caller-supplied root. CR37-W7: the comparison builder would count a malformed-applicability stop as live_reachable (masked today because the expected count is 0; confirmed in the review text).
- b. CR37G-W1: the entry and launcher are Windows-only after 37-10 (the not-local rule accepts only a drive letter and a colon). The repository has workflows that run the suite on ubuntu-latest (37-REVIEW-GAP.md, 37-EXECUTION-RULINGS.md). Carried by the developer's instruction "fix W2 now, carry W1 as Windows-only".
- c. CR37G-W2's test `test_a_zero_file_index_at_a_walked_location_is_refused` (test_demo3_fixture_run_seal.py:1272) has NO observed failing run. Commit 14bb7dce1a says: "No RED was observed: the runtime denied the temporary source disarm and it was not attempted another way." The only mutation evidence is the reviewer's probe with a different stub (RED-OBSERVATIONS.md line 2007). I confirmed the test passes but cannot confirm it kills the mutant.
- d. CR37G-I1..I4 carried (37-REVIEW-GAP.md lines 134-188).
- e. CR37-C2 is closed for the launcher only. The certified git reader still honours replace refs for every other caller. One case is accepted and tested as byte-identical to the golden (`refs/replace/<pin>` over a commit holding the genuine bound blob; "Repository D" in the 37-10 summary produced the golden digest 94826fc0...).
- f. A not-local output is refused with OUTPUT_UNDER_PROTECTED_TREE, which misnames the reason (37-10-SUMMARY.md line 164). With the repository on a mapped or network drive, the Phase 37 suite and the launcher command are refused.
- g. Seven assembly refusal codes of 37-04 were shown load-bearing only by in-memory disarm legs inside passing tests, not by a red run. This is as stated to me; I did not re-derive the count from 37-04-SUMMARY.md.
- h. 37-07: the launcher's stdout ends in CRLF on Windows. The replay test admits exactly one carriage return of a final CRLF (`stdout_problems`, replay test lines 124-136, confirmed). The launcher was not changed.
- i. One Phase 37 regression reached the full suite and was repaired at phase close (5436f413a3, a real commit; 37-EXECUTION-RULINGS.md line 69): the seal tests rebound the `monkeypatch` fixture name and failed the v4.1 consumption-record sweep.
- j. The 37-09 executor amended one of its own unpushed commits once (37-09-SUMMARY.md line 94).
- k. `37-VALIDATION.md` is still `status: draft` with TBD task ids; the Nyquist validation step was not run in this phase.
- l. The gap plan's last three plan-checker warnings were applied by the planner and not re-checked by the plan-checker. I did not find the re-check on record, and I did not confirm the count of three.
- m. All three shards exceed the 3600 s re-sharding threshold (5005 s, 4443 s, 4519 s) and the shard manifest's recorded `collected` values (1985, 1443, 1567) are stale (37-SUITE-RUN.md lines 83-88). Both stay open with the developer.
- n. Under real EMS authority all 21 controls are refused at applicability (live_reachable 0 of 21; every real-authority row reads EMS_NOT_APPLICABLE_RULE_ABSENT). fixture_evaluable 16 depends on the test-only applicability seam. These are limitation code FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM, with the other three codes: REAL_REPLY_SHAPES_UNVERIFIED_079_013, SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075 and CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042.
- o. The observed figures were checked against the orchestrator's pre-registration, which was measured from Phase 36 code before any Phase 37 file existed. What that establishes: the 16/0 figures were fixed before the Phase 37 code could influence them, so they are not circular. What it does not establish: that the Phase 37 code is correct on refusal paths, that the fixtures are representative of real EMS replies, or anything about live behaviour. I did not read 37-ORCHESTRATOR-PREREGISTRATION.md line by line; this rests on the framing provided.

### Judgement on whether any carried item defeats a success criterion

None does. SC1 and SC2 are demonstrated by passing tests I ran. SC3 is demonstrated by the committed record. CR37-W7 is a latent miscounting rule for a case not present (expected live_reachable 0, observed 0 under the clean fixture). CR37G-W1 narrows where the commands work (Windows only) but does not defeat any SC in this repository's environment. The Windows-only limit and the CR37G-W2 test-adequacy gap are real, and the developer decides whether they hold into Phase 38.

### Behavioral Spot-Checks and Probes

The 55-test run above is the behavioral check. No probe scripts (`probe-*.sh`) are declared for this phase.

### Anti-Patterns

I did not run a repo-wide scan. I did not scan for TBD, FIXME and XXX markers in the two src modules and the test files. I recommend it be done at the next review, though the code reviewer found none flagged in 37-REVIEW.md. Mark this as not verified by me.

### Human Verification Required

None. Phase 37 has no human checkpoint, and none is created.

### Could Not Verify

- Refusal-path adequacy of CR37-C1 and CR37-C2 (see above).
- The red-run status of the CR37G-W2 test and of the seven 37-04 refusal codes.
- The full-suite figures (taken from 37-SUITE-RUN.md).
- The debt-marker scan, as above.
- Line-by-line reading of 37-01..37-09 plan must_haves: I verified the artifacts, key links and constraints stated in the task brief, and the SC and EVAL-04 evidence, but I did not enumerate each plan's frontmatter truths one by one.

---

_Verified: 2026-10-10_
_Verifier: Claude (gsd-verifier)_
