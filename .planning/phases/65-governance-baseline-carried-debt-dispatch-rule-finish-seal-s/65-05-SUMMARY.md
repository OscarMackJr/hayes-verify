---
phase: 65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s
plan: 05
subsystem: run service / applicability binding predicate (DDEBT-02, DDEBT-03)
tags: [DDEBT-02, DDEBT-03, D65-03, D65-04, CR641-W1, CR641-W2, R65-E1]
requires: [65-04 (C65-S1, C65-M), BASE65]
provides: [exact-type _applicability_bound, SUBTEST, EXACTLEG, EXACTAST, CLAUSEAST, rewritten LEGTEST]
affects: [the R65-E1 gap-closure plan (tests/test_ems_v2_output_regen.py)]
tech-stack:
  added: []
  patterns: [exact-type predicate as _pinned_records_bound, call-time exec copy of one function (R44-113), in-memory disarm via pytest.MonkeyPatch()]
key-files:
  created:
    - .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-05-SUMMARY.md
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_applicability_pin.py
decisions:
  - "Agent pick (not a ruling): 65-04-astdiff.py was re-used as a byte copy 65-05-astdiff.py with PLAN_BASE and the expected name replaced"
  - "Orchestrator instruction (not a ruling): TARGETED COMPARE_DIFFERS whose sole CHANGED node is the R65-E1 node counts as the COMPARE_OK criterion met"
metrics:
  completed: 2026-11-26
  tasks: 2
  files: 3
---

# Phase 65 Plan 05: exact-type applicability binding and the clause-specific 64.1 leg Summary

`_applicability_bound` now checks exact types, as `_pinned_records_bound` does. It uses `type(...) is not dict` / `is not list` on the records, each record, the citations and `citations[0]`, and it reads the citation through `dict.get(record, ...)`. So a `dict` subclass whose `.get` lies is refused (CR641-W1, D65-03). The 64.1 load-bearing leg now disarms only the clause inside `_verified_rebuild`. It does so through a call-time exec'd copy of that function, and it carries every assertion CR641-W2 named.

Governing rule: `.planning/v6.6-DISPATCH-RULE.md`, including its `## Amendment -- check file renamed (developer ruling, 2026-11-26)`. Per that amendment, CHECK66 is `.planning/v6.6-DISPATCH-CHECK.py.txt`. Dispatch gate at PLAN_BASE `1a20e4d5407123b7fa6254f5836847faee271279`: `PLANS 5`, `PROBLEMS 0`. `ENTRY_ROOT_OK`. P0 `deabeb3f2f` is an ancestor of HEAD (count 1).

**TARGETED compare: COMPARE_DIFFERS, sole CHANGED node is the R65-E1 node (ruled, carried).** This reading is an orchestrator instruction, not a ruling. The single CHANGED node is `tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration`. It still fails with the same crash-matrix byte-pin text. GONE is empty, and NEW is exactly the seven named nodes, all PASSED. The plan's literal `COMPARE_OK` is therefore not printed.

## Commits

| Record | Hash | Subject | `--name-status` |
|--------|------|---------|-----------------|
| C65-T2 | `77ef5316e908e01b5470b18ae1bbfc3c5a59ce66` | test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03) | `M tests/test_run_service_applicability_pin.py` |
| C65-S2 | `fa0829681805bf2d4ecff44e7bb8287f0a85fddf` | fix(65-05): exact-type applicability binding predicate (DDEBT-02, D65-03, CR641-W1) | `M src/hayes_verify/run_service_entry.py` |
| SUMMARY | this commit | docs(65-05): summary | `A .planning/phases/65-.../65-05-SUMMARY.md` |

## Task 1: tests and RED (C65-T2)

What was added or changed:

