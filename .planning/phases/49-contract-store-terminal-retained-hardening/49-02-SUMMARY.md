---
phase: 49-contract-store-terminal-retained-hardening
plan: 02
subsystem: run-service store
tags: [D49-03, D49-04, D49-05, HSTO-01, HSTO-02, R49-01-F1, T-43-64, R2-IN42-02, W2]
requires: [49-01]
provides:
  - "publish_package refuses STORE_RECORD_EXISTS once a run holds terminal.json (no new code)"
  - "_manifest_bytes splits absent (STORE_RUN_ABSENT) from a non-file manifest (STORE_LOG_NOT_INTACT)"
  - "read_journal documented as the operator and test read side, with no service consumer"
affects: [tests/test_run_service_resume.py (_unmatched set-up only, F1)]
tech-stack:
  added: []
  patterns: ["in-memory load-bearing legs via pytest.MonkeyPatch() undone in finally"]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_store.py
    - tests/test_run_service_resume.py
    - tests/test_run_service_store_sealed.py
    - tests/test_run_service_store_records.py
    - tests/test_run_service_store_journal.py
decisions: []
metrics:
  completed: 2026-11-05
  tasks: 3
  files: 5
requirements-completed: [HSTO-01, HSTO-02]
---

# Phase 49 Plan 02: Store hardening Summary

`publish_package` into a run that already holds `terminal.json` is now refused with the existing
`STORE_RECORD_EXISTS`. The check sits after `_run_directory`, `_require_link_free` and
`_manifest_bytes`, so a malformed id still raises `ValueError` and an absent run still answers
`STORE_RUN_ABSENT`. A directory at `manifest.json` now answers `STORE_LOG_NOT_INTACT` from all five
readers. An absent manifest still answers `STORE_RUN_ABSENT`. `read_journal` is documented as the
operator and test read side. F1 is made as a set-up-only change, and its store tree is
byte-identical to the original set-up's.

**No stop occurred.** Every measured figure equals 49-PREREGISTRATION.md § C and this plan's
pre-registered figures, and the observed red set equals the predicted one. F-items made: F1 only
(R49-01), set-up only. No assertion was changed and no test was renamed. No assertion, count or code
change was made outside D49-03, D49-04 and D49-05.

## Baseline

- `P0` = `f7dbbf4900`, equal to the dispatch.
- `N0` = `268` (`git status --porcelain | wc -l`), equal to the dispatch. Venv python processes
  before start: `0`.
- `hayes_verify` resolves to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. This is
  asserted by `p49-02-measure.py` (T-1-28).
- The store backup `$SP/run_service_store.py.bak` has sha256
  `493519122f4157261e14776553fd11dc47ea3d41788e99f6144ce3cdc970ef6f`. The test-file backups are:
  - resume `4d467cef...a777`
  - sealed `6ee362fa...bcbc`
  - records `e4fd945a...df71`
  - journal `0e745179...738e`

  Each backup equals the file at its P0 state.

