---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 21
subsystem: run-service tests
tags: [gap-closure, SC5, IDEM-06, IDEM-03, R44-85, R44-86, R44-87, R44-88, R44-89, R44-90, R44-91, R44-92, R44-93, R44-94, R44-56, test-only]
requires: ["44-20"]
provides:
  - "tests/test_run_service_crash_matrix.py::test_the_entry_global_names_are_its_source_bindings"
  - "tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals"
  - "tests/test_run_service_crash_matrix.py::test_the_raw_blob_id_hashes_the_bytes_unconverted"
  - "tests/test_run_service_crash_matrix.py::test_the_enumeration_pins_resolve_what_this_interpreter_has"
  - "tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob (edited under R44-87, R44-91, R44-94)"
  - "tests/test_run_service_crash_matrix.py::test_the_enumeration_pins_and_the_independent_tree_reader_hold (line 8497 edited under R44-90)"
affects:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
key-files:
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/suite_estimates.json
decisions: []
metrics:
  tasks: 4
  completed: 2026-10-30
---

# Phase 44 Plan 21: NR44-01..03 under R44-85..R44-94 (summary)

R44-85 with R44-92's adopted reading (NR44-01), R44-87 extended by R44-91 and R44-94 (NR44-03) and
R44-86 with R44-90 (NR44-02) are carried out test-only, and R44-88 is recorded. Commit A is
additive; commit B is R44-87's edit commit (six named lines plus an appended block); commit C is
R44-90's edit commit (five named lines plus an appended block). Each of A, B and C also refreshes
only the crash-matrix entry of `tests/suite_estimates.json` (`2 2`, R44-93). No src file was
edited. Nothing in this plan is a ruling.

**SC5 not met for rows 84-85 under R44-56.** T-44-53c, T-44-55c, T-44-59c and T-44-66 remain
unruled. Only the R44-82 class and NR44-05 (under R44-88) are accepted.

The full suite was not run by this plan (R44-89). R44-88's pre-flight before the governed run,
the review round, gsd-secure-phase (R44-55) and the re-verification are orchestrator steps after
this plan.

## Record

- N0 = 268. P = `6e3b63819a702d8028b05f9fcbe5bd0d39591e11` (parent `a33b31ba74`).
- Commit A `1067953417ecc35f8b5360c629438309005047fe`: `2 2 tests/suite_estimates.json`,
  `117 0 tests/test_run_service_crash_matrix.py`; one hunk; P's bytes (sha256
  `e5432e3aa92e3b4a5431f22ae383fa2546790c38c0b74079384a7546de93ac3e`) a raw-byte prefix. Crash
  matrix after A: sha256 `e3ebc63e5990920d2529bec7272a11c2c5380e8b5daf249aa73d21b321b47ac4`, 8877
  lines.
- Commit B `99843e7ba8908d8ecd8c025d3112c3562d2d9c8a`: `2 2 tests/suite_estimates.json`,
  `45 6 tests/test_run_service_crash_matrix.py`; `-U0` hunks `@@ -8676,2 +8676,2`,
  `@@ -8741,3 +8741,3`, `@@ -8758 +8758`, `@@ -8877,0 +8878,39`
  (`git diff HEAD~1 HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^@@"` printed `4`);
  base A. Crash matrix after B: sha256
  `0db47ddab5f095897384a97ceafbf24efdd3387efc5111e9f0af8856af000f4f`, 8916 lines.
- Commit C `fcf3c5a5cf1756f04550bfa1748a1210769f4ea9`: `2 2 tests/suite_estimates.json`,
  `85 5 tests/test_run_service_crash_matrix.py`; `-U0` hunks at 8325, 8339, 8387, 8392, 8497 and
  `@@ -8916,0 +8917,80`; base B. Crash matrix after C: sha256
  `9a3c6a3fae943328f9ba969b4aae5b474d462b06e7db7a2a79f113d8a391a004`, 8996 lines.
- The SUMMARY commit follows, alone.
- `git diff P HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^-[^-]"` printed `11`.
- Porcelain 268 after every commit and after the gates. Hook tokens, `evaluator_registry`,
  `evaluator_families` and `with .* as monkeypatch` count 0 in the crash matrix after every commit.
  `ruff check` on the crash matrix only: `All checks passed!` at A, B and C; `ruff format --check
  --diff` shows only the pre-existing R44-84 hunk `@@ -4975,10 +4975,7 @@`.
- Frozen-path diff (`git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml src
  contracts .gitignore schemas; echo EXIT=$?`): `EXIT=0` after each of A, B, C and in Task 4 (b).

### Summary lines, verbatim

