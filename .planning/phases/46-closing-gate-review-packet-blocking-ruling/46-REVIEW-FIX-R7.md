---
phase: 46-closing-gate-review-packet-blocking-ruling
fixed_at: 2026-11-03
review_path: .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-R7.md
iteration: 7
fix_scope: R46-18 (WR46R7-01, WR46R7-02, reword both) and R46-19 (IN46R7-01, IN46R7-02, state both as limits)
findings_in_scope: 4
fixed: 4
skipped: 0
status: all_fixed
base: 5e723964b0
head_before_this_file: 74b2f42c21
clone_sequence: incomplete (stopped by the host for low memory after row A)
---

# Phase 46: Code Review Fix Report, round 7

**Source review:** `46-REVIEW-R7.md` (round 7, committed at 728a5bc78f).
**Rulings:** R46-18 (reword both Warnings, then round 8) and R46-19 (state both Info items as
limits), as recorded verbatim in `46-RULINGS-EXECUTE.md`. This file records what was changed. It
is not a ruling, and it authors none.

**Summary:** 4 findings, 4 commits before this file, one per finding. No fix-up commit.

- Both Warnings are reworded in the packet, text only. `ID_SHAPES`, `HEADING_SHAPES`,
  `unmeasured_number_problems` and `RULING_CLAIM_RE` are byte-unchanged.
- Both Info items are docstring statements in `_bound_plant`. No code changed.
- The packet changes twice, in the two Warning commits. Each was re-rendered after staging
  (stage, `write_packet()`, commit).
- **The clone sequence did not complete.** The host stopped it for low memory after row A. See
  "The state sequence in a scratch clone" below. Rows 07a to decline + SUMMARY, and the refused-R
  rows, are not measured in this round.

The RED and GREEN lines are verbatim in `46-RED-OBSERVATIONS.md`. That file was only appended to
(145 lines added, 0 removed). It holds no carriage return and no `**Freeze commit K:**` line.

## Disposition by id

| Id | Disposition | Commit | RED | GREEN (packet file before the commit; gate file at the commit) |
|----|-------------|--------|-----|-------|
| WR46R7-01 | fixed (text and its pin; the test now checks each width against its regex) | f65abfebd9 | `1 failed in 0.75s` (17 phrases missing); width legs in memory: `1 failed in 4.00s` (widened), `1 failed in 3.40s` (narrowed) | `5 passed in 54.02s` (nodes); `50 passed in 304.31s (0:05:04)`; `63 passed in 81.94s (0:01:21)` |
| WR46R7-02 | fixed (text and its pin; the test now checks each stated class against `RULING_CLAIM_RE`) | b8586d904c | `1 failed in 9.70s` (`does not catch, among others:`); class leg in memory: `1 failed in 9.40s` (`['second person']`) | `5 passed in 64.04s (0:01:04)` (nodes); `50 passed in 322.76s (0:05:22)`; `63 passed in 84.80s (0:01:24)` |
| IN46R7-01 | stated (R46-19), docstring only | acd9e58d84 | none: no check added | `50 passed in 331.67s (0:05:31)`; `63 passed in 88.98s (0:01:28)` |
| IN46R7-02 | stated (R46-19), docstring only | 74b2f42c21 | none: no check added | `50 passed in 325.86s (0:05:25)`; `63 passed in 90.02s (0:01:30)` |

After every edit, the line-length regression test read `8 passed`.

## Packet bytes

| After | sha256 | Change |
|-------|--------|--------|
| 5e723964b0 (base) | `417407f1458ed5f0f97f142a6c16af8827e3dfa104b7d640bbbdc232a5b3b44e` | |
| f65abfebd9 (WR46R7-01) | `f9c6483a2dde0e981dc43514046bea02a8d0341a5f11d75a44a1712d3e2847d5` | one line (`1 1`) |
| b8586d904c (WR46R7-02) | `7320cc513731a6c06a9d36f0462ceb89fda585eda7efc7596fee2264d0f817c2` | one line (`1 1`) |
| acd9e58d84, 74b2f42c21 | `7320cc513731a6c06a9d36f0462ceb89fda585eda7efc7596fee2264d0f817c2` | none: test file only |

