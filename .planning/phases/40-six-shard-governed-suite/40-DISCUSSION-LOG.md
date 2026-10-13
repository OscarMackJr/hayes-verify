# Phase 40: Six-Shard Governed Suite - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-13
**Phase:** 40-six-shard-governed-suite
**Areas discussed:** Manifest and pin supersession, Sign-off of the pinned-edit list, Estimate rule
for untimed files, Measurement and same-suite proof

Every question below was asked by the orchestrator's own AskUserQuestion in the main session, one
question per call. The "User's choice" lines are the returned selections, verbatim. "(Recommended)"
labels were the orchestrator's recommendation, presented as such. No subagent sat between any
question and its answer. The developer typed no free-text note on any question.

**Area selection.** Question as asked: "Which areas do you want to discuss for Phase 40 (Six-Shard
Governed Suite)?" (multi-select). Options offered: Manifest and pin supersession; Sign-off of the
pinned-edit list; Estimate rule for untimed files; Measurement and same-suite proof. Returned
selection, verbatim: "Sign-off of the pinned-edit list, Manifest and pin supersession, Estimate rule
for untimed files, Measurement and same-suite proof".

---

## Manifest and pin supersession

### Q1 (D40-01)

**Question as asked:** Where does the six-shard manifest live? This decides how many existing pinned assertions have to change.

| Option | Description | Selected |
|--------|-------------|----------|
| Edit the existing manifest (Recommended) | tests/suite_shards.json becomes six shards. It stays the one manifest, as SHARD-01 says. Cost: three existing test files get re-keyed under your ruling (the partition test's three-name constants, the working-tree half of the manifest-figure pin, the Phase 39 measurement test's working-tree read). The Phase 33 figures survive as a comparison against the blob at 87b5711700. | ✓ |
| New manifest beside the old | A new file and a new partition test hold the six shards; no Phase 33 or 39 assertion is edited. Cost: the old partition test still requires every test file on disk to be listed, so every later v6.0 test file must be added to both manifests, and the old one keeps its stale three-shard figures as if current. Two manifests sit against SHARD-01's 'one committed manifest'. | |

**User's choice:** "Edit the existing manifest (Recommended)"
**Notes:** none

### Q2 (D40-02)

**Question as asked:** test_the_manifest_recorded_figures_equal_the_base_blob asserts the working-tree manifest still holds the Phase 33 figures (4995; 2375.44, 2321.62, 2423.84 s). Six shards fail it by design. How is it superseded?

| Option | Description | Selected |
|--------|-------------|----------|
| Keep history half, bind new figures elsewhere (Recommended) | The assertion that the blob at 87b5711700 holds the Phase 33 figures stays. The two working-tree lines are removed from this test. A new test, in the new measurement test file, asserts the manifest's figures equal the new measurement record, which is built by code from the run outputs. RECORDED_FIGURES is not edited. | |
| Re-key to new constants | Keep the history half and add a second hand-written constant with the six new figures that the working tree must equal. Simple, but the research warns this makes the pin repeat whatever the manifest says, and it is hand-edited again at the Phase 45 re-measurement. | |
| History half only | Remove the working-tree lines and add nothing. The six-shard figures are then held only by the partition test's ceiling and count checks, with no tie to a measurement record. | ✓ |

**User's choice:** "History half only"
**Notes:** none. The recommended option was not selected.

### Q3 (D40-03)

**Question as asked:** test_the_measurement_record_holds_the_close_run_figures compares the Phase 39 record's manifest snapshot with the working-tree manifest (two calls, lines 314 and 332). It goes red once the manifest has six shards, though the record itself is unchanged. How is it superseded?

| Option | Description | Selected |
|--------|-------------|----------|
| Read the manifest at the run commit (Recommended) | Both calls read the manifest blob at d0667e2278, the commit the record was measured at, using the reader this file already has for its files check. The record, its planted controls and the test name are unchanged; the test becomes independent of any later manifest. | ✓ |
| Read the manifest at the base commit | Both calls read the blob at 87b5711700, the same commit the figure pin uses. Same figures today; ties the Phase 39 record to the Phase 33 snapshot rather than to its own run commit. | |
| Remove the snapshot comparison | Delete the two snapshot lines. The record's snapshot field is then checked for shape only, and row TD33-01's evidence cites a test that no longer compares it. | |

**User's choice:** "Read the manifest at the run commit (Recommended)"
**Notes:** none

### Q4 (D40-04)

**Question as asked:** In tests/test_suite_shard_partition.py the shard names are pinned to exactly three. How far should the re-key go?

