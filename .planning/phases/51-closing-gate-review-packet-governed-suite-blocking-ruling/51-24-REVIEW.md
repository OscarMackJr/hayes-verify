---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-10T18:08:15Z
plan: 51-24
base: 54808bf96d
head: ddb0fd6800
depth: deep
files_reviewed: 4
files_reviewed_list:
  - tests/v61_closing_packet.py
  - tests/test_v61_closing_packet.py
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
findings:
  critical: 0
  warning: 1
  info: 3
  total: 4
status: issues_found
---

# Phase 51: Code Review Report (gap plan 51-24)

**Reviewed:** 2026-11-10. The diff is 54808bf96d..ddb0fd6800 (gap plan 51-24, one commit),
limited to the four files R51-88 and R51-90 name. The git-diff fallback was not used. HEAD is
cd5027eacd. For these four paths it holds the same bytes as ddb0fd6800:
`git diff --quiet ddb0fd6800 HEAD -- tests src scripts` exits 0, and the commits after ddb0fd6800
touch only ROADMAP.md, STATE.md, 51-24-SUMMARY.md and 51-RULINGS-EXECUTE.md.
**Depth:** deep
**Files Reviewed:** 4
**Status:** issues_found

This file is named `51-24-REVIEW.md`, not `51-REVIEW-R9.md`, per R51-90. `_review_round`
(`tests/v61_closing_packet.py:1974-1979`) and `REVIEW_RE` (`51-REVIEW-FIX-CHECK.py.txt:59`) both
return None for this name, so the newest round stays `51-REVIEW-R8.md`.

## Summary

The diff is what R51-88 authorizes. I found no defect in it. Measured on the working tree, which is
byte-equal to HEAD for all four paths, with `./.venv/Scripts/python.exe` and one process at a time.
I did not run pytest.

1. **The rename is complete.** `grep -rn --include='*.py' newest_review_round tests src scripts`
   finds exactly `tests/test_v61_closing_packet.py:994` and `tests/v61_closing_packet.py:1732`,
   both with the new name. No `$PH/*.py.txt` holds either name. The old name remains only in
   historical and planning records: `51-07-SUMMARY.md` 1, `51-REVIEW.md` 1,
   `51-RULINGS-EXECUTE.md` 3, the ledger's new section 3, plus 51-24-PLAN/SUMMARY and ROADMAP.md.
2. **The new name passes every check that reads a FIG name.** `p.assessment_problems(new)` is `[]`
   and `p.assessment_problems(old)` is `['assessment word: critical']`. ASSESSMENT_WORDS
   (`tests/v6_closing_packet.py:2048`) is unchanged. `_FIG_NAME_RE.fullmatch(new)` is true. The
   name starts with the `newest_review_` FIG_KINDS prefix, so `fig_kind` resolves to `freeze`. I
   also scanned every upper-case string tuple, list and frozenset in `v6_closing_packet` and
   `v61_closing_packet` for a word inside the new name. None matched.
3. **The packet is the render, and both freeze FIGs trace to their sources.**
   - `p.render_packet().encode('utf-8') == PACKET_PATH.read_bytes()` is True. The disk bytes equal
     the HEAD blob and the ddb0fd6800 blob: sha256 `d4676603...16ae`, 3757 lines (`wc -l`).
   - `packet_problems` is `[]`, `fig_problems` is `[]` and `freeze_fact_problems()` is `[]`.
   - Line 361: `htst_04_tick_commit = 415664df73...` at `.planning/REQUIREMENTS.md@415664df73`.
     `git show --format= 415664df73 -- .planning/REQUIREMENTS.md` adds `+- [x] **HTST-04**`
     exactly once, and 415664df73 is the HEAD-reachable "HTST-04 ticked by hand" commit.
   - Line 362: `newest_review_round_open_c = 0` at `51-REVIEW-R8.md@2fa2c3ea29`.
     `git rev-parse HEAD:$PH/51-REVIEW-R8.md` is `2fa2c3ea295f...`, and its frontmatter holds
     `  critical: 0`. The file was added once, at e302866802.
   - The ledger has exactly one `**HTST-04 tick commit:** ` line and one `**Newest review round:** `
     line.
4. **Nothing else changed, and no sweep was weakened.** `git diff --numstat 54808bf96d ddb0fd6800`
   lists exactly the four paths: module 1/1, test file 1/1, packet 2/1, ledger 46/0. The two code
   hunks are the in-place rename. The packet hunk swaps the pending line for the two FIG lines.
   The ledger change is an append after line 3065. No line of the appended section starts with
   `FIG ` or a freeze-fact label. All four files have 0 CR and end in a single LF. Both Python
   files and the ledger are ASCII. The two code lines are 96 and 59 columns wide.
5. **Nothing in the diff goes red by construction after 51-08 Task 2/3 or 51-11's ruled record.**
   - The freeze FIGs depend only on 415664df73, the HEAD blob of `51-REVIEW-R8.md`, and the two
     ledger labels. None of these is a 51-08 or 51-09..51-11 output.
   - The FIG commands are HEAD-relative or commit-pinned.
   - The 51-08 Task 2 `write_packet()` reproduces the committed bytes, and its `git add` of an
     unchanged packet is a no-op inside the three permitted paths.
   - The strict freeze check stays green as long as no `51-REVIEW-R<n>.md` with n > 8 is committed.
     That is why this file has the name it has.
   - The two stale lines in 51-08 Task 2's action text are recorded in CR5124-I3.

