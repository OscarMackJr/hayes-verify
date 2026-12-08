---
phase: 76-results-contract-schema-read-model-labels
plan: 10
subsystem: demo5-labels
tags: [GR76-01, GR76-02, GR76-03, GW-01, GW-02, D5LABEL-02, D5READ-01, D5GOV-01, D76-03, gap-closure]
requires:
  - "76-09: fixture binding and placeholders in every terminal state (e3df2e8f54)"
  - "76-REVIEW-GAPS-RULINGS.md: GR76-01..03 (a3a482ceb0)"
provides:
  - "src/hayes_verify/demo5_labels.py: _cited_digest_well_formed, checked at the top of _cited_kind (ORIGIN_RECORD_UNKNOWN)"
  - "src/hayes_verify/demo5_read_model.py: corrected R018/R019 record in the module docstring (docstring only)"
affects: [77, 78]
tech-stack:
  added: []
  patterns: ["cited digest shape checked on every cited entry and path before any comparison"]
key-files:
  created: []
  modified:
    - src/hayes_verify/demo5_labels.py
    - src/hayes_verify/demo5_read_model.py
    - tests/test_demo5_labels.py
    - tests/test_demo5_read_model.py
    - tests/suite_shards.json
decisions:
  - "GR76-01 applied as ruled (\"Fix in a gap plan (Recommended)\")"
  - "GR76-02 applied as ruled (\"Accept; correct the record (Recommended)\"): docstring plus one pin test, no code path change"
  - "GR76-03 kept as ruled (\"Keep as ruled (Recommended)\"): no work"
  - "agent picks (not rulings): strict placement; missing key read with entry.get; refusal detail wording; helper shape; pin built from existing helpers; mismatch corpus as 'another corpus' plus a contrast leg; docstrings name rows not SVC codes; 76-09's governance set"
metrics:
  completed: 2026-12-08
---

# Phase 76 Plan 10: cited digest shape refused, R018/R019 record corrected Summary

A cited `content_sha256` that is not a 64-character lowercase hex string, or is absent, is now
refused `ORIGIN_RECORD_UNKNOWN` by `demo5_labels.evidence_origins` itself, before any digest
comparison and on every path, so GW-01's "anything but the exact base digest reads replaced" can no
longer label a control target-fetched. `demo5_read_model`'s docstring now states truly that a run
BLOCKED on rows R018/R019 binds the real corpus digest and is refused `READ_RECORDS_NOT_BOUND`, and a
test pins that refusal. No executable line of the read model changed.

## Commits

| Commit | Content |
|---|---|
| `81b9e312c5` | `fix(76-10): cited digest shape refused ORIGIN_RECORD_UNKNOWN; R018/R019 record corrected and pinned (GR76-01, GR76-02)`: exactly `M` for the five paths `src/hayes_verify/demo5_labels.py`, `src/hayes_verify/demo5_read_model.py`, `tests/suite_shards.json`, `tests/test_demo5_labels.py`, `tests/test_demo5_read_model.py`; porcelain after commit 266 (= PORC0) |
| this SUMMARY | `docs(76-10): summary`, committed alone by explicit path |

Plan file verified before work: sha256 `cde0eb8d7b41b56da391c948eab9a7a7bd4ce3b198713978c1b59a66a6c4d50a`
(matches dispatch); HEAD at start `595696157860f904d5f0be6fd4b4f4c57631f052` (= BASE); porcelain 266.

## Rulings (verbatim, 76-REVIEW-GAPS-RULINGS.md, a3a482ceb0)

- **GR76-01** Selected: "Fix in a gap plan (Recommended)". Option text: "Add plan 76-10: a cited
  digest that is not a 64-char lowercase hex string is refused with the existing coded refusal
  ORIGIN_RECORD_UNKNOWN, before the comparison. Plants for null, empty, int, upper-case and a missing
  key, each asserting the coded refusal and never target-fetched." Implemented (Task 1).
