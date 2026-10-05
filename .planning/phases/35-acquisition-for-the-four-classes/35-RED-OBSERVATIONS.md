# Phase 35 RED observations (append-only)

## 35-01 Task 1

Check: `evidence_authority_disclosure` computes the agreement from its four inputs (T-35-03).
Disarm: in `src/hayes_verify/demo2_supplied_artifact_seam.py` the line
`"evidence_authority_agreement": AGREE if agree else DISAGREE,` was changed to always answer `AGREE`.

- Backup sha256 before the disarm (scratchpad copy equal to the file):
  `d418ce7279ad6abe71ccd0bd8a258c81597b2d0dd6eb793cbfee610e4624a741`

RED, node
`tests/test_demo2_supplied_artifact_seam.py::test_the_authority_disclosure_reports_disagree_for_differing_values`:

```
>           assert disclosure["evidence_authority_agreement"] == "DISAGREE", variant
E           AssertionError: {'catalog_evidence_authority': 'Alpha evidence', 'catalog_scope': 'ORGANIZATION', 'premise_codes': ('PREMISE_X',), 'scope_registry_evidence_authority': 'Beta evidence', ...}
E           assert 'AGREE' == 'DISAGREE'
FAILED tests/test_demo2_supplied_artifact_seam.py::test_the_authority_disclosure_reports_disagree_for_differing_values
1 failed in 0.38s
```

Restore: file copied back from the backup; sha256 after restore
`d418ce7279ad6abe71ccd0bd8a258c81597b2d0dd6eb793cbfee610e4624a741` (equal).

GREEN, same node plus the whole file: `65 passed in 0.32s` (the node id was listed alongside the
file, so one test ran twice; the file alone is 64 tests, `64 passed in 0.43s`).

## 35-01 Task 2

Check: `observation_binding_problems` detects an observation that does not bind its record (T-35-08).
Disarm: in `src/hayes_verify/demo2_evidence_acquisition.py` a `return []` was inserted as the first
statement of `observation_binding_problems`.

- sha256 of the module before the disarm (scratchpad backup equal to the file):
  `3c3576f6230b165ef07ece45bc7e08c395920bed4ee8f539c0c223fb5379726d`

RED, node
`tests/test_demo2_evidence_acquisition.py::test_every_kept_record_has_a_digest_bound_observation_reference`:

```
>       assert acquisition.observation_binding_problems(tampered) != []
E       AssertionError: assert [] != []
FAILED tests/test_demo2_evidence_acquisition.py::test_every_kept_record_has_a_digest_bound_observation_reference
1 failed in 0.55s
```

Restore: file copied back from the backup; sha256 after restore
`3c3576f6230b165ef07ece45bc7e08c395920bed4ee8f539c0c223fb5379726d` (equal).

GREEN, `tests/test_demo2_evidence_acquisition.py`: `49 passed in 0.53s`. Both test files together:
`113 passed in 1.06s`.
