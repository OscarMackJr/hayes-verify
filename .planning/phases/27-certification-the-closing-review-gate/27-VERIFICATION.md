---
phase: 27-certification-the-closing-review-gate
verified: 2026-09-27T12:38:40Z
verified_at_head: 1495159a4a
status: passed
score: 3/3 success criteria verified (1 of them by recorded developer ruling R27-05)
overrides_applied: 1
overrides:
  - must_have: "A full-suite measurement shows the suite no smaller and no less green than the v3.0 close (19-13 run 2: 2481 passed, with only the two D2 accepted-residual failures)"
    reason: "The certifying run read `3 failed, 4041 passed, 1 skipped`; the third failure is the MEASUREMENT-RECORD-PENDING window test the developer allowed under R27-03 (1), and the record states failures_only_the_two_d2_residuals: false. The developer ruled CERTIFY-03 met under R27-03 (R27-05). This entry records that existing ruling; the verifier did not author or re-rule it."
    accepted_by: "developer -- 27-CLOSE-RULINGS.md R27-05, option selected verbatim \"Met under R27-03\", committed alone at ef11e50910"
    accepted_at: "2026-09-27"
---

# Phase 27: Certification & the Closing Review Gate -- Verification Report

**Phase Goal:** A DEMO-1A certification package records the verified build, a review-gate packet
names every decision the developer must rule on to open DEMO-1B, and v4.0 stops at that human review
gate -- reached and not performed until the developer rules, never agent-approved.
**Verified:** 2026-09-27T12:38:40Z, at HEAD 1495159a4a
**Status:** passed
**Re-verification:** No -- initial verification (no prior 27-VERIFICATION.md existed)

## Goal Achievement

### Observable Truths

| # | Truth (ROADMAP success criterion) | Status | Evidence |
|---|-----------------------------------|--------|----------|
| 1 | A DEMO-1A certification package records the verified build: the contracts, the approved profile, the fixture scenarios, the golden packages, the replay proof, the carried debt and the known limitations | VERIFIED | `docs/demo1a/DEMO_1A_CERTIFICATION.json` (last changed at 11fbac04aa, blob `6c51f987...`) carries `groups` contracts (7), approved_profile (1), fixture_scenarios (6), golden_packages (4), replay_proof (3), debt_register_sources (4), each entry with `git_blob` and (JSON) `canonical_json_sha256`; `debt_register` (15 DI entries with dispositions); `known_limitations` (15); `replay_proof` command and 3 scenarios; `supersedes` records the f8d913d32d package; `not_a_compliance_claim: true`. Digests re-checked against HEAD by `test_every_digest_matches_the_committed_blob_at_head` and the drift control `test_the_digest_check_fires_on_a_drifted_or_dropped_entry`; generated view by `test_the_markdown_view_is_generated_from_the_record` (all passed in this run). DI-25-03b stays `UNFIXED_WITHIN_RULES` with a `resolution` entry citing the developer's commits and gate ruling, consistent with R27-02's question text. CERT acceptance (e92a5c7ad6) extended to this package by R27-02 (dda9140d23). |
| 2 | A review-gate packet names every decision needed to open DEMO-1B (target, SHA, owner approval, profile, evidence-source classes, single-use authorization, CLAUDE.md amendment); agents prepare it and do not rule; the gate is recorded as reached and not performed until the developer rules; never auto-approved | VERIFIED | `27-REVIEW-PACKET.md` (single commit 2cdebf0c93) opens "Prepared by an agent. It rules on nothing." and carries sections TARGET, SHA, OWNER, PROFILE, CLASSES, AUTHZ, SCOPE plus CERT, P23-5/6A/6B/7, UNFIXED-DI-25-03b. `27-CHECKPOINT-DEMO1B-GATE.md` was committed as a skeleton at 6447215ef0; the ruling commit e92a5c7ad6 removed exactly 13 `NOT YET RULED`, 13+13 `NOT YET ASKED` and 1 `NOT YET DERIVED` lines and nothing else, and touched no other file. `git diff --quiet e92a5c7ad6 HEAD` on the record exits 0 and the working tree matches HEAD. 27-09-PLAN is `autonomous: false` with `<task type="checkpoint:human-verify" gate="blocking">` and names `workflow.auto_advance` as non-overriding. Integrity tests `test_no_recorded_ruling_has_been_unrecorded_or_altered_since_the_ruling_commit`, `test_the_derivation_table_equals_derive_dispositions_over_the_record`, `test_the_packet_and_its_source_measurement_are_unchanged_since_the_ruling` and their tamper controls passed. The rulings were not re-ruled or re-assessed by this verifier. |
| 3 | A full-suite measurement no smaller and no less green than the v3.0 close (2481 passed, only the two D2 residual failures); a written record that no existing test was relaxed or deleted, no DEMO-0 artifact changed, `pyproject.toml` byte-unchanged | PASSED (override: developer ruling R27-05) | `DEMO_1A_CERTIFYING_MEASUREMENT.json`: `3 failed, 4041 passed, 1 skipped` (4041 >= 2481, `passed_not_smaller: true`); failures DI-26-01, DI-26-02 (the v3.0 D2 residuals) and the R27-03 (1) MEASUREMENT-RECORD-PENDING window test, recorded honestly as `failures_only_the_two_d2_residuals: false`. The window test passes now (in this run), so the window is closed. The developer ruled "Met under R27-03" (R27-05, ef11e50910). Written record: `tests_modified_since_phase_start` lists 4 files, matching `git diff --diff-filter=M 860f6aa110 HEAD -- tests/` exactly; `--diff-filter=DR` returns nothing (no test deleted or renamed); `git diff 860f6aa110 HEAD -- pyproject.toml CLAUDE.md` is empty (pyproject last changed in Phase 12, 53968590bc); no `generated/demo` path is in the phase diff, and `tests/test_demo1a_demo0_byte_unchanged.py` reads 58 passed. |

