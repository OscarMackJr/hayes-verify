# Phase 74 prep record -- the one v6.7 run (74-01, D74-01, D74-05, D74-07)

Prepared 2026-12-06 by the 74-01 executor. This record prepares the run; it starts nothing. Only the
developer starts either command, with `! <command>`, at the 74-02 sitting, after the go/no-go
recorded as Go (RGATE-03) and under the CLAUDE.md v6.7 scope amendment. The developer reviews this
record in the 74-02 Task 1 question before anything runs.

## (a) Directories

Created in Task 1 with `os.mkdir`, as plain directories (not links, not junctions), all outside the
repository `C:/temp/standars/hayes-verify`:

- `C:/temp/v67-run/retained-parent` -- the fetch's `--out` parent; empty.
- `C:/temp/v67-run/store` -- the run's `--store-root`; empty.
- `C:/temp/v67-run/inputs` -- the two input copies; later `fetch.log` and `run.log`.

The retained parent and the store are separate and neither is inside the other (D70-05). The
preparation files `C:/temp/v67-run/preflight_check.py` and `C:/temp/v67-run/launch/` sit beside them,
also outside the repository.

Task 1 check outputs, verbatim:

```
$ ./.venv/Scripts/python.exe C:/temp/v67-run/preflight_check.py --stage prep; echo "prep_exit=$?"
PREFLIGHT OK stage=prep
prep_exit=0
$ ./.venv/Scripts/python.exe C:/temp/v67-run/preflight_check.py --stage pre-fetch; echo "negative_exit=$?"
PREFLIGHT FAIL authorization_window_keys_not_exactly_bound expected_added=['window_start_utc', 'window_end_utc'] added=[] missing=[]
PREFLIGHT FAIL window_start_utc_not_a_z_instant
PREFLIGHT FAIL window_end_utc_not_a_z_instant
negative_exit=1
$ grep -cE 'riskmvp_fetch|run_service_entry|os\.environ|getenv' C:/temp/v67-run/preflight_check.py
0
$ cmp docs/v67_run_package/RUN_REQUEST_DRAFT.json C:/temp/v67-run/inputs/RUN_REQUEST.json; echo "cmp_request=$?"
cmp_request=0
$ cmp docs/v67_run_package/RUN_AUTHORIZATION_DRAFT.json C:/temp/v67-run/inputs/RUN_AUTHORIZATION.json; echo "cmp_authorization=$?"
cmp_authorization=0
$ ls -A C:/temp/v67-run/retained-parent C:/temp/v67-run/store
C:/temp/v67-run/retained-parent:

C:/temp/v67-run/store:
$ git status --porcelain | wc -l
266
```

The negative control proves the check is not vacuous: at prep the authorization copy has no window
keys, so the pre-fetch stage fails with exit 1.

## (b) Copies

Byte copies made with `shutil.copyfile` (venv Python). No window field is added here (D74-02).

| File | sha256 | bytes |
|------|--------|-------|
| `docs/v67_run_package/RUN_REQUEST_DRAFT.json` | `86b47ad948394e498da2102b6bb1739f145e0857f4957ebef9c0a6607b3909db` | 959 |
| `C:/temp/v67-run/inputs/RUN_REQUEST.json` | `86b47ad948394e498da2102b6bb1739f145e0857f4957ebef9c0a6607b3909db` | 959 |
| `docs/v67_run_package/RUN_AUTHORIZATION_DRAFT.json` | `832b647eed0d639143f432156aeeddeeacc3febb5e3af233467b28a73160e676` | 339 |
| `C:/temp/v67-run/inputs/RUN_AUTHORIZATION.json` | `832b647eed0d639143f432156aeeddeeacc3febb5e3af233467b28a73160e676` | 339 |

## (c) Probes (run by the developer in 74-02 Task 1, in this order)

1. Shell probe, harmless in both shells (only an echo with two variable expansions):

   ```
   echo "probe-bash=$BASH_VERSION probe-ps=$PSVersionTable"
   ```

   Git Bash prints a version after `probe-bash=` and nothing after `probe-ps=`. PowerShell prints
   nothing after `probe-bash=` and `System.Management.Automation.PSVersionHashTable` after
   `probe-ps=`. Anything else stops the sitting.

