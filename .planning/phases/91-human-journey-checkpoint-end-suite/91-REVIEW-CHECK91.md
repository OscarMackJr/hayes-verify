---
phase: 91-human-journey-checkpoint-end-suite
reviewed: 2026-12-18T21:47:48Z
depth: deep
files_reviewed: 1
files_reviewed_list:
  - .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt
findings:
  critical: 0
  warning: 3
  info: 5
  total: 8
status: issues_found
---

# Phase 91: Code Review Report (CHECK91)

**Reviewed:** 2026-12-18T21:47:48Z
**Depth:** deep (a full `git diff --no-index` against CHECK86, plus a trace of every changed constant through its uses)
**Files Reviewed:** 1
**Status:** issues_found

## Summary

I reviewed CHECK91 (`91-PREREG-CHECK.py.txt`, blob 4e908a463f at e1689213c8) against CHECK86
(`86-PREREG-CHECK.py.txt`, which I only read). The diff has 204 insertions and 164 deletions. Every
changed line falls into one of these groups:

- the header;
- the constant block at :213-224;
- `"phase" != "86"` becoming `!= PHASE` (:592) and the synthetic record's phase (:1425);
- `RUN_HEAD_RE` (:342);
- the `P86.` to `P91.` rename;
- the re-run path in `pass_registration` (:1282);
- the five R91-C04 fixture lines (:1706, :1907, :1908, :2154, :2209);
- the six `p91` cases (:2395-2427).

No rule body changed beyond these substitutions. `grep -c 'P86\.'` gives 0. `RUN_HEAD_RE` still has one
capture group, and nothing reads it: ids come from `split(" -- ")`. The R91 alternation is purely additive.
`BASELINE_SHA256` equals the sha256 of `HEAD:86-WREG-END.txt` (`2de8b7ee...af3f`, which I recomputed).
`--self-test` gives `SELF-TEST 157/157`, exit 0.

I found no Critical defects. The weaknesses are in what the self-test still pins after the change. I
checked by mutating constants in memory, loading CHECK91 as a module and running `self_test()`. The
script is `C:/temp/v80-p91/plan/91-rc-probe.py`; it wrote nothing to the repository.

| Mutation (in memory) | Self-test |
|---|---|
| none | 157/157 |
| `P2_REL` (and `PASS2_ALLOWED`) pointed back at `PH86/86-PREREG-PASS2.json` | **157/157** |
| `RUN_RULINGS` pointed at `PH86/86-RUN-RULINGS.md` | **157/157** |
| `RECORD_FILES = (PH86 + "/91-PREREG.json",)` | **157/157** |
| `RECORD_FILES` with the checker added back | 156/157 (`p91 freeze names the record alone` fails) |

Leftover v7.2 references that the code actually executes are limited to the self-test's synthetic paths:

- `PH86/86-OTHER-RULINGS.md` at :1702 is still a path that differs from `RUN_RULINGS`, so the case keeps
  its meaning.
- `PH86/synthetic-absent-pass-dir` at :2184 and :2213 is synthetic.
- `PH86/86-FIXED-LEDGER.json` at :1825 matches 91-05's chosen `fixed_ledger_path`.

None of these binds a runtime path to the wrong record.

## Warnings

### CR91C-WR-01: After R91-C04, no self-test case pins `P2_REL`, `RUN_RULINGS` or the directory of `RECORD_FILES`

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:1907`, `:219-224`
**Issue:** In CHECK86, the pass-2 fixture held `p2_rel` as an independent literal
(`PH86 + "/86-PREREG-PASS2.json"`). The fixture's `allowed_paths` had to equal `list(PASS2_ALLOWED)`
(record_problems :653-655), so a wrong `P2_REL` made the pass-2 cases red. R91-C04 replaced that literal
with `p2_rel = P2_REL` (:1907). The fixture now derives from the constant it was checking, and the pin is
gone. `w_rel` (:1908) is still a literal, so it still pins the weights path, but no other line pins `P2_REL`.

The same gap covers `RUN_RULINGS`: the fixtures use the constant everywhere. It also covers the directory
of `RECORD_FILES`: `p91 freeze names the record alone` only checks `endswith("/91-PREREG.json")`. The probe
above shows that all three can be pointed back at Phase 86 with the self-test still at 157/157.

The edit was ruled (R91-C04, "Re-point the five fixture lines"). That ruling covers making the five lines
agree with the constants. It does not say that the constants themselves stay pinned, and in this file they
do not.

**Fix:** Add a separate `p91 paths` case, built RED first against CHECK86's values. This adds a case and
does not change the ruled lines.
```python
case("p91 paths",
     [P2_REL, RUN_RULINGS, *RECORD_FILES, PASS2_ALLOWED[2]],
     sorted([PH91 + "/91-PREREG-PASS2.json", PH91 + "/91-RUN-RULINGS.md",
             PH91 + "/91-PREREG.json", PH91 + "/91-ASSIGNMENT-WEIGHTS-PASS2.json"]))
