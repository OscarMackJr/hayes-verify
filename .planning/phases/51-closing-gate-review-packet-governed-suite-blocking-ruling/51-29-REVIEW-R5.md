---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-14T00:00:00Z
plan: 51-39
round: R5
base: e59b42f2b0676ffa8a4c0e998cbad428ebf1dd49
head: 181aed7c93d4386b6e968ea35b0bd6a464decacd
depth: deep
files_reviewed: 5
files_reviewed_list:
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-49-PRECONDITION-B-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-40-PLAN.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-50-AMEND-CHECK.py.txt
findings:
  critical: 0
  warning: 2
  info: 4
  total: 6
status: issues_found
---

# Phase 51: Code Review Report (plan 51-39, round R5 of the 51-29 loop)

**Reviewed:** 2026-11-14. The diff is e59b42f2b0..181aed7c93, limited to the five paths that the
CR5129R4 fixes (51-48, 51-49, 51-50) touch or create. I read each path with `git diff B H --
<path>` and at HEAD. The git-diff fallback was not used. The SUMMARYs, plans 51-48..51-50,
`51-RULINGS-EXECUTE.md` R51-175..R51-193 and `51-29-REVIEW-R4.md` were read for context only.
**Depth:** deep
**Files Reviewed:** 5
**Status:** issues_found

## Summary

I found no Critical defect. Each fix does what its route ruling names:

- 51-48 does what R51-187 names (dead symlink clause dropped, docstring corrected, one source case
  plus one in-memory leg; `SELF-TEST 33 passed`).
- 51-49 does what R51-182, R51-183, R51-185 and R51-186 name, read as R51-193 keeps.
- 51-50 does what R51-181, R51-184, R51-188, R51-191 and R51-192 name.

As the tree stands, none of the findings below would make a 51-30, 51-40, 51-09, 51-10 or 51-11
step fail. No round holds a Critical, so the two Warnings describe fail-open paths that need a
Critical to exist before they can matter.

The two Warnings are both about the new (b) code and its harness:

- W1: the Critical ids that (b) collects are not tied to their round and not checked for
  uniqueness. One Fix-before-F record can therefore stand for a Critical of a different round, or
  for two Criticals of one round. I measured this.
- W2: no harness case proves that the heading and the Fix-before-F option line must sit in the
  same disposition section. An in-memory mutant that tests them independently passes all eleven
  synthetic phases. That is the property T-51-425 cites the harness for.

Read-only measurements. The interpreter was `./.venv/Scripts/python.exe`. I ran no pytest. My one
probe script lived only in the session scratchpad (`v51-r5-probe.py`). It loaded the 51-49 harness
into memory and ran the extracted :137 code over synthetic phases in a temporary directory.

- `51-49-PRECONDITION-B-CHECK.py.txt` printed 23 `case ok` lines, then `LIVE ROUNDS [1, 2, 3, 4]
  STRAY [] CRITICAL LINES [1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[], [], [], []] UNRULED []`,
  `LIVE PRECONDITION B True (exit 0)` and `PRECONDITION B CHECK 23/23`, and exited 0 (about 2.5 s).
  This was before this report existed.
- `51-50-AMEND-CHECK.py.txt --self-test` printed `SELF-TEST 21/21` and exited 0.
- `51-50-AMEND-CHECK.py.txt --base e59b42f2b0` printed `AMEND CHECK True [('51-30-PLAN.md', 260,
  [135, 137]), ('51-40-PLAN.md', 232, [138])]` and exited 0. That run includes the driver's real
  `--self-test`, which printed `SELF-TEST 87/87` when I ran it alone.
- `51-31-BUILD-CHECK.py.txt --self-test` printed 33 `ok:` lines and `SELF-TEST 33 passed`, exit 0.
- `git log -1 -- 51-28-REHEARSAL.py.txt` is `59e1c67ca5... fix(51-46): ...`. This equals the 51-40
  :107 pin and the amend check's `DRIVER_COMMIT`.
