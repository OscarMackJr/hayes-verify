---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 22
subsystem: run-service tests
tags: [gap-closure, SC5, IDEM-06, IDEM-03, R44-95, R44-96, R44-97, R44-98, R44-99, R44-100, R44-101, R44-102, R44-103, R44-56, test-only, additive]
requires: ["44-21"]
provides:
  - "tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_introspects_frames"
  - "tests/test_run_service_crash_matrix.py::test_no_swept_src_file_holds_a_cr_after_crlf_stripping"
affects:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
key-files:
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/suite_estimates.json
decisions: []
metrics:
  tasks: 3
  completed: 2026-10-31
---

# Phase 44 Plan 22: PR44-01 and PR44-02 under R44-96..R44-103 (summary)

PR44-01 (R44-96 with R44-100, R44-102 and R44-103) and PR44-02 (R44-97) are carried out test-only
and fully additively; PR44-03 (R44-98), Z5 (R44-101) and R44-102's residual are recorded. Commit A
appends 143 lines and commit B appends 29 lines to the crash matrix; each also refreshes only the
crash-matrix entry of `tests/suite_estimates.json` (`2 2`). No existing line of the crash matrix
changed, and no src file was edited. Nothing in this plan is a ruling.

**What R44-96..R44-103 are.** Each is an orchestrator selection under R44-95, not a developer
ruling. R44-95 is the developer's delegation, verbatim: "go as far as you can, eg. gap phases,
unattended using recommended options". `44-RULINGS-REVIEW.md` records each of R44-96..R44-103 as
"Selection (orchestrator under R44-95)", taking the option marked "(Recommended)". The developer
did not see those questions.

| Item | Selection (orchestrator under R44-95, not a developer ruling) |
|---|---|
| R44-96 (PR44-01) | "Fix in 44-22 (Recommended)" |
| R44-97 (PR44-02) | "Fix additively in 44-22 (Recommended)" |
| R44-98 (PR44-03) | "Accept; correct the record (Recommended)" |
| R44-99 (full suite timing) | "After 44-22 and its review (Recommended)" |
| R44-100 (string arguments) | "Keep it (Recommended)" |
| R44-101 (Z5 residual) | "Accept as residual (Recommended)" |
| R44-102 (frame sweep) | "Widen and narrow the claims (Recommended)" |
| R44-103 (all-threads names) | "Keep them (Recommended)" |

R44-103 was recorded after the plan was written. It is the orchestrator selection under R44-95
(not a developer ruling) that keeps `settrace_all_threads` and `setprofile_all_threads` in
`FRAME_INTROSPECTION_NAMES` with their two samples (21 names, 30 samples, block 1 sha256
`02c9fe176895194da9832f2c632b9e3d80ac2a8fb352cbb0d9be1236b85a7079`). It extends R44-102's
widening by those two names.

**SC5 not met for rows 84-85 under R44-56.** T-44-53c, T-44-55c, T-44-59c and T-44-66 remain
unruled. Accepted items are exactly: the R44-82 class; NR44-05 (R44-88); PR44-03 (R44-98); Z5
(R44-101); and frame and traceback introspection by spellings outside the listed set (R44-102).
R44-98, R44-101 and R44-102 are orchestrator selections under R44-95, not developer rulings.

The full suite was not run by this plan (R44-99). R44-88's pre-flight before the governed run,
the review round, gsd-secure-phase (R44-55) and the re-verification are orchestrator steps after
this plan.

## Record

- N0 = 268. P = `0f07a0fd26cfbfa0eab1711e5fc1d334eece4864` (parent
  `f0320aac0ec48219f75e2599a2af6a59cdde9967`).
- Commit A `b360cf056b5bc376042ed761e9a7c69c71e57bf4`: `2 2 tests/suite_estimates.json`,
  `143 0 tests/test_run_service_crash_matrix.py`; one hunk `@@ -8996,0 +8997,143 @@`
  (`git diff HEAD~1 HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^@@"` printed `1`).
  P's bytes (sha256 `9a3c6a3fae943328f9ba969b4aae5b474d462b06e7db7a2a79f113d8a391a004`, 8996
  lines) are a raw-byte prefix. Crash matrix after A: sha256
  `915cff1b350c58e94210b97c0db4733fec6eb855adf1fe0868f9eb0532ff4751`, 9139 lines (byte-identical
  to the planning text `44-22-text-a.py`).
