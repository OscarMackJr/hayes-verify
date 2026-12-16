---
phase: 88-console-core-fixture-only-boundary
reviewed: 2026-12-16T19:49:35Z
depth: standard
files_reviewed: 9
files_reviewed_list:
  - src/hayes_verify/demo6_console.py
  - src/hayes_verify/demo6_console_records.py
  - schemas/console_approval.schema.json
  - tests/test_demo6_console_records.py
  - tests/test_demo6_console_workspace.py
  - tests/test_demo6_console_core.py
  - tests/test_demo6_console_boundary.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/suite_shards.json
findings:
  critical: 0
  warning: 4
  info: 4
  total: 8
status: issues_found
---

# Phase 88: Code Review Report

**Reviewed:** 2026-12-16T19:49:35Z
**Depth:** standard
**Files Reviewed:** 9
**Status:** issues_found

## Summary

I reviewed the two console core modules, the approval schema, the four new demo6 test files, and
the Phase 88 hunks of `tests/test_demo1a_profile_boundaries.py` and `tests/suite_shards.json`. I
also read the run-service code that the core calls: `run_service_entry.main`,
`_parse_arguments`, `paths_overlap`, `path_key`, and `run_service_store.read_run`,
`read_consumed_ids` and `_records_in`.

The core does what the phase says in the main paths:
- It calls `entry.main(argv)` with exactly the seven flags and never `--retained-set`.
- The spent-id predicate refuses the v6.7 id, the v6.6 draft id, any id that is not
  console-minted, and any id in the ledger. It does this before `main`.
- Every public function turns an exception into `error <stage>: <ExcType>`.
- No subprocess, environment read or network reach was found in the closure. I grepped the 17
  first-party closure modules for `environ`, `getenv`, `print(` and `sys.stdout`. The only hit
  is `main`'s own envelope write.

The defects found are at the edges:
- The in-repository refusal is lexical only, and I reproduced a bypass with an 8.3 short name.
- The write-once records are created in two steps, so a failed write can lock a review or a
  workspace for good.
- The workspace guarantees (marker, links) are checked only by `open_workspace`, not by the
  functions that write.
- A start whose captured stdout is corrupted reports CONSOLE_ENVELOPE_MALFORMED and discards the
  exit code, even though the run may already have sealed and used up its id.

There are no Critical findings. The disclosed items were not counted as findings: the RCBND-01
narrowings, the untested non-JSON envelope branch, and the process-global `redirect_stdout`
(T-88-45 accept). WR-02 is a consequence of that accept which the disclosure states wrongly.

## Narrative Findings (AI reviewer)

## Warnings

### CR88-WR-01: The "inside the real repository" refusal is lexical, and an 8.3 short name bypasses it

