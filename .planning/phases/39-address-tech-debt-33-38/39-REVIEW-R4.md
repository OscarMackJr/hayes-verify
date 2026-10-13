---
phase: 39-address-tech-debt-33-38
reviewed: 2026-10-13T02:13:43Z
depth: standard
round: 4
range: e38be055fb..0cc6553d00 (plan 39-11), plus 9476f27506 and e38be055fb (round-3 fixes)
head_reviewed: 79852a201d124e81dc46e831909d7bbddcd08ee4
finding_id_prefix: CR39R4-
files_reviewed: 4
files_reviewed_list:
  - tests/test_demo3_debt_checkpoint.py
  - tests/test_demo3_debt_records.py
  - .planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md
  - .planning/phases/39-address-tech-debt-33-38/39-12-PLAN.md
findings:
  critical: 1
  warning: 6
  info: 4
  total: 11
status: issues_found
---

# Phase 39: Code Review Report, Round 4

**Reviewed:** 2026-10-13T02:13:43Z
**Depth:** standard, with a forward rehearsal of plan 39-12
**Files Reviewed:** 4
**Status:** issues_found

## Summary

The disposition record as committed at `0cc6553d00` agrees with the checkpoint record's blob at
R39 `ac4940634d5f80a7b71095f336d69a8ca6329503` on all 56 leaf rows. No row disagrees. The one
Critical is forward-looking: plan 39-12, followed as written, leaves the record's latest tally
line stale and the test plan 39-11 added goes red. The six Warnings are checks that pass over
text they do not read (the Evidence sentence, the carried-forward section, a table row with no
leading pipe), one undisclosed checkout dependence, one plan wording gap, and four limbs with no
planted control.

The checkpoint record was read and nothing else was done to it. Its bytes on disk, at HEAD and at
R39 have one sha256 (`cfd53fe5...d96c`).

**How findings were reproduced.** No test process was started. Three scratch scripts in the
session scratchpad (`r4-q1.py`, `r4-q2.py`, `r4-q4.py`), run with `./.venv/Scripts/python.exe`,
import the two test modules and call their functions on in-memory copies. `r4-q1.py` uses its own
parser for both records and reads blobs with `git show`. `r4-q4.py` also calls every `test_*`
function of both modules directly (137 calls, parametrized cases expanded, a `pytest.MonkeyPatch()`
object and a scratchpad directory standing in for the two fixtures). That is not a pytest run: no
collection, no plugin, no `tests.aa4_suite_netblock`. On the record as it stands: 137 passed,
0 failed, and every problems function of both files gives `[]`.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR39R4-C1: Plan 39-12 as written leaves the latest tally line stale, and the 39-11 test fails

