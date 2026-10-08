# DEMO-3 Expected Counts After The Criteria Ruling

These figures are an expectation pre-registered after the D36-01 criteria ruling and before Phase 37, computed by the derivation from the frozen design record transformed by the ruled-criteria record, the DESIGN-03 ruling and real EMS applicability at the confirmed pin. They are not a measurement.

## Bound inputs

- design record: 275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60
- design ruling record: b18c3250c5ed63e061e198d4914c62478d94b2f667302e2227e99bf5f1ca54e9
- design ruling commit: 01bd6f1720c168d2c11f70d1167d8592062ff710
- criteria record: 91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6
- criteria ruling commit: 268fca792c965df699d1f0ba7608faec8b421757
- Phase 34 counts record: ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e
- EMS pin: 62a8955dc28d9458cd1167fad314926e057c31fc
- authority blob: 26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b

## Transform

Each asked control whose ruled criterion is available loses the criteria-source dependency; each other asked control carries the code the evaluators emit, and EMS-CTRL-033 carries its ruled by-design reason.

## Counts

- fixture_evaluable: 16 of 21 (complement 5)
- live_reachable: 0 of 21 (complement 21)

## Per control

| control | fixture_evaluable | reason | live_reachable | reason |
|---|---|---|---|---|
| EMS-CTRL-009 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-010 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-011 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-012 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-013 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-014 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-015 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-017 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-018 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-019 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-020 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-021 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-022 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-030 | false | OWNER_ISSUED_RECORD_ONLY | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-033 | false | CTRL_033_UNSUPPORTED_BY_DESIGN_RULED | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-039 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-042 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-052 | false | OWNER_ISSUED_RECORD_ONLY | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-062 | false | SHAPE_UNKNOWN | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-075 | false | EMS_ISSUED_RECORD_ONLY | false | EMS_NOT_APPLICABLE_RULE_ABSENT |
| EMS-CTRL-079 | true | FIXTURE_EVALUABLE_UNDER_RULING | false | EMS_NOT_APPLICABLE_RULE_ABSENT |

## Fixture-evaluable reason counts

| reason | count |
|---|---|
| CTRL_033_UNSUPPORTED_BY_DESIGN_RULED | 1 |
| EMS_ISSUED_RECORD_ONLY | 1 |
| FIXTURE_EVALUABLE_UNDER_RULING | 16 |
| OWNER_ISSUED_RECORD_ONLY | 2 |
| SHAPE_UNKNOWN | 1 |

## Live-reachable reason counts

| reason | count |
|---|---|
| EMS_NOT_APPLICABLE_RULE_ABSENT | 21 |

## Open items

none

Phase 37 compares its measured matrix against both this record and the unchanged docs/demo3/EXPECTED_COUNTS.json.
