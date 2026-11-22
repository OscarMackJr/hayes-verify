---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 10
subsystem: ems_v2 decision reader
tags: [gap-closure, refusal-rules, tdd, EREAD-01, EVIEW-01]
requires: [61-09]
provides: [DR15 refuses any schema self-check exception, DR13 pins the carriable vocabulary entries, DR00 checks the ReaderInputs field types]
affects: [61-11]
key-files:
  modified:
    - src/hayes_verify/ems_v2_decision_reader.py
    - tests/test_ems_v2_decision_reader.py
decisions:
  - "The vocabulary pin sits in DR13 and judges only the entries `_header_key_ok` accepts; an entry DR20 refuses as a header key stays DR20's, so the 61-08 halves stay single-tag and no existing assertion changed"
metrics:
  completed: 2026-11-22
  duration: ~23 min (10:48 to 11:12)
  tasks: 3
  commits: 2
---

# Phase 61 Plan 10: schema self-check, vocabulary pin and ReaderInputs types (WR61R2-01..03) Summary

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

Closes: WR61R2-01, WR61R2-02, WR61R2-03 (R61E-02)

Three ways past the reader are now closed. Each is refused, never escaped or normalised.

- **WR61R2-01 (DR15).** Any exception raised by the schema's own check is now a DR15 problem
  `DR15: the schema could not be checked (<type>)`, not only SchemaError. The reviewer's `a{4294967296}`
  (OverflowError) and 600-nested-group (RecursionError) patterns, and the B2 `patternProperties` key, are refused with
  DR15 alone.
- **WR61R2-02 (DR13).** Every `applicability_vocabulary` entry that a view header key can carry must be one of the
  three 2.0.3 results of DR13's check table. An entry DR20 refuses as a header key stays DR20's, through the shared
  predicate `_header_key_ok`.
- **WR61R2-03 (DR00).** `parse_inputs` calls `_input_type_problems` first. It refuses any `ReaderInputs` whose four
  byte fields are not exactly `bytes` or whose two paths are not exactly `str`, before anything is read.

The table stays DR01..DR22 (22 legs). `render_decision_view` is unchanged, no import was added, and the view's bytes
are unchanged.

## EV61-I

`91fb0e36caf04563c162943c72cfd1a5795d646b` test(61-10): WR61R2-01 any schema self-check exception refused (DR15),
WR61R2-02 vocabulary entries pinned to the 2.0.3 results (DR13), WR61R2-03 ReaderInputs types checked before any read
(DR00) (EREAD-01, EVIEW-01). Parent = PLAN_BASE `463232115586657803d0e109032a58e2578a8ba0`.

```
M	src/hayes_verify/ems_v2_decision_reader.py
M	tests/test_ems_v2_decision_reader.py
```

`git diff --stat`: MOD 51 lines changed (46 insertions, 5 deletions, all docstring or condition lines replaced as
planned). TR has 71 insertions and 0 deletions.

The committed MOD equals `61-gq-mod.py` byte for byte (sha256 `3dd6017b...665b`), and the committed TR equals
`61-gq-tr.py` (sha256 `04a6bbcd...ad33`). Both were copied into place with venv Python bytes I/O. `cmp` exited 0, and
the Task 2 verify re-checked them at EV61-I.

## What changed

- **MOD `_schema_problems`:** after `except SchemaError`, a second clause `except Exception as error:` returns
  `DR15: the schema could not be checked (<type name>)` plus the shape problems. One docstring sentence was added.
- **MOD `_input_type_problems` (new, before `parse_inputs`):** one problem `DR00: <field> is not <bytes|str>` for each
  field whose `type(...)` is not exactly its kind. `parse_inputs` returns `(None, type_problems)` first. Fields are
  read by name.
- **MOD `_header_key_ok` (new, after `_cell_text_ok`):** returns `_cell_text_ok(value)` and no `": "`. DR20's
  header-key condition now calls it, with the same behaviour.
- **MOD `_dr13_resolution_result`:** `expected = set(EXPECTED_RESOLUTION.values())`, then one problem
  `DR13: applicability_vocabulary entry <entry!a> is not a 2.0.3 result` for each entry with
  `_header_key_ok(entry) and entry not in expected`. `EXPECTED_RESOLUTION` is still read only in DR13.
- **TR:**
  - The DR13 leg gains a loop over `NOT_APPLICABLE + ":80"`, `NOT_APPLICABLE + " "` and `"EXEMPT"`.
  - The DR15 leg gains two `facts_pattern` halves.
  - The DR20 leg gains two `forge_path` str-path halves.
  - Two new DR00 tests: `test_reader_inputs_of_the_wrong_type_are_refused` (seven cases) and
    `test_the_input_type_check_is_load_bearing` (an in-memory disarm through `monkeypatch.context()`).