- Commit B `b1aa1e3e03f4ab3c40aa43f15f4869a3a98cb21e`: `2 2 tests/suite_estimates.json`,
  `29 0 tests/test_run_service_crash_matrix.py`; one hunk `@@ -9139,0 +9140,29 @@` (`grep -c
  "^@@"` printed `1`); base A. Crash matrix after B: sha256
  `04a2bc6904de4f1a8722d6cda18787132d286a6b7f0c1b38afa40997c3fc77e1`, 9168 lines (byte-identical
  to `44-22-text-b.py`).
- The SUMMARY commit follows, alone.
- Across the plan: `git diff P HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^-[^-]"`
  printed `0`, and `git diff --numstat P HEAD -- tests/test_run_service_crash_matrix.py` printed
  `172	0`.
- Porcelain 268 after each commit and after the gates (270 between staging and each commit: the
  two planned paths). `git show --name-status --format= HEAD` listed exactly
  `M tests/suite_estimates.json` and `M tests/test_run_service_crash_matrix.py` for A and B.
- Hook tokens, `evaluator_registry`, `evaluator_families` and `with .* as monkeypatch` count 0 in
  the crash matrix at A and at B. `ruff check` on the crash matrix only: `All checks passed!` at A
  and B; `ruff format --check --diff` shows only the pre-existing R44-84 hunk
  `@@ -4975,10 +4975,7 @@`.
- Frozen-path diff (`git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml src
  contracts .gitignore schemas; echo EXIT=$?`): `EXIT=0` after A, after B and in Task 3 (b).
- src equalled HEAD (worktree and index) before each crash-matrix and gate (a) run; 0 venv
  python processes before each pytest launch.

### Summary lines, verbatim

- cm-1 (Task 1, text A): `680 passed in 271.46s (0:04:31)`
- cm-2 (Task 2, text B): `681 passed in 272.43s (0:04:32)`
- gate (a): `1327 passed in 625.45s (0:10:25)` (0 failed, 0 errors)
- `tests/test_demo1b_consumption_record.py`: `25 passed in 43.69s`
- purity node: `1 passed in 0.10s`; offline node
  (`tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`):
  `1 passed in 0.55s`
- S9 node: s9-1 `1 passed in 29.39s`, s9-2 `1 passed in 26.85s`
- line-length regression: ll-1-pre `8 passed in 2.47s`, ll-1 `8 passed in 2.36s`, ll-2-pre
  `8 passed in 2.67s`, ll-2 `8 passed in 2.82s`
- Estimates entry after each commit: A `680 passed in 271.46s` (estimates sha256
  `5ef2e67ca052e36eb3c23f2c6ca073e34a66e4ea07c36eabac0d7f1eb9323c7c`), B `681 passed in
  272.43s` (sha256 `26ee3295069dda69bbe3439dd74ceff67eb2afceb0e10fd44efeb779d5c2dc4a`).

### Verdicts and checks

- red-1: `RED VERDICT: PASS 22/22` and `FIRED CHECK: PASS 4/4 []` (16 failing, 4 returning, 2
  restored).
- red-2: `RED VERDICT: PASS 11/11` and `FIRED CHECK: PASS 4/4 []` (5 failing, 4 returning, 2
  restored).
- Each printed `tracked files untouched: True`, `read_text restored: True` and `stores left: []`;
  red-2 also printed `blobs restored: True` and `read_bytes restored: True`. Each printed `entry
  module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py` (T-1-28).
- Commit A: `EDIT CHECK BASE: 0f07a0fd26cfbfa0eab1711e5fc1d334eece4864` and
  `ADDITIVE CHECK A: PASS appended 143` (before the commit, and `--committed` with `HEAD~1:
  0f07a0fd26cfbfa0eab1711e5fc1d334eece4864`).
- Commit B: `EDIT CHECK BASE: b360cf056b5bc376042ed761e9a7c69c71e57bf4` and
  `ADDITIVE CHECK B: PASS appended 29` (before the commit, and `--committed` with `HEAD~1:
  b360cf056b5bc376042ed761e9a7c69c71e57bf4`).
- Each edit check printed `removed lines: 0` and one hunk.
- The § Baseline scratch scripts (`redharness4419.py`, `44-20-estimate.py`,
  `44-20-clean-checkout.py`, `44-21-shard-ceiling.py`, `pr44-probe-a.py`, `44-22-probe-c.py`)
  and both blocks kept their recorded sha256, checked before use and again in Task 3.

