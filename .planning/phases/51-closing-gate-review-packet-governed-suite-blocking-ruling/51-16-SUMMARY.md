---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 16
subsystem: tests (store-gate namespace rules, closing packet SELFKEY binding)
tags: [CR51R2-C1, R51-41, R51-48, R51-49, HTST-04, gap-closure]
requires: [51-15]
provides:
  - namespace_attribute_read_problems (class-pattern keywords, literal getattr/hasattr keys)
  - STORE_ATTRIBUTE_READ_RULE_ARMED, STORE_GETATTR_NAMES
  - ATTRIBUTE_READ_PLANTS, ATTRIBUTE_READ_RULE_ONLY, ATTRIBUTE_READ_REFUSERS
  - _reach_r2_on, _reach_r2_appended, _planted_store, attribute_read_refusers
  - 51-16-BLOCK-CHECK.py.txt; 51-REACH-CHECK.py.txt --attribute-reads
  - selfkey_round_two_problems (SELFKEY binding widened to the nine round-2 plants)
affects: [51-17, 51-18, 51-08, code review round 3]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-16-BLOCK-CHECK.py.txt
  modified:
    - tests/test_run_service_store_gates.py
    - tests/test_v61_closing_packet.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REACH-CHECK.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions: []
metrics:
  completed: 2026-11-08
  tasks: 3
  commits: 3
---

# Phase 51 Plan 16: attribute reads outside ast.Attribute held to the store's pins Summary

A literal `getattr`/`hasattr` key must be in `STORE_GETATTR_NAMES = {"st_reparse_tag"}` and a
class-pattern keyword must be one of the 69 STORE_ATTRIBUTE_NAMES (R51-41). All nine round-2
plants are refused by exactly their pre-registered gates. The reach check gains an
`--attribute-reads` mode. SELFKEY's `fixed` now also needs all nine refused by the four-gate
check (R51-48, R51-49).

This SUMMARY records what was measured. It rules on nothing. Every deviation below is reported
for the orchestrator and the developer.

## Baseline

- P0 `3874638a6c`; N0 `268`. Both match the registered figures.
- S1 printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Packet sha256 `7852f4ed...0099`, 3723 lines.
- At P0:
  - `tests/test_run_service_store_gates.py`: 3362 lines, 34 tests.
  - `tests/test_v61_closing_packet.py`: 1611 lines, 29 tests.
  - The reach check: 118 lines.
  - The store: 904 lines; line 178 holds `getattr(os.lstat(path), "st_reparse_tag", 0)`.
- The plan's blocks: R `aa636739...4b3d`, 2261 bytes; S `3b67065d...ff6b`, 944 bytes. Each is
  equal to its scratchpad source lines.

## Ruling lines

- Task 1 (`R2 C1`): `1`.
- Task 3 (`SELFKEY`, `SELFKEY 2`): `1` and `1`.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | `3def60c227` test(51-16): attribute reads by literal getattr, hasattr and class pattern refused unless pinned (R51-41, CR51R2-C1) | M tests/test_run_service_store_gates.py; M 51-RED-OBSERVATIONS.md |
| 2 | `2693b17c2d` docs(51-16): the R51-41 plants run through every store gate; the plan blocks checked against the test constants (R50-30, R51-41) | A 51-16-BLOCK-CHECK.py.txt; M 51-REACH-CHECK.py.txt; M 51-RED-OBSERVATIONS.md |
| 3 | `cc59134546` test(51-16): the SELFKEY outcome also needs the round-2 plants refused (R51-48) | M tests/test_v61_closing_packet.py; M 51-RED-OBSERVATIONS.md |

Numstat from P0 (added, removed). The removed column is 0 for every file:

| File | Added | Removed |
|------|-------|---------|
| 51-16-BLOCK-CHECK.py.txt | 161 | 0 |
| 51-REACH-CHECK.py.txt | 72 | 0 |
| 51-RED-OBSERVATIONS.md | 264 | 0 |
| tests/test_run_service_store_gates.py | 244 | 0 |
| tests/test_v61_closing_packet.py | 44 | 0 |

`git diff --quiet P0 HEAD -- src scripts tests/v61_closing_packet.py $PH/51-REVIEW-PACKET.md`
exits 0.

## Task 1: RED and GREEN

**RED.** The rule was a stub returning `[]`. Of the three new node ids, 2 failed and 1 passed, in
1.62s:

- `test_every_attribute_read_plant_is_refused` failed on
  `assert frozenset() == frozenset({'rule'})` for `getattr_literal_dunder_globals`.
