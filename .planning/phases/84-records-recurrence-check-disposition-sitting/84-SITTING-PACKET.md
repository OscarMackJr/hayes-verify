**Agent-written. Recommendations only; this packet rules on nothing.**

# Phase 84 sitting packet (plan 84-02, D84-06..D84-09)

This packet is written before the Phase 84 disposition sitting and committed with the read-only sitting check
`84-SITTING-CHECK.py.txt`, before any question is asked (D84-15). It holds 16 entries: the 15 items of CDDISP-01
(AUD71-1..4, AUD71-7a..g as seven separate entries, CR83-IN-03, CR83G-IN-02, V79-W1, V79-W2) and one extra ask,
CHECK83-PIN, as P84-16 (D84-09). The sitting asks one question per entry, at most 4 per `AskUserQuestion` call,
multiSelect false, in P84 order (the planner's pick, not a ruling). Each entry gives one line of evidence measured
at HEAD (D80-11). "(Recommended)" marks the recommendation only and is never a ruling; each entry is ruled only
by the developer's own selection at the sitting (plan 84-03). A partial ruling closes only the entries it names.
Each entry's Decline option names its route (CDDISP-02): the phase, 85 or 86, and one backticked test or plant,
repeated on its `ROUTE 2` line. Names marked (proposed) do not exist at HEAD; under REQUIREMENTS § Enforcement a
proposed name may be renamed, with the rename recorded.

Re-measure basis: HEAD a80ff30636c0ccd4556eabc83341b3badcbcd9ba

Evidence commands (each run as `./.venv/Scripts/python.exe -B`, read-only): CHECK83 `--check-record` at HEAD and
with `--at aa49d2aa72`; CHECK79 `--check-record`; ENDCHK `--check .planning/v7.1-DISPOSITION.md` (`ROWS 65`, `EXTRA 37`,
`PROBLEMS 0`); sha256 of the two scratch scripts; three greps; each cited file:line read with `grep -n`.

## Errata

- D84-09 (84-CONTEXT.md) quotes `PROBLEMS 1` for CHECK83 `--check-record` at HEAD. The figure measured for this
  packet is `PROBLEMS 7`: the five problems of 84-RESEARCH.md § Frozen-checker state, measured before
  84-01 (among them the REQUIREMENTS.md pin; that file was replaced at `1d0fa4a0d6`), plus two from `tests/suite_shards.json`, changed by
  84-01 at `30a6c959fa` (its sha256 pin and the manifest_at_freeze comparison). The planner expected 6 after 84-01;
  the measured figure is 7. With `--at aa49d2aa72` it is `PROBLEMS 0`. 84-CONTEXT.md is not edited.

## Entries

### P84-01 -- AUD71-1
- HEADER: AUD71-1
- GROUP: CDREC
- EVIDENCE: 24 SUMMARYs of phases 79-83: 7 with no requirements key, 17 with requirements:, 0 with requirements-completed; the exact text contributes; not complete appears on 6, and on 8 when the 83-06/83-07 requirements_note forms are counted; the v7.1 archive says 7, which matches neither (D84-12)
- QUESTION: Phase 84 sitting, P84-01 AUD71-1: 24 SUMMARYs of phases 79-83: 7 with no requirements key, 17 with requirements:, 0 with requirements-completed; the exact text contributes; not complete appears on 6, and on 8 when the 83-06/83-07 requirements_note forms are counted; the v7.1 archive says 7, which matches neither (D84-12). Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; R-SUM in tests/test_planning_record_frontmatter.py stops recurrence from phase 84.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: an entry for this item in .planning/v7.2-RECORD-DEBT-CORRECTIONS.json (proposed), enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in tests/test_v72_record_debt_corrections.py (proposed); no v7.1 file is edited.
- ROUTE 2: 85 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- R-SUM stops recurrence from phase 84

### P84-02 -- AUD71-2
- HEADER: AUD71-2
- GROUP: CDREC
- EVIDENCE: VALIDATION.md: 79 and 80 missing; 81 and 82 approved/true/true; 83 draft/false/false
- QUESTION: Phase 84 sitting, P84-02 AUD71-2: VALIDATION.md: 79 and 80 missing; 81 and 82 approved/true/true; 83 draft/false/false. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; R-VAL stops recurrence from phase 84.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: an entry for this item in .planning/v7.2-RECORD-DEBT-CORRECTIONS.json (proposed), enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in tests/test_v72_record_debt_corrections.py (proposed); no v7.1 file is edited.
- ROUTE 2: 85 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- R-VAL stops recurrence from phase 84

### P84-03 -- AUD71-3
- HEADER: AUD71-3
- GROUP: CDREC
- EVIDENCE: 5 of 10 judged instants are T00:00:00Z placeholders (81-REVIEW, 82-REVIEW-GAPS, 83-REVIEW, 83-REVIEW-2, 83-VERIFICATION); 79 and 80 VERIFICATION post-date their setter commits; 81-VERIFICATION predates its cited commit 22f7c56b04
- QUESTION: Phase 84 sitting, P84-03 AUD71-3: 5 of 10 judged instants are T00:00:00Z placeholders (81-REVIEW, 82-REVIEW-GAPS, 83-REVIEW, 83-REVIEW-2, 83-VERIFICATION); 79 and 80 VERIFICATION post-date their setter commits; 81-VERIFICATION predates its cited commit 22f7c56b04. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; R-INST clauses a, b and c stop recurrence from phase 84.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: an entry for this item in .planning/v7.2-RECORD-DEBT-CORRECTIONS.json (proposed), enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in tests/test_v72_record_debt_corrections.py (proposed); no v7.1 file is edited.
- ROUTE 2: 85 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- R-INST clauses a, b and c stop recurrence from phase 84

### P84-04 -- AUD71-4
- HEADER: AUD71-4
- GROUP: CDREC
- EVIDENCE: three errata: c63cfc99df wrongly listed (83-VERIFICATION.md:16); 11 PRE lines = 10 R66-C* + R71-E1 (83-VERIFICATION.md:15); 39 rows / 38 mitigate, not 38/37 (79-VERIFICATION.md:95)
- QUESTION: Phase 84 sitting, P84-04 AUD71-4: three errata: c63cfc99df wrongly listed (83-VERIFICATION.md:16); 11 PRE lines = 10 R66-C* + R71-E1 (83-VERIFICATION.md:15); 39 rows / 38 mitigate, not 38/37 (79-VERIFICATION.md:95). Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; already disclosed as errata at the v7.1 close (C8); the v7.2 debt record restates the three corrections.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: three entries, one per correction, for this item in .planning/v7.2-RECORD-DEBT-CORRECTIONS.json (proposed), enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in tests/test_v72_record_debt_corrections.py (proposed); no v7.1 file is edited.
- ROUTE 2: 85 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- already disclosed as errata at the v7.1 close (C8)

### P84-05 -- AUD71-7a
- HEADER: AUD71-7a
- GROUP: AUD71-7
- EVIDENCE: the 80-02 verify count grep anchors at line start, but SITCHECK prints each missing-ruling line after a PROBLEM prefix, so it cannot match (80-VERIFICATION.md:97-99); the figure 36 was confirmed by another grep
- QUESTION: Phase 84 sitting, P84-05 AUD71-7a: the 80-02 verify count grep anchors at line start, but SITCHECK prints each missing-ruling line after a PROBLEM prefix, so it cannot match (80-VERIFICATION.md:97-99); the figure 36 was confirmed by another grep. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; the figure was confirmed independently; plans are not edited after the fact.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: an entry for this item with the working command in .planning/v7.2-RECORD-DEBT-CORRECTIONS.json (proposed), enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in tests/test_v72_record_debt_corrections.py (proposed); no v7.1 file is edited.
- ROUTE 2: 85 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- the figure was confirmed independently

### P84-06 -- AUD71-7b
- HEADER: AUD71-7b
- GROUP: AUD71-7
- EVIDENCE: T-80-04 was enforced by C:/temp/v71-p80/80-01-rehearse.py, never committed, sha256 3e5f738f4284e3800a69b84e9a1d52728bbeff6903dcab07d8164b852a94daf3, reading a scratch draft
- QUESTION: Phase 84 sitting, P84-06 AUD71-7b: T-80-04 was enforced by C:/temp/v71-p80/80-01-rehearse.py, never committed, sha256 3e5f738f4284e3800a69b84e9a1d52728bbeff6903dcab07d8164b852a94daf3, reading a scratch draft. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; it rehearsed a pre-sitting draft; the committed records are checked by SITCHECK and DEBTCHECK.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: commit C:/temp/v71-p80/80-01-rehearse.py as .planning/v7.2-SCRATCH-80-01-rehearse.py.txt with its sha256 3e5f738f4284e3800a69b84e9a1d52728bbeff6903dcab07d8164b852a94daf3 and a disclosure that its bytes are unproven, enforced by `test_the_committed_scratch_copies_match_their_recorded_sha256` (proposed) in tests/test_v72_record_debt_corrections.py.
- ROUTE 2: 85 || `test_the_committed_scratch_copies_match_their_recorded_sha256`
- RECOMMENDED: 1 -- it rehearsed a pre-sitting draft

### P84-07 -- AUD71-7c
- HEADER: AUD71-7c
- GROUP: AUD71-7
- EVIDENCE: T-80-34..36 were enforced by C:/temp/v71-p80/80-03-routecheck.py, never committed, sha256 7c2d01f11d2a72054cde8c1cd5fbcb301f09d14f5b7fa908bb2681ca84495c65; it reads git diff -U0 HEAD, so it is vacuous after the commit
- QUESTION: Phase 84 sitting, P84-07 AUD71-7c: T-80-34..36 were enforced by C:/temp/v71-p80/80-03-routecheck.py, never committed, sha256 7c2d01f11d2a72054cde8c1cd5fbcb301f09d14f5b7fa908bb2681ca84495c65; it reads git diff -U0 HEAD, so it is vacuous after the commit. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; same reason; a check of the uncommitted diff cannot be made durable after its commit.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: commit C:/temp/v71-p80/80-03-routecheck.py as .planning/v7.2-SCRATCH-80-03-routecheck.py.txt with its sha256 7c2d01f11d2a72054cde8c1cd5fbcb301f09d14f5b7fa908bb2681ca84495c65 and a disclosure that its bytes are unproven, enforced by `test_the_committed_scratch_copies_match_their_recorded_sha256` (proposed) in tests/test_v72_record_debt_corrections.py.
- ROUTE 2: 85 || `test_the_committed_scratch_copies_match_their_recorded_sha256`
- RECOMMENDED: 1 -- a check of the uncommitted diff cannot be made durable

### P84-08 -- AUD71-7d
- HEADER: AUD71-7d
- GROUP: AUD71-7
- EVIDENCE: DEBTCHECK dispatch_figure refusal for output lacking PLANS/PROBLEMS has no plant; only the sha plant fires D.dispatch
- QUESTION: Phase 84 sitting, P84-08 AUD71-7d: DEBTCHECK dispatch_figure refusal for output lacking PLANS/PROBLEMS has no plant; only the sha plant fires D.dispatch. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; D.dispatch fires through its sha plant; the v7.1 record is closed.
- OPTION 2: Decline -> Phase 86 || Phase 86 FIX: plant `tally: output lacking its TALLY line` in 86-PREREG-CHECK.py.txt (CDEND-01), the v7.2 successor that inherits CHECK83's sub-check read fix_items; DEBTCHECK stays byte-identical.
- ROUTE 2: 86 || `tally: output lacking its TALLY line`
- RECOMMENDED: 1 -- D.dispatch fires through its sha plant

### P84-09 -- AUD71-7e
- HEADER: AUD71-7e
- GROUP: AUD71-7
- EVIDENCE: SITCHECK S.oasynth resolve clause has no plant; its plants cover only line missing and a section naming it
- QUESTION: Phase 84 sitting, P84-09 AUD71-7e: SITCHECK S.oasynth resolve clause has no plant; its plants cover only line missing and a section naming it. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; S.oasynth fires through its other plants; the v7.1 record is closed.
- OPTION 2: Decline -> Phase 86 || Phase 86 FIX: plant `closed evidence commit does not resolve` in v7.2-END-DISPOSITION-CHECK.py.txt (CDEND-03), the successor that inherits ENDCHK's git cat-file -e read of the closed_evidence commits; SITCHECK stays byte-identical.
- ROUTE 2: 86 || `closed evidence commit does not resolve`
- RECOMMENDED: 1 -- S.oasynth fires through its other plants

### P84-10 -- AUD71-7f
- HEADER: AUD71-7f
- GROUP: AUD71-7
- EVIDENCE: the 81-02 Task 1 test block was appended by a quoted heredoc (81-VERIFICATION.md:178-180); the result was checked LF-only, 28 collected, ruff and line-length pass
- QUESTION: Phase 84 sitting, P84-10 AUD71-7f: the 81-02 Task 1 test block was appended by a quoted heredoc (81-VERIFICATION.md:178-180); the result was checked LF-only, 28 collected, ruff and line-length pass. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; past, and the result was checked; the dispatch prompt carries the Write-tool rule.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: `test_new_plans_name_the_write_tool_rule` (proposed) in tests/test_v72_record_debt_corrections.py, a floor-85 sweep of committed phase PLAN files for the Write-tool rule line.
- ROUTE 2: 85 || `test_new_plans_name_the_write_tool_rule`
- RECOMMENDED: 1 -- past, and the result was checked

### P84-11 -- AUD71-7g
- HEADER: AUD71-7g
- GROUP: AUD71-7
- EVIDENCE: the 83-03 Task 2 test block was appended by a shell append (83-03-SUMMARY.md:44-45); no denial occurred
- QUESTION: Phase 84 sitting, P84-11 AUD71-7g: the 83-03 Task 2 test block was appended by a shell append (83-03-SUMMARY.md:44-45); no denial occurred. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; same as AUD71-7f; the dispatch prompt carries the Write-tool rule.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: `test_new_plans_name_the_write_tool_rule` (proposed) in tests/test_v72_record_debt_corrections.py, a floor-85 sweep of committed phase PLAN files for the Write-tool rule line.
- ROUTE 2: 85 || `test_new_plans_name_the_write_tool_rule`
- RECOMMENDED: 1 -- same as AUD71-7f

### P84-12 -- CR83-IN-03
- HEADER: CR83-IN-03
- GROUP: REVIEW
- EVIDENCE: scripts/demo5_real_render.py nests _limitation_hits and passes it to _guarded; tests/test_demo5_real_render_driver.py pins the line error _limitation_hits: PlantedError, in a test named once in v7.1-DISPOSITION.md
- QUESTION: Phase 84 sitting, P84-12 CR83-IN-03: scripts/demo5_real_render.py nests _limitation_hits and passes it to _guarded; tests/test_demo5_real_render_driver.py pins the line error _limitation_hits: PlantedError, in a test named once in v7.1-DISPOSITION.md. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; cosmetic operator text; a fix changes a pinned assertion of a test named in v7.1-DISPOSITION.md.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: pass the step name limitations and change only that expectation to error limitations: PlantedError, keeping the test name `test_a_claim_values_failure_is_a_hit_not_a_traceback` in tests/test_demo5_real_render_driver.py.
- ROUTE 2: 85 || `test_a_claim_values_failure_is_a_hit_not_a_traceback`
- RECOMMENDED: 1 -- cosmetic operator text

### P84-13 -- CR83G-IN-02
- HEADER: CR83G-IN-02
- GROUP: REVIEW
- EVIDENCE: ENDCHK SITCHECK_SHA256 repeats CHECK83 SIT_C; its self-test reads it by regex and reports none on a format change
- QUESTION: Phase 84 sitting, P84-13 CR83G-IN-02: ENDCHK SITCHECK_SHA256 repeats CHECK83 SIT_C; its self-test reads it by regex and reports none on a format change. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; CHECK83 is byte-frozen, so the regex target cannot change.
- OPTION 2: Decline -> Phase 86 || Phase 86 FIX: plant `pin regex without a match is a problem` in v7.2-END-DISPOSITION-CHECK.py.txt (CDEND-03): no none fallback, a missing match is a self-test failure; ENDCHK stays byte-identical.
- ROUTE 2: 86 || `pin regex without a match is a problem`
- RECOMMENDED: 1 -- CHECK83 is byte-frozen, so the regex target cannot change

### P84-14 -- V79-W1
- HEADER: V79-W1
- GROUP: V79
- EVIDENCE: CHECK79 --check-record at HEAD: PROBLEM sources: tests/suite_shards.json sha256 98f1163c68400c1f2d3a053a618c6613a3a4359a93b8296a0725e09b7f3f057f != 724a88ce3eca84022f84b575cc0ca9158cd25778d23239319dfd50f2ec5a678d, PROBLEMS 1; CHECK79 has no --at mode
- QUESTION: Phase 84 sitting, P84-14 V79-W1: CHECK79 --check-record at HEAD: PROBLEM sources: tests/suite_shards.json sha256 98f1163c68400c1f2d3a053a618c6613a3a4359a93b8296a0725e09b7f3f057f != 724a88ce3eca84022f84b575cc0ca9158cd25778d23239319dfd50f2ec5a678d, PROBLEMS 1; CHECK79 has no --at mode. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; a frozen checker's pin of a file the shard procedure re-measures; v7.2 Q6 needs a disposition.
- OPTION 2: Decline -> Phase 86 || Phase 86 FIX: plant `source pins are judged at the frozen commit` in 86-PREREG-CHECK.py.txt (CDEND-01): --check-record --at the frozen commit is clean while HEAD differs; CHECK79 and CHECK83 stay byte-identical.
- ROUTE 2: 86 || `source pins are judged at the frozen commit`
- RECOMMENDED: 1 -- a frozen checker's pin of a file the shard procedure re-measures

### P84-15 -- V79-W2
- HEADER: V79-W2
- GROUP: V79
- EVIDENCE: grep -c R79-03 .planning/suite-runtime/SUITE-MEASURE-PHASE-79.json = 0; R79-03 is recorded in 79-RULINGS.md and the v7.1 archive
- QUESTION: Phase 84 sitting, P84-15 V79-W2: grep -c R79-03 .planning/suite-runtime/SUITE-MEASURE-PHASE-79.json = 0; R79-03 is recorded in 79-RULINGS.md and the v7.1 archive. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; a committed measurement record is not edited; R79-03 is recorded beside it.
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: an entry for this item naming R79-03 beside SUITE-MEASURE-PHASE-79.json in .planning/v7.2-RECORD-DEBT-CORRECTIONS.json (proposed), enforced by `test_the_record_debt_corrections_cover_every_declined_item` (proposed) in tests/test_v72_record_debt_corrections.py (proposed); no v7.1 file is edited.
- ROUTE 2: 85 || `test_the_record_debt_corrections_cover_every_declined_item`
- RECOMMENDED: 1 -- a committed measurement record is not edited

### P84-16 -- CHECK83-PIN
- HEADER: CHECK83-PIN
- GROUP: EXTRA
- EVIDENCE: CHECK83 --check-record at HEAD: PROBLEMS 7 (REQUIREMENTS.md replaced at 1d0fa4a0d6, tests/suite_shards.json changed in 84-01); with --at aa49d2aa72: PROBLEMS 0
- QUESTION: Phase 84 sitting, P84-16 CHECK83-PIN: CHECK83 --check-record at HEAD: PROBLEMS 7 (REQUIREMENTS.md replaced at 1d0fa4a0d6, tests/suite_shards.json changed in 84-01); with --at aa49d2aa72: PROBLEMS 0. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; the result of record reproduces at FROZEN1 with --at aa49d2aa72; the HEAD failure is moved sources, not a defect.
- OPTION 2: Decline -> Phase 86 || Phase 86 FIX: plant `source pins are judged at the frozen commit` in 86-PREREG-CHECK.py.txt (CDEND-01): --check-record --at the frozen commit is clean while HEAD differs; CHECK79 and CHECK83 stay byte-identical.
- ROUTE 2: 86 || `source pins are judged at the frozen commit`
- RECOMMENDED: 1 -- the result of record reproduces at FROZEN1 with --at aa49d2aa72
