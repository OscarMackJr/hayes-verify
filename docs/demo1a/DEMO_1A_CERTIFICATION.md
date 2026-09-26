# DEMO-1A Certification

This record certifies the DEMO-1A build. It certifies the build, not any target's compliance: no target repository is named, evaluated or authorized by this record. What it certifies is the contracts, the approved supported-control profile, the fixture scenarios, the golden packages, the replay proof, the carried debt register and the enumerated known limitations, all as they stand at the measured commit. Every result this record references was produced from fixtures only, never from a live run (CLAUDE.md SS Scope). No aggregate score, grade or percentage appears anywhere in this record or its generated Markdown view.

Measured at commit `d82dc71cb8f202af75f6d0f0c7bf298ecf9e512a`.

## Supersedes

Certifying commit: `f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc`
Record blob: `c04c2bee21ea13ce853532ffe6af5542fbebf4fd`
Measurement commit: `92176e20b251c6accd0abc11fcc3060605eb6c4c`
Measurement blob: `6fdc060bf55676aa4534a537d9916ee5988e90a6`

This record supersedes, by record, the DEMO-1A package certified at f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc, which the developer accepted at CERT (27-CHECKPOINT-DEMO1B-GATE.md, ruling commit e92a5c7ad69653a36d3b977fa19e79033edbba5c). The reason is R27-01 (27-CLOSE-RULINGS.md): the certifying replay driver's CR-03 defect is fixed, and the certifying run is repeated at this record's own measured_at_commit, digesting the fixed file. This record does not state or assume that the CERT acceptance extends to it; whether it does is a separate question the developer will be asked (27-CLOSE-RULINGS.md's R27-01 scope note).

## Digest group: contracts

| Path | Blob | Canonical sha256 |
|---|---|---|
| schemas/demo1a_adoption_manifest.schema.json | e728730cffd12c6ed296ad2151da29d9eef13523 | 4fb1fd3b2c77193deab71f14c931daebcf4b33aa199ce3132c8f47e2a765b3d5 |
| schemas/demo1a_assessment_package.schema.json | 69c36b3897c896ef25916458295de6ff19b3086d | 826542fb50717991b874172efc7ac38db5fc7dad08d60110590ee487a15c8605 |
| schemas/demo1a_contract_defs.schema.json | 7797a652217444611e2de46cb4ceaff2c74a5daa | 3e4016f18fb9d78cf5fde8a9e8ee5a132d95b4188fb14eed850126faee568481 |
| schemas/demo1a_reconciliation_record.schema.json | 97e4a5353ec8367b4a64f0a5366c56f0801bff7e | 203aa3c65bfcae9c640da6fc6d9e9dd73701312960a8cd8711d1cfb40f1a4cb4 |
| schemas/demo1a_supported_control_profile.schema.json | 645b68a7bd7a1bec0f0e3628330494c998c0a95d | 50c651fba842112b1e02ce87e324b4ba847aff7779791fded928bc2a3e5f10f7 |
| schemas/demo1a_target_contract.schema.json | fc0c5dfa0b49570a11af1b35a7ca6724a634737a | 815f9b1fb371715bc295d8c7cbcd5a5439aa33a3362a66e1f372449ef499cd0f |
| src/hayes_verify/demo1a_contracts.py | 5b877e5f7f79ebfd2f4f28d243e0b2e1e338f109 | n/a |

## Digest group: approved_profile

| Path | Blob | Canonical sha256 |
|---|---|---|
| docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json | 8c0d2f42d55484840dd319eb26a5e16f5bfe578f | 347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74 |

## Digest group: fixture_scenarios

| Path | Blob | Canonical sha256 |
|---|---|---|
| tests/fixtures/demo1a/contracts/assessment_package.valid.json | f5c9642229c67febea43e74cfd7b9a1b2b5778be | a40a4c5839cf3d01ce296fba67443f486af0fa68420ba17f70e59d736a7847ff |
| tests/fixtures/demo1a/contracts/supported_control_profile.fixture_approved.json | 22d1f87b89f53e2bb3fbcf46485d47c9c7e62dae | 1093ba22f574233219af61eb09ccbe4ba2be288b991a678525a0d200247eecaa |
| tests/fixtures/demo1a/contracts/target_contract.valid.json | 23eae8e1fd5c9da6fb6e5801770596a8912f1177 | 2a6ba0678d902e77a93b50b98843f82d484b68c06050a59063f821fefd6df6bf |
| tests/fixtures/demo1a/platform/platform_response_ems_ctrl_022.json | bb01ae5f3467ba5941dd30c4be9a49823d20778f | 9c8f11b6de055d4bc2948130b52a95646c8cfd315b78e90ab290deac6146726f |
| tests/fixtures/demo1a/platform/platform_response_ems_ctrl_042.json | 6c31005fbab9c6b8780a68c3a9b872a021d880a2 | d6cffe77142162f977620990f13ebd1717f563bb2542860d2314ca0117baff0e |
| tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json | faa7f62433e74680ae4712d8eba57412e8b73ca2 | 4b8e0949f75046f3b5b8c6b8f0c0b7c2d78c4708cd5a9514a55d8301a35576ae |

## Digest group: golden_packages

| Path | Blob | Canonical sha256 |
|---|---|---|
| tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json | f5c9642229c67febea43e74cfd7b9a1b2b5778be | a40a4c5839cf3d01ce296fba67443f486af0fa68420ba17f70e59d736a7847ff |
| tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json | acc3e0b4498ab2e693eb96dff4624d8e459656f9 | b31a0b1b68f2c739c5c8bd0f292f2419049e19e79407906ba733172bc44cbc20 |
| tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json | 109a617368c40605eca4c21ef3d0b132fa8c7abd | 1793448e9ed4509191e41571d93fffc432b1e0b344a4d4e1a0f9116e4fc97aa8 |
| tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json | f27a5490ebdf4e86885c60adaeb1c192cd103faf | eda601d4edfaab9ada1833bacb26f88a99ad82f58c41e38cbec4f9412cbb6ba8 |

## Digest group: replay_proof

| Path | Blob | Canonical sha256 |
|---|---|---|
| src/hayes_verify/demo1a_run_entrypoint.py | dd555b563bc5ae64b1e3ad5b9ea6f6d3bc64320f | n/a |
| tests/test_demo1a_certification_replay.py | 4f88a9c416a244d5b96a8611999c2dc8faee238b | n/a |
| tests/test_demo1a_golden_package_sweep_coverage.py | eeecc4503895c05bf6be22b62b0e8058076ec1d8 | n/a |

## Digest group: debt_register_sources

| Path | Blob | Canonical sha256 |
|---|---|---|
| .planning/phases/25-deterministic-collectors-evaluators/deferred-items.md | 0b8b4111a0b060599e9e033f28df3984fe540a36 | n/a |
| .planning/phases/26-assessment-package-orchestration-entry-point/26-CLOSE-RULINGS.md | 34b7d9af7b43f7e3278ab0bf0235f37e61c3ee32 | n/a |
| .planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md | 25b8a27e026b037904e54a62b9482260320b7186 | n/a |
| docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json | 02f4fd3326bb41f5dbc27e124a85cfec7c9c4a34 | 5adb62b9130c3a50b1a7e70cbb4e5cb00b88f550c8309d0556f5bc3b137ccffa |

## Replay proof

Command: `./.venv/Scripts/python.exe tests/test_demo1a_certification_replay.py`

Measurement record: `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`

Scenarios:
- tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json
- tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json
- tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json

## Suite bar

v3.0 passed: 2481

v3.0 failed node ids:
- tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
- tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module

## Close-run failures

| Failure | DI | Node | Disposition | Reason | Evidence |
|---|---|---|---|---|---|
| DI-25-01a | DI-25-01 | tests/test_demo1a_demo0_byte_unchanged.py::test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob[generated/demo/demo_0_external_target_criteria.json] | FIXED_IN_PHASE_27 | pinned `-c core.autocrlf=true` on the working-blob `hash-object` read (D27-12); no weakening, judgement in design decision 2 | 27-01 Task 2 -- GREEN |
| DI-25-01b | DI-25-01 | tests/test_demo1a_demo0_byte_unchanged.py::test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact[generated/demo/demo_0_external_target_criteria.json] | FIXED_IN_PHASE_27 | pinned `-c core.autocrlf=true` on the Python-leg comparison's `hash-object` read (D27-12); no weakening, judgement in design decision 2 | 27-01 Task 2 -- GREEN |
| DI-25-02 | DI-25-02 | tests/test_demo1a_reconciliation.py::test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row | FIXED_IN_PHASE_27 | re-attributed: config drift, not Wave 2D content | 27-01 Task 2 -- GREEN |
| DI-26-04 | DI-26-04 | tests/test_demo1a_reconciliation.py::test_no_tracked_population_path_has_moved_since_the_measurement_commit | FIXED_IN_PHASE_27 | dated supersession record (D27-11), re-measured after the last .gitattributes edit (e492d4e979), superseding commit c237996abe39e005c0d4d686a07113ddf75cec84, moved_paths == ['.gitattributes'], Phase 20 record literals untouched | 27-03 Task 3 -- the supersession record, GREEN |
| DI-25-03a | DI-25-03 | tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line | FIXED_IN_PHASE_27 | three docstring citations reflowed onto two lines each (path, then name), leaving the pinned 16-member single-token carve-out set and the test itself unchanged | 27-02 Task 2 -- DI-25-03a reflowed, GREEN |
| DI-25-03b | DI-25-03 | tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree | UNFIXED_WITHIN_RULES | editing or moving `.claude/hooks/` is outside every Phase 27 file set (H6) and `guard.py` is the hook that enforces CLAUDE.md here; untracking the hooks changes the repository's governance tooling; admitting a second non-`scripts/` residual would relax an existing test and the developer-ruled accepted residual (`12-LINT-MEASUREMENT.md`, 2026-09-06) | 27-02 Task 1 -- DI-25-03 itemised, the v3.0 residual re-confirmed |
| DI-26-01 | DI-26-01 | tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries | V3_0_ACCEPTED_RESIDUAL | byte-for-byte the v3.0 D2 accepted residual (`19-CLOSE-MEASUREMENTS.md` SS K, run 2); a fix would re-open the developer's D2 acceptance, which this phase has no authority to do | 27-02 Task 1 -- DI-25-03 itemised, the v3.0 residual re-confirmed |
| DI-26-02 | DI-26-02 | tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module | V3_0_ACCEPTED_RESIDUAL | byte-for-byte the v3.0 D2 accepted residual (`19-CLOSE-MEASUREMENTS.md` SS K, run 2), a direct downstream consequence of DI-26-01's baseline check; a fix would re-open the developer's D2 acceptance, which this phase has no authority to do | 27-02 Task 1 -- DI-25-03 itemised, the v3.0 residual re-confirmed |

## Resolutions recorded outside Phase 27

### DI-25-03b

Phase 27 did not fix this failure within its rules, and its disposition stays UNFIXED_WITHIN_RULES as the ledger records it. The developer resolved it outside every Phase 27 file set by the three commits listed, as the developer's own ruling text at the gate records (27-CHECKPOINT-DEMO1B-GATE.md § UNFIXED-DI-25-03b). This entry records that resolution; it re-rules nothing.

## Debt register

| DI | Title | Disposition | Close-run failures | Citation |
|---|---|---|---|---|
| DI-25-01 | two `demo_0_external_target_criteria.json` byte-unchanged failures | FIXED_IN_PHASE_27 | DI-25-01a, DI-25-01b | .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md |
| DI-25-02 | one `dependency_supply_chain_batch_registry.json` untracked-row hash mismatch | FIXED_IN_PHASE_27 | DI-25-02 | .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md |
| DI-25-03 | `.claude/hooks/guard.py` and `sweep.py` are ungated and outside `scripts/` | UNFIXED_WITHIN_RULES | DI-25-03a, DI-25-03b | .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md |
| DI-25-04 | `_usable_records` does not de-duplicate by `evidence_record_id` (review WR-02) | CARRIED_OPEN_BY_RULING | none | .planning/phases/25-deterministic-collectors-evaluators/deferred-items.md |
| DI-25-05 | an `EVIDENCE_MISSING` result can carry non-empty `evidence_citations` (review IN-02) | CARRIED_OPEN_DISCLOSED | none | .planning/phases/25-deterministic-collectors-evaluators/deferred-items.md |
| DI-26-01 | `14-14-SUMMARY.md` hides two real Markdown headings from the checkpoint fence mask | V3_0_ACCEPTED_RESIDUAL | DI-26-01 | .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md |
| DI-26-02 | the mutation-kill harness reports the Phase 14 checkpoint module's baseline as non-green | V3_0_ACCEPTED_RESIDUAL | DI-26-02 | .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md |
| DI-26-03 | a stale cardinality enumeration in `demo1a_profile_ancestry.py`'s own module docstring | FIXED_IN_PHASE_27 | none | .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md |
| DI-26-04 | `.gitattributes`' required edit moves a RECON-01/02 population path past its pinned measurement | FIXED_IN_PHASE_27 | DI-26-04 | .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md |
| DI-26-05 | two threat rows cite a check by a name or scope that does not resolve | CARRIED_OPEN_DISCLOSED | none | .planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md |
| DI-26-06 | the two `test_demo0_terminal_determinism` failures are a pre-existing timeout margin, not a Phase 26 regression | CARRIED_OPEN_DISCLOSED | none | .planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md |
| DI-26-07 | platform recorded-response evidence records carry the contracted commit's committer instant -- an orchestrator decision, not a developer ruling | DEVELOPER_ACCEPTED | none | .planning/phases/26-assessment-package-orchestration-entry-point/26-CLOSE-RULINGS.md |
| DI-26-08 | T-26-12 cites a test that plan 26-08 removed and replaced | CARRIED_OPEN_DISCLOSED | none | .planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md |
| DI-26-09 | items carried open at close by developer ruling R26-04 ("Carry as disclosed (Recommended)") | CARRIED_OPEN_BY_RULING | none | .planning/phases/26-assessment-package-orchestration-entry-point/26-CLOSE-RULINGS.md |
| DI-26-10 | items carried open by developer ruling R26-06 ("Carry as disclosed (Recommended)") | CARRIED_OPEN_BY_RULING | none | .planning/phases/26-assessment-package-orchestration-entry-point/26-CLOSE-RULINGS.md |

## Known limitations

1. **KL-RESULT-02-UNREACHABLE** -- RESULT-02 requires the schema to reject any evaluated PASS or FAIL that cites zero evidence records. Every control result this milestone's fixture-only runs have ever produced is UNSUPPORTED (see KL-ALL-CONTROLS-UNSUPPORTED-IN-THE-FIXTURE-GOLDEN): no PASS or FAIL outcome has been produced for RESULT-02's rejection to fire against, so the rule is proven only by direct schema negative-control testing, never by a real run's own output. RESULT-02 is structurally unreachable within this milestone's scope.
   - `tests/test_demo1a_result_rules.py::test_an_evaluated_pass_citing_zero_evidence_records_is_rejected`
2. **KL-DEMO0-ZERO-OF-EIGHTY** -- DEMO-0 measured 0 of 80 controls demo-eligible against the origin/main reconciliation baseline, recorded as demo_eligible_count: 0.
   - `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json`
3. **KL-FIXTURE-ONLY** -- Every result this certification references, including the replay proof's own fresh run, was produced from fixture repositories only. No live run, live evidence acquisition, GitHub App use, workflow dispatch, push, merge or binding activation is authorized in this milestone.
   - `CLAUDE.md` -- ## Scope
4. **KL-ALL-CONTROLS-UNSUPPORTED-IN-THE-FIXTURE-GOLDEN** -- In the fixture-repository-run golden package, all 21 controls of the approved profile resolve UNSUPPORTED: per_state_counts.UNSUPPORTED is 21, and every other outcome key is 0.
   - `tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json`
5. **KL-FOUR-CLASSES-WITHOUT-ACQUISITION** -- The approved profile names six evidence-source classes across its 21 controls (repository 15, platform 2, service 1, organizational 1, application 1, EMS 1), but only two classes -- repository and platform -- have an acquisition provider. The other four (service, organizational, application, EMS) resolve UNSUPPORTED unconditionally today, with no acquisition path implemented (ACQUIRE-01).
   - `src/hayes_verify/demo1a_repository_evidence_provider.py`
   - `src/hayes_verify/demo1a_platform_evidence_provider.py`
6. **KL-LIVE-REACHABILITY-UNVERIFIED** -- Whether a read-only GitHub API run could actually reach EMS_REPOSITORY_EVIDENCE or EMS_PLATFORM_EVIDENCE in practice is not verified against GitHub's own API documentation or against the EMS-side control definitions, which are out of scope to inspect (assumptions A2/A3).
   - `.planning/phases/27-certification-the-closing-review-gate/27-RESEARCH.md` -- ## Evidence-class reachability (D27-05)
7. **KL-NO-AGGREGATE-SCORE** -- No contract schema declares, and no package may carry, an aggregate score, grade, rating or percentage property; the ban is enforced by schema and by a named negative control.
   - `tests/test_demo1a_result_rules.py::test_the_score_property_ban_fires_on_a_planted_property`
8. **KL-LOCAL-AUTOCRLF-DRIFT** -- DI-25-01's root cause -- when and why this worktree's local core.autocrlf became false, overriding the system-wide true this milestone's tests were written under -- is undetermined from the written record; only the drift itself, and its measured consequence, are recorded.
   - `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` -- measured by the planner 2026-09-25 at HEAD `a7e177e9d7`
9. **KL-DI-25-04** -- `_usable_records` does not de-duplicate by evidence_record_id; two literal-duplicate records could clear the evidence-minimum count while the citations collapse to one id. Deferred by developer ruling 2026-09-23 after no live path to it was demonstrated.
   - `.planning/phases/25-deterministic-collectors-evaluators/deferred-items.md` -- ## DI-25-04: `_usable_records` does not de-duplicate by `evidence_record_id` (review WR-02)
10. **KL-DI-25-05** -- An EVIDENCE_MISSING result can carry non-empty evidence_citations when a bundle mixes usable and unusable records. This is a design question, not a proven defect, and its carry-open is an orchestrator decision under the developer's standing 2026-09-17 ruling, not a developer ruling on this specific item.
   - `.planning/phases/25-deterministic-collectors-evaluators/deferred-items.md` -- ## DI-25-05: an `EVIDENCE_MISSING` result can carry non-empty `evidence_citations` (review IN-02)
11. **KL-DI-26-06** -- The two test_demo0_terminal_determinism failures observed in the Phase 26 close run are a pre-existing timeout margin (the build already sat 1.4s under the 180s budget before any Phase 26 commit), not a Phase 26 regression, and are carried open to the test's owner.
   - `.planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md` -- ## DI-26-06: the two `test_demo0_terminal_determinism` failures are a pre-existing timeout margin, not a Phase 26 regression
12. **KL-DI-26-07** -- Platform recorded-response evidence records carry the contracted commit's committer instant as their recorded_at_utc, an orchestrator decision that the developer has since accepted (R26-01, 'Accept commit instant').
   - `.planning/phases/26-assessment-package-orchestration-entry-point/26-CLOSE-RULINGS.md` -- ## R26-01: DI-26-07, the platform evidence instant
13. **KL-DI-26-09** -- Several Phase 26 review findings (WR-10, IN-01, IN-03, T-26-110's citation shape, and the caller-controlled registry/ems_repository_root parameters) are carried open by developer ruling R26-04, 'Carry as disclosed'.
   - `.planning/phases/26-assessment-package-orchestration-entry-point/26-CLOSE-RULINGS.md` -- ## R26-04: items carried open at close
14. **KL-DI-26-10** -- Three further items R26-04 did not name -- the goldens' pinned-commit/run-clock time coincidence, the T-26-01/T-26-02 citation shape, and 26-12-SUMMARY's missing DI-26-07 note -- are carried open by developer ruling R26-06, 'Carry as disclosed'.
   - `.planning/phases/26-assessment-package-orchestration-entry-point/26-CLOSE-RULINGS.md` -- ## R26-06: three items R26-04 did not name
15. **KL-UNFIXED-DI-25-03b** -- DI-25-03b is unfixed within the rules: editing or moving `.claude/hooks/` is outside every Phase 27 file set (H6) and `guard.py` is the hook that enforces CLAUDE.md here; untracking the hooks changes the repository's governance tooling; admitting a second non-`scripts/` residual would relax an existing test and the developer-ruled accepted residual (`12-LINT-MEASUREMENT.md`, 2026-09-06). It was later resolved outside every Phase 27 file set by the developer's commits 8e99dd42f6, 95e2d99b2f, 074858bff6, as the developer's ruling text at the gate records; see this record's resolution entry.
   - `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` -- 27-02 Task 1 -- DI-25-03 itemised, the v3.0 residual re-confirmed
   - `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` -- UNFIXED-DI-25-03b

This Markdown view is generated from `docs/demo1a/DEMO_1A_CERTIFICATION.json`, the source of truth.
