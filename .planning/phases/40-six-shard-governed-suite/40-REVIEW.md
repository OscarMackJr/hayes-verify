---
phase: 40-six-shard-governed-suite
reviewed: 2026-10-13T20:34:40Z
depth: standard
scope: plans 40-01 and 40-02 (explicit file list; no git-diff or commit-message fallback used)
reviewed_at_commit: 32f4aa371bf6f9af6382660759ce153668e15694
files_reviewed: 7
files_reviewed_list:
  - scripts/suite_shard_tools.py
  - tests/test_suite_shard_six_tools.py
  - tests/test_suite_shard_signed_list.py
  - tests/test_suite_shard_completeness.py
  - tests/suite_estimates.json
  - tests/suite_shards.json
  - .planning/phases/40-six-shard-governed-suite/40-CHECKPOINT-SHARD-EDITS.md
findings:
  critical: 2
  warning: 12
  info: 8
  total: 22
status: issues_found
---

# Phase 40: Code Review Report (plans 40-01 and 40-02)

**Reviewed:** 2026-10-13T20:34:40Z
**Depth:** standard, with cross-file tracing of the record -> routing -> later-plan gate commands
**Files Reviewed:** 7
**Status:** issues_found

## Summary

Scope was exactly the seven files named in the request. In `scripts/suite_shard_tools.py` only the
twelve names added since `409ceff8a2` were reviewed; in `tests/suite_shards.json` only the three
added `files` rows. Plans 40-01, 40-02 and 40-03 were read for intent; plans 40-04 to 40-08 were
searched only to see how they call the functions under review.

This review states no view on how any of the eleven questions should be answered and rules on
nothing. No answered form of the record was written to disk. No source, test, plan or record was
edited. Every probe ran in memory from a scratch directory outside the repository, with
`./.venv/Scripts/python.exe`.

**What held under probing (so the caller does not re-check it):**

- Baseline: the three new test files read `22 passed in 18.16s` (one process, netblock plugin).
- `render_record()` equals the record on disk byte for byte; `approved_items` of it is the empty set.
- Typed-text round trip: 1500 random typed answers built from 31 hostile lines (four-backtick
  fences, `## D1 -- x`, `**Option selected (verbatim):** "Approve"`, `**Free-text notes
  (verbatim):** 2 lines`, `**Status:** PERFORMED`, NBSP, U+2028, NUL, BOM, empty lines) over
  random blocks: 0 refused, 0 parsed back differently, 0 approved anything, 0 changed after all
  ten other blocks were answered, `unruled_form` equal to the skeleton every time.
- Label refusals: a label of another block, wrong case, trailing space, pre-quoted, `Other`,
  the empty string, `NOT YET RULED` and a label with a trailing LF are all refused; a second
  answer to an answered block is refused, after a label and after typed text.
- M1 to M4 routing, exhaustive: D2 in {unasked, typed, four labels} x G1, G2, G3, GM each in
  {unasked, `Approve`, `Not ruling now`, typed "Approve"} = 1536 records; `approved_items`
  matched the stated rule in all 1536. No approval through a group D2 did not name, none through
  GM unless D2 was `Sixth group`, none from typed text.
- `QUESTIONS_DIGEST` coverage: 510 single-line mutations over the unruled record and a fully
  ruled one (every heading, Covers, Question and option line of every block: a character
  appended, a character dropped, a Cyrillic homoglyph, a trailing space; plus options swapped,
  dropped and added per block): 0 missed by `checkpoint_problems`.
- A truncated record, a duplicated block, reordered blocks and a record with no block all raise
  in `approved_items` and `approved_blocks`. A status line that disagrees with the blocks is
  reported in all four disagreeing combinations tried.
- `union_problems` reports an id in two runs, a missing id, an extra id, ten of the eleven
  failed, a miscounted `passed` figure and a run cut before its final line.
- `lightest_shard` refuses `measured` of `1`, `"true"` and a missing key.

The two Criticals are both in the path from the developer's answer to what later plans may do.
Both were reproduced. Because the record cannot be edited once the ruling is committed, the
findings that touch the record's own pinned text (CR40-01, CR40-02, CR40-14) can only be acted on
before the ruling commit.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR40-01: The comparator does not report a pinned node that is rebound or deleted through a statement that is not a "node"

