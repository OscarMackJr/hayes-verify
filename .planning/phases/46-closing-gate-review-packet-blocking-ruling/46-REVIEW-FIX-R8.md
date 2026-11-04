---
phase: 46-closing-gate-review-packet-blocking-ruling
fixed_at: 2026-11-03
review_path: .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-R8.md
iteration: 8
fix_scope: R46-20 (WR46R8-01, fix, light round 9) and R46-21 (IN46R8-01, IN46R8-02, IN46R8-03, fix all three)
findings_in_scope: 4
fixed: 4
skipped: 0
status: all_fixed
base: 157060890e
head_before_this_file: b41698b0e2
clone_sequence: not run (R46-20 chose the light round)
---

# Phase 46: Code Review Fix Report, round 8

**Source review:** `46-REVIEW-R8.md` (round 8, committed at c4cf89e50a).
**Rulings:** R46-20 ("Fix, light round 9 (Recommended)") and R46-21 ("Fix all three"), as
recorded verbatim in `46-RULINGS-EXECUTE.md`. This file records what was changed. It is not a
ruling, and it authors none.

**Summary:** 4 findings, 4 commits before this file, one per finding. No fix-up commit.

- The Warning and IN46R8-02 are rewordings of the packet's two limit statements, text only, each
  with its Phase 46 pin and new test forms. `ID_SHAPES`, `HEADING_SHAPES`,
  `unmeasured_number_problems`, `_SENTENCE_GAP` and `RULING_CLAIM_RE` are byte-unchanged.
- IN46R8-01 and IN46R8-03 change the test file only.
- The packet changes twice, in the WR46R8-01 and IN46R8-02 commits. Each was re-rendered after
  staging (stage, `write_packet()`, commit). In every commit, a second render with the whole
  commit staged gave the same sha256.
- **No clone sequence was run.** R46-20 chose the light round.

The RED and GREEN lines are verbatim in `46-RED-OBSERVATIONS.md`. That file was only appended to
(117 lines added, 0 removed). It holds no carriage return and no `**Freeze commit K:**` line.

## Disposition by id

| Id | Disposition | Commit | RED | GREEN (packet file before the commit; gate file at the commit) |
|----|-------------|--------|-----|-------|
| WR46R8-01 | fixed (both clauses qualified, their pin, three missed forms and three caught controls) | 2a9b72f144 | `1 failed in 8.69s` (the qualified phrase missing) | `5 passed in 60.92s (0:01:00)` (nodes); `50 passed in 280.38s (0:04:40)`; `63 passed in 72.45s (0:01:12)` |
| IN46R8-01 | fixed (six tokens past the letter bounds, six in-memory widening legs) | 1a642285c5 | in memory, plug-in `fix-r8\plug\r8fix_tokens.py`: `1 failed in 11.37s` | `2 passed in 34.22s` (nodes); `50 passed in 296.85s (0:04:56)`; `63 passed in 75.40s (0:01:15)` |
| IN46R8-02 | fixed (reworded to one or more digits, its pin, `CR46R10-01` covered) | 346db36d6c | `1 failed in 0.87s` (the reworded phrase missing) | `5 passed in 74.55s (0:01:14)` (nodes); `50 passed in 299.57s (0:04:59)`; `63 passed in 75.01s (0:01:15)` |
| IN46R8-03 | fixed (empty References passed; no check added) | b41698b0e2 | none: no check added | `1 passed in 0.69s` (node); `50 passed in 275.65s (0:04:35)`; `63 passed in 75.64s (0:01:15)` |

After every edit, the line-length regression test read `8 passed`.

**Disclosed: the gate file is measured at the commit, as in round 7.** Once, before the
WR46R8-01 commit, the gate file was run with that finding's changes staged but not committed. It
read `4 failed, 59 passed in 48.62s`; the two names shown were
`test_the_k_and_r_tests_hold_after_a_decline` and `test_the_decline_rehearsal_is_load_bearing`.
At the commit, the same file read `63 passed in 72.45s (0:01:12)`. Every later gate-file line in
this table was taken at its commit.