**Score:** 3/3 (one by recorded developer ruling)

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `docs/demo1a/DEMO_1A_CERTIFICATION.json` | The certification record | VERIFIED | 528 lines; 6 digest groups, debt register, known limitations, replay proof, supersession; working tree matches HEAD |
| `docs/demo1a/DEMO_1A_CERTIFICATION.md` | Generated view | VERIFIED | Generation and edit-detection tests passed |
| `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` | Certifying measurement | VERIFIED | `certifying_commit` 11fbac04aa equals `git log -1 -- DEMO_1A_CERTIFICATION.json`; `certification_record_blob` equals `git rev-parse HEAD:` of the record |
| `docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json` | Dated RECON supersession (DI-26-04, D27-11 / R26-03) | VERIFIED | Consumed by `test_no_tracked_population_path_has_moved_since_the_measurement_commit` |
| `tests/test_demo1a_certification_replay.py` | Certifying replay driver, fail-closed `main()` (R27-01) | VERIFIED | Negative controls below |
| `tests/test_demo1a_certification_gate_record.py` | Gate record, measurement and packet checks | VERIFIED | Negative controls below |
| `tests/test_demo1a_certification.py`, `tests/test_demo1a_phase27_governance.py` | Certification and governance checks | VERIFIED | Passed in this run |
| `27-REVIEW-PACKET.md`, `27-CHECKPOINT-DEMO1B-GATE.md`, `27-CLOSE-RULINGS.md` | Packet, gate record, close rulings | VERIFIED | Integrity as in Truth 2 and Ruling-record integrity below |

### Ruling-Record Integrity (verified as recorded, never re-ruled)

| Record | Check | Result |
|--------|-------|--------|
| `27-CHECKPOINT-DEMO1B-GATE.md` | unchanged since e92a5c7ad6; ruling commit alone; only placeholder lines removed | holds |
| `27-CLOSE-RULINGS.md` R27-01 a99c8a6c65, R27-03 e5295bebda, R27-04 07efa48c31, R27-02 dda9140d23, R27-05 ef11e50910 | each commit touches only this file; each is additions only (32/17/24/20/14 lines added, 0 removed) | holds |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| Measurement `certifying_commit` | Certification's last-changed commit | `_certification_last_commit()` in `_measurement_problems` | WIRED (0 problems on committed record) |
| Measurement | Committed ledger | `_strict_ledger_binding_problems` | WIRED (0 on committed record) |
| Measurement | Pre-registered prediction at 4e5478e136 | `_prediction_outcome_problems` | WIRED (0 on committed; fires on an omission) |
| Gate record | Packet questions and options | `_offered_and_selected_problems`, `_packet_fidelity_problems` | WIRED (tests passed) |
| Replay `main()` | Repository-local `hayes_verify` | `_hayes_verify_origin_in_repository()` before any replay | WIRED (negative control) |

### Behavioral Spot-Checks and Negative Controls (in memory, nothing written to the repo)

| Behavior | Result | Status |
|----------|--------|--------|
| Replay `main()` with `hayes_verify.__file__` pointing to the sibling worktree | exit 2; the faked replay was never called | PASS |
| `main()` over a faked record: empty scenarios with `all_reproduce: true` / one scenario not sealed / one not reproducing / record claims origin false / `all_reproduce: false` | exit 1 in all five | PASS |
| `main()` positive control (one sealed, reproducing scenario) | exit 0 | PASS |
| `_measurement_problems` + `_classification_label_problems` over the committed measurement | 0 / 0 | PASS |
| Plant an unattributed 4th failure with consistent counts | 2 problems | PASS |
| Launder it as MEASUREMENT-RECORD-PENDING | 4 + 1 label problem (not the pinned node; no predicted line) | PASS |
| Launder it as `DI-26-01` | 2 problems (not a disclosed non-fixed node) | PASS |
| `passed` inflated against the summary line / `failures_only_the_two_d2_residuals` flipped to true | 1 problem each | PASS |
| Omit the window failure and rewrite the summary to `2 failed` consistently | `_measurement_problems` 0 (by design; it trusts the summary line); `_prediction_outcome_problems` 3 (expected failure did not occur; summary and failed count diverge from the prediction) | PASS (caught by the prediction binding) |

