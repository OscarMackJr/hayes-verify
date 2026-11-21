# Phase 59 -- EPIN-01 copy record

Written by script by the orchestrator (plan 59-04 Task 4). It rules on nothing.

## Disclosures

- The developer's own commands wrote their output into the files below, which this record embeds by script: the text is LF-normalised and each raw file's digest is kept. No output text passed through model text. That the developer, not the orchestrator, wrote the files is not technically proven (T-59-44).
- Run path, one line per checkpoint task, as the developer ran it:
  - `T1b run_path: !`
  - `T2 run_path: !`
  - `T3 run_path: !`
- Each run path was read from the developer's own `!` input, which the harness showed as a Bash command. In T2, commands 2 and 3 were sent in one `!` input. In T3, a first attempt was cut off mid-path, and Bash rejected it with a syntax error. It wrote nothing (the empty `docs/ems_v2/`, the absent `cp2-copy.txt` and an unchanged porcelain were measured), and the developer then re-ran the full line.
- The authority bytes were written by cmd redirection and are checked by blob id. They never passed through model text.
- The fetch may have moved remote-tracking refs and tags in the EMS clone. DEMO-0 tests, which are outside EREG-01, read them.
- The ls-tree listed four candidate files. The developer first named `registry/archive_assessment_applicability_authority.json`. Its blob is the v1 authority Hayes already binds at 62a8955, so the orchestrator asked again, and the developer named `registry/archive_assessment_applicability_authority_v2.json`. Both answers are reproduced verbatim below.

## Developer outputs

### cp1-fetch.txt

cp1-fetch.txt bytes: 123 sha256: c3f802cf3b9c7bdb761cde642fde9f000963b221553ea390996695da7cd40ce6 bom: no crlf: 0 lf: 2

```
From https://github.com/OscarMackJr/ems
 * branch            feature/ems-aa3-archive-applicability-authority -> FETCH_HEAD
```

### cp1-cattype.txt

cp1-cattype.txt bytes: 7 sha256: 50836eee574ecff79dea3b4fd40673d7d000f7a5f177d8a6a3000b59c78383b8 bom: no crlf: 0 lf: 1

```
commit
```

### cp1-probe.txt

cp1-probe.txt bytes: 126 sha256: f999bb3f7669677152416845d9d4d74cf355d5a3f4c4cbe92c7422472821939f bom: no crlf: 3 lf: 3

```
Microsoft Windows [Version 10.0.26200.9711]
(c) Microsoft Corporation. All rights reserved.

C:\temp\standars\hayes-verify>
```

### cp1-lstree.txt

cp1-lstree.txt bytes: 8883 sha256: 51d40a61aa8bc7729348abb80934448de4d50077550342b4b2a3a9b39fc87097 bom: no crlf: 0 lf: 88

