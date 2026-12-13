---
phase: 86-end-suite-disposition-closure
reviewed: 2026-12-13T19:09:54Z
depth: deep
files_reviewed: 2
files_reviewed_list:
  - .planning/phases/86-end-suite-disposition-closure/86-SITTING-CHECK.py.txt
  - .planning/phases/86-end-suite-disposition-closure/86-SITTING-PACKET.md
findings:
  critical: 2
  warning: 3
  info: 6
  total: 11
status: issues_found
---

# Phase 86: Code Review Report (SIT86 and the sitting packet, before any question)

**Reviewed:** 2026-12-13
**Depth:** deep (SIT86 cross-read against SIT84, 86-01-PLAN, 86-02-PLAN; answered records built and judged)
**Files Reviewed:** 2, committed at C86-K 00eb90f32d
**Status:** issues_found

## Summary

The question for this review was whether SIT86 could misjudge a ruled record written in the 86-02 section format.
To test it, I built answered records in scratch (`C:/temp/v72-p86/review/`, built by `probe.py`, never in the repo) in
the exact 86-02 format, with a preamble of the kind 86-02 Task 1 describes. I judged each one with SIT86's own
`record_problems` and `tally_lines`. Repository porcelain was 266 before and after.

**What is sound (verified, not assumed):**
- `--self-test` gives `SELF-TEST 65/65`, exit 0. `--check-packet` gives `ENTRIES 13`, `ROWS 12`, `ASKS 1`,
  `PROBLEMS 0`.
- **Payloads match the comparison.** The `--questions` payloads (4 CALL lines, `QUESTIONS 13`) were turned into
  `` - `label` -- "desc" `` lines and parsed back with SIT86's own regex. All 13 match the packet's (label, desc)
  pairs exactly, and the question and header match too. So `S.options_drift` compares the same strings the developer
  will see. Headers are at most 11 characters.
- **Clean records pass.** One record takes every recommendation, the other takes every non-recommended option. Both
  give `PROBLEMS 0`. Their tallies are `TALLY FIX 4 ACCEPT 8 PLACEMENT LEFT-OUT` and
  `TALLY FIX 8 ACCEPT 4 PLACEMENT LISTED`. "(Recommended)" labels are matched exactly, and Fix is decided by option
  index, so a recommended option 2 (P86-07, 08, 09, 12) is counted as FIX.
- **The executor's deviation is correct.** The record-side route check is limited to rows (`n != top`, :396). P86-13
  has no ROUTE line by design (packet-side :211-212), and `--routes` and `--tally` exclude it the same way. No false
  clean follows from it.
- **Follow-up order and notes.** A follow-up section written after CALL 4 (R86-05a placed after R86-13) is clean. A
  free-text note that mentions another entry rules nothing and is not counted.
- **`--rev` reads committed bytes.** It reads through `git cat-file blob` (bytes, cwd = ROOT). Relative and backslash
  paths work. An absolute path or an option-shaped rev is refused, exit 2.
- **The packet matches the plan.** All 13 evidence anchors match HEAD by `grep -nF`. Labels, recommendations
  (Accept 8, Fix 4, P86-13 Leave out), NAMEs, ROUTE 2 lines, the P86-13 descriptions and the EVIDENCE all match
  § The 13 packet entries, apart from the wording notes in IN-05.

**What is not sound:** two record shapes the 86-02 procedure itself allows produce false PROBLEMS on a correct,
developer-answered record (CR-01, CR-02). Both are in the free-text and follow-up path. No earlier sitting record
(80, 83, 84) contains a follow-up section, so this path has never run on a real record. Form D rehearses it in a shape
86-02 does not prescribe. This is the Phase 39 trap: the check passes the forms it built but fails the record the
procedure produces.

## Critical Issues

### CR-01: A follow-up section recorded as 86-02 prescribes fails `S.question`; the only way to clean it is to misstate the question

**Misjudges a ruled record: YES (false PROBLEM; the remedy produces a false clean).**

