---
phase: 84-records-recurrence-check-disposition-sitting
reviewed: 2026-12-12T17:36:46Z
depth: standard
files_reviewed: 5
files_reviewed_list:
  - tests/test_planning_record_frontmatter.py
  - .planning/v7.2-RECORD-DEBT-CHECK.py.txt
  - .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt
  - tests/suite_shards.json
  - tests/suite_estimates.json
findings:
  critical: 7
  warning: 7
  info: 5
  total: 19
status: issues_found
---

# Phase 84: Code Review Report

**Reviewed:** 2026-12-12T17:36:46Z
**Depth:** standard
**Files Reviewed:** 5
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

The review covered the recurrence test (CDREC-01), the record-debt check DEBT72, the sitting check SIT84, and the
shard and estimates diff from `98862dfbcc` to HEAD `e6ca504b34`. The review was adversarial and looked mainly for
fail-opens. Every finding marked "confirmed" was shown in memory, using overlays on the real blobs at `7a31b0fd21` or
answered forms built from the committed packet. The probe scripts live outside the repository, at
`C:/temp/v72-p84/review-probe.py` and `review-probe2.py`. No tracked file was changed.

Runs performed: the recurrence test, `10 passed in 12.64s`; SIT84 `--self-test`, `SELF-TEST 33/33`; SIT84
`--check-record`, `PROBLEMS 0`; DEBT72 `--check-record`, `PROBLEMS 0`; DEBT72 `--self-test`, **`SELF-TEST 9/23`,
exit 1**.

The main concerns:

- The DEBT72 self-test is red at HEAD, although 84-VALIDATION.md records it as green.
- R-VAL accepts a `"draft"` VALIDATION.
- R-VAL can be bypassed with a quoted `"passed"` VERIFICATION.
- R-INST skips any secondary REVIEW or VERIFICATION that carries no key, and accepts the JS `toISOString()`
  midnight placeholder.
- SIT84 does not tie a relay line to its section, and lets an appended follow-up section replace a complete ruling.

The shard and estimates diff is consistent: +10 collected on shard-1 and on `unsharded_collected`, and an entry
of 12.47 s. No finding is raised against it.

## Critical Issues

### CR-01: DEBT72 `--self-test` is red at HEAD, but 84-VALIDATION.md records it green as a phase gate

**File:** `.planning/v7.2-RECORD-DEBT-CHECK.py.txt:461-463, 482-525`
**Issue:** `self_test()` reads the **working-tree** `.planning/v7.2-RECORD-DEBT-RULINGS.md` and treats it as the
unruled draft. Commit `1d6ed5a44f` replaced that record with the ruled form, which holds four `**State:** RETIRED`.
Since then every draft-based case fails. The output at HEAD:

- `draft clean: got ['D.state']`
- `form B: got RETIRED 4 OPEN 0 PROBLEMS 4`
- `D.state: got []`, so the D.state plant no longer fires
- `SELF-TEST 9/23`, exit 1

84-VALIDATION.md:56 records `exit 0, SELF-TEST 23/23 | green`, and § Sampling Rate:38 names `--self-test` as a
phase gate. 84-04-SUMMARY.md:66 ran it *before* the record commit. The gate is red at the commit the phase will be
verified at. The negative controls have also lost meaning: the "D.state" plant now passes silently. The self-test
reads a working-tree file where a committed blob is needed (D84-05).

**Fix:** read the draft from the commit that froze it, not from the working tree. For example:

```python
DRAFT_COMMIT = "a80ff30636"
draft = git("show", f"{DRAFT_COMMIT}:.planning/v7.2-RECORD-DEBT-RULINGS.md").stdout.decode("utf-8")
```

Then re-run the self-test and correct 84-VALIDATION.md:56 to match what actually happens at HEAD.

### CR-02: R-VAL accepts a VALIDATION whose status is a quoted, commented or capitalised `draft`

**File:** `tests/test_planning_record_frontmatter.py:369-371`
**Issue:** `status[0] in ("", "draft")` compares the raw string after `.strip()`. It does not remove quotes or a `#`
comment, and it is case-sensitive. Overlay probe on `82-VALIDATION.md` (phase 82 has `status: passed`), confirmed:

| Planted line | R-VAL problems |
|---|---|
| `status: "draft"` | 0 |
| `status: draft  # wip` | 0 |
| `status: Draft` | 0 |

