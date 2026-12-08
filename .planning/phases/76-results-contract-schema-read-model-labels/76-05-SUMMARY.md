---
phase: 76-results-contract-schema-read-model-labels
plan: 05
subsystem: demo5-results-schema
tags: [D5SCH-01, D5SCH-02, D5GOV-01, D76-05, D76-08, R76-P4]
requires:
  - "76-03: docs/demo5/SEMANTICS_TABLE.json (the 7 categories), demo5_semantics.lookup"
  - "76-04: demo5_labels (case names, origin labels, label texts), the pre-registered figures"
provides:
  - "docs/demo5/RESULTS.schema.json: the canonical results schema the 76-06 read model validates against"
  - "tests/test_demo5_results_schema.py: extra_key_problems, percent_problems, valid_instances, object_paths (76-06 and Phase 77 import them)"
affects: [76-06, 77]
tech-stack:
  added: []
  patterns: ["conditional rules as discriminated oneOf of closed variants, no if/then/else", "instance-level extra-key plant at every object path, every schema object node seen firing"]
key-files:
  created:
    - docs/demo5/RESULTS.schema.json
    - tests/test_demo5_results_schema.py
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "R76-P4 applied: D5SCH-02 closes partially in Phase 76; the rendered-Markdown clause is carried to Phase 77 SC"
  - "conditional rules as discriminated oneOf variants (agent pick (not a ruling), checker warning 5)"
metrics:
  completed: 2026-12-07
  tasks: 2
  files: 4
---

# Phase 76 Plan 05: Canonical results schema Summary

`docs/demo5/RESULTS.schema.json` is the Draft 2020-12 schema of the canonical results JSON that the
76-06 read model will emit and validate itself against (D76-08). Every object level is closed, no
property name is score-shaped, and the two conditional rules (run label, control row) are
discriminated `oneOf`s of closed object variants, so the schema has no `if`, `then` or `else`.
`tests/test_demo5_results_schema.py` holds 10 named tests, each rule with a planted control that
was observed to fire.

BASE `cc948ff10a`. Plan sha256 `9d31532133324df465b775cd4574772346c2564af9aaa99c6bb0eb8bc4552277`
matched at the start. PORC0 266.

## Commits

| Task | Commit | Content |
|------|--------|---------|
| 1-2 | `9df2e9af2d` | `feat(76-05): canonical results schema, closed at every level, no score-shaped property (D5SCH-01, D5SCH-02)`. Audit: `A` for `docs/demo5/RESULTS.schema.json` and `tests/test_demo5_results_schema.py`; `M` for `tests/suite_estimates.json` and `tests/suite_shards.json`; nothing else. Porcelain after it: 266. |
| -- | this commit | `docs(76-05): summary`, this file alone |

## Rulings applied

- **R76-P4** (76-PLANNING-RULINGS.md), selected "Carry to Phase 77 SC (Recommended)". **D5SCH-02
  closes only partially in Phase 76.** Its schema clause (no score-shaped property) closes here;
  its read-model clause closes in 76-06, which applies `percent_problems` to the read model's
  output; its rendered-Markdown clause (no percentage beside an outcome or category word in the
  rendered Markdown) is carried to Phase 77's success criteria. This plan does not claim D5SCH-02
  complete, and it edited neither ROADMAP nor REQUIREMENTS.
- **Q3** "All except review supplements (Recommended)", **D76-05** (the schema lives in
  `docs/demo5/`) and **D76-08** (the schema is enforced in the read model and in tests; the tests
  carry the planted negative controls) as dispatched.

## The schema

- `$schema` `https://json-schema.org/draft/2020-12/schema`; `$id`
  `https://hayes-verify.example/demo5/READ_MODEL.schema.json` (neither `result` nor `evidence`);
  `check_schema` accepts it. Root required: `record_kind` (const `DEMO5_RESULTS`),
  `schema_version` (const 1), `run`, `controls`.
- **Object nodes: 10**, each `additionalProperties: false`: `/`, `/properties/run`,
  `/$defs/run_label_unauthorized`, `/$defs/run_label_authorized`, `/$defs/category_ref`,
  `/$defs/control_row_evaluated`, `/$defs/control_row_not_evaluated`, `/$defs/cited_record`,
  `/$defs/unresolved_condition`, `/$defs/mismatch_detail`.
