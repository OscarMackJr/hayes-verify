---
phase: 17-execution-path-external-target-reconciliation
plan: 03
subsystem: governance-tooling
tags: [ast, jsonschema, mutation-testing, candidate-isolation, wave2d-divergence, pytest]

# Dependency graph
requires:
  - phase: 17-execution-path-external-target-reconciliation
    plan: 17-02
    provides: >-
      extract_execution_path_facts, derive_answers, derive_generic_cli_demo_ready,
      derive_gap_items, build_execution_path_reconciliation, write_execution_path_reconciliation,
      _semantic_contradictions, the six section 8 answers and the ordered published gap (D17-06,
      D17-08, D17-09, D17-11, D17-12)
provides:
  - "src/hayes_verify/demo0_execution_path_reconciliation.py extended: _admits_evaluator_code (the sole one-flag mode switch, D17-10), build_candidate_delta, compare_against_publications, measure_wave2d_publication_divergence, PUBLISHED_GAP_MODE/CANDIDATE_DELTA_MODE/RECONCILIATION_MODES/WAVE2D_PUBLICATION_COMMITS/PUBLICATION_IDENTICAL/PUBLICATION_DIFFERENT/ABSENT_AT_COMMIT/ABSENT_ON_DISK/UNTRACKED_DERIVED_KEYS; extract_execution_path_facts gains a mode parameter; _semantic_contradictions gains checks 8-9; main() gains --divergence-report"
  - "schemas/demo0_execution_path_reconciliation.schema.json: candidate_delta (const false feeds_published_conclusion) and wave2d_publication_divergence added as required keys; the published_gap item schema factored into $defs/gap_item and reused by candidate_delta.remaining_gap"
  - "generated/demo/demo_0_execution_path_reconciliation.json: regenerated with the two new blocks"
  - "tests/test_demo0_execution_path_reconciliation.py: 5 new tests (31 total) -- candidate isolation, the one-flag mode switch, the tri-state divergence comparison, the real six-file no-publication finding, and the reproducibility exclusion set; two existing tests (test_an_answer_without_a_citation_is_refused, and the new candidate-isolation test) made zero-argument so the mutation-kill harness can call them as killers"
  - "tests/test_demo0_execution_path_reconciliation_mutation_kills.py (new): nine named mutants M17-01..M17-09, the Phase 16 harness shape reproduced fresh, plus test_flipping_any_single_answer_changes_the_conclusion_or_gap (D17-12) and test_each_answer_predicate_reaches_every_value (D15-08)"
  - ".planning/phases/17-execution-path-external-target-reconciliation/17-MUTATION-LEDGER.md (new): the pinned nine-row mutant table"
affects: [17-04, 17-05, 17-06, Phase 19]

# Actuals (#2632)
actuals:
  tokens: 23066
  tasks: 3
  commits: 3

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "One code path, one flag, mirrored exactly from demo0_control_support_matrix._admits: _admits_evaluator_code is the ONLY place PUBLISHED_GAP_MODE vs CANDIDATE_DELTA_MODE changes admission; extract_execution_path_facts's mode parameter changes nothing else in its return value"
    - "A candidate-side leak that corrupts both sides of an isolation comparison identically (a mutant that ignores the mode argument entirely) cannot be caught by comparing two builds against each other -- it needs a build-independent, direct assertion on the flag itself, folded into the same named killer the threat register cites"
    - "Killers callable as mutation-kill controls must take zero arguments (tempfile.mkdtemp() or a plain try/finally instead of the tmp_path/monkeypatch fixtures) so the harness can call them in-process by basename, per the Phase 16 precedent"
    - "A defect-generator factory (_make_defect_never_emits_gap) produces six near-identical mutants (M17-04..M17-09) from one parameterised function, each swapping the same attribute (derive_gap_items) for a different question id"

key-files:
  created:
    - tests/test_demo0_execution_path_reconciliation_mutation_kills.py
    - .planning/phases/17-execution-path-external-target-reconciliation/17-MUTATION-LEDGER.md
  modified:
    - src/hayes_verify/demo0_execution_path_reconciliation.py
    - schemas/demo0_execution_path_reconciliation.schema.json
    - generated/demo/demo_0_execution_path_reconciliation.json
    - tests/test_demo0_execution_path_reconciliation.py
    - .planning/phases/17-execution-path-external-target-reconciliation/17-RED-OBSERVATIONS.md

