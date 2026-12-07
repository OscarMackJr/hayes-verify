---
phase: 76-results-contract-schema-read-model-labels
plan: 02
subsystem: demo5-semantics-checkpoint-tests
tags: [WR-07, D76-02, D76-03, checkpoint-ruling, record-grammar]
requires: [76-01]
provides:
  - "WR-07 closed as ruled: a typed answer is never adopted, and the record carries it truthfully"
affects:
  - tests/test_demo5_semantics_checkpoint.py
  - tests/suite_shards.json
tech-stack:
  added: []
  patterns: ["keyword-only answer_type threaded through every status derivation"]
key-files:
  created: []
  modified:
    - tests/test_demo5_semantics_checkpoint.py
    - tests/suite_shards.json
decisions:
  - "WR-07 implemented exactly as the developer's selection `apply-and-replant` (76-CHECKPOINT-WR07.md, dcc9ac8f4f)"
metrics:
  completed: 2026-12-07
  tasks: 1 (Task 2; Task 1 done by the orchestrator at dcc9ac8f4f)
  files: 2
---

# Phase 76 Plan 02: WR-07 closed as ruled Summary

A typed answer, even one whose text equals an offered label, now derives `amendment requested (unconfirmed)` everywhere a status is derived. Rule T1 no longer forces such an answer to be relabelled `option`. The T1 plant was changed to an off-vocabulary answer type, under the developer's ruling.

## Ruling implemented

- Record: `76-CHECKPOINT-WR07.md`, committed alone at dcc9ac8f4f by the orchestrator. Not edited here.
- Selected (verbatim, as relayed): "Apply the review's fix and change the T1 plant (Recommended)". Free-text notes: none. Option id `apply-and-replant`.

## What changed (commit 8009b1d4ec)

`tests/test_demo5_semantics_checkpoint.py`:
- `derive_status(cluster, selected, notes, texts=CURRENT_TEXTS, *, answer_type=None)` returns `STATUS_AMENDMENT` when `answer_type == "typed"`. Old callers that pass no answer type behave as before.
- `answer_type` is passed from `build_record` (the entry's type), `_rule_u1`, `_rule_n1` and `_derived_answers` (and so `ruled_rows_in_order` and `amendment_problems`), each using the section's recorded `**Answer type:**`. The plan named `_rule_u1`, `_rule_n1` and `ruled_rows_in_order`. `build_record` is also needed: without it the recorder would write `adopted` for a typed answer, and U1 would then refuse its own record. This follows from the behavior the plan requires ("passes every rule with status amendment").
- `_rule_t1` reports only a missing selection, an answer type outside `ANSWER_TYPES`, or `option` with a selection that is not an offered label.
- `PLANTS["T1"]` replaces `option` with `bogus` (it was `typed`).
- New test `test_a_typed_answer_equal_to_a_label_is_an_amendment`. It builds a record in memory whose C1 answer is typed `Adopt as drafted`, and checks that:
  - the type is recorded as `typed` and the status is amendment;
  - `record_problems == []`;
  - `ruled_rows_in_order` leaves every C1 row unruled and rules none of them;
  - `derive_status` gives the keyword results directly.
- `_refuse_answers` (76-01, IN-05) is unchanged and still refuses unknown answer types at record time.

`tests/suite_shards.json`: a collect-only run over the five shard-1 files collected 132. Shard-1 `collected` went from 131 to 132 and `unsharded_collected` from 9787 to 9788. The sum check prints `True`.

## TDD / RED evidence

The test was written first and run against the old code. Its RED was an assertion failure, not a NameError, ImportError or TypeError (the keyword `derive_status` calls come after the record assertions):

```
E       AssertionError: assert 'adopted' == 'amendment re...(unconfirmed)'
```

It was raised by `assert _section_value(record, "C1", STATUS_PREFIX) == STATUS_AMENDMENT`, `1 failed`. Evidence file: `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/7602/76-02-red.txt`. GREEN came with the implementation. The RED and GREEN are in one commit, as the plan prescribes a single test commit.

## Before/after outcome comparison

- Before run, at BASE dcc9ac8f4f, before any edit: `56 passed`, exit 0 (`.../7602/76-02-before.txt`).
- After run, same command (`-rA`, checkpoint + draft files): `57 passed`, exit 0 (`.../7602/76-02-after.txt`).
- Node ids whose outcome changed: **none**. One new node id: `test_a_typed_answer_equal_to_a_label_is_an_amendment` (PASSED).
- **The one pre-existing node id whose plant changed:** `tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[T1]`. Its plant is now `typed` -> `bogus`, and it was PASSED before and PASSED after. Only T1 reports the planted record, and blinding T1 clears it. No other assertion's meaning changed.
- The committed sitting 1 still passes every rule, and every row is still ruled in it (`test_the_committed_semantics_sittings_are_well_formed`, `test_every_draft_row_is_ruled_in_the_committed_sittings`, `test_every_draft_row_is_ruled_in_order_in_the_committed_sittings`, all PASSED).

## Verification

- Verify set (`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` over the checkpoint, draft, shard-partition, v67/demo1b consumption-record and lint line-length files): `121 passed in 62.32s`, exit 0 (`.../7602/76-02-verify.txt`, `.exit`).
- `ruff check tests/test_demo5_semantics_checkpoint.py`: `All checks passed!`, and `ruff format --check` reports it already formatted.
- Bytes: no CR, U+2028, U+2029 or U+0085 in either edited file.
- `git show --name-status HEAD` (8009b1d4ec): exactly `M tests/suite_shards.json`, `M tests/test_demo5_semantics_checkpoint.py`. Porcelain is 266 after the commit, equal to PORC0.
- `tests/test_v67_outcome_record.py` was only collected, in the shard-1 collect-only recount. It was never in a run set. Nothing under C:/temp/v67-run was read.

## Deviations from Plan

1. **[Rule 3 - Blocking] `build_record` also passes `answer_type`.** The plan does not name it, but the plan's required behavior cannot hold without it (see above). Files: the test file. Commit 8009b1d4ec.

No command was denied by the runtime or the guard. No hand-revert was needed. STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched, and no gsd-sdk/gsd-tools tracking call was made (tracking is by the orchestrator, by hand).

## Threat model

- T-76-13: the ruling was committed alone at dcc9ac8f4f before any test edit.
- T-76-14: the before/after comparison is above. Only the ruled T1 plant changed, and the case still passes.
- T-76-15: `test_a_typed_answer_equal_to_a_label_is_an_amendment` was created and passes.
- T-1-28: every command used `./.venv/Scripts/python.exe`.
- T-1-11: porcelain is 266, and the name-status audit is above.

## Self-Check: PASSED

- tests/test_demo5_semantics_checkpoint.py contains `WR-07` and the new test: FOUND
- commit 8009b1d4ec: FOUND
- commit dcc9ac8f4f (ruling): FOUND
