---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-12T00:00:00Z
plan: 51-39
round: R4
base: f90482c592087b5d11f40dcbe6fe9537c402bdff
head: ab7ff2c5a47af4d08984105d414723f10d502135
depth: deep
files_reviewed: 6
files_reviewed_list:
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-47-AMEND-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-47-PRECONDITION-B-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md
findings:
  critical: 0
  warning: 1
  info: 6
  total: 7
status: issues_found
---

# Phase 51: Code Review Report (plan 51-39, round R4 of the 51-29 loop)

**Reviewed:** 2026-11-12. The diff is f90482c592..ab7ff2c5a4, limited to the six paths that the
CR5129R3 fixes (51-45, 51-46, 51-47) touch or create. I read each path with `git diff B H --
<path>` and at HEAD. The worktree equals HEAD for all six. The git-diff fallback was not used.
`51-RED-OBSERVATIONS.md` (R51-130), the SUMMARYs, plans 51-45..51-47, `51-44-AMEND-CHECK.py.txt`
and `51-38-AMEND-CHECK.py.txt` are out of scope. I read them only for context.
**Depth:** deep
**Files Reviewed:** 6
**Status:** issues_found

## Summary

I found no Critical defect. Each fix does what its ruling names:

- 51-45 does what R51-163, R51-164 and R51-171 name.
- 51-46 does what R51-165, R51-166 and R51-171 name.
- 51-47 does what R51-161, R51-162, R51-167, R51-168, R51-172, R51-173 and R51-174 name.

As the tree stands, none of the findings below would make a 51-30, 51-40, 51-09, 51-10 or 51-11
step fail. Findings that could make a step fail would do so only in the safe direction (a stop),
and only under a condition that does not hold today.

The one Warning concerns what the new (b) command does *not* check. The per-round heading-count
match (R51-172) covers only the earlier rounds. So if the highest round's frontmatter undercounts
its own Criticals, (b) passes. I measured this on a synthetic phase.

The developer disposes of each finding, and none is marked as recommended. I did not re-file:

- R51-152: the "newest" selections at 51-30 :251, 51-39 :181 and 51-40 :102-103.
- R51-153: 51-40 :32, :96 and :229.
- R51-167: the stale pins of `51-44-AMEND-CHECK.py.txt`.

Read-only measurements I ran. The interpreter was `./.venv/Scripts/python.exe`. I ran no pytest,
no real build and no real rehearsal. Scratch files went only under the session scratchpad with an
`r4-` prefix.

- `51-28-REHEARSAL.py.txt --self-test` printed `SELF-TEST 87/87`.
- `51-31-BUILD-CHECK.py.txt --self-test` printed `SELF-TEST 31 passed`.
- `51-47-AMEND-CHECK.py.txt --self-test` printed `SELF-TEST 15/15` and exited 0.
- `51-47-AMEND-CHECK.py.txt --base b4546c2879` printed `AMEND CHECK True [('51-30-PLAN.md', 260,
  [135, 136, 137]), ('51-40-PLAN.md', 232, [62, 64, 105, 107, 109, 120])]` and exited 0. That
  run includes the driver's real `--self-test` at HEAD.
- `51-47-PRECONDITION-B-CHECK.py.txt` printed eleven `case ok` lines, `ROUNDS [1, 2, 3] CRITICAL
  LINES [1, 1, 1] HIGHEST ['0'] EARLIER CRITICAL IDS [[], []] UNRULED []` and `PRECONDITION B
  CHECK 11/11`, and exited 0. This was before this report existed.