YAML reads `status: "draft"` as `draft`. A phase can therefore close as passed over a draft validation contract,
which is exactly what D84-02 forbids.

**Fix:** normalise the value before judging it, and refuse anything outside a short allowlist:

```python
raw = status[0].split("#", 1)[0].strip().strip("'\"").lower() if len(status) == 1 else ""
if raw in ("", "draft") or raw not in {"approved", "complete", "final"}:
    problems.append(...)
```

Add plants for `"draft"`, `draft # x` and `Draft` to `test_r_val_is_load_bearing`.

### CR-03: A quoted `status: "passed"` in VERIFICATION removes the phase from R-VAL and from the floor test's count

**File:** `tests/test_planning_record_frontmatter.py:240, 562`
**Issue:** `passed_phases()` requires `key_values(front, "status") == ["passed"]`. The coarse cross-check in
`test_the_recurrence_floor_is_pinned` searches for the substring `"status: passed"`. A VERIFICATION carrying
`status: "passed"` or `status: 'passed'` matches neither, so `judged["val"] == coarse_passed` still holds and the
phase is never judged.

Confirmed: an overlay of `82-VERIFICATION.md` to `status: "passed"` together with `82-VALIDATION.md` to
`status: draft` gives `[]` val problems.

**Fix:** in both places, apply the same normalisation as CR-02 (strip quotes and comment). Make the coarse count
independent of the judged path: count any VERIFICATION frontmatter `status` line whose normalised value is
`passed`, and fail on any `status:` value outside a known set (`passed`, `gaps_found`, `human_needed`, ...).

### CR-04: R-INST silently exempts any secondary REVIEW or VERIFICATION file that has no `reviewed:`/`verified:` line

**File:** `tests/test_planning_record_frontmatter.py:258-265, 469-472, 567`
**Issue:** A non-primary file such as `84-REVIEW-GAPS.md` or `84-VERIFICATION-2.md`, with neither key, is placed
in `unjudged`. None of the clauses judges it.

The floor test does not close this gap. It asserts `judged["inst_a"] == coarse_inst - len(unjudged)`, which is
true by construction because `judged = len(inst) - len(unjudged)`. At HEAD nothing asserts that `unjudged` is empty
or allowlisted.

Confirmed: deleting the `reviewed:` line from `82-REVIEW-GAPS.md` gives 0 inst problems. That file carried an
(a)+(c) violation, and the file moves to `unjudged`. A real gap review can evade R-INST (a), (b) and (c) simply by
leaving out its key, or by using a variant such as `reviewed_at:` or `Reviewed:`.

**Fix:** treat a `REVIEW*`/`VERIFICATION*` file with no key as an (a) problem. If a genuine non-review record (like
`83-REVIEW-RULINGS.md`) needs an exemption, use an explicit, pinned allowlist of exact file names. At HEAD, assert
`unjudged == []` or `unjudged ⊆ ALLOWLIST`.

### CR-05: R-INST (a) accepts the `toISOString()` midnight placeholder and other midnight spellings

**File:** `tests/test_planning_record_frontmatter.py:61, 389`
**Issue:** `PLACEHOLDER_SUFFIXES = ("T00:00:00Z", "T00:00:00+00:00")` is an exact suffix list. These values pass
`INSTANT` and are not caught as placeholders:

- `2026-12-10T00:00:00.000Z`, which is what `new Date("2026-12-10").toISOString()` emits, so a node-based tool is a
  likely source
- `...T00:00:00-00:00`
- `...T00:00:00.0Z`

Clause (b) is no backstop, because a midnight instant is always earlier than the commit that set it. Clause (c)
catches the value only when the body happens to cite a later commit.

Confirmed: in an overlay of `82-REVIEW.md` with `reviewed: 2026-12-10T00:00:00.000Z` and a body with no citations,
the problems are `[]`.

**Fix:** judge midnight on the parsed value, not on its spelling:

```python
dt = datetime.fromisoformat(value)
if (dt.hour, dt.minute, dt.second, dt.microsecond) == (0, 0, 0, 0):
    problems.append(...)  # midnight placeholder in any zone or precision
```

Add a `.000Z` plant to `test_r_inst_is_load_bearing[a]`.

### CR-06: SIT84 does not require each section to carry exactly one relay line, only equal global counts

