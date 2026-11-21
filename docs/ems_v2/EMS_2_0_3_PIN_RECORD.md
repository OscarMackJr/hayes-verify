# EMS 2.0.3 applicability pin record (Hayes)

Written by the orchestrator (plan 59-04 Task 4) from rulings E1, E5, Q5, Q6, Q10 and R59-02. It rules on nothing.

current_hayes_applicability_pin: 1544dc19ba235d732c832d1651895550ed5a265d
ems_authority_path: registry/archive_assessment_applicability_authority_v2.json
vendored_copy: docs/ems_v2/ems_v2_applicability_authority_2_0_3.json
git_blob: e8637ed0aa94f616be1edcb96edb65a4d5a6843e
verify_record: .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EVER01-RECORD.md
verify_record_commit: 42d8dc050d84ea7d1f6b0e8c67efc06212c39afe
verify_check: tests/test_ems_v2_verify_record.py
verify_check_commit: b550b895233c569e1c0987eb8eb8ec8aefa472ca
v1_chain_pin: 62a8955dc28d9458cd1167fad314926e057c31fc
rulings: E1, E5, Q5, Q6, Q10, R59-02

The shipped v1 chain (`CONFIRMED_EMS_PIN` in `src/hayes_verify/demo1a_applicability_resolution.py`, `RECORDED_EMS_PIN` in `src/hayes_verify/demo0_git_reader.py`, the approved profile, the goldens and `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`) still resolves at `62a8955dc28d9458cd1167fad314926e057c31fc`, unedited (Q5); rewiring it to 2.0.3 needs a later ruling.
