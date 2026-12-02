---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 05
subsystem: output-regeneration harness (generation 3, second half)
tags: [DSYN-01, DOUT-01, P69-A1, R66-D13]
requires: [69-04 (C69-F), C69-R (69-PREREG.md), R69-03, R69-04]
provides: [C69-G, START_COMMIT_69, OUTPUTS_69, sites_69, phase_69_table, emit_69_bytes, edits_table_69, halt_reasons_69, admitted_ids_69, ruled_after_69, phase_69_step, apply_plan_69, --emit69, --apply69]
affects: [69-06, 69-07]
key-files:
  modified:
    - tests/test_ems_v2_output_regen.py
    - tests/suite_shards.json
key-decisions:
  - "Agent pick (not a ruling): OUTPUTS_69 is a declarative family (generation-1 key terminal_sha256/terminal_length; derived key terminal_sha256 or a p67_crash_digest_* producer); the record test proves it equals § Moved sites in both directions"
  - "Agent pick (not a ruling): a Keep old halts only when the tree has changed that id's path from its START_COMMIT_69 bytes (the plan's 'Keep old with the tree changed'); Stop, Not ruled and a malformed heading always halt"
  - "Agent pick (not a ruling): a committed Phase 69 table without a record is no problem (69-06 commits table and packet before any ruling); a record without its table is"
  - "Agent pick (not a ruling): R69-03 HAND sites are not added to the site set (orchestrator reading)"
completed: 2026-12-02
---

# Phase 69 Plan 05: generation 3 of the output regenerator (C69-G) Summary

`tests/test_ems_v2_output_regen.py` now has a Phase 69 step. Its 59 re-keyed sites plus the
terminal golden are `cmp`-equivalent to 69-PREREG.md § Moved sites, checked against the record
under its pinned sha256. Every new value comes from a producer that already exists. `--emit69`
and `--apply69` exist and were not run. With no Phase 69 record committed, all 44 output_regen
nodes pass.

## Fixed values

- P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`
- PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`
- PLAN_BASE = START_COMMIT_69 = `94b96d5f9dd040d20ccb84222dcdba66f672aeaf` (`docs(69-04): summary`)
- Plan sha256 `1d3e8a3c334e0398564b84824e3e32d91acc9a7cd0d9b856b07e8df66def98dd`, the same at
  PLANS_COMMIT and in the tree. 69-PREREG.md sha256
  `74fc0d2cdaa509f42fccd38ca4899b245bbb1086c8904857e18933da9dc00de2`, not edited.
- At start: ancestry PLANS_COMMIT 1, HEAD = 69-04's SUMMARY commit, commit-window foreign count 0.
- Before-bytes: `69-05-test_ems_v2_output_regen.py.before.bytes` (sha256 `1108221b…8d15`) and
  `69-05-suite_shards.json.before.bytes` (sha256 `284eef89…e40a`). Both come from `git show
  PLAN_BASE:<path>` and were `cmp`-equal to the tree at start. No hand-revert was needed.

## C69-G

`8d87a08394286a52272e8a5fef29c012cd9e5bd6` `test(69-05): generation 3 of the output regenerator
(DOUT-01, P69-A1)`

```text
M	tests/suite_shards.json
M	tests/test_ems_v2_output_regen.py
```

- `tests/test_ems_v2_output_regen.py`: 1180 lines added, 7 removed. After: 244823 B, sha256
  `319e16e96e108402742d113ac501a23c5c213ae33593ac49b289eb7ed225fbac`, no CR, no tab. The only
  non-ASCII character added is `§` (5 lines), which the file already used.
- `tests/suite_shards.json`: 2 lines changed. After: 16394 B, sha256
  `c6179c860d24f50a194676084263050e5b79936af11686181e3fe15b3fa624c9`.

### Existing lines changed (7, no assertion among them)

1. The `admitted_tree_problems` docstring's last line was extended. Its body now runs
   `phase_69_step(final, fresh, *committed_69())` after `frozen_67_step` and appends
   `the committed Phase 69 record halts: <reason>` for each `committed_halts_69()` reason.
