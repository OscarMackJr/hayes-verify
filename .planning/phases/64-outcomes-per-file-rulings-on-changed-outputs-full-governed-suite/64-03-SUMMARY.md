---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 03
subsystem: tests (WOUT-01 generator, D64-02/D64-03)
tags: [regenerator, determinism, suite-shards, D64-01, D64-02, D64-03, D64-07, R64-01, R64-05, S1]
requires: [64-01, 64-02]
provides: [tests/test_ems_v2_output_regen.py (REGEN), tests/suite_shards.json S1 row]
affects: [64-04, 64-05, 64-07, 64-09]
tech-stack:
  added: []
  patterns: [site-identity edits over pinned E63 blobs, producers on the real run-service path, child-process helper-source equivalence]
key-files:
  created:
    - tests/test_ems_v2_output_regen.py
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-03-SUMMARY.md
  modified:
    - tests/suite_shards.json
requirements: [WOUT-01]
decisions:
  - "Agent reading, not a ruling: HELPER_SOURCE_MODULES is 13 modules = the 12 W03..W14 modules plus test_run_service_entry_sources (the plan's '13 ... plus entry_sources' read as 13 in total)."
  - "Agent reading, not a ruling: the resume producers plant the freshly regenerated clean-run package (the future package golden) in a residue rebuilt from the store's own functions, instead of calling resume's _residue, which reads PACKAGE_GOLDEN_PATH."
metrics:
  completed: 2026-11-24
  tasks: 2
  files: 2
---

# Phase 64 Plan 03: the ems_v2 output regenerator and its D64-03 tests -- Summary

REGEN (`tests/test_ems_v2_output_regen.py`) regenerates all 49 site edits and both whole-file outputs from
`hayes_verify.run_service_entry.run`/`main`, offline. It works over the E63 blobs and edits by
(path, line, old line). The two regenerations were byte-identical, and the clean-run figures match research
(28818 B `500a8e73`, 7374 B `06fbadbd`). REGEN and the S1-ruled shard-3 row were committed together as C64-3
`1ba442ad05`.

## Dispatch

Executor plan, governed by `.planning/v6.5-DISPATCH-RULE.md`.
- P0 `065d493be482a22c505c8203153b5ad3bcedc119`.
- PLAN_BASE `e68dee1dd0c1272b1a6280690bc0d14d85fd8d79`. It matches the orchestrator's dispatch figures:
  porcelain 268, `-uall` 292, diff sha256 `d84eeab9...6b8e62`.
- SCRATCH `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\90c48cf3-93c1-445a-8963-9098809464c2\scratchpad\ph64`.
- Paths written in the tree:
  - `tests/test_ems_v2_output_regen.py` (new)
  - `tests/suite_shards.json` (one line)
  - this SUMMARY

  No other path was edited. No src file, no run-service test module, no golden.

## Task 1 -- the generator half

**Site table (OUTPUTS).** It has 49 entries, one per (path, line), at START_COMMIT E63 `11d7e413cd`:
- 48 constant sites: command 5, crash_matrix 22, duplicate 2, entry 4, ledger 1, replay 4, resume 2,
  retained_entry 2, retained_gaps 1, retained_gaps_two 1, retained_recovery 1, retained_seal 3.
- The R64-01 re-point `PACKAGE_GOLDEN_PATH` at `tests/test_run_service_entry.py:56` (W03, cause
  `R64-01 re-point`).
- Whole-file outputs: W01 NEWGOLD (absent at E63) and W02 `docs/run_service/TERMINAL_RECORD_GOLDEN.json`.

Every site matched research's line and literal at E63, so no table fix was needed. Each old line is held as
`prefix + literal + suffix`. They were generated from the E63 blobs by scratch `64-03-gentable.py` (a
development aid, not an enforcing check), never typed by hand, and `test_the_site_table_excludes_the_same_literal_sites`
asserts every one equals its E63 line.

