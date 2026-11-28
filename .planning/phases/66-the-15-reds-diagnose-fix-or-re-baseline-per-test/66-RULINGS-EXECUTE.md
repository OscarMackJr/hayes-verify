# Phase 66 -- execute-time rulings

Each ruling was made by the developer in the orchestrator's own `AskUserQuestion` during `/gsd-execute-phase 66`.
The options were agent-prepared, and "(Recommended)" marks the orchestrator's recommendation. Every question, option
list and selection is quoted verbatim. Unless a ruling says otherwise, the developer gave no free-text notes.

### R66-E1 -- 66-02 Task 1 STOP: the `-vv` measurement of #2/#3 ran at net `-v`

**Measured by the 66-02 executor, which made no commit and no real-tree write:**
- The plan's command was `-q -rA -vv` over the two `tests/test_demo0_summary.py` nodes. It printed
  `2 failed in 429.77s (0:07:09)` and `PYTEST_EXIT=1`.
- The `E` lines show `assert ['ems_commit'...IES_MODIFIED'] == []`, `Left contains 3 more items, first extra item:
  'ems_commit'` and `...Full output truncated (3 lines hidden), use '-vv' to show`.
- `grep -c "^E .*'ems_commit'"` printed 6, and `grep -c "^E .*'EXTERNAL_REPOSITORIES_MODIFIED'"` printed 0, where 2
  was pre-registered.
- The output file is `66-02/66-02-vv-out.txt`, sha256
  `539ed5aa640f2e1928f5cbe3b91d917c96f87b6be01599d709f27211f23f3338`.

**Cause, as diagnosed by the executor and accepted by the orchestrator:** pytest's `-q` lowers verbosity by one level,
so `-q -vv` runs at net `-v`. The `collecting ... collected 2 items` header is the `-v` form. The plan's command text
therefore cannot show the middle item. This is a defect in the plan's command, not a code finding.

All other Task 1 steps up to this point matched their pre-registered values. The delta checks held, and nothing was
committed.

**Question (verbatim):** "66-02 STOPPED at Task 1. The `-vv` measurement of #2/#3 used `-q -rA -vv`. `-q` cancels one `-v`, so pytest ran at net `-v` and truncated the diff. The list is 3 items and starts `ems_commit`, but its middle item (MID23) never appears, and the `EXTERNAL_REPOSITORIES_MODIFIED` E-line count is 0 against a pre-registered 2.

So far: nothing committed, no real-tree write, all delta checks hold, and every other Task 1 step matched (gate, extraction digests, pins, readers 958, E lines, clone legs, clean clone). Each run of the 2 nodes takes about 7 min. Options are agent-prepared. How should this be resolved?"

**Options offered, in order:** `Ruled command fix, resume (Recommended)`; `Revise the plan, re-check`; `Accept MID23 unmeasured`.

**Selected (verbatim):** "Ruled command fix, resume (Recommended)"

**Effect:**
- The executor resumes 66-02 at this step. It re-runs only the `-vv` measurement, over the same two nodes, with the
  same flags except `-q` (`-rA -vv`).
- Everything else runs as written, and the plan file stays byte-unchanged.
- The substitution and both outputs, the first run and the re-run, are disclosed in the 66-02 SUMMARY.
- If the re-run's list is not 3 items starting `ems_commit` and ending `EXTERNAL_REPOSITORIES_MODIFIED`, that is still
  a STOP.
- This ruling covers only this one command. It authorizes no other change to the plan.

### R66-E2 -- 66-02 STOP 2: shard figures cannot be collected as the plan is written

**Measured by the 66-02 executor, resumed under R66-E1, with no commit and no write to the real tree:**
- **vv2 passed.** The command was `-rA -vv`. It printed `2 failed in 428.36s` and showed the list
  `['ems_commit', 'ems_latest_tag', 'EXTERNAL_REPOSITORIES_MODIFIED']`, so MID23 = `'ems_latest_tag'`. Output sha256
  `8714a516ff070ed84d50a8e0357db564bac41b7ecac065280be8b946a74f4a7c`.