| Option | Description | Selected |
|--------|-------------|----------|
| Smallest edit: names and the shape test (Recommended) | SHARD_NAMES becomes six names, the message at line 99 says six, and the shape test's planted manifests go from three to six (and the wrong-count control from two to five). The other tests plant three-shard manifests into predicates that never read the names; those stay as written. CEILING_SECONDS = 3600 is untouched. | ✓ |
| Re-key every planted manifest to six | As above, and also the planted three-shard manifests in the count, ceiling and partition-fire tests, so the file reads consistently. More edits to existing assertions for no change in what they prove. | |
| Pin the count, derive the names | Replace the name list with a pinned SHARD_COUNT = 6 and names derived as shard-1..N. The Phase 45 re-measurement and any later re-shard then edit one number. A larger change to the predicate than the ruling needs. | |

**User's choice:** "Smallest edit: names and the shape test (Recommended)"
**Notes:** none

**Continue check.** "More questions about the manifest and pin supersession, or move to the next area?" Options: Next area; More questions. **User's choice:** "Next area"

---

## Sign-off of the pinned-edit list

### Q5 (D40-05)

**Question as asked:** Let's talk about the sign-off. Criterion 4 needs a written record, signed by your own answer, listing every pinned assertion and document the change touches. You have just ruled three of them. When is the full list signed?

| Option | Description | Selected |
|--------|-------------|----------|
| Blocking checkpoint before any pinned edit (Recommended) | Today's answers fix the approach. The plan then builds the full list from the code (every edited test node, both procedure documents, the TD33 rows, the tool commands), and a blocking checkpoint puts that list to you before the first existing assertion is edited. Anything found later that is not on the list is a new stop. | ✓ |
| This discussion is the ruling | The answers recorded in this discussion are the sign-off; no checkpoint in the phase. The list in CONTEXT.md is the record. Risk: research has not yet read every pin, and an item found during planning would have no ruling behind it. | |
| Checkpoint after the edits, before the run | The edits are made as planned from today's answers; a blocking checkpoint shows you the finished diff of every pinned item before the six-shard measurement starts. You rule on what was done rather than on what will be done. | |

**User's choice:** "Blocking checkpoint before any pinned edit (Recommended)"
**Notes:** none

### Q6 (D40-06)

**Question as asked:** Criterion 4's completeness test fails when a touched item is missing from the signed list. What counts as 'touched'?

| Option | Description | Selected |
|--------|-------------|----------|
| Any pre-existing file that differs (Recommended) | Every file that existed at the phase's opening commit and differs at HEAD under tests/, scripts/ and .planning/suite-runtime/ must be on the list, and for test files every changed existing test function must be named. New files are not 'touched'. Nothing is exempt by being unlisted. | ✓ |
| A named watch-list of pinned files | The test watches the files known today: the partition test, the three test_demo3_debt_* files, the manifest, the shard tool and the two procedure documents. Narrower and simpler, but an edit to a pinned file nobody thought of passes silently. | |
| The whole repository | Every pre-existing tracked file that differs anywhere must be listed, including ROADMAP.md, REQUIREMENTS.md and STATE.md. Widest, but the tracking files change on every plan and would each need a list entry. | |

**User's choice:** "Any pre-existing file that differs (Recommended)"
**Notes:** none

### Q7 (D40-07)

**Question as asked:** One re-keyed test is named test_the_manifest_has_the_pinned_shape_and_three_shards. After the change it checks six. Its name is cited in three Phase 33 records (33-01-PLAN, 33-RED-OBSERVATIONS, 33-VALIDATION), which are not edited. Keep or rename?

| Option | Description | Selected |
|--------|-------------|----------|
| Keep every name (Recommended) | Re-key bodies only; no existing test function is renamed or deleted. The Phase 33 citations keep resolving to a test that exists, and the signed list states that this name now checks six. The cost is one name that says three. | ✓ |
| Rename this one | Rename it to say six shards and record the old and new names in the signed list. The name is accurate, but the three Phase 33 records then cite a test that no longer exists under that name. | |

**User's choice:** "Keep every name (Recommended)"
**Notes:** none

### Q8 (D40-08)

**Question as asked:** At the blocking checkpoint, how should the list be put to you?

| Option | Description | Selected |
|--------|-------------|----------|
| One question per group (Recommended) | As at the Phase 39 gate: the items are grouped (partition test, Phase 39 pin tests, shard tool commands, procedure documents, TD33 rows and CARRIED_RESHARD), and you answer each group. A group not approved stays NOT YET RULED and its edits are not made; the others proceed. | ✓ |
| One question per item | Every listed item is its own question. Finest control and the longest gate: about ten to fifteen questions across several calls. | |
| One answer for the whole list | A single approve-or-not on the full list. Shortest, but one doubtful item holds every edit. | |

