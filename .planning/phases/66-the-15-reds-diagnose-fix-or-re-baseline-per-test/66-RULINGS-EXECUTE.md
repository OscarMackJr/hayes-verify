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

### R66-E3 -- 66-02 STOP 3: the overlay clone's base run is not FAITHFUL (48 clone-environment artifacts)

**Measured by the 66-02 executor** on the revised plan (8caf9e4bf3, sha256 760e64e8...1130), with no commit and no
real-tree write. Every pre-registered value held up to the base run:
- the real-tree collect gave 9426, read-only (`RC_WROTE_NOTHING`);
- clean-collect gave 9360, and overlay-collect gave 9406;
- the clone check line was `CHECK 66-02-clone HEAD e483914eb896b50476f0d31289e36396a99b4a3f OVERLAY 25`.

The base run (`40 failed, 906 passed, 12 errors in 651.61s`) judged `NODES BASE65 958 RUN 958` then `ARTIFACTS 48`,
where `FAITHFUL` was pre-registered. The output sha256 is `d860e5b52af2265e5ae687551378ff3c6b958aae3d57a57aee4afb9351cc9809`,
and the judge sha256 is `20b515a75872acb42bebc3627cf15806c69540ce6e952993508ad37d4a4fd702`. All 6 expected reds
reproduced.

The 48 nodes all PASSED in BASE65, and none of them is among the 15:
- 29 in `tests/test_v6_closing_packet.py`, with `FileNotFoundError: [WinError 2]`. The clone has no `.venv`.
- 12 setup ERRORs and 1 FAILED in `tests/test_demo3_fixture_run_launcher.py`, and 1 in
  `tests/test_demo1a_phase28_governance.py`. In both files the sibling ems root is not a confirmed git repository,
  because the clone sits beside no `ems` by design.
- 3 in `tests/test_v62_closing_packet.py`, the F14a fix file. The causes are `git show exited 128`, because the clone
  lacks objects, and WinError 2.
- 2 renamed ids in `tests/test_demo1b_contracts.py`, where the parametrize id embeds the clone's absolute path.

**Question (verbatim):** "66-02 STOPPED a third time (STOP 3). The overlay clone's base run gave `NODES BASE65 958 RUN 958` but `ARTIFACTS 48` instead of FAITHFUL. All 6 expected reds reproduced. The 48 other nodes, all PASSED in BASE65, fail only in the clone, from the clone environment:
- 29 in test_v6_closing_packet: the clone has no `.venv`, so WinError 2.
- 13 in test_demo3_fixture_run_launcher and 1 in phase28_governance: no sibling ems (by design).
- 3 in test_v62_closing_packet, F14a's own file: git show exit 128 (objects missing in the clone) plus WinError 2.
- 2 renamed ids in test_demo1b_contracts (the id embeds the clone path).
Everything before this held: real-tree collect 9426 read-only, clean 9360, overlay 9406, clone HEAD asserted. No commits, no real-tree writes. This is the third stop on the clone design. Options are agent-prepared. How should 66-02 proceed?"

**Options offered, in order:** `Pin the 48 as clone artifacts (Recommended)`; `Drop the clone rehearsal`; `Revise the clone to be faithful`.

**Selected (verbatim):** "Pin the 48 as clone artifacts (Recommended)"

**Effect:**
- **The pinned clone baseline.** This base run's 48 artifact nodes become the pinned clone baseline: their node ids,
  their outcomes and the output digest above.
- **Every later fix run in the clone:**
  - must reproduce exactly those 48, unchanged;
  - must flip only its own target nodes.
  - The delta judgement is made against this base run.
- **F14a.** F14a's 3 artifact nodes in its own file are disclosed in its diagnosis row and checkpoint question. F14a's
  fix plan must run that whole file in the real tree.
- **Recording.**
  - The plan file stays byte-unchanged.
  - The executor writes the 48-node artifact list to a scratch file and pins its sha256 in the SUMMARY.
  - The substitution of the `FAITHFUL` gate is disclosed in the SUMMARY.
