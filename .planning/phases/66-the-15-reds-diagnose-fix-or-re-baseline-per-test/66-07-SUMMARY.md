---
phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test
plan: 07
subsystem: governance / regression evidence
tags: [DRED-01, D66-06, D66-01, TARGETED66, BASE65, phase-end]
requires: [66-04, 66-05, 66-06, 66-08]
provides: "the Phase 66 phase-end TARGETED66 evidence: run, node-by-node compare with BASE65, EXPECT_OK"
affects: [Phase 69 (full governed six-shard suite, classifier reads .planning/v6.6-RULED-REDS.json)]
key-files:
  created:
    - .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-07-SUMMARY.md
  modified: []
decisions: []
metrics:
  completed: 2026-11-28
  targeted66_run: "2874.21s (0:47:54)"
  tasks: 2
  repository_files: 1
---

# Phase 66 Plan 07: Phase-end TARGETED66 evidence Summary

One background real-tree TARGETED66 run (76 files plus 10 node ids, 2345 nodes) gave `10 failed, 2335 passed`; the
derived compare against BASE65 printed exactly the pre-registered block (`COUNTS CHANGED 5 NEW 45 GONE 0`, `REGISTRY FIXED
5 REBASELINED 10 RUN_REDS 10`, `COMPARE_OK`) and the expectation check printed `EXPECT_OK`: the 5 FIXED nodes are FAILED ->
PASSED, the 10 REBASELINED nodes are still FAILED and are the run's only reds, the 45 new nodes are PASSED, nothing is gone.

This is the re-run of 66-07 after the 66-08 gap plan (R66-E6, R66-09, R66-11); 66-07-PLAN.md was amended in place at
PLANS3. Every observed value equalled its pre-registered value; no STOP fired, nothing was re-run.

## Values

- Cited rule: `.planning/v6.6-DISPATCH-RULE.md`; STOP rules of 66-04 § Common additions.
- P1 = `1902c6b3f0afb89b4bbc872d00c638f04144cbf7`
- PLANS2 = `e88d3c17efd0f795183d2478fc2bb2483b4e2bf9`
- P2 = `6db9f71d651dc51dac393db1406794ac0f8b1934`; PLANS3 = `0d0bd0d5301def23fea2d1b793a71f08bf0e4d03`
- PLAN_BASE = `7c802ee296941e0ea6a3e2bcc7bb631246ea96e6` (HEAD at the start of Task 1, the 66-08 SUMMARY commit)
- 66-07-PLAN.md sha256 `681e1c60b8593cbeb7667f673823239d6473dc81365b90d1bd769cfe1e15198a` (measured on disk before
  starting; equal to the dispatch value)
- `git rev-list "$PLANS2" | grep -cx "$P1"` = 1; `git rev-list HEAD | grep -cx "$PLANS2"` = 1; `... "$PLANS3"` = 1.
- Commits since PLANS2 outside `.planning/` (4, in order): `fix(66-08):`, `feat(66-06):`, `fix(66-05):`, `fix(66-04):`.
- `git show HEAD:.planning/v6.6-RULED-REDS.json | sha256sum` = `b4012ba0e3de83a16fed17aeffd8063ba529443dff63fbbd2b52eae4f945ffc1`;
  `git show HEAD:tests/test_v66_ruled_reds.py | sha256sum` = `9e9d9e135d615a89371c653f7733550ea6dfaa29dbf2f25db1cf7e3ca8e87b7c`
  (C66-G landed).
- SCRATCH = `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/80fbdb5a-1b5a-406b-b3e2-dc0c17dd12c2/scratchpad`
  (outside the repository).

## Task 1: gate, extract, derive, collect, run, compare, expect

BOOTSTRAP `66-07-extract.py` written with the Write tool, sha256
`c9f87ba955f857adb5bcecd65a2a90a8196efa966dcb54689e46241c46d65ebe` (equal to its heading). Extract output (five lines,
each equal to the pre-registered digest):

```text
EXTRACTED 66-07-gate.py 909f9347d4c5cb6160bed2034a79a254a3c8e232c3e5fe7234fcee4d1a3fbaf4
EXTRACTED 66-07-derive.py 3979172bc79f3a5fe6230470cc77c7540a5f4dabe4664766cea65b5cc9a1405f
EXTRACTED 66-07-expect.py ced919ea22b1b3a9ec1d2bd1566f5f247f3d378aeb794a339de2179dcb762345
EXTRACTED 66-07-args.txt 3c0cd87f038436f8e10d40b8c622e7e908e90a5975ec28efc3652c225aa8f242
EXTRACTED 66-07-new.txt bd7b878f5314c8d48ef8fd79d6b6299e7de915f77b5bf5a278cf6823cc52c2ac
```

Gate (`66-07-gate.py`, whole output):

```text
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-01-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-02-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-03-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-04-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-05-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-01-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-02-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-03-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-04-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-05-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-06-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-07-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-08-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-01-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-02-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-03-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-04-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-05-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-06-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-07-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-08-PLAN.md OK
PLANS 21
PROBLEMS 0
STDERR_BYTES 0
SELFTEST_LAST SELF-TEST 58/58
SELFTEST_SHA 7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091
SELFTEST_STDERR_BYTES 0
GATE_OK
```

