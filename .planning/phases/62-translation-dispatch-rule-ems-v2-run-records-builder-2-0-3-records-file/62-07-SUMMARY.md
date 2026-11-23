---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
plan: 07
subsystem: ems_v2 run records builder / purity gates
tags: [gap-closure, cr62-wr-01, cr62-wr-02, cr62-wr-03, cr62-wr-04, r62e-01, wbld-01, wrec-01]
requires: [62-06]
provides: [real load-bearing digest/citation legs, atomic write_staged, filesystem-scope gate, builder-name walk]
key-files:
  created: []
  modified:
    - src/hayes_verify/ems_v2_run_records.py
    - tests/test_ems_v2_run_records.py
    - tests/test_ems_v2_run_records_purity.py
key-decisions:
  - "FS_NAMES gate checks every Name/Attribute reference (a superset of the plan's Call form), so `f = Path.home` is caught too"
  - "Added an interrupted-write test (Path.write_bytes patched in memory to write half then raise) because it is the only WR-03 test that can be RED before the fix"
  - "write_staged does not clean up the .tmp sibling after a failed write; the plan's code form was followed as written"
requirements-completed: []
completed: 2026-11-23
---

Dispatch rule: .planning/v6.5-DISPATCH-RULE.md (executor plan, sequential, main tree)

# Phase 62 Plan 07: review Warnings CR62-WR-01..04 gap closure Summary

**The two vacuous "load-bearing" legs now run named helpers on in-memory mutants. `write_staged` now writes a
sibling `.tmp` and moves it into place with `Path.replace`. Two new purity gates check that only `write_staged`
touches the filesystem and that no other src module names the builder. Each new gate was shown to fail when its
check is blinded in memory. The staged 2.0.3 file is byte-unchanged.**

Ruling: R62E-01, "Gap plan for 4 Warnings (Recommended)" (62-REVIEW-RULINGS.md, d2ddf6d2b5). Info findings
CR62-IN-01..07 are carried as debt, not touched here.

## Commits

| Task | Commit | Paths | numstat |
|------|--------|-------|---------|
| 1 (WR-01, WR-03) | `a459dfb9cceaf29b1f9f11401ffdd9ec7d2ebd65` | src/hayes_verify/ems_v2_run_records.py, tests/test_ems_v2_run_records.py | 8/3, 97/13 |
| 2 (WR-02, WR-04) | `62e3cdd89ee6e680de8a162f3bd5cfbc07e1a791` | tests/test_ems_v2_run_records_purity.py | 129/1 |

`git show --name-status --format= HEAD` after each commit listed exactly those paths.

## What changed

- **WR-01.** `_staged_problems(data)` (length, sha256, CR) and `_citation_problems(records)` (stamp, citations) are
  module-level helpers. The main tests assert that both return nothing on the real data. The two old legs, which only
  asserted `mutant != original`, are removed. `test_the_staged_digest_check_is_load_bearing` flips one byte in memory
  and gets exactly one `sha256:` problem. `test_the_citation_check_is_load_bearing` puts another blob on one record of
  a deep copy and gets exactly `["<that id>: citations are not the 2.0.3 triple"]`.
- **WR-03.** `write_staged` now builds the bytes, writes `target.with_name(target.name + ".tmp")` and then calls
  `tmp.replace(target)`. It uses pathlib only, and the import allowlist is unchanged. New tests:
  `test_a_refused_build_keeps_an_existing_staged_file_and_leaves_no_temporary`,
  `test_a_successful_write_replaces_the_staged_file_and_leaves_no_temporary` and
  `test_an_interrupted_write_keeps_an_existing_staged_file`.
- **WR-02.** `_filesystem_scope_problems(source)` reports every Name or Attribute in `FS_NAMES` that is not inside the
  top-level `write_staged`. `FS_NAMES` holds the plan's 14 names plus read_bytes, read_text, hardlink_to, expanduser,
  resolve, absolute, exists, stat, iterdir, glob, rglob and load_inputs. The tests are
  `test_only_write_staged_touches_the_filesystem` (real builder gives `[]`) and
  `test_the_filesystem_scope_check_is_load_bearing`. In the second, a plant in `translate` gives exactly
  `["filesystem: write_bytes at line 5"]` and a plant in `write_staged` gives `[]`. Blinding `_in_writer` with
  `pytest.MonkeyPatch.context()` makes the outside plant give `[]`; after the restore it gives one problem again.
- **WR-04.** `_builder_name_problems(root)` walks `<root>/src/hayes_verify/**/*.py`, skips the builder and reports any
  file that names `ems_v2_run_records`. `test_no_other_src_module_names_the_builder` gives `[]` on the repo root.
  `test_the_builder_name_walk_is_load_bearing` builds a tmp_path tree with the builder, one clean module and one
  planted importer, and gets exactly `["names the builder: src/hayes_verify/importer.py"]`. Blinding `BUILDER_TOKEN`
  in memory makes it give `[]`; after the restore it gives one problem again.

## Load-bearing evidence (in memory only)

