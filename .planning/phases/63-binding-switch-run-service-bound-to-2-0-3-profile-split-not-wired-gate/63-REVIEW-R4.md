---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
round: 4
scope: gap plan 63-09 (diff b800a9190a..ca914aceb5; C63-9a ca914aceb5)
reviewed: 2026-11-24T00:00:00Z
depth: standard
files_reviewed: 1
files_reviewed_list:
  - tests/test_ems_v2_run_records_purity.py
findings:
  critical: 0
  warning: 2
  info: 2
  total: 4
status: issues_found
---

# Phase 63: Code Review Report, Round 4 (gap plan 63-09)

**Reviewed:** 2026-11-24
**Depth:** standard, plus read-only cross-reads of `src/hayes_verify/ems_v2_run_records.py` (the
pinned builder), `tests/test_aa4_launcher_purity.py:67-73` (`_require_in_repo`), 63-09-PLAN.md
(threat register T-63-100..T-63-120), 63-09-SUMMARY.md, 63-08-SUMMARY.md, 63-REVIEW-R3.md and
63-REVIEW-RULINGS.md § RV14-RV19
**Files Reviewed:** 1, read in full against the diff `b800a9190a..ca914aceb5`
**Status:** issues_found

## Summary

All measurement was done with `./.venv/Scripts/python.exe` (3.12.10), in memory or on scratch
copies. The scratch scripts are `63-R4-mkrepo.sh`, `63-R4-mkrepo2.sh` and `63-R4-probe1.py` to
`63-R4-probe5.py`, in the session scratchpad `p63/`. Their outputs are in the `63-R4-*.txt` files
beside them. The builder and the ruling record were only read. After every probe their sha256
values were still `bedd48b5...ce9d3` and `2986d5fd...126f`, and the full `-uall` porcelain count
was still 292. The purity file was run once, by the exact command, after the process check
printed 0. The result was `60 passed in 1.45s`, exit 0.

**Baseline reproduced.**
- The builder's raw sha256 equals `BUILDER_BYTE_SHA256`, and its parsed-code digest equals
  `BUILDER_AST_SHA256`.
- `_ruled_byte_lines` returns 1 and `_ruled_pin_lines` returns 1.
- The HEAD blob of the record equals the working-tree bytes.
- The purity file is `23d8c6ea...c0e8`, as the SUMMARY states.
- The smuggled bytes hash to `71cfaccc...4f72`, which is the SUMMARY's `SMUGGLE_BYTE`.

**The byte pin holds against every new path-level route probed.** The pinned bytes and the
imported bytes cannot differ through:
- a zip or plain-directory shadow on `sys.path` (which includes `.pth` ordering);
- a junction;
- case aliasing.

The reason is that `_mod_bytes()` and the import both reach the file through the same filesystem
resolution. Every alternative loader or earlier path entry changes `rr.__file__`, and the sibling
identity test (`:207`) refuses that. RV18's two routes (the `.pyc` and import-time rebinding)
remain open as carried, and they are not re-reported here.

**The RV19 git read is weaker than its wording.** It fails closed when git, the repository or the
blob is missing. However, a replace ref, or a `GIT_DIR` pointing at another repository, makes a
record that was never committed in this repository satisfy both ruled-line checks. Neither leaves
a trace in the working tree (CR63R4-WR-01). The git leg that T-63-105 names as its enforcing check
ignores the argv. Because of that, a reader that takes the index or the working tree through a
subprocess passes both pin tests (CR63R4-WR-02).

## Findings by question

1. **The byte pin.** Refuted as a new route; RV18 is carried.
   - **Path read vs load.** `_mod_bytes` reads `MOD_PATH`. The import loads `rr.__spec__.origin`,
     which equals `MOD_PATH` (P1). They cannot diverge unless `rr.__file__` moves, and the sibling
     identity assertion at `:207` catches that move.
   - **Zipimport.** A zip earlier on `sys.path` gives `__file__` = `...63-R4-shadow.zip\hayes_verify\...`.
     `resolve()==MOD_PATH` is False (P4), so the identity test fails closed.
   - **Namespace or `.pth` ordering.** A plain directory shadow earlier on `sys.path`, which is what
     a `.pth` entry produces, gives a different `__file__`. `resolve()==MOD_PATH` is False (P4), so
     the identity test fails closed.
   - **Symlink or junction.**
     - `Path.resolve()` follows a junction to its target (P4).
     - Reading through the junction gives the same bytes the import would load.
     - A junction pointing out of the repo is refused by `_require_in_repo`.
     - A junction pointing within the repo cannot make the pinned bytes and the loaded bytes
       differ.
   - **Case aliasing.** An upper-cased `MOD_PATH` exists, `resolve()` normalises it to the same
     path, and the bytes are equal (P1). This is no fail-open and no false red.
   - **Coverage gap, still carried.** The identity check lives only in the sibling test (CR63R3-IN-02,
     T-63-120). `-k bytes` alone does not check identity.
   - **Swapping the file between import and the read.** This needs code running inside the pytest
     session, which is the RV18 import-time class. It is noted and not re-reported.
