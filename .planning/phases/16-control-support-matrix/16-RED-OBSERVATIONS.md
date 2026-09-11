# Phase 16 -- RED Observations

This file collects RED-first evidence for tests in this phase that assert a behavior before the
code that satisfies it exists. Sections are appended in the order the underlying work happened;
earlier sections are historical record and are not edited by later ones.

## Deviation fix — 16-01 discovery token collision

**Context.** Plan 16-01's new module `src/hayes_verify/demo0_control_support_matrix.py` declared a
row field named `applicability_state`. Phase 15's `demo0_component_discovery.DECLARED_COMPONENTS`
already used the literal token `applicability_state` as component 3's (`onboarding/current-policy
applicability`) `source_token` signature, scoped to `src/hayes_verify/**/*.py` and excluding only
`orchestration.py` and `pilots/orchestration.py`. The new module's field name collided with that
signature, so live `discover_all_components` started reporting component 3 as `moved` to the new
module instead of `folded-into-sibling` to `src/hayes_verify/orchestration.py`, contradicting the
Phase 15 authority record (`generated/demo/demo_0_authority_record.json`
`component_inventory`). This is a Rule 1 bug in the phase's own work (16-01), fixed on the Phase 16
side without touching Phase 15 code, tests, or artifacts, per orchestrator decision.

**RED command, run before the rename** (test added to
`tests/test_demo0_control_support_matrix.py` first, then executed against the still-unrenamed
`applicability_state` field):

```
./.venv/Scripts/python.exe -m pytest -q "tests/test_demo0_control_support_matrix.py::test_matrix_module_does_not_perturb_phase_fifteen_component_discovery" --basetemp=.pytest-temp
```

**RED output, verbatim:**

```
F                                                                        [100%]
================================== FAILURES ===================================
____ test_matrix_module_does_not_perturb_phase_fifteen_component_discovery ____

    def test_matrix_module_does_not_perturb_phase_fifteen_component_discovery() -> None:
        ...
        live = demo0_component_discovery.discover_all_components(repository_root=REPO_ROOT)
        live_by_item = {c["spec_item"]: c for c in live["components"]}
        recorded_by_item = {
            c["spec_item"]: c for c in _authority_record_dict()["component_inventory"]
        }

        assert set(live_by_item) == set(recorded_by_item)
        for spec_item, recorded in recorded_by_item.items():
            live_component = live_by_item[spec_item]
>           assert live_component["status"] == recorded["status"], (
                spec_item,
                live_component["status"],
                recorded["status"],
            )
E           AssertionError: (3, 'moved', 'folded-into-sibling')
E           assert 'moved' == 'folded-into-sibling'
E
E             - folded-into-sibling
E             + moved

