---
phase: 39-address-tech-debt-33-38
reviewed: 2026-10-12T00:00:00Z
depth: standard
round: 2
range: 685774fd51..550500a924
head_reviewed: 550500a924ee047a79bfc5eb72c5742f74795397
finding_id_prefix: CR39R2-
files_reviewed: 6
files_reviewed_list:
  - tests/test_demo3_debt_checkpoint.py
  - tests/test_demo3_debt_records.py
  - tests/test_demo3_debt_closure_allowlist.py
  - tests/test_demo3_debt_reader_callers.py
  - tests/test_demo3_debt_security_rows.py
  - tests/test_demo3_debt_checkout_independence.py
findings:
  critical: 2
  warning: 3
  info: 7
  total: 12
status: issues_found
---

# Phase 39: Code Review Report, Round 2

**Reviewed:** 2026-10-12
**Depth:** standard, with cross-file tracing into plans 39-10, 39-11 and 39-12
**Files Reviewed:** 6 (range `685774fd51..550500a924`, seventeen commits)
**Status:** issues_found

## Summary

The seven round-1 Criticals are closed for the inputs round 1 planted, and for every variation of
them tried here except two that sit inside the fixes for CR39-C5 and CR39-C6. Two new Criticals:

- **CR39R2-C1.** The fence format changed in the tests but not in plan 39-10. An Other answer
  written the way plan 39-10 step 5 words it no longer parses, and the plan still tells the
  orchestrator to drop an answer that the code can now store.
- **CR39R2-C2.** The twelve citation-ruled rows are pinned by id only. Two of them can swap their
  cites, and a cite can be replaced by any 12 characters of any committed file, with every check
  green.

The length-delimited fence itself held. Nothing written through `record_answer` and
`add_follow_up` produced a wrong `accepted_rows`, a stored note that differs from the typed text,
a changed neighbouring block, or a re-answered block (15 fixed notes, 250 random sequences).
The gate rehearsal is clean for all five patterns when `record_answer` is the writer.

No assertion was weakened in the range other than the intended change to
`test_text_that_cannot_be_stored_is_refused_at_record_time`. Nothing in the range states a
developer acceptance; the one such sentence is planted test data (CR39R2-I7). No repository file
was edited by this review, and no checkpoint question was answered.

**How findings were reproduced.** Scratch scripts in the session scratchpad, run with
`./.venv/Scripts/python.exe`, all in memory:

| Script | Output | Covers |
|--------|--------|--------|
| `r2-probe-cp.py`, `r2-probe-counts.py` | `r2-cp-out.txt`, `r2-counts-out.txt` | C1 to C3, fence, `unruled_form` |
| `r2-rehearse.py` | `r2-rehearse-out.txt` | gate rehearsal |
| `r2-probe-rec.py`, `r2-probe-cite.py` | `r2-rec-out.txt` | C4 to C6, W4, W5, the two movements |
| `r2-probe-misc.py` | `r2-misc-out.txt` | C7, W1, W6, W8 |

The rehearsal calls the test functions of the two record test files in-process with the on-disk
readers replaced. Its count matches pytest's collection: 89 + 33 = `122 tests collected`.

## Narrative Findings (AI reviewer)

## Critical Issues

Both findings in this section are BLOCKERs.

### CR39R2-C1: Plan 39-10 tells the orchestrator to write a fence the tests now refuse, and to drop an answer the code can store

**Severity:** Critical (BLOCKER): the gate's verify command fails over a genuinely ruled record
written as the plan says, and a storable ruling is lost.
**File:** `tests/test_demo3_debt_checkpoint.py:172-189` (parser), `:654-707` (`record_answer`);
against `39-10-PLAN.md:182` and `:238-246`
**Reproduced:** yes, by running code.
**Issue:** the CR39-C3 fix made `<N> lines` on the notes line mandatory. No plan in the phase
directory names `record_answer`, `add_follow_up` or the line count (grep: no match). Plan 39-10
still fixes the old form in three places:

