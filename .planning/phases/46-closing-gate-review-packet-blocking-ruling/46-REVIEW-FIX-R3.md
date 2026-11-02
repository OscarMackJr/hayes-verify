---
phase: 46-closing-gate-review-packet-blocking-ruling
fixed_at: 2026-11-02
review_path: .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-R3.md
iteration: 3
fix_scope: R46-10 (CR46R3-01, WR46R3-01..WR46R3-04) and R46-11 (IN46R3-01..IN46R3-04 where cheap; IN46R3-05 disclosure only)
findings_in_scope: 10
fixed: 9
skipped: 1
status: partial
base: f5f8b8539f
head_before_this_file: 0f82b2e73d
---

# Phase 46: Code Review Fix Report, round 3

**Source review:** `46-REVIEW-R3.md` (round 3, committed at 7b6a871ef7).
**Rulings:** R46-10 and R46-11, as recorded verbatim in `46-RULINGS-EXECUTE.md`. This file
records what was changed. It is not a ruling, and it authors none.

**Summary:** 10 findings. The Critical and all 4 Warnings are fixed. Of the 5 Info items, 4 are
fixed or closed as stated limits (IN46R3-01..IN46R3-04) and 1 is a disclosure only
(IN46R3-05, no code change possible). 9 commits, one per finding; this file is committed last.

Each new check has a RED that is a test failing on its own assertion, against the code before the
fix or against a draft with the check absent, and an in-memory load-bearing leg through the
`monkeypatch` fixture parameter. None is an ImportError. The RED and GREEN lines are verbatim in
`46-RED-OBSERVATIONS.md`, which was only appended to (292 lines added, 0 removed).

## Disposition by id

| Id | Disposition | Commit | RED | GREEN |
|----|-------------|--------|-----|-------|
| CR46R3-01 | fixed | 82f167b841 | `1 failed, 1 passed in 8.47s` | `60 passed in 19.33s` (gate file); packet file `31 passed in 177.16s (0:02:57)` |
| WR46R3-01 | fixed (plan text, line-neutral) | d3629171a0 | n/a: no test check; measured `OLD_EXIT=1`, new `EXIT=0` | n/a |
| WR46R3-02 | fixed | 77cee25d00 | `1 failed in 1.49s`; binding checks `2 failed in 4.58s` | `34 passed in 187.18s (0:03:07)` (packet file); `60 passed in 19.27s` (gate file) |
| WR46R3-03 | fixed | 2276f8d397 | `1 failed in 0.59s` | `35 passed in 178.63s (0:02:58)`; `60 passed in 19.07s` |
| WR46R3-04 | fixed | 62fe496ffb | each form `[]` (probe); `1 failed in 0.70s` | `36 passed in 178.38s (0:02:58)`; `60 passed in 19.07s` |
| IN46R3-01 | fixed in part (Unicode digits; words not swept, stated) | 0f82b2e73d | `1 failed in 0.78s` | `37 passed in 184.02s (0:03:04)`; `61 passed in 22.06s` |
| IN46R3-02 | fixed | 1aef075815 | n/a: no check; clone probe `blob_at ERROR git show exited 128`, after `blob_at OK 9290` | `36 passed in 182.96s (0:03:02)`; `60 passed in 19.36s` |
| IN46R3-03 | fixed | 544b85007c | `1 failed in 0.62s` | `61 passed in 24.12s` (gate file) |
| IN46R3-04 | closed as a stated limit (docstring) | 819c2e0e0b | n/a: no check | `36 passed in 181.99s (0:03:01)` |
| IN46R3-05 | disclosure only, below | none | n/a | n/a |

Final runs at 0f82b2e73d, one file at a time: `37 passed in 182.37s (0:03:02)` (packet file) and
`61 passed in 21.61s` (gate file).

## What changed, by id

### CR46R3-01: the record-branch leg planted K as HEAD

- `test_the_frozen_record_branch_is_load_bearing` reads K as the other K tests do
  (`_freeze_commit_for_test()`): K once recorded, HEAD before K. The record at K is the skeleton
  in every state of 46-08.