- `test_the_attribute_read_rule_is_load_bearing` failed on its armed open-set equality: the five
  RULE_ONLY labels were extra.
- The store test passed on the stub, by construction.

There was no ImportError and no collection error. The scratch run printed EMPTY for exactly seven
labels: the five RULE_ONLY labels, `sweep_getattr_alias` and `sweep_attrgetter_from_import`.

**GREEN.**

- The three node ids: `3 passed in 4.08s`.
- The whole file: `121 passed in 22.70s`.
- After the commit, the five-node verify: `5 passed in 18.20s`.
- `tests/test_lint_line_length_regression.py`: `8 passed in 5.51s`.
- ruff: `All checks passed!`.
- Byte prefix: `True 0`.
- `def test_` count: 37.

### Per-plant refusals, before and after

"Before" is the stub, which is the same as having no rule. "Refusers" lists the four predicates
that refuse the plant. "Rule" is the rule's problem count on the appended text; "alone" is its
count on the os import line plus the plant.

| Plant | Refusers before | Refusers after | Rule | Alone |
|-------|-----------------|----------------|------|-------|
| getattr_literal_dunder_globals | none | rule | 2 | 2 |
| match_class_dunder_globals | none | rule | 2 | 2 |
| match_class_globals_remove | none | rule | 2 | 2 |
| sweep_hasattr_literal | none | rule | 1 | 1 |
| sweep_getattr_default | none | rule | 1 | 1 |
| sweep_getattr_alias | crash, file | crash, file | 0 | 0 |
| sweep_vars_get | crash, file, reach51 | crash, file, reach51 | 0 | 0 |
| sweep_attrgetter_from_import | file | file | 0 | 0 |
| sweep_attrgetter_attribute | file, reach51 | file, reach51 | 0 | 0 |

Every row equals `ATTRIBUTE_READ_REFUSERS` and the pre-registered table. After the fix, every
plant is refused by at least one gate.

## Task 2: block check and reach check

**Block check.**

```text
block R sha256 aa636739da2564fe05920fb6c08ecef75408b4249e57a4d8218978622c2d4b3d bytes 2261
block S sha256 3b67065d618acee0dcbfadcdfed41d97009fdc3a46296a9f57e5441d7280ff6b bytes 944
BLOCK-MATCH 3/3
SWEEP-MATCH 6/6
PROBLEMS 0
```

It exited 0. A scratch negative control altered one value in memory. The check then printed
`SWEEP-MATCH 5/6` and `PROBLEMS 1` and exited 1. Restored, it printed `PROBLEMS 0` and exited 0.

**Reach check.** Each run was unpiped, and every exit code was 0.

- **Plain:** 51 plant lines and `PROBLEMS 0`. All 51 lines occur verbatim in the 51-12 Task 2
  ledger section.
- **`--self-test`:** `case disarmed: ... expected A_OPEN ok`, `case armed: open [] ok`,
  `SELF-TEST 2/2`.
- **`--attribute-reads`:** nine lines and `PROBLEMS 0`. The `rule` counts are 2, 2, 2, 1, 1, 0,
  0, 0, 0. The non-zero gates, per plant, are:
  - `sweep_getattr_alias`: record_mutation 1, crash_new 1.
  - `sweep_vars_get`: reach2 1, reach51 1, record_mutation 3, crash_new 1.
  - `sweep_attrgetter_from_import`: closure 1.
  - `sweep_attrgetter_attribute`: reach2 1, reach51 1, closure 1.

  `crash_frame_new`, `tokens`, `env`, `clock` and `module_level_import` are 0 for all nine plants.
- **`--attribute-reads --self-test`:** `case disarmed: open ['getattr_literal_dunder_globals',
  'match_class_dunder_globals', 'match_class_globals_remove', 'sweep_getattr_default',
  'sweep_hasattr_literal'] expected RULE_ONLY ok`, `case armed: open [] ok`, `SELF-TEST-R2 2/2`.

**Packet.**

- `render_packet()` equal to the file: `True`.
- sha256 `7852f4edbcd66bd433aa98d907f94ebbf2aab7df94cd400d352e3000de077099`; 3723 lines.
- Byte-unchanged from P0.

## Task 3: the SELFKEY round-2 binding

- **RED** (stub): `1 failed in 4.18s`. It failed on the leg assertion
  (`assert [] == ['SELFKEY: th... not refused']`, 5 more items); no import error.