- **`_verify_over_miscited(monkeypatch, tmp_path, records=None)`.** It uses `records` when one is given; otherwise it uses `_miscited_records()`. Every existing caller is unchanged.
- **`_verified_rebuild_with_clause_stood_in(stand_in)`.** It compiles `_verified_rebuild`'s own source once. On each call it builds `namespace = dict(vars(entry))` inside the delegate, rebinds only `_applicability_bound`, and execs the source into that namespace.
- **LEGTEST** (`test_the_verify_applicability_binding_check_is_load_bearing`) is rewritten.
  - The disarm is `disarm.setattr(entry, "_verified_rebuild", <delegate>)` on a `pytest.MonkeyPatch()`, undone in `finally`. The stand-in is a counting function that returns True.
  - Inside the same `try`, after the VERIFY call, a RESUME over the miscited set runs from a fresh unconsumed residue. It seals BLOCKED `SVC_APPLICABILITY_NOT_BOUND`, exit 30, and the call count stays 1.
  - Then these assertions run: `len(calls) == 1`, `calls[0][1] == {}`, `calls[0][0][0] is records`, `calls[0][0][1] == chain.manifest_document(state["manifest_bytes"])`, `calls[0][0][2] == CLEAN_DIRECTORY`, `rebuilt == [1]`, golden package bytes, SEALED, `reason_code is None`, exit 0 and `0007-SEALED.json`.
  - The armed leg before and the restored leg after both seal FAILED interrupted.
  - `MODULE_WIDE_PATCH 0`: the module-wide `_applicability_bound` patch is gone from this test.
- **CLAUSEAST** (`test_the_verify_binding_clause_sits_only_in_verified_rebuild`) checks four things by AST:
  - there is exactly one `globals()["_applicability_bound"]` call in `_verified_rebuild`;
  - that call sits inside the test of an `if not (...)`;
  - it comes after the one `globals()["_rebuild_document"]` call;
  - `_verify_inputs_refusal` contains none.
- **Header comment:** `# Phase 65 (DDEBT-02, DDEBT-03, D65-03): exact-type binding and the clause-specific 64.1 leg.` It is followed by:
  - **SUBTEST.** It uses a module-level `_LyingRecord(dict)` on `records[min(records)]` of `_miscited_records()`.
  - **EXACTLEG.** It uses `_loosened_applicability_bound()`, which makes five text replacements and asserts that each occurs exactly once. It is installed through `disarm.setattr`.
  - **EXACTAST.** The structural check on `_applicability_bound`'s shape.

**RED run** (`65-05-red-out.txt`, `PYTEST_EXIT=1`): summary line `3 failed, 21 passed in 17.47s`. There were 3 `FAILED` lines, exactly SUBTEST, EXACTLEG and EXACTAST, and 0 ImportError/NameError/collection-error lines. LEGTEST and CLAUSEAST were PASSED (count 2). Failure text per node:

- **SUBTEST** `test_a_dict_subclass_with_an_overridden_get_is_refused_through_run`: `AssertionError: {'journal_entry': None, 'package_sha256': '500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704', 'reason_code': None, 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', ...}` / `assert None == 'SVC_APPLICABILITY_NOT_BOUND'` (tests\test_run_service_applicability_pin.py:801).
  - The unfixed source did not refuse the fresh leg: the run completed with a package and reason None.
  - The fresh leg comes first, so the VERIFY leg was not reached on RED.
  - No non-assertion exception came from inside `run()`.
- **EXACTLEG** `test_the_exact_type_check_is_load_bearing`: `AssertionError: ('type(applicability_records) is not dict', 0)` / `assert 0 == 1` (:833). The replacement count was 0 on the unfixed source.
- **EXACTAST** `test_applicability_bound_uses_no_isinstance_on_its_inputs`: `AssertionError: ['record.get at line 591', 'isinstance(applicability_records, ...) at line 579', 'isinstance(record, ...) at line 589', 'isinstance(citations, ...) at line 592']` (:914).

Lint: `RUFF_EXIT=0` on the test file, and `tests/test_lint_line_length_regression.py` gave `8 passed in 10.45s`.

## Task 2: GREEN (C65-S2)