The new packet holds 0 CR. Neither new statement adds a character outside ASCII.

## What changed, by id

### WR46R7-01: each number-sweep width in words

- `NUMBER_SWEEP_LIMITS` keeps its round-5 sentence. Its second sentence is reworded:
  - every width is stated in words, as its regex has it, not as one letter per digit;
  - the finding shape's optional capital before its closing digits is stated;
  - this phase's review id shape is stated as measured over the `46-REVIEW*.md` finding
    headings: 78 headings `LLNNLN-NN` and 30 `LLNN-NN` (L a capital, N a digit). The text gives
    this in words: "two capitals, two digits, optionally a capital and one digit, a hyphen and
    two digits";
  - the three heading shapes are stated;
  - both lists say "among others".
- **Pin change, disclosed.** `ID_SHAPE_WORDS` in `tests/test_v6_closing_packet.py` is a Phase 46
  pin. It is changed before K to the new phrases, and joined by `HEADING_SHAPE_WORDS` and
  `LIMIT_SCOPE_WORDS`, 17 phrases in all. No assertion of a test from before Phase 46 changed.
- **More than phrase presence.** `_width_problems` takes each `ID_SHAPES` and `HEADING_SHAPES`
  entry and checks two things through `unmeasured_number_problems`:
  - tokens at the stated widths (`ID_SHAPE_WIDTHS`, `HEADING_WIDTHS`) are removed whole by that
    regex (`re.fullmatch`) and pass the sweep;
  - tokens just past the stated widths are reported.

  The covered tokens include this phase's review ids, `CR46R7-01` and `CR46-01`.
- **Load-bearing legs,** in memory through the `monkeypatch` fixture parameter:
  - the statement cut to its first sentence reports all 17 phrases missing;
  - the Phase regex widened to three digits reports `Phase 123` as skipped past the statement;
  - the Phase regex narrowed to one digit reports `Phase 12` as a stated width not skipped;
  - after each `monkeypatch.undo()`, nothing is reported.

  The width assertion's own RED was taken with the plug-in `fix-r7\plug\r7fix_widen.py`
  (scratchpad, writes no file).

### WR46R7-02: the ruling-claim sweep's measured misses

- `CLAIM_SWEEP_LIMITS` now says "does not catch, among others:". It adds the classes round seven
  measured, in abstract terms, with no example claim sentence:
  - another subject;
  - long gaps;
  - the verb before the developer without by;
  - a full stop between them;
  - any other look-alike or invisible character.
- `CLAIM_LIMIT_WORDS` gains 8 phrases. The 9 from round 6 are kept.
- **More than phrase presence.** `CLAIM_LIMIT_FORMS` holds one planted claim per stated class (16
  claims). They are in the test file only, never in the packet, and their non-ASCII characters are
  written as `\u` escapes. `_caught_limit_forms` reports a class when its phrase is missing from
  the statement or when `RULING_CLAIM_RE` catches its claim. The plain control
  `The developer accepted the service.` is asserted to be caught.
- **Load-bearing leg:** `RULING_CLAIM_RE` set to `\w` reports every class. After
  `monkeypatch.undo()`, none is reported. The class assertion's own RED was taken with the plug-in
  `fix-r7\plug\r7fix_claim.py`, which widens the sweep to a second-person subject.
- **Disclosed: the RED preceded two byte-only edits of the test file.** The Edit tool wrote five
  non-ASCII characters literally, and they were rewritten as escapes. One tuple entry was also
  wrapped for ruff ISC004. This is recorded in the ledger.

### IN46R7-01 and IN46R7-02: stated in `_bound_plant`'s docstring

- IN46R7-01: from K on, the plant hides a shadowing lifecycle module (the T-1-28 case), so this
  test then proves `_bound_problem`'s logic only. The packet values come from K's tree, whose
  binding is `test_k_values_are_bound_to_ks_own_tree`'s.
- IN46R7-02: the plant covers the lifecycle file only. From K on, an uncommitted edit of
  `tests/v6_closing_gate.py` turns this test red until the edit is committed. It fails closed.

### Both new statements pass every sweep

Each holds 0 decimal digits and 0 non-ASCII characters. In memory, each of these sweeps gives `[]`
(`fix-r7\probe_draft.py`):

