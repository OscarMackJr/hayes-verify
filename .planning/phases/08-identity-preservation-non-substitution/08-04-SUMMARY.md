---
phase: 08-identity-preservation-non-substitution
plan: 04
subsystem: testing
tags: [ident-02, provenance-binding, merged-verb, collapsed-verb, non-vacuity, portfolio-reader]

# Dependency graph
requires:
  - phase: 08-03
    provides: >-
      the independent-re-read byte comparison (D8-03's second leg) this plan cites and deliberately
      does not duplicate at reader runtime
  - phase: 08-02
    provides: >-
      the per-stream `identity` field and `IDENTITY_SOURCES` constants this plan's `declared_by`
      membership check reads
provides:
  - >-
    `PortfolioStreamProvenanceError`, a new sibling to `PortfolioStreamSetError` under the same
    deliberate D-05 classify-vs-raise exception discipline, raised at both `read_stream` and
    `read_all_streams` on cross-stream contamination
  - >-
    `_verify_envelope_provenance`: `declared_by` membership in the owning adapter's own
    `ARTIFACT_PATHS`, `declared_by`/`field_path` co-nullity, and reason-code namespace membership
    against `_REASON_PREFIX_BY_STREAM` -- D8-06's first and third legs, enforced at reader runtime
  - >-
    Three deliberately-contaminating Ruby adapter variants (D8-07), each driven through the real
    `StreamObjectSnapshotProvider` against the real object store, each observed to be stopped by the
    binding and observed unable to be stopped when the check's body was disabled
  - >-
    `_collapse_offenders`, a COLLAPSED-verb detector (D8-08) over three shapes -- shared string
    vocabulary, flattened cardinality, flattened identity profile -- proven both against the real
    trio (zero offenders) and against a synthetic collapsed trio (all three shapes fire)
affects:
  - 08-05 (D8-08's AVERAGED verb, the AST no-arithmetic gate, is this plan's sibling and lands next)
  - 09 (Phase 9's certification gate consumes a portfolio that is now provenance-bound at read time,
    not only checked at test time)

tech-stack:
  added: []
  patterns:
    - >-
      A contaminating adapter variant is a test-local function delegating to the REAL
      `build_*_stream_envelope`, driven through the REAL provider, mutating only the RETURNED
      envelope -- never a monkeypatched provider (D7-18) and never an in-place edit of a tracked
      adapter file (T-1-11). `monkeypatch.setitem` substitutes the variant into
      `stream_portfolio_reader._ADAPTERS` for exactly one stream, leaving the other two real.
    - >-
      A COLLAPSED detector is scoped to `str`-instance values only when asserting vocabulary
      disjointness, with the exclusion's rationale (measured `False`/`0` coincidences that are not a
      shared vocabulary) recorded in the detector's own docstring rather than only in prose
      elsewhere.
    - >-
      The mandatory RED-before-trusted discipline extends to a runtime check, not only to a test:
      `_verify_envelope_provenance`'s body was temporarily reduced to `return None`, all four
      dependent tests were observed to fail `DID NOT RAISE`, and the file was restored
      byte-identical (`git diff --quiet`) before the check was trusted.

key-files:
  created: []
  modified:
    - src/hayes_verify/stream_portfolio_reader.py
    - tests/test_stream_portfolio_reader.py

decisions:
  - >-
    Test names for the three contaminating-variant tests were chosen to each contain the literal
    substring `provenance` (`test_the_artifact_declaring_variant_raises_a_provenance_error`, etc.)
    rather than `variant`/`contaminat` alone, after empirically confirming pytest's `-k` selects
    against collected test *item* names, not against helper-function names or docstrings -- the
    plan's own verify command (`-k "provenance or variant or contaminat"`) only reliably collects
    all five new tests once every one of them carries a matching substring in its own name.
  - >-
    The synthetic collapsed trio in the non-vacuity control uses three distinct stream-pairs (one
    per collapse shape) rather than letting two shapes share one pair, so the test cannot pass by
    accident if the detector only ever notices whichever shape happens to be checked first.
requirements-completed: [IDENT-02]

metrics:
  duration: ~75min
  completed: 2026-09-02
---

# Phase 8 Plan 04: The provenance binding and the COLLAPSED control Summary

