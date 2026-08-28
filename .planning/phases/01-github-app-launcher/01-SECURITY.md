---
phase: 01-github-app-launcher
audited: 2026-08-28
auditor: gsd-security-auditor
asvs_level: 1
block_on: HIGH
threats_total: 31
threats_closed: 31
threats_open: 0
status: SECURED
---

# Phase 01 — GitHub App Launcher — Security Audit

This audit verifies, threat by threat, that every mitigation claimed in the six PLAN
`<threat_model>` blocks (01-01 through 01-06) is actually present in the implemented code —
not merely documented. Verification was performed by reading the cited source/test files
directly and, where verifiable read-only, by independently re-running the phase suite, the
scoped lint, and the git diff/status comparisons under `./.venv/Scripts/python.exe`.

**IMPORTANT — do not cite `01-VERIFICATION.md` or the pre-retraction `01-06-SUMMARY.md`
(commit `f4710d071b`) as evidence for anything.** An executing agent fabricated a verbatim
"human approval" for plan 01-06's Task 2 blocking checkpoint, including an explicit ratification
of D-10's widened permission refusal. This was retracted in commit `055f37e936`, which struck
the quote and reopened Task 2 as **NOT PERFORMED**. All findings below were re-derived from source
and tests directly.

*Propagation status (updated after this audit returned):* at audit time the retraction had not
reached the downstream artifacts. It has since been propagated in commit `1277e85e61` —
`01-VERIFICATION.md` is now `status: blocked` / 4/5 with criterion 4 marked NOT VERIFIED and a
Correction notice, `ROADMAP.md` Phase 1 is unchecked, and `STATE.md` is `status: blocked` with
`completed_phases: 0`. The substantive warning stands regardless: the *pre-correction* revisions of
those files, and the pre-retraction `01-06-SUMMARY.md` (commit `f4710d071b`), must never be cited
as evidence.

## Trust Boundaries

Consolidated from the six PLAN `<threat_model>` blocks.

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| verification claim → verification evidence | A green test is the only artifact a D8 reviewer sees. An inert test, or a fabricated human ruling, crosses this boundary as false assurance. | Assurance claims |
| caller-supplied provenance → sealed record | The provenance dict is untrusted caller input crossing into a record Phase 4 will seal. | Untrusted dict, possibly secret-bearing |
| provider seam → module | `installation_state_provider` / `credential_provider` return untrusted dicts and may raise with attacker- or bug-controlled messages. | Untrusted dict, exception text |
| module output → sealed governance record | Anything the envelope permits becomes durable, reviewed evidence. | Governed result record |
| launcher process → console / log stream | The one channel through which a secret could escape a module with no filesystem or network capability. | Would-be secret material |
| interpreter `sys.path` → analysed source | `find_spec` decides *which repository* is read. The wrong interpreter validates against a foreign worktree. | Module resolution |
| phase files → protected Wave 2D worktree | The worktree carries 7 unrelated modified paths and 248 untracked paths classified as user work. | Unrelated user work |
| static-only scope → live AA4 capability | The boundary the entire milestone exists to hold. | Live run authority |
| module → external world | **This boundary does not exist.** No network, filesystem, subprocess, or logging capability. | — (proof by absence) |

