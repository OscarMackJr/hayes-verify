---
phase: 36-collectors-evaluators-21-controls
plan: 06
subsystem: testing
tags: [seam-isolation, evaluator-output-schema, hygiene, eval-03, red-ledger]
requires:
  - phase: 36-05
    provides: degraded-input matrix and chain legs
provides:
  - tests/test_demo3_seam_isolation.py (8 test functions, 13 items)
  - docs/demo3/EVALUATOR_OUTPUT.schema.json and tests/demo3_evaluator_output_builder.py
  - tests/test_demo3_evaluator_output.py (7 test functions)
  - tests/test_demo3_layer_hygiene.py (4 test functions)
key-files:
  created:
    - tests/test_demo3_seam_isolation.py
    - tests/demo3_evaluator_output_builder.py
    - docs/demo3/EVALUATOR_OUTPUT.schema.json
    - tests/test_demo3_evaluator_output.py
    - tests/test_demo3_layer_hygiene.py
  modified:
    - src/hayes_verify/demo3_control_evaluators.py
    - tests/suite_shards.json
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
key-decisions:
  - "R36-E5 (5f75342037): the word tests is swept by position"
  - "R36-E6 (6c4c7b621b): file text is carried as its sha256 digest; control characters are JSON-escaped"
  - "R36-E7 (4b84500e72): the two schema REDs are in-memory"
metrics:
  commits: 5
  completed: 2026-10-07
---

# Phase 36 Plan 06: Seam isolation, evaluator-output contract and hygiene Summary

EVAL-03: a closure walk with the launcher's own analyser proves the tests-only applicability seam is
unreachable from every demo3 src module, with six planted import forms; a closed evaluator-output schema
rejects a seam-stamped result where a live result is required, with its negative control; the Phase 36
files are swept clean of the banned tokens; stage 1's regression sample is within the known failures.

## Commits

- `da0316cc5e` test(36-06): `A` tests/test_demo3_seam_isolation.py, `M` tests/suite_shards.json.
- `360cff3b4e` fix(36-06): `M` src/hayes_verify/demo3_control_evaluators.py alone (R36-E6).
- `47881c7cbd` test(36-06): `A` docs/demo3/EVALUATOR_OUTPUT.schema.json, `A` tests/demo3_evaluator_output_builder.py,
  `A` tests/test_demo3_evaluator_output.py, `M` tests/suite_shards.json.
- `fbdf93755b` test(36-06): `A` tests/test_demo3_layer_hygiene.py, `M` tests/suite_shards.json.
- `2a724b28a8` docs(36-06): the ledger alone, 140 added, 0 removed.

## Measurements

AST test-function counts: seam_isolation 8, evaluator_output 7, layer_hygiene 4. The closure-walk planted
parametrisation collects 6 items. The R36-E5 test body holds the four ruled planted cases inside the one
function; results: `import tests` fires; a `"tests"` path-segment constant in a non-demo3 source does not fire
(the ruled boundary); a `"tests"` constant in a demo3-named source fires; a seam-module name as a string
constant in a non-demo3 source fires. Five more import forms (dotted, from-import, from-dotted, alias, dynamic
first argument) each fire.

Closure per demo3 module (top-level names): `demo3_comparison_kinds` `__future__`, `json`, `typing`;
`demo3_control_collectors` `__future__`, `hashlib`, `json`, `typing`; `demo3_control_evaluators` `__future__`,
`hashlib`, `hayes_verify`, `json`, `typing`; `demo3_support_derivation` `__future__`, `typing`. None reaches a
tests-only name; dynamic sites 0. The only `TEST_ONLY_SEAM` constant in src is
`demo3_control_evaluators.py` line 64. The seam supplier exists only at `tests/demo3_applicability_seam.py`.

Schema: `$id` `https://hayes-verify.example/demo3/evaluator_output.schema.json`, sha256
`5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776`, 17976 bytes, no carriage return. Top level
`{$schema, $id, $ref: #/$defs/fixture_result, $defs}`. Wrapper property names: `control_id`, `control_result`,
`unresolved_condition`, `applicability_source`, `mismatch_detail`, `input_problem`; `mismatch_detail` has
`read`, `expected`, `observed`; `unresolved_condition` has `control_id`, `condition_code`, `detail`. The
applicability-source marker enum is built from `APPLICABILITY_SOURCES`: `EMS_AUTHORITY`, `TEST_ONLY_SEAM` (plus
null) in `fixture_result`; `live_result` admits only the const `EMS_AUTHORITY` (or null). Both variants carry an
`allOf` rule: an outcome in PASS, FAIL, HUMAN_REVIEW_REQUIRED requires a non-null marker. The frozen
`control_result` is copied with the full transitive closure of the contract definitions it references (12
definitions) byte for byte but for the reference-prefix rewrite; the copies equal their source in
`test_the_committed_schema_is_the_builders_output`.

Stamped-result rejection: the live variant's `const` refuses a seam-stamped PASS, FAIL, HUMAN_REVIEW_REQUIRED
and UNSUPPORTED wrapper; the same wrapper stamped `EMS_AUTHORITY` validates (negative control), as do all 21
real-authority wrappers; a positive outcome with a null marker fails both variants. Proven by
`test_a_seam_stamped_result_is_rejected_where_a_live_result_is_required` and
`test_a_positive_outcome_requires_an_applicability_stamp`. Pool: 193 wrappers (clean 21, mismatch 16, unruled 9,
degraded 126, real-authority 21).

