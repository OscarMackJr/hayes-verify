---
phase: 82-driver-run-service-test-hardening
plan: 03
subsystem: tests (tripwire pins)
tags: [CLRS-03, CLGOV-01, D82-07, D82-08, D82-09, D82-10, R82-P2, R80-33, R80-34, R80-35, R80-36]
requires: [82-02]
provides:
  - "R66-C07 / R66-C08 pins bumped, each demo5 name pinned to its adding commit"
  - "RSG-STAGE-TWO importer pin exactly ['demo5_labels.py'], with labels_retained_use_problems (R82-P2)"
  - "test_the_labels_retained_use_check_is_load_bearing (four in-memory plants)"
affects: [tests/test_demo1a_profile_boundaries.py, tests/test_run_service_retained_gates.py]
tech-stack:
  added: []
  patterns: [AST assertion with in-memory load-bearing plants, name-pinned exemption with adding commit]
key-files:
  created: []
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/test_run_service_retained_gates.py
decisions:
  - "Agent pick (not a ruling): the labels assertion is the named helper labels_retained_use_problems(tree) -> list[str], called in the stage-two gate test and proven load-bearing by a new test."
  - "Agent pick (not a ruling): exemption comment wording 'read/display constants of a pure render path; no control result is built'."
metrics:
  completed: 2026-12-10
  tasks: 3
  files_modified: 2
---

# Phase 82 Plan 03: The four CLRS-03 pins Summary

I updated the four stale Phase 79 baseline pins (R80-33..R80-36). R66-C07 now pins the module count at 67 and R66-C08 pins the routing exemptions at 13. Every one of the five demo5 modules is named with the commit that added it. The retained-path gate admits exactly `demo5_labels.py`. Its use of `run_service_retained` is pinned by an AST check to the three R82-P2 constants. demo5 src was not edited.

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1 | 44e3040529 | test(82-03): bump the module-scope and routing-exemption pins, demo5 names pinned (CLRS-03; R80-33, R80-34, D82-07) |
| 2 | f23c8d9a6b | test(82-03): demo5_labels is the one admitted retained reader, three constants pinned (CLRS-03; R80-35, R80-36, D82-08, R82-P2) |
| 3 | (this SUMMARY, committed alone) | docs(82-03): summary |

BASE: edb81dd1dffc9e062b3a023c63ec00a17905568a. PORC0: 266.

## Decisions and rulings (verbatim)

- **D82-07 (R66-C07, R66-C08):** Bump each count and pin each name, following the Phase 29 precedent ("Bump to 36, pin the name"). Each pinned figure rises to the value measured at HEAD. Every added `demo5_*` module is pinned by name in the set or docstring, citing the commit that added it, so the next unexplained module trips again. If any delta is not a demo5 module, the executor STOPs and the developer rules.
- **D82-08 (RSG-STAGE-TWO, RSG-GATE):** Allow `demo5_labels.py` by name. The importer assertion in `test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` becomes exactly `['demo5_labels.py']`. Add an AST assertion that `demo5_labels.py` calls neither the demo3 build nor `build_document`, and uses `run_service_retained` only to read `WORKFLOW_SLOTS`. Any other importer stays red. `test_the_retained_path_gate_is_load_bearing` is brought to pass against the same measured source, and its plant still turns the gate red. demo5 src is not edited, so the `6f4cffb1` pin and `CLOSURE_PINS` cannot move.
- **D82-09:** Three plans, run serially on the main tree: [82-01 driver and real-render test; 82-02 CR72] **82-03 the four CLRS-03 pins.**
- **D82-10:** CR81-WR-01..05 and CR81-IN-01..07 stay out of Phase 82. Each is FIXED or ACCEPTED by developer ruling at the Phase 83 disposition table (CLEND-02).
- **R82-P2** Selection: "Pin three constants (Recommended)". Effect: 82-03's AST assertion is that `demo5_labels.py` reads exactly {`WORKFLOW_SLOTS`, `RETAINED_SOURCE_PREFIX`, `ORIGIN_RETAINED`} from `run_service_retained`, as attributes, calls none of them, and calls neither the demo3 build nor `build_document`. This supersedes D82-08's "only `WORKFLOW_SLOTS`" wording, and nothing else in D82-08. demo5 src is still not edited.

## Agent picks (not rulings)

- **Agent pick (not a ruling):** the labels assertion is the named helper `labels_retained_use_problems(tree: ast.Module) -> list[str]`. It is called inside `test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path`, so the RSG-GATE leg exercises it. The new `test_the_labels_retained_use_check_is_load_bearing` proves it load-bearing in memory.
- **Agent pick (not a ruling):** the exemption comment wording follows D82-07: "read/display constants of a pure render path; no control result is built".
- **Agent pick (not a ruling):** the helper reports one problem for each of these: an import naming `run_service_retained` in any form other than `from hayes_verify import run_service_retained as <alias>`; an alias count other than one; a read set other than `LABELS_RETAINED_READS`; a non-Load attribute; a call of `<alias>.X`; any `<alias>` Name that is not the value of such an attribute; a non-empty `_callers_of_the_build`; and any `build_document` call, whether by attribute or by name.