2. PowerShell only, then:

   ```
   pwsh -NoProfile -NonInteractive -Command '$PSVersionTable.PSVersion.ToString()'
   ```

   It must print 7.x.

3. Detachment probe, Git Bash form:

   ```
   nohup bash -c 'sleep 20; echo "detach-probe-ok utc=$(date -u +%H:%M:%S)" >> C:/temp/v67-run/probe.log' >/dev/null 2>&1 </dev/null & echo launched
   ```

   Detachment probe, PowerShell form:

   ```
   Start-Process -WindowStyle Hidden -FilePath pwsh -ArgumentList '-NoProfile','-NonInteractive','-Command','Start-Sleep -Seconds 20; Add-Content -LiteralPath C:/temp/v67-run/probe.log -Encoding utf8NoBOM -Value detach-probe-ok'; 'launched'
   ```

   The `!` command must print `launched` at once, and `detach-probe-ok` must appear in
   `C:/temp/v67-run/probe.log` about 20 seconds later. Only the selected shell's probe is shown.

## (d) Git Bash fetch line

Exactly this single line; the developer prefixes `! `:

```
nohup bash -c 'cd C:/temp/standars/hayes-verify && echo "--- fetch attempt 1 start_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ) wrapper_winpid=$(cat /proc/$$/winpid)" >> C:/temp/v67-run/inputs/fetch.log && { ./.venv/Scripts/python.exe -m hayes_verify.riskmvp_fetch --out C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean >> C:/temp/v67-run/inputs/fetch.log 2>&1 </dev/null; echo "exit_code=$?" >> C:/temp/v67-run/inputs/fetch.log; }' >/dev/null 2>&1 </dev/null & echo launched
```

## (e) Git Bash run line

Exactly this single line:

```
nohup bash -c 'cd C:/temp/standars/hayes-verify && echo "--- run start 1 start_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ) wrapper_winpid=$(cat /proc/$$/winpid)" >> C:/temp/v67-run/inputs/run.log && { ./.venv/Scripts/python.exe -m hayes_verify.run_service_entry --request C:/temp/v67-run/inputs/RUN_REQUEST.json --authorization C:/temp/v67-run/inputs/RUN_AUTHORIZATION.json --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean --store-root C:/temp/v67-run/store --repository-root C:/temp/standars/hayes-verify --now NOW_BOUND_AT_SITTING --hayes-commit HAYES_COMMIT_BOUND_AT_SITTING --retained-set C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c >> C:/temp/v67-run/inputs/run.log 2>&1 </dev/null; echo "exit_code=$?" >> C:/temp/v67-run/inputs/run.log; }' >/dev/null 2>&1 </dev/null & echo launched
```

Both lines follow the RUN_PACKAGE.md templates, with the flags in the template's order and the
`<ABS ...>` slots filled by the `C:/temp/v67-run` paths.

## (f) PowerShell 7 fetch line

Exactly this single line:

```
Start-Process -WindowStyle Hidden -FilePath pwsh -ArgumentList '-NoProfile','-NonInteractive','-File','C:/temp/v67-run/launch/fetch_wrap.ps1','-Attempt','1'; 'launched'
```

`C:/temp/v67-run/launch/fetch_wrap.ps1`, sha256
`d0243c25760324bebcdfa687fa3e976772ae154b715c40ed2ff5d68a74c42381` (809 bytes, LF):

```
param([Parameter(Mandatory)][ValidateRange(1,99)][int]$Attempt)
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
$log = 'C:/temp/v67-run/inputs/fetch.log'
Set-Location -LiteralPath 'C:/temp/standars/hayes-verify'
Add-Content -LiteralPath $log -Encoding utf8NoBOM -Value ("--- fetch attempt $Attempt start_utc=" + [DateTime]::UtcNow.ToString("yyyy-MM-dd'T'HH:mm:ss'Z'") + " wrapper_winpid=$PID")
& cmd.exe /d /c 'C:\temp\standars\hayes-verify\.venv\Scripts\python.exe -m hayes_verify.riskmvp_fetch --out C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean >> C:\temp\v67-run\inputs\fetch.log 2>&1 <NUL'
$rc = $LASTEXITCODE
Add-Content -LiteralPath $log -Encoding utf8NoBOM -Value "exit_code=$rc"
```

## (g) PowerShell 7 run line

Exactly this single line:

```
Start-Process -WindowStyle Hidden -FilePath pwsh -ArgumentList '-NoProfile','-NonInteractive','-File','C:/temp/v67-run/launch/run_wrap.ps1','-Start','1','-Now','NOW_BOUND_AT_SITTING','-HayesCommit','HAYES_COMMIT_BOUND_AT_SITTING'; 'launched'
```

`C:/temp/v67-run/launch/run_wrap.ps1`, sha256
`1724955a67cc165465bb46f9eed2355e0b6dc2969a05a9a1727acd1af8e9c7d1` (1339 bytes, LF):

```
param([Parameter(Mandatory)][int]$Start, [Parameter(Mandatory)][string]$Now, [Parameter(Mandatory)][string]$HayesCommit)
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
$log = 'C:/temp/v67-run/inputs/run.log'
if ($Start -lt 1 -or $Start -gt 9 -or $Now -cnotmatch '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$' -or $HayesCommit -cnotmatch '^[0-9a-f]{40}$') { Add-Content -LiteralPath $log -Encoding utf8NoBOM -Value 'prefix_failed=arguments'; exit 2 }
Set-Location -LiteralPath 'C:/temp/standars/hayes-verify'
Add-Content -LiteralPath $log -Encoding utf8NoBOM -Value ("--- run start $Start start_utc=" + [DateTime]::UtcNow.ToString("yyyy-MM-dd'T'HH:mm:ss'Z'") + " wrapper_winpid=$PID")
& cmd.exe /d /c "C:\temp\standars\hayes-verify\.venv\Scripts\python.exe -m hayes_verify.run_service_entry --request C:/temp/v67-run/inputs/RUN_REQUEST.json --authorization C:/temp/v67-run/inputs/RUN_AUTHORIZATION.json --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean --store-root C:/temp/v67-run/store --repository-root C:/temp/standars/hayes-verify --now $Now --hayes-commit $HayesCommit --retained-set C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c >> C:\temp\v67-run\inputs\run.log 2>&1 <NUL"
$rc = $LASTEXITCODE
Add-Content -LiteralPath $log -Encoding utf8NoBOM -Value "exit_code=$rc"
```

**Repeats.** A fetch repeat (D74-04) changes only `attempt 1` to `attempt <n>` (Git Bash) or
`'-Attempt','1'` to `'-Attempt','<n>'` (PowerShell); the agent re-prepares the line. A ruled second
run start (D74-03) changes only `run start 1` (Git Bash) or `'-Start','1'` (PowerShell).

## (h) Bound at the sitting (D74-02)

- `window_start_utc` and `window_end_utc`, written into `C:/temp/v67-run/inputs/RUN_AUTHORIZATION.json`
  only after the developer confirms them (proposal: start now, end 4 hours later).
- `NOW_BOUND_AT_SITTING`: the `--now` instant, in `YYYY-MM-DDTHH:MM:SSZ` form, inside the window
  (start inclusive, end exclusive).
- `HAYES_COMMIT_BOUND_AT_SITTING`: the 40 lowercase hex of `git rev-parse HEAD` at that moment.

Nothing is committed between the HEAD binding and the run start.

## (i) Shell, detachment and exit code

- **Why two forms.** Which shell `!` uses is not measured, and the session reports PowerShell as
  primary. Both a Git Bash form and a PowerShell 7 form are prepared; the 74-02 shell probe selects
  one, and neither shell is ever shown the other's line.
- **Why detached (W1).** A `!` command may be subject to a command timeout (unmeasured; the Bash tool
  default is 120 s). A fetch or a 21-control run can exceed it, and a kill after the consumption
  point would consume the authorization with no exit code. So every line launches a detached
  wrapper and returns at once (`launched`); the wrapper outlives the `!` command and writes the exit
  code itself. The detachment probe measures this with 20 seconds before any real line.
- **The tee of D74-05** is realised as an append redirect of the combined output into the log inside
  the detached wrapper: a detached process has no terminal to tee to, and with no pipe the status
  read is the Python process's own.
- **Git Bash form.** `nohup bash -c '<inner>' >/dev/null 2>&1 </dev/null & echo launched`. The
  inner script cds to the repository, appends the header, runs the venv Python with
  `>> <log> 2>&1 </dev/null`, then appends the `exit_code=` line from `$?`, which is the Python
  process's status because nothing is piped.