- **GREEN:** `1 passed in 9.39s`.
- **After the commit:**
  - The verify (2 node ids): `2 passed in 45.96s`.
  - The whole `tests/test_v61_closing_packet.py`: `30 passed in 325.10s (0:05:25)`.
  - Line-length test: `8 passed in 6.60s`.
  - Floor probe: `shard-3 recorded 1151 floor 781 margin 370` and
    `shard-6 recorded 1735 floor 1720 margin 15`.
  - Packet check: `True`; `git diff --quiet P0 HEAD -- $PH/51-REVIEW-PACKET.md tests/v61_closing_packet.py` exits 0.
- `def test_` count: 30.

## S7 and porcelain

S7 held after every task:

- `sha256sum CLAUDE.md`: `0555b210...d3ee2`.
- The HEAD blob: `615e609a...a9cb1`.
- `SC4=0`.
- `CLAUDE.md` and `tests/demo3_run_request_draft.py` both still show ` M`.

Porcelain was 268 after each commit. At return it is 269 (N0+1), the extra entry being this
SUMMARY, which is untracked.

## Deviations (reported; none ruled on)

1. **Helpers and constants the plan does not name.** In `tests/test_run_service_store_gates.py`:
   - `_r2_appended_text(plant)` builds the appended store text, shared by `_reach_r2_appended`,
     `_planted_store` and the leg test.
   - `_R2_GLOBALS`, `_R2_SYSTEM`, `_R2_REMOVE` and `_R2_IMPORT` are the fragment-built tokens the
     plants use.
2. **A module-level import inside the appended block.** Task 3 appends `from pathlib import
   Path` at module level in `tests/test_v61_closing_packet.py`, just after its block comment,
   not inside the function. The plan said "imported inside the function". The signatures
   annotate `Path` (`directory: Path`, `tmp_path: Path`), and a function-local import left ruff
   F821 on both annotations. A `noqa: E402` was tried and drawn as RUF100, because E402 is not
   enabled, so it was removed. Nothing above line 1611 was edited.
3. **A non-ASCII character fixed before the commit.** My first draft had a section sign in a
   comment. I replaced it before the commit, so the committed file is ASCII only.
4. **Lint findings on the reach check.** ruff reports two RUF100 (unused `noqa: E402`) on the
   reach check's two import lines. The P0 copy reports the same two, so they are pre-existing
   and were left untouched (lines inserted only). The new block check has no `noqa` and is
   ruff-clean.
5. **Assertion order.** In `test_every_attribute_read_plant_is_refused`, the set-equality
   assertion comes before the non-empty assertion. RED therefore fails on the set assertion, as
   the plan's acceptance names it.
6. **Mode notice.** Partway through, after the Task 3 commit and before the post-commit runs,
   the session received a system notice that auto mode is active. The developer's own message
   for this plan said "switched to manual mode". No command was denied or interrupted at any
   point. Only the post-commit runs were made after the notice; they write no new plant text.
   Recorded here for the developer; no agent judgement is made on it.
7. **Fold helper in scratch.** Before any edit, the block values were folded by a scratch script
   (`p51-16-blocks.py`). The committed binding is the block check, and no threat row cites the
   scratch file.

## Residuals (for review round 3, as the plan asks)

- Positional class patterns (`case K(x)`, read through `__match_args__`) are not covered by this
  rule.
- A getattr reached under another name (`_read = getattr`) is held only by
  `record_mutation_problems` and the crash matrix's `_dynamic_name_access` (`alias`), not by
  this rule.

## Threat rows citing a scratchpad path (S14)

None as a mitigation. Of the plan's 17 threat rows, one mentions a scratchpad, T-51-149, and
only in its Component cell ("cross-gate evidence held only in a scratchpad probe"). Its
mitigation is the committed `--attribute-reads` mode. Scratch files carry the prefixes
`p51-16-` / `r51-16-`, sit under the session scratchpad, and are evidence only.

## Runtime observation (reported, not judged)

The post-commit whole packet-file run took 325.10 s. R51-40 recorded 176.37 s for 29 tests, so
this run took 148.73 s longer. The new test took 9.39 s alone. In this two-node verify, it and
the existing SELFKEY test took 45.96 s together. The rest of the difference was not measured
here. 51-08 re-measures T (R51-40).

## Known stubs

None. Both stubs (the rule and `selfkey_round_two_problems`) were replaced before their commits.

## Self-Check: PASSED

- FOUND: 3def60c227, 2693b17c2d, cc59134546.
- FOUND: `51-16-BLOCK-CHECK.py.txt`, `tests/test_run_service_store_gates.py`,
  `tests/test_v61_closing_packet.py`.
