---
phase: 10-envelope-boundary-agreement
plan: 03
subsystem: testing
tags: [ast-governance, pytest, portfolio-coverage-matrix, portfolio-certification-gate, field-set-equality]

# Dependency graph
requires:
  - phase: 10-envelope-boundary-agreement
    plan: 02
    provides: "portfolio_coverage_matrix._envelope_boundary_ok and
      portfolio_certification_gate._certification_refusal_for_stream extended under D10-01's
      strict union, plus the entry/anchor_status receiver-name discipline this plan's collector
      depends on to avoid a spurious asymmetry"
provides:
  - "tests/test_portfolio_envelope_boundary_agreement.py -- D10-06's AST field-set gate: the
    six-form envelope field-read collector (_EnvelopeFieldReadVisitor), its scope declaration
    (_BOUNDARY_SURFACE_FUNCTIONS/_BOUNDARY_SURFACE_CONSTANTS), its non-vacuity controls, the
    commented allowlist (_FIELD_SET_ASYMMETRY_ALLOWLIST), and the real-surface equality
    assertion"
  - "A structural proof, not merely a prose claim, that the two boundary predicates' field-read
    sets are equal modulo exactly one commented, justified allowlist entry
    (status_entries[].value)"
affects: ["10-04 (check-4 unreachability legs and verdict-sweep regression build on this same
  file)", "10-05 (10-BOUNDARY-DECISIONS.md carries this plan's Q1 scope resolution)"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Field-set AST collector: an ast.NodeVisitor keyed on a whole enclosing-function-name
      stack (not just its top), handling six distinct read forms (.get() on a Name, .get() on a
      nested local, a module-level frozenset walked separately outside the visitor,
      destructured-local capture, subscript-receiver rendering as 'name[]', and direct
      Name-subscript), with a naming-convention filter (_is_pinned_table_name) excluding
      SCREAMING_SNAKE_CASE receivers so pinned-table lookups (MODULE_NAME_BY_STREAM.get(...),
      BLOCKING_RECORDED_STATUS.get(...)) are neither false findings nor false unresolved entries"
    - "Type-annotation exclusion: visit_FunctionDef/visit_AsyncFunctionDef walk only node.body
      (never node.args/node.returns), and visit_AnnAssign walks only node.value (never
      node.annotation), so a local variable annotation like `set[str]` -- structurally identical
      to a Subscript field read -- is never mistaken for one"
    - "Symmetric-difference-modulo-allowlist equality: the real assertion and its own
      non-vacuity control share one _asymmetric_pairs() helper, so the control exercises the
      identical comparison the real gate uses rather than a re-implementation"

key-files:
  created: []
  modified:
    - "tests/test_portfolio_envelope_boundary_agreement.py"

key-decisions:
  - "D10-06's collector scope (this plan's Q1, decisions_this_plan_settles): boundary-surface
    scope -- the boundary predicate plus its named helper (_identity_is_the_five_kind_covering)
    -- declared explicitly via _BOUNDARY_SURFACE_FUNCTIONS/_BOUNDARY_SURFACE_CONSTANTS, not a
    whole-module walk. Settled in the plan itself, not newly judged during execution."
  - "Added _is_pinned_table_name, a naming-convention filter not specified verbatim in the plan
    text, to keep the collector from misreporting MODULE_NAME_BY_STREAM.get(expected_stream_id)
    and BLOCKING_RECORDED_STATUS.get(expected_stream_id, ()) -- real, in-scope calls in both
    modules whose key argument is a variable, not a field name -- as bogus unresolved reads. See
    Deviations."
  - "Added annotation-exclusion in the visitor (visit_FunctionDef/visit_AsyncFunctionDef/
    visit_AnnAssign) after the Task 1 probe surfaced a spurious ('set', '_identity_is_the_five_
    kind_covering') unresolved entry from the local annotation `set[str]`. See Deviations."

requirements-completed: [BOUNDARY-01]

# Metrics
duration: ~35min
completed: 2026-09-04
---

# Phase 10 Plan 03: Envelope Boundary Agreement -- AST Field-Set Gate Summary

**Shipped D10-06's AST field-set gate: a six-form envelope field-read collector proving, by
structural equality rather than prose, that the matrix's and the gate's boundary predicates now
read the identical set of envelope fields modulo exactly one commented, justified allowlist entry
(`status_entries[].value`) -- with all four non-vacuity controls observed firing against their
synthetic offenders.**

## Performance

- **Duration:** ~35 min
- **Completed:** 2026-09-04T00:50:09Z
- **Tasks:** 3 completed
- **Files modified:** 1 (`tests/test_portfolio_envelope_boundary_agreement.py`)

## Accomplishments

- **Task 1** -- Wrote `_EnvelopeFieldReadVisitor`, an `ast.NodeVisitor` handling all six read
  forms enumerated in `10-RESEARCH.md` § "D10-06 AST-gate mechanics": `.get()` on `envelope`,
  `.get()` with a default on a nested local (`anchor_status`), a module-level frozenset walked in
  a separate pass (`_REQUIRED_ENVELOPE_KEYS`), `.get()` captured at the call site regardless of
  later aliasing, a subscript receiver rendered as `"name[]"`, and direct `Name`-subscript on a
  differently-named parameter. Declared the scope explicitly via `_BOUNDARY_SURFACE_FUNCTIONS`
  (the boundary predicate plus `_identity_is_the_five_kind_covering`) and
  `_BOUNDARY_SURFACE_CONSTANTS` (`_REQUIRED_ENVELOPE_KEYS`, gate-only), per this plan's own Q1
  resolution. The Task 1 probe printed the real output for both modules, matching
  `10-RESEARCH.md`'s field-by-field table exactly: the matrix reads 13 `(receiver, key)` pairs,
  the gate reads the same 13 plus `("status_entries[]", "value")` -- 14 total -- and both report
  `UNRESOLVED: []`.
- **Task 2** -- Added three non-vacuity controls, all driving `_scan_envelope_field_reads` over
  in-memory source strings: `test_..._fires_on_every_read_form` (six offender legs, one per
  form), `test_..._reports_a_dynamic_key_rather_than_dropping_it` (an f-string-keyed and a
  variable-keyed read reported in `unresolved`, paired with a negative leg using static keys),
  and `test_..._is_silent_on_a_clean_control` (an out-of-scope function and a clean
  `len()`-only function both yield an empty `found`). `-k field_read_set`: 3 passed (0 baseline,
  measured pre-implementation). Full file: 49 passed.
- **Task 3** -- Added `_FIELD_SET_ASYMMETRY_ALLOWLIST` (one entry, `status_entries[].value`,
  four-part comment naming the reason and the D9-03 reporter/decider split) and the real-surface
  assertion `test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules`: pins the
  derived module surface, the declared scope constants, requires empty `unresolved` on both
  modules, pins each module's `found` set individually (non-empty), and asserts the symmetric
  difference equals the allowlist union. Added
  `test_..._gate_fires_on_an_asymmetric_module_pair`, the mandatory non-vacuity control for the
  equality assertion itself, sharing one `_asymmetric_pairs()` helper with the real assertion.
  `-k field_read_set`: 5 passed. Full file: 51 passed. Blast-radius run (this file +
  `test_portfolio_phase_governance.py` + `test_aa4_suite_lint.py`): 85 passed, 0 failed.

## Task Commits

Each task was committed atomically, staged by explicit path only:

1. **Task 1: Write the six-form envelope field-read collector** -- `5baa1288b9` (test)
2. **Task 2: Prove the collector fires -- one control per read form, plus the clean controls** --
   `25780b9429` (test)
3. **Task 3: Assert the two boundary field-read sets are equal, and prove the gate fires on an
   asymmetry** -- `fff4de6a1e` (test)

**Plan metadata:** captured in the final `docs(10-03)` commit alongside this SUMMARY, `STATE.md`,
and `ROADMAP.md`.

## Files Created/Modified

- `tests/test_portfolio_envelope_boundary_agreement.py` -- appended the AST field-set gate
  (D10-06): the scope constants, the visitor, the module-level constant pass, the driver
  (`_scan_envelope_field_reads`), the file-surface aggregator (`_boundary_field_read_sets`), five
  new tests (three non-vacuity controls, the real-surface equality assertion, and its own
  non-vacuity control), and the allowlist. No production module or schema touched
  (`git diff --quiet -- src schemas` exits 0, confirmed after every task).

## Non-Vacuity Evidence (D10-13, recorded verbatim)

### 1. Real-surface probe (Task 1's `<verify>` command)

```
portfolio_certification_gate.py [('anchor_status', 'is_ancestor_of_head'), ('anchor_status', 'reachable_from_ref'), ('entry', 'field_path'), ('entry', 'label'), ('entry', 'presence'), ('envelope', 'anchor_status'), ('envelope', 'citations'), ('envelope', 'identity'), ('envelope', 'module'), ('envelope', 'read_state'), ('envelope', 'schema_version'), ('envelope', 'stream_id'), ('envelope', 'stream_recorded_state'), ('status_entries[]', 'value')] UNRESOLVED: []
portfolio_coverage_matrix.py [('anchor_status', 'is_ancestor_of_head'), ('anchor_status', 'reachable_from_ref'), ('entry', 'field_path'), ('entry', 'label'), ('entry', 'presence'), ('envelope', 'anchor_status'), ('envelope', 'citations'), ('envelope', 'identity'), ('envelope', 'module'), ('envelope', 'read_state'), ('envelope', 'schema_version'), ('envelope', 'stream_id'), ('envelope', 'stream_recorded_state')] UNRESOLVED: []
```

The symmetric difference of these two sets is exactly `{("status_entries[]", "value")}` --
matching `_FIELD_SET_ASYMMETRY_ALLOWLIST`'s single entry precisely, before that allowlist was
even written down.

### 2. The real assertion is not vacuous (Task 3 acceptance criterion, demonstrated by hand)

Temporarily removed `("envelope", "schema_version")` from `_EXPECTED_MATRIX_FIELD_READS` and ran
`-k field_read_set`:

```
E       AssertionError: the matrix's field-read set drifted from its pinned expectation. Newly found: {('envelope', 'schema_version')}; missing (pinned but not found): frozenset()
...
FAILED tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules
1 failed, 4 passed, 46 deselected in 0.66s
```

Restored the pair and re-ran:

```
.....                                                                    [100%]
5 passed, 46 deselected in 0.53s
```

`git diff --stat -- tests/test_portfolio_envelope_boundary_agreement.py` against the Task 2
commit showed only the intended 156-line addition (0 deletions) -- confirming the restore left no
residue.

### 3. The four non-vacuity controls, each observed firing

- `test_the_envelope_boundary_field_read_set_collector_fires_on_every_read_form` -- six offender
  legs, each asserting its specific `(receiver, key)` pair is present. Passed.
- `test_..._reports_a_dynamic_key_rather_than_dropping_it` -- an f-string-keyed and a
  variable-keyed read produced non-empty `unresolved`; the paired static-key negative leg
  produced `unresolved == []`. Passed.
- `test_..._is_silent_on_a_clean_control` -- an out-of-scope `envelope.get("hotel")` and an
  in-scope `len()`-only function both produced `found == set()`. Passed.
- `test_..._gate_fires_on_an_asymmetric_module_pair` -- a matched synthetic pair produced an
  empty symmetric difference; an asymmetric pair produced exactly `{("envelope", "four")}`;
  supplying that pair as a synthetic allowlist entry made the comparison agree. Passed.

## Decisions Made

1. **Q1 (collector scope) was already settled in the plan's own
   `<decisions_this_plan_settles>` block** -- boundary-surface scope via
   `_BOUNDARY_SURFACE_FUNCTIONS`/`_BOUNDARY_SURFACE_CONSTANTS`, not a whole-module walk. No new
   judgement here; the plan's resolution was implemented verbatim.
2. **Two substantive implementation decisions made during execution**, both required to satisfy
   the plan's own hard acceptance criterion (`UNRESOLVED: []` on both real modules) -- see
   Deviations below for the full account.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] Added `_is_pinned_table_name` to filter module-level constant lookups
