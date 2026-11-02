---
phase: 46-closing-gate-review-packet-blocking-ruling
fixed_at: 2026-11-02T03:55:00Z
review_path: .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW.md
iteration: 1
fix_scope: R46-06 (CR46-01, CR46-02, WR46-01..WR46-07) and R46-07 (IN46-02..IN46-06 where small; IN46-01 left to plan 46-07)
findings_in_scope: 15
fixed: 13
skipped: 2
status: partial
base: 33c398aa71
head_before_this_file: 96171947e8
---

# Phase 46: Code Review Fix Report, round 1

**Source review:** `46-REVIEW.md` (round 1, committed at 2c64686256).
**Rulings:** R46-06 and R46-07, as recorded verbatim in `46-RULINGS-EXECUTE.md`. This file
records what was changed. It is not a ruling, and it authors none.

**Summary:** 15 findings. 2 Critical and 7 Warning are fixed, all of them. Of the 6 Info items, 4
are fixed (IN46-02, IN46-03, IN46-05, IN46-06) and 2 are not (IN46-01, IN46-04). 14 commits:
13 finding commits plus 1 packet re-render commit. This file is committed last.

The review's suggested fixes were treated as proposals. Each fix below was designed against the
code at 33c398aa71, closes the failure scenario the review reproduced, and adds a negative leg in
which the planted case is caught. Where the check is new, an in-memory disarm leg shows it is
load-bearing (`monkeypatch` fixture parameter, never `with ... as monkeypatch:`, never on disk).
Every RED is a test failing on its own assertion against a draft with the check absent; none is
an ImportError or a collection error. The RED and GREEN lines are verbatim in
`46-RED-OBSERVATIONS.md`, appended only (413 lines added, 0 removed).

## Disposition by id

| Id | Disposition | Commit(s) | RED | GREEN |
|----|-------------|-----------|-----|-------|
| CR46-01 | fixed | 88df23502f | `15 failed, 30 passed in 3.19s` | `45 passed in 3.21s` (gate file) |
| CR46-02 | fixed | b985fb9887 | `2 failed, 46 passed in 3.37s` | `48 passed in 3.36s` (gate file) |
| WR46-01 | fixed | 4ef042ac68 | `1 failed in 0.61s` (`DID NOT RAISE`) | `49 passed in 3.58s` (gate file) |
| WR46-02 | fixed | b6013495b4 | `2 failed in 0.82s` | `52 passed in 6.59s` (gate file) |
| WR46-03 | fixed | bddc64bff8 | `1 failed in 0.68s` | `53 passed in 6.48s` (gate file) |
| WR46-04 | fixed | 8ad85d7bcf | `2 failed in 46.42s` | `17 passed in 154.36s (0:02:34)` (packet file) |
| WR46-05 | fixed | 58de8c5ffd | `3 failed in 41.38s` | `19 passed in 174.18s (0:02:54)` (packet file) |
| WR46-06 | fixed | c423546ad3 | `1 failed, 1 passed in 5.47s`; `1 failed in 5.34s` | `21 passed in 285.97s (0:04:45)` (packet file) |
| WR46-07 | fixed | 5c0f833ef9 | `1 failed in 0.54s` | `22 passed in 284.74s (0:04:44)` (packet file) |
| IN46-01 | not fixed: left to plan 46-07 (R46-07) | none | n/a | n/a |
| IN46-02 | fixed | 0e301e84da | `1 failed in 0.65s` | `50 passed in 3.42s` (gate file) |
| IN46-03 | fixed | b221f41ae0 | `1 failed in 0.59s` (`DID NOT RAISE`) | `46 passed in 3.29s` (gate file) |
| IN46-04 | not fixed: not small (measured below) | none | n/a | n/a |
| IN46-05 | fixed | ea55457627 | `1 failed in 1.47s` | `23 passed in 291.87s (0:04:51)` (packet file) |
| IN46-06 | fixed | 96171947e8 | `1 failed in 1.66s` | `77 passed in 314.67s (0:05:14)` (both files) |
| (packet) | re-render after the gate-module fixes | accc9cebcf | n/a | `66 passed in 156.88s (0:02:36)` (both files) |

## What changed, by id

### CR46-01: a rehearsed form passed the gate as a ruling

