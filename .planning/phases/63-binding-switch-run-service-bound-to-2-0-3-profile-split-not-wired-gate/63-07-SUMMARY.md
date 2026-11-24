---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
plan: 07
subsystem: run-records builder gate; run-service pin split
tags: [WREC-01, WSPLIT-01, RV1, RV2, RV4, CR63-WR-01, CR63-WR-02, CR63-WR-03, gap-closure]
requires: [63-06]
provides:
  - the capability gate _capability_problems (four sub-rules value, self-rebind, unpinned-store, nested-def), WRITER_CALL_ONLY, ROUND4_PLANTS, ROUND4_DISARMED
  - test_the_pin_split_record_names_both_pin_checks and the corrected test_each_pin_is_checked_in_its_own_place
  - docs/ems_v2/ems_v2_pin_split_record.md naming both profile-pin checks, RV2 cited (sha256 1ee1f2fc...6056)
affects: [64]
key-files:
  created: []
  modified:
    - tests/test_ems_v2_run_records_purity.py
    - tests/test_run_service_entry_sources.py
    - docs/ems_v2/ems_v2_pin_split_record.md
decisions:
  - "Agent pick, not a ruling (pre-registered in 63-07-PLAN.md): the reading of RV1's 'pinned to the method's first parameter' as the direct-body pin plus the self-rebind refusal"
metrics:
  completed: 2026-11-23
  tasks: 3
---

# Phase 63 Plan 07: review gap closure (RV1, RV4, RV2) -- summary

This plan closes the Phase 63 code-review gaps under the rulings in 63-REVIEW-RULINGS.md. It changes tests and one
record only. No src file changed, and the builder and the staged 2.0.3 records are byte-unchanged.

- **RV1 (CR63-WR-01/02) + RV4 (N1).** A third builder gate, `_capability_problems`, has four sub-rules:
  - `value`: a writer-only callable may appear only as the direct `func` of a Call;
  - `self-rebind`: any rebind of `self` or of `__init__`'s first parameter is refused;
  - `unpinned-store`: every attribute store is refused except `<first>.problems` directly in
    `RunRecordsRefusal.__init__`'s body;
  - `nested-def`: every def that is not at module top level, and is not that `__init__`, is refused. This rule is
    structural and allowlist-shaped.
- **RV2 (CR63-WR-03).** The WSPLIT-01 test and the split record now name both profile-pin checks:
  - stage 1 `_ems_authority_path_ok` (SVC_EMS_AUTHORITY_PATH_INVALID);
  - stage 2 `_ems_pin_matches` (SVC_EMS_PIN_MISMATCH).

  Each check is load-bearing alone and together.

## Dispatch

Governed by `.planning/v6.5-DISPATCH-RULE.md`. Permitted paths, verbatim from the plan:

- src/: none
- schemas/: none
- tests/: `tests/test_ems_v2_run_records_purity.py`, `tests/test_run_service_entry_sources.py`
- docs/: `docs/ems_v2/ems_v2_pin_split_record.md`
- scripts/: none
- .planning/ (only these): `.planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-07-SUMMARY.md`

No path outside this list was edited. STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched, and no gsd-sdk
state/roadmap/requirements/phase helper was called.

## Commits

PLAN_BASE = P0 = `09451d9ee3756fd22f4211e2cfaa8a0fc478c7e7`.

| Commit | Hash | Name-status |
|---|---|---|
| C63-7a | `5e982a83b3cbccfedc831d6ae1d292a1e124d2f0` | `M tests/test_ems_v2_run_records_purity.py` (+379 / -0) |
| C63-7b | `bea0f18e08bb7637601e66b569feda0a8e6ce816` | `M docs/ems_v2/ems_v2_pin_split_record.md` (+2 / -1), `M tests/test_run_service_entry_sources.py` (+71 / -17) |
| SUMMARY | this commit | `A` this file |

The 17 deleted lines in entry_sources all fall after `REPO_ROOT: Final[Path]`, in the rewritten body of
`test_each_pin_is_checked_in_its_own_place`. The text before the 63-05 block is byte-identical to PLAN_BASE. The
bodies of `test_the_pin_split_record_states_the_ruled_split` and `test_the_pin_split_record_check_is_load_bearing`
are unchanged (verify `BODY_CHANGED` passed).

## Test results (pytest's own summary lines)

