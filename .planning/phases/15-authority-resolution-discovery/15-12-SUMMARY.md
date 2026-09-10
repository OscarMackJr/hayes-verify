---
phase: 15-authority-resolution-discovery
plan: 12
subsystem: auth
tags: [population-gate, mutation-testing, ems-catalog, fail-closed]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery (plan 15-10)
    provides: demo0_git_reader.resolve_head_commit, RECORDED_EMS_PIN
  - phase: 15-authority-resolution-discovery (plan 15-04)
    provides: demo0_population_gate.py's eight-arm gate and its mutation-kill harness
provides:
  - POPULATION_ID_SET_MISMATCH, a ninth named refusal arm closing CR-02 (ID substitution at 80 unique)
  - extract_control_ids/evaluate_population folding invalid catalog entries into POPULATION_CATALOG_MALFORMED, closing CR-03
  - POPULATION_CORROBORATOR_DISAGREEMENT extended to refuse an unreadable scope_count, closing WR-03
  - test_the_real_catalog_passes_the_population_gate proven on the blob at the resolved EMS HEAD commit, closing IN-07's base-test half
affects: [15-13 (mutation harness must add PM-10/PM-11/PM-09c-d against these new arms)]

tech-stack:
  added: []
  patterns:
    - "Membership check against EXPECTED_CONTROL_IDS as its own precedence arm, distinct from count-only (SHORT/LONG) and from corroborator-agreement checks"
    - "Fold a caller-discarded structural signal (invalid_entry_indices) into an existing arm's fired/detail computation rather than adding a new arm, when the existing arm's own name already covers the defect class"
    - "Unreadable-value-as-disagreement: absence/wrong-type on a field feeding a comparison arm is itself a fail-closed trigger for that arm, never a silent no-op"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_population_gate.py
    - tests/test_demo0_population_gate.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "POPULATION_ID_SET_MISMATCH placed after POPULATION_LONG and before POPULATION_CORROBORATOR_DISAGREEMENT (interfaces block's derivation, not the review's original 'after DUPLICATE, before SHORT/LONG' suggestion) so PM-01 (dropping one ID) still reports SHORT"
  - "CR-03 folded into the existing POPULATION_CATALOG_MALFORMED arm rather than a new arm -- it is SC3's 'malformed catalog' claim, just at entry granularity, and the arm's own name already covers it"
  - "WR-03 folded into the existing POPULATION_CORROBORATOR_DISAGREEMENT arm (arm 9) rather than a tenth arm, per D15-05/D15-17's own precedent from plan 15-04's declared-count widening"
  - "Did not touch the module docstring's :46-48 mutation-harness sentence (still says 'eight refusal arms', now inaccurate at nine) -- plan 15-13 owns correcting it once the harness actually proves the new arms by mutation kill"

requirements-completed: [AUTH-03]

duration: "commits span 2026-09-10T13:17:02 to 13:22:06 -04:00 (four commits); wall time including reading/verification longer, not separately instrumented"
completed: 2026-09-10
---

# Phase 15 Plan 12: CR-02/CR-03/WR-03 population-gate refusal arms Summary

**Closed three population-gate fail-opens (ID substitution at 80 unique, silently-dropped invalid catalog entries, and an absent/non-int `scope_count` disabling the declared-count comparison) plus IN-07's base-test half, taking `POPULATION_BLOCKING_REASONS` from eight arms to nine with each new regression test observed genuinely RED against the unfixed gate first.**

## Performance

