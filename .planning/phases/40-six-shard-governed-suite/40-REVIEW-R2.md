---
phase: 40-six-shard-governed-suite
reviewed: 2026-10-14T12:28:22Z
depth: standard
round: 2
scope: fix delta of round 1, git diff 32f4aa371b 512edf9fbe (commits 6860c72653, da19191300, 512edf9fbe)
reviewed_at_commit: 83e678efa1
files_reviewed: 4
files_reviewed_list:
  - scripts/suite_shard_tools.py
  - tests/test_suite_shard_completeness.py
  - tests/test_suite_shard_signed_list.py
  - tests/test_suite_shard_six_tools.py
findings:
  critical: 1
  warning: 1
  info: 6
  total: 8
status: issues_found
---

# Phase 40: Code Review Report, round 2 (fix delta of round 1)

**Reviewed:** 2026-10-14T12:28:22Z
**Depth:** standard, with cross-file tracing of the fixed functions into plans 40-04 to 40-08
**Files Reviewed:** 4
**Status:** issues_found

## Summary

Scope was the diff `32f4aa371b..512edf9fbe` in four files, read against the round-1 findings in
`40-REVIEW.md` (not edited) and against the action and verify text of plans 40-04 to 40-08. This
review rules on nothing and states no view on how any checkpoint question should be answered. No
answered form of the record was written. Every probe ran from the scratch directory with
`./.venv/Scripts/python.exe` and `PYTHONDONTWRITEBYTECODE=1`; mutants were source text exec'd
into a dict, and no file under the repository was written (porcelain 266 before and after the
probes).

**What held under probing (so the caller does not re-check it):**

- Baseline: the three test files read `22 passed in 95.24s (0:01:35)` (one process, netblock
  plugin, `-p no:cacheprovider`). Test-function counts are 9 / 9 / 4 (six-tools / signed-list /
  completeness), unchanged.
- The tool's top-level names are the same twelve at `32f4aa371b` and `512edf9fbe` (the three
  `import math` lines are function-local; `<imports>` is unchanged). Against the opening commit
  the tool still has 12 added names and no changed pre-existing node. In the signed-list file only
  `decision`, `asked` and `test_routing_approves_only_what_was_ruled` changed: `ITEMS`, `BLOCKS`,
  `render_record` and the digests are untouched.
- **CR40-01, statement kinds.** Appended to the partition file with E3 approved, each of `if`,
  `try`, `for`, `while`, `with`, `del`, `assert`, `raise`, a bare call, `+=`, an attribute target,
  a subscript target, a starred-only target, a bare walrus, `match`, `type` alias, `global` and
  `pass` gives `changed=['<other statements>']` and the problem `changed node is named by no item:
  ...::<other statements>`. Editing and removing the tool's `if __name__` block are reported.
  Reordering two `if` blocks is reported. A comment-only edit gives `[]` (the stated limit).
  Top-level `async for` / `async with` are syntax errors and do not arise; an appended `async def`
  or decorated class is a new node and is not reported (stated limit).
- **Docstring position.** No docstring then a string added first: `<module docstring>`. A string
  as second statement edited: `<other statements>`. Docstring changed or removed:
  `<module docstring>`. Docstring moved below an import: both pseudo-nodes. A bytes literal first:
  `<other statements>`.
- No `ITEMS` entry names `<other statements>`; the only `whole-file` items are the two `.md`
  files, so the pseudo-node is always reported on a `.py` file.
- `changed_nodes(OLD_SOURCE, "") == sorted(set(node_table(OLD_SOURCE)) - {OTHER})` does not
  weaken the old assertion: `OLD_SOURCE` has no other statement, so the pseudo-node is `""` on
  both sides; removal of a non-empty one is separately asserted (`changed_nodes(statement, "")`).
