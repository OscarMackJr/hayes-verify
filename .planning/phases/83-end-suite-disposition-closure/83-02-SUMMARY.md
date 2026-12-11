---
phase: 83-end-suite-disposition-closure
plan: 02
requirements: [CLEND-02]  # contributes; not complete
key-files:
  created:
    - .planning/phases/83-end-suite-disposition-closure/83-SITTING-RULINGS.md
---

# Plan 83-02 summary: the disposition sitting

The developer ruled on all 33 sitting items, R83-01 to R83-33. Each selection came from the developer through the
orchestrator's own AskUserQuestion in the main session, with no subagent between question and answer. No selection was
written, completed or inferred by an agent. There were no free-text answers and no follow-up sections.

## Figures

- C83-K: fcf2da3ac234a877843850c8403266fcbe5229d3. Ancestry count 1, KDIFF=0, process count 0.
- N_S: 266.
- Pre-sitting checks:
  - `--check-packet`: EXIT=0, `PACKET 33 BIDS 37 REC FIX 10 ACCEPT 23`, `PROBLEMS 0`.
  - `--questions`: 9 CALL lines, `QUESTIONS 33`.
  - `--self-test`: EXIT=0, `SELF-TEST 25/25`.
- Sitting:
  - 9 calls, 33 questions, multiSelect false. Labels and descriptions were copied verbatim from the `--questions`
    payloads.
  - The prefix log shows 9 OK and 0 MISMATCH.
  - The check after CALL 1 showed 29 UNRULED lines, 29 `S.unruled` problems and 0 other problems, which is the
    rehearsed form P figure.
- Task 2 verify:
  - SECTIONS 33, SELECTIONS 33, RELAY 33.
  - The per-number loop printed `33 1`.
  - 0 sections name a not-asked item.
- C83-S: 01cb9789e8b7ed6a22d694f557c9a93bb0f45f83. Its name-status is one `A` line, and the committed record is
  COPY_EQUAL to the scratch copy.
- Check on the scratch copy: EXIT=0. Check on the repository copy: REPO_EXIT=0. Both end with:
  - `ITEMS 33 FIX 10 ACCEPT 23`
  - `SECTIONS 33`
  - `PROBLEMS 0`
- Tally: `TALLY FIX 10 ACCEPT 23`.
- Integrity after the commit: FROZEN_DIFF=0, STATE_DIFF=0, CLEND-02 ticked count 0, porcelain count 266.

## Items ruled "Fix in Phase 83" (the input to round 2)

- FIXITEM P83-01 CR81-WR-01 RULING R83-01 TEST tests/test_demo5_read_model.py::test_a_deeply_nested_run_record_is_refused_unreadable
- FIXITEM P83-02 CR81-WR-02 RULING R83-02 TEST tests/test_demo5_read_model.py::test_a_corrupt_packaged_schema_is_not_reported_as_a_run_record
- FIXITEM P83-03 CR81-WR-03 RULING R83-03 TEST tests/test_demo5_read_model.py::test_the_condition_code_shape_rule_refuses_before_any_lookup_on_each_branch
- FIXITEM P83-13 CR82-WR-01 RULING R83-13 TEST tests/test_demo5_real_render_driver.py::test_a_failing_deliver_or_a_file_output_dir_exits_5_without_a_traceback
- FIXITEM P83-14 CR82-WR-02 RULING R83-14 TEST tests/test_demo5_real_render_driver.py::test_a_malformed_result_in_the_checks_is_a_hit_not_a_traceback
- FIXITEM P83-15 CR82-WR-03 RULING R83-15 TEST tests/test_demo5_real_render_driver.py::test_each_root_alone_overlapping_is_refused_by_main
- FIXITEM P83-16 CR82-WR-04 RULING R83-16 TEST tests/test_demo5_real_render_driver.py::test_deliver_leaves_no_partial_on_failure
- FIXITEM P83-17 CR82-WR-05 RULING R83-17 TEST tests/test_run_service_retained_gates.py::test_each_labels_retained_use_rule_fires_alone
- FIXITEM P83-23 K-1 RULING R83-23 TEST tests/test_demo5_real_render_driver.py::test_a_claim_values_failure_is_a_hit_not_a_traceback
- FIXITEM P83-25 CR82G-WR-01 RULING R83-25 TEST tests/test_demo5_real_render_driver.py::test_a_non_plain_root_spelling_is_refused_by_the_overlap_check

The other 23 items were ruled Accept. The full list is in `C:/temp/v71-p83/83-02-tally.txt` and can be re-derived with
`--tally`. The three carries, A3, OBS82-V-01 and CHECKER-W-1, were each ruled Accept by the developer's own selection.

## Deviations

- **Scratch appends used a helper script.** The plan calls for a Write-tool full-file rewrite per call. Instead, the
  appends used `C:/temp/v71-p83/83-02-append.py`, written with the Write tool. It copies the question and option text
  verbatim from the `--questions` payload, takes the developer's returned label unchanged, and performs the plan's
  before-copy and prefix-sha256 check itself. The reason is that it removes hand retyping of 33 sections.
- **The repository copy was made by a venv Python byte copy, not by a Write.** The `cmp` check passed (COPY_EQUAL).
- **Git Bash crashed at start-up once.** It exited 5 (add_item) before CALL 3's append, so nothing ran. PowerShell
  confirmed that the prefix log held only lines 1 and 2, and the append was re-run.

Nothing was ticked. STATE.md and ROADMAP.md tracking is written by hand afterwards.