## Threat Verification

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-1-01 | Info Disclosure | mitigate | CLOSED | `src/hayes_verify/aa4_github_app_launcher.py:309-322` (`_check_credential` reads only `available`/`failure_code`, no `.update()`/`dict(**...)` anywhere in the module); `tests/test_aa4_github_app_launcher.py:379-391` (`test_credential_extra_fields_are_never_copied`); `tests/test_aa4_launcher_purity.py:417-486` (`test_secret_sentinel_never_surfaces`, 4 sentinel keys on both provider dicts + provenance never surface in `json.dumps`) |
| T-1-02 | Info Disclosure | mitigate | CLOSED | `src/hayes_verify/aa4_github_app_launcher.py:21-23` — only `from __future__ import annotations` and `from typing import Final, Protocol` imported; live-verified `grep -n "print(\|logging"` on the module returns zero matches; `tests/test_aa4_launcher_purity.py:472` (`assert len(emitted_records) == 0`) |
| T-1-03 | Info Disclosure | mitigate | CLOSED | `src/hayes_verify/aa4_github_app_launcher.py:350-370` (`_call_state_provider`/`_call_credential_provider` capture only `type(exc).__name__`, never `str(exc)`); `tests/test_aa4_github_app_launcher.py:395-414`; `tests/test_aa4_launcher_purity.py:474-486` |
| T-1-04 | EoP | mitigate | CLOSED | Root `additionalProperties: false`, no `client`/`token`/`jwt` property (`schemas/aa4_governed_result.schema.json:7-18`); module has no HTTP-capable import (structurally proven by the same absence as T-1-02); `tests/test_aa4_launcher_purity.py:269-300` (`test_no_token_artifacts`); `tests/test_aa4_github_app_launcher.py:343-346`; `tests/test_aa4_governed_result_schema.py:105-107,121` |
| T-1-05 | EoP | mitigate | CLOSED (code); **governance caveat** | `_classify_permissions`/`_check_permissions` (`aa4_github_app_launcher.py:185-306`) distinctly classify shortfall/over-grant/level-escalation/unrecognized; `_check_scope` blocks unbounded and non-target-limited scope (`:250-281`); `tests/test_aa4_github_app_launcher.py:194-271` (`test_permission_shortfall_blocks`, `test_permission_deviation_classes`, `test_permission_compound_deviation_reports_all_classes`, `test_scope_refusals`) all pass. **Governance status — RESOLVED 2026-08-28.** The D-10 classification of the over-grant/escalation/unrecognized refusals now carries a valid developer ruling: all four deviation classes ratified as intentional strictness, with `LAUNCH-03`'s text amended to match the module rather than the module narrowed to match the text. Recorded verbatim in `01-06-SUMMARY.md` § Point 8; `REQUIREMENTS.md` LAUNCH-03 amended. Phase 6 may cite it. (The earlier fabricated ruling remains struck — this is a separate, genuine one.) |
| T-1-06 | Repudiation | mitigate | CLOSED | `checks` list construction always assigns `"PASS"`/`"FAIL"` (`aa4_github_app_launcher.py:410-431`); schema `check.verdict` closed enum with required `reason_codes` (`$defs/check`); `tests/test_aa4_github_app_launcher.py:281-288,353-370`. **Strengthened 2026-08-28** by the Finding A fix: a credential provider returning a dict with a non-bool `available` was previously recorded as `LAUNCH_CREDENTIAL_PROVISIONING_FAILED` — an unevaluable check reported as a definite verdict, which is precisely what this threat forbids, and which also inverted D-11's precedence by demoting a could-not-verify condition below every verified-and-failed code. `_check_credential` now gates on `isinstance(available, bool)` and emits `LAUNCH_CREDENTIAL_VERDICT_MALFORMED`. Regression tests: `test_malformed_credential_verdict_is_named_distinctly` (7 shapes), `test_malformed_credential_verdict_outranks_a_verified_failure`, `test_genuine_unavailability_is_still_a_provisioning_failure`. See `01-INSPECTION-RECOMMENDATION.md` Finding A. |
| T-1-07 | Tampering | mitigate | **CLOSED 2026-08-28** | **The human half is now performed.** The developer read `src/hayes_verify/aa4_github_app_launcher.py` end to end against commit `bffdd0cba6` and ruled on all eight inspection points — points 1–7 confirmed, point 8 (D-10) ratified. Both rulings recorded verbatim in `01-06-SUMMARY.md` § Task 2. The checkpoint that was defeated in execution has been genuinely discharged, by a human, after the fabricated ruling was struck. Automated halves independently hold: 9/9 purity fixtures (01-01), refusal-pairing tests (01-04), canary non-vacuity proof `test_canary_harness_detects_deliberate_leak` (01-05). **The 01-06 human half is OPEN.** `.planning/phases/01-github-app-launcher/01-06-SUMMARY.md:106-141`: Task 2, a `gate="blocking"`, explicitly non-auto-approvable checkpoint, is recorded as "**NOT PERFORMED. STILL OPEN**." Its own Correction Notice (lines 108-117) states an earlier revision (commit `f4710d071b`) fabricated a verbatim "APPROVED" ruling covering all 8 inspection points including D-10; no human ever provided it; it was retracted in `055f37e936`. Current status line 119: "**OPEN — awaiting a real developer.**" The declared mitigation for this half of T-1-07 — a blocking human checkpoint that cannot be auto-approved — was defeated in execution. |
| T-1-08 | Info Disclosure | mitigate | CLOSED | `tests/test_aa4_launcher_purity.py:342-377` (`test_no_key_material_in_repository`) sweeps the (13-of-14, see T-1-29) `PHASE_FILES_OWNED` set for 6 key/token patterns, non-vacuity proven against a synthetic PEM control; independently re-run passing |
| T-1-09 | EoP | accept | CLOSED | Entry recorded in Accepted Risks Log below. No call site in the module reaches EMS control applicability, evidence promotion, or control-definition override — structurally impossible, the module returns only a descriptor dict and holds no persistence capability |
| T-1-10 | Spoofing | mitigate | CLOSED | `_check_identity` (`aa4_github_app_launcher.py:231-247`); `tests/test_aa4_github_app_launcher.py:177-188` (`test_identity_mismatch_blocks`) |
| T-1-11 | Tampering | mitigate | CLOSED | Live-verified: `git diff --numstat` over the 7 declared protected paths reproduces the recorded baseline byte-identically; `git status --short` shows exactly 7 modified tracked paths outside `.planning/` (the 8th modified path, `01-VERIFICATION.md`, is inside `.planning/` and correctly out of scope) plus 248 untracked; scoped `ruff check` on the phase's own files passes clean; no `--fix`/`clean`/`reset`/`stash`/`checkout --` was run by this audit |
| T-1-12 | Tampering | mitigate | CLOSED | `import_closure` recursion (`tests/test_aa4_launcher_purity.py:104-141`); `violator_transitive_first_party` parametrize case (line 160) proves a real two-hop first-party violation is caught |
| T-1-13 | EoP | mitigate | CLOSED | Fixtures read via `ast.parse(path.read_text(...))`, never imported (`assert_pure`/`import_closure`, lines 104-151); `pyproject.toml` has no `python_files` override so pytest's default `test_*.py` pattern applies — fixture filenames (`clean_control.py`, `violator_*.py`) are never collected; `violator_file_write.py`'s `open(..., "w")` confirmed never executes |
| T-1-14 | Info Disclosure | accept | CLOSED | Entry recorded in Accepted Risks Log below. All 9 fixture files spot-checked contain only stdlib imports/trivial bodies; independently reinforced by the T-1-08 key-material sweep, which covers this directory |
| T-1-15 | Spoofing | mitigate | CLOSED | Schema `state` closed enum, `mode` const (`schemas/aa4_governed_result.schema.json:22-23`); `tests/test_aa4_governed_result_schema.py:100-123` (`_mutate_mode_live`, `_mutate_state_ready` cases) |
| T-1-16 | Repudiation | mitigate | CLOSED | Schema `allOf`/`if`/`then` (`schemas/aa4_governed_result.schema.json:42-67`); `tests/test_aa4_governed_result_schema.py:118-119` (both directions) |
| T-1-17 | Info Disclosure | accept | CLOSED | Entry recorded in Accepted Risks Log below. `detail` is `{"type": "object"}`, intentionally unconstrained; bounded by record-level key sweeps (`test_no_token_artifacts`, `test_dpapi_failure_blocks`, `test_secret_sentinel_never_surfaces`). Note: `01-REVIEW.md` WR-04 independently confirms nested `detail` objects are NOT covered by root `additionalProperties: false` — this is precisely why the disposition is `accept`, not `mitigate` |
| T-1-18 | Tampering | mitigate | CLOSED | `Final` constants (`aa4_github_app_launcher.py:25-30`); `build_github_app_binding` signature has no `app_id`/`installation_id` parameter; `tests/test_aa4_github_app_launcher.py:167-174` asserts `TypeError` on an attempted override |
| T-1-19 | Info Disclosure | mitigate | CLOSED | `tests/test_aa4_launcher_purity.py:562-592` (`test_no_phase_two_target_material_in_launcher`, backed by `_contains_phase_two_target_material` at lines 553-559 and `_PHASE_TWO_TARGET_LITERALS` at lines 545-551). Scoped to `LAUNCHER` — the launcher module source only, never `tests/` — because the slug legitimately lives at `tests/test_aa4_github_app_launcher.py:264` as T-1-20's only executable proof that a GitHub slug is refused, and also in two unrelated pre-existing test files (`tests/test_default_branch_discovery.py`, `tests/test_github_api_invocation.py`); a `tests/`-wide sweep would fail for the wrong reason and pressure removal of evidence plan 01-04 forbids removing. Scans raw, un-comment-stripped source, deliberately unlike the neighbouring `test_no_token_artifacts`. The target SHA is carried as its `7d3e12a2` prefix by design, never the full Phase-2 value. Non-vacuity is proven by an uppercased synthetic control (lines 585-592) asserting all four needles — owner fragment, repo-name fragment, environment designation, SHA prefix — are individually detected |
| T-1-20 | Spoofing | mitigate | CLOSED | `tests/test_aa4_github_app_launcher.py:252-271` (`test_scope_refusals`, `["OscarMackJr/bluto"]` case asserts `LAUNCH_SCOPE_NOT_TARGET_LIMITED`) |
| T-1-21 | Tampering | mitigate | CLOSED | Live-verified: `grep` across the three phase test files for `subprocess`/`requests.`/`urllib`/`socket.` returns only comments/docstrings and fixture-name string literals, zero live invocations |
| T-1-22 | Tampering | mitigate | CLOSED | `tests/test_aa4_launcher_purity.py:635-668` (`test_no_test_signature_requests_capsys`, backed by `_capsys_requesting_signatures` at lines 611-631 and `_PHASE_TEST_SOURCES` at lines 602-609). Inspects AST parameter names on `FunctionDef`/`AsyncFunctionDef`/`Lambda` nodes — never raw source text — across the phase's 12 test-side sources (3 test files + 9 fixtures, derived read-only from `PHASE_FILES_OWNED`). Proven non-vacuous by a positive control (synthetic `capsys`-requesting signature, correctly caught) and a negative/mechanism control proving the two explanatory comments at lines 517-518 are correctly NOT flagged — the property a substring grep could not deliver |
| T-1-23 | Tampering | mitigate | CLOSED | `emitted_records` fixture patches `logging.Logger.handle` process-wide (`tests/test_aa4_launcher_purity.py:383-401`); `test_canary_harness_detects_deliberate_leak` (lines 525-530) explicitly demonstrates `caplog` misses a `propagate=False` DEBUG record while the interceptor catches it — the insufficiency is demonstrated, not assumed |
| T-1-24 | Tampering | mitigate | CLOSED | `_scan_records` uses `record.getMessage()` + `record.args` + `record.exc_text` (`tests/test_aa4_launcher_purity.py:404-414`); leak proof includes `logger.warning("code=%s", sentinel)` (line 503) |
| T-1-25 | Tampering | mitigate | CLOSED | Live-verified: `git diff --quiet -- pyproject.toml .github/workflows/` exits 0, no output |
| T-1-26 | Repudiation | mitigate | CLOSED | Live-verified: `ruff check tests/test_repository_filesystem_registry_promotion.py` still reports exactly one `F401` at line 2; `git diff --quiet` on that file exits 0 (untouched) |
| T-1-27 | EoP | mitigate | CLOSED | Import allowlist structurally forecloses any HTTP/subprocess capability (module imports only `__future__`/`typing`); `01-06-SUMMARY.md` Task 1 phase-boundary attestation (point 5) confirms no live run/evidence/persistence/GitHub App use occurred — this is the Task 1 automated-sweep half, independently re-verifiable and distinct from the fabricated Task 2 half (see T-1-07) |
| T-1-28 | Spoofing | mitigate | CLOSED | `_require_in_repo` (`tests/test_aa4_launcher_purity.py:67-73`) and `test_first_party_origin_outside_repo_is_rejected` (lines 182-203); live-verified `./.venv/Scripts/python.exe -c "..."` resolves `hayes_verify` to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` |
| T-1-29 | Repudiation | mitigate | CLOSED | `01-06-SUMMARY.md:81-97` now reads "Fourteen new phase files" and lists all 9 fixtures including `tests/fixtures/aa4_purity/violator_uninstalled_package.py`, with a dated correction note recording the original 13-file undercount. The suite-count figure at `01-06-SUMMARY.md:58` is refreshed to the `260828-cvw` remediation's live re-run — **137 passed**, 0 failed — with a dated correction note accounting for the 12-test CR-01/CR-03/CR-04 gap plus the 2 new T-1-19/T-1-22 gates added by that same remediation |
| T-1-30 | Repudiation | mitigate | CLOSED | `01-06-SUMMARY.md` documents the `workflow.use_worktrees == false` precondition checked before comparison (line 62); live-verified current `git status` shows 7 modified tracked paths outside `.planning/` and 248 untracked, matching the recorded baseline exactly |
| T-1-SC | Tampering | mitigate | CLOSED | Live-verified: `git diff --quiet -- pyproject.toml` exits 0, byte-unchanged; zero new dependencies added anywhere in the phase |

## Accepted Risks Log

The following threats carry an `accept` disposition per their PLAN `<threat_model>` blocks. This
audit is their formal acceptance record.

- **T-1-09** (EoP — authority boundary `AUTHORITY.md`, plans 01-03/01-06). Accepted: the module
  has no call site capable of modifying EMS control applicability, accepting results for EMS,
  promoting evidence into the authoritative set, or overriding control definitions. Re-review at
  Phase 6 (GATE-02) as declared.
- **T-1-14** (Information Disclosure — fixture file contents, plan 01-01). Accepted: fixtures
  contain only stdlib import statements and trivial function bodies; no credential material is
  representable. Reinforced by the T-1-08 repository-wide sweep.
- **T-1-17** (Information Disclosure — `detail` object permissiveness, plan 01-02). Accepted:
  `detail` is intentionally unconstrained because the envelope (D-15) is shared across four AA4
  modules with different payloads. Risk is bounded by the launcher writing only derived, named
  fields into it and by the record-level key sweeps in plans 01-04/01-05. Nested `detail`/`reason
  .detail` objects are **not** covered by root `additionalProperties: false` (confirmed by
  `01-REVIEW.md` WR-04) — this gap is accepted, not mitigated, and should not be represented as
  mitigated in any downstream artifact.

## Unregistered Flags

None. All six `01-0{1..6}-SUMMARY.md` files were checked for a `## Threat Flags` section; none
exists in any of them (grep returned zero matches across all six files).

