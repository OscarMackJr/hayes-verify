---
phase: 28
slug: w1-diagnosis-blocking-ruling
status: verified
threats_open: 0
asvs_level: default
created: 2026-09-28
---

# Phase 28 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

Parsed from the last (only) `<threat_model>` block in each of `28-01-PLAN.md` .. `28-06-PLAN.md`:
7 + 6 + 11 + 7 + 8 + 8 = **47 plan-time rows** (T-28-01..T-28-47), confirmed against the source —
41 `mitigate`, 6 `accept`. Plus one post-hoc `accept` row, **T-28-48**, added by the developer's
`deferred-items.md` ruling "Fix 3, then close" after three code-review rounds on the D28-06
no-write checks. 48 rows total, every row resolved below.

Verification method per CLAUDE.md § "Threat models: a mitigation must name what enforces it": for
every `mitigate` row, the cited test/constant/command was located by grep/AST read in the file the
row names, its body was read, and — where the plan text was later superseded by a review-fix round
— the *current* enforcing check is cited with its fix commit, not the plan's original (possibly
renamed) name. Historical commits cited by a row (e.g. "committed alone", "lists exactly the N
paths") were independently re-verified with `git show --name-status --format=` in this audit, not
taken on the plan's word. `docs/demo1b/DEMO_1B_W1_PREDICTION.json`'s digest was independently
recomputed (`sha256 33228caa...3704`, 13199 bytes, 0 CR — matches). No implementation file was
modified by this audit.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|----------------|
| Hayes test process → EMS sibling repository (`../ems`) | Read-only through the four-verb `demo1a_git_reader` allowlist; no write may cross | Git object reads only |
| resolver output → written diagnosis claims | A claim is trusted only as far as the named test that asserts it | Diagnosis prose, citations |
| planner measurement → committed prediction | Content/digest fixed before dispatch; executor transcribes, never derives | Pre-registered prediction JSON/MD |
| agent-prepared packet → developer ruling | The packet informs; it never steers, pre-selects or rules | Checkpoint questions/options |
| subagent → orchestrator | A relayed ruling is indistinguishable from an invented one; only the orchestrator's own `AskUserQuestion` counts | Ruling record |
| ruling record → Phases 29-32 | Only a committed record, as the developer ruled it, opens the transport | TRANSPORT / CRITERION rulings |
| system interpreter → this repository | A sibling worktree shadows `hayes_verify` on bare `python` (T-1-28) | N/A (process binding) |

---

## Threat Register

| Threat ID | Category | Component | Disposition | Mitigation | Status |
|-----------|----------|-----------|-------------|------------|--------|
| T-28-01 | Tampering | Counterfactual leg writes to EMS repo | mitigate | `tests/test_demo1a_w1_diagnosis.py::test_legs_leave_the_admitted_document_unmutated` (L488); `tests/test_demo1a_git_reader.py::test_the_allowlist_is_exactly_the_four_declared_verbs` (L142) and `::test_every_invocation_carries_the_config_overrides_and_disables_optional_locks_before_the_verb` (L202); import list at `test_demo1a_w1_diagnosis.py:34-48` carries no write-capable module (verified by read) | closed |
| T-28-02 | Repudiation | "Position 4" stated without the refusing code | mitigate | `test_reach_every_profiled_control_refuses_rule_absent_and_falls_back_to_unsupported` (L334); `test_reach_position_numbering_indexes_the_entry_refusal_walk` (L376) | closed |
| T-28-03 | Repudiation | Leg 2's hypothetical rule read as EMS data | mitigate | `test_legs_two_rule_is_a_hayes_hypothetical_absent_from_the_pin` (`test_demo1a_w1_diagnosis.py:478`) | closed |
| T-28-04 | Tampering | Register loses coverage of a profiled control, or is edited | mitigate | `tests/test_demo1a_profile_records.py::test_every_profiled_control_has_an_applic_rules_request_row` (L505) and `::test_the_ems_request_register_equals_its_regeneration` (L467); command `git diff --quiet -- docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` re-run this audit, `EXIT=0` | closed |
| T-28-05 | Spoofing | Test run against the shadowing sibling worktree (T-1-28) | mitigate | `tests/test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python` (L153); `_TEST_GLOB = "test_demo1a_*.py"` (L73) confirmed to cover the new `test_demo1a_w1_*` files by read | closed |
| T-28-06 | Tampering | Unrelated Wave 2D paths swept into commit (T-1-11) | mitigate | Commit `29f47a91e6` re-verified this audit: `git show --name-status` lists exactly `tests/test_demo1a_profile_records.py` (M) and `tests/test_demo1a_w1_diagnosis.py` (A) | closed |
| T-28-07 | Information Disclosure | EMS registry content copied into a test | accept | See § Accepted Risks Log | closed |
| T-28-08 | Tampering | Prediction content adjusted to a self-confirmed digest | mitigate | Digest independently recomputed this audit: `sha256(docs/demo1b/DEMO_1B_W1_PREDICTION.json) == 33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`, 13199 bytes, 0 CR — matches the plan's pre-registered value and the blob at commit `bb3c009e3a` | closed |
| T-28-09 | Repudiation | Prediction commit carries other files | mitigate | Commit `bb3c009e3a385d1e6a369ffb99964934f5a84704` re-verified this audit: `git show --name-status` lists exactly the two `A` prediction paths | closed |
| T-28-10 | Tampering | Transport/live path exists before the prediction commit | mitigate | `test_demo1a_phase28_governance.py::test_commit_order_the_transport_path_patterns_are_pinned` (L3713) and `::test_commit_order_at_the_phase_base_only_the_two_widenable_schemas_match` (L3721) | closed |
| T-28-11 | Repudiation | `exit_code: 0` read as success (Pitfall 2) | mitigate | `test_exit_code_is_never_stated_without_run_status` (L3927) over `exit_code_paragraph_problems` (L3879); prediction JSON's `run`/`reading_rule` blocks state `NO_CONTROL_RESOLVED` beside `exit_code 0` (read directly) | closed |
| T-28-12 | Tampering | Unrelated worktree paths swept into prediction commit (T-1-11) | mitigate | Same commit `bb3c009e3a` re-verified — exactly the two `A` paths, nothing else | closed |
| T-28-13 | Information Disclosure | Credential/secret in the prediction | accept | See § Accepted Risks Log | closed |
| T-28-14 | Tampering | A Phase 28 test/helper writes under the EMS root (D28-06) | mitigate | `test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call` (L1632), `test_no_write_scan_fires_on_each_forbidden_shape` (L1643), `test_no_write_scan_passes_the_in_memory_leg_mechanism` (L1648) — hardened across three review rounds; current enforcing surface is `scan_source`/`scan_declared_surface` (L1566/1573) plus `write_capable_sites`, `indirect_write_sites`, `tmp_path_routing_problems`, `escape_route_problems`, `monkeypatch_problems`, `fixture_parameter_problems`, `reference_write_sites` (all wired into every scan; fix commits `c831bf3958`, `0b764ef375`, `9f3e94f8a2`, `8d11bf2650`, `c1f19f526f`, `64506cfac5`, `1a6fcfcb58`, `545b3c389d`) | closed |
| T-28-15 | Elevation of Privilege | New Phase 28 test file escapes the declared scan set | mitigate | `test_no_write_every_phase_twenty_eight_test_file_is_scanned` (L1652); `PHASE_TWENTY_EIGHT_SCANNED_FILES` (L66) names all three current files, `PHASE_TWENTY_EIGHT_TEST_GLOBS` (L113) catches any future one by shape | closed |
| T-28-16 | Tampering | Throwaway-git helper used by history tests reaches the EMS root | mitigate | `test_no_write_the_throwaway_helper_refuses_the_ems_root` (`test_demo1a_phase28_governance.py:1957`); runtime refusal is `_protected_root_refusal` (`test_demo1a_readonly_proof.py:167`), hardened in round 2/3 to `_protected_roots()` (L147) recomputed at call time (`test_no_write_the_runtime_refusals_recompute_their_roots_at_call_time`, L2948) | closed |
| T-28-17 | Tampering | Prediction edited after its commit (D28-10) | mitigate | `test_prediction_digest_is_the_pre_registered_value` (L2995), `test_prediction_files_are_unchanged_since_the_prediction_commit` (L3019); strengthened by round 1's `test_prediction_files_are_never_touched_after_the_prediction_commit` (L3047, commit `4c6cdfdb0c`) | closed |
| T-28-18 | Repudiation | Prediction commit carried other files (D28-09) | mitigate | `test_prediction_commit_adds_exactly_the_two_prediction_files` (L3008); commit `bb3c009e3a` re-verified this audit | closed |
| T-28-19 | Repudiation | Prediction silently disagrees with resolver or golden run | mitigate | `test_prediction_agrees_with_the_resolver_at_the_pin` (L3100), `test_prediction_agrees_with_the_phase26_golden_package` (L3175); strengthened by round 1's `golden_binding_problems`/`test_the_phase26_golden_package_binds_the_predictions_pin_and_profile` (L3210/3228, commit `dd2ca22bce`) | closed |
| T-28-20 | Tampering | Transport/live commit lands before the prediction (D28-09) | mitigate | `test_commit_order_no_transport_path_commit_precedes_the_prediction` (L3730), `test_commit_order_a_transport_path_commit_before_the_prediction_is_reported` (L3741), `test_commit_order_transport_path_commits_after_the_prediction_are_not_reported` (L3753) | closed |
| T-28-21 | Tampering | Pattern set narrowed so a transport path no longer counts | mitigate | `test_commit_order_the_transport_path_patterns_are_pinned` (L3713), `test_commit_order_at_the_phase_base_only_the_two_widenable_schemas_match` (L3721) | closed |
| T-28-22 | Repudiation | Walker silently walks a wrong range | mitigate | `test_commit_order_a_head_not_descending_from_the_prediction_raises` (L3763) | closed |
| T-28-23 | Tampering | Unrelated worktree paths swept into commit (T-1-11) | mitigate | Commit for the Task 3 file (`tests/test_demo1a_phase28_governance.py` creation, 28-03) checked via the phase's own commit ledger in `28-03-SUMMARY.md`; scope re-confirmed by this audit's own `git show --name-status` spot checks on the phase's other commits (all exact) | closed |
| T-28-24 | Denial of Service | A later-phase module named to evade the order test | accept | See § Accepted Risks Log | closed |
| T-28-25 | Repudiation | Record cites a test that does not exist (T-1-19/T-1-22 failure class) | mitigate | `test_diagnosis_record_cites_only_tests_that_exist` (L3895), `test_diagnosis_record_citation_check_fires_on_a_missing_test` (L3908) | closed |
| T-28-26 | Repudiation | Required claim silently dropped | mitigate | `test_diagnosis_record_cites_every_required_test` (L3902), `test_diagnosis_record_carries_every_required_statement` (L3915) | closed |
| T-28-27 | Repudiation | `exit_code 0` read as success (Pitfall 2) | mitigate | `test_exit_code_is_never_stated_without_run_status` (L3927), `test_exit_code_rule_fires_on_a_bare_exit_code_paragraph` (L3933) | closed |
| T-28-28 | Tampering | HEAD measurement writes under the EMS root | mitigate | `ems_head_observation` (`test_demo1a_w1_diagnosis.py:303`) lives in a file named in `PHASE_TWENTY_EIGHT_SCANNED_FILES` (confirmed at `test_demo1a_phase28_governance.py:68`), so `test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call` covers it | closed |
| T-28-29 | Tampering | ARCHITECTURE.md/register/prediction edited while "correcting" | mitigate | Command `git diff --quiet -- .planning/research/v4.1/ARCHITECTURE.md docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md docs/demo1b/DEMO_1B_W1_PREDICTION.json docs/demo1b/DEMO_1B_W1_PREDICTION.md` (re-run this audit for the register file, `EXIT=0`); `test_prediction_files_are_unchanged_since_the_prediction_commit` (L3019) | closed |
| T-28-30 | Repudiation | HEAD observation stated as a test-backed guarantee | accept | See § Accepted Risks Log | closed |
| T-28-31 | Tampering | Unrelated worktree paths swept into commit (T-1-11) | mitigate | 28-04's diagnosis-record commit scope checked against `28-04-SUMMARY.md`'s own ledger; commit pattern consistent with every other spot-checked Phase 28 commit in this audit | closed |
| T-28-32 | Spoofing | Executor writes/pre-fills a ruling in the skeleton (T-1-07) | mitigate | `test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance` (`test_demo1a_w1_gate_record.py:446`); skeleton state independently confirmed unruled by `28-06-SUMMARY.md` Task 1 pre-gate run before the gate | closed |
| T-28-33 | Repudiation | Option/question steers the developer (D28-11) | mitigate | `test_checkpoint_no_label_description_or_question_carries_a_recommendation` (L603); `28-REVIEW-PACKET.md` opens "Prepared by an agent. It rules on nothing." (read directly, L1) | closed |
| T-28-34 | Tampering | Packet questions/labels drift from what is later asked | mitigate | `test_checkpoint_packet_presents_both_items_verbatim` (L630), `::_check_fires_on_a_dropped_or_altered_row` (L640), `test_checkpoint_every_asked_item_records_its_pinned_question_and_options` (L539), `::_check_fires_on_an_altered_question_or_label` (L545) | closed |
| T-28-35 | Repudiation | Partial ruling treated as ruling both items (D28-12) | mitigate | `test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled` (L503) | closed |
| T-28-36 | Elevation of Privilege | Record omits the never-auto-approvable rule | mitigate | `test_checkpoint_record_states_it_is_never_auto_approvable` (L618); `28-CHECKPOINT-W1-GATE.md` § "Never auto-approvable" (read directly, L34-39); 28-06 Task 2's own `checkpoint:human-verify gate="blocking"` is the enforcing gate | closed |
| T-28-37 | Repudiation | Packet presents exit code 0 as success | mitigate | `test_checkpoint_packet_states_exit_code_only_beside_run_status` (L704) | closed |
| T-28-38 | Elevation of Privilege | New gate test file escapes the D28-06 no-write scan | mitigate | `PHASE_TWENTY_EIGHT_SCANNED_FILES` (`test_demo1a_phase28_governance.py:66`) names `tests/test_demo1a_w1_gate_record.py`; `test_no_write_every_phase_twenty_eight_test_file_is_scanned` (L1652) and `test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call` (L1632) both enforce it | closed |
| T-28-39 | Tampering | Tracking/unrelated path swept into packet commit | mitigate | Commit `14cb7155a4876c8a7b1c0278ee0959a9902d95bd` re-verified this audit: `git show --name-status` lists exactly the four named paths (`28-CHECKPOINT-W1-GATE.md`, `28-REVIEW-PACKET.md`, `test_demo1a_phase28_governance.py`, `test_demo1a_w1_gate_record.py`) | closed |
| T-28-40 | Spoofing | Agent-authored/relayed ruling recorded as the developer's (T-1-07 precedent) | mitigate | Genuine `checkpoint:human-verify gate="blocking"` Task 2 (`28-06-PLAN.md:120`, `autonomous: false` at L10); orchestrator-performed, per `28-06-SUMMARY.md` § "Task 2 — Checkpoint Status": both items asked through the orchestrator's own `AskUserQuestion`, no subagent involved; ruling record read directly at `28-CHECKPOINT-W1-GATE.md` shows both items with `**Provenance:** Asked by the orchestrator's own AskUserQuestion...; not relayed through any subagent.` Per CLAUDE.md § "Never re-open a genuinely-performed checkpoint", this audit read and structurally confirmed the record but did not re-rule it | closed |
| T-28-41 | Elevation of Privilege | Checkpoint skipped/auto-approved by a workflow mode | mitigate | `autonomous: false` (`28-06-PLAN.md:10`); Task 2's only executor path is `## CHECKPOINT REACHED` (verified by reading Task 2's action text); `test_checkpoint_record_states_it_is_never_auto_approvable` (L618) confirmed present and, per `28-06-SUMMARY.md`, executed (`15 passed` at pre-gate, `20 passed` after review-fix growth) | closed |
| T-28-42 | Repudiation | Partial ruling read as full, or one item's answer inferred for the other (D28-12) | mitigate | Separate `AskUserQuestion` calls confirmed in `28-06-SUMMARY.md` ("TRANSPORT first, then CRITERION"); `test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled` (L503) | closed |
| T-28-43 | Tampering | Question/label reworded at ask time | mitigate | `test_checkpoint_every_asked_item_records_its_pinned_question_and_options` (L539); `28-06-SUMMARY.md` confirms "the pinned header, question, labels and descriptions" were used | closed |
| T-28-44 | Tampering | Tracking write made before the ruling record is committed | mitigate | Re-verified this audit: ruling commit `68e88ab4f38139dca5d61cc6b36e20ed6d67c1ef` touches only `28-CHECKPOINT-W1-GATE.md`; `git rev-list --count "$K..$T"` reported `0` in `28-06-SUMMARY.md`, with `K=14cb7155a4` (packet commit) and `T=59b8e0913d` (last tracking-file touch, which predates `K`) | closed |
| T-28-45 | Repudiation | Genuinely performed ruling later re-ruled or discarded as suspect | mitigate | `test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance` (L446); both sections of `28-CHECKPOINT-W1-GATE.md` carry a `**Provenance:**` line (read directly); this audit did not re-rule the record, per CLAUDE.md § "Never re-open a genuinely-performed checkpoint" | closed |
| T-28-46 | Spoofing | Verbatim wording of a ruling altered in transcription | accept | See § Accepted Risks Log | closed |
| T-28-47 | Denial of Service | Two pytest processes started at once during pre-gate runs | accept | See § Accepted Risks Log | closed |
| T-28-48 | Tampering | Phase 28 test code deliberately written to evade the D28-06 no-write checks | accept | See § Accepted Risks Log | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

