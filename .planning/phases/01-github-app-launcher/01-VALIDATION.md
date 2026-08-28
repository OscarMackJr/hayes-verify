---
phase: 1
slug: github-app-launcher
status: bound
nyquist_compliant: true
wave_0_complete: false
created: 2026-08-27
updated: 2026-08-27
---

# Phase 1 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `01-RESEARCH.md` § Validation Architecture, then **bound to the six phase plans**
> (`01-01` … `01-06`). All tool versions below were measured against this repository's own
> `.venv`, not recalled.

---

## Interpreter Binding (read before running any command here)

**Every command in this document uses `./.venv/Scripts/python.exe`. Never a bare `python`, never
a bare `pytest`.** Bare `python` in this workspace is system Python 3.12, whose `sys.path` carries
an editable-install `.pth` pointing at a *different worktree*,
`C:\temp\standars\hayes-aa4-runtime-promotion\src`. Measured from `C:\temp\standars\hayes-verify`:

| Command | Result |
|---------|--------|
| `python -c "…find_spec('hayes_verify').origin"` | `C:\temp\standars\hayes-aa4-runtime-promotion\src\hayes_verify\__init__.py` — **FOREIGN** |
| `./.venv/Scripts/python.exe -c "…"` (same) | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` — correct |
| `python -m pytest -q` | Interrupted: 6 errors during collection |
| `./.venv/Scripts/python.exe -m pytest -q` | 74 passed |

This is a correctness gate, not hygiene. `assert_pure` resolves first-party modules through
`importlib.util.find_spec`; under bare `python` the transitive-violator fixture would be "rejected"
on the strength of *another repository's* `provenance.py`, and the purity substrate would report
green while analysing an unrelated checkout. Plan `01-01` therefore adds a `_require_in_repo`
guard inside the analyser as a second, independent control.

**Preflight gate** (first acceptance criterion of `01-01` Task 1 and of `01-06` Task 1):

```
./.venv/Scripts/python.exe -c "import importlib.util,pathlib,sys; o=pathlib.Path(importlib.util.find_spec('hayes_verify').origin).resolve(); r=pathlib.Path.cwd().resolve(); sys.exit(0 if str(o).startswith(str(r)) else 1)"
```

**Shell portability.** Structural checks in the plans are written as
`./.venv/Scripts/python.exe -c` invocations rather than `grep`/`wc`/`find`/`ls`, because the
declared primary shell here is PowerShell where those tools are absent or differently named.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Interpreter** | `./.venv/Scripts/python.exe` (Python 3.12.10) — **never bare `python`**, see above |
| **Config file** | `pyproject.toml` → `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) — **must not be modified** (D-20, TEST-04) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_github_app_launcher.py tests/test_aa4_launcher_purity.py tests/test_aa4_governed_result_schema.py -q` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Lint command (scoped)** | `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_github_app_launcher.py tests/test_aa4_*.py tests/fixtures/aa4_purity/` |
| **Estimated runtime** | < 1 second for the phase suite (AST analyser measured at ~3.4 ms/module) |
| **Offline** | Yes — no test in this phase requires network. TEST-01 satisfied by construction. |
| **New files created by this phase** | **13** — launcher (1) + schema (1) + three flat test files (3) + eight fixtures (8). The phase-wide count is enumerated once, at the gate (`01-06-T1`). `01-05`'s key-material sweep is deliberately scoped to the **12** of those it can guarantee, since the thirteenth is its same-wave sibling `01-04`'s output |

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
- **Before `/gsd:verify-work`:** interpreter preflight gate exit 0, full suite green, scoped
  `ruff check` exit 0, and the pre-existing repo-wide `F401` documented as out-of-scope and
  untouched.
- **Max feedback latency:** < 5 seconds.

---

## Per-Task Verification Map

> Task IDs are `{plan}-T{n}`, bound to the six plan files. `Wave` matches the plan's frontmatter
> `wave`. Wave 0 rows are the non-vacuity substrate that must land before any structural assertion
> is trusted; they live in plan `01-01`, which is wave 1 in the execution graph and wave 0 in the
> validation sense (nothing may depend on the analyser until these are green).
> `Status` is filled by the executor as plans land.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 01-01-T1 | 01-01 | 1 (W0) | LAUNCH-05 | T-1-13 | Eight purity fixtures exist, lint clean, never imported | structural | `./.venv/Scripts/python.exe -m ruff check tests/fixtures/aa4_purity/` | ❌ W0 | ⬜ pending |
| 01-01-T1 | 01-01 | 1 (W0) | — | T-1-28 | Interpreter preflight: `hayes_verify` resolves inside this repo root | structural | preflight gate command in § Interpreter Binding | ✅ n/a | ⬜ pending |
| 01-01-T2 | 01-01 | 1 (W0) | LAUNCH-05 | T-1-07 | Violator fixtures exist and are each rejected with the correct branch message | structural | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_launcher_purity.py::test_purity_assertion_rejects_known_violation" -x` | ❌ W0 | ⬜ pending |
| 01-01-T2 | 01-01 | 1 (W0) | LAUNCH-05 | T-1-07 | Clean control accepted (checker not permanently failing) | structural | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_launcher_purity.py::test_purity_assertion_accepts_clean_control" -x` | ❌ W0 | ⬜ pending |
| 01-01-T2 | 01-01 | 1 (W0) | LAUNCH-05 | T-1-28 | First-party origin outside `REPO_ROOT` is a loud error, not a silent pass | structural | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_launcher_purity.py::test_first_party_origin_outside_repo_is_rejected" -x` | ❌ W0 | ⬜ pending |
| 01-02-T1 | 01-02 | 1 | D-15 / LAUNCH-05 | T-1-04, T-1-15 | Envelope schema is itself valid; `mode` const, `state` enum, root `additionalProperties: false` | schema | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_governed_result_schema.py::test_schema_is_itself_valid" -x` | ❌ W0 | ⬜ pending |
| 01-02-T2 | 01-02 | 1 | D-15 | — | Both launcher record shapes conform | schema | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_governed_result_schema.py::test_ready_static_record_validates" "tests/test_aa4_governed_result_schema.py::test_blocked_dpapi_record_validates" -x` | ❌ W0 | ⬜ pending |
| 01-02-T2 | 01-02 | 1 | LAUNCH-05 / LAUNCH-06 | T-1-15, T-1-16 | Five malformations each rejected (reason-with-READY_STATIC, BLOCKED-without-reason, `mode: LIVE`, stray root `token`, invented `state`) | schema (parametrized) | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_governed_result_schema.py::test_schema_rejects_malformed_record" -x` | ❌ W0 | ⬜ pending |
| 01-02-T2 | 01-02 | 1 | LAUNCH-05 | T-1-01 | Unlisted provenance key rejected (five-key allowlist is enforceable, not documented) | schema | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_governed_result_schema.py::test_schema_rejects_unlisted_provenance_key" -x` | ❌ W0 | ⬜ pending |
| 01-03-T1 | 01-03 | 2 | LAUNCH-01 / LAUNCH-03 | T-1-18, T-1-05 | Frozen constants, two-line import block, thirteen-code vocabulary, permission algebra reproduces all six measured cases | structural | plan `01-03` Task 1 `<verify><automated>` | ❌ W0 | ⬜ pending |
| 01-03-T2 | 01-03 | 2 | LAUNCH-06 / D-05 | T-1-03, T-1-06 | Compliant / credential-failure / provider-exception records all schema-conformant; no `SECRET-` leak; no shortfall conflation | structural | plan `01-03` Task 2 `<verify><automated>` | ❌ W0 | ⬜ pending |
| 01-04-T1 | 01-04 | 3 | D-06 | T-1-07 | Compliant fixture → `READY_STATIC`, `reasons == []`, `primary_reason is None`, four PASS checks | unit | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_compliant_state_yields_ready_static" -x` | ❌ W0 | ⬜ pending |
| 01-04-T1 | 01-04 | 3 | LAUNCH-01 | T-1-18 | Record binds App `4738698` / installation `157004879`; identity frozen, no parameter to pass wrong (`TypeError` on `app_id=`) | unit | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_ready_static_record_binds_frozen_identity" -x` | ❌ W0 | ⬜ pending |
| 01-04-T1 | 01-04 | 3 | LAUNCH-01 | T-1-10 | Mis-wired provider describing a different App/installation is refused with its own code | unit (parametrized) | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_identity_mismatch_blocks" -x` | ❌ W0 | ⬜ pending |
| 01-04-T2 | 01-04 | 3 | LAUNCH-03 | T-1-05 | Under-grant → BLOCKED, `LAUNCH_PERMISSION_SHORTFALL` | unit | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_permission_shortfall_blocks" -x` | ❌ W0 | ⬜ pending |
| 01-04-T2 | 01-04 | 3 | LAUNCH-03 (D-10) | T-1-05 | Over-grant / level escalation / unrecognized key each block with a distinct code, shortfall explicitly absent | unit (parametrized) | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_permission_deviation_classes" -x` | ❌ W0 | ⬜ pending |
| 01-04-T2 | 01-04 | 3 | D-07 / D-10 | T-1-05 | Compound permission deviation reports all three classes with no short-circuit | unit | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_permission_compound_deviation_reports_all_classes" -x` | ❌ W0 | ⬜ pending |
| 01-04-T2 | 01-04 | 3 | LAUNCH-04 | T-1-20 | `repository_selection != "selected"` → `LAUNCH_SCOPE_UNBOUNDED`; selected set ≠ `["REPO-001"]` → `LAUNCH_SCOPE_NOT_TARGET_LIMITED`; **`["OscarMackJr/bluto"]` refused** (the only executable proof of A2) | unit (parametrized) | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_scope_refusals" -x` | ❌ W0 | ⬜ pending |
| 01-04-T2 | 01-04 | 3 | D-11 | T-1-06 | Malformed provider state named distinctly; never a shortfall or scope code | unit (parametrized) | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_malformed_installation_state_is_named_distinctly" -x` | ❌ W0 | ⬜ pending |
| 01-04-T3 | 01-04 | 3 | LAUNCH-06 | T-1-04 | `available: false` + `0x8009000B` → BLOCKED, `LAUNCH_CREDENTIAL_PROVISIONING_FAILED`, code passed through opaquely, no fallback key at any depth | unit | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_dpapi_failure_blocks" -x` | ❌ W0 | ⬜ pending |
| 01-04-T3 | 01-04 | 3 | LAUNCH-06 (D-13) | T-1-04 | Any other failure code blocks identically — no DPAPI-specific control flow | unit (parametrized) | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_all_failure_codes_block_identically" -x` | ❌ W0 | ⬜ pending |
| 01-04-T3 | 01-04 | 3 | LAUNCH-02 (D-12) | T-1-01 | Launcher reads exactly `available` + `failure_code`; extra provider keys never copied | unit | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_credential_extra_fields_are_never_copied" -x` | ❌ W0 | ⬜ pending |
| 01-04-T3 | 01-04 | 3 | D-05 / D-11 | T-1-03, T-1-06 | Raising provider → governed BLOCKED dict, never a propagated exception; not conflated with shortfall; exception message never recorded | unit (parametrized) | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_provider_exception_is_converted" -x` | ❌ W0 | ⬜ pending |
| 01-04-T3 | 01-04 | 3 | D-07 / D-17 | T-1-06 | Compound failure yields **all** applicable reasons plus four `checks[]` entries | unit | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_all_failures_reported" -x` | ❌ W0 | ⬜ pending |
| 01-04-T3 | 01-04 | 3 | D-07 / D-11 | T-1-06 | `primary_reason` follows the frozen thirteen-element precedence, not iteration order | unit | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_github_app_launcher.py::test_primary_reason_precedence_is_frozen" -x` | ❌ W0 | ⬜ pending |
| 01-05-T1 | 01-05 | 3 | LAUNCH-05 | T-1-12 | Import closure ⊆ `{__future__, typing}`; no dynamic-import call sites | structural | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted" -x` | ❌ W0 | ⬜ pending |
| 01-05-T1 | 01-05 | 3 | LAUNCH-01 | T-1-12 | No key-file read is possible: allowlist forbids `pathlib`/`os`/`io`; builtin `open` in `FORBIDDEN_CALLS` | structural | same command as the row above (one assertion, four requirements — see its docstring) | ❌ W0 | ⬜ pending |
| 01-05-T1 | 01-05 | 3 | LAUNCH-02 | T-1-02 | Structural (D-18.1): module imports no logging module, performs no file write | structural | same command as the two rows above | ❌ W0 | ⬜ pending |
| 01-05-T1 | 01-05 | 3 | LAUNCH-05 | T-1-04 | No token artifacts: no `token`/`jwt`/`private_key` key in record; no `api.github.com` or `/access_tokens` literal | structural | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_launcher_purity.py::test_no_token_artifacts" -x` | ❌ W0 | ⬜ pending |
| 01-05-T1 | 01-05 | 3 | LAUNCH-01 (TEST-03) | T-1-08 | Sweep over the **twelve** phase files `01-05` can itself guarantee (waves 1–2 outputs plus its own file), bounded by **set equality** against the named `PHASE_FILES_OWNED` constant and against the fixture directory's contents — never a glob count, since the thirteenth file is `01-04`'s same-wave output: no `BEGIN … PRIVATE KEY` / `ghs_` / `ghp_` / `github_pat_`; sweep proved non-vacuous against a synthetic control. The phase-wide thirteen-file enumeration is `01-06-T1` | structural | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository" -x` | ❌ W0 | ⬜ pending |
| 01-05-T2 | 01-05 | 3 | LAUNCH-02 (D-18.2) | T-1-01, T-1-02, T-1-03 | Canary: `SECRET-` sentinel in no return value, no fd-level stdout/stderr, no log record; `PASSTHROUGH-` asserted present | unit | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_launcher_purity.py::test_secret_sentinel_never_surfaces" -x` | ❌ W0 | ⬜ pending |
| 01-05-T2 | 01-05 | 3 | LAUNCH-02 | T-1-22, T-1-23, T-1-24 | Canary harness itself detects a deliberate leak through all five channels (non-vacuity) | unit | `./.venv/Scripts/python.exe -m pytest "tests/test_aa4_launcher_purity.py::test_canary_harness_detects_deliberate_leak" -x` | ❌ W0 | ⬜ pending |
| 01-06-T1 | 01-06 | 4 | TEST-01 | T-1-28 | Full suite green offline under the bound interpreter | suite | `./.venv/Scripts/python.exe -m pytest -q` | ❌ W0 | ⬜ pending |
| 01-06-T1 | 01-06 | 4 | TEST-04 (advance) | T-1-25 | New files lint clean under the existing, unmodified ruff config | lint | scoped `ruff check` command in § Test Infrastructure | ❌ W0 | ⬜ pending |
| 01-06-T1 | 01-06 | 4 | — | T-1-11, T-1-30 | Preservation: `workflow.use_worktrees` asserted `false` **first** (the baseline is uncommitted state a worktree checkout would not carry), then scoped `git diff --numstat -- <7 paths>` byte-identical to the recorded baseline; 7 modified outside `.planning/`, ≥ 248 untracked | structural | preservation commands in `01-06-PLAN.md` Task 1 acceptance criteria | ✅ n/a | ⬜ pending |
| 01-06-T1 | 01-06 | 4 | — | T-1-29 | Exactly thirteen new phase files exist; no `conftest.py` / `__init__.py` under `tests/` | structural | file-count command in `01-06-PLAN.md` Task 1 acceptance criteria | ❌ W0 | ⬜ pending |
| 01-06-T2 | 01-06 | 4 | LAUNCH-05 | T-1-07 | Human code inspection of the launcher, eight points incl. an explicit ruling on D-10's widened refusal | manual (blocking) | none — see § Manual-Only Verifications | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Non-Vacuity Contract

