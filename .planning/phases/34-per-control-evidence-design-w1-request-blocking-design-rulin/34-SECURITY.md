---
phase: 34
slug: per-control-evidence-design-w1-request-blocking-design-rulin
status: verified
threats_open: 0
asvs_level: 1
created: 2026-10-05
---

# Phase 34 - Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
> Register authored at plan time; parsed from the LAST `<threat_model>` block of each plan.
> Row counts asserted: 11, 12, 12, 11, 12, 9, 9, 11 = 87 (all match).
> Verification: every named test was located by `def` in the tree (file:line below); schema and
> command checks were read or run read-only. No pytest was run by the auditor.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| sealed package / `../ems` -> measurement | Length measurement reads the sealed run package and EMS blobs at the pin | paths, counts, lengths, class enums, digests only (no values) |
| Hayes -> EMS authority | W1 request is a committed file, never transmitted | request text, digests; no EMS value |
| agent -> developer checkpoint | DESIGN-03 ruling is human-only | verbatim rulings (R = 01bd6f1720) |
| design record -> counts record | Derived counts bound to the frozen record and the ruling commit | counts, digests |

---

## Threat Register

Status: all 87 rows closed. Dispositions: 81 mitigate, 6 accept (T-34-35, T-34-40, T-34-51 in 34-06,
T-34-52, T-34-53, T-34-26). Row identity is plan.row; a repeated T-id in several plans is a separate
row. Test file paths: `tests/test_demo3_<name>.py` as cited.

### 34-01 (11 rows)

| Threat ID | Category | Disposition | Evidence | Status |
|-----------|----------|-------------|----------|--------|
| T-34-01 | Information Disclosure | mitigate | tests/test_demo3_field_measurement.py:104 `test_measurement_script_is_leak_scope_clean` (RED 4 in 34-RED-OBSERVATIONS.md); :116 `..._validates_against_its_closed_schema`; :133 `..._schema_is_closed_and_tightly_constrained` | closed |
| T-34-02 | Tampering | mitigate | `cap_problems` tests/demo3_schema_checks.py:229; test_demo3_field_measurement.py:162 (RED 3) | closed |
| T-34-03 | Tampering | mitigate | test_demo3_field_measurement.py:147 `test_no_real_exemplar_list_is_exactly_the_pinned_set` (RED 2); :162 | closed |
| T-34-04 | Tampering | mitigate | tests/test_aa4_run_record_sink.py:252 | closed |
| T-34-27 | Tampering | mitigate | test_demo3_field_measurement.py:162 (TRANSPORT_CORPUS case) | closed |
| T-34-28 | Spoofing | mitigate | :92 `test_sealed_package_lengths_match_committed_measurement` (asserts `SEALED_PACKAGE_SHA256`, tests/demo1b_sealed_package.py:37); :100 skip-guard test; `write_measurement` raises when absent (tests/demo3_field_measurement.py:248-252) | closed |
| T-34-29 | Tampering | mitigate | :79 `test_committed_measurement_equals_rebuild_from_committed_sources` (RED 1); `ems_documents_at_pin` tests/demo3_field_measurement.py:169 uses `walk_blobs`/`read_blob_bytes` at `CONFIRMED_EMS_PIN` (src/hayes_verify/demo1a_applicability_resolution.py:97) | closed |
| T-34-22 | Information Disclosure | mitigate | tests/test_aa4_suite_credential_sweep.py:351 | closed |
| T-34-23 | Tampering | mitigate | tests/test_suite_shard_partition.py:338 | closed |
| T-34-24 | Tampering | mitigate | tests/test_lint_line_length_regression.py:555 | closed |
| T-34-25 | Tampering | mitigate | test_demo3_field_measurement.py:73 `test_the_interpreter_is_bound_to_this_repository`; S2 print recorded in 34-RED-OBSERVATIONS.md | closed |

### 34-02 (12 rows)

