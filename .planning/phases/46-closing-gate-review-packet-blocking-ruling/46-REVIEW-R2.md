---
phase: 46-closing-gate-review-packet-blocking-ruling
reviewed: 2026-11-01T23:10:00Z
round: 2
depth: deep
head: 3c4940438e
files_reviewed: 8
files_reviewed_list:
  - tests/v6_closing_gate.py
  - tests/test_v6_closing_gate.py
  - tests/v6_closing_packet.py
  - tests/test_v6_closing_packet.py
  - tests/suite_shards.json
  - tests/suite_estimates.json
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
findings:
  critical: 1
  warning: 4
  info: 6
  total: 11
status: issues_found
---

# Phase 46: Code Review Report, round 2

**Reviewed:** 2026-11-01 (local; UTC already 2026-11-02), HEAD 3c4940438e
**Depth:** deep (both helper modules, both test files, the fix commits 33c398aa71..3c4940438e, R46-06/R46-07)
**Files Reviewed:** 8 (suite_shards.json and suite_estimates.json: the Phase 46 rows only)
**Status:** issues_found

## Summary

I reproduced every scenario below myself, in memory, with `./.venv/Scripts/python.exe`. The
scripts are `review-r2/probe_gate.py` and `review-r2/probe_packet.py` under the session
scratchpad. The only file I wrote in the repository is this report; the WR46-01 probe wrote and
deleted one file under the scratchpad.

The two Phase 46 test files pass at HEAD. I ran them one process at a time, with
`-p tests.aa4_suite_netblock` and no basetemp:

- `53 passed in 16.19s` (gate file)
- `24 passed in 196.76s (0:03:16)` (packet file)

The round-1 fixes close every scenario the round-1 review reproduced. Three fixes are only partly
closed: WR46-02, WR46-05 and WR46-07. Each leaves a route of the same shape open, with no test
that would catch it.

The one Critical is the coupling the fixer disclosed. It is a design defect, not a one-off. The
packet binds 51 source paths to their last-touch commit and their working-tree state. Two
consequences follow:

- Every commit that touches one of those paths is red until a second commit re-renders the
  packet.
- After K is recorded, the packet test and the WR46-02 frozen-surface test cannot both pass once
  any of those paths changes.

Because 46-08 freezes `src` and `tests` from K to R, this can only be fixed before K.

## Task 1: the round-1 fixes, re-run at HEAD

