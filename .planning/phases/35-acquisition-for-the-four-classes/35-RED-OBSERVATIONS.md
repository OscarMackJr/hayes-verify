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

## 35-01 Task 3

Tripwire RED (both new modules on disk, `tests/test_demo1a_profile_boundaries.py` unedited), node
`tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`,
pre-registered as `assert len(outside) == 45` with 47:

```
>       assert len(outside) == 45
E       AssertionError: assert 47 == 45
FAILED tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set
1 failed in 0.65s
```

GREEN after the R35-P1 edit (landing commit 7ce67c2e2e), summary lines verbatim:

- `tests/test_demo1a_profile_boundaries.py`: `23 passed in 7.13s`
- `tests/test_suite_shard_partition.py`: `11 passed in 1.99s`
- `tests/test_demo3_w1_reach.py`: `5 passed in 84.81s (0:01:24)`
- `tests/test_lint_line_length_regression.py` (after the landing commit): `8 passed in 7.58s`
- S5 command after the landing commit: `EXIT=0`; porcelain count 265 equals N0.
- `git diff --numstat HEAD~1 HEAD -- tests/test_demo1a_profile_boundaries.py`: `9 2` (the two
  removed lines are the `== 45` assertion and the docstring closing line).

DEMO-0 run (`tests/test_demo0_*.py`, step 7): NOT COMPLETED. Two background launches were stopped
by the harness at its background time limit before pytest printed a final summary line. The second
launch (timeout argument 7200000 ms) was stopped after the progress line reached 90% and showed
two `F` marks, at about 83 to 84%; no failed node id was printed because `-rA` output appears only
at the end. This is a cut-off run (template rule 14): it is not a result, the S13 id comparison was
not performed, and the Phase 15 token check (T-35-12) is therefore unverified by this plan.

## 35-01 Task 3 step 7 (orchestrator rerun after the developer ruling)

Developer ruling, 2026-10-05, on the cut-off DEMO-0 run above: "Rerun with a 2 h timeout
(Recommended)". The orchestrator reran the exact step 7 command with no other test process
running (`ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0` before and after), started
17:38 EDT, as a background run with a 7200000 ms limit:

`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo0_*.py`

Final summary line, verbatim:

```
1119 passed in 3687.55s (1:01:27)
```

S13 id comparison: no `FAILED` or `ERROR` line in the output; failed ids = {} (empty), a subset
of the two S13 ids. Neither S13 id failed in this run. Phase 15 token check (T-35-12): no DEMO-0
discovery test failed with both demo2 modules present at HEAD 5ac769b3c7.