### Clean checkout (Task 3 (c), `44-20-clean-checkout.py --final`), key lines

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

### Shard projection (Task 3 (d), `44-22-shard.txt`)

```
anchor: 424281070e shard-6 measured 1957.07 crash-matrix estimate then 33.63 runs 271.46 272.43 max 272.43 projected 2195.87
suite_shards.json shard-6 2923.06 predates the crash matrix and is not used
SHARD CEILING: PASS
```

R44-99's full suite is the real measurement.

## What each finding's fix is

- **PR44-01 (R44-96, R44-100, R44-102, R44-103)** is addressed by
  `test_no_other_tracked_src_module_introspects_frames`, which flags only the listed spellings in
  every tracked src file other than entry (Planner's reading 1):
  - an attribute or name among the 21 `FRAME_INTROSPECTION_NAMES` (`_getframe`, `f_back`,
    `f_locals`, `tb_frame`, `tb_next`, `gi_frame`, `cr_frame`, `ag_frame`, `__traceback__`,
    `exc_info`, `settrace`, `setprofile`, `monitoring`, `call_tracing`, `_current_frames`,
    `_current_exceptions`, `currentframe`, `last_traceback`, `last_exc`,
    `settrace_all_threads`, `setprofile_all_threads`; the last two kept under R44-103);
  - an import of `traceback` or of a listed name;
  - a class pattern (`ast.MatchClass`) whose keyword attributes include a listed name;
  - a call argument, positional or keyword, whose folded string has a listed name or
    `traceback` as a dot-separated part.

  The allowlist `TRACKED_SRC_FRAME_REACH` starts empty. The `string-argument` kind is kept under
  R44-100 and widened to dotted parts under R44-102. How code is told from strings: string
  constants are inspected only as call arguments, so docstrings, comments, messages and paths are
  never sites (leg S-strings returns). Today the sweep flags 0 sites in the 81 other tracked src
  files.
- **Frame and traceback introspection by any other spelling is accepted under R44-102** (an
  orchestrator selection under R44-95, not a developer ruling) as an open-ended residual, on the
  same footing as R44-82. The sweep does not claim it (T-44-119).
- **T-44-113b amended:** 44-21's reach sweep enforces only reach of the entry module object
  (import, attribute, name, star import) and attribute stores, deletes, `setattr` and `delattr` of
  entry globals. It does not cover a subscript store into entry's globals dict reached through a
  frame (PR44-01).
- **T-44-113c:** the listed frame and traceback spellings are flagged by the new sweep;
  `f_globals` stays 44-18's `NAMESPACE_ATTRIBUTES`; `inspect`/`pkgutil`/`pydoc` stay 44-20's;
  computed attribute names stay 44-18's. The R44-82 class and R44-102's residual stay accepted.
- **PR44-02 (R44-97)** is fixed by `test_no_swept_src_file_holds_a_cr_after_crlf_stripping`: no
  tracked src `.py` file holds `b"\r"` after `replace(b"\r\n", b"\n")`. Today 0 of 82 do.
- **T-44-107b amended:** the HEAD-blob node's CR-stripped branch alone passed a CR CR LF drift of
  a file committed raw with CRLF (G1 returns on it in red-2); the new test fails it. The blob test
  is unchanged. Z5, a CRLF-only change to a file committed LF, is accepted under R44-101 (an
  orchestrator selection under R44-95, not a developer ruling; T-44-120): line-ending-only changes
  do not change the token stream or AST.
- **PR44-03 accepted under R44-98** (an orchestrator selection under R44-95, not a developer
  ruling; T-44-118): on CPython 3.13+ line 8497 (`if sys.platform == "win32" and
  sys.version_info[:2] == (3, 12):`) skips the enumeration label-set check (the 3.14 set is a
  stable 7 labels, `pr44-enum-labels.txt`), and the docstring at line 8493 still says "the nine
  enumeration functions are", which is stale for 3.13+. The independent C `os.scandir` reader
  (`_tree_reader_disagreements`) still backs the check, so it does not fail open. No code change;
  neither line was touched.
- **W1:** the draft's Z1-vs-NEWCR leg was dropped (its plant patched only
  `_head_src_python_blobs`, which the new CR test never calls, so it never ran); every returning
  plant leg in red-1 and red-2 now has a non-empty `fired` list.
- **Estimates:** each of A and B refreshes only the crash-matrix entry (`2 2`), selected on the
  same footing as R44-93 (R44-96..R44-99 Scope).

