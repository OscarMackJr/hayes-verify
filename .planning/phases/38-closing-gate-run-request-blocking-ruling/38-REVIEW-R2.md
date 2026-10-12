---
phase: 38-closing-gate-run-request-blocking-ruling
reviewed: 2026-10-12T00:00:00Z
depth: deep
scope: git diff f8e92e9df8 HEAD over the four gate/builder files (commits 9ee05509f7, c3888d57dd, f41c4a88fb, 10db59d609, dfc2dd89b8)
findings:
  critical: 1
  warning: 2
  info: 5
  total: 8
status: issues_found
---

# Phase 38: Code Review Report, round 2 (CR38R2)

**Method.** In-memory probes only, from scratch scripts kept outside the repository, run with
`./.venv/Scripts/python.exe`. No repository path was written, no pytest was run, no git write verb.
Old-code behaviour was measured by exec-ing the `f8e92e9df8` (and `10db59d609`) blobs of the same
files under their real `__file__`. All ruled forms are synthetic (`TEST INPUT ...`). No answer to any
GATE-02 item is authored or suggested.

**Invariants confirmed (Q5).** `render_checkpoint_skeleton()` equals the committed
`38-CHECKPOINT-RUN-REQUEST-GATE.md` byte for byte, sha256 `108b06ee0ba55eeb6e45...`;
`checkpoint_state` is `NOT_PERFORMED`, `record_problems` is `[]`. The diff touches no question, label,
description, header, item id or ask-call grouping (`git diff --numstat`: gate 19/7, builder 19/3,
tests add-only 52/0 and 121/0). No existing check was weakened: `_check_date` is stricter, `_bind_one`
only adds refusals, `build_ruling_record` only adds `record_problems` and a MALFORMED refusal.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR38R2-C1: Non-ASCII edge whitespace in typed text passes every pre-commit gate, then the record cannot be validated or written after R

**Function:** `encode_notes` (gate, 380-398) feeding `build_ruling_record` / `write_outputs`
(builder 193-243, 662-680) and the pinned `free_text_notes_verbatim` pattern
(`STRUCTURAL_PATTERN = ^\S(?:[^\r\n\t]*\S)?$`).
**Trigger:** typed text under Other whose first or last character is `str.isspace()` but is not an
ASCII space, tab, LF or CR: U+00A0, U+1680, U+2000-U+200A (confirmed U+2003, U+2007, U+2009,
U+200A), U+202F, U+205F, U+3000. Any item, including REQUEST and the carried items.
**Observed (confirmed by probe, all 11 items):** `apply_answers` returns text;
`record_problems(text) == []`; `checkpoint_state == PERFORMED`; `build_ruling_record` builds; the
built record FAILS `Draft202012Validator(build_ruling_schema())` at
`items[n].free_text_notes_verbatim` ("... does not match '^\S(...)$'"). `encode_notes` escapes only an
ASCII edge space (as `\s`), so these characters are stored raw. `write_outputs` raises ValueError at
its schema step. The slot side is handled (state `UNBOUND_VALUE_REFUSED`, record builds); the stored
field is not.
**Why Critical:** the plan's pre-commit gate (38-10 step 6, `record_problems == []`) cannot see it.
The record is committed alone as R and may never be edited, so after R the ruling record can no
longer be produced from that ruling. The fixer disclosed this (REVIEW-FIX "Finding, not changed");
the disclosure does not remove the hazard, and the new edge test deliberately skips the schema
assertion for these forms.
**Fix:** refuse before R. Either make `encode_notes` raise `NotesNotRepresentableError` for a
non-ASCII edge whitespace character (the answer then takes the existing `not_representable` path,
stays unedited, and the item stays not ruled), or give it a reversible escape. This changes the
pinned encoding, so it is a developer-stop decision (D38-17). Until then the orchestrator must
build the record and validate it against `build_ruling_schema()` in memory for every real answer set
before `write_lf`, and treat any error as a stop. `record_problems == []` alone is not a sufficient
screen.

