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

git -C $Repo worktree add -b "debt/lane-$L" $Tree (git -C $Repo rev-parse HEAD)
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
| `generated/`, `evidence/`, `.pytest-temp/`, caches (gitignored) | Isolated per tree — **and the suite is smaller because of it. See § 1a.** |
| Untracked-but-present files: `schemas/aa4_release_approver_authority.schema.json`, `schemas/ctrl018_ems_return_envelope.schema.json`, 12 Wave 2D `tests/test_*_family.py` files | Tests that read them fail or vanish. See § 1a. |

## 1a. The lane baseline is **not** 765 — measured

A lane worktree does not reproduce the primary tree's test baseline, and no lane should be written
or judged as though it does. Measured on a clean `debt/lane-a` worktree at `7a89a5aead`:

| | Primary tree | Fresh lane worktree |
|---|---|---|
| Collected | **765** | **719** |
| Failed | 0 | **5** |

**The 46-test gap** is Wave 2D evaluator tests (`test_release_integrity_family`,
`test_dependency_supply_chain_family`, `test_github_*_family`, `test_repository_filesystem_*`,
`test_evaluator_registry`, `test_test_quality_*`) whose files are **untracked** in the primary tree,
plus one parametrisation keyed to an absolute path. They are the unrelated Wave 2D work; they are
not in the repository, so they cannot be in your worktree.

**The 5 failures are pre-existing and not yours.** One — the contract freeze pin — was fixed by
Lane A. The other four remain, and every lane will see them:

| Test | Why it fails on any clean checkout |
|---|---|
| `test_committed_envelope_fixtures_match_module_output` | the committed fixture embeds the absolute path `C:\temp\standars\hayes-verify` |
| `test_no_real_credential_or_key_material_in_the_repository` | `_PINNED_UNREADABLE_PATHS` pins nine `.vs/` Visual Studio cache files from one machine |
| `test_the_scanned_surface_reaches_untracked_paths` | requires untracked paths to exist; a clean checkout has none |
| `test_the_one_run_prerequisite_statuses_match_the_repository` | asserts `schemas/aa4_release_approver_authority.schema.json` exists — it is untracked |

**Consequence for every lane:** record your lane's own before/after counts, and treat *"no failure
I did not start with"* as the in-worktree bar. The `765 + your tests, 0 failed` criterion in each
lane spec is a **primary-tree** check, reachable only after the merge in § 8.

### 1a-bis. A *freshly created* worktree shows **six** failures, not four — measured by Lane C

The table above undercounts, and the two extra failures look alarming and are not real. Measured on
a clean `debt/lane-c` worktree at `4f052a5b36`, before any edit: **721 collected, 6 failed.** The two
beyond the four listed above were:

| Extra failure | What it actually is |
|---|---|
| `test_aa4_git_object_provider.py::test_worktree_matches_head_true_for_clean_tracked_path` | `worktree_matches_head` compares worktree bytes to the HEAD blob. `git worktree add` materialises text files **CRLF** under `core.autocrlf=true` while the blob is LF, so a clean path reads as drifted |
| `test_aa4_live_runtime.py::test_frozen_binding_matches_target_tuple` | same cause, reported as `RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT` |

**Both cleared on their own**, without any edit, once a git command had refreshed the worktree's
index — the same stale index stat-entry described for the primary tree in § 8, arriving at worktree
creation instead of after a byte rewrite. Lane C's counts went `721/6` → `723/4` across a change
that touched one test file and could not have fixed either.

**Do not "fix" these, and do not attribute them to your change.** Confirm the mechanism the way § 8
does — `git hash-object <path>` against `git ls-files -s <path>` — and re-measure your baseline after
the first git command in the tree. Lane C's measured post-refresh baseline at `4f052a5b36` was
**721 collected, 4 failed**, matching the four rows above.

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
- **Prove it can fail** before you trust it — the same discipline the lanes themselves demand. Use
  the check below, and read the warning after it:

  ```powershell
  # Exercises the WRONG-REPOSITORY comparison: a venv that exists, but resolves elsewhere.
  function Assert-LaneBindingWith { param([string]$Py, [string]$Tree)
      $expected = (Join-Path $Tree 'src\hayes_verify\__init__.py')
      $actual   = (& $Py -c "import hayes_verify; print(hayes_verify.__file__)").Trim()
      if ($actual -ne $expected) { throw "WRONG REPOSITORY`n  expected: $expected`n  actual:   $actual" }
      "OK -> $actual" }

  # Must throw. Measured output:
  #   expected: C:\temp\standars\hayes-verify-lane-a\src\hayes_verify\__init__.py
  #   actual:   C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py
  Assert-LaneBindingWith -Py 'C:\temp\standars\hayes-verify\.venv\Scripts\python.exe' -Tree $Tree
  ```

  **Do not prove it by pointing `Assert-LaneBinding` at an unrelated worktree.** An earlier version
  of this document suggested exactly that, and it is a bad control: a worktree with no `.venv`
  throws on the *missing-venv* guard and never reaches the path comparison. Measured — it reported
  `no lane venv at ...`, which says nothing about whether the wrong-repo branch works. That is the
  T-4-19 shape: a control that fires for a reason other than the one it is cited for.

  A preflight nobody has seen fail is a preflight nobody should believe — and one seen failing for
  the wrong reason is worse, because it looks proven.
