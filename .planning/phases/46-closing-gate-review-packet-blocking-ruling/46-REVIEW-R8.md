---
phase: 46-closing-gate-review-packet-blocking-ruling
reviewed: 2026-11-03T22:00:00Z
round: 8
depth: deep
head: 8faee63217
files_reviewed: 7
files_reviewed_list:
  - tests/v6_closing_gate.py
  - tests/test_v6_closing_gate.py
  - tests/v6_closing_packet.py
  - tests/test_v6_closing_packet.py
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-07-PLAN.md
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-08-PLAN.md
findings:
  critical: 0
  warning: 1
  info: 3
  total: 4
status: issues_found
---

# Phase 46: Code Review Report, round 8

**Reviewed:** 2026-11-03, HEAD 8faee63217
**Depth:** deep. I read the round-7 fix diff (`git diff 5e723964b0 8faee63217`), the sweep code that
the two reworded statements describe (`ID_SHAPES`, `HEADING_SHAPES`, `unmeasured_number_problems`,
`_SENTENCE_GAP`, `RULING_CLAIM_RE`; `tests/v6_closing_packet.py:1273-1462`), the new test helpers
(`_width_problems`, `_caught_limit_forms`), and both `_bound_plant` docstring additions. I checked
46-07-PLAN.md and 46-08-PLAN.md for any pin the diff touches. I then ran the full 46-07 and 46-08
sequence, both outcomes and every refused-R variant, in a fresh scratch clone of HEAD.
**Files Reviewed:** 7
**Status:** issues_found

## Summary

