---
phase: 30-live-transport-proven-offline
plan: 01
subsystem: infra
tags: [urllib, github-rest-api, transport, netblock, tdd, sec-23-01]

# Dependency graph
requires:
  - phase: 29-live-contracts-schema-widening
    provides: schemas/demo1b_live_target_contract.schema.json (repository_host/owner/name consts),
      src/hayes_verify/demo1b_contracts.py (load_schema)
provides:
  - The one urllib call site in the whole demo1b surface (D30-01/D30-07), GET-only and
    ruled-path-only by code (TRANSPORT-03)
  - Zero-argument token_provider credential injection; module never reads the environment
    (D30-02, transport half of TRANSPORT-04)
  - Netblock-proven refusal of an unstubbed fetch (TRANSPORT-07)
  - Typed, never-raising reads (read_repository/read_commit/read_tree/read_blob) that classify
    every HTTP and transport failure into a named string, never retrying
  - A byte-pinned synthetic recorded corpus and RecordedFetch/RecordedOpener test doubles that
    30-03..30-08 can reuse
  - D30-06 SEC-23-01 pin bumped to 37, first of the seven pre-registered demo1b modules landed
affects: [30-02, 30-03, 30-04, 30-05, 30-06, 30-07, 30-08]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Allowlist-before-request-construction (mirrors demo1a_git_reader.ALLOWED_GIT_VERBS): method,
      scheme, host and path are each checked by a named predicate in _REQUEST_CHECKS before any
      urllib.request.Request object is built, first-match-wins, refusal codes derived via
      tuple(code for code, _ in _REQUEST_CHECKS) rather than hand-duplicated (IN-01 precedent)."
    - "Zero-argument token_provider/clock seams: github_get never accepts a plain str token,
      never reads os.environ, and calls token_provider() only after the request is admitted."
    - "CAPABILITY_CONTROL_GATES pairing every declared capability with its named enforcing test,
      self-checked by test_every_declared_capability_control_names_a_gate_that_exists."

key-files:
  created:
    - src/hayes_verify/demo1b_github_transport.py
    - tests/test_demo1b_github_transport.py
    - tests/demo1b_recorded_github.py
    - tests/fixtures/demo1b/transport/recorded_responses.json
  modified:
    - tests/test_demo1a_profile_boundaries.py

key-decisions:
  - "D30-01/D30-02/D30-07 implemented exactly as ruled: stdlib urllib, zero-argument credential
    provider, single sanctioned urllib call site."
  - "D30-06 pin bumped 36 -> 37 in the same commit as the module, per the plan's exact edit shape."

patterns-established:
  - "RecordedFetch/RecordedOpener over a byte-pinned JSON corpus, reusable by every later Phase 30
    plan that needs a Fetch- or Opener-shaped test double without touching the network."

requirements-completed: [TRANSPORT-03, TRANSPORT-04, TRANSPORT-07]

# Metrics
duration: ~45min
completed: 2026-09-28
---

# Phase 30 Plan 01: Live Transport, Proven Offline Summary

**Stdlib-urllib GitHub REST transport with one allowlist-before-request call site
(`_urllib_open`), zero-argument credential injection, and 21 tests proving GET-only/ruled-path/no-redirect/netblock-refused entirely against a byte-pinned synthetic corpus (sha256 `378770e7...dfdc9`).**

## Performance

- **Duration:** ~45 min (not instrumented with a start-time capture this session; estimated from
  the git commit timestamps of the two task commits, 22:35:25 and 22:39:25 local, plus the
  preceding research/build work)
- **Completed:** 2026-09-28
- **Tasks:** 2/2
- **Files modified:** 6 (5 created, 1 edited)

## Accomplishments
- `src/hayes_verify/demo1b_github_transport.py`: the one `urllib` call site (`_urllib_open`),
  reached only through `github_get`/`make_fetch`; `ALLOWED_HTTP_METHODS`, scheme, host and the
  four ruled RiskMVP path patterns are all checked by `_REQUEST_CHECKS` before any
  `urllib.request.Request` is built (TRANSPORT-03); the credential is injected only via a
  zero-argument `token_provider`, never read from `os.environ` (D30-02, transport half of
  TRANSPORT-04); `_NoRedirectHandler` never follows a redirect; typed reads
  (`read_repository`/`read_commit`/`read_tree`/`read_blob`) classify every failure into a named
  string and never raise.
- `tests/test_demo1b_github_transport.py`: all 21 pre-registered named tests, including the
  netblock positive control `test_an_unstubbed_fetch_is_refused_by_the_netblock` (TRANSPORT-07),
  AST-based governance checks (single call site, handler order, no TLS bypass), and a two-token-shape
  redaction sweep (`github_pat_...` and `ghp_...`).
- `tests/demo1b_recorded_github.py`: `RecordedFetch`/`RecordedOpener` test doubles over the pinned
  corpus, reusable by later Phase 30 plans.
