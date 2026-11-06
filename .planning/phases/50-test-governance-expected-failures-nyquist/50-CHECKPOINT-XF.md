# Phase 50 -- the fix-or-keep checkpoint record (D50-03, R50-06, HXF-02)

Status: PERFORMED

Rendered by `50-CHECKPOINT-XF-CHECK.py.txt --render` from the orchestrator's own
AskUserQuestion result, copied into an answers file. Questions and options are the
packet's (`50-CHECKPOINT-XF-PACKET.md`), byte for byte. A selected label or typed text is
given as a JSON string literal of the returned text. A "(Recommended)" label was the
agent's recommendation; selecting it is the developer's ruling. An unanswered question
reads `Not ruled.` and is closed by nothing.

## Cluster DEMO-1A certification

- Header: XF cert
- Call: 1
- Asked on: 2026-11-06
- Question as asked: Fix or keep: the DEMO-1A certification cluster, 3 of the 13 expected failures (50-XF-DIAGNOSIS.md:272, shared cause `evidence/` now exists). Causes, quoted verbatim from the diagnosis: #1 tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest (50-XF-DIAGNOSIS.md:85-88): "the assertion `assert not (REPO_ROOT / path).exists(), path` at `tests/test_demo1a_certification_gate_record.py:1549` fails for `evidence/demo1a_runs` (`AssertionError: evidence/demo1a_runs`, `assert not True`). The certification measurement lists that path as removed after the replay; the authorized DEMO-1B run created it afterwards." #2 tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces (50-XF-DIAGNOSIS.md:101-103): "every replay assertion before it passed; the last assertion, `assert (REPO_ROOT / "evidence").exists() is False` at `tests/test_demo1a_certification_replay.py:315`, fails (`assert True is False`)." #3 tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify (50-XF-DIAGNOSIS.md:114-116): "the shadowed-import assertions at `:443-447` passed; the last assertion, `assert (REPO_ROOT / "evidence").exists() is False` at `tests/test_demo1a_certification_replay.py:448`, fails (`assert True is False`)." Measured (50-XF-DIAGNOSIS.md:92-93): `evidence/demo1a_runs` exists and holds one entry, `demo1b-riskmvp-42aa362c7698`. The diagnosis's note C1 (50-XF-DIAGNOSIS.md:278-282, an agent reading, not a ruling) places every fix path outside Phase 50's permitted paths or under CLAUDE.md § Scope amendment. Fix these three, or keep them as expected failures?

Options offered, in order:

- Option 1 label: Keep as expected (Recommended)
- Option 1 description: #1-#3 stay expected failures and take their place in the new D50-04 constant, citing this ruling. No code, count or assertion changes for them.
- Option 2 label: Fix in the re-plan
- Option 2 description: The re-plan writes an HXF fix plan for #1-#3. The diagnosis names the paths a fix would change (C1): the absence assertions in tests/test_demo1a_certification_gate_record.py and tests/test_demo1a_certification_replay.py (certification-digested; re-certification), or evidence/demo1a_runs. The fix plan's exact code, count and assertion changes come back to you for ruling (Q8); this answer authorizes none of them. It also brings the R50-06 question.

Option selected (verbatim): "Keep as expected (Recommended)"

## Cluster reflog

- Header: XF reflog
- Call: 1
- Asked on: 2026-11-06
- Question as asked: Fix or keep: the reflog cluster, 4 of the 13 expected failures (50-XF-DIAGNOSIS.md:273, shared cause: the origin/main reflog is 0 bytes). Causes, quoted verbatim from the diagnosis: #4 tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch (50-XF-DIAGNOSIS.md:127-129): "the ref-value assertion at `tests/test_demo1a_readonly_proof.py:489` passes; the `assert newest is not None` at `tests/test_demo1a_readonly_proof.py:491` fails (`assert None is not None`), because the `origin/main` reflog has no entry." #5 tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim (50-XF-DIAGNOSIS.md:142-144): "`assert live_proof["all_layers_hold"] is True` at `tests/test_demo1a_readonly_proof.py:524` fails (`assert False is True`): the `REF` layer does not hold once its newest reflog entry is absent (#4)." #6 tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record (50-XF-DIAGNOSIS.md:154-156): "the test reads the last line of the `origin/main` reflog; the file is empty, so the identity segment is empty and the assertion at `tests/test_demo1a_readonly_proof.py:1151` fails ("the reflog line carries no identity segment, so this sweep has nothing to do")." #7 tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build (50-XF-DIAGNOSIS.md:166-169): "`assert fresh_path.read_bytes() == m.RECORD_PATH.read_bytes()` at `tests/test_demo1a_reconciliation.py:750` fails, "At index 4381 diff: b'f' != b't'". The committed record's `REF` layer reads `"holds": true` and the fresh build computes `false`, because of the empty reflog (#4)." Measured (50-XF-DIAGNOSIS.md:131-134): `.git/logs/refs/remotes/origin/main` is 0 bytes, and `git rev-parse refs/remotes/origin/main` equals `ORIGIN_MAIN_COMMIT`. The diagnosis's note C2 (50-XF-DIAGNOSIS.md:283-287, an agent reading, not a ruling) places every fix path outside Phase 50's permitted paths. Fix these four, or keep them as expected failures?

