---
phase: 30-live-transport-proven-offline
verified: 2026-09-30T02:23:37Z
verified_at_head: 9678ca7e08
status: passed
score: 5/5 roadmap success criteria verified; 7/7 TRANSPORT requirements satisfied (all 7 hand ticks earned); 45/45 plan must-have truths verified or covered
overrides_applied: 0
re_verification:
  previous_commit: b550280477
  previous_head_verified: 67c5f42c30
  previous_status: human_needed
  previous_score: 5/5 roadmap success criteria; 7/7 TRANSPORT; 45/45 plan truths
  gaps_closed: []
  human_items_resolved:
    - "Developer confirmation of the nine production-behaviour fixes (CR-01, WR-01..05, WR-07, R2-WR-01, DI-30-R2-01 ruling 1): resolved by the developer's recorded ruling \"Confirm all 9\" (deferred-items.md § DI-30-R4-01). Its stated condition, that P30R4-WR-01 is fixed as ruled, holds at HEAD."
  gaps_remaining: []
  regressions: []
---

# Phase 30: Live Transport, Proven Offline — Verification Report

**Phase goal:** Build a live, read-only GitHub REST transport: repository and platform evidence providers, a live
target resolver, and a writer that retains raw responses plus a provider that replays them. It must fit the
existing fixture-provider seam shapes exactly. Code must enforce GET-only acquisition and credential safety,
not just the credential's scope. It must be proven entirely against recorded responses and never run against a
live network connection in this phase.
**Verified:** 2026-09-30T02:23:37Z, against HEAD `9678ca7e08`
**Status:** passed. Every automated criterion is verified at HEAD. The previous report's only human item is
resolved by a recorded developer ruling (quoted below). No item that genuinely needs a human remains. The open
items listed under Disclosures are Info-level or unruled developer choices. None defeats a criterion.
**Re-verification:** Yes. The previous report was committed at `b550280477` (it verified `67c5f42c30`, status
`human_needed`). Since then there have been three confirmation reviews (30-REVIEW-3/4/5.md, 0 Critical each),
three fix rounds (30-REVIEW-FIX-4/5/6.md, commits `7822c9e4ba`..`c3872396f7`), the developer rulings recorded
in deferred-items.md (DI-30-SUITE-01 and DI-30-R4-01), and the hand tick of TRANSPORT-01..07 at `9678ca7e08`.

## Resolution of the previous human item

The previous report asked for developer confirmation of nine fixes labelled "fixed: requires human
verification". deferred-items.md § DI-30-R4-01 records the developer's selection, verbatim, asked through the
orchestrator's own AskUserQuestion on 2026-09-29:

> **The nine fixes marked "requires human verification"** (round 1: CR-01, WR-01..05 and WR-07;
> round 2: R2-WR-01; round 3: DI-30-R2-01 ruling 1): "Confirm all 9". Per the option asked,
> R2-WR-01 is confirmed on the basis that P30R4-WR-01 is fixed as ruled above.

The verifier did not author or infer this ruling. It only checked the ruling's stated condition. P30R4-WR-01
was ruled "Keep 13, record both (Recommended)". At HEAD the classification `except`
(`demo1b_evidence_acquisition.py:1210-1239`) keeps the stage's exit code and `stage_refusal`, and appends that
stage's own code as a limitation immediately before `RUN_UNCLASSIFIED_FAILURE`.
`test_a_classification_failure_package_names_both_the_stage_code_and_the_unclassified_code` pins both the exit-13
and the exit-9 case, and it passes. 30-REVIEW-5.md judged it CLOSED, and its mutant A8 (append skipped for exit 9
only) was KILLED. The condition holds, so the human item is closed. (The previous report also noted that D30-08's unattended-close
ruling meant the item need not block Phase 31 planning. That point is now moot, since the item is resolved.)

The same record carries the other DI-30-R4-01 rulings. The verifier checked each against the code:

| Ruling (verbatim selection) | Code at HEAD | Test | Status |
|---|---|---|---|
| P30R4-WR-01: "Keep 13, record both (Recommended)" | `:1210-1239` | `test_a_classification_failure_package_names_both_the_stage_code_and_the_unclassified_code` | Conforms |
| P30R3-WR-03: "Earlier stage's code (Recommended)" | `:1282`: `stage_exit_code if stage_exit_code != EXIT_OK else EXIT_RUN_FAILED`, `stage_refusal` kept, no package | `test_a_raising_finish_clock_keeps_an_earlier_stage_refusals_own_code` (exits 6, 7, 13, and since FIX-6 also 11, 8, 9, plus the no-refusal case giving 14) | Conforms. Verifier probe: target refused, then finish clock raises → exit 6, `TARGET_REPOSITORY_SUBSTITUTED`, `run_refusal=RUN_UNCLASSIFIED_FAILURE`, no package |
| Agent choices, all four ticked: "Start clock → exit 14", "EMS resolved twice", "exec in proxy test", "Target-refused + bad input" | `:971-976` start clock; `:1028-1042` pre-GET check running `_resolve_profiled_applicability` before the resolver, and again late at `:1144`; `tests/test_demo1b_github_transport.py:711` | `test_a_raising_start_clock_is_refused_before_any_fetch`, `test_a_bad_offline_run_input_is_refused_before_any_fetch`, `test_the_opener_carries_no_proxy_handler_even_with_a_proxy_configured` | Conforms. Probes: start clock raises → exit 14, `run_refusal=RUN_UNCLASSIFIED_FAILURE`, 0 GETs; `..` path → exit 14, 0 GETs, run root not created |

