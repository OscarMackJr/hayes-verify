---
phase: 46-closing-gate-review-packet-blocking-ruling
reviewed: 2026-11-02T00:00:00Z
round: 3
depth: deep
head: 6f627cdf43
files_reviewed: 5
files_reviewed_list:
  - tests/v6_closing_gate.py
  - tests/test_v6_closing_gate.py
  - tests/v6_closing_packet.py
  - tests/test_v6_closing_packet.py
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md
findings:
  critical: 1
  warning: 4
  info: 5
  total: 10
status: issues_found
---

# Phase 46: Code Review Report, round 3

**Reviewed:** 2026-11-02, HEAD 6f627cdf43
**Depth:** deep. I read both helper modules and both test files in full, and the packet. I traced
the round-2 fix commits 916f675306..cbb70f7c26 against 46-08-PLAN.md and 46-01 § Standing rules.
I also ran the real 46-08 sequence in a scratch clone.
**Files Reviewed:** 5. One finding (WR46R3-01) is in 46-08-PLAN.md, which is outside the review
list. I report it because it stops the gate sequence.
**Status:** issues_found

## Summary

I measured everything below myself with `./.venv/Scripts/python.exe`. I did not edit, stage or
commit anything in the repository. The porcelain count was 268 before and after, and HEAD is still
6f627cdf43. The probes are `probe1.py`, `probe2.py` and `probe3.py` under the session scratchpad
`review-r3/`. They are in-memory and read-only.

**The 46-08 simulation.** I made a scratch clone with `git clone --shared` (local only, no network)
under the session scratchpad. In the clone I set `core.autocrlf false`, and I needed
`core.longpaths true`; see IN46R3-02. The interpreter was this repository's venv, through a junction
that I removed afterwards. `PYTHONPATH` pointed at the clone's `src`, so `_bound_problem` saw the
clone's files. I ran the steps of 46-08 one at a time. Each run covered both Phase 46 files, as one
pytest process with `-p tests.aa4_suite_netblock`:

| State in the clone | Result |
|---|---|
| HEAD 6f627cdf43, unchanged (baseline) | `89 passed in 193.81s (0:03:13)` |
| Task 1 step 3: the ledger on disk holds `**Freeze commit K:** 6f627cdf43...`, not committed | `89 passed in 156.25s (0:02:36)` |
| L: the ledger alone, on K. R: a synthetic record alone, on L (all-accept answers through `apply_answers`, dated 2026-11-02, a test input, scratch clone only) | `1 failed, 88 passed in 146.14s (0:02:26)`, see CR46R3-01 |
| S, after R: STATE.md, a new 45-RULINGS file, appends to 45-VERIFICATION.md and 45-CONTEXT.md, and a new schema, all committed; plus an uncommitted edit of 44-VERIFICATION.md | `1 failed, 88 passed in 146.25s (0:02:26)`, the same single failure |
| T, after S: a comment-only edit of `src/hayes_verify/run_service_lifecycle.py`, committed | 4 of the 4 selected packet tests fail, see WR46R3-02 |

**What the redesign gets right.** It meets requirements (a) and (b) for everything except the five
code sources:

- (b) holds as measured. After R, commits and working edits outside `src` and `tests` move nothing.
- I found no read after K of HEAD, the index or working bytes, apart from three:
  - the ledger, in `evaluation_commit`;
  - the code paths, in `frozen_code_problem`;
  - the working packet and record files that the tests open (IN46R3-03).