```diff
diff --git a/src/hayes_verify/run_service_entry.py b/src/hayes_verify/run_service_entry.py
index 7f2e12ec75..b180749987 100644
--- a/src/hayes_verify/run_service_entry.py
+++ b/src/hayes_verify/run_service_entry.py
@@ -574,9 +574,10 @@ def _applicability_bound(
 
     The citation loop is a copy of `fixture_package_launcher._citations_bound`, never imported;
     the wanted citation is the 2.0.3 applicability triple from the request module (D63-01); the
-    manifest supplies only the control ids. Never raises.
+    manifest supplies only the control ids. Never raises. D65-03 (CR641-W1): exact types, as
+    `_pinned_records_bound`; a subclass is refused.
     """
-    if not isinstance(applicability_records, dict) or not applicability_records:
+    if type(applicability_records) is not dict or not applicability_records:
         return False
     if not isinstance(manifest, dict):
         return False
@@ -586,10 +587,14 @@ def _applicability_bound(
         "blob": request_contract.APPLICABILITY_AUTHORITY_BLOB,
     }
     for record in applicability_records.values():
-        if not isinstance(record, dict):
+        if type(record) is not dict:
             return False
-        citations = record.get("applicability_rule_citations")
-        if not isinstance(citations, list) or len(citations) != 1 or citations[0] != wanted:
+        citations = dict.get(record, "applicability_rule_citations")
+        if (
+            type(citations) is not list
+            or len(citations) != 1
+            or type(citations[0]) is not dict or citations[0] != wanted
+        ):
             return False
     try:
         control_ids = sorted(applicability_records)
```

- **No other changes.** No other function changed, and `run()` has no canonicalising transform. The exact-type loop still runs before `fixture_run.document_kind_of` (Pitfall 3). Each EXACTLEG replacement string occurs exactly once in the new source; the GREEN run of EXACTLEG proves it.
- **`65-05-astdiff.py`.** Prints `TOP_LEVEL_BASE 112 TOP_LEVEL_NOW 112` and `CHANGED_TOP_LEVEL ['_applicability_bound']`, exit 0.
- **Lint.** `RUFF_EXIT=0` on `run_service_entry.py`.
- **GREEN, named file** (`65-05-green-out.txt`). `PYTEST_EXIT=0`, `24 passed in 4.18s`.
- **Launcher agreement test** (`65-05-agree-out.txt`). `tests/test_run_service_entry_sources.py::test_the_applicability_check_agrees_with_the_launcher_original` gave `PYTEST_EXIT=0`, `1 passed in 0.37s`. `SOURCES_TEST_SAME`: the test is not edited.
- **Intended divergence (D65-03).** The agreement test's module docstring says the copy "agrees with the launcher's original". That now holds for plain `dict`/`list` inputs only, by design. On subclass inputs the entry's predicate is stricter than the launcher's `_citations_bound`. Every record set the test uses is plain, so it passes unchanged. The test is not edited.

### Changed outcomes for a dict/list SUBCLASS input, per call site (D65-03)

Plain `dict`/`list` inputs change nowhere. `main` passes only `json.loads` output, which is always plain.