- New: `test_the_k_and_r_tests_hold_over_a_ruled_head`. It plants in memory whatever of the
  46-08 sequence does not exist yet: the ledger commit L recording K alone on K, and R holding a
  ruled record alone on L. It routes the readers through the plant (`_blob_at`, `_parents`,
  `_commit_files`, `_first_holder`, `_last_touch`, the reader's HEAD and ancestry, the ledger and
  record on disk) and runs the ten tests that read K, R, HEAD or the record on disk. The ruled
  record is the rehearsed `all_accept` form dated SYNTHETIC_PROVENANCE_DATE, read with the ruling
  window moved onto that date. Nothing is written. It also checks that the plant is live: the
  old K-is-HEAD leg is red over it, R is the planted commit, and a crowded R is reported.
- `test_the_ruled_head_rehearsal_is_load_bearing`: planted with the skeleton instead of a ruled
  record, the old leg passes. Only the ruled plant exposes the trap.
- `_ruling_commit_problems` reads R through a new `_last_touch`, so the plant can route it.
- **Audit for the same trap.** Every gate and packet test was run over the real 46-08 sequence in a
  scratch clone (table below). The RED rehearsal found only this one leg in the gate file. In the
  packet file, `test_py_and_gate_values_are_bound_to_this_repository` held only because the old
  design applied the before-K binding from K on too; after WR46R3-02 it is pinned to the
  before-K path, which is the one it tests. No other test was found that holds only unruled or
  only before K.

### WR46R3-01: 46-08 step 2 could not print `EXIT=0`

`46-08-PLAN.md` line 120 now reads `git diff --quiet -- src tests
':(exclude)tests/demo3_run_request_draft.py' $PH/46-REVIEW-PACKET.md $REC; echo EXIT=$?`. A
separate `git status --porcelain -- tests/demo3_run_request_draft.py` must print
` M tests/demo3_run_request_draft.py`. The acceptance on line 143 names both. No other
`git diff --quiet` in the plan compares the working tree with HEAD over `tests`:

- lines 145, 175, 177 and 271 compare `"$K" HEAD`;
- line 173 compares the record alone;
- line 306 compares two commits.

**Line shift: none.** Both edits are within existing lines; the plan has 345 lines before and
after (`git diff --numstat`: 2 added, 2 removed).

### WR46R3-02: code values from K's own tree

Before K nothing changes. From K on, `frozen_report(root, K)`:

1. writes every blob of K under `src`, `tests`, `schemas` and `docs` to a `tempfile` directory
   outside the repository, with each file's bytes checked against its blob id
   (`write_frozen_tree`). The gate module reads the last two at import; that was measured.
2. runs `<root>/.venv/Scripts/python.exe -I -B -c FROZEN_PROGRAM` once. The program imports the
   four run_service modules and the gate module from that tree alone and reports their constants
   and every loaded module file.
3. refuses the report (`frozen_binding_problems`) if a module was not imported from its own path in
   that tree, or if any module came from this repository's `src` or `tests`.

The report is cached per full commit. It took about 2.1 s. `frozen_code_problem` and
`_code_problem` are removed. The binding is kept: values come from K's exact blobs, checked by id.

These Phase 46 tests changed:

- The second half of `test_from_k_on_the_packet_is_evaluated_at_k_alone` held that a working edit
  of the gate module is refused from K on. It now holds that the edit moves nothing.
- `test_py_and_gate_values_are_bound_to_this_repository` is pinned to the before-K path.

**Residual, stated.** The independent routes in `tests/test_v6_closing_packet.py` still read the
live modules:

- `_service_expected`, `_independent_value` and the planted `STATES` legs;
- `p.g.QUESTIONS` in the questions test;
- the py FIG commands, which import the installed package.

A later byte change that leaves the cited values unchanged leaves every test green. The comment
edit in the clone, step E and step G, proves it. A later edit that changes a cited value, such as
a new lifecycle state, still turns those independent checks red.

### WR46R3-03: node ids

`References.nodes` holds the (path, name) of every `def test_` under `tests` at the evaluation
commit. A `path::node` span is removed only when that test is defined in that file. Otherwise the
whole span stays in the swept line.

`REFERENCE_SPANS`, a Phase 46 test input, named `::test_x`, which is defined nowhere. It now names
`test_the_freeze_commit_line_is_read_exactly`. Its assertion is unchanged.

