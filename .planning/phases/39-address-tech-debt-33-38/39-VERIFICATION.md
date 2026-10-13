---
phase: 39-address-tech-debt-33-38
verified: 2026-10-13T00:00:00Z
reverified: 2026-10-13T00:00:00Z
status: human_needed
score: 4/4 roadmap success criteria verified; TD-01, TD-03, TD-04, TD-05 met and their ticks earned; TD-02 met on its literal text but its tick is the developer's call (G5 closure), correctly left unticked
overrides_applied: 0
re_verification:
  previous_status: human_needed
  previous_score: 4/4 roadmap success criteria; TD-05 re-audit clause pending
  gaps_closed:
    - "TD-05 re-audit clause: the milestone audit was re-run after the close run to .planning/v5.0-MILESTONE-AUDIT-R2.md (db7a20de49), compared with 39-DISPOSITION.md by reaudit_problems"
  gaps_remaining: []
  regressions: []
  corrections_to_first_report:
    - "TD-01 row said 'all 36 checkpoint-routed rows'; 29 rows are checkpoint-routed (24 ruled, 5 NOT YET RULED); 36 is the number of ruled rows overall (12 citation-ruled + 24 checkpoint-ruled). The mismatch check itself ran over the 29 and found 0."
    - "TD-02 row said 'four of eleven callers'; one of the eleven sites is the planted test, so it is four of ten real callers (6 bound, 4 RECORDS_ONLY)."
gaps: []
human_verification:
  - test: "Developer decision on the five rows the checkpoint left NOT YET RULED (TD34-01, TD36-04, TD38-10, TDMS-02, TDMS-03; group G2, 'Not ruling now')"
    expected: "Either a later checkpoint rules them, or the developer states the milestone may close with them carried by name. Roadmap criterion 3 permits NOT YET RULED, but the phase goal says 'without unreviewed carried items'; five items were put to the developer and not ruled."
    why_human: "Only the developer can accept or pull out these items; this record does not answer for the developer."
  - test: "Developer ruling on TD-02 / G5 (row TD37-02): does 'closed by a named test with a negative control' hold when the certified reader still applies replace refs and four of ten callers record a digest without binding it? Same question, lesser weight, for CR38R3-W2 (TD38-05a: no new test, four error-path limbs uncontrolled) and CR38R3-W1 (TD38-01b: three or more assertions still checkout-dependent)."
    expected: "Developer says the closure counts (then TD-02 is ticked by hand) or names what to fix first."
    why_human: "Whether a partial closure satisfies 'closed' is a governance judgement; both the re-audit and this verifier question it."
  - test: "Developer view on the re-audit's 26 new items (25 are Phase 39's own debt) and its disagreement with four rows that read closed (TD33-01, TD33-02, TD37-02, TD38-04)"
    expected: "Accept as carried, rule, or fix first. The re-audit is status tech_debt, 64 items; none of the 26 new items is ruled."
    why_human: "Not ruled on by anyone; the re-audit says the decision is the developer's."
  - test: "Run /gsd-secure-phase 39 and /gsd-validate-phase 39"
    expected: "A security record exists and 39-VALIDATION.md leaves draft (nyquist_compliant: true)."
    why_human: "Workflow steps not yet run; 39-VALIDATION.md is status: draft, nyquist_compliant: false; no security record exists in the phase directory."
---

# Phase 39: Address Tech Debt 33-38 Verification Report

**Phase Goal:** the tech debt recorded in `.planning/v5.0-MILESTONE-AUDIT.md` for Phases 33 to 38 is either closed by a named executable check or explicitly accepted by the developer, so the milestone can close without unreviewed carried items.
**Verified:** 2026-10-13, first run at HEAD d2f9cc9d00; final run at HEAD d7752d4005
**Status:** human_needed
**Re-verification:** Yes, final run (see "Re-verification (final run)").

## Re-verification (final run)

Changes since the first run (`git diff --name-status b28dba5776 HEAD`): only `.planning/REQUIREMENTS.md` (M) and `.planning/v5.0-MILESTONE-AUDIT-R2.md` (A). `git diff --name-status d2f9cc9d00 HEAD -- tests src docs` is empty, so nothing the first run tested has moved.