| Run | Result | Exit |
|---|---|---|
| purity file (Task 1 verify) | `58 passed` (36 before) | 0 |
| entry_sources `-k "pin or split"` | `4 passed, 9 deselected` | 0 |
| line-length regression (after each edit) | `8 passed` | 0 |
| `seam` (63-04 Task 3 list) | `14 failed, 196 passed in 102.50s` | 1 (the 14 carried reds) |
| `sweeps` (consumption-record, credential, line-length) | `10 passed in 150.89s` | 0 |

Judge `63-07-judge.py` is a copy of 63-05-judge.py with three changes: the `63-07-` prefix, the 14th NEW node, and
an added explicit 210/196/14 figure check. It reports:

- `CARRIED 98 sha 69647bf1; in this run's files 14`;
- `SEAM nodes 210 passed 196 red 14`;
- `NEW_63_05 14 all PASSED`;
- `SWEEPS nodes 10 PYTEST_EXIT=0`;
- `JUDGE_OK 63-07`.

The seam's red set is exactly the 14 carried nodes:

- command 3;
- entry 7;
- entry_sources 4, the masked-row parametrizations `drop_every_platform_record`, `drop_every_repository_record`,
  `drop_the_first_record` and `every_minimum_count_99`.

There is no unexpected red.

## Measured against pre-registered (RV1 + RV4)

Every combined set, every line and every per-rule disarm set matches the plan's table exactly. Nothing was shaped.

| Plant | Combined (line) | value off | self-rebind off | unpinned-store off | nested-def off |
|---|---|---|---|---|---|
| module_list_append | `{value:write_bytes}` (198) | `{}` | same | same | same |
| module_dict_subscript_store | `{value:load_inputs}` (198) | `{}` | same | same | same |
| setdefault_into_module_dict | `{value:write_bytes}` (198) | `{}` | same | same | same |
| class_attr_list_append | `{value:replace}` (199) | `{}` | same | same | same |
| pass_capability_to_outside_fn | `{value:write_bytes}` (199) | `{}` | same | same | same |
| exempt_self_rebind | `{self-rebind, value:write_bytes}` (56, 198) | `{self-rebind}` | `{value:write_bytes}` | same | same |
| unpinned_problems_store | `{unpinned-store}` (57) | same | same | `{}` | same |
| nested_def_closure_in_writer | `{nested-def}` (198) | same | same | same | `{}` |
| real builder | `[]` | `[]` | `[]` | `[]` | `[]` |

Further measured facts:

- `_scope_problems` and `_construct_problems` give `[]` on all eight plants. This is recorded by the miss test.
- The builder has exactly one pinned store, and the first parameter is `self`.
- `_top_def_ids` gives 10 ids, which equals the builder's FunctionDef/ClassDef count.
- `WRITER_ONLY - WRITER_CALL_ONLY == {data, repo_root, target, tmp}`.

## RED proofs (in memory only; every one an AssertionError)

Runner `63-07-red1.py` (Task 1):

- (a) `WRITER_CALL_ONLY` set to `frozenset()`: all six probe plants fail `test_each_round4_plant_is_refused`.
- (b) `_pinned_store_ids` set to return `(set(), "self")`: `test_the_builder_holds_no_writer_capability_value`
  fails.
- (c) `_top_def_ids` set to admit every def: `test_each_round4_plant_is_refused[nested_def_closure_in_writer]`
  fails.
- (d) `_pinned_store_ids` set to pin `self.problems` at any depth in `__init__`:
  `test_each_round4_plant_is_refused[unpinned_problems_store]` fails.
- (e) `_top_def_ids` set to return `set()`: `test_the_builder_holds_no_writer_capability_value` fails.
- Restored: all new Task 1 tests pass (`RESTORED all pass`).

Runner `63-07-red2.py` (Task 2):

- (f) the `_ems_authority_path_ok` pair dropped from `request_contract._REQUEST_CHECKS`: both
  `test_each_pin_is_checked_in_its_own_place` and `test_the_pin_split_record_names_both_pin_checks` fail.
- (g) `_ems_pin_matches` made to accept the 2.0.3 commit and blob: `test_each_pin_is_checked_in_its_own_place`
  fails.
- (h) `SPLIT_CHECKED_BY_LINE` set to OLD_CHECKED_BY_LINE: `test_the_pin_split_record_states_the_ruled_split` fails.
- Restored: all four pin/split tests pass (`RESTORED all pass`).

## The record

`docs/ems_v2/ems_v2_pin_split_record.md` was edited by a Python bytes script. One line, `profile_pin_checked_by`,
was replaced by two lines: the corrected `profile_pin_checked_by` and `profile_pin_wording_ruling: RV2 ...`.