`$SP` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f94c4009-e147-462f-8f4a-cafd953e9b5c\scratchpad\49-02`.

## Commits

| Task | Commit | Message | `git show --name-status --format= HEAD` |
|---|---|---|---|
| 1 | `efe8c02366` | fix(49-02): refuse a package into a terminal run, split a non-file manifest from an absent run, document read_journal (D49-03, D49-04, D49-05) | `M src/hayes_verify/run_service_store.py` |
| 2 | `31470e36ff` | test(49-02): refuse a package into a terminal run, reorder the unmatched set-up (D49-03, HSTO-01, F1) | `M tests/test_run_service_resume.py`, `M tests/test_run_service_store_sealed.py` |
| 3 | `4c0af0dcce` | test(49-02): a non-file manifest is not intact, read_journal round-trips a refusal (D49-04, D49-05, HSTO-02) | `M tests/test_run_service_store_journal.py`, `M tests/test_run_service_store_records.py` |

These checks held after each of the three commits:
- the porcelain count was `268`;
- `git diff --quiet HEAD -- .planning/STATE.md` gave `STATE_EXIT=0` before each commit;
- template rule 9: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave
  `EXIT=0`, and the `ls conftest.py tests/conftest.py tests/__init__.py | grep -vc "No such file"`
  check printed `0`;
- S7: `sha256sum CLAUDE.md` printed `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`,
  and both `CLAUDE.md` and `tests/demo3_run_request_draft.py` showed ` M`.

Neither S7 file was ever staged.

`git diff --stat P0 HEAD` shows 5 files, 228 insertions and 6 deletions:
- all 6 deletions are the replaced lines in `src/` (2 one-line docstrings, the old `is_file`
  guard, and the `_publish_run_file` docstring line) and in `_unmatched`;
- `git diff -U0 P0 HEAD -- <sealed, records, journal> | grep -c '^-[^-]'` printed `0`.

## Task 1: measurements and store edits

**`$SP/p49-02-before.txt`** (at P0, exit 0, PROBLEMS 0):

```
OK  m1 store is LF only: measured=False expected=False
m1 line count = 881
m1 line 167 = '    return Path(_strip_extended_prefix(os.path.realpath(path)))'
m1 line 200 = '    return (Path(store_root).absolute(), _normalised(Path(store_root)))'
m1 line 317 = '        candidate = Path(store_root).absolute()'
OK  m1 line count (pre-edit, 881): measured=881 expected=881
OK  m1 pinned line 167 / 200 / 317 (each equal to its literal)
OK  hayes_verify resolves under this repo's src
m2 file consumed/RSA-PHASE41-TEST-01.json f84d5f476793257f39ba7a1f2dc75999136916d881f902a37f324cf345dc55c0
m2 file runs/SVC-fce1...3a09/events/0001-RECEIVED.json cb7188cff093bc93e743c9fd851853dd401b1190bdde0de2072cb76915683c17
m2 file runs/SVC-fce1...3a09/events/0002-VALIDATED.json 5801c1a3c6a8f91bb202af21c6e4b3c76b8293a36a3f418f2fbec3c87808470c
m2 file runs/SVC-fce1...3a09/events/0003-AUTHORIZED.json 4d8f348c32406732770df4e94649455b452260f725b9228146fc6b1f7c391d24
m2 file runs/SVC-fce1...3a09/events/0004-CONSUMED.json 3307da180b15c344a4dffc6d42a24fa6b863d9a5eec197c27f908e13df0449da
m2 file runs/SVC-fce1...3a09/events/0005-ACQUIRING.json df25e80a42e6274fb7d4e29ef10eb679d0acf75637717bf61ddf42ed0acac435
m2 file runs/SVC-fce1...3a09/events/0006-EVALUATING.json cff9282e6264a6b70691d88f9539bc215a07439cef348f347ee4764ae0480d37
m2 file runs/SVC-fce1...3a09/manifest.json 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57
m2 file runs/SVC-fce1...3a09/package.json 7fdb4fcb969d2b3a61636da5434a1d013feb3f2b47705b37158fc3651cef8d77
m2 file runs/SVC-fce1...3a09/terminal.json 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb
m2 run id = SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09
m2 file count = 10
m2 tree digest = 5cebe190ac86ea18aa8d2dfc479ff27112e163da1ba3d4170652367c8cb0026d
PROBLEMS 0: []
```

The run id is abbreviated here only. The file holds the full id. `terminal.json` equals the
resume file's `TERMINAL_SHA256`.

**Edits** (Edit tool, LF, at line 318 or later, module docstring untouched, no import added):
- **D49-04, `_manifest_bytes`.** It now checks `os.path.lexists` first (STORE_RUN_ABSENT), then
  `is_file()` (STORE_LOG_NOT_INTACT), then reads. The `except OSError` is unchanged and
  `_write_manifest` is not touched.
- **D49-03, `_terminal_record_present`.** A new helper, defined directly above `_publish_run_file`.
- **D49-03, `_publish_run_file`.** The package-only refusal is placed after `_manifest_bytes`. The
  docstring gains the two race sentences.
- **D49-05, `read_journal`.** The docstring gains the read-side sentence.

Edit sites at HEAD `4c0af0dcce`:

| Item | file:line |
|---|---|
| `_manifest_bytes` docstring (absent / not a file) | `src/hayes_verify/run_service_store.py:454-455` |
| `os.path.lexists(manifest_path)` | `src/hayes_verify/run_service_store.py:458` |
| `read_journal` read-side sentence | `src/hayes_verify/run_service_store.py:638-639` |
| `_terminal_record_present` definition | `src/hayes_verify/run_service_store.py:647` |
| `_publish_run_file` race sentences (T-49-04) | `src/hayes_verify/run_service_store.py:657-660` (the "residual race" clause at `:659`) |
| the package-into-terminal check | `src/hayes_verify/run_service_store.py:670` |

**Checks:**
- S11 pin grep: 5 substrings of 30 or more characters were taken from the three replaced
  docstrings. Each had 0 hits in `tests/`.
- `--lines-only` after the edit: PROBLEMS 0. `sed -n '167p;200p;317p'` prints the three pre-edit
  lines unchanged.
- The `git diff -U0 P0 HEAD` hunks start at old lines 452, 454, 455, 630, 636, 640 and 648. None
  starts before 318.
- `grep -c "_terminal_record_present"` printed `2`, and `grep -c "os.path.lexists(manifest_path)"`
  printed `1`.
- `ruff check` reported `All checks passed!`.
- The file is now 904 lines, ASCII, LF, with 0 tabs and 0 lines over 100 columns.
- `test_no_sealed_file_function_reaches_the_manifest_writer` forbids the name `os` inside
  `_publish_run_file`. The bare-name helper keeps `os` out of that function, and the test PASSED.

**(D) Red set.** The predicted set was the three F1 functions. The observed set, `$SP/r49-02-red.txt`,
final line `3 failed, 1384 passed in 747.98s (0:12:27)`:

```
FAILED tests/test_run_service_resume.py::test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished
FAILED tests/test_run_service_resume.py::test_the_finish_digest_check_is_load_bearing
FAILED tests/test_run_service_resume.py::test_finishable_equals_the_post_append_seal_intact
```

Each fails at `tests\test_run_service_resume.py:1287: in _unmatched` with
`StoreRefusedError: STORE_RECORD_EXISTS: SVC-fce1...3a09`. In the same run,
`test_a_sealed_file_needs_an_opened_run` and `test_the_entry_closure_reads_no_environment_variable`
are both PASSED. The observed set equals the predicted set.

S8 after Task 1: `tests/test_lint_line_length_regression.py`, `8 passed in 2.84s` (`$SP/r49-02-t1-lint.txt`).

## Task 2: F1 and HSTO-01

**F1 diff** (`git diff -U0 P0 HEAD -- tests/test_run_service_resume.py`). Every hunk is inside
`_unmatched`, and no assertion line changed (`grep -c '^[-+].*assert'` printed `0`):

```
@@ -1277 +1277,3 @@ def _unmatched(tmp_path: Path) -> tuple[Path, Path, str]:
-    event, and a `package.json` holding other bytes."""
+    event, and a `package.json` holding other bytes. The package is published first and the
+    record `_residue` would write second, since a package into a terminal run is refused (D49-03,
+    R49-01 F1); the store tree is the same."""
@@ -1285 +1287 @@
-        terminal_state="SEALED",
+        terminal_state=None,
@@ -1289,0 +1292,19 @@
+    manifest_bytes, _events = store.read_run(
+        run_id=run_id, store_root=store_root, repository_root=repository_root
+    )
+    record = terminal.terminal_record_for(
+        manifest=json.loads(manifest_bytes),
+        manifest_sha256=hashlib.sha256(manifest_bytes).hexdigest(),
+        terminal_state="SEALED",
+        stopped_at=None,
+        reason_code=None,
+        cause_code=None,
+        package=json.loads(PACKAGE_GOLDEN_PATH.read_bytes()),
+        sealed_at_utc=NOW,
+    )
+    store.publish_terminal_record(
+        chain.record_bytes(record),
+        run_id=run_id,
+        store_root=store_root,
+        repository_root=repository_root,
+    )
```

**Tree digests.** The digest before the change (Task 1, at P0) is
`5cebe190ac86ea18aa8d2dfc479ff27112e163da1ba3d4170652367c8cb0026d`. The digest after F1
(`$SP/p49-02-after-f1.txt`, `--compare`) is also
`5cebe190ac86ea18aa8d2dfc479ff27112e163da1ba3d4170652367c8cb0026d`. Both runs list 10 files, and a
line diff of the `m2 file` lines is empty. The SEALED record bytes are byte-identical
(`terminal.json` `991ca255...b2eb` in both runs).

**New tests** (`tests/test_run_service_store_sealed.py`):
- `:287` `_terminal_run`, a new helper that returns an opened run holding `terminal.json`.
- `:297` `test_a_package_cannot_be_published_into_a_run_with_a_terminal_record`. It checks:
  - the refusal is STORE_RECORD_EXISTS with `.detail` equal to the run id, and the run directory
    `_tree` is unchanged;
  - `42` and `"RUN-" + run_id[4:]` raise ValueError;
  - a run directory with no manifest but a planted `terminal.json` answers STORE_RUN_ABSENT, which
    proves the order;
  - in a fresh run, a package then a terminal record both publish and read back.

  Its docstring cites T-43-64, D49-03 and T-49-04.
- `:340` `test_the_package_into_terminal_refusal_is_load_bearing` (S9, in memory). It rebinds
  `store._terminal_record_present` to `lambda *_arguments: False` through `pytest.MonkeyPatch()`:
  - while rebound, the package publishes beside `terminal.json`;
  - `undo()` runs in `finally`, and an identity check confirms the restore;
  - a fresh terminal run is then refused again.

**Run.** `$SP/r49-02-t2.txt` ends `63 passed in 34.31s`, with 0 FAILED and 0 ERROR. The PASSED
lines include:
- the three F1 functions;
- `test_a_package_cannot_be_published_into_a_run_with_a_terminal_record`;
- `test_the_package_into_terminal_refusal_is_load_bearing`;
- `test_a_sealed_file_needs_an_opened_run`.

**Checks:**
- `git diff -U0 P0 HEAD -- tests/test_run_service_store_sealed.py | grep -c '^-[^-]'` printed `0`.
- `git grep -n "as monkeypatch"` over both files printed nothing.
- `ruff check` reported `All checks passed!`.
- Both files are LF, with 0 tabs, 0 lines over 100 columns and 0 non-ASCII bytes.
- S8: `8 passed in 3.04s` (`$SP/r49-02-t2-lint.txt`).

## Task 3: HSTO-02

**`$SP/p49-02-plant.txt`** (exit 0, PROBLEMS 0). A directory is planted at an opened run's
`manifest.json`, and the detail is the run id in every plant row.

The HEAD-body pass rebinds `_manifest_bytes` in memory to a verbatim copy of the P0 body:
- `append_event`, `read_run`, `publish_package`, `publish_terminal_record` and `read_sealed_files`
  each answer **STORE_RUN_ABSENT** for the plant. This is the R2-IN42-02 defect.
- For an absent run (`SVC-a*64`), all five answer STORE_RUN_ABSENT.
- `_write_manifest` over the plant answers STORE_RECORD_EXISTS (`detail=manifest.json`).

The committed-src pass:
- the same five readers each answer **STORE_LOG_NOT_INTACT** for the plant;
- for an absent run, all five answer STORE_RUN_ABSENT;
- `_write_manifest` over the plant answers STORE_RECORD_EXISTS (`detail=manifest.json`).

No reader answered any other code in either pass.

**New tests:**
- `tests/test_run_service_store_records.py`:
  - helpers `_plant_manifest_directory`, `_manifest_readers` (the five readers) and
    `_head_manifest_bytes` (the P0 body, used only by the leg);
  - `:894` `test_a_non_file_at_manifest_json_is_not_intact`. It checks:
    - all 5 readers give `(STORE_LOG_NOT_INTACT, run_id)`;
    - an absent run gives `(STORE_RUN_ABSENT, absent)` from all 5;
    - `_write_manifest` gives STORE_RECORD_EXISTS;
    - the plant is still a directory, the listing is unchanged and no temporary name is left.

    Its docstring cites R2-IN42-02 and D49-04.
  - `:923` `test_the_non_file_manifest_check_is_load_bearing` (S9, in memory). It expects
    NOT_INTACT, then RUN_ABSENT under the HEAD body, then NOT_INTACT again after `undo()` in
    `finally`, with an identity check on the restore.
- `tests/test_run_service_store_journal.py`:
  - `:488` `test_read_journal_round_trips_a_journaled_refusal`. It checks:
    - `_refuse(..., 42)` produces exactly one entry;
    - the entry's name equals the single file in `_journal_directory`;
    - its bytes equal that file's bytes;
    - its `reason_code` is `SVC_REQUEST_NOT_AN_OBJECT`.

    Its docstring states the W2 / D49-05 read-side sentence.

**Run.** `$SP/r49-02-t3.txt` ends `40 passed in 4.22s`, with 0 FAILED and 0 ERROR. All three named
nodes are PASSED. The `git diff -U0 P0 HEAD -- <records, journal> | grep -c '^-[^-]'` check printed
`0`. `as monkeypatch` has no hits. `ruff check` reported `All checks passed!`. Both files are LF,
with 0 tabs, 0 lines over 100 columns and 0 non-ASCII bytes.

## Plan-end runs (pytest's final summary lines, verbatim)

| Run | Output file | Final line | Failed / errors |
|---|---|---|---|
| Task 1 (D) red set: every `tests/test_run_service_*.py` (39 files), `-rA` | `$SP/r49-02-red.txt` | `3 failed, 1384 passed in 747.98s (0:12:27)` | 3 / 0, exactly the predicted F1 set |
| S8 after Task 1 | `$SP/r49-02-t1-lint.txt` | `8 passed in 2.84s` | 0 / 0 |
| Task 2: store_sealed and resume | `$SP/r49-02-t2.txt` | `63 passed in 34.31s` | 0 / 0 |
| S8 after Task 2 | `$SP/r49-02-t2-lint.txt` | `8 passed in 3.04s` | 0 / 0 |
| Task 3: store_records and store_journal | `$SP/r49-02-t3.txt` | `40 passed in 4.22s` | 0 / 0 |
| Plan-end 1: every `tests/test_run_service_*.py` (39 files), `-rA` | `$SP/r49-02-all.txt` | `1392 passed in 790.14s (0:13:10)` | 0 / 0 |
| Plan-end 2: the shard-partition AST-floor node and `tests/test_lint_line_length_regression.py` (this is also S8 after Task 3) | `$SP/r49-02-floor.txt` | `9 passed in 5.15s` | 0 / 0 |

Plan-end run 1 is 1387 + 5, matching the five new functions. Its `-rA` list shows these nodes
PASSED:
- `tests/test_run_service_pins.py::test_every_pinned_file_has_its_blob_at_the_v6_opening_commit`;
- `tests/test_run_service_entry_gates.py::test_the_entry_closure_reads_no_environment_variable`
  (T-49-15);
- `tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob`;
- all of `tests/test_run_service_store_gates.py`.

Before every launch, `ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0`. Every run used
`-p tests.aa4_suite_netblock`, none used `--basetemp`, and none was cut off.

Several helper wait scripts (`$SP/wait-for-summary.py`) ran as venv python processes alongside the
long runs. They only read the output file and are not test processes. Two of them ran out their
budget before the run finished and exited 2. That is the waiter's timeout, not a test result.

## Floor (S13)

The S13 command prints `1645`, which is 1640 + 5 and at most 1735. It equals the plan's target.

## Measuring script `$SP/p49-02-measure.py` (final text)

```python
"""Plan 49-02 measurement: m1 (store line pins) and m2 (the `_unmatched` store-tree digest).

Usage:
    ./.venv/Scripts/python.exe p49-02-measure.py              # m1 + m2, prints both
    ./.venv/Scripts/python.exe p49-02-measure.py --compare    # also compare m2 with before.txt
    ./.venv/Scripts/python.exe p49-02-measure.py --lines-only # m1 only, compared with before.txt
Exits non-zero on any mismatch (a stop, S11).
"""

