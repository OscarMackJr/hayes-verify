---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-30T23:11:27Z
depth: deep
scope: git diff f0a07eaabf a3c2c02609 -- tests (gap plan 44-20, commits 6e5e224076 A, 9e7c4211c1 B, 345e9d0060 C, 309e8822d4 D, a3c2c02609 E)
files_reviewed: 2
files_reviewed_list:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 3
  info: 2
  total: 5
status: issues_found
---

# Phase 44: Gap-Closure Code Review 8 (plan 44-20)

**Reviewed:** 2026-10-30
**Depth:** deep
**Files reviewed:** 2. The src modules are unchanged; I read them as the code under test.
**Status:** issues_found (0 Critical, 3 Warning, 2 Info)

## Summary

**Scope.** I reviewed `git diff f0a07eaabf a3c2c02609 -- tests`:
- `tests/test_run_service_crash_matrix.py`: +1206/-7. The 7 removed lines are exactly commit D's five (R44-76/R44-79)
  and commit E's two (R44-80).
- `tests/suite_estimates.json`: only the crash-matrix entry changed.

I also read `44-20-PLAN.md` (the threat register in its last `<threat_model>` block, 20 rows: 19 `mitigate`, 1 `accept`), `44-20-SUMMARY.md`,
`44-REVIEW-GAPCLOSURE-7.md` and R44-75..R44-84.

**I found no Critical.** Every MR44 item is closed for the spellings and states its ruling named, with one exception:
- **R44-81 is only partly closed (NR44-01).** The cross-module sweep follows entry aliases only through `import`
  and plain `Y = X` assignments, and it flags names on any base only for the four tables and `_first_refusal`.
  Five ordinary spellings rebind a check *predicate* in entry from `run_service_recovery.py` and pass all 17
  src-reading static tests. `_first_refusal(_PINNED_CHECKS, data)` then dispatches to the rebound predicate.
  T-44-113 says "any entry global".

There are two new defects:
- **NR44-02.** The import-time pins added for MR44-03 read CPython 3.12-only pathlib internals. On 3.11 (allowed by
  `requires-python = ">=3.11"`) and on 3.13+, the whole crash-matrix module fails to import.
- **NR44-03.** The HEAD-blob node's CRLF handling is not "git's autocrlf clean conversion" in this repository, because
  `.git/config` sets `core.autocrlf=false`. Committing any CRLF src file makes the node fail permanently, even with
  src committed.

### Closure of MR44-01..08 and R44-81

| Item | Status | Basis |
|---|---|---|
| MR44-01 | **Closed** | Red-1 M1, M1b, M1c and G fail the two new nodes. My variants E-for-alias (`for space in (globals(),)`) and E-default-alias (`def f(space=globals())`) are caught by 44-18's `globals` rule, which flags every `globals()` that is not directly constant-keyed. Entry has no route to its namespace that both 44-18 and 44-20 miss. |
| MR44-02 (named spellings) | **Closed** | Red-1 M2-M6 fail. My variants E-pkgutil-as (`import pkgutil as p`), E-locate-from (`from pydoc import locate as l`) and E-modules-concat (`getattr(sys, 'mod' + 'ules')`) fail `test_the_entry_module_has_no_dynamic_resolution_reach`. The open-ended remainder is R44-82's and I do not raise it. |
| MR44-03 | **Closed** | `_independent_case_tree` uses only the `os.scandir` and `io.open` captured at import and C `DirEntry` methods. So a leaked Python-level filter cannot hide a stray from both readers while the leak persists after undo. Red-3 B (none, scandir, rglob and selector on rows 2, 25 and 87), B-undone and G1 match this reading. A symlink or junction stray is skipped by the independent reader but listed by `_case_tree_entries`, so `_tree_reader_disagreements` fails closed. The disclosed residual is "written and removed within one invocation". |
| MR44-04 (R44-76/R44-79) | **Closed** | All five disk globs now read `_tracked_run_service_files()` (commit D: 5 lines, `5 5`). The subset lines are tautological by construction (disclosed). `test_the_tracked_run_service_files_are_pinned` is the independent pin. |
| MR44-05 (incl. R44-80) | **Closed, with a defect** | The import-closure node pins 17 modules, all tracked, and the walk imports nothing (`nr44-probe-b.txt`: `modules imported by the closure walk: []`). The HEAD-blob node fails on a staged or unstaged edit, add or delete (red-5 Y1-Y3). Its CRLF handling is wrong for this repository's config (NR44-03). |
| MR44-06 | **Closed** | `type(Path()) is PATH_CLASS` and `_platform_path_class() is PATH_CLASS` compare with the import-time class. Red-1 P1 fails here while 44-18's chain test returns. |
| MR44-07 | **Closed** | The frozen copies come from the source literal through `ast.literal_eval`, as a `MappingProxyType` of tuples. The literal and use-site pins hold. The new successors read the frozen copies. 44-19's successors still read the live tables (disclosed). |
| MR44-08 | **Closed** | `_residue_keyed_phantom` keys on whether the baseline run directory exists, with no counter. The blindness assertion moved to its own node. Red-2 B2', K0 and S match. |
| R44-81 | **Partly closed** | X1-X8 fail (red-1). The five spellings in NR44-01 pass every static test. |