**Severity:** Critical. **Reproduced.**
**File:** `tests/test_suite_shard_completeness.py:80-95` (`node_table`), `:98-109` (`changed_nodes`), `:128-167` (`completeness_problems`)

**Issue:** `node_table` reads only top-level `def`, `async def`, `class`, `Assign`/`AnnAssign`
with a plain-name target, and imports. Every other top-level statement is skipped: `if`, `try`,
`for`, `with`, `del`, a bare call, `assert`, augmented assignment, attribute and subscript
targets, a starred-only target, a walrus, and the 3.12 `type` alias. So a pre-existing function,
constant or test can be replaced or removed from the module namespace by appending such a
statement, and `changed_nodes` returns `[]`. With any one item of that file approved,
`completeness_problems` then returns `[]`. The same holds for an edit to an existing statement
of those kinds.

The module docstring does say "other top-level statements (a conditional block, an expression)
are not nodes". The record's **Stated limits** paragraph, which is what the developer reads and
which `PREAMBLE_DIGEST` freezes, does not: it names only the comment-only edit and the added
node. The D1 question tells the developer that what B2 catches "is a later edit to a
pre-existing file or node that is not on the list", and the record's D40-07 line says no test is
deleted. The probe below deletes a test and replaces a helper with neither reported. Plan 40-02's
must-have reads "finds ... every changed pre-existing top-level node".

**Probe** (`p2_completeness.py`; `part` and `tool` are the blobs at the opening commit):

```python
probe("B0 control: same redefinition appended at top level, unconditional", PARTITION, part,
      part + "\n\ndef manifest_shape_problems(*args, **kwargs):\n    return []\n", {"E3"})
probe("B1 conditional redefinition appended", PARTITION, part,
      part + "\n\nif True:\n    def manifest_shape_problems(*args, **kwargs):\n        return []\n", {"E3"})
probe("B3 del of an existing test appended", PARTITION, part,
      part + "\n\ndel test_the_manifest_has_the_pinned_shape_and_three_shards\n", {"E1"})
probe("B7 tool: edit inside `if __name__` block, only E7a (added) approved", TOOL, tool,
      tool.replace("    sys.exit(main())", "    sys.exit(0)", 1), {"E7a"})
```

**Observed:**

```text
B0 control ...: changed_nodes=['manifest_shape_problems'] problems=["changed node's item is not approved: tests/test_suite_shard_partition.py::manifest_shape_problems (E2)"]
B1 conditional redefinition appended: changed_nodes=[] problems=[]
B2 try-block redefinition appended: changed_nodes=[] problems=[]
B3 del of an existing test appended: changed_nodes=[] problems=[]
B4 globals() rebinding appended: changed_nodes=[] problems=[]
B5 for-loop deleting every test appended: changed_nodes=[] problems=[]
B7 tool: edit inside `if __name__` block, only E7a (added) approved: changed_nodes=[] problems=[]
B8 tool: conditional redefinition of compare, only E7a approved: changed_nodes=[] problems=[]
C aug-assign / attribute target / subscript target / bare call / top-level assert /
  if TYPE_CHECKING import / try import / conditional def / type alias (3.12) /
  starred-only target / walrus: changed_nodes=[]   (each)
```

Size of the gap at the opening commit: 414 watched `.py` files; 163 of them hold 1145 top-level
statements that are not nodes (`Expr` 568, `If` 281, `For` 136, `With` 63, `Assert` 55, `Raise`
31, `Try` 7, other 4). Of the four `.py` files that carry an item, only
`scripts/suite_shard_tools.py` has one today (the `if __name__` block, line 335 at the opening
commit); the appended-statement route is open in all four once an item on the file is approved.

What was working: decorated functions, `async def`, annotated assignment, a name defined twice
with its first definition changed, a rename and a removal are all reported.

**Fix:** In `node_table`, do not skip. Give every remaining top-level statement a place in the
table, for example one pseudo-node `<other statements>` holding the concatenated `ast.dump` of
every statement that is none of def/class/plain assignment/import, so that adding, removing or
changing any of them names that pseudo-node (which no item names, so it is reported):

```python
        else:
            if not (index == 0 and _is_docstring(node)):
                other.append(ast.dump(node))
    table[OTHER] = "".join(other)
```

`changed_nodes` compares only pre-existing names, so a table key that is always present is
needed for an appended statement to show. Whether the record's Stated limits paragraph should
say more is not for this review to decide; it is noted only that the paragraph is frozen at the
ruling commit.