- **PowerShell 7 form.** `Start-Process -WindowStyle Hidden -FilePath pwsh ... -File <wrapper.ps1>`.
  A wrapper file is used because Start-Process joins `-ArgumentList` elements with spaces and cannot
  carry a nested inline script reliably. Inside the wrapper, cmd.exe does the combined redirect
  (`cmd.exe /d /c "<python ...> >> <log> 2>&1 <NUL"`), so the log receives the Python bytes
  unchanged. This avoids the PowerShell `2>&1` caveat (native stderr lines become ErrorRecords) and
  the Tee-Object encoding caveat (UTF-16LE in Windows PowerShell 5.1; encoding-dependent in 7).
  `$rc = $LASTEXITCODE` is captured on the statement right after the cmd.exe call; cmd.exe /c
  returns the Python exit code. Header and exit lines are written with `Add-Content -Encoding
  utf8NoBOM`.
- **CRLF note.** Add-Content writes CRLF line endings, and Python's own output is also CRLF on
  Windows, so log readers strip a trailing CR.
- **Log protocol, both forms.** One header line `--- fetch attempt <n> start_utc=<Z instant>
  wrapper_winpid=<pid>` (or `--- run start <n> ...`), then the command output, then
  `exit_code=<n>`. A missing header for an attempt means the prefix failed and the command never ran
  (I1). A header with no `exit_code=` line and a wrapper process that is gone means the process
  ended without status (W1). The PowerShell run wrapper validates `-Start`, `-Now` and
  `-HayesCommit` first and, on a mismatch, appends `prefix_failed=arguments` and exits 2 before the
  header; this also keeps any metacharacter out of the cmd.exe string.

## (j) Waiting and the no-exit-line rule (applied in 74-02)

- The orchestrator only reads. It polls the log for the current attempt's `exit_code=` line: every
  30 s for the fetch, up to 60 min; every 60 s for the run, up to 120 min.
- It checks liveness of the header's `wrapper_winpid` with `tasklist //FI "PID eq <pid>" //NH`
  (read-only).
- Past the budget with the wrapper alive, it asks the developer whether to keep waiting, and never
  stops the process.
- Wrapper gone and no `exit_code=` line after one re-read 10 s later: the exit is recorded as
  `none (process ended without status)`.
- No header for the attempt: the prefix failed and the command never ran (I1).
- An exit code outside the documented set (for example 1, 127 or 9009) is recorded verbatim and
  diagnosed. Consumption is still decided only by whether the consumption record exists (D74-03).

## (k) Credential

The prepared lines reference no credential. The fetch reads `HAYES_FETCH_GITHUB_TOKEN` only from the
environment the developer launched Claude Code from, which the `!` shell and the detached wrapper
inherit. The developer must never type the credential into a `!` line or into the chat, because both
enter the session transcript. No agent reads it.

## (l) Exit codes

- **Fetch** (`src/hayes_verify/riskmvp_fetch.py:132-134`, main at :890): 0 ok, with
  `retained_set_directory:` and `retained_set_sha256:` lines; 2 `FETCH_ARGUMENTS_REFUSED`; 3 any
  other refusal, printed as a `refusal:` line (RUN_PACKAGE.md documents exit 3). The fetch builds
  under a temp sibling `<out>.partial` (riskmvp_fetch.py:24, :129).
- **Run** (WALKTHROUGH.md step 7): 0 sealed; 30 blocked; 31 failed; 32 request journaled; 33 store
  refused; 34 applicability file refused; 35 arguments refused (including
  `SVC_STORE_RETAINED_OVERLAP`, `SVC_CONSUMPTION_RECORD_EXISTS`, `SVC_AUTHORIZATION_EXPIRED`, and a
  `--now` that is not a Z instant); 36 command raised. One JSON envelope line on stdout.

## (m) preflight_check.py

`C:/temp/v67-run/preflight_check.py`, sha256
`47321e1462ec709b63c6e73329b3a50cec058fc4217baf02a296ac193b4898cd` (7820 bytes, LF). 74-02 Task 1
re-checks this digest before running it. Usage:
`./.venv/Scripts/python.exe C:/temp/v67-run/preflight_check.py --stage prep|pre-fetch|pre-run`
(pre-run adds `--now <instant> --hayes-commit <40 hex>`).