## Packet bytes

| After | sha256 | Change |
|-------|--------|--------|
| 157060890e (base) | `7320cc513731a6c06a9d36f0462ceb89fda585eda7efc7596fee2264d0f817c2` | |
| 2a9b72f144 (WR46R8-01) | `5806d698486e33873fb5a84b0ce44ea94827cebf9195db831ad5a02f2b2d83eb` | one line (`1 1`) |
| 1a642285c5 (IN46R8-01) | `5806d698486e33873fb5a84b0ce44ea94827cebf9195db831ad5a02f2b2d83eb` | none: test file only |
| 346db36d6c (IN46R8-02) | `df0901b366c4b9cccc2ef44d3e9aa49bcf2e0bf336ba1942aa969a1517a852a4` | one line (`1 1`) |
| b41698b0e2 (IN46R8-03) | `df0901b366c4b9cccc2ef44d3e9aa49bcf2e0bf336ba1942aa969a1517a852a4` | none: test file only |

The new packet holds 0 CR. Its count of non-ASCII bytes is 78, as at the base. Neither changed
line holds a digit or a character outside ASCII.

## What changed, by id

### WR46R8-01: the full-stop and look-alike clauses state only what is missed

- `CLAIM_SWEEP_LIMITS` now reads, verbatim:

  > The ruling-claim sweep over agent-prepared lines does not catch, among others: a claim made
  > with a noun, such as decision, choice, approval or sign-off; a claim naming developers in the
  > plural; a claim whose subject is not the word developer, such as one in the second person or
  > one naming the owner or the user; a long gap between the developer and the verb, or between a
  > passive verb and by; a verb placed before the developer without by; a semicolon, or a full
  > stop followed by a space or a line end, between the developer and the verb; a verb outside its
  > list; or a soft hyphen, a modifier-letter apostrophe or any other look-alike or invisible
  > character inside the word developer or its possessive, inside the verb, or inside ruling or
  > by.

  The packet line is the same text on one line.
- **The full-stop clause.** A full stop followed by a word character is spanned by
  `_SENTENCE_GAP` (`\.(?=\w)`), so the clause now names only a full stop followed by a space or
  a line end.
- **The look-alike clause.** It now names only a character inside the word developer or its
  possessive, inside the verb, or inside ruling or by. "Its possessive" is stated because the
  round-7 forms with a modifier-letter apostrophe and with a prime sit between developer and its
  s.
- **Pin change, disclosed.** `CLAIM_LIMIT_WORDS` is a Phase 46 pin. Two phrases were replaced by
  three, before K. No assertion of a test from before Phase 46 changed.
- **Missed forms.** `CLAIM_LIMIT_FORMS` gains three, each passed by the sweep:
  - a full stop then a line end;
  - a look-alike inside ruling;
  - a look-alike inside by.

  The full-stop entry's key now names "a full stop followed by a space".
- **Caught controls.** `CLAIM_CAUGHT_FORMS` sits beside the two clauses. Each entry is asserted
  caught by `RULING_CLAIM_RE` through `_missed_caught_forms`:
  - `The developer.Accepted as built.`;
  - "service" with a Cyrillic e;
  - "service" with a soft hyphen.

  Non-ASCII characters are written as `\u` escapes, and the test file holds no non-ASCII byte.
- **Load-bearing legs,** in memory through the `monkeypatch` fixture parameter:
  - the sweep recompiled with `|\.(?=\w)` removed from its gap reports the full-stop control
    only;
  - a sweep that matches nothing reports all three;
  - after each `monkeypatch.undo()`, none is reported.

### IN46R8-01: a token past each letter class, case and lower bound

- `ID_SHAPE_WIDTHS` gains one "outside" token per bound the review named. Each is reported by
  the sweep today:
  - `AB12-XY3`, past the finding shape's optional capital;
  - `A-12`, past two to eight capitals;
  - `X12-34`, past D or R;
  - `T-1-2Z`, past an optional small letter;
  - `phase 12`, past Phase;
  - `ABCDEF1`, past a lower-case hex token.