- I extracted the exact :137 command from the raw bytes of 51-30 and ran it through Git Bash with
  `PH=.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling`. It printed
  `ROUNDS [1, 2, 3] ... UNRULED []`, then `PRECONDITION B True`, and `EXIT=0`. So the bash quoting
  and the MSYS argument transport of the one-liner work as written. The code holds no `$`, no
  backtick, no `"`, no `!` and no backslash before `$`, backtick, `"`, `\` or a newline.
- `git log -1 -- 51-28-REHEARSAL.py.txt` is `59e1c67ca5... fix(51-46): ...`. This equals the 51-40
  :107 pin and the amend check's `DRIVER_COMMIT`.
- Porcelain was 268 before this report was written. It is 269 while this report is uncommitted.
- `git status --porcelain -z --untracked-files=all` lists 292 entries. A `sha256sum` over every
  listed path that is a file succeeded for all of them, so no listed file is locked today.

Checks that held, so no finding was filed for them:

- **51-46 driver guard and spurious failure at the 51-40 re-run.** I looked for anything the
  driver, its legs, git or Python writes inside this worktree during a run, because the new guard
  would catch it. I found none:
  - Every child runs `venv python -B` with `PYTHONDONTWRITEBYTECODE=1` (`_env`, `:651-654`;
    `venv_run`, `:688-696`), so no `__pycache__` is written. `__pycache__/`, `.pytest_cache/` and
    `.pytest-temp/` are ignored in any case (`.gitignore:2,3,9`), and `--untracked-files=all`
    without `--ignored` does not list ignored paths.
  - pytest, its cache and the configured basetemp run with `cwd` = the clone. `refusal` →
    `clones_problem` (`:263-271`) refuses a `--clones` path inside the repository.
  - The probe confirms that `REPO_ROOT` is the clone before any `write-packet` or
    `write-rehearsal` write.
  - 51-40 :136 redirects the driver's output to `<SP>`, which is outside the repository.
  - `git status` and `git clone --local` write only under `.git/`, never to work-tree files.
  - The `src/hayes_verify/evaluator_families/` untracked directory is imported with `-B`.
- **The driver's new code paths fail closed.**
  - A non-UTF-8 path raises `UnicodeDecodeError`, which is a `ValueError`, and becomes a
    `LegError`.
  - A file that is locked or that vanishes raises `OSError`. That is `REHEARSAL REFUSED` (exit 2)
    at start and a `FAIL PORCELAIN` reason at a check.
  - A failure at a check adds a reason but no new `PORCELAIN` line, so the 51-40 predictions
    (`:65-66`) still read three count-only lines.
- **`N0_LITERAL_RE = (?mi)^\s*n0\b.*=\s*\d+` (`:167`).** It matches the indented mutant and not
  `n0 = len(start)`. The source case at `:1234` still finds no literal in the committed driver.
- **51-45 (`51-31-BUILD-CHECK.py.txt`).**
  - `existing_outputs` runs after `distinct_problem` and before any `subprocess.run`, and it
    deletes nothing.
  - `import_root_refusal` runs in `main` before dispatch. A failed import is a refusal.
  - Child `IMPORT ROOT` lines are echoed before each `CHILD <n> EXIT` line.
  - The two R51-171 fixture edits change only argument paths.
- **51-47 amend check.**
  - `driver_total_problems` compares the driver's last non-empty line, after removing CR, with
    `DRIVER_TOTAL`.
  - It also fails on a non-zero exit and on a work-tree driver that differs from HEAD (R51-174).
  - `run_driver_self_test` runs the work-tree driver and then checks it against HEAD, so a dirty
    driver cannot pass unseen.
- **51-30 :135-137 and 51-40 :62, :64, :105, :107, :109, :120.** All nine edits are mid-line and
  line-neutral (260 and 232 lines unchanged). The 51-40 pins match the measured driver commit and
  total.
- **(b) parses this round correctly.** This file has one `critical:` frontmatter line, reading 0,
  and no Critical heading. No body line starts with two spaces and `critical: `. Its round number
  4 parses from the `-R4` suffix. After this file is added, the :137 command reads round 4 as the
  highest round.

## Warnings

### CR5129R4-W1: precondition (b) count-matches Critical headings in earlier rounds only, so a highest round that undercounts its own Criticals passes

**File:** `51-30-PLAN.md:137`, the (b) code. `ids = [... for x in t[:-1]]` and `all(len(ids[k]) ==
int(v[k][0]) for k in range(len(ids)))` cover every round except the last. The highest round is
checked only through `v[-1] == ['0']`, which is its frontmatter value. The same gap exists in
`51-47-PRECONDITION-B-CHECK.py.txt:84-99`, whose four synthetic phases include no highest round
that has a Critical heading and `critical: 0`.

**Issue:** The highest round is the round whose Critical count gates F. Its Critical count is read
only from the line it writes about itself. R51-172 added the heading-count match because "a
heading it cannot parse fails (b) instead of passing with no ids". The same reasoning applies most
strongly to the highest round, but the match stops one round short. R51-172's question named
"each earlier round", so the code matches the ruling as asked. The highest round was not part of
that question.

**Failure scenario (measured):** I built a synthetic phase in the scratchpad with round 1
`critical: 0` and round 2 `critical: 0` plus a `### CR5129R2-C1: ...` heading. The :137 code
printed `PRECONDITION B True` and exited 0. The same miscount in an earlier round printed
`PRECONDITION B False` and exited 1. So a reviewer frontmatter slip in the final round, such as a
Critical filed in the body while the frontmatter keeps 0, passes both (b) and 51-39's loop-end
check. 51-39 :171 and :181 read only the frontmatter. 51-39's `UNRULED` script would still require
the id to appear in the rulings, but a ruling such as `Accept` or `Not ruling now` would satisfy
that script.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None today. Round 1, R2, R3 and this round have
no Critical heading and read 0. The gap matters only if some round's frontmatter undercounts its
own Criticals. In that case 51-30 Task 2 precondition (b) passes when it should stop. 51-40 check
3 reads the frontmatter only, so it would pass too.

