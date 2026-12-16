---
phase: 88-console-core-fixture-only-boundary
scope: gap plan 88-05 (CR88-WR-01, R88-C2), diff d19484ab93..HEAD
reviewed: 2026-12-16T21:40:40Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/demo6_console.py
  - tests/test_demo6_console_workspace.py
  - tests/suite_shards.json
findings:
  critical: 1
  warning: 1
  info: 3
  total: 5
status: issues_found
---

# Phase 88: Code Review Report, gap plan 88-05

**Reviewed:** 2026-12-16T21:40:40Z
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

The change adds `_resolved_overlap` (non-strict `Path.resolve` on both sides, then the existing
lexical `entry.paths_overlap`). It runs after the lexical check and before the parent-missing check
in `_workspace_path_problem`, and over root, sandbox and store in `_sandbox_problem`. On this host
(Python 3.12.10) a scratch probe confirmed it refuses the forms named in R88-C2 and several more:

| Probe (repository at `C:\temp\standars\hayes-verify`) | `_workspace_path_problem` |
|---|---|
| `C:\temp\standars\HAYES-~1\ws` (8.3) | OVERLAPS_REPOSITORY |
| `C:\temp\standars\HAYES-~1\missing\ws` (8.3, parent missing) | OVERLAPS_REPOSITORY |
| `\\?\C:\...\HAYES-~1\ws`, `\\?\GLOBALROOT\??\C:\...\ws`, `\\?\Volume{guid}\...\ws` | OVERLAPS_REPOSITORY |
| `...\hayes-verify.\ws`, `...\hayes-verify::$INDEX_ALLOCATION\ws` | OVERLAPS_REPOSITORY |
| `\\localhost\C$\temp\standars\hayes-verify\ws` | **None (admitted)** |
| `\\127.0.0.1\C$\temp\standars\hayes-verify\ws` | **None (admitted)** |
| `\\?\UNC\localhost\C$\temp\standars\hayes-verify\ws` | **None (admitted)** |

The ordering is correct: the link check runs first, then the lexical check, the resolved check and
parent-missing. Because the resolved check comes before parent-missing, the 8.3 alias with a
missing parent is reported as an overlap. The fail-closed branch works. The tests do not write into
the repository: each alias test asserts the pure guard before `open_workspace`, and junctions are
removed with `os.rmdir` in an inner `finally` before `TemporaryDirectory` cleanup. Python 3.12's
`rmtree` also does not descend into junctions. The 12 new or affected tests pass with no skips on
this host (`12 passed, 15 deselected`). The shard counts (+11 for each total) match the 11 new test
ids.

The gap closure still leaves one alias family open. The resolved check compares **text** after
resolution, and `resolve` returns a UNC administrative-share path unchanged. The repository is
reachable through such a share from this account, and `os.path.samefile` treats it as the same
directory. The time-of-check/time-of-use race (T-88-89), `subst` (T-88-78) and inaccessible
ancestors (T-88-80) were accepted in the plan's register and are not reported again here.
CR88-WR-02..04 and IN-01..04 are out of scope by R88-C4.

## Narrative Findings (AI reviewer)

## Critical Issues

### GC-01: A UNC administrative-share alias of the repository passes both guards (BLOCKER)

**File:** `src/hayes_verify/demo6_console.py:86-98` (used at `:118` and `:147-149`)
**Issue:** `_resolved_overlap` resolves both paths with `Path.resolve(strict=False)` and then
compares the two strings with `entry.paths_overlap`. On Windows, `resolve` leaves
`\\localhost\C$\...`, `\\127.0.0.1\C$\...` and `\\?\UNC\localhost\C$\...` as they are. The
lexical key's drive is then `\\localhost\C$` while the repository's is `C:`, so they never compare
equal. Measured on this host with the read-only probe above:
`net share` lists `C$ -> C:\`; `Path(r"\\localhost\C$\temp\standars\hayes-verify").exists()` is
`True`; `os.path.samefile(r"C:\temp\standars\hayes-verify", r"\\localhost\C$\temp\standars\hayes-verify")`
is `True` (identical `st_dev`/`st_ino`). Yet `_workspace_path_problem(r"\\localhost\C$\temp\standars\hayes-verify\ws", _REAL_ROOT)`
returns `None`. Its parent is the real repository, so the parent-missing check passes too.
`_sandbox_problem` on the same workspace returns `_MISSING_DETAIL`, not `_OVERLAP_DETAIL`.
`open_workspace` would therefore create `ws\`, `sandbox\` (with the six pinned files), `store\` and
`reviews\` inside the tracked repository. That is exactly the harm CR88-WR-01 names. The
post-build `_sandbox_problem` uses the same text comparison and would not catch it.
`open_workspace` was not run to confirm the write, because that would have written into the
repository. A mapped drive (`net use Z: \\localhost\C$`) is the same family and is not covered by
T-88-78, which accepts only `subst`. No row in the 88-05 threat register mentions UNC or network
aliases.
**Fix:** Compare file identity, not text, for the parts that exist on disk. Keep the lexical
check and fail closed on any error:
```python
import os

