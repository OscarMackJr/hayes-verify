---
phase: 39-address-tech-debt-33-38
reviewed: 2026-10-12T00:00:00Z
depth: standard
round: 3
range: 8b03519d1c..a0a0bb16ae
head_reviewed: a0a0bb16ae3c9cf7277cf1b286cd37ff85225a3a
finding_id_prefix: CR39R3-
files_reviewed: 4
files_reviewed_list:
  - .planning/phases/39-address-tech-debt-33-38/39-10-PLAN.md
  - tests/test_demo3_debt_records.py
  - tests/test_demo3_debt_checkpoint.py
  - tests/test_demo3_debt_security_rows.py
findings:
  critical: 0
  warning: 4
  info: 3
  total: 7
status: issues_found
---

# Phase 39: Code Review Report, Round 3

**Reviewed:** 2026-10-12
**Depth:** standard, with cross-file tracing into plans 39-09, 39-11 and 39-12
**Files Reviewed:** 4 (range `8b03519d1c..a0a0bb16ae`, five commits)
**Status:** issues_found

## Summary

No Critical was found in the five fixes. Both round-2 Criticals are closed for every input tried.

- **CR39R2-C1.** Plan 39-10 Task 2 now matches the code step by step. The gate rehearsal through
  `record_answer` and `add_follow_up` is clean for five answer patterns and for the procedure as
  step 5 words it: 90 + 35 tests pass in-process over each record.
- **CR39R2-C2.** Round 2's four inputs and 20 variations are each reported at the level of parsed
  cells. The digest is taken over what `parse_record` returns.
- **Plans 39-11 and 39-12.** The disposition record as each plan will write it gives `[]` from
  every problems function of both record test files, for five checkpoint outcomes, and 90 + 35
  tests pass over each. Neither the new final section nor text appended to Evidence cells trips a
  parser, pin or digest.

Four Warnings, none inside the gate's own path:

- **W1.** `parse_record` skips three kinds of row-shaped line without a message, so a table that
  reads differently on the page gives the same digest.
- **W2.** The CR39R2-W1 rule is passed by the ceiling test under another file-name case.
- **W3.** Plans 39-11 and 39-12 leave the record's tally line stale and their own line bounds
  forbid correcting it.
- **W4.** Plan 39-10 step 5 does not say how typed text reaches `record_answer`.

No assertion was weakened or removed in the range. The eight removed lines under `tests/` are
five docstring lines, one docstring line inside a function, and two `isinstance` tuples that
were widened to include `ast.Lambda`. Nothing in the range states or implies a developer
acceptance; the added lines that contain "Accept" are test data passed to `record_answer`.

No repository file other than this report was written. No checkpoint question was answered and
no answer was written into any record. `git status --porcelain | wc -l` read 265 before and
after.

**How findings were reproduced.** Scratch scripts in the session scratchpad, run with
`./.venv/Scripts/python.exe`, all in memory:

| Script | Output | Covers |
|--------|--------|--------|
| `r3-common.py` | (harness) | calls every test function of the two record test files in-process |
| `r3-baseline.py` | `r3-baseline-out.txt` | harness count over the on-disk records: 90 + 35 passed |
| `r3-probe-cite.py` | `r3-cite-out.txt` | question 1 (citation pins), question 3 (close-run rows) |
| `r3-rehearse.py gate plan` | `r3-gate-out.txt` | questions 4 and 5: five patterns, the plan's procedure |
| `r3-rehearse.py tamper` | `r3-tamper-out.txt` | question 4: 24 tampering inputs |
| `r3-rehearse.py later` | `r3-later-out.txt` | question 2: plans 39-11 and 39-12 |
| `r3-probe-sec.py` | `r3-sec-out.txt` | question 6: device paths and lambdas, 28 inputs |
| `r3-fixcheck.py` | `r3-fixcheck-out.txt` | the W1 and W2 fixes hold on the real record |