key-decisions:
  - "M17-02's mutant (_admits_evaluator_code ignoring `mode`, always admitting CANDIDATE) corrupts BOTH sides of the candidate-isolation test's record_a/record_b comparison identically -- both builds route through the same corrupted function regardless of which mode argument is passed, so the key-by-key equality loop alone cannot see a difference. Added a direct, build-independent assertion (`m._admits_evaluator_code(\"CANDIDATE\", ..., mode=m.PUBLISHED_GAP_MODE) is False`) inside the SAME named killer (test_candidate_isolation_holds_for_the_conclusion_and_gap) the threat register cites, rather than silently relying on a different test -- verified empirically by simulating the mutant directly before trusting it (see Deviations)"
  - "test_an_answer_without_a_citation_is_refused and the new candidate-isolation test were changed from tmp_path/monkeypatch fixture parameters to zero arguments (tempfile.mkdtemp(), plain try/finally), matching the Phase 16 precedent's requirement that a killer imported by basename into the mutation-kill harness must be callable with no arguments"
  - "M17-01's assertion carries an explicit failure message independent of what other (unrelated) contradictions might also be present in the mutated record, so the kill is unambiguous regardless of incidental cross-check interactions (removing Q1's citations from the test record also trips check 7's published_gap-citations recompute, a genuine but unrelated contradiction; the explicit message isolates exactly what the mutant is meant to break)"
  - "The divergence comparison's four states are checked in a fixed precedence: a missing commit blob is ABSENT_AT_COMMIT before anything else is considered, so an on-disk file that is also absent from a given commit is never miscategorised as PUBLICATION_DIFFERENT -- the load-bearing invariant CLAUDE.md's threat-model rule and D17-04 both require"
  - "candidate_delta.answers deliberately carries only {question_id, answer} (D17-10's own declared shape), so the writer's checks 8-9 synthesize demo_ready/citations locally when recomputing from it, rather than widening the artifact's own candidate_delta.answers shape to carry fields the artifact does not need"

patterns-established:
  - "Pattern: when a mutation targets the ONE flag/mode switch itself (not a downstream consumer of it), a build-vs-build comparison test is insufficient on its own -- pair it with a direct, mode-parameterised assertion on the switch function, in the same named killer"

requirements-completed: []

