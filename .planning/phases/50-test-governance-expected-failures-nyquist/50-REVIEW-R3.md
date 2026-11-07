---
phase: 50
round: 3
reviewed: 2026-11-07T15:45:00Z
depth: deep
files_reviewed: 2
files_reviewed_list:
  - tests/test_run_service_store_gates.py
  - .planning/phases/50-test-governance-expected-failures-nyquist/50-SC5-RECONFIRM-CHECK.py.txt
findings:
  critical: 0
  warning: 2
  info: 3
  total: 5
status: issues_found
---

# Phase 50: Code Review Report, Round 3 (plan 50-15)

**Reviewed:** 2026-11-07T15:45:00Z
**Depth:** deep
**Files Reviewed:** 2
**Status:** issues_found

Scope: `git diff ec532820df 9fb0866630 -- tests/test_run_service_store_gates.py`, and the R50-21
check `50-SC5-RECONFIRM-CHECK.py.txt` (committed at 1466cf8160). The store_gates file is
byte-unchanged from 9fb0866630 to HEAD a69ba3b0d9.

The out-of-scope items listed in the dispatch were not re-reported. Those are the self-key escape
(R50-27), the denylist structural finding, the R5-IN42-02 false positive (R50-25), CR50R2-W1/I1/I2,
CR50-I1..I5 and R50-17/18.

Method: everything was run in memory with `./.venv/Scripts/python.exe`, from scratch copies of the
file at `fa2be5a67d~1` (P0), `ec532820df` and `9fb0866630`. No pytest ran: a venv Python process
was already running (`ps -W | grep -i venv | grep -ic "pytho[n]"` printed 1). Instead, the four
rule (c) tests and `test_the_round_five_rules_are_load_bearing` were called directly, with
`pytest.MonkeyPatch()` and a temporary directory. The scratch scripts are in
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\e629c1a8-5374-4189-8641-3b762d71e575\scratchpad\`
(`r3-fuzz.py`, `r3-mut.py`, `r3-demo.py`, `r3-asserts.py`, `r3-sc5.py`).

## Summary

**Q1. Is rule (c) exactly P0 plus the guard and the class-body rule?** Yes.
- The 9fb0866630 region from `_binding_scope` to `namespace_binding_problems` was diffed against
  P0. `_binding_scope`, `_bound_names` and `_bindings_of` are byte-equal.
- `namespace_binding_problems` differs from P0 by exactly three changes:
  - D1, the R5-IN42-03 guard under `NAMESPACE_REPORT_ONCE_ARMED`;
  - D2, the two class-body lines, with no `continue`;
  - D3, the docstring sentence.
- The one added function is `_bound_in_class_body`.
- No removed name (`NAMESPACE_SCOPE_RESOLUTION_ARMED`, `NAMESPACE_EVALUATION_SCOPE_ARMED`,
  `_resolving_scope`, the eight helpers, `NAMESPACE_CR50_C1_PLANTS`) is still referenced anywhere
  in the tree outside `.planning`.

**Q2. Does the change add a fail-open relative to P0?** No.
- By construction, D2 only appends, and D1 only drops a message identical to one already in
  `problems`.
- Fuzzing agreed: 300 class-body shapes, plus all 26 plants, the four R50-03 constants and the real
  `run_service_store.py`. In every case the new problem set was a superset of P0's (0 violations).
- The real store still gives `[]`.

**Q3. Does any class-body shape that reaches `os` get `[]`?** None found.
- Fuzzed: 20 binding forms × 5 read-back forms × 3 nestings (module class, class in a function,
  nested class). All 300 reach `os` with `import os` prepended, and all 300 are reported.
- Reading 4 holds:
  - AnnAssign, AugAssign and walrus statements report K plus P0's fall-through.
  - Tuple and list targets, chained assignment, `for` targets, lambda bodies, `[globals()][0]` and
    method-default walruses all hit P0's fall-through
    ("namespace call used other than as a subscript or one direct binding").
  - `x = globals(); namespace = x` reports K.

**Q4. Are the new tests load-bearing, and do the disarm flags disarm?**
- Both flags disarm. Mutants that ignore `NAMESPACE_REPORT_ONCE_ARMED` (M6) or
  `NAMESPACE_CLASS_BODY_RULE_ARMED` (M7) are killed by `test_the_namespace_scope_rule_is_load_bearing`.
- These mutants are also killed: the ClassDef arm returning False (M2), reporting every time (M5),
  always True (M8) and True at the top (M10).
- Four mutants survive: M1, M3, M4 and M9 (WR-01, IN-01).

**Q5. Is any assertion weakened beyond the ledger?** No.
- Assert dumps were compared per function between ec532820df and 9fb0866630. Only the six ledger
  functions differ: rows 6, 7, 8, 9, 10 and 11.
- The four R50-03 constants are AST-equal.
- Only the ledgered constants are added or removed.

**Q6. Is the SC5 check sound?** Largely yes. Real inputs give PROBLEMS 0, MAPPED 86, 15 rows on
changed files and 38 on re-run files. SELF-TEST 9/9; each case fires its own problem kind from a
zero-problem base.
- **Empty map:** fails p1.
- **Empty node lists:** `resolve` fails closed with a reason, and no mapped row resolves to zero
  nodes (measured 0).
- **Wrong BASELINE:** `BaselineContext` raises `SystemExit`, through `at_commit`.
- **Removing a changed file from every re-run list:** fires p5 or p7 (crash_matrix 1412, pins 32,
  store_gates 321, six_tools 222 problems).
- **One fail-open:** p5 rests on an unchecked `git diff` exit code (WR-02).

## Warnings

### CR50R3-W1 (WR-01): `_bound_in_class_body`'s function boundary and the "no `continue`" design are not pinned by any test

**File:** `tests/test_run_service_store_gates.py:656-672, 695-696`
**Issue:** Every plant exercises only the positive side of the class-body rule: a direct class-body
Assign gives K, and clearing the flag gives `[]`. Nothing checks that the rule stays quiet where
the plan says it must. Two mutants pass all five rule (c) tests, and also give `[]` on the real
store:
- **M1.** Delete the `FunctionDef`/`AsyncFunctionDef`/`Lambda` → `return False` arm, so the climb
  goes through functions.
- **M9.** Add `continue` after `problems.append("namespace bound in a class body")`. The plan text
  ("No `continue` follows, so the existing branches still apply") is then false, and no test
  notices.

**Failure scenario:** someone simplifies `_bound_in_class_body` (M1). Then this P0-legal shape,
which reaches the namespace only by subscript, now fails with K:
```python
class C:
    def m(self):
        n = globals()
        return n["k"]
