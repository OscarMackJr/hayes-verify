---
phase: 01-github-app-launcher
plan: 04
subsystem: testing
tags: [pytest, jsonschema, behavioural-fixture, governed-stop, fail-closed, static-only]

# Dependency graph
requires:
  - phase: 01-github-app-launcher
    provides: "src/hayes_verify/aa4_github_app_launcher.py (01-03) — build_github_app_binding, the thirteen LAUNCH_ reason constants, PRIMARY_REASON_PRECEDENCE, and the InstallationStateProvider/CredentialProvider Protocol seams this suite exercises; schemas/aa4_governed_result.schema.json (01-02) — the envelope every asserted record is validated against"
provides:
  - "tests/test_aa4_github_app_launcher.py — the 26-test behavioural fixture suite proving every LAUNCH governed-stop path (identity, scope, permissions, credential) plus the compliant-path pairing and the frozen primary_reason precedence"
affects: [01-05-launcher-purity-assertions, 01-06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Module-local provider-stub harness (_state, state_provider, credential_provider, raising_provider) matching tests/test_pilot_semantics.py's private dict-literal builder idiom — no unittest.mock/MagicMock anywhere"
    - "Every asserted record validated against schemas/aa4_governed_result.schema.json via Draft202012Validator inside _build(), before any field assertion — reproduces tests/test_pilot_semantics.py:71's bundle.validate_result(result) idiom for a schema this project has no ContractBundle route to"
    - "Every refusal test asserts the specific reason code (never merely state == 'BLOCKED'), paired with test_compliant_state_yields_ready_static so a permanently-blocking implementation fails the pairing"
    - "Import block scoped per task-commit (only the constants that task's tests use), extended in Tasks 2 and 3 — keeps ruff F401 clean at each atomic commit boundary while still importing every reason constant by name (never hard-coded) by the end of the file"

key-files:
  created:
    - tests/test_aa4_github_app_launcher.py
  modified: []

key-decisions:
  - "Detail-field assertions use the module's actual key names (`detail[\"permissions\"][\"shortfall\"]`, `\"over_grant\"`, `\"level_escalated\"`, `\"unrecognized\"`) rather than the plan action text's literal `detail[\"permissions\"][\"LAUNCH_PERMISSION_SHORTFALL\"]` — the shipped, already-committed 01-03 module (out of this plan's file scope) names these fields after the deviation class, not the reason-code constant; no acceptance-criteria gate depends on the literal key name, and asserting against the real key is what makes the test pass for the right reason rather than raise KeyError"
  - "_PERMISSION_DETAIL_KEY maps each granular permission reason code to its corresponding detail dict key, shared by test_permission_deviation_classes, so the code-to-field mapping is stated once rather than three times"
  - "test_provider_exception_is_converted implemented as one function parametrized over the two seam names (installation_state_provider / credential_provider) with an if/else body, matching 01-VALIDATION.md's single test-ID reference (\"passes for both parameter sets\") rather than two separately named test functions"

patterns-established:
  - "A test file's import block can be grown incrementally across a plan's own task commits (Task 1 imports only what Task 1 uses; Tasks 2/3 extend the same `from ... import (...)` statement) so each atomic commit is independently ruff-clean without importing unused names ahead of their first use"

requirements-completed: [LAUNCH-01, LAUNCH-02, LAUNCH-03, LAUNCH-04, LAUNCH-06]

# Metrics
duration: 20min
completed: 2026-08-28
---

# Phase 01 Plan 04: AA4 GitHub App Launcher Behavioural Fixture Suite Summary

**`tests/test_aa4_github_app_launcher.py` — a 426-line, 26-test fixture suite proving every governed-stop path `build_github_app_binding` must take (identity, scope, permission, and credential refusals, each with its own reason code), paired against a compliant `READY_STATIC` control so no refusal test is vacuous.**

## Performance

- **Duration:** ~20 min
- **Started:** 2026-08-28T04:35:00Z (approx)
- **Completed:** 2026-08-28T04:55:00Z (approx)
- **Tasks:** 3 completed
- **Files modified:** 1 (new)

## Accomplishments
- Built the module-local provider-stub harness (`_state`, `state_provider`, `credential_provider`, `raising_provider`, `_build`, `_codes`, `_check`, `_all_keys`) and proved the compliant path yields `READY_STATIC` with four `PASS` checks and the frozen identity binding (App `4738698` / installation `157004879` / `REPO-001`), including a `TypeError` proof that the identity has no caller-settable parameter (D-03).
- Proved every LAUNCH-03/-04 refusal path with its own distinct reason code: permission shortfall, the three D-10 deviation classes (over-grant, level escalation, unrecognized level) each proved genuinely distinct from shortfall, a compound-deviation no-short-circuit case (D-07), scope unbounded/not-target-limited including the load-bearing `["OscarMackJr/bluto"]` A2 registry-identity-vs-slug proof, and malformed installation state named distinctly from a verified refusal (D-11).
- Proved every LAUNCH-06 credential path: simulated DPAPI `0x8009000B` blocks with no unauthenticated fallback key at any depth of the record, every other failure code blocks identically (D-13), extra provider keys are never wholesale-copied (D-12), a raising provider converts to a governed `BLOCKED` dict without ever propagating the exception or its message (D-05), and a compound failure reports all applicable codes across all four checks (D-07/D-17).
- Pinned `PRIMARY_REASON_PRECEDENCE` as the exact frozen thirteen-element tuple and proved it — not iteration order — determines `primary_reason` in a compound "couldn't-verify + credential-failed" case.
- Every one of the 26 tests' records passes `Draft202012Validator` against `schemas/aa4_governed_result.schema.json` before any field assertion. Full repository suite (`./.venv/Scripts/python.exe -m pytest -q`) is green at 118 passed; the scoped `ruff check tests/test_aa4_github_app_launcher.py` exits 0.

## Task Commits

Each task was committed atomically:

1. **Task 1: Provider stubs, schema helper, and the identity and compliant-state proofs** - `a582c8e` (test)
2. **Task 2: Permission and scope refusal proofs** - `dd3c214` (test)
3. **Task 3: Credential, provider-failure, and precedence proofs** - `d1f3ebb` (test)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified
- `tests/test_aa4_github_app_launcher.py` - the phase's behavioural fixture suite: module-local provider stubs, schema-validating `_build()` wrapper, and 26 tests (11 direct + 15 across five `parametrize` groups) proving every governed-stop path plus the compliant-path pairing and the frozen `primary_reason` precedence

## Decisions Made
- `_permissions_detail`'s actual key names (`shortfall`/`over_grant`/`level_escalated`/`unrecognized`) were used in place of the plan action text's literal `detail["permissions"]["LAUNCH_PERMISSION_SHORTFALL"]` string — see Deviations below.
- The import block was grown incrementally, one task-commit at a time, rather than importing the full reason-constant set in Task 1 — Task 1's own acceptance gate (`ruff check` exit 0) would otherwise fail on `F401` for constants only Tasks 2/3 use. By the end of Task 3 every constant the suite asserts on is imported by name, satisfying the plan's "imported by name, not hard-coded" requirement and the `imports==1` gate (the statement is extended, not duplicated).
- `test_provider_exception_is_converted` is one function parametrized over the two provider seams (`installation_state_provider`, `credential_provider`) with an `if`/`else` body, rather than two separately named functions — matches `01-VALIDATION.md`'s single test-ID row ("passes for both parameter sets").

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Detail-field key names corrected to match the shipped module, not the plan's literal prose**
- **Found during:** Task 2, writing `test_permission_shortfall_blocks` and `test_permission_deviation_classes`
- **Issue:** The plan's action text specifies asserting
  `result["detail"]["permissions"]["LAUNCH_PERMISSION_SHORTFALL"] == ["actions"]`, i.e. a detail
  dict keyed by the reason-code constant name. The actual, already-committed 01-03 module builds
  `detail["permissions"]` via `_permissions_detail(shortfall, over_grant, level_escalated,
  unrecognized)`, which returns a dict keyed `"shortfall"` / `"over_grant"` /
  `"level_escalated"` / `"unrecognized"` — never the `LAUNCH_PERMISSION_*` constant name.
  Following the plan's prose literally would raise `KeyError` on every run, not merely fail an
  assertion.
- **Fix:** Asserted against the module's real key names instead (`detail["permissions"]["shortfall"]`
  for the shortfall test; `_PERMISSION_DETAIL_KEY` mapping each of `LAUNCH_PERMISSION_OVER_GRANT` /
  `LAUNCH_PERMISSION_LEVEL_ESCALATED` / `LAUNCH_PERMISSION_UNRECOGNIZED` to `"over_grant"` /
  `"level_escalated"` / `"unrecognized"` for the parametrized deviation-class test). Per this
  plan's `<scope_boundary>`, `src/hayes_verify/aa4_github_app_launcher.py` was not edited — it is
  owned by plan 01-03 and already verified/committed.