### WR46R3-04: claim forms

Up to two words may stand between "the developer" and the verb. The passive
`<verb> by the developer` is caught. The verbs gain `chooses`, `chose` and `chosen`.

Self-trip check: no match in any of these:

- the 126 pinned texts;
- the how statements and the pair-rule disclosure;
- the header statements;
- the skeleton;
- the committed packet's scannable text.

In quote bodies the pattern matches twice, both in Phase 43 quotes. Those quotes are not
agent-recorded, so they are not swept.

**Not added**, because they fall outside the forms R46-10's question named:

- the review's assessment words (`little risk`, `low-risk`, `no risk`);
- the further verbs `pick` and `agree`.

### IN46R3-01

`DIGIT_RE` is now `\d`. Figures spelled in words are not swept, which is a stated limit.

### IN46R3-02

`blob_at` uses `git cat-file blob`, and the `rev-parse <rev>:<path>` calls gain `--verify`.

### IN46R3-03

`test_the_packet_and_record_on_disk_are_their_committed_copies` checks two things:

- the packet on disk equals its blob at HEAD, always;
- the record on disk equals its blob at HEAD once the record at HEAD is ruled.

It is also part of the CR46R3-01 rehearsal.

Correction to the round-2 fix record: the sentence "no call reads HEAD, the index or the working
bytes of a non-code path" was not true of the two files the tests open.

### IN46R3-04

Not built from the working tree. Measured: `schemas`, a cited directory, holds two
untracked-not-ignored files in this tree, which T-1-11 protects. The two alternatives were:

- including untracked files, which would make the `schemas` id differ from HEAD until K;
- refusing to render while untracked files exist, which would refuse always.

The `write_packet` docstring states the limit and the order: stage, render, commit.

## The 46-08 sequence in a scratch clone

The clone was made with `git clone --shared` of 0f82b2e73d, local only, under the session
scratchpad.

- Clone settings: `core.longpaths true` and `core.autocrlf false`. The remote was removed.
- Interpreter: `./.venv/Scripts/python.exe`, through a junction to this repository's venv, removed
  afterwards. `PYTHONPATH` pointed at the clone's `src`.
- Each run covered both Phase 46 files in one process with `-p tests.aa4_suite_netblock`.
- Every synthetic record exists only in the clone. It is a test input, not a developer statement.

| Step | State in the clone | Result |
|------|--------------------|--------|
| A | HEAD 0f82b2e73d, unchanged | `98 passed in 215.43s (0:03:35)` |
| B | Task 1 step 3: the ledger on disk holds `**Freeze commit K:** 0f82b2e73d...`, uncommitted; the amended step-2 command prints `EXIT=0` | `98 passed in 166.66s (0:02:46)` |
| C | L 626d150991 (the ledger alone, on K); R d05dbd3fe5 (a synthetic record alone, on L, every item answered by `apply_answers`, dated 2026-01-01 per S11) | `1 failed, 97 passed in 200.83s (0:03:20)`: only `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`, by design (below) |
| D | C, then S committed (a new 45 rulings file, appends to 45-VERIFICATION.md, 45-CONTEXT.md and STATE.md, a new schema), plus an uncommitted edit of 44-VERIFICATION.md | `1 failed, 97 passed in 191.36s (0:03:11)`: the same single test |
| E | D, then T: a comment-only line appended to `src/hayes_verify/run_service_lifecycle.py`, committed | `1 failed, 97 passed in 169.57s (0:02:49)`: the same single test; no packet test fails (WR46R3-02) |
| F | a second branch at L; R' 1f378239dd: the same synthetic record dated PHASE_OPENING_DATE (2026-11-01), alone on L | `98 passed in 170.68s (0:02:50)` |
| G | F, then S and T as in D and E, with the uncommitted 44-VERIFICATION.md edit | `98 passed in 201.71s (0:03:21)` |

**Step C needs a decision.** The brief asked for a record dated 2026-01-01 (S11) and 0 failed at
every step. These two cannot both hold.

- `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` refuses a record on disk that is
  dated SYNTHETIC_PROVENANCE_DATE. This is the CR46-01 rehearsal mark, and the test does it by
  design.
