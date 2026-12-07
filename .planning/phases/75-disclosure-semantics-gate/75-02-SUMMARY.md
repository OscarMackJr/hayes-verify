---
phase: 75-disclosure-semantics-gate
plan: 02
subsystem: planning-records / governance tests
tags: [D5SEM-01, semantics-draft, completeness, shards]
requires:
  - hayes_verify.demo3_control_evaluators (outcome tokens, gate code tuples, RECORDED_REASONS, Gate-4 constants)
  - hayes_verify.run_service_terminal (STATE_OF_CODE, stopped_at tuples, ACCOUNTING_STATES, patterns)
  - hayes_verify.run_service_lifecycle.FINAL_STATES
  - docs/demo3/EVALUATOR_OUTPUT.schema.json
provides:
  - 75-DRAFT-semantics-table.json (agent draft, 68 rows, X01-X08) and its generated Markdown
  - tests/test_demo5_semantics_draft.py (vocabulary enumeration, completeness, phantom, well-formedness, renderer, negative controls)
affects:
  - tests/suite_shards.json (shard-1)
  - tests/suite_estimates.json
tech-stack:
  added: []
  patterns: [pure *_problems functions over in-memory plants, SimpleNamespace module copies, JSON source with generated Markdown]
key-files:
  created:
    - .planning/phases/75-disclosure-semantics-gate/75-DRAFT-semantics-table.json
    - .planning/phases/75-disclosure-semantics-gate/75-DRAFT-semantics-table.md
    - tests/test_demo5_semantics_draft.py
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions: []
metrics:
  completed: 2026-12-06
  tasks: 2
  files: 5
---

# Phase 75 Plan 02: drafted semantics table Summary

This plan adds the agent draft of the DEMO-5 semantics table for the Phase 75 checkpoint: 68 rows keyed by
(field, value, qualifier) in clusters C1-C9 and UNCONTESTED, plus eight excluded vocabularies X01-X08. The draft
carries the status "AGENT DRAFT -- NOT A RULING". It is not a ruling and records none. A named test enumerates the
vocabulary from the imported code constants and the schema file. It checks that every value has exactly one row,
that no row is a phantom, and that the Markdown equals the rendering of the JSON. Each check has an in-memory
negative control.

## Commits

- `697db716708f84ed510ffe1a2c0df02198515cfa`: `test(75-02): drafted semantics table (agent draft, not a ruling) and its completeness test (D5SEM-01, D75-04..10)`.
  Name-status: `A` for the draft JSON, the draft Markdown and the test; `M` for suite_estimates.json and
  suite_shards.json; nothing else. Porcelain after the commit: 266, equal to PORC0.
- This SUMMARY: `docs(75-02): summary`, committed alone.

## RED evidence (Task 1)

The full test file was run against the absent draft, before the draft existed:

```
FAILED tests/test_demo5_semantics_draft.py::test_every_vocabulary_value_has_exactly_one_draft_row
E       FileNotFoundError: [Errno 2] No such file or directory: 'C:\\temp\\standars\\hayes-verify\\.planning\\phases\\75-disclosure-semantics-gate\\75-DRAFT-semantics-table.json'
8 failed, 3 passed in 0.37s
```

All eight failures were FileNotFoundError on the draft JSON or Markdown path. The module imported cleanly, so none
is an ImportError. The three passing tests were the code-only ones.

Task 1 verify (`-k "agree or pre_registered or self_named"`): `exit=0`, `3 passed, 8 deselected in 0.12s`. The
`^def test_` count is 11. ruff check prints `All checks passed!`, and ruff format --check reports the file formatted.

## Pre-registered figures, reproduced

`test_the_code_and_schema_outcome_tokens_agree` and `test_the_vocabulary_has_the_pre_registered_sizes` assert each
of these, and both pass:
- `OUTCOME_TOKENS`: 6, equal as a set to the schema `$defs.control_outcome.enum` (6). `STOP_OUTCOME == "UNSUPPORTED"`.
- `APPLICABILITY_CODES` 4; `EVIDENCE_QUALITY_CODES` 6, including EVIDENCE_UNSUPPORTED; `CRITERION_CODES` minus
  RECORDED_REASON 6; distinct `RECORDED_REASONS` values 4; Gate 4 5, each self-named; EVALUATOR_BINDING_ABSENT 1.
  Condition codes 26 in total, all distinct.
- Self-named module `str` constants matching `[A-Z][A-Z0-9_]{2,63}`: 44. Outside the required vocabulary's values
  and qualifiers, they are exactly the 10 names of `NON_VOCABULARY_EVALUATOR_NAMES` (ADMITTED, NOT_ADMITTED,
  NOT_RULED, RECORDED_REASON, AGGREGATION, LINK_MINIMUM, PATTERN, REVIEW_COUNT, SAMPLE_SIZE, TAG_PATTERN).
  EMS_AUTHORITY, TEST_ONLY_SEAM and EVIDENCE_BUNDLE_MALFORMED are vocabulary values. STOP_OUTCOME is not self-named.
- Schema `authority_gap_reason` enum 3. The `input_problem` enum is `["EVIDENCE_BUNDLE_MALFORMED"]` alone, the same
  in `fixture_result` and `live_result`, and equal to `evaluators.EVIDENCE_BUNDLE_MALFORMED`.
- `run_service_terminal.STATE_OF_CODE` 11 (BLOCKED 6, FAILED 5); `BLOCKED_STOPPED_AT` 3; `FAILED_STOPPED_AT` 3;
  `ACCOUNTING_STATES` 2, giving 3 accounting rows; `CAUSE_CODE_PATTERN` and `CONDITION_CODE_PATTERN` exist.
