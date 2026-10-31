---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-31T04:12:50Z
depth: deep
scope: git diff 6e3b63819a fcf3c5a5cf -- tests (gap plan 44-21, commits 1067953417 A, 99843e7ba8 B, fcf3c5a5cf C)
files_reviewed: 2
files_reviewed_list:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 2
  info: 1
  total: 3
status: issues_found
---

# Phase 44: Gap-Closure Code Review 9 (plan 44-21)

**Reviewed:** 2026-10-31
**Depth:** deep
**Files reviewed:** 2. src is unchanged; I read `run_service_entry.py`, `run_service_chain.py` and
`demo3_fixture_run.py` as the code under test.
**Status:** issues_found (0 Critical, 2 Warning, 1 Info)

## Summary

**Scope.** I reviewed `git diff 6e3b63819a fcf3c5a5cf -- tests`:
- `tests/test_run_service_crash_matrix.py` (+247/-11). The 11 removed lines are exactly B's six (8676, 8677,
  8741, 8742, 8743, 8758) and C's five (8325, 8339, 8387, 8392, 8497).
- `tests/suite_estimates.json` (crash-matrix entry only, `2 2` in each commit, R44-93).

Numstats match the plan: A `117 0`, B `45 6`, C `85 5`. `git diff --quiet 6e3b63819a HEAD -- src pyproject.toml
.gitignore contracts schemas` exits 0. I also read `44-21-PLAN.md` (last `<threat_model>` block: 15 rows, 14
`mitigate`, 1 `accept`), `44-21-SUMMARY.md`, `44-REVIEW-GAPCLOSURE-8.md` and R44-85..R44-95.

**No Critical.** The new sweep closes all five NR44-01 spellings, and every other spelling that reaches the module
object. NR44-02 is closed on a real 3.14 interpreter (679 passed). NR44-03's false failure is gone. There are two
new or remaining defects:
- **PR44-01.** Another tracked module can rebind an entry global without ever reaching the module object. It reads
  `_first_refusal`'s local `namespace` (entry's globals dict) through a frame's `f_locals`. No static test catches
  this (0 of 19). 44-18 flags `f_globals` but not `f_locals`, `f_back` or `tb_frame`.
- **PR44-02.** The new CR-stripped acceptance branch is a fail-open once a CRLF blob is committed, which is the
  case R44-87 was ruled to support. If every CRLF in the file becomes CR CR LF, the file still passes. That is the
  classic Windows text-mode double-write. It doubles the lines and changes the AST.

### Closure of NR44-01..03

| Item | Status | Basis |
|---|---|---|
| NR44-01 (R44-85, R44-92) | **Closed for every spelling that reaches the module object; one route remains (PR44-01)** | I re-read the import, attribute, name and star rules and the global-store and global-setattr rules. Other reach routes are already flagged elsewhere: `.modules` (44-18 builtins sweep), `__dict__`/`vars`/`__globals__`/`f_globals`/computed `getattr`/`import_module` (44-18), entry-name strings (44-20), and `inspect`/`pkgutil`/`pydoc` (44-20). `gc` and the rest of R44-82's class are accepted. entry passes none of its own functions to another module (`pr44-callbacks.txt`), so a `__code__` swap through a callback has no route. The route that is left is frame introspection through `f_locals` (PR44-01). |
| NR44-02 (R44-86, R44-90) | **Closed on 3.14 (measured); 3.13 and 3.11 unmeasured** | `py -3.14 -I -B` (3.14.4) collected 679 nodes, then ran **`679 passed in 320.05s`** (`pr44-314-all.txt`), including the version test, the enumeration-pins test, the new reach sweep, the names pin and the HEAD-blob test. Caveat: the 3.12 venv's pure-Python packages were put on `sys.path` and the compiled `rpds` was replaced by a scratch shim (`pr44-shim/rpds.py`); nothing was installed. The crash matrix has no PEP 701 or PEP 695 syntax, so a 3.11 parse should succeed (`pr44-py311.txt`). The `(3, 11)` and 3.13 rows of `ENUMERATION_ABSENT_BY_VERSION` remain the reviewer's or planner's expectation (disclosed). If either is wrong, one node fails loudly; it does not fail open. |
| NR44-03 (R44-87, R44-91, R44-94) | **Closed for the false failure; the new branch fails open (PR44-02)** | G0 (committed raw CRLF, unchanged) returns. G3 (LF blob, CR CR LF drift) fails. G1 (committed raw CRLF, every CRLF made CR CR LF) **returns**, although the file went from 809 to 1618 lines and its AST differs (`pr44-probe-a.txt`). `RAW_BLOB_SAMPLE_ID` and `STRIPPED_BLOB_SAMPLE_ID` equal `git hash-object --no-filters --stdin` of the two samples. The wording at 8676-8677 and 8741-8743 is now true; it omits PR44-02's case. |