2. **The git read.**
   - **It fails closed.** A nonexistent `GIT_DIR` raises `CalledProcessError` (P2-C). A missing git
     or a missing blob raises `FileNotFoundError` or `CalledProcessError`, as T-63-106 accepts.
   - **`GIT_INDEX_FILE` and `GIT_WORK_TREE`.** Pointing them at scratch has no effect on
     `HEAD:<path>`, and the blob still equals the record (P1-P4). Refuted.
   - **`GIT_DIR`.** It overrides `-C`, so another repository's record satisfies both checks (P2-A,
     P2-B). Confirmed, CR63R4-WR-01.
   - **Replace refs.** `cat-file blob` honours `refs/replace/*` by default, so an uncommitted
     substitution satisfies both checks (P2-A, with the control P2-A+`GIT_NO_REPLACE_OBJECTS`).
     Confirmed, CR63R4-WR-01.
   - **`safe.directory`.** Under a dubious-ownership refusal git exits non-zero and `check=True`
     raises, so it fails closed. This was not measured, because ownership cannot be changed safely.
   - **A different worktree.** `-C` with REPO_ROOT taken from the test file's location reads that
     checkout's HEAD. That is consistent with `MOD_PATH` from the same root.
   - **Partial clone and lazy fetch.** Refuted for this repository, because `extensions.partialClone`
     is unset.
   - **Windows safety.**
     - The argv is a list and no shell is used.
     - `HEAD:` uses forward slashes, which git accepts.
     - `list2cmdline` would quote a REPO_ROOT that contains spaces.
     - A `git.exe` planted in the cwd is not picked up: P3 ran with and without
       `NoDefaultCurrentDirectoryInExePath`, and both runs used the real git.

     Refuted.
3. **Load-bearing legs.**
   - **The smuggle leg is genuine and faithful to CR63R3-CR-01.** It uses the same codec and the
     same `\u000a` comment form, with `STAMP` as the existing builder name. `compile(bytes)` holds
     the `'SMUGGLED'` constant and `compile(text)` does not (P2-S).
   - **The comment leg is genuine.**
   - **The record-drop leg is genuine.**
   - **`subprocess.run` is restored and asserted** (`:1357`).
   - **The git leg's RED (h) reproduces** (P6, the direct working-tree mutant fails). The leg does
     not prove the HEAD read it is cited for (CR63R4-WR-02).
   - **One restore is not asserted.** `_mod_text`'s restore is not asserted in this test
     (CR63R4-IN-01).
4. **Records.**
   - **The CR63-WR-02 / CR63R3-WR-04 correction is attributed correctly.** `63-09-SUMMARY.md:150-151`
     marks it as agent-written, and it does not over-claim closure: it states that round 4 has not
     confirmed it.
   - **RV18 is carried exactly as ruled.** The rows are accept rows T-63-108 and T-63-109, and no
     code was added.
   - **Over-claim.** `63-09-SUMMARY.md:31-32` ("both ruled-line checks read committed bytes"), `:152`
     and T-63-105 (`:173-175`) over-claim, for the reasons given in WR-01 and WR-02.
5. **Lint and quality.**
   - `ruff check` on this one file prints "All checks passed!".
   - The longest added line is `:1250`, at exactly 100 characters.
   - There are no unused names.
   - One docstring over-states what it reads (CR63R4-IN-02).

## Warnings

### CR63R4-WR-01: the "committed record" read accepts a record that was never committed here, through a replace ref or `GIT_DIR`, and leaves no trace in the working tree

**File:** `tests/test_ems_v2_run_records_purity.py:1175-1183` (`_rulings_text`); the records
`63-09-SUMMARY.md:31-32`, `:152`, `:173-175` (T-63-105)

