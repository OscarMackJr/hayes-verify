---
phase: 84-records-recurrence-check-disposition-sitting
reviewed: 2026-12-12T22:28:57Z
depth: standard
scope: "git diff 5295e59566 095efab577 -- tests/test_planning_record_frontmatter.py (fa70ee54e4, 5024138c03; gap plan 84-06)"
files_reviewed: 1
files_reviewed_list:
  - tests/test_planning_record_frontmatter.py
findings:
  critical: 0
  warning: 3
  info: 2
  total: 5
status: issues_found
---

# Phase 84: Code Review Report, gap plan 84-06

**Reviewed:** 2026-12-12T22:28:57Z
**Depth:** standard
**Files Reviewed:** 1
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

The scope is the 84-06 diff to `tests/test_planning_record_frontmatter.py`: the UTC leg of `is_midnight`
(CR84G-CR-01), the floor test's `coarse_passed` taken from `coarse_verification` (CR84G-WR-01), the new plant, and
the docstring edits. I read the whole file. CR84G-IN-01 (`PLACEHOLDER_SUFFIXES`) is carried to Phase 85 by R84-E2
and is not raised again here.

At HEAD 095efab577 the recurrence file passes: `10 passed in 13.63s`, exit 0. It was run once, in the background, and
the output is in `C:/temp/v72-p84/g2-recur.txt`. The probes are in-memory and live in `C:/temp/v72-p84/g2-probe.py`.
Nothing in the tree was written.

**Q1: does `is_midnight` refuse every UTC-midnight spelling that clause (a) covers? Yes, for every value whose
conversion stays inside the datetime range.** The probe returned True for each of these:

- `…T00:00:00Z`, `+00:00` and `-00:00`
- `.000000Z`
- `.0000001Z` (fromisoformat cuts this to microseconds, giving 00:00:00.000000)
- `2026-12-09T19:00:00-05:00`
- `2026-12-10T05:30:00+05:30`

**Can `astimezone` ever read local time? No.** `INSTANT` requires `Z` or `±HH:MM`, so `datetime.fromisoformat`
always returns an aware value for any string it accepts. The probe printed `aware=True` for every value that parses.
The call is `astimezone(UTC)` with an explicit zone, never the bare `astimezone()`.

The one gap is a new exception path, covered in WR-01. A `local_astimezone` mutant is killed by the new plant on this
machine. That kill depends on the machine's offset being -05:00, but the code under review is not affected by that.

**Q2: is the floor test's `judged["val"] == coarse_passed` circular? No.** `coarse_verification` parses on its own
terms: its own regex for the frontmatter, inline normalisation, and its own phase-number parse. It never calls
`split_record`, `key_values`, `normalised_status` or `passed_phases`. A disarmed `passed_phases` still turns the
assertion red, as the plan's rehearsal recorded.

The assertion has two other weaknesses:

- It is now the same predicate as the 84-05 guard at :650 (IN-01).
- At HEAD it compares 0 with 0, because no VERIFICATION record exists yet for phase 84 or later. No test in the tree
  fixes the WR-01 change in place (WR-03).

## Warnings

### CR84G2-WR-01: `is_midnight` now raises OverflowError on instants that `parse_instant` accepts, aborting `judge` instead of reporting (a)

**File:** `tests/test_planning_record_frontmatter.py:213-217` (called from `rule_inst_a` :427-430)
**Issue:** `moment.astimezone(UTC)` is new in 84-06. When the UTC reading falls outside years 1-9999, it raises
`OverflowError: date value out of range`. `parse_instant`, which runs first in `rule_inst_a`, accepts these values
because `.timestamp()` does not overflow. The probe output:

| value | parse_instant | is_midnight |
|---|---|---|
| `0001-01-01T00:00:00+05:00` | `-62135614800.0` | **raises OverflowError** |
| `0001-01-01T03:00:00+05:00` | `-62135604000.0` | **raises OverflowError** |
| `9999-12-31T23:00:00-05:00` | `253402315200.0` | **raises OverflowError** |

Before 84-06, `is_midnight` could not raise on a value that `parse_instant` accepted. Now one malformed `reviewed:` or
`verified:` line makes `judge()` throw. The three HEAD tests and `_head_judgement` then error out: the whole rule set
reports nothing, where it should report one `(a)` problem on one file. This fails closed and needs an absurd year, so
it is a WARNING and not a BLOCKER. It is still a crash path that the change created.
**Fix:** judge the UTC instant without building a UTC datetime, using arithmetic on aware values, which cannot overflow:

```python
_EPOCH: Final = datetime(1970, 1, 1, tzinfo=UTC)

def is_midnight(value: str) -> bool:
    if not INSTANT.match(value):
        return False
    moment = datetime.fromisoformat(value)
    own = (moment.hour, moment.minute, moment.second, moment.microsecond) == (0, 0, 0, 0)
    return own or (moment - _EPOCH) % timedelta(days=1) == timedelta(0)
```