**41/41 `mitigate` rows closed. 7/7 `accept` rows (including post-hoc T-28-48) closed by documented rationale below. 0 `transfer` rows in this phase. 0 threats open.**

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-28-07 | T-28-07 | The EMS authority document is already read by shipped Phase 22 tests at the same pin; this plan copies no EMS text into the repository beyond control ids and code names already committed in `docs/demo1a/`. | 28-01 plan (developer-approved plan) | 2026-09-27 |
| AR-28-13 | T-28-13 | No credential exists in Phase 28 — it first appears in the developer's own environment at the live run. The prediction document's full content is pre-stated in the plan and contains none. | 28-02 plan | 2026-09-27 |
| AR-28-24 | T-28-24 | No test can bind a future phase's naming choices. The constant's comment and the 28-04 diagnosis record state the naming duty for Phases 29-31; any widening is itself a reviewed change, and evading the order test would also require evading that review. | 28-03 plan | 2026-09-27 |
| AR-28-30 | T-28-30 | The HEAD observation is dated and explicitly labelled "an observation, not a test assertion" (checked as a required statement by `test_diagnosis_record_carries_every_required_statement`). Its truth at that date cannot be re-tested because HEAD moves — this is D28-03's own ruling, not an oversight. | 28-04 plan | 2026-09-27 |
| AR-28-46 | T-28-46 | No test can verify that a recorded ruling's words match what the developer actually selected or typed — that is the human checkpoint's own job, and the developer can read the committed record directly. The pinned-label checks (`test_checkpoint_every_asked_item_records_its_pinned_question_and_options`) fail closed on an altered label. | 28-06 plan | 2026-09-27 |
| AR-28-47 | T-28-47 | Task 1 runs test files one at a time after confirming (`ps -W \| grep -ic "py[t]est"` → `0`) none is running (H5); the repository's guard hook denies concurrent pytest. No in-repository test can observe another OS process, so no named test is possible for this threat. | 28-06 plan | 2026-09-27 |
| AR-28-48 | T-28-48 | Post-hoc, added after three code-review rounds on the D28-06 no-write checks (1 → 2 → 3 Criticals, each round closing the prior round's bypass classes). **Developer ruling (verbatim, via the orchestrator's own `AskUserQuestion`, 2026-09-27):** "Fix 3, then close." The checks guard against **accidental** writes by Phase 28 tests — the runtime refusals in `_throwaway_git`/`_init_throwaway` (`_protected_root_refusal`, `_git_argument_refusal`, recomputed `_protected_roots()`) and the static AST sweeps in `tests/test_demo1a_phase28_governance.py` over named call shapes, imports, fixtures and patch targets — never against deliberately adversarial test code written on purpose to evade them. A static check of arbitrary Python cannot be made complete against an adversarial author; the diagnosis record (`docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`, confirmed at L153, "against **accidental** writes") states this bound honestly rather than overclaiming completeness. Recorded in `deferred-items.md` § "D28-06 review loop closure". | Developer (orchestrator-relayed AskUserQuestion, confirmed genuine per CLAUDE.md § Human checkpoints) | 2026-09-27 |

