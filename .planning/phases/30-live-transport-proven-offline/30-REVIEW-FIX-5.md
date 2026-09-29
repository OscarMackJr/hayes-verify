---
phase: 30-live-transport-proven-offline
fixed_at: 2026-09-29T23:56:15Z
review_path:
  - .planning/phases/30-live-transport-proven-offline/30-REVIEW-4.md
  - .planning/phases/30-live-transport-proven-offline/30-REVIEW-3.md
rulings: .planning/phases/30-live-transport-proven-offline/deferred-items.md § DI-30-R4-01
iteration: 5
base_head: f5720e7a38
findings_in_scope: 7
fixed: 6
skipped: 1
status: partial
---

# Phase 30: Code Review Fix Report, Round 5

**Fixed at:** 2026-09-29T23:56:15Z, starting from HEAD `f5720e7a38`
**Source reviews:** 30-REVIEW-4.md (the P30R4- findings), plus 30-REVIEW-3.md (P30R3-WR-03 and P30R3-IN-03, held until now)
**Rulings applied:** DI-30-R4-01, as worded
**Iteration:** 5

**Summary:**
- Findings in scope: 7, namely P30R4-WR-01, P30R3-WR-03 (which closes P30R3-IN-03), P30R4-WR-02, P30R4-IN-02, P30R4-IN-03, P30R4-IN-04 and P30R4-IN-01.
- Fixed: 6. WR-01, R3-WR-03 and R3-IN-03, WR-02, IN-02 and IN-03 (docstring only), and IN-04 (docstring only).
- Left as disclosed, as instructed: 1 (P30R4-IN-01).
- Stopped: none. No governance gate tripped and no existing assertion changed.

| Finding | Result | Commit |
|---|---|---|
| P30R4-WR-01 | fixed | `e23cf935d1` |
| P30R3-WR-03 (closes P30R3-IN-03) | fixed | `86e95fd662` |
| P30R4-WR-02 | fixed (test hardening only) | `2e5cb2c4e9` |
| P30R4-IN-02 / P30R4-IN-03 | fixed (docstrings only) | `14898a84b4` |
| P30R4-IN-04 | fixed (docstring only) | `55b3bffdf2` |
| P30R4-IN-01 | left as disclosed | none |

Each commit used `git commit -- <explicit paths>`, and `git show --name-status` was checked after
each one. The five commits touch only `src/hayes_verify/demo1b_evidence_acquisition.py`,
`tests/test_demo1b_live_assessment_run.py` and `tests/test_demo1b_github_transport.py`.

**Process notes:**
- The work was done directly in the main tree, as the orchestrator's prompt specified, and not in
  the agent template's temporary worktree. No worktree, temp branch or recovery sentinel was
  created.
- Python always ran as `./.venv/Scripts/python.exe`.
- Every pytest run used `-p tests.aa4_suite_netblock`, with no `--basetemp`, one process at a
  time. Output went to scratchpad files, and results were read from those files.
- No git clean/reset/stash/checkout/restore was run. Every RED disarm was reverted by hand-editing,
  then checked byte-identical with `cmp` against an armed copy saved before the disarm.
- No network was used and no live run was made. The DEMO-1B authorization is unconsumed.
- Nothing under `schemas/`, the demo1b contract fixtures or `demo1b_contracts.py` was touched. No
  exit code or refusal code was minted.

## Existing assertions changed

**None.** DI-30-R4-01 allowed an existing assertion expecting exit 14 after an earlier stage's
refusal to be changed to the ruled value. No such assertion existed:
`test_a_raising_finish_clock_is_a_governed_stop_after_every_get` covers only the case with no
earlier refusal, which stays at exit 14. `git diff -U0` shows zero removed lines in
`tests/test_demo1b_live_assessment_run.py` across both of its commits. In
`tests/test_demo1b_github_transport.py`, the only removed lines are the bodies of the two helper
functions `_opener_rebinding_problems` and `_is_opener_statement`, which were replaced. No `assert`
line was removed or edited. The round-4 test pinning exit 13
(`test_a_classification_failure_is_a_governed_stop_after_every_get`) is unchanged and passes.

## Fixed Issues

### P30R4-WR-01: a classification failure after a branch sets its stage code