**File:** `86-SITTING-CHECK.py.txt:340-342` (also `:526-535`, `:551-561`, `:630-633`)

**Issue:** SIT86 requires every section, including a suffixed follow-up `R86-NNa`, to have
`**Question as asked:**` equal to the packet entry's QUESTION. 86-02-PLAN Task 2 step 3 (lines 154-156) says the
follow-up is asked "in its own call ..., quoting the free text and re-offering the same two options". A follow-up that
quotes the free text is a different question. If the orchestrator records it verbatim, SIT86 reports
`S.question ... question as asked differs from packet`.

That problem is not curable within 86-02's rules. Task 3 allows the orchestrator to correct only its own heading,
packet-row, option and relay lines. It does not list the question line, and it allows no route that fixes the problem
without falsifying the record. The only way to reach `PROBLEMS 0` is to write the packet QUESTION in place of the
question actually asked, which is a false transcription (see `r4_followup_packet_question.md`, which gives
`PROBLEMS 0`).

The rehearsal hides this. `build_form` writes the packet question into the follow-up (`:530`), so form D passes with
the one shape the procedure will not produce.

**Reproduction:** `C:/temp/v72-p86/review/r3_followup_question_quotes_free_text.md`. R86-05 has the free text
"Accept, but note the regex in the Phase 87 notes". R86-05a asks
`You answered "<free text>" for P86-05 CR85-IN-07. Which of the two offered options do you select?` and the answer
is `Accept (Recommended)`. Result: `PROBLEM S.question ## R86-05a -- CR85-IN-07 (follow-up): question as asked differs
from packet`, `PROBLEMS 1`.

**Fix:** fix the follow-up question as a template and check that template for suffixed sections. Also make form D
build the follow-up with the template, and add a plant in which a follow-up carries the bare packet question.

```python
FOLLOW_Q = 'Phase 86 sitting, follow-up on {tag} {rid}: you answered "{free}". Which of the two offered options?'
# record_problems, per section s with suffix:
if e is not None:
    if not s["suffix"]:
        want_q = e["question"][:1]
    else:
        prev = by_num[n][-2] if len(by_num[n]) >= 2 else None   # section just before this one
        free = prev["sels"][0][1:-1] if prev and len(prev["sels"]) == 1 else None
        want_q = [FOLLOW_Q.format(tag=f"P86-{n:02d}", rid=e["rid"], free=free)] if free else None
    if want_q is None or s["questions"] != want_q:
        probs.append(("S.question", ...))
```

(Move the S.question leg so it runs after `by_num.setdefault(n, []).append(s)`.) State FOLLOW_Q verbatim in 86-02
Task 2 step 3.

### CR-02: The developer's own verbatim free text fails `S.agent_marker` when it contains an everyday word on the BANNED list

**Misjudges a ruled record: YES (false PROBLEM with no remedy path).**

**File:** `86-SITTING-CHECK.py.txt:45`, `:365-372` (self-test `:750-752` asserts this behaviour)

**Issue:** For every non-last section, SIT86 applies `banned_in` to the developer's free-text answer. The list is
`agent`, `inferred`, `assumed`, `presumed`, `unruled`, `auto-approv`, `on behalf`. These words exist to flag
agent-authored packet or ruling text, but the developer's answer through "Other" is developer-authored by definition.
In this repository the developer routinely talks about agents.

86-02 Task 3 says "A selection line is never edited". Task 3 lists `S.not_offered`, `S.selection_count` and
`S.unruled` as settled by asking the developer, but not `S.agent_marker`. A correct record therefore STOPs
permanently.

**Reproduction:** three records in which R86-12 holds a free-text base answer and R86-12a selects
`Fix in Phase 86 (Recommended)`:
- "Fix it, but let the agent write the test after the freeze"
- "I assumed this was fixed in 85; fix it now"
- "Leave the wording unruled; take option 1"

Each gives `PROBLEM S.agent_marker ... answer '<text>'`, `PROBLEMS 1` (`r5_banned_*.md`).

