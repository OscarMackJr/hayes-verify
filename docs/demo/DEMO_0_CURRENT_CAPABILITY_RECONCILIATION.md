<!-- generated:begin -->
# DEMO-0 Current Authority and Supported-Control Reconciliation
<!-- generated:end -->

<!-- generated:begin -->
## 1. Repository Identities

- hayes_verify_commit: **"e45b3510115ca230e2fd93cff9d3c0630692cc96"** (source: `generated/demo/demo_0_summary.json#/hayes_verify_commit`)
- ems_commit: **"62a8955dc28d9458cd1167fad314926e057c31fc"** (source: `generated/demo/demo_0_summary.json#/ems_commit`)
<!-- generated:end -->

<!-- generated:begin -->
## 2. Authority Sources

- authority_record_path: **"generated/demo/demo_0_authority_record.json"** (source: `generated/demo/demo_0_control_support_matrix.json#/authority_record_path`)
<!-- generated:end -->

<!-- generated:begin -->
## 3. Current Architecture

No generated claim in this plan; extended by plan `19-05`.
<!-- generated:end -->

<!-- narrative:begin current-architecture -->
The current execution path routes every control request through a generic, control-agnostic evaluation layer rather than through control-specific evaluator-registry bindings. Repository evidence collection is scoped to a small, fixed set of candidate paths rather than a full traversal of the target repository, and control applicability is decided from a caller-supplied field rather than verified against governing authority. Each of these shortfalls is recorded in the generic-CLI reconciliation output this report cites, with the exact evidence behind each claim.
<!-- narrative:end current-architecture -->

<!-- generated:begin -->
## 4. 80-control Reconciliation Summary

- DISCOVERED_CONTROL_COUNT: **80** (source: `generated/demo/demo_0_control_support_matrix.json#/validation/DISCOVERED_CONTROL_COUNT`)
<!-- generated:end -->

<!-- generated:begin -->
## 5. Machine-ready/demo-eligible Controls

- machine_ready_count: **0** (source: `generated/demo/demo_0_summary.json#/machine_ready_count`)
- demo_eligible_count: **0** (source: `generated/demo/demo_0_summary.json#/demo_eligible_count`)
<!-- generated:end -->

<!-- generated:begin -->
## 6. Partial/unsupported Controls

- UNSUPPORTED: **41** (source: `generated/demo/demo_0_control_support_matrix.json#/derived_counts/machine_support_state_counts/UNSUPPORTED`)
- AUTHORITY_GAP: **35** (source: `generated/demo/demo_0_control_support_matrix.json#/derived_counts/machine_support_state_counts/AUTHORITY_GAP`)
<!-- generated:end -->

<!-- generated:begin -->
## 7. Human-review Controls

- human_review_control_ids: **["EMS-CTRL-001", "EMS-CTRL-007", "EMS-CTRL-024", "EMS-CTRL-051", "EMS-CTRL-054"]** (source: `generated/demo/demo_0_summary.json#/human_review_control_ids`)
<!-- generated:end -->

<!-- generated:begin -->
## 8. Runtime Evidence Requirements

No generated claim in this plan; extended by plan `19-05`.
<!-- generated:end -->

<!-- generated:begin -->
## 9. Generic CLI Suitability

- generic_cli_demo_ready: **false** (source: `generated/demo/demo_0_summary.json#/generic_cli_demo_ready`)
<!-- generated:end -->

<!-- generated:begin -->
## 10. AA4 Reuse Analysis

- component_count: **14** (source: `generated/demo/demo_0_component_reuse_matrix.json#/component_count`)
<!-- generated:end -->

<!-- generated:begin -->
## 11. Runtime Gap Status

- gap_count: **3** (source: `generated/demo/demo_0_runtime_gap_matrix.json#/gap_count`)
<!-- generated:end -->

<!-- generated:begin -->
## 12. External-target Criteria

- external_target_class: **"BLOCKED"** (source: `generated/demo/demo_0_summary.json#/external_target_class`)
<!-- generated:end -->

<!-- generated:begin -->
## 13. Recommended Demo Control Profile

- demo_eligible_control_ids: **[]** (source: `generated/demo/demo_0_summary.json#/demo_eligible_control_ids`)
<!-- generated:end -->

<!-- narrative:begin recommended-demo-control-profile -->
No control is named, ranked, or shortlisted here. The recommended demo control profile is derived entirely from the control support matrix cited in the generated section above, which is the authoritative source for this reconciliation's eligibility findings. Any future control selection must be drawn from that matrix's own eligible set, never from prose in this narrative block.
<!-- narrative:end recommended-demo-control-profile -->

<!-- generated:begin -->
## 14. Blockers

- DEMO_0_STATUS: **"BLOCKED"** (source: `generated/demo/demo_0_summary.json#/DEMO_0_STATUS`)
- BLOCKING_REASON: **"LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED"** (source: `generated/demo/demo_0_summary.json#/BLOCKING_REASON`)
<!-- generated:end -->

<!-- generated:begin -->
## 15. Next Specifications

- NEXT_GATE: **"HUMAN_DEMO_0_RECONCILIATION_REVIEW"** (source: `generated/demo/demo_0_summary.json#/NEXT_GATE`)
- next_gate_record.gate_state: **"REACHED_NOT_PERFORMED"** (source: `generated/demo/demo_0_summary.json#/next_gate_record/gate_state`)
<!-- generated:end -->

<!-- narrative:begin next-specifications -->
The listed next specifications become actionable only after a human reviewer completes the reconciliation review this record reaches. This reconciliation deliberately stops at that gate: it prepares a recommendation for the reviewer's use, and it does not itself perform, complete, or record any outcome of that review.
<!-- narrative:end next-specifications -->
