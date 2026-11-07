---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 04
subsystem: closing gate (SC4 over committed trees, no-action rule, F and the committed-alone rule, the unruled skeleton, the EMS record shape)
tags: [HGATE-04, HGATE-02, SC4, D51-04, D51-05, D51-06, T-51-27..T-51-33]
requires: [51-03]
provides:
  - tests/v61_closing_gate.py (claude_md_problems, RUN_ACTION_WORDS, no_action_problems, freeze_commit_from, freeze_commit, ruling_commit_problems, committed_ruling_problems)
  - tests/test_v61_closing_gate.py (9 new tests, 28 in total)
  - 51-CHECKPOINT-CLOSING-GATE.md (the unruled skeleton, committed)
  - 51-EMS-RECORD.md and 51-EMS-CHECK.py.txt (D51-05)
affects: [51-05, 51-08, 51-09, 51-11]
tech-stack:
  added: []
  patterns: [pure chain predicate over (sha, parents, files) rows with git only in the builder; planted-defect RED through a scratch pytest plugin in memory, one process per plant]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-CHECKPOINT-CLOSING-GATE.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-CHECK.py.txt
  modified:
    - tests/v61_closing_gate.py
    - tests/test_v61_closing_gate.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions:
  - "Agent choice, not a ruling: a record absent at HEAD is a committed_ruling_problems problem, not read as unruled"
  - "Agent choice, not a ruling: the EMS command section holds no command text; the orchestrator writes it (dispatch forbids the executor to prepare it)"
  - "Agent choice, not a ruling: RECORDS DIFFER is reported, not counted as a problem (D51-05 has the packet disclose a difference)"
metrics:
  duration: about 50 min
  completed: 2026-11-07
  tasks: 3
  files: 6
---

# Phase 51 Plan 04: CLAUDE.md over committed trees, the committed-alone rule, the skeleton and the EMS record Summary

Written by an agent; it rules on nothing. CLAUDE.md is now pinned over committed trees only. No
pinned label, description or value can start a run. F is read from the committed records. A pure
predicate checks that R holds the record alone, after exactly EMS record 2 and one records commit.
The unruled skeleton is committed. The EMS record skeleton and its committed check exist. The
checkpoint has not been performed, and nothing here records a ruling.

- P0 `6f51051f99`, N0 `268` (pre-registered, reproduced). S1 venv path reproduced.
- Pre-registered figures, all reproduced:
  - `SC4=0`;
  - `1e84ed5e89` resolves to `1e84ed5e898910dccc3bcb19511db861d0011ad7`;
  - the HEAD blob of CLAUDE.md is sha256 `615e609a...` and 9477 bytes;
  - CLAUDE.md was last touched at `de26f2aedd`, `D=1`, and `de26f2aedd~1` is `cf5e3de3f1...`.

## Commits

| Task | Commit | Message | Files |
|------|--------|---------|-------|
| 1 | `f5c3d8e941` | `test(51-04): CLAUDE.md pinned over committed trees, no answer starts a run (SC4)` | 3 M |
| 2 | `4863889d0d` | `test(51-04): F read from committed records, the record committed alone after exactly two post-F commits; skeleton (D51-04, HGATE-04)` | 3 M, record A |
| 3 | `a6dfbe7883` | `docs(51-04): EMS record skeleton and its committed check (D51-05)` | 2 A, ledger M |

numstat from `6f51051f99` removes 0 lines in every file (record 365, check 274, EMS record 23,
ledger 96, test file 253, module 235 lines added). No existing assertion, test name or constant
was changed.

## Functions and tests added

Module, Task 1:
- `OPENING_COMMIT`, `CLAUDE_COMMITTED_SHA256`, `CLAUDE_COMMITTED_BYTES` and `CLAUDE_RELATIVE_PATH`.
- `claude_md_problems(opening, later)` reads both blobs through `blob_at`.
- `RUN_ACTION_WORDS`, the ten pinned whole words, compared without case.
- `no_action_problems(options, descriptions, values)`.

Module, Task 2:
- Paths: `CHECKPOINT_RELATIVE_PATH`, `MEASURE_RELATIVE_PATH`, `MISMATCH_RELATIVE_PATH`,
  `EMS_RECORD_RELATIVE_PATH`, `RECORDS_PATHS`.
- `RUN_COMMIT_LINE_RE` and `FreezeCommitError`.
- `freeze_commit_from(measure, mismatch)`, the pure reader, and `freeze_commit()`, which reads the
  committed blobs at HEAD.
