---
phase: 68
slug: fetch-command-offline-end-to-end
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-01
---

# Phase 68 — Validation Strategy

> This is the per-phase validation contract for feedback sampling during execution. It derives from
> 68-RESEARCH.md § Validation Architecture and the rulings R68-01..05 (68-PLAN-RULINGS.md).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 with `-p tests.aa4_suite_netblock` |
| **Config file** | `pyproject.toml` (`testpaths = ["tests"]`; it owns `--basetemp`, so never pass `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_riskmvp_fetch.py` |
| **Full suite command** | None in this phase. The six governed shards run in Phase 69 only (Q8). |
| **Estimated runtime** | Quick run under 60 s. The SC3 set takes about 30 s and the crash matrix about 280 s (background). |

---

## Sampling Rate

- **After every task commit:**
  - `tests/test_riskmvp_fetch.py`
  - the gate nodes the task can affect (68-RESEARCH.md § 4.4)
  - `tests/test_lint_line_length_regression.py`
- **After every plan wave:**
  - the SC3 set
  - the DEMO-0 set (background)
  - the consumption-sweep node
  - the regen node
  - the shard-partition nodes
- **Before `/gsd-verify-work`:** the phase-end node compare against BASE65, in the 67-12 shape.
- **Max feedback latency:** 900 s per background group (X67-08 precedent).

---

## Per-Task Verification Map

The planner fills in task IDs. These are the requirement-to-test rows every plan must cover.

| Requirement | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|-------------|-----------------|-----------|-------------------|-------------|--------|
| DFETCH-01 / SC1 | Only GETs, on the ruled paths, in the ruled order | unit | `tests/test_riskmvp_fetch.py::test_the_fetch_issues_only_get_requests_on_the_ruled_paths` | ❌ W0 | ⬜ pending |
| D68-06a / R68-01 | An off-allowlist repository, commit or method is refused before any request | unit | `::test_an_off_allowlist_request_is_refused_before_any_request` | ❌ W0 | ⬜ pending |
| D68-06b | A missing or empty token is refused before any opener call | unit | `::test_a_missing_or_empty_token_is_refused_before_any_opener_call` | ❌ W0 | ⬜ pending |
| D68-06c | Error replies and redirects are refused, leaving no set and no temp sibling | unit | `::test_error_replies_are_refused_and_leave_no_set` | ❌ W0 | ⬜ pending |
| D68-06d | A blob whose bytes do not match its sha is refused, and nothing is written | unit | `::test_a_blob_not_matching_its_sha_is_refused_and_no_set_is_written` | ❌ W0 | ⬜ pending |
| R68-04 | Zero or several workflow blobs is refused before any blob GET | unit | `::test_zero_or_several_workflow_blobs_are_refused` (name is the planner's) | ❌ W0 | ⬜ pending |
| D68-03 | Exactly one `os.environ` read, in `main()` | AST | `::test_the_token_is_read_only_in_main_from_the_named_variable` | ❌ W0 | ⬜ pending |
| D68-09 | The token variable name is pinned and differs from `HAYES_DEMO1B_GITHUB_TOKEN` | unit | `::test_the_token_variable_name_is_pinned` | ❌ W0 | ⬜ pending |
| D68-10 | An existing `--out` is refused | unit | `::test_an_existing_output_directory_is_refused` | ❌ W0 | ⬜ pending |
| D68-11 | Prints the path and the sha256; the token never appears | unit | `::test_main_prints_the_set_path_and_its_sha256`, `::test_no_exit_path_prints_or_writes_the_token` | ❌ W0 | ⬜ pending |
| D68-12 / R68-03 | `python -m` only; `--out` and `--fixture-dir` are absolute; `pyproject.toml` unchanged | AST + cmd | `::test_the_command_is_a_python_m_module`; `git diff --quiet <PLAN_BASE> -- pyproject.toml` | ❌ W0 | ⬜ pending |
| SC1 | No Phase 68 test opens a socket (committed check with a planted control) | unit | `::test_no_phase_68_test_opens_a_socket` | ❌ W0 | ⬜ pending |
| SC2 | The fetch output is accepted unchanged by `--retained-set`; digest `97cf9d45…` | integration | `::test_the_fetch_output_is_accepted_unchanged_by_the_retained_set_flag` | ❌ W0 | ⬜ pending |
| R68-01 | The narrowed transport allows nothing the DEMO-1B allowlist refuses; the `materialise` copy equals the verifier's | unit | `::test_the_fetch_allowlist_only_narrows_the_transport`, `::test_the_materialise_copy_equals_the_verifier_s` | ❌ W0 | ⬜ pending |
| DE2E-01 / SC4 / R68-02 | Offline run is SEALED; package `4c98135d…`; manifest pin 1544dc1; indirect retained chain; "not a live assessment" | e2e (offline) | `::test_the_fetch_output_seals_offline_through_the_run_service` | ❌ W0 | ⬜ pending |
| Load-bearing | The commit narrowing and the out-exists refusal, each disarmed in memory, must fail with AssertionError | unit | `::test_the_commit_narrowing_is_load_bearing`, `::test_the_existing_output_refusal_is_load_bearing` | ❌ W0 | ⬜ pending |
| SC3 | LIVE-04, the no-network gates and the crash-matrix lists are unchanged | existing + cmd | The SC3 set + crash matrix (background) + `git diff --quiet <PLAN_BASE> --` over those files and `demo1b_github_transport.py` | ✅ | ⬜ pending |
| R68-05 | Tripwire 61 -> 62 with the name, in the module's commit | existing (ruled edit) | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | ✅ | ⬜ pending |
| SC5 | No other outcome changes against BASE65 | compare | Phase-end compare (67-12 shape) | ✅ | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] The Phase 68 seam section (R68-05) appended verbatim to `.planning/v6.6-DISPATCH-RULE.md`, committed first and alone. CHECK66 must read `PROBLEMS 0` and `SELF-TEST 58/58`.
- [ ] `tests/test_riskmvp_fetch.py` and its shard-6 row in `tests/suite_shards.json`, with all counts re-recorded in the same commit (R66-D13).
- No framework install is needed.

---

## Manual-Only Verifications

All phase behaviors have automated verification. No live run is permitted (CLAUDE.md § Scope).

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 900s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