IDENT-02's MERGED and COLLAPSED verbs are now executable without any portfolio aggregate being
built: `stream_portfolio_reader.py` raises a new `PortfolioStreamProvenanceError` at both the
single-stream and three-stream entry points the instant an envelope's identity or reason-code
provenance does not match its own `stream_id`, three deliberately-contaminating Ruby variants
(driven through the real provider against the real object store) are each observed stopped by it,
and a separate `_collapse_offenders` detector proves the three streams' recorded-state vocabularies,
entry counts, and identity profiles stay pairwise distinct -- proven non-vacuous against a synthetic
collapsed trio before being trusted against the real one.

## What Was Built

**Task 1** added `PortfolioStreamProvenanceError` immediately after `PortfolioStreamSetError` in
`src/hayes_verify/stream_portfolio_reader.py`, citing that class's own docstring rather than
restating its D-05 classify-vs-raise reasoning. `_REASON_PREFIX_BY_STREAM` (`PORT_AA4_`/`PORT_RB_`/
`PORT_CPP3_`) and `_ARTIFACT_PATHS_BY_STREAM` (built from the three adapter modules' own
`ARTIFACT_PATHS` constants, never a fourth literal copy) back `_verify_envelope_provenance`, which
checks three things per envelope: every identity entry's non-`None` `declared_by` is a member of its
own stream's `ARTIFACT_PATHS`; every entry whose `declared_by` is `None` also carries a `None`
`field_path`; and every reason code plus a non-`None` `primary_reason` starts with that stream's own
D7-07 prefix. The check runs at the end of `read_stream` (closing the single-stream path) and again
in `read_all_streams`'s own loop, after the existing cardinality/distinct-module checks -- the
deliberate redundancy the module docstring now names. No `PORT_*` constant was added and no
aggregate object was built; `read_all_streams`'s return type stays a three-tuple.

**Task 2** added three test-local contaminating variants to `tests/test_stream_portfolio_reader.py`
-- `_ruby_variant_declaring_an_aa4_artifact`, `_ruby_variant_emitting_an_aa4_reason_code`,
`_ruby_variant_claiming_another_stream_id` -- each delegating to the real
`build_ruby_stream_envelope` (real provider, real object store, real pinned commit) and mutating
only the returned envelope. Five new tests: three negative controls (one per variant, via
`monkeypatch.setitem` on `stream_portfolio_reader._ADAPTERS`, asserting `PortfolioStreamProvenanceError`
with a message naming `ruby` and the offending value), one positive control
(`test_the_uncontaminated_reader_raises_no_provenance_error`, proving the negative tests are not
merely passing because the check fires on everything), and one proving `read_stream` is not a bypass
of the binding `read_all_streams` enforces. No tracked adapter file was touched
(`git status --porcelain src/hayes_verify/stream_adapter_ruby.py` produced no output).

**Task 3** added `_collapse_offenders(envelope_by_stream)`, covering three collapse shapes: shared
`str`-instance values across streams' `stream_recorded_state`, equal `stream_recorded_state`
lengths between any two streams, and equal ordered `(label, presence)` identity profiles between any
two streams. `test_the_three_streams_do_not_collapse_onto_one_vocabulary` asserts the real trio
returns zero offenders, the literal cardinality tuple `(5, 3, 7)`, and pairwise `isdisjoint` string
vocabularies. `test_the_collapse_detector_fires_on_a_synthetic_collapsed_trio` is the mandatory
non-vacuity control: three synthetic envelope dicts, built in the test body and never derived from a
real one, each sharing exactly one of the three collapse shapes with a distinct partner stream --
proving a detector that only noticed one shape would still fail this test.

## RED Observation (Task 2's mandatory disabled-check control)

Performed exactly as the plan specifies. `_verify_envelope_provenance`'s body was temporarily
reduced to a single `return None` statement (the rest of the function left in place, unreachable).
Running the five new tests plus the pre-existing bypass test:

```
FFF.F                                                                    [100%]
FAILED tests/test_stream_portfolio_reader.py::test_the_artifact_declaring_variant_raises_a_provenance_error
FAILED tests/test_stream_portfolio_reader.py::test_the_reason_code_emitting_variant_raises_a_provenance_error
FAILED tests/test_stream_portfolio_reader.py::test_the_stream_id_claiming_variant_raises_a_provenance_error
FAILED tests/test_stream_portfolio_reader.py::test_a_single_stream_read_is_also_provenance_checked
4 failed, 1 passed, 22 deselected in 49.31s
```

