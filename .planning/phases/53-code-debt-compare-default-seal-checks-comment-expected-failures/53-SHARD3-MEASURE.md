# 53-SHARD3-MEASURE -- shard-3 re-measured after the D53-04 timeout raise

Written by the orchestrator from the run's own output. It rules on nothing. **The result differs from the
pre-registration; per plan 53-07 Task 1 the phase stops for the developer before Task 2. Nothing was re-run.**

- Date: 2026-11-17 (launched 15:08 local, background, in session)
- This repository's HEAD at launch: `7a5671a9762e39bd5f16395594d2b882432dd00b` (PLAN_BASE; porcelain 268 = N0)
- File list: `tests/suite_shards.json` shards[2], 49 paths; sha256 of the one-liner's saved output
  (`53-07-files.txt`): `bf17e8e97d6eb78973dcb3e11d4a01ce7ac6a37ce5fbbc6e27fb085e840e588d`
- Command exactly as run (`<FILES>` = the 49 paths of that list):

```
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$SCRATCH/53-shard-3.xml" -p tests.aa4_suite_netblock <FILES> > "$SCRATCH/53-shard-3.txt" 2>&1
```

- pytest exit code: 1

Final line, exactly as printed:

```
5 failed, 1187 passed in 2601.51s (0:43:21)
```

FAILED lines, exactly as printed:

```
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
```

- Output file sha256 (`53-shard-3.txt`): `c5a070b4ca616ed2435124918bdd9ad76fe1fc0c9878ed93bd8867b965d59633`
- The run ended normally (not killed); the mutation-harness kill rule does not apply.

## The extra failure, as printed

`test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` (#10) did not time out. It failed at
`tests\test_demo0_terminal_determinism.py:147` with an `AssertionError`: `strip_volatile_fields(summary_a) ==
strip_volatile_fields(summary_b)` was false. pytest's truncated diff names the differing item
`reconciliation_evidence` and shows `{'ems_commit': 'fcd9f7e6a33fe2e4...` in its hidden-lines region. Call durations as
printed: `673.21s call` (#10) and `292.00s call` (#11, `test_a_non_volatile_or_sibling_difference_between_builds_is_detected`,
PASSED). No interpretation is recorded here.

## Pre-registration (quoted from 53-07-PLAN.md) and comparison

> Pre-registered now: final line `4 failed, 1188 passed in <S>s (<h:mm:ss>)`; FAILED ids exactly
> `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`,
> `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`,
> `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`,
> `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`; S < 3600

Comparison: **differs:** 5 failed / 1187 passed instead of 4 / 1188; the extra FAILED id is #10
(`test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`). The four pre-registered ids all
failed as expected. Seconds 2601.51 < 3600 ceiling. The verify one-liner prints `MATCH False UNDER_CEILING False`; its
`UNDER_CEILING` is False only because it is conditional on `MATCH`.

For comparison: ceiling 3600 s; Phase 51 measured `6 failed, 1186 passed in 1358.29s (0:22:38)`.
