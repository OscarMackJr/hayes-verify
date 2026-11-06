# Phase 50 -- the fix-or-keep question packet (D50-03, R50-06, HXF-02)

Status: prepared by an agent (the plan 50-02 Task 1 executor). This packet rules on nothing and
records no answer. It holds the exact questions the orchestrator asks the developer at plan 50-02
Task 2, with its own `AskUserQuestion`, pasted unchanged. Any option labelled "(Recommended)" is
the agent's recommendation, with its basis stated under the question; it is not a ruling, and
selecting it is the developer's act. A question with no "(Recommended)" option carries no
recommendation. The standing instruction "keep going unattended" rules none of these questions,
and `workflow.auto_advance` does not apply (S16). The record is written only by
`50-CHECKPOINT-XF-CHECK.py.txt --render`, which reads the `- Header:`, `- Cluster:`,
`- Question:` and `- Option` lines below; the other lines are notes for the reader.

Each cluster question quotes, for each of its ids, the diagnosis's cause verbatim
(`50-XF-DIAGNOSIS.md`, committed at `3f3fccc7d0`), from the bullet's start up to the words "Prior
record", with the source's line breaks joined by one space and the leading `**Cause:**` marker
dropped. The cited line range is the range that text occupies.

Call plan (`50-02-PLAN.md` § Pre-registered ground truth): call 1 asks the four questions of
`## Call 1`. Call 2 asks the provenance question and, only if call 1 selected any cluster's fix
option, the R50-06 question. Call 3 is made only when call 2's provenance answer is the first
selected fix option, and asks the R50-06 question alone. A typed "Other" answer counts as neither
fix nor keep, is re-asked in the re-plan, and does not by itself trigger the R50-06 question.

Quoted rulings (verbatim): D50-03, `50-CONTEXT.md:72`: "Checkpoint after diagnosis
(Recommended)". D50-04, `50-CONTEXT.md:82`: "New live constant (Recommended)". R50-06,
`50-RULINGS-PLAN.md:76`: "Rule at the checkpoint (Recommended)".

## Call 1

### XF cert

- Header: XF cert
- Cluster: DEMO-1A certification
- Question: Fix or keep: the DEMO-1A certification cluster, 3 of the 13 expected failures (50-XF-DIAGNOSIS.md:272, shared cause `evidence/` now exists). Causes, quoted verbatim from the diagnosis: #1 tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest (50-XF-DIAGNOSIS.md:85-88): "the assertion `assert not (REPO_ROOT / path).exists(), path` at `tests/test_demo1a_certification_gate_record.py:1549` fails for `evidence/demo1a_runs` (`AssertionError: evidence/demo1a_runs`, `assert not True`). The certification measurement lists that path as removed after the replay; the authorized DEMO-1B run created it afterwards." #2 tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces (50-XF-DIAGNOSIS.md:101-103): "every replay assertion before it passed; the last assertion, `assert (REPO_ROOT / "evidence").exists() is False` at `tests/test_demo1a_certification_replay.py:315`, fails (`assert True is False`)." #3 tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify (50-XF-DIAGNOSIS.md:114-116): "the shadowed-import assertions at `:443-447` passed; the last assertion, `assert (REPO_ROOT / "evidence").exists() is False` at `tests/test_demo1a_certification_replay.py:448`, fails (`assert True is False`)." Measured (50-XF-DIAGNOSIS.md:92-93): `evidence/demo1a_runs` exists and holds one entry, `demo1b-riskmvp-42aa362c7698`. The diagnosis's note C1 (50-XF-DIAGNOSIS.md:278-282, an agent reading, not a ruling) places every fix path outside Phase 50's permitted paths or under CLAUDE.md § Scope amendment. Fix these three, or keep them as expected failures?
- Option 1 (keep) label: Keep as expected (Recommended)
- Option 1 (keep) description: #1-#3 stay expected failures and take their place in the new D50-04 constant, citing this ruling. No code, count or assertion changes for them.
- Option 2 (fix) label: Fix in the re-plan
- Option 2 (fix) description: The re-plan writes an HXF fix plan for #1-#3. The diagnosis names the paths a fix would change (C1): the absence assertions in tests/test_demo1a_certification_gate_record.py and tests/test_demo1a_certification_replay.py (certification-digested; re-certification), or evidence/demo1a_runs. The fix plan's exact code, count and assertion changes come back to you for ruling (Q8); this answer authorizes none of them. It also brings the R50-06 question.
- Recommendation basis (agent, not a ruling): `evidence/` is always forbidden in Phase 50 and is bounded by CLAUDE.md § Scope amendment ("No ... evidence promotion or target mutation"); the test-side fix edits certification-digested tests, which `31-RED-OBSERVATIONS.md:1402` option 3 calls re-certification. Neither is reachable inside v6.1's fixture-only scope without a further ruling.

