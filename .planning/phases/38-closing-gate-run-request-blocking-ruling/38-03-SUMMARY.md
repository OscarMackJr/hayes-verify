---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 03
subsystem: testing
tags: [gate-01, run-request, closed-schema, no-run]
requires: [38-02]
provides:
  - docs/demo3/RUN_AUTHORIZATION_REQUEST.json (+ .schema.json, .md)
  - tests/demo3_run_request_builder.py (build_run_request, build_request_schema, render_request_markdown, write_request_files, authorizing_text_problems, approval_text_problems)
affects: [38-04, 38-07]
key-files:
  created:
    - tests/demo3_run_request_builder.py
    - tests/test_demo3_run_request.py
    - docs/demo3/RUN_AUTHORIZATION_REQUEST.json
    - docs/demo3/RUN_AUTHORIZATION_REQUEST.schema.json
    - docs/demo3/RUN_AUTHORIZATION_REQUEST.md
  modified:
    - tests/suite_shards.json
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md
requirements: [GATE-01]
completed: 2026-10-11
---

# Phase 38 Plan 03: Run-authorization request Summary

One builder-made request record (with closed schema and rendered view) sets Run A and Run B side
by side with identical fields, copies every figure and the target from committed records, labels the
target a proposal, leaves the owner slot NOT_GIVEN, and states that it authorizes no run.

## Commits
- 0ba871f83a feat(38-03): request, schema, view, builder, 8 tests, shard row
- 481660952d docs(38-03): task 1 ledger
- ba84eaed8e test(38-03): nine more tests (17 total)
- 586288f091 docs(38-03): task 2 ledger

## File sha256
- docs/demo3/RUN_AUTHORIZATION_REQUEST.json 7571ec3cc64d0d558117f4164a2d27a130e4756f003ce778dcac3899ff2d9cf0
- docs/demo3/RUN_AUTHORIZATION_REQUEST.schema.json 36fda2f607d95163390be6ce64579f66aef6c36d57d4d0b1abb0cd66da6ac4c2
- docs/demo3/RUN_AUTHORIZATION_REQUEST.md ac82120864dc7bff688b4a88eb15ecbe11a34fdcb61d3e4797d89df622679394

## Results (pytest's own lines)
- Task 1 verify (`-rA`): `8 passed in 4.85s`
- Task 2 verify (`-rA`): `17 passed in 5.56s`; 17 PASSED lines by node id
- Pin run (run_request, run_request_endpoints, w1_reach, w1_request, demo2_layer_confinement,
  suite_shard_partition, demo1b_consumption_record, lint_line_length_regression,
  aa4_suite_credential_sweep, demo3_fixture_run_file_hygiene): `145 passed in 220.54s (0:03:40)`
- Acceptance command 1 printed `NO_RUN_AUTHORIZED ['RUN_A', 'RUN_B'] 0 0 11 NOT_GIVEN PROPOSAL -- NOT CONFIRMED`
- Acceptance command (Task 2) printed `[] True 2`
- `git diff --quiet 684d236359 HEAD -- src CLAUDE.md .gitignore pyproject.toml docs/demo1a docs/demo1b`: EXIT=0
- `git diff --name-status 684d236359 HEAD -- docs/demo3`: exactly three `A` lines (the request files)
- ruff on the two Python files: `All checks passed!`; `_reach_offenders` on each: `{}`
- Request files: no CR byte, exactly one trailing LF

## Measured vs pre-registered (all equal)
Eight digests (EXPECTED_COUNTS ae2c49c0, POST_CRITERIA 8c42d504, PACKAGE 94826fc0, TEST_ONLY a11b01b2,
COMPARISON 63c12343, DESIGN_RECORD 275c8f5c, W1 3791ab58, transport 47b45c97); live_reachable 0 and 0
(21 of EMS_NOT_APPLICABLE_RULE_ABSENT); fixture_evaluable 0 and 16; count pairs 0/16 DIFFER, 16/16,
0/0, 0/0 AGREE; differ_marks 18 and 0; control_total 21; four limitation codes; target
https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7,
TARGET-riskmvp-live, labels `Full profile: 21 controls` / `All six classes`, pinned_on 2026-09-27;
row-class control counts 15, 2, 1, 1, 1, 1. Measured in the plan only as checks: 57 object nodes
(undeclared-key sweep), longest source_code 33, longest limitation code 56.

## Deviations from Plan

1. **Helpers placed earlier.** `authorizing_text_problems` and `approval_text_problems` were written
   into the builder in Task 1 (it is one file), not added in Task 2; the Task 1 commit therefore
   contains them. Their RED disarms were still done in Task 2 against the committed bytes.
2. **Pair count.** My own first draft of `test_request_digests_equal_committed_files` expected 12
   `{path, sha256}` pairs; the record holds 11 (phase_34, post_criteria, observed, two goldens,
   consumption record, acceptance packet, transport, profile, W1, design record). Corrected in the
   test before the first commit; not a plan figure.
3. **Task 1 RED shape.** With `_agree` disarmed, the changed-commit case was still refused by the
   separate CLAUDE.md commit check, so the test failed on the changed-target-id case with
   `DID NOT RAISE` (recorded in the ledger). A named test failing on its own assertion, so a valid RED.
4. **Background-run shape.** The pin run was started with `&` inside a `run_in_background` call
   (standing rule 6 forbids the trailing ampersand); it completed correctly and was waited on to its
   final summary line, with 0 test processes left. Noted for the record only.
5. Both on-disk disarms of Task 2 were permitted by the runtime; no in-memory substitution was used.

## Auth gates
None.

## Known Stubs
None. Run B's `Not known.` and `NOT_KNOWN` are the stated outcome, not placeholders.

## Threat Flags
None. No network surface, auth path, endpoint or file-access change. The builder imports only
stdlib `copy`, `hashlib`, `json`, `re`, `pathlib`, `typing` and two sibling helpers;
`import_problems(..., strict=True)` on it is `[]`. The target repository was never looked up,
resolved or contacted; the consumption record was read as bytes only.

## Tracking state
Porcelain count is N0 (267) at HEAD after the last commit; this uncommitted SUMMARY makes it 268.

## Self-Check: PASSED
Created files exist; commits 0ba871f83a, 481660952d, ba84eaed8e, 586288f091 are in history; no test
process left running.
