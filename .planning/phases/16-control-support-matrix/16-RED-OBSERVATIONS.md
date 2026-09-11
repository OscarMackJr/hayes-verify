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