## Warnings

### CR38R2-W1: `build_ruling_record` now depends on working-tree files, so a rebuild from the two commits can fail after an unrelated later edit

**File:** `tests/demo3_run_request_ruling_builder.py:212` (via `record_problems`, gate 1066-1084, and
`_skeleton_header` 974-977).
**Issue:** `record_problems` compares the header with `render_checkpoint_skeleton()`, which embeds the
sha256 of `REQUEST_PATH` and `draft.DRAFT_PATH` as they are on disk now. `build_from_commits`
documents "nothing from the working tree" and reads those two files at the packet commit, but the new
`record_problems` call reads the working tree. Probe (confirmed): appending one byte to a copy of the
request record, or of the draft, and pointing `g.REQUEST_PATH` / `draft.DRAFT_PATH` at it makes a
sound ruled record fail with `CheckpointMalformedError: record: header differs from the skeleton's
header`. Effects: `binding_problems` (which rebuilds) reports a failure, and 38-11's committed-record
binding test goes red, after any later legitimate change to those two files, or in a checkout whose
line endings change their bytes. Not triggered today: the files are unmodified and the header matches.
**Fix:** in the build path compare the header (and unruled blocks) against a skeleton rendered from
the shas of the blobs just read at `packet_commit`, or drop the header comparison from the build path
and keep only the line-ending and per-item checks. At minimum correct the "nothing from the working
tree" docstring and add a test that edits `REQUEST_PATH` and expects the intended behaviour.

### CR38R2-W2: the W1 follow-up test is named for a property it does not assert for half its cases and records the C1 defect as expected

**File:** `tests/test_demo3_run_request_ruling_builder.py:676-694`
(`test_an_edge_whitespace_slot_value_is_refused_and_the_record_validates`).
**Issue:** the name says the record validates; for the NBSP and U+3000 forms `_errors(record)` is
asserted only for the two ASCII-space labels. The comment documents that the others fail the schema.
A green run therefore reads as "edge whitespace is handled" while C1 stands. No test fails if the
stored-field defect is left in place.
**Fix:** when C1 is fixed, assert `_errors(record) == []` for all four labels; until then rename the
test so it does not claim validity, and add an explicit expected-failure test for the non-ASCII edge
so the gap is visible in the suite.

## Info

### CR38R2-I1: some new tests do not discriminate (answers to Q6)

Measured by running each new test body against the pre-fix code.
- Fail on pre-fix code (load-bearing): `test_a_damaged_record_reads_malformed_never_performed`
  (empty text read PERFORMED), `..._refuses_a_malformed_or_impossible_date_...` (DID NOT RAISE),
  `..._bound_draft_carries_each_typed_slot_text_as_typed`, `..._off_one_line_is_refused_not_bound`,
  `..._builder_refuses_a_malformed_record_state`, `..._runs_record_problems_before_building`,
  `..._edge_whitespace_slot_value_...` (fails at "leading space" on `10db59d609`).
- Pass on pre-fix code: `test_other_plausible_typed_values_bind_and_validate_against_the_slot_schema`
  (characterization only, as the fixer stated).
- Inside load-bearing tests, some cases are not discriminating: the "altered question" form (the old
  `asked_item_problems` already refused it); the dates `" 2026-10-12"`, `"\n2026-10-12"`,
  `"2026-02-31"`... are mixed (old code already refused the first three, accepted `2026-10-12\n`,
  `2026-04-31`, `2025-02-29`). The `[0-9]` versus `\d` choice has no test (and no observable effect,
  since `fromisoformat` refuses non-ASCII digits anyway).
- In `test_the_ruling_builder_refuses_a_malformed_record_state` the refusal class alone would also
  pass on old code (old `asked_item_problems` already reported missing headings); only the
  `checkpoint_state == "MALFORMED"` assertion is new.

### CR38R2-I2: `_check_date` accepts any real calendar date, including far-future and year 0001

