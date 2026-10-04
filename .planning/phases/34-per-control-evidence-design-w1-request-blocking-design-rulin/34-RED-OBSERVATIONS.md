# Phase 34 RED observations

Append-only, LF only. Each RED and its GREEN are recorded as observed. No value from any source,
no credential-shaped text and no developer ruling is held here.

## 34-01 Task 2

N0 (`git status --porcelain | wc -l` at the start of the plan): 265. HEAD at start:
b55ca307f00e96432d2b7f62983cc07390e1c58c.

S2: `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` (under this repository).

Sealed package present: `package_is_absent(SEALED_RUN_DIRECTORY)` printed `False`.

Each RED selects one node id of `tests/test_demo3_field_measurement.py`. Disarm uses a backup in the
session scratchpad; sha256 is recorded before and compared after restore.

### RED 1: test_committed_measurement_equals_rebuild_from_committed_sources

Disarm: one `"count": 1,` in `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` changed to `"count": 2,`.
sha256 before `10263d20470bb605ff02afb7d3bd43efbb6d6e0ee907222ebcdb4ed8df36b9fd`, mutated
`89073f1e88f05237586bd2f91bd82bc404a5823738e5d07bffc0484074158ff6`.

    tests\test_demo3_field_measurement.py:89: AssertionError
    FAILED tests/test_demo3_field_measurement.py::test_committed_measurement_equals_rebuild_from_committed_sources
    1 failed in 2.45s

Failure reason: the committed bytes differ from the rebuild at the changed count (`At index 2090
diff: b'2' != b'1'`). Restored: sha256 after equals the backup's
(`10263d20470bb605ff02afb7d3bd43efbb6d6e0ee907222ebcdb4ed8df36b9fd`).

### RED 2: test_no_real_exemplar_list_is_exactly_the_pinned_set

Disarm: the fourth `no_real_exemplar` entry removed from the committed JSON (canonical rewrite).
Mutated sha256 `52a4f5b240424aaa9c01f7954826f499cbbc1bc0788d5632cb31b607a0b6b390`.

    tests\test_demo3_field_measurement.py:149: AssertionError
    FAILED tests/test_demo3_field_measurement.py::test_no_real_exemplar_list_is_exactly_the_pinned_set
    1 failed in 0.34s

Failure reason: the list differs from the pinned order at index 3
(`'UNSUPPORTED_REASON_NOTE_PROSE' != 'OBSERVATION_STATEMENT_PROSE'`). Restored: sha256 after equals
`10263d20470bb605ff02afb7d3bd43efbb6d6e0ee907222ebcdb4ed8df36b9fd`.

### RED 3: test_the_cap_check_fires_on_a_planted_31_character_cap

Disarm: the `maxLength` comparison in `cap_problems` (`tests/demo3_schema_checks.py`) replaced by
`False and ...`. sha256 before `485ecb5ba250c1b15b6519937dd6b371c231fc61c386897bd58dee8fbf9ca2d1`,
mutated `7fbe1b5b72509f13a66e95d3f65aa58b6f4c91f067768cb644e3622336b18d4f`.

    tests\test_demo3_field_measurement.py:169: AssertionError
    FAILED tests/test_demo3_field_measurement.py::test_the_cap_check_fires_on_a_planted_31_character_cap
    1 failed in 0.19s

Failure reason: with the comparison disarmed, the planted 31-character cap over a field measured
longer is no longer reported (`assert False where False = any(...)`). Restored: sha256 after equals
`485ecb5ba250c1b15b6519937dd6b371c231fc61c386897bd58dee8fbf9ca2d1`.

### RED 4: test_measurement_script_is_leak_scope_clean

Disarm: `print(document)` inserted as the first statement of `build_sealed_source_measurement` in
`tests/demo3_field_measurement.py`. sha256 before
`e5606185b3c7701e883498a4c2c853b699bd73bef0abd387370c019aa9d9a9c6`, mutated
`ea3bb9cb4c55e6bec8a15433cb4d83fab6647bc080836d569eba082067ada95e`.

    tests\test_demo3_field_measurement.py:108: AssertionError
    FAILED tests/test_demo3_field_measurement.py::test_measurement_script_is_leak_scope_clean
    1 failed in 0.21s

Failure reason: leak rule L1 reports `L1 line 216: print call in governed code`. Restored: sha256
after equals `e5606185b3c7701e883498a4c2c853b699bd73bef0abd387370c019aa9d9a9c6`. The same test also
carries its own planted `print(document)` control over a copy of the source, asserted non-empty.

### GREEN

After all four restores, `git diff --quiet -- tests/demo3_schema_checks.py
tests/demo3_field_measurement.py` exits 0 and the full new file reads:

    11 passed in 6.17s

Gates, run after the new file (each one process at a time):

    tests/test_suite_shard_partition.py: 11 passed in 0.98s
    tests/test_aa4_suite_credential_sweep.py: 29 passed in 12.29s
    tests/test_aa4_run_record_sink.py: 23 passed in 1.21s