- `ChainRow` and `ruling_commit_problems(chain, record, ems_record, records_paths)`, the pure
  predicate.
- `committed_ruling_problems()`, which builds the chain with `rev-list`, `diff-tree
  --no-commit-id --name-only -r` and `rev-list --parents -n 1`.

New tests:
- `test_claude_md_is_unchanged_over_committed_trees`
- `test_the_claude_md_pin_is_load_bearing(monkeypatch)`
- `test_no_answer_value_starts_a_run`
- `test_the_no_action_rule_is_load_bearing(monkeypatch)`
- `test_the_ruling_commit_follows_the_records_commit`
- `test_the_ruling_commit_rule_is_load_bearing`, with 11 synthetic defect chains
- `test_the_freeze_commit_is_read_from_committed_records`
- `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`, which reads the file on disk
- `test_the_committed_record_check_holds_over_a_rehearsed_form`, which loops over the forms and is
  not parametrized

`def test_` count: 28 (cap 40).

## Planted RED (ledger sections `51-04 Task 1`, `51-04 Task 2`)

- Task 1, by the in-memory probe:
  - opening commit `cf5e3de3f1` gives three problems: the blob differs, the sha256 is not the
    pin, and `7646 bytes ..., pinned 9477`;
  - a planted description holding `start` fires, gives `[]` with `RUN_ACTION_WORDS` emptied, and
    fires again once restored.
- Task 2, by the scratch plugin, one process per plant; each run ended `1 failed`:
  - `always-empty`: `AssertionError: R touching two files`;
  - `no-window-count`: `a third commit between F and R`;
  - `no-r-checks`: `R touching two files`;
  - `no-f-check`: `a third commit between F and R`;
  - `first-of-many-lines`: `DID NOT RAISE <class 'v61_closing_gate.FreezeCommitError'>`.

## Check outputs

- Task 2 verify: `(True, [], 'NOT_PERFORMED', 25, None, [])`, exit 0.
- EMS check with no argument: `RECORD 1 NOT PERFORMED`, `RECORD 2 NOT PERFORMED`, `PROBLEMS 0`.
- `--self-test`: `SELF-TEST 12/12`, exit 0.
- `--require-taken 1`: `PROBLEMS 1`, exit 1.
- `grep -c "standars"` on the check prints `0`, and `grep -c "Not performed."` on the record
  prints `2`.

## Test runs (final summary lines, from the output files)

Each final line is pytest's own:

- Task 1, gate file: `23 passed in 6.44s`. After the commit, lint regression and partition:
  `19 passed in 4.06s`.
- Task 2, gate file before the commit: `1 failed, 27 passed in 7.46s`. The only failure was
  `test_the_ruling_commit_follows_the_records_commit`, because the record was not yet committed
  (see deviation 3).
- Task 2, after the commit, gate file, lint regression and partition: `47 passed in 11.03s`.
- Final gate file, after Task 3: `28 passed in 7.61s`.
- ruff on both Python files: `All checks passed!` (each task).
- Floor probe, shard-6 margin: 38 before, 34 after Task 1, 29 after Task 2.

## Deviations from Plan (each is reported, not ruled on)

1. **EMS command section holds no command (Task 3). This is the main deviation.** Two texts
   conflict. The plan asks for research section 4.1's one-line command, in a fence, under
   `## Command prepared for the developer (agent-prepared text)`. My dispatch says I never run,
   prepare or propose an EMS `!` command, and that the record file is a skeleton. I followed the
   dispatch. The section keeps the heading and says the orchestrator writes the command there. So
   no tool call of mine named the EMS tree. The status paragraph says only that no agent runs the
   command. It drops Phase 50's claim that no agent tool call named the EMS tree, because that
   claim is not mine to make for the later orchestrator write. The record/period descriptions
   (Record 1 before shard 1, its commit F; Record 2 after shard 6) sit in the intro paragraph. Each
   `## Record <n>` section is exactly the one line, as the plan requires.
2. **No-action check scope.** The check reads the 75 offered labels, the 75 descriptions and the
   five mapped `LABEL_TO_VALUE` values. A recorded `FREE_TEXT_RECORDED` lies outside
   INTENT_VALUES, so the test asserts that the rehearsed forms record only intent values or
   FREE_TEXT_RECORDED. It then runs the value check over the intent values. Pinned text needed no
   rewording, and QUESTIONS_DIGEST did not change.