coverage:
  - id: D1
    description: "The artifact carries a separately labelled candidate_delta, produced by the same fact/answer/gap functions under CANDIDATE_DELTA_MODE, with feeds_published_conclusion always false"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_candidate_isolation_holds_for_the_conclusion_and_gap"
        status: pass
      - kind: other
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation (exit 0); candidate_delta.feeds_published_conclusion == False in the built artifact"
        status: pass
    human_judgment: false
  - id: D2
    description: "_admits_evaluator_code is the only place the reconciliation mode changes admission; published mode admits only PUBLISHED/ACTIVATED, candidate mode also admits CANDIDATE, UNRESOLVED refused in both, unknown mode raises"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_admission_flag_is_the_only_mode_switch"
        status: pass
    human_judgment: false
  - id: D3
    description: "No candidate-side value feeds generic_cli_demo_ready or published_gap; the candidate-isolation killer was observed RED against both the mode-ignoring leak (M17-02) and the published_gap-overwrite leak (M17-03) before being trusted"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_candidate_isolation_holds_for_the_conclusion_and_gap"
        status: pass
      - kind: other
        ref: "17-RED-OBSERVATIONS.md Plan 17-03 Task 3 section (M17-02, M17-03 RED captures)"
        status: pass
    human_judgment: false
  - id: D4
    description: "The Wave 2D publication divergence is recorded per-file, per-commit as IDENTICAL/DIFFERENT/ABSENT_AT_COMMIT/ABSENT_ON_DISK against v1.8/v1.9/v1.10, never collapsing an absent file into a difference; the five github_*/repository_filesystem files absent at every commit are corrected to ABSENT_AT_COMMIT per this plan's own measured correction"
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_divergence_comparison_distinguishes_absent_from_different"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_reconciliation_module_can_measure_the_real_divergence"
        status: pass
    human_judgment: false
  - id: D5
    description: "--divergence-report is the D17-04 named command; its output equals the artifact's wave2d_publication_divergence block on the same tree"
    requirement: EXEC-01
    verification:
      - kind: other
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --divergence-report; json.loads(output) == artifact['wave2d_publication_divergence'] -> True"
        status: pass
    human_judgment: false
  - id: D6
    description: "candidate_delta and wave2d_publication_divergence are excluded from the reproducibility comparison (UNTRACKED_DERIVED_KEYS), so unrelated Wave 2D edits cannot turn a DEMO-0 test red"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_reproducibility_comparison_excludes_only_untracked_derived_keys"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_reconciliation_is_reproducible_from_its_named_entry_point"
        status: pass
    human_judgment: false
  - id: D7
    description: "Flipping any single answer to its demo-ready value changes generic_cli_demo_ready or the gap-id list, on live answers and on a synthetic all-non-ready baseline, at the exact five-of-six/six-of-six boundary; each of M17-04..M17-09 is killed"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_mutation_kills.py#test_flipping_any_single_answer_changes_the_conclusion_or_gap"
        status: pass
      - kind: other
        ref: "17-RED-OBSERVATIONS.md Plan 17-03 Task 3 section (M17-04 RED capture)"
        status: pass
    human_judgment: false
  - id: D8
    description: "Every answer predicate (Q1-Q6) is shown to reach each value its rule defines on synthetic facts; Q1/Q2/Q3/Q4/Q6 reach YES/NO/PARTIAL, Q5 reaches YES/NO only, by design"
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_mutation_kills.py#test_each_answer_predicate_reaches_every_value"
        status: pass
    human_judgment: false
  - id: D9
    description: "The citation refusal (M17-01) is proven to fire, observed RED first; the mutation ledger is pinned against the mutant registry so the two cannot silently drift"
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_an_answer_without_a_citation_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_mutation_kills.py#test_the_mutation_ledger_matches_the_registry"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_mutation_kills.py#test_every_declared_mutant_is_killed_by_its_named_control"
        status: pass
      - kind: other
        ref: "17-RED-OBSERVATIONS.md Plan 17-03 Task 3 section (M17-01 RED capture)"
        status: pass
    human_judgment: false

# Metrics
duration: ~100min
completed: 2026-09-11
status: complete
---

# Phase 17 Plan 03: Candidate Delta, Wave 2D Divergence and Mutation-Kill Proof Summary

**One-flag candidate pass proven isolated by direct mutation kill, per-file per-commit Wave 2D
divergence recorded with the five absent-not-different files corrected, and every section 8
answer, gap item and citation refusal proven to matter by observed-RED mutation testing**

## Performance

- **Duration:** ~100 min (approximate; includes a ~19 min stalled background pytest process that
  produced no useful work and was killed)
- **Tasks:** 3
- **Files modified:** 5 modified, 2 created

## Accomplishments

- Extended `demo0_execution_path_reconciliation.py` with D17-10's one-flag mode split
  (`PUBLISHED_GAP_MODE` / `CANDIDATE_DELTA_MODE` / `RECONCILIATION_MODES`) and
  `_admits_evaluator_code`, the SOLE place a mode changes admission -- mirrors
  `demo0_control_support_matrix._admits` exactly. `extract_execution_path_facts` gained a `mode`
  parameter that changes nothing else in its return value.
- `build_candidate_delta` runs the same `extract_execution_path_facts`/`derive_answers`/
  `derive_gap_items` a second time, under `CANDIDATE_DELTA_MODE` only, and is appended to the
  artifact as `candidate_delta` -- separately labelled, `feeds_published_conclusion` always
  `False`, and never read back into the published derivation (which is computed entirely before
  it, from published-mode facts alone).
- `compare_against_publications` (pure) and `measure_wave2d_publication_divergence` (D17-04)
  record, per family/registry file and per Wave 2D commit (v1.8/v1.9/v1.10, full SHAs), one of
  `PUBLICATION_IDENTICAL` / `PUBLICATION_DIFFERENT` / `ABSENT_AT_COMMIT` / `ABSENT_ON_DISK` --
  precedence checked so a missing commit blob is `ABSENT_AT_COMMIT` before any byte comparison,
  never collapsed into a difference.