### Targeted Test Runs (one background process at a time, output outside the repo)

| Run | Result |
|-----|--------|
| `./.venv/Scripts/python.exe -m pytest tests/test_demo1a_certification_gate_record.py tests/test_demo1a_certification.py tests/test_demo1a_certification_replay.py tests/test_demo1a_phase27_governance.py tests/test_lint_line_length_regression.py -p no:cacheprovider -q -rA` | `112 passed in 66.52s`, EXIT=0 |
| `./.venv/Scripts/python.exe -m pytest tests/test_demo1a_demo0_byte_unchanged.py -p no:cacheprovider -q` | `58 passed in 34.66s`, EXIT=0 |

The full suite was not run (per instructions). CERTIFY-03's figure is the recorded certifying run.

### Probe Execution

No `scripts/*/tests/probe-*.sh` probe is declared by any Phase 27 plan. SKIPPED.

### Requirements Coverage

| Requirement | Source Plans | Status | Evidence |
|-------------|--------------|--------|----------|
| CERTIFY-01 | 27-03, 04, 05, 06, 09, 12, 13, 14, 16, 17 | SATISFIED | Truth 1 |
| CERTIFY-02 | 27-07, 08, 09, 11, 17 | SATISFIED | Truth 2 |
| CERTIFY-03 | 27-01, 02, 03, 04, 06, 07, 10, 12, 13, 15, 16, 18, 19, 20 | SATISFIED (developer ruling R27-05) | Truth 3 |

All 20 plans declare only CERTIFY-01..03. REQUIREMENTS.md maps exactly these three to Phase 27. No orphaned requirement. The boxes were ticked by hand at 1495159a4a with derivations in that commit's message.

### Anti-Patterns Found

| File | Pattern | Severity | Impact |
|------|---------|----------|--------|
| Phase 27 test files and docs/demo1a records | TBD / FIXME / XXX / TODO / HACK / PLACEHOLDER | none found | -- |
| `DEMO_1A_CERTIFYING_MEASUREMENT.json` `tests_modified_since_phase_start` (reconciliation entry) | The statement says the moved-path test "still asserts both the original leg and the new superseding-commit leg". The original line `head_blobs.get(path) == row["branch_blob"]` is now `superseded_blobs.get(path) == row["branch_blob"]` (the measurement commit's tree), with HEAD compared against the supersession record instead | Info | Re-targeted, not preserved literally. The re-target is the dated-supersession remedy the developer confirmed in R26-03 and selected in D27-11, so it is not a relaxation outside a ruling. The wording is imprecise, not false in effect |
| `27-REVIEW-PACKET.md` line 3 | "which today records every item as NOT YET ASKED and NOT YET RULED" | Info | True when written. The packet is byte-frozen at the ruling commit by R27-03 (2), so the stale sentence is expected |
| `.planning/ROADMAP.md` Phase 27 | Lists 19 plans (27-01..27-19) and the progress row reads `19/19 | In Progress`. 27-20 is absent | Info | Tracking lag for the phase close, not a success-criterion gap. The orchestrator's close should add 27-20 |

### Carried, Disclosed Debt (not gaps)

GC3-IN-01..03; GC2-WR-03 (flagged for the developer); GC2-IN-01..03; GC-IN-01, GC-IN-03..08; round-1 IN-01..05 and IN-07; the WR-09 clean-run half; the ambient WR-08 test; security W-2 and W-3. None breaks a success criterion as verified above. Round 4 (27-REVIEW-GAPCLOSURE-3.md) records `critical: 0`. 27-SECURITY.md records 147/147 closed, `status: secured`.

### Human Verification Required

None outstanding for the success criteria. The phase's one blocking human checkpoint was performed by the developer (e92a5c7ad6), and every later question went to the developer as R27-01..R27-05. Items the rulings leave open belong to v4.1, not to this phase's criteria: the P23-5 recipient was never given, and AUTHZ binding is under D27-09.

### Gaps Summary

No gaps. All three criteria hold in the codebase and the committed records. The refusal paths of the replay driver and the measurement checks fire under in-memory negative controls. CERTIFY-03's literal "only the two D2 residual failures" clause is not met by the recorded run (3 failures). It passes only through the developer's recorded ruling R27-05 ("Met under R27-03"). This report records that ruling and does not author it.

---

_Verified: 2026-09-27T12:38:40Z_
_Verifier: Claude (gsd-verifier)_