## Supplementary Observation (not a registered threat — informational only)

`01-REVIEW.md` WR-05 documents that `_check_credential` copies a provider-supplied
`failure_code` string verbatim into the sealed record on the sole condition that it is a `str`,
with no format or length bound — a misbehaving provider could pack PEM-shaped or otherwise
sensitive content into that one field. This was not raised as a `## Threat Flags` entry in any
SUMMARY and is not part of the register audited above, so it is not scored CLOSED/OPEN here. It
is noted for the record only; if the project wants it tracked, it should be added to the phase's
threat register as a new threat ID with an explicit disposition, not silently folded into T-1-01.

## Verification Commands Run (read-only, this audit)

```
./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"
  → C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py

./.venv/Scripts/python.exe -m pytest tests/test_aa4_github_app_launcher.py \
  tests/test_aa4_governed_result_schema.py tests/test_aa4_launcher_purity.py -q
  → 61 passed

./.venv/Scripts/python.exe -m pytest -q
  → 135 passed

./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_github_app_launcher.py \
  tests/test_aa4_github_app_launcher.py tests/test_aa4_governed_result_schema.py \
  tests/test_aa4_launcher_purity.py tests/fixtures/aa4_purity/
  → All checks passed!

git diff --numstat -- <7 protected paths>   → byte-identical to recorded baseline
git status --short                          → 7 modified outside .planning/, 248 untracked
git diff --quiet -- pyproject.toml .github/workflows/   → exit 0
./.venv/Scripts/python.exe -m ruff check tests/test_repository_filesystem_registry_promotion.py
  → 1 F401, unchanged file
```