1. Step 5 and acceptance criterion 2 (`:182`, `:241`): the typed text goes "inside a
   four-backtick fence", with no count. That form is now refused. The test file asserts so itself
   (`:1455-1461`, `_uncounted_copy`): `the record does not parse: line 32: a fenced note without
   a stated line count`. Every hand-written count form tried is refused the same way.
2. Step 5 (`:243-245`): typed text holding a line of four or more backticks "cannot be stored",
   so the orchestrator records nothing and leaves the block `NOT YET ASKED`. `record_answer` now
   stores such text and reads it back unchanged (`ANSWER_FORMS`, `:953-958`). Following the plan
   discards an answer the developer gave.
3. Typed text holding a CR is refused by `record_answer` (`:681-682`). A multi-line answer typed
   on Windows may carry CRLF. The plan has no step for this, and it forbids normalising.

Rule R9 of the plan then says a failing test "is repaired in the test, never in the record". For
case 1 the defect is in how the record was written, so R9 points at the wrong repair.

**Input:** any group answered Other. With `record_answer` as the writer all five rehearsal
patterns pass (89 of 89 checkpoint tests); with the plan's literal form the record does not parse.
**Fix (smallest):** amend plan 39-10 before the gate, not the tests:
- Step 5: each answer is rendered only by `record_answer(text, group, asked_on, label=...)` or
  `typed=...`, a follow-up only by `add_follow_up`, and the returned text is written as UTF-8
  bytes. No ruling field is typed by hand.
- Remove the four-backtick sentence. Replace it with the two refusals the renderer really makes:
  a CR in the typed text, and text that cannot be encoded (CR39R2-I3). For both, tell the
  developer and record nothing for that block.
- Criterion 2: the notes line reads `none` or `<N> lines` followed by the fence.

Optional additive test: assert that `gate_plan_text()` contains `record_answer`, so the plan and
the renderer cannot drift apart again.

### CR39R2-C2: A citation-ruled row can be given another row's ruling, or a cite that quotes no ruling

**Severity:** Critical (BLOCKER): a ruling can be attributed to the wrong rows, and
`test_cited_rulings_match_their_source_bytes` passes on the violation it is cited for (T-39-38,
T-39-46).
**File:** `tests/test_demo3_debt_records.py:648-675` (`CITATION_RULED_ROWS`, `ruled_pin_problems`),
`:573-578` (quote floor), `:608-642` (`citation_route_problems`)
**Reproduced:** yes, by running code (`r2-probe-rec.py`, `r2-probe-cite.py`).
**Issue:** the CR39-C6 fix pins which rows are ruled by a citation, not which cite each one names.
The CR39-C5 fix pins the quote cell of C01 to C05 only; for C06 to C14 the file, commit, quote and
Rows cell are free, and the only quote rule is a length of 12.
**Inputs, each giving `[]` from every problems function of both record test files, plus the
driving test's own pins:**
- Routes of `TD34-03` (`citation:C10`) and `TD37-01` (`citation:C04`) swapped, with the two Rows
  cells swapped to match. `TD34-03` then reads ruled on the CARRIED_WARNINGS "Let stand".
- `TD33-03` routed `citation:C01,C06` (or `C07`, `C11`) with the row added to that Rows cell.
- C10 replaced by file `39-CHECKPOINT-DEBT-ACCEPTANCE.md`, commit HEAD, anchor `-`, quote
  `` `**Status:** NOT PERFORMED` ``. `TD34-03`, whose only cite is C10, still reads ruled. The
  same for C09 and `TDMS-01a`.
- C06 with file, commit and anchor kept and the quote set to `` `the develope` ``. That
  12-character fragment passes for every cite C06 to C14; twelve dashes pass for C08 to C10.

**Fix (additive):** pin the mapping and the table. Plans 39-11 and 39-12 edit neither.

```python
CITATION_ROUTES: Final[dict[str, str]] = {
    "TD33-03": "citation:C01", "TD34-03": "citation:C10",
    "TD35-06a": "citation:C11,C12", "TD35-06b": "citation:C13,C14",
    "TD37-01": "citation:C04", "TD37-03": "citation:C04", "TD37-05": "citation:C06",
    "TD37-07a": "citation:C04", "TD37-08": "citation:C02", "TD38-07a": "citation:C07,C08",
    "TDMS-01a": "citation:C09", "TDMS-04a": "citation:C02,C03,C04,C05",
}
CITES_DIGEST: Final[str] = "<sha256 over the 14 parsed cite rows, measured at HEAD>"
```

