# Phase 55 -- RED and GREEN observations

Status: written by Phase 55 executors from tool output, copied verbatim. This ledger rules on nothing;
every ruling of the phase is the developer's and lives in its own record.

## 55-01 Task 1

D55-01 / T-50-98 / KROUTE-01. PLAN_BASE `b0be645bc6f0309add93785e17742d7015838c1f`, N0 268.

Pre-registered figures reproduced at PLAN_BASE: blob `db840b02bed00e42dce4fc5e424cf408165fbc64`
(3942 lines); `--collect-only` 127; floor probe `shard-6 recorded 1735 floor 1732 margin 3`.

RED (in memory, scratch `55-01-red-t5098.py`: the new function's body run with the module's
`namespace_binding_problems` replaced in memory by a stub returning `[]`; nothing written):

```
RED AssertionError: AssertionError('function variant not reported bound twice')
```

GREEN (the function appended after the last line of `tests/test_run_service_store_gates.py`):

```
tests/test_run_service_store_gates.py::test_a_store_side_global_or_nonlocal_namespace_binding_is_reported_bound_more_than_once
1 passed in 0.49s
```

Whole file:

```
128 passed in 37.72s
```

Ruff on the file: `All checks passed!`

## 55-01 Task 2

D55-02 / R53-01 / KGATE-02. Pre-registered figures reproduced at PLAN_BASE: blobs
`eb9a62051bf8a5cbfee2bcb29010fa39acc15ddd` (`scripts/suite_shard_tools.py`, 977 lines) and
`896aafe009a4a616d5d311c70e7135d15c1c9ecd` (`tests/test_suite_shard_six_tools.py`, 1619 lines);
`--collect-only` 42.

RED: the three tests appended to `tests/test_suite_shard_six_tools.py` and run against the
unchanged script (each fails inside its own body; none is an ImportError or collection error):

```
tests\test_suite_shard_six_tools.py:1642: test_union_check_under_expected_v62_passes_the_nine_and_v61_reports_the_four
>       assert TOOLS["main"](argv + ["--expected", "v62"]) == 0, "the nine refused under v62"
message = '__main__.py: error: unrecognized arguments: --expected v62\n'
E       SystemExit: 2

tests\test_suite_shard_six_tools.py:1673: test_measure_record_under_expected_v62_records_the_nine_and_rechecks_pass_two
>       assert TOOLS["main"](_record_argv(plant, out) + flag) == 0, "pass 1 refused under v62"
message = '__main__.py: error: unrecognized arguments: --expected v62\n'
E       SystemExit: 2

tests\test_suite_shard_six_tools.py:1720: test_the_expected_option_defaults_to_v61_and_refuses_other_values
>           assert "invalid choice: 'v63'" in capsys.readouterr().err, argv[0]
E           AssertionError: union-check

3 failed in 0.77s
```

GREEN after the `scripts/suite_shard_tools.py` change (`--expected` with `choices=("v61", "v62")`,
default `v61`, on `union-check` and `measure-record`; `measurement_record(..., expected_failed=None)`):

```
3 passed in 0.69s
```

Whole file `tests/test_suite_shard_six_tools.py`:

```
45 passed in 9.65s
```

`tests/test_suite_shard_completeness.py`, `tests/test_suite_shard_partition.py`,
`tests/test_suite_shard_signed_list.py`, `tests/test_suite_shard_six_measurement.py` as one run:

```
42 passed in 42.97s
```

Ruff on both edited files: `All checks passed!`