```
`r3-demo.py` confirms it gives `[]` at 9fb0866630. No test fails under M1, so the over-broad rule
ships silently. The first sign would be a false refusal on a future store edit.

**Fix:** add a must-pass plant and a P0-parity assertion to `test_a_namespace_bound_in_a_class_body_is_reported`:
```python
NAMESPACE_CLASS_BODY_MUST_PASS: Final[str] = (
    'class C:\n    def m(self):\n        n = globals()\n        return n["k"]\n'
)
assert _namespace_rule_on(NAMESPACE_CLASS_BODY_MUST_PASS) == []
# M9: the class-body branch must not short-circuit P0's branches
assert _namespace_rule_on('class C:\n    n = globals()\n    x = n.get("k")\n') == [
    "namespace bound in a class body",
    "attribute of a namespace: get",
]
```
Under the R50 assertion rules, this is an additive change to be ruled on.

### CR50R3-W2 (WR-02): the SC5 check's p5 gate silently disarms if `git diff` fails

**File:** `.planning/phases/50-test-governance-expected-failures-nyquist/50-SC5-RECONFIRM-CHECK.py.txt:156-157`
**Issue:** `_, out = git("diff", "--name-only", BASELINE_COMMIT, "HEAD", "--", "tests")` throws away
the exit code. On any failure, `changed` is `set()`. p5 ("changed, in no re-run list") then never
fires, and `ROWS ON CHANGED FILES` reads 0, which nothing asserts. Every other git read in the
check fails closed:
- `show` returns `None`, which yields p2, p4 or p6;
- `at_commit` raises.

This one fails open, and the self-test cannot see it because it builds `changed` from the same
call.
**Failure scenario (measured in memory):** real inputs with `changed = set()` and both re-run
lists emptied give **PROBLEMS 0**. The same inputs with `changed` intact give 1987. More
realistically, suppose the diff fails (index lock, a `diff.*` config error, or a mistyped pathspec
in a later edit of the check), and a later code commit changes a fifth test file that no re-run
lists. The check then prints `PROBLEMS 0` and exits 0.
**Fix:**
```python
code, out = git("diff", "--name-only", BASELINE_COMMIT, "HEAD", "--", "tests")
if code != 0:
    raise SystemExit(f"git diff {BASELINE_COMMIT} HEAD failed")
