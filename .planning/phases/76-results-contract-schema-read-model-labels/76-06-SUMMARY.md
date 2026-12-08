---
phase: 76-results-contract-schema-read-model-labels
plan: 06
subsystem: demo5-read-model
tags: [D5READ-01, D5READ-02, D5SEM-03, D5SCH-01, D5SCH-02, D5LABEL-01, D5LABEL-02, D5LABEL-03, D5GOV-01, D76-04, D76-08, D76-09, D76-14, D76-17, R76-P1, R76-P4]
requires:
  - "76-03: demo5_semantics (load_table, lookup, UnknownToken, outcome_display), tests/test_demo5_purity.py, the demo0 baseline"
  - "76-04: demo5_labels (run_label, evidence_origins, placeholder_controls, placeholder_label_problems), tests/demo5_run_fixtures.py"
  - "76-05: docs/demo5/RESULTS.schema.json, tests/test_demo5_results_schema.py (extra_key_problems, percent_problems, object_paths)"
provides:
  - "src/hayes_verify/demo5_read_model.py: build_results, results_problems, ReadModelRefused, SCHEMA_PATH, RECORD_KIND (Phase 77 renders only what build_results returns)"
  - "tests/test_demo5_read_model.py: order_problems, round_trip_problems, label_text_problems, store_read_problems"
affects: [77, 78]
tech-stack:
  added: []
  patterns: ["the read model validates its own output against the canonical schema and refuses on failure", "every carried token resolved through the ruled table with no default"]
key-files:
  created:
    - src/hayes_verify/demo5_read_model.py
    - tests/test_demo5_read_model.py
  modified:
    - tests/test_demo5_purity.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "R76-P1 applied: demo5_read_model joins the narrowed purity check with its own closure pin"
  - "R76-P4 applied: D5SCH-02 closes partially; its read-model clause closes here, the rendered-Markdown clause is carried to Phase 77 SC"
  - "agent picks (not rulings): inputs as bytes; the category key; displays carried, not filled; the binding refusals"
metrics:
  completed: 2026-12-07
  tasks: 4
  files: 5
---

# Phase 76 Plan 06: Pure read model over the run records Summary

`demo5_read_model.build_results` takes one run's records as bytes and returns the canonical results.
Its 21 rows follow `manifest.control_ids`, and every source value is carried verbatim. Each carried
token resolves to its ruled table row, with no default. The run label and each control's evidence
origin come from `demo5_labels`. The output is validated against `docs/demo5/RESULTS.schema.json`
before it is returned, and a failure is refused with `READ_OUTPUT_INVALID`.
`tests/test_demo5_read_model.py` holds 22 named tests, and every plant was observed firing.

BASE `5f95a459b8934a425da5acfbbdc0187f729269ff`. The plan sha256
`050faeffe46df0816573b67b7d9d2c619b5173ff77c38fce8daf1a4d1fac130b` matched at the start. PORC0 266.

## Commits

| Task | Commit | Content |
|------|--------|---------|
| 1-4 | `e2cd9c0f1a` | `feat(76-06): pure read model over the run records, rows in manifest order, values verbatim, schema-validated (D5READ-01, D5READ-02, D76-04, D76-08, D76-17)`. Audit: `A` for `src/hayes_verify/demo5_read_model.py` and `tests/test_demo5_read_model.py`; `M` for `tests/suite_estimates.json`, `tests/suite_shards.json` and `tests/test_demo5_purity.py`; nothing else. Porcelain after it: 266. |
| -- | this commit | `docs(76-06): summary`, this file alone |

## Rulings applied

- **R76-P1**, selected "Narrow + pin closure (Recommended)". `demo5_read_model` was added to
  `EXPECTED_MODULES`. Its `CLOSURE_PINS` entry was copied verbatim from § Pre-registered figures.
- **R76-P4**, selected "Carry to Phase 77 SC (Recommended)". **D5SCH-02 closes partially in Phase
  76.** The schema clause closed in 76-05, and the read-model clause closes here
  (`test_no_percentage_sits_beside_an_outcome_in_the_results`). The rendered-Markdown percentage
  clause is carried to Phase 77's success criteria. This plan does not claim D5SCH-02 complete.
  ROADMAP and REQUIREMENTS were not edited; the orchestrator records the carry by hand.
- Milestone rulings, as dispatched: Q2 "Fixtures + one real render (Recommended)", Q7 "Disclose +
  label per control (Recommended)", Q10 "Store + retained set, read-only (Recommended)" and Q11
  "Named list governs (Recommended)". Under Q10 the read is Phase 78's. This plan reads no store
  and nothing under the v6.7 run directory.

## Pre-registered figures: reproduced

