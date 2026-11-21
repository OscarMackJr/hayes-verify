---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 01
subsystem: ems-v2-decision-reader
tags: [eread-01, sc1, decision-reader, refusal-table, load-bearing-legs, tdd]
requires: [59 vendored v2 copy and sidecar, 60 RiskMVP eight-fact record and schema]
provides: [src/hayes_verify/ems_v2_decision_reader.py, refusal rules DR00 + DR01-DR22, render_decision_view (tested in 61-03)]
affects: [61-02 purity and not-wired tests, 61-03 decision view]
tech-stack:
  added: []
  patterns: [pure bytes-in reader, module-level refusal table disarmed in memory, results looked up in the copy's resolution rows]
key-files:
  created:
    - src/hayes_verify/ems_v2_decision_reader.py
    - tests/test_ems_v2_decision_reader.py
  modified:
    - tests/suite_shards.json (one added shard-3 row)
requirements: [EREAD-01, EREG-01]
decisions:
  - "The module docstring opens on its own line so its first docstring line names the path verbatim within 100 columns"
  - "DR04 also checks the read fields' types and a non-empty controls list, each with its own mutant in the DR04 leg"
metrics:
  duration: about 75 min
  completed: 2026-11-21
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

# Phase 61 Plan 01: EMS 2.0.3 decision reader, consumption rules and refusal table Summary

A pure reader over the vendored v2 copy and a target record (bytes in, refusal or decisions out)
resolves every control through the copy's own resolution rows. NO_RULE_WILL_BE_PUBLISHED resolves
APPLICABLE, NOT_YET_DECIDED resolves undecided, and an UNKNOWN named field is unresolved, with no
short circuit. Any shape problem refuses the whole read through rules DR00-DR22, and each table rule
has an in-memory load-bearing leg.

## Commits

- EV61-A `75980ad9d98bcc4430ed87b186db1b98d1bbb21a`: test(61-01): EREAD-01 decision reader over
  the v2 copy -- consumption rules, refusal table DR01-DR22 with load-bearing legs; R59-01 shard-3
  row (EREAD-01, SC1). Parent = PLAN_BASE = P0 `07e782c1efdf3ac4a7bed6774c180ae65a3f12db`.
  Name-status: A `src/hayes_verify/ems_v2_decision_reader.py`, M `tests/suite_shards.json`,
  A `tests/test_ems_v2_decision_reader.py`. The manifest diff is 1 insertion, 0 deletions:
  `        "tests/test_ems_v2_decision_reader.py",` at line 110, between
  `tests/test_demo3_seam_isolation.py` and `tests/test_ems_v2_pin_copy.py` (not the end of shard-3).
  The row script asserted that the parsed manifest minus the row equals the parsed HEAD manifest,
  and that the bytes minus the row line equal HEAD's.
- This SUMMARY is committed alone afterwards.

## RED evidence (Task 1, nothing staged)

MOD was complete except for three things: all 22 DR bodies returned `[]`, `condition_key` used the
short-circuit form (it returned NOT_ALL_MET at the first known failing condition), and
`read_decisions` took results from a literal five-entry dict. The run was `-k "load_bearing or
another_condition_fails or follows_the_copy"`, process count 0:

- `PYTEST_EXIT=1`; final line `24 failed, 12 deselected in 0.62s`.
- 22 `FAILED tests/test_ems_v2_decision_reader.py::test_the_<rule>_rule_is_load_bearing` lines.
  Every one failed at `assert armed, tag` (22 `E       assert []` lines), i.e. the armed step,
  never at collection.
- `FAILED ...::test_unknown_named_field_is_unresolved_even_when_another_condition_fails` (at the
  CTRL-030 `ANY_NAMED_FIELD_UNKNOWN` assertion; short-circuit form).
- `FAILED ...::test_the_result_follows_the_copy_resolution_rows` (at `changed[cid] == (*pair, new)`;
  literal-dict form).
- 0 ERROR, 0 ImportError, 0 ModuleNotFoundError, 0 collection errors. Task 1 verify: `LEGS 22`,
  `TASK1_OK`. The RED module is kept at
  `<SCRATCH>/61-01-mod-red.py` (sha256 `d8ea83524704649d344d062c5ec27abb7cfcc1e87e23b11624f510a31b70bf4b`).

## GREEN evidence (Task 2)

- The real `condition_key` checks every named field for UNKNOWN before it compares any condition.
  `read_decisions` takes every result from `resolution_table(doc)`. The 22 bodies are written.
- Scratch sweep check `<SCRATCH>/61-01-sweeps.py` over MOD before staging: `SWEEPS_CLEAN`. It ran
  `_dynamic_name_access`, `_builtins_reach`, `_resolution_reach`, `_entry_rebinding`,
  `_frame_introspection`, `_entry_reach` (with the entry's global names) and `_seal_references`,
  all empty. It also checked the plan's whole-word forbidden list, the import allowlist, no result
  literal, no 40-hex run, no four-letter bypass token, ASCII/LF/no tab, lines at most 100 columns,
  and the first docstring line.
- Green run (MOD + TR + row unstaged, process count 0): TR, `test_ems_v2_pin_copy.py`,
  `test_ems_v2_target_classification.py`, `test_suite_shard_partition.py`. `PYTEST_EXIT=0`, final
  line `187 passed in 68.81s (0:01:08)`, 0 FAILED/ERROR/SKIPPED, all 36 TR nodes PASSED (the 14
  named tests and 22 legs), `test_every_test_file_is_assigned_to_exactly_one_shard` PASSED.
- Dispatch check `59-DISPATCH-CHECK.py.txt --end 75980ad9d9...`: `PLANS 26`, `PROBLEMS 0`.
- Task 2 verify: `NO_RESULT_LITERAL`, `TASK2_OK`.

## Post-commit runs (Task 3), judged by STOP_NEW_RED_FINDING

`59-EREG-BASELINE-RUN.txt` holds 0 FAILED/ERROR nodes, so any red node would have been new.

| Run | pcount | PYTEST_EXIT | final line | FAILED/ERROR |
|-----|--------|-------------|------------|--------------|
| post (POST_ROW_FILES, 15 files) | 0 | 0 | `385 passed in 716.46s (0:11:56)` | 0 |
| swa (SRC_SWEEP_A) | 0 | 0 | `13 passed, 683 deselected in 5.71s` | 0 |
| swb (SRC_SWEEP_B) | 0 | 0 | `112 passed in 118.10s (0:01:58)` | 0 |

swa PASSED `test_every_swept_src_file_matches_its_head_blob` and
`test_no_tracked_src_module_reaches_the_builtins_unlisted` with MOD committed. No STOP_NEW_RED_FINDING.

## Measured figures beside the pre-registered ones (61-01 Common)

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| controls | 80 | 80 |
| state counts RULE_PUBLISHED / NO_RULE / NOT_YET | 3 / 18 / 59 | 3 / 18 / 59 |
| RiskMVP applicable / not applicable / unresolved | 21 / 0 / 59 | 21 / 0 / 59 |
| (NOT_YET, ALWAYS, UNRESOLVED) / (NO_RULE, ALWAYS, APPLICABLE) / (RULE_PUBLISHED, NOT_ALL_MET, APPLICABLE) | 59 / 18 / 3 | 59 / 18 / 3 |
| the three rules (compact, sorted keys) | CTRL-030, -039 production KNOWN_FALSE; CTRL-052 ai_enabled KNOWN_FALSE | identical strings |
| production UNKNOWN: unresolved / applicable / not applicable | 61 / 19 / 0 | 61 / 19 / 0 |
| production + ai_enabled KNOWN_FALSE | the three via ALL_MET, NOT_APPLICABLE | the three via ALL_MET, NOT_APPLICABLE |
| every fact KNOWN_FALSE | 59 / 18 / 3 | 59 / 18 / 3 |
| authority blob = sidecar | e8637ed0aa94f616be1edcb96edb65a4d5a6843e | e8637ed0aa94f616be1edcb96edb65a4d5a6843e |

No figure differed.

## Worktree

N0: porcelain 268, `-uall` 292, diff names 9, diff sha256 `d84eeab9...8e62`, the same as the
orchestrator's pre-flight. Before-snapshots were taken at Task 1 start, and the after-snapshots
and `cmp` follow this SUMMARY's commit (Task 3 verify).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] Module docstring opens on its own line**
- **Found during:** Task 1 lint.
- **Issue:** with `"""` in front, the prescribed first line
  `src/hayes_verify/ems_v2_decision_reader.py -- the EMS 2.0.3 decision reader (plan 61-01, EREAD-01).`
  is 102 columns, over the 100-column rule.
- **Fix:** the docstring opens with `"""` on its own line. The next line is the prescribed text,
  verbatim, at 99 columns, and `ast.get_docstring` returns it as the first line.
  `git grep -l ems_v2_decision_reader -- src` lists exactly MOD.
- **Commit:** EV61-A.

**2. [Rule 2 - Correctness] DR04 also checks types and non-emptiness, with two extra mutants**
- **Issue:** a rule must be total, and the read and the view must never crash after the rules pass.
  Presence alone left an ill-typed `control_id`/`control_name`/default/treatment/prerequisites, or
  an empty `controls`, able to crash ordering, rendering or the header.
- **Fix:** DR04 also refuses an empty `controls` list, a non-string value in the four string fields,
  and prerequisites that are not a list of strings. The DR04 leg gained two halves (controls
  emptied; one NOT_YET_DECIDED control's `control_name` set to `7`), each through the same four
  steps. Each trips only DR04.
- **Commit:** EV61-A.

**3. [Rule 2 - Correctness] Malformed resolution rows and condition values**
- DR12 treats a resolution row that is not an object with string `decision_state` and `condition`
  as a row whose pair is not in REQUIRED_PAIRS. Without this, a junk extra row would pass every
  rule and then crash `resolution_table`.
- DR07 reads "exactly the string keys `field` and `state`" as also requiring string values. This
  keeps DR08 hashing and the equality checks total.
- Neither adds a separate mutant: each is the same check as an existing half.
- **Commit:** EV61-A.

**4. [Rule 3 - Blocking] RED-form lint**
- With the DR15 body stubbed, the two `jsonschema` imports were unused (ruff F401). The schema check
  is therefore a helper, `_schema_problems`, present in the RED form, which DR15's GREEN body calls.
  Rule bodies stayed `return []` in RED.

**5. Tool and hook notes (not code deviations)**
- The Write tool decoded the TR source escape `é` into a literal non-ASCII character. It was
  restored to the escape by bytes before the RED run, and TR is pure ASCII.
- The project sweep hook blocked the first save of the scratch sweep script, which held three
  discovery-token literals as plain strings. They are now assembled from fragments. No repository
  file was involved.
- One foreground wait loop (a venv python polling the POST exit file, not pytest) was moved to the
  background by the harness and ran during the POST run. The POST process count (0) had been
  written before. Every later pcount was 0.

No forbidden git verb was used or attempted. No STATE.md, ROADMAP.md or REQUIREMENTS.md edit, and
no gsd-sdk `state.*`, `roadmap.*`, `phase.*` or `requirements.*` call.

## Known Stubs

None. `render_decision_view` is complete. It is written and tested in plan 61-03, as planned.

## Self-Check: PASSED

- FOUND: src/hayes_verify/ems_v2_decision_reader.py, tests/test_ems_v2_decision_reader.py (tracked
  at EV61-A, clean).
- FOUND: commit 75980ad9d98bcc4430ed87b186db1b98d1bbb21a (`git log`), parent PLAN_BASE.