- **Files modified:** `tests/test_aa4_github_app_launcher.py` only.
- **Verification:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_github_app_launcher.py -q`
  — all 26 tests pass; none of this plan's acceptance-criteria gates reference the literal string
  `"LAUNCH_PERMISSION_SHORTFALL"` as a dict key (the gates check `not in _codes(...)` usage counts
  and the A2 slug occurrence count, neither of which depend on this key name), so no gate was
  weakened by the correction.
- **Committed in:** `dd3c214` (Task 2 commit — caught while writing the test, before that
  commit; no separate fix commit needed).

---

**Total deviations:** 1 auto-fixed (test-assertion correction against the real, already-shipped
module contract).
**Impact on plan:** None on scope or behavior proved. The correction only affects which literal
key string the test reads out of `detail["permissions"]`; the reason codes asserted, the
non-vacuity pairings, and every acceptance-criteria gate in the plan are unaffected and pass as
specified.

## Issues Encountered
While drafting Task 1's module docstring, a prose sentence describing the harness ("no
`unittest.mock`") accidentally tripped this plan's own "no mocking library" acceptance gate,
which scans the whole file text for the literal substring `unittest\.mock|MagicMock` (not just
code). Caught immediately by running the gate command before committing; reworded to "no mocking
library is used" with no code change. Not logged as a plan deviation since it never reached a
commit.

## User Setup Required
None — no external service configuration required.

## Next Phase Readiness
- `tests/test_aa4_github_app_launcher.py` exists, is schema-validating on every asserted record,
  imports every reason constant by name, uses no mocking library and no `conftest.py`, and
  contains no real credential material (`BEGIN ... PRIVATE KEY` / `ghs_` / `ghp_` / `github_pat_`
  swept clean).
- The `["OscarMackJr/bluto"]` A2 scope-refusal case exists exactly once as executable code (one
  non-comment occurrence in this file, zero occurrences anywhere in `src/`) and is documented as
  load-bearing / not to be removed.
- Plan `01-05` (structural purity + secret-canary proofs) can now run in the same wave 3 without
  interference — it owns a different file (`tests/test_aa4_launcher_purity.py`), which this plan
  did not touch.
- `pyproject.toml` and `.github/workflows/ci.yml` remain byte-unchanged
  (`git diff --quiet` confirmed). Preservation intact: `git status --short` still shows the same
  scope of pre-existing modified/untracked paths as before this plan ran (255 total
  modified+untracked, matching the 7 modified + 248 untracked baseline recorded in `01-03`'s
  readiness note) — only this plan's one declared file (`tests/test_aa4_github_app_launcher.py`)
  was newly created and committed.
- Full repository test suite is green: `./.venv/Scripts/python.exe -m pytest -q` → 118 passed.

---
*Phase: 01-github-app-launcher*
*Completed: 2026-08-28*

## Self-Check: PASSED

`tests/test_aa4_github_app_launcher.py` verified present on disk.
`.planning/phases/01-github-app-launcher/01-04-SUMMARY.md` verified present on disk.
All three task commits (`a582c8e`, `dd3c214`, `d1f3ebb`) verified present in `git log --oneline --all`.
