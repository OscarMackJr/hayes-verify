---
phase: 48-entry-seal-path
plan: 04
subsystem: run-service entry (VERIFY_PACKAGE_THEN_SEAL pre-check, D48-07 read gate)
tags: [gap-closure, CR48-01, WR48-01, WR48-02, WR48-03, WR48-04, HSEAL-03, HSEAL-04, CR43-09]
requires: [48-03]
provides:
  - "CR48-01 null-binding refusal in `_verify_inputs_refusal` (existing SVC_FIXTURE_MANIFEST_UNREADABLE, exit 35, run left open)"
  - "corrected `_run_opened`, `_verified_rebuild`, `_verify_inputs_refusal` and module R43-04 docstrings"
  - "three new tests in tests/test_run_service_retained_gaps.py"
  - "per-call and per-reference D48-07 read pins in tests/test_run_service_entry_gates.py"
affects: [Phase 51 gate packet (IN48-01..05 under R48-13; alias-reference open item)]
tech-stack:
  added: []
  patterns: ["R44-113 in-memory AST copy compiled into dict(vars(entry))", "anchored str.replace build scripts with a dry run"]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_retained_gaps.py
    - tests/test_run_service_entry_gates.py
decisions:
  - "None new. Executed R48-11 (Refuse 35 as a set mismatch) and R48-12 (all four warnings) as the plan states; R48-13 left IN48-01..05 untouched."
metrics:
  started: "2026-11-04T20:58 -0500 (src backup)"
  completed: "2026-11-04T21:35 -0500 (closing run end)"
  duration: "about 37 minutes"
  tasks: 3
  files: 3
requirements-completed: [HSEAL-03, HSEAL-04]
---

# Phase 48 Plan 04: CR48-01 null-binding refusal, WR48-01..04 Summary

A retained set supplied for a fixture-only run's VERIFY_PACKAGE_THEN_SEAL now refuses with the
existing SVC_FIXTURE_MANIFEST_UNREADABLE (exit 35) and leaves the run open, so the run no longer
burns FAILED beside its valid package. The docstrings stop claiming what the code does not do.
The `_verified_rebuild` target backstop and every entry read call and reader reference are each
pinned by a test that fails when they are removed or widened. It adds no new code, exit, seal
site or handler.

## Baselines