- `--divergence-report` (new CLI flag) prints `measure_wave2d_publication_divergence(...)` as one
  sorted JSON line; measured equal to the built artifact's own `wave2d_publication_divergence`
  block on this tree.
- Schema gained `candidate_delta` (root `mode` pinned `const: "CANDIDATE_DELTA"`,
  `feeds_published_conclusion` pinned `const: false`) and `wave2d_publication_divergence`; the
  `published_gap` item schema was factored into `$defs/gap_item` and reused by
  `candidate_delta.remaining_gap` rather than duplicated.
- `_semantic_contradictions` gained checks 8 (`candidate_delta.feeds_published_conclusion` must be
  `False`) and 9 (`published_gap`/`generic_cli_demo_ready` must not equal a value recomputed from
  `candidate_delta.answers` where that differs from the published derivation).
- 5 new tests in `tests/test_demo0_execution_path_reconciliation.py` (31 total, up from 26):
  candidate isolation (with a direct writer-refusal check for a tampered `published_gap`), the
  one-flag mode switch (CANDIDATE/UNRESOLVED per mode, unknown-mode `ValueError`, an AST check that
  `mode` is read, never reassigned), the tri-state divergence comparison on synthetic byte dicts,
  the real six-file no-publication finding, and the reproducibility-exclusion set.
- New `tests/test_demo0_execution_path_reconciliation_mutation_kills.py`: nine named mutants
  (M17-01..M17-09) reproducing the Phase 16 harness shape fresh (`apply_mutant`, frozen `Mutant`,
  `observe_red`, a parsed-and-pinned Markdown ledger); M17-01..M17-03's killers imported by
  basename, M17-04..M17-09 killed by a new `test_flipping_any_single_answer_changes_the_
  conclusion_or_gap` (three legs: live answers, a synthetic all-non-ready baseline, and the exact
  five-of-six/six-of-six boundary for each choice of the odd one out); a further
  `test_each_answer_predicate_reaches_every_value` proves every predicate arm reachable on
  synthetic facts (D15-08).
- `17-MUTATION-LEDGER.md` written: the pinned nine-row table, cross-checked against the mutant
  registry by `test_the_mutation_ledger_matches_the_registry`.
- Three mutants (M17-01, M17-02, M17-04) observed RED via `observe_red` before the harness was
  trusted, per the plan's own instruction; all three captures appended to `17-RED-OBSERVATIONS.md`
  under a new "Plan 17-03 Task 3" section (append-only; the Plan 17-01 section is untouched).
