# Phase 54 -- planning picks

## What this record is

Ten picks made while planning Phase 54 (2026-11-18). They settle the Open Questions of `54-RESEARCH.md` and the
mapping judgements CONTEXT left to discretion. **Every entry is an agent pick, not a developer selection.** Some
were made by the planner (gsd-planner). Others were made by the orchestrator when it answered plan-check round 1,
and each of those is marked "orchestrator pick (plan-check round 1)". None was asked through `AskUserQuestion`,
and none rules on anything a developer ruling names. They are recorded so they can be reviewed and reversed.

Each is carried to the residual checkpoint packet: `54-CHECKPOINT-NYQ-PACKET.md`, section "Planning picks", quotes
each entry's **Pick** paragraph as written here, read at P0. The orchestrator shows that section to the developer
before the residual questions are asked (plan 54-06).

Research Open Question 1 (cited lines whose text D54-03 changes) is not settled here. The developer ruled it as
D54-05 ("Change them, record the drift (Recommended)"); R54-10 only states how the plans carry that ruling out.

Where a row's mapping was genuinely doubtful, the row was listed as a residual for the developer to rule rather
than claimed as mapped. The one exception is where a test or a committed record can settle the doubt (R54-03).
No pick rules on any residual.

## R54-01 -- Record-check rows whose run cannot be repeated (research Open Question 2)

**Options considered:**
- (a) A row maps whenever its record leg passes, including rows whose stated run cannot be repeated in this
  phase (research recommendation; 50:48 MAPPED-R).
- (b) A row maps through a committed record check or a fixed-endpoint git command only when the row's own
  command is that re-runnable check. A row whose stated run cannot be repeated in this phase is a residual,
  even where its record leg passes.

**Pick (agent pick, not a developer selection):** (b). Rows mapped this way: 48:53, 49:63, 50:50, 51:57, 51:58, 51:60, 51:63 and the command leg of 51:69. Rows that are residuals this way: 49:62 (the D49-12 gate includes tests/test_demo0_*.py), 50:48 (the 13-id run includes DEMO-0 terminal-determinism ids) and the run leg of 51:61 (the governed six-shard run at frozen commit F belongs to Phase 55).

**Basis:** a record check proves the record, not the run. Whether the record is enough is the developer's call,
not the planner's.

**Carried to the packet:** yes

## R54-02 -- "Red set" clauses (research Open Question 3)

**Options considered:**
- (a) Map each red-set clause to the in-memory `*_is_load_bearing` tests that prove at HEAD what the red set
  proved once (research recommendation).
- (b) Map the rest of each row to those tests, and list as a residual only the part no test at HEAD can
  re-observe.

**Pick (agent pick, not a developer selection):** (b) for 48:46, 48:49, 49:51 and 49:56. A test at HEAD cannot re-observe the historical exclusivity of a red set, which needs the pre-fix src (that only the named nodes went red, and no others). The load-bearing tests named in each residual reason settle the rest of the row. 48:46 also states "handler 3", and HEAD pins 4 (R48-09, R48-10).

**Basis:** a one-time TDD observation at a past commit is not repeatable without restoring pre-fix `src/`, which no
plan of this phase may touch.

**Carried to the packet:** yes

## R54-03 -- Substitute-node rows, and the HTST-04 item table (research assumption A3)

**Options considered:**
- (a) Every row whose command is a scratch script or names no node maps to the committed substitute nodes
  (research MAPPED-S, 10 rows).
- (b) Map where the substitutes pin the row's stated behaviour, and list 50:46 as a residual (planner's first
  pick).
- (c) As (b), but finish 50:46's mapping. Build the per-fix and per-plant table from the committed records, map
  each entry to a passing node or to the committed record check, and add a test for any fix no current test
  covers. Only a fix needing a `src/` or `schemas/` change may go to the checkpoint (orchestrator decision B1).