from __future__ import annotations

import hashlib
import os
import sys
import tempfile
from pathlib import Path

REPO = Path(r"C:\temp\standars\hayes-verify")
HERE = Path(__file__).resolve().parent
BEFORE = HERE / "p49-02-before.txt"
os.chdir(REPO)
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "tests"))

LINES_ONLY = "--lines-only" in sys.argv
COMPARE = "--compare" in sys.argv
PROBLEMS: list[str] = []

PINNED = {
    167: "    return Path(_strip_extended_prefix(os.path.realpath(path)))",
    200: "    return (Path(store_root).absolute(), _normalised(Path(store_root)))",
    317: "        candidate = Path(store_root).absolute()",
}
PRE_LINE_COUNT = 881


def check(label: str, measured: object, expected: object) -> None:
    ok = measured == expected
    print(f"{'OK ' if ok else 'BAD'} {label}: measured={measured!r} expected={expected!r}")
    if not ok:
        PROBLEMS.append(label)


def before_lines() -> dict[str, str]:
    recorded: dict[str, str] = {}
    for line in BEFORE.read_text(encoding="utf-8").splitlines():
        if line.startswith("m1 line ") or line.startswith("m2 "):
            key, _, value = line.partition(" = ")
            recorded[key] = value
    return recorded


# --- m1 ----------------------------------------------------------------------------------------
store_file = REPO / "src" / "hayes_verify" / "run_service_store.py"
raw = store_file.read_bytes()
check("m1 store is LF only", b"\r" in raw, False)
lines = raw.decode("ascii").split("\n")
if lines and lines[-1] == "":
    lines = lines[:-1]