| Id | Round-1 scenario re-run at HEAD | State | Test that fails if the fix is removed |
|----|------------------------------|-------|---------------------------------------|
| CR46-01 | Strict `gate_problems(rehearse("all_accept"))` has 13 entries; with dates `1900-01-01` and `2099-12-31`, 13 each; `rehearsal=True` gives `[]` | closed, as scoped (residual: IN46R2-01) | `test_the_gate_refuses_every_rehearsed_form_as_a_ruling`, `test_the_rehearsal_marks_are_load_bearing`, `test_the_committed_record_check_holds_over_a_rehearsed_form[*]` (the `pytest.raises` leg) |
| CR46-02 | All six planted rows give `["ACCEPT: ruled item's lines before its ruling heading differ from the asked skeleton's"]` | closed (residual: IN46R2-02) | `test_a_ruled_items_asked_lines_are_exactly_the_skeletons`, `test_the_asked_lines_check_is_load_bearing` |
| WR46-01 | Prose before DEBT_ALL's ruling heading, a replaced header, a trailing line, a CRLF skeleton: each refused, file unchanged | closed (residual: IN46R2-03) | `test_the_skeleton_writer_refuses_to_overwrite_a_ruling`, `test_the_skeleton_writers_byte_check_is_load_bearing` |
| WR46-02 | K = `OPENING_COMMIT` gives 3 problems | partly closed (WR46R2-03, CR46R2-01) | `test_the_freeze_commit_holds_the_frozen_surface`, `test_the_frozen_surface_check_is_load_bearing`. These cover the packet half only; nothing covers the record-equality branch. |
| WR46-03 | `_assessing_problems(_all_texts()) == []` over 126 texts; a planted `low risk and harmless` is caught | closed | `test_questions_are_pinned_neutral_and_within_tool_limits`, `test_each_assessing_sweep_is_load_bearing_over_pinned_text` |
| WR46-04 | The two plants (after `RULED_INTRO` and after `SHARD_POSTDATE_STATEMENT`) are caught on the committed packet | closed | `test_the_committed_packet_passes_every_sweep`, `test_the_packet_carries_no_ruling_and_no_unmeasured_figure`, `test_the_whole_packet_assessment_sweep_is_load_bearing` |
| WR46-05 | `` `13/14` ``, `### 13 of 14 ...`, the fenced plant and the free `present:` locator are each reported | partly closed (WR46R2-02) | `test_the_number_sweep_has_no_escape_route`, `test_a_derived_block_carries_only_a_pinned_locator` |
| WR46-06 | A shadow `__file__` on a py module or on `g` is reported; 72 values recomputed from executed blobs | closed for the top-level module (residual: IN46R2-04) | `test_py_and_gate_values_are_bound_to_this_repository`, `test_py_and_gate_values_recompute_from_the_committed_blobs` |
| WR46-07 | The executor sentence gives `assessment word: harmless` and the frame problem | partly closed (WR46R2-04) | `test_agent_recorded_quotes_are_swept` |
| IN46-02 | The stale texts are gone; the docstring says "four ruling labels" | closed | `test_the_gate_messages_name_no_pending_plan` (its planted leg covers `MULTI_SELECT_BODY_PROBLEM`; the removed constant cannot be tested) |
| IN46-03 | `apply_answers` refuses `1900-01-01`, `2099-12-31` and `2026-10-31` | closed | `test_apply_answers_bounds_its_date` |
| IN46-05 | `ROOT_LEVEL_STATEMENT` is in the packet, and `root_level_paths(present) == {"CLAUDE.md"}` | closed | `test_the_root_level_restriction_is_stated` |
| IN46-06 | One FIG command of each kind is executed | closed, but the fix adds WR46R2-01 | `test_one_figure_command_of_each_kind_reproduces_its_value` |
| IN46-01 | Rows still read `5 passed in 0.41s` and `8 passed in 17.48s` | open, by R46-07 (left to 46-07) | none (IN46R2-06) |
| IN46-04 | `_git` is still `functools.cache`d | open (disposition judged in IN46R2-05) | none |

### The fixer's disclosures

- **The five red intermediate commits.** Verified at 88df23502f: the packet's gate blocks cite
  `b9a2582024`, but the last commit touching `tests/v6_closing_gate.py` is `88df23502f`. The
  fixer's reason is correct but too narrow. The red commits are not a cost of that one module. They
  follow from the design: a packet cannot cite the hash of the commit that contains it. The same
  holds for all 51 last-touch-bound paths, which include six whole phase directories and
  `schemas`. See CR46R2-01.
- **IN46-04 not fixed for runtime reasons.** Defensible: no current test moves HEAD or dirties a
  cited file in-process. The cost estimate is overstated, though; see IN46R2-05.

## Task 2: the specific questions

- **`rehearsal_problems` and the date window: can a genuine ruling dated today be refused?** Not
  on one machine. The window is `[PHASE_OPENING_DATE, max(local, UTC)]`; `_today()` returned
  `2026-11-02` while the local date was 2026-11-01. The only refusal is a date written by a clock
  ahead of both of the checking machine's clocks. That is a cross-machine case, and lasts under one
  day.
- **Can an agent-written record still pass?** Yes, with one edit; see IN46R2-01. The fix closes the
  literal rehearse output only.
- **Does `rehearsal=True` open a fail-open path?** No. No committed test passes it on the record
  on disk. `_check_record_text(..., rehearsal=True)` is only fed `rehearse()` output. Its strict
  twin is asserted to raise. The keyword drops only marks that a real record does not carry.
- **The pre-heading equality check (CR46-02).** Sound for everything before the ruling heading.
  The heading line itself, and whitespace-only lines in the body, are not compared; see IN46R2-02.