Confirmed accept: `9999-12-31`, `0001-01-01`. All malformed forms probed refuse: trailing or leading
LF, leading and trailing space, `2026-02-31`, `2026-04-31`, `2025-02-29`, `2026-13-01`, `2026-10-00`,
`0000-01-01`, Arabic-Indic digits, `2026-1-12`, `20261012`, `2026/10/12`, `...T00:00`. `2026-10-12`
and `2024-02-29` accept, so the plan's `YYYY-MM-DD` has no regression. A provenance date that is
valid but wrong is immutable after R; the orchestrator should pass today's date from the clock, not a
typed one. No code change required.

### CR38R2-I3: `record_problems` pins only unruled blocks, so the W7 comment overclaims for ruled items

Pre-existing, not a regression. With one item ruled, an injected sentence placed between its options
line and its ruling heading gives `record_problems == []`, state PERFORMED, and the builder builds a
schema-valid record; an edited `Presented in` line on a ruled item is likewise not reported.
The agent-authored parts of a ruled item are unpinned. Consider also comparing, for ruled items, every
line outside the ruling body with the skeleton block.

### CR38R2-I4: a lone surrogate in typed text passes apply, problems, builder and schema, then fails at `write_lf`

`TEST INPUT \ud800` reads PERFORMED, `record_problems == []`, builds, validates. `write_lf` encodes
before it writes (by inspection, not run, as `write_lf` must not be called), so it raises
`UnicodeEncodeError` and nothing is written. No data loss; `NotesNotRepresentableError` could cover
surrogates (0xD800-0xDFFF) so the item takes the existing not-representable path.

### CR38R2-I5: MALFORMED is a stop only through the "anything else" clause, and truncation after the last heading still reads PERFORMED

