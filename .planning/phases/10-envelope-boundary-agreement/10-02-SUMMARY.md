---
phase: 10-envelope-boundary-agreement
plan: 02
subsystem: portfolio-certification
tags: [strict-union, boundary-agreement, portfolio-coverage-matrix, portfolio-certification-gate, ast-fixture-gate]

# Dependency graph
requires:
  - phase: 10-envelope-boundary-agreement
    plan: 01
    provides: "tests/test_portfolio_envelope_boundary_agreement.py's 8x5 degradation table, agreement
      harness, and the recorded 12-case pre-fix RED this plan turns green"
provides:
  - "portfolio_coverage_matrix._envelope_boundary_ok extended with the gate's exactly-one-status-entry
    and both-anchor-members-boolean checks"
  - "portfolio_certification_gate._certification_refusal_for_stream extended with the matrix's
    identity-five-kind-covering and citations-is-a-list checks, folded into check 1"
  - "The duplicated-constant cross-check
    (test_the_envelope_boundary_duplicated_constants_match_across_both_modules), proving the two
    _identity_is_the_five_kind_covering implementations agree over an eight-input probe table"
  - "The fixture-coverage AST gate
    (test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_the_phase_nine_gate_file),
    pinning D10-16's three-site repair at exactly 5 literals"
affects: ["10-03 (the AST field-set gate reads both modules' now-extended check bodies and receiver
  names)", "10-04 (check-4 unreachability legs and verdict-sweep regression build on this file)"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Duplicate-then-cross-check, extended to a third artifact kind: not just a constant (three
      of them here) but a whole predicate function, cross-checked by driving both
      implementations over a shared in-body probe table rather than comparing source text"
    - "AST fixture-coverage gate: ast.walk over ast.Dict nodes selecting by a marker string key,
      requiring companion keys, pinned at an exact count -- the D10-16 scope-enforcement pattern
      Phase 10 adds alongside the arithmetic/verdict-token visitor precedents from Phase 9"

key-files:
  created: []
  modified:
    - "src/hayes_verify/portfolio_coverage_matrix.py"
    - "src/hayes_verify/portfolio_certification_gate.py"
    - "tests/test_portfolio_certification_gate.py"
    - "tests/test_portfolio_envelope_boundary_agreement.py"

key-decisions:
  - "D10-01's strict union implemented exactly as specified: matrix gains the gate's two stricter
    checks (exactly-one-status-entry, both-anchor-members-boolean); gate gains the matrix's two
    stricter checks (identity five-kind-covering, citations-is-a-list), folded into check 1 under
    the existing CERTIFICATION_ENVELOPE_MALFORMED code -- no sixth reason code (D10-02)"
  - "D10-16's fixture repair confirmed at exactly three sites (not the one CONTEXT.md names):
    _clean_envelope, test_the_gate_accepts_a_synthetic_fully_clean_stream, and
    test_the_non_refusing_arm_is_reachable_at_all's three literals -- five dict literals total,
    now pinned by the new AST gate"

requirements-completed: [BOUNDARY-01]

# Metrics
duration: 20min
completed: 2026-09-04
---

# Phase 10 Plan 02: Land D10-01's Strict Union Summary

**Extended both boundary predicates under D10-01's strict union, closing both directions of GAP-1
in code; repaired the three Phase 9 fixture builders D10-16 names once the gate started reading
`identity`/`citations`; shipped a duplicated-constant/predicate cross-check and an AST gate that
pins the fixture repair's scope. Full suite: 1234 passed, 0 failed.**

## Performance

- **Duration:** ~20 min
- **Completed:** 2026-09-04T00:20:17Z
- **Tasks:** 3 completed
- **Files modified:** 4 (2 production modules, 2 test files)

## Accomplishments

- **Task 1** — `portfolio_coverage_matrix._envelope_boundary_ok` gained the gate's two stricter
  checks: `stream_recorded_state` must carry exactly one `status`-field-path entry (not merely be
  a list), and `anchor_status`'s two members must both be present and `bool` (not merely be a
  dict). Duplicated `RECORDED_STATUS_FIELD_PATH` in (D10-05), repaired the function's stale
  docstring reference (D10-08). Turned 4 of the 12 RED degradation cases green
  (`stream_recorded_state__empty`/`__degenerate`, `anchor_status__empty`/`__degenerate`); measured
  **8 failed, 32 passed** on `-k degradation`, exactly the plan's predicted split.
- **Task 2** — `portfolio_certification_gate._certification_refusal_for_stream` gained the
  matrix's two stricter checks: `identity` must be the five-kind covering, `citations` must be a
  list. Both folded into check 1, both return the existing `CERTIFICATION_ENVELOPE_MALFORMED` —
  no sixth reason code. Duplicated `IDENTITY_LABELS`, `PRESENCE_STATES`, and
  `_identity_is_the_five_kind_covering` in (D10-05). Added
  `test_the_envelope_boundary_duplicated_constants_match_across_both_modules`: asserts the three
  duplicated constants equal the *other* module's own value (never a hand-written literal), and
  drives both `_identity_is_the_five_kind_covering` implementations over an eight-input probe
  table, asserting equal booleans on every probe. All 40 degradation cases now pass. This turned
  4 Phase-9 gate tests red (`_clean_envelope`-dependent and two literal-built envelopes), exactly
  as D10-16's blast-radius table predicted — Task 3's subject.