- **`oneOf` nodes: exactly 2**, `/$defs/run_label` and `/$defs/control_row`. No `if`/`then`/`else`
  key anywhere.
- `category_ref.category` is the enum of the table's 7 categories in table order, and
  `evidence_origin` the enum of the four ruled origin labels; the test asserts both against
  `demo5_semantics.load_table()` and the `demo5_labels` constants.
- `unresolved_condition`, `mismatch_detail`, `condition_code`, `control_id` and
  `no_control_characters` copy the EVALUATOR_OUTPUT `$defs` as local `$defs`; there is no cross-file
  `$ref`. `docs/demo3/**` and `schemas/**` were only read.
- Written by code (`make_schema.py` in SCRATCH), UTF-8, LF, `json.dumps(indent=2) + "\n"`. The
  banned word grep prints 0.

## Named checks

| Test | What it observed |
|------|------------------|
| `test_the_schema_is_draft_2020_12_and_its_id_avoids_discovery_substrings` | passes |
| `test_every_object_schema_declares_additional_properties_false` | 10 nodes, all closed |
| `test_the_additional_properties_walk_is_load_bearing` | `additionalProperties` deleted from `run` gives `open object node: /properties/run`; a `properties` dict with no `type` added to `$defs/control_row` gives `properties without type object: /$defs/control_row` |
| `test_no_schema_property_is_score_shaped` | `[]` |
| `test_the_score_property_ban_fires_on_planted_properties` | root `coverage_ratio` gives `['coverage', 'ratio']`; `grade` in `control_row_evaluated` gives `['grade']`; a substring plant `passpercent` gives `['percent']` |
| `test_the_percent_sweep_fires_on_planted_text` | `PASS 50%` and `criterion matched (90 %)` are reported; `PASS (criterion matched)` is not; `unresolved: about half %` gives `percent after 'unresolved' at 0` (the token rule with no digit); both valid instances serialised give `[]` |
| `test_the_hand_built_instances_validate` | both validate; the enum cross-checks hold |
| `test_each_conditional_rule_rejects_its_planted_instance` | 12 plants, each differs from a base that validates, and each is rejected (one `oneOf` error each, below) |
| `test_an_extra_key_at_every_instance_object_path_is_refused` | `extra_key_problems == []` over **22 object paths** (instance A 15, instance B 7); all 10 nodes fired |
| `test_the_instance_extra_key_check_is_load_bearing` | see below |

**Conditional plants**, each rejected with `is not valid under any of the given schemas`:
authorized label with `authorization_id`, `target_repository` or `commit_sha` null (3); `fixture`
label with a string `authorization_id`; `unmatched` label with a string `commit_sha` (its unmatched
base validates); EVALUATED row with `evidence_origin` null, and with `origin_display` null;
NOT_EVALUATED row with `evidence_origin`, `origin_display`, `outcome` or `outcome_display` set (4),
and with a `cited_records` entry.

**Instance extra-key load-bearing plants:**
- `$defs/cited_record` set to `additionalProperties: true`: four `instance N accepted an extra key at
  [..., 'cited_records', i]` lines and `object node never fired: /$defs/cited_record`.
- every `cited_records` emptied: exactly `['object node never fired: /$defs/cited_record']`.
- an empty instance list: `no object paths`, then each of the 10 nodes as never fired.

The hand-built instances use the 76-04 measured values where one exists: the 042 `mismatch_detail`
`expected` `["checkov"]` and `read` "workflow file text at the pinned SHA", `ARTIFACT_NOT_OBSERVED`,
`PRESENCE_OBSERVED_HUMAN_REVIEW`, the outcomes, the retained and plain manifest digests and the
retained-set digest, the four origin labels, and the terminal's `KNOWN_LIMITATIONS` and
`SYNTHETIC_CONTROLS_LABEL`. The target, commit, run ids and authorization id are synthetic; no v6.7
value is hardcoded.

## RED evidence

