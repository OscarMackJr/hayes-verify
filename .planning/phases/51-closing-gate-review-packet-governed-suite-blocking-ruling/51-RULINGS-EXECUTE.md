# Phase 51 -- developer rulings during execution

Rulings are numbered from R51-06, after the planning rulings R51-01..05 in `51-RULINGS-PLAN.md`.
Each question was asked with one `AskUserQuestion` call in the main session. No subagent sat between
any question and its answer. The option marked "(Recommended)" was the orchestrator's
recommendation, and selecting it is the developer's ruling.

## R51-06, header "51-01 leg"

**The deviation.** The 51-01 executor finished both tasks in one commit, 3e187430b5. It reported one
departure from the plan, in a new test only. The plan's key-pin leg says that widening
`STORE_LITERAL_KEYS` by `"os"` makes `selfkey_in_binder_os_key` give `[]`. Measured in memory, it
does not: that plant's `namespace["os"]` is not called, so rule R3 refuses it whatever the key set
holds (research 1.6). The executor added one constant, `NAMESPACE_KEY_PIN_PLANT`, the called form
`namespace["os"]()` inside `_first_refusal`, and ran the leg on it.

**Orchestrator reproduction at 3e187430b5.** `git show --name-status --format= HEAD` lists the
ledger (A) and `tests/test_run_service_store_gates.py` (M) only; the diff from 2fba8776f0 has 0
removed lines; porcelain 269 (N0 268 plus the uncommitted SUMMARY); `CLAUDE.md` sha256 `0555b210...`.
The diff shows the leg asserting the plant non-empty when armed and `[]` with
`STORE_LITERAL_KEYS | {"os"}`.

**Question as asked:** 51-01 is committed at 3e187430b5. All tests pass (113 in the file), the allowlist refuses all 33 family plants, and the store matches its ten-row pin. One leg of a new test departs from the plan. The plan says that widening STORE_LITERAL_KEYS by "os" makes the self-key plant `selfkey_in_binder_os_key` give []. Measured, it does not: that plant's `namespace["os"]` is never called, so rule R3 refuses it whatever the key set is (research 1.6 noted this). The executor added one new constant, NAMESPACE_KEY_PIN_PLANT (`return namespace["os"]()` inside `_first_refusal`). The leg now runs on it: 1 problem when armed, [] with the wider key set. No existing assertion, constant or test name changed, and family 6 is byte-identical. Under start ruling Q8, a change beyond the plan is your call. How should it stand?

**Options offered, in order:**

- `Accept as built (Recommended)` -- "Keep NAMESPACE_KEY_PIN_PLANT as committed. I record the ruling as R51-06 in 51-RULINGS-EXECUTE.md, commit the SUMMARY, track 51-01 by hand, and dispatch 51-02."
- `Accept, recheck at review` -- "Keep it for now and continue to 51-02, but name it as a carried item for the Phase 51 code review and the gate packet."
- `Reject, rework the leg` -- "Stop before 51-02. I prepare an additive fix for your review (for example, dropping the key-pin leg or re-specifying it), and nothing more is dispatched until you rule."

**Option selected (verbatim):** "Accept as built (Recommended)"

**Free-text notes (verbatim):** none

## R51-07, header "Q11 slices"

**The stop.** The 51-02 executor committed Tasks 1 and 2 (2d36c0f01d, a83ffb5c62) and stopped under
template rule 14 at Task 3's first in-memory measurement. Task 3 fixes each Q11 slice of
`44-RULINGS-REVIEW.md` from its `**Question:**` line through its selection line. Measured that way,
R44-102 gives 1865-1883 and R44-104 gives 1925-1946, where 1863-1883 and 1923-1946 are registered;
R44-98 1779-1788, R44-101 1835-1846 and R44-118 2213-2216 match.

**Orchestrator reproduction at a83ffb5c62.** Lines 1863 and 1923 are the section headings
`## R44-102, header "Frame sweep"` and `## R44-104, header "QR44 Info"`, each followed by a blank
line; 1865 and 1925 are the `**Question:**` lines. `51-Q11-SWEEP-PROBE.py.txt` registers the
heading-start ranges for those two.

**Question as asked:** 51-02 stopped under rule 14 at Task 3, after committing Tasks 1-2 (2d36c0f01d, a83ffb5c62; 17 passed in the plan's verify run). The plan sets each Q11 quote slice of 44-RULINGS-REVIEW.md to run from its **Question:** line. For R44-98, R44-101 and R44-118 the registered ranges match that. For R44-102 and R44-104 they do not: the registered ranges start 2 lines earlier, at the section heading and a blank line (1863 and 1923, versus 1865 and 1925 from the Question line). I confirmed this by reading the file. The sweep results are the same either way. Which ranges stand for R44-102 and R44-104?

**Options offered, in order:**

- `Question line onward (Recommended)` -- "Use the plan's anchor rule for all five slices: R44-102 1865-1883, R44-104 1925-1946. The two registered starts are a planning inconsistency. I record this as R51-07 and resume the executor for Task 3 on these ranges."
- `Heading onward, as registered` -- "Keep 1863-1883 and 1923-1946 as registered. The anchor rule then differs by slice: the heading for these two, the Question line for the other three."
- `Hold for me` -- "Nothing more runs. Tasks 1-2 stay committed as they are."

**Option selected (verbatim):** "Question line onward (Recommended)"

**Free-text notes (verbatim):** none

## R51-08, header "51-02 devs"

Asked in the same `AskUserQuestion` call as R51-07.

**Question as asked:** 51-02 also reported deviations in its new files. (1) The suite_shards and suite_estimates rows are inserted in sorted position, not appended, because the partition test and the estimate loader reject unsorted order; 0 lines are removed. (2) Q11 COVERS entries and the quote-span helpers moved from Task 3 into Task 2, so Task 2's own coverage test passes and Task 3 changes no Task 2 assertion. (3) Extra planted checks, and the digest covers more tables. (4) Inventory readings the executor made that are not rulings: R50-18 counted as one id for its three spellings; G_P50 is R50-01..30 minus 17, 18, 25 and 27 (26 ids); R47-01/02 are not in the inventory; W1..W4 are bare ids. The gate questions list every id, so you will see each one at 51-11. How should these stand?

**Options offered, in order:**

- `Accept as built (Recommended)` -- "Keep all of them. The inventory readings stay open to correction at the 51-11 gate, where each question lists its ids. I record this as R51-08."
- `Accept 1-3, ask me on 4` -- "Keep the structural deviations. Before Task 3 I bring each inventory reading back to you as its own question."
- `Hold for me` -- "Nothing more runs until you have looked at the commits."

**Option selected (verbatim):** "Accept as built (Recommended)"

**Free-text notes (verbatim):** none

## R51-09, header "51-02 T3 devs"

**The report.** The 51-02 executor completed Task 3 under R51-07 and R51-08 at 37bf9988b8 and
reported four further departures from the plan text, numbered 8-11, all in its new files.

**Orchestrator reproduction at 37bf9988b8.** `git show --name-status --format=` lists the ledger,
`tests/test_v61_closing_gate.py` and `tests/v61_closing_gate.py` (M); `git diff --quiet bb31855066
HEAD -- src scripts tests/v6_closing_gate.py tests/v6_closing_packet.py` gives `EXIT=0`; numstat from
bb31855066 removes 0 lines from the ledger, `tests/suite_shards.json` and `tests/suite_estimates.json`;
porcelain 269 (N0 268 plus the uncommitted SUMMARY).

**Question as asked:** 51-02 Task 3 is committed at 37bf9988b8. Results: 10 passed in the gate file, 29 passed across the gate, line-length and partition files, and the items check prints PROBLEMS 0. All 25 questions are pinned. I checked that nothing in src/scripts or the v6 gate files changed and no line was removed. The executor reported four new departures from the plan, all in its new files. (8) The five Q11 quotes are held as literals in Q11_QUOTES, and a test checks each one byte-equal against the live slice at HEAD. Building them from git at import would make that check circular. (9) Extra assertions in the four new tests, for example exactly one QUOTE_BEGIN and one QUOTE_END per question, and set(QUESTIONS) == set(ITEM_IDS). (10) The plan did not set the question layout. The executor chose: lead sentence, QUOTE_BEGIN, the slice, QUOTE_END, then "Ratify or reopen this pick?" on its own line. This is the text you will see at the 51-11 gate. (11) The disarm record was measured by disarming each member's sweep in memory. How should these stand?

**Options offered, in order:**

- `Accept as built (Recommended)` -- "Keep all four. I record this as R51-09, commit the SUMMARY, track 51-02 by hand, and dispatch 51-03. You can still reword the Q11 layout at the gate."
- `Hold for me` -- "Nothing more runs until you have looked at 37bf9988b8."

**Option selected (verbatim):** "Accept as built (Recommended)"

**Free-text notes (verbatim):** none

## R51-10..R51-13, headers "Real leg", "Skeleton", "Open date", "51-03 rest"

**The report.** The 51-03 executor completed both tasks (1dee7a4330, 43ce16c390) with no stop
trigger and reported thirteen deviations from the plan text, all in new code. The four questions
below were asked in one `AskUserQuestion` call.

**Orchestrator reproduction at 43ce16c390.** Each commit lists exactly the ledger,
`tests/test_v61_closing_gate.py` and `tests/v61_closing_gate.py` (M); numstat from b04a9d8991
removes 0 lines from each (103, 397 and 939 added); porcelain 269 (N0 268 plus the uncommitted
SUMMARY); `CLAUDE.md` sha256 `0555b210...`. `51-03-PLAN.md:15` requires gate_problems to return
[] only on a record where every item is answered; `:94` reads "each NOT YET ASKED / NOT YET RULED on
the skeleton".

### R51-10, header "Real leg"

**Question as asked:** 51-03 is committed (1dee7a4330, 43ce16c390; the gate file passes 19 tests and 38 pass with lint and partition; 0 lines removed; src and the v6 gate files unchanged). Deviation 7 is the in-memory leg in test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer. It applies all-accept answers with the real date 2026-11-07 and gets gate_problems == []. Nothing is written to disk. The plan's truth asks for exactly this ("[] only on a record where every item is answered"), and Phase 46's test does the same. The executor notes the limit this shows: well-formed text built by an agent with a real date would pass, and no code can tell it apart from a ruling. Only the main-session AskUserQuestion record does. Keep the leg?

**Options offered, in order:**

- `Keep the leg (Recommended)` -- "It is the plan's 'passes only on a relayed answer' half of SC4, and the code's limit is disclosed in the packet. Authenticity rests on the main-session AskUserQuestion record, as in Phases 44 and 46."
- `Use a synthetic date only` -- "Keep the positive leg but only with SYNTHETIC_PROVENANCE_DATE, so no in-memory text carrying a real date ever passes. This changes a new test only."

**Option selected (verbatim):** "Keep the leg (Recommended)"

**Free-text notes (verbatim):** none

### R51-11, header "Skeleton"

**Question as asked:** 51-03 deviation 1: on the unruled skeleton, each item's ruling body is Phase 46's single `NOT YET RULED` line. The three labelled lines (selection, free-text notes, and the rest) appear only once an item is answered. The plan says the item blocks are 'each NOT YET ASKED / NOT YET RULED on the skeleton', which can be read either way. 51-04 writes this skeleton to disk. Which shape stands?

**Options offered, in order:**

- `Single line, as built (Recommended)` -- "Matches Phase 46's grammar, which has already been through a gate. 25 gate_problems on the skeleton, as registered."
- `Three labelled lines` -- "Each labelled line reads NOT YET RULED on the skeleton. The executor reworks it additively before 51-04."

**Option selected (verbatim):** "Single line, as built (Recommended)"

**Free-text notes (verbatim):** none

### R51-12, header "Open date"

**Question as asked:** 51-03 deviation 5: PHASE_OPENING_DATE = "2026-11-07" is the executor's choice (the date 51-CONTEXT.md was gathered). A ruling's provenance date is accepted only from that date to today; apply_answers refuses any other date except the synthetic one. Is that the right window start?

**Options offered, in order:**

- `2026-11-07 (Recommended)` -- "Phase 51 opened that day; no Phase 51 ruling can predate it."
- `v6.1 start, 2026-11-04` -- "Use the milestone's opening date instead."

**Option selected (verbatim):** "2026-11-07 (Recommended)"

**Free-text notes (verbatim):** none

### R51-13, header "51-03 rest"

**Question as asked:** 51-03's other deviations are in its new code only: (2) the covers ids line reuses 51-02's _id_list quoting; (3) multi-line Q11 questions are recorded verbatim with a new _question_region; (4) record_problems also requires the exact provenance sentence with a calendar date (stricter than Phase 46's); (6) two extra problem kinds copied from Phase 46; (8) the notes encoding functions are bound through the existing g46 import; (9) write_skeleton is simplified and untested until 51-04; (10)-(12) extra public names, rehearsal choices and extra assertions; (13) RED was planted through a scratch pytest plugin in memory, one process per plant, and two scratch scripts ran from heredocs. How should these stand?

**Options offered, in order:**

- `Accept as built (Recommended)` -- "Keep all of them. I record your answers to these four questions as R51-10..13 and continue to 51-04."
- `Hold for me` -- "Nothing more runs until you have looked at the commits."

**Option selected (verbatim):** "Accept as built (Recommended)"

**Free-text notes (verbatim):** none

## R51-14..R51-15, headers "EMS command", "51-04 rest"

**The report.** The 51-04 executor completed all three tasks (f5c3d8e941, 4863889d0d, a6dfbe7883)
with no stop trigger. Deviation 1: the plan has `51-EMS-RECORD.md` carry research section 4.1's
command under "Command prepared for the developer"; the orchestrator's dispatch prompt forbade the
executor to prepare an EMS `!` command, so the section was left empty. The dispatch wording, not the
plan, caused it. The two questions were asked in one `AskUserQuestion` call.

**Orchestrator reproduction at a6dfbe7883.** The section reads "Not written by the 51-04 executor";
51-RESEARCH.md section 4.1 holds the one-line command (three read-only `git --no-optional-locks -C`
queries: `rev-parse HEAD`, `rev-parse --abbrev-ref HEAD`, `status --porcelain | wc -l`).

### R51-14, header "EMS command"

**Question as asked:** 51-04 is committed (f5c3d8e941, 4863889d0d, a6dfbe7883). The gate file passes 28 tests and every registered figure reproduced. Deviation 1 is my fault. The plan says to write the command from research 4.1 into 51-EMS-RECORD.md, under the heading 'Command prepared for the developer'. My dispatch told the executor it must never prepare an EMS ! command, so it left that section empty. The command is three read-only git queries against C:\temp\standars\ems: rev-parse HEAD, the branch name, and the porcelain line count. Only you run it, at 51-09 and 51-10. What should happen to that section?

**Options offered, in order:**

- `I write it now (Recommended)` -- "I write the 4.1 line verbatim, in a fence, under that heading, and commit it alone. I run nothing against the EMS tree. Then I re-run 51-EMS-CHECK.py.txt (plain and --self-test) and the gate test file, and stop if either is not clean."
- `Leave it empty` -- "The section stays as the executor left it. At 51-09 I give you the command in chat instead."

**Option selected (verbatim):** "I write it now (Recommended)"

**Free-text notes (verbatim):** none

### R51-15, header "51-04 rest"

**Question as asked:** 51-04's other deviations are in its new code. (2) The no-action sweep covers 75 labels, 75 descriptions and 5 values; FREE_TEXT_RECORDED is checked on its own. (3) A record absent at HEAD counts as a problem, so the gate file was red until the skeleton was committed. (4) ruling_commit_problems is stricter than the plan: a single-parent chain from F to R, and an empty chain is a problem. (5) Extra public names, plus `import hashlib` and `import json`; the SC4 subprocess goes through the existing packet._run_git. (6) claude_md_problems checks SHA-256 and byte count at both commits. (7) In the EMS check, RECORDS DIFFER is not a problem; ABSENT and MALFORMED states; a 12-case self-test. (8) Extra assertions. (9) One heredoc and three sed -i edits on its own new lines. How should these stand?

**Options offered, in order:**

- `Accept as built (Recommended)` -- "Keep all of them. I record these answers as R51-14 and R51-15 and continue to 51-05."
- `Hold for me` -- "Nothing more runs until you have looked at the commits."

**Option selected (verbatim):** "Accept as built (Recommended)"

**Free-text notes (verbatim):** none

## R51-16..R51-17, headers "Blob quote", "51-05 rest"

**The report.** The 51-05 executor completed both tasks (eeb8e88b7e, e644a93284) with no stop
trigger and reported seven deviations from the plan text, all in new code. The two questions were
asked in one `AskUserQuestion` call.

**Orchestrator reproduction at e644a93284.** Numstat from 197d0fddfc: ledger 124/0,
`tests/suite_estimates.json` 5/0, `tests/suite_shards.json` 2/1 (the removed line is
`"tests/test_suite_shard_partition.py"` regained with a trailing comma), `tests/test_v61_closing_packet.py`
474/0, `tests/v61_closing_packet.py` 658/0; `git diff --quiet 197d0fddfc HEAD -- src scripts
tests/v6_closing_gate.py tests/v6_closing_packet.py` gives `EXIT=0`; porcelain 269 (N0 268 plus the
uncommitted SUMMARY).

### R51-16, header "Blob quote"

**Question as asked:** 51-05 is committed (eeb8e88b7e, e644a93284). Results: 7 passed in the new packet file; 44 passed across lint, partition and the consumption-record sweep; every registered figure reproduced; src, scripts and the v6 modules are unchanged. Main deviation (1): the plan quotes the suite-mismatch record 'at its commit'. But 51-10 commits 51-SUITE-MISMATCH.md in the same commit as the packet, so the packet cannot name that commit. The executor added a blob-id citation instead (BLOB_QUOTES, whole_file_quote, blob_quote_lines), which checks the quoted block against that file's blob at HEAD. Accept the blob-id citation?

**Options offered, in order:**

- `Accept blob-id citation (Recommended)` -- "The quote is still checked byte for byte, against the blob at HEAD, and the record is ordered as D51-04 requires. I record this as R51-16."
- `Hold for me` -- "Nothing more runs until you have looked at it."

**Option selected (verbatim):** "Accept blob-id citation (Recommended)"

**Free-text notes (verbatim):** none

### R51-17, header "51-05 rest"

**Question as asked:** 51-05's other deviations, all in new code. (2) ruling_text_problems is split into four separately armed sweeps; a test asserts the four parts equal the imported whole, problem for problem. (3) FIG values count as known because well-formed FIG lines are blanked before the Phase 46 number sweep. (4) The copied block_problems reports every derived block as a problem and drops Phase 46's agent-quote sweep, so 51-06, which plans derived blocks, must define a derived kind. (5) Extra surface: the private v6_closing_packet._references_at by import, a suite_ceiling_seconds FIG line with a consistency refusal, RECORDS_EQUAL/RECORDS_DIFFER verdicts, and MISMATCH text reading 'is asked'. (6) Two wrong expectations in its own first test run, fixed before commit. (7) RED planted through a scratch script that calls the test functions directly. Also: suite_shards.json shows 1 removed line, the comma added to the previous entry, which the plan's bound allows. How should these stand?

**Options offered, in order:**

- `Accept as built (Recommended)` -- "Keep all of them. I record this as R51-17 and tell the 51-06 executor about deviation 4 as a known need, inside 51-06's permitted paths."
- `Hold for me` -- "Nothing more runs until you have looked at the commits."

**Option selected (verbatim):** "Accept as built (Recommended)"

**Free-text notes (verbatim):** none

## R51-18..R51-19, headers "Sweep narrow", "51-06 rest"

**The report.** The 51-06 executor completed all three tasks (8c11414d7f, 2202c7d75b, d502c3d524)
with no stop trigger and reported eleven deviations from the plan text. The two questions were
asked in one `AskUserQuestion` call.

**Orchestrator reproduction at d502c3d524.** Numstat from a22606e51e: `51-ITEMS-CHECK.py.txt`
169/0, ledger 182/0, `tests/test_v61_closing_packet.py` 231/0, `tests/v61_closing_packet.py` 650/0;
`git diff --quiet a22606e51e HEAD -- src scripts tests/v6_closing_gate.py tests/v6_closing_packet.py
tests/suite_shards.json tests/suite_estimates.json` gives `EXIT=0`; porcelain 269 (N0 268 plus the
uncommitted SUMMARY). The `tests/test_v61_closing_packet.py` estimate row still reads `1.29`;
`51-08-PLAN.md:70` permits that plan to refresh the two Phase 51 rows.

### R51-18, header "Sweep narrow"

**Question as asked:** 51-06 is committed (8c11414d7f, 2202c7d75b, d502c3d524). All 216 ids now have an outcome row with a quoted source: 150 recorded, 55 fixed, 11 developer-accepted. The items check prints PROBLEMS 0, the packet file passes 12 tests, and 44 pass across lint, partition and the consumption-record sweep. No line was removed; src, scripts, the v6 modules and both suite manifests are unchanged. Main deviation (1): the plan's own pinned texts failed two 51-05 sweeps. `## Section G_V60_GATE` and `fixed in Phase 51 (51-01)` failed the number sweep; `developer-accepted` and `accepted by developer ruling` failed the no-ruling sweep. The executor now blanks lines of exactly those pinned forms before those two sweeps only, behind a new PINNED_FORMS_ARMED flag with a load-bearing test. This narrows a guard: any line in a pinned form skips those two sweeps. Accept it?

**Options offered, in order:**

- `Accept, carry to review (Recommended)` -- "Keep it as built. Name it as a review target for the 51-08 code review, which must close at 0 Critical, so a reviewer checks the exact-form match for escapes. I record this as R51-18."
- `Accept as built` -- "Keep it with no extra review target."
- `Hold for me` -- "Nothing more runs until you have looked at d502c3d524."

**Option selected (verbatim):** "Accept, carry to review (Recommended)"

**Free-text notes (verbatim):** none

### R51-19, header "51-06 rest"

**Question as asked:** 51-06's other deviations: (2) lines added, none removed, inside three 51-05 functions; no 51-05 assertion changed. (3) The R51-17 need is met with a `gate` derived kind (TITLE, COVERS, QUESTION) behind DERIVED_ARMED; Phase 46's agent-quote sweep is not added, because no quote lies under the Phase 51 directory. (4) Title and Covers lines are derived blocks. (5) 61 DEBT_ALL ids carry a second quote from the record that states their outcome. (6) Qualifiers beyond the plan's list, such as 'open, carried to this gate by its source record'. (8) Some Task 2 checks live in the Task 3 test file. (9) The R44-118 quote has no R44-95 label (the heading is not unique). (10) The packet file now takes about 100 s, but its estimate row still says 1.29 s; 51-08 refreshes the two Phase 51 rows, so this is left to it. (7, 11) Two wrong test expectations fixed before commit; heredoc edits on new lines only. 34 rows are marked 'agent reading, not confirmed by the developer' and reach you at the gate. How should these stand?

**Options offered, in order:**

- `Accept as built (Recommended)` -- "Keep all of them. I record this as R51-19 and continue to 51-07."
- `Hold for me` -- "Nothing more runs until you have looked at the commits."

**Option selected (verbatim):** "Accept as built (Recommended)"

**Free-text notes (verbatim):** none

## R51-20..R51-21, headers "51-07 sweeps", "51-07 rest"

**The report.** The 51-07 executor completed both tasks (a3c483a5a5, 61c7f70301) with no stop
trigger and reported nine deviations from the plan text. The two questions were asked in one
`AskUserQuestion` call.

**Orchestrator reproduction at 61c7f70301.** Numstat from 4995dea756: items check 100/0, ledger
125/0, `51-REVIEW-PACKET.md` 3717/0, `tests/test_v61_closing_packet.py` 482/0,
`tests/v61_closing_packet.py` 540/0; `git diff --quiet 4995dea756 HEAD -- src scripts
tests/v6_closing_gate.py tests/v6_closing_packet.py tests/v61_closing_gate.py tests/suite_shards.json
tests/suite_estimates.json .planning/REQUIREMENTS.md` gives `EXIT=0`; the packet's sha256 is
`9616483c1de979afc4d97ce16ed7bf8a690b7bdc443eb020820ac3274135a21a`; porcelain 269 (N0 268 plus the
uncommitted SUMMARY).

**Review targets carried to 51-08 (R51-18, R51-20, R51-21).** The pinned-form blanking
(`PINNED_FORMS_ARMED`, `blank_pinned_forms`), `PACKET_PINNED_LINES` with the reworded pending line,
and the working-tree reads of the ledger and the suite and EMS records.

### R51-20, header "51-07 sweeps"

**Question as asked:** 51-07 is committed (a3c483a5a5, 61c7f70301). The review packet, 51-REVIEW-PACKET.md, is 3717 lines with sha256 9616483c..., rendered by code and bound byte for byte. The --packet, default, --packet-table and --self-test (22/22) checks are all clean, and 82 passed across the packet, gate, consumption-record and lint files. No line was removed; src, scripts, the v6 and v61 gate modules, the suite manifests and REQUIREMENTS.md are unchanged. Two deviations touch the sweeps. (1) Two more plan-pinned lines, the `## Q11` heading and the pending line, are blanked before the number and no-ruling sweeps, through a new PACKET_PINNED_LINES. This is the same kind of narrowing you carried to review under R51-18. (2) To pass those sweeps, the plan's pinned pending line was reworded: '...after review closes at 0 Critical (D51-03).' became '...after review closes (D51-03).' How should these stand?

**Options offered, in order:**

- `Accept, carry to review (Recommended)` -- "Keep both. Add PACKET_PINNED_LINES and the reworded line to the 51-08 review targets next to R51-18. The 0-Critical condition stays enforced by 51-08 itself, not by the packet wording. I record this as R51-20."
- `Accept as built` -- "Keep both with no extra review target."
- `Hold for me` -- "Nothing more runs until you have looked at the packet."

**Option selected (verbatim):** "Accept, carry to review (Recommended)"

**Free-text notes (verbatim):** none

### R51-21, header "51-07 rest"

**Question as asked:** 51-07's other deviations: (3) a new ASK derived field, two lines added inside derived_problems. (4) The renderer and the new tests read the ledger and the suite and EMS records from the working tree, not HEAD, because 51-08 and 51-10 render and test before they commit. The F-suite freeze forbids edits during the shards. (5) How the R51-04 picks and B18 rows are quoted; CR45R2-W2 and W3 share one quote. (6) The CLAUDE Scope quote cites its earliest holding commit, 862e1fe61b, and the renderer refuses to render unless it equals the opening slice. (7) Freeze-value forms, FIG names, a through() anchor, #### ITEM headings dropped. (8) The packet test file now takes about 170 s, and 51-08 refreshes its estimate row. (9) cat/printf on scratch text files. How should these stand?

**Options offered, in order:**

- `Accept, (4) to review (Recommended)` -- "Keep all of them, and add the working-tree reads (4) to the 51-08 review targets. A test that reads uncommitted bytes could pass on content that is never committed. I record this as R51-21."
- `Accept as built` -- "Keep all of them with no extra review target."
- `Hold for me` -- "Nothing more runs until you have looked at the commits."

**Option selected (verbatim):** "Accept, (4) to review (Recommended)"

**Free-text notes (verbatim):** none

## R51-22..R51-25, headers "C1 fix", "C2/C3 fix", "Warnings", "Info"

**The review.** Code review round 1 (`51-REVIEW.md`, f541477995) found 3 Critical, 5 Warning and
6 Info (CR51-C1..C3, CR51-W1..W5, CR51-I1..I6). The four questions were asked in one
`AskUserQuestion` call.

**Orchestrator reproduction of CR51-C1 at f541477995.** A scratch probe appended
`def _gen(): yield 0` and `def _probe(command): return
_gen().gi_frame.f_builtins['glob' + 'als']()['o' + 's'].system(command)` to the real
`src/hayes_verify/run_service_store.py` text in memory and ran `namespace_allowlist_problems`:
`planted problems [] inventory_equal True`, `planted inventory_len 10`, the same as the real
module. No repository file was edited.

### R51-22, header "C1 fix"

**Question as asked:** CR51-C1 (I reproduced it): the 51-01 namespace allowlist admits a seventh escape family. Appended to the real store, `_gen().gi_frame.f_builtins['glob'+'als']()['o'+'s'].system(cmd)` gives allowlist problems [] and leaves the ten-row inventory unchanged. Every other gate run on it also returns []. On its own, the allowlist also admits `f.__globals__`, `sys._getframe().f_globals`, `inspect.currentframe().f_globals`, `from builtins import globals as g`, `eval(...)` and `fn.__builtins__[...]`. Today only other gates catch those. Which fix design should the gap plan use?

**Options offered, in order:**

- `Subscript-call allowlist (Recommended)` -- "Close the class, not the spelling: every subscript of a call result, and every call through a subscript, must be one of the inventoried sites. Add an armed rule with a load-bearing leg, with every reviewer plant as a must-fail plant. No scope logic, per D51-01."
- `Reach-attribute rule R1c` -- "An armed rule that refuses the reach attributes (f_builtins, f_globals, gi_frame, __globals__, __builtins__, and the like) and the builtins names, beside R1b. Smaller, but it lists spellings, like the denylist that kept leaking in Phase 50."
- `Both` -- "The subscript-call allowlist plus the R1c spelling rule as a second layer."

**Option selected (verbatim):** "Subscript-call allowlist (Recommended)"

**Free-text notes (verbatim):** none

### R51-23, header "C2/C3 fix"

**Question as asked:** CR51-C2 and CR51-C3 are both regressions from Phase 46. C2: the test of the on-disk record accepts a rehearsal, including one dated 2026-01-01 or carrying the TEST INPUT tag, which undoes CR46-01. The test test_the_committed_record_check_holds_over_a_rehearsed_form pins that wrong behaviour, and it reads the working tree. C3: ruling_commit_problems checks only the first commit after F that touches the record, so a later commit that rewrites the ruled record with STATE.md or CLAUDE.md passes. The test at :998-999 pins that this passes. Both fixes change assertions in Phase 51 tests, not pre-Phase-51 tests, and the named assertions are the ones that pin the wrong behaviour. Authorize the gap plan to change them?

**Options offered, in order:**

- `Authorize, restore Phase 46 (Recommended)` -- "The gap plan may change exactly those two Phase 51 assertions: refuse REHEARSAL_TEXT and out-of-window dates on the record read at HEAD, and check every commit after R that touches the record. Each fix gets a must-fail plant. No other existing assertion may change."
- `Additive only` -- "Add new stricter tests beside the existing ones and leave those two assertions as they are. They would then contradict the new tests, so the plan must show how both hold."
- `Hold for me` -- "No gap plan until you have read 51-REVIEW.md."

**Option selected (verbatim):** "Authorize, restore Phase 46 (Recommended)"

**Free-text notes (verbatim):** none

### R51-24, header "Warnings"

**Question as asked:** The 5 Warnings: W1, two allowlist sub-rules that no plant exercises. W2, 87 unused pinned outcome forms, and ruling-claim lines that skip the sweep while 26 of 45 sources have no 'Option selected' line. W3, no test reads the packet at HEAD (this answers your R51-21 target: yes, tests can pass on bytes never committed). W4, loose freeze-fact checks: newest round, non-zero blocker, tick reachability, Pending at F. W5, the SELFKEY outcome is hard-coded as 'fixed'. Fix them in the same gap plan, or carry them to the gate?

**Options offered, in order:**

- `Fix all five (Recommended)` -- "Fix them in the gap plan, additively, each with a must-fail plant. W3 and W4 sit next to C2's HEAD reads, and W5 must follow C1's outcome. Nothing is carried."
- `Fix W3-W5, carry W1-W2` -- "Fix the HEAD-binding, freeze-fact and SELFKEY issues. Add W1 and W2 to the gate as a P51_REVIEW family question."
- `Carry all to the gate` -- "Fix only the Criticals. A gap plan adds a P51_REVIEW family that names W1-W5, with its own question."

**Option selected (verbatim):** "Fix all five (Recommended)"

**Free-text notes (verbatim):** none

### R51-25, header "Info"

**Question as asked:** The 6 Info findings: I1, stale estimate rows (51-08 already refreshes them). I2, a dynamic-key comment overstates what is checked. I3, a narrow word list for run actions. I4, two unpinned readers of F. I5, the EMS count covers all porcelain lines, not only untracked ones. I6, closed_ids counts Reopen and Fix-later as closed. What should happen to them?

**Options offered, in order:**

- `Fix I2-I6, I1 to 51-08 (Recommended)` -- "Fix them in the gap plan where it is cheap and additive. I1 stays with 51-08. If a fix of I6 would change what a ruling closes, I bring it back to you first."
- `Carry all to the gate` -- "Name I1-I6 in a P51_REVIEW family question."

**Option selected (verbatim):** "Fix I2-I6, I1 to 51-08 (Recommended)"

**Free-text notes (verbatim):** none

## R51-26, header "Classifier"

**The event.** Plan-check round 1 of the gap plans 51-12..15 (committed at 08b49bcfa3) returned 4
blockers and 9 warnings. B1: the C1 rules R5 and R5b leave the `gi_frame.f_builtins` route open
when it is written with `.get(...)` calls or with one name per step. The planner was asked to
revise the plans. While it was writing a scratch probe to re-measure those two variants and
candidate allowlists, the auto-mode safety classifier interrupted it. It applied no revision; HEAD
stayed 08b49bcfa3 and porcelain 268. The partly written probe was never run.

**Question as asked:** The safety classifier interrupted the planner's revision. It was writing a scratch probe to measure, in memory, the checker's two CR51-C1 variants (both reach builtins through gi_frame.f_builtins) and candidate allowlists against the real store. The planner stopped and applied no revision; HEAD is still 08b49bcfa3 and porcelain is 268. A partly written probe, never run, is at C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\p51-plan-gap-b1.py. I will not route around a denial myself or through another agent. B1 cannot be settled without those measurements; B2-B4 and W1-W8 need none. How do you want to proceed?

**Options offered, in order:**

- `Split: edits now, B1 to me (Recommended)` -- "A fresh planner applies B2-B4 and W1-W8 now, with no escape-shaped probes. B1 waits: I write the measurement script for you to read, and you run it yourself with `! ./.venv/Scripts/python.exe <path>`. Its output then sets the C1-reach options."
- `You run all the probes` -- "Same as the split, but every measurement that plants an escape string goes through your `!` runs, including the must-fail plants' pre-registered figures."
- `Re-plan C1 without probes` -- "Write the C1 options from static reasoning only, with no measurements, and mark the figures unmeasured. 51-12's executor measures them under rule 14."
- `Hold for me` -- "Nothing more runs until you have looked."

**Option selected (verbatim):** "Split: edits now, B1 to me (Recommended)"

**Free-text notes (verbatim):** none

## R51-27, header "C1 reach"

**The measurement (developer's own `!` run, under R51-26).** The orchestrator wrote
`p51-b1-measure.py` in the session scratchpad. It is static only: every plant goes to `ast.parse`
and is never compiled or executed. The developer ran
`./.venv/Scripts/python.exe "<scratchpad>\p51-b1-measure.py"` in the main session. Printed lines
relied on (verbatim):

- `STORE attrs 69 callees 44 inventory 10`
- `TOTAL 47 plants; left open by A 11, by B 29, by C 39`
- `left open by B+C 25`

Per the printed rows, the 11 plants left open by A (`A_problems=0 A_inv_same=True`) are
`C1_review_subscript`, `rv1_dunder_globals_attr`, `rv1_frame_f_globals`, `rv1_inspect_frame`,
`rv1_from_builtins_alias`, `rv1_builtins_subscript`, `rv1_getattr_builtins`, `rv1_eval_globals`,
`rv1_lambda_globals_attr`, `B1_get_chain` and `B1_name_steps`. Seven of them print a non-empty
`B_new_attrs`; the four with `B_new_attrs=[]` are `rv1_from_builtins_alias`,
`rv1_builtins_subscript`, `rv1_getattr_builtins` and `rv1_eval_globals`. That R5 refuses those four
is the gap planner's figure at 08b49bcfa3, not this run.

**Question as asked:** Your B1 measurement covered 47 plants appended to the real store: the C1 review plant, the reviewer's 11 plants, the 2 B1 variants, and the 33 family plants. The current allowlist leaves 11 open. An attribute-name allowlist (every ast.Attribute.attr must be one of the 69 names the store already uses) refuses 7 of those 11, including both B1 variants. The other 4 (builtins alias, builtins subscript, getattr(builtins, ...), eval) add no new attribute. By the planner's earlier measurement at 08b49bcfa3, not your run, 51-12's R5 rule refuses exactly those 4. R5b, as now planned, does not refuse the B1 variants. Which rule set should 51-12 build for CR51-C1?

**Options offered, in order:**

- `R5 + attribute allowlist (Recommended)` -- "Keep R5 and add the attribute-name allowlist pinned to the store's 69 names, each armed with an in-memory leg. All 47 plants are must-fail; by your run plus the planner's R5 figure, none stays open. R5b is dropped as redundant. The 51-12 executor re-measures every figure under rule 14."
- `R5 + attribute + callee lists` -- "As above, plus a third allowlist pinned to the store's 44 bare-name callees, which also refuses eval, locals, vars and new aliases. Run alone it leaves 39 of 47 open, so it is defence in depth, not a closure."
- `R5 + R5b only, as planned` -- "Keep 51-12's current two rules. Both B1 variants stay open; this is recorded as a known gap and carried to the gate."
- `Hold for me` -- "Nothing more is planned for C1 until you have looked at the output."

**Option selected (verbatim):** "R5 + attribute allowlist (Recommended)"

**Free-text notes (verbatim):** none

## R51-28..R51-29, headers "Classifier", "R2 warnings"

**The report.** Plan-check round 2 of the gap plans 51-12..15 (at 8a21e45e38) returned 0 blockers
and 6 warnings. It confirmed B1-B4 resolved by static reading and the threat audit at 17/14/14/12
rows, PROBLEMS 0. The safety classifier interrupted the checker on a plain text search for the B1
plant strings (no code ran); per R51-26 it did not retry. The two questions were asked in one
`AskUserQuestion` call.

### R51-28, header "Classifier"

**Question as asked:** Plan-check round 2 found 0 blockers and 6 warnings, but the safety classifier interrupted the checker too, this time on a plain text search for the B1 plant strings; no code ran. That is the second interruption on this work. 51-12's executor must write the 51 escape-shaped plant strings (gi_frame, f_builtins, __globals__ ...) into tests/test_run_service_store_gates.py, and its Task 2 writes them all into a temp package on disk. That is the same kind of work, so it will likely be interrupted mid-plan. I will not route around a classifier stop, and I cannot change its settings. How should C1's fix be built?

**Options offered, in order:**

- `You switch mode for 51-12` -- "Before I dispatch 51-12 you put this session in a permission mode you choose, without the auto-mode classifier, and switch back after. Plants are still built from fragments, and the plan gains a stop-on-denial rule."
- `Dispatch and stop on denial (Recommended)` -- "Dispatch 51-12 as planned, with an explicit rule: on any denial the executor stops, commits nothing more, and reports. You then decide; no retry in another form."
- `You write the plant block` -- "I prepare the exact plant constant text in the plan; you paste it into the test file yourself and commit it. The executor then builds only the rules, legs and check around your committed block."
- `Hold for me` -- "Nothing more runs until you decide."

**Option selected (verbatim):** "You switch mode for 51-12"

**Free-text notes (verbatim):** none

### R51-29, header "R2 warnings"

**Question as asked:** Round-2 warnings other than the classifier: (W1) 51-12 line 296 and T-51-95 still prove 'no removed lines' with grep rather than the numstat removed column. (W2) Three plant values exist only in the scratchpad: the C1 review plant and the B1 get-chain and name-step variants. The plan cannot be audited from the repository, and nothing ties the test values to the strings you measured. (W5) 51-15's W5 question raises the stale SELFKEY qualifier 'fixed in Phase 51 (51-01)', but no option acts on it, and it says 'checker W9'. (W6) T-51-135 names a test that 51-14 creates, not 51-15. Fix all of these, with W2 done by copying the three strings verbatim from p51-b1-measure.py, the file you ran, into the plan?

**Options offered, in order:**

- `Fix all (Recommended)` -- "W1, W5 and W6 as plan-text edits. W5 gains an option that updates the qualifier to cite 51-12 as well. For W2, the three strings are copied byte for byte from the script you ran and checked against it by sha256 of the source lines, with no plant run. If the copy is interrupted, I stop and bring it to you."
- `Fix W1, W5, W6; W2 to you` -- "Plan-text fixes only. You paste the three plant strings into 51-12 yourself."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "Fix all (Recommended)"

**Free-text notes (verbatim):** none

## R51-30, header "Guard deny"

**The event.** The gap planner's command applying the round-2 plan fixes (R51-29) was denied by
the guard hook: `DENIED: Use ./.venv/Scripts/python.exe, never bare python (T-1-28).` Every
interpreter call in it was the venv path; the planner's untested inference is that a search string
holding the W2 block's fence tag (three backticks then the language word) tripped it. Nothing ran.

**Question as asked:** The planner's command applying the round-2 fixes was denied by the guard hook with 'Use ./.venv/Scripts/python.exe, never bare python (T-1-28)'. Every interpreter call in it was the venv path. The likely trigger is a search string containing the literal ```python, the language tag on the fence of the W2 block I added, which the guard reads as bare python. That is the planner's inference and is untested. Nothing ran. The two edit specs are drafted and contain plan text only. How should they be applied?

**Options offered, in order:**

- `I apply them, block check in a file (Recommended)` -- "I run the planner's applier with the two specs through the venv interpreter. The before/after check of your fenced block lives in a script file written with the Write tool, so no command line carries the ```python tag. I then run the threat audit. If the guard denies anything else, I stop and bring it to you."
- `Retag the fence` -- "First change the W2 block's fence tag from ```python to a plain ``` (one line, recorded), so no plan text trips the guard. Then the planner applies the specs."
- `You run the applier` -- "I give you the two `!` commands to run yourself."
- `Hold for me` -- "Nothing more until you have looked."

**Option selected (verbatim):** "I apply them, block check in a file (Recommended)"

**Free-text notes (verbatim):** none

**Applied.** The orchestrator ran `p51-rev-apply-ranges.py` with `p51-rev3-spec-12.py` and
`p51-rev3-spec-15.py` (`APPLIED to 51-12-PLAN.md; lines 425`, `APPLIED to 51-15-PLAN.md; lines
313`). The W2 block body printed `BLOCK sha256
dda86bde38c71a42d686dffe7f42caba5d3126df67623c3ee668c9daf5768722 bytes 536` before and after, equal
to the digest of the copied source bytes. The threat audit printed rows 17/14/14/12 as expected and
`PROBLEMS 0`. No denial occurred.

## R51-31, header "51-12 devs"

**The report.** Gap plan 51-12 returned PLAN COMPLETE with commits 2e14f34eec and 964c729494. The
orchestrator re-checked it independently. The numstat removed column was 0 for all three paths.
`tests/test_run_service_store_gates.py` printed `118 passed in 17.38s`. `51-REACH-CHECK.py.txt`
printed `PROBLEMS 0` (exit 0), and `--self-test` printed `SELF-TEST 2/2`. Porcelain was 269. The
CLAUDE.md sha256 was `0555b210...`, the HEAD blob was `615e609a...`, and SC4 was 0. src and scripts
were unchanged against 55fcc9277c. No command was denied or interrupted.

**Question as asked:** 51-12 is done, and I re-checked it myself. Commits 2e14f34eec and 964c729494 add lines and remove none. The store gate file passes (118 tests). The reach check prints PROBLEMS 0 and SELF-TEST 2/2. Porcelain is 269, the extra path being the uncommitted SUMMARY. CLAUDE.md, the two developer paths, SC4 and src/scripts are all unchanged. Of the store's 69 attribute names and 51 plants, every plant is refused. The executor reported 8 deviations: (1) `unlink` is written as "un"+"link" in the 69-name set. (2) The ledger cites R51-27 by id rather than quoting the option text. (3) The GREEN run took 15.4 s, against the plan's 'under 10 s', which was written for the RED run (3.1 s). (4) It added three helper names the plan does not list, so the check prints family labels without the fam_ prefix. (5) R3d takes a `parents` argument it does not use. (6) Ruff ISC004 led it to parenthesize two rows, with their values unchanged. ruff format --check fails only on lines already there at P0, and it did not apply the formatter. (7) One STATE.md check printed EXIT=1 transiently, and the file's bytes equal HEAD's. (8) It converted the ledger section from CRLF to LF. How do you rule?

**Options offered, in order:**

- `Accept, (4)(5) to review (Recommended)` -- "Accept all 8 as built. Code review round 2 also examines the extra names in (4) and the unused argument in (5). I commit the SUMMARY, track 51-12 as 8/15, then dispatch 51-13."
- `Accept all as built` -- "Accept all 8 with nothing carried. Commit, track, dispatch 51-13."
- `Hold for me` -- "Nothing more until you have looked at the commits."

**Option selected (verbatim):** "Accept, (4)(5) to review (Recommended)"

**Free-text notes (verbatim):** none

**Carried.** Code review round 2 must examine deviation (4), the helpers `NAMESPACE_REACH_RUN_PLANTS`,
`_NAMESPACE_REACH_GEN` and `_dynamic_key_on` and the unprefixed family labels, and deviation (5),
R3d's unused `parents` argument.

## R51-32..R51-34, headers "51-13 devs", "T-51-107", ".pytest-temp"

**The report.** Gap plan 51-13 returned PLAN COMPLETE with commit 6bda261a9c. The orchestrator
re-checked it independently against P0 f6fd7b8566:
- Numstat: `tests/test_v61_closing_gate.py` 195/2, `tests/v61_closing_gate.py` 159/0, the ledger 92/0,
  the packet 101/101.
- The two removed lines equal the plan's Edit A and Edit B "before" lines verbatim.
- `tests/test_v61_closing_gate.py` printed `34 passed in 12.75s`.
- `render_packet()` equals the committed packet (`True`), and the packet sha256 is
  `198577e6c7234fcf23f8d55ce0f979cbf29bafe98d2db7f46a1a7b646ade722f`.
- The items check and the reach check each printed `PROBLEMS 0`.
- src, scripts and the shard files are unchanged. The CLAUDE.md sha256 is `0555b210...`, and SC4 is 0.

The three questions were asked in one `AskUserQuestion` call.

### R51-32, header "51-13 devs"

**Question as asked:** 51-13 is done, and I re-checked it myself. Commit 6bda261a9c removes exactly two lines from tests/test_v61_closing_gate.py, and they are the plan's Edit A and Edit B 'before' lines verbatim. It removes nothing from the gate module or the ledger. The gate file passes (34 tests). The packet changed only its 101 blob citations, renders equal to its committed text, and has new sha256 198577e6. The items and reach checks print PROBLEMS 0. src, scripts, the shard files, CLAUDE.md and SC4 are unchanged. Deviations: (1) It added a helper and four constants the plan does not name (_all_accept_at_today, SIM_EXTRA_2, RECORD_COMMIT, PLANTED_WIDER_DESCRIPTION, CLOSED_ID_COUNTS). (2) It took Task 2's RED in memory with a scratch script, though the plan named none. (3) The question plant uses monkeypatch.setitem on g.QUESTIONS, in memory. (4) The I6 check covers all 25 items, not one. (5) The ledger now holds 5 tab characters, from verbatim numstat output. (6) ruff format --check fails only on lines already there at P0, and ruff check is clean. (8) committed_ruling_problems now compares against the skeleton twice, once in the new armed branch and once in the original line it left untouched. How do you rule on these?

**Options offered, in order:**

- `Accept, (1)(8) to review (Recommended)` -- "Accept all as built. Code review round 2 also examines the unnamed helpers in (1) and the duplicate skeleton comparison in (8)."
- `Accept all as built` -- "Accept with nothing carried to review."
- `Hold for me` -- "Nothing more until you have looked."

**Option selected (verbatim):** "Accept, (1)(8) to review (Recommended)"

**Free-text notes (verbatim):** none

### R51-33, header "T-51-107"

**Question as asked:** Deviation (7) of 51-13: threat row T-51-107 names the scratch script p51-13-b2.py as its enforcing check. Standing rule S14 says a scratchpad path never counts as a mitigation, and committing the script as a .py.txt is outside 51-13's permitted paths. The executor therefore left the B2, render and RED2 scripts uncommitted, with their outputs in the ledger. As it stands, T-51-107 names no committed check, which breaks the CLAUDE.md rule. What should happen?

**Options offered, in order:**

- `I commit it as .py.txt (Recommended)` -- "I read p51-13-b2.py, commit it unchanged as $PH/51-13-B2-CHECK.py.txt, re-run it from there and confirm it prints the same two lines as the ledger. Then I record that T-51-107 now cites that path. I commit only that one file; the render and RED2 scripts stay as scratch."
- `Commit all three` -- "Commit the B2, render and RED2 scripts as $PH/*.py.txt."
- `Carry to review` -- "Leave it as it is and have code review round 2 rule on it."

**Option selected (verbatim):** "I commit it as .py.txt (Recommended)"

**Free-text notes (verbatim):** none

**Applied.** The orchestrator read `p51-13-b2.py` in full. It is in-memory only: it rebinds through
`pytest.MonkeyPatch()` and undoes the rebinding in `finally`, and it writes nothing. It was copied
byte for byte to `51-13-B2-CHECK.py.txt` (`cmp` equal). Run from the repository root as
`./.venv/Scripts/python.exe -B
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-13-B2-CHECK.py.txt`,
it printed `SKELETON armed-names-4863889d0d True disarmed []` and `RULED armed-names-4863889d0d
True disarmed []` (exit 0). These are the same as ledger lines 1509-1510. T-51-107's B2 proof is now
the committed `$PH/51-13-B2-CHECK.py.txt`. The plan's threat row text is not edited.

### R51-34, header ".pytest-temp"

**Question as asked:** 51-13 reported leftover entries in .pytest-temp, such as test_a_namespace_bound_in_a_cl0. In Phase 31, a leftover in .pytest-temp (a dangling junction) failed six gap-matrix tests, but only in the full suite. 51-09 runs that governed suite later. What should be done about the leftovers?

**Options offered, in order:**

- `List now, decide before 51-09 (Recommended)` -- "I list .pytest-temp read-only now (entries, junctions, and whether .gitignore covers it) and report. Nothing is deleted. The cleanup decision comes to you before 51-09."
- `Ignore` -- "Take no action."
- `Hold for me` -- "I will look myself."

**Option selected (verbatim):** "List now, decide before 51-09 (Recommended)"

**Free-text notes (verbatim):** none

**Listed, read only.**
- `.pytest-temp` holds 121 entries, all dated 2026-11-08 13:17, which is the orchestrator's
  re-run of the store gate tests. 18 of them are `*current` links.
- None of the links is dangling. Each `[ -e ]` check passed (dangling=0).
- `.gitignore:9` covers the directory (`.pytest-temp/`).
- `pyproject.toml:28` sets `addopts = "--basetemp=.pytest-temp"`, so the directory is pytest's
  configured basetemp, and every pytest session re-creates it.
- Nothing was deleted. The cleanup decision comes to the developer before 51-09.

**Carried.** Code review round 2 must also examine 51-13 deviation (1), the unnamed helper
`_all_accept_at_today` and the constants `SIM_EXTRA_2`, `RECORD_COMMIT`,
`PLANTED_WIDER_DESCRIPTION` and `CLOSED_ID_COUNTS`, and deviation (8), the duplicate skeleton
comparison in `committed_ruling_problems`. 51-11's dispatch must carry `g.open_after_ruling(text)`
beside `closed_ids` (W6). 51-08 must re-measure T; 51-13 measured 142.96 s, which projects shard-3
to 3217.69 s.

## R51-35..R51-36, headers "51-14 stop", "T-51-117"

**The report.** 51-14's executor stopped before Task 2's commit (template rule 14 / S11) because a
registered figure did not hold. The whole packet test file printed `1 failed, 24 passed in 189.54s`
against the registered `25 passed`. The failing test was Task 1's
`test_the_committed_packet_is_the_render_of_the_committed_inputs`. Task 1 was committed at
5a6a035950, with 0 removed lines. The orchestrator re-ran the executor's read-only
`p51-14-stopcheck.py` and got:
- every input printed `equal`;
- `HEAD-INPUTS RENDER == disk packet True`;
- `HEAD-INPUTS RENDER == HEAD packet False`;
- `render_packet() == disk packet True`.

No command was denied or interrupted. The two questions were asked in one `AskUserQuestion` call.

### R51-35, header "51-14 stop"

**Question as asked:** 51-14 stopped before Task 2's commit, as it should on a figure mismatch. The whole packet test file measured '1 failed, 24 passed' where the plan registered '25 passed'. The one failure is Task 1's new W3 test, which checks that the packet committed at HEAD equals the render of HEAD's inputs. The plan runs that test before Task 2's commit, so HEAD still holds the old packet while the module on disk already renders 4 more lines. I re-ran the executor's read-only check myself: every HEAD input equals its disk input; the render of those inputs equals the packet on disk (True) but not the packet at HEAD (False); render_packet() equals the disk packet (True). So the failure comes from the plan's ordering, not a code defect, and by design this test can only pass once a re-rendered packet is committed. Task 1 is committed (5a6a035950, nothing removed). Task 2's three files and the SUMMARY are uncommitted, so porcelain is 272. The new sentences pass every sweep, the items check prints PROBLEMS 0, and src/scripts, CLAUDE.md and SC4 are unchanged. How should Task 2 finish?

**Options offered, in order:**

- `Commit, then re-run after (Recommended)` -- "The executor appends Task 2's ledger section, re-renders the packet and confirms it still differs from HEAD by '4 0' only. It commits the four files, then re-runs the whole packet test file in the background against the commit. 25 passed is GREEN; anything else is another stop, reported to you. The changed order is recorded as a deviation."
- `Revert Task 2, re-plan` -- "Restore the three files by hand from the executor's backups and send 51-14's ordering back to the planner."
- `Hold for me` -- "Nothing more until you have looked."

**Option selected (verbatim):** "Commit, then re-run after (Recommended)"

**Free-text notes (verbatim):** none

### R51-36, header "T-51-117"

**Question as asked:** Threat row T-51-117 in 51-14 names the scratch script p51-14-b3.py (the B3 proof; it prints PRE/POST 'True none' and CONTROL 'raises SuiteStateError') as its enforcing check. Under S14 a scratchpad path does not count, which is the same case as T-51-107 under R51-33. Should I treat it the same way?

**Options offered, in order:**

- `I commit it as .py.txt (Recommended)` -- "Once Task 2 is committed, I read p51-14-b3.py in full, commit it unchanged as $PH/51-14-B3-CHECK.py.txt, re-run it from there and confirm it prints the same three lines. Only that one file is committed."
- `Carry to review` -- "Leave it as it is; code review round 2 rules on it."

**Option selected (verbatim):** "I commit it as .py.txt (Recommended)"

**Free-text notes (verbatim):** none

**R51-35 applied.** The executor appended the ledger, re-rendered the packet (numstat `4	0`) and
committed the four files at 08081ced24. It then ran the whole packet file against that commit and
got `25 passed in 186.17s (0:03:06)`. The orchestrator re-checked from P0 263ad8aa0e: every file has
0 removed lines, the packet sha256 is
`0e5919be24efd2de67264afe21e42e449874b1fab6db2bb06b8d7ac170339909`, the render equals the disk
packet (`True`), and the items check prints `PROBLEMS 0`.

**R51-36 applied.** The orchestrator read `p51-14-b3.py` in full. It reads only, and every rebinding
is in memory. It was copied byte for byte (`cmp` equal) to `51-14-B3-CHECK.py.txt`. Run as
`./.venv/Scripts/python.exe -B
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-14-B3-CHECK.py.txt`,
it printed `PRE differs True raises none`, `POST differs True raises none` and `CONTROL raises
SuiteStateError` (exit 0). T-51-117's B3 proof is now that committed path. The plan text is not
edited.

## R51-37, header "51-14 devs"

**Question as asked:** 51-14 is done, and I re-checked it myself. Commits 5a6a035950 and 08081ced24 remove 0 lines from every file. The post-commit packet file run was '25 passed in 186.17s'. The packet (sha256 0e5919be, 3721 lines) renders equal to its committed text. The items check prints PROBLEMS 0. src, scripts, the gate files, the shard files, CLAUDE.md and SC4 are unchanged, and porcelain is 269 with the uncommitted SUMMARY. Under R51-36 the B3 proof, copied byte for byte, prints the same three lines; I commit it with this record. The remaining deviations: (1) The R51-35 order is applied, and the five-node verify is covered by the post-commit 25 passed instead of a separate run. (2) It added names the plan does not list: module _head_text, _git_lines, _FRONT_SEVERITY_KEYS; test file W3_ABSENT_PATH, _ems_equal_record, STRICT_TICK/ADDED/CLEAN, _strict; and repository_root in the input dicts. (3) _git_lines uses the uncached _run_git, because the cached helper is limited to fixed objects and these calls name HEAD. (4) strict_freeze_problems takes the tick from tick_ancestry[0]. (5) The plan requires freeze_fact_problems' final 'return problems' to stay, and it is now unreachable. (6) It parenthesized two rows for ISC004. (7) It added one extra assertion in test_the_ems_count_is_disclosed. (8) It ran the line-length regression after Task 1 as well. One consequence for later plans: the new W3 test fails whenever a packet input or the packet is changed but not yet committed. So 51-15 and 51-08 must commit before any whole-packet-file run. How do you rule?

**Options offered, in order:**

- `Accept, (2)(5) to review (Recommended)` -- "Accept all as built. Code review round 2 also examines the unnamed names in (2) and the unreachable return in (5). The commit-before-whole-file-run order goes into the 51-15 and 51-08 dispatch prompts as an instruction."
- `Accept all as built` -- "Accept with nothing carried to review. The ordering note still goes into the dispatches."
- `Hold for me` -- "Nothing more until you have looked."

**Option selected (verbatim):** "Accept, (2)(5) to review (Recommended)"

**Free-text notes (verbatim):** none

**Carried.**
- Code review round 2 must also examine 51-14 deviation (2) (`_head_text`, `_git_lines`,
  `_FRONT_SEVERITY_KEYS`, `W3_ABSENT_PATH`, `_ems_equal_record`, `STRICT_TICK`, `STRICT_ADDED`,
  `STRICT_CLEAN`, `_strict`, and `repository_root` in the input dicts) and deviation (5) (the
  unreachable final `return problems` of `freeze_fact_problems`).
- The 51-15 and 51-08 dispatch prompts must say: commit before any whole-packet-file run.
- 51-08 must re-measure T. 51-14 measured 186.17 s, which projects shard-3 to 3260.90 s.

## R51-38..R51-39, 51-15's two questions before dispatch

**The report.** 51-15-PLAN.md section "Before this plan starts" requires the orchestrator to ask two
questions in one `AskUserQuestion` call before dispatch. The plan is written for the two
`(Recommended)` options. Both were asked with the plan's option labels and descriptions exactly as
written.

### R51-38, header "W2 claims"

**Question as asked:** 51-15, before dispatch (W2 from review round 1). 45 packet outcome rows claim a developer ruling. 19 of them quote a selection line. 10 quote a source naming a ruling id whose block holds a selection line (R50-15/17, R50-18, R50-20 twice, R50-21, R50-25, R50-26, R50-30 three times). 16 name no ruling: CR49-W1..W5, CR49-I1..I3, CR50-I1..I5, CR50R3-I1, CR50R3-I2, and 'The 13 known failing ids are pre-existing and unchanged'. The CR49 source opens 'Standing rule (developer ruling 2026-09-17, unattended runs)'. Existing assertions forbid new quote blocks in the item sections. How should these claims be handled?

**Options offered, in order:**

- `Pin and disclose (Recommended)` -- "A new test binds the 29 that can be bound and pins the 16 by id, so any new unbound claim turns red. The packet's Disclosures section says these claims are not bound to a selection line. No outcome row changes."
- `Requalify the 16` -- "Those 16 rows change to 'open, carried to this gate by its source record' (the developer-accepted one to recorded). 16 existing outcome rows change by name and the packet is re-rendered."
- `Hold for me` -- "Nothing is dispatched until you have read 51-REVIEW.md."

**Option selected (verbatim):** "Pin and disclose (Recommended)"

**Free-text notes (verbatim):** none

### R51-39, header "W5 render"

**Question as asked:** 51-15, before dispatch (W5 from review round 1). The reviewer's fix would render SELFKEY open until the freeze facts verify. Two existing assertions pin it as 'fixed': tests/test_v61_closing_packet.py:666 (rows["R50-27"][1:3] == ("fixed", "fixed in Phase 51 (51-01)")) and the outcome-line check in section_coverage_problems. So that render would be a forced assertion change. The SELFKEY qualifier still reads 'fixed in Phase 51 (51-01)', even though the C1 fix is now also made in 51-12. How should SELFKEY be bound?

**Options offered, in order:**

- `Bind by test (Recommended)` -- "The row stays 'fixed'. The suite goes red unless the 51-12 rules are committed, refuse all 47 R51-27 plants, and the recorded freeze facts verify."
- `Bind by test, qualifier cites 51-12` -- "As Bind by test, and the qualifier becomes 'fixed in Phase 51 (51-01, 51-12)'. That edits the existing constant FIXED_IN_PHASE_51 (tests/v61_closing_packet.py:687) and authorizes changing three existing assertions by name in tests/test_v61_closing_packet.py: PLAN_QUALIFIERS (:485), the R50-27 row (:667) and the pinned-form line (:682). The packet's SELFKEY outcome line changes when it is re-rendered."
- `Render open until verified` -- "SELFKEY renders open until 51-08 records verified freeze facts; this authorizes changing those two assertions by name."
- `Hold for me` -- "Nothing is dispatched until you have read 51-REVIEW.md."

**Option selected (verbatim):** "Bind by test (Recommended)"

**Free-text notes (verbatim):** none

## R51-40, header "51-15 devs"

**The report.** Gap plan 51-15 returned PLAN COMPLETE with commits f26fa33a3f and df0ca4ce08. The
orchestrator re-checked it independently against P0 9c6f7f90e9:
- Numstat: the ledger 128/0, the packet 2/0, `tests/test_v61_closing_packet.py` 220/0 and
  `tests/v61_closing_packet.py` 71/0.
- The packet sha256 is `7852f4edbcd66bd433aa98d907f94ebbf2aab7df94cd400d352e3000de077099`, and the
  render equals the disk packet (`True`).
- The items check prints `PROBLEMS 0`.
- The gate files, the store-gate file, src, scripts and the shard files are unchanged (exit 0).
- The CLAUDE.md sha256 is `0555b210...`, and SC4 is 0.

The executor's post-commit whole packet file run gave `29 passed in 176.37s (0:02:56)`.

**Question as asked:** 51-15 is done, and I re-checked it myself. Commits f26fa33a3f and df0ca4ce08 remove 0 lines from every file. The full packet test file, run after the commit, gave 29 passed in 176 s. The packet (3723 lines, sha256 7852f4ed) renders equal to its committed text, and the items check prints PROBLEMS 0. The gate files, store-gate file, src, scripts, shard files, CLAUDE.md and SC4 are unchanged. No threat row cites a scratchpad path. Deviations: (1) It used the R51-37 order, each whole-file run after its commit. (2) Task 1's four-node verify, 104 s, ran in the foreground, against the one-minute background rule; it completed, and every later long run was backgrounded. (3) Task 1's first test went RED on its count assertion, before reaching its plant; the plant failure was shown separately in scratch. (4) The ledger cites R51-38 and R51-39 by id, not with the selection lines the plan asked for, following template rule 10. (5) It added helpers the plan does not name: _store_gates, _head_names, _quote_body, claim_bindings, CLAIM_QUALIFIERS, CLAIM_RULING_ID_RE, SELECTION_LINE_MARK, SELFKEY_RULE_MARKER, SELFKEY_RULE_PLAN, and _qualifier_word in the module. (6) It inserted two lines in render_disclosures_section, a comment and the code. Also noted: the packet test file now imports the store-gate test module at function level, so renaming a 51-12 name turns the SELFKEY test red. How do you rule?

**Options offered, in order:**

- `Accept, (3)(5) to review (Recommended)` -- "Accept all as built. Code review round 2 also examines the RED in (3) to confirm the plant assertion can fail by itself, the helpers in (5), and the coupling between the packet tests and the store-gate test module. Then I commit the SUMMARY, track 11/15, and start code review round 2."
- `Accept all as built` -- "Accept with nothing carried. Commit, track, start review round 2."
- `Hold for me` -- "Nothing more until you have looked."

**Option selected (verbatim):** "Accept, (3)(5) to review (Recommended)"

**Free-text notes (verbatim):** none

**Carried to review round 2.**
- 51-15 deviation (3): confirm the plant assertion can fail on its own.
- 51-15 deviation (5): the unnamed helpers.
- The function-level coupling from `tests/test_v61_closing_packet.py` to
  `tests/test_run_service_store_gates.py`.

**For 51-08.** It must re-measure T. 51-15 measured 176.37 s, which projects shard-3 to 3251.10 s.

## R51-41..R51-44, headers "R2 C1", "R2 C2", "R2 warns", "R2 info"

**The report.** Code review round 2, committed at 076a5029d4 (`51-REVIEW-R2.md`, IDs CR51R2-), found
2 Critical, 3 Warning and 7 Info. `51-REVIEW.md` was left unchanged. The orchestrator reproduced
the findings as follows:
- **CR51R2-C2, reproduced.** `git diff-tree --name-only -r 25d92e4717` printed 0 lines; with
  `-m --first-parent` it printed 28.
- **CR51R2-C1, confirmed from source only.** `namespace_attribute_problems` reads only
  `ast.Attribute`, and `namespace_subscript_call_problems` reads only subscripts. The reviewer's
  plants were not re-run. The four questions were asked in one `AskUserQuestion` call.

### R51-41, header "R2 C1"

**Question as asked:** Review round 2 (committed at 076a5029d4) found 2 Critical. CR51R2-C1: 51-12's C1 fix does not close the class. The attribute allowlist reads only `ast.Attribute` nodes and R5 reads only subscripts, so two attribute reads produce neither: a literal getattr(x, '__globals__'), and a class-pattern keyword (case object(__globals__=table)). The mapping is then read with .get, one of the 69 pinned names. The reviewer appended three plants that every store gate passes, and in an isolated namespace they returned the real os.system and os.remove. I confirmed from the rule source that both rules ignore those node kinds. I did not re-run the plants, to avoid another classifier stop. The store already uses one literal getattr, at run_service_store.py:178 (st_reparse_tag). SELFKEY still renders 'fixed' because it is bound to the 47 known plants. This is the eighth family across Phases 50-51. How should it be closed?

**Options offered, in order:**

- `Reviewer fix + syntax sweep (Recommended)` -- "Gap plan, additive and armed with in-memory legs. Every class-pattern keyword attr must be in the 69 names, and every literal getattr/hasattr key must be in a new pin STORE_GETATTR_NAMES = {'st_reparse_tag'}. Must-fail plants cover each attribute-read form without an Attribute node: getattr, hasattr, vars(), operator.attrgetter and the class pattern. The reach check gains them. Run in your manual mode, as with 51-12."
- `Reviewer fix only` -- "Only the class-pattern and literal-getattr rules, plus the pin and the three reviewer plants."
- `Render SELFKEY open` -- "No rule change now. SELFKEY renders as open, carried to the next milestone. This changes the existing SELFKEY assertions, and R51-39 ruled 'Bind by test', so it reverses that."
- `Hold for me` -- "Nothing more until you have read 51-REVIEW-R2.md."

**Option selected (verbatim):** "Reviewer fix + syntax sweep (Recommended)"

**Free-text notes (verbatim):** none

### R51-42, header "R2 C2"

**Question as asked:** CR51R2-C2: _commit_row (tests/v61_closing_gate.py:1740) lists a commit's files with `git diff-tree --name-only -r`, which prints nothing for a merge commit. I reproduced it on this repo's real merge 25d92e4717: 0 files, against 28 with --first-parent. So a merge after R can rewrite the ruled record, or revert it to the skeleton, and ruling_commit_problems returns []. The guard denies `git merge`, but not `git commit-tree` or your own merge. How should it be closed?

**Options offered, in order:**

- `First-parent + blob pin (Recommended)` -- "Additive: list merge files against the first parent (diff-tree -m --first-parent), and add an armed rule that the record's blob at HEAD equals its blob at R, whatever the chain. Must-fail plants are a simulated merge row and a HEAD blob that differs from R, each with an in-memory leg."
- `Blob pin only` -- "Only the HEAD-equals-R blob rule."
- `Refuse any merge after F` -- "Any commit with two parents after F is a problem."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "First-parent + blob pin (Recommended)"

**Free-text notes (verbatim):** none

### R51-43, header "R2 warns"

**Question as asked:** Review round 2's warnings: (W1) a new ruling-claim qualifier such as 'accepted by the developer' passes unseen, claim_binding is loose ('No Option selected yet' counts as a selection), and the packet's disclosure sentence overstates what the test checks. (W2) the skeleton-revert rule returns [] when F is unreadable (a swallowed FreezeCommitError), when F is absent, or when F has moved past the touch. (W3) three of SELFKEY's four sub-checks (commit subject, store clean, freeze facts) have no plant, so deleting any of them turns no test red. How should these be handled?

**Options offered, in order:**

- `Fix all three (Recommended)` -- "In the same gap plan. W1: any line matching RULING_CLAIM_RE must be bound or in the 16 pinned ids, selection means a quoted 'Option selected (verbatim)' line, and the disclosure is reworded to match. W2: unreadable or absent F becomes a problem once the record is ruled. W3: a must-fail plant for each sub-check. Additive only; any existing assertion change is a stop for you."
- `Fix W2 and W3; W1 disclosed` -- "Fix W2 and W3; for W1, reword only the disclosure sentence to say what the test checks."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "Fix all three (Recommended)"

**Free-text notes (verbatim):** none

### R51-44, header "R2 info"

**Question as asked:** Review round 2's Info findings: (I1) the unreachable `return problems` that 51-15's plan required to stay; (I2) R3d's unused parents argument; (I3) the duplicate skeleton comparison, which serves the disarmed path; (I4) a docstring and a test comment still say 'commits after R are not examined'; (I5) the 33 family plants are labelled with fam_ in the test but without it in the reach check and packet test; (I6) the committed B2 and B3 proofs exit 0 whatever they print, and T-51-107 and T-51-117 still cite $SP in the plan text; (I7) cached readers (used_form_lines, claim_bindings) do not see in-memory rebinding. What should happen with these?

**Options offered, in order:**

- `Fix I4, I6, I7; accept rest (Recommended)` -- "I4: an additive correction comment beside each stale line (no line removed). I6: append a self-check that exits nonzero unless the printed lines match, in new .py.txt files beside the committed ones, cited from the gap plan's threat rows. I7: the new tests clear the caches on rebinding. Accept I1, I2, I3 and I5 as recorded."
- `Accept all seven` -- "Record them; no change."
- `Fix all seven` -- "Everything, including I1 and I5. I1 means removing a line 51-15's plan required to keep, which is a forced change."

**Option selected (verbatim):** "Fix I4, I6, I7; accept rest (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** Gap plans follow, executed serially before 51-08:
- CR51R2-C1 per R51-41. 51-12's precedent applies: the developer switches the session out of
  auto mode for the plant-writing plan.
- CR51R2-C2 per R51-42.
- CR51R2-W1, W2 and W3 per R51-43.
- CR51R2-I4, I6 and I7 per R51-44.

CR51R2-I1, I2, I3 and I5 are accepted as recorded (R51-44). Code review round 3 follows the gap
plans.

## R51-45..R51-48, plan-check round 1 of gap plans 51-16..18 and the pre-dispatch questions

**The report.** Plan-check round 1 of 51-16..18, at 9c5d2cac67, returned 1 blocker, 6 warnings and
3 info. The threat rows are 15/13/15, every `mitigate` row names an existing or plan-created
check, and none cites `$SP`. The orchestrator measured merge 25d92e4717 independently:
- `git diff --name-only 25d92e4717^1 25d92e4717` gives 5 paths;
- `git diff-tree --no-commit-id --name-only -r -m --first-parent` gives 22 distinct paths;
- against `^2` the merge gives 21 paths.

The "28" in R51-42's question was 26 file lines plus 2 commit-id lines, as the question below
discloses. The four questions were asked in one `AskUserQuestion` call.

### R51-45, header "R2 plans"

**Question as asked:** The plan check of gap plans 51-16..18 found 1 blocker and 6 warnings. (B1) 51-18 Task 1 runs GREEN before it re-renders the packet, so GREEN must fail, the same class as the 51-14 stop. (W1) The optional SELFKEY question has no plan carrying it, and 51-17 refers to questions the other plans don't have. (W2) 51-17's simulated merge-row plant is refused by the existing rule whatever _commit_row does, so it proves nothing about the fix; the real merge 25d92e4717 is what bears the weight. (W3) record_ruled_in_history uses git log without --full-history, so history simplification could hide a merge-side ruled blob. (W4) 51-17's permitted paths say four anchors but its tasks name five. (W5) 51-18 Task 2's RED is simulated, not a failure of the named test. (W6) 51-18 Task 1's runs, about 100 s, are not backgrounded. How should the plans be revised?

**Options offered, in order:**

- `Fix all (Recommended)` -- "The planner revises the plan text. B1: write_packet() moves before GREEN. W1: your SELFKEY answer below is written into 51-16. W2: the simulated row is built through _commit_row with a rebound git reader. W3: add --full-history. W4: 'five anchors'. W5: a real failure of the named test. W6: run them in the background. Then a second plan-check round."
- `Fix B1 only` -- "Reorder 51-18; record W1-W6 as accepted."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "Fix all (Recommended)"

**Free-text notes (verbatim):** none

### R51-46, header "Merge files"

**Question as asked:** 51-17, header 'Merge files'. R51-42 said 'list merge files against the first parent (diff-tree -m --first-parent)', but on this git version (2.54) the two disagree. For merge 25d92e4717, the first parent alone gives 5 paths, while `diff-tree -m --first-parent` gives 22 distinct paths, which is both parents combined. A correction to my earlier question: the '28' I gave you was 26 file lines plus 2 commit-id lines, not a first-parent count. Which should 51-17 implement?

**Options offered, in order:**

- `First parent by its words (Recommended)` -- "A two-tree diff of the merge against its parent 1 (5 paths for 25d92e4717). The blob pin backs it either way."
- `The command as written` -- "The union over both parents (22 paths for 25d92e4717): wider, and it flags paths the merge only brought in from the side branch."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "First parent by its words (Recommended)"

**Free-text notes (verbatim):** none

### R51-47, header "Revert F"

**Question as asked:** 51-17, header 'Revert F'. R51-43's option for W2 named two cases: an unreadable F and an absent F become problems once the record is ruled. The question also named a third case, where F has moved past the commit that touched the record, and the option did not cover it. Should 51-17 close it?

**Options offered, in order:**

- `Close the third case too (Recommended)` -- "Once the record is ruled, an F read from after the touch is also a problem. One more armed check, with its own plant and in-memory leg."
- `Two cases as ruled` -- "Only the unreadable and absent cases. The third is recorded as a residual."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "Close the third case too (Recommended)"

**Free-text notes (verbatim):** none

### R51-48, header "SELFKEY"

**Question as asked:** SELFKEY binding. R51-39 bound SELFKEY's 'fixed' outcome to the 47 R51-27 plants. 51-16 adds 9 more plants from round 2, which its new rule refuses, but SELFKEY's test does not name them. The packet line 'fixed -- fixed in Phase 51 (51-01)' claims no wider binding. Should SELFKEY also be bound to the 9?

**Options offered, in order:**

- `Extend SELFKEY to the R2 plants (Recommended)` -- "51-16 adds an appended test so the SELFKEY outcome also requires the 9 round-2 plants to be refused through the new composite. The existing SELFKEY test is unchanged; the binding is wider, not altered."
- `Leave as R51-39 ruled` -- "No change. 51-16's SUMMARY records it as a residual."

**Option selected (verbatim):** "Extend SELFKEY to the R2 plants (Recommended)"

**Free-text notes (verbatim):** none

## R51-49..R51-50, plan-check round 2 of gap plans 51-16..18

**The report.** Plan-check round 2, at 6c1955d182, returned 1 blocker, 3 warnings and 2 info.

The blocker is that R51-48's question rested on a false premise. It said the 9 round-2 plants are
ones "its new rule refuses". The static measurement, which the checker reproduced, is different:
- the new rule refuses 5;
- reach51 refuses 2 more;
- 2 are refused only by the file and crash gates;
- so `_reach_r2_appended` refuses 7 of the 9.

The revised plan widened "the new composite" to `attribute_read_refusers`, which runs the rule,
reach51, crash and file predicates. That was an agent's choice, so the question was asked again with
the premise corrected. R51-49 states the binding that applies; R51-48's recorded selection stands as
asked. Both questions were asked in one `AskUserQuestion` call.

### R51-49, header "SELFKEY 2"

**Question as asked:** I need to correct R51-48's question. I told you the 9 round-2 plants are ones '51-16's new rule refuses', and that was wrong. Measured statically: the new rule refuses 5. The existing reach51 composite refuses 2 more (vars().get, attrgetter as an attribute). The last 2 (a getattr alias, and attrgetter imported from operator) are refused only by the existing file and crash-matrix gates. So the new composite _reach_r2_appended, which is what 'through the new composite' meant when I asked, refuses 7 of 9. The planner then widened 'composite' to a new check, attribute_read_refusers, that runs the rule, reach51, the crash gate and the file gate, so all 9 are covered. The plan checker says that is an agent's choice and that the question must come back to you. How should SELFKEY bind the 9?

**Options offered, in order:**

- `All 9 via the four-gate check (Recommended)` -- "SELFKEY's 'fixed' requires all 9 to be refused by attribute_read_refusers (the new rule plus reach51, crash and file gates), as the revised plan is written. Removing any of those gates' refusal turns the test red."
- `7 via the composite, 2 recorded` -- "SELFKEY binds the 7 that _reach_r2_appended refuses. The 2 held only by the file and crash gates are recorded as bound by those gates, not by SELFKEY."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "All 9 via the four-gate check (Recommended)"

**Free-text notes (verbatim):** none

### R51-50, header "R2c warns"

**Question as asked:** Plan-check round 2's warnings are plain plan-text fixes. (W1) 51-17's fake git reader returns str for rev-list, so _commit_row's .decode would raise AttributeError instead of failing an assertion; both fake answers become bytes. (W2) 51-16 Task 3's first command splits across a line break inside its backticks, so copied as written it prints 0 and stops the plan for no reason; it goes on one line. (W3) 51-16's objective still says all packet-test edits stay in 51-18, which Task 3 contradicts. Fix them?

**Options offered, in order:**

- `Fix all three (Recommended)` -- "The planner makes the three text edits, and I run a short third check round on the changed lines only."
- `Fix, no re-check` -- "Make the three edits and dispatch without another check round."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "Fix all three (Recommended)"

**Free-text notes (verbatim):** none

## R51-51..R51-53, 51-16's deviations, the auto-mode notice and two residuals

**The report.** Gap plan 51-16 committed 3def60c227, 2693b17c2d and cc59134546. The orchestrator
re-ran the following independently at cc59134546:
- `git diff --numstat 3874638a6c HEAD` shows 0 removed in all five files;
- `src`, `scripts`, `tests/v61_closing_packet.py` and the packet are unchanged (exit 0);
- packet sha256 7852f4ed...7099, 3723 lines, `render_packet()` equal True;
- `51-16-BLOCK-CHECK.py.txt` prints BLOCK-MATCH 3/3, SWEEP-MATCH 6/6, PROBLEMS 0, exit 0;
- `51-REACH-CHECK.py.txt` prints PROBLEMS 0 plain and with `--attribute-reads`;
- the store-gate file plus the line-length test gave 129 passed in 68.13s;
- `tests/test_v61_closing_packet.py` gave 30 passed in 333.31s (the executor measured 325.10s;
  R51-40 recorded 176.37s);
- S7 holds, SC4 exit 0, porcelain 269 (N0 plus the uncommitted SUMMARY).
The three questions were asked in one `AskUserQuestion` call.

### R51-51, header "51-16 devs"

**Question as asked:** 51-16 is done and I re-checked it myself. I ran the packet test file again: 30 passed in 333 s, against the executor's 325 s and the 176 s recorded in R51-40. The executor reported 7 deviations: (1) helpers and constants the plan doesn't name: _r2_appended_text, _R2_GLOBALS, _R2_SYSTEM, _R2_REMOVE, _R2_IMPORT; (2) `from pathlib import Path` is a module-level import in the appended block of the packet test file, not inside the function, because ruff F821 fired on the annotations otherwise; nothing above line 1611 was edited; (3) a section-sign character in a draft comment was replaced before commit, so the committed files are ASCII only; (4) two RUF100 lint findings that were already in the reach check at P0 were left alone; (5) the set-equality assertion comes before the non-empty one, so RED fails on the set assertion; (6) the auto-mode notice, asked separately below; (7) the plan's blocks were first folded in a scratch script, but the committed binding is 51-16-BLOCK-CHECK.py.txt. How should the deviations be handled?

**Options offered, in order:**

- `Accept all, 6 separately (Recommended)` -- "Record deviations 1-5 and 7 as accepted. Deviation 6 takes your answer to the next question. The 149 s slowdown goes to 51-08, which re-measures the time."
- `Accept, slowdown to review` -- "As above, and review round 3 also examines why the packet test file nearly doubled in time."
- `Hold for me` -- "Nothing more until you have read 51-16-SUMMARY.md."

**Option selected (verbatim):** "Accept all, 6 separately (Recommended)"

**Free-text notes (verbatim):** none

### R51-52, header "Mode note"

**Question as asked:** Deviation 6. You said manual mode for 51-16. After the executor's Task 3 commit, its session got a notice that auto mode was active, and my context shows it too. The executor says every plant-writing step was committed before the notice, and only the post-commit test runs happened after it. Its commits are 3def60c227, 2693b17c2d and cc59134546. How should this be recorded?

**Options offered, in order:**

- `Recorded, no effect (Recommended)` -- "Record it verbatim in the ruling: the plant text was committed before the notice, and the later runs only read the committed files. Nothing is redone."
- `Redo the post-commit runs` -- "I re-run the post-commit verifications again now, after you confirm the mode."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "Recorded, no effect (Recommended)"

**Free-text notes (verbatim):** none

### R51-53, header "Residuals"

**Question as asked:** The executor named two residuals that 51-16's rule does not close: (a) positional class patterns such as `case K(x)`, and (b) a getattr reached under another name (an alias), which is held only by record_mutation_problems and the crash matrix, not by the new rule. Where should they go?

**Options offered, in order:**

- `Carry to review round 3 (Recommended)` -- "Review round 3 examines both, and a gap plan follows only if it finds a reachable escape."
- `Gap plan now` -- "Write a 51-19 gap plan that closes both before 51-17, in manual mode."
- `Accept as residuals` -- "Record both, with no further check."

**Option selected (verbatim):** "Carry to review round 3 (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** 51-16 deviations 1-5 and 7 are accepted (R51-51). Deviation 6 is recorded with
no effect (R51-52). The packet test file's time of 333.31s goes to 51-08's re-measurement. Review
round 3 carries the positional class pattern and the aliased getattr (R51-53). 51-17 follows.

## R51-54..R51-55, 51-17's interruption stop and its deviations

**The report.** 51-17's executor stopped partway through Task 2. Its output stream was cut off,
and its brief's hard rule 10 makes any interruption a stop. Task 1 was committed at 79e919910a.
The orchestrator checked the tree read-only before asking: the gate module sha256 was
f53f8d21...4956 (the RED stub), the gate test file sha256 7abd0bbd...616e, and the scratch backup
sha256 2b8b7848...35d7, which only adds lines against HEAD. Porcelain was 270, with no pytest
running. R51-54 was asked alone. After the resume, the executor committed 6d3dd632da. The
orchestrator re-ran the following independently at 6d3dd632da:
- `git diff --numstat e9b78be7b4 HEAD` shows 0 removed except the packet, which shows 101 101;
- `src`, `scripts`, the packet renderer and test files and the store-gate file are unchanged
  (exit 0);
- packet sha256 8a28d041...4c0f, 3723 lines, `render_packet()` equal True;
- `51-ITEMS-CHECK.py.txt` prints PROBLEMS 0 in three modes;
- the B2 check prints both lines unchanged;
- the gate file plus the line-length test gave 45 passed in 42.02s;
- `tests/test_v61_closing_packet.py` gave 30 passed in 357.10s (the executor measured 367.88s);
- SC4 exit 0 and porcelain 269.
R51-55 was asked alone.

### R51-54, header "51-17 stop"

**Question as asked:** 51-17 stopped partway through. Its output stream was cut off mid-Task 2, which is a harness interruption, not a denial, and the hard rule I gave it says to stop on any interruption. Task 1 is committed at 79e919910a and covers the first-parent merge files and the HEAD-equals-R blob pin. I checked that commit: no line removed, the packet shows exactly 101 lines changed, and the gate file had 36 passed. Task 2 is left uncommitted in the tree, and I confirmed its fingerprints (sha256): the gate module is in its RED stub state (21 lines added, 0 removed), the gate test file has the full Task 2 edits (53 added, 0 removed), and the implemented module is saved in the scratchpad as p51-17-gate-t2-impl.bak (adds lines only, removes none against HEAD). No pytest is running; porcelain is 270. How should it continue?

**Options offered, in order:**

- `Resume the same executor (Recommended)` -- "I message the stopped executor with its own resume steps: restore the implemented module from the backup and compare sha256, then GREEN, the whole gate file (37 passed), the B2 proof, the re-render (101/101), lint, the ledger, the commit, and the post-commit checks. Same hard rules, including stop on any denial."
- `Fresh executor for Task 2` -- "A new executor redoes Task 2 from the committed Task 1. Before it starts, I hand-revert the two uncommitted files to HEAD by re-writing the HEAD bytes."
- `Hold for me` -- "Nothing changes until you have looked at the tree."

**Option selected (verbatim):** "Resume the same executor (Recommended)"

**Free-text notes (verbatim):** none

### R51-55, header "51-17 devs"

**Question as asked:** 51-17 is done (79e919910a, 6d3dd632da), and I re-checked it myself: no line removed except the 101 packet lines, packet 8a28d041 at 3723 lines and equal to a fresh render, items check PROBLEMS 0 in all three modes, B2 proof unchanged, gate file plus the line-length test 45 passed, packet file 30 passed in 357 s (the executor measured 368 s). The executor reported 12 deviations: (1) the blob-pin test's first RED failure was on its pure plant, not the git leg the plan names; (2) in Task 2 it wrote the implementation first, backed it up, then hand-edited back to a stub for RED; (3) extra assertions the plan doesn't name (pin disarmed gives [], and separate parents/files assertions); (4) the I4 comment was shortened to 100 columns; (5) the Task 1 packet re-render (a git-reading script, not pytest) ran while a background gate-file pytest was running; (6, 7, 8) the interruption stop, no SUMMARY at the stop, and the resume you ruled, with the restored module's sha256 confirmed; (9) the line-length test ran both before and after the commit; (10) packet file time 368 s; (11) a piped tail exit code was printed, but the result was read from the PROBLEMS line; (12) the ledger records the resume without quoting ruling text. How should these be handled?

**Options offered, in order:**

- `Accept all twelve (Recommended)` -- "Record all 12 as accepted. The packet-file time (176 s, then 333 s, now 357-368 s) goes to 51-08, which re-measures T and projects it against the 3600 s ceiling."
- `Accept, (2)(5) to review` -- "Accept all; review round 3 also examines the stub-after-implementation RED (2) and the overlapping git read (5)."
- `Hold for me` -- "Nothing more until you have read 51-17-SUMMARY.md."

**Option selected (verbatim):** "Accept all twelve (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** 51-17 was resumed by the same executor (R51-54), and all 12 deviations are
accepted (R51-55). The packet-file time goes to 51-08's re-measurement. 51-18 follows.

## R51-56, 51-18's stop on a timing figure

**The report.** 51-18's executor stopped during Task 1's opening checks, before its first edit,
because one pre-registered figure did not reproduce. The plan says `selfkey_outcome_problems()`
takes 3.37 s per call. Measured at P0 00adfe14b7, it took 9.39 s cold and 8.83, 6.70 and 6.89 s
warm; its result `[]` did reproduce. Every other pre-registered figure reproduced. The
orchestrator confirmed read-only that HEAD is 00adfe14b7, porcelain is 268, the two packet
module files are unchanged and no pytest is running. Asked alone.

### R51-56, header "51-18 timing"

**Question as asked:** 51-18 stopped before its first edit, on a timing figure; nothing was edited or committed. I confirmed HEAD is 00adfe14b7, porcelain 268, no pytest running. Its plan pre-registered that selfkey_outcome_problems() returns [] and takes 3.37 s per call. The [] reproduces, and every other pre-registered figure reproduced (claim split 19/10/16, the plants, CR49-W1, freeze facts, commits, cache_clear). The time did not: 9.39 s cold, then 8.83, 6.70 and 6.89 s warm. My brief accepted only the whole-file timing (180 s planned, 357 s now) as a known exception, so it stopped. That is the same rough doubling, which points at a machine-wide or git-read slowdown rather than a plan defect. Task 2's new test calls it once per leg, so it adds time to the packet file and to shard 3. How should this go?

**Options offered, in order:**

- `Accept, resume same executor (Recommended)` -- "The 3.37 s figure joins the 180 s one as an accepted timing exception, results unchanged. The same executor starts Task 1 from P0 under the same hard rules. 51-08 re-measures T and the shard-3 time against the ceiling, so a real budget breach is still caught there."
- `Accept, but investigate first` -- "Before resuming, I measure read-only where the time goes (git reads against the in-process work) and report it to you, then resume."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "Accept, resume same executor (Recommended)"

**Free-text notes (verbatim):** none

## R51-57..R51-58, 51-18's stall and deviations (agent picks under the unattended instruction)

**Standing instruction (developer, verbatim):** "keep going unattended", given after R51-56.

The orchestrator takes this to mean that, until the next stop only the developer can clear, the
orchestrator picks the `(Recommended)` option it would otherwise have asked about. Each such pick is
recorded below as the orchestrator's own pick. None of them is a developer selection, and neither
section carries a selection line. The instruction does not cover:
- any unauthorized removal, and any denial;
- the `.pytest-temp` cleanup decision before 51-09;
- the developer's EMS `!` records (51-09, 51-10);
- the blocking checkpoint 51-11.

**The report.** 51-18 committed 3af2f435ea, 8971e318de and c4ba88f759. The orchestrator re-ran
the following independently at c4ba88f759:
- `git diff --numstat a570d29e06 HEAD` shows 0 removed except `tests/v61_closing_packet.py`, whose
  3 removed lines are exactly the authorized disclosure lines (R51-43), and the packet (1 1);
- `src`, `scripts`, the gate files and the store-gate file are unchanged (exit 0);
- packet sha256 88ece0a5...cbef6, `render_packet()` equal True;
- `51-ITEMS-CHECK.py.txt` prints PROBLEMS 0 in three modes;
- `51-18-B2-SELFCHECK.py.txt` exits 0;
- `51-18-B3-SELFCHECK.py.txt` prints three ok lines and SELF-CHECK OK, exit 0;
- `tests/test_v61_closing_packet.py` plus the line-length test gave 41 passed in 205.30s (33 + 8);
- SC4 exit 0 and porcelain 269.

The executor's three whole-packet-file runs took 391.16s, 1661.64s and 440.65s. The orchestrator's
run took 205.30s including the 8 line-length tests. The time varies with machine load; 51-08
re-measures T.

### R51-57, header "51-18 stall"

**Agent pick (not a developer selection):** resume the same executor at Task 3, following the
precedent of R51-54. The stream watchdog stopped the executor during Task 3, after Tasks 1 and 2
were committed (3af2f435ea, 8971e318de). The two self-check files were then untracked drafts,
porcelain was 270 and no pytest was running. The executor confirmed the drafts and finished
Task 3.

### R51-58, header "51-18 devs"

**Agent pick (not a developer selection):** accept all 14 deviations the executor numbered in
its report (51-18-SUMMARY.md), in the form of R51-55's recommended option. They cover:
- the read-only measurement scripts and the R51-56 stop (1, 2);
- the scratch write driver (3);
- the extra cache clears and assertions (4);
- the B2 draft moved out and back (5);
- the ledger numstat wording (6);
- the Task 2 RED run outside pytest (7);
- the 1661.64s run (8);
- the self-check details (9);
- the stall (10);
- the P0 used for the quiet diff (11);
- the extra runs (12);
- an empty-stdin interpreter call (13);
- an ASCII replacement in the SUMMARY (14).

The executor's residual is carried to review round 3: the `named` binding accepts any R44-R51
ruling id whose block holds a selection line, whether or not that ruling relates to the claim.

## R51-59..R51-60, code review round 3 dispositions

**The report.** Code review round 3 was committed at 305563c9bc (`51-REVIEW-R3.md`, IDs CR51R3-).
It found 0 Critical, 7 Warning and 5 Info. `51-REVIEW.md` and `51-REVIEW-R2.md` are unchanged.
The reviewer's three scoped test files gave 191 passed in 257.62s.

The orchestrator confirmed CR51R3-W6 from source. `tests/test_v61_closing_gate.py:1355` asserts
`g.record_ruled_in_history() is False` against the real history, and `record_ruled_in_history`
(`tests/v61_closing_gate.py`) walks `git log --full-history` of the record.

One process deviation by the reviewer is recorded. The guard hook refused its first output file
name because the name contained "pytest". The reviewer renamed the file to `p51-r3-suite.txt` and
ran the same command. Its brief said to stop on a denial.

W6 asks for an assertion change, which is outside the unattended instruction, so both questions
went to the developer in one `AskUserQuestion` call.

### R51-59, header "R3 warns"

**Question as asked:** Code review round 3 (committed at 305563c9bc) found 0 Critical, so the bar is met, plus 7 Warnings. One Warning is outside what you delegated to me. CR51R3-W6: test_a_reverted_record_with_an_unread_f_is_refused (tests/test_v61_closing_gate.py:1355) asserts record_ruled_in_history() is False against the real git history. Once your 51-11 ruling is committed, that turns True and the test goes red; I confirmed this from the source. Fixing it means changing an existing assertion, which only you can authorize. The other six: (W1) a positional class pattern with a metaclass escapes every gate function, and only the store's 'no MatchClass' assertion holds it, with no plant or leg; (W2) the starred-argument getattr clause has no plant or leg; (W3) a plant's text can be weakened and the suite stays green, because only 51-16-BLOCK-CHECK.py.txt binds it and no test runs that check; (W4) two rows, CR50R3-W1 and I3, bind 'named' to unrelated rulings R50-26 and R50-21, so the disclosure under-counts by 2; (W5) a MALFORMED record in history is not counted as ruled, so a revert with an unreadable, absent or past-the-touch F gives []; (W7) the claim sweep only selects claims that mention the developer, so text like 'accepted under R51-41' is unchecked. The reviewer found no reachable escape in the real store. How should these be handled?

**Options offered, in order:**

- `Fix all in gap plan 51-19 (Recommended)` -- "One gap plan. Fixes are additive: plants and in-memory legs for W1 and W2, a test that runs the block check (W3), W4's two rows pinned as unbound with the disclosure count corrected, MALFORMED counted as ruled (W5), and a wider claim sweep (W7). For W6, this authorizes changing that one assertion by name so the test rebinds the history reader in memory and no longer reads the real history. Plan-check, then review round 4."
- `Fix W6 only, disclose rest` -- "Change only the W6 assertion as above. Carry W1-W5 and W7 to the 51-11 packet as open warnings."
- `Hold for me` -- "Nothing more until you have read 51-REVIEW-R3.md."

**Option selected (verbatim):** "Fix all in gap plan 51-19 (Recommended)"

**Free-text notes (verbatim):** none

### R51-60, header "R3 info"

**Question as asked:** Round 3's Info findings: (I1) SELFKEY stays green when R3d is disarmed, but R3d's own test holds it, as R51-39 ruled; (I2) the freeze-fact sub-check is skipped if the recorded facts are removed, a window that runs from 51-08 to 51-09; (I3) the strict 'selection' accepts a 'Hold for me' selection, and :1492 still uses a substring test; (I4) the self-check --control only exercises a first-line mismatch, and the two self-checks are near-duplicates; (I5) a stale docstring at v61_closing_gate.py:1853, the same class as CR51R2-I4. What should happen with these?

**Options offered, in order:**

- `Fix I3, I5; accept rest (Recommended)` -- "In the same gap plan: I3 makes a 'Hold for me' selection a non-selection and the check line-anchored; I5 adds a correction comment, removing no line. I1, I2 and I4 are accepted as recorded."
- `Accept all five` -- "Record them; no change."
- `Fix all five` -- "Including a SELFKEY leg for R3d (I1), a freeze-facts-present check (I2) and a wider --control (I4)."

**Option selected (verbatim):** "Fix I3, I5; accept rest (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** Gap plan 51-19 covers:
- CR51R3-W1..W7, per R51-59; the one authorized assertion change is the W6 assertion at
  `tests/test_v61_closing_gate.py:1355`;
- CR51R3-I3 and I5, per R51-60.

CR51R3-I1, I2 and I4 are accepted as recorded. Plan-check comes next, then execution, then code
review round 4, all before 51-08.

## R51-61..R51-64, gap plan 51-19's questions before plan-check

**The report.** Gap plan 51-19 was committed at 7930c6c87d. Its section "Before this plan starts"
raised five questions. The orchestrator read the W6 control lines at
`tests/test_v61_closing_gate.py:1370-1395` and confirmed that they build the control from
RECORD_COMMIT and the real chain. Q5 of the plan is notes only and was not asked. The four
questions were asked in one `AskUserQuestion` call.

### R51-61, header "W6 scope"

**Question as asked:** Gap plan 51-19, committed at 7930c6c87d, is written. Its planner measured that your W6 authorization does not go far enough. R51-59 authorized changing one assertion, line 1355 of tests/test_v61_closing_gate.py. But the same test's control legs (the control list at lines 1370-1372, asserted at 1383, 1389 and 1395) also read the real commit chain. The planner rehearsed this in memory with a fake ruling commit after HEAD: with only 1355 changed, the test still goes red once your 51-11 ruling is committed, now at line 1383. Should the authorization extend?

**Options offered, in order:**

- `Extend to the control legs (Recommended)` -- "Also authorize changing the control lines 1370-1372 and the assertions at 1383, 1389 and 1395 by name, so the whole test reads a simulated chain in memory and not the real history. Each old and new line is quoted in the plan, and the plan-check confirms the test stays green with a simulated ruling commit after HEAD."
- `Line 1355 only, carry it` -- "As ruled. The test is known to go red at 51-11; carry it to 51-11's packet as a known failure to fix after the ruling."
- `Hold for me` -- "Nothing more until you decide."

**Option selected (verbatim):** "Extend to the control legs (Recommended)"

**Free-text notes (verbatim):** none

### R51-62, header "W4 form"

**Question as asked:** 51-19, W4 (two claim rows bound to unrelated rulings). Option (a): a new appended pin, UNRELATED_RULING_CLAIMS, plus a 'related' binding check that asserts 18 unbound. No existing line or packet line changes, and the disclosure sentence carries no count. Option (b): edit UNBOUND_RULING_CLAIMS itself and change three existing assertions (named 10 to 8, unbound 16 to 18, and the 19/10/16 split). Changing named from 10 to 8 is not something R51-59's wording named. Which?

**Options offered, in order:**

- `New appended pin (Recommended)` -- "Option (a): additive only, within the ruling's words."
- `Edit the existing pin` -- "Option (b): authorizes the three assertion changes and the constant edit by name."

**Option selected (verbatim):** "New appended pin (Recommended)"

**Free-text notes (verbatim):** none

### R51-63, header "W7 exempt"

**Question as asked:** 51-19, W7 (wider claim sweep). Taken literally, the reviewer's wider rule also selects the 20 rows whose qualifier reads 'orchestrator pick, not a developer ruling'. None of those is bound, so they would need 20 new pins that R51-59 does not name. The plan instead exempts that one exact qualifier from the sweep. Note it is a qualifier that disclaims a ruling. Accept?

**Options offered, in order:**

- `Exempt that exact qualifier (Recommended)` -- "The sweep skips only the exact ORCHESTRATOR_PICK text; any other wording is still swept. The exemption is pinned by a test."
- `Pin the 20 rows` -- "No exemption; add the 20 ids to a new appended pin."

**Option selected (verbatim):** "Exempt that exact qualifier (Recommended)"

**Free-text notes (verbatim):** none

### R51-64, header "Mode"

**Question as asked:** 51-19's Task 1 writes escape-shaped plant strings again (the W1 positional class pattern and the W2 starred getattr), the same kind as 51-12 and 51-16, which you ran in manual mode. Stop-on-denial applies either way. How do you want it run?

**Options offered, in order:**

- `I'll switch to manual (Recommended)` -- "I run the plan check first. Before dispatching the executor I tell you, you switch to manual mode, and you switch back when it is done."
- `Run in auto mode` -- "Dispatch as is; any classifier denial is a stop that comes back to you."

**Option selected (verbatim):** "I'll switch to manual (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** The planner revises 51-19 for R51-61. The changed lines become:
- `tests/test_v61_closing_gate.py` line 1355;
- the control lines 1370-1372;
- the assertions at 1383, 1389 and 1395.

Each is quoted old and new, with an in-memory rehearsal over a simulated ruling commit after HEAD.
R51-62 and R51-63 confirm option (a) as written. Plan-check follows. Before the executor is
dispatched, the orchestrator tells the developer to switch to manual mode (R51-64).

## R51-65, plan-check round 1 of gap plan 51-19 (agent pick under the unattended instruction)

**The report.** Plan-check round 1 ran at 2abed77f36 and returned 2 blockers, 6 warnings and 5 info
items. It audited all 21 threat rows (19 mitigate, 2 accept), and none cites a scratchpad path. The
four authorized old lines (1355, 1383, 1389, 1395) match HEAD byte for byte.

The blockers:
- **B1:** the W6 rehearsal as specified fails at P0 1397. Under its SIM,
  `committed_ruling_problems()` gives "record: ruled, but no freeze commit F is read from the
  committed records", because neither freeze record exists at HEAD.
- **B2:** the plan built a digest pin, not "a test that runs the block check", which R51-59's
  selected option names.

The checker's process deviation: it wrote its probes with Bash heredocs, and one count command
wrote a stray `/tmp/null_sel` outside the scratchpad, which it deleted at once. Nothing was written
in the repository.

**Agent pick (not a developer selection), under "keep going unattended":** revise within
R51-59..R51-64, with no new authorization.
- **B1:** the rehearsal's SIM becomes a full, valid ruled chain after HEAD, entirely in memory,
  and the whole test passes under it, 1397 included. If 1397 cannot pass under a valid chain, the
  planner stops; changing 1397 needs a developer ruling.
- **B2:** a test loads `51-16-BLOCK-CHECK.py.txt` (SourceFileLoader, no bytecode) and asserts its
  result, in addition to the digest pin.
- **W1-W6:** fixed as the checker states them. These are commands on one line, Task 2 ordered as
  implement, lint, write_packet, GREEN, the wait-for-summary rule, the W2 input named, the I5 tag
  on one line, and the stale selection-line count dropped.
- **I2-I4:** fixed. I1 is kept as disclosed.

Plan-check round 2 follows the revision.

## R51-66, 51-19's deviations (agent pick under the unattended instruction)

**The report.** 51-19 ran in manual mode (R51-64) and committed 4e9803e2ef, 3a7fbef7a2 and
8ae0453853, with no stop and no denial. The orchestrator re-ran the following independently at
8ae0453853:
- `git diff --numstat b51468ad83 HEAD` removes lines only in `tests/test_v61_closing_gate.py` (4,
  exactly the four lines R51-59 and R51-61 authorized: 1355, 1383, 1389, 1395) and the packet
  (101/101, every changed line moves the gate blob citation from `1adc060f17` to `8ea9841b26`);
- `src`, `scripts` and `tests/v61_closing_packet.py` are unchanged (exit 0);
- packet sha256 dd17b1a3...64b15, `render_packet()` equal True;
- `51-19-W6-REHEARSAL.py.txt` prints 4 HEAD passed lines, `SIM freeze f1f1f1f1f1 committed []
  ruled True`, 4 SIM passed lines and `REHEARSAL OK`, exit 0;
- `51-ITEMS-CHECK.py.txt` prints PROBLEMS 0 in three modes; the B2 and B3 self-checks print
  SELF-CHECK OK; `51-16-BLOCK-CHECK.py.txt` prints BLOCK-MATCH 3/3, SWEEP-MATCH 6/6, PROBLEMS 0;
- the store-gate, gate and line-length files gave 171 passed in 45.92s (125 + 38 + 8), and
  `tests/test_v61_closing_packet.py` gave 35 passed in 246.12s;
- SC4 exit 0, CLAUDE.md sha256 0555b210...a3ee2, porcelain 269.

**Agent pick (not a developer selection), under "keep going unattended":** accept all seven
deviations the executor numbered in its report (51-19-SUMMARY.md), in the form of R51-55's
recommended option:
1. the W5 clause sits between P0 2010 and 2011, not 2014/2015, because ruff gave SIM103 at the
   planned position and inlining would have removed a line; its text is verbatim;
2. one acceptance grep prints 2, not 1; the second match is the closing assertion of the W5 test
   that Task 2(e) itself specifies;
3. Task 1's post-commit checks ran after Task 2's, so shard-6 margin 8 was never measured (7 after
   Task 2, as planned); a piped reach pass was re-run unpiped for its exit codes;
4. three helper names not in the plan's provides list (`WEAKENED_PLANT_SOURCE`,
   `_weakened_attribute_read_plants`, `_binding_counts`);
5. an extra W1 assertion of a registered figure;
6. the rehearsal script tidied for ruff (BLE001, SIM102) before its first run;
7. an extra scratch control reproducing the planner's failure at line 1355.

None removes a line or changes an assertion beyond the authorized four. The executor measured
T = 222.19 s for the packet file; 51-08 re-measures T.

## R51-67, code review round 4 dispositions (agent pick under the unattended instruction)

**The report.** Code review round 4 (`51-REVIEW-R4.md`, IDs CR51R4-, base b51468ad83, head
8ae0453853) found 0 Critical, 2 Warning and 6 Info. The 0-Critical bar is met. `51-REVIEW.md`,
`51-REVIEW-R2.md` and `51-REVIEW-R3.md` are unchanged. The reviewer's three scoped test files gave
198 passed in 298.52s. It reports R3 W1, W2, W4, W6 and I5 closed, W3 closed for the nine
attribute-read plants, and W5 closed but over-broad (CR51R4-W1). W7 and I3 are partly closed, as
ruled.

The orchestrator confirmed both warnings from source:
- **CR51R4-W1:** `record_touched_in_history` (`tests/v61_closing_gate.py`) compares each history
  blob with today's `render_checkpoint_skeleton()`. A skeleton committed before a later change to
  its rendering (or a CRLF copy) counts as ruled. That fails closed, but nothing in this repository
  can clear it before the ruling commit.
- **CR51R4-W2:** `_ruling_blocks` (`tests/test_v61_closing_packet.py`) opens a block at any `## `
  or `### ` line holding the id as a word. So a range heading such as `## R51-59..R51-60` is read
  as each endpoint's own block. That fails open for a claim row citing a Phase 51 ruling. It is not
  reachable at HEAD.

The reviewer's process deviations are recorded: a scratch launch that failed at start-up before
any test ran, and `-p no:cacheprovider` on its runs, a flag the dispatch did not name. There was
no denial.

**Agent pick (not a developer selection), under "keep going unattended":** fix CR51R4-W1, W2 and
I3 in gap plan 51-20, additively. No existing line is removed and no assertion changes. Any change
of that kind stops and goes to the developer.
- **W1:** a skeleton that differs from today's rendering is no longer counted as ruled when it is
  a recorded accepted skeleton form. The fix comes with an armed flag, a plant and an in-memory
  leg.
- **W2:** a ruling block opens only at a heading that names the id as its own ruling, not as one
  end of a range. The fix comes with a flag, a plant and a leg.
- **I3:** a correction comment for the stale docstring, removing no line.

CR51R4-I1, I2, I4, I5 and I6 are accepted as recorded and carried to the 51-11 packet. Plan-check,
execution and code review round 5 follow, all before 51-08.

## R51-68..R51-69, plan-check round 1 of gap plan 51-20

**The report.** Plan-check round 1 ran at a240b2f79a. It found no blocker, 2 warnings and 4 info
items. Its audit of the last threat block found 18 rows (16 mitigate, 2 accept), 0 real problems
and no scratchpad path. Its P0 anchors match HEAD byte for byte. It reproduced the record history
(4863889d0d, blob 78ce3f1d16, 10811 bytes), the packet sha256 dd17b1a3...64b15, 101 citations of
8ea9841b26 and N0 268.

The checker stopped early on a guard denial. Its in-memory W2 probe,
`./.venv/Scripts/python.exe -B -c '...import pytest...'`, was refused by guard.py ("Use
./.venv/Scripts/python.exe -m pytest, never bare pytest"), because the guard matches the substring
in the `-c` text. Nothing ran after the denial. Its session had no Write tool, so it wrote no probe
file.

The following figures were hand-traced from source but not re-measured:
- the 19/8/18 split, armed and disarmed;
- the W2 opening and plant tables;
- the W1 readings;
- shard margins 5/364;
- the CLAUDE.md sha.

The denial is outside the unattended instruction, so it was asked alone.

### R51-68, header "51-20 denial"

**Question as asked:** Plan-check round 1 of gap plan 51-20 (committed at a240b2f79a) stopped on a guard denial. It found no blockers and 2 warnings. Its probe `./.venv/Scripts/python.exe -B -c '...import pytest...'` was refused by guard.py ('Use ./.venv/Scripts/python.exe -m pytest, never bare pytest'), because the guard matches the word 'pytest' inside the -c text. The checker stopped there, as its brief required, so several pre-registered figures were never re-measured: the 19/8/18 split armed and disarmed, the W2 opening and plant tables, the W1 readings, shard margins 5/364, and the CLAUDE.md sha. It hand-traced all of them from source and found them consistent. The plan itself never runs an inline -c containing 'pytest'. How should the missing re-measurement be done?

**Options offered, in order:**

- `Probe from a file (Recommended)` -- "Plan-check round 2 (after the W-1 revision) re-measures those figures from a probe script file in the scratchpad that imports pytest. That's the same shape the plan's own render and rehearsal scripts use, and the guard allows it. No inline -c with 'pytest'. If any further denial occurs it stops again and comes back to you."
- `Accept hand-trace` -- "Treat the checker's hand-trace from source as enough; the executor reproduces the figures at its opening checks and stops if any differ."
- `Hold for me` -- "Nothing more until you look."

**Option selected (verbatim):** "Probe from a file (Recommended)"

**Free-text notes (verbatim):** none

### R51-69, header "51-20 check 1"

**Agent pick (not a developer selection), under "keep going unattended":** the planner revises
51-20 within R51-67, with no new authorization:
- **W-1:** the rehearsal gains a leg that serves the real `51-RULINGS-EXECUTE.md` blob with an
  appended section in memory. The section holds a new range heading and a heading that mentions
  R51-59. Under that leg the W2 test stays green and the 19/8/18 split is unchanged. T-51-216 is
  reworded to say what each leg covers.
- **W-2:** Task 2's size is accepted on the 51-19 precedent.
- **I-3:** the floor probe path is named in both tasks.
- **I-4:** Task 1 gains the ledger-label grep.
- **I-1 and I-2:** accepted as recorded.

The gsd-plan-checker agent has no Write tool, so plan-check round 2 runs as a general-purpose
agent with the plan-checker's brief. It writes its probe file with the Write tool (R51-68).

## R51-70, plan-check round 2 of gap plan 51-20

**The report.** Plan-check round 2 ran at 17d099f479 as a general-purpose agent with the
plan-checker's brief (R51-69). It confirmed that the revision does exactly what R51-69 names. It
judged the line-378 leg still load-bearing; a removed clause turns the leg red through the armed
assertions. It found no blocker and no warning, plus info items:
- a remote sort-order edge case for the line-378 prefix;
- two post-commit steps that name a `.py.txt` script without the interpreter prefix;
- the line-length test named without the inline netblock flag (T-51-219 carries the full command).

Its threat audit found 18 rows (16 mitigate, 2 accept), PROBLEMS 0 and no scratchpad path. It
reproduced the CLAUDE.md sha256, the shard margins (6: 7, 3: 365, giving 5/364 after the plan),
the record history and blob, the packet sha256 and its 101 citations, the file sizes and N0 268.

It stopped on a second guard denial. A read-only audit grep of the plan text,
`grep -nE "(^|[^/.a-z_])python( |\b)"`, was refused by guard.py ("never bare python (T-1-28)"),
because the word sits inside the regex. Nothing ran, and it did not retry. Its R51-68 probe file
(`p51-20-chk2-probe.py`) was launched before the denial. The orchestrator read the probe's output.
Every printed figure matches the plan:
- the 19/8/18 split, armed and disarmed;
- the W2 opening and plant tables;
- the W1 readings and the empty-pin RED reading;
- the three new tests pass at HEAD and under the SIM;
- the W2 and W1 legs fail without the fix;
- RULED passes;
- the GROWN line is exactly as pre-registered;
- 51-19's rehearsal tests pass with the clause in memory, and state is restored.

### R51-70, header "51-20 deny 2"

**Question as asked:** Plan-check round 2 of 51-20 (plan at 17d099f479) also stopped on a guard denial, a different false positive this time. This was a read-only audit grep of the plan text, grep -nE "(^|[^/.a-z_])python( |\b)" 51-20-PLAN.md, searching for bare-python mentions. guard.py denied it with 'never bare python (T-1-28)' because the word sits inside the regex; nothing ran. The checker stopped without retrying. Before the stop it had launched its R51-68 probe file, which I've read: every figure it has printed so far matches the plan (19/8/18 split armed and disarmed, W2 opening and plant tables, W1 readings, pin RED, all three new tests pass at HEAD and under the SIM, the W2/W1 legs fail when the fix is removed). Its RULED and GROWN legs are still running. The threat audit is 18 rows, PROBLEMS 0, and there are no blockers or warnings. How should this go?

**Options offered, in order:**

- `Finish from the probe (Recommended)` -- "I wait for the probe to finish and check its RULED and GROWN lines against the plan myself. If they match, the plan-check counts as complete (the bare-python audit is covered by the checker reading the plan line by line). Then I dispatch the 51-20 executor, which stops on any denial. If any figure mismatches I come back to you."
- `Re-run the audit another way` -- "Plan-check round 3 re-does the bare-python audit from a probe file (no 'python' word in a shell command) before execution."
- `Hold for me` -- "Nothing more until you look."

**Option selected (verbatim):** "Finish from the probe (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** The probe finished (elapsed 269.8 s), and the orchestrator checked its last lines.
RULED passes. The GROWN line reads `GROWN rulings +14 own ['### R51-59, header "R3 warns"'] coarse
3 pair unbound split {'selection': 19, 'named': 8, 'unbound': 18} problems []`, as pre-registered,
and GROWN passes. The probe's results are all True, and state is restored. Plan-check is complete.
The info items are accepted as recorded (agent pick). The 51-20 executor is dispatched next.

## R51-71, 51-20's deviations (agent pick under the unattended instruction)

**The report.** 51-20 committed baca732b76 and e38061fee1, with no stop and no denial. The
orchestrator re-ran the following independently at e38061fee1:
- `git diff --numstat fed1463946 HEAD` removes lines only in the packet (101/101; every changed
  line moves the gate blob citation from `8ea9841b26` to `2785fc5cc3`);
- `src`, `scripts` and `tests/v61_closing_packet.py` are unchanged (exit 0);
- packet sha256 62611e58...0ee4eb6, `render_packet()` equal True;
- `51-20-REHEARSAL.py.txt` exits 0 and ends with the pre-registered GROWN line, GROWN passed and
  `REHEARSAL OK`; `51-19-W6-REHEARSAL.py.txt` prints `REHEARSAL OK`;
- `51-ITEMS-CHECK.py.txt` prints PROBLEMS 0 in three modes; the B2 and B3 self-checks print
  SELF-CHECK OK; the floor probe gives shard-3 margin 364 and shard-6 margin 5;
- the store-gate, gate and line-length files gave 173 passed in 48.58s (125 + 40 + 8), and
  `tests/test_v61_closing_packet.py` gave 36 passed in 224.51s;
- SC4 exit 0, CLAUDE.md sha256 0555b210...a3ee2, porcelain 269.

**Agent pick (not a developer selection), under "keep going unattended":** accept all five
deviations the executor numbered in its report (51-20-SUMMARY.md):
1. a FLY002 lint fix to the plant's join, giving the same text, then GREEN re-run;
2. the rehearsal requires seven test lines, not the plan sentence's "six", which matches the
   pre-registered output;
3. a piped items-check run, re-run unpiped (each exit 0);
4. two test helpers not named in the plan (`_skeleton_pin_plants`, `_record_reader`);
5. T = 495.75 s, above the 200-450 s estimate. Timings are not stop figures; 51-08 re-measures T.

None removes a line or changes an assertion. Q1-Q3 are carried to review round 5 as residuals.

## R51-72, code review round 5 dispositions (agent pick under the unattended instruction)

**The report.** Code review round 5 (`51-REVIEW-R5.md`, IDs CR51R5-, base fed1463946, head
e38061fee1) found 1 Critical, 1 Warning and 5 Info. `51-REVIEW.md` and `-R2` to `-R4` are
unchanged. The reviewer's run of the gate and packet test files gave 76 passed in 291.85s. It
traced every new assertion over a ruled HEAD, and none goes red after the 51-11 ruling commit.

Status of the round-4 findings:
- **CR51R4-W1** is closed for its denial-of-service case.
- **CR51R4-W2** is partly closed. Comma-list and `and` headings remain, as CR51R5-W1.
- **CR51R4-I3** is closed.

The orchestrator confirmed CR51R5-C1 from source. `skeleton_pin_problems`
(`tests/test_v61_closing_gate.py`) refuses a pinned blob only when `checkpoint_state` is PERFORMED
or `ruled_selection` holds a value. For a MALFORMED form whose item headings cannot be read (for
example, duplicated or renamed headings), both are silent. A ruled or partly ruled form could then
be pinned, read as not touched and not ruled, and pass T-51-209's named mitigation. It is not live
at HEAD: the pin holds only the real skeleton.

The reviewer's process deviations are recorded:
- a first mutation probe that ignored the check's flag, re-run correctly;
- a survey probe moved to the background after 180 s, with nothing running at the same time;
- `sed -i` on its own report file only.

There was no denial.

**Agent pick (not a developer selection), under "keep going unattended":** fix CR51R5-C1, W1 and
I2 in gap plan 51-21, additively. No existing line is removed and no assertion changes. Any change
of that kind stops and goes to the developer.
- **C1:** `skeleton_pin_problems` also refuses a pinned blob that holds any `_is_ruling_line` line.
  The fix comes with its own armed flag, the F2/F3-class plants (renamed titles; one item ruled
  under a duplicated heading) and an in-memory leg. The real tree still gives `[]`.
- **W1:** a ruling block opens only at a heading whose first id is the ruling and that names no
  second ruling id (comma-list and `and` forms). The fix comes with a flag, a plant and a leg, and
  the 19/8/18 split stays unchanged. If the split changes, the planner stops and reports.
- **I2:** a correction comment for the stale `record_touched_in_history` docstring, removing no
  line.

CR51R5-I1 is accepted as recorded, because the new C1 clause covers the PERFORMED case. I3 (Q1)
needs a developer ruling and is carried to the 51-11 packet. I4 and I5 are accepted as recorded.
Plan-check, execution and code review round 6 follow, all before 51-08.

## R51-73, plan-check of gap plan 51-21 (agent pick under the unattended instruction)

**The report.** Gap plan 51-21 was committed at 715e91901a. It is the planner's LIST reading of R51-72's "names no second ruling id": a second id joined by `,` or `and`, outside double quotes. The planner rejected a BROAD reading, because it would drop the only block of R43-21, R43-27 and R51-05. R51-72 is the orchestrator's own pick, and the LIST reading is what it meant.

Plan-check round 1 ran as a general-purpose agent with the plan-checker's brief (R51-69, R51-68). It was stopped twice by the stream watchdog (600 s with no output) and returned no report. After each stop the orchestrator confirmed read-only that HEAD was 715e91901a, porcelain was 268 and no venv interpreter was running. After the first stop it resumed the same agent. After the second, the checker's probe files were in the scratchpad (`p51-21-chk-*`). Their outputs held these results:
- **C1:**
  - F1/F2/F3 are MALFORMED with 0 selections and 75/75/3 ruling lines;
  - each pinned plant gives `[]` under the current check and exactly the PINNED_RULED problem under the planned check, at HEAD and under the 51-19 SIM, and `[]` with the flag disarmed;
  - the older, crlf and extra pins give `[]`, and so does the real tree.
- **W1:**
  - unit cases as stated;
  - 308 ids, with R45-05, R45-07, R48-08 and R48-11 changed and lost `[]`;
  - 51-20's openings unchanged;
  - the sibling bindings are True at HEAD, False armed and True disarmed;
  - the split is 19/8/18 at HEAD, armed and disarmed, with problems `[]`;
  - 51-20's W2 test passes with the clause.

The orchestrator read the checker's two remaining scripts before running them. Both are read-only, and every rebinding goes through MonkeyPatch with undo. It ran them itself:
- **Threat audit:** 17 rows, 15 mitigate and 2 accept. Its one flag (`test_suite_shard_partition`) is a module name taken from an existing file path, so it is a false positive and there are 0 real problems. No row cites a scratchpad path.
- **Test replica:**
  - the C1 and W1 tests pass at HEAD;
  - the C1 test fails with the elif removed, and the W1 test fails with the clause removed;
  - the existing B, A and W2 tests pass;
  - SIM C1 and SIM B pass, and RULED W1 passes;
  - the GROWN line matches the plan, and GROWN W1 and W2 pass;
  - state is restored, exit 0.

The P0 anchors match HEAD: packet test 1930/1931, gate test 1548/1549 and gate 2034/2035.

**Agent pick (not a developer selection), under "keep going unattended":**
- resuming after the first stall follows R51-57;
- completing the check from the checker's own probe files follows the method of R51-70;
- plan-check is complete, with no blocker;
- the 51-21 executor is dispatched next.

## R51-74, 51-21's stall and deviations (agent pick under the unattended instruction)

**The report.** 51-21 committed b6ce2ca269 and 1419eedb09, with no denial. The stream watchdog
stopped the executor once during Task 2, after Task 1's commit and before Task 2's commit.

The orchestrator then confirmed read-only:
- HEAD was b6ce2ca269 and porcelain was 272.
- The gate module, gate test file and packet held Task 2's uncommitted edits.
- No interpreter of this repository was running. The one venv process the check counted was
  another session's `pip install` in a different scratchpad venv.

The orchestrator resumed the same executor, following R51-57. The executor found every pre-commit
result file newer than its last source edit, and committed.

The orchestrator re-ran the following independently at 1419eedb09:
- `git diff --numstat cfdf361dea HEAD` removes lines only in the packet: 101/101, where every
  changed line moves the gate blob citation from `2785fc5cc3` to `0fd8a9e43c`;
- `src`, `scripts` and `tests/v61_closing_packet.py` are unchanged (exit 0);
- packet sha256 11e1b617...b8f21ce, and `render_packet()` equal True;
- `51-19-W6-REHEARSAL.py.txt`, `51-20-REHEARSAL.py.txt` and `51-21-REHEARSAL.py.txt` each print
  `REHEARSAL OK`, exit 0;
- `51-ITEMS-CHECK.py.txt` prints PROBLEMS 0 in three modes;
- the B2 and B3 self-checks print SELF-CHECK OK;
- the floor probe gives shard-3 margin 363 and shard-6 margin 4;
- the store-gate, gate and line-length files gave 174 passed in 134.37s (125 + 41 + 8), and
  `tests/test_v61_closing_packet.py` gave 37 passed in 393.88s;
- SC4 exit 0, CLAUDE.md sha256 0555b210...a3ee2, and porcelain 269.

**Agent pick (not a developer selection), under "keep going unattended":** resume after the stall
(as above), and accept all nine deviations the executor numbered in 51-21-SUMMARY.md:
1. The planned `elif` body failed ruff SIM114, and ruff's fix would rewrite the existing `if` line.
   The body is written as `problems.extend([...])`, which adds the same single problem. The `elif`
   line and P0 1547 are as planned.
2. The I2 comment is compressed to two lines.
3. The W1 comment drops backticks to fit 100 columns.
4. The scratch render script name follows the dispatch prefix.
5. A PIE810 lint fix to the rehearsal script, made before its first run.
6. A first GREEN launch did not start, because a chained `grep -c` exited 1. It was relaunched.
7. The watchdog stop, as above.
8. The process count read 1 because of the other session's venv.
9. Task 1's figures were measured through the passing test's exact assertions.

None removes a line or changes an assertion. The executor's T for the packet file was 582.64 s;
51-08 re-measures T.

## R51-75, code review round 6 dispositions (agent pick under the unattended instruction)

**The report.** Code review round 6 (`51-REVIEW-R6.md`, IDs CR51R6-, base cfdf361dea, head
1419eedb09) found 1 Critical, 1 Warning and 4 Info. `51-REVIEW.md` and `-R2` to `-R5` are
unchanged. The reviewer traced every new assertion over a ruled HEAD, and none goes red after the
51-11 ruling commit. Status of the R5 findings:
- **CR51R5-C1** is partly closed. F1 to F3 are refused, but the class remains as CR51R6-C1.
- **CR51R5-W1** is closed for the comma and `and` forms. Other separators remain as CR51R6-W1.
- **CR51R5-I2** is closed.

The orchestrator confirmed CR51R6-C1 from source. The 51-21 clause refuses a pinned blob only when
`_is_ruling_line` matches one of four exact labels (`_RULING_LINE_PREFIXES`). A MALFORMED form
whose item body is plain text, or whose label is varied, carries no such line, so once pinned it
reads not touched and not ruled. Yet `checkpoint_state` calls any non-sentinel body a ruling. It
is not live at HEAD.

This is the second Critical in a row in the same denylist-shaped check. It is the pattern recorded
for Phase 50's rule (c), where each new denylist entry leaked to the next variant until the rule
became an allowlist.

The reviewer's process deviations are recorded: a broken scratch plant was rebuilt as
`p51-r6-fix2.py`, and one scratch script was loaded by `exec` from the reviewer's own scratchpad
file. No plant was executed and there was no denial.

**Agent pick (not a developer selection), under "keep going unattended":** fix CR51R6-C1, W1 and
I3 in gap plan 51-22, with allowlists in place of denylists. The fix is additive: no existing line
is removed and no assertion changes. Any change of that kind stops and goes to the developer.
- **C1:** `skeleton_pin_problems` also refuses a pinned blob unless it is positively an unruled
  skeleton form. That means:
  - exactly `len(ITEM_IDS)` Developer Ruling headings, whatever their titles;
  - each ruling body strips to `NOT YET RULED`;
  - no ruling line.
  The check carries its own armed flag, plants for the reviewer's five residual forms (a plain body,
  a moved colon, an unbolded label, a word before the label, a zero-width space) and an in-memory
  leg. The real tree and the skeleton, older, crlf, older_crlf and extra pins still give `[]`.
- **W1:** a ruling block opens only at a heading whose text before the first `(`, ` -- ` or
  `, header` names no ruling id other than `rid`. This replaces the separator list with an
  allowlist. It carries a flag, plants for the reviewer's separators (`&`, `/`, `+`, `And`, `,R`,
  en dash, `to`, `through`) and a leg. The 19/8/18 split and the LOST figures stay unchanged; if
  either changes, the planner stops and reports.
- **I3:** correction comments for the ambiguous I2 comment, the `skeleton_pin_problems` docstring
  and the `PINNED_RULED_PROBLEM` wording, removing no line. The problem text itself is not changed;
  that needs a developer ruling (carried with CR51R5-I3).

CR51R6-I1, I2 and I4 are accepted as recorded. I2 and I4 fail closed. The orchestrator files only
`## R51-NN, header "..."` and `## R51-NN..R51-MM, text` headings, which disturb neither leg. Plan-check, execution
and code review round 7 follow, all before 51-08. If round 7 finds a further Critical in the same
check, the orchestrator stops and asks the developer whether to continue hardening or to remove
the pin mechanism (a non-additive change).

## R51-76, the record-pin check (developer ruling)

**The report.** Gap plan 51-22 was committed at 770365757c and was not executed. Its planner found that
R51-75's C1 allowlist still admits a ruled form: ruling text placed after a `## note` line inside an
item body, with the item headings renamed, reads MALFORMED with 0 ruling lines and passes. That is
the third fail-open form in a row in the same pin check: CR51R5-C1, CR51R6-C1, and now this one.
R51-75 said that a further Critical in this check is a stop for the developer. Asked alone.

### R51-76, header "Pin check"

**Question as asked:** This is about the record-pin check in the closing gate (tests/v61_closing_gate.py and its tests), and it is now leaking for the third round running. Background: code review round 4 (CR51R4-W1) found that the 51-19 rule ('any non-skeleton copy of the record in its history counts as ruled') would turn the gate permanently red if the skeleton's rendering ever changed after it was committed. That fails closed, and nothing planned before 51-11 changes the rendering. 51-20 fixed it by pinning accepted skeleton blobs. That pin opened a fail-open path: a ruled copy, once pinned, reads as unruled. 51-21 closed one form of it (Critical R5-C1), round 6 found more (Critical R6-C1), and 51-22's planner (plan at 770365757c) has already found another: ruling text placed after a '## note' line inside an item body passes even the planned allow-list. Exploiting any of these needs someone to edit the pinned-id constant in a test file. None is live at HEAD. How should this go?

**Options offered, in order:**

- `Remove the pin (Recommended)` -- "Authorize removing the pin mechanism: 51-20's SKELETON_BLOB_IDS, its flag, clause and two tests; 51-21's C1 elif and test; their pin legs in the 51-20/51-21 rehearsal records, each line quoted in a revised 51-22. That goes back to 51-19's fail-closed rule. CR51R4-W1 is accepted as a known fail-closed limit: the skeleton rendering must not change before 51-11. The heading fixes (W1/W2) are kept, and 51-22 Task 1 still runs. Then review round 7."
- `Harden once more` -- "Amend R51-75 with a fourth condition (exactly len(ITEM_IDS) lines starting '## ') plus a plant. Additive. Round 7 may find another form."
- `Run 51-22, accept residual` -- "Execute 51-22 as planned and record the '## note' form as an accepted residual (T-51-258), since it needs an edit to a pinned test constant. Carry it to the 51-11 packet."
- `Hold for me` -- "Nothing more until you have looked."

**Option selected (verbatim):** "Remove the pin (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.**
- **51-22 is revised.** Task 1 (CR51R6-W1, the prefix allowlist for headings) stays as planned. Task 2 becomes the authorized removal, and every removed line is quoted old in the plan. The removal covers exactly:
  - 51-20's `SKELETON_BLOB_IDS`, its flag `SKELETON_PIN_ARMED`, its clause in `record_touched_in_history`, and its two tests;
  - 51-21's C1 `elif` and its test;
  - the pin legs of the 51-20 and 51-21 rehearsal records.
- **Helpers.** Code that only these use, such as helpers, other flags and plant builders, is named line by line in the plan as part of the mechanism. Anything the planner finds used elsewhere, or not plainly part of the mechanism, is not removed. It goes back to the developer as a question.
- **Stale comments.** Comments that the removal makes stale get an appended correction comment. They are not deleted.
- **The ledger and the rulings file stay append-only.**
- **What is accepted.** CR51R4-W1 is accepted as a known fail-closed limit: the skeleton rendering must not change before 51-11. R51-75's C1 part and its I3 part are superseded, and CR51R6-C1 is closed by the removal.
- **What comes next.** Plan-check, execution, and code review round 7, all before 51-08.

## R51-77, plan-check round 1 of the revised 51-22 (developer ruling)

**The report.** Plan-check round 1 ran at 07df99f1e2, as a general-purpose agent with the
plan-checker's brief. It found every removed item inside R51-76 and nothing from 51-17, 51-19, the
ledger or the rulings file removed. It found 2 blockers, 3 warnings and 3 info items.

**Blockers.** Both are grep expectations that would stop the executor by construction:
- **B1:** the tree-wide removed-name grep matches 51-19's own `EXPECTED_SIM_LINE` (51-19-W6-REHEARSAL
  lines 42 and 152), which R51-76 keeps.
- **B2:** the `simulate` count is 1, not 0, in each trimmed rehearsal, because of their kept
  docstrings.

**Warnings.**
- **W1** and **W2** are the two scope interpretations asked below.
- **W3:** the stale survey figures (311 ids / 344 headings are now 312 / 346, the +1/+2 being
  R51-76's own headings).

**Figures.** The checker re-measured them from probe files, loading the planned module copies under
their real names. All of the following match:
- the 15 removed ranges and their sha256 values, and all 8 anchors;
- line, test, numstat and hunk counts;
- touched and ruled both False at HEAD, and the LIMIT line;
- 38 of 38 gate tests pass;
- the 51-19 rehearsal and the trimmed 51-20 (6 lines) and 51-21 (8 lines) rehearsals;
- Task 1's figures, the 51-22 GROWN line and the shard margins 362 and 7;
- the packet re-render (101/101, new gate blob ec4ed8f081), CLAUDE.md sha256 and N0 268.

**Threat audit.** 20 rows: 16 mitigate, 4 accept, PROBLEMS [].

**Deviations.** No process deviation and no denial.

### R51-77, header "51-22 scope"

**Question as asked:** The plan-check of revised 51-22 (plan at 07df99f1e2) found that everything the plan removes falls inside your R51-76 'Remove the pin' ruling. Two edits go slightly beyond its literal words, and I want your confirmation on both: (1) Each trimmed rehearsal record has a pass condition 'all N test lines passed'. With the pin legs gone, N must change from 7 to 3 (51-20) and from 7 to 4 (51-21). Those are two changed lines, not removed ones, and the arithmetic is exactly the removed legs. (2) R51-76 says stale comments 'are not deleted'. The plan reads that as covering comments outside the removed code. The comments and docstrings inside the removed blocks (headers and pin comments that describe only removed code) are deleted with that code. Comments outside the blocks get an appended correction. Confirm both?

**Options offered, in order:**

- `Confirm both (Recommended)` -- "Both are covered by R51-76: the two count lines change, and the comments inside the removed blocks go with their code. The planner also fixes the two grep expectations (B1, B2) and the stale survey figure (W3), and the executor is dispatched after my check of the changed lines."
- `Confirm 1 only` -- "Change the count lines, but keep the comments from inside the removed blocks (moved next to the nearest kept code, with a correction note)."
- `Hold for me` -- "Nothing more until you look."

**Option selected (verbatim):** "Confirm both (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.**
- **Plan revision:** the planner fixes B1 (drop `EXPECTED_SIM_LINE` from the tree-wide pattern, or
  exclude 51-19), B2 (grep `prior.simulate\|EXPECTED_SIM_LINE`, expecting 0 each) and W3 (312 / 346).
  It changes nothing else.
- **Before dispatch:** the orchestrator checks the changed lines, then the executor is dispatched.

## R51-78, 51-22's stop on the rehearsal count (agent pick under the unattended instruction)

**The report.** 51-22's executor committed Task 1 at a353d7d0ed. Its post-commit runs gave:
- the packet test file, 38 passed in 273.08s;
- the line-length test, 8 passed;
- the floor probe, shard-3 margin 362.

The executor then stopped at Task 2 step 6, with Task 2 complete in the working tree:
- all 15 range hashes matched at P0;
- the numstat was gate 4/22, gate test 0/271, the 51-20 rehearsal 3/24, the 51-21 rehearsal 3/21 and the packet 101/101;
- the removed-name grep printed only the three kept comment lines;
- ruff passed;
- the gate file gave 38 passed;
- B2 passed;
- the 51-19 rehearsal and the trimmed 51-20 and 51-21 rehearsals each printed exactly their pre-registered output and REHEARSAL OK.

The new `51-22-REHEARSAL.py.txt` printed every pre-registered line exactly: the HEAD, LOST, PREFIX, LIMIT, RULED and GROWN lines. It ended `REHEARSAL FAIL`, because the plan's pass condition counts seven test lines, while the legs the plan specifies run six (HEAD 1, RULED 2, GROWN 3). The plan's own listed output has six test lines and twelve lines in all. The "seven" and "thirteen" are carried over from 51-21. The file is new and uncommitted.

**Agent pick (not a developer selection), under "keep going unattended":** correct the plan's count defect in the new file only. In `51-22-REHEARSAL.py.txt`, `len(results) == 7` becomes `== 6` and "exactly seven" becomes "exactly six". This follows R51-71 deviation 2, a rehearsal count that did not match its pre-registered output. No committed line changes and no other figure changes. The same executor resumes from step 6: re-lint, re-run the rehearsal (twelve lines ending REHEARSAL OK), append the Task 2 ledger section, commit, then run the post-commit steps.

## R51-79, 51-22's deviations and the orchestrator's verification (agent pick under the unattended instruction)

**The report.** 51-22 executed: Task 1 at a353d7d0ed (CR51R6-W1), Task 2 at d245c6a8bd (R51-76).
Its SUMMARY reports seven deviations, none ruled on:
1. the stop on the rehearsal count, already ruled as R51-78;
2. the plan-literal unchanged-path check reads `EXIT=1`, only because of the R51-78 append (`20	0`);
   without the rulings file it reads `EXIT=0`;
3. the Write tool turned a `\u2013` escape into a literal en dash in a scratch copy only; the
   committed file keeps the escape and is ASCII;
4. the floor probe prints a trailing `['shard-6']` line after its six margins;
5. the edit scripts wrote `*.p51-22-tmp` files before `os.replace`; none remains;
6. a Git Bash `od -c | grep -c '\r'` probe printed a non-zero count; raw-byte checks show 0 CR;
7. there were no denials.

**Orchestrator verification at d245c6a8bd.** Before the pause: the numstat, the hunk ranges against
the plan, the removed-name grep (only the three kept comment lines), the packet sha256 and its
render byte check (`True`), SC4, the items check `PROBLEMS 0` in three modes, B2 and B3
`SELF-CHECK OK`, the floor margins (shard-3 362, shard-6 7), and the 51-19-W6, 51-20 and 51-21
rehearsals `REHEARSAL OK`. A background run was then killed by Claude Code for low memory. On the
developer's "Go, one at a time (Recommended)" (2026-11-10), the unfinished runs were repeated one at
a time, each in the background with no other repository Python process running:
- `51-22-REHEARSAL.py.txt`: the eleven pre-registered lines exactly, then `REHEARSAL OK`, exit 0;
- `tests/test_run_service_store_gates.py`, `tests/test_v61_closing_gate.py` and
  `tests/test_lint_line_length_regression.py` together: `171 passed in 119.90s`;
- `tests/test_v61_closing_packet.py`: `38 passed in 319.26s`.

**Agent pick (not a developer selection), under "keep going unattended":** accept deviations 2 to 7
as reported. None changes a committed figure, a test or an assertion. Deviation 1 stands as R51-78.
Commit `51-22-SUMMARY.md` with this ruling, then hand tracking, then code review round 7
(`51-REVIEW-R7.md`, IDs CR51R7-, base 3110d5ec08, head d245c6a8bd).

## R51-80, code review round 7 dispositions (developer ruling)

**The report.** Code review round 7 (`51-REVIEW-R7.md`, IDs CR51R7-, base 3110d5ec08, head
d245c6a8bd, committed d1ab2bb793) found 0 Critical, 1 Warning and 4 Info. Status of the R6
findings: CR51R6-C1 superseded and closed by the removal (R51-76); CR51R6-W1 closed for its nine
named forms, the class remaining, narrowed, as CR51R7-W1; CR51R6-I1 accepted, unchanged;
CR51R6-I2 accepted, widened as CR51R7-I2; CR51R6-I3 closed; CR51R6-I4 accepted.

- **CR51R7-W1:** the heading rule checks only the text before the first `(`, ` -- ` or
  `, header`; a second ruling id placed after one of them still opens the first id's block
  (`## R51-75 -- R51-76`, `, header "a" & R51-76`, `(with R51-76)`). Nothing at HEAD uses these
  forms. The reviewer measured a whole-heading fix in memory with no regressions.
- **CR51R7-I1:** the ` -- ` marker is not load-bearing for the 51-22 test.
- **CR51R7-I2:** a heading naming another id before `(` drops its block (fails closed).
- **CR51R7-I3:** unrecognised id spellings (lowercase, U+2011, four digits) still open.
- **CR51R7-I4:** the PREFIX and RULED rehearsal legs show only that nothing changed.

**Question asked (orchestrator's own AskUserQuestion, header "CR51R7-W1"):** whether to accept W1
and carry it to 51-11, open gap plan 51-23 with the reviewer's whole-heading fix and a round 8, or
hold.

**Options offered, in order:**

- `Accept, carry to 51-11 (Recommended)` -- "No new gap plan. Record W1 and I1-I4 as accepted limits in the 51-11 packet, with an authoring rule: keep cross-references inside ( ) or after ', header'. Go on to 51-08. This ends the chase, as R51-76 did."
- `Gap plan 51-23` -- "Apply the reviewer's whole-heading fix in a new gap plan, then run review round 8 before 51-08. This probably costs another plan-check, execute and review cycle, and round 8 may find another variant."
- `Hold for me` -- "Change nothing until you have read 51-REVIEW-R7.md."

**Option selected (verbatim):** "Accept, carry to 51-11 (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.**
- CR51R7-W1 and CR51R7-I1..I4 are accepted limits, carried to the 51-11 packet with the authoring
  rule: ruling headings keep any cross-reference to another ruling inside `( )` or after
  `, header`. No gap plan 51-23 and no review round 8.
- Phase 51 proceeds to 51-08.

## R51-81, how the unfixed review ids reach the 51-11 gate (developer ruling)

**The report.** After R51-80, Phase 51 has unfixed review ids that no gate item names:
CR51R7-W1 and CR51R7-I1..I4 (R51-80), CR51R4-W1 (R51-76), CR51R6-I1, I2 and I4 (R51-75), and
CR51R5-I3, which is still unruled. `51-08-PLAN.md` lines 61-63 and Task 1 (lines 112-114) require
every unfixed Warning or Info id to appear in `tests/v61_closing_gate.py` COVERS, through a gap plan
adding a `P51_REVIEW` family, before 51-08 starts; otherwise 51-08 stops. No `P51_REVIEW` family
exists. A new item changes the rendering of the committed skeleton
`51-CHECKPOINT-CLOSING-GATE.md` (4863889d0d, rendered by `write_skeleton` in the gate module).
R51-76 accepted CR51R4-W1 on the condition that the skeleton rendering not change before 51-11;
if it changes, the gate reads the skeleton as ruled and stays red until the 51-11 ruling. The
packet module imports the gate module but does not render the skeleton.

**Question asked (orchestrator's own AskUserQuestion, header "Unfixed ids"):** how the unfixed ids
reach the 51-11 gate.

**Options offered, in order:**

- `Packet list, no new item (Recommended)` -- "Amend 51-08 Task 1 by a ruling: the unfixed ids are listed in a packet section and the ledger, with their accepting rulings (R51-76, R51-80 and so on), instead of in COVERS. The skeleton is unchanged. CR51R5-I3 goes to you as its own question first."
- `Gap plan adds P51_REVIEW` -- "Follow 51-08 as written: a gap plan adds the P51_REVIEW item and re-renders the skeleton. This breaks R51-76's condition, so the gate will be red until 51-11, unless the plan also changes the history rule. Needs plan-check and review round 8."
- `Hold for me` -- "Change nothing until you have looked at it."

**Option selected (verbatim):** "Packet list, no new item (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.**
- **51-08 Task 1 is amended.** Its precondition "every unfixed Warning or Info id appears in
  `tests/v61_closing_gate.py` COVERS" reads instead: every unfixed Warning or Info id appears in
  the packet's list of unfixed Phase 51 review ids, with its accepting ruling, and in the ledger.
  `51-08-PLAN.md` lines 61-63 are read the same way. COVERS, ITEM_IDS and the skeleton are not
  changed.
- **The list is built by a packet-only gap plan (51-23)**, with its own permitted paths, plan-check
  and review. It touches no gate-module item and does not re-render the skeleton.
- **CR51R5-I3 is asked first**, as its own question, before 51-23 is planned.

## R51-82, CR51R5-I3 problem-text wording (developer ruling)

**The report.** CR51R5-I3 (`51-REVIEW-R5.md`) records that the two problem texts
`RULED_ONCE_FREEZE_PROBLEM` and `REVERT_PAST_F_PROBLEM` (`tests/v61_closing_gate.py:1998-2004`)
say "a ruled form is in its history", while since 51-19 any non-skeleton blob counts as ruled.
A correction comment already records the meaning. Rewording needs a developer ruling (S11).
Asked alone, as R51-81 directs.

**Question as asked:** CR51R5-I3: two refusal messages in tests/v61_closing_gate.py (lines 1998-2004) say 'record: a ruled form is in its history and the skeleton is at HEAD, but ...'. Since 51-19, any non-skeleton copy of the record counts as ruled, not only a fully ruled form, so 'a ruled form' is narrower than what the check actually does. A correction comment beside it already records the true meaning. Rewording the messages would change text that tests may pin, which is an assertion-level change. How should I3 be handled?

**Options offered, in order:**

- `Keep text, accept (Recommended)` -- "Leave the two messages unchanged. The correction comment is the record. List CR51R5-I3 as accepted in the 51-23 packet list, together with the other unfixed ids."
- `Reword in 51-23` -- "Change both messages to 'a non-skeleton copy is in its history ...' in gap plan 51-23, together with any test that pins the text. That makes 51-23 touch the gate module, though not the skeleton, and it needs review round 8."
- `Hold for me` -- "Change nothing until you have looked at it."

**Option selected (verbatim):** "Keep text, accept (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** The two problem texts stay unchanged. CR51R5-I3 is an accepted id, listed with
its accepting ruling (R51-82) in gap plan 51-23's packet list. 51-23 stays packet-only.

## R51-83, scope of gap plan 51-23 (agent pick under the unattended instruction)

**Developer instruction (verbatim, 2026-11-10, in session):** "keep going unattended through 51-23"

**The report.** An orchestrator-dispatched read-only audit at 359f05b8b1 classified all 64 Phase 51
review ids (51-REVIEW.md, -R2 to -R7): 35 fixed, 3 superseded and closed, 25 accepted, 1 deferred.
Every Critical (7) is closed with a commit. The orchestrator confirmed R51-25 (CR51-I1 "stays with
51-08") and R51-67 (its Info ids "carried to the 51-11 packet") from this file. R51-81's report
paragraph names 10 unfixed ids; its disposition covers every unfixed id, which is 26:
- CR51-I1, deferred to 51-08 by R51-25 (the stale Phase 51 estimate rows, which 51-08 Task 2
  refreshes);
- CR51R2-I1, I2, I3, I5 (R51-44, developer);
- CR51R3-I1, I2, I4 (R51-60, developer);
- CR51R4-W1 (R51-76, developer);
- CR51R4-I1, I2, I4, I5, I6 (R51-67, agent pick);
- CR51R5-I1, I4, I5 (R51-72, agent pick);
- CR51R5-I3 (R51-82, developer);
- CR51R6-I1, I2, I4 (R51-75, agent pick);
- CR51R7-W1, I1, I2, I3, I4 (R51-80, developer).
Separately, `51-08-PLAN.md` Task 1 requires every earlier Critical to name its fix commit in a
`51-REVIEW-FIX*.md`; none exists.

**Agent pick (not a developer selection), under "keep going unattended through 51-23":** gap plan
51-23 is packet-only and records-only. It:
- adds to the packet a section listing the 26 ids, each with its review file, its accepting or
  deferring ruling, and whether that ruling was a developer selection or an agent pick (CR51-I1 as
  "deferred to 51-08 (R51-25)", not accepted); the renderer derives it from the committed records,
  and a test pins the ids;
- writes `51-REVIEW-FIX.md`, pairing each of the 7 Criticals with its fix commit(s);
- changes no gate-module item, COVERS, ITEM_IDS or skeleton rendering (R51-76, R51-81), and no
  assertion of an existing test; any such change is a stop for the developer;
- is followed by plan-check, execution and code review round 8 (`51-REVIEW-R8.md`, CR51R8-).

## R51-84, plan-check round 1 of gap plan 51-23 (agent pick under the unattended instruction)

**The report.** The plan-checker returned 2 BLOCKERs, 2 WARNINGs and 3 INFO on `51-23-PLAN.md`
(7d33064f03). All five planned sha256 values, the anchors, the render, the 26 ids, the 7 Critical
pairs and the 8 credited commits reproduced; scope (R51-83) is clean; 20 threat rows parsed, 17
mitigate, 3 accept.
- **B1:** the new test asserts `g._committed_blob("HEAD", p.PACKET_RELATIVE_PATH) == data` (plan
  line 474), but Task 1 runs GREEN after `write_packet()` and before the commit, so GREEN fails by
  construction (the R51-35 / R51-37 pattern). The orchestrator confirmed the line and the order.
- **B2:** nothing binds each id to the ruling it cites. `unfixed_row_problems` checks only that the
  phrase occurs once in the ruling; a row citing R51-44 for CR51R7-I4 returns `[]`. T-51-280 and
  T-51-281 therefore do not enforce what they state.
- **W1:** `51-REVIEW-FIX-CHECK.py.txt` passes with a row dropped from both packet and ledger
  (`(25, [])`) and with a wrong ruling cited.
- **W2:** the check's empty-list guard and duplicate-row handling have no self-test case.
- **I1:** plan line 239's 100-column rule contradicts the FIX.md table rows (Python files only).
- **I2:** T-51-294 cites a scratch script.
- **I3:** the render took 102 s for the checker against the plan's 21.8 s.

**Agent pick (not a developer selection), under "keep going unattended through 51-23":** revise
51-23 once, fixing all seven:
- **B1:** delete the HEAD-blob assertion from the new test (the existing
  `test_the_committed_packet_is_the_render_of_the_committed_inputs` binds HEAD after the commit).
- **B2:** the checker's option (a): an independent literal id-to-ruling map in the test, asserted
  equal to the rendered rows, with an in-memory planted leg where swapping two rows' rulings fails;
  T-51-280 and T-51-281 name it.
- **W1:** the check refuses unless the listed ids equal a pinned 26-id tuple and each id's ruling
  equals a pinned map; self-test cases for a dropped row and a wrong ruling.
- **W2:** self-test cases for the absent list and a duplicate row.
- **I1-I3** as the checker proposes.
Every changed figure is re-measured. The scope of R51-83 is unchanged; then plan-check round 2.

## R51-85, plan-check round 2 of gap plan 51-23 (agent pick under the unattended instruction)

**The report.** Plan-check round 2 of the revised `51-23-PLAN.md` (7ad1ff2a72) passed with no
BLOCKER and no WARNING. The checker re-ran its round-1 probes against the revised planned texts:
B1, B2, W1, W2 and I1-I3 are fixed. The five sha256 values, the RED line 2703, 39 `def test_` and
SELF-TEST 16/16 reproduce. All 20 threat rows were audited from the last block (17 mitigate, 3
accept), each mitigate row naming a check in the tree or created by Task 1 or Task 2. The
planner's "78 ruling headings" was a measurement taken at 7479fe8b2e, before R51-84; at HEAD the
check reads 79 (R51-06..R51-84, contiguous), and it cannot affect any row, self-test case or
verdict. One INFO, I-R2-1: T-51-292 (plan line 1440) says the new test "undoes its one
rebinding"; it has two, each enforced by a named assertion.

**Agent pick (not a developer selection), under "keep going unattended through 51-23":** execute
51-23 as planned, with no re-plan. I-R2-1 is wording only; it is recorded here and carried to the
51-23 SUMMARY and code review round 8.

## R51-86, 51-23's deviations and the orchestrator's verification (agent pick under the unattended instruction)

**The report.** 51-23 executed: Task 1 at ea4fef40ef, Task 2 at c1e4c2e2cc. No stop condition
fired. RED failed at the named assertion (`tests/test_v61_closing_packet.py:2703`); GREEN `6
passed`; the packet file `39 passed in 353.36s`; the gate file `38 passed`; the line-length test
`8 passed`; items check `PROBLEMS 0` in three modes; B2, B3 `SELF-CHECK OK`; floor margins
shard-3 361, shard-6 7; the four rehearsals byte-identical to their pre-registered output; the
fix check `SELF-TEST 16/16`. The SUMMARY reports four deviations, none ruled on:
1. the rulings file was 156850 bytes / 1989 lines at P0, not the plan's 155708 / 1973, because
   R51-85 had been appended (the orchestrator named this in the dispatch); every other pinned
   figure reproduced;
2. the planned texts were extracted from the committed plan bytes by a scratch script and written
   with encode, temp file and `os.replace`, rather than retyped with the Write tool; every sha256
   matches the plan;
3. the process check used the dispatch prompt's `venv` form rather than the plan's `hayes-verify`
   form; it printed 0 every time;
4. some post-commit steps ran one after another inside a single background command, never at the
   same time, each with its own output file.

**Orchestrator verification at c1e4c2e2cc.** `git diff --numstat 5906583666 HEAD` shows 0 lines
removed in every file (module 170, test file 127, packet 33, ledger 128, FIX.md 51, check 331).
The five sha256 values match the plan. `git diff --quiet` over `tests/v61_closing_gate.py`,
`tests/test_v61_closing_gate.py`, `src`, `scripts`, `tests/suite_shards.json` and `.gitignore`
exits 0. The orchestrator's own run of `51-REVIEW-FIX-CHECK.py.txt` printed the seven PAIR lines,
`CRITICALS 7`, `UNFIXED 26`, `PROBLEMS 0`, exit 0. Porcelain 269 (268 + the SUMMARY).

**Agent pick (not a developer selection), under "keep going unattended through 51-23":** accept
the four deviations as reported; none changes a committed figure, test or assertion. Commit
`51-23-SUMMARY.md` with this ruling, track by hand, then code review round 8
(`51-REVIEW-R8.md`, IDs CR51R8-, base 7ad1ff2a72, head c1e4c2e2cc), carrying I-R2-1 (R51-85).

## R51-87, code review round 8 dispositions and the close of the review loop (developer ruling)

**The report.** Code review round 8 (`51-REVIEW-R8.md`, IDs CR51R8-, base 7ad1ff2a72, head
c1e4c2e2cc, committed e302866802) found 0 Critical, 4 Warning and 4 Info, none giving a wrong
result at HEAD:
- **CR51R8-W1:** `51-REVIEW-FIX-CHECK.py.txt` cannot see an unfixed Warning or Info of round 8 or
  later; with `51-REVIEW-R8.md` committed it still prints `PROBLEMS 0` (orchestrator re-ran it at
  e302866802).
- **CR51R8-W2:** the fix-commit rule accepts commits that fixed nothing (8dc6a8b57b, 7f3114cc83,
  f541477995 each pass); the seven committed pairs are correct.
- **CR51R8-W3:** the "quoted span" half of CR51R3-I3 was not addressed (`51-REVIEW-R4.md:67`); no
  ruling accepted it, and the 26-id list counts CR51R3-I3 as fixed.
- **CR51R8-W4:** the "list absent" and "duplicate row" self-test cases also trip the pinned-order
  check, so they do not isolate their own guards.
- **CR51R8-I1:** the check ignores the kind and status labels (the pytest test catches them).
- **CR51R8-I2:** each id's ruling comes from copies of R51-83's list, not the ruling text.
- **CR51R8-I3:** a later review re-heading an earlier Critical turns the check red with a
  misleading message (fails closed).
- **CR51R8-I4:** the review-heading tests are substring checks, accepting a heading from any past
  commit.
Also: I-R2-1 (R51-85) confirmed, wording only; the `51-REVIEW-FIX.md` line naming R7 as the newest
round is stale once R8 is committed, and no check reads it.

### R51-87, header "Round 8"

**Question as asked:** Code review round 8 found 0 Critical, 4 Warning and 4 Info. Every gap plan so far has led to a review that finds new Warnings, so the loop won't end by itself, and the 51-08 check can't see a round-8 id anyway (CR51R8-W1). The findings: W2, a fix-commit can be any commit, even the review that raised the issue (the 7 real pairs are correct); W4, two self-test cases trip a second guard too; I1-I4, label and heading checks that are weaker than they look. None gives a wrong result at HEAD. How should round 8 close?

**Options offered, in order:**

- `Accept by ruling, stop (Recommended)` -- "No new code. Accept R8's W1-W4 and I1-I4 in a ruling. Amend 51-08 Task 1 so that ids from round 8 on are satisfied by that ruling's list (a grep 51-08 can run). Carry them to the 51-11 packet as text, then go to 51-08. Ends the review loop."
- `Fix W2/W4 in 51-24` -- "Gap plan 51-24 tightens the fix-commit rule and the two self-test cases, and lists the R8 ids. Review round 9 follows, which will likely find more Warnings."
- `Hold for me` -- "Change nothing until you have read 51-REVIEW-R8.md."

**Option selected (verbatim):** "Accept by ruling, stop (Recommended)"

**Free-text notes (verbatim):** none

### R51-87, header "CR51R3-I3"

**Question as asked:** CR51R3-I3: round 4 (51-REVIEW-R4.md:67) says the 'quoted span' half of CR51R3-I3 was 'not addressed; R51-60 did not ask for it'. Nothing re-filed it and no ruling accepts it, so the 26-id list counts it as fixed. How should it be recorded?

**Options offered, in order:**

- `Accept the half, record (Recommended)` -- "Accept the unaddressed half as a residual in the same ruling, listed with the round-8 ids and carried to 51-11 as text. No code change."
- `Fix it in a gap plan` -- "Address the quoted-span half in a gap plan, which means another plan, execute and review cycle."
- `Hold for me` -- "Change nothing until you have looked."

**Option selected (verbatim):** "Accept the half, record (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.**
- **Accepted, no code change:** CR51R8-W1..W4, CR51R8-I1..I4, the unaddressed "quoted span" half of
  CR51R3-I3, and I-R2-1. The packet's 26-id list, `UNFIXED_IDS`, `UNFIXED_RULING_OF`,
  `51-REVIEW-FIX.md` and `51-REVIEW-FIX-CHECK.py.txt` are not edited; the stale "newest round R7"
  line in `51-REVIEW-FIX.md` is superseded by this ruling.
- **The review loop is closed.** No gap plan 51-24 and no review round 9 before 51-08.
- **51-08 Task 1 is amended (read with R51-81).** Its unfixed-id precondition is met when (a)
  `51-REVIEW-FIX-CHECK.py.txt` prints `PROBLEMS 0` for rounds 1-7, and (b) every Warning and Info
  id of `51-REVIEW-R8.md` appears on the list line below, checked by
  `grep -c '^\*\*Accepted from round 8 on:\*\* ' $PH/51-RULINGS-EXECUTE.md` printing `1` and, for
  each `### CR51R8-` heading id of `51-REVIEW-R8.md`, `grep -F` finding it on that line. `$NEWEST`
  is `51-REVIEW-R8.md` with `critical: 0`.
- **Carried to the 51-11 packet as text:** this ruling's list, quoted.

**Accepted from round 8 on:** CR51R8-W1, CR51R8-W2, CR51R8-W3, CR51R8-W4, CR51R8-I1, CR51R8-I2, CR51R8-I3, CR51R8-I4, CR51R3-I3 (quoted-span half), I-R2-1

## R51-88, 51-08's stop on the FIG name (developer ruling)

**The report.** 51-08 Task 1 committed the HTST-04 tick at 415664df73 (REQUIREMENTS.md alone)
after every amended precondition passed (R51-81, R51-87). In Task 2, with both freeze facts in the
ledger, `write_packet()` rendered packet line 362
`FIG newest_review_round_critical = 0 | source: ...51-REVIEW-R8.md@2fa2c3ea29 | ...`. The wave-merge
set read `1 failed, 400 passed in 467.96s`:
`test_the_committed_packet_passes_every_sweep` fails with `'assessment: assessment word: critical'`
(`tests/test_v61_closing_packet.py:811`). The FIG name is set at `tests/v61_closing_packet.py:1732`
and pinned at `tests/test_v61_closing_packet.py:994`. The line renders only once both facts are
recorded, so no earlier plan could hit it. The executor stopped under S11 and changed nothing.

### R51-88, header "FIG name"

**Question as asked:** 51-08 stopped in Task 2. Once the HTST-04 tick and the newest review round are written into the ledger, the packet renders a new line: 'FIG newest_review_round_critical = 0 | ...'. 'critical' is a banned assessment word outside quotes, so test_the_committed_packet_passes_every_sweep fails (1 failed, 400 passed). The FIG name is set in tests/v61_closing_packet.py:1732 and pinned by name in tests/test_v61_closing_packet.py:994. No earlier plan could hit this, because the line only renders once both facts are recorded. HTST-04 is already ticked (415664df73); the ledger section and re-rendered packet are uncommitted. How should it be fixed?

**Options offered, in order:**

- `Rename FIG, small gap plan (Recommended)` -- "Gap plan 51-24 renames the FIG to a name without the word, such as newest_review_round_open_c, changing the one constant and its one test pin. That is an authorized assertion change, and the sweep stays as strict as it is. Then plan-check, execute, a review limited to that diff, and 51-08 resumes at Task 2."
- `Exempt FIG lines from sweep` -- "Gap plan 51-24 makes the assessment-word sweep skip 'FIG ' lines. The test pins stay, but the sweep gets weaker for every FIG line, the same denylist-shaped change that leaked in earlier rounds."
- `Hold for me` -- "Leave the uncommitted ledger and packet as they are until you have looked."

**Option selected (verbatim):** "Rename FIG, small gap plan (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.**
- **Authorized:** gap plan 51-24 renames the FIG `newest_review_round_critical` to a name holding
  no assessment word, at `tests/v61_closing_packet.py:1732` and its pin at
  `tests/test_v61_closing_packet.py:994`, and any other occurrence of that exact name in the packet
  module, its test file or `$PH` scripts, each quoted old and new in the plan. That pin change is
  the one authorized assertion change. The sweep is not changed. 51-24 re-renders and commits the
  packet. Then plan-check, execution, and a code review limited to the 51-24 diff.
- **51-08 resumes at Task 2** after 51-24: the single-file runs, the estimate rows, the wave-merge
  set and the Task 2 commit, then Task 3.
- **Agent pick (not a developer selection), mechanics only:** the 51-08 Task 1 ledger section
  (87 lines added, holding the two freeze-fact lines) is committed now with this ruling rather
  than with Task 2; the uncommitted packet re-render is hand-restored from the executor's backup
  (sha256 b8a71f56..., equal to the HEAD blob). Until 51-24 re-renders, the committed packet is
  not the render of the committed inputs, so
  `test_the_committed_packet_is_the_render_of_the_committed_inputs` reads red at HEAD; 51-24's
  plan states this as its starting condition.

## R51-89, plan-check of gap plan 51-24 and its guard-denial steps (agent pick under the unattended instruction)

**The report.** The plan-checker passed `51-24-PLAN.md` (34bd6ca057) with 2 WARNINGs and 3 INFO.
The new name `newest_review_round_open_c` passes ASSESSMENT_WORDS and keeps the FIG_KINDS prefix
`newest_review_`; the pin at `tests/test_v61_closing_packet.py:994` is the only assertion change;
the planned sha256 values (module 92d79950..., test file ea96fe54..., packet d4676603..., 3757
lines) reproduce; GREEN leaves out the HEAD-binding test; all 17 threat rows were audited (14
mitigate, 3 accept).
- **W1:** plan lines 199-209 and T-51-313 have the executor, on a "pytest is already running"
  denial, run a PowerShell wait loop that builds the guarded tokens by concatenation so the guard's
  pattern match does not see them, then retry. No ruling authorizes that, and it is the shape the
  guard exists to catch.
- **W2:** the wait can outlast the executor's 600 s watchdog; killed after the RED render, it would
  leave the RED render on disk with no restore.
- **INFO-1:** T-51-310 cites a scratch script (the S1 command already satisfies it).
- **INFO-2:** the plan's pre-registered test-state counts were measured by the planner in-process
  with `pytest.main` after two guard denials, with a redirected temp root. That bypassed the
  guard's one-pytest rule; it is recorded here as a planner deviation. No stop condition depends on
  those counts.
- **INFO-3:** the numstat and starting state hold at 34bd6ca057.

**Agent pick (not a developer selection), under "keep going unattended through 51-23" and the
developer's later "keep going":** execute 51-24 without a re-plan, with this dispatch rule, which
replaces plan lines 199-209 and T-51-313's wait discipline:
- the executor never builds guarded tokens by concatenation, never calls `pytest.main`, and never
  waits on another session's process;
- before the first render it checks that no Python process is running
  (`ps -W | grep -ic "pytho[n]"` prints 0); if one is, it stops before any edit and reports;
- on any guard denial it stops, restores the packet per stop 8 if it has rendered, and reports;
- the orchestrator waits for other sessions' runs to end and dispatches only when the count is 0.
The executor's canonical runs are the authoritative figures (INFO-2); INFO-1 is recorded only.

## R51-90, 51-24's deviations and the orchestrator's verification (agent pick under the unattended instruction)

**The report.** 51-24 executed at ddb0fd6800 (module, test file, packet, ledger). RED: the sweep
node failed at `tests/test_v61_closing_packet.py:811` on `'assessment: assessment word: critical'`.
GREEN `5 passed`; after the commit the packet file `39 passed in 177.14s`, the gate file `38
passed`, the line-length test `8 passed`; items check `PROBLEMS 0` in three modes; fix check
`PROBLEMS 0`; B2, B3 `SELF-CHECK OK`; the four rehearsals identical to their registered output;
floor margins shard-3 361, shard-6 7. No guard denial. Deviations reported, none ruled on:
1. P0 was 54808bf96d, not the plan's dc89834497 (two planning commits between); every pinned
   figure reproduced;
2. the broad process count read 5 after B3, all another session's (`venv-cedar` and the system
   Python 3.12); this repository's count was 0 before each launch, and under R51-89 the executor
   did not wait on them;
3. Windows stdout wrote CRLF into the rehearsal output files; compared with
   `--strip-trailing-cr`, identical;
4. R51-89's denial rule never came into play;
5. its canonical counts are the authoritative figures (R51-89, INFO-2).

**Orchestrator verification at ddb0fd6800.** `git diff --numstat 54808bf96d HEAD`: module 1/1,
test file 1/1, packet 2/1, ledger 46/0; the two code hunks are exactly the planned rename. The
sha256 values match the plan (module 92d79950..., test file ea96fe54..., packet d4676603...).
`git diff --quiet` over the gate module and tests, `tests/v6_closing_packet.py`, `src`, `scripts`,
`tests/suite_shards.json` and `.gitignore` exits 0.

**Agent pick (not a developer selection), under the developer's "keep going":** accept the five
deviations. The review R51-88 requires is written as `51-24-REVIEW.md` with IDs CR5124-, not as
`51-REVIEW-R9.md`: both `51-REVIEW-FIX-CHECK.py.txt` (`REVIEW_RE`) and the packet module
(`tests/v61_closing_packet.py:1975-1978`) select review rounds by `51-REVIEW-R<n>.md`, and a new
round there would make the committed freeze fact `**Newest review round:** 51-REVIEW-R8.md` stale.
After that review, 51-08 resumes at Task 2.

## R51-91, the 51-24 review dispositions and the 51-08 resume (agent pick under the unattended instruction)

**The report.** The review of 51-24's diff (`51-24-REVIEW.md`, IDs CR5124-, scope
54808bf96d..ddb0fd6800) found 0 Critical, 1 Warning and 3 Info, none in the four changed files:
the rename is complete, the new name passes ASSESSMENT_WORDS and FIG_KINDS, the committed packet
equals `render_packet()` (d4676603..., 3757 lines), both freeze FIGs trace to their sources
(415664df73; R8 blob 2fa2c3ea29), and nothing goes red by construction later.
- **CR5124-W1:** no gate reads `51-24-REVIEW.md` (R51-90's naming), so a non-zero count there
  would leave every gate green.
- **CR5124-I1:** the name `open_c` suggests unfixed Criticals across the phase; its source counts
  the Criticals R8 reported (both 0).
- **CR5124-I2:** the second freeze FIG's value `0` is a literal that the FIG value test does not
  recompute; only `freeze_fact_problems` checks it.
- **CR5124-I3:** 51-08 Task 2's action (51-08-PLAN.md:148-162) says to add both freeze labels,
  which dc89834497 already committed; added again they duplicate and the render raises. Its "new"
  packet sha256 is now unchanged.

**Agent pick (not a developer selection), under the developer's "keep going" and following the
developer's R51-87 policy (accept by ruling, close the loop):** accept CR5124-W1 and I1-I3 with no
code change, and:
- **W1 enforcement:** 51-08 Task 2, on resuming, runs
  `grep -cx '  critical: 0' $PH/51-24-REVIEW.md` and `grep -c '^  critical: ' $PH/51-24-REVIEW.md`,
  each printing `1`, and for each `### CR5124-` heading id of `51-24-REVIEW.md` finds it with
  `grep -F` on the list line below; any failure is a stop.
- **I3:** 51-08 resumes at Task 2 without adding the two freeze-fact lines (they are committed
  once each, at dc89834497); `write_packet()` must reproduce the committed packet byte for byte
  (sha256 d4676603...), and the Task 2 commit carries no packet change.
- Carried to the 51-11 packet as text with R51-87's list.

**Accepted from the 51-24 review:** CR5124-W1, CR5124-I1, CR5124-I2, CR5124-I3

## R51-92, 51-08's deviations and the orchestrator's verification (agent pick under the unattended instruction)

**The report.** 51-08 resumed at Task 2 from 166d6ac4d5 (porcelain 268) and committed e230b42a67
(ledger, `tests/suite_estimates.json`) and a272daa2a5 (`51-TARGETED-CHECK.py.txt`, ledger). The
R51-91 W1 greps each printed 1 and found CR5124-W1, I1, I2, I3 on the accepted list;
`write_packet()` reproduced sha256 d4676603... byte for byte; the freeze-fact lines were not added
again. Rehearsal `11 passed, 27 deselected`; wave-merge set `401 passed in 475.45s`; gate file
`38 passed in 15.89s`; packet file `39 passed in 160.37s`; targeted pass
`4 failed, 2824 passed in 7880.78s (2:11:20)`; collect-only `8895 tests collected in 23.59s`. No
guard denial. Deviations reported, none ruled on:
1. the Task 2 commit carries no packet change (R51-91, CR5124-I3);
2. one rehearsal launch never started (the process-count test read non-zero at that instant, no
   output written, no denial) and was relaunched once the count read 0;
3. the harness, not the guard, refused one chained sleep; later waits used bounded loops;
4. an extra run of the three shard test files after the estimate change (`53 passed`);
5. the check was drafted in the scratchpad before the stop and written into `$PH` byte-identical;
6. carried from before the stop: a brief second interpreter process while a run was alive, an
   over-strict ASCII check in the REQUIREMENTS edit script that wrote nothing and was re-run with a
   UTF-8 check, and `<TAB>` markers in the ledger instead of literal tabs.

**Orchestrator verification at a272daa2a5.** `git show --numstat`: e230b42a67 ledger 39/0 and
estimates 4/4; a272daa2a5 ledger 60/0 and check 147/0. `git diff --quiet 166d6ac4d5 HEAD` over the
gate and packet modules and their test files, `tests/v6_closing_packet.py`, `src`, `scripts`,
`schemas`, `contracts`, `pyproject.toml`, `.gitignore`, `tests/suite_shards.json`, the packet,
STATE.md and ROADMAP.md exits 0; packet sha256 d46766034996...16ae. Re-running
`51-TARGETED-CHECK.py.txt` on the executor's output prints `UNEXPECTED []`, `ERRORS []`,
`KNOWN FAILED 4`, `PROBLEMS 0`; `--self-test` prints `SELF-TEST 9/9`. The four FAILED lines are
the two `test_demo0_summary` provenance tests and the two `test_demo0_terminal_determinism` tests.
The output's `::` count from collect-only is 8895, and each pre-registered line appears once in
`51-RED-OBSERVATIONS.md`. No Python process of this repository was running after the report.

**Agent pick (not a developer selection), under the developer's "keep going":** accept the six
deviations and commit `51-08-SUMMARY.md`. 51-09 does not start: the `.pytest-temp` cleanup
decision before it is the developer's, and 51-09 and 51-10 are the developer's EMS `!` commands.

## R51-93, the .pytest-temp decision before 51-09 (developer ruling)

**The report.** Listed read only at 118fe6e70b: `.pytest-temp` holds 1942 entries, all dated
2026-11-10 (51-08's targeted pass), 562 of them links, 0 dangling. `.gitignore:9` covers the
directory; `pyproject.toml:28` sets `--basetemp=.pytest-temp`, which pytest removes and re-creates
at each session's start. 51-09's precondition asks only that it hold no dangling junction.

### R51-93, header ".pytest-temp"

**Question as asked:** 51-08 is finished and checked (HEAD 118fe6e70b). Before 51-09, the .pytest-temp cleanup decision is yours (R51-34). Read-only listing just now: 1942 entries, all dated 2026-11-10 (from 51-08's targeted pass), 562 links, 0 dangling. .gitignore:9 covers the directory. pyproject.toml:28 sets --basetemp=.pytest-temp, and pytest deletes and re-creates that directory at the start of each session. 51-09's own precondition only requires 'no dangling junction', and that holds. What should happen to it?

**Options offered, in order:**

- `Leave it as is (Recommended)` -- "Delete nothing. It has no dangling links, it is git-ignored, and each pytest session wipes it anyway. 51-09's orchestrator re-checks it for dangling links right before your EMS command."
- `I delete it myself` -- "You remove .pytest-temp yourself (for example with `! rm -rf .pytest-temp`) before 51-09. I record that you did it and re-check before the EMS command."
- `Agent deletes it` -- "I remove the .pytest-temp directory (rm -rf on that ignored path only; no git clean). Then I confirm it is gone and that porcelain is unchanged."
- `Hold for me` -- "I stop here. You look at it first."

**Option selected (verbatim):** "Leave it as is (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** Nothing is deleted. 51-09's orchestrator re-checks `.pytest-temp` for dangling
links as part of its preconditions, immediately before showing the developer the EMS command.

## R51-94, the blocked 51-10 records commit (developer ruling)

**The report.** 51-09 ran the six shards at F `bd406f0e9961b162d44e5929153ab072d73c1c4e`;
union-check printed `PROBLEMS 1` (unexpected
`tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-34]`,
absent none); `51-SUITE-MISMATCH.md` was written from saved tool output (MISMATCH RECORD CHECK PASS
blocks 7 runs 1) and is not committed. 51-10 Task 1: EMS record 2 committed alone at
`a01c5f0331f27316d1c0d7fca064560d9a50b914` (parent F); `51-EMS-CHECK.py.txt --require-taken 2`
printed `RECORDS EQUAL`, `PROBLEMS 0`. 51-10 Task 2 (mismatch path, `measure-record` not run):
`write_packet()` re-rendered the packet; the pre-commit run of `tests/test_v61_closing_packet.py
tests/test_v61_closing_gate.py` read `2 failed, 75 passed in 175.40s`:

- `test_the_committed_packet_passes_every_sweep`: `blocks: quote SUITE-MISMATCH: git cat-file exited 128`
- `test_every_figure_traces_to_its_source`: `ems_verdict: 1c27d8c006b0adc67a394b2289b645848b77990a is
  not the blob of .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md`

Orchestrator reading (not a ruling): `_ems_figs` (`tests/v61_closing_packet.py:612`) writes
`packet46.blob_id(ems_record)` in full, while `fig_source_problems`
(`tests/test_v61_closing_packet.py:855-860`) compares `packet46.short(...)` (10 characters); the
cited blob is correct (HEAD, disk and the FIG all `1c27d8c006...`). The first failure is the
uncommitted mismatch record's blob `17bb4e550a` absent from the object store; expected, not
verified, to clear on commit.

### R51-94, header "Records fix"

**Question as asked:** 51-10's records commit is blocked. In the pre-commit run of the packet and gate tests, 2 of 77 failed. (1) test_every_figure_traces_to_its_source: a renderer defect. _ems_figs (tests/v61_closing_packet.py:612) cites the EMS record's full blob id, but the checker compares against 10-character short ids, so it can never pass. Fixing it is a one-line edit under tests/, which 51-10 forbids after F. (2) test_the_committed_packet_passes_every_sweep: the quoted mismatch record isn't committed yet, so its blob doesn't exist; this probably clears on commit but is unverified. The D51-06 mismatch (M19-34, unexpected) is a separate question, still to be asked. How should the blocked records commit be handled?

**Options offered, in order:**

- `Gap plan, new F` -- "Commit this answer to 51-RULINGS-EXECUTE.md now and stop this plan set. Plan a gap that fixes the EMS FIG blob id, then a new F, new EMS records and a re-run of all six shards (about 2.6 h or more). This also covers the diagnose-and-re-run path for M19-34 if you choose that."
- `Commit, disclose 2` -- "Make the records commit anyway, with the two failing tests disclosed as measured, and carry them to the gate. This departs from 51-10 ('a failure is a stop ... never patched'), and Task 2's verify will not read 6 passed."
- `Not ruling now` -- "Nothing is decided. The phase pauses here with Record 2 committed and the packet and mismatch record uncommitted on disk."

**Option selected (verbatim):** "Gap plan, new F"

**Free-text notes (verbatim):** none

**Disposition.** This plan set (51-10 onward) stops. No records commit is made at this F; the
re-rendered packet and `51-SUITE-MISMATCH.md` stay uncommitted on disk as measured. Next: gap
plan(s) fixing the EMS FIG blob id, then a new F, new EMS records 1 and 2 and the six shards
re-run. The D51-06 question on `M19-34` (diagnose, fix and re-run, or carry) has not been asked;
this ruling does not answer it, and it is asked before the gap plans are written.

## R51-95, the D51-06 mismatch at F bd406f0e99 (developer ruling)

**The report.** As in R51-94: union-check over the six shards at F
`bd406f0e9961b162d44e5929153ab072d73c1c4e` printed `PROBLEMS 1`, the one unexpected id being
M19-34; the measured record is `51-SUITE-MISMATCH.md` (on disk, not committed under R51-94).
Shard 1 read `1 failed, 45 passed in 10815.00s (3:00:14)`; its slowest-durations line reads
`8065.77s call ...[M19-34]`; the failure line reads `subprocess.TimeoutExpired: Command '['git',
'-C', 'C:\\temp\\standars\\hayes-verify', ..., 'cat-file', 'commit',
'42374c381fea4e51e9a962c89b46f9832bc4a472']' timed out after -1805.0940000000046 seconds`.

### R51-95, header "M19-34" (D51-06, 51-10 Task 3)

**Question as asked:** D51-06: at F bd406f0e99, the governed suite failed 14 tests: all 13 V61_EXPECTED_FAILED_IDS plus one unexpected one, tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-34] (union-check: PROBLEMS 1, absent []). That single call took 8,066 s and ended in subprocess.TimeoutExpired on a 'git cat-file commit 42374c381f' call with -1805 s left, which looks like a machine stall or sleep, though it hasn't been diagnosed. It made shard 1 take 10,815 s (the other 45 tests took about 2,750 s). A new F and a six-shard re-run are already coming under R51-94. What should be done about M19-34?

**Options offered, in order:**

- `Diagnose, fix, re-run` -- "Gap plans first diagnose M19-34 (stall or real defect) and fix it if it's a defect. The R51-94 re-run then checks whether the failed set equals the 13. No list edit."
- `Carry to the gate` -- "M19-34 is not diagnosed or fixed. If it fails again in the R51-94 re-run, the mismatch is quoted in the packet as measured and HGATE-02 stays unmet until a later run."
- `Not ruling now` -- "Nothing is decided. The gap plans cover only the R51-94 EMS FIG fix and M19-34 stays open; planning pauses until you rule."

**Option selected (verbatim):** "Diagnose, fix, re-run"

**Free-text notes (verbatim):** none

**Disposition.** Per 51-10 Task 3, committed at once; this plan set stops. The gap plans (with
R51-94's EMS FIG fix) diagnose M19-34 first, fix it only if it is a defect, then a new F, new EMS
records and the six shards re-run; `V61_EXPECTED_FAILED_IDS` is not edited. Nothing was re-run or
edited before this record.

## R51-96..98, gap-plan design forks after R51-94 and R51-95 (developer rulings)

Asked 2026-11-10 in one call of the orchestrator's own `AskUserQuestion` during
`/gsd-plan-phase 51 --gaps`, after the orchestrator read `freeze_commit` and `freeze_commit_from`
(`tests/v61_closing_gate.py:1651-1679`) and the record path constants (`:1618-1620`). The first
option of each question carried "(Recommended)", the orchestrator's recommendation.

### R51-96, header "Pass-1 aside"

**Question as asked:** Pass-1 records (from old F bd406f0e99): 51-EMS-RECORD.md now holds Records 1 and 2 at the old F, and 51-SUITE-MISMATCH.md plus the re-rendered packet sit uncommitted on disk. The gate code reads F from whatever measurement or mismatch record is committed at the canonical path, and the EMS check expects one F per file. How should the pass-1 records be handled before the new F?

**Options offered, in order:**

- `Rename pass-1 aside (Recommended)` -- "Commit the pass-1 mismatch record as 51-SUITE-MISMATCH-PASS-1.md and copy the EMS records to 51-EMS-RECORD-PASS-1.md. Reset 51-EMS-RECORD.md to its unperformed skeleton and restore the packet to HEAD. No gate-code paths change, and 51-09..51-11 re-run unchanged at the new F."
- `Discard pass-1 on disk` -- "Delete the uncommitted mismatch record and restore the packet. Reset 51-EMS-RECORD.md to its skeleton; the old records survive only in git history (a01c5f0331). The measured pass-1 mismatch is then never committed."
- `Make paths per-pass` -- "Change the gate and packet modules so record paths carry a pass number. A larger code change under tests/, with more review exposure before the new F."

**Option selected (verbatim):** "Rename pass-1 aside (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** The gap set commits the pass-1 mismatch record as `51-SUITE-MISMATCH-PASS-1.md`, copies the EMS records to `51-EMS-RECORD-PASS-1.md`, resets `51-EMS-RECORD.md` to its unperformed skeleton and restores the packet to HEAD, all before the new F; gate-code record paths are unchanged.

### R51-97, header "M19-34 call"

**Question as asked:** M19-34 diagnosis (R51-95 says fix only if it is a defect). Once the gap plan has its evidence (a targeted run of the single test, timing, and the code path behind the git cat-file timeout with -1805 s left), who decides whether it is a defect or a stall?

**Options offered, in order:**

- `Developer checkpoint (Recommended)` -- "A blocking checkpoint:decision shows you the evidence. You rule defect (a fix plan follows) or stall (no code change). Nothing is fixed before your ruling."
- `Orchestrator decides` -- "The orchestrator classifies it from the evidence and proceeds. A defect gets fixed in the same gap set; a stall gets no change. Recorded as an agent pick."

**Option selected (verbatim):** "Developer checkpoint (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** The gap set holds a blocking `checkpoint:decision` on the M19-34 evidence; nothing is fixed before the developer rules defect or stall.

### R51-98, header "51-09 check"

**Question as asked:** 51-09 Task 3's acceptance line 'git diff --quiet F -- scripts tests' compares F with the working tree, so it printed EXIT=1 on the four pre-existing Wave 2D/demo3 edits (N0). Should the gap set correct that line before 51-09 runs again?

**Options offered, in order:**

- `Amend line-neutrally (Recommended)` -- "Change it to 'git diff --quiet F HEAD -- scripts tests' plus porcelain N0, editing only that line so no cited line numbers shift."
- `Leave it, report again` -- "Keep the plan text as is. The re-run will print EXIT=1 again for the same four paths, and that gets reported as known."

**Option selected (verbatim):** "Amend line-neutrally (Recommended)"

**Free-text notes (verbatim):** none

**Disposition.** The gap set replaces only that acceptance line of 51-09 Task 3 with `git diff --quiet F HEAD -- scripts tests` plus porcelain N0, keeping the line count unchanged.

## R51-99, gap-plan forks F1, F5, F2, F4, F3 and the run order (developer rulings)

Raised by the gap planner (F1-F4) and the plan-checker (F5 from its B3, run order from its W2) over
51-25..51-30. Asked in two calls of the orchestrator's own `AskUserQuestion`; no option carried a
preference. Each ruling has its own heading below.

### R51-99, header "F1 FIG fix"

Asked in call 1 (2026-11-10).

**Question as asked:** F1 (before 51-26): R51-94 named only the EMS FIG blob id. The same full-id defect is in _measured_figs (tests/v61_closing_packet.py:534, the MEASURED/equal path), and fixing both changes two existing expected values in tests/test_v61_closing_packet.py: line 312 'blob = packet46.blob_id(measured_json...)' and line 450 'ident = packet46.blob_id(record)'. Under S11 changing an existing expected value is a stop unless authorized. What is authorized?

**Options offered, in order:**

- `Both renderers + both values` -- "Fix :534 and :612 to cite short ids, and change the expected values at :312 and :450 to match. Without the :534 fix, the equal path is blocked the same way the mismatch path was (G1)."
- `EMS only (:612)` -- "Fix only what R51-94 named. On the equal path, the records commit is then predicted to fail test_every_figure_traces_to_its_source again."
- `Not ruling now` -- "51-26 does not start; the gap set pauses after 51-25."

**Option selected (verbatim):** "Both renderers + both values"

**Free-text notes (verbatim):** none

**Disposition.** 51-26 fixes `tests/v61_closing_packet.py:534` and `:612` to cite short blob ids and changes the expected values at `tests/test_v61_closing_packet.py:312` and `:450` to match; S11 is satisfied for exactly those two values.

### R51-100, header "F5 porcelain"

Asked in call 1 (2026-11-10).

**Question as asked:** F5 (checker B3, before 51-25): R51-98 amends 51-09 line 186 to 'git diff --quiet F HEAD -- scripts tests' plus porcelain N0 on 'either path'. On the mismatch path, 51-09 Task 3 leaves '?? 51-SUITE-MISMATCH.md' uncommitted, so porcelain is N0+1 and the new line would fail falsely. How should the porcelain clause read?

**Options offered, in order:**

- `N0, or N0+1 with mismatch` -- "Equal path: N0. Mismatch path: N0+1, where the one extra is exactly '?? 51-SUITE-MISMATCH.md'. Still a single line, so the edit stays line-neutral."
- `Drop the porcelain clause` -- "Line 186 keeps only 'git diff --quiet F HEAD -- scripts tests' exits 0; the porcelain count is checked elsewhere in 51-09 (Task 2)."
- `Not ruling now` -- "51-25 does not start."

**Option selected (verbatim):** "N0, or N0+1 with mismatch"

**Free-text notes (verbatim):** none

**Disposition.** The R51-98 replacement of 51-09 line 186 reads porcelain N0 on the equal path and N0+1 on the mismatch path, the one extra being exactly `?? 51-SUITE-MISMATCH.md`; still one line.

### R51-101, header "F2 51-08 refs"

Asked in call 1 (2026-11-10).

**Question as asked:** F2 (before 51-09 re-runs): 51-09 line 86 says the last commit 'names 51-08's SUMMARY commit', and Task 2 checks 'the pre-registered count' from 51-08's ledger (8895 at the old F). After the gap set, these should point to 51-30's SUMMARY and 51-30's re-registered count. How?

**Options offered, in order:**

- `Amend line-neutrally` -- "Replace the 51-08 references in 51-09 with their 51-30 equivalents, one line each, with a line-count and changed-index verify. Committed before the new F."
- `Rule the reading only` -- "Leave the text. This ruling records that, for the pass-2 run, '51-08' in those lines means 51-30's SUMMARY commit and re-registered count."
- `Not ruling now` -- "51-30 stops at its precondition."

**Option selected (verbatim):** "Amend line-neutrally"

**Free-text notes (verbatim):** none

**Disposition.** The 51-08 references in 51-09 that bind the pass-2 run are replaced one line each with their 51-30 equivalents, under a line-count and changed-index verify, committed before the new F.

### R51-102, header "F4 line 224"

Asked in call 1 (2026-11-10).

**Question as asked:** F4 (before 51-09): 51-09's threat row T-51-66 (line 224) still quotes the working-tree command 'git diff --quiet F -- scripts tests'. R51-98 named only line 186. Amend line 224 the same way?

**Options offered, in order:**

- `Amend line 224 too` -- "Line-neutral replacement with 'git diff --quiet F HEAD -- scripts tests', matching line 186."
- `Leave line 224` -- "Keep the row as written. It is a threat-row description; the executable check is line 186."
- `Not ruling now` -- "51-30 stops at its precondition."

**Option selected (verbatim):** "Amend line 224 too"

**Free-text notes (verbatim):** none

**Disposition.** 51-09 line 224 (T-51-66) is replaced line-neutrally to quote `git diff --quiet F HEAD -- scripts tests`.

### R51-103, header "F3 pre-commit"

Asked in call 2 (2026-11-11).

**Question as asked:** F3 (51-10 Task 2, mismatch path): 51-10 requires the packet and gate tests to read 0 failed BEFORE the records commit. The quote-blocks sweep reads the quoted mismatch record from git, so before its commit it fails by construction. Predicted: 1 failed, 78 passed before the commit and 79 passed after. 51-28's clone rehearsal will measure this before the new F. How should 51-10 handle it?

**Options offered, in order:**

- `Allow that one, if rehearsed` -- "Amend 51-10 line-neutrally: before the commit, 0 failed except exactly the quote-blocks sweep failure on the uncommitted mismatch blob, and only if 51-28 measured that it clears after the commit. After the commit, all tests must pass (Task 2's verify)."
- `Run tests after commit only` -- "Amend 51-10 so the full packet and gate run happens right after the records commit. Any failure there is a stop shown to you, never patched."
- `Decide after 51-28` -- "Ask again with 51-28's measured numbers before 51-30 freezes."
- `Not ruling now` -- "51-30 stops at its precondition."

**Option selected (verbatim):** "Allow that one, if rehearsed"

**Free-text notes (verbatim):** none

**Disposition.** 51-10 is amended line-neutrally: on the mismatch path the pre-commit run may show exactly the quote-blocks sweep failure on the uncommitted mismatch blob, and only if 51-28 measured that it clears after the commit; any other failure is a stop, and the post-commit verify must pass in full.

### R51-104, header "Run order"

Asked in call 2 (2026-11-11).

**Question as asked:** W2 (dispatch order): 51-09..51-11 are waves 9-11 and have no SUMMARY; the gap plans are waves 21-26. A plain /gsd-execute-phase 51 would run 51-09 before the pass-1 aside. How should the order be fixed without editing 51-09..11's frontmatter (R51-96 says they re-run unchanged)?

**Options offered, in order:**

- `Gaps first, then by id` -- "Run 51-25..51-30 with --gaps-only, then dispatch 51-09, 51-10 and 51-11 explicitly by id after 51-30's SUMMARY. 51-30's objective states this."
- `Edit 51-09..11 depends_on` -- "Make 51-09 depend on 51-30 in its frontmatter (a line-neutral edit), so a plain execute-phase orders it correctly."
- `Not ruling now` -- "Execution waits."

**Option selected (verbatim):** "Gaps first, then by id"

**Free-text notes (verbatim):** none

**Disposition.** 51-25..51-30 run with `--gaps-only`; 51-09, 51-10 and 51-11 are then dispatched explicitly by id after 51-30's SUMMARY; 51-30's objective states this.

## R51-105, the M19-34 defect or stall question (developer ruling, R51-97)

**The report.** 51-27 Task 1: the developer selected `I ran them` for the keep-awake step; a read-only
`powercfg /query` afterwards read AC sleep and AC display-off `0x00000000`. 51-27 Task 2 committed
`51-M19-34-EVIDENCE.md` at 562c3a4e76 (EVIDENCE RECORD CHECK PASS 6): at D
`14c1f86c4d965ac48054f725118589ca679eb79e` the targeted run read `1 passed in 231.17s (0:03:51)`,
call 230.81 s, and the Kernel-Power check printed `no Kernel-Power 506/507 events between
2026-11-11 11:47:34 and 2026-11-11 11:51:26`. No option carried a preference.

### R51-105, header "M19-34 ruling"

**Question as asked:** R51-97: is the M19-34 failure at old F a defect to fix before the re-run, or a stall of the machine? Evidence (51-M19-34-EVIDENCE.md, 562c3a4e76): at D 14c1f86c4d, with AC sleep and display set to never, the targeted run of M19-34 alone read '1 passed in 231.17s (0:03:51)' (call 230.81 s), with no Kernel-Power 506/507 events in its window 11:47:34-11:51:26. The G3 prediction was a pass in 350-470 s. At old F: an 8,065.77 s call ending in TimeoutExpired on a 30 s per-call 'git cat-file commit 42374c381f' with -1805 s left, inside the standby interval 18:26:12 -> 18:56:57 (1,845 s). Call path: _kill_m19_34 -> test_a_required_field_that_is_null_is_refused_unless_null_is_permitted -> run_summary -> demo0_summary.main -> build_summary -> measure_counters -> walk_milestone_commits -> _read_commit_parents -> stream_git_object_provider._run_git (timeout 30).

**Options offered, in order:**

- `Defect` -- "A gap plan written after this ruling fixes the cause before the new F, and the re-run then measures the fixed code. Costs one more plan, its plan-check, execution and review before the rehearsal and the re-freeze."
- `Stall` -- "No code change; the gap set continues to the 51-28 rehearsal, the 51-29 review and the 51-30 re-freeze. If M19-34 fails again in the re-run, D51-06 applies again at the new F."
- `Not ruling now` -- "Nothing is decided by inference. The gap set pauses at 51-27: no rehearsal, review or new F."

**Option selected (verbatim):** "Defect"

**Free-text notes (verbatim):** none

**Disposition.** Per 51-27 Task 3, a fix gap plan (51-31, the next free number) is planned after
this ruling, plan-checked, executed and added to 51-29's review list; 51-28 starts only after that
plan's SUMMARY is committed. Nothing in `src`, `tests` or `scripts` changed before or with this
record. The ruling names M19-34 a defect; what the defect is, and its fix, are not ruled here.

## R51-106, which M19-34 defects the fix plan targets (developer ruling, after R51-105)

**The report.** After R51-105 ("Defect"), the developer asked for defect options to rule on. A
read-only gsd-planner analysis proposed four; the orchestrator re-checked its key claims in code and
output: `time.get_clock_info('monotonic')` reports `implementation='GetTickCount64()'` and
`subprocess._time` is `time.monotonic`; `stream_git_object_provider._run_git` has no `try` around
`subprocess.run` (timeout at :210); `demo0_summary.main` catches only `Demo0SummaryRefusedError` and
`Demo0SummaryInvalidError`; the old failure is in the unmutated leg
(`tests/test_demo0_summary_mutation_kills.py:947`); the shard-1 traceback shows
`<Popen: returncode: 0 ...>`. Asked as one multi-select question; no option carried a preference.

### R51-106, header "Defect pick"

**Question as asked:** R51-105 ruled M19-34 a Defect. Which defect(s) should fix plan 51-31 target? Mechanics, checked in code: the 30 s per-call git timeout (stream_git_object_provider._run_git:203-211) runs on time.monotonic = GetTickCount64, which counts standby. The old call spent about 8,019 of 8,066 s in standby. git likely exited 0 (repr shows returncode 0); only the final handle poll lost. The TimeoutExpired escaped demo0_summary.main as a traceback (it catches only its two refusal errors). Variants left out: changing the stream provider itself breaks the TARGET-02 byte pin (b2abf6084a) and override 9. Dropping the per-parent merge-base could make the two S13 timeout ids start passing, which would fail the V61 union check. Pick one or more; choose Other to type 'Not ruling now' or your own reading.

**Options offered, in order (multi-select):**

- `Suspend-blind git timeout` -- "src/, demo0_summary.py seam only (~20-40 lines): _read_commit_parents and _is_ancestor_of re-issue the same read-only git call a bounded number of times on TimeoutExpired. The pinned provider is untouched. Tolerates a bounded number of suspensions; demo0_git_reader calls in the same build still refuse under standby."
- `Walk timeout escapes unnamed` -- "src/, demo0_summary.py only: a walk timeout becomes a named refusal (exit 6) instead of an escaping traceback. Reclassifies the failure without preventing it: M19-34 would still fail under standby, as an AssertionError."
- `Harness treats env as failure` -- "tests/ only: the mutation-kill harness, or _kill_m19_34 alone, retries a killer leg a bounded number of times on TimeoutExpired. No product change; every other milestone-walking test stays exposed. Each retry adds ~230 s."
- `Whole-history walk per build` -- "src/, small: memoize _default_walk per (root, head, baseline) within a process, so repeat builds skip the 2,961-commit walk (~218 s each). Shrinks exposure without removing it; shifts shard seconds. The first walk in a process is still fully exposed."

**Option selected (verbatim):** "Suspend-blind git timeout, Walk timeout escapes unnamed, Harness treats env as failure, Whole-history walk per build"

**Free-text notes (verbatim):** none

**Disposition.** All four selected. Fix planning (51-31 onward) covers all four, each in the form its
option text names: the demo0_summary seam retry (not the pinned stream provider), the named walk
refusal, the bounded killer-leg retry on TimeoutExpired, and the in-process memo of `_default_walk`.
The excluded variants stay excluded: no change to `stream_git_object_provider.py` (TARGET-02 pin
b2abf6084a, override 9) and no removal of the per-parent merge-base (S13 ids, V61 union check).
`V61_EXPECTED_FAILED_IDS` is never edited (R51-95). Nothing in `src`, `tests` or `scripts` changed
before or with this record.

## R51-107, the R51-106 fix 3 placement (developer ruling)

Raised by the fix planner for 51-31..51-34 after R51-106; asked in one call of the orchestrator's
own `AskUserQuestion` with R51-107..R51-109; no option carried a preference.

### R51-107, header "Fix 3 place"

**Question as asked:** R51-106 fix 3: where should the killer-leg retry live?

**Options offered, in order:**

- `Harness-wide` -- "The six killer() calls of test_every_declared_mutant_is_killed_by_its_named_control (:931, :934, :942, :944, :947, :949) become _run_leg(killer), line-neutral. This authorizes those six existing lines under S11. Every walking killer is covered."
- `_kill_m19_34 only` -- "Only _kill_m19_34's body (:565-568) changes, line-neutral; the generic test is untouched. M19-19..M19-26 and M19-33 stay exposed to a standby timeout."

**Option selected (verbatim):** "Harness-wide"

**Free-text notes (verbatim):** none

**Disposition.** 51-33 changes the six `killer()` calls of `test_every_declared_mutant_is_killed_by_its_named_control` (`:931, :934, :942, :944, :947, :949`) to `_run_leg(killer)`, line-neutral; S11 is satisfied for exactly those six lines.

## R51-108, the R51-106 fix 3 retry key (developer ruling)

Raised by the fix planner for 51-31..51-34 after R51-106; asked in one call of the orchestrator's
own `AskUserQuestion` with R51-107..R51-109; no option carried a preference.

### R51-108, header "Fix 3 key"

**Question as asked:** Which failures count as an environmental timeout for that retry?

**Options offered, in order:**

- `Raw and walk refusal` -- "A raw TimeoutExpired, or the WALK_GIT_TIMEOUT refusal from 51-31. A demo0_git_reader timeout (the IN-05 'TimeoutExpired: ' text inside a refusal such as HAYES_REPOSITORY_UNRESOLVED) is not retried, and in an inert M19-34 mutated leg it could still read as a kill, as it can today."
- `Also git-reader text` -- "Also retries when the failure text contains 'TimeoutExpired: ', which closes that path too. It adds one test (collected 8918, targeted pass 2847)."

**Option selected (verbatim):** "Raw and walk refusal"

**Free-text notes (verbatim):** none

**Disposition.** The retry keys on a raw `TimeoutExpired` or the `WALK_GIT_TIMEOUT` refusal only; a `demo0_git_reader` timeout inside another refusal is not retried, and that residual path is disclosed, not closed. Predicted collected count 8917, targeted pass `4 failed, 2846 passed` (to be measured in 51-34 and 51-30).

## R51-109, how 51-28..51-30 wait for 51-31..51-34 (developer ruling)

Raised by the fix planner for 51-31..51-34 after R51-106; asked in one call of the orchestrator's
own `AskUserQuestion` with R51-107..R51-109; no option carried a preference.

### R51-109, header "Fix order"

**Question as asked:** R51-105 named one fix plan, and 51-28 checks 'the fix plan its disposition names'; R51-106 made it 51-31..51-34, and 51-28..51-30 share waves 24-26 with them. How should 51-28..51-30 wait?

**Options offered, in order:**

- `Amend and re-wave` -- "51-34 Task 2 edits line-neutrally: 51-28 :5 wave 28, :6 depends_on 51-34, :43 names 51-31..51-34; 51-29 :5 wave 29; 51-30 :5 wave 30, :72 the new targeted count, :135 names 51-31..51-34. Then --gaps-only runs as R51-104 says."
- `Amend text, run by id` -- "Only 51-28 :43 and 51-30 :72 and :135 are edited. 51-28, 51-29 and 51-30 are then dispatched by id."
- `Rule the reading only` -- "No planning edit. The ruling records that 'the fix plan' means 51-31..51-34 and that 2826 reads as 2826 plus the added tests. Dispatch by id."

**Option selected (verbatim):** "Amend and re-wave"

**Free-text notes (verbatim):** none

**Disposition.** 51-34 Task 2 makes exactly the listed line-neutral edits to 51-28 (:5, :6, :43), 51-29 (:5) and 51-30 (:5, :72, :135); afterwards `--gaps-only` orders 51-28..51-30 after 51-34, and 51-09..51-11 still follow by id (R51-104). Until 51-34 Task 2 is committed, 51-31..51-34 are dispatched by explicit id, never by `--gaps-only`.

## R51-110, the R51-106 fix 2 scope (developer ruling)

Raised by the plan-checker over 51-31..51-34 (round 1); asked in one call of the orchestrator's
own `AskUserQuestion` with R51-110..R51-111; no option carried a preference.

### R51-110, header "Fix 2 scope"

**Question as asked:** R51-106 fix 2 reads 'a walk timeout becomes a named refusal (exit 6) instead of an escaping traceback.' 51-31 converts timeouts only in _read_commit_parents and _is_ancestor_of (the two functions fix 1 names). Two more git calls can still let a raw TimeoutExpired escape main: (a) repository_root_confirmed, called at the top of _default_walk (demo0_summary.py:1271), and (b) anchor_status in measure_pushes (:479, :491), which sits beside the walk rather than in it. Which calls does fix 2 cover?

**Options offered, in order:**

- `Walk incl. root check` -- "Also wrap repository_root_confirmed in _default_walk to raise the WALK_GIT_TIMEOUT refusal, with a test and an in-memory load-bearing leg. anchor_status stays as is, disclosed as an accepted residual."
- `Walk, root and anchor` -- "Also wrap repository_root_confirmed and both anchor_status calls in measure_pushes, each with a test and a leg. Wider src change, and every git call on the counters path becomes a named refusal."
- `Only the two named` -- "Keep 51-31 as written: only _read_commit_parents and _is_ancestor_of. repository_root_confirmed and anchor_status stay exposed, disclosed as accepted residuals (T-51-142)."

**Option selected (verbatim):** "Walk incl. root check"

**Free-text notes (verbatim):** none

**Disposition.** 51-31 also converts a `TimeoutExpired` from `repository_root_confirmed` in `_default_walk` into the `WALK_GIT_TIMEOUT` refusal, with a test and an in-memory load-bearing leg. `anchor_status` in `measure_pushes` stays as is and is disclosed as an accepted residual.

## R51-111, the 51-29 review surface after the fix plans (developer ruling)

Raised by the plan-checker over 51-31..51-34 (round 1); asked in one call of the orchestrator's
own `AskUserQuestion` with R51-110..R51-111; no option carried a preference.

### R51-111, header "Review scope"

**Question as asked:** 51-29's code review surface is derived from the fix plans' files_modified. It now pulls in 51-RED-OBSERVATIONS.md (a 3,295-line evidence ledger, also edited by 51-26) and 51-28/29/30-PLAN.md (edited line-neutrally by 51-34). How should the review treat them?

**Options offered, in order:**

- `Code and plans, no ledger` -- "51-29 reviews the code files, the build-check script and the three amended plan lines; the ledger's appended sections are excluded from the review surface (they are tool-output records)."
- `Everything mechanical` -- "Keep the mechanical surface as derived, ledger included; the reviewer reads the ledger's 51-26 and 51-31..51-34 sections."

**Option selected (verbatim):** "Code and plans, no ledger"

**Free-text notes (verbatim):** none

**Disposition.** 51-29's review surface excludes `51-RED-OBSERVATIONS.md`; it covers the code files, the build-check script and the amended 51-28/29/30 plan lines.

## R51-112, the 51-28 rehearsal verdict FAIL (developer instruction)

**The report.** 51-28 Task 2 ran `51-28-REHEARSAL.py.txt` (driver committed at b94182cbb8) over two
`git clone --local` copies at `b94182cbb826464c2045c6ed9103174379288424`; it printed `REHEARSAL FAIL`
(exit 1). Measured by the orchestrator from the saved outputs (read only, nothing committed):

- Both legs: `freeze_commit() == F' True`, `committed_ruling_problems() []`, `packet equals render True`,
  R' chain `ruling_commit_problems []`, `R' rehearsal_problems count 25`; EQUAL leg union-check
  `PROBLEMS 0` (failed 13), measure-record `RECORD pass 1 collected 8895` and `CEILING shard-1`.
- `tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants` failed in
  every run (pre-commit, post-commit, ruled; both legs) with `hayes_verify resolved outside the
  repository root: C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`: in a clone the
  editable install imports this worktree's `src` (the plan's stated clone limitation).
- `tests/test_v61_closing_gate.py::test_the_record_at_head_carries_no_mark_of_a_rehearsal` failed under
  R' (as designed) but the driver printed it `UNEXPLAINED`: in the `-vv` full diff pytest wraps each
  problem string across two lines (`...the rehearsal's '` / `'date'`), so a per-item suffix match fails.
- G2: MISMATCH pre-commit `2 failed, 77 passed` (the quote-blocks sweep test and the selfkey test);
  post-commit `1 failed, 78 passed` (selfkey only), so the sweep failure cleared after the commit; the
  driver nonetheless printed `G2 CLEARS AFTER COMMIT no`, because it requires post-commit 0 failed.
- Outputs kept under `<SP>/r51-28-clones` (orchestrator scratchpad); not deleted.

The orchestrator offered two routes: a gap plan fixing the driver and a re-run, or recording the run
as measured with developer rulings on G2 and the two failures.

### R51-112, developer instruction typed in the main session

**Instruction (verbatim):** "plan a gap plan to fix the driver and re-run"

**Disposition.** A gap plan (51-35) fixes `51-28-REHEARSAL.py.txt` so that (a) the selfkey import-root
failure is handled as a named clone limitation rather than counted against the verdict, without
hiding any other failure, and (b) problem items are matched across `-vv` line wraps; then 51-28
Task 2 is re-run with a fresh clones directory. No gate, packet, src or test file changes under this
instruction. The first run's outputs stay as measured and are cited in the ledger.

## R51-113, the 51-35 route for the selfkey import-root failure (developer ruling)

Raised by the 51-35 planner: the disposition text of R51-112 was the orchestrator's wording, and a
planning measurement (a throwaway clone with `PYTHONPATH=<clone>/src`: the packet and gate files read
`79 passed in 168.67s`) showed a second route. Asked in one call of the orchestrator's own
`AskUserQuestion`; no option carried a preference.

### R51-113, header "51-35 route"

**Question as asked:** R51-112's disposition (a) says the selfkey import-root failure is "handled as a named clone limitation". A planning measurement shows that binding each clone to its own src (PYTHONPATH) removes the failure: the two files read '79 passed' in a clone. Which route does 51-35 take?

**Options offered, in order:**

- `Clone imports its src` -- "Every clone subprocess runs with PYTHONPATH=<clone>/src; the driver refuses a leg whose hayes_verify is not the clone's. No failure is excused, and G2 'yes' requires POST-COMMIT 0 failed. The selfkey test (the store import-closure gate) runs for real in the rehearsal."
- `Named clone limitation` -- "The clone keeps importing this worktree's src. The selfkey failure is excused only when its whole section holds that single 'resolved outside the repository root' assertion naming this worktree's src. G2 'yes' then means '0 failed apart from the named clone limitation'. The selfkey test is never exercised in the rehearsal."

**Option selected (verbatim):** "Named clone limitation"

**Free-text notes (verbatim):** none

**Disposition.** 51-35 keeps the clones importing this worktree's `src`. The driver excuses the
selfkey failure only when the failing test's whole section holds that single `resolved outside the
repository root` assertion naming this worktree's `src`; any other content in that section, or any
other failure, counts against the verdict. G2 `yes` means 0 failed apart from that named clone
limitation. The selfkey test is not exercised in the rehearsal; it runs for real at F in this worktree.

## R51-114, CR5129-W1 disposition (developer ruling, 51-29 Task 2)

Finding CR5129-W1 of `51-29-REVIEW.md` (committed f1efdff109; round 1, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (four findings per call); no option
carried a preference.

### R51-114, header "CR5129-W1"

**Question as asked:** CR5129-W1 (src/hayes_verify/demo0_summary.py:1315-1329, :1306): the walk memo key's docstring claims it covers every name the walk reaches, but it omits _require_walk_sha, _WALK_COMMIT_SHA_RE, WALK_GIT_TIMEOUT_ATTEMPTS, _WALK_GIT_TIMEOUT_ERRORS and the provider's ALLOWED_GIT_VERBS, GIT_CONFIG_OVERRIDES, GIT_SUBPROCESS_TIMEOUT_SECONDS, _git_env/os.environ. The memo is process-wide and never cleared, so changing one of these can silently return an earlier walk. Mutants are only partly guarded (_WALK_PATH_SYMBOLS); no current test is affected; no 51-09..11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan widens the key or corrects the docstring, then another review round and a rehearsal re-run before 51-30."
- `Accept, recorded` -- "No code change; the finding is recorded as accepted (T-51-152 already accepts the unkeyed bindings)."
- `Not ruling now` -- "The gap set pauses before 51-30."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129-W1 is fixed before the new F by a further gap plan written after this ruling;
then another review round on that plan's diff (`51-29-REVIEW-R2.md`, ids `CR5129R2-`), and a
51-28 driver re-run at the new HEAD, before 51-30.

## R51-115, CR5129-W2 disposition (developer ruling, 51-29 Task 2)

Finding CR5129-W2 of `51-29-REVIEW.md` (committed f1efdff109; round 1, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (four findings per call); no option
carried a preference.

### R51-115, header "CR5129-W2"

**Question as asked:** CR5129-W2 (51-28-REHEARSAL.py.txt:79, :776-777): the rehearsal driver hardcodes N0 = 268, so it cannot be re-run while the porcelain count differs (an uncommitted review file made it 269). The recorded G2 'yes' stands; 51-10 reads only that recorded line; no 51-09..11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan makes the count a parameter or derives it, then a review round and a rehearsal re-run before 51-30."
- `Accept, recorded` -- "No change; recorded as accepted. A future re-run is made from a clean tree."
- `Not ruling now` -- "The gap set pauses before 51-30."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129-W2 is fixed before the new F by a further gap plan written after this ruling;
then another review round on that plan's diff (`51-29-REVIEW-R2.md`, ids `CR5129R2-`), and a
51-28 driver re-run at the new HEAD, before 51-30.

## R51-116, CR5129-I1 disposition (developer ruling, 51-29 Task 2)

Finding CR5129-I1 of `51-29-REVIEW.md` (committed f1efdff109; round 1, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (four findings per call); no option
carried a preference.

### R51-116, header "CR5129-I1"

**Question as asked:** CR5129-I1 (demo0_summary.py:1309-1312, :1352): _copy_walk is a shallow dict copy. On the real path every walk value is a tuple, so nothing mutable leaks through the memo; the claim fails only if the walk function is replaced by one returning lists. No 51-09..11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan deep-copies or asserts immutability, then a review round and a rehearsal re-run."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-30."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129-I1 is fixed before the new F by a further gap plan written after this ruling;
then another review round on that plan's diff (`51-29-REVIEW-R2.md`, ids `CR5129R2-`), and a
51-28 driver re-run at the new HEAD, before 51-30.

## R51-117, CR5129-I2 disposition (developer ruling, 51-29 Task 2)

Finding CR5129-I2 of `51-29-REVIEW.md` (committed f1efdff109; round 1, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (four findings per call); no option
carried a preference.

### R51-117, header "CR5129-I2"

**Question as asked:** CR5129-I2 (tests/test_demo0_summary_mutation_kills.py:1146-1152): _is_environmental_timeout matches the WALK_GIT_TIMEOUT token anywhere in the error text. Safe (a timeout never counts as a kill), but a genuine failure mentioning the token is reported as a persisted timeout, which can mislead triage. No 51-09..11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan narrows the match, then a review round and a rehearsal re-run."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-30."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129-I2 is fixed before the new F by a further gap plan written after this ruling;
then another review round on that plan's diff (`51-29-REVIEW-R2.md`, ids `CR5129R2-`), and a
51-28 driver re-run at the new HEAD, before 51-30.

## R51-118, CR5129-I3 disposition (developer ruling, 51-29 Task 2)

Finding CR5129-I3 of `51-29-REVIEW.md` (committed f1efdff109; round 1, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (four findings per call); no option
carried a preference.

### R51-118, header "CR5129-I3"

**Question as asked:** CR5129-I3 (51-28-REHEARSAL.py.txt:98-104, :210, :309-358, :475): the recorded G2 'yes' rests on two things the rehearsal did not prove: M19-34 was substituted FAILED->PASSED in the shard-1 input, and the selfkey test was excused as the named clone limitation (never shown passing after the commit). Both are disclosed and bounded. No 51-09..11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan addresses it, then a review round and a rehearsal re-run."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-30."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129-I3 is fixed before the new F by a further gap plan written after this ruling;
then another review round on that plan's diff (`51-29-REVIEW-R2.md`, ids `CR5129R2-`), and a
51-28 driver re-run at the new HEAD, before 51-30.

## R51-119, CR5129-I4 disposition (developer ruling, 51-29 Task 2)

Finding CR5129-I4 of `51-29-REVIEW.md` (committed f1efdff109; round 1, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (four findings per call); no option
carried a preference.

### R51-119, header "CR5129-I4"

**Question as asked:** CR5129-I4 (51-28-REHEARSAL.py.txt:443-453): the rehearsal classifier counts an item as explained if it merely ends with a template's fixed suffix. No 51-09..11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan tightens the match, then a review round and a rehearsal re-run."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-30."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129-I4 is fixed before the new F by a further gap plan written after this ruling;
then another review round on that plan's diff (`51-29-REVIEW-R2.md`, ids `CR5129R2-`), and a
51-28 driver re-run at the new HEAD, before 51-30.

## R51-120, CR5129-I5 disposition (developer ruling, 51-29 Task 2)

Finding CR5129-I5 of `51-29-REVIEW.md` (committed f1efdff109; round 1, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (four findings per call); no option
carried a preference.

### R51-120, header "CR5129-I5"

**Question as asked:** CR5129-I5 (51-31-BUILD-CHECK.py.txt:72-77, :123-133, :102-113): in --double mode the second build's walk comes from the memo, so 'equal' does not show two independent walks agree; its git diff call also inherits the caller's environment (an exported GIT_DIR could redirect it). No 51-09..11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan addresses it, then a review round and a rehearsal re-run."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-30."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129-I5 is fixed before the new F by a further gap plan written after this ruling;
then another review round on that plan's diff (`51-29-REVIEW-R2.md`, ids `CR5129R2-`), and a
51-28 driver re-run at the new HEAD, before 51-30.

## R51-121, CR5129-I6 disposition (developer ruling, 51-29 Task 2)

Finding CR5129-I6 of `51-29-REVIEW.md` (committed f1efdff109; round 1, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (four findings per call); no option
carried a preference.

### R51-121, header "CR5129-I6"

**Question as asked:** CR5129-I6 (51-29-PLAN.md:92): the REVIEW SURFACE check globs 51-3[1-9]-PLAN.md, wider than the 51-31..51-35 scope its prose states; a future 51-36..51-39 plan could make it fail on re-run. Correct at 73ea3f787c. No 51-09..11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan narrows the glob line-neutrally, then a review round and a rehearsal re-run."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-30."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129-I6 is fixed before the new F by a further gap plan written after this ruling;
then another review round on that plan's diff (`51-29-REVIEW-R2.md`, ids `CR5129R2-`), and a
51-28 driver re-run at the new HEAD, before 51-30.

## R51-122, the CR5129-W1 fix route (developer ruling, after R51-114)

Raised by the orchestrator before the gap planner for CR5129-W1..I6 was dispatched: R51-114's option
read "widens the key or corrects the docstring", which leaves a fork (Q8). Asked in call 1 of two
calls of the orchestrator's own `AskUserQuestion` (R51-122..R51-125 in call 1, R51-126..R51-128 in
call 2); no option carried a preference.

### R51-122, header "CR5129-W1"

**Question as asked:** CR5129-W1 (R51-114, Fix before F): the walk memo key (demo0_summary.py:1315-1328) omits _require_walk_sha, _WALK_COMMIT_SHA_RE, WALK_GIT_TIMEOUT_ATTEMPTS, _WALK_GIT_TIMEOUT_ERRORS and the provider's ALLOWED_GIT_VERBS, GIT_CONFIG_OVERRIDES, GIT_SUBPROCESS_TIMEOUT_SECONDS, _git_env (and os.environ through it). The ruling's option said 'widens the key or corrects the docstring'. Which route?

**Options offered, in order:**

- `Widen key + 2 tests` -- "Add those 8 objects plus a hashable snapshot of _git_env()'s result to the key. Add 2 tests to tests/test_demo0_summary.py: a pin showing that rebinding an omitted name makes the walk run again, and its in-memory load-bearing leg. src change; T-51-152's 'unkeyed bindings' acceptance narrows."
- `Docstring only, 0 tests` -- "Key unchanged. The docstring says what the key actually covers (the names this module and _run_git rebind in tests), and the rest stays an accepted residual under T-51-152. No count changes."

**Option selected (verbatim):** "Widen key + 2 tests"

**Free-text notes (verbatim):** none

**Disposition.** `_walk_memo_key` (`src/hayes_verify/demo0_summary.py`) also holds `_require_walk_sha`,
`_WALK_COMMIT_SHA_RE`, `WALK_GIT_TIMEOUT_ATTEMPTS`, `_WALK_GIT_TIMEOUT_ERRORS`,
`stream_git_object_provider.ALLOWED_GIT_VERBS`, `stream_git_object_provider.GIT_CONFIG_OVERRIDES`,
`stream_git_object_provider.GIT_SUBPROCESS_TIMEOUT_SECONDS`, `stream_git_object_provider._git_env`, and a
hashable snapshot of `_git_env()`'s result, all read at call time. Exactly 2 tests are added to
`tests/test_demo0_summary.py`: a pin and its in-memory load-bearing leg. `stream_git_object_provider.py`
is not modified (R51-106).

## R51-123, the CR5129-W2 fix route (developer ruling, after R51-115)

Raised as R51-122; asked in call 1; no option carried a preference.

### R51-123, header "CR5129-W2"

**Question as asked:** CR5129-W2 (R51-115, Fix before F): 51-28-REHEARSAL.py.txt:79 hardcodes N0 = 268, and :776 checks porcelain == N0. The ruling's option said 'makes the count a parameter or derives it'. Which route?

**Options offered, in order:**

- `Measure at start` -- "The driver measures the porcelain count when it starts, prints it, and requires the count to be unchanged at every later check. There is no literal and no argument."
- `Required --n0 argument` -- "The orchestrator passes the N0 it measured, and the driver compares against that as it does now. The value is recorded in the command line."

**Option selected (verbatim):** "Measure at start"

**Free-text notes (verbatim):** none

**Disposition.** `51-28-REHEARSAL.py.txt` drops the `N0 = 268` literal; it measures the porcelain count
at start, prints it, and requires it unchanged at every later check. No argument is added.

## R51-124, the CR5129-I1 fix route (developer ruling, after R51-116)

Raised as R51-122; asked in call 1; no option carried a preference.

### R51-124, header "CR5129-I1"

**Question as asked:** CR5129-I1 (R51-116, Fix before F): _copy_walk (demo0_summary.py:1309-1312) is a shallow dict copy. 'Values are tuples' holds only for the real walk_milestone_commits. The ruling's option said 'deep-copies or asserts immutability'. Which route?

**Options offered, in order:**

- `Tuple-normalize + 2 tests` -- "_copy_walk returns {k: tuple(v) for k, v in walk.items()}, which gives identical bytes on the real path. Adds 2 tests to tests/test_demo0_summary.py: a list-returning substitute walk is not shared, plus its in-memory load-bearing leg."
- `Docstring only, 0 tests` -- "The code is unchanged and the docstring states that the guarantee holds only for the real walk."

**Option selected (verbatim):** "Tuple-normalize + 2 tests"

**Free-text notes (verbatim):** none

**Disposition.** `_copy_walk` returns `{k: tuple(v) for k, v in walk.items()}`; exactly 2 tests are added
to `tests/test_demo0_summary.py`: a pin and its in-memory load-bearing leg.

## R51-125, the CR5129-I2 test count (developer ruling, after R51-117)

Raised as R51-122; asked in call 1; no option carried a preference.

### R51-125, header "CR5129-I2"

**Question as asked:** CR5129-I2 (R51-117, Fix before F): _is_environmental_timeout (mutation_kills.py:1146-1152) matches 'WALK_GIT_TIMEOUT' anywhere in the exception text. The fix narrows it to the refusal prefix 'walk_milestone_commits: WALK_GIT_TIMEOUT:'. Should a test pin it?

**Options offered, in order:**

- `Prefix match + 1 test` -- "Adds 1 test to tests/test_demo0_summary_mutation_kills.py: an AssertionError that only quotes the token is not treated as environmental. The existing load-bearing legs cover the key."
- `Prefix match, 0 tests` -- "Only the one-line match changes. The existing test_killer_leg_timeout_key_is_load_bearing must still pass. No count change."

**Option selected (verbatim):** "Prefix match + 1 test"

**Free-text notes (verbatim):** none

**Disposition.** `_is_environmental_timeout` matches the refusal prefix
`walk_milestone_commits: WALK_GIT_TIMEOUT:` instead of the bare token; exactly 1 test is added to
`tests/test_demo0_summary_mutation_kills.py`.

## R51-126, the CR5129-I3 route (developer ruling, after R51-118)

Raised as R51-122; asked in call 2; no option carried a preference.

### R51-126, header "CR5129-I3"

**Question as asked:** CR5129-I3 (R51-118, Fix before F): the recorded G2 'yes' rests on (a) M19-34 substituted FAILED->PASSED in the shard-1 input, and (b) the selfkey test being excused as the named clone limitation (R51-113), so it was never shown passing after the commit. (a) cannot be removed before F, because no real pass-2 bytes exist yet. The ruling's option said 'addresses it'. Which route?

**Options offered, in order:**

- `Record and make 51-10 name it` -- "No driver route change. The ledger records both unproven points. A line-neutral 51-10 edit makes its post-commit step report test_the_selfkey_outcome_also_needs_the_round_two_plants by id, and a failure there stays a stop. R51-113 stands."
- `Clone imports its src` -- "Reverses R51-113 for the re-run. Every clone subprocess gets PYTHONPATH=<clone>/src, and the driver refuses a leg whose hayes_verify is not the clone's. No failure is excused, so G2 'yes' needs POST-COMMIT 0 failed. The M19-34 substitution stays and is recorded as unprovable before F."
- `Both` -- "Clone imports its src for the re-run, and 51-10 is also edited to report the selfkey test by id after the commit."

**Option selected (verbatim):** "Record and make 51-10 name it"

**Free-text notes (verbatim):** none

**Disposition.** R51-113 stands; the driver's clone route is unchanged. `51-RED-OBSERVATIONS.md` records
both unproven points. 51-10 is edited line-neutrally so that its post-commit step reports
`tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants` by id; a
failure there remains a stop.

## R51-127, the CR5129-I5 route (developer ruling, after R51-120)

Raised as R51-122; asked in call 2; no option carried a preference.

### R51-127, header "CR5129-I5"

**Question as asked:** CR5129-I5 (R51-120, Fix before F): in 51-31-BUILD-CHECK.py.txt, --double runs main twice in one process, so the second build's walk comes from _WALK_MEMO. Separately, committed_summary's git diff inherits GIT_DIR and GIT_WORK_TREE. No later plan invokes this script. Which route?

**Options offered, in order:**

- `Independent builds + env` -- "A new mode runs two separate --build child processes and compares their outputs, so the two walks are independent. --double is relabelled as a memo-hit check. git runs with GIT_DIR, GIT_WORK_TREE and the other GIT_* variables removed from its environment. The script's self-checks are re-run."
- `Relabel + env only` -- "No new mode. --double's output and docstring say it shows that a memo hit reproduces the build, and nothing more. The git environment hygiene is added."

**Option selected (verbatim):** "Independent builds + env"

**Free-text notes (verbatim):** none

**Disposition.** `51-31-BUILD-CHECK.py.txt` gains a mode that runs two separate `--build` child
processes and compares their outputs; `--double` is relabelled as a memo-hit check; its `git` calls run
with `GIT_DIR`, `GIT_WORK_TREE` and the other `GIT_*` variables removed from the environment; the
script's checks are re-run and their output recorded.

## R51-128, how 51-30 waits for the CR5129 gap set (developer ruling)

Raised as R51-122; asked in call 2; no option carried a preference.

### R51-128, header "Order"

**Question as asked:** Ordering: R51-114..121 put a review round (51-29-REVIEW-R2.md, ids CR5129R2-) and a 51-28 driver re-run at the new HEAD before 51-30. 51-30 is currently wave 30 with depends_on 51-29, and its :72 predicts targeted '4 failed, 2853 passed'. The new tests (2 + 2 + 1 = 5) change that. How should 51-30 wait?

**Options offered, in order:**

- `Amend and re-wave` -- "As R51-109 did. The new gap plan's last task edits 51-30 line-neutrally: :5 wave, :6 depends_on, :72 the new counts (2858 targeted), :135 naming the new plan(s). Then --gaps-only runs the review, the re-run and 51-30 in order."
- `Run by id` -- "Only 51-30 :72 and :135 are edited. The new plan(s), the review round, the 51-28 re-run and 51-30 are each dispatched by explicit id."

**Option selected (verbatim):** "Amend and re-wave"

**Free-text notes (verbatim):** none

**Disposition.** The CR5129 gap set's last task edits 51-30 line-neutrally at `:5` (wave), `:6`
(depends_on), `:72` (the new counts: 5 added tests, targeted `4 failed, 2858 passed`) and `:135`
(naming the new plan(s)); afterwards `--gaps-only` runs the fix, the R2 review round, the 51-28 re-run
and 51-30 in order, and 51-09..51-11 still follow by id (R51-104).

## R51-129, how 51-29 leaves the --gaps-only order (developer ruling)

Raised by the CR5129 gap planner as a Q8 stop: 51-29 has no SUMMARY (frontmatter `wave: 29`,
`depends_on: ["51-28"]`, `gap_closure: true`), so every `--gaps-only` run would dispatch it first and
re-run its Task 1, which writes `51-29-REVIEW.md`, whose CR5129- ids R51-114..128 cite; R51-128 names
only 51-30's lines. Asked in one call of the orchestrator's own `AskUserQuestion` with R51-130; no option
carried a preference.

### R51-129, header "51-29 order"

**Question as asked:** 51-29 is still open: it has no SUMMARY, and its frontmatter is wave 29, depends_on 51-28. Every --gaps-only run would dispatch it first, and that would re-run its Task 1, which writes 51-29-REVIEW.md (the cited CR5129- ids). R51-128 names only 51-30's lines. How should 51-29 leave the --gaps-only order before the R2 review, the 51-28 re-run and 51-30?

**Options offered, in order:**

- `Close 51-29 first` -- "No 51-29 frontmatter edit. After the fix plans, and before --gaps-only is first used, the orchestrator writes and commits 51-29-SUMMARY.md, recording round 1, R51-114..128 and the fix plans. Separate plans 51-39 (R2 review) and 51-40 (51-28 re-run) carry their own SUMMARYs, then 51-30."
- `Re-wave 51-29 too` -- "The fix set's last task also edits 51-29 :5 and :6 line-neutrally, placing it after the re-run plan and before 51-30. Under --gaps-only, 51-29 runs only so it can be closed. Hazard: its Task 1 must not re-run. This adds two 51-29 lines no ruling names."
- `51-29 hosts R2 + re-run` -- "No 51-39 or 51-40. 51-29 :5 and :6 and 51-30 are re-waved after the fix plans. 51-29's Task 2 loop (:122-128) does R2 to 51-29-REVIEW-R2.md, the rulings and the 51-28 re-run. Same Task 1 hazard."

**Option selected (verbatim):** "Close 51-29 first"

**Free-text notes (verbatim):** none

**Disposition.** 51-29's frontmatter is not edited. After the fix plans, and before `--gaps-only` is
first used, the orchestrator writes and commits `51-29-SUMMARY.md` (round 1, R51-114..128 and later
rulings, the fix plans). The R2 review (51-39) and the 51-28 re-run (51-40) are separate gap plans with
their own SUMMARYs; `--gaps-only` then runs 51-39, 51-40 and 51-30 in order. The fix plans are dispatched
by explicit id.

## R51-130, whether the R2 review surface includes the CR5129-I3 ledger record (developer ruling)

Raised by the CR5129 gap planner as a Q8 stop; asked with R51-129; no option carried a preference.

### R51-130, header "R2 ledger"

**Question as asked:** R51-111 excluded 51-RED-OBSERVATIONS.md from the 51-29 review surface. The CR5129-I3 fix (R51-126) is a written record appended to that ledger. Does the R2 review surface include it?

**Options offered, in order:**

- `Exclude ledger` -- "R51-111 as written. R2 reviews the code, the two driver scripts and the amended 51-10, 51-29 and 51-30 lines. The I3 record is not reviewed."
- `New I3 section only` -- "R2's fixed path list adds the ledger, and the reviewer reads only the section appended for CR5129-I3, by its heading."

**Option selected (verbatim):** "Exclude ledger"

**Free-text notes (verbatim):** none

**Disposition.** The R2 review surface excludes `51-RED-OBSERVATIONS.md`, including the CR5129-I3
record; it covers the code files, the two driver scripts and the amended 51-10, 51-29 and 51-30 lines.

## R51-131, self-test cases in the CR5129 driver and build-check fixes (developer ruling)

Raised by the plan-checker over 51-36..51-40 (round 1) as a developer fork; asked in one call of the
orchestrator's own `AskUserQuestion` with R51-132; no option carried a preference.

### R51-131, header "Self-tests"

**Question as asked:** R51-123, R51-119 and R51-127 name no self-test cases. Plan 51-37 adds 9 cases to the rehearsal driver's --self-test (50 -> 59) and 7 to the build check's (5 -> 12); 51-40 pins 59/59. These are the named checks the T-51-337..344 mitigations cite. They are not pytest tests, so the 5-test count is unaffected. Are they within the rulings?

**Options offered, in order:**

- `Within the rulings` -- "Self-test cases in the two .py.txt scripts are covered by the routes, as 51-35's new cases were. The plans state the counts 59 and 12, and those figures are recorded."
- `Rule each count` -- "Each script's new case count needs its own ruling. The orchestrator asks again with the case lists before the revision."

**Option selected (verbatim):** "Within the rulings"

**Free-text notes (verbatim):** none

**Disposition.** New `--self-test` cases in `51-28-REHEARSAL.py.txt` and `51-31-BUILD-CHECK.py.txt` are
within R51-119, R51-123 and R51-127; the plans state the resulting totals (59 and 12, or as restated by
the revision) and the records carry them. The pytest test count stays exactly 5 (R51-122, R51-124, R51-125).

## R51-132, 51-29 :95 after the R51-121 glob edit (developer ruling)

Raised by the plan-checker over 51-36..51-40 (round 1) as a developer fork; asked with R51-131; no option
carried a preference.

### R51-132, header "51-29 :95"

**Question as asked:** Once 51-29 :92 narrows to 51-3[1-5] (R51-121), the acceptance prose at 51-29 :95 still reads 'any fix plan 51-31..51-39'. R51-121 authorizes only the glob edit. What happens to :95?

**Options offered, in order:**

- `Leave for R2` -- "No :95 edit. If the R2 reviewer raises the mismatch, it is ruled then."
- `Edit :95 now` -- "51-38 also edits 51-29 :95 line-neutrally to read 51-31..51-35, and the amend check covers that line too."

**Option selected (verbatim):** "Leave for R2"

**Free-text notes (verbatim):** none

**Disposition.** 51-29 :95 is not edited by the CR5129 gap set; if the R2 review raises it, it is ruled then.

## R51-133, CR5129R2-W1 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R2-W1 of `51-29-REVIEW-R2.md` (committed 77e5ec0a08; round R2, `critical: 0`). Asked in call
1 of three calls of the orchestrator's own `AskUserQuestion` (4, 4 and 2 findings); no option
carried a preference.

### R51-133, header "CR5129R2-W1"

**Question as asked:** CR5129R2-W1 (51-30-PLAN.md :136-137, T-51-125 :251): precondition (b) checks 'the newest 51-29-REVIEW*.md' without saying how newest is decided. Sorted by name, 51-29-REVIEW-R2.md comes before 51-29-REVIEW.md, so round 1 would be taken as newest, and a Critical in R2 or a later round would pass (b) unseen. No effect today (R2 has 0 Critical). No 51-30/09/10/11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan fixes it. Its ordering before 51-40/51-30 is asked separately, then an R3 review round follows."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R2-W1 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R3 (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) on a
fixed list (51-39 Task 2).

## R51-134, CR5129R2-I1 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R2-I1 of `51-29-REVIEW-R2.md` (committed 77e5ec0a08; round R2, `critical: 0`). Asked in call
1 of three calls of the orchestrator's own `AskUserQuestion` (4, 4 and 2 findings); no option
carried a preference.

### R51-134, header "CR5129R2-I1"

**Question as asked:** CR5129R2-I1 (demo0_summary.py :1315-1348, :1364): the widened memo key raises a bare TypeError if a keyed name is rebound to an unhashable value (a set or list), or if _git_env is rebound to something that doesn't return a mapping. It also treats 3.0 or True as the same key as 3 or 1. No current test does this. No 51-30/09/10/11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan fixes it, then an R3 review round."
- `Accept, recorded` -- "No change; recorded as accepted (T-51-334 already accepts the unhashable case)."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R2-I1 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R3 (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) on a
fixed list (51-39 Task 2).

## R51-135, CR5129R2-I2 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R2-I2 of `51-29-REVIEW-R2.md` (committed 77e5ec0a08; round R2, `critical: 0`). Asked in call
1 of three calls of the orchestrator's own `AskUserQuestion` (4, 4 and 2 findings); no option
carried a preference.

### R51-135, header "CR5129R2-I2"

**Question as asked:** CR5129R2-I2 (demo0_summary.py :1309-1312): the _copy_walk docstring promises a copy 'whatever function produced it', but tuple() copies only one level, and it silently turns a str value into characters and a dict value into its keys. The real walk (tuples of str) is unaffected. No 51-30/09/10/11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan fixes it, then an R3 review round."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R2-I2 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R3 (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) on a
fixed list (51-39 Task 2).

## R51-136, CR5129R2-I3 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R2-I3 of `51-29-REVIEW-R2.md` (committed 77e5ec0a08; round R2, `critical: 0`). Asked in call
1 of three calls of the orchestrator's own `AskUserQuestion` (4, 4 and 2 findings); no option
carried a preference.

### R51-136, header "CR5129R2-I3"

**Question as asked:** CR5129R2-I3 (51-28-REHEARSAL.py.txt :259-269, :830-865, :1092): the porcelain guard compares counts only, so swapping one untracked path for another passes. Measuring at start means nothing anchors the starting state (only 51-40's check does). The 'no N0 literal' self-test case matches only '^N0 = \d+$'. No 51-30/09/10/11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan fixes it, then an R3 review round."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R2-I3 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R3 (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) on a
fixed list (51-39 Task 2).

## R51-137, CR5129R2-I4 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R2-I4 of `51-29-REVIEW-R2.md` (committed 77e5ec0a08; round R2, `critical: 0`). Asked in call
2 of three calls of the orchestrator's own `AskUserQuestion` (4, 4 and 2 findings); no option
carried a preference.

### R51-137, header "CR5129R2-I4"

**Question as asked:** CR5129R2-I4 (51-28-REHEARSAL.py.txt :458-468): _ITEM_ID_RE checks only that the prefix looks like an id ([A-Z][A-Z0-9_]*), not that it is one of the 25 real ITEM_IDS, so any upper-case token passes. All 25 real ids match. No 51-30/09/10/11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan fixes it, then an R3 review round."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R2-I4 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R3 (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) on a
fixed list (51-39 Task 2).

## R51-138, CR5129R2-I5 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R2-I5 of `51-29-REVIEW-R2.md` (committed 77e5ec0a08; round R2, `critical: 0`). Asked in call
2 of three calls of the orchestrator's own `AskUserQuestion` (4, 4 and 2 findings); no option
carried a preference.

### R51-138, header "CR5129R2-I5"

**Question as asked:** CR5129R2-I5 (51-31-BUILD-CHECK.py.txt :168-198, :201-211): '--independent X X' and '--compare' with the same path twice print EQUAL True by comparing a file with itself. A child that exits 0 without writing its output causes an uncaught FileNotFoundError instead of a refusal. The recorded 51-37 run used two distinct paths, so its result stands. No 51-30/09/10/11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan fixes it, then an R3 review round."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R2-I5 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R3 (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) on a
fixed list (51-39 Task 2).

## R51-139, CR5129R2-I6 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R2-I6 of `51-29-REVIEW-R2.md` (committed 77e5ec0a08; round R2, `critical: 0`). Asked in call
2 of three calls of the orchestrator's own `AskUserQuestion` (4, 4 and 2 findings); no option
carried a preference.

### R51-139, header "CR5129R2-I6"

**Question as asked:** CR5129R2-I6 (51-31-BUILD-CHECK.py.txt :117-119, :163-187): the --independent children inherit PYTHONPATH, and nothing checks which hayes_verify they import. That leaves the T-1-28 sibling-worktree shadow undetected. The rehearsal driver does check __file__. No 51-30/09/10/11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan fixes it, then an R3 review round."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R2-I6 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R3 (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) on a
fixed list (51-39 Task 2).

## R51-140, CR5129R2-I7 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R2-I7 of `51-29-REVIEW-R2.md` (committed 77e5ec0a08; round R2, `critical: 0`). Asked in call
2 of three calls of the orchestrator's own `AskUserQuestion` (4, 4 and 2 findings); no option
carried a preference.

### R51-140, header "CR5129R2-I7"

**Question as asked:** CR5129R2-I7 (51-29-PLAN.md :95 vs :92): the acceptance prose at :95 still says '51-31..51-39' while the :92 glob is now '51-3[1-5]'. This is the mismatch R51-132 left for R2 to raise. No 51-30/09/10/11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan edits :95 line-neutrally, then an R3 review round."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R2-I7 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R3 (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) on a
fixed list (51-39 Task 2).

## R51-141, CR5129R2-I8 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R2-I8 of `51-29-REVIEW-R2.md` (committed 77e5ec0a08; round R2, `critical: 0`). Asked in call
3 of three calls of the orchestrator's own `AskUserQuestion` (4, 4 and 2 findings); no option
carried a preference.

### R51-141, header "CR5129R2-I8"

**Question as asked:** CR5129R2-I8 (51-10-PLAN.md :129 vs :131-140): the new selfkey step at :129 appears in neither that task's verify nor its acceptance criteria, and it names no interpreter and no '-p tests.aa4_suite_netblock'. No 51-30/09/10/11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan fixes it, then an R3 review round."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R2-I8 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R3 (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) on a
fixed list (51-39 Task 2).

## R51-142, CR5129R2-I9 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R2-I9 of `51-29-REVIEW-R2.md` (committed 77e5ec0a08; round R2, `critical: 0`). Asked in call
3 of three calls of the orchestrator's own `AskUserQuestion` (4, 4 and 2 findings); no option
carried a preference.

### R51-142, header "CR5129R2-I9"

**Question as asked:** CR5129R2-I9 (51-30-PLAN.md :134, :167, :208): 51-30 still hard-codes porcelain 268, the same pattern as CR5129-W2. These lines were not amended, and the literal may be a deliberate baseline. No 51-30/09/10/11 step fails. Disposition?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan fixes it, then an R3 review round."
- `Accept, recorded` -- "No change; recorded as accepted."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R2-I9 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R3 (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) on a
fixed list (51-39 Task 2).

## Routes for the CR5129R2 fixes (R51-143..R51-150)

Asked by the orchestrator before the CR5129R2 gap planner was dispatched, in two calls of its own
`AskUserQuestion` (R51-143..R51-146 in call 1, R51-147..R51-150 in call 2); no option carried a
preference. CR5129R2-I4..I7 (R51-137..R51-140) were not asked a route: each takes the fix its finding
names (I4: membership in the real `ITEM_IDS`; I5: refuse duplicate outputs and a missing child output;
I6: refuse unless the build imports `hayes_verify` from this repository's `src`; I7: 51-29 :95 edited
line-neutrally to `51-31..51-35`).

## R51-143, the CR5129R2-W1 fix route (developer ruling, after R51-133)

Asked in call 1 of the two calls above; no option carried a preference.

### R51-143, header "R2-W1"

**Question as asked:** CR5129R2-W1 (R51-133, Fix before F): 51-30 :136-137 precondition (b) reads 'the newest 51-29-REVIEW*.md', and a name sort resolves that to round 1. Making the edit line-neutral is part of this ruling. Which route?

**Options offered, in order:**

- `Check every round` -- "51-30 :136-137 is edited line-neutrally so that every 51-29-REVIEW*.md must hold exactly one '  critical: 0' line. No 'newest' selection at all. 0 tests."
- `Highest round number` -- "The line names the file with the highest round number (round 1 = 51-29-REVIEW.md, else the R<n> suffix), compared numerically. Edited line-neutrally. 0 tests."

**Option selected (verbatim):** "Check every round"

**Free-text notes (verbatim):** none

**Disposition.** 51-30 :136-137 is edited line-neutrally so that precondition (b) requires every `51-29-REVIEW*.md` file to hold exactly one `  critical: 0` line; no file is selected as newest. No test is added.

## R51-144, the CR5129R2-I1 fix route (developer ruling, after R51-134)

Asked in call 1 of the two calls above; no option carried a preference.

### R51-144, header "R2-I1"

**Question as asked:** CR5129R2-I1 (R51-134, Fix before F): the widened memo key raises a bare TypeError on an unhashable rebinding, and treats 3.0 and True as equal to 3 and 1. Which route?

**Options offered, in order:**

- `Docstring only, 0 tests` -- "The _walk_memo_key docstring adds that equality is by value, so equal values of another type share a key, and that covered names must stay hashable. No code or count change."
- `Type-tagged + 2 tests` -- "Scalar entries are keyed as (type(x), x), so 3.0 and True no longer collide with 3 and 1. Adds 2 tests to tests/test_demo0_summary.py: a pin and its in-memory load-bearing leg. The targeted count becomes 2860."

**Option selected (verbatim):** "Docstring only, 0 tests"

**Free-text notes (verbatim):** none

**Disposition.** Only the `_walk_memo_key` docstring changes: equality is by value, so equal values of another type share a key, and covered names must stay hashable. No code or test-count change.

## R51-145, the CR5129R2-I2 fix route (developer ruling, after R51-135)

Asked in call 1 of the two calls above; no option carried a preference.

### R51-145, header "R2-I2"

**Question as asked:** CR5129R2-I2 (R51-135, Fix before F): _copy_walk's docstring says 'whatever function produced it', but tuple() copies only one level and turns a str into characters and a dict into its keys. Which route?

**Options offered, in order:**

- `Docstring only, 0 tests` -- "The docstring says each value is converted with tuple(), and that a walk_milestone_commits substitute must return flat sequences of str. No code or count change."
- `Refuse + 2 tests` -- "_copy_walk raises Demo0SummaryRefusedError unless every value is a list or tuple of str. Adds 2 tests to tests/test_demo0_summary.py: a pin and its in-memory load-bearing leg. src behavior change; the targeted count goes up by 2."

**Option selected (verbatim):** "Docstring only, 0 tests"

**Free-text notes (verbatim):** none

**Disposition.** Only the `_copy_walk` docstring changes: each value is converted with `tuple()`, and a `walk_milestone_commits` substitute must return flat sequences of str. No code or test-count change.

## R51-146, the CR5129R2-I3 fix route (developer ruling, after R51-136)

Asked in call 1 of the two calls above; no option carried a preference.

### R51-146, header "R2-I3"

**Question as asked:** CR5129R2-I3 (R51-136, Fix before F): the rehearsal driver's porcelain guard compares counts only, and its 'no N0 literal' self-test case matches only '^N0 = \d+$'. Which route?

**Options offered, in order:**

- `Lines + wider regex` -- "The driver keeps the sorted porcelain lines measured at start and requires them unchanged at every check, not just the count. The literal case widens to (?m)^N0\b.*=\s*\d+. Self-test cases are added."
- `Wider regex only` -- "The count comparison stays as it is, and the reason is recorded. Only the self-test literal case widens to (?m)^N0\b.*=\s*\d+."

**Option selected (verbatim):** "Lines + wider regex"

**Free-text notes (verbatim):** none

**Disposition.** `51-28-REHEARSAL.py.txt` keeps the sorted porcelain lines measured at start and requires them unchanged at every check; the no-literal self-test case widens to `(?m)^N0\b.*=\s*\d+`; self-test cases are added (R51-150).

## R51-147, the CR5129R2-I8 fix route (developer ruling, after R51-141)

Asked in call 2 of the two calls above; no option carried a preference.

### R51-147, header "R2-I8"

**Question as asked:** CR5129R2-I8 (R51-141, Fix before F): 51-10 :129's new selfkey step names no command or interpreter, and appears in neither that task's verify nor its acceptance criteria. Edits to 51-10 must stay line-neutral (230 lines). Which route?

**Options offered, in order:**

- `:129 command only` -- "The middle of :129 is edited to give the full command: ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <id>, expecting '1 passed'. The verify and acceptance lines are unchanged."
- `:129 + one acceptance line` -- "The same :129 edit, plus a line-neutral edit to the middle of one existing acceptance line in that task, requiring that id to read '1 passed' after the records commit."

**Option selected (verbatim):** ":129 command only"

**Free-text notes (verbatim):** none

**Disposition.** Only the middle of 51-10 :129 changes, line-neutrally, to give the full command `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <selfkey id>` and the expected `1 passed`. 51-10's verify and acceptance lines are unchanged; 51-10 stays 230 lines.

## R51-148, the CR5129R2-I9 fix route (developer ruling, after R51-142)

Asked in call 2 of the two calls above; no option carried a preference.

### R51-148, header "R2-I9"

**Question as asked:** CR5129R2-I9 (R51-142, Fix before F): 51-30 :134, :167 and :208 hard-code porcelain 268, the same pattern as CR5129-W2. Which route?

**Options offered, in order:**

- `Mark as baseline` -- "Line-neutral edits at :134, :167 and :208 call 268 the pre-registered baseline (G5/G7), not a measured value. The number stays."
- `Measure at start` -- "Line-neutral edits make 51-30 record N0 measured at its start and compare against that, with no literal 268, as R51-123 did for the driver."

**Option selected (verbatim):** "Mark as baseline"

**Free-text notes (verbatim):** none

**Disposition.** 51-30 :134, :167 and :208 are edited line-neutrally to call 268 the pre-registered baseline (G5/G7) rather than a measured value; the number stays.

## R51-149, how the CR5129R2 fix plans and R3 fit before 51-40 and 51-30 (developer ruling, 51-39 Task 2)

Asked in call 2 of the two calls above; no option carried a preference.

### R51-149, header "R2 order"

**Question as asked:** Order: with no new pytest tests (I1 and I2 are docstring-only), 51-30 :72's counts are unchanged. 51-39 stays open until its R3 round ends. How do the new fix plan(s) and the R3 review fit before 51-40 and 51-30?

**Options offered, in order:**

- `By id inside 51-39` -- "The fix plan(s) (51-41+) are dispatched by explicit id. R3 to 51-29-REVIEW-R3.md follows as 51-39 Task 2's loop. 51-39's SUMMARY closes it, then --gaps-only runs 51-40 and 51-30. 51-40 and 51-30 frontmatter are not edited."
- `Amend and re-wave` -- "The fix set's last task also edits 51-40 :5 and :6 line-neutrally so that it depends on the last fix plan. 51-39's SUMMARY still precedes --gaps-only."

**Option selected (verbatim):** "By id inside 51-39"

**Free-text notes (verbatim):** none

**Disposition.** The CR5129R2 fix plan(s), numbered from 51-41, are dispatched by explicit id; the R3 review (`51-29-REVIEW-R3.md`, ids `CR5129R3-`) follows inside 51-39 Task 2's loop; 51-39's SUMMARY is committed when that loop ends; only then does `--gaps-only` run 51-40 and 51-30. 51-40's and 51-30's frontmatter are not edited, and `--gaps-only` is not used while 51-39 or any fix plan lacks a SUMMARY.

## R51-150, self-test cases in the CR5129R2 driver and build-check fixes (developer ruling, 51-39 Task 2)

Asked in call 2 of the two calls above; no option carried a preference.

### R51-150, header "Self-tests"

**Question as asked:** R51-131 covered new self-test cases for the CR5129 round. The R2 fixes add cases to the driver (I3 lines, I4 ITEM_IDS membership) and to the build check (I5 duplicate and missing-output refusals, I6 import-root check). Are those within these rulings?

**Options offered, in order:**

- `Within the rulings` -- "New --self-test cases in the two .py.txt scripts are covered, as under R51-131. The plans state the new totals, and the records carry them."
- `Rule each count` -- "Each script's new case count needs its own ruling, asked again with the case lists."

**Option selected (verbatim):** "Within the rulings"

**Free-text notes (verbatim):** none

**Disposition.** New `--self-test` cases in `51-28-REHEARSAL.py.txt` and `51-31-BUILD-CHECK.py.txt` for CR5129R2-I3..I6 are within R51-136..R51-139 and R51-146; the plans state the resulting totals and the records carry them. No pytest test is added by the CR5129R2 fixes.

## R51-151, how 51-40 meets the CR5129R2 driver (developer ruling)

Raised by the CR5129R2 gap planner as a Q8 stop: 51-40 `:64`, `:109` and `:120` pin `SELF-TEST 59/59`,
and `:107` pins `git diff --quiet <51-37 driver commit> HEAD -- 51-28-REHEARSAL.py.txt`; after 51-42 the
driver reads 72/72 at a new commit. Asked in one call of the orchestrator's own `AskUserQuestion` with
R51-152; no option carried a preference.

### R51-151, header "51-40 pins"

**Question as asked:** 51-40 (the 51-28 re-run, not yet run) pins the current driver: :64, :109 and :120 require 'SELF-TEST 59/59', and :107 requires 'git diff --quiet <51-37 driver commit> HEAD -- 51-28-REHEARSAL.py.txt'. After plan 51-42 changes the driver it reads 72/72 at a new commit, so 51-40 Task 1 checks 6 and 7 would stop as written. R51-149 named only 51-40's frontmatter (not edited). How should 51-40 meet the new driver?

**Options offered, in order:**

- `Amend 51-40's body` -- "Plan 51-44 also edits 51-40 :64, :107, :109 and :120 line-neutrally to name 51-42's driver commit and 72/72. The amend check covers those lines, and 51-40 joins the R3 review surface."
- `Leave 51-40 as written` -- "No edit. 51-40 Task 1 stops at checks 6 and 7 when it runs, and you rule there."
- `Dispatch-prompt substitution` -- "No plan edit. When dispatching 51-40, the orchestrator writes 51-42's driver commit and 72/72 into the prompt as a recorded substitution, citing this ruling."

**Option selected (verbatim):** "Amend 51-40's body"

**Free-text notes (verbatim):** none

**Disposition.** Plan 51-44 also edits 51-40 `:64`, `:107`, `:109` and `:120` line-neutrally so that they
name 51-42's driver commit and `SELF-TEST 72/72` (or the driver total 51-42 actually commits, stated in
51-42's SUMMARY). 51-44's amend check covers those lines; 51-40's frontmatter is not edited (R51-149);
`51-40-PLAN.md` joins the R3 review surface.

## R51-152, the other single-"newest" round-file selections (developer ruling)

Raised by the CR5129R2 gap planner as a Q8 stop; asked with R51-151; no option carried a preference.

### R51-152, header "Other newest"

**Question as asked:** R51-143 changed only 51-30 :136-137 to 'every round'. Three other places still select a single 'newest' 51-29-REVIEW*.md, which a name sort resolves to round 1: 51-30's T-51-125 threat cell (:251), 51-39 Task 2 acceptance (:181), and 51-40 Task 1 check 3 (:102-103). The planner left all three. What happens to them?

**Options offered, in order:**

- `Leave all three` -- "No edit. T-51-125 cites precondition (b), which now checks every round. The orchestrator checks every round file by hand at 51-39's close and 51-40's check 3, and records it."
- `Edit all three` -- "Plan 51-44 edits 51-30 :251, 51-39 :181 and 51-40 :102-103 line-neutrally to 'every round file'. The amend check covers them, and 51-39 and 51-40 join the R3 surface."
- `Only 51-30 :251` -- "Plan 51-44 edits only the T-51-125 cell line-neutrally. 51-39 :181 and 51-40 :102-103 stay, and are checked by hand as in the first option."

**Option selected (verbatim):** "Leave all three"

**Free-text notes (verbatim):** none

**Disposition.** 51-30 `:251`, 51-39 `:181` and 51-40 `:102-103` are not edited. At 51-39's close and at
51-40 Task 1 check 3 the orchestrator checks every `51-29-REVIEW*.md` file (each must hold exactly one
`  critical: 0` line) and records that it did so.

## R51-153, the 51-40 lines outside R51-151 that describe the 51-37 driver (developer ruling)

Raised by the plan-checker over 51-41..51-44 (round 1) as a developer fork; asked in one call of the
orchestrator's own `AskUserQuestion` with R51-154; no option carried a preference.

### R51-153, header "51-40 prose"

**Question as asked:** After 51-44's R51-151 edits, three other 51-40 lines still describe the 51-37 driver: :32 ('The driver is the one 51-37 committed'), :96 (read_first '51-37-SUMMARY.md (the driver commit and its self-test line)') and :229 (threat row T-51-359, 'among SELF-TEST 59/59'). No check is affected, because :107 then names the new driver commit directly. The risk is stale prose at 51-40 dispatch. R51-151 named only :64, :107, :109 and :120. What happens to these?

**Options offered, in order:**

- `Leave, note at dispatch` -- "No edit. The orchestrator's 51-40 dispatch prompt says that :32, :96 and :229 describe the superseded 51-37 driver, and that :107, :109 and :120 rule (R51-151)."
- `Also edit :32 and :96` -- "51-44 also edits 51-40 :32 and :96 line-neutrally to name the 51-42 driver and its SUMMARY. :229 (threat-row prose) stays. The amend check covers both lines."
- `Edit :32, :96 and :229` -- "51-44 also edits all three line-neutrally, :229 included. The amend check covers them."

**Option selected (verbatim):** "Leave, note at dispatch"

**Free-text notes (verbatim):** none

**Disposition.** 51-40 `:32`, `:96` and `:229` are not edited. When the orchestrator dispatches 51-40, its
prompt states that those lines describe the superseded 51-37 driver and that `:107`, `:109` and `:120`
(as amended by 51-44 under R51-151) rule.

## R51-154, whether the R3 surface includes 51-44-AMEND-CHECK.py.txt (developer ruling)

Raised by the plan-checker over 51-41..51-44 (round 1); asked with R51-153; no option carried a preference.

### R51-154, header "R3 surface"

**Question as asked:** The R3 review surface lists 8 paths, including 51-44-AMEND-CHECK.py.txt (the new script that checks these plan edits). The R2 surface left out 51-38's amend script; that was the planner's choice then, not a ruling (R51-130 ruled only the ledger). Keep it in R3?

**Options offered, in order:**

- `Keep, 8 paths` -- "R3 reviews 51-44-AMEND-CHECK.py.txt too, since a mitigation relies on it."
- `Exclude, 7 paths` -- "Matches the R2 precedent. The amend script is not reviewed."

**Option selected (verbatim):** "Keep, 8 paths"

**Free-text notes (verbatim):** none

**Disposition.** The R3 review surface is the eight paths 51-44's output lists, `51-44-AMEND-CHECK.py.txt`
included; `51-RED-OBSERVATIONS.md` stays excluded (R51-130).

## R51-155, CR5129R3-W1 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R3-W1 of `51-29-REVIEW-R3.md` (committed bf0554bcf9; round R3, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-155, header "R3-W1"

**Question as asked:** CR5129R3-W1 (Warning), 51-30 :136-137: precondition (b), as amended under R51-143, requires exactly one '  critical: 0' line in every 51-29-REVIEW*.md, and round files are never edited. So if any round ever reports a Critical, (b) fails at every later attempt, even after the fix lands and a later round reads 0. That contradicts the loop's exit rule (51-29 :126, :135; T-51-119 :194). It is not triggered today: R1, R2 and R3 each read critical: 0. The reviewer's fix options: (1) leave and record that a Critical blocks 51-30 until a further ruling; (2) line-neutral edit: every round has one critical line and the highest-numbered round reads 0, with earlier Criticals named in recorded Fix-before-F rulings; (3) keep every-round plus an exception for a ruled, fixed Critical. How is W1 disposed?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan edits 51-30 (b) under a ruling; that plan is followed by an R4 review round and your ordering ruling."
- `Accept, recorded` -- "No edit. Recorded that a Critical in any future round blocks 51-30 until a further ruling (reviewer's option 1)."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R3-W1 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R4 (`51-29-REVIEW-R4.md`, ids `CR5129R4-`) on a
fixed list (51-39 Task 2).

## R51-156, CR5129R3-I1 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R3-I1 of `51-29-REVIEW-R3.md` (committed bf0554bcf9; round R3, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-156, header "R3-I1"

**Question as asked:** CR5129R3-I1 (Info), 51-31-BUILD-CHECK :113-115, :209-240: the R51-138 refusal of a child that exits 0 without writing only tests that the output path exists afterwards. A file left at that path from an earlier run defeats it, and '--independent' can then print INDEPENDENT EQUAL True comparing a fresh build with a stale one. Fix: refuse (or unlink) an existing output path before the children start, plus a self-test case and disarm leg. No 51-30, 51-40, 51-09, 51-10 or 51-11 step runs the build check. How is I1 disposed?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan adds the pre-existing-output refusal with RED/GREEN and a disarm leg, then an R4 round."
- `Accept, recorded` -- "No change; the limit is recorded."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R3-I1 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R4 (`51-29-REVIEW-R4.md`, ids `CR5129R4-`) on a
fixed list (51-39 Task 2).

## R51-157, CR5129R3-I2 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R3-I2 of `51-29-REVIEW-R3.md` (committed bf0554bcf9; round R3, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-157, header "R3-I2"

**Question as asked:** CR5129R3-I2 (Info), 51-31-BUILD-CHECK :143-144, :232-233: the R51-139 import-root check guards builds only. '--compare' and the '--independent' parent import strip_volatile_fields from whichever hayes_verify resolves (a T-1-28 sibling PYTHONPATH would go unseen there), and '--independent' prints only each child's last line, so the children's IMPORT ROOT line never reaches the record. Fix: check the import root in compare_records or once in main, and print each child's IMPORT ROOT line. No gate plan runs the build check. How is I2 disposed?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan extends the import-root check to every mode and prints the children's IMPORT ROOT lines, then an R4 round."
- `Accept, recorded` -- "No change; the scope (builds only, as the docstring says) is recorded."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R3-I2 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R4 (`51-29-REVIEW-R4.md`, ids `CR5129R4-`) on a
fixed list (51-39 Task 2).

## R51-158, CR5129R3-I3 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R3-I3 of `51-29-REVIEW-R3.md` (committed bf0554bcf9; round R3, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-158, header "R3-I3"

**Question as asked:** CR5129R3-I3 (Info), 51-28-REHEARSAL :282-300, :607-609: the R51-146 guard compares sorted 'git status --porcelain' lines, so it misses a content change to an already-listed path (e.g. a further edit to CLAUDE.md) and a new file inside a collapsed untracked directory (?? .vs/, ?? .gsd/). It is strictly stronger than the count-only guard it replaced. Reviewer: no fix required; optionally record the limit in the docstring, or use --untracked-files=all plus a content digest (needs a new ruling). 51-40 reads only the count lines and REHEARSAL OK. How is I3 disposed?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan strengthens the guard (or records the limit in the docstring, as the plan specifies), then an R4 round."
- `Accept, recorded` -- "No change; the line-level limit is recorded."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R3-I3 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R4 (`51-29-REVIEW-R4.md`, ids `CR5129R4-`) on a
fixed list (51-39 Task 2).

## R51-159, CR5129R3-I4 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R3-I4 of `51-29-REVIEW-R3.md` (committed bf0554bcf9; round R3, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-159, header "R3-I4"

**Question as asked:** CR5129R3-I4 (Info), 51-28-REHEARSAL :163, :884, :1147, :1226-1230: the R51-146 'no N0 literal' regex (?m)^N0\b.*=\s*\d+ only matches an uppercase N0 at column 0, but the real binding is the indented lowercase 'n0 = len(start)' at :884, so 'n0 = 268' there would pass that source case. The behavioural self-test case ('porcelain lines rule disarmed lets a swap through') still kills that regression, so the full self-test catches it; the source case's name overstates what it checks. Reviewer: no fix required; optionally widen to (?mi)^\s*n0\b.*=\s*\d+ or relabel. 51-40 runs the full self-test (72/72). How is I4 disposed?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan widens the regex (or relabels the case), with RED/GREEN, then an R4 round."
- `Accept, recorded` -- "No change; recorded that the behavioural case is the real guard."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R3-I4 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R4 (`51-29-REVIEW-R4.md`, ids `CR5129R4-`) on a
fixed list (51-39 Task 2).

## R51-160, CR5129R3-I5 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R3-I5 of `51-29-REVIEW-R3.md` (committed bf0554bcf9; round R3, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-160, header "R3-I5"

**Question as asked:** CR5129R3-I5 (Info), 51-44-AMEND-CHECK :44, :89-90: driver_pin_problems accepts any 'SELF-TEST (\d+)/\1'; it never runs the driver or compares DRIVER_TOTAL with what the driver at DRIVER_COMMIT prints, so a wrong pin such as 71/71 would still print AMEND CHECK True. Today the measured total is 72/72, equal to the pin, and a wrong pin would make 51-40 check 7 stop (the safe direction). Reviewer: no fix required; optionally run the driver's --self-test in run_base and compare. How is I5 disposed?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan makes the amend check compare the pinned total with the driver's actual self-test line, then an R4 round."
- `Accept, recorded` -- "No change; 51-40 check 7 enforces the value at run time."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R3-I5 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R4 (`51-29-REVIEW-R4.md`, ids `CR5129R4-`) on a
fixed list (51-39 Task 2).

## R51-161, CR5129R3-I6 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R3-I6 of `51-29-REVIEW-R3.md` (committed bf0554bcf9; round R3, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-161, header "R3-I6"

**Question as asked:** CR5129R3-I6 (Info), three in-surface lines no ruling names still point at earlier fix plans or rounds: 51-30 :135 precondition (a) requires SUMMARYs for 51-31..51-34 and 51-36..51-38 but not 51-41..51-44; 51-40 :105 check 5 says no 'Fix before F' of round R2 is open (does not cover R3 or later); 51-40 :62 predictions heading still cites 51-37 while :64 cites 51-42. Nothing passes wrongly while R51-149 is followed (no --gaps-only while a fix plan lacks a SUMMARY; 51-40 check 2 needs 51-39's SUMMARY). Reviewer: no fix required; optionally note them in the dispatch prompts (as R51-153) or edit line-neutrally under a ruling. How is I6 disposed?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "A further gap plan edits 51-30 :135 and 51-40 :62, :105 line-neutrally, covered by an amend check, then an R4 round."
- `Accept, recorded` -- "No edit; the orchestrator notes the three lines in the 51-30 and 51-40 dispatch prompts, as R51-153 does."
- `Not ruling now` -- "The gap set pauses before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R3-I6 is fixed before the new F by a further gap plan written after this ruling. That
plan's ordering before 51-40 and 51-30 is its own question to the developer, and nothing is dispatched
until it is ruled; its diff is then reviewed in round R4 (`51-29-REVIEW-R4.md`, ids `CR5129R4-`) on a
fixed list (51-39 Task 2).

## Routes for the CR5129R3 fixes (R51-162..R51-170)

Asked by the orchestrator before the CR5129R3 gap planner was dispatched, in three calls of its own
`AskUserQuestion` (R51-162..R51-165 in call 1, R51-166..R51-169 in call 2, R51-170 in call 3); no
option carried a preference. CR5129R3-I6 (R51-161) was not asked a route: it takes the fix its
ruling's option named (51-30 :135 and 51-40 :62 and :105 edited line-neutrally, covered by an amend
check).

## R51-162, the CR5129R3-W1 fix route (developer ruling, after R51-155)

Asked in call 1 of the three calls above; no option carried a preference.

### R51-162, header "R3-W1 route"

**Question as asked:** Route for CR5129R3-W1 (R51-155, Fix before F): 51-30 :136-137 precondition (b) requires '  critical: 0' in every 51-29-REVIEW*.md, so one Critical round blocks 51-30 forever, since round files are never edited. The edit stays line-neutral (51-30 is 260 lines). Which route?

**Options offered, in order:**

- `Highest round reads 0` -- "Every round file holds exactly one '  critical: ' line, and the highest-numbered round (R1 = 51-29-REVIEW.md, else the R<n> suffix, compared numerically) reads '  critical: 0'. Every Critical id in an earlier round must appear in 51-RULINGS-EXECUTE.md. 0 tests."
- `Every round, ruled exception` -- "Keep 'critical: 0 in every round', except a round whose Critical ids each appear in a recorded 'Fix before F' ruling whose fix plan has a committed SUMMARY. 0 tests."

**Option selected (verbatim):** "Highest round reads 0"

**Free-text notes (verbatim):** none

**Disposition.** 51-30 :136-137 is edited line-neutrally so that precondition (b) requires every `51-29-REVIEW*.md` file to hold exactly one `  critical: ` line, the highest-numbered round (round 1 = `51-29-REVIEW.md`, else the `R<n>` suffix, compared numerically) to read `  critical: 0`, and every Critical id of an earlier round to appear in `51-RULINGS-EXECUTE.md`. No test is added.

## R51-163, the CR5129R3-I1 fix route (developer ruling, after R51-156)

Asked in call 1 of the three calls above; no option carried a preference.

### R51-163, header "R3-I1 route"

**Question as asked:** Route for CR5129R3-I1 (R51-156, Fix before F): '--independent' accepts an output path that already exists, so a stale file from an earlier run can stand in for a child that wrote nothing. Which route?

**Options offered, in order:**

- `Refuse existing path` -- "Before any child starts, '--independent' refuses if either output path already exists. Nothing is deleted. The plan adds self-test cases."
- `Unlink then build` -- "Before any child starts, '--independent' deletes any existing file at either output path, then builds. The plan adds self-test cases."

**Option selected (verbatim):** "Refuse existing path"

**Free-text notes (verbatim):** none

**Disposition.** `51-31-BUILD-CHECK.py.txt --independent` refuses, before any child starts, when either output path already exists; nothing is deleted. Self-test cases are added (R51-170).

## R51-164, the CR5129R3-I2 fix route (developer ruling, after R51-157)

Asked in call 1 of the three calls above; no option carried a preference.

### R51-164, header "R3-I2 route"

**Question as asked:** Route for CR5129R3-I2 (R51-157, Fix before F): the import-root check covers builds only, so '--compare' and the '--independent' parent import strip_volatile_fields unchecked, and the children's IMPORT ROOT line is dropped from the record. Which route?

**Options offered, in order:**

- `Every mode + child lines` -- "main checks the import root once, before dispatching any mode. '--independent' prints each child's IMPORT ROOT line as well as its last line. The plan adds self-test cases."
- `compare_records + child lines` -- "compare_records alone checks the import root before importing strip_volatile_fields. '--independent' prints each child's IMPORT ROOT line. The plan adds self-test cases."

**Option selected (verbatim):** "Every mode + child lines"

**Free-text notes (verbatim):** none

**Disposition.** `51-31-BUILD-CHECK.py.txt` `main` checks the `hayes_verify` import root once, before dispatching any mode; `--independent` prints each child's `IMPORT ROOT` line as well as its last line. Self-test cases are added (R51-170).

## R51-165, the CR5129R3-I3 fix route (developer ruling, after R51-158)

Asked in call 1 of the three calls above; no option carried a preference.

### R51-165, header "R3-I3 route"

**Question as asked:** Route for CR5129R3-I3 (R51-158, Fix before F): the driver's porcelain guard compares 'git status --porcelain' lines, so it misses content changes to listed paths and new files inside collapsed untracked folders. Measured now: --untracked-files=all gives 292 lines vs 268, at about 100 ms. Whichever route, the printed count stays the normal porcelain count (268), which 51-40 and 51-30 read. Which route?

**Options offered, in order:**

- `All files + content digest` -- "The guard also snapshots the '--untracked-files=all' lines plus a sha256 of every listed file that exists, and requires both unchanged. The plan adds self-test cases."
- `All files, no digest` -- "The guard also compares the '--untracked-files=all' lines, which catches new files in collapsed folders but not content changes. The plan adds self-test cases."
- `Docstring records limit` -- "No code change. The driver docstring states that the guard compares status lines only."

**Option selected (verbatim):** "All files + content digest"

**Free-text notes (verbatim):** none

**Disposition.** `51-28-REHEARSAL.py.txt` also snapshots, at start, the `git status --porcelain --untracked-files=all` lines and a sha256 of every listed path that exists as a file, and requires both unchanged at every check; the printed count stays the normal porcelain count. Self-test cases are added (R51-170).

## R51-166, the CR5129R3-I4 fix route (developer ruling, after R51-159)

Asked in call 2 of the three calls above; no option carried a preference.

### R51-166, header "R3-I4 route"

**Question as asked:** Route for CR5129R3-I4 (R51-159, Fix before F): the driver's 'no N0 literal' source case regex (?m)^N0\b.*=\s*\d+ can't see the real binding, the indented lowercase 'n0 = len(start)' at :884. Which route?

**Options offered, in order:**

- `Widen regex` -- "N0_LITERAL_RE becomes (?mi)^\s*n0\b.*=\s*\d+, matching any indentation and either case. A self-test case confirms that it catches '        n0 = 268' and not 'n0 = len(start)'."
- `Relabel only` -- "The regex stays. The source case's label says it guards a module-level N0 only and names the behavioural case as the real guard. 0 new cases."

**Option selected (verbatim):** "Widen regex"

**Free-text notes (verbatim):** none

**Disposition.** `N0_LITERAL_RE` becomes `(?mi)^\s*n0\b.*=\s*\d+`; a self-test case confirms that it matches `        n0 = 268` and does not match `n0 = len(start)`.

## R51-167, the CR5129R3-I5 fix route (developer ruling, after R51-160)

Asked in call 2 of the three calls above; no option carried a preference.

### R51-167, header "R3-I5 route"

**Question as asked:** Route for CR5129R3-I5 (R51-160, Fix before F): 51-44-AMEND-CHECK checks only that DRIVER_TOTAL looks like a full pass ('SELF-TEST n/n'), never what the driver actually prints. The I3 and I4 fixes change the driver again, so a new amend check is needed anyway (next question). Which route?

**Options offered, in order:**

- `Run driver in new check` -- "The new amend check runs the driver's '--self-test' at HEAD and requires its last line to equal the pinned total. 51-44-AMEND-CHECK is left as committed (its pins go stale, as 51-38's did; disclosed)."
- `Edit 51-44's check too` -- "51-44-AMEND-CHECK itself is also edited to run the driver and compare, and the new amend check does the same."

**Option selected (verbatim):** "Run driver in new check"

**Free-text notes (verbatim):** none

**Disposition.** The R3 fix set's new amend check runs the driver's `--self-test` at HEAD and requires its last line to equal the pinned total. `51-44-AMEND-CHECK.py.txt` is not edited; its driver pins go stale and that is disclosed, as 51-38's were.

## R51-168, how 51-40 meets the R3 driver (developer ruling, consequence of R51-158 and R51-159)

Asked in call 2 of the three calls above; no option carried a preference.

### R51-168, header "51-40 pins"

**Question as asked:** 51-40 pins (consequence of R51-158 and R51-159): R51-151 made 51-40 :64, :107, :109 and :120 name driver commit 8d8c7e9992 and 'SELF-TEST 72/72'. The I3 and I4 fixes commit a new driver with a new total, so 51-40 checks 6 and 7 would stop as written. How should 51-40 meet the new driver?

**Options offered, in order:**

- `Amend 51-40 again` -- "The last R3 fix plan edits 51-40 :64, :107, :109 and :120 line-neutrally to name the new driver commit and total. Its amend check covers those lines, and 51-40 joins the R4 surface."
- `Dispatch-prompt substitution` -- "No plan edit. When dispatching 51-40, the orchestrator writes the new driver commit and total into the prompt as a recorded substitution."
- `Leave 51-40 as written` -- "No edit. 51-40 stops at checks 6 and 7 when it runs, and you rule there."

**Option selected (verbatim):** "Amend 51-40 again"

**Free-text notes (verbatim):** none

**Disposition.** The last R3 fix plan edits 51-40 :64, :107, :109 and :120 line-neutrally to name the new driver commit and its self-test total; its amend check covers those lines; `51-40-PLAN.md` joins the R4 review surface. 51-40's frontmatter is not edited.

## R51-169, how the R3 fix plans and R4 fit before 51-40 and 51-30 (developer ruling, 51-39 Task 2)

Asked in call 2 of the three calls above; no option carried a preference.

### R51-169, header "R3 order"

**Question as asked:** Order: how do the R3 fix plans (51-45+) and the R4 review fit before 51-40 and 51-30? The R3 fixes add no pytest test, so 51-30 :72's counts are unchanged.

**Options offered, in order:**

- `By id inside 51-39` -- "As R51-149: dispatch 51-45+ by explicit id, run R4 to 51-29-REVIEW-R4.md (CR5129R4-) inside 51-39 Task 2's loop, commit 51-39's SUMMARY when the loop ends, then '--gaps-only' runs 51-40 and 51-30. No frontmatter edits."
- `Amend and re-wave` -- "The last fix plan also edits 51-40 :5 and :6 line-neutrally so that 51-40 depends on it. 51-39's SUMMARY still comes before '--gaps-only'."

**Option selected (verbatim):** "By id inside 51-39"

**Free-text notes (verbatim):** none

**Disposition.** The R3 fix plans, numbered from 51-45, are dispatched by explicit id; the R4 review (`51-29-REVIEW-R4.md`, ids `CR5129R4-`) follows inside 51-39 Task 2's loop; 51-39's SUMMARY is committed when that loop ends; only then does `--gaps-only` run 51-40 and 51-30. No frontmatter is edited, and `--gaps-only` is not used while 51-39 or any fix plan lacks a SUMMARY.

## R51-170, self-test cases in the R3 fixes (developer ruling, 51-39 Task 2)

Asked in call 3 of the three calls above; no option carried a preference.

### R51-170, header "Self-tests"

**Question as asked:** R51-150 covered new self-test cases for the R2 fixes. The R3 fixes add cases to the build check (I1 existing-path refusal, I2 every-mode import root and child lines), to the driver (I3 all-files and digest guard, I4 widened regex), and to the new amend check (I5 driver-total comparison). Each case comes with in-memory disarm legs as before. Are those within these rulings?

**Options offered, in order:**

- `Within the rulings` -- "New --self-test cases in the three .py.txt scripts are covered, as under R51-131 and R51-150. The plans state the new totals, and the records carry them."
- `Rule each count` -- "Each script's new case count needs its own ruling, asked again with the case lists."

**Option selected (verbatim):** "Within the rulings"

**Free-text notes (verbatim):** none

**Disposition.** New `--self-test` cases, with in-memory disarm legs, in `51-31-BUILD-CHECK.py.txt`, `51-28-REHEARSAL.py.txt` and the R3 fix set's new amend check are within R51-163..R51-167; the plans state the resulting totals and the records carry them. No pytest test is added by the R3 fixes.

## R51-171, how the existing self-test fixtures meet R51-163 and R51-165 (developer ruling)

Raised by the CR5129R3 gap planner as a Q8 stop (blocks 51-45 and 51-46). Asked in one call of the
orchestrator's own `AskUserQuestion` with R51-172; no option carried a preference.

### R51-171, header "Q-R3-1"

**Question as asked:** Q-R3-1 (blocks 51-45 and 51-46): R51-163 and R51-165 make existing self-test fixtures fail, although no existing label, assertion or expected outcome needs to change. Build check, measured in memory: 'SELF-TEST 21 passed, 2 failed'. 'independent differing builds exit 1' reuses the a.json/b.json the case before it wrote, and 'distinct rule disarmed lets a duplicate through' reuses the a.json the compare case wrote, so the new existing-path refusal fires on both. Driver, measured in memory: 'SELF-TEST 70/72'. 51-42's run_main stub raises on the new 'status -z --untracked-files=all' call, so main refuses: two swap cases fail, and 'porcelain lines rule disarmed lets a swap through' passes only vacuously. The totals are the same under either option. How may the existing fixtures change?

**Options offered, in order:**

- `Adapt the fixtures` -- "Build check: the two runs use fresh output paths (one existing argument line edited in each case, plus one new 'fresh' line). Driver: run_main also stubs all_files_snapshot (its names tuple gains that name, plus one stub line)."
- `Insert-only` -- "No existing line is edited. Build check: inserted lines delete the self-test's own scratch outputs before those two runs; --independent itself still deletes nothing. Driver: inserted lines in self_test stub all_files_snapshot around the existing _cr5129r2_cases() call and restore it afterwards (no finally)."

**Option selected (verbatim):** "Adapt the fixtures"

**Free-text notes (verbatim):** none

**Disposition.** 51-45 and 51-46 take their plans' `Adapt the fixtures` branch exactly as written: in `51-31-BUILD-CHECK.py.txt` the two named cases use fresh output paths (one existing argument line edited in each, plus one new `fresh` line); in `51-28-REHEARSAL.py.txt` `run_main` also stubs `all_files_snapshot` (its names tuple gains that name, plus one stub line). No existing label, assertion or expected outcome changes; the planned totals stand.

## R51-172, whether the 51-30 (b) command keeps its per-round Critical count match (developer ruling)

Raised by the CR5129R3 gap planner as a Q8 stop (blocks 51-47). Asked with R51-171; no option carried
a preference.

### R51-172, header "Q-R3-2"

**Question as asked:** Q-R3-2 (blocks 51-47): R51-162 requires every Critical id of an earlier round to appear in 51-RULINGS-EXECUTE.md. As planned, the 51-30 (b) command also requires each earlier round to yield as many '### <id>:' Critical headings as its 'critical: <n>' line says, so a heading it cannot parse fails (b) instead of passing with no ids. That count match is not among R51-162's named assertions. Keep it?

**Options offered, in order:**

- `Keep the count match` -- "51-47 runs as written."
- `Drop the count match` -- "The planner revises 51-47 first: B_CODE, its length and sha256, row 3's wording, 51-30's expected sha256 and synthetic case k=4 all change."

**Option selected (verbatim):** "Keep the count match"

**Free-text notes (verbatim):** none

**Disposition.** 51-47 runs as written: the 51-30 `:137` (b) command also requires each earlier round to yield as many `### <id>:` Critical headings as its `critical: <n>` line states, and fails (b) otherwise.

## R51-173, how 51-47's synthetic (b) check is enforced (developer ruling)

Raised by the plan-checker over 51-45..51-47 (round 1, blocker B2) as a developer fork. Asked in one
call of the orchestrator's own `AskUserQuestion` with R51-174; no option carried a preference.

### R51-173, header "F1"

**Question as asked:** F1 (blocks 51-47; checker blocker B2): 51-47's synthetic check of the new 51-30 (b) command runs only from a scratchpad script, and standing rule S14 says a scratchpad path never counts. That check confirms that a ruled earlier Critical passes, and that an unruled one, a Critical in the highest round, or a miscounted round fails. Threat rows T-51-410 and T-51-411 rest on it. How should those rows be enforced?

**Options offered, in order:**

- `Commit the harness` -- "Commit it as a new $PH/51-47-PRECONDITION-B-CHECK.py.txt, a new path added to 51-47's permitted paths."
- `Cases in amend check` -- "Add the synthetic rounds k=1..4 as cases to 51-47-AMEND-CHECK.py.txt --self-test. This adds cases beyond R51-170's I5 driver-total cases, so the total rises above 15/15."
- `Accept both rows` -- "Change T-51-410 and T-51-411 to accept. The rationale is that the behaviour was measured at planning and recorded, and the bytes of the (b) command are pinned by sha256 in the amend check."

**Option selected (verbatim):** "Commit the harness"

**Free-text notes (verbatim):** none

**Disposition.** 51-47 commits its synthetic (b) harness as `$PH/51-47-PRECONDITION-B-CHECK.py.txt`, a new path added to 51-47's permitted paths, and T-51-410 and T-51-411 name that committed script. `51-47-AMEND-CHECK.py.txt`'s planned cases and totals are unchanged by this ruling. The new script joins the R4 review surface.

## R51-174, the two extra conditions in 51-47's driver-total check (developer ruling)

Raised by the plan-checker over 51-45..51-47 (round 1, warning W2); asked with R51-173; no option
carried a preference.

### R51-174, header "F2"

**Question as asked:** F2 (checker warning W2): R51-167's new amend check compares the driver's last self-test line with the pinned total. As planned, it also fails when the driver exits non-zero and when the working-tree driver differs from HEAD. R51-167's option named neither condition. Keep those two extra conditions?

**Options offered, in order:**

- `Keep both` -- "51-47's driver_total_problems keeps the returncode and tree-vs-HEAD checks (cases 12 and 13), as planned."
- `Drop both` -- "Only the last-line comparison stays. The planner removes the two conditions and their cases, and the totals change."

**Option selected (verbatim):** "Keep both"

**Free-text notes (verbatim):** none

**Disposition.** `driver_total_problems` in `51-47-AMEND-CHECK.py.txt` keeps the non-zero exit and work-tree-differs-from-HEAD failures and their cases 12 and 13, as planned.

## R51-175, CR5129R4-W1 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R4-W1 of `51-29-REVIEW-R4.md` (committed f5ce4c9ed0; round R4, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-175, header "R4-W1"

**Question as asked:** CR5129R4-W1 (Warning). The new 51-30 precondition (b) compares Critical headings with the `critical:` count only in earlier rounds. If the newest round says `critical: 0` but contains a `### ...-C1` heading, (b) still passes. Nothing triggers this today; R51-172's question named earlier rounds only. How do you rule?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "Route a gap plan that makes (b) count Critical headings in the highest round too, then run an R5 review round."
- `Accept, recorded` -- "Record it as accepted. The orchestrator's by-hand check of every round file (R51-152) still reads the headings."
- `Not ruling now` -- "Leave it open. The loop cannot end while an R4 finding is unruled."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R4-W1 is fixed before the new F by a further gap plan (51-48 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R5 (`51-29-REVIEW-R5.md`, ids `CR5129R5-`) on a fixed
path list (51-39 Task 2).

## R51-176, CR5129R4-I1 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R4-I1 of `51-29-REVIEW-R4.md` (committed f5ce4c9ed0; round R4, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-176, header "R4-I1"

**Question as asked:** CR5129R4-I1 (Info). Precondition (b) treats an earlier Critical as ruled if its id appears anywhere in 51-RULINGS-EXECUTE.md, including inside a `Not ruling now` record. This matches R51-162's wording ("appear in the rulings file"). How do you rule?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "Route a gap plan that tightens what counts as ruled, then run an R5 review round."
- `Accept, recorded` -- "Record it as accepted. The check works as R51-162 worded it."
- `Not ruling now` -- "Leave it open."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R4-I1 is fixed before the new F by a further gap plan (51-48 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R5 (`51-29-REVIEW-R5.md`, ids `CR5129R5-`) on a fixed
path list (51-39 Task 2).

## R51-177, CR5129R4-I2 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R4-I2 of `51-29-REVIEW-R4.md` (committed f5ce4c9ed0; round R4, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-177, header "R4-I2"

**Question as asked:** CR5129R4-I2 (Info). The 51-46 driver's content-digest guard fails the roughly one-hour 51-40 re-run if anything outside it writes to the tree during the run, for example `.vs/`, `.planning/state.json` or the pending CLAUDE.md swap. The 51-40 plan does not warn about this. How do you rule?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "Route a gap plan that amends 51-40 with the warning (or changes the guard), then run an R5 review round."
- `Accept, recorded` -- "Record it as accepted. The orchestrator puts the hazard in the 51-40 dispatch prompt and leaves those paths untouched during the run."
- `Not ruling now` -- "Leave it open."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R4-I2 is fixed before the new F by a further gap plan (51-48 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R5 (`51-29-REVIEW-R5.md`, ids `CR5129R5-`) on a fixed
path list (51-39 Task 2).

## R51-178, CR5129R4-I3 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R4-I3 of `51-29-REVIEW-R4.md` (committed f5ce4c9ed0; round R4, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-178, header "R4-I3"

**Question as asked:** CR5129R4-I3 (Info). The 51-30 (b) one-liner fails closed in two edge cases. A stray `51-29-REVIEW*.md` draft causes a traceback, and an indented `  critical: ` line in a report body makes the count 2. Both cases fail, and neither passes falsely. How do you rule?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "Route a gap plan that hardens the parsing, then run an R5 review round."
- `Accept, recorded` -- "Record it as accepted. Both cases fail safe."
- `Not ruling now` -- "Leave it open."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R4-I3 is fixed before the new F by a further gap plan (51-48 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R5 (`51-29-REVIEW-R5.md`, ids `CR5129R5-`) on a fixed
path list (51-39 Task 2).

## R51-179, CR5129R4-I4 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R4-I4 of `51-29-REVIEW-R4.md` (committed f5ce4c9ed0; round R4, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-179, header "R4-I4"

**Question as asked:** CR5129R4-I4 (Info). The committed 51-47-PRECONDITION-B-CHECK.py.txt also tests the live phase. So it reports 10/11 whenever the newest round has a Critical, even though its synthetic cases are fine. Its bash-quoting case only inspects the command's bytes and never runs bash. No gate plan runs this check. How do you rule?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "Route a gap plan that separates the live case and makes the bash case actually run bash, then run an R5 review round."
- `Accept, recorded` -- "Record it as accepted. No gate plan runs this check."
- `Not ruling now` -- "Leave it open."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R4-I4 is fixed before the new F by a further gap plan (51-48 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R5 (`51-29-REVIEW-R5.md`, ids `CR5129R5-`) on a fixed
path list (51-39 Task 2).

## R51-180, CR5129R4-I5 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R4-I5 of `51-29-REVIEW-R4.md` (committed f5ce4c9ed0; round R4, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-180, header "R4-I5"

**Question as asked:** CR5129R4-I5 (Info). In 51-31-BUILD-CHECK.py.txt, the "or are symlinks" clause of existing_outputs never fires, because the paths are already resolved when it runs. The refusal of an existing output path still holds; only the docstring claims more than the code does. How do you rule?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "Route a gap plan that corrects the docstring or the check, then run an R5 review round."
- `Accept, recorded` -- "Record it as accepted. The guarantee holds; only the docstring overstates."
- `Not ruling now` -- "Leave it open."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R4-I5 is fixed before the new F by a further gap plan (51-48 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R5 (`51-29-REVIEW-R5.md`, ids `CR5129R5-`) on a fixed
path list (51-39 Task 2).

## R51-181, CR5129R4-I6 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R4-I6 of `51-29-REVIEW-R4.md` (committed f5ce4c9ed0; round R4, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (4 and 3 findings); no option
carried a preference.

### R51-181, header "R4-I6"

**Question as asked:** CR5129R4-I6 (Info). 51-30 precondition (a), 51-40's driver pins (59e1c67ca5, SELF-TEST 87/87) and the 51-47 amend check's pins all name the R3 fix set. Any R4 fix plan that changes the driver or adds plans 51-48+ makes them stale again. You have already ruled W1, I1, I2 and I3 Fix before F. How do you rule?

**Options offered, in order:**

- `Fix before F (gap plan)` -- "The R4 gap plans also re-amend 51-30 (a), the 51-40 pins and the amend-check pins to name the R4 fix set, then run an R5 review round."
- `Accept, recorded` -- "Record it as accepted. The pins stay at the R3 set, and later steps note the staleness at dispatch."
- `Not ruling now` -- "Leave it open."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R4-I6 is fixed before the new F by a further gap plan (51-48 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R5 (`51-29-REVIEW-R5.md`, ids `CR5129R5-`) on a fixed
path list (51-39 Task 2).

## Routes for the CR5129R4 fixes (R51-182..R51-190)

Asked by the orchestrator before the CR5129R4 gap planner was dispatched, in three calls of its own
`AskUserQuestion` (R51-182..R51-185 in call 1, R51-186..R51-189 in call 2, R51-190 in call 3); no
option carried a preference. CR5129R4-I6 (R51-181) was not asked a separate route for 51-30 (a) and
the 51-40 lines: it takes the fix its ruling's option named; R51-188 rules only how its amend-check
pins are met.

## R51-182, the CR5129R4-W1 fix route (developer ruling, after R51-175)

Asked in call 1 of the three calls above; no option carried a preference.

### R51-182, header "W1 route"

**Question as asked:** Route for CR5129R4-W1 (R51-175, Fix before F). Today the 51-30 :137 precondition (b) code compares Critical headings with the `critical:` count only in earlier rounds, so a newest round reading `critical: 0` with a `### ...-C1` heading passes. Which route?

**Options offered, in order:**

- `Count every round` -- "Line-neutral edit of the :137 code: the heading count must match `critical: <n>` in every round, including the newest. The id-in-rulings test stays on earlier rounds only. Adds a synthetic case (newest round with a Critical heading but critical: 0) plus a disarm leg. The 957-byte and sha256 pins change."
- `Hand check in 51-30` -- "No code change. A line-neutral edit of 51-30's text adds an orchestrator hand check that the newest round has no `### CR5129R<n>-C` heading."

**Option selected (verbatim):** "Count every round"

**Free-text notes (verbatim):** none

**Disposition.** The 51-30 :137 (b) code is edited line-neutrally so that every round's `### <id>:` Critical heading count must equal its `critical: <n>` value, the highest round included; the id-in-rulings test stays on earlier rounds only. A synthetic case (highest round with a Critical heading and `critical: 0`) and its disarm leg are added; the B_CODE length and sha256 pins change.

## R51-183, the CR5129R4-I1 fix route (developer ruling, after R51-176)

Asked in call 1 of the three calls above; no option carried a preference.

### R51-183, header "I1 route"

**Question as asked:** Route for CR5129R4-I1 (R51-176, Fix before F). Precondition (b) counts an earlier Critical as ruled if its id appears anywhere in 51-RULINGS-EXECUTE.md, even in a `Not ruling now` record. Which route?

**Options offered, in order:**

- `Code: Fix-before-F record` -- "Each earlier Critical id must head a ruling section whose `**Option selected (verbatim):**` line reads "Fix before F (gap plan)". Adds synthetic cases plus disarm legs."
- `Code: record + SUMMARY` -- "As the first option, and the gap plan routed for that id must also have a committed SUMMARY. This needs a way to map ids to plans, so expect a larger one-liner or a new helper."
- `Hand check in 51-30` -- "No code change. A line-neutral edit of 51-30's text: for each earlier Critical id, the orchestrator confirms a Fix-before-F ruling whose fix plan's SUMMARY is committed."

**Option selected (verbatim):** "Code: Fix-before-F record"

**Free-text notes (verbatim):** none

**Disposition.** The 51-30 :137 (b) code requires each earlier-round Critical id to head a ruling section of `51-RULINGS-EXECUTE.md` whose `**Option selected (verbatim):**` line reads "Fix before F (gap plan)"; a mere mention of the id no longer counts. No fix-plan SUMMARY test is added. Synthetic cases and disarm legs are added.

## R51-184, the CR5129R4-I2 fix route (developer ruling, after R51-177)

Asked in call 1 of the three calls above; no option carried a preference.

### R51-184, header "I2 route"

**Question as asked:** Route for CR5129R4-I2 (R51-177, Fix before F). The driver's content-digest guard turns any outside write during the roughly one-hour 51-40 run into REHEARSAL FAIL, for example `.vs/`, `.planning/state.json`, `.planning/milestone.lock`, root STATE.md or a CLAUDE.md edit. Which route?

**Options offered, in order:**

- `Warn in 51-40` -- "No driver change. A line-neutral edit of 51-40 Task 2 tells you not to open the worktree in an IDE or edit tracked or untracked files during the run, and to re-run on a content FAIL."
- `Exclude named paths` -- "Driver change: the digest skips `.vs/`, `.planning/state.json`, `.planning/milestone.lock` and root `STATE.md`. Their status lines are still compared. Adds self-test cases. New driver commit and total."
- `Both` -- "The driver exclusion, plus the 51-40 warning for every other path, including CLAUDE.md."

**Option selected (verbatim):** "Warn in 51-40"

**Free-text notes (verbatim):** none

**Disposition.** `51-28-REHEARSAL.py.txt` is not changed (driver `59e1c67ca5`, `SELF-TEST 87/87` stand). 51-40 Task 2 is edited line-neutrally to tell the developer not to open the worktree in an IDE or edit tracked or untracked files during the run, and to re-run on a content FAIL.

## R51-185, the CR5129R4-I3 fix route (developer ruling, after R51-178)

Asked in call 1 of the three calls above; no option carried a preference.

### R51-185, header "I3 route"

**Question as asked:** Route for CR5129R4-I3 (R51-178, Fix before F). The (b) one-liner breaks with a traceback on a stray `51-29-REVIEW*.md` that isn't a round file. It also counts `  critical: ` lines anywhere in the file, so a quoted frontmatter block in the body makes the count 2. Which route?

**Options offered, in order:**

- `Frontmatter, refuse strays` -- "Count `critical:` only inside the frontmatter. A non-round glob match makes (b) print `PRECONDITION B False` and name the file, with no traceback. Adds synthetic cases plus disarm legs."
- `Frontmatter, skip strays` -- "Count only inside the frontmatter. Non-round names are ignored, and (b) reads only `51-29-REVIEW.md` and `51-29-REVIEW-R<n>.md`. Adds synthetic cases plus disarm legs."
- `Reviewer text only` -- "No code change. A line-neutral edit tells reviewers in 51-39 Task 2 not to repeat the critical line in the body or create other `51-29-REVIEW*.md` names."

**Option selected (verbatim):** "Frontmatter, refuse strays"

**Free-text notes (verbatim):** none

**Disposition.** The 51-30 :137 (b) code counts `  critical: ` lines only inside each round's frontmatter, and a `51-29-REVIEW*.md` match that is neither `51-29-REVIEW.md` nor `51-29-REVIEW-R<n>.md` makes (b) print `PRECONDITION B False` naming the file, without a traceback. Synthetic cases and disarm legs are added.

## R51-186, the CR5129R4-I4 fix route (developer ruling, after R51-179)

Asked in call 2 of the three calls above; no option carried a preference.

### R51-186, header "I4 route"

**Question as asked:** Route for CR5129R4-I4 (R51-179, Fix before F). 51-47-PRECONDITION-B-CHECK.py.txt counts a live-phase case in its N/N total, so it reports 10/11 whenever the newest round has a Critical. Its bash-quoting case only inspects bytes. Note: on this machine a bare `bash` may resolve to WSL's System32 bash, so the plan must name the Git Bash executable. Which route?

**Options offered, in order:**

- `Split live + run bash` -- "The live-phase result prints on its own line, outside the synthetic N/N total. The bash case runs the extracted :137 command once through the named Git Bash with `PH` set to a synthetic phase. Committed as a new check file or an edit of 51-47's, as the planner decides within the permitted paths."
- `Drop live + run bash` -- "Remove the live-phase case; 51-30 :137 itself is the live check. The bash case runs through the named Git Bash as above."

**Option selected (verbatim):** "Split live + run bash"

**Free-text notes (verbatim):** none

**Disposition.** The (b) check harness prints the live-phase result on its own line, outside its synthetic N/N total, and its bash case runs the extracted :137 command once through a named Git Bash executable (not a bare `bash`) with `PH` set to a synthetic phase. Whether that is a new check file or an edit of `51-47-PRECONDITION-B-CHECK.py.txt` is the planner's choice within the plan's permitted paths.

## R51-187, the CR5129R4-I5 fix route (developer ruling, after R51-180)

Asked in call 2 of the three calls above; no option carried a preference.

### R51-187, header "I5 route"

**Question as asked:** Route for CR5129R4-I5 (R51-180, Fix before F). In 51-31-BUILD-CHECK.py.txt, the "or are symlinks" clause of existing_outputs never fires, because it receives already-resolved paths. The existing-path refusal still holds. A real symlink in a test may need Windows developer mode. Which route?

**Options offered, in order:**

- `Drop the clause` -- "Remove the dead symlink clause and correct the docstring. The self-test total is unchanged, apart from any source case the planner needs."
- `Check unresolved argument` -- "existing_outputs checks the raw, unresolved argument, so a dangling symlink is refused. Adds a self-test case that stubs is_symlink in memory (no real symlink) plus a disarm leg."

**Option selected (verbatim):** "Drop the clause"

**Free-text notes (verbatim):** none

**Disposition.** `51-31-BUILD-CHECK.py.txt` `existing_outputs` loses its dead symlink clause and its docstring is corrected; no behaviour changes, and the self-test total is unchanged apart from any source case the planner needs.

## R51-188, the amend-check pins under CR5129R4-I6 (developer ruling, after R51-181)

Asked in call 2 of the three calls above; no option carried a preference.

### R51-188, header "Amend check"

**Question as asked:** Amend-check pins under CR5129R4-I6 (R51-181). The W1, I1 and I3 routes change the 51-30 :137 code, so 51-47-AMEND-CHECK.py.txt's B_CODE, its 957-byte length and sha256 go stale, and its 51-30 and 51-40 line pins drift. How is that met?

**Options offered, in order:**

- `New amend check` -- "The last R4 fix plan adds a new amend check that pins the new :137 code, the R4 line edits and the driver total. 51-47-AMEND-CHECK.py.txt is left as committed; its pins go stale and that is disclosed, as 51-44's were."
- `Edit 51-47's check` -- "51-47-AMEND-CHECK.py.txt is edited to the new pins. No new amend-check file."

**Option selected (verbatim):** "New amend check"

**Free-text notes (verbatim):** none

**Disposition.** The last R4 fix plan adds a new amend check pinning the new :137 code, the R4 line edits and the driver total. `51-47-AMEND-CHECK.py.txt` is not edited; its pins go stale and that is disclosed, as 51-44's were.

## R51-189, how the R4 fix plans and R5 fit before 51-40 and 51-30 (developer ruling, 51-39 Task 2)

Asked in call 2 of the three calls above; no option carried a preference.

### R51-189, header "Order"

**Question as asked:** Order: how do the R4 fix plans (51-48 onward) and the R5 review fit before 51-40 and 51-30? Under your I2 route the driver does not change, so 51-40's driver pins (59e1c67ca5, 87/87) stay valid. The R4 fixes add no pytest test.

**Options offered, in order:**

- `By id inside 51-39` -- "As R51-169: dispatch 51-48 onward by explicit id; R5 goes to 51-29-REVIEW-R5.md (CR5129R5-) inside 51-39 Task 2's loop; commit 51-39's SUMMARY when the loop ends; then `--gaps-only` runs 51-40 and 51-30. No frontmatter edits."
- `Amend and re-wave` -- "The last fix plan also edits 51-40 :5 and :6 line-neutrally so that 51-40 depends on it. 51-39's SUMMARY still comes before `--gaps-only`."

**Option selected (verbatim):** "By id inside 51-39"

**Free-text notes (verbatim):** none

**Disposition.** The R4 fix plans, numbered from 51-48, are dispatched by explicit id; the R5 review (`51-29-REVIEW-R5.md`, ids `CR5129R5-`) follows inside 51-39 Task 2's loop; 51-39's SUMMARY is committed when that loop ends; only then does `--gaps-only` run 51-40 and 51-30. No frontmatter is edited.

## R51-190, self-test cases in the R4 fixes (developer ruling, 51-39 Task 2)

Asked in call 3 of the three calls above; no option carried a preference.

### R51-190, header "Cases"

**Question as asked:** R51-170 covered new self-test cases for the R3 fixes. The R4 fixes add cases to: the (b) check harness (W1 every-round count, I1 Fix-before-F record, I3 frontmatter and stray refusal, I4 split live result and real Git Bash run), the new amend check (new pins), and possibly a source case in the build check (I5). Each case comes with in-memory disarm legs as before. Are those within these rulings?

**Options offered, in order:**

- `Within the rulings` -- "New self-test cases and synthetic cases in those .py.txt scripts are covered, as under R51-150 and R51-170. The plans state the new totals, and the records carry them."
- `Rule each count` -- "Each script's new case count needs its own ruling, asked again with the case lists."

**Option selected (verbatim):** "Within the rulings"

**Free-text notes (verbatim):** none

**Disposition.** New self-test and synthetic cases, with in-memory disarm legs, in the (b) check harness, the R4 fix set's new amend check and `51-31-BUILD-CHECK.py.txt` are within R51-182..R51-188; the plans state the resulting totals and the records carry them. No pytest test is added by the R4 fixes.

## R51-191, what the last R4 plan does to the 51-40 driver-pin lines (developer ruling)

Raised by the CR5129R4 gap planner as a Q8 stop (blocks 51-50). Asked in one call of the
orchestrator's own `AskUserQuestion` with R51-192 and R51-193; no option carried a preference.

### R51-191, header "Q-R4-1"

**Question as asked:** Q-R4-1 (blocks 51-50). R51-181 says the R4 plans re-amend 51-40's driver pins to name the R4 fix set. But under R51-184 the driver does not change, so the pins are still correct: :107 names 59e1c67ca5, :64, :109 and :120 name SELF-TEST 87/87, and :62 names 'the 51-46 driver'. What does the last R4 plan do to those lines?

**Options offered, in order:**

- `No pin-line edit` -- ":62, :64, :107, :109 and :120 stay as written. The new amend check re-pins them: driver commit 59e1c67ca5 with subject fix(51-46):, and the driver's --self-test compared with SELF-TEST 87/87. It also checks that those lines are unchanged since 51-48's P0."
- `Annotate :64` -- "A line-neutral edit of 51-40 :64 so its parenthetical names the R4 set, e.g. '(51-46, R51-168; unchanged by 51-48..51-50, R51-184)'. The other pin lines stay. The amend check covers :64."

**Option selected (verbatim):** "No pin-line edit"

**Free-text notes (verbatim):** none

**Disposition.** 51-40 :62, :64, :107, :109 and :120 are not edited. 51-50's new amend check re-pins them: driver commit `59e1c67ca5` with subject `fix(51-46):`, the driver's `--self-test` compared with `SELF-TEST 87/87`, and those lines unchanged since 51-48's P0. This is how R51-181's "51-40 pins" clause is met under R51-184.

## R51-192, how the R51-184 warning's re-run works (developer ruling)

Raised by the CR5129R4 gap planner as a Q8 stop (blocks 51-50); asked with R51-191 and R51-193; no
option carried a preference.

### R51-192, header "Q-R4-2"

**Question as asked:** Q-R4-2 (blocks 51-50). R51-184's warning says to re-run on a content FAIL, but as 51-40 Task 2 stands a re-run cannot pass. The FAIL branch commits the ledger section first, and the verify reads the first re-run-2 section. The driver refuses an existing --clones path. The verify requires the REPO_ROOT lines to be under r51-28-clones-3. Task 2 also says not to delete <CLONES>. How should the warning's re-run work?

**Options offered, in order:**

- `Warning only` -- "A line-neutral edit of 51-40 :137-:138 only. Before the run you are told not to open the worktree in an IDE or edit files, and that a content FAIL is re-run. The FAIL branch is unchanged: the ledger commit stands, nothing more runs, and you are asked then how the re-run handles its clones path and ledger."
- `Warning + in-plan re-run` -- "Line-neutral edits of :137-:138 and the FAIL branch. A REHEARSAL FAIL whose every reason is 'FAIL PORCELAIN: content changed since start:' appends no ledger section and commits nothing. The orchestrator renames <CLONES> to a new name under <SP> (nothing is deleted) and re-runs the same command once. Any other FAIL takes the existing branch."

**Option selected (verbatim):** "Warning only"

**Free-text notes (verbatim):** none

**Disposition.** 51-50 edits only 51-40 :137-:138, line-neutrally: before the run the developer is told not to open the worktree in an IDE or edit files, and that a content FAIL is re-run. The FAIL branch is unchanged; on a FAIL the ledger commit stands, nothing more runs, and the re-run's clones path and ledger handling are asked of the developer then.

## R51-193, the planner's reading of R51-183 (developer ruling)

Raised by the CR5129R4 gap planner as a reading it took (not a stop); asked with R51-191 and
R51-192; no option carried a preference.

### R51-193, header "R51-183 read"

**Question as asked:** Planner's reading of R51-183 (I1), not a stop. The new (b) code accepts an earlier Critical id when at least one '## R51-<nnn>, <id> disposition (' section has the option line "Fix before F (gap plan)". So an id first ruled Fix before F and later re-ruled differently would still pass. Today 32 headings name 32 distinct ids, and no Critical has ever been ruled. Keep this reading?

**Options offered, in order:**

- `At least one section` -- "As planned: 51-49 stands. T-51-433 is recorded as accept."
- `Every section` -- "Every disposition section headed by that id must read Fix before F. The planner revises 51-49: B_CODE and its pins change, and one more harness case and its leg are added."

**Option selected (verbatim):** "At least one section"

**Free-text notes (verbatim):** none

**Disposition.** 51-49 stands as planned: an earlier Critical id passes (b) when at least one `## R51-<nnn>, <id> disposition (` section carries `**Option selected (verbatim):** "Fix before F (gap plan)"`. T-51-433 stays `accept`.

## R51-194, CR5129R5-W1 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R5-W1 of `51-29-REVIEW-R5.md` (committed 7843414cfb; round R5, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2 findings). The
"Recommended (my pick)" text in an option description was the orchestrator's own mark, and the
question said so.

### R51-194, header "R5-W1"

**Question as asked:** CR5129R5-W1 (Warning): precondition (b) at 51-30 line 137 does not tie a Critical id to its round, and does not require ids to be unique. So one 'Fix before F' ruling can cover another round's Critical, or two Criticals in one round. I reproduced all three cases, and each printed PRECONDITION B True: round 2 re-uses round 1's id CR5129-C1; round 2 reads 'critical: 2' with both headings C1; round 2 holds a CR5129R7-C1 id. No step fails today, since there are no Criticals. A fix changes the pinned (b) code, so it needs a new amend check and another review round. (Recommended is my own pick.)

**Options offered, in order:**

- `Fix before F (gap plan)` -- "Recommended (my pick). A gap plan adds round-prefix and uniqueness terms to (b), line-neutral, with a new amend check, then review round R6."
- `Accept, recorded` -- "Carry it as a recorded residual. (b) stays as it is; this matters only if a later round has a Critical."
- `Not ruling now` -- "Pauses the gap set before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R5-W1 is fixed before the new F by a further gap plan (51-51 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R6 (`51-29-REVIEW-R6.md`, ids `CR5129R6-`) on a fixed
path list (51-39 Task 2).

## R51-195, CR5129R5-W2 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R5-W2 of `51-29-REVIEW-R5.md` (committed 7843414cfb; round R5, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2 findings). The
"Recommended (my pick)" text in an option description was the orchestrator's own mark, and the
question said so.

### R51-195, header "R5-W2"

**Question as asked:** CR5129R5-W2 (Warning): nothing in 51-49-PRECONDITION-B-CHECK.py.txt proves that the 'Fix before F' line has to sit in the section the id itself heads. I reproduced it: a mutant of (b) that tests the heading and the option separately passes all 11 of the check's synthetic phases. On a phase where the id's own section says Not ruling now and another id's section says Fix before F, the real code prints False and the mutant prints True. T-51-425 names this check as its mitigation. No step fails; the (b) code is correct, the check just doesn't prove it. The fix adds one synthetic phase and its disarm leg. (Recommended is my own pick.)

**Options offered, in order:**

- `Fix before F (gap plan)` -- "Recommended (my pick). A gap plan adds the cross-section phase and its in-memory disarm leg to the check; the (b) code is unchanged."
- `Accept, recorded` -- "Carry it as a recorded residual; T-51-425's check stays weaker than its mitigation text says."
- `Not ruling now` -- "Pauses the gap set before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R5-W2 is fixed before the new F by a further gap plan (51-51 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R6 (`51-29-REVIEW-R6.md`, ids `CR5129R6-`) on a fixed
path list (51-39 Task 2).

## R51-196, CR5129R5-I1 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R5-I1 of `51-29-REVIEW-R5.md` (committed 7843414cfb; round R5, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2 findings). The
"Recommended (my pick)" text in an option description was the orchestrator's own mark, and the
question said so.

### R51-196, header "R5-I1"

**Question as asked:** CR5129R5-I1 (Info): the per-round Critical heading count only sees the exact '### CR5129...-C<n>' shape. A highest round reading 'critical: 0' still passes with a '### CR-01:' or '### BL-01:' heading (the reviewer agent's own template ids), with '##' or '####' headings, or with a lower-case id. I reproduced all six variants as True. To matter, it needs a frontmatter slip and an odd heading together. (Recommended is my own pick.)

**Options offered, in order:**

- `Accept, recorded` -- "Recommended (my pick). It needs two independent slips, and the reviewer dispatch already pins the heading shape."
- `Fix before F (gap plan)` -- "Widen the heading match in (b): another change to the pinned code, with the same re-pin and review cost as W1."
- `Not ruling now` -- "Pauses the gap set before 51-40."

**Option selected (verbatim):** "Accept, recorded"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R5-I1 is accepted as a recorded residual, with no code or planning change. It is
named in a recorded ruling, so it does not hold the 51-39 loop open. This ruling closes only CR5129R5-I1.

## R51-197, CR5129R5-I2 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R5-I2 of `51-29-REVIEW-R5.md` (committed 7843414cfb; round R5, `critical: 0`). Asked in call
1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2 findings). The
"Recommended (my pick)" text in an option description was the orchestrator's own mark, and the
question said so.

### R51-197, header "R5-I2"

**Question as asked:** CR5129R5-I2 (Info): an earlier round with a non-integer value such as 'critical: one' crashes (b) with a ValueError traceback; I reproduced it. That fails closed (exit 1, no PRECONDITION B True), but it is a path R51-185 did not name, where it wanted a clean False rather than a traceback. No step fails today. (Recommended is my own pick.)

**Options offered, in order:**

- `Accept, recorded` -- "Recommended (my pick). It already fails closed; changing it only changes how the refusal looks."
- `Fix before F (gap plan)` -- "Make (b) print PRECONDITION B False with the file named, and add a case to the check (bundled with W1 if that is fixed)."
- `Not ruling now` -- "Pauses the gap set before 51-40."

**Option selected (verbatim):** "Accept, recorded"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R5-I2 is accepted as a recorded residual, with no code or planning change. It is
named in a recorded ruling, so it does not hold the 51-39 loop open. This ruling closes only CR5129R5-I2.

## R51-198, CR5129R5-I3 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R5-I3 of `51-29-REVIEW-R5.md` (committed 7843414cfb; round R5, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2 findings). The
"Recommended (my pick)" text in an option description was the orchestrator's own mark, and the
question said so.

### R51-198, header "R5-I3"

**Question as asked:** CR5129R5-I3 (Info): the new 51-40 line 138 warning speaks only to the developer. But the writer actually measured in this tree is the orchestrator's own context-monitor hook, which rewrites tracked .planning/STATE.md at about 75% context; GSD state helpers also write .planning/state.json. Either would turn the 51-40 run into a content FAIL. The warning also sits after the 'Run' instruction. It could only stop 51-40 Task 2, and only in the safe direction (a FAIL, never a false pass). (Recommended is my own pick.)

**Options offered, in order:**

- `Fix before F (gap plan)` -- "Recommended (my pick). A line-neutral edit makes the 51-40 warning also bind the orchestrator (no state helpers, start 51-40 well below the context-monitor threshold) and moves it before Run."
- `Accept, recorded` -- "Carry it as a recorded residual; an orchestrator write during 51-40 would show up as a content FAIL and go to the R51-192 re-run question."
- `Not ruling now` -- "Pauses the gap set before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R5-I3 is fixed before the new F by a further gap plan (51-51 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R6 (`51-29-REVIEW-R6.md`, ids `CR5129R6-`) on a fixed
path list (51-39 Task 2).

## R51-199, CR5129R5-I4 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R5-I4 of `51-29-REVIEW-R5.md` (committed 7843414cfb; round R5, `critical: 0`). Asked in call
2 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2 findings). The
"Recommended (my pick)" text in an option description was the orchestrator's own mark, and the
question said so.

### R51-199, header "R5-I4"

**Question as asked:** CR5129R5-I4 (Info): 51-30 precondition (a) now names 51-48..51-50, the same recurring pattern as R4-I6 and R3-I6. Any R5 'Fix before F' ruling makes it stale again, and since W1 and W2 are now ruled Fix, the next gap set will have to re-amend (a) once more. No step fails while R51-189 (by id inside 51-39) is followed. (Recommended is my own pick.)

**Options offered, in order:**

- `Fix before F (gap plan)` -- "Recommended (my pick). The R5 gap set amends (a) to name its own plans, as each earlier round did."
- `Accept, recorded` -- "Record the pattern only; the R5 gap set would still have to amend (a) or 51-30 precondition (a) fails."
- `Not ruling now` -- "Pauses the gap set before 51-40."

**Option selected (verbatim):** "Fix before F (gap plan)"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R5-I4 is fixed before the new F by a further gap plan (51-51 onward) written after
this ruling. Any route choice the finding leaves open, and anything the plan needs beyond what this
option names, is a separate question to the developer (Q8). Nothing is dispatched until those are
ruled. The fix diff is then reviewed in round R6 (`51-29-REVIEW-R6.md`, ids `CR5129R6-`) on a fixed
path list (51-39 Task 2).

## R51-200, the CR5129R5-W1 fix route (developer ruling, after R51-194)

Asked in call 1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2
questions); no option carried a preference.

### R51-200, header "W1 route"

**Question as asked:** Route for CR5129R5-W1 (R51-194, Fix before F). Today the 51-30 line 137 precondition (b) code accepts any CR5129 Critical id in any round file and never checks uniqueness, so one Fix-before-F record can stand for a re-filed id, a duplicated id, or a wrong-round prefix. Which route?

**Options offered, in order:**

- `Prefix + unique in code` -- "Line-neutral edit of the :137 code: each round's Critical ids must carry that round's prefix (CR5129-C for round 1, CR5129R<n>-C after) and be distinct within a round. Synthetic cases and disarm legs are added; the 1393-byte B_CODE and its sha256 pins change."
- `Hand check in 51-30` -- "No code change. A line-neutral edit of 51-30's text adds an orchestrator hand check that every round's Critical headings carry that round's prefix and no id repeats."

**Option selected (verbatim):** "Prefix + unique in code"

**Free-text notes (verbatim):** none

**Disposition.** The 51-30 :137 (b) code is edited line-neutrally so that each round's Critical ids carry that round's prefix (`CR5129-C` for round 1, `CR5129R<n>-C` after) and are distinct within a round. Synthetic cases and disarm legs are added; the 1393-byte B_CODE length and its sha256 pins change.

## R51-201, where the new (b) harness cases go (developer ruling, after R51-194 and R51-195)

Asked in call 1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2
questions); no option carried a preference.

### R51-201, header "B harness"

**Question as asked:** Where do the new (b) harness cases go (W1's cases if code changes, and W2's cross-section phase k12 with its two-any disarm leg, R51-195)? A :137 code change makes 51-49-PRECONDITION-B-CHECK.py.txt's B_CODE pin stale.

**Options offered, in order:**

- `New harness file` -- "As R51-186: a new $PH/51-5x-PRECONDITION-B-CHECK.py.txt carries the 23 cases plus the new ones; 51-49's file is left as committed, its stale output disclosed."
- `Edit 51-49's harness` -- "51-49-PRECONDITION-B-CHECK.py.txt is edited in place to the new pins and cases. No new harness file."

**Option selected (verbatim):** "New harness file"

**Free-text notes (verbatim):** none

**Disposition.** A new `$PH/51-5x-PRECONDITION-B-CHECK.py.txt` carries 51-49's 23 cases plus the W1 cases and W2's cross-section phase k12 with its two-any disarm leg. `51-49-PRECONDITION-B-CHECK.py.txt` is not edited; its stale output is disclosed.

## R51-202, the CR5129R5-I3 fix route (developer ruling, after R51-198)

Asked in call 1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2
questions); no option carried a preference.

### R51-202, header "I3 route"

**Question as asked:** Route for CR5129R5-I3 (R51-198, Fix before F). The 51-40 line 138 warning addresses only the developer, but the measured writer is the orchestrator's own context-monitor hook (STATE.md at ~75% context) and state.* helpers (state.json); and the warning sits after the 'Run' instruction on :136. Which route?

**Options offered, in order:**

- `Edit :138 only` -- "Line-neutral edit of :138: the warning also binds the orchestrator (start the run at low context use, call no gsd-sdk or state.* helper until it ends). It stays after the Run line."
- `Edit :136-:138` -- "Line-neutral edits of :136-:138 so the warning, with the orchestrator clause, comes before the Run instruction. The run command's bytes are unchanged."

**Option selected (verbatim):** "Edit :138 only"

**Free-text notes (verbatim):** none

**Disposition.** 51-40 :138 is edited line-neutrally so the warning also binds the orchestrator: start the run at low context use, and call no gsd-sdk or `state.*` helper until it ends. The warning stays after the Run line; :136 and :137 are not edited.

## R51-203, the CR5129R5-I4 fix route and the amend-check pins (developer ruling, after R51-199)

Asked in call 1 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2
questions); no option carried a preference.

### R51-203, header "I4 + amend"

**Question as asked:** Route for CR5129R5-I4 (R51-199, Fix before F) and the amend-check pins. 51-30 :135 precondition (a) must also name the R5 fix plans (51-51 onward), and the W1/I3 edits make 51-50-AMEND-CHECK.py.txt's line and B_CODE pins stale. How is that met?

**Options offered, in order:**

- `(a) + new amend check` -- "As R51-181/R51-188: (a) names the R5 fix plans; the last R5 plan adds a new amend check pinning the R5 edits, the 51-40 pin lines and the driver; 51-50's check left as committed, staleness disclosed."
- `(a) + edit 51-50's check` -- "(a) names the R5 fix plans; 51-50-AMEND-CHECK.py.txt is edited to the new pins. No new amend-check file."

**Option selected (verbatim):** "(a) + new amend check"

**Free-text notes (verbatim):** none

**Disposition.** 51-30 :135 precondition (a) also names the R5 fix plans (51-51 onward). The last R5 fix plan adds a new amend check pinning the R5 edits, the 51-40 pin lines and the driver. `51-50-AMEND-CHECK.py.txt` is not edited; its staleness is disclosed.

## R51-204, how the R5 fix plans and R6 fit before 51-40 and 51-30 (developer ruling, 51-39 Task 2)

Asked in call 2 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2
questions); no option carried a preference.

### R51-204, header "Order"

**Question as asked:** Order: how do the R5 fix plans (51-51 onward) and the R6 review fit before 51-40 and 51-30? Under these routes the driver does not change, so 51-40's driver pins (59e1c67ca5, 87/87) stay valid, and the R5 fixes add no pytest test.

**Options offered, in order:**

- `By id inside 51-39` -- "As R51-169/R51-189: dispatch 51-51 onward by explicit id; R6 goes to 51-29-REVIEW-R6.md (CR5129R6-) inside 51-39 Task 2's loop; commit 51-39's SUMMARY when the loop ends; then --gaps-only runs 51-40 and 51-30. No frontmatter edits."
- `Amend and re-wave` -- "The last fix plan also edits 51-40 :5 and :6 line-neutrally so that 51-40 depends on it. 51-39's SUMMARY still comes before --gaps-only."

**Option selected (verbatim):** "By id inside 51-39"

**Free-text notes (verbatim):** none

**Disposition.** The R5 fix plans, numbered from 51-51, are dispatched by explicit id; the R6 review (`51-29-REVIEW-R6.md`, ids `CR5129R6-`) follows inside 51-39 Task 2's loop; 51-39's SUMMARY is committed when that loop ends; only then does `--gaps-only` run 51-40 and 51-30. No frontmatter is edited.

## R51-205, self-test cases in the R5 fixes (developer ruling, 51-39 Task 2)

Asked in call 2 of two calls of the orchestrator's own `AskUserQuestion` (4 and 2
questions); no option carried a preference.

### R51-205, header "Cases"

**Question as asked:** R51-190 covered new self-test cases for the R4 fixes. The R5 fixes add cases to: the new (b) harness (W1 round-prefix and uniqueness cases, W2 cross-section phase k12 and its two-any disarm leg, plus the carried 23) and the new amend check (new pins, including the edited 51-40 :138). Each comes with in-memory disarm legs as before. Are those within these rulings?

**Options offered, in order:**

- `Within the rulings` -- "New self-test and synthetic cases in those .py.txt scripts are covered, as under R51-150, R51-170 and R51-190. The plans state the new totals, and the records carry them."
- `Rule each count` -- "Each script's new case count needs its own ruling, asked again with the case lists."

**Option selected (verbatim):** "Within the rulings"

**Free-text notes (verbatim):** none

**Disposition.** New self-test and synthetic cases, with in-memory disarm legs, in the new (b) harness and the R5 fix set's new amend check are within R51-200..R51-204; the plans state the resulting totals and the records carry them. No pytest test is added by the R5 fixes.

## R51-206, the prose clause on 51-30 :137 beside the R51-200 code edit (developer ruling)

Raised by the CR5129R5 gap planner as a Q8 stop (blocks 51-51 and 51-52). Asked in one call of the
orchestrator's own `AskUserQuestion`; no option carried a preference.

### R51-206, header "Q-R5-1"

**Question as asked:** Planner stop Q-R5-1 (blocks 51-51 and 51-52). R51-200 rules an edit of 'the :137 code' (round prefix + uniqueness). Both plans also add one prose clause to the same 51-30 line 137, before 'run': "every round's Critical ids carry that round's prefix (CR5129-C for round 1, CR5129R<n>-C after) and are distinct within the round (R51-200)". 51-49 did the same under R51-182 (its PROSE_A), and the R5 review raised nothing about that. No ruling names prose, though. Which?

**Options offered, in order:**

- `Code + prose clause` -- "Plans stand as written: line 137 becomes 2448 bytes; 51-30's text describes every rule the code enforces. 51-52's amend check has 4 EDITS rows."
- `Code only` -- "Drop the prose row: line 137 becomes 2303 bytes; the planner revises pins, case 23 and constants in both plans. 51-30's prose then under-describes (b)."
- `Code + reworded prose` -- "You supply or approve different wording (type it in Other/notes); the planner re-measures PROSE_REPL and the file pins."

**Option selected (verbatim):** "Code + prose clause"

**Free-text notes (verbatim):** none

**Disposition.** 51-51 and 51-52 stand as planned: besides the R51-200 code edit, 51-30 :137 gains the
one prose clause quoted above, before `run`; the line becomes 2448 bytes, and 51-52's amend check
carries four EDITS rows (:135, the :137 prose row, the :137 command row, :138). This ruling
authorizes that one clause only.

## R51-207, CR5129R6-W1 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R6-W1 of `51-29-REVIEW-R6.md` (committed 2b55a09aa3; round R6, `critical: 0`). Asked in one
call of the orchestrator's own `AskUserQuestion` (3 findings). The "Recommended (my pick)" text
in an option description was the orchestrator's own mark, and the question said so.

### R51-207, header "R6-W1"

**Question as asked:** CR5129R6-W1 (Warning): the new 51-51 (b) check tests the round-prefix rule only with round 2 sitting second in the list. Three in-memory mutants of that term pass all 16 synthetic phases; I reproduced all three. They read the round from list position instead of the file's number, replace '-C[0-9]+' with '.*', or use a match without the tail. On probe phases the real code prints False and each mutant prints True: rounds 1,3,5 with R3 holding CR5129R2-C1; round 1 holding CR5129R2-C1; round 2 holding CR5129R21-C1. T-51-445 names this check as its mitigation, the same pattern as R5-W2. No step fails today: the committed :137 code is correct and its sha256 is pinned twice. It matters only if a later round re-pins the (b) code. (Recommended is my own pick.)

**Options offered, in order:**

- `Accept, recorded` -- "Recommended (my pick). The code is right and sha-pinned in two places; the gap matters only on a future re-pin, and each Fix round so far has produced a new harness-strength finding. Accepting lets the loop close."
- `Fix before F (gap plan)` -- "A new harness file adds three phases (a round gap, a round-1 wrong prefix, an R21 id in round 2) plus positional and tail disarm legs; no code change. Then review round R7."
- `Not ruling now` -- "Pauses the gap set before 51-40."

**Option selected (verbatim):** "Accept, recorded"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R6-W1 is accepted as a recorded residual, with no code or planning change. `51-51-PRECONDITION-B-CHECK.py.txt` does not kill the positional, wildcard-tail or no-tail mutants of the R51-200 prefix term; T-51-445's mitigation is therefore weaker than its text for those three forms, and the committed :137 code is protected against them only by its sha256 pins (51-51 harness, 51-52 amend check). This ruling closes only CR5129R6-W1.

## R51-208, CR5129R6-I1 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R6-I1 of `51-29-REVIEW-R6.md` (committed 2b55a09aa3; round R6, `critical: 0`). Asked in one
call of the orchestrator's own `AskUserQuestion` (3 findings). The "Recommended (my pick)" text
in an option description was the orchestrator's own mark, and the question said so.

### R51-208, header "R6-I1"

**Question as asked:** CR5129R6-I1 (Info): precondition (b) does not require round numbers to run 1..N without gaps, so a missing round file goes unnoticed. I reproduced it: rounds 1, 2, 4 print PRECONDITION B True. Nothing fails today, since the live rounds are 1..6. If a round file were lost, (b) would pass instead of stopping. A fix adds a contiguity term to (b), which re-pins the code and needs a new harness, disarm legs and an amend check. (Recommended is my own pick.)

**Options offered, in order:**

- `Accept, recorded` -- "Recommended (my pick). Round files are committed and every round is recorded in the rulings file and in git; losing one would need a deletion that the porcelain checks see."
- `Fix before F (gap plan)` -- "Add n == list(range(1, len(n) + 1)) to (b), with a new harness, legs and amend check, then review round R7."
- `Not ruling now` -- "Pauses the gap set before 51-40."

**Option selected (verbatim):** "Accept, recorded"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R6-I1 is accepted as a recorded residual, with no code or planning change. Precondition (b) does not check that round numbers are contiguous. This ruling closes only CR5129R6-I1.

## R51-209, CR5129R6-I2 disposition (developer ruling, 51-39 Task 2)

Finding CR5129R6-I2 of `51-29-REVIEW-R6.md` (committed 2b55a09aa3; round R6, `critical: 0`). Asked in one
call of the orchestrator's own `AskUserQuestion` (3 findings). The "Recommended (my pick)" text
in an option description was the orchestrator's own mark, and the question said so.

### R51-209, header "R6-I2"

**Question as asked:** CR5129R6-I2 (Info): the recurring pattern again (R5-I4, R4-I6, R3-I6; T-51-466 accepts it). 51-30 precondition (a) on line 135 names fix plans only up to 51-52. Nothing fails today while R51-204's order holds. It needs action only if W1 or I1 is ruled Fix; then the next gap set re-amends (a). (Recommended is my own pick.)

**Options offered, in order:**

- `Accept, recorded` -- "Recommended (my pick) if W1 and I1 are accepted: (a) is then complete. If you rule either of them Fix, this needs to be Fix too."
- `Fix before F (gap plan)` -- "The next gap set amends (a) to name its own plans, as each earlier round did."
- `Not ruling now` -- "Pauses the gap set before 51-40."

**Option selected (verbatim):** "Accept, recorded"

**Free-text notes (verbatim):** none

**Disposition.** CR5129R6-I2 is accepted as a recorded residual, with no code or planning change. With R51-207 and R51-208 accepted, no R6 fix plan exists, so 51-30 :135 (a) naming fix plans up to 51-52 is complete. This ruling closes only CR5129R6-I2.
