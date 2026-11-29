---
phase: 67
slug: full-2-0-3-re-pin-request-profile-ruled-outputs
status: planned
nyquist_compliant: true
wave_0_complete: false
created: 2026-11-29
---

# Phase 67 — Validation Strategy

> This is the per-phase validation contract, used for feedback sampling during execution. It is derived from
> `67-RESEARCH.md` § Validation Architecture (bdb230a6fc) and the plan-time rulings `67-PLAN-RULINGS.md` (e59a6ca457).
> The open questions of RESEARCH § 9 (OQ1-OQ9) are resolved by R67-01..R67-10 in `67-PLAN-RULINGS.md` (e59a6ca457):
> OQ1 -> R67-01, OQ2 -> R67-02, OQ3 -> R67-03, OQ4 -> R67-04, OQ5 -> R67-05, OQ6 -> R67-06, OQ6b -> R67-07,
> OQ7 -> R67-08, OQ8 -> R67-09, OQ9 -> R67-10. RESEARCH itself is not edited.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2, Python 3.12, invoked only as `./.venv/Scripts/python.exe` |
| **Config file** | `pyproject.toml` (frozen; it owns `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_request.py tests/test_run_service_authorization.py tests/test_run_service_chain.py tests/test_run_service_store_journal.py tests/test_run_service_applicability_pin.py tests/test_run_service_entry_sources.py tests/test_run_service_identity.py tests/test_v67_repin.py` |
| **Regen harness** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py` (~31 s, background) |
| **Dispatch gate** | `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` prints `PROBLEMS 0`; `--self-test` all PASS |
| **Full suite command** | not in this phase (Phase 69: six serial shards, ~5.5 h) |
| **Estimated runtime** | ~26 s quick; crash matrix alone ~280 s (background only) |

---

## Sampling Rate

- **After every task commit:** run the test files that task edits, plus the dispatch gate.
- **After every plan wave:** run the quick run command and the regen harness, in the background, one pytest process
  at a time.
- **Phase gate:** a background targeted run of every file in `67-FILESET.txt`, compared node by node with BASE65
  (D66-06 shape), plan 67-12.
- **Max feedback latency:** 60 s for foreground runs. Anything longer goes to the background.

---

## Per-Task Verification Map

| Requirement | Behavior | Test Type | Automated Command / Check | Task IDs | File Exists | Status |
|-------------|----------|-----------|---------------------------|----------|-------------|--------|
| all | Phase 67 seam appended verbatim (R67-01, R67-02) | gate | `67-01-apply.py` `SEAM_VERBATIM 3` / `APPLY_OK`; CHECK66 `PROBLEMS 0`, `SELF-TEST 58/58` | 67-01 T1, T2 | ✅ (check exists; apply in plan) | ⬜ pending |
| all | ground truth pre-registered before any change (sites, literals, red nodes, file set) | record | 67-PREREG.md headings and `cause=UNLISTED` count 0; 67-PREREG-2.md `SITES_SAME`/`REDS_SAME`/`CONTROLS_SAME` | 67-02 T1-T3; 67-05 T2 | ❌ W0 (records) | ⬜ pending |
| DPIN-02 | file choice recorded verbatim (checkpoint 1) | checkpoint + record check | `67-03-recordform.py rehearse`/`check` -> `RECORDFORM_REHEARSAL_OK`, `ROUTE NEW_FILE`, `RECORD_OK` | 67-03 T1, T2 (checkpoint), T3 | ❌ W0 (scratch checker) | ⬜ pending |
| DPIN-02 | candidate profile: only ems_commit changed, raw = canonical, schema-valid | script | `67-04-build.py` `BUILD_OK`, `DIFF_LINES -1 +1`, `SCHEMA_ERRORS 0` | 67-04 T1, T2 | ❌ W0 (scratch) | ⬜ pending |
| DPIN-02 | digest approval recorded verbatim (checkpoint 2) | checkpoint + record check | `67-05-recordform.py check ... 2 <digest>` `RECORD_OK` | 67-05 T1 (checkpoint), T2 | ❌ W0 | ⬜ pending |
| DPIN-02 | R67-08 unchanged files recorded with sha256 | record | 67-UNCHANGED-RECORD.md 3 sections; `UNCHANGED_NOW` | 67-05 T3; 67-12 T1 `UNCHANGED_SAME` | ❌ W0 | ⬜ pending |
| DPIN-01 | old commit, old blob and both (each with the new path) -> `SVC_EMS_PIN_SUPERSEDED`; full old triple -> `SVC_EMS_AUTHORITY_PATH_INVALID` (R67-04) | unit | `tests/test_v67_repin.py::test_a_request_citing_the_superseded_commit_or_blob_is_refused_with_svc_ems_pin_superseded` | 67-06 T1 (RED), T2 (GREEN) | ❌ W0 | ⬜ pending |
| DPIN-01 | the superseded check is load-bearing (in-memory disarm) | unit | `tests/test_v67_repin.py::test_the_superseded_check_is_load_bearing` | 67-06 T1, T2 | ❌ W0 | ⬜ pending |
| DPIN-01 | request and manifest schemas pin the 2.0.3 authority; stage 1 agrees | unit | `tests/test_v67_repin.py::test_the_request_and_manifest_schemas_pin_the_2_0_3_authority`; `tests/test_run_service_request.py::test_hand_checks_agree_with_the_request_schema` | 67-06 T1-T3 | partly ✅ | ⬜ pending |
| DPIN-01 | the stop is in the journal vocabulary (21 codes; name kept, R67-10) | unit | `tests/test_run_service_store_journal.py::test_the_journal_stage_map_is_exactly_the_twenty_refusal_codes` | 67-06 T3 | ✅ update | ⬜ pending |
| DPIN-01 | 22 refusal codes; `[SVC_EMS_PIN_SUPERSEDED]` load-bearing node NEW | unit | `tests/test_run_service_authorization.py::test_all_refusal_codes_are_pairwise_distinct_and_equal_their_names` (67-06 allowlist, green in 67-07); `tests/test_run_service_request.py::test_each_request_check_is_load_bearing[SVC_EMS_PIN_SUPERSEDED]` | 67-06 T3; 67-07 T2 | ✅ update | ⬜ pending |
| DPIN-02 | digest constant equals the new profile file (canonical + raw + CP2 record), differs from DEMO-1A | unit | `tests/test_v67_repin.py::test_the_run_service_profile_digest_equals_the_new_profile_file` | 67-06 T1, T2 | ❌ W0 | ⬜ pending |
| DPIN-02 | the DEMO-1A profile is byte-unchanged | unit | `tests/test_v67_repin.py::test_the_demo1a_profile_is_byte_unchanged_at_347364b8`; restructured `tests/test_run_service_request.py::test_the_approved_profile_is_byte_unchanged` | 67-06 T1, T3 | ✅ update | ⬜ pending |
| DPIN-02 | both checkpoint records well formed, not agent-authored | record test | `tests/test_v67_repin.py::test_the_phase_67_profile_choice_and_digest_approval_are_recorded_verbatim`, `::test_the_checkpoint_record_check_is_load_bearing` | 67-06 T1 | ❌ W0 | ⬜ pending |
| SC3 | one 2.0.3 pin governs control selection and applicability (AST + behaviour + rebinding, R67-03) | unit | `tests/test_v67_repin.py::test_one_2_0_3_pin_governs_control_selection_and_applicability`, `::test_the_one_pin_derivation_is_load_bearing` | 67-07 T1 | ❌ W0 | ⬜ pending |
| SC3 | WSPLIT-01 retired by `docs/ems_v2/ems_v2_pin_split_retired_record.md` (R67-09) | record test | `tests/test_v67_repin.py::test_the_wsplit_retirement_record_states_the_retirement`; split-record tests still green | 67-07 T1, T2 | ❌ W0 | ⬜ pending |
| SC3 | old-pin assertions compare with the superseded set (D67-04); GONE node removed | unit | authorization, applicability_pin, entry_sources targeted run; GONE count 0 | 67-07 T2 | ✅ update | ⬜ pending |
| DOUT-01 | generation 2 framework: frozen Phase 64 tree, `--emit67`, `--apply67`, R67-03 chain row (R67-06) | unit | `tests/test_ems_v2_output_regen.py` whole file; `67-08-disarm.py` `DISARM_OK` | 67-08 T1, T2 | ✅ red until extended | ⬜ pending |
| DOUT-01 | producers for every moving derived literal; no site read | unit | `67-09-sites.py` `SITES_COVERED`; `tests/test_ems_v2_output_regen.py::test_the_no_site_read_check_covers_the_phase_67_producers`; `67-09-disarm.py` `DISARM_OK` | 67-09 T1, T2 | ❌ W0 | ⬜ pending |
| DOUT-01 | edits table emitted by the script; per-file rulings recorded verbatim (R67-07 wording) | checkpoint + record check | `EMITS_SAME`, `PREREG2_VALUES_SAME`, `RULINGS_REHEARSAL_OK`; `67-10-parse.py` `ALL_ADMITTED`, `RECORD_MATCHES_PACKET` | 67-10 T1, T2 (checkpoint), T3 | ❌ W0 | ⬜ pending |
| DOUT-01 | only admitted outputs written, by `--apply67`; tree green | unit | `WRITTEN_EQUALS_TABLE`, `COMMIT_EQUALS_WRITTEN`; `tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` | 67-11 T1, T2 | ✅ | ⬜ pending |
| SC5 | no unnamed outcome change vs BASE65 | compare | 66-04 judge (sha256 `21a96e1e...0b84`) `REAL_OK`; `PROTECTED_SAME` | 67-12 T1, T2 | ✅ (judge in 66-04-PLAN.md) | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

Every task in plans 67-01..67-12 has an `<automated>` verify, including the three checkpoint tasks (their verify checks
the orchestrator's record commit); no three consecutive tasks lack one.

---

## Wave 0 Requirements

- [ ] `tests/test_v67_repin.py`: the SC1 control, the load-bearing leg, the SC3 one-pin test, the profile ties, and
      the record tests (67-06 T1, 67-07 T1)
- [ ] the format of the Phase 67 rulings record and edits file (67-08 contracts; emitted in 67-10 T1)
- [ ] the pre-registration records 67-PREREG.md (67-02) and 67-PREREG-2.md, re-measured with the real digest (67-05 T2)
- [ ] the harness generation-2 extension and its self-tests with load-bearing legs (67-08, 67-09)
- [ ] the Phase 67 seam section appended to `.planning/v6.6-DISPATCH-RULE.md` (R67-01), with a `--self-test` rehearsal (67-01 T1)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Profile file choice (checkpoint 1) | DPIN-02 | developer judgement (D67-01) | 67-03 T2: blocking `checkpoint:human-verify`, run by the orchestrator through AskUserQuestion; never auto-approved |
| Profile digest approval (checkpoint 2) | DPIN-02 | developer judgement (D67-01) | 67-05 T1: same; shown with the profile diff |
| Per-file output rulings | DOUT-01 | developer judgement (D67-02) | 67-10 T2: same; one ruling per file, and every "keep old" option restates D67-03 (R67-07) |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s (longer runs are backgrounded)
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
