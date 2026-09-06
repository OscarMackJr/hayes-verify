---
phase: 12-lint-enforcement
verified: 2026-09-06T00:00:00Z
status: gaps_found
score: 3/5 must-haves verified
overrides_applied: 0
gaps:
  - truth: "The permanent test proving E501 selection is live cannot be silently neutralized by a future config change (CR-01)"
    status: failed
    reason: >
      `_selects_e501` in `tests/test_aa4_suite_lint.py:282-293` returns True purely on
      `"E501" in lint["extend-select"]`. It never inspects `lint.extend-ignore`, `lint.exclude`,
      `lint.extend-exclude`, or a bare `lint.select` key. Independently reproduced this session:
      a `pyproject.toml` carrying `extend-select = ["E501"]` plus `extend-ignore = ["E501"]` makes
      ruff 0.16.3 report zero E501 findings against a file with real over-length lines (exit 0,
      "All checks passed!"), while `_selects_e501` still returns `True` and the shipped test would
      still pass green on that config. This is the exact fail-open class — a passing check whose
      docstring asserts a control the predicate does not implement — that CLAUDE.md's
      "Threat models: a mitigation must name what enforces it" rule exists to prevent, and it is
      the identical failure mode (E501 accepted as selected without being driven) that this phase
      itself was created to close.
    artifacts:
      - path: "tests/test_aa4_suite_lint.py"
        issue: "_selects_e501 (lines 282-293) and _RUFF_LINT_TABLE_SUPPRESSION_KEYS (line 242, currently just (\"ignore\", \"per-file-ignores\")) do not check lint.extend-ignore, lint.exclude, lint.extend-exclude, or a bare lint.select key"
    missing:
      - "Extend _selects_e501 to reject a config carrying a bare `select` key (D12-02's own named trap) and widen the suppression-key tuple to include extend-ignore/exclude/extend-exclude"
      - "Add non-vacuity assertions proving the widened predicate discriminates in both directions (a neutralizing key must flip the result to False)"
  - truth: "The written record honestly accounts for every consequence of selecting E501 in the project-root pyproject.toml, including files outside the milestone's corrected scope (CR-02)"
    status: failed
    reason: >
      `[tool.ruff.lint] extend-select = ["E501"]` at pyproject.toml's root applies repository-wide,
      not only to the 100 src/tests files this phase gates. Independently measured this session:
      `git ls-files -- '*.py' | xargs ruff check --select E501` reports 357 errors (12 in-scope,
      matching 12-LINT-MEASUREMENT.md exactly, plus 345 in the 137 tracked scripts/*.py files this
      phase never scoped). `12-LINT-MEASUREMENT.md`'s "Accepted residuals" section names exactly
      three residuals (T-12-1b docstring semantics, T-12-9 stale citations, T-12-4 the
      protected-worktree rule) and omits this fourth, larger one entirely. Grepping all phase
      documents for "137", "345", "scripts/", "repository-wide", "whole repository", "entire
      repository" finds nothing that discloses or dispositions it. A plain `ruff check .` or
      `ruff check scripts/` now fails where it did not before this phase (independently confirmed:
      681 total findings, 345 of them E501, against git-ls-files-scoped scripts/*.py), and no plan
      or record says so.
    artifacts:
      - path: ".planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md"
        issue: "Section 'Accepted residuals' does not name the 137-file / 345-violation ungated remainder the repo-wide config change created"
      - path: "tests/test_lint_line_length_regression.py"
        issue: "_tracked_python_surface() sweeps only git ls-files -- 'src/*.py' 'tests/*.py' (100 files); the other 137 tracked .py files E501 now applies to are entirely unswept, with no test asserting the boundary between config reach and gate reach"
    missing:
      - "Pick and record one of: (1) narrow the ruff config to the gated surface via a pinned per-file-ignores exemption scoped to scripts/*.py, widening the CR-01 suppression-key check to allow only that one named, pinned entry; (2) widen the regression gate's tracked surface to git ls-files -- '*.py' and disposition the 345 lines the same way the 12 in src/tests already are; (3) record this explicitly as a fourth accepted residual in 12-LINT-MEASUREMENT.md, naming the count and stating plainly that ruff check . now fails"
      - "An executable boundary check (e.g. test_the_gate_surface_and_the_ruff_config_reach_agree, per 12-REVIEW.md CR-02's suggested fix) so the config's reach and the gate's reach cannot silently diverge again without a test noticing"
---

# Phase 12: Lint Enforcement Verification Report

**Phase Goal:** `ruff` actually enforces the `line-length = 100` this project declares, the lines it
surfaces are corrected within the milestone's scope, and v1.0's W6 is re-measured and honestly
dispositioned — closing WR-07 and v1.0's W6.

**Verified:** 2026-09-06
**Status:** gaps_found
**Re-verification:** No — initial verification

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | ROADMAP SC1 — E501 is selected via `extend-select`, and a documented command proves the 0→N transition (live, not merely declared) | ✓ VERIFIED | `pyproject.toml` carries `[tool.ruff.lint] extend-select = ["E501"]` with no neutralizing key present today. Independently re-ran `git ls-files -- 'src/*.py' 'tests/*.py' \| xargs ruff check --select E501` — **12 errors**, exact match to `12-LINT-MEASUREMENT.md`'s final measurement. `12-LINT-MEASUREMENT.md`'s Before/After capture shows the genuine config-driven transition `All checks passed!` (exit 0) → `Found 234 errors.` (exit 1/123), which is real, empirical, and correctly distinguished from the non-transitioning `--select E501` enumeration form. |
| 2 | ROADMAP SC2 — every E501 violation inside the milestone's declared scope (100 files, src/tests) is corrected, with a written record naming scope and confirming T-1-11 held | ✓ VERIFIED | Independently reproduced the 12-line residual exactly (9 `# enforced-by:` marker lines under Q12-A's genuinely-performed `accept-nine` ruling, 3 irreducible `def` signatures under D12-20). Verified the `accept-nine` verbatim ruling is identically transcribed in `12-CONTEXT.md` and `12-LINT-MEASUREMENT.md`. Confirmed `git status --porcelain -- 'src/*.py' 'tests/*.py' \| grep -c '^??'` still returns 24 (Wave 2D baseline unchanged). No `TBD`/`FIXME`/`XXX` marker found in any of the 55 files this phase's diff (`e5f589eb6e..HEAD`) touched under src/tests/pyproject.toml. |
| 3 | ROADMAP SC3 — v1.0's W6 is re-measured against the live tree (not quoted from the audit), and every file is confirmed compliant, fixed, or dispositioned | ✓ VERIFIED | Ran `_derive_aa4_lint_surface()` live: **47** files, unchanged from the audit, and confirmed no `d8_*` file is inside it. Confirmed 6 tracked `d8_*` files, and confirmed `ruff check --select E501` against all six reports `All checks passed!` (0 violations — LINT-02 discharged them). Ran the new gate `tests/test_lint_line_length_regression.py` live: 6/6 tests pass, and it independently asserts the six `d8_*` files sit inside its tracked surface and outside the AA4 surface. |
| 4 | The permanent test that is supposed to prove E501 selection is live cannot be silently defeated by a future config edit | ✗ FAILED | See gap CR-01. Independently reproduced the fail-open: `_selects_e501` returns `True`, and the shipped test would stay green, on a config where `extend-ignore = ["E501"]` genuinely disables E501 under real ruff 0.16.3 (measured: 0 findings, exit 0). |
| 5 | The written record honestly discloses every consequence of turning E501 on repository-wide via project-root `pyproject.toml`, not only the milestone-scoped subset it corrected | ✗ FAILED | See gap CR-02. Independently measured 345 E501 violations across 137 tracked `.py` files (all under `scripts/`) that the new config now governs and the phase's gate, tests, and "Accepted residuals" section never mention. `ruff check scripts/` (using the now-repo-wide config) fails where it did not before this phase. |

**Score:** 3/5 truths verified

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `pyproject.toml` `[tool.ruff.lint] extend-select` | Selects E501, no neutralizing key present | ✓ VERIFIED | Confirmed by direct read: only `line-length = 100` and `extend-select = ["E501"]`; no `select`, `ignore`, `extend-ignore` keys present today |
| `tests/test_aa4_suite_lint.py::test_ruff_configuration_selects_e501` | Non-vacuous pin proving E501 selected | ⚠️ DEFECT | Exists, passes (10/10 tests in file pass), but `_selects_e501`'s predicate has a measured fail-open (CR-01) — it does not detect `extend-ignore`, `exclude`, or a bare `select` key that would neutralize the selection |
| `tests/test_lint_line_length_regression.py` | New git-ls-files-derived line-length regression gate (LINT-03) | ✓ VERIFIED, with scope gap | File exists (419 lines per review, confirmed present), 6/6 tests pass live. Correctly covers the declared 100-file src/tests surface and the W6 `d8_*` population. Does **not** cover the 137 files outside that surface that the repo-wide config change also now governs (CR-02) |
| `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` | Single governance record for all phase measurements | ⚠️ INCOMPLETE | Comprehensive and independently re-verified accurate for everything it states (before/after transition, Q12-A, D12-20, W6 re-derivation, T-1-11 confirmation, final 12-line residual). Its "Accepted residuals" section is incomplete — omits the CR-02 finding entirely |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `pyproject.toml` config change | `tests/test_aa4_suite_lint.py` pin | `_selects_e501` reading `tomllib`-parsed config | ⚠️ PARTIAL | Wired and currently correct, but the predicate under-covers the config surface it's meant to guard (CR-01) |
| `pyproject.toml` config change | Actual ruff behavior on the declared scope | `ruff check` (config-driven) | ✓ WIRED | Independently confirmed: 12 residual violations reported, matching the written record exactly |
| `pyproject.toml` config change | Actual ruff behavior repo-wide | `tests/test_lint_line_length_regression.py`'s `_tracked_python_surface()` | ✗ NOT WIRED | The regression gate's surface (`git ls-files -- 'src/*.py' 'tests/*.py'`) does not reach the 137 files the config change also governs; no link exists between the two (CR-02) |

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| LINT-01 | 12-01 | ruff enforces line-length=100; E501 selected and proven live | ✓ SATISFIED, with a caveat | Live today (independently measured); the proving mechanism (permanent test) has a fail-open (CR-01) that weakens future-regression confidence |
| LINT-02 | 12-02..12-10 | Every E501 violation in milestone scope corrected | ✓ SATISFIED for declared scope | 12-line residual, all genuinely dispositioned in writing (Q12-A, D12-20); the config's actual (undisclosed) repo-wide reach beyond that scope is CR-02 |
| LINT-03 | 12-08, 12-09, 12-10 | v1.0's W6 re-measured and honestly dispositioned | ✓ SATISFIED | 47-file AA4 surface confirmed unchanged; 52-file ungated tracked remainder now gated by the new regression test; W6's own 6 `d8_*` files confirmed clean and inside the new gate's surface |

No orphaned requirement IDs: REQUIREMENTS.md maps only LINT-01/02/03 to Phase 12, and all three appear in at least one plan's `requirements` frontmatter field.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `tests/test_aa4_suite_lint.py` | 282-293 | Fail-open predicate (`_selects_e501` ignores neutralizing keys) | 🛑 Blocker-class | CR-01 — see gap above |
| `tests/test_lint_line_length_regression.py` | 82-89 | Scope gap (`_tracked_python_surface` covers 100 of 237 tracked files) | 🛑 Blocker-class | CR-02 — see gap above |
| `tests/test_lint_line_length_regression.py` | 192-195 | `_is_exempt_line`'s D12-20 exemption matches a `def {name}(` **prefix**, not the pinned minimal zero-parameter form | ⚠️ Warning | Independently reproduced: a synthetic 177-character line with extra parameters on one of the three pinned names is exempted, though the stated rationale ("the minimal form already exceeds 100") does not apply to it. Not currently triggered (no such line exists today), but the load-bearing test does not catch a future signature change inheriting an unearned exemption. |
| Various (`tests/test_lint_line_length_regression.py`) | multiple | 8 additional warnings/info items (marker-length measurement scope, count-only pinning, tautological assertions, `len()` vs display-width divergence, subprocess hardening, import-closure claim overstatement, documentation/predicate mismatch, review-scope note) | ℹ️ Info/Warning | Reviewed in `12-REVIEW.md` WR-02 through WR-10 / IN-01 through IN-07; not independently re-driven in full here, but the two I did check (WR-01, and the CR pair) reproduced exactly as claimed, giving no reason to doubt the rest |
| — | — | `TBD`/`FIXME`/`XXX` scan across all 55 files this phase's diff touched | — | None found |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Config-driven ruff reports exactly the documented 12-line residual | `git ls-files -- 'src/*.py' 'tests/*.py' \| xargs ./.venv/Scripts/python.exe -m ruff check --no-cache` | 12 errors, exact line/file match to `12-LINT-MEASUREMENT.md` | ✓ PASS |
| New regression gate passes | `./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py -q` | 6 passed in 1.14s | ✓ PASS |
| Config pin test passes | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py -q` | 10 passed in 0.49s | ✓ PASS |
| W6's `d8_*` population is fully AA4-surface-clean | `./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache` against the 6 `d8_*` files | `All checks passed!` | ✓ PASS |
| Spot-check three touched test files for regressions | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py tests/test_stream_adapter_ruby.py tests/test_d8_closure_structural_map.py -q` | 105 passed in 61.97s | ✓ PASS |
| CR-01 fail-open reproduction | Throwaway `pyproject.toml` with `extend-select=["E501"]` + `extend-ignore=["E501"]` against a genuinely over-length line, `ruff check --config` | `All checks passed!`, exit 0 | ✓ REPRODUCED (defect confirmed) |
| CR-02 scope gap reproduction | `git ls-files -- '*.py' \| xargs ruff check --select E501` vs. `git ls-files -- 'scripts/*.py' \| xargs ruff check --select E501` | 357 total; 345 of them in `scripts/*.py` | ✓ REPRODUCED (defect confirmed) |

### Probe Execution

Not applicable — this phase has no `scripts/*/tests/probe-*.sh` convention and none is declared in any PLAN/SUMMARY.

### Full-Suite Evidence (D12-09's five-run budget)

Per CLAUDE.md, the full pytest suite was **not** re-run in this verification — all five budgeted runs
are spent, with the fifth (plan `12-10`, this session's basis) measuring **1289 passed / 0 failed / 0
errors in 446.49s**. This figure is cited, not re-measured. Targeted per-file runs above (105 tests
across 3 files touched by this phase) passed cleanly and are consistent with that full-suite result.

### Human Verification Required

None. Every truth above was resolved by direct code inspection or live command execution; no item
requires subjective/visual/real-time judgment. The two failed truths (CR-01, CR-02) are concrete,
reproducible technical defects with named fixes, not judgment calls — they belong in the gaps
structure above for the next planning cycle to close, not in a human-verification checklist.

### Gaps Summary

Three of five observable truths (matching all three literal ROADMAP success criteria) are genuinely
achieved and were independently re-measured, not merely read from `12-LINT-MEASUREMENT.md`. The
phase's core claim — E501 is now live, the milestone-scoped violations are corrected or genuinely
dispositioned, and W6 is honestly re-derived — holds up under adversarial, from-scratch
re-measurement.

Two gaps remain, both found by the phase's own committed code review (`12-REVIEW.md` CR-01/CR-02)
and both independently reproduced here rather than taken on the review's word:

1. **CR-01** — the permanent test meant to prove "E501 is selected, not merely declared" has a
   measured fail-open: it would stay green on a config that genuinely disables E501 via
   `extend-ignore` or neutralizes ruff's default rule set via a bare `select` key. This is the exact
   failure class (a green check that asserts an unenforced control) this phase exists to eliminate,
   reproduced now inside the phase's own new machinery.
2. **CR-02** — turning E501 on at `pyproject.toml`'s project root is, by ruff's own semantics, a
   repository-wide change. The phase's regression gate and written record scope to 100 of 237
   tracked `.py` files; the other 137 (`scripts/*.py`) now carry 345 E501 findings that no test,
   plan, or record in this phase names, discloses, or dispositions. `12-LINT-MEASUREMENT.md`'s
   "Accepted residuals" section claims completeness (three named residuals) while omitting this
   fourth, larger one.

Both are concrete, fixable, and each has three-plus named remediation options in the gap entries
above. Neither is deferred to a later phase — Phase 13 (Governance Coverage) and Phase 14 (v1.0 Debt
Triage) address unrelated pre-existing v1.0 debt items and SECURITY.md/frontmatter gaps, not this
phase's own newly-created ungated surface.

---

_Verified: 2026-09-06_
_Verifier: Claude (gsd-verifier)_
