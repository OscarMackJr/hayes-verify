# Phase 57: Nyquist Validation of Phases 52, 53 & 55 - Research

**Researched:** 2026-11-19 at HEAD `c17c451e05` (full `c17c451e056a44b5874952cfb2e296e4a35bf8dd`)
**Domain:** planning-record validation: row-to-test mapping over two existing VALIDATION files, one N/A record, one P54_W4 record, one blocking residual checkpoint. Records only, no new test.
**Confidence:** HIGH on every measured figure below (each count, node id and command output was produced by the researcher at HEAD, by reading `git show HEAD:` bytes or by running a read-only record check). MEDIUM on the class judgements flagged in Open Questions. No pytest was run.

## Summary

This file is pre-registered ground truth. A planner or executor that later derives a different figure must
report the difference, not recompute this one away.

**Measured row counts (from file bytes, `git show HEAD:<path>`, parsed with the Per-Task table header
`Automated Command` and the manual table header `Why Manual`):**

| File | Bytes | LF | CR | Blob | Per-Task rows (lines) | Manual-only rows (lines) | Worktree equals HEAD |
|---|---|---|---|---|---|---|---|
| `53-VALIDATION.md` | 8546 | 93 | 0 | `d3c28d240ab0247d1101202a073a572e16ac9a08` | **14** (44-57), 10 cells each | **1** (80) | yes |
| `55-VALIDATION.md` | 9835 | 114 | 0 | `9b3417806bde8f46fa5aa37bbc8f2b2f44d5987f` | **19** (54-72), 10 cells each | **3** (93-95) | yes |

So 33 task rows plus 4 manual-only rows = **37 rows**. Phase 52 has no VALIDATION file (N/A record). Phase 54 is
excluded (P54_W4). Header lines: 53 table header at :42, manual header at :78; 55 table header at :52, manual
header at :91. Both files are LF only, so no CRLF hazard (unlike ROADMAP.md).

**Provisional class tally under D57-02, R54-01(b), R54-02(b)** (details in the row tables):

| Class | 53 task | 55 task | Manual-only | Total |
|---|---|---|---|---|
| MAPS (test-node, or record check / git leg that is the row's own command) | 6 | 11 | 0 | **17** |
| MEASURED (known HEAD-red, already ruled; not re-ruled) | 2 | 2 | 0 | **4** |
| MIXED (tests map; a named remainder is residual) | 0 | 3 | 0 | **3** |
| RESIDUAL (the whole row) | 6 | 3 | 4 | **13** |
| **All** | 14 | 19 | 4 | **37** |

Residual questions to put to the developer: 13 whole-row residuals plus 3 mixed-row remainders = **16**, one
per row, which is 4 `AskUserQuestion` calls of 4 (the tool limit).

Hazards, in order of consequence: (1) rows 53-06-02 (#10/#11, measured 1244.12 s) and the v6.1 packet nodes
are long; (2) every 55-04/55-05 row, 55-04-02, 55-06-02 and 55-08-02 rest on `tests/test_v62_closing_packet.py`
as repaired by `7475a20f81` after R; (3) `53-XF-CHECK` at HEAD prints `PROBLEMS 7` (C4, ruled) so rows 53-08-01/02
must be judged at fixed endpoints, which I measured; (4) the Phase 55 gate check prints `PROBLEMS 1` at HEAD
(post-REC ruling); (5) the repo guard counts any process whose command line contains "pytest" machine-wide.

**Primary recommendation:** six plans: 57-01 N/A + P54_W4 records and their check; 57-02 the map check (row data
pinned as code, `--self-test`, `--nodes`, `--map`); 57-03 orchestrator-run background node runs and record-leg
runs, committed as transcripts; 57-04 render the map; 57-05 packet writer and checkpoint check with rehearsal;
57-06 the blocking checkpoint (orchestrator-run, `autonomous: false`). Adapt Phase 54's committed machinery
(`runpy` import of `54-NYQUIST-CHECK.py.txt` for its loaders), drop `--apply`/`--cited` and every VALIDATION edit,
and write only inside `.planning/phases/57-nyquist-validation-of-phases-52-53-55/`.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

**D57-01:** "Re-run at a v6.3 commit (Recommended)".
- As Phase 54: the orchestrator runs every mapped node once at a recorded v6.3 commit. The runs are in the
  background and unpiped, with `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`, never
  `--basetemp`, and never two pytest processes at once.
- The transcripts are committed under the Phase 57 directory, with the run commit stated in each.
- Each mapped row cites its node's PASSED line from those transcripts. A FAILED or ERROR node does not map.
- The governed run at F is not used as per-node evidence.

**D57-02:** "As Phase 54 (Recommended)", which is R54-01(b) and R54-02(b), both ratified at the v6.2 gate
(`55-CHECKPOINT-CLOSING-GATE.md` § R54_01, § R54_02).
- A row maps through a committed record check only when the row's own command is that re-runnable check.
- A row is a residual, even if its record check passes, when its stated run, observation or ruling cannot be
  repeated. Examples: the EMS Records from the developer's own `!` output, the shard-3 run, the governed
  six-shard run, the timed build sample, the RED observation in 53-05-01, and the gate ruling at R.
- For a mixed row, the parts tests at HEAD settle are mapped. Only the part no test at HEAD can settle is the
  residual, and the map names the tests that settle the rest.

**D57-03:** "Accept / carry to audit (Recommended)".
- Each residual row gets one question with two options, in the Phase 54 shape: `Accept as ruled residual` and
  `Do not accept; carry open to the v6.3 milestone audit`.
- A row's status lives in the v6.3 map/checkpoint record, never in the 53/55 VALIDATION file. An accepted row is
  "residual, ruled"; a carried row stays open and is listed in Phase 58's re-verification and in the audit.
- Text typed under Other is recorded verbatim and never mapped onto an option.

**Already ruled, carried here (not re-asked):**
- Q6 "Records-only v6.3 (Recommended)": each plan has a `## Permitted paths (v6.3 dispatch rule)` section listing
  its `.planning/` paths, and cites `.planning/v6.3-DISPATCH-RULE.md` (checked by `56-DISPATCH-CHECK.py.txt` D4,
  which reads every `5[6-8]-*` PLAN).
- Q7 "Item forks now, sub-forks later (Recommended)".
- Q10 "Map rows, residuals to you (Recommended)": the 52 N/A record, the 53/55 map, residuals to the developer, and
  54 excluded, citing P54_W4.
- Q12 "That shape, 56-58 (Recommended)": v6.3 records live outside `phases/52-*`..`55-*`.
- CLAUDE.md § Human checkpoints: the residual checkpoint is never auto-approvable and never satisfied by
  agent-authored text. Until performed, the record says it has not been performed.

### Claude's Discretion
- The file names and layout of the records in this directory. For example: a 52 N/A record, a code-written map
  (as `54-NYQUIST-CHECK.py.txt --map`), the run transcripts, and a checkpoint record with its committed check.
- The plan split, provided the checkpoint plan is orchestrator-run and `autonomous: false`.
- How a row's test refs are read from its Automated Command cell. Rows with no named node (a scratch script, a
  bare file run) are classed by the planner under D57-02 and stated in the map.

### Deferred Ideas (OUT OF SCOPE)
None raised. Not in this phase: any edit under `src/`, `schemas/`, `tests/` or `scripts/`, or to `pyproject.toml`,
`.gitignore` or `CLAUDE.md`; any gap test; any edit under `.planning/phases/52-*`..`55-*` (including
`53-VALIDATION.md` and `55-VALIDATION.md`, SC4, Q12); any governed suite, run or gate packet (Q2, Q4); the
re-verification (Phase 58).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| LNYQ-01 | Phase 52 N/A record (records only); each Phase 53 and 55 VALIDATION row mapped to an existing passing node or committed record check, no new test; each unsettled row put to the developer at a blocking checkpoint, one question per row, never auto-approved, verbatim; Phase 54 rests on P54_W4, not re-mapped. [Q10] | § Row inventory (37 rows, classes, nodes); § Phase 52 N/A evidence; § P54_W4 citation; § Plan split; § Validation Architecture; § Threat model guidance |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat models:** every `mitigate` row must name an executable enforcing check (test function, schema
  constraint, or a command with its assertion) that exists or is created by a task in the same plan; otherwise
  `accept` with a rationale. A `checkpoint:human-verify` is valid, never satisfied by agent text, never
  auto-approvable regardless of `workflow.auto_advance`; a partial ruling closes only the part ruled on. If it has
  not been performed, the record says so.
- **Interpreter:** always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28). Substitute it into any
  workflow-emitted `python -m`.