### CR40-02: A typed D4 answer that `record_answer` refuses leaves D4 reading as never asked, which is the one D4 state that lets the second pass run

**Severity:** Critical. **Reproduced** at the function and gate-expression level; plan 40-07 itself was not executed.
**File:** `tests/test_suite_shard_signed_list.py:1150-1151` (the CR refusal), `:1193-1203` (`decision`, `asked`); intent in `40-03-PLAN.md:67-68` and how-to-verify step 7 (`:235-236`)

**Issue:** For every block but D4, "not asked" is the restrictive state, so leaving a refused
block NOT YET ASKED is safe. D4 is the reverse. The routing table says a typed D4 answer is a
stop ("the one D4 state that withholds the pass, and it is the developer's own act") and an
unasked D4 runs the pass "exactly as for `Every case`". `record_answer` refuses typed text that
holds a CR byte, and step 7 says the orchestrator then "leaves that block NOT YET ASKED". A
developer who typed an instruction under D4 with a CRLF in it (a multi-line paste on Windows)
therefore ends with a record that routes as if nothing had been typed. The record cannot be
edited after the ruling commit, so the state is permanent. The same path is reached by typed
text holding a lone surrogate, which `record_answer` accepts but which cannot be encoded to
UTF-8 for the write.

**Probe** (`p4_extra.py`; the `typed` expression is copied from plan 40-07 line 197):

```python
def plan_40_07_typed(t):
    d4 = c.decision(t, "D4")
    return d4, c.asked(t, "D4"), (c.asked(t, "D4") and d4 is None)

for typed in ("Do not run a second pass. Stop and ask me.",
              "Do not run a second pass.\r\nStop and ask me."):
    try:
        out = c.record_answer(text, "D4", D, typed=typed); state = "stored"
    except ValueError as exc:
        out = text; state = f"REFUSED ({exc})"      # step 7: left NOT YET ASKED
    print(typed, state, plan_40_07_typed(out), c.checkpoint_problems(out))
```

**Observed:**

```text
typed='Do not run a second pass. Stop and ask me.'
   record_answer: stored
   decision=None asked=True typed-stop=True problems=[]
typed='Do not run a second pass.\r\nStop and ask me.'
   record_answer: REFUSED (typed text holding a CR byte cannot be stored)
   decision=None asked=False typed-stop=False problems=[]
```

The second record is sound, D4 reads unasked, and plan 40-07's `go` term `not typed` is true.
The pass would still need a shard at 3600 s or more and M2 approved; those are independent of
what was typed.

**Fix:** The refusal must not be able to end in the permissive state. Options, none of which
this review chooses between: (a) the orchestrator re-asks D4 after telling the developer of the
refusal, and does not make the ruling commit while a typed D4 answer is unrecorded; (b) plan
40-03 step 7 and the routing table state that a refused D4 answer is a stop and how that stop is
carried when the record cannot say so; (c) `record_answer` stores CRLF text in a form that
round-trips, so nothing is refused. (c) changes what "verbatim" means and (b) changes pinned
plan text, so each needs the developer. As written, the code and the plan together fail open.

## Warnings

### CR40-03: `decision` and `asked` read an unsound record; only `approved_items` and `approved_blocks` refuse one

**Severity:** Warning. **Reproduced.**
**File:** `tests/test_suite_shard_signed_list.py:1193-1203`

**Issue:** `approved_blocks` calls `_sound`; `decision` and `asked` do not. D1, D4 and D5 are
routed only through `decision` and `asked`. On a record that `checkpoint_problems` rejects they
still return a label.

```text
A1 problems: ['status NOT PERFORMED differs from the derived PARTLY PERFORMED', 'D1: the ruling fields are half-filled']
A1 decision(D1) half-filled -> 'B2 HEAD-relative'        (asked(D1) -> False)
A2 decision(D4) half-filled -> 'Not single-file'
A3 decision(D5) label not offered -> 'Next lightest, always'
A4 problems: ['the headers, covers, questions and options differ from the pinned digest']
A4 decision(D1) reworded question -> 'B2 HEAD-relative'
G reordered decision(G1) -> None        (approved_items on the same text raises)
```