**Fix:** Options for the developer:

1. Leave as ruled. Record that the highest round's Critical headings are checked by hand at 51-30.
2. A line-neutral edit of the :137 code so that the count match covers every round (`t`, not
   `t[:-1]`, for the count). The id-in-rulings test stays on earlier rounds only. A synthetic k=5
   case and its disarm leg would go into `51-47-PRECONDITION-B-CHECK.py.txt`. This changes the
   pinned 957 bytes and sha256 and `B_CODE` in `51-47-AMEND-CHECK.py.txt`, so the plan would need
   a new amend check.
3. Add only a separate hand check to the 51-30 dispatch prompt: the highest round shows no `###
   CR5129R<n>-C` heading.

## Info

### CR5129R4-I1: an earlier Critical counts as "ruled" when its id merely appears in the rulings file

**File:** `51-30-PLAN.md:137`. `u = [i for x in ids for i in x if not re.search(re.escape(i) +
r'\b', r)]`.

**Issue:** The test is that the id appears somewhere in `51-RULINGS-EXECUTE.md`. It does not test
that a ruling disposed of the id, or that it is a `Fix before F` ruling whose plan has a SUMMARY.
A recorded question that names the id counts, even if its answer was `Not ruling now`. This
matches R51-162's selected option ("must appear in 51-RULINGS-EXECUTE.md"). The trailing `\b`
correctly keeps `-C1` from matching `-C10`.

**Failure scenario (measured):** In a synthetic phase, round 1 had `critical: 1` and a Critical
heading for CR5129-C1, round 2 read 0, and the rulings file held only `**Question as asked:** how
is CR5129-C1 disposed?` with `**Option selected:** Not ruling now`. The :137 code printed
`PRECONDITION B True`.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None while R51-169 is followed. 51-40 check 5
(`:105`) catches only an open `Fix before F`. A Critical left at `Not ruling now` would pass (b)
and check 5, but the developer's ruling process would not normally leave a Critical in that state.

**Fix:** None required, because this is as ruled. If wanted, name it in the 51-30 dispatch prompt:
"for each earlier Critical id, the orchestrator confirms a `Fix before F` disposition whose fix
plan's SUMMARY is committed".

### CR5129R4-I2: the content-digest guard turns any concurrent write to a listed non-ignored file during the ~1 h re-run into a FAIL

**File:** `51-28-REHEARSAL.py.txt:674-685`, `:958-993`; `51-40-PLAN.md:136-138`.

**Issue:** R51-165 makes the driver hash every file that `--untracked-files=all` lists, at start
and at every check. The driver itself writes none of them (see "Checks that held"). But processes
outside the driver can write to them during the run:

- `.vs/` holds Visual Studio state, including a Copilot `SemanticSymbols.db` with `-wal` and
  `-shm` files, `slnx.sqlite` and `.wsuo`. Visual Studio rewrites and locks these while it has the
  folder open.
- `.planning/state.json`, `.planning/milestone.lock` and root `STATE.md` are untracked and are
  written by tooling.
- ` M CLAUDE.md` is open to a developer edit. The memory index records a pending CLAUDE.md swap.

Before R51-165, a content change to any of these left the porcelain lines unchanged. Now it adds
`FAIL PORCELAIN: content changed since start: [...]` and the verdict is `REHEARSAL FAIL`. A file
locked at start gives `REHEARSAL REFUSED`. This is the behaviour R51-165 chose. The plan text does
not tell the developer about it. 51-40 Task 2 says only "do not end the turn while it runs".

**Failure scenario:** During the 51-40 background run, the developer opens the worktree in Visual
Studio or applies the CLAUDE.md swap. The run ends `REHEARSAL FAIL` although every leg passed.
51-40 then stops, and the run must be repeated.

**Measured today:** `.vs/` files were last written 2026-08-28, `.planning/state.json` 2026-09-17,
`.planning/milestone.lock` 2026-09-15 and root `STATE.md` 2026-08-24. All 292 listed paths are
readable. `.claude/settings.local.json` and `.claude/scheduled_tasks.lock` are ignored, so they are
not listed.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** Only 51-40 Task 2, only if something writes to a
listed file during the run, and only in the safe direction (a FAIL, not a false OK).

**Fix:** None required. If wanted, the 51-40 dispatch prompt could ask the developer not to edit
the worktree, or open it in an IDE, during the run.

### CR5129R4-I3: the (b) code fails closed, by traceback, on a stray glob match, and fails on any body line that starts with two spaces and `critical: `

**File:** `51-30-PLAN.md:137`. These parts of the code: `num = lambda f: int(re.fullmatch(...).group(1) or 1)`,
`glob '51-29-REVIEW*.md'` and `c = [len(re.findall(r'(?m)^  critical: ', x)) ...]`.

