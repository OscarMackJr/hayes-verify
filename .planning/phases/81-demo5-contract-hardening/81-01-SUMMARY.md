---
phase: 81-demo5-contract-hardening
plan: 01
subsystem: demo5-read-model
tags: [demo5, read-model, CLD5-01, refusal-codes, hardening]
requires: []
provides:
  - "READ_RECORDS_UNREADABLE (one new code, D81-01) for parse, shape and condition-code failures"
  - "build_results keyword-only private overrides _table/_schema (D81-07)"
  - "a retained set for a non-SEALED run refused READ_RECORDS_NOT_BOUND (D81-02)"
  - "build_results docstring note: READ_RECORDS_NOT_BOUND shadows ORIGIN_FIXTURE_NOT_BOUND (GI-07(b))"
affects: [81-02, 81-03]
tech-stack:
  added: []
  patterns:
    - "explicit module-global check helpers called by name, each disarmable in memory through monkeypatch"
    - "fixed refusal details (string literals of the module source)"
key-files:
  created:
    - .planning/phases/81-demo5-contract-hardening/81-01-SUMMARY.md
  modified:
    - src/hayes_verify/demo5_read_model.py
    - tests/test_demo5_read_model.py
decisions:
  - "R81-E1 applied: only the lowercase trailing-code leg of test_an_unknown_token_stops_the_read_model was amended"
  - "Agent pick (not a ruling): the GI-02 load-bearing leg asserts READ_OUTPUT_INVALID when disarmed, as measured, not a build"
metrics:
  completed: 2026-12-09
  tasks: 3
  files_modified: 2
---

# Phase 81 Plan 01: DEMO-5 read model hardening (CLD5-01) Summary

The read model now refuses malformed run records and malformed condition codes with the one new code
`READ_RECORDS_UNREADABLE` (fixed details, explicit named checks, no blanket catch). `build_results` takes
its table and schema overrides only as keyword-only `_table`/`_schema`. A retained set given for a run that
did not seal is refused `READ_RECORDS_NOT_BOUND`, and the docstring records that this code shadows the
labels' `ORIGIN_FIXTURE_NOT_BOUND`.

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1 | `c6b94118a3` | fix(81-01): READ_RECORDS_UNREADABLE for malformed records and condition codes (IN-02, GI-01, GI-02; D81-01) |
| 2 | `fbd3b4d12d` | fix(81-01): private build_results overrides, non-SEALED retained set refused, shadowed code documented (IN-03, IN-04, GI-07b; D81-02, D81-07) |
| 3 | this SUMMARY | docs(81-01): summary |

BASE `dc3b6649c095bc453a42684681b230938bf153e8`; plan sha256 `f505806f…c733` verified before any edit.

## Rulings applied (quoted from 81-CONTEXT.md and 81-EXECUTION-RULINGS.md)

- **D81-01:** "Add as few new codes as possible. There is one new code, `READ_RECORDS_UNREADABLE`, in
  `demo5_read_model.py`. It covers: the IN-02/GI-01 parse and shape failures; the GI-02 condition-code refusals: a
  null or non-str element, a pattern mismatch, or a repeat, all refused before any lookup."
- **D81-02:** "Every other new refusal reuses a code that already means the same thing: IN-04: a retained set given
  for a non-SEALED run → `READ_RECORDS_NOT_BOUND`; IN-01: a retained index for another materialised manifest →
  `ORIGIN_RETAINED_NOT_BOUND`; GI-05: a non-fetched cited digest that differs from the base record's digest →
  `ORIGIN_RECORD_UNKNOWN`." (This plan applies only the IN-04 row.)
- **D81-04:** "If a plan finds that a reused code would be ambiguous to a caller or a test, it STOPs and asks. It
  does not mint a code silently." Checked for IN-04: every caller that passes a retained set
  (`demo5_report`, `tests/demo5_report_support.py`, `tests/test_demo5_report_hygiene.py`, the read-model tests)
  passes `records.retained`, which is `None` for the blocked and failed fixtures, or a SEALED run's set. No
  ambiguity was found and no STOP fired.
- **D81-07:** "`build_results`'s `table` and `schema` keyword overrides become private, `_table` and `_schema`. The
  one caller is `tests/test_demo5_read_model.py:520` (`schema=tightened`), and it is updated. The test
  `test_the_overrides_are_private_or_checked` asserts that the public signature has no `table` or `schema`
  parameter. There is no `$id` check on a supplied schema."
