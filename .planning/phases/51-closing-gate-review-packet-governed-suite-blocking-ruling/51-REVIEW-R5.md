---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-09T22:00:00Z
round: 5
base: fed1463946
head: e38061fee1
depth: deep
files_reviewed: 4
files_reviewed_list:
  - tests/test_v61_closing_packet.py (51-20 Task 1: clause 1927-1930, block 2144-2280)
  - tests/v61_closing_gate.py (51-20 Task 2: I3 comment 2010-2011, clause 2041-2043, block 2048-2065)
  - tests/test_v61_closing_gate.py (51-20 Task 2: block 1511-1695)
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-20-REHEARSAL.py.txt
findings:
  critical: 1
  warning: 1
  info: 5
  total: 7
status: issues_found
---

# Phase 51: Code Review Report (round 5)

**Reviewed:** 2026-11-09. Diff fed1463946..e38061fee1 (gap plan 51-20: baca732b76, e38061fee1),
only on the four files named in the dispatch. I did not use the commit-message fallback. `git
diff --quiet e38061fee1 HEAD` on those four paths exits 0, so HEAD (e4d303afc4) holds the same
bytes.
**Depth:** deep
**Files Reviewed:** 4
**Status:** issues_found

Every probe ran through `./.venv/Scripts/python.exe` from a file in the session scratchpad. No
plant was executed. Plants were built as text, served through rebound readers (`g._committed_blob`,
`_head_names`), and read only by gate functions. Each rebinding was an in-memory
`pytest.MonkeyPatch` or a module attribute that was set back, undone in `finally`. Each probe's last
line shows the real state restored. No tracked file was edited, and nothing in the repository was
written except this report. No permission, guard or classifier denial occurred.

## Summary