- **What is still a STOP.** A 49th artifact, or any change to the 48 in a later run, is still a STOP.
- **Scope.** This ruling authorizes no other change.

### R66-E4 -- 66-02 STOP 4: fix run f13a flips one node beyond its target (uncommitted stand-in)

**Measured by the 66-02 executor under R66-E3, with no commit and no real-tree write:**
- Five fix runs were judged `DELTA_OK`: f4a, f4a-neg, f7a, f8a and f78. Each reproduced the 48 pinned artifacts
  (`ARTIFACTS_SAME`), and F7a's APPLIED sha256 equals the plan's pinned `69141d4f...96f1`.
- The f13a run printed `6 failed, 229 passed in 358.28s` and `NODES BASE 221 RUN 235 NEW 14 FLIPS 1`, then
  `DELTA_DIFFERS`. The judge sha256 is `f26cf3e76d99e1cf45aeafb4a4bbe9c435f0bc66188b30ef68380f84bb0e712f` and the run
  output sha256 is `9776ac0108e7e754caa3e31ebf19a17c03748e99dbd1c20994148d533ee76701`.
  - #13 flipped and the 14 stand-in nodes PASSED.
  - The extra flip was `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned`,
    which went PASSED -> FAILED with `AssertionError: ['untracked manifest file gained: tests/test_v66_ruled_reds.py']:
    update PINNED_UNTRACKED_MANIFEST_FILES deliberately, in a ruled change; never commit a Wave 2D file to make this
    pass`.
- **Diagnosed cause.** The stand-in registry file is on disk in the clone but not committed. F13a's R66-03 shard-6 row
  therefore lists a file that is not tracked.

**Question (verbatim):** "66-02 STOPPED a fourth time (STOP 4), at fix run f13a. F13a flipped #13 and its 14 stand-in nodes passed, and all 48 pinned artifacts were unchanged. But one extra node flipped: `test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` went PASSED -> FAILED ('untracked manifest file gained: tests/test_v66_ruled_reds.py ... update PINNED_UNTRACKED_MANIFEST_FILES deliberately, in a ruled change').
Cause: in the clone the stand-in registry file exists on disk but is not committed, so F13a's shard-6 row lists a file that is not tracked. In the real registry plan the file and the row land in one commit (R66-03), so the node should stay green, but that is unproven. The `all` run would hit the same node.
So far: f4a, f4a-neg, f7a, f8a and f78 were DELTA_OK; no commits; the real tree is untouched. Options are agent-prepared. How should 66-02 proceed?"

**Options offered, in order:** `Pin as stand-in artifact (Recommended)`; `Commit the stand-in in the clone`; `Stop rehearsing F13a in the clone`.

**Selected (verbatim):** "Pin as stand-in artifact (Recommended)"

**Effect:**
- **The pinned consequence.** This node's FAILED, with exactly the E line above, is the pinned consequence of an
  uncommitted stand-in. It is allowed only in the f13a run and the `all` run.
  - In those two runs the judgement is `DELTA_OK`-equivalent only if this node is the single extra flip and its E line
    matches.
  - In any other run, any change to this node is a STOP.
- **Disclosure.** #13's diagnosis row and its checkpoint question disclose this node.
- **Registry plan.** The registry plan must show this node PASSED in the real tree, with `tests/test_v66_ruled_reds.py`
  and its R66-03 row committed in one commit. Otherwise it is a STOP.
- **What does not change.** No pin is edited (`PINNED_UNTRACKED_MANIFEST_FILES` stays as it is). The plan file stays
  byte-unchanged.
- **Scope.** This ruling authorizes no other change.

### R66-E5 -- 66-02 STOP 5: F14a cannot show #14 flipping in the clone

