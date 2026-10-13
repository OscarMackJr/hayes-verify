---
phase: 39-address-tech-debt-33-38
verified: 2026-10-13T00:00:00Z
status: human_needed
score: 4/4 roadmap success criteria verified; 4 of 5 requirements fully met (TD-01, TD-02, TD-03, TD-04); TD-05 met on 3 of 4 clauses, re-audit clause pending
overrides_applied: 0
re_verification:
  previous_status: none
gaps: []
human_verification:
  - test: "Developer decision on the five rows the checkpoint left NOT YET RULED (TD34-01, TD36-04, TD38-10, TDMS-02, TDMS-03; group G2, 'Not ruling now')"
    expected: "Either a later checkpoint rules them, or the developer states the milestone may close with them carried by name. Roadmap criterion 3 permits NOT YET RULED, but the phase goal says 'without unreviewed carried items'; five items were put to the developer and not ruled."
    why_human: "Only the developer can accept or pull out these items; this record does not answer for the developer."
  - test: "Re-run the v5.0 milestone audit after the close run (TD-05 final clause), then tick TD-01..TD-05 by hand with derivations"
    expected: "A re-audit file exists and compares against the committed audit; REQUIREMENTS.md boxes ticked with derivations"
    why_human: "Not yet performed; follows this report by design. /gsd-secure-phase 39 and /gsd-validate-phase 39 also not yet run (39-VALIDATION.md is status: draft, nyquist_compliant: false)."
---

# Phase 39: Address Tech Debt 33-38 Verification Report

**Phase Goal:** the tech debt recorded in `.planning/v5.0-MILESTONE-AUDIT.md` for Phases 33 to 38 is either closed by a named executable check or explicitly accepted by the developer, so the milestone can close without unreviewed carried items.
**Verified:** 2026-10-13, HEAD d2f9cc9d00
**Status:** human_needed
**Re-verification:** No, initial verification.

## Limits of this verification