No later plan is exposed today: the gate commands of 40-04, 40-06, 40-07 and 40-08 each call
`approved_items` or `approved_blocks` in the same expression, which raises first. That is an
accident of ordering, not a property of `decision`. Plan 40-04 Task 3's prose says only "Read
D1's recorded selection with `decision`". With `_sound` disabled, 8 of the 9 tests still pass;
one assertion (`an unsound record was read`) covers `approved_items` and none covers `decision`.

**Fix:** Call `_sound(text)` at the top of `decision` and `asked`, and add a planted case to
`test_routing_approves_only_what_was_ruled` asserting both raise on `broken`.

### CR40-04: `gate_plan_problems` returns `[]` for a gate plan that has lost its human task or gained `autonomous: true`

**Severity:** Warning. **Reproduced** for the function; the effect on the GSD workflow's own parser is **NOT REPRODUCED** (not run).
**File:** `tests/test_suite_shard_signed_list.py:1244-1263`, test at `:1672-1687`

**Issue:** T-40-19 names `test_the_gate_plan_is_not_autonomous_and_blocks_on_a_human` as the
check that "fails if this file stops carrying `autonomous: false` or its blocking human task".
The function checks that one frontmatter line equals `autonomous: false` and that one line
matches the task tag. It does not check that the key is single, that the tag is live, or that
the task has a body.

```text
H real []
H duplicate key autonomous: true after false -> []
H duplicate key autonomous: true before false -> []
H human task wrapped in an HTML comment -> []
H human task inside a code fence -> []
H human task emptied of its body -> []
H tag reads type=auto first, human-verify second -> []
H human task body replaced by an auto-approve action -> []
H trailing space on the tag -> ['0 blocking human-verify tasks, expected exactly 1']
```

The test plants three defects (`autonomous: true` by replacement, type `auto`, gate removed);
none of the seven above.

**Fix:** Count frontmatter lines that start with `autonomous:` and require exactly one, equal to
`autonomous: false`. Refuse a task tag with a repeated attribute name. Require the checkpoint
tag to be outside any `<!-- -->` and any fenced block, and require its `<how-to-verify>` and
`<resume-signal>` children to be non-empty. Pin the task's text by digest if its wording is
meant to be load-bearing.

### CR40-05: A new file under a watched directory is never touched, and `tests/conftest.py` does not exist at the opening commit

**Severity:** Warning. **Reproduced.**
**File:** `tests/test_suite_shard_completeness.py:49-60` (`touched_paths`)

**Issue:** By its docstring, a path new in `after` is not touched. There is no `conftest.py`
anywhere in the opening tree and no `tests/__init__.py`. A new `tests/conftest.py` can skip,
deselect, monkeypatch or re-parametrize every pinned test without any pre-existing path
changing.

```text
E1 new tests/conftest.py: []
E1 conftest.py exists at opening: [] tests/__init__.py: False
E2 new tests/sitecustomize.py, tests/pytest.ini: []
E5 root files watched? pyproject/pytest.ini/conftest at opening: ['pyproject.toml']
```

`pyproject.toml` (pytest configuration) is outside the three watched prefixes by D40-06 itself;
that is the decision's boundary and is recorded here only as a fact.

**Fix:** Report a new path whose name pytest loads implicitly (`conftest.py`, `__init__.py`,
`pytest.ini`, `sitecustomize.py`) under a watched prefix as its own message, or state the limit
where the developer reads the limits.

### CR40-06: `manifest_change` classifies a removed, moved, duplicated or nulled row as `rows`, which item M4 alone signs; and Python equality hides some edits entirely

**Severity:** Warning. **Reproduced.**
**File:** `tests/test_suite_shard_completeness.py:112-121`; asserted as intended at `:406`, `:413`

**Issue:** M4's Change sentence is "one row per new Phase 40 test file". `rows` is returned
whenever everything but the `files` lists is equal, so it also covers the opposite of an
addition. And `old == new` on parsed JSON treats `true` and `1`, and `1985` and `1985.0`, as
equal, so those edits are `none` and need no approval at all.

```text
F row removed: kind=rows problems(only M4 approved)=[]
F every row of shard-1 removed: kind=rows problems(only M4 approved)=[]
F all rows moved to shard-3: kind=rows problems(only M4 approved)=[]
F row duplicated: kind=rows problems(only M4 approved)=[]
F row duplicated across shards: kind=rows problems(only M4 approved)=[]
F files key dropped: kind=rows problems(only M4 approved)=[]
F files set to null: kind=rows problems(only M4 approved)=[]
F measured true -> 1: kind=none problems(nothing approved)=[]
F collected int -> float: kind=none problems(nothing approved)=[]
F manifest_version 1 -> true: kind=none problems(nothing approved)=[]
```

