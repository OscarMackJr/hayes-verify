---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-09T23:30:00Z
round: 6
base: cfdf361dea
head: 1419eedb09
depth: deep
files_reviewed: 4
files_reviewed_list:
  - tests/test_v61_closing_packet.py (51-21 Task 1: clause 1931-1934, block 2287-2459)
  - tests/test_v61_closing_gate.py (51-21 Task 2: elif 1549-1552, block 1702-1781)
  - tests/v61_closing_gate.py (51-21 Task 2: I2 comment 2035-2036)
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-21-REHEARSAL.py.txt
findings:
  critical: 1
  warning: 1
  info: 4
  total: 6
status: issues_found
---

# Phase 51: Code Review Report (round 6)

**Reviewed:** 2026-11-09. Diff cfdf361dea..1419eedb09 (gap plan 51-21: b6ce2ca269, 1419eedb09),
on the four files named in the dispatch only. The commit-message fallback was not used. `git diff
--quiet 1419eedb09 HEAD` on the four paths exits 0, so HEAD (5cd95e3c9e) holds the same bytes.
**Depth:** deep
**Files Reviewed:** 4
**Status:** issues_found

Every probe ran through `./.venv/Scripts/python.exe` from a file in the session scratchpad. No plant
was executed. Plants were built as text and served through rebound readers (`g._committed_blob`).
Each rebinding was an in-memory `pytest.MonkeyPatch`, undone in `finally`, and each probe's last
line shows the real state restored. No tracked file was edited, and nothing in the repository was
written except this report. No permission, guard or classifier denial occurred.

## Summary