```
In this module `PH91` is itself a literal, so its value is pinned as well.

### CR91C-WR-02: `p91 freeze names the record alone` copies an expression from `run_freeze` and never runs `run_freeze`

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:2414-2417` (against `run_freeze` :1060-1083)
**Issue:** The case builds `sorted("A\t" + f for f in RECORD_FILES)` again inside the self-test and checks
its length and suffix. It is really a test of the `RECORD_FILES` constant. It says nothing about how
`--freeze` behaves. `run_freeze` has no `gitf` seam: it calls `git`/`gout` directly and reads the working
tree through `disk_record()`. So no self-test case reaches it. That stays true after 91-04 changed what
`FREEZE_OK` means: CHECK86 could never print it, and in CHECK91 it is meant to print `FREEZE_OK` for the
first time.

Any of these changes would leave the self-test green:

- a different `want_ns` comparison;
- dropping `blob_eq`;
- an `anc` check that no longer requires FROZEN1 to descend from the record commit.

The plan's threat row T-91-30 ("the new behaviours pass vacuously") is met for the constant, not for the
freeze behaviour. The case label claims that behaviour.

**Fix:** Give `run_freeze` the same seam that `run_freeze_pass2` already has: `gitf["log_adds"]`,
`gitf["name_status"]`, `gitf["rev_list"]`, `gitf["show"]`, `gitf["diff_quiet"]`, plus a `read` hook for
the record. Then add cases that drive it over `syn_gitf`-style seams:

- one `A` line for the record gives `FREEZE_OK`;
- a second `A` line (the checker) gives no `FREEZE_OK`;
- a working-tree record that differs from FROZEN1 gives `BLOB_EQUAL False`.

If that is out of scope for v8.0, rename the case `p91 RECORD_FILES is the record alone`, so it does not
claim to cover `--freeze`.

### CR91C-WR-03: CHECK91 no longer binds its own bytes in any mode; integrity rests on plan-level commands

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:220`, `:1073-1080`, `:997-1049`
**Issue:** In CHECK86, `RECORD_FILES` named the checker. `run_freeze` therefore required the record commit
to add the checker, and `BLOB_EQUAL` required the working-tree checker to equal its bytes at FROZEN. That
was the only place the tool tied the judge's bytes to the frozen commit.

With `RECORD_FILES = (PH91 + "/91-PREREG.json",)`, that binding is gone. The change fixes the R2P-01 cause
(FREEZE_OK could never print), and the plan calls it an agent pick. Nothing replaced the binding inside the
tool: `--freeze`, `--check-record` and `--classify` never read or hash `91-PREREG-CHECK.py.txt`. The record
does not need to pin it either: `record_problems` :613 only requires `CLASS72` and `tests/suite_shards.json`.

The checker is now bound only by commands in the plans: 91-05 Task 3 step 6
(`git diff --quiet C91C FROZEN1 -- PH/91-PREREG-CHECK.py.txt`) and 91-07 Step 0 `CHECK91_SAME`. 91-06's
`--classify` runs have no such gate. An edit to CHECK91 after the freeze, committed or not, is invisible
to every mode of the tool.

**Fix:** Bind the checker inside the tool rather than only in the plans. Add `CHECKER_REL = PH91 +
"/91-PREREG-CHECK.py.txt"`. In `run_freeze` and `run_classify`, require all of these:

- `gout("log", "--format=%H", "-1", "--", CHECKER_REL)` is an ancestor of the record's add commit;
- the checker is unchanged between that commit and HEAD;
- the working-tree bytes equal `HEAD:CHECKER_REL`.

Refuse otherwise. Adding `CHECKER_REL` to the record's required `sources` pins (:613) would also do it.

## Info

### CR91C-IN-01: The inherited case "the bound baseline is the v7.1 end-suite node record" is now a tautology

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:2154`, `:2160-2161`
**Issue:** After the R91-C04 edit `bl_rel = BASELINE_REL`, this case compares `BASELINE_REL` with itself.
In CHECK86 the fixture was a literal (`PH83 + "/83-WREG-END.txt"`), which pinned the constant. The new
`p91 baseline pin` case makes up for it with a suffix check and a sha check of the working-tree file, so
nothing escapes. The inherited case is still vacuous, though, and its label (like the other inherited
"v7.1 end-suite record" labels at :2170, :2207, :2218, :2220) now describes the v7.2 record.
**Fix:** Delete the inherited case or turn it into a literal check
(`[BASELINE_REL] == [PH86 + "/86-WREG-END.txt"]`). Relabel "v7.1" as "v7.2" when the labels are next
touched.