- **GR76-02** Selected: "Accept; correct the record (Recommended)". Option text: "Keep the binding as
  ruled. In the gap plan, correct the docstring, record R018/R019 as unreachable through the read
  model next to the R048 note, and add a test pinning the READ_RECORDS_NOT_BOUND refusal for such a
  run. No code path changes." Implemented (Task 2).
- **GR76-03** Selected: "Keep as ruled (Recommended)". Option text: "G76-02 stays as worded. Record
  this as an observation the developer has seen; the pin test stays." The developer has seen GI-03
  and the 76-08 R043 observation and kept G76-02 as worded: R043 and its pin test
  `test_an_unruled_trailing_code_resolves_through_r043_as_ruled` are unchanged (no line of that test
  touched; `removed=0`).

**Carried, not asked, not fixed here:** GI-01 (uncoded wrong-type/empty shapes, IN-02 lineage; the
uncoded JSONDecodeError for unparseable fixture bytes is recorded in the read-model docstring, not
pinned), GI-02 (null and duplicate condition codes), GI-04 (AUTHORITY_GAP / NOT_APPLICABLE
first-code keying), GI-05 (a differing well-formed digest off the fetched path reads synthetic
silently; the GR76-01 check tests shape only), GI-06 (placeholder prefix match, IN-05), GI-07
(shard-1 `seconds`; ORIGIN_FIXTURE_NOT_BOUND shadowed through the read model). Nothing in this plan
touches them.

**Supersedes:** this SUMMARY supersedes 76-09-SUMMARY's out-of-scope sentence that a BLOCKED run whose
fixture manifest is unreadable carries a "sentinel digest"; the trace shows the stored digest is the
real corpus digest. The 76-09 files are left unedited (agent pick (not a ruling), plan-check Info 2).

## Task 1: wrong-shape cited digest refused (GR76-01, D5LABEL-02)

**RED** (tests written first, src at BASE; `76-10-red.txt`, exit 1, `3 failed, 54 deselected`):
- `tests/test_demo5_labels.py::test_a_cited_digest_of_the_wrong_shape_is_refused`, first plant
  (None) on the plain run with the planted digest: `E       Failed: DID NOT RAISE <class
  'hayes_verify.demo5_labels.LabelRefused'>` at `tests\test_demo5_labels.py:1092` (the
  `pytest.raises` in `_refusal_of`).
- `tests/test_demo5_read_model.py::test_a_cited_digest_of_the_wrong_shape_is_refused_by_the_read_model`:
  `AssertionError: ('None', 'retained', False, 'ReadModelRefused')`, `_build` raised
  `ReadModelRefused("READ_OUTPUT_INVALID: $.controls[14]: ... 'target-fetched' ... is not valid under
  any of the given schemas")` instead of `LabelRefused`.
- The load-bearing test also failed by a real assertion, `Failed: DID NOT RAISE` at
  `tests\test_demo5_labels.py:403` (`_code_of`, the armed leg), before reaching the setattr; it was
  not an AttributeError, and it is not reported as the RED line.

**GREEN.** `_SHA256_HEX_PATTERN: Final[str] = r"[0-9a-f]{64}"` beside `_CONTROL_ID_PATTERN`;
`_cited_digest_well_formed(value: object) -> bool`; `_cited_kind` reads
`cited = entry.get("content_sha256")`, calls the helper by its module-global name and raises
`LabelRefused(ORIGIN_RECORD_UNKNOWN, f"record {entry['evidence_record_id']} cites no well-formed
content digest")`, then keeps its logic, passing `cited` to the unchanged `_replaced_by_retained_set`.
A GR76-01 docstring paragraph follows the R76-P3 paragraph. No import added.

**Plants** (each deep-copied and asserted to differ from the original): None, `""`, `5`, the entry's
own digest upper-cased, the key deleted. Paths, each refused `ORIGIN_RECORD_UNKNOWN` with the detail
containing the record id and `well-formed content digest`:
- fetched path: plain run + `retained_set_sha256 = "a"*64` (033/EV-0017); retained run without the
  set; retained run with the set;