### New-defect sweep (44-21 code)

- **False positives in the other 81 tracked src files: none.** The new sweep flags 0 sites today. Neither the 82
  tracked files nor the untracked Wave 2D src files contain a store, `setattr` or `delattr` of any of the
  13 generic entry globals (`annotations`, `chain`, `json`, `main`, `run`, `store`, `sys`, `terminal`, `recovery`,
  `replay`, `lifecycle`, `Path`, `Final`; `pr44-names.txt`) or any mention of `run_service_entry`. The over-approximation is disclosed (checker I4) and adopted by R44-92.
- **RED legs.** I read `44-21-red-1.py` and `44-21-red-3.py`. Each X leg plants the reviewer's literal spelling in
  recovery and runs both the new and the old test. D1/D1b/D2 disarm the name derivation as claimed. N4-N6 fail at
  44-20's `_enumeration_problems` assertion, not at a new 44-21 assertion. That is correct, but it means the third
  assertion is never the one that fires (the disclosed W2).
- **Fail-open check of C.** `_resolve_if_present` turns a post-import deletion into `_ABSENT is not <object>`, so
  it is still reported (N4). A pre-import deletion on 3.12 is caught by the version test (N2). I found no fail-open.
- **Ordering and flakiness.** None found. The new tests are pure reads, and the 3.14 run used the default order.

### Threat register (44-21, 14 `mitigate` rows)

Each named test exists exactly once with `def <name>(` (6 in the crash matrix plus
`test_no_test_writes_the_real_consumption_record`, `test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line`
and `test_first_party_origin_outside_repo_is_rejected`). `with .* as monkeypatch` counts 0.

- **Enforces as written:** T-44-114 (now measured on real 3.14), T-44-115 (operational pair), T-44-112b,
  T-44-54d, T-44-74b (scratch outputs read, not re-run), T-44-44g, T-44-32h, T-44-89b, T-44-31h, T-44-20b,
  T-44-21b and T-44-83b. T-44-116 is `accept` under R44-88.
- **T-44-113b overstates.** Its boundary says "no store of any entry global, from another tracked module by any
  binding form", and its component lists "a check predicate ... or any of entry's 93 globals". The named test does
  not enforce that against a store into entry's globals dict reached through a frame (PR44-01).
- **T-44-107b's residual is incomplete.** It discloses only "a CRLF-only change to a file committed LF". It also
  passes a non-CRLF-only change (CR CR LF) to a file committed CRLF (PR44-02).

---

## Warnings

### PR44-01: An entry global can be rebound from another tracked module through `f_locals` of `_first_refusal`'s frame, past every static test (WARNING)

**File:** `tests/test_run_service_crash_matrix.py:8799-8838` (`_entry_reach`), `:8856`
(`test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals`), `:5820` (`NAMESPACE_ATTRIBUTES =
("__dict__", "__globals__", "f_globals")`); T-44-113b. Code under test: `src/hayes_verify/run_service_entry.py:439-444`
(`namespace = globals()` held as a local), `:603-605` (`_pinned_file_digest_matches` calls `chain.sha256_hex`).

**Issue.**
- Under R44-92, the 44-21 sweep detects a rebinding only if it either reaches the module object (by name, import or attribute
  `run_service_entry`) or stores an attribute or `setattr` name that is an entry global. The fix assumed that rebinding an entry global
  needs the module object.
- It does not. `_first_refusal` keeps entry's globals dict in a local, `namespace`. Every predicate it dispatches
  runs below that frame, and the predicates call other tracked modules: `chain.sha256_hex` from
  `_pinned_file_digest_matches` and `_bound_files_pinned`, and `fixture_run.document_kind_of` from
  `_applicability_bound` and `_pinned_records_bound`.
- A function in either module can walk up the stack and do
  `frame.f_locals.get('namespace')['_pinned_records_bound'] = lambda *arguments: True`. That is a subscript store
  into entry's globals. It does not name entry, uses no attribute store, `setattr`, `__dict__`, `vars`, `f_globals`
  or `.modules`, and the only strings are `'namespace'`, `'_PINNED_CHECKS'` and the predicate name.
- Getting the frame needs no flagged name: `sys._getframe(1)`, or `error.__traceback__.tb_frame` from any caught
  exception. 44-18 lists `f_globals` as a namespace attribute but not `f_locals`, `f_back` or `tb_frame`.
- R44-82's accepted class names pickle, string.Formatter, operator.attrgetter, functools, gc, ctypes and built
  strings. Frames are not in it, and 44-18 already treats frame namespaces as in scope (`f_globals`).