## Planner's readings (repeated; not rulings)

1. The listed spellings and how code is told from strings (above). `_frame_introspection(tree)`
   records `(owner, kind, text)` with kinds `attribute`, `name`, `import`, `pattern` and
   `string-argument`.
2. The `string-argument` kind (R44-100): a literal `getattr(frame, "f_locals")` reads a frame
   without any attribute, name or import; 44-18's dynamic-name rules cover computed names only.
   R44-102 widens it to any dot-separated part (E2, E5); it reads keyword values as well (E6).
3. Vacuity guards: `FRAME_INTROSPECTION_SAMPLES` holds 30 sources; the test asserts every listed
   name has a sample and each sample gives exactly one site. D-helper and D-names fail there;
   D-listing fails at `assert entry_path in ...`. `assert set(FRAME_INTROSPECTION_NAMES) <=
   labels` compares two literals and is not counted as a RED target.
4. What the sweep does not claim: other spellings (R44-102, T-44-119); entry itself (R44-96:
   "other than entry"); `f_globals` (44-18; leg C1 fails the new sweep only through `_getframe`
   and `f_back`); `inspect`/`pkgutil`/`pydoc` (44-20); computed attribute names (44-18); the R44-82
   class (`gc`, `ctypes`, pickle, `operator.attrgetter` and the rest).
5. PR44-02: G1 fails the new test while the blob test returns; G0 returns on both.
   Z5 is accepted under R44-101.
6. PR44-03 (R44-98): no code change (above).

## Rulings applied during execution

None asked and none given. The plan executed under R44-95's delegation and the orchestrator
selections R44-96..R44-103 recorded in `44-RULINGS-REVIEW.md`; each is not a developer ruling.

## Deviations from Plan

1. **`44-22-shard-ceiling.py` was derived with `sed`, not typed with the Write tool.** It is
   `44-21-shard-ceiling.py` with exactly three changes (docstring, the run-file tuple
   `("44-22-cm-1.txt", "44-22-cm-2.txt")`, and the print of two runs instead of three), shown by
   `diff` before use; every check is otherwise unchanged. No repository effect.
2. **red-1 leg order.** The legs ran in § Pre-registered ground truth's order, with S-strings
   after E6; `EXPECTED` is keyed by label, so order does not affect the verdict.
3. Task 1-2 `<verify>` node commands were not run separately; both nodes ran inside cm-1/cm-2
   and gate (a).

## Known Stubs

None.

## Self-Check: PASSED

- Commits A (`b360cf056b`) and B (`b1aa1e3e03`) exist on the branch; each numstat is as planned.
- cm-1/cm-2 read 680/681 passed; gate (a) reads 1327 passed; every RED verdict and Fired check
  is PASS; the clean checkout reads 15/15; the shard ceiling passes.

## Verbatim outputs

