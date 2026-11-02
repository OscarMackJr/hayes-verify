---
phase: 46-closing-gate-review-packet-blocking-ruling
fixed_at: 2026-11-02
review_path: .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-R2.md
iteration: 2
fix_scope: R46-08 (CR46R2-01, WR46R2-01..WR46R2-04) and R46-09 (IN46R2-01..IN46R2-05 where small; IN46R2-06 left to plan 46-07)
findings_in_scope: 11
fixed: 10
skipped: 1
status: partial
base: c635466962
head_before_this_file: cbb70f7c26
---

# Phase 46: Code Review Fix Report, round 2

**Source review:** `46-REVIEW-R2.md` (round 2, committed at cb088f279a).
**Rulings:** R46-08 and R46-09, as recorded verbatim in `46-RULINGS-EXECUTE.md`. This file
records what was changed. It is not a ruling, and it authors none.

**Summary:** 11 findings. The Critical and all 4 Warnings are fixed. Of the 6 Info items, 5 are
fixed or closed (IN46R2-01..IN46R2-05) and 1 is not (IN46R2-06, left to plan 46-07 under R46-09).
10 commits: 9 finding commits and 1 CR46R2-01 follow-up. This file is committed last.

The review's fixes were treated as proposals. Each fix below closes the failure scenario the
review reproduced and adds a negative leg in which the planted case is caught. Where a check is
new, an in-memory disarm leg shows that it is load-bearing (`monkeypatch` fixture parameter, never
`with ... as monkeypatch:`, never on disk). Every RED is a test failing on its own assertion
against a planted violation, or against a draft with the check absent. None is an ImportError or
a collection error. The RED and GREEN lines are verbatim in `46-RED-OBSERVATIONS.md`, which was
only appended to (340 lines added, 0 removed, before this file).

Two of the review's premises did not hold when measured, and the fixes do not rely on them:

- WR46R2-04: ID_SHAPES does not remove every figure in the D46-08 context entry. Four lines keep
  digits.
- IN46R2-04: the terminal and entry modules import other `hayes_verify` modules. Only the
  lifecycle and request modules import the standard library alone.

## Disposition by id

| Id | Disposition | Commit(s) | RED | GREEN |
|----|-------------|-----------|-----|-------|
| CR46R2-01 | fixed | 916f675306, cbb70f7c26 (follow-up) | `1 failed in 0.65s`; follow-up `1 failed in 0.66s` | `80 passed in 178.97s (0:02:58)` (both files); at the commit `80 passed in 180.25s (0:03:00)`; follow-up `31 passed in 172.92s (0:02:52)` (packet file) |
| WR46R2-01 | fixed | 142e498ece | `1 failed in 0.65s` (`DID NOT RAISE`) | `28 passed in 173.80s (0:02:53)` (packet file); gate file `53 passed in 6.54s` |
| WR46R2-02 | fixed | d645bd719e | `1 failed in 0.62s` | `82 passed in 185.50s (0:03:05)` (both files) |
| WR46R2-03 | fixed | decd66c699 | `2 failed in 1.44s` | `55 passed in 10.40s` (gate file) |
| WR46R2-04 | fixed | d7780e8097 | `1 failed in 0.68s` | `83 passed in 181.71s (0:03:01)` (both files) |
| IN46R2-01 | fixed | b889a0bafe | `1 failed in 0.70s` | `56 passed in 11.03s` (gate file) |
| IN46R2-02 | fixed | 50425a04aa | `1 failed in 0.47s` | `57 passed in 10.40s` (gate file); at the commit `87 passed in 184.39s (0:03:04)` (both files) |
| IN46R2-03 | fixed | fade5c1ffd | `1 failed in 0.76s` | `58 passed in 11.06s` (gate file); at the commit `88 passed in 183.57s (0:03:03)` (both files) |
| IN46R2-04 | fixed (stated limit, no new check) | b26330bb54 | n/a: a docstring, no check added | node `1 passed in 1.39s` |
| IN46R2-05 | fixed by the CR46R2-01 design | 916f675306 | n/a | as CR46R2-01 |
| IN46R2-06 | not fixed: left to plan 46-07 (R46-09) | none | n/a | n/a |

Final runs, at cbb70f7c26, one file at a time: `31 passed in 178.54s (0:02:58)` (packet
file) and `58 passed in 11.76s` (gate file).

## CR46R2-01: the design

**Problem.** Every derived block and FIG line cited `last_commit(path)` and required
`is_clean(path)`. The committed packet had to equal a render made at HEAD. A packet cannot name
the commit that contains it. So every commit to a cited path was red until a second commit
re-rendered the packet. After K, the packet test and the frozen-surface test could not both pass.

**Design.**

1. **Citations are content ids.** A derived block's `at <id>` and a FIG line's `source:
   <path>@<id>` now name the git object id of the source's content: a blob for a file, a tree
   for a directory. They never name a commit. The FIG commands read that object by its id:
   `git cat-file blob <id>`, or `git ls-tree -r --name-only <id>`. The opening statement now says
   "the git object id of that source's content" where it said "its commit". A content id is fixed
   content, so a quote or figure is proven against bytes that cannot change (property c).