All four dependent tests failed with `Failed: DID NOT RAISE
<class 'hayes_verify.stream_portfolio_reader.PortfolioStreamProvenanceError'>`; the positive control
(`test_the_uncontaminated_reader_raises_no_provenance_error`) still passed, as expected, since it
asserts absence of an exception either way. The check's body was then restored verbatim; `diff`
against the byte content committed in Task 1 showed no difference, and
`git diff --quiet -- src/hayes_verify/stream_portfolio_reader.py` exited 0 before the tests were
re-run and confirmed green (`5 passed` under the same `-k` selector). This is the control that
proves the three offenders (and the single-stream bypass test) are caught by the check itself and
not by something incidental to how the variants are constructed.

## Known Limit, Restated So Phase 9 Does Not Rediscover It

Provenance binding catches **contamination** -- a value or reason code that migrated onto the wrong
stream's envelope. It does **not** catch a future consumer that fuses three individually-correct
envelopes into one combined view. `read_all_streams()` still returns a three-tuple; nothing in this
plan builds, or is shaped to imply, a portfolio-level aggregate or verdict. That fusion is Phase 9's
surface, and CERT-01's technical coverage matrix is where it must be gated. This is D8-06's own
stated limit, carried forward verbatim rather than re-derived.

## Verification Performed

**Task 1:** `tests/test_stream_portfolio_reader.py tests/test_stream_adapters_purity.py
tests/test_stream_adapter_aa4.py tests/test_stream_adapter_ruby.py tests/test_stream_adapter_cpp3.py
-q` -> 107 passed, 0 failed. Import check ->
`3 RuntimeError` (three envelopes, `PortfolioStreamProvenanceError.__mro__[1].__name__`). Prefix/
artifact-count check -> `{'aa4': 'PORT_AA4_', 'ruby': 'PORT_RB_', 'cpp3': 'PORT_CPP3_'}
{'aa4': 4, 'ruby': 1, 'cpp3': 1}`. `grep -c '^PORT_[A-Z0-9_]*: Final' src/hayes_verify/
stream_portfolio_reader.py` -> 0 (no new `PORT_` constant declared; the four `PORT_` substring
matches in the file are all inside `_REASON_PREFIX_BY_STREAM`'s literal values or its own comment/
docstring prose). `ruff check src/hayes_verify/stream_portfolio_reader.py` -> all checks passed.
`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` -> exits 0.

**Task 2:** `tests/test_stream_portfolio_reader.py -k "provenance or variant or contaminat" -x -q`
-> 5 passed (floor: at least 5). `grep -c 'monkeypatch' tests/test_stream_portfolio_reader.py` -> 10
(non-zero). `grep -n 'StreamObjectSnapshotProvider'` shows the import and every real-provider
construction site; no monkeypatch applied to it. `git status --porcelain
src/hayes_verify/stream_adapter_ruby.py` -> no output. `ruff check
tests/test_stream_portfolio_reader.py` -> all checks passed. RED observation performed and recorded
above.

**Task 3:** `tests/test_stream_portfolio_reader.py -k "collapse or vocabular" -x -q` -> 3 passed
(floor: at least 3 -- 2 new tests plus the pre-existing
`test_the_reason_vocabularies_do_not_overlap_across_streams`, which the `vocabular` substring also
matches). The synthetic-trio test's body contains three separate `assert any(...)` statements, one
per offender shape. The cardinality assertion is the literal tuple `(5, 3, 7)`.
`tests/test_stream_portfolio_reader.py tests/test_stream_phase_governance.py
tests/test_stream_adapters_purity.py tests/test_aa4_suite_structural_map.py
tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py tests/test_aa4_suite_credential_sweep.py
tests/test_aa4_suite_coverage.py -q` -> **127 passed, 0 failed**. `ruff check
tests/test_stream_portfolio_reader.py` -> all checks passed.

**Full suite, before this plan (measured live at session start):** 975 passed, 0 failed, matching
08-03's recorded close exactly. **Full suite, after this plan:** **982 passed, 0 failed**, 337.52s --
exactly 975 + 7 (5 new Task 2 tests + 2 new Task 3 tests), nothing else regressed.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking issue] The plan's own verify command for Task 2 does not select all five
new tests as written**
- **Found during:** Task 2, first run of `pytest tests/test_stream_portfolio_reader.py -k
  "provenance or variant or contaminat" -x -q`
- **Issue:** pytest's `-k` selects against the collected test *item* name (and markers), not
  against module-level helper-function names or docstrings. The three contaminating-variant test
  functions, initially named `test_a_ruby_envelope_declaring_an_aa4_artifact_is_caught` and
  siblings, contained none of `provenance`/`variant`/`contaminat` in their own names -- only the
  underscore-prefixed helper functions (`_ruby_variant_...`, not collected as tests) did. The
  command collected only 2 of 5 new tests on first run.
