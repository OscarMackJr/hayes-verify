---
phase: 84-records-recurrence-check-disposition-sitting
reviewed: 2026-12-12T20:37:34Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - .planning/v7.2-RECORD-DEBT-CHECK.py.txt
  - .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt
  - tests/test_planning_record_frontmatter.py
findings:
  critical: 1
  warning: 1
  info: 1
  total: 3
status: issues_found
---

# Phase 84: Code Review Report (gap closure, plan 84-05)

**Reviewed:** 2026-12-12T20:37:34Z
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

This review covers the diff `a70645c621..5152d86529` for the three files plan 84-05 edited. The question was whether
each fix closes its 84-REVIEW.md finding (CR-01..CR-07) fail-closed. WR-01..07 and IN-01..05 of 84-REVIEW.md are
carried to Phase 85 and are not re-reported.

Runs at HEAD `5152d86529`, all through `./.venv/Scripts/python.exe`:

- DEBT72 `--self-test`: `SELF-TEST 24/24`, exit 0.
- SIT84 `--self-test`: `SELF-TEST 39/39`.
- SIT84 `--check-record` over the committed sitting: `UNRULED 0`, `PROBLEMS 0`.
- The recurrence test on its own: `10 passed in 13.21s`. Nothing else was running.

In-memory probes are in `C:/temp/v72-p84/84-05-review-probe.py`. They overlay the real blobs at `7a31b0fd21`. No
tracked file was changed.

Verdict per finding:

- **CR-01 (DEBT72 draft blob): closed.** `self_test()` reads the draft with `git show <full sha>:<path>`, and fails
  closed if the read fails. A new case pins 4 `UNRULED` states, so the negative controls judge the frozen draft
  again. `git show` on a blob runs no textconv unless `--textconv` is given. The blob is LF, so `D.bytes` still holds.
- **CR-02 (R-VAL draft spellings): closed.** Quoted, commented, capitalised, block-scalar and tagged drafts are
  refused. A capitalised key or an indented `status:` gives `len(status) != 1` and is refused too. The probe showed
  that 82-VALIDATION.md is clean at PINNED when nothing is planted, so the plants are not vacuous. Non-draft bare
  words (`planned`, `partial`) still pass. That is the accepted threat T-84-67 and is not re-reported.
- **CR-03 (quoted passed VERIFICATION): closed, fail-closed.** `passed_phases` normalises the value.
  `coarse_verification` refuses any status outside the three known values, so a spelling the two normalisers read
  differently now fails the floor test instead of escaping. The plants break if either leg is disarmed. One left-over
  assertion now contradicts the fix: see CR84G-WR-01.
- **CR-04 (key-less secondaries): closed.** A missing key, `reviewed_at:` or `Reviewed:` each raises an (a) problem.
  At HEAD, `unallowed_unjudged(unjudged) == []` holds. Carried WR-01 is unchanged and still limits this fix. The
  probe gives a secondary a valid `verified:` line and a `reviewed: 2026-12-10T00:00:00.000Z` line, and gets no
  problem, because only the first key is judged. The fix did not make WR-01 worse.
- **CR-05 (midnight spellings): not fully closed.** `is_midnight` judges the clock time in the value's own offset,
  not the UTC instant. A UTC-midnight placeholder written with an offset still escapes (CR84G-CR-01).
- **CR-06 (SIT84 relay): closed.** Each section must now hold at least one relay line. Combined with the global
  `SECTIONS == SELECTIONS == RELAY` count, each section holds exactly one exact relay line. The "moved relay" plant
  fires only the new leg, so disarming that leg turns the case FAIL.
- **CR-07 (SIT84 follow-ups): closed.** A base section must come first and follow-up suffixes must run in order. Every
  non-last answer must be quoted, free of banned words and not an offered label. Each new plant fires exactly one of
  the new legs; this was checked by tracing `record_problems`, since three legs share `S.section_id`. The legs are
  therefore load-bearing one at a time.

## Critical Issues

### CR84G-CR-01: `is_midnight` misses a UTC-midnight placeholder written with a non-zero offset

**File:** `tests/test_planning_record_frontmatter.py:205-210` (used at :420-425)
**Issue:** D84-04 defines the clause (a) placeholder as UTC midnight: the value "does not end in `T00:00:00Z`". The
fix compares `(hour, minute, second, microsecond)` in the value's **own** offset, so it catches only a value whose
clock reads midnight. The same UTC instant written in this repository's committer zone (-05:00) escapes. One way to
get that spelling is `datetime(2026, 12, 10, tzinfo=UTC).astimezone()` on a developer machine.

