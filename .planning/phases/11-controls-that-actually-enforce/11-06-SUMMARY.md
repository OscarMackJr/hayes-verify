---
phase: 11-controls-that-actually-enforce
plan: 06
subsystem: testing
tags: [static-analysis, ast, pytest, stream-identity-authority, control-02, control-01, absence-pin]

# Dependency graph
requires:
  - phase: 11-controls-that-actually-enforce
    provides: "plan 11-01's _derived_reason_prefix oracle (test_stream_portfolio_reader.py) and plan 11-04's _import_targets-based sweep precedent (test_stream_phase_governance.py)"
provides:
  - "D11-03 leg 3 closed: REASON_PREFIX_BY_STREAM pinned to the adapters by equality, sharing one derivation with the reader"
  - "D11-08's absence pin: a named test asserting no src/hayes_verify/ module imports stream_identity_authority, with its non-vacuity leg observed to fire"
  - "CONTROL-02's canonical statement, written once in stream_identity_authority.py's module docstring"
  - "MODULE_NAME_BY_STREAM's inventory hit 10 now carries a resolving, referenced enforced-by marker"
affects: ["11-08 (reconciles 09-CONTEXT.md:391-394 and 09-02-PLAN.md:110-118 against this paragraph)"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Shared oracle import across test files (bare cross-file import) rather than copy: _derived_reason_prefix imported from test_stream_portfolio_reader"
    - "Absence pinned by a named test with both a positive sweep and a synthetic-importer non-vacuity leg, modeled on test_stream_phase_governance.py's precedent"

key-files:
  created: []
  modified:
    - tests/test_stream_identity_authority.py
    - src/hayes_verify/stream_identity_authority.py

key-decisions:
  - "D11-03 leg 3 strengthens a Phase 8 test (test_the_stream_tables_match_the_adapters) from startswith to equality — a deliberate strengthening, not a widening, disclosed here for plan 11-08's decision record"
  - "D11-05/D11-08 stand: evaluate_claim keeps its single test-tier call site; the absence of a production caller is now asserted by a named test rather than only narrated in a docstring"
  - "CONTROL-02's canonical statement lives in stream_identity_authority.py's module docstring (D11-06), not in a planning document one hop away"

patterns-established:
  - "A claim about an absence gets its own named enforcing test with a positive sweep and a synthetic non-vacuity control, both directions observed to fire"

requirements-completed: [CONTROL-01, CONTROL-02, CONTROL-03]

# Metrics
duration: 55min
completed: 2026-09-05
---

# Phase 11 Plan 06: CONTROL-02 Canonical Statement and D11-03 Leg 3 Summary

**Strengthened the third duplicated-table pin from `startswith` to equality against a shared derivation, then pinned `evaluate_claim`'s test-tier-only consumption as a named absence test and stated it once, canonically, in the module docstring.**

## Performance

- **Duration:** ~55 min
- **Completed:** 2026-09-05T02:02:06Z
- **Tasks:** 3
- **Files modified:** 2

## Accomplishments

- D11-03 leg 3 closed: `REASON_PREFIX_BY_STREAM` is now pinned by `==` to `_derived_reason_prefix(adapter.PRIMARY_REASON_PRECEDENCE)` for all three streams, sharing the exact derivation `stream_portfolio_reader`'s own prefix table uses, imported (not copied) from `test_stream_portfolio_reader`. The cross-stream non-membership loop was retained unchanged.
- D11-08's absence pin added: `test_no_production_module_imports_the_stream_identity_authority` sweeps every `src/hayes_verify/*.py` file except the module itself (derived surface, 25 files, asserted non-empty and >1) and asserts no import target names `hayes_verify.stream_identity_authority` or a dotted descendant. Zero offenders today.
- The absence sweep's non-vacuity leg, `test_the_identity_authority_import_sweep_fires_on_a_synthetic_importer`, drives `_import_targets` (imported bare from `test_aa4_suite_offline`, never copied) over two in-test source strings and observes both directions: the importing string is caught, the non-importing string is not.
- CONTROL-02's canonical paragraph now lives in `stream_identity_authority.py`'s module docstring, naming: the one test-tier call site, the two rejected wiring alternatives and why each is closed, the production protection that actually runs (`stream_portfolio_reader._verify_envelope_provenance`'s `declared_by`-membership and reason-code-namespace legs, plus `portfolio_certification_gate`'s own checks), and the D11-08 test that keeps the statement honest.
- Inventory hit 10 (`MODULE_NAME_BY_STREAM`) now carries `# enforced-by: tests/test_stream_identity_authority.py::test_the_stream_tables_match_the_adapters`, verified to resolve (`_marker_resolution_failure` returns `None`) and to be genuinely referenced (`_constant_is_referenced_by` returns `True`).

## Task Commits

Each task was committed atomically:

1. **Task 1: Strengthen the prefix table pin from startswith to equality (D11-03 leg 3)** - `5f6d161247` (test)
2. **Task 2: Pin the absence of a production caller (D11-08) with its non-vacuity leg** - `1be8ba67ea` (test)
3. **Task 3: Write CONTROL-02's canonical statement and mark MODULE_NAME_BY_STREAM** - `43fd5fe27f` (docs)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified

- `tests/test_stream_identity_authority.py` — equality-pinned prefix table test (Task 1); two new tests for D11-08's absence pin and its non-vacuity leg (Task 2)
- `src/hayes_verify/stream_identity_authority.py` — new CONTROL-02 canonical paragraph in the module docstring; `enforced-by` marker added to the `MODULE_NAME_BY_STREAM` comment; docstring/comment-only change, no import or value touched

## The New Canonical Paragraph (quoted in full)

```
**CONTROL-02: `evaluate_claim`'s test-tier-only consumption, stated once, here (D11-06).**
`evaluate_claim` has exactly one call site anywhere in this repository, and it is a test call --
`tests/test_portfolio_certification_gate.py::
test_no_certification_refusal_rests_on_another_streams_authority`. That is **deliberate, not an
oversight** (D11-05): no production module calls this predicate, and none should.

Two wirings were considered and both are closed. A caller inside `stream_portfolio_reader` would
manufacture a `Claim` at read time and add a new refusal path to a shipped, fail-closed layer whose
recorded `BLOCKED` outcome is already load-bearing. A caller inside `portfolio_certification_gate`
would break that module's own exact `{__future__, typing}` import-closure pin, itself a shipped,
named, passing test. Neither cost was worth paying to reach a predicate that is already exercised,
at the test tier, against the real Ruby record.

The production protection that runs instead, in its place, is
`stream_portfolio_reader._verify_envelope_provenance`'s `declared_by`-membership leg and its
reason-code-namespace leg, together with `portfolio_certification_gate`'s own checks -- not this
module's predicate, reimplemented in each reader at the boundary it actually guards.

A claim about an absence is exactly the shape this phase exists to close, so the absence is pinned
by a named test rather than left as prose: `tests/test_stream_identity_authority.py::
test_no_production_module_imports_the_stream_identity_authority`. The day a production caller is
added, that test turns the suite red on the same change, and this paragraph must be updated with
it -- rather than being left to quietly become false, which is exactly how GAP-2 arose the first
time.
```

## Probe Outputs (recorded)

- Task 3 analyser probe (unmarked claim hits over `stream_identity_authority.py`): `[]`
- Task 3 marker probe (`_marker_resolution_failure`, `_constant_is_referenced_by` over the new `MODULE_NAME_BY_STREAM` marker): `None True`
- Task 2 non-vacuity probe (`_import_targets` over the two synthetic source strings): `True False`
- `grep -rn "evaluate_claim(" src/` — exactly one line, `stream_identity_authority.py:193`'s own `def`
- Import-closure diff check: `git diff -U0 -- src/hayes_verify/stream_identity_authority.py | grep -cE "^[+-][\s]*(import|from) "` — `0`
- `git diff -U0 -- src/hayes_verify/stream_identity_authority.py` read in full: every non-blank changed line sits inside the module docstring paragraph (lines 39-63) or the `MODULE_NAME_BY_STREAM` comment block; the blank `+` lines present are the docstring's own paragraph breaks
- No line-number citation introduced: `grep -nE "\.py:[0-9]+" src/hayes_verify/stream_identity_authority.py` — empty
- `./.venv/Scripts/python.exe -m pytest tests/test_stream_identity_authority.py tests/test_stream_adapters_purity.py tests/test_portfolio_purity.py -q` — 43 passed
- `ruff check src/hayes_verify/stream_identity_authority.py tests/test_stream_identity_authority.py` — exit 0, "All checks passed!"
- Full suite: `./.venv/Scripts/python.exe -m pytest -q` — **1280 passed** in 557.58s (baseline going in was 1278; this plan added exactly 2 new tests)
- Worktree invariant: 7 modified tracked / 249 untracked, both before Task 1 and after every commit including the final one

## Decisions Made

- **D11-03 leg 3 is a deliberate strengthening of a Phase 8 test, not a widening.** `test_the_stream_tables_match_the_adapters` (created by plan 08-06 Task 2) previously asserted the prefix table via a per-code `startswith` totality check. This plan replaces that leg with a single equality assertion against the same `_derived_reason_prefix` derivation plan 11-01 built for the reader's own prefix table, because CONTROL-01's criterion is "not merely present, but equal." This is disclosed here explicitly, as the plan directs, for plan 11-08's decision record to carry forward.
- **CONTROL-02's direction (D11-05) was not re-opened.** `evaluate_claim` keeps its single test-tier call site. No production caller was added to `stream_portfolio_reader` or `portfolio_certification_gate`; both rejected alternatives are named in the new docstring paragraph along with the measured cost of each.
- **The canonical statement asserts exactly what the D11-08 test proves, no more.** The paragraph names the production protection that runs (`_verify_envelope_provenance`'s two legs, plus the certification gate's own checks) rather than merely claiming the absence is "fine" — matching this phase's own rule that a mitigation must name what enforces it.

## Deviations from Plan

None — plan executed exactly as written. All three tasks' acceptance criteria were verified command-by-command as specified in the plan, and every command used `./.venv/Scripts/python.exe`.

## Issues Encountered

None. The one operational note: `git diff` and `git commit` on this Windows checkout emit a routine LF/CRLF warning ("LF will be replaced by CRLF the next time Git touches it") on every touch of these two files; this is pre-existing repository line-ending configuration, not caused by this plan's edits, and does not affect file content or test behavior.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- CONTROL-01's third leg (D11-03) is now fully closed across all three duplicated tables in `stream_identity_authority.py`.
- CONTROL-02 is resolved in exactly one direction and stated once, in the place a reader lands, with a named test keeping the statement honest.
- Plan 11-08 (wave 6) can now reconcile `09-CONTEXT.md:391-394` and `09-02-PLAN.md:110-118` against this plan's canonical paragraph — that reconciliation was explicitly out of scope here and was not touched.
- Per this phase's non-negotiable invariants, no REQUIREMENTS.md checkbox was ticked despite `requirements: [CONTROL-01, CONTROL-02, CONTROL-03]` in this plan's frontmatter; those boxes remain the responsibility of a later plan/gate per the phase's own tracking rule (CONTROL-01 is carried by 11-01/11-05/11-06/11-08, CONTROL-02 by 11-06/11-08, CONTROL-03 by 11-02 through 11-07). This skip is intentional per the executor's explicit instruction and is noted here rather than silently applied.

---
*Phase: 11-controls-that-actually-enforce*
*Completed: 2026-09-05*

## Self-Check: PASSED