1. **Schema absent** (the plan's allowed data-file RED): `9 failed, 1 passed in 0.46s`, each
   `FileNotFoundError: ... docs\demo5\RESULTS.schema.json`; the percent test, which does not read
   the schema, passed. Raw: `76-05-t1-red.txt` in SCRATCH.
2. **Assertion RED against a stub schema** (the dispatch rule): the generator's `stub` mode left
   `$defs/cited_record` open and let an EVALUATED row carry a null `evidence_origin`.
   `4 failed, 6 passed in 0.41s` (raw `76-05-t1-red-stub.txt`):
   - `test_every_object_schema_declares_additional_properties_false`: `AssertionError: /$defs/cited_record` / `assert True is False`
   - `test_the_additional_properties_walk_is_load_bearing`: `assert ['open object...cited_record'] == []`
   - `test_each_conditional_rule_rejects_its_planted_instance`: `AssertionError: EVALUATED row, evidence_origin null` / `assert [] != []`
   - `test_an_extra_key_at_every_instance_object_path_is_refused`: `Left contains 5 more items, first extra item: "instance 0 accepted an extra key at ['controls', 0, 'cited_records', 0]"`

   The real schema then replaced the stub (regenerated by the same script without `stub`). GREEN:
   `10 passed`.

## Verify

- Task 1: `exit=0`, `10 passed in 0.84s`; the def grep prints `10`; the one-liner prints
  `https://json-schema.org/draft/2020-12/schema False False False`; the banned-word grep `0`; the
  `if`/`then`/`else` grep `0`; ruff `All checks passed!`.
- Governance verify set (one background process): `76-05-verify.exit` = `0`,
  `861 passed in 996.64s (0:16:36)`. No failure, so no BASE before-run was needed.
- Byte check: neither new file contains CR, U+2028, U+2029 or U+0085.

## Shard and estimates (D5GOV-01)

- Lightest shard by `suite_shard_tools.lightest_shard`: `shard-1`, the pre-registered one.
- Estimate from the file's own single-file run: `10 passed in 0.84s`.
- Collect-only over shard-1's files plus the new one: `172 tests collected`. `collected` 162 ->
  **172**, `unsharded_collected` 9818 -> **9828**; the sum check prints `True`; each JSON grep line
  ends `:1`. `tests/test_v67_outcome_record.py` was collected only, never run.
- Both JSON files were rewritten by code from `.before.bytes` copies kept in SCRATCH.

## Deviations from Plan

1. **Second RED.** Beyond the plan's FileNotFoundError RED, a stub schema gave assertion-failure RED,
   as the dispatch requires.
2. **Plant count.** The first draft of the conditional test asserted 11 plants; § behavior lists 12
   (3 + 1 + 1 + 2 + 4 + 1). Corrected to 12 before GREEN (seen in the stub run).
3. **Extra assertions** beyond § behavior, all additive: the category, origin and case enums checked
   against the table and `demo5_labels`; `record_kind` const; a substring `passpercent` plant; a
   token-only percent plant; the percent sweep over the valid instances.
4. **Docstring wrap.** The reproduction command line was wrapped with a backslash to satisfy E501.
   `ruff format` was run on the test file only.

## Agent picks (not rulings)

- The file name `RESULTS.schema.json`, the `$id`, the field names and the record kind
  `DEMO5_RESULTS`. Agent pick (not a ruling), as the plan states.
- The extra banned segments `coverage`, `compliance`, `rate` and the fragment-built banned word.
  Agent pick (not a ruling).
- The nullable-object form `anyOf` of null and a `$ref`. Agent pick (not a ruling).
- Conditional rules as discriminated `oneOf`s of closed variants, no `if`/`then`/`else` (checker
  warning 5). Agent pick (not a ruling).
- The instance-level extra-key plant at every object path (checker warning 3). Agent pick (not a
  ruling).
- Field shapes the plan left open: `run_id` and `target_repository` copy the run-manifest schema
  patterns; `commit_sha` is 40-hex; `outcome` is null or the six-token enum; free text is plain
  `string`, with no control-character guard, so verbatim limitation text passes. Agent pick (not a
  ruling).
- Problem-message wording, the synthetic target, commit and authorization values. Agent picks (not
  rulings).

## Known Stubs

None. The RED stub schema was replaced before the commit.

## Threat Flags

None. The schema is data, and the test reads only in-repo files.

## Self-Check: PASSED

- Both created files exist; `9df2e9af2d` lists them as `A` and the two JSON files as `M`.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not written; no state, roadmap, requirements or phase
  SDK call was made.