- cm-1 (Task 1): `677 passed in 461.39s (0:07:41)`
- cm-2 (Task 2): `678 passed in 248.73s (0:04:08)`
- cm-3 (Task 3): `679 passed in 261.17s (0:04:21)`
- gate (a): `1325 passed in 589.11s (0:09:49)` (0 failed, 0 errors)
- `tests/test_demo1b_consumption_record.py`: `25 passed in 40.99s`
- purity node: `1 passed in 0.10s`; offline node
  (`tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`):
  `1 passed in 0.46s`
- S9 node: s9-1 `1 passed in 97.87s (0:01:37)`, s9-2 `1 passed in 26.76s`, s9-3
  `1 passed in 25.66s`
- line-length regression: ll-1-pre `8 passed in 2.48s`, ll-1 `8 passed in 2.43s`, ll-2-pre
  `8 passed in 2.43s`, ll-2 `8 passed in 2.34s`, ll-3-pre `8 passed in 2.66s`, ll-3
  `8 passed in 2.82s`
- Estimates entry after each commit: A `677 passed in 461.39s`, B `678 passed in 248.73s`, C
  `679 passed in 261.17s` (estimates sha256 after C
  `c192427b44f961d71e0d52cdbb3f06e638c66f78aaa81dbd7f3de79cbebe9573`).

### Verdicts and checks

- `RED VERDICT: PASS 19/19` (red-1), `RED VERDICT: PASS 2/2` (red-2-pre), `RED VERDICT: PASS
  11/11` (red-2), `RED VERDICT: PASS 8/8` (red-3). Each printed `tracked files untouched: True`,
  `read_text restored: True` and `stores left: []`; red-2-pre and red-2 also printed
  `read_bytes restored: True`; red-3 printed `fresh modules popped: True`.
- red-3 contrast (evidence, outside `EXPECTED`): `CONTRAST N1-before: AttributeError at
  _resolve:5292: value = getattr(value, part)`.
- `EDIT CHECK BASE: 6e3b63819a702d8028b05f9fcbe5bd0d39591e11` and
  `ADDITIVE CHECK A: PASS appended 117` (before the commit and `--committed`).
- `EDIT CHECK BASE: 1067953417ecc35f8b5360c629438309005047fe` and
  `EDIT CHECK B: PASS removed 6 added 45 hunks 4 (named 6, appended 39)`
  (before the commit and `--committed`; `git rev-parse HEAD~1` printed
  `1067953417ecc35f8b5360c629438309005047fe`).
- `EDIT CHECK BASE: 99843e7ba8908d8ecd8c025d3112c3562d2d9c8a` and
  `EDIT CHECK C: PASS removed 5 added 85 hunks 6 (named 5, appended 80)`
  (before the commit and `--committed`; `git rev-parse HEAD~1` printed
  `99843e7ba8908d8ecd8c025d3112c3562d2d9c8a`).
- R44-90 ruling check (Task 3 step 1): both greps printed `1`.
- Wording check at text B: `sed -n 8668,8760p ... | grep -c "autocrlf clean conversion"` printed
  `0`; over the whole file it printed `1`, at line 8890 (block 2's banner, which denies the
  phrase), and still `1` at text C. `grep -c "core.autocrlf=false"` printed `3`.
- The § Baseline scratch files (`redharness4419.py`, `44-20-estimate.py`,
  `44-20-clean-checkout.py`, `44-20-shard-ceiling.py`, `44-20-edit-check.py`), the three blocks and
  `44_21_edits.py` kept their recorded sha256 (checked before use and again in Task 4).

### `44-21-lines-at-base-c.txt`

```
base C: 99843e7ba8908d8ecd8c025d3112c3562d2d9c8a
8325	    pair: _resolve(*pair) for pair in STDLIB_ENUMERATION_GLOBALS
8339	    name: getattr(PATH_CLASS, name) for name in PATH_CLASS_ENUMERATION_METHODS
8387	        if _resolve(module, dotted) is not STDLIB_ENUMERATION_AT_IMPORT[(module, dotted)]
8392	        if getattr(PATH_CLASS, name) is not PATH_CLASS_ENUMERATION_AT_IMPORT[name]
8497	    if sys.platform == "win32":
LINES AT BASE C EQUAL HEAD 1770d101aa: True
```

### Clean checkout (Task 4 (c), `44-20-clean-checkout.py --final`), key lines

```
44-17 SEAL SWEEP READS UNTRACKED: 0
RUN-SERVICE GLOBS ON DISK: 0
LS-FILES EQUALS LS-TREE: True (82 = 82)
SRC WORKTREE EQUALS HEAD: True
SRC INDEX EQUALS HEAD: True
read_text and glob restored: True
tracked files untouched: True
read_text restored: True
stores left: []
CLEAN CHECKOUT EQUIVALENT: PASS 15/15
```

