# 51-M19-34-EVIDENCE -- M19-34 targeted run, power events, call path (51-27 Task 2; R51-95, R51-97)

**Status:** written by the orchestrator from saved tool output; nothing is retyped. It rules on nothing: under R51-97 the developer rules whether M19-34 is a defect or a stall.

**Targeted node:** `tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-34]`

**Run commit:** 14c1f86c4d965ac48054f725118589ca679eb79e

## Call path (from the old-F shard-1 traceback, G3)

1. `_kill_m19_34` -- `tests/test_demo0_summary_mutation_kills.py:564-568`
2. `test_a_required_field_that_is_null_is_refused_unless_null_is_permitted("authority_record", "/ems/latest_tag", ...)` -- `tests/test_demo0_terminal_refusals.py:477`
3. `run_summary` -- `tests/test_demo0_terminal_refusals.py:276`
4. `demo0_summary.main` -- `src/hayes_verify/demo0_summary.py:2583`
5. `build_summary` -- `src/hayes_verify/demo0_summary.py:2197`
6. `measure_counters` -- `src/hayes_verify/demo0_summary.py:1386`
7. `_default_walk` -> `walk_milestone_commits` -- `src/hayes_verify/demo0_summary.py:1275`, `:1236`
8. `_read_commit_parents` -- `src/hayes_verify/demo0_summary.py:1179`
9. `stream_git_object_provider._run_git` -- `src/hayes_verify/stream_git_object_provider.py:203`, `timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS` (`30`, `:140`)

## Old-F figures (G3; full record in 51-GAP-PREREGISTRATION.md)

- Shard 1 at old F `bd406f0e9961b162d44e5929153ab072d73c1c4e`: `1 failed, 45 passed in 10815.00s (3:00:14)`; `8065.77s call ...[M19-34]`.
- `subprocess.TimeoutExpired: Command '[... 'cat-file', 'commit', '42374c381fea4e51e9a962c89b46f9832bc4a472']' timed out after -1805.0940000000046 seconds` on a 30 s per-call timeout.
- Kernel-Power standby interval 18:26:12 -> 18:56:57 (1845 s); shard-1 output last written 18:56:59.
- The other milestone-walking killers in that shard (M19-19..M19-26, M19-33) took 352-466 s each.

## Targeted run at the run commit (saved outputs, in order)

The developer selected `I ran them` for the keep-awake step (51-27 Task 1). The two power files below
were read before that choice.

Command: `date '+%Y-%m-%d %H:%M:%S' > "$SP/r51-27-start.txt"`

```
2026-11-11 11:47:34
```

Command: `./.venv/Scripts/python.exe -m pytest -q -rA --durations=0 -p tests.aa4_suite_netblock "tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-34]" > "$SP/r51-27-m19-34.txt" 2>&1`

```
.                                                                        [100%]
=================================== PASSES ====================================
============================== slowest durations ==============================
230.81s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-34]

(2 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ===========================
PASSED tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-34]
1 passed in 231.17s (0:03:51)
```

Command: `date '+%Y-%m-%d %H:%M:%S' > "$SP/r51-27-end.txt"`

```
2026-11-11 11:51:26
```

Command: `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$SP/p51-27-events.ps1" -Start <start> -End <end> > "$SP/r51-27-events.txt"`

```
no Kernel-Power 506/507 events between 2026-11-11 11:47:34 and 2026-11-11 11:51:26
```

Command: `powercfg /a > "$SP/r51-27-power-a.txt" (read-only, before the developer's keep-awake choice)`

```
The following sleep states are available on this system:
    Standby (S0 Low Power Idle) Network Connected
    Hibernate
    Fast Startup

The following sleep states are not available on this system:
    Standby (S1)
	The system firmware does not support this standby state.
	This standby state is disabled when S0 low power idle is supported.

    Standby (S2)
	The system firmware does not support this standby state.
	This standby state is disabled when S0 low power idle is supported.

    Standby (S3)
	The system firmware does not support this standby state.
	This standby state is disabled when S0 low power idle is supported.

    Hybrid Sleep
	Standby (S3) is not available.
	The hypervisor does not support this standby state.

```

Command: `powercfg /getactivescheme; powercfg /query SCHEME_CURRENT SUB_SLEEP STANDBYIDLE; powercfg /query SCHEME_CURRENT SUB_VIDEO VIDEOIDLE > "$SP/r51-27-power-query.txt" (read-only, before the developer's keep-awake choice)`

```
Power Scheme GUID: 381b4222-f694-41f0-9685-ff5bb260df2e  (Balanced)
Power Scheme GUID: 381b4222-f694-41f0-9685-ff5bb260df2e  (Balanced)
  GUID Alias: SCHEME_BALANCED
  Subgroup GUID: 238c9fa8-0aad-41ed-83f4-97be242c8f20  (Sleep)
    GUID Alias: SUB_SLEEP
    Power Setting GUID: 29f6c1db-86da-48c5-9fdb-f2b67b1f44da  (Sleep after)
      GUID Alias: STANDBYIDLE
      Minimum Possible Setting: 0x00000000
      Maximum Possible Setting: 0xffffffff
      Possible Settings increment: 0x00000001
      Possible Settings units: Seconds
    Current AC Power Setting Index: 0x00000e10
    Current DC Power Setting Index: 0x000000b4

Power Scheme GUID: 381b4222-f694-41f0-9685-ff5bb260df2e  (Balanced)
  GUID Alias: SCHEME_BALANCED
  Subgroup GUID: 7516b95f-f776-4464-8c53-06167f40cc99  (Display)
    GUID Alias: SUB_VIDEO
    Power Setting GUID: 3c0bc021-c8a8-4e07-a973-6b14cbcb2b7e  (Turn off display after)
      GUID Alias: VIDEOIDLE
      Minimum Possible Setting: 0x00000000
      Maximum Possible Setting: 0xffffffff
      Possible Settings increment: 0x00000001
      Possible Settings units: Seconds
    Current AC Power Setting Index: 0x00000384
    Current DC Power Setting Index: 0x000000b4

```
