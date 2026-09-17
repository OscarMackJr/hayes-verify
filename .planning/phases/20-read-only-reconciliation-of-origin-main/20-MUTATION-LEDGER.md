# Phase 20 Plan 02 Mutation Ledger

Pinned by
`tests/test_demo1a_reconciliation_mutation_kills.py::test_the_mutation_ledger_matches_the_registry`,
which parses this table and asserts it cannot drift from that file's own `_MUTANTS` registry. Do not
edit one without the other.

Sixteen mutants are declared here. **Eleven are kills** (`M20-06`..`M20-16`) and **five are table
pins** (`M20-01`..`M20-05`) -- the split is asserted by
`tests/test_demo1a_reconciliation_mutation_kills.py::test_the_declared_mutant_kinds_are_the_pinned_split`,
which pins both id tuples and both counts (5 and 11) against the registry's own `kind` field. "Sixteen
mutants" and "eleven kills" are both true; they are not the same count, and this ledger states both.

`M20-01`..`M20-05` are `kind` `input`: the five named cells of the final-state predicate. Nothing is
swapped for them -- the killer returns the observed `<final_state>/<precedence_arm>` and the test
asserts it equals the declared expectation. They pin the table; the eleven below prove it is
actually consulted.

`M20-06`..`M20-16` are `kind` `function` or `constant`: each swaps a real attribute of
`hayes_verify.demo1a_reconciliation` via `apply_constant_mutant`, restored in a `finally`. The named
killer must pass unmutated and raise `AssertionError` containing the message substring under the
mutation.

**Correction, 2026-09-16 (plan 20-16 Task 1, under D20-19).** `20-SECURITY.md`'s code reviewer and
security auditor each independently reported that the register's T-20-13 row read "every declared
mutant is killed" over all sixteen, when five of them swap nothing and pin a table cell instead. The
distinction was already stated in prose above (the two paragraphs before this one, present since
plan 20-02); nothing asserted it as a count until this correction added
`test_the_declared_mutant_kinds_are_the_pinned_split` and the two sentences above it. The repair is
to the wording and to the new assertion -- no mutant was added, removed, or edited, and
`_MUTANTS` and this table are otherwise byte-identical to plan 20-02's commit.

| id | kind | target | mutation | killer | message substring |
|----|------|--------|----------|--------|--------------------|
| M20-01 | `input` | `derive_final_state` | `cell (reuse, blocked)` | `killer_cell_reuse_blocked` | `blocked-pending-authority/AUTHORITY_OVERRIDE` |
| M20-02 | `input` | `derive_final_state` | `cell (adapt, blocked)` | `killer_cell_adapt_blocked` | `blocked-pending-authority/AUTHORITY_OVERRIDE` |
| M20-03 | `input` | `derive_final_state` | `cell (reference-only, blocked)` | `killer_cell_reference_only_blocked` | `reference-only/TECHNICAL_STATE_STANDS` |
| M20-04 | `input` | `derive_final_state` | `cell (not-relevant, blocked)` | `killer_cell_not_relevant_blocked` | `not-relevant/TECHNICAL_STATE_STANDS` |
| M20-05 | `input` | `derive_final_state` | `cell (reuse, not blocked)` | `killer_cell_reuse_unblocked` | `reuse/TECHNICAL_STATE_STANDS` |
| M20-06 | `function` | `derive_final_state` | `authority_blocked discarded before the real predicate runs` | `killer_override_outranks_reuse_and_adapt` | `AUTHORITY_OVERRIDE` |
| M20-07 | `function` | `derive_final_state` | `the override also applied to reference-only and not-relevant` | `killer_reference_and_not_relevant_survive` | `TECHNICAL_STATE_STANDS` |
| M20-08 | `function` | `derive_authority_basis` | `NONE_BY_RULE returned for every path` | `killer_authority_basis_counts` | `authority_basis_counts` |
| M20-09 | `constant` | `REGISTRY_STATUS_FIELDS` | `reduced to ('status',), dropping registry_state and candidate_state` | `killer_authority_basis_counts` | `authority_basis_counts` |
| M20-10 | `constant` | `CANDIDATE_MARKERS` | `reduced to ('DRAFT',), dropping CANDIDATE` | `killer_authority_basis_counts` | `authority_basis_counts` |
| M20-11 | `function` | `normalise_line_endings` | `replaced by the identity function (the D20-17 raw-byte hazard)` | `killer_presence_counts` | `presence_class_counts` |
| M20-12 | `function` | `derive_group` | `the default group returned for every path` | `killer_group_counts` | `group_counts` |
| M20-13 | `function` | `_semantic_contradictions` | `forced to always return [] (no contradiction is ever reported)` | `killer_writer_refuses_predicate_disagreement` | `DID NOT RAISE` |
| M20-14 | `function` | `judgement_consistency_refusals` | `forced to always return [] (no reuse judgement is ever contradicted)` | `killer_first_party_reuse_refused` | `REUSE_REQUIRES_IMPORT_REWRITE` |
| M20-15 | `function` | `derive_authority_blocked` | `the judgement's declared dependency ignored; only the basis consulted` | `killer_judged_dependency_blocks` | `blocked-pending-authority` |
| M20-16 | `function` | `derive_authority_blocked` | `the derived basis ignored; only the judgement's declared dependency consulted` | `killer_rule_blocks_whatever_status` | `blocked-pending-authority` |