### Shard projection (Task 4 (d), `44-21-shard.txt`)

```
anchor: 424281070e shard-6 measured 1957.07 crash-matrix estimate then 33.63 runs 461.39 248.73 261.17 max 461.39 projected 2384.83
suite_shards.json shard-6 2923.06 predates the crash matrix and is not used
SHARD CEILING: PASS
```

### Pre-flight demonstration (Task 4 (e), `44-21-preflight.txt`)

```
.                                                                        [100%]
1 passed in 0.39s
PREFLIGHT-SRC=0
```

This is a demonstration only. It is not R44-88's pre-flight; the orchestrator runs that pair
separately, immediately before R44-89's governed full suite.

## What each finding's fix is

- **NR44-01 (R44-85, reading adopted by R44-92)** is fixed by
  `test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals` and
  `test_the_entry_global_names_are_its_source_bindings`. The allowlist `TRACKED_SRC_ENTRY_REACH`
  starts empty, and any future entry is added in a reviewed change. The five reviewer spellings
  (X-annassign, X-parameter, X-for, X-package, X-walrus) each fail the new sweep while 44-20's
  `test_no_other_tracked_src_module_rebinds_an_entry_global` still returns on each (red-1).
- **T-44-113 correction of record:** 44-20's T-44-113 claimed "any entry global". Its test
  enforced only:
  - stores through an `import` or plain-assignment alias;
  - stores of the five `ENTRY_REBINDING_NAMES` on any base;
  - `__setattr__`/`__delattr__`;
  - entry-name strings.

  The five NR44-01 spellings passed until this plan. T-44-113b states what the new test enforces.
- **NR44-03 (R44-87, R44-91, R44-94):** commit B changes exactly lines 8676, 8677, 8741, 8742, 8743
  and 8758, and appends `_raw_blob_id`, its pin `test_the_raw_blob_id_hashes_the_bytes_unconverted`
  and a banner.
- **T-44-107 correction of record:**
  - This repository sets `core.autocrlf=false` (`git config --get core.autocrlf` printed
    `false`), so git's clean conversion is the identity. CR stripping is not "git's autocrlf clean
    conversion".
  - The node now accepts raw or CR-stripped bytes (line 8758: `if blobs[relative] not in (digest,
    _raw_blob_id(path)):`).
  - The in-file docstring (8741-8743) and 44-20's section comment (8676-8677) now say so.
  - A CRLF-only change to a file committed LF is still invisible (Z5 returns, disclosed).
- **Line 8743 (R44-94):** the docstring now says that the test reads bytes in both the comparison
  and `_raw_blob_id`. It no longer says "the one sanctioned `read_bytes`".
- **Estimates (R44-93):** each of commits A, B and C refreshes only the crash-matrix entry of
  `tests/suite_estimates.json` (`2 2`).
- **NR44-02 (R44-86, R44-90):** commit C changes exactly lines 8325, 8339, 8387, 8392 and 8497,
  restated at its base (`44-21-lines-at-base-c.txt` above), and appends
  `test_the_enumeration_pins_resolve_what_this_interpreter_has` with its helpers.
  - 3.13 is unmeasured (only 3.14 was measured), and the 3.11 expectation is the reviewer's
    statement.
  - On 3.13+, line 8497 skips the label-set check rather than pinning 3.14's set (I2).
  - The version test's third assertion (`missing == []`) is redundant defence in depth: it cannot
    fail unless an earlier assertion of the same test also fails (W2).