- **Later plans, false stops.** None found.
  - Plan 40-04 Task 1 edits `main`, `_cmd_assign`, `<imports>` and adds five defs; none touches a
    non-node statement, so its B2 plant (exactly the two E7 messages) is unaffected. Its third
    verify part takes `set(node_table(new)) - set(node_table(old))`; `<other statements>` is a key
    on both sides, so it never appears as an added name.
  - Plan 40-05 Task 2 (E1 to E5a) edits an assignment and four defs and adds one def; its
    `changed_nodes` literal comparison is unaffected.
  - Plan 40-04 Task 3 times the six-tools, signed-list and completeness files alone; none uses
    `skip` or `xfail`, and their lines have the shape `N passed in S.SSs` or
    `N passed in S.SSs (0:01:35)`, which `_FINAL_RE` and the new passing-run rule accept;
    `warning(s)` is allowed.
  - `weigh` accepts a junit figure of `0.0` (only estimates must round above zero), so the two
    D40-11 files timed at 0.0 s (40-05 acceptance) still weigh 0.0; the test
    `test_a_file_with_cases_at_zero_seconds_is_timed` still passes.
  - `lightest_shard` on the real (measured) manifest returns a shard name; plan 40-08 reads it
    from the committed manifest after M3, where every shard has a float `seconds`.
  - `decision` / `asked` raising: every call in plans 40-04, 40-06, 40-07 and 40-08 is on the
    committed record, and each of those commands also calls `approved_items` or
    `approved_blocks`, which already raised on an unsound record; the exit status on an unsound
    record is the same as before (a traceback, exit 1). Plan 40-03 calls neither. No call in the
    signed-list module is reachable from `checkpoint_problems`, so `_sound` cannot recurse.
- **Mutation, in memory** (exception classes of the test module injected into each mutant so a
  refusal is caught as the test expects; identity control survives): killed - passing-run rule
  off, `passed < 1` off, unknown-word check off, `isfinite(shown)` off, the `float()` guard off,
  the `type(version) is int` check off, `weigh` junit check off, `weigh` negative allowed, `weigh`
  estimate check off, estimate rounding floor off, `lightest_shard` seconds loop off, name check
  off, empty-shards check off, `<other statements>` never filled, unknown manifest kind off,
  `_sound` removed from `decision`, `_sound` removed from `asked`. Survived: see CR40R2-02 and
  CR40R2-04.

Round-1 findings in this delta: CR40-03, CR40-08, CR40-10, CR40-11, CR40-12, CR40-13 are closed
as far as probed. CR40-07 is closed for an unknown kind; its second suggested half was not taken
(CR40R2-05). CR40-01 is closed for the statement kinds it listed, but not for the effect it
described (CR40R2-01).

## Narrative Findings (AI reviewer)

## Critical Issues

### CR40R2-01: A pre-existing test or helper can still be deleted or rebound with `completeness_problems` returning `[]`; the fix closed the statement kinds, not the effect

**Severity:** Critical. **Reproduced.**
**File:** `tests/test_suite_shard_completeness.py:66-80` (`_target_names`), `:83-109`
(`node_table`), `:112-123` (`changed_nodes`)

**Issue:** CR40-01 was "a pinned node is rebound or deleted through a statement that is not a
node", with the probe deleting a test and replacing a helper. The fix sends every statement that
is not a def, class, plain-name assignment or import to `<other statements>`. But the same
rebinding or deletion still passes whenever the statement carrying it is classified as a node:

1. **A new plain-name node with a side effect.** `_ = globals().pop("test_...")`, an annotated
   form of it, a new class whose body pops, a new def whose default argument or decorator pops.
   A new name is never compared, and `tests/test_suite_shard_partition.py` has no `added` item, so
   the file-level check is satisfied by any one of E1, E2, E3 (all ruled by G1).
2. **Binding forms that `_target_names` drops while the statement still has one plain-name
   target.** A starred element (`_a, *test_x = [0]`: `_target_names` returns `["_a"]` and skips
   `Starred`), a walrus in the value (`_y = (test_x := None)`), and a subscript co-target
   (`_q = globals()["test_x"] = None`). Each rebinds a pre-existing name whose own table entry is
   unchanged.
3. **An import alias under an approved `<imports>`.** In the tool, E7 approves `<imports>`.
   `from os.path import join as assign` appended after the `def assign` rebinds a pre-existing tool
   node; `changed_nodes` reports only `<imports>`, matched by E7. The plan 40-04 E7a name command
   does not see it either, because an alias is not a `node_table` key.