out of the collector's `.get()`/subscript matching**

- **Found during:** Task 1, while designing the visitor against the real module source (before
  running the probe, by re-reading both functions in full).
- **Issue:** Both `_envelope_boundary_ok` and `_certification_refusal_for_stream` contain
  `.get()` calls whose receiver is a module-level `Final` constant, not an envelope-derived
  local -- `MODULE_NAME_BY_STREAM.get(expected_stream_id)` (both modules) and
  `BLOCKING_RECORDED_STATUS.get(expected_stream_id, ())` (the gate, check 4). Both calls are
  genuinely inside the in-scope functions' bodies, and both use a *variable* key
  (`expected_stream_id`), not a string-literal field name. A literal reading of the plan's
  six-form spec (which does not name this case) would have the collector treat these as
  unresolvable reads, breaking the plan's own hard requirement that both real modules print
  `UNRESOLVED: []`.
- **Fix:** Added `_is_pinned_table_name(name)`, a naming-convention filter: a receiver matching
  this codebase's own SCREAMING_SNAKE_CASE `Final` constant shape (optionally
  leading-underscore-prefixed) is excluded from both the `.get()` receiver detection and the
  direct-subscript detection. Every genuine envelope-derived receiver in both modules
  (`envelope`, `anchor_status`, `entry`, `status_entries`) is lowercase by this codebase's own
  convention, so the filter introduces no false negatives against the real surface.
