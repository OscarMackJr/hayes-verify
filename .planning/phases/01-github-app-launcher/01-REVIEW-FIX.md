---
phase: 01-github-app-launcher
fixed_at: 2026-08-28T12:26:36Z
review_path: .planning/phases/01-github-app-launcher/01-REVIEW.md
iteration: 1
findings_in_scope: 4
fixed: 4
skipped: 0
status: all_fixed
---

# Phase 1: Code Review Fix Report

**Fixed at:** 2026-08-28T12:26:36Z
**Source review:** .planning/phases/01-github-app-launcher/01-REVIEW.md
**Iteration:** 1
**Scope:** Critical (blocker) findings only, per explicit instruction -- Warning and Info
findings (WR-01..WR-08, IN-01..IN-05) were intentionally left untouched.

**Summary:**
- Findings in scope: 4 (CR-01, CR-02, CR-03, CR-04)
- Fixed: 4
- Skipped: 0

All work was performed in an isolated git worktree (`gsd-reviewfix/01-<pid>`, branched off
`planning/aa4-d8-milestone`) to avoid racing the foreground session, then fast-forwarded back
onto `planning/aa4-d8-milestone` as part of this fixer's cleanup tail. Each finding is one
atomic commit containing both the source fix and its regression test.

Baseline (this repo's working tree, which carries ~248 untracked / 7 modified unrelated Wave 2D
files in addition to this phase's tracked tests): `123 passed`. Final (same working tree, after
fast-forward): see verification section below -- test count increased, never decreased.

## Fixed Issues

### CR-01: Launcher raises `TypeError` on malformed provider state, violating the never-raise invariant (D-05)

**Files modified:** `src/hayes_verify/aa4_github_app_launcher.py`, `tests/test_aa4_github_app_launcher.py`
**Commit:** `665af25280` (fast-forwarded onto `planning/aa4-d8-milestone`)
**Applied fix:** `_classify_permissions` now validates that every granted-permissions key/value
is a `str` *before* any hash lookup (`level not in RECOGNIZED_PERMISSION_LEVELS`) or `sorted()`
call, returning `None` on malformed elements so the caller (`_check_permissions`) routes to
`LAUNCH_INSTALLATION_STATE_MALFORMED` instead of raising. `_check_scope` now validates that
`repositories` is a list of `str` *before* branching on `repository_selection`, fixing the
specific ordering bug where the `repository_selection != "selected"` branch previously sorted
`repositories` before the `isinstance` guard on the other branch ever ran.