The module docstring now claims every other top-level statement is reported. The record's Stated
limits (line 15 of `40-CHECKPOINT-SHARD-EDITS.md`) disclose that an added node "is not compared
node by node"; they do not say that an added node, an assignment co-target or an import can
delete or replace a pre-existing one, and D40-07 says no test is deleted. Form 3 and the form-2
cases are not covered by the disclosed limit at all. Form 1 in the tool file is caught only by
plan 40-04's E7a name command, which is not a test and runs only during plan 40-04.

**Probe** (`p1_other.py`, `p6_rider.py`; `part`, `tool` are the blobs at the opening commit; E3
approved for the partition file, E6+E7+E7a for the tool):

```python
gone = "test_the_manifest_has_the_pinned_shape_and_three_shards"
byp = {
    "B1 assign pop": f"_ = globals().pop({gone!r})",
    "B2 assign rebind via mixed target": f"_q = globals()[{gone!r}] = None",
    "B3 starred with a name": f"_a, *{gone} = [0]",
    "B4 walrus inside new assign": f"_y = ({gone} := None)",
    "B6 new class body": f"class _K:\n    globals().pop({gone!r})",
    "B9 redefine helper via starred": "_b, *manifest_shape_problems = [0]",
}
for name, s in byp.items():
    show(name, k.PARTITION, part, part + "\n\n" + s + "\n", {"E3"})
imp = tool + "\nfrom os.path import join as assign\n"
```

**Observed:**

```text
B1 assign pop: changed=[] problems=[]
B2 assign rebind via mixed target: changed=[] problems=[]
B3 starred with a name: changed=[] problems=[]
B4 walrus inside new assign: changed=[] problems=[]
B5 annassign pop: changed=[] problems=[]
B6 new class body: changed=[] problems=[]
B7 new def default arg: changed=[] problems=[]
B8 new def decorator: changed=[] problems=[]
B9 redefine helper via starred: changed=[] problems=[]
B10 rebind helper via walrus: changed=[] problems=[]
T1 tool assign rebind compare: changed=[] problems=[]
R2 tool import alias rebinding `assign` under E7: changed=['<imports>'] problems=[]
R2 new top-level names seen by the plan 40-04 E7a command: []
```

Runtime effect confirmed on a toy module (`p2_runtime.py`, `p7_r2runtime.py`): after the pop the
test is absent from the namespace, after the starred form it is `[]`, after the walrus it is
`None` (pytest collects none of these), the walrus-rebound helper returns `[]` where it returned
`['problem']`, and the tool's `assign` becomes `os.path.join`.

**Fix** (options, none chosen here):
- In `_target_names`, unwrap `ast.Starred`. Send an `Assign`/`AnnAssign` to `<other statements>`
  as well as to its names when any target is not a `Name`/`Tuple`/`List`/`Starred` of those, or
  when its value contains an `ast.NamedExpr`.
- For imports, report a pre-existing node name that any import statement in the new source binds
  (`alias.asname or alias.name`) as a change of that node.
- For form 1, report a new top-level name unless an approved `added` item on that file names it.
  This changes what D40-06 checks and contradicts the record's frozen Stated limits sentence, so
  it needs the developer before the ruling commit.

## Warnings

### CR40R2-02: Reordering `<other statements>` is reported, but no planted control pins it

**Severity:** Warning. **Reproduced** (mutant survives).
**File:** `tests/test_suite_shard_completeness.py:108`; controls at `:307-339`

**Issue:** Order matters for module-level statements (a `del` before or after a redefinition, two
`if` blocks that bind the same name). Today `"".join(other)` keeps order, so a reorder is reported
(`C3 reorder: ['<other statements>']`). The mutant `table[OTHER] = "".join(sorted(other))` hides
every reorder and passes `test_the_comparator_finds_touched_paths_and_changed_nodes`:

```text
C4 OTHER order-insensitive / test_the_comparator_finds_touched_paths_and_changed_nodes: SURVIVED
```

**Fix:** Add a plant with two other statements swapped, for example
`changed_nodes("if A:\n    pass\nif B:\n    pass\n", "if B:\n    pass\nif A:\n    pass\n") == [OTHER]`.

## Info

### CR40R2-03: Three phase-40 test files went from 18 s to about 91 s; 62 s is the new `tree_facts` assertion