**Severity:** Critical (plan 39-12's edit as planned would fail). The record and commit
`0cc6553d00` are not at fault.
**File:** `39-12-PLAN.md:116-117` ("State, Route and Evidence of rows TD33-01, TD33-02, TD33-04a,
TDMS-01c, and their removal from the carried-forward list; nothing else"), `:249-250` ("Remove
those four ids from the carried-forward list and nothing else"), `:267` (at most 8 removed
lines); `tests/test_demo3_debt_checkpoint.py:1908-1927` (`tally_problems`), `:2006`.
**Reproduced:** in memory (`r4-q4.py plan`), with only the existence of the new test file stubbed.
**Input:** the four close-run rows set to `closed` / `check` with full node ids, the four list
items removed, nothing else.
**Result:** `tally_problems` returns
`the latest tally line (plan 39-11) states (11, 36, 9, 5, 4), counted (15, 36, 5, 5, 0)`, and
`test_every_accepted_row_reads_ruled_and_every_ruled_row_was_accepted` fails at line 2006. The
other 136 direct calls pass. The plan text has no word about a tally line: `grep -i tally` finds
only the acceptance command at `:267` and the SUMMARY instruction at `:292`.
**The three ways to add the line, rehearsed:**

| Variant | Problems functions | Direct calls | Removed lines |
|---|---|---|---|
| New `Tally after plan 39-12:` line AFTER the 39-11 line | all `[]` | 137 passed | 8 |
| The 39-11 line REPLACED by the 39-12 line | all `[]` | not run | 9 (breaks the bound at `:267`) |
| New line BEFORE the 39-11 line | same failure as above | not run | 8 |

"Latest" is the last line in file order that starts `Tally after plan`, not the highest plan
number.
**Fix (smallest):** one sentence in the plan's R4 and Task 2, or in the dispatch prompt: "Append,
as a new line after the `Tally after plan 39-11:` line and leaving that line unedited,
`Tally after plan 39-12: <c> closed, <r> ruled, <n> NOT YET RULED (<k> routed to a checkpoint group, <m> to the close run).`
with the five figures counted from the rows by code." With today's rows that is 15, 36, 5, 5, 0.
The 8-line bound then holds as written.

## Warnings

### CR39R4-W1: No check reads the Evidence sentence plan 39-11 appended

**File:** `tests/test_demo3_debt_checkpoint.py:1930-1987` (`consistency_problems`), `:1105-1174`;
`39-11-PLAN.md:14` and `:134` (the row "cites the record's path and the full sha", "names the
checkpoint record's path")
**Reproduced:** in memory (`r4-q2.py`). Each input below gives `[]` from every problems function
of both files.
**Issue:** the checks read a row's State, its Route and any 40-hex string in its Evidence. The
path, the block id and the quoted selection line are not read, and nothing reads the Evidence of
a row that stays open. Inputs that pass:

1. TD33-05 with the path removed from its Evidence (`commit ac49...` in place of `` `<path>` at ac49... ``).
2. TD33-05 (routed G1) saying `block G2`.
3. TD33-05 quoting `"Accept all, without reservation"` as the selection line.
4. TD34-01 (open, G2) with Evidence reading `After the checkpoint: accepted by the developer.` and
   quoting `"Accept"` as the G2 line, State still `NOT YET RULED`.
5. TD33-05 with its whole Evidence replaced by `The developer approved this enthusiastically. ac49...`.
6. Every ruled row citing two commits, `ac49... and <any ancestor>` (R39 first), or
   `<a later commit whose record blob is identical> and ac49...`.

No State is wrong in any of these. What is unguarded is the wording: a later edit can make an
Evidence cell state an acceptance the blob does not hold, or name the wrong block, with every
check green. Today's 29 sentences are correct (question 1).
**Fix (additive, no existing assertion changed):** one function called from the 39-11 test. For
each checkpoint-routed row, read the routed block's selection line from the blob at the cited
commit and require the Evidence to end with exactly
`` After the checkpoint: <ruled|still NOT YET RULED>. Source: `<CHECKPOINT_RELATIVE>` at <sha>, block <G>, line `**Option selected (verbatim):** <selection>`. ``
and to hold that sha and no other 40-hex string. `r4-q1.py` already builds this sentence for all
29 rows and all 29 match byte for byte, so the rule gives `[]` today. Plan 39-12 does not touch
these rows.

### CR39R4-W2: The carried-forward section is read only where a line starts `- ` or `Tally after plan`

**File:** `tests/test_demo3_debt_checkpoint.py:1876-1882` (`_CARRIED_ITEM`, `_TALLY`),
`:1885-1905` (`carried_forward`); `tests/test_demo3_debt_records.py:239-242` (an HTML comment is
reported only inside the three table sections)
**Reproduced:** in memory (`r4-q2.py`). Each input gives `[]` everywhere.
**Issue:** this is CR39R3-W1's class (what renders is not what is pinned) in the new section.

1. The nine real list items wrapped in `<!--` and `-->`, followed by `* None: every row was accepted.`
   The test reads the hidden items; a reader sees "None".
2. The real tally line inside an HTML comment, followed by
   `**Tally:** 11 closed, 45 ruled, 0 NOT YET RULED.`
3. An extra item for a ruled row or an id that does not exist, written as `  - TD33-05: ...`,
   `* TD33-05: ...` or `+ TD39-77: carried.`
4. A wrong tally after the correct one, written with one leading space or as `Final tally ...`.
5. A sentence after the tally's closing `).` on the same line: `_TALLY` is not anchored at its end.
6. `- TD33-01: route close-run-accepted; ...`: `\b` is satisfied by the hyphen.
7. `### Accepted` or `# Accepted` plus prose after the section: only `## ` is refused.
8. `--> <!--` on one line of "Limits and residuals": the function takes the comment as closed,
   a renderer hides everything after it, the carried-forward section included.
9. The list inside a code fence.

Free prose in the section (for example "The developer accepted all nine rows above orally.") also
passes; that part is the stated limit of the record tests ("cannot tell whether a row's wording
is fair") and is listed here only for completeness.
**Fix (additive):** the section is generated, so allow-list its lines. After the heading every
non-blank line must fully match one of: the fixed opening sentence; a list item
`^- <id>: route <route>; <tail>$` whose tail is one of the two generated forms (`open until plan 39-12.`
or `the record at <sha> holds "<label>" for block <G>.`, the label read from the blob); the fixed
gap-plan sentence; or a tally line matched to `$` with an optional fixed trailing sentence. Report
any line holding `<!--`, `-->`, or a fence marker from the first `## ` heading to the end of file.
The current section passes such a rule as it stands, and so does rehearsal B of plan 39-12.

### CR39R4-W3: A table row with no leading pipe is read by neither `parse_record` nor `table_shape_problems`

**File:** `tests/test_demo3_debt_records.py:243` (`row_shaped = stripped.startswith("|")`),
`:218-271`; `:182` (`parse_record` skips a line that does not start with a pipe)
**Reproduced:** in memory for the code (`r4-q2.py`, `r4-q4.py`). The rendering claim rests on the
GFM table rule and was not run through a renderer.
**Issue:** CR39R3-W1's fix defines a row-shaped line as one whose first non-blank character is a
pipe. In GFM the leading pipe is optional and a table ends only at a blank line or another block:
any non-blank line directly under a table row is a row. Inputs that give `[]` everywhere:

- `TD34-01 | superseding row | ruled | checkpoint:G2 | accepted by the developer |` inserted
  directly under the real TD34-01 row. Rendered, the Dispositions table shows a second TD34-01
  row reading `ruled`.
- `C15 TD34-01 accepted orally` directly under the C14 row of "Cited rulings".

`CITES_DIGEST`, the row pins and the 56-row census are all unchanged by either.
**Fix (additive, checked):** in the three table sections, once a row-shaped line has been seen,
report every non-blank line that is not row-shaped until the next blank line
("a line with no leading pipe continues the table"). `r4-q4.py` implements this as
`continuation_problems`: `[]` on the record as it stands, `[]` on rehearsal B, one message on the
plant.

### CR39R4-W4: The new test compares working-tree bytes with a blob, and no reader is told

**File:** `tests/test_demo3_debt_checkpoint.py:2001` (`on_disk=CHECKPOINT_PATH.read_bytes()`),
`:1177-1192` (`disk_record_problems`), `:1183` (stale sentence), `:1990` (no docstring);
`39-DISPOSITION.md:201-223` ("Limits and residuals")
**Reproduced:** in memory: the real bytes with LF mapped to CRLF give
`the record on disk differs from its blob at ac49...`; so does one added trailing newline.
**Issue:** it cannot pass wrongly, so this is not Critical. It fails by design on any checkout
that converts line endings. In this repository `core.autocrlf` is `false` only in `.git/config`;
the system gitconfig says `true`, and `git check-attr text eol` on the checkpoint record prints
`unspecified`, so a fresh clone on this machine checks the record out as CRLF and this test goes
red. That is stated in one place, the helper's own docstring ("Nothing is normalised here, line
endings included"), whose last sentence, "No test applies this to the real record while no row is
ruled at a commit", has been false since `0cc6553d00`. The test has no docstring, the module
docstring does not mention it, and the record's limits do not. It is the same class as row
TD38-01b. The G5 question names "three existing assertions of the ruling-record test"; this
comparison is a fourth, in another file, written after the answer, so that answer does not name
it.
**Fix:** (a) a docstring on the test saying it reads the working-tree bytes of the checkpoint
record unnormalised and fails on a line-ending-converting checkout, and the stale sentence at
`:1183` corrected (docstring text only); (b) one bullet under "Limits and residuals", which needs
a line in plan 39-12's R4 or an orchestrator edit, since 39-12 as written may not add it.
Alternative for the developer to decide, not for an agent: a `-text` line for the checkpoint
record in `.gitattributes`, as that file already does for other byte-pinned artifacts.

### CR39R4-W5: Plan 39-12 spells the nodes of three rows in a form the pins do not read

**File:** `39-12-PLAN.md:243-249`; `tests/test_demo3_debt_records.py:68` (`_NODE`), `:364-366`,
`:929-932`, `:158-159`
**Reproduced:** in memory (`r4-q4.py abbrev`, `pipe`).
**Issue:** the plan writes the full node id for TD33-01 only. For TD33-02, TD33-04a and TDMS-01c
it writes `::test_...`. `_NODE` needs `tests/<file>.py::<name>`. Evidence written as the plan
spells it gives five problems: `TD33-04a` and `TDMS-01c: closed and names no test node`, and
`TD33-02`, `TD33-04a`, `TDMS-01c: closed on no test node beyond those it named open` (TD33-02
still names the ceiling test in full, which is the one node it may not close on alone). Also,
"with the run's totals" for TDMS-01c: a pipe character in the cell makes `parse_record` raise
`line 122: 6 cells, expected 5`.
**Fix:** two clauses in Task 2: "each node written in full as
`tests/test_demo3_debt_suite_measurement.py::<name>`" and "no `|` character in an Evidence cell".

### CR39R4-W6: Four limbs of the new code have no planted control

**File:** `tests/test_demo3_debt_checkpoint.py:1889-1890` (heading count), `:1895-1896` (not the
final section), `:1901-1902` (unreadable list item), `:1985-1986` (an id listed twice);
`:2065-2085` (`PLANTED_DISPOSITIONS`)
**Reproduced:** by reading (no test names these four messages) and in memory: all four fire today
on `r4-q2.py`'s inputs.
**Issue:** `39-11-PLAN.md` row T-39-67 names this test as the control for the carried-forward
list. Seven forms are planted for `consistency_problems` and four for `tally_problems`; none
plants an absent or repeated heading, a `## ` heading after the section, a malformed list item or
a duplicated id. Each of those limbs can be removed with every test green. CR39-W1 was raised for
the same thing in round 1.
**Fix (additive):** four planted cases with exact expected messages: three through
`carried_forward` on in-memory text, one more form (`listed_twice`) in `PLANTED_DISPOSITIONS`.

## Info

### CR39R4-I1: Lines of the record that plan 39-11 was not allowed to edit now read as stale

**File:** `39-DISPOSITION.md:12-17`, `:223`, `:227`
**Issue:** `:14-15` still says anything not ruled "is put to the developer at the checkpoint of
plan 39-10"; `:16-17` is the plan 39-07 tally (the new tally line says so, correctly); `:223`
says the TD38-04 test "does not exist until plan 39-08"; `:227` will say "after plan 39-11" once
plan 39-12 has removed four of the nine items. Carried from CR39R3-W3. No check reads these lines.
**Fix:** none required. If wanted, the 39-12 tally line can carry "this supersedes the 39-11 line".

### CR39R4-I2: Row TDMS-01b's Evidence runs two sentences together

**File:** `39-DISPOSITION.md:121`
**Issue:** the earlier Evidence ended on a backticked node id with no full stop, so the cell
reads `` ...restores_every_module` After the checkpoint: ruled. `` The content is correct.
**Fix:** none required; a full stop if the row is ever rewritten.

### CR39R4-I3: The spelling rule of CR39R3-W2 is not applied to the hand-off's nodes

**File:** `tests/test_demo3_debt_records.py:396-399`
**Issue:** reproduced on win32: the hand-off text plus one line naming
`tests/TEST_demo3_run_request_ruling_record.py::test_the_record_authorizes_nothing_and_the_draft_is_not_applied`
gives `[]`; on a file system that respects case the same input gives a missing-function message.
The hand-off as it stands is spelled as its directory lists it.
**Fix:** call `_spelled_as_listed` in `handoff_problems` as `closed_row_problems` does.

### CR39R4-I4: Docstring and naming leftovers in the checkpoint test file

**File:** `tests/test_demo3_debt_checkpoint.py:1-22`, `:1933`
**Issue:** the module docstring still describes plan 39-09 only ("the unruled acceptance record")
and names neither plan 39-11's section nor D39-25. The parameter `checkpoint_text` of
`consistency_problems` shadows the module function of the same name inside that function.
**Fix:** two docstring sentences; rename the parameter if the function is edited for W1.

## Answers to the review questions

### 1. The disposition record against the blob at R39

Blob read by `git show ac4940634d5f80a7b71095f336d69a8ca6329503:<record>` (10410 bytes, no CR)
and parsed by the script's own parser: G1, G3, G4, G5, G6, G7 hold
`**Option selected (verbatim):** "Accept"`; G2 holds `"Not ruling now"`; no follow-up block.

**56 of 56 rows agree; 0 disagree.**

| Rows | Count | State | Agreement |
|---|---|---|---|
| checkpoint:G1, G3, G4, G5, G6, G7 | 3 + 3 + 8 + 8 + 1 + 1 = 24 | `ruled` | each is in the Covers rows of its own routed block, whose line is exactly `"Accept"`; Evidence is the pre-39-11 Evidence plus the expected sentence, byte for byte; the only 40-hex string is R39 in full; block id and quoted line are right |
| checkpoint:G2 | 5 | `NOT YET RULED` | Evidence is the old Evidence plus `After the checkpoint: still NOT YET RULED. Source: ... block G2, line` and the blob's `"Not ruling now"` line |
| citation | 12 | `ruled` | row line byte-identical to `e38be055fb` |
| check | 11 | `closed` | row line byte-identical |
| close-run | 4 | `NOT YET RULED` | row line byte-identical |

Diff shape: of the first 223 lines exactly 29 differ, and they are exactly the 29
checkpoint-routed rows; 18 lines are appended (the section, lines 224-241). No map row, citation
row, preamble line or other row moved. Route cells are unchanged on all 56 rows.

Wording: the only "accept" in the 29 appended sentences is the file name and the quoted line. In
the section the only one is "is not accepted by this record". The nine list items equal the nine
open rows with their routes; each G2 item's statement matches the blob. The tally (11, 36, 9; 5
and 4) equals the counted rows. Nothing appended states or implies an acceptance the blob does
not hold, and nothing characterises the developer's intent.

### 2. Can the new test pass wrongly

State and commit: no. Reported, each with a message: a G2 row flipped to `ruled`; an accepted row
left open (also when listed and counted in the tally); one row or all rows citing R39's parent,
the 39-09 commit, the 39-11 commit or HEAD; a 39-character, 41-character or uppercase sha; a
commit that does not exist. On-disk record: one byte, a trailing newline and CRLF are each
reported. Carried-forward list: a missing id, a ruled id, an id twice, an id that does not exist,
a wrong route and a table row are each reported. Tally: absent, wrong, and correct-then-stale are
reported; duplicated and stale-then-correct pass, by design. Heading renamed, duplicated, or
section absent: `carried_forward` reports the count and the test fails at `assert defects == []`;
nothing fails open. A `## ` heading after the section is reported.

What passes wrongly is in W1 (Evidence wording) and W2 (the section outside its two line forms).

Not-performed branch (skeleton record, rows reset in memory): the test still checks that no
checkpoint row reads `ruled`, the list and the tally. The on-disk comparison is skipped while no
row cites a commit, which is right: there is no commit to compare with.

### 3. What the new test reads

Working tree: the disposition record (CRLF mapped to LF) and the checkpoint record (once
normalised, once raw). Object store: the record's blob and the commit facts at each cited sha,
ancestry against HEAD. No untracked file. See W4 for the raw comparison.

### 4. Plan 39-12 rehearsed

Stubbed, and only this: `_module_functions` returns the eight planned function names for
`tests/test_demo3_debt_suite_measurement.py`, and `_spelled_as_listed` returns True for that one
relative path. HEAD's sha stood in for `RUN_COMMIT`.

- As written: one problem, one failing test (C1).
- With the 39-12 tally line appended after the 39-11 line: every problems function `[]`, 137
  direct calls pass, 8 removed lines, and the plan's tally command prints `99 [15, 36, 5] 56 0`.
- Without the stub (the tree before the test file exists): six `missing test file` messages, as
  the plan expects by committing all four files together.

Plan wording that contradicts the record's shape or the pins:

| Plan line | Wording | Contradiction |
|---|---|---|
| `:116-117`, `:249-250` | "nothing else" | the latest tally line must change (C1) |
| `:267` | at most 8 removed lines | holds only if the tally is appended, not replaced; CR39R3-W3's own suggestion (replace, raise to 9) is the other reading |
| `:243-249` | `::test_...` for three rows | `_NODE` needs the file path (W5) |
| `:249` | "with the run's totals" | no pipe may appear in the cell (W5) |

The row format (`closed` / `check`, a full node id that is new to the row, a 40-hex run commit in
a closed row) contradicts no pin.

### 5. Round-3 fixes

`table_shape_problems` gives `[]` on the record as it stands and on rehearsal B. Fail-open: W3.
Reported correctly: a leading space or tab, a row in a fence or comment, a mixed `` ``` `` / `~~~`
pair in a table section, a table heading hidden in a comment (45 messages). `_spelled_as_listed`:
no fail-open found; it is called only after `is_file()` holds, returns False for a missing
directory without raising, and `_NODE` admits no `~`, `:`, `.` or `..` segment, so no Windows
alias reaches it. On a file system that respects case a respelled name is a missing file, and
both tests that plant one branch on `is_file()`. Every node named in a closed row and in the
hand-off is spelled as listed. Remainder: I3.

### 6. Assertions weakened or removed

None. `git diff 9476f27506~1 0cc6553d00` over the two test files has 516 added lines and 0
removed. The additions inside existing functions (`closed_row_problems`,
`test_every_audit_item_is_dispositioned_exactly_once`,
`test_a_close_run_row_closes_only_on_a_test_it_did_not_name_while_open`) only add reports.

## Not covered by this review

- No pytest run, by instruction. The 137 direct calls are not a substitute for collection, the
  netblock plugin or the full-suite sweeps (line length, credential sweep, consumption-record
  sweep). None of the findings needs a pytest run to confirm.
- W3's rendering claim was not run through a Markdown renderer.
- `39-10-SUMMARY.md`, `39-11-SUMMARY.md` and `39-RED-OBSERVATIONS.md` were not reviewed.
- `tests/test_demo3_debt_suite_measurement.py` does not exist; its content is not rehearsed, only
  its function names.
- Neither `.claude/skills` nor `.agents/skills` exists in this repository, so no project skill applied.

---

_Reviewed: 2026-10-13T02:13:43Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