**Ruling:** "Keep 13, record both".
**Files modified:** `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** `e23cf935d1`

**Applied fix:**
- The change is in the classification block's `except`. The exit code and `stage_refusal` the
  branch had already set stay as they are.
- A known limitation for the stage's own code is appended when all of the following hold:
  - `stage_exit_code != EXIT_OK`;
  - `stage_refusal` is a non-empty `str`;
  - `stage_refusal` is not `RUN_UNCLASSIFIED_FAILURE`, which `_record_late_failure` records
    itself;
  - no existing limitation already carries that code.
- Its detail is fixed text, `detail unavailable: <classification_failure>`, where
  `classification_failure` is itself built only from `type(exc).__name__`. The branch's own detail
  is never reused, because building it may be what raised.
- The append sits inside its own `try`/`except Exception: pass`. If even that fails,
  `RUN_UNCLASSIFIED_FAILURE` is still recorded, and nothing escapes after the GETs.
- The stage-code limitation lands immediately before the `RUN_UNCLASSIFIED_FAILURE` one.

**New test:**
`test_a_classification_failure_package_names_both_the_stage_code_and_the_unclassified_code` has
two cases:
- An acquisition refusal whose `reasons` are missing: exit 13, stage code
  `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`.
- An input problem whose `__str__` raises: exit 9, stage code `EVALUATION_INPUT_INCOMPLETE`.

For each case it asserts:
- the exit code, `stage_refusal`, `run_refusal is None`, a written package and a schema-valid
  package;
- each of the two codes appears exactly once, with the stage code directly before
  `RUN_UNCLASSIFIED_FAILURE`;
- both statements name the classification failure.

**RED:** the append was disarmed by editing its condition to `False and stage_exit_code != EXIT_OK`.
```
E           AssertionError: ('acquisition refusal without its reasons', ['LIVE_PACKAGE_NOT_PROMOTED', 'PLATFORM_ALERT_FLAG_MAY_BE_ABSENT', 'RUN_UNCLASSIFIED_FAILURE'])
1 failed, 36 deselected in 2.45s
```
The failure is the intended one: the stage code is absent from the package. The loop stops at the
first case, so the exit-9 case was not separately shown RED. It goes through the same guarded
append. Restored by hand-edit; `cmp` against the armed copy gave IDENTICAL.

**GREEN:**
- `-k classification`: `2 passed, 35 deselected in 7.84s`.
- Whole run file: `37 passed in 145.52s`.

`ruff check` on both files: All checks passed.

### P30R3-WR-03: a raising finish clock after an earlier stage's refusal (closes P30R3-IN-03)

**Ruling:** "Earlier stage's code". This narrows DI-30-R2-01 ruling 1 to the case where no earlier
stage refused.
**Files modified:** `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** `86e95fd662`

**Applied fix:**
- The finish-clock return's exit code is now
  `stage_exit_code if stage_exit_code != EXIT_OK else EXIT_RUN_FAILED`. It still writes no package,
  still keeps `stage_refusal` as it was, and still sets `run_refusal=RUN_UNCLASSIFIED_FAILURE`.
- With no earlier refusal the result is unchanged: exit 14, `stage_refusal` None, no package.

**Docstring (this closes P30R3-IN-03):**
- The raising-finish-clock sentence now states the precedence.
- The closing sentence now reads "the stage's own exit code and code always govern when both
  occur, as they do over a raising finish clock."
- It names the one remaining exception, a finish instant that is returned but malformed. That case
  is always `EXIT_RUN_CLOCK_REFUSED` with `RUN_CLOCK_INVALID`, and an earlier stage's code is kept
  only as `stage_refusal`.
- This is unruled behaviour. It was documented, not changed (see Disclosures).

**New test:** `test_a_raising_finish_clock_keeps_an_earlier_stage_refusals_own_code`.
- Three refusing cases: target refused (exit 6, `TARGET_REPOSITORY_SUBSTITUTED`), acquisition
  refused (exit 13, `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`) and profile refused (exit 7).
- Each case is first run with a working clock, which writes its governed package. It is then run
  with a clock that raises at finish. The test asserts:
  - the same exit code, and that it is not 14;
  - the same `stage_refusal`;
  - `run_refusal == RUN_UNCLASSIFIED_FAILURE`;
  - `package is None`, `written is False` and `package_sha256 is None`;
  - no `package.json`;
  - the same retained ids.
- A final case with no earlier refusal asserts exit 14, `stage_refusal is None`,
  `run_refusal == RUN_UNCLASSIFIED_FAILURE` and no package.

**RED:** three separate disarms.
- (1) The exit code reverted to the hard-coded `EXIT_RUN_FAILED`, which is the pre-fix code:
  ```
  E           AssertionError: target refused
  E           assert 14 == 6
  ```
- (2) Mutant RC4, `stage_refusal` overwritten with `RUN_UNCLASSIFIED_FAILURE`:
  ```
  E           AssertionError: target refused
  E           assert 'RUN_UNCLASSIFIED_FAILURE' == 'TARGET_REPOS...Y_SUBSTITUTED'
  ```