tests\test_demo0_control_support_matrix.py:513: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_control_support_matrix.py::test_matrix_module_does_not_perturb_phase_fifteen_component_discovery
1 failed in 0.64s
```

**Fix applied.** Renamed the field from `applicability_state` to `applicability_classification`
throughout `src/hayes_verify/demo0_control_support_matrix.py`,
`schemas/demo0_control_support_matrix.schema.json`, and regenerated
`generated/demo/demo_0_control_support_matrix.json` via
`./.venv/Scripts/python.exe -m hayes_verify.demo0_control_support_matrix`. Values are unchanged
(`APPLICABILITY_RESOLVABLE` / `APPLICABILITY_UNRESOLVED`). No other `DECLARED_COMPONENTS`
signature (token-, symbol-, filename-, schema-id- or content-based) matches anything in the new
module, its schema, or the generated artifact — checked individually against the module,
schema, and generated JSON before choosing the replacement name; see
`16-01-FIX-SUMMARY.md` for the enumerated check.

**GREEN command, run after the rename:**

```
./.venv/Scripts/python.exe -m pytest -q "tests/test_demo0_control_support_matrix.py::test_matrix_module_does_not_perturb_phase_fifteen_component_discovery" --basetemp=.pytest-temp
```

**GREEN output:** `1 passed` (see `16-01-FIX-SUMMARY.md` for the full verification run).

## Plan 16-03 Task 2 -- CTRL-03's two inversions, observed RED against their named defects first

**Why this record exists.** ROADMAP SC2 requires both CTRL-03 inversions -- an unsupported
evaluator can never reach MACHINE_READY, and a control with no evidence authority can never reach
`demo_eligible` -- to be "observed RED first" against their named defects before either killer is
trusted. Each inversion has two independent code-mutant adversaries (M16-03/M16-04 for the first,
M16-05/M16-06 for the second), so each killer is exercised against two different defects, not one.

**The adversary each killer defeats.**

- `test_machine_ready_inversion_unsupported_evaluator` (CTRL-03 inversion 1, D16-13) is the
  killer for M16-03 (`_evaluate_evaluator_condition` swapped to unconditionally return DEMONSTRATED
  `EVALUATOR_CONFIRMED`) and M16-04 (`select_machine_support_state` swapped to return
  `MACHINE_READY` whenever conditions 3, 4, 7, 8 and 9 are DEMONSTRATED, ignoring condition 5).
- `test_eligibility_inversion_no_evidence_authority` (CTRL-03 inversion 2) is the killer for
  M16-05 (`_evaluate_evidence_condition` swapped to unconditionally return DEMONSTRATED
  `EVIDENCE_AUTHORITY_AGREED`) and M16-06 (`derive_demo_eligible` swapped to ignore condition key
  `"3"` entirely).

**Step 1 -- collect-only, `-k machine_ready_inversion` (exactly one test selected):**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k machine_ready_inversion --collect-only --basetemp=.pytest-temp
```

Verbatim output:

```
tests/test_demo0_control_support_matrix_mutation_kills.py::test_machine_ready_inversion_unsupported_evaluator

1/7 tests collected (6 deselected) in 8.02s
```

**Step 2 -- collect-only, `-k eligibility_inversion` (exactly one test selected):**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k eligibility_inversion --collect-only --basetemp=.pytest-temp
```

Verbatim output:

```
tests/test_demo0_control_support_matrix_mutation_kills.py::test_eligibility_inversion_no_evidence_authority

1/7 tests collected (6 deselected) in 7.17s
```

**Step 3 -- `observe_red` for each of M16-03, M16-04, M16-05, M16-06, run individually, verbatim.**

`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_control_support_matrix_mutation_kills as k; k.observe_red('M16-03')"; echo "EXIT=$?"`

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 546, in observe_red
    killer()
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 280, in test_machine_ready_inversion_unsupported_evaluator
    assert unsupported_row["machine_support_state"] == m.UNSUPPORTED, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: EMS-CTRL-001: an unsupported evaluator reached machine_support_state=MACHINE_READY, expected UNSUPPORTED (never MACHINE_READY)
EXIT=1
```

`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_control_support_matrix_mutation_kills as k; k.observe_red('M16-04')"; echo "EXIT=$?"`

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 546, in observe_red
    killer()
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 280, in test_machine_ready_inversion_unsupported_evaluator
    assert unsupported_row["machine_support_state"] == m.UNSUPPORTED, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: EMS-CTRL-001: an unsupported evaluator reached machine_support_state=MACHINE_READY, expected UNSUPPORTED (never MACHINE_READY)
EXIT=1
```

`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_control_support_matrix_mutation_kills as k; k.observe_red('M16-05')"; echo "EXIT=$?"`

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 546, in observe_red
    killer()
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 345, in test_eligibility_inversion_no_evidence_authority
    _assert_ineligible_condition_three(control_id, no_authority)
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 312, in _assert_ineligible_condition_three
    assert row["demo_eligible"] is False, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: EMS-CTRL-001: demo_eligible was True (expected False) with condition 3 status DEMONSTRATED
