---
phase: 15-authority-resolution-discovery
plan: 04
subsystem: infra
tags: [population-gate, fail-closed, pure-function, mutation-kill-target, authority-resolution]

# Dependency graph
requires: ["15-01", "15-03"]
provides:
  - "src/hayes_verify/demo0_population_gate.py::evaluate_population(catalog, corroborator) -> dict -- the pure, eleven-field, eight-arm fail-closed 80-control population gate"
  - "src/hayes_verify/demo0_population_gate.py::extract_control_ids(parsed) -> tuple[ids, structural_reason, invalid_entry_indices] -- module-attribute mutation-harness target for plan 15-05"
  - "src/hayes_verify/demo0_population_gate.py::load_population_sources(*, ems_repository_root, commit=None) -> dict -- the module's only impure function, dual blob/working-tree read"
  - "POPULATION_BLOCKING_REASONS: Final[tuple[str, ...]] -- the eight-arm precedence order, declared once, iterated rather than hand-branched"
affects: [15-05, 15-06, 15-07, 15-08, 15-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Precedence-by-iteration: every arm's (fired, detail) is computed up front into a dict, then evaluate_population selects the first fired arm by iterating POPULATION_BLOCKING_REASONS in its declared order -- never a hand-written if/elif chain that could silently reorder"
    - "Mutant-target module attributes: extract_control_ids is a module-level function, not an inner helper, so plan 15-05's apply_mutant can setattr over it directly (15-PATTERNS.md's checkpoint_gate precedent)"
    - "Local import to confine an impure dependency: demo0_git_reader is imported inside load_population_sources's own body, not at module scope, so grep -n \"demo0_git_reader\" finds every hit inside that one function"

key-files:
  created:
    - src/hayes_verify/demo0_population_gate.py
    - tests/test_demo0_population_gate.py
  modified: []

key-decisions:
  - "extract_control_ids's action text simultaneously declares a two-element return signature (`tuple[ids, structural_reason]`) and requires invalid entries' indices to be 'returned so the caller can name them' -- an internal contradiction in the plan text. Resolved by widening the signature to a three-element tuple, `(ids, structural_reason, invalid_entry_indices)`, which satisfies both the literal two named fields and the caller-facing indices requirement without dropping either. No acceptance criterion or Task 2 test unpacks this return value positionally in a way that would be broken by the third element -- only `callable(getattr(g, 'extract_control_ids'))` is checked."
  - "The plan's eight-arm precedence table names POPULATION_CORROBORATOR_DISAGREEMENT as firing on catalog/corroborator ID-set mismatch only, but D15-05's own text says the corroborator's self-declared scope_count gives the gate 'a declared-count-vs-derived-count comparison for free,' and Task 2's own mandated test (test_the_derived_count_agrees_with_an_independent_corroborator_declaration) requires 'assert the gate refuses' after monkeypatching scope_count to 79 -- a mutation that does not move either ID set and so could never fire the ID-set-only arm as literally specified. Widened arm 8's fired condition to `ids_disagree OR (declared_count is not None AND declared_count != unique_count)`, still reported under the single POPULATION_CORROBORATOR_DISAGREEMENT code (not a ninth arm), with both possible causes named in the detail string. Verified live: mutating a real-catalog run's corroborator scope_count from 80 to 79 now returns `DEMO_0_STATUS=BLOCKED`, `BLOCKING_REASON` starting with `POPULATION_CORROBORATOR_DISAGREEMENT` and naming `declared scope_count 79 disagrees with derived unique count 80`."

requirements-completed: [AUTH-03]

# Metrics
duration: ~35min
completed: 2026-09-10
---

# Phase 15 Plan 04: 80-Control Population Gate Summary

**`evaluate_population` -- the pure, eight-arm, fail-closed 80-control population gate over a
parsed `control_catalog.yaml` and its `wave2d/scope.json` corroborator, returning eleven computed
fields with the corroborator arm widened to also catch declared-vs-derived count disagreement.**

## Performance

- **Duration:** ~35 min
- **Completed:** 2026-09-10 (session-relative)
- **Tasks:** 2 / 2
- **Files created:** 2 (`src/hayes_verify/demo0_population_gate.py`,
  `tests/test_demo0_population_gate.py`)
- **Files modified:** 0 (the module's own post-Task-1 arm-8 fix landed in Task 2's commit, same
  file, before that task's single commit was made -- not a separate modified-file entry)

## Accomplishments

- `evaluate_population` computes all eleven fields (the nine CTRL-01 fields plus
  `CORROBORATOR_DECLARED_COUNT` and `VALIDATED_CONTROL_IDS`) over the real EMS catalog and returns
  `READY_FOR_SPECIFICATION` -- measured live:
  `READY_FOR_SPECIFICATION 80 80 True True [] [] 80 None` (status, discovered count, unique count,
  both endpoints present, both ID lists empty, corroborator declared count, blocking reason).
- The eight refusal arms are declared individually as `Final[str]` constants equal to their own
  names, then assembled into `POPULATION_BLOCKING_REASONS: Final[tuple[str, ...]] = (...)` in
  precedence order; `evaluate_population` selects the first fired arm by iterating that tuple,
  never a hand-written `if`/`elif` chain.
- `extract_control_ids` is a module-level function (mutation-harness target for plan `15-05`),
  distinguishing the three structural conditions in the plan's declared order: not-a-dict or
  `controls`-not-a-list -> malformed; `"controls"` key absent -> key-absent (field absence);
  `controls == []` -> list-empty (field emptiness) -- two distinct branches, per D15-08, never
  collapsed into one malformed catch-all.
- `load_population_sources` is the module's only impure function; the git reader is imported
  locally inside its own body so `grep -n "demo0_git_reader"` finds every hit confined to that one
  function. Dual read confirmed: `read_mode="BLOB"` at the recorded EMS pin and
  `read_mode="CANDIDATE"` against the working tree both return parsable catalogs with agreeing ID
  sets.
- A parse failure (pointed at an empty `tmp_path`) returns a non-empty, named `load_error` string
  with `catalog=None` -- never a silently-empty dict.
- `tests/test_demo0_population_gate.py` reports **7 passed, 0 failed**. Combined with the two
  prior waves (`tests/test_demo0_git_reader.py` + `tests/test_demo0_source_classifier.py` +
  this file): **33 passed, 0 failed**.
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo0_population_gate.py
  tests/test_demo0_population_gate.py` -- `All checks passed!`.

## Live measurements against the real EMS catalog (repository overrides item 9)

Command: `./.venv/Scripts/python.exe -c "from pathlib import Path; import
hayes_verify.demo0_population_gate as g; s=g.load_population_sources(ems_repository_root=Path
('../ems')); r=g.evaluate_population(s['catalog'], s['corroborator']); print(...)"`

```
READY_FOR_SPECIFICATION 80 80 True True [] [] 80 None
```

Fields in order: `DEMO_0_STATUS`, `DISCOVERED_CONTROL_COUNT`, `UNIQUE_CONTROL_IDS`,
`EMS_CTRL_001_PRESENT`, `EMS_CTRL_080_PRESENT`, `MISSING_CONTROL_IDS`, `DUPLICATE_CONTROL_IDS`,
`CORROBORATOR_DECLARED_COUNT`, `BLOCKING_REASON`. Matches the plan's literal acceptance criterion
exactly.

**The mutated-corroborator refusal leg**, run against the same real catalog with only
`scope_count` changed on a copy of the corroborator dict:

```
BLOCKED POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- declared
scope_count 79 disagrees with derived unique count 80
```

## The eight reason codes, as shipped, in precedence order

1. `POPULATION_CATALOG_MALFORMED`
2. `POPULATION_CONTROLS_KEY_ABSENT`
3. `POPULATION_CONTROLS_LIST_EMPTY`
4. `POPULATION_DUPLICATE_IDS`
5. `POPULATION_ENDPOINT_MISSING`
6. `POPULATION_SHORT`
7. `POPULATION_LONG`
8. `POPULATION_CORROBORATOR_DISAGREEMENT` -- widened (see Deviations) to fire on ID-set
   disagreement OR declared-count disagreement, both reported under this one code.

`test_the_eight_blocking_reasons_are_eight_distinct_codes` confirms `len(...) == 8`,
`len(set(...)) == 8`, and each member is importable as its own equal-named module constant.

## The `classification_status` field-location correction (carried forward, not re-derived)

Already recorded correctly by the interfaces block this plan's context supplied and confirmed
live in Task 1: `classification_status` is a **per-control** field on
`control_catalog.yaml`'s `controls[i]` dicts (measured: `controls[0]["classification_status"] ==
"PROVISIONAL"`), not a top-level file field, despite D15-06's prose reading as if it were
file-level. This gate does not read `classification_status` at all -- it is out of scope for the
population count -- so the correction has no code consequence in this plan; it is repeated here
per the plan's own `<output>` instruction to record it.

## Task Commits

1. **Task 1: Write the fail-closed population gate** -- `c994845f86` (feat)
2. **Task 2: Pin the positive path, the precedence order, and the independence of the count
   oracle** -- `3e277be167` (test) -- includes the arm-8 widening fix to
   `src/hayes_verify/demo0_population_gate.py`, made before this task's single commit (see
   Deviations)

No separate plan-metadata commit in this run -- STATE.md/ROADMAP.md/REQUIREMENTS.md are
orchestrator-owned per the repository overrides and are not touched by this executor.

## Files Created/Modified

- `src/hayes_verify/demo0_population_gate.py` -- `EXPECTED_CONTROL_COUNT`,
  `EXPECTED_CONTROL_IDS`, `DEMO_0_STATUS_READY`/`DEMO_0_STATUS_BLOCKED`, the eight named reason
  constants and `POPULATION_BLOCKING_REASONS`, four `LOAD_*` named load-error reasons,
  `extract_control_ids`, `_corroborator_control_ids`, `_corroborator_declared_count`,
  `evaluate_population`, `load_population_sources`.
- `tests/test_demo0_population_gate.py` -- `test_the_real_catalog_passes_the_population_gate`,
  `test_the_derived_count_agrees_with_an_independent_corroborator_declaration`,
  `test_the_two_population_sources_agree_on_the_exact_id_set`,
  `test_the_eight_blocking_reasons_are_eight_distinct_codes`,
  `test_the_refusal_precedence_order_is_fixed_and_reported_deterministically`,
  `test_a_blob_read_and_a_working_tree_read_are_both_available_and_the_blob_is_the_authority`,
  `test_a_parse_failure_is_a_named_load_error_not_an_empty_catalog`.

## Decisions Made

See `key-decisions` in the frontmatter: the `extract_control_ids` three-element return-signature
resolution, and the arm-8 widening to include declared-count disagreement.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 2 -- plan-internal contradiction, resolved before commit] `extract_control_ids`'s
declared two-element signature cannot also satisfy its own "return the invalid indices" text**
- **Found during:** Task 1, first draft of the function
- **Issue:** The action text declares the signature
  `extract_control_ids(parsed: object) -> tuple[tuple[str, ...], str | None]` (two elements) in
  the same paragraph that requires "collect such entries' indices and return them so the caller
  can name them" -- a third piece of information with nowhere to go in a two-element tuple.
- **Fix:** Widened the return type to
  `tuple[tuple[str, ...], str | None, tuple[int, ...]]` -- `(ids, structural_reason,
  invalid_entry_indices)`. This satisfies both halves of the plan's own text: the first two
  elements match the literal declared signature's named fields, and the third carries the
  caller-facing indices the same paragraph requires.
- **Files modified:** `src/hayes_verify/demo0_population_gate.py` (Task 1 commit).
- **Verification:** no acceptance criterion or Task 2 test unpacks `extract_control_ids`'s return
  value positionally in a way this widening breaks -- the only check is
  `callable(getattr(g, 'extract_control_ids'))`, which still passes. `evaluate_population`
  correctly unpacks all three elements (`ids, structural_reason, _invalid_entry_indices =
  extract_control_ids(catalog)`).
- **Committed in:** `c994845f86` (Task 1).

**2. [Rule 2 -- missing correctness property, caught while writing the mandated test] Arm 8
needed to fire on declared-count disagreement, not only ID-set disagreement**
- **Found during:** Task 2, while writing
  `test_the_derived_count_agrees_with_an_independent_corroborator_declaration`
- **Issue:** The plan's literal eight-arm table describes `POPULATION_CORROBORATOR_DISAGREEMENT`
  as firing "when catalog ID set != corroborator ID set" only. But D15-05's own decision text says
  the corroborator's self-declared `scope_count` gives the gate "a declared-count-vs-derived-count
  comparison for free," and this same Task 2's mandated test requires "monkeypatch the
  corroborator dict's `scope_count` to `79` and assert the gate refuses." Mutating `scope_count`
  alone does not move either ID set, so an ID-set-only arm 8 could never fire under that mutation
  -- the mandated test as literally specified was unsatisfiable against the plan's literal
  eight-arm table.
- **Fix:** Widened arm 8's fired condition to
  `ids_disagree OR (corroborator_declared_count is not None AND corroborator_declared_count !=
  unique_count)`, still reported under the single `POPULATION_CORROBORATOR_DISAGREEMENT` code (no
  ninth arm added, keeping `POPULATION_BLOCKING_REASONS` at exactly eight members as required by
  `test_the_eight_blocking_reasons_are_eight_distinct_codes`), with the detail string naming
  whichever cause(s) actually fired.
- **Files modified:** `src/hayes_verify/demo0_population_gate.py` (edited after Task 1's commit,
  landed in Task 2's commit since it was discovered while writing Task 2's own mandated test, not
  a separate fix commit).
- **Verification:** live positive-path re-run after the fix still returns
  `READY_FOR_SPECIFICATION 80 80 True True [] [] 80 None` (unchanged); the mutated-scope_count leg
  now returns `BLOCKED` with `POPULATION_CORROBORATOR_DISAGREEMENT: ... declared scope_count 79
  disagrees with derived unique count 80`;
  `test_the_derived_count_agrees_with_an_independent_corroborator_declaration` passes; full file
  re-run -- 7 passed, 0 failed; ruff clean on both files after the edit.
- **Committed in:** `3e277be167` (Task 2 commit).

---

**Total deviations:** 2, both auto-fixed under Rule 2 before their respective task commits.
Neither narrows the gate's fail-closed discipline; the second strengthens it (a real disagreement
signal D15-05 names explicitly was previously unreachable) and the first only widens an internal
diagnostic return value with no effect on any tested behavior.

## Issues Encountered

None beyond the two items above.

## Measured baseline (repository overrides item 3)

- `git status --porcelain | grep -c "^ M"` -- **7** before this plan started, **7** immediately
  after Task 1's commit, **8** transiently mid-Task-2 (the arm-8 fix to an already-tracked file,
  not yet committed -- the same pattern `15-01`/`15-02`/`15-03` each disclosed), **7** again after
  Task 2's commit.
- `git status --porcelain | grep -c "^??"` -- **255** throughout, unchanged.
- `git -C ../ems status --porcelain | wc -l` -- **116**, unchanged. `../ems` was read-only for
  this plan; no write, commit, fetch, add, or working-tree change was made there.
- `git diff --diff-filter=D --name-only HEAD~1 HEAD` -- empty after both task commits; no
  unexpected deletions.

## Self-Check

- `src/hayes_verify/demo0_population_gate.py` -- FOUND, contains `POPULATION_BLOCKING_REASONS`
- `tests/test_demo0_population_gate.py` -- FOUND, contains `control_catalog.yaml`, 7 tests, 0
  failed
- Commit `c994845f86` -- present in `git log --oneline --all`
- Commit `3e277be167` -- present in `git log --oneline --all`

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

`evaluate_population` and `load_population_sources` are ready for plan `15-05`'s mutation-kill
sweep (`tests/test_demo0_population_gate_mutation_kills.py`, PM-01..PM-09) -- every field the
mutants must attack (`extract_control_ids`, the eight named reason constants,
`POPULATION_BLOCKING_REASONS`'s order) is exposed as a module attribute per the plan's own
mutant-target requirement. `VALIDATED_CONTROL_IDS` is ready for Phase 16's row builder to read
directly rather than re-deriving the ID set from `DEMO_0_STATUS` alone. No blockers identified for
the remainder of Phase 15.

---
*Phase: 15-authority-resolution-discovery*
*Plan: 04*
*Completed: 2026-09-10*