- strict paths (agent pick): plain run, null digest (033/EV-0017); retained run, non-workflow
  EMS-CTRL-009/EV-0001.
Unplanted baselines asserted first: plain + planted digest 033 `synthetic fixture`; retained 033
`target-fetched` with and without the set (equal to § Pre-registered figures).

**Disarm / restore** (`test_the_cited_digest_shape_rule_is_load_bearing`, `monkeypatch` parameter,
`setattr(labels, "_cited_digest_well_formed", stand_in)` returning True, then `monkeypatch.undo()`):
- armed: all five plants on plain + planted digest refused `ORIGIN_RECORD_UNKNOWN`;
- disarmed: all five read EMS-CTRL-033 `target-fetched` (GW-01 reproduced; equals the pre-registered
  disarmed row);
- restored: all five refused `ORIGIN_RECORD_UNKNOWN` again; unplanted 033 still `synthetic fixture`.
The disarm flipped and the restore flipped back.

**Read model**: each plant on 033/EV-0017 of the retained run (with the set and with
`retained_set=None`) and of the plain run, rebound with `_rebound`, makes `_build` raise exactly
`labels.LabelRefused` with code `ORIGIN_RECORD_UNKNOWN`; never READ_OUTPUT_INVALID, never KeyError.

**Task 1 verify** (`76-10-t1.txt`): `exit=0`, `57 passed in 4.86s`; helper grep `1`; rebinding grep
`0`; label-text grep `3`; `bs 0`; `removed=0`; ruff `All checks passed!`.

## Task 2: R018/R019 record corrected and pinned (GR76-02, D5READ-01)

`test_a_run_blocked_on_its_fixture_corpus_is_refused_not_bound(tmp_path, monkeypatch)` drives
`blocked_fixture_unreadable` and `blocked_corpus_mismatch` through `test_run_service_entry._drive`,
calling `monkeypatch.undo()` straight after each drive, reads the records with
`demo5_run_fixtures._records(..., clean, None)` and asserts, for each: terminal BLOCKED with
`SVC_FIXTURE_MANIFEST_UNREADABLE` / `SVC_FIXTURE_CORPUS_MISMATCH`; no package; stored
`fixture_corpus_sha256` is not 64 zeros and `fixture_manifest_bound(manifest, clean)` is True (the
real clean corpus digest); with the mismatch corpus manifest bytes `_build` is refused
`READ_RECORDS_NOT_BOUND`; contrast leg (agent pick): with the clean bytes it builds, BLOCKED, the
expected reason code, `run_state.row_id` `R015`, `placeholder_controls` 030, 052, 062, 075. All equal
§ Pre-registered figures.

- Pin result **before** the docstring edit: `1 passed in 0.72s` (`76-10-pin-before.txt`). Not RED:
  the behaviour already existed ("No code path changes").
- Pin result **after** the docstring edit: passed, inside the Task 2 verify's `45 passed`.

Docstring: the G76-03 bullet's "sentinel digest" sentence replaced by the corrected R018/R019
sentence (real digest; `_resume_drift`'s 64-zero digest is the fresh resume manifest's, never
stored; READ_RECORDS_NOT_BOUND for any parseable other manifest; uncoded parse failure for
unparseable bytes, carried, not ruled); "A retained set given for a non-SEALED run is still
ignored" kept. The WR-01 bullet gains the R018/R019 sentence directly after the R048 sentence, with
the GR76-02 selection and the pin test name. The test module docstring gains one appended sentence
(plan-check W1).

**Task 2 verify** (`76-10-t2.txt`): `exit=0`, `45 passed in 4.61s`; `sentinel digest` `0`; `R018`
`2`; `R019` `2`; `one_bullet 1`; `SVC_FIXTURE` `0`; `removed=0`; ruff `All checks passed!`; `bs 0`.
AST comparison (HEAD was still BASE):