Every negative assertion in this phase — LAUNCH-01, -02, -05 especially — can pass because
nothing happened *or* because the test is inert. Each is therefore paired with a
discrimination proof that must fail if the assertion is hollow:

| Negative assertion | Inertness risk | Discrimination proof |
|---|---|---|
| Import closure allowlisted (LAUNCH-05 / D-02) | Analyser returns `set()` on wrong path, swallowed parse failure, or unentered recursion | Seven violator fixtures under `tests/fixtures/aa4_purity/`, one per mechanism (top-level, function-local, transitive first-party, aliased, dynamic `importlib`, `logging`, `open()`) — analyser must reject each. Plus a clean control it must accept. |
| Import closure allowlisted — **wrong repository** | An editable-install `.pth` on system Python resolves `hayes_verify` into a sibling worktree, so the transitive-violator fixture is "rejected" on the strength of another repo's `provenance.py` and the whole substrate reports green against the wrong source | Two independent controls: every command uses `./.venv/Scripts/python.exe`, and `_require_in_repo` raises inside `_spec_path` when a first-party origin is outside `REPO_ROOT`. `test_first_party_origin_outside_repo_is_rejected` pins the guard in both directions (rejects an outside path, accepts `LAUNCHER`). |
| Canary — return value (LAUNCH-02) | Sentinel never actually injected, so "absent" is trivially true | Two sentinels: `PASSTHROUGH-` **asserted present** in `failure_code` (proves wiring), `SECRET-` asserted absent on unread provider keys. |
| Canary — stdout/stderr (LAUNCH-02) | `capsys` misses `os.write(1, …)` and `sys.__stdout__.write` | `test_canary_harness_detects_deliberate_leak` emits the sentinel three ways; `capfd` must catch all three. |
| Canary — log records (LAUNCH-02) | `caplog` silently captures nothing at DEBUG without `set_level`, or from a `propagate=False` logger | Same test, extended: leak via a `propagate=False` DEBUG logger and via `logger.warning("code=%s", SECRET)`; the `logging.Logger.handle` interceptor scanning `record.getMessage()` must catch both. |
| No private-key material (LAUNCH-01) | Test inspects only the record, not the module or the repo; or the swept file list resolves to zero files | Three independent signals: import allowlist, `FORBIDDEN_CALLS` on builtin `open`, and a sweep whose own non-vacuity is proved against a synthetic in-test key string **and** bounded by **set equality** against a named twelve-path constant plus the fixture directory's contents. Set equality supplies what a bare `>=` count lacked — it fails on a missing path and names it — and, unlike an `== 13` glob count, it does not depend on `01-04`, which shares wave 3 with `01-05`. The phase-wide thirteen-file enumeration lives in `01-06-T1`'s `len(ps) == 13`, in wave 4, after both. |
| Refusal paths (LAUNCH-03 / -04) | Implementation always returns BLOCKED, so every refusal test passes for the wrong reason | Paired `test_compliant_state_yields_ready_static`; refusal tests assert the **specific** reason code, not merely `state == "BLOCKED"`. |
| Registry-identity vocabulary (A2 / LAUNCH-04) | The settlement exists only in prose, so a slug would be silently accepted as equivalent to `REPO-001` | `test_scope_refusals` case 4 passes `["OscarMackJr/bluto"]` and requires `LAUNCH_SCOPE_NOT_TARGET_LIMITED`. This is the phase's **only** executable proof of A2; `01-04` Task 2 forbids removing it and gates the string at exactly one occurrence on that file's **non-comment lines** and zero anywhere in `src/`, so the explanatory comment the task requires cannot collide with the count. |
| Governed BLOCKED, no fallback (LAUNCH-06) | Could build an unauthenticated client and block afterwards | Schema `additionalProperties: false` at the envelope root plus `detail` inspection for `client`/`token`/`jwt` at any depth — a fallback client has nowhere in the record to live, and the allowlist means no HTTP capability exists to build one. |
| "Couldn't verify" ≠ "under-granted" (D-11) | Provider exception mapped to the shortfall code | `test_provider_exception_is_converted` asserts `LAUNCH_INSTALLATION_STATE_UNAVAILABLE` **and** explicitly asserts `LAUNCH_PERMISSION_SHORTFALL` is absent from `reasons`. |
| Preservation attestation (protected Wave 2D work) | "Unchanged from the pre-phase count" is unevaluable if the pre-phase count was never written down | `01-06-PLAN.md` § `<preservation_baseline>` records the measured pre-phase numbers — 7 modified, 248 untracked, and the seven-row `git diff --numstat` table — and the gate asserts the scoped `git diff --numstat -- <those seven paths>` byte-identical, the modified-tracked-path set outside `.planning/` exactly those seven, and untracked `>= 248`. The comparison is itself preconditioned on `.planning/config.json` `workflow.use_worktrees: false`, asserted first (T-1-30): the baseline is uncommitted state that a `git worktree` checkout does not carry, so under worktree isolation the gate would fail spuriously *and* lose its power to detect a bulk modification. |