print(f"m1 line count = {len(lines)}")
for number, text in PINNED.items():
    print(f"m1 line {number} = {lines[number - 1]!r}")

if LINES_ONLY:
    recorded = before_lines()
    for number in PINNED:
        check(f"m1 line {number} equals before.txt", repr(lines[number - 1]),
              recorded.get(f"m1 line {number}"))
    print(f"PROBLEMS {len(PROBLEMS)}: {PROBLEMS}")
    sys.exit(1 if PROBLEMS else 0)

if not COMPARE:  # the 881 literal is the pre-edit figure; --compare runs after Task 1's edit
    check("m1 line count (pre-edit, 881)", len(lines), PRE_LINE_COUNT)
for number, text in PINNED.items():
    check(f"m1 pinned line {number}", lines[number - 1], text)

# --- m2 ----------------------------------------------------------------------------------------
import hayes_verify  # noqa: E402

check("hayes_verify resolves under this repo's src",
      str(Path(hayes_verify.__file__).resolve()),
      str((REPO / "src" / "hayes_verify" / "__init__.py").resolve()))

import test_run_service_resume as resume  # noqa: E402

with tempfile.TemporaryDirectory(prefix="p49-02-m2-") as scratch:
    store_root, _repository_root, run_id = resume._unmatched(Path(scratch))
    listing = []
    for path in sorted(p for p in store_root.rglob("*") if p.is_file()):
        relative = path.relative_to(store_root).as_posix()
        listing.append(f"{relative} {hashlib.sha256(path.read_bytes()).hexdigest()}")
