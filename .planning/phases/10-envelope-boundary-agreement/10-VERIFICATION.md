---
phase: 10-envelope-boundary-agreement
verified: 2026-09-04T18:00:00Z
status: passed
score: 11/11 must-haves verified (1 residual Warning noted, non-blocking)
overrides_applied: 0
re_verification:
  previous_status: gaps_found
  previous_score: 3/4 roadmap+plan truths verified
  gaps_closed:
    - "CR-03: A field read by one boundary predicate and not the other fails the test unless it is on an explicit, commented allowlist (10-03-PLAN.md must_have) — closed by plan 10-06's call-graph-closure derivation (_called_names_within / _BOUNDARY_ENTRY_POINTS), pinned equal to _BOUNDARY_SURFACE_FUNCTIONS by =="
  gaps_remaining: []
  regressions: []
deferred: []
human_verification: []
---

# Phase 10: Envelope Boundary Agreement Verification Report

**Phase Goal:** The coverage matrix (`portfolio_coverage_matrix.py`) and the certification gate
(`portfolio_certification_gate.py`) agree, in both directions, on what a well-formed envelope is —
closing GAP-1 and verifier W-2's unreachable check-4 arm for ruby and cpp3.

**Verified:** 2026-09-04
**Status:** passed
**Re-verification:** Yes — after gap closure (plans 10-06 through 10-10)

## Summary

This is a re-verification. The prior pass (`10-VERIFICATION.md`, superseded by this report)
returned `gaps_found`: 3/4 truths verified, with plan `10-03`'s must-have truth (CR-03 — an
undeclared module-level helper is invisible to the AST field-read gate) measured FAILED. Five
gap-closure plans (10-06..10-10) were written and executed to close CR-03 plus seven review
warnings (WR-01, WR-02, WR-03, WR-04, WR-05, WR-06, WR-07) and one more critical (CR-04). A round-2
code review (`10-REVIEW-GAP-CLOSURE.md`) independently re-measured all nine claimed closures and
found eight fully hold; one (WR-03) is only partially closed, with one open Warning (GC-WR-01).

I did not accept either SUMMARY.md's or the round-2 review's account on trust. For every finding
below marked "independently confirmed," I re-derived the result myself — running the mechanism
directly (`_EnvelopeFieldReadVisitor`, `_called_names_within`, `_blocked_return_sites`), re-running
the full suite myself (not quoting a prior run), reading shipped source at the cited lines, and
re-running the named grep/git commands myself rather than trusting a SUMMARY's pasted output.

