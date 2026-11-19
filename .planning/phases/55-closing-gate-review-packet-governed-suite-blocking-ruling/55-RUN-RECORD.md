# Phase 55 -- Governed run conditions (D55-04)

Status: written by the orchestrator from the saved pass-1 files outside the repository by a scratch script; nothing is retyped, and this record rules on nothing. The six shards ran serially at F, each launched by the orchestrator in PowerShell (Git Bash crashed at start-up throughout) as `./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml=<SP>/shard-N.xml -p tests.aa4_suite_netblock <FILES>`, with HEAD, the venv process count and the porcelain count checked before each launch. The repository snapshots before and after the run were taken in PowerShell (`git status --porcelain -uall` and the sha256 of `git diff` written to a file) and are equal.

**Run commit F:** 1d72f59bc3df708494286bfb4a204f90714f120b

## Keep-awake helper

Command: Start-Process -FilePath powershell.exe -ArgumentList '-NoProfile','-ExecutionPolicy','Bypass','-File',"$p55\keepawake.ps1",'-Hours','8' -WorkingDirectory $p55 -RedirectStandardOutput "$SP\keepawake.txt" -RedirectStandardError "$SP\keepawake.err" -WindowStyle Hidden -PassThru

```
PID 215156 start 2026-11-18T22:07:34 deadline 2026-11-19T06:07:34
```

Stopped: 2026-11-19T02:22:47

## shard-1

- Started: 2026-11-18T22:10:35
- Ended: 2026-11-18T22:18:56
- Summary line: `57 passed in 500.56s (0:08:20)`
- Kernel-Power 506/507 events: 0

Command: powershell.exe -NoProfile -ExecutionPolicy Bypass -File <p55>\standby-read.ps1 -Start 2026-11-18T22:10:35 -End 2026-11-18T22:18:56

```
EVENTS 0
```

## shard-2

- Started: 2026-11-18T22:19:16
- Ended: 2026-11-18T22:44:12
- Summary line: `2 failed, 1532 passed in 1495.48s (0:24:55)`
- Kernel-Power 506/507 events: 0

Command: powershell.exe -NoProfile -ExecutionPolicy Bypass -File <p55>\standby-read.ps1 -Start 2026-11-18T22:19:16 -End 2026-11-18T22:44:12

```
EVENTS 0
```

## shard-3

- Started: 2026-11-18T22:44:52
- Ended: 2026-11-18T23:43:00
- Summary line: `4 failed, 1235 passed in 3487.39s (0:58:07)`
- Kernel-Power 506/507 events: 0

Command: powershell.exe -NoProfile -ExecutionPolicy Bypass -File <p55>\standby-read.ps1 -Start 2026-11-18T22:44:52 -End 2026-11-18T23:43:00

```
EVENTS 0
```

## shard-4

- Started: 2026-11-18T23:43:43
- Ended: 2026-11-19T00:31:31
- Summary line: `1498 passed in 2867.06s (0:47:47)`
- Kernel-Power 506/507 events: 0

Command: powershell.exe -NoProfile -ExecutionPolicy Bypass -File <p55>\standby-read.ps1 -Start 2026-11-18T23:43:43 -End 2026-11-19T00:31:31

```
EVENTS 0
```

## shard-5

- Started: 2026-11-19T00:32:09
- Ended: 2026-11-19T01:13:06
- Summary line: `1 failed, 1304 passed in 2455.95s (0:40:55)`
- Kernel-Power 506/507 events: 0

Command: powershell.exe -NoProfile -ExecutionPolicy Bypass -File <p55>\standby-read.ps1 -Start 2026-11-19T00:32:09 -End 2026-11-19T01:13:06

```
EVENTS 0
```

## shard-6

- Started: 2026-11-19T01:13:18
- Ended: 2026-11-19T02:22:00
- Summary line: `2 failed, 3353 passed, 1 skipped in 4121.48s (1:08:41)`
- Kernel-Power 506/507 events: 0

Command: powershell.exe -NoProfile -ExecutionPolicy Bypass -File <p55>\standby-read.ps1 -Start 2026-11-19T01:13:18 -End 2026-11-19T02:22:00

```
EVENTS 0
```
