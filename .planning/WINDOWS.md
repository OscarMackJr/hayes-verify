---
schema_version: 1
open_count: 1
waived_count: 0
fixed_count: 0
total_count: 1
last_updated: 2026-09-14T23:51:08.357Z
---

# Broken Windows Ledger

> Cross-phase defect register. With `workflow.windows_enforce` enabled, `/gsd-ship` blocks while `open_count > 0`.
> Waive with `gsd-tools windows waive <id> "<reason>"` (reason required).
> Mark fixed with `gsd-tools windows fixed <id>`.

| id | phase | kind | file | line | description | status | reason | recorded_at | resolved_at |
|----|-------|------|------|------|-------------|--------|--------|-------------|-------------|
| 1 | 19 | unmet-truth | .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md |  | Plan 19-08 Task 2 SS C: raw v2.1-minus-live node-ID missing set is 1, not empty (the must_haves-stated criterion) -- test_aa4_evidence_contract.py::test_schema_path_outside_the_frozen_bundle_is_refused's third parametrize case embeds the test module's own extraction-directory __file__ path as a parameter value, which differs between the v2.1 archive scratch dir and the live repo root; the function itself survives (confirmed by the ast-level survival_failures, which drops the [param] suffix). Recorded as a finding per the plan's own non-absorption instruction, not fixed or excepted. | open |  | 2026-09-14T23:51:08.357Z |  |

````json
[
  {
    "id": 1,
    "kind": "unmet-truth",
    "phase": "19",
    "file": ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md",
    "line": null,
    "description": "Plan 19-08 Task 2 SS C: raw v2.1-minus-live node-ID missing set is 1, not empty (the must_haves-stated criterion) -- test_aa4_evidence_contract.py::test_schema_path_outside_the_frozen_bundle_is_refused's third parametrize case embeds the test module's own extraction-directory __file__ path as a parameter value, which differs between the v2.1 archive scratch dir and the live repo root; the function itself survives (confirmed by the ast-level survival_failures, which drops the [param] suffix). Recorded as a finding per the plan's own non-absorption instruction, not fixed or excepted.",
    "status": "open",
    "reason": "",
    "recorded_at": "2026-09-14T23:51:08.357Z",
    "resolved_at": null,
    "milestone": "v3.0"
  }
]
````