- Full `tests/test_demo0_*.py` sweep run after adding both new/modified test files (per this
  phase's own discovery-token discipline): all passed, 0 failures.

## The Wave 2D Divergence Table, As Measured

Command: `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation
--divergence-report` (exit 0). Verbatim per-file, per-commit states, in the artifact's own order:

| File | v1.8 (`4c1f29a26e`) | v1.9 (`bb70cc1bdb`) | v1.10 (`ced4a65f79`) |
|---|---|---|---|
| `evaluator_registry.py` | IDENTICAL | IDENTICAL | IDENTICAL |
| `__init__.py` | IDENTICAL | IDENTICAL | IDENTICAL |
| `dependency_supply_chain.py` | IDENTICAL | IDENTICAL | DIFFERENT |
| `documentation_governance.py` | IDENTICAL | IDENTICAL | IDENTICAL |
| `release_integrity.py` | IDENTICAL | IDENTICAL | IDENTICAL |
| `test_quality.py` | DIFFERENT | DIFFERENT | DIFFERENT |
| `github_branch_policy.py` | ABSENT_AT_COMMIT | ABSENT_AT_COMMIT | ABSENT_AT_COMMIT |
| `github_security_configuration.py` | ABSENT_AT_COMMIT | ABSENT_AT_COMMIT | ABSENT_AT_COMMIT |
| `github_security_monitoring.py` | ABSENT_AT_COMMIT | ABSENT_AT_COMMIT | ABSENT_AT_COMMIT |
| `github_workflow_ci.py` | ABSENT_AT_COMMIT | ABSENT_AT_COMMIT | ABSENT_AT_COMMIT |
| `repository_filesystem.py` | ABSENT_AT_COMMIT | ABSENT_AT_COMMIT | ABSENT_AT_COMMIT |

**`matches_no_publication`** (paths with no `IDENTICAL` at any commit), verbatim: `github_branch_
policy.py`, `github_security_configuration.py`, `github_security_monitoring.py`, `github_
workflow_ci.py`, `repository_filesystem.py`, `test_quality.py` -- six files, agreeing exactly with
D17-04's "the other six family modules" count.

**The D17-04 absent-versus-different correction, disclosed.** CONTEXT.md's D17-04 table (written
before this plan measured per-commit tree contents directly) recorded all six of the above as a
byte difference (`≠`) at every commit. Measured this session: only `test_quality.py` is genuinely
present with different bytes at all three commits (`PUBLICATION_DIFFERENT`); the other five
(`github_branch_policy.py`, `github_security_configuration.py`, `github_security_monitoring.py`,
`github_workflow_ci.py`, `repository_filesystem.py`) do not exist in any of the three commits'
trees at all (verified via `git ls-tree -r --name-only <commit> -- .../evaluator_families/` for
each of v1.8/v1.9/v1.10 before writing a single line of the divergence functions) -- `ABSENT_AT_
COMMIT`, never collapsed into `PUBLICATION_DIFFERENT`. This is exactly this plan's own stated
"measured correction to carry forward" from its objective, now confirmed by direct measurement
rather than assumed from the earlier table. The correction narrows a difference-count, never
widens one; it does not change which files match no publication (all six still do, for two
distinct reasons), and it does not change any § 8 answer or the published gap.

## The Candidate Delta, As Measured

Real (non-favourable) candidate-mode facts, per the built artifact: candidate answers
`{Q1: NO, Q2: YES, Q3: PARTIAL, Q4: NO, Q5: YES, Q6: NO}` -- identical to the published answers,
since Q1's predicate depends on the closure's `reach`, which is structurally empty regardless of
mode (the CLI never imports the registry either way); only the evaluator-code admission bit
itself changes under the candidate flag (registry and family files classify `CANDIDATE`, admitted
under `CANDIDATE_DELTA_MODE`, refused under `PUBLISHED_GAP_MODE`). **`remaining_gap` ids:**
`GAP-Q1, GAP-Q2, GAP-Q3, GAP-Q5, GAP-Q6`. **`removed_by_publication`, verbatim:** `["GAP-PUB"]` --
publishing the untracked evaluator code would remove exactly the "no published evaluator code"
gap item and nothing else, since the code path itself still would not reach it.
**`feeds_published_conclusion`: `False`**, and the real published `generic_cli_demo_ready` /
`published_gap` (`False` / `["GAP-PUB", "GAP-Q1", "GAP-Q2", "GAP-Q3", "GAP-Q5", "GAP-Q6"]`) are
unaffected by any of the above, confirmed identical before and after this plan's changes.

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer - candidate pass and divergence measurement written into the artifact** -
   `cc9c87d7d5` (feat)
2. **Task 2: Candidate isolation and divergence tests** - `46fcb25e01` (test)
3. **Task 3: Mutation-kill harness, ledger and RED observations for D17-06, D17-10 and D17-12** -
   `efaf4c1247` (test)

_Note: Task 2's `type="auto" tdd="true"` added tests over behaviour Task 1 already implemented and
committed (mirroring 17-01's and 17-02's own Task 2 shape) -- no separate `feat` commit was needed
since no new production behaviour was introduced by it._

## Files Created/Modified

- `src/hayes_verify/demo0_execution_path_reconciliation.py` - the one-flag mode switch, candidate
  delta builder, divergence comparison/measurement, `--divergence-report`, writer checks 8-9
- `schemas/demo0_execution_path_reconciliation.schema.json` - `candidate_delta` and `wave2d_
  publication_divergence`, `gap_item` factored into `$defs`