Every figure below was measured by me with `./.venv/Scripts/python.exe`. I did not edit, stage or
commit anything in the repository. The porcelain count was 268 before this file; HEAD is still
8faee63217. Scratch outputs are in the session scratchpad under `review-r8\`: `summary.txt`,
`seq-*.txt`, `probe_r8.txt`, `probe_r8b.txt`.

**No Critical, the fourth round running.** All 22 clone rows behave as intended: every 46-07 and
46-08 state passes, both outcomes included, and every refused R is refused. No host failure
(`3221225794` / `0xC0000142`) occurred in any row, so every row is evidence. The packet on disk
equals the renderer's output (sha256 `7320cc51...7c2`, 0 CR). Both statements are lines of it, and
each holds 0 digits and 0 non-ASCII characters. The number, claim and ruling sweeps all give `[]`
on each.

**Round 7 is closed.**

- **WR46R7-01: closed.** I checked every width and class in the new `NUMBER_SWEEP_LIMITS` against
  its regex, at the bound and just past it. 67 tokens were probed (`probe_r8.txt`), and every one
  behaves as the sentence says. For example, `Phase 99` is skipped and `Phase 100` reported;
  `ABCDEFGH-12` is skipped and `ABCDEFGHI-12` reported; `SHARDS-12` is skipped, which is consistent
  with "other than SHARD or DEMO"; `AB12-X3` is skipped and `AB12-XY3` reported; `v6.0.1` is
  reported. The heading shapes behave the same way: `Phases 41-45` and `Call 1` are skipped on a
  heading and reported in body text. The review-id sentence holds for every finding heading in
  `46-REVIEW*.md`: only the two stated forms occur, and the finding shape removes each whole.
- **WR46R7-02: closed for omissions.** Every class `CLAIM_SWEEP_LIMITS` adds is a real miss. Two
  of its clauses are now worded more widely than the code, though: WR46R8-01.
- **IN46R7-01 and IN46R7-02: closed as ruled (R46-19).** Both docstring statements match the code
  (`_bound_plant`, `tests/test_v6_closing_packet.py:1341-1366`).

**The new tests are load-bearing and K-safe.** No new test reads live HEAD content that a later
commit changes. `_width_problems` reads only `p.ID_SHAPES`, `p.HEADING_SHAPES` and `g.ITEM_IDS`
(`DEBT_T45_62` is in it and `DEBT_T45_99` is not), plus `references()` for code spans. No probe
line holds a code span. `_caught_limit_forms` is pure regex. Both stay green in every clone row
after K and after R. I disarmed them in memory only:

- `ID_SHAPES` mutants (`probe_r8b.txt`): the hex shape without its letter look-ahead, SHARD widened
  to three digits, the date loosened, and the finding shape allowing one opening capital each turn
  `_width_problems()` red. Five other mutants do not: IN46R8-01.
- Claim mutants: a sweep spanning a full stop then a space turns `_caught_limit_forms()` red for
  `semicolon` and `a full stop or a semicolon`. One with an owner subject turns it red for
  `naming the owner or the user`.

**Nothing in the round-7 diff touches a 46-07 or 46-08 step.** Neither plan pins the packet sha,
a test count, or any changed name. The test counts are unchanged (63 + 50 = 113), and the K-line
verify in the clone printed `([], 'NOT_PERFORMED', True, 13, True)`, as in round 7.

## Warnings

### WR46R8-01: two clauses of `CLAIM_SWEEP_LIMITS` say the sweep misses forms it catches

**File:** `tests/v6_closing_packet.py:1539-1548` (rendered as a line of `46-REVIEW-PACKET.md`);
`_SENTENCE_GAP` at `tests/v6_closing_packet.py:1430`

**Issue:** Two clauses are not qualified, and as written they are false of the code:

- **"a full stop ... between the developer and the verb".** `_SENTENCE_GAP` deliberately runs past
  a `.` followed by a word character (`\.(?=\w)`). So a full stop that is not followed by
  whitespace is spanned. All three of these are caught (`probe_r8.txt`):
  - `The developer.Accepted as built.` gives `The developer.Accepted`;
  - `The developer, per the rulings file 46-RULINGS-EXECUTE.md, accepted the service.`;
  - `The developer, for v6.0, accepted the service.`

  Only a full stop followed by a space or a line end breaks the claim
  (`A note from the developer. Accepted as built.` passes).
- **"a soft hyphen, a modifier-letter apostrophe or any other look-alike or invisible character
  inside a word".** Such a character only defeats the sweep when it sits inside one of the words
  the regex needs: `developer`, a listed verb, `ruling`, or `by`. Inside any other word the claim
  is still caught. Both of these give `The developer accepted`:
  - `The developer accepted the s\u0435rvice.` (Cyrillic e in "service");
  - `The developer accepted the ser\u00advice.` (soft hyphen in "service").

**Direction.** Both errors are conservative: the sweep catches more than the statement says, so
no reader is led to trust a claim the sweep would miss. It is rated Warning only because the brief
for this round rates any false statement of the code as Warning, and these sentences are what the
developer reads at the gate. No value, record or ruling is affected.

**Why the test is green.** `CLAIM_LIMIT_FORMS` plants only the missing variant of each class
(`tests/test_v6_closing_packet.py:326-353`). No caught variant is planted beside it, so the test
cannot see that a clause is wider than the code.

**Fix:** Qualify both clauses. For example, in `CLAIM_SWEEP_LIMITS`:

```python
"... a full stop followed by a space, or a semicolon, between the developer and the verb; a "
"verb outside its list; or a soft hyphen, a modifier-letter apostrophe or any other look-alike "
"or invisible character inside the word developer, inside the verb, or inside ruling or by."
```

Pin each new phrase in `CLAIM_LIMIT_WORDS`. Then add a caught control beside each of the two
`CLAIM_LIMIT_FORMS` entries, `The developer.Accepted as built.` and
`The developer accepted the s\u0435rvice.`, each asserted to match `RULING_CLAIM_RE`, so that the
qualification is load-bearing. Re-render the packet after staging.

## Info

### IN46R8-01: the width legs bind widths, not letter classes or case

**File:** `tests/test_v6_closing_packet.py:235-279`

**Issue:** `ID_SHAPE_WIDTHS` places tokens at and just past each numeric width. It places none
just past a stated letter class or case. Five in-memory widenings of `p.ID_SHAPES` each leave
`_width_problems() == []`, and each would make a clause of `NUMBER_SWEEP_LIMITS` false
(`probe_r8b.txt`):

- the decision or ruling prefix widened from `[DR]` to any capital ("D or R");
- the threat-id suffix widened to `[a-zA-Z]?` ("an optional small letter");
- `Phase` made case-insensitive;
- the hex shape made case-insensitive ("a lower-case hex token");
- the finding shape's optional capital widened to `[A-Z]{0,2}` ("an optional capital").

The lower bound "two to eight capitals" is caught only by accident. Widened to `{1,8}`, the
second shape removes `T-12` from `T-12-345a` first, and that token, not a planted lower-bound
token, reports it.

**Fix:** Add one token past each letter bound to the "outside" tuples: `X12-34`, `T-1-2Z`,
`phase 12`, `ABCDEF1`, `AB12-XY3` and `A-12`. Each is reported by the sweep today (`probe_r8.txt`).

### IN46R8-02: the review-id clause is measured once, not checked, and lapses at round ten

**File:** `tests/v6_closing_packet.py:1528-1530`; `tests/test_v6_closing_packet.py:224-229`

**Issue:** "which holds this phase's review ids: two capitals, two digits, optionally a capital and
one digit, a hyphen and two digits" is a measurement of the `46-REVIEW*.md` headings. No test
re-measures it. `LIMIT_SCOPE_WORDS` checks only that the phrase is present. The finding shape
already skips `CR46R10-01`. From a tenth review round on, the clause would be false and every
test would stay green.

The fixer's count (78 + 30) depends on the heading pattern used. I read 76 + 30 with a
`### ID:` pattern and 85 + 30 with any `###` heading. Only the two stated forms occur under
either pattern.