### Threat register (44-20 `mitigate` rows)

I checked all 34 test names cited in the register (31 in the crash matrix, 3 in other files). Each exists exactly once with `def <name>(`. That covers every
row-named crash-matrix node, plus `test_no_test_writes_the_real_consumption_record`,
`test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line` and
`test_first_party_origin_outside_repo_is_rejected`.

- **Enforces as written:** T-44-97b, T-44-96b, T-44-100b, T-44-108, T-44-109, T-44-110, T-44-111, T-44-112, T-44-74,
  T-44-54c, T-44-44f, T-44-32g, T-44-89, T-44-31g, T-44-20, T-44-21 and T-44-83. The scratch-script rows were not
  re-run; I read their recorded outputs.
- **T-44-113 overstates what it enforces.** Its component reads "any entry global by an attribute store", but
  `test_no_other_tracked_src_module_rebinds_an_entry_global` enforces that only for an alias it can follow, or for
  the five `ENTRY_REBINDING_NAMES` (NR44-01).
- **T-44-107 is enforced, but its stated equivalence is false here.** It says "equivalent to git's autocrlf clean
  conversion", which does not hold under this repository's config (NR44-03).

---

## Warnings

### NR44-01: Five alias spellings rebind an entry check predicate from another tracked module past every static test (WARNING)

**File:** `tests/test_run_service_crash_matrix.py:7842-7913` (`_entry_rebinding`), `:7832-7838`
(`ENTRY_REBINDING_NAMES`); `44-20-PLAN.md` T-44-113.

**Issue.**
- `_first_refusal` dispatches through `namespace[predicate_name]` (`FIRST_REFUSAL_SOURCE`). Rebinding a predicate
  global in entry, such as `_pinned_file_digest_matches`, changes what the pinned
  `_first_refusal(_PINNED_CHECKS, data)` call runs, just as rebinding the table does.
- `_entry_rebinding` sees an attribute store on entry in only two cases:
  - its base is an alias bound by an `import` or by a plain `ast.Assign` of an alias;
  - its attribute is one of the four tables or `_first_refusal`.
- Each of these, appended to `run_service_recovery.py`, passes all 17 crash-matrix tests that read src, including
  the new R44-81 sweep:

  | Leg | Spelling | Why it is missed |
  |---|---|---|
  | X-annassign | `target: object = module` then `target._pinned_file_digest_matches = ...` | `AnnAssign` is not followed |
  | X-parameter | `def _nr_poison(target): target._pinned_file_digest_matches = ...` called with the module | a parameter is not an alias |
  | X-for | `for target in (run_service_entry,): ...` | a loop target is not followed |
  | X-package | `import hayes_verify as package` then `package.run_service_entry._pinned_file_digest_matches = ...` | `ast.unparse` of the base is not the dotted entry name, and no string is involved |
  | X-walrus | `(target := run_service_entry)._pinned_file_digest_matches = ...` | `NamedExpr` is not followed |

- The control X-annassign-table (the same `AnnAssign` alias storing `_PINNED_CHECKS`) is caught by the any-base rule.
  The gap is therefore the name list, not the harness.
- This is not R44-82's dynamic-resolution class: these are plain attribute stores, which is R44-81's class.