### CR91C-IN-02: `p91 sub-id` adds no coverage

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:2418-2420`
**Issue:** It is the same scenario as `red_unregistered` at :1539 (a FAILED node that no list names, in
shard-2), with the same expected `["P91.red_unregistered"]`. All 26 sub-ids are already pinned to `P91.`
through `SUBIDS` and the "no case fires" sweep (:2450). The case was RED against CHECK86 only because the
whole file was renamed. It counts as one of the "six new cases" without testing anything new.
**Fix:** Replace it with a check that uses a different code path, for example that every `SUBIDS` entry
starts with `"P91."`. Alternatively, leave it and stop counting it as new coverage.

### CR91C-IN-03: `RUN_HEAD_RE` still accepts R83/R86 headings in the Phase 91 run-rulings file

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:340-342`, `:352`
**Issue:** The WR-01 rule is that any `## R<digits>-` heading that is not a run-ruling heading is reported.
For Phase 91 the inherited R83/R86 alternatives still pass. An R86 ruling copied into `91-RUN-RULINGS.md`
by mistake would therefore be parsed as valid and could exempt a red, when it should have been reported.
R83 is kept for the self-test fixtures; R86 has no such reason in v8.0. The risk is low, because the file
is orchestrator-written and committed.
**Fix:** Accept `R91` plus the fixture prefix the self-test needs. Alternatively, record in the header that
keeping R86 is an agent pick.

### CR91C-IN-04: The header says "constants only" and leaves out R91-C04; two docstrings still name 86 files

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:15-17`, `:1280`, `:1394`
**Issue:**

- The 91-04 change note at :15 says "constants only". The file also changes five self-test fixture lines
  under R91-C04 and adds six cases, and the note does not cite the R91-C04 ruling file.
- The `pass_registration` docstring at :1280 still says "an all-six pass 2 is 86-PREREG-PASS2.json".
- The `synthetic_rec` docstring at :1394 says "86-PREREG.json's key set".

**Fix:** Append "; five self-test fixture lines (R91-C04, 91-CHECKPOINT-CHECK91-RULING.md)" to the change
note, and point the two docstrings at `P2_REL` and the 91 record.

### CR91C-IN-05: `p91 baseline pin` hashes the working-tree file, not the committed blob

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:2409-2413`
**Issue:** The case reads `ROOT / BASELINE_REL` from disk. The mode it vouches for
(`baseline_pin_refusal`, :982-989) reads the blob at the record's add commit through the seam. Both bind
the same sha, so the pin is sound. But in this protected worktree, a local edit to `86-WREG-END.txt` would
turn the self-test red while `--classify` still accepts the committed blob. A committed-but-different
baseline would be caught only at `--classify` time.
**Fix:** Hash `git show HEAD:<BASELINE_REL>` (`GITF["show"]("HEAD", BASELINE_REL)`), or call
`baseline_pin_refusal("HEAD", GITF)` and expect `None`.

---

_Reviewed: 2026-12-18T21:47:48Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