`tests/v6_closing_gate.py` gains `rehearsal_problems(text)`. It reports:

- an answered item whose provenance is dated `SYNTHETIC_PROVENANCE_DATE` (`REHEARSAL_DATE_PROBLEM`);
- an answered item dated outside `[PHASE_OPENING_DATE, today]` (`DATE_WINDOW_PROBLEM`).
  `PHASE_OPENING_DATE = 2026-11-01` is the date of the context commit 67d7f1d1e5. "Today" is the
  later of the local and the UTC calendar date, because the UTC date already read 2026-11-02 while
  the local date was 2026-11-01;
- the `REHEARSAL_TEXT` tag anywhere (`REHEARSAL_TEXT_PROBLEM`).

`gate_problems(text)` appends these problems by default. `gate_problems(text, rehearsal=True)` is
the in-memory rehearsal's explicit reading and drops them. The committed-record check
(`_check_record_text`) asserts `rehearsal_problems(text) == []` on the record on disk. Its
parametrised twin reads each rehearsed form with `rehearsal=True`, then shows that the same form,
read as the record would be, is refused. The skeleton still gives 13 problems, as 46-08's verify
expects.

The failure scenario is now caught: `write_lf(CHECKPOINT_PATH, rehearse("all_accept"))` would turn
`test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` red, and `gate_problems` returns 13
`REHEARSAL_DATE_PROBLEM` entries for it. Planted dates `1900-01-01`, `2099-12-31` and `2026-10-31`
give 13 window problems each.

Disarm legs:

- `rehearsal_problems` disarmed lets `all_accept` pass;
- `SYNTHETIC_PROVENANCE_DATE` disarmed turns its problems into window problems;
- `PHASE_OPENING_DATE` disarmed as well silences them;
- `REHEARSAL_TEXT` disarmed silences the tag problem.

**Phase 46 test lines changed (none predates Phase 46):** 10 calls in
`test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` and
`test_gate_problems_is_load_bearing` now pass `rehearsal=True`, with the same expected values.
`_check_record_text` gained the keyword, and the twin calls it with `rehearsal=True`. This makes
the rehearsal path explicit. No expected value was loosened.

### CR46-02: lines before a ruled item's ruling heading were unchecked

`record_problems` compares a ruled item's lines before its ruling heading with `asked_head(item)`.
That is the skeleton's lines with the question and options lines in the form `apply_answers`
writes. Any difference is reported as `ASKED_HEAD_PROBLEM`. All six rows of the review's table are
planted in ACCEPT's block of `rehearse("all_accept")` and reported, and every rehearsed form still
passes. The disarm leg on `_ruled_head_problems` lets the planted prose pass `record_problems` and
`gate_problems`.

### WR46-01: write_skeleton overwrote a non-skeleton record

`write_skeleton` keeps its two refusals and adds a third: an existing file that is not the
skeleton byte for byte (`_is_skeleton_bytes`) raises `RulingPresentError` and is left untouched.
The tests plant three forms under `tmp_path`: prose before DEBT_ALL's ruling heading, a replaced
header, and a trailing line. A disarm leg covers the byte check. The record on disk was never
written.

### WR46-02: SC3 was vacuous for K = the opening commit

`_freeze_surface_problems(K)` in `tests/test_v6_closing_gate.py` reports:

- K equal to `OPENING_COMMIT`;
- a K at which the committed packet (`FROZEN_PATHS`) is absent or differs from its blob at HEAD;
- a K at which the record is absent or is not the unruled skeleton byte for byte.

`test_the_freeze_commit_holds_the_frozen_surface` applies it to the K the SC3 tests use. That is
HEAD until 46-08 records K.

Every planted K is read by `freeze_commit` from in-memory ledger text. The ledger on disk holds no
line beginning `**Freeze commit K:**` (0 measured).

| Planted K | Problems reported |
|-----------|-------------------|
| the opening commit (`_claude_problems` of it is `[]`: the vacuous case) | opening, packet absent, record absent |
| 40eeeb21cf | packet absent, record absent |
| 9fcba6807a | packet differs from HEAD |

A disarm leg on `FROZEN_PATHS` covers the check.

### WR46-03: the pinned gate texts were not swept for assessment words or ruling claims