- **Widening legs (`WIDENINGS`),** in memory only, no on-disk disarm. They cover the five
  widenings review round 8 measured green, plus the lower bound widened to one capital:
  - `[A-Z]?` to `[A-Z]{0,2}` in the finding shape;
  - `{2,8}` to `{1,8}`;
  - `[DR]` to `[A-Z]`;
  - `[a-z]?` to `[a-zA-Z]?`;
  - `Phase` made case-insensitive;
  - the hex shape made case-insensitive.

  Each turns `_width_problems()` red with exactly its token. The lower bound also gives
  `stated width not skipped: T-12-345a`, as the review predicted. After each
  `monkeypatch.undo()`, nothing is reported.
- **RED.** The plug-in `fix-r8\plug\r8fix_tokens.py` (scratchpad, writes no file) drops the six
  tokens before the test runs, so the first widening leg fails.

### IN46R8-02: the review-id clause holds for any round number

- **The reword the brief prefers.** The clause now says "two capitals, two digits, optionally a
  capital and one or more digits, a hyphen and two digits". That matches the finding shape's
  `[A-Z0-9]*`, so the clause stays true from round ten on. No new test re-reads the headings.
- **Measured.** I read 62 distinct `### ID:` finding headings across the `46-REVIEW*.md` files.
  0 fall outside the reworded form.
- **Pin change, disclosed.** `LIMIT_SCOPE_WORDS` is a Phase 46 pin. Its review-id phrase is
  replaced by two phrases, to stay within 100 columns. `CR46R10-01` joins the finding shape's
  covered tokens.

### IN46R8-03: the width probe runs no git

- `_width_problems` passes `p.References(frozenset(), frozenset(), frozenset())` as `known`. No
  probe line holds a code span, so the result is the same.
- **Measured in memory** by `fix-r8\nogit.py` (scratchpad), over one `_width_problems()` call,
  counting `p.references` calls and subprocesses started:

  | Test file | Result | Calls |
  |-----------|--------|-------|
  | HEAD's blob before the change, as a scratch copy | `[]` | `{'references': 56, 'subprocess': 58}` |
  | after the change | `[]` | `{'references': 0, 'subprocess': 0}` |

### Both changed statements pass every sweep

Each holds 0 decimal digits and 0 non-ASCII characters. In memory, each of these gives `[]` or
no match:

- the number sweep;
- `RULING_CLAIM_RE`.

On the re-rendered packet, `test_the_committed_packet_passes_every_sweep` and
`test_each_packet_sweep_is_load_bearing` passed before both packet-changing commits, by node id,
and again in each packet-file run.

## Checks held after every commit

- The porcelain count was 268 (N0).
- `git show --name-status --format= HEAD` listed exactly the finding's files.
- Lint and shape, on the edited files only:
  - `ruff check` passed;
  - the widest line was 100 columns;
  - neither edited test file holds a tab, a CR or a non-ASCII byte.
- `46-CHECKPOINT-CLOSING-GATE.md` is byte-unchanged (`a6f7e0a3...0515`) and is still the unruled
  skeleton.
- `git diff --quiet 157060890e HEAD -- src schemas CLAUDE.md .gitignore pyproject.toml` printed
  `EXIT=0`.
- S13 held:
  - `CLAUDE.md` is `0555b210...3ee2`;
  - the draft is `124adcc7...2e05`;
  - both read ` M`;
  - `git diff --quiet ba327723bc HEAD -- CLAUDE.md` printed `EXIT=0`.
- Every line removed from the two test files is a Phase 46 pin, a Phase 46 statement or a
  Phase 46 comment.
- **Guard.** No command was denied.

## Final runs

As the brief directs, this file is committed last. Each gate-file line in the table above was
taken at its fix commit. The packet-file lines were taken before each commit, with that commit's
code in the working tree.

---

_Fixed: 2026-11-03_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 8_