- **overlay-collect failed its pre-registered figures.** It was pre-registered as 57/1534/1628/1498/1305/3404 = 9426.
  It measured all 0, with `PYTEST_EXIT=2`. Output sha256 `22ee542c2f443c0295e423bc314955c45cf91ed70797585f6181a41d30ff0aad`.
  There are two causes:
  1. The plan passes `-q` twice, so collect prints per-file counts.
  2. The scratch clone sits beside no `ems` by design (W3). `tests/test_demo0_population_gate_mutation_kills.py:92-100`
     resolves the sibling ems at module scope, and fails with `COMMIT_RESOLUTION_FAILED`, which interrupts collection.
- **Also recorded:**
  - clean-collect shows the same error.
  - clean-part gave `4 failed, 30 passed`. #7 in the clean clone fails `assert 61 == 60`. #13 in the clean clone fails with
    `FileNotFoundError` on an untracked developer file.
  - The R66-05 overlay copied 25 entries, read only.
- **Further findings:** the executor found two grep inconsistencies:
  - the `grep -L '^PYTEST_EXIT='` count would also count the ruff exit file;
  - the MID23 grep names `66-02-vv-out.txt`, but under R66-E1 MID23 appears in `66-02-vv2-out.txt`.

  It also raised an F7a shape question: whether to read HEAD's tree through the already-imported `demo1a_git_reader`,
  because a `subprocess` call would trip sweep (l) of `tests/test_demo1b_consumption_record.py`.

**Question (verbatim):** "66-02 STOPPED again (STOP 2) at overlay-collect. The pre-registered shard figures were 57/1534/1628/1498/1305/3404 = 9426; measured: all 0. Two plan-design causes:
(1) The plan passes `-q` twice, so collect prints per-file counts instead of node ids and the counter reads 0.
(2) The scratch clone deliberately sits beside no `ems` (W3), but `test_demo0_population_gate_mutation_kills.py` resolves the sibling ems at module scope, so a whole-tree collect in the clone aborts ('Interrupted: 1 error during collection').
The same causes hit clean-collect, the F13a stand-in collect, SHARDNOTE and diagcheck's 5th argument. The executor also found two grep inconsistencies, and an F7a shape question: reading HEAD's tree through the already-imported git reader, because a subprocess call would trip a consumption-record sweep.
Held so far: vv2 passed (MID23 = 'ems_latest_tag'); clean-part ran (#7 clean is 61 vs 60, #13 clean is FileNotFoundError on untracked files); the R66-05 overlay copied 25 entries read-only. No commits, no real-tree writes, delta checks hold. Options are agent-prepared. How should 66-02 proceed?"

**Options offered, in order:** `Revise 66-02, re-check, resume (Recommended)`; `More ruled substitutions`; `Stop and redesign 66-02`.

**Selected (verbatim):** "Revise 66-02, re-check, resume (Recommended)"

**Effect:**
- **The planner revises 66-02-PLAN.md:**
  - Use one `-q`, with node-id collect output.
  - Take the whole-tree shard figures from a read-only collect-only in the real tree. Collect writes nothing, and the
    clone stays free of `ems` for runs.
  - Scope or deselect clone collects around the module that resolves ems, and disclose the deselection.
  - Fix the two grep inconsistencies.
  - For F7a, use the reader-based form. If that form falls outside the fix shape, ask an explicit question instead.
- **Then:**
  - The plan-checker runs again.
  - 66-02 resumes, reusing the Task 1 outputs that still hold: vv2, clean-part, the overlay and the clone.
  - 66-03's pinned digests are re-pinned wherever they moved.
- R66-E1's measurement stands, and its substitution is folded into the revised plan text.
- This ruling authorizes no other change. Any further change to scope or assertions is a separate question.