2. **One evaluation point.** `evaluation_commit(root)` is K once the ledger on disk records the
   freeze line, and None before that. It uses the same reader as the gate tests' K.
   - **Before K (working mode).** The packet is evaluated over the working tree. Content ids are
     computed from the working bytes exactly as git computes them: `blob_id`, and `tree_id` over
     the index's entries. The test proves this against `git hash-object --stdin` and against
     HEAD's tree ids. So `write_packet()`, run before a commit, already cites the blobs that the
     commit will hold. Every check also requires the cited content to equal HEAD's
     (`head_binding_problem`, which replaces `is_clean`). Before the commit, the binding tests are
     therefore red by construction. At the commit they are green (property a).
   - **From K on (commit mode).** Every read is of K's objects alone:
     - content, listings, quote searches (`git log -S` from K), quote comparisons, test-name and
       reference sets, and listed-token presence;
     - no call reads HEAD, the index or the working bytes of a non-code path.
     A later commit or working-tree edit outside the frozen surface moves nothing (property b).
3. **Code values.** A `py` or `gate` value is still read from the imported module, which must be
   this repository's file (WR46-06). From K on, the module's working bytes must also be K's blob
   (`frozen_code_problem`). Executing src blobs at K was not chosen. Their imports would resolve
   to the current versions of their dependencies, so "evaluated at K" would be false for them.
4. **Quotes are unchanged in kind.** Each quote still cites the earliest commit holding its start
   marker. Its body is compared at that commit and at the evaluation commit.
5. **Caching (IN46R2-05, and so IN46-04).** Only git calls whose answer is fixed by their
   arguments are cached across calls; each names a full commit or an object id. HEAD, the index,
   the ledger and working bytes are memoised only for the length of one top-level call
   (`snapshot`). One render therefore sees one HEAD and one working tree, and no later call sees a
   stale one. A render took 8.9 s cold and 0.2 s warm. The packet file runs in about 3 minutes.

**How it meets (b).** After 46-08 records K, take a later commit that touches none of `src`,
`tests` or the packet:

- The packet test renders at K and gets the same bytes, because nothing it reads has moved.
- The frozen-surface test still finds the packet at K equal to the packet at HEAD, because the
  packet was not touched.
- The new K checks read fixed history:
  - the ledger commit recording K has K as its only parent and touches only the ledger;
  - R, once the record is ruled, touches only the record and sits on that ledger commit.

`test_from_k_on_the_packet_is_evaluated_at_k_alone` proves this in memory:

- K is set, HEAD is moved, and every `.planning` source is edited in the working tree. The render
  still equals the committed packet, and both sweeps are empty.
- With K unset, the same FIG line moves.
- A working edit of the gate module is refused from K on.
- A stale K reports both the id and the module difference.

`test_the_service_figures_are_read_at_k_alone` covers the follow-up. The audit found that the
schema count was read from the index, so a later schema commit would have turned
`test_service_figures_are_derived_by_code` red after K. That count is now read at K.

**Limit, stated.** After K, an edit to the frozen surface itself (`src` or `tests`) still turns
the packet test red. This is by design: the `py` and `gate` values come from the imported
modules, and the renderer and gate modules live in `tests`. 46-08 freezes both from K to R.

**Proof of (a).**