Today `approved_items` approves M1 to M4 together or not at all, so the `rows`/`content` line
decides nothing in practice; it would under any registry that signs M4 alone (the B3 shape).
Changed `collected`, `seconds`, `measured: false` and reordered shards are all `content`.

**Fix:** Return `rows` only when, per shard, the new `files` list is a list of strings, is a
superset of the old one, and no path appears twice across shards; otherwise `content`. Compare
with a type-strict equality (for example on `json.dumps(..., sort_keys=True)` of both).

### CR40-07: `completeness_problems` reports nothing for a manifest kind it does not know

**Severity:** Warning. **Reproduced.**
**File:** `tests/test_suite_shard_completeness.py:143-147`

**Issue:** Two `if` tests name `rows` and `content`; any other value falls through as if it
were `none`.

```text
F unknown manifest_kind 'contents' with nothing approved: []
F unknown manifest_kind 'Rows' with nothing approved: []
F unknown manifest_kind None with nothing approved: []
F unknown manifest_kind 'row' with nothing approved: []
```

`tree_facts` returns one of the three words, so this needs a mistyped caller; plan 40-04 and
40-08 will write such callers.

**Fix:** `if manifest_kind not in ("none", "rows", "content"): raise ValueError(...)`. Also
report when the manifest is in `touched` and the kind is `none`, since its bytes changed.

### CR40-08: No test calls `tree_facts`; a stub that sees nothing passes all four tests

**Severity:** Warning. **Reproduced.**
**File:** `tests/test_suite_shard_completeness.py:174-195`

**Issue:** `tree_facts` is the only function that reads the two trees, and the real D40-06
assertion of plans 40-04 and 40-08 is `completeness_problems(*tree_facts(...))`. Its one
occurrence in the three test files is its own `def`. It is run once by plan 40-03 Task 1's
command, which is not a test.

```text
== B: mutation - tree_facts replaced by a stub that sees nothing ==
tests of the completeness file that still pass: 4 [all four]
```

The real function does return the expected value today:
`(['scripts/suite_shard_tools.py', 'tests/suite_shards.json'], {... : [], ... : []}, 'rows')`.

**Fix:** Add a test that calls `tree_facts(OPENING_COMMIT, OPENING_COMMIT)` and expects
`([], {}, "none")`, and one over a fixed later commit (for example `32f4aa371b`) expecting the
two touched paths and `rows`.

### CR40-09: `union_problems` constrains only the failed set and error ids; any other outcome, and any number of runs, passes

**Severity:** Warning. **Reproduced.** The function matches plan 40-01's stated rule; the gap is in the rule.
**File:** `scripts/suite_shard_tools.py:345-369`

**Issue:** Phase 40 has no unsharded baseline (RS3), so nothing fixes which ids pass. A run in
which every test outside the eleven is skipped, xfailed or xpassed returns `[]`. The runs use
`--no-fold-skipped`, so such lines do parse. Nothing checks that there are six runs.

```text
C0 clean: []
C1 every non-failed id SKIPPED instead of passed: []
C2 every non-failed id XFAIL: []
C3 every non-failed id XPASS: []
C4 one single unsharded run: []
C5 forty runs: 0        (problems; 39 of the runs were empty)
C14 xfailed count 5 but zero XFAIL lines: []
```

19 test files use `skip` or `xfail` markers or calls. The shipped test plants no skipped, xfail
or xpass id, so dropping `xfail` and `xpass` from `kinds` would not fail it (by inspection).

**Fix:** Take the expected skipped set and the expected run count as arguments and report a
difference, or report every id whose outcome is not `passed` and not in `expected_failed`.

### CR40-10: `load_estimates` accepts an infinite figure, and a summary line from a failing, erroring or empty run; some malformed entries raise outside `EstimateError`

**Severity:** Warning. **Reproduced.**
**File:** `scripts/suite_shard_tools.py:314-324`