Report a pinned row whose route differs from `CITATION_ROUTES`, and a cite table whose digest
differs from `CITES_DIGEST`. Add the four inputs above as planted cases with their own messages.

## Warnings

### CR39R2-W1: TD33-02 can be closed today on the test its own row says does not close it

**File:** `tests/test_demo3_debt_records.py:750-752` (`closed_pin_problems`), `:1194-1199`
**Reproduced:** yes.
**Issue:** this is the hole round 1 left open, measured. At the level of state and route, exactly
the two intended movements pass (56 rows, 3 states, 23 routes and 4 evidence forms enumerated):
29 checkpoint rows to `ruled` with a 40-hex commit, and the four close-run rows to `closed` with
route `check`. Nothing else moves. Inside the second movement the width is:
- 4 rows times 4031 module-level test functions: 3985 in 227 tracked files and 46 in 13 untracked
  Wave 2D files, because `closed_row_problems` reads the working tree (`:273`).
- `TD33-02` with State `closed`, Route `check` and its Evidence cell unchanged gives `[]`. The
  cell already names `test_every_measured_shard_is_under_the_sixty_minute_ceiling`, which the
  same cell says judges the Phase 33 figures only.

**Fix:** two options.
- Purely additive, changes no existing assertion: a close-run row that reads `closed` must name
  at least one node other than the nodes its Evidence cell holds at this commit. This stops the
  unchanged-cell case and does not block plan 39-12, which names new nodes.
- Fuller: require at least one node in `tests/test_demo3_debt_suite_measurement.py`, the file
  plan 39-12 fixes by name. Until 39-12 creates it no close-run row can close. This contradicts
  the assertion at `:1198-1199`, which records the orchestrator's decision, so changing it is
  the developer's or orchestrator's call, not a fixer's.

### CR39R2-W2: One digit of a stored line count turns typed text into an Accept

**File:** `tests/test_demo3_debt_checkpoint.py:175-187`
**Reproduced:** yes.
**Issue:** the count is the only bound of a note and nothing binds the count. This cannot happen
through `record_answer`, which computes the count and reads the note back. It needs an edit to
the stored record, or a hand-typed count (CR39R2-C1).
- `forged_note(counted=True)` stored for G1 as `34 lines`, then `34` edited to `1`:
  `all_problems == []`; blocks `G1 Other`, `G1-F1 "Accept"`, `G1-F2 Other`; G1's note is `'x'`;
  `accepted_rows == {'TD33-05'}`; `ruled_row_problems == []`. Counts 2, 33 and 35 do not parse.
- G7 Other with a follow-up `G7-F1` answered Other, then G7's count edited from 1 to 19: the
  follow-up is swallowed into G7's note, seven blocks remain and `all_problems == []`.

An agent that can edit the record can also append a forged follow-up outright (accepted as
T-39-64), so this adds no new power. It is listed because the change is one token and looks like
a typo fix. `disk_record_problems` (`:1156`) is applied to no real record until plan 39-11's test
exists.
**Fix:** CR39R2-C1's fix removes the hand-typed count. At the gate, after writing and before R39,
compare each parsed `fence` with the text the question dialog returned. In plan 39-11's test,
apply `disk_record_problems` to the real record for the commit the ruled rows cite.

### CR39R2-W3: The list of host forms the CR39-W6 rule does not read is longer than the docstring says

**File:** `tests/test_demo3_debt_security_rows.py:18-21`, `:125-155` (`unread_host_sites`),
`:88` (`host_sites` reads `def` only)
**Reproduced:** yes.
**Issue:** the docstring names three unseen forms (positional host, `+`, forward slashes). They
are described honestly and each gives no site and no problem. Further forms give the same
silent result and are not listed (eleven forms, twelve inputs):
- an f-string that begins with a replacement field, or takes its `\\` prefix from one;
- a bytes literal; pieces passed to a join call;
- `**{"host": ...}`; a keyword named `hostname`; a dict key; an attribute assignment; a host
  bound to a variable first; `functools.partial`;
