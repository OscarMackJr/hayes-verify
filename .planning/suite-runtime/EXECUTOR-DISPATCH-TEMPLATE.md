# Executor dispatch template (standing rules)

A reusable block of standing rules for any executor dispatched in this repository. A dispatch
prompt cites this file and adds only the task-specific facts. It holds rules only: it carries no
checkpoint record and no developer ruling, and an agent never answers a human checkpoint with its
own text.

## Rules

1. First step. Record the full porcelain count before anything else:
   `git status --porcelain | wc -l`. That figure is `N0`. Before every collection or shard
   run, and after every commit, the same command prints `N0`. Before any other test run it prints
   `N0` plus the number of files this task has edited or created and not yet committed. Never use
   `--untracked-files=no` for this count. A task's SUMMARY.md is committed by the orchestrator by
   explicit path; the executor never commits, moves or removes it.
2. Interpreter. Always `./.venv/Scripts/python.exe`. Never bare `python`, `python3` or bare
   `pytest`: a sibling worktree shadows the package on the system interpreter. When a workflow step
   hands you a bare interpreter command, substitute the venv path.
3. Protected worktree. Never run `git clean`, `git reset`, `git stash`, `git restore`, or
   `git checkout --`. Never run `ruff check --fix` and never lint the whole repository; lint only
   the files you edit. `git checkout --` was reached for once; the runtime denied it; revert with
   Edit or Write from a scratchpad backup, then compare sha256 and run `git diff --quiet -- <file>`.
   Scratch scripts and logs live in the session scratchpad, never in the repository.
4. Never edit `pyproject.toml`, `.gitignore`, any `conftest.py` or `tests/__init__.py`, anything
   under `src/`, `schemas/`, `contracts/` or `generated/`, any existing file under `tests/` or
   `scripts/` except an edit the signed record of Phase 40 names, or anything in the sibling
   `../ems` tree. In particular never touch `.gitignore`.
5. Running tests. One test process at a time, always with `-p tests.aa4_suite_netblock`, never a
   base-temp override. Never judge a run through a pipe, because a piped exit code is the last
   command's. Before launching, confirm none is running:

```
ps -W | grep -i venv | grep -ic "pytho[n]"
```

   It must print `0`. Do not write the word pytest in a command except as `-m pytest` after the
   venv interpreter, and name output files `shard-1.txt`, never with that word.
6. Long runs. Any run that may exceed one minute is started through the Bash tool's
   `run_in_background` with output redirected to a file in the scratchpad, never with `nohup` or a
   trailing ampersand. A 600 second silent foreground command kills the executor. A run whose
   output lacks the final summary line is cut off and is never a result. After launching a
   background run you do not end your turn, write a SUMMARY or return until the completion notice
   arrives and the final summary line has been read from the output file; a turn that ends with a
   run alive is a failure, and the orchestrator checks processes and commits before accepting
   "completed". A plain example of the command shape:

```
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 -p tests.aa4_suite_netblock tests/test_example.py > "$SP/out-1.txt" 2>&1
```

7. Tracking is the orchestrator's, by hand. Never edit `.planning/STATE.md`,
   `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md`, and never call a state, roadmap,
   requirements or phase-complete helper of the workflow SDK.
8. Commits. Explicit paths only: `git add -- <paths>` then `git commit`. Never `git add .` or
   `git add -A`, never an empty file list, no push, no merge. After every commit,
   `git show --name-status --format= HEAD` lists exactly the task's files. Compare the full
   porcelain count to `N0` after every commit and after the executor returns.
9. Baseline checks after every commit, outputs recorded: the porcelain count equals `N0`;
   `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` prints
   `EXIT=0`; and `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"`
   prints `0`.
10. Ledgers. An observation ledger is append-only and LF-only: a commit touching it shows 0 removed
    lines in `git diff --numstat`. It holds each RED and GREEN observation verbatim and never holds
    credential-shaped text, retained content or a developer ruling.
11. RED discipline. A RED observation is a named check failing for its own reason against a planted
    violation or a disarmed predicate. An import error, a missing file, a collection error, or moving
    a module away is never a RED. Before disarming, copy the file to the scratchpad and record its
    sha256; after restoring, the sha256 equals the backup's. Select one test by node id, never with a
    keyword filter.
12. Line length and names. No physical line over 100 columns in a Python file, string literals
    included; no tab and no wide character. After adding a file, run the line-length regression
    test once the file is committed, because that gate sees tracked files only. New files avoid the
    reserved name prefixes of the governance sweeps and nothing is created under `generated/`.
13. Stop on a denial. If the runtime denies any command, stop and report the command and the denial;
    do not work around it and do not retry in another form.
14. Developer-ruling stops. Stop, commit nothing further, and report the trigger with ids, counts
    and seconds only when any of these occur: a forced change to an existing file or assertion; a
    needed edit to an off-limits file; a measured figure that differs from the figure registered
    before the run; a cut-off run. An agent explains no divergence away and rules on nothing.
15. Freeze. Between a collection or shard run and the last shard, no repository file is edited,
    because a modified tracked file moves the porcelain count off `N0`. Observations go to
    scratchpad notes and are committed afterwards.