**One Critical remains (CR51R5-C1).** 51-20's own W1 fix adds it. The pin check
`skeleton_pin_problems` is the named mitigation for T-51-209 ("a ruled form put into
SKELETON_BLOB_IDS so a reverted ruling passes"). It decides "ruled" through `checkpoint_state` and
`ruled_selection`, and both are blind to a MALFORMED blob's rulings:
- `checkpoint_state` returns MALFORMED before it looks at any body;
- `ruled_selection` reads only items that have exactly one recognised heading.

So a fully ruled record with:
- a duplicated heading,
- or one committed under item titles that were later renamed,

passes the check once pinned. With it pinned:
- `record_touched_in_history` skips it;
- `record_ruled_in_history` reads it as not PERFORMED;
- `committed_ruling_problems` is `[]` over a reverted chain with no F.

The B1 plants hold 24-25 parsed selections each, so they cannot show this.

**One Warning (CR51R5-W1).** CR51R4-W2 is closed for `..` range headings and for mentions. It is
not closed for multi-id headings that open with their first id (`## R48-11, R48-12, R48-13` and
`## R48-08, header "Guard" and R48-09, ...`). Under these, sibling-only ids still bind `named`
through the first id. This is the planner's Q3, and it is a defect, not only a block-end question.
No claim row reaches it at HEAD.

The five Info items are a check clause that no test needs, a stale docstring, Q1, Q2, and an exact
equality pin.

The committed rehearsal prints its eleven registered lines and `REHEARSAL OK` (exit 0). The scoped
test files give `76 passed in 291.85s` (40 + 36).

## Closure of round 4's findings

| R4 finding | Status | Evidence |
|---|---|---|
| CR51R4-W1 (unruled skeleton variant read as ruled, uncleanable) | **Closed for its DoS; the fix opens CR51R5-C1** | The re-render case is fixed: with `render_checkpoint_skeleton` giving `older` and the real blob at RECORD_COMMIT, the reading is `[False, False, []]` armed and `[True, True, [FREEZE_UNREAD_PROBLEM]]` with `SKELETON_PIN_ARMED` False (A2, which passes at HEAD and under the SIM). A CRLF or extra-blank copy is still read as ruled until it is pinned, and it can now be cleared by a pin edit, because `skeleton_pin_problems` accepts it (`older`, `crlf` and `extra` pinned each give `[]`, `p51-r5-mut2.txt`). The pin is exact by blob id (A3). R4's reworded premise (Q1) was not built; see IN-03. |
| CR51R4-W2 (range heading read as an endpoint's own block) | **Partly closed** | `..` ranges and mentions no longer open a block. Of the 19 `## R51-a..R51-b` headings, none opens. `## R50-12, header "R50-07 files"` and the R44-95 mention sections do not open. The armed openings for R51-59, R51-60, R50-07 and R44-95 are as pre-registered. CR51R3-I1 via R51-59 is `unbound`, and the split stays 19/8/18 armed and disarmed. Multi-id headings in comma or `and` form still open as the first id's block (CR51R5-W1). |
| CR51R4-I3 (stale `record_ruled_in_history` docstring) | **Closed** | The correction comment is at `tests/v61_closing_gate.py:2010-2011`, and the hunk removes 0 lines. The same class recurs in `record_touched_in_history`'s docstring (IN-02). |

## Critical Issues

### CR51R5-C1: The pin check cannot see a ruling inside a MALFORMED blob, so a pinned ruled form passes it and is unruled

**File:** `tests/test_v61_closing_gate.py:1545-1548` (the "ruled" test in `skeleton_pin_problems`);
`tests/v61_closing_gate.py:2041-2043` (the pin clause that then skips the blob);
`tests/test_v61_closing_gate.py:1671` (B1 plants only forms that carry parsed selections)

**Issue.** `skeleton_pin_problems` refuses a pinned blob only when
`g.checkpoint_state(text) == "PERFORMED"` or `g.ruled_selection(text)` holds a value. For a
MALFORMED blob, neither test reads the rulings:
- `checkpoint_state` (`v61_closing_gate.py:1005-1018`) returns MALFORMED as soon as any item
  heading is missing or duplicated. It never reaches the bodies.
- `ruled_selection` reads bodies through `_item_blocks` (`:729-740`), which drops every item
  without exactly one heading that matches today's `ITEM_TITLES`.

A ruled record that is MALFORMED under today's code therefore reports no selection.

The check cannot simply refuse MALFORMED. A legitimate older skeleton, which is the form the pin
exists for, is itself MALFORMED under today's titles (`older` reads MALFORMED with 0 ruling lines).

Probe `p51-r5-pin.py`, in memory and restored. Each form sits at RECORD_COMMIT with the skeleton
elsewhere:

```
F1 every heading duplicated | state MALFORMED | selections 0 | selection-mark lines 25 | ruling lines 75
   unpinned [touched, ruled] [True, True] | pinned [False, False] | skeleton_pin_problems [] | committed (pinned, F unread) []
F2 every title older | state MALFORMED | selections 0 | selection-mark lines 25 | ruling lines 75
   unpinned [touched, ruled] [True, True] | pinned [False, False] | skeleton_pin_problems [] | committed (pinned, F unread) []
F3 item-1 only | state MALFORMED | selections 0 | selection-mark lines 1 | ruling lines 3
   unpinned [touched, ruled] [True, True] | pinned [False, False] | skeleton_pin_problems [] | committed (pinned, F unread) []
restored: pin ['78ce3f1d16fc702c13e7116d41394fac60c14123'] armed True touched False ruled False
```

The three forms are:
- **F1:** `_all_accept_at_today()` with every item heading line repeated.
- **F2:** the same ruled record with every item heading suffixed ` (older)`. This is a ruled record
  committed before a rename of `ITEM_TITLES`, which is the re-render scenario the pin was built
  for.
- **F3:** a partly ruled form: item 1 ruled, its heading duplicated, every other item the sentinel.

Each one, once pinned:
- passes `skeleton_pin_problems()` with `[]`;
- makes `record_touched_in_history()` and `record_ruled_in_history()` both False;
- makes `committed_ruling_problems()` over the 51-19 simulated chain `[]` with F unread.

Before the pin, the last of these was `[FREEZE_UNREAD_PROBLEM]`. So a ruling that was reverted to
the skeleton passes. That is exactly T-51-209's threat.

**Why Critical.** T-51-209 is a `mitigate` row. Its named enforcing check is
`test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record` (B1). The check does not
enforce the row's invariant for a whole class of ruled forms. The B1 plants (51-19's MALFORMED form
and the all-accept form) carry 24 and 25 parsed selections. They are fixtures shaped to fit, and
they cannot show the gap. Under CLAUDE.md § Threat models, a named check that does not enforce its
row is not a mitigation. The plan's done text and the SUMMARY both claim "it never unrules a ruled
form", and that claim is false.

The precondition is the threat's own action: a commit that adds a non-skeleton blob id to
`SKELETON_BLOB_IDS`. That constant is a 40-hex literal, so a reviewer of such a diff cannot see
what it admits. The pin's comment invites edits to it ("a re-render ... adds its blob id here").

It is not live at HEAD. The pin holds one id, `78ce3f1d16`, the real skeleton, with 0 ruling lines.
If the orchestrator grades a precondition of "a test-constant edit" as R4 graded WR-02, this is a
Warning. I grade it Critical because the row names this check as the thing that stops exactly that
edit.

**Fix (additive: a clause, a plant and a leg, under its own flag).** Judge "ruled" without relying
on headings. A pinned blob that holds any ruling line is refused, whatever its headings.

```python
PIN_RULING_LINE_ARMED: bool = True
...
        if blob in g.SKELETON_BLOB_IDS:
            text = data.decode("utf-8")
            selected = any(value is not None for value in g.ruled_selection(text).values())
            # CR51R5-C1: headings-blind, so a MALFORMED ruled form is still seen.
            lined = PIN_RULING_LINE_ARMED and any(
                g._is_ruling_line(line) for line in g._normalise(text).split("\n")
            )
            if g.checkpoint_state(text) == "PERFORMED" or selected or lined:
                problems.append(PINNED_RULED_PROBLEM.format(commit=commit[:10]))
```

I measured this in memory (`p51-r5-mut2.py`, `p51-r5-fixf.py`):
- The real tree still gives `[]`, and the whole B test still passes.
- The pinned `older`, `crlf` and `extra` forms each still give `[]` (0 ruling lines each).
- F1, F2 and F3 have 75, 75 and 3 ruling lines, so each is refused.

Plant F2 and F3 in B1, and add a leg in which `PIN_RULING_LINE_ARMED` False gives `[]` for them.
Also consider matching a raw `SELECTION_LINE_MARK` substring, in case `_RULING_LINE_PREFIXES`
narrows later.

## Warnings

### CR51R5-W1: A comma-list or `and` multi-id heading still opens as its first id's own block (Q3 rises to a defect)

**File:** `tests/test_v61_closing_packet.py:2157` (`opens_own_ruling_heading`: `,` or whitespace
after the id is enough); `:1929` (the clause)

**Issue.** The anchored form rejects `## R51-59..R51-60`, because `.` follows the id. It accepts
`## R48-11, R48-12, R48-13 (2026-11-04, one call), ...`, because `,` follows the id. It also
accepts `## R48-08, header "Guard" and R48-09, header "Pre-check" ...` and
`## R45-05 and R45-06 (one call, two questions) ...`.

Each of these headings names several rulings as its own, which is the shape R51-67's W2 bullet
targets ("not as one end of a range"). The first id's `##` block still runs over its siblings'
`### R48-12` and `### R48-13` sub-blocks. The heading survey (`p51-r5-headings.py`) finds 6 ids
with more than one armed block, among them R45-05, R45-07, R48-08 and R48-11.

Sibling-only ids bind through the first id (`p51-r5-pin.py` § W2):

```
R48-08 sibling-only R48-09 named_and_related via R48-08 -> True
R48-11 sibling-only D48-07 named_and_related via R48-11 -> True
R48-11 sibling-only IN48-01 named_and_related via R48-11 -> True
R48-11 sibling-only IN48-02 named_and_related via R48-11 -> True
```

A row claiming IN48-01 "carried open under R48-11" would therefore be bound `named`, while only
R48-12 or R48-13 carries IN48-01. This is the CR51R4-W2 failure in a different heading syntax. The
plan filed it as Q3, "where a block ends, not where it opens". But the cause is the opening: a
multi-id heading is read as the first id's own block. The new unit cases include no comma-list or
`and` form, so nothing pins this behaviour.

**Why not Critical.** It is not reachable at HEAD. No claim row cites an R45 or R48 ruling (the 8
`named` rows cite R50), and the split is 19/8/18. It fails open for a later row that does.

**Fix (additive, flag + plant + leg).** When a `###` heading opens with the id inside a `##` block,
use the `###` block and do not use the `##` block. Alternatively, refuse to open a `##` heading
that names another id of the same phase before its first `, header` or `(` token. Plant
`## R51-905, R51-906 (one call)` with `### R51-905` / `### R51-906` sub-blocks, and assert that an
id only R51-906 carries is `unbound` via R51-905.

## Info

### CR51R5-I1: `skeleton_pin_problems`' PERFORMED clause is not load-bearing

**File:** `tests/test_v61_closing_gate.py:1547`. With `g.checkpoint_state(text) == "PERFORMED" or`
removed in memory (and the flag honoured), the whole B test still passes (`p51-r5-mut2.txt`:
`MUTANT (PERFORMED clause removed): B test PASSED`). Both B1 plants are already refused through
`selected`. A pinned PERFORMED form stays ruled anyway through `record_ruled_in_history`'s P0 loop,
so this is defence in depth. Plant a PERFORMED form with no parsed selection, for example a
non-option ruling body, to make the clause load-bearing.

### CR51R5-I2: `record_touched_in_history`'s docstring is stale from 51-20

**File:** `tests/v61_closing_gate.py:2033-2034`. It still reads "present and is not the skeleton
byte for byte". The pin now excludes pinned blobs. This is the same class as CR51R4-I3, CR51R3-I5
and CR51R2-I4. The I3 comment at `:2010-2011` also leaves out the arming condition
(`TOUCHED_HISTORY_RULED_ARMED`).

### CR51R5-I3: Q1, problem texts still say "a ruled form"

**File:** `tests/v61_closing_gate.py:1998-2004`. These texts are unchanged, and the I3 comment
redefines the term. That is enough as a record, and the change needs a developer ruling (S11).
This finding only records it.

### CR51R5-I4: Q2, the older readers keep the coarse opening

**File:** `tests/test_v61_closing_packet.py:1467-1498`. `_ruling_block_has_selection` still opens
at any `## ` line holding the id, so `ruling_claim_problems` and `swept_ruling_claim_problems`
still accept range-endpoint bindings. Every row is also gated by `related_ruling_claim_problems`,
which applies the anchored opening, so this is not reachable while `RELATED_NAMED_ARMED` holds.

### CR51R5-I5: The W2 test pins armed real-tree openings by exact equality

**File:** `tests/test_v61_closing_packet.py:2181-2188`. The disarmed leg was relaxed to a prefix,
so that it survives growth (R51-69). The armed lists for R51-59, R51-60, R50-07 and R44-95 are
still compared with `==`. A later heading that opens with one of those ids would turn the test
red. The 51-11 ruling commit cannot do this (its ids are R51-72 and later, and the GROWN leg
covers mentions), so this is not red by construction.

## Answers to the dispatch's questions

- **Can a pin admit a ruled or partly ruled form?** Yes: CR51R5-C1 (F1, F2 and F3).
- **Does a heading form still open a wrong block, or fail to open the right one?** Comma-list and
  `and` forms open a wrong block (CR51R5-W1). No id loses all its blocks: 0 ids have a coarse block
  but no armed one. That includes the middle ids of the 19 `..` ranges, which already had their
  own `###` headings.
- **Is any leg not load-bearing?**
  - The A2/A3 `SKELETON_PIN_ARMED` legs, the B1 `SKELETON_PIN_CHECK_ARMED` leg and the
    `OWN_RULING_HEADING_ARMED` legs (plant and real tree) are each load-bearing: each removed
    clause turns its armed assertion red.
  - The PERFORMED clause in the check is not (IN-01).
  - The rehearsal's RULED leg runs the W2 test, which reads only rulings files and the packet, with
    the record served ruled. It shows non-interference, not a new property.
- **Would any test go red after the developer's 51-11 ruling commit?** I traced each new assertion
  over a history of (ruling commit X, RECORD_COMMIT), with a ruled record at HEAD:
  - A1 reads RECORD_COMMIT.
  - In A2 and B3, the reader serves `older` at X.
  - In A3, A4 and B1, X is served the skeleton, a pinned id.
  - B0 and B2 see X's PERFORMED blob, which is unpinned, so it raises no problem.
  - `HEAD_UNPINNED` needs HEAD to equal the skeleton.

  None goes red. The committed rehearsal's SIM and RULED legs agree.
- **Q1-Q3.** Q1 is Info (IN-03). Q2 is Info (IN-04). Q3 rises to a Warning (CR51R5-W1).

## Verification at HEAD

- `./.venv/Scripts/python.exe -B $PH/51-20-REHEARSAL.py.txt`: the eleven registered lines, ending
  `REHEARSAL OK`, exit 0. I read the exit code directly; the output was redirected to a file, not
  piped.
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -p no:cacheprovider
  tests/test_v61_closing_gate.py tests/test_v61_closing_packet.py` (background, no other venv interpreter running before launch): `76 passed in 291.85s (0:04:51)`, exit 0, read from the run's own output and not from a pipe.

## Probes (session scratchpad, not committed)

All are under
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\`.
Each has its output in the `.txt` file of the same name:

- `p51-r5-headings.py`: the heading survey over every `NN-RULINGS-*.md` at HEAD, ids with lost or
  multiple armed blocks
- `p51-r5-pin.py`: F1, F2 and F3 pinned, and the W2 sibling-only bindings
- `p51-r5-mut2.py`: the plant forms' states and ruling-line counts, the PERFORMED-clause mutant,
  and the candidate fix over the B test and the unruled pins
  - `p51-r5-mut.py` is its first version: its mutants ignored the flag, so its FAILED lines are
    invalid
- `p51-r5-fixf.py`: F1, F2 and F3 against the current check, with their ruling-line counts
- `p51-r5-rehearsal.txt`: the committed rehearsal
- `p51-r5-suite.txt`: the scoped run

Under R50-30, none of them counts for a `mitigate` row.

---

_Reviewed: 2026-11-09_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