**Measured by the 66-02 executor under R66-E4, with no commit and no real-tree write:**
- The f14a run printed `33 failed, 82 passed in 404.29s` and `NODES BASE 115 RUN 115 NEW 0 FLIPS 2`, then
  `DELTA_DIFFERS`.
  - The judge sha256 is `7819c67faf3c99a18bb937a978a7205ee352a1fdfb5b77ae1efa4cf1a327ea55`.
  - The output sha256 is `4ba8567fce1708220d6477c1d6b63a4fa85c5a992c22039e56c58047d7699199`.
- #15 flipped to PASSED.
- #14 (`test_the_committed_packet_is_the_render_of_the_committed_inputs`) stayed FAILED, with
  `v62_closing_gate.CarryScanError: git show exited 128` at `tests\v62_closing_gate.py:424`, inside `head_inputs()`.
  That point comes before the comparison F14a changes.
- The clone's base run had already failed #14 for that clone reason. BASE65 fails it with `At index 2006 diff: b'2' !=
  b'e'`. The outcome-only faithful judge hid the difference.
- The research's in-memory real-tree rehearsal found F14a's render equal to the committed packet.
- The R66-E3 artifacts were `ARTIFACTS_SAME`. f13a was accepted under R66-E4 (`E4_OK`).

**Question (verbatim):** "66-02 STOPPED a fifth time (STOP 5), at fix run f14a. F14a flipped #15 to PASSED, but #14 stayed FAILED. In the clone, #14 dies at `head_inputs()` with `CarryScanError: git show exited 128` (an object the clone lacks), before the comparison F14a changes, so the clone cannot show #14's fix either way. The clone's base run had already failed #14 for that clone reason, not its BASE65 reason ('At index 2006 diff'), and the outcome-only faithful judge hid that. Research's in-memory real-tree rehearsal found F14a's render equal to the committed packet.
So far: f4a, f4a-neg, f7a, f8a and f78 were DELTA_OK; f13a was accepted under R66-E4; no commits; the real tree is untouched. Options are agent-prepared. How should 66-02 proceed?"

**Options offered, in order:** `Pin #14 + E-line audit (Recommended)`; `Pin #14 only`; `Stop the clone rehearsal now`.

**Selected (verbatim):** "Pin #14 + E-line audit (Recommended)"

**Effect:**
- **#14 becomes a clone artifact.** #14 is pinned as a clone artifact for the f14a run and the `all` run only, with
  its clone E line `v62_closing_gate.CarryScanError: git show exited 128`.
  - In those two runs, #14 staying FAILED with that E line counts as expected.
  - Any other change to #14 in any run is a STOP.
- **Disclosure.** #14's diagnosis row and checkpoint question disclose that the clone cannot prove its fix, and that
  the fix is proven only by research's in-memory real-tree rehearsal.
- **F14a's fix plan.** It must show #14 PASSED in the real tree, or STOP.
- **E-line audit, before continuing.** No new run is needed.
  - The executor compares the clone base run's E lines for all 6 reproduced reds against their BASE65 E lines.
  - It records each red whose clone failure cause differs.
  - A difference is disclosed in that red's diagnosis row. It is not a STOP.
- **Plan file.** It stays byte-unchanged.
- **Scope.** This ruling authorizes no other change.

### R66-E6 -- 66-07 STOP: TARGETED66 flips one node beyond the five fixes (the reader-namer gate)

**Measured by the 66-07 executor at PLAN_BASE `1864dd692cfd533d0a1e1549198de4eb97a831a7`, with no commit and no repository write:**
- The run printed `RUN_SUMMARY 11 failed, 2334 passed in 4903.96s (1:21:43)`, `BASE_NODES 2300 RUN_NODES 2345`,
  `COUNTS CHANGED 6 NEW 45 GONE 0`, `REGISTRY FIXED 5 REBASELINED 10 RUN_REDS 11`, then `COMPARE_DIFFERS` (CMP_EXIT=1).
  66-07-expect.py exited 1, with no `EXPECT_OK`.
