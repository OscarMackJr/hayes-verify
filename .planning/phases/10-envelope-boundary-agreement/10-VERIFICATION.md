---
phase: 10-envelope-boundary-agreement
verified: 2026-09-04T00:00:00Z
status: gaps_found
score: 3/4 roadmap+plan truths verified (1 plan-level truth FAILED, 2 warnings on partial claims)
overrides_applied: 0
gaps:
  - truth: "A field read by one boundary predicate and not the other fails the test unless it is on an explicit, commented allowlist (10-03-PLAN.md must_have)"
    status: failed
    reason: >
      Reproduced CR-03 independently. `_EnvelopeFieldReadVisitor._in_scope()`
      (tests/test_portfolio_envelope_boundary_agreement.py:800-801) tests only whether the
      *current enclosing function name* is in `_BOUNDARY_SURFACE_FUNCTIONS`. A module-level
      helper called from `_envelope_boundary_ok`/`_certification_refusal_for_stream` but not
      itself declared in `_BOUNDARY_SURFACE_FUNCTIONS` is invisible: driving
      `_scan_envelope_field_reads` over a synthetic module where such a helper reads a new
      envelope field returns `found: set(), unresolved: []` — zero found, and not reported as
      unresolved. The in-file comment at :732-734 states the opposite ("adding a helper to a
      boundary predicate without adding it here is a visible failure, not a silent narrowing of
      the gate") — that claim is false as written; only helpers *declared* in the scope dict are
      covered, and nothing checks the declaration for completeness against the real call graph.
    artifacts:
      - path: "tests/test_portfolio_envelope_boundary_agreement.py"
        issue: "Lines 732-734: scope-declaration comment claims a completeness guarantee the == pin at ::test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules does not provide. The pin catches an edited constant; it cannot catch an undeclared helper added to either module."
    missing:
      - "Either derive _BOUNDARY_SURFACE_FUNCTIONS by call-graph closure from the two named entry points (the fix CR-03 sketches), or rewrite the comment to state the true, narrower guarantee (\"the pin catches an edit to this constant; it does not catch an undeclared helper\") per CLAUDE.md's own threat-model rule — a control asserted in prose that no code enforces must not be written."
deferred: []
human_verification: []
---

# Phase 10: Envelope Boundary Agreement Verification Report

**Phase Goal:** The coverage matrix (`portfolio_coverage_matrix.py`) and the certification gate
(`portfolio_certification_gate.py`) agree, in both directions, on what a well-formed envelope is —
closing GAP-1 and verifier W-2's unreachable check-4 arm for ruby and cpp3.

**Verified:** 2026-09-04
**Status:** gaps_found
**Re-verification:** No — initial verification

**Note on scope.** This report evaluates the three ROADMAP-literal success criteria (all three hold
up under direct measurement) *and* the PLAN-level must-haves that support them, per the merge rule
in the verification process (PLAN truths may add to, never subtract from, ROADMAP truths). One
PLAN-level truth — the AST field-set gate's claimed completeness — is measured FALSE. This is a real
gap in a supporting protection, not a falsification of the three numbered ROADMAP criteria, which
are independently verified below with their own evidence.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | **ROADMAP Criterion 1** — a parametrized fixture test degrades every field either module reads (absent/empty/wrong-typed) and asserts joint refuse/accept; the four named divergences are each closed with the choice written down | ✓ VERIFIED | 40-case table (8 fields × 5 mutation kinds incl. `null`/`degenerate`) measured passing: `pytest tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case -q` → `40 passed`. 10-BOUNDARY-DECISIONS.md § Section 1 records all four divergences, direction, reason, and named enforcing tests. All cited test names manually re-collected and confirmed to resolve (see Requirements Coverage below). |
| 2 | **ROADMAP Criterion 2** — check-4 unreachability for ruby/cpp3 proven by a named test beyond two `==` pins and a comment; D9-05 verdict-token sweep pinned unchanged | ⚠️ PARTIALLY VERIFIED | `test_the_envelope_boundary_check_4_arm_is_structurally_unreachable_for_ruby_and_cpp3` exists and does more than a comment: it pins the whole `BLOCKING_RECORDED_STATUS` table by `==`, requires every stream to carry an explicit entry, and AST-counts single-route-ness via `_blocked_return_sites`, with a driven companion (`..._still_fires_for_aa4...`, `..._does_not_fire_for_ruby_or_cpp3...` — 8 parametrized cases). The D9-05 sweep is pinned in 3 legs by `test_the_envelope_boundary_verdict_sweep_is_not_weakened`, measured passing. **However**, `_blocked_return_sites` itself is measured incomplete (WR-02, reproduced independently by reading `_guard_mentions_blocking_recorded_status`, tests/test_portfolio_envelope_boundary_agreement.py:1227-1231): it only matches a bare `ast.Name` return value (misses a local alias, an index into the reason-code tuple, or the string literal), and its guard check tests only whether `BLOCKING_RECORDED_STATUS` is *mentioned* in the enclosing `if`'s test expression, not which branch the return sits in — an inverted guard (`if status in BLOCKING...: pass else: return CERTIFICATION_STREAM_BLOCKED`) is reported as correctly guarded. The test's own docstring claims "provably no second path... for any input" (:1256-1258); that claim is not supported by the mechanism as measured. The ROADMAP's literal bar ("rather than leaving that resting only on two `==` pins and a comment") is cleared — real, non-trivial code exists beyond a comment — but the "proof" oversells its own soundness. |
| 3 | **ROADMAP Criterion 3** — a non-vacuity control demonstrates the sweep fires, observed red before the fix, green after | ✓ VERIFIED | 10-01-SUMMARY.md § Pre-Fix RED Observation records a verbatim pytest run: `12 failed, 28 passed, 4 deselected` with the 12 case ids listed and matched to the predicted set case-for-case, run against the unrepaired modules before plan 10-02's edits. Currently green: `pytest tests/test_portfolio_envelope_boundary_agreement.py -k degradation -q` → `40 passed`. Additional non-vacuity legs (`test_the_envelope_boundary_agreement_harness_catches_a_relaxed_predicate`, the field-read collector's own three non-vacuity tests, `..._check_4_single_route_detector_fires_on_a_synthetic_second_route`) all pass, each proving its own detector can fire, not merely that it has not yet fired. |
| 4 | **PLAN 10-03 must-have** — a field read by one boundary predicate and not the other fails the test unless it is on an explicit, commented allowlist | ✗ FAILED | See gap entry above. `_in_scope()` covers only functions literally named in `_BOUNDARY_SURFACE_FUNCTIONS`; a new module-level helper called from either boundary predicate is invisible to the collector, and the in-file comment's claim of "visible failure, not a silent narrowing" is false as measured (CR-03, reproduced independently). |