**Fix:** Either say "one or more digits", which matches the regex's `[A-Z0-9]*`, or add a test
that walks the phase's review-file headings and asserts that the stated form holds.

### IN46R8-03: `_width_problems` spawns git subprocesses for a pure-regex check

**File:** `tests/test_v6_closing_packet.py:263-278`

**Issue:** Each `p.unmeasured_number_problems(line)` call passes `known=None`, so every token runs
through `references()`. Outside a snapshot, that resolves `evaluation_commit` and `head_commit`
through git each time, about 60 calls per run. None of the probe lines holds a code span, so the
result never depends on them. Under the host memory pressure seen in round 7 (`0xC0000142`), this
is one more place where a host failure becomes a red test.

**Fix:** Pass an empty `p.References(frozenset(), frozenset(), frozenset())` as `known`. The
result is the same (`probe_r8.py` uses exactly that), and the test then runs no git.

## The sequence in a scratch clone

**Setup.**

- Clone: `git clone --shared --no-checkout` of this repository into `review-r8\clone`, local only,
  then 8faee63217 checked out. Settings: `core.longpaths true`, `core.autocrlf false`. The `origin`
  remote was removed (`git remote -v` count 0, also at cleanup).
- Dirty state mirrored for S13, by explicit paths only: the 9 ` M` files, including `CLAUDE.md`
  (`0555b210...3ee2`) and `tests/demo3_run_request_draft.py` (`124adcc7...2e05`), and the untracked
  files under `src`, `tests` and `schemas`. Porcelain count: 26.
- Driver: the round-7 fixer's `driver.sh` and `sim.py`, copied to `review-r8\` with only the path
  retargeted. The four rows the fixer had dropped (E2, E3b, F, decline + STATE) were restored from
  review round 7's driver. Every switch goes through `sw()`, which logs and stops on a wrong
  branch or HEAD.
- Interpreter: this repository's venv, through a junction. `PYTHONPATH` pointed at the clone's
  `src`, and all 22 runs logged `hayes_verify` resolving there.
- Runs: one pytest process at a time, each `-q --tb=short -p tests.aa4_suite_netblock`. "Both" means
  the two Phase 46 files (63 + 50 = 113 tests); "+pins" adds 46-08's two transport pins.
- Records: every record is synthetic, written by `apply_answers` from `_base_answers()`, and
  existed only in the clone.
- Estimates: 46-07 Task 1 step 4 was simulated with the round-7 fixer's final single-file lines
  (`63 passed in 98.11s`, `50 passed in 341.49s`).
- After every switch to a branch at L, the mirror was restored by bytes. Each of the 7 mirror lines
  logged `0555b210...`, both swap paths ` M`, and porcelain 26.
- Cleanup: the junction was removed with `rmdir` (`repo venv ok 3.12.10`) and the clone deleted.
  `%TEMP%` held 0 `v6t-*` / `v6-frozen-*` entries, and the venv pytest process count read 0.