**Issue:**
- The glob matches any `51-29-REVIEW*.md`, but `num` accepts only `51-29-REVIEW.md` and
  `51-29-REVIEW-R<n>.md`. Any other match, such as a redirected or draft review file, makes
  `re.fullmatch` return None. The code then exits 1 with an `AttributeError` traceback. It does
  not print `PRECONDITION B False`. The memory index records that re-reviews have been redirected
  to new paths before.
- The critical-line count reads the whole file, not just the frontmatter. A round body that quotes
  its frontmatter in a fenced YAML block makes the count 2.

**Failure scenario (measured):** A synthetic phase with an extra `51-29-REVIEW-R2-draft.md` exited
1 with `AttributeError: 'NoneType' object has no attribute 'group'`. A round whose body quoted the
frontmatter critical line in a fenced YAML block printed `PRECONDITION B False`.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None today. Only the three canonical round files
exist, plus this one, and none has such a body line. Either case would stop 51-30 Task 2 (b) in
the safe direction.

**Fix:** None required. If wanted, the 51-30 and 51-39 dispatch prompts could tell reviewers not to
repeat the frontmatter's critical line in the body, and not to create other `51-29-REVIEW*.md`
names.

### CR5129R4-I4: the committed (b) harness mixes a live-state case with its synthetic cases, and checks bash quoting statically

**File:** `51-47-PRECONDITION-B-CHECK.py.txt:59-62`, `:126-129`, `:156`.

**Issue:**
- Case 4, "this phase's rounds pass (b)", runs the code over the live phase directory. Exit 0
  requires all eleven cases. So while any round in the loop is the highest and reports a Critical,
  the harness that T-51-410 and T-51-411 cite prints `10/11` and exits 1. That happens even though
  the synthetic behaviour it enforces is unchanged.
- Case 3, "passes through bash double quotes unchanged", is a byte inspection. The code is run with
  `subprocess.run([sys.executable, "-B", "-c", code, dir])` and never through bash. It also does
  not reject `!`, which history expansion acts on in an interactive bash. The code holds no `!`
  today, and the sha256 pin would catch an added one.

**Failure scenario:** If R4 or a later round reported a Critical, re-running the 51-47 harness
during that round would exit 1. A reader could then take the (b) command itself to be broken.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None. No plan in that set runs this harness
(`grep` finds it only in 51-47's plan, its SUMMARY and the rulings). My live run of the exact
:137 bytes through Git Bash passed (see Summary).

**Fix:** None required. If wanted, a later ruled change could print the live-phase case separately
from the synthetic total, and run the extracted command once through `bash -c` with `PH` set.

### CR5129R4-I5: `existing_outputs`'s "or are symlinks" clause is dead, because its paths are already resolved

**File:** `51-31-BUILD-CHECK.py.txt:125-127`, `:98-103`, `:238-243`.

**Issue:** `mode_independent` passes the outputs of `require_outside_repository`, which returns
`Path(out).resolve()`. A dangling symlink resolves to its target path. For that path `exists()` and
`is_symlink()` are both False, so the symlink clause never fires. The child then writes to the
resolved target. No stale file can stand in for a silent child, because the target does not exist,
so R51-163's guarantee holds. Only the docstring overstates what the code does. No self-test case
covers a symlink.

**Failure scenario:** None that passes wrongly.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None. None of those plans runs the build check.

**Fix:** None required. Optionally drop the clause, or test the unresolved argument.

### CR5129R4-I6: 51-30 (a) and the 51-40 / 51-47 driver pins name only the R3 fix set, so any R4 fix plan or driver change makes them stale again

**File:** `51-30-PLAN.md:135`; `51-40-PLAN.md:107`, `:109`, `:120`; `51-47-AMEND-CHECK.py.txt:48-49`,
`:103-104`.

**Issue:** This is the same pattern as CR5129R3-I6:
- (a) lists the SUMMARYs of 51-36..51-38, 51-41..51-44 and 51-45..51-47. It does not name any fix
  plan from 51-48 onward.
- 51-40 pins driver `59e1c67ca5` and `SELF-TEST 87/87`.
- The 51-47 amend check requires the driver's last commit subject to start `fix(51-46):`.

**Failure scenario:**
- If this round's findings lead to a fix plan that is not named in (a), (a) does not stop 51-30.
  Only R51-169's "no `--gaps-only` while a fix plan lacks a SUMMARY" closes that gap.
- If a fix touches the driver, 51-40 checks 6 and 7 stop, and `51-47-AMEND-CHECK --base` reports
  driver pin problems. Both are in the safe direction.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None while R51-169 is followed and no R4 fix
touches the driver.

**Fix:** None required. If R4 fixes are ruled, the routes question could name (a) and the 51-40
pins, as R51-161 and R51-168 did.

---

_Reviewed: 2026-11-12_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