- (3) Only exit 6 kept (`stage_exit_code if stage_exit_code == EXIT_TARGET_REFUSED else
  EXIT_RUN_FAILED`), to show that the exit-13 case is pinned on its own:
  ```
  E           AssertionError: acquisition refused
  E           assert 14 == 13
  ```

Each run gave `1 failed, 1 passed, 36 deselected`. The final source was restored by hand-edit;
`cmp` against the armed copy gave IDENTICAL.

**GREEN:**
- `-k finish_clock`: `2 passed, 36 deselected in 19.72s`.
- Whole run file: `38 passed in 158.46s`.

### P30R4-WR-02: the WR-05 opener gate missed W7d, W7e, W7g and W7h

**Scope:** test hardening only.
**Files modified:** `tests/test_demo1b_github_transport.py`
**Commit:** `2e5cb2c4e9`

**Applied fix:**
- `_is_plain_opener_assignment`: `_OPENER = ...` or `_OPENER: T = ...` with a single bare-name
  target. This is the only allowed shape, and it counts only as a top-level statement.
- `_opener_hazard(node)` reports all of the following:
  - any `_OPENER` Name in Store or Del context. This covers tuple, list and starred targets,
    walrus, augmented assignment, `for`/`with`/comprehension targets and `del`;
  - `global` or `nonlocal _OPENER`;
  - `except ... as _OPENER`;
  - an import alias, `def` or `class` named `_OPENER`;
  - a `match` capture named `_OPENER`;
  - an attribute store named `_OPENER`;
  - the string constant `"_OPENER"`, which covers `globals()[...]`, `vars()[...]`,
    `setattr(module, ...)` and `__dict__[...]`;
  - an `_OPENER=` keyword;
  - any call to `globals`, `vars`, `locals`, `setattr` or `delattr`, which also covers
    dynamically built keys;
  - any `__dict__` access;
  - any `add_handler` call.
- `_opener_rebinding_problems` exempts only the target node of the plain module-level assignment.
  It reports everything else `_opener_hazard` names, and it requires exactly one plain
  module-level assignment.
- `_is_opener_statement`, the runtime half's selector, now uses the same predicate. It selects:
  - the plain assignment;
  - any top-level statement containing a hazard;
  - any other non-`def`/`class` statement that mentions `_OPENER`, such as the W7f
    `_OPENER.handlers.append(...)` shape.
- Planted controls:
  - AST half: 20 shapes, including W7d, W7e, W7g and W7h. For each one the test also asserts that
    the runtime selector selects every planted statement, so the two halves agree.
  - Runtime half: W7d, W7e, W7g, `vars()[...]` and W7h, each re-run under a planted proxy and
    required to leave a proxied opener.
- `setattr`/`sys.modules` plants are only ever parsed. They are never executed, because they would
  reach the real module.

**RED:** three separate disarms.
- (a) The Name Store/Del check disarmed:
  ```
  E           AssertionError: _OPENER, _unused = urllib.request.build_opener(_NoRedirectHandler), None
  E           assert [] != []
  FAILED tests/test_demo1b_github_transport.py::test_the_opener_is_bound_once_and_never_extended
  1 failed, 2 passed, 23 deselected
  ```
- (b) The string-constant check and the dynamic-namespace-call check disarmed:
  ```
  E           AssertionError: globals()['_OPENER'] = urllib.request.build_opener(_NoRedirectHandler)
  FAILED ...::test_the_opener_is_bound_once_and_never_extended
  FAILED ...::test_the_opener_carries_no_proxy_handler_even_with_a_proxy_configured
  2 failed, 1 passed, 23 deselected
  ```
- (c) The runtime selector reverted to the round-4 narrow logic:
  ```
  E               AssertionError: _OPENER, _unused = urllib.request.build_opener(_NoRedirectHandler), None
  E               assert False
  FAILED ...::test_the_opener_is_bound_once_and_never_extended
  FAILED ...::test_the_opener_carries_no_proxy_handler_even_with_a_proxy_configured
  2 failed, 1 passed, 23 deselected
  ```

After each disarm the file was restored by hand-edit, and `cmp` against the armed copy gave
IDENTICAL (a, b and c).

**GREEN:** transport file `26 passed in 0.62s`. `ruff check`: All checks passed.

### P30R4-IN-02 / P30R4-IN-03: run_live_assessment and _immediate_refusal docstrings

**Files modified:** `src/hayes_verify/demo1b_evidence_acquisition.py`
**Commit:** `14898a84b4`