## Task 1 (RED) evidence

Pre-checks all passed:
- PLAN_BASE = HEAD = `4632321155...`, which descends from P0 `77478b7f71...`, which descends from `0c59acbddc`.
- The 61-09 gate line is present.
- R61E-02 selects `Gap-close all Warnings (Recommended)` with notes `none`.
- The last commit touching MOD was `test(61-08): `.
- The base and prototype sha256 values match.

I wrote the mutant script `$SCRATCH/61-10-mutants.py` myself. It puts `src` first on `sys.path` and replaces
`urlopen` with a recorder that raises OSError. `socket.socket.connect` and `create_connection` raise. It asserts that
the imported module is this repository's MOD. Its output against the committed module, `61-10-mutants-before.txt`,
equals the 25 pre-registered BEFORE lines (sorted `cmp` clean):

```
real: tags=[] n=0
WR61R2-01 facts pattern a{4294967296}: RAISES OverflowError
WR61R2-01 facts pattern 600 nested groups: RAISES RecursionError
WR61R2-01 B2 patternProperties key 600 nested groups: RAISES RecursionError
WR61R2-01 control facts pattern (?P<x: tags=['DR15'] n=1
WR61R2-02 vocab + 'NOT_APPLICABLE:80': tags=[] n=0
WR61R2-02 vocab + 'NOT_APPLICABLE ': tags=[] n=0
WR61R2-02 vocab + 'EXEMPT': tags=[] n=0
WR61R2-02 vocab + 'NOT_APPLICABLE: 80' (key ban, DR20's): tags=['DR20'] n=1
WR61R2-02 vocab without NOT_APPLICABLE (P9d): tags=['DR13'] n=1
61-08 vocab '|' stays one tag: tags=['DR20'] n=1
61-08 vocab non-ascii stays one tag: tags=['DR20'] n=1
61-08 vocab dup stays one tag: tags=['DR01'] n=1
WR61R2-03 D1 authority_path PurePosixPath LF: tags=[] n=0
WR61R2-03 orch record_path PurePosixPath LF: tags=[] n=0
WR61R2-03 record_path Path LF (test form): tags=[] n=0
WR61R2-03 D2 record_path None: tags=[] n=0
WR61R2-03 D3 authority_bytes str: RAISES AttributeError
WR61R2-03 D4 schema_bytes memoryview: RAISES AttributeError
WR61R2-03 record_bytes bytearray: tags=[] n=0
WR61R2-03 sidecar_bytes str: tags=['DR17'] n=1
WR61R2-03 two fields wrong: RAISES AttributeError
WR61R2-03 D1s str authority_path LF: tags=['DR20'] n=1
WR61R2-03 str record_path LF: tags=['DR20'] n=1
urlopen calls: []
```

RED run (`61-10-red.txt`; MOD unchanged, nothing staged, pcount 0, foreground): `PYTEST_EXIT=1`,
`4 failed, 37 passed in 4.05s`.

```
E           Failed: DID NOT RAISE <class 'hayes_verify.ems_v2_decision_reader.DecisionReaderRefusal'>
E       Failed: DID NOT RAISE <class 'hayes_verify.ems_v2_decision_reader.DecisionReaderRefusal'>
E       AssertionError: DR13
src\hayes_verify\ems_v2_decision_reader.py:365: in _schema_problems
E                           OverflowError: the repetition number is too large
FAILED tests/test_ems_v2_decision_reader.py::test_reader_inputs_of_the_wrong_type_are_refused
FAILED tests/test_ems_v2_decision_reader.py::test_the_input_type_check_is_load_bearing
FAILED tests/test_ems_v2_decision_reader.py::test_the_resolution_result_rule_is_load_bearing
FAILED tests/test_ems_v2_decision_reader.py::test_the_record_schema_rule_is_load_bearing
```

The DR15 RED is the reported WR61R2-01 exception itself, raised from `_schema_problems` line 365, as pre-registered.
The run had no ERROR, ImportError, AttributeError, RecursionError or collection error. `test_the_cell_text_rule_is_load_bearing`
passed at RED as expected: its two new str-path halves already trip DR20 on the committed module. They are the guards
for kills K5 and K6. The Task 1 verify printed `All checks passed!` (ruff on TR), `LEGS 22` and `TASK1_OK`.

## Task 2 (GREEN) evidence

GREEN six-file run (`61-10-green.txt`; pcount 0, background, nothing staged): `PYTEST_EXIT=0`,
`212 passed in 93.62s (0:01:33)`. TR 41, TP 12 and TV 8 nodes PASSED, with 0 FAILED, ERROR or SKIPPED. Every node
the verify names PASSED.

AFTER mutant measure (`61-10-mutants.txt`) beside the pre-registered lines. The two are equal and the sorted `cmp` is
clean:

| label | measured | pre-registered |
|---|---|---|
| real | tags=[] n=0 | tags=[] n=0 |
| WR61R2-01 facts pattern a{4294967296} | ['DR15'] n=1 | ['DR15'] n=1 |
| WR61R2-01 facts pattern 600 nested groups | ['DR15'] n=1 | ['DR15'] n=1 |
| WR61R2-01 B2 patternProperties key 600 nested groups | ['DR15'] n=1 | ['DR15'] n=1 |
| WR61R2-01 control facts pattern (?P<x | ['DR15'] n=1 | ['DR15'] n=1 |
| WR61R2-02 vocab + 'NOT_APPLICABLE:80' | ['DR13'] n=1 | ['DR13'] n=1 |
| WR61R2-02 vocab + 'NOT_APPLICABLE ' | ['DR13'] n=1 | ['DR13'] n=1 |
| WR61R2-02 vocab + 'EXEMPT' | ['DR13'] n=1 | ['DR13'] n=1 |
| WR61R2-02 vocab + 'NOT_APPLICABLE: 80' (key ban, DR20's) | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61R2-02 vocab without NOT_APPLICABLE (P9d) | ['DR13'] n=1 | ['DR13'] n=1 |
| 61-08 vocab '\|' stays one tag | ['DR20'] n=1 | ['DR20'] n=1 |
| 61-08 vocab non-ascii stays one tag | ['DR20'] n=1 | ['DR20'] n=1 |
| 61-08 vocab dup stays one tag | ['DR01'] n=1 | ['DR01'] n=1 |
| WR61R2-03 D1 authority_path PurePosixPath LF | ['DR00'] n=1 | ['DR00'] n=1 |
| WR61R2-03 orch record_path PurePosixPath LF | ['DR00'] n=1 | ['DR00'] n=1 |
| WR61R2-03 record_path Path LF (test form) | ['DR00'] n=1 | ['DR00'] n=1 |
| WR61R2-03 D2 record_path None | ['DR00'] n=1 | ['DR00'] n=1 |
| WR61R2-03 D3 authority_bytes str | ['DR00'] n=1 | ['DR00'] n=1 |
| WR61R2-03 D4 schema_bytes memoryview | ['DR00'] n=1 | ['DR00'] n=1 |
| WR61R2-03 record_bytes bytearray | ['DR00'] n=1 | ['DR00'] n=1 |
| WR61R2-03 sidecar_bytes str | ['DR00'] n=1 | ['DR00'] n=1 |
| WR61R2-03 two fields wrong | ['DR00'] n=2 | ['DR00'] n=2 |
| WR61R2-03 D1s str authority_path LF | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61R2-03 str record_path LF | ['DR20'] n=1 | ['DR20'] n=1 |
| urlopen calls | [] | [] |

I also wrote the kill script `$SCRATCH/61-10-kills.py` myself.
- Each mutant is one asserted-unique `str.replace` of MOD's working-tree text, compiled in memory under
  `hayes_verify.ems_v2_decision_reader`, with `__file__` set to the real path. Nothing is written to disk.
- The script sets `reader` in TR, TV and TP and clears `real_inputs` before each call.
- It calls every `test_*` function with a fresh `pytest.MonkeyPatch()`, undone after each call, and `tmp_path` under
  `$SCRATCH/61-10-kills-tmp/`.
- It ran after the GREEN run had finished, with pcount 0.

Output (`61-10-kills.txt`), equal in order to the pre-registered lines (`cmp` clean):

```
control (no edit): SURVIVED by []
K1 DR15 except-Exception clause deleted: KILLED by ['test_the_record_schema_rule_is_load_bearing']
K2 DR13 vocabulary-entry check deleted: KILLED by ['test_the_resolution_result_rule_is_load_bearing']
K3 DR00 input type check deleted: KILLED by ['test_reader_inputs_of_the_wrong_type_are_refused', 'test_the_input_type_check_is_load_bearing']
K4 DR13 judges every entry (partition dropped): KILLED by ['test_the_cell_text_rule_is_load_bearing']
K5 DR20 authority path value deleted: KILLED by ['test_the_cell_text_rule_is_load_bearing']
K6 DR20 record path value deleted: KILLED by ['test_the_cell_text_rule_is_load_bearing']
tests per mutant: 61
```

The Task 2 verify printed:
- `ADDITIVE_OK 97 99 2` (TR; R and E `-`)
- `RESULT_LITERALS_ONLY_IN_DR13_PIN`
- `MOD_OK` (REFUSAL_RULES is DR01..DR22, `reader_problems(real) == []`, the render equals VIEW, and a `None` record
  path gives `['DR00: record_path is not str']`)
- `TASK2_OK`

No TR line was removed. MOD holds none of the forbidden spellings and adds no import. The VIEW sha256 is unchanged at
`f0b1ec9c09f54521495304d10434fc925dd659eed8f5f83bf306b24cf73f118d`. RiskMVP still reads 21 / 0 / 59
(`test_the_pre_registered_figures_hold` PASSED).

Dispatch check `--end 91fb0e36ca` (`61-10-check.txt`): `PLANS 32` / `PROBLEMS 0`.

## The forced-change question of R61E-02, measured

No existing assertion changed. TR only gained lines (`ADDITIVE_OK 97 99 2`, 0 removed lines). TP and TV were not
touched. In the GREEN run, `test_the_cell_text_rule_is_load_bearing` (the 61-08 `|` and non-ASCII vocabulary halves)
and `test_the_semantics_keys_rule_is_load_bearing` (the 61-08 duplicate half) PASSED unchanged.

The placement is what made this possible. DR13 compares only the entries `_header_key_ok` accepts with the set of the
check table's results, and leaves the rest to DR20. Kill K4 shows the partition is load-bearing: when DR13 judges
every entry, the DR20 leg turns red. That is exactly the forced change the question named, now avoided.

## Task 3 post-commit runs (STOP_NEW_RED_FINDING against 59-EREG-BASELINE-RUN.txt)

| run | pcount | exit | final line | red nodes | new red |
|---|---|---|---|---|---|
| post (POST_ROW_FILES) | 0 | PYTEST_EXIT=0 | 385 passed in 872.23s (0:14:32) | 0 | 0 |
| swa (SRC_SWEEP_A) | 0 | PYTEST_EXIT=0 | 13 passed, 683 deselected in 6.60s | 0 | 0 |
| swb (SRC_SWEEP_B) | 0 | PYTEST_EXIT=0 | 112 passed in 141.70s (0:02:21) | 0 | 0 |

`test_every_swept_src_file_matches_its_head_blob` and `test_no_tracked_src_module_reaches_the_builtins_unlisted`
PASSED with the changed MOD committed.

## Deviations from Plan

1. **[Rule 3 - Blocking, tooling] Verify one-liners run from script files.** As the dispatch allows, I extracted the
   three `<automated>` blocks from the plan with a venv Python script, unchanged, and wrote them with the variable prefix
   to `$SCRATCH/61-10-task{1,2,3}-verify.sh`. I ran them with `bash`. No clause was changed. Each block is contained
   verbatim in the orchestrator's pre-staged `61-10-bn{0,1,2}.sh`.
2. **Waiting on background runs.** I waited for the background runs with polling loops that only read the exit file,
   using `ping -n 6 127.0.0.1` as the delay. Every waiter had exited before the next pcount was taken, and every pcount
   was 0.
3. **Task 1 has no commit of its own.** This is by design: the plan and the dispatch say "commit the module once, with
   its test file". So TR stayed unstaged in the working tree through the RED run, and MOD + TR were committed together
   as EV61-I.

Nothing was denied, no forbidden command was run or attempted, and nothing triggered a STOP. I did not use
`git checkout --`, reset, stash, restore or clean. No tracking file was touched, and no gsd-sdk `state.*`, `roadmap.*`,
`phase.*` or `requirements.*` helper was called.

## Agent recommendations (not rulings)

R61E-02 struck none of these, and none is ratified.

1. **Where the vocabulary pin sits.** It is in DR13 with the `_header_key_ok` partition: an entry DR20 refuses as a
   header key is left to DR20. It does not use the review's `sorted(vocabulary) != expected`. That keeps the 61-08
   halves single-tag. The vocabulary is exactly the three results only jointly with DR01 (entries distinct) and DR13's
   row-in-vocabulary check.
2. **One shared header-key predicate.** DR20's header-key condition now calls the shared `_header_key_ok`, with the
   same behaviour as before.
3. **The DR20 key ban is not widened.** It stays `": "` and was not widened to `":"` (the review's optional step).
   Widening it would make the new `NOT_APPLICABLE:80` half carry DR20 too.
4. **Exact type tests.** The DR00 type check covers all six fields with exact `type(...) is` tests. So a bytes or str
   subclass, a bytearray and a memoryview are refused, which the review's three cases did not name.
5. **Cases beyond the review's D1-D4.** The record-path DR20 half, and the bytearray and sidecar-str DR00 cases.
6. **Two IN61R2-01 survivors now guarded.** Kills K5 and K6 now guard two of IN61R2-01's survivors. IN61R2-01 stays
   information.

## Snapshots

Before Task 1: porcelain 268 (`-uall` 292), diff sha256 `d84eeab9...8e62` (`61-10-porc-before.txt`,
`61-10-diff-before.txt`). After the SUMMARY commit, the Task 3 verify compares the after pair with these.
