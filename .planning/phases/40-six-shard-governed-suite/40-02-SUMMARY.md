---
phase: 40-six-shard-governed-suite
plan: 02
requirements: [SHARD-04]
commits: [6852e3d015, 2b638d16c8]
---

# Phase 40 Plan 02: unruled shard-edits record and D40-06 comparator Summary

The unruled checkpoint record `40-CHECKPOINT-SHARD-EDITS.md` was written by `render_record()`,
with the nine structural tests of `tests/test_suite_shard_signed_list.py`; the D40-06 comparator
and its planted controls are in `tests/test_suite_shard_completeness.py` (four tests); two
`files` rows were added to shard-1 of the manifest. No answer is described and none is
expected here. No existing node of any file was edited.

## Facts

- N0 = 265 (porcelain at HEAD 1746548a7f). After each commit: 265. Before each commit: 268 and 267.
- Task 1 commit `6852e3d015`; Task 2 commit `2b638d16c8`.
- Fence of the plan, joined by LF: sha256 `ec6f45dc75589be894ec2750342ff6e1ee235868b031eb1948ab74d29942b7ba`
  (equal to the plan's pin); the generator for the literals asserted it, 58 rows, and the absence
  of non-ASCII characters and of the four steering words in the fixed text.
- Record on disk: sha256 `a0a51deba10494196af7f24af93d5ebc94a5c98330f660fa4dcd913bfaef75fb`,
  26386 bytes, CR count 0. It equals `SKELETON_SHA256` (the record is the rendered skeleton).
- `QUESTIONS_DIGEST` = `8143038fe4fef9a84ba126bd11dbb980940c4efdf62c2e50b04766569103f5bb`
- `PREAMBLE_DIGEST` = `c3b9e92d0f7e322c7d16fdee3f20ce07b5b870e4266630de989c0d4a37a7dfbb`
- `SKELETON_SHA256` = `a0a51deba10494196af7f24af93d5ebc94a5c98330f660fa4dcd913bfaef75fb`
- Question lengths (BLOCKS, in order D1..GM): 1411, 756, 740, 830, 641, 1816, 2058, 2423, 566, 626,
  1170 (total 13037). Longest question: G3, 2423 characters. These equal the plan's measured lengths.
- Shard-1 AST floor after both rows: 1447 (recorded 1985); not near the limit. Floors now
  [1447, 1404, 1236].
- Manifest vs the opening commit: `git diff --numstat` 3 added, 0 removed (the 40-01 row and the two
  rows of this plan). Tool vs the opening commit: 143 added, 0 removed (unchanged by this plan).
- Paths under tests/, scripts/ and .planning/suite-runtime/ that differ from the opening commit and
  are not additions: `M scripts/suite_shard_tools.py`, `M tests/suite_shards.json` (nothing else).

## Commits, `git show --name-status --format=`

`6852e3d015`:
```
A	.planning/phases/40-six-shard-governed-suite/40-CHECKPOINT-SHARD-EDITS.md
M	tests/suite_shards.json
A	tests/test_suite_shard_signed_list.py
```
`2b638d16c8`:
```
M	tests/suite_shards.json
A	tests/test_suite_shard_completeness.py
```
Each manifest change is one added `files` row (`git diff --numstat` 1 0): shard-1, sorted position 68.

## Acceptance output, verbatim

Task 1, status/blocks/approved/CR print:
```
[] NOT PERFORMED ['D1', 'D2', 'D3', 'D4', 'D5', 'G1', 'G2', 'G3', 'G4', 'G5', 'GM'] [] 0
```
Task 1, plan-text comparison (exit 0):
```
58 [] [1411, 756, 740, 830, 641, 1816, 2058, 2423, 566, 626, 1170]
EXIT=0
```
Task 1, record-text comparison (exit 0):
```
11 [] 0
EXIT=0
```
`grep -c "^def test_" tests/test_suite_shard_signed_list.py` printed `9`;
`grep -c "NOT YET RULED"` on the record printed `35`.

Task 2: `grep -c "^def test_" tests/test_suite_shard_completeness.py` printed `4`;
`grep -c "subprocess"` printed `0`. Real-tree print:
```
['scripts/suite_shard_tools.py', 'tests/suite_shards.json'] rows {}
```
Baseline checks after Task 2: porcelain count `265`; `git diff --quiet -- pyproject.toml src schemas
contracts .gitignore; echo EXIT=$?` printed `EXIT=0`; the conftest/`tests/__init__.py` presence count
printed `0`; `git diff --quiet HEAD -- <record>` exit 0; `git ls-files --eol` shows `i/lf w/lf` for
all four files. No test process left running (count 0). Ruff on the two new files: `All checks passed!`.
Both new files: 0 non-ASCII bytes, 0 lines over 100 columns, no tab, no `monkeypatch` text.

## Run summary lines, verbatim

- New signed-list file alone, before the manifest row: `9 passed in 0.67s`
- Task 1 pre-commit (signed_list, partition, measurement): `1 failed, 61 passed in 110.31s (0:01:50)`
  The one failure was `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned`
  reporting `untracked manifest file gained: tests/test_suite_shard_signed_list.py`: the new file was
  in the manifest and not yet committed. It is the pinned-untracked check seeing the new file before
  its commit, not a defect of the file; the same three files after the commit follow.
- Task 1 sweeps after the commit (five named targets): `12 passed in 196.01s (0:03:16)`
- Task 1 verify command after the commit (signed_list, partition, measurement): `62 passed in 109.69s (0:01:49)`
- Task 2 new file alone (before commit): `4 passed in 10.72s`
- Task 2 sweeps after the commit: `12 passed in 23.92s`
- Task 2 verify command after the commit (completeness, signed_list, partition, pins): `42 passed in 59.37s`
- Task 2 new file alone after the commit: `4 passed in 10.19s`
- measurement + six_tools after the commit: `51 passed in 59.88s`

## Answered forms rehearsed in memory, and the result of each

Built in memory only with `record_answer`; nothing answered was written to disk. For each, the
check was `checkpoint_problems == []`, the derived status, `approved_items`, `unruled_form` equal to
the rendered skeleton, and no M1..M4 id whenever the D2 route's block is not `Approve`. All eight
passed inside `test_rehearsed_answered_forms_stay_sound`:
1. all approved, D2 `Sixth group`, GM approved: PERFORMED; all sixteen ids.
2. all approved, D2 `With G1`, GM unasked: PERFORMED; all sixteen ids.
3. every group `Not ruling now` (D2 `Sixth group`, D3 `Leave unedited`): PERFORMED; empty set.
4. G2 typed `Other` (D2 `With G1`, the rest approved): PERFORMED; sixteen ids less E4, E5, E5a.
5. only call 1 answered (D1 to D4): PARTLY PERFORMED; only E10.
6. D2 `Sixth group`, GM unasked: PARTLY PERFORMED; all ids except M1..M4.
7. D4 typed (D2 `With G2`): PERFORMED; `decision` None, `asked` true.
8. D2 typed: PERFORMED with GM asked; no M id. D4 unasked: `decision` None, `asked` false.
In addition `test_every_answer_form_is_buildable_and_parses_back` built every offered label of
every block and seven typed forms per block (one line, several lines, a line of four backticks,
a fence line inside, a heading and status lookalike, empty, padded with a pipe and backticks), and
refused ten bad forms (label not offered by the block, `Other` as a label, both label and typed, neither,
a CR byte, an unknown block, three bad dates) plus a second answer to one block.

## RED discipline, in memory

Per-rule disarm of the planted-defect controls, with nothing written to disk (scratch scripts in
`$SP/40-02/`): each of the eight defects (half-filled block, reworded question, changed label,
changed description, `(Recommended)` marker, differing status, deleted block, preamble sentence)
was reported with its own message (`armed=True`), was silent once its one rule was blinded
(`disarmed_silent=True`), and was reported again after restore (`restored=True`). For the comparator,
blinding `completeness_problems`, `changed_nodes`, `touched_paths` or `manifest_change` in memory
turned named tests red (for example `completeness_problems` blinded: the second and third tests
fail; `changed_nodes` blinded: the first and second fail) and each was green again after restore.
Blinding the D2 route made `approved_items` return the empty set for the GM-under-`Sixth group` case.

## Deviations

- The completeness file was first written into the repository while the Task 1 pre-commit run was
  in progress; it was moved to the scratchpad at once, before Task 1's commit, and re-installed for
  Task 2. It was never committed in Task 1 and was never part of a run that reported a result.
- `approved_blocks` and `approved_items` raise `ValueError` on a record that has any
  `checkpoint_problems` (fail closed). The plan does not say this; it adds no path that approves.
- `questions_digest` also covers each block's id and Covers field, not only header, question and options.
- `parse_checkpoint` returns `covers` as the field's text (a string), as `BLOCKS` holds it.
- In the node comparison, a first import or first docstring gained by an empty file is named
  (`<imports>`, `<module docstring>`); this only matters for an empty file and is untested against
  the real tree.

## Not verified

- Whether AskUserQuestion accepts a question of 2423 characters: not measured, not called.
- No full-suite or other-shard run was made. The line-length and four other sweeps named in the plan
  were run and read `12 passed` twice.
- Top-level statements other than function, class, assignment and import (a conditional block, a
  bare expression) are not nodes, so a change confined to one is seen at file level only.
  This is stated in the completeness module docstring; the plan's preamble limits do not mention it.
- The real HEAD or bound assertion of D40-06 is not written here (a later plan, by the answer to D1).
- No `with ... as monkeypatch` or consumption-record name is in the new files; the sweeps that
  check this read green on the committed files.
- Whether the record is accepted as ready by plan 40-03: not decided here. This executor ruled on
  nothing and called no AskUserQuestion.

## Known Stubs

None.