Options offered, in order:

- Option 1 label: Keep as expected (Recommended)
- Option 1 description: #4-#7 stay expected failures and take their place in the new D50-04 constant, citing this ruling. No code, count or assertion changes for them.
- Option 2 label: Fix in the re-plan
- Option 2 description: The re-plan writes an HXF fix plan for #4-#7. The diagnosis names the paths a fix would change (C2): the reflog itself (DI-28-SUITE-01: it cannot be recreated without fabrication), or the assertions in tests/test_demo1a_readonly_proof.py, or a supersession record plus a rebuilt docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json. The fix plan's exact code, count and assertion changes come back to you for ruling (Q8); this answer authorizes none of them. It also brings the R50-06 question.

Option selected (verbatim): "Keep as expected (Recommended)"

## Cluster fence-mask

- Header: XF fence
- Call: 1
- Asked on: 2026-11-06
- Question as asked: Fix or keep: the fence-mask cluster, 2 of the 13 expected failures (50-XF-DIAGNOSIS.md:274, shared cause: fenced headings at 14-14-SUMMARY.md:118 and :124). Causes, quoted verbatim from the diagnosis: #8 tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries (50-XF-DIAGNOSIS.md:182-186): "`assert offenders == []` at `tests/test_governance_coverage_phase_fourteen_checkpoint.py:1589` fails with `["14-14-SUMMARY.md :: 118 :: '## Task 3 -- ... Status'", "14-14-SUMMARY.md :: 124 :: '## Task 5 -- ... Status'"]`. The two lines are example text inside a fence in the committed `14-14-SUMMARY.md`, which the real `_fenced_line_mask` masks." #9 tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module (50-XF-DIAGNOSIS.md:199-202): "the unmutated-baseline assertion at `tests/test_governance_gate_mutation_kills.py:855` fails because the baseline of module `test_governance_coverage_phase_fourteen_checkpoint` is not green; the one failing test named in its message is #8, with #8's two offenders." Measured (50-XF-DIAGNOSIS.md:188-191): 14-14-SUMMARY.md:115 opens a four-backtick fence, :117 and :121 open three-backtick fences, and :123 is an 8-space-indented inner closer. The diagnosis's note C3 (50-XF-DIAGNOSIS.md:288-291, an agent reading, not a ruling) places the fix paths outside Phase 50's permitted paths. Fix these two, or keep them as expected failures?

Options offered, in order:

- Option 1 label: Keep as expected
- Option 1 description: #8 and #9 stay expected failures and take their place in the new D50-04 constant, citing this ruling. No code, count or assertion changes for them.
- Option 2 label: Fix in the re-plan
- Option 2 description: The re-plan writes an HXF fix plan for #8 and #9. The diagnosis names the paths a fix would change (C3): .planning/phases/14-v1-0-debt-triage/14-14-SUMMARY.md (a completed phase's file), or the mask or check in tests/test_governance_coverage_phase_fourteen_checkpoint.py. The fix plan's exact code, count and assertion changes come back to you for ruling (Q8); this answer authorizes none of them. It also brings the R50-06 question.

Option selected (verbatim): "Keep as expected"

## Cluster S13 timeouts