- `N0` = **268** (`git status --porcelain | wc -l`, first step). `P1` = **3fb6fdaed1** (the
  orchestrator's commit of this plan, on top of 22e71711b1 / 9ca6acd1e2).
- Interpreter binding (T-48-36): `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"`
  printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- S7: `sha256sum CLAUDE.md` = `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`,
  and both `CLAUDE.md` and `tests/demo3_run_request_draft.py` show ` M`, at start and at end.
- Backups (S3): `exec4804-run_service_entry.py.bak` sha256
  `9d69515aa42af65b57e145e64fefb3150744dff7c741103a695cb2d427d7bf62` (P1, 2089 lines);
  `exec4804-test_run_service_retained_gaps.py.bak`
  `e4ec814cf22e1dd706839da006945568babf16d3ba271c8d13215a2de694a50e`;
  `exec4804-test_run_service_entry_gates.py.bak`
  `d73ef2c6e59293842a44ef24fb5df48add511b7ac44e53f0a5507d11bd8801b7`.
- Rehearsal scripts present in the session scratchpad and unchanged: `plan48-01-rehearse.py`
  sha256 `63cd01bd0d1ae9d805b4a1a96e0b1d0b5348501a838407a66e7512b4ff6b0a77` (matches the plan);
  `cr48probe.py` `485fad40b2ff7fb505e5e7dea22053e4c12c652a6c85755766fd836d4f53a921` (matches).
  `plan48-04-reads.py` and `plan48-04-callers2.py` were the planner's files, used unmodified.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 (src: CR48-01 branch, WR48-01, WR48-02 docstrings) | `d37bf54570` | `M src/hayes_verify/run_service_entry.py` |
| 2 (CR48-01 named test, load-bearing leg, WR48-03 backstop test) | `a75701c2db` | `M tests/test_run_service_retained_gaps.py` |
| 3 (WR48-04 per-call and per-reference read pins) | `76fe6b1010` | `M tests/test_run_service_entry_gates.py` |

After each commit `git show --name-status --format= HEAD` listed exactly that file; the porcelain
count was 268 (= `N0`); `git diff --quiet -- pyproject.toml src schemas contracts .gitignore`
printed `EXIT=0`; the conftest / `tests/__init__.py` check printed `0`; and
`git diff --quiet HEAD -- .planning/STATE.md` printed `EXIT=0` before each commit.

## Task 1: rehearsal, CR48-01 branch, docstrings

### Rehearsal over P1 (`plan48-01-rehearse.py`, before any edit)

```
== src/hayes_verify/run_service_entry.py
   lines=2089 cr=0 tabs=0
r1 _existing_run: ['terminal.SVC_RESUME_AUTHORIZATION_REFUSED', 'terminal.SVC_RESUME_INPUT_CHANGED', 'terminal.SVC_RESUME_AUTHORIZATION_REFUSED', 'None', None, None]
r1 _run_opened: ['code', 'terminal.SVC_RESUME_AUTHORIZATION_REFUSED', 'terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN', 'terminal.SVC_FIXTURE_ASSEMBLY_REFUSED', 'terminal.SVC_RUN_RAISED_UNEXPECTEDLY', 'terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN', 'terminal.SVC_PACKAGE_PUBLISH_REFUSED', 'None']
r1 total: 14
r2 handler_profile: {'exception': 4, 'base': 0, 'bare': 0}
r3 exit values: (0, 30, 31, 32, 33, 34, 35, 36)
r4 except Exception: {'module': 4, '_run_opened': 1, 'run': 0, '_verified_rebuild': 1, 'main': 1}
r5 coded seals in Exception-try bodies: []
r6 max line length: 100
r7 compiles: True
r8 discovery hits: []
r8 outcome hits: []
```

Every figure equals § Pre-registered ground truth.

### Read calls over P1 (`plan48-04-reads.py`)

```
owners (current gate): ['_bound_files_pinned', '_expected_package_corpus', '_read_json_file', '_read_pinned_bytes']
gate keys: ['_bound_files_pinned', '_expected_package_corpus', '_read_json_file', '_read_pinned_bytes']
_expected_package_corpus: count 1
    (directory / retained.INDEX_NAME).read_bytes()
_bound_files_pinned: count 1
    (Path(repository_root) / relative).read_bytes()
_read_pinned_bytes: count 1
    (Path(repository_root) / PINNED_APPLICABILITY_RELATIVE_PATH).read_bytes()
_read_json_file: count 1
    Path(path).read_bytes()
plant: owner-granular gate still equal: True
plant: _expected_package_corpus calls: ['(directory / retained.INDEX_NAME).read_bytes()', "(directory / retained.MATERIALISED_DIRNAME / 'manifest.json').read_bytes()"]
```

### Reader references over P1 (`plan48-04-callers2.py`)

```
_BOUND_FILE_CHECKS: 1
    ('name', '_bound_files_pinned')
_RUN_BOUND_FILE_CHECKS: 1
    ('name', '_bound_files_pinned')
_verified_rebuild: 1
    ('globals', "globals()['_expected_package_corpus'](manifest, retained_set_directory)")
replay: 1
    ('globals', "globals()['_expected_package_corpus'](manifest, retained_set_directory)")
main: 3
    ('call', "_read_json_file(parsed['request'])")
    ('call', "_read_json_file(parsed['authorization'])")
    ('call', "_read_pinned_bytes(parsed['repository_root'])")
plant 4 differs: True main count: 4
```

### The copy (`exec4804-build-copy.py` -> `plan48-04-entry.py`)

Dry run: E1, E2+E3, E4, E5 and E6 each applied once to an anchor asserted to occur exactly once;
2098 lines, sha256 `08e8454241547239dad42717cb3a6cd7a40bb7ce9f330e2ce63dc8ab7a88a37e`; no line over
100 columns, no CR, no tab. Over the copy, `plan48-01-rehearse.py` printed every r1-r8 line
byte-identical to P1 except the header (`lines=2098`): r1 14 (`_existing_run` 6), r2
`{'exception': 4, 'base': 0, 'bare': 0}`, r3 eight exits, r4 module 4, r5 `[]`, r6 100, r7 True,
r8 `[]`/`[]`. `plan48-04-reads.py` and `plan48-04-callers2.py` output over the copy was
byte-identical to P1's (`diff` empty).

E2 and E3 were applied as one anchored replacement, because both edit the same docstring paragraph
and the 35 list had to be reflowed with the E3 sentence; the wording is the plan's.

Before each edit, `grep -rlF` over `tests/` for a 30-character substring of every replaced or
reflowed sentence (12 substrings: "the helpers it calls do not raise", "a None here means a
manifest-bound", "retained re-check below stays as", "caught in three places only: this",
"retained set omitted, other or mismatched", "An interrupt outside \`Exception\` is", and six more
reflowed line fragments) found no file.

### Behaviour rehearsal

Over the copy (`exec4804-repro-after.py`, the reviewer's flow, with `_verify_inputs_refusal` rebound
for the one call to the copy's function compiled into `dict(vars(entry))`):

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
pre-check refusal: SVC_FIXTURE_MANIFEST_UNREADABLE
envelope: {'journal_entry': None, 'package_sha256': None, 'reason_code': 'SVC_FIXTURE_MANIFEST_UNREADABLE', 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', 'run_id': None, 'submission': None, 'terminal_record_sha256': None, 'terminal_state': None}
terminal_state: None run_id: None
exit: 35
package is golden: True
names tail: ['0005-ACQUIRING.json', '0006-EVALUATING.json']
next without the set: SEALED None 0
after: names tail: ['0006-EVALUATING.json', '0007-SEALED.json'] package golden: True
```

HEAD baseline (`review48-repro1.py`, unmodified, P1 code):

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
pre-check refusal: None
envelope: {'journal_entry': None, 'package_sha256': None, 'reason_code': 'SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION', 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', 'run_id': 'SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09', 'submission': 'RUN_OPENED', 'terminal_record_sha256': '8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12', 'terminal_state': 'FAILED'}
exit: 31
package is golden: True
names tail: ['0006-EVALUATING.json', '0007-FAILED.json']
next with the bound inputs: {'journal_entry': None, 'package_sha256': None, 'reason_code': 'STORE_LOG_NOT_INTACT', 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', 'run_id': 'SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09', 'submission': 'RUN_EXISTS', 'terminal_record_sha256': None, 'terminal_state': None} 33
```

### Predicted vs observed red set of the src commit

- Predicted (`plan48-04-predicted.txt`, written before the commit, sha256
  `97c5e050969180e96619aa80a2c7d938c4f9111feaaee41df4097b1d80840f3a`): **empty**; expected
  `1374 passed`, 0 failed, 0 errors.
- Observed (`r48-04-red.txt`, every `tests/test_run_service_*.py`, background):
  **`1374 passed in 593.67s (0:09:53)`**; 0 `FAILED`/`ERROR` lines; 1374 `PASSED` lines. The
  failing set equals the prediction (empty).

### Acceptance criteria (Task 1)

- Rehearsals ran before the edit and are quoted above; after the edit, over the repository file
  (sha256 `08e84542...a88a37e`, equal to the copy) and again at the end over HEAD, r1-r8 equal P1
  (diff of all lines but the header empty); `plan48-04-reads.py` prints the four P1 call texts.
  **Met.**
- Behaviour rehearsal: 35 / run open / then SEALED 0 over the copy; HEAD baseline FAILED 31 / then
  33. **Met.**
- `grep -c 'retained_set_sha256") is None and retained_set_directory is not None'` -> `1`;
  `grep -c "four places only"` -> `1`; `grep -c "three places only"` -> `0`;
  `grep -c "helpers it calls do not raise"` -> `0`. **Met.**
- SVC_ name-set check against `git show P1:...` (written to `exec4804-p1-entry.py`): `True 6 6`,
  `EXIT=0`, after the src commit and again at the end. **Met.**
- `ruff check src/hayes_verify/run_service_entry.py`: `All checks passed!`.
  `git show --name-status --format= HEAD`: `M	src/hayes_verify/run_service_entry.py`. **Met.**
- `r48-04-red.txt` ends in a final summary line; failing node ids equal the prediction (none).
  **Met.**
- S5 porcelain 268 = `N0`; S7 holds. **Met.**

## Task 2: CR48-01 named test, load-bearing leg, WR48-03 backstop

Edited through `exec4804-build-t2.py` (anchored replacements, dry run first), then three of the new
literal lines were changed by hand to the formatter's quote style, because the P1 file was
`ruff format`-clean (`1 file already formatted`) and stays so.

New, module level, under "CR48-01 (R48-11) and WR48-03 (R48-12)": `CR48_01_BRANCH`,
`REBUILD_TARGET_RECHECK` (both copied from the committed src text) and `_entry_function_without`
(the `_r44_113_helper_without` pattern, generalised by function name). Tests:
`test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open` (Test A, `run` and
`main`), `test_the_null_binding_set_refusal_is_load_bearing` (Test B, armed / in-memory copy without
the branch / restored), `test_the_rebuild_target_backstop_is_load_bearing` (Test C, pre-check only
/ backstop removed / restored). Module docstring: one new bullet, and "Seven" -> "Nine".

### RED observations (in memory, `exec4804_red_legs.py`, loaded with `-p exec4804_red_legs`)

The first attempt of the plugin imported the test module in `pytest_configure`, before collection
put `tests/` on the path, and the run ended `INTERNALERROR> ModuleNotFoundError: No module named
'test_run_service_retained_gaps'` (exit 3). That is not a RED and is not counted; the plugin was
rewritten to rebind in `pytest_runtest_setup` from `item.module` and restore in
`pytest_runtest_teardown`.

RED A (`EXEC4804_RED=A`: `_verify_inputs_refusal` replaced by `_entry_function_without(
"_verify_inputs_refusal", CR48_01_BRANCH)`), node
`tests/test_run_service_retained_gaps.py::test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open`:

```
EXEC4804_RED=A: entry._verify_inputs_refusal replaced by the in-memory copy <function _verify_inputs_refusal at 0x0000014D24779A80>
>       assert envelope["reason_code"] == code, envelope
E       AssertionError: {'journal_entry': None, 'package_sha256': None, 'reason_code': 'SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION', 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', ...}
E       assert 'SVC_RUN_INTE...R_CONSUMPTION' == 'SVC_FIXTURE_...ST_UNREADABLE'
E         - SVC_FIXTURE_MANIFEST_UNREADABLE
E         + SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION
tests\test_run_service_resume.py:457: AssertionError
1 failed in 0.86s
```

RED C (`EXEC4804_RED=C`: `_verified_rebuild` replaced by `_entry_function_without(
"_verified_rebuild", REBUILD_TARGET_RECHECK)`), node
`tests/test_run_service_retained_gaps.py::test_the_rebuild_target_backstop_is_load_bearing`:

```
EXEC4804_RED=C: entry._verified_rebuild replaced by the in-memory copy <function _verified_rebuild at 0x000002D9CF4E0CC0>
>       assert interrupted["terminal_state"] == "FAILED", interrupted
E       AssertionError: {'journal_entry': None, 'package_sha256': '89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6', 'reason_code': None, 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', ...}
E       assert 'SEALED' == 'FAILED'
E         - FAILED
E         + SEALED
tests\test_run_service_retained_gaps.py:690: AssertionError
1 failed in 0.75s
```

Both fail for their own reason against the armed assertion. No file was disarmed on disk.

### Acceptance criteria (Task 2)

- `r48-04-t2.txt`: **`17 passed in 19.31s`** (14 at P1 + 3); PASSED lines for all three new node
  ids. **Met.**
- Both RED observations seen and quoted above. **Met.**
- `exec4804-removed-lines.py 3fb6fdaed1 WORKTREE tests/test_run_service_retained_gaps.py`:
  `removed 3, added 212`; the three are the "Seven" docstring line, the `test_run_service_entry`
  import line and the `test_run_service_resume` import line; `removed assertion lines: 0`. **Met.**
- `grep -c "def test_the_rebuild_target_recheck_is_load_bearing"` -> `1`. **Met.**
- `exec4804-defs-identical.py 3fb6fdaed1 tests/test_run_service_retained_gaps.py`: all 22 P1
  top-level defs `identical`; added 4 (`_entry_function_without` and the three tests);
  `ALL IDENTICAL`, exit 0. **Met.**
- `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`; LF, no
  tab, max line 100, ASCII. Line-length regression test after the commit: **`8 passed in 2.66s`**.
  **Met.**
- `git show --name-status --format= HEAD`: `M	tests/test_run_service_retained_gaps.py`; porcelain
  268; S7 holds. **Met.**
- No `with ... as monkeypatch:` in the file (`grep -c` -> `0`).

## Task 3: WR48-04 per-call and per-reference read pins

Edited through `exec4804-build-t3.py` (anchored replacements, dry run first). Added in the D48-07
section: `_READ_BYTES`, `ENTRY_READ_CALLS`, `_CORPUS_CALL` (a shared string for the two
`globals()` rows), `ENTRY_READER_REFERENCES`, `entry_read_calls`, `_reference_owner` (the owner
rule of the reference definition, split out of `entry_reader_references`), and
`entry_reader_references`. The two D48-07 tests got the five docstring-test assertions and plants
3 and 4, after their existing assertions. The section comment now says the gate pins each read call
per owner and each reference to a reader per referring owner. The build script asserted the file's
count of literal read tokens did not change (`read tokens before [0, 14] after [0, 14]`).

### Scratch confirmation of the pinned rows, and RED evidence (`exec4804_red_legs_t3.py`)

Over the committed entry file (output identical over the draft and the installed gates file):

```
entry_read_calls:
    _expected_package_corpus: (('read_bytes', 'directory / retained.INDEX_NAME'),)
    _bound_files_pinned: (('read_bytes', 'Path(repository_root) / relative'),)
    _read_pinned_bytes: (('read_bytes', 'Path(repository_root) / PINNED_APPLICABILITY_RELATIVE_PATH'),)
    _read_json_file: (('read_bytes', 'Path(path)'),)
equals ENTRY_READ_CALLS: True
entry_reader_references:
    _BOUND_FILE_CHECKS: (('name', '_bound_files_pinned'),)
    _RUN_BOUND_FILE_CHECKS: (('name', '_bound_files_pinned'),)
    _verified_rebuild: (('globals', "globals()['_expected_package_corpus'](manifest, retained_set_directory)"),)
    replay: (('globals', "globals()['_expected_package_corpus'](manifest, retained_set_directory)"),)
    main: (('call', "_read_json_file(parsed['request'])"), ('call', "_read_json_file(parsed['authorization'])"), ('call', "_read_pinned_bytes(parsed['repository_root'])"))
equals ENTRY_READER_REFERENCES: True
== unplanted
    PASS  pre: entry_read_sites == set(ENTRY_READ_SITES)
    PASS  pre: 'retained.INDEX_NAME' in the corpus phrase
    PASS  pre: _missing_read_phrases == []
    PASS  new: set(ENTRY_READ_CALLS) == set(ENTRY_READ_SITES)
    PASS  new: per-owner read-call counts all 1
    PASS  new: entry_read_calls == ENTRY_READ_CALLS
    PASS  new: per-owner reference counts
    PASS  new: entry_reader_references == ENTRY_READER_REFERENCES
== plant 3
    PASS  pre: entry_read_sites == set(ENTRY_READ_SITES)
    PASS  pre: 'retained.INDEX_NAME' in the corpus phrase
    PASS  pre: _missing_read_phrases == []
    PASS  new: set(ENTRY_READ_CALLS) == set(ENTRY_READ_SITES)
    FAIL  new: per-owner read-call counts all 1
    FAIL  new: entry_read_calls == ENTRY_READ_CALLS
    PASS  new: per-owner reference counts
    PASS  new: entry_reader_references == ENTRY_READER_REFERENCES
    _expected_package_corpus calls: (('read_bytes', 'directory / retained.INDEX_NAME'), ('read_bytes', "directory / retained.MATERIALISED_DIRNAME / 'manifest.json'"))
== plant 4
    PASS  pre: entry_read_sites == set(ENTRY_READ_SITES)
    PASS  pre: 'retained.INDEX_NAME' in the corpus phrase
    PASS  pre: _missing_read_phrases == []
    PASS  new: set(ENTRY_READ_CALLS) == set(ENTRY_READ_SITES)
    PASS  new: per-owner read-call counts all 1
    PASS  new: entry_read_calls == ENTRY_READ_CALLS
    FAIL  new: per-owner reference counts
    FAIL  new: entry_reader_references == ENTRY_READER_REFERENCES
    main references: (('call', "_read_json_file(parsed['request'])"), ('call', "_read_json_file(parsed['authorization'])"), ('call', "_read_json_file(parsed['now'])"), ('call', "_read_pinned_bytes(parsed['repository_root'])"))
```

Over plant 3, every pre-WR48-04 assertion passes and `entry_read_calls == ENTRY_READ_CALLS` fails
on the extra pair in `_expected_package_corpus` (with its per-owner count). Over plant 4, every
other assertion passes and `entry_reader_references == ENTRY_READER_REFERENCES` fails on the fourth
`main` entry (with its per-owner count). Every pinned row equals § Pre-registered ground truth.

### Acceptance criteria (Task 3)

- `r48-04-t3.txt`: **`18 passed in 1.85s`**; 18 items, the same as P1 (18 `def test_`, no item
  added). **Met.**
- RED observation quoted above. **Met.**
- `grep -v '^#' tests/test_run_service_entry_gates.py | grep -c "ENTRY_READ_CALLS"` -> `5` (at least
  3). `exec4804-removed-lines.py 3fb6fdaed1 WORKTREE ...`: `removed 1, added 155`, the one line is
  the D48-07 section comment; `removed assertion lines: 0`. **Met.**
- `exec4804-defs-identical.py 3fb6fdaed1 tests/test_run_service_entry_gates.py --except
  test_the_module_docstring_names_every_file_the_entry_reads test_the_read_list_gate_is_load_bearing`:
  35 `identical`, 2 `EXCEPTED`, added 3 (`entry_read_calls`, `_reference_owner`,
  `entry_reader_references`), `ALL IDENTICAL`, exit 0. **Met.**
- Closing run: see below.
- `git diff --quiet 9ca6acd1e2 HEAD -- tests/test_run_service_crash_matrix.py; echo EXIT=$?` ->
  `EXIT=0`. **Met.**
- `git diff --quiet 9ca6acd1e2 HEAD -- schemas docs pyproject.toml .gitignore tests/suite_shards.json
  tests/suite_estimates.json tests/test_run_service_resume.py tests/test_run_service_ledger.py; echo
  EXIT=$?` -> `EXIT=0`. **Met.**
- Shard-6 AST floor (`exec4802-floor.py`): `shard-6: ast_floor=1630 recorded=1735 headroom=105`.
  Line-length regression test after the commit: **`8 passed in 2.68s`**. **Met.**
- `git show --name-status --format= HEAD`: `M	tests/test_run_service_entry_gates.py`; porcelain
  268; S7 holds. **Met.**
- `ruff check`: `All checks passed!`. LF, no tab, max line 100, ASCII. (`ruff format --check` would
  reformat this file at P1 already, line 636, so formatting is not this file's contract; nothing
  was reformatted.)

## Closing run (D48-08 shape)

Process check `0`, then one background run of every `tests/test_run_service_*.py` plus
`tests/test_v6_closing_packet.py` and `tests/test_v6_closing_gate.py`, `-rA`, output
`r48-04-all.txt`:

**`1490 passed in 905.75s (0:15:05)`** (registered: 1490 = 1487 + 3); 0 `FAILED`/`ERROR` lines;
1490 `PASSED` lines. Its `-rA` list includes, each `PASSED`:

- the six `tests/test_run_service_pins.py` tests
  (`test_the_pinned_set_is_enumerated_by_glob_and_is_not_vacuous`,
  `test_every_pinned_file_has_its_blob_at_the_v6_opening_commit`,
  `test_the_glob_set_equals_the_set_at_the_v6_opening_commit`, `test_a_planted_drift_is_reported`,
  `test_the_opening_commit_is_an_ancestor_of_head`,
  `test_the_pin_file_holds_no_literal_blob_list_and_spawns_no_process`) (T-48-39);
- `tests/test_run_service_crash_matrix.py::test_every_seal_call_site_is_pinned_and_named` and
  `tests/test_run_service_entry_gates.py::test_the_entry_catches_exception_once_and_never_base_exception`
  (T-48-34), and `tests/test_run_service_ledger.py::test_the_shared_tail_keeps_one_exception_handler`;
- `tests/test_run_service_resume.py::test_a_durable_package_is_verified_by_rebuilding_and_sealed`
  and `tests/test_run_service_retained_recovery.py::test_a_retained_run_rebuilds_through_the_uncounted_seam`
  (T-48-31; both also passed in `r48-04-red.txt`).

Plan § verification, after Task 3: r1-r8 over HEAD equal P1 (14 sites, `_existing_run` 6,
exception 4, 8 exits, module 4); no new `SVC_` name (`True 6 6`, `EXIT=0`); the crash matrix is
byte-unchanged since `9ca6acd1e2` (`EXIT=0`); the shard-6 AST floor is 1630; the porcelain count
is 268 = `N0`; the CLAUDE.md sha256 and both ` M` lines are unchanged.

### Every test-run summary line

| Run | File | Final summary line |
|-----|------|--------------------|
| Task 1 red set (all run-service files) | `r48-04-red.txt` | `1374 passed in 593.67s (0:09:53)` |
| Task 2 file | `r48-04-t2.txt` | `17 passed in 19.31s` |
| RED A plugin, first attempt (not a RED) | `exec4804-red-A.txt` (overwritten by the re-run) | `INTERNALERROR> ModuleNotFoundError` (exit 3) |
| RED A (in memory) | `exec4804-red-A.txt` | `1 failed in 0.86s` |
| RED C (in memory) | `exec4804-red-C.txt` | `1 failed in 0.75s` |
| Line-length after Task 2 | `exec4804-lint-t2.txt` | `8 passed in 2.66s` |
| Task 3 file | `r48-04-t3.txt` | `18 passed in 1.85s` |
| Line-length after Task 3 | `exec4804-lint-t3.txt` | `8 passed in 2.68s` |
| Closing run | `r48-04-all.txt` | `1490 passed in 905.75s (0:15:05)` |

Every run was preceded by the process check printing `0`, ran alone, used
`-p tests.aa4_suite_netblock` with no base-temp override, and was judged from its file's final
summary line.

## Items added

3 collected items, all in `tests/test_run_service_retained_gaps.py`: the CR48-01 named test, the
CR48-01 load-bearing test and the WR48-03 backstop test. Task 3 added none. Shard-6 AST floor
1627 -> **1630** (recorded 1735, headroom 105). Run-service set 1374 -> 1377; closing run 1487 ->
1490.

## Figures that differed

None. Every rehearsal figure, read-call text, reference row, red set, item count and floor equals
the plan's pre-registered value.

## Deviations from Plan

1. **[Task 1] Repository file installed with `cp`, not the Write tool.** The plan says to write the
   repository file from the rehearsed copy with the Write tool and confirm its sha256. A byte copy
   was used for the 96 KB file, and its sha256 (`08e84542...a88a37e`) was confirmed equal to the
   copy's. Same result, fewer ways to alter bytes.
2. **[Task 1] E2 and E3 as one anchored replacement** (same docstring paragraph; see above).
3. **[Task 1] The SVC_ name-set check wrote the P1 file to `exec4804-p1-entry.py`**, not
   `p1-entry.py`, so as not to overwrite another agent's scratch file.
4. **[Task 1] Running the unmodified `review48-repro1.py`** created one new temp directory
   `review48-6anyx4rj` in the scratchpad (its `mkdtemp` prefix). It overwrote nothing.
5. **[Task 2] Three new literal lines changed by hand to single-quoted form**, after the build
   script, to keep the file `ruff format`-clean as it was at P1. Strings unchanged in value.
6. **[Task 2] First RED-plugin attempt was an INTERNALERROR** (an import before collection), not a
   RED. It was rewritten and re-run; only the re-run's failures are reported as RED.
7. **[Task 3] Helper `_reference_owner` and constants `_READ_BYTES` / `_CORPUS_CALL`** are support
   code for the authorized `ENTRY_READ_CALLS` / `entry_read_calls` / `ENTRY_READER_REFERENCES` /
   `entry_reader_references`. They add no assertion, count, code or exit.

No assertion, count, code, exit or seal-site change beyond the authorized set. No IN48 fix.

## Open item for the Phase 51 gate: alias references escape the reference map

Known and accepted by the orchestrator (the checker's round-2 warning), not fixed here.
`entry_reader_references` sees a reader only when it is called by its bare name, called through a
subscript by its name (such as `globals()["..."]`), or named as a string constant. An alias escapes:
`_r = _read_json_file; _r(...)` is a bare `Name` reference that is not a call (not counted), and
`_r(...)` calls a name that is not a reader; `_r = globals()['_read_json_file']` names the reader
only as a subscript slice, which is skipped. Either would let a new read through a reader pass the
WR48-04 caller pin. It is the same class as IN48-04 (the coded-seal placement rule is lexical) and
T-42-52. The helper's docstring states the limit ("An alias bound to a reader and then called is not
seen"). Carry to the Phase 51 packet beside IN48-01..05.

## Orchestrator note: seal-path record

`48-SEAL-PATH-RECORD.md` was not edited by this plan. Its D44-14 statement for this input (a
retained set supplied for a fixture-only run's VERIFY: "no run ends FAILED beside a valid package",
and "the text and the code agree") was false at `9ca6acd1e2`: the reviewer's reproduction, re-run
here at P1, sealed FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` (exit 31) beside the golden package
and then answered `STORE_LOG_NOT_INTACT` (exit 33). It is true again after Task 1's commit
`d37bf54570`: `test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open` (Test
A, commit `a75701c2db`) shows the same input refused 35 with the run left open and sealed SEALED by
the next invocation without the set, through `run` and through `main`. IN48-01 is carried under
R48-13 and is not claimed closed.

## Known Stubs

None.

## Threat Flags

None. No new network endpoint, auth path, file access or schema change: the src change adds one
`return` of an existing code and docstring text, and the read pins (WR48-04) confirm no read call
was added.

## TDD Gate Compliance

Tasks 2 and 3 are `tdd="true"`, but the plan orders the src fix (Task 1) first, so their tests were
green when written. The RED evidence for both is the in-memory evidence the plan asks for (S9),
quoted above, not a `test(...)`-before-`feat(...)` commit pair.

## Self-Check: PASSED

- Files: `src/hayes_verify/run_service_entry.py`, `tests/test_run_service_retained_gaps.py`,
  `tests/test_run_service_entry_gates.py` exist and are committed; this SUMMARY exists and is
  uncommitted (the orchestrator commits it).
- Commits `d37bf54570`, `a75701c2db`, `76fe6b1010` are on `planning/aa4-d8-milestone` above
  `3fb6fdaed1`, each touching exactly its one file.
- Final porcelain count with this SUMMARY uncommitted: 269 (= `N0` + this one file); 268 before it
  was written.
