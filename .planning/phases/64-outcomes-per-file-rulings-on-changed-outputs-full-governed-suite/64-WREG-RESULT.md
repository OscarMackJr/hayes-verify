# Phase 64 -- WREG-01 result for phases 62, 63 and 64

Written by the orchestrator from committed records and the run's own files (scratch script `64-09-records.py`). It
records outcomes and puts every unaccounted node to the developer (Task 4); it rules on nothing.

## Phase 62

- Baseline EV62-B `22583c655c` (`62-WREG-BASELINE-RUN.txt`, runs A/B/C at `09c6665017`).
- R62-B1: the three baseline reds accepted as reference by the developer ("Accept as reference (Recommended)").
- Phase end: CHANGES 0 (`a286042bd9`); no finding (`c5b3102bae`).

## Phase 63

- EV63-E `1b67a17ea3`: CHANGES 126; F1-F6 and N1 ruled by the developer (`63-WREG-RULINGS.md`, `634c58d781`).
- The whole-suite check deferred by Phase 63 is the run recorded here (`64-RUN-RECORD.md`).

## Phase 64

- WOUT-01 apply judge: `64-APPLY-RESULT.md` (`f4620eebcf`), JUDGE_OK; 21 admitted ids applied in C64-A1..A6.
- Full run at F `2fa5dfca9df35b5c127096916c26a86df8adbafd`, six shards plus D64-13 re-runs of shards 1 and 3 (`64-RUN-RECORD.md`).
- Classifier `64-WREG-CLASSIFY.py.txt` over `64-WREG-EXPECTED.txt` (both committed at F, before shard 1), basis per
  B1 "Baselined + no-baseline split (Recommended)" and B2 "Ask per test, grouped by file (Recommended)"
  (`64-SUITE-RULINGS.md`, `371e166ac9`).

Classification counts: `COUNTS CARRIED=0 KEEPOLD=2 ACCEPTED=92 NAMED=37 PRIOR=4 ASK_IF_RED=4 BASELINED=3267 NO_BASELINE_PASS=5973 NO_BASELINE_RED=7 NO_BASELINE_OTHER=1`

Every FINDING line, verbatim from the classifier output:

```
FINDING NO_BASELINE_RED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest FAILED (shard-3); Phase 55: in the Phase 55 failed ids (v6.2) [CLASS.no_baseline_red]
FINDING NO_BASELINE_RED tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces FAILED (shard-6); Phase 55: in the Phase 55 failed ids (v6.2) [CLASS.no_baseline_red]
FINDING NO_BASELINE_RED tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify FAILED (shard-6); Phase 55: in the Phase 55 failed ids (v6.2) [CLASS.no_baseline_red]
FINDING ASK_IF_RED tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set is FAILED (shard-5); history: green at f46c390cc9, red since adcb1c1c74 (64-RESEARCH.md § The demo1a pair: PASSED at the v6.5 base, FAILED at committed HEAD after ems_v2_run_records.py); disclosed, not ruled (63-RULINGS-PLAN.md § Disclosed); D64-11 [CLASS.ask_if_red]
FINDING ASK_IF_RED tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set is FAILED (shard-5); history: red at f46c390cc9 (64-RESEARCH.md § The demo1a pair: FAILED at the v6.5 base); disclosed, not ruled (63-RULINGS-PLAN.md § Disclosed); D64-11 [CLASS.ask_if_red]
FINDING NO_BASELINE_RED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record FAILED (shard-3); Phase 55: in the Phase 55 failed ids (v6.2) [CLASS.no_baseline_red]
FINDING NO_BASELINE_RED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim FAILED (shard-3); Phase 55: in the Phase 55 failed ids (v6.2) [CLASS.no_baseline_red]
FINDING NO_BASELINE_RED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch FAILED (shard-3); Phase 55: in the Phase 55 failed ids (v6.2) [CLASS.no_baseline_red]
FINDING NO_BASELINE_RED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build FAILED (shard-5); Phase 55: in the Phase 55 failed ids (v6.2) [CLASS.no_baseline_red]
FINDING NO_BASELINE tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed SKIPPED (shard-6), neither PASSED nor red; Phase 55: not failed at v6.2 [CLASS.no_baseline_other]
FINDING BASELINED tests/test_run_service_entry_sources.py::test_the_pin_split_record_names_both_pin_checks baseline ABSENT -> run PASSED (shard-6) [CLASS.baselined]
```

FINDINGS 11

### D64-11: the demo1a pair and F3/F4, re-measured in this run