Script: `<SCRATCH>/62-07-evidence.py`, outputs `62-07-evidence-1.txt` / `62-07-evidence-2.txt`. Each check was blinded
with `pytest.MonkeyPatch.context()` and the leg was called. Then it was restored and called again. No builder or
check was disarmed on disk.

| Leg | Blinded | Restored |
|-----|---------|----------|
| digest leg (`hashlib` in the test module replaced by a fake that returns STAGED_SHA256) | FAIL (AssertionError, `[]`) | PASS |
| citation leg (`_citation_problems` -> `[]`) | FAIL (AssertionError, `[]`) | PASS |
| interrupted-write test (pre-fix non-atomic `write_staged`) | FAIL (AssertionError) | PASS |
| successful-write/no-temporary test (`.tmp` written, never moved) | FAIL (AssertionError) | PASS |
| filesystem-scope leg (`_in_writer` -> True) | FAIL (AssertionError, `[]`) | PASS |
| real-builder scope gate (review probe `Path("x.json").write_bytes(b"")` + `Path.home().unlink()` planted in `translate`, in-memory text) | FAIL; helper reports write_bytes, unlink, home | PASS |
| builder-name leg (`BUILDER_TOKEN` -> `"\x00"`) | FAIL (AssertionError) | PASS |
| real-tree builder-name gate (self-skip `MOD` blinded) | FAIL (AssertionError) | PASS |

## RED/GREEN honesty

- **Real RED before the fix.** `test_an_interrupted_write_keeps_an_existing_staged_file` failed against the pre-fix
  builder. The existing staged file was left holding half the new bytes (an AssertionError at the byte comparison,
  not an import error). After the fix it passed.
- **Green before the fix.** `test_a_refused_build_keeps_an_existing_staged_file_and_leaves_no_temporary` passed before
  the fix, because the build refuses before any write. `test_a_successful_write_replaces_the_staged_file_and_leaves_no_temporary`
  also passed before the fix, because the old writer never made a temporary file. The second is load-bearing only
  against a writer that leaves the `.tmp` behind (see the table above).
- **WR-01 helpers and the WR-02 and WR-04 gates.** These are guards over code that was already compliant, and all of
  them were green on first run. The planted violators and the blind/restore legs above are their only evidence.

## Verification

- Task 1 verify: `27 passed`, staged sha256 `f1570977...7ccc6` unchanged, `TASK1_OK`.
- Task 2 verify: `51 passed` (run_records, run_records_purity, decision_reader_purity, lint_line_length_regression);
  `62-DISPATCH-CHECK.py.txt --end HEAD` gave `PLANS 7` / `PROBLEMS 0`; the D62-03 set is diff-quiet against BASE;
  `TASK2_OK`.
- Ruff on each edited file: `All checks passed!` (never with --fix).
- POST_BUILDER, run in the background after the Task 2 commit, pytest process count 0 before each run:
  - P1 (run B's 19 files plus the 5 extras): `545 passed in 627.69s (0:10:27)`, PYTEST_EXIT=0.
  - P2 (crash matrix `-k "tracked_src or swept_src"`): `11 passed, 685 deselected in 4.40s`, PYTEST_EXIT=0.
  - Compared against 62-WREG-BASELINE-RUN.txt (3373 nodes) on full node ids: ABSENT_COUNT 0, NEW_RED_COUNT 0,
    CHANGED_COUNT 0. None of the three R62-B1 baseline reds is in this run set.
- Worktree: porcelain 268 at start; 268 after this SUMMARY is committed (checked after the commit).

## Deviations from Plan

1. **[Rule 2] Extra WR-03 test.** Added `test_an_interrupted_write_keeps_an_existing_staged_file`. The two tests the
   plan named cannot be RED against the old writer, and this test is the one that checks atomicity itself. It is in a
   permitted file and works in memory only, through `pytest.MonkeyPatch.context()` on `Path.write_bytes`.
2. **FS_NAMES scope.** The gate inspects every Name or Attribute reference rather than only the `func` of a Call. This
   is a strict superset of the plan's form: a planted call still yields exactly one problem, and a bare reference such
   as `f = Path.home` is also caught. `FS_NAMES` also carries extra read and location names, including `load_inputs`,
   which is the reader's filesystem entry.
3. **Load-bearing legs for WR-04 and the WR-01 helpers.** The plan required an in-test blind/restore leg only for the
   WR-02 leg. The WR-04 leg also carries one, on `BUILDER_TOKEN`. The WR-01 legs have external in-memory evidence only
   (table above).

## Known limitation

If the write to the `.tmp` sibling fails, the partial `.tmp` file is left behind. The staged file itself stays intact.
The plan's code form has no cleanup step, so none was added.

## Threat register

T-62-70..74 are mitigated by the tests named in the plan, all of which exist and pass. T-62-74 is covered by the
Task 1 sha256 check, the Task 2 `git diff --quiet` and the dispatch check.

## Self-Check: PASSED

Both task commits are on HEAD, the three modified files exist, and the staged sha256 is unchanged.