- **Commits:** 4 (test/feat × 2 tasks)
- **Tasks:** 2/2 completed
- **Files modified:** 3 (`src/hayes_verify/demo0_population_gate.py`, `tests/test_demo0_population_gate.py`, `15-GAP-RED-OBSERVATIONS.md`)
- **Tests added/strengthened:** 4 new/renamed in `test_demo0_population_gate.py` (7 → 10); full `tests/test_demo0_*.py` sweep: 106 passed (up from 103 at 15-11's close)

## Accomplishments

- **CR-02 closed.** New arm `POPULATION_ID_SET_MISMATCH` (9th of 9, after `POPULATION_LONG`, before `POPULATION_CORROBORATOR_DISAGREEMENT`) fires when the catalog's unique ID set is not exactly `EXPECTED_CONTROL_IDS` — catching a substituted (`EMS-CTRL-081`), non-canonical (`"ems-ctrl-050 "`), or truncated (`"EMS-CTRL-50"`) ID that keeps the unique count at 80 and, when the corroborator is built from the same substituted set, keeps the corroborator agreement arm from firing too.
- **CR-03 closed.** `extract_control_ids`'s `invalid_entry_indices` (previously discarded by its only caller) is now consumed: `POPULATION_CATALOG_MALFORMED` fires when one or more catalog entries carry no usable string `control_id` (absent, `None`, non-string, empty, or whitespace-only after `.strip()`), naming the offending indices in the detail. Proved both for an appended (index 80) and an in-place-replaced (index 49) unusable entry.
- **WR-03 closed.** `POPULATION_CORROBORATOR_DISAGREEMENT` (arm 9) now also fires when the corroborator's `scope_count` is not readable as a plain `int` — absent, `None`, empty string, numeric string (`"80"`, `"79"`), `float` (`80.0`), or `bool` (`True`) all refuse with a detail naming the raw observed value (`repr(...)`, or `"key absent"`). The genuine `int` `80` still agrees.
- **IN-07 (base-test half) closed.** `test_the_real_catalog_passes_the_population_gate` now resolves the EMS HEAD commit live via `demo0_git_reader.resolve_head_commit` and loads the catalog/corroborator at that commit's blob (`commit=identity["commit"]`), asserting `read_mode == "BLOB"` and `load_error is None` before its existing nine field assertions — AUTH-03's positive path is proven on committed content, not a working-tree read.
- Every new/strengthened test was observed **failing on real gate behavior** (a genuine `AssertionError` showing `READY_FOR_SPECIFICATION` and the exact missing/unreadable field, not an `AttributeError`/`TypeError` on a not-yet-existing symbol) before its fix, captured verbatim in `15-GAP-RED-OBSERVATIONS.md` § Plan 15-12.
- `tests/test_demo0_population_gate_mutation_kills.py` was re-run **unedited** after each task's fix and stayed green both times (13/13) — the new arm's placement does not relabel any of PM-01..PM-09's existing reasons, confirming the interfaces block's precedence derivation.
- The real EMS catalog still evaluates `READY_FOR_SPECIFICATION` after both fixes (proven by the strengthened `test_the_real_catalog_passes_the_population_gate` itself, now on the blob).
- `../ems/.git/index` confirmed byte-identical before and after (94516 bytes, sha256 prefix `49f71b301fef23b9`); the Wave 2D fingerprint hash (`e3f9c8934335cc865d929552b411ff96fc5b343e`) unchanged from plan start to plan end.

## New/strengthened refusal codes and message substrings (for plan 15-13)

`POPULATION_BLOCKING_REASONS` is now, in precedence order: `POPULATION_CATALOG_MALFORMED`,
`POPULATION_CONTROLS_KEY_ABSENT`, `POPULATION_CONTROLS_LIST_EMPTY`, `POPULATION_DUPLICATE_IDS`,
`POPULATION_ENDPOINT_MISSING`, `POPULATION_SHORT`, `POPULATION_LONG`,
`POPULATION_ID_SET_MISMATCH`, `POPULATION_CORROBORATOR_DISAGREEMENT`.

| Finding | Code (existing or new) | Exact message substring plan 15-13 should target |
|---|---|---|
| CR-02 | `POPULATION_ID_SET_MISMATCH` (**new**, 9th constant) | `"missing: [...]; unexpected: [...]"` (e.g. `"missing: ['EMS-CTRL-050']; unexpected: ['EMS-CTRL-081']"`) |
| CR-03 | `POPULATION_CATALOG_MALFORMED` (existing, folded) | `"catalog entries without a usable string control_id at indices [80]"` (or whichever index list fired) |
| WR-03 | `POPULATION_CORROBORATOR_DISAGREEMENT` (existing, folded) | `"corroborator declares no readable scope_count (observed: <repr-or-'key absent'>)"` |

`POPULATION_BLOCKING_REASONS` now has 9 entries (was 8); the pin test is
`test_the_blocking_reasons_are_distinct_codes_one_per_arm` (renamed from
`test_the_eight_blocking_reasons_are_eight_distinct_codes`), which also asserts
`POPULATION_ID_SET_MISMATCH` sits immediately after `POPULATION_LONG` and immediately before
`POPULATION_CORROBORATOR_DISAGREEMENT`.

## Task Commits

Both tasks used the RED/GREEN TDD cycle (`tdd="true"`):

1. **Task 1: CR-02 / CR-03 — RED** - `36bad2a0b8` (test) — three failing tests added, RED captured verbatim
2. **Task 1: CR-02 / CR-03 — GREEN** - `6cf43705f6` (feat) — `POPULATION_ID_SET_MISMATCH` arm, `extract_control_ids`/`evaluate_population` fold for invalid entries, docstring rewritten to nine arms
3. **Task 2: WR-03 / IN-07 — RED** - `8b88aaf477` (test) — WR-03 test added, IN-07 RED-step marker added to the positive-path test, RED captured verbatim
4. **Task 2: WR-03 / IN-07 — GREEN** - `69af46ccd7` (feat) — arm 9 extended for unreadable `scope_count`; positive-path test finished switching to the blob-backed load

**Plan metadata:** this commit (docs: complete plan) — see below

## Files Created/Modified

- `src/hayes_verify/demo0_population_gate.py` — module docstring rewritten to a nine-arm table; `EXPECTED_CONTROL_IDS`/`POPULATION_*` constants gain `POPULATION_ID_SET_MISMATCH`; `extract_control_ids` treats empty-after-strip `control_id` as invalid; `evaluate_population` stops discarding `invalid_entry_indices`, computes `unexpected_ids`/membership fire, and extends arm 9's disagreement computation with `declared_count_unreadable` and a raw-value detail.
- `tests/test_demo0_population_gate.py` — `_synthetic_corroborator` helper; `test_a_substituted_id_is_refused_even_at_eighty_unique`; `test_an_entry_without_a_usable_control_id_is_refused_as_malformed`; `test_the_blocking_reasons_are_distinct_codes_one_per_arm` (renamed, pins 9); `test_an_unreadable_scope_count_is_a_corroborator_disagreement`; `test_the_real_catalog_passes_the_population_gate` strengthened to load at the resolved EMS HEAD blob.
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` — appended `## Plan 15-12` with both tasks' verbatim RED captures (append-only; plans 15-10 and 15-11's sections untouched).

## Decisions Made

- **Arm placement (CR-02).** Followed the plan's `<interfaces>` derivation (after SHORT/LONG, before CORROBORATOR_DISAGREEMENT) rather than `15-REVIEW.md`'s own original suggested position (after DUPLICATE, before SHORT/LONG) — the interfaces block explicitly supersedes the review's suggestion so PM-01 (dropping `EMS-CTRL-042`, leaving 79 unique) still reports `POPULATION_SHORT`, not the new arm.
- **Fold vs. new arm (CR-03, WR-03).** Both folded into their respective existing arms rather than adding two more named codes, per the plan's own instruction ("This is a fold into the existing malformed arm" / D15-05's declared-count-comparison precedent) — `POPULATION_BLOCKING_REASONS` gained exactly one new entry (CR-02's), not three.
- **Left the docstring's `:46-48` "eight refusal arms" mutation-harness sentence untouched**, per the plan's explicit instruction — it is now measurably inaccurate (nine arms exist) but its correction is plan 15-13's, once the harness actually proves the new/folded arms by mutation kill.

## Deviations from Plan

None — plan executed exactly as written. One clarification worth recording: the RED-observations note for Task 2 captures the intermediate "RED-step marker" state of `test_the_real_catalog_passes_the_population_gate` (assertion added before the load call was changed), exactly as `<action>` Step A directs; the test file diff actually committed in the RED commit (`8b88aaf477`) therefore includes that marker, corrected in the following GREEN commit (`69af46ccd7`) — both states are disclosed in `15-GAP-RED-OBSERVATIONS.md` rather than only the final state.

## Issues Encountered

One self-correction during Task 1's RED capture: the initial `test_the_blocking_reasons_are_distinct_codes_one_per_arm` docstring referenced the old test's name verbatim ("Renamed from `test_the_eight_blocking_reasons_are_eight_distinct_codes`"), which would have made the acceptance criterion `grep -rn "the_eight_blocking_reasons" src tests` return a hit from its own docstring. Reworded to "Renamed from its prior eight-codes name" before the Task 1 GREEN commit; confirmed clean afterward.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- Plan 15-13 can now target `POPULATION_ID_SET_MISMATCH`'s exact substring and the two folded-arm substrings (table above) when building its new PM-10, PM-11, and PM-09c/d mutants, and when correcting the module docstring's `:46-48` mutation-harness sentence to name nine arms.
- `POPULATION_BLOCKING_REASONS` remains the single ordered source of refusal codes (unchanged pattern), now with 9 entries.
- No blockers. `../ems/.git/index` and the Wave 2D fingerprint are both unchanged from plan start to plan end (verified above).

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