**Applied fix:** docstrings only. An AST comparison with docstrings stripped, of HEAD against the
edited file, printed `AST_EQUAL_IGNORING_DOCSTRINGS`.
- The "In order" paragraph now lists:
  - the raising start clock (exit 14, `run_refusal`);
  - the HEAD-read refusal (exit 14, `run_refusal`);
  - the P30R3-WR-01 pre-GET input check, which runs between the profile gate and the resolver and
    refuses with exit 14 and `stage_refusal`.
- It also records the accepted precedence change: a target-refused run with a bad input now gives
  exit 14 with no package, not exit 6 with one (DI-30-R4-01, "Target-refused + bad input").
- `_immediate_refusal` now says "reached before any fetch is issued". It notes that
  `RetainingFetch` may already have been built, but has issued nothing and created nothing on
  disk.

### P30R4-IN-04: the WR-05 runtime helper's "never touched" docstring

**Files modified:** `tests/test_demo1b_github_transport.py`
**Commit:** `55b3bffdf2`

**Applied fix:** docstring only (`AST_EQUAL_IGNORING_DOCSTRINGS`). It now says:
- the namespace copy is shallow;
- `transport._OPENER` stays untouched only while the first selected statement binds `_OPENER`
  before anything mutates it;
- that holds for the module's own source and for every planted suffix;
- it names the two cases where it would not hold.

The reviewer's optional code change, setting `namespace["_OPENER"] = None` before the `exec`, was
not applied, because the instruction scoped IN-04 to the docstring.

## Skipped Issues

### P30R4-IN-01: WR-02's success-branch classification failure is untested (N4, N5)

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py` (classification `else` branch)
**Reason:** left as disclosed, as instructed. The only way to reach it is to plant
`_split_conditions`.
**Original issue:** N4 and N5 survive the run file. They are equivalent on every reachable path.

## Disclosures (not ruled; for the developer)

1. **The IN-02 refusal-field shape is unchanged.**
   - The P30R3-WR-01 pre-GET input check still puts `RUN_UNCLASSIFIED_FAILURE` in
     `stage_refusal`, with `run_refusal=None`.
   - The start-clock and HEAD-read refusals put it in `run_refusal`, with `stage_refusal=None`.
   - This was not moved, because it is not ruled. The pre-check still discards the exception type.
2. **The malformed finish instant still overrides an earlier stage's exit code.** It returns
   `EXIT_RUN_CLOCK_REFUSED` and keeps the stage code only as `stage_refusal`. DI-30-R4-01 names
   only the raising clock. The docstring now states this as the one exception to "always govern"
   and does not claim otherwise. Aligning it would need a ruling.
3. **The WR-01 fallback `except Exception: pass` is not covered by any test.**
   - Its body cannot fail on reachable inputs: the dict entries are built by this module, and the
     detail is a fixed f-string over `str` values.
   - If it were reached, the package would carry `RUN_UNCLASSIFIED_FAILURE` alone, which is the
     round-4 behaviour.
4. **The WR-02 runtime half now executes more statement shapes** in the copied namespace:
   `globals()`/`vars()` subscripts, `for` targets and walrus. This stays within the ruled "exec in
   proxy test" choice. Only planted strings that cannot reach the real module are executed.
5. **The WR-01 RED fired on its first case (exit 13) only.** The exit-9 case goes through the same
   guarded append and is pinned GREEN.

## Final verification

Each command below ran in the background, one at a time, as
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>`:

| Run | Result |
|---|---|
| `tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py` | `20 passed in 2.20s`, exit 0 |
| `tests/test_demo1b_*.py` | `309 passed in 168.95s`, exit 0 |
| `tests/test_aa4_suite_credential_sweep.py` | `29 passed in 1.58s`, exit 0 |
| `tests/test_aa4_suite_offline.py` | `28 passed in 0.60s`, exit 0 |

`ruff check` on the three edited files (only those): All checks passed.

**Clean recorded fixture probe** (scratchpad `r5/p30r5_clean_probe.py`). It installs the netblock
in process before importing `hayes_verify`:
```
hayes_verify from: C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py
exit_code: 0
stage_refusal: None run_refusal: None
written: True retained: 10
control_results: 21 UNSUPPORTED: 21
schema problems: []
```

**Porcelain:**
- 265 before and 265 after the five commits. Every untracked path under `src/` and `tests/` is
  pre-existing baseline.
- This report is the only new untracked path, so the count is now 266.
- No scratch file was left in the repo. Probes, armed copies and logs are under the session
  scratchpad `r5/`.

---

_Fixed: 2026-09-29T23:56:15Z_
_Fixer: Claude (gsd-code-fixer), round 5_
_Iteration: 5_