Derive (`66-07-derive.py`):

```text
SOURCE_SHA 1700f10bc2331642eb973386f5946a1c4f988b6daf0f6f81b0e5fabcf350a600
COMPARE_SHA 7ba00c8341b8493ac8495c2e11f76cfef48f3abf348d6d85a768e4a746ad506a
DERIVE_OK
```

Read-only collect (`--collect-only -q -p no:cacheprovider -p tests.aa4_suite_netblock tests/test_run_service_*.py` plus
the 47 lines of `66-07-args.txt`, background, unpiped). `cmp` of `git status --porcelain -uall --ignored` before and after:
`RC_WROTE_NOTHING`.

```text
0   (procs before collect)
PYTEST_EXIT=0
2345 tests collected in 7.13s
node-id lines: 2345
```

TARGETED66, once (`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_*.py
"${A[@]}"`, `run_in_background`, unpiped, output to `$SCRATCH/66-07-t-out.txt`; exactly one TARGETED66 output file).
Exit, pytest's own last line, and its 10 `FAILED` lines (0 `ERROR` lines):

```text
0   (procs before run)
PYTEST_EXIT=1
last line: 10 failed, 2335 passed in 2874.21s (0:47:54)
FAILED tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
FAILED tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
FAILED tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
FAILED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
```

Compare (`66-07-compare.py --new <the 45 ids of 66-07-new.txt> 66-07-t-out.txt`, cwd the repository root), the full
`66-07-cmp.txt` with CR stripped, then its exit file:

```text
TARGETED_FILES 76
RUN_SUMMARY 10 failed, 2335 passed in 2874.21s (0:47:54)
BASE_NODES 2300 RUN_NODES 2345
CHANGED tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set FAILED -> PASSED
CHANGED tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set FAILED -> PASSED
CHANGED tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor FAILED -> PASSED
CHANGED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs FAILED -> PASSED
CHANGED tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep FAILED -> PASSED
NEW tests/test_ems_v2_output_regen.py::test_the_admission_chain_is_load_bearing PASSED
NEW tests/test_run_service_applicability_pin.py::test_a_dict_subclass_with_an_overridden_get_is_refused_through_run PASSED
NEW tests/test_run_service_applicability_pin.py::test_a_str_subclass_citation_is_refused_through_run PASSED
NEW tests/test_run_service_applicability_pin.py::test_applicability_bound_uses_no_isinstance_on_its_inputs PASSED
NEW tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_field] PASSED
NEW tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_key] PASSED
NEW tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_record_key] PASSED
NEW tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_stamp] PASSED
NEW tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_value] PASSED
NEW tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[lying_get] PASSED
NEW tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[lying_list] PASSED
NEW tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[ne_dict] PASSED
NEW tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[raising_eq_stamp] PASSED
NEW tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[values_override] PASSED
NEW tests/test_run_service_applicability_pin.py::test_finish_seal_over_hostile_applicability_records_is_refused_not_raised[raising_eq_stamp] PASSED
NEW tests/test_run_service_applicability_pin.py::test_finish_seal_over_hostile_applicability_records_is_refused_not_raised[raising_eq_value] PASSED
NEW tests/test_run_service_applicability_pin.py::test_finish_seal_over_hostile_applicability_records_is_refused_not_raised[raising_lt_key] PASSED
NEW tests/test_run_service_applicability_pin.py::test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[broad_except] PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[citation0_type] PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[citations_type] PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[field_str] PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[key_str] PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[record_key_str] PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[record_pair] PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[records_type] PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[stamp_str] PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[value_str] PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_finish_seal_applicability_stop_is_load_bearing PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_finish_seal_stop_precedes_both_arms PASSED
NEW tests/test_run_service_applicability_pin.py::test_the_verify_binding_clause_sits_only_in_verified_rebuild PASSED
NEW tests/test_v66_ruled_reds.py::test_every_row_agrees_with_its_diagnosis_row_and_base65 PASSED
NEW tests/test_v66_ruled_reds.py::test_every_row_is_fixed_or_rebaselined_with_a_ruling_id PASSED
NEW tests/test_v66_ruled_reds.py::test_every_ruling_id_resolves_to_a_verbatim_selection_naming_its_node PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_check_is_load_bearing[duplicate_node] PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_check_is_load_bearing[expected_disposition] PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_check_is_load_bearing[foreign_node] PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_check_is_load_bearing[fourteen_rows] PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_check_is_load_bearing[label_disagrees] PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_check_is_load_bearing[missing_ruling_id] PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_check_is_load_bearing[non_canonical_bytes] PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_check_is_load_bearing[sixteen_rows] PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_check_is_load_bearing[unknown_ruling_id] PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_holds_exactly_the_fifteen_phase_65_prior_nodes PASSED
NEW tests/test_v66_ruled_reds.py::test_the_record_is_canonical_json_with_the_closed_key_set PASSED
COUNTS CHANGED 5 NEW 45 GONE 0
REGISTRY FIXED 5 REBASELINED 10 RUN_REDS 10
COMPARE_OK
CMP_EXIT=0
```

Expectation (`66-07-expect.py check 66-07-cmp.txt 66-07-t-out.txt`):

