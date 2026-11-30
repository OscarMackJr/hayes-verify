---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 07
subsystem: run-service EMS pin / WSPLIT-01 retirement
tags: [re-pin, SC3, DPIN-01, DPIN-02, WSPLIT-01, R67-03, R67-09, D67-04, D67-08, X67-07, X67-08, X67-09]
requires: ["C67-P 321e9d0a4f (67-06)", "C67-R2 e02f8faa8d (checkpoint 2)", "67-PREREG-2.md", "X67-02..09"]
provides: ["docs/ems_v2/ems_v2_pin_split_retired_record.md (WSPLIT-01 retirement record)", "tests/test_v67_repin.py: 3 SC3 nodes (11 in all)", "D67-04 restructure of authorization / applicability_pin / entry_sources"]
affects: [67-08, 67-11, 67-12]
tech-stack:
  added: []
  patterns: ["RED by assertion (record absent) before the record is written", "one apply script, once-only exact replacement", "AST predicate on an in-memory source string for the load-bearing leg", "module source exec'd in memory with a planted triple (rebinding leg)"]
key-files:
  created:
    - docs/ems_v2/ems_v2_pin_split_retired_record.md
  modified:
    - tests/test_v67_repin.py
    - tests/test_run_service_authorization.py
    - tests/test_run_service_applicability_pin.py
    - tests/test_run_service_entry_sources.py
    - tests/suite_shards.json
decisions:
  - "No ruling was made here. The plan applied R67-03, R67-09, D67-04 and D67-08 (D67-08 is an agent pick, not a developer ruling)"
requirements-completed: []
metrics:
  tasks: 2
  files: 6
  completed: 2026-11-29
---

# Phase 67 Plan 07: WSPLIT-01 retired -- one 2.0.3 pin governs control selection and applicability -- Summary

WSPLIT-01 is retired by a committed record: `docs/ems_v2/ems_v2_pin_split_retired_record.md` (3784 bytes, sha256
`fad824b850ba8c6929347eb5bd751b6ac18af201e1a5271e0c3086a03e398c1f`, LF, ASCII). A named test,
`tests/test_v67_repin.py::test_one_2_0_3_pin_governs_control_selection_and_applicability`, proves that one pin
governs both control selection and applicability. Its load-bearing leg is
`test_the_one_pin_derivation_is_load_bearing`. The three test modules with old-pin assertions were restructured
per D67-04: they now compare with the superseded set. `test_each_pin_is_checked_in_its_own_place` is GONE. All of
this is one commit, C67-T `2df4ee02fc04ecf97077fd3e32cb17fee1e8fe35`, which also carries the re-recorded shard
counts.

## Values and rulings

- Rule: `.planning/v6.6-DISPATCH-RULE.md`, sha256 `2b91fb9453675976a2c85e646e89c0b175b84b5e01e9157f966ba4b6b4664330`.
- PLAN sha256 `34a3e142d563c29ea0e94f21eda58223145df0701fe7be5e18b9392b8485d850` (measured, matched).
- P0 `bed63b0bfd852f8ff650ecaa330dcc268aa5b18d`. PLANS_COMMIT `89b2ffca2d11ae7fc6c98de17ebf10d5991eeb76`; `git rev-list HEAD | grep -cx` = 1.
- PLAN_BASE `aa768a0a6f5e2471c0756dca03d325749511e7ed`.
- C67-R2 `e02f8faa8d1616d067b4b0473095ef56eed930fc`. C67-P `321e9d0a4f41c13f6c511d1816d547e8911dfdf1`.
- Checkpoint 1 (assumed per R67-02, confirmed): `**Selected (verbatim):** "New profile file (Recommended)"`, `grep -cx` = 1.
- R67-03, "Keep names, one source (Recommended)".
- R67-09, "docs/ems_v2/ + test_v67_repin (Recommended)".
- D67-04 (67-CONTEXT.md, verbatim): "**D67-04 -- One constant set plus a refused superseded set.** One 2.0.3 constant
  set in `src/hayes_verify/run_service_request.py` is used by both the request check and applicability (today:
  `CONFIRMED_*` :93-94 and `APPLICABILITY_*` :95-99, the WSPLIT-01 pair). The 62a8955 / 26197f68 values survive only
  as a named superseded set that the stop refuses. The byte-pinned DEMO-1A constants
  (`demo1a_applicability_resolution.CONFIRMED_EMS_PIN`, `fixture_package_launcher.BOUND_AUTHORITY_BLOB`) stay 62a8955
  as DEMO-1A history, and `test_injected_constants_equal_their_sources` (tests/test_run_service_request.py:661-675) is
  restructured rather than having its values swapped. [Selected: "One set + refused old set (Recommended)"]"