```
100644 blob a882f2107f1f555af73dd238b162ac90797f36d0	registry/adjudication_rules.json
100644 blob 1aedd53e51278f031adf69710dcd89ac17236716	registry/ai_governance_evidence_admissibility_policy.json
100644 blob af26aed93c2508071a2c74bafb1b9f12ad003644	registry/ai_governance_gap_remediation_spec.json
100644 blob e242de5a12a5674490bf2d0558b399c1a2a2c4c5	registry/applicability_profiles.yaml
100644 blob 26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b	registry/archive_assessment_applicability_authority.json
100644 blob e8637ed0aa94f616be1edcb96edb65a4d5a6843e	registry/archive_assessment_applicability_authority_v2.json
100644 blob f9324a2f9665981654179c460913a1e071a3e0b1	registry/archive_assessment_applicability_authority_v2_publication_record.json
100644 blob 27c7a139bd906e594fa24ad0913c40f3dc3dfdbb	registry/archive_assessment_applicability_authority_v2_signoff.json
100644 blob abfe68732eb7d0566331a036272d69164e61b1c7	registry/archive_assessment_demo3_w1_req_001_notice_2_0_2.json
100644 blob c93209fec0960fef05fb16e30d610428e1a2058d	registry/archive_assessment_demo3_w1_req_001_reply.json
100644 blob b42b3f1ecc1869d1d32003aa1f5a2cbaca6f0be7	registry/archive_assessment_governance_answers.json
100644 blob 4ef2ceefda66fb4b8ff7c3b6437b515a751644f0	registry/archive_assessment_governance_decisions.json
100644 blob 27c235a9cccdfab62d6bb05446fc925be1e0482b	registry/archive_assessment_governance_wording_approval.json
100644 blob fb55535b6f17e2c4c3a2cd23dddbd39cd0355458	registry/archive_assessment_not_applicable_rule_proposals.json
100644 blob 43c90dc6948651ed13acd6f13506d4113b77c3c5	registry/archive_assessment_rule_proposals_drafting_record.json
100644 blob ecb02abded93a1f8a162c986b0b14751982e94c3	registry/authoritative_scope_overrides.json
100644 blob 79a36029040be42f8ec9decd8c49ab8a54e9b48b	registry/automated_scope_review_model.json
100644 blob 941ab0e74f81ce8669a365282f1e8d207d6e2870	registry/collector_acceptance.json
100644 blob 03c9faa44af37860fe268a74bcb4468e8bfd34c4	registry/control_catalog.yaml
100644 blob 183fe4b311df5393f41f23c96093d6965da89181	registry/control_definition_recovery_config.json
100644 blob 9e896688c58eedd9930f1f5a11acc48d14458934	registry/control_scope_registry.yaml
100644 blob ff1bddab5629a91c343bb07931854945a7b4a0fa	registry/control_scope_taxonomy.yaml
100644 blob 8f05333ada8dd5e39880325914995a86a08b36a7	registry/ctrl010_acceptance_promotion_spec.json
100644 blob df4f5c77830eac7a05aa13453df9861686315baa	registry/ctrl010_baseline_spec.json
100644 blob 45da2bfa400aa3f74cb7388ba2ebc299b8c77a95	registry/ctrl018_post_remediation_spec.json
100644 blob e460febf4ecef0fb96b8ade22346b923de58c36a	registry/evaluation_waves.yaml
100644 blob a2cd005bcad86d62a2ea97e230654f789350c6c4	registry/evidence_authority_registry.yaml
100644 blob f100402aabe7f9156a06753160e2b6923250e1d5	registry/evidence_source_policy.json
100644 blob 842c430aa863542291fcb44208b1c31c1f8a974d	registry/github_control_mapping.yaml
100644 blob b5044916d4436935ad77f494d13a319deac99cf8	registry/higher_scope_collector_families.json
100644 blob 339802910de75f580fe12057daeff98660f7ab20	registry/higher_scope_evidence_discovery_config.json
100644 blob 11878f0647a306a2421b8b158caf4c0a59517df8	registry/hs_continuous_compliance_spec.json
100644 blob a368e3cceec3f25c1f60e4a23057f8218eba5a1a	registry/hs_document_control_spec.json
100644 blob 95eb529162e2c4d4f9eb59eff7eecbf9e9c38d50	registry/hs_evidence_integrity_release_spec.json
100644 blob 20754c2cb2d1ea952282519cfe7708000cb17d57	registry/hs_management_review_spec.json
100644 blob a89abcca58c30ac9d6d884515588f7fd6547393b	registry/hs_security_data_governance_spec.json
100644 blob 2ad8bf99d3d42029ba1d3ecd1d538fc10135eb39	registry/inheritance_policy.yaml
100644 blob 7caa0d968d632ca11b1461edf74d97c742f8ddd2	registry/policy_applicability.yaml
100644 blob 66de934d9f57846e58aedf9f635326c7b69585b2	registry/policy_decisions.json
100644 blob fdf8c1e5bbfc618dd2ef341e55362381e992ce06	registry/release_baselines/wave2c_baseline_registration.json
100644 blob d5b0191d4bace9940cc7a047195de14270fb63ea	registry/release_baselines/wave2d_batch_BATCH-20260814T025624.670836Z.json
100644 blob b8dba3c67832205015a7785042abd398c589421e	registry/release_baselines/wave2d_pilot_ctrl009_repo001_baseline.json
100644 blob d5b02baa9887a056d9f7f39f0100856911ae1422	registry/release_baselines/wave2d_pilot_ctrl010_repo001_baseline.json
100644 blob 52d551a5841cf7905ab30971cee804ac7a4884b3	registry/release_baselines/wave2d_pilot_ctrl018_repo001_fail_to_pass_transition.json
100644 blob b2bbc2923efee0c0049bb31cf03afb468dee0937	registry/release_baselines/wave2d_pilot_ctrl018_repo001_post_remediation_baseline.json
100644 blob 7b4af35c0c40bfcfd889212c3d271a0e11db4310	registry/repository_applicability_overrides.yaml
100644 blob 92c3b0cc89cfc1f0dcfae0f1d8ea0619ce10d256	registry/repository_health_rollup.yaml
100644 blob ddfa442adb60d8ff3218815d872471f0f081182e	registry/repository_overrides.yaml
100644 blob 849243ea6657ccc617227c762a2e9429266323d0	registry/repository_registry.yaml
100644 blob a48a325f10b222a516c4d02643ca93373aa8951d	registry/repository_template_baseline.yaml
100644 blob 0fcfa2d146da7c6a8825dfb211e4f74ef6d65fc5	registry/scope_adjudication_config.json
100644 blob 3bb2f42ba9730f188d41ee8b63211532ddc7d31d	registry/security_data_governance_admissibility_policy.json
100644 blob b34f859241cbd041fc13ec5572202564cdbe1e02	registry/wave1_closeout_config.json
100644 blob 1459c129ee3d65879b8cd4e77ddfb85c8cfbfb52	registry/wave1_evidence_strategies.yaml
100644 blob 07ebf5674e2bd8d87037c76eca619502937a715a	registry/wave2c1_ctrl072_spec.json
100644 blob 16525cce2e8ce6fa8d50e58406c028ec95b19edd	registry/wave2c1a_document_generation_spec.json
100644 blob 5e54bca7cec0f0fb293f0973546a47dce64fa8b7	registry/wave2c1b_ctrl072_reconciliation_spec.json
100644 blob e366819b45170cfb75e2261a11f659988bcfda82	registry/wave2c1c_ctrl072_promotion_spec.json
100644 blob 0fd06c779d767503a234773ce7c64ec10869063a	registry/wave2c2_ai_governance_spec.json
100644 blob c88982d8614771b1353a62f56b562e2d1cfab04b	registry/wave2c2a_ai_governance_capture_spec.json
100644 blob dbd9cb731d7c09305dbd90765415c368828445df	registry/wave2c2b_ai_governance_promotion_spec.json
100644 blob 4141bcad5619248b3af2d70197f171ded2cc76bb	registry/wave2c3_data_governance_spec.json
100644 blob 29ab8ccc9008207ff828cf17e181303f5bc0b3ae	registry/wave2c3a_data_governance_promotion_spec.json
100644 blob fd414ec2f814c0f75ed1b4ea4000cf31863643aa	registry/wave2c4_annual_review_closeout_spec.json
100644 blob c34120e894f7fd8e1ad1c2abc0224ce984cadd8d	registry/wave2c_baseline_persistence_spec.json
100644 blob 25066b6702e04715ed243f9d276d1aa4c656f537	registry/wave2c_branch_finalization_spec.json
100644 blob 256ee35acb28c0f4fb58e983b8776a91fc983d8f	registry/wave2c_post_closeout_release_spec.json
100644 blob 24de1047ffea287be2e2d79e5d20b1f8fc9406c1	registry/wave2c_post_release_archive_spec.json
100644 blob a2aee66a610c7ac7a1902e11647e6722c5f35320	registry/wave2c_remediation_intake_spec.json
100644 blob 987570228700a3ae9eb9d627fb026f425dce8c86	registry/wave2d/applicability_decisions.csv
100644 blob 87371539df585041be0dd5b1f0999a40ae7243af	registry/wave2d/applicability_review_decisions.csv
100644 blob eebfedd7a50f7b6136681d1ad8012c8f8da04e4a	registry/wave2d/applicability_review_queue.csv
100644 blob eebfedd7a50f7b6136681d1ad8012c8f8da04e4a	registry/wave2d/applicability_review_template.csv
100644 blob 26c4537ff3109410b893ed64dce994cca9d56b24	registry/wave2d/applicability_rules.json
100644 blob 266e5b815b2a5b0fbfdd7cbc5ca9686b2502dabe	registry/wave2d/control_scope_decisions.csv
100644 blob 07cf9bb87a9fbabad6d86c2084856fcc557c8d3d	registry/wave2d/evaluation_target_decisions.csv
100644 blob 1fc46723c88a965e349c07a1e6ae010ff63500e2	registry/wave2d/population.json
100644 blob c91ef2dec124ffdc39f64bde810dd635e4d4a365	registry/wave2d/scope.json
100644 blob 8c7800bab536068160c42a684d7dae77f586bf45	registry/wave2d_applicability_adjudication_spec.json
100644 blob 0ca3161291de2b7e12db2001a3d36e4c24a0942a	registry/wave2d_applicability_freeze_pr_spec.json
100644 blob bd1bc14d22a7f6a3aa9062f4976f25d73d913e95	registry/wave2d_applicability_human_review_spec.json
100644 blob 234c0cffbc6e2c6808cd05f38379b3c84f526b53	registry/wave2d_initialization_spec.json
100644 blob 448cd36eeda086fa6cd695437c66cf61da0b816c	registry/wave2d_pilot_acceptance_baseline_spec.json
100644 blob 6fcb1e35dbfc68bfdcf7067553e970b983968d7d	registry/wave2d_repository_content_assessment_spec.json
100644 blob 3f529c9bb4ae0c8ad48756c66b3a24f46d1efbbd	registry/wave2d_run_scoped_acceptance_spec.json
100644 blob ce4eeb62049b24fd0ff41793ae23bca2795a5787	registry/wave2d_scope_adjudication_spec.json
100644 blob 4746edc76080856ed3212ae08fee43f783b72013	registry/wave2d_scope_freeze_matrix_spec.json
100644 blob a94d573f61671c146cb6cca307d50c8388ee3890	registry/wave2d_scope_population_spec.json
```