| Threat ID | Category | Disposition | Evidence | Status |
|-----------|----------|-------------|----------|--------|
| T-34-05 | Spoofing | mitigate | tests/test_demo3_design_record.py:148; schema `minItems`/`maxItems` 21 at docs/demo3/PER_CONTROL_DESIGN_RECORD.schema.json:506-507 | closed |
| T-34-06 | Tampering | mitigate | test_demo3_design_record.py:159 and :321 | closed |
| T-34-02 | Tampering | mitigate | test_demo3_design_record.py:221 (RED 4) | closed |
| T-34-30 | Tampering | mitigate | test_demo3_design_record.py:266 | closed |
| T-34-31 | Tampering | mitigate | test_demo3_design_record.py:249 (RED 2) | closed |
| T-34-32 | Tampering | mitigate | test_demo3_design_record.py:294 | closed |
| T-34-33 | Repudiation | mitigate | test_demo3_design_record.py:354 | closed |
| T-34-34 | Spoofing | mitigate | test_demo3_design_record.py:369 | closed |
| T-34-22 | Information Disclosure | mitigate | credential sweep :351 | closed |
| T-34-23 | Tampering | mitigate | shard partition :338 | closed |
| T-34-24 | Tampering | mitigate | line-length :555 | closed |
| T-34-35 | Tampering | accept | Rationale stated in the plan row: design quality is a human judgement, rows labelled proposals, put to the developer at DESIGN-03 (performed, R 01bd6f1720) | closed |

### 34-03 (12 rows)

| Threat ID | Category | Disposition | Evidence | Status |
|-----------|----------|-------------|----------|--------|
| T-34-07 | Elevation of Privilege | mitigate | tests/test_demo3_support_derivation.py:152 (RED 1, 2) | closed |
| T-34-08 | Tampering | mitigate | test_demo3_support_derivation.py:161 (RED 3) | closed |
| T-34-09 | Tampering | mitigate | :337 `..._imports_only_allowlist` (RED 4); :349 `..._reads_no_file_and_names_no_profile` | closed |
| T-34-10 | Tampering | mitigate | tests/test_demo1a_profile_boundaries.py:1048 and :1039; `== 45` at :1094; SEC-23-01 tripwire RED recorded; :357 in derivation file | closed |
| T-34-11 | Tampering | mitigate | test_demo3_support_derivation.py:357; DEMO-0 run 1119 passed per 34-03-SUMMARY | closed |
| T-34-36 | Tampering | mitigate | :140 and :195 | closed |
| T-34-37 | Spoofing | mitigate | :244 (RED 5) | closed |
| T-34-38 | Tampering | mitigate | :234 | closed |
| T-34-39 | Tampering | mitigate | `git show --numstat e40dd7f0fd -- tests/test_demo1a_profile_boundaries.py` = 7 added, 2 removed (exactly 2, as required) | closed |
| T-34-24 | Tampering | mitigate | line-length :555 | closed |
| T-34-23 | Tampering | mitigate | shard partition :338 | closed |
| T-34-40 | Tampering | accept | Rationale stated: sets are the planner's term definitions (D34-11/D34-14), shown in the packet; developer rules every fork at DESIGN-03; unruled forks resolve conservatively | closed |

### 34-04 (11 rows)

| Threat ID | Category | Disposition | Evidence | Status |
|-----------|----------|-------------|----------|--------|
| T-34-12 | Repudiation | mitigate | tests/test_demo3_w1_request.py:146 (RED 1) and :187; schema const `NOT_TRANSMITTED` at docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.schema.json:109 | closed |
| T-34-13 | Tampering | mitigate | test_demo3_w1_request.py:113 (RED 2) | closed |
| T-34-14 | Tampering | mitigate | :164; `git diff --quiet -- docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` run by auditor: EXIT=0 | closed |
| T-34-15 | Tampering | mitigate | tests/test_demo3_w1_reach.py:113 and :121 (RED 1-3 of the reach group) | closed |
| T-34-16 | Information Disclosure | mitigate | test_demo3_w1_reach.py:68 | closed |
| T-34-08 | Tampering | mitigate | test_demo3_w1_reach.py:84 | closed |
| T-34-41 | Tampering | mitigate | test_demo3_w1_reach.py:68; grep for `skip` shows only the header comment stating none skip; `ApplicabilityPreconditionError` at src/hayes_verify/demo1a_applicability_resolution.py:340 | closed |
| T-34-42 | Elevation of Privilege | mitigate | test_demo3_w1_request.py:247 (planted `import socket` control) | closed |
| T-34-22 | Information Disclosure | mitigate | :351 | closed |
| T-34-23 | Tampering | mitigate | :338 | closed |
| T-34-24 | Tampering | mitigate | :555 | closed |

### 34-05 (12 rows)