**Fix:** do not apply BANNED to developer answers. The ruling is the last section's selection, and that must already
be an offered label. No offered label contains a banned word, so the banned check on the final selection (:383) adds
nothing beyond a different sub-id. Agent authorship is guarded by the checkpoint, not by vocabulary. Keep the
quoted-string and "not an offered label" legs:

```python
for t in secs_n[:-1]:
    if len(t["sels"]) != 1:
        continue
    u = t["sels"][0]
    if not (len(u) >= 2 and u[0] == u[-1] == '"'):
        probs.append(("S.not_offered", f"{t['head']}: answer is not a quoted string"))
    elif u[1:-1] in offered_labels:
        probs.append(("S.section_id", f"{t['head']}: a follow-up after an offered label"))
```

Replace the self-test plant at :750-752 with a positive case asserting that this text gives a clean record. Keep the
S.agent_marker plants on the packet (:659-661) and on the final selection (:714-716).

## Warnings

### WR-01: Multi-line verbatim text cannot be recorded; a multi-line answer or note produces a false PROBLEM

**Misjudges a ruled record: YES (false PROBLEM).**

**File:** `86-SITTING-CHECK.py.txt:280`, `:286-290`, `:369-370`, `:378-381`

**Issue:** The record format is line-based. The selection and notes are "verbatim", but only the first line of
`**Selection (verbatim):** "..."` is read, and every body line matching `` ^- `...` -- "..."$ `` is taken as an
offered option.

**Scenarios:**
1. **Multi-line "Other" answer.** "Fix it.\nBut only the test, not the docstring" leaves the selection line
   unterminated, giving `S.not_offered ... answer is not a quoted string` (`r7_multiline_free_text.md`).
2. **Multi-line free-text note.** A note whose second line is `` - `Accept` -- "my own words" `` gives
   `S.options_drift` (`r11_notes_with_option_shaped_line.md`).

Neither can be fixed without editing the verbatim text.

**Fix:** define an escaping rule in 86-02 (for example, record a newline as the two characters `\n` and state this
in the preamble). In SIT86, parse offered lines only between `**Options offered, in order:**` and the next blank line,
not anywhere in the body. Add a plant for each.

### WR-02: Nothing on the record side enforces T-86-17's "P86-13 read as reopening R84-16"; an extra ruling line inside R86-13 passes

**Misjudges a ruled record: YES (false clean).**

**File:** `86-SITTING-CHECK.py.txt:265-292` (the parser ignores every unrecognised body line); 86-02-PLAN T-86-17
(line 282)

**Issue:** T-86-17 names `S.section_id` and `S.extra`, run "on the scratch and committed copies", as the mitigation.
`S.extra` is packet-only (:177-180, :229-230), and `S.section_id` checks only headings and packet-row lines. I
inserted `**Ruling on R84-16:** reopened; Fix in Phase 86` into the R86-13 section. The record judged `PROBLEMS 0` and
the tally printed `PLACEMENT CHECK83-PIN LEFT-OUT` (`r9_p86_13_carries_r84_16_ruling.md`). The same hole admits any
extra ruling-shaped line in any section. Under CLAUDE.md § Threat models, a mitigate row whose named check does not
exist is not a mitigation.

**Fix:** add a structural whitelist per section. Every non-blank body line must be one of: the heading, the
`**Packet row:**` line, `**Question as asked:**`, `**Options offered, in order:**`, an option line,
`**Selection (verbatim):**`, `**Free-text notes (verbatim):**` or the relay line. Anything else is
`S.section_id ... unexpected line`. Add an in-memory plant (the r9 line) and cite the plant in T-86-17.

### WR-03: P86-11's Fix option tells the developer "Additive only." directly after saying it edits an existing assertion line

**Misjudges a ruled record: no.**

**File:** `86-SITTING-PACKET.md:167`; enforced by `86-SITTING-CHECK.py.txt:58`, `:201`

**Issue:** The option-2 description reads "...this edits the existing assertion line assert not control_raised,
control_plant, which D86-02 makes a STOP ... Additive only." The developer is asked to rule on text that contradicts
itself. SIT86 makes the contradiction mandatory, because every row's option 2 must end with FIX_TAIL.

