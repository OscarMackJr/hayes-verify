---
phase: 88-console-core-fixture-only-boundary
scope: gap plan 88-06 (GC-01, R88-C5; GW-01, GI-01..03, R88-C6), diff 3172b07f95..9657b6533f
reviewed: 2026-12-16T22:34:22Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/demo6_console.py
  - tests/test_demo6_console_workspace.py
  - tests/suite_shards.json
findings:
  critical: 0
  warning: 2
  info: 3
  total: 5
status: issues_found
---

# Phase 88: Code Review Report, gap plan 88-06

**Reviewed:** 2026-12-16T22:34:22Z
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

88-06 adds `_identity` (`Path.stat()` returning `(st_dev, st_ino)`, or None on `FileNotFoundError`
or `NotADirectoryError`) and `_identity_overlap`. `_identity_overlap` does two checks. Forward: does
any existing ancestor of the resolved candidate, the candidate included, have the root's identity?
Reverse: does the existing candidate have the identity of an ancestor of the root? It runs inside
`_resolved_overlap`'s fail-closed `try`, after the lexical and resolved-text checks. So it covers
`_workspace_path_problem` and also the root, sandbox and store loop of `_sandbox_problem`.

**The alias class is closed.** I ran a read-only scratch probe that calls only the pure guards and
never `open_workspace` (`C:/temp/v80-p88/review88g2/probe1.py`). The repository is at
`C:\temp\standars\hayes-verify`. `_workspace_path_problem` returns `CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY`
for every one of these:

- `\\localhost\C$\...\hayes-verify\ws`, `\\127.0.0.1\C$\...`, `\\?\UNC\localhost\C$\...`,
  `\\LOCALHOST\c$\...`, `\\<hostname>\C$\...`, `\\--1.ipv6-literal.net\C$\...` and `\\.\C:\...`;
- `...\hayes-verify.\ws` and `...\hayes-verify::$INDEX_ALLOCATION\ws` through UNC;
- `.git\ws`, `src\ws` and `a\b\c\ws` under the UNC root;
- the UNC alias of the parent, the grandparent and the volume root (reverse direction).

The T-88-99 spellings that the plan left untested are therefore refused on this host. A mapped drive
and `subst` were not built (§ Rules).

**Error paths.** The missing-part skip is sound. Once a part is missing, every descendant is missing
too, and the existing root cannot be one of them. Every existing ancestor above that part is still
compared. `\\?\UNC\...\hayes-verify.\ws`, where `\\?\` turns off trailing-dot stripping, comes back
as `PARENT_MISSING`. An unreachable host also comes back as `PARENT_MISSING`. Any other `OSError`
(for example WinError 123) or a `ValueError` is refused. I found no fail-open path in the code.

**No false refusals in the ordinary cases.** These are all admitted (`None`):
`%TEMP%\ws`, `C:\temp\ws`, the UNC spellings of both, and a UNC sibling of the repository.

**Tests.** The 34 tests in the file pass, with no skips
(`-q -rfEs --tb=short -p tests.aa4_suite_netblock`). No test writes into the repository:

- the UNC cases never reach `open_workspace`;
- the fail-closed test opens only a temporary path;
- `sorted(os.listdir(REPO_ROOT)) == before` holds;
- `git status --porcelain` stayed at 266 lines before and after every probe.

The shard row is consistent: the shards sum to 10213, which equals `unsharded_collected`, and the
increase of 7 matches the 7 new test ids. `raising=False` is gone (GI-02).

**What is weak is the proof, not the guard.** I ran three in-memory mutants of the new mechanism
(`C:/temp/v80-p88/review88g2/probe4.py`), each in its own process, against
`test_demo6_console_workspace.py` plus `test_demo6_console_core.py`. All three survive, with 49
passed each time. Two of them are reported as warnings below.

Not reported again:

- the accepted residuals T-88-98, -99, -108 and -109;
- CR88-WR-02..04 and IN-01..04 (out of scope by R88-C4).

## Narrative Findings (AI reviewer)

## Warnings

### G2W-01: `_identity`'s fail-closed narrowing is not enforced by any test; T-88-95 over-states its mitigation

**File:** `src/hayes_verify/demo6_console.py:93-96`; `tests/test_demo6_console_workspace.py:456-471`
**Issue:** The fail-closed property of the identity check depends on `_identity` catching only
`FileNotFoundError` and `NotADirectoryError`. Every other `OSError` (`PermissionError`, WinError 123)
has to propagate to `_resolved_overlap`, which refuses. T-88-95 names
`test_an_unidentifiable_workspace_path_fails_closed` as the mitigation. That test replaces
`console._identity` with `_raise_os_error`, so `_identity`'s own `except` clause never runs. In
practice it tests the `except` in `_resolved_overlap`, which `test_an_unresolvable_workspace_path_fails_closed`
already covers. I ran the in-memory mutant `except OSError: return None`, which skips every
unreadable ancestor and so fails open. It **survives**: 49 passed across the two console test files.
**Fix:** Disarm one level lower, so the real `_identity` runs. For example, patch `pathlib.Path.stat`
in memory to raise `PermissionError` for one ancestor of a temporary path. Then assert that both
guards refuse and that `open_workspace` creates nothing:
```python
real_stat = Path.stat
def _denied(self, *a, **k):
    if self == Path(tmp_dir):
        raise PermissionError(13, "denied", str(self))
    return real_stat(self, *a, **k)