| | Bytes | Lines | sha256 |
|---|---|---|---|
| old | 2217 | 20 | `f3817379ed23086757f4c589b0f9c7f6759c44adcb4261664fcefe371bf538fd` |
| new | 2556 | 21 | `1ee1f2fcccb238a9fc5e9bcde619828f4f49adfdafe965797fa3076ed3536056` |

Both versions are LF only with no CR, and the numstat is `2 1`.

## The 23 new nodes

`tests/test_ems_v2_run_records_purity.py` (22):

- `test_the_builder_holds_no_writer_capability_value`
- `test_the_round3_gates_miss_each_round4_plant[module_list_append|module_dict_subscript_store|setdefault_into_module_dict|class_attr_list_append|pass_capability_to_outside_fn|exempt_self_rebind|unpinned_problems_store|nested_def_closure_in_writer]` (8)
- `test_each_round4_plant_is_refused[...same eight ids...]` (8)
- `test_the_capability_gate_is_load_bearing`
- `test_each_capability_rule_is_load_bearing[value|self_rebind|unpinned_store|nested_def]` (4)

`tests/test_run_service_entry_sources.py` (1):

- `test_the_pin_split_record_names_both_pin_checks`

## CHECK63 (`63-DISPATCH-CHECK.py.txt`)

| After | `--end HEAD` | `--self-test` |
|---|---|---|
| C63-7a | `PROBLEMS 0` | `SELF-TEST 93/93` |
| C63-7b | `PROBLEMS 0` | `SELF-TEST 93/93` |
| before the SUMMARY commit (Task 3) | `PROBLEMS 0` | `SELF-TEST 93/93` |

## Rulings applied

- **RV1**, "Gap-close in Ph 63 (Recommended)" (CR63-WR-01 + CR63-WR-02): the `value`, `self-rebind` and
  `unpinned-store` sub-rules, with the six probe plants and the pin control.
- **RV4 (N1)**, "Add nested-def rule to 63-07 (Recommended)": the `nested-def` sub-rule and the plant
  `nested_def_closure_in_writer`. N1 is closed by the nested-def rule.
- **RV2**, "Fix test + record wording (Recommended)" (CR63-WR-03): the corrected test, the new record node and the
  record wording. RV2 is cited in the record.
- Agent pick, not a ruling: two parts of the pin are the orchestrator's reading of RV1's "pinned to the method's
  first parameter", namely the direct-body pin and the self-rebind refusal. This reading was pre-registered in the
  plan.

## Open item

re-review of the 63-07 diff pending (RV1 'Then re-review.'); Phase 63 not closed until done

## Carried debt

- CR63-IN-01..04: RV3, "Carry to Phase 64 (Recommended)".
- N2, the module-level/class-body container rule: RV5, "Carry, not planned (Recommended)". T-63-61 is `accept`.
- N3: the F2 gap is widened by these 23 nodes. `tests/suite_shards.json` was not edited. Phase 64's phase-end
  comparison will see the 23 nodes as ADDED.
- Debt carried from earlier plans:
  - CR62-IN-01..07, CR62R2-IN-01..04, CR62R3-IN-01;
  - the R63-02 98 carried nodes (sha256 `69647bf1...dfdf4`);
  - the R63-04 and P1 packet nodes;
  - F2, F3 and F4.

## Deviations from Plan

1. **Judge: an added figure check.** `63-07-judge.py` adds an explicit `(seam nodes, passed, red) ==
   (210, 196, 14)` check, `STOP_SEAM_FIGURES`. The plan lists these as the judge's expected figures, but the 63-05
   judge did not assert them. The check is additive and it passed.
2. **Extra helper constant.** `RULE_SIDS`, a map from rule id to sid used by `_rule_sids`, is a small addition
   beyond the constants the plan names. The change is still additive only, with 0 deleted lines.

There were no STOPs. No red node is off the carried list. No forbidden git verb was used.

## Threat Flags

None. The edits are test and record text only, with no new surface.

## Worktree

Before and after: `-uall` porcelain 292 lines, porcelain count 268, `git diff` sha256 `d84eeab9...8e62`. All three
`cmp` checks are equal (Task 3 verify). All scratch files are outside the repository, under the `63-07-` prefix.

## Self-Check: PASSED

- C63-7a `5e982a83b3` and C63-7b `bea0f18e08` exist on the branch.
- Every modified file is present.
- TASK1_OK and TASK2_OK were printed by the plan's one-liners.
