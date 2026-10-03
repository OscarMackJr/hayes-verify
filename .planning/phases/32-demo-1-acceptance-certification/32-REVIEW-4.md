---
phase: 32-demo-1-acceptance-certification
reviewed: 2026-10-03T00:00:00Z
depth: deep
round: 4
diff: 24850fdb4a..b9db81a7b3
files_reviewed: 1
files_reviewed_list:
  - tests/test_demo1b_acceptance_gate_record.py
findings:
  critical: 0
  warning: 1
  info: 3
  total: 4
status: issues_found
---

# Phase 32: Code Review Report, round 4 (fix diff)

**Reviewed:** 2026-10-03
**Depth:** deep
**Files Reviewed:** 1
**Status:** issues_found

## Summary

This round reviews the two fix commits for round 3's ruled findings:

- `4896e07a4d` (R3-CR-01 and R3-WR-01)
- `b9db81a7b3` (R3-WR-02, ruling "Allow faithful NOT_RULED")

Debt carried from earlier rounds is out of scope. That includes R3-WR-03 (32-09's hard-coded
counts) and the unchecked `checkpoint.ruling_commit` and `sha256_at_ruling_commit`, which are
deferred to 32-09. Finding IDs use the `R4-` prefix.

How the evidence was gathered:

- A scratch script outside the repository, run with `./.venv/Scripts/python.exe`, imported the
  real test module. It ran the round-3 inputs and the new edge inputs against the fixed functions,
  using the real HEAD checkpoint blob (all three selections `None` today) and a `tempfile`
  directory tree.
- `head_json_entries()` was run against this repository: 149 `*.json` blobs at HEAD, 0
  acceptance-kind, 0 that fail to parse. The working-tree `docs/` holds 29 `*.json`, 0
  acceptance-kind.
- `tests/test_demo1b_acceptance_gate_record.py` was run once as a whole: `39 passed in 8.93s`.
  Before the run, the process check printed `0`.
- No repository file other than this report was written.

**Result: no Critical.** Both round-3 findings are closed for their inputs. I found no route to an
unsupported `ACCEPTED`, or to `phase_may_close=True`, through the record the orchestrator reads.
One Warning remains: the HEAD-bytes judgement silently skips some committed records that it
cannot decode or that it does not recognise as `.json`.

### 1. Does each fix close its round-3 finding?

Every reproduction was judged against the real HEAD checkpoint, which is unruled.

| Input | Result now |
|---|---|
| R3-CR-01: `_valid_record("Meets")` at `docs/demo1b/final/DEMO_1_ACCEPTANCE_RECORD.json`, working tree | 5 problems, including `not at the canonical path` and `acceptance_state 'ACCEPTED' is not 'NOT_RULED'` |
| The same record at HEAD only | 5 problems |
| The same at `docs/DEMO_1_ACCEPTANCE_RECORD.json`, working tree or HEAD | 5 problems each |
| Either path with the working-tree checkpoint ≠ HEAD | `the working-tree checkpoint is not byte-equal to the HEAD blob` also fires. A misplaced record no longer switches that check off. |
| Both files written to a real `tmp` tree, then `working_tree_json_entries(root/"docs", root)` | Both found, 10 problems |
| The legacy `acceptance_records_follow_ruling_problems(<tmp>/docs/demo1b, head)`, now with `rglob` | 5 problems for the nested file |
| R3-WR-01: fabricated record at the canonical path at HEAD, absent from the working tree | `HEAD docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json: acceptance_state 'ACCEPTED' is not 'NOT_RULED'`, and more |
| R3-WR-01: fabricated at HEAD, replaced by a faithful copy in the working tree (ruled checkpoint) | The HEAD record is refused: `acceptance_state 'ACCEPTED' is not 'NOT_ACCEPTED'`, provenance mismatch |

R3-CR-01 is closed. R3-WR-01 is closed for any HEAD record that parses. The exception is a record
that does not decode as UTF-8 JSON, or whose suffix is not lowercase `.json` (R4-WR-01).

### 2. Did either fix introduce a new fail-open?

**Can an ACCEPTED record pass without a verbatim `Meets` on ACCEPTANCE in the checkpoint at HEAD?**
No, not for any record the orchestrator can read.

- 32-09's close command reads `ACCEPTANCE_RECORD_PATH` from the working tree with
  `read_text(encoding="utf-8")` and `json.loads`, then indexes `['acceptance_state']`.
- For that command to produce a state, the file must be UTF-8 JSON (no BOM) holding a dict with an
  `acceptance_state` key.
- Any such dict is acceptance-kind under `_is_acceptance_kind` (the `"acceptance_state" in
  document` limb).
- `working_tree_json_entries()` always covers the canonical path, because it is under `docs/`.
  It decodes the same bytes with the same codec and parser.