## What each mutant simulates

- **M20-01..M20-05** (D20-05): the five named cells of the precedence table. `reuse` and `adapt`
  become `blocked-pending-authority` under `AUTHORITY_OVERRIDE` when blocked; `reference-only` and
  `not-relevant` stay themselves under `TECHNICAL_STATE_STANDS` whether blocked or not; `reuse`
  unblocked stays `reuse`. The remaining three of the eight cells are pinned by
  `tests/test_demo1a_reconciliation.py::test_the_authority_override_outranks_reuse_and_adapt` and
  `::test_blocked_authority_never_hides_reference_only_or_not_relevant`.
- **M20-06**: a defect where the authority input is never actually consulted -- an artifact nobody
  may lawfully use would keep a favourable technical state.
- **M20-07**: the opposite defect -- over-blocking. A blocked authority record could no longer be
  kept as a design reference, which D20-05 explicitly preserves.
- **M20-08**: a defect where no path rule fires at all, so nothing is rule-blocked.
- **M20-09**: a defect where only a registry's `status` field is read, so a registry declaring its
  candidacy in `registry_state` or `candidate_state` is missed.
- **M20-10**: a defect where only `DRAFT` marks a candidate registry, so a `CANDIDATE_FROZEN` or
  `CANDIDATE_RECONCILED` registry is missed.
- **M20-11** (D20-17, T-20-20): the developer's normalisation ruling silently removed. This is the
  live hazard, not a hypothetical one: `core.autocrlf=true` with no `.gitattributes` on this branch
  means a byte-identical untracked twin sits on disk with CRLF endings.
- **M20-12**: a defect where every path falls through to the default group, so RECON-01's five named
  groups would be empty.
- **M20-13**: a defect where the writer's own consistency checks report nothing -- including the
  citation resolution they carry.
- **M20-14** (D20-04, D20-11, T-20-17): a defect where a `reuse` judgement is never contradicted by
  its origin blob's imports, so a success-shaped `reuse` of import-bearing code would stand.
- **M20-15**: a defect where a judgement's own declared dependency on unheld authority is ignored.
- **M20-16**: a defect where the path rule is ignored, leaving origin/main's self-described status
  text as the only thing that could decide an authority record -- which is exactly what D20-05
  forbids.

## Observed RED

Each line below was produced by running the mutant's killer under the mutation **without catching**,
once per mutant, with the bound interpreter (T-1-28). `M20-01`..`M20-05` are table pins with nothing
to swap and so have no RED line of their own.