**Evidence** (`nr44-probe-a.txt`, verbatim):
```
SUMMARY X-annassign: 0 of 17 static tests fail: 
SUMMARY X-parameter: 0 of 17 static tests fail: 
SUMMARY X-for: 0 of 17 static tests fail: 
SUMMARY X-package: 0 of 17 static tests fail: 
SUMMARY X-walrus: 0 of 17 static tests fail: 
SUMMARY X-annassign-table: 1 of 17 static tests fail: test_no_other_tracked_src_module_rebinds_an_entry_global
SEMANTIC first_refusal with rebound predicates returns: None calls: ['_pinned_file_readable', '_pinned_file_digest_matches', '_pinned_records_bound']
```
The semantic line rebinds the three `_PINNED_CHECKS` predicates on a held `MonkeyPatch`. `_first_refusal` calls each
rebound predicate and returns no refusal.

**Fix (additive).** Flag an attribute store, delete or `setattr` name on **any** base when the name is an entry global.
Use the live set `{name for name in vars(entry) if not name.startswith("__")}`, or at least every predicate in
`CHECK_TABLE_PREDICATES` plus `_seal`, `run` and `main`. Also flag every binding of `run_service_entry` (import alias
or `.run_service_entry` attribute load) as an `import` kind with an empty allowlist, so that any reach of the module
object from another tracked file is pinned. Add the five legs above as RED legs. Correct T-44-113 to name what is
enforced.

### NR44-02: 44-20's import-time enumeration pins need CPython 3.12 pathlib internals; the crash-matrix module fails to import on 3.11 and 3.13+ (WARNING)

**File:** `tests/test_run_service_crash_matrix.py:8317-8340` (`STDLIB_ENUMERATION_GLOBALS` with
`("pathlib", "_make_selector")`; `PATH_CLASS_ENUMERATION_METHODS` with `_make_child_relpath`, `_scandir` and
`with_segments`; both resolved at module level); `pyproject.toml:10` `requires-python = ">=3.11"`.

**Issue.**
- `STDLIB_ENUMERATION_AT_IMPORT` and `PATH_CLASS_ENUMERATION_AT_IMPORT` are dict comprehensions that run at module
  import. `_resolve` and `getattr` raise `AttributeError` on a missing attribute.
- On 3.13+, `pathlib._make_selector`, `Path._make_child_relpath` and `Path._scandir` do not exist. On 3.11,
  `Path.with_segments` does not exist (it was added in 3.12).
- So on any supported interpreter other than 3.12, collection of the entire file errors, not just these nodes. That
  is all 675 crash-matrix nodes, including the SC5 and governance pins.
- Before 44-20, the module-level pins used only public attributes (`WindowsPath.open`/`stat`, `io.open`,
  `os.stat`).

**Evidence** (`nr44-pyver.txt`, verbatim):
```
(3, 14)
pathlib._make_selector False
PATH_CLASS._make_child_relpath False
PATH_CLASS._scandir False
PATH_CLASS.with_segments True
(3, 12)
pathlib._make_selector True
PATH_CLASS._make_child_relpath True
PATH_CLASS._scandir True
PATH_CLASS.with_segments True
```

**Fix (additive).** Resolve the private names tolerantly. One way: a module-level
`_resolve_if_present(module, dotted)` returning `_ABSENT`, and compare `_ABSENT` with `_ABSENT` in
`_enumeration_problems`. The independent tree reader is the real backstop and needs none of them. Alternatively,
record that the suite supports only CPython 3.12 and pin it with a node asserting `sys.version_info[:2] == (3, 12)`,
so the restriction is visible rather than a collection error.

### NR44-03: The HEAD-blob node's CRLF normalisation is not this repository's clean conversion; a committed CRLF src file fails it permanently (WARNING)

**File:** `tests/test_run_service_crash_matrix.py:8737-8760` (`data = path.read_bytes().replace(b"\r\n", b"\n")`),
the docstring at `:8741-8743` and the section comment at `:8676-8679`; `44-20-PLAN.md` T-44-107; `44-20-SUMMARY.md`
("equivalent to git's autocrlf clean conversion").

**Issue.**
- `.git/config` sets `core.autocrlf=false`, which overrides the system `true`. Git's clean conversion here is
  therefore the identity.
- `git hash-object` of each of the 7 `w/crlf` src files differs from its HEAD blob. Git reports them clean only
  because of the stat cache. The scratch line `SRC WORKTREE EQUALS HEAD: True` rests on that cache.
- The node passes today only because every HEAD src blob is LF (`i/lf` for 81 files) and it strips CR from the
  working bytes.
- Committing any src file as it sits on disk in CRLF form stores a CRLF blob under this config. That includes an
  edit to one of the 7 files, or a new file written by a Windows tool. The node then normalises the working bytes to
  LF, cannot match the CRLF blob, and fails with the file listed as drifted, although src is committed and unchanged.