**File:** `src/hayes_verify/demo6_console.py:87` (also `:108-110` in `_sandbox_problem`)
**Issue:** D88-01 requires the core to refuse any workspace path inside the real repository.
`_workspace_path_problem` checks this only with `entry.paths_overlap`, which is lexical by its
own docstring: "8.3 names, junctions and symlinks are not seen". `_sandbox_problem` repeats the
same lexical check on reopen and at start. The link check covers the workspace path only, not
its ancestors (the docstring's Q8 pick). So any alias of the repository path gets through:
- an 8.3 short name;
- a junction at an ancestor;
- a `subst` drive.

Reproduced on this host, read-only, with `./.venv/Scripts/python.exe`:
- `GetShortPathNameW` maps `C:\temp\standars\hayes-verify` to `C:\temp\standars\HAYES-~1`.
- `console._workspace_path_problem("C:\\temp\\standars\\HAYES-~1\\ws", console._REAL_ROOT)`
  returns `None`.
- The long form of the same path returns `CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY`.

**Failure scenario:** `open_workspace(r"C:\temp\standars\HAYES-~1\ws")` creates the workspace
inside the protected worktree. That workspace holds:
- `ws\sandbox\.git\`, an empty nested `.git` directory;
- copies of the six pinned files;
- a run store.

`store_root_refusal` is checked against the sandbox, not the real root, so it passes, and
`start_run` then writes sealed runs into the tracked tree. That disturbs the porcelain baseline
(T-1-11), feeds the credential sweep, and breaks whole-repo walkers. This is exactly what D88-01
exists to prevent. T-88-19's tests use the long path form only, so they stay green.
**Fix:** Keep the lexical check, and add a resolved check that sees on-disk aliases. Resolve the
nearest existing ancestor; this expands 8.3 names and follows junctions and `subst`:
```python
def _resolved_overlap(path: str, real_root: Path) -> bool:
    candidate = Path(path)
    probe = candidate if candidate.exists() else candidate.parent
    resolved = probe.resolve(strict=True)
    if probe is not candidate:
        resolved = resolved / candidate.name
    return entry.paths_overlap(str(resolved), str(real_root.resolve(strict=True)))
```
Call it from `_workspace_path_problem` after the lexical check, and from `_sandbox_problem` on
`workspace.root`, `workspace.sandbox` and `workspace.store`. Add a `short_name_of_repository`
case to `test_workspace_path_refusals`, building the path with `GetShortPathNameW`, and assert
nothing is created.

### CR88-WR-02: A corrupted capture after `main` ran is reported as malformed, and the exit code and run are lost

**File:** `src/hayes_verify/demo6_console.py:384-389`
**Issue:** `code = entry.main(argv)` runs first. Then, if `_envelope_of` returns None, the core
returns `_refused(CONSOLE_ENVELOPE_MALFORMED)` with `value=None`. Two things are lost:
- `code`, the run service's exit code;
- any run id.

By that point `main` may have reached `run`, sealed a run and written the id into the ledger.
The T-88-45 accept says the core "refuses the start CONSOLE_ENVELOPE_MALFORMED". It does not
refuse anything: the start has already happened. The accept therefore rests on a wrong
description of what happens.
**Failure scenario:** In Phase 89, a server thread writes one access-log line to stdout during a
start. `redirect_stdout` is process-global, so the line lands in the start's buffer. `main`
seals run `SVC-...` and returns 0. `_envelope_of` sees two lines and returns None. The adapter
then gets CONSOLE_ENVELOPE_MALFORMED with no exit code and no run id, and renders it as a refused
start. The reviewer starts again and gets CONSOLE_AUTHORIZATION_SPENT / LEDGERED_DETAIL for a
run the console never reported. The same happens if any code in `run` writes to stdout.
**Fix:** Always return the exit code. When the capture is malformed, say that the run service was
called:
```python
envelope = _envelope_of(buffer.getvalue())
if envelope is None:
    return records.ConsoleResult(
        records.CONSOLE_ENVELOPE_MALFORMED, "", {"exit_code": code, "envelope": None}
    )
```
Also correct T-88-45's wording: "the start may have run; consult `list_runs`". Phase 89's
renderer should point the reviewer to the run listing for this code. A better fix is to capture
the envelope without `sys.stdout`. That would need a run-service seam, which OQ-1 rules out, so
record it for the developer.

### CR88-WR-03: The write-once records are created by touch-then-write, so a failed write locks the review or workspace

**File:** `src/hayes_verify/demo6_console.py:301-302` (approval), `:162-163` (marker)
**Issue:** Both write-once records are created in two steps:
1. `path.touch(exist_ok=False)` creates an empty file exclusively;
2. a separate `path.write_bytes(...)` writes the content.

If step 2 raises (disk full, AV lock, an `OSError` of any kind) or the process dies between the
steps, an empty file remains. The except clause returns the C7 form and does not remove the file.
It also opens a race window: a concurrent `start_run` that reads the approval file between the
steps raises `JSONDecodeError`.
**Failure scenario (approval):** `approve_review` creates an empty `approval.json` and then fails
the write. It returns `error approval: OSError`. After that:
- every later `approve_review` returns CONSOLE_APPROVAL_EXISTS, because the file exists;
- every `start_run` returns `error start: JSONDecodeError`, from `json.loads(b"")` at line 344.

No API path recovers the review. The reviewer must create a new review, and nothing tells them
so.

**Failure scenario (marker):** The empty marker file makes every later `open_workspace` return
CONSOLE_WORKSPACE_MARKER_INVALID. The workspace is locked even though its store, sandbox and
reviews are intact.
**Fix:** Write the bytes and create the file exclusively in one handle. If the write fails,
remove the partial file:
```python
def _write_once(path: Path, data: bytes) -> None:
    with path.open("xb") as handle:  # O_CREAT | O_EXCL
        try:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        except BaseException:
            handle.close()
            path.unlink(missing_ok=True)
            raise
```
Using a temporary file plus an exclusive link would also close the crash window. Add a test that
patches the write to raise once, then asserts that a second `approve_review` succeeds.

### CR88-WR-04: The marker and link guarantees are checked only by `open_workspace`, not by the functions that write

**File:** `src/hayes_verify/demo6_console.py:240-270` (`create_review`), `:273-305`
(`approve_review`), `:106-118` (`_sandbox_problem`, used by `start_run`), `:413-445`
(`list_runs`)
**Issue:** `Workspace` is a plain `NamedTuple`, and every public function accepts any instance.
D88-14 says that only a workspace carrying the console marker is opened, and that foreign stores
are refused. That check lives only in `open_workspace`.
- `create_review` and `approve_review` do no check at all. There is no link check on
  `workspace.reviews` and no marker check.
- `start_run`'s `_sandbox_problem` checks links and `store_root_refusal`, but never the marker.

T-88-23 ("a sandbox or store replaced by a junction after creation") is tested only through
`open_workspace` reopen.

**Failure scenario:**
- After `open_workspace` returns, `ws\reviews` is replaced by a junction. `create_review` then
  writes `review.json` into the junction target, and `approve_review` writes `approval.json`
  there. No refusal is raised.
- A Phase 89 adapter defect builds
  `Workspace(root, <the sealed v6.7 store>, sandbox, reviews)`, or keeps a stale `Workspace`
  after the developer re-points it. `start_run` then passes every check: the ids are
  console-minted, and the store is not under the sandbox. It runs `main` with
  `--store-root <foreign store>` and writes a new run into a store D88-14 says must be refused.

**Fix:** Make one guard that every public function calls. It should check:
- the marker bytes at `workspace.root`;
- the members of `workspace` against the layout derived from `root`;
- `_sandbox_problem`.

```python
def _workspace_problem(workspace: object, real_root: Path) -> str | None:
    if type(workspace) is not Workspace:
        return "not a console workspace"
    root = workspace.root
    if workspace != Workspace(root, root / STORE_DIRECTORY_NAME,
                              root / SANDBOX_DIRECTORY_NAME, root / REVIEWS_DIRECTORY_NAME):
        return "the workspace layout is not the console layout"
    marker = root / records.WORKSPACE_MARKER_NAME
    if _is_link(marker) or not marker.is_file() or marker.read_bytes() != records.MARKER_BYTES:
        return "the workspace marker is missing or invalid"
    return _sandbox_problem(workspace, real_root)
```
Call it at the top of `create_review`, `approve_review`, `start_run` and `list_runs`. Add a
junction-swap leg for `reviews`, and a hand-built foreign-store `Workspace` leg for
`start_run`.

## Info

### CR88-IN-01: Nothing enforces "no environment reads"

**File:** `tests/test_demo6_console_boundary.py:146-152` (`JOURNEY_TARGETS`)
**Issue:** D88-10 and the phase intent say the core reads no environment and no OS account.
Nothing persistent tests this:
- The runtime recorders cover only `socket.socket.connect`, `create_connection`, `getaddrinfo`,
  `urlopen` and `Popen`.
- The static analysers check network tops and dynamic calls, not `os.environ` or `os.getenv`.
- The only check is a one-off grep in the 88-03 verify line, and it covers only
  `demo6_console.py`.

The invariant holds today: a grep of all 17 first-party closure modules finds no `environ` or
`getenv` access. Nothing would notice a regression.
**Fix:** In the journey test, add a recorder on `os.getenv` and an `os.environ` wrapper whose
`__getitem__` and `get` methods record each call. Alternatively, add an AST sweep for `environ`
and `getenv` over `first_party_closure("demo6_console")`.

### CR88-IN-02: `read_commit` fails on any non-ASCII packed ref, and on linked worktrees

**File:** `src/hayes_verify/demo6_console.py:183`, `:199-200`
**Issue:** `_packed_value` decodes the whole of `packed-refs` as ASCII. Git allows UTF-8 ref
names, so one non-ASCII branch or tag anywhere in `packed-refs` raises `UnicodeDecodeError`, and
`read_commit` returns None. Every start then returns CONSOLE_COMMIT_UNREADABLE, even when the
current branch is a plain ASCII loose ref resolved earlier. The decode only runs when there is no
loose ref, but it fails on unrelated lines.

Separately, a `.git` *file* is always refused. This repository is used next to sibling worktrees
(CLAUDE.md T-1-28), so a console launched from a linked worktree can never start. That second
point is a disclosed Q8 pick, and is noted only so Phase 89 surfaces the code clearly.
**Fix:** Decode `packed-refs` per line, as bytes. Compare `name.strip() == ref.encode("ascii")`,
and skip lines that do not decode.

### CR88-IN-03: A half-built workspace is permanently FOREIGN, with no code that says so

**File:** `src/hayes_verify/demo6_console.py:156-169`
**Issue:** If `build_sandbox` or a `mkdir` fails after `root.mkdir`, the directory is left
non-empty and unmarked. This is the intended "marker written last" design. However:
- the caller first gets `error workspace: <Exc>`;
- every later open returns CONSOLE_WORKSPACE_FOREIGN.

That code is indistinguishable from "someone else's directory". The adapter cannot tell the
developer to delete the half-built directory.
**Fix:** Have `open_workspace` remove what it created on failure. Use a non-recursive, per-entry
removal of only the names it created, in line with the protected-tree rules. Or return a
distinct detail when the unmarked directory contains exactly a subset of the console layout
names.

### CR88-IN-04: shard-6 `seconds` were not re-measured after adding about ten real fixture runs

**File:** `tests/suite_shards.json:373-377`
**Issue:** The four demo6 files add 78 tests to shard-6. About ten of them seal or refuse real
fixture runs through `main`. `collected` was bumped from 1713 to 1791, but `seconds` stays at
`1747.43` under `"measured": true`, so the 3600-second ceiling check in
`tests/test_suite_shard_partition.py:142-152` is checking a stale figure.
**Fix:** Re-measure shard-6 at the next full-suite run and update `seconds`, or record in the
phase SUMMARY that `seconds` predates Phase 88.

---

_Reviewed: 2026-12-16T19:49:35Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