```text
EXPECT_OK
```

## The 15 (generated from `.planning/v6.6-RULED-REDS.json`, BASE65 `65-WREG-BASELINE.txt` and the run's `-rA` lines)

| # | Node | Ruling | Disposition | BASE65 | TARGETED66 |
|---|------|--------|-------------|--------|------------|
| 1 | `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` | R66-C01 | REBASELINED | FAILED | FAILED |
| 2 | `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` | R66-C02 | REBASELINED | FAILED | FAILED |
| 3 | `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` | R66-C03 | REBASELINED | FAILED | FAILED |
| 4 | `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | R66-C04 | REBASELINED | FAILED | FAILED |
| 5 | `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | R66-C05 | REBASELINED | FAILED | FAILED |
| 6 | `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | R66-C06 | REBASELINED | FAILED | FAILED |
| 7 | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | R66-C07 | FIXED | FAILED | PASSED |
| 8 | `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set` | R66-C08 | FIXED | FAILED | PASSED |
| 9 | `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` | R66-C09 | REBASELINED | FAILED | FAILED |
| 10 | `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` | R66-C10 | REBASELINED | FAILED | FAILED |
| 11 | `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` | R66-C11 | REBASELINED | FAILED | FAILED |
| 12 | `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | R66-C12 | REBASELINED | FAILED | FAILED |
| 13 | `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | R66-C13 | FIXED | FAILED | PASSED |
| 14 | `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` | R66-C14 | FIXED | FAILED | PASSED |
| 15 | `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep` | R66-C15 | FIXED | FAILED | PASSED |

## Task 2: snapshots and delta checks

The six snapshot pairs of 66-04 § Common additions (prefix `66-07-`), taken before Task 1 and again before writing this
SUMMARY, and the `../ems` token count over every `66-07-*.py` scratch script:

```text
SAME porc
SAME count
SAME diff
SAME srctests
SAME srcdiff
SAME refs
count 268
sibling-token-count 66-07-build-summary.py 0
sibling-token-count 66-07-compare.py 0
sibling-token-count 66-07-derive.py 0
sibling-token-count 66-07-expect.py 0
sibling-token-count 66-07-extract.py 0
sibling-token-count 66-07-gate.py 0
```

The porcelain count is 268 before and after (the committed SUMMARY is the only new path, and it is tracked once
committed). No ref or reflog moved (`REFS_SAME`).

## ROADMAP 66 success-criteria map

- SC1 -> `66-DIAGNOSIS.md` (C66-D): the 15 diagnosed.
- SC2 -> C66-R (`6c05dee9f0187bb039280de67b20c77cc0637ef5`) plus the five `CHANGED ... FAILED -> PASSED` lines above
  (#7, #8, #13, #14, #15).
- SC3 -> the 14 `tests/test_v66_ruled_reds.py` nodes, all `NEW ... PASSED` above.
- SC4 -> `COMPARE_OK` (and `EXPECT_OK`) above, and no command naming the sibling clone (`../ems` count 0 over every
  scratch script; the guard hook denies any command naming it).

## Carried for Phase 69 (D66-06)

- The full governed six-shard suite (DREG-01's end half), whose classifier reads `.planning/v6.6-RULED-REDS.json`.
- R66-D13's standing re-record rule.

## Agent picks (not rulings)

- Agent pick (not a ruling): the TARGETED66 file set (39 `tests/test_run_service_*.py` by glob, the 37 named files, the 10
  REBASELINED node ids), as pre-registered in the plan.
- Agent pick (not a ruling): the derivation's eight byte replacements of `65.1-08-compare.py`.
- Agent pick (not a ruling): the read-only collect pre-check before the run.
- Agent reading (not a ruling): #1-#3 read the sibling clone and #9-#12 read the origin/main reflog themselves,
  read-only, as existing tests; no command named the clone.

## Deviations from Plan

None in substance. Disclosed: one Git Bash start-up crash (exit 5, `add_item ... failed`) on the first gate/derive
launch; nothing ran (the output files were confirmed absent) and the identical command was relaunched. Two commands
were denied by the guard hook before running because their text held the sibling-clone token: a first ancestry check
that also listed the SCRATCH parent (that listing was dropped), and the first after-snapshot command, whose echo label
held the token (relaunched with the label renamed `sibling-token-count`; the grep pattern is unchanged). Helper
files outside the plan's list were written to SCRATCH only (`66-07-vars.sh`, `66-07-build-summary.py` with its prose
template `66-07-prose.md`, and `66-07-snap-out.txt`); none is in the repository. No tracking file was written.

## Self-Check

`66-07-SUMMARY.md` is the only path of its commit; COMPARE_OK and EXPECT_OK appear as whole lines; each of the five script
digests appears in its heading below.

## Self-Check: PASSED

## Scripts (appended from the scratch bytes, never retyped)

### 66-07-extract.py -- sha256 c9f87ba955f857adb5bcecd65a2a90a8196efa966dcb54689e46241c46d65ebe

```python
"""66-07 extraction (66-01 Common additions convention): reads the named Phase 66 PLAN files as
bytes and writes each named `#### EXACT <name>` block to this script's directory, LF only."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH66 = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test"
HERE = Path(__file__).resolve().parent
FILES = {
    "gate": ("66-07", "66-07-gate.py"),
    "derive": ("66-07", "66-07-derive.py"),
    "expect": ("66-07", "66-07-expect.py"),
    "new-ids": ("66-07", "66-07-new.txt"),
    "targeted-args": ("66-07", "66-07-args.txt"),
}


def exact(plan, name):
    lines = (PH66 / f"{plan}-PLAN.md").read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count("#### EXACT " + name) == 1, name
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


names = sys.argv[1:]
if not names or any(n not in FILES for n in names):
    print("USAGE:", " ".join(FILES))
    sys.exit(2)
for name in names:
    plan, fname = FILES[name]
    data = exact(plan, name).encode("utf-8")
    assert b"\r" not in data, name
    out = HERE / fname
    out.write_bytes(data)
    print("EXTRACTED", fname, hashlib.sha256(out.read_bytes()).hexdigest())
```

### 66-07-gate.py -- sha256 909f9347d4c5cb6160bed2034a79a254a3c8e232c3e5fe7234fcee4d1a3fbaf4

```python
"""66-07 dispatch gate: CHECK66's whole default-run stdout must equal this PLAN's `gate-output`
block and its whole --self-test stdout must have the 66-01 `selftest-after` sha256; no stderr.
Prints both outputs, then GATE_OK last only if both hold."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-07-PLAN.md"
SELFTEST_SHA = "7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091"