- **R81-E1** (developer selection "Amend that leg (Recommended)", committed `dc3b6649c0`): see Deviations.
- **D81-05** is not observable in this plan: R81-P3 says no pin run follows 81-01, so
  `tests/test_demo5_real_render.py` was not run and the v6.7 store was not read. The D81-06 probe at the end of
  81-02 covers these changes; its red would be a D81-05 STOP for the developer.

## Agent picks (not rulings)

- **Explicit checks, never a blanket catch** — agent pick (not a ruling). `_loads`, `_records_shape_problem`,
  `_condition_code_problem` and `_retained_set_bound` are module-level helpers called by their global names;
  `_package_outcome` and `_require_control_result` carry the control-result checks. `build_results` has no
  `except (KeyError, TypeError, AttributeError)`; `test_the_null_control_result_rule_is_load_bearing` passes unedited.
- **The condition-code pattern is a text constant** — agent pick (not a ruling). `_CONDITION_CODE_PATTERN =
  "[A-Z][A-Z0-9_]{2,63}"`, used with `re.fullmatch`; equality with the run service's constant is pinned in
  `test_a_null_or_repeated_condition_code_is_refused_before_lookup`. `import re` is the only import added; no
  `re.compile`, no run-service import.
- **Fixed refusal details** — agent pick (not a ruling). Every new detail is a string literal;
  `test_malformed_inputs_refuse_with_a_code` asserts it equals a string constant of the module source.
- **The minimal shape set** — agent pick (not a ruling). See the disclosure below.
- **GI-02 load-bearing leg expectation** — agent pick (not a ruling), see Deviations 2.

## Disclosure: scope of the GI-01 shape check (plan-checker W2)

The shape check covers the nine ruled plants plus the shapes that existing uses need: the package (when given) is an
object whose `controls` is a list of objects; the manifest is an object with `run_id`, `control_ids`,
`fixture_corpus_sha256`, `retained_set_sha256`, `target_repository` and `commit_sha`; the terminal is an object
with a text `synthetic_controls_label` and a list-of-objects `control_accounting`; every event is an object; the
fixture manifest is an object whose `records` and `supplied` are lists of objects, each supplied `provenance`
absent or an object; and a control result is an object with `outcome`, `authority_gap_reason` and a `rationale`
object holding `condition_codes`. **Other malformed shapes may still raise uncoded errors** — for example events
missing keys (`entered_state`, `run_id` are read with `.get`, but other event keys are not checked), package
controls missing keys (`control_id`, `evaluator_output`, `cited_records`), terminal keys other than the two named,
or accounting rows missing keys. **Full shape coverage is not claimed.**

## TDD evidence

### Task 1 RED (before src; real assertion failures)

| Test | Failing assertion |
|---|---|
| `test_malformed_inputs_refuse_with_a_code[provenance_null]` | `assert <class 'AttributeError'> is <class '...ReadModelRefused'>` |
| `[bad_json_byte]` | `assert <class 'UnicodeDecodeError'> is <class '...ReadModelRefused'>` |
| `[control_result_dict]` | `assert <class 'KeyError'> is ...ReadModelRefused` (`KeyError('outcome')`) |
| `[control_result_list]` | `assert <class 'TypeError'> is ...ReadModelRefused` |
| `[control_result_zero]` | `assert <class 'TypeError'> is ...ReadModelRefused` |
| `[control_result_str]` | `assert <class 'TypeError'> is ...ReadModelRefused` |
| `[condition_codes_dict]` | `assert <class 'KeyError'> is ...ReadModelRefused` (`KeyError(0)`) |
| `[label_not_str]` | `assert <class 'TypeError'> is ...ReadModelRefused` |
| `[manifest_without_fixture_digest]` | `assert <class 'KeyError'> is ...ReadModelRefused` (`KeyError('fixture_corpus_sha256')`) |
| `test_a_null_or_repeated_condition_code_is_refused_before_lookup` | `assert <class '...UnknownToken'> is <class '...ReadModelRefused'>` for `['CRITERION_MATCHED', None]` |
| `test_the_condition_code_shape_rule_is_load_bearing` | `assert 'READ_OUTPUT_INVALID' == 'READ_RECORDS_UNREADABLE'` |
| `test_an_unknown_token_stops_the_read_model` (R81-E1 leg) | `UnknownToken: ... 'rationale.condition_codes.trailing_applicability_code', value 'lowercase_trailing_code'` raised where `ReadModelRefused` is expected |
| `test_the_unreadable_rules_are_load_bearing` | not RED: `AttributeError` from `monkeypatch.setattr` on the absent `_loads`, as the plan anticipates; its evidence is the post-GREEN in-memory flip below |