**One Critical remains (CR51R6-C1).** The 51-21 clause closes CR51R5-C1 only for ruled forms whose
ruling text uses the four exact bold labels that `_is_ruling_line` knows. The gate's own definition
of "ruled" is wider. `checkpoint_state` reads PERFORMED whenever any item's ruling body is not the
`NOT YET RULED` sentinel, whatever the body says. A ruled form that is MALFORMED (renamed or
duplicated item headings, which is T-51-224's own scenario) still passes the pin check once pinned,
in these cases:
- its ruling body is plain text, for example `Accept as recorded`;
- its labels are written in a near form: `**Option selected (verbatim)**:`, an unbolded label, a
  word before the label, or a zero-width character inside it.

With such a form pinned:
- `skeleton_pin_problems()` gives `[]`;
- `record_touched_in_history()` and `record_ruled_in_history()` both read False.

T-51-224 names `test_a_pinned_blob_holding_a_ruling_line_is_refused` as its mitigation, and that
test plants only forms that carry canonical label lines (F1/F2/F3: 75/75/3 lines). These fixtures
are shaped to fit the check.

**One Warning (CR51R6-W1).** CR51R5-W1 is closed for the two forms R51-72 named: comma-list and
`and`. The class stays open, because the rule is a separator denylist. Any multi-id heading joined
by `&`, `/`, `+`, `And`, `,` with no space, an en dash, `to` or `through` still opens as the first
id's own block. No real heading uses these forms today.

**Four Info items:**
- two parts of the W1 helper are not load-bearing;
- a single-id heading that cites another ruling after `,` or `and` loses its block, and fails
  closed;
- the I2 comment is ambiguous, and two texts are stale;
- the rehearsal's exact LOST and GROWN lines are fragile against future rulings.

The committed rehearsal prints its eleven registered lines and `REHEARSAL OK`, exit 0. No new
assertion was found that turns red after the developer's 51-11 ruling commit.

## Closure of round 5's findings

| R5 finding | Status | Evidence |
|---|---|---|
| CR51R5-C1 (pinned MALFORMED ruled form passes the pin check) | **Partly closed** | The F1, F2 and F3 forms (75, 75 and 3 label lines) are now refused, and the leg is load-bearing: the rehearsal's HEAD and SIM C1 lines pass. A pinned MALFORMED ruled form with 0 recognised label lines still passes, as `p51-r6-pin.txt` shows. See CR51R6-C1. |
| CR51R5-W1 (comma-list / `and` multi-id heading opens as the first id's block) | **Closed for the named forms; the class remains** | Armed, R45-05, R45-07, R48-08 and R48-11 open only at their own `###` lines. The sibling bindings (R48-09; D48-07, IN48-01, IN48-02) are `unbound`. The split is 19/8/18 with problems `[]`. LOST is `changed ['R45-05','R45-07','R48-08','R48-11'] lost []`. Other separators still open a wrong block (CR51R6-W1). |
| CR51R5-I2 (stale `record_touched_in_history` docstring) | **Closed, with a wording residual** | The comment is at `tests/v61_closing_gate.py:2035-2036`, and the hunk removes 0 lines. Its last clause is ambiguous (CR51R6-I3). |

## Critical Issues

### CR51R6-C1: A pinned MALFORMED ruled form whose ruling text is not an exact label line still passes the pin check and is unruled

**File:** `tests/test_v61_closing_gate.py:1551` (the ruling-line clause); `:1713-1716`
(`ruling_line_count`, which uses `g._is_ruling_line`); `tests/v61_closing_gate.py:641-646, 876-884`
(`_RULING_LINE_PREFIXES`, `_is_ruling_line`); `tests/test_v61_closing_gate.py:1719-1744` (plants F1,
F2 and F3 all carry canonical label lines)

**Issue.** The pin check now refuses a blob for any of three reasons:
- it is PERFORMED;
- it has a parsed selection;
- it holds a line that `_is_ruling_line` accepts.

The third test is a label denylist: the four exact strings `**Option selected (verbatim):**` and so
on, with no letter before them. But the gate decides "ruled" at `checkpoint_state`
(`v61_closing_gate.py:1005-1018`) by a different rule: any item whose ruling body is not exactly
`NOT YET RULED` is PERFORMED. A record committed under older item titles, whose ruling body is not
in the canonical three-line grammar, is therefore:
- PERFORMED under its own titles;
- MALFORMED under today's titles;
- invisible to all three clauses.

Probe `p51-r6-pin.py`, in memory and restored. Each form sits at RECORD_COMMIT with the skeleton
elsewhere. "renamed" means every item heading is suffixed ` (older)`, which is the F2 transformation.

```
colon_outside/renamed    state MALFORMED  sel  0 rlines   0 unpinned [True, True] pinned [False, False] pin_problems []
unbold/renamed           state MALFORMED  sel  0 rlines   0 unpinned [True, True] pinned [False, False] pin_problems []
letter_prefix/renamed    state MALFORMED  sel  0 rlines   0 unpinned [True, True] pinned [False, False] pin_problems []
zwsp/renamed             state MALFORMED  sel  0 rlines   0 unpinned [True, True] pinned [False, False] pin_problems []
sentinel_plain/renamed   state MALFORMED  sel  0 rlines   0 unpinned [True, True] pinned [False, False] pin_problems []
colon_outside/today      state PERFORMED  ...                                pinned [False, True] pin_problems ['4863889d0d: ...']
nbsp/renamed             state MALFORMED  sel  0 rlines  25 ...              pin_problems ['4863889d0d: ...']
restored: ['78ce3f1d16fc702c13e7116d41394fac60c14123'] True False []
```

The forms are:
- **colon_outside:** `**Option selected (verbatim)**:` (and likewise for the notes and provenance
  labels).
- **unbold:** `Option selected (verbatim):`.
- **letter_prefix:** `Ruled **Option selected (verbatim):** ...`.
- **zwsp:** a U+200B inside each label.
- **sentinel_plain:** every `NOT YET RULED` replaced by `Accept as recorded (developer,
  2026-11-09)`, with no label line at all.

Every `/renamed` form above reads `[False, False]` once pinned, and passes the check with `[]`. The
same forms under today's titles are still caught, because they read PERFORMED. So the hole is
exactly T-51-224's MALFORMED class.

**Why Critical.** T-51-224 is a `mitigate` row: "a ruled form with renamed or duplicated item
headings (MALFORMED, no parsed selection) pinned in SKELETON_BLOB_IDS passes T-51-209's check and is
unruled". The row names `test_a_pinned_blob_holding_a_ruling_line_is_refused` as its enforcing
check. That check does not enforce the row for ruled forms that the gate itself would call
PERFORMED. Under CLAUDE.md § Threat models, it is not a mitigation for those forms.

The precondition is the same as round 5's: a commit adding a non-skeleton blob id to
`SKELETON_BLOB_IDS`. It is not live at HEAD, because the pin holds only the real skeleton. I keep
round 5's grading. If the orchestrator grades "a test-constant edit" as a precondition that makes
this a Warning, the same argument applies as in R5.

This is the denylist pattern that memory records for rule (c). Each round that adds a label or
heading form leaves the next spelling open.

**Fix (additive: a clause, plants and a leg, under its own flag).** Mirror `checkpoint_state`'s
own definition without reading item headings. A pinned blob is unruled only when all of these hold:
- it has exactly `len(ITEM_IDS)` `RULING_HEADING_RE` lines;
- the body after each one, up to the next `## ` line or the next ruling heading, strips to
  `NOT_YET_RULED`;
- it holds no ruling line.

```python
PIN_SENTINEL_BODY_ARMED: bool = True


def heading_blind_ruled(text: str) -> bool:
    lines = g._normalise(text).split("\n")
    heads = [i for i, line in enumerate(lines) if g.RULING_HEADING_RE.match(line)]
    if len(heads) != len(g.ITEM_IDS):
        return True
    for h in heads:
        end = next((i for i in range(h + 1, len(lines))
                    if lines[i].startswith("## ") or g.RULING_HEADING_RE.match(lines[i])),
                   len(lines))
        if "\n".join(lines[h + 1:end]).strip() != g.NOT_YET_RULED:
            return True
    return ruling_line_count(text) > 0
...
            elif PIN_SENTINEL_BODY_ARMED and heading_blind_ruled(text):
                problems.extend([PINNED_RULED_PROBLEM.format(commit=commit[:10])])
```

I measured the fix in memory (`p51-r6-fix.py`, `p51-r6-fix2.py`); it was not applied:
- skeleton, older, crlf, older_crlf and extra give False;
- accepted, malformed, F1, F2, F3, the four label variants and a one-item `sentinel_plain` (item 1's
  body only) each give True.

Plant at least `sentinel_plain/renamed` and one label variant, with a leg where the flag is False.

## Warnings

### CR51R6-W1: Multi-id headings joined by any separator other than `, ` or ` and ` still open as the first id's own block

**File:** `tests/test_v61_closing_packet.py:2295-2297` (`LISTED_RULING_ID_RE`), `:2300-2307`
(`names_second_ruling_id`), `:2158-2161` (`opens_own_ruling_heading` accepts any whitespace after
the id)

**Issue.** Probe `p51-r6-w1.py` gives `opens_own True, names_second False` for each of these forms,
so each opens as R51-75's block and runs over its siblings' `###` sub-blocks:
- `## R51-75 & R51-76 (one call)`
- `## R51-75 / R51-76`
- `## R51-75 + R51-76`
- `## R51-75 And R51-76`, because `\band` is case-sensitive
- `## R51-75,R51-76`, because `\s+` needs a space
- `## R51-75 – R51-77`, with an en dash
- `## R51-75 to R51-77` and `## R51-75 through R51-77`
- `## R51-75 & R51-76, header "a"`

A sibling-only id in any of these would bind `named` through R51-75. That is CR51R5-W1's failure in
another spelling. The armed and disarmed survey of all 36 `NN-RULINGS-*.md` files at HEAD finds no
real heading in these forms. The only other-id headings the LIST rule leaves are R43-21, R43-27 and
R51-05, which are genuine references. So the defect is not reachable now.

**Fix.** Use an allowlist, not more separators. When a `##` block contains a `### <rid>` heading,
use only the `###` block; this is R5's first alternative, which was not built. Otherwise, refuse a
`##` heading when, after quoted spans are removed, any other ruling id appears between `rid` and
the first `(`, ` -- ` or `, header` token. Plant `&`, `And` and `,R` forms with a leg.

## Info

### CR51R6-I1: The quote exclusion and the `other != rid` guard are not load-bearing

**File:** `tests/test_v61_closing_packet.py:2306-2307`. In memory (`p51-r6-mut.txt`), each mutant
was run against the W1 test:
- `names_second_ruling_id` without `re.sub(r'"[^"]*"', ...)`: the test PASSED;
- with the `other != rid` filter dropped: the test PASSED;
- comma-only and `and`-only regexes: each FAILED, at 2328.

No case quotes an id after `,` or `and`. The R50-12, R51-903 and R51-915 controls each have `header`
between the comma and the quoted id, so they never reach the regex. The planner's note that the
quote exclusion protects an R51-903 assertion does not hold for the LIST regex.

To make the exclusion load-bearing, add `'## R51-917, header "R51-918 and R51-919"'` (expected
False), and a self-repeat case `## R51-75, R51-75`.

### CR51R6-I2: A single-id heading that cites another ruling after `,` or `and` loses its block (fails closed)

**File:** `tests/test_v61_closing_packet.py:2295-2307`. Each of the following reads
`names_second True`:
- `## R51-75, code review round 6 dispositions, follows R51-72, R51-74`
- `## R51-75, round 6 (after R51-72 and R51-74)`
- `## R51-75, header "Pin" (extends R51-72 and R51-74)`
- `## R51-75, revises R51-72's and R51-73's picks`

If such a heading has no `### R51-75` sub-block, R51-75 loses every block. A claim row citing it
becomes `unbound` and not pinned, so `related_ruling_claim_problems` goes red, and the rehearsal's
LOST line changes. This is fail-closed, an authoring trap and not a hole. The ledger's usual form
(`## R51-72, code review round 5 dispositions (agent pick ...)`) is unaffected.

### CR51R6-I3: The I2 comment is ambiguous, and two texts are now stale

**File:** `tests/v61_closing_gate.py:2035-2036`. The comment reads "record_ruled_in_history counts it
if TOUCHED_HISTORY_RULED_ARMED". The nearest "it" is the pinned blob. A pinned blob is never counted
through the touched path, only through the P0 PERFORMED loop, and that loop is unconditional.

Two further texts are stale, both at `tests/test_v61_closing_gate.py`:
- `skeleton_pin_problems`' docstring (`:1529-1530`) still says "neither PERFORMED nor holds a ruled
  selection".
- `PINNED_RULED_PROBLEM` (`:1521`) says "holds a ruled selection", and it is now also raised for
  blobs with no selection.

This is the same class as CR51R5-I2 and CR51R4-I3.

### CR51R6-I4: The rehearsal's exact LOST and GROWN lines turn FAIL under ordinary future rulings

**File:** `51-21-REHEARSAL.py.txt:53, 56-59, 92-110`.

Ordinary future headings do not disturb the LOST leg:
- `## R51-NN, header "..."` is unchanged armed and disarmed;
- `## R51-NN..R51-MM, text` is refused by `opens_own_ruling_heading` in both modes.

These do disturb it:
- any future comma-list or `and` heading, such as `## R51-80, header "A" and R51-81, header "B"`,
  joins `changed`;
- a CR51R6-I2-form heading joins `changed`, and possibly `lost`.

The GROWN leg hard-codes ids R51-97 and R51-98. Its line compares `own` exactly, so a real future
R51-97 heading changes it. It also compares the 19/8/18 split exactly. Either change gives `REHEARSAL
FAIL`, which fails closed. The rehearsal is a record, not a collected test. If it is re-run as
evidence after the ruling, use ids outside the reachable range, for example `R51-997`, or compare
the LOST line on the R45 and R48 subset only.

## Answers to the dispatch's questions

- **Can a pinned ruled or partly ruled form still pass?** Yes: CR51R6-C1. A one-item partly ruled
  `sentinel_plain` form is also blind to `ruling_line_count`, with 0 lines. The un-pinned path still
  holds: every form above reads `[True, True]` unpinned, because `record_touched_in_history` counts
  any non-skeleton, non-pinned blob. So only the pin path matters.
- **Does a multi-id heading still open a wrong block, or does a single-id heading lose its block?**
  - Wrong block: yes, for non-`,`/`and` separators (CR51R6-W1).
  - Lost block: yes, for a single-id heading that cites another id after `,` or `and` (CR51R6-I2,
    fails closed).
  - None of either at HEAD. LOST is `lost []`.
- **Is any leg not load-bearing?**
  - The `PIN_RULING_LINE_ARMED` and `SOLE_RULING_HEADING_ARMED` legs are load-bearing. The C1 test
    pins counts 75/75/3, so a label-narrowing mutant is caught too. The comma-only and and-only
    mutants fail.
  - The quote exclusion and the `other != rid` guard are not load-bearing (CR51R6-I1).
- **Would any test go red after the developer's 51-11 ruling commit?** No, by trace:
  - In the C1 test, C0 sees the ruled blob at commit X unpinned, so it raises no problem. HEAD is
    ruled, so `HEAD_UNPINNED` does not fire. Each C1/C2 pin uses `_record_reader`, which serves the
    skeleton at X and at HEAD.
  - The W1 test reads only R45, R48, R50-12 and R51-05 headings, prefix-compares R51-05, and checks
    the claim split. The ruling commit is the record alone, so it touches neither.
  - The rehearsal's RULED leg (record read as all-accept at every commit) passes the W1 test.
  - The exact 19/8/18 split is pinned already by 51-20's tests, so it is not new exposure.

## Verification at HEAD

- `./.venv/Scripts/python.exe -B $PH/51-21-REHEARSAL.py.txt` (background): its eleven registered
  lines, then `REHEARSAL OK`, `EXIT=0`. The exit code was read directly, with output redirected to a
  file and no pipe.
- The scoped test files were not re-run this round. The orchestrator's R51-74 runs at 1419eedb09
  stand: 41 passed in the gate file, and 37 passed in 582.64s in the packet file. The W1 test passed
  as the CONTROL of `p51-r6-mut.py`, and both new tests passed inside the rehearsal.

## Probes (session scratchpad, not committed)

All are under
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\`,
each with its output in the `.txt` file of the same name:
- `p51-r6-pin.py`: the C1 residual forms, pinned and unpinned.
- `p51-r6-fix.py` and `p51-r6-fix2.py`: the candidate heading-blind check, evaluated and not
  applied.
  - The first version's `sentinel_plain1` line is invalid: it replaced the header's prose mention
    and not a body.
  - `fix2` corrects this.
- `p51-r6-w1.py`: the separator unit forms, and the survey of real ruling headings at HEAD.
- `p51-r6-mut.py`: the W1 helper mutants against the W1 test.
- `p51-r6-rehearsal.txt`: the committed rehearsal.

Under R50-30, none of them counts for a `mitigate` row.

---

_Reviewed: 2026-11-09_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
