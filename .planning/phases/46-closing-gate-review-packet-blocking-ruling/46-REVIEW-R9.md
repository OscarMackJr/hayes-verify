---
phase: 46-closing-gate-review-packet-blocking-ruling
reviewed: 2026-11-03T23:30:00Z
round: 9
depth: light
head: 86c667e48f
files_reviewed: 3
files_reviewed_list:
  - tests/v6_closing_packet.py
  - tests/test_v6_closing_packet.py
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md
findings:
  critical: 0
  warning: 0
  info: 3
  total: 3
status: issues_found
---

# Phase 46: Code Review Report, round 9 (light)

**Reviewed:** 2026-11-03, HEAD 86c667e48f
**Depth:** light, per R46-20 ("Fix, light round 9 (Recommended)"). The scope is the round-8 fix
diff only: `git diff 157060890e 86c667e48f -- tests/v6_closing_packet.py
tests/test_v6_closing_packet.py 46-REVIEW-PACKET.md`. I also read the sweep code the two reworded
sentences describe (`ID_SHAPES`, `RULING_CLAIM_RE`, `_SENTENCE_GAP`,
`tests/v6_closing_packet.py:1273-1439`). **No clone rehearsal was run.** The light round
excludes it.
**Files Reviewed:** 3
**Status:** issues_found (Info only)

## Summary

I measured every figure below with `./.venv/Scripts/python.exe`. I did not edit, stage or commit
any tracked file. The porcelain count was 268 before this file. Probe outputs are in the session
scratchpad under `r9\`: `probe_r9.py`, `probe_r9.txt`, `packet.txt`, `gate.txt` and `lint.txt`.
Every disarm was done in memory only, by rebinding module attributes inside one process.

**No Critical and no Warning.** That makes five rounds in a row with no Critical. Both reworded
statements are true of the code, under the same reading that rounds 7 and 8 applied. The three
Info items concern how precise the statements are and how far the new controls reach. None of
them affects a value, a record or a ruling.

**The K/R logic was not touched.** `git diff --quiet 157060890e 86c667e48f --
tests/v6_closing_gate.py tests/test_v6_closing_gate.py src schemas` printed `EXIT=0`. In
`tests/v6_closing_packet.py`, the diff changes only the two string constants
`NUMBER_SWEEP_LIMITS` and `CLAIM_SWEEP_LIMITS`, and the comments beside them. `ID_SHAPES`,
`HEADING_SHAPES`, `_SENTENCE_GAP`, `RULING_CLAIM_RE` and `unmeasured_number_problems` are
byte-unchanged.

### Round 8 is closed

- **WR46R8-01: closed.** Both clauses are now qualified, and each one is true of the code:
  - `A note from the developer. Accepted as built.` and the same text with a line break in
    place of the space both give no match. `The developer.Accepted as built.` is caught.
  - A Cyrillic letter or a soft hyphen inside "service" is caught.
  - A Cyrillic letter inside "developer", inside the verb, inside "ruling" or inside "by"
    passes, where that word is the one the claim depends on (`probe_r9.txt`).

  The two new caught controls for the full stop are load-bearing. The "stopping" mutant (the
  sweep with `|\.(?=\w)` removed) turns `_missed_caught_forms()` red for that clause only. The
  look-alike controls are weaker than the clause they pin: IN46R9-02.
- **IN46R8-01: closed.** I disarmed each of the six new outside tokens in memory: the token was
  removed from `ID_SHAPE_WIDTHS` and its `WIDENINGS` mutant applied. In every case the leg's
  expected list no longer matches, so the leg would fail:
  - `AB12-XY3`, `X12-34`, `T-1-2Z`, `phase 12` and `ABCDEF1` each give `[]`;
  - `A-12` gives only `stated width not skipped: T-12-345a`.

  After each one was restored, `_width_problems()` gave `[]` again. Letter classes and cases
  outside the six named bounds are still unprobed: IN46R9-03.
- **IN46R8-02: closed.** The clause says "optionally a capital and one or more digits", which
  matches the finding shape's `[A-Z0-9]*`. I read 62 distinct `### ID:` headings across
  `46-REVIEW*.md`. All 62 fit the stated form, and the finding shape removes each one whole.
  `CR46R10-01` is now a covered token. This file's own ids (`IN46R9-NN`) also fit the form.