**Pick (orchestrator pick (plan-check rounds 1 and 2), agent pick, not a developer selection):** (c). Rows mapped: 49:48, 49:59, 50:43, 50:44, 50:47, 50:49 and 50:46. 50:46 maps on its 18 fixed HTST-04 items: 15 rows of 50-GOVERNANCE-RECORD.md section "HTST-04 id map", plus the three gap-closure entries of 50-13 (CR50-C1, R50-14), 50-15 (R50-19, R50-26) and 51-01 (R50-27, the self-key escape), each mapped to tests that pass at HEAD. The other 20 id-map rows are recorded items. They lie outside 50:46's claim ("each tool fix and each self-evidence plant"), so the map shows them in a disclosure section and never credits them as MAPS. 50-RECORD-CHECK.py.txt is not used as a leg, because it checks only that each id has some path:line and not the recorded limit text (round 2, W-A). No fix lacks a test, so no test is added for 50:46. 48:46, 48:49 and 49:56 are substitute rows too, but are residuals under R54-02.

**Carried to the packet:** yes

## R54-04 -- The D48-08 gate row (48:52)

**Options considered:**
- (a) Re-run the D48-08 gate once at HEAD, in the background. The row maps only if the run reports 0 failed and
  0 errors and its passed count equals a collect-only count taken just before the run.
- (b) List the row as a residual without a run.

**Pick (agent pick, not a developer selection):** (a), in plan 54-04 Task 1. A failure is not fixed: the row becomes a gap that the map lists and the packet quotes. Collect-only measured at planning: 1552 at f84bb6f6d7, expected 1554 after plan 54-02's two shard-6 tests.

**Basis:** D54-01 says each row's named test is run. The gate's file set is committed and holds no DEMO-0
terminal-determinism file.

**Carried to the packet:** yes

## R54-05 -- Shape of the two new tests N1 and N2 (D54-02)

**Options considered:**
- (a) One function per gap, with its negative leg inline.
- (b) One function per gap plus a companion `test_<rule>_is_load_bearing`. The companion disarms the rule in
  memory by monkeypatching a module global and expects `AssertionError`. This is the repository's established
  pattern; on-disk disarm legs are refused in this environment.

**Pick (agent pick, not a developer selection):** (b). Four new functions. In tests/test_run_service_store_gates.py (shard-6): test_the_49_02_commit_kept_the_three_cited_store_lines and test_the_cited_store_line_check_is_load_bearing. In tests/test_suite_shard_six_tools.py (shard-2): test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen and test_the_phase_51_record_check_is_load_bearing. The shard-6 AST floor goes 1730 -> 1732 against 1735 recorded (headroom 5 -> 3). N1 reads the store blobs at the 49-02 commit efe8c02366 and its parent, not at HEAD, through a function-local import of the git reader.

**Carried to the packet:** yes

## R54-06 -- Which cells of a row change (research Open Question 4)

**Options considered:**
- (a) Status cells only; the new tests are named nowhere in the row.
- (b) Status cells. The Automated Command cell of 49:51 and 51:61 gains the two new node ids, appended after the
  existing text. Every other cell, File Exists included, is unchanged.
- (c) Also rewrite the command cells of the substitute-node rows.

**Pick (agent pick, not a developer selection):** (b). D54-02 requires that any test added is named in that phase's VALIDATION row, and D54-03 names status cells and nothing else. The status cell is located as the last cell of the row, because 51:58 holds an escaped pipe.

**Carried to the packet:** yes

## R54-07 -- Flags, boxes and the Approval line, per ruled row

**Options considered:**
- (a) As Phase 50: flags and boxes unchanged for files with residuals; only the Approval line changes.
- (b) Each flag and each box is set by a predicate computed only from inputs committed at the check's end
  commit. `nyquist_compliant` is set from the per-row rulings.