DI-30-SUITE-01 (credential-sweep fixes for T-5-45 and T-5-49) is carried from the previous report. It was applied
at `67c5f42c30`. The credential sweep passed again in the verifier's companion run below.

## Goal Achievement

### Observable Truths (ROADMAP success criteria, the contract)

Only `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_github_transport.py` and
`tests/test_demo1b_live_assessment_run.py` changed in `src/` and `tests/` since `b550280477`
(`git diff --stat b550280477 HEAD -- src tests schemas`). Every change was additive: `git diff -U0 b550280477
HEAD -- tests` shows **0 removed lines**. All 40 named tests cited below and in the review rounds still exist
(checked by `def` grep).

| # | Truth | Status | Evidence at HEAD |
|---|-------|--------|------------------|
| 1 | A named test proves the live repository provider acquires fixture-shaped evidence (commit, then tree, then blobs) at the pinned SHA only, and never resolves a branch or ref. | ✓ VERIFIED | The provider and transport files are unchanged since the previous verification: `demo1b_live_repository_evidence_provider.py:156-205` walks commit, then tree, then blobs; the constructor refuses a non-40-hex SHA (`:53-58`); `demo1b_github_transport.py:176-198` URL builders require a SHA. Named tests, all passing: `test_the_walk_requests_commit_then_tree_then_blobs_and_never_a_ref`, `test_a_ref_name_or_short_sha_is_refused_at_construction`, `test_the_envelope_keys_are_exactly_the_repository_seam_protocol`, `test_the_resolver_never_resolves_a_branch_or_ref_name`. Probe: 10 GETs, all under `/repos/oscarmackjr-twg/RiskMVP`, none a `/branches`, `/refs` or `main` URL. |
| 2 | A named test proves the live platform provider serves EMS-CTRL-022 and EMS-CTRL-042 from the endpoints the developer selected, under the narrowest token permissions. | ✓ VERIFIED | The file is unchanged. D30-03: CTRL-022 comes from `GET /repos/oscarmackjr-twg/RiskMVP`. D30-04: CTRL-042 comes from workflow blobs along commit, tree and blob. `REQUIRED_TOKEN_PERMISSIONS == ("Contents: read", "Metadata: read")`. Named tests: `test_ctrl_022_reads_only_the_ruled_repository_metadata_endpoint`, `test_ctrl_042_reads_workflow_files_through_commit_tree_blob`, `test_ctrl_042_evidence_source_class_is_platform_not_repository`, `test_the_required_token_permissions_are_pinned_to_contents_and_metadata_read`. All pass. |
| 3 | A named test (`test_the_http_verb_allowlist_is_pinned_to_exactly_get`) proves the transport issues GET only, to the ruled repository's API paths only, and refuses any other verb or host. | ✓ VERIFIED | `demo1b_github_transport.py` is byte-unchanged since the previous verification. The named test passes, as do `test_any_host_other_than_the_api_host_is_refused` and `test_only_the_four_ruled_repository_paths_are_admitted`. Probe: POST → `TRANSPORT_METHOD_REFUSED`, DELETE → `TRANSPORT_METHOD_REFUSED`, foreign host → `TRANSPORT_HOST_REFUSED`, `/branches/main` → `TRANSPORT_PATH_REFUSED`; token provider called 0 times. |
| 4 | A named test proves no credential-shaped string appears in any package, evidence record, log line or raised exception, and that the credential is read only in the command the developer runs. | ✓ VERIFIED | Named tests all pass: `test_no_token_shaped_string_appears_in_any_classified_error_or_retained_artifact`, `test_the_token_sweep_fires_on_a_planted_token`, `test_redaction_no_token_shaped_string_reaches_a_response_error_or_repr`, `test_the_provenance_record_never_carries_the_request_or_a_token`, `test_no_demo1b_module_reads_the_environment_logs_or_prints`, `test_the_credential_environment_variable_name_is_pinned`, `test_the_run_entry_accepts_no_token_or_environment_argument`. New refusal paths added since the previous verification record only `type(exc).__name__` (`:1211-1213`, `:1235`). Probe: 0 token or `Bearer` hits in the run directory; the token is absent from the result repr. Phase 30 proves no demo1b module reads the variable; the command that reads it is Phase 31's (ROADMAP Phase 31 SC2 names "the exact `!` command"). |
| 5 | A named test proves every acquisition failure (403, 404, rate limit, truncated or paginated-away listing) becomes a classified read error and a governed stop, never read as absence and never retried. It also proves every raw response is retained with provenance under the run's package directory, and that no phase test opens a network connection. | ✓ VERIFIED | The classification and no-retry surface (transport and providers) is unchanged. The run-level governed stop is now stronger: `test_every_provider_reachable_chain_refusal_is_a_governed_stop_with_its_own_exit_code` pins exit 13 for six more chain codes (P30R3-WR-06), and the post-GET classification block is governed (`:1164-1239`). Retention: one `RetainingFetch` at `:996`; `test_every_raw_response_of_the_run_is_retained_under_the_run_directory` passes. Offline: `test_an_unstubbed_fetch_is_refused_by_the_netblock`, `test_every_demo1b_test_file_names_the_netblock_flag` and `test_demo1b_network_capable_imports_are_confined` pass. Probe: blob 403 with rate limit → exit 13, `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`, package written, 0 results, blob fetched once, limitation names `RateLimited`; truncated tree → exit 13, 0 results; 301 → exit 6 `TARGET_REPOSITORY_SUBSTITUTED`; unstubbed opener → `URLError: NetworkAccessBlockedError`. |