- The 5 FIXED nodes went FAILED -> PASSED as ruled. The 10 REBASELINED nodes were FAILED as ruled. The 45 NEW nodes
  were all PASSED. GONE was 0.
- The one extra CHANGED node was
  `tests/test_ems_v2_decision_reader_purity.py::test_no_other_test_module_names_the_decision_reader`, PASSED in BASE65
  and FAILED in the run, with `Left contains one more item: 'extra: tests/test_demo1a_profile_boundaries.py'` at
  `tests\test_ems_v2_decision_reader_purity.py:281`.

**Checked by the orchestrator, read-only:**
- The gate `files_naming_the_reader` is a raw byte search for `ems_v2_decision_reader` over `tests/**/*.py`. It is
  compared as an exact set with `READER_NAMERS_TESTS`, which has 5 paths (WGATE-01 / D63-05).
- `tests/test_demo1a_profile_boundaries.py` had 0 hits at P1 `1902c6b3f0`. At C66-F `3d28ed1a43` it has 3:
  - line 548 is the F8a comment;
  - line 562 is the F8a exemption entry `"ems_v2_decision_reader.py",`, which names the module as data, not as an import;
  - line 1136 is a docstring.
- Neither the purity file nor the boundaries file is named in 64-WOUT-EDITS.json.
- 66-04's set-p judge did not include the purity file. The widened TARGETED66 set did.

**Source.** The orchestrator's own `AskUserQuestion` during `/gsd-execute-phase 66`, on 2026-11-28. Options were
agent-prepared, and "(Recommended)" marks the orchestrator's recommendation. No free-text notes were given.

**Question (verbatim):** "66-07 STOP, one divergent test: tests/test_ems_v2_decision_reader_purity.py::test_no_other_test_module_names_the_decision_reader went PASSED in BASE65 to FAILED in TARGETED66 ('extra: tests/test_demo1a_profile_boundaries.py'). Everything else matched: the 5 fixes PASSED, 10 re-baselined reds, NEW 45, GONE 0. Cause, which I checked myself: the gate is a raw byte search for 'ems_v2_decision_reader' over tests/*.py against an exact 5-file allow-list (READER_NAMERS_TESTS, WGATE-01/D63-05). The ruled F7a/F8a text in C66-F added 3 hits to the boundaries file: line 562 is the F8a exemption entry \"ems_v2_decision_reader.py\" (data, not an import), and lines 548 and 1136 are a comment and a docstring. Neither file is byte-pinned in 64-WOUT-EDITS.json. Options are agent-prepared. How should this test be handled?"

**Options offered, in order:** `Gap plan: admit the file (Recommended)`; `Gap plan: reword the 3 lines`;
`Re-baseline as a ruled red`.

**Selected (verbatim):** "Gap plan: admit the file (Recommended)"

**Effect:**
- **Gap plan 66-08.** It adds `tests/test_demo1a_profile_boundaries.py` to `READER_NAMERS_TESTS` in
  `tests/test_ems_v2_decision_reader_purity.py`, in sorted position. This is a ruled gate edit under WGATE-01 / D63-05.
  Nothing else in the gate changes.
- **C66-F stays.** Its ruled F7a/F8a bytes and FIXDIGESTs are unchanged.
- **The node must pass.** The gap plan shows the node PASSED in the real tree, together with the whole purity file and
  every other reader of `READER_NAMERS_TESTS`.
  - Before planning, any other test that pins the purity file's bytes or the admitted list's length must be found by
    grep. Each one found is either named in the plan or asked about again.
- **66-07 is re-run afterwards.** It is re-planned only where needed, with the pre-registered `COUNTS CHANGED 5 NEW 45
  GONE 0`, `RUN_SUMMARY 10 failed, 2335 passed` and `COMPARE_OK` / `EXPECT_OK`.
  - Any precondition that pins the commit chain since PLANS2 must admit the 66-08 commit.
  - No other change to the pre-registration is authorized.
