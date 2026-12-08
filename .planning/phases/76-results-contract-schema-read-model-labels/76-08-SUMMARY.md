---
phase: 76-results-contract-schema-read-model-labels
plan: 08
subsystem: demo5-read-model
tags: [G76-02, G76-03, WR-01, WR-02, D5SEM-03, D5READ-01, D5GOV-01, D76-03, D76-04, gap-closure]
requires:
  - "76-06: demo5_read_model.build_results, tests/test_demo5_read_model.py"
  - "76-07: per-record evidence origin (ae2e2e1f28)"
  - "76-GAP-RULINGS.md: G76-02, G76-03"
provides:
  - "src/hayes_verify/demo5_read_model.py: _ruled_outcomes_of, _resolve_condition_codes, _package_outcome, _require_control_result, READ_CONTROL_RESULT_ABSENT"
affects: [76-09, 77, 78]
tech-stack:
  added: []
  patterns: ["each condition code resolved against its own (outcome, code) row; the open trailing row only for codes ruled nowhere", "a null control result refused by code before any index"]
key-files:
  created: []
  modified:
    - src/hayes_verify/demo5_read_model.py
    - tests/test_demo5_read_model.py
    - tests/suite_shards.json
decisions:
  - "G76-02 applied as ruled (\"Every code exact; R043 only for unruled trailing (Recommended)\")"
  - "G76-03 WR-01 part applied as ruled (\"Fix both in the gap plan (Recommended)\"); the WR-03 part is 76-09"
  - "agent picks (not rulings): 'ruled for a different outcome' counts only control_result.outcome rows; the refusal is UnknownToken keyed (FIELD_OUTCOME, outcome, code); READ_CONTROL_RESULT_ABSENT is the new code for a null result with cited records"
metrics:
  completed: 2026-12-07
  tasks: 3
  files: 3
---

# Phase 76 Plan 08: Every condition code to its own ruled row; a null control result refused by code Summary

The read model now resolves every condition code of an evaluated control against its own ruled
`("control_result.outcome", outcome, code)` row (G76-02). A trailing code ruled only for another
outcome is refused `SEMANTICS_UNKNOWN_TOKEN`; only a trailing code with no outcome row at all goes
through the open trailing row R043; the first code of an AUTHORITY_GAP or NOT_APPLICABLE control is
looked up too. WR-02 is closed. A control with a null `control_result` is refused by code, never by
an uncoded TypeError: ORIGIN_NO_EVIDENCE_CITED when it cites nothing (D76-04), and the new
READ_CONTROL_RESULT_ABSENT when it still cites records (G76-03, WR-01 part). No existing assertion
changed, no import was added, and no default category or catch-all branch exists.

## Commits

| Step | Commit | Paths |
|------|--------|-------|
| Code (Tasks 1-3) | `d23020dc58` `fix(76-08): every condition code resolves to its own ruled row; null control result refused by code (G76-02, G76-03 WR-01)` | `M` exactly: `src/hayes_verify/demo5_read_model.py`, `tests/suite_shards.json`, `tests/test_demo5_read_model.py` |
| SUMMARY | `docs(76-08): summary` (this file, alone) | `.planning/phases/76-results-contract-schema-read-model-labels/76-08-SUMMARY.md` |

Porcelain after the code commit: **266** (PORC0 266). The plan file's sha256 matched the dispatch
value (`0487b443...0e04`) and HEAD was BASE `20cbd7466c` at start.

## Rulings applied (verbatim selected labels)

