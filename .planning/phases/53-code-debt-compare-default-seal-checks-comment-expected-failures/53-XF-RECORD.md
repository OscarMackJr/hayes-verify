# Phase 53 -- the 13 expected failures, fixed or re-ruled (KXF-01, ROADMAP Phase 53 SC4)

Status: written by an agent (plan 53-08 Task 2). This record rules on nothing. It places each of the 13
`V61_EXPECTED_FAILED_IDS` beside its diagnosis entry in `50-XF-DIAGNOSIS.md`, the developer's selection for its
cluster quoted verbatim from `53-DISCUSSION-LOG.md`, and its disposition with the evidence. It is checked by
`53-XF-CHECK.py.txt` (committed before this record, with its pre-record result pre-registered), which reads only
`git show <base>:` / `<end>:` bytes.

## The 13 ids

| # | Node id | Cluster | Cause (diagnosis) | Ruling | Option selected (verbatim) | Disposition | Evidence |
|---|---|---|---|---|---|---|---|
| 1 | `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | C1 DEMO-1A certification | `evidence/` now exists (the consumed DEMO-1B run package); the test asserts its absence. `50-XF-DIAGNOSIS.md:80` | D53-01 | "Keep, re-ruled (Recommended)" | kept, re-ruled (D53-01) | kept as in v6.1 (50-XF-KEPT-RECORD.md row 1); still failing in shard-3 (53-SHARD3-MEASURE.md run 3, FAILED lines) |
| 2 | `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | C1 DEMO-1A certification | `evidence/` now exists (the consumed DEMO-1B run package); the test asserts its absence. `50-XF-DIAGNOSIS.md:96` | D53-01 | "Keep, re-ruled (Recommended)" | kept, re-ruled (D53-01) | kept as in v6.1 (50-XF-KEPT-RECORD.md row 2); in shard-6, not re-run in Phase 53 (judged by the Phase 55 governed suite) |
| 3 | `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | C1 DEMO-1A certification | `evidence/` now exists (the consumed DEMO-1B run package); the test asserts its absence. `50-XF-DIAGNOSIS.md:109` | D53-01 | "Keep, re-ruled (Recommended)" | kept, re-ruled (D53-01) | kept as in v6.1 (50-XF-KEPT-RECORD.md row 3); in shard-6, not re-run in Phase 53 (judged by the Phase 55 governed suite) |
| 4 | `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` | C2 reflog | the origin/main reflog is 0 bytes and cannot be recreated without fabrication (DI-28-SUITE-01). `50-XF-DIAGNOSIS.md:122` | D53-02 | "Keep, re-ruled (Recommended)" | kept, re-ruled (D53-02) | kept as in v6.1 (50-XF-KEPT-RECORD.md row 4); still failing in shard-3 (53-SHARD3-MEASURE.md run 3, FAILED lines) |
| 5 | `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` | C2 reflog | the origin/main reflog is 0 bytes and cannot be recreated without fabrication (DI-28-SUITE-01). `50-XF-DIAGNOSIS.md:137` | D53-02 | "Keep, re-ruled (Recommended)" | kept, re-ruled (D53-02) | kept as in v6.1 (50-XF-KEPT-RECORD.md row 5); still failing in shard-3 (53-SHARD3-MEASURE.md run 3, FAILED lines) |
| 6 | `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` | C2 reflog | the origin/main reflog is 0 bytes and cannot be recreated without fabrication (DI-28-SUITE-01). `50-XF-DIAGNOSIS.md:149` | D53-02 | "Keep, re-ruled (Recommended)" | kept, re-ruled (D53-02) | kept as in v6.1 (50-XF-KEPT-RECORD.md row 6); still failing in shard-3 (53-SHARD3-MEASURE.md run 3, FAILED lines) |
| 7 | `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | C2 reflog | the origin/main reflog is 0 bytes, so a fresh build no longer equals the committed reconciliation record. `50-XF-DIAGNOSIS.md:161` | D53-02 | "Keep, re-ruled (Recommended)" | kept, re-ruled (D53-02) | kept as in v6.1 (50-XF-KEPT-RECORD.md row 7); in shard-5, not re-run in Phase 53 (judged by the Phase 55 governed suite) |
| 8 | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` | C3 fence-mask | the fenced example headings at 14-14-SUMMARY.md:118 and :124 trip the Phase 14 checkpoint mask test. `50-XF-DIAGNOSIS.md:177` | D53-03 | "Fix the mask test (Recommended)" | fixed (D53-03) | fix commit 2b8eca1f0d (test(53-05)); the two headings pinned exactly, RED/GREEN proof in memory in `test_the_fenced_example_pin_is_exact_and_a_hidden_heading_is_still_caught`; 53-05's pytest lines are not in a committed record at this commit (no 53-05 SUMMARY yet); shard-4 not re-run in Phase 53 |
| 9 | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` | C3 fence-mask | the mutation harness fails only because it names #8. `50-XF-DIAGNOSIS.md:194` | D53-03 | "Fix the mask test (Recommended)" | fixed (D53-03) | fix commit 2b8eca1f0d (test(53-05)), which fixes #8 and so #9; the harness file itself is byte-unchanged (53-XF-CHECK X8); 53-05's pytest lines are not in a committed record at this commit; shard-4 not re-run in Phase 53 |
| 10 | `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected` | C4 S13 timeouts | the seeded subprocess build exceeded the 180 s timeout at :33 (measured 333.37 s in Phase 50). `50-XF-DIAGNOSIS.md:207` | D53-04 | "Raise the timeout (Recommended)" | fixed (D53-04) | fix commit 7a5671a976 (fix(53-06)), timeout 180 -> 780; node run `2 passed in 1244.12s (0:20:44)` (53-TIMEOUT-MEASURE.md); 53-SHARD3-MEASURE.md run 3 `4 failed, 1188 passed in 2000.29s (0:33:20)`, passed |
| 11 | `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` | C4 S13 timeouts | the two seeded subprocess builds exceeded the 180 s timeout at :33 (measured 333.37 s in Phase 50). `50-XF-DIAGNOSIS.md:221` | D53-04 | "Raise the timeout (Recommended)" | fixed (D53-04) | fix commit 7a5671a976 (fix(53-06)), timeout 180 -> 780; node run `2 passed in 1244.12s (0:20:44)` (53-TIMEOUT-MEASURE.md); 53-SHARD3-MEASURE.md run 3 `4 failed, 1188 passed in 2000.29s (0:33:20)`, passed; run 1 failed it (see below) |
| 12 | `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` | C5 provenance vs live EMS | the committed summary's `ems_commit` is compared with the live sibling EMS HEAD, which moves. `50-XF-DIAGNOSIS.md:233` | D53-05 | "Keep, re-ruled (Recommended)" | kept, re-ruled (D53-05) | kept as in v6.1 (50-XF-KEPT-RECORD.md row 12); in shard-2, not re-run in Phase 53 (judged by the Phase 55 governed suite) |
| 13 | `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` | C5 provenance vs live EMS | the committed summary's `ems_commit` is compared with the live sibling EMS HEAD, which moves. `50-XF-DIAGNOSIS.md:253` | D53-05 | "Keep, re-ruled (Recommended)" | kept, re-ruled (D53-05) | kept as in v6.1 (50-XF-KEPT-RECORD.md row 13); in shard-2, not re-run in Phase 53 (judged by the Phase 55 governed suite) |