**Issue:** The comment at `:1175-1177` says the read returns "the committed bytes", and RV19's
purpose is that "a line that is only in the working tree never counts". Two inputs that live
outside the tree change what `git -C <root> cat-file blob HEAD:<record>` returns:

- **Replace refs.** `cat-file` honours `refs/replace/<blob>` by default. In scratch repo A, the
  committed record is the real record with both ruled lines stripped, and the replace ref points to
  the real record. Measured in P2:
  - With `GIT_DIR` set to repo A, `_ruled_byte_lines` and `_ruled_pin_lines` each return 1, and
    both pin tests PASS.
  - With `GIT_NO_REPLACE_OBJECTS=1` added, both return 0 and both tests FAIL. This is the control:
    it shows that the replace ref, not a commit, supplied the lines.
  - In this repository the same `git replace <committed-blob> <edited-blob>` would work without any
    commit. It is a ref write, so it is invisible to `git status --porcelain` (the scratch repo
    showed 0 lines), to the T-63-115 snapshot, to the dispatch check and to the commit numstat.
- **`GIT_DIR`.** The environment variable overrides `-C`. In repo B, a different repository
  holding the record verbatim, both checks return 1 and both tests PASS (P2-B).

The record check is admitted to be "raises the bar, not proof" (T-63-104). But WR-03 in round 3 was
precisely that an uncommitted line counts, and these routes reach the same outcome without even a
dirty file. This makes the 63-09 wording "both ruled-line checks read committed bytes" untrue as
stated.

**Fix:** Name the git directory on the command line and turn off replacement. Both measured in P5:
the hardened argv returned the real HEAD record under `GIT_DIR=repoA` and `GIT_DIR=repoB`, and
`--no-replace-objects` returned the stripped committed blob in repo A.

```python
blob = subprocess.run(
    [
        "git",
        "--no-replace-objects",
        f"--git-dir={REPO_ROOT / '.git'}",
        "cat-file",
        "blob",
        f"HEAD:{RULINGS_RECORD}",
    ],
    capture_output=True,
    check=True,
).stdout
```

`--git-dir` on the command line takes precedence over `GIT_DIR`, and it accepts a gitfile, so a
linked worktree still works. Re-run the `sweeps` set on the edited file before landing.

Record the narrowing in the next SUMMARY. Do not edit 63-09-SUMMARY.md. State that from 63-09 until
the fix, "committed" held only absent replace refs and a foreign `GIT_DIR`.

### CR63R4-WR-02: the git leg that T-63-105 names as its enforcing check ignores the argv, so the index and working-tree readers pass it

**File:** `tests/test_ems_v2_run_records_purity.py:1348-1357`; T-63-105 (`63-09-PLAN.md`,
`63-09-SUMMARY.md:173-175`)

**Issue:** The fake is
`lambda args, **kwargs: subprocess.CompletedProcess(args, 0, committed, b"")`. It proves only that
the text arrives as the stdout of some `subprocess.run` call. It does not prove that the call is git,
that it is `cat-file blob`, or that it reads `HEAD:`.

In P6, with `_rulings_text` swapped in memory for each of three mutants, the results of the byte-pin
test and the parsed-code pin test were:

