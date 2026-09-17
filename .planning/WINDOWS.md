---
schema_version: 1
open_count: 1
waived_count: 1
fixed_count: 1
total_count: 3
last_updated: 2026-09-17T22:38:55.254Z
---

# Broken Windows Ledger

> Cross-phase defect register. With `workflow.windows_enforce` enabled, `/gsd-ship` blocks while `open_count > 0`.
> Waive with `gsd-tools windows waive <id> "<reason>"` (reason required).
> Mark fixed with `gsd-tools windows fixed <id>`.

| id | phase | kind | file | line | description | status | reason | recorded_at | resolved_at |
|----|-------|------|------|------|-------------|--------|--------|-------------|-------------|
| 1 | 19 | unmet-truth | .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md |  | Plan 19-08 Task 2 SS C: raw v2.1-minus-live node-ID missing set is 1, not empty (the must_haves-stated criterion) -- test_aa4_evidence_contract.py::test_schema_path_outside_the_frozen_bundle_is_refused's third parametrize case embeds the test module's own extraction-directory __file__ path as a parameter value, which differs between the v2.1 archive scratch dir and the live repo root; the function itself survives (confirmed by the ast-level survival_failures, which drops the [param] suffix). Recorded as a finding per the plan's own non-absorption instruction, not fixed or excepted. | waived | Developer adequacy ruling 2026-09-15 at the DEMO-0 review gate, selected verbatim 'Pass: it survives (Recommended)': the raw v2.1-minus-live node-ID difference of 1 is a path embedded in a parametrize ID at tests/test_aa4_evidence_contract.py:551; the function and all three cases survive. Record: .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CHECKPOINT-DEMO0-REVIEW.md | 2026-09-14T23:51:08.357Z | 2026-09-15T04:02:12.892Z |
| 2 | 21 | deviation | src/hayes_verify/demo1a_reconciliation.py |  | test_lint_line_length_regression.py carve-out pin drift (unrelated to 21-01's own files); see deferred-items.md | open |  | 2026-09-17T15:00:45.291Z |  |
| 3 | 21 | deviation | tests/test_demo1a_adoption_manifest.py |  | test_an_adoption_of_a_source_not_classified_reusable_is_refused[None] failed inside the plan-end full tests/test_demo1a_*.py sweep (1 failed, 619 passed) but passes clean in isolation (35 passed); order-dependent, unrelated to plan 21-09's own two files; see deferred-items.md | fixed |  | 2026-09-17T22:20:29.626Z | 2026-09-17T22:38:55.254Z |

````json
[
  {
    "id": 1,
    "kind": "unmet-truth",
    "phase": "19",
    "file": ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md",
    "line": null,
    "description": "Plan 19-08 Task 2 SS C: raw v2.1-minus-live node-ID missing set is 1, not empty (the must_haves-stated criterion) -- test_aa4_evidence_contract.py::test_schema_path_outside_the_frozen_bundle_is_refused's third parametrize case embeds the test module's own extraction-directory __file__ path as a parameter value, which differs between the v2.1 archive scratch dir and the live repo root; the function itself survives (confirmed by the ast-level survival_failures, which drops the [param] suffix). Recorded as a finding per the plan's own non-absorption instruction, not fixed or excepted.",
    "status": "waived",
    "reason": "Developer adequacy ruling 2026-09-15 at the DEMO-0 review gate, selected verbatim 'Pass: it survives (Recommended)': the raw v2.1-minus-live node-ID difference of 1 is a path embedded in a parametrize ID at tests/test_aa4_evidence_contract.py:551; the function and all three cases survive. Record: .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CHECKPOINT-DEMO0-REVIEW.md",
    "recorded_at": "2026-09-14T23:51:08.357Z",
    "resolved_at": "2026-09-15T04:02:12.892Z",
    "milestone": "v3.0"
  },
  {
    "id": 2,
    "kind": "deviation",
    "phase": "21",
    "file": "src/hayes_verify/demo1a_reconciliation.py",
    "line": null,
    "description": "test_lint_line_length_regression.py carve-out pin drift (unrelated to 21-01's own files); see deferred-items.md",
    "status": "open",
    "reason": "",
    "recorded_at": "2026-09-17T15:00:45.291Z",
    "resolved_at": null,
    "milestone": "v4.0"
  },
  {
    "id": 3,
    "kind": "deviation",
    "phase": "21",
    "file": "tests/test_demo1a_adoption_manifest.py",
    "line": null,
    "description": "test_an_adoption_of_a_source_not_classified_reusable_is_refused[None] failed inside the plan-end full tests/test_demo1a_*.py sweep (1 failed, 619 passed) but passes clean in isolation (35 passed); order-dependent, unrelated to plan 21-09's own two files; see deferred-items.md",
    "status": "fixed",
    "reason": "",
    "recorded_at": "2026-09-17T22:20:29.626Z",
    "resolved_at": "2026-09-17T22:38:55.254Z",
    "milestone": "v4.0"
  }
]
````