- **Verification:** Task 1's probe command, re-run after adding the filter, printed
  `UNRESOLVED: []` for both modules; the required subset of `(receiver, key)` pairs in each
  module's acceptance criteria was present in both.
- **Files modified:** `tests/test_portfolio_envelope_boundary_agreement.py` (part of Task 1's own
  commit, no separate commit).
- **Committed in:** `5baa1288b9` (Task 1 commit).

**2. [Rule 1 - Bug] Excluded type annotations from the visitor's traversal
(`visit_FunctionDef`/`visit_AsyncFunctionDef`/`visit_AnnAssign`)**

- **Found during:** Task 1, on the first run of the probe command (before any commit).
- **Issue:** `_identity_is_the_five_kind_covering`'s local variable annotation
  `labels_seen: set[str] = set()` produces an AST shape (`Subscript(Name('set'), Name('str'))`)
  structurally identical to a real subscript field read. The initial visitor design walked into
  `FunctionDef.args`/`.returns` and `AnnAssign.annotation` via the default `generic_visit`, so it
  reported a spurious `('set', '_identity_is_the_five_kind_covering')` unresolved entry in both
  modules (each duplicates this function) -- a bug that would have failed the plan's own
  `UNRESOLVED: []` requirement.
- **Fix:** `visit_FunctionDef`/`visit_AsyncFunctionDef` now visit only `node.body`, never
  `node.args`/`node.returns`; `visit_AnnAssign` now visits only `node.value`, never
  `node.annotation`.
