---
phase: 08-identity-preservation-non-substitution
plan: 06
subsystem: testing
tags: [ident-03, authority-predicate, pure-module, non-vacuity, fixture-only-arms, milestone-hard-boundary]

# Dependency graph
requires:
  - phase: 08-05
    provides: >-
      `_derive_pure_stream_module_surface()`, which derives plan 08-05's AST no-arithmetic gate's
      subject set from the tree rather than an enumerated list, so this plan's new pure module is
      covered automatically with no edit to that gate required
provides:
  - >-
    `src/hayes_verify/stream_identity_authority.py`: `Claim`, `Verdict`, `derive_authority_stream`,
    `evaluate_claim` -- the milestone's hard boundary ("a CPP3 or RB-6G18 result is not AA4
    authority") given a callable, typed form. Import closure exactly `{__future__, typing}`.
  - >-
    A live, observed refusal: a claim citing RB6G18's own `negative_invariants.
    aa4_state_remains_frozen` assertion as AA4 authority, driven against the real Ruby envelope
    built through the real provider against the real object store, fails with
    `CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION`
  - >-
    The written, monitored account of which of the predicate's three arms real data can drive:
    Ruby is live; CPP3 and AA4 are fixture-only, each proven capable of firing via a permissive
    non-vacuity control, with the absence of a live CPP3/AA4 input itself asserted by a test that
    turns red the day either stream starts declaring one
provides_requirements: [IDENT-03]
affects:
  - 08-07 (REF-02's observation leg and REF-03's mutation proof, the phase's final plan)
  - 09 (Phase 9's certification gate consumes `evaluate_claim` rather than reimplementing IDENT-03)

tech-stack:
  added: []
  patterns:
    - >-
      A pure predicate module needs no injected seam at all when its inputs are plain data (a
      `Claim` and an envelope dict) -- no `Protocol`, no zero-argument seam contract, unlike the
      three stream adapters this module sits beside. Its purity claim rests on the import closure
      alone, not on a seam-contract-plus-closure pair.
    - >-
      A refusal predicate's fixture-only arms are proven non-vacuous with a test-local permissive
      variant of the predicate that skips exactly the comparison under test, run through the same
      inputs and required to uphold them -- the same discipline plan 08-05's AST gate and 07-10's
      anti-fabrication gate already established for absence-asserting gates in general, applied
      here to a refusal-asserting one.
    - >-
      Where a specific refusal case (the substitution check) is a strict subset of a general one
      (the divergence check) -- deliberately ordered first for a more legible verdict, per the
      plan's own note -- a permissive non-vacuity variant must skip both together. Skipping only
      the general check leaves the specific one still firing, so the live substitution input would
      never reach "upheld" under the variant and the control would be structurally unable to pass.

key-files:
  created:
    - src/hayes_verify/stream_identity_authority.py
    - tests/test_stream_identity_authority.py
  modified:
    - tests/test_stream_adapters_purity.py

decisions:
  - >-
    The Task 2 permissive non-vacuity variant skips both check 3 (the named substitution case) and
    check 4 (the generic declared-versus-derived divergence), not check 4 alone. The plan's own
    text names check 3 as strictly ordered before check 4 "even though check 4 would also refuse
    the same input" -- i.e. check 3 is a specific instance of the same underlying comparison, so
    "skips the declared-versus-derived comparison entirely" is read as skipping both. Verified
    necessary: Task 3's canonical-refusal claim is refused via check 3, not check 4, so a variant
    that only omitted check 4 would still refuse it and the non-vacuity control required by Task 3
    would be structurally unable to pass.
  - >-
    The three-signal-disagreement test (`test_an_envelope_whose_three_signals_disagree_has_no_
    derivable_authority`) is written as a `pytest.mark.parametrize` over the plan's three named
    fixture cases rather than three assertion blocks inside one function body, so each case counts
    individually toward Task 3's own "collects at least 12 tests" floor over the same file
    (measured: 13 collected against that floor, comfortably clear).
  - >-
    Tasks 2 and 3's test additions were authored together in one pass (they share the `_real_seam`/
    `_real_ruby_envelope`/`_evaluate_claim_permissive` helpers) but committed as two separate
    atomic commits matching the plan's task boundaries: Task 3's three canonical-refusal tests and
    the one import they need were removed before Task 2's commit, then re-added for Task 3's own
    commit, so each commit's diff matches its own task's action text and each task's own
    acceptance-criteria commands were run against the file state that commit actually produced.
requirements-completed: [IDENT-03]

metrics:
  duration: ~90min
  completed: 2026-09-02
---

# Phase 8 Plan 06: IDENT-03's pure authority predicate and the live RB6G18 refusal Summary

The milestone's hard boundary -- *a CPP3 or RB-6G18 result is not AA4 authority* -- is now a
callable predicate: `stream_identity_authority.evaluate_claim` takes a typed `Claim` and returns a
typed `Verdict`, refusing a real claim built from RB6G18's own `aa4_state_remains_frozen` assertion
when it is declared as AA4 authority, live against the real Ruby envelope, while upholding the
identical assertion when declared as Ruby's own. The two arms real data cannot drive today (CPP3,
AA4) are fixture-only by a written, developer-ratified ruling, each proven capable of firing via a
permissive non-vacuity control, and their absence of live input is itself a monitored, red-on-drift
assertion rather than a prose claim.

## What Was Built

**Task 1** added `src/hayes_verify/stream_identity_authority.py`, a pure sibling of the three
stream adapters with an import closure of exactly `{__future__, typing}` (no injected seam at all,
per D8-13 -- its two public functions take plain arguments). It declares `Claim` (D8-10's typed
triple: assertion key/value, declared authority stream, sourced envelope) and `Verdict` (upheld,
reason, derived authority stream, detail). `derive_authority_stream` derives an authority stream
from three independent signals in an envelope (`stream_id`, the stream whose `MODULE_NAME_BY_STREAM`
entry matches `module`, and the set of streams implied by every reason code's D7-07 prefix),
returning `None` on any disagreement -- the fail-closed direction. `evaluate_claim` applies D8-11's
checks in order: unknown declared stream, undecidable envelope authority, the named substitution
case (a claim resting on another stream's own cross-stream assertion), then the generic
declared-versus-derived divergence, deliberately ordered so the substitution case is named
specifically rather than folded into the generic one. The module classifies, never raises, citing
`stream_portfolio_reader.PortfolioStreamSetError`'s own docstring for which side of D-05's rule this
sits on rather than restating it. `STREAM_IDS`, `MODULE_NAME_BY_STREAM`, and `REASON_PREFIX_BY_STREAM`
are duplicated literal tables (the module cannot import the adapters without breaking its own
closure), matching the `PINNED_COMMIT`/`ARTIFACT_PATHS` duplicate-then-cross-check discipline. The
four refusal-reason constants are plain strings, none `PORT_`-prefixed.

**Task 2** added `test_stream_identity_authority_import_closure_is_allowlisted` to
`tests/test_stream_adapters_purity.py` (the new module joining the shipped purity gate's subject
list, `assert_pure` imported verbatim) and created `tests/test_stream_identity_authority.py` with
its module docstring restating the `<planner_ruling>`'s three conditions in full, plus:
`test_the_stream_tables_match_the_adapters` (equality cross-check of all three duplicated tables
against the adapters' own constants, including per-stream reason-code prefix disjointness);
`test_an_envelope_whose_three_signals_disagree_has_no_derivable_authority` (parametrized over three
fixture cases -- a mismatched module, a foreign-namespace reason code, an unrecognised `stream_id`
-- each asserting both `derive_authority_stream` returns `None` and `evaluate_claim` refuses with
`CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE`); `test_a_claim_naming_an_unknown_authority_stream_is_refused`;
the two fixture-only arms (`test_a_cpp3_sourced_claim_declaring_aa4_authority_is_refused`,
`test_an_aa4_sourced_claim_declaring_cpp3_authority_is_refused`); `test_the_fixture_only_arms_are_
capable_of_firing` (both fixture-only inputs upheld by the permissive variant);
`test_neither_cpp3_nor_aa4_declares_a_cross_stream_assertion_today` (the real CPP3 and AA4 envelopes,
built through the real provider, asserted to carry an empty `cross_stream_assertions` list); and
`test_a_claim_correctly_naming_its_own_sourcing_stream_is_upheld` (the positive control, against the
real Ruby envelope).

**Task 3** added the live D8-12 refusal to the same file:
`test_a_claim_resting_on_rb6g18s_aa4_assertion_as_aa4_authority_is_refused` builds the real Ruby
envelope, asserts its one `cross_stream_assertions` entry equals the exact pinned dict (catching a
source-record drift here rather than silently changing what the test drives), constructs a `Claim`
from it declaring `aa4` authority, and asserts the refusal's reason, derived stream, and detail;
`test_the_same_assertion_claimed_as_ruby_authority_is_upheld` is the paired positive control; and
`test_the_canonical_refusal_is_not_produced_by_a_permissive_predicate` runs the identical live claim
through the Task 2 permissive variant and asserts it is upheld there.

## The Honest Account: Which Verdict Arms Real Data Can Drive

Per this repository's CLAUDE.md rule that a written record must say plainly which arms are
live-exercisable and which are not:

- **Ruby is live.** `test_a_claim_resting_on_rb6g18s_aa4_assertion_as_aa4_authority_is_refused` and
  its paired positive control both build the real Ruby envelope through the real provider against
  the real object store (`_real_ruby_envelope()`) and drive the predicate against RB6G18's own,
  real `cross_stream_assertions[0]`. No fixture stands in for this arm.
- **CPP3 and AA4 are fixture-only.** Measured this session: CPP3's real record declares zero
  cross-stream assertions and AA4's declares zero. `test_a_cpp3_sourced_claim_declaring_aa4_
  authority_is_refused` and `test_an_aa4_sourced_claim_declaring_cpp3_authority_is_refused` each
  build a minimal hand-built envelope fixture rather than a real one, because no real CPP3 or AA4
  envelope carries a cross-stream assertion for either arm to fire against.
- **Both fixture-only arms are proven capable of firing**, not merely trusted:
  `test_the_fixture_only_arms_are_capable_of_firing` runs the identical two fixture inputs through
  `_evaluate_claim_permissive` (a test-local variant that performs only the known-stream and
  derivable-authority checks) and asserts both are upheld there -- the refusals under test come
  from the comparison being tested, not from something incidental to the fixtures.
- **The absence of live input is itself asserted.** `test_neither_cpp3_nor_aa4_declares_a_
  cross_stream_assertion_today` builds the real CPP3 and AA4 envelopes and asserts their
  `cross_stream_assertions` lists are empty. If either stream ever starts declaring one, this test
  turns red and the correct response is a new live arm, never relaxing the assertion.

## Verification Performed

**Task 1:** `pytest tests/test_stream_phase_governance.py tests/test_stream_adapters_purity.py -q`
-> 22 passed (this is the run proving plan 08-05's arithmetic gate and the phase's network-import
and approver sweeps all accept the new module without any edit to that gate). Purity check ->
`pure`. `grep -c 'PORT_'` -> 5 (the three literal prefix strings inside `REASON_PREFIX_BY_STREAM`
plus two comment mentions of the naming rule; no constant declaration begins with `PORT_`, matching
the acceptance criterion's own "no constant declaration line" wording). AST import check -> only
`__future__` and `typing`. `ruff check` -> all checks passed. `git diff --quiet -- pyproject.toml
src/hayes_verify/contracts.py` -> exits 0.

**Task 2:** `pytest tests/test_stream_identity_authority.py tests/test_stream_adapters_purity.py -x
-q` -> 18 passed (10 new + 8 purity, floor was 9). RED observation performed exactly as specified:
`MODULE_NAME_BY_STREAM["ruby"]` temporarily changed to `"stream_adapter_rb"`,
`test_the_stream_tables_match_the_adapters` observed to fail
(`AssertionError: ... {'ruby': 'stream_adapter_rb'} != {'ruby': 'stream_adapter_ruby'}`), restored,
`git diff --quiet -- src/hayes_verify/stream_identity_authority.py` confirmed byte-identical, ruff
re-confirmed clean, test re-confirmed green. `grep -c 'twgglobal'` -> 0. `grep -c 'conftest'` -> 0
(the module docstring was phrased to avoid the literal substring while still stating the D-20
convention). `ls tests/conftest.py tests/__init__.py` -> no output. `ruff check` on both files ->
all checks passed.

**Task 3:** `pytest tests/test_stream_identity_authority.py -x -q` -> 13 passed (floor was 12).
Direct interpreter check:
```
False CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION ruby
```
-- matches the acceptance criterion's exact expected output. RED-control observation for the
permissive-variant non-vacuity check, recorded verbatim:
```
True None ruby
```
(the same live claim, run through `_evaluate_claim_permissive`, upheld -- proving the refusal above
comes from the predicate's comparison, not from something incidental to the real envelope). Wide
sweep `pytest tests/test_stream_portfolio_reader.py tests/test_stream_adapter_aa4.py
tests/test_stream_adapter_ruby.py tests/test_stream_adapter_cpp3.py
tests/test_stream_portfolio_envelope_schema.py tests/test_stream_phase_governance.py
tests/test_stream_adapters_purity.py tests/test_aa4_suite_structural_map.py
tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py tests/test_aa4_suite_credential_sweep.py
tests/test_aa4_suite_coverage.py -q` -> **228 passed, 0 failed** (312.97s). `git status --porcelain
src/hayes_verify/stream_adapter_ruby.py` -> no output. `ruff check tests/test_stream_identity_
authority.py` -> all checks passed.

**Full suite, before this plan (measured live at session start, per prior-wave context): 986
passed, 0 failed.** **Full suite, after this plan: 1000 passed, 0 failed, 391.13s** -- exactly
986 + 14 (1 new purity test + 10 new Task 2 tests + 3 new Task 3 tests), nothing else regressed.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `test_the_stream_tables_match_the_adapters`'s inner disjointness loop referenced
an unused `other_adapter` binding, tripping ruff's PERF102**
- **Found during:** Task 2, first `ruff check` of the new test file
- **Issue:** The inner loop iterated `adapters.items()` to get `other_stream_id` but never read the
  paired `other_adapter` value -- only `other_stream_id` and `REASON_PREFIX_BY_STREAM` were used.
- **Fix:** Changed the inner loop to iterate `REASON_PREFIX_BY_STREAM.items()` directly, which is
  also what the loop body actually needs.
- **Files modified:** `tests/test_stream_identity_authority.py`
- **Commit:** folded into Task 2's own commit, since it is a same-task correction discovered while
  turning that task's own ruff check clean.

**2. [Rule 1 - Bug] The module docstring's own D-20 citation contained the literal substring
`conftest`, tripping the plan's own acceptance-criteria grep**
- **Found during:** Task 2, running the plan's own `grep -c 'conftest'` acceptance command
- **Issue:** The docstring stated the "no-`conftest.py`... convention (D-20)" using the literal
  filename, which the plan's own acceptance criterion requires to be absent from this file.
- **Fix:** Rephrased to "no-shared-pytest-fixture-file, no-package-init convention (D-20)",
  preserving the meaning without the literal substring -- the same self-tripping-then-rephrasing
  pattern this project has hit before (06-06, 06-01) when a file's own prose discusses a pattern its
  own gate scans for.
- **Files modified:** `tests/test_stream_identity_authority.py`
- **Commit:** folded into Task 2's own commit.

**3. [Rule 1 - Bug] The plan's literal permissive-variant description ("skips the
declared-versus-derived comparison") would not make Task 3's own non-vacuity control pass**
- **Found during:** Task 3, before writing `test_the_canonical_refusal_is_not_produced_by_a_
  permissive_predicate`
- **Issue:** A permissive variant that skips only check 4 (the generic divergence) still performs
  check 3 (the named substitution case). The live canonical refusal is produced by check 3, not
  check 4 -- RB6G18's envelope carries a real cross-stream assertion, so the substitution check
  fires before the generic divergence check would even be reached. A variant skipping only check 4
  would still refuse the live claim, making Task 3's required "upheld" assertion impossible to
  satisfy honestly.
- **Fix:** The permissive variant (`_evaluate_claim_permissive`, defined once in Task 2 and reused
  in Task 3) skips both check 3 and check 4 -- consistent with the plan's own note that check 3 is
  "deliberately ordered before check 4 even though check 4 would also refuse the same input," i.e.
  check 3 is a specific instance of the same underlying comparison. This reading was confirmed
  necessary, not merely convenient, by the requirement that Task 3's non-vacuity control actually
  pass against genuinely live data.
- **Files modified:** `tests/test_stream_identity_authority.py`
- **Commit:** the permissive variant was defined once, in Task 2's commit, and Task 3's own commit
  only adds the three canonical-refusal tests that call it -- no further change to the variant was
  needed once Task 2's version was written with this scope.

---

**Total deviations:** 3 auto-fixed (2 Rule 1 lint/self-trip corrections, 1 Rule 1 design
correction required for a later task's own acceptance criterion to be satisfiable against real
data). **Impact on plan:** All three are within-task corrections needed to make the plan's own
stated verification commands pass honestly against genuinely live data; no scope was added beyond
what the plan specifies.

## Issues Encountered

The wide phase-8 sweep (Task 3's 12-file command) and the full-suite run both exceeded the
Bash tool's default 120s foreground timeout and were moved to background execution, per this
environment's own tooling; both were polled to completion and their exit codes and pass counts
recorded above rather than assumed.

## Threat Model Resolution

| Threat ID | Disposition | Verified |
|---|---|---|
| T-8-44 | mitigate | `evaluate_claim`'s check 3 (Task 1), driven live by `test_a_claim_resting_on_rb6g18s_aa4_assertion_as_aa4_authority_is_refused` against the real Ruby envelope (Task 3) |
| T-8-45 | mitigate | `evaluate_claim`'s check 4 (Task 1), driven by the two fixture-only arm tests (Task 2) |
| T-8-46 | mitigate | `derive_authority_stream`'s three-signal agreement rule returning `None` (Task 1), driven by `test_an_envelope_whose_three_signals_disagree_has_no_derivable_authority`'s three parametrized cases (Task 2) |
| T-8-47 | mitigate | `test_the_fixture_only_arms_are_capable_of_firing` (Task 2) and `test_the_canonical_refusal_is_not_produced_by_a_permissive_predicate` (Task 3); both run the inputs under test through the permissive variant and require them upheld there |
| T-8-48 | mitigate | `test_neither_cpp3_nor_aa4_declares_a_cross_stream_assertion_today` (Task 2), which fails the day either record starts declaring one |
| T-8-49 | mitigate | `test_stream_identity_authority_import_closure_is_allowlisted` (Task 2), using `assert_pure` imported verbatim, guarded by the shipped `test_the_helpers_are_imported_not_copied` |
| T-8-50 | mitigate | `test_the_stream_tables_match_the_adapters` (Task 2), observed to fail against an induced `MODULE_NAME_BY_STREAM["ruby"]` divergence |
| T-8-51 | mitigate | `test_the_same_assertion_claimed_as_ruby_authority_is_upheld` (Task 3) proves the predicate upholds the Ruby record's own statement as Ruby's; only the substitution of whose authority carries it is refused |
| T-8-52 | accept | `Verdict` is scoped to one claim against one envelope and carries no portfolio field; no aggregate is built in this phase -- unchanged from the plan's own disposition |
| T-8-53 | mitigate | Plan 08-05's `test_no_pure_stream_module_derives_a_value_by_arithmetic` derives its subject set from the tree, covering the new module automatically; Task 1's own verify command ran `tests/test_stream_phase_governance.py` (22 passed) for exactly this reason |
| T-8-54 | mitigate | Every command used `./.venv/Scripts/python.exe`; the Phase-7 interpreter-binding gate ran clean inside every governance-file sweep in this plan |
| T-8-55 | mitigate | One new source file, one new test file, one additive test in an existing purity file; Task 3 confirmed `git status --porcelain src/hayes_verify/stream_adapter_ruby.py` empty; all ruff invocations file-scoped |
| T-8-SC | accept | No package installed; the module's entire import closure is `{__future__, typing}`, asserted by `assert_pure` -- unchanged from the plan's own disposition |

## Self-Check: PASSED

- `src/hayes_verify/stream_identity_authority.py` -- FOUND
- `tests/test_stream_identity_authority.py` -- FOUND
- `tests/test_stream_adapters_purity.py` -- FOUND
- Commit `9cbb76bd75` (Task 1) -- FOUND in `git log --oneline --all`
- Commit `40eb99ca0d` (Task 2) -- FOUND in `git log --oneline --all`
- Commit `5c8dde354c` (Task 3) -- FOUND in `git log --oneline --all`

## Next Phase Readiness

IDENT-03 is now backed by a real, pure, callable predicate: `Claim`, `Verdict`,
`derive_authority_stream`, `evaluate_claim`, and the four refusal-reason constants are all exported
from `src/hayes_verify/stream_identity_authority.py`. `.planning/REQUIREMENTS.md`'s `IDENT-03`
checkbox and traceability row are marked complete by this plan, per this plan's own frontmatter
`requirements: [IDENT-03]`. No blockers. Plan 08-07 (REF-02's observation leg and REF-03's 18-object
mutation proof, the phase's final plan) can proceed; it has no dependency on this plan's new module
beyond the now-shipped identity/provenance surface plans 08-01 through 08-05 already provide.

---
*Phase: 08-identity-preservation-non-substitution*
*Completed: 2026-09-02*