### Task 2 RED

| Test | Failing assertion |
|---|---|
| `test_the_overrides_are_private_or_checked` | `assert 'table' not in mappingproxy(...)` |
| `test_a_retained_set_for_a_non_sealed_run_is_refused` | `Failed: DID NOT RAISE <class '...ReadModelRefused'>` |
| `test_build_results_documents_the_shadowed_not_bound_code` | `AssertionError: assert ['READ_RECORD...ow is absent'] == []` |
| `test_a_schema_failure_is_refused` | `TypeError: build_results() got an unexpected keyword argument '_schema'` (the renamed call) |
| `test_the_non_sealed_retained_set_rule_is_load_bearing` | not RED: `AttributeError` on the absent `_retained_set_bound`, as the plan anticipates |

### Load-bearing legs (in memory, `monkeypatch` def parameter, `monkeypatch.undo()`; nothing disarmed on disk)

| Leg | Plant | Disarmed | Restored |
|---|---|---|---|
| `_loads` → plain `json.loads` | `bad_json_byte` | `UnicodeDecodeError` (a `ValueError`, not `ReadModelRefused`) | `ReadModelRefused` READ_RECORDS_UNREADABLE |
| `_records_shape_problem` → returns None | `provenance_null` | `AttributeError` | `ReadModelRefused` READ_RECORDS_UNREADABLE |
| `_package_outcome` → indexes `["outcome"]` | `control_result_dict` | `KeyError` | `ReadModelRefused` READ_RECORDS_UNREADABLE |
| `_condition_code_problem` → returns None | repeat `["CRITERION_MATCHED", "CRITERION_MATCHED"]` | refused later by the results schema, `READ_OUTPUT_INVALID` (not a build; see Deviations 2) | READ_RECORDS_UNREADABLE |
| `_retained_set_bound` → returns True | `failed` + `retained_replay.retained` | builds, `terminal_state` FAILED (the set ignored, the old behaviour) | READ_RECORDS_NOT_BOUND |
| docstring plant | the BASE one-line docstring | `["READ_RECORDS_NOT_BOUND is not named", "ORIGIN_FIXTURE_NOT_BOUND is not named", "the word shadow is absent"]` | `[]` for the new docstring |
| override plant | real names + `"table"` | `["public override table"]` | `[]` for the real names |

The GI-02 recorders wrapping `_category_qualifier` and `_resolve_condition_codes` never received any of the five
planted lists; on the unplanted run they saw `["CRITERION_MATCHED"]` for EMS-CTRL-009.

## Pre-registered vs observed

| Figure | Pre-registered | Observed |
|---|---|---|
| Collected at BASE | read model 35, purity 14, line-length 8 | same (confirmed at BASE by the earlier executor; R81-E1 adds no test) |
| Collected after Task 1 | read model 47 | 47 (Task 1 verify `69 passed` = 47 + 14 + 8) |
| Collected after Task 2 | read model 51 | `51 passed` |
| Plan verify set | `75 passed` | `75 passed in 126.08s (0:02:06)` |
| Closure tops of demo5_read_model | unchanged | `closure_pin_problems` prints `[]`; tops `__future__, collections, datetime, errno, hashlib, hayes_verify, json, jsonschema, os, pathlib, re, referencing, tempfile, typing` (unchanged) |
| `CONDITION_CODE_PATTERN` | `"[A-Z][A-Z0-9_]{2,63}"` | same (run_service_terminal.py:152) |
| Override callers | one (`schema=tightened`) | one; now `_schema=tightened` |
| `retained` of blocked/failed | None | None (asserted in the IN-04 test) |
| First manifest control | EMS-CTRL-009, PASS, CRITERION_MATCHED | same; its codes are exactly `["CRITERION_MATCHED"]` |

## Verification and governance