- So the consumed file is always judged against the HEAD checkpoint. There, `acceptance_state_of`
  yields `ACCEPTED` only for the exact string `Meets`. `'meets'` and `'Meets '` raise
  `ValueError`, and a mismatch fails.
- Symlinks give no route. A symlinked canonical path is read through `read_bytes()`, which follows
  the link, so the scan judges the same bytes the consumer reads.

**Did dropping the ruled requirement admit anything other than a faithful NOT_RULED record?** No,
not at the level of the ruling check. Against both the unasked checkpoint and the
asked-but-unruled checkpoint, the faithful `_built` record gives `[]` and the state `NOT_RULED`.
Each of the following gives at least one problem:

- `acceptance_state` set to `ACCEPTED`, `NOT_ACCEPTED`, `OTHER_UNRESOLVED` or `None`;
- the ACCEPTANCE option set to `Meets`;
- the ACCEPTANCE item's `asked` flipped;
- a limb option flipped.

Two departures pass the ruling check:

- an extra top-level field;
- a duplicated item (`by_id` keeps the last one).

The closed schema refuses both, but only at the canonical path. Both are pre-existing behaviour of
the R2-WR-04 comparison, not something the drop introduced, and neither can change
`acceptance_state` away from `NOT_RULED`. `phase_may_close("NOT_RULED")` is `False`.

**Is any location still unscanned?** Every committed blob whose path ends in lowercase `.json` is
read. The gaps are R4-WR-01's:

- blobs that fail UTF-8 or JSON decoding are skipped (BOM, UTF-16);
- `.JSON` and other non-lowercase suffixes are not read at HEAD.

The working tree outside `docs/` is out of scope by instruction. Submodule (gitlink) entries named
`*.json` make `read_blob_bytes` raise, which fails closed.

**Does the HEAD walk fail closed on read errors?** Yes.

- `head_json_entries` has no `try`.
- `resolve_head_commit`, `read_commit`, `read_tree` and `read_blob_bytes` raise `GitReadError` on a
  non-zero git exit.
- `parse_raw_tree` raises on truncation or on a non-UTF-8 name.
- The real-tree test also guards against a vacuous pass: `assert head_entries`, at least one
  `docs/` path at HEAD, and `assert working_entries`.

What does not fail closed is the *parse* step after a successful read (R4-WR-01).

### 3. Does 32-09's flow still work?

Yes.

- **After R** (checkpoint only): no acceptance-kind document exists at HEAD or in `docs/`. The new
  test returns `[]` and does not compare the working-tree checkpoint with HEAD.
- **32-09 Task 1, before its commit:** the record exists only in the working tree. It is judged
  against the HEAD checkpoint, which is R's blob and the blob 32-09 builds from. The working-tree
  checkpoint equals HEAD, as 32-09's precondition requires.
- **After the record commit:** the record is at the canonical repository path at HEAD and is
  judged by its HEAD bytes against the same blob. The working-tree copy is byte-identical.
- **NOT_RULED outcomes:** an unasked or `Not ruling now` ACCEPTANCE now yields a faithful
  `NOT_RULED` record that passes, as 32-09's must-have requires. This closes R3-WR-02's
  contradiction.
- **Task 1 step 4 (RED edit-and-restore):** these edits also make the new test fail while they are
  applied. That is harmless, because 32-09 restores the record by sha256.

R3-WR-03 is still open as carried debt: the file now has 39 tests, so 32-09's single addition
gives 40, not 31.

### 4. Was any existing assertion altered?

No assertion line was removed or edited. The 6 removed lines in the test file are:

- 2 docstring lines;
- the `if acceptance is None:` problem (2 lines), as ruled;
- `glob` → `rglob` in `_acceptance_kind_records`;
- `path.name !=` → relative-path `!=` in `acceptance_records_follow_ruling_problems`.

The last two can only add problems. The drop narrows the margin of three existing `!= []` controls
against the unruled checkpoint (`:2469`, `:2543`, `:2557`), and of `:2643`. Re-run, each still
fires for a reason that remains: the state mismatch, the item mismatch, or the canonical name. No
existing `== []` assertion depended on the dropped problem.

## Narrative Findings (AI reviewer)

## Warnings

### R4-WR-01: The HEAD-bytes judgement silently skips a committed record that does not decode, or whose suffix is not lowercase `.json`, including at the canonical path

**File:** `tests/test_demo1b_acceptance_gate_record.py:2719-2724` (`acceptance_kind_documents`:
the `endswith(".json")` filter and `except ValueError: continue`), `:2755` (`head_json_entries`
filter)

**Issue:** R3-WR-01's fix states that "a record present at HEAD is judged by its HEAD bytes". That
holds only for blobs that decode as BOM-less UTF-8 JSON and whose path ends in lowercase `.json`.
Anything else is dropped without a problem being reported.

