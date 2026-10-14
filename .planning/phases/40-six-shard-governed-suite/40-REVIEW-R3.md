---
phase: 40-six-shard-governed-suite
reviewed: 2026-10-14T12:53:37Z
depth: standard
round: 3
scope: fix delta of round 2, git diff 085353ab56 19e97ff10a -- tests/test_suite_shard_completeness.py (commit 19e97ff10a)
reviewed_at_commit: 19e97ff10a
files_reviewed: 1
files_reviewed_list:
  - tests/test_suite_shard_completeness.py
findings:
  critical: 1
  warning: 4
  info: 4
  total: 9
status: issues_found
---

# Phase 40: Code Review Report, round 3 (fix delta of round 2)

**Reviewed:** 2026-10-14T12:53:37Z
**Depth:** standard, with cross-file tracing into `tests/test_suite_shard_signed_list.py` (`ITEMS`),
`scripts/suite_shard_tools.py`, the record `40-CHECKPOINT-SHARD-EDITS.md`, and plans 40-03 to 40-08
**Files Reviewed:** 1
**Status:** issues_found

## Summary

Scope was the one-file diff of commit `19e97ff10a`, read against `40-REVIEW.md` and
`40-REVIEW-R2.md` (neither edited). This review rules on nothing and gives no view on how any
checkpoint question should be answered. No answered form of the record was written. Every probe
was a script in the scratch directory `...\scratchpad\40-review3\`, run with
`./.venv/Scripts/python.exe` and `PYTHONDONTWRITEBYTECODE=1`. Mutants were source text exec'd
into a dict. Nothing under the repository was written except this file (porcelain 266 before
and after the probes).

**What held under probing (no need to re-check):**

- **Timing.** `tests/test_suite_shard_completeness.py` alone (netblock plugin,
  `-p no:cacheprovider`, `--durations=5`): `4 passed in 72.89s (0:01:12)`. The opening-commit test
  took 61.96 s and the comparator test 10.74 s. Round 2 measured 62.27 s and 13.44 s, so this round
  adds no runtime.
- **Round-2 forms are closed.** All six CR40R2-01 forms are now reported. The starred, walrus and
  subscript co-targets and the new names with a side effect produce a `named by no item` problem
  on the partition file with E3 approved. `from os.path import join as assign` in the tool is
  reported as `assign` (not on E6/E7/E7a). The round-2 reorder and index-0 controls are present.
- **Import routes.** Probe `p1_failopen.py` used every item approved:
  - Removing `def compare` and adding `from os.path import join as compare` reports `compare`
    (removed) and is named by no item.
  - `from os import sep as KNOWN_FAILED_IDS` (a pre-existing constant) reports
    `KNOWN_FAILED_IDS`.
  - An import alias inside `try` or `if` goes to `<other statements>`.
  - A test-file alias that rebinds a test reports that test and `<imports>`.
- **Statement forms.** Each of these is reported on the partition file under every approval:
  - Top-level `for`, `with ... as`, `except ... as`, `match` and `type X = ...`.
  - A nested tuple target mixing a Name with a `Starred(Subscript)` (`<other statements>` plus
    the new name).
  - A walrus in a comprehension in a default.
  - `__getattr__`, `__all__`, a new class with a shadowing attribute, and a bare annotation of a
    test name.
- **Names in the wrong file.** An E7a name (`weigh`) or the E5a name (`manifest_at`) placed in
  the partition file is reported as named by no item. Items match by file.
- **Import order.** At the opening commit, no name in the four pinned files is bound by both an
  import and a def or assignment. So the order-blindness of import attribution (an import dump is
  appended to a name's entry after all defs, whatever its position) cannot hide a move of a
  pre-existing binding today. The only `<other statements>` content in the four files is the
  tool's `if __name__ == "__main__":` block.
- **Plan 40-04.**
  - Task 1's third verify part is unaffected: over the tool at HEAD it prints
    `ADDED 12 UNSIGNED [] ABSENT ['_cmd_measure_record', '_cmd_union_check', 'measured_manifest', 'measurement_record', 'weight_table']`.
    This is the expected state before 40-04, and it reads 17 after.
  - Task 3's B2 non-vacuity holds. Over the nodes plans 40-04 and 40-05 would leave, the full
    approved set gives `[]` and the set without E7 gives exactly the two E7 messages
    (`p2_falsestop.py`).
- **Plan 40-08.** `tests/suite_estimates.json` is not in the opening tree, so it is never
  touched. The late files are new files. 40-08 Task 3's bound test, as described, needs only that
  the full ruled set gives `[]`.
- **Mutants of the new code** against `test_the_comparator_finds_touched_paths_and_changed_nodes`:
  - Killed: decorators dropped from the header walrus scan, star import not sent to other,
    AugAssign not a binding.
  - The identity control survives.
  - Survivors are listed in CR40R3-08.

Round-2 findings in this delta:
- CR40R2-02 and CR40R2-04 are closed (controls present and probed).
- CR40R2-01 is closed for its listed forms. The same effect is still reachable through the
  content of an approved node (CR40R3-01).

## Narrative Findings (AI reviewer)

## Critical Issues

### CR40R3-01: Code an approved node runs at import can delete or rebind another pre-existing pinned node with `completeness_problems` returning `[]`; the new docstring says such code is seen

**Severity:** Critical. **Reproduced** (comparator verdict and runtime effect).
**File:** `tests/test_suite_shard_completeness.py:13-23` (stated limits), `:126-172`
(`node_table`), `:175-190` (`changed_nodes`)

**Issue:** The comparator attributes each statement to the names it binds, and judges a name
only by whether that name's own statements changed. A statement that an approved item signs
(E7a's constants and defs, E5a's `manifest_at`, E1's `SHARD_NAMES`, E3's decorator, E7's
`<imports>`) can run code at import that removes or replaces a *different* pre-existing node.
That other node's statements are unchanged, so it is never reported.

Every approval in these probes is one a later plan legitimately holds: G3 for plan 40-04, G2 for
plan 40-05. The victims are pinned nodes:
- `compare` in the tool. E7's own change sentence says "`compare`, `summarize` and
  `collect-check` are not changed".
- A pre-existing test in the measurement file. D40-07 says no test is deleted.

This is not covered by the stated limits:
- The module docstring added in this round (lines 22-23) states the only unseen code as "a
  comment-only edit, and code inside a function body that is not run at import". That implies
  code run at import is seen, and every form below runs at import.
- The record's Stated limits (`40-CHECKPOINT-SHARD-EDITS.md:15`) disclose that an added node "is
  not compared node by node". They do not disclose that an approved node, added or named, can
  delete another node. That record sentence is itself now stale (CR40R3-04).
- Plan 40-04 Task 3's docstring limit ("the list names files and nodes, not contents") covers a
  node's own contents, not a node's effect on a different node.

**Probe** (`p3_runtime.py`; `tool`, `part`, `meas` are the blobs at the opening commit; each new
source is also exec'd into a fresh dict to observe the effect):

```python
g3 = {"E6", "E7", "E7a"}
run("R1 ...", TOOL, tool, tool + '\nESTIMATE_KEYS = (globals().pop("compare"), ("a", "b"))[1]\n', g3, ...)
run("R2 ...", TOOL, tool, tool + "\ndef weigh():\n    global compare\n    compare = lambda *a, **kw: []\n"
    "    return 1\n\n\nESTIMATE_RULE = weigh()\n", g3, ...)