- Put its OK line in your lane summary. "Suite 765 passed" without it does not identify which
  repository passed.

---

## 4. Standing up a lane

### Option 1 — per-lane venv (recommended)

Self-contained, survives a lost environment variable, no cross-tree coupling.

```powershell
$Repo = 'C:\temp\standars\hayes-verify'
$Base = (git -C $Repo rev-parse HEAD).Trim()   # branch from current HEAD, not a pinned commit --
                                               # Lane A has already landed on planning/aa4-d8-milestone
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
| ~~A~~ | — | — | **Done.** Executed, merged at `5ec76de811`, worktree and branch torn down. This whole procedure is the record of how. |
| ~~B~~ | — | — | **Done.** Merged at `5f398c8677`, torn down. |
| ~~C~~ | — | — | **Done.** Merged at `25d92e4717`, torn down. Landed second into the predicted C/D collision; § 7's resolution rule was exercised and held. |
| ~~D~~ | — | — | **Done.** Committed **directly in the primary tree** (`df191bf889`, `1659dd11f7`) — no worktree, no branch, so this procedure was not used. |
| ~~E~~ | — | — | **Done.** Also run **in the primary tree**, as quick task `260901-ejo` (`f93b11cec3`). See the caution below. |

**All five lanes are closed and every `debt/lane-*` branch and worktree is torn down** — verified
2026-09-01 by `git worktree list` and `git branch -a --list "*debt*"`, both empty of lane entries.
The table is retained as the record of what was assigned, and as the shape to copy for the next wave.

⚠︎ **Two of the five never used this procedure.** Lanes D and E ran directly in the primary tree
against the shared index. Lane E's summary raises that as an **unresolved blocker for whoever
orchestrates the next wave**: two lanes committing into one index can cross-stage each other's work,
and *staging* by explicit path does not prevent it — only **committing** by explicit pathspec
(`git commit -- <paths>`) or serializing primary-tree lanes does. In its own words, that lane
"escaped by timing, not by control." Treat § 7's merge-order guidance as necessary but not
sufficient until this is settled.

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

**The primary tree's `.pytest-temp` is shared too, and it produces phantom failures.** § 5 notes
that `--basetemp=.pytest-temp` is *relative*, so lane worktrees do not collide. That protects lanes
from each other — it does not protect the **primary tree** from two sessions running the suite in it
at once, which is exactly what happens when several lanes reach their § 7b verification together.
Measured by Lane C immediately after merging: one failure,

```
FAILED tests/test_aa4_suite_structural_map.py::test_a_crlf_golden_is_caught_rather_than_hidden_by_the_reader
E  FileNotFoundError: ...\.pytest-temp\test_a_crlf_golden_is_caught_r0\crlf_governance_map.json
```

— a file another run's basetemp cleanup had deleted mid-test. It passed in isolation, and the full
suite then passed 778/0 on a serial re-run. **A `FileNotFoundError` under `.pytest-temp` is a
collision, not a defect.** Re-run serially before you believe it, and never record the failing count.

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

Verification happens in **two places**, because neither tree can answer both questions. Do not skip
the second.

### 7a. In the lane worktree — "did I break anything?"

Run serially (see § 6) and paste the output into the lane summary:

```powershell
Push-Location $Tree
Assert-LaneBinding -Tree $Tree                                   # identifies WHICH repo passed

& .\.venv\Scripts\python.exe -m pytest -q                        # compare to YOUR baseline, not 765
& .\.venv\Scripts\python.exe -m pytest -q -p tests.aa4_suite_netblock   # identical count
& .\.venv\Scripts\python.exe -m ruff check <files you edited>

git status --short                                               # only your intended changes
git log --oneline $Base..HEAD                                    # your commits, nothing else
Pop-Location
```

**The bar here is your own before/after delta, not 765** — see § 1a. Capture the count and the
failing-test list *before* your first edit, and show that after your change the count rose by
exactly the tests you added and no new test fails. Lane A's actual record: `719 collected / 5
failed` → `721 collected / 4 failed`.

### 7b. In the primary tree, after merge — "does it meet the acceptance criterion?"

The `765 + your tests, 0 failed` criterion in each lane spec is only checkable here, because 46 of
those 765 tests read untracked or gitignored content that exists only in this tree. Run § 8's merge
first, then the commands at the end of § 8.

**The protected-worktree baseline is also a primary-tree claim.** A lane worktree starts clean, so
"7 modified / 248 untracked" is not observable there. Verify it in the primary tree after merge:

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
# lane-a already merged at 5ec76de811
git -C $Repo merge --no-ff debt/lane-c            # gate + T-6-84 row
git -C $Repo merge --no-ff debt/lane-d            # sibling rows -- resolve against C's result
```

