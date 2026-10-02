---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
reviewed: 2026-10-02T00:55:58Z
depth: deep
scope: commit a76ee120c9 (DI-31-SUITE-01, the nine narrowed absence assertions)
files_reviewed: 2
files_reviewed_list:
  - tests/test_aa4_run_record_sink.py
  - tests/test_demo1b_run.py
findings:
  critical: 0
  warning: 7
  info: 5
  total: 12
status: issues_found
---

# Phase 31: Code Review Report 5 -- DI-31-SUITE-01 narrowed assertions

**Reviewed:** 2026-10-02T00:55:58Z
**Depth:** deep
**Files Reviewed:** 2 (commit `a76ee120c9` only)
**Status:** issues_found

Finding IDs carry the prefix `P31R5-`. This file is new; no earlier `31-REVIEW*.md` was touched.

## Summary

The question was whether the narrowed assertions are still real tripwires. For the threat they
were written against -- the sink, or another test, writing a stray entry into the real tree
outside the authorized run directory -- they are: a stray `evidence/aa4_runs/...`, a second run
directory, a prefix-sharing sibling, a loose file, and a file standing where the root or the run
directory belongs are all reported, and the record predicate is bound to the committed blob by a
control that fails if the digest, the commit or the predicate is changed. The diff removes exactly
the three assertions the ruling names (old `:127`, `:1661`, `:1689`) and weakens nothing else. The
AST sweep in `tests/test_demo1b_consumption_record.py` and D4-16 arm two both read clean on the
changed files.

No Critical finding. Seven Warnings, in three groups:

1. **The sink helpers return "clean" for trees the old assertion rejected** (WR-01 to WR-04): an
   existing-but-empty `evidence/` is indistinguishable from an absent one; an empty skeleton with
   no run directory passes; a directory symlink at `demo1a_runs` or at the run directory hides
   everything beneath it from both the predicate and the before/after comparison; and the run
   directory's contents are compared only across one test, never against the run's own recorded
   digest.
2. **The sink control does not pin all of what the helper claims** (WR-05): four mutants survive.
3. **The record pin** (WR-06, WR-07): it is byte-exact on a path that is not `-text`, so a fresh
   clone under this machine's own system-level `core.autocrlf=true` goes red; and it still accepts
   absence for a file that is now tracked.

Everything in "Verified" below was run. Nothing under `evidence/`, the consumption record, or any
tracked file was written; neither test file was mutated (the mutants ran on helper source extracted
into memory by an out-of-repo script).

## Narrative Findings (AI reviewer)

## Warnings

### P31R5-WR-01: An existing `evidence/` with nothing readable in it is the same state as an absent one

**File:** `tests/test_aa4_run_record_sink.py:96-106` (consumed at `:146`, `:169`, `:170`)
**Issue:** `_evidence_tree_state` returns `()` for an absent root (`:98-99`) and also `()` for a
root that exists and yields no entries (`:100-106`). Two consequences.

(a) *Empty root.* In a checkout that has no `evidence/` (it is gitignored, so every fresh checkout
is in this state), a test that creates an empty `evidence/` is invisible to both new assertions:
`evidence_before == ()`, the state afterwards is `()`, and `_unauthorized_evidence_entries` is
`[]`. The old line, `assert Path("evidence").exists() is False`, rejected it. The sibling helper
this one was modelled on, `_tree_state` at `tests/test_demo1b_run.py:100-108`, keeps the
distinction (`None` for absent, a tuple for present); the new helper dropped it.

(b) *Unlistable root.* `Path.rglob` swallows the `OSError` from a directory it cannot list. A root
that exists but denies listing therefore also reads as `()`, i.e. as absent and clean.

**Verified:** yes, out of repo, Python 3.12.10. Probe S1/S2: `S2 absent==empty state: True`,
`S2 empty root: offenders=[] state=[]`. Probe S12b (a scratch root with `icacls /deny <user>:(RD)`,
holding an `aa4_runs/AA4-RUN-X.json`): `S12b root unlistable: offenders=[] state=[]`; after the ACL
was restored the same tree reported `['aa4_runs', 'aa4_runs/AA4-RUN-X.json']`.
**Fix:** return `None` for an absent root, as `_tree_state` does, so absent and empty differ; and
enumerate with a walk that raises on error instead of `rglob`:

```python
def _evidence_tree_state(evidence_root: Path) -> tuple[tuple[str, bytes | None], ...] | None:
    if evidence_root.is_symlink() or (evidence_root.exists() and not evidence_root.is_dir()):
        return ((_EVIDENCE_ROOT_NOT_A_DIRECTORY, None),)
    if not evidence_root.exists():
        return None
    entries: list[Path] = []

    def _raise(error: OSError) -> None:
        raise error

    for directory, directory_names, file_names in os.walk(evidence_root, onerror=_raise):
        entries.extend(Path(directory) / name for name in (*directory_names, *file_names))
    ...
```