def exact(name):
    lines = PLAN.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count("#### EXACT " + name) == 1, name
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


def check(*extra):
    proc = subprocess.run(
        [str(ROOT / ".venv/Scripts/python.exe"), "-B", ".planning/v6.6-DISPATCH-CHECK.py.txt", *extra],
        cwd=str(ROOT), capture_output=True,
    )
    return proc.stdout.decode("utf-8").replace("\r", ""), proc.stderr


got, err = check()
st, st_err = check("--self-test")
print(got, end="")
print("STDERR_BYTES", len(err))
print("SELFTEST_LAST", st.rstrip("\n").split("\n")[-1])
print("SELFTEST_SHA", hashlib.sha256(st.encode("utf-8")).hexdigest())
print("SELFTEST_STDERR_BYTES", len(st_err))
ok = got == exact("gate-output") and not err and not st_err
ok = ok and hashlib.sha256(st.encode("utf-8")).hexdigest() == SELFTEST_SHA
print("GATE_OK" if ok else "GATE_FAILED")
sys.exit(0 if ok else 1)
```

### 66-07-derive.py -- sha256 3979172bc79f3a5fe6230470cc77c7540a5f4dabe4664766cea65b5cc9a1405f

```python
"""66-07 compare derivation (D66-06: a derived copy of the 65.1 compare script). 66-07-compare.py is
65.1-08-compare.py (the fenced block of 65.1-08-SUMMARY.md, sha256 1700f10b...a600) with exactly
the eight byte replacements below, each found exactly once. Prints DERIVE_OK only on the
pre-registered digests. Usage: ... 66-07-derive.py"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
SUMMARY = ROOT / ".planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-08-SUMMARY.md"
HERE = Path(__file__).resolve().parent
SOURCE_SHA = "1700f10bc2331642eb973386f5946a1c4f988b6daf0f6f81b0e5fabcf350a600"
COMPARE_SHA = "7ba00c8341b8493ac8495c2e11f76cfef48f3abf348d6d85a768e4a746ad506a"

OLD_NAMED = b'''TARGETED_NAMED = (
    "tests/test_demo1a_profile_boundaries.py",
    "tests/test_demo1b_consumption_record.py",
    "tests/test_ems_v2_decision_reader_purity.py",
    "tests/test_ems_v2_output_regen.py",
    "tests/test_ems_v2_run_records.py",
    "tests/test_ems_v2_run_records_purity.py",
    "tests/test_v6_closing_packet.py",
    "tests/test_v61_closing_packet.py",
    "tests/test_v62_closing_packet.py",
    "tests/test_lint_line_length_regression.py",
)
'''
NEW_NAMED = b'''TARGETED_NAMED = (
    "tests/test_aa4_launcher_purity.py",
    "tests/test_aa4_run_record_sink.py",
    "tests/test_aa4_suite_lint.py",
    "tests/test_aa4_suite_offline.py",
    "tests/test_demo0_authority_record.py",
    "tests/test_demo1a_certification.py",
    "tests/test_demo1a_control_collectors.py",
    "tests/test_demo1a_control_evaluators.py",
    "tests/test_demo1a_profile_boundaries.py",
    "tests/test_demo1b_consumption_record.py",
    "tests/test_demo1b_contracts.py",
    "tests/test_demo3_debt_pins.py",
    "tests/test_demo3_debt_seam_and_schema.py",
    "tests/test_demo3_debt_suite_measurement.py",
    "tests/test_demo3_fixture_run_launcher.py",
    "tests/test_demo3_module_surface.py",
    "tests/test_demo3_seam_isolation.py",
    "tests/test_ems_v2_decision_reader_purity.py",
    "tests/test_ems_v2_output_regen.py",
    "tests/test_ems_v2_run_records.py",
    "tests/test_ems_v2_run_records_purity.py",
    "tests/test_governance_coverage_phase_fourteen_debt_closure.py",
    "tests/test_governance_coverage_phase_seven_security.py",
    "tests/test_lint_line_length_regression.py",
    "tests/test_portfolio_envelope_boundary_agreement.py",
    "tests/test_stream_identity_authority.py",
    "tests/test_stream_phase_governance.py",
    "tests/test_suite_shard_completeness.py",
    "tests/test_suite_shard_partition.py",
    "tests/test_suite_shard_phase45_measurement.py",
    "tests/test_suite_shard_signed_list.py",
    "tests/test_suite_shard_six_measurement.py",
    "tests/test_suite_shard_six_tools.py",
    "tests/test_v6_closing_packet.py",
    "tests/test_v61_closing_packet.py",
    "tests/test_v62_closing_packet.py",
    "tests/test_v66_ruled_reds.py",
)

# 66-07 (D66-06): the ten REBASELINED nodes run as exact node ids (their files are not TARGETED).
TARGETED_NODES = (
    "tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible",
    "tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected",
    "tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value",
    "tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest",
    "tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces",
    "tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify",
    "tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record",
    "tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim",
    "tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch",
    "tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build",
)
REGISTRY = Path(".planning/v6.6-RULED-REDS.json")
'''
OLD_OK = b'''    wanted_new = {name if "::" in name else PIN + name for name in new_names}
    ok = (
        not changed
        and not gone
        and set(new) == wanted_new
        and all(now[n] == "PASSED" for n in new)
    )
'''
NEW_OK = b'''    wanted_new = {name if "::" in name else PIN + name for name in new_names}
    fixed, ruled = _registry()
    reds = {n for n, o in now.items() if o in ("FAILED", "ERROR")}
    print(f"REGISTRY FIXED {len(fixed)} REBASELINED {len(ruled)} RUN_REDS {len(reds)}")
    ok = (
        frozenset(TARGETED_NODES) == ruled
        and set(changed) == fixed
        and all((base_nodes[n], now[n]) == ("FAILED", "PASSED") for n in changed)
        and all(base_nodes.get(n) == "FAILED" for n in ruled)
        and reds == ruled
        and not gone
        and set(new) == wanted_new
        and all(now[n] == "PASSED" for n in new)
    )
'''
OLD_MAIN = b"def main(argv: list[str]) -> int:\n"
NEW_MAIN = b'''def _registry() -> tuple[frozenset[str], frozenset[str]]:
    """66-07 (D66-01): (FIXED nodes, REBASELINED nodes) of the canonical ruled-reds record."""
    raw = REGISTRY.read_bytes()
    record = json.loads(raw.decode("utf-8"))
    canonical = (json.dumps(record, indent=2, sort_keys=True, ensure_ascii=False) + "\\n").encode("utf-8")
    assert raw == canonical and record["record_kind"] == "V66_RULED_REDS", "REGISTRY_NOT_CANONICAL"
    rows = record["rows"]
    assert len(rows) == 15 == len({r["node"] for r in rows}), "REGISTRY_NOT_15"
    fixed = frozenset(r["node"] for r in rows if r["disposition"] == "FIXED")
    ruled = frozenset(r["node"] for r in rows if r["disposition"] == "REBASELINED")
    assert len(fixed) + len(ruled) == 15, "REGISTRY_DISPOSITION"
    return fixed, ruled


def main(argv: list[str]) -> int:
'''
REPLACEMENTS = (
    (b'"""65-04 Tasks 2 and 3 (T-65-33, T-65-34): compare a TARGETED pytest run with BASE65 node by node.\n',
     b'"""66-07 (D66-06), derived from 65.1-08-compare.py: compare a TARGETED66 run with BASE65 node by node.\n'),
    (b"      COMPARE_OK only if CHANGED and GONE are empty and NEW is exactly the given names, all PASSED.\n",
     b"      COMPARE_OK only if CHANGED is exactly the ruled-reds record's FIXED nodes, each FAILED ->\n"
     b"      PASSED; every REBASELINED node is FAILED in BASE65 and the run's reds are exactly those\n"
     b"      nodes; GONE is empty; and NEW is exactly the given names, all PASSED (66-07, D66-01).\n"),
    (b"import sys\nfrom pathlib import Path\n", b"import json\nimport sys\nfrom pathlib import Path\n"),
    (OLD_NAMED, NEW_NAMED),
    (b'    base_nodes = {n: o for n, o in base["nodes"].items() if c["file_of"](n) in files}\n',
     b'    base_nodes = {\n'
     b'        n: o for n, o in base["nodes"].items() if c["file_of"](n) in files or n in TARGETED_NODES\n'
     b'    }\n'),
    (b'    outside = sorted(n for n in now if c["file_of"](n) not in files)\n',
     b'    outside = sorted(n for n in now if c["file_of"](n) not in files and n not in TARGETED_NODES)\n'),
    (OLD_OK, NEW_OK),
    (OLD_MAIN, NEW_MAIN),
)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fenced(prefix):
    lines = SUMMARY.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    heads = [i for i, x in enumerate(lines) if x.startswith(prefix)]
    assert len(heads) == 1, (prefix, len(heads))
    k = heads[0] + 1
    while not lines[k].startswith("```"):
        k += 1
    assert lines[k] == "```python", lines[k]
    j = lines.index("```", k + 1)
    return ("\n".join(lines[k + 1:j]) + "\n").encode("utf-8")


