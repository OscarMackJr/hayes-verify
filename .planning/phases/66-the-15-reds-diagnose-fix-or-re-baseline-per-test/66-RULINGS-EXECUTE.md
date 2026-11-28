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