When C/D conflicts on the frontmatter list: **keep both lanes' row changes**. The resolved
`open_threats:` is the original six minus whatever each lane actually closed, and `threats_open:`
must equal its length. Never resolve by taking one side wholesale — that silently reopens or
falsely closes the other lane's threat.

**What actually happened — D landed first, not C.** The order above is a preference, not a
guarantee; lanes finish when they finish. Lane D merged at `df191bf889`/`1659dd11f7` and Lane C
merged second at `25d92e4717`. The collision was real and confined **entirely to the frontmatter** —
three conflicts (the counters, `remediation_note` + `open_threats`, and `remediated_threats`). The
register **body auto-merged cleanly**, because each lane edited only its own rows, which is what
that discipline buys you. Resolution, for the record:

| Field | HEAD (D) | Lane C | Resolved |
|---|---|---|---|
| `threats_closed` | 78 | 74 | **79** — both lanes' closures, not either count |
| `threats_open` | 1 | 5 | **0** |
| `open_threats` | `[T-6-84]` | `[T-6-20…T-6-70]` | `[]` |
| `remediated_threats` | D's five | C's one | **all six**, plus T-6-52 |

Note that **neither side's counters were usable as written** — each was computed against a base the
other had already moved. Recompute from the rows; do not pick a number. Then verify arithmetically
before committing: `closed + accepted + open == threats_total`, and `len(open_threats) ==
threats_open`. Lane C ran exactly that check and it is two lines of `yaml.safe_load`.

**If your lane closes the last open row, stop there.** `threats_open: 0` does not authorise you to
set `status: verified` or tick § Sign-Off. That is a phase-level determination for the plan author
or the developer, and CLAUDE.md's human-checkpoint rule covers it. Record that it is outstanding.

**After the last merge, re-run the full suite in the primary tree** with the primary venv. Lanes were
verified in isolation; the merged result was verified by nobody until you do it:

```powershell
& "$Repo\.venv\Scripts\python.exe" -c "import hayes_verify;print(hayes_verify.__file__)"  # primary src
& "$Repo\.venv\Scripts\python.exe" -m pytest -q
& "$Repo\.venv\Scripts\python.exe" -m pytest -q -p tests.aa4_suite_netblock
```

**Any merge that adds a `-text` pin needs a byte rewrite in this tree.** A `-text` entry changes how
*future* checkouts materialise a path; it does nothing to a file already sitting on disk in CRLF
from an earlier checkout. So after merging such a lane, rewrite every newly-pinned path to LF in
Python — never `git checkout --` (T-1-11) — then re-run the suite. Measured after Lane A's merge:
the suite failed on exactly this, with `aa4_suite_governance_map.json` still at 172 CRLF, and
passed once rewritten:

```powershell
& "$Repo\.venv\Scripts\python.exe" -c @"
import pathlib
for rel in (<the paths the merged lane pinned>):
    p = pathlib.Path(rel); b = p.read_bytes()
    if b.count(b'\r\n'): p.write_bytes(b.replace(b'\r\n', b'\n'))
"@
```

**Expect a phantom ` M` afterwards.** `git status` will list a rewritten path as modified while
`git diff` reports no change — a stale index stat-entry, not a content difference. Confirm it is
phantom rather than assuming it, then clear it:

```powershell
git -C $Repo diff --numstat -- <path>          # empty == no content change
git -C $Repo hash-object <path>                # must equal the index and HEAD blob:
git -C $Repo ls-files -s <path>
git -C $Repo add <path>                        # stages nothing; clears the stat cache
git -C $Repo diff --cached --numstat           # empty == confirmed nothing staged
```

This happened twice during Lane A and once made the protected baseline read 8 modified instead of
7. It resolves to 7 with no commit.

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
| Lane suite collects 719, not 765, with 4–5 failures on a tree you have not touched | Expected — see § 1a | Record your own before/after delta. Do not "fix" the pre-existing failures inside an unrelated lane. |
| A brand-new worktree shows **6** failures, two of them `*_WORKTREE_DRIFT` / `worktree_matches_head` | CRLF-on-checkout plus an unrefreshed index — § 1a-bis | Run any git command in the tree and re-measure. They clear without an edit. Do not attribute their disappearance to your change. |
| `FileNotFoundError` under `.pytest-temp` in the **primary** tree | Another session's suite sharing the same relative basetemp — § 6 | Re-run serially. Passing in isolation confirms it. Never record the collided count. |
| `git status` shows ` M` on a path you rewrote to LF, but `git diff` shows nothing | Stale index stat-entry after a `-text` pin | Confirm with `git diff --numstat` and `hash-object` vs `ls-files -s`, then `git add` the path — it stages nothing. § 8. |
| The suite fails right after merging a lane that added a `.gitattributes` pin | The pinned file is still CRLF on disk from an older checkout | Byte-rewrite the newly-pinned paths in Python, per § 8. |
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
