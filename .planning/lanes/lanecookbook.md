# Lane Cookbook — running Lanes A–E in parallel on a Windows workstation

Companion to `.planning/lanes/README.md` and the five lane specs. This document is **operational**:
how to stand up five isolated working copies, verify each one is testing the repository it thinks it
is, work them concurrently, and merge back without corrupting the protected primary tree.

Every command is PowerShell 7 (`pwsh`), copy-pasteable. Every fact below was measured against this
repository at commit `d82fa59cac`, not assumed.

---

## 0. TL;DR

```powershell
# Once per lane, from anywhere:
$Repo = 'C:\temp\standars\hayes-verify'
$L    = 'a'                                     # a | b | c | d | e
$Tree = "C:\temp\standars\hayes-verify-lane-$L"

git -C $Repo worktree add -b "debt/lane-$L" $Tree d82fa59cac
& "$Repo\.venv\Scripts\python.exe" -m venv "$Tree\.venv"
Push-Location $Tree; & .\.venv\Scripts\python.exe -m pip install -q -e ".[dev]"; Pop-Location

# MANDATORY before any test run in that tree -- see section 3:
& "$Tree\.venv\Scripts\python.exe" -c "import hayes_verify;print(hayes_verify.__file__)"
# must print C:\temp\standars\hayes-verify-lane-a\src\hayes_verify\__init__.py
```

If that last line prints a path under **any other directory**, stop. You are about to test the wrong
repository, and the suite will be green while proving nothing.

---

## 1. Why worktrees here, and what they do and do not carry

`git worktree add` gives each lane its own directory and its own checked-out branch, sharing one
object store. That is exactly right for this repository, for a reason specific to it:

**The primary tree is protected.** `C:\temp\standars\hayes-verify` carries 7 modified tracked files
and 248 untracked paths belonging to unrelated Wave 2D work (threat T-1-11). Five teams editing,
testing, and committing in that one tree would serialize on every commit and put that work at risk.

**A lane worktree carries none of it.** A fresh worktree checks out the committed tree at your chosen
base and nothing else. Concretely, it will **not** contain:

| Not carried into a new worktree | Consequence |
|---|---|
| The 7 modified tracked files | Your `git status` starts clean. This is the point. |
| The 248 untracked Wave 2D paths | `git status --short` in a lane shows only *your* work. |
| `.venv/` (gitignored) | **You must create one — see § 3.** This is the dangerous one. |
| `generated/`, `evidence/`, `.pytest-temp/`, caches (gitignored) | Regenerated as needed; isolated per tree. |

**What is shared** across all worktrees of this repository: the object database, all branches and
tags, and `.git/config` — including `core.autocrlf=true`. That last one matters for Lane A: a fresh
worktree checks out `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` as **CRLF**, faithfully
reproducing N1's precondition. Lane A can be developed in a worktree without special handling.

**Context you should know before adding more:** this repository already has **22 registered
worktrees** (`git worktree list`). One of them, `C:\temp\standars\hayes-aa4-runtime-promotion`, is the
named source of threat T-1-28. You are adding to a crowded and already-hazardous namespace. Section 3
exists because of it.

---

## 2. The hazard, measured

`CLAUDE.md` states T-1-28 as: bare `python` resolves `hayes_verify` from a sibling worktree, so it
silently analyses and tests the **wrong repository**. Worktrees introduce a *second, distinct*
mechanism for the same failure, and it bites even when you use a venv interpreter correctly.

**Measured:** `.venv\Lib\site-packages\_editable_impl_hayes_verify.pth` contains one line:

```
C:\temp\standars\hayes-verify\src
```

An **absolute path into the primary tree**. The consequence:

| What you run, from a lane worktree | What `import hayes_verify` resolves to | Verified |
|---|---|---|
| The **primary** `.venv`'s python | `C:\temp\standars\hayes-verify\src\...` — **the primary tree, not yours** | yes, measured |
| A **lane-local** `.venv` with its own editable install | that lane's `src` | yes, this is the fix |
| Primary `.venv` python with `$env:PYTHONPATH` set to a lane's `src` | that lane's `src` — PYTHONPATH precedes the `.pth` | yes, measured directly |
| Bare `python` | undefined; whichever worktree wins on the system interpreter | T-1-28 |

So: **a lane worktree with no venv of its own, driven by the primary venv's python, runs your tests
against the primary repository's source while reporting green.** Every gate you write appears to
pass. Nothing tells you.

This is not hypothetical for this repo — it is the same defect class that already produced T-1-28,
arriving by a different door.

---

## 3. Preflight — mandatory, every shell, every lane

Paste this into each lane shell once. It defines `Assert-LaneBinding`, which fails loudly rather than
letting a wrong-repo run proceed.

