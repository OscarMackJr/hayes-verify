---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 12
subsystem: store namespace gates (tests)
tags: [CR51-C1, CR51-W1, CR51-I2, R51-22, R51-24, R51-25, R51-27, HTST-04, gap-closure]
requires: ["51-07"]
provides:
  - namespace_subscript_call_problems (R5)
  - STORE_ATTRIBUTE_NAMES and namespace_attribute_problems (attribute-name allowlist)
  - namespace_dynamic_key_problems (R3d)
  - _reach_on, _reach_appended, NAMESPACE_REACH_PLANTS, NAMESPACE_REACH_RUN_PLANTS, NAMESPACE_REACH_EXTRA_PLANTS
  - 51-REACH-CHECK.py.txt (committed cross-gate check, R50-30)
affects: ["51-13", "51-14", "51-15", "51-08"]
tech-stack:
  added: []
  patterns: [armed node rule with in-memory load-bearing leg, P0 byte-prefix append]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REACH-CHECK.py.txt
  modified:
    - tests/test_run_service_store_gates.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions: []
metrics:
  duration: "about 2h05m (11:10 to 13:16 local, 2026-11-08)"
  completed: 2026-11-08
  tasks: 2
  files: 3
---

# Phase 51 Plan 12: R5 and the attribute-name allowlist close CR51-C1 Summary

The seventh namespace family (CR51-C1) is closed as R51-27 selected. Two armed node rules sit
beside the 51-01 allowlist. R5 requires every call through a subscript, and every subscript of a
call result, to be a pinned STORE_NAMESPACE_SHAPES site. The attribute-name allowlist pins the
store's 69 `ast.Attribute` names. Both refuse all 47 R51-27 plants and the four extras, alone and
appended to the store. The plan also adds a plant for each of the two W1 sub-rules and an R3d
dynamic-key rule for I2. All of it is appended after line 2850, and nothing existing changed.

## Record