- the number sweep;
- the ruling sweep (`ruling_text_problems`, with CLAUDE.md at the opening commit);
- `RULING_CLAIM_RE`;
- the assessment sweep.

On the re-rendered packet, `test_the_committed_packet_passes_every_sweep` and
`test_each_packet_sweep_is_load_bearing` passed at each Warning commit.

## The state sequence in a scratch clone

- **Clone.** A fresh `git clone --shared --no-checkout` of 74b2f42c21, the final fix commit, under
  `scratchpad\fix-r7\clone`. Settings: `core.longpaths true`, `core.autocrlf false`. The origin
  remote was removed (`git remote -v` count 0, and 0 again at cleanup).
- **S13 mirror.** Explicit paths only. Porcelain count 26, `CLAUDE.md` `0555b210...3ee2`, the
  draft `124adcc7...2e05`.
- **Driver.** `fix-r7\driver.sh`, adapted from review-r7's. Every switch goes through `sw()`. If
  the switch is refused, `sw()` restores the mirror from HEAD's blobs and retries once. It stops
  the whole driver if the switch fails or lands on another branch or HEAD.

| Step | State in the clone | Porcelain | Result (pytest's final line) |
|------|--------------------|-----------|------------------------------|
| A | before K: 74b2f42c21 unchanged; both files | 26 | `113 passed in 414.07s (0:06:54)` |
| 07a | 46-07 Task 1: c1e51800 (estimates and ledger); both files | 26 | **not evidence:** `47 failed, 66 passed in 118.52s (0:01:58)`, all 47 from git subprocesses failing to start (see below) |
| 07b to decline + SUMMARY; the six refused-R rows | | | **not measured** |

**Why the sequence stopped.** During row 07a the host ran critically low on memory, and Claude
Code stopped the background shell that ran the driver.

- **Row 07a is not evidence.** Every one of its 47 failures is a git subprocess that failed to
  start: exit `3221225794`, that is `0xC0000142`, a DLL initialisation failure. This is the
  same host condition that review round 7 saw (`GitReadError` on an object that exists). It is
  not a test assertion.
- **The driver had survived the stop.** It went on to commit 07b and start its pytest. To honour
  the stop, I ended the driver and its pytest child. The venv pytest count then read 0.
- **I did not restart it.** The harness directs that a stopped command is not started again
  without being asked.
- **Cleanup.** The junction was removed with `rmdir` (`repo venv ok 3.12.10`) and the clone was
  deleted. `%TEMP%` holds no `v6t-*` or `v6-frozen-*` entry.

**What this round's changes reach.** Only the two limit statements, their pins and tests, and
one docstring changed. Review round 7 measured every row of the sequence green at 51e3576f3e. That
does not stand in for this round's rows. They remain to be run, for example by review round 8.

## Checks held after every commit

- The porcelain count was 268 (N0).
- `git show --name-status --format= HEAD` listed exactly the finding's files.
- No commit message contained a tracking-helper string.
- Lint and shape, on the edited files only:
  - `ruff check` passed;
  - `_reach_offenders` gave `{}`;
  - the widest line was 100 columns;
  - neither edited file holds a tab, a CR or a non-ASCII byte.
- `46-CHECKPOINT-CLOSING-GATE.md` is byte-unchanged (`a6f7e0a3...0515`) and is still the unruled
  skeleton.
- `git diff --quiet 5e723964b0 HEAD -- src schemas CLAUDE.md .gitignore pyproject.toml` printed
  `EXIT=0`.
- S13 held:
  - `CLAUDE.md` is `0555b210...3ee2`;
  - the draft is `124adcc7...2e05`;
  - both read ` M`;
  - `git diff --quiet ba327723bc HEAD -- CLAUDE.md` printed `EXIT=0`.
- **Guard.** One command was denied: a `ps | grep python` pattern matched the bare-python rule. It
  was rerun without that pattern. No other command was denied.

## Final runs

As the brief directs, this file is committed last. The final runs, one file at a time at the last
fix commit's code, follow that commit. They are reported to the orchestrator, not here.

---

_Fixed: 2026-11-03_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 7_