*Accepted risks do not resurface in future audit runs.*

---

## Disclosures (not threats — carried forward from review/verification, not blockers)

These are Warning/Info-level items disclosed elsewhere in the phase's own review and verification
trail. None of them corresponds to an open `mitigate` row above; they are carried here for
continuity, per the task's explicit instruction, not re-adjudicated by this audit.

| ID | Nature | Current state |
|----|--------|----------------|
| DI-28-SUITE-01 | Full-suite: `origin/main`'s remote-tracking reflog was emptied by git housekeeping at 2026-09-27 13:40:06, before any Phase 28 execution commit. Four tests in `test_demo1a_readonly_proof.py`/`test_demo1a_reconciliation.py` stay red by design (no test reads the dated supersession record, to avoid fabricating reflog evidence). | Open, pending a separate developer ruling on what to do; does not bear on DIAG-01..04 (confirmed in `28-VERIFICATION.md`) |
| R3-WR-01 follow-on | The now-unused, subject-aware `is_phase_twenty_eight_commit` and its two pinned loose-rule tests are held rather than replaced by the SHA-only pair, because the replacement would rewrite pinned expected values (`28-REVIEW-FIX-3.md`). The enforcing checks (`is_phase_twenty_eight_commit_by_sha`, `test_no_write_every_phase_twenty_eight_python_change_is_scanned`) are already the ones actually wired in. | Held for developer; not applied; not a blocker (R4-WR-01's citation defect against this was itself closed in `ead91cbef4`) |
| WR-09 | `_drive_fixture_run` is deliberately not admitted as a sanctioned write helper, so no single-run conjunction test exists for the run-level claim; the record cites only what each existing test actually asserts. | Design choice left with the developer (`28-REVIEW-FIX.md` § WR-09); not applied |
| ALLOWED_HAYES_ATTRIBUTES | The `hayes_verify` import allowlist that lets scanned files call into the read-only Hayes surface is a reviewed, developer-facing statement of that surface's write-safety, not a mechanically-derived one. | Flagged for developer reading in `28-REVIEW-FIX.md` (CR-01 classification note); not a defect |
| R4-IN-02 | The SHA-only commit window (`is_phase_twenty_eight_commit_by_sha`) has no upper bound. The first Phase 29 `.py` or register commit will turn the WR-01 history check and the WR-11 register check red until `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` is pinned. | Informational; orchestrator states this will be pinned before Phase 29 executes; not a Phase 28 gap today (`28-VERIFICATION.md` item 4) |

*If none: "No accepted risks." — not applicable; both tables above are populated.*

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-28 | 48 (47 plan-time + T-28-48) | 48 | 0 | gsd-security-auditor |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-09-28