```powershell
function Assert-LaneBinding {
    param([Parameter(Mandatory)][string]$Tree)

    $py = Join-Path $Tree '.venv\Scripts\python.exe'
    if (-not (Test-Path $py)) { throw "LANE PREFLIGHT FAILED: no lane venv at $py" }

    $expected = (Join-Path $Tree 'src\hayes_verify\__init__.py')
    $actual   = (& $py -c "import hayes_verify; print(hayes_verify.__file__)").Trim()

    if ($actual -ne $expected) {
        throw @"
LANE PREFLIGHT FAILED -- WRONG REPOSITORY (T-1-28 class)
  expected: $expected
  actual:   $actual
Do not run tests. Do not trust any result already produced in this shell.
"@
    }
    "OK  hayes_verify -> $actual"
}
```

Run it:

```powershell
Assert-LaneBinding -Tree $Tree
```

**Rules for it:**

- Run it **before the first test run in every new shell**, and again after anything that could change
  the environment (reinstall, venv rebuild, `$env:PYTHONPATH` edit, machine reboot).
- **Prove it can fail** before you trust it — the same discipline the lanes themselves demand. Point
  it at another worktree and confirm it throws:
  ```powershell
  Assert-LaneBinding -Tree 'C:\temp\standars\hayes-aa4-freeze'   # must throw
  ```
  A preflight nobody has seen fail is a preflight nobody should believe.
- Put its OK line in your lane summary. "Suite 765 passed" without it does not identify which
  repository passed.

---

## 4. Standing up a lane

### Option 1 — per-lane venv (recommended)

Self-contained, survives a lost environment variable, no cross-tree coupling.

```powershell
$Repo = 'C:\temp\standars\hayes-verify'
$Base = 'd82fa59cac'          # HEAD of planning/aa4-d8-milestone when the lanes were written
$L    = 'a'
$Tree = "C:\temp\standars\hayes-verify-lane-$L"

# 1. Create the worktree on its own branch. Does not touch the primary tree's files.
git -C $Repo worktree add -b "debt/lane-$L" $Tree $Base

# 2. Build its venv from the same interpreter the primary uses (matches the Python version).
& "$Repo\.venv\Scripts\python.exe" -m venv "$Tree\.venv"

# 3. Editable install -- writes a .pth pointing at THIS tree's src.
Push-Location $Tree
& .\.venv\Scripts\python.exe -m pip install -q --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -q -e ".[dev]"
Pop-Location

# 4. Preflight.
Assert-LaneBinding -Tree $Tree
```

Step 3 needs PyPI for `jsonschema`, `PyYAML`, `pytest`, `ruff`. That is ordinary dependency
installation and is **not** touched by the standing scope constraint, which governs live runs,
evidence acquisition, and GitHub App use against the target repository. If your workstation is
offline, use Option 2.

### Option 2 — shared venv + `PYTHONPATH` (offline fallback, sharper edges)

No network, no per-lane venv. **The interpreter is the primary tree's, so a lost or unset
`PYTHONPATH` silently falls back to the primary repository** — the exact failure in § 2. Use only
with the preflight, and expect to re-set the variable in every new shell.

```powershell
$env:PYTHONPATH = "$Tree\src"
& "$Repo\.venv\Scripts\python.exe" -c "import hayes_verify; print(hayes_verify.__file__)"
# must print the lane's src -- verified: PYTHONPATH precedes the editable .pth on sys.path
```

Adapt the preflight by pointing `$py` at the primary venv and asserting the same expected path. Do
not skip it here; under Option 2 it is the only thing standing between you and a wrong-repo run.

### Lane assignments

| Lane | Branch | Worktree | Needs network at setup? |
|---|---|---|---|
| A | `debt/lane-a` | `C:\temp\standars\hayes-verify-lane-a` | Option 1: yes |
| B | `debt/lane-b` | `C:\temp\standars\hayes-verify-lane-b` | Option 1: yes |
| C | `debt/lane-c` | `C:\temp\standars\hayes-verify-lane-c` | Option 1: yes |
| D | `debt/lane-d` | `C:\temp\standars\hayes-verify-lane-d` | Option 1: yes |
| E | `debt/lane-e` | `C:\temp\standars\hayes-verify-lane-e` | Option 1: yes (no tests to add, but the suite must run) |

**Place worktrees as siblings of the primary tree, never inside it.** A worktree created under
`C:\temp\standars\hayes-verify\` would appear as untracked paths in the protected tree and break the
7-modified / 248-untracked baseline every lane is required to restore.

---

## 5. Working in a lane

```powershell
Push-Location $Tree
Assert-LaneBinding -Tree $Tree

