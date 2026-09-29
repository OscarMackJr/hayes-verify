---
phase: 30-live-transport-proven-offline
verified: 2026-09-29T19:07:37Z
verified_at_head: 67c5f42c30
status: human_needed
score: 5/5 roadmap success criteria verified; 7/7 TRANSPORT requirements satisfied; 45/45 plan must-have truths verified or covered
overrides_applied: 0
human_verification:
  - test: "Confirm the logic of the production-behaviour review fixes that the fixer labelled 'fixed: requires human verification'. There are seven in round 1 (CR-01, WR-01, WR-02, WR-03, WR-04, WR-05, WR-07), one in round 2 (R2-WR-01) and one in round 3 (Ruling 1, DI-30-R2-01)."
    expected: "The developer agrees with each changed refusal, exception-handling or call-ordering path in src/hayes_verify/demo1b_evidence_acquisition.py, demo1b_github_transport.py, demo1b_live_target_resolution.py and demo1b_retained_response_replay_provider.py. The verifier inspected each path and probed it (see below), but no record shows a developer confirming them."
    why_human: "30-REVIEW-FIX.md:31 says 'a developer should confirm the logic'. No record shows that this was done. A verifier pass cannot settle a refusal-path question (it probes values, not missing fields). CLAUDE.md forbids recording a confirmation that was not given. D30-08's unattended-close ruling means this need not block Phase 31 planning. The orchestrator or developer decides that."
---

# Phase 30: Live Transport, Proven Offline — Verification Report

**Phase goal:** Build a live, read-only GitHub REST transport: repository and platform evidence providers, a live
target resolver, and a writer that retains raw responses plus a provider that replays them. It must fit the
existing fixture-provider seam shapes exactly. Code must enforce GET-only acquisition and credential safety,
not just the credential's scope. It must be proven entirely against recorded responses and never run against a
live network connection in this phase.
**Verified:** 2026-09-29T19:07:37Z, against HEAD `67c5f42c30`
**Status:** human_needed. Every automated criterion is verified. The only open item is the fixer's own request
that a developer confirm the production-behaviour fixes.
**Re-verification:** No. This is the initial verification, and no earlier 30-VERIFICATION.md existed.

## Goal Achievement