- `tests/fixtures/demo1b/transport/recorded_responses.json`: five synthetic recorded GitHub REST
  responses (repository, commit, tree, two blobs), byte-pinned at 4710 bytes, sha256
  `378770e7e4a9cd7ccc002e9d52c97b57f183c2428f346554a17e33cb1a5dfdc9`, self-consistent (each blob's
  decoded content hashes, via git's own blob object-id formula, to its recorded `sha`).
- `tests/test_demo1a_profile_boundaries.py`: D30-06 SEC-23-01 pin bumped from 36 to 37,
  `new_since_phase_23` gains `demo1b_github_transport.py`, legacy floor 35 unchanged; the edit is
  confined to `test_the_module_scope_figures_are_the_measured_set` (one hunk, verified by
  `git show --numstat`).
- Wave-1 sampling recorded: `tests/test_demo1b_*.py` (six files, Phase 29's five plus this plan's
  new one) reads `168 passed`; `tests/test_demo1a_phase_governance.py` reads `8 passed`;
  `tests/test_demo1a_certification.py` (backgrounded) reads `17 passed`; all four P30-H9
  frozen-bytes commands print their pre-registered output, confirming DEMO-1A and Phase 29 bytes
  are byte-identical to the phase base commit.

## Task Commits

Each task was committed atomically:

1. **Task 1: Corpus, test double and 21 transport tests (RED), then the transport module and the
   SEC-23-01 pin at 37 (GREEN), one commit** - `4b01ca0e25` (feat)
2. **Task 2: Wave-1 frozen-bytes and regression sampling, recorded in the ledger** - `8d48b31a52`
   (docs)

_This plan has no separate plan-metadata commit distinct from Task 2's own commit; Task 2's own
scope is the ledger record itself, per the plan's own task boundary. This SUMMARY.md is committed
separately, alone, per the objective's instruction._

## Files Created/Modified
- `src/hayes_verify/demo1b_github_transport.py` - the live, GET-only, ruled-path-only transport;
  the one urllib call site in the whole demo1b surface.
- `tests/test_demo1b_github_transport.py` - 21 named tests for TRANSPORT-03/04/07.
- `tests/demo1b_recorded_github.py` - `RecordedFetch`/`RecordedOpener` test doubles over the
  pinned corpus.
- `tests/fixtures/demo1b/transport/recorded_responses.json` - the byte-pinned synthetic corpus.
- `tests/test_demo1a_profile_boundaries.py` - D30-06 SEC-23-01 pin, 36 -> 37.

## Decisions Made
None beyond the plan's own pre-registered interface and the already-ruled D30-01/D30-02/D30-06/
D30-07 decisions — the module, test file, corpus and test double were built exactly to the plan's
§ Pre-registered interface, § The recorded corpus, and § The test double sections, with no
design choice left to this executor's own discretion.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `_filter_recorded_headers` referenced an uninitialised `kept` dict**
- **Found during:** Task 1, first real test run (genuine RED: `3 failed, 18 passed`)
- **Issue:** `src/hayes_verify/demo1b_github_transport.py`'s `_filter_recorded_headers` looped
  over `items` and wrote to a local `kept` dict that was never assigned an empty `{}` before the
  loop, raising `NameError: name 'kept' is not defined` on every call that found at least one
  allowlisted header — including the http-error-conversion and header-allowlist tests.
- **Fix:** Added `kept: dict[str, str] = {}` immediately before the loop.
- **Files modified:** `src/hayes_verify/demo1b_github_transport.py`
- **Verification:** Re-ran `tests/test_demo1b_github_transport.py`; the two previously-failing
  tests now pass (`21 passed in 0.81s`).
- **Committed in:** `4b01ca0e25` (Task 1 commit)

**2. [Rule 1 - Bug] Test's header capture used the wrong `get_header` case**
- **Found during:** Task 1, first real test run (same RED run)
- **Issue:** `tests/test_demo1b_github_transport.py::test_the_request_carries_the_pinned_headers_and_the_injected_token`
  called `request.get_header("X-Github-Api-Version")`, but `urllib.request.Request.get_header`
  does no case-folding of its own (unlike `add_header`, which stores the key under
  `str.capitalize()`), so the lookup returned `None` instead of the pinned `API_VERSION` value.
- **Fix:** Looked the header up under its exact stored form, `"X-github-api-version"`, with an
  inline comment explaining why `get_header` needs the exact capitalised key.
- **Files modified:** `tests/test_demo1b_github_transport.py`
- **Verification:** Re-ran the same test; it now passes as part of the full `21 passed` run.
- **Committed in:** `4b01ca0e25` (Task 1 commit)

---

**Total deviations:** 2 auto-fixed (both Rule 1 bugs, found by the test suite itself during the
genuine RED run, not hand-inspected away).
**Impact on plan:** Both fixes are necessary for correctness; neither changes the module's public
interface, the test names, or any pre-registered figure. No scope creep.

## Issues Encountered
None beyond the two auto-fixed bugs above.

## User Setup Required
None - no external service configuration required. No live credential, network access, or
`evidence/` write occurs in this plan; every test runs under the installed netblock against the
synthetic recorded corpus.

## Next Phase Readiness
- `demo1b_github_transport.github_get`/`make_fetch`, its typed reads, and
  `tests/demo1b_recorded_github`'s test doubles are ready for 30-03 (live target resolution) and
  30-04 (live repository/platform evidence providers) to call through, exactly as D30-07
  requires — no other demo1b module may import `urllib`/`http` itself.
- The SEC-23-01 pin is at 37, with `demo1b_github_transport.py` in `new_since_phase_23`; the next
  new `demo1b_*` module (30-03's `demo1b_live_target_resolution.py`) is pre-registered to take it
  to 38 (P30-H15).
- No blockers. No live network, GitHub App, workflow dispatch, or `evidence/` write occurred in
  this plan, consistent with CLAUDE.md § Scope for every phase before the ruled v4.1 DEMO-1B
  amendment's own one-run authorization.

## Known Stubs
None. Every code path this plan built is exercised by a named test against real behavior (the
synthetic corpus, the netblock, or a hand-built duck object) — no hardcoded empty return, no
placeholder text, and no component receiving permanently-empty data.

## Threat Flags
None. This plan's threat surface is exactly what its own `<threat_model>` (T-30-01..T-30-16)
already names: the transport's one call site, the credential seam, the netblock proof, and the
SEC-23-01/frozen-bytes governance. No file created or modified introduces a network endpoint,
auth path, file-access pattern, or schema change outside that register.

---
*Phase: 30-live-transport-proven-offline*
*Completed: 2026-09-28*