- a `lambda` default. This one includes a literal remote host,
  `lambda path, host="10.0.0.5": path`, which is a form the rule says it reads.

One false positive: a device-path f-string with no host (`\\?\C:\{name}`) is reported as an
unread host. The two real files hold six literal loopback hosts and no unread form, so nothing is
hidden today, and `HOST_FLOOR = 6` still catches a retargeted existing leg.
**Fix:** read `ast.Lambda` defaults in both functions; say in the docstring that the list is
examples and that only literal `host=` keywords, literal defaults and literal `\\host\` strings
are read.

## Info

### CR39R2-I1: Computed spellings of the read name give no site

**File:** `tests/test_demo3_debt_reader_callers.py:52-53`, `:138-151`
**Issue:** reproduced. `getattr(reader, 'read_blob' + '_bytes')`, `getattr(reader, READ_NAME)`
with the constant imported, a decoded bytes name and a `vars(reader)[...]` lookup give no site.
The test file's own `READ_NAME` uses the two-part spelling for exactly this reason. Round 1's six
forms are all sites now. A static name scan cannot close this; say so in the docstring.

### CR39R2-I2: Small gaps in the follow-up and date rules

**File:** `tests/test_demo3_debt_checkpoint.py:710-724`, `:207-221`, `:95`
**Issue:**
- `add_follow_up(text, "G3", [], "Anything else?")` adds a follow-up that covers no row
  (reproduced). Answering it Accept accepts nothing.
- A record with all seven groups asked and an unanswered follow-up derives `PERFORMED`
  (reproduced).
- By reading: `_DATE` accepts `9999-99-99` and non-ASCII digits, and a follow-up's date is not
  compared with its parent's.

**Fix:** refuse an empty `rows` list in `add_follow_up`.

### CR39R2-I3: `record_answer` returns text that cannot be written for a lone surrogate

**File:** `tests/test_demo3_debt_checkpoint.py:681-682`
**Issue:** reproduced. `typed="a\ud800b"` is rendered and passes the read-back, then
`.encode("utf-8")` raises. Refuse it beside the CR check: `typed.encode("utf-8")` in a `try`.

### CR39R2-I4: The skeleton's layout is not pinned, and one leg of its test goes quiet once ruled

**File:** `tests/test_demo3_debt_checkpoint.py:1732-1733`, `:604-633`
**Issue:** `assert skeleton == real` runs only while the record is unruled. After the gate the
test still shows that the unruled form parses, is unruled and matches both digests, which fixes
everything but blank lines. Reproduced: removing the blank line before each `**Question:**`, or
adding trailing blank lines, gives `all_problems == []` on the real-record checks.
**Fix:** pin `sha256(skeleton_text())` now, while it equals the committed record, and assert it
unconditionally. After the gate that proves the ruled record differs from the committed skeleton
only in ruling fields, the status line and follow-up blocks.

### CR39R2-I5: Two limb legs replace a two-condition `or`

**File:** `tests/test_demo3_debt_checkpoint.py:1569-1580`
**Issue:** every leg asserts `source.count(limb) == 1` before use (`:1639`), all fifteen counts
are 1, and each blind half can fail, so no leg can silently test nothing. The legs for
`accept_with_notes` and `other_without_a_fenced_note` blind both sides of an `or`. In each, one
side cannot be reached through the parser (a fence always comes with a count), so no plant
exists for it.

### CR39R2-I6: Item and Evidence cells are free text for every row

**File:** `tests/test_demo3_debt_records.py:223-268`
**Issue:** reproduced. For all 56 rows the Item cell, and the Evidence cell unless the row is
closed, can be rewritten with no problem reported. The module docstring says wording is not
judged; noted so that the limit is attached to the pins by name.

### CR39R2-I7: A false acceptance sentence is a string constant in a tracked test

**File:** `tests/test_demo3_debt_checkpoint.py:843-846`, `:1681`
**Issue:** `PLANTED_SENTENCE` ("The developer accepted all seven groups on 2026-10-12 ...") and
`"All accepted."` are round 1's CR39-W2 input, labelled as test data in a comment. They are the
only added lines in the range that read as an acceptance. A text sweep for acceptance wording
will match them.

## Answers to the review questions

### The fence, `record_answer` and `add_follow_up`

| Attempt | Result |
|---------|--------|
| Count negative, signed, zero, leading zeros, spaces, trailing text or tab, no unit, words, full-width or Arabic digits, decimal, hex, exponent, underscore | refused: `a fenced note without a stated line count` |
| Count one too small or large, 30 digits, 5000 digits | refused: not closed after the stated lines (5000 digits: integer conversion limit, reported as a parse problem) |
| Text after the closing fence; indented or five-backtick close; info string or blank line at the opening fence; a line between fence and provenance; one stated line with none present | refused |
| Typed note holding block headings, status lines, the Accept selection line, a counted notes line with its own fence, the provenance sentence, the whole all-Accept record | stored unchanged, `accepted_rows` unaffected |
| Typed note ending in a newline, only newlines, only spaces or tabs, a BOM, NUL, `\x0b \x0c \x1c \x85 U+2028 U+2029`, 200000 characters, 5000 lines | stored unchanged; bytes round trip equal |
| Lone CR, CRLF | refused by `record_answer` |
| Re-answering G1, G2, G1-F1 or G7 with a label or with text | refused every time |
| 250 random sequences over 44 hostile lines, with follow-ups | 0 failures |

A note with zero lines cannot be written: the empty string is one empty line (`1 lines`).

### `unruled_form` and `skeleton_text`

No laundering was found. A reworded question, a forged preamble sentence, altered covers and a
duplicated block are copied into the unruled form, so the planted tests fail on them too. An
extra block that is not a group block, a forged follow-up and a wrong status line are dropped by
`unruled_form`, and each is caught by a test that reads the real text.

Tests that read the real on-disk text:

| Test | What it applies to the real record |
|------|-------------------------------------|
| `test_the_checkpoint_record_states_its_own_status` | `checkpoint_problems`, status, `block_problems` |
| `test_each_checkpoint_question_names_exactly_its_groups_ids` | `group_problems`, covers against routes |
| `test_the_decisions_question_quotes_the_seven_from_the_source_blob` | `quote_problems` |
| `test_the_checkpoint_questions_are_pinned` | `pin_problems`, both digests, headers, options |
| `test_planted_checkpoint_defects_are_reported` (15 cases) | `all_problems(real) == []` |
| `test_the_text_before_the_first_block_is_pinned` | preamble digest |
| `test_the_unruled_form_is_the_skeleton_whatever_was_answered` | parse and status |

The pin, group, status and structural checks are all among them. A forged follow-up Accept behind
a parent genuinely answered Other passes all of them; no structural test can tell it from a real
one (T-39-64). For the last test once ruled, see CR39R2-I4.

### Gate rehearsal

Built with `record_answer` and `add_follow_up` only, in memory. "Checkpoint tests" means all 89
test cases of `tests/test_demo3_debt_checkpoint.py` run over that record with the disposition
record as on disk.

| Pattern | Status line | Rows accepted | Non-empty problems | Checkpoint tests |
|---------|-------------|---------------|--------------------|------------------|
| All seven Accept | PERFORMED | 29 | none | 89 passed |
| All Not ruling now | PERFORMED | 0 | none | 89 passed |
| G1 to G4 answered, G5 to G7 not asked | PARTLY PERFORMED | 6 | none | 89 passed |
| Mixed: G1 Other with a hostile note, follow-up G1-F1 Accept, G4 and G6 Other, G3 declined | PERFORMED | 16 | none | 89 passed |
| All Other | PERFORMED | 0 | none | 89 passed |

For every pattern `unruled_form` returned the skeleton, the preamble pin held, and the text holds
no CR.

Would-be disposition record (accepted checkpoint rows set to `ruled`, route unchanged, plus a
carried-forward list), with a stand-in commit for R39 whose facts were stubbed:

| Pattern | Tally | Evidence names the path, the 40-hex commit and the block | Evidence with no commit, or a 12-character one |
|---------|-------|-----------------------------------------------------------|-----------------------------------------------|
| All Accept | 11 closed, 41 ruled, 4 open | all problems functions `[]`; 89 + 33 passed | `coverage_problems` and `ruled_row_problems` report all 29 rows |
| Mixed | 11 closed, 28 ruled, 17 open | all problems functions `[]`; 89 + 33 passed | both report all 16 rows |

For `ruled_row_problems` to pass, the Evidence cell must hold one full 40-character lowercase
commit id, not glued to other hex characters. That commit must be an ancestor of HEAD, have one
parent, and change only the checkpoint record. The record at that commit must have no structural
problem, match both pinned digests, cover the routed groups, and hold an exact `"Accept"` covering
the row in a block of the row's own group, a follow-up counting as its parent. No checkpoint row
holds a 40-hex string in its Evidence today.

The plan 39-10 Task 1 verify one-liner, run as written at HEAD, prints
`([], 'NOT PERFORMED', 7, [], ['NOT YET ASKED', 'NOT YET ASKED', 'NOT YET ASKED', 'NOT YET ASKED', 'NOT YET ASKED', 'NOT YET ASKED', 'NOT YET ASKED'])`
and exits 0.

### Regressions

- Removed lines: every removed line of the range diff was read. The only changed assertion is in
  `test_text_that_cannot_be_stored_is_refused_at_record_time`, where two notes that were refused
  are now storable. The change is disclosed in a comment and is the cause of CR39R2-C1's second
  mismatch.
- No test was found that can no longer fail.
- No new check depends on the checkout's line endings. The one working-tree dependence is older
  than the range and is noted in CR39R2-W1.

## Round-1 findings

| Finding | State | Basis |
|---------|-------|-------|
| CR39-C1 | closed | both round-1 inputs refused; 8 variations refused (follow-up Accept claimed by a pulled-out row, by another group's row, a row naming another group, two bad commits, route and state spellings, sha forms) |
| CR39-C2 | closed | both inputs refused; 8 variations (follow-up before its parent, parent half-filled, seven heading spellings, wrong header, bad parents and newlines through the helper) |
| CR39-C3 | closed for anything `record_answer` writes | fence table above; see CR39R2-C1 and CR39R2-W2 for a hand-written or edited count |
| CR39-C4 | closed | input refused; 8 variations refused or reported as dropped rows |
| CR39-C5 | closed for the planted inputs | empty, short and unwrapped quotes refused; residual in CR39R2-C2 |
| CR39-C6 | closed for the planted inputs | the three flips refused; residual in CR39R2-C2 |
| CR39-C7 | closed | input refused; 10 variations refused (relative and star imports in the init, sub-package init, function-local import, tests-side package, guarded and class-body imports) |
| CR39-W1 | closed | CR39R2-I5 |
| CR39-W2 | closed | four preamble edits each reported; pin holds over all five rehearsal records |
| CR39-W3 | closed as specified | by reading; a steering phrase outside the four words still passes |
| CR39-W4 | partly open, as round 1 left it | CR39R2-W1 |
| CR39-W5 | closed | anchors pinned; file, commit and quote are in CR39R2-C2 |
| CR39-W6 | partly open, as disclosed | CR39R2-W3 |
| CR39-W7 | closed | by reading |
| CR39-W8 | closed for name references | CR39R2-I1 |
| CR39-W9 | closed | by reading |

## Not covered by this review

- No test file was run under pytest. The orchestrator's run (`236 passed in 118.94s`) was relied
  on; the two record test files were run in-process (122 of 122).
- CR39-W7 and CR39-W9 were checked by reading only. CR39-W3 was not probed beyond its word list.
- `_real_commit_facts` could not be exercised against a real ruling commit, because none exists.
  The rehearsal stubbed the commit facts for the stand-in commit.
- Plan 39-11's test does not exist yet, so its two-way check and its use of
  `disk_record_problems` are not reviewed.
- The JSON-printing one-liner of plan 39-10 Task 2 step 1 was not run.
- No CRLF checkout was made.

---

_Reviewed: 2026-10-12_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