**Evidence** (`pr44-probe-a.txt`, verbatim; each leg appended to the named module's text on a held MonkeyPatch, run
against all 19 zero-argument src-reading crash-matrix tests):
```
SUMMARY F1-getframe-f_locals (chain): 0 of 19 static tests fail: 
SUMMARY F2-traceback-f_locals (chain): 0 of 19 static tests fail: 
SUMMARY F2-traceback-f_locals (fixture_run): 0 of 19 static tests fail: 
SUMMARY C1-control-f_globals (chain): 2 of 19 static tests fail: test_no_other_src_module_has_unlisted_dynamic_name_access; test_no_tracked_src_module_has_unlisted_dynamic_name_access
SEMANTIC before: PR44-X | _PINNED_CHECKS call: SVC_APPLICABILITY_FILE_DIGEST_MISMATCH | entry._pinned_records_bound rebound: True | after: None | restored: True | chain restored: True
```
In the semantic line, the F2 text runs inside `chain.sha256_hex` during a real
`entry._first_refusal(entry._PINNED_CHECKS, b"{}")`. Afterwards entry's `_pinned_records_bound` is rebound, so a
table naming it returns `None` for `b"not json"` where it returned `PR44-X` before. Everything was restored.

**Recommended disposition: fix, test-only, additive (no ruling needed beyond R44-95's "fix where test-only").**
- Add `FRAME_INTROSPECTION_NAMES = ("_getframe", "f_back", "f_locals", "tb_frame", "tb_next", "gi_frame",
  "cr_frame", "ag_frame", "__traceback__", "exc_info", "settrace", "setprofile", "monitoring", "call_tracing")`.
- Add a sweep `test_no_other_tracked_src_module_introspects_frames` over `_tracked_src_python_files()`, entry
  excluded. It flags any `ast.Attribute`, `ast.Name` or import alias in that set, any `import traceback` or
  `from traceback import ...`, and any `from sys import _getframe`. Use an empty allowlist
  `TRACKED_SRC_FRAME_REACH = ()`.
- Today this has 0 sites: a grep of the 82 tracked src files finds these words only in docstrings and path strings.
- Add RED legs F1, F2 (chain) and F2 (fixture_run), each failing the new test, plus a restored leg.
- Amend T-44-113b to name this test and to state that the reach sweep alone does not cover frame access.
- The structural fix would be not holding `globals()` in a local in `_first_refusal`, but that is a src change and
  outside this milestone's test-only gap plans.

### PR44-02: The CR-stripped acceptance branch passes a CR CR LF drift of a file committed CRLF (WARNING)

**File:** `tests/test_run_service_crash_matrix.py:8756-8759` (the line-8758 comparison
`if blobs[relative] not in (digest, _raw_blob_id(path))` with `data = path.read_bytes().replace(b"\r\n", b"\n")`);
the docstring at `:8741-8743`; T-44-107b.

**Issue.**
- The stripped digest is accepted for every blob, including a blob that itself contains CRLF.
- R44-87 opened exactly that case: under `core.autocrlf=false`, a src file committed as it sits on disk is a raw
  CRLF blob. Here `strip(W) == B` holds whenever `W` is `B` with each `\r\n` written as `\r\r\n`. Writing
  CRLF-containing text through a Windows text-mode handle produces that.
- The drifted file reads differently to every sweep and to the interpreter. Universal newlines turn the lone CR
  into a line break, so the line count doubles and every multi-line string constant changes. The node passes.
- With an LF blob the hole cannot occur: `strip(W)` would keep a CR that `B` lacks (G3 fails). So the defect is
  confined to the configuration 44-21 was written to support.
- It is latent today: all 82 HEAD src blobs are `i/lf` (one `i/none`), and none has a CR left after stripping
  (`pr44-lonecr.txt`: `0`).
- Only a whole-file doubling slips through. A single doubled line end fails (G2), because the stripping also
  normalises every other CRLF.

**Evidence** (`pr44-probe-a.txt`, verbatim; `aa4_live_runtime.py` is CRLF on disk; its HEAD blob is replaced on a
held MonkeyPatch by the id of its raw bytes, simulating "committed raw", and `Path.read_bytes` returns the drift):
```
LEG G0 committed raw CRLF, unchanged: returned; fired ['blob'] (0.1s)
LEG G1 committed raw CRLF, every CRLF -> CRCRLF: returned; fired ['blob', 'bytes', 'bytes'] (0.1s)
LEG G2 committed raw CRLF, one docstring CRLF -> CRCRLF: AssertionError at test_every_swept_src_file_matches_its_head_blob: assert drifted == [], drifted; fired ['blob', 'bytes', 'bytes'] (0.1s)
LEG G3 HEAD LF blob, every CRLF -> CRCRLF: AssertionError at test_every_swept_src_file_matches_its_head_blob: assert drifted == [], drifted; fired ['bytes', 'bytes'] (0.1s)
G1: stripped id == committed raw id: True; universal-newline text equal: False; lines 809 -> 1618; ast.dump equal: False
```

**Recommended disposition: fix, test-only, additive.**
- Add `test_no_swept_src_file_holds_a_cr_after_crlf_stripping`. For every path in `_tracked_src_python_files()`,
  it asserts `b"\r" not in path.read_bytes().replace(b"\r\n", b"\n")`. That is 0 hits today, and it is the
  property 44-20's own comment already claims ("no file has a lone CR after normalising").
- In the hole case, `strip(W)` must contain the CRs that `B` has, so this test fails, while Z1 (raw CRLF
  unchanged) still passes.
- Add RED legs G1 (fails the new test), G0 and Z1 (return), and a restored leg.
- Extend T-44-107b's residual to state this case and name the new test.
- Alternative: a named one-line edit of 8758 that accepts the stripped digest only when `b"\r" not in data`. It
  is non-additive, so it needs a named-line ruling like R44-87. Prefer the additive test.

## Info

### PR44-03: On 3.13+ the enumeration label-set check is skipped although the set is stable and measured; the docstring still says "nine" (INFO)

**File:** `tests/test_run_service_crash_matrix.py:8492-8508` (docstring "the nine enumeration functions are
labelled as on win32"; line 8497 `if sys.platform == "win32" and sys.version_info[:2] == (3, 12):`).

**Issue.**
- On 3.14 the set is 7 labels, measured: `os.walk` and `pathlib.WindowsPath.{glob, is_dir, iterdir, relative_to,
  rglob, with_segments}` (`pr44-enum-labels.txt`). Skipping the check means no node asserts which enumeration
  functions are code-pinned on 3.13+.
- On 3.14 `rglob` enumerates through the `glob` module's private globber, and `ENUMERATION_ABSENT_FROM_3_13` does
  not pin it. The independent C `os.scandir` reader is still the backstop (`_tree_reader_disagreements`), so I
  found no fail-open.
- The skip itself is disclosed (I2). The docstring's "nine" is stale for 3.13+.

**Recommended disposition: accept, with the record corrected.** The backstop holds and the skip is disclosed. A
named edit at 8497 would buy little. If a later plan touches this test, it could pin the measured 3.14 set of 7
under `>= (3, 13)` instead of skipping.

---

## Evidence files

Scratchpad: `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/`

| Script | Output | What |
|---|---|---|
| `pr44-probe-a.py` (reuses `redharness4419.py`, prefix `pr44-a-`) | `pr44-probe-a.txt` | F1/F2/F2(fixture_run)/C1 x 19 static tests (76 legs); the semantic dispatch line; G0-G4 and the G1/G2 text/AST comparison |
| `pr44-run314.py` + `pr44-shim/rpds.py` + `pr44-empty.ini` | `pr44-314-collect.txt` (`679 tests collected`), `pr44-314-all.txt` (`679 passed in 320.05s`) | the crash matrix on `py -3.14 -I -B` (3.14.4). Run 1 (`pr44-314-all-run1-temp-denied.txt`) errored at setup only because the system temp root is denied, so run 2 used `PYTEST_DEBUG_TEMPROOT` in scratch. No `--basetemp`, no cache provider, no bytecode; prints `hayes_verify from C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` |
| `pr44-enum-labels.py` | `pr44-enum-labels.txt` | enumeration labels on 3.14 (7) and 3.12 (9) |
| `pr44-py311.py` | `pr44-py311.txt` | no PEP 701/695 syntax in the crash matrix |
| `pr44-names.py` | `pr44-names.txt` | the 93 entry globals; the 13 generic, non-underscore ones listed above |
| `pr44-callbacks.py` | `pr44-callbacks.txt` | entry passes none of its functions to another module |
| `pr44-lonecr.py` | `pr44-lonecr.txt` | `tracked src .py: 82 with a CR after stripping: 0` |

Run conditions:
- Probe A printed `entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py` (T-1-28),
  `tracked files untouched: True`, `read_text restored: True`, `stores left: []`, `blobs restored: True` and
  `read_bytes restored: True`.
- Only one test process ran at a time. The venv process count was 0 before probe A.
- `git diff --quiet HEAD -- src tests/test_run_service_crash_matrix.py tests/suite_estimates.json` exits 0.
- Porcelain read 268 before this file was written; this file makes it 269.

_Reviewed: 2026-10-31T04:12:50Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