`test_the_read_model_reproduces_the_pre_registered_rows` asserts every figure below, and it passes.
Each row equals the plan's table and the orchestrator's pre-registered file
(`scratchpad/7606-preregistered.txt`). The blocked row is included.

| Run | run_state | reason / stopped_at / cause / accounting | rows by table row | placeholder_controls | events |
|-----|-----------|-------------------------------------------|-------------------|----------------------|--------|
| plain | R014 | R028 / R035 / R068 / R067 x21 | R059: 009 010 012 013 014 015 018 019 022 039; R001: 011 017 020 021 042 079; R055: 030 052; R056: 062; R057: 075; R058: 033 | 030 052 062 075 | RECEIVED .. SEALED (7) |
| retained | R014 | R028 / R035 / R068 / R067 x21 | as plain, except R001: 011 017 020 021 079 and R061: 042 | 030 052 062 075 | as plain |
| failed | R016 | R023 / R034 / R042 / R037 x21 | R037: all 21 | 052 062 075 | as plain, ending FAILED (7) |
| blocked | **R015** | **R020 / R031 / R068 / R036 x21** | **R036: all 21** | 030 052 062 075 | **4, ending BLOCKED** |

Other figures:
- Non-null `unresolved_condition`: plain has 11 (011 017 020 021 030 033 042 052 062 075 079), and
  retained has the same 10 without 042.
- Two cited records: 011, 022 and 039.
- Every sealed row has `input_problem` null, `applicability_source` `EMS_AUTHORITY`,
  `authority_gap_reason` null and exactly one condition code.
- The failed and blocked terminals have `package_sha256` null and no package. The sealed terminals'
  digests equal the sha256 of the package and manifest bytes.
- The retained 042 `mismatch_detail` is `{"expected": "[\"checkov\"]", "observed":
  "sha256:e45d04b5...cead5", "read": "workflow file text at the pinned SHA"}`, and it equals the package's.

## Observed plants and codes

### Task 1

The RED evidence is the in-memory load-bearing legs and the exact-code refusals below, each observed
firing on its plant. A ModuleNotFoundError was never recorded as RED.

- **Order** (`order_problems`):
  - Rows reversed: 20 problems, the first `row 0 is EMS-CTRL-079, the manifest has EMS-CTRL-009`.
  - Row 5 dropped: `20 rows for 21 manifest controls`, then `row 5 is EMS-CTRL-015, the manifest has EMS-CTRL-014` and onward.
  - Package controls reversed with the digest rebound: the results equal the unreordered results
    (plain and retained).
  - Manifest rotated by one with the digest rebound: the rows follow the rotation.
- **Round trip** (`round_trip_problems`). Each plant gives exactly one problem:
  - 042 `observed` truncated: `EMS-CTRL-042 mismatch_detail differs from its source`
  - 011 given a second code: `EMS-CTRL-011 condition_codes differs from its source`
  - failed `cause_code` lowercased: `run cause_code differs from the terminal`
  - blocked `reason_code` set to None: `run reason_code differs from the terminal`
  - 009 `content_sha256` with one digit changed: `EMS-CTRL-009 cited_records differs from its source`
- **Schema**:
  - `run.run_id` `maxLength: 3`: `ReadModelRefused` code `READ_OUTPUT_INVALID` (`$.run.run_id: 'SVC-...' is too long`).
  - `note` on `run`: `$.run: Additional properties are not allowed ('note' was unexpected)`.
  - `note` on a control row: `$.controls[0]: {...} is not valid under any of the given schemas` (the `oneOf`).
  - Root `coverage_ratio`: `$: Additional properties are not allowed ('coverage_ratio' was unexpected)`.
- **Unknown tokens** (`UnknownToken`, raised by `demo5_semantics.lookup` and not caught):
  - 009 `NOT_A_RULED_CODE`: code `SEMANTICS_UNKNOWN_TOKEN`, key `('control_result.outcome', 'PASS', 'NOT_A_RULED_CODE')`.
  - 011 trailing `lowercase_trailing_code`: code `SEMANTICS_UNKNOWN_TOKEN`, key
    `('rationale.condition_codes.trailing_applicability_code', 'lowercase_trailing_code', None)`, via R043.

### Task 2

**RED.** The test was written first and run against the Task 1 module, which had no step 2. It
failed at its first `pytest.raises`, the `manifest_sha256` plant:
`E       Failed: DID NOT RAISE <class 'hayes_verify.demo5_read_model.ReadModelRefused'>`
(`tests\test_demo5_read_model.py:203`, `1 failed, 10 passed in 4.49s`). After step 2 was added,
each plant raised by its own code, and the unplanted plain, retained and failed records built:
- READ_RECORDS_NOT_BOUND:
  - terminal `manifest_sha256` digit: "the terminal's manifest digest is not the manifest given"
  - retained `package_sha256` digit: "the terminal's package digest is not the package given"
  - terminal `run_id` character: "the terminal run id is not the manifest's". The terminal carries
    `run_id`, so no plant on the package was needed.
  - a package given for the failed run: "the terminal's package digest is not the package given".
    The digest check fires before the presence check.
  - the failed run's last event set to SEALED: "the last event's state is not the terminal state"