| mutant | byte-pin test | parsed-code test |
|---|---|---|
| `cat-file blob :<record>` (reads the index, so a staged, uncommitted line counts) | PASSED | PASSED |
| a working-tree read routed through `subprocess.run([sys.executable, "-c", ...])` | PASSED | PASSED |
| a direct working-tree read (the SUMMARY's RED (h) control) | FAILED | PASSED |

The only standing check of the argv is the one-time plan verify `READER_NOT_COMMITTED`, a grep at
commit time. Under CLAUDE.md § Threat models, the named test must be what enforces the row. The git
leg does not enforce "read at HEAD". It enforces "read through a subprocess".

**Fix:** Make the fake assert the argv, and keep the restore assertion:

```python
seen: list[list[str]] = []

def fake(args, **kwargs):
    seen.append(list(args))
    return subprocess.CompletedProcess(args, 0, committed, b"")

...
assert seen and all(
    a[0] == "git" and a[-3:] == ["cat-file", "blob", f"HEAD:{RULINGS_RECORD}"] for a in seen
), seen
```

If WR-01's fix lands, also assert `"--no-replace-objects" in a` and the `--git-dir=` element.
Correct T-63-105's cited enforcement in the next SUMMARY.

## Info

### CR63R4-IN-01: the byte test asserts the restore of `_mod_bytes`, `_rulings_text` and `subprocess.run`, but not of `_mod_text`

**File:** `tests/test_ems_v2_run_records_purity.py:1335-1360`

**Issue:** The first `MonkeyPatch.context()` patches `_mod_text` twice, at `:1337` and `:1341`. After
the context exits, the test asserts `_mod_bytes() == raw` (`:1358`), the byte digest, and the record
count. Nothing re-checks `_builder_ast_sha256() == BUILDER_AST_SHA256` or `_mod_text()`.
`MonkeyPatch.context` guarantees the restore, so this is not a live defect. The leg is, however,
inconsistent with the explicit `subprocess.run is real_run` assertion.

**Fix:** Append `assert _builder_ast_sha256() == BUILDER_AST_SHA256` after `:1360`.

### CR63R4-IN-02: `_mod_bytes`'s docstring says "as the interpreter reads them"

**File:** `tests/test_ems_v2_run_records_purity.py:1258`

**Issue:** The interpreter may load the cached `__pycache__/ems_v2_run_records.cpython-312.pyc`
instead (`rr.__spec__.cached`, P1). That is RV18's carried route, and the docstring asserts the
opposite. The `_rulings_text` docstring at `:1174` still reads "read as UTF-8 bytes" and does not
say "at HEAD".

**Fix:** Reword the first to "the builder source file's raw bytes (what the source loader
compiles; a cached .pyc is RV18, carried)". Reword the second to "the ruling record's blob at HEAD,
via git cat-file, decoded as UTF-8".

## Carried, not re-reported

- RV18: CR63R3-WR-01 (`.pyc`) and CR63R3-WR-02 (import-time rebinding), accept rows T-63-108 and
  T-63-109.
- CR63R3-IN-01: the ruled lines are not bound to a section. CR63R3-IN-02: identity lives only in the
  sibling test. CR63R3-IN-03: the module docstring. The module docstring (`:1-29`) now also omits the
  git subprocess dependency that 63-09 added.

## Probes

| Probe | What it did | Result |
|---|---|---|
| pytest | exact command, after the process check printed 0 | `60 passed in 1.45s`, exit 0 |
| P1 (`63-R4-probe1.py`) | identity, case alias, `spec.cached` | `rr.__file__ == MOD_PATH`; the upper-case alias resolves equal; the loader is `SourceFileLoader` with a cached `.pyc` |
| P1 | `GIT_INDEX_FILE` and `GIT_WORK_TREE` pointed at scratch | the blob still equals the record |
| P1 / P2-S | `compile` of the smuggle | `'SMUGGLED'` in `co_consts` for bytes True, for text False; smuggle sha `71cfaccc...` |
| P1 / P6 | three `_rulings_text` mutants run through both pin tests | index: PASS/PASS; subprocess working-tree read: PASS/PASS; direct read: FAIL/PASS |
| `63-R4-mkrepo.sh`, `63-R4-mkrepo2.sh` | scratch repos, plumbing only; replace ref planted in repo A | `cat-file blob` returns the replacement; `--no-replace-objects` returns the original; porcelain 0 |
| P2 (`63-R4-probe2.py`) | `GIT_DIR` = repo A, repo B, nonexistent; `GIT_NO_REPLACE_OBJECTS` control | A: 1/1 PASS PASS; A + no-replace: 0/0 FAIL FAIL; B: 1/1 PASS PASS; nonexistent: `CalledProcessError` |
| P3 (`63-R4-probe3.py`) | `whoami.exe` copied as `git.exe` into a scratch cwd, run with and without `NoDefaultCurrentDirectoryInExePath` | the real git ran in both runs (no cwd hijack) |
| P4 (`63-R4-probe4.py`) | zip shadow, directory shadow, junction (scratch copies) | zip and directory shadows change `__file__`, so `resolve()==MOD_PATH` is False; the junction resolves to its target with equal bytes |
| P5 (`63-R4-probe5.py`) | the hardened argv from the WR-01 fix | equals the real HEAD record under `GIT_DIR` = repo A and repo B; resists the replace ref in repo A |
| lint | `ruff check` on the one file | "All checks passed!"; the longest added line is 100 characters |
| integrity | sha256 of the builder and the ruling record, and the porcelain count, after all probes | `bedd48b5...`, `2986d5fd...`, 292, all unchanged |

---

_Reviewed: 2026-11-24T00:00:00Z_
_Reviewer: Claude (gsd-code-reviewer), round 4_
_Depth: standard_