**User's choice:** "One question per group (Recommended)"
**Notes:** none

**Continue check.** "More questions about the sign-off, or move to the next area?" Options: Next area; More questions. **User's choice:** "Next area"

---

## Estimate rule for untimed files

### Q9 (D40-09)

**Question as asked:** SHARD-02 needs one stated rule for a test file with no measured time. Which rule?

| Option | Description | Selected |
|--------|-------------|----------|
| The file's own single-file run time (Recommended) | An untimed file's estimate is the seconds pytest reports when that file is run alone, recorded with the summary line it came from. For the measurement file that is the 43.26 s already in 39-VALIDATION.md. One rule, a real number per file, and assignment refuses an untimed file with no recorded entry. | ✓ |
| Median of the timed files | Every untimed file gets the median of the measured files, 1.8 s today. No extra runs, one number, but it understates a 43 s file by a factor of 24 and still piles untimed files onto one shard. | |
| A fixed constant | Every untimed file gets one stated constant, for example 60 s. Conservative and needs no run; it overstates small files and is wrong for any file slower than the constant. | |

**User's choice:** "The file's own single-file run time (Recommended)"
**Notes:** none

### Q10 (D40-10)

**Question as asked:** Where are the estimates recorded? The manifest's top-level and per-shard keys are pinned to an exact set by the partition test.

| Option | Description | Selected |
|--------|-------------|----------|
| A separate committed estimates file (Recommended) | A new file beside the manifest lists each untimed file, its seconds and the summary line it came from; the assign command reads it. The manifest's key sets stay as pinned, so no further existing assertion is edited. | ✓ |
| Inside the manifest | A new 'estimates' key in tests/suite_shards.json keeps everything in one contract file. It means editing MANIFEST_KEYS and the shape predicate, one more pinned item for the signed list. | |
| Command-line input, recorded in the measurement record | Estimates are passed to assign as arguments and written into the new measurement record only. No new file, but the assignment cannot be reproduced from committed inputs alone until the record exists. | |

**User's choice:** "A separate committed estimates file (Recommended)"
**Notes:** none

### Q11 (D40-11)

**Question as asked:** Three files were timed at the close run and then gained tests (test_demo3_debt_checkpoint.py, _pins.py, _records.py). Their junit time is real but low. What weight do they get?

| Option | Description | Selected |
|--------|-------------|----------|
| Junit time as measured, stated as a limit (Recommended) | RS3 says close-run timings; the junit figure stands and the record names the three files as under-counted. 'Timed' means the file has at least one testcase in the junit files, so the two files measured at 0.0 s are timed and need no estimate. The real six-shard run is what settles it. | ✓ |
| Override with the later single-file time | The three files take their later single-file run times through the estimates file (42.44 s, 56.46 s, 61.92 s). Closer weights, but it replaces a close-run timing with a different source for a timed file, which goes beyond RS3's wording. | |

**User's choice:** "Junit time as measured, stated as a limit (Recommended)"
**Notes:** none

### Q12 (D40-12)

**Question as asked:** The partition test fails on any test file no shard lists, so Phase 40's own new tests and every later v6.0 test file must be added to a shard in the same commit. By what rule is a new file placed once the six-shard manifest is measured?

| Option | Description | Selected |
|--------|-------------|----------|
| Lightest shard by recorded seconds, with an estimate entry (Recommended) | A new file goes to the shard whose recorded seconds are lowest (lowest index on a tie) and gets an entry in the estimates file under the same single-file rule. No re-assignment of existing files between measurements; the Phase 45 re-measurement shows the real result. | ✓ |
| Never shard 1 | As above, but the shard holding the 2863 s file is excluded, so its 12 minutes of headroom is never spent on new tests. A second rule, and one that names a shard by its present contents. | |
| Planner's choice per phase | Each later phase picks a shard for its files by hand and states it. No rule to enforce; drift toward one shard is caught only at the Phase 45 re-measurement. | |

**User's choice:** "Lightest shard by recorded seconds, with an estimate entry (Recommended)"
**Notes:** none

**Continue check.** "More questions about the estimate rule, or move to the next area?" Options: Next area; More questions. **User's choice:** "Next area"

---

## Measurement and same-suite proof

### Q13 (D40-13)

**Question as asked:** RS3 ruled out an unsharded baseline, and the tool's compare command cannot run without one. What proves the six-shard run is the same suite?