- READ_CONTROL_SET_DIFFERS:
  - a package control removed: "the package control ids are not the manifest's"
  - an accounting row removed: "the accounting control ids are not the manifest's"
- READ_ACCOUNTING_DISAGREES:
  - 009 accounting outcome set to FAIL: "the accounting row of EMS-CTRL-009 differs from the package"
  - 011 accounting `unresolved_condition` changed: "the accounting row of EMS-CTRL-011 differs from the package"

### Task 3

- **D76-04.** The retained 009 with `cited_records: []` raises `LabelRefused` `ORIGIN_NO_EVIDENCE_CITED`
  ("control EMS-CTRL-009 cites no record").
- **D76-17.**
  - The retained run gives equal rows with and without `retained_set`.
  - EV-0018's index origin flipped: `ORIGIN_RETAINED_DISAGREES`.
  - The plain run given the retained pair: `ORIGIN_RETAINED_WITHOUT_DIGEST`.
- **Labels.**
  - plain: `fixture`, `labels.RUN_LABEL_FIXTURE`.
  - retained with no record: `unmatched`, `labels.RUN_LABEL_UNMATCHED`.
  - A record with a changed `run_id`, consumption `not json`, and a JSON list `[1, 2]` each give `unmatched`.
  - `write_matching_record(..., "RSA-DEMO5-TEST-01")`: `authorized`, with the text formatted from the
    record and the authorization id `RSA-DEMO5-TEST-01`. The authorized text has no `live`.
  - A matching record given to the plain run leaves case a.
- **D76-09.** The planted `fixture_statement` (the unmatched label text plus a suffix) and the planted
  `known_limitations` are carried verbatim, and the label stays `RUN_LABEL_FIXTURE`.
- **Origins.**
  - retained: 14 synthetic fixture, 2 target-fetched (033, 042), 1 mixed (039) and 4 supplied
    placeholder (030, 052, 062, 075).
  - plain: 17 synthetic fixture and 4 supplied placeholder.
  - Every synthetic or placeholder `origin_display` holds `not a finding about the target`.
  - Every NOT_EVALUATED row has a null origin.