**Score:** 3/4 (roadmap criteria 1 and 3 fully verified; criterion 2 partially verified with a named, measured caveat; one plan-level supporting truth failed)

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/portfolio_coverage_matrix.py` | Matrix half of the strict union (`anchor_status` member types, `stream_recorded_state` cardinality) | ✓ VERIFIED | `RECORDED_STATUS_FIELD_PATH` present; wired into `_envelope_boundary_ok`; degradation cases for these two fields pass both directions. |
| `src/hayes_verify/portfolio_certification_gate.py` | Gate half of the strict union (`identity`, `citations`), ordered after check 2 | ✓ VERIFIED | `_identity_is_the_five_kind_covering` and `isinstance(envelope.get("citations"), list)` checks confirmed present and, per CR-01's fix (commit `b14eab76c9`), placed *after* the `schema_version` drift check — read directly from shipped source at lines ~280-297; comment "Check 2: schema_version drift, before every other field read" is now accurate. |
| `tests/test_portfolio_envelope_boundary_agreement.py` | 8×5 degradation table, agreement harness, AST field-set gate, check-4 unreachability legs, verdict-sweep regression, decision-record citation gate | ✓ VERIFIED (substantively; one supporting claim overstated) | 1,548+ lines; 64 tests collected under `-k envelope_boundary`, all pass. Contains every artifact the five plans declared. |
| `tests/test_portfolio_certification_gate.py` | D10-16 three-site fixture repair (`_identity_covering`, `_citations` builders) | ✓ VERIFIED | Builders present at lines 76-86; `git diff -U0 -- tests/test_portfolio_certification_gate.py \| grep -E "^[+-][[:space:]]*assert"` printed nothing per 10-02/10-05 SUMMARYs (no assertion's expected outcome changed) — not independently re-run here since it requires the pre-repair diff, which is no longer reachable without `git stash`/`reset` (forbidden by CLAUDE.md); accepted on the strength of the SUMMARY's cited command output plus my own read confirming the three named test functions (`test_the_gate_accepts_a_synthetic_fully_clean_stream`, `test_the_non_refusing_arm_is_reachable_at_all`, `test_the_gate_refuses_the_real_portfolio_as_measured`) exist and pass today. |
| `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` | D10-12's decision record, all four divergences + three open questions + the deliberate asymmetry, each with a named enforcing test | ✓ VERIFIED | 224 lines. Contains the CR-02 correction (Section 3) narrowing BOUNDARY-01's claim to shape-degradation only. All 11 distinct test names cited in the document manually cross-checked against `pytest --collect-only -k "<name>"` — all 11 resolve (see Requirements Coverage). |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|----|--------|---------|
| `portfolio_certification_gate._certification_refusal_for_stream` | `_identity_is_the_five_kind_covering` / `isinstance(citations, list)` | direct call, ordered after check 2 | ✓ WIRED | Confirmed by direct read of shipped source; CR-01's ordering fix is in place. |
| `tests/..._envelope_boundary_agreement.py` | `hayes_verify.portfolio_coverage_matrix._envelope_boundary_ok` | direct call inside `_boundary_verdicts` | ✓ WIRED | Both predicates driven from the same envelope in every degradation case; measured passing. |
| `tests/..._envelope_boundary_agreement.py` | `hayes_verify.portfolio_certification_gate._certification_refusal_for_stream` | direct call inside `_boundary_verdicts` | ✓ WIRED | Same as above. |
| `10-BOUNDARY-DECISIONS.md` (citations) | `tests/test_portfolio_*` (named tests) | prose citation, gated by `test_the_envelope_boundary_decision_record_cites_only_tests_that_exist` | ⚠️ PARTIAL | The gate itself resolves only `test_the_envelope_boundary_...`-prefixed names (8 of 11 cited names) and reads only its own file — it cannot see the 3 unprefixed citations (`test_the_gate_accepts_a_synthetic_fully_clean_stream`, `test_the_gate_refuses_the_real_portfolio_as_measured`, `test_the_non_refusing_arm_is_reachable_at_all`) which live in a different file (CR-04, reproduced: regex is `test_the_envelope_boundary_[a-z0-9_]+`, collector reads `Path(__file__)` only). I manually verified all 11 resolve today (see Requirements Coverage) — the record is accurate now, but a future rename of any of the 3 unprefixed names would go undetected by this gate. |
| `tests/..._check_4_arm_is_structurally_unreachable...` | `src/hayes_verify/portfolio_certification_gate.py::BLOCKING_RECORDED_STATUS` | `==` pin + AST single-route count | ⚠️ PARTIAL | Wired and passing, but the AST detector's coverage is narrower than its docstring claims (WR-02, reproduced — see Truth 2 above). |
| `_EnvelopeFieldReadVisitor` | `src/hayes_verify/portfolio_*.py` (boundary surface) | `ast.parse` over declared scope | ⚠️ PARTIAL | Wired for the two named functions plus the one named helper; not wired for any undeclared module-level helper (CR-03, reproduced — see gap). |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| 40-case degradation table passes | `pytest tests/test_portfolio_envelope_boundary_agreement.py -k degradation -q` | `40 passed in 0.65s` | ✓ PASS |
| CR-01 fix holds: drift precedes malformed-identity check | Direct read of `portfolio_certification_gate.py` shipped source (checks reordered below check 2) | Comment matches code order; `test_the_envelope_boundary_gate_reports_drift_before_malformed_identity_or_citations` present and collected | ✓ PASS |
| CR-02 fix holds: divergence-only test asserts the narrowed claim | `test_the_envelope_boundary_predicates_diverge_only_on_the_gates_three_decision_arms` read in full; asserts divergence on `read_state==BLOCKED`, non-durable anchor, and aa4 `"expired"`, and agreement for ruby/cpp3 `"expired"`, plus a non-vacuity leg on a clean envelope | Included in full-suite pass | ✓ PASS |
| CR-03 reproduction: undeclared module-level helper is invisible to field-read gate | Manually traced `_in_scope()` (function-stack membership test) against the described synthetic module | `found: set(), unresolved: []` as claimed by the review — confirmed by code reading, not independently executed (no source edit permitted) | ✓ REPRODUCED (defect confirmed) |
| CR-04 reproduction: citation regex/collector miss unprefixed, cross-file names | Manually grepped `10-BOUNDARY-DECISIONS.md` for `test_[a-z0-9_]+`, cross-checked all 11 distinct names against `pytest --collect-only -k "<name>"` | All 11 resolve today (8 prefixed + 3 unprefixed); the shipped gate only checks the 8 prefixed ones | ✓ REPRODUCED (defect confirmed; no live breakage today) |
| Full suite green, count matches environment baseline | `pytest -q` (background, ~230s) | `1256 passed in 230.41s` | ✓ PASS |
| Lint clean on the four phase-touched files only (T-1-11 honoured) | `ruff check` on the 4 named files | `All checks passed!` | ✓ PASS |
| No schema/pyproject/Wave-2D-path touched | `git diff --quiet -- schemas`, `git diff --quiet -- pyproject.toml`, `git log --name-only` over the phase's commit range | Both exit 0; file list is exactly the 14 files the phase's own SUMMARYs declare (2 src, 2 test, 1 decision record, 1 review, 3 planning docs, 5 SUMMARYs) | ✓ PASS |

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|----------------|--------------|--------|----------|
| BOUNDARY-01 | 10-01, 10-02, 10-03, 10-05 | Matrix and gate agree on well-formed-envelope shape; four divergences closed and stated | ✓ SATISFIED (under CR-02's corrected, narrower meaning) | REQUIREMENTS.md's own text scopes BOUNDARY-01 to "degrading that field (absent, empty, wrong-typed)" — i.e., shape degradation — which is exactly what the corrected claim in 10-BOUNDARY-DECISIONS.md § Section 3 states. The narrowing is a correction of an *internal overclaim* in the test module's docstring (full "every field, every value" agreement), not a reduction of what BOUNDARY-01 itself requires. Under that reading, BOUNDARY-01 holds: 40/40 shape-degradation cases agree, both directions, and are recorded. The supporting AST field-set gate (an addition beyond REQUIREMENTS.md's literal text) has the CR-03 completeness gap noted above — this does not falsify BOUNDARY-01's own text but is a real weakness in one of the mechanisms built to keep it durable. |
| BOUNDARY-02 | 10-04 | Check-4 arm reachable for all 3 streams, or unreachability enforced by a check (not just 2 `==` pins + comment); D9-05 sweep not weakened | ⚠️ PARTIALLY SATISFIED | The literal bar is cleared: a named test does materially more than two `==` pins and a comment (single-route AST counting, guard-mention check, 8 driven cases across ruby/cpp3 × 4 recorded-status values, 3-legged sweep regression, all measured passing). The counting mechanism itself is incomplete (WR-02: misses aliased/indexed/literal-string return forms, cannot detect branch-inverted guards) and its own docstring's "provably... for any input" language overclaims what is enforced — this is the gap to close if BOUNDARY-02 is to be genuinely airtight rather than "meaningfully better than a comment." |
| BOUNDARY-03 | 10-01 | A test drives every field through absence and emptiness, not only wrong values; non-vacuity control proves the sweep fires | ✓ SATISFIED | 40-case table includes `absent`, `empty`, `wrong_typed`, `null`, and `degenerate` (whitespace-only) legs per field. Pre-fix RED recorded verbatim (12 failed matching the predicted set). Multiple non-vacuity controls shipped and passing, each proven able to report a disagreement before being trusted to report an agreement. |

**Orphaned requirements:** none — REQUIREMENTS.md maps exactly BOUNDARY-01/02/03 to Phase 10, and all three appear in at least one plan's `requirements` field.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `tests/test_portfolio_envelope_boundary_agreement.py` | 732-734 | Prose claims a completeness guarantee ("adding a helper... without adding it here is a visible failure") that the cited `==` pin does not provide (CR-03, still open) | 🛑 Blocker (CLAUDE.md § Threat models: "a control asserted in prose that no code enforces must not be written") | Undermines confidence that a future field added via an undeclared module-level helper would be caught by the phase's own D10-06 gate; the phase's core 40-case table is unaffected, but the "future durability" claim this gate exists to provide is currently false as written. |
| `tests/test_portfolio_envelope_boundary_agreement.py` | 1256-1258, 1203-1249 | `_blocked_return_sites` docstring claims the structural leg proves unreachability "for any input" / "provably no second path"; measured false for 3 return-value shapes and for branch-inverted guards (WR-02, still open) | ⚠️ Warning | Same class of overclaim as above, one tier down in severity — the driven 8-case sweep bounds the practical risk (per the review's own assessment), but the prose oversells the structural leg's soundness. |
| `10-BOUNDARY-DECISIONS.md` | Section headers citing `test_the_envelope_boundary_decision_record_cites_only_tests_that_exist` | Section states the gate "regex-extracts every cited name from the decision record" — false; it extracts only the `test_the_envelope_boundary_`-prefixed subset (CR-04, still open) | ⚠️ Warning | No live broken citation today (all 11 manually verified to resolve), but the continuous protection this gate is meant to provide does not cover 3 of 11 citations or any cross-file rename. |
| (multiple, see 10-REVIEW.md) | — | WR-01 (permissive mirror drift), WR-03 (field-read collector silent-drop forms), WR-05 (stale "does not exist yet" narration), WR-06 (decorative directional allowlist), WR-07 (fixture-coverage gate over/under-scoped) | ⚠️ Warning ×5 | None independently re-verified beyond what 10-REVIEW.md already measured; all are still open per the orchestrator's own account. None bears directly on the three numbered ROADMAP criteria; each is a real, named, unfixed defect in a supporting mechanism. |

No `TBD`/`FIXME`/`XXX` markers found in the four phase-touched source/test files (`grep -n -E "TBD|FIXME|XXX"` — zero matches).

### Human Verification Required

None. Every claim in this report was checkable by fixture test, direct code read, or a git command — consistent with CLAUDE.md § Scope's requirement for this milestone.

### Gaps Summary

The three ROADMAP-numbered success criteria are backed by real, independently-reproduced evidence:
the 40-case degradation table passes and is not vacuous (pre-fix RED recorded verbatim, 12/12
matching the predicted case set); the two confirmed-and-fixed code-review criticals (CR-01, the
check-ordering regression that silently changed the gate's reported reason code; CR-02, the false
"agree on every field, every value" headline claim) are genuinely fixed in the shipped source, not
merely narrated as fixed — I read the reordered checks and the corrected, pinned divergence test
directly. The full suite is green at 1256/0, matching the environment's stated baseline, and the
phase's declared file surface (14 files) contains no schema, no `pyproject.toml`, and no Wave 2D
path.

Two of the four original CRITICAL findings — CR-03 and CR-04 — were deliberately left open by the
orchestrator, and I independently reproduced both rather than accepting the review's account on
faith:

- **CR-03** is real and, on my own reading, the more serious of the two: the AST field-set gate's
  in-file comment asserts a completeness guarantee ("a visible failure, not a silent narrowing")
  that the code does not provide, for exactly the shape of change (a new module-level helper) the
  gate exists to catch. This is a direct, still-shipped instance of the exact anti-pattern
  CLAUDE.md § Threat models opens by naming ("an AST gate asserts Y" where the AST inspection does
  not do what is claimed) — the project's own highest-priority written rule. I have classified this
  as a FAILED plan-level truth and a 🛑 Blocker anti-pattern, not merely a warning, because the
  claim is asserted in shipped test-file prose today and is measurably false today, not merely
  weaker than ideal.
- **CR-04** is real but lower-risk: the decision-record citation gate covers 8 of the 11 test names
  the decision record actually cites, missing the 3 unprefixed, cross-file names. I manually
  resolved all 11 against the live tree myself — today's record is accurate — so this is a
  continuous-protection gap, not a currently-false written record. I have classified it as a
  Warning rather than a gap requiring closure before this phase can be considered done, but it
  should not be left open indefinitely given it protects the same artifact ROADMAP criterion 1's
  "written down" clause depends on.

**Recommendation.** The core boundary-agreement claim this phase exists to establish (BOUNDARY-01's
shape-degradation parity, BOUNDARY-03's non-vacuous sweep) is genuinely proven. BOUNDARY-02's
literal bar is cleared but its enforcing mechanism is less sound than its own docstring claims.
Before treating Phase 10 as fully closed, either (a) fix CR-03's comment to state the true, narrower
guarantee or implement the call-closure check CR-03 sketches, or (b) record an explicit `accept`
disposition for the residual risk with a stated reason, per CLAUDE.md's own rule that a `mitigate`
row with no named enforcing check — or, here, a named check that does not do what its prose claims —
"must not be written." CR-04 and WR-02 should be tracked for the same reason but do not by
themselves block phase closure, since both have bounded, currently-zero live impact.

---

_Verified: 2026-09-04_
_Verifier: Claude (gsd-verifier)_