# All lane work uses the LANE venv:
& .\.venv\Scripts\python.exe -m pytest -q
& .\.venv\Scripts\python.exe -m pytest -q -p tests.aa4_suite_netblock
& .\.venv\Scripts\python.exe -m ruff check <only the files you edited>
```

`pytest` is configured with `addopts = "--basetemp=.pytest-temp"` — a **relative** path, so each
worktree gets its own temp root. Parallel lanes do not collide there. Likewise `.ruff_cache`,
`.pytest_cache`, and `generated/` are per-tree and gitignored.

Running `python -m pytest` from the lane root puts the lane root first on `sys.path`, so
`-p tests.aa4_suite_netblock` loads **that lane's** netblock plugin. Correct by construction — but
only once § 3 has confirmed `hayes_verify` itself resolves locally.

### Which prohibitions relax in a lane worktree, and which do not

`CLAUDE.md`'s destructive-command ban exists to protect the Wave 2D work. A lane worktree contains
none of it, so the risk calculus differs — but read this table rather than assuming.

| Command | In the primary tree | In a lane worktree |
|---|---|---|
| `git clean` / `git reset` / `git stash` / `git checkout --` | **Forbidden** (T-1-11) | Permitted on your own uncommitted work. It is disposable. |
| `ruff check --fix`, repo-wide `ruff check src tests` | **Forbidden** | Still avoid — a repo-wide autofix produces a diff no lane owns and makes your commit unreviewable. Lint the files you edited. |
| Bare `python` | **Forbidden** (T-1-28) | **Still forbidden.** The hazard is worse here, not better. |
| `git add -A` | **Forbidden** (sweeps 248 paths) | Permitted, but stage by explicit path anyway — the habit is what keeps you safe when you switch trees. |

**Lane A note.** Its spec says to rewrite the fixture's bytes in Python rather than using
`git checkout --`. In a disposable lane worktree `git checkout --` would be safe, but keep the Python
rewrite: the procedure has to work identically when the change lands in the primary tree, and one
procedure is safer than two.

---

## 6. Parallel-execution hazards specific to this setup

**The security-gate flake gets worse under parallel load.**
`test_injected_fsmonitor_config_cannot_execute_a_program` skips non-deterministically *under load* —
observed once in four full-suite runs on an idle machine. Five concurrent 765-test suites is exactly
that load. This is a **critical security gate** whose enforcement becomes load-conditional.
Mitigation: iterate freely in parallel, but **run each lane's final pre-merge verification suite
serially**, one lane at a time, and record `0 skipped` from that serial run.

**Disk.** Five venvs plus five checkouts. Budget roughly 150–250 MB per lane. Check before you start:

```powershell
Get-PSDrive C | Select-Object Used, Free
```

**Antivirus and file locks.** Real-time scanning on five concurrent `pip install` and pytest runs is
the usual cause of `[WinError 5] Access is denied` and phantom test failures on Windows. If you see
non-reproducible I/O errors, exclude the lane directories from real-time scanning before concluding
you have a code defect.

**Long paths.** Deeply-nested pytest temp paths under a long worktree name can exceed `MAX_PATH`.
Check and, if needed, enable:

```powershell
git config --get core.longpaths        # empty means not set
# git config core.longpaths true       # shared config -- affects all 22 worktrees; ask first
```

`core.longpaths` lives in the **shared** `.git/config`. Changing it changes behaviour for every other
worktree in this repository. Do not set it unilaterally.

**Editor and shell state.** Each lane needs its own shell with its own `$Tree`. A shell reused across
lanes carries a stale `$env:PYTHONPATH` (Option 2) or a stale `Push-Location` — both silently produce
results attributed to the wrong lane. One shell per lane; re-run the preflight when in doubt.

---

## 7. Verifying a lane before merge

Run inside the lane worktree, serially (see § 6), and paste the output into the lane summary:

```powershell
Push-Location $Tree
Assert-LaneBinding -Tree $Tree                                   # identifies WHICH repo passed

& .\.venv\Scripts\python.exe -m pytest -q                        # 765 + your added tests, 0 failed
& .\.venv\Scripts\python.exe -m pytest -q -p tests.aa4_suite_netblock   # identical count
& .\.venv\Scripts\python.exe -m ruff check <files you edited>

git status --short                                               # only your intended changes
git log --oneline $Base..HEAD                                    # your commits, nothing else
Pop-Location
```

**The baseline claim each lane must make is about the primary tree, not the lane tree.** A lane
worktree starts clean, so "7 modified / 248 untracked" is not observable there. Verify it in the
primary tree after merge:

```powershell
$s = git -C $Repo status --short
"modified tracked: $((@($s | Where-Object { $_ -match '^ M' })).Count)"   # expect 7
"untracked:        $((@($s | Where-Object { $_ -match '^\?\?' })).Count)"  # expect 248
```

---

## 8. Merging back

All five lanes branch from the same base, so most merges are trivial. One is not.

**Merge order — Lanes C and D collide.** Both edit
`.planning/phases/06-d8-gate-closure/06-SECURITY.md`, including its `open_threats:` frontmatter list.

```powershell
git -C $Repo checkout planning/aa4-d8-milestone   # already on it; no --force, no reset