```
./.venv/Scripts/python.exe -c "import ast,subprocess; p='src/hayes_verify/demo5_read_model.py'; base=subprocess.run(['git','show','HEAD:'+p],capture_output=True,check=True).stdout.decode('utf-8'); work=open(p,'rb').read().decode('utf-8'); trees=[ast.parse(s) for s in (base,work)]; [t.body.pop(0) for t in trees]; print('ast_equal', ast.dump(trees[0])==ast.dump(trees[1]), 'doc_changed', base!=work)"
ast_equal True doc_changed True
```

`test_the_read_model_never_spells_a_label_text`, `test_the_read_model_reads_no_planning_record_and_no_store`,
`test_each_demo5_module_is_pure` and `test_each_demo5_module_closure_matches_its_pin` passed unedited.

## Task 3: closures, recount, commit, governance set, demo0

- **No existing assertion changed** (D76-03): `git diff -U0` over both test files before commit
  showed `removed=0`; every hunk is an addition. The three label strings are byte-unchanged (grep `3`).
- **Closures**: `measured_closure("demo5_labels")` and `measured_closure("demo5_read_model")` each
  equal their unchanged `CLOSURE_PINS` entry (`equal_pin True` twice, `76-10-closures.txt`).
- **Recount**: collect-only over shard-1's ten files: `216 tests collected` (exit 0). shard-1
  `collected` 212 -> 216, `unsharded_collected` 9868 -> 9872 (written by code, `indent=2`, LF);
  `seconds` and `tests/suite_estimates.json` not edited. Matches the derived 216 / 9872.
- **Pre-commit gate**: ruff over the four edited code files `All checks passed!`;
  `tests/test_lint_line_length_regression.py` `8 passed`.
- **Governance verify set** (76-09's command, file for file, run after the code commit, one
  background process): exit `0`, `940 passed in 354.99s (0:05:54)` (`76-10-verify.txt`,
  `76-10-verify.exit`). Shard line after: `216 9872 True`.
- **demo0 after-run** (background, one process, after the verify set, at `81b9e312c5`). Both
  baseline files present with the expected sha256 values:
  `76-03-demo0-before-ids.txt` `9cfd758edf03e489362fe160c92841c975062361e129f07afb649e3552b88eb4`,
  `76-03-demo0-files.txt` `994776303119fad2ec49cdc04250dff847f05477f31cd5ea4ac296ea37529556`.
  Result: pytest exit `1`, `3 failed, 1148 passed in 3074.56s (0:51:14)`. The failing ids are
  exactly the three baseline ids:
  - `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
  Neither env-bound determinism id failed; the output has no `TimeoutExpired` (count 0). Subset
  check: `new []`, `subset_exit=0`.

## Agent picks (not rulings)

Each of the following is an agent pick (not a ruling), as listed in the plan's § objective:
- Strict placement: the shape check at the top of `_cited_kind`, on every cited entry and path; the
  planner measured strict and narrow both at 54 passed over the labels and read-model files, and
  strict changed no existing test outcome here either (57 passed with every pre-existing test green).
- The missing key read with `entry.get("content_sha256")`, refused coded, not KeyError.
- The refusal detail `record <evidence_record_id> cites no well-formed content digest`.
- The helper `_cited_digest_well_formed` with `_SHA256_HEX_PATTERN`; no import added.
- The R018/R019 pin built from existing helpers (`_drive`, `_records`); no fixture builder edited.
- "Another corpus" is the mismatch corpus manifest, plus the clean-bytes contrast leg.
- Docstrings name rows R018 and R019, not the `SVC_*` strings.
- The governance verify set is 76-09's.
- The plant helper kept local in each test file; plant markers `UPPER_CASE` / `MISSING_KEY` are
  sentinel objects in the ordered `WRONG_SHAPE_PLANTS` mapping (None first).

## Deviations from Plan

None - plan executed exactly as written. No STOP rule fired.

## Threat surface

No new surface beyond the plan's threat model. No tracking file (STATE, ROADMAP, REQUIREMENTS) was
written and no requirement ticked; the orchestrator writes tracking by hand.

Scratch directory: `C:/Users/OMack/AppData/Local/Temp/claude/s/883216480345/scratchpad/7610`.