**Regression test:** `test_malformed_installation_state_elements_never_raise` (parametrized,
4 cases: unhashable permission level as a list, unsortable repository list, the same on the
unbounded-selection branch, and a heterogeneous-key permissions dict). Verified to fail without
the fix -- reverting the source (keeping the test) produced `4 failed` (a mix of raised
`TypeError` and, for the single-extra-int-key case, an `AssertionError` on the wrong reason
code, since a one-element `sorted()` doesn't itself raise). Restoring the fix: `4 passed`.

## CR-02: Credential-provider seam emits `LAUNCH_INSTALLATION_STATE_MALFORMED`, and the shared code destroys the state-side reason detail

**Files modified:** `src/hayes_verify/aa4_github_app_launcher.py`, `tests/test_aa4_github_app_launcher.py`
**Commit:** `a62bdf1265`
**Applied fix:**
- (a) Added a new, distinct code `LAUNCH_CREDENTIAL_VERDICT_MALFORMED` (module vocabulary, D-16;
  positioned in `PRIMARY_REASON_PRECEDENCE` beside `LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE` as a
  "could not verify" tier code). `_call_credential_provider` now returns this code when the
  credential provider returns a non-dict, instead of misattributing the failure to the
  installation-state seam.
- (b) `detail_by_code` construction is now additive rather than last-write-wins: a helper
  `_merge_detail(code, check_name, check_detail)` nests each contributing check's detail under
  its own check-name key (`{"scope": {...}, "permissions": {...}}`) instead of one check's detail
  silently overwriting another's when two checks emit the same code. The provider
  exception/result-type detail is preserved too, now merged in under a `"provider"` key rather
  than replacing the per-check placeholders.
- Updated the existing `test_primary_reason_precedence_is_frozen` assertion to include the new
  code at its correct position (this is a necessary consequence of the fix, not a scope
  violation -- the tuple itself changed).

**Regression tests:**
`test_credential_provider_non_dict_uses_credential_seam_code` and
`test_scope_and_permissions_malformed_details_both_survive`. Verified to fail without the fix --
reverting the source while keeping the tests produced a collection-time `ImportError` (the new
`LAUNCH_CREDENTIAL_VERDICT_MALFORMED` symbol doesn't exist pre-fix), i.e. the tests are
structurally incapable of passing against the old code. Restoring the fix: both pass.

## CR-03: `provenance` is unvalidated -- raises on a non-dict, and emits a record that fails this phase's own schema

**Files modified:** `src/hayes_verify/aa4_github_app_launcher.py`, `tests/test_aa4_github_app_launcher.py`
**Commit:** `9da287dc4f`
**Applied fix:** Added `_validate_provenance(provenance)`, called unconditionally in
`build_github_app_binding`. A non-dict `provenance` (including `None`) or a dict with any
non-string/non-null value now coerces to a schema-conformant `{key: None}`-or-preserved-string
detail and returns the new `LAUNCH_PROVENANCE_MALFORMED` code (added to the reason vocabulary
and to `PRIMARY_REASON_PRECEDENCE`, positioned in the "shape could not be trusted" tier beside
`LAUNCH_INSTALLATION_STATE_MALFORMED`). This forces `state` to `BLOCKED` rather than emitting an
invalid `READY_STATIC` record, per the explicit instruction to prefer a governed BLOCKED record
over a schema-invalid READY_STATIC one. The `provenance` parameter's type hint was updated from
`dict` to `object` to reflect that it is no longer assumed well-formed.

**Regression tests:** `test_malformed_provenance_never_raises_and_blocks` (parametrized: `None`,
a bare string, a list, and a dict with `int`/`dict`/`list` values) and
`test_well_formed_provenance_is_preserved_and_never_blocks` (non-vacuity pairing). Verified to
fail without the fix -- reverting the source produced a collection-time `ImportError` for the
same reason as CR-02. Restoring the fix: both pass.

**Explicit schema-validation reproduction** (per verification requirement), run against
`schemas/aa4_governed_result.schema.json` with `Draft202012Validator` for `provenance` values
`None`, `"x"`, and a dict with `int`/`list`/`dict` field values: all three now produce
`state=BLOCKED`, `primary_reason=LAUNCH_PROVENANCE_MALFORMED`, **0 schema validation errors**
(previously: `None` raised `AttributeError`; the hostile dict produced 4 validation errors on
the exact fields the review reproduced).

## CR-04: The purity analyser silently ignores any import whose top-level package is not installed

**Files modified:** `tests/test_aa4_launcher_purity.py`, `tests/fixtures/aa4_purity/violator_uninstalled_package.py`
**Commit:** `c09bd7b4f1`
**Applied fix:** `import_closure`'s per-target loop no longer skips (and drops from `tops`) an
import whose top-level package fails `importlib.util.find_spec`. Every top-level name is now
added to `tops` unconditionally (guarded only against an empty string), so an unresolvable
import (e.g. `requests`, `httpx`, `aiohttp` -- none installed in this venv) is judged against
`ALLOWED_IMPORTS` like any other, and correctly rejected. Added the eighth violator fixture
`tests/fixtures/aa4_purity/violator_uninstalled_package.py` (imports the deliberately-uninstalled
`requests`), a new parametrize case for it in `test_purity_assertion_rejects_known_violation`,
and updated `PHASE_FILES_OWNED` / its `assert len(...) == 12` to `13`, plus the
`test_no_key_material_in_repository` docstring's file-count prose (12->13 owned, 13->14
grand total), so the pre-existing set-equality and count assertions (WR-08's "ripple effect")
stay accurate rather than breaking or being loosened.

**Regression test:** the new `("violator_uninstalled_package", "disallowed imports.*requests")`
parametrize case on `test_purity_assertion_rejects_known_violation`. Verified to fail without the
fix -- with only the `import_closure` fix reverted (fixture, parametrize entry, and
`PHASE_FILES_OWNED` update all kept), the test failed with `Failed: DID NOT RAISE
<class 'AssertionError'>`, i.e. the analyser silently accepted the `requests`-importing violator
exactly as the review reproduced. Restoring the fix: passes.
`test_launcher_import_closure_is_allowlisted` (the launcher's own purity assertion) still passes
after the fix, confirming the launcher's closure (`__future__`, `typing` only) is unaffected.

## Skipped Issues

None -- all four in-scope findings were fixed.

## Verification

- `./.venv/Scripts/python.exe -m pytest -q` (run inside the isolated worktree, which contains
  only this phase's committed tests): `77 passed` before any fix -> `89 passed` after all four
  (81 after CR-01, 83 after CR-02, 88 after CR-03, 89 after CR-04). Net +12 tests, zero
  regressions, at every step.
- `./.venv/Scripts/python.exe -m ruff check` on every touched file, after every commit: clean.
- Each regression test was proven to fail without its corresponding fix (see per-finding
  evidence above) and to pass with it restored.
- CR-03's emitted record was validated directly against
  `schemas/aa4_governed_result.schema.json` with `Draft202012Validator`: 0 errors for all three
  hostile-provenance reproductions from the review.
- Warning and Info findings (WR-01..WR-08, IN-01..IN-05) were not touched.
- Preservation: `git diff --stat` against the pre-fix commit shows exactly 4 files changed
  (`src/hayes_verify/aa4_github_app_launcher.py`, `tests/test_aa4_github_app_launcher.py`,
  `tests/test_aa4_launcher_purity.py`, and the new
  `tests/fixtures/aa4_purity/violator_uninstalled_package.py`). No other file was staged,
  committed, reverted, or cleaned; the working tree's pre-existing ~248 untracked / 7 modified
  Wave 2D paths were never touched. `pyproject.toml` and `.github/workflows/*.yml` are
  byte-unchanged.

**Note on interpreter binding in the isolated worktree:** this fixer runs in a dedicated git
worktree (per the mandated isolation protocol) that does not carry its own `.venv`. Running the
shared `.venv/Scripts/python.exe` unqualified from inside the worktree would resolve
`hayes_verify` via the main checkout's editable install (`.pth`) back to the *main repository's*
source tree -- exactly the foreign-worktree hazard `test_first_party_origin_outside_repo_is_rejected`
exists to catch, and it would have silently tested the wrong copy of the code. All test/ruff
invocations in this worktree were therefore run as
`PYTHONPATH="<worktree>/src" /path/to/main/.venv/Scripts/python.exe -m pytest ...` -- the
designated interpreter binary, with `PYTHONPATH` overriding resolution to the worktree's own
`src/`. This was verified explicitly (`hayes_verify.aa4_github_app_launcher.__file__` resolved
inside the worktree, not the main repo) before any test was run.

---

_Fixed: 2026-08-28T12:26:36Z_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 1_
