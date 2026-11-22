---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 12
subsystem: ems_v2 decision reader
tags: [gap-closure, refusal-rules, tdd, EREAD-01, EVIEW-01]
requires: [61-11]
provides: [DR00 refuses any argument that is not exactly a 6-slot ReaderInputs, one-read snapshot shared by the rules and the read, header read from the checked snapshot]
affects: [61-13]
key-files:
  modified:
    - src/hayes_verify/ems_v2_decision_reader.py
    - tests/test_ems_v2_decision_reader.py
decisions:
  - "parse_inputs reads each field once into a new exact ReaderInputs snapshot, and _checked hands that one checked parse to read_decisions, so the rules, the decisions and the header all come from the same bytes even with the container check disarmed"
metrics:
  completed: 2026-11-22
  duration: ~21 min (13:14 to 13:35)
  tasks: 3
  commits: 2
---

# Phase 61 Plan 12: one checked snapshot and the exact-ReaderInputs container check (CR61R3-01, WR61R3-01) Summary

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

Closes: CR61R3-01, WR61R3-01 (R61E-03)

Two ways past the reader are now closed. Each is refused at DR00, never escaped or normalised.

- **WR61R3-01 (DR00).** `_input_container_problems` runs first in `parse_inputs`. An argument that is not exactly a
  `ReaderInputs` (None, a plain tuple, a duck type, any subclass) gets the one problem
  `DR00: inputs is not a ReaderInputs ('<type name>')`. An exact `ReaderInputs` with 0, 5 or 7 slots gets
  `DR00: inputs holds <n> fields, not 6`. Both come before any field is read, so neither entry point raises
  AttributeError or IndexError.
- **CR61R3-01 (DR00).** `parse_inputs` reads each of the six fields once into `snapshot`, a new exact `ReaderInputs`.
  `_checked` runs one parse and every rule over it. `reader_problems` returns its problems, and `read_decisions`
  resolves from its parse. `read_decisions` never reads its argument again: `authority_path`, `authority_blob` and
  `record_path` come from `parsed.inputs`.

The table stays DR01..DR22 (22 legs). No import was added. `render_decision_view` is unchanged and reads only its
`DecisionRead` argument. The view's bytes are unchanged.

## EV61-J

`134967be609c7ca84cd517ea8e863c3928bc3b26` test(61-12): CR61R3-01 the rules and the read share one checked snapshot
(DR00), WR61R3-01 inputs that are not exactly ReaderInputs refused (DR00) (EREAD-01, EVIEW-01). Parent = PLAN_BASE
`898df696f9cd58090f308ed3b54aabf60acdb0cd`. Committed with `gsd-sdk query commit` and a printf-built message: the
subject is exact, the message holds no literal backslash-n, and the Co-Authored-By trailer is present.

```
M	src/hayes_verify/ems_v2_decision_reader.py
M	tests/test_ems_v2_decision_reader.py
```

`git diff --stat 898df696f9 134967be60`: MOD 74 lines changed. TR has 117 insertions and 0 deletions. In total that is
172 insertions and 19 deletions, and every deletion is in MOD.

The committed MOD equals `61-gr-mod.py` byte for byte (sha256 `26e62217...cb42`). The committed TR equals `61-gr-tr.py`
(sha256 `357537b3...118b`). Both were copied into place with venv Python bytes I/O (temp file, then `os.replace`), and
`cmp` exited 0. The Task 2 verify re-checked the prototypes and the committed blobs at EV61-J.

## Task 1 (RED) evidence

Pre-checks all passed:
- PLAN_BASE = HEAD = `898df696f9...`, which descends from P0 `f058627647...`, which descends from `7c2d6f06bf`.
- The 61-11 gate line `Gate: STOP_R3_GAP_CLOSURE -- ...` is present at PLAN_BASE.
- R61E-03 selects `Gap-close Criticals and Warnings (Recommended)` with notes `none`.
- The last commit touching MOD was `test(61-10): `.
- The base and prototype sha256 values match.