2. `USAGE` gains `| --emit69 | --apply69 <ID>...`.
3. In `main`, `modes` gains `emit69, ids69 is not None`. The empty-ids check becomes
   `[] in (ids, ids67, ids69)`, and the regeneration branch also covers `emit69`.
4. `SITE_CONSTANTS` and its comment: the union also takes `{_constant_67(s) for s in OUTPUTS_69}`.
   The value does not change, because the set is a subset of the existing union.

### What was added

- Constants: `START_COMMIT_69` (a 40-hex literal, equal to PLAN_BASE; the grep count is 1),
  `PH69`, `RULINGS_RECORD_69`, `EDITS_TABLE_69`, `PACKET_69`, `MOVED_KEYS_69`, `OUTPUTS_69`,
  `PATHS_69`, `QUESTION_KINDS_69` (Y01..Y10), `PATH_OF_69`, `ID_OF_69`, `SECTION_HEADING_69`,
  `HALTING_69 = ("Stop",)` and `KEEP_OLD_69`.
- Sites: `rekeyed_sites_69()` re-keys all 101 OUTPUTS_67 sites at START_COMMIT_69. Each old line
  is the site's line after Phase 67: the admitted Phase 67 edit's new line, else its
  START_COMMIT_67 line. Generation-1 sites go through the existing `rekey_sites(table,
  start_bytes_69)` and derived sites are ranked by line. `sites_69()` is the 59 OUTPUTS_69 sites.
- Table and record: `phase_69_table`, `emit_69_bytes`, `edits_table_69`, `_section_lines_69`,
  `_kept_old_69`, `halt_reasons_69(text, tree=None)`, `admitted_ids_69`, `committed_69`,
  `committed_halts_69`, `presence_69_problems`, `question_bytes_69` and `table_drift_69`.
- After-binding in the CR67-01 shape: `packet_after_69`, `ruled_after_69(record, packet)`,
  `committed_ruled_69`, `ruled_after_problem_69` and `_question_shows_69`.
- Step and apply: `_start_problem_69` (the WR67-02 shape), `phase_69_step(stepped, fresh, record,
  raw, *, ruled=None)` and `apply_plan_69(ids, admitted, table, fresh, tree, pre, *, halts,
  ruled=None)`, which mirrors `apply_plan_67`.
- `descends_from(commit)` uses `rev-list HEAD`. `write_planned(planned)` is the writer.
  `_main_emit69` writes only EDITS_TABLE_69.
- `_main_apply69` checks, in order: the ancestry check (exit 3), record and table presence, the
  parse, the halts, a regeneration, the chain, `frozen_67_step`, then `apply_plan_69`, then the
  writer.
- Module docstring paragraph "Generation 3, second half (Phase 69, P69-A1, DOUT-01)" and two
  usage lines.

### Site count and equality with § Moved sites

| Measure | Value |
|---|---|
| OUTPUTS_69 sites | 59 (22 generation-1, 37 derived) |
| Re-key warnings at START_COMMIT_69 (all 101 sites) | 0; no generation-1/derived line collision |
| § Moved sites MOVED entries | 59; their identity tuples equal `_MOVED_SITES_69` |
| Old line and fresh new line vs the record | equal for all 59 |
| Other generation-1/2 sites moved by the fresh regeneration | 0 of 42 |
| Y01 whole | 7374 B `6a9c2aa3…a755` -> 7649 B `c039470a…f259`, as the record says |
| Moved files | 10 = PATHS_69 = the table's questions; each edit count equals the record's MOVED_FILE count |
| Sites without an existing producer | 0 (no STOP) |
| R69-03 HAND sites (terminal.py:86, :427, :428) | not in the site set; they stay 69-07's hand edits |

### New nodes (7)

- `test_the_phase_69_sites_are_the_preregistered_moved_set`
- `test_emit69_writes_only_the_phase_69_table`: the repository root is a temporary directory for
  the write legs. The real EDITS_TABLE_69 is unchanged and does not exist (count 0).