- **G76-02**, selected "Every code exact; R043 only for unruled trailing (Recommended)".
- **G76-03**, selected "Fix both in the gap plan (Recommended)". This plan does its WR-01 part only
  (the null control_result's coded refusal). The WR-03 part is 76-09.

## Pre-registered figures (compared, never measured first)

- The table rows R003, R004, R008, R011, R043, R047, R059 and R061 have the fields stated. The only
  `control_result.outcome` row with qualifier CRITERION_MATCHED is R059 (PASS); EVIDENCE_TAMPERED is
  ruled only for UNSUPPORTED (R003); EVIDENCE_MISSING only for UNSUPPORTED (R004).
- **The § objective STOP condition did not fire.** The observation probe (`observe7608.txt`)
  found no control carrying more than one condition code, and none with a null result, on the plain,
  retained or S039-only run: each printed `multi-code-or-null controls: []`. The failed and blocked
  runs have no package.
- Shard-1 `collected` 203 and `unsharded_collected` 9859 before the recount, as 76-07 records.

## Task 1: every condition code resolves to its own ruled row (G76-02, D5SEM-03)

**RED** (`76-08-red.txt`, src unchanged):
`test_each_condition_code_resolves_to_its_own_ruled_row` failed with
`Failed: DID NOT RAISE <class 'hayes_verify.demo5_semantics.UnknownToken'>` at its first plant,
PASS ['CRITERION_MATCHED','EVIDENCE_TAMPERED'] on 009 (test line 1069, via `_unknown_key_of`). That
is WR-02 reproduced. In the same run, `test_an_unruled_trailing_code_resolves_through_r043_as_ruled`
and `test_the_condition_code_rule_is_load_bearing` failed with AttributeError (no
`_ruled_outcomes_of` / `_resolve_condition_codes` yet); those are not counted as RED, as the plan
says.

**GREEN.** `_ruled_outcomes_of(table, code)` is the `value` set of every `control_result.outcome`
row whose qualifier is `code`. `_resolve_condition_codes(table, outcome, codes)`: nothing for no
codes; for AUTHORITY_GAP or NOT_APPLICABLE it looks up `(FIELD_OUTCOME, outcome, codes[0])`; for
each code in `codes[1:]` it looks up `(FIELD_OUTCOME, outcome, code)` when the outcome is in the
ruled set, raises `semantics.UnknownToken((FIELD_OUTCOME, outcome, code), "ruled only for
outcome(s) [...]")` when the set is non-empty, and otherwise looks the code up through R043
(`FIELD_TRAILING_CODE`, which still refuses a code its pattern rejects). `_evaluated_row` calls it
once, by module-global name; the category lookup is unchanged. The module docstring's "Category
key" agent pick was rewritten and a "Condition codes" bullet states G76-02.

**Plants** (observed in `observe7608.txt`; each asserted in the test):

| Plant | Observed | Key |
|---|---|---|
| 009 PASS ['CRITERION_MATCHED','EVIDENCE_TAMPERED'] | UnknownToken, SEMANTICS_UNKNOWN_TOKEN | (control_result.outcome, PASS, EVIDENCE_TAMPERED) |
| retained 042 FAIL ['ARTIFACT_NOT_OBSERVED','CRITERION_MATCHED'] | UnknownToken, SEMANTICS_UNKNOWN_TOKEN | (control_result.outcome, FAIL, CRITERION_MATCHED) |
| 033 UNSUPPORTED ['EVALUATOR_NOT_INVOKED','CRITERION_MATCHED'] | UnknownToken, SEMANTICS_UNKNOWN_TOKEN | (control_result.outcome, UNSUPPORTED, CRITERION_MATCHED) |
| 009 AUTHORITY_GAP, reason EVIDENCE_AUTHORITY_MISSING, ['UNRULED_FIRST_CODE'] | UnknownToken, SEMANTICS_UNKNOWN_TOKEN | (control_result.outcome, AUTHORITY_GAP, UNRULED_FIRST_CODE) |
| same, ['UNRULED_FIRST_CODE','ANOTHER_ONE'] | UnknownToken, SEMANTICS_UNKNOWN_TOKEN | (control_result.outcome, AUTHORITY_GAP, UNRULED_FIRST_CODE) |
| 009 NOT_APPLICABLE, reason null, ['UNRULED_FIRST_CODE'] | UnknownToken, SEMANTICS_UNKNOWN_TOKEN | (control_result.outcome, NOT_APPLICABLE, UNRULED_FIRST_CODE) |

Each plant edits the control's outcome, `authority_gap_reason` and `condition_codes`, sets the
terminal accounting row's `outcome` to match, rebinds both digests with `_rebound`, and asserts it
differs from its original. No plant was refused by any other code.

**Positive controls** (each builds; row category asserted):

| Plant | Category row | Codes carried |
|---|---|---|
| 009 AUTHORITY_GAP, reason EVIDENCE_AUTHORITY_MISSING, [] | R008 | [] |
| 009 NOT_APPLICABLE, [] | R011 | [] |
| 033 UNSUPPORTED ['EVALUATOR_NOT_INVOKED','EMS_NOT_APPLICABLE_RULE_ABSENT'] (the R043 ruled case) | R047 | verbatim |
| 033 UNSUPPORTED ['EVALUATOR_NOT_INVOKED','EVIDENCE_MISSING'] (exact row R004 for the trailing code) | R047 | verbatim |

The test also pins `_ruled_outcomes_of` for EVIDENCE_MISSING `{UNSUPPORTED}`,
EMS_NOT_APPLICABLE_RULE_ABSENT `{}` and CRITERION_MATCHED `{PASS}`.

**As worded (own test).** 009 PASS ['CRITERION_MATCHED','WELL_FORMED_UNRULED'] builds, category
R059, codes verbatim; pinned by `test_an_unruled_trailing_code_resolves_through_r043_as_ruled`.

**Disarm (in memory, `monkeypatch` parameter, `setattr` then `monkeypatch.undo()`).** With
`_resolve_condition_codes` replaced by a local stand-in reproducing the pre-gap behaviour (trailing
codes through R043 only, no first-code lookup), the PASS+EVIDENCE_TAMPERED, AUTHORITY_GAP
['UNRULED_FIRST_CODE'] and NOT_APPLICABLE ['UNRULED_FIRST_CODE'] plants each **built**. After
`monkeypatch.undo()` each was **refused** SEMANTICS_UNKNOWN_TOKEN with its key above. Both flips
observed for all three.

**Unchanged.** `git diff -U0 -- tests/test_demo5_read_model.py` against BASE has one hunk,
`@@ -975,0 +976,241 @@`, an append after the last test: no hunk inside
`test_an_unknown_token_stops_the_read_model`, which passes unedited with its lowercase trailing
plant still keyed `(FIELD_TRAILING_CODE, 'lowercase_trailing_code', None)` (that code has no
outcome row, so it still goes to R043, whose pattern rejects it).

Task 1 verify: `exit=0`, `29 passed in 3.54s`; the helper grep printed `2`; the rebinding grep
printed `0`; ruff `All checks passed!` (after two E501 lines in the new tests were wrapped by hand).

## Task 2: a null control_result is refused by code (G76-03 WR-01 part, D76-04)

**RED** (`76-08-red.txt`, src unchanged): `test_a_null_control_result_is_refused_by_code` failed by
assertion: `AssertionError: TypeError("'NoneType' object is not subscriptable")` /
`assert <class 'TypeError'> is <class 'hayes_verify.demo5_labels.LabelRefused'>`. That is WR-01
reproduced on plant 1 (the uncoded crash in `_check_binding`). The load-bearing test failed with
AttributeError in that run and is not counted as RED.

**GREEN.** `READ_CONTROL_RESULT_ABSENT` added. `_package_outcome(output)` gives None for a null
result and replaces the direct index in `_check_binding`'s accounting comparison.
`_require_control_result(control)` returns the result or raises
`ReadModelRefused(READ_CONTROL_RESULT_ABSENT, "control <id> has no control result")`; it is the
first call in `_evaluated_row`. Both are called by module-global name.

**Plants:**

- Plant 1 (the run-service shape: result None, `cited_records` [], accounting outcome None):
  `LabelRefused` code `ORIGIN_NO_EVIDENCE_CITED`.
- Plant 2 (result None, cited records kept, accounting outcome None): `ReadModelRefused` code
  `READ_CONTROL_RESULT_ABSENT`.

**Disarm:**

- `_package_outcome` replaced by a stand-in indexing `output["control_result"]["outcome"]`: plant 1
  raised **TypeError**; after `undo()` it raised **ORIGIN_NO_EVIDENCE_CITED** again.
- `_require_control_result` replaced by a stand-in returning the raw result: plant 2 raised
  **TypeError**; after `undo()` it raised **READ_CONTROL_RESULT_ABSENT** again.

Every leg flipped both ways. `test_a_control_citing_no_evidence_is_refused_by_the_read_model` and
`test_each_binding_refusal_fires` pass unedited.

Task 2 verify: `exit=0`, `29 passed in 3.74s` (after the wrap); the grep printed `6` (at least 4
required); ruff `All checks passed!`.

## Task 3: closure, shard recount, governance verify set, demo0 after-run

**Closure.** `test_demo5_purity.measured_closure("demo5_read_model")` equals
`CLOSURE_PINS["demo5_read_model"]` (`closure_equal True`), measured after the edits. No import was
added.

**Recount.** `tests/suite_shards.json` saved as `suite_shards.json.before.bytes`. Collect-only over
shard-1's ten files gave `208 tests collected` (`collect-shard-1.txt`; the list includes
`tests/test_v67_outcome_record.py`, collected and not run, as in 76-06/76-07). shard-1 `collected`
203 -> **208** (+5, the five new read-model tests); `unsharded_collected` 9859 -> **9864**. Written by
code with `json.dumps(..., indent=2) + "\n"` and `newline="\n"`; the sum check prints `True`.