| # | Call site | Reached by | Subclass outcome after D65-03 |
|---|-----------|------------|-------------------------------|
| 1 | `_pre_run_applicability_refusal` (`globals()["_applicability_bound"]`) | fresh `run()` before `submit_request` | `SVC_APPLICABILITY_NOT_BOUND`, exit 34, nothing written (SUBTEST fresh leg) |
| 2 | `_INPUT_CHECKS[0]` | fresh tail and RESUME | seals BLOCKED `SVC_APPLICABILITY_NOT_BOUND`, exit 30 |
| 3 | `_verified_rebuild` clause | VERIFY_PACKAGE_THEN_SEAL | `_verified_rebuild` returns None; seals FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` interrupted, exit 31 (SUBTEST VERIFY leg) |
| 4 | `replay` (bare name, SEALED run) | `replay()` | `REPLAY_APPLICABILITY_NOT_BOUND` |
| 5 | `replay` via `_INPUT_CHECKS` (BLOCKED/FAILED run) | `replay()` | derived `SVC_APPLICABILITY_NOT_BOUND`: `REPLAY_STOP_DIFFERS` unless the stored reason is NOT_BOUND |
| 6 | FINISH_SEAL stop (65-04) | `_existing_run` | refused, `SVC_APPLICABILITY_NOT_BOUND`, exit 34 |

Rows 2, 4, 5 and 6 are the call-site analysis of 65-RESEARCH.md § Section 2, re-read against the code at C65-S2. Every site calls the same predicate. Only rows 1 and 3 are driven by a test in this plan (SUBTEST).

### TARGETED and compare

- **TARGETED** (`65-05-t-out.txt`, after C65-S2). `PYTEST_EXIT=1`, `5 failed, 1744 passed in 1091.92s (0:18:11)`.
- **The five failures.** Four are the PRIOR reds inside TARGETED, unchanged from BASE65: the two in `test_demo1a_profile_boundaries.py` and the two in `test_v62_closing_packet.py`. The fifth is the R65-E1 node.
- **Compare command.** `65-04-compare.py --new` was run with the seven names (FINTEST, FINLEG, FINORDER, SUBTEST, EXACTLEG, EXACTAST, CLAUSEAST). It exited `CMP_EXIT=1`. Output `65-05-cmp.txt`, sha256 `decb3b4a145cb6cca787ad1256207be063466b09112e30282646e5bb7530aa12`:

```
TARGETED_FILES 49
RUN_SUMMARY 5 failed, 1744 passed in 1091.92s (0:18:11)
BASE_NODES 1742 RUN_NODES 1749
CHANGED tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration PASSED -> FAILED
NEW tests/test_run_service_applicability_pin.py::test_a_dict_subclass_with_an_overridden_get_is_refused_through_run PASSED
NEW tests/test_run_service_applicability_pin.py::test_applicability_bound_uses_no_isinstance_on_its_inputs PASSED
NEW tests/test_run_service_applicability_pin.py::test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_finish_seal_applicability_stop_is_load_bearing PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_finish_seal_stop_precedes_both_arms PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_verify_binding_clause_sits_only_in_verified_rebuild PASSED
COUNTS CHANGED 1 NEW 7 GONE 0
COMPARE_DIFFERS
```

- **Reading** (orchestrator instruction, not a ruling).
  - The one CHANGED line is the R65-E1 node, and there are 0 GONE lines.
  - NEW is exactly the seven named nodes, all PASSED. LEGTEST is not NEW: it already exists in BASE65, and its outcome is unchanged (PASSED).
  - The R65-E1 node still fails with the same crash-matrix byte-pin text, `tests/test_run_service_crash_matrix.py: 420671 B sha256 3b472071a99952a5 is not 419580 B sha256 78cc8cd01e1a7c9b` (tests\test_ems_v2_output_regen.py:1435). No byte of the crash matrix changed in this plan.
  - The node stays red at HEAD until the R65-E1 gap-closure plan lands (ruling R65-E1, `3a830ed0b0`, `65-RULINGS-EXECUTE.md`, quoted, not authored here: "Gap plan: admit R65-01 (Recommended)").

## Carried, not folded in

- **OQ6 (possible new debt, agent pick: not folded in).** A citation value that is a `str` subclass with a lying `__eq__` could still satisfy `citations[0] != wanted`: `dict.__eq__` compares values, and Python tries the subclass's reflected comparison first. `_pinned_records_bound` has the same property. It is unreachable through `main`, which passes `json.loads` output only. No probe was run in this plan, so it is surfaced, not claimed. Threat T-65-45 is `accept`.
- **CR641-I1..I4.** Still carried debt (D65-04, R641-E2). None was touched.

## Verification and worktree

- **Non-planning paths since PLAN_BASE** (`git diff --name-only 1a20e4d540 HEAD -- . ':!.planning'`): `src/hayes_verify/run_service_entry.py` and `tests/test_run_service_applicability_pin.py`.
- **Non-planning paths since V66BASE** `fdd84a4be9`: `src/hayes_verify/run_service_entry.py`, `tests/test_run_service_applicability_pin.py` and `tests/test_run_service_crash_matrix.py`. This is exactly the Phase 65 seam.
- **CHECK66 after C65-S2.** `PROBLEMS 0`.
- **Snapshots.** They were taken after C65-S2 and before this SUMMARY. Each `cmp` against the Task 1 before-snapshots exited 0: `SAME porc`, `SAME count`, `SAME diff`. The porcelain count is 268 before and after. There was no `WORKTREE_CHANGED` line.
- **Never-edited set.** `tests/test_run_service_entry_sources.py`, `tests/test_ems_v2_output_regen.py`, `tests/test_run_service_crash_matrix.py` and `tests/test_run_service_resume.py` were not edited. No STATE/ROADMAP/REQUIREMENTS write was made, and no gsd-sdk tracking helper was called.
- **Threat rows.**
  - T-65-40: SUBTEST was RED, then GREEN.
  - T-65-41: EXACTLEG and EXACTAST were RED, then GREEN.
  - T-65-42: LEGTEST and CLAUSEAST were green on both sides, with `MODULE_WIDE_PATCH 0`.
  - T-65-43: `CHANGED_TOP_LEVEL ['_applicability_bound']`, the agreement test PASSED and `SOURCES_TEST_SAME`.
  - T-65-44: the compare reading is above.
  - T-65-46: in-memory disarms only, and the snapshot `cmp` results were SAME.

## Agent picks (not rulings)

- **Agent pick (not a ruling).** `65-04-astdiff.py` hardcodes 65-04's PLAN_BASE and its expected name. It was re-used as `65-05-astdiff.py`, a byte copy with five unique replacements: the docstring tag, its own file name, PLAN_BASE `1a20e4d540...` and the expected name `_applicability_bound` (twice). Its text is below.
- **Agent pick (not a ruling).** In `_applicability_bound`, the citation condition is wrapped with `or type(citations[0]) is not dict or citations[0] != wanted` on one line. That keeps EXACTLEG's replacement `type(citations[0]) is not dict or ` an exact single occurrence.
- **Agent pick (not a ruling).** SUBTEST and EXACTLEG run their legs in `tmp_path/fresh`, `tmp_path/verify`, `tmp_path/disarmed` and `tmp_path/restored`. EXACTLEG builds a fresh `_lying_records()` per leg.
- **Agent pick (not a ruling).** Small helpers were added to the test file: `_entry_function`, `_entry_tree`, `_lying_records`, `EXACT_TYPE_LOOSENINGS` and `EXACT_TYPE_SUBJECTS`. LEGTEST's stand-in binds `calls` by default argument, which satisfies ruff B023.
- **Agent pick (not a ruling).** Git Bash worked in this session, so no PowerShell fallback was used.

## Deviations from Plan

- **Task 2's literal `COMPARE_OK` was not printed.** The output is `COMPARE_DIFFERS`, and its sole CHANGED node is the R65-E1 node (ruled, carried). The orchestrator's instruction treats this as the criterion met. Otherwise the plan was executed as written.

## Scripts

### 65-05-astdiff.py (sha256 `3c62e5e049546dd7396429a6d2f11e57b9a2b0a9384b2d0265c3e4a64c7d3a7c`)

```python
"""65-05 Task 2 (T-65-43): which top-level definitions of run_service_entry.py differ from
PLAN_BASE, by `ast.dump` of every top-level statement keyed by its name.

Usage: ./.venv/Scripts/python.exe -B 65-05-astdiff.py   (cwd = the repository root)
Prints `CHANGED_TOP_LEVEL [<names>]`; must print `CHANGED_TOP_LEVEL ['_applicability_bound']`.
"""