changed = {p for p in out.decode("utf-8").split("\n") if p}
if not changed:
    raise SystemExit("no changed test files since the baseline; expected at least the 50-13..15 edits")
```
Also add a self-test case s10 that empties `changed` and expects a problem. Alternatively, pin the
measured four-path set.

## Info

### CR50R3-I1 (IN-01): the AnnAssign/AugAssign/NamedExpr arms and the `binding.value is call` test are untested and redundant

**File:** `tests/test_run_service_store_gates.py:661-664`
**Issue:**
- Two mutants survive every test:
  - M3 narrows the tuple to `(ast.Assign,)`;
  - M4 drops `binding.value is call`.
- Both are behaviourally invisible to fail-open. P0's fall-through already reports every
  non-`Assign` parent (confirmed in `r3-demo.py` for AnnAssign and walrus statements).
- The three extra node types only add a second message to shapes that are already refused. They
  add rule surface that no plant pins.

**Fix:** add one class-body AnnAssign plant that expects
`[K, "namespace call used other than as a subscript or one direct binding: globals"]`.
Alternatively, narrow to `ast.Assign` and state in the docstring that the other forms rely on
P0's fall-through.

### CR50R3-I2 (IN-02): the "bound in a class body" label is wrong in both directions for class and method header expressions

**File:** `tests/test_run_service_store_gates.py:665-671`
**Issue:** The climb treats any ancestor `ClassDef` as "the class body", including the class's
decorators, bases and keywords. It stops at a method's `FunctionDef` even when the node sits in
that method's decorator or default, which Python evaluates in the class body. The label is
therefore wrong both ways:
- `@(n := globals()).get` above a module-level `class B` is labelled "namespace bound in a class
  body", although `n` is a module global.
- `class B((n := globals()).__class__)` is labelled the same way.
- `@(n := globals()).get` on a method does bind `C.n`, but it is not labelled K.

All three still fail closed through P0's fall-through (measured), so this is a diagnostics
defect, not a fail-open. The docstring's "nearest enclosing def, lambda or class" overstates
precision.

**Fix:** either track the child edge, so that `ClassDef.body` counts and `bases`/`keywords`/
`decorator_list` do not, or reword the docstring and message to say "under a class statement".

### CR50R3-I3 (IN-03): the SC5 check reconfirms by test-file bytes only

**File:** `.planning/phases/50-test-governance-expected-failures-nyquist/50-SC5-RECONFIRM-CHECK.py.txt:127-135, 161`
**Issue:** p5 and p6 compare only the node's own test file. A file that is unchanged since the
baseline, but imports from a changed file, passes without any re-run.
- Example: `test_run_service_entry_gates.py:52`, `test_run_service_recovery_gates.py:38` and
  `test_run_service_terminal_gates.py:38` all import `BANNED_CALLS, environment_reads` from
  store_gates.
- Measured: drop those three importers from both re-run lists and the result stays PROBLEMS 0.

This matches R50-21's ruled wording ("in a file unchanged since the map's baseline"). 50-15 did
not change those two names, so the 50-15 record is not wrong today. The stats lines are also
printed without assertion.

**Fix:** none required under R50-21. If a future change touches an imported helper, extend
`changed` with the importers of each changed test module, or record this limit in the check's
docstring.

---

_Reviewed: 2026-11-07T15:45:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