**Commit first.** As 76-07's Deviation 1 established, the code was committed before the governance
set (`test_every_swept_src_file_matches_its_head_blob` fails on uncommitted src). The commit was
gated by ruff on the two files and `tests/test_lint_line_length_regression.py` (`8 passed`), joined by
`&&`; the message was passed with `-F` before `--`. 0x08 bytes in the three files: 0.

**Governance verify set** (76-07's step 2 command file for file, without
`tests/test_run_service_retained_gaps.py`; one background process after the venv-python count printed
0; at commit `d23020dc58`). The exit file reads `0` and the summary line is
`932 passed in 363.29s (0:06:03)` (`76-08-verify.txt`, `76-08-verify.exit`). No governance test
failed, so no BASE comparison was needed.

**demo0 after-run** (background, one process, after the verify set, at `d23020dc58`).

- **Baseline files.** Both were present and unedited before and after the run:
  - `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/7603/76-03-demo0-before-ids.txt`:
    `9cfd758edf03e489362fe160c92841c975062361e129f07afb649e3552b88eb4`
  - `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/7603/76-03-demo0-files.txt`:
    `994776303119fad2ec49cdc04250dff847f05477f31cd5ea4ac296ea37529556`
- **After-run.** Exit `1`, with `3 failed, 1148 passed in 2650.27s (0:44:10)`
  (`76-08-demo0-after.txt`). The failing ids (`76-08-demo0-after-ids.txt`) are exactly the three
  baseline ids:
  - `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`

  Neither env-bound determinism id failed this time (no `TimeoutExpired` in the output).