### XF reflog

- Header: XF reflog
- Cluster: reflog
- Question: Fix or keep: the reflog cluster, 4 of the 13 expected failures (50-XF-DIAGNOSIS.md:273, shared cause: the origin/main reflog is 0 bytes). Causes, quoted verbatim from the diagnosis: #4 tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch (50-XF-DIAGNOSIS.md:127-129): "the ref-value assertion at `tests/test_demo1a_readonly_proof.py:489` passes; the `assert newest is not None` at `tests/test_demo1a_readonly_proof.py:491` fails (`assert None is not None`), because the `origin/main` reflog has no entry." #5 tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim (50-XF-DIAGNOSIS.md:142-144): "`assert live_proof["all_layers_hold"] is True` at `tests/test_demo1a_readonly_proof.py:524` fails (`assert False is True`): the `REF` layer does not hold once its newest reflog entry is absent (#4)." #6 tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record (50-XF-DIAGNOSIS.md:154-156): "the test reads the last line of the `origin/main` reflog; the file is empty, so the identity segment is empty and the assertion at `tests/test_demo1a_readonly_proof.py:1151` fails ("the reflog line carries no identity segment, so this sweep has nothing to do")." #7 tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build (50-XF-DIAGNOSIS.md:166-169): "`assert fresh_path.read_bytes() == m.RECORD_PATH.read_bytes()` at `tests/test_demo1a_reconciliation.py:750` fails, "At index 4381 diff: b'f' != b't'". The committed record's `REF` layer reads `"holds": true` and the fresh build computes `false`, because of the empty reflog (#4)." Measured (50-XF-DIAGNOSIS.md:131-134): `.git/logs/refs/remotes/origin/main` is 0 bytes, and `git rev-parse refs/remotes/origin/main` equals `ORIGIN_MAIN_COMMIT`. The diagnosis's note C2 (50-XF-DIAGNOSIS.md:283-287, an agent reading, not a ruling) places every fix path outside Phase 50's permitted paths. Fix these four, or keep them as expected failures?
- Option 1 (keep) label: Keep as expected (Recommended)
- Option 1 (keep) description: #4-#7 stay expected failures and take their place in the new D50-04 constant, citing this ruling. No code, count or assertion changes for them.
- Option 2 (fix) label: Fix in the re-plan
- Option 2 (fix) description: The re-plan writes an HXF fix plan for #4-#7. The diagnosis names the paths a fix would change (C2): the reflog itself (DI-28-SUITE-01: it cannot be recreated without fabrication), or the assertions in tests/test_demo1a_readonly_proof.py, or a supersession record plus a rebuilt docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json. The fix plan's exact code, count and assertion changes come back to you for ruling (Q8); this answer authorizes none of them. It also brings the R50-06 question.
- Recommendation basis (agent, not a ruling): DI-28-SUITE-01 (phase 28 `deferred-items.md:146`, cited at `50-XF-DIAGNOSIS.md:284`) records that the reflog cannot be recreated without fabrication; the remaining fix paths rewrite a read-only proof's assertions or rebuild a committed DEMO-1A record, which v6.1's carried-debt scope does not name.

### XF fence

