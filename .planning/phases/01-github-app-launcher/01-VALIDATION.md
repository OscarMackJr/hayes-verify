---
phase: 1
slug: github-app-launcher
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-08-27
---

# Phase 1 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `01-RESEARCH.md` § Validation Architecture. All tool versions below
> were measured against this repository's own `.venv`, not recalled.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` → `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) — **must not be modified** (D-20, TEST-04) |
| **Quick run command** | `python -m pytest tests/test_aa4_github_app_launcher.py tests/test_aa4_launcher_purity.py tests/test_aa4_governed_result_schema.py -q` |
| **Full suite command** | `python -m pytest -q` |
| **Lint command (scoped)** | `python -m ruff check src/hayes_verify/aa4_github_app_launcher.py tests/test_aa4_*.py tests/fixtures/aa4_purity/` |
| **Estimated runtime** | < 1 second for the phase suite (AST analyser measured at ~3.4 ms/module) |
| **Offline** | Yes — no test in this phase requires network. TEST-01 satisfied by construction. |

**Lint scope is deliberate.** `ruff check src tests` **already fails** on a pre-existing
`F401` at `tests/test_repository_filesystem_registry_promotion.py:2:21`. That file is
protected user work under the preservation constraint and must not be fixed here, so the
Phase 1 lint gate is scoped to files this phase creates. Ruff 0.16.3 also enforces `I001`
(isort) under this config — the violator fixtures must actually *use* their forbidden
imports or they will trip it.

---

## Sampling Rate

- **After every task commit:** run the quick run command above.
- **After every plan wave:** run the full suite command **plus** the scoped `ruff check`.
- **Before `/gsd:verify-work`:** full suite green, scoped `ruff check` exit 0, and the
  pre-existing repo-wide `F401` documented as out-of-scope and untouched.
- **Max feedback latency:** < 5 seconds.

---

## Per-Task Verification Map

> Task IDs are assigned by the planner. Requirement → test bindings below are fixed by
> research; the executor fills `Task ID` / `Plan` / `Wave` / `Status` as plans land.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | 0 | — | — | Violator fixtures exist and are each rejected | structural | `pytest tests/test_aa4_launcher_purity.py::test_purity_assertion_rejects_known_violation -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | 0 | — | — | Clean control accepted (checker not permanently failing) | structural | `pytest tests/test_aa4_launcher_purity.py::test_purity_assertion_accepts_clean_control -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-01 | — | Record binds App `4738698` / installation `157004879`; identity frozen, no parameter to pass wrong | unit | `pytest tests/test_aa4_github_app_launcher.py::test_ready_static_record_binds_frozen_identity -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-01 | — | No key-file read is possible: allowlist forbids `pathlib`/`os`/`io`; builtin `open` in `FORBIDDEN_CALLS` | structural | `pytest tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-01 | — | Repo sweep: no `BEGIN RSA PRIVATE KEY` / `BEGIN PRIVATE KEY` / `ghs_` / `ghp_` / `github_pat_` in phase files | structural | `pytest tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-02 | — | Launcher reads exactly `available` + `failure_code`; extra provider keys never copied | unit | `pytest tests/test_aa4_github_app_launcher.py::test_credential_extra_fields_are_never_copied -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-02 | — | Structural (D-18.1): module imports no logging module, performs no file write | structural | `pytest tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-02 | — | Canary (D-18.2): `SECRET-` sentinel in no return value, no fd-level stdout/stderr, no log record | unit | `pytest tests/test_aa4_launcher_purity.py::test_secret_sentinel_never_surfaces -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-02 | — | Canary harness itself detects a deliberate leak (non-vacuity) | unit | `pytest tests/test_aa4_launcher_purity.py::test_canary_harness_detects_deliberate_leak -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-03 | — | Under-grant → BLOCKED, `LAUNCH_PERMISSION_SHORTFALL` | unit | `pytest tests/test_aa4_github_app_launcher.py::test_permission_shortfall_blocks -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-03 (D-10) | — | Over-grant / level escalation / unrecognized key each block with a distinct code | unit (parametrized) | `pytest tests/test_aa4_github_app_launcher.py::test_permission_deviation_classes -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-04 | — | `repository_selection != "selected"` → `LAUNCH_SCOPE_UNBOUNDED`; selected set ≠ `["REPO-001"]` → `LAUNCH_SCOPE_NOT_TARGET_LIMITED` | unit (parametrized) | `pytest tests/test_aa4_github_app_launcher.py::test_scope_refusals -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-05 | — | Import closure ⊆ `{__future__, typing}`; no dynamic-import call sites | structural | `pytest tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-05 | — | No token artifacts: no `token`/`jwt`/`private_key` key in record; no `api.github.com` or `/access_tokens` literal | structural | `pytest tests/test_aa4_launcher_purity.py::test_no_token_artifacts -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-06 | — | `available: false` + `0x8009000B` → BLOCKED, `LAUNCH_CREDENTIAL_PROVISIONING_FAILED`, code passed through opaquely | unit | `pytest tests/test_aa4_github_app_launcher.py::test_dpapi_failure_blocks -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | LAUNCH-06 (D-13) | — | Any other failure code blocks identically — no DPAPI-specific control flow | unit (parametrized) | `pytest tests/test_aa4_github_app_launcher.py::test_all_failure_codes_block_identically -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | D-05 / D-11 | — | Raising provider → governed BLOCKED dict, never a propagated exception; not conflated with shortfall | unit | `pytest tests/test_aa4_github_app_launcher.py::test_provider_exception_is_converted -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | D-07 / D-17 | — | Compound failure yields **all** applicable reasons plus four `checks[]` entries | unit | `pytest tests/test_aa4_github_app_launcher.py::test_all_failures_reported -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | D-06 | — | Compliant fixture → `READY_STATIC`, `reasons == []`, `primary_reason is None`, four PASS checks | unit | `pytest tests/test_aa4_github_app_launcher.py::test_compliant_state_yields_ready_static -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | D-15 | — | Schema self-valid; both records conform | schema | `pytest tests/test_aa4_governed_result_schema.py -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | — | TEST-04 (advance) | — | New files lint clean under the existing, unmodified ruff config | lint | scoped `ruff check` command above | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Non-Vacuity Contract

