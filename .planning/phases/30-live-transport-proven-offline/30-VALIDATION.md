---
phase: 30
slug: live-transport-proven-offline
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-09-28
audited: 2026-10-03
audit_authority: "v4.1 close ruling C4 (.planning/v4.1-CLOSE-RULINGS.md) -- retroactive Nyquist audit"
---

# Phase 30 -- Validation Strategy

> Per-phase validation contract. Seeded as a draft on 2026-09-28; this is a **retroactive** audit
> written 2026-10-03 after the phase closed, under developer ruling C4 ("Close process gaps first
> (Recommended)"). It maps each requirement and ROADMAP success criterion to the automated test that
> covers it, and re-runs the phase's own test files. It re-rules nothing. The developer rulings the
> phase relied on (D30-03/D30-04 endpoints, D30-08, DI-30-R4-01 "Confirm all 9") are cited from
> `30-VERIFICATION.md` and `deferred-items.md`, not re-opened.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (stdlib only; no new dependency) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]`; the netblock is opt-in and always passed |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_live_target_resolution.py tests/test_demo1b_live_repository_evidence_provider.py tests/test_demo1b_live_platform_evidence_provider.py tests/test_demo1b_retained_response_writer.py tests/test_demo1b_retained_response_replay_provider.py tests/test_demo1b_evidence_acquisition.py tests/test_demo1b_live_assessment_run.py` (background it; about 6 min) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests` (background; 1-8 h; not run by this audit) |
| **Measured (audit)** | 171 passed in 369.61 s, one process, 2026-10-03 |

---

## Requirement Coverage

| Requirement | Verdict | Covering test(s) |
|-------------|---------|------------------|
| TRANSPORT-01 | COVERED | `tests/test_demo1b_live_repository_evidence_provider.py`: `test_the_walk_requests_commit_then_tree_then_blobs_and_never_a_ref`, `test_a_ref_name_or_short_sha_is_refused_at_construction`, `test_the_recorded_commit_tree_blob_walk_yields_the_fixture_shaped_envelope`; `tests/test_demo1b_live_target_resolution.py::test_the_resolver_never_resolves_a_branch_or_ref_name`; `tests/test_demo1b_github_transport.py::test_the_url_builders_require_a_full_sha_and_have_no_default`. |
| TRANSPORT-02 | COVERED | `tests/test_demo1b_live_platform_evidence_provider.py`: `test_ctrl_022_reads_only_the_ruled_repository_metadata_endpoint`, `test_ctrl_042_reads_workflow_files_through_commit_tree_blob`, `test_ctrl_042_evidence_source_class_is_platform_not_repository`; `tests/test_demo1b_github_transport.py::test_the_required_token_permissions_are_pinned_to_contents_and_metadata_read`. Endpoints ruled D30-03/D30-04. |
| TRANSPORT-03 | COVERED | `tests/test_demo1b_github_transport.py`: `test_the_http_verb_allowlist_is_pinned_to_exactly_get`, `test_any_host_other_than_the_api_host_is_refused`, `test_only_the_four_ruled_repository_paths_are_admitted`. |
| TRANSPORT-04 | COVERED | `tests/test_demo1b_live_assessment_run.py::test_no_token_shaped_string_appears_in_any_classified_error_or_retained_artifact`, `::test_the_token_sweep_fires_on_a_planted_token` (non-vacuity), `::test_the_run_entry_accepts_no_token_or_environment_argument`; `tests/test_demo1b_github_transport.py::test_redaction_no_token_shaped_string_reaches_a_response_error_or_repr`; `tests/test_demo1b_retained_response_writer.py::test_the_provenance_record_never_carries_the_request_or_a_token`; `tests/test_demo1b_phase30_governance.py::test_no_demo1b_module_reads_the_environment_logs_or_prints`. |
| TRANSPORT-05 | COVERED | `tests/test_demo1b_github_transport.py::test_every_classified_status_is_returned_once_and_never_retried`; `tests/test_demo1b_live_repository_evidence_provider.py::test_acquisition_incomplete_rate_limit_is_a_read_error_never_absence`, `::test_acquisition_incomplete_truncated_tree_is_a_read_error_never_missing_paths`, `::test_acquisition_incomplete_tree_without_a_boolean_false_truncated_is_a_read_error`, `::test_each_failure_is_fetched_once_and_never_retried`; platform provider twins of the same; `tests/test_demo1b_live_assessment_run.py::test_every_provider_reachable_chain_refusal_is_a_governed_stop_with_its_own_exit_code`, `::test_an_acquisition_rate_limit_is_a_governed_stop_with_its_own_exit_code`, `::test_an_acquisition_truncated_tree_is_a_governed_stop_with_its_own_exit_code`. |
| TRANSPORT-06 | COVERED | `tests/test_demo1b_retained_response_writer.py::test_every_response_is_retained_with_its_provenance`, `::test_the_retaining_fetch_retains_once_per_call_in_order`; `tests/test_demo1b_live_assessment_run.py::test_every_raw_response_of_the_run_is_retained_under_the_run_directory`, `::test_the_live_package_replays_from_retained_responses_alone`. |
| TRANSPORT-07 | COVERED | `tests/test_demo1b_github_transport.py::test_an_unstubbed_fetch_is_refused_by_the_netblock`; `tests/test_demo1b_phase30_governance.py::test_every_demo1b_test_file_names_the_netblock_flag`, `::test_demo1b_network_capable_imports_are_confined` (one sanctioned network entry; `subprocess` among the confined imports). Client shape (stdlib `urllib`) put to and ruled by the developer in the phase. |

## ROADMAP Success Criteria Coverage

| # | Criterion (short) | Verdict | Evidence |
|---|-------------------|---------|----------|
| 1 | Repository provider: commit, tree, blobs at the pinned SHA; no ref name | COVERED | TRANSPORT-01 row |
| 2 | Platform provider serves CTRL-022 and CTRL-042 from the ruled endpoints, narrowest permissions | COVERED | TRANSPORT-02 row |
| 3 | GET-only, ruled paths only; other verb or host refused (`test_the_http_verb_allowlist_is_pinned_to_exactly_get`) | COVERED | TRANSPORT-03 row |
| 4 | No credential-shaped string in any package, record, log or exception; credential read only in the developer's command | COVERED | TRANSPORT-04 row |
| 5 | Every failure a classified read error and governed stop, never retried; raw responses retained; no network in tests, netblock covers the client | COVERED | TRANSPORT-05, -06, -07 rows |

---

## Per-Task Verification Map

| Task | Req / Decision | Automated Command | Status |
|------|----------------|-------------------|--------|
| 30-01 | TRANSPORT-03/04/07 | `... tests/test_demo1b_github_transport.py` | green |
| 30-02 | TRANSPORT-07, D30-07 | `... tests/test_demo1b_phase30_governance.py` | green |
| 30-03 | TRANSPORT-01/05 | `... tests/test_demo1b_live_target_resolution.py` | green |
| 30-04 | TRANSPORT-01/02/05 | `... tests/test_demo1b_live_repository_evidence_provider.py tests/test_demo1b_live_platform_evidence_provider.py` | green |
| 30-05 | TRANSPORT-06 | `... tests/test_demo1b_retained_response_writer.py tests/test_demo1b_retained_response_replay_provider.py` | green |
| 30-06 | D30-09, TRANSPORT-05 | `... tests/test_demo1b_evidence_acquisition.py` | green |
| 30-07 | D30-09/11, TRANSPORT-04/05/06/07 | `... tests/test_demo1b_live_assessment_run.py` (background) | green |
| 30-08 | regression sampling | recorded in `30-VERIFICATION.md` (DEMO-0, certification, governance); not re-run here | green (recorded) |

`...` = `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`.

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements. The eight test files, the Phase 30 governance
file, `tests/demo1b_recorded_github.py` and `tests/fixtures/demo1b/transport/` exist and ran green. This
audit added no test.

---

## Manual-Only Verifications

None required by any requirement. All phase behaviours have automated verification. (The nine review
fixes marked "requires human verification" were confirmed by the developer, "Confirm all 9",
`deferred-items.md` DI-30-R4-01; cited, not re-ruled.)

---

## Validation Audit 2026-10-03

| Metric | Count |
|--------|-------|
| Requirements mapped | 7 (TRANSPORT-01 to TRANSPORT-07) |
| ROADMAP criteria mapped | 5 |
| COVERED | 12 |
| PARTIAL | 0 |
| MISSING | 0 |
| Tests added | 0 |

Re-run (one process, `-p tests.aa4_suite_netblock`, nine phase test files): `171 passed in 369.61s (0:06:09)`.
The 30-08 DEMO-0 and certification regression is cited from `30-VERIFICATION.md`, not re-run (the
DEMO-0 files are out of this audit's remit).

## Validation Sign-Off

- [x] All tasks have automated verify
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references (none)
- [x] No watch-mode flags
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** audited 2026-10-03 (retroactive, under ruling C4). Agent audit; not a developer ruling.