| Step | State in the clone | Porcelain | Result (pytest's final line) |
|------|--------------------|-----------|------------------------------|
| A | before K: 8faee63217, unchanged; Both | 26 | `113 passed in 370.81s (0:06:10)` |
| 07a | 46-07 Task 1: cf6a224a (estimates + ledger); Both | 26 | `113 passed in 367.62s (0:06:07)` |
| 07b | 46-07 Task 2: 969e5478 (ledger); Both | 26 | `113 passed in 334.64s (0:05:34)` |
| 07c (= K) | 46-07 SUMMARY + STATE, ROADMAP, REQUIREMENTS: 4f5733d7; Both | 26 | `113 passed in 325.05s (0:05:25)` |
| B | K line on disk, uncommitted. Task 1 verify `([], 'NOT_PERFORMED', True, 13, True)`; step 2 `EXIT=0` and ` M tests/demo3_run_request_draft.py`. Both+pins | 27 | `115 passed in 298.85s (0:04:58)` |
| L, no R | L ea982a9b (ledger alone, on K). `K..HEAD` files: the ledger only; `K..T` 0. Both | 26 | `113 passed in 308.08s (0:05:08)` |
| R dated 2026-11-01 | R 6ad3f391, one parent L, record alone, `PERFORMED`, 0 record problems, 0 CR; `git diff --quiet HEAD -- $REC` and `K HEAD -- src` both `EXIT=0`. Both+pins | 26 | `115 passed in 339.40s (0:05:39)` |
| D (past R) | on R: 46-08-SUMMARY.md (3b6b4a30); S later planning writes (f9e3565a); U the swap committed (f98095a9); T comment-only (f6ed3ac0); plus an uncommitted 44-VERIFICATION.md edit. Both | 25 | `113 passed in 532.26s (0:08:52)` |
| E | D, then V 42413d42 (four value changes). Both | 25 | `113 passed in 549.69s (0:09:09)` |
| E2 | D, then V2 027f1a7f (`REFUSAL_CODES[:-1]`). Both | 25 | `113 passed in 550.18s (0:09:10)` |
| E3 | D, then V3 08413072 (rename of `STOP_CODES`). Both | 25 | `113 passed in 586.38s (0:09:46)` |
| E3b | D, then V3b 5240a22c (rename of `APPLICABILITY_FILE_CODES`). Both | 25 | `113 passed in 1886.77s (0:31:26)` (slow host, no failure) |
| E4 | D, then V4 a46322be (rename of `STATES`, two src readers updated). Both | 25 | `113 passed in 599.04s (0:09:59)` |
| F | D, with V's four appends uncommitted; reverted by bytes afterwards. Both | 29 | `113 passed in 1149.73s (0:19:09)` |
| decline + SUMMARY | branch at L, mirror restored; NOT PERFORMED SUMMARY alone, ac26e88c. Both | 26 | `113 passed in 603.78s (0:10:03)` |
| decline + STATE | then STATE.md alone, a8227922. Both | 26 | `113 passed in 635.29s (0:10:35)` |
| R dated 2026-01-01 | branch at L; R dated SYNTHETIC_PROVENANCE_DATE, 991d4628; gate file | 26 | `1 failed, 62 passed in 122.66s (0:02:02)`, refused (`test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`) |
| R relayed | branch at L; provenance relayed by a subagent, e11a77f8; gate file | 26 | `4 failed, 59 passed in 95.46s (0:01:35)`, refused |
| R with agent prose | branch at L; one agent sentence after `**Option selected`, 5f00a062; gate file | 26 | `4 failed, 59 passed in 96.85s (0:01:36)`, refused |
| R malformed | branch at L; one `**Question as asked:**` line removed, d6e535bf; gate file | 26 | `4 failed, 59 passed in 101.19s (0:01:41)`, refused |
| R after a SUMMARY | branch at L; SUMMARY 8247b315, then R on it, ef639008; gate file | 26 | `4 failed, 59 passed in 100.26s (0:01:40)`, refused (`test_the_ruling_commit_follows_the_freeze_ledger_commit` among the 4) |
| R crowded with STATE | branch at L; record and STATE.md in one commit, 1831bb2e; gate file | 26 | `4 failed, 59 passed in 108.47s (0:01:48)`, refused (same 4 as after a SUMMARY) |

In the relayed, prose and malformed rows, the 4 failures are the record test plus
`test_the_k_and_r_tests_hold_over_a_ruled_head`, `test_the_k_and_r_tests_hold_after_a_decline` and
`test_the_decline_rehearsal_is_load_bearing`. That is the same set as round 7.

---

_Reviewed: 2026-11-03T22:00:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