- Header: XF fence
- Cluster: fence-mask
- Question: Fix or keep: the fence-mask cluster, 2 of the 13 expected failures (50-XF-DIAGNOSIS.md:274, shared cause: fenced headings at 14-14-SUMMARY.md:118 and :124). Causes, quoted verbatim from the diagnosis: #8 tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries (50-XF-DIAGNOSIS.md:182-186): "`assert offenders == []` at `tests/test_governance_coverage_phase_fourteen_checkpoint.py:1589` fails with `["14-14-SUMMARY.md :: 118 :: '## Task 3 -- ... Status'", "14-14-SUMMARY.md :: 124 :: '## Task 5 -- ... Status'"]`. The two lines are example text inside a fence in the committed `14-14-SUMMARY.md`, which the real `_fenced_line_mask` masks." #9 tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module (50-XF-DIAGNOSIS.md:199-202): "the unmutated-baseline assertion at `tests/test_governance_gate_mutation_kills.py:855` fails because the baseline of module `test_governance_coverage_phase_fourteen_checkpoint` is not green; the one failing test named in its message is #8, with #8's two offenders." Measured (50-XF-DIAGNOSIS.md:188-191): 14-14-SUMMARY.md:115 opens a four-backtick fence, :117 and :121 open three-backtick fences, and :123 is an 8-space-indented inner closer. The diagnosis's note C3 (50-XF-DIAGNOSIS.md:288-291, an agent reading, not a ruling) places the fix paths outside Phase 50's permitted paths. Fix these two, or keep them as expected failures?
- Option 1 (keep) label: Keep as expected
- Option 1 (keep) description: #8 and #9 stay expected failures and take their place in the new D50-04 constant, citing this ruling. No code, count or assertion changes for them.
- Option 2 (fix) label: Fix in the re-plan
- Option 2 (fix) description: The re-plan writes an HXF fix plan for #8 and #9. The diagnosis names the paths a fix would change (C3): .planning/phases/14-v1-0-debt-triage/14-14-SUMMARY.md (a completed phase's file), or the mask or check in tests/test_governance_coverage_phase_fourteen_checkpoint.py. The fix plan's exact code, count and assertion changes come back to you for ruling (Q8); this answer authorizes none of them. It also brings the R50-06 question.
- Recommendation basis (agent, not a ruling): none offered. Both fix paths are repository files that a re-plan could name in its permitted paths; nothing measured here makes one answer safer than the other.

### XF S13

- Header: XF S13
- Cluster: S13 timeouts
- Question: Fix or keep: the S13 timeouts cluster, 2 of the 13 expected failures (50-XF-DIAGNOSIS.md:275, shared cause: the build exceeds the 180 s timeout). Causes, quoted verbatim from the diagnosis: #10 tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected (50-XF-DIAGNOSIS.md:212-215): "no assertion ran. `_build_pair` (`tests/test_demo0_terminal_determinism.py:186`) calls `subprocess.run` at `tests/test_demo0_terminal_determinism.py:83` with `timeout=_SUMMARY_BUILD_TIMEOUT` (`:89`, `:33`, value 180), and the `hayes_verify.demo0_summary --output` build raised `subprocess.TimeoutExpired` ("timed out after 180 seconds")." #11 tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist (50-XF-DIAGNOSIS.md:226-228): "no assertion ran. `_build_pair` (`tests/test_demo0_terminal_determinism.py:146`) raised `subprocess.TimeoutExpired` at `tests/test_demo0_terminal_determinism.py:83` on the first (seed 0) build, as in #10." Measured timed build (50-01, 50-XF-DIAGNOSIS.md:65-67): 333.37 s with return code 0, against the 180 s bound `_SUMMARY_BUILD_TIMEOUT` (tests/test_demo0_terminal_determinism.py:33), a margin of 180 - 333.37 = -153.37 s; the prior range was 178.6 to 190.6 s (50-XF-DIAGNOSIS.md:68-69), and the diagnosis claims no cause for 333.37 s. An expected id that passes is reported by union_problems as `absent` (scripts/suite_shard_tools.py:409-413; 50-XF-DIAGNOSIS.md:74-76), so if this pair is kept and a later build finishes under 180 s, union-check reports a problem by timing alone. The diagnosis's note C4 (50-XF-DIAGNOSIS.md:292-294, an agent reading, not a ruling) places the fix paths outside Phase 50's permitted paths. Fix these two, or keep them as expected failures?
- Option 1 (keep) label: Keep as expected
- Option 1 (keep) description: #10 and #11 stay expected failures and take their place in the new D50-04 constant, citing this ruling. No code, count or assertion changes for them. A run in which either passes reports it `absent`.
- Option 2 (fix) label: Fix in the re-plan
- Option 2 (fix) description: The re-plan writes an HXF fix plan for #10 and #11. The diagnosis names the paths a fix would change (C4): the timeout constant at tests/test_demo0_terminal_determinism.py:33, or the build cost in src/hayes_verify/demo0_summary.py. The fix plan's exact code, count and assertion changes come back to you for ruling (Q8); this answer authorizes none of them. It also brings the R50-06 question.
- Recommendation basis (agent, not a ruling): none offered. Keeping carries the timing-alone `absent` risk stated in the question; fixing needs a timeout or build-cost change that 333.37 s, measured once and without a claimed cause, does not size on its own.