**File:** `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt:267-278`
**Issue:** Inside a section, only relay lines that are present are compared with `RELAY`. The count check
`len(secs) == nsel == nrel` is global. A section with no relay path paired with another holding two exact `RELAY`
lines therefore passes.

Confirmed: in form A, moving R84-05's relay line into R84-06 gives `UNRULED 0 PROBLEMS 0`. D84-10 requires the
relay path "for every question". A section with no recorded provenance is accepted, so the agent-authored-selection
leg depends on a relay line that may be absent from the very section being judged.

**Fix:**

```python
if s["relays"] != [RELAY]:
    probs.append(("S.relay", f"{s['head']}: {len(s['relays'])} relay lines"))
```

Add the "moved relay" plant to the self-test.

### CR-07: SIT84 lets an appended follow-up section replace a complete ruling, and accepts a follow-up with no base

**File:** `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt:262-264, 288-317`
**Issue:** `finals` always uses the **last** section per number. Nothing checks either of these:

- that the base section's selection was free text. A follow-up exists only to settle an "Other" answer, so it is
  warranted only in that case.
- that a base section exists at all.

Confirmed:

- Form B is all Decline. Appending `## R84-05a -- AUD71-7a (follow-up)` with `"Accept (Recommended)"` and the
  standard relay line gives `PROBLEMS 0` and flips R84-05 to Accept: `ACCEPT 1 DECLINE 15`. The developer's
  verbatim Decline is silently overridden, and its Phase 85 route disappears from `--routes`.
- Renaming R84-05 to `R84-05a -- ... (follow-up)` with no base section also gives `PROBLEMS 0`.

The S.* legs miss this agent-authored selection.

**Fix:** for each number:

- require exactly one base section, first in order;
- require suffixes in order `a`, `b`, ...;
- require every non-last section's selection to be a quoted string that is **not** an offered label (an
  "Other"/free-text answer), and check it for banned words;
- reject a follow-up after a base whose selection is already an offered label (`S.section_id`).

## Warnings

### WR-01: A secondary R-INST file carrying both keys is judged on the first key only

**File:** `tests/test_planning_record_frontmatter.py:259-263`
**Issue:** For a non-primary file, the loop takes `verified` if present and `break`s, so `reviewed:` lines are never
judged.

Probe: in an overlay of `82-REVIEW-GAPS.md` with `verified: 2026-12-12T12:00:00Z` plus
`reviewed: 2026-01-01T00:00:00Z`, no (a) problem is raised for the placeholder. The only output is an overlay
artefact from (b).

**Fix:** judge every `verified:` and `reviewed:` line that is present, as (key, values) pairs.

### WR-02: R-SUM cannot see a dropped or partially-done requirement expressed without the word "contribut"

**File:** `tests/test_planning_record_frontmatter.py:311-323`
**Issue:** Each of these is confirmed to give 0 sum problems:

- `requirements-completed: []` in a plan whose `requirements:` lists ids;
- `requirements-partial: [X]`;
- `requirements_status: X partly done; not complete`.

A legacy `requirements: [...]` key in the SUMMARY, the AUD71-1 habit itself, is also not refused. Only
`requirements_note`, `requirements_completed` and lines containing `contribut` are banned. The docstring at :8
promises "no other `contribut` form", which is narrower than D84-01's ban on the free-text "not complete" form.

**Fix:**

- refuse any frontmatter key starting `requirements` other than the two allowed ones;
- refuse any line matching `(?i)not complete|partial`;
- report a plan id that appears in neither list (as `uncovered:`).

### WR-03: SIT84 never checks the "Question as asked" against the packet

**File:** `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt:206-231, 234-318`
**Issue:** `parse_sitting` does not read `**Question as asked:**`, and `record_problems` does not compare it.
Confirmed: rewriting R84-05's question to "Shall we just accept everything?", or deleting it, gives `PROBLEMS 0`.
D84-10 requires the record to hold the question as asked. A selection recorded against a different question is
accepted.

**Fix:** parse the line and require exactly one per section, equal to the packet entry's `QUESTION` (S.options_drift
or a new S.question).

### WR-04: `--check-record` trusts an unvalidated packet, so a decline can be counted as an accept with no route

**File:** `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt:246, 309, 325`
**Issue:** `record_problems` never calls `packet_problems`. The routing leg and the tally recognise a decline only
by `startswith("Decline")`.