src = fenced("### 65.1-08-compare.py -- sha256 ")
print("SOURCE_SHA", sha(src))
if sha(src) != SOURCE_SHA:
    print("SOURCE_DIFFERS")
    sys.exit(1)
out = src
for old, new in REPLACEMENTS:
    n = out.count(old)
    if n != 1:
        print("REPLACE_COUNT", n, old[:60])
        sys.exit(1)
    out = out.replace(old, new, 1)
(HERE / "66-07-compare.py").write_bytes(out)
got = sha((HERE / "66-07-compare.py").read_bytes())
print("COMPARE_SHA", got)
if got != COMPARE_SHA:
    print("COMPARE_DIFFERS")
    sys.exit(1)
print("DERIVE_OK")
```

### 66-07-compare.py -- sha256 7ba00c8341b8493ac8495c2e11f76cfef48f3abf348d6d85a768e4a746ad506a

```python
"""66-07 (D66-06), derived from 65.1-08-compare.py: compare a TARGETED66 run with BASE65 node by node.

Usage (cwd = the repository root; never a bare interpreter, T-1-28):
  ./.venv/Scripts/python.exe -B 65-04-compare.py --expect35 <t1 output>
      NODES_EQUAL only if CHANGED is exactly the 35 R65-01 ids, each PASSED -> FAILED, NEW is
      exactly {FINTEST, FINLEG, FINORDER} all PASSED, and GONE is empty; then writes EV65-N.
  ./.venv/Scripts/python.exe -B 65-04-compare.py --new <name> ... <t2 output>
      COMPARE_OK only if CHANGED is exactly the ruled-reds record's FIXED nodes, each FAILED ->
      PASSED; every REBASELINED node is FAILED in BASE65 and the run's reds are exactly those
      nodes; GONE is empty; and NEW is exactly the given names, all PASSED (66-07, D66-01).

BASE65's `parse_baseline` and the run's `parse_output` are CLASS65's own, loaded by compile/exec
from `65-WREG-CLASSIFY.py.txt` (never edited). BASE65 is restricted to the nodes of the TARGETED
files (65-01 § Common). Every input has CR stripped by CLASS65's `norm`. It rules on nothing.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

PH65 = Path(".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s")
CLASS65 = PH65 / "65-WREG-CLASSIFY.py.txt"
BASE65 = PH65 / "65-WREG-BASELINE.txt"
EV65_N = PH65 / "65-CRASH-MATRIX-35.txt"

TARGETED_NAMED = (
    "tests/test_aa4_launcher_purity.py",
    "tests/test_aa4_run_record_sink.py",
    "tests/test_aa4_suite_lint.py",
    "tests/test_aa4_suite_offline.py",
    "tests/test_demo0_authority_record.py",
    "tests/test_demo1a_certification.py",
    "tests/test_demo1a_control_collectors.py",
    "tests/test_demo1a_control_evaluators.py",
    "tests/test_demo1a_profile_boundaries.py",
    "tests/test_demo1b_consumption_record.py",
    "tests/test_demo1b_contracts.py",
    "tests/test_demo3_debt_pins.py",
    "tests/test_demo3_debt_seam_and_schema.py",
    "tests/test_demo3_debt_suite_measurement.py",
    "tests/test_demo3_fixture_run_launcher.py",
    "tests/test_demo3_module_surface.py",
    "tests/test_demo3_seam_isolation.py",
    "tests/test_ems_v2_decision_reader_purity.py",
    "tests/test_ems_v2_output_regen.py",
    "tests/test_ems_v2_run_records.py",
    "tests/test_ems_v2_run_records_purity.py",
    "tests/test_governance_coverage_phase_fourteen_debt_closure.py",
    "tests/test_governance_coverage_phase_seven_security.py",
    "tests/test_lint_line_length_regression.py",
    "tests/test_portfolio_envelope_boundary_agreement.py",
    "tests/test_stream_identity_authority.py",
    "tests/test_stream_phase_governance.py",
    "tests/test_suite_shard_completeness.py",
    "tests/test_suite_shard_partition.py",
    "tests/test_suite_shard_phase45_measurement.py",
    "tests/test_suite_shard_signed_list.py",
    "tests/test_suite_shard_six_measurement.py",
    "tests/test_suite_shard_six_tools.py",
    "tests/test_v6_closing_packet.py",
    "tests/test_v61_closing_packet.py",
    "tests/test_v62_closing_packet.py",
    "tests/test_v66_ruled_reds.py",
)

# 66-07 (D66-06): the ten REBASELINED nodes run as exact node ids (their files are not TARGETED).
TARGETED_NODES = (
    "tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible",
    "tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected",
    "tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value",
    "tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest",
    "tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces",
    "tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify",
    "tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record",
    "tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim",
    "tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch",
    "tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build",
)
REGISTRY = Path(".planning/v6.6-RULED-REDS.json")

PIN = "tests/test_run_service_applicability_pin.py::"
NEW_NAMES = (
    "test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms",
    "test_the_finish_seal_applicability_stop_is_load_bearing",
    "test_the_finish_seal_stop_precedes_both_arms",
)

CM = "tests/test_run_service_crash_matrix.py::"
EXPECTED_35_IDS = (
    "test_seal_matrix_rows[46-input-terminal.json-after]",
    "test_seal_matrix_rows[47-input-0004-BLOCKED.json-before]",
    "test_seal_matrix_rows_with_the_next_invocation_tree_checked[46-input-terminal.json-after]",
    "test_seal_matrix_rows_with_the_next_invocation_tree_checked[47-input-0004-BLOCKED.json-before]",
    "test_seal_matrix_rows_with_code_classes_and_read_path_checked[46-input-terminal.json-after]",
    "test_seal_matrix_rows_with_code_classes_and_read_path_checked[47-input-0004-BLOCKED.json-before]",
    "test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[46-input-terminal.json-after]",
    "test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[47-input-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows[101-finish_blocked-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows[102-finish_blocked-0004-BLOCKED.json-after]",
    "test_extra_seal_matrix_rows_with_the_tree_checked[101-finish_blocked-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows_with_the_tree_checked[102-finish_blocked-0004-BLOCKED.json-after]",
    "test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[101-finish_blocked-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[102-finish_blocked-0004-BLOCKED.json-after]",
    "test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[101-finish_blocked-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[102-finish_blocked-0004-BLOCKED.json-after]",
    "test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[101-finish_blocked-0004-BLOCKED.json-before]",
    "test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[102-finish_blocked-0004-BLOCKED.json-after]",
    "test_every_extra_seal_write_boundary_has_two_rows",
    "test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked",
    "test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[verify_failed]",
    "test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume]",
    "test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_blocked]",
    "test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_failed]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[input]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[resume_auth]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[spent]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[race]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[finish]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[assembly_changed]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[assembly_refused]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[bound_changed]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[package_refused]",
    "test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[raised]",
    "test_the_finish_plant_fires_on_every_finish_seal_state_and_the_sited_ones_do_not",
)
EXPECTED_35 = frozenset(CM + name for name in EXPECTED_35_IDS)

HEADER = (
    "# 65-CRASH-MATRIX-35: the existing nodes the D65-02 stop changed, generated by "
    "65-04-compare.py from the C65-S1 TARGETED run against 65-WREG-BASELINE.txt (R65-01); "
    "rules on nothing"
)


def _class65() -> dict:
    namespace: dict = {"__name__": "class65", "__file__": str(CLASS65)}
    source = CLASS65.read_bytes().decode("utf-8")
    exec(compile(source, str(CLASS65), "exec"), namespace)  # noqa: S102 -- CLASS65's parsers
    return namespace


def _targeted_files() -> frozenset[str]:
    globbed = sorted(p.as_posix() for p in Path("tests").glob("test_run_service_*.py"))
    return frozenset(globbed) | frozenset(TARGETED_NAMED)


def _registry() -> tuple[frozenset[str], frozenset[str]]:
    """66-07 (D66-01): (FIXED nodes, REBASELINED nodes) of the canonical ruled-reds record."""
    raw = REGISTRY.read_bytes()
    record = json.loads(raw.decode("utf-8"))
    canonical = (json.dumps(record, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
    assert raw == canonical and record["record_kind"] == "V66_RULED_REDS", "REGISTRY_NOT_CANONICAL"
    rows = record["rows"]
    assert len(rows) == 15 == len({r["node"] for r in rows}), "REGISTRY_NOT_15"
    fixed = frozenset(r["node"] for r in rows if r["disposition"] == "FIXED")
    ruled = frozenset(r["node"] for r in rows if r["disposition"] == "REBASELINED")
    assert len(fixed) + len(ruled) == 15, "REGISTRY_DISPOSITION"
    return fixed, ruled


def main(argv: list[str]) -> int:
    expect35 = False
    new_names: list[str] = []
    paths: list[str] = []
    k = 0
    while k < len(argv):
        if argv[k] == "--expect35":
            expect35 = True
        elif argv[k] == "--new":
            k += 1
            while k < len(argv) and argv[k].startswith(("test_", "tests/")):
                new_names.append(argv[k])
                k += 1
            continue
        else:
            paths.append(argv[k])
        k += 1
    if len(paths) != 1 or (expect35 and new_names) or (not expect35 and not new_names):
        print("USAGE: --expect35 <out> | --new <name> ... <out>")
        return 2
    c = _class65()
    assert len(EXPECTED_35) == 35, len(EXPECTED_35)
    base = c["parse_baseline"](BASE65.read_bytes().decode("utf-8"))
    if base["problems"]:
        print(f"BASE65_PROBLEMS {base['problems'][:3]}")
        return 1
    files = _targeted_files()
    print(f"TARGETED_FILES {len(files)}")
    base_nodes = {
        n: o for n, o in base["nodes"].items() if c["file_of"](n) in files or n in TARGETED_NODES
    }
    run = c["parse_output"](Path(paths[0]).read_bytes().decode("utf-8"))
    print(f"RUN_SUMMARY {run['summary']}")
    if run["summary"] is None or not c["counts_agree"](run) or run["timeout"]:
        print("RUN_UNREADABLE")
        return 1
    now = run["nodes"]
    outside = sorted(n for n in now if c["file_of"](n) not in files and n not in TARGETED_NODES)
    if outside:
        print(f"RUN_NODES_OUTSIDE_TARGETED {outside[:3]}")
        return 1
    changed = sorted(n for n in now if n in base_nodes and now[n] != base_nodes[n])
    new = sorted(n for n in now if n not in base_nodes)
    gone = sorted(n for n in base_nodes if n not in now)
    print(f"BASE_NODES {len(base_nodes)} RUN_NODES {len(now)}")
    for n in changed:
        print(f"CHANGED {n} {base_nodes[n]} -> {now[n]}")
    for n in new:
        print(f"NEW {n} {now[n]}")
    for n in gone:
        print(f"GONE {n} {base_nodes[n]}")
    print(f"COUNTS CHANGED {len(changed)} NEW {len(new)} GONE {len(gone)}")
    if expect35:
        wanted_new = {PIN + name for name in NEW_NAMES}
        ok = (
            set(changed) == EXPECTED_35
            and all((base_nodes[n], now[n]) == ("PASSED", "FAILED") for n in changed)
            and set(new) == wanted_new
            and all(now[n] == "PASSED" for n in new)
            and not gone
        )
        if not ok:
            print(f"EXTRA {sorted(set(changed) - EXPECTED_35)}")
            print(f"MISSING {sorted(EXPECTED_35 - set(changed))}")
            print("NODES_DIFFER")
            return 1
        lines = [HEADER] + [f"CHANGED {n} PASSED -> FAILED" for n in sorted(changed)]
        EV65_N.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
        print(f"WROTE {EV65_N.as_posix()} {len(changed)}")
        print("NODES_EQUAL")
        return 0
    wanted_new = {name if "::" in name else PIN + name for name in new_names}
    fixed, ruled = _registry()
    reds = {n for n, o in now.items() if o in ("FAILED", "ERROR")}
    print(f"REGISTRY FIXED {len(fixed)} REBASELINED {len(ruled)} RUN_REDS {len(reds)}")
    ok = (
        frozenset(TARGETED_NODES) == ruled
        and set(changed) == fixed
        and all((base_nodes[n], now[n]) == ("FAILED", "PASSED") for n in changed)
        and all(base_nodes.get(n) == "FAILED" for n in ruled)
        and reds == ruled
        and not gone
        and set(new) == wanted_new
        and all(now[n] == "PASSED" for n in new)
    )
    if not ok:
        print("COMPARE_DIFFERS")
        return 1
    print("COMPARE_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 66-07-expect.py -- sha256 ced919ea22b1b3a9ec1d2bd1566f5f247f3d378aeb794a339de2179dcb762345

```python
"""66-07 expectation check (D66-06: the expected changes are pre-registered). Modes:
  check <cmp file> <run file>   the compare output equals this PLAN's `compare-output` block line
      for line (the RUN_SUMMARY line by its pre-registered form only), and the run's FAILED lines
      are exactly the ten REBASELINED nodes of the ruled-reds record, with no ERROR line.