from __future__ import annotations

import ast
import subprocess
import sys
from pathlib import Path

PLAN_BASE = "1a20e4d5407123b7fa6254f5836847faee271279"
RELATIVE = "src/hayes_verify/run_service_entry.py"


def _key(statement: ast.stmt, index: int) -> str:
    if isinstance(statement, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return statement.name
    if isinstance(statement, ast.Assign):
        names = [t.id for t in statement.targets if isinstance(t, ast.Name)]
        if names:
            return ",".join(names)
    if isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name):
        return statement.target.id
    return f"<{type(statement).__name__}#{index}>"


def _by_name(source: str) -> dict[str, str]:
    tree = ast.parse(source)
    out: dict[str, str] = {}
    for index, statement in enumerate(tree.body):
        key = _key(statement, index)
        if key in out:
            key = f"{key}#{index}"
        out[key] = ast.dump(statement)
    return out


def main() -> int:
    base = subprocess.run(
        ["git", "show", f"{PLAN_BASE}:{RELATIVE}"], capture_output=True, check=True
    ).stdout.decode("utf-8")
    work = Path(RELATIVE).read_bytes().decode("utf-8")
    old, new = _by_name(base), _by_name(work)
    changed = sorted(
        name for name in set(old) | set(new) if old.get(name) != new.get(name)
    )
    print(f"TOP_LEVEL_BASE {len(old)} TOP_LEVEL_NOW {len(new)}")
    print(f"CHANGED_TOP_LEVEL {changed}")
    return 0 if changed == ["_applicability_bound"] else 1


if __name__ == "__main__":
    sys.exit(main())