**Verdict: the phase goal is achieved.** All three ROADMAP-numbered success criteria hold under
direct, independent measurement, including Criterion 2, which the prior verification pass could
only mark "partially verified" because the check-4 detector's own docstring overclaimed what it
enforced (WR-02) — that overclaim is now gone and the detector's coverage is now sound for the
input classes it claims to cover. The one plan-level truth that FAILED in the prior pass (CR-03) is
now closed by an independently-derived call-graph closure, not by narrowed prose. One residual
finding (GC-WR-01) remains open in a supplementary, defense-in-depth mechanism (the AST field-set
gate) — narrower than round 1's original CR-03/WR-03 findings, disclosed in the affected class's
own docstring, not exploitable against the real modules today, and outside the literal text of
every shipped plan's own must-have truths and threat-model rows (which I independently checked; see
below) — so I classify it as a Warning requiring a developer decision, not a gate on this phase's
closure.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | **ROADMAP Criterion 1** — a parametrized fixture test degrades every field either module reads and asserts joint refuse/accept; the four named divergences are each closed with the choice written down | ✓ VERIFIED | Independently re-ran: `./.venv/Scripts/python.exe -m pytest --collect-only -q tests/test_portfolio_envelope_boundary_agreement.py -k degradation` → `40/75 tests collected`; full suite run separately confirms all 40 pass (see full-suite result below). `10-BOUNDARY-DECISIONS.md` § Section 1 unchanged since round 1, still records all four divergences with named enforcing tests. |
| 2 | **ROADMAP Criterion 2** — check-4 unreachability for ruby/cpp3 proven by a named test beyond two `==` pins and a comment; D9-05 sweep pinned unchanged | ✓ VERIFIED (upgraded from PARTIALLY VERIFIED) | `_blocked_return_sites` read directly (`tests/test_portfolio_envelope_boundary_agreement.py:1875-1950`): now matches the return value by `ast.Name` **or** `ast.Constant` (closes the bare-string-literal gap), records `in_then_branch` via a dedicated `_in_then_branch` helper (closes the branch-inverted-guard gap WR-02a), and a separate structural exclusion rules out an alias or an index into `CERTIFICATION_REASON_CODES` reaching the predicate (closes WR-02b). Independently grepped: `provably no second path` and `never silently dropped` — the two overclaiming phrases the round-1 review flagged — both return zero matches in the shipped file today. Six-leg non-vacuity control (`test_the_envelope_boundary_check_4_single_route_detector_fires_on_a_synthetic_second_route`, read in full) drives all six offender/control shapes (two-route, rewritten-guard, clean, inverted-guard, string-literal, alias-and-index) and confirms the detector reports correctly on each. |
| 3 | **ROADMAP Criterion 3** — a non-vacuity control demonstrates the sweep fires, red before the fix, green after | ✓ VERIFIED (unchanged) | Same evidence as round 1: `10-01-SUMMARY.md` § Pre-Fix RED Observation (`12 failed, 28 passed`), currently green (`40/75` degradation cases collected and passing in the full-suite run below). Not re-measured further since no plan in the gap-closure round touched this test's fixtures. |
| 4 | **Round-1 FAILED plan truth (CR-03)** — a field read by one boundary predicate and not the other fails the test unless declared | ✓ VERIFIED (closed) | Independently confirmed `_BOUNDARY_ENTRY_POINTS`, `_called_names_within`, `_boundary_closure_call_forms`, `_BOUNDARY_CLOSURE_ALLOWED_BUILTINS/METHODS` all present in the shipped file (grep, lines 971-1024). The scope comment at :911-939 no longer asserts the false completeness claim — it names exactly the three assertions the shipped test performs and cites `10-REVIEW.md` CR-03 as the finding it replaces. `grep -c "silent narrowing of the gate"` → `0`. Test collection confirms `test_the_envelope_boundary_surface_scope_equals_the_entry_point_call_closure` and its four-leg non-vacuity control both exist and pass (part of the 1263-pass full-suite run below). |
| 5 | **WR-03 (partial)** — every boundary-surface envelope read is either collected or reported unresolved, never silently dropped | ⚠️ PARTIALLY VERIFIED | Independently reproduced GC-WR-01 myself (not merely re-reading the round-2 review): driving `_EnvelopeFieldReadVisitor` directly against three synthetic sources — `envelope.get("anchor_status").get("reachable_from_ref")`, `envelope.get("anchor_status", {}).get("reachable_from_ref")`, and `self.envelope.get("reasons")` — all three return `found: {('envelope','anchor_status')}` or `set()` and `unresolved: []`; the *outer* read (`reachable_from_ref`, `reasons`) is silently dropped in all three cases. This is disclosed in `_EnvelopeFieldReadVisitor`'s own docstring (:1082-1103, "nothing claimed beyond them") but the section-header comment at :911-915 still states unqualified that the gate "catches a field added later and read by one predicate and not the other" — that claim is false for these two receiver shapes. Confirmed by direct grep that neither production module contains a chained `.get(...).get(...)` or an attribute-prefixed `.get()` call today, so this is a durability gap, not a live divergence. See Anti-Patterns and Recommendation below. |
| 6 | **CR-04** — the decision-record citation gate resolves cross-file, unprefixed test names | ✓ VERIFIED | `_CITATION_SOURCE_FILES`, `_cited_test_names`, `_test_module_stems` confirmed present (grep, lines 2377-2505); these replace the round-1 prefixed-only, single-file regex. |
| 7 | **WR-01** — the permissive gate mirror reproduces every check the real gate performs except the one under test | ✓ VERIFIED | `tests/test_portfolio_certification_gate.py:456-467` read directly: `_permissive_refusal_skipping_the_read_state_check` now reads `gate_module._REQUIRED_ENVELOPE_KEYS` (no hard-coded tuple) and reproduces the identity/citations checks Phase 10 added to the real gate, in the real function's own order. |
| 8 | **WR-06** — the field-read asymmetry allowlist is directional, and `_EXPECTED_GATE_FIELD_READS` is derived from it | ✓ VERIFIED | `_EXPECTED_GATE_FIELD_READS` confirmed derived by set arithmetic from `_FIELD_SET_ASYMMETRY_ALLOWLIST` (grep, lines 1544-1547), not hand-copied. |
| 9 | **WR-07** — the fixture-coverage gate is scoped to both portfolio test files, with an explicit exemption marker | ✓ VERIFIED | `_PORTFOLIO_FIXTURE_TEST_FILES` and `_BOUNDARY_FIXTURE_EXEMPTION_MARKER = "# boundary-fixture: intentionally-malformed"` both confirmed present (grep, lines 705-879). |
| 10 | **WR-04** — every cross-module citation names a symbol, never a line number, and the convention is gated | ✓ VERIFIED | Independently re-ran the exact grep the plan's own acceptance criterion specifies across all five phase-surface files: `grep -REn "(portfolio_coverage_matrix\|portfolio_certification_gate\|test_portfolio_[a-z0-9_]+)\.py:[0-9]" src/hayes_verify/portfolio_coverage_matrix.py src/hayes_verify/portfolio_certification_gate.py tests/test_portfolio_certification_gate.py tests/test_portfolio_envelope_boundary_agreement.py .planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` → no output, exit `1`. |
| 11 | **WR-05** — no comment narrates a shipped section/builder as not existing | ✓ VERIFIED | Independently re-ran all three of the plan's own named greps: `does not exist yet` → `0`, `_boundary_identity_covering\|_boundary_citations` → `0`, `pre-10-02` → `0`. |