## Narrative Findings (AI reviewer)

## Warnings

All four findings in this section are WARNINGs.

### CR39R3-W1: Row-shaped lines that the parser skips are outside every pin, so two different tables give one digest

**Severity:** Warning. The parsed binding of each row to its cite stays correct, so this is not a
Critical: what differs is what a person reads in the record.
**File:** `tests/test_demo3_debt_records.py:173-177` (fenced lines), `:181` (a line that does not
start with a pipe), `:189` (a row whose first cell is `Parent`, `Row` or `Cite`); bounds
`:716-751` (`cites_digest`, `citation_pin_problems`)
**Reproduced:** yes, by running code (`r3-probe-cite.py`, inputs V6, V6b, V6c, V10 to V10h).
**Issue:** `CITES_DIGEST` and `CITE_ROW_DIGESTS` are computed over the cells `parse_record`
returns. The parser's docstring says "nothing is dropped silently". Three forms are dropped
silently, in all three tables:

1. A row-shaped line with one leading space. Markdown renders it as a table row.
2. Any row whose first cell is a header word. The header row itself is one of these, so its other
   cells are free.
3. Any line inside a fence.

**Inputs, each giving `[]` from every problems function of both record test files:**
- The real C10 row wrapped in `<!--` and `-->`, followed by
  `` | C10 | TD34-03 | `.planning/STATE.md` | 565dd1c7... | - | `the developer accepted CR34-01..13` | ``
  with one leading space. Rendered, TD34-03 reads ruled on the forged quote.
- ` | TD33-05 | superseding row | ruled | checkpoint:G1 | Accepted by the developer. |` with one
  leading space under the real TD33-05 row. The displayed State cell reads `ruled`; the parsed
  one reads `NOT YET RULED`.
- `| Cite | TD33-05 TD33-06 | accepted by the developer | - | - | ... |` added to the cite table,
  and `| Row | TD33-05 | ruled | accepted by the developer | see above |` added to Dispositions.
- The cite table's header row reworded to `... | Developer acceptance of the row |`.
- A second table under `## Cited rulings (corrected)`, and a contradicting row inside a fence.

Whitespace padding inside cells, a trailing space on the heading, and the table split under a
repeated `## Cited rulings` heading also keep the digest; those change no meaning.