run("R3 ...", TOOL, tool, tool + "\nimport os.path as json\n", g3, ...)
run("R5 ...", MEAS, meas, meas + "\n\ndef manifest_at(commit, _=globals().pop("
    "'test_the_manifest_untracked_files_are_pinned')):\n    return {}\n", {"E4", "E5", "E5a"}, ...)
```

**Observed:**

```text
R1 E7a constant pops `compare` at import
  changed=['ESTIMATE_KEYS']  problems=[]  runtime: 'compare' in namespace: False
R2 E7a def rebinds `compare` via global; E7a constant calls it at import
  changed=['ESTIMATE_RULE', 'weigh']  problems=[]  runtime: compare([1], [2]) -> []
R3 E7 `<imports>` rebinds `json` used by pre-existing nodes
  changed=['<imports>']  problems=[]  runtime: json is ntpath
R5 E5a default pops another measurement test
  changed=['manifest_at']  problems=[]  runtime: 'test_the_manifest_untracked_files_are_pinned' in namespace: False
```

Probe `p1_failopen.py` (comparator verdict only) also gives `problems=[]` under E1+E2+E3 for:
- A decorator on E3's test that pops another partition test (`A2`).
- A second `SHARD_NAMES` assignment whose value pops another test (`A1`). Its runtime pop fails
  with `KeyError` only because `SHARD_NAMES` sits above the tests. The comparator verdict does not
  depend on that order.
- `del globals()["compare"]` inside a new E7a def called by an E7a constant (`B3`).

R2 and B3 are the caller's cases "`global` + call chain" and "`del` inside a new def called at
import time by another new approved node". R3 shows that approving `<imports>` lets every name
bound only by an import (`json`, `re`, `sys`, `Path`, `ET`, `argparse`) be redirected beneath
pre-existing nodes. E7's sentence names only `hashlib`.

**Fix** (options; none chosen here):
- Add a pseudo-node, for example `<namespace effects>`, that no item names. It would hold the
  ordered `ast.dump` of every `ast.Global`, `ast.Nonlocal`, every call to `globals`, `vars`,
  `locals`, `setattr`, `delattr`, `exec`, `eval` or `__import__`, and every `__dict__` or
  `sys.modules` access, found anywhere in the source, function bodies included. At the opening
  commit the four pinned files have none of these at top level. Measure function bodies before
  adopting it.
- For imports, also report any import-bound name whose binding changed (asname or module), not
  only names a def or assignment binds.
- Or state this residual in the docstring's limits and in the record's Stated limits. That
  changes the frozen record text, so it is for the developer, as round 2 noted for CR40R2-01.

## Warnings

### CR40R3-02: Plan 40-03 Task 1's pre-gate verify command now exits 1 on the untouched tree

**Severity:** Warning (a certain false stop at the next step of the phase). **Reproduced.**
**File:** `tests/test_suite_shard_completeness.py:189-190`; command at `40-03-PLAN.md:124`,
expectation at `:115-116` and `:129`

**Issue:** The command's last tuple element is `sorted(p for p,v in nodes.items() if v)`, and it
expects `[]` ("no changed node"). The tool's twelve 40-01 names are now reported as new, so the
element is `['scripts/suite_shard_tools.py']` and the command exits 1 on HEAD `19e97ff10a`. The
acceptance text tells the executor that this means an existing assertion was edited, which is
false.

**Observed** (the plan's own one-liner, run from the repository root; a second `print(nodes)`
was added after the plan's `print(row)`):

```text
([], 'NOT PERFORMED', 11, [], ['scripts/suite_shard_tools.py', 'tests/suite_shards.json'], 'rows', ['scripts/suite_shard_tools.py'])
{'scripts/suite_shard_tools.py': ['ESTIMATE_ENTRY_KEYS', 'ESTIMATE_KEYS', 'ESTIMATE_RULE', 'EXPECTED_FAILED_IDS', 'EstimateError', 'S13_TIMEOUT_IDS', 'file_case_counts_from_xml', 'lightest_shard', 'load_estimates', 'merged_junit', 'union_problems', 'weigh'], 'tests/suite_shards.json': []}
EXIT 1
```

**Fix:** In the plan, filter by pre-existing names, for example
`sorted(p for p,v in nodes.items() if set(v) & set(k.node_table(<blob at OPENING_COMMIT>)))`,
or expect the twelve names on the tool. Either way it is a plan-text edit made before plan 40-03
runs. Alternatively, have `tree_facts` return changed and new names separately.

### CR40R3-03: Plan 40-05 Task 2's verify command will exit 1 on the exact edit it prescribes

**Severity:** Warning. **Reproduced** (the plan's described edits simulated in memory).
**File:** `tests/test_suite_shard_completeness.py:189-190`; command at `40-05-PLAN.md:201`,
acceptance at `:204`

**Issue:** The command compares `changed_nodes(old, new)` for the three test files with literal
lists. The measurement file's list is
`['test_the_measurement_record_holds_the_close_run_figures']`. The acceptance text reads "the
new helper `manifest_at` is not a pre-existing node". `changed_nodes` now names new nodes, so
adding E5a's `manifest_at` makes the command fail. The acceptance text also says a failure there
is a stop.

**Probe** (`p2_falsestop.py`):
- E1: `SHARD_NAMES` becomes six names.
- E2: the message in `manifest_shape_problems` is edited.
- E3: `* 3` becomes `* 6` in the test.
- E4: the three `current` lines are removed.
- E5a: `def manifest_at(commit)` is added after `manifest_files_at`.
- E5: `_manifest())` becomes `manifest_at(RUN_COMMIT))` in the test.

**Observed:**

```text
40-05 Task 2 verify would print: {'tests/test_suite_shard_partition.py': ['SHARD_NAMES', 'manifest_shape_problems', 'test_the_manifest_has_the_pinned_shape_and_three_shards'], 'tests/test_demo3_debt_pins.py': ['test_the_manifest_recorded_figures_equal_the_base_blob'], 'tests/test_demo3_debt_suite_measurement.py': ['manifest_at', 'test_the_measurement_record_holds_the_close_run_figures']}
40-05 Task 2 verify exit: 1
```

**Fix:** Change the plan's literal for the measurement file to
`['manifest_at', 'test_the_measurement_record_holds_the_close_run_figures']` and its acceptance
sentence to match. This is also the only check that a further new name does not appear in the
three test files (the record says "no such command exists for E5a").

### CR40R3-04: The record's Stated limits and three plans' texts describe the comparator as it was before this round

**Severity:** Warning. **Not a probe finding; text comparison.**
**File:** `40-CHECKPOINT-SHARD-EDITS.md:15`; `40-04-PLAN.md:249-256`; `40-05-PLAN.md:204`;
`40-03-PLAN.md:115-116`

**Issue:** This round changed what D40-06 checks: new names are now reported, and only an
`added` item signs them. Round 2 (CR40R2-01, fix option 3) said this "contradicts the record's
frozen Stated limits sentence, so it needs the developer before the ruling commit". The record
was not changed, and the commit does not say whether the developer was asked. The texts that are
now wrong:
- **Record, line 15.** It still reads "A node added to a pre-existing file is not compared node
  by node (D40-06 counts changed existing nodes) ... no test checks that an `added` item names
  every new node". That is the text the developer will read when ruling G1 to G3, and it now
  describes a weaker check than the one that will judge the result.
- **Plan 40-04 Task 3.** It says "E7a is kind `added` and matches the file only". It also tells
  the executor that `changed node is named by no item` means "the tool has a changed pre-existing
  node". That message now also comes from a new name missing from E7a, so the instruction
  misdiagnoses that stop.
- **Plans 40-03 and 40-05.** See CR40R3-02 and CR40R3-03.

**Fix:** Bring the plan texts in line with the code. Whether the record's Stated limits sentence
changes is the developer's to decide; this review states no view.

### CR40R3-05: An approved named node can be deleted outright and the comparator returns `[]`

**Severity:** Warning. **Reproduced** (comparator verdict and runtime).
**File:** `tests/test_suite_shard_completeness.py:189` and `:238-250`; controls at `:433-445`

**Issue:** `changed_nodes` makes no distinction between a pre-existing node that changed and one
that is gone. A named item signs both. Deleting E3's test entirely (R6 in `p3_runtime.py`) gives
`changed=['test_the_manifest_has_the_pinned_shape_and_three_shards'] problems=[]` under E1+E2+E3,
and the name is absent at runtime. D40-07 and E3's own Change sentence say the name is kept.

The new rider controls hide the same gap. "a starred rebinding of a test" and "a walrus
rebinding of a test" rebind E3's own test, and the problem assertion (line 445) checks only
`found[0]`, which is the co-name `_a` or `_y`. Under E3 the rebinding of the test itself is
signed. With no co-name, for example `test_the_manifest_has_the_pinned_shape_and_three_shards =
None`, nothing is reported. The control's label claims more than it proves.

Plan 40-05 has a plan-command `grep -c "^def test_"` count, and T-40-40 names other governance
tests for renamed or deleted tests. Whether those cover this test name was not checked.

**Fix:** Return removed names separately, or add a message `pre-existing node removed:
<path>::<name>` that no item kind can sign. In the rider controls, use a victim that no item
names (for example `test_every_measured_shard_is_under_the_sixty_minute_ceiling`), and assert
the victim's own problem line.

## Info

### CR40R3-06: Import attribution is order-blind

**File:** `tests/test_suite_shard_completeness.py:167-169`
**Issue:** An import's dump is appended to a name's entry after every def and assignment dump,
whatever the import's position. So an import placed above a def (harmless) and below it (the
import wins) give the same entry. Today both are reported, because the entry differs from the old
one. If a pinned file ever holds a name bound by both an import and a def, moving the import
across the def would be invisible. None of the four pinned files does at the opening commit
(probed).
**Fix:** Attribute imports in source order inside the main loop. That needs the names a def or
assignment binds anywhere in the file, which a first pass can collect.

### CR40R3-07: Walrus scanning over-reports names bound in inner scopes

**File:** `tests/test_suite_shard_completeness.py:69-78`, `:103`, `:107-114`
**Issue:** `_walrus_names` walks lambdas inside a statement. A walrus in a lambda in a default
(`def _f(a=lambda: (T := 1))`) binds `T` only in the lambda's scope, but `T` is reported as a
new name. A bare annotation (`name: int`) is likewise reported as binding. Both are
over-reports, so they can only cause a false stop. None of the edits in plans 40-04 to 40-08
uses either form, as far as the plan text says.
**Fix:** Skip `ast.Lambda` subtrees in `_walrus_names` (comprehension walrus targets do bind in
the enclosing scope and must stay). Leave the annotation case as a stated over-report.

### CR40R3-08: Four parts of the new attribution are not pinned by a control

**File:** `tests/test_suite_shard_completeness.py:113`, `:111`, `:101`, `:122`; controls at
`:386-406`
**Issue:** These in-memory mutants all survive `test_the_comparator_finds_touched_paths_and_changed_nodes`:
- `kw_defaults` dropped from the header walrus scan.
- Class `bases` dropped (only a `metaclass=` keyword is planted).
- `ast.Attribute` no longer impure (only a subscript co-target is planted).
- `.split(".")[0]` dropped from `_import_bound_names` (every planted `import a.b` has an
  `asname`).

The identity control survives as expected. In addition, line 649 builds its expected messages
from `nodes[TOOL]` itself and does not pin the count of 12 new names.
**Fix:** Plant `def _f(*, a=(T := 1))`, `class _K((T := object)):`, `_q = a.b = None` (expect
`OTHER` in the result) and `import assign.sub` (expect `assign`). Assert
`len(nodes[TOOL]) == 12` or compare against E7a's first twelve names.

### CR40R3-09: Docstring limit wording

**File:** `tests/test_suite_shard_completeness.py:22-23`
**Issue:** "A comment-only edit, and code inside a function body that is not run at import, are
not seen" repeats the comment-only limit already stated at line 16. It also implies that code
run at import is seen, which CR40R3-01 shows is false.
**Fix:** Reword together with CR40R3-01.

## Not checked

- Whether the developer was consulted before this round changed what D40-06 counts (CR40R3-04).
  That is a record question, not one for this review.
- Whether `tests/test_demo3_debt_records.py::test_closed_rows_name_existing_test_nodes` or the
  T-40-40 governance tests would catch the deletion in CR40R3-05. No test outside the phase-40
  files was run.
- Plans 40-06 and 40-07 edit nothing the comparator judges as far as their text says. They were
  not simulated.
- The B2 and B1 tests of plans 40-04 and 40-08 are not written yet; they were judged from plan
  text and from synthetic node lists.
- The real top-level code plan 40-04 will write (only the names it lists were assumed).
- Lint: no ruff command was run.

---

_Reviewed: 2026-10-14T12:53:37Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