**Duplicate-line positions.** These crash_matrix lines are byte-identical and are distinct sites, each with its own producer:
- `94826fc0` x9: 1968, 3892, 3960, 3987, 4041, 4047, 4053, 4059, 4065.
- `df48a55d` x4: 3891, 4052, 4058, 4064.
- `106ffe0c` x4: 3959, 3986, 4040, 4046.

Per-(path, literal) counts at E63 equal the table: `94826fc0` 10 (with :1574), `df48a55d` 5 (with :1567),
`106ffe0c` 5 (with :1571).

**Causes.** `evaluators run` applies to the two `TERMINAL_LENGTH` sites and the whole files. `digest chain`
applies to the 46 digest sites. `R64-01 re-point` applies to :56. No value was left without a producer.

**Producers.** There are 29. Each takes `(work, patch: pytest.MonkeyPatch, values)`, and `regenerate` undoes
`patch` after each one. Every producer rebuilds its scenario from the helpers named below. None reads an
OUTPUTS owning constant; `test_the_generator_reads_no_site_constant` enforces that on REGEN, covering Name,
Attribute and import alias. None calls an asserting helper such as `observed_verify_boundaries`,
`_outer_record_absent_run`, `drive_seal_row` or `_residue`.

| Producer | Sites | Helpers imported (all import-only) |
|---|---|---|
| clean_run | W01, W02, entry :66/:67, replay :61/:62/:64, retained_seal :58, ledger :496 | entry `_case`, `_run` |
| clean_document | retained_seal :56 | entry `_case`, `_records`; `fixture_run.build_document` |
| duplicate_sealed | duplicate :179/:184 | entry `_case`, `_run` |
| command_sealed | command :527/:530 | command `_prepare_outcome`; `entry.main` (stdout via `contextlib.redirect_stdout`) |
| command_disarmed | command :761 | command `_command_case`, `_argv`; `entry.main` |
| command_relative | command :1226/:1229 | command `_command_case`, `_argv`; `patch.chdir`; `entry.main` |
| entry_a2 | entry :912 | entry `_case`, `_run` (A2 `_read_bound_inputs` wrapper rebuilt) |
| entry_disarmed | entry :917 | entry `_case`, `_run` |
| replay_disarmed | replay :523 | entry `_case`, `_run` (PF `build_document` wrapper rebuilt) |
| resume_finish | resume :82 | resume `THROUGH`, `AUTHORIZATION_ID`, `_next`; store/chain/terminal functions; clean_run's package |
| resume_verify | resume :83 | same as resume_finish |
| crash_row_20 | crash :456 | crash `ROWS`, `_crash_index`, `_crashed_case`, `NEXT_NOW` |
| verify_seal | crash :1567/:1574 | crash `VERIFY_START`, `_crashed_case`, `NEXT_NOW` |
| verify_row_41 | crash :1571 | crash `VERIFY_ROWS`, `_verify_key`, `_crashed_case`, `crashing_seam`, `SimulatedCrash`, `REAL_PUBLISH`, `NEXT_NOW`, `THIRD_NOW` |
| seal_finish | crash :1967/:1968 | crash `SEAL_TABLE`, `_seal_case`, `_run_sealing`, `REAL_PUBLISH` |
| extra_resume_seal | crash :3891/:3892 | crash `EXTRA_SEAL_TABLE`, `_seal_case`, `_run_sealing`, `REAL_PUBLISH` |
| extra_next_83/87/96/97/98/99/100 | crash :3959-4065 (two sites each) | crash `EXTRA_SEAL_TABLE`, `EXTRA_SEAL_ROWS`, `_seal_key`, `_seal_case`, `_run_sealing`, `_seal_arguments`, `crashing_seam`, `SimulatedCrash` |
| retained_outer_disarmed | retained_seal :54 | `stage1.build_retained_set`; entry `_case`, `_records`, `_run` |
| retained_run | retained_entry :59 | `stage1`; entry `_case`, `_run` |
| retained_stage_two_disarmed | retained_entry :61 | `stage1`; retained_entry `_wrapped_acquisition`, `_append_byte_to_materialised`; entry `_case`, `_run` |
| retained_alias_disarmed | retained_gaps :80 | `stage1`; entry `_case`, `_run` |
| retained_resumed | retained_recovery :55 | `stage1`; recovery `_unconsumed`; resume `_next` |
| retained_variant_disarmed | retained_gaps_two :63 | `stage1`; gaps_two `_variant_directory`; entry `_case`, `_run` |