Alternatively, catch `OverflowError` and return True, so the value is reported as not an instant.

### CR84G2-WR-02: The own-offset leg of `is_midnight` is not load-bearing; a UTC-only mutant passes every test

**File:** `tests/test_planning_record_frontmatter.py:214-217`, plants :774-784
**Issue:** The probe replaced `is_midnight` in memory with a version that judges only `astimezone(UTC)`, then ran
`test_r_inst_is_load_bearing("a")`. The test **passes**, so the mutant survives. Every midnight plant (`.000Z`,
`-00:00`, `.0Z` and the new `-05:00`) is also UTC midnight, so the `moment` element of
`(moment, moment.astimezone(UTC))` is never what fires.

The behaviour only that leg produces has no plant and no control. It refuses `2026-12-10T00:00:00+05:00`, a real
instant at 19:00Z that D84-04 clause (a), "UTC instant", does not name. Nothing pins that behaviour. Someone could
drop the leg as dead code, or keep it as an unruled false-positive rule, and in either case no test would notice. The
84-06 plan's truth line 16 states the own-offset OR UTC rule as intended, so the gap is that the rule is not tested.
**Fix:** decide the leg and pin the decision.

- To keep it: add the plant `("inst-midnight-own-offset", review, review_as("2026-12-10T00:00:00+05:00"))`.
- To drop it, under a ruling: add `review_as("2026-12-10T00:00:00+05:00")` to the not-reported controls next to the
  `T00:00:01.000Z` control.

### CR84G2-WR-03: The CR84G-WR-01 fix has no test in the tree; at HEAD the changed assertion compares 0 with 0

**File:** `tests/test_planning_record_frontmatter.py:643-645`
**Issue:** No directory for phase 84 or later holds a `*-VERIFICATION.md` at HEAD; 84-VERIFICATION.md is not written
yet. So `judged["val"]`, `coarse_passed` and the old substring count would all be 0.

If :643 is reverted to `"status: passed" in blob_text(blob)`, every test still passes. The two shapes that justified
WR-01 are a quoted `"passed"` and a `gaps_found` body that quotes `status: passed`. Both were checked only by the
scratch floor probe in the 84-06 plan, truth line 19, which is not in the tree. The CLAUDE.md rule asks for a named
executable check. The `coarse-quoted-passed` leg in `test_r_val_is_load_bearing` (:732-736) pins how
`coarse_verification` handles quotes. It does not pin the floor test's choice of `coarse_verification` as its source.
**Fix:**

1. Factor the floor comparison into a helper, `floor_counts(commit, floor, overlay=None)`, that returns `judged` next
   to the coarse counts.
2. Have `test_the_recurrence_floor_is_pinned` call it at HEAD.
3. Add an in-memory leg at PINNED/79 that overlays 82-VERIFICATION.md with `status: "passed"` and, separately, with
   `status: gaps_found` plus a body line quoting `status: passed`. Assert that `judged["val"] == coarse_passed` holds
   for both.

## Info

### CR84G2-IN-01: Lines :645 and :650 are now the same assertion, and `coarse_verification(head, ...)` runs twice

**File:** `tests/test_planning_record_frontmatter.py:643-650`
**Issue:** `coarse_passed` (:643) and `passed` (:648) come from the same call with the same arguments. So
`assert judged["val"] == coarse_passed` (:645) and `assert judged["val"] == passed` (:650) test one predicate, and
:650 can never be the first assertion to fail. The plan's disarm rehearsal confirms it: it now fails at :645, where it
used to fail at :650. The two lines read as two independent derivations, but they are one.
**Fix:** take both values from one call, `coarse_passed, unknown = coarse_verification(head, FIRST_CHECKED_PHASE)`.
Removing :650 is an assertion removal under T-84-58, so it needs a ruling. Until then, a comment saying that :650
duplicates :645 is enough.

### CR84G2-IN-02: The 84-05 paragraph of the module docstring now describes 84-06 behaviour

**File:** `tests/test_planning_record_frontmatter.py:20-28`
**Issue:** The 84-05 paragraph (:22) was edited to say "in its own offset or in UTC", but 84-05 judged only the
value's own offset. The 84-06 paragraph (:26-28) then states the UTC addition again. A reader of the dated paragraphs
would credit 84-05 with the UTC judgement, which is the gap CR84G-CR-01 found in it.
**Fix:** make the 84-05 paragraph accurate without the false "any zone" claim, for example "R-INST (a) judges midnight
on the parsed instant in its own offset". Leave the UTC sentence in the 84-06 paragraph only.

---

_Reviewed: 2026-12-12T22:28:57Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