`test_questions_are_pinned_neutral_and_within_tool_limits` also asserts
`_assessing_problems(_all_texts()) == []`. That runs the packet's `assessment_problems` and
`ruling_text_problems` over all 126 pinned texts. A planted leg and a disarm leg cover each sweep.
No text was reworded, and `QUESTIONS_DIGEST` is unchanged.

### WR46-04: no whole-packet assessment sweep

`_agent_text_problems` combines the number, ruling and assessment sweeps. It is asserted `[]` over
the whole scannable text of the rendered packet and of the committed packet. Each check carries the
review's two plants, after `RULED_INTRO` and after `SHARD_POSTDATE_STATEMENT`. A disarm leg covers
`ASSESSMENT_WORDS`. One existing line was refactored to keep the rendered text in a variable; no
assertion changed.

### WR46-05: four routes around the number sweep

1. **Code spans.** A span is removed only when the whole span is a rooted repository path (with an
   optional node id) or a bare file name. `13/14` and `9 of 14 items.md` now stay in the swept line.
2. **Headings.** Heading text is swept after `HEADING_SHAPES` are removed: `Phases NN-NN`, `Call N`
   and an item id.
3. **Fences.** A fence line in agent-prepared text is reported (`FENCE_PROBLEM`), and the lines
   after it are swept.
4. **Derived blocks.** A block is reported when its kind and locator are not in `derived_table()`,
   which is built from the pinned constants, or when its path matches none of that entry's
   patterns (`DERIVED_TABLE_PROBLEM`). A block with an empty body is reported too
   (`DERIVED_EMPTY_PROBLEM`). The table equals the (kind, locator) set of the committed packet.

Measured before the edit: the new rules give 0 problems on the committed packet. `write_packet()`
left the packet byte-identical.

Disarm legs cover each heading shape, the span rule, the table check and the empty-body check.
The first-position finding-id shape (`ID_SHAPES[0]`) is unchanged; the review rated it acceptable.

**Phase 46 assertion extended:** in `test_the_debt_section_separates_ruled_asked_and_listed`, the
planted locator `... ; CR45R9-W9` is now reported as outside the derived table as well, before the
recomputation problem it already reported. The assertion is stronger, not weaker.

### WR46-06: py and gate recomputation were not independent or bound to this repository

`_bound_problem` requires an imported module's `__file__` to resolve to the cited path in this
repository. `_py_value` and `gate_value` raise `LocatorError` otherwise (T-1-28). Shadow-module
legs show the FIG and block problems, with a disarm leg.

`test_py_and_gate_values_recompute_from_the_committed_blobs` executes each cited module afresh from
its blob at the cited commit, under its own name and never as the imported object. It compares
all 72 values of the committed packet with it: 11 py blocks, 42 gate blocks and 19 py FIG lines.
A planted drift shows the comparison catching a changed value.

Not changed: a py FIG `command` still imports the installed package. Its binding to the commit
remains the clean-against-HEAD and last-touch checks, and IN46-06 now executes it.

### WR46-07: quotes of this phase's agent-written files were exempt from sweeps

`agent_quote_problems` runs the assessment and ruling sweeps over every quote whose source lies
under the Phase 46 directory (DISC-D46-08, DISC-PRESENT-SET). It also holds DISC-PRESENT-SET to its
pinned frame, with only porcelain lines inside the fence. `block_problems` reports the result.

Four planted bodies are caught:

- the review's executor sentence;
- a plain executor line after the fence;
- a non-porcelain line inside the fence;
- a ruling claim in DISC-D46-08.

A disarm leg covers `AGENT_RECORDED_PREFIXES`. The packet was left byte-identical.

### IN46-01: not fixed

R46-07 leaves the estimate rows to plan 46-07 Task 1. For that refresh, the packet file now
measures `24 passed` in the both-files runs, about 285 to 315 s, against `8 passed in 17.48s` in its
row. The gate file is `53 passed in 14.48s`, against `5 passed in 0.41s`.

### IN46-02: stale and dead text

`MULTI_SELECT_BODY_PROBLEM` and its comment no longer name plan 46-03 as pending, the unused
`MULTI_SELECT_REFUSAL` is removed, and the docstring counts four labels.
`test_the_gate_messages_name_no_pending_plan` has a planted leg.