### cp2-copy.txt

cp2-copy.txt bytes: 0 sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 bom: no crlf: 0 lf: 0

```
```

## Developer naming (verbatim)

## Naming question 1 (orchestrator's own AskUserQuestion, main session, 2026-11-20, alone, multiSelect false)

Question as asked: Which file at EMS 1544dc19ba235d732c832d1651895550ed5a265d is the 2.0.3 applicability authority to copy into docs/ems_v2/? Your ls-tree output lists four registry/ files whose names contain both 'applicability' and 'authority'. The first one's blob id, 26197f68…, is the same v1 blob Hayes already pins at 62a8955. To stop instead, choose 'Other' and type: None of these -- stop.

Options offered, in order:
- registry/archive_assessment_applicability_authority.json -- "blob 26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"
- registry/archive_assessment_applicability_authority_v2.json -- "blob e8637ed0aa94f616be1edcb96edb65a4d5a6843e"
- registry/archive_assessment_applicability_authority_v2_publication_record.json -- "blob f9324a2f9665981654179c460913a1e071a3e0b1"
- registry/archive_assessment_applicability_authority_v2_signoff.json -- "blob 27c7a139bd906e594fa24ad0913c40f3dc3dfdbb"
(Deviation from 59-04 Task 2: the tool allows at most four options, so `None of these -- stop` was offered through the tool's free-text "Other" answer, as stated in the question.)

Option selected (verbatim): "registry/archive_assessment_applicability_authority.json"

## Naming question 2 (orchestrator's own AskUserQuestion, main session, 2026-11-20, alone, multiSelect false)

Asked because the file named in question 1 has blob 26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b, which equals BOUND_AUTHORITY_BLOB (src/hayes_verify/fixture_package_launcher.py:45) and CONFIRMED_AUTHORITY_BLOB (src/hayes_verify/run_service_request.py:94), measured by grep before asking.

Question as asked: You named registry/archive_assessment_applicability_authority.json. Its blob, 26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b, is byte-identical to the v1 authority Hayes already binds at 62a8955 (BOUND_AUTHORITY_BLOB, fixture_package_launcher.py:45): the same file, unchanged at 1544dc19. Copying it would bring in no 2.0.3 decisions, and E4 ('Hayes must read the published v2 shape') and EREAD-01 could not be met. Which file should Phase 59 copy?

Options offered, in order:
- authority_v2.json instead -- "Copy registry/archive_assessment_applicability_authority_v2.json (blob e8637ed0aa94f616be1edcb96edb65a4d5a6843e), the file named for the v2 shape E4 requires. This replaces the earlier naming; both answers stay on the record."
- Keep the v1 file -- "Copy archive_assessment_applicability_authority.json as you named it. The Phase 61 reader would then have no v2 decisions to read, which is a finding for you there."
- Stop; check with EMS -- "Copy nothing yet. You confirm with EMS which file at 1544dc19 is the 2.0.3 authority, then resume Phase 59 at this checkpoint."

Option selected (verbatim): "authority_v2.json instead"

Result: EMSPATH = registry/archive_assessment_applicability_authority_v2.json ; BLOB = e8637ed0aa94f616be1edcb96edb65a4d5a6843e

## Derived values

ems_authority_path: registry/archive_assessment_applicability_authority_v2.json
ems_blob: e8637ed0aa94f616be1edcb96edb65a4d5a6843e
copy_form: cmd //c
vendored_copy: docs/ems_v2/ems_v2_applicability_authority_2_0_3.json
copy_bytes: 112371
git_hash_object: e8637ed0aa94f616be1edcb96edb65a4d5a6843e
python_git_blob_sha1: e8637ed0aa94f616be1edcb96edb65a4d5a6843e

## Precheck

```
PROBLEMS 0
```