**Issue:** `figure <= 0` is false for NaN and infinity. NaN is caught only because `nan != x`
in the next comparison. Infinity is accepted when the summary figure overflows to `inf`.
`_FINAL_RE` accepts any `<n> <word>` list, so the line need not show a pass. `float()` of
`1.2.3` and an unhashable `path` raise `ValueError` and `TypeError`, which a caller catching
`EstimateError` to print `REFUSED` will not see as one (E6 says the command "prints `REFUSED`
and exits 1").

```text
B Infinity seconds, overflowing line -> {'tests/test_a.py': inf}
B 1e999 seconds, overflowing line -> {'tests/test_a.py': inf}
B line of a failing run -> {'tests/test_a.py': 5.0}          ("3 failed, 1 passed in 5.00s")
B line of a collection error -> {'tests/test_a.py': 0.31}    ("1 error in 0.31s")
B line '0 passed' -> {'tests/test_a.py': 0.01}
B line 'deselected only' -> {'tests/test_a.py': 0.01}
B line with unknown word -> {'tests/test_a.py': 0.01}        ("42 bananas in 0.01s")
B version 1.0 -> {'tests/test_a.py': 1.0}
B duplicate JSON key in entry -> {'tests/test_a.py': 1.0}
B line '1.2.3' -> RAISED ValueError could not convert string to float: '1.2.3'
B path a list -> RAISED TypeError unhashable type: 'list'
B huge int seconds -> RAISED OverflowError int too large to convert to float
```

Refused as intended: NaN, a negative or string figure, `43.2600001` against `43.26s`, a line
with two figures, two lines, a boolean version.

**Fix:** Require `math.isfinite(figure)`; require `type(path) is str` and
`type(estimates_version) is int`; wrap the `float()` of the summary figure in a `try` that
raises `EstimateError`; require the line's words to be known and to hold at least one `passed`
and no `failed` or `error`.

### CR40-11: `weigh` validates no figure on either side

**Severity:** Warning. **Reproduced.**
**File:** `scripts/suite_shard_tools.py:330-342`

**Issue:** Called with estimates that did not come through `load_estimates`, or with junit
times that are not sane, it returns the value.

```text
A untimed file, estimate 0 -> {'tests/a.py': 0}
A untimed file, estimate -5 -> {'tests/a.py': -5}
A untimed file, estimate nan -> {'tests/a.py': nan}
A untimed file, estimate inf -> {'tests/a.py': inf}
A untimed file, estimate True -> {'tests/a.py': 1}
A untimed file, estimate 0.0004 -> {'tests/a.py': 0.0}       (rounds to a zero weight)
A untimed file, estimate None -> RAISED TypeError            (not EstimateError)
A junit time nan/-7/inf through merged_junit+weigh -> {'tests/test_a.py': nan, 'tests/test_b.py': -7.0, 'tests/test_c.py': inf}
```

A missing estimate, a missing `cases` key and `cases` of `0.5` are refused as intended. A NaN
weight makes `assign`'s sort key unordered, so the assignment stops being deterministic.

**Fix:** In `weigh`, refuse any weight that is not a finite `int` or `float` (not `bool`) and,
for an estimate, not greater than zero after rounding.

### CR40-12: `lightest_shard` does not check `seconds`

**Severity:** Warning. **Reproduced.**
**File:** `scripts/suite_shard_tools.py:372-378`

**Issue:** Plan 40-08 places late test files with this function.

```text
D all None seconds -> 'shard-1'
D strings -> 'shard-2'          (["9.0", "10.0", "88.0"]: lexicographic, so "10.0" wins)
D nan first -> 'shard-1'        ([nan, 5.0, 1.0]: the 1.0 shard is not chosen)
D negative -> 'shard-2'
D bool -> 'shard-2'
D one None -> RAISED TypeError
D empty shards -> RAISED ValueError min() iterable argument is empty
D missing seconds key -> RAISED KeyError 'seconds'
```

Ties resolve to the lowest index, including an `int`/`float` tie.

**Fix:** Before `min`, require a non-empty list and, for every shard, a finite non-negative
`int` or `float` that is not a `bool`; raise `EstimateError` otherwise.

### CR40-13: Two assertions in the new tools test are pinned to state that this phase's own later plans change

**Severity:** Warning. **Reproduced** in memory.
**File:** `tests/test_suite_shard_six_tools.py:161` and `:219-223`

**Issue:** Line 161 asserts the real estimates file loads to exactly one entry. Plan 40-04
Task 3 adds three entries, then runs this file and requires 0 failed. Lines 219-223 call
`lightest_shard` on the real manifest and require `shard-1` to `shard-3`. Plan 40-05 commits the
manifest with `measured: false`, on which the call raises; after M3 the answer can be `shard-4`
to `shard-6`. Neither plan names an edit to these two assertions.

```text
E lightest on the real manifest -> 'shard-2'
E lightest on the real manifest with measured false (the M1 state) -> RAISED EstimateError the manifest is not measured
E lightest on a measured six-shard manifest -> ('shard-5', False)
E four-entry estimates load: 4 entries; equals the pinned one-entry dict: False
```

The file is new since the opening commit, so the comparator does not treat an edit to it as a
pinned edit, but an executor will meet a red test with no instruction covering it.

**Fix:** Assert properties that survive the planned changes: that `MEASURE_FILE` is a key with
`43.26`, and that `lightest_shard` returns one of the manifest's own shard names when
`measured` is true and raises `EstimateError` when it is not.

### CR40-14: `record_answer` enforces no ask order, GM can be answered when the plan says it is not asked, and the plan's own typed-D2 flow can never read PERFORMED

**Severity:** Warning. **Reproduced.**
**File:** `tests/test_suite_shard_signed_list.py:1129-1178` (`record_answer`), `:885-901` (`derived_status`), `:1540`, `:1555` (rehearsal `d2_typed`)

**Issue:** Three linked points.
(a) A group can be answered before D2. The record carries dates only, so it cannot show that D2
was answered first, which is what the final clause of G1 to G3 ("Only if your answer to D2
was") presumes.
(b) GM is accepted while D2 is `With G<n>`, typed or unasked; `checkpoint_problems` is `[]`.
(c) Plan 40-03 step 5 says that under a typed D2, GM "is not asked and stays NOT YET ASKED".
`derived_status` gives PERFORMED only if GM is asked or D2 is `With G<n>`, so that flow ends at
PARTLY PERFORMED with every question the plan allows already asked. The rehearsal `d2_typed`
answers GM `Approve`, the state step 5 forbids, and expects PERFORMED; the state step 5
prescribes is not rehearsed.

```text
E1 GM answered first, D2 unasked: problems [] items []
E1 then D2 Sixth group: items ['M1', 'M2', 'M3', 'M4'] problems []
E2 G1 Approve recorded BEFORE D2 With G1: items ['E1', 'E2', 'E3', 'M1', 'M2', 'M3', 'M4'] problems []
E3 D2 With G1 and GM answered: problems [] status PARTLY PERFORMED
E4 D2 Other and GM answered: problems []
E5 plan-prescribed D2-typed flow (GM not asked): status PARTLY PERFORMED
```

No approval is wrong in any of these; (c) errs toward "not performed". No later plan was found
to gate on the status word.

**Fix:** In `record_answer`, refuse G1, G2, G3 and GM while D2 is unruled, and refuse GM unless
D2 is `"Sixth group"`. Decide what status a typed D2 with every other block asked should derive,
and rehearse that state instead of the forbidden one. Any change to `derived_status` changes
what the committed record must say, so it belongs before the ruling.

## Info

### CR40-15: The status line's position is not pinned, and whitespace-only lines pass `checkpoint_problems`

**File:** `tests/test_suite_shard_signed_list.py:976-984`, `:826-827`
**Issue:** `preamble_digest` drops any line starting `**Status:**`, so the line can move
anywhere above the first block (`G status line moved to just above D1: problems []`). Lines of
NBSP or U+3000 inside a block, a trailing space on `### Developer Ruling`, and blank lines after
GM also give `[]`; only the skeleton test sees them (`unruled_form==skeleton False`). No text
can be added this way.
**Fix:** Hash the preamble with the status line replaced by a fixed placeholder, in place.

### CR40-16: `asked_on` accepts any calendar date

**File:** `tests/test_suite_shard_signed_list.py:909-916`
**Issue:** `0001-01-01`, `1999-01-01`, `2027-01-01` and `9999-12-31` are stored, and the fixed
provenance sentence then asserts that date. Full-width and Arabic-Indic digits, a trailing LF
and `2026-02-29` are refused.
**Fix:** Refuse a date earlier than the record's own commit date; consider `[0-9]` over `\d`.

### CR40-17: An empty or whitespace-only typed answer is stored and counts as asked

**File:** `tests/test_suite_shard_signed_list.py:1160-1162`; `TYPED_FORMS` at `:1457` pins `""` as valid
**Issue:** `''`, `' '`, `'\n'` and NBSP are each stored (`1 lines` / `2 lines`), make `asked`
true and count toward PERFORMED. Nothing is approved. For D4 an empty typed answer is a stop.
**Fix:** None needed if intended; say so in `record_answer`'s docstring.

### CR40-18: Typed text holding a lone surrogate passes `record_answer` but cannot be written

**File:** `tests/test_suite_shard_signed_list.py:1150`
**Issue:** `record_answer(..., typed="\ud800")` returns a record; `.encode("utf-8")` on it
raises `UnicodeEncodeError`. Fails closed at the write, after the function has said yes. For D4
this joins CR40-02.
**Fix:** Refuse text that does not encode to UTF-8, beside the CR check.

### CR40-19: The "eleven ids" test reads nine of them from the tool on both sides

**File:** `tests/test_suite_shard_six_tools.py:250-257`
**Issue:** The name says the eleven equal the measurement test's known ids. Only the two S13 ids
are compared with another module; the nine are checked by count. The measurement test builds
its own set from `TOOLS["KNOWN_FAILED_IDS"]` (`tests/test_demo3_debt_suite_measurement.py:305`),
so a changed id among the nine would agree with itself.
**Fix:** Pin the nine as literals in the test, or rename the test to what it checks.

### CR40-20: Duplication and small gaps in the junit helpers

**File:** `scripts/suite_shard_tools.py:258-284`; `tests/test_suite_shard_six_tools.py:126-133`
**Issue:** `file_case_counts_from_xml` repeats `file_seconds_from_xml` but for one line; both
key on the file stem, so two known files with one stem collide silently
(`{'tests/test_a.py': 0, 'tests/sub/test_a.py': 1}`). `merged_junit` sums a junit text passed
twice (`4.0` seconds, `2` cases) and accepts zero texts. In the test, the `stray` case raises in
the pre-existing function first, so the new function's "maps to no known file" branch is never
reached, and `for function in (TOOLS["merged_junit"],)` loops over one element.
**Fix:** One pass returning both seconds and counts; refuse a repeated stem; call
`file_case_counts_from_xml` directly on the stray text.

### CR40-21: Stated-by-design limits of the comparator, recorded for completeness

**File:** `tests/test_suite_shard_completeness.py:98-109`, `:174-195`
**Issue:** It reads committed trees only, so an uncommitted edit to a pinned test is not seen
while the test run executes the working tree. Two nodes swapped in order give `[]`. A source
with a BOM raises `SyntaxError`; `X.PY` and `.pyi` are not parsed. A mode-only change and a
rename are both reported as touched. All 414 watched `.py` blobs at the opening commit parse.
**Fix:** None required; add the working-tree limit to the module docstring.

### CR40-22: The manifest still says `measured: true` with shard-1 `collected: 1985` after three files holding 22 tests were added to shard-1

**File:** `tests/suite_shards.json:77-79`, `:82`
**Issue:** The three rows are in sorted position and are what the record discloses as M4. The
recorded `collected` and `unsharded_collected` (4995) were measured without them, so the
manifest's figures no longer describe its own file lists. The record's Stated limits say no test
ties those figures to a measurement. `tests/suite_estimates.json` is well formed, LF-only and
loads to its one entry.
**Fix:** None here; the figures are replaced by item M3 if it is approved.

## Not checked

- Whether `AskUserQuestion` accepts the 2423-character G3 question, and what it returns for
  multi-line typed text (whether a CR can occur in practice). Neither can be run by a reviewer.
- How the GSD workflow parses a duplicated `autonomous:` key or a commented-out task (CR40-04).
- Plan 40-07's second pass, any shard run, and any real junit or run-output file.
- The factual figures inside the record's questions (for example `2862.69 s`, the blob ids in
  E4 and E5) and the plan-text comparison command of plan 40-02 Task 1.
- Plans 40-04 to 40-08 beyond a search for how they call `decision`, `asked`,
  `approved_items`, `lightest_shard` and the estimates file.
- Lint: no ruff command was run.

---

_Reviewed: 2026-10-13T20:34:40Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