I wrote the mutant script `$SCRATCH/61-12-mutants.py` myself. It puts `src` first on `sys.path` and replaces `urlopen`
with a recorder that raises OSError. `socket.socket.connect` and `socket.create_connection` raise. It asserts that the
imported module is this repository's MOD. Each label builds a fresh object for each of the two calls. Its output
against the committed module, `61-12-mutants-before.txt`, equals the 15 pre-registered BEFORE lines (sorted `cmp`
clean):

```
real: rp tags=[] n=0; rd ACCEPTED 21/0/59 view=VIEW
forged copy passed directly: rp tags=['DR13'] n=1; rd REFUSED ['DR13']
Nth subclass, authority_bytes honest for 4 reads: rp tags=[] n=0; rd ACCEPTED 3/18/59 view=OTHER
C4 subclass, record_path honest for 2 reads: rp tags=[] n=0; rd ACCEPTED 21/0/59 view=OTHER
Lying subclass, every field honest for 1 read: rp tags=['DR13', 'DR20'] n=3; rd REFUSED ['DR13', 'DR20']
plain subclass: rp tags=[] n=0; rd ACCEPTED 21/0/59 view=VIEW
duck type (SimpleNamespace): rp tags=[] n=0; rd ACCEPTED 21/0/59 view=VIEW
plain 6-tuple: rp RAISES AttributeError; rd RAISES AttributeError
None: rp RAISES AttributeError; rd RAISES AttributeError
ReaderInputs with 0 slots: rp RAISES IndexError; rd RAISES IndexError
ReaderInputs with 5 slots: rp RAISES IndexError; rd RAISES IndexError
ReaderInputs with 7 slots: rp tags=[] n=0; rd ACCEPTED 21/0/59 view=VIEW
WR61R2-03 record_path None: rp tags=['DR00'] n=1; rd REFUSED ['DR00']
WR61R2-03 authority_bytes str: rp tags=['DR00'] n=1; rd REFUSED ['DR00']
urlopen calls: []
```

RED run (`61-12-red.txt`; MOD unchanged, nothing staged, pcount 0, foreground): `PYTEST_EXIT=1`,
`3 failed, 41 passed in 3.95s`.

```
E           Failed: DID NOT RAISE <class 'hayes_verify.ems_v2_decision_reader.DecisionReaderRefusal'>
E           Failed: DID NOT RAISE <class 'hayes_verify.ems_v2_decision_reader.DecisionReaderRefusal'>
E       AssertionError: DecisionReaderRefusal("DR13: the ('NO_RULE_WILL_BE_PUBLISHED', 'ALWAYS') row has result 'NOT_APPLICABLE', not the 2.0....authority path holds a character the view cannot carry; DR20: the record path holds a character the view
FAILED tests/test_ems_v2_decision_reader.py::test_inputs_that_are_not_exactly_reader_inputs_are_refused
FAILED tests/test_ems_v2_decision_reader.py::test_the_input_container_check_is_load_bearing
FAILED tests/test_ems_v2_decision_reader.py::test_each_input_field_is_read_once
```

The two `DID NOT RAISE` lines are at the first `Plain` case of each container test. The `AssertionError` is the
CR61R3-01 defect itself: the committed module reads the `Lying` copy a second time and refuses the forged read for
the wrong reason (DR13 and DR20, not DR00). The run had no ERROR line and no collection error, and no `E ` line named
ImportError, ModuleNotFoundError, AttributeError, RecursionError or IndexError. The Task 1 verify printed
`All checks passed!` (ruff on TR), `LEGS 22` and `TASK1_OK`.

## Task 2 (GREEN) evidence

GREEN six-file run (`61-12-green.txt`; pcount 0, background, nothing staged): `PYTEST_EXIT=0`,
`215 passed in 90.27s (0:01:30)`. TR 44, TP 12 and TV 8 nodes PASSED, with 0 FAILED, ERROR or SKIPPED lines. Every
node the verify names PASSED.

AFTER mutant measure (`61-12-mutants.txt`) beside the pre-registered lines. The two are equal and the sorted `cmp` is
clean:

| label | measured | pre-registered |
|---|---|---|
| real | rp tags=[] n=0; rd ACCEPTED 21/0/59 view=VIEW | same |
| forged copy passed directly | rp ['DR13'] n=1; rd REFUSED ['DR13'] | same |
| Nth subclass, authority_bytes honest for 4 reads | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| C4 subclass, record_path honest for 2 reads | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| Lying subclass, every field honest for 1 read | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| plain subclass | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| duck type (SimpleNamespace) | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| plain 6-tuple | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| None | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| ReaderInputs with 0 slots | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| ReaderInputs with 5 slots | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| ReaderInputs with 7 slots | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| WR61R2-03 record_path None | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| WR61R2-03 authority_bytes str | rp ['DR00'] n=1; rd REFUSED ['DR00'] | same |
| urlopen calls | [] | [] |

I also wrote the kill script `$SCRATCH/61-12-kills.py` myself.
- Each mutant is one asserted-unique `str.replace` of MOD's working-tree text. It is compiled in memory under
  `hayes_verify.ems_v2_decision_reader`, set in `sys.modules` and on the package, with `__file__` set to the real path.
  Nothing is written to disk.
- The script sets `reader` in TR, TV and TP and clears `real_inputs` before and after each mutant.
- It calls every `test_*` function with a fresh `pytest.MonkeyPatch()`, undone after each call, and `tmp_path` under
  `$SCRATCH/61-12-kills-tmp/`. The network is blocked, and urlopen recorded 0 calls.
- It ran after the GREEN run had finished, with no other venv Python process running.

Output (`61-12-kills.txt`), equal in order to the pre-registered lines (`cmp` clean):

```
control (no edit): SURVIVED by []
K1 DR00 container check deleted: KILLED by ['test_each_input_field_is_read_once', 'test_inputs_that_are_not_exactly_reader_inputs_are_refused', 'test_the_input_container_check_is_load_bearing']
K2 one-read snapshot deleted: KILLED by ['test_each_input_field_is_read_once']
K3 read_decisions checks one parse and resolves from another: KILLED by ['test_each_input_field_is_read_once']
K4 header record path read again from inputs: KILLED by ['test_each_input_field_is_read_once']
K5 header blob read again from inputs: KILLED by ['test_each_input_field_is_read_once']
K6 header authority path read again from inputs: KILLED by ['test_each_input_field_is_read_once']
K7 DR00 slot-count check deleted: KILLED by ['test_inputs_that_are_not_exactly_reader_inputs_are_refused']
tests per mutant: 64
```

The Task 2 verify printed:
- `ADDITIVE_OK 99 104 5` (TR; R and E `-`)
- `RESULT_LITERALS_ONLY_IN_DR13_PIN`
- `MOD_OK`. This asserts four things: REFUSAL_RULES is DR01..DR22 and `reader_problems(real) == []`; the render equals
  VIEW; the DR00 container problem is given for `None`, a plain tuple and a 0-slot `ReaderInputs`, and
  `['DR00: record_path is not str']` for a `None` path; and the parse holds an exact `ReaderInputs` equal to the
  argument.
- `TASK2_OK`

No TR line was removed. MOD holds none of the forbidden spellings, no 40-hex run and no added import line. The VIEW
sha256 is unchanged at `f0b1ec9c09f54521495304d10434fc925dd659eed8f5f83bf306b24cf73f118d`. RiskMVP still reads
21 / 0 / 59 (`test_the_pre_registered_figures_hold` PASSED).

Dispatch check `--end 134967be60` (`61-12-check.txt`): `PLANS 34` / `PROBLEMS 0`.

## The forced-change question of R61E-03, measured

No existing assertion changed. TR only gained lines (`ADDITIVE_OK 99 104 5`, 0 removed lines). TP, TV, VIEW and
`tests/suite_shards.json` were not touched. All 41 pre-existing TR nodes passed at RED and at GREEN, and all 12 TP and
8 TV nodes passed at GREEN. Every existing test builds its inputs with `load_inputs` or `_replace`, which give exact
`ReaderInputs`, and `Parsed.inputs` now equals (not is) the argument for those, so no assertion depends on the
identity. Nothing goes back to the developer as a STOP item.