`_unauthorized_evidence_entries` then treats `None` as "no entries". The control's first assertion
(`:178`) changes from `== ()` to `is None`; that is a change to an assertion this commit added, not
to one the ruling named.

### P31R5-WR-02: An `evidence/` skeleton with no run directory in it passes the predicate

**File:** `tests/test_aa4_run_record_sink.py:109-120`, `:169`
**Issue:** The predicate lists what is forbidden and never requires what is authorized. `evidence/`
alone, and `evidence/demo1a_runs/` alone, both return `[]`. The ruling's wording is "allow exactly
the one authorized run directory"; a tree holding the two parent directories and no run is neither
the absent tree nor that directory, and the old assertion rejected it.

This is not hypothetical in this tree. `tests/test_demo1a_run_entrypoint.py:1087-1140` runs a child
process that seals under the real `evidence/demo1a_runs/<run_id>/` and removes what it created in a
`finally` (`_remove_new_sealed_run_directories`, `:1060-1084`), removing `runs` and `evidence` last
and only if they did not exist before. Its docstring (`:1097-1098`) says the cleanup "is not
optional" *because* the sink test asserts `evidence/` does not exist. In a checkout without the
authorized package, a cleanup that stops after the run directories and before the two `os.rmdir`
calls now leaves a state the sink test accepts.
**Verified:** yes. Probe S2 (above) and S3:
`S3 empty demo1a_runs: offenders=[] state=[('demo1a_runs', None)]`. The entry-point scenario is by
reading, not by running that test.
**Fix:** when the root exists, require the authorized shape rather than only the absence of
others -- for example, after the loop:

```python
    if state is not None and (_AUTHORIZED_RUN_DIRECTORY, None) not in state:
        offenders.append(_EVIDENCE_ROOT_NOT_A_DIRECTORY)  # a root with no authorized run in it
```

and add both skeleton shapes to the control.

### P31R5-WR-03: A directory symlink beneath the root hides its whole subtree from both checks

**File:** `tests/test_aa4_run_record_sink.py:100-106`, `:114-117`
**Issue:** The root is checked for being a symlink (`:96`); nothing beneath it is. `rglob("*")` on
3.12 does not descend into a directory symlink, and `path.is_file()` is `False` for one, so the
helper records it as `(relative, None)` -- the same tuple as a real directory. `:114-117` then
accepts it as an authorized directory.

- A directory symlink at `evidence/demo1a_runs` whose target holds a second run directory: the
  predicate returns `[]` while `evidence/demo1a_runs/other-run/package.json` is a readable file.
- A directory symlink at the run directory: the predicate returns `[]`, and a write beneath it
  (changed `package.json`, new `AA4-RUN-ESCAPE.json`) leaves `_evidence_tree_state` equal to its
  earlier value, so `:170` does not fire either.
- A dangling junction at the run directory, and a dangling file symlink inside it, are both
  recorded as `None`, i.e. as directories. The docstring at `:110-111` says "a file standing where
  either directory belongs is reported"; a link standing there is not.

Junctions that resolve are traversed (they are reported correctly); the hole is symlinks and
dangling reparse points. `core.symlinks` is `true` here and this account can create symlinks.
**Verified:** yes. Probe S8:
`S8 demo1a_runs is a directory symlink holding a second run: offenders=[] state=[('demo1a_runs', None)]`.
Second probe, item 1: `run directory is a symlink: offenders []` and
`write beneath the symlink detected by before/after: False`. Probe S7:
`S7 dangling junction at the run directory: offenders=[]`. Probe S8c: the dangling
`dangling.json` is recorded as `None`. Contrast S5 (a resolving junction at `demo1a_runs`): the
second run is reported.
**Fix:** classify each entry without following links and report every link:

```python
def _entry_kind(path: Path) -> str:
    if path.is_symlink() or path.is_junction():
        return "link"
    if path.is_dir():
        return "directory"
    return "file" if path.is_file() else "other"
```

Carry the kind in the state tuple, and have `_unauthorized_evidence_entries` report any entry whose
kind is `link` or `other`, and any authorized-directory path whose kind is not `directory`.

### P31R5-WR-04: The run directory's contents are compared across one test only, never pinned