- Porcelain was 268 before and after the probe. It is 269 while this report is uncommitted.
- None of 51-09, 51-10, 51-11, 51-30 or 51-40 runs `51-49-PRECONDITION-B-CHECK.py.txt`,
  `51-50-AMEND-CHECK.py.txt` or `51-31-BUILD-CHECK.py.txt` (grep). 51-30 runs the :137 code
  itself.

Checks that held, so no finding was filed for them:

- **(b) failure modes now fail as `PRECONDITION B False`, without a traceback.** A stray name, no
  round file at all (`h = v[-1] if t else []`), a missing frontmatter, a BOM before `---`, a
  duplicated round number (`R5` and `R05`, or `REVIEW.md` and `-R1`), and `.MD` or lower-case names,
  which the Windows glob matches case-insensitively. Each fails closed. `and` short-circuits, so
  `int(v[k][0])` runs only after `c == [1] * len(t)` holds.
- **CRLF round files and a CRLF rulings file** pass as LF ones do, because text-mode `open` turns
  `\r\n` into `\n` (probe P10).
- **The real ruling-record shape is accepted.** I took the real `## R51-175, CR5129R4-W1
  disposition (` section from the rulings file and changed only the id to a `-C1` id. (b) then
  accepted it as the ruling for an earlier Critical (probe P5). The harness's synthetic `section()`
  is not shaped to fit in a way that hides a real-record failure.
- **`re.split(r'(?m)^(?=## )', r)`** does not split at `### ` subsections. The trailing
  ` disposition \(` keeps a `-C1` id from matching a `-C10` heading.
- **51-50 amend check.** `REPL_137` embeds `command(B_CODE)`, so `--base` fails on any other :137
  bytes. `B_SHA256` agrees with the 51-49 harness's pin. `check_lines` limits 51-30 to `[135, 137]`
  and 51-40 to `[138]`. `pin_line_problems` re-pins :62, :64, :107, :109 and :120 as R51-191 rules.
  A wrong `--base` fails on the needles.
- **51-48.** `existing_outputs` has one caller, `mode_independent` (`:242`), whose paths come from
  `require_outside_repository`. So the new docstring is true. Behaviour is unchanged.
- **51-40 :138** is mid-line and line-neutral (232 lines). It leaves the FAIL branch as R51-192
  rules.
- **This file parses under (b).** It has one `critical:` frontmatter line, reading 0, and no
  Critical heading. Its round number 5 parses from the `-R5` suffix.

## Warnings

### CR5129R5-W1: (b) does not tie a Critical id to its round or require it to be unique, so one Fix-before-F record can stand for another round's Critical, or for two Criticals

**File:** `51-30-PLAN.md:137`, the (b) code. These parts:
`ids = [re.findall(r'(?m)^### (CR5129(?:R[0-9]+)?-C[0-9]+)\b', x) for x in t]` and
`u = [i for x in ids[:-1] for i in x if not any(...)]`.

**Issue:** The id pattern accepts any round prefix in any round file, and `u` tests each id string
against the rulings file. Nothing checks that:

- the ids in round n carry round n's prefix (`CR5129-C` for round 1, `CR5129R<n>-C` after that), or
- the ids are distinct within a round and across rounds.

R51-183's purpose is that every earlier-round Critical has its own Fix-before-F ruling. Under this
code a ruling can serve two Criticals.

**Failure scenarios (measured, probe P3, P3b, P3c):**

- Round 1 files Critical `CR5129-C1`, and it is ruled Fix before F. Round 2 finds the fix incomplete
  and re-files the finding under its original id, `CR5129-C1`, with `critical: 1`. Round 3 reads 0.
  No ruling is ever asked for round 2's Critical. (b) printed `PRECONDITION B True` and exited 0.
  Re-filing an open finding under its original id is ordinary reviewer behaviour.
- Round 2 has `critical: 2` but both headings read `CR5129R2-C1`, a typo for C2. One section for C1
  is the only ruling. (b) printed `PRECONDITION B True`.