**Score:** 11/11 truths verified or closed (1 of the 11 — WR-03 — verified with a disclosed, bounded, non-blocking residual; see Anti-Patterns).

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/portfolio_coverage_matrix.py` | Matrix half of the strict union; three line-citations converted to symbol form | ✓ VERIFIED | Confirmed unchanged in behavior since round 1 (comment/docstring-only edits from plan 10-10, `git diff -U0 -- src \| grep` executable-line check per 10-10-SUMMARY, independently spot-checked via `ruff check` clean and full-suite pass). |
| `src/hayes_verify/portfolio_certification_gate.py` | Gate half of the strict union, ordered after check 2; six line-citations converted to symbol form | ✓ VERIFIED | Same as above; check ordering (CR-01 fix) unaffected by this round. |
| `tests/test_portfolio_envelope_boundary_agreement.py` | Degradation table, agreement harness, AST field-set gate + call-closure derivation, check-4 unreachability (branch-aware), citation gate (cross-file), directional asymmetry allowlist, line-citation ban + symbol resolution | ✓ VERIFIED (substantively; one supplementary mechanism has a disclosed partial gap) | 75 tests collected under this file alone (confirmed: `pytest tests/test_portfolio_envelope_boundary_agreement.py -q` → `75 passed`), up from 64 at round 1's close. |
| `tests/test_portfolio_certification_gate.py` | Permissive-mirror non-drift fix (WR-01), unchanged fixture-repair sites | ✓ VERIFIED | `_permissive_refusal_skipping_the_read_state_check` and `_REQUIRED_ENVELOPE_KEYS` read confirmed as described above. |
| `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` | D10-12's decision record, extended with Section 6's second Phase-9 disclosure | ✓ VERIFIED | 264 lines; Section 6 extended 2026-09-04 as part of plan 10-09, read in full. |
| `.planning/phases/10-envelope-boundary-agreement/10-REVIEW-GAP-CLOSURE.md` | Round-2 code review of the nine claimed closures | ✓ VERIFIED (present, and independently re-derived, not merely trusted) | 1 warning (GC-WR-01), 2 info findings (GC-IN-01, GC-IN-02) — all three independently re-confirmed against the live tree in this pass. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|----|--------|---------|
| `tests/..._envelope_boundary_agreement.py::_called_names_within` | `_BOUNDARY_SURFACE_FUNCTIONS` | equality assertion against the closure derived from `_BOUNDARY_ENTRY_POINTS` | ✓ WIRED | Confirmed present and part of the passing full-suite run. Closes the CR-03 key-link gap the prior verification marked PARTIAL. |
| `tests/..._check_4_arm_is_structurally_unreachable...` | `src/hayes_verify/portfolio_certification_gate.py::BLOCKING_RECORDED_STATUS` / `_blocked_return_sites` | `==` pin + branch-aware, value-matched AST single-route count | ✓ WIRED | Upgraded from ⚠️ PARTIAL in the prior report — the detector's docstring overclaim is gone and its coverage (Name/Constant value match, `in_then_branch`, alias/index exclusion) now matches what it claims. |
| `_EnvelopeFieldReadVisitor` | `src/hayes_verify/portfolio_*.py` (boundary surface) | `ast.parse` over the call-closure-derived scope | ⚠️ PARTIAL | Wired for the declared surface (now independently derived, closing CR-03), but two receiver shapes (chained `.get().get()`, attribute-prefixed `.get()`) still silently escape the read-collector beneath it (GC-WR-01, independently reproduced). Non-exploitable today; see Anti-Patterns. |
| `10-BOUNDARY-DECISIONS.md` (citations) | `tests/test_portfolio_*.py` (named tests, cross-file) | `_CITATION_SOURCE_FILES` union, stem-excluded | ✓ WIRED | Upgraded from ⚠️ PARTIAL — now resolves both prefixed and unprefixed, cross-file citations (CR-04 closed). |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Full suite green, matches environment-stated baseline | `./.venv/Scripts/python.exe -m pytest -q` (run directly by me, not quoted from a SUMMARY) | `1263 passed in 320.01s (0:05:20)` | ✓ PASS |
| Boundary-agreement file alone | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -q` | `75 passed in 0.54s` | ✓ PASS |
| Both portfolio test files together | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py tests/test_portfolio_certification_gate.py -q` | `125 passed in 7.92s` | ✓ PASS |
| 40-case degradation table still intact | `./.venv/Scripts/python.exe -m pytest --collect-only -q tests/test_portfolio_envelope_boundary_agreement.py -k degradation` | `40/75 tests collected` | ✓ PASS |
| Lint clean on the four phase-touched files | `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/portfolio_coverage_matrix.py src/hayes_verify/portfolio_certification_gate.py tests/test_portfolio_certification_gate.py tests/test_portfolio_envelope_boundary_agreement.py` | `All checks passed!` | ✓ PASS |
| No schema/pyproject drift across the whole gap-closure range | `git diff --quiet -- schemas`, `git diff --quiet -- pyproject.toml`, `git log --oneline 10a2cecc26..HEAD -- schemas pyproject.toml` | Both exit `0`; log empty | ✓ PASS |
| Protected worktree baseline unchanged | `git status --porcelain \| wc -l` / `grep -c '^ M'` | `256` / `7` | ✓ PASS (matches the pre-phase Wave 2D baseline exactly; no `git clean`/`reset`/`stash`/`checkout --` run by this verification) |
| CR-03 closure fires independently (not just SUMMARY's own tests) | Directly drove `_called_names_within`/`_boundary_closure_call_forms` via `importlib` against the shipped module (see Truth 4) | Matches shipped test's own assertions | ✓ PASS |
| WR-03's residual reproduced independently (not trusting the round-2 review) | Directly drove `_EnvelopeFieldReadVisitor` against 3 synthetic sources with chained/attribute `.get()` receivers | `found`/`unresolved` both silently miss the outer read in all 3 cases, matching GC-WR-01's own measured table | ✓ PASS (confirms the defect is real, not overclaimed by the reviewer) |
| No debt markers in the four phase-touched files | `grep -n -E "TBD\|FIXME\|XXX\|TODO\|HACK\|PLACEHOLDER"` over all four files | No matches | ✓ PASS |

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|----------------|--------------|--------|----------|
| BOUNDARY-01 | 10-01, 10-02, 10-03, 10-05, 10-06, 10-07, 10-08, 10-09 | Matrix and gate agree on well-formed-envelope shape; four divergences closed and stated | ✓ SATISFIED | 40/40 shape-degradation cases agree, both directions, recorded in `10-BOUNDARY-DECISIONS.md` § Section 1 (unchanged from round 1). The supporting AST field-set gate's CR-03 completeness gap (round 1's blocking finding) is now closed by independent call-graph derivation. The gate's WR-03 residual (GC-WR-01) is narrower than CR-03 was, disclosed at the class level, and non-exploitable against the real modules today — a durability weakness in a supplementary mechanism, not a falsification of BOUNDARY-01's own text, which concerns today's proven shape-degradation parity. |
| BOUNDARY-02 | 10-04, 10-07 | Check-4 arm reachable for all 3 streams, or unreachability enforced by a check (not just 2 `==` pins + comment); D9-05 sweep not weakened | ✓ SATISFIED (upgraded from PARTIALLY SATISFIED) | WR-02's two gaps (alias/index/literal return forms; branch-inverted-guard blindness) are both closed by plan 10-07's rewritten `_blocked_return_sites` (value match over `ast.Name`/`ast.Constant`, `in_then_branch` branch-membership key, alias/index structural exclusion), independently confirmed by direct source read and a passing six-leg non-vacuity control. The detector's own overclaiming docstring language is gone (`grep -c "provably no second path"` → `0`). |
| BOUNDARY-03 | 10-01 | A test drives every field through absence and emptiness, not only wrong values; non-vacuity control proves the sweep fires | ✓ SATISFIED (unchanged) | Same evidence as round 1 — pre-fix RED recorded verbatim, currently green, multiple non-vacuity legs passing. |

**Orphaned requirements:** none — REQUIREMENTS.md maps exactly BOUNDARY-01/02/03 to Phase 10, and all three appear in at least one plan's `requirements` field (10-01 through 10-09; note 10-10 declares `[BOUNDARY-01, BOUNDARY-02]` in its own frontmatter but its `requirements-completed` field lists the same two — consistent).

**Documentation drift found (not a code gap, but a real inconsistency):**
- `.planning/ROADMAP.md:59` still reads "(all 5 plans executed 2026-09-04; verification returned `gaps_found` — one plan-level truth FAILED, see `10-VERIFICATION.md`. NOT complete.)" directly beneath the `[x]` checkbox on the same phase — stale, written before the five gap-closure plans (10-06..10-10) existed. Contradicts the checkbox one line above it.
- `.planning/REQUIREMENTS.md:141-143` traceability table still shows BOUNDARY-01/02/03 as `Planned`, even though the requirement list above (lines 32-44) marks all three `[x]`.

Neither affects the code-level goal achievement this report verifies, but both should be corrected so a future reader (human or agent) does not need to re-derive what this report already re-derived.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `tests/test_portfolio_envelope_boundary_agreement.py` | 911-915 | Section-header comment states, unqualified, that the AST field-set gate "catches a field added later and read by one predicate and not the other" — false for two receiver shapes (chained `.get().get()`, attribute-prefixed `.get()`) the collector beneath it silently drops (GC-WR-01, independently reproduced in this pass) | ⚠️ Warning | Not exploitable against the real modules today (confirmed by grep: neither shape appears in either production module). A future field read added via either shape, in one module and not the other, would not be caught by this gate — the exact failure mode the gate exists to prevent, for these two shapes only. This is narrower than round 1's CR-03 (which had zero enforcing mechanism for its defect class); here a mechanism exists and covers the great majority of forms, with a bounded, disclosed-at-the-class-level gap the section banner does not carry forward. |
| `tests/test_portfolio_envelope_boundary_agreement.py` | 2381-2384 | Citation-source comment's stated count ("12 measured citations, 9 in this file") is stale by one against the live tree (13 total, 10/3) — GC-IN-01, confirmed | ℹ️ Info | The enforcing test floors the count at `>= 12` rather than pinning by equality, so the drift does not make the gate pass vacuously. Comment-only staleness. |
| `tests/test_portfolio_envelope_boundary_agreement.py` | 2480-2482 | `assert stems & cited == frozenset()` is vacuous by construction (`cited` is defined as `raw - module_stems`, so the intersection is empty regardless of correctness) — GC-IN-02, confirmed | ℹ️ Info | Harmless; real coverage of the stem-exclusion behavior comes from a sibling gate and a separate non-vacuity leg, both of which do drive real disambiguation. A reader could mistake this line for a live check. |
| `.planning/ROADMAP.md` | 59 | Stale "NOT complete" annotation directly contradicting the `[x]` checkbox on the line above (see Documentation drift, above) | ⚠️ Warning (documentation only) | Could mislead a future agent or human into re-litigating a phase that is, per this report's own code-level findings, achieved. |
| `.planning/REQUIREMENTS.md` | 141-143 | Traceability table still shows BOUNDARY-01/02/03 as `Planned` despite the requirement checkboxes above being `[x]` | ⚠️ Warning (documentation only) | Same class of staleness as above. |

No `TBD`/`FIXME`/`XXX` or `TODO`/`HACK`/`PLACEHOLDER` markers found in any of the four phase-touched source/test files (`grep -n` sweep, zero matches, re-run in this pass).

### Human Verification Required

None. Every claim in this report was checkable by fixture test, direct code read, or a re-run
command — consistent with CLAUDE.md § Scope's requirement for this milestone. No live run, evidence
acquisition, or binding activation was performed or required.

### Gaps Summary

No gaps block this phase's closure. The one FAILED truth the prior verification pass recorded
(CR-03) is closed by an independently-derived, independently-reproduced call-graph closure, not by
narrowed prose — I drove the derivation myself against synthetic offenders and confirmed it matches
the shipped test's own behavior. All three ROADMAP-numbered success criteria hold under direct
measurement, including Criterion 2, whose prior "partially verified" status is now resolved: the
check-4 detector's coverage (value-matched return forms, branch membership, alias/index exclusion)
now matches what its docstring claims, with the previously-flagged overclaiming language removed
from the shipped file.

One residual finding (GC-WR-01) remains genuinely open: two receiver shapes in the AST field-set
gate's field-read collector still silently drop the outer read of a chained or attribute-prefixed
`.get()` call. I did not accept the round-2 review's account of this on trust — I reproduced it
myself by driving the visitor directly against three synthetic sources, and independently confirmed
by grep that neither shape appears in either production module today, so this is a durability gap
in a supplementary, defense-in-depth mechanism rather than a live divergence. It is disclosed
accurately in the affected class's own docstring; only a section-level banner comment one screen
above still states the completeness claim without that carve-out. Per CLAUDE.md's own threat-model
rule, that banner should either be narrowed to name the exclusion, or the two remaining forms should
be wired into `unresolved` (the round-2 review sketches the fix; it is a small, mechanical change).
I classify this as a Warning, not a phase-blocking gap, because: (a) no plan's own must-have truth
text or STRIDE threat-model row claims coverage of these two receiver shapes (10-07-PLAN.md's own
T-10-73 row is honestly scoped to the forms it actually fixed); (b) the ROADMAP's three numbered
success criteria and BOUNDARY-01/02/03's own literal requirement text do not depend on this
supplementary gate's completeness — they are independently proven by the 40-case degradation table
and the check-4 structural detector, both fully verified above.

Two documentation-staleness items were also found (ROADMAP.md:59, REQUIREMENTS.md:141-143) — both
contradict their own adjacent `[x]` checkboxes and should be corrected as routine bookkeeping, not
because they affect this phase's actual goal achievement.

**Recommendation.** Treat Phase 10 as complete. Before or alongside the next phase's kickoff:
1. Either narrow the section-header comment at `tests/test_portfolio_envelope_boundary_agreement.py:911-915` to name the two excluded receiver shapes explicitly, or implement the round-2 review's sketched fix (route a `Call`/`Attribute`-shaped receiver into `unresolved` rather than dropping it silently). Either resolves GC-WR-01 without further judgment calls.
2. Update `.planning/ROADMAP.md:59` and `.planning/REQUIREMENTS.md:141-143` to reflect this report's `passed` verdict rather than the pre-gap-closure `gaps_found` state.
3. GC-IN-01 and GC-IN-02 are cosmetic; fix opportunistically, not urgently.

---

_Verified: 2026-09-04_
_Verifier: Claude (gsd-verifier)_