- In the K/R tests the CR46R3-01 failure is gone. The S11-dated R passes every one of them.
- Steps F and G repeat the sequence with the record dated inside the ruling window, as a real R
  would be. That is the reviewer's choice too. Both read 0 failed.

The orchestrator should decide whether the in-window clone record was acceptable. It was written
only in the scratch clone.

**Long paths (IN46R3-02).** A second scratch clone of 62fe496ffb, with `core.longpaths false`
after checkout, was probed. The path to the Phase 45 report is 232 characters there.

| Code | `blob_at` | `content_id` |
|------|-----------|--------------|
| before the fix | `ERROR git show exited 128` | `OK a5e979c3c7` |
| after the fix | `OK 9290` | `OK a5e979c3c7` |

## IN46R3-05: disclosure

This item answers the review's focus question 4. The Phase 46 tests check the shape of the record
and of the K-L-R commits. They do not check who answered.

- A record written by `apply_answers` with a date in the ruling window passes every Phase 46 test
  once it is committed alone on the ledger commit. That holds whoever wrote it. Steps F and G
  above show it: a synthetic record passed.
- The provenance line is a fixed sentence that any author can write.
- The cell of T-46-70 in `46-08-PLAN.md` names `test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer`
  as failing "on a record without the orchestrator's provenance". That test is a shape check only.

The only control on authorship is the blocking `checkpoint:human-verify` gate itself (CLAUDE.md §
Human checkpoints), performed by the developer through the orchestrator's own AskUserQuestion. No
code change can close this. The plan's T-46-70 cell is not edited here; R46-11 named this item a
disclosure.

## Other disclosures

- **A commit was amended.** The IN46R3-01 test was first committed as 060483c39b.
  - The Edit tool had written the plant's `１` escapes as literal fullwidth characters.
  - `tests/test_lint_line_length_regression.py::test_the_swept_surfaces_contain_no_tab_or_wide_character`
    was red at that commit.
  - The line was rewritten with ASCII escapes. The same string value was checked:
    `9 passed in 3.12s` for the node and the regression file.
  - The commit was amended to 0f82b2e73d. 060483c39b is no longer on the branch.
  - The ledger section for IN46R3-01 still holds three fullwidth digit characters in its prose.
    The ledger is append-only, so they stay. The regression gate does not sweep the ledger: it
    reads `8 passed` with them present.
- **A guard denial.** One command chained a wait with a pytest launch while a background run was
  still alive. The guard hook denied it: "a pytest is already running ... Wait ten seconds, then
  retry." I treated this as the guard's own concurrency instruction, not as a forbidden verb. I
  waited for the run to end and ran the next test alone. No other command was denied.
- **Commits without a packet-file run.** At d3629171a0 (WR46R3-01, plan text) and 544b85007c
  (IN46R3-03, gate test file only), the packet file was not re-run. Neither commit touches a file
  the packet tests read. The packet file was green at the commits on either side.
- **No packet change.** Every commit that touched `tests/v6_closing_packet.py` re-ran
  `write_packet()`. The packet bytes never changed; sha256 is `963a3155...4b`. No cited module was
  edited.

## Checks held after every commit

- The porcelain count was 268 (N0).
- `git show --name-status --format= HEAD` listed exactly the finding's files.
- No commit message contained a tracking-helper string.
- `ruff check` passed on the edited files only. `_reach_offenders` gave `{}`. The widest line was
  100 columns, and no file held a tab or a CR. `tests/test_lint_line_length_regression.py` read
  `8 passed` at 0f82b2e73d.
- `46-CHECKPOINT-CLOSING-GATE.md` is byte-unchanged (`a6f7e0a3...0515`), still the unruled
  skeleton. The ledger holds no `**Freeze commit K:**` line.
- `git diff --quiet f5f8b8539f HEAD -- src schemas pyproject.toml .gitignore CLAUDE.md` printed
  `EXIT=0`. No Phase 38/39 gate file changed.
- S13 held:
  - `sha256sum CLAUDE.md` printed `0555b210...3ee2`;
  - `tests/demo3_run_request_draft.py` stays `124adcc7...2e05`;
  - both paths still read ` M`;
  - `git diff --quiet ba327723bc HEAD -- CLAUDE.md` printed `EXIT=0`.

---

_Fixed: 2026-11-02_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 3_