EXIT=1
```

`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_control_support_matrix_mutation_kills as k; k.observe_red('M16-06')"; echo "EXIT=$?"`

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 546, in observe_red
    killer()
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 345, in test_eligibility_inversion_no_evidence_authority
    _assert_ineligible_condition_three(control_id, no_authority)
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 312, in _assert_ineligible_condition_three
    assert row["demo_eligible"] is False, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: EMS-CTRL-001: demo_eligible was True (expected False) with condition 3 status NOT_DEMONSTRATED
EXIT=1
```

All four `EXIT=1`, all four tracebacks carry a genuine `AssertionError` -- RED observed against each
of the four named defects before either killer was trusted.

**Step 4 -- the unmutated killers, run through the runner (both pass):**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k "machine_ready_inversion or eligibility_inversion" --basetemp=.pytest-temp
```

Verbatim output:

```
..                                                                       [100%]
2 passed, 5 deselected in 7.03s
```

**Not edited after capture.** Every command and output above is pasted verbatim from the run that
produced it, per the 15-RED-OBSERVATIONS convention this file's own opening paragraph follows.

## Plan 16-04 Task 2 -- D16-04 candidate isolation

**Why this record exists.** D16-04 requires `test_candidate_isolation_holds` (T-16-20) to be
observed RED against two independent leak defects before it is trusted: M16-07 (a defect inside
`_attach_candidate_classification` that overwrites a published field with the candidate row's own
value) and M16-08 (a defect inside `compute_derived_counts` that lets a row's own
`candidate_classification.candidate_demo_eligible` leak into a published count). Both mutants are
killed by the same control, `test_candidate_isolation_holds`
(`tests/test_demo0_control_support_matrix.py`), imported by basename into
`tests/test_demo0_control_support_matrix_mutation_kills.py`.

**Step 1 -- collect-only, `-k candidate_isolation` (exactly one test selected):**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k candidate_isolation --collect-only --basetemp=.pytest-temp
```

Verbatim output:

```
tests/test_demo0_control_support_matrix.py::test_candidate_isolation_holds

