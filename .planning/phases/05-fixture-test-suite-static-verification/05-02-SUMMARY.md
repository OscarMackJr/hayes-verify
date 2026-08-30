---
phase: 05-fixture-test-suite-static-verification
plan: 02
subsystem: fixture-test-suite-static-verification
tags: [ast-analysis, coverage-gate, pytest, test-tooling]
dependency-graph:
  requires: [tests/test_aa4_launcher_purity.py, tests/test_aa4_real_evidence.py, tests/test_aa4_live_runtime.py, tests/test_aa4_run_orchestration.py]
  provides: [tests/aa4_suite_coverage_analyser.py, tests/test_aa4_suite_analyser.py]
  affects: [05-03-PLAN.md (consumes analyse_coverage() and the observed red set), 05-06-PLAN.md (consumes MODULE_ENTRY_POINTS/module_owned_reason_codes for the structural map)]
tech-stack:
  added: []
  patterns: [derivation-over-enumeration, analyser-identity-pin, one-level-helper-indirection, negation-aware-AST-polarity]
key-files:
  created:
    - tests/aa4_suite_coverage_analyser.py
    - tests/test_aa4_suite_analyser.py
  modified: []
decisions:
  - "D5-03's analyser design: entry-point drive resolved via ast.Call callee matching (Name or Attribute) against a hand-maintained per-module allowlist, with exactly one level of same-file top-level-helper indirection and no more"
  - "A second necessary condition beyond D5-02/D5-03: a code named only under a negated assert (not in / != / UnaryOp-Not) is reported as CoverageReport.negative_only, never as covered, per ROADMAP criterion 2's 'dedicated test' requirement"
  - "Entry-point allowlist kept exactly as the plan's starting set (no widening or narrowing) after empirical validation against all seven uncovered LAUNCH_/RUNTIME_/EVIDENCE_ codes -- all seven are genuine gaps, not analyser deficiencies"
metrics:
  duration: 45min
  completed: 2026-08-30
---

# Phase 5 Plan 02: Behaviour-Coupled Reason-Code Coverage Analyser Summary

Built and proved `tests/aa4_suite_coverage_analyser.py`, a small AST-based analyser that derives all
75 reason codes from the four AA4 modules' own frozen vocabularies and scores a code as covered only
when a single `test_*` function both names it (via `assert` or its own `parametrize` decorator,
recognising `ast.Constant`/`ast.Name`/`ast.Attribute` forms) and drives the owning module's public
governed entry point, directly or through exactly one level of same-file helper indirection.

## What Was Built

**Task 1 — `tests/aa4_suite_coverage_analyser.py`.** Exports `MODULE_REASON_PREFIXES`,
`MODULE_ENTRY_POINTS`, `module_owned_reason_codes`, `derive_test_surface`, `analyse_coverage`, and
`CoverageReport`. No reason-code literal is enumerated anywhere in the file — every vocabulary is
read from `vars(module)` filtered by prefix and self-equality (D-16). The naming rule recognises all
three AST node forms per the plan's `<correction_to_research>` (an `ast.Constant`-only matcher would
have reported nearly every code uncovered, since the verified `EVIDENCE_CLOCK_MALFORMED` reference at
`tests/test_aa4_real_evidence.py:301` is an `ast.Attribute`). The analyser additionally applies a
polarity rule: a code named only under a negated comparison (`not in`, `!=`, `UnaryOp(Not)`) is
recorded under `CoverageReport.negative_only`, never counted as covered — stated and justified in the
module's own docstring, since `assert CODE not in codes` cannot be the dedicated test ROADMAP
criterion 2 requires.

**Task 2 — `tests/test_aa4_suite_analyser.py`.** Two real-case tests (the tautology test covers
nothing; the parametrize-fed clock case is covered through `_run`'s one-level indirection to
`acquire_governed_evidence`), six synthetic controls exercised via `ast.parse`d source strings
against the analyser's own predicates directly (docstring-only, asserted-but-undriven,
parametrize-plus-helper, direct-call, negative-only, two-level-indirection-out-of-bounds), an
analyser-identity pin, non-emptiness gates for every module's vocabulary and allowlist, the
descriptive-helper allowlist-exclusion gate, a report-partition non-vacuity test, and a parametrized
test pinning all six tautology-only `EVIDENCE_` codes as observed-uncovered.

## Interpreter-Origin Preflight (T-1-28)

```
./.venv/Scripts/python.exe -c "import importlib.util,pathlib,sys; o=importlib.util.find_spec('hayes_verify').submodule_search_locations[0]; print(o); sys.exit(0 if pathlib.Path(o).resolve()==pathlib.Path('src/hayes_verify').resolve() else 1)"
```
Printed `C:\temp\standars\hayes-verify\src\hayes_verify`, exit 0. Not the shadowing sibling
worktree.

## Observed Coverage Report (Task 1's verify command)