**Re-checked this run**
- `reaudit_problems(R2 text, 39-DISPOSITION.md)` run by me: **29 messages**, not []. Grouped: 3 reworded items (TD33-01 and TD33-02 under the Phase 33 group, TD37-02 under Phase 37) and 26 new items (25 under `39-address-tech-debt-33-38`, 1 under `milestone`). R2 has 64 items in groups (6,3,5,3,9,8,25,5). The count and grouping match the orchestrator's statement. Eight of the 43 old digests are absent from R2: the three reworded plus five dropped as closed (TD35-04, TD36-01, TD37-09, TD38-02, TD38-03). The original audit blob is still a43fe76146. R2 was committed alone (db7a20de49, parent b28dba5776, one `A` line), has no CR bytes, and audited b28dba5776, which is after the close run d0667e2278.
- The two corrections in the re-audit hold and are applied above: 29 checkpoint-routed rows (24 ruled, 5 NOT YET RULED; 36 ruled in all); callers `BINDINGS` has 7 entries, one the planted test, so 6 real bound plus 4 `RECORDS_ONLY` = ten real callers.
- Checkpoint file at HEAD still byte-equal to the blob at ac4940634d; Phases 33-38 still differ from base only by `A 35-UAT.md`; `tests/src/docs` diff vs base is the same set as in the first run (the nine debt test files, the two edited builders, `suite_shards.json`), with `src`, `docs`, `tests/fixtures`, schemas, contracts and `CLAUDE.md` unchanged. 39-12-SUMMARY frontmatter names TD-03 only in `tags`, under no `requirements` key (confirms a re-audit item; minor).
- Tick-by-tick verdicts are in the Requirements table below.

**Carried from the first run, not re-run**
- The 301-test run (`301 passed in 247.33s`), the fail-open probe, the 80-row threat audit, the measurement record arithmetic and the review-round status. The measurement record, tests and sources are byte-unchanged since, so I carry them rather than repeat them.
- Everything under "Limits of this verification" below.

**Changed:** TD-05's re-audit clause moved from pending to met. Status stays human_needed.

## Limits of this verification