**File:** `tests/test_aa4_run_record_sink.py:118`, `:146`, `:169-170`
**Issue:** Everything beneath `demo1a_runs/demo1b-riskmvp-42aa362c7698/` is accepted
unconditionally (`:118`). "Unchanged" is enforced only as before/after equality around this one
test's own sink call. The old assertion was a session-wide tripwire: any earlier test that had left
anything under `evidence/` turned it red. The new one keeps that property outside the run
directory and loses it inside: an `AA4-RUN-ESCAPE.json` planted in the run directory, or a changed
`package.json`, by any test that ran earlier in the session is present in `evidence_before` and so
passes both assertions. The only other guards on that directory are the autouse fixtures in
`tests/test_demo1b_run.py:111-121` and `tests/test_demo1b_consumption_record.py:81-97`, which are
also per-test deltas and cover those two files only.

The two files are treated asymmetrically. The record is pinned to a digest and a commit; the
package is not, although its digest is on the committed record:
`31-06-SUMMARY.md:58` carries `package_sha256: 7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`
in the developer's verbatim output, and the file on disk hashes to exactly that. The package is the
milestone's one acceptance artifact and cannot be regenerated (the authorization is consumed).
**Verified:** the digest match, yes (`sha256sum` of the real `package.json`, read-only, equals the
summary's value). The acceptance of a pre-existing stray inside the run directory is by reading
`:118` and by the control's own first block (`:181-185`), which asserts `[]` for arbitrary content
there. No stray was planted in the real tree.
**Fix:** pin `demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json` in the predicate as "absent
root, or exactly this digest", the same shape `_is_absent_or_the_authorized_record` uses, and
derive the permitted `retained_responses/` names from the package (or pin their count, 24 files on
disk today). Whether that is inside "Fix 9" or a new assertion is the developer's call; the ruling
text does not settle it.

### P31R5-WR-05: Four mutants of the sink helpers survive the control

**File:** `tests/test_aa4_run_record_sink.py:173-214`
**Issue:** The control passes with each of these helper defects in place:

| Mutant | Change | Why it survives |
| --- | --- | --- |
| M1 | drop `evidence_root.is_symlink() or` at `:96` | no symlinked or dangling root in the control |
| M2 | `:115` flags a file only at the run directory, not at `demo1a_runs` | the control plants a file at the run directory (`:211`) and never at `demo1a_runs` |
| M9 | state holds each file's size instead of its bytes | the one byte change (`:189`, `{}` to `{ }`) also changes the length |
| M10 | state omits files beneath `retained_responses/` | the one byte change is to `package.json`; nothing nested is changed |

M2 means the docstring's "either directory" (`:110-111`) is half pinned. M9 and M10 mean the
before/after assertion at `:170` -- which the author's own evidence says has no mutant of its
own -- rests on a control that would not notice the state function going size-only or shallow for
24 of the 25 files it guards. The author's S3 and S5 mutants are coarser versions of M2 and M9/M10
and are killed; these narrower ones are not.
**Verified:** yes. Each mutant was applied to the helper source and the control function was
called directly: `M1 ... control PASSES (mutant SURVIVES)`, likewise M2, M9, M10. Killed in the
same run: prefix without the separator (M3), any `demo1a_runs` child accepted (M4), non-recursive
walk (M5), bytes not read (M6), predicate always clean (M7), non-directory root read as absent
(M8). An eleventh mutant, an arbitrary extra carve-out, also survives; no control could enumerate
those and it is not counted.
**Fix:** add to the control: a file at `demo1a_runs`
(`== ["demo1a_runs"]`); a same-length change (`{}` to `[]`) to `package.json`; a change to
`retained_responses/RESP-0001.body`; and a symlinked root asserting `["."]`, guarded by a skip
when `os.symlink` raises.

### P31R5-WR-06: The record's byte pin is on a path with no `-text` attribute

**File:** `tests/test_demo1b_run.py:87-97`, `:1675`, `:1704`; `.gitattributes` (no entry for the record)
**Issue:** `_is_absent_or_the_authorized_record` hashes the working-tree bytes and compares them
with the blob's digest. That holds only where checkout does no end-of-line conversion. This
repository's local config has `core.autocrlf=false`, but the system-level config on this machine
has `true` (`C:/Program Files/Git/etc/gitconfig`), and `git check-attr` reports `text: unspecified`
for `.planning/v4.1-DEMO1B-CONSUMPTION.json`. A fresh clone therefore materialises the 31-line LF
record as CRLF, its digest is
`d1802088a21e68944849ef4215f12796adf6b6bf3c91c2b351c28db336586799`, and both
`test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record` cases fail at `:1675`
while the control, which reads the blob, passes.

The failure is closed, not open. It is a Warning because it is the defect class `.gitattributes`
documents four times (WR-02, N1/N2, the frozen schemas, the Phase 26 goldens) and fixes each time
with a path-scoped `-text`, and because the comment at `:87-89` -- "either absent (a checkout
without it) or exactly these bytes" -- is wrong about which other state a checkout can be in: no
checkout of a commit carrying this test lacks the record, but one can carry it as CRLF.
**Verified:** yes.
`git -c core.autocrlf=true cat-file --filters --path=.planning/v4.1-DEMO1B-CONSUMPTION.json 52f03dda...`
piped to `sha256sum` gives `d1802088...`; the predicate, extracted and called on the on-disk bytes
with LF replaced by CRLF, returns `False`; `git config --show-origin --get-all core.autocrlf` shows
the two values. A fresh clone was not made.
**Fix:** add `.planning/v4.1-DEMO1B-CONSUMPTION.json -text` to `.gitattributes`, in the file's
existing style, and correct the comment. Do not normalise line endings inside the predicate; that
would widen what it accepts. `.gitattributes` may be a pinned path for some other gate (as
`.gitignore` is); that was not checked and should be before the edit.