- **The ruled-reds record is not edited.** The node is not a ruled red.
- **Scope.** This ruling authorizes no other change.

### R66-E7 -- code review Critical CR66-01: the R66-D13 check fails open

**Context, checked by the orchestrator, read-only:**
- The code review of the Phase 66 surface (`66-REVIEW.md`, committed `343994850e`) reports one Critical, CR66-01.
- At `tests/test_v66_ruled_reds.py:230` the check reads
  `sections.get("R66-D13", ("", None))[1] != rule["selected_label"]`. If the rulings record has no `R66-D13`
  section and the JSON record's label is `null`, it compares `None != None` and passes.
- Today the invariant holds: the record's label is `"Standing re-record rule (Recommended)"`. No planted control
  covers the branch.
- The test file is not byte-pinned anywhere. `tests/suite_shards.json` pins its 14 nodes.

**Question (verbatim):** "Phase 66 code review, Critical CR66-01 (confirmed by me): tests/test_v66_ruled_reds.py:230 checks R66-D13 with sections.get(\"R66-D13\", (\"\", None))[1] != rule[\"selected_label\"]. If the rulings record ever lacks the D13 section AND the JSON record's label is null, that reads None != None and passes, so a standing rule would count as ruled with no ruling. It holds today (the label is \"Standing re-record rule (Recommended)\"); no plant covers the branch. The test file is not byte-pinned anywhere, but suite_shards.json pins its 14 nodes, so adding a plant changes the manifest. Options are agent-prepared. How should CR66-01 be handled before Phase 66 closes?"

**Options offered, in order:**
- `Gap plan: fix + plant (Recommended)`: "Plan 66-09: report a missing R66-D13 section as its own problem (no default tuple), add one planted negative control for it, bump test_v66_ruled_reds.py's count in suite_shards.json; RED first, then re-run the affected targeted set. Seam entry ruled verbatim."
- `Gap plan: fix only`: "Same one-line fix with no new test node, so suite_shards.json is unchanged; the branch stays without a plant."
- `Carry to Phase 69`: "Record CR66-01 as open debt and close Phase 66 without editing the test."

**Selected (verbatim):** "Gap plan: fix + plant (Recommended)"

**Effect:** gap plan 66-09 does the following, and nothing else:
- It makes a missing `R66-D13` section a problem of its own, with no default tuple.
- It adds one planted negative control for that branch.
- It updates the count for `tests/test_v66_ruled_reds.py` in `tests/suite_shards.json`.
- The new control is shown RED first, then the affected targeted set is re-run.

Both files are already in the Phase 66 seam: `tests/suite_shards.json` under `- existing:` and
`tests/test_v66_ruled_reds.py` under `- new:`. The ruled-reds record is not edited. This ruling authorizes no other
change.

### R66-E8 -- code review Warnings and Info: carried to Phase 69

**Question (verbatim):** "The same review lists 11 Warnings (WR66-01..11: fail-open diagnosis/BASE65 cross-checks, duplicated sections overriding, missing plants for most checks, ruled_red_nodes not validating, F7a/F8a working-tree vs HEAD, the F8a whole-module exemption, the reader-namer gate's bytes-only match) and 3 Info. Every fix would edit a test. Options are agent-prepared. What should happen to them?"

**Options offered, in order:**
- `Carry to Phase 69 (Recommended)`: "Record WR66-01..11 and IN66-01..03 as disclosed debt in the Phase 66 verification and STATE; no edits now."
- `Fold the fail-opens into 66-09`: "Also fix WR66-01, 02, 04, 06, 07 (the fail-open and validation ones) in the CR66-01 gap plan; carry the rest."
- `Rule them one at a time`: "I'll ask you about each warning separately."

**Selected (verbatim):** "Carry to Phase 69 (Recommended)"

**Effect:** WR66-01..11 and IN66-01..03 are recorded as disclosed debt in the Phase 66 verification and in
STATE.md. Phase 66 makes no edits for them. Gap plan 66-09 does not touch them.