Probe, confirmed. 82-REVIEW.md at PINNED was overlaid with the citation-free body that CR-05 used, and all three
R-INST rules were run:

| `reviewed:` value | is_midnight | inst_a / inst_b / inst_c problems |
|---|---|---|
| `2026-12-10T00:00:00.000Z` | True | (a) reported |
| `2026-12-09T19:00:00-05:00` (= `2026-12-10T00:00:00Z`) | False | **none** |

Clause (b) is no backstop, because a midnight value is earlier than the commit that set it. Clause (c) catches it only
when the body cites a later commit, which is the same reason CR-05 was raised. The module docstring (:22) and the
84-05 plan claim "midnight ... in any zone". That claim holds for a zone's local clock, not for the UTC instant that
D84-04 names. Separately, the fix also flags `2026-12-10T00:00:00+05:00`, which is not UTC midnight. That is the
fail-closed direction and is harmless.
**Fix:** judge both readings, and add a plant:

```python
from datetime import timezone

def is_midnight(value: str) -> bool:
    if not INSTANT.match(value):
        return False
    moment = datetime.fromisoformat(value)
    def zero(m: datetime) -> bool:
        return (m.hour, m.minute, m.second, m.microsecond) == (0, 0, 0, 0)
    return zero(moment) or zero(moment.astimezone(timezone.utc))
```

Add `("inst-midnight-utc-in-offset", review, review_as("2026-12-09T19:00:00-05:00"))` to `inst_plants` in
`test_r_inst_is_load_bearing[a]`. It is RED at the current HEAD and GREEN after the fix. Keep the
`T00:00:01.000Z` control.

## Warnings

### CR84G-WR-01: The floor test's old substring count now contradicts the normalised judged path, so it fails at HEAD on records the fix accepts

**File:** `tests/test_planning_record_frontmatter.py:635, 639`
**Issue:** The original coarse count `"status: passed" in blob_text(blob)` and `assert judged["val"] ==
coarse_passed` were kept unchanged, because T-84-58 forbids removing an assertion. They now sit next to the
normalised `passed_phases` and the new `coarse_verification` guard (:642-644), which disagree with them. Two probes
over the 82 blobs at PINNED/79 confirm it:

| 82-VERIFICATION.md overlay | judged val | old substring count | `coarse_verification` |
|---|---|---|---|
| `status: "passed"` (the spelling CR-03 made valid) | 5 | 4 | 5, unknown `[]` |
| `status: gaps_found`, with a body line quoting `` `status: passed` `` | 4 | 5 | 4, unknown `[]` |

At HEAD (floor 84) either shape makes `test_the_recurrence_floor_is_pinned` fail at :639 before the new guard runs.
The first shape is the quoted spelling the fix now judges correctly. The second is a normal verifier habit: a
`gaps_found` report saying what re-verification must reach. 84-VERIFICATION.md is the next record judged, so this is
a likely false red that blocks phase verification. It fails closed, so it is not a BLOCKER, but the floor test now
holds two contradictory definitions of "passed".
**Fix:** route the old count through the frontmatter, for example
`coarse_passed = coarse_verification(head, FIRST_CHECKED_PHASE)[0]`, and drop the substring scan. If T-84-58
forbids touching :635/:639 without a ruling, record the contradiction for the orchestrator. Until then, warn the
84-VERIFICATION author to write a bare `status: <value>` and not to quote `status: passed` in the body.

## Info

### CR84G-IN-01: `PLACEHOLDER_SUFFIXES` is now dead weight in `rule_inst_a`

**File:** `tests/test_planning_record_frontmatter.py:67, 422`
**Issue:** `value.endswith(PLACEHOLDER_SUFFIXES)` can only be true when `is_midnight(value)` is also true, because both
suffixes parse to a midnight clock. The plan kept it on purpose, but two placeholder definitions side by side invite
the next edit to update one and not the other. That is what produced CR84G-CR-01's wording gap.
**Fix:** once CR84G-CR-01 is fixed, drop the suffix test or add a comment that `is_midnight` subsumes it.

---

_Reviewed: 2026-12-12T20:37:34Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