## Call 2

### XF prov

- Header: XF prov
- Cluster: provenance
- Question: Fix or keep: the provenance cluster, 2 of the 13 expected failures (50-XF-DIAGNOSIS.md:276, shared cause: the DEMO-0 summary vs the live EMS identity). Causes, quoted verbatim from the diagnosis: #12 tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected (50-XF-DIAGNOSIS.md:238-242): "the first assertion, `assert _provenance_mismatches(committed) == []` at `tests/test_demo0_summary.py:409`, fails with a 2-item list, first item `'ems_commit'`, last ending `IES_MODIFIED'` (`EXTERNAL_REPOSITORIES_MODIFIED`), so the planted stale-value control after it does not run. `_provenance_mismatches` (`tests/test_demo0_summary.py:373-379`) compares the committed summary with the live sibling EMS checkout (`tests/test_demo0_summary.py:41`)." #13 tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value (50-XF-DIAGNOSIS.md:258-259): "`assert _provenance_mismatches(_committed_summary()) == []` at `tests/test_demo0_summary.py:404` fails with the same 2-item list as #12 (`'ems_commit'` first)." Measured (50-XF-DIAGNOSIS.md:245-249): the committed generated/demo/demo_0_summary.json records EMS commit 62a8955dc28d9458cd1167fad314926e057c31fc and 116 dirty paths; EMS record #1 printed HEAD 953901077f2a04fb3c7e335dfce392ca89950d3e on the same branch and 118 porcelain lines. The diagnosis's note C5 (50-XF-DIAGNOSIS.md:295-297, an agent reading, not a ruling) places every fix path outside Phase 50's permitted paths. Fix these two, or keep them as expected failures?
- Option 1 (keep) label: Keep as expected (Recommended)
- Option 1 (keep) description: #12 and #13 stay expected failures and take their place in the new D50-04 constant, citing this ruling. No code, count or assertion changes for them.
- Option 2 (fix) label: Fix in the re-plan
- Option 2 (fix) description: The re-plan writes an HXF fix plan for #12 and #13. The diagnosis names the paths a fix would change (C5): the sibling EMS tree, or a regenerated generated/demo/demo_0_summary.json, or tests/test_demo0_summary.py. The fix plan's exact code, count and assertion changes come back to you for ruling (Q8); this answer authorizes none of them. It also brings the R50-06 question.
- Recommendation basis (agent, not a ruling): the sibling EMS tree and `generated/` are always forbidden in Phase 50, and the failure tracks the live EMS checkout, whose HEAD has moved since Phase 40 (`50-XF-DIAGNOSIS.md:306-308`), so a fix that regenerates the summary would go stale again when EMS moves.

## R50-06 question (asked only if a cluster is ruled fixed)

### XF list