**Candidate outputs.** REGEN produces 51: 49 site values plus 2 whole files. No site is a no-op: every `new`
differs from its `old`. Old to new:
- `991ca255` -> `06fbadbd` (terminal)
- `94826fc0` -> `500a8e73` (package)
- `9862` -> `7374`
- `17f6aa3b` -> `6318554d` (A2)
- `09f45171` -> `afa44cfd` (disarmed)
- `89c5f652` -> `4c98135d` (retained)
- `df48a55d` -> `d5724340` (VERIFY terminal)
- `106ffe0c` -> `7cb22afc` (resealed)
- `41e0e0e0` -> `32924ff6` (variant)

Every old/new pair equals the research probe's pair. Within each class, every scenario gave the same value.
No value was impossible to produce and none was unattributable (no ProducerError). D64-06 attribution is
left to 64-04/64-05.

**Task 1 verify.** It was run exactly as written. Output (`$SCRATCH/64-03-t1-verify.txt`):

```
All checks passed!
RUFF_EXIT=0
MAIN_EXIT=0
INREPO_EXIT=2
Traceback (most recent call last):
  File "<string>", line 1, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/c/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64/64-03-out/regen.json'
0
0
NO_OTHER_TREE_CHANGE
```

The regen.json reader step failed because of the environment, not the code. The one-liner puts the Git Bash
form `/c/...` of `$SCRATCH` inside a Python string literal, and Windows Python cannot open that path (the
limitation the dispatch names). The same reader, re-run with the Windows form of the same scratch path
(`$SCRATCH/64-03-t1-reader.txt`):

```
SITES 49
DISTINCT_POSITIONS 49
CM_94826FC0 10
NEWGOLD 28818 500a8e73
TERMINAL 7374 06fbadbd
```

`.planning/64-03-must-refuse` does not exist, so no `INREPO_WRITTEN`. The first, standalone `main --out` run
took 56 s for two regenerations: `sites 49; whole [NEWGOLD, TERMINAL_RECORD_GOLDEN]`, `MAIN_EXIT=0`. Every
Task 1 acceptance criterion holds.

## Task 2 -- the D64-03 tests, runtime, C64-3

The twelve named tests are in REGEN, with a module-scoped fixture. Under it the module regenerates twice
in-process (two `pytest.MonkeyPatch.context() as patch` runs) and once in each of the two child processes.

**Module run (R=`regen`).**

```
./.venv/Scripts/python.exe -m pytest -q -rA --durations=5 -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py
```

Result: `PYTEST_EXIT=0`, `12 passed in 39.14s`. The slowest steps were the child test (21.10 s) and the
fixture setup (16.78 s).

An earlier run of the same command gave `12 passed in 671.96s`. That run sat inside a Modern Standby window
(Kernel-Power 506 at 19:01:30, 507 at 19:16:22), and its child processes were throttled to 622.55 s. It was
re-measured once the machine was awake, with no 506/507 events during the run. Its output is kept at
`$SCRATCH/64-03-regen-standby-out.txt`. The 39.14 s run is the run of record, and it is within the 240 s
budget.

**Shard/sweep run (R=`shards`).** Command: the six targets of the plan. Result: `1 failed, 68 passed in 50.24s`.
- The only FAILED node is
  `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`, the
  carried F2.
- `test_suite_shard_completeness.py`: 4/4 PASSED.
- `test_no_test_writes_the_real_consumption_record`: PASSED (count 1).
- `test_ems_v2_decision_reader_purity.py`, `test_aa4_suite_credential_sweep.py` and
  `test_lint_line_length_regression.py`: all PASSED.