### Observable Truths (ROADMAP success criteria, the contract)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | A named test proves the live repository provider acquires fixture-shaped evidence (commit, then tree, then blobs) at the pinned SHA only, and never resolves a branch or ref. | ✓ VERIFIED | `demo1b_live_repository_evidence_provider.py:156-205` walks `read_commit`, then `read_tree`, then `read_blob`. The constructor refuses anything that is not a 40-hex SHA (`:53-58`). The transport's URL builders refuse a non-SHA (`demo1b_github_transport.py:176-198`). No public transport function has a `ref`/`branch` parameter (`test_the_url_builders_require_a_full_sha_and_have_no_default`). Named tests, all passing: `test_the_walk_requests_commit_then_tree_then_blobs_and_never_a_ref`, `test_a_ref_name_or_short_sha_is_refused_at_construction`, `test_the_envelope_keys_are_exactly_the_repository_seam_protocol`, and the resolver's `test_the_resolver_never_resolves_a_branch_or_ref_name`. Verifier probe: 10 GETs, every URL under `/repos/oscarmackjr-twg/RiskMVP`, none a `/branches`, `/refs` or `main` URL. |
| 2 | A named test proves the live platform provider serves EMS-CTRL-022 and EMS-CTRL-042 from the endpoints the developer selected, under the narrowest token permissions. | ✓ VERIFIED | D30-03: CTRL-022 comes from `GET /repos/oscarmackjr-twg/RiskMVP` (`demo1b_live_platform_evidence_provider.py:135-145`). D30-04: CTRL-042 comes from the `.github/workflows/*.yml\|*.yaml` blobs along commit, tree and blob (`:147-185`). Every record is stamped `EMS_PLATFORM_EVIDENCE`. `REQUIRED_TOKEN_PERMISSIONS == ("Contents: read", "Metadata: read")` (transport `:55`). Named tests: `test_ctrl_022_reads_only_the_ruled_repository_metadata_endpoint`, `test_ctrl_042_reads_workflow_files_through_commit_tree_blob`, `test_ctrl_042_evidence_source_class_is_platform_not_repository`, `test_the_required_token_permissions_are_pinned_to_contents_and_metadata_read`. Probe: package sources are `...:repository_metadata` (EV-1001) and `...@42aa362c...:.github/workflows/ci.yml` (EV-1002). |
| 3 | A named test (`test_the_http_verb_allowlist_is_pinned_to_exactly_get`) proves the transport issues GET only, to the ruled repository's API paths only, and refuses any other verb or host. | ✓ VERIFIED | `_REQUEST_CHECKS` (method, then scheme, then host, then path) runs in `github_get` before the token provider is called or a `Request` is built (`demo1b_github_transport.py:157-173, 250-260`). The request is always built with `method="GET"`. The allowlist is four `fullmatch` URL patterns (`:78-83`). The named test exists at `tests/test_demo1b_github_transport.py:51` and passes. Also passing: `test_any_host_other_than_the_api_host_is_refused` and `test_only_the_four_ruled_repository_paths_are_admitted`. Probe: POST and DELETE refused with `TRANSPORT_METHOD_REFUSED`, a foreign host with `TRANSPORT_HOST_REFUSED`, `/branches/main` with `TRANSPORT_PATH_REFUSED`, and `token_provider` was called 0 times during those refusals. |
| 4 | A named test proves no credential-shaped string appears in any package, evidence record, log line or raised exception, and that the credential is read only in the command the developer runs. | ✓ VERIFIED | Named tests: `test_no_token_shaped_string_appears_in_any_classified_error_or_retained_artifact` (two token shapes × six scenarios, sweeping written bytes, the result repr, stdout, stderr and logs, with a positive control that the token was injected); its sweep's own positive control `test_the_token_sweep_fires_on_a_planted_token`; `test_redaction_no_token_shaped_string_reaches_a_response_error_or_repr`; `test_the_provenance_record_never_carries_the_request_or_a_token`; `test_no_demo1b_module_reads_the_environment_logs_or_prints` (an AST check over every `src/hayes_verify/demo1b_*`); `test_the_credential_environment_variable_name_is_pinned` (`HAYES_DEMO1B_GITHUB_TOKEN`, and the module never touches `os`); `test_the_run_entry_accepts_no_token_or_environment_argument`. The exception path records only `type(exc).__name__` (`:263-270, 331-334`). Probe: 0 token or `Bearer` hits in the run directory, and the token is absent from the result repr. The command that reads the variable is Phase 31's. Phase 30 proves that no demo1b module reads it. |
| 5 | A named test proves every acquisition failure (403, 404, rate limit, truncated or paginated-away listing) becomes a classified read error and a governed stop, never read as absence and never retried. It also proves every raw response is retained with provenance under the run's package directory, and that no phase test opens a network connection. | ✓ VERIFIED | `classify_response` (`:338-360`) names each cause distinctly. `read_tree` refuses anything other than `truncated is False` (`:410-412`). The providers return a failure envelope with no partial records and no missing paths. The resolver raises `LiveTargetResolutionUnavailableError` (not a refusal). The run exits 11 or 13 and writes a governed package (`demo1b_evidence_acquisition.py:991-1146`). Nothing is retried; each failure is fetched once (`test_each_failure_is_fetched_once_and_never_retried` ×2, `test_every_classified_status_is_returned_once_and_never_retried`). Retention: every seam reads through one `RetainingFetch` (`:964`), and the provenance holds url, status, `body_sha256` and `retrieved_at_utc` (`test_every_raw_response_of_the_run_is_retained_under_the_run_directory`). Offline: `test_an_unstubbed_fetch_is_refused_by_the_netblock` drives the real `_urllib_open` and gets `URLError: NetworkAccessBlockedError`. `test_every_demo1b_test_file_names_the_netblock_flag` and the D30-07 gate `test_demo1b_network_capable_imports_are_confined` (only the transport may import `urllib`) are the netblock-coverage argument for the chosen `urllib` client shape. Probe: a blob 403 with rate limit gives exit 13, a written package with 0 results, and the blob fetched exactly once. A truncated tree gives exit 13. A 301 on the repository gives exit 6 `TARGET_REPOSITORY_SUBSTITUTED`. The unstubbed fetch gives `URLError: NetworkAccessBlockedError`. |

**Score:** 5/5 roadmap success criteria verified.

**Paginated-away listing.** None of the four ruled endpoints paginates. The only listing is `git/trees/{sha}?recursive=1`,
and GitHub signals an incomplete result there through `truncated`. `read_tree` rejects every value except a boolean
`false`, so a missing `truncated` key also fails. CR-04 closed that gap, and
`test_acquisition_incomplete_tree_without_a_boolean_false_truncated_is_a_read_error` pins it. This is the whole
"paginated-away" surface for the ruled endpoints.