Prints one EXPECT_DIFF line per difference, then EXPECT_OK last only if there is none."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-07-PLAN.md"
REGISTRY = ROOT / ".planning/v6.6-RULED-REDS.json"
SUMMARY_RE = re.compile(r"^RUN_SUMMARY 10 failed, 2335 passed(?:, \d+ warnings?)? in [0-9.]+s \(\d+:\d\d:\d\d\)$")


def exact(name):
    lines = PLAN.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count("#### EXACT " + name) == 1, name
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


def read_lines(path):
    lines = Path(path).read_bytes().decode("utf-8").replace("\r", "").split("\n")
    while lines and lines[-1] == "":
        lines.pop()
    return lines


argv = sys.argv[1:]
if len(argv) != 3 or argv[0] != "check":
    print("USAGE: check <cmp file> <run file>")
    sys.exit(2)
diffs = []
want = exact("compare-output").rstrip("\n").split("\n")
got = read_lines(argv[1])
for k in range(max(len(got), len(want))):
    a = got[k] if k < len(got) else "<none>"
    b = want[k] if k < len(want) else "<none>"
    if b.startswith("RUN_SUMMARY "):
        if not SUMMARY_RE.match(a):
            diffs.append(f"{k} {a!r} is not the pre-registered RUN_SUMMARY form")
    elif a != b:
        diffs.append(f"{k} {a!r} expected {b!r}")
record = json.loads(REGISTRY.read_bytes().decode("utf-8"))
ruled = sorted(r["node"] for r in record["rows"] if r["disposition"] == "REBASELINED")
run = read_lines(argv[2])
failed = sorted(x[len("FAILED "):].split(" - ")[0] for x in run if x.startswith("FAILED "))
if failed != ruled:
    diffs.append(f"FAILED set {failed!r} is not the ten REBASELINED nodes")
if any(x.startswith("ERROR ") for x in run):
    diffs.append("the run holds an ERROR line")
for d in diffs:
    print("EXPECT_DIFF", d)
if diffs:
    sys.exit(1)
print("EXPECT_OK")
```