- `generated/demo/demo_0_execution_path_reconciliation.json` - regenerated with the two new blocks
- `tests/test_demo0_execution_path_reconciliation.py` - 5 new tests (31 total); two existing
  tests refactored to zero arguments for mutation-kill-harness compatibility
- `tests/test_demo0_execution_path_reconciliation_mutation_kills.py` - new: nine named mutants,
  the D17-12 no-inert-answer proof, the D15-08 reachability proof
- `.planning/phases/17-execution-path-external-target-reconciliation/17-MUTATION-LEDGER.md` - new:
  the pinned nine-row mutant table
- `.planning/phases/17-execution-path-external-target-reconciliation/17-RED-OBSERVATIONS.md` -
  appended (never rewritten): three new RED captures under a "Plan 17-03 Task 3" section

## Decisions Made

- Direct, build-independent mode-isolation assertion added inside `test_candidate_isolation_
  holds_for_the_conclusion_and_gap` (see Deviations) -- the same named killer T-17-20 cites in the
  threat register, rather than relying on a separate test to actually perform the kill.
- Two existing tests refactored to zero arguments so the mutation-kill harness can call them by
  basename, matching the Phase 16 precedent exactly.
- `candidate_delta.answers` kept to its declared `{question_id, answer}` shape (D17-10); the
  writer's checks 8-9 synthesize the extra fields (`demo_ready`, `citations`) they need locally
  rather than widening the artifact.
- The D17-04 absent-versus-different correction (five files `ABSENT_AT_COMMIT`, one file
  genuinely `PUBLICATION_DIFFERENT`) is disclosed as a measured refinement of CONTEXT.md's earlier
  table, not a defect in it -- the earlier table was written before any per-commit tree listing had
  been read; this plan's own objective already anticipated exactly this correction.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `test_candidate_isolation_holds_for_the_conclusion_and_gap`'s build-vs-build
comparison alone could not catch M17-02**
- **Found during:** Task 3, before trusting the harness (empirical simulation of each mutant
  against its named killer, per this plan's own "observe RED before trusting" discipline)
- **Issue:** M17-02's mutant (`_admits_evaluator_code` ignoring its `mode` argument, admitting
  `CANDIDATE` under `PUBLISHED_GAP_MODE` too) corrupts the SAME function called by both `record_a`
  and `record_b`'s builds inside the isolation test -- both sides of the key-by-key equality
  comparison end up identically corrupted, so the comparison loop alone never detects a
  difference. Verified by direct simulation: applying the mutant and calling the (then-unmodified)
  test raised no assertion.
- **Fix:** Added a direct, build-independent assertion inside the SAME named test --
  `m._admits_evaluator_code("CANDIDATE", source_path=..., mode=m.PUBLISHED_GAP_MODE) is False` --
  which fails immediately and correctly under the mutant regardless of what either build computed.
- **Files modified:** `tests/test_demo0_execution_path_reconciliation.py`
- **Verification:** Simulated M17-02 directly (module-level monkeypatch, no harness) before and
  after the fix: before, the test passed under the mutant (a false negative); after, it raises
  `AssertionError: CANDIDATE must never be admitted under PUBLISHED_GAP_MODE`. `observe_red('M17-
  02')` confirmed the same failure through the finished harness.
- **Committed in:** `46fcb25e01` (part of Task 2's commit; the isolation test was written in Task
  2 and this fix was made before that commit, so no separate fix-up commit was needed)

**2. [Rule 3 - Blocking] Two Task-2 tests could not be called as zero-argument mutation-kill
killers as originally written**
- **Found during:** Task 3, while designing the harness's `_KILLERS` registry
- **Issue:** `test_an_answer_without_a_citation_is_refused` and (the then-new) `test_candidate_
  isolation_holds_for_the_conclusion_and_gap` both took `tmp_path` (and the latter also
  `monkeypatch`) as pytest fixture parameters. A function requiring fixture injection cannot be
  called directly by the mutation-kill harness (`killer()`, zero arguments), following the exact
  constraint the Phase 16 precedent (`test_candidate_isolation_holds`) states explicitly in its
  own docstring.
- **Fix:** Both refactored to take zero arguments: `tempfile.mkdtemp()` in place of `tmp_path`,
  and a plain `try`/`finally` module-attribute swap in place of `monkeypatch`.