- Task 1 verify: exit `0`, `69 passed in 24.77s`; ruff `All checks passed!`; UNREADABLE grep `9`; forbidden-construct
  grep `0`; `removed=4` (the R81-E1 leg; the plan's `removed=0` assumed no existing edit, see Deviations 1).
- Task 2 verify: exit `0`, `51 passed in 11.65s`; signature probe `['_schema', '_table']` from
  `C:\temp\standars\hayes-verify\src\hayes_verify\demo5_read_model.py`; `removed=5`: the `schema=tightened` call
  plus the four R81-E1 lines; ruff `All checks passed!`.
- Plan verify set (Task 3): exit `0`, `75 passed in 126.08s (0:02:06)` (read model 51 + purity 14 + line-length 8 + the two consumption-sweep nodes). The real-render file was not run (R81-P3).
- Closure one-liner: `[]`.
- `GOV_DIFF=0`. `git diff --name-status dc3b6649c0 HEAD -- src tests docs scripts`:
  `M src/hayes_verify/demo5_read_model.py`, `M tests/test_demo5_read_model.py`; no `A` row.
- Porcelain 266 after each commit (PORC0 266).
- No gsd-sdk `state.`/`roadmap.`/`requirements.`/`phase.` helper was called; no requirement ticked; STATE.md,
  ROADMAP.md and REQUIREMENTS.md untouched.

## Deviations from Plan

**1. [R81-E1] Amended the lowercase trailing-code leg of `test_an_unknown_token_stops_the_read_model`**
- Found by the earlier executor's STOP; ruled by the developer, R81-E1 "Amend that leg (Recommended)".
- Only the exception type and the assertion on it changed; the first leg and every other test are untouched.
- Before (tests/test_demo5_read_model.py:555-559 at BASE):
  ```python
      with pytest.raises(semantics.UnknownToken) as raised:
          _build(_rebound(plain, package=trailing))
      assert raised.type is semantics.UnknownToken
      assert raised.value.code == "SEMANTICS_UNKNOWN_TOKEN"
      assert raised.value.key == (read_model.FIELD_TRAILING_CODE, "lowercase_trailing_code", None)
  ```
- After:
  ```python
      with pytest.raises(read_model.ReadModelRefused) as raised:
          _build(_rebound(plain, package=trailing))
      assert raised.type is read_model.ReadModelRefused
      assert raised.value.code == "READ_RECORDS_UNREADABLE"
  ```
  The `.key` assertion is dropped because `ReadModelRefused` has no key. Committed in `c6b94118a3`. Consequently the
  Task 1 `removed=` figure is 4 (not 0) and Task 2's is 5 (not 1). Through the read model, R043's own pattern refusal
  is no longer reachable for such codes; R81-E1 accepts this. The module docstring's G76-02 bullet still says R043
  "refuses a code its pattern rejects"; the new Phase 81 paragraph states that the read model now refuses such a code
  first.

**2. [Rule 1 - plan expectation corrected by measurement] GI-02 load-bearing leg: disarmed repeat is refused
`READ_OUTPUT_INVALID`, not built**
- The plan's behaviour said that with `_condition_code_problem` blinded "the repeat plant builds". RED showed the
  repeat is refused `READ_OUTPUT_INVALID` at BASE: the results schema's `uniqueItems` on `condition_codes` rejects it
  after every lookup. The leg still flips (READ_RECORDS_UNREADABLE armed, READ_OUTPUT_INVALID disarmed,
  READ_RECORDS_UNREADABLE restored), so it is load-bearing; the disarmed assertion was written as measured. Not one of
  the plan's STOP rules (the disarm does flip, and it is not a § Pre-registered figure). Commit `c6b94118a3`.

**3. [Rule 3] GI-02 positive control uses the unplanted run, not `_with_result`**
- EMS-CTRL-009 in `plain` already carries outcome PASS, gap None and codes `["CRITERION_MATCHED"]`, so
  `_with_result(plain, "EMS-CTRL-009", "PASS", ["CRITERION_MATCHED"])` would trip that helper's own
  `assert planted != package`. The positive control builds `plain` itself and asserts the recorders saw
  `["CRITERION_MATCHED"]`.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: commits `c6b94118a3`, `fbd3b4d12d` on HEAD
- FOUND: `src/hayes_verify/demo5_read_model.py`, `tests/test_demo5_read_model.py`, this SUMMARY