- The round 2 file holds `CR5129R7-C1`, a wrong-round prefix. (b) passes on a section for that id.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None today. No round holds a Critical. If a later
round reuses an id, 51-30 Task 2 precondition (b) passes when it should stop. 51-40 check 5 catches
only an open `Fix before F`, so it does not stop it either.

**Fix:** Options for the developer:

1. A line-neutral edit of the :137 code. It adds round-prefix and uniqueness terms to `ok`, for
   example:
   `and all(re.fullmatch(('CR5129' if n[k] == 1 else 'CR5129R' + str(n[k])) + '-C[0-9]+', i) for k in range(len(t)) for i in ids[k]) and all(len(set(x)) == len(x) for x in ids)`.
   The round-prefix rule makes ids distinct across rounds as well. It adds no `$`, backtick, `"`
   or `!`. Synthetic cases and disarm legs go into a (b) harness. `B_CODE`, its length and sha256
   change, so a new amend check is needed, as under R51-188.
2. Accept, and add a hand check to the 51-30 dispatch: each round's Critical headings carry that
   round's prefix and no id repeats.

### CR5129R5-W2: no harness case proves that the Fix-before-F option line must sit in the section the id heads; a mutant that checks the two independently passes all synthetic phases

**File:** `51-49-PRECONDITION-B-CHECK.py.txt:50-61` (the `DISARM` legs) and `:161-197`
(`make_phase`). Also `51-49-PLAN.md` T-51-425.

**Issue:** R51-183 requires an earlier Critical id to *head* a section whose option line reads
"Fix before F (gap plan)". The code tests both conditions on the same `p`, inside one `any(...)`.
The harness has two separate legs: `heading` disarms the heading test and `option` disarms the
option test. No phase separates "a Fix-before-F option line exists in some section" from "the
id's own section has it":

- k6 has only a Not-ruling-now section.
- k7 has a Fix section headed by another id, and no section headed by this id.

T-51-425 names this harness as the mitigation for "an earlier Critical counted as handled ...
because its disposition is not Fix before F". CLAUDE.md requires the named test to fail if someone
changes the structure. This one would not.

**Failure scenario (measured, probe P6):** I made an in-memory mutant of the code:
`not (any(<heading> for p in q) and any(<option> for p in q))`. It passed every one of the eleven
harness phases (`killed: []`). On a phase where the id's own section reads `"Not ruling now"` and
another id's section reads `"Fix before F (gap plan)"`, the real code printed `PRECONDITION B False`
and the mutant printed `PRECONDITION B True`. The sha256 pin would catch the mutant only until the
next re-pin. In this loop each fix round re-pins `B_CODE`, and the harness is then the only thing
that would notice.

**Effect on 51-30, 51-40, 51-09, 51-10, 51-11:** None. The committed :137 code is correct for this
case. The gap is only in what the harness can prove.

**Fix:** Add a synthetic phase k12 to a (b) harness: `section(200, "CR5129R2-C1", NOT_NOW) +
section(201, "CR5129R2-W1", FIX)`, expected to fail. Add a disarm leg that rewrites the `any(... and
...)` term into the two-`any` form in memory, expected to pass k12. No `B_CODE` change is needed.
Under R51-186 this is a new harness file or an edit of 51-49's, which needs a ruling.

## Info

### CR5129R5-I1: the every-round count matches only canonical `### CR5129...-C<n>` headings; a Critical under the reviewer template's `CR-01` / `BL-01` ids, or at another heading level, passes with `critical: 0`

**File:** `51-30-PLAN.md:137`, the `ids` pattern `^### (CR5129(?:R[0-9]+)?-C[0-9]+)\b`.

**Issue:** R51-182 closed CR5129R4-W1 for headings in this loop's id shape. A highest round whose
frontmatter reads 0 still passes (b) if its Critical uses another shape:

- `### CR-01:` or `### BL-01:`. These are the gsd-code-reviewer agent's own template ids, and its
  instructions call `BL-` equivalent to `CR-`.
- `## CR5129R2-C1:` or `#### CR5129R2-C1:`.
- `### CR5129R2-CR1:` or a lower-case `cr5129`.

Measured, probe P1.0 to P1.5: all six printed `PRECONDITION B True`. The 51-30 prose says "`### <id>:`
Critical headings" and does not define `<id>`. The id shape rests on each dispatch prompt alone.

**Effect:** None today. It needs both a frontmatter slip and a non-canonical heading. If both
happen, 51-30 (b) passes wrongly.

**Fix:** None required. If wanted, the (b) code could also refuse any heading line that matches
`(?mi)^#+ *(?:CR|BL)\S*-C?[0-9]+` but not the canonical pattern. Or the 51-39 dispatch could name
the heading shape as binding, as this round's prompt did.

### CR5129R5-I2: a non-integer `critical:` value in an earlier round still ends (b) in a traceback

**File:** `51-30-PLAN.md:137`, `int(v[k][0])`.

**Issue:** R51-185 removed the traceback for stray names. An earlier round whose frontmatter reads
`critical: one`, `1.0` or `n/a` still raises `ValueError` (probe P4: exit 1, no `PRECONDITION B`
line). This fails closed. It is the same class of fail-closed traceback that CR5129R4-I3 reported,
but on a path that ruling did not name. The highest round's value is compared as the string `'0'`,
so it cannot raise.

**Effect:** None today, and only in the safe direction. 51-30 (b) would stop with a traceback
instead of a `False` verdict.

**Fix:** None required. If wanted, test `v[k][0].isdigit()` before `int(...)` in the same `and`
chain.

### CR5129R5-I3: the 51-40 :138 warning addresses the developer, but the measured writer in this tree is the orchestrator's own context-monitor hook on tracked `.planning/STATE.md`

**File:** `51-40-PLAN.md:138`.

**Issue:** The R51-184 warning tells the developer not to open an IDE or edit files during the run.
But the orchestrator stays in its turn for the whole hour. The memory record of 2026-10-08 measured
the GSD context-monitor hook rewriting the frontmatter of tracked `.planning/STATE.md` at about 75%
context. GSD state helpers also write untracked `.planning/state.json`. The driver's content digest
covers both, so a hook firing during the run gives `REHEARSAL FAIL` with a content reason. Then the
R51-192 FAIL branch stops 51-40. The sentence also sits after the "Run ..." instruction, though it
says "Before it starts".

**Effect:** Only 51-40 Task 2, only if the hook or a `state.*` helper fires during the run, and
only in the safe direction (a FAIL, never a false OK). This is as R51-184 and R51-192 rule.

**Fix:** None required. If wanted, the 51-40 dispatch prompt could have the orchestrator start the
run with low context use, and call no `gsd-sdk` or `state.*` helper until the run ends.

### CR5129R5-I4: 51-30 (a) now names 51-48..51-50, so any R5 Fix-before-F ruling makes it stale again

**File:** `51-30-PLAN.md:135`; `51-50-AMEND-CHECK.py.txt:128-134`.

**Issue:** This is the same pattern as CR5129R4-I6 and CR5129R3-I6. (a) lists fix plans up to
51-50 and does not name any plan from 51-51 onward. The new amend check pins the R4 edits.

**Failure scenario:** If this round's findings get a Fix-before-F ruling, (a) does not name the fix
plans that follow. Only R51-189's ordering stops 51-30 from running before they have a SUMMARY. The
51-50 amend check would then report changed lines on any further 51-30 or 51-40 edit, which is the
safe direction.

**Effect:** None while R51-189 is followed. The driver pins hold, because no R4 fix touched the
driver.

**Fix:** None required. If R5 fixes are ruled, the routes question could name (a) and the amend
check pins, as R51-181 and R51-188 did.

---

_Reviewed: 2026-11-14_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
