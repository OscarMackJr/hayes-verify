# Requirements: Hayes Verify — Carried-Debt Cleanup

**Defined:** 2026-12-12
**Milestone:** v7.2 Carried-Debt Cleanup
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v7.1 requirements are archived at `.planning/milestones/v7.1-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v7.2 start rulings Q1, Q3-Q8, `.planning/v7.2-MILESTONE-START-RULINGS.md` (26bbc23764) | **Binding.** Q1: carried-debt cleanup. Q3: all v7.1 carries in scope, the 14 audit-open items out. Q4: record-only debt retired by one ruling record with no cited file edited, plus a forward recurrence check. Q5: one governed suite at the end, with the v7.1 end suite as the baseline and AUD71-5 fixed first. Q6: every item disposed of. Q7: one triage research. Q8: unattended, stopping at gates |
| `.planning/milestones/v7.1-ROADMAP.md` § Known Gaps at Close (7a31b0fd21) | The inventory Q3 refers to |
| `.planning/research/v7.2/RESEARCH.md` (be3dfb386a) | Agent-written and not binding. It gives the 32 in-scope items reproduced at HEAD (§ 3-5), the traps (§ 2), the record-note classification (§ 6), the recurrence-check rules (§ 7) and the phase grouping (§ 8). The orchestrator re-checked the CHECK83 `PROBLEMS 1`, the read-model keys, the scratch-only scripts and the AUD71-1 phrase count |
| `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` | § A new test file between measurements, § Re-sharding rule |
| CLAUDE.md § Scope | **Binding in full.** No run, fetch, network access, push, merge, dispatch, activation or evidence promotion. The v4.1 and v6.7 amendments are spent |

**Done rule (Q6).** v7.2 is done when each of the 32 in-scope items is disposed of: fixed with a named test or check,
or accepted by a recorded developer ruling. The end suite must also show no unregistered red. An agent may propose
an acceptance but cannot record one. The 18 Phase 84 review findings carried to Phase 85 (CDFIX-04) are added to
the in-scope set on 2026-12-12 (D85-03/D85-04): 32 + 18 = 50. The 12 Phase 85 review items carried to Phase 86
(CR85-IN-03..08, CR85G-IN-01..06) are added on 2026-12-13 (R85-C1): 50 + 12 = 62.

**Ids.** v7.2 ids carry a `CD` prefix (`CDREC`, `CDDISP`, `CDFIX`, `CDEND`). On 2026-12-12,
`git grep --untracked -nE '(^|[^A-Za-z0-9-])CD[A-Z0-9]*-[0-9]'` printed nothing.

**Enforcement.** Every requirement names the check that enforces it. If the check does not exist yet, the plan that
introduces the requirement creates it (CLAUDE.md threat-model rule). A name marked *(proposed)* comes from the
research; the plan may rename it, and must record the rename.
Phase 84 names as built (84-04): `tests/test_planning_record_frontmatter.py` holds
`test_new_summaries_carry_a_requirements_completed_list` (R-SUM), `test_closed_new_phases_have_a_compliant_validation`
(R-VAL), `test_new_verified_and_reviewed_instants_are_real` (R-INST), `test_the_recurrence_floor_is_pinned` (floor),
and the load-bearing legs `test_r_sum_is_load_bearing`, `test_r_val_is_load_bearing`,
`test_r_inst_is_load_bearing[a|b|c]` and `test_the_floor_is_load_bearing`, with no rename (84-01-SUMMARY.md); R-INST
clause (b) is bounded by the commit that last set the line (D84-04), a refinement of the CDREC-01 wording "the commit
that added the file"; and the record-debt check's judging modes are `--check-draft` and `--check-record <record>
--sitting <sitting record>`, where the CDREC-02 wording says `--check`.

**Item ids** are those of RESEARCH.md § 3-5.

**Frozen v7.1 records.** CHECK83 (`83-PREREG-CHECK.py.txt`), ENDCHK (`.planning/v7.1-END-DISPOSITION-CHECK.py.txt`),
CHECK80, DEBTCHECK, SITCHECK83 and every v7.1 SUMMARY, VALIDATION, VERIFICATION and REVIEW file stay byte-unchanged.
No test named in `.planning/v7.1-DISPOSITION.md` is renamed (research § 8.4).

## v7.2 Requirements

### CDREC — Record-only retirement and recurrence check (Phase 84)

- [x] **CDREC-01**: a forward recurrence check exists **before the first SUMMARY of any phase >= 84 is committed**
  (Q4, which supersedes D80-09). New file *(proposed)* `tests/test_planning_record_frontmatter.py`, reading HEAD
  blobs. Its rules:
  - **R-SUM:** each SUMMARY has a `requirements-completed: [...]` list, with ids that exist in REQUIREMENTS.md.
  - **R-VAL:** a phase whose VERIFICATION is passed has a VALIDATION.md that is not draft, with
    `nyquist_compliant: true` and `wave_0_complete: true`.
  - **R-INST:** no `verified:`/`reviewed:` instant is a `T00:00:00Z` placeholder or later than the commit that added
    the file.
  - **Floor:** history is exempted only by a literal floor `FIRST_CHECKED_PHASE == 84`, with a vacuity leg and an
    in-memory load-bearing leg for each rule (`test_<rule>_is_load_bearing`).

  The file is assigned to a shard by § A new test file between measurements, with the D5GOV-01 verify-set four.
  Enforced by the new file's tests, plus `tests/test_suite_shard_partition.py`.
- [x] **CDREC-02**: one record, *(proposed)* `.planning/v7.2-RECORD-DEBT-RULINGS.md`, states the measured extent of
  AUD71-1 (META-71), AUD71-2 (Nyquist 79/80/83), AUD71-3 (instants) and AUD71-4 (the three errata). Each extent is
  re-measured at HEAD by a committed read-only check, *(proposed)* `v7.2-RECORD-DEBT-CHECK.py.txt`, with a self-test.
  Each item's acceptance is asked at the CDDISP-01 sitting. No cited file is edited. Enforced by the check's `--check`
  printing `PROBLEMS 0` and `git diff --quiet 7a31b0fd21 HEAD -- .planning/phases/79-* .planning/phases/8[0-3]-*`
  restricted to SUMMARY, VALIDATION, VERIFICATION and REVIEW files.

### CDDISP — Disposition sitting (Phase 84, BLOCKING)

- [x] **CDDISP-01**: the developer rules every proposed acceptance at a blocking sitting. The orchestrator asks the
  questions through its own `AskUserQuestion`, with no subagent relay. It is never auto-approved. The 15 proposed
  acceptances are:
  - AUD71-1..4;
  - AUD71-7a..g;
  - V79-W1 and V79-W2;
  - CR83-IN-03 and CR83G-IN-02.

  The record is committed alone, and each selection is verbatim. Enforced by a committed sitting check with a
  self-test and an answered-form rehearsal, printing `UNRULED 0` and `PROBLEMS 0`. The checkpoint is
  `checkpoint:human-verify`.
- [x] **CDDISP-02**: an item the developer declines to accept becomes a FIX routed to Phase 85, or to Phase 86 if it
  is a checker item. The routing is recorded in the sitting record. Enforced by the sitting check's routing leg.

### CDFIX — Suite precheck and code fixes (Phase 85)

- [x] **CDFIX-01** (AUD71-5): `tests/test_v67_consumption_record.py::test_the_close_marker_and_record_checks_see_files_and_dangling_links`
  no longer leaves dangling links under the basetemp. Two durable checks are committed under `scripts/`: the
  dangling-link walk and the shard precheck, now only at `C:/temp/v71-p83/83-dangling.py` and `83-precheck.sh`.
  Enforced by:
  - a test that fails if the test leaves a dangling link (RED first);
  - `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` in the verify set
    (research trap 3);
  - the committed walk printing `DANGLING 0` after the verify-set run.
- [x] **CDFIX-02** (AUD71-6, CR83-IN-01): the demo5 read model refuses a terminal missing `manifest_sha256`,
  `package_sha256` or `terminal_state`, and an accounting or package row missing `control_id`, with a coded refusal
  instead of an uncoded KeyError. `_parse_consumption` also catches `RecursionError`. Enforced by one named plant per
  key and for deep nesting, each RED first. `tests/test_demo5_purity.py` stays green. The real-render pin
  `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` is confirmed only by the end suite
  (D78-10).
- [x] **CDFIX-03** (CR83-IN-02): `scripts/demo5_real_render.py`'s `main` fails closed with a tested exit code on
  `resolve()`, listing, `build_inputs` and manifest-parse errors. Enforced by legs in
  `tests/test_demo5_real_render_driver.py` over fixture stores, each RED first.
- [x] **CDFIX-04** (added 2026-12-12, D85-03; R84-E1/E2/E3): the 18 Phase 84 review findings carried to Phase 85
  are fixed: 84-REVIEW.md WR-01..07 and IN-01..05, CR84G-IN-01 (84-REVIEW-GAPS.md), and CR84G2-WR-01..03 and CR84G2-IN-01..02 (84-REVIEW-GAPS-2.md). Enforced by one named in-memory plant per finding, each RED
  first; checker findings (DEBT72, SIT84) by a `--self-test` plant in that checker, with `--check-record` over the
  unchanged ruled records still `PROBLEMS 0` (D85-02).

### CDEND — End suite and disposition closure (Phase 86)

- [x] **CDEND-01**: a v7.2 pre-registration checker succeeds CHECK83 *(proposed `86-PREREG-CHECK.py.txt`)*.
  CHECK83 itself is unchanged. It is built RED first, **before the freeze**, and fixes:
  - CR83-CR-03 (bind `--run-rulings` and `--prereg` to the record);
  - CR83-CR-04 (non-empty `ruling_ids`/`fix_commits`);
  - CR83-WR-01 (`HEAD_ANY_RE` does not match in-traceback separators);
  - CR83-WR-03 (`--compare79`-equivalent baseline required);
  - CR83-WR-04 (pass files committed and checked; duplicate shards refused);
  - CR83-IN-05 (an expected red needs its registered reason);
  - the pass-2 registration form.

  Enforced by one named self-test plant per finding, plus `--self-test` passing in full.
- [x] **CDEND-02**: the governed six-shard suite runs once at a frozen commit after Phase 85, in the background, by
  the orchestrator (Q5). Its pre-registration lists the 11 v7.1 reds (R66-C01..06, R66-C09..12, R71-E1) with their
  reasons. If shard-3 exceeds 3600 s, the Re-sharding rule applies with `measure-record` and a pass 2 under the
  CDEND-01 form (research trap 5). Shard-3 then closes as SHARD3-CEILING. Enforced by the successor checker printing
  `FINDINGS 0` over the committed node record. The three real-render legs must be PASSED, not skipped. Every FIXED
  item's named test must be PASSED.
- [x] **CDEND-03**: a v7.2 disposition table, *(proposed)* `.planning/v7.2-DISPOSITION.md`, has one row per in-scope
  item (32) plus any item added during v7.2 (the 18 CDFIX-04 findings, D85-04; and CR85-IN-03..08 and CR85G-IN-01..06, R85-C1: 62 rows), each FIXED with its test or check, or ACCEPTED with its ruling. A
  successor of ENDCHK, *(proposed)* `v7.2-END-DISPOSITION-CHECK.py.txt`, checks it, built RED first and fixing:
  - CR83-IN-04 (repeated ruling headings);
  - CR83G-WR-01 (an empty selection is refused);
  - CR83G-WR-02 (the hashed bytes are the bytes executed);
  - CR83G-WR-03 (a self-test that tells the reads apart);
  - CR83G-IN-01 (an isolated plant per `closed_evidence` clause).

  Enforced by `--self-test` in full and `--check` printing `ROWS 62` (R85-C1) and `PROBLEMS 0`.

## Out of Scope

| Item | Why |
|---|---|
| The 14 audit-open items (UAT 14/35, `human_needed` 20/23/39/50/52/53/55, 65 `gaps_found`, three quick-task directories) | Q3 |
| Editing CHECK83, ENDCHK or any v7.1 record file | Q4 and research § 4.1: superseded, not edited |
| Backfilling SUMMARY, VALIDATION or VERIFICATION frontmatter of phases <= 83 | Q4 |
| The synthetic-evidence question for 14 of the 21 v6.7 controls | a DEMO-8 readiness question |
| DEMO-6 Review Console | Q1 |
| Any run, fetch, push, merge, dispatch, activation or promotion | CLAUDE.md § Scope |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| CDREC-01 | Phase 84 | Complete |
| CDREC-02 | Phase 84 | Complete |
| CDDISP-01 | Phase 84 | Complete |
| CDDISP-02 | Phase 84 | Complete |
| CDFIX-01 | Phase 85 | Complete |
| CDFIX-02 | Phase 85 | Complete |
| CDFIX-03 | Phase 85 | Complete |
| CDFIX-04 | Phase 85 | Complete |
| CDEND-01 | Phase 86 | Complete |
| CDEND-02 | Phase 86 | Complete |
| CDEND-03 | Phase 86 | Complete |

**Item coverage (32).** Proposed FIX (17):
- Phase 84: D80-09, by CDREC-01.
- Phase 85: AUD71-5, AUD71-6, CR83-IN-01 and CR83-IN-02.
- Phase 86: CR83-CR-03/04, WR-01/03/04 and IN-05 (CDEND-01); SHARD3-CEILING (CDEND-02); CR83-IN-04, CR83G-WR-01..03
  and CR83G-IN-01 (CDEND-03).

That is 1 + 4 + 12 = 17. The 15 proposed ACCEPT items are asked at Phase 84 (CDDISP-01): 17 + 15 = 32.
Added 2026-12-12 (D85-03/D85-04): the 18 CDFIX-04 findings, Phase 85, FIX. 32 + 18 = 50.
Added 2026-12-13 (R85-C1): CR85-IN-03..08 and CR85G-IN-01..06, Phase 86 table rows. 50 + 12 = 62.