```
total 75 covered 56 uncovered 19 negative_only 3 named_not_driven 2
```
`covered + uncovered == total` (56 + 19 = 75). This is the number plan 05-03's designed-to-start-red
gate will turn red on (D5-14).

**Verbatim sorted `uncovered` list (19 codes):**
```
EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE
EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE
EVIDENCE_PROVENANCE_MALFORMED
EVIDENCE_PROVENANCE_STAMP_MISSING
EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT
EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE
ORCH_AUTHORIZATION_PROVIDER_UNAVAILABLE
ORCH_EVIDENCE_ENVELOPE_MALFORMED
ORCH_EVIDENCE_ENVELOPE_PROVIDER_UNAVAILABLE
ORCH_LAUNCHER_ENVELOPE_MALFORMED
ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE
ORCH_RESULT_STATE_SUBSTITUTION_REFUSED
ORCH_RUNTIME_ENVELOPE_MALFORMED
ORCH_RUNTIME_ENVELOPE_PROVIDER_UNAVAILABLE
ORCH_SINK_UNAVAILABLE
ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED
ORCH_UNDERLYING_RESULT_FAILED
ORCH_UNDERLYING_RESULT_UNRESOLVED
RUNTIME_PROVENANCE_MALFORMED
```
This is **higher than the 9-code plain-substring floor** re-measured in 05-CONTEXT.md/05-RESEARCH.md
— confirming the phase's own prediction that the true behaviour-coupled figure would exceed the
naive floor. 13 of the 19 are `ORCH_` (plan 05-03's scope); 6 are `EVIDENCE_`; 1 is `RUNTIME_`.

**`negative_only` (3):** `ORCH_RESULT_STATE_SUBSTITUTION_REFUSED`,
`ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED`, `ORCH_UNDERLYING_RESULT_FAILED` — each has at least one
assert-level reference that is only negated (`... not in codes`-shaped) somewhere in the suite; none
has a positive reference anywhere, so each also appears in `uncovered`.

**`named_but_not_driven` (2):** `ORCH_RESULT_STATE_SUBSTITUTION_REFUSED`, `RUNTIME_PROVENANCE_MALFORMED`
— named positively in some function that calls no allowlisted entry point (directly or through one
level of indirection).

**Observed test-surface file count:** `derive_test_surface()` returns **20** files, confirmed
non-empty and confirmed to contain `tests/test_aa4_real_evidence.py`.

## Empirical Entry-Point-Allowlist Validation (05-RESEARCH.md Open Question 2)

Every `LAUNCH_`/`RUNTIME_`/`EVIDENCE_` code the analyser reported uncovered was read by hand against
its owning module's test file. **Zero `LAUNCH_` codes were uncovered** (all 15 covered). One `RUNTIME_`
and six `EVIDENCE_` codes were uncovered; all seven are classified below.

| Code | Classification | Reason |
|---|---|---|
| `RUNTIME_PROVENANCE_MALFORMED` | genuine gap — deferred to plan 05-03 | Named only inside `tests/test_aa4_live_runtime.py::test_primary_reason_precedence_is_frozen`, which asserts a precedence-tuple shape and calls no entry point at all — not `_build`, not `build_ctrl039_runtime_binding`, not `reconstruct_frozen_target_binding`. No other reference exists in the file (confirmed by grep). |
| `EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE` | genuine gap — deferred to plan 05-03 | Referenced exactly once in `tests/test_aa4_real_evidence.py`, inside `_TIER_1_CODES`, consumed only by `test_reason_vocabulary_is_internally_consistent` (the pre-written false green). No other reference exists. |
| `EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE` | genuine gap — deferred to plan 05-03 | Same shape: one reference, inside `_TIER_1_CODES`, same tautology test only. |
| `EVIDENCE_PROVENANCE_MALFORMED` | genuine gap — deferred to plan 05-03 | Same shape: one reference, inside `_TIER_1_CODES`, same tautology test only. |
| `EVIDENCE_PROVENANCE_STAMP_MISSING` | genuine gap — deferred to plan 05-03 | Same shape: one reference, inside `_TIER_2_CODES`, same tautology test only. |
| `EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT` | genuine gap — deferred to plan 05-03 | Same shape: one reference, inside `_TIER_2_CODES`, same tautology test only. |
| `EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE` | genuine gap — deferred to plan 05-03 | Same shape: one reference, inside `_TIER_2_CODES`, same tautology test only. |

**No allowlist widening or narrowing was made.** All seven are the analyser correctly refusing
lexical-only coverage, not an analyser deficiency — confirmed by direct grep of each code across its
owning module's entire test file before classifying. The six `EVIDENCE_` codes are six of the nine
codes the naive substring scan in 05-CONTEXT.md/05-RESEARCH.md credited as "referenced"; the
behaviour-coupled rule correctly separates all six from real coverage.

`build_evidence_request` was kept in `MODULE_ENTRY_POINTS["aa4_live_runtime"]` per the plan's
starting set, confirmed harmless: every call to it in `tests/test_aa4_live_runtime.py` sits inside a
call to the same-file `_build` helper, which itself calls the real entry point
`build_ctrl039_runtime_binding` — so its presence never over-credits a test whose only call is
`build_evidence_request` with no accompanying `_build`/`build_ctrl039_runtime_binding`/
`reconstruct_frozen_target_binding` call (verified by grepping every call site).

## Final `MODULE_ENTRY_POINTS` (verbatim)

```python
MODULE_ENTRY_POINTS: dict[str, frozenset[str]] = {
    "aa4_github_app_launcher": frozenset({"build_github_app_binding"}),
    "aa4_live_runtime": frozenset(
        {
            "build_ctrl039_runtime_binding",
            "reconstruct_frozen_target_binding",
            "build_evidence_request",
        }
    ),
    "aa4_real_evidence": frozenset({"acquire_governed_evidence"}),
    "aa4_run_orchestration": frozenset(
        {
            "seal_blocked_run",
            "evaluate_run_authorization",
            "classify_upstream_envelope",
            "aggregate_underlying_results",
            "evaluate_clock",
        }
    ),
}
```
Unchanged from the plan's starting set — no code, in either task, edited these five allowlist entries
after the empirical validation above.

## Verification

| Check | Result |
|---|---|
| Interpreter-origin preflight (T-1-28) | `src/hayes_verify` resolved, exit 0 |
| `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_analyser.py` | **18 passed**, 0 failed, 0 errors |
| `./.venv/Scripts/python.exe -m pytest -q` (full suite) | **581 passed** (563 plan-time baseline + 18 new), 0 failed, 0 errors |
| Task 1 verify command | exit 0, `total 75 covered 56 uncovered 19 negative_only 3 named_not_driven 2` |
| No reason-code literal in the analyser | `grep -v '^\s*#' tests/aa4_suite_coverage_analyser.py \| grep -c -E '"(LAUNCH\|RUNTIME\|EVIDENCE\|ORCH)_[A-Z_]+"'` → `0` |
| `derive_test_surface()` non-empty, contains `tests/test_aa4_real_evidence.py` | **20** files, contains it |
| `./.venv/Scripts/python.exe -m ruff check tests/aa4_suite_coverage_analyser.py tests/test_aa4_suite_analyser.py` | exit 0 (one SIM102 finding in Task 1's draft and one RUF059 in Task 2's draft were fixed inline before commit — see Deviations) |
| Observed ruff version (D5-06) | `ruff 0.16.3` |
| Phase 2 + Phase 4 file-surface gates (D5-16) | both pass, 2 passed, 0 failed |
| `git diff --quiet` over six prior-phase test files (D5-04) | exit 0 — none modified |
| `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit 0 |
| `ls evidence` | absent (D4-16 intact) |
| `git status --porcelain \| wc -l` | **255 before this plan's own work → 255 after** (both new files fully committed; no leftover untracked/dirty entries) |

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Lint] `tests/aa4_suite_coverage_analyser.py` SIM102 nested-if, found during Task 1's own ruff check**
- **Found during:** Task 1, before commit
- **Issue:** `_codes_in_node`'s `ast.Constant` branch used a nested `if isinstance(...) and: if value in target_codes:` shape ruff's SIM102 flags as combinable.
- **Fix:** Combined into a single `and`-joined condition.
- **Files modified:** `tests/aa4_suite_coverage_analyser.py`
- **Commit:** `02b94582a8` (folded into Task 1's own commit before it was made — no separate commit needed since the fix preceded the first commit of this file)

**2. [Rule 1 - Lint] `tests/test_aa4_suite_analyser.py` import ordering and an unused unpacked variable, found during Task 2's own ruff check**
- **Found during:** Task 2, before commit
- **Issue:** `I001` (import block needed a blank line separating the local/third-party group from the `hayes_verify` first-party group) and `RUF059` (`drives` unpacked but unused in the negative-only synthetic test).
- **Fix:** Added the blank line; renamed the unused unpack target to `_drives`.
- **Files modified:** `tests/test_aa4_suite_analyser.py`
- **Commit:** `83f469cb1a` (folded into Task 2's own commit before it was made)

No other deviations. Plan executed as written, including the interfaces named in `05-02-PLAN.md`'s
`<interfaces>` block — no export was renamed.

## Known Stubs

None. Both files are complete, tested, and consumed by the verify commands above.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern, or schema
change — it is read-only static analysis over the existing test tree and the four already-shipped
modules.

## Self-Check: PASSED

- `tests/aa4_suite_coverage_analyser.py` — FOUND
- `tests/test_aa4_suite_analyser.py` — FOUND
- Commit `02b94582a8` — FOUND in `git log --oneline --all`
- Commit `83f469cb1a` — FOUND in `git log --oneline --all`