## render_decision_view

`render_decision_view` is unchanged. It reads only its `DecisionRead` argument. Every `DecisionRead` field now comes
from the checked snapshot or its parse: `authority_path`, `authority_blob` and `record_path` from `parsed.inputs`,
and the rest from `parsed.doc` and `parsed.record`. Kills K4, K5 and K6 guard the three header reads.

## Task 3 post-commit runs (STOP_NEW_RED_FINDING against 59-EREG-BASELINE-RUN.txt)

| run | pcount | exit | final line | red nodes | new red |
|---|---|---|---|---|---|
| post (POST_ROW_FILES) | 0 | PYTEST_EXIT=0 | 385 passed in 692.33s (0:11:32) | 0 | 0 |
| swa (SRC_SWEEP_A) | 0 | PYTEST_EXIT=0 | 13 passed, 683 deselected in 6.52s | 0 | 0 |
| swb (SRC_SWEEP_B) | 0 | PYTEST_EXIT=0 | 112 passed in 126.94s (0:02:06) | 0 | 0 |

`test_every_swept_src_file_matches_its_head_blob` and `test_no_tracked_src_module_reaches_the_builtins_unlisted`
PASSED with the changed MOD committed.

## Deviations from Plan

1. **[Rule 3 - Blocking, tooling] Verify one-liners run from script files.** As the dispatch allows, I extracted the
   three `<automated>` blocks from the plan with a venv Python script, unchanged, and wrote them with the variable
   prefix to `$SCRATCH/61-12-task{1,2,3}-verify.sh`. I ran them with `bash`. No clause was changed.
2. **Waiting on background runs.** I waited for the background runs with polling loops that only read the exit file,
   using `ping -n 6 127.0.0.1` as the delay. Two waiter loops overlapped once while POST_ROW_FILES ran. Both only read
   the exit file, and every waiter had exited before the next pcount was taken. Every pcount was 0.
3. **Task 1 has no commit of its own.** This is by design: the plan and the dispatch say "commit the module once, with
   its test file". So TR stayed unstaged in the working tree through the RED run, and MOD + TR were committed together
   as EV61-J.

Nothing was denied, no forbidden command was run or attempted, and nothing triggered a STOP. I did not use
`git checkout --`, reset, stash, restore or clean. No tracking file was touched, and no gsd-sdk `state.*`, `roadmap.*`,
`phase.*` or `requirements.*` helper was called.

## Agent recommendations (not rulings)

R61E-03 struck none of these, and none is ratified.

1. **The one-read snapshot in `parse_inputs`.** This goes beyond the review's literal fix. The rules and the read
   share the same bytes even with the container check disarmed. Kills K2-K6 guard it.
2. **The container check as its own function.** `_input_container_problems` names the type in its problem (`!a`), so
   it can be disarmed alone in memory.
3. **`_checked` shared by `reader_problems` and `read_decisions`.** Both entry points run the same one parse.
4. **The three header fields read from `parsed.inputs`.** These are `authority_path`, `authority_blob` and
   `record_path`.
5. **Test cases beyond the review's four.** The review named Nth, C4, a plain subclass and a duck type. This plan adds
   the every-field `Lying` subclass, the plain tuple and None in one test, and the read-count test with its in-memory
   disarm.
6. **The slot-count half of the container check.** `len(inputs) != 6` has its own DR00 problem. It came from
   plan-checker W1, and the orchestrator decided it within WR61R3-01's scope. Kill K7 guards it.
7. **IN61R3-01..03 left as information.** No isinstance, DR15-narrowing or nested-`$schema` test was added.

## Snapshots

Before Task 1: porcelain 268 (`-uall` 292), diff sha256 `d84eeab9...8e62` (`61-12-porc-before.txt`,
`61-12-diff-before.txt`). After the SUMMARY commit, the Task 3 verify compares the after pair with these.

## Self-Check: PASSED

- EV61-J `134967be60` exists, with name-status M MOD and M TR.
- `$SCRATCH/61-12-{mutants-before,red,mutants,green,kills,post,swa,swb,check}.txt` exist with the figures quoted
  above.