monkeypatch.setattr(Path, "stat", _denied)
assert console._workspace_path_problem(str(Path(tmp_dir) / "ws"), console._REAL_ROOT) == (
    records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
)
```
Then point T-88-95 at that test.

### G2W-02: The forward check's "candidate itself" leg is untested; dropping it admits the repository root's own UNC alias

**File:** `src/hayes_verify/demo6_console.py:112`; `tests/test_demo6_console_workspace.py:297-301, 327, 405-407`
**Issue:** The forward loop iterates over `(candidate, *candidate.parents)`. Every forward-direction
test uses `alias / ALIAS_NAME` or a child of it. That path does not exist, so the alias is reached
through `candidate.parents`, never as `candidate`. I ran the in-memory mutant that loops over
`candidate.parents` only. It **survives** (49 passed). Under that mutant,
`_workspace_path_problem(r"\\localhost\C$\temp\standars\hayes-verify")`, which is the repository root
itself, returns `None`. The original returns `OVERLAPS_REPOSITORY`. `open_workspace` would then fall
through to `CONSOLE_WORKSPACE_FOREIGN`, because the directory is not empty, so it writes nothing. But
the root-equality leg would have no executable guard, and `_sandbox_problem` would not report a
sandbox or store member equal to the UNC repository root. This is the exact-alias case R88-C5 is
about.
**Fix:** Add a pure-guard id, `unc_repository_root`, with `path = alias`, to `ALIAS_REFUSAL_IDS` and
`UNC_ALIAS_IDS`. Do not call the opener for it. Optionally add a sandbox case where the member is
`alias` itself.

## Info

### G2I-01: The "unidentifiable root counts as overlapping" agent pick is untested

**File:** `src/hayes_verify/demo6_console.py:109-111`
**Issue:** I ran the mutant `if root_id is None: return False`. It survives (49 passed). The branch
only matters when the real root has gone, so the risk is low. Still, the docstring records it as a
deliberate fail-closed pick, and nothing pins it.
**Fix:** Add one in-memory assertion that `console._identity_overlap(Path(tmp_dir) / "x", Path(tmp_dir) / "gone")`
is `True`.

### G2I-02: An invalid or over-long workspace name is now reported as "overlaps the repository"

**File:** `src/hayes_verify/demo6_console.py:94, 138-139`
**Issue:** `Path.stat()` raises a plain `OSError` (WinError 123 or 206) for `C:\temp\a?b`,
`C:\temp\ws<1>` and a 300-character component. `_resolved_overlap` turns that into a refusal, so
`_workspace_path_problem` returns `CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY`. Before 88-06 these paths
got past the resolved-text check (measured: `False`). Refusing them is safe, because none of them can
be created. But the code tells the developer their path is inside the repository when the real
problem is an invalid name, which is misleading.
**Fix:** Accept and document this as part of the fail-closed agent pick. Or, in Phase 89 together with
the carried CR88 items, give an identity-read failure its own refusal code, for example
`CONSOLE_WORKSPACE_PATH_UNREADABLE`.

### G2I-03: Identity equality across volumes with a duplicated volume serial would falsely refuse

**File:** `src/hayes_verify/demo6_console.py:97, 112-118`
**Issue:** `st_dev` is the volume serial number. A cloned volume (for example a mounted VHD or backup
image of `C:`) keeps both the serial and the MFT file indexes. A workspace on that volume under the
clone of `\temp\standars\hayes-verify`, or an existing clone of one of its ancestors, would match and
be refused. This was not measured; it is reasoned from how NTFS file ids are assigned. It fails safe,
in the refusal direction, and is listed only so a confusing refusal on such a host can be diagnosed.
**Fix:** None needed now. If it is ever seen, require the resolved drive or volume GUID path to agree
before treating an identity match as an overlap.

---

_Reviewed: 2026-12-16T22:34:22Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
