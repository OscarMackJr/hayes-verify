# DEMO-3 Expected Counts

These figures are an expectation pre-registered before Phase 36, computed by the derivation from the frozen design record, the ruling record and real EMS applicability at the confirmed pin. They are not a measurement.

## Bound inputs

- design record: 275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60
- ruling record: b18c3250c5ed63e061e198d4914c62478d94b2f667302e2227e99bf5f1ca54e9
- ruling commit: 01bd6f1720c168d2c11f70d1167d8592062ff710
- EMS pin: 62a8955dc28d9458cd1167fad314926e057c31fc
- authority blob: 26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b

## Counts

- fixture_evaluable: 0 of 21 (complement 21)
- live_reachable: 0 of 21 (complement 21)

## Per control

| control | fixture_evaluable | reason | live_reachable | reason |
|---|---|---|---|---|
| EMS-CTRL-009 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-010 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-011 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-012 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-013 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-014 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-015 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-017 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-018 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-019 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-020 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-021 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-022 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-030 | false | OWNER_ISSUED_RECORD_ONLY | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-033 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-039 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-042 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-052 | false | OWNER_ISSUED_RECORD_ONLY | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-062 | false | SHAPE_UNKNOWN | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-075 | false | EMS_ISSUED_RECORD_ONLY | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-079 | false | CRITERION_NOT_DEVELOPER_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |

## Fixture-evaluable reason counts

| reason | count |
|---|---|
| CRITERION_NOT_DEVELOPER_RULED | 17 |
| EMS_ISSUED_RECORD_ONLY | 1 |
| OWNER_ISSUED_RECORD_ONLY | 2 |
| SHAPE_UNKNOWN | 1 |

## Live-reachable reason counts

| reason | count |
|---|---|
| EMS_NOT_APPLICABLE_RULE_ABSENT | 21 |

## Ruled forks

| fork | value | moves a count |
|---|---|---|
| SEAM | ADMIT_TEST_ONLY_SEAM | true |
| CRITERIA_SOURCE | DEVELOPER_RULED_CRITERIA | true |
| NO_CRITERION_OUTCOME | EMIT_UNSUPPORTED_OUTCOME | false |
| VOCABULARY | SIX_TOKEN_CONTROL_OUTCOMES | true |
| PRESENCE_ONLY | PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW | true |
| EMS_ACQUISITION | SUPPLIED_DIGEST_BOUND_ARTIFACT | false |
| CTRL_033 | CTRL_033_UNSUPPORTED_BY_DESIGN | true |

A fork whose entry reads false governs Phase 35 or Phase 36 work and changes neither count in this phase.

## Open forks

none