- No shard, no full suite and no `tests/test_demo0_*.py` was run. The close run (three serial shards at d0667e2278) is evidenced only by `39-SUITE-RUN.md` and the JSON record; its raw outputs are not in the repository.
- Tests added after the run commit (`tests/test_demo3_debt_suite_measurement.py`, the round-5 fixes) were run in the orchestrator's gate at HEAD (`364 passed in 624.06s`), not inside a shard. I did not repeat that gate.
- I ran once: the nine `tests/test_demo3_debt_*.py` files plus `tests/test_suite_shard_partition.py`: **301 passed in 247.33s (0:04:07)** (`vf-out-1.txt`).
- Not run by me: `tests/test_demo3_run_request_ruling_record.py`, `..._hygiene.py`, the lint line-length node, the consumption-record node, the credential sweep (all in the orchestrator's 364).

## Observable truths (roadmap success criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Each selected gap has a named test with a negative control; GATE-02 record, goldens, reader, manifest figures unchanged | VERIFIED (two qualifications below) | Every named test exists (script `closed_row_problems` = [], plus own AST search); 301 passed. `git diff --name-status 87b5711700 HEAD` over `src`, `tests/fixtures`, `docs`, the reader and the GATE-02 file is empty. Manifest parsed: `unsharded_collected` 4995, `shard_collected` [1985,1443,1567], `shard_seconds` [2375.44,2321.62,2423.84], `measured` and all non-shard keys equal base and HEAD; only shard 3's `files` grew 77 to 86 (the nine new test files). |
| 2 | Committed measurement record holds the close run's per-shard figures; named test asserts each shard under 7200 s and pins the manifest's untracked files | VERIFIED | `SUITE-MEASURE-PHASE-39.json` canonical JSON; `measurement_problems` = []; shards 2138/2214/2789 = 7141 = `collected_total`; passed+failed+skipped equal collected per shard; seconds 5959.28, 5070.82, 5269.63 equal the figure in each summary line and in the three lines of `39-SUITE-RUN.md`; `failed_ids` (11) equals `known_failed_ids` (11); run_commit d0667e2278 is in HEAD's history. Tests: `test_every_measured_shard_is_inside_the_two_hour_limit`, `test_the_manifest_untracked_files_are_pinned` (13 files, `PINNED_UNTRACKED_MANIFEST_FILES`) with control `test_a_planted_tracked_or_extra_file_moves_the_untracked_set`. |
| 3 | Disposition record lists every audit item once as closed/ruled/NOT YET RULED; named test proves coverage and cited rulings match source bytes; Phases 33-38 records byte-unchanged | VERIFIED | My count of the audit's `tech_debt` list: 43 items in groups (6,3,6,4,10,10,4); record: 43 map rows, 56 leaf rows, 56 distinct ids; 15 closed, 36 ruled, 5 NOT YET RULED (matches the last tally line); all 43 item digests recompute from the audit text; `coverage_problems` = [], `citation_problems` over the real 14 cites = []. `git diff --name-status` over `.planning/phases/3[3-8]-*` is exactly `A 35-UAT.md`. |
| 4 | Checkpoint performed by the developer, recorded verbatim, committed alone | VERIFIED (structure) | R39 ac4940634d: one parent (3069507ff4), changes only `39-CHECKPOINT-DEBT-ACCEPTANCE.md`, in HEAD's history; file at HEAD is byte-identical to the blob (no CR). Blocks G1..G7, each `Option selected (verbatim)` a bare label: G1 "Accept", G2 "Not ruling now", G3 "Accept", G4 "Accept", G5 "Accept", G6 "Accept", G7 "Accept"; notes none; provenance sentence fixed; status PERFORMED consistent with 7/7 asked. Not re-ruled or questioned. |

## Requirements coverage (TD-01..TD-05 all claimed by plans: 39-01 TD-05; 02,03,04,05 TD-02; 06 TD-02,05; 07,08 TD-01,05; 09 TD-04,01; 10 TD-04; 11 TD-01,04; 12 TD-03,01. No orphans)

| Req | Met | Pending / qualifications |
|-----|-----|--------------------------|
| TD-01 | All clauses: every audit item once; closed rows name a check (15, all nodes exist); ruled rows cite file and commit or a checkpoint block (checked by script: all 36 checkpoint-routed rows' state equals what the blob's selection implies; 0 mismatches); coverage test and source-byte citation test exist and pass. | Five rows read NOT YET RULED, allowed by the text. Not ticked yet (by design). |
| TD-02 | Tests with controls exist and pass for G4 (TD36-01), G5 (TD37-02), I4 (TD35-04), CR38R3-W1 (TD38-01a), CR38-W3 (TD38-02), CLAUDE.md citation (TD38-03), 37-SECURITY (TD37-09); no change to goldens, ruling record, reader. | Qualifications, all disclosed in the record: (a) G5 is closed by a digest binding at callers; four of eleven callers are RECORDS_ONLY and bind nothing, and the reader still applies replace refs; row reads `closed`, which is generous. (b) CR38R3-W1 leaves three assertions in the ruling-record test checkout-dependent (TD38-01b, accepted at G5, not closed). (c) CR38R3-W2: no new test; "closed" rests on tests already in the tree at the audit's base (8e4ff75af8 is an ancestor of 87b5711700), four error-path limbs have no control (TD38-05b, accepted). (d) Two tests-side builders (`demo3_run_request_gate.py`, `demo3_run_request_ruling_builder.py`) were edited; the bound ruling record bytes (`docs`) are unchanged. (e) One 37-SECURITY row (TD37-09) carries both the flag and T-37-90. |
| TD-03 | Record holds per-shard counts and seconds, bound to run_commit; test asserts under 7200 s; untracked set pinned. | None for the clause text. All three shards exceed the 3600 s threshold (reported, not failed; re-sharding stays a developer decision). |
| TD-04 | Blocking checkpoint, one question per group, every id named (`checkpoint_problems` and `question_ids` agree), verbatim, committed alone. | Developer chose "Not ruling now" for G2, so five items are not accepted. |
| TD-05 | Audit blob a43fe76146 and 35-UAT.md blob b676614dc3 equal their working files and HEAD's blobs; both in 39-01-SUMMARY.md; shipped records superseded, never edited (diff above); hand-off `39-HANDOFF-CR38R3-W3.md` exists and `test_the_handoff_names_the_authorizes_nothing_test` exists and passes. | PENDING: the milestone audit has not been re-run after the close run. Not satisfied. |

## Mitigate-row audit (CLAUDE.md rule)

Parsed the last `<threat_model>` block of each of the 12 plans by script: rows per plan 4,5,10,7,7,5,6,8,6,8,6,8 = 80 (every count non-zero); dispositions only `mitigate` or `accept`. The search for named tests excluded the threat block (tests were resolved by AST in `tests/`, `scripts/`, `src/`). **Absent named checks: 0.** Every `tests/...::name` and bare `test_` token resolves. Rows naming no test node (executable commands or one-time acceptance steps): T-39-01, 02, 03 (git commands; I confirmed their assertions hold: audit and UAT blob ids equal), T-39-08, 30, 31, 62, 63, 68, 70. Warning: T-39-30 (a RED claim) rests on a one-time acceptance observation recorded in `39-RED-OBSERVATIONS.md` (`2 failed, 7 passed`), not a re-runnable check; T-39-62/63/68/70 name commands that were valid at one commit.

## Fail-open probe (item 8)

About 130 mutated inputs through `checkpoint_problems`, `parse_checkpoint`, `all_problems`, `pin_problems`, `coverage_problems`, `closed_row_problems`, `citation_problems`, `citation_pin_problems`, `citation_route_problems`, `measurement_problems`, `failure_problems`, `snapshot_problems`. Missing fields, blocks, status line, empty text, CR bytes, near-miss labels (trailing space, zero-width, lowercase), missing keys at record and shard level, NaN, bool and string seconds, exactly 7200, wrong sums, and short rows all refuse or raise. **No fail-open found.** Three inputs return [] and each is covered elsewhere by name: `citation_problems([])` (floor `CITATION_FLOOR` asserted at test line 986), a correct quote under the wrong anchor (`anchor_pin_problems`), `closed_row_problems` on an empty record (`coverage_problems` reports dropped rows). Non-string input raises rather than passes.

## Honesty of the records (item 7)

Nothing in 39-DISPOSITION.md, the SUMMARYs or 39-SUITE-RUN.md implies acceptance beyond the checkpoint blob and the 14 cites; the five G2 rows are stated as NOT YET RULED. Orchestrator or planner decisions found, each labelled: the 39-04 loopback widening ("Orchestrator decision on a plan defect (not a developer ruling)"; also in the disposition's Differences); the DEMO-0 pass not repeated (39-SUITE-RUN.md: "an orchestrator decision, not a developer ruling"); the 39-10 counted fence, CR byte and typed-text handling ("Orchestrator decisions, none of them a developer ruling"); the 39-11 additions A, B, C ("orchestrator decisions, not developer rulings"); D39-05, D39-07, D39-03, D39-01 (labelled "planner reading" or "orchestrator reading" in Differences). The C07/C08 cites are disclosed as a relayed copy. Row TD37-02 / TD38-05a "closed" wording is the one place the label is generous, but the limits are written next to it.

## Review rounds

Five rounds (7+2+0+1+1 Criticals). The fix commits for R5's Critical and Warnings (C1, W1 to W7) are in history before HEAD; R5-C1's test `test_the_record_names_the_measured_commit_and_is_absent_from_it` exists. Info items carried by the rounds are not individually dispositioned here.

## Anti-patterns

No TBD/FIXME/XXX gate run beyond the above; none seen in the files read. Stray formatting: `tests/test_demo3_debt_records.py` lines 621-622 lack a blank line before a module constant (cosmetic).

## Gaps Summary

No blocking gap. Status is human_needed because: (1) five rows were put to the developer and left NOT YET RULED; (2) TD-05's re-audit clause is pending; (3) `/gsd-secure-phase 39` and `/gsd-validate-phase 39` not run (39-VALIDATION.md draft). A final verifier run follows.

---

_Verified: 2026-10-13_
_Verifier: Claude (gsd-verifier)_