- `run_service_lifecycle.FINAL_STATES` 3. `APPLICABILITY_SOURCES` 2, equal to the schema `fixture_result` enum.

The self-named guard found no constant outside the vocabulary and the 10 exclusions.

## Rows per cluster

| Cluster | Rows | Expected |
|---|---|---|
| C1 | 1 | 1 |
| C2 | 6 | 6 |
| C3 | 3 | 3 |
| C4 | 1 | 1 |
| C5 | 2 | 2 |
| C6 | 24 | 24 |
| C7 | 4 | 4 |
| C8 | 2 | 2 |
| C9 | 15 | 15 |
| UNCONTESTED | 10 | 10 |

The total is 68 rows plus 8 exclusions (X01-X08), as § Draft content expects. Proposed categories across the rows:
no category 36, unassessed 13, unsupported 12, unresolved 4, failed 2, criterion matched 1. The roadmap category
"blocked" has no row, as § Draft content states for the separate run axis. The C6 BLOCKED rows name the alternative
for the checkpoint.

How the draft was built: the rows were generated by a scratch script outside the repository
(`C:/Users/OMack/AppData/Local/Temp/claude/s/992523284514/scratchpad/75-02/75-02-build-draft.py`, never committed).
It takes the keys and their order from the test's `vocabulary_clusters`, so no code value is retyped. Reasons,
displays and sources are authored text. Sources cite constant names, files, ruling ids and research § names, with
no line numbers. The script refused to write unless `draft_problems` returned no problems. The Markdown was generated
with the plan's one-line `render_draft_markdown(load_draft())` command and never edited by hand.

## Shard

`lightest_shard` returned **shard-1** (2992.53 s). The room rule holds: the shard's recorded count is 57, and the
AST floor is 40 with this file's 11 tests added to the 29 already there. `tests/test_demo5_semantics_draft.py` was
inserted into shard-1's `files` in sorted order, between the disclosure test and the outcome-record test. Its
estimates entry was inserted as text, sorted by path, from the single-file run:
`tests/test_demo5_semantics_draft.py`: 0.20, "11 passed in 0.20s". `git diff` showed one added line in
suite_shards.json and only the new five-line entry in suite_estimates.json, so the other bytes are intact
(`166.90` included). `.before.bytes` copies were taken first and were not needed.

## Verify

- Full draft test: `.exit` 0, `11 passed in 0.20s`.
- Verify set, one background process (the plan's set, which already omits `tests/test_v67_outcome_record.py` per
  R75-01b):
  `tests/test_demo5_semantics_draft.py tests/test_demo5_disclosure_record.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_v67_consumption_record.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`.
  `.exit` 0, **`127 passed in 74.03s (0:01:14)`**.
- The word the plan bans appears 0 times in the draft JSON, the draft Markdown and the test file. All three files
  are LF only.
- No src, schemas or docs file was touched.

## Agent picks (not rulings)

Each item below is an agent pick (not a ruling). None is decided by the draft. The checkpoint (75-03) asks each one:
- the row key `(field, value, qualifier)`, with the qualifier holding the condition code, the terminal state for
  reason_code, stopped_at and accounting rows, or null: agent pick (not a ruling);
- cluster C9, added so that the Gate-1/Gate-3 split of UNSUPPORTED is asked and not adopted in bulk: agent pick (not
  a ruling);
- splitting D75-10's cluster 3 into C3 (AUTHORITY_GAP) and C4 (NOT_APPLICABLE), and its cluster 5 into C6 (run axis)
  and C7 (origin axis). D75-10 allows splits; nothing was merged: agent pick (not a ruling);
- every proposed category, display text, reason and source in the draft: agent pick (not a ruling);
- the excluded-vocabulary list X01-X08, to be asked as its own EXCL question in 75-03: agent pick (not a ruling);
- the field names used in the keys (for example `rationale.condition_codes.trailing_applicability_code`) and the
  Markdown layout, including a "Proposal:" line per cluster and `\<` escaping so `<reason_code>` stays visible:
  agent pick (not a ruling);
- the file name `tests/test_demo5_semantics_draft.py` and the shard-1 assignment from `lightest_shard`: agent pick
  (not a ruling).

## Deviations from Plan

None. The plan was executed as written. Two implementation details are worth naming:
- `MANDATORY_CLUSTER` is a module-level dict computed at import by `vocabulary_clusters` from the imported modules
  and the schema, so the cluster table is never retyped. `vocabulary` returns its key set.
- The Gate-4 outcome pairing (PASS with CRITERION_MATCHED, and so on) is held in `GATE4_PAIRS` as attribute names,
  resolved with `getattr`, because the code holds the pairing only inside the verdict map's logic.

## Known Stubs

None. The draft is complete for every required key. It is a proposal awaiting the 75-03 checkpoint by design.

## Threat Flags

None. The plan adds no network, auth, file-write or schema surface. The test reads two in-repo planning files and
the schema file only.

## Self-Check: PASSED

- FOUND: .planning/phases/75-disclosure-semantics-gate/75-DRAFT-semantics-table.json
- FOUND: .planning/phases/75-disclosure-semantics-gate/75-DRAFT-semantics-table.md
- FOUND: tests/test_demo5_semantics_draft.py
- FOUND: commit 697db716708f84ed510ffe1a2c0df02198515cfa