Command shape, run once per id:

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo1a_reconciliation_mutation_kills as k; k.observe_red('M20-NN')"; echo "EXIT=$?"
```

Every one of the eleven reported `EXIT=1`.

**M20-06**

```
AssertionError: AUTHORITY_OVERRIDE expected for blocked reuse, observed {'final_state': 'reuse', 'precedence_arm': 'TECHNICAL_STATE_STANDS'}
```

**M20-07**

```
AssertionError: TECHNICAL_STATE_STANDS expected for blocked reference-only, observed {'final_state': 'blocked-pending-authority', 'precedence_arm': 'AUTHORITY_OVERRIDE'}
```

**M20-08**

```
AssertionError: authority_basis_counts expected {'AUTHORITY_CANDIDATE_RECORD': 14, 'ORIGIN_MAIN_AUTHORITY_RECORD': 5, 'BINDING_RECORD': 2, 'ORIGIN_MAIN_CERTIFICATION': 11, 'CANDIDATE_OR_DRAFT_REGISTRY': 10, 'NONE_BY_RULE': 247}, observed {'AUTHORITY_CANDIDATE_RECORD': 0, 'ORIGIN_MAIN_AUTHORITY_RECORD': 0, 'BINDING_RECORD': 0, 'ORIGIN_MAIN_CERTIFICATION': 0, 'CANDIDATE_OR_DRAFT_REGISTRY': 0, 'NONE_BY_RULE': 289}
```

**M20-09** -- the ten candidate/draft registry rows fall to seven, exactly as the plan predicted.

```
AssertionError: authority_basis_counts expected {'AUTHORITY_CANDIDATE_RECORD': 14, 'ORIGIN_MAIN_AUTHORITY_RECORD': 5, 'BINDING_RECORD': 2, 'ORIGIN_MAIN_CERTIFICATION': 11, 'CANDIDATE_OR_DRAFT_REGISTRY': 10, 'NONE_BY_RULE': 247}, observed {'AUTHORITY_CANDIDATE_RECORD': 14, 'ORIGIN_MAIN_AUTHORITY_RECORD': 5, 'BINDING_RECORD': 2, 'ORIGIN_MAIN_CERTIFICATION': 11, 'CANDIDATE_OR_DRAFT_REGISTRY': 7, 'NONE_BY_RULE': 250}
```

**M20-10** -- the ten fall to two, exactly as the plan predicted.

```
AssertionError: authority_basis_counts expected {'AUTHORITY_CANDIDATE_RECORD': 14, 'ORIGIN_MAIN_AUTHORITY_RECORD': 5, 'BINDING_RECORD': 2, 'ORIGIN_MAIN_CERTIFICATION': 11, 'CANDIDATE_OR_DRAFT_REGISTRY': 10, 'NONE_BY_RULE': 247}, observed {'AUTHORITY_CANDIDATE_RECORD': 14, 'ORIGIN_MAIN_AUTHORITY_RECORD': 5, 'BINDING_RECORD': 2, 'ORIGIN_MAIN_CERTIFICATION': 11, 'CANDIDATE_OR_DRAFT_REGISTRY': 2, 'NONE_BY_RULE': 255}
```

**M20-11** -- the D20-17 hazard, reproduced exactly: `UNTRACKED_SAME`/`UNTRACKED_DIFF` moves from
38/10 to 14/34, mislabelling 24 of the 48 untracked collision rows.

```
AssertionError: presence_class_counts expected {'ABSENT': 219, 'TRACKED_DIFF': 19, 'TRACKED_SAME': 3, 'UNTRACKED_SAME': 38, 'UNTRACKED_DIFF': 10}, observed {'ABSENT': 219, 'TRACKED_DIFF': 19, 'TRACKED_SAME': 3, 'UNTRACKED_SAME': 14, 'UNTRACKED_DIFF': 34}
```

**M20-12**

```
AssertionError: group_counts expected {'onboarding-module': 11, 'onboarding-test-or-schema': 22, 'evaluator-registry-or-family': 30, 'aa4-live-evaluator': 2, 'aa4-authority-record': 36, 'generated-output': 125, 'script': 29, 'other': 34}, observed {'onboarding-module': 0, 'onboarding-test-or-schema': 0, 'evaluator-registry-or-family': 0, 'aa4-live-evaluator': 0, 'aa4-authority-record': 0, 'generated-output': 0, 'script': 0, 'other': 289}
```

**M20-13**

```
AssertionError: the writer accepted a final state that disagrees with the predicate: DID NOT RAISE
```

**M20-14**

```
AssertionError: a reuse judgement of a first-party-importing origin blob built without REUSE_REQUIRES_IMPORT_REWRITE
```

**M20-15**

```
AssertionError: a judgement declaring a dependency on unheld authority must block: expected blocked-pending-authority, observed 'reuse'
```

**M20-16**

```
AssertionError: every contracts/authorities/ path is blocked whatever its own status text reads: expected blocked-pending-authority, observed 'reuse'
```

## A standing condition on the three counts killers

`killer_presence_counts`, `killer_group_counts` and `killer_authority_basis_counts` measure the
**live** working tree. 48 population paths have untracked Wave 2D twins on disk, and an unrelated
edit to any of them moves a row between `UNTRACKED_SAME` and `UNTRACKED_DIFF` and turns M20-11's
killer red without any mutation. That red is correct -- it says the dated measurement no longer
describes the tree it was taken against. The response is a dated supersession record, never a silent
re-pin of these literals.