Shard numbers are the 1-based positions in `tests/suite_shards.json` (shard-3 is `shards[2]`).

### Shard-3 evidence for #10 and #11: which run, and why

`53-SHARD3-MEASURE.md` holds three shard-3 runs, all recorded there with the developer's rulings verbatim:

- **Run 1** printed `5 failed, 1187 passed in 2601.51s (0:43:21)`: it did not match the pre-registration, because
  `test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` failed its builds-equal assertion
  (not a timeout; pytest's diff showed `ems_commit` among the differing values). Run 1 failed #10 in that file's
  labelling. Note: that file calls this test "#10"; in `V61_EXPECTED_FAILED_IDS` order (this table) it is #11. A 30 s
  standby inside run 1's window is disclosed there. Ruling on run 1: "Re-run shard-3 once".
- **Run 2** was invalidated by standby (Kernel-Power 506/507 events during the run) and stopped under the ruling
  "Stop; rule a 3rd run (Recommended)"; its printed final line is recorded there as not a result.
- **Run 3** is the run this record uses, as that ruling directs ("53-08 uses that run"): `4 failed, 1188 passed in
  2000.29s (0:33:20)`, no standby events, the four FAILED ids exactly the pre-registered #1, #4, #5, #6; both #10 and
  #11 PASSED (call durations as recorded there: `560.42s` and `273.85s`).

## Resulting expected failed set (for Phase 55, KGATE-02)

The nine ids, in V61 order:

`tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
`tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
`tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`
`tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
`tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`
`tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`
`tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
`tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
`tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`

The five per-cluster selections that produce it (`53-DISCUSSION-LOG.md`, verbatim):

- D53-01 (C1, #1-#3): "Keep, re-ruled (Recommended)"
- D53-02 (C2, #4-#7): "Keep, re-ruled (Recommended)"
- D53-03 (C3, #8, #9): "Fix the mask test (Recommended)"
- D53-04 (C4, #10, #11): "Raise the timeout (Recommended)"
- D53-05 (C5, #12, #13): "Keep, re-ruled (Recommended)"

`53-CONTEXT.md` states it: "Resulting expected failed set (for KGATE-02): the 9 ids #1-#7, #12, #13."

This set is the consequence of those five per-cluster selections. The plan's draft of this record said it was not
put to the developer as a separate list; that is not so, and is corrected here: the list was also put to the
developer as R53-08 ("the v6.2 expected failed set", `53-RULINGS-PLAN.md`), whose selection was, verbatim,
"Confirm the nine".

Where it lives: `scripts/suite_shard_tools.py:118` `V62_EXPECTED_FAILED_IDS` (`V61_EXPECTED_FAILED_IDS[:7] +
V61_EXPECTED_FAILED_IDS[11:]`, one name, R53-05). `V61_EXPECTED_FAILED_IDS` stays as the historical v6.1 record of
all 13, unedited.

## Phase 55 hazard (R53-01)

R53-01's selection, verbatim: "Wire it in Phase 55 (Recommended)". Phase 53 adds only the V62 constant and its pin
test; the tool still compares against V61. Sites at this record's commit (`scripts/suite_shard_tools.py`):

- `union_problems` default `expected_failed=V61_EXPECTED_FAILED_IDS`: `:459`
- `measurement_record`'s `"known_failed_ids": sorted(V61_EXPECTED_FAILED_IDS)`: `:597`
- `_cmd_union_check`'s `union_problems(whole, texts)`: `:702`
- measure-record's `union_problems(whole, texts)`: `:787`, and its refusal `raise RunOutputError(...)`: `:789`
- the `--prior-record` check `sorted(V61_EXPECTED_FAILED_IDS)`: `:896`

Consequence: with #8-#11 passing, `union-check` prints `failed set differs: unexpected [] absent [<the four>]` (the
four being #8-#11), exits 1, and measure-record refuses. The proof in code:
`test_the_v62_expected_ids_are_the_nine_ruled_under_d53`'s absent-four leg and the existing
`test_the_v61_default_reports_a_fixed_id_that_fails_again` (`tests/test_suite_shard_six_tools.py`). Phase 55 needs
its own ruled `scripts/` change to select the v6.2 set before its governed suite can be compared.

## Collected counts

Planner-measured `--collect-only -q` at c0346ed9e0 (before) and expected after; not re-measured by this plan, which
runs no test suite. The added test names are checked by `53-XF-CHECK.py.txt` X9.

- `tests/test_suite_shard_six_tools.py 38 -> 40` (shard-2: AST floor 779 -> 781, recorded 1493)
- `tests/test_run_service_resume.py 51 -> 53` (shard-6: AST floor 1728 -> 1730, recorded 1735, margin 7 -> 5)
- `tests/test_governance_coverage_phase_fourteen_checkpoint.py 19 -> 20` (shard-4: AST floor 896 -> 897, recorded 1497)

`tests/suite_shards.json` is unchanged (53-XF-CHECK X8): each of the three files is already listed in it, and the
recorded per-shard counts are rewritten only by Phase 55's `measure-record --write-manifest`.

## EMS bracket (SC4)

Both records are in `53-EMS-RECORD.md`, taken from the developer's own `!` output:

- Record 1: 2026-11-17, this repository's HEAD `f053d47ecdd5ab10c59ac8672e904aceeca62332` (before plan 53-06);
  printed `c04763d97e6356fc0143b713e70e3ca680044115` / `feature/ems-aa3-archive-applicability-authority` / `118`.
- Record 2: 2026-11-17, this repository's HEAD `6e471cd1a6a242109df493851b6d10c685bc0de9` (after shard-3 run 1);
  printed `7ffec8e19e53750a42970051d2459ac3c1a61438` / `feature/ems-aa3-archive-applicability-authority` / `118`.

The printed blocks are not equal: the EMS commit line differs; the branch and the 118 count are the same (the check
prints `X7 EMS differ, ruled: "Disclose and continue"`). SC4's "recorded equal" was not met; it is settled by the developer's ruling quoted here.

The developer's ruling (`53-EMS-RECORD.md`, section "Developer ruling on the EMS difference"), verbatim:

> **Option selected (verbatim):** "Disclose and continue"
>
> Free-text notes: none.

The difference is disclosed and carried to the Phase 55 gate. Shard-3 run 3 was taken after Record 2; no EMS record
brackets it.

## Line-citation drift

Tracked `.planning` `.md`/`.txt`/`.json` files at P0 (excluding `.planning/phases/53-*`) cite
`suite_shard_tools.py:<N>` with N >= 58 exactly 134 times (`53-XF-CHECK.py.txt` prints `DRIFT 134`). Each held at the
commit it was written at; after plan 53-02 moved the constant they read differently at HEAD. They are recorded here,
not edited.

## Carried, not fixed here

- V50R3-01 and W52-01 (checks judged at HEAD after later changes): carried to Phase 55, as `53-CONTEXT.md` states.
- Carried to the packet per `53-RULINGS-PLAN.md`:
  - R53-01 -- Gate wiring
  - R53-04 -- Research first (orchestrator pick)
  - R53-05 -- one new name (orchestrator pick)
  - R53-06 -- EMS Record 1 moved (orchestrator pick)
  - R53-07 -- a differing EMS bracket is a developer stop (orchestrator pick)