No caller mis-handles MALFORMED (Q1): the only in-tree consumers are `write_skeleton` (refuses with
`RulingPresentError` on empty, truncated, duplicated and ruled files, overwrites only the exact
skeleton; confirmed on temp paths), `build_ruling_record` (raises `CheckpointMalformedError`), and the
38-11 verify commands (`s == 'NOT_PERFORMED' else` expects record files present and bound; a MALFORMED
record fails closed). 38-11 "Which branch" names only P and N; MALFORMED lands in "Anything else is a
stop", which is correct but unlisted. Of 170 truncation points of a fully ruled record, 157 read
MALFORMED and 13 (all headings present, last item's body cut) read PERFORMED; those are caught by
`record_problems` and refused by the builder, so nothing proceeds silently.

## Answers to the review questions, with the screening table

**Q1 (MALFORMED).** Skeleton reads NOT_PERFORMED with `record_problems == []`. Records with 1, 4, 8
and 11 items answered (first offered label, and `Not ruling now`; in one `apply_answers` call and in
the three ASK_CALLS sequentially) read PERFORMED with `record_problems == []`, build, and validate. No
well-formed ruled record read MALFORMED in any probe (300 randomised sequential answer sets, all
label and typed combinations below, truncation sweep). A heading altered by one trailing space reads
MALFORMED (correct refusal). No false refusal after a real ruling found on this axis.

**Q2/Q3 table.** "ALL 11" = REQUEST, TARGET, SHA, OWNER, SCOPE, W1, CARRIED_RESHARD, CARRIED_CODE,
CARRIED_CRLF, CARRIED_WARNINGS, CARRIED_REPAIR, each run singly; every row was run. "Slot" is the
draft slot state for TARGET, SHA, OWNER (REQUEST and the carried items have none).
Prefix `T` = `TEST INPUT -- not a developer statement`. All applied with `asked_on=2026-10-12`.

| Input class (Other, typed) | apply_answers | record_problems | builder | schema | Slot (T/S/O) |
|---|---|---|---|---|---|
| Each offered label, each of 11 items | ok | [] | built | VALID | n/a |
| `Not ruling now`, each item; progressive 1/4/8/11 items; calls 1, 1-2, 1-3 | ok | [] | built | VALID | n/a |
| plain T | ok | [] | built | VALID | BOUND_FROM_TYPED_TEXT |
| T with `"q"`, with `a\b`, with literal `\s \n \t \\ \"`, ending `\` | ok | [] | built | VALID | BOUND_FROM_TYPED_TEXT |
| accented, CJK, emoji, BOM, zero-width space edge, U+180E edge | ok | [] | built | VALID | BOUND_FROM_TYPED_TEXT |
| interior NBSP | ok | [] | built | VALID | BOUND_FROM_TYPED_TEXT |
| ~5,000 chars, no spaces / with spaces | ok | [] | built | VALID | BOUND_FROM_TYPED_TEXT |
| `"`, `\`, `\\`, `\s`, `\"`, `""`, `a"`, `"a`, `\x`, `\n` (literal) | ok | [] | built | VALID | BOUND_FROM_TYPED_TEXT |
| `## OWNER`, `### Developer Ruling`, `NOT YET RULED`, a fake option line, a fake provenance fragment | ok | [] | built | VALID | BOUND_FROM_TYPED_TEXT |
| text equal to an offered label, to `Not ruling now`, to `Other` | ok | [] | built | VALID | BOUND_FROM_TYPED_TEXT |
| leading / trailing / both ASCII spaces | ok | [] | built | VALID | UNBOUND_VALUE_REFUSED |
| leading tab, trailing LF, interior tab / LF / CR / CRLF | ok | [] | built | VALID | UNBOUND_VALUE_REFUSED |
| slot literal inside the text (`<TARGET as ruled>`, `<OWNER as ruled>`) | ok | [] | built | VALID | UNBOUND_VALUE_REFUSED |
| `  x`, `x  ` (ASCII space outside a NBSP) | ok | [] | built | VALID | UNBOUND_VALUE_REFUSED |
| leading or trailing U+00A0, U+1680, U+2003, U+2007, U+2009, U+200A, U+202F, U+205F, U+3000 | ok | [] | built | **INVALID** (stored notes field) | UNBOUND_VALUE_REFUSED |
| text `none` or `NOT REPRESENTABLE` (CR38-W8, open) | ok | [] | **REFUSED** CheckpointMalformedError | n/a | n/a |
| lone surrogate U+D800 | ok | [] | built | VALID | BOUND_FROM_TYPED_TEXT (write_lf would raise, I4) |
| empty, only spaces, only NBSP | AnswerRefusedError "Other without text" | n/a | n/a | n/a | n/a |
| U+0001, U+007F, U+0085, U+2028 anywhere | AnswerRefusedError "not representable" | n/a | n/a | n/a | n/a |
| same four classes with `not_representable={item}` (typed given or None), each item | ok (NOT REPRESENTABLE) | [] | built | VALID | UNBOUND |

Rows that are screen failures to catch BEFORE the ruling commit: the INVALID row (C1) and the
REFUSED row (W8). For both, `apply_answers` and `record_problems == []` both pass, so the plan's step 6
gate does not catch them; only an in-memory build plus schema validation does. 300 randomised
sequential mixed answer sets (labels, `Not ruling now`, typed text from the classes above, items left
unasked) produced no builder refusal and no schema error other than those two rows.

**Q3 slot exactness.** For every bindable case the bound slot value equals the typed text exactly
(quotes, backslashes, interior double spaces, unicode, 5,000 characters); edge whitespace (any
`str.isspace()` character, matching the regex `\S`), LF, CR, tab give `UNBOUND_VALUE_REFUSED` with
nothing trimmed. The stored field keeps the escaped form.

**Q4.** Confirmed in the I2 entry; no regression for `YYYY-MM-DD`.

**Q2 false refusal by W7.** None found after a real ruling in the probed space, except W1 (working
tree dependence) and the carried W8 and C1 classes above.

---

_Reviewed: 2026-10-12_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