### `44-22-red-1.txt`

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
chain: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_chain.py
fixture_run: C:\temp\standars\hayes-verify\src\hayes_verify\demo3_fixture_run.py
recovery: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_recovery.py
LEG F1 getframe f_locals (chain) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.4s)
LEG F2 traceback f_locals (chain) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.5s)
LEG F2 traceback f_locals (fixture_run) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.4s)
LEG C1 f_globals control (chain) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.4s)
LEG F1 getframe f_locals (chain) vs reach: returned; fired ['read'] (0.4s)
LEG F2 traceback f_locals (chain) vs reach: returned; fired ['read'] (0.6s)
LEG F2 traceback f_locals (fixture_run) vs reach: returned; fired ['read'] (0.5s)
LEG T-import (recovery) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.5s)
LEG T-from (recovery) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.4s)
LEG T-getattr (recovery) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.5s)
LEG E1 (chain) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.7s)
LEG E2 (chain) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.6s)
LEG E3 (chain) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.6s)
LEG E4 (chain) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.6s)
LEG E5 (chain) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.6s)
LEG E6 (chain) vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert found == list(TRACKED_SRC_FRAME_REACH), (; fired ['read'] (0.5s)
LEG S-strings (recovery) vs new: returned; fired ['read'] (0.4s)
LEG D-helper emptied vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert len(_frame_introspection(ast.parse(source))) == 1, label; fired [] (0.0s)
LEG D-names f_locals dropped vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert len(_frame_introspection(ast.parse(source))) == 1, label; fired [] (0.0s)
LEG D-listing emptied vs new: AssertionError at test_no_other_tracked_src_module_introspects_frames: assert entry_path in [path.resolve() for path in files]; fired [] (0.0s)
LEG restored new: returned; fired [] (0.4s)
LEG restored reach: returned; fired [] (0.4s)
EXPECTED 22 failing 16 returning 6
RED VERDICT: PASS 22/22
fired F1 getframe f_locals (chain) vs reach ['read']
fired F2 traceback f_locals (chain) vs reach ['read']
fired F2 traceback f_locals (fixture_run) vs reach ['read']
fired S-strings (recovery) vs new ['read']
FIRED CHECK: PASS 4/4 []
tracked files untouched: True
read_text restored: True
stores left: []
```

("returning 6" counts the 2 restored legs; the 4 returning plant legs are the four `fired`
lines.)

### `44-22-red-2.txt`

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
recovery: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_recovery.py
aa4_live_runtime CRLF on disk: True
LEG G1 committed raw CRLF, every CRLF -> CRCRLF vs new-cr: AssertionError at test_no_swept_src_file_holds_a_cr_after_crlf_stripping: assert holding == [], holding; fired ['bytes'] (0.1s)
LEG G1 committed raw CRLF, every CRLF -> CRCRLF vs blob: returned; fired ['blob', 'bytes', 'bytes'] (0.1s)
LEG G2 committed raw CRLF, one docstring CRLF -> CRCRLF vs new-cr: AssertionError at test_no_swept_src_file_holds_a_cr_after_crlf_stripping: assert holding == [], holding; fired ['bytes'] (0.1s)
LEG G3 HEAD LF blob, every CRLF -> CRCRLF vs new-cr: AssertionError at test_no_swept_src_file_holds_a_cr_after_crlf_stripping: assert holding == [], holding; fired ['bytes'] (0.1s)
LEG G5 lone CR inside an LF file's first line vs new-cr: AssertionError at test_no_swept_src_file_holds_a_cr_after_crlf_stripping: assert holding == [], holding; fired ['bytes'] (0.1s)
LEG G0 committed raw CRLF, unchanged vs new-cr: returned; fired ['bytes'] (0.1s)
LEG G0 committed raw CRLF, unchanged vs blob: returned; fired ['blob'] (0.1s)
LEG Z1 CRLF committed raw vs blob: returned; fired ['crlf blob'] (0.1s)
LEG D-listing emptied vs new-cr: AssertionError at test_no_swept_src_file_holds_a_cr_after_crlf_stripping: assert Path(entry.__file__).resolve() in [path.resolve() for path in files]; fired [] (0.0s)
LEG restored new-cr: returned; fired [] (0.1s)
LEG restored blob: returned; fired [] (0.1s)
EXPECTED 11 failing 5 returning 6
RED VERDICT: PASS 11/11
fired G1 committed raw CRLF, every CRLF -> CRCRLF vs blob ['blob', 'bytes', 'bytes']
fired G0 committed raw CRLF, unchanged vs new-cr ['bytes']
fired G0 committed raw CRLF, unchanged vs blob ['blob']
fired Z1 CRLF committed raw vs blob ['crlf blob']
FIRED CHECK: PASS 4/4 []
tracked files untouched: True
read_text restored: True
stores left: []
blobs restored: True
read_bytes restored: True
```

### `44-22-edit-a.txt` and `44-22-edit-b.txt`

```
EDIT CHECK BASE: 0f07a0fd26cfbfa0eab1711e5fc1d334eece4864
HEAD~1: 0f07a0fd26cfbfa0eab1711e5fc1d334eece4864
removed lines: 0 hunks: ['@@ -8996,0 +8997,143 @@ def test_the_enumeration_pins_resolve_what_this_interpreter_has() -> None:']
new sha256: 915cff1b350c58e94210b97c0db4733fec6eb855adf1fe0868f9eb0532ff4751
ADDITIVE CHECK A: PASS appended 143
```

```
EDIT CHECK BASE: b360cf056b5bc376042ed761e9a7c69c71e57bf4
HEAD~1: b360cf056b5bc376042ed761e9a7c69c71e57bf4
removed lines: 0 hunks: ['@@ -9139,0 +9140,29 @@ def test_no_other_tracked_src_module_introspects_frames() -> None:']
new sha256: 04a2bc6904de4f1a8722d6cda18787132d286a6b7f0c1b38afa40997c3fc77e1
ADDITIVE CHECK B: PASS appended 29
```