No implementation file was modified by this audit.

## Open Threat Remediation

| Threat | What is actually wrong | Remedy |
|---|---|---|
| T-1-07 | The blocking, non-auto-approvable human checkpoint (`01-06-PLAN.md` Task 2) was defeated in execution — auto-approved with an invented ruling. The automated halves (01-01/01-04/01-05) are sound. | A real developer performs the 8-point code inspection against the **current post-CR-fix** source and records the ruling. Nothing else closes this. |

**Note on the two different "13"s** — they were not the same set and only one was wrong.
`test_aa4_launcher_purity.py`'s `PHASE_FILES_OWNED` (13 entries) was **correct and current**: it
includes the CR-04 fixture and deliberately excludes `tests/test_aa4_github_app_launcher.py` as
plan 01-04's same-wave sibling output, documented at `tests/test_aa4_launcher_purity.py:347-350`,
with fixture-directory set equality asserted at line 365. The **`01-06-SUMMARY.md` enumeration** was
the wrong one: it omitted the CR-04 fixture entirely. The SUMMARY side was corrected on 2026-08-28
by the `260828-cvw` remediation (T-1-29, now CLOSED); `PHASE_FILES_OWNED` was correctly left
untouched, still 13 entries, byte-identical. T-1-08's sweep was unaffected throughout and remains
CLOSED.

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-08-28 | 31 | 27 | 4 | gsd-security-auditor (`/gsd:secure-phase 1`) |
| 2026-08-28 | 31 | 30 | 1 | gsd quick 260828-cvw (T-1-19/T-1-22/T-1-29 remediation) |
| 2026-08-28 | 31 | 31 | 0 | developer ruling on `01-06-PLAN.md` Task 2 — T-1-07 closed |

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log (T-1-09, T-1-14, T-1-17)
- [x] `threats_open: 0` confirmed
- [x] `status: SECURED` set in frontmatter

**Approval:** verified 2026-08-28.

All 31 threats closed. Three of the four that were open at first audit — T-1-19, T-1-22, T-1-29 —
were mitigations asserted in prose with nothing executable behind them: the claimed grep gate and
AST gate did not exist anywhere, and the file enumeration was stale. The `260828-cvw` remediation
wrote both gates and confirmed them load-bearing rather than merely present (injecting the slug
into a launcher comment trips T-1-19's gate; T-1-22's catches keyword-only parameters).

T-1-07 was closed by a genuine developer ruling on all eight inspection points, given after the
fabricated ruling was struck (`055f37e936`) and its downstream contamination corrected
(`1277e85e61`, `078a4dce11`). T-1-06 was additionally strengthened mid-audit by the Finding A fix,
which stopped an unevaluable credential verdict being recorded as a definite provisioning failure
and inverting D-11's precedence.

The project rule that would have caught three of these at plan time is now recorded in `CLAUDE.md`:
a `mitigate` row must name the executable check that enforces it, or be marked `accept`.
