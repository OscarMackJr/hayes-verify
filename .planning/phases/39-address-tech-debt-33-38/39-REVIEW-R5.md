---
phase: 39-address-tech-debt-33-38
reviewed: 2026-10-13T08:10:25Z
depth: standard
round: 5
range: 948c550faa (plan 39-12), plus 9705274fd5..d0667e2278 (the five round-4 fix commits)
head_reviewed: 0013312c13822864efc4dfdb565ecbd10aa26104
finding_id_prefix: CR39R5-
files_reviewed: 6
files_reviewed_list:
  - tests/test_demo3_debt_suite_measurement.py
  - .planning/suite-runtime/SUITE-MEASURE-PHASE-39.json
  - .planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md
  - tests/suite_shards.json
  - tests/test_demo3_debt_checkpoint.py
  - tests/test_demo3_debt_records.py
findings:
  critical: 1
  warning: 7
  info: 6
  total: 14
status: issues_found
---

# Phase 39: Code Review Report, Round 5

**Reviewed:** 2026-10-13T08:10:25Z
**Depth:** standard
**Files Reviewed:** 6
**Status:** issues_found

## Summary

The measurement record agrees with the run on every field that can be derived from the three
output files and the manifest (question 1, field by field, below). No figure in it is wrong. The
four rewritten rows and the tally line state figures the record and the run show, and none states
or implies a developer acceptance. Every problems function of the three test files gives `[]` on
the records as committed. The five round-4 fix commits removed one line, a docstring sentence.

What is wrong is the reach of the checks. One named enforcing check (T-39-75) passes when
`run_commit` is any ancestor of HEAD, or HEAD itself: that is the Critical. The Warnings are text
that no check reads (the Evidence of the four rows closed by this plan, the Evidence wording
before the generated sentence, a wrong tally line above the last one, the record's counts against
its own summary lines), two rows whose wording says more or less than the run shows, and limbs
with no planted control.

The checkpoint record was read through the test module's own blob read and nothing else was done
to it. It is the developer's ruling at `ac4940634d5f80a7b71095f336d69a8ca6329503`; that commit
changes that one file and is in HEAD's history.

**How findings were reproduced.** No test process was started. One scratch script
(`r5-all.py`, run through `r5-run.py`, output `r5-out.txt`, all in the session scratchpad) run
with `./.venv/Scripts/python.exe`: its own parser over the three output files; `git` read
commands; and the three test modules imported and their functions called on in-memory copies.
Eleven `test_*` functions of the new file were called directly (all returned). The run-commit
test was read and not called, because it reaches `git merge-base` through the reader. Ancestry
was checked with `git rev-list HEAD`.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR39R5-C1: The run-commit test passes for a commit that is not the one measured

**Severity:** Critical (a named enforcing check passes on the violation it is cited for). The
record's value is right today: it equals `run39/run-commit.txt`.
**File:** `tests/test_demo3_debt_suite_measurement.py:391-399`; `39-12-PLAN.md:313` (row T-39-75,
"the record bound to a commit that is not the one measured, or not in history")
**Input:** the record with `run_commit` set to `87b5711700d9c5446c81c4686210d3860d4d17b8` (the
Phase 39 base), or to HEAD `0013312c13822864efc4dfdb565ecbd10aa26104`.
**Reproduced:** in memory for the form and the record checks: `commit_form_problems` gives `[]`,
`measurement_problems` gives `[]`, `failure_problems` gives `[]`, and both commits are in
`git rev-list HEAD`. By reading for the last line: `reader.is_ancestor(commit, head)` is true for
an ancestor and for HEAD itself (`merge-base --is-ancestor A A` exits 0). So every assertion of
the test holds.
**Issue:** the test proves "40 hex and in history" only. The row's other mechanism, the command
`git diff --quiet "$RUN_COMMIT" HEAD -- src tests docs`, was a one-time step before the record
was written; it is not in the tree and it now exits 1 by design (the plan's own commit changed
`tests`). Nothing committed ties `run_commit` to the measured tree. The record is also not
checked to be absent from the tree it names, which is the property the test file's docstring
states (lines 13-16).
**Fix (additive, no existing assertion changed):** one new test.

