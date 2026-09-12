# Phase 17 Mutation Ledger

Pinned by `tests/test_demo0_execution_path_reconciliation_mutation_kills.py::
test_the_mutation_ledger_matches_the_registry`, which parses this table and asserts it cannot
drift from that file's own `_MUTANTS` registry. Do not edit one without the other.

| id | kind | attribute | killer | message substring |
|----|------|-----------|--------|--------------------|
| M17-01 | `code` | `_semantic_contradictions` | `test_an_answer_without_a_citation_is_refused` | `citation-missing contradiction not raised` |
| M17-02 | `code` | `_admits_evaluator_code` | `test_candidate_isolation_holds_for_the_conclusion_and_gap` | `CANDIDATE must never be admitted under PUBLISHED_GAP_MODE` |
| M17-03 | `code` | `build_execution_path_reconciliation` | `test_candidate_isolation_holds_for_the_conclusion_and_gap` | `published_gap` |
| M17-04 | `code` | `derive_gap_items` | `test_flipping_any_single_answer_changes_the_conclusion_or_gap` | `Q1` |
| M17-05 | `code` | `derive_gap_items` | `test_flipping_any_single_answer_changes_the_conclusion_or_gap` | `Q2` |
| M17-06 | `code` | `derive_gap_items` | `test_flipping_any_single_answer_changes_the_conclusion_or_gap` | `Q3` |
| M17-07 | `code` | `derive_gap_items` | `test_flipping_any_single_answer_changes_the_conclusion_or_gap` | `Q4` |
| M17-08 | `code` | `derive_gap_items` | `test_flipping_any_single_answer_changes_the_conclusion_or_gap` | `Q5` |
| M17-09 | `code` | `derive_gap_items` | `test_flipping_any_single_answer_changes_the_conclusion_or_gap` | `Q6` |

## What each mutant simulates

- **M17-01** (D17-06): `_semantic_contradictions` with its citation-completeness/pattern check
  (checks 2-3) dropped -- an uncited or falsely-cited answer would otherwise slip past the
  writer's semantic guard undetected.
- **M17-02** (D17-10, T-17-20): `_admits_evaluator_code` ignoring its `mode` argument entirely,
  admitting `CANDIDATE` even under `PUBLISHED_GAP_MODE` -- the one-flag isolation collapsing into
  a single, always-permissive admission rule.
- **M17-03** (D17-10, T-17-20): `build_execution_path_reconciliation` wrapped so the record it
  returns has `published_gap` overwritten with its own `candidate_delta.remaining_gap` -- the
  candidate pass leaking directly into the published field.
- **M17-04..M17-09** (D17-12, T-17-21): `derive_gap_items` replaced, one mutant per question
  (Q1..Q6), by a defect that silently drops that question's `GAP-Qk` item from the returned list
  regardless of the corresponding answer -- making that one answer inert to the published gap.

Mutants M17-01, M17-02 and M17-04 were each observed RED (their `AssertionError` propagating
uncaught, via `observe_red`) before being trusted as killers -- see `17-RED-OBSERVATIONS.md`.