```

### 65-04-compare.py (sha256 `725495e7eefe4ddde432ed2e41160e5fe09b770918174590d15cb67bb60e17ec`, checked before use; unchanged from 65-04-SUMMARY.md)

```python
"""65-04 Tasks 2 and 3 (T-65-33, T-65-34): compare a TARGETED pytest run with BASE65 node by node.

Usage (cwd = the repository root; never a bare interpreter, T-1-28):
  ./.venv/Scripts/python.exe -B 65-04-compare.py --expect35 <t1 output>
      NODES_EQUAL only if CHANGED is exactly the 35 R65-01 ids, each PASSED -> FAILED, NEW is
      exactly {FINTEST, FINLEG, FINORDER} all PASSED, and GONE is empty; then writes EV65-N.
  ./.venv/Scripts/python.exe -B 65-04-compare.py --new <name> ... <t2 output>
      COMPARE_OK only if CHANGED and GONE are empty and NEW is exactly the given names, all PASSED.

BASE65's `parse_baseline` and the run's `parse_output` are CLASS65's own, loaded by compile/exec
from `65-WREG-CLASSIFY.py.txt` (never edited). BASE65 is restricted to the nodes of the TARGETED
files (65-01 § Common). Every input has CR stripped by CLASS65's `norm`. It rules on nothing.
"""

from __future__ import annotations

import sys
from pathlib import Path

PH65 = Path(".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s")
CLASS65 = PH65 / "65-WREG-CLASSIFY.py.txt"
BASE65 = PH65 / "65-WREG-BASELINE.txt"
EV65_N = PH65 / "65-CRASH-MATRIX-35.txt"

TARGETED_NAMED = (
    "tests/test_demo1a_profile_boundaries.py",
    "tests/test_demo1b_consumption_record.py",
    "tests/test_ems_v2_decision_reader_purity.py",
    "tests/test_ems_v2_output_regen.py",
    "tests/test_ems_v2_run_records.py",
    "tests/test_ems_v2_run_records_purity.py",
    "tests/test_v6_closing_packet.py",
    "tests/test_v61_closing_packet.py",
    "tests/test_v62_closing_packet.py",
    "tests/test_lint_line_length_regression.py",
)

PIN = "tests/test_run_service_applicability_pin.py::"
NEW_NAMES = (
    "test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms",
    "test_the_finish_seal_applicability_stop_is_load_bearing",
    "test_the_finish_seal_stop_precedes_both_arms",
)

CM = "tests/test_run_service_crash_matrix.py::"
EXPECTED_35_IDS = (
    "test_seal_matrix_rows[46-input-terminal.json-after]",
    "test_seal_matrix_rows[47-input-0004-BLOCKED.json-before]",
    "test_seal_matrix_rows_with_the_next_invocation_tree_checked[46-input-terminal.json-after]",
    "test_seal_matrix_rows_with_the_next_invocation_tree_checked[47-input-0004-BLOCKED.json-before]",
    "test_seal_matrix_rows_with_code_classes_and_read_path_checked[46-input-terminal.json-after]",
    "test_seal_matrix_rows_with_code_classes_and_read_path_checked[47-input-0004-BLOCKED.json-before]",
    "test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[46-input-terminal.json-after]",
    "test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[47-input-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows[101-finish_blocked-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows[102-finish_blocked-0004-BLOCKED.json-after]",
    "test_extra_seal_matrix_rows_with_the_tree_checked[101-finish_blocked-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows_with_the_tree_checked[102-finish_blocked-0004-BLOCKED.json-after]",
    "test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[101-finish_blocked-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[102-finish_blocked-0004-BLOCKED.json-after]",
    "test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[101-finish_blocked-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[102-finish_blocked-0004-BLOCKED.json-after]",
    "test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[101-finish_blocked-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[102-finish_blocked-0004-BLOCKED.json-after]",
    "test_every_extra_seal_write_boundary_has_two_rows",
    "test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked",
    "test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[verify_failed]",
    "test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume]",
    "test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_blocked]",
    "test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_failed]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[input]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[resume_auth]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[spent]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[race]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[finish]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[assembly_changed]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[assembly_refused]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[bound_changed]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[package_refused]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[raised]",
    "test_the_finish_plant_fires_on_every_finish_seal_state_and_the_sited_ones_do_not",
)
EXPECTED_35 = frozenset(CM + name for name in EXPECTED_35_IDS)

HEADER = (
    "# 65-CRASH-MATRIX-35: the existing nodes the D65-02 stop changed, generated by "
    "65-04-compare.py from the C65-S1 TARGETED run against 65-WREG-BASELINE.txt (R65-01); "
    "rules on nothing"
)