```python
RUN_COMMIT: Final[str] = "d0667e2278268d5721d66490372c3da5a63e0a42"


def test_the_record_names_the_measured_commit_and_is_absent_from_it() -> None:
    record = _record()
    assert record["run_commit"] == RUN_COMMIT
    at_run = reader.walk_blobs(RUN_COMMIT, repository_root=ROOT)
    assert ".planning/suite-runtime/SUITE-MEASURE-PHASE-39.json" not in at_run
    assert "tests/test_demo3_debt_suite_measurement.py" not in at_run
    # and: each shard's `files` equals the manifest blob's at RUN_COMMIT (see CR39R5-W1)
```

Both absence assertions and the `files` comparison hold today (measured: record files equal
`git show d0667e2278:tests/suite_shards.json` for all three shards). Stated limit, to write in
the docstring: a literal makes a change deliberate; it cannot prove which commit was measured
once the output files are gone. `39-SUITE-RUN.md` is the second written source.

## Warnings

### CR39R5-W1: The record's counts are tied to each other only, not to its own summary lines or file lists

**File:** `tests/test_demo3_debt_suite_measurement.py:127-132`, `:144-146`, `:158-162`, `:200-208`;
`39-12-PLAN.md:310` (T-39-72)
**Reproduced:** in memory. Each input gives `[]` from `measurement_problems` and
`failure_problems`.

1. Shard 1 `failed` 5 to 4 and `passed` 2133 to 2134; shard 2 `failed` 2 to 3 and `passed` 2211
   to 2210. Both summary lines still say `5 failed, 2133 passed` and `2 failed, 2211 passed`.
2. Shard 1 `summary_line` set to `500 failed, 1638 passed in 5959.28s (1:39:19)`.
3. Shard 1 `summary_line` set to `anything at all in 5959.28s`.
4. Shard 1 `collected` 3000, `passed` 2995, `collected_total` raised by 862.
5. Shard 1 `files` set to `["x"]`.
6. Shard 1 `seconds` 7199.99 with the line's figure edited to match.

**Issue:** only the seconds figure is read from `summary_line`. Row T-39-72 claims no more than
"internal sums" for the test, so the row is not false; but the one field that holds pytest's own
words is not compared with the three counts beside it, and `files` is compared with nothing.
**Fix (additive):** in `_shard_problems`, read `(\d+) (failed|passed|skipped)` from
`summary_line` and require each to equal the shard's count (absent word = 0). In
`measurement_problems`, require each shard's `failed` to equal the number of `failed_ids` whose
file part is in that shard's `files` (today 5, 2, 4: measured). Compare `files` with the manifest
blob at `run_commit` (C1). Input 6 stays possible: nothing committed can re-read the outputs.

### CR39R5-W2: No check reads the Evidence of the four rows this plan closed

**File:** `39-DISPOSITION.md:71`, `:72`, `:74`, `:122`; `tests/test_demo3_debt_records.py:938`
(`closed_pin_problems` reads test nodes only)
**Reproduced:** in memory. Each input gives `[]` from all 17 checks run (`record_problems`,
`coverage`, `closed_row`, the four pin checks, `anchor_pin`, `statement`, `table_shape`,
`continuation`, `consistency`, `tally`, `evidence`, `carried_section`, the open-row comparison).

1. TDMS-01c: `11 failed, 7129 passed` replaced by `0 failed, 7140 passed`.
2. TD33-01: the run commit replaced by `87b5711700d9c5446c81c4686210d3860d4d17b8`.
3. TD33-01: the record path replaced by `SUITE-MEASURE-PHASE-40.json`, which does not exist.
4. TD33-02: `The developer accepted all three shards over 3600 s.` appended.

**Issue:** this is CR39R4-W1's class on the rows that fix did not cover. The rows are correct
today (question 4).
**Fix (additive):** one test in the new file. For each of the four rows require the Evidence to
hold `RECORD_PATH`'s relative path, the record's `run_commit` and no other 40-hex string; for
TDMS-01c also the sentence built from the record
(`The run collected {total}: {failed} failed, {passed} passed, {skipped} skipped`); and pin the
sha256 of each of the four Evidence cells so that any other wording change is deliberate.

### CR39R5-W3: The wording before the generated sentence is still unread, so a checkpoint row can state a false acceptance