### Plan must-have truths (30-01 .. 30-08), merged

All truths in the plans' frontmatter were checked. They either restate the roadmap criteria above or add plan detail:

| Plan | Added truth | Status | Evidence |
|------|-------------|--------|----------|
| 30-01 | The recorded corpus is byte-pinned and self-consistent | ✓ | `test_the_recorded_corpus_is_byte_pinned_and_self_consistent` passes |
| 30-01 | Redirects are never followed; no ambient proxy is used | ✓ | `_NoRedirectHandler`, `ProxyHandler({})`. Verifier inspection: `_OPENER.handlers` has no default `HTTPRedirectHandler` and no populated `ProxyHandler` |
| 30-02 | D30-07 demo1b import gate; per-module exact import allowlist; netblock line in every demo1b test | ✓ | All 8 tests in `test_demo1b_phase30_governance.py` pass, each with planted positive controls |
| 30-03 | Five refusal codes in demo1a order, derived from the chain (D30-10); check 3 covers substitution, including redirects; checks 4 and 5 split per D30-05 | ✓ | `demo1b_live_target_resolution.py:263-275`; five `..._is_load_bearing` tests plus `test_the_declared_refusal_codes_are_derived_from_the_enforced_chain` |
| 30-05 | Confined writes (`.parents` membership, no links, never overwrite); package written only when schema-valid | ✓ | `demo1b_retained_response_writer.py:100-218`, and its 12 tests |
| 30-05/07 | Q8 replay: byte-identical package from retained responses alone; every artifact consumed once | ✓ | `test_the_live_package_replays_from_retained_responses_alone`. Probe: replay exit 0, byte-identical, `unconsumed=()` |
| 30-06 | Ten acquisition refusal codes derived from the chain; a `fixture:` record is refused; the demo1a collectors consume the result unchanged | ✓ | `test_demo1b_evidence_acquisition.py` (11 tests) passes |
| 30-07 | D30-11 routing exemption (8 → 9) is earned by `test_the_run_assigns_no_outcome_of_its_own` | ✓ | `tests/test_demo1a_profile_boundaries.py:540-552, 1045` pins 9. The earning test and its mutation control `test_the_earning_test_goes_red_on_an_in_place_outcome_rewrite` pass |
| 30-01..06 | D30-06: SEC-23-01 pins the full eight-name demo1b set at 43 | ✓ | `test_demo1a_profile_boundaries.py:1066-1085`; the file passes |
| 30-08 | DEMO-0 files, DEMO-1A certification and the aa4 gates are green; the netblock is byte-unchanged | ✓ (orchestrator's full-suite evidence plus verifier diff) | `git diff 2f3223c2fa~1 HEAD -- tests/aa4_suite_netblock.py tests/test_aa4_suite_offline.py` is empty. Full-suite state is quoted below |

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo1b_github_transport.py` (458 lines) | GET-only, ruled-path transport, single urllib site | ✓ VERIFIED | Substantive. Every provider, the resolver and the writer use it |
| `src/hayes_verify/demo1b_live_repository_evidence_provider.py` (224) | TRANSPORT-01 seam | ✓ VERIFIED | Wired into `run_live_assessment:1043-1049` |
| `src/hayes_verify/demo1b_live_platform_evidence_provider.py` (214) | TRANSPORT-02 seam | ✓ VERIFIED | Wired at `:1050-1054` |
| `src/hayes_verify/demo1b_live_target_resolution.py` (375) | Five-code live resolver | ✓ VERIFIED | Wired at `:988-990` |
| `src/hayes_verify/demo1b_retained_response_writer.py` (232) | TRANSPORT-06 retention and package write | ✓ VERIFIED | Wired at `:964, 1252` |
| `src/hayes_verify/demo1b_retained_response_replay_provider.py` (187) | Q8 replay | ✓ VERIFIED | Imports nothing from `hayes_verify` by design; used as `fetch` in the replay tests and the probe |
| `src/hayes_verify/demo1b_evidence_acquisition.py` (1305) | D30-09 chain and `run_live_assessment` | ✓ VERIFIED | Runs end to end on recorded responses, producing 21 control results that validate against the live schema |
| `tests/fixtures/demo1b/transport/recorded_responses.json` and `tests/demo1b_recorded_github.py` | Synthetic recorded corpus and doubles | ✓ VERIFIED | Byte-pinned |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| providers and resolver | transport | `read_repository`/`read_commit`/`read_tree`/`read_blob` over an injected `Fetch` | ✓ WIRED |
| `run_live_assessment` | every seam | one `RetainingFetch(fetch, root=run_root)` | ✓ WIRED (10/10 GETs retained, RESP-0001..0010) |
| `run_live_assessment` | Phase 29 live schema | `write_live_package` → `demo1b_contracts.live_assessment_package_problems` | ✓ WIRED (probe: `[]` problems) |
| `run_live_assessment` | demo1a collectors/evaluators | `_COLLECTORS_BY_CONTROL`, `evaluate_every_control` | ✓ WIRED (21 results, all `UNSUPPORTED`, consistent with Phase 28's pre-registered diagnosis) |
| `github_get` | network | `_urllib_open` → `_OPENER.open` | ✓ WIRED, and blocked under the netblock (probe and named test) |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|----------|------|--------|-----------|--------|
| live package `evidence_records` | 3 live-marked records | recorded GitHub bodies, sha256 recomputed from the bytes read | Yes (synthetic recordings by design; the live run is Phase 31) | ✓ FLOWING |
| live package `control_results` | 21 results | demo1a evaluators, unchanged (D30-11 earning test) | Yes | ✓ FLOWING |

### Behavioral Spot-Checks (verifier's own, fixture-only, netblock installed first)

Script at `<scratchpad>/probe30.py`, run with `./.venv/Scripts/python.exe -B`. `hayes_verify` resolved to this repository's `src/` (T-1-28 checked).

| Behavior | Result | Status |
|----------|--------|--------|
| Recorded run through the real `github_get` with a recording opener | exit 0, written, 21 results, schema problems `[]`, methods `{GET}`, 10 GETs | ✓ PASS |
| Provenance of retained responses | 10 records, keys = `PROVENANCE_FIELDS`, each with url, status, 64-hex digest and time | ✓ PASS |
| Token sweep of the run directory and result | 0 leaks | ✓ PASS |
| Replay | exit 0, `package.json` byte-identical, nothing unconsumed | ✓ PASS |
| Blob 403 with `X-RateLimit-Remaining: 0` | exit 13, `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`, package written, 0 results, fetched once, limitation names `RateLimited` | ✓ PASS |
| Truncated tree | exit 13, 0 results | ✓ PASS |
| POST, DELETE, foreign host, `/branches/main` | refused with METHOD, METHOD, HOST and PATH codes; token provider called 0 times | ✓ PASS |
| Unstubbed real opener | `status None`, `URLError: NetworkAccessBlockedError` | ✓ PASS |
| 301 on the repository | exit 6, `TARGET_REPOSITORY_SUBSTITUTED` | ✓ PASS |

### Test runs (verifier, at HEAD 67c5f42c30, one pytest process at a time, `-p tests.aa4_suite_netblock`, no `--basetemp`, output redirected to a file so the exit code is pytest's own)

| Command scope | Result |
|---------------|--------|
| The 9 Phase 30 test files (transport, both providers, resolver, writer, replay, evidence acquisition, live run, phase-30 governance) | `152 passed in 63.86s`, EXIT=0 |
| `test_aa4_suite_credential_sweep.py`, `test_demo1a_profile_boundaries.py`, `test_aa4_suite_offline.py`, and the 5 Phase 29 demo1b files | `227 passed in 6.58s`, EXIT=0 |

**Full suite (orchestrator-measured, quoted, not re-run):** at `f74d60d44f`,
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests` gave `8 failed, 4670 passed, 1 skipped in 3202.83s (0:53:22)`.
Six failures are known and pre-existing:
- DI-26-01 and DI-26-02 (the v3.0 accepted residual);
- DI-28-SUITE-01's four (three in `test_demo1a_readonly_proof.py`, and `test_the_committed_record_equals_a_fresh_build`).

The two others, T-5-45 and T-5-49, were fixed at `67c5f42c30` under developer ruling DI-30-SUITE-01. The credential
sweep passes in the verifier's own 227-test run above. The expected full-suite state at HEAD is exactly the six known
failures. The verifier did not re-run the full suite to confirm this.

### Probe Execution

The phase declares no `scripts/*/tests/probe-*.sh`, so there was nothing to run. The verifier's own spot-check probe is reported above.

### Frozen-bytes checks (verifier)

- Since the Phase 30 start (`2f3223c2fa~1`), no Phase 30 commit touches `schemas/`, `tests/fixtures/demo1b/contracts`,
  `src/hayes_verify/demo1b_contracts.py`, `tests/aa4_suite_netblock.py` or `tests/test_aa4_suite_offline.py`.
  The Phase 29 WR-01 freeze and D30-07's "additive only" both hold.
- Porcelain was 265 before this report was written. This file adds 1.
- The DEMO-1B single-use authorization was not consumed. No network run was performed. Every check used recorded
  responses under the netblock.

### Requirements Coverage

| Requirement | Source plans | Status | Evidence |
|-------------|--------------|--------|----------|
| TRANSPORT-01 | 30-03, 30-04, 30-06, 30-07, 30-08 | ✓ SATISFIED | Truth 1 |
| TRANSPORT-02 | 30-04, 30-06, 30-07, 30-08 | ✓ SATISFIED | Truth 2; D30-03 and D30-04 endpoints ruled by the developer |
| TRANSPORT-03 | 30-01, 30-08 | ✓ SATISFIED | Truth 3 |
| TRANSPORT-04 | 30-01, 30-02, 30-05, 30-07, 30-08 | ✓ SATISFIED | Truth 4 (Phase 30 proves no demo1b module reads the environment; Phase 31 owns the command) |
| TRANSPORT-05 | 30-03, 30-04, 30-06, 30-07, 30-08 | ✓ SATISFIED | Truth 5 |
| TRANSPORT-06 | 30-05, 30-07, 30-08 | ✓ SATISFIED | Truth 5 (retention half). R2-IN-02 below is a disclosed edge |
| TRANSPORT-07 | 30-01, 30-02, 30-07, 30-08 | ✓ SATISFIED | Truth 5 (offline half); D30-01 client shape ruled `urllib` |

No orphaned requirements. REQUIREMENTS.md still shows TRANSPORT-01..07 as `[ ]` / `Pending`. Ticking them is the
orchestrator's manual step and is not a gap.

### Anti-Patterns Found

The scan covered the Phase 30 surface from its own commits: 7 `src/hayes_verify/demo1b_*` modules, 9 `tests/test_demo1b_*`
files, `tests/demo1b_recorded_github.py` and `tests/test_demo1a_profile_boundaries.py`.

| Pattern | Result |
|---------|--------|
| `TBD` / `FIXME` / `XXX` | 0. No debt-marker blocker |
| `TODO` / `HACK` / `PLACEHOLDER` / "not yet implemented" | 0 |
| Empty returns in rendering paths | None. Empty tuples are the documented failure-envelope shape, backed by tests |

### Developer-held items (recorded as held, not as gaps)

- **R3-WR-01 follow-on**: held from Phase 28, undecided.
- **WR-09 `_drive_fixture_run`**: held, undecided.
- **`ALLOWED_HAYES_ATTRIBUTES`**: held, undecided.
- **DI-28-SUITE-01's four failing tests**: held; the origin/main reflog was emptied by git housekeeping.
- **Real RiskMVP repository id**: every Phase 30 fixture uses the synthetic `999999999` (D30-10). Phase 31 must supply the real id from the developer. This is expected and not a Phase 30 gap.
- **Network-free preflight and consumption record** (Q8): Phase 31 by ruling (30-CONTEXT deferred; ROADMAP Phase 31 SC1).

### Carried-forward disclosures from the review and fix reports

The verifier re-checked the items marked "re-checked". The rest are carried forward as the reports state them and
are labelled **not re-checked**.

| ID | Source | Disclosure | Verifier status |
|----|--------|------------|-----------------|
| IN-01 | 30-REVIEW.md | The writer's `ARTIFACT_ID_PATTERN` is dead code. `RetainingFetch` would emit `RESP-10000` at call 10000, and replay would skip it silently. | Re-checked: still present (`demo1b_retained_response_writer.py:37`, unused). Immaterial at the recorded run's 10 GETs. Open Info |
| IN-02 | 30-REVIEW.md | The redirect test does not assert that the default `HTTPRedirectHandler` is absent. | Re-checked: the test is unchanged, but the verifier confirmed at runtime that `_OPENER.handlers` contains no default `HTTPRedirectHandler`. Open Info (unpinned) |
| IN-03 | 30-REVIEW.md | The `demo1b_evidence_acquisition` import row is exact at attribute level, not at capability level (`demo1a_run_entrypoint` → `demo1a_git_reader` → `subprocess` transitively). | Not re-checked |
| IN-04 / R2-IN-03 | 30-REVIEW.md, 30-REVIEW-2.md | Mutant P4 (non-blob tree entry branch) survives. It is stricter, not weaker. | Not re-checked (the mutant was not re-run) |
| IN-05 | 30-REVIEW.md | `missing_paths` rests on a tree listing not bound to its SHA, and this is not disclosed next to TRANSPORT-05. | Re-checked: still undisclosed in the module docstring (`demo1b_live_repository_evidence_provider.py:168-179`). Open Info |
| R2-IN-01 | 30-REVIEW-2.md | WR-07's runtime proxy assertions are vacuous on a host with no proxy. Only the AST half is load-bearing. The AST helper stops at the first `_OPENER`/`ProxyHandler`. | Partly re-checked: on this host, `_OPENER.handlers` has no `ProxyHandler`, which is consistent with the report. The AST limitation was not re-checked |
| R2-IN-02 | 30-REVIEW-2.md | A retention failure inside a provider is coded as provider-unavailable (exit 13), distinguishable only by `ProviderFailure: RetainedWriteRefusedError`. The platform provider keeps fetching after the failure, so one fetched response goes unretained and the set has a gap, which replay then refuses. | Re-checked by code inspection: `RetainingFetch.__call__` increments the index before `retain_response` can raise, and each provider has a separate catch. Fail-loud, not fail-open. Open Info against TRANSPORT-06's "every raw response" |
| IN (R2 Q4) | 30-REVIEW-2.md | The AST no-`str(exc)` sweep inspects `_urllib_open` only, not the WR-01 handler in `github_get`. The runtime token test covers it. | Re-checked: `github_get:263-270` formats `type(exc).__name__` only |
| Round-3 review | 30-REVIEW-FIX-3.md | The round-3 fixes (DI-30-R2-01 rulings) and `67c5f42c30` had no reviewer round after them. | Re-checked by inspection and tests: the finish-clock path returns no package and exit 14 (`demo1b_evidence_acquisition.py:1175-1189`), and `test_a_raising_finish_clock_is_a_governed_stop_after_every_get` and `test_a_tally_failure_after_a_successful_evaluation_is_a_governed_stop` pass. No independent mutation review was done |
| Fixer deviations | 30-REVIEW-FIX{,-2,-3}.md | No separate worktree. Round 1 used a blob-splitting commit technique. The PostToolUse hook renamed a `run_evaluation` tmp directory. | Not re-checked |
| Pre-existing escapes | 30-REVIEW-2.md R2-WR-01 | A raising start `clock()` and a non-dict `profile` still escape. Both happen before any fetch, so nothing is consumed. | Not re-checked |

### Human Verification Required

#### 1. Developer confirmation of the production-behaviour review fixes

**Test:** Review the nine fixes the fixer labelled "fixed: requires human verification":
- round 1: CR-01 (acquisition refusal → exit 13 with a governed package), WR-01 (catch-alls in `github_get` and the run),
  WR-02 (`read_commit` total over a malformed body), WR-03 (replay binding and contiguity), WR-04 (profile gate
  before any GET), WR-05 (registry entry bound to its key), WR-07 (empty `ProxyHandler`);
- round 2: R2-WR-01 (late-stage governed stops);
- round 3: Ruling 1 (a raising finish clock gives exit 14 and no package).

**Expected:** Each changed refusal, exception or ordering path matches the developer's intent. The verifier found each
one present in code at HEAD. Its probes of CR-01, WR-04 ordering (by test), WR-07, the substitution and redirect path,
and the governed stops behaved as the reports describe.

**Why human:** The fixer asked for developer confirmation (30-REVIEW-FIX.md:31), and no record shows it was given. A
verifier pass is not a substitute for a refusal-path ruling, and CLAUDE.md forbids recording one that was not given.
Under D30-08's unattended-close ruling, the orchestrator or developer decides whether this blocks the phase.

### Gaps Summary

There are no gaps. All five roadmap success criteria and all seven TRANSPORT requirements are met in the code at
`67c5f42c30`. Named, passing tests enforce each one, and the verifier's own fixture-only probe confirmed each one
independently. The status is `human_needed` only because the fixer's own request for developer confirmation of nine
production-behaviour fixes has no record of being met. The open Info disclosures (IN-01, IN-02, IN-05, R2-IN-01,
R2-IN-02) do not defeat any criterion. They are recorded for the developer.

---

_Verified: 2026-09-29T19:07:37Z_
_Verifier: Claude (gsd-verifier)_