- **IN46R8-03: closed.** Over one `_width_problems()` call I counted calls to `p.references` and
  `subprocess.Popen`. Both counts were 0 (`{'sub': 0, 'ref': 0}`).

### Both statements pass every sweep

`NUMBER_SWEEP_LIMITS` and `CLAIM_SWEEP_LIMITS` each hold 0 digits and 0 non-ASCII characters.
Each one gives `[]` from the number sweep and no match from `RULING_CLAIM_RE`. Each is a line of
the committed packet on disk. The packet's sha256 is `df0901b3...52a4`, the value the fix report
gives for 346db36d6c.

### Nothing new reads HEAD, git or a file that changes after K

These are the new names:

- `WIDENINGS` and `_PAST` are module constants. The `WIDENINGS` loop rebinds `p.ID_SHAPES` in
  memory and undoes it.
- `CLAIM_CAUGHT_FORMS` and `_missed_caught_forms` read only `p.CLAIM_SWEEP_LIMITS` and
  `p.RULING_CLAIM_RE`. Both are module constants.
- `_width_problems` now passes an empty `References`, so it reads no git at all. That removes a
  dependence on HEAD; it adds none.

The only file read in either changed test is `_committed_bytes()`, in
`test_the_packet_states_the_claim_sweep_limits`. It was already there before this diff. No new
leg depends on a commit, a branch, a date or a working file. So no ordinary later commit, and
none of K, L, R or a decline, can turn a new leg red.

### The fixer's staged-but-uncommitted `4 failed, 59 passed` is the known fail-closed behaviour

`tests/test_v6_closing_gate.py:1693` (`test_the_packet_and_record_on_disk_are_their_committed_copies`)
asserts that the packet on disk equals its HEAD blob. With WR46R8-01 staged, the re-rendered
packet differed from HEAD, so that test fails directly.

The same test is the first entry of `SIM_TESTS` (`:1714-1725`). `_sim_failures()` re-runs it
inside three tests:

- `test_the_k_and_r_tests_hold_over_a_ruled_head`;
- `test_the_k_and_r_tests_hold_after_a_decline`;
- `test_the_decline_rehearsal_is_load_bearing`.

Each of the three asserts `{}`, or an exact list, so each fails too. That gives exactly 4. The
set is the one that review rounds 7 and 8 recorded for the refused-R rows, less the record test,
which passes here because the record was untouched.

The failure clears at the commit: my run of the gate file at HEAD read 63 passed. This is the
same class as IN46R5-02 and IN46R7-02, where a Phase 46 file is red until it is committed. It is
not a new defect.

## Runs (one at a time, at HEAD 86c667e48f)