- **Subset check.** `new []`, `subset_exit=0`.

## Observations for the developer (not rulings)

- **R043 as worded.** G76-02 as worded lets a well-formed trailing code that has no
  `control_result.outcome` row on any outcome resolve through R043 after *any* first code (for
  example PASS ['CRITERION_MATCHED','WELL_FORMED_UNRULED'] builds, category R059). R043's own reason
  text speaks only of the Gate-1 applicability code following EVALUATOR_NOT_INVOKED, and the only
  multi-code emission in `demo3_control_evaluators` is that Gate-1 stop. The plan implements the
  ruling as worded and pins it with `test_an_unruled_trailing_code_resolves_through_r043_as_ruled`;
  a later ruling that narrows R043 (for example, to trailing codes after EVALUATOR_NOT_INVOKED only)
  turns that test red. No existing fixture outcome changed.
- **AUTHORITY_GAP / NOT_APPLICABLE consequence.** Under G76-02 these outcomes have no (outcome,
  code) rows except AUTHORITY_GAP with its own gap reason as the qualifier (R008-R010), so such a
  control builds only with an empty `condition_codes` (or that gap-reason code as its first code).
  Both outcomes are `schema_only` (never emitted by DEMO-3), so no fixture is affected.
- **R048 stays unreachable.** Row R048 (`evaluator_output.input_problem` EVIDENCE_BUNDLE_MALFORMED,
  "unassessed") is never reached through the read model: a control with that input problem carries a
  null result and is refused (ORIGIN_NO_EVIDENCE_CITED or READ_CONTROL_RESULT_ABSENT) before a row
  is built. Recorded as the review asked.

## Agent picks (not rulings)

- **"Ruled for a different outcome"** counts only `control_result.outcome` rows whose qualifier is
  the code and whose value differs; rows of other fields (for example `evaluator_output.input_problem`)
  do not count (agent pick (not a ruling)).
- **The refusal for a code ruled elsewhere** is `semantics.UnknownToken` keyed
  `(FIELD_OUTCOME, outcome, code)`, the exact key with no row, with a reason naming the outcomes it is
  ruled for, so its code is SEMANTICS_UNKNOWN_TOKEN (agent pick (not a ruling)).
- **READ_CONTROL_RESULT_ABSENT** is the new code for a null result with cited records (agent pick
  (not a ruling)).
- **The null-result tests catch with `pytest.raises(Exception)` and assert the type**, so the RED is
  an assertion failure naming the TypeError rather than an escaped exception (agent pick (not a
  ruling)).

## Deviations from Plan

None beyond the commit-before-verify order the dispatch prescribed and two E501 wraps in new test
code before the first lint gate.

## Known Stubs

None.

## Threat Flags

None. The change adds no file, network or clock surface; the demo5_read_model closure is unchanged.

## Requirements

No requirement is ticked here. Tracking is written by hand by the orchestrator.
## Self-Check: PASSED

- The three modified code paths exist, and commit `d23020dc58` is in `git log --all`.
- No placeholder is left. This file is committed alone as `docs(76-08): summary`.
