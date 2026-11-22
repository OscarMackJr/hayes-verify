---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 14
subsystem: ems_v2 decision reader
tags: [gap-closure, refusal-rules, tdd, EREAD-01, EVIEW-01]
requires: [61-13]
provides: [DR00 names a refused argument's class with no metaclass or str-subclass code run, on one ASCII line]
affects: [61-15]
key-files:
  modified:
    - src/hayes_verify/ems_v2_decision_reader.py
    - tests/test_ems_v2_decision_reader.py
decisions:
  - "_class_name_text names a class whose metaclass is not exactly type by type.__repr__ through !a, and a type-metaclass class by str.__str__ of type's own __name__ through !a; the review's literal type.__dict__ read is not adopted"
metrics:
  completed: 2026-11-22
  tasks: 3
  commits: 2
---

# Phase 61 Plan 14: the DR00 class name read with no metaclass or str-subclass code run (WR61R4-01) Summary

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

Closes: WR61R4-01 (R61E-04)

The DR00 container problem now names the refused argument's class only through a new function,
`_class_name_text(type(inputs))`. That function has two branches:

- **Metaclass exactly `type`.** `type`'s own `__name__` is read (no class can replace it) and copied into an exact str
  with `str.__str__` before `!a`. Every committed message is byte-identical.
- **Any other metaclass.** The class is named by `type.__repr__(kind)` through `!a`. This runs neither the
  metaclass's `__name__` nor its `__repr__`, returns an exact str, and `!a` keeps a module or qualified name that
  holds a line break on one line.

The fix is DR00 only. REFUSAL_RULES stays DR01..DR22 (`LEGS 22`), no import was added, every rule stays total, and
`render_decision_view` is unchanged. The view's bytes are unchanged. IN61R4-01 stays information.

## EV61-K

`d391c484ed3743ad6404a373353a2438f7b5f236` test(61-14): WR61R4-01 the DR00 class name is read with no metaclass or
str-subclass code run (DR00) (EREAD-01, EVIEW-01). Parent = PLAN_BASE `e3d0c0799388fc1f7eeb4a22bcc738295f500f6b`.
It was committed with `gsd-sdk query commit` and a printf-built message. The subject is exact, the message holds no
literal backslash-n, and the Co-Authored-By trailer is present.

```
M	src/hayes_verify/ems_v2_decision_reader.py
M	tests/test_ems_v2_decision_reader.py
```

`git diff --stat e3d0c07993 d391c484ed`: MOD 16 lines changed (15 insertions, 1 deletion: the one container-problem
line). TR has 96 insertions and 0 deletions. In total that is 111 insertions and 1 deletion.

The committed MOD equals `61-gs-mod.py` byte for byte (sha256 `f0644e0f...ab53`). The committed TR equals
`61-gs-tr.py` (sha256 `8fcdea71...f5af4`). Both were copied into place with venv Python bytes I/O (temp file, then
`os.replace`), and `cmp` exited 0. Their bases had the pinned sha256 values (`26e62217...cb42`, `357537b3...118b`).
The Task 2 verify re-checked the prototypes and the committed blobs at EV61-K.

## Task 1 (RED) evidence

Pre-checks all passed:
- PLAN_BASE = HEAD = `e3d0c07993...`. It descends from P0 `3e6958c47d...`, which descends from `b0a2ad06ae`.
- 61-REVIEW-R4.md at PLAN_BASE has `critical: 0`, `warning: 1`, and exactly the WR61R4-01 and IN61R4-01 headings.
- The 61-13 gate line `Gate: STOP_R4_GAP_CLOSURE -- ...` is present at PLAN_BASE.
- R61E-04 selects `Gap-close all Warnings (Recommended)` with notes `none`, and its scope line
  `- Gap plans 61-14 onward close WR61R4-01 and nothing else.` is present.
- The last commit touching MOD was `test(61-12): `.

I wrote the mutant script `$SCRATCH/61-14-mutants.py` myself. It puts `src` first on `sys.path` and replaces
`urlopen` with a recorder that raises OSError. `socket.socket.connect` and `socket.create_connection` raise. It
asserts that the imported module is this repository's MOD. The module names `hostile` and `probe` are given
explicitly. Each label builds a fresh object for each of the two calls. Its output against the committed module,
`61-14-mutants-before.txt`, equals the 19 pre-registered BEFORE lines (sorted `cmp` clean):

```
real: rp n=0 lf=0 first=-; rd ACCEPTED 21/0/59 view=VIEW
G1 metaclass __name__ raises: rp RAISES RuntimeError; rd RAISES RuntimeError
G2 metaclass __name__ repr raises: rp RAISES RuntimeError; rd RAISES RuntimeError
G2b metaclass __name__ repr holds a line break: rp n=1 lf=1 first=DR00: inputs is not a ReaderInputs ('X'<LF>DR13: forged problem line); rd REFUSED n=1 lf=1 first=DR00: inputs is not a ReaderInputs ('X'<LF>DR13: forged problem line)
G3 metaclass class whose module holds a line break: rp RAISES RuntimeError; rd RAISES RuntimeError
G4 metaclass class whose module is a str subclass whose repr raises: rp RAISES RuntimeError; rd RAISES RuntimeError
A1 ABC instance: rp n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('A'); rd REFUSED n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('A')
A2 Enum member: rp n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('Col'); rd REFUSED n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('Col')
S1 ReaderInputs subclass named by a str subclass whose repr raises: rp RAISES RuntimeError; rd RAISES RuntimeError
S2 ReaderInputs subclass named by a str subclass whose repr holds a line break: rp n=1 lf=1 first=DR00: inputs is not a ReaderInputs ('X'<LF>DR13: forged problem line); rd REFUSED n=1 lf=1 first=DR00: inputs is not a ReaderInputs ('X'<LF>DR13: forged problem line)
S3 plain class named by a str subclass whose repr raises: rp RAISES RuntimeError; rd RAISES RuntimeError
S4 plain class named by a str subclass whose repr holds a line break: rp n=1 lf=1 first=DR00: inputs is not a ReaderInputs ('X'<LF>DR13: forged problem line); rd REFUSED n=1 lf=1 first=DR00: inputs is not a ReaderInputs ('X'<LF>DR13: forged problem line)
plain subclass: rp n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('Plain'); rd REFUSED n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('Plain')
duck type (SimpleNamespace): rp n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('SimpleNamespace'); rd REFUSED n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('SimpleNamespace')
plain 6-tuple: rp n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('tuple'); rd REFUSED n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('tuple')
None: rp n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('NoneType'); rd REFUSED n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('NoneType')
ReaderInputs with 0 slots: rp n=1 lf=0 first=DR00: inputs holds 0 fields, not 6; rd REFUSED n=1 lf=0 first=DR00: inputs holds 0 fields, not 6
WR61R2-03 record_path None: rp n=1 lf=0 first=DR00: record_path is not str; rd REFUSED n=1 lf=0 first=DR00: record_path is not str
urlopen calls: []
```

RED run (`61-14-red.txt`; MOD unchanged, nothing staged, pcount 0, foreground): `PYTEST_EXIT=1`,
`3 failed, 44 passed in 3.78s`. Each failing node is paired with its own E line:

```
test_a_class_name_its_metaclass_controls_is_never_read | RuntimeError: the metaclass __name__ was read
test_a_class_name_that_is_a_str_subclass_is_copied_before_its_repr | RuntimeError: the repr of the class name was read
test_the_class_name_read_is_load_bearing | RuntimeError: the metaclass __name__ was read
```

That RuntimeError is the finding itself: the non-refusal exception WR61R4-01 reports. It is raised by the tests' own
helpers, with messages no other code holds. The line-break effect is shown by BEFORE lines G2b, S2 and S4 (`lf=1`).
The run had no ERROR line and no collection error. No `E ` line named ImportError, ModuleNotFoundError,
AttributeError, RecursionError or IndexError, and no tmp_path setup error occurred. The Task 1 verify printed
`All checks passed!` (ruff on TR), `LEGS 22` and `TASK1_OK`.

## Task 2 (GREEN) evidence

GREEN six-file run (`61-14-green.txt`; pcount 0, background, nothing staged): `PYTEST_EXIT=0`,
`218 passed in 92.78s (0:01:32)`. TR 47, TP 12 and TV 8 nodes PASSED, with 0 FAILED, ERROR or SKIPPED lines. Every
node the verify names PASSED.

AFTER mutant measure (`61-14-mutants.txt`) beside the pre-registered lines. The two are equal and the sorted `cmp` is
clean. Both calls (`rp` and `rd REFUSED`) give the same text on every refused label:

| label | measured (both calls) | pre-registered |
|---|---|---|
| real | rp n=0 lf=0 first=-; rd ACCEPTED 21/0/59 view=VIEW | same |
| G1, G2, G2b, G4 | n=1 lf=0 first=DR00: inputs is not a ReaderInputs ("<class 'hostile.Hostile'>") | same |
| G3 | n=1 lf=0 first=DR00: inputs is not a ReaderInputs ("<class 'm<BS>nDR13: forged problem line.Hostile'>") | same |
| A1 ABC instance | n=1 lf=0 first=DR00: inputs is not a ReaderInputs ("<class 'probe.A'>") | same |
| A2 Enum member | n=1 lf=0 first=DR00: inputs is not a ReaderInputs ("<class 'probe.Col'>") | same |
| S1, S2, S3, S4 | n=1 lf=0 first=DR00: inputs is not a ReaderInputs ('X') | same |
| plain subclass | n=1 lf=0 ... ('Plain') | same |
| duck type (SimpleNamespace) | n=1 lf=0 ... ('SimpleNamespace') | same |
| plain 6-tuple | n=1 lf=0 ... ('tuple') | same |
| None | n=1 lf=0 ... ('NoneType') | same |
| ReaderInputs with 0 slots | n=1 lf=0 first=DR00: inputs holds 0 fields, not 6 | same |
| WR61R2-03 record_path None | n=1 lf=0 first=DR00: record_path is not str | same |
| urlopen calls | [] | [] |

I also wrote the kill script `$SCRATCH/61-14-kills.py` myself.
- Each mutant is one asserted-unique `str.replace` of MOD's working-tree text. It is compiled in memory under
  `hayes_verify.ems_v2_decision_reader`, set in `sys.modules` and on the package, with `__file__` set to the real path.
  Nothing is written to disk. R0 (the review's literal fix) exists only in that script's memory and was never written
  to MOD.
- The script sets `reader` in TR, TV and TP and clears `real_inputs` before and after each mutant.
- It calls every `test_*` function with a fresh `pytest.MonkeyPatch()`, undone after each call, and `tmp_path` under
  `$SCRATCH/61-14-kills-tmp/`. The network is blocked.
- It ran after the GREEN run had finished, with no other venv Python process running.

Output (`61-14-kills.txt`), equal in order to the pre-registered lines (`cmp` clean):

```
control (no edit): SURVIVED by []
K1 round-3 class-name read restored: KILLED by ['test_a_class_name_its_metaclass_controls_is_never_read', 'test_a_class_name_that_is_a_str_subclass_is_copied_before_its_repr', 'test_the_class_name_read_is_load_bearing']
K2 exact-str copy of the name deleted: KILLED by ['test_a_class_name_that_is_a_str_subclass_is_copied_before_its_repr', 'test_the_class_name_read_is_load_bearing']
K3 metaclass guard deleted: KILLED by ['test_a_class_name_its_metaclass_controls_is_never_read', 'test_the_class_name_read_is_load_bearing']
K4 escape of the type.__repr__ name deleted: KILLED by ['test_a_class_name_its_metaclass_controls_is_never_read']
K5 type.__repr__ replaced by a repr through the metaclass: KILLED by ['test_a_class_name_its_metaclass_controls_is_never_read', 'test_the_class_name_read_is_load_bearing']
R0 the review's literal fix (not adopted): KILLED by ['test_a_class_name_its_metaclass_controls_is_never_read', 'test_a_class_name_that_is_a_str_subclass_is_copied_before_its_repr', 'test_the_class_name_read_is_load_bearing']
tests per mutant: 67
network calls: []
```

The Task 2 verify printed:
- `ADDITIVE_OK 104 112 8` (TR; R and E `-`)
- `RESULT_LITERALS_ONLY_IN_DR13_PIN`
- `MOD_OK`. This asserts several things: REFUSAL_RULES is DR01..DR22 and `reader_problems(real) == []`; the render
  equals VIEW; the committed DR00 messages for `None`, a plain tuple and a 0-slot `ReaderInputs`; the `type.__repr__`
  form `("<class 'probe.X'>")` for a class whose metaclass's `__name__` and `__repr__` both raise ZeroDivisionError;
  and `('X')` for a `ReaderInputs` subclass named by a str subclass whose repr raises.
- `TASK2_OK`

No TR line was removed. MOD holds none of the forbidden spellings (`__dict__` included), no 40-hex run and no added
import line. The VIEW sha256 is unchanged at `f0b1ec9c09f54521495304d10434fc925dd659eed8f5f83bf306b24cf73f118d`.
RiskMVP still reads 21 / 0 / 59 (`test_the_pre_registered_figures_hold` PASSED; mutant line `real`).

Dispatch check `--end d391c484ed` (`61-14-check.txt`): `PLANS 36` / `PROBLEMS 0`.

## The forced-change question of R61E-04, measured

No existing assertion changed. TR only gained lines (`ADDITIVE_OK 104 112 8`, 0 removed lines). TP, TV, VIEW and
`tests/suite_shards.json` were not touched. All 44 pre-existing TR nodes passed at RED and at GREEN, and all 12 TP and
8 TV nodes passed at GREEN.

Every committed DR00 container message is unchanged: `('Plain')`, `('SimpleNamespace')`, `('tuple')`, `('NoneType')`,
the slot-count text and `record_path is not str` are equal BEFORE and AFTER. Every class a committed test names has
the metaclass `type` and an exact-str name. The only texts that change are for classes with another metaclass, which
no committed test names: A1 `('A')` becomes `("<class 'probe.A'>")`, and A2 `('Col')` becomes
`("<class 'probe.Col'>")`. Nothing goes back to the developer as a STOP item.

## Why not the review's literal fix

The review's fix reads `type.__dict__["__name__"].__get__(type(inputs))`. The plan's measured TP-helper lines
(`$SCRATCH/61-gs-tpgates.txt`) are:

- prototype: `hygiene=[] sweeps={} environment=[] words=[]`
- the review's literal fix: `hygiene=['length: lines [234]'] sweeps={'dynamic_name_access': [('_input_container_problems', 'namespace', 'type.__dict__')]} environment=[] words=['__dict__']`

So committing it would break the 61-01 § Common whole-word rule for MOD and the crash-matrix dynamic-name sweep that
TP's `test_the_module_passes_the_crash_matrix_sweeps` and SRC_SWEEP_A apply to tracked src.

Second, the getter it names returns the class's own name object, which may be a str subclass. The probe lines
(`$SCRATCH/61-gs-probe1.py`) are `A via type(Evil) name type: Evil meta is type: True` and
`raw !a raises: repr raised`. So `!a` still runs that subclass's `__repr__` (shapes S1-S4). Kill R0 above confirms it
in memory: the literal fix is KILLED by all three new tests.

The non-type branch probe lines (`$SCRATCH/61-gs-probe2.py`) that the plan measured:
- `hostile all-raising meta exact noLF oneline "<class '__main__.Hostile'>"`
- `str-subclass module+qualname exact noLF oneline "<class 'm.q'>"`
- `LF module+qualname exact LF oneline "<class 'm\nDR13: x.q\nDR13: y'>"`
- `colliding dict key exact noLF oneline "<class 'C'>"` with `collide eq calls 101`

## Task 3 post-commit runs (STOP_NEW_RED_FINDING against 59-EREG-BASELINE-RUN.txt)

| run | pcount | exit | final line | red nodes | new red |
|---|---|---|---|---|---|
| post (POST_ROW_FILES) | 0 | PYTEST_EXIT=0 | 385 passed in 683.13s (0:11:23) | 0 | 0 |
| swa (SRC_SWEEP_A) | 0 | PYTEST_EXIT=0 | 13 passed, 683 deselected in 5.79s | 0 | 0 |
| swb (SRC_SWEEP_B) | 0 | PYTEST_EXIT=0 | 112 passed in 124.65s (0:02:04) | 0 | 0 |

`test_every_swept_src_file_matches_its_head_blob` and `test_no_tracked_src_module_reaches_the_builtins_unlisted`
PASSED with the changed MOD committed.

## Deviations from Plan

1. **[Rule 3 - Blocking, tooling] Verify one-liners run from script files.** As the dispatch allows, I extracted the
   three `<automated>` blocks from the plan with a venv Python script, unchanged, and wrote them with the variable
   prefix to `$SCRATCH/61-14-task{1,2,3}-verify.sh`. I ran them with `bash`. No clause was changed.
2. **Waiting on background runs.** I waited with polling loops that only read the exit file, using
   `ping -n 6 127.0.0.1` as the delay. One waiter for POST_ROW_FILES was moved to the background by the harness after
   180 s, and a later foreground waiter overlapped it. Both only read the exit file, and every waiter had exited before
   the next pcount was taken. Every pcount was 0.
3. **Task 1 has no commit of its own.** This is by design: the plan and the dispatch say "commit the module once, with
   its test file". TR stayed unstaged in the working tree through the RED run, and MOD + TR were committed together
   as EV61-K.

Nothing was denied, no forbidden command was run or attempted, and nothing triggered a STOP. I did not use
`git checkout --`, reset, stash, restore or clean. No tracking file was touched, and no gsd-sdk `state.*`, `roadmap.*`,
`phase.*` or `requirements.*` helper was called.

## Agent recommendations (not rulings)

R61E-04 struck none of these, and none is ratified.

1. **`_class_name_text` as its own function.** The name read can be disarmed alone in memory
   (`test_the_class_name_read_is_load_bearing`).
2. **The `type.__repr__` form for a class whose metaclass is not exactly `type`.** This was orchestrator decision (a)
   after plan-checker round 1. It is used instead of the review's literal `type.__dict__` read, which the 61-01
   § Common whole-word rule and TP's crash-matrix sweep refuse (measured above). It runs no metaclass code and gives an
   exact str. It keeps the class's name, so an ABC instance or an Enum member is still named. `!a` keeps a module or
   qualified name that holds a line break on one line.
   Disclosure (§ The non-type branch, measured): `type.__repr__` looks `__module__` up in the class's own namespace. A
   caller-built namespace key that is a str subclass with the same hash as `__module__` has its `__eq__` called once.
   CPython clears any exception it raises, and the text stays an exact, one-line str. This is threat T-61-181
   (accept), put to the 61-15 reviewer.
3. **The `str.__str__` exact-str copy before `!a` in the `type` branch.** This goes beyond the review's fix. It closes
   the str-subclass name shapes S1-S4, which the review's literal fix leaves open (measured: kill R0).
4. **Test cases beyond the review's G1 and G2.** These are G2b, the module shapes G3 and G4, the four str-subclass
   shapes, the regression labels A1 and A2, and the disarm test.
5. **IN61R4-01 left as information.** No test of either `_checked` guard alone was added.

## Snapshots

Before Task 1: porcelain 268 (`-uall` 292), diff sha256 `d84eeab9...8e62` (`61-14-porc-before.txt`,
`61-14-diff-before.txt`). After the SUMMARY commit, the Task 3 verify compares the after pair with these.

## Self-Check: PASSED

- EV61-K `d391c484ed` exists, with name-status M MOD and M TR.
- `$SCRATCH/61-14-{mutants-before,red,mutants,green,kills,post,swa,swb,check}.txt` exist with the figures quoted
  above.