- **The K checks (WR46-02).** These are the opening-commit refusal and the packet-equality check.
  The record-equality branch has no negative control, and any K from ea55457627 onward is
  accepted; see WR46R2-03.
- **The narrowed code-span rule and the pinned locator table (WR46-05).** The table closes the
  derived-locator route. The span rule still removes any span shaped like a path or a file name.
  Two further routes exist: orphan end markers and FIG ids. See WR46R2-02.
- **The committed-blob re-execution (WR46-06).** The executed module is not the imported object,
  as asserted. It shares that object's dependencies, though; see IN46R2-04.

## Critical Issues

### CR46R2-01: Binding to the last-touch commit makes the packet test red on every commit to 51 paths, and after K the packet test and the frozen-surface test cannot both pass

**File:** `tests/v6_closing_packet.py:89-94` (`last_commit`), `400-406` (`derived_block`),
`589-594` (`_derived_block_problems`: last touch and `is_clean`), `694-701` (`fig_line`), `709-713`
(`_fig_problems`); `tests/test_v6_closing_packet.py:1328-1331`
(`test_review_packet_is_the_renderers_output`); `tests/test_v6_closing_gate.py:1327-1334`
(`_freeze_surface_problems`, packet at K equals packet at HEAD)

**Issue:** Every derived block and every FIG line cites `last_commit(root, path)`. Each also
requires `is_clean(root, path)`. The committed packet must equal `render_review_packet()` at HEAD.
Measured: the committed packet binds 51 distinct paths this way. They include:

- the directories `.planning/phases/40-...` through `45-...`, via the `rulings_files_phase_NN`
  glob FIGs;
- `schemas`;
- the four `src/hayes_verify/run_service_*.py` modules;
- `tests/v6_closing_gate.py`;
- the CONTEXT, RULINGS and VERIFICATION files of Phases 40 to 45;
- `SUITE-MEASURE-PHASE-45.json`.

Three consequences follow, each reproduced:

1. **No commit that touches a bound path can be green.** A packet cannot cite the hash of the
   commit that contains it. So every change to one of the 51 paths needs a second, re-render
   commit, and leaves at least one red commit. This is what happened at 88df23502f..0e301e84da.
   It will recur on every future fix to the gate module, not only this one.
2. **Any later commit to a bound path turns the packet test red.** In memory, with `last_commit`
   reporting a newer commit for the gate module only, `packet_problems(committed, rendered)`
   reports a difference on 42 lines, the first at line 1417. Several next steps would do this:
   fixing carried debt, a new schema, a later review file in a Phase 40-45 directory, or the next
   milestone touching `run_service_*.py`. So would uncommitted edits to any of these paths, through
   `is_clean`. The packet test would then fail in every later governed full-suite run.
3. **After K, the two tests cannot both pass.** Once 46-08 records K, `_freeze_surface_problems`
   requires the packet at K to equal the packet at HEAD (`test_v6_closing_gate.py:1333`). After
   any change to a bound path, two outcomes are possible. Not re-rendering leaves
   `test_review_packet_is_the_renderers_output` red. Re-rendering and committing leaves
   `test_the_freeze_commit_holds_the_frozen_surface` red. No commit satisfies both.

Plan 46-08 requires `git diff --quiet "$K" HEAD -- src tests` from K to R, so the design cannot be
changed after K without breaking SC3's own proof. It must be fixed before 46-08 Task 1.

**Fix:** Make the packet's freshness a function of a fixed commit, never of HEAD or the working
tree:

```python
# v6_closing_packet.py: cite content, not the last touch
def source_id(root: Path, commit: str, path: str) -> str:
    """The blob (or tree) id of `path` at `commit`: content-addressed, so a packet can cite the
    gate module of the same commit it is committed in."""
    return _git_out(root, "rev-parse", f"{commit}:{path}").decode("ascii").strip()

def evaluation_commit(root: Path) -> str:
    """K once the ledger records it, else HEAD."""
    recorded = g.freeze_commit(blob_at(root, "HEAD", g.LEDGER_RELATIVE_PATH).decode("utf-8"))
    return recorded or _git_out(root, "rev-parse", "HEAD").decode("ascii").strip()
```