- **D5LABEL-03.** A terminal label without `EMS-CTRL-030, ` gives `READ_PLACEHOLDERS_DISAGREE` ("label
  omits placeholder EMS-CTRL-030"). The failed run carries 052, 062 and 075 without refusal.
- **Output text.**
  - Banned word: a planted `fixture_statement` gives `planted: spells the banned word`.
  - Percent: a planted `outcome_display` `PASS 50%` gives `percent after 'PASS' ...` and `number percent '50%' ...`.
  - Both sweeps are empty over all four real outputs.
- **Per-path extra key.**
  - Object paths per output: plain 81, retained with the matching record (authorized) 81, failed 46 and blocked 46.
  - The schema has 10 object nodes, and every node fired. `extra_key_problems` returned `[]`.
- **D76-14.** No string constant of the module holds a ruled label text or `live`. A planted
  constant holding the fixture label gives `label text at line 353`.
- **Store read.** The module has no `.planning` string and no `run_service_` import, and it has one
  `read_bytes` (on `SCHEMA_PATH`) and one `Path(...)`. The plants:
  - `'.planning/x'`: `planning string at line 353`
  - a second read: `2 read_bytes calls`, `read_bytes not on SCHEMA_PATH at line 353` and `2 Path constructions`
  - a `run_service_store` import: `run_service import run_service_store`

## Verify outputs

- Task 1: `exit=0`, `10 passed in 3.07s`. The test-def grep printed 10, the src grep 0 and the
  fragment grep 0, and ruff printed `All checks passed!`.
- Task 2: `exit=0`, `11 passed in 1.21s`. The test-def grep printed 11 and the refusal-code grep 12,
  and ruff printed `All checks passed!`.
- Task 3: `exit=0`, `22 passed in 3.06s`. The test-def grep printed 22. The hardcoded-target grep
  printed `:0` for both files, and the label-text grep 0. ruff printed `All checks passed!`.
- Governance verify set (step 3), one background process: exit `0`, `905 passed in 352.71s (0:05:52)`.
- Commit gate: ruff `All checks passed!` on the three Python files, and
  `tests/test_lint_line_length_regression.py` `8 passed in 2.95s`.
- Byte check: none of the three Python files contains U+2028, U+2029, U+0085 or CR.

## Closure pin (R76-P1)

The closure was measured on the real module before the pin was written, and it equals the
pre-registered pin. `module_problems` returned `[]`.
- `tops`: `__future__ collections datetime errno hashlib hayes_verify json jsonschema os pathlib re
  referencing tempfile typing`.
- `first_party` (17): the 15 of demo5_labels, plus `hayes_verify.demo5_read_model` and
  `hayes_verify.demo5_semantics`.
- `dynamic`: `hayes_verify.aa4_run_record_sink:open`.

`tests/test_demo5_purity.py` passes alone (`10 passed in 0.99s`), including
`test_each_demo5_module_is_pure[demo5_read_model]` and
`test_each_demo5_module_closure_matches_its_pin[demo5_read_model]`.

## Shard and estimates

- **Lightest shard.** `suite_shard_tools.lightest_shard` gave `shard-1` (2992.53 s), the pre-registered one.
- **Estimate.** From the file's own single-file run: `tests/test_demo5_read_model.py`, `22 passed in 2.90s`.
- **Recount.** A collect-only over shard-1's file list gives `collected` 172 -> **196**. That is 22
  new tests plus the 2 new `[demo5_read_model]` purity cases. `unsharded_collected` moved by the same
  delta, 9828 -> **9852**, and the sum check prints `True`. Each JSON grep line ends `:1`.
- The collect-only covered shard-1's whole file list, `tests/test_v67_outcome_record.py` included.
  That file was collected but not run.

## demo0 after-run (step 4, checker warning 4)

- **Baseline files.** Neither was edited, and both sha256 values match the 76-03 SUMMARY:
  - `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/7603/76-03-demo0-before-ids.txt`:
    `9cfd758edf03e489362fe160c92841c975062361e129f07afb649e3552b88eb4`
  - `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/7603/76-03-demo0-files.txt`:
    `994776303119fad2ec49cdc04250dff847f05477f31cd5ea4ac296ea37529556`
- **After-run:** exit `1`, `3 failed, 1148 passed in 2798.45s (0:46:38)`. The failing ids are the
  same three as the baseline:
  - `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
- **Subset check:** `new []`, `subset_exit=0`.
- **Env-bound timeout ids.** Under the 76-03 ruling "Commit 76-03; carry as env-bound debt
  (Recommended)", neither determinism id failed. The output has no `TimeoutExpired`, so there is no
  failure line to quote.

## Deviations from Plan

1. **[Rule 3 - lint] `Sequence` from `collections.abc`.** The plan's import list names `typing`.
   ruff reports UP035 for `typing.Sequence`, so `Sequence` is imported from `collections.abc`.
   `collections` is already in `ALLOWED_TOPS` and in the pre-registered closure `tops`, so the pin
   is unchanged.
2. **The run-id binding check covers the events.** The package record carries no `run_id`, so the
   "package when present" clause is applied only when the key exists. The events' `run_id` values
   are checked against the manifest's as well.
3. **Task 1 and Task 2 states.** The module was written whole, and then step 2 was removed by code
   for the Task 1 state. Task 2's RED therefore ran against a module without step 2, and step 2 was
   re-inserted from the saved copy. Only the tests' order of evidence depended on this.
4. **The estimate run in the foreground.** The plan says to run the single-file estimate in the
   background. It took 2.90 s, under the dispatch's one-minute rule, so it ran in the foreground.

## Agent picks (not rulings)

- **Inputs as bytes.** The manifest digest is computed in `build_results`, and the terminal's
  digests are checked. The bound fixture manifest is an input. Agent pick (not a ruling), as the
  plan states.
- **Category key.** As the plan states. Agent pick (not a ruling), with one addition: on an
  AUTHORITY_GAP outcome, `authority_gap_reason` is resolved as the category qualifier (R008-R010).
  On any other outcome it is resolved through its own field rows (R066), since the table has no
  non-null row for that field. The fixtures do not exercise this branch.
- **Displays carried, not filled.** Agent pick (not a ruling), as the plan states.
- **Binding refusals** and their order. Agent pick (not a ruling), in their own task (checker
  warning 8).
- **NOT_EVALUATED rows.** `outcome` and `unresolved_condition` are carried from the accounting row.
  `condition_codes`, `mismatch_detail`, `input_problem`, `applicability_source` and
  `authority_gap_reason` are null, and `cited_records` is empty. Agent pick (not a ruling).
- **Unparseable consumption bytes.** They are passed to `run_label` as they are, so they give case b
  (R76-P2). Agent pick (not a ruling).
- The function, helper, test and refusal-code names.

## Known Stubs

None.

## Self-Check: PASSED

- `src/hayes_verify/demo5_read_model.py` and `tests/test_demo5_read_model.py` exist at `e2cd9c0f1a`.
- `e2cd9c0f1a` is in `git log`.