| Option | Description | Selected |
|--------|-------------|----------|
| Whole-tree collect-only as the reference (Recommended) | At the frozen commit, one whole-tree --collect-only gives the reference id set (a few minutes, runs no test). The union of the six runs' ids must equal it, no id may appear in two shards, the failed set must equal the eleven known ids and no error id may appear. A new additive tool command does this; compare is left unchanged. unsharded_collected comes from that collection, never from the shard sum. | ✓ |
| Collect-only plus continuity with the Phase 39 run | As above, and also: every id that passed at d0667e2278 and still exists passes now, read from the three close-run output files outside the repository. A stronger claim that needs those external files to stay where they are. | |
| Counts and failed ids only | The six collected counts sum to the whole-tree count and the failed ids equal the eleven. No id-by-id union check; a dropped and an added test of equal number would pass. | |

**User's choice:** "Whole-tree collect-only as the reference (Recommended)"
**Notes:** none

### Q14 (D40-14)

**Question as asked:** Criterion 3 needs every shard under 3600 s. One file alone is 2863 s, so its shard has about 12 minutes of headroom. If a shard measures 3600 s or more, what happens?

| Option | Description | Selected |
|--------|-------------|----------|
| Record it and stop for you (Recommended) | The figure is recorded as measured, never adjusted. SHARD-03 is not claimed and the phase stops for your decision, as the procedure's re-sharding rule already says. No agent re-assigns or re-runs on its own. | |
| One re-assignment and re-run, then stop | The plan allows one automatic pass: re-assign from the new six-shard timings, commit, and run all six again at the new frozen commit (about 4.5 hours more). Both runs are recorded. If a shard is still over, stop for you. | ✓ |
| Stop only if the 2863 s file's shard is the one over | A shard over because of balance gets one automatic re-assignment; the single-file shard over 3600 s cannot be fixed by re-assignment at file level and stops for you at once. | |

**User's choice:** "One re-assignment and re-run, then stop"
**Notes:** none. The recommended option was not selected.

### Q15 (D40-15)

**Question as asked:** After the run, where do the six measured figures go? You ruled that no new test ties the manifest's figures to the measurement record.

| Option | Description | Selected |
|--------|-------------|----------|
| Manifest and a new measurement record (Recommended) | The six shards run at a frozen commit whose manifest reads measured: false. A following commit writes the new record beside SUITE-MEASURE-PHASE-39.json, built by code from the six output files, and sets the manifest to measured: true with the six collected counts, seconds and the collect-only total. The partition test's 3600 s ceiling then judges the new figures. | ✓ |
| Measurement record only | The manifest stays measured: false for the rest of v6.0 and the figures live only in the new record, judged by its own test. Fewer writes to the manifest; the existing ceiling test then checks nothing. | |

**User's choice:** "Manifest and a new measurement record (Recommended)"
**Notes:** none

### Q16 (D40-16)

**Question as asked:** Six serial shards at about 45 minutes each is roughly 4.6 hours of wall time. Who runs them?

| Option | Description | Selected |
|--------|-------------|----------|
| The orchestrator, in session (Recommended) | As at the Phase 38 and 39 closes: the orchestrator launches each shard in the background, one at a time, with the pre-shard checks before each and a check that the output file and a live process exist after each launch. No executor subagent runs a shard. Each launch fits the 2-hour limit. | ✓ |
| You, in your own terminal | The plan prepares the six commands and the checks; you run them with ! or in your own terminal and give the output folder. No in-session time limit applies, and the session need not stay open. | |
| Orchestrator, with you as the fallback | The orchestrator runs them; if a launch is cut off or the session cannot continue, the remaining shards are yours to run at the same frozen commit rather than restarting all six. | |

**User's choice:** "The orchestrator, in session (Recommended)"
**Notes:** none

**Continue check.** "More questions about the measurement, or are all four areas done?" Options: Done with this area; More questions. **User's choice:** "Done with this area"

---

## Closing question

**Question as asked:** We've discussed the manifest and pins, the sign-off, the estimate rule and the measurement. Which gray areas remain unclear?

Options: I'm ready for context; Explore more gray areas. **User's choice:** "I'm ready for context"

---

## Claude's Discretion

Not asked, left to the planner (any choice that edits an existing file goes on the D40-05 list and
reaches the developer at the checkpoint): the shard tool's additive commands and arguments; where
the eleven known failed ids are held; names and paths of the estimates file, the new measurement
record, its judging test and the signed record; the run order; whether the standalone DEMO-0 pass
is repeated; the procedure documents' wording; the form of the record superseding rows TD33-01..03
and CARRIED_RESHARD going forward.

## Deferred Ideas

None raised by the developer. Noted by the orchestrator: splitting or speeding up
`tests/test_demo0_summary_mutation_kills.py`; the unmeasured cause of the per-shard slow-down
between the Phase 38 and Phase 39 closes.