---

## Wave 0 Requirements

- [ ] **Interpreter binding confirmed** — the preflight gate in § Interpreter Binding exits 0
      before any other Wave 0 item is trusted. Everything below is meaningless under bare
      `python`. (`01-01` Task 1, first acceptance criterion.)
- [ ] `tests/fixtures/aa4_purity/` — seven violator modules + one clean control. **Build
      first** — the purity assertion cannot be trusted until these exist and are shown to
      be rejected. (`01-01` Task 1.)
- [ ] `tests/test_aa4_launcher_purity.py` — import-closure analyser helper, the
      `_require_in_repo` origin guard, its three non-vacuity tests (`01-01` Task 2), then the
      launcher-facing structural assertions, the canary harness, and the canary's own
      leak-detection proof (`01-05` Tasks 1–2).
- [ ] `tests/test_aa4_github_app_launcher.py` — behavioural suite with module-local
      provider stubs (`_state`, `state_provider`, `credential_provider`, `raising_provider`).
      (`01-04` Tasks 1–3.)
- [ ] `tests/test_aa4_governed_result_schema.py` — schema self-validity plus record conformance.
      (`01-02` Task 2.)
- [ ] `schemas/aa4_governed_result.schema.json` — must exist before the schema test and
      before any record-shape assertion. (`01-02` Task 1.)