**File:** `tests/test_demo3_debt_checkpoint.py:2150` (`evidence.endswith(...)`), `:2119-2121`
(stated in the docstring), `:2387-2389` (a test asserts it)
**Reproduced:** in memory. Each input gives `[]` from all 17 checks.

1. TD33-05 (ruled): the text before `After the checkpoint:` replaced by
   `The developer approved this without reservation and waived every limit.`
2. TD34-01 (open, G2 "Not ruling now"): replaced by
   `The developer accepted this orally on 2026-10-12.`
3. TD33-05: replaced by `After the checkpoint: accepted in full, with thanks.` (a second,
   false sentence of the same opening before the real one).
4. TD33-05: replaced by `Superseded at 0013312c13, where the developer withdrew it.` (a short
   sha is not counted as a commit id).
5. TD33-05: the earlier wording removed entirely.

**Issue:** the round-4 fix pins the last sentence and one commit id. It answers inputs 1 to 4
and 6 of CR39R4-W1; input 5's class remains, and input 2 here is CR39R4-W1's input 4 moved one
sentence to the left. This is the only remaining way found for a checkpoint-routed row to say
something the blob does not hold with every check green.
**Fix (additive):** pin the 29 prefixes. One dict `row id -> sha256` of the Evidence text before
its last `After the checkpoint:`, measured by script from the record as committed, and one
message per row whose prefix differs. Plan 39-12 did not touch these 29 rows, so the pins give
`[]` today.

### CR39R5-W4: A wrong tally line above the last one passes, under any plan number

**File:** `tests/test_demo3_debt_checkpoint.py:1910-1929` (`tally_problems` judges `tallies[-1]`),
`:1977-1983` (any parsing tally line is a generated form)
**Reproduced:** in memory: all 17 checks `[]`.
**Input:** this line inserted directly above the real 39-12 line:
`Tally after plan 39-12: 56 closed, 0 ruled, 0 NOT YET RULED (0 routed to a checkpoint group, 0 to the close run).`
**Issue:** "only the latest is judged" was meant for an earlier plan's line going stale. It also
admits a line that was never true, with the newest plan number, rendered first.
**Fix (additive):** in `carried_section_problems`: plan numbers of the tally lines strictly
increase, and every tally line but the last is pinned by sha256 (today one line, the 39-11
line, which plan 39-12 left unedited).

### CR39R5-W5: Row TD33-04a says the untracked-set pin was measured by the close run and recorded in the JSON record; neither is so