- Header: XF list
- Question: R50-06, asked because a cluster's fix option was selected. Your ruling R50-06 (50-RULINGS-PLAN.md:76) reads, verbatim: "Rule at the checkpoint (Recommended)", and its option text (50-RULINGS-PLAN.md:73) reads, verbatim: "The 50-02 fix-or-keep checkpoint also asks, only if any id is ruled fixed, how the six_tools plants and the :811-813 re-check follow. It quotes the measured set of affected tests. If all 13 are kept, the new constant equals EXPECTED_FAILED_IDS in order, and nothing moves." Measured (this packet's § Measurement): a scratch pytest plugin rebound, in memory only, union_problems' default and EXPECTED_FAILED_IDS in the tool functions' own globals (so scripts/suite_shard_tools.py:387, :521 and :811-813 all read the candidate list), with nothing on disk changed, and ran tests/test_suite_shard_six_tools.py seven times. Baseline, nothing dropped: "26 passed in 13.15s". Drop DEMO-1A certification: "12 failed, 14 passed in 8.13s". Drop reflog: "12 failed, 14 passed in 9.03s". Drop fence-mask: "12 failed, 14 passed in 8.16s". Drop S13 timeouts: "12 failed, 14 passed in 9.77s". Drop provenance: "12 failed, 14 passed in 14.97s". Drop all five: "12 failed, 14 passed in 12.97s". Every drop run failed the same 12 tests of tests/test_suite_shard_six_tools.py, whichever cluster was dropped: test_a_skipped_id_is_collected_in_its_shard_and_partitioned, test_measure_record_phase_flag_defaults_to_40, test_the_demo0_provenance_ids_rule_is_load_bearing, test_the_measure_record_command_builds_a_canonical_record_from_the_outputs, test_the_measure_record_command_refuses_a_bad_date_commit_order_or_pass_number, test_the_measure_record_command_refuses_a_bad_union_and_holds_the_manifest_at_the_ceiling, test_the_measure_record_command_refuses_a_prior_record_forged_in_one_limb, test_the_measure_record_command_refuses_a_prior_record_that_does_not_recheck, test_the_measure_record_command_refuses_shard_counts_that_miss_the_collect_only_count, test_the_union_check_command_prints_problems_and_exits_one, test_union_check_and_measure_record_read_a_non_utf8_byte_in_a_traceback_line, and test_union_check_refuses_a_skipped_id_outside_the_known_set. No failure fell outside that file and no run reported an error. How should the six_tools plants and the :811-813 re-check follow the new constant?
- Option 1 (list) label: Re-point to the historical 13 (Recommended)
- Option 1 (list) description: The six_tools tests that build plants from the tool's defaults pass the historical EXPECTED_FAILED_IDS explicitly, so the 12 measured tests keep their figures; :811-813 keeps reading the historical list for the committed records. Drafted from R50-06's offered text "Pre-authorize now" (50-RULINGS-PLAN.md:74). The re-plan names each re-point and returns the exact code, count and assertion changes for ruling (Q8).
- Option 2 (list) label: Re-plant to the new constant
- Option 2 (list) description: The six_tools plants and their counts (for example "failed 13") follow the new D50-04 constant; :811-813 keeps reading the historical list for the committed records. The re-plan returns the exact code, count and assertion changes for the 12 measured tests for ruling (Q8).
- Option 3 (list) label: Decide in the re-plan
- Option 3 (list) description: Nothing is chosen now. The re-plan drafts the changes for the 12 measured tests and :811-813 and brings them back as their own question before any fix plan touches the tool's defaults.
- Recommendation basis (agent, not a ruling): the 12 tests exercise the tool's union-check and measure-record machinery over planted inputs, not the live expected list, and the committed records already hold the 13 (`:811-813`); re-pointing them keeps their asserted figures, whereas re-planting changes counts such as "failed 13" in each of them.

## Measurement

R50-06 measurement for plan 50-02 Task 1. `P0` = `bb3f40f161`; `N0` = 268. `$SP` is the
executor's session scratchpad, outside the repository. Before each launch,
`ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0`. Each run was a background run; the six
drop runs were launched one after another inside one background command, each preceded by the
process-count check. Pass or fail is read from each output file's final summary line.

Commands (`<keys>` is empty for the baseline, one cluster key for a single-cluster drop, and
`cert,reflog,fence,s13,prov` for all five):