- **Protected worktree (T-1-11):** never `git clean`, `reset`, `stash`, `checkout --` (memory and guard also deny
  `restore` and `merge-base`; check ancestry with `git rev-list HEAD | grep -cx <K>`). Never `ruff check --fix` or
  a repo-wide ruff. Baseline measured now: `git diff --name-only | wc -l` prints 9 (tracked-modified) and
  `git status --porcelain | wc -l` prints 268.
- **Scope:** no live run, live evidence, persistence, GitHub App use, dispatch, push, merge, or binding
  activation. The v4.1 amendment applies to v4.1 only. Every success criterion is checkable by fixture test, code
  inspection or written record.
- **Dispatch (v6.3):** each plan has exactly one `## Permitted paths (v6.3 dispatch rule)` heading, the four
  `- src/: none` / `- schemas/: none` / `- tests/: none` / `- scripts/: none` lines, then one
  `- .planning/ (only these): ` line of backticked paths equal to frontmatter `files_modified`, and cites
  `.planning/v6.3-DISPATCH-RULE.md`. Executor prompts carry the list verbatim and name the hand-revert path.
- **Guard and memory (mechanically enforced or measured):** no `--basetemp`; one pytest process machine-wide
  (check `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0); no gsd-sdk state/tracking helpers (tracking by
  hand); never edit `.gitignore`; write scripts with the Write tool, not heredocs; write node-list files LF
  (Python `write_text` writes CRLF here and pytest then reports every id "not found", exit 4); never judge from a
  piped exit code; a non-ignored `--basetemp` or scratch dir trips the credential sweep; executors have a 600 s
  silence watchdog, so any pytest over a minute is orchestrator-run in the background.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Row-to-test map | Planning record (`57-NYQUIST-MAP.md`, written by code) | committed `.py.txt` check | Same as `54-NYQUIST-MAP.md`; no hand-written verdicts |
| Per-node passing evidence | Orchestrator background run, committed transcript | check parses PASSED lines | D57-01; an executor cannot hold a 20-minute foreground run |
| Phase 52 N/A, P54_W4 record | Planning record + git commands | committed check re-runs the git commands | SC1, SC4 |
| Residual ruling | Developer via the orchestrator's own `AskUserQuestion` | committed record + check | CLAUDE.md § Human checkpoints |
| Code/test changes | none | none | Q6 records-only; any need is a stop |

## Standard Stack

No external package is installed or recommended. Standard library Python 3.12.10 via `./.venv/Scripts/python.exe`,
git, pytest 8.4.2 (already in the venv; per `53-VALIDATION.md` header), plugin `tests.aa4_suite_netblock`.

### Package Legitimacy Audit
No external packages are installed by this phase; slopcheck is not applicable. Packages removed: none.
Packages flagged: none.

**Reuse, do not rebuild** (committed, self-tested): `54-NYQUIST-CHECK.py.txt` (`GitLoader`, `DictLoader`,
`blob_id`, `table_rows`, `node_matches`, `_header`/`_body`, `def_counts`, `Evidence`, `parse_nodes`, the
transcript header regexes) and `54-CHECKPOINT-NYQ-CHECK.py.txt` (`parse_packet`, `render_record`, `parse_record`,
`record_problems`, `answers_problems`, `rehearse_lines`, the `_world` in-memory fixtures). The 54 checkpoint check
itself imports the 54 map check with `runpy.run_path(..., run_name="p54_nyquist")` (verified at
`54-CHECKPOINT-NYQ-CHECK.py.txt:` imports block), so the same pattern is safe for a 57 check. The `__main__`
guard keeps the import free of side effects. [VERIFIED: file read]

## Row inventory (pre-registered, from file bytes at HEAD c17c451e05)

Legend for classes: **MAPS-N** test node(s) PASSED in the v6.3 transcript; **MAPS-R** the row's own command is a
committed record check or fixed-endpoint git command that prints its stated output; **MEASURED** the row's check
is one of the three known HEAD-red checks, ruled, cited and not re-ruled; **MIXED** tests map, a named remainder
is residual; **RESIDUAL** D57-02 residual. `$P0` for Phase 53 is `0b2b9d636da6d9a042c8c7daef7568b1caf4c7dd`
(`53-01-SUMMARY.md:23`). `...` in a cell means `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`.
Every named node below was checked by `def` count == 1 in `git show HEAD:<file>` (scratch `defs.py`, 0 missing).
"File-level" means the cell names a whole file; the transcript maps it when the file's nodes have at least one
PASSED line and no FAILED/ERROR line (Phase 54's `passed_clean`).

### 53-VALIDATION.md (14 rows, lines 44-57)

| Line | Task | Automated Command cell (verbatim) | Nodes / legs at HEAD | Class |
|---|---|---|---|---|
| 44 | 53-02-01 | `... tests/test_suite_shard_six_tools.py::test_the_compare_default_is_the_v61_expected_ids`; `... "tests/test_suite_shard_partition.py::test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id"`; `... tests/test_suite_shard_completeness.py::test_the_opening_commit_is_in_history_and_holds_the_watched_trees` | 3 nodes, each def 1. six_tools last changed by `3730894829` (55-01, after the phase; V61 default kept) | MAPS-N |
| 45 | 53-02-02 | `... tests/test_suite_shard_six_tools.py::test_the_v62_expected_ids_are_the_nine_ruled_under_d53`; `... tests/test_suite_shard_six_tools.py tests/test_suite_shard_six_measurement.py tests/test_demo3_debt_suite_measurement.py` | 1 node + 3 files (six_tools 45 defs, six_measurement 8 defs / estimate 18 nodes, demo3_debt_suite_measurement 13 defs / estimate 42 nodes). Behaviour clause "tool 977 lines, numstat 62/60" held at the 53 end (`91a02ba001`: 977 lines; `numstat P0..91a02ba001` = `62 60`) but `scripts/suite_shard_tools.py` is `92 67` against `$P0` at HEAD (55-01). Disclose; it is not the command cell | MAPS-N (disclose the clause) |
| 46 | 53-03-01 | `... tests/test_run_service_resume.py::test_the_entry_digest_check_refuses_alone_with_the_content_check_disarmed tests/test_run_service_resume.py::test_the_content_check_refuses_alone_with_the_entry_digest_check_disarmed`; `git diff --quiet "$P0" HEAD -- src schemas` | 2 nodes (def 1 each) + git leg: exits 0 at HEAD (measured) | MAPS-N + git leg |
| 47 | 53-04-01 | `git diff --numstat "$P0" HEAD -- tests/v61_closing_packet.py` prints `2 2`; `... tests/test_v61_closing_packet.py` (background) | git leg: measured `2	2`, file 2309 lines at HEAD. File-level: 41 defs / 41 nodes (estimate 166.9 s; 495.88 s once at 53-04) | MAPS-N + git leg |
| 48 | 53-05-01 | `... <#8 node> <new node>` then the FAILED_LINES / NEW_TEST_RED_MESSAGE one-liner | #8 = `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`; new = `...::test_the_fenced_example_pin_is_exact_and_a_hidden_heading_is_still_caught`. The RED failure was observed once against pre-fix tests and cannot be re-observed. The GREEN side is settled by row 49 | RESIDUAL (D57-02 names it) |
| 49 | 53-05-02 | `... tests/test_governance_coverage_phase_fourteen_checkpoint.py tests/test_governance_gate_mutation_kills.py` (background) | 2 files (20 + 4 defs). Includes #8, the new pin test and #9 `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`. The harness mutates module attributes in memory (compares by `is`), not files on disk | MAPS-N |
| 50 | 53-01-01 | `grep -c "^NOT PERFORMED -- awaiting"` on 53-EMS-RECORD.md prints 2 | Measured at HEAD: prints **0** (records since performed). The stated state cannot recur | RESIDUAL |
| 51 | 53-01-02 | `grep -c "Printed lines, exactly as printed:"` prints 1 | Measured at HEAD: prints **3**. EMS Record 1 from the developer's own `!` output | RESIDUAL (D57-02 EMS Records) |
| 52 | 53-06-01 | `./.venv/Scripts/python.exe .planning/phases/53-.../53-BUILD-TIMING.py.txt --output "$SCRATCH/53-06-summary.json"` (background); RULE/RAISE/HASH_EQUAL one-liner; `MISSING_LINES=0` | The timed build sample (`BUILD seconds=517.50`, T=780 per 53-VERIFICATION.md:51). Not repeatable and not to be re-run (it reads the sibling EMS identity) | RESIDUAL (D57-02 timed build) |
| 53 | 53-06-02 | `... -rA --durations=0 <#10 node> <#11 node>` (background) | #10 `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`, #11 `...::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`. File last changed `7a5671a976` (53-06 itself). Measured `2 passed in 1244.12s (0:20:44)` at 53-06 | MAPS-N (long; see risk R2) |
| 54 | 53-07-01 | `procedure shard command over shards[2] (orchestrator, background); MATCH / UNDER_CEILING one-liner; FINAL_IN_RECORD >= 1 (CR-stripped, fails closed on blank), FAILED_MISSING=0` | Shard-3 run 3: `4 failed, 1188 passed in 2000.29s` (53-XF-CHECK X6). Not repeatable here | RESIDUAL (D57-02 shard-3 run) |
| 55 | 53-07-02 | `EMS one-liner prints BLOCKS 2 EMS_EQUAL True (False: developer ruling recorded verbatim before 53-08)` | EMS Record 2, developer's own `!` output; the records differ and were ruled ("Disclose and continue", `37d86385cf`; EMS53 "Accept the outcome as recorded" at R) | RESIDUAL |
| 56 | 53-08-01 | `./.venv/Scripts/python.exe .planning/phases/53-.../53-XF-CHECK.py.txt --base "$P0" --end HEAD` | Cell says `--end HEAD`; measured `PROBLEMS 7` at HEAD (C4, ruled "Judged at its phase end"). Row's stated pre-record state reproduces at the fixed end `1454151ad7`: `DRIFT 134`, `PROBLEM record: 53-XF-RECORD.md not found at 1454151ad7`, `PROBLEMS 1` (measured). The check commit precedes the record commit `1dd1738e57` | MEASURED (C4) |
| 57 | 53-08-02 | `the same command: PROBLEMS 0; with --self-test: SELF-TEST 7/7` | At HEAD `PROBLEMS 7`, and `--self-test` prints `SELF-TEST needs a clean base`. At the phase end `91a02ba001` (C4): `PROBLEMS 0` and `SELF-TEST 7/7` (measured) | MEASURED (C4) |

**53 tally:** MAPS-N 6 (44, 45, 46, 47, 49, 53), MEASURED 2 (56, 57), RESIDUAL 6 (48, 50, 51, 52, 54, 55).

**53 manual-only table (header :78), 1 row, line 80:** `EMS Record 1 and Record 2 (SC4)`; Requirement KXF-01;
Why Manual "No agent may name or run a command on the sibling EMS tree (CLAUDE.md, guard)"; Test Instructions "The
developer runs the prepared command with `!` (53-01 Task 2, 53-07 Task 2); the orchestrator records the output
verbatim; the comparison itself is automated (EMS one-liner, 53-XF-CHECK X7)". Class **RESIDUAL**: same event as
rows 51 and 55.

### 55-VALIDATION.md (19 rows, lines 54-72)

`$PH` = `.planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling`. Counts in parentheses are
the task-time counts in the cell; at HEAD the files hold `tests/test_v62_closing_gate.py` 23 defs,
`tests/test_v62_closing_packet.py` 24 defs, `tests/test_suite_shard_six_tools.py` 45 defs.

| Line | Task | Automated Command cell (verbatim) | Nodes / legs at HEAD | Class |
|---|---|---|---|---|
| 54 | 55-01-01 | `... tests/test_run_service_store_gates.py::test_a_store_side_global_or_nonlocal_namespace_binding_is_reported_bound_more_than_once` | 1 node, def 1 | MAPS-N |
| 55 | 55-01-02 | `... tests/test_suite_shard_six_tools.py` (`45 passed`) | file-level, 45 defs (matches `45 passed`; parametrize may differ, the transcript decides) | MAPS-N |
| 56 | 55-02-01 | `... tests/test_v62_closing_gate.py` (`5 passed` at the task) | file-level (23). Task-time count is a staged subset; HEAD file superset | MAPS-N |
| 57 | 55-02-02 | `... tests/test_v62_closing_gate.py` (`10 passed`) | as above | MAPS-N |
| 58 | 55-03-01 | `... tests/test_v62_closing_gate.py` (`19 passed`) | as above | MAPS-N |
| 59 | 55-03-02 | `... tests/test_v62_closing_gate.py` (`23 passed`); `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` | file (23) + git leg: exits 0 at HEAD (measured; committed trees, the worktree CLAUDE.md is ` M`) | MAPS-N + git leg |
| 60 | 55-04-01 | `... tests/test_v62_closing_packet.py` (`6 passed` at the task) | file-level (24); **repaired file** (`7475a20f81`) | MAPS-N, flagged |
| 61 | 55-04-02 | `... tests/test_v62_closing_packet.py` (`12 passed`); `$PH/55-EMS-CHECK.py.txt` (`PROBLEMS 0`) | file + record check: measured `PROBLEMS 0` (prints `RECORDS DIFFER`, disclosed). **Repaired file** | MAPS-N + MAPS-R, flagged |
| 62 | 55-05-01 | `... tests/test_v62_closing_packet.py` (`16 passed`) | as 60 | MAPS-N, flagged |
| 63 | 55-05-02 | `... tests/test_v62_closing_packet.py` (`20 passed`) | as 60 | MAPS-N, flagged |
| 64 | 55-05-03 | `... tests/test_v62_closing_packet.py` (`24 passed`) | as 60 (24 defs equals 24) | MAPS-N, flagged |
| 65 | 55-06-01 | `$PH/55-GATE-CHECK.py.txt --self-test` (`SELF-TEST 12/12`), `--rehearse` (`REHEARSE 5/5`), default `PROBLEMS 41` | measured: `SELF-TEST 12/12`, `REHEARSE 5/5` hold; default prints `PROBLEMS 1` (`PROBLEM 7475a20f81: touches ['tests/test_v62_closing_packet.py'] after R`), `CLOSED 80`, `OPEN_AFTER_RULING 0`. `PROBLEMS 41` was the pre-ruling state | MEASURED (post-REC ruling) |
| 66 | 55-06-02 | `B1-B6 summary lines; collect-check ... PROBLEMS 0` | B1 `tests/test_v62_closing_gate.py`, B2 `tests/test_v62_closing_packet.py`, B3 `tests/test_v61_closing_gate.py tests/test_v61_closing_packet.py` (79), B4 `tests/test_suite_shard_six_tools.py tests/test_run_service_store_gates.py` (173), B5 `tests/test_suite_shard_partition.py tests/test_suite_shard_completeness.py tests/test_suite_shard_signed_list.py tests/test_suite_shard_six_measurement.py tests/test_lint_line_length_regression.py tests/test_aa4_suite_credential_sweep.py`, B6 the fourteen walker files (`55-06-PLAN.md:183-191`). Pre-registered figures `55-PREREGISTRATION.md:80-86`. The collect-check ran over scratch outputs at F and the ordering "before F" cannot recur | MIXED: B1-B6 files map; remainder residual: "pre-registration before F" and `collect-check ... PROBLEMS 0` over the frozen-commit scratch collects |
| 67 | 55-07-01 | `$PH/55-EMS-CHECK.py.txt --require-taken 1` | developer's EMS Record 1. Check prints `PROBLEMS 0` at HEAD but the record is the developer's `!` output | RESIDUAL (D57-02) |
| 68 | 55-07-02 | `inline SHARD RUN CHECK` | the governed six-shard run at F | RESIDUAL (D57-02) |
| 69 | 55-08-01 | `$PH/55-EMS-CHECK.py.txt --require-taken 2` | developer's EMS Record 2 | RESIDUAL |
| 70 | 55-08-02 | `union-check --expected v62`; both v62 test files (`47 passed`); gate check `PROBLEMS 40` | v62 gate file + v62 packet file map (23 + 24 = 47; **repaired file**; 7475a20f81 exists because this row's REC run printed `1 failed, 46 passed`, `55-POSTREC-RULING.md:11`). `union-check` reads the six governed-run outputs, which are not repeatable. Gate check `PROBLEMS 40` was the state at REC; HEAD reads `PROBLEMS 1` | MIXED: test legs map; remainder residual = the `union-check --expected v62` leg over the governed run (the `PROBLEMS 40` state is the measured post-REC ruling, cited) |
| 71 | 55-09-01 | `gate check PROBLEMS 40, SELF-TEST 12/12, REHEARSE 5/5` | `SELF-TEST 12/12` and `REHEARSE 5/5` hold at HEAD; `PROBLEMS 40` was the pre-gate state, HEAD `PROBLEMS 1` | MEASURED (post-REC ruling) |
| 72 | 55-09-02 | `$PH/55-GATE-CHECK.py.txt at R; git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` | `git diff --quiet` leg exits 0 (measured). The gate ruling at R is the developer's ten-call ruling | MIXED: git leg maps; remainder residual = the gate ruling at R (D57-02 names it) |

**55 tally:** MAPS 11 (54-64), MEASURED 2 (65, 71), MIXED 3 (66, 70, 72), RESIDUAL 3 (67, 68, 69).

**55 manual-only table (header :91), 3 rows:**

| Line | Behavior (verbatim) | Requirement | Class |
|---|---|---|---|
| 93 | EMS Records 1 and 2 | KGATE-02 (D55-06) | RESIDUAL (same events as rows 67 and 69) |
| 94 | The closing-gate ruling | KGATE-03, KROUTE-01 (SC5) | RESIDUAL (same event as the remainder of row 72) |
| 95 | The governed six-shard run | KGATE-02 (SC4) | RESIDUAL (same event as row 68) |

Sign-off boxes, Wave 0 checkboxes and frontmatter flags (`53`: `nyquist_compliant: true`, `wave_0_complete: false`,
`status: draft`; `55`: `nyquist_compliant: false`, `wave_0_complete: false`) are **not rows** and are **not
edited** (SC4, Q12, D57-03). The map states them as read.

### Tests changed after the row's phase

| File | Last change | Rows resting on it | Say in the map |
|---|---|---|---|
| `tests/test_v62_closing_packet.py` | `7475a20f81` 2026-11-19 (+12/-5, state-keyed tail of `test_the_committed_packet_passes_every_sweep`, post-REC ruling "Disclose, repair after gate") | 55-04-01, 55-04-02, 55-05-01/02/03, 55-06-02 (B2), 55-08-02 | "rests on the repaired file" |
| `tests/test_suite_shard_six_tools.py` | `3730894829` (55-01); N2 added by `b3eb34fd2f` (54-02) | 53-02-01, 53-02-02, 55-01-02, 55-06-02 (B4) | file now 45 defs |
| `tests/test_run_service_store_gates.py` | `26e0d7fe6d` (55-01) | 55-01-01 (its own row), 55-06-02 (B4) | none |
| `tests/test_demo0_terminal_determinism.py` | `7a5671a976` (53-06) | 53-06-02 | the row's own fix |
| `scripts/suite_shard_tools.py` | 55-01, `92 67` vs `$P0` | 53-02-02's behaviour clause only | disclose |
| `tests/v61_closing_packet.py` | `numstat $P0..HEAD = 2 2`, 2309 lines | 53-04-01 | holds |

## Phase 52 N/A evidence (SC1)

Phase 52 (`52-records-dispatch-rule-metadata-phase-50-round-3-phase-48-line`) holds PLAN/SUMMARY/CONTEXT/
VERIFICATION and `.py.txt` checks and has no `52-VALIDATION.md`. [VERIFIED: ls]

- **Range (measured):** parent `bffd09d275119bfbad71eee4a700ba918f02a707` (= `e0edb2a06e~1`) .. `994578fbfe`.
  `git log` over it lists **12** commits, newest first: `994578fbfe`, `c624aff23a`, `3138046c41`, `8eddc654d6`,
  `24afe7b0fe` (docs(50) round 3, interleaved), `aa53b1c308`, `6f573646a6`, `7ba5b2f65c`, `aa945a34b4`,
  `3c698a02d1`, `7ba1a204e7` (docs(state), interleaved), `e0edb2a06e`. Ten of them are `docs(52...)`.
  A `--grep='(52'` form is unreliable (it also matches an unrelated docs(phase-41) commit); cite the range form.
- **No code change:** `git diff --quiet bffd09d275 994578fbfe -- src schemas tests scripts pyproject.toml .gitignore CLAUDE.md`
  exits **0**; `git log --format=%h bffd09d275..994578fbfe -- src schemas tests | wc -l` prints **0**;
  `git diff --stat bffd09d275 994578fbfe -- src schemas tests | wc -l` prints **0**. Paths touched, by directory:
  `.planning` 10, phases 47 (2), 48 (3), 49 (4), 50 (8), 51 (1), 52 (15). All `.planning/`.
- **Re-runnable command for the record check:**
  `git diff --quiet bffd09d275119bfbad71eee4a700ba918f02a707 994578fbfe -- src schemas tests` (exit 0) and
  `git log --format=%h bffd09d275119bfbad71eee4a700ba918f02a707..994578fbfe -- src schemas tests` (empty). Full
  hashes, not 10-character forms. Derive the 12 ids from `git log --format=%h --abbrev=10 <P>..<E>` in the check
  and compare to the pinned list (Phase 54's `SHORTS47`/`short_log` pattern).
- **Precedent:** `47-VALIDATION.md` (D54-04): frontmatter marks it N/A, body cites the commits and the empty diff.
  The v6.3 record is a new file in the 57 directory, not an edit of anything under `phases/52-*`.
- **Known HEAD-red, not re-ruled:** `52-RECORDS-CHECK.py.txt --base 3c698a02d1...` prints `PROBLEMS 2` at HEAD
  (K4 ROADMAP bytes and line count; R52-03, ratified at the v6.2 gate as R52_03). Phase 56 disclosed that the
  audit's short-sha form prints PROBLEMS 2 where the full sha prints 0 for the Phase 54 checks (Q13); this does
  not apply to 52-RECORDS, which is red at HEAD by R52-03. Mention it in the N/A record; do not re-rule.

## P54_W4 citation (SC4)

- `55-CHECKPOINT-CLOSING-GATE.md` at HEAD (also at `1ec1ad6674`, R, `1ec1ad6674b480b809dfdd399220f538177fa100`;
  heading line identical at R): **§ P54_W4 = lines 289-303**. Heading `:289`; `**Covers ids:** 54-W4` `:293`;
  question as asked `:295`; options `:297` (`Accept the outcome as recorded`; `Fix in a later milestone`;
  `Not ruling now`); `### Developer Ruling` `:299`; **`**Option selected (verbatim):** "Accept the outcome as
  recorded"` at `:301`**; free-text notes `none` `:302`; provenance (orchestrator's own AskUserQuestion, main
  session, 2026-11-19, not relayed) `:303`.
- Source quote: `55-REVIEW-PACKET.md` § P54_W4 `:985-1006`, quoting `54-VERIFICATION.md` line 131 at `1651ffce6a`:
  "W4. Phase 54's own `54-VALIDATION.md` reads `nyquist_compliant: false`. It is outside SC1-SC4, which cover 48-51
  only." Agent-prepared outcome: "recorded -- open, a verification warning carried to this gate".
- Ratified picks the record also cites: `§ R54_01` `:433-447` (selected "Ratify" at `:443`+) and `§ R54_02`
  `:449-463` (selected "Ratify"), both with provenance "orchestrator's own AskUserQuestion".
- The 57 record states Phase 54 rests on P54_W4 with that ruling quoted, re-maps no 54 row, and shows
  `git diff --quiet d37e54d481 HEAD -- .planning/phases/52-* .planning/phases/53-* .planning/phases/54-*` exits 0
  (measured 0).

## Other measured scope facts

- SC2 diff: `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts` exits 0 (measured). Also exits 0 for
  `pyproject.toml .gitignore CLAUDE.md` over committed trees. `d37e54d481` is `d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae`
  ("define milestone v6.3 requirements").
- SC4 diff: exits 0 (measured). Phase 55's directory differs from `d37e54d481` only by `55-07-SUMMARY.md`,
  `55-08-SUMMARY.md`, `55-09-SUMMARY.md` (56-02).
- Carry scan: `v62_closing_gate.carried_at("HEAD")` reads **27** ids (measured by import). The scan reads `.md`
  under `.planning/phases/52-*`..`55-*` and `.planning/v6.2-*.md` only (`tests/v62_closing_gate.py:438`), so files in
  the 57 directory are not scanned; still do not start a line with the carry phrase.
- `56-DISPATCH-CHECK.py.txt` printed `PLANS 4` then `PROBLEMS 0` at HEAD (the 4 Phase 56 plans). It globs `5[6-8]-*/NN-NN-PLAN.md`, so the 57 plans join it; `MIN_PLANS = 4`.
- Gate/EMS check state at HEAD (read-only runs): `55-GATE-CHECK` `PROBLEMS 1`, `SELF-TEST 12/12`, `REHEARSE 5/5`;
  `55-EMS-CHECK` no-arg, `--require-taken 1`, `--require-taken 2` each `RECORDS DIFFER` + `PROBLEMS 0`;
  `53-XF-CHECK` as in the row table; `52-RECORDS-CHECK` `PROBLEMS 2`.

## Run plan and runtime estimates

Seconds are from `tests/suite_estimates.json` where present, else from the SUMMARY that measured them. Estimates
can be stale (six_tools lists `26 passed`, the file now has 45 defs).

| Group (one pytest process each, serial, background) | Contents | Estimate |
|---|---|---|
| G1 fast singles | 53-02-01 (3 nodes), 53-03-01 (2 nodes), 55-01-01 (1 node), partition `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id`, completeness node (file 58.78 s for 4 nodes) | about 2-4 min |
| G2 six-tool/measurement files | `tests/test_suite_shard_six_tools.py` (45), `tests/test_suite_shard_six_measurement.py` (estimate 18 nodes, 18.95 s), `tests/test_demo3_debt_suite_measurement.py` (estimate 42 nodes, 43.26 s) | about 2 min |
| G3 v62 files | `tests/test_v62_closing_gate.py` (16.24 s), `tests/test_v62_closing_packet.py` (96.35 s; 149.97 s with both at REC) | about 2-3 min |
| G4 v6.1 gate + packet | `tests/test_v61_closing_gate.py` (15.89 s) + `tests/test_v61_closing_packet.py` (166.9 s; 495.88 s at 53-04, 274.75 s at 53 verification; B3 252.42 s) | 3-8 min |
| G5 53-05-02 files | the Phase 14 checkpoint file (20 defs) + the mutation-kills file (4 defs; baseline run of every target module twice) | 1-5 min [ASSUMED, no recorded figure] |
| G6 B4-B6 remainder | B4 six_tools + store_gates (46.64 s; six_tools already in G2, so run `tests/test_run_service_store_gates.py` alone, 5.23 s), B5 (45.61 s), B6 fourteen walker files (371.87 s, `951 passed`) | about 7-8 min |
| G7 #10/#11 | the two terminal-determinism nodes | **about 21 min** (`1244.12s`) |

Total pytest wall clock about 40-55 min serial. Put G7 last (longest, EMS-dependent). Deduplicate: a node named in
several rows runs once; the check maps each row from the union (`54-RUN-NODES.txt` did exactly this). Record
checks and git legs are not pytest: run them from the orchestrator in one script into `57-RECORD-RUNS.txt`
(Phase 54 `54-RECORD-RUNS.txt` format: `RUN <path> no-arg|--self-test -> EXIT <n> LAST <last line>`).

**Risks for the run (not edits):**
- R1: Modern Standby can stall a long run (memory; Ph 51 lost 8,400 s). Read Kernel-Power 506/507 before
  blaming code; a negative `TimeoutExpired` is the sign.
- R2: #10/#11 run two seeded subprocess builds that read the sibling EMS identity (the 53-01 record says so).
  If EMS HEAD moved, they can fail. A FAILED node does not map; the row would become a gap that goes to the
  developer. Run it last and do not retry silently.
- R3: whole-repo walkers (B6) and the credential sweep (B5) can fail only because of untracked scratch files in
  the repo (memory). Keep scratch outside the repo; port the pre-run `git status --porcelain | wc -l` (268) and
  compare after.
- R4: the repo guard denies pytest while another session's pytest runs (even a sibling EMS pytest). Wait and
  recheck; never kill a process you did not start. Query with a pattern such as `py[t]est`.
- R5: any run with `--basetemp` is forbidden (pyproject owns it).

## Adapting the Phase 54 machinery

All of it is a committed `.py.txt` read with `./.venv/Scripts/python.exe <file>`; the 57 versions are new files
in the 57 directory. Phase 54's `54-NYQUIST-CHECK.py.txt` is 1946 lines because it also did flags, boxes,
`--apply` and `--cited`. The 57 map check needs none of those.

**1. `57-NYQUIST-CHECK.py.txt` (map).** Keep: `GitLoader` (reads only `git show <rev>:<path>` bytes, all `GIT_*`
dropped), `blob_id`, `table_rows` (header contains `Automated Command` and last cell `Status`), `parse_nodes`
transcript parser, `node_matches`, `def_counts`, `passed_clean`, `ref_state`, `leg_reason`, `render_map`'s
Rows/Gaps layout, `--self-test` over `DictLoader`. Change:
- `FILES` pins: `53`: path, blob `d3c28d240ab0247d1101202a073a572e16ac9a08`, LF 93, bytes 8546, rows 44-57,
  behavior header `Secure Behavior`; `55`: blob `9b3417806bde8f46fa5aa37bbc8f2b2f44d5987f`, LF 114, bytes 9835,
  rows 54-72, header `Secure Behavior`. Add a second pinned table per file (manual, header `Why Manual`;
  53 line 80; 55 lines 93-95). `--base` is a commit at which these blobs hold (say `d37e54d481`); verify equality.
- `ROW_DATA` (one line per row: `53:44 N <refs>`), classes `N` node, `R` record/git leg, `M` measured, `X`
  mixed-remainder-residual, `Z` whole residual; refs by `expand(token)` (`t/<file>::<name>`; file-level tokens
  `t/<file>` with no `::`; extend `expand` accordingly).
- Remove the flag/box predicates, `--apply`, `--cited`, `locate`/`applied_legs`, the HTST-04 id map, `SHORTS47`.
- Add: per-row `reason` strings for MEASURED rows citing C4 / the post-REC ruling with the fixed-endpoint
  measurements, and for MIXED rows the residual remainder text plus the tests that settle the rest (R54-02 shape).
- Add fixed facts (`fixed_fact_problems`): `7475a20f81` and `1ec1ad6674` in `rev-list`, the 12 Phase 52 hashes,
  `d37e54d481` ancestry (`git rev-list HEAD | grep -cx` form, never `merge-base`).
- Modes: `--self-test`, `--nodes --end <rev> <out>` (verify every def at `<rev>`, write the unique refs with LF),
  `--map --base <B> --end <EV>`, default `--base <B> --end <EV> [--pending-ok]`.
- Evidence and ordering: EV is the commit that adds `57-RUN-NODES.txt`; the map renders against EV only, so a
  later commit that touches other paths changes nothing (Phase 54's rule). The loader's `src/ tests/ schemas/`
  quiet-diff between each transcript's `run_commit` and EV is kept; add `scripts/`.

**2. Run-node transcript format** (copy; `54-RUN-NODES.txt` is the exemplar):
```
# command: ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <nodes ...>
# run_commit: <40 hex>
# date: 2026-11-NN
PASSED tests/test_suite_shard_six_tools.py::test_the_compare_default_is_the_v61_expected_ids
...
# final: 141 passed in 141.69s (0:02:21)
```
Header regexes `# command: \S.*`, `# run_commit: [0-9a-f]{40}`, `# date: \d{4}-\d{2}-\d{2}`; exactly one `# final:`
line, last. Pass the node list as a file with LF endings (write with `newline="\n"`-equivalent bytes). Since the
transcript lines are `-rA` short summary lines, FAILED/ERROR lines read `FAILED <id> - <msg>`. The venv
interpreter must be named in `# command:` and the check should assert it (T-1-28). One transcript per group is
fine (`57-RUN-NODES.txt` for G1-G6, `57-RUN-LONG.txt` for G7, `57-RECORD-RUNS.txt` for the check/git legs); each
needs its own `run_commit`. The run commit must be a v6.3 commit and `src/ tests/ schemas/ scripts/` identical
between it and EV.

**3. `57-CHECKPOINT-NYQ-CHECK.py.txt` and `57-CHECKPOINT-NYQ-PACKET.md`.** Adapt `54-CHECKPOINT-NYQ-CHECK.py.txt`
(modes `--self-test` 12 cases, `--write-packet`, `--packet`, `--rehearse` forms A-E in memory, `--render
<answers.json> <out.md> --end`, default check). It imports the map check with `runpy.run_path(HERE/"57-NYQUIST-CHECK.py.txt")`.
Changes: question header `NYQ 53:50`-style keys (file:line), options `Accept as ruled residual` /
`Do not accept; carry open to the v6.3 milestone audit` (D57-03), neither marked Recommended, a typed Other
counts as neither and is recorded verbatim (STOP, not PROBLEM), `Not ruled.` for an unasked row, packet and
record sections as Phase 54's (`Header`, `Row`, `Call`, `Asked on`, `Question as asked`, options, `Option
selected (verbatim)`, `Free-text notes (verbatim)`). Status `NOT PERFORMED | PERFORMED (partial) | PERFORMED`.
Question text quotes the row's Automated Command cell and the map's gap reason, and for MIXED rows says exactly
which remainder is asked and names the tests that settle the rest. 16 questions, 4 per call, 4 calls. "Planning
picks" section of the packet quotes this file's agent-pick items (below) as agent picks, not rulings.
**Rehearse before asking** (memory: Ph 39 had 19 of 40 fail once answered): `--rehearse` builds answered records
in memory only, never on disk, and the default check must return `PROBLEMS 0` over each form (all accept; all
carry; mixed; one typed Other; partial with unasked rows). The record is committed alone, from the orchestrator's
own `AskUserQuestion` result copied into an answers file by the orchestrator.

**4. Write boundary.** Every output path is under `.planning/phases/57-nyquist-validation-of-phases-52-53-55/`.
Add a check assertion that the plan's `files_modified` and the commit's name-status are inside that directory
(Phase 54 `commit_paths`). Nothing under `phases/52-*`..`55-*`, `ROADMAP.md` (CRLF with 2 bare CRs; tracking by
hand by the orchestrator, raw-byte and line-neutral), or `STATE.md`.

## Recommended plan split

Serial waves; every plan carries the `## Permitted paths (v6.3 dispatch rule)` section, the citation of
`.planning/v6.3-DISPATCH-RULE.md`, and `requirements: [LNYQ-01]`.

| Plan | Wave | autonomous | Who runs | Creates (all under the 57 dir) | Proves |
|---|---|---|---|---|---|
| 57-01 | 1 | true | executor | `57-PHASE52-NA-RECORD.md`, `57-PHASE54-W4-RECORD.md`, `57-NA-CHECK.py.txt` | SC1, SC4 (records + the check that re-runs the git commands, `--self-test`) |
| 57-02 | 2 | true | executor | `57-NYQUIST-CHECK.py.txt` (row data pinned; `--self-test`, `--nodes`, `--map`, default; no map yet) | the check exists with positive and negative controls |
| 57-03 | 3 | true | **orchestrator in the main session** (background runs; executor watchdog) | `57-NODES-LIST.txt`, `57-RUN-NODES.txt`, `57-RUN-LONG.txt`, `57-RECORD-RUNS.txt` | D57-01: every mapped node and leg run once at a recorded v6.3 commit |
| 57-04 | 4 | true | executor | `57-NYQUIST-MAP.md` (`--map`, written by code) | SC2: 37 rows, none omitted, classes, refs, MAPS/GAP, base/EV stated |
| 57-05 | 5 | true | executor | `57-CHECKPOINT-NYQ-CHECK.py.txt`, `57-CHECKPOINT-NYQ-PACKET.md` | the checkpoint machinery, packet quoted from the map, rehearsal green |
| 57-06 | 6 | **false** | **orchestrator in the main session** | `57-CHECKPOINT-NYQ.md` | SC3: 16 questions, 4 calls, verbatim, committed alone; final default check |

57-01 and 57-02 touch disjoint files and could share a wave, but serial is recommended (porcelain compare after
each executor; memory: executor scratch files escape a tracked-only baseline). 57-03 and 57-06 are
orchestrator-run, so each records the dispatch-rule citation in its SUMMARY instead of a dispatch prompt (rule
text). SUMMARYs for orchestrator-run plans are written by the orchestrator by hand; tracking (ROADMAP, STATE,
REQUIREMENTS tick of LNYQ-01) by hand, after the checkpoint, with the derivation.

Gap-closure plan only if a check fails; do not pre-plan one.

### Agent picks to put in the packet's "Planning picks" section (agent picks, not rulings)

- **R57-01** (MEASURED rows): 53-08-01/02 map as *measured*: judged at `1454151ad7` (pre-record `PROBLEMS 1`,
  `DRIFT 134`) and `91a02ba001` (`PROBLEMS 0`, `SELF-TEST 7/7`), HEAD `PROBLEMS 7` per C4; 55-06-01 and 55-09-01 as
  measured: `SELF-TEST 12/12`, `REHEARSE 5/5`, default `PROBLEMS 1` per the post-REC ruling. They get no question.
- **R57-02** (manual-only rows): each of the 4 manual-only rows is its own row and gets its own question even
  though it repeats an event already in a task row (a ruling covers only what its question named).
- **R57-03** (MIXED rows): 55-06-02, 55-08-02, 55-09-02 are asked only for their remainder.
- **R57-04** (command-cell reading): a row's class follows its Automated Command cell; behaviour-cell clauses
  (e.g. 53-02-02 "977 lines, 62/60") are disclosed, not mapped and not asked.

## Architecture Patterns

### Data flow
```
53-/55-VALIDATION.md bytes @ base (blob-pinned) --> row data (code) --+
                                                                       v
orchestrator background runs @ v6.3 commit --> 57-RUN-NODES.txt  --> 57-NYQUIST-CHECK.py.txt --map
 (nodes, -rA, unpiped)                         57-RUN-LONG.txt         |  (PASSED lines, record legs,
 record legs + git legs --> 57-RECORD-RUNS.txt                         |   git legs; FAILED never maps)
                                                                       v
                                                          57-NYQUIST-MAP.md (Rows / Gaps)
                                                                       |
                                    16 residual rows --> 57-CHECKPOINT-NYQ-PACKET.md --> AskUserQuestion x4 calls
                                                                       v
                                  answers file --> --render --> 57-CHECKPOINT-NYQ.md --> default check PROBLEMS 0
52 commits + empty diff --> 57-PHASE52-NA-RECORD.md ; P54_W4 lines --> 57-PHASE54-W4-RECORD.md
```

### Anti-Patterns
- Editing `53-VALIDATION.md` / `55-VALIDATION.md` or any file under `phases/52-*`..`55-*` (SC4, Q12). Status lives
  in the 57 records only.
- Mapping a file-level row when any node of that file FAILED or ERRORED (Phase 50 rule, kept).
- Using the governed-run figures (`1554 passed`, shard records, `SUITE-MEASURE-PHASE-55.json`) as per-node
  evidence (D57-01).
- Copying task-time counts (`5 passed`, `10 passed`) from the cells as expectations; they are staged subsets.
- Judging 53-XF or 55-GATE at HEAD as a defect; they are ruled (C4, post-REC) and are recorded as measured.
- Using a PowerShell/`python` bare invocation, `--basetemp`, a piped test command's exit code, `git merge-base`.
- Asking a typed answer again or mapping it to an option; recording it is the correct act, and it is a developer stop.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| Git byte reads, blob ids, table parse, transcript parse | new loaders | `runpy.run_path` of `54-NYQUIST-CHECK.py.txt` for `GitLoader`, `DictLoader`, `blob_id`, `table_rows`, `node_matches`, `_header`/`_body` | self-tested 11/11 at Phase 54; `GitLoader` drops `GIT_*` and reads bytes |
| Checkpoint packet, record, rehearsal | new format | `54-CHECKPOINT-NYQ-CHECK.py.txt` | proven against a real ruling |
| Row text parse for refs | a Markdown parser that infers refs | row data pinned in code (as 54-03 did) | cells use `...`, `$PH`, `$P0`, `<#8 node>`; inference would guess |
| AST floor, shard counts | own counter | none needed: no test is added | Q6 |
| The 12 Phase 52 commits | typed list only | `git log --format=%h --abbrev=10 <P>..<E>` compared to the pinned list | typed lists drift |

## Common Pitfalls

### Pitfall 1: LF/CR in node-list files
**What goes wrong:** pytest reports every id "not found" (exit 4, `no tests ran`).
**Why:** venv Python 3.12 `write_text` writes CRLF on this machine. **Avoid:** write bytes; assert `b"\r" not in data`.

### Pitfall 2: Judging a long run from a pipe or a foreground call
**What goes wrong:** `| tail` reports the tail's exit status; the executor watchdog kills a silent foreground run.
**Avoid:** orchestrator, `run_in_background`, unpiped output file, final line read from the file.

### Pitfall 3: Mapping at HEAD instead of a recorded endpoint
**What goes wrong:** a leg like `git diff --quiet ... HEAD` changes as v6.3 commits land. **Avoid:** legs use the
EV commit passed to the check, as Phase 54's `leg_reason` does; 53-XF uses its fixed endpoints.

### Pitfall 4: Treating the three known-red checks as new findings
`52-RECORDS` `PROBLEMS 2`, `53-XF` `PROBLEMS 7`, `55-GATE` `PROBLEMS 1` are ruled. Cite R52-03 / C4 /
`55-POSTREC-RULING.md`; do not put them to the developer again. Only 53-XF and 55-GATE touch these two files'
rows (R57-01).

### Pitfall 5: A ruling covers only what its question named
Do not file an unnamed item under an answered row. The 4 manual-only rows are asked separately (R57-02).

### Pitfall 6: The repaired packet test
Rows 55-04..55-05 rest on `tests/test_v62_closing_packet.py` as of `7475a20f81`. The map must say so. If a node of
that file fails at v6.3, report it; do not repair (Q6).

### Pitfall 7: Orchestrator-written tracking and ROADMAP
ROADMAP.md is CRLF with 2 bare CRs and `roadmap.update-plan-progress` corrupts line endings (memory). Tracking by
hand, raw-byte, line-neutral, after the phase.

### Pitfall 8: Hand-rewriting SUMMARYs by an executor
Memory: subagent SUMMARY.md writes are refused by the guard. The orchestrator writes each SUMMARY.

## Code Examples

### Check a fixed-endpoint record check (measured today)
```bash
# Source: researcher measurement, 2026-11-19 (read-only; the check writes nothing)
P0=0b2b9d636da6d9a042c8c7daef7568b1caf4c7dd
./.venv/Scripts/python.exe .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-XF-CHECK.py.txt --base $P0 --end 91a02ba001             # DRIFT 134 ... PROBLEMS 0
./.venv/Scripts/python.exe .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-XF-CHECK.py.txt --base $P0 --end 91a02ba001 --self-test  # SELF-TEST 7/7
./.venv/Scripts/python.exe .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-XF-CHECK.py.txt --base $P0 --end 1454151ad7             # PROBLEMS 1 (record absent)
```

### Phase 52 no-code-change re-runnable pair
```bash
git diff --quiet bffd09d275119bfbad71eee4a700ba918f02a707 994578fbfe -- src schemas tests; echo $?    # 0
git log --format=%h bffd09d275119bfbad71eee4a700ba918f02a707..994578fbfe -- src schemas tests | wc -l  # 0
```

### Run-group invocation (orchestrator, background, unpiped)
```bash
# one process at a time: ps -W | grep -i venv | grep -ic "pytho[n]"  prints 0 first
./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock $(cat <LF node list>) > <scratch outside the repo>/g1.txt 2>&1
```
(A `$(cat ...)` expansion needs the list outside the repo to be LF. Judge from the output file's final line.)

## State of the Art

| Old approach | Current approach | When | Impact |
|---|---|---|---|
| Phase 54: map 49 rows, add N1/N2 tests, edit four VALIDATION files line-neutral | Phase 57: map 37 rows, add no test, edit no VALIDATION file | v6.3 Q6, Q10, Q12 | the map and checkpoint record carry all status |
| Gap closed by a new test | gap is a residual question | Q6 | any need for code is a developer stop |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The 53-05-02 file run (G5) takes 1-5 min | Run plan | scheduling only |
| A2 | Every mapped node still passes at the v6.3 commit (walkers, sweeps, #10/#11 with EMS) | Row inventory | a FAILED node leaves its row a gap that goes to the developer (a stop, no edit) |
| A3 | 53-01-01 is RESIDUAL (stated `prints 2`, measured `0`) rather than MEASURED | Row inventory | one question more or fewer; developer can reclass |
| A4 | 53-08-01 is MEASURED (reproduces at `1454151ad7`) rather than RESIDUAL | Row inventory | one question more if the developer reads the cell's `--end HEAD` strictly |
| A5 | The 3 MIXED rows are asked only for their remainder; 55-06-02's remainder is the "before F" ordering and the F-time `collect-check` scratch outputs | Row inventory | the developer may want the collect-check re-run at HEAD instead (it is not pytest-heavy but is a pytest process) |
| A6 | The 4 manual-only rows each get a separate question | Plan split | 4 fewer questions if the orchestrator rules them duplicates |
| A7 | `55-EMS-CHECK --require-taken` rows stay residual though the check prints `PROBLEMS 0` | Row inventory | D57-02 names EMS Records explicitly, so low |

## Open Questions

1. **Manual-only rows as separate questions (A6).** CONTEXT says "no row is omitted" and "one question per row".
   The four manual rows repeat events in rows 51, 55, 67, 68, 69 and the remainder of 72. Recommendation: ask
   them separately (R57-02) so no ruling is inferred onto an unnamed row. The orchestrator can overrule before
   the packet is written.
2. **Is a fixed-endpoint git command a "committed record check" for D57-02?** Phase 54 ruled yes for rows 51:57,
   51:58 (R54-01(b), ratified at R). Applied here to 53-03-01, 53-04-01, 55-03-02, 55-09-02 (git legs). No
   ruling is needed.
3. **55-06-02 remainder wording (A5).** Recommendation: the "pre-registration before F" ordering and the F-time
   collect-check scratch outputs are the remainder; the B1-B6 files map. If the orchestrator prefers to re-run
   `collect-check` live, that is 7 extra `--collect-only` pytest processes and does not settle "before F".
4. **53-02-02's behaviour clause.** Disclose only (R57-04); the `62/60`, 977-line figures are true at `91a02ba001`
   and not at HEAD. No question.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | all runs and checks | yes | CPython 3.12.10 per the VALIDATION headers; ran during research | none needed |
| pytest + `tests.aa4_suite_netblock` | D57-01 runs | yes (`tests/aa4_suite_netblock.py` exists) | 8.4.2 per `53-VALIDATION.md` | none |
| git | legs, N/A record | yes | measured | none |
| pytest processes | guard | none running now (`ps -W | grep -i venv | grep -ic "pytho[n]"` printed 0) | -- | wait and recheck |
| Sibling EMS tree | #10/#11 builds read its identity | not probed (an agent must not name or run a command on it) | -- | if #10/#11 fail, the rows are gaps for the developer |
| `AskUserQuestion` | 57-06 | orchestrator only | -- | none (never agent text) |

**Missing dependencies with no fallback:** none. **With fallback:** none.

## Validation Architecture

(`workflow.nyquist_validation` is absent from `.planning/config.json`, so this section is enabled; no `security_enforcement` key either.)

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 on CPython 3.12.10 (`./.venv/Scripts/python.exe`), plugin `tests.aa4_suite_netblock`; record checks are committed `.py.txt` scripts |
| Config file | `pyproject.toml` (never edited; owns basetemp) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file or node>` (orchestrator only, background if over a minute) |
| Full suite command | none in this phase (the governed suite is excluded by Q2/Q4). Phase-level run: the committed 57 node groups G1-G7 (about 40-55 min, serial, background) |

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| LNYQ-01 / SC1 | Phase 52 N/A record cites the 12 commits and the empty diff | record check + git | `./.venv/Scripts/python.exe .planning/phases/57-.../57-NA-CHECK.py.txt` -> `PROBLEMS 0`; `--self-test` -> `SELF-TEST n/n`; `git diff --quiet bffd09d275119bfbad71eee4a700ba918f02a707 994578fbfe -- src schemas tests` exits 0 | Wave 0 (57-01) |
| LNYQ-01 / SC4 | Phase 54 rests on P54_W4, lines 289-303 quoted, no 54 row re-mapped | record check | same `57-NA-CHECK.py.txt` (compares the quoted lines with `git show 1ec1ad6674:...`); `git diff --quiet d37e54d481 HEAD -- .planning/phases/52-* .planning/phases/53-* .planning/phases/54-*` exits 0 | Wave 0 (57-01) |
| LNYQ-01 / SC2 | map covers all 37 rows, none omitted, each node PASSED at a recorded commit, no FAILED/ERROR | record check | `./.venv/Scripts/python.exe .planning/phases/57-.../57-NYQUIST-CHECK.py.txt --base <B> --end <EV>` -> `ROWS 37` ... `PROBLEMS 0`; `--self-test` | Wave 0 (57-02, 57-04) |
| LNYQ-01 / SC2 | no code changed | git | `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts` exits 0 (also `pyproject.toml .gitignore CLAUDE.md`) | exists |
| LNYQ-01 / D57-01 | every mapped node passes at the v6.3 run commit | existing tests | the 57 node groups, transcripts committed | Wave 0 (57-03) |
| LNYQ-01 / SC3 | the record equals the packet questions, holds verbatim answers, partial closes only those named, typed answer stops | record check | `./.venv/Scripts/python.exe .planning/phases/57-.../57-CHECKPOINT-NYQ-CHECK.py.txt --base <B> --end <rev>` -> `PROBLEMS 0`; `--self-test`; `--rehearse` -> `REHEARSE 5/5` | Wave 0 (57-05, 57-06) |
| LNYQ-01 / SC3 | the checkpoint itself | manual-only | blocking `checkpoint:human-verify`, orchestrator's own `AskUserQuestion`, 4 calls of 4 | n/a |
| Dispatch | every 57 plan carries the permitted-paths section and citation | record check | `./.venv/Scripts/python.exe .planning/phases/56-records-dispatch-rule-55-summaries-roadmap-lines-full-sha/56-DISPATCH-CHECK.py.txt` -> `PROBLEMS 0` | exists |
| Hygiene | no key-like text in new planning files | existing test | `tests/test_aa4_suite_credential_sweep.py` (add to the last node group, after the 57 files are committed) | exists |
| Hygiene | v6.2 carry scan unmoved | existing test + import | `tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet`; `carried_at("HEAD")` prints 27 | exists |

### Sampling Rate
- **Per task commit:** that plan's check script (`--self-test`, then default), `git diff --quiet` over the
  scope paths, `git diff --name-only | wc -l` prints 9, `git status --porcelain` count compared to the pre-task
  count (268 at start, plus only files under the 57 directory).
- **Per wave merge:** `56-DISPATCH-CHECK.py.txt` `PROBLEMS 0`; the 57 checks so far.
- **Phase gate:** all 57 checks `PROBLEMS 0`, all node groups with zero FAILED/ERROR lines, SC2 and SC4 diffs exit 0,
  credential sweep and carry test passed, then `/gsd-verify-work`-equivalent (gsd-verifier read-only; do not let
  it settle a refusal-path question, memory).

### Wave 0 Gaps
- [ ] `57-NA-CHECK.py.txt` (57-01), `57-NYQUIST-CHECK.py.txt` (57-02), `57-CHECKPOINT-NYQ-CHECK.py.txt` (57-05)
- [ ] `57-NODES-LIST.txt`, run transcripts (57-03), `57-NYQUIST-MAP.md` (57-04)
- [ ] Framework install: none

## Security Domain

Records-only phase. No auth, session, crypto, or input surface is added; ASVS V2-V4 and V6 do not apply. V5
(input validation) applies only to parsing the orchestrator's answers file and reading transcripts: strict
regexes, fail closed, answers decoded as JSON string literals (Phase 54's `_json_str`).

### Threat model guidance (CLAUDE.md § Threat models: name the enforcing check)

Every `mitigate` row below names a check that exists today or that a named task in the same plan creates. Rows
without an executable check are `accept` with a rationale.

| Threat | STRIDE | Disposition | Enforcing check (must exist or be created in the same plan) |
|---|---|---|---|
| T-57-01 an agent-authored or relayed answer recorded as the developer's | Spoofing / Repudiation | mitigate | `57-CHECKPOINT-NYQ-CHECK.py.txt` default mode (record equals packet byte for byte, status `NOT PERFORMED` until answered, answers as JSON string literals) and `--self-test` case "an answer not in the offered set is refused" (created in 57-05 Task for the check); plus the blocking `checkpoint:human-verify` in 57-06 (`autonomous: false`) |
| T-57-02 a typed Other answer mapped onto an option | Tampering | mitigate | `57-CHECKPOINT-NYQ-CHECK.py.txt --self-test` case "typed answer closes nothing and reports STOP" (57-05) |
| T-57-03 a partial ruling closing unnamed rows | Tampering | mitigate | same check, case "partial record: unasked rows read `Not ruled.`" and `--rehearse` form with unasked rows (57-05) |
| T-57-04 an edit under `phases/52-*`..`55-*` (incl. the two VALIDATION files) | Tampering | mitigate | `git diff --quiet d37e54d481 HEAD -- .planning/phases/52-* .planning/phases/53-* .planning/phases/54-*` exits 0, and `git diff --name-only d37e54d481 HEAD -- .planning/phases/55-*` equals the three 56-02 SUMMARYs; both asserted by `57-NA-CHECK.py.txt` (57-01) |
| T-57-05 a code, schema, test, script, pyproject, .gitignore or CLAUDE.md edit | Tampering | mitigate | `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts pyproject.toml .gitignore CLAUDE.md` exits 0, asserted by `57-NA-CHECK.py.txt` (57-01) and re-run in each plan's verify |
| T-57-06 a row mapped on a FAILED or ERROR node, a missing def, or a stale transcript | Tampering / Elevation | mitigate | `57-NYQUIST-CHECK.py.txt` default check (`ref_state`, `passed_clean`, `run_commit` quiet-diff to EV) and `--self-test` negative controls "a FAILED line unmaps its row" and "a node with def count 0 is a PROBLEM" (57-02) |
| T-57-07 an omitted or invented row | Tampering | mitigate | `57-NYQUIST-CHECK.py.txt` asserts the pinned blobs/counts (14, 19, 1, 3), `ROWS 37`, and `--self-test` case "drop one row" (57-02) |
| T-57-08 wrong-repo test run (bare `python`, sibling worktree shadow, T-1-28) | Tampering | mitigate | the transcript header regex in `57-NYQUIST-CHECK.py.txt` requires `./.venv/Scripts/python.exe` in `# command:`; self-test case "bare python in # command: is a PROBLEM" (57-02); the repo guard hook denies bare python (mechanical) |
| T-57-09 damage to the protected worktree (`git clean/reset/stash/checkout --`, scratch in repo) | Tampering / DoS | mitigate | per-task verify `git diff --name-only | wc -l` prints 9 and `git status --porcelain` count unchanged except files under the 57 directory; the guard hook denies the verbs (mechanical); dispatch prompts name the hand-revert path |
| T-57-10 the dispatch rule bypassed (a plan without its permitted-paths section or with paths outside `.planning/`) | Elevation | mitigate | `56-DISPATCH-CHECK.py.txt` D4 (`PROBLEMS 0`), already committed; run per wave |
| T-57-11 key-like text in new planning records | Information disclosure | mitigate | existing `tests/test_aa4_suite_credential_sweep.py`, run in the final orchestrator node group |
| T-57-12 a long run misread (stalled by Modern Standby, judged from a pipe) | Repudiation | mitigate | transcripts carry `# final:` read from the output file; the check requires exactly one final line last (57-02 `parse_nodes`); Kernel-Power 506/507 read recorded in the 57-03 SUMMARY (a written record, so the check is the transcript parse) |
| T-57-13 a carry-phrase line-start in a new record moving the v6.2 carry scan | Tampering | accept | the scan reads only `phases/52-*`..`55-*` and `v6.2-*.md`, and nothing is written there; rationale checked by `carried_at("HEAD")` printing 27 now; additionally covered by `tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet` in the final node group |
| T-57-14 the three known HEAD-red checks read as new failures | Repudiation | accept | already ruled (R52-03, C4, post-REC ruling); cited, not re-ruled |

## Sources

### Primary (HIGH, measured or read this session)
- `git show HEAD:` bytes of `53-VALIDATION.md`, `55-VALIDATION.md`; `git show` of test files for def counts
  (scratch `defs.py`, `rows.py` under the session scratchpad).
- `54-RESEARCH.md`, `54-NYQUIST-CHECK.py.txt`, `54-NYQUIST-MAP.md`, `54-RUN-NODES.txt`, `54-RECORD-RUNS.txt`,
  `54-GATE48-RUN.txt`, `54-CHECKPOINT-NYQ.md`, `54-CHECKPOINT-NYQ-PACKET.md`, `54-CHECKPOINT-NYQ-CHECK.py.txt`,
  `54-RULINGS-PLAN.md`, `54-01..08-PLAN.md` frontmatter.
- `55-CHECKPOINT-CLOSING-GATE.md` (P54_W4 `:289-303`, R54_01, R54_02), `55-REVIEW-PACKET.md:985-1006`,
  `55-POSTREC-RULING.md`, `55-PREREGISTRATION.md:80-90`, `55-06-PLAN.md:180-216`.
- `.planning/v6.3-MILESTONE-START-RULINGS.md` Q6, Q7, Q10, Q12; `v6.3-DISPATCH-RULE.md`;
  `56-DISPATCH-CHECK.py.txt`; `v6.2-CLOSE-RULINGS.md` § C4; `52-RULINGS-PLAN.md` § R52-03; `ROADMAP.md` Phase 57;
  `REQUIREMENTS.md` LNYQ-01; `tests/suite_estimates.json`; `tests/v62_closing_gate.py:438-452`.
- Read-only record-check runs and git commands as listed in each section (no file written outside scratch).

### Secondary / Tertiary
None. No web source was needed; this phase has no external library.

## Metadata

**Confidence breakdown:**
- Row counts, blobs, cells, nodes: HIGH (parsed from bytes; every node def count 1).
- Phase 52 evidence, P54_W4 lines, scope diffs, check outputs: HIGH (measured).
- Class tally: MEDIUM (A3-A7 are agent readings of D57-02, flagged for the planner and the developer).
- Run estimates: MEDIUM (from recorded seconds; G5 assumed).

**Research date:** 2026-11-19. **Valid until:** the next commit under `tests/`, `scripts/`, or to either VALIDATION
file, or until EMS HEAD moves (affects #10/#11).