def _class65() -> dict:
    namespace: dict = {"__name__": "class65", "__file__": str(CLASS65)}
    source = CLASS65.read_bytes().decode("utf-8")
    exec(compile(source, str(CLASS65), "exec"), namespace)  # noqa: S102 -- CLASS65's parsers
    return namespace


def _targeted_files() -> frozenset[str]:
    globbed = sorted(p.as_posix() for p in Path("tests").glob("test_run_service_*.py"))
    return frozenset(globbed) | frozenset(TARGETED_NAMED)


def main(argv: list[str]) -> int:
    expect35 = False
    new_names: list[str] = []
    paths: list[str] = []
    k = 0
    while k < len(argv):
        if argv[k] == "--expect35":
            expect35 = True
        elif argv[k] == "--new":
            k += 1
            while k < len(argv) and argv[k].startswith("test_"):
                new_names.append(argv[k])
                k += 1
            continue
        else:
            paths.append(argv[k])
        k += 1
    if len(paths) != 1 or (expect35 and new_names) or (not expect35 and not new_names):
        print("USAGE: --expect35 <out> | --new <name> ... <out>")
        return 2
    c = _class65()
    assert len(EXPECTED_35) == 35, len(EXPECTED_35)
    base = c["parse_baseline"](BASE65.read_bytes().decode("utf-8"))
    if base["problems"]:
        print(f"BASE65_PROBLEMS {base['problems'][:3]}")
        return 1
    files = _targeted_files()
    print(f"TARGETED_FILES {len(files)}")
    base_nodes = {n: o for n, o in base["nodes"].items() if c["file_of"](n) in files}
    run = c["parse_output"](Path(paths[0]).read_bytes().decode("utf-8"))
    print(f"RUN_SUMMARY {run['summary']}")
    if run["summary"] is None or not c["counts_agree"](run) or run["timeout"]:
        print("RUN_UNREADABLE")
        return 1
    now = run["nodes"]
    outside = sorted(n for n in now if c["file_of"](n) not in files)
    if outside:
        print(f"RUN_NODES_OUTSIDE_TARGETED {outside[:3]}")
        return 1
    changed = sorted(n for n in now if n in base_nodes and now[n] != base_nodes[n])
    new = sorted(n for n in now if n not in base_nodes)
    gone = sorted(n for n in base_nodes if n not in now)
    print(f"BASE_NODES {len(base_nodes)} RUN_NODES {len(now)}")
    for n in changed:
        print(f"CHANGED {n} {base_nodes[n]} -> {now[n]}")
    for n in new:
        print(f"NEW {n} {now[n]}")
    for n in gone:
        print(f"GONE {n} {base_nodes[n]}")
    print(f"COUNTS CHANGED {len(changed)} NEW {len(new)} GONE {len(gone)}")
    if expect35:
        wanted_new = {PIN + name for name in NEW_NAMES}
        ok = (
            set(changed) == EXPECTED_35
            and all((base_nodes[n], now[n]) == ("PASSED", "FAILED") for n in changed)
            and set(new) == wanted_new
            and all(now[n] == "PASSED" for n in new)
            and not gone
        )
        if not ok:
            print(f"EXTRA {sorted(set(changed) - EXPECTED_35)}")
            print(f"MISSING {sorted(EXPECTED_35 - set(changed))}")
            print("NODES_DIFFER")
            return 1
        lines = [HEADER] + [f"CHANGED {n} PASSED -> FAILED" for n in sorted(changed)]
        EV65_N.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
        print(f"WROTE {EV65_N.as_posix()} {len(changed)}")
        print("NODES_EQUAL")
        return 0
    wanted_new = {PIN + name for name in new_names}
    ok = (
        not changed
        and not gone
        and set(new) == wanted_new
        and all(now[n] == "PASSED" for n in new)
    )
    if not ok:
        print("COMPARE_DIFFERS")
        return 1
    print("COMPARE_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## Self-Check: PASSED

- **Commits.** Both plan commits exist on HEAD: `77ef5316e9` and `fa08296818`.
- **Files.** The modified files are committed. This SUMMARY is the only new file.
- **Recorded state.** This self-check confirms that the recorded facts are present. It does not claim the literal `COMPARE_OK`.