- [ ] **No `tests/conftest.py`.** The project has none; helpers stay module-local per the
      existing flat, self-contained test-file convention (D-20). Adding one would apply
      globally to the pre-existing Wave 2D tests and risks perturbing protected work.
- [ ] **No framework install needed** — pytest 8.4.2, ruff 0.16.3, jsonschema 4.26.0 are
      installed and working in `./.venv`.

---

## Manual-Only Verifications

| Behavior | Requirement | Task ID | Why Manual | Test Instructions |
|----------|-------------|---------|------------|-------------------|
| Code inspection confirming zero network call sites | LAUNCH-05 (success criterion 4 names "code inspection *and* a fixture test") | 01-06-T2 | The roadmap criterion explicitly requires a human reading of the module alongside the automated assertion | Read `src/hayes_verify/aa4_github_app_launcher.py` end to end; confirm no import outside `{__future__, typing}`, no `open()`, no dynamic import, no URL literal. The automated `test_launcher_import_closure_is_allowlisted` is the machine half of the same criterion. Full eight-point script in `01-06-PLAN.md` Task 2 `<how-to-verify>`. |
| Confirming D-10's exact-contract strictness is recorded as an intentional decision, not scope drift | LAUNCH-03 | 01-06-T2 (point 8) | A governance judgement, not a code property | The reviewer must rule explicitly on inspection point 8; the ruling is recorded verbatim in `01-06-SUMMARY.md`, and Phase 6's implementation review must cite D-10 and record the widened refusal. |
| Confirming the D-20 test-file header reinterpretation | D-20 | 01-06-T1 (recorded, not ruled) | A convention reinterpretation, recorded in `01-01-PLAN.md` `<decisions_settled_here>` | `from __future__ import annotations` is read as a `src/` module rule: the eight fixtures carry it, the three new test files omit it (18 of 20 existing test files omit it). Recorded in the SUMMARY for Phase 6 to cite alongside D-10 and the D-16 refinement. |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies — every task in `01-01` … `01-06`
      carries an `<automated>` block; the sole manual item (`01-06-T2`) is a `<human-check>` that
      supplements, not replaces, `test_launcher_import_closure_is_allowlisted`.
- [x] Sampling continuity: no 3 consecutive tasks without automated verify — the longest
      manual-only run is 1 (`01-06` Task 2).
- [x] Wave 0 covers all MISSING references (fixtures + three test files + schema) — enumerated
      above with owning plan and task.
- [x] Every negative assertion has a paired non-vacuity proof — see § Non-Vacuity Contract, now
      including the wrong-repository and preservation-baseline rows.
- [x] No watch-mode flags — no `--watch`, no `-f`, no `--looponfail` anywhere in the plan set.
- [x] Feedback latency < 5s — phase suite measured < 1s; analyser ~3.4 ms/module.
- [x] Every command in this document and in all six plans uses `./.venv/Scripts/python.exe`, never
      a bare `python` or `pytest`.
- [x] `nyquist_compliant: true` set in frontmatter.
- [ ] `wave_0_complete` — **still false. Wave 0 has not executed.** Flip to `true` only after the
      `01-01` fixtures and analyser are green and the interpreter preflight gate exits 0.

**Approval:** bound to plans `01-01` … `01-06` on 2026-08-27. Execution not yet started.