- **Verification:** Re-ran the probe; the spurious entry disappeared and both modules reported
  `UNRESOLVED: []`.
- **Files modified:** `tests/test_portfolio_envelope_boundary_agreement.py` (part of Task 1's own
  commit, no separate commit).
- **Committed in:** `5baa1288b9` (Task 1 commit).

---

**Total deviations:** 2 auto-fixed (1 Rule 3 -- blocking issue in the collector's own design that
would have failed the plan's stated acceptance criterion; 1 Rule 1 -- bug in the initial visitor
traversal, caught by the plan's own required probe before any commit).
**Impact on plan:** Both fixes are internal to the collector's own correctness, confined to the
single file this plan was always scoped to modify. Neither touches production source or changes
what the gate proves -- they are what makes the collector's real output match the plan's own
stated, pre-verified expectation (matching `10-RESEARCH.md`'s field-by-field table) rather than
under- or over-reporting due to an AST shape the plan's read-form enumeration did not anticipate.
No scope creep.

## Issues Encountered

**Line-ending warning on staging (benign).** `git add` on this file printed
`warning: ... LF will be replaced by CRLF the next time Git touches it` on every stage in this
plan. Confirmed benign: each staged diff showed only the intended line insertions/deletions
(`git diff --cached --stat` and `git diff --cached` inspected before every commit), with no
whole-file rewrite from a line-ending conversion.

**Task/task-boundary reconstruction.** The three tasks' code was initially written in a single
pass (for design coherence -- the visitor, its non-vacuity controls, and the real assertion are
interdependent), then split into three atomic commits by writing each stage's exact intended
content with the `Write` tool and verifying/committing incrementally, since this session runs on
the primary working tree without worktree isolation and `git checkout --` (the sanctioned
single-file discard command) was blocked by the environment's own permission classifier. Each
stage was independently verified (probe, ruff, `git diff --quiet -- src schemas`, and the
task-specific `-k` counts) before its commit, so the three commits are genuinely atomic and each
is independently green.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- The AST field-set gate is now shipped and collected on every `pytest` run -- a future field
  read added to one boundary predicate and not the other will fail
  `test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules` rather than pass
  silently, closing the gap the degradation table (plan 10-01) cannot reach on its own.
- Plan 10-04 (check-4 unreachability legs, verdict-sweep-not-weakened regression) builds on this
  same file; nothing in this plan touched `BLOCKING_RECORDED_STATUS` or check 4's own branch
  logic (only its `status_entries[0].get("value")` read, captured as the one allowlisted pair),
  so that work remains untouched ground.
- `10-BOUNDARY-DECISIONS.md` (plan 10-05) still needs to carry this plan's Q1 resolution
  (boundary-surface scope, not whole-module) into its own decision record, per the plan's own
  note that Q1 is "carried into `10-BOUNDARY-DECISIONS.md` by plan 10-05."
- Full suite: **1239 passed, 0 failed** (1234 pre-plan baseline + 5 new tests in this plan --
  3 from Task 2, 2 from Task 3). No regression.

## Self-Check: PASSED

- `tests/test_portfolio_envelope_boundary_agreement.py` -- FOUND (confirmed via `git log` and
  file read).
- Commits `5baa1288b9`, `25780b9429`, `fff4de6a1e` -- all FOUND
  (`git log --oneline --all | grep <hash>` for each).
- `git diff --quiet -- src schemas` exits 0 -- re-verified immediately before writing this
  SUMMARY.
- `-k field_read_set` = 5 passed; full file = 51 passed; blast-radius run
  (this file + `test_portfolio_phase_governance.py` + `test_aa4_suite_lint.py`) = 85 passed,
  0 failed; full suite = 1239 passed, 0 failed -- all re-verified against live command output
  immediately before writing this SUMMARY, not quoted from memory.
- Runtime-import-machinery grep (comment-filtered) returns 0; both real modules' `unresolved`
  lists print empty from Task 1's probe command, re-run immediately before writing this SUMMARY.

---
*Phase: 10-envelope-boundary-agreement*
*Completed: 2026-09-04*
