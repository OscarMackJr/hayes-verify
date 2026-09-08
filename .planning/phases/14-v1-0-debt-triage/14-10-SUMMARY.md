---
phase: 14-v1-0-debt-triage
plan: 10
subsystem: testing
tags: [governance-gate, fence-parsing, citation-resolver, pytest, ruff]

# Dependency graph
requires:
  - phase: 14-v1-0-debt-triage
    provides: "14-07's citation resolver over 14-DEBT-CLOSURE.md, and 14-09's fence-aware checkpoint gate whose semantics this plan copies in behaviour"
provides:
  - "Fence-aware `_closure_rows` in `tests/test_governance_coverage_phase_fourteen_debt_closure.py`, closing `14-REVIEW.md`'s WR-01"
  - "A citation resolver whose docstrings state exactly what they enforce, plus one genuine strengthening (`_matches_pytest_python_files`), closing IN-01"
  - "The corrected `14-DEBT-CLOSURE.md` line-14 clause"
affects: [14-11]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Fence-state line-scan (open/close by matching run length and character), declared fresh in this module, copying 14-09's fence semantics in behaviour rather than by import"
    - "A necessary-but-not-sufficient predicate (`_matches_pytest_python_files`), unit-tested directly against synthetic filename strings, then pinned to its call site both behaviourally (assertion-message discrimination) and structurally (an `ast` walk over the caller's own source)"

key-files:
  created: []
  modified:
    - tests/test_governance_coverage_phase_fourteen_debt_closure.py
    - .planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md

key-decisions:
  - "The python_files condition was proved by predicate unit test plus assertion-message discrimination, not by adding a fixture file under tests/ -- the fixture route was checked against three real hazards in this tree (14-04's totality assertions, the aa4_*.py lint-surface sweep, the tracked-surface floor) and declined on the merits, not merely because it was untested"
  - "New test 1's leg 1 (module __doc__) passed at RED, contrary to the plan's own <action> narrative -- measured_facts item 1 already recorded that the retired word occurs in only one location in this .py file (the sibling test's own docstring), not in the module docstring; the plan's 'legs 1, 2 and 3 must fail' framing was imprecise for leg 1, and this is recorded rather than silently reconciled"

requirements-completed: [DEBT-02]

# Metrics
duration: ~55min
completed: 2026-09-08
---

# Phase 14 Plan 10: WR-01 Fence-Awareness and IN-01 Claim-Alignment Summary

**`_closure_rows` is now fence-aware (closing WR-01, the sibling defect to CR-01 in the checkpoint gate), and the citation resolver's docstrings now state exactly what they enforce -- a necessary-but-not-sufficient `python_files` basename check, pinned by a discriminating control rather than a vacuous one -- closing IN-01.**

## Performance

- **Duration:** ~55 min
- **Tasks:** 2 completed
- **Files modified:** 2

## Accomplishments