Prose in the record is free text as well (the tally line rewritten to "the developer accepted
all" gives `[]`); that limit is the one round 2 recorded as CR39R2-I6.
**Fix (additive, changes no existing assertion):** one new function and one test. `r3-fixcheck.py`
shows this sketch gives `[]` on the real record.

```python
TABLE_HEADERS: Final[dict[str, str]] = {
    "## Row-ID map": "| Parent | Audit group | Item digest | Leaves |",
    "## Dispositions": "| Row | Item | State | Route | Evidence |",
    "## Cited rulings": "| Cite | Rows | File | Commit | Anchor | Quote |",
}

def table_shape_problems(text: str) -> list[str]:
    """Row-shaped lines the parser does not read, inside the three table sections."""
    # In each section of TABLE_HEADERS: the section heading appears once; no line starts a
    # fence or an HTML comment; no line has a pipe as its first non-blank character without
    # starting with it; the count of row-shaped lines is len(parsed rows) + 2; the first
    # row-shaped line equals the fixed header.
```

Plant the inputs above. Plans 39-11 and 39-12 add list items in a section of their own, so the
rule does not touch them.

### CR39R3-W2: A close-run row still closes on the ceiling test alone, spelled with another file-name case

**Severity:** Warning. CR39R2-W1 was a Warning; this is the same hole through one more spelling.
**File:** `tests/test_demo3_debt_records.py:838-841` (the new rule), `:271-278`
(`_module_functions`, `path.is_file()`), `:291-296`
**Reproduced:** yes, by running code on win32 (`r3-probe-cite.py`, section Q3).
**Issue:** the new rule subtracts `CLOSE_RUN_NODES_TODAY[row_id]` from the nodes the cell names,
comparing `(path, name)` pairs as exact strings. `closed_row_problems` then opens the path, and
on Windows `Path.is_file()` ignores case.
**Inputs:** TD33-02 with State `closed`, Route `check`, and Evidence
`` `tests/TEST_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling` ``
(or `tests/Test_Suite_Shard_Partition.py::...`). Every problems function gives `[]`. The exact
spelling gives `TD33-02: closed on no test node beyond those it named open`.

The rest of question 3, by running code:
- A node that does not exist is reported for these rows as before: missing file, missing
  function, a suffix-extended or truncated name, and plan 39-12's own node today
  (`missing test file tests/test_demo3_debt_suite_measurement.py`). The round-1 rule is applied
  to the real record by `test_closed_rows_name_existing_test_nodes` and
  `test_the_closed_rows_and_their_test_nodes_are_pinned`.
- A node that exists only in an untracked file is accepted. TD33-01 closed on the first test
  function of `tests/test_dependency_supply_chain_family.py` (one of 13 untracked files) gives
  `[]`. This is the residual round 2 measured; the fix did not change it.
- TD33-01, TD33-04a and TDMS-01c may close on the ceiling test itself. The new test asserts that
  at `:1231`, under the orchestrator's decision that any existing test may close these rows.

**Fix (additive):** in `closed_row_problems`, report a node whose file name is not spelled as the
directory lists it:

```python
if relative.rsplit("/", 1)[-1] not in os.listdir((repository_root / relative).parent):
    problems.append(f"{row[0]}: test file {relative} is not spelled as on disk")
```

All 11 closed rows of the real record pass this. Add the upper-cased spelling to
`test_a_close_run_row_closes_only_on_a_test_it_did_not_name_while_open`.

### CR39R3-W3: Plans 39-11 and 39-12 leave the record's tally line stale, and their own bounds forbid correcting it

**Severity:** Warning. No test fails; the record states figures that are no longer true.
**File:** `39-DISPOSITION.md:12-17`; `39-11-PLAN.md:156` ("No other line of the record changes")
and `:169` (at most 29 removed lines); `39-12-PLAN.md:116-117` and `:267` (at most 8)
**Reproduced:** yes, by running code (`r3-rehearse.py later`) and by reading.
**Issue:** the record's preamble reads "Tally: 43 parents, 56 leaf rows, 11 closed, 12 ruled, 33
NOT YET RULED (29 routed to a checkpoint group, 4 to the close run)". No check in either test
file reads that line, so nothing goes red. After plan 39-11 over an all-Accept record the table
holds 11 closed, 41 ruled, 4 open; after plan 39-12 it holds 15, 41, 0. The line still says 11,
12, 33.

Neither plan can correct it as written. Plan 39-11 changes all 29 checkpoint-routed rows (an
accepted row gets its state and evidence, every other row gets its block id and selection), which
uses all 29 removed lines its acceptance criterion allows. Plan 39-12 uses its 8 on four rows and
four list items.

The sentence above the tally, "No row in this record is an acceptance", also stops being true
once a row reads `ruled` on an `"Accept"`.
**Fix (smallest, no removed line, so both bounds still hold):** have each plan add one line to
the section it already writes, for example
`Tally after plan 39-11: <c> closed, <r> ruled, <n> NOT YET RULED; this supersedes the tally line at the top of this record, which is the state before the checkpoint.`
Plan 39-12 replaces that line with its own, which costs one more removed line: raise its bound
from 8 to 9. Optionally let plan 39-11's new test compare the stated figures with the parsed rows.

### CR39R3-W4: Plan 39-10 step 5 does not say how the typed text reaches `record_answer`

**Severity:** Warning. Threat T-39-64 accepts that no test can see a mis-copied answer; this is
one concrete way to mis-copy that a sentence in the plan removes.
**File:** `39-10-PLAN.md:238-246`
**Reproduced:** by reading; the rehearsal had to choose a transport because the plan names none.
**Issue:** step 5 now says the answer is written "only through `record_answer`", with the typed
text "exactly as AskUserQuestion returned it". It does not say how that text gets into the call.
Every other command in the plan is a `./.venv/Scripts/python.exe -c "..."` one-liner. Typed text
put inline in such a command passes through the shell: inside double quotes Git Bash runs a
backtick span or `$(...)` as a command and substitutes its output, and drops or rewrites quotes
and backslashes. `record_answer` reads back what it was given, so it cannot see the difference.
Round 2's W2 fix asked for a comparison of each parsed `fence` with the dialog text before R39;
the plan does not carry that step.
**Fix:** two sentences in step 5.
- The typed text is never placed on a command line. It is written to a scratch file with the
  Write tool and read back as bytes (`open(path, "rb").read().decode("utf-8")`), or given as a
  `json.loads` literal in a scratch script written with the Write tool.
- After writing and before step 7, print each answered block's parsed `fence` and compare it with
  the dialog text.

Measured here: a scratch file written with the Write tool held 0 CR bytes and exactly the 5 LF
bytes of its content, and the text read back that way was stored unchanged.

## Info

### CR39R3-I1: Plan 39-10 Task 2 still sends the reader to the uncounted fence in plan 39-09

**File:** `39-10-PLAN.md:167`; `39-09-PLAN.md:67-72`
**Issue:** Task 2's `read_first` names plan 39-09's section "The record's format, fixed". That
section still says an Other answer is "the typed text on the lines that follow inside a fence of
four backticks", with no line count. The parser refuses that form
(`line 47: a fenced note without a stated line count`, reproduced). Step 5's helper-only rule
overrides it, so the gate does not fail if step 5 is followed.

No other instruction in 39-10-PLAN.md, 39-11-PLAN.md or the checkpoint record's preamble
contradicts the counted fence or the helper-only rule. The preamble's "the orchestrator alone
writes that block's four ruling fields exactly as `AskUserQuestion` returned them" is compatible
with writing through a helper, and the preamble is pinned.
**Fix:** add "(superseded for the notes field by step 5: `<N> lines` and `record_answer`)" to the
`read_first` line, or `record_answer` and `add_follow_up` to the list of functions it names.

### CR39R3-I2: A refused answer leaves an asked block reading NOT YET ASKED

**File:** `39-10-PLAN.md:244-246`; `tests/test_demo3_debt_checkpoint.py:702-703`
**Issue:** reproduced: typed text `first line\r\nsecond line` is refused
(`typed text holding a CR byte cannot be stored`), the block stays `NOT YET ASKED` /
`NOT YET RULED`, and the status reads `PARTLY PERFORMED`. That is what round 2 proposed and what
the plan says. The record then says a group was not asked when it was. The plan names no re-ask
and no place to record the refusal.

CR39R2-I3 is unchanged: for a lone surrogate `record_answer` returns text and `.encode("utf-8")`
raises `UnicodeEncodeError`, so nothing is written, but the plan names only the CR case.
**Fix:** one sentence in step 5: the orchestrator asks that one group again once, and step 10's
SUMMARY names any group that was asked and whose answer could not be stored.

### CR39R3-I3: Whitespace-only lines are unreported in two places, one of them not stated

**File:** `tests/test_demo3_debt_checkpoint.py:155-156` (parser), `:613-633` (`unruled_form`)
**Issue:** reproduced; 90 + 35 tests pass over each input.
- Blank or whitespace-only lines (tab, U+3000, U+001C) after a trailing follow-up block. This is
  the fixer's first stated limit. No other check reports it.
- Blank or whitespace-only lines between the four ruling fields of a primary block. The parser
  skips them and `unruled_form` replaces the span they sit in. This one is not stated.

Neither holds a visible character. Also unreported, by design: an asked date of `9999-99-99`, a
route naming a cite twice (`citation:C01,C01`), and a route's cites in another order.
**Fix:** none needed. To close both, compare each answered block's lines from `**Asked:**` to
`**Provenance:**` with what `with_answer` would render for the parsed fields.

## Answers to the review questions

### 1. CR39R2-C2: closed

| Input | Result |
|-------|--------|
| Round 2 input 1: TD34-03 and TD37-01 swap cites, Rows cells swapped | two route messages, C04 and C10 row digests, table digest |
| Round 2 input 2: TD33-03 given C06, C07 or C11 | route message, that cite's row digest, table digest |
| Round 2 input 3: C10 replaced by the checkpoint record at HEAD | C10 row digest, table digest |
| Round 2 input 4: `` `the develope` `` on C06; twelve dashes on C08 | row digest, table digest |
| Double space inside a quote; quote unwrapped; file cell unwrapped; `-` anchor wrapped | row digest, table digest |
| Cite row duplicated | `cited more than once`, table digest |
| A 15th cite | `not one of the pinned 14`, table digest |
| Rows cell reordered, or given a double space | row digest, table digest |
| Route with a space, or a lower-case cite | route message and three others |
| Citation row's State changed to `NOT YET RULED`, `closed` or `Ruled`, route kept | `coverage_problems` and `ruled_pin_problems` |
| Citation row moved to `checkpoint:G1`, ruled or not | route message, `ruled_pin_problems`, group messages |
| Checkpoint row moved to `citation:C01` with the Rows cell extended | `ruled_pin_problems`, row digest, table digest, group messages |
| Route's cites reordered; a cite named twice | not reported; same set of cites |
| Header reworded; header-word row; leading-space row; fenced row; second table | not reported: CR39R3-W1 |

Cells are normalised by `str.strip()` only, after splitting on unescaped pipes; the text has
CRLF mapped to LF. Backticks are part of the hashed cell. Two different on-disk tables can parse
to the same cells: see CR39R3-W1.

### 2. The pins do not block plans 39-11 and 39-12

Built in memory from the on-disk record. Plan 39-11: accepted checkpoint-routed rows set to
`ruled`, route kept, Evidence extended with the record's path, a 40-character commit, the block
id and the selection line; other checkpoint-routed rows keep `NOT YET RULED` with the block id and
selection appended; one final section `## Carried forward (NOT YET RULED)` of plain list items.
Plan 39-12, on top of that: the four close-run rows closed, route `check`, Evidence naming the
measurement record, a run commit and the plan's nodes; their four list items removed.

| Checkpoint outcome | After 39-11 (closed, ruled, open) | After 39-12 | Non-empty problems | Tests, each stage |
|--------------------|-----------------------------------|-------------|--------------------|-------------------|
| All seven Accept | 11, 41, 4 | 15, 41, 0 | none | 90 + 35 passed |
| Mixed (Other, follow-up, declines) | 11, 35, 10 | 15, 35, 6 | none | 90 + 35 passed |
| G1 to G4 Accept, rest not asked | 11, 31, 14 | 15, 31, 10 | none | 90 + 35 passed |
| All Not ruling now | 11, 12, 33 | 15, 12, 29 | none | 90 + 35 passed |
| Not performed | 11, 12, 33 | 15, 12, 29 | none | 90 + 35 passed |

Removed lines: 29 for plan 39-11 (0 on the not-performed branch), 8 for plan 39-12; both at the
plans' bounds. No CR byte.

What was stubbed, exactly:
- The ruling commit does not exist. The stand-in id is `39` repeated 20 times. For that id only,
  `_real_checkpoint_text_at` returned the in-memory answered record and `_real_commit_facts`
  returned `(True, [CHECKPOINT_RELATIVE])`. Unstubbed, each ruled row is reported as
  `commit 3939... cannot be read`, as it should be.
- `tests/test_demo3_debt_suite_measurement.py` does not exist. For that path only,
  `_module_functions` returned the eight function names plan 39-12 fixes.
- `checkpoint_text` and `disposition_text` returned the in-memory texts.
- Git reads were memoised for speed; no result was changed.

The new final section is not one of the three parsed sections, so `parse_record` does not read
it. `statement_sections` still finds S1 to S4. The preamble tally line is read by no check and
goes stale: CR39R3-W3. Plan 39-11's own test does not exist yet and was not reviewed.

### 3. CR39R2-W1: closed for the exact spelling

See CR39R3-W2.

### 4. The skeleton pin holds, and hides nothing that matters

Through `record_answer` and `add_follow_up` only: all-Accept, all-Not-ruling-now,
first-four-only, a mix (G1 Other with a 41-line hostile note holding a forged block, a status
line, a table row with a 40-character id and fence lines; an answered follow-up; Accepts; a
decline; G6 Other) and all-Other. For each: `unruled_form` is the skeleton, `skeleton_problems`
and `all_problems` are `[]`, no CR, and 90 + 35 tests pass. The hostile note is stored unchanged.

| Tampering on an answered record | Reported on the real text by |
|---------------------------------|------------------------------|
| `Covers rows` of an answered block changed (three forms) | `checkpoint_problems`, `group_problems`, the skeleton pin; the question digest when the question is changed to match |
| A second answered block for the same group, adjacent or at the end | status, primary order, duplicate heading, question digest, skeleton pin |
| A block answered `"Accept"` with its question reworded | question digest, skeleton pin |
| A follow-up answered `"Accept"` under a parent answered `"Not ruling now"` | `checkpoint_problems`; the skeleton pin does not see it |
| Text after the last block | parse error; also the skeleton pin when the last block is primary |
| A status line with trailing text; a second status line | `checkpoint_problems` |
| Blank lines after a last primary block | the skeleton pin only |
| Blank lines after a trailing follow-up; whitespace lines between ruling fields | nothing: CR39R3-I3 |

The fixer's two limits:
1. Trailing blank lines after a follow-up are dropped unreported. Confirmed, and no other check
   reports them. Whitespace only.
2. A forged follow-up is dropped by `unruled_form` and caught elsewhere. Confirmed when the parent
   was never asked or was answered with a label (`checkpoint_problems`, applied to the real text
   by `test_the_checkpoint_record_states_its_own_status`). Not caught when the parent was
   genuinely answered Other: a follow-up answered `"Accept"` that covers the row the note pulled
   out passes every check, and the two helpers build the same block. That is threat T-39-64,
   accepted in plan 39-10, and round 2 said the same.

Also unchanged from round 2: a stored count edited from 34 to 1 turns the forged block inside a
note into a real follow-up, with no check reporting it (CR39R2-W2).

### 5. Plan 39-10 after ca5fe2645d

Step 5 against the code:

| Plan wording | Code | Match |
|--------------|------|-------|
| written only through `record_answer`; a follow-up only through `add_follow_up` | the two renderers; a hand-written uncounted fence does not parse | yes |
| a selected label gives that label in double quotes with notes `none` | `G1: 2026-10-12 "Accept" none`, fence `None`, fixed provenance | yes |
| Other gives `Other`, `<N> lines`, the text as N lines in a four-backtick fence | `Other`, `6 lines`, stored text equal to the typed text | yes |
| text holding backtick lines is storable | a note with two four-backtick lines, a pipe and an Accept selection line is stored; `accepted_rows` unchanged | yes |
| a CR is refused; nothing recorded; block left NOT YET ASKED | `ValueError`; G3 unchanged; status `PARTLY PERFORMED` | yes |
| the status line is re-derived by the helper | `rederived` inside `record_answer` | yes |

The rehearsal as worded (G1 label, G2 typed text read from a Write-tool file, G3 refused for a
CR, G4 to G7 not asked): `all_problems` and `skeleton_problems` are `[]`, 0 CR bytes, 90 + 35
tests pass.

- `gate_plan_problems(gate_plan_text())` is `[]`: the plan carries `autonomous: false` and
  exactly one blocking `checkpoint:human-verify` task. The plan text names `record_answer` and
  `add_follow_up`.
- Task 2's verify command reads the working tree, not a commit. It passes before the answers
  (the orchestrator's run; 90 + 35 in-process here), after them for every pattern above, and
  before R39 exists.
- Remaining contradiction: CR39R3-I1. Remaining gaps: CR39R3-W4, CR39R3-I2.

### 6. Device paths and lambdas: no fail-open found

The two real files give six literal loopback hosts, no unread form and no problem. Over 28 inputs:
- A `lambda` default is read like a `def` default: positional, keyword-only, positional-only and
  nested. A remote literal is reported; a name, `None` or bytes default is reported as unread.
- The device-path exemption fires only when the literal begins `\\?\` or `\\.\` followed by a
  drive letter and a colon. `\\?\UNC\<host>\` and `\\.\UNC\<host>\` are still read, in either
  case, with the host literal or from a field. `\\?\GLOBALROOT\...` and `\\?\Volume{...}\` in an
  f-string are still reported. A host spelled `C:` after two backslashes is still reported.
- No remote host form begins with a drive letter after the device prefix, so nothing that was
  reported before is now read as local.

Not seen, and not new: a plain literal `\\?\GLOBALROOT\Device\Mup\<host>\...` gives no site. The
docstring's list of unseen forms says it is not complete.

### 7. Regressions

None. See the summary for the eight removed lines.

## Round-2 findings

| Finding | State | Basis |
|---------|-------|-------|
| CR39R2-C1 | closed | step 5 and criterion 2 match the code; rehearsal clean; residuals CR39R3-I1, CR39R3-W4, CR39R3-I2 |
| CR39R2-C2 | closed | four inputs and 20 variations reported at parsed-cell level; display-level residual CR39R3-W1 |
| CR39R2-W1 | closed for the exact spelling | CR39R3-W2; the untracked-file width is unchanged |
| CR39R2-W2 | open, not in the range | the plan removes the hand-typed count; an edited stored count is still unreported, and the comparison step is not in the plan (CR39R3-W4) |
| CR39R2-W3 | closed | docstring, lambda defaults and the device path; no fail-open in 28 inputs |
| CR39R2-I1 | not in the range | not re-checked |
| CR39R2-I2 | not in the range | not re-checked |
| CR39R2-I3 | open, not in the range | reproduced: `record_answer` returns, encoding raises (CR39R3-I2) |
| CR39R2-I4 | closed | the skeleton is pinned and asserted unconditionally; holds for five patterns; CR39R3-I3 for the two whitespace cases |
| CR39R2-I5 | not in the range | unchanged |
| CR39R2-I6 | not in the range | unchanged; CR39R3-W1 extends it from cell wording to whole unparsed rows |
| CR39R2-I7 | not in the range | unchanged; no new such string was added |

## Not covered by this review

- No test file was run under pytest. The orchestrator's run at `a0a0bb16ae` (`297 passed in
  285.99s`) was relied on. The two record test files were run in-process: 125 of 125 over the
  on-disk records.
- `_real_commit_facts` and `_real_checkpoint_text_at` were not exercised against a real ruling
  commit, because none exists.
- Plan 39-11's test (`consistency_problems`) and plan 39-12's test file do not exist and were not
  reviewed. Their acceptance one-liners (the tally command, the manifest figures command) were
  read, not run.
- The 39-11 and 39-12 records were built by this review's own script from the plans' wording. An
  executor's wording of the appended Evidence sentences may differ.
- CR39R2-I1 and CR39R2-I2 were not re-probed.
- No CRLF checkout was made, and no case-sensitive file system was tried for CR39R3-W2.
- Whether AskUserQuestion can return a CR in typed text was not measured.

---

_Reviewed: 2026-10-12_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
