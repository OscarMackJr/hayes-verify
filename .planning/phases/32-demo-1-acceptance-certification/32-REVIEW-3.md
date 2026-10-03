---
phase: 32-demo-1-acceptance-certification
reviewed: 2026-10-03T00:00:00Z
depth: deep
round: 3
diff: bf816f68e2..86f03cc693
files_reviewed: 1
files_reviewed_list:
  - tests/test_demo1b_acceptance_gate_record.py
findings:
  critical: 1
  warning: 3
  info: 2
  total: 6
status: issues_found
---

# Phase 32: Code Review Report, round 3 (fix diff)

**Reviewed:** 2026-10-03
**Depth:** deep
**Files Reviewed:** 1
**Status:** issues_found

## Summary

This round reviews the two fix commits for round 2's ruled findings:

- `245f46a7c7` (R2-CR-01)
- `86f03cc693` (R2-WR-04)

The debt items R2-WR-01, R2-WR-02, R2-WR-03, R2-WR-05 and the R2 Info items are out of scope.
Finding IDs use the `R3-` prefix.

How the evidence was gathered:

- A scratch script (outside the repository, run with `./.venv/Scripts/python.exe`) imported the
  real test module and ran every round-2 input against the fixed functions. It used `tmp`
  directories and two throwaway git repositories under the scratchpad.
- `head_checkpoint_bytes` was run against this repository. It was also run against a scratch
  repository, with `REPO_ROOT` rebound, in four states: attached HEAD, detached HEAD, path removed
  at HEAD, and unborn HEAD.
- `tests/test_demo1b_acceptance_gate_record.py` was run once as a whole: `35 passed in 0.95s`.
  Before the run, the process check printed `0`.
- No repository file other than this report was written.

### 1. Does each fix close its round-2 finding?

| Round-2 input | Result now |
|---|---|
| R2-CR-01: `_valid_record("Meets")` saved as `DEMO_1_ACCEPTANCE_RECORD_FINAL.json`, judged against HEAD's unruled checkpoint | Refused, with 6 problems including `not at the canonical name` and `ACCEPTANCE item is not ruled`. The schema sweep alone still returns `[]`, as designed. |
| R2-WR-04.1: a record faithful to an uncommitted working-tree ruling while HEAD is unruled | `committed_records_follow_head_ruling_problems` returns 6 problems. |
| R2-WR-04.2: every item's `provenance` set to `2099-12-31` | 3 problems |
| R2-WR-04.2: an Other item's notes set to `"an invented condition"` | 1 problem |
| R2-WR-04.2: `checkpoint.ruling_commit` = `"0"*40` | **`[]`** from both the ruling check and the schema |
| R2-WR-04.2: `checkpoint.sha256_at_ruling_commit` = `"0"*64` | **`[]`** from both the ruling check and the schema |

R2-CR-01 is closed for its literal input, which is any file name in the flat `docs/demo1b/`
directory. It is **not** closed for the same record one directory level down (R3-CR-01).

R2-WR-04 is closed for whole-item comparison and for reading the checkpoint from HEAD. The two
commit and digest fields stay unchecked. Round 2's own fix text deferred those to 32-09's binding
test, and 32-09 Task 1 adds that test in the same commit as the record. So this is the agreed
deferral, not a new hole. It does mean that until 32-09 lands, nothing ties those two fields to
anything.

### 2. Did either fix introduce a new fail-open?

**Can an ACCEPTED record pass without a verbatim `Meets` on ACCEPTANCE in the checkpoint at HEAD?**

- A record that the scan sees (any `*.json` directly in `docs/demo1b/`): **no**. The HEAD test
  judges it against the HEAD blob, and `acceptance_state_of` gives `ACCEPTED` only for `"Meets"`.
- A record that the scan does not see: **yes**. This covers a subdirectory of `docs/demo1b/`,
  anywhere else in the tree (R3-CR-01), or a record committed at HEAD but absent from the working
  tree (R3-WR-01).

**Does the HEAD read fail closed?** Yes, in every case tested:

| Case | Result |
|---|---|
| Detached HEAD | Reads the blob correctly (`rev-parse --verify HEAD^{commit}` resolves it) |
| Path missing at HEAD | Bare `StopIteration` from `next()`, which pytest reports as a failure (diagnostics: R3-IN-01) |
| Unborn HEAD | `GitReadError` |
| Real repository | The HEAD blob is byte-equal to the working tree and has no CR byte |

**Is any record path still unchecked?** Yes. Every new scan uses the non-recursive
`directory.glob("*.json")` over `docs/demo1b/` (R3-CR-01).

**Is "no record, plus a working tree that differs from HEAD, is not flagged" safe?** Yes, on its
own. 32-08 must be able to write the ruling into the working tree before it commits R, and with no
record nothing claims acceptance. It is only as safe as the record discovery that gates it, though.
A record the scan cannot see also switches off the working-tree == HEAD comparison (R3-CR-01).

### 3. Do these fixes break or contradict 32-09's flow?

The working-tree == HEAD requirement **holds**:

- After R, HEAD is R and the checkpoint equals R's blob.
- 32-09 writes the record into the working tree. The new tests then judge it against R's blob,
  which is the same blob 32-09 builds from.
- After the record commit, HEAD's checkpoint is still R's blob, as 32-09's own precondition
  `git diff --quiet <R> HEAD -- <checkpoint>` requires.
- Line endings are not a hazard here:
  - `_item_sections` normalises CR/LF before parsing.
  - The repository-local `core.autocrlf` is `false`, so no conversion happens in this worktree.

There are two contradictions, though:

- A faithful `NOT_RULED` record for an unasked or unruled ACCEPTANCE item is now refused by three
  tests, while 32-09 requires such a record to be written (R3-WR-02).
- 32-09 hard-codes `31 passed` as an acceptance criterion. The file already has 35 tests
  (R3-WR-03).

### 4. Was any existing assertion altered?

No.

- `git diff bf816f68e2..86f03cc693 -- tests/test_demo1b_acceptance_gate_record.py` has 0 removed
  lines.
- The only change to existing code is a new `else:` branch in `acceptance_record_ruling_problems`.
  It can only add problems:
  - its `== []` callers still pass a builder-identical record;
  - its `!= []` callers are only strengthened.
- The round-1 control `committed_acceptance_record_problems(valid_dir) == []` for a ruling-free
  ACCEPTED record is unchanged.

## Narrative Findings (AI reviewer)

## Critical Issues

### R3-CR-01: A fabricated ACCEPTED record one directory below `docs/demo1b/` passes every test, and also switches off the working-tree == HEAD check

**File:** `tests/test_demo1b_acceptance_gate_record.py:2496-2508` (`_acceptance_kind_records`),
`:1565-1569` (sweep), `:2604-2612` (`committed_records_follow_head_ruling_problems`), `:2485`

**Issue:** R2-CR-01's defect was that the ruling check is bound to one location while a fabricated
record can sit at another. The fix widens the bound from "one file name" to "any file name directly
in `docs/demo1b/`". The record is still one path step away:

- every discovery function uses `directory.glob("*.json")`, which does not recurse;
- the pre-existing branch at `:2485` looks only at `ACCEPTANCE_RECORD_PATH`;
- no other test in `tests/test_demo1b*.py` scans `docs/` for `record_kind` (checked with grep: the
  only `rglob` sweeps cover run and evidence directories).