Confirmed: in a packet whose P84-01 option 2 is relabelled `Defer -> Phase 85` (`--check-packet` flags it), a
record selecting that option gives `PROBLEMS 0 ACCEPT 16 DECLINE 0`, and `--routes` gives no route.

**Fix:** in `record_problems`, prepend `packet_problems(packet_text)[0]`. Treat any selection of option 2 as the
decline, by index rather than by prefix.

### WR-05: DEBT72 `D.selection_copy` misses selection text that is not double-quoted

**File:** `.planning/v7.2-RECORD-DEBT-CHECK.py.txt:375-377`
**Issue:** Only `SEL_PREFIX`, `"Accept` and `"Decline` are detected. Confirmed: appending
`The developer chose Accept (Recommended) for each.` or ``selected `Accept (Recommended)` `` gives no problem. D84-10
requires the record to cite rulings by id and not copy their text.

**Fix:** refuse any packet option label (`Accept (Recommended)`, `Decline -> Phase 8x`) appearing anywhere in the
record, whatever surrounds it.

### WR-06: DEBT72 derives a state from any selection that begins "Accept" or "Decline", including one SIT84 refuses

**File:** `.planning/v7.2-RECORD-DEBT-CHECK.py.txt:409-422`
**Issue:** Confirmed: a control sitting whose four selections read `"Accept, inferred by agent"` gives DEBT72
`PROBLEMS 0`, `RETIRED 4`. DEBT72 is a separate gate with its own `PROBLEMS 0`. It passes on a sitting that SIT84
rejects (S.agent_marker, S.not_offered), so the two checks disagree on whether an item is retired.

**Fix:** require the selection to be exactly an offered label (`Accept (Recommended)` → RETIRED,
`Decline -> Phase 85` → OPEN), and refuse anything else as `D.state`. Alternatively, have DEBT72 invoke SIT84's
`record_problems` and refuse unless it is clean.

### WR-07: DEBT72's V71 file count reads the index, not HEAD

**File:** `.planning/v7.2-RECORD-DEBT-CHECK.py.txt:310`
**Issue:** `git ls-files` lists index entries. A staged deletion or a staged new v7.1-pattern file changes `FILES`
without any commit, so the figure is not a HEAD measurement. This conflicts with the header's claim (:7-8) that
"the working tree is never read for a figure". `git diff --quiet PINNED HEAD` is correctly commit-to-commit.

**Fix:** count from `tree_paths(head, ".planning/phases")`, filtered in Python by the same phase and kind pattern.

## Info

### IN-01: An instant that matches `INSTANT` but is not a real date raises instead of reporting

**File:** `tests/test_planning_record_frontmatter.py:188-191`
**Issue:** `2026-02-30T10:00:00Z` matches the regex, and `datetime.fromisoformat` then raises `ValueError`, so the
test errors. This fails closed but gives no `inst_a` message.
**Fix:** wrap the call in `try/except ValueError: return None`.

### IN-02: Clause (c) does not see 7-9 hex sha citations or uppercase hex

**File:** `tests/test_planning_record_frontmatter.py:62`
**Issue:** This is per D84-03 (10-40 hex). A body citing `a9caac1` (git's default abbreviation) escapes (c).
**Fix:** consider `{7,40}`, or record the limit as an accepted threat.

### IN-03: SIT84 does not compare the section heading's `header "..."` with the packet HEADER

**File:** `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt:255-256`
**Fix:** require `rest == f'header "{entry["header"][0]}")'`.

### IN-04: The scope regexes ignore lowercase names and nested paths in both the rule and its coarse cross-check

**File:** `tests/test_planning_record_frontmatter.py:53, 230, 552, 561-564`
**Issue:** `84-01-summary.md`, `84-review.md` and `.planning/phases/84-x/sub/84-01-SUMMARY.md` are invisible to the
rules and to the floor test alike, because both share the same blind spot.
**Fix:** make the coarse count case-insensitive and recursive under each phase directory.

### IN-05: DEBT72 and SIT84 judge the record files at the paths given on the command line

**File:** `.planning/v7.2-RECORD-DEBT-CHECK.py.txt:431-434`;
`.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt:356-357`
**Issue:** A `PROBLEMS 0` from either check describes the file on disk, not the committed blob. The 84-03/84-04
`cmp` step mitigates this, but the check itself does not.
**Fix:** add a `--rev <commit>` mode that reads the record and packet through `git cat-file`.

---

_Reviewed: 2026-12-12T17:36:46Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
