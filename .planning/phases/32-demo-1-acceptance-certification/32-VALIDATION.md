---
phase: 32
slug: demo-1-acceptance-certification
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-10-02
audited: 2026-10-03
audit_authority: "v4.1 close ruling C4 (.planning/v4.1-CLOSE-RULINGS.md) -- retroactive Nyquist audit"
---

# Phase 32 -- Validation Strategy

> Per-phase validation contract. Seeded as a draft on 2026-10-02; this is a **retroactive** audit
> written 2026-10-03 after the phase closed, under developer ruling C4 ("Close process gaps first
> (Recommended)"). It maps each requirement and ROADMAP success criterion to the automated test or
> recorded human ruling that covers it, and re-runs the phase's own test files. It re-rules nothing:
> the acceptance ruling is cited from `32-CHECKPOINT-ACCEPTANCE-GATE.md` (committed alone at
> `fc2ac0c888`), not re-opened or re-verified. No network, no live run, nothing written under `evidence/`.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (`pyproject.toml` `[tool.pytest.ini_options]`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_package_replay.py tests/test_demo1b_acceptance_packet.py tests/test_demo1b_acceptance_gate_record.py` (background it; about 1.6 min) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` (background; 1-8 h; not run by this audit; recorded at phase close: `9 failed, 4974 passed, 1 skipped`, the known nine) |
| **Measured (audit)** | 105 passed in 98.07 s, one process, 2026-10-03; 0 skipped, so the real-package replay and rebuild tests ran |

---

## Requirement Coverage

| Requirement | Verdict | Covering test(s) |
|-------------|---------|------------------|
| ACCEPT-01 | COVERED | `tests/test_demo1b_live_package_replay.py`: `test_the_sealed_live_package_replays_byte_identically_from_its_retained_responses` (real package, netblock asserted on), `test_the_replay_reproduces_a_synthetic_run_byte_for_byte` (always-on mechanism), `test_a_tampered_retained_body_fails_the_replay`, `test_a_present_but_wrong_run_directory_fails_and_never_skips`, `test_every_skip_in_this_file_is_guarded_by_the_absence_predicate`, `test_the_sealed_tree_is_byte_identical_before_and_after_a_replay`, `test_the_replay_record_validates_against_its_closed_schema`, `test_the_committed_replay_record_equals_a_fresh_replay_report`, `test_the_head_injection_is_load_bearing_and_named_in_the_report`, `test_the_clock_injection_is_load_bearing_and_named_in_the_report`. |
| ACCEPT-02 | COVERED | `tests/test_demo1b_acceptance_packet.py`: `test_the_packet_validates_against_its_closed_schema`, `test_the_committed_packet_equals_a_rebuild_from_the_sealed_package`, `test_the_comparison_covers_every_registered_field_and_has_no_summary`, `test_the_three_run_observations_are_rederived_from_the_package`, `test_every_required_disclosure_is_present_and_cited`, `test_every_disclosure_quote_is_verbatim_in_its_cited_source`, `test_every_object_schema_declares_additional_properties_false`, `test_every_object_level_rejects_an_undeclared_key`, `test_no_schema_property_name_is_score_grade_percentage_or_compliance_shaped`, `test_the_schema_admits_integers_only_at_the_pinned_pointers`, `test_no_packet_text_carries_the_pinned_vocabulary_beyond_the_counted_exceptions` with `test_the_vocabulary_sweep_fires_on_a_planted_term`, `test_the_packet_carries_no_retained_body_bytes` with `test_the_body_sweep_fires_on_a_planted_slice`, `test_the_markdown_view_is_generated_from_the_packet`, `test_the_committed_packet_has_no_different_row`. |
| ACCEPT-03 | COVERED (automated structure) + recorded human ruling | `tests/test_demo1b_acceptance_gate_record.py`: `test_an_accepted_record_without_the_verbatim_ruling_is_refused`, `test_the_acceptance_record_schema_is_closed_at_every_level`, `test_every_acceptance_constraint_is_load_bearing`, `test_the_acceptance_state_is_a_function_of_the_acceptance_item_alone`, `test_the_acceptance_record_binds_to_the_ruling_commit_the_packet_and_the_replay_record`, `test_a_committed_acceptance_record_follows_the_committed_checkpoint_ruling`, `test_every_acceptance_record_follows_the_ruling_and_sits_at_the_canonical_path`, `test_the_acceptance_record_is_judged_against_the_checkpoint_committed_at_head`, `test_an_acceptance_kind_record_anywhere_but_the_canonical_path_is_refused`, `test_the_phase_close_condition_follows_the_acceptance_item`, `test_checkpoint_record_states_it_is_never_auto_approvable`. Manual: ACCOUNTED, TRACEABLE and ACCEPTANCE ruled by the developer through the orchestrator's own AskUserQuestion, record committed alone at `fc2ac0c888`. Cited, never re-ruled. |

## ROADMAP Success Criteria Coverage

| # | Criterion (short) | Verdict | Evidence |
|---|-------------------|---------|----------|
| 1 | Named replay test: the live package reproduces from retained responses alone, no network, PACKAGE-03 byte-identity | COVERED | ACCEPT-01 row. Replay is "strict with disclosed injection" (clock and HEAD supplied from the sealed package, D32-19); the record names both injections, pinned by the two `..._injection_is_load_bearing_...` tests. |
| 2 | Packet: per-state counts, actual vs predicted, every disclosure; no aggregate-score or compliance field anywhere in the schema | COVERED | ACCEPT-02 row |
| 3 | Structural test: a sealed package is never recorded as accepted without the verbatim ruling | COVERED (automated) + recorded human ruling | ACCEPT-03 row. See caveat W-32-01 below. |

---

## Per-Task Verification Map

| Plan | Requirement | Automated Command | Status |
|------|-------------|-------------------|--------|
| 32-01 / 32-02 | ACCEPT-01 | `... tests/test_demo1b_live_package_replay.py` | green (26) |
| 32-03 / 32-04 / 32-05 / 32-11 | ACCEPT-02 | `... tests/test_demo1b_acceptance_packet.py` | green (39) |
| 32-06 / 32-07 / 32-10 | ACCEPT-03 | `... tests/test_demo1b_acceptance_gate_record.py` | green (40) |
| 32-08 | ACCEPT-03 (manual) | ruling record + gate-record tests | green + human ruling recorded |
| 32-09 | ACCEPT-03 | `... tests/test_demo1b_acceptance_gate_record.py::test_the_acceptance_record_binds_to_the_ruling_commit_the_packet_and_the_replay_record` | green |

`...` = `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`.

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements. The three test files, `tests/demo1b_acceptance_builder.py`,
`tests/demo1b_sealed_package.py`, the closed schemas, the disclosures file, the packet, the replay record and the
acceptance record exist and ran green. This audit added no test.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Record |
|----------|-------------|------------|--------|
| The acceptance ruling | ACCEPT-03 | CLAUDE.md § Human checkpoints: never auto-approved, never agent-authored | `32-CHECKPOINT-ACCEPTANCE-GATE.md`, committed alone at `fc2ac0c888`. Performed by the developer; cited, never re-ruled. |
| A "different" comparison row; a byte difference under replay | ACCEPT-02, ACCEPT-01 | D32-11, D32-19: developer-ruling stops | Neither arose: `test_the_committed_packet_has_no_different_row` and the replay record's `package_bytes_equal: true` show it. |

---

## Validation Audit 2026-10-03

| Metric | Count |
|--------|-------|
| Requirements mapped | 3 (ACCEPT-01 to ACCEPT-03) |
| ROADMAP criteria mapped | 3 |
| COVERED | 6 |
| PARTIAL | 0 |
| MISSING | 0 |
| Tests added | 0 |

Re-run (one process, `-p tests.aa4_suite_netblock`, three phase test files): `105 passed in 98.07s (0:01:38)`
(26 + 39 + 40, the expected counts). No skip.

**Caveat, disclosed and not a gap (W-32-01).** `32-VERIFICATION.md` § Disclosures item 4 carries review debt
R4-WR-01: the HEAD-bytes judgement silently skips a committed acceptance-kind record that does not decode or
whose suffix is not lowercase `.json`. It is not a route to an unsupported ACCEPTED record (the consumer's
`read_text` plus `json.loads` raises on such input, and a fresh checkout's flat sweep reports the canonical file
unparseable), and the criterion's own wording (a structural test that a package is never recorded accepted
without the ruling) is met by the tests listed. It is a known edge no test pins; if the developer wants it
pinned, that is a new test to be chosen, not written by this audit. The other carried review warnings (WR-03 to
WR-10, R2-WR-01 to R2-WR-05) are likewise disclosed in that report and are hardening of the tests, not unmet
requirements.

## Validation Sign-Off

- [x] All tasks have automated verify, or a recorded human ruling for the checkpoint task
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references (none)
- [x] No watch-mode flags
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** audited 2026-10-03 (retroactive, under ruling C4). Agent audit; not a developer ruling.