for entry in listing:
    print(f"m2 file {entry}")
tree = hashlib.sha256("\n".join(listing).encode("ascii")).hexdigest()
print(f"m2 run id = {run_id}")
print(f"m2 file count = {len(listing)}")
print(f"m2 tree digest = {tree}")

if COMPARE:
    recorded = before_lines()
    check("m2 tree digest equals before.txt", tree, recorded.get("m2 tree digest"))
    check("m2 file count equals before.txt", str(len(listing)), recorded.get("m2 file count"))

print(f"PROBLEMS {len(PROBLEMS)}: {PROBLEMS}")
sys.exit(1 if PROBLEMS else 0)
```

`$SP/p49-02-plant.py` is kept beside it. It holds the verbatim P0 `_manifest_bytes` body, used by
the HEAD-body pass.

## Deviations from Plan

1. **Measuring-script correction (no figure affected).** The first `--compare` re-run in Task 2
   printed one `BAD`: the script applied its pre-edit literal `881` to the post-Task-1 file, which
   is 904 lines because of Task 1's sanctioned additions. In the same output the m2 digest and the
   file count were both `OK`. I changed the script so that the 881 literal is checked only in
   pre-edit mode, as the plan intends: the line count is a pre-edit figure, and after the edit
   only the three pinned lines must hold. The re-run gave PROBLEMS 0. No measured figure differed
   from the pre-registration, so this was not a stop.
2. **Planner-left choices taken:**
   - The malformed str id is `"RUN-" + run_id[4:]`.
   - The absent-run leg plants a `terminal.json` in a manifest-less run directory, so that it
     proves the order (STORE_RUN_ABSENT beats the terminal check).
   - The journal test uses the file's existing `_refuse(..., 42)` pattern.
   - Small helpers were added to the test files: `_terminal_run`, `_plant_manifest_directory`,
     `_manifest_readers` and `_head_manifest_bytes`. All are added lines; no existing line was
     changed.

## Known Stubs

None.

## Threat Flags

None. No new surface. Each threat row is enforced as follows:
- T-49-03: the two sealed tests.
- T-49-04 (accept): the docstring at `run_service_store.py:657-660`.
- T-49-05: the two records tests.
- T-49-06 (accept): the docstring at `:638-639` and the journal test.
- T-49-15: the entry-gates node, the `sed`/`--lines-only` check and the hunk list.
- T-49-22: the m2 digest equality and assert-count `0`.
- T-49-14: the floor node and `1645`.
- T-49-23: the `0` process count before each launch.
- T-49-24: S7 and porcelain `268`.

## Self-Check: PASSED

- Commits `efe8c02366`, `31470e36ff` and `4c0af0dcce` exist on `planning/aa4-d8-milestone`
  (`git log --oneline f7dbbf4900..HEAD`).
- All 5 modified files exist, and the 5 new test functions are at the lines listed.
- The scratchpad outputs cited above exist under `$SP`.
- The porcelain count is `268`, plus this uncommitted SUMMARY.md, which the orchestrator commits.
- No python process is running.