| Threat ID | Category | Disposition | Evidence | Status |
|-----------|----------|-------------|----------|--------|
| T-34-17 | Spoofing | mitigate | tests/test_demo3_design_gate.py:222, :236, :267 (RED-1, 2, 3a, 3b) | closed |
| T-34-18 | Tampering | mitigate | test_demo3_design_gate.py:298; `FROZEN_DESIGN_RECORD_SHA256` tests/demo3_design_gate.py:45 (RED-4) | closed |
| T-34-43 | Spoofing | mitigate | :329 | closed |
| T-34-44 | Tampering | mitigate | :387 and :436 (RED-5a) | closed |
| T-34-19 | Repudiation | mitigate | :466 and :398; checkpoint record unruled at 34-06 Task 1 per 34-06-SUMMARY | closed |
| T-34-45 | Elevation of Privilege | mitigate | :419 (one of five same-named tests; the gate-file one) | closed |
| T-34-46 | Tampering | mitigate | :377 | closed |
| T-34-47 | Information Disclosure | mitigate | :313 and :236 | closed |
| T-34-60 | Repudiation | mitigate | :370 | closed |
| T-34-48 | Tampering | mitigate | command check: 34-06-SUMMARY records the PS diff from K as EXIT=0 before R | closed |
| T-34-23 | Tampering | mitigate | :338 | closed |
| T-34-24 | Tampering | mitigate | :555 | closed |

### 34-06 (9 rows)

| Threat ID | Category | Disposition | Evidence | Status |
|-----------|----------|-------------|----------|--------|
| T-34-19 | Spoofing | mitigate | Blocking human checkpoint, closed by the developer's genuine ruling at R = 01bd6f1720c168d2c11f70d1167d8592062ff710 (in HEAD history: `git rev-list HEAD \| grep -cx` = 1; R touches exactly 34-CHECKPOINT-DESIGN-GATE.md). Not re-ruled. Checkpoint file identical R..HEAD (`git diff --quiet`, EXIT=0). Verify command `ruling_record_problems` exists at src/hayes_verify/demo1a_profile_consumption_gate.py:171; `checkpoint_state` tests/demo3_design_gate.py:776; `ruled_selection` :682; `asked_question` :667 | closed |
| T-34-45 | Elevation of Privilege | mitigate | `autonomous: false`; ruling by orchestrator's own AskUserQuestion; test :419 exists | closed |
| T-34-49 | Repudiation | mitigate | tests/test_demo3_design_gate.py:398; 34-06-SUMMARY records two separate question calls | closed |
| T-34-44 | Tampering | mitigate | :436 and :453 | closed |
| T-34-50 | Tampering | mitigate | 34-06-SUMMARY: `git rev-list --count K..T` = 0 before R, R holds exactly the record | closed |
| T-34-48 | Tampering | mitigate | PS diff from K EXIT=0 recorded in 34-06-SUMMARY | closed |
| T-34-51 | Repudiation | accept | Rationale stated (cannot occur before R; carried to 34-07 T-34-51 mitigate) | closed |
| T-34-52 | Spoofing | accept | Rationale stated: no test can verify human transcription; pinned labels fail closed | closed |
| T-34-53 | Denial of Service | accept | Rationale stated: one process, guard hook denies concurrent pytest | closed |

### 34-07 (9 rows)

| Threat ID | Category | Disposition | Evidence | Status |
|-----------|----------|-------------|----------|--------|
| T-34-20 | Tampering | mitigate | tests/test_demo3_design_ruling_record.py:87 and :112 | closed |
| T-34-51 | Repudiation | mitigate | `git diff --quiet R HEAD -- <checkpoint>` run by auditor: EXIT=0; test :87 | closed |
| T-34-54 | Spoofing | mitigate | :143; per-item `fork_value` enums in docs/demo3/DESIGN_RULING_RECORD.schema.json (closed, `additionalProperties: false`) | closed |
| T-34-21 | Tampering | mitigate | :187 | closed |
| T-34-55 | Tampering | mitigate | :120 and :221 | closed |
| T-34-18 | Tampering | mitigate | :205; test_demo3_design_gate.py:298 | closed |
| T-34-56 | Tampering | mitigate | :193 | closed |
| T-34-23 | Tampering | mitigate | :338 | closed |
| T-34-24 | Tampering | mitigate | :555 | closed |

### 34-08 (11 rows)