```
"""Staged readiness check for the one v6.7 run (Phase 74, plan 74-01, D74-01).

Run only with C:/temp/standars/hayes-verify/.venv/Scripts/python.exe.
Stages: prep, pre-fetch, pre-run (pre-run also takes --now and --hayes-commit).
It starts neither command, reads no environment variable and writes nothing.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

REPO = Path("C:/temp/standars/hayes-verify")
ROOT = Path("C:/temp/v67-run")
RETAINED_PARENT = ROOT / "retained-parent"
STORE = ROOT / "store"
INPUTS = ROOT / "inputs"
OUT_NAME = "retained-riskmvp-42aa362c"
REQUEST_DRAFT = REPO / "docs" / "v67_run_package" / "RUN_REQUEST_DRAFT.json"
AUTHORIZATION_DRAFT = REPO / "docs" / "v67_run_package" / "RUN_AUTHORIZATION_DRAFT.json"
REQUEST_COPY = INPUTS / "RUN_REQUEST.json"
AUTHORIZATION_COPY = INPUTS / "RUN_AUTHORIZATION.json"
WINDOW_KEYS = ("window_start_utc", "window_end_utc")
INSTANT_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")

failures: list[str] = []


def fail(reason: str) -> None:
    failures.append(reason)
    print(f"PREFLIGHT FAIL {reason}")


def norm(path: Path) -> str:
    text = os.path.normcase(os.path.abspath(str(path)))
    return text if text.endswith(os.sep) else text + os.sep


def related(a: Path, b: Path) -> bool:
    na, nb = norm(a), norm(b)
    return na == nb or na.startswith(nb) or nb.startswith(na)


def instant(value: object) -> datetime | None:
    if not isinstance(value, str) or not INSTANT_RE.match(value):
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%dT%H:%M:%S%z")
    except ValueError:
        return None


def load_json(path: Path) -> object:
    try:
        return json.loads(path.read_bytes())
    except (OSError, ValueError) as exc:
        fail(f"json_unreadable path={path.as_posix()} error={type(exc).__name__}")
        return None


def entries(path: Path) -> list[str]:
    try:
        return sorted(child.name for child in path.iterdir())
    except OSError:
        return ["<unlistable>"]


def check(stage: str, now_text: str | None, hayes_commit: str | None) -> None:
    # (1) interpreter binding (T-1-28)
    try:
        from hayes_verify import run_service_store as store
    except ImportError as exc:
        fail(f"import_run_service_store error={exc}")
        return
    store_file = Path(store.__file__).resolve()
    if not norm(store_file).startswith(norm((REPO / "src").resolve())):
        fail(f"run_service_store_outside_repo_src file={store_file.as_posix()}")

    # (2) directories exist, plain, not links or junctions
    for directory in (RETAINED_PARENT, STORE, INPUTS):
        if not directory.is_dir():
            fail(f"not_a_directory path={directory.as_posix()}")
        if os.path.islink(directory) or directory.is_junction():
            fail(f"link_or_junction path={directory.as_posix()}")

    # (3) lexical disjointness, and none at, under or above REPO
    trio = (RETAINED_PARENT, STORE, INPUTS)
    for i, a in enumerate(trio):
        for b in trio[i + 1:]:
            if related(a, b):
                fail(f"directories_overlap a={a.as_posix()} b={b.as_posix()}")
        if related(a, REPO):
            fail(f"directory_overlaps_repository path={a.as_posix()}")

    # (4) no consumption record and no close marker
    if store.v67_consumption_record_exists(repository_root=REPO):
        fail("v67_consumption_record_exists")
    if store.v67_close_marker_exists(repository_root=REPO):
        fail("v67_close_marker_exists")

    # (5) store empty at every stage
    if STORE.is_dir() and entries(STORE):
        fail(f"store_not_empty entries={entries(STORE)}")

    # (6) request copy equals its draft
    if load_json(REQUEST_COPY) != load_json(REQUEST_DRAFT):
        fail("request_copy_differs_from_draft")

    authorization = load_json(AUTHORIZATION_COPY)
    authorization_draft = load_json(AUTHORIZATION_DRAFT)
    inputs_entries = entries(INPUTS)
    copies = ["RUN_AUTHORIZATION.json", "RUN_REQUEST.json"]

    if stage == "prep":
        # (7)
        if entries(RETAINED_PARENT):
            fail(f"retained_parent_not_empty entries={entries(RETAINED_PARENT)}")
        if inputs_entries != copies:
            fail(f"inputs_unexpected_entries entries={inputs_entries}")
        if authorization != authorization_draft:
            fail("authorization_copy_differs_from_draft")
        return

    # (8) pre-fetch and pre-run: draft plus exactly the two window keys
    start = end = None
    if not isinstance(authorization, dict) or not isinstance(authorization_draft, dict):
        fail("authorization_not_an_object")
    else:
        extra = sorted(set(authorization) - set(authorization_draft))
        missing = sorted(set(authorization_draft) - set(authorization))
        if extra != sorted(WINDOW_KEYS) or missing:
            fail(
                "authorization_window_keys_not_exactly_bound "
                f"expected_added={list(WINDOW_KEYS)} added={extra} missing={missing}"
            )
        for key in authorization_draft:
            if key in authorization and authorization[key] != authorization_draft[key]:
                fail(f"authorization_key_differs_from_draft key={key}")
        start = instant(authorization.get(WINDOW_KEYS[0]))
        end = instant(authorization.get(WINDOW_KEYS[1]))
        if start is None:
            fail("window_start_utc_not_a_z_instant")
        if end is None:
            fail("window_end_utc_not_a_z_instant")
        if start is not None and end is not None and not start < end:
            fail("window_start_not_before_end")
    allowed = set(copies) | {"fetch.log"}
    if not set(copies) <= set(inputs_entries) or not set(inputs_entries) <= allowed:
        fail(f"inputs_unexpected_entries entries={inputs_entries}")

    if stage == "pre-fetch":
        if entries(RETAINED_PARENT):
            fail(f"retained_parent_not_empty entries={entries(RETAINED_PARENT)}")
        return

    # (9) pre-run
    if entries(RETAINED_PARENT) != [OUT_NAME] or not (RETAINED_PARENT / OUT_NAME).is_dir():
        fail(f"retained_parent_not_exactly_out entries={entries(RETAINED_PARENT)}")
    if "run.log" in inputs_entries:
        fail("run_log_already_present")
    now = instant(now_text)
    if now is None:
        fail("now_not_a_z_instant")
    elif start is not None and end is not None and not (start <= now < end):
        fail("now_outside_window")
    if not isinstance(hayes_commit, str) or not COMMIT_RE.match(hayes_commit):
        fail("hayes_commit_not_40_lowercase_hex")
    else:
        head = subprocess.run(
            ["git", "-C", str(REPO), "rev-parse", "HEAD"],
            capture_output=True,
            check=False,
        )
        head_text = head.stdout.decode("ascii", "replace").strip()
        if head.returncode != 0 or head_text != hayes_commit:
            fail(f"hayes_commit_is_not_head head={head_text}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", required=True, choices=("prep", "pre-fetch", "pre-run"))
    parser.add_argument("--now")
    parser.add_argument("--hayes-commit")
    args = parser.parse_args()
    if args.stage == "pre-run" and (args.now is None or args.hayes_commit is None):
        fail("pre_run_requires_now_and_hayes_commit")
    elif args.stage != "pre-run" and (args.now is not None or args.hayes_commit is not None):
        fail("now_and_hayes_commit_only_at_pre_run")
    else:
        check(args.stage, args.now, args.hayes_commit)
    if failures:
        return 1
    print(f"PREFLIGHT OK stage={args.stage}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## (n) Syntax checks and preflight results

**Syntax checks (none executes a line).** Each Git Bash line, and separately the inner text between
its single quotes, was saved to the session scratchpad (outside the repository and outside
`C:/temp/v67-run`) and checked with `bash -n`. Each wrapper was parsed with
`[System.Management.Automation.Language.Parser]::ParseFile`, and each PowerShell line with
`ParseInput` from a scratchpad file, under `pwsh -NoProfile -NonInteractive`:

```
bash -n bash_fetch_line.sh exit=0
bash -n bash_fetch_line_inner.sh exit=0
bash -n bash_run_line.sh exit=0
bash -n bash_run_line_inner.sh exit=0
ParseFile C:/temp/v67-run/launch/fetch_wrap.ps1 errors=0
ParseFile C:/temp/v67-run/launch/run_wrap.ps1 errors=0
ParseInput ps_fetch_line.ps1 errors=0
ParseInput ps_run_line.ps1 errors=0
```

Wrapper greps: `grep -c '^\$rc = \$LASTEXITCODE$'` prints 1 for each wrapper;
`grep -cE '\$env:|getenv|os\.environ'` prints 0 for each wrapper.

**Fixture preflight, first run (as planned) -- failed.** Command, as written in 74-01-PLAN.md Task 2:

```
./.venv/Scripts/python.exe -m pytest tests/test_v67_run_package.py tests/test_v67_consumption_record.py tests/test_riskmvp_fetch.py "tests/test_run_service_command.py::test_the_command_refuses_bad_arguments_with_exit_35_and_writes_nothing" -q > C:/temp/v67-run/preflight-pytest.txt 2>&1; echo "pytest_exit=$?" >> C:/temp/v67-run/preflight-pytest.txt
```

Result: `2 failed, 113 passed in 32.54s`, `pytest_exit=1`. Failing node ids:

- `tests/test_riskmvp_fetch.py::test_no_phase_68_test_opens_a_socket` (assertion at :832)
- `tests/test_riskmvp_fetch.py::test_a_real_shaped_redirect_through_the_fetch_opener_is_never_followed` (assertion at :1689)

Cause: both assert `getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True` on their
first line. That flag is set only when the opt-in network-block plugin is loaded with
`-p tests.aa4_suite_netblock` (`tests/aa4_suite_netblock.py:25-31`: deliberately no addopts and no
conftest). The planned command omitted the plugin, so these two tests failed by design. It was a
defect of the plan's command, not a product regression. The executor stopped as the plan requires and
did not edit any test. That log is kept, unchanged, at
`C:/temp/v67-run/preflight-pytest-run1-no-netblock.txt`.

**Deviation and ruling.** The developer ruled, in the orchestrator's own AskUserQuestion on
2026-12-06. Selected (verbatim): "Add the flag, resume (agent rec.)". The option text: amend the
74-01 Task 2 pytest command to add `-p tests.aa4_suite_netblock`, re-run it into
`C:/temp/v67-run/preflight-pytest.txt`, and resume Task 2 (74-PREP.md, sweep, commit).

**Fixture preflight, second run (as ruled) -- green.** Command:

```
./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock tests/test_v67_run_package.py tests/test_v67_consumption_record.py tests/test_riskmvp_fetch.py "tests/test_run_service_command.py::test_the_command_refuses_bad_arguments_with_exit_35_and_writes_nothing" -q > C:/temp/v67-run/preflight-pytest.txt 2>&1; echo "pytest_exit=$?" >> C:/temp/v67-run/preflight-pytest.txt
```

Result: `115 passed in 20.84s`, `pytest_exit=0` (log `C:/temp/v67-run/preflight-pytest.txt`).

**Any later Phase 74 run of `tests/test_riskmvp_fetch.py` uses `-p tests.aa4_suite_netblock`.**

**Prep check after the pytest runs.** `preflight_check.py --stage prep` printed
`PREFLIGHT OK stage=prep` (exit 0). The real directories are untouched and the consumption record is
absent.

**D74-06 sweep before this record's commit.** `test_no_key_material_in_repository` and the staged
token-prefix grep (pattern `gh[posu]_|github[_]pat[_]`, expected `sweep_exit=1`, with the `^` count
listing the path for non-vacuity) run after this file is written. Their outputs are in
74-01-SUMMARY.md.

## (o) Statement

In this plan, no agent:

- started `hayes_verify.riskmvp_fetch` or `hayes_verify.run_service_entry` in any form;
- ran `fetch_wrap.ps1`, `run_wrap.ps1`, any prepared line or any probe;
- read, printed or listed `HAYES_FETCH_GITHUB_TOKEN` or any other environment variable.

The only Python run against the run directories is `preflight_check.py`, which imports
`hayes_verify.run_service_store` only.

Porcelain counts (`git status --porcelain | wc -l`):

- B0 = 266 at plan start;
- 266 after Task 1;
- 266 after both pytest runs, before this record was written.

The count after this record's commit is in 74-01-SUMMARY.md.