- I found no cache leak. Every `_git` call site names a full commit or a fixed object:
  - 8 call sites in `v6_closing_packet.py` and 3 in `test_v6_closing_gate.py` (the packet test
    file's own `_git` is an uncached subprocess);
  - `head_commit` and `_index` go through `_run_git`, which is not cached;
  - `_SNAPSHOTS` is cleared when the outermost call returns.
- The K bound and the R check are not over-strict for the planned sequence. In the clone,
  `_freeze_line_problems`, `_ruling_commit_problems`, `_freeze_surface_problems` and the CLAUDE.md
  and transport pins were all green after L and after R.

**What is wrong.** The one Critical is the Phase 39 trap again. A K-checking leg added by WR46R2-03
passes while the record is unruled, and fails as soon as R exists.

## Round-2 findings: closure at HEAD

| Id | Round-2 scenario, re-run at HEAD | Verdict |
|----|----------------------------------|---------|
| CR46R2-01 | (a) Proven by the fixer at 50425a04aa and fade5c1ffd. I checked the design: working-mode blob ids are computed as git computes them, and `test_a_cited_edit_and_its_re_render_can_share_one_commit` passes. (b) Measured in the clone after R and S: no failure from any non-code path. (c) Content ids are at least as bound as last-touch commits. | **Partly closed.** Consequences 1 and 3 are closed for the 46 non-code paths. Consequence 2 ("the next milestone touching `run_service_*.py`") is still open for the five code sources: WR46R3-02. The new leg added for WR46R2-03 creates CR46R3-01. |
| WR46R2-01 | The planted foreign command is refused before it runs (`_checked_command`). I checked whether a locator or path can break out of the generated program: quotes, bars and line breaks are refused, and the id is 10 hex. A trailing backslash gives a SyntaxError, not injection. | **Closed** |
| WR46R2-02 | All five planted lines are reported on the committed packet (1 problem each). The FIG-id plant gives `FIG_TABLE_PROBLEM`. | **Closed for the five routes.** A sixth route of the same shape exists: WR46R3-03. |
| WR46R2-03 | The record branch now has a negative control. A K that is not the ledger commit's only parent, or a ledger commit with other files, is reported. | **Closed, but the record-branch leg itself fails after R: CR46R3-01** |
| WR46R2-04 | ` M 13 of 14 debt items fixed` in the fence gives `fenced line is not a porcelain line`. `- 13 of 14 items are closed.` in DISC-D46-08 gives `line 9: unmeasured number`. | **Closed** |
| IN46R2-01 | `_ruling_commit_problems` was green after R in the clone, and red on the planted NOT_R. A re-dated rehearsal still gives `record_problems == []`, `gate_problems == []` and `PERFORMED`, which is the accepted text limit. | **Closed as scoped** (residual: IN46R3-05) |
| IN46R2-02 | On the ruled ACCEPT block, each plant gives `RULED_SHAPE_PROBLEM`: level 2, level 4, a trailing tab, and an inserted ` \t ` line. | **Closed** |
| IN46R2-03 | `_existing_text(b"\xff\xfe")` raises `RulingPresentError`. | **Closed** |
| IN46R2-04 | The shared dependencies are named in the docstring of `test_py_and_gate_values_recompute_from_the_committed_blobs`. | **Closed** (a stated limit) |
| IN46R2-05 | Live reads are memoised per top-level call. Cross-call caching is used only for fixed arguments, checked at every call site. | **Closed** |
| IN46R2-06 | Not re-raised; it is left to 46-07, as directed. | n/a |

## Critical Issues

### CR46R3-01: `test_the_frozen_record_branch_is_load_bearing` plants K = live HEAD, so it fails as soon as R is committed

**File:** `tests/test_v6_closing_gate.py:1450-1462` (`test_the_frozen_record_branch_is_load_bearing`,
the failure is at line 1453), with `_record_problems` at `1401-1411`

**Issue:** The test's K is `_planted_freeze(reader.resolve_head_commit(...))`, which is HEAD. Its
first assertion is `_freeze_surface_problems(freeze) == []`. That includes `_record_problems(HEAD)`,
which requires the record at HEAD to be the unruled skeleton byte for byte.

That holds at every commit before R. After R, the record at HEAD is the ruled record, by
definition. The test then fails, and so does every later full-suite run.

**Failure scenario (reproduced in the scratch clone):**

1. K = 6f627cdf43.
2. L records K and holds the ledger alone.
3. R holds only a record written by `g.apply_answers(..., asked_on="2026-11-02")`. At R,
   `record_problems == []` and `rehearsal_problems == []`.
4. Run both files: `1 failed, 88 passed`, with:

   `AssertionError: assert ['.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md: not the unruled skeleton at 5d5373e69dde2bf3ca51bbe3d1d0b86ad38e712a'] == []`

   The same failure remains after the later commit S.

**Why it matters:**

- 46-08 Task 2's acceptance requires the post-R run to read "0 failed ... with the same passed
  count as Task 1 step 3 (every test holds over both states by construction, proven before K by the
  rehearsal)". It does not: Task 1 step 3 is 89 passed, after R it is 88.
- The repair is to edit the test. The plan permits that only "after the developer has seen it",
  and only after the freeze, from K on.
- The 46-07 rehearsal cannot catch it. It rehearses the record checks in memory, not the commit
  structure.

This is the trap recorded from Phase 39: a gate test that passes unruled and fails once answered.

**Fix (before K):** Plant the real K, at which the record is always the skeleton. Then add a
post-R rehearsal of the commit-structure tests.

```python
def test_the_frozen_record_branch_is_load_bearing(monkeypatch) -> None:
    # K once recorded (the record at K is the skeleton by 46-08), else HEAD before K.
    freeze = _planted_freeze(_freeze_commit_for_test())
    assert _freeze_surface_problems(freeze) == []
    ...
```

Rehearse the commit-structure tests over a ruled HEAD, in memory, as `probe1.py` does:

```python
def test_the_k_tests_hold_over_a_ruled_head(monkeypatch) -> None:
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    ruled = g.rehearse("all_accept").replace("on 2026-01-01;", f"on {g.PHASE_OPENING_DATE};")
    real = _blob_at
    monkeypatch.setattr(
        sys.modules[__name__],
        "_blob_at",
        lambda c, p: ruled.encode() if (c, p) == (head, g.CHECKPOINT_RELATIVE_PATH) else real(c, p),
    )
    for test in (test_the_freeze_commit_holds_the_frozen_surface,
                 test_the_frozen_record_branch_is_load_bearing):
        test(pytest.MonkeyPatch())   # or call their bodies' helpers directly
```

With the current code, this test fails on `test_the_frozen_record_branch_is_load_bearing`. That
failure is the RED that proves the fix.

## Warnings

### WR46R3-01: 46-08 Task 1 step 2's working-tree diff cannot print `EXIT=0` while S13 holds

**File:** `.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-08-PLAN.md:120`
(step 2) and `:143` (acceptance "Step 2 prints `EXIT=0`"), against `46-01-PLAN.md:111-114` (S13)

**Issue:**

- Step 2 runs `git diff --quiet -- src tests $PH/46-REVIEW-PACKET.md $REC; echo EXIT=$?` and
  requires `EXIT=0`.
- S13, which binds the same task, requires `tests/demo3_run_request_draft.py` to stay ` M`. That is
  the developer's uncommitted re-pin (D46-08).
- Measured at HEAD: the command prints `EXIT=1`, and `git diff --name-only -- src tests` names
  exactly `tests/demo3_run_request_draft.py`.

**Failure scenario:** the 46-08 executor reaches step 2, gets `EXIT=1`, and must stop under S12 or
the acceptance criteria. The gate is never reached. Alternatively, a step-2 "repair" touches the
developer's draft re-pin, which S13 and D46-08 forbid. That outcome is worse.

**Fix:** Exclude the one path S13 pins, and assert it separately:

```sh
git diff --quiet -- src tests ':!tests/demo3_run_request_draft.py' "$PH/46-REVIEW-PACKET.md" "$REC"; echo EXIT=$?
git status --porcelain -- tests/demo3_run_request_draft.py   # prints " M tests/demo3_run_request_draft.py"
```

Do the same in any later working-tree diff. The committed-tree diffs (`git diff --quiet "$K" HEAD
-- ...`) are unaffected.

### WR46R3-02: Any later edit to the four run_service modules or the gate module turns the packet tests red for good (CR46R2-01 consequence 2, still open for code)

**File:** `tests/v6_closing_packet.py:294-299` (`frozen_code_problem`), `406-409` (`_code_problem`),
`423-425` and `448-450` (raised from `_py_value` and `gate_value`)

**Issue:**

- From K on, every `py` and `gate` value requires the imported module's working bytes to equal its
  blob at K.
- 46-08 freezes `src` and `tests` only from K to R. After R, the run service is the next
  milestone's working surface.
- Any byte change to `run_service_{entry,lifecycle,request,terminal}.py` or
  `tests/v6_closing_gate.py` therefore makes the render raise `LocatorError`, and makes
  `figure_problems` and `block_problems` non-empty. A comment-only change does it. The tests are
  part of every governed full suite.
- Re-rendering cannot repair it: the render raises. Editing the packet breaks the frozen-surface
  test. So the only way back to green is to edit a Phase 46 test, which is a developer stop under
  the project's D46-12-style rule.

The fix report states this limit ("an edit to the frozen surface itself still turns the packet test
red. This is by design"). It is the same consequence that round 2 named for `run_service_*.py`,
though, and it lasts after the freeze ends.

**Failure scenario (reproduced in the scratch clone):** after R and S, commit `# a later
comment-only edit` appended to `run_service_lifecycle.py`. Then:

- `test_every_figure_traces_to_its_source`, `test_service_figures_are_derived_by_code`,
  `test_review_packet_is_the_renderers_output` and `test_the_committed_packet_passes_every_sweep`
  fail;
- the message is `src/hayes_verify/run_service_lifecycle.py: the imported module differs from its
  blob at 6f627cdf43`;
- the result is `4 failed, 27 deselected`.

**Fix:** From K on, compute `py` and `gate` values from K's own tree, not from the imported
objects. That removes the fixer's objection that dependencies resolve to current versions:

- export `git archive K -- src tests` to a temporary directory;
- run `./.venv/Scripts/python.exe -I -c ...` there, with `sys.path` set to that directory's `src`
  and `tests` only;
- read the attributes the locators name.

Every import then resolves inside K's tree. `frozen_code_problem` can then be dropped from K mode,
and `_bound_problem` applies only before K. If this is not done, carry the limit into the 46-08
SUMMARY and the v6.0 close as an explicit debt item: the first run_service edit of the next
milestone must re-pin Phase 46 tests.

### WR46R3-03: A `::` node-id suffix carries any digits past the number sweep

**File:** `tests/v6_closing_packet.py:1082-1085` (`_REFERENCE_SPAN_RE`, the `(?:::\w+)?` branch),
`1129-1134` (`_known_reference` checks only the part before `::`), `1137-1147`

**Issue:** The round-2 fix requires a span's path to be tracked. A node id after `::` is any `\w+`,
however, and is never checked. Measured:

- `unmeasured_number_problems("Closed: \`tests/test_v6_closing_gate.py::items_13_of_14\`.") == []`.
- Planted after `RULED_INTRO` in the committed packet, the line ``Closed:
  `tests/test_v6_closing_gate.py::items_13_of_14_fixed`.`` gives `[]` from each of
  `unmeasured_number_problems`, `ruling_text_problems`, `assessment_problems` and `block_problems`.

This is the WR46-05 and WR46R2-02 threat again: a renderer edit, which the byte binding then
accepts.

**Fix:** Remove a node span only when the node is defined at the evaluation commit:

```python
def _known_reference(span: str, known: References, root: Path = REPO_ROOT) -> bool:
    if "/" in span:
        path, _, node = span.partition("::")
        if path not in known.paths:
            return False
        return not node or node in defined_test_names(root)
    return span in known.names
```

Add the planted leg above, plus a disarm leg.

### WR46R3-04: The ruling-claim sweep misses any wording with a word between "the developer" and the verb, and any passive form

**File:** `tests/v6_closing_packet.py:1176-1180` (`RULING_CLAIM_RE`)

**Issue:** The pattern needs the verb immediately after `the developer`. Each of these gives `[]`
from both `ruling_text_problems` and `assessment_problems`:

- `The developer has accepted the service.`
- `The developer already approved the debt.`
- `Accepted by the developer on 2026-11-02.`
- `The developer chose Accept as built.`
- `These items carry little risk.`

A claim that the developer ruled is the T-1-07 shape that this sweep is the named check for.
Round 2 did not change this pattern, but no earlier round reported the gap.

**Fix:** Widen the pattern to cover an intervening word, the passive form and the missing verbs:

```python
_RULING_VERBS = r"(?:rule[sd]?|accept(?:s|ed)?|select(?:s|ed)?|approve[sd]?|decide[sd]?|chose|chosen|pick(?:s|ed)?|agree[sd]?)"
RULING_CLAIM_RE = re.compile(
    rf"\bthe developer\b(?:\s+\w+){{0,2}}?\s+{_RULING_VERBS}\b"
    rf"|\b{_RULING_VERBS}\s+by\s+the\s+developer\b"
    r"|^\*\*(?:Option selected|Options selected|Selected)",
    re.IGNORECASE | re.MULTILINE,
)
```

Then do two things:

- Re-run every sweep over the 126 pinned texts and the committed packet. The packet's own "was
  given a disposition by the developer" must stay clean; check it.
- Add `little risk`, `low-risk` and `no risk` to `ASSESSMENT_WORDS`, with planted legs.

## Info

### IN46R3-01: The digit sweep is ASCII only, and a number spelled in words passes

**File:** `tests/v6_closing_packet.py:1078` (`DIGIT_RE = [0-9]`)

**Issue:** Each of these gives `unmeasured_number_problems == []`:

- `１３ of １４ debt items are fixed.` (fullwidth digits);
- `Thirteen of fourteen debt items are fixed.`

Words are a limit of any digit sweep. Non-ASCII digits are a choice of regex.

**Fix:** Use `re.compile(r"\d")`, which matches every Unicode decimal digit. Then do one of two
things: list a closed set of number words (`one`..`twenty`, `dozen`, `hundred`), with planted legs;
or state in the packet's opening that figures in words are not swept.

### IN46R3-02: `blob_at` runs `git show <rev>:<path>`, which fails under a long checkout path on Windows

**File:** `tests/v6_closing_packet.py:134-136`

**Issue:** Without `--`, `git show` lstat()s its argument as a worktree path to rule out
ambiguity. In the scratch clone, whose root path is long, 17 packet tests failed with `fatal:
failed to stat '<sha>:.planning/phases/45-.../45-VERIFICATION.md': Filename too long`, until I set
`core.longpaths true`. This repository's short root path hides the problem.

**Fix:** `_git_out(root, "cat-file", "blob", f"{commit}:{path}")`. Alternatively, keep `show` and
append `"--"` after the revision argument.

### IN46R3-03: The working packet and the working record are never compared to their committed blobs

**File:** `tests/test_v6_closing_packet.py:1530-1532` (`_committed_bytes` reads the working file);
`tests/test_v6_closing_gate.py:1248-1251` (the record on disk), `1564-1567` (the R check reads the
record at HEAD)

**Issue:** The fix report says that from K on "no call reads HEAD, the index or the working bytes of
a non-code path". That is not true of the two files the tests open. Two consequences:

- After K, an uncommitted edit of the packet together with the renderer passes the packet tests.
  `_freeze_surface_problems` compares committed blobs only.
- An uncommitted ruled record that was never committed passes
  `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`. Meanwhile
  `_ruling_commit_problems` sees the skeleton at HEAD and returns `[]`.

Today, only the 46-08 shell commands close both gaps. Gate-plan trap 2 explains why the record is
not compared to HEAD in a test.

**Fix:** Correct the sentence in the fix record. Optionally, once the record at HEAD is not the
skeleton (that is, after R), assert that the working record and the working packet equal their
blobs at HEAD. That check cannot fire between writing the answers and R.

### IN46R3-04: Before K, a write_packet run before `git add` cites the wrong tree id for a new file

**File:** `tests/v6_closing_packet.py:216-265` (`_index`, `index_modes`, `content_id` with
`at=None`)

**Issue:** A directory's working-mode tree id is built from index entries. A file that is new under
a cited directory and not yet staged is left out. This applies to `schemas` and the six
`.planning/phases/40-45` directories, which the `rulings_files_phase_NN` FIGs cite as trees. If
`write_packet()` runs before the file is staged, the packet cites a tree id that the commit does not
hold, and the commit is red. Requirement (a) holds only when staging comes first.

**Fix:** Say this in the `write_packet` docstring and in 46-07's fix-commit rule ("stage, then
`write_packet()`, then commit"). Alternatively, have `write_packet` refuse to run when
`git ls-files --others --exclude-standard -- <cited dirs>` is non-empty.

### IN46R3-05: Any agent that makes the two commits in the planned shape satisfies every Phase 46 test

**File:** `tests/test_v6_closing_gate.py:1553-1578` (`_ruling_commit_problems`), and
`46-08-PLAN.md:332` (T-46-70)

**Issue:** This answers focus question 4. The tests check the shape of the record and of the K..R
commits. They do not check who answered.

- A record written by `apply_answers` with a date inside the window passes every Phase 46 test,
  once committed alone on the ledger commit. This holds whoever wrote it, as the clone run shows
  (all green except CR46R3-01).
- T-46-70's cell cites `test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` as
  failing "on a record without the orchestrator's provenance". The provenance line is a fixed
  sentence, though, and any author can write it.

Under CLAUDE.md § Human checkpoints, the blocking checkpoint is the only mitigation. The
in-repository checks are hygiene.

**Fix:** In T-46-70, name the checkpoint itself as the control for authorship, and the cited tests as
shape checks only. No code change is possible.

---

_Reviewed: 2026-11-02_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
_Round: 3_
