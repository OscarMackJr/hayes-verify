# DEMO-1B W1 pre-registered prediction

**Registered:** 2026-09-27
**Measured:** 2026-09-27

This is the pre-registered prediction of the one DEMO-1B run against
`https://github.com/oscarmackjr-twg/RiskMVP` at `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, at EMS
pin `62a8955dc28d9458cd1167fad314926e057c31fc`, committed before any transport code exists (DIAG-03,
D28-09). The machine-readable record is `docs/demo1b/DEMO_1B_W1_PREDICTION.json`, sha256
`33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`.

## Per-control prediction

Position N is the Nth of the nine sequential checks in `_entry_refusal`
(`src/hayes_verify/demo1a_applicability_resolution.py`), counted only after `_document_refusal` and
the entry-presence check have passed.

| Control ID | Predicted outcome | Refusal code | Refusal position | Refusing check | Condition codes |
|---|---|---|---|---|---|
| EMS-CTRL-009 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-010 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-011 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-012 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-013 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-014 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-015 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-017 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-018 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-019 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-020 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-021 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-022 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-030 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-033 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-039 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-042 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-052 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-062 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-075 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |
| EMS-CTRL-079 | UNSUPPORTED | EMS_NOT_APPLICABLE_RULE_ABSENT | 4 | `src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal` | APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED |

## Run-level prediction

The predicted `per_state_counts` is UNSUPPORTED 21, with every other state (AUTHORITY_GAP, FAIL,
HUMAN_REVIEW_REQUIRED, NOT_APPLICABLE, PASS) at 0. The predicted `run_status` is
NO_CONTROL_RESOLVED and the predicted `exit_code` is 0, together, never one without the other:
exit_code 0 and a sealed package occur together with run_status NO_CONTROL_RESOLVED; neither is
evidence that any control resolved, and a green pipeline is not acceptance. A mismatch at Phase 32
is a divergence to report, never something to explain away.

## What would falsify it

1. Any control's outcome is other than UNSUPPORTED.
2. Any control's refusal code is other than EMS_NOT_APPLICABLE_RULE_ABSENT, or its condition codes
   differ from the three predicted.
3. per_state_counts is other than UNSUPPORTED 21 with every other state 0.
4. run_status is other than NO_CONTROL_RESOLVED, or the exit code is other than 0.
5. An acquisition read error (403, 404, rate limit, truncated or paginated-away listing) produces a
   governed stop instead of a sealed package.
6. Applicability is resolved at an EMS commit other than ems_pin, or against a profile whose
   document_sha256 differs from approved_profile.document_sha256.
7. The run's control set differs from the 21 control ids named here.

## Never edited

This record is never edited. A changed prediction is a new, separately committed record (D28-10).
A mismatch at Phase 32 is a divergence to report, never something to explain away.