- **NR44-04 and NR44-05 (R44-88):**
  - There is no code change.
  - The pre-flight pair was run once by Task 4 (e) as a demonstration only. The governed run's
    pre-flight is the orchestrator's separate step (R44-88).
  - NR44-05 (`hashlib.sha1`) is accepted under R44-88 (T-44-116, the plan's only `accept` row).
- R44-89: the governed full suite runs after 44-21 and its review round; this plan did not run it.

## Planner's readings (repeated; not rulings)

1. R44-85 as adopted by R44-92: every source of a binding is a site (`import`, `attribute`,
   `name`, star import), and independently `global-store` / `global-setattr` flag a store, delete,
   `setattr` or `delattr` of any of entry's 93 globals on any base. Strings, `sys.modules`,
   `vars(...)` and `__dict__` are covered by 44-20's and 44-18's existing rules.
2. The name set is read from entry's source and pinned equal to `vars(entry)` (93). Disclosure
   (checker I4): generic names such as `Path`, `Final`, `json`, `run` and `main` are included, so
   `global-store` would flag e.g. `self.run = ...` in another tracked module; a deliberate
   over-approximation under R44-92 (0 sites today).
3. T-44-113 correction of record (above).
4. R44-87, R44-91 and R44-94: six one-for-one replacements (`EDITS_B`) plus block 2.
5. NR44-04 and NR44-05 under R44-88 (above).
6. NR44-02 version table: 3.12 none absent (measured); 3.13+ the three internals absent (measured
   on 3.14 only); 3.11 `Path.with_segments` absent (the reviewer's statement, not measured). This
   venv runs only the 3.12 branch; the 3.14 branch is exercised in memory by N3.

## Rulings applied during execution

None asked and none given. The plan executed under R44-85..R44-94 as recorded in
`44-RULINGS-REVIEW.md`.

## Deviations from Plan

1. **Scratch-script over-strictness (no repository effect).** My own `44-21-apply.py` and
   `44-21-lines-at-base-c.py` initially asserted that every named old text occurs exactly once in
   the file. Task 2 step 1 requires that for `EDITS_B` only; Task 3 step 2 requires the at-number
   check. `    if sys.platform == "win32":` also occurs at 7158 and 7182, so the first
   lines-at-base run printed `LINES AT BASE C EQUAL HEAD 1770d101aa: False` (exit 1) before any C
   edit was made. I limited the uniqueness assertion to mode B and kept the at-number checks (base
   B, `1770d101aa` and disk) for C; the rerun printed `True`. The edit-check script asserts each
   named old text at its number in the base and rebuilds the exact expected bytes, so the edit at
   8497 is pinned to that line.
2. **cm-1 runtime.** cm-1 took 461.39 s, above 44-20's 224-262 s; cm-2 and cm-3 were 248.73 s and
   261.17 s. Runtime is not a gate; the projection uses the maximum (461.39) and reads 2384.83 s,
   under 3600 (the plan's bound on the largest run is 1676.56 s). The estimate is refreshed from
   each run, so the committed entry after C reads `679 passed in 261.17s`.
3. **s9-1 ran in the foreground** (97.87 s). It completed; every later run over a minute was
   backgrounded.
4. **red-3 N2 and N3 plants.** The fresh module (text C) is executed inside the plant, on `held`,
   with the internals removed, and the call runs its version test; N3's plant then sets
   `sys.version_info` to `(3, 14, 4, "final", 0)` on `held` after the import. This mirrors
   `44-21-probe-e2.py`, where the import ran with the internals absent before the faked version
   was set.
5. Task 1-3 `<verify>` node commands were not run separately; the nodes ran inside cm-1..cm-3 and
   gate (a).

## Known Stubs

None.

## Self-Check: PASSED

- Commits A, B and C exist on the branch (`git log --oneline -5`); each numstat is as planned.
- cm-1/2/3 read 677/678/679 passed; gate (a) reads 1325 passed; every RED verdict is PASS.

## Verbatim outputs

### `44-21-red-1.txt`

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG X-annassign vs new: AssertionError at test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals: assert found == list(TRACKED_SRC_ENTRY_REACH), (; fired ['read'] (0.7s)
LEG X-annassign vs old: returned; fired ['read'] (1.3s)
LEG X-parameter vs new: AssertionError at test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals: assert found == list(TRACKED_SRC_ENTRY_REACH), (; fired ['read'] (1.2s)
LEG X-parameter vs old: returned; fired ['read'] (2.2s)
LEG X-for vs new: AssertionError at test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals: assert found == list(TRACKED_SRC_ENTRY_REACH), (; fired ['read'] (1.3s)
LEG X-for vs old: returned; fired ['read'] (2.3s)
LEG X-package vs new: AssertionError at test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals: assert found == list(TRACKED_SRC_ENTRY_REACH), (; fired ['read'] (1.2s)
LEG X-package vs old: returned; fired ['read'] (2.3s)
LEG X-walrus vs new: AssertionError at test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals: assert found == list(TRACKED_SRC_ENTRY_REACH), (; fired ['read'] (1.4s)
LEG X-walrus vs old: returned; fired ['read'] (2.3s)
LEG X-param-only vs new: AssertionError at test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals: assert found == list(TRACKED_SRC_ENTRY_REACH), (; fired ['read'] (1.1s)
LEG X-reach-only vs new: AssertionError at test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals: assert found == list(TRACKED_SRC_ENTRY_REACH), (; fired ['read'] (1.1s)
LEG X-setattr-global vs new: AssertionError at test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals: assert found == list(TRACKED_SRC_ENTRY_REACH), (; fired ['read'] (1.0s)
LEG D1 names derivation emptied vs names pin: AssertionError at test_the_entry_global_names_are_its_source_bindings: assert names == live, sorted(names ^ live); fired [] (0.0s)
LEG D1b names derivation emptied vs new sweep: AssertionError at test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals: assert set(ENTRY_REBINDING_NAMES) <= names; fired [] (0.0s)
LEG D2 entry source gains a global vs names pin: AssertionError at test_the_entry_global_names_are_its_source_bindings: assert names == live, sorted(names ^ live); fired ['read'] (0.0s)
LEG restored new: returned; fired [] (1.0s)
LEG restored old: returned; fired [] (1.7s)
LEG restored names: returned; fired [] (0.0s)
EXPECTED 19: failing 11, returning 5, restored 3
RED VERDICT: PASS 19/19
tracked files untouched: True
read_text restored: True
stores left: []
```

### `44-21-red-2-pre.txt`

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG Z1 CRLF committed raw (pre-edit): AssertionError at test_every_swept_src_file_matches_its_head_blob: assert drifted == [], drifted; fired ['crlf blob'] (0.1s)
LEG Z5 CRLF-only change on an LF file (pre-edit): returned; fired ['bytes'] (0.1s)
RED VERDICT: PASS 2/2
tracked files untouched: True
read_text restored: True
stores left: []
read_bytes restored: True
```

### `44-21-red-2.txt`

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG Z1 CRLF committed raw: returned; fired ['crlf blob'] (0.1s)
LEG Z5 CRLF-only change on an LF file: returned; fired ['bytes', 'bytes'] (0.1s)
LEG Z2 LF file drift: AssertionError at test_every_swept_src_file_matches_its_head_blob: assert drifted == [], drifted; fired ['bytes', 'bytes'] (0.1s)
LEG Z3 CRLF file drift: AssertionError at test_every_swept_src_file_matches_its_head_blob: assert drifted == [], drifted; fired ['bytes', 'bytes'] (0.1s)
LEG Z4 CRLF committed raw then drift: AssertionError at test_every_swept_src_file_matches_its_head_blob: assert drifted == [], drifted; fired ['crlf blob', 'bytes', 'bytes'] (0.1s)
LEG Z6 CRLF committed raw, raw helper normalising: AssertionError at test_every_swept_src_file_matches_its_head_blob: assert drifted == [], drifted; fired ['crlf blob'] (0.1s)
LEG Z7 raw helper normalising vs pin: AssertionError at test_the_raw_blob_id_hashes_the_bytes_unconverted: assert _raw_blob_id(sample) == RAW_BLOB_SAMPLE_ID; fired [] (0.0s)
LEG restored blob: returned; fired [] (0.1s)
LEG restored pin: returned; fired [] (0.0s)
LEG restored ls-files pin: returned; fired [] (0.1s)
LEG restored ls-tree pin: returned; fired [] (0.1s)
EXPECTED 11: failing 5, returning 2, restored 4
RED VERDICT: PASS 11/11
tracked files untouched: True
read_text restored: True
stores left: []
read_bytes restored: True
```

### `44-21-red-3.txt`

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
CONTRAST N1-before: AttributeError at _resolve:5292: value = getattr(value, part)
LEG N1 import of text C with the internals absent: returned; fired [] (0.1s)
LEG N2 version test, 3.12, internals absent at import: AssertionError at test_the_enumeration_pins_resolve_what_this_interpreter_has: assert _absent_enumeration_internals() == sorted(expected); fired ['imported without internals'] (0.1s)
LEG N3 version test, simulated 3.14, internals absent at import: returned; fired ['imported without internals', 'version 3.14'] (0.2s)
LEG N4 pathlib._make_selector removed after import: AssertionError at test_the_enumeration_pins_resolve_what_this_interpreter_has: assert _enumeration_problems() == []; fired [] (0.0s)
LEG N5 Path._scandir rebound after import: AssertionError at test_the_enumeration_pins_resolve_what_this_interpreter_has: assert _enumeration_problems() == []; fired [] (0.0s)
LEG N6 Path.iterdir removed after import: AssertionError at test_the_enumeration_pins_resolve_what_this_interpreter_has: assert _enumeration_problems() == []; fired [] (0.0s)
LEG restored version test: returned; fired [] (0.0s)
LEG restored enumeration pins test: returned; fired [] (0.1s)
fresh modules popped: True
EXPECTED 8: failing 4, returning 2, restored 2
RED VERDICT: PASS 8/8
tracked files untouched: True
read_text restored: True
stores left: []
```