**Fix:** before any question, in one C86-K replacement commit: allow P86-11's tail to be " Not additive: STOP per
D86-02." (or drop FIX_TAIL for entries whose NAME is marked (existing)), and update the packet line and the self-test.
If the orchestrator prefers to leave the packet unchanged, put this to the developer as a route question instead.

## Info

### IN-01: The FIXITEM line for P86-04 carries a test name with spaces

**Misjudges a ruled record: no.**

**File:** `86-SITTING-CHECK.py.txt:461`; `86-SITTING-PACKET.md:84`

**Issue:** `FIXITEM P86-04 CR85-IN-06 RULING R86-04 TEST option-shaped sitting path is refused`. A consumer that
splits on whitespace reads the test as `option-shaped`. 86-05 reads only the PLACEMENT line, so no current consumer
is affected.

**Fix:** print the name backticked, or state "rest of line" in the usage comment.

### IN-02: An entry answered only in free text reports S.not_offered with `UNRULED 0`

**Misjudges a ruled record: no.** The record is refused because PROBLEMS is above 0.

**File:** `86-SITTING-CHECK.py.txt:386-389`, `:416`

**Issue:** 86-02 step 3 says that entry "stays unruled", but the UNRULED count leaves it out
(`r12_free_text_left_unruled.md`: `UNRULED 0`, `PROBLEMS 1`). A reader who greps for `UNRULED 0` alone is misled.
86-02 requires both lines, so the gate holds.

**Fix:** count a final free-text selection under UNRULED as well, or document that UNRULED counts only missing
sections.

### IN-03: `--questions` emits payloads without validating the packet

**Misjudges a ruled record: no.**

**File:** `86-SITTING-CHECK.py.txt:248-261`

**Issue:** It prints payloads (with `""` for a missing header) even when the packet is invalid. 86-02 Task 1 runs
`--check-packet` first, so this is defence in depth only.

**Fix:** return 1 with `REFUSED packet PROBLEMS n` when `packet_problems` is non-empty.

### IN-04: `--rev` has no positive self-test case, and absolute paths are refused

**Misjudges a ruled record: no.** It fails closed.

**File:** `86-SITTING-CHECK.py.txt:478`, `:822-831`

**Issue:** The self-test covers only refusals. The positive byte read was confirmed here by hand (packet-as-record at
00eb90f32d is read and judged). An absolute sitting path gives `REFUSED blob`, exit 2. 86-02 Task 3 passes the
relative `PH/...` path, so it works.

**Fix:** add a positive `--rev` case once C86-S exists, or note "repo-relative paths only" in the usage text.

### IN-05: Packet CHANGE clauses differ slightly from § The 13 packet entries

**Misjudges a ruled record: no.**

**File:** `86-SITTING-PACKET.md:59`, `:107`, `:143`, `:167`

**Issue:** P86-02 says "passes an onerror handler" where the plan says "passes an `onerror`". The inner backticks of
the plan's CHANGE text for P86-02, 06, 09 and 11 were dropped. Dropping them is forced, because the route leg
(`:157-159`) allows exactly one backticked name per Fix description. The meaning is unchanged.

**Fix:** note the backtick removal in the packet Errata, or leave as is.

### IN-06: The plan's wording on matching "(Recommended)" differs from the code

**Misjudges a ruled record: only if a relay strips the mark.**

**File:** `86-SITTING-CHECK.py.txt:386-388`, self-test `:710-713`

**Issue:** 86-01 Task 2 says a selection "is judged by its base label after removing a trailing (Recommended), and
must equal an offered label exactly". The code requires exact equality with the full offered label, so `"Accept"`
against `Accept (Recommended)` is `S.not_offered`. That is correct while AskUserQuestion returns the label verbatim,
which is how the 86-02 format records it.

**Fix:** none needed in code. Align the plan sentence with the code in the 86-02 preamble so a transcriber never
records the base label.

---

_Reviewed: 2026-12-13_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