3. **A record absent at HEAD is a problem.** `committed_ruling_problems()` returns `[<record>:
   absent at HEAD]`; it does not read an absent record as unruled. This is why the gate file was
   red (1 failed) between writing the skeleton and committing it, and green once committed. The
   plan orders "run the gate test file, then commit". The committed tree was green, measured
   after the commit.
4. **Rules stricter than the plan text in `ruling_commit_problems`.** Each commit from F up to R
   must have the previous one as its only parent. This catches a side-branch commit that
   topological order would hide. An empty chain and "no commit after F changes the record" are
   also problems. `FreezeCommitError` raised inside `committed_ruling_problems` becomes a problem
   string.
5. **Extra public names.** `freeze_commit_from` (the pure reader the in-memory test uses),
   `FreezeCommitError`, `CHECKPOINT_RELATIVE_PATH`, `RECORDS_PATHS`, `CLAUDE_RELATIVE_PATH`,
   `ChainRow`, `FREEZE_UNREAD_PROBLEM` and `RECORD_ABSENT_PROBLEM`. Also one new module import,
   `import hashlib` and `import json` (standard library). The SC4 subprocess goes through the
   existing `packet._run_git`, so the test file gets no new import.
6. **`claude_md_problems` checks both blobs.** It checks the SHA-256 and byte count at `opening`
   and at `later`, not only at `later`.
7. **EMS check choices.**
   - `RECORDS DIFFER` is not counted as a problem (D51-05: the packet discloses a difference).
   - A TAKEN record needs exactly one Date line with a calendar date, exactly one line naming this
     repository's HEAD, and exactly two closed fences.
   - It reports ABSENT for a missing heading and MALFORMED otherwise.
   - The self-test has 12 cases, not 7: it adds require-taken, a non-calendar date, a missing
     heading and CRLF.
   - The repository-HEAD lines of the two records are not compared, since they are taken at
     different commits.
8. **Extra assertions in new tests.** These cover:
   - quote-span and part-of-word negatives for the action words;
   - near-miss `Run commit F` lines and a non-hex `run_commit` that falls through to the mismatch
     record;
   - `freeze_commit()` is None or 40 hex, and never HEAD;
   - `RECORDS_PATHS` pinned;
   - a reworded-question control in the rehearsed-form test.
9. **Process.**
   - In Task 1 I used one short Python heredoc to add `import hashlib` and tidy one line of my own
     new code. It encoded first and replaced through a temp file. Every later script was written
     with the Write tool.
   - I used `sed -i` three times on my own new or scratch lines: one test-file path literal, one
     plugin line, and one expected value in the new check.
   - RED used a scratch pytest plugin, not a separate disarm inside each test, as in 51-03.

No stop trigger occurred: no denial, no cut-off run, no unreproduced figure and no unlisted path.

## Known Stubs

- `51-EMS-RECORD.md` § Command prepared: the command text is left for the orchestrator, by
  design (deviation 1).
- Both records read as unperformed until the developer's `!` records exist (51-08).
- The checkpoint record is the unruled skeleton until 51-09.

## Threat Flags

None. There is no network, src, scripts or schema surface. The register names these tests and
checks, and all of them are present and passing:
- T-51-27..T-51-31: the tests named in the register;
- T-51-32: the EMS check self-test;
- T-51-33: the `standars` grep, which prints 0.

## S7 and baseline at return

- `sha256sum CLAUDE.md`: `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
- Both protected paths ` M`.
- `git show HEAD:CLAUDE.md | sha256sum`:
  `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`.
- `SC4=0`.
- After each commit:
  - porcelain 268;
  - `EXIT=0` for pyproject/src/schemas/contracts/.gitignore;
  - conftest count 0;
  - `.planning/STATE.md` unchanged against HEAD.
- `git diff --quiet 6f51051f99 HEAD -- tests/v6_closing_gate.py tests/v6_closing_packet.py src
  scripts schemas .gitignore pyproject.toml tests/demo3_run_request_draft.py CLAUDE.md` gives
  `EXIT=0`.
- With this SUMMARY written and uncommitted, porcelain is 269.

## Self-Check: PASSED

Commits `f5c3d8e941`, `4863889d0d` and `a6dfbe7883` are in history. The three created files and
three modified files exist, and this SUMMARY exists, uncommitted.