The old unparseable-file sweep, `committed_acceptance_record_problems`, reads only the
working-tree `docs/demo1b/` directory, and only flat (`:1569`, `glob`). So nothing reports a
committed record at HEAD that fails to parse. Reproduced against the real HEAD checkpoint (unruled):

```python
fab = g._canonical_text(g._valid_record("Meets")).encode("utf-8")       # ACCEPTED
canon = "docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json"
g.acceptance_records_at_head_and_working_tree_problems([(canon, b"\xef\xbb\xbf" + fab)], [], head, head)  # -> []
g.acceptance_records_at_head_and_working_tree_problems([(canon, fab.decode().encode("utf-16"))], [], head, head)  # -> []
g.acceptance_records_at_head_and_working_tree_problems(
    [("evidence/x/DEMO_1_ACCEPTANCE_RECORD.JSON", fab)], [], head, head)  # -> []
```

On this Windows tree the working-tree scan is case-insensitive:
`Path.rglob("*.json")` returns `A.JSON`. The HEAD filter is case-sensitive, so the two halves
disagree about `.JSON`.

**Concrete scenario.** This protected worktree is never reset, and `gsd-sdk commit` stages only
the named file. Suppose a UTF-16 or BOM-prefixed ACCEPTED record is committed at the canonical path
while the working tree holds a faithful `NOT_RULED` copy. Then all 39 tests pass, and HEAD carries
an `ACCEPTED` claim that no check has read. That is the R3-WR-01 shape again, for the encodings the
skip covers.

**Why this is not Critical.**

- 32-09's close command cannot consume such a blob: `read_text(encoding="utf-8")` plus
  `json.loads` raises on a BOM or UTF-16.
- On a fresh checkout, the flat working-tree sweep reports the canonical file as unparseable.
- A `.JSON` file is never at the canonical path, which the consumer reads.

No route reaches `phase_may_close=True`.

**Fix:** report rather than skip. At HEAD today there are 149 `*.json` blobs and 0 that fail to
parse, so a strict rule costs nothing:

```python
def acceptance_kind_documents(entries):
    found = []
    for path, data in sorted(entries):
        if not path.casefold().endswith(".json"):
            continue
        try:
            document = json.loads(data.decode("utf-8"))   # a BOM still fails here, by design
        except ValueError:
            found.append((path, {"__unparseable__": True}))  # or return a separate problem list
            continue
        ...

def head_json_entries():
    ... if path.casefold().endswith(".json")
```

Then make `acceptance_kind_record_problems` emit `f"{path}: does not parse as UTF-8 JSON"` for
those entries. At a minimum, do this for any path whose casefolded form equals the canonical path
or contains `acceptance_record`. Add controls for the BOM, UTF-16 and `.JSON` inputs above.

## Info

### R4-IN-01: The legacy canonical-name message is misleading for nested paths

**File:** `tests/test_demo1b_acceptance_gate_record.py:2516-2517`

The check now compares the relative path, but the message still prints `path.name`. For
`final/DEMO_1_ACCEPTANCE_RECORD.json` it reads
`DEMO_1_ACCEPTANCE_RECORD.json: not at the canonical name DEMO_1_ACCEPTANCE_RECORD.json`.
Print `path.relative_to(directory).as_posix()` instead.

### R4-IN-02: Two discovery rules coexist

**File:** `tests/test_demo1b_acceptance_gate_record.py:2496-2508` (`_acceptance_kind_records`,
exact kind only) vs `:2701-2711` (`_is_acceptance_kind`, which also matches a variant kind or an
`acceptance_state` key)

The legacy tests (`:2529`, `:2608`, `:2628`) gate their working-tree == HEAD comparison on the
narrower rule. The new real-tree test subsumes them, so this is not a hole. Still, a reader of the
older test would conclude that a variant-kind record does not trigger the comparison. Consider
having `_acceptance_kind_records` call `_is_acceptance_kind`.

### R4-IN-03: Any future committed fixture carrying an `acceptance_state` key fails the real-tree test

**File:** `tests/test_demo1b_acceptance_gate_record.py:2899-2911`

The HEAD walk covers the whole tree, including `tests/`. A later phase that commits a negative
control fixture for this gate, as a `.json` file with `acceptance_state` or a `record_kind`
containing `ACCEPTANCE_RECORD`, will turn the test red. This fails closed, which is correct. But
the failure appears only in this file, and nothing in 32-09 or later plans warns about it.
Consider documenting the rule beside `_CANONICAL_RECORD_REPO_PATH`, or adding an explicit fixture
allowlist that a test pins.

---

_Reviewed: 2026-10-03_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