**Manifest.** The scratch `64-03-row.py write` built `insert_row(HEAD bytes, "shard-3",
"tests/test_ems_v2_output_regen.py")` with CHECK64's own function:
- Bytes: 16235 B `e3fe58a6...` -> 16280 B `f814d39cc357f15129e29ff2c36b057bc77d7285d0f294af06b00b7bbc8f1c8b`.
- Equal to `$SCRATCH/64-02-manifest-row.bin`.
- Written only after the sha256 check.
- Diff: the single added line at :113.

**C64-3.** `1ba442ad0552cec37eb0e2b74f637a832553d54d`, "test(64-03): ems_v2 output regenerator and D64-03
determinism tests; S1 shard-3 row".
- Name-status: `M tests/suite_shards.json`, `A tests/test_ems_v2_output_regen.py`.
- No deletions.
- CHECK64 `--end HEAD` after C64-3: `END_EXIT=0`, `PLANS 28`, `INFO D11 not yet applicable`,
  `INFO D11.complete not yet applicable`, `PROBLEMS 0`.

**Task 2 verify.** Its one-liner reads `HEAD~1` and is meant to run after this SUMMARY's commit. So before
the SUMMARY it was run with `HEAD` in that single place:

```
PYTEST_EXIT=0
12 passed in 39.14s
test_two_regenerations_are_byte_identical 1
test_every_admitted_output_equals_a_fresh_regeneration 1
test_the_fresh_regeneration_check_is_load_bearing 1
test_the_site_check_accepts_any_subset_of_applied_edits 1
test_duplicate_site_lines_are_edited_by_position 1
test_the_admitted_set_is_read_from_an_answered_record 1
test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line 1
test_the_site_table_excludes_the_same_literal_sites 1
test_the_generator_reads_no_site_constant 1
test_main_refuses_a_directory_inside_the_repository 1
test_the_generator_runs_offline_through_the_run_service 1
test_the_regeneration_does_not_depend_on_the_helper_modules_edits 1
FAILED tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor
1
ROW_COMMITTED
M	tests/suite_shards.json
A	tests/test_ems_v2_output_regen.py
END_EXIT=0
PROBLEMS 0
```

There was no `WORKTREE_CHANGED` line: the porcelain, count and diff snapshots taken after C64-3 compared equal
to PLAN_BASE's. The verbatim `HEAD~1` run after the SUMMARY commit is reported to the orchestrator in the
hand-off.

## Per-check RED readings (in memory only)

The scratch `64-03-red.py` (text below) calls each REGEN test directly. All rebinding is on
`pytest.MonkeyPatch.context() as patch`, and no tracked file is touched. A fault is "planted" when it is
injected in memory; "disarmed" means the predicate is rebound to a no-op; "restored" means nothing is
rebound. RED here is an AssertionError, or pytest's `Failed: DID NOT RAISE`; never an ImportError.