| Node | Outcome now | History | Result |
|---|---|---|---|
| `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected` | PASSED | PASSED in Phase 62 baseline run C (62-WREG-BASELINE-RUN.txt); FAILED in Phase 63 run C (63-WREG-RESULT.md 1b67a17ea3, subprocess.TimeoutExpired, Kernel-Power 506/507 in the window); 63-WREG-RULINGS.md F4 "Carry, re-measure Ph 64 (Recommended)" (634c58d781); D64-11 | info (green) |
| `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` | PASSED | PASSED in Phase 62 baseline run C (62-WREG-BASELINE-RUN.txt); FAILED in Phase 63 run C (63-WREG-RESULT.md 1b67a17ea3, subprocess.TimeoutExpired, Kernel-Power 506/507 in the window); 63-WREG-RULINGS.md F3 "Carry, re-measure Ph 64 (Recommended)" (634c58d781); D64-11 | info (green) |
| `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | FAILED (shard-5) | green at f46c390cc9, red since adcb1c1c74 (64-RESEARCH.md § The demo1a pair: PASSED at the v6.5 base, FAILED at committed HEAD after ems_v2_run_records.py); disclosed, not ruled (63-RULINGS-PLAN.md § Disclosed); D64-11 | FINDING (asked, Task 4) |
| `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set` | FAILED (shard-5) | red at f46c390cc9 (64-RESEARCH.md § The demo1a pair: FAILED at the v6.5 base); disclosed, not ruled (63-RULINGS-PLAN.md § Disclosed); D64-11 | FINDING (asked, Task 4) |

### Git-level evidence

- WREG-PIN (64-01 § Common SC5 command): commit form exit 0; worktree form exit 0.
- `tests/test_run_service_pins.py`: 9 PASSED in this run, none failed.
- CHECK64 `--end HEAD` at F:

```
PLANS 28
PROBLEMS 0
```

### Facts recorded with the findings (measured, not causes ruled)

- The seven NO_BASELINE_RED demo1a nodes are exactly seven of the nine `known_failed_ids` of
  `.planning/suite-runtime/SUITE-MEASURE-PHASE-55.json` (v6.2, 2026-11-18); the other two are R62-B1's PRIOR
  `test_demo0_summary` nodes, red here too as expected.
- Their first assertion lines in this run (`64-09-msgs.py`, CR stripped):
  - certification gate record / certification replay (3): an assertion that `evidence/` (or `evidence/demo1a_runs`)
    does not exist; the gitignored `evidence/demo1a_runs` is present in this working tree.
  - readonly proof (3): `the reflog line carries no identity segment` / `assert None is not None` on the origin/main
    ref and its newest reflog entry.
  - reconciliation (1): the committed record differs from a fresh build (`At index 4381 diff: b'f' != b't'`).
  - profile boundaries (2, D64-11): module-scope figure 62 vs 60, and extra items in the outside-glob routing set.
- `test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed` is
  SKIPPED: `ac63778db896cd82e4d6407ebcae79092b678ab6 is a root commit for src/hayes_verify/cli.py; no parent
  revision to plant against`.
- `test_run_service_entry_sources.py::test_the_pin_split_record_names_both_pin_checks` PASSED; it is absent from
  the baseline because commit `bea0f18e08` (63-07, WSPLIT-01) added it after EV62-B.

### Per-file question plan (Task 4, R64-07 "Accept the pair form (Recommended)")

One question per file, single-select for one node (`Accept the new outcome` / `Carry red, named` / `Stop`),
multi-select Accept/Carry pairs for two nodes (Stop via Other), stated `part i of m` for more than two. Batches of at
most four questions.

- F01 (batch 1) `tests/test_demo1a_certification_gate_record.py`: single-select; nodes `test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
- F02 (batch 1) `tests/test_demo1a_certification_replay.py`: multi-select pairs; nodes `test_each_golden_replays_through_the_entry_point_and_reproduces`, `test_main_exits_non_zero_under_a_shadowed_hayes_verify`
- F03 (batch 1) `tests/test_demo1a_profile_boundaries.py`: multi-select pairs; nodes `test_the_module_scope_figures_are_the_measured_set`, `test_the_outside_glob_routing_exemptions_are_the_measured_set`
- F04 (batch 1) `tests/test_demo1a_readonly_proof.py`, part 1 of 2: multi-select pairs; nodes `test_no_reflog_identity_enters_the_record`, `test_the_layers_hold_together_and_cover_what_they_claim`
- F05 (batch 2) `tests/test_demo1a_readonly_proof.py`, part 2 of 2: single-select; nodes `test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
- F06 (batch 2) `tests/test_demo1a_reconciliation.py`: single-select; nodes `test_the_committed_record_equals_a_fresh_build`
- F07 (batch 2) `tests/test_demo1a_run_entrypoint.py`: single-select; nodes `test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`
- F08 (batch 2) `tests/test_run_service_entry_sources.py`: single-select; nodes `test_the_pin_split_record_names_both_pin_checks`