- `test_apply69_writes_only_admitted_ids`: the writer and the regeneration are in-memory stand-ins.
- `test_apply69_refuses_before_start_commit_69`
- `test_the_phase_69_record_halts_on_stop_keep_old_and_malformed_headings`: every answered form is
  built in memory.
- `test_the_phase_69_step_is_load_bearing`: in memory. The `ruled_after_problem_69` and
  `_question_shows_69` disarms use `monkeypatch.context() as disarm`. With the step disarmed, the
  applied tree fails at exactly the 10 moved paths.
- `test_no_phase_69_value_is_read_from_a_site_constant`: AST. Its disarm leg swaps in the
  generation-1 scope.

## Measurements

| Run | Exit | Result |
|---|---|---|
| ruff check (the edited file only) | - | All checks passed |
| `tests/test_lint_line_length_regression.py` | 0 | 8 passed |
| `69-05-regen.txt`, first run | 1 | 3 failed, 41 passed (test-side faults, fixed; see Deviations) |
| `69-05-regen.txt`, final run | `PYTEST_EXIT=0` | **44 passed** in 201.64 s |
| moved-file modules (`69-05-moved.txt`, 9 modules, `-rfE`) | `PYTEST_EXIT=1` | 189 failed, 700 passed in 362.36 s |
| whole-tree `--collect-only` (`69-05-collect.txt`) | 0 | **9517** collected, 9517 node lines, 0 unowned |
| `tests/test_suite_shard_partition.py` + line-length | 0 | 19 passed |

- Reds outside output_regen: the 189 FAILED lines reduce to 38 function-level nodes with sha256
  `34558c725000443fcb55e20fd254b271b9c5cf20a24476992187c38839845559`. That file is `cmp`-equal to
  `69-04-reds.txt` (REDS_SAME_AS_69_04).
- Shard counts: shard-1 57, shard-2 1534, **shard-3 1647 -> 1654**, shard-4 1498, shard-5 1305,
  shard-6 3469. **unsharded_collected 9510 -> 9517** (+7, the seven new nodes). Only those two
  numbers were edited (R66-D13).
- Harness runtime: 159.86 s (69-04) -> 201.64 s. That is +41.8 s on shard-3. Shard `seconds`
  were not re-measured; 69-11 re-measures them.

## Deviations

1. **Test-side faults on the first run, fixed before commit.**
   - In this repository, pytest's `tmp_path` lies inside the repository (`.pytest-temp`), so
     `main --apply69` correctly refused the work directory with exit 2. The two `--apply69` main
     legs now set `_inside_repository` to `lambda _v: False` in memory, the pattern the
     generation-2 refusal test already uses.
   - The AST test selected Phase 69 functions by `endswith("69")`, which missed `phase_69_table`,
     `emit_69_bytes` and `phase_69_step`. It now selects names containing `69`.
   - Neither fix changed library code.
2. **`apply_plan_69` signature. Agent pick (not a ruling).** The design text says
   `apply_plan_69(ids, work)`. The function mirrors `apply_plan_67`'s full signature instead, and
   `_main_apply69(ids, work_dir)` is the `(ids, work)` entry point.
3. **Generation-1 re-key reuses `rekey_sites`; derived sites have a sibling ranking. Agent pick
   (not a ruling).** `rekey_sites` covers only sites that have an origin. Derived sites are ranked
   by START_COMMIT_67 line among equal lines, which is the same rule the 69-02 probe used (MAPWARN 0).

## Forward finding for 69-07 (not fixed: outside this plan's scope; for the orchestrator)

`frozen_67_step` (69-04, C69-F) accepts each admitted Phase 67 path only at its **working-tree**
bytes, and only when they equal the Phase 67 ruled after. All 10 Phase 69 moved files are also
Phase 67-admitted paths (X02, X03, X04, X05, X07, X08, X09, X12, X13, X18).

`69-05-applied-probe.py` (in memory; `_tree_bytes` answers the stepped bytes through a
MonkeyPatch named `disarm`, undone in `finally`) simulates the tree after a full Accept and apply:

- `frozen_67_step` gives **10** problems, one per moved path, e.g. `docs/run_service/TERMINAL_RECORD_GOLDEN.json: X02 tree bytes 7649 B sha256 c039470a2ee3cc7d are not its ruled after 7374 B sha256 6a9c2aa38e3b8783`.
- `admitted_tree_problems` gives **30** problems: those 10, plus 10
  `before Y<nn> it is not its START_COMMIT_69 bytes` (the Phase 69 step gets the wrong pre
  bytes), plus 10 output mismatches.
- On today's tree, the same gate gives `[]`, and the Phase 69 step itself gives `[]`.

So once 69-07 applies, `test_every_admitted_output_equals_a_fresh_regeneration`,
`test_the_phase_67_tree_is_frozen_from_its_committed_record` and
`test_the_frozen_phase_67_step_is_load_bearing` will fail. The last two assert tree bytes equal to
the Phase 67 ruled afters, which is not one of 69-07's "hard-coded figures". `_main_apply69` would
also refuse a re-run after a partial apply.

A likely repair is for `frozen_67_step` to read START_COMMIT_69 bytes instead of the working tree,
plus matching assertion edits in the two 69-04 tests. That changes C69-F code and existing
assertions, which this plan forbids ("additive only"). It needs a ruling before 69-07. This plan's
own acceptance criteria are unaffected.

## Agent picks (not rulings)

- The four frontmatter key-decisions, and Deviations 2 and 3.
- The Keep-old halt text: `Keep old: <id> <path> is not its START_COMMIT_69 bytes in the tree`.
- The ancestry refusal: `refused: HEAD does not descend from START_COMMIT_69 <hash>`, exit 3,
  before any record read or regeneration.
- `_MOVED_SITES_69` was generated from the record by `69-05-tuple.py` (never retyped).

## Delta checks (at close)

- Whole porcelain: 268 lines, `cmp`-equal before and after (PORC_SAME). Refs: `origin/main`
  `ee9aa255…3ede` before and after (REFS_SAME). The three scripts' sha256 values equal P0's
  (SCRIPTS_SAME).
- `git diff --name-only HEAD -- src tests schemas docs` prints only
  `tests/demo3_run_request_draft.py`. The scoped porcelain count is 18.
- P0 pins unchanged: the authorization and request schemas, RUN_REQUEST_RULING_RECORD.json, the
  v4.1 consumption record and audit, `pyproject.toml`, `.gitignore`, `scripts/` and
  `tests/suite_estimates.json`. `.planning/milestones/v4.1-MILESTONE-AUDIT.md` is absent. There are
  8 `src/hayes_verify/run_service_*.py` modules.
- Paths outside `.planning/` changed since PLANS_COMMIT: C69-L's schema and module, and the
  C69-F/C69-G test-side pair. Nothing else.
- STATE.md, ROADMAP.md and REQUIREMENTS.md: unchanged. No tracking helper was called. Foreign
  commits in the window: 0.
- `--emit69` and `--apply69` were not run. No `69-WOUT-EDITS.json` exists.

## Threat register

- T-69-05-01: `test_apply69_writes_only_admitted_ids` and `test_the_phase_69_step_is_load_bearing`
  pass.
- T-69-05-02: `test_no_phase_69_value_is_read_from_a_site_constant` passes.
- T-69-05-03: `test_the_phase_69_sites_are_the_preregistered_moved_set` passes, with the record's
  sha256 asserted.
- T-69-05-04: `test_apply69_refuses_before_start_commit_69` passes.
- T-69-05-05: `test_the_phase_69_record_halts_on_stop_keep_old_and_malformed_headings` passes.
- T-69-05-06 (accept): offline only, under `-p tests.aa4_suite_netblock`.

## Self-Check: PASSED

- FOUND: `tests/test_ems_v2_output_regen.py`, `tests/suite_shards.json`, this file.
- FOUND: commit `8d87a08394286a52272e8a5fef29c012cd9e5bd6` (C69-G).