| Test | Leg | Reading |
|---|---|---|
| two_regenerations_are_byte_identical | planted (flipped byte in the 2nd regeneration's terminal golden) / disarmed `regeneration_problems` / restored | RED(AssertionError) / GREEN / GREEN |
| every_admitted_output_equals_a_fresh_regeneration | planted (tree read flips a crash_matrix byte) / disarmed `output_problems` / restored | RED / GREEN / GREEN |
| fresh_regeneration_check_is_load_bearing | disarmed `output_problems` / restored | RED(AssertionError `[]`) / GREEN |
| site_check_accepts_any_subset_of_applied_edits | disarmed `output_problems` / restored | RED(AssertionError `(set(), 'W01')`) / GREEN |
| duplicate_site_lines_are_edited_by_position | planted (blind `str.replace` in place of `apply_edits`) / restored | RED / GREEN |
| admitted_set_is_read_from_an_answered_record | disarmed (packet label set widened to admit `Accept`) / restored | RED(Failed: DID NOT RAISE RecordError) / GREEN |
| apply_refuses_... | disarmed `apply_edits` old-line check / disarmed `edits_table` NoOpEdit / disarmed `matching_subsets` / restored | RED(DID NOT RAISE SiteMismatch) / RED(DID NOT RAISE NoOpEdit) / RED(AssertionError) / GREEN |
| site_table_excludes_the_same_literal_sites | planted (site at `tests/test_run_service_terminal.py:82`) / restored | RED / GREEN |
| generator_reads_no_site_constant | disarmed `site_constant_reads` / restored | RED / GREEN |
| main_refuses_a_directory_inside_the_repository | disarmed `_inside_repository` / restored | RED(AssertionError "regenerate ran") / GREEN |
| generator_runs_offline_through_the_run_service | planted (netblock flag cleared) / restored | RED / GREEN |
| regeneration_does_not_depend_on_the_helper_modules_edits | planted (applied entry module served with a changed stand-in commit) / disarmed `child_problems` / restored | RED(AssertionError "applied") / GREEN / GREEN |

The first full readings run gave every leg as expected except one: the T12 `disarmed` leg recorded
`ERROR(TimeoutExpired)`. Modern Standby (506 at 16:49:41, 507 at 18:52:35) suspended the child for two hours,
past its 900 s timeout. The T12 legs were re-run on an awake machine (19:01:39-19:05:15) with
`planted RED / disarmed GREEN / restored GREEN` and `READINGS PASS`. Outputs: `$SCRATCH/64-03-red-out.txt`
and `$SCRATCH/64-03-red2-out.txt`.

## Enforcing scratch scripts

`64-03-red.py`, sha256 `df6adaca28c8e7ca10521ec86d2c26df4957a1c4977941775f45edc8d30c8c32`:

```python
"""Scratch (64-03): per-check RED readings for the REGEN tests, in memory only.

Each leg calls a REGEN test function directly. For every check: `planted` (an in-memory fault,
predicate armed) must be RED with an AssertionError or pytest's DID-NOT-RAISE `Failed` (never an
ImportError/NameError); `disarmed` (same fault, the predicate rebound in memory to a no-op) must
be GREEN where a planted fault exists, proving that predicate is what catches it; `restored` (no
fault, nothing rebound) must be GREEN. All rebinding is on `pytest.MonkeyPatch.context() as
patch`; no tracked file is written.
"""

import copy
import sys
import tempfile
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))
import aa4_suite_netblock  # noqa: E402

aa4_suite_netblock.install_network_block()
import pytest  # noqa: E402
import test_ems_v2_output_regen as R  # noqa: E402

ONLY = set(sys.argv[1:])
SCRATCH = Path(tempfile.mkdtemp(
    prefix="64-03-red-",
    dir="C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/"
        "90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64",
))
with pytest.MonkeyPatch.context() as patch:
    FRESH = R.regenerate(SCRATCH / "fresh", patch)
FAILURES = []


def outcome(call):
    try:
        call()
    except AssertionError as exc:
        return "RED(AssertionError)", str(exc)[:160]
    except pytest.fail.Exception as exc:
        return "RED(Failed)", str(exc)[:160]
    except BaseException as exc:  # recorded, never accepted as RED
        return f"ERROR({type(exc).__name__})", str(exc)[:160]
    return "GREEN", ""


def leg(test, label, want, call):
    got, detail = outcome(call)
    ok = got.startswith(want)
    if not ok:
        FAILURES.append((test, label, got, detail))
    print(f"{test} | {label}: {got} (want {want}) {'OK' if ok else 'MISMATCH'} {detail}")


def tmp():
    return Path(tempfile.mkdtemp(prefix="t-", dir=SCRATCH))


def flipped(data):
    b = bytearray(data)
    b[len(b) // 2] ^= 1
    return bytes(b)


def run(name, legs):
    if ONLY and name not in ONLY:
        return
    for label, want, setup, call in legs:
        def go(setup=setup, call=call):
            with pytest.MonkeyPatch.context() as patch:
                setup(patch)
                call(patch)
        leg(name, label, want, go)


def none(patch):
    return None


# T1 two regenerations: fault = second regeneration with one flipped byte in a whole file.
second_bad = copy.deepcopy(FRESH)
second_bad["files"][R.TERMINAL_GOLDEN] = flipped(second_bad["files"][R.TERMINAL_GOLDEN])
run("test_two_regenerations_are_byte_identical", [
    ("planted", "RED", none, lambda p: R.test_two_regenerations_are_byte_identical(
        (FRESH, second_bad))),
    ("disarmed", "GREEN", lambda p: p.setattr(R, "regeneration_problems", lambda a, b: []),
     lambda p: R.test_two_regenerations_are_byte_identical((FRESH, second_bad))),
    ("restored", "GREEN", none, lambda p: R.test_two_regenerations_are_byte_identical(
        (FRESH, copy.deepcopy(FRESH)))),
])

# T2 fresh vs tree: fault = the tree read returns one flipped byte for the crash matrix.
real_tree = R._tree_bytes


def bad_tree(patch):
    patch.setattr(R, "_tree_bytes", lambda path: flipped(real_tree(path))
                  if path == R.CRASH else real_tree(path))


run("test_every_admitted_output_equals_a_fresh_regeneration", [
    ("planted", "RED", bad_tree,
     lambda p: R.test_every_admitted_output_equals_a_fresh_regeneration(FRESH)),
    ("disarmed", "GREEN", lambda p: (bad_tree(p), p.setattr(R, "output_problems",
                                                            lambda a, e: [])),
     lambda p: R.test_every_admitted_output_equals_a_fresh_regeneration(FRESH)),
    ("restored", "GREEN", none,
     lambda p: R.test_every_admitted_output_equals_a_fresh_regeneration(FRESH)),
])

# T3/T4: the comparison helper disarmed makes the load-bearing and any-subset tests RED.
for name in ("test_the_fresh_regeneration_check_is_load_bearing",
             "test_the_site_check_accepts_any_subset_of_applied_edits"):
    test = getattr(R, name)
    run(name, [
        ("disarmed", "RED", lambda p: p.setattr(R, "output_problems", lambda a, e: []),
         lambda p, test=test: test(FRESH)),
        ("restored", "GREEN", none, lambda p, test=test: test(FRESH)),
    ])


# T5 positions: fault = a blind global replace in place of the positional primitive.
def blind(raw, edits):
    text = raw.decode("utf-8")
    for edit in edits:
        text = text.replace(edit["old"], edit["new"])  # the Pitfall 2 mutant, in memory
    return text.encode("utf-8")


run("test_duplicate_site_lines_are_edited_by_position", [
    ("planted", "RED", lambda p: p.setattr(R, "apply_edits", blind),
     lambda p: R.test_duplicate_site_lines_are_edited_by_position(FRESH)),
    ("restored", "GREEN", none,
     lambda p: R.test_duplicate_site_lines_are_edited_by_position(FRESH)),
])

# T6 record reader: the packet closed set widened in memory (P01 Accept admitted).
run("test_the_admitted_set_is_read_from_an_answered_record", [
    ("disarmed", "RED", lambda p: p.setitem(R.CLOSED_LABELS, "packet",
                                            ("Keep old", "Stop", "Accept")),
     lambda p: R.test_the_admitted_set_is_read_from_an_answered_record()),
    ("restored", "GREEN", none,
     lambda p: R.test_the_admitted_set_is_read_from_an_answered_record()),
])


# T7 apply refusals: the old-line check disarmed; the no-op check disarmed; the matcher.
def lenient(raw, edits):
    lines = raw.decode("utf-8").split("\n")
    for edit in sorted(edits, key=lambda e: e["line"], reverse=True):
        first = edit["line"]
        lines[first - 1:first + edit["old"].count("\n")] = edit["new"].split("\n")
    return "\n".join(lines).encode("utf-8")


real_table = R.edits_table


def no_noop_check(raw):
    import json
    document = json.loads(raw.decode("utf-8"))
    return {q["id"]: {"kind": R.QUESTION_KINDS[q["id"]], "edits": q["edits"],
                      "whole": q["whole"]} for q in document["questions"]}


run("test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line", [
    ("disarmed apply_edits old-line check", "RED", lambda p: p.setattr(R, "apply_edits", lenient),
     lambda p: R.test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line(FRESH)),
    ("disarmed edits_table NoOpEdit", "RED", lambda p: p.setattr(R, "edits_table", no_noop_check),
     lambda p: R.test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line(FRESH)),
    ("disarmed matching_subsets", "RED",
     lambda p: p.setattr(R, "matching_subsets", lambda *a: [frozenset()]),
     lambda p: R.test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line(FRESH)),
    ("restored", "GREEN", none,
     lambda p: R.test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line(FRESH)),
])

# T8 same-literal exclusion: a site planted at tests/test_run_service_terminal.py:82.
planted_site = R.Site("W03", "tests/test_run_service_terminal.py", 82, "PACKAGE_SHA256",
                      'PACKAGE_SHA256: Final[str] = "', R._L948, '"', "clean_run",
                      "package_sha256")
run("test_the_site_table_excludes_the_same_literal_sites", [
    ("planted", "RED", lambda p: p.setattr(R, "OUTPUTS", R.OUTPUTS + (planted_site,)),
     lambda p: R.test_the_site_table_excludes_the_same_literal_sites()),
    ("restored", "GREEN", none, lambda p: R.test_the_site_table_excludes_the_same_literal_sites()),
])

# T9 AST: the reader disarmed misses the planted read.
run("test_the_generator_reads_no_site_constant", [
    ("disarmed", "RED", lambda p: p.setattr(R, "site_constant_reads", lambda s: []),
     lambda p: R.test_the_generator_reads_no_site_constant()),
    ("restored", "GREEN", none, lambda p: R.test_the_generator_reads_no_site_constant()),
])

# T10 main: the in-repository check disarmed; regenerate (rebound to raise) then runs.
run("test_main_refuses_a_directory_inside_the_repository", [
    ("disarmed", "RED", lambda p: p.setattr(R, "_inside_repository", lambda v: False),
     lambda p: R.test_main_refuses_a_directory_inside_the_repository(p, tmp())),
    ("restored", "GREEN", none,
     lambda p: R.test_main_refuses_a_directory_inside_the_repository(p, tmp())),
])

# T11 offline: the process network-block flag cleared in memory.
run("test_the_generator_runs_offline_through_the_run_service", [
    ("planted", "RED", lambda p: p.setattr(sys, R.NETBLOCK_FLAG, False),
     lambda p: R.test_the_generator_runs_offline_through_the_run_service(FRESH)),
    ("restored", "GREEN", none,
     lambda p: R.test_the_generator_runs_offline_through_the_run_service(FRESH)),
])

# T12 helper sources: the applied entry module served with a different stand-in commit.
real_sets = R.helper_source_sets


def mutated_sets(fresh, table):
    sets = real_sets(fresh, table)
    data = sets["applied"]["test_run_service_entry"]
    old = b'b"phase 43 stand-in hayes commit"'
    assert data.count(old) == 1
    sets["applied"]["test_run_service_entry"] = data.replace(old, b'b"phase 43 stand-in hayes commiT"')
    return sets


run("test_the_regeneration_does_not_depend_on_the_helper_modules_edits", [
    ("planted", "RED", lambda p: p.setattr(R, "helper_source_sets", mutated_sets),
     lambda p: R.test_the_regeneration_does_not_depend_on_the_helper_modules_edits(FRESH, tmp())),
    ("disarmed", "GREEN", lambda p: (p.setattr(R, "helper_source_sets", mutated_sets),
                                     p.setattr(R, "child_problems", lambda *a: [])),
     lambda p: R.test_the_regeneration_does_not_depend_on_the_helper_modules_edits(FRESH, tmp())),
    ("restored", "GREEN", none,
     lambda p: R.test_the_regeneration_does_not_depend_on_the_helper_modules_edits(FRESH, tmp())),
])

print("READINGS", "PASS" if not FAILURES else f"FAIL {FAILURES}")
```

`64-03-row.py`, sha256 `fd8c47d8b38b8d7c5e703a90f0b7049d1e20287017c18a137e0efeb491e46cf5`:

```python
"""Scratch (64-03): the S1 manifest bytes, built by CHECK64 `insert_row` over the HEAD manifest.

Usage: 64-03-row.py check | write. `write` writes the bytes into tests/suite_shards.json only when
their sha256 is the ruled f814d39c...1c8b and the tree file equals the HEAD bytes."""

import hashlib
import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
SCRATCH = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/"
               "90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
WANT = "f814d39cc357f15129e29ff2c36b057bc77d7285d0f294af06b00b7bbc8f1c8b"
CHECK = ROOT / (".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-"
                "suite/64-DISPATCH-CHECK.py.txt")
check = runpy.run_path(str(CHECK), run_name="check64")
head = subprocess.run(["git", f"--git-dir={ROOT / '.git'}", "--no-replace-objects", "cat-file",
                       "blob", "HEAD:tests/suite_shards.json"], capture_output=True,
                      check=True).stdout
row = check["insert_row"](head, "shard-3", "tests/test_ems_v2_output_regen.py")
digest = hashlib.sha256(row).hexdigest()
copy = (SCRATCH / "64-02-manifest-row.bin").read_bytes()
print("HEAD", len(head), hashlib.sha256(head).hexdigest())
print("ROW ", len(row), digest)
print("EQUALS_64_02_COPY", row == copy)
if digest != WANT or row != copy:
    print("REFUSED: not the ruled bytes")
    sys.exit(1)
if sys.argv[1:] == ["write"]:
    target = ROOT / "tests/suite_shards.json"
    if target.read_bytes() != head:
        print("REFUSED: the tree manifest is not the HEAD bytes")
        sys.exit(1)
    target.write_bytes(row)
    print("WRITTEN", hashlib.sha256(target.read_bytes()).hexdigest())
```

## Deviations from Plan

1. **[Environment] Task 1 verify, regen.json reader.** The plan's one-liner embeds the `/c/...` form of
   `$SCRATCH` in a Python string literal, which Windows Python cannot open. That step alone was re-run with the
   Windows path, and its figures are recorded above. The code and the other verify steps are unaffected.
2. **[Environment] Modern Standby.** One module run (671.96 s) and one readings leg (TimeoutExpired) fell inside
   Kernel-Power 506/507 windows. Both were re-measured on an awake machine (39.14 s; leg GREEN). The standby
   outputs are kept in SCRATCH. These are timing artefacts, not results.
3. **Agent readings, not rulings** (recorded in frontmatter `decisions`):
   - HELPER_SOURCE_MODULES has 13 modules in total, not 14.
   - The resume producers rebuild the residue instead of calling resume's `_residue`, because `_residue` reads
     `PACKAGE_GOLDEN_PATH`, which 64-07 re-points.
4. **Generator and tests in one task's file.** Task 1 created the full module, tests included, and linted it
   without running pytest. Task 2 then ran pytest over it. Both tasks touch the same file, as the plan's
   `<files>` lists, and the module and the row land in the one commit C64-3 (R62-01 form). There is no
   separate Task 1 commit, because the plan names only C64-3.

No STOP condition arose:
- no edit outside the permitted paths;
- no red outside the carried F2;
- no value the code cannot produce;
- no CHECK64 problem.

## Known Stubs

None.

## Threat Flags

None. REGEN adds no network, src or schema surface. The child process runs under `install_network_block()`
(T-64-29), and `main` refuses in-repository directories (T-64-27).

## Self-Check: PASSED

- `tests/test_ems_v2_output_regen.py`: FOUND at C64-3 `1ba442ad05`.
- `tests/suite_shards.json`: FOUND, sha256 `f814d39c...8c1b` at `1ba442ad05`.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched by this plan.