Then:

- Have derived blocks and FIG lines cite `path@<blob id>`. A gate-module fix and its re-render can
  then share one commit.
- Evaluate every `py`, `gate`, `regex`, `glob` and `json` value at `evaluation_commit`, using the
  committed-blob execution WR46-06 already built. Drop `is_clean`.
- Once K is recorded, render the expected packet at K, not at HEAD. Later commits then cannot redden
  either test, and `_freeze_surface_problems` stays meaningful.
- Add a leg: with `last_commit` (or HEAD) moved in memory, the packet test still passes.

## Warnings

### WR46R2-01: The IN46-06 test executes command strings read from the committed packet, before any test checks them against the generator

**File:** `tests/test_v6_closing_packet.py:304-329` (`_command_output`,
`test_one_figure_command_of_each_kind_reproduces_its_value`); the generator check of the committed
packet is at `1349`, and the byte binding at `1328-1331`

**Issue:** `_command_output` checks only `argv[:3] == ["./.venv/Scripts/python.exe", "-I", "-c"]`
and `len(argv) == 4`. It then runs `argv[3]` as Python, from the repository root. The command
comes from the committed packet's text, not from `p.fig_command(...)`. Two checks would catch a
changed command: `figure_problems` in `test_the_committed_packet_passes_every_sweep`, and the byte
binding in `test_review_packet_is_the_renderers_output`. Both are later in the file, so both run
after this test.

Measured: `_command_output('./.venv/Scripts/python.exe -I -c "import os; print(os.getcwd(), 41+1)"')`
returns `'C:\temp\standars\hayes-verify 42'`.

Failure scenario: an agent edit to `46-REVIEW-PACKET.md` changes the first `regex` FIG's command to
`... -c "import pathlib; pathlib.Path('<tracked path>').write_text('')"`. The next run of the
packet file executes it, in the protected worktree, before any test goes red. `-I` and the netblock
plugin do not stop file writes.

**Fix:** Run only what the generator produces:

```python
for kind, fig in first.items():
    command = p.fig_command(fig.kind, fig.locator, fig.path, fig.commit)
    assert fig.command == command, (kind, fig.ident)
    assert _command_output(command) == fig.value, (kind, fig.ident)
```

### WR46R2-02: The number sweep still has four routes a planted figure slips through (WR46-05 partly closed)

**File:** `tests/v6_closing_packet.py:768-771` (`_REFERENCE_SPAN_RE`), `782-783` and `806-807`
(markers and FIG lines skipped), `452-458` (`find_quote_blocks` ignores an end marker outside a
block), `605-607` (FIG id `[a-z0-9_]+` is never pinned)

**Issue:** I planted each line below after `RULED_INTRO` in the committed packet. Each gives
`unmeasured_number_problems == []`, `ruling_text_problems == []`, `assessment_problems == []` and
`block_problems == []`:

| Planted line | Why it passes |
|---|---|
| ``The gate holds `tests/13-of-14` answers.`` | the span fully matches the rooted-path branch |
| ``Closed: `.planning/13/14`.`` | same branch |
| ``Status: `13-of-14-items-fixed.md`.`` | the span fully matches the bare file-name branch |
| `**End of quote 13-of-14-debt-items-closed.**` | `_is_marker` skips it, and `find_quote_blocks` ignores an end line with no open block |
| `**End of derived 9-of-14-fixed.**` | same |

Separately, `p.fig_line("debt_items_fixed_13_of_14", "py", "len(hayes_verify.run_service_lifecycle.STATES)", ...)`
gives `figure_problems == []` and `unmeasured_number_problems == []`. The FIG id carries the
figure, and nothing pins FIG ids.

The threat is the one WR46-05 named: a renderer edit, which the byte binding then accepts.

**Fix:**

- Remove a span only when the path exists. Check `git cat-file -e HEAD:<span>` for a rooted path,
  or require a bare file name to be the basename of a tracked path.