| Commit | What it held | Both Phase 46 files at that commit |
|--------|--------------|------------------------------------|
| 916f675306 (CR46R2-01) | the fix itself | `80 passed in 180.25s (0:03:00)` |
| 50425a04aa (IN46R2-02) | an edit of the gate module and its re-render, together (42 lines: the gate blocks' cited blob id) | `87 passed in 184.39s (0:03:04)` |
| fade5c1ffd (IN46R2-03) | the same | `88 passed in 183.57s (0:03:03)` |
| cbb70f7c26 (final fix commit) | | packet file `31 passed in 178.54s (0:02:58)`; gate file `58 passed in 11.76s` |

**Commit rule followed.** From 916f675306 on, every commit that touched `tests/v6_closing_gate.py`
or `tests/v6_closing_packet.py` re-ran `write_packet()`. It carried the packet whenever the bytes
changed: at 916f675306, 50425a04aa and fade5c1ffd. At the other commits the packet was unchanged.

## What changed, by id

### WR46R2-01: FIG commands ran before the generator check

`_checked_command(fig)` regenerates the command with `fig_command` and refuses any other command
before it runs. The test runs only that regenerated command. `fig_command` also refuses a `py`
locator that names a module outside `PY_MODULES`. Legs:

- the planted foreign command is refused, and is compared but never run;
- a disarmed `_checked_command` lets it through;
- `os.path.SEP` and `len(json.decoder.NAN)` raise `LocatorError`.

### WR46R2-02: four routes around the number sweep (and a fifth of the same shape)

- **Path spans.** A code span is removed only when it has the reference shape and names something
  tracked at the evaluation commit: a rooted path or directory (a node id after `::` aside), or
  the bare name of a tracked file (`References`, `_known_reference`).
- **Orphan end markers.** An end marker outside any block raises in `find_quote_blocks`
  (`ORPHAN_END_PROBLEM`).
- **FIG rows.** `fig_table()` pins every FIG row, built from the row constants the renderer now
  uses (`FIG_TABLE_PROBLEM`). Callers may pass `figs=` for planted rows.
- **Derived ids (found while fixing).** `derived_id(kind, locator, path)` pins a derived block's
  id (`DERIVED_ID_PROBLEM`).

The three span plants, both orphan markers, the FIG id plant and the derived id plant are each
caught; each new check has a disarm leg. Changes to Phase 46's own test inputs, recorded here:

- the planted derived blocks are named as their locators give (`STATES`,
  `ITEM-QUESTION-ACCEPT`);
- the planted FIG lines pass their own table;
- the `_REFERENCE_SPAN_RE` disarm leg now plants a tracked name outside the span shape
  (`19-V2_1-NODE-IDS.txt`). The untracked `13/14` span is now caught by the existence check
  whatever the shape rule says.

### WR46R2-03: the record branch had no negative control; K was unbounded

- **Record branch.** It is now `_record_problems`. A planted skeleton change is reported, and its
  disarm leg silences it.
- **Upper bound on K.** `_freeze_line_problems` checks that the commit recording the K line has K
  as its only parent and touches only the ledger; while no commit records the line, K is HEAD.
  The planted cases are real commits:
  - cb088f279a added 46-REVIEW-R2.md alone on 3c4940438e;
  - 916f675306 added a ledger section along with three other files.

### WR46R2-04: the present-set fence accepted prose; agent quotes had no number sweep

- **Porcelain lines.** A porcelain line holds one path, bare or double-quoted. Each path must be
  tracked at `PRESENT_SET_COMMIT` (0fdd730016), the HEAD the pinned frame names.
- **Number sweep.** Every agent-written quote except the present set is swept line by line. The
  four measured figure lines of the D46-08 entry are pinned by sha256
  (`AGENT_QUOTE_NUMBER_LINES`); any other line with a figure is reported.

Legs: `_tracked_at`, `_agent_number_problems` and an emptied pin set.

### IN46R2-01: a re-dated rehearsed form passes the strict gate

`_ruling_commit_problems` makes 46-08's step 8 a committed check. Once the record at HEAD is not
the skeleton, R (the last commit touching it) must hold the record alone, and its only parent must
be the ledger commit that recorded K. A wrong ruling commit becomes a red test. This is not proof
of a developer, and the record holds no agent-written ruling. The planted case is real:
c635466962 recorded 46-RULINGS-EXECUTE.md alone on cb088f279a.

### IN46R2-02: the ruling heading line and blank-looking body lines were not compared

`_ruled_shape_problems` rebuilds a ruled block from its heading on as `["### Developer Ruling",
"", *body_lines, ""]` and reports any difference. Four plants are caught: level two, level four, a
trailing tab, and a whitespace-only line. Every rehearsed form still passes.

### IN46R2-03: a non-UTF-8 file raised a decode error

`_existing_text` turns a decode error into `RulingPresentError`. The file is left untouched.

### IN46R2-04: the re-executed blobs share their dependencies

Stated in the docstring of `test_py_and_gate_values_recompute_from_the_committed_blobs`, which
names the shared modules of each executed blob. This takes the review's second option. No check is
added.

### IN46R2-05: the IN46-04 cost estimate

Closed by the CR46R2-01 design: cross-call caching only for immutable arguments, and live reads
memoised per top-level call.

## Not fixed

### IN46R2-06: the Phase 46 estimate rows are stale

**File:** `tests/suite_estimates.json:240-249`
**Reason:** left to plan 46-07 Task 1 by R46-09, from a measured run. This round adds tests, so
46-07 must measure again. The two files now read `58 passed in 11.76s` (gate file)
and `31 passed in 178.54s (0:02:58)` (packet file).
**Original issue:** the rows read `5 passed in 0.41s` and `8 passed in 17.48s`.

## Checks held after every commit

- The porcelain count was 268 (N0).
- `git show --name-status --format= HEAD` listed exactly the fix's files.
- No commit message contained a tracking-helper string.
- `ruff check` passed on the edited files only, and `tests/test_lint_line_length_regression.py`
  read `8 passed`.
- `_reach_offenders` gave `{}`, the widest line was 100 columns, and no file held a tab.
- `46-CHECKPOINT-CLOSING-GATE.md` was byte-unchanged; it is still the unruled skeleton.
- The ledger holds no `**Freeze commit K:**` line.
- `git diff --quiet c635466962 HEAD -- src schemas pyproject.toml .gitignore CLAUDE.md` printed
  `EXIT=0`, and the Phase 38/39 import-only check against 068b5237e1 printed `EXIT=0`.
- S13 held: `sha256sum CLAUDE.md` printed `0555b210...3ee2`, both paths still read ` M`, and
  `git diff --quiet ba327723bc HEAD -- CLAUDE.md` printed `EXIT=0`.
- No stop was reached, and no command was denied.

---

_Fixed: 2026-11-02_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 2_
