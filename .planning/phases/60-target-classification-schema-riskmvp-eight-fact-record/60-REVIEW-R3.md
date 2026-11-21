---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
reviewed: 2026-11-21T19:26:04Z
depth: deep
files_reviewed: 7
files_reviewed_list:
  - schemas/ems_v2_target_classification.schema.json
  - tests/test_ems_v2_target_questions.py
  - tests/test_ems_v2_target_classification.py
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-QUESTION-SHEET.md
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-FINDING-UNDEFINED-FACTS.md
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EFACT02-RULING.md
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-06-PLAN.md
findings:
  critical: 0
  warning: 1
  info: 5
  total: 6
status: issues_found
---

# Phase 60: Code Re-Review Report (R3)

**Reviewed:** 2026-11-21T19:26:04Z
**Depth:** deep
**Files Reviewed:** 7. The scope was given explicitly with `--files`. No git-diff fallback was used.
**Status:** issues_found
**HEAD:** `a13735d08fc20f02c9debcb83a2362993294c298`

## Summary

This re-review covers the seven files of `60-REVIEW-R2.md` after plan 60-12, which R60E-02 ("Gap-close all four
Warnings (Recommended)"), R60E-03 and R60E-04 ordered. The two 60-12 commits are:
- EV60-L `9b1a54c6fd`: TQ and the finding;
- EV60-M `820cc69d74`: TC.

**Inputs read:**
- `60-REVIEW-R2.md`;
- `60-RULINGS-EXECUTE.md` (R60E-01..04 verbatim, and both scope sections);
- `60-CONTEXT.md`;
- `60-01-PLAN.md` § Common;
- `60-12-PLAN.md` and `60-12-SUMMARY.md`;
- `60-13-PLAN.md`;
- the vendored copy;
- `CLAUDE.md`.

**Real-tree run.** The process count was `0` before the run. Then I ran
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_target_questions.py
tests/test_ems_v2_target_classification.py`. It gave `116 passed in 1.32s`, `PYTEST_EXIT=0`. That is 110 at R2 plus
the 3 TQ and 3 TC test functions 60-12 added.

**Probes.** Every probe runs in memory or on temp files outside the repository. The scripts and their outputs are in
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\60911e6f-37db-45b8-82d4-9b3ebb7008de\scratchpad\p60\60-13-review\`:

| Script | Output | What it does |
|--------|--------|--------------|
| `probes_r3.py` | `probes_r3-out.txt` | re-runs R2's N1 (now 6 selected x 2 notes x 8 answers), N1b, N2, P7 and the WR60R2-01 forms; adds N2b, N5, N6, N7 |
| `gate_sim.py` | `gate_sim-out.txt` | extracts the `<automated>` verifies of 60-06 and 60-13 and runs `bash -n` on each; runs the 60-06 Task 1 review-gate slice, cases A-J |
| `t2_tail_sim.sh` | `t2_tail_sim-out.txt` | the count and gate-line tail of the 60-13 Task 2 verify, copied verbatim, on temp files |

How the gate simulation reads files:
- The committed files are read with `git show HEAD:` only.
- Inside the simulated gate, a shell function named `git` answers `git show HEAD:<path>` from a temp tree. That tree
  holds the real HEAD bytes plus the synthetic R3, 60-13-SUMMARY and R60E-05 forms.

Safety checks:
- `apply_answer` was driven only with `ruling_file=` pointing at temp skeletons.
- After the run the probes print `RULING_UNTOUCHED` and `FINDING_UNTOUCHED`.
- The only repository file written is this review.

### Verdicts on WR60R2-01..04 (each R2 probe re-run against HEAD)

| ID | Verdict | Closing commit | Probe and output |
|----|---------|----------------|------------------|
| WR60R2-01 | **Closed**, as R60E-04 rules | `820cc69d74` | WR60R2-01 forms: `Other+none` and `T1+none` both give `findings: [('free-text an', 'none')]`, `state: None`, no raise. `Other+empty` and `T1+empty` both give `unchanged: True`, stdout `T2 owner: the answer string is empty; nothing recorded; ask again` and `STATE UNASKED`, no raise. On the T1 path the `T1` line now comes after the write and before `ANSWERED`. |
| WR60R2-02 | **Closed** | `820cc69d74` | N1b: selected `KNOWN_FALSE\n` with answer `KNOWN_FALSE\n` gives `state: 'KNOWN_FALSE'`, `findings: []`, `STATE PARTIAL` on the first ask. The no-LF and mixed forms record the same. One residual in the leg coverage is listed as IN60R3-03. |
| WR60R2-03 | **Closed**, as R60E-03 rules | `9b1a54c6fd` | P7: `finding line 13: 'v2 gives ... the three states but no meaning.'`, `line 13 endswith 'but no meaning.': True`, `finding == render_finding: True`. `git diff --numstat` of the finding in EV60-L is `1 1`. No `depend` remains in the finding. A residual in the new test is listed as IN60R3-02. |
| WR60R2-04 | **Closed** | `9b1a54c6fd` | N2, with S7's RULE_PUBLISHED half deleted: the old leg `PASSED`, but `test_the_rule_published_keys_half_of_s7_is_load_bearing FAILED AssertionError()`. With the ALWAYS half deleted, the old leg and `test_the_always_rows_half_of_s7_is_load_bearing` both `FAILED`. The N2 mutant now gives `["S7: the RULE_PUBLISHED row 'ANY_DECLARED_FIELD_UNKNOWN' is not keyed to named fields"]`. A residual in the check itself is listed as IN60R3-01. |

### The rulings as implemented

- **R60E-03.** Line 13 of `60-FINDING-UNDEFINED-FACTS.md` reads exactly
  "v2 gives `owner`, `tier`, `service_criticality` and `data_classification` the three states but no meaning.":
  - `WHAT_IT_STATES` at `tests/test_ems_v2_target_questions.py:67-70` equals it;
  - `WHAT_IT_STATES_RULED` (`:950-953`) pins it;
  - the generator-output test holds.
- **R60E-04.** Implemented as ruled on both paths:
  - a typed `none` is recorded verbatim as a `free-text answer (Other); no state set` finding, and the fact stays
    unanswered;
  - an empty answer records nothing and leaves the ruling bytes unchanged;
  - neither raises.
  `60-06-PLAN.md:69` and step 4 (`:139`) have every still-unanswered fact asked once more.
- **The planner's whitespace reading.** Reported here; it is not re-decided. 60-12 records a whitespace-only answer
  verbatim as an Other finding on both paths. Probe output: `Other+blank` and `T1+blank` both give
  `findings: [('free-text an', '  ')]`. Under the one-LF rule:
  - an answer of a single LF is empty and records nothing (`Other+LF only` and `T1+LF only` give `T2 ...`,
    `unchanged: True`);
  - `\n\n` is recorded as the one-character finding `\n`.
  `60-12-SUMMARY.md` § Planner's whitespace reading discloses all of this. No ruling covers it.

### IN60R2-01..05

All five stay information. 60-12 made none of them worse:
- **IN60R2-01.** At HEAD there is no unkeyed top-level node and no duplicate key in either module. Neither module
  contains `autouse`, `__code__` or a top-level subscript rebind.
- **IN60R2-02.** The 60-06:149 note now names all three tests and both windows, matching R2's N4.
- **IN60R2-03.** An orphan Other finding still passes R5. This is unchanged, and it is by design.
- **IN60R2-04.** Partly improved: the `T1` line is now printed after the write. Three items remain:
  - "its two output lines" (`60-06-PLAN.md:71`), while the T1 path prints three;
  - `key_links` `via` still omits the answer file (`:27`);
  - the Task 2 verify still uses `rstrip('\n')` (`:155`), against `removesuffix` in `apply_answer`.
- **IN60R2-05.** Unchanged. The unqualified "a free-text answer is recorded" in `WHAT_THIS_IS` and `SHEET_PARAGRAPH`
  now also leaves out the R60E-04 case: an empty answer is not recorded. That is ruled behaviour, so this stays Info.

### Answers to the standing questions

1. **Can free text reach a state?** No.
   - N1 at HEAD covers 96 combinations. A state is written for 8 of them, and in all 8 both the selected file and the
     answer hold `KNOWN_FALSE`, with or without one trailing LF.
   - Every other label-path combination is recorded as a finding with the fact `None`. Every malformed selected file
     raises with `unchanged: True`.
   - The accepted T-60-102 residual stands: typed text equal to a label that the tool does not report as typed.
2. **Can a gate pass unruled and fail ruled?** Yes, on one path. The 60-06 Task 1 gate passes with R3 Warnings open and
   no R60E-05 ruling, and also with a committed R60E-05 `Gap-close` ruling, if 60-13-SUMMARY.md carries the R3_CLEAN
   line. Nothing mechanical ties that line to the R3 counts (WR60R3-01, cases I and J). On the ruling-record side,
   every apply_answer form that writes passes `ruling_problems`, because the pre-write `assert` held in all of N1.
3. **Can a record exist for a ruling that is not COMPLETE?** None found. `render_record` refuses any ruling that is not
   COMPLETE, and the orphan-notes form is INVALID. The orphan Other finding of IN60R2-03 is unchanged.
4. **Does any check fail open?**
   - The 60-06 review gate does, as above (WR60R3-01).
   - S7's RULE_PUBLISHED half is a substring test (IN60R3-01). It is backed by the pin of the copy in
     `tests/test_ems_v2_pin_copy.py`.
   - None was found on a state or a record.
5. **Is any load-bearing leg vacuous?** The WR60-03 pattern, applied rule table by rule table:
   - **S5:** both halves fire alone.
   - **S7:** both halves now fire alone (N2).
   - **S6 and S8:** single-part rules, and each has a leg.
   - **T1:** single-part, with a leg.
   - **T2:** the Other half is load-bearing through `test_the_other_text_rule_is_load_bearing`, which asserts T2 fires
     on `("Other", "none", "")` before it disarms. The T1-path half has `test_the_empty_answer_on_the_t1_path_is_load_bearing`.
   - **T3:** single-part.
   - **R5:** both halves.
   - **The one-LF read rule** has four parts: strip the answer; strip at most one LF from the answer; strip the
     selected file; strip at most one LF from the selected file. The fourth part has no leg. An `rstrip` mutant of the
     selected read passes all three `apply_answer` tests (IN60R3-03).
6. **Can the question as asked drift from the copy?**
   - Not through these files. The question sheet, the schema and the ruling record are byte-unchanged since R2.
   - Task 1 compares every ask file with `question_for` (`ASK_FILE_DRIFT`), and R6 compares answered sections with the
     generator.
   - No question, option or finding line gives KNOWN_FALSE or UNKNOWN a meaning, or says how the resolution table and
     `classification_unknown_treatment` combine:
     - every option starts `v2 resolution table: `;
     - every question quotes both per-control fields verbatim and says "the options are derived from the v2
       resolution table only";
     - the finding's only effect wording is the scoped "Each option states only what the v2 resolution table assigns".

### The 60-06 Task 1 gate one-liner

- **Syntax.** `bash -n` gives `rc=0` on all three 60-06 verifies and on both 60-13 verifies.
- **The required simulation.** An R3 reporting critical 0 and warning 0, plus a 60-13-SUMMARY carrying
  `Gate: R3_CLEAN -- plan 60-06 may start.`, gives `A  R3 0/0 + R3_CLEAN: GATE_PASS | rc=0`. **The gate would pass.**
  The run used the real committed `60-REVIEW.md`, `60-REVIEW-R2.md`, `60-11-SUMMARY.md` (its `Gate:
  STOP_R2_WARNINGS_TO_DEVELOPER` line), `60-RULINGS-EXECUTE.md` (the R60E-02 `Gap-close all four Warnings
  (Recommended)` selection), and the `Closes:` lines of 60-09, 60-10 and 60-12.
- **Fail-closed controls:**
  - B: no R3 and no 60-13-SUMMARY;
  - C: no SUMMARY;
  - D: warnings with no R60E-05;
  - F: R60E-05 `Gap-close`;
  - H: STOP_R3_CRITICAL.
  Each gives `STOP_REVIEW_GATE_OPEN | rc=1`. E (R60E-05 `Carry`) gives `GATE_PASS`.
- **Fail-open cases.** G, I and J give `GATE_PASS`; see WR60R3-01.
- **This review's own counts.** This review reports critical 0 and warning 1. Under 60-13 Task 2 the real gate line
  is therefore `STOP_R3_WARNINGS_TO_DEVELOPER`, and plan 60-06 needs an R60E-05 ruling before it starts.

## Narrative Findings (AI reviewer)

## Warnings

### WR60R3-01: the 60-06 review gate never ties the R3 counts to the 60-13 gate line, so it passes with R3 Warnings open and unruled, or ruled `Gap-close`

**File:**
- `60-06-PLAN.md:116` (Task 1 verify, the R3 half);
- `:104` and `:119` (the gate prose and its acceptance criterion).

**Issue:** The R3 half of the gate makes two checks:
- `git show "HEAD:$PH/60-REVIEW-R3.md" | grep -qE '^  critical: 0$'`;
- `Gate: R3_CLEAN -- plan 60-06 may start.` in 60-13-SUMMARY.md. When that line is present, the R60E-05 check is
  skipped.

It never reads R3's `warning:` count. The critical test matches any line of the file, not the first
frontmatter line. The R2 test has the same form. The 60-13 Task 2 verify reads the counts with `head -n 1`. So the
only thing that says "no open R3 Warnings" is an agent-written line.

The one check that should bind that line to the counts is 60-13 Task 2's verify. On both STOP branches it runs
`grep -qx '<STOP line>' "$S"` and discards the result: `{ grep -qx ...; echo STOP_...; exit 1; }`. A wrong gate line
therefore prints exactly what a right one prints. 60-13's acceptance criterion says "exactly one `Gate:` line matching
the R3 counts", but nothing executes that. Under CLAUDE.md § Threat models, T-60-153's cell names this gate as the
mitigation.

The result is that the gate can pass for a Warning no developer ruled on, and for one the developer ruled `Gap-close`.
This is the property the gate exists for: "no agent rules on a Warning". It fails open only after an earlier agent
error, a wrong committed gate line, and 60-13 Task 2 already exits 1 in that state. So it is a defence-in-depth gap,
not a direct path, and that is why it is graded Warning rather than Critical.

**Reproduced (`gate_sim.py`, `gate_sim-out.txt`; `t2_tail_sim.sh`, `t2_tail_sim-out.txt`):**
- `I  R3 0/2 (warnings open, no R60E-05) + R3_CLEAN summary: GATE_PASS | rc=0`;
- `J  R3 0/2 + R3_CLEAN summary + R60E-05 Gap-close (ruled against Carry): GATE_PASS | rc=0`;
- `G  R3 critical 1 (frontmatter) + body line '  critical: 0' + R3_CLEAN summary: GATE_PASS | rc=0`;
- 60-13 Task 2 tail: `counts C=0 W=2, SUMMARY line R3_CLEAN -> rc=1 output: R3 critical=0 warning=2
  STOP_R3_WARNINGS_TO_DEVELOPER`. This is identical to the output for the correct
  `SUMMARY line STOP_R3_WARNINGS` case.

**Fix:** have the 60-06 gate derive the R3 decision from the counts, not from the agent-written line. Read both counts
from the first frontmatter occurrence, as 60-13 Task 2 does, and require the line that matches them:
```bash
C3=$(git show "HEAD:$PH/60-REVIEW-R3.md" | grep -E '^  critical: ' | head -n 1 | sed 's/.*: //'); W3=$(git show "HEAD:$PH/60-REVIEW-R3.md" | grep -E '^  warning: ' | head -n 1 | sed 's/.*: //'); test "$C3" = 0 || { echo STOP_REVIEW_GATE_OPEN; exit 1; }; if test "$W3" = 0; then printf '%s\n' "$G3" | grep -qxF 'Gate: R3_CLEAN -- plan 60-06 may start.' || { echo STOP_REVIEW_GATE_OPEN; exit 1; }; else printf '%s\n' "$G3" | grep -qxF 'Gate: STOP_R3_WARNINGS_TO_DEVELOPER -- the developer rules on them before 60-06.' && git show "HEAD:$PH/60-RULINGS-EXECUTE.md" | sed -n '/^## R60E-05 -- /,/^## R60E-06 -- /p' | grep -q '^\*\*Option selected (verbatim):\*\* "Carry' || { echo STOP_REVIEW_GATE_OPEN; exit 1; }; fi
```
Apply the same `head -n 1` read to the R2 `critical:` test. In 60-13 Task 2, make each STOP-branch grep
load-bearing, for example `{ grep -qx '...' "$S" || echo GATE_LINE_MISMATCH; echo STOP_...; exit 1; }`. Both are plan
edits to the gate, so they need the developer's R60E-05 disposition first; no agent rules on this Warning.

## Info

### IN60R3-01: S7's RULE_PUBLISHED half is a substring test, so a row keyed `ANY_UNNAMED_FIELD_UNKNOWN` passes

**File:** `tests/test_ems_v2_target_questions.py:486-491` (`NAMED_FIELD not in row["condition"]`)

`"NAMED_FIELD" in "ANY_UNNAMED_FIELD_UNKNOWN"` is true. N2b appends that RULE_PUBLISHED row and gets:
- `copy_problems: []`;
- `sheet unchanged: True`.

That is the same class of mutant WR60R2-04 was about: a row not keyed to the named fields, under which
`NO_RULE_EFFECT` stops being true. It is not exploitable as the tree stands, because `tests/test_ems_v2_pin_copy.py`
pins the copy's bytes. S7 is the second line of defence. Compare against the exact set of the three RULE_PUBLISHED
conditions the generator reads (`ALL_NAMED_FIELDS_KNOWN_AND_ALL_CONDITIONS_MET`,
`ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET`, `ANY_NAMED_FIELD_UNKNOWN`). Do that in a later, ruled edit.

### IN60R3-02: the "finding states no effect of its own" test keys only on the word `result`

**File:** `tests/test_ems_v2_target_questions.py:995-1002`

Line 13 itself is pinned exactly, by `WHAT_IT_STATES == WHAT_IT_STATES_RULED`. For every other line, the loop accepts
an effect clause that avoids the lowercase word `result`. N5 gives `passes the 'result' loop: True` for each of:
- "... but no meaning, so no control depends on them.";
- "Their state never changes a control's applicability.";
- " So these fields never affect a control's applicability." appended to `PER_CONTROL_NOTE`.

The committed finding has no such clause. Lines matching result/effect/change/applicab are 3, 7, 8, 9 and 22: the
intro, the verbatim quotes and the per-control quote. Widen the word list (`result`, `depend`, `affect`, `change`,
`applicab`), or pin every non-quote line of the finding as `WHAT_IT_STATES` is pinned.

### IN60R3-03: the one-LF rule's "at most one LF from the selected file" part has no leg, and an Other finding drops one trailing LF of the typed text

**File:**
- `tests/test_ems_v2_target_classification.py:801, 803`;
- `:1621-1636` (`_apply` always writes `selected + "\n"`);
- `:1831-1840`.

What the probes show:
- **N6.** An `rstrip("\n")` mutant of the selected read passes all three tests: `..._the_same_way`,
  `..._records_a_typed_none_...` and `..._checks_the_selected_file_...`. On selected `KNOWN_FALSE\n\n` it records the
  state, where HEAD raises `'KNOWN_FALSE\n' is not one of the three labels`.
- **Why no test fails.** `_apply` never writes a selected file with zero LFs or with two.

Neither outcome maps free text to a state: the selected file is orchestrator-written, and the answer still has to
match. So no value-bearing property depends on this part.

There is a separate side effect of the same rule:
- a typed answer `it depends\n` is recorded as `it depends` (N7);
- so a finding is "verbatim" up to one trailing LF.

This cannot be avoided while the Write tool may add an LF, but the record and `60-06-PLAN.md:69` should say so. Add
one temp-file case to the same-way test with selected `KNOWN_FALSE\n\n` that expects `ValueError`.

### IN60R3-04: 60-06 says "Only malformed notes (T3, an orchestrator slip) raise"; a typed answer containing CR and a malformed selected file also raise

**File:** `60-06-PLAN.md:69`; `tests/test_ems_v2_target_classification.py:694-695`

Two more inputs raise:
- **CR in a typed answer.** N7: `Other + answer with CR` and `T1 + answer 'KNOWN_FALSE\r\n'` both give
  `ValueError: other_text may not be empty or contain a carriage return`, `unchanged: True`.
- **A malformed selected file.** N1: `'KNOWN_FALSE extra'` and `''` raise `... is not one of the three labels or
  'Other'` on all 32 combinations.

All of these fail closed, and under `:72` each is a STOP reported to the developer. But a developer's verbatim answer
that contains a CR cannot be recorded, and the plan says only notes can raise. R60E-04 rules only `none` and empty, so
no ruling covers this case. Correct the sentence. Do not change the behaviour without a ruling.

### IN60R3-05: on the T2 path a non-`none` notes file is discarded with nothing recorded

**File:** `tests/test_ems_v2_target_classification.py:811-814`

N1 and N7 show the case: selected `Other`, answer `""`, notes `two owners` or `see the ops doc`. This gives
`unchanged: True` and only `T2 ...: nothing recorded; ask again`. The developer's separately returned notes are
dropped without a mention of the notes.

R60E-04 says "an empty answer records nothing", and this matches it read literally. The fact is asked again, so
nothing is lost for good. But the T2 stdout line does not tell the orchestrator that notes were present. Print
`notes discarded: <n> chars` on that path, or raise a T3-style refusal when the notes are not `none`. Either needs the
developer's reading of R60E-04.

---

_Reviewed: 2026-11-21T19:26:04Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