1/36 tests collected (35 deselected) in 0.16s
```

**Step 2 -- `observe_red` for each of M16-07 and M16-08, run individually, verbatim.**

`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_control_support_matrix_mutation_kills as k; k.observe_red('M16-07')"; echo "EXIT=$?"`

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 613, in observe_red
    killer()
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix.py", line 1145, in test_candidate_isolation_holds
    assert row_a[key] == row_b[key], (
           ^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: published field machine_support_state of EMS-CTRL-001 changed with candidate inputs
EXIT=1
```

`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_control_support_matrix_mutation_kills as k; k.observe_red('M16-08')"; echo "EXIT=$?"`

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix_mutation_kills.py", line 613, in observe_red
    killer()
  File "C:\temp\standars\hayes-verify\tests\test_demo0_control_support_matrix.py", line 1160, in test_candidate_isolation_holds
    assert recomputed_published_counts == matrix_b["derived_counts"], (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: published field derived_counts changed with candidate inputs -- recomputed={'demo_eligible_count': 80, 'machine_ready_count': 0, 'machine_support_state_counts': {'AUTHORITY_GAP': 35, 'UNSUPPORTED': 41, 'EVALUATOR_GAP': 0, 'COLLECTOR_GAP': 0, 'RUNTIME_ROUTE_GAP': 0, 'DETECTOR_QUALITY_GAP': 0, 'HUMAN_REVIEW_REQUIRED': 4, 'PARTIAL': 0, 'MACHINE_READY': 0}, 'demo_eligible_control_ids': ['EMS-CTRL-001', 'EMS-CTRL-002', 'EMS-CTRL-003', 'EMS-CTRL-004', 'EMS-CTRL-005', 'EMS-CTRL-006', 'EMS-CTRL-007', 'EMS-CTRL-008', 'EMS-CTRL-009', 'EMS-CTRL-010', 'EMS-CTRL-011', 'EMS-CTRL-012', 'EMS-CTRL-013', 'EMS-CTRL-014', 'EMS-CTRL-015', 'EMS-CTRL-016', 'EMS-CTRL-017', 'EMS-CTRL-018', 'EMS-CTRL-019', 'EMS-CTRL-020', 'EMS-CTRL-021', 'EMS-CTRL-022', 'EMS-CTRL-023', 'EMS-CTRL-024', 'EMS-CTRL-025', 'EMS-CTRL-026', 'EMS-CTRL-027', 'EMS-CTRL-028', 'EMS-CTRL-029', 'EMS-CTRL-030', 'EMS-CTRL-031', 'EMS-CTRL-032', 'EMS-CTRL-033', 'EMS-CTRL-034', 'EMS-CTRL-035', 'EMS-CTRL-036', 'EMS-CTRL-037', 'EMS-CTRL-038', 'EMS-CTRL-039', 'EMS-CTRL-040', 'EMS-CTRL-041', 'EMS-CTRL-042', 'EMS-CTRL-043', 'EMS-CTRL-044', 'EMS-CTRL-045', 'EMS-CTRL-046', 'EMS-CTRL-047', 'EMS-CTRL-048', 'EMS-CTRL-049', 'EMS-CTRL-050', 'EMS-CTRL-051', 'EMS-CTRL-052', 'EMS-CTRL-053', 'EMS-CTRL-054', 'EMS-CTRL-055', 'EMS-CTRL-056', 'EMS-CTRL-057', 'EMS-CTRL-058', 'EMS-CTRL-059', 'EMS-CTRL-060', 'EMS-CTRL-061', 'EMS-CTRL-062', 'EMS-CTRL-063', 'EMS-CTRL-064', 'EMS-CTRL-065', 'EMS-CTRL-066', 'EMS-CTRL-067', 'EMS-CTRL-068', 'EMS-CTRL-069', 'EMS-CTRL-070', 'EMS-CTRL-071', 'EMS-CTRL-072', 'EMS-CTRL-073', 'EMS-CTRL-074', 'EMS-CTRL-075', 'EMS-CTRL-076', 'EMS-CTRL-077', 'EMS-CTRL-078', 'EMS-CTRL-079', 'EMS-CTRL-080']} stored={'demo_eligible_count': 0, 'machine_ready_count': 0, 'machine_support_state_counts': {'AUTHORITY_GAP': 35, 'UNSUPPORTED': 41, 'EVALUATOR_GAP': 0, 'COLLECTOR_GAP': 0, 'RUNTIME_ROUTE_GAP': 0, 'DETECTOR_QUALITY_GAP': 0, 'HUMAN_REVIEW_REQUIRED': 4, 'PARTIAL': 0, 'MACHINE_READY': 0}, 'demo_eligible_control_ids': []}
EXIT=1
```

Both `EXIT=1`, both tracebacks carry a genuine `AssertionError` whose message contains `published
field` -- RED observed against each of the two named defects before the killer was trusted. Note
M16-07's failure fires on the very first mismatching row/key it walks (`machine_support_state` of
`EMS-CTRL-001`) -- the per-row loop stops at the first divergence, which is expected and does not
indicate the defect's `demo_eligible` overwrite goes unexercised (the same defect also overwrites
`demo_eligible`; the loop simply never reaches that key for this row because `machine_support_
state` iterates first in row-key insertion order and already fails).

**Step 3 -- the unmutated killer, run through the runner:**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k candidate_isolation --basetemp=.pytest-temp
```

Verbatim output:

```
.                                                                        [100%]
1 passed, 35 deselected in 29.92s
```

**Not edited after capture.** Every command and output above is pasted verbatim from the run that
produced it, per the 15-RED-OBSERVATIONS convention this file's own opening paragraph follows.

## Code-review fix — CR16-01

**Context.** `16-REVIEW.md` CR16-01: `_load_test_evidence` (unlike every sibling per-mode loader --
`_load_registry_source`, `_load_evaluator_code`, `_load_rules_files`) took no `mode` parameter and
always called the strict, published-only `eligibility_authority_admission` gate, so conditions 7-10
could never be admitted by a real untracked candidate test module even under
`CANDIDATE_SHADOW_MODE`, contradicting D16-04/D16-11.

A new test, `tests/test_demo0_control_support_matrix.py::
test_cr16_01_candidate_test_evidence_loader_honours_mode`, drives the real
`_load_test_evidence`/`_evaluate_test_evidence_condition` path -- never the favourable-input helper
`_make_candidate_maximally_favourable`, which bypasses `_load_test_evidence` entirely -- against a
synthetic scratch git repository built under pytest's own `tmp_path` (never the live tree's own
untracked `tests/test_github_security_monitoring_family.py`), so the assertion holds independent of
the live tree's own untracked test files.

**RED command, run before the fix:**

```
./.venv/Scripts/python.exe -m pytest -q "tests/test_demo0_control_support_matrix.py::test_cr16_01_candidate_test_evidence_loader_honours_mode" --basetemp=.pytest-temp
```

**RED output, verbatim:**

```
F                                                                        [100%]
================================== FAILURES ===================================
__________ test_cr16_01_candidate_test_evidence_loader_honours_mode ___________

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_cr16_01_candidate_test_ev0')

    def test_cr16_01_candidate_test_evidence_loader_honours_mode(tmp_path: Path) -> None:
        """CR16-01: every sibling per-mode loader (`_load_registry_source`, `_load_evaluator_code`,
        `_load_rules_files`) takes a `mode` parameter and routes admission through `_admission_info`.
        `_load_test_evidence` did not, so a genuinely untracked candidate test module could never be
        admitted for conditions 7-10 even in `CANDIDATE_SHADOW_MODE`, contradicting D16-04/D16-11.
    
        This drives the real `_load_test_evidence` and `_evaluate_test_evidence_condition` functions
        -- never `_make_candidate_maximally_favourable`, which bypasses `_load_test_evidence` entirely
        by hand-setting `test_evidence[...]["admitted"] = True` -- against a synthetic scratch git
        repository, so the assertion holds regardless of what the live tree's own untracked test files
        happen to be. Proves both directions: the untracked module IS admitted under
        `CANDIDATE_SHADOW_MODE`, and the identical module is still NOT admitted under
        `PUBLISHED_AUTHORITY_MODE` -- published eligibility must stay computed strictly from
        tracked/published authority (CTRL-05)."""
        root = _scratch_hayes_repository_for_test_evidence(tmp_path)
        family = "cr16_01_synthetic_family"
        module_path = root / "tests" / f"test_{family}.py"
        module_path.write_text(
            '"""Synthetic untracked candidate test module for CR16-01."""\n'
            f"from hayes_verify.evaluator_families import {family}\n\n\n"
            "def test_fails_closed_for_unregistered_control() -> None:\n"
            "    pass\n",
            encoding="utf-8",
        )
        # left untracked deliberately -- never `git add`ed -- so it classifies CANDIDATE
        # (SOURCE_UNTRACKED), never PUBLISHED.
    
>       candidate_evidence = m._load_test_evidence(
            hayes_repository_root=root, mode=m.CANDIDATE_SHADOW_MODE
        )
E       TypeError: _load_test_evidence() got an unexpected keyword argument 'mode'

tests\test_demo0_control_support_matrix.py:835: TypeError
=========================== short test summary info ===========================
FAILED tests/test_demo0_control_support_matrix.py::test_cr16_01_candidate_test_evidence_loader_honours_mode
1 failed in 1.10s
```

**Fix applied.** `_load_test_evidence` gained a `mode` parameter and now routes admission through
`_admission_info(classification, source_path=rel_path, mode=mode)`, the same call every sibling
loader already makes; `load_matrix_sources` passes `mode=mode` at its one call site. GREEN
confirmed by re-running the same command (see `16-REVIEW-FIX.md` for the GREEN output and the
before/after candidate-distribution measurement).

**Not edited after capture.** The RED output above is pasted verbatim from the run that produced
it, per this file's own opening paragraph.