def _identity(path: Path) -> tuple[int, int]:
    status = os.stat(path)
    return (status.st_dev, status.st_ino)

def _resolved_overlap(path: str | Path, real_root: Path) -> bool:
    try:
        candidate = _resolved(Path(path))
        root = _resolved(real_root)
        if entry.paths_overlap(str(candidate), str(root)):
            return True
        root_id = _identity(root)
        # candidate at or under the root: some existing ancestor of the candidate IS the root
        for ancestor in (candidate, *candidate.parents):
            if os.path.lexists(ancestor) and _identity(ancestor) == root_id:
                return True
        # root under the candidate: the candidate (if it exists) is an ancestor of the root
        if os.path.lexists(candidate):
            cand_id = _identity(candidate)
            if any(_identity(a) == cand_id for a in (root, *root.parents)):
                return True
    except (OSError, ValueError, RuntimeError):
        return True
    return False
```
Alternatively, or as well, refuse UNC and `\\?\UNC\` workspace paths outright, since the console
workspace is a local directory. Add a test case `unc_admin_share_of_repository` that is skipped
only when `\\localhost\C$` is not reachable. It needs no system change, because the default share
already exists. Also add a threat-register row naming that test.

## Warnings

### GW-01: Only one alias family drives the pinned load-bearing proof

**File:** `tests/test_demo6_console_workspace.py:301-342`
**Issue:** `test_the_resolved_overlap_check_is_load_bearing` disarms `_resolved_overlap` only for
the junction alias. The 8.3 cases in `test_an_alias_of_the_repository_is_refused` assert that the
lexical check misses them, so they do prove the resolved check is needed. However, nothing pins
*which* mechanism refuses each family. GC-01 shows that "resolved" is not the same as "identified":
a test set built around junctions and 8.3 names stays green while a third alias family goes
through. The parametrisation therefore over-states what T-88-76/T-88-77 cover.
**Fix:** Add the UNC case from GC-01 to `ALIAS_REFUSAL_IDS` and `SANDBOX_ALIAS_IDS`, skipped with a
stated reason when the admin share is unreachable. Assert in each alias case that
`os.path.samefile(alias, REPO_ROOT)` holds, so every case is proved to be a true alias before it is
used as one.

## Info

### GI-01: The short-name mitigation skips, rather than fails, on volumes without 8.3 names

**File:** `tests/test_demo6_console_workspace.py:236-243`
**Issue:** When 8.3 generation is disabled, `_alias_of_repository("short_name", ...)` calls
`pytest.skip`, and the three short-name test ids (T-88-76's named mitigation) pass the suite as
skips. That is correct, but a suite run on such a volume enforces nothing for T-88-76 and reports no
failure. On this host they ran: 0 skipped.
**Fix:** Have the suite's skip audit (or the T-88-84 row) name these ids, so a skip is visible as
lost coverage rather than silence.

### GI-02: `raising=False` stays on the in-memory disarms after GREEN

**File:** `tests/test_demo6_console_workspace.py:284, 312`
**Issue:** `raising=False` was needed for RED, when `_resolved` and `_resolved_overlap` did not
exist yet. Now that they exist, it only hides a future rename. Both tests would still fail in that
case: the fail-closed test asserts a refusal and the load-bearing test uses `pytest.raises`. The
failure would then show as an assertion mismatch instead of an `AttributeError` that names the
renamed symbol.
**Fix:** Drop `raising=False` now that GREEN has landed, or add a comment saying it is retained
deliberately.

### GI-03: The reverse-direction branch of the resolved check is untested

**File:** `src/hayes_verify/demo6_console.py:98`; `tests/test_demo6_console_workspace.py:254-342`
**Issue:** Every alias test covers "candidate under the repository". No test covers a workspace
path that resolves to an *ancestor* of the repository, for example an empty directory adopted
through a junction to the repository's parent. `paths_overlap` is symmetric, so this works today,
but a later one-directional rewrite (such as the identity fix in GC-01) would not be caught.
**Fix:** Add one parametrised case where the alias resolves to `REPO_ROOT.parent`, and assert the
pure guard returns `CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY`.

---

_Reviewed: 2026-12-16T21:40:40Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