### IN46-03: apply_answers did not bound its date

`asked_on` must be `SYNTHETIC_PROVENANCE_DATE` or lie in `[PHASE_OPENING_DATE, today]`. Three
planted dates are refused, and there is a disarm leg on `PHASE_OPENING_DATE`. The rehearsal stays
writable in memory, and CR46-01 refuses its date on a record read as a ruling.

### IN46-04: not fixed, not small

Measured with a counting wrapper on `_git`:

- One cold render takes 36.5 s, the checks after it 7.2 s, and a warm render 0.1 s.
- The distinct git calls per render plus checks are: `log` 106, `diff` 51, `grep` 1, `show` and
  `ls-tree` by short hex 34, by full hex 70.
- Uncaching the HEAD- and working-tree-dependent calls would add about 24 s to each of the packet
  file's dozen-plus renders and check passes. That roughly triples a file that already runs about
  5 minutes.

No current test dirties a file or moves HEAD within a process, as the review notes. Recorded, not
fixed.

### IN46-05: root-level paths in the dirty-lists comparison

The comparison is unchanged. When the present set holds a path with no directory part, the packet
now adds `ROOT_LEVEL_STATEMENT`, computed by `root_level_paths`. The packet gains exactly that line
(numstat 2/0) and was committed with the fix. A disarm leg covers it.

### IN46-06: FIG commands were never executed

`test_one_figure_command_of_each_kind_reproduces_its_value` runs the first FIG command of each of
the six kinds. It splits each command with `shlex`, runs it without a shell using the venv
interpreter's full path, and requires the output to equal the value. A drifted value is not
reproduced.

## Disclosures

- **The packet was stale for five commits.** The packet's 42 `gate` derived blocks cite the last
  commit touching `tests/v6_closing_gate.py`. A commit cannot carry a packet that cites its own
  hash, so the five gate-module commits (88df23502f, b221f41ae0, b985fb9887, 4ef042ac68,
  0e301e84da) left the committed packet citing b9a2582024. `test_v6_closing_packet.py` reads that
  as stale at each of them. accc9cebcf re-ran `write_packet()`, and its diff is exactly those 42
  marker lines. This departs from "no commit is red" and from "the packet in the same commit". The
  rule cannot be met for that one module, and the gate-module fixes were kept consecutive to
  bound the window. Every packet-module commit re-ran `write_packet()`; only IN46-05 changed the
  packet, and it carries it.
- **The porcelain count after accc9cebcf was 269.** That is N0 plus `tests/test_v6_closing_gate.py`,
  which then held the uncommitted WR46-02 and WR46-03 drafts. The drafts were split into their two
  commits by writing back scratch copies, with sha256 compared. After every other commit the count
  was 268.
- **No stop.** No assertion of a test that predates Phase 46 changed. No off-limits file was
  edited: `git diff --name-only 33c398aa71 HEAD` lists only the four Phase 46 Python files, the
  ledger and the packet, before this file. No command was denied.
- **The record.** `46-CHECKPOINT-CLOSING-GATE.md` is untouched and equals
  `render_checkpoint_skeleton()` byte for byte. `gate_problems` on it gives 13 problems,
  `NOT_PERFORMED`, and `rehearsal_problems` gives `[]`. No ruling or selection text was written to
  disk. Every test date is 2026-01-01 or a planted out-of-window date.
- **S13 holds.** `sha256sum CLAUDE.md` prints `0555b210...3ee2`. `CLAUDE.md` and
  `tests/demo3_run_request_draft.py` both read ` M`. `git diff --quiet ba327723bc HEAD -- CLAUDE.md`
  prints `EXIT=0`.

## Final runs

At HEAD 96171947e8 (the last fix commit), one process at a time, `-p tests.aa4_suite_netblock`, no basetemp:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py
53 passed in 14.48s
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py
24 passed in 307.38s (0:05:07)
```

`tests/test_lint_line_length_regression.py` after every commit: `8 passed`. `ruff check` on each commit's edited Python files: `All checks passed!`. S9 holds for all four files: widest line 100, LF, ASCII, no tab, one trailing LF, `as monkeypatch:` 0 times, and `_reach_offenders` returns `{}`.

---

_Fixed: 2026-11-01 (local), round 1_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 1_