## Test runs (final summary lines)

- `tests/test_demo3_seam_isolation.py`: `13 passed in 1.50s`; with the shard partition `24 passed in 2.43s`.
- `tests/test_demo3_evaluator_output.py`: `7 passed in 85.60s (0:01:25)` (over 60 s, run in the background).
- `tests/test_demo3_layer_hygiene.py` with the shard partition: `15 passed in 2.16s`.
- Shard partition, `tests/test_demo3_w1_reach.py` and `tests/test_demo2_layer_confinement.py` before Task 3's row:
  `1 failed, 28 passed in 90.86s`; the one failure named the hygiene file as on disk and unassigned.
- After the src edit: surface, boundaries, control_evaluators, degraded_inputs, chain_load_bearing:
  `390 passed in 106.35s (0:01:46)`.
- Stage-1 sample (1), the eleven Phase 36 test files: `458 passed in 262.03s (0:04:22)`.
- (2) boundaries, layer confinement, w1 reach, support derivation, expected counts, shard partition,
  line-length gate, credential sweep: `115 passed in 517.55s (0:08:37)`; known-failure check
  `failed=0 parsed=0 unknown=[] errors=0`, exit 0.
- (3) every `tests/test_demo0_*.py`: `2 failed, 1117 passed in 4493.90s (1:14:53)`; known-failure check
  `failed=2 parsed=2 unknown=[] errors=0`, exit 0 (the two known determinism ids).
- Known-failure script negative controls: planted-unknown exit 1, planted-known exit 0.
- The stray run from the classifier denial (`1 passed in 91.71s`) ran against the unmodified schema and is not a
  RED.

## Deviations from Plan

**Stops and rulings (four stops, all by design notes the orchestrator decided or by developer ruling).**
1. R36-E5 (`5f75342037`): 6 `"tests"` path-segment constants in pre-existing non-demo3 src modules (84 files
   walked, 0 seam-name hits) made the plan's name sweep red on the unmodified tree. Ruled "Split by position
   (Recommended)"; implemented as ruled, inside the one test function, keeping eight functions and six planted
   items.
2. A guard-hook denial of one Bash call: `DENIED: Use ./.venv/Scripts/python.exe, never bare python (T-1-28).`
   It was caused by a stray trailing probe line of mine that was never part of the plan; nothing ran; not
   retried in any form; the orchestrator directed resumption.
3. R36-E6 (`6c4c7b621b`): the control 042 mismatch wrapper carried the workflow file text (four newlines) and
   failed the plan's guarded schema. Ruled "Digest, not text (Recommended)"; one src edit (commit `360cff3b4e`).
   `rationale.summary` takes its text from the detail dict `_mismatch_detail` returns, so the one edit covered it.
4. A classifier denial of an Edit that temporarily widened the schema's live const (`Permission for this action
   was denied by the Claude Code auto mode classifier. Reason: [Security Weaken].`). Not retried. R36-E7
   (`4b84500e72`) ruled "In-memory REDs": the two schema REDs are in-memory, a departure from the plan's
   "edited working tree" wording. The schema file was never weakened.

**Orchestrator-decided implementation choices (not rulings).** `seam_reach_problems` resolves its default set at
call time so the emptied-set RED is a genuine in-memory rebind; the builder copies the full transitive closure of
the frozen `control_result` definitions; `test_no_property_name_is_a_forbidden_word` sweeps outside the frozen
copies with no exemption and exempts exactly `rationale` and `summary` inside them, with a planted forbidden name
inside a frozen copy still reported.

**Other.**
- The R36-E6 src edit reaches `hashlib` and `json` through the sibling modules (`collectors.hashlib`,
  `kinds.json`) because the module surface test pins this module's direct import tops.
- The planted-undeclared-key RED is shown by disarming the plant in memory (the plan writes it as a planted
  key; the schema is not weakened). Its failure line is `AssertionError: ()`.
- The frozen-copies-equal-source proof and the R36-E6 assertions sit inside the plan's seven functions, not new
  ones. Task 2's manifest row for the hygiene file was held to Task 3's commit.
- `git diff --stat f5460cdd54 HEAD -- src` lists exactly `demo3_control_evaluators.py` (18 insertions, 2
  deletions): the R36-E6 edit. `git diff --quiet HEAD -- src docs/demo3` exits 0.

## Threat Flags

None. The new files import no `subprocess`, `socket` or `urllib`, write nothing under `evidence/` or
`generated/`, and reach no network. The src edit removes repository text from evaluator output and adds no
surface. T-36-48 stays accepted and carried forward to Phase 37.

## Known Stubs

None.

## Self-Check: PASSED

Five commits exist and each name-status listed exactly its files; S5 printed `EXIT=0` and the conftest check
`0` after each; the porcelain count was 266 after each commit; the schema sha256 equals the value above; no
test process alive. The ledger commit shows 0 removed lines. This file is written last and left untracked.