- **Task 3** — Added `_identity_covering()`/`_citations()` helpers beside `_status_entry`/
  `_durable_anchor` in `tests/test_portfolio_certification_gate.py`, and repaired all five
  clean-envelope dict literals across the three sites D10-16 names (research-corrected from
  CONTEXT.md's one). No assertion line in that file was added, removed, or modified (`git diff -U0
  | grep assert` prints nothing); the file still collects and passes 50. Added
  `test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_the_phase_nine_gate_file`:
  AST-walks the Phase 9 file for every `schema_version`-carrying dict literal, requires each to
  carry `identity` and `citations`, pins the count at exactly 5, with two in-memory non-vacuity
  legs. Full suite: **1234 passed, 0 failed** (1188 pre-Phase-10 baseline + 46 in the new file).

## Task Commits

Each task was committed atomically, staged by explicit path only:

1. **Task 1: Give the matrix the gate's two stricter checks** — `8b45e88115` (feat)
2. **Task 2: Give the gate the matrix's two stricter checks, with the duplicated-constant
   cross-check** — `30ff7e517e` (feat)
3. **Task 3: Repair the three clean-envelope builders in the Phase 9 gate test file (D10-16)** —
   `b9bebe266c` (test)

**Plan metadata:** captured in this SUMMARY plus the STATE.md/ROADMAP.md update commit that
follows.

## Files Created/Modified

- `src/hayes_verify/portfolio_coverage_matrix.py` — `RECORDED_STATUS_FIELD_PATH` constant added;
  `_envelope_boundary_ok`'s final two checks replaced with the gate's stricter logic; docstring
  repaired (D10-08). Import closure unchanged: still exactly `from __future__ import annotations`
  / `from typing import Any, Final`.
- `src/hayes_verify/portfolio_certification_gate.py` — `IDENTITY_LABELS`, `PRESENCE_STATES`
  constants and `_identity_is_the_five_kind_covering` function duplicated in; two new checks
  folded into check 1; docstring repaired (D10-08); GAP-1's own correction carried into the new
  checks' comments. Import closure unchanged.
- `tests/test_portfolio_certification_gate.py` — `_identity_covering()`/`_citations()` helpers
  added; five clean-envelope dict literals across three functions repaired with well-formed
  `identity`/`citations`. Collection count unchanged at 50; no assertion line touched.
- `tests/test_portfolio_envelope_boundary_agreement.py` — added Test 4 (duplicated-constant
  cross-check) and Test 5 (fixture-coverage AST gate). Collection count: 44 (plan 10-01) + 2 = 46.

## D10-16 Disclosed Exception (per CLAUDE.md — no silent crossing of a verified Phase 9 file)

D10-16 explicitly permits touching `tests/test_portfolio_certification_gate.py`, a Phase 9 file,
as a **fixture-builder repair**, not a gate change — a disclosed exception to D10-07's "no new
tests in Phase 9 files" scope rule. CONTEXT.md's own D10-16 text names only `_clean_envelope`
(`:643-659`); research (`10-RESEARCH.md` § D10-16 Blast Radius) and the pattern mapper
independently found two additional call sites that build a clean envelope by literal dict rather
than by calling `_clean_envelope`, both missing `identity`/`citations` identically. All three are
named here, verbatim, as this plan's own record of the correction:

1. **`_clean_envelope`** (`:643-659`, the helper) — one literal.
2. **`test_the_gate_accepts_a_synthetic_fully_clean_stream`** (`~234-249`) — one inline literal.
3. **`test_the_non_refusing_arm_is_reachable_at_all`** (`~524-562`) — three inline literals
   (`clean_aa4`, `clean_ruby`, `clean_cpp3`).

**Reason:** the gate's two new checks (Task 2) read `identity` and `citations` for the first time.
Every one of these five literals previously omitted both fields and was used in a test asserting
**no refusal** — `is None` or `RECOMMENDATION_PREPARED`/`refusals == []`. Once the gate reads those
fields, an envelope missing them is malformed, so every one of these five literals would otherwise
turn a passing boundary control into a false refusal.

**What did not change:** no assertion's expected outcome moved. Every `is None` stays `is None`;
`test_the_non_refusing_arm_is_reachable_at_all`'s `RECOMMENDATION_PREPARED`/empty-refusals
assertions (`:561-562`) are unchanged. `git diff -U0 -- tests/test_portfolio_certification_gate.py
| grep -E "^[+-][[:space:]]*assert"` prints nothing — the executable proof no assertion line was
touched. Collection count is unchanged at 50 (measured both before and after).

**Enforced going forward, not merely remembered:** the new
`test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_the_phase_nine_gate_file`
AST-walks the Phase 9 file and pins the count of `schema_version`-carrying dict literals at
exactly 5; a sixth appearing later without `identity`/`citations` fails this gate rather than
silently reintroducing the fixture gap D10-16 closed.

## Scope Fence Honoured

- `BLOCKING_RECORDED_STATUS` was not edited (`grep` and full-file read confirm no touch).
- No sixth reason code: `CERTIFICATION_REASON_CODES` still holds exactly 5 members
  (`len(CERTIFICATION_REASON_CODES) == 5`, run via `-c` import), and
  `grep -c "^CERTIFICATION_[A-Z_]*: Final\[str\]"` returns 4 (unchanged).
- No schema edit: `git diff --quiet -- schemas` exits 0 after every task.
- No first-party import in either production module: `grep -n "^from \|^import "` on each returns
  exactly the same two lines (`from __future__ import annotations`, `from typing import Any,
  Final`) as before this plan.
- `pyproject.toml` untouched: `git diff --quiet -- pyproject.toml` exits 0 (T-10-22's
  same-plan-enforced check).

## Full Suite Result (verbatim)

```
./.venv/Scripts/python.exe -m pytest -q
```
```
1234 passed in 227.99s (0:03:47)
```

`tests/test_portfolio_envelope_boundary_agreement.py -q`: **46 passed** (44 from plan 10-01, plus
the duplicated-constants cross-check, plus the fixture-coverage AST gate). `tests/
test_portfolio_certification_gate.py -q`: **50 passed**, collection count unchanged at 50.

## Decisions Made

No new judgement calls beyond the plan's own explicit instructions — every check's logic, naming
convention, and comment shape were fully specified by `10-02-PLAN.md`'s `<action>` blocks and
followed verbatim, including the `entry`/`anchor_status` receiver-name discipline plan 10-03
depends on. The one substantive confirmation made during execution: Task 2's edits turned exactly
4 tests in the Phase 9 gate file red (not more, not fewer), matching D10-16's blast-radius
prediction precisely before Task 3 repaired them.

## Deviations from Plan

None — plan executed exactly as written. Every measured number (8 failed/32 passed after Task 1,
40 passed/0 failed after Task 2, 50 passed/1234 total after Task 3) matched the plan's own stated
predictions exactly, case for case.

## Threat Flags

None. All ten threats this plan's `<threat_model>` names (T-10-10 through T-10-22 excluding
T-10-21, which is `accept`-dispositioned) resolved to their named enforcing checks, all of which
were run as part of this plan's own task verification. No new network endpoint, auth path, file
access pattern, or schema change at a trust boundary was introduced.

## Issues Encountered

One ruff finding during Task 3: an unused `noqa: E501` comment on the new AST-gate test function's
long `def` line (`RUF100`, since E501 itself is not in this project's enabled rule set — WR-07's
known gap). Removed the comment rather than suppress a non-firing rule; the line itself needed no
further change since nothing in this project's ruff configuration flags line length.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- Both boundary predicates now check the full union of the eight fields D10-03 names, in both
  directions. Plan 10-03's AST field-set gate can now collect `(receiver, key)` pairs from both
  modules' extended bodies; the `entry`/`anchor_status` receiver-name discipline this plan followed
  exactly is what keeps that collector's equality assertion from reporting a spurious asymmetry.
- Plan 10-04 (check-4 unreachability legs, verdict-sweep regression) builds on this same test file;
  nothing in this plan touched `BLOCKING_RECORDED_STATUS` or the check-4 branch, so that work
  remains untouched ground.
- The D10-16 fixture repair is now both applied and continuously enforced (the new AST gate), so a
  future sixth clean-envelope literal in the Phase 9 gate file will fail loudly rather than
  silently reintroducing the fixture gap.

## Self-Check: PASSED

- `src/hayes_verify/portfolio_coverage_matrix.py`, `src/hayes_verify/portfolio_certification_gate.py`,
  `tests/test_portfolio_certification_gate.py`, `tests/test_portfolio_envelope_boundary_agreement.py`
  — all FOUND, confirmed modified and committed.
- Commits `8b45e88115`, `30ff7e517e`, `b9bebe266c` — all FOUND
  (`git log --oneline --all | grep <hash>` for each).
- `git status --porcelain -- src tests schemas | grep -v '^?? '` returns empty — all four
  `files_modified` paths are committed, nothing else in that scope is dirty.
- Full suite `1234 passed, 0 failed`, `-k degradation` `40 passed, 0 failed`, `-k
  duplicated_constants` `1 passed`, `tests/test_portfolio_certification_gate.py` `50 passed` —
  all re-verified against live command output immediately before writing this SUMMARY, not quoted
  from memory.

---
*Phase: 10-envelope-boundary-agreement*
*Completed: 2026-09-04*