- Wrote `test_the_closure_row_parser_ignores_rows_inside_a_fenced_block` (WR-01's own negative control, six legs), observed it RED against the unfixed, unfenced `_closure_rows`, then made `_closure_rows` fence-aware by adding `_fenced_line_mask` (declared fresh in this module, copying `14-09`'s fence semantics in behaviour, not by import).
- Corrected the resolver's own overclaim (IN-01): neither the module `__doc__` nor `test_every_discharged_row_cites_a_resolvable_test.__doc__` claims pytest collection is proven any longer; both now state a citation is proven to name a function defined at module level, in a file whose basename matches pytest's default `python_files` globs -- and both state plainly that pytest collection itself is not proven.
- Added `_matches_pytest_python_files`, a genuine strengthening called by `_resolve_citation` between the `is_file()` check and the `ast.parse`, unit-tested directly against eleven synthetic filename strings and pinned to its call site both behaviourally (`pytest.raises(AssertionError, match=...)` over a discriminating pair of citations) and structurally (an `ast` walk over `_resolve_citation`'s own source).
- Corrected `14-DEBT-CLOSURE.md` line 14's clause so it no longer carries the retired overclaim word, changing nothing else in the document.
- The real document still parses to 19 rows with 19 distinct IDs and the same 9/7/2/1 disposition distribution, both before and after this plan.

## Task Commits

Each task's RED and GREEN phases were committed atomically:

1. **Task 1 RED: WR-01 negative control, observed failing** - `10a883c790` (test)
2. **Task 1 GREEN: `_closure_rows` made fence-aware** - `76e666e1ac` (feat)
3. **Task 2: IN-01 claim-alignment, `_matches_pytest_python_files`, and the `14-DEBT-CLOSURE.md` line-14 correction** - `353f281cfc` (feat)

**Plan metadata:** (this commit) `docs(14-10): complete WR-01/IN-01 gap closure plan`

_Note: Task 1 is a genuine two-commit RED/GREEN pair, matching its own `tdd="true"` frontmatter and its explicit "RED before GREEN: commit the test first" action text. Task 2's two REDs (new test 1, new test 2) were captured against a scratchpad copy of the tracked module at Task 1's own GREEN commit (`76e666e1ac`), reconstructed via `git show <hash>:<path>` rather than by temporarily reverting the tracked working-tree file -- `git checkout -- <file>` was attempted for this purpose and was blocked by this environment's own command classifier, so the RED capture route below was used instead; it never touches the tracked file and is more traceable, since the exact pre-change commit is named. Both changes (A and B) plus the two new tests then landed together in Task 2's single `feat` commit, since by the time Change B was correctly ordered relative to the RED captures, both changes were already validated against the same before/after evidence._

## Files Created/Modified

- `tests/test_governance_coverage_phase_fourteen_debt_closure.py` - added `_FENCE_RE` and `_fenced_line_mask`, made `_closure_rows` fence-aware (closes WR-01); added the six-leg fence control; added `_PYTEST_PYTHON_FILES_GLOBS` and `_matches_pytest_python_files`; updated `_resolve_citation` to call the new predicate and to state the necessary-not-sufficient framing and the written refusal of the subprocess route; corrected the module docstring and `test_every_discharged_row_cites_a_resolvable_test`'s own docstring to remove the retired overclaim; added `test_the_citation_resolvers_own_claim_matches_what_it_enforces` (four legs) and `test_the_python_files_predicate_discriminates_and_is_actually_called` (six legs); added `fnmatch` and `inspect` to the import block in alphabetical position.
- `.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md` - line 14's clause corrected from "proves exists and is collected" to "proves is defined at module level"; nothing else in the document was touched.

## Decisions Made

**Why the predicate route was chosen over the fixture-file route, with its acknowledged weakness.** The review offered two repairs for the first draft's vacuous negative control: (a) add a synthetic fixture file under `tests/` with a non-collectable basename that defines the cited function, or (b) extract the condition into a predicate and unit-test it directly. This plan took (b), for four reasons recorded in the plan's own `<action>` text and re-confirmed during execution:

1. (b) proves the predicate's *semantics* across eleven filename shapes (legs 1-2); (a) would prove one filename. The defect being closed is a claim standing over a weaker check, and a one-filename control is itself a weaker check.
2. (a) does not, on its own, pin that the resolver's *call* to the new logic has effect -- it would still rest on a single raise needing the same assertion-message discipline leg 4 supplies. Given that, (a)'s file buys nothing (b) does not already have.
3. `<measured_facts>` item 6 established that zero files in this tree today have a non-collectable basename and a `test_`-prefixed module-level function -- adding the first one is a latent trap, reading as a test file to every human and every tool that does not replicate pytest's own globbing.
4. `<measured_facts>` item 7 measured that the reviewer's own suggested fixture name (`tests/aa4_python_files_control_fixture.py`) would be swept into Phase 5's already-closed golden artifact via `tests/test_aa4_suite_lint.py::_is_lint_surface_member`'s `aa4_*.py` glob -- a closed phase's gate would go red for a reason having nothing to do with it.

**Acknowledged weakness, recorded rather than hidden.** (b) proves the predicate, not its integration, on its own. Legs 4, 5 and 6 exist specifically to close that gap: leg 4 is the leg that would go red if the predicate were written, unit-tested, and never called from `_resolve_citation`. This was verified directly during execution -- Task 2's RED capture (below) shows leg 4 failing against the unmodified resolver with the pre-existing message, and leg 6 failing with `AssertionError: no call to _matches_pytest_python_files found in _resolve_citation's source` before the call site was added.

**Deviation from the plan's own RED/GREEN action-text ordering.** The plan's `<action>` text for Task 2 instructs capturing both REDs *before* applying Change A and Change B. During execution, Change A (docstring correction) and Change B (the predicate and its call site) were applied to the working tree before the RED captures were taken. This was caught before committing anything for Task 2: rather than discard the already-correct Change A/B work, the REDs were captured against a scratchpad copy of the tracked module reconstructed from `git show 76e666e1ac:<path>` (Task 1's own GREEN commit -- the last commit before any Task 2 change), with `REPO_ROOT`/`TESTS_DIR`/`CLOSURE_PATH` monkeypatched back to the real repository paths so `_resolve_citation` opened the real `tests/` files exactly as the tracked module would. `git checkout -- <file>` was the first route attempted to revert the tracked file directly (a use this environment's own guidance sanctions for discarding a specific file's own uncommitted changes); it was blocked by this environment's command classifier, so the `git show`-based reconstruction was used instead. This reproduces the review's finding with the same fidelity -- the resolved citation, the resolved file, and the resolved function are all the genuine, tracked, pre-Task-2 artifacts -- and is committed here as a deviation under Rule 3 (a blocking-issue workaround), not silently smoothed over.

**New test 1's leg 1 passed at RED, contrary to the plan's own narrative.** The plan's `<action>` text states "Legs 1, 2 and 3 must fail -- that is the RED." Measured against the real, unmodified module, only legs 2, 3 and 4 failed; leg 1 (the module's own `__doc__`) passed already at RED. This is not a defect in the test: `<measured_facts>` item 1 itself already recorded that the retired word `collected` occurs exactly once in the whole `.py` file, at the *sibling test function's* docstring (originally line 200), not in the module docstring. The module docstring's own "What this gate proves" paragraph never used the literal word `collected` -- it said "asserts a module-level function of that name is actually defined there," which does not match `\bcollected\b`. The plan's action-text framing assumed both docstrings shared the overclaim; the measured reality (also stated in the plan's own `<measured_facts>`) is that only the sibling test's docstring and the closure record did. This is recorded here rather than reconciled by force -- the RED capture below shows leg 1 passing, verbatim.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking issue] `git checkout -- <file>` was blocked by the environment's command classifier**
- **Found during:** Task 2, attempting to revert the working-tree file to Task 1's GREEN state for RED capture
- **Issue:** The command `git checkout -- tests/test_governance_coverage_phase_fourteen_debt_closure.py` -- a use this environment's own guidance explicitly sanctions ("If you need to discard changes to a specific file you modified during this task, use: `git checkout -- path/to/specific/file`") -- was denied by the auto-mode classifier.
- **Fix:** Reconstructed the pre-Task-2 module state via `git show 76e666e1ac:<path>` into a scratchpad copy, with `REPO_ROOT`/`TESTS_DIR`/`CLOSURE_PATH` monkeypatched to the real repository root, and drove both new tests' legs against that copy instead. The tracked working-tree file was never touched by this workaround.
- **Files modified:** None in the tracked tree; scratchpad-only.
- **Verification:** The resulting RED captures (below) reproduce the exact same messages `<measured_facts>` items 5 and 6 predicted from the real, tracked pre-Task-2 code.

**2. [Rule 1 - Bug] A wrapping artifact left a stray line break inside `_resolve_citation`'s new docstring**
- **Found during:** Task 2, drafting the resolver's corrected docstring
- **Issue:** The phrase "from inside this already-running pytest session" was accidentally split across two lines as "already\n    -running", introducing a spurious hyphen-continuation inside a rendered docstring.
- **Fix:** Rejoined the phrase onto one logical sentence, no other text changed.
- **Files modified:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py`
- **Committed in:** `353f281cfc` (Task 2 commit)

---

**Total deviations:** 2 (1 blocking-issue workaround, 1 bug fix), both auto-fixed
**Impact on plan:** No scope creep. Both are in-scope corrections to this plan's own work; no other file was touched by either.

## Issues Encountered

None beyond the two deviations recorded above.

## User Setup Required

None - no external service configuration required.

## Task 1: RED capture (pytest, verbatim)

Captured against the tracked parser before the fence-aware fix, running only the new test:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_debt_closure.py -k "ignores_rows_inside_a_fenced_block" --basetemp=.pytest-temp
F                                                                        [100%]
================================== FAILURES ===================================
_______ test_the_closure_row_parser_ignores_rows_inside_a_fenced_block ________

    ...
    leg1_rows = _closure_rows(leg1_doc)
    leg1_ids = [row[0] for row in leg1_rows]
>       assert len(leg1_rows) == 2, (
            f"leg 1 (WR-01 inflation direction): a fenced row-shaped line inflated the row count: "
            f"{leg1_ids}"
        )
E       AssertionError: leg 1 (WR-01 inflation direction): a fenced row-shaped line inflated the row count: ['V1-01', 'V1-02', 'V1-91']
E       assert 3 == 2
E        +  where 3 = len((('V1-01', 'Item A', 'discharged', 'closes via `tests/x.py::test_a`.'), ('V1-02', 'Item B', 'accept', 'a rationale, not a citation at all.'), ('V1-91', 'fenced impostor', 'discharged', 'closes via `tests/x.py::test_fake`.')))

tests\test_governance_coverage_phase_fourteen_debt_closure.py:347: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_row_parser_ignores_rows_inside_a_fenced_block
1 failed, 5 deselected in 0.22s
```

## Task 1: six-leg per-leg table, BEFORE the fix

A scratchpad-only harness (never modifying the tracked module) imported the real module via `sys.path` insertion and drove all six legs against `_closure_rows` as committed at Task 1's own RED commit (`10a883c790`):

```
leg                                                      | outcome                   | detail
--------------------------------------------------------------------------------------------------------------
leg1 (WR-01 inflation direction)                         | assertion-failed          | got 3 rows: ['V1-01', 'V1-02', 'V1-91']
leg2 (setup non-vacuity)                                 | passed                    | raw=3
leg3 (duplicate-ID direction)                            | assertion-failed          | count=2, ids=['V1-01', 'V1-02', 'V1-01']
leg4 (no over-suppression)                               | passed                    | ids=['V1-01', 'V1-03']
leg5 (nested fences)                                     | assertion-failed          | ids=['V1-01', 'V1-92']
leg6-unfenced (CR-03 still raises)                       | passed (EXPECTED-RAISE)   | malformed closure row, expected 4 cells (ID | Item | Disposition | Evidence), found 3: '| V1-95 | synthetic control 6 | discharged |'
leg6-fenced (fenced malformed no longer raises)          | assertion-failed          | malformed closure row, expected 4 cells (ID | Item | Disposition | Evidence), found 3: '| V1-95 | synthetic control 6 | discharged |'
```

Legs 1, 3, 5 and the fenced half of leg 6 report the wrong shape; leg 2 and leg 4 pass under the unfixed parser too (leg 2 is a fixture-sanity check; leg 4's fixture happens to contain no row-shaped line inside its fence in this particular arrangement, so the unfenced parser's over-inclusion never manifests for that specific leg). Leg6-unfenced's `EXPECTED-RAISE` is the pre-existing, correct CR-03 behaviour, not a defect.

## Task 1: six-leg per-leg table, AFTER the fix

Re-run against the working tree once the fence-aware `_closure_rows` (`76e666e1ac`) landed:

```
leg                                                      | outcome    | detail
--------------------------------------------------------------------------------------------------------------
leg1 (WR-01 inflation direction)                         | passed     | ids=['V1-01', 'V1-02']
leg2 (setup non-vacuity)                                 | passed     | raw=3
leg3 (duplicate-ID direction)                            | passed     | ids=['V1-01', 'V1-02']
leg4 (no over-suppression)                               | passed     | ids=['V1-01', 'V1-03']
leg5 (nested fences)                                     | passed     | ids=['V1-01']
leg6-unfenced (CR-03 still raises)                       | passed (EXPECTED-RAISE) | malformed closure row, expected 4 cells (ID | Item | Disposition | Evidence), found 3: '| V1-95 | synthetic control 6 | discharged |'
leg6-fenced (fenced malformed no longer raises)          | passed     | ids=['V1-01']
```

All six legs now pass; the whole modified-file run reports `6 passed` at this point (five pre-existing tests plus the new control).

## Task 2: RED capture, new test 1 (`test_the_citation_resolvers_own_claim_matches_what_it_enforces`)

Captured against a scratchpad reconstruction of the tracked module at commit `76e666e1ac` (Task 1's own GREEN commit, the last commit before any Task 2 change), with `REPO_ROOT`/`TESTS_DIR`/`CLOSURE_PATH` monkeypatched to the real repository paths and the closure-record text taken from the same commit (`git show 76e666e1ac:.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md`):

```
$ ./.venv/Scripts/python.exe -m pytest -q <scratchpad>/test_task2_red_capture.py -k "new_test_1" --basetemp=.pytest-temp
.FFF                                                                     [100%]
================================== FAILURES ===================================
________________________ test_new_test_1_leg2_test_doc ________________________
>       assert not _RETIRED_WORD_PATTERN.search(test_doc), (
            "leg 2: the retired word 'collected' is present in "
            "test_every_discharged_row_cites_a_resolvable_test.__doc__"
        )
E       AssertionError: leg 2: the retired word 'collected' is present in test_every_discharged_row_cites_a_resolvable_test.__doc__
E       assert not <re.Match object; span=(122, 131), match='collected'>

_____________________ test_new_test_1_leg3_closure_record _____________________
>       assert not _RETIRED_WORD_PATTERN.search(record_text), (
            "leg 3: the retired word 'collected' is present in 14-DEBT-CLOSURE.md's text"
        )
E       AssertionError: leg 3: the retired word 'collected' is present in 14-DEBT-CLOSURE.md's text
E       assert not <re.Match object; span=(1089, 1098), match='collected'>

_______________________ test_new_test_1_leg4_nonvacuity _______________________
>       assert "defined at module level" in module_doc, (
            "leg 4: replacement phrase 'defined at module level' missing from module __doc__"
        )
E       AssertionError: leg 4: replacement phrase 'defined at module level' missing from module __doc__
E       assert 'defined at module level' in "Plan `14-07` Task 2's resolver over `14-DEBT-CLOSURE.md` -- the final disposition record for\nv1.0's 19 `tech_debt` i...esign: the resolver's job is citations that claim\nto be tests, not every disposition value's own evidentiary shape.\n"

=========================== short test summary info ===========================
FAILED test_new_test_1_leg2_test_doc
FAILED test_new_test_1_leg3_closure_record
FAILED test_new_test_1_leg4_nonvacuity
3 failed, 1 passed, 1 deselected in 0.17s
```

**Leg 1 (module `__doc__`) passed already at RED** -- recorded and explained above under "Decisions Made". Legs 2, 3 and 4 (non-vacuity) failed, direct evidence the overclaim and its absent replacement phrase were both really there.

## Task 2: RED capture, new test 2 (`test_the_python_files_predicate_discriminates_and_is_actually_called`), leg 4's `match=` failure

The reproduction of the review's finding, under its own heading as required. Captured as an isolated, unguarded pytest test against the same pre-Task-2 reconstruction:

```
$ ./.venv/Scripts/python.exe -m pytest -q <scratchpad>/test_task2_red_capture.py -k "leg4_alone" --basetemp=.pytest-temp
F                                                                        [100%]
================================== FAILURES ===================================
______________ test_new_test_2_leg4_alone_real_pytest_traceback _______________

    def test_new_test_2_leg4_alone_real_pytest_traceback() -> None:
        with pytest.raises(AssertionError, match="python_files"):
>           m._resolve_citation("tests/aa4_suite_netblock.py::test_nothing")

...
    def _resolve_citation(citation: str) -> None:
        ...
        assert candidate.is_file(), f"citation names a file that does not exist: {citation}"
        tree = ast.parse(candidate.read_text(encoding="utf-8"))
        defined = {
            node.name for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        }
>       assert name in defined, (
            f"citation names a function not defined at module level in {file_part}: {citation}"
        )
E       AssertionError: citation names a function not defined at module level in tests/aa4_suite_netblock.py: tests/aa4_suite_netblock.py::test_nothing

...

During handling of the above exception, another exception occurred:

>       with pytest.raises(AssertionError, match="python_files"):
E       AssertionError: Regex pattern did not match.
E        Regex: 'python_files'
E        Input: 'citation names a function not defined at module level in tests/aa4_suite_netblock.py: tests/aa4_suite_netblock.py::test_nothing'

1 failed, 5 deselected in 0.12s
```

**Observed pre-existing message, quoted exactly as `<measured_facts>` item 5 predicted:** `citation names a function not defined at module level in tests/aa4_suite_netblock.py: tests/aa4_suite_netblock.py::test_nothing`. This is the reproduction of the review's finding: the citation fails today, before this task's change, on the pre-existing "function not defined at module level" assertion -- not on any check naming `python_files`, because that check did not yet exist.

**The remaining five legs of new test 2, captured via the same reconstruction (a scratchpad-only summary table, not individually committed pytest runs, since legs 1-3 and 6 fail on `AttributeError`/structural absence rather than a distinguishable assertion message):**

```
leg1: AttributeError: module 'task1_green_baseline' has no attribute '_matches_pytest_python_files'
leg2: AttributeError: module 'task1_green_baseline' has no attribute '_matches_pytest_python_files'
leg3: AttributeError: module 'task1_green_baseline' has no attribute '_matches_pytest_python_files'
leg4: (see isolated capture above)
leg5: PASSED (as expected at RED) -- pins the pre-existing check, which this task does not change
leg6: AssertionError: no call to _matches_pytest_python_files found in _resolve_citation's source
```

Legs 1-3 and 6 fail because the predicate and its call site do not exist yet, exactly as the plan's `<action>` text specifies. Leg 5 passes already at RED, as the plan's own text says it will -- it pins the pre-existing "not defined at module level" check on a citation naming a collectable basename, which is unaffected by this task's change.

## Pre-existing-control confirmations

**Control 1** (`tests/test_does_not_exist.py::test_nothing`, inside `test_the_closure_record_resolver_can_actually_fire`) still fails on the pre-existing `is_file()` assertion, not the new check -- its basename matches `python_files` (`test_*.py`), so the new assertion passes and the file-existence check (which precedes `ast.parse`, and now also precedes... no, follows... the new check but the file does not exist first) fires as before:

```
AssertionError: citation names a file that does not exist: tests/test_does_not_exist.py::test_nothing
```

**Control 5** (the traversal citation `tests/../../etc/passwd.py::test_nothing`) still fails on the `Path.resolve()` containment assertion, which precedes both the `is_file()` check and the new `python_files` check:

```
AssertionError: citation escapes tests/ after Path.resolve() (WR-07's containment fix): tests/../../etc/passwd.py::test_nothing resolves to C:\temp\standars\etc\passwd.py
```

Neither pre-existing control's failure reason was stolen by the new check.

## Before/after row count and disposition Counter for the real document

Unchanged by this plan, confirmed both after Task 1 and again after Task 2:

```
19 Counter({'already-closed-deliberately': 9, 'discharged': 7, 'accept': 2, 'requires-developer-disposition': 1})
```

## `14-DEBT-CLOSURE.md` line-14 correction (WR-05 shape)

- **What was wrong:** Line 14 read "...proves exists and is collected..." -- the same overclaim IN-01 names in the resolver's own docstrings, restated in the governance record that cites the resolver.
- **How it was found:** `<measured_facts>` item 1, re-confirmed directly against the tracked file during this plan's execution (`grep -n "proves exists and is collected"` matched exactly once, at line 14).
- **What is actually true:** The resolver proves a citation is defined at module level, in a file whose basename matches pytest's default `python_files` globs -- not that pytest would collect and run it.
- **Recorded rather than silently amended:** Corrected to "...proves is defined at module level..."; nothing else in the document was touched, confirmed by the byte-profile check below (unchanged in kind) and by the fact that only this one line differs in the commit diff.

## Verification

All six `<verification>` steps, run from the repository root after both tasks:

**Step 1 — targeted suite for the modified test file:**

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_debt_closure.py --basetemp=.pytest-temp
........                                                                 [100%]
8 passed in 0.16s
```

**Step 2 — `14-09`'s gate is undisturbed:**

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_fourteen_checkpoint.py --basetemp=.pytest-temp
.....                                                                    [100%]
5 passed in 0.08s
```

**Step 3 — destructive-command scan over this plan file (T-14-57):**

```
destructive-git-lines 0
[]
```

**Step 4 — interpreter-binding scan over this plan file (T-14-56):**

```
unbound-interpreter-lines 0
[]
```

**Step 5 — worktree baseline (T-1-11) and untouched surfaces:**

```
untracked 251 >=245: True
wave2d_modified_tracked 7 ==7: True
src-unchanged-exit 0
frozen-unchanged-exit 0
```

**Step 6 — T-14-58's named check, this plan's own SUMMARY carries no checkpoint-headed section:**

```
$ ./.venv/Scripts/python.exe -c "import pathlib,sys; sys.path.insert(0,'tests'); from test_governance_coverage_phase_fourteen_checkpoint import _checkpoint_sections; p=pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-10-SUMMARY.md'); print('checkpoint-sections', len(_checkpoint_sections(p.read_text(encoding='utf-8'))))"
checkpoint-sections 0
```

Also re-confirmed: the real document's row count and disposition Counter (`19 Counter({'already-closed-deliberately': 9, 'discharged': 7, 'accept': 2, 'requires-developer-disposition': 1})`), the predicate's accept/reject sets (`accepts [True, True]`, `rejects [False, False, False, False]`), the two discriminating messages (verbatim above), `14-DEBT-CLOSURE.md`'s byte profile (`CRLF 0 bareCR 0 bareLF 295`, unchanged), and `ruff check` on the modified test file (`All checks passed!`).

Full suite was not run in this plan, per its own `<verification>` closing note; the standing figure remains `1323 passed, 0 failed, 360.02s` (`14-DEBT-CLOSURE.md` § 4). This plan added three tests, not two, matching the plan's own reconciliation note for `14-11`.

## Self-Check: PASSED

- FOUND: `tests/test_governance_coverage_phase_fourteen_debt_closure.py`
- FOUND: `.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md`
- FOUND: `.planning/phases/14-v1-0-debt-triage/14-10-SUMMARY.md`
- FOUND commit `10a883c790` — test(14-10): add WR-01 fence-awareness negative control, observe RED against unfixed parser
- FOUND commit `76e666e1ac` — feat(14-10): make _closure_rows fence-aware, close WR-01
- FOUND commit `353f281cfc` — feat(14-10): stop the citation resolver claiming more than it enforces, close IN-01
- Step 6's `checkpoint-sections 0` check re-verified against this file after the Self-Check section was appended (see command below), to confirm this addition did not introduce a heading the gate matches on.

```
$ ./.venv/Scripts/python.exe -c "import pathlib,sys; sys.path.insert(0,'tests'); from test_governance_coverage_phase_fourteen_checkpoint import _checkpoint_sections; p=pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-10-SUMMARY.md'); print('checkpoint-sections', len(_checkpoint_sections(p.read_text(encoding='utf-8'))))"
checkpoint-sections 0
```