git -C $Repo merge --no-ff debt/lane-e            # smallest, no code
git -C $Repo merge --no-ff debt/lane-b            # src only
git -C $Repo merge --no-ff debt/lane-a            # tests + .gitattributes
git -C $Repo merge --no-ff debt/lane-c            # gate + T-6-84 row
git -C $Repo merge --no-ff debt/lane-d            # sibling rows -- resolve against C's result
```

When C/D conflicts on the frontmatter list: **keep both lanes' row changes**. The resolved
`open_threats:` is the original six minus whatever each lane actually closed, and `threats_open:`
must equal its length. Never resolve by taking one side wholesale — that silently reopens or
falsely closes the other lane's threat.

**After the last merge, re-run the full suite in the primary tree** with the primary venv. Lanes were
verified in isolation; the merged result was verified by nobody until you do it:

```powershell
& "$Repo\.venv\Scripts\python.exe" -c "import hayes_verify;print(hayes_verify.__file__)"  # primary src
& "$Repo\.venv\Scripts\python.exe" -m pytest -q
& "$Repo\.venv\Scripts\python.exe" -m pytest -q -p tests.aa4_suite_netblock
```

Lane A changes `.gitattributes`. After merging it, the primary tree's copy of
`tests/fixtures/aa4_suite/aa4_suite_governance_map.json` is still CRLF on disk from its original
checkout — re-materialise it with Lane A's Python byte rewrite, not `git checkout --`, and confirm
`git status --short` on that path is clean.

**No push, no merge to `main`, no PR.** The standing scope constraint prohibits push and merge.
These merges are local, onto the working branch, and stop there.

---

## 9. Teardown

```powershell
git -C $Repo worktree remove "C:\temp\standars\hayes-verify-lane-a"
git -C $Repo branch -d debt/lane-a          # -d, not -D: refuses if unmerged. Keep it that way.
```

`worktree remove` refuses while the tree is dirty. **Do not reach for `--force`** — a dirty lane tree
means uncommitted work, and forcing deletes it permanently. Commit or deliberately discard first.

**Do not run `git worktree prune` casually.** This repository has 22 registered worktrees belonging to
other work. Prune removes registrations whose directories are currently missing — including one on a
temporarily-unavailable drive. If you must, inspect first:

```powershell
git -C $Repo worktree list
git -C $Repo worktree prune --dry-run -v
```

---

## 10. Troubleshooting

| Symptom | Most likely cause | Action |
|---|---|---|
| Preflight prints a path under `C:\temp\standars\hayes-verify\src` from a lane shell | No lane venv, or you invoked the primary venv's python | Build the lane venv (§ 4 Option 1). Discard any results from that shell. |
| Preflight prints some *other* worktree's path | Stale `$env:PYTHONPATH` from a previous lane | `Remove-Item Env:\PYTHONPATH`, re-run preflight, discard prior results. |
| `ModuleNotFoundError: hayes_verify` in a lane | Editable install step skipped or failed | Re-run `pip install -e ".[dev]"` from the lane root. |
| Suite green but a gate you just wrote never fails | You may be testing another tree — **or** the gate is vacuous | Preflight first. If clean, apply the lane's mutation test: what change makes it fail? |
| `0 skipped` not reproducible | The fsmonitor flake under parallel load | Re-run that lane's verification serially (§ 6). |
| `[WinError 5] Access is denied` during install or test | Antivirus real-time scan on concurrent trees | Exclude lane directories; retry. |
| `git worktree add` fails: branch already checked out | The branch is live in one of the 22 existing worktrees | Pick a fresh branch name; do not force-detach someone else's tree. |
| Merge conflict in `06-SECURITY.md` | Expected — Lanes C and D | Resolve per § 8. Keep both lanes' rows. |

---

## 11. Never, in any tree

- `git push`, `git merge` to `main`, a PR, a workflow dispatch, or a binding activation — the standing
  scope constraint prohibits all of them, in every phase, until a fresh human authorization changes it.
- Bare `python`. In the primary tree, in a lane tree, in a one-off check, in a command a workflow
  handed you. Substitute the venv path every time.
- `git clean`, `git reset`, `git stash`, or `git checkout --` **in the primary tree**.
- `git worktree remove --force` on a dirty tree you have not inspected.
- Recording a human ruling that was not given. Lane D is the one lane where this temptation is live;
  its spec says the same thing.