**File:** `tests/test_suite_shard_completeness.py:513-520`
**Issue:** `--durations` shows `62.27s` for
`test_the_opening_commit_is_in_history_and_holds_the_watched_trees` and `13.44s` for the comparator
test (one more `walk_blobs` of the opening tree). Round 1 measured the three files at
`22 passed in 18.16s`. Not a correctness defect. Plan 40-04 Task 3 adds another full
`tree_facts(OPENING_COMMIT, HEAD)` and records this file's single-file time as its estimate; per
the repository's own notes, a foreground run near 600 s is killed by the executor watchdog.
**Fix:** None required; keep these runs in the background, as the plans already say.

### CR40R2-04: The index-0 condition of the docstring skip is not pinned

**File:** `tests/test_suite_shard_completeness.py:97-103`
**Issue:** The mutant that skips a string expression at any index (not only index 0) survives
the comparator test (`C2 ... SURVIVED`). A bare string has no runtime effect, so nothing fails
open today, but the documented "every other statement" property is not under a control.
**Fix:** Assert `changed_nodes('import os\n"a"\n', 'import os\n"b"\n') == [OTHER]`.

### CR40R2-05: CR40-07's second suggested half was not taken; a touched manifest of kind `none` still needs nothing

**File:** `tests/test_suite_shard_completeness.py:157-163`; pinned at `:438`
**Issue:** Round 1 suggested also reporting the manifest when it is in `touched` and the kind is
`none` (its bytes changed). The fix did only the unknown-kind half, and the test still asserts
`_problems([MANIFEST], {MANIFEST: []}, "none", _approved()) == []`. Together with CR40-06 (still
open, outside this delta: `true` to `1` parses equal) a manifest byte change can need no
approval. Recorded so the disposition table can say whether this was intended.
**Fix:** As round 1 suggested, or state it in the module docstring's limits.

### CR40R2-06: The passing-run rule accepts a run that mostly did not run the file

**File:** `scripts/suite_shard_tools.py:327-331`
**Issue:** `1 passed, 41 deselected in 0.50s` and `1 passed, 400 skipped in 0.50s` both load,
so an estimate can come from a run that is not the file's whole single-file run (the stated rule).
The mutant that drops `skipped` from `allowed` survives (only `5 skipped`, with no pass, is
planted). No planned run in 40-04 Task 3 or 40-08 deselects anything; the shard measurement
replaces estimates afterwards.
**Fix:** Refuse `deselected`; plant `1 passed, 2 skipped` as accepted so the allowed set is pinned.

### CR40R2-07: In plan 40-07's route command a traceback and "over the ceiling, no second pass" both exit 1

**File:** `tests/test_suite_shard_signed_list.py:1193-1209`; command at `40-07-PLAN.md:197`
**Issue:** `decision` now raises first on an unsound record. The command's own codes are 0 (go),
1 (a shard is over, no second pass) and 3 (none over). A traceback also exits 1. This is not new
(before the fix `approved_items` raised in the same expression), and both are stops, but the
exit code alone does not tell them apart.
**Fix:** None in this delta; the SUMMARY of 40-07 should quote the printed line, not only the exit
code.

### CR40R2-08: `import math` repeated inside three functions

**File:** `scripts/suite_shard_tools.py:289`, `:349`, `:406`
**Issue:** Placed in function bodies, presumably so `<imports>` (item E7, not yet approved) is
not changed before the ruling. That is a sound reason, but it is not stated, and plan 40-04
Task 1 adds `hashlib` to `<imports>` without saying whether `math` should move there.
**Fix:** A one-line comment, or move it with E7's `hashlib` edit if the item's Change sentence
allows it.

## Not checked

- The record's own wording beyond the Stated limits line, and whether the developer will read
  CR40R2-01's forms as inside the disclosed limit; that is not for this review to decide.
- Plan 40-04's B2 test and the 40-08 bound test are not written yet; they were judged from plan
  text only. `tree_facts(..., "HEAD")` refuses a symbolic name (the reader requires 40-hex), as
  the plans already resolve the hash.
- Real summary lines of plan 40-04 Task 3's runs (not yet made); judged from the files' contents
  (no skip or xfail) and the line shapes pytest prints.
- Lint: no ruff command was run.

---

_Reviewed: 2026-10-14T12:28:22Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