- P0 `55fcc9277c`, N0 `268` (the registered figure).
- C1-reach check (T-51-98, the header-scoped `awk ... | grep -cxF` of R51-27's selection line):
  printed `1`.
- S1: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Commits:
  - `2e14f34eec` `test(51-12): subscript-call and attribute-name allowlists close the seventh
    namespace family; sub-rule plants; dynamic key rule (R51-22, R51-27, R51-24, R51-25, CR51-C1,
    CR51-W1, CR51-I2)`. Files: the test file (M) and the ledger (M).
  - `964c729494` `docs(51-12): the CR51-C1 plants run through every store gate, committed as a
    check (R50-30, R51-22, R51-27)`. Files: the check (A) and the ledger (M).
- `BLOCK-MATCH 3/3`. The block sha256 is `dda86bde38c71a42d686dffe7f42caba5d3126df67623c3ee668c9daf5768722`
  (536 bytes), equal to the registered digest. Also `RV1-MATCH 11 / 11` with the order equal, and
  `LISTED-MATCH 9 / 9` for the extras, W1 and I2 values against the plan's listings. All of these
  are static `ast.parse` / `literal_eval` checks; no plant was compiled or run.

## Registered figures, re-measured (rule 14): all reproduced

- Store at P0: 904 lines and 69 attribute names. Subscript value kinds are
  `{'Name': 96, 'Call': 4, 'Subscript': 3}`. There are 8 calls through a subscript, at
  `[210, 217, 219, 249, 251, 272, 327, 334]`, and 4 subscripts of a call result, at
  `[249, 251, 272, 334]`.
- `len(STORE_ATTRIBUTE_NAMES)` is 69, the allowlist inventory has 10 rows, and the store gives `[]`
  under A, R5, the attribute rule and R3d.
- R5 refuses `reach_f_builtins_call`, `reach_f_builtins`, `reach_fn_dunder_builtins` and the four
  CALL_ONLY plants. It does not refuse the four attribute-subscript plants or
  `reach_gen_frame_f_globals`. This matches the planner's 08b49bcfa3 figure.
- A (the 51-01 allowlist) leaves the 11 A-open plants open when appended, and all four extras.
- `C1_review_subscript` is refused by both rules (R5 2, attribute 3).
- No plant is open, alone or appended. The full per-plant table is in the ledger.
- The W1 plants give exactly their pinned lists. Each I2 plant gives one R3d problem. The store
  gives `[]` under R3d.

## Leg sets as measured (the 47, appended)

- R5 disarmed admits `rv1_from_builtins_alias`, `rv1_builtins_subscript`,
  `rv1_getattr_builtins` and `rv1_eval_globals`, which is NAMESPACE_REACH_CALL_ONLY (4).
- The attribute rule disarmed admits `rv1_dunder_globals_attr`, `rv1_frame_f_globals`,
  `rv1_inspect_frame`, `rv1_lambda_globals_attr`, `B1_get_chain` and `B1_name_steps`, which is
  NAMESPACE_REACH_ATTRIBUTE_ONLY (6). The extra `reach_gen_frame_f_globals` also opens. Extras are
  not part of the leg.
- Both disarmed admit the 11 NAMESPACE_REACH_A_OPEN plants.
- After the restore, nothing is open.

## RED and GREEN

- RED, with the three functions as stubs: `3 failed, 2 passed in 3.13s`.
  - Failing on their own assertions: `test_every_namespace_reach_plant_is_refused`,
    `test_the_subscript_call_rules_are_load_bearing` and `test_the_dynamic_key_rule_is_load_bearing`.
  - The store test and the W1 test passed by construction.
  - No ImportError or collection error.
- Per-plant RED: `EMPTY total 18`. These are the 11 A-open plants, the four extras and the three
  I2 plants.
- W1 deletion lines: each plant with its offending line removed gives `[]`, which is not its
  pinned list (`differs True` twice).
- GREEN:
  - The five node ids: `5 passed in 15.40s`.
  - The whole file: `118 passed in 18.73s`, then `118 passed in 16.95s` after the lint fix.
  - The line-length regression test with the partition floor test: `9 passed in 6.84s`.
- `grep -c '^def test_'` prints 34. The byte-prefix command prints `True 0`.
  `git diff --numstat 55fcc9277c HEAD -- tests/test_run_service_store_gates.py | cut -f2` prints
  `0`. `git diff --quiet P0 HEAD -- src scripts` prints `EXIT=0`.
- Floor probe: shard-6 `recorded 1735 floor 1711 margin 24`, and `['shard-6']`.

## Cross-gate check (Task 2)

- The plain run prints 51 plant lines with every `reach` non-zero, then `PROBLEMS 0`, exit 0. The
  `crash_new` counts are recorded in the ledger and not pinned.
- `--self-test` prints `case disarmed: ... expected A_OPEN ok`, `case armed: open [] ok` and
  `SELF-TEST 2/2`, exit 0.
- The packet check prints `True`. `git diff --quiet 55fcc9277c HEAD -- $PH/51-REVIEW-PACKET.md`
  prints `EXIT=0`. The check file has 0 CR bytes.

## S7 (end of each task)

Both times, `sha256sum CLAUDE.md` printed `0555b210...a7d3ee2` and both developer paths showed
` M`. The HEAD blob printed `615e609a...0e433da9cb1`, and the check printed `SC4=0`.

## Deviations from Plan

Listed for the orchestrator. None was ruled on by the executor.

1. **`unlink` is spelled with fragments in STORE_ATTRIBUTE_NAMES.** The pin is written with
   `"un" + "link"`, following the file's existing convention (lines 106, 111 and 127). The plan's
   fragment list names only `import`, `system`, `eval` and `open`. The set's value is unchanged:
   69 names, equal to the store's set.
2. **The ledger records the C1-reach check output, not the ruling's text.** Task 1 asks the ledger
   to hold "the C1-reach ruling line". The dispatch hard rule and template rule 10 say the ledger
   cites rulings by id only and holds no developer ruling. So the ledger records that the
   T-51-98 check of R51-27's selection line printed `1`, and leaves out the option text.
3. **The verify run took 15.40 s, longer than the plan's estimate.** The plan says the five node
   ids run "under 10 s" in the RED step, and RED did take 3.13 s. The GREEN run of the same five
   took 15.40 s, mostly in the leg test's repeated `_reach_appended` parses. No figure is pinned
   on this.
4. **Three names were added that the plan does not list.**
   `NAMESPACE_REACH_RUN_PLANTS` (the 47 run plants: the 14, then the 33 as `fam_<label>`) and the
   private `_NAMESPACE_REACH_GEN` and `_dynamic_key_on` were added. All names are new. The check
   script iterates `NAMESPACE_REACH_PLANTS` and then `NAMESPACE_ALLOWLIST_PLANTS`, as the plan
   says, so it prints the 33 family labels without the `fam_` prefix.
5. **R3d keeps an unused `parents` argument.** `namespace_dynamic_key_problems` takes it to match
   the plan's signature and discards it with `del parents`. R3d reads the def, its parameters and
   its direct statements only.
6. **Two rows were parenthesized for ruff.** `ruff check` first reported 2 x ISC004 in the
   `reach_f_builtins` and `reach_fn_dunder_builtins` rows. Both are now parenthesized, the values
   are unchanged (re-verified), and ruff prints `All checks passed!`. `ruff format --check` also
   fails, but on P0 lines (for example 1923 and 2031), so formatting is not the contract here. It
   was not applied.
7. **A transient STATE.md check reading.** One pre-commit `git diff --quiet HEAD --
   .planning/STATE.md` printed `EXIT=1`. An immediate re-check printed `EXIT=0`, and the file's
   sha256 equals the HEAD blob (`2da1dc2a...`). Its mtime (11:02:43) is earlier than P0's commit.
   The executor did not write it.
8. **Python's stdout is CRLF on Windows.** The run outputs redirected from Python carried CRLF.
   The Task 2 ledger section was normalized to LF in the scratchpad before appending, and the
   ledger has 0 CR.

No stop trigger occurred. There was no denial or interruption of any command.

## Residual risk (for the gate)

A step-by-step `getattr` with a non-literal name, and `eval`, may produce neither an
`ast.Attribute` node nor a subscript-call. In that case neither R5 nor the attribute-name
allowlist refuses it. R51-27 knowingly declined the callee list, so this is left to the existing
getattr and dynamic-name gates.

## Known Stubs

None. The RED stubs were replaced before the commit.

## Threat Flags

None. The check writes only under `tempfile.mkdtemp()` and removes it.

## Self-Check: PASSED

- FOUND: `tests/test_run_service_store_gates.py`, `$PH/51-REACH-CHECK.py.txt` and
  `$PH/51-RED-OBSERVATIONS.md`.
- FOUND commits: `2e14f34eec` and `964c729494`.
- Porcelain at return is N0+1 (269): this SUMMARY, uncommitted.