- Header: XF S13
- Call: 1
- Asked on: 2026-11-06
- Question as asked: Fix or keep: the S13 timeouts cluster, 2 of the 13 expected failures (50-XF-DIAGNOSIS.md:275, shared cause: the build exceeds the 180 s timeout). Causes, quoted verbatim from the diagnosis: #10 tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected (50-XF-DIAGNOSIS.md:212-215): "no assertion ran. `_build_pair` (`tests/test_demo0_terminal_determinism.py:186`) calls `subprocess.run` at `tests/test_demo0_terminal_determinism.py:83` with `timeout=_SUMMARY_BUILD_TIMEOUT` (`:89`, `:33`, value 180), and the `hayes_verify.demo0_summary --output` build raised `subprocess.TimeoutExpired` ("timed out after 180 seconds")." #11 tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist (50-XF-DIAGNOSIS.md:226-228): "no assertion ran. `_build_pair` (`tests/test_demo0_terminal_determinism.py:146`) raised `subprocess.TimeoutExpired` at `tests/test_demo0_terminal_determinism.py:83` on the first (seed 0) build, as in #10." Measured timed build (50-01, 50-XF-DIAGNOSIS.md:65-67): 333.37 s with return code 0, against the 180 s bound `_SUMMARY_BUILD_TIMEOUT` (tests/test_demo0_terminal_determinism.py:33), a margin of 180 - 333.37 = -153.37 s; the prior range was 178.6 to 190.6 s (50-XF-DIAGNOSIS.md:68-69), and the diagnosis claims no cause for 333.37 s. An expected id that passes is reported by union_problems as `absent` (scripts/suite_shard_tools.py:409-413; 50-XF-DIAGNOSIS.md:74-76), so if this pair is kept and a later build finishes under 180 s, union-check reports a problem by timing alone. The diagnosis's note C4 (50-XF-DIAGNOSIS.md:292-294, an agent reading, not a ruling) places the fix paths outside Phase 50's permitted paths. Fix these two, or keep them as expected failures?

Options offered, in order:

- Option 1 label: Keep as expected
- Option 1 description: #10 and #11 stay expected failures and take their place in the new D50-04 constant, citing this ruling. No code, count or assertion changes for them. A run in which either passes reports it `absent`.
- Option 2 label: Fix in the re-plan
- Option 2 description: The re-plan writes an HXF fix plan for #10 and #11. The diagnosis names the paths a fix would change (C4): the timeout constant at tests/test_demo0_terminal_determinism.py:33, or the build cost in src/hayes_verify/demo0_summary.py. The fix plan's exact code, count and assertion changes come back to you for ruling (Q8); this answer authorizes none of them. It also brings the R50-06 question.

Option selected (verbatim): "Keep as expected"

## Cluster provenance

- Header: XF prov
- Call: 2
- Asked on: 2026-11-06
- Question as asked: Fix or keep: the provenance cluster, 2 of the 13 expected failures (50-XF-DIAGNOSIS.md:276, shared cause: the DEMO-0 summary vs the live EMS identity). Causes, quoted verbatim from the diagnosis: #12 tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected (50-XF-DIAGNOSIS.md:238-242): "the first assertion, `assert _provenance_mismatches(committed) == []` at `tests/test_demo0_summary.py:409`, fails with a 2-item list, first item `'ems_commit'`, last ending `IES_MODIFIED'` (`EXTERNAL_REPOSITORIES_MODIFIED`), so the planted stale-value control after it does not run. `_provenance_mismatches` (`tests/test_demo0_summary.py:373-379`) compares the committed summary with the live sibling EMS checkout (`tests/test_demo0_summary.py:41`)." #13 tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value (50-XF-DIAGNOSIS.md:258-259): "`assert _provenance_mismatches(_committed_summary()) == []` at `tests/test_demo0_summary.py:404` fails with the same 2-item list as #12 (`'ems_commit'` first)." Measured (50-XF-DIAGNOSIS.md:245-249): the committed generated/demo/demo_0_summary.json records EMS commit 62a8955dc28d9458cd1167fad314926e057c31fc and 116 dirty paths; EMS record #1 printed HEAD 953901077f2a04fb3c7e335dfce392ca89950d3e on the same branch and 118 porcelain lines. The diagnosis's note C5 (50-XF-DIAGNOSIS.md:295-297, an agent reading, not a ruling) places every fix path outside Phase 50's permitted paths. Fix these two, or keep them as expected failures?

Options offered, in order:

- Option 1 label: Keep as expected (Recommended)
- Option 1 description: #12 and #13 stay expected failures and take their place in the new D50-04 constant, citing this ruling. No code, count or assertion changes for them.
- Option 2 label: Fix in the re-plan
- Option 2 description: The re-plan writes an HXF fix plan for #12 and #13. The diagnosis names the paths a fix would change (C5): the sibling EMS tree, or a regenerated generated/demo/demo_0_summary.json, or tests/test_demo0_summary.py. The fix plan's exact code, count and assertion changes come back to you for ruling (Q8); this answer authorizes none of them. It also brings the R50-06 question.

Option selected (verbatim): "Keep as expected (Recommended)"

## R50-06

Not asked: no cluster's fix option was selected.
