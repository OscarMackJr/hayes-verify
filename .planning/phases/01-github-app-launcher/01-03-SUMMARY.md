---
phase: 01-github-app-launcher
plan: 03
subsystem: api
tags: [protocol-seam, frozen-constants, github-app, governed-result, fail-closed, static-only]

# Dependency graph
requires:
  - phase: 01-github-app-launcher
    provides: "tests/test_aa4_launcher_purity.py's import-closure analyser (01-01) and schemas/aa4_governed_result.schema.json (01-02), both consumed structurally by this module's design even though neither is imported at runtime"
provides:
  - "src/hayes_verify/aa4_github_app_launcher.py — the phase's deliverable module: build_github_app_binding, frozen APP_ID/INSTALLATION_ID/REPOSITORY_REGISTRY_IDENTITY/MODE, the five-pair REQUIRED_PERMISSIONS contract, thirteen LAUNCH_-prefixed reason constants, PRIMARY_REASON_PRECEDENCE, and the InstallationStateProvider/CredentialProvider Protocol seams"
affects: [01-04-launcher-behavioural-tests, 01-05-launcher-purity-assertions]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "First use of typing.Protocol, typing.Final, and frozenset constants in this codebase, replacing the mutable module-dict idiom for this module only"
    - "Four private _check_<name>(...) -> tuple[list[str], dict] helpers, adapted from repository_filesystem.py's bool-returning convention to a reason-code-list convention"
    - "D-11 exception-to-reason-code conversion: (value, failure_code) pair from _call_state_provider/_call_credential_provider, recording only type(exc).__name__, never str(exc)/repr(exc)/exc.args/traceback"
    - "Unevaluable-check fail-closed pattern: when the state provider fails, identity/scope/permissions are all recorded FAIL with the provider's failure code, never a shortfall/scope code and never PASS/omitted"
    - "detail_by_code late-override: provider-failure detail (exception/result type name only) overrides the generic per-check placeholder for the shared failure code, so reasons[] carries the diagnostic and detail.* stays in its normal shape"

key-files:
  created:
    - src/hayes_verify/aa4_github_app_launcher.py
  modified: []

key-decisions:
  - "REQUIRED_PERMISSION_NAMES added as a module Final constant (not in the plan's literal constant list) — a tuple of sorted 'name:level' strings derived once from REQUIRED_PERMISSIONS via generator, reused by _check_permissions, the state-failure branch, and detail.binding.required_permissions so the five permission names are never restated as separate literals in three call sites"
  - "_permissions_detail(shortfall, over_grant, level_escalated, unrecognized) extracted as a shared helper so the four-list detail shape (with required_permissions) is built identically whether from a real _classify_permissions run, a malformed-permissions short-circuit, or the state-provider-failure branch"
  - "Per-reason detail is the same derived dict the owning check already built (identity_detail/scope_detail/permissions_detail/credential_detail), except for the two provider-failure codes (LAUNCH_INSTALLATION_STATE_UNAVAILABLE/MALFORMED and LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE), whose reasons[].detail is overridden to the {provider_exception_type|provider_result_type} dict built by the failing call — the module's own synthetic diagnostic, never a copy of raw provider output"
  - "A non-dict credential verdict is treated with the LAUNCH_INSTALLATION_STATE_MALFORMED code (there is no dedicated credential-malformed code in the frozen thirteen), per the plan's explicit instruction to reuse the nearest 'could not verify' code rather than invent a fourteenth"

patterns-established:
  - "Provider seams are called through a (value, failure_code) converting wrapper; nothing downstream ever sees a raised exception or a non-dict provider result"
  - "reasons[] is built by iterating PRIMARY_REASON_PRECEDENCE and filtering to codes actually present — this both dedupes and orders in one pass, no separate seen-set needed"

requirements-completed: [LAUNCH-01, LAUNCH-02, LAUNCH-03, LAUNCH-04, LAUNCH-05, LAUNCH-06]

# Metrics
duration: 15min
completed: 2026-08-28
---

# Phase 01 Plan 03: AA4 GitHub App Launcher Module Summary

**`build_github_app_binding` — a 426-line pure verifier importing only `__future__`/`typing`, binding App `4738698`/installation `157004879`/`REPO-001` from frozen constants, running four checks (identity, scope, permissions, credential) through injected Protocol seams, and always returning a schema-conformant `READY_STATIC`/`BLOCKED` dict, never raising.**

## Performance

- **Duration:** ~15 min
- **Started:** 2026-08-28T00:06:00-04:00 (approx)
- **Completed:** 2026-08-28T00:21:19-04:00
- **Tasks:** 2 completed
- **Files modified:** 1 (new)

## Accomplishments
- Built the module's frozen identity/scope/permission contract (`APP_ID`, `INSTALLATION_ID`, `REPOSITORY_REGISTRY_IDENTITY`, `MODE`, the five-pair `REQUIRED_PERMISSIONS` set) and the thirteen-code `LAUNCH_`-prefixed reason vocabulary with a frozen `PRIMARY_REASON_PRECEDENCE` tuple, all `Final`.
- Built the two keyword-only-invoked Protocol seams (`InstallationStateProvider`, `CredentialProvider`) with no `@runtime_checkable`, and the four-way `_classify_permissions` set algebra reproducing all four single-deviation cases plus the exact-match case.
- Built the four private check helpers (`_check_identity`, `_check_scope`, `_check_permissions`, `_check_credential`), each reading only named keys from an untrusted provider dict and never wholesale-copying it.
- Built `_call_state_provider`/`_call_credential_provider` — the D-11 exception-to-reason-code converters that record `type(exc).__name__` only, and `build_github_app_binding`, the public keyword-only entry point that aggregates all four checks unconditionally (no short-circuit), builds `checks[]`/`reasons[]`/`primary_reason`/`state`/`detail`/`provenance` as one dict literal, and never raises.
- Verified the module against three fixtures (compliant, DPAPI credential failure, raising state provider) with `Draft202012Validator` against `schemas/aa4_governed_result.schema.json`, and swept the source for Phase-2 target material, credential vocabulary, `@runtime_checkable`, and wholesale-copy idioms — all clean.

