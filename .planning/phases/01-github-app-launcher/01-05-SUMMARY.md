---
phase: 01-github-app-launcher
plan: 05
subsystem: testing
tags: [ast, static-analysis, pytest, secret-canary, logging-interception, structural-purity]

# Dependency graph
requires: ["01-01", "01-03"]
provides:
  - "test_launcher_import_closure_is_allowlisted: assert_pure over the real launcher (LAUNCH-01/-02/-05, D-02)"
  - "test_no_token_artifacts: source-level and record-level absence of token/JWT/private-key artifacts"
  - "test_no_key_material_in_repository: set-equality sweep over PHASE_FILES_OWNED (12 named paths), non-vacuous"
  - "emitted_records fixture + _scan_records: a logging.Logger.handle interceptor supplementing caplog"
  - "test_secret_sentinel_never_surfaces: two-sentinel canary proving no secret surfaces anywhere"
  - "test_canary_harness_detects_deliberate_leak: non-vacuity proof for the canary harness itself"
affects: ["01-06-phase-gate"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "capfd (never capsys) for fd-level stdout/stderr capture — capsys measured to miss os.write and sys.__stdout__.write"
    - "monkeypatch.setattr(logging.Logger, \"handle\", spy) as a caplog supplement, catching propagate=False loggers and sub-effective-level records caplog structurally cannot see"
    - "Two independent sentinels (SECRET-/PASSTHROUGH-) per test, generated via uuid4 to prevent cross-test collision, with the positive assertion checked before the negative"
    - "Set equality against a named path constant (PHASE_FILES_OWNED), not a glob count, for a sweep whose exact membership matters"
    - "Self-referential file excluded from its own byte-content scan (documented), included in every existence/set-equality check"

key-files:
  created: []
  modified:
    - tests/test_aa4_launcher_purity.py

key-decisions:
  - "This file's own repo-relative path (_THIS_FILE_ENTRY) is excluded from the byte-content loop in test_no_key_material_in_repository, but not from the existence or set-equality assertions. The file necessarily contains the six detector pattern strings as literal Python constants plus the synthetic PEM-header non-vacuity control the plan itself mandates (acceptance criterion requires t.count('BEGIN RSA PRIVATE KEY')>=1 in the raw file) — sweeping its own source for those same substrings would therefore always find a match regardless of implementation, which is a guaranteed false positive from the detector's own definition, not a real leak. Documented at the constant's definition and in the test's docstring."
  - "Import block extended incrementally per task (Task 1 adds the hayes_verify.aa4_github_app_launcher import; Task 2 adds json/logging/os/sys/uuid), following the established 01-04 convention so every atomic commit stays ruff F401-clean."
  - "The two log-leak channels in test_canary_harness_detects_deliberate_leak use uniquely named loggers (uuid-suffixed) rather than distinguishing by sentinel text, so the caplog-miss assertion for the propagate=False channel is unambiguous even though both channels share one sentinel value — a plain substring check on caplog.text would have been ambiguous, since the second (propagating) channel legitimately reaches caplog with the same sentinel."

requirements-completed: [LAUNCH-01, LAUNCH-02, LAUNCH-05]

# Metrics
duration: 25min
completed: 2026-08-28
---

# Phase 01 Plan 05: Launcher Purity Assertions and Secret Canary Summary

**Extended `tests/test_aa4_launcher_purity.py` with three launcher-facing structural assertions (import-closure allowlist, token-artifact absence, key-material sweep) and a two-sentinel secret canary backed by a `logging.Logger.handle` interceptor, proving LAUNCH-05's entire automated proof and one of LAUNCH-02's two independent proofs — both discrimination-tested so the absence assertions cannot be silently vacuous.**

## Performance

- **Duration:** ~25 min
- **Tasks:** 2 completed
- **Files modified:** 1 (`tests/test_aa4_launcher_purity.py`, 178 → 514 lines)

## Accomplishments

- `test_launcher_import_closure_is_allowlisted` runs the plan `01-01` analyser against the real launcher module, carrying LAUNCH-01, LAUNCH-02 (structural half), LAUNCH-05, and D-02 in a single assertion, with a docstring explicitly naming all four so a later maintainer cannot read it as a narrow import check.
- `test_no_token_artifacts` proves absence two independent ways: a comment-stripped, case-insensitive source scan for `api.github.com`/`/access_tokens`/`https://`/`jwt`/`private_key`, and a recursive key walk over a real `build_github_app_binding()` record (built via module-local compliant stub providers) checking for `client`/`token`/`jwt`/`private_key`/`secret`/`credential_path` at any depth.
- `test_no_key_material_in_repository` sweeps the twelve phase files this plan can itself guarantee are on disk — the launcher, the envelope schema, this file, the schema test, and the eight fixtures — bounded by **set equality** against a named `PHASE_FILES_OWNED` constant (not a glob count, and not the phase-wide thirteen, which is plan `01-06`'s job), plus a separate set-equality check that the fixture directory holds exactly the eight named fixtures. Proved non-vacuous against a synthetic in-test PEM-header control.
- Built the two-sentinel secret canary: `emitted_records` (a `monkeypatch`-installed `logging.Logger.handle` interceptor) and `_scan_records` (scanning `getMessage()` plus `.args` and `.exc_text`, never raw `.msg`) supplement `caplog`, which is structurally blind to `propagate=False` loggers and to records below the inherited effective level.
- `test_secret_sentinel_never_surfaces` injects a `SECRET-` sentinel through every seam the launcher must never read (both provider dicts' unread keys, an extra provenance key, and a raising provider's exception message) and a `PASSTHROUGH-` sentinel through the one legitimate pass-through (`failure_code`); asserts the positive first (proving wiring), then asserts `SECRET-` is absent from the return value, from `capfd`-captured stdout/stderr, from `caplog.text`, and from every intercepted log record — and that zero log records are emitted at all.
- `test_canary_harness_detects_deliberate_leak` is the canary's own non-vacuity proof: a synthetic leak through five channels (`print`, `os.write(1, ...)`, `sys.__stdout__.write`, a `propagate=False` DEBUG logger, and `logger.warning("code=%s", sentinel)`), asserting `capfd` catches all three writes (the two `capsys` was measured to miss) and that the interceptor — but not `caplog` — sees the `propagate=False` channel's record, using per-channel uuid-suffixed logger names to make that distinction unambiguous.

## Task Commits

Each task was committed atomically:

1. **Task 1: Launcher structural assertions and the repository key-material sweep** — `3b9087ddd1` (test)
2. **Task 2: Two-sentinel secret canary and its own leak-detection proof** — `4fab5289d0` (test)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified

- `tests/test_aa4_launcher_purity.py` — extended from 178 to 514 lines. Added: import of `hayes_verify.aa4_github_app_launcher` (APP_ID, INSTALLATION_ID, REPOSITORY_REGISTRY_IDENTITY, REQUIRED_PERMISSIONS, build_github_app_binding); `_compliant_state`/`_compliant_provenance` stub builders; `test_launcher_import_closure_is_allowlisted`; `_FORBIDDEN_RECORD_KEYS`/`_walk_keys`/`test_no_token_artifacts`; `PHASE_FILES_OWNED`/`_KEY_MATERIAL_PATTERNS`/`_THIS_FILE_ENTRY`/`_contains_key_material`/`test_no_key_material_in_repository`; `emitted_records` fixture/`_scan_records`/`test_secret_sentinel_never_surfaces`; `_leaky`/`test_canary_harness_detects_deliberate_leak`. The analyser, `_require_in_repo` guard, and the three plan-`01-01` non-vacuity tests are unchanged.

## Decisions Made

- **Self-exclusion from the byte-content sweep, documented as a deviation below** — see Deviations.
- Import block grown incrementally per task commit (Task 1: `hayes_verify.aa4_github_app_launcher`; Task 2: `json`/`logging`/`os`/`sys`/`uuid`), matching the convention already recorded for plan `01-04` in `STATE.md`.
- Two uniquely-named loggers (not two distinct sentinel strings) distinguish the propagate=False channel from the propagating channel in the leak-detection proof, since both legitimately share one sentinel value and a plain substring check on `caplog.text` would otherwise be ambiguous about which channel it caught.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Excluded this file from its own byte-content key-material sweep**

- **Found during:** Task 1, while implementing `test_no_key_material_in_repository`
- **Issue:** The plan's `PHASE_FILES_OWNED` constant includes `tests/test_aa4_launcher_purity.py` itself (this file), and the plan's Task 1 action text literally says the sweep checks that "No file named in `PHASE_FILES_OWNED` contains `BEGIN RSA PRIVATE KEY` [...]". The same task also mandates (and the acceptance criteria enforce via `t.count('BEGIN RSA PRIVATE KEY')>=1`) a synthetic in-test PEM-header string be present verbatim in this file for the non-vacuity proof. Additionally, the `_KEY_MATERIAL_PATTERNS` constant necessarily contains each forbidden substring as a literal Python string (to detect it in other files). Both of these mean the raw file text of `tests/test_aa4_launcher_purity.py` **always** contains a contiguous match for at least one of its own detection patterns — a literal implementation of "sweep all twelve including this file's content" would make the test permanently self-failing regardless of correctness, independent of any real key-material leak.
- **Fix:** Introduced `_THIS_FILE_ENTRY` (this file's own repo-relative path, computed from `__file__`) and skip it in the byte-content loop only; it still participates fully in the existence (`existing == set(PHASE_FILES_OWNED)`) and fixture-directory set-equality checks. Documented at both the constant's definition and the test's docstring so a future reader does not mistake this for a loophole.
- **Files modified:** `tests/test_aa4_launcher_purity.py` (within Task 1's own edit — no separate fix commit needed, the corrected version is what was committed)
- **Verification:** `test_no_key_material_in_repository` passes; the non-vacuity control (`t.count('BEGIN RSA PRIVATE KEY')>=1`) and the `>=3`/`>=1` `PHASE_FILES_OWNED` bounds both still hold, confirming the exclusion did not weaken the constant or the sweep's set-equality guarantees for the other eleven files.
- **Committed in:** `3b9087ddd1`

---

**Total deviations:** 1 auto-fixed (1 bug — a self-referential contradiction between two of the plan's own literal requirements)
**Impact on plan:** Narrow, documented carve-out affecting only how this one file treats itself in its own content sweep. All twelve files, including this one, remain fully covered by the existence and set-equality assertions; the other eleven remain fully covered by the content sweep too. No weakening of LAUNCH-01's key-material guarantee for any file other than the test file's own detector-definition source.

## Issues Encountered

None beyond the self-referential sweep contradiction documented above, resolved during Task 1 before its first commit.

## User Setup Required

None — no external service configuration required. All work verified via fixture tests, code inspection, and the bound `./.venv/Scripts/python.exe` interpreter; no live network call, GitHub App use, or credential access was made.

## Verification Results

- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_launcher_purity.py -q` → **14 passed**, 0 failed (7 parametrized violators + clean control + origin guard + 3 new structural + 2 new canary).
- `./.venv/Scripts/python.exe -m ruff check tests/test_aa4_launcher_purity.py` → exit 0.
- `./.venv/Scripts/python.exe -m pytest -q` (full suite) → **123 passed**, 0 failed; the twenty pre-existing test files unaffected by the `logging.Logger.handle` monkeypatch (each installation is `monkeypatch`-scoped and reverted per test).
- `git diff --quiet -- pyproject.toml .github/workflows/ci.yml` → exit 0 (byte-unchanged).
- Preservation: the same 7 pre-existing modified paths (`examples/pilot_request.json` and six Wave 2D files) remain the only tracked modifications outside this plan's scope; 248 untracked paths preserved — both unchanged from the pre-plan baseline.
- Interpreter-binding preflight gate: exit 0, `hayes_verify` resolves inside this repository.
- All Task 1 and Task 2 acceptance-criteria commands (docstring requirement count, `PHASE_FILES_OWNED`/synthetic-control bounds, capsys-absence/capfd/interceptor/getMessage/uuid4 AST gate, no-real-credential-material regex) pass as specified in `01-05-PLAN.md`.

## Next Phase Readiness

- LAUNCH-05's entire automated proof and one of LAUNCH-02's two independent proofs are now complete and non-vacuous, over the real launcher module.
- The phase's thirteenth file (`tests/test_aa4_github_app_launcher.py`, plan `01-04`) already exists on disk (wave 3 sibling landed first in this session), but this plan deliberately did not rely on that — the sweep is scoped to the twelve files it can itself guarantee, per the plan's explicit design.
- Plan `01-06` Task 1 can now run its phase-wide thirteen-file enumeration (`len(ps) == 13`) in wave 4, with both `01-04` and `01-05` landed.
- `pyproject.toml` and `.github/workflows/ci.yml` remain byte-unchanged; no Wave 2D file was touched.

---
*Phase: 01-github-app-launcher*
*Completed: 2026-08-28*

## Self-Check: PASSED

`tests/test_aa4_launcher_purity.py` and this SUMMARY.md verified present on disk. Both task
commits (`3b9087ddd1`, `4fab5289d0`) verified present in `git log --oneline --all`.