**Score:** 5/5 roadmap success criteria verified.

**Paginated-away listing.** (Carried forward; the relevant code is unchanged.) None of the four ruled endpoints
paginates. The only listing is `git/trees/{sha}?recursive=1`, and GitHub signals an incomplete result there through
`truncated`. `read_tree` rejects every value except a boolean `false`, so a missing `truncated` key also fails.
CR-04 closed that gap, and `test_acquisition_incomplete_tree_without_a_boolean_false_truncated_is_a_read_error`
pins it. This is the whole "paginated-away" surface for the ruled endpoints.

### Plan must-have truths (30-01 .. 30-08), merged

The plans are unchanged since the previous verification. Each row was regression-checked against HEAD.

| Plan | Added truth | Status | Evidence |
|------|-------------|--------|----------|
| 30-01 | The recorded corpus is byte-pinned and self-consistent | ✓ | `tests/fixtures/demo1b` unchanged since `b550280477`; `test_the_recorded_corpus_is_byte_pinned_and_self_consistent` passes |
| 30-01 | Redirects are never followed; no ambient proxy is used | ✓ | Probe: the real `_OPENER.handlers` are `UnknownHandler, HTTPHandler, HTTPDefaultErrorHandler, FTPHandler, FileHandler, DataHandler, HTTPSHandler, _NoRedirectHandler, HTTPErrorProcessor`; no default `HTTPRedirectHandler`, no `ProxyHandler`. The proxy gate is now three tests, including the new behavioural backstop (see Disclosures) |
| 30-02 | D30-07 demo1b import gate; per-module exact import allowlist; netblock line in every demo1b test | ✓ | `test_demo1b_phase30_governance.py` unchanged and passes. The transport test file still imports no `urllib`, `http`, `socket`, `subprocess`, `importlib` or `types` (lines 16-30) |
| 30-03 | Five refusal codes in demo1a order, derived from the chain (D30-10) | ✓ | The resolver is unchanged; its tests pass |
| 30-05 | Confined writes; package written only when schema-valid | ✓ | The writer is unchanged; its tests pass; `write_live_package` at `:1350` |
| 30-05/07 | Q8 replay: byte-identical package from retained responses alone; every artifact consumed once | ✓ | `test_the_live_package_replays_from_retained_responses_alone` passes. Probe: replay exit 0, `package.json` byte-identical, `unconsumed=()` |
| 30-06 | Ten acquisition refusal codes derived from the chain; a `fixture:` record is refused; demo1a collectors consume the result unchanged | ✓ | `test_demo1b_evidence_acquisition.py` passes |
| 30-07 | D30-11 routing exemption (8 → 9) earned by `test_the_run_assigns_no_outcome_of_its_own` | ✓ | `tests/test_demo1a_profile_boundaries.py` unchanged since `b550280477` and passes; the earning test and its mutation control pass |
| 30-01..06 | D30-06: SEC-23-01 pins the full eight-name demo1b set at 43 | ✓ | `test_demo1a_profile_boundaries.py` unchanged; passes. No new `src/hayes_verify/demo1b_*` module was added |
| 30-08 | DEMO-0 files, DEMO-1A certification and the aa4 gates green; the netblock is byte-unchanged | ✓ (orchestrator's full-suite evidence plus verifier diff) | `git diff b550280477 HEAD -- tests/aa4_suite_netblock.py tests/test_aa4_suite_offline.py` is empty. The full-suite state is quoted below |

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo1b_github_transport.py` (458 lines) | GET-only, ruled-path transport, single urllib site | ✓ VERIFIED | Unchanged since the previous verification |
| `src/hayes_verify/demo1b_live_repository_evidence_provider.py` (224) | TRANSPORT-01 seam | ✓ VERIFIED | Wired at `run_live_assessment:1099-1104`, and pre-GET validation at `:1029-1033` |
| `src/hayes_verify/demo1b_live_platform_evidence_provider.py` (214) | TRANSPORT-02 seam | ✓ VERIFIED | Wired at `:1105-1109` |
| `src/hayes_verify/demo1b_live_target_resolution.py` (375) | Five-code live resolver | ✓ VERIFIED | Wired at `:1043-1045` |
| `src/hayes_verify/demo1b_retained_response_writer.py` (232) | TRANSPORT-06 retention and package write | ✓ VERIFIED | Wired at `:996` and `:1350` |
| `src/hayes_verify/demo1b_retained_response_replay_provider.py` (187) | Q8 replay | ✓ VERIFIED | Used as `fetch` in the replay tests and the probe |
| `src/hayes_verify/demo1b_evidence_acquisition.py` (1403, was 1305) | D30-09 chain and `run_live_assessment` | ✓ VERIFIED | Grew by the fix rounds' governed-stop code. It runs end to end on recorded responses: 21 control results, schema problems `[]` |
| `tests/fixtures/demo1b/transport/recorded_responses.json` and `tests/demo1b_recorded_github.py` | Synthetic recorded corpus and doubles | ✓ VERIFIED | Unchanged; byte-pinned |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| providers and resolver | transport | `read_repository`/`read_commit`/`read_tree`/`read_blob` over an injected `Fetch` | ✓ WIRED |
| `run_live_assessment` | every seam | one `RetainingFetch(fetch, root=run_root)` at `:996` | ✓ WIRED (probe: 10/10 GETs retained, RESP-0001..0010) |
| `run_live_assessment` | Phase 29 live schema | `write_live_package` → `demo1b_contracts.live_assessment_package_problems` | ✓ WIRED (probe: `[]` problems) |
| `run_live_assessment` | demo1a collectors/evaluators | `_COLLECTORS_BY_CONTROL`, `evaluate_every_control` | ✓ WIRED (probe: 21 results, all `UNSUPPORTED`, consistent with Phase 28's pre-registered diagnosis) |
| `github_get` | network | `_urllib_open` → `_OPENER.open` | ✓ WIRED, and blocked under the netblock (probe and named test) |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|----------|------|--------|-----------|--------|
| live package `evidence_records` | live-marked records | recorded GitHub bodies, sha256 recomputed from the bytes read | Yes (synthetic recordings by design; the live run is Phase 31) | ✓ FLOWING |
| live package `control_results` | 21 results | demo1a evaluators, unchanged (D30-11 earning test) | Yes | ✓ FLOWING |

### Behavioral Spot-Checks (verifier's own, fixture-only, netblock installed first)

The script is `<scratchpad>/reverify/probe30_rv.py`, run with `./.venv/Scripts/python.exe -B`; output is in
`probe_out.txt` (EXIT=0). `hayes_verify` resolved to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`
(T-1-28 checked).

| Behavior | Result | Status |
|----------|--------|--------|
| Clean recorded run through the real `github_get` with a recording opener | exit 0, `stage_refusal None`, `run_refusal None`, written, `{'UNSUPPORTED': 21}`, schema problems `[]`, methods `['GET']`, 10 GETs | ✓ PASS |
| Provenance of retained responses | 10 records, each with url, status 200, 64-hex digest and time | ✓ PASS |
| Token sweep of the run directory and result | 0 leaks; token not in result repr | ✓ PASS |
| Replay | exit 0, `package.json` byte-identical, `unconsumed ()` | ✓ PASS |
| Blob 403 with `X-RateLimit-Remaining: 0` | exit 13, `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`, written, 0 results, fetched once, `RateLimited` named | ✓ PASS |
| Truncated tree | exit 13, 0 results | ✓ PASS |
| POST, foreign host, `/branches/main`, DELETE | METHOD, HOST, PATH, METHOD refusals; token provider called 0 times | ✓ PASS |
| Unstubbed real opener | `status None`, `URLError: NetworkAccessBlockedError` | ✓ PASS |
| 301 on the repository | exit 6, `TARGET_REPOSITORY_SUBSTITUTED`, written | ✓ PASS |
| Raising start clock (P30R3-IN-01; ruled agent choice) | exit 14, `run_refusal=RUN_UNCLASSIFIED_FAILURE`, `stage_refusal None`, 0 GETs, not written | ✓ PASS |
| `..` acquisition path (P30R3-WR-01) | exit 14, `stage_refusal=RUN_UNCLASSIFIED_FAILURE`, 0 GETs, run root not created | ✓ PASS |
| Missing EMS root (P30R3-WR-01) | exit 14, `stage_refusal=RUN_UNCLASSIFIED_FAILURE`, 0 GETs | ✓ PASS |
| Target refused, then finish clock raises (P30R3-WR-03 ruling) | exit 6, `TARGET_REPOSITORY_SUBSTITUTED`, `run_refusal=RUN_UNCLASSIFIED_FAILURE`, not written | ✓ PASS |
| Clean run, then finish clock raises (DI-30-R2-01 as narrowed) | exit 14, `stage_refusal None`, `run_refusal=RUN_UNCLASSIFIED_FAILURE`, not written, 10 retained | ✓ PASS |
| Target refused, then malformed finish instant (unruled exception, disclosed) | exit 10, `stage_refusal=TARGET_REPOSITORY_SUBSTITUTED`, `run_refusal=RUN_CLOCK_INVALID`, not written | Behaves as documented (`:963-966`); see Disclosures |
| Non-dict profile (P30R3-IN-02 staleness) | exit 7, `PROFILE_APPROVAL_ABSENT`, not written, 0 GETs | ✓ Confirms the old "escape" disclosure is stale |

**Independent RED of the unreviewed FIX-6 backstop.** The verifier built its own copies of the HEAD transport
source (`<scratchpad>/reverify/make_copies_rv.py`), each with one plant after the single `_OPENER` line. It
redirected `_BEHAVIOURAL_SOURCE_PATH` through its own scratch plugin (`rv_redirect.py`) and ran
`test_the_executed_module_source_yields_an_unproxied_opener_whatever_its_shape`. Results:
- V0, no plant: 1 passed.
- V1, the `exec("_OPENER = ...")` shape (X1): 1 failed, `proxy-related ProxyHandler in handlers`.
- V3, the `handle_open.update` shape (X3): 1 failed, `UnknownHandler in handle_open is not an own handler`.
- V5, the `__builtins__['globals']()` shape (X5): 1 failed, `proxy-related ProxyHandler in handlers`.

No tracked file was edited.

### Test runs (verifier, at HEAD 9678ca7e08, one pytest process at a time, `-p tests.aa4_suite_netblock`, no `--basetemp`, run in the background with output redirected to a file, so the exit code is pytest's own)

| Command scope | Result |
|---------------|--------|
| The 9 Phase 30 test files (transport, both providers, resolver, writer, replay, evidence acquisition, live run, phase-30 governance) | `163 passed in 201.78s (0:03:21)`, EXIT=0 (was 152 at `67c5f42c30`) |
| `test_aa4_suite_credential_sweep.py`, `test_demo1a_profile_boundaries.py`, `test_aa4_suite_offline.py`, `test_lint_line_length_regression.py`, `test_aa4_suite_lint.py`, and the 5 Phase 29 demo1b files | `247 passed in 8.19s`, EXIT=0 |

**Full suite (orchestrator-measured, quoted, not re-run):** at `675f0fb21c`, the post-fix tree (later commits
touched only REQUIREMENTS.md), `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests` gave
`6 failed, 4683 passed, 1 skipped in 5158.92s (1:25:58)`. The six failures are exactly the known six:
- DI-26-01 and DI-26-02: the fence-mask test in `test_governance_coverage_phase_fourteen_checkpoint.py` and the
  harness baseline in `test_governance_gate_mutation_kills.py` (the v3.0 accepted residual);
- DI-28-SUITE-01's four: three in `test_demo1a_readonly_proof.py`, and `test_the_committed_record_equals_a_fresh_build`
  (the origin/main reflog was emptied by housekeeping).

The two DI-30-SUITE-01 failures in the previous report's full-suite evidence (at `f74d60d44f`: `8 failed, 4670
passed, 1 skipped in 3202.83s`), T-5-45 and T-5-49, no longer appear. That confirms the fix at `67c5f42c30`,
which the previous report could only expect.

### Probe Execution

The phase declares no `scripts/*/tests/probe-*.sh`, so there was nothing to run. The verifier's own spot-check
probe is reported above.

### Frozen-bytes checks (verifier)

- Since `b550280477`, `git diff --stat` over `schemas/`, `tests/fixtures/demo1b`,
  `src/hayes_verify/demo1b_contracts.py`, `tests/aa4_suite_netblock.py`, `tests/test_aa4_suite_offline.py`,
  `tests/test_demo1b_phase30_governance.py` and `tests/test_demo1a_profile_boundaries.py` is empty. Taken with the
  previous report's check from `2f3223c2fa~1`, the Phase 29 WR-01 freeze and D30-07's "additive only" both still
  hold.
- Every fix commit touches only the paths its fix report names (`git show --name-only` on all 13).
- Porcelain was 265 before this report was written and is 266 after, the one addition being this tracked file
  now showing as modified. `git diff --stat HEAD -- src tests` was empty after every verifier run.
- The DEMO-1B single-use authorization was not consumed. No network run was performed; `evidence/demo1a_runs/`
  does not exist. Every check used recorded responses under the netblock, with a synthetic token only.

### Requirements Coverage

TRANSPORT-01..07 were ticked by hand at `9678ca7e08`: a 14-line in-place swap, LF preserved (0 CRLF before and
after, measured on raw bytes). The verifier checked whether each tick is earned.

| Requirement | Source plans | Status | Tick earned? | Evidence |
|-------------|--------------|--------|--------------|----------|
| TRANSPORT-01 | 30-03, 30-04, 30-06, 30-07, 30-08 | ✓ SATISFIED | Yes | Truth 1 |
| TRANSPORT-02 | 30-04, 30-06, 30-07, 30-08 | ✓ SATISFIED | Yes | Truth 2; D30-03 and D30-04 endpoints ruled by the developer |
| TRANSPORT-03 | 30-01, 30-08 | ✓ SATISFIED | Yes | Truth 3 |
| TRANSPORT-04 | 30-01, 30-02, 30-05, 30-07, 30-08 | ✓ SATISFIED | Yes, for the Phase 30 scope | Truth 4. The "read only in the command" half is proven here by exclusion (no demo1b module reads the environment; the variable name is pinned; the run entry takes no token argument). The command itself is Phase 31's (ROADMAP Phase 31 SC2). This is the same qualification the previous report recorded; the tick does not overclaim it |
| TRANSPORT-05 | 30-03, 30-04, 30-06, 30-07, 30-08 | ✓ SATISFIED | Yes | Truth 5 |
| TRANSPORT-06 | 30-05, 30-07, 30-08 | ✓ SATISFIED | Yes | Truth 5 (retention half). R2-IN-02 is a disclosed edge: a retention failure is a refused, fail-loud run, not a silent gap |
| TRANSPORT-07 | 30-01, 30-02, 30-07, 30-08 | ✓ SATISFIED | Yes | Truth 5 (offline half); D30-01 client shape ruled `urllib` |

No orphaned requirements. All seven ticks are earned by code and tests at HEAD. None was unticked.

### Anti-Patterns Found

The scan covered the Phase 30 surface: every `src/hayes_verify/demo1b_*`, every `tests/test_demo1b_*` and
`tests/demo1b_recorded_github.py`.

| Pattern | Result |
|---------|--------|
| `TBD` / `FIXME` / `XXX` | 0. No debt-marker blocker |
| `TODO` / `HACK` / `PLACEHOLDER` / "not yet implemented" | 0 |
| Empty returns in rendering paths | None. Empty tuples are the documented failure-envelope shape, backed by tests |
| `except Exception: pass` | 1, at `demo1b_evidence_acquisition.py:1238-1239`. It is disclosed as P30R5-IN-02 below. It is not fail-open: results stay empty and the exit code stays non-zero |

### Developer-held items (recorded as held, not as gaps)

All carried forward; no ruling since the previous report touches them.
- **R3-WR-01 follow-on**: held from Phase 28, undecided.
- **WR-09 `_drive_fixture_run`**: held, undecided.
- **`ALLOWED_HAYES_ATTRIBUTES`**: held, undecided.
- **DI-28-SUITE-01's four failing tests**: held; the origin/main reflog was emptied by git housekeeping. Still
  failing in the orchestrator's `675f0fb21c` full suite, as expected.
- **Real RiskMVP repository id**: every Phase 30 fixture uses the synthetic `999999999` (D30-10). Phase 31 must
  supply the real id from the developer. This is expected and not a Phase 30 gap.
- **Network-free preflight and consumption record** (Q8): Phase 31 by ruling (30-CONTEXT deferred; ROADMAP Phase 31
  SC1). P30R3-WR-01 now also makes `run_live_assessment` refuse offline-knowable bad inputs before any GET, but
  that is not the Q8 preflight and does not replace it.

### Disclosures: carried forward from the previous report, with updated status

The verifier re-checked the items marked "re-checked". The rest are carried forward as the reports state them
and are labelled **not re-checked**.

| ID | Source | Disclosure | Status at HEAD |
|----|--------|------------|----------------|
| IN-01 | 30-REVIEW.md | The writer's `ARTIFACT_ID_PATTERN` is dead code. `RetainingFetch` would emit `RESP-10000` at call 10000, and replay would skip it silently. | Re-checked by diff: the writer is unchanged since `b550280477`, so this is still present. 30-REVIEW-3.md judged it Info and fail-loud (replay exhausts, and CR-01 refuses the replayed run with exit 13). Open Info |
| IN-02 | 30-REVIEW.md | The redirect test does not assert that the default `HTTPRedirectHandler` is absent. | Re-checked: the probe confirms no default `HTTPRedirectHandler` in `_OPENER.handlers`. The FIX-6 backstop compares the executed opener with the opener the plain assignment builds, so it would catch a redirect handler added after that assignment. It does not pin absence from the assignment itself. Open Info (unpinned) |
| IN-03 | 30-REVIEW.md | The `demo1b_evidence_acquisition` import row is exact at attribute level, not at capability level (`demo1a_run_entrypoint` → `demo1a_git_reader` → `subprocess` transitively). | Not re-checked. 30-REVIEW-3.md: Info |
| IN-04 / R2-IN-03 | 30-REVIEW.md, 30-REVIEW-2.md | Mutant P4 (non-blob tree entry branch) survives. It is stricter, not weaker. | Not re-checked (the mutant was not re-run). 30-REVIEW-3.md: Info |
| IN-05 | 30-REVIEW.md | `missing_paths` rests on a tree listing not bound to its SHA, and this is not disclosed next to TRANSPORT-05. | Re-checked by diff: the repository provider is unchanged, so the docstring (`:168-179`) still does not disclose it. 30-REVIEW-3.md: Info, a disclosure gap only. Open Info |
| R2-IN-01 → P30R3-WR-05 → P30R4-WR-02 → P30R5-WR-01 | 30-REVIEW-2.md, then REVIEW-3/4/5 | WR-07's runtime proxy assertions were vacuous on a host with no proxy, and the AST helper stopped at the first `_OPENER`/`ProxyHandler`. | **Upgraded, then fixed.** 30-REVIEW-3.md upgraded it to Warning P30R3-WR-05 (W7b and W7c survived). FIX-4 made the gate host-independent. REVIEW-4 found W7d, W7e and W7g escaping (P30R4-WR-02, test hardening, not ruled). FIX-5 widened the gate. REVIEW-5 found X1-X5 escaping (P30R5-WR-01). FIX-6 added a shape-independent behavioural backstop (`25535a8172`). Re-checked: all three proxy tests pass, and the verifier independently reproduced GREEN on the clean source and RED on X1, X3 and X5. The backstop's own limits are listed under new disclosures |
| R2-IN-02 | 30-REVIEW-2.md | A retention failure inside a provider is coded as provider-unavailable (exit 13), distinguishable only by `ProviderFailure: RetainedWriteRefusedError`. The platform provider keeps fetching after the failure, so one fetched response goes unretained and the set has a gap, which replay then refuses. | Re-checked by diff: the writer and providers are unchanged. 30-REVIEW-3.md: Info, fail-loud; the extra GETs stay inside the ruled URL set and are read-only. Open Info against TRANSPORT-06's "every raw response" |
| IN (R2 Q4) | 30-REVIEW-2.md | The AST no-`str(exc)` sweep inspects `_urllib_open` only, not the WR-01 handler in `github_get`. The runtime token test covers it. | Re-checked: the transport is unchanged and `github_get:263-270` formats `type(exc).__name__` only. The handlers added in acquisition since then also use `type(exc).__name__` only (`:1211-1213`) |
| Round-3 review ("no review round after round 3") | 30-REVIEW-FIX-3.md | The round-3 fixes (DI-30-R2-01 rulings) and `67c5f42c30` had no reviewer round after them. | **Superseded.** Confirmation reviews now exist: 30-REVIEW-3.md (at `b550280477`: 0 Critical, 6 Warning, 3 Info, 35/41 mutants killed), 30-REVIEW-4.md (0/2/4, 21/26 killed) and 30-REVIEW-5.md (0/1/2, 6/17 killed, with the survivors classified as 5 equivalent, 1 test gap and 5 gate escapes). The new residual is that **fix round 6 (`25535a8172`, `c3872396f7`) has had no reviewer round after it**. The verifier independently reproduced RED for three of its five backstop shapes. It did not reproduce the IN-01 B2/B2a/B2b RED, which would need a `src/` edit |
| Fixer deviations | 30-REVIEW-FIX{,-2,-3}.md | No separate worktree. Round 1 used a blob-splitting commit technique. The PostToolUse hook renamed a `run_evaluation` tmp directory. | Not re-checked. Rounds 4-6 also worked directly in the main tree, per the orchestrator's prompt (FIX-5 process notes). Each disarm was reverted by hand-edit and `cmp`-checked; none used a forbidden git undo (the fixers' own statements, not re-checked) |
| Pre-existing escapes: raising start `clock()` | 30-REVIEW-2.md R2-WR-01 | A raising start clock escaped before any fetch. | **Fixed** by P30R3-IN-01 (`1528c12b65`). Its exit code, 14, is an agent choice the developer accepted in DI-30-R4-01 ("Start clock → exit 14"). Re-checked: probe gives exit 14, `run_refusal=RUN_UNCLASSIFIED_FAILURE`, 0 GETs; `test_a_raising_start_clock_is_refused_before_any_fetch` passes |
| Pre-existing escapes: non-dict `profile` | 30-REVIEW-2.md R2-WR-01 | A non-dict profile escaped before any fetch. | **Stale** per P30R3-IN-02. Re-checked: probe gives exit 7, `PROFILE_APPROVAL_ABSENT`, not written, 0 GETs. It no longer escapes. Unlike every other profile refusal, it writes no package (P30R3-IN-02's optional fix, making `_authority_binding_of` total, was not applied). Open Info |
| DI-26-01/02, DI-30-SUITE-01 (T-5-45, T-5-49) | full-suite evidence | The previous report's full suite had 8 failures, 2 of them new. | Updated: the orchestrator's `675f0fb21c` full suite shows exactly the six known failures; T-5-45 and T-5-49 are gone |
| REQUIREMENTS.md "still Pending" | previous report | TRANSPORT-01..07 were unticked; ticking was the orchestrator's manual step. | Done at `9678ca7e08`; each tick checked above |

### Disclosures: new since the previous report

Every item here is fail-loud, not fail-open. None defeats a success criterion. Items marked **not ruled** are
open for the developer. The verifier records them. It does not rule on them.

| ID | Source | Disclosure | Verifier status |
|----|--------|------------|-----------------|
| P30R4-IN-01 (N4/N5) | 30-REVIEW-4.md; left as disclosed in FIX-5; named "not ruled" in DI-30-R4-01 | The classification failure on the success (`else`) branch is untested. Mutants N4 (record the failure only when a stage code is set) and N5 (keep partial results) survive all run tests. Both are equivalent on reachable paths: `_split_conditions` always returns a 2-tuple, so the branch is reachable only through a plant, and even then the schema refuses the inconsistent package (exit 8, not written). | Not re-checked (mutants not re-run). Open Info, not ruled |
| P30R5-IN-02 (silent fallback) | 30-REVIEW-5.md; FIX-5 disclosure 3; skipped in FIX-6 | The P30R4-WR-01 append sits in `try: ... except Exception: pass` (`:1220-1239`). Mutants A3 (dedup removed), A4 (exclusion removed) and A5 (`pass` → `raise`) survive the full run file; A7 (non-str guard removed) survives the subset. All are judged equivalent on reachable paths, and A7's equivalence rests on reasoning only. If the `pass` were reached, the package would silently fall back to the round-4 shape (`RUN_UNCLASSIFIED_FAILURE` alone, no stage-code limitation, no trace). Results stay empty and the exit code stays non-zero. | Re-checked by inspection: the code at `:1220-1239` matches this description. Open Info, a developer decision (the reviewer's optional fix folds a flag into the detail), not ruled |
| P30R4-IN-02 refusal-field shape | 30-REVIEW-4.md; FIX-5 disclosure 1 | The pre-GET exit-14 refusals come in two shapes. The P30R3-WR-01 input check puts `RUN_UNCLASSIFIED_FAILURE` in `stage_refusal` with `run_refusal=None` (`:1038-1042`). The start-clock and HEAD-read refusals put it in `run_refusal` with `stage_refusal=None` (`:974-976`, `:1001-1003`). A caller that branches on one field will misfile the other. The pre-check also discards the exception type, so four distinct caller errors give the same undiagnosable refusal. FIX-5 fixed only the docstrings. | Re-checked by code and probe (probes 9, 10 and 11 show both shapes). Open, not ruled. Relevant to Phase 31 operator diagnosability |
| Malformed-finish-instant exit-10 exception | FIX-5 disclosure 2; 30-REVIEW-5.md table, last row | A finish instant that is returned but malformed is always exit 10 `EXIT_RUN_CLOCK_REFUSED` with `RUN_CLOCK_INVALID`, and overrides an earlier stage's exit code. That code is kept only as `stage_refusal` (`:1288-1299`). DI-30-R4-01's "Earlier stage's code" names only a **raising** clock, so it does not cover this case. The docstring names it as the one exception to "always govern" (`:963-966`). | Re-checked: probe 14 (target refused, then malformed finish instant) gives exit 10, `stage_refusal=TARGET_REPOSITORY_SUBSTITUTED`, `run_refusal=RUN_CLOCK_INVALID`, not written. **Not ruled.** Aligning it would need a developer ruling; the verifier infers none |
| FIX-6 backstop: stated limits | 30-REVIEW-FIX-6.md Disclosures 1-3 | (1) The backstop is behavioural, not complete. It does not detect a plant that monkeypatches shared state outside the module's namespace, such as a class-level override on `OpenerDirector` or a replaced `build_opener`/`ProxyHandler` in the shared urllib module, because the reference is built after such a plant would run. Such a plant, executed in the test, would also leak into the session. (2) The real-module half (the check on the imported `transport._OPENER`) had no RED of its own. (3) The proxy-relatedness predicate is name-based ("proxy" in MRO class or attribute names). A handler that avoids the name is still caught by the foreign-handler and table-shape checks if it lands in a dispatch table. | Re-checked in part: the verifier's own RED on X1, X3 and X5 confirms the executed-source half. Limits (1)-(3) are not re-checked. Open Info |
| FIX-6 scope relative to "exec in proxy test" | DI-30-R4-01; FIX-6 header | DI-30-R4-01's accepted agent choice reads: "The WR-05 runtime proxy test uses exec/compile over the transport module's statements." FIX-6 cites that ruling for a **new** test that `exec`s the whole transport source in a fresh module registered in `sys.modules` for the test, and `eval`s the assignment's expression (`tests/test_demo1b_github_transport.py:853, 870, 872`). Whether the ruling's wording covers this new test is an agent reading. The question named the WR-05 runtime test. D30-07's import gate passes, and the file adds no import. | Recorded, not ruled. A developer may wish to confirm it; it does not affect any success criterion |
| P30R4-IN-04 optional code change | 30-REVIEW-4.md; FIX-5 | Only the docstring was corrected. The reviewer's optional change, setting `namespace["_OPENER"] = None` before the `exec` so that a statement reaching the opener without binding it fails loudly, was not applied. | Not re-checked. Open Info |
| FIX-5 disclosures 4-5 | 30-REVIEW-FIX-5.md | (4) The WR-05 runtime half now executes more statement shapes in the copied namespace (`globals()`/`vars()` subscripts, `for` targets, walrus). 30-REVIEW-5.md probed confinement: the real `_OPENER` kept its identity and handlers. (5) The P30R4-WR-01 RED fired on the exit-13 case only; 30-REVIEW-5.md mutant A8 later killed the exit-9 case independently. | Not re-checked beyond the passing tests |
| P30R5 equivalence by reasoning | 30-REVIEW-5.md | Mutants A7 and B3 were confirmed only against a subset, so their equivalence rests on reasoning, not a full-file run. | Not re-checked |

### Human Verification Required

None. The previous report's only item is resolved by the developer's recorded ruling "Confirm all 9" (quoted
above), and its stated condition holds at HEAD. The unruled items above are developer choices about optional
hardening or policy. They are not checks a human must perform for any success criterion to hold.

### Gaps Summary

There are no gaps. All five roadmap success criteria and all seven TRANSPORT requirements are met in the code at
`9678ca7e08`. Named, passing tests enforce each one (163 Phase 30 tests plus 247 companion tests, both EXIT=0),
and the verifier's fixture-only probe confirms each one independently. The clean recorded run gives exit 0 with 21
UNSUPPORTED and a schema-valid package, and its replay is byte-identical. The hand ticks of TRANSPORT-01..07 are
earned. TRANSPORT-04 is earned in the same Phase 30 scope the previous report recorded, with the command owned by
Phase 31. The previous human item is closed by the developer's recorded ruling. The open disclosures (IN-01,
IN-02, IN-05, R2-IN-02, the non-dict-profile no-package shape, P30R4-IN-01, P30R4-IN-02, P30R5-IN-02, the
malformed-finish-instant exception, the FIX-6 limits and its ruling scope, and the lack of a review round after
FIX-6) are fail-loud and do not defeat any criterion. They are recorded for the developer.

**Disclosure retention check.** The verifier compared this report's disclosure list with
`git show b550280477:.planning/phases/30-live-transport-proven-offline/30-VERIFICATION.md`. Every prior disclosure
is still present, with its status updated where later rounds changed it. None was dropped: the six held items
(R3-WR-01, WR-09 `_drive_fixture_run`, `ALLOWED_HAYES_ATTRIBUTES`, DI-28-SUITE-01, the Phase 31 repository id
`999999999`, the Q8 preflight); IN-01, IN-02, IN-03, IN-04/R2-IN-03, IN-05, R2-IN-01, R2-IN-02 and IN (R2 Q4); the
round-3 review row; the fixer deviations; both pre-existing escapes; the paginated-away note; the D30-08
unattended-close note; and the full-suite, frozen-bytes and REQUIREMENTS notes. The keyword-count diff first
flagged the D30-08 note as dropped, and the verifier restored it before finishing.

---

_Verified: 2026-09-30T02:23:37Z_
_Verifier: Claude (gsd-verifier)_
