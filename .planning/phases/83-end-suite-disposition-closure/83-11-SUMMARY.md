---
phase: 83-end-suite-disposition-closure
plan: 11
requirements: [CLEND-02]
gap_closure: true
commit: 7257e33bc0
---

# Phase 83 Plan 11: Harden ENDCHK (gap closure) Summary

ENDCHK now reports a row that borrows another item's ruling, a row citing an R83-T ruling it is not named by, a commit cell that is not exact hex, an OA-SYNTH CLOSED without its pinned evidence, and an altered SITCHECK. CLEND-02 is ticked by hand by the orchestrator after verification, never by this plan; CLEND-01 is untouched.

## Commit

- C83-X2 = `7257e33bc0` (ENDCHK alone; `M .planning/v7.1-END-DISPOSITION-CHECK.py.txt`; STAGED_PRE 0).
- New ENDCHK sha256 `a2c78e208c20a96eb21256ac96ba3f35cf0e79efcd9c7f23c0b7d9b2abd450f2` (C83-X was `e142d177...`).

## Step 0 and ground truth

PLAN sha256 `e1197577...6d08`, PLAN_BASE `fa9a9141c4`, N0 266; all start hashes equal § Fixed values. `RULINGS V02 1 V03 1`;
`RULINGS SELECTIONS "Evidence rule (Recommended)" ; "Hex rule only (Recommended)"`. The re-measurement
(`/c/temp/v71-p83/83-11-prereg.txt`) reproduced every figure: 75 sections {R80 40, R83 33, R83T 2}, no repeats; A 65 rows, 31 dash,
33 equal, 1 mismatch (SHARD3-RESHARD, R80-39, R72-E23); B 37 rows, 4/33/0; one -T citer (OA-SUITE R83-T01); 104 commit cells,
93 x 10 and 11 x 40, 0 non-hex; OA-SYNTH CLOSED f925311a6a, e904ffacef; file lists as predicted.

## RED (in memory only, before any rule)

- Harness against the C83-X blob (sha256 asserted): `RED-SIDE 12/12`, `GREEN-SIDE 1/12`, `HARNESS NOT-GREEN`, EXIT=1, no ERROR or Traceback. Every plant P01..P11 passed the C83-X check.
- Self-test with the 13 new cases, the `build_clean` rewrite and 3 new SUBIDS but no rule code: 16 `FAIL` lines, `SELF-TEST 23/39`, 0 ImportError/SyntaxError/NameError/Traceback. FAIL case names: ruling_subject accept donor, ruling_subject fix donor, type_disagrees -T isolated, -T cross-cite, commit_form HEAD, commit_form HEAD~3, commit_form suffix, closed_evidence other commit, closed_evidence one commit, closed_evidence file not touched, sitcheck pin refuses planted bytes, sitcheck pin runs real bytes, sitcheck pin equals CHECK83 SIT_C; plus `no case fires` for END.ruling_subject, END.commit_form, END.closed_evidence.

## GREEN

- Self-test EXIT=0, `SELF-TEST 36/36`, 0 FAIL; `OLD_OK 23 MISSING []` (all 23 C83-X cases keep name and want).
- Rehearse EXIT=0: `REHEARSE G PROBLEMS 0`, `REHEARSE F PROBLEMS 1 END.test_not_passed`, `REHEARSE S PROBLEMS 1 END.selection_not_verbatim`, `REHEARSE_OK`.
- Harness EXIT=0: `RED-SIDE 12/12`, `GREEN-SIDE 12/12`, `HARNESS GREEN`; every plant OLD `-`, NEW equal to WANT; P11 `OLD - NEW REFUSED WANT REFUSED`.
- `LONG 0 TAB 0 CR 0`; `UNPINNED_SIT 0`; `LOADSIT 2`.

## Check over the committed table

`--check .planning/v7.1-DISPOSITION.md`: EXIT=0, `ROWS 65`, `EXTRA 37`, `PROBLEMS 0`, 0 `PROBLEM` lines.

## Frozen files and key sweep

Seven `FROZEN 0` (CHECK83, SITCHECK, TABLE, CHECK80, CLAUDE.md, .gitignore, 83-REVIEW.md vs PLAN_BASE). sha256 CHECK83 `298380e2...fa59`, SITCHECK `88db3ba5...ab6cb`, TABLE `be3f4d19...a99c`. Key sweep `test_no_real_credential_or_key_material_in_the_repository`: EXIT=0, `1 passed`.

## Rulings cited

- OA-SYNTH evidence rule: ruled by R83-V02, "Evidence rule (Recommended)".
- WR-02 commit-touches-test half: not adopted, by R83-V03, "Hex rule only (Recommended)".
- Allow-map entry `R80-39 -> SHARD3-RESHARD`: per R83-T02 (selected option text): "the END check accepts a Close selection for this row only, because this ruling names it".

## Carried to the milestone audit by R83-V01

CR83-CR-03, CR83-CR-04, CR83-WR-01, CR83-WR-03, CR83-WR-04, CR83-IN-01, CR83-IN-02, CR83-IN-03, CR83-IN-04, CR83-IN-05.

## Deviations from Plan

None - plan executed exactly as written. Notes: `parse_rulings` storing `subject` (data, no rule) was placed in the RED edit because the rewritten `build_clean` reads it; no rule fired in that state. Porcelain was 267 between the edit and the commit (ENDCHK modified, tracked) and 266 after; 267 with this SUMMARY.

## Self-Check: PASSED

C83-X2 `7257e33bc0` exists; ENDCHK and the harness outputs exist under `/c/temp/v71-p83`.