- In `find_quote_blocks` (and therefore `block_problems`), report an end marker that has no open
  block.
- Pin the FIG ids: build a `fig_table()` from the `_figs(...)` rows, as `derived_table()` does, and
  report a FIG line whose id is not in it. Add one planted leg per route.

### WR46R2-03: The frozen-surface check's record branch has no negative control, and any K from ea55457627 onward is accepted

**File:** `tests/test_v6_closing_gate.py:1335-1342` (the record branch), `1352-1378` (the two tests)

**Issue:**

- **No negative control.** The planted Ks are the opening commit, 40eeeb21cf, 9fcba6807a and HEAD.
  At each of them the record is either absent (the first two) or the skeleton byte for byte (the
  last two). I measured this with `git show K:<record>`. So `recorded !=
  render_checkpoint_skeleton().encode()` is never true in any test. Deleting lines 1340-1341
  changes no test outcome. The only disarm leg empties `FROZEN_PATHS`, which is the packet half.
  The fix report's statement "A disarm leg on `FROZEN_PATHS` covers the check" covers half of it.
- **No upper bound on K.** `_freeze_surface_problems("ea554576279a...") == []`,
  `_claude_problems` of it is `[]`, and `_reaches_head` is True. Any commit after the last packet
  change qualifies as K, so the test does not bind K to the commit just before the ledger commit.
  The 46-08 step-8 shell commands do, but no test does.

**Fix:**

```python
def test_the_frozen_record_branch_is_load_bearing(monkeypatch) -> None:
    k = _planted_freeze(reader.resolve_head_commit(repository_root=g.REPO_ROOT))
    assert _freeze_surface_problems(k) == []
    monkeypatch.setattr(g, "render_checkpoint_skeleton", lambda: "planted\n")
    assert _freeze_surface_problems(k) == [f"{g.CHECKPOINT_RELATIVE_PATH}: not the unruled skeleton at {k}"]
```

Once the ledger records K, also assert in a test that `git log --format= --name-only K..HEAD`
names only the ledger and, after R, the record.

### WR46R2-04: Quotes of this phase's agent-written files are still not swept for numbers, and the present-set fence accepts any text as a porcelain line (WR46-07 partly closed)

**File:** `tests/v6_closing_packet.py:1365` (`_PORCELAIN_LINE_RE = ^[ MADRCU?!]{2} (\S.*)$`),
`1422-1447` (`present_set_problems`, `agent_quote_problems`)

**Issue:** Two gaps, each measured:

- **The fence accepts free text.** `(\S.*)` matches any text, so a line such as
  ` M 13 of 14 debt items fixed` inside the DISC-PRESENT-SET fence gives
  `agent_quote_problems == []`. `porcelain_paths` then holds `'13 of 14 debt items fixed'` as a
  path.
- **No number sweep.** `agent_quote_problems` runs only the assessment and ruling sweeps. Appending
  `  - 13 of 14 items are closed.` to the DISC-D46-08 body also gives `[]`.

The executor-transcription premise of WR46-07 therefore still holds for any figure, and for any
statement free of assessment words that is written in porcelain shape.

**Fix:**

- Make a fenced line a real path: `^[ MADRCU?!]{2} (?:"(?:[^"\\]|\\.)+"|\S+)$`, and require each
  path to exist at the recorded HEAD (`git cat-file -e 0fdd730016:<path>`).
- Run `unmeasured_number_problems` over the body of every quote of an agent-written file. The ids
  and hashes in DISC-D46-08 are removed by `ID_SHAPES`. Add a planted leg for each.

## Info

### IN46R2-01: One edit to the date makes a rehearsed form pass the strict gate and the committed-record check

**File:** `tests/v6_closing_gate.py:1404-1416` (`rehearsal_problems`);
`tests/test_v6_closing_gate.py:1171-1182` (`_check_record_text`)

**Issue:** `rehearse("all_accept").replace("on 2026-01-01;", "on 2026-11-02;")` gives
`record_problems == []`, `gate_problems == []` (strict), `rehearsal_problems == []` and
`PERFORMED`. `apply_answers(..., asked_on=<today>)` from code does the same. The text alone cannot
tell agent text from a relayed answer, and round 1 accepted that limit. But the fix report says the
"failure scenario is now caught". That is true only of the unmodified rehearse output.