**File:** `39-DISPOSITION.md:74`
**Reproduced:** by reading. The record has no field about tracked or untracked files (its 15
keys are at `tests/test_demo3_debt_suite_measurement.py:46-64`). The pin test was not in the
measured tree: `git diff --name-status d0667e2278 HEAD -- tests` lists it as added. The 13 names
were measured after the run, from `reader.walk_blobs` at HEAD (`39-12-SUMMARY.md:52`).
**Issue:** the opening sentence shared by the four rows ("Measured by the Phase 39 close run at
... and recorded in ... built by code from the run's three output files") is true for TD33-01,
TD33-02 and TDMS-01c. For TD33-04a it describes something else. The state `closed` is not an
overclaim: the named test exists, pins the 13, and its control fires.
**Fix:** reword the cell's first sentence to what happened, for example: "The 13 manifest files
absent from the tree at HEAD were measured in plan 39-12, after the close run at
d0667e2278268d5721d66490372c3da5a63e0a42, and are pinned by name in the test file; they are not
in the measurement record." Keep the two node ids. Needs W2's digest pin taken after this edit.

### CR39R5-W6: Row TD33-02 reads closed and does not say that every measured shard is over the ceiling the item names

**File:** `39-DISPOSITION.md:72`
**Reproduced:** by reading and from the record: 5959.28, 5070.82, 5269.63 s; all three names are
in `shards_over_resharding_threshold`.
**Issue:** the item is "the under-3600 s ceiling test reads recorded seconds only". The row
closes it on a test with a 7200 s limit and a report-only node, as D39-14 decides, and says the
old test still judges Phase 33 figures. All of that is true and the state follows the record's
own rule for `closed`. What the cell leaves out is the result of the report: measured against
3600 s, all three shards are over, by 2359.28, 1470.82 and 1669.63 s. A reader of this row alone
sees "closed" beside "under-3600 s ceiling" and a still-green ceiling test. The figure is in
`39-SUITE-RUN.md` and the JSON, not in the row. TDMS-01c, by contrast, states its eleven
failures in the cell.
**Fix:** one sentence appended to the cell: "Measured, all three shards are over 3600 s
(5959.28, 5070.82, 5269.63) and under 7200 s; that is reported, not failed." Do not add that the
developer accepted it: C01 ("Let stand", GATE-02) was given on Phase 38's figures and is cited
by row TD33-03 only.

### CR39R5-W7: Most limbs of `measurement_problems` have no planted control

**File:** `tests/test_demo3_debt_suite_measurement.py:135-221`; controls at `:316-334`,
`:359-388`
**Reproduced:** by reading; each limb fires on a plant in memory (string, negative, NaN, infinite
and boolean seconds; float, string and negative counts; repeated ids; a wrong over-threshold
list; an extra key; a blank statement).
**Issue:** planted today: a dropped failed id, seconds differing from the line, over the limit,
zero seconds, a missing shard, a collected mismatch, a dropped record key, the snapshot, the two
canonical forms, and both limbs of `failure_problems`. Not planted, so each can be removed with
every test green: the six fixed values (`:183-185`), `run_commit` and `measured_on` form
(`:186-189`), a shard that is not an object or has other keys (`:136-139`), the shard name
(`:142-143`), `files` shape (`:145-146`), a count that is not a non-negative integer
(`:148-149`), seconds that is not a number (`:154-155`), a line with no seconds (`:159-160`),
`output_sha256` form (`:163-164`), `collected_total` (`:201-202`), `failed_ids` unsorted or
repeated (`:205-206`), `known_failed_ids` not eleven (`:210-211`),
`shards_over_resharding_threshold` through this function (`:212-213`), and the statements
(`:215-220`). The 7200 s boundary itself is also unplanted (7200.0 is refused, 7199.99 passes;
`<` to `<=` survives). Same class as CR39-W1 and CR39R4-W6. The limb T-39-73 names (the limit)
is controlled.
**Fix (additive):** extend `_PLANTS` with one form and one exact message per limb above.

## Info

### CR39R5-I1: Fields of the record that are typed or cannot be re-derived later

**File:** `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json:43`, `:126`, `:224`, `:321`,
`:333-337`
**Issue:** `output_sha256` equals the files today (recomputed), but any 64 hex passes and no
test can re-check it once the scratchpad is gone; that is inherent and the test rightly does not
read the outputs. `measured_on` is the dispatch value (consistent with `started.txt`,
2026-10-13T02:36:17Z; the local start date was 2026-10-12, which `39-SUITE-RUN.md` says); the
check admits `2026-99-99`. The three `statements` are prose: any non-blank string passes,
including one that claims an acceptance. `schema_version: true` and `limit_seconds: 7200.0`
pass.
**Fix:** pin the sha256 of the three statement strings; `_is_int` on the two numeric fixed
values; `datetime.date.fromisoformat` for the date.

### CR39R5-I2: What "untracked" means in the pin test

**File:** `tests/test_demo3_debt_suite_measurement.py:277-280`, `:421-430`
**Issue:** the test compares the working-tree manifest with the tree at HEAD. It fails if a 14th
listed file is absent from HEAD, if a pinned file is committed, or if a pinned file leaves the
manifest (all three reproduced). It does not read the index or the disk: a Wave 2D file staged
and not yet committed passes, and a pinned file deleted from disk still passes. Measured
independently: `git ls-files tests` against the manifest's 241 files leaves exactly the 13
pinned names, and all 13 exist on disk.
**Fix:** none required; one docstring sentence.

### CR39R5-I3: The new tests bind a dated record to live values

**File:** `tests/test_demo3_debt_suite_measurement.py:245-257`, `:301-302`, `:402-408`
**Issue:** `snapshot_problems` compares with the manifest as it is on disk and
`failure_problems` with the shard tool's `KNOWN_FAILED_IDS` as it is today. If a later phase
fixes a known failure and drops its id, or re-measures the manifest, this file goes red on a
record that was true when written. That may be wanted (a deliberate update), but the docstring
does not say so.
**Fix:** say so in the docstring, or pin the eleven ids in this file.

### CR39R5-I4: Raw HTML other than a comment, and a comment in the opening text, are read by no check

**File:** `tests/test_demo3_debt_checkpoint.py:2003-2008`; `tests/test_demo3_debt_records.py:239-242`
**Reproduced:** in memory for the code: `<details><summary>old</summary>` and a blank line
placed above `## Dispositions` gives `[]` from all 17 checks; so does `<!-- x -->` before the
first heading. An unclosed `<!--` there is reported (by `table_shape_problems`). Not run through
a renderer.
**Issue:** the class "what renders is not what is pinned" is bounded now for comments, fences
and pipe-less rows inside the sections, and for every line of the last section. Outside those it
is not.
**Fix:** if wanted, report any line that starts with `<` from the first line of the record.

### CR39R5-I5: `carried_section_problems` raises on an item that cites a commit with no such blob

**File:** `tests/test_demo3_debt_checkpoint.py:1971-1972`
**Reproduced:** an item citing `cccc...c` raises `ValueError` from the blob read. That fails
closed (the test errors). An item re-cited at HEAD's sha passes, which is a true statement: the
record's blob there is the same.
**Fix:** catch `(ValueError, KeyError, reader.GitReadError)` and return a message, as
`evidence_problems` does at `:2147`.

### CR39R5-I6: Lines that now read as stale, none read by a check

**File:** `39-DISPOSITION.md:16-17`, `:221-223`, `:227`; `39-12-SUMMARY.md:58-59`, `:92`
**Issue:** `:227` says the list is the rows open "after plan 39-11"; four were removed by plan
39-12 (carried from CR39R4-I1; the line is sha-pinned, so leave it). `:221-222` ("Nothing in
this plan ran a test process") is the 39-07 statement. The SUMMARY says the 13 names could not
be compared with 39-RESEARCH.md Q9, which gives a count only, and then lists "Deviations: None";
the plan made a difference from Q9's names a stop. The names were derived by the executor and
confirmed by its own test; this review measured them separately (I2) and they agree.
**Fix:** none required in the record. One sentence in the SUMMARY's deviations.

## Answers to the review questions

### 1. The measurement record against the run

Re-derived by this review's own parser from `shard-1.txt`, `shard-2.txt`, `shard-3.txt`:

| Field | Shard 1 | Shard 2 | Shard 3 | Agrees |
|---|---|---|---|---|
| final summary line | `5 failed, 2133 passed in 5959.28s (1:39:19)` | `2 failed, 2211 passed, 1 skipped in 5070.82s (1:24:30)` | `4 failed, 2785 passed in 5269.63s (1:27:49)` | yes |
| passed (distinct PASSED lines) | 2133 | 2211 | 2785 | yes |
| failed (FAILED lines) | 5 | 2 | 4 | yes |
| skipped (SKIPPED lines) | 0 | 1 | 0 | yes |
| collected (sum of the three) | 2138 | 2214 | 2789 | yes, and equals `collect-check.txt` |
| seconds | 5959.28 | 5070.82 | 5269.63 | yes |
| sha256 of the file | `2e6fa8f3...dab1` | `8f0ca260...dc00` | `22bd40b5...8ed1` | yes, all 64 characters |
| files | 69 | 86 | 85 | equal to the manifest blob at `d0667e2278`, in order |

Each file has one final line and it is the last non-blank line. `failed_ids`: the union of the
FAILED lines is 11 ids and equals the record's list, sorted; each shard's failed ids lie in that
shard's files (5, 2, 4). `known_failed_ids` equals the tool's nine plus the two S13 ids, and
equals `failed_ids`. `collected_total` 7141. `shards_over_resharding_threshold` is all three.
`manifest_snapshot` equals the manifest on disk. `run_commit` equals `run-commit.txt` and is in
history. No difference in any field.

Not derivable from the outputs and the manifest, so supplied or typed: `run_commit` (from
`run-commit.txt`), `measured_on`, the three `statements`, and the five constants
(`record_kind`, `schema_version`, `phase`, `procedure`, the two limits). Nothing else.

An earlier line of this review's script output shows "DIFF" for passed: that was the script's
own first pattern cutting parametrized ids at a space. Counted as whole lines, distinct, the
figures are the ones above.

### 2. Can each test pass wrongly

Reported correctly, each with a message: a missing key, an extra key at either level, an empty
or non-list `shards`, seconds as a string, negative, NaN, infinite, boolean, zero or 7200.0,
a float, string or negative count, `failed_ids` empty with failures, a repeated id, an id in
another case, an unknown id, `shards_over_resharding_threshold` omitting a shard or empty,
`known_failed_ids` with one id replaced, an uppercase `run_commit`, a blank statement.

Passes wrongly: a `summary_line` that disagrees with the counts, counts moved between shards,
any `files` (W1); `run_commit` of any ancestor or HEAD (C1; a 40-hex that is no object makes the
reader raise, which fails closed); the rest is I1.

The two-hour test reads `seconds` from the record, not the manifest. The untracked pin: I2. No
test reads the scratchpad: the file names no path outside the repository.

### 3. The mitigate rows of 39-12-PLAN.md's last threat_model block

| Row | Named check exists | Proves the claim |
|---|---|---|
| T-39-72 | yes | the test's stated part (internal sums), yes; W1 for what it leaves |
| T-39-73 | yes, with both controls | yes |
| T-39-74 | yes | yes: an unknown id, another case, a replaced known id are each reported |
| T-39-75 | yes | no: C1 |
| T-39-76 | yes, with the control | yes, at HEAD (I2); `git ls-files` finds none of the 13 |
| T-39-77 | yes (`tests/test_demo3_debt_pins.py:252`) | yes; the commit's manifest diff is one added line |

### 4. The four rows and the tally line

Figures: all agree with the record and the run (7141; 11, 7129, 1; the run commit; the date).
The tally (15, 36, 5; 5 and 0) equals the counted rows. No row says or implies the developer
accepted anything; the only ruling text in the changed lines is none. `closed` on TD33-01,
TD33-04a and TDMS-01c is not an overclaim (TDMS-01c states the eleven failures in the cell and
"closed" there means the re-run happened). TD33-02: W6. TD33-04a's first sentence: W5.

### 5. Round-4 fixes

On the records as committed, called in memory: `evidence_problems`, `carried_section_problems`,
`continuation_problems`, `table_shape_problems`, `tally_problems`, `consistency_problems`,
`record_problems` and the pin checks all give `[]`; 29 checkpoint-routed rows; both prose pins
match. No false positive.

Fail-open found: W3 (wording before the sentence), W4 (a tally above the last), W2 (the four
closed rows, which the fix did not aim at). Reported correctly: a pipe-less row under the last
Dispositions row; an item citing the ruling commit's parent; a stale close-run item for a closed
row; an indented heading after the section. A whitespace-only line followed by a pipe-less line,
and a pipe-less line above a table's header, give `[]`; under the GFM rule neither is a table
row. The four new controls each assert an exact message and each limb fires.

### 6. Assertions weakened or removed

None. `git diff fb66da4811 d0667e2278 -- tests`: 486 added lines, 1 removed. The removed line is
the docstring sentence of `disk_record_problems` that CR39R4-W4 called false. Commit
`948c550faa` removes 8 lines, all in the disposition record (four old rows, four list items),
and none from a test.

## Not covered by this review

- No pytest run, by instruction. `test_the_measured_run_commit_is_in_history` was not called.
- No Markdown renderer was used; W4, I4 and the table statements rest on the GFM rules.
- `39-12-SUMMARY.md`, `39-SUITE-RUN.md` and `39-12-PLAN.md` were read as context, not reviewed.
- The lint, line-length, credential and consumption-record sweeps over the new file were not
  re-run; the SUMMARY reports them passed.
- The other problems functions of the two older test files were called on the real record only,
  not re-probed with plants beyond those listed.
- Neither `.claude/skills` nor `.agents/skills` was looked for after the shell failures below;
  round 4 recorded that neither exists.

**Process notes.** The Git Bash shell failed to start on six calls with the same start-up error
(`fatal error - add_item ... errno 1`); each was a shell crash, not a denial, and the same
command was issued again later. The scratch script ran for about 17 minutes
(03:50 to 04:08 local) as one `./.venv/Scripts/python.exe` process, so a venv process count
taken in that window would have included it. It started no test process. The porcelain count
after the script was 265; this file is the one new path.

---

_Reviewed: 2026-10-13T08:10:25Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