- **Fix:** Renamed the three tests to
  `test_the_artifact_declaring_variant_raises_a_provenance_error`,
  `test_the_reason_code_emitting_variant_raises_a_provenance_error`, and
  `test_the_stream_id_claiming_variant_raises_a_provenance_error` -- each now containing
  `provenance`, so the plan's own `-k` selector collects all five new tests. No test behavior
  changed, only the test function names.
- **Files modified:** `tests/test_stream_portfolio_reader.py`
- **Commit:** folded into Task 2's own commit (`bb9145794b`), since it is a same-task correction
  discovered while turning that task's own verify command green.

No other deviations. The provenance binding, the three offenders, and the collapse detector all
match the plan's action text and interface specification.

## Threat Model Resolution

| Threat ID | Disposition | Verified |
|---|---|---|
| T-8-23 | mitigate | `_verify_envelope_provenance`'s `declared_by`-membership check (Task 1), driven by `test_the_artifact_declaring_variant_raises_a_provenance_error` (Task 2), observed to stop raising when the check's body was disabled (RED observation above) |
| T-8-24 | mitigate | The same function's reason-code-prefix check (Task 1), driven by `test_the_reason_code_emitting_variant_raises_a_provenance_error` (Task 2) |
| T-8-25 | mitigate | The same function's `stream_id`-membership check (Task 1), driven by `test_the_stream_id_claiming_variant_raises_a_provenance_error` (Task 2) |
| T-8-26 | mitigate | `test_the_uncontaminated_reader_raises_no_provenance_error` (Task 2 positive control) plus the mandatory disabled-body RED observation (Task 2) |
| T-8-27 | mitigate | Task 1's call to `_verify_envelope_provenance` inside `read_stream`, driven by `test_a_single_stream_read_is_also_provenance_checked` (Task 2) |
| T-8-28 | mitigate | `_collapse_offenders` (Task 3), `test_the_three_streams_do_not_collapse_onto_one_vocabulary`, made non-vacuous by `test_the_collapse_detector_fires_on_a_synthetic_collapsed_trio` |
| T-8-29 | mitigate | The `str`-instance scoping in `_collapse_offenders`'s shared-vocabulary leg (Task 3), documented in the function's own docstring with the measured `False`/`0` coincidences named; exercised by the real trio, which would fail if the scoping admitted non-string values |
| T-8-30 | mitigate | `git status --porcelain src/hayes_verify/stream_adapter_ruby.py` produced no output (Task 2); the Task 2 RED observation's `git diff --quiet` restoration check also confirmed the reader itself was restored byte-identical |
| T-8-31 | mitigate | Task 1 built no combined object; `read_all_streams`'s three-tuple return type is unchanged and re-exercised by the 107-test Task 1 sweep; the fusion limit is recorded above under § Known Limit |
| T-8-32 | mitigate | Every command in this plan used `./.venv/Scripts/python.exe`; the Phase-7 interpreter-binding gate ran clean inside Task 3's 127-test sweep |
| T-8-33 | mitigate | Neither `stream_portfolio_reader.py` nor `tests/test_stream_portfolio_reader.py` writes the CPP3 approver identifier; `tests/test_stream_phase_governance.py::test_no_phase_seven_file_carries_the_cpp3_approver_identifier` re-ran clean inside Task 3's sweep |
| T-8-SC | accept | No package installed; `pyproject.toml` byte-unchanged (Task 1's pin check) |

## Self-Check: PASSED

- `src/hayes_verify/stream_portfolio_reader.py` -- FOUND
- `tests/test_stream_portfolio_reader.py` -- FOUND
- Commit `bfb9f3de45` (Task 1) -- FOUND in `git log --oneline --all`
- Commit `bb9145794b` (Task 2) -- FOUND in `git log --oneline --all`
- Commit `7d16de7dac` (Task 3) -- FOUND in `git log --oneline --all`

## Next Phase Readiness

IDENT-02's MERGED and COLLAPSED verbs are now backed by real, observed-red-before-trusted executable
gates. AVERAGED (D8-08's AST no-arithmetic gate) is the one verb this plan deliberately leaves for
08-05, per the plan's own `<success_criteria>`. No blockers.

---
*Phase: 08-identity-preservation-non-substitution*
*Completed: 2026-09-02*
</content>