## Pre-registered figures: checked, all matched

**BASE importer pass (Task 1, before any edit):** exit `0`, `158 passed in 128.16s (0:02:08)`.

**Task 1 pre-check (verbatim):**
```
67 ['demo5_citations.py', 'demo5_labels.py', 'demo5_read_model.py', 'demo5_report.py', 'demo5_semantics.py']
['demo5_read_model.py', 'demo5_semantics.py'] []
demo5_semantics.py ff0fd01539
demo5_labels.py 4847ce7a97
demo5_read_model.py e2cd9c0f1a
demo5_citations.py 5f8e0587a4
demo5_report.py 44b5b80e32
```
all_source and globbed (tracked): `86 19`. Every delta is a demo5 module, so the D82-07 STOP did not fire.

**Task 2 pre-check (verbatim):**
```
['demo5_labels.py']
['ORIGIN_RETAINED', 'RETAINED_SOURCE_PREFIX', 'WORKFLOW_SLOTS']
```

**BASE RED line** (`test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path`, run alone at BASE+Task 1): exit `1`, `E       AssertionError: assert ['demo5_labels.py'] == []`, `1 failed in 0.64s`.

## Verification

**Task 1:** exit `0`; `38 passed in 7.34s`. Both pin greps returned `1`. The distinct-commit count was `5`. The removed-line audit:
```
-    assert len(_OUTSIDE_GLOB_ROUTING_EXEMPTIONS) == 11
-    also reads; the figures and assertions are unchanged."""
-    assert len(outside) == 62
```
That is the two pins, plus the docstring closing line moved by the appended Phase 82 paragraph. ruff: `All checks passed!`.

**Task 2:** exit `0`; `23 passed in 12.95s`. `test_the_retained_path_gate_is_load_bearing` passed unedited, so its plant still raises. The importer grep returned `1` and the helper grep returned `4`. The removed-line audit:
```
-  imports `run_service_retained`.
-    assert importers == []
```
That is the importer assertion, plus the amended module-docstring line that now names `demo5_labels.py` as the one admitted reader. `SRC_DIFF=0`. ruff: `All checks passed!`.

**Task 3 verify set:** exit `0`; `228 passed in 161.03s (0:02:41)`.

**Governance:**
```
GOV_DIFF=1
M	tests/test_demo1a_profile_boundaries.py
M	tests/test_run_service_retained_gates.py
porc=266
```
The name-status lists exactly the two `M` rows, and porc equals PORC0 (266) after both task commits. `GOV_DIFF` is **1**, not the planned 0. See the deviation below.

## The four CLRS-03 nodes

`test_the_module_scope_figures_are_the_measured_set`, `test_the_outside_glob_routing_exemptions_are_the_measured_set`, `test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` and `test_the_retained_path_gate_is_load_bearing` all pass here. They were red at BASE, as pre-registered. Confirmation in the full suite is left to Phase 83 (ROADMAP SC4). Nothing is ticked, and no tracking helper was called.

## D82-10

The CR81-WR-01..05 and CR81-IN-01..07 rows were not touched. They go to the Phase 83 disposition table (CLEND-02).

## Deviations from Plan

**1. The Task 3 governance command printed `GOV_DIFF=1`. The plan expects `GOV_DIFF=0`. Not fixed; reported.**
- **Cause:** the command compares the *working tree* against BASE, and it includes `scripts`. Three pre-existing uncommitted modifications from the protected Wave 2D work sit under `scripts/`: `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`, `scripts/Protect-HayesVerifyDefaultBranch.ps1` and `scripts/build_priority2_remaining_backlog.py`. All three were ` M` in the session-start status snapshot and are counted in PORC0. Their last commit is 706604c3ec, before BASE. This plan never touched them.
- **Evidence:** `git diff --name-status BASE -- <governance paths>` lists only those three files. `git diff --quiet BASE HEAD -- <same paths>` (committed trees) prints `COMMITTED_GOV_DIFF=0`. The working-tree diff without `scripts` prints `GOV_DIFF_NO_SCRIPTS=0`. Porcelain is still 266.
- **Why it is not a STOP:** it is not in § Pre-registered figures or the STOP rules. 82-02's governance command left `scripts` out of the working-tree diff, which is why that plan printed 0.
- **Action:** none. The protected worktree forbids touching those paths (T-1-11). The orchestrator should decide whether this acceptance item stands as met on the committed-tree evidence.

Otherwise the plan ran as written.

## Threat register

Every mitigation was checked: T-82-40/41 (Task 1 tests and pre-check), T-82-42/43/44 (Task 2 tests, all green, plus the new load-bearing test), T-82-45 (`SRC_DIFF=0`, demo5 purity in the 228), T-82-46/47/48 (the Task 3 set, 228 passed), T-1-28 (every command used `./.venv/Scripts/python.exe`) and T-1-11 (porcelain 266, two `M` rows).

## Known Stubs

None.

## Self-Check: PASSED

- tests/test_demo1a_profile_boundaries.py and tests/test_run_service_retained_gates.py exist and are modified in 44e3040529 and f23c8d9a6b, both present in `git log`.