## Task Commits

Each task was committed atomically:

1. **Task 1: Frozen constants, Protocol seams, reason vocabulary, and the four check helpers** - `73c98d3` (feat)
2. **Task 2: Provider invocation, governed aggregation, and envelope construction** - `f9b1e94` (feat)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified
- `src/hayes_verify/aa4_github_app_launcher.py` - the phase's deliverable: frozen constants, reason vocabulary, `PRIMARY_REASON_PRECEDENCE`, `InstallationStateProvider`/`CredentialProvider` Protocol seams, `_classify_permissions`, four `_check_*` helpers, `_call_state_provider`/`_call_credential_provider`, and `build_github_app_binding`

## Decisions Made
- `REQUIRED_PERMISSION_NAMES` (a derived `Final[tuple[str, ...]]` of sorted `"name:level"` strings) was added beyond the plan's literal constant list, to avoid recomputing the same derived list in three call sites (`_check_permissions`'s malformed branch, the state-failure branch, and `detail.binding.required_permissions`) — no new permission-name literals were introduced, it derives entirely from `REQUIRED_PERMISSIONS`.
- `_permissions_detail(...)` extracted as a small shared builder so the four-list-plus-required-permissions detail shape is identical across the classified path, the malformed-permissions path, and the state-provider-failure path.
- Per-reason `detail` reuses each owning check's already-derived detail dict, except the two "could not verify" codes (`LAUNCH_INSTALLATION_STATE_UNAVAILABLE`/`LAUNCH_INSTALLATION_STATE_MALFORMED` and `LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE`), whose `reasons[].detail` is overridden after the fact to the module's own synthetic `{provider_exception_type: ...}` / `{provider_result_type: ...}` dict — never the raw provider output, and computed by this module, not forwarded from the provider.
- A non-dict credential verdict is recorded with `LAUNCH_INSTALLATION_STATE_MALFORMED` (there is no dedicated credential-malformed code among the frozen thirteen) — implemented exactly as the plan's action block specifies, rather than inventing a fourteenth reason code.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Fixed ruff RUF019 (unnecessary key check before dict access) in `_check_permissions`**
- **Found during:** Task 1 verification (`ruff check`)
- **Issue:** `codes.extend(code for code in PRIMARY_REASON_PRECEDENCE if code in classified and classified[code])` redundantly checked `code in classified` before indexing, which ruff's `RUF019` flags as replaceable with `dict.get`.
- **Fix:** Replaced with `codes.extend(code for code in PRIMARY_REASON_PRECEDENCE if classified.get(code))` — identical semantics (a code is included only if its classification list is non-empty), one fewer dict lookup.
- **Files modified:** `src/hayes_verify/aa4_github_app_launcher.py`
- **Verification:** `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_github_app_launcher.py` exits 0; the four `_classify_permissions` deviation-class assertions in the Task 1 verify command still pass unchanged.
- **Committed in:** `73c98d3` (Task 1 commit — the corrected version is what was committed; caught before the initial commit, no separate fix commit needed)

---

**Total deviations:** 1 auto-fixed (1 lint/bug)
**Impact on plan:** Cosmetic lint correction only; no change to the permission algebra's behavior or to any acceptance-criteria semantics. No scope creep.

## Issues Encountered
None beyond the ruff fix documented above.

## User Setup Required
None - no external service configuration required.

## Next Phase Readiness
- `src/hayes_verify/aa4_github_app_launcher.py` exists and is proven, by direct execution against three fixtures plus source-level sweeps, to: import only `__future__`/`typing`; hold no mutable module state; emit schema-conformant `READY_STATIC`/`BLOCKED` records; never raise for a governance condition; never wholesale-copy a provider dict; and contain no client/token/JWT/private-key/Phase-2-target vocabulary.
- Plan `01-04` (behavioural test suite) can now import `build_github_app_binding` and the module's Protocol seams and constants directly; the six measured permission-deviation classes, the thirteen reason codes, and the `PRIMARY_REASON_PRECEDENCE` ordering are all in place for it to assert against.
- Plan `01-05` (purity and secret-canary proofs) can now run `assert_pure(LAUNCHER, ...)` from `tests/test_aa4_launcher_purity.py` (built in `01-01`) against this real module for the first time, and inject `SECRET-`-sentinel-bearing provider/provenance dicts to prove no sentinel reaches any returned record — the same sentinel-injection shape this plan's own Task 2 verify command already exercised successfully.
- `pyproject.toml` and `.github/workflows/ci.yml` are byte-unchanged (`git diff --quiet` confirmed). No pre-existing modified/untracked file changed state — only the one planned new path was touched; `git status --short` still shows exactly the same 7 pre-existing modified paths and 248 untracked paths as before this plan ran.

---
*Phase: 01-github-app-launcher*
*Completed: 2026-08-28*

## Self-Check: PASSED

`src/hayes_verify/aa4_github_app_launcher.py` verified present on disk.
`.planning/phases/01-github-app-launcher/01-03-SUMMARY.md` verified present on disk.
All three commits (`73c98d3`, `f9b1e94`, `701c333`) verified present in `git log --oneline --all`.