**Pick (orchestrator pick (plan-check round 1) for the predicates, agent pick, not a developer selection):** (b).
- wave_0_complete becomes true only where that file's Wave 0 predicate holds. The 48 predicate needs the partition test and the AST-floor test PASSED in the committed node run. The 49 predicate needs 49-PREREGISTRATION.md added before the first 49 src commit, and the 24/24 allowlist test PASSED. The 50 predicate needs the pinned 50:58 prose and the partition test PASSED. The 51 predicate needs its five Wave 0 box predicates.
- Each sign-off box is ticked only when its own predicate holds.
- nyquist_compliant is true exactly when every row of the file maps or every gap of the file is accepted. The nyquist sign-off box is ticked exactly when that flag is true.
- Status cells: a mapped row reads "✅ green". An accepted gap reads "residual, ruled (54-CHECKPOINT-NYQ.md NYQ nn:L)". A carried gap reads "open, carried to Phase 55 (54-CHECKPOINT-NYQ.md NYQ nn:L)". A gap that is not ruled keeps its status.
- The Approval line names the record and the commit that added it.
- Line 4 (status: draft) never changes.
- A file with a gap that is not ruled does not meet SC1, and the phase cannot be reported complete while one exists.

**Carried to the packet:** yes

## R54-08 -- Checkpoint shape

**Options considered:**
- (a) Phase 50's shape: one question per file with gaps, plus a `NYQ cite` question.
- (b) One question per residual row. Each question quotes the row, the reason it is a residual and the picks
  that produced it. As many `AskUserQuestion` calls as needed, at most four questions per call. Two fixed options,
  no recommendation, no `NYQ cite` question. A typed answer is recorded verbatim and closes nothing, and it is a
  developer stop that returns to the orchestrator; it is not re-asked in a loop (orchestrator decision W2).

**Pick (orchestrator pick (plan-check round 1), agent pick, not a developer selection):** (b).
- Seven questions: NYQ 48:46, NYQ 48:49, NYQ 49:51, NYQ 49:56, NYQ 49:62, NYQ 50:48, NYQ 51:61.
- Two calls: four questions in call 1, three in call 2.
- The two options are "Accept as ruled residual" and "Do not accept; carry open to Phase 55".

**Carried to the packet:** yes

## R54-09 -- Evidence form, plan split and commit form

**Options considered:**
- (a) Research's five plans; evidence re-measured by each check at HEAD.
- (b) Seven serial plans:
  - 54-01: the Phase 47 N/A record.
  - 54-02: N1 and N2.
  - 54-03: the row check, written in two commits.
  - 54-04: the evidence runs and the map.
  - 54-05: the checkpoint check and the packet.
  - 54-06: the blocking checkpoint alone.
  - 54-07: the apply edits and the D54-05 record.

  Run evidence is committed as transcripts. The map is rendered against the commit that added the transcripts,
  and the cited record against the apply commit, so a later tracking commit cannot change either. Every commit
  names its paths after `--`.

**Pick (orchestrator pick (plan-check round 1) for serialization, pathspec commits, render commits and the split of the large check task, agent pick, not a developer selection):** (b).

**Carried to the packet:** yes

## R54-10 -- How D54-05 is carried out

**Options considered:**
- (a) A hand-written list of the citations.
- (b) `54-CITED-LINES.md` written by code (`54-NYQUIST-CHECK.py.txt --cited`) and checked by the same script. It
  lists every citing line and every VALIDATION line each cites (bare `:n` and ranges expanded), with that line's
  text at P0 and at the apply commit, all read at the apply commit.

**Pick (agent pick, not a developer selection):** (b).
- The record covers ten citing lines: the nine v6.1 citations, plus .planning/ROADMAP.md:2445 (the Phase 54 SC3 text, which cites 49-VALIDATION.md :5 / :91), added at plan check.
- Agent reading: a line a citation names that D54-03 does not change keeps its text, and the record shows it unchanged. These are :4 in all four files, 48:77-81, and 48:5 and 48:82 when both 48 gaps are accepted.

**Carried to the packet:** yes
