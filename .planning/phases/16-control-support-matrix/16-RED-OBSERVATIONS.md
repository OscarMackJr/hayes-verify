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