### P31R5-WR-07: Absence of a now-tracked record is still accepted, and nothing pins its presence

**File:** `tests/test_demo1b_run.py:96-97`, `:1675`, `:1704`, `:1714`
**Issue:** The ruling's option reads "allow exactly the one authorized run directory and the
committed record". The predicate allows the committed record *or no record*. Before the run,
absence was the invariant. After it, the record is a tracked file and is what makes
`demo1b_run` refuse a second start; its absence is the one state in which the consumed
authorization looks unconsumed. With the record deleted (and the deletion committed, or simply
present at session start), `:1675` and `:1704` pass, the control passes (it reads the historical
commit and asserts `_is_absent_or_the_authorized_record(None)` at `:1714`), and the autouse
fixture passes (absent before, absent after). No test in `tests/` asserts the real record exists:
every use of `_REAL_RECORD_PATH` is a before/after comparison or the path pin at
`tests/test_demo1b_consumption_record.py:339`.

This is not a state the old assertion rejected, so it is not a regression. It is a Warning because
the implementation is wider than the ruled wording, the justification given for the width does not
describe a reachable checkout (see WR-06), and the author's mutant R3 shows the control
deliberately pins the acceptance of absence.
**Verified:** by reading and by search (`_REAL_RECORD_PATH|CONSUMPTION_RECORD_PATH` across
`tests/*.py`), and `predicate(None): True` from the extracted predicate. The record was not moved
or deleted.
**Fix:** for the developer, not an agent: either rule that absence stays acceptable, or have the
two real-record assertions require the authorized bytes and drop `:1714`. A gate asserting that the
committed record exists and hashes to the pin would close the gap without touching the ruled
lines.

## Info

### P31R5-IN-01: The real-tree check is still anchored to the working directory

**File:** `tests/test_aa4_run_record_sink.py:146`, `:168-170`
**Issue:** `Path("evidence")` is cwd-relative, as the original line was, and the only anchor is
`Path("pyproject.toml").is_file()` at `:168`. The sibling worktree
`C:\temp\standars\hayes-aa4-runtime-promotion` has a `pyproject.toml` and no `evidence/`, so from
that directory all three assertions pass with nothing examined. The same file already reaches the
tree by an absolute path (`aa4_run_record_sink.EVIDENCE_RUNS_DIR`, `:406`), and
`aa4_run_record_sink.REPOSITORY_ROOT / "evidence"` needs no new import. Not introduced by this
commit; carried forward by it.
**Verified:** the helper works with a relative root (probe S10); the sibling's `pyproject.toml`
exists and its `evidence/` does not (`ls`). pytest was not run from another directory.
**Fix:** use `aa4_run_record_sink.REPOSITORY_ROOT / "evidence"` at `:146`, `:169`, `:170`.

### P31R5-IN-02: NTFS alternate data streams are invisible to the state

**File:** `tests/test_aa4_run_record_sink.py:100-106`
**Issue:** A stream written to `package.json:planted` or to `evidence:planted` changes neither the
state nor the predicate's answer.
**Verified:** yes. Probe S11: `alternate data streams detected: False offenders []`.
**Fix:** none proposed; recorded so the limit is known. The sink refuses `:` in a `run_id`.

### P31R5-IN-03: Two other test files still describe the sink test as asserting absence

