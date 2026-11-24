# EMS 2.0.3 profile and applicability-authority pin split (Hayes, v6.5)

Written by an executor (plan 63-05 Task 2) from start ruling Q4 and decision D63-01. It rules on nothing.

ruling_q4: "Keep 347364b8, rule the split (Recommended)" (.planning/v6.5-MILESTONE-START-RULINGS.md, section Q4)
decision: D63-01 "Pin stays profile; 2.0.3 as constants (Recommended)" (63-CONTEXT.md)
profile: docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json
profile_sha256: 347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74
profile_ruling_record: .planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md
profile_ruling_record_sha256: b8aeaaa9974bd674cc20ee1da4b47302e2707d0e2caac8be6f447d24f4ece140
profile_ems_pin: 62a8955dc28d9458cd1167fad314926e057c31fc registry/archive_assessment_applicability_authority.json 26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b
profile_pin_governs: control selection (the 21 approved controls)
profile_pin_checked_by: src/hayes_verify/run_service_request.py stage 1 _ems_authority_path_ok (authority_path against AUTHORITY_PATH, SVC_EMS_AUTHORITY_PATH_INVALID) and stage 2 _ems_pin_matches (against CONFIRMED_EMS_COMMIT, AUTHORITY_PATH, CONFIRMED_AUTHORITY_BLOB, SVC_EMS_PIN_MISMATCH); never by the citation checks
profile_pin_wording_ruling: RV2 "Fix test + record wording (Recommended)" (63-REVIEW-RULINGS.md, section RV2, CR63-WR-03); profile_pin_checked_by corrected by plan 63-07
applicability_authority: 1544dc19ba235d732c832d1651895550ed5a265d registry/archive_assessment_applicability_authority_v2.json e8637ed0aa94f616be1edcb96edb65a4d5a6843e
applicability_authority_governs: the applicability of every record in docs/run_service/PINNED_APPLICABILITY_RECORDS.json
applicability_checked_by: src/hayes_verify/run_service_entry.py _pinned_records_bound and _applicability_bound against APPLICABILITY_EMS_COMMIT, APPLICABILITY_AUTHORITY_PATH, APPLICABILITY_AUTHORITY_BLOB
records_file_sha256: f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6
enforced_by: tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place
accepted_consequence: the run manifest's ems_authority_pin records the profile pin only; the 2.0.3 authority is not in the manifest, and the records-file sha pin covers it (D63-01)
earlier_record: docs/ems_v2/EMS_2_0_3_PIN_RECORD.md is not edited; its statement that PINNED_APPLICABILITY_RECORDS.json resolves at 62a8955 describes v6.4 and is superseded for the run service by v6.5 start rulings Q2 and Q7 from plan 63-04 on