- The disclosed remedy ("commit src before running the crash matrix or gate (a)") does not clear this failure. The
  governed full suite would fail on it.

**Evidence** (`nr44-probe-a.txt`, verbatim):
```
GIT src/hayes_verify/aa4_live_runtime.py autocrlf(local)= false HEAD= 1e2c3a6dcce754807036fd08aa03ccfae3dfb499 hash-object(repo filters)= d1d7717c7f2ee2d78c19eedf456072b43438cfab
raw CRLF blob id: d1d7717c7f2ee2d78c19eedf456072b43438cfab CRLF in bytes: True
LEG CRLF-committed vs test_every_swept_src_file_matches_its_head_blob: AssertionError at test_every_swept_src_file_matches_its_head_blob: assert drifted == [], drifted; fired ['crlf blob'] (0.1s)
LEG restored test_every_swept_src_file_matches_its_head_blob: returned; fired [] (0.1s)
```
The CRLF-committed leg replaces only that file's HEAD blob id, on a held `MonkeyPatch` of `_head_src_python_blobs`,
with the id of its unmodified on-disk bytes. That simulates committing the file as-is.

**Fix.** Accept either form: compute the digest of the raw bytes and of the CRLF-normalised bytes, and treat the file
as matching if either equals the blob. This keeps the disclosed CRLF-only blind spot and removes the false failure.
Correct the "git's autocrlf clean conversion" wording in T-44-107 and the SUMMARY: under this repository's config,
git's clean conversion is the identity. The change touches 44-20's own node, so it needs a ruling like R44-80.

## Info

### NR44-04: The standing hazard now sits in the governed full suite with no pre-flight (INFO)

**File:** `tests/test_run_service_crash_matrix.py:8737`; R44-78.

**Issue.**
- The full suite ordered by R44-78 takes about 5.5 h in 6 shards. It now contains a node that fails when:
  - a tracked src file differs from HEAD (disclosed);
  - a CRLF src file has been committed (NR44-03).
- Today src has only the two untracked Wave 2D entries (`git status --porcelain -- src`), and they do not affect the
  node.
- A failure would surface only in the crash-matrix shard, hours in.

**Fix.** Before launching the governed run, run
`./.venv/Scripts/python.exe -m pytest "tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob"`
as a pre-flight (about 1 s plus collection), and record its line.

### NR44-05: `_head_src_python_blobs` and the blob test assume a SHA-1 object store (INFO)

**File:** `tests/test_run_service_crash_matrix.py:8757`.

**Issue.** The digest is hard-coded as `hashlib.sha1(b"blob %d\0" ...)`. In a SHA-256 repository, every file reads as
drifted. This repository is SHA-1, so nothing fails today.

**Fix.** None needed now. A successor could use `git rev-parse --show-object-format`, or compare through
`git hash-object --no-filters --stdin`. Either adds a pinned subprocess use, so it needs a ruling.

---

## Evidence files

Scratchpad: `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/`

| Script | Output | Legs |
|---|---|---|
| `nr44-probe-a.py` (reuses `redharness4419.py`, prefix `nr44-a-`) | `nr44-probe-a.txt` | 6 entry legs (E-pred-seal, E-for-alias, E-default-alias, E-pkgutil-as, E-locate-from, E-modules-concat) and 6 recovery legs (X-annassign, X-parameter, X-for, X-package, X-walrus, X-annassign-table), each against all 17 src-reading zero-argument crash-matrix tests (204 legs); the semantic dispatch line; the git hash-object lines; CRLF-committed and its restored leg |
| `nr44-probe-b.py` | `nr44-probe-b.txt` | the closure walk's `sys.modules` delta; the enumeration pin tuples |
| (command line, `py -3.14 -I` and the venv) | `nr44-pyver.txt` | pathlib attribute presence on 3.14 and 3.12 |

The run conditions were as follows.
- Both probes printed `entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py` (T-1-28),
  `tracked files untouched: True`, `read_text restored: True` and `stores left: []`. Probe A also printed
  `blobs restored: True`.
- They ran only after the venv process count read `0`. I ran no pytest.
- `git diff --quiet -- src tests/test_run_service_crash_matrix.py tests/suite_estimates.json` exits 0.
- Porcelain read 268 before this file was written; this file makes it 269.

_Reviewed: 2026-10-30T23:11:27Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