| File | Result (pytest's final line) |
|------|------------------------------|
| `tests/test_v6_closing_packet.py` | `50 passed in 267.31s (0:04:27)` |
| `tests/test_v6_closing_gate.py` | `63 passed in 71.02s (0:01:11)` |
| `tests/test_lint_line_length_regression.py` | `8 passed in 2.73s` |

## Info

### IN46R9-01: each claim-limit clause holds per branch, and the full-stop clause omits other punctuation

**File:** `tests/v6_closing_packet.py:1540-1550` (`CLAIM_SWEEP_LIMITS`)

**Issue:** Two precision points. Both are covered by "among others", and both are conservative
(the sweep catches more than the statement says, or misses something the statement does not
list).

- **The look-alike clause holds per branch.** A look-alike inside "its possessive" or inside
  "ruling" defeats only the `developer's ruling is|was` branch. The developer-then-verb branch
  takes the possessive as optional, so it still fires if a listed verb follows. Two examples
  that are caught:
  - `The developer\u2032s team accepted the service.` (a prime in the possessive);
  - `The developer's rul\u0456ng: accepted.` (a Cyrillic letter in "ruling").

  In the same way, a look-alike in the verb is caught by the first branch:
  `The developer's ruling is acc\u0435pted.` gives `The developer's ruling is`. Every clause in
  the sentence has this per-branch reading, which rounds 7 and 8 accepted. So this is not a
  false statement, but a reader could take the clause as universal.
- **The full-stop clause omits other punctuation.** "A full stop followed by a space or a line
  end" leaves out a full stop followed by any other non-word character. Each of these passes:
  - `The developer (see the note.) accepted the service.`
  - `The developer said "fine." and accepted the service.`

  A bare look-alike inside "is" or "was" (`The developer's ruling \u0456s Accept as built.`)
  also passes, and is not listed.

**Fix:** Optional. Either say "a full stop not followed by a letter or digit", or leave the
omission to "among others". If a fixer touches the look-alike clause, it could add "where the
claim depends on that word". Nothing needs to change for the gate.

### IN46R9-02: the look-alike caught controls place the look-alike after the match, so they bind no gap position

**File:** `tests/test_v6_closing_packet.py:393-397, 438-449` (`CLAIM_CAUGHT_FORMS`)

**Issue:** Both look-alike controls put the character in "service". That is after the matched
span `The developer accepted`, so any sweep that matches developer-space-verb catches them,
whatever it does with non-ASCII text. The clause they pin implies something stronger: a
look-alike in a word *between* the developer and the verb is still caught. That is true today:
`The developer, after r\u0435view, accepted the service.` is caught.

No control covers that position. I tested a mutant in memory: `_SENTENCE_GAP`'s `[^.;\n]`
narrowed to ASCII only. Under it, the gap form is missed, which makes the clause false. Yet
`_missed_caught_forms()` and `_caught_limit_forms()` both still give `[]`. The only disarm legs
are "stopping" and "match nothing", and both bind the full-stop control alone. The disarm for
"match nothing" is trivially red.

**Fix:** Move the look-alike into the gap in both controls, for example
`The developer, after r\u0435view, accepted the service.` and
`The developer, after re\u00adview, accepted the service.`. Then add the ASCII-only gap mutant as
a disarm leg, asserting that it reports exactly the look-alike clause.

### IN46R9-03: letter classes and cases outside the six named bounds are still unprobed

**File:** `tests/test_v6_closing_packet.py:238-275` (`ID_SHAPE_WIDTHS`, `WIDENINGS`)

**Issue:** IN46R8-01 named six bounds, and the fix binds those six. The same class of gap
remains for other stated letter bounds. Each of these in-memory widenings of `p.ID_SHAPES`
leaves `_width_problems() == []`, and each would make a clause of `NUMBER_SWEEP_LIMITS` false
(`probe_r9.txt`):

- DEMO's optional capital widened to `[A-Z]{0,2}` ("an optional capital");
- the version prefix widened to `[vV]` ("v");
- the threat prefix widened to `[Tt]` ("T");
- SHARD made case-insensitive;
- the finding shape's middle `-[A-Z]{2}` widened to `{2,3}` ("a hyphen and two capitals");
- the finding shape's opening widened to `[A-Z]{2,3}` ("two capitals");
- the hex class widened to `[0-9a-g]` ("hex").

**Fix:** Optional. Add one outside token per bound, for example `DEMO-1XY`, `V1.2`, `t-1-2`,
`shard-12`, `AB12-CDE-34`, `ABC12-34` and `abcdeg1`. I checked in memory that the sweep
reports each of the seven today. Then pair each token with a `WIDENINGS` leg.

---

_Reviewed: 2026-11-03T23:30:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: light_