The one Warning is outside the diff. It is a consequence of the file-naming decision in R51-90,
recorded here because it bears directly on how this review's own findings are tracked.

## Warnings

### CR5124-W1: no gate reads this review, so its findings and severity counts are unchecked

**File:** `tests/v61_closing_packet.py:1974-1979`, `tests/v61_closing_packet.py:2012-2050`,
`.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX-CHECK.py.txt:59-66`
**Issue:** R51-90 names this file `51-24-REVIEW.md` so that the newest-round selector keeps
choosing R8. That works: `_review_round("51-24-REVIEW.md", "51")` is None. But the same choice
leaves this review outside every executable check that reads review files:
- `strict_freeze_problems` reads only `51-REVIEW(-R<n>)?.md`, so a `critical:` value other than 0
  in this file would leave `freeze_fact_problems()` at `[]`.
- The packet would keep rendering `FIG newest_review_round_open_c = 0`, and `FREEZE_CONDITION_LINE`
  would keep stating that the facts are recorded only once the newest review reports no
  top-severity finding.
- `REVIEW_RE` and the `UNFIXED` line regex in `51-REVIEW-FIX-CHECK.py.txt` only match
  `CR51(?:R[0-9]+)?-` ids in `51-REVIEW(-R<n>)?.md`. So `CR5124-*` ids never reach
  `UNFIXED_REVIEW_IDS`, the packet's unfixed list (R51-81), or the gate's COVERS.

This round reports 0 Critical, so today the packet's statement is still true. But only this
prose says so, and no named test does. CLAUDE.md requires a named enforcing check before something
counts as a mitigation.
**Fix:** before 51-08 resumes, the orchestrator records in `51-RULINGS-EXECUTE.md` a disposition
naming each `CR5124-` id: CR5124-W1, CR5124-I1, CR5124-I2 and CR5124-I3. That entry should state a
check that can be run, for example:
```bash
grep -cx '  critical: 0' .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-24-REVIEW.md   # prints 1
```
A permanent fix would widen the round selector or the fix check to plan-scoped reviews. That
changes a constant and a sweep, so it is a developer question, not an agent pick.

## Info

### CR5124-I1: `open_c` names a different quantity from the one its source measures

**File:** `tests/v61_closing_packet.py:1732`
**Issue:** The FIG value comes from the newest round's frontmatter `critical:` line, which is the
number of Criticals that round reported. "open" suggests unfixed Criticals across the phase, which
is what `51-REVIEW-FIX-CHECK.py.txt` measures (`CRITICALS 7`, every one paired with a fix
commit). Both readings give 0 today, so no figure is false. T-51-312 accepts the loss of the word
"critical". It does not cover a name that suggests a disposition status the check does not
verify.
**Fix:** none in code. Any further rename is a pin change that needs the developer, per R51-88. If
wanted, the packet-facing explanation can rely on `FREEZE_CONDITION_LINE`, which already says
"reports no finding of the top severity".

### CR5124-I2: the second freeze FIG's value is a literal, and no FIG test recomputes it (pre-existing)

**File:** `tests/v61_closing_packet.py:1732`; `tests/test_v61_closing_packet.py:876-905`
**Issue:** `= 0` is hard-coded in the f-string. `fig_value_problems` recomputes only the first FIG
of each kind (`if kind is None or kind in checked: continue`). For the freeze kind that is
`htst_04_tick_commit`, so `newest_review_round_open_c`'s value is never re-derived from its
`git show HEAD:...R8.md` command. Only `freeze_fact_problems`, which requires exactly one
`  critical: 0` line and no non-zero `critical:`/`blocker:` line, keeps the literal true. That is
enough today. This predates 51-24, and the rename does not change it.
**Fix:** none required for 51-24. A later hardening could check every freeze-kind FIG, not just the
first. That changes a test, so it needs the developer.

### CR5124-I3: 51-08 Task 2's action text is stale after 51-24

**File:** `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-08-PLAN.md:148-162`
**Issue:**
- Task 2 says "add exactly once each the lines `**HTST-04 tick commit:** ...` and
  `**Newest review round:** ...`". Those lines were already committed at dc89834497 under R51-88.
  Followed literally, the step makes each label appear twice. `freeze_fact_problems` then reports
  "recorded 2 times" and `render_freeze_section` raises.
- Task 2 also asks for "the packet's new sha256", but after 51-24 its `write_packet()` reproduces
  `d4676603...16ae` unchanged.

R51-88's resume list (single-file runs, estimate rows, wave-merge set, Task 2 commit) leaves out
the ledger additions. 51-24's Known limits mention the sha256. So the record is consistent. Only the
plan's own action text is stale.
**Fix:** the 51-08 resume dispatch should say that the two labels are already present and must not
be re-added. Their counts must stay at `1`, checked by Task 2's own acceptance greps. The ledger
should record the packet sha256 as unchanged (`d4676603...16ae`).

---

_Reviewed: 2026-11-10T18:08:15Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