```
P50_DROP=<keys> PYTHONPATH="$SP\50-02" ./.venv/Scripts/python.exe -m pytest -q -rA \
    -p tests.aa4_suite_netblock -p p50_02_default_probe \
    tests/test_suite_shard_six_tools.py > "$SP\50-02\r50-02-drop-<name>.txt" 2>&1
```

| Run (`<name>`) | `P50_DROP` | Candidate length | Final summary line |
|---|---|---|---|
| baseline | (empty) | 13 | `26 passed in 13.15s` |
| cert | `cert` | 10 | `12 failed, 14 passed in 8.13s` |
| reflog | `reflog` | 9 | `12 failed, 14 passed in 9.03s` |
| fence | `fence` | 11 | `12 failed, 14 passed in 8.16s` |
| s13 | `s13` | 11 | `12 failed, 14 passed in 9.77s` |
| prov | `prov` | 11 | `12 failed, 14 passed in 14.97s` |
| all | `cert,reflog,fence,s13,prov` | 0 | `12 failed, 14 passed in 12.97s` |

FAILED lists. Baseline: none. Each of the six drop runs: the same 12 nodes, sorted (the sorted
lists of the six files have one sha256, `c92345df405f6037...`):

```
tests/test_suite_shard_six_tools.py::test_a_skipped_id_is_collected_in_its_shard_and_partitioned
tests/test_suite_shard_six_tools.py::test_measure_record_phase_flag_defaults_to_40
tests/test_suite_shard_six_tools.py::test_the_demo0_provenance_ids_rule_is_load_bearing
tests/test_suite_shard_six_tools.py::test_the_measure_record_command_builds_a_canonical_record_from_the_outputs
tests/test_suite_shard_six_tools.py::test_the_measure_record_command_refuses_a_bad_date_commit_order_or_pass_number
tests/test_suite_shard_six_tools.py::test_the_measure_record_command_refuses_a_bad_union_and_holds_the_manifest_at_the_ceiling
tests/test_suite_shard_six_tools.py::test_the_measure_record_command_refuses_a_prior_record_forged_in_one_limb
tests/test_suite_shard_six_tools.py::test_the_measure_record_command_refuses_a_prior_record_that_does_not_recheck
tests/test_suite_shard_six_tools.py::test_the_measure_record_command_refuses_shard_counts_that_miss_the_collect_only_count
tests/test_suite_shard_six_tools.py::test_the_union_check_command_prints_problems_and_exits_one
tests/test_suite_shard_six_tools.py::test_union_check_and_measure_record_read_a_non_utf8_byte_in_a_traceback_line
tests/test_suite_shard_six_tools.py::test_union_check_refuses_a_skipped_id_outside_the_known_set
```

No `ERROR` line appears in any of the seven files. Every FAILED node is in
`tests/test_suite_shard_six_tools.py`.

Disclosure. Each run's probe line reads `patched=2`: the tool file is loaded by `runpy.run_path`
twice in the session, once at `tests/test_suite_shard_six_tools.py:41` and once more; the second
load is attributed, as an agent reading, to `tests/test_demo3_debt_suite_measurement.py`
(`TOOLS_PATH`, `:42`), which the test module imports. Both loads were rebound to the same
candidate. Research read "at least 12 of 26" affected from code (`50-RESEARCH.md:426-441`); the
measured set is 12 in every drop run, recorded as found.

The plugin, `$SP\50-02\p50_02_default_probe.py`, in full:

```python
"""Plan 50-02 Task 1 (A): the R50-06 measurement plugin. In memory only; writes nothing.

Loaded by `-p p50_02_default_probe` with PYTHONPATH set to this directory for one command.
At pytest_configure it wraps runpy.run_path. When the wrapped call returns the globals of
scripts/suite_shard_tools.py, it computes the candidate tuple: EXPECTED_FAILED_IDS minus the
ids of the clusters named in P50_DROP (comma-separated cluster keys). It sets, in memory only,
union_problems.__defaults__ to (candidate,) and EXPECTED_FAILED_IDS in the tool functions' own
__globals__ to the candidate. The returned copy, read by the test module as
TOOLS["EXPECTED_FAILED_IDS"], keeps the historical 13.
"""

from __future__ import annotations

import os
import runpy

# Cluster-to-id map, copied as literals from 50-XF-DIAGNOSIS.md section Clusters (#1-#13).
CLUSTERS = {
    "cert": (
        "tests/test_demo1a_certification_gate_record.py::"
        "test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest",
        "tests/test_demo1a_certification_replay.py::"
        "test_each_golden_replays_through_the_entry_point_and_reproduces",
        "tests/test_demo1a_certification_replay.py::"
        "test_main_exits_non_zero_under_a_shadowed_hayes_verify",
    ),
    "reflog": (
        "tests/test_demo1a_readonly_proof.py::"
        "test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch",
        "tests/test_demo1a_readonly_proof.py::"
        "test_the_layers_hold_together_and_cover_what_they_claim",
        "tests/test_demo1a_readonly_proof.py::"
        "test_no_reflog_identity_enters_the_record",
        "tests/test_demo1a_reconciliation.py::"
        "test_the_committed_record_equals_a_fresh_build",
    ),
    "fence": (
        "tests/test_governance_coverage_phase_fourteen_checkpoint.py::"
        "test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries",
        "tests/test_governance_gate_mutation_kills.py::"
        "test_the_mutation_harness_is_not_vacuous_and_restores_every_module",
    ),
    "s13": (
        "tests/test_demo0_terminal_determinism.py::"
        "test_a_non_volatile_or_sibling_difference_between_builds_is_detected",
        "tests/test_demo0_terminal_determinism.py::"
        "test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist",
    ),
    "prov": (
        "tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected",
        "tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value",
    ),
}
TOOL_SUFFIX = "suite_shard_tools.py"
_STATE = {"patched": 0, "candidate_len": None}


def _candidate(expected):
    names = [n.strip() for n in os.environ.get("P50_DROP", "").split(",") if n.strip()]
    dropped = set()
    for name in names:
        if name not in CLUSTERS:
            raise RuntimeError(f"P50_DROP names an unknown cluster: {name}")
        dropped.update(CLUSTERS[name])
    missing = dropped - set(expected)
    if missing:
        raise RuntimeError(f"cluster ids not in EXPECTED_FAILED_IDS: {sorted(missing)}")
    return tuple(node for node in expected if node not in dropped)


def pytest_configure(config):
    original = runpy.run_path

    def wrapped(path_name, *args, **kwargs):
        result = original(path_name, *args, **kwargs)
        if str(path_name).replace("\\", "/").endswith("scripts/" + TOOL_SUFFIX):
            expected = result["EXPECTED_FAILED_IDS"]
            if len(expected) != 13:
                raise RuntimeError(f"tool EXPECTED_FAILED_IDS has {len(expected)} ids")
            candidate = _candidate(expected)
            union = result["union_problems"]
            union.__defaults__ = (candidate,)
            seen = set()
            for value in result.values():
                g = getattr(value, "__globals__", None)
                if g is not None and id(g) not in seen and "EXPECTED_FAILED_IDS" in g:
                    if g.get("__file__", "").replace("\\", "/").endswith(TOOL_SUFFIX):
                        seen.add(id(g))
                        g["EXPECTED_FAILED_IDS"] = candidate
            if not seen:
                raise RuntimeError("no tool function globals found to rebind")
            if result["EXPECTED_FAILED_IDS"] is not expected:
                raise RuntimeError("the returned copy was changed")
            _STATE["patched"] += 1
            _STATE["candidate_len"] = len(candidate)
        return result

    runpy.run_path = wrapped
    config._p50_02_original_run_path = original


def pytest_terminal_summary(terminalreporter):
    drop = os.environ.get("P50_DROP", "")
    terminalreporter.write_line(
        f"P50-02 PROBE drop={drop!r} patched={_STATE['patched']} "
        f"candidate_len={_STATE['candidate_len']}"
    )


def pytest_unconfigure(config):
    original = getattr(config, "_p50_02_original_run_path", None)
    if original is not None:
        runpy.run_path = original
```