**File:** `tests/test_demo1a_run_entrypoint.py:1098`; `tests/test_demo1a_certification_replay.py:33`
**Issue:** The first says "`tests/test_aa4_run_record_sink.py:127` asserts `evidence/` does not
exist"; that line is now `:169` and asserts something else. The second says "the real `evidence/`
stays absent (H11; `tests/test_aa4_run_record_sink.py`)". Neither file is in this commit.
**Verified:** by reading.
**Fix:** update the first docstring if that file is not certification-digested (not checked). The
second file is a digested path of the DEMO-1A certification and the ruling forbids editing it;
leave it and record the drift.

### P31R5-IN-04: A failure at `:170` would print real evidence bytes

**File:** `tests/test_aa4_run_record_sink.py:170`
**Issue:** The assertion compares two tuples that hold the full bytes of the real package and its
24 retained responses. pytest's assertion introspection prints a diff of the operands on failure,
which would put non-promoted evidence content into test output and any log that captures it.
`tests/test_demo1b_run.py:121` has the same shape and predates this commit.
**Verified:** not run (it would need a change to the real tree).
**Fix:** hold `hashlib.sha256(content).hexdigest()` in the state instead of the bytes.

### P31R5-IN-05: The control binds the digest to a commit object, not to history

**File:** `tests/test_demo1b_run.py:1718-1725`
**Issue:** `blob_at_commit` resolves any commit in the object store. The control does not check
that `a0117dfbeb` is an ancestor of `HEAD`, that `HEAD` carries the same blob, or the comment's
claim (`:88`) that the record "was committed alone". All three hold today.
**Verified:** yes, by hand: `git show --stat a0117dfbeb...` lists one file, 31 insertions;
`git rev-list HEAD` contains the commit; `HEAD:` and `a0117dfbeb:` both resolve the path to blob
`52f03dda7f17d124585bf5dbc7153fb6f22de928`, as does the index; the blob's sha256 is the pinned
`5804471d...`.
**Fix:** optional. `blob_at_commit("HEAD", ...) == blob` would bind the pin to the checked-out
history as well.

## Verified

| What | Result |
| --- | --- |
| `tests/test_aa4_run_record_sink.py`, whole file, `-q -p tests.aa4_suite_netblock` | `20 passed in 3.59s` |
| `tests/test_demo1b_run.py -k "test_the_real_record_check_accepts_only_absence_or_the_authorized_bytes or test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record"`, same flags | `3 passed, 130 deselected in 16.56s` |
| `ruff check --no-cache` on the two files (no `--fix`) | `All checks passed!` |
| `_real_record_reach_problems` (extracted from `tests/test_demo1b_consumption_record.py`) over both files | `[]` and `[]` |
| D4-16 arm two predicate over the sink test file | `[]` |
| Lines over 100 characters in the two files | none |
| sha256 of both test files, before and after | `58dc3458...d159a` and `46c026ca...28170`, unchanged |
| `find evidence \| wc -l`, before and after | 29 and 29 |
| `git status --porcelain \| wc -l` before writing this file | 265 |

The removed lines in the diff are exactly the three ruled assertions and the one comment line above
the sink assertion. No import was added to either file, so the per-file import pin at
`tests/test_demo1b_phase30_governance.py:271` is unaffected. The governance map and the extended
lint pin name the sink test file by path only.

## Not checked

- The other 130 tests in `tests/test_demo1b_run.py`, and the full suite.
- Every gate outside the two files as a pytest run: `tests/test_aa4_run_orchestration_purity.py`,
  `tests/test_aa4_suite_lint.py`, the line-length regression gate, the credential sweep,
  `tests/test_demo1b_phase30_governance.py`, `tests/test_demo1b_consumption_record.py`. They were
  read, and two of their predicates were executed out of process as listed above; the author's
  `245 passed` for that set was not reproduced.
- The author's eight disarm mutants were not rerun. Neither test file was mutated on disk.
- Any behaviour on a non-Windows platform or on a Python other than 3.12.10. The symlink and
  junction results in WR-03 depend on 3.12's `rglob` and `is_file` semantics.
- A real fresh clone under `core.autocrlf=true` (WR-06 rests on `cat-file --filters`).
- An unlistable directory *inside* the run directory, hard links, long paths, and concurrent
  writers.
- Whether `.gitattributes` or `tests/test_demo1a_run_entrypoint.py` is pinned or digested by
  another gate.
- No stray was planted under the real `evidence/` and the real record was not moved, so every
  claim about the real-tree assertions firing rests on the helpers applied to scratch trees.
- `ruff format --check` reports both files would be reformatted; one cited line is at `:2391`, not
  in this diff. Whether the format differences are confined to pre-existing lines was not
  established, and the project does not appear to gate on formatting.

---

_Reviewed: 2026-10-02T00:55:58Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