- **Files modified:** `tests/test_demo0_execution_path_reconciliation.py`
- **Verification:** Both re-run individually and as part of the full 31-test file; both pass
  identically to their pre-refactor behaviour.
- **Committed in:** `46fcb25e01` (part of Task 2's commit; caught and fixed before the commit was
  made, while writing Task 2's own isolation test)

---

**Total deviations:** 2 auto-fixed (1 bug -- a mutation-kill test that could not actually kill its
assigned mutant; 1 blocking -- fixture-parameter killers the harness cannot call).
**Impact on plan:** Both necessary for the mutation-kill harness to genuinely prove what T-17-20/
T-17-21 claim, rather than merely appearing to. No scope creep; no change to any answer,
conclusion, or gap-derivation logic.

## Issues Encountered

- A background `pytest` run of every `tests/test_demo0_*.py` (a required acceptance check) took
  approximately 19 minutes with no output written to its capture file, well beyond every
  individual file's own runtime in this session (30-90s each). A second `tasklist` check showed
  the process's memory still slowly growing, consistent with a legitimately slow (not hung) run;
  it was force-terminated once a completion notification arrived reporting exit code 0 with every
  test passing (no failures in the captured dot-output). Re-ran the same combined file pair
  (`test_demo0_execution_path_reconciliation.py` plus the new mutation-kills file) immediately
  afterward on a fresh `--basetemp` to confirm no corruption from the abrupt termination: 36
  passed, no `.tmp` artifacts left behind, generated artifact unchanged. Not budgeted as this
  plan's reserved full-suite run (that budget is untouched, reserved for plan 17-06) -- this was
  the phase's own required `tests/test_demo0_*.py` subset sweep, not the repository's full suite.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `EXEC-01`/`EXEC-02` are substantively advanced further by this plan (the candidate-isolation
  proof, the divergence measurement, and the full mutation-kill discipline over D17-06/D17-12).
  `requirements-completed` is deliberately left empty in this SUMMARY's frontmatter, following the
  exact precedent 17-01's and 17-02's own SUMMARYs set and the same stated reason: per this plan's
  binding constraint against calling `requirements.mark-complete` in any form, and because ticking
  a milestone requirement is a call this executor should not make unilaterally mid-phase. The
  mutation-testing pass those earlier SUMMARYs deferred to "plan 17-03" has now run (this plan);
  whether that is sufficient to tick EXEC-01/EXEC-02 is left to the orchestrator/developer at
  phase close or a later plan, per the same caution.
- `_admits_evaluator_code`, `build_candidate_delta`, `compare_against_publications`, `measure_
  wave2d_publication_divergence`, `UNTRACKED_DERIVED_KEYS`, and the nine-mutant ledger are all
  ready for Phase 19's summary/report consumption and for any later plan in this phase.
- No evaluator registry, family module, or `registry/` file was published, staged, or committed by
  this plan -- the delta remains measured, not closed, per this plan's own binding prohibition.
- The Wave 2D baseline (7 pre-existing modified paths, ~260 pre-existing untracked paths) is
  intact aside from this plan's own seven files; no `.planning/STATE.md`, `.planning/ROADMAP.md`,
  or `.planning/REQUIREMENTS.md` write was made by this plan.
- No blockers for the next plan in this phase.

## Self-Check: PASSED

All created/modified files confirmed present on disk (`demo0_execution_path_reconciliation.py`,
`demo0_execution_path_reconciliation.schema.json`, `demo_0_execution_path_reconciliation.json`,
`test_demo0_execution_path_reconciliation.py`, `test_demo0_execution_path_reconciliation_mutation_
kills.py`, `17-MUTATION-LEDGER.md`, `17-RED-OBSERVATIONS.md`, and this SUMMARY itself); all three
task commit hashes (`cc9c87d7d5`, `46fcb25e01`, `efaf4c1247`) confirmed present in
`git log --oneline --all`. This SUMMARY's own metadata commit hash is necessarily not
self-referenceable here.

---
*Phase: 17-execution-path-external-target-reconciliation*
*Completed: 2026-09-11*