- No shard, no full suite and no `tests/test_demo0_*.py` was run, in either run. The close run (three serial shards at d0667e2278) is evidenced only by `39-SUITE-RUN.md` and the JSON record; its raw outputs are not in the repository.
- Tests added after the run commit (`tests/test_demo3_debt_suite_measurement.py`, the round-5 fixes) were run in the orchestrator's gate at HEAD (`364 passed in 624.06s`), not inside a shard. I did not repeat that gate.
- First run only (carried): I ran once the nine `tests/test_demo3_debt_*.py` files plus `tests/test_suite_shard_partition.py`: **301 passed in 247.33s (0:04:07)**. No test process was run in the final run.
- Not run by me in either run: `tests/test_demo3_run_request_ruling_record.py`, `..._hygiene.py`, the lint line-length node, the consumption-record node, the credential sweep (all in the orchestrator's 364).
- I did not judge whether the developer's answers were genuine; structure only.
- I did not re-derive the Info items the review rounds carried.

## Observable truths (roadmap success criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Each selected gap has a named test with a negative control; GATE-02 record, goldens, reader, manifest figures unchanged | VERIFIED (qualifications below) | Every named test exists (script `closed_row_problems` = [], plus own AST search); 301 passed (first run). `git diff --name-status 87b5711700 HEAD` over `src`, `tests/fixtures`, `docs`, the reader and the GATE-02 file is empty. Manifest parsed: `unsharded_collected` 4995, `shard_collected` [1985,1443,1567], `shard_seconds` [2375.44,2321.62,2423.84], `measured` and all non-shard keys equal base and HEAD; only shard 3's `files` grew 77 to 86. |
| 2 | Committed measurement record holds the close run's per-shard figures; named test asserts each shard under 7200 s and pins the manifest's untracked files | VERIFIED | `SUITE-MEASURE-PHASE-39.json` canonical JSON; `measurement_problems` = []; shards 2138/2214/2789 = 7141 = `collected_total`; passed+failed+skipped equal collected per shard; seconds 5959.28, 5070.82, 5269.63 equal each summary line and the three lines of `39-SUITE-RUN.md`; `failed_ids` (11) equals `known_failed_ids` (11); run_commit d0667e2278 in HEAD's history. Tests: `test_every_measured_shard_is_inside_the_two_hour_limit`, `test_the_manifest_untracked_files_are_pinned` (13 files) with control `test_a_planted_tracked_or_extra_file_moves_the_untracked_set`. |
| 3 | Disposition record lists every audit item once as closed/ruled/NOT YET RULED; named test proves coverage and that cited rulings match source bytes; Phases 33-38 records byte-unchanged | VERIFIED | 43 audit items (6,3,6,4,10,10,4); 43 map rows, 56 distinct leaf rows: 15 closed, 36 ruled, 5 NOT YET RULED (matches the last tally line); all 43 digests recompute; `coverage_problems` = [], `citation_problems` over the 14 real cites = []. Phase 33-38 diff is exactly `A 35-UAT.md` (re-checked final run). |
| 4 | Checkpoint performed by the developer, recorded verbatim, committed alone | VERIFIED (structure) | R39 ac4940634d: one parent (3069507ff4), changes only the checkpoint file, in HEAD's history; file at HEAD byte-identical to the blob (re-checked final run), no CR. G1 "Accept", G2 "Not ruling now", G3 to G7 "Accept"; notes none; fixed provenance sentence; status PERFORMED consistent with 7 of 7 asked. Not re-ruled or questioned. |

## Requirements coverage (TD-01..TD-05 all claimed by plans: 39-01 TD-05; 02,03,04,05 TD-02; 06 TD-02,05; 07,08 TD-01,05; 09 TD-04,01; 10 TD-04; 11 TD-01,04; 12 TD-03,01. No orphans)

Tick state at HEAD d7752d4005: TD-01, TD-03, TD-04, TD-05 `[x]` and "Complete" in the table; TD-02 `[ ]` and "Pending".

| Req | Met | Tick earned? | Pending / qualifications |
|-----|-----|--------------|--------------------------|
| TD-01 | All clauses: every audit item once; closed rows name a check (15, all nodes exist); ruled rows cite file and commit or a checkpoint block; all 29 checkpoint-routed rows' state equals what the blob's selection implies (0 mismatches; corrected from "36"); coverage test and source-byte citation test exist and pass. | **Yes.** The text asks for a record, a test of coverage and a test of citation bytes, all present. | Five rows read NOT YET RULED, which the text allows. The re-audit shows that "closed" is the record's count, not necessarily the debt's (see disagreements). |
| TD-02 | Tests with controls exist and pass for G4 (TD36-01), G5 (TD37-02), I4 (TD35-04), CR38R3-W1 (TD38-01a), CR38-W3 (TD38-02), CLAUDE.md citation (TD38-03), 37-SECURITY (TD37-09); no change to goldens, ruling record, reader. | **Not ticked, and I agree it should stay unticked.** The literal text (a named test with a negative control, no bound file changed) is met, but the requirement says "closed", and that word is contested. | (a) G5: digest binding at callers; four of ten real callers are RECORDS_ONLY and bind nothing, and the reader still applies replace refs; `test_no_caller_can_set_a_no_replace_environment` records that no guard can be set. (b) CR38R3-W1 leaves assertions in the ruling-record test checkout-dependent (TD38-01b accepted at G5; the re-audit counts four assertions plus a raw hash in `demo3_run_request_packet.py`, read not run). (c) CR38R3-W2: no new test; "closed" rests on tests in the tree before the audit's base (8e4ff75af8 is an ancestor of 87b5711700); four limbs uncontrolled (TD38-05b, accepted). (d) Two tests-side builders edited; the bound ruling record under `docs` unchanged. (e) One 37-SECURITY row (TD37-09) carries flag and T-37-90. The verdict on G5 is the developer's, so a tick written by an agent would settle it for them. |
| TD-03 | Record holds per-shard counts and seconds, bound to run_commit d0667e2278; test asserts under 7200 s; 13 untracked files pinned. | **Yes.** Each clause of the text is met by the record and the named tests. | All three shards exceed 3600 s (reported, not failed; re-sharding stays a developer decision). The re-audit keeps TD33-01/02 as debt; that concerns the manifest's stale figures (D39-12), not this requirement's text. |
| TD-04 | Blocking checkpoint, one question per group, every id named (`checkpoint_problems` and `question_ids` agree), verbatim, committed alone. | **Yes.** The requirement asks that the checkpoint record the developer's answers verbatim; it does, including the refusal. | G2 was answered "Not ruling now", recorded as given; those five items are not accepted. A reading of "acceptance of the remaining items" as requiring all seven groups accepted would not be met; the text does not say that. |
| TD-05 | Audit blob a43fe76146 and 35-UAT.md blob b676614dc3 equal their working files and HEAD's blobs, ids in 39-01-SUMMARY.md; shipped records superseded, never edited; hand-off `39-HANDOFF-CR38R3-W3.md` exists and `test_the_handoff_names_the_authorizes_nothing_test` passes (first run); **re-audit clause now met: R2 exists, was made after the close run, and the comparison command was run (29 messages).** | **Yes**, on the text "re-run after the close run". | The clause asks that the audit be re-run, not that it come back clean. R2 returns `tech_debt`; its own gap entry for TD-05 is self-referential (it records the file being absent at the audited commit) and is now moot. Open items it raises are listed in human_verification. |

## The re-audit's four `closed` disagreements

I checked each against the tree and the disposition rows (all four still read `closed` on every leaf).

| Row | Do I agree the condition still holds? | Reason |
|-----|---------------------------------------|--------|
| TD33-01 | **Agree.** | `tests/suite_shards.json` still records the Phase 33 figures by design (D39-12). The closure is that a current figure is recorded and tested, not that the manifest is current; the item's words ("recorded counts and seconds are stale") remain true of the manifest. |
| TD33-02 | **Agree.** | The 60-minute ceiling test is unedited and still reads recorded seconds only; all three measured shards exceed 3600 s. The row's own Evidence says so. The new 7200 s test addresses the limit, not this item. |
| TD37-02 | **Agree.** | The reader is unedited and still applies replace refs; four of ten callers bind nothing. This is the case I called "generous" in the first run. |
| TD38-04 | **Partly agree.** The item names a failure that will occur at the next milestone's opening, and the hand-off prevents surprise but not the red. So it is a carried obligation, rightly visible in the re-audit, but "closed" is defensible as classification because the item was the missing warning. I would treat it as a classification question for the developer rather than a defect. | |

The re-audit's list "Where this audit differs from the Phase 39 records" also notes that TD38-05a rests on pre-existing tests (agree, matches my first run), CR39-I1 (row TD35-01a calls a commit id a blob; I did not re-check `git cat-file`, carried from R2), a stale preamble tally (known; the last tally line is correct and matches the rows), and that the eight round-5 fix commits had no later review round (true by the commit list; carried from the first run).

## Mitigate-row audit (CLAUDE.md rule) (carried from the first run, not re-run)

Parsed the last `<threat_model>` block of each of the 12 plans by script: rows per plan 4,5,10,7,7,5,6,8,6,8,6,8 = 80 (every count non-zero); dispositions only `mitigate` or `accept`. Named tests were resolved by AST in `tests/`, `scripts/`, `src/`, excluding the threat block. **Absent named checks: 0.** Rows naming no test node (commands or one-time acceptance steps): T-39-01, 02, 03 (I confirmed their assertions hold), T-39-08, 30, 31, 62, 63, 68, 70. Warning: T-39-30 (a RED claim) rests on a one-time observation in `39-RED-OBSERVATIONS.md` (`2 failed, 7 passed`), not a re-runnable check; T-39-62/63/68/70 name commands valid at one commit. The re-audit did not audit these rows either.

## Fail-open probe (carried from the first run, not re-run)

About 130 mutated inputs through `checkpoint_problems`, `parse_checkpoint`, `all_problems`, `pin_problems`, `coverage_problems`, `closed_row_problems`, `citation_problems`, `citation_pin_problems`, `citation_route_problems`, `measurement_problems`, `failure_problems`, `snapshot_problems`. All refused or raised; **no fail-open found.** Three inputs return [] and each is covered elsewhere by name: `citation_problems([])` (`CITATION_FLOOR`, test line 986), a correct quote under the wrong anchor (`anchor_pin_problems`), `closed_row_problems` on an empty record (`coverage_problems`). `reaudit_problems` was exercised only on the real R2 file this run; its in-test controls (an added item, a reworded item) were not re-run.

## Honesty of the records (carried from the first run; spot-confirmed)

Nothing in 39-DISPOSITION.md, the SUMMARYs or 39-SUITE-RUN.md implies acceptance beyond the checkpoint blob and the 14 cites; the five G2 rows are stated as NOT YET RULED. Orchestrator or planner decisions, each labelled: the 39-04 loopback widening, the DEMO-0 pass not repeated, the 39-10 counted fence / CR byte / typed-text handling, the 39-11 additions A, B, C, and D39-01/03/05/07 ("planner/orchestrator reading"). The C07/C08 cites are disclosed as a relayed copy. The final-run commit message for the ticks labels its derivations as the orchestrator's and states TD-02 is not ticked for the developer; that is consistent with this report.

## Review rounds (carried)

Five rounds (7+2+0+1+1 Criticals). The fix commits for R5's Critical and Warnings (C1, W1 to W7) are in history, and `test_the_record_names_the_measured_commit_and_is_absent_from_it` exists. Those fixes have no review round after them. Info items carried by the rounds are not individually dispositioned here.

## Anti-patterns (carried)

No TBD/FIXME/XXX seen in the files read. Cosmetic: `tests/test_demo3_debt_records.py` lines 621-622 lack a blank line before a module constant.

## Gaps Summary

No blocking gap and no fail-open. Status is human_needed, not passed, because: (1) five rows were put to the developer and left NOT YET RULED; (2) TD-02's closure of G5 (and, more weakly, CR38R3-W1/W2) is a developer judgement and the box is correctly unticked; (3) the re-audit finds 26 new items and disputes four `closed` rows, none ruled; (4) `/gsd-secure-phase 39` and `/gsd-validate-phase 39` have not run (39-VALIDATION.md draft, no security record).

---

_Verified: 2026-10-13 (first run), re-verified 2026-10-13 (final run)_
_Verifier: Claude (gsd-verifier)_