- D67-08 (67-CONTEXT.md, verbatim; **an agent pick, not a developer ruling**): "**D67-08 -- Dated history stays as
  written.** Agent pick (not a ruling), same instruction. Records that describe DEMO-1A or v6.5 as they were (the
  DEMO-1A certification and acceptance docs, the demo3 run-request and design docs,
  `docs/ems_v2/ems_v2_pin_split_record.md`) are not rewritten; the WSPLIT-01 retirement is a new record. Any file that
  a test reads as live state and that changes with the re-pin (for example the 3 `tests/fixtures/demo1a/golden/
  phase26-*/package.json` goldens, `scripts/preflight.ps1:39`, `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` feeding
  W01's `bindings.ems_pin`) is not "history": it is regenerated or edited only under a DOUT-01 per-file ruling, or
  left unchanged with the reason recorded."
- Execute rulings applied: X67-02 (the ` M tests/demo3_run_request_draft.py` exemption; its porcelain line is
  unchanged), X67-03 (900 s, on mains), X67-07 (the retained_gaps null-binding node is DERIVED by import), X67-08
  (serial groups, 900 s each, 3,600 s for the slow files), X67-09 (the three demo0 environmental reds).

## Commits

| Commit | Name-status |
|---|---|
| `2df4ee02fc` C67-T `feat(67-07): retire WSPLIT-01 -- one 2.0.3 pin governs control selection and applicability (SC3; R67-03, R67-09)` | `A docs/ems_v2/ems_v2_pin_split_retired_record.md`, `M tests/suite_shards.json`, `M tests/test_run_service_applicability_pin.py`, `M tests/test_run_service_authorization.py`, `M tests/test_run_service_entry_sources.py`, `M tests/test_v67_repin.py` (6 paths, no deletions) |
| this SUMMARY | `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-07-SUMMARY.md`, alone |

The entry_sources change is a hand edit of a regen-harness candidate path. C67-T is the first change to that file
since the Phase 64 admission. 67-08 adds its `ADMISSION_CHAIN` row `(ENTRY_SOURCES, 2df4ee02fc04ecf97077fd3e32cb17fee1e8fe35, R67-03)`.

## Task 1: RED, then the record, then GREEN

**RED** (`67-07-red.txt`): `PYTEST_EXIT=1`, `1 failed, 10 passed in 0.35s`. The run had the 3 new nodes in
`tests/test_v67_repin.py` and no record on disk.
- The one FAILED node is `test_the_wsplit_retirement_record_states_the_retirement`. It failed on
  `AssertionError: WindowsPath('.../docs/ems_v2/ems_v2_pin_split_retired_record.md')` from its `is_file()` assert.
- The ImportError/AttributeError/NameError/collection count was 0.
- The two new one-pin nodes PASSED over C67-P.

**Record.** `67-07-record.py` wrote the record once. It refuses to overwrite an existing file.
- It copied the `profile_digest` from the one `**Digest shown:**` line of the CP2 record and checked it against
  the 2.0.3 profile's sha256: `7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`.
- It read the C67-R2 and C67-P hashes from git.
- It printed `WROTE 3784 fad824b8...`.

**GREEN** (`67-07-green.txt`): `PYTEST_EXIT=0`, `11 passed in 0.37s` (8 from 67-06 plus 3). Further checks:
- `retired: WSPLIT-01` counts 1.
- `HISTORY_UNCHANGED`: `ems_v2_pin_split_record.md` and `EMS_2_0_3_PIN_RECORD.md` are unchanged since P0 and in the
  worktree.

What the new nodes check:
- `test_one_2_0_3_pin_governs_control_selection_and_applicability` has three legs:
  - **AST:** `one_pin_problems(source) == []`, meaning `EMS_PIN_2_0_3` is assigned once as a 3-string tuple and
    each of the six live names once as `EMS_PIN_2_0_3[i]`. Each 2.0.3 string occurs once (1/1/1).
  - **Behaviour:** a 2.0.3 request passes stage 2, and the old commit with the v2 path gives
    `SVC_EMS_PIN_SUPERSEDED`. It uses `_pinned_records` / `_wanted`, imported from
    `test_run_service_applicability_pin`. `entry._pinned_records_bound` accepts the pinned 2.0.3 records and
    refuses the same records citing the superseded triple.
  - **Rebinding:** the module source with the triple replaced by a planted triple is exec'd in a fresh namespace in
    memory. Both families, `CONFIRMED_*`/`AUTHORITY_PATH` and `APPLICABILITY_*`, equal the planted triple. The
    planted module's stage 1 and stage 2 accept a planted-pin request, the live module refuses it with
    `SVC_EMS_PIN_MISMATCH`, and the live module is unchanged afterwards.
- `test_the_one_pin_derivation_is_load_bearing`: `CONFIRMED_EMS_COMMIT: Final[str] = EMS_PIN_2_0_3[0]` is
  re-literalised in an in-memory copy of the source. That gives exactly `["CONFIRMED_EMS_COMMIT is not
  EMS_PIN_2_0_3[0]"]` (one problem), the commit string count becomes 2, and the original still gives `[]`. Nothing
  is written.
- `test_the_wsplit_retirement_record_states_the_retirement` checks:
  - the heading;
  - the 15 `## Facts` lines in order, built from literals plus `APPROVED_PROFILE_DIGEST`;
  - that no CR is present;
  - that the C67-R2 and C67-P hashes are named;
  - the history record path;
  - the `## Verify-first condition` and `## Superseded prose` headings;
  - the EVER-01 record path, which exists;
  - that the history record's sha256 is equal at HEAD, at P0 and in the worktree (via `git show`).

## Task 2: the D67-04 / SC3 restructure

`67-07-apply.py` applied every edit by once-only exact replacement and printed `DRY_OK`, then `APPLY_OK`.
- **authorization:**
  - The `basis["ems_pin"]` assert now compares with `SUPERSEDED_EMS_COMMIT`.
  - `REFUSAL_CODES` is 22 in both the length assert and the set-length assert.
  - `SUPERSEDED_EMS_COMMIT` is imported.
- **applicability_pin:**
  - `_v1_citation()` is built from `SUPERSEDED_EMS_COMMIT` / `SUPERSEDED_AUTHORITY_PATH` / `SUPERSEDED_AUTHORITY_BLOB`.
  - The three `!=` asserts compare the live `APPLICABILITY_*` family with the superseded set, and one added assert
    ties the family to `EMS_PIN_2_0_3`.
  - The unused `AUTHORITY_PATH`/`CONFIRMED_*` imports were dropped.
  - The entry two-cite pins (`_citation_source_problems`, `APPLICABILITY_NAMES`, `V1_NAMES`) are byte-unchanged.
- **entry_sources:**
  - The launcher agreement compares the launcher's `(CONFIRMED_EMS_PIN, EMS_APPLICABILITY_AUTHORITY_PATH,
    BOUND_AUTHORITY_BLOB)` with the superseded triple, `SUPERSEDED_EMS_COMMIT` among them.
  - `_split_record_lines()` is now built from string literals equal to the history record's lines as written. Two
    literal constants were added: `HISTORY_PROFILE_BLOB` and `HISTORY_APPLICABILITY_BLOB`.
  - The load-bearing split-record leg swaps those two literals. The live blobs are now equal, so the old swap would
    have been a no-op.
  - `test_each_pin_is_checked_in_its_own_place` and its two helpers were deleted. The helpers, `_v1_citation` and
    `_applicability_pin`, were used nowhere else.
  - The two WSPLIT-01 comments, the section header and the launcher comment, now say the split is retired and
    point to the retirement record.
  - The three `test_the_pin_split_record_*` tests PASS over the unedited history record.

## Collect and shard counts (R66-D13)

- One background whole-tree `--collect-only -q` gave `PYTEST_EXIT=0`, 304 file lines and 9452 nodes.
- `67-07-shards.py` (the 67-06 script, docstring line changed) wrote shard-6 3428 -> 3430 and
  `unsharded_collected` 9450 -> 9452. Shards 1 to 5 are unchanged at 57 / 1534 / 1628 / 1498 / 1305.
- The delta is +2: +3 in `test_v67_repin.py` (8 -> 11) and -1 GONE in `test_run_service_entry_sources.py` (13 -> 12).
- A re-run reproduced delta 0 (`SHARDCOUNT_OK`).
- `test_suite_shard_partition.py`, including `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`,
  PASSED in group D and again after the commit.

## Targeted judgement over the whole 67-FILESET.txt (X67-08)

There were 35 serial background runs, using 67-06's spec reordered so the crash matrix runs last:
- group A (38 run_service files): 230 s;
- group B (closing packets): 755 s;
- group D: 341 s;
- 25 per-file demo0 runs;
- 6 mutation-kill files, each with a 3,600 s cap;
- the crash matrix: 322 s.

Every run had `PROCS_BEFORE=0 POWER=True`. None was killed. The longest was `test_demo0_terminal_determinism.py` at
1439 s, under its 3,600 s cap. The total was 5049 s. The non-crash outputs are concatenated in
`67-07-set.txt`, and the crash matrix output is in `67-07-crash.txt`.

`67-07-judge.py` gave `JUDGE_OK`. It judged **3086 nodes**, which equals the fileset's 3086 collected in the
measured collect: **2412 PASSED, 674 FAILED**.

| Red class | Count |
|---|---|
| 67-PREREG-2.md cause DERIVED | 668 |
| 67-PREREG-2.md cause HARNESS (`test_ems_v2_output_regen.py`: every_admitted_output, admission_chain_is_load_bearing) | 2 |
| X67-07 DERIVED by import (`test_run_service_retained_gaps.py::test_the_null_binding_set_refusal_is_load_bearing`) | 1 |
| X67-09 pre-existing environmental (R66-C01..C03), FAILED in BASE65 | 3 |
| Unregistered | 0 |

- **X67-09 same-cause check.** The E lines now are the E lines that the R66-C01..C03 questions quote for BASE65:
  - R66-C01: `registry/real_repository_onboarding_pilot_authority.json classified 'UNRESOLVED', expected CANDIDATE`.
  - R66-C02 and R66-C03: `assert ['ems_commit'...IES_MODIFIED'] == []`, with 3 items.
  - All three are in BASE65's FAILED list.
- **Every 67-07 SEMANTIC node turned green.** The 9 nodes 67-06 left (3 applicability_pin, 1 authorization, 5
  entry_sources minus the GONE one) PASSED, as did the 67-06 allowlisted node
  `PASSED tests/test_run_service_authorization.py::test_all_refusal_codes_are_pairwise_distinct_and_equal_their_names`
  (count 1).
- **Every other must-pass node PASSED:** every SCHEMA node, every request/store_journal SEMANTIC node, and the three
  new nodes.
- **The GONE node is absent from the run** (node-id count 0 in `67-07-set.txt`), and its `def` counts 0.
- **The two 67-06 pre-commit nodes PASSED** both before and after C67-T: crash
  `test_every_swept_src_file_matches_its_head_blob` and `test_the_manifest_untracked_files_are_pinned`.
- **Forbidden-file reds: 0.** No chain, pins or v6 closing-packet node is red; group B gave `115 passed`.
- **Census tests are green after the new docs file:** `test_demo1b_acceptance_gate_record.py`, all `test_demo0_*.py`
  except the three X67-09 nodes, and every `docs/ems_v2/` lister.
- **Post-commit re-check** (`67-07-postcommit.txt`): `test_v67_repin.py`, the untracked-manifest node and
  `test_suite_shard_partition.py` gave `23 passed`, `PYTEST_EXIT=0`.

## Lint (`67-07-lint.txt`)

- `ruff check` over the 4 edited Python files gave `All checks passed!`. The first pass on `test_v67_repin.py`
  reported S102 (exec) and PIE810. I fixed both by hand, without `--fix`: `# noqa: S102` with a reason, following the
  `test_demo1b_github_transport.py` precedent, and a tuple `startswith`.
- `tests/test_lint_line_length_regression.py`: `8 passed`, `PYTEST_EXIT=0`.

## Delta checks (after C67-T)

- PORC_SAME: 268 lines, `cmp` equal to `67-07-porc-before.txt`.
- REFS_SAME: origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- CHECK66: `PLANS 34`, `PROBLEMS 0`.
- `git diff --name-only HEAD -- src tests schemas docs` prints only the X67-02 path `tests/demo3_run_request_draft.py`.
- 0 venv python processes remain.
- Since PLAN_BASE, `src`, `schemas`, `scripts`, `.gitignore`, `tests/test_ems_v2_output_regen.py` and both history
  records have 0 changed paths.
- Every SCRATCH script has `grep -c '\.\./ems'` = 0:
  - `67-07-record.py` `c3ec49c5bcd93ca755dccef97779a7c033a71f79052d81040c441976b4f9cf5e`
  - `67-07-apply.py` `2eb8a699768c682986ed8a1a275dbdd7fc7cf7fc46c54b3da23ad798b77e77c3`
  - `67-07-shards.py` `98c64779b916d4e8f81f370d3490af18a97466ce6eb333755f15d7fa16cc6b5a`
  - `67-07-judge.py` `cd9b5d37fbe1e085b374866e39bd9352e67cc20742cb36f9f368c36c1a3e0e5f`
  - `67-07-x08.sh` `4db3ff479575ac623c95021a0771b09079cf0b8bc1794ab0319d5c95d4f6b248`
- Hand-revert backups: the HEAD bytes of the five existing files are in `$SCRATCH/67-07-<name>.before.bytes`, each
  `cmp`-equal to the worktree at the start. They were not used.

## Deviations from Plan

1. **The plan's applicability_pin acceptance grep reads 11, not 0, and every one of the 11 is pre-registered
   DERIVED.** The Task 2 verify counts failures matching `test_run_service_applicability_pin.py::test_the_`, and
   that pattern also matches 11 nodes that 67-PREREG-2.md classes `cause=DERIVED`:
   - `test_the_exact_type_check_is_load_bearing[*]` (10);
   - `test_the_verify_applicability_binding_check_is_load_bearing`.

   67-06 saw the same 11 red. The plan's own STOP rule allows DERIVED reds, so I did not treat this as a STOP. The
   real criterion holds: every SEMANTIC node of the three files PASSED, and authorization and entry_sources have 0
   failures. **The orchestrator should confirm this reading.**
2. **The plan's verify one-liner mis-parses on this machine.** `sed 's/^[^:]*:FAILED //'` over two
   `grep`ed files cuts the filename prefix at the drive-letter colon of the Windows SCRATCH path. As written it prints
   674 spurious `UNREGISTERED` lines. Re-run with `grep -h`, it prints exactly 4 `UNREGISTERED` lines: the X67-07
   node and the three X67-09 nodes, which the one-liner does not know about. The judge script covers all four.
3. **X67-08 was applied to 67-07.** The dispatch put it in force for this plan; the ruling text names 67-06, 67-11
   and 67-12. So the targeted run was the 35 serial groups, not two runs. The required `67-07-set.txt` is the
   concatenation of the 34 non-crash outputs.
4. **The lint file's last line is `PYTEST_EXIT=0`.** The line-length test's summary `8 passed in 2.77s` is the line
   before it, and ruff's `All checks passed!` comes first.
5. **The record script was edited after it wrote the record.** Its `../ems` guard assertion held the literal
   token, so its first NO_EMS_TOKEN count was 1. I changed only that literal to `b".." + b"/ems"`. The record bytes
   do not depend on it: the script now refuses with `RECORD_REFUSED exists`, and the recorded sha256 is the one
   printed at write time.
6. **Additions beyond the spec.**
   - The one-pin test's applicability leg builds the superseded citation from `request_contract.SUPERSEDED_*` and
     imports `_pinned_records` / `_wanted` from the applicability-pin module; it does not copy them. Task 1 had to
     be green before Task 2 changed `_v1_citation`.
   - The record test also asserts the C67-P hash and the `## Superseded prose` heading.
   - The authorization and applicability edits carry one-line D67-04/D67-05 comments.
7. **X67-02:** the pre-existing ` M tests/demo3_run_request_draft.py` is exempt, and its porcelain line is unchanged
   (PORC_SAME).

## Threat register (T-67-07-01..07)

- T-01: both one-pin nodes PASS, and the load-bearing leg gives exactly one problem.
- T-02: the three split-record tests PASS from literals, and `HISTORY_UNCHANGED`.
- T-03: the record test PASSES.
- T-04: the GONE `def` count is 0 and its node id count is 0.
- T-05: the verify-first heading and the EVER-01 path are asserted.
- T-06: `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` PASSES.
- T-07: no census red.

## Known Stubs

None.

## Self-Check: PASSED

- `docs/ems_v2/ems_v2_pin_split_retired_record.md` and `tests/test_v67_repin.py` are in C67-T.
- `2df4ee02fc` is in `git log`.
- SCRATCH holds `67-07-red.txt`, `67-07-green.txt`, `67-07-collect.txt`, `67-07-set.txt`, `67-07-crash.txt`,
  `67-07-judge.txt`, `67-07-lint.txt` and `67-07-postcommit.txt`.