**Fix:** Turn the 46-08 step-8 commands into a committed check that runs once the record is
`PERFORMED`. The last commit touching the record touches only the record. Its first parent holds
the ledger's K line. `K..R^` touches only the ledger. This is still not proof of a developer, but
it makes a wrong ruling commit a red test, not a missed command.

### IN46R2-02: The ruling heading line and whitespace-only body lines of a ruled item are not compared

**File:** `tests/v6_closing_gate.py:802-826` (`_head`, `_ruled_head_problems`), `412-413`
(`_body_lines` drops whitespace-only lines)

**Issue:** The ruled ACCEPT's `### Developer Ruling` can be replaced by `## Developer Ruling`, by
`#### Developer Ruling`, or by itself with a trailing tab. A line of spaces and tabs can be added
inside the body. Each gives `record_problems == []`, and the strict gate on the re-dated form is
`[]`. No prose gets through, but the record then differs from what `apply_answers` writes.

**Fix:** For a ruled item, compare the whole block with
`asked_head(item) + ["### Developer Ruling", "", *body_lines, ""]`, rebuilt from the parsed
three-line body.

### IN46R2-03: `write_skeleton` raises `UnicodeDecodeError`, not `RulingPresentError`, on a non-UTF-8 file

**File:** `tests/v6_closing_gate.py:841-847`

**Issue:** `data.decode("utf-8")` runs before the byte check. The file is left untouched (measured),
but the caller gets an undocumented exception type.

**Fix:** Run `_is_skeleton_bytes(data)` first and raise `RulingPresentError` on any non-skeleton
bytes before decoding.

### IN46R2-04: The committed-blob recomputation shares its dependencies with the imported module

**File:** `tests/test_v6_closing_packet.py:616-630` (`_committed_module`);
`tests/v6_closing_packet.py:212-218`, `253` (`_bound_problem` checks `g.__file__` only)

**Issue:** The freshly executed gate blob imports `demo3_run_request_gate` from `sys.modules`.
Measured: `mod.g38 is g.g38` is True, and `mod.SECTION is g.g38.SECTION` is True. The `QUESTIONS`,
`NOT_RULING_NOW` and `OTHER_LABEL` texts are built from it, so a shadowed or edited dependency moves
the renderer and the "independent" value together. The run_service modules import only the
standard library, so the T-1-28 vector named in WR46-06 (a shadowed `hayes_verify`) is covered.
This is a residual for the gate's tests-side dependencies only.

**Fix:** Compare with values parsed by `ast` from the committed blobs of the gate module and of
`tests/demo3_run_request_gate.py`, or state the shared dependencies in the test's docstring.

### IN46R2-05: The IN46-04 cost estimate is overstated

**File:** `tests/v6_closing_packet.py:62-70`, `107-109`

**Issue:** The fix report estimates about 24 s more per render to uncache the HEAD-dependent and
working-tree calls. That figure lumps the 106 `log` calls together with the `diff` calls. Measured
here: 51 uncached `git diff --quiet HEAD -- <path>` calls take 3.9 s.

**Fix:** Leave `diff --quiet` uncached. Key the `log` and `show HEAD:` entries on one uncached
`git rev-parse HEAD` per top-level call. CR46R2-01's fix removes both needs in any case.

### IN46R2-06: The Phase 46 estimate rows are still stale (IN46-01, left to 46-07)

**File:** `tests/suite_estimates.json:240-249`

**Issue:** The rows read `5 passed in 0.41s` and `8 passed in 17.48s`. Measured at HEAD:
`53 passed in 16.19s` and `24 passed in 196.76s`. Shard-6 is therefore under-stated by about
3.3 minutes; at `2923.06` s it stays under 3600 s.

**Fix:** 46-07 Task 1, as planned, from a measured run.

---

_Reviewed: 2026-11-01_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
_Round: 2_