| Threat ID | Category | Disposition | Evidence | Status |
|-----------|----------|-------------|----------|--------|
| T-34-20 | Tampering | mitigate | tests/test_demo3_expected_counts.py:76 | closed |
| T-34-21 | Tampering | mitigate | :107 | closed |
| T-34-57 | Tampering | mitigate | :96 | closed |
| T-34-36 | Tampering | mitigate | :118 | closed |
| T-34-58 | Repudiation | mitigate | :135; schema const at docs/demo3/EXPECTED_COUNTS.schema.json:35 | closed |
| T-34-59 | Elevation of Privilege | mitigate | :146 | closed |
| T-34-08 | Tampering | mitigate | :178 | closed |
| T-34-02 | Tampering | mitigate | :233 and :247 | closed |
| T-34-26 | Tampering | accept | Rationale stated: Phase 36's own preconditions name EXPECTED_COUNTS.json (ROADMAP criterion 4); dependency stated in 34-08-SUMMARY | closed |
| T-34-23 | Tampering | mitigate | :338 | closed |
| T-34-24 | Tampering | mitigate | :555 | closed |

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-34-01 | T-34-35 | Design quality of Hayes proposals is a judgement no test settles; labelled proposals, ruled at DESIGN-03 | planner; DESIGN-03 developer ruling at R | 2026-10-04 |
| AR-34-02 | T-34-40 | Enabling sets are the planner's definition (D34-11/D34-14); developer rules every fork; unruled resolves conservatively | planner; DESIGN-03 | 2026-10-04 |
| AR-34-03 | T-34-51 (34-06) | Cannot occur before R; mitigated after R by 34-07 T-34-51 | planner | 2026-10-04 |
| AR-34-04 | T-34-52 | Human transcription fidelity is the checkpoint's job; labels fail closed | planner | 2026-10-04 |
| AR-34-05 | T-34-53 | Concurrent-process risk covered by guard hook, not observable in-repo | planner | 2026-10-04 |
| AR-34-06 | T-34-26 | Phase 36 precondition outside this phase's surface | planner | 2026-10-04 |

---

## Notes: carried review Warnings that weaken a named check

Each row below still reads CLOSED because the named check exists. The Warning (34-REVIEW.md,
34-REVIEW-DISPOSITION.md; developer ruling 2026-10-05 "ok, carry them as debt and finish") is
listed against the rows it weakens.

| Warning | Weakened rows | Weakness |
|---------|---------------|----------|
| CR34-01 `derive` lets an empty UNSUPPORTED `code` fall through | T-34-07, T-34-36, T-34-56 | malformed-input refusal incomplete; no empty code exists in the committed record |
| CR34-02 malformed ruled body downgraded to unruled, not refused | T-34-19, T-34-49, T-34-54 | checkpoint parser lenient; committed record parses to the seven given selections |
| CR34-03 agent-conclusion scan skips non-header item lines | T-34-17, T-34-19 | scan scope narrower than claimed; no agent prose found in record at R |
| CR34-04 ruling-commit and record digests read from the record under test | T-34-20, T-34-51 (34-07), T-34-18 (34-07), T-34-57 | binding tests self-referential; reviewer reproduced each digest from git independently |
| CR34-05 no-network-import check covers only the derivation module and `demo3_w1_builder.py` | T-34-09, T-34-42 | other `demo3_*` modules unswept; Phase 35 to add the sweep |
| CR34-06 builders stamp `FROZEN_DESIGN_RECORD_SHA256` without hashing the loaded file | T-34-18 (34-05, 34-07) | digest test at test_demo3_design_gate.py:298 still hashes the file at HEAD |
| CR34-07 no independent oracle for derived counts | T-34-57, T-34-08 (34-08), T-34-37 | `derive` checked against `derive`; orchestrator pre-registered values matched field by field |

Suite run (34-SUITE-RUN.md): 11 failed, 5083 passed, 1 skipped. Nine are the known pre-existing
failures; two are DEMO-0 subprocess timeouts covered by a separate developer ruling. None of the 11
is a check named in this register. Auditor observation (not a register row): the known
`test_governance_gate_mutation_kills` failure belongs to governance infrastructure, not to a named
Phase 34 check.

Unregistered flags: none. All eight SUMMARY `## Threat Flags` sections read "None".

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-10-05 | 87 | 87 | 0 | gsd-security-auditor |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-10-05