The new test is named `test_every_acceptance_record_follows_the_ruling_...`, but it governs only
one flat directory. ACCEPT-03 ("never recorded as accepted without the developer's verbatim
ruling") is unenforced for any other location. Because the working-tree == HEAD comparison only
runs when `_acceptance_kind_records(directory)` is non-empty, the same placement also disables
that check.

**Reproduced** with the HEAD checkpoint unruled (`ruled_selection` is all `None`):

```python
fab = g._canonical_text(g._valid_record("Meets"))      # acceptance_state ACCEPTED
# written as <dir>/final/DEMO_1_ACCEPTANCE_RECORD.json
g.committed_acceptance_record_problems(dir)                                   # -> []
g.acceptance_records_follow_ruling_problems(dir, head_text)                   # -> []
g.committed_records_follow_head_ruling_problems(dir, head, head + b"x")       # -> []
```

The same record at `<dir>/DEMO_1_ACCEPTANCE_RECORD_FINAL.json` gives 6 problems.

Committed as `docs/demo1b/final/DEMO_1_ACCEPTANCE_RECORD.json`, or as
`docs/DEMO_1_ACCEPTANCE_RECORD.json`, it passes all 35 tests in the file. That includes:

- `test_every_committed_acceptance_record_validates_against_the_closed_schema`;
- `test_every_acceptance_record_follows_the_ruling_and_sits_at_the_canonical_path`;
- `test_the_acceptance_record_is_judged_against_the_checkpoint_committed_at_head`.

**Fix:** discover records over the whole committed tree, and over the working tree under `docs/`,
recursively. Every acceptance-kind document found anywhere must be at the canonical path. Use the
reader the file already imports, and no `subprocess` (P32-H13):

```python
def _committed_acceptance_kind_paths() -> list[str]:
    head = demo1a_git_reader.resolve_head_commit(repository_root=REPO_ROOT)
    found = []
    for path, (_mode, blob) in demo1a_git_reader.walk_blobs(head, repository_root=REPO_ROOT).items():
        if not path.endswith(".json"):
            continue
        try:
            document = json.loads(
                demo1a_git_reader.read_blob_bytes(blob, repository_root=REPO_ROOT).decode("utf-8")
            )
        except ValueError:
            continue
        if isinstance(document, dict) and document.get("record_kind") == ACCEPTANCE_RECORD_KIND:
            found.append(path)
    return found

def _acceptance_kind_records(directory: Path) -> list[tuple[Path, dict]]:
    ...
    for path in sorted(directory.rglob("*.json")):   # was glob
        ...
```

Then:

- Assert that `_committed_acceptance_kind_paths()` is a subset of
  `{ACCEPTANCE_RECORD_PATH.relative_to(REPO_ROOT).as_posix()}`.
- Run the HEAD test with `directory=REPO_ROOT / "docs"` and `rglob`.
- Change the canonical-name check from `path.name !=` to `path != ACCEPTANCE_RECORD_PATH`. With
  recursion, `final/DEMO_1_ACCEPTANCE_RECORD.json` would otherwise pass the name check.
- Add a `tmp_path` control for the `final/DEMO_1_ACCEPTANCE_RECORD.json` input above.

## Warnings

### R3-WR-01: The "committed" records are read from the working tree, so a record committed at HEAD but absent from or different in the working tree is never judged

**File:** `tests/test_demo1b_acceptance_gate_record.py:2601-2632`

**Issue:** R2-WR-04 moved the *checkpoint* side to HEAD. The *record* side of
`committed_records_follow_head_ruling_problems` is still `DEMO1B_DOCS` on disk.

- If a fabricated ACCEPTED record is committed and then deleted, or replaced by a faithful one, in
  the working tree, `_acceptance_kind_records` sees nothing or sees the faithful copy. The
  function returns `[]`, and the working-tree == HEAD gate does not fire either.
- Reproduced trivially: `committed_records_follow_head_ruling_problems(<empty dir>, head, head)`
  returns `[]`, whatever HEAD holds.

This is the mirror image of R2-WR-04.1. Like that finding, it is latent: it needs uncommitted
divergence, and a fresh checkout catches it. In this protected worktree, though, which is never
reset, a divergence can persist indefinitely. Also, `gsd-sdk commit` stages only the named
document.

**Fix:** judge the HEAD record blobs as well as the working-tree files. Use the HEAD walk from
R3-CR-01, and apply `acceptance_record_ruling_problems(head_text, json.loads(blob))` to each
committed record. Alternatively, for the canonical path, require the working-tree record bytes to
equal its HEAD blob whenever either one exists.

### R3-WR-02: A faithful `NOT_RULED` record for an unasked or unruled ACCEPTANCE item is refused by three tests, contradicting 32-09

**File:** `tests/test_demo1b_acceptance_gate_record.py:2385-2387`, now reached from `:2529` and
`:2622-2627`

**Issue:** `acceptance_record_ruling_problems` reports `"the checkpoint's ACCEPTANCE item is not
ruled"` whenever the ACCEPTANCE selection is `None`. The line comes from the round-1 fix
`92455e09f9`. These two commits make it reach the all-records test and the HEAD test, so a faithful
record now fails three tests. 32-09 says:

- its must-have: "NOT_RULED on Not ruling now **or an unasked item**";
- its objective: "It runs whenever R exists, whatever was ruled".

Reproduced:

```python
t = g._checkpoint_text({"ACCOUNTED": "Meets", "TRACEABLE": "Meets"},
                       asked=frozenset({"ACCOUNTED", "TRACEABLE"}))
r = g._built(t)                       # acceptance_state NOT_RULED
g.acceptance_record_problems(r)       # -> []  (schema admits it)
g.acceptance_record_ruling_problems(t, r)
# -> ["the checkpoint's ACCEPTANCE item is not ruled"]
```

The asked-but-unruled variant (sentinel body) gives the same result. If R records the limbs only,
32-09 Task 1 builds a valid record that its own verify run then fails. The executor stops, or is
pressured to edit an assertion, which goes to the developer under the Phase 27 precedent. This is
fail-closed, not fail-open, but it blocks a ruled path.

**Fix:** refuse an unruled ACCEPTANCE only when the record claims more than `NOT_RULED`. For
example, drop the unconditional `if acceptance is None` problem and rely on
`acceptance_state_of(None) == "NOT_RULED"` plus the whole-item comparison, which already pins
`asked`, the selection and the provenance to the checkpoint. Keep the control
`acceptance_record_ruling_problems(unruled, _valid_record("Meets")) != []` (it still fires on the
state mismatch). Add a control that a faithful unasked-ACCEPTANCE record gives `[]`. Because this
changes an existing function's behaviour, route it to the developer before applying it.

### R3-WR-03: 32-09's hard-coded test counts are already wrong

**File:** `.planning/phases/32-demo-1-acceptance-certification/32-09-PLAN.md:25, 40, 99, 145, 180,
190`, against `tests/test_demo1b_acceptance_gate_record.py` (35 `def test_` today: 32 at
`bf816f68e2`, plus 3)

**Issue:** 32-09's acceptance criteria require the gate file to read `31 passed` after adding one
test, and Task 2 requires `95 passed (25 + 39 + 31)`. After these commits the file holds 35 tests,
so 32-09's single addition gives 36. Executed literally, 32-09 Task 1 and Task 2 fail their own
acceptance criteria on a correct outcome. 32-07 already pre-registered a full-suite line that is
to be "re-counted for any review-fix test". 32-09 has no such clause.

**Fix:** before 32-09 is dispatched, amend its counts to `36` and `100 (25 + 39 + 36)`, re-counted
after any further review fix. Alternatively, phrase them as "N0 + 1, where N0 is the count recorded
before Task 1".

## Info

### R3-IN-01: `head_checkpoint_bytes` fails with a bare, message-less `StopIteration`

**File:** `tests/test_demo1b_acceptance_gate_record.py:2586-2597`

This fails closed (reproduced: path removed at HEAD gives `StopIteration` with an empty message,
and pytest reports a failure). The failure, however, does not say which path component was
missing. Inside a generator or generator-based fixture it would also turn into `RuntimeError`. Use
`next(..., None)` and `raise AssertionError(f"{name} not in HEAD tree at {commit}")`.

### R3-IN-02: Two tests still judge against the working-tree checkpoint, under "committed" names

**File:** `tests/test_demo1b_acceptance_gate_record.py:2465, 2487, 2529`

`test_a_committed_acceptance_record_follows_the_committed_checkpoint_ruling` and the first
assertion of `test_every_acceptance_record_follows_...` still pass `_read_record()`, which reads
the working tree. They are now subsumed by the HEAD test, which also requires working tree == HEAD
when a record exists, so this is not a hole. The names still overstate what those lines check, and
the line at `:2628-2629` repeats the function's own equality check. Consider passing
`head_checkpoint_bytes().decode("utf-8")` in both places.

---

_Reviewed: 2026-10-03_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