Every negative assertion in this phase — LAUNCH-01, -02, -05 especially — can pass because
nothing happened *or* because the test is inert. Each is therefore paired with a
discrimination proof that must fail if the assertion is hollow:

| Negative assertion | Inertness risk | Discrimination proof |
|---|---|---|
| Import closure allowlisted (LAUNCH-05 / D-02) | Analyser returns `set()` on wrong path, swallowed parse failure, or unentered recursion | Seven violator fixtures under `tests/fixtures/aa4_purity/`, one per mechanism (top-level, function-local, transitive first-party, aliased, dynamic `importlib`, `logging`, `open()`) — analyser must reject each. Plus a clean control it must accept. |
| Canary — return value (LAUNCH-02) | Sentinel never actually injected, so "absent" is trivially true | Two sentinels: `PASSTHROUGH-` **asserted present** in `failure_code` (proves wiring), `SECRET-` asserted absent on unread provider keys. |
| Canary — stdout/stderr (LAUNCH-02) | `capsys` misses `os.write(1, …)` and `sys.__stdout__.write` | `test_canary_harness_detects_deliberate_leak` emits the sentinel three ways; `capfd` must catch all three. |
| Canary — log records (LAUNCH-02) | `caplog` silently captures nothing at DEBUG without `set_level`, or from a `propagate=False` logger | Same test, extended: leak via a `propagate=False` DEBUG logger and via `logger.warning("code=%s", SECRET)`; the `logging.Logger.handle` interceptor scanning `record.getMessage()` must catch both. |
| No private-key material (LAUNCH-01) | Test inspects only the record, not the module or the repo | Three independent signals: import allowlist, `FORBIDDEN_CALLS` on builtin `open`, and a repo sweep whose own non-vacuity is proved against a synthetic in-test key string. |
| Refusal paths (LAUNCH-03 / -04) | Implementation always returns BLOCKED, so every refusal test passes for the wrong reason | Paired `test_compliant_state_yields_ready_static`; refusal tests assert the **specific** reason code, not merely `state == "BLOCKED"`. |
| Governed BLOCKED, no fallback (LAUNCH-06) | Could build an unauthenticated client and block afterwards | Schema `additionalProperties: false` at the envelope root plus `detail` inspection for `client`/`token`/`jwt` at any depth — a fallback client has nowhere in the record to live, and the allowlist means no HTTP capability exists to build one. |
| "Couldn't verify" ≠ "under-granted" (D-11) | Provider exception mapped to the shortfall code | `test_provider_exception_is_converted` asserts `LAUNCH_INSTALLATION_STATE_UNAVAILABLE` **and** explicitly asserts `LAUNCH_PERMISSION_SHORTFALL` is absent from `reasons`. |

---

## Wave 0 Requirements

- [ ] `tests/fixtures/aa4_purity/` — seven violator modules + one clean control. **Build
      first** — the purity assertion cannot be trusted until these exist and are shown to
      be rejected.
- [ ] `tests/test_aa4_launcher_purity.py` — import-closure analyser helper, its
      non-vacuity tests, the canary harness, and the canary's own leak-detection proof.
- [ ] `tests/test_aa4_github_app_launcher.py` — behavioural suite with module-local
      provider stubs (`_state`, `state_provider`, `credential_provider`, `raising_provider`).
- [ ] `tests/test_aa4_governed_result_schema.py` — schema self-validity plus record conformance.
- [ ] `schemas/aa4_governed_result.schema.json` — must exist before the schema test and
      before any record-shape assertion.
- [ ] **No `tests/conftest.py`.** The project has none; helpers stay module-local per the
      existing flat, self-contained test-file convention (D-20). Adding one would apply
      globally to the pre-existing Wave 2D tests and risks perturbing protected work.
- [ ] **No framework install needed** — pytest 8.4.2, ruff 0.16.3, jsonschema 4.26.0 are
      installed and working.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Code inspection confirming zero network call sites | LAUNCH-05 (success criterion 4 names "code inspection *and* a fixture test") | The roadmap criterion explicitly requires a human reading of the module alongside the automated assertion | Read `src/hayes_verify/aa4_github_app_launcher.py` end to end; confirm no import outside `{__future__, typing}`, no `open()`, no dynamic import, no URL literal. The automated `test_launcher_import_closure_is_allowlisted` is the machine half of the same criterion. |
| Confirming D-10's exact-contract strictness is recorded as an intentional decision, not scope drift | LAUNCH-03 | A governance judgement, not a code property | Phase 6's implementation review must cite D-10 and record the widened refusal explicitly. |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references (fixtures + four test files + schema)
- [ ] Every negative assertion has a paired non-vacuity proof
- [ ] No watch-mode flags
- [ ] Feedback latency < 5s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
