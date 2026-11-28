# Phase 66 -- diagnosis of the 15 reds (DRED-01, D66-03, D66-04, D66-05)

Written by an agent (plan 66-02) from measurement. It proposes; it rules on nothing (D66-03). "(Recommended)" marks an agent recommendation. Every E line, prefix, location, offered label, fix text, diff and digest below is filled by script (`66-02-record.py`) from the plan's scratch outputs, never hand-typed; causes, evidence and dispositions are agent text from 66-RESEARCH.md § Diagnosis and this plan's measurements, with every assumption labelled (A1, A3, A6; A2 settled by the R66-E1 `-vv` re-run).

Research open questions: Q1-Q3 are resolved by R66-01, R66-02 and R66-03 (66-PLAN-RULINGS.md); open questions 4 and 5 are deferred to the 66-03 checkpoint (R66-D13, and R66-C04's options).

Execute ruling R66-E1 (`66-RULINGS-EXECUTE.md`, `3217fdfc2a`): the plan's `-q -rA -vv` measurement of #2/#3 ran at net `-v` and truncated the list; it was re-run as `-rA -vv` (`66-02-vv2-out.txt`, the file of record). Both outputs are kept.

Execute ruling R66-E2 (`b72a93c5e7`; revised plan `8caf9e4bf3`): the first clone collects printed no node ids (a doubled `-q`) and were interrupted by `tests/test_demo0_population_gate_mutation_kills.py`, whose module scope resolves the sibling `ems` clone. The revision takes the whole-tree shard figures from one read-only real-tree collect-only (`-B -p no:cacheprovider`, porcelain `-uall --ignored` unchanged), uses one `-q` everywhere, and ignores that module (20 shard-5 nodes) in every clone collect; F7a takes its reader form as exact plan text.

Execute ruling R66-E3 (`364d05d924`): the clone base run over the 28 rehearsal files was not FAITHFUL to BASE65 (`ARTIFACTS 48`: the clone has no `.venv`, no sibling ems clone, not every object of the repository, and one node id embeds its absolute path). Those 48 nodes are the pinned clone baseline (`66-02-artifacts.txt`, below); every fix run reproduces them unchanged, judged by `66-02-judge.py delta` against that base run. Three of them are in F14a's own file (see `## Fix F14a`).

Execute ruling R66-E4 (`a9584b4ac4`): in the clone rehearsal (runs f13a and all only) F13a also turns `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` FAILED with `untracked manifest file gained: tests/test_v66_ruled_reds.py`, the pinned consequence of an uncommitted stand-in registry file; no pin is edited, and the registry plan must show that node PASSED in the real tree with `tests/test_v66_ruled_reds.py` and its R66-03 row committed in one commit, or STOP (see row #13 and `## Fix F13a`).

Execute ruling R66-E5 (`d97f2e0f1b`): in the clone #14 fails before the comparison F14a changes (`v62_closing_gate.CarryScanError: git show exited 128` at `p.head_inputs()`: an object the scratch clone lacks), in the clone base run and in the f14a and all runs alike, so the clone cannot prove F14a's fix of #14; that fix is proven only by research's in-memory real-tree rehearsal (render bound to `packet_commit()` equals the committed packet). #14 staying FAILED with that E line is pinned as a clone artifact for f14a and all only. F14a's fix plan must show #14 PASSED in the real tree, or STOP (see row #14 and `## Fix F14a`).

E-line audit (R66-E5, `66-02-audit.txt` in § Rehearsals): of the 6 reds the clone base run reproduced, #7, #8, #13 and #15 fail there with exactly their BASE65 E lines, #4 with its BASE65 E lines except the clone's root path, and #14 with a different cause (`CarryScanError: git show exited 128`, BASE65 `At index 2006 diff`). So every fix run judged DELTA_OK, and f13a, relied on a target red whose clone cause equals its real cause; only #14 (f14a, all) did not, and it is pinned by R66-E5.

## Sources

| Set | Retained output (scratch) | sha256 |
|---|---|---|
| F | `ph64/64-09-shard-1-rerun.txt` | `13e2d463951110b3ad98b00755fcf94ce5db3676dee471829cd014717515882d` |
| F | `ph64/64-09-shard-2.txt` | `aec0b1262b5ac311605298d0ad9246efbdd32926a1834a3043162a59f2bab62a` |
| F | `ph64/64-09-shard-3-rerun.txt` | `ba1a9caafacffda22744015e608ba50ae33663baf2f1707c91e3303c1427b0ba` |
| F | `ph64/64-09-shard-4.txt` | `d72f7f47b43c0339f9834f7346ce91a4484735020f3de029f51dc0ad68dc70c6` |
| F | `ph64/64-09-shard-5.txt` | `c6f40d955790bfae5cb042a8fdeb9a64a55372204194dd9cfd3ddee0ab0abee6` |
| F | `ph64/64-09-shard-6.txt` | `55c17b8de0cce69839290d0b0cf3efb6d0cf0de5af10b75204b7c1cb12aef5d1` |
| F641 | `ph641/64.1-04-shard-1.txt` | `1c6a1df5e4457ae48bf96921a92e4727f115181c4d8c12874ae0f38b1100d299` |
| F641 | `ph641/64.1-04-shard-2.txt` | `c6c18ac6a1eb2cf7231b18c7b2ce12db95112a3af4de5faf67b51f76f1f3b66b` |
| F641 | `ph641/64.1-04-shard-3-rerun.txt` | `00b19f2ad2a9e3f7b6fc3ca1d7bf18bebddef9101694fda920caafd7518c944c` |
| F641 | `ph641/64.1-04-shard-4.txt` | `9e77f075a80b1333db326dbb4d7fde8d794cf49123cac8726b70413e636bb4b9` |
| F641 | `ph641/64.1-04-shard-5.txt` | `c7477ae5a163fa034c4fac502d31488b44717e14ffa2e7c2ee3d3e91c5b0927d` |
| F641 | `ph641/64.1-04-shard-6.txt` | `28e0d0f1466b8b3477bd88c0b645ca8e4e173998c39affda3a0cc1cc744614a1` |
| BASE65 | `ph65/65-03-shard-1.txt` | `413b213dc08510387b5e23c9f7c838ac8653863eb1c1ab70bf039e16277064c2` |
| BASE65 | `ph65/65-03-shard-2.txt` | `077e1ab7e1ac3df05557fc97c33d02af4284cba2e9014eaecf42e8918f350960` |
| BASE65 | `ph65/65-03-shard-3.txt` | `fd92ea135b0c436bb4373b6697b7efcc083935c538e9887201bfeddc4ecb4931` |
| BASE65 | `ph65/65-03-shard-4.txt` | `19cb333090733d1d518ca3e533c70e851c22375709cdaa15085c9a4456692169` |
| BASE65 | `ph65/65-03-shard-5.txt` | `38750f5f7ffbf31304c92a690e7ce95784d58066fd1648db00c9fd9528dc4968` |
| BASE65 | `ph65/65-03-shard-6.txt` | `2436b88271d926f027d76eb4713e3ea8016263437c5268d420c502a1d7b10649` |
| fresh | `66-research/15-out.txt` | `ad8121f14b9ec052b2d62a67ba6b9a1f7cc7e60a8bc53cbaf70ffdf45ae3baa6` |

## #1 -- tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible

- Shard (BASE65): 6
- Cluster: EMS
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): eb7b9a66f9269b1b / eb7b9a66f9269b1b / eb7b9a66f9269b1b / eb7b9a66f9269b1b
- Location: tests/test_demo0_source_classifier.py:1309
- Cause class: ENVIRONMENTAL
- Cause: The test classifies two untracked onboarding files in the live sibling `ems` clone (`_EMS_ROOT`, `tests/test_demo0_source_classifier.py:38`); `registry/real_repository_onboarding_pilot_authority.json` now classifies UNRESOLVED, not CANDIDATE. UNRESOLVED with no provider error is row 2 (SOURCE_PATH_ABSENT) or row 3 (SOURCE_PATH_GITIGNORED) of `classify_source` (`src/hayes_verify/demo0_source_classifier.py:329-333`). Which one is not measured: assumption A1 (no agent reads the sibling clone, and #1 is not run in 66-02).
- Evidence: E lines identical at F, F641, BASE65 and fresh. PASSED at `50-08-RUN-NODES.txt:932`; FAILED since the Phase 62 baseline (`62-02-SUMMARY.md:76`). Prior ruling, quoted as evidence only: R62-B1 "Accept as reference (Recommended)".
- Proposed disposition: Re-baseline: environmental (Recommended), with assumption A1 disclosed. No fix is offered: a committed git-state fixture would stop the test proving that a real untracked EMS file cannot raise DEMO-eligibility (the synthetic tests already prove the rule); restoring the two files is a developer action in the sibling clone, outside agent scope.
- Offered options (66-03): `Re-baseline: environmental (Recommended)`; `Request a pinned fix (pauses)`; `Leave and pause`
- Candidate fixes: none (no sound hayes-side fix; see Proposed disposition)

E lines (BASE65, verbatim):

```text
E           AssertionError: registry/real_repository_onboarding_pilot_authority.json classified 'UNRESOLVED', expected CANDIDATE -- D15-10's fixture is no longer a candidate source, this test's premise no longer holds
E           assert 'UNRESOLVED' == 'CANDIDATE'
E             
E             - CANDIDATE
E             + UNRESOLVED
```

## #2 -- tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected

- Shard (BASE65): 2
- Cluster: EMS
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`); FAILED in both 66-02 `-vv` runs
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 8c8b9c3429e49361 / 8c8b9c3429e49361 / 8c8b9c3429e49361 / 8c8b9c3429e49361
- Location: tests/test_demo0_summary.py:409
- Cause class: ENVIRONMENTAL
- Cause: `m.provenance_mismatches(..., ems_repository_root=REPO_ROOT.parent / "ems")` (`tests/test_demo0_summary.py:41`, `:373-379`) compares the committed `generated/demo/demo_0_summary.json` (`ems_commit` `62a8955dc28d9458cd1167fad314926e057c31fc`, `ems_branch` `feature/ems-aa3-archive-applicability-authority`, `ems_latest_tag` `ems-v0.6.0-wave2c`) with the live identity of the sibling `ems` clone, whose HEAD has moved (assumption A6: EMS is frozen at 2.0.3 `1544dc1`, from memory, not re-read). The mismatch list has 3 items: `'ems_commit'`, `'ems_latest_tag'`, `'EXTERNAL_REPOSITORIES_MODIFIED'` (measured by the 66-02 `-rA -vv` run, R66-E1; assumption A2 is settled by it).
- Evidence: E lines identical at F, F641, BASE65 and fresh; both 66-02 `-vv` runs FAILED (the first, `-q -rA -vv`, ran at net `-v` and truncated the list; the R66-E1 re-run, `-rA -vv`, shows it whole). Phase 50 saw 2 items; there are now 3. Known-failed since `SUITE-MEASURE-PHASE-40.json` (2026-10-17). Prior rulings, quoted as evidence only: Phase 50 provenance cluster "Keep as expected (Recommended)"; R62-B1. Both ids sit in `scripts/suite_shard_tools.py` `EXPECTED_FAILED_IDS` (`scripts/` is never written).
- Proposed disposition: Re-baseline: environmental (Recommended). No fix is offered: regenerating `demo_0_summary.json` re-pins DEMO-0 to a moved EMS through a builder that reads the sibling clone; comparing with the recorded pin would stop proving the summary is live-current (that pin-to-committed fix is reachable only as `Request a pinned fix (pauses)`).
- Offered options (66-03): `Re-baseline: environmental (Recommended)`; `Request a pinned fix (pauses)`; `Leave and pause`
- Candidate fixes: none (see Proposed disposition)

E lines (BASE65, verbatim):

```text
E       AssertionError: assert ['ems_commit'...IES_MODIFIED'] == []
E         
E         Left contains 3 more items, first extra item: 'ems_commit'
E         Use -v to get more diff
```

## #3 -- tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value

- Shard (BASE65): 2
- Cluster: EMS
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`); FAILED in both 66-02 `-vv` runs
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 8c8b9c3429e49361 / 8c8b9c3429e49361 / 8c8b9c3429e49361 / 8c8b9c3429e49361
- Location: tests/test_demo0_summary.py:404
- Cause class: ENVIRONMENTAL
- Cause: `m.provenance_mismatches(..., ems_repository_root=REPO_ROOT.parent / "ems")` (`tests/test_demo0_summary.py:41`, `:373-379`) compares the committed `generated/demo/demo_0_summary.json` (`ems_commit` `62a8955dc28d9458cd1167fad314926e057c31fc`, `ems_branch` `feature/ems-aa3-archive-applicability-authority`, `ems_latest_tag` `ems-v0.6.0-wave2c`) with the live identity of the sibling `ems` clone, whose HEAD has moved (assumption A6: EMS is frozen at 2.0.3 `1544dc1`, from memory, not re-read). The mismatch list has 3 items: `'ems_commit'`, `'ems_latest_tag'`, `'EXTERNAL_REPOSITORIES_MODIFIED'` (measured by the 66-02 `-rA -vv` run, R66-E1; assumption A2 is settled by it).
- Evidence: E lines identical at F, F641, BASE65 and fresh; both 66-02 `-vv` runs FAILED (the first, `-q -rA -vv`, ran at net `-v` and truncated the list; the R66-E1 re-run, `-rA -vv`, shows it whole). Phase 50 saw 2 items; there are now 3. Known-failed since `SUITE-MEASURE-PHASE-40.json` (2026-10-17). Prior rulings, quoted as evidence only: Phase 50 provenance cluster "Keep as expected (Recommended)"; R62-B1. Both ids sit in `scripts/suite_shard_tools.py` `EXPECTED_FAILED_IDS` (`scripts/` is never written).
- Proposed disposition: Re-baseline: environmental (Recommended). No fix is offered: regenerating `demo_0_summary.json` re-pins DEMO-0 to a moved EMS through a builder that reads the sibling clone; comparing with the recorded pin would stop proving the summary is live-current (that pin-to-committed fix is reachable only as `Request a pinned fix (pauses)`).
- Offered options (66-03): `Re-baseline: environmental (Recommended)`; `Request a pinned fix (pauses)`; `Leave and pause`
- Candidate fixes: none (see Proposed disposition)

E lines (BASE65, verbatim):

```text
E       AssertionError: assert ['ems_commit'...IES_MODIFIED'] == []
E         
E         Left contains 3 more items, first extra item: 'ems_commit'
E         Use -v to get more diff
```

## #4 -- tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest

- Shard (BASE65): 3
- Cluster: EVIDENCE
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 7d9f3a1e7e374323 / 7d9f3a1e7e374323 / 7d9f3a1e7e374323 / 7d9f3a1e7e374323
- Location: tests/test_demo1a_certification_gate_record.py:1549
- Cause class: ENVIRONMENTAL
- Cause: The test asserts that every `replay["removed_paths"]` entry of `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` is absent; `evidence/demo1a_runs` exists because it holds the consumed DEMO-1B package (the run directory named by `.planning/v4.1-DEMO1B-CONSUMPTION.json`, 25 files, git-ignored at `.gitignore:12`, committed record `a0117dfbeb`), the one local package the CLAUDE.md v4.1 amendment permitted.
- Evidence: E lines identical at F, F641, BASE65 and fresh. Prior rulings, quoted as evidence only: DI-31-SUITE-01 (carried); Phase 50 "Keep as expected (Recommended)"; 64-WREG F01 "Accept the new outcome". #4 shares its cause with #5/#6, whose fix is blocked (research open question 5, deferred to the 66-03 checkpoint).
- Proposed disposition: Re-baseline: environmental, as #5/#6 (Recommended). F4a is offered as `Fix F4a (splits the cluster)`.
- Offered options (66-03): `Re-baseline: environmental, as #5/#6 (Recommended)`; `Fix F4a`; `Leave and pause`
- Candidate fixes: F4a

E lines (BASE65, verbatim):

```text
E           AssertionError: evidence/demo1a_runs
E           assert not True
E            +  where True = exists()
E            +    where exists = (WindowsPath('C:/temp/standars/hayes-verify') / 'evidence/demo1a_runs').exists
```

## #5 -- tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces

- Shard (BASE65): 6
- Cluster: EVIDENCE
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 5003a7d21acdf08f / 5003a7d21acdf08f / 5003a7d21acdf08f / 5003a7d21acdf08f
- Location: tests/test_demo1a_certification_replay.py:315
- Cause class: ENVIRONMENTAL
- Cause: `(REPO_ROOT / 'evidence').exists()` is asserted False; `evidence/` exists because it holds the consumed DEMO-1B package (the run directory named by `.planning/v4.1-DEMO1B-CONSUMPTION.json`, git-ignored at `.gitignore:12`, committed record `a0117dfbeb`), the one local package the CLAUDE.md v4.1 amendment permitted. Every earlier assertion of the test passes.
- Evidence: E lines identical at F, F641, BASE65 and fresh. Prior rulings, quoted as evidence only: 64-WREG F02/F09 "Accept"; Phase 50 "Keep as expected (Recommended)".
- Proposed disposition: Re-baseline: environmental (Recommended). No fix is offered: `tests/test_demo1a_certification_replay.py` is blob-pinned in the `replay_proof` group of `docs/demo1a/DEMO_1A_CERTIFICATION.json` (git_blob `4f88a9c416a244d5b96a8611999c2dc8faee238b` = HEAD's blob), enforced by `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head`; any edit turns that test red, and `docs/demo1a/**` is never-edited (R65-02). Agents may not delete the package.
- Offered options (66-03): `Re-baseline: environmental (Recommended)`; `Leave and pause`
- Candidate fixes: none (blocked by the certification blob pin)

E lines (BASE65, verbatim):

```text
E       AssertionError: assert True is False
E        +  where True = exists()
E        +    where exists = (WindowsPath('C:/temp/standars/hayes-verify') / 'evidence').exists
```

## #6 -- tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify

- Shard (BASE65): 6
- Cluster: EVIDENCE
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 5003a7d21acdf08f / 5003a7d21acdf08f / 5003a7d21acdf08f / 5003a7d21acdf08f
- Location: tests/test_demo1a_certification_replay.py:448
- Cause class: ENVIRONMENTAL
- Cause: `(REPO_ROOT / 'evidence').exists()` is asserted False; `evidence/` exists because it holds the consumed DEMO-1B package (the run directory named by `.planning/v4.1-DEMO1B-CONSUMPTION.json`, git-ignored at `.gitignore:12`, committed record `a0117dfbeb`), the one local package the CLAUDE.md v4.1 amendment permitted. Every earlier assertion of the test passes. The shadowed-import lead is not the cause: `:443-447` pass.
- Evidence: E lines identical at F, F641, BASE65 and fresh. Prior rulings, quoted as evidence only: 64-WREG F02/F09 "Accept"; Phase 50 "Keep as expected (Recommended)".
- Proposed disposition: Re-baseline: environmental (Recommended). No fix is offered: `tests/test_demo1a_certification_replay.py` is blob-pinned in the `replay_proof` group of `docs/demo1a/DEMO_1A_CERTIFICATION.json` (git_blob `4f88a9c416a244d5b96a8611999c2dc8faee238b` = HEAD's blob), enforced by `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head`; any edit turns that test red, and `docs/demo1a/**` is never-edited (R65-02). Agents may not delete the package.
- Offered options (66-03): `Re-baseline: environmental (Recommended)`; `Leave and pause`
- Candidate fixes: none (blocked by the certification blob pin)

E lines (BASE65, verbatim):

```text
E       AssertionError: assert True is False
E        +  where True = exists()
E        +    where exists = (WindowsPath('C:/temp/standars/hayes-verify') / 'evidence').exists
```

## #7 -- tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set

- Shard (BASE65): 5
- Cluster: PROFILE
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`); FAILED in the 66-02 clean clone
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 5f562526d5e868ab / 5f562526d5e868ab / 5f562526d5e868ab / 5f562526d5e868ab
- Location: tests/test_demo1a_profile_boundaries.py:1160
- Cause class: STALE_PIN
- Cause: `len(outside)` is 62 against the pin 60. The disk glob counts the 61 tracked outside-glob modules plus the untracked Wave 2D `src/hayes_verify/evaluator_registry.py`. The Phase 45 pin (59 -> 60, `894ff8cf0d`) already counted that untracked file while 59 were tracked; `ems_v2_decision_reader.py` (61-01) and `ems_v2_run_records.py` (62-03 `adcb1c1c74`) took the tracked count to 61 without a bump, so the test is red in a clean clone too (61 against 60). Stale pin plus worktree dependence.
- Evidence: E lines identical at F, F641, BASE65 and fresh. Prior ruling, quoted as evidence only: 64-WREG F03 "Accept: module_scope_figures". Forward note: a new outside-glob src module (Phase 68's fetch command) moves this figure again. Clean clone (R66-05, P0 tree without the 16 developer paths): FAILED, E lines below.
- Proposed disposition: Fix F7a (Recommended). F7b (pin 62) is rejected: worktree-dependent, red in a clean clone.
- Offered options (66-03): `Fix F7a (Recommended)`; `Re-baseline: stale pin`; `Leave and pause`
- Candidate fixes: F7a

E lines (BASE65, verbatim):

```text
E       AssertionError: assert 62 == 60
E        +  where 62 = len({'aa4_evidence_contract.py', 'aa4_fixture_evidence_provider.py', 'aa4_git_object_provider.py', 'aa4_github_app_launcher.py', 'aa4_live_runtime.py', 'aa4_real_evidence.py', ...})
```

E lines (clean clone, verbatim):

```text
E       AssertionError: assert 61 == 60
E        +  where 61 = len({'aa4_evidence_contract.py', 'aa4_fixture_evidence_provider.py', 'aa4_git_object_provider.py', 'aa4_github_app_launcher.py', 'aa4_live_runtime.py', 'aa4_real_evidence.py', ...})
```

## #8 -- tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set

- Shard (BASE65): 5
- Cluster: PROFILE
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 1e7d25c44fb4daef / 1e7d25c44fb4daef / 1e7d25c44fb4daef / 1e7d25c44fb4daef
- Location: tests/test_demo1a_profile_boundaries.py:1052
- Cause class: STALE_PIN
- Cause: `_assigns_an_outcome` (`:563-584`) matches a non-docstring string constant in `CONTROL_OUTCOMES`; `src/hayes_verify/ems_v2_decision_reader.py:90-96` carries NOT_APPLICABLE in `EXPECTED_RESOLUTION`, a 2.0.3 applicability result that shares its name with a demo1a control outcome (the source says no result is ever built from it). A detector name collision since 61-01 `75980ad9d9`, not a code defect.
- Evidence: E lines identical at F, F641, BASE65 and fresh. Prior ruling, quoted as evidence only: 64-WREG F10 "Accept the new outcome".
- Proposed disposition: Fix F8a (Recommended). F8b (narrowing `_assigns_an_outcome`) is not offered: the helper is imported by `test_demo1a_control_collectors.py`, `test_demo3_module_surface.py` and `test_demo3_fixture_run_launcher.py`.
- Offered options (66-03): `Fix F8a (Recommended)`; `Re-baseline: stale pin`; `Leave and pause`
- Candidate fixes: F8a

E lines (BASE65, verbatim):

```text
E       AssertionError: assert {'aa4_github_...trix.py', ...} == frozenset({'a...rix.py', ...})
E         
E         Extra items in the left set:
E         'ems_v2_decision_reader.py'
E         Use -v to get more diff
```

## #9 -- tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record

- Shard (BASE65): 3
- Cluster: REFLOG
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 9df97ffb83228547 / 9df97ffb83228547 / 9df97ffb83228547 / 9df97ffb83228547
- Location: tests/test_demo1a_readonly_proof.py:1151
- Cause class: ENVIRONMENTAL
- Cause: `.git/logs/refs/remotes/origin/main` is 0 bytes (this plan's REFS snapshot: sha256 `e3b0c442...b855`, the empty digest) while `refs/remotes/origin/main` still equals the pinned `ORIGIN_MAIN_COMMIT` `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`; the REF layer finds no newest reflog entry. The ref did not move, so this is no fetch and not the 83-commit origin/main divergence. The first truncation is recorded in `docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json` (2026-09-27, cause "Unknown"); assumption A3: git auto gc / reflog expiry is likely, and the cause is recorded as Unknown. The sweep finds no reflog line to carry an identity segment.
- Evidence: Prior rulings, quoted as evidence only (none is a DRED-01 ruling): DI-28-SUITE-01; Phase 50 "Keep as expected (Recommended)"; 64-WREG F04/F05/F06/F11 "Accept". The supersession record carries the developer instruction that no reflog line is recreated (a reconstructed entry would be fabricated evidence).
- Proposed disposition: Re-baseline: environmental (Recommended). No fix is offered: recreating the reflog line is fabricated evidence and an agent reflog write (D66-03); accepting REFLOG_UNAVAILABLE edits the never-edited `src/hayes_verify/demo1a_readonly_proof.py`; a test-side fixture would stop proving that no fetch happened, the tests' purpose; re-recording the committed record edits `docs/demo1a/` (never-edited, R65-02).
- Offered options (66-03): `Re-baseline: environmental (Recommended)`; `Leave and pause`
- Candidate fixes: none (every repair needs a never-edited file or fabricated evidence)

E lines (BASE65, verbatim):

```text
E       AssertionError: the reflog line carries no identity segment, so this sweep has nothing to do
E       assert ''
```

## #10 -- tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim

- Shard (BASE65): 3
- Cluster: REFLOG
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 45a32b3a6c1ec4f9 / 45a32b3a6c1ec4f9 / 45a32b3a6c1ec4f9 / 45a32b3a6c1ec4f9
- Location: tests/test_demo1a_readonly_proof.py:524
- Cause class: ENVIRONMENTAL
- Cause: `.git/logs/refs/remotes/origin/main` is 0 bytes (this plan's REFS snapshot: sha256 `e3b0c442...b855`, the empty digest) while `refs/remotes/origin/main` still equals the pinned `ORIGIN_MAIN_COMMIT` `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`; the REF layer finds no newest reflog entry. The ref did not move, so this is no fetch and not the 83-commit origin/main divergence. The first truncation is recorded in `docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json` (2026-09-27, cause "Unknown"); assumption A3: git auto gc / reflog expiry is likely, and the cause is recorded as Unknown. `all_layers_hold` is False because the REF layer fails; #10 cannot go green alone (it depends on #11's REF layer).
- Evidence: Prior rulings, quoted as evidence only (none is a DRED-01 ruling): DI-28-SUITE-01; Phase 50 "Keep as expected (Recommended)"; 64-WREG F04/F05/F06/F11 "Accept". The supersession record carries the developer instruction that no reflog line is recreated (a reconstructed entry would be fabricated evidence).
- Proposed disposition: Re-baseline: environmental (Recommended). No fix is offered: recreating the reflog line is fabricated evidence and an agent reflog write (D66-03); accepting REFLOG_UNAVAILABLE edits the never-edited `src/hayes_verify/demo1a_readonly_proof.py`; a test-side fixture would stop proving that no fetch happened, the tests' purpose; re-recording the committed record edits `docs/demo1a/` (never-edited, R65-02).
- Offered options (66-03): `Re-baseline: environmental (Recommended)`; `Leave and pause`
- Candidate fixes: none (every repair needs a never-edited file or fabricated evidence)

E lines (BASE65, verbatim):

```text
E       assert False is True
```

## #11 -- tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch

- Shard (BASE65): 3
- Cluster: REFLOG
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 96b4444a9461a6a9 / 96b4444a9461a6a9 / 96b4444a9461a6a9 / 96b4444a9461a6a9
- Location: tests/test_demo1a_readonly_proof.py:491
- Cause class: ENVIRONMENTAL
- Cause: `.git/logs/refs/remotes/origin/main` is 0 bytes (this plan's REFS snapshot: sha256 `e3b0c442...b855`, the empty digest) while `refs/remotes/origin/main` still equals the pinned `ORIGIN_MAIN_COMMIT` `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`; the REF layer finds no newest reflog entry. The ref did not move, so this is no fetch and not the 83-commit origin/main divergence. The first truncation is recorded in `docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json` (2026-09-27, cause "Unknown"); assumption A3: git auto gc / reflog expiry is likely, and the cause is recorded as Unknown. The `ref_value` assertion at `:488` passes; the newest reflog entry is None.
- Evidence: Prior rulings, quoted as evidence only (none is a DRED-01 ruling): DI-28-SUITE-01; Phase 50 "Keep as expected (Recommended)"; 64-WREG F04/F05/F06/F11 "Accept". The supersession record carries the developer instruction that no reflog line is recreated (a reconstructed entry would be fabricated evidence).
- Proposed disposition: Re-baseline: environmental (Recommended). No fix is offered: recreating the reflog line is fabricated evidence and an agent reflog write (D66-03); accepting REFLOG_UNAVAILABLE edits the never-edited `src/hayes_verify/demo1a_readonly_proof.py`; a test-side fixture would stop proving that no fetch happened, the tests' purpose; re-recording the committed record edits `docs/demo1a/` (never-edited, R65-02).
- Offered options (66-03): `Re-baseline: environmental (Recommended)`; `Leave and pause`
- Candidate fixes: none (every repair needs a never-edited file or fabricated evidence)

E lines (BASE65, verbatim):

```text
E       assert None is not None
```

## #12 -- tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build

- Shard (BASE65): 5
- Cluster: REFLOG
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): f2a00d7e5fd754fb / f2a00d7e5fd754fb / f2a00d7e5fd754fb / f2a00d7e5fd754fb
- Location: tests/test_demo1a_reconciliation.py:750
- Cause class: ENVIRONMENTAL
- Cause: `.git/logs/refs/remotes/origin/main` is 0 bytes (this plan's REFS snapshot: sha256 `e3b0c442...b855`, the empty digest) while `refs/remotes/origin/main` still equals the pinned `ORIGIN_MAIN_COMMIT` `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`; the REF layer finds no newest reflog entry. The ref did not move, so this is no fetch and not the 83-commit origin/main divergence. The first truncation is recorded in `docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json` (2026-09-27, cause "Unknown"); assumption A3: git auto gc / reflog expiry is likely, and the cause is recorded as Unknown. Research's in-memory fresh build (`probe_recon.py`) differs from the committed `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (819249 against 819030 bytes) only in the REF layer: `holds` true -> false, `reason` null -> REFLOG_UNAVAILABLE, `newest_reflog_entry` -> null, `all_layers_hold` true -> false. Neither `.gitignore` nor untracked files are involved.
- Evidence: Prior rulings, quoted as evidence only (none is a DRED-01 ruling): DI-28-SUITE-01; Phase 50 "Keep as expected (Recommended)"; 64-WREG F04/F05/F06/F11 "Accept". The supersession record carries the developer instruction that no reflog line is recreated (a reconstructed entry would be fabricated evidence).
- Proposed disposition: Re-baseline: environmental (Recommended). No fix is offered: recreating the reflog line is fabricated evidence and an agent reflog write (D66-03); accepting REFLOG_UNAVAILABLE edits the never-edited `src/hayes_verify/demo1a_readonly_proof.py`; a test-side fixture would stop proving that no fetch happened, the tests' purpose; re-recording the committed record edits `docs/demo1a/` (never-edited, R65-02).
- Offered options (66-03): `Re-baseline: environmental (Recommended)`; `Leave and pause`
- Candidate fixes: none (the committed record is under never-edited `docs/demo1a/`)

E lines (BASE65, verbatim):

```text
E       assert b'{\n  "schem...  }\n  ]\n}\n' == b'{\n  "schem...  }\n  ]\n}\n'
E         
E         At index 4381 diff: b'f' != b't'
E         Use -v to get more diff
```

## #13 -- tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor

- Shard (BASE65): 3
- Cluster: SHARD
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`); FAILED in the 66-02 clean clone
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 72b545d58f77d1f8 / 72b545d58f77d1f8 / 72b545d58f77d1f8 / 72b545d58f77d1f8
- Location: tests/test_suite_shard_partition.py:396
- Cause class: STALE_PIN
- Cause: The S2 ruling "Minimal: shard-6 and the sum" (`64-SUITE-RULINGS.md` § S2) set shard-6 to 3371 and `unsharded_collected` to 9387 but left shards 1-5 at 46/1493/1151/1497/1305; `count_problems` reports only the sum. Every recorded count clears its AST floor (19/786/1102/897/806/1761). The developer chose Minimal knowing it left this node red.
- Evidence: E lines identical at F, F641, BASE65 and fresh. Measured in 66-02: real-tree read-only collect 57/1534/1628/1498/1305/3404 = 9426 (R66-E2); overlay clone, ems-resolving module ignored, 57/1534/1628/1498/1285/3404 = 9406; clean clone 57/1524/1624/1495/1273/3387 = 9360; F13a's figures, the real-tree ones with the 14-node stand-in in shard-6, 57/1534/1628/1498/1305/3418 = 9440. Prior rulings, quoted as evidence only: Phase 63 F2 "Carry red to Ph 64 (Recommended)"; S2 "Minimal". Clean clone (R66-05, P0 tree without the 16 developer paths): FAILED, E lines below. R66-E4 (`a9584b4ac4`): in the clone rehearsal (runs f13a and all only) F13a also turns `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` FAILED with `untracked manifest file gained: tests/test_v66_ruled_reds.py`, the pinned consequence of an uncommitted stand-in registry file; no pin is edited, and the registry plan must show that node PASSED in the real tree with `tests/test_v66_ruled_reds.py` and its R66-03 row committed in one commit, or STOP.
- Proposed disposition: Fix F13a (Recommended), with the R66-03 shard-6 row in the same manifest edit; durability (research open question 4) is the separate item R66-D13 at the 66-03 checkpoint.
- Offered options (66-03): `Fix F13a (Recommended)`; `Re-baseline: stale pin`; `Leave and pause`
- Candidate fixes: F13a

E lines (BASE65, verbatim):

```text
E       AssertionError: assert ['shard count...63, not 9387'] == []
E         
E         Left contains one more item: 'shard counts sum to 8863, not 9387'
E         Use -v to get more diff
```

E lines (clean clone, verbatim):

```text
E       FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\tests\\test_test_quality_ctrl026_ctrl032_ctrl060.py'
```

## #14 -- tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs

- Shard (BASE65): 3
- Cluster: V62
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 1b40f11960feb0eb / 67396ba7f22a2814 / 67396ba7f22a2814 / 67396ba7f22a2814
- Location: tests/test_v62_closing_packet.py:1326
- Cause class: TEST_DEFECT
- Cause: The test compares the closed v6.2 packet (`.planning/phases/55-*/55-REVIEW-PACKET.md`) with live HEAD code: the only difference is the Q11 code figure source at packet lines 28-29, `run_service_entry.py@25030a9006` (packet) against `@e7002ed692` (HEAD). The values are unchanged (`exit_codes = 0,30,31,32,33,34,35,36`, `exit_code_count = 8`); the short blob id moves with each entry edit, which is why #14's F block differs by one byte. A closed record judged against HEAD is the defect.
- Evidence: `code_figure_lines(commit)` and `packet_problems(..., commit=...)` already take a commit, and `head_inputs()` reads the carry texts at `packet_commit()` (`658444f155`). Prior rulings, quoted as evidence only: R64-03 "Keep old / Stop only (Recommended)" (it did not select the logic fix pinning the render to the packet's commit); D64-10 (the closed packet records under `.planning/phases/55-*` are never edited); WOUT P01 "Keep old (Recommended)". F14a needs a ruling that supersedes R64-03 for Phase 66. At F the right byte was `b'9'` (the F block below). R66-E3: three other nodes of this file are clone artifacts, so F14a's fix plan runs the whole file in the real tree (`## Fix F14a`). E-line audit: the clone's cause DIFFERS from BASE65's. R66-E5 (`d97f2e0f1b`): in the clone #14 fails before the comparison F14a changes (`v62_closing_gate.CarryScanError: git show exited 128` at `p.head_inputs()`: an object the scratch clone lacks), in the clone base run and in the f14a and all runs alike, so the clone cannot prove F14a's fix of #14; that fix is proven only by research's in-memory real-tree rehearsal (render bound to `packet_commit()` equals the committed packet). #14 staying FAILED with that E line is pinned as a clone artifact for f14a and all only. F14a's fix plan must show #14 PASSED in the real tree, or STOP.
- Proposed disposition: Fix F14a (Recommended). F14b (re-rendering the packet) is rejected: D64-10, and not durable.
- Offered options (66-03): `Fix F14a (Recommended)`; `Re-baseline: test defect`; `Leave and pause`
- Candidate fixes: F14a

E lines (BASE65, verbatim):

```text
E       AssertionError: assert b'# Phase 55 ...N-RECORD.**\n' == b'# Phase 55 ...N-RECORD.**\n'
E         
E         At index 2006 diff: b'2' != b'e'
E         Use -v to get more diff
```

E lines (F, verbatim):

```text
E       AssertionError: assert b'# Phase 55 ...N-RECORD.**\n' == b'# Phase 55 ...N-RECORD.**\n'
E         
E         At index 2006 diff: b'2' != b'9'
E         Use -v to get more diff
```

## #15 -- tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep

- Shard (BASE65): 3
- Cluster: V62
- Observed: FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD `768dc3831b`)
- E-line sha256 prefixes (F / F641 / BASE65 / fresh): 8fe717c26926edfc / 8fe717c26926edfc / 8fe717c26926edfc / 8fe717c26926edfc
- Location: tests/test_v62_closing_packet.py:1349
- Cause class: TEST_DEFECT
- Cause: The test compares the closed v6.2 packet (`.planning/phases/55-*/55-REVIEW-PACKET.md`) with live HEAD code: the only difference is the Q11 code figure source at packet lines 28-29, `run_service_entry.py@25030a9006` (packet) against `@e7002ed692` (HEAD). The values are unchanged (`exit_codes = 0,30,31,32,33,34,35,36`, `exit_code_count = 8`); the short blob id moves with each entry edit, which is why #14's F block differs by one byte. A closed record judged against HEAD is the defect. The sweep reports the `exit_codes` code figure line as not the line computed from HEAD.
- Evidence: `code_figure_lines(commit)` and `packet_problems(..., commit=...)` already take a commit, and `head_inputs()` reads the carry texts at `packet_commit()` (`658444f155`). Prior rulings, quoted as evidence only: R64-03 "Keep old / Stop only (Recommended)" (it did not select the logic fix pinning the render to the packet's commit); D64-10 (the closed packet records under `.planning/phases/55-*` are never edited); WOUT P01 "Keep old (Recommended)". F14a needs a ruling that supersedes R64-03 for Phase 66. R66-E3: three other nodes of this file are clone artifacts, so F14a's fix plan runs the whole file in the real tree (`## Fix F14a`).
- Proposed disposition: Fix F14a (Recommended), the same change as #14 (ruled per test; a split leaves the phase paused).
- Offered options (66-03): `Fix F14a (Recommended)`; `Re-baseline: test defect`; `Leave and pause`
- Candidate fixes: F14a

E lines (BASE65, verbatim):

```text
E       AssertionError: assert ['code: code ...ed from HEAD'] == []
E         
E         Left contains 2 more items, first extra item: 'code: code figure exit_codes: the packet holds 1 line(s) for it, not exactly the line computed from HEAD'
E         Use -v to get more diff
```

## Fix F4a

- Serves: #4
- Stops proving: that every replay-removed path is absent. With F4a it proves each is absent, or holds only the run directory named by `.planning/v4.1-DEMO1B-CONSUMPTION.json` and that directory's ancestors; any other entry under a removed path (f4a-neg) still fails.
- Pinned-file status: `PIN tests/test_demo1a_certification_gate_record.py regen False wout 0 cert 0 consumption 0 base True`
- Per-file item: R66-P05
- Rehearsal verdicts: `f4a`: DELTA_OK (NODES BASE 599 RUN 599 NEW 0 FLIPS 1); `f4a-neg`: DELTA_OK (NODES BASE 599 RUN 599 NEW 0 FLIPS 0); `all`: DELTA_DIFFERS (NODES BASE 958 RUN 972 NEW 14 FLIPS 6)
- Rehearsal limit: the clone's `evidence/` holds a one-file stand-in run directory (`STAND_IN.txt`, named from the clone's own `.planning/v4.1-DEMO1B-CONSUMPTION.json`), not the real 25-file package; no script opens the real tree's `evidence/`. F4a's fix plan must therefore run set G in the real tree before committing.
- The record name is built from fragments, as sweep (q) of `tests/test_demo1b_consumption_record.py` requires; no name `monkeypatch`, `_state_of` or `_tree_state` is used.

#### EXACT F4a-G1-old
```python
    removed = replay["removed_paths"]
    assert len(removed) > 0
    for path in removed:
        assert not (REPO_ROOT / path).exists(), path
```

#### EXACT F4a-G1-new
```python
    removed = replay["removed_paths"]
    assert len(removed) > 0
    # Phase 66 (66-DIAGNOSIS.md F4a): a removed path may exist only when its whole tree is the
    # run directory the DEMO-1B consumption record names (the one authorized local package) and
    # that directory's ancestors; every other replay-removed path stays absent.
    record_name = "v4.1-DEMO1B-" + "CONSUMPTION" + ".json"
    consumed = json.loads((REPO_ROOT / ".planning" / record_name).read_bytes().decode("utf-8"))
    run_directory = consumed["run_directory"]
    ancestors = {run_directory.rsplit("/", k)[0] for k in range(run_directory.count("/") + 1)}
    for path in removed:
        if not (REPO_ROOT / path).exists():
            continue
        assert run_directory.startswith(path + "/"), path
        for entry in (REPO_ROOT / path).rglob("*"):
            name = entry.relative_to(REPO_ROOT).as_posix()
            assert name in ancestors or name.startswith(run_directory + "/"), name
```

#### EXACT F4a-G-diff
```diff
--- a/tests/test_demo1a_certification_gate_record.py
+++ b/tests/test_demo1a_certification_gate_record.py
@@ -1545,8 +1545,20 @@
 
     removed = replay["removed_paths"]
     assert len(removed) > 0
+    # Phase 66 (66-DIAGNOSIS.md F4a): a removed path may exist only when its whole tree is the
+    # run directory the DEMO-1B consumption record names (the one authorized local package) and
+    # that directory's ancestors; every other replay-removed path stays absent.
+    record_name = "v4.1-DEMO1B-" + "CONSUMPTION" + ".json"
+    consumed = json.loads((REPO_ROOT / ".planning" / record_name).read_bytes().decode("utf-8"))
+    run_directory = consumed["run_directory"]
+    ancestors = {run_directory.rsplit("/", k)[0] for k in range(run_directory.count("/") + 1)}
     for path in removed:
-        assert not (REPO_ROOT / path).exists(), path
+        if not (REPO_ROOT / path).exists():
+            continue
+        assert run_directory.startswith(path + "/"), path
+        for entry in (REPO_ROOT / path).rglob("*"):
+            name = entry.relative_to(REPO_ROOT).as_posix()
+            assert name in ancestors or name.startswith(run_directory + "/"), name
 
     assert _replay_output_problems(replay) == []
 
```

## Fix F7a

- Serves: #7
- Stops proving: that an untracked module under `src/hayes_verify/` moves the scope figures. The tripwire still fires on any new committed outside-glob module.
- Pinned-file status: `PIN tests/test_demo1a_profile_boundaries.py regen False wout 0 cert 0 consumption 1 base True`
- Per-file item: R66-P02
- Rehearsal verdicts: `f7a`: DELTA_OK (NODES BASE 150 RUN 150 NEW 0 FLIPS 1); `f78`: DELTA_OK (NODES BASE 150 RUN 150 NEW 0 FLIPS 2); `all`: DELTA_DIFFERS (NODES BASE 958 RUN 972 NEW 14 FLIPS 6)
- Method: the tracked names are read from HEAD's tree through the module's already-imported read-only git reader (`reader.resolve_head_commit`, `reader.read_commit`, `reader.read_tree`), not by a `git ls-files` subprocess: the file names `demo1b_run.py`, so sweep (l) of `tests/test_demo1b_consumption_record.py` refuses a `subprocess` import or call in it. Agent pick (not a ruling).

#### EXACT F7a-P1-old
```python
    new_since_phase_23 stays 35."""
    all_source = set(_all_source_module_names())
    globbed = set(_all_module_names())
    outside = set(_outside_glob_module_names())
```

#### EXACT F7a-P1-new
```python
    new_since_phase_23 stays 35.

    Phase 66 (66-DIAGNOSIS.md F7a): the three sets count only the modules tracked at HEAD (read
    from HEAD's tree through the read-only git reader), so an untracked working-tree module no
    longer moves them. The Phase 45 pin of 60 had counted one untracked module; the tracked count
    is 61 after ems_v2_decision_reader.py (61-01) and ems_v2_run_records.py (62-03), and
    ems_v2_run_records.py joins new_since_phase_23, so the count outside it stays 35."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    tree = reader.read_commit(head, repository_root=REPO_ROOT)["tree"]
    for part in ("src", "hayes_verify"):
        tree = next(
            entry.object_id
            for entry in reader.read_tree(tree, repository_root=REPO_ROOT)
            if entry.name == part and entry.mode == reader.TREE_MODE
        )
    tracked = {
        entry.name
        for entry in reader.read_tree(tree, repository_root=REPO_ROOT)
        if entry.mode != reader.TREE_MODE
    }
    all_source = set(_all_source_module_names()) & tracked
    globbed = set(_all_module_names()) & tracked
    outside = set(_outside_glob_module_names()) & tracked
```

#### EXACT F7a-P2-old
```python
            "run_service_retained.py",
        }
    )
    assert globbed <= all_source
    assert len(outside) == 60
```

#### EXACT F7a-P2-new
```python
            "run_service_retained.py",
            "ems_v2_run_records.py",
        }
    )
    assert globbed <= all_source
    assert len(outside) == 61
```

#### EXACT F7a-P-diff
```diff
--- a/tests/test_demo1a_profile_boundaries.py
+++ b/tests/test_demo1a_profile_boundaries.py
@@ -1123,10 +1123,29 @@
     Phase 45 (D45-09, developer selection 2026-10-31, 'One new module,
     run_service_retained.py'): the retained-replay module run_service_retained.py lands in the
     same commit as its bump. The count goes from 59 to 60 (plan 45-02); the count outside
-    new_since_phase_23 stays 35."""
-    all_source = set(_all_source_module_names())
-    globbed = set(_all_module_names())
-    outside = set(_outside_glob_module_names())
+    new_since_phase_23 stays 35.
+
+    Phase 66 (66-DIAGNOSIS.md F7a): the three sets count only the modules tracked at HEAD (read
+    from HEAD's tree through the read-only git reader), so an untracked working-tree module no
+    longer moves them. The Phase 45 pin of 60 had counted one untracked module; the tracked count
+    is 61 after ems_v2_decision_reader.py (61-01) and ems_v2_run_records.py (62-03), and
+    ems_v2_run_records.py joins new_since_phase_23, so the count outside it stays 35."""
+    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
+    tree = reader.read_commit(head, repository_root=REPO_ROOT)["tree"]
+    for part in ("src", "hayes_verify"):
+        tree = next(
+            entry.object_id
+            for entry in reader.read_tree(tree, repository_root=REPO_ROOT)
+            if entry.name == part and entry.mode == reader.TREE_MODE
+        )
+    tracked = {
+        entry.name
+        for entry in reader.read_tree(tree, repository_root=REPO_ROOT)
+        if entry.mode != reader.TREE_MODE
+    }
+    all_source = set(_all_source_module_names()) & tracked
+    globbed = set(_all_module_names()) & tracked
+    outside = set(_outside_glob_module_names()) & tracked
     new_since_phase_23 = frozenset(
         {
             "demo1b_contracts.py",
@@ -1154,10 +1173,11 @@
             "run_service_entry.py",
             "run_service_recovery.py",
             "run_service_retained.py",
+            "ems_v2_run_records.py",
         }
     )
     assert globbed <= all_source
-    assert len(outside) == 60
+    assert len(outside) == 61
     assert "demo1b_contracts.py" in outside
     assert new_since_phase_23 <= outside
     assert len(outside - new_since_phase_23) == 35
```

## Fix F8a

- Serves: #8
- Stops proving: the tripwire firing if `ems_v2_decision_reader.py` later really assigns a control outcome.
- Pinned-file status: `PIN tests/test_demo1a_profile_boundaries.py regen False wout 0 cert 0 consumption 1 base True`
- Per-file item: R66-P02
- Rehearsal verdicts: `f8a`: DELTA_OK (NODES BASE 150 RUN 150 NEW 0 FLIPS 1); `f78`: DELTA_OK (NODES BASE 150 RUN 150 NEW 0 FLIPS 2); `all`: DELTA_DIFFERS (NODES BASE 958 RUN 972 NEW 14 FLIPS 6)

#### EXACT F8a-P1-old
```python
# verdict the pure comparison returned. The comparison and collector modules take no exemption.
_OUTSIDE_GLOB_ROUTING_EXEMPTIONS: Final[frozenset[str]] = frozenset(
```

#### EXACT F8a-P1-new
```python
# verdict the pure comparison returned. The comparison and collector modules take no exemption.
#
# Phase 66 (66-DIAGNOSIS.md F8a): ems_v2_decision_reader.py (61-01) carries NOT_APPLICABLE in
# EXPECTED_RESOLUTION, a 2.0.3 applicability result that shares its name with a control outcome;
# the module builds no control result from it. It is admitted by name, 10 -> 11.
_OUTSIDE_GLOB_ROUTING_EXEMPTIONS: Final[frozenset[str]] = frozenset(
```

#### EXACT F8a-P2-old
```python
        "demo3_control_evaluators.py",
        "evaluators.py",
```

#### EXACT F8a-P2-new
```python
        "demo3_control_evaluators.py",
        "ems_v2_decision_reader.py",
        "evaluators.py",
```

#### EXACT F8a-P3-old
```python
    assert len(_OUTSIDE_GLOB_ROUTING_EXEMPTIONS) == 10
```

#### EXACT F8a-P3-new
```python
    assert len(_OUTSIDE_GLOB_ROUTING_EXEMPTIONS) == 11
```

#### EXACT F8a-P-diff
```diff
--- a/tests/test_demo1a_profile_boundaries.py
+++ b/tests/test_demo1a_profile_boundaries.py
@@ -544,6 +544,10 @@
 # test_every_emitted_outcome_is_a_chain_stop_or_the_verdict_mapping proves every outcome it emits
 # is the chain's single stop outcome under a declared code or the verdict mapping's answer for the
 # verdict the pure comparison returned. The comparison and collector modules take no exemption.
+#
+# Phase 66 (66-DIAGNOSIS.md F8a): ems_v2_decision_reader.py (61-01) carries NOT_APPLICABLE in
+# EXPECTED_RESOLUTION, a 2.0.3 applicability result that shares its name with a control outcome;
+# the module builds no control result from it. It is admitted by name, 10 -> 11.
 _OUTSIDE_GLOB_ROUTING_EXEMPTIONS: Final[frozenset[str]] = frozenset(
     {
         "aa4_github_app_launcher.py",
@@ -555,6 +559,7 @@
         "demo0_report.py",
         "demo1b_evidence_acquisition.py",
         "demo3_control_evaluators.py",
+        "ems_v2_decision_reader.py",
         "evaluators.py",
     }
 )
@@ -1050,7 +1055,7 @@
     assigner is red."""
     outside = _outside_glob_module_names()
     assert set(_fallback_bypasses(_MODULE_DIR, outside)) == _OUTSIDE_GLOB_ROUTING_EXEMPTIONS
-    assert len(_OUTSIDE_GLOB_ROUTING_EXEMPTIONS) == 10
+    assert len(_OUTSIDE_GLOB_ROUTING_EXEMPTIONS) == 11
 
 
 def test_the_module_scope_figures_are_the_measured_set() -> None:
```

## Fix F13a

- Serves: #13
- Stops proving: nothing the test proved before; the recorded counts are worktree-dependent (the manifest lists 13 untracked developer test files), and every later test node added in Phases 67-69 re-reds #13 unless that phase re-records (R66-D13).
- Pinned-file status: `PIN tests/suite_shards.json regen False wout 0 cert 0 consumption 0 base True`
- Per-file item: R66-P01
- Rehearsal verdicts: `f13a`: DELTA_DIFFERS (NODES BASE 221 RUN 235 NEW 14 FLIPS 1); `all`: DELTA_DIFFERS (NODES BASE 958 RUN 972 NEW 14 FLIPS 6)
- The figures are the real-tree read-only collect-only figures (R66-E2) with the stand-in's 14 nodes (a scoped clone collect of the stand-in file alone) added to shard-6; the fix plan re-measures with a real-tree collect at the final Phase 66 tree and STOPs if its figures differ from this text. `seconds`, `measured`, `manifest_version` and every other `files` entry are unchanged.
- R66-E4 (`a9584b4ac4`): in the clone rehearsal (runs f13a and all only) F13a also turns `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` FAILED with `untracked manifest file gained: tests/test_v66_ruled_reds.py`, the pinned consequence of an uncommitted stand-in registry file; no pin is edited, and the registry plan must show that node PASSED in the real tree with `tests/test_v66_ruled_reds.py` and its R66-03 row committed in one commit, or STOP. The f13a and all judges therefore print `DELTA_DIFFERS` with that single `DIFF changed` line; `66-02-artifacts.py e4` checks the single extra flip, the exact E line, the pre-registered NODES line and ARTIFACTS_SAME, and prints `E4_OK` (outputs in § Rehearsals).

#### EXACT F13a-S1-old
```json
  "unsharded_collected": 9387,
```

#### EXACT F13a-S1-new
```json
  "unsharded_collected": 9440,
```

#### EXACT F13a-S2-old
```json
      "collected": 46,
```

#### EXACT F13a-S2-new
```json
      "collected": 57,
```

#### EXACT F13a-S3-old
```json
      "collected": 1493,
```

#### EXACT F13a-S3-new
```json
      "collected": 1534,
```

#### EXACT F13a-S4-old
```json
      "collected": 1151,
```

#### EXACT F13a-S4-new
```json
      "collected": 1628,
```

#### EXACT F13a-S5-old
```json
      "collected": 1497,
```

#### EXACT F13a-S5-new
```json
      "collected": 1498,
```

#### EXACT F13a-S6-old
```json
        "tests/test_v61_closing_gate.py",
        "tests/test_v6_closing_gate.py",
```

#### EXACT F13a-S6-new
```json
        "tests/test_v61_closing_gate.py",
        "tests/test_v66_ruled_reds.py",
        "tests/test_v6_closing_gate.py",
```

#### EXACT F13a-S7-old
```json
      "collected": 3371,
```

#### EXACT F13a-S7-new
```json
      "collected": 3418,
```

#### EXACT F13a-S-diff
```diff
--- a/tests/suite_shards.json
+++ b/tests/suite_shards.json
@@ -1,14 +1,14 @@
 {
   "manifest_version": 1,
   "measured": true,
-  "unsharded_collected": 9387,
+  "unsharded_collected": 9440,
   "shards": [
     {
       "name": "shard-1",
       "files": [
         "tests/test_demo0_summary_mutation_kills.py"
       ],
-      "collected": 46,
+      "collected": 57,
       "seconds": 2992.53
     },
     {
@@ -62,7 +62,7 @@
         "tests/test_test_quality_ctrl026_ctrl032_ctrl060.py",
         "tests/test_test_quality_family.py"
       ],
-      "collected": 1493,
+      "collected": 1534,
       "seconds": 3296.49
     },
     {
@@ -130,7 +130,7 @@
         "tests/test_v62_closing_gate.py",
         "tests/test_v62_closing_packet.py"
       ],
-      "collected": 1151,
+      "collected": 1628,
       "seconds": 3074.73
     },
     {
@@ -186,7 +186,7 @@
         "tests/test_governance_gate_mutation_kills.py",
         "tests/test_stream_mutation_proof.py"
       ],
-      "collected": 1497,
+      "collected": 1498,
       "seconds": 3586.83
     },
     {
@@ -341,10 +341,11 @@
         "tests/test_suite_shard_phase45_measurement.py",
         "tests/test_suite_shard_six_measurement.py",
         "tests/test_v61_closing_gate.py",
+        "tests/test_v66_ruled_reds.py",
         "tests/test_v6_closing_gate.py",
         "tests/test_v6_closing_packet.py"
       ],
-      "collected": 3371,
+      "collected": 3418,
       "seconds": 2923.06
     }
   ]
```

## Fix F14a

- Serves: #14, #15
- Stops proving: that the closed v6.2 packet's Q11 code figures still describe HEAD's entry module; they are judged at the packet's own commit (`packet_commit()`). The packet itself is untouched (D64-10).
- Pinned-file status: `PIN tests/test_v62_closing_packet.py regen False wout 3 cert 0 consumption 0 base True`; `PIN tests/v62_closing_packet.py regen False wout 0 cert 0 consumption 0 base True`
- Per-file item: R66-P03 (tests/test_v62_closing_packet.py) and R66-P04 (tests/v62_closing_packet.py)
- Rehearsal verdicts: `f14a`: DELTA_DIFFERS (NODES BASE 115 RUN 115 NEW 0 FLIPS 2); `all`: DELTA_DIFFERS (NODES BASE 958 RUN 972 NEW 14 FLIPS 6)
- Two files: the render (`tests/v62_closing_packet.py`, key M) and the sweep (`tests/test_v62_closing_packet.py`, key T); neither alone turns both #14 and #15.
- Clone artifacts (R66-E3): three nodes of `tests/test_v62_closing_packet.py` are clone-environment artifacts in every clone run, unchanged by F14a: `test_every_carried_id_is_in_the_packet` (`CarryScanError: git show exited 128`), `test_the_disclosures_are_present` and `test_the_seal_and_exit_figures_equal_the_code_two_ways` (`FileNotFoundError: [WinError 2]`), all PASSED in BASE65. The clone rehearsal therefore does not show F14a against those three; F14a's fix plan must run the whole of `tests/test_v62_closing_packet.py` in the real tree before committing.
- R66-E5 (`d97f2e0f1b`): in the clone #14 fails before the comparison F14a changes (`v62_closing_gate.CarryScanError: git show exited 128` at `p.head_inputs()`: an object the scratch clone lacks), in the clone base run and in the f14a and all runs alike, so the clone cannot prove F14a's fix of #14; that fix is proven only by research's in-memory real-tree rehearsal (render bound to `packet_commit()` equals the committed packet). #14 staying FAILED with that E line is pinned as a clone artifact for f14a and all only. F14a's fix plan must show #14 PASSED in the real tree, or STOP. The f14a and all judges therefore print `DELTA_DIFFERS` with the single `DIFF flip` line for #14 (plus R66-E4's line in all); `66-02-artifacts.py accept` checks the exact ruled DIFF lines, the clone E line, the NODES line and ARTIFACTS_SAME, and prints `ACCEPT_OK`.

#### EXACT F14a-T1-old
```python
    assert p.packet_problems(text, inputs=inputs) == []
```

#### EXACT F14a-T1-new
```python
    assert p.packet_problems(text, inputs=inputs, commit=p.packet_commit()) == []
```

#### EXACT F14a-T-diff
```diff
--- a/tests/test_v62_closing_packet.py
+++ b/tests/test_v62_closing_packet.py
@@ -1346,7 +1346,7 @@
 def test_the_committed_packet_passes_every_sweep(monkeypatch: pytest.MonkeyPatch) -> None:
     text = p.committed_packet_text()
     inputs = p.head_inputs_without_carry()
-    assert p.packet_problems(text, inputs=inputs) == []
+    assert p.packet_problems(text, inputs=inputs, commit=p.packet_commit()) == []
     assert text.startswith(p.PACKET_TITLE + "\n")
     # The suite-dependent item sections and the three state-keyed sections follow the committed
     # suite state: pending before REC, rendered from the records after it (55-POSTREC-RULING.md).
```

#### EXACT F14a-M1-old
```python
        render_code_section(),
```

#### EXACT F14a-M1-new
```python
        render_code_section(packet_commit(root)),
```

#### EXACT F14a-M-diff
```diff
--- a/tests/v62_closing_packet.py
+++ b/tests/v62_closing_packet.py
@@ -1733,7 +1733,7 @@
     sections = [
         f"{PACKET_TITLE}\n\n{PACKET_OPENING}",
         render_scope_section(root),
-        render_code_section(),
+        render_code_section(packet_commit(root)),
         render_carried_section(inputs["carry_texts"], root),
         render_disclosures_section(root),
         render_item_sections(inputs),
```

## Rehearsals

Every output below is the whole stdout of its script or run (CR stripped), from the 66-02 scratch directory. Clone runs are in a `--no-hardlinks` scratch clone of PLAN_BASE overlaid with the working tree's 16 src/tests developer paths (R66-05); the clean-clone figures are measured before the overlay.

### 66-02-reuse-out.txt

```text
66-02-porc-before.txt: OK
66-02-count-before.txt: OK
66-02-diff-before.txt: OK
66-02-srctests-before.txt: OK
66-02-srcdiff-before.txt: OK
66-02-refs-before.txt: OK
66-02-vv-out.txt: OK
66-02-vv-exit.txt: OK
66-02-vv2-out.txt: OK
66-02-vv2-exit.txt: OK
66-02-clean-part-out.txt: OK
66-02-clean-part-exit.txt: OK
66-02-clone-out.txt: OK
66-02-overlay-out.txt: OK
```

### 66-02-gate-out.txt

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
PLANS 16
PROBLEMS 0
STDERR_BYTES 0
SELFTEST_LAST SELF-TEST 58/58
SELFTEST_SHA 7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091
SELFTEST_STDERR_BYTES 0
GATE_OK
```

### 66-02-extract-out.txt

```text
EXTRACTED 66-02-gate.py 06a6ee5db880d1153274016dfb44bb483ec384b3805408b7441607a72f179d7b
EXTRACTED 66-02-elines.py 13a1705d8534cc1e9e59dfa438204a096b8dd76d6382b8e93dab92e8107b8af7
EXTRACTED 66-02-pins.py 44379667bf83e06edba654238703c6d1db5491787e4ea4e8721a71f04e938a00
EXTRACTED 66-02-clone.py 8ad04c97dc461c8bb4475867b18d50397c1918eaf3f890fa750c3eea4038329e
EXTRACTED 66-02-judge.py aad45a266645dca31a065d4b1c4e0f2d930e3a7c7215eae60e769d3e5751097c
EXTRACTED 66-02-shardcount.py cc0e7a9b7b7b40c39dabdef1b53828b5d943927ae3665108a0d243edc4ea6053
EXTRACTED 66-02-standin.py 310287dd1e79b0b7610aa4a9270d2a0e6f75d422942afa7d87daccd64cfa95c4
EXTRACTED 66-02-diagcheck.py cf6eeac955368c550f266cbcb42603b00a95fe39f64f4c6114f623a0957c1146
EXTRACTED 66-02-readers.py 725ac9a2f8a729112d6bf068cf186e310ccd007ae2e760ab9f74be2cb50bb98c
EXTRACTED 66-02-applied.py 2ad26c5b4b187566ba76132ff80722c9a0d8fb0300f51979bfde06a4bf859554
EXTRACTED 66-02-recordcheck.py d373babf3dfc17311469157317f3ebde3c6f5553b96fa00eb0d2f76df12d9646
EXTRACTED 66-02-F7a-P1-old.txt e1955f3c276e0711f054999f18547d5ba160dccd3528510d79968ab4b8306fe7
EXTRACTED 66-02-F7a-P1-new.txt 5c06103cccd95f0b2fbd8d3b870cb99ec47da19f62fa198f250340806705d1b9
EXTRACTED 66-02-F7a-P2-old.txt ff39370f88f949512a62fa7f0d669932541bf14bbd5ba33262b9d1820c437f2f
EXTRACTED 66-02-F7a-P2-new.txt dc4b54399a9cbb8c498557f28c685c576ca56830edebdf745852b0068707755a
EXTRACTED 66-02-real-collect-count-want.txt 34ce64b1d80ad61b17fd1c4be6828f10d2332bcc290425ad1f36c8aed5bf1f3b
EXTRACTED 66-02-reuse.sha ba7ff839a0b08cefc3107af6276a67cbeaadf69f2090a1688bf92467484ed3b5
EXTRACTED 66-03-rulings.py 5f7b00c50b7594e23615571e33224d60666d8048882d2a391e6a46bf66879c72
EXTRACTED 66-03-questions.json 1ebcd5b79d6c433125cc69ed273db9de1cffb2214e713e3b19d83f3a53d25fce
```

### 66-02-elines-out.txt

```text
SET F 64-09-shard-1-rerun.txt OK
SET F 64-09-shard-2.txt OK
SET F 64-09-shard-3-rerun.txt OK
SET F 64-09-shard-4.txt OK
SET F 64-09-shard-5.txt OK
SET F 64-09-shard-6.txt OK
NODE #1 F E 5 sha eb7b9a66f9269b1b at tests/test_demo0_source_classifier.py:1309
NODE #2 F E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:409
NODE #3 F E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:404
NODE #4 F E 4 sha 7d9f3a1e7e374323 at tests/test_demo1a_certification_gate_record.py:1549
NODE #5 F E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:315
NODE #6 F E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:448
NODE #7 F E 2 sha 5f562526d5e868ab at tests/test_demo1a_profile_boundaries.py:1160
NODE #8 F E 5 sha 1e7d25c44fb4daef at tests/test_demo1a_profile_boundaries.py:1052
NODE #9 F E 2 sha 9df97ffb83228547 at tests/test_demo1a_readonly_proof.py:1151
NODE #10 F E 1 sha 45a32b3a6c1ec4f9 at tests/test_demo1a_readonly_proof.py:524
NODE #11 F E 1 sha 96b4444a9461a6a9 at tests/test_demo1a_readonly_proof.py:491
NODE #12 F E 4 sha f2a00d7e5fd754fb at tests/test_demo1a_reconciliation.py:750
NODE #13 F E 4 sha 72b545d58f77d1f8 at tests/test_suite_shard_partition.py:396
NODE #14 F E 4 sha 1b40f11960feb0eb at tests/test_v62_closing_packet.py:1326
NODE #15 F E 4 sha 8fe717c26926edfc at tests/test_v62_closing_packet.py:1349
SET F641 64.1-04-shard-1.txt OK
SET F641 64.1-04-shard-2.txt OK
SET F641 64.1-04-shard-3-rerun.txt OK
SET F641 64.1-04-shard-4.txt OK
SET F641 64.1-04-shard-5.txt OK
SET F641 64.1-04-shard-6.txt OK
NODE #1 F641 E 5 sha eb7b9a66f9269b1b at tests/test_demo0_source_classifier.py:1309
NODE #2 F641 E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:409
NODE #3 F641 E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:404
NODE #4 F641 E 4 sha 7d9f3a1e7e374323 at tests/test_demo1a_certification_gate_record.py:1549
NODE #5 F641 E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:315
NODE #6 F641 E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:448
NODE #7 F641 E 2 sha 5f562526d5e868ab at tests/test_demo1a_profile_boundaries.py:1160
NODE #8 F641 E 5 sha 1e7d25c44fb4daef at tests/test_demo1a_profile_boundaries.py:1052
NODE #9 F641 E 2 sha 9df97ffb83228547 at tests/test_demo1a_readonly_proof.py:1151
NODE #10 F641 E 1 sha 45a32b3a6c1ec4f9 at tests/test_demo1a_readonly_proof.py:524
NODE #11 F641 E 1 sha 96b4444a9461a6a9 at tests/test_demo1a_readonly_proof.py:491
NODE #12 F641 E 4 sha f2a00d7e5fd754fb at tests/test_demo1a_reconciliation.py:750
NODE #13 F641 E 4 sha 72b545d58f77d1f8 at tests/test_suite_shard_partition.py:396
NODE #14 F641 E 4 sha 67396ba7f22a2814 at tests/test_v62_closing_packet.py:1326
NODE #15 F641 E 4 sha 8fe717c26926edfc at tests/test_v62_closing_packet.py:1349
SET BASE65 65-03-shard-1.txt OK
SET BASE65 65-03-shard-2.txt OK
SET BASE65 65-03-shard-3.txt OK
SET BASE65 65-03-shard-4.txt OK
SET BASE65 65-03-shard-5.txt OK
SET BASE65 65-03-shard-6.txt OK
NODE #1 BASE65 E 5 sha eb7b9a66f9269b1b at tests/test_demo0_source_classifier.py:1309
NODE #2 BASE65 E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:409
NODE #3 BASE65 E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:404
NODE #4 BASE65 E 4 sha 7d9f3a1e7e374323 at tests/test_demo1a_certification_gate_record.py:1549
NODE #5 BASE65 E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:315
NODE #6 BASE65 E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:448
NODE #7 BASE65 E 2 sha 5f562526d5e868ab at tests/test_demo1a_profile_boundaries.py:1160
NODE #8 BASE65 E 5 sha 1e7d25c44fb4daef at tests/test_demo1a_profile_boundaries.py:1052
NODE #9 BASE65 E 2 sha 9df97ffb83228547 at tests/test_demo1a_readonly_proof.py:1151
NODE #10 BASE65 E 1 sha 45a32b3a6c1ec4f9 at tests/test_demo1a_readonly_proof.py:524
NODE #11 BASE65 E 1 sha 96b4444a9461a6a9 at tests/test_demo1a_readonly_proof.py:491
NODE #12 BASE65 E 4 sha f2a00d7e5fd754fb at tests/test_demo1a_reconciliation.py:750
NODE #13 BASE65 E 4 sha 72b545d58f77d1f8 at tests/test_suite_shard_partition.py:396
NODE #14 BASE65 E 4 sha 67396ba7f22a2814 at tests/test_v62_closing_packet.py:1326
NODE #15 BASE65 E 4 sha 8fe717c26926edfc at tests/test_v62_closing_packet.py:1349
SET FRESH 15-out.txt OK
NODE #1 FRESH E 5 sha eb7b9a66f9269b1b at tests/test_demo0_source_classifier.py:1309
NODE #2 FRESH E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:409
NODE #3 FRESH E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:404
NODE #4 FRESH E 4 sha 7d9f3a1e7e374323 at tests/test_demo1a_certification_gate_record.py:1549
NODE #5 FRESH E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:315
NODE #6 FRESH E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:448
NODE #7 FRESH E 2 sha 5f562526d5e868ab at tests/test_demo1a_profile_boundaries.py:1160
NODE #8 FRESH E 5 sha 1e7d25c44fb4daef at tests/test_demo1a_profile_boundaries.py:1052
NODE #9 FRESH E 2 sha 9df97ffb83228547 at tests/test_demo1a_readonly_proof.py:1151
NODE #10 FRESH E 1 sha 45a32b3a6c1ec4f9 at tests/test_demo1a_readonly_proof.py:524
NODE #11 FRESH E 1 sha 96b4444a9461a6a9 at tests/test_demo1a_readonly_proof.py:491
NODE #12 FRESH E 4 sha f2a00d7e5fd754fb at tests/test_demo1a_reconciliation.py:750
NODE #13 FRESH E 4 sha 72b545d58f77d1f8 at tests/test_suite_shard_partition.py:396
NODE #14 FRESH E 4 sha 67396ba7f22a2814 at tests/test_v62_closing_packet.py:1326
NODE #15 FRESH E 4 sha 8fe717c26926edfc at tests/test_v62_closing_packet.py:1349
AGREE #1 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #2 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #3 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #4 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #5 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #6 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #7 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #8 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #9 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #10 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #11 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #12 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #13 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #14 with-BASE65 ['BASE65', 'F641', 'FRESH']
AGREE #15 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
ELINES_OK
```

### 66-02-pins-out.txt

```text
CANDIDATES 15
PIN tests/suite_shards.json regen False wout 0 cert 0 consumption 0 base True
PIN tests/test_demo1a_profile_boundaries.py regen False wout 0 cert 0 consumption 1 base True
PIN tests/test_v62_closing_packet.py regen False wout 3 cert 0 consumption 0 base True
PIN tests/v62_closing_packet.py regen False wout 0 cert 0 consumption 0 base True
PIN tests/test_demo1a_certification_gate_record.py regen False wout 0 cert 0 consumption 0 base True
PIN tests/test_v66_ruled_reds.py regen False wout 0 cert 0 consumption 0 base False
PINS_LISTED 6
PINS_OK
```

### 66-02-readers-out.txt

```text
SET G files 11 nodes 599 failed 1 :: tests/test_demo1a_certification.py tests/test_demo1a_certification_gate_record.py tests/test_demo1a_phase28_governance.py tests/test_demo1a_w1_gate_record.py tests/test_demo1b_acceptance_gate_record.py tests/test_demo1b_consumption_record.py tests/test_demo1b_go_no_go_gate_record.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_review_gate_record.py tests/test_suite_shard_six_tools.py
SET P files 7 nodes 150 failed 2 :: tests/test_demo1a_control_collectors.py tests/test_demo1a_control_evaluators.py tests/test_demo1a_profile_boundaries.py tests/test_demo1b_consumption_record.py tests/test_demo1b_contracts.py tests/test_demo3_fixture_run_launcher.py tests/test_demo3_module_surface.py
SET V files 3 nodes 115 failed 2 :: tests/test_v61_closing_packet.py tests/test_v62_closing_packet.py tests/test_v6_closing_packet.py
SET S files 10 nodes 221 failed 3 :: tests/test_demo3_debt_pins.py tests/test_demo3_debt_suite_measurement.py tests/test_suite_shard_completeness.py tests/test_suite_shard_partition.py tests/test_suite_shard_phase45_measurement.py tests/test_suite_shard_signed_list.py tests/test_suite_shard_six_measurement.py tests/test_suite_shard_six_tools.py tests/test_v61_closing_packet.py tests/test_v62_closing_packet.py
SET ALL files 28 nodes 958 failed 6 :: tests/test_demo1a_certification.py tests/test_demo1a_certification_gate_record.py tests/test_demo1a_control_collectors.py tests/test_demo1a_control_evaluators.py tests/test_demo1a_phase28_governance.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_w1_gate_record.py tests/test_demo1b_acceptance_gate_record.py tests/test_demo1b_consumption_record.py tests/test_demo1b_contracts.py tests/test_demo1b_go_no_go_gate_record.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_review_gate_record.py tests/test_demo3_debt_pins.py tests/test_demo3_debt_suite_measurement.py tests/test_demo3_fixture_run_launcher.py tests/test_demo3_module_surface.py tests/test_lint_line_length_regression.py tests/test_suite_shard_completeness.py tests/test_suite_shard_partition.py tests/test_suite_shard_phase45_measurement.py tests/test_suite_shard_signed_list.py tests/test_suite_shard_six_measurement.py tests/test_suite_shard_six_tools.py tests/test_v61_closing_packet.py tests/test_v62_closing_packet.py tests/test_v6_closing_packet.py
READERS_OK
```

### 66-02-real-collect-count.txt

```text
SHARD shard-1 57 recorded 46
SHARD shard-2 1534 recorded 1493
SHARD shard-3 1628 recorded 1151
SHARD shard-4 1498 recorded 1497
SHARD shard-5 1305 recorded 1305
SHARD shard-6 3404 recorded 3371
TOTAL 9426 recorded 9387
COLLECTED_LINE 9426
SHARDCOUNT_OK
```

### 66-02-cloneneg-out.txt

```text
CLONE_REFUSED dest inside the repository, existing, or beside an ems entry C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\scratchpad\66-02\66-02-neg\c
CLONE_REFUSED dest inside the repository, existing, or beside an ems entry C:\temp\standars\hayes-verify\.planning\x
```

### 66-02-clone-out.txt

```text
CLONE 66-02-clone HEAD e483914eb896b50476f0d31289e36396a99b4a3f
CLONE_OK
EXIT 0
```

### 66-02-overlay-out.txt

```text
OVERLAY M tests/demo3_run_request_draft.py 124adcc7c0cf71407fab8dc1d4ab64decbb0d6ce8f7df7ac551ae9ebf11b2e05
OVERLAY ?? src/hayes_verify/evaluator_families/__init__.py e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
OVERLAY ?? src/hayes_verify/evaluator_families/dependency_supply_chain.py 9b03ff59750d20f393b27e1459d51ef1d7ceffc0f38a4bc07067fa15beeac97a
OVERLAY ?? src/hayes_verify/evaluator_families/documentation_governance.py 9cb68e79f37083253eb7e79df9909605c32cca3ee5944cf500f880ec3e25c87b
OVERLAY ?? src/hayes_verify/evaluator_families/github_branch_policy.py 92572abf472ac41ed551b476e689f3b17314b786b45bf66b331eab4c608ee5b3
OVERLAY ?? src/hayes_verify/evaluator_families/github_security_configuration.py 4e107513f0b2da4a946fa12072da713d01572293a7c60f603dad61b901bed650
OVERLAY ?? src/hayes_verify/evaluator_families/github_security_monitoring.py 9fa3bdddeeb60c43f1dda1db96df290a829a7b91c280b4cb99fdb1c86e5e7f82
OVERLAY ?? src/hayes_verify/evaluator_families/github_workflow_ci.py bd930c539a712e1c7f4a756fd38d94443c6ae4b19b41c9f5c8aa8cba9e364110
OVERLAY ?? src/hayes_verify/evaluator_families/release_integrity.py 00fbe043ea5dde83194f1f340900f2c188f097cad77aae18d21b44e39da3f986
OVERLAY ?? src/hayes_verify/evaluator_families/repository_filesystem.py a9da11dec635a7ee0c07848d38d6d00861d5f3baf195407b9830b48dc423a803
OVERLAY ?? src/hayes_verify/evaluator_families/test_quality.py 054b6cbf020e6c6db2ddcb5eb67fc4be4652aa86d00c1aa1a2aedfb878c484b4
OVERLAY ?? src/hayes_verify/evaluator_registry.py 9fa40a8010dfccb487791e1a9759875d73fd88dd5f2a0c195a831db1f5de03d0
OVERLAY ?? tests/test_dependency_supply_chain_family.py 8d63476be46f052ed37e420e8917a5fef1578e355d854b73cd5511a256aa63cf
OVERLAY ?? tests/test_documentation_governance_family.py 3133f53aeea92862c64810b088b962da2c9a294c58e1caf8c1b3c359b3009a56
OVERLAY ?? tests/test_evaluator_registry.py a3f906298671c88b8e039f4eed35afd1e7f07fadc68066574b9d84debc56828b
OVERLAY ?? tests/test_github_branch_policy_family.py e9a38e9b1e1639342dad90b089ed0b1d72d6024e732b9c4a4558ed3f3c3e61d9
OVERLAY ?? tests/test_github_security_monitoring_family.py db50d1c9ca0eac428f076a9ff08c94c83c23c700162aeeec4e5a563599512d02
OVERLAY ?? tests/test_github_workflow_ci_ctrl030_ctrl039.py 5ee3a8fac215593946da8a7ed926bc87ab557305808ef103d05f120f90afae9e
OVERLAY ?? tests/test_github_workflow_ci_family.py 81fbf39974c6abaa8cdce48dc9fe88524c567e7c05bee045e98d5a16d05eadf0
OVERLAY ?? tests/test_release_integrity_family.py 5c1ba77cd746f2c75776224fcd3f23b93fa884f6dba9505939a12742897d74ff
OVERLAY ?? tests/test_repository_filesystem_ctrl011_ctrl017.py 6611663d2b003114e1ba67eb4f04e8dde261113da47e99f64fdd967a2579f825
OVERLAY ?? tests/test_repository_filesystem_family.py f553131b29ecd7eeaddab730080afe0e067c41d6b1fe9f53c9a4be76653a7261
OVERLAY ?? tests/test_repository_filesystem_registry_promotion.py 103d444ea1e1688cc2abb215d5ba3bade562af287b914fe17a54fa1388757a38
OVERLAY ?? tests/test_test_quality_ctrl026_ctrl032_ctrl060.py 2d628fdafc69d3043e684b147336a615a00c5794348c2778d967d3b462295241
OVERLAY ?? tests/test_test_quality_family.py e3e139bb1641e16ca8e01ea0145b1795e5b62ad751602d726360f1da70aace0d
OVERLAY 66-02-clone 25
OVERLAY_OK
```

### 66-02-check-out.txt

```text
CHECK 66-02-clone HEAD e483914eb896b50476f0d31289e36396a99b4a3f OVERLAY 25
CHECK_OK
```

### 66-02-strip-out.txt

```text
STRIP_OK
```

### 66-02-clean-collect-count.txt

```text
SHARD shard-1 57 recorded 46
SHARD shard-2 1524 recorded 1493
SHARD shard-3 1624 recorded 1151
SHARD shard-4 1495 recorded 1497
SHARD shard-5 1273 recorded 1305
SHARD shard-6 3387 recorded 3371
TOTAL 9360 recorded 9387
COLLECTED_LINE 9360
SHARDCOUNT_OK
```

### 66-02-overlay2-out.txt

```text
OVERLAY M tests/demo3_run_request_draft.py 124adcc7c0cf71407fab8dc1d4ab64decbb0d6ce8f7df7ac551ae9ebf11b2e05
OVERLAY ?? src/hayes_verify/evaluator_families/__init__.py e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
OVERLAY ?? src/hayes_verify/evaluator_families/dependency_supply_chain.py 9b03ff59750d20f393b27e1459d51ef1d7ceffc0f38a4bc07067fa15beeac97a
OVERLAY ?? src/hayes_verify/evaluator_families/documentation_governance.py 9cb68e79f37083253eb7e79df9909605c32cca3ee5944cf500f880ec3e25c87b
OVERLAY ?? src/hayes_verify/evaluator_families/github_branch_policy.py 92572abf472ac41ed551b476e689f3b17314b786b45bf66b331eab4c608ee5b3
OVERLAY ?? src/hayes_verify/evaluator_families/github_security_configuration.py 4e107513f0b2da4a946fa12072da713d01572293a7c60f603dad61b901bed650
OVERLAY ?? src/hayes_verify/evaluator_families/github_security_monitoring.py 9fa3bdddeeb60c43f1dda1db96df290a829a7b91c280b4cb99fdb1c86e5e7f82
OVERLAY ?? src/hayes_verify/evaluator_families/github_workflow_ci.py bd930c539a712e1c7f4a756fd38d94443c6ae4b19b41c9f5c8aa8cba9e364110
OVERLAY ?? src/hayes_verify/evaluator_families/release_integrity.py 00fbe043ea5dde83194f1f340900f2c188f097cad77aae18d21b44e39da3f986
OVERLAY ?? src/hayes_verify/evaluator_families/repository_filesystem.py a9da11dec635a7ee0c07848d38d6d00861d5f3baf195407b9830b48dc423a803
OVERLAY ?? src/hayes_verify/evaluator_families/test_quality.py 054b6cbf020e6c6db2ddcb5eb67fc4be4652aa86d00c1aa1a2aedfb878c484b4
OVERLAY ?? src/hayes_verify/evaluator_registry.py 9fa40a8010dfccb487791e1a9759875d73fd88dd5f2a0c195a831db1f5de03d0
OVERLAY ?? tests/test_dependency_supply_chain_family.py 8d63476be46f052ed37e420e8917a5fef1578e355d854b73cd5511a256aa63cf
OVERLAY ?? tests/test_documentation_governance_family.py 3133f53aeea92862c64810b088b962da2c9a294c58e1caf8c1b3c359b3009a56
OVERLAY ?? tests/test_evaluator_registry.py a3f906298671c88b8e039f4eed35afd1e7f07fadc68066574b9d84debc56828b
OVERLAY ?? tests/test_github_branch_policy_family.py e9a38e9b1e1639342dad90b089ed0b1d72d6024e732b9c4a4558ed3f3c3e61d9
OVERLAY ?? tests/test_github_security_monitoring_family.py db50d1c9ca0eac428f076a9ff08c94c83c23c700162aeeec4e5a563599512d02
OVERLAY ?? tests/test_github_workflow_ci_ctrl030_ctrl039.py 5ee3a8fac215593946da8a7ed926bc87ab557305808ef103d05f120f90afae9e
OVERLAY ?? tests/test_github_workflow_ci_family.py 81fbf39974c6abaa8cdce48dc9fe88524c567e7c05bee045e98d5a16d05eadf0
OVERLAY ?? tests/test_release_integrity_family.py 5c1ba77cd746f2c75776224fcd3f23b93fa884f6dba9505939a12742897d74ff
OVERLAY ?? tests/test_repository_filesystem_ctrl011_ctrl017.py 6611663d2b003114e1ba67eb4f04e8dde261113da47e99f64fdd967a2579f825
OVERLAY ?? tests/test_repository_filesystem_family.py f553131b29ecd7eeaddab730080afe0e067c41d6b1fe9f53c9a4be76653a7261
OVERLAY ?? tests/test_repository_filesystem_registry_promotion.py 103d444ea1e1688cc2abb215d5ba3bade562af287b914fe17a54fa1388757a38
OVERLAY ?? tests/test_test_quality_ctrl026_ctrl032_ctrl060.py 2d628fdafc69d3043e684b147336a615a00c5794348c2778d967d3b462295241
OVERLAY ?? tests/test_test_quality_family.py e3e139bb1641e16ca8e01ea0145b1795e5b62ad751602d726360f1da70aace0d
OVERLAY 66-02-clone 25
OVERLAY_OK
```

### 66-02-check2-out.txt

```text
CHECK 66-02-clone HEAD e483914eb896b50476f0d31289e36396a99b4a3f OVERLAY 25
CHECK_OK
```

### 66-02-overlay-collect-count.txt

```text
SHARD shard-1 57 recorded 46
SHARD shard-2 1534 recorded 1493
SHARD shard-3 1628 recorded 1151
SHARD shard-4 1498 recorded 1497
SHARD shard-5 1285 recorded 1305
SHARD shard-6 3404 recorded 3371
TOTAL 9406 recorded 9387
COLLECTED_LINE 9406
SHARDCOUNT_OK
```

### 66-02-rundir-out.txt

```text
RUNDIR_KEY run_directory evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698
RUNDIR_MADE evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/STAND_IN.txt
RUNDIR_OK
```

### 66-02-base-judge.txt

```text
SUMMARY 66-02-base-out.txt 40 failed, 906 passed, 12 errors in 651.61s (0:10:51)
DIFF tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin BASE65 PASSED RUN FAILED
DIFF tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json] BASE65 None RUN PASSED
DIFF tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json] BASE65 PASSED RUN None
DIFF tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path BASE65 PASSED RUN FAILED
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing BASE65 PASSED RUN ERROR
DIFF tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet BASE65 PASSED RUN FAILED
DIFF tests/test_v62_closing_packet.py::test_the_disclosures_are_present BASE65 PASSED RUN FAILED
DIFF tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_a_later_value_change_moves_no_independent_route BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_each_phase_success_criterion_cites_its_tests BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_from_k_on_the_packet_is_evaluated_at_k_alone BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_k_values_are_bound_to_ks_own_tree BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_one_figure_command_of_each_kind_reproduces_its_value BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_py_and_gate_values_are_bound_to_this_repository BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_py_and_gate_values_recompute_from_the_committed_blobs BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_service_figures_are_derived_by_code BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_frozen_subprocesses_load_no_network_module BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_packet_states_the_claim_sweep_limits BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_packet_states_the_number_sweep_limits BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_round_two_routes_around_the_number_sweep_are_closed BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_service_figures_are_read_at_k_alone BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures BASE65 PASSED RUN FAILED
NODES BASE65 958 RUN 958
ARTIFACTS 48
```

### 66-02-artifacts-pin-out.txt

```text
ARTIFACTS 48 0293180f02d05fa735ed8a2e6c237b1c060c55bd987f4647cf3b1efe99821916
ARTIFACTS_PINNED
```

### 66-02-artifacts.txt

```text
tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin	PASSED	FAILED
tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json]	None	PASSED
tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json]	PASSED	None
tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path	PASSED	FAILED
tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing	PASSED	ERROR
tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet	PASSED	FAILED
tests/test_v62_closing_packet.py::test_the_disclosures_are_present	PASSED	FAILED
tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways	PASSED	FAILED
tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value	PASSED	FAILED
tests/test_v6_closing_packet.py::test_a_later_value_change_moves_no_independent_route	PASSED	FAILED
tests/test_v6_closing_packet.py::test_each_phase_success_criterion_cites_its_tests	PASSED	FAILED
tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source	PASSED	FAILED
tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section	PASSED	FAILED
tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source	PASSED	FAILED
tests/test_v6_closing_packet.py::test_from_k_on_the_packet_is_evaluated_at_k_alone	PASSED	FAILED
tests/test_v6_closing_packet.py::test_k_values_are_bound_to_ks_own_tree	PASSED	FAILED
tests/test_v6_closing_packet.py::test_one_figure_command_of_each_kind_reproduces_its_value	PASSED	FAILED
tests/test_v6_closing_packet.py::test_py_and_gate_values_are_bound_to_this_repository	PASSED	FAILED
tests/test_v6_closing_packet.py::test_py_and_gate_values_recompute_from_the_committed_blobs	PASSED	FAILED
tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output	PASSED	FAILED
tests/test_v6_closing_packet.py::test_service_figures_are_derived_by_code	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_frozen_subprocesses_load_no_network_module	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_packet_states_the_claim_sweep_limits	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_packet_states_the_number_sweep_limits	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_round_two_routes_around_the_number_sweep_are_closed	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_service_figures_are_read_at_k_alone	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures	PASSED	FAILED
```

### 66-02-standin-collect-out.txt

```text
HAYES_VERIFY_FILE C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/d4b6a969-7d4e-4ddf-aac1-3c99d7089c67/scratchpad/66-02/66-02-clone/src/hayes_verify/__init__.py
tests/test_v66_ruled_reds.py::test_stand_in_node[0]
tests/test_v66_ruled_reds.py::test_stand_in_node[1]
tests/test_v66_ruled_reds.py::test_stand_in_node[2]
tests/test_v66_ruled_reds.py::test_stand_in_node[3]
tests/test_v66_ruled_reds.py::test_stand_in_node[4]
tests/test_v66_ruled_reds.py::test_stand_in_node[5]
tests/test_v66_ruled_reds.py::test_stand_in_node[6]
tests/test_v66_ruled_reds.py::test_stand_in_node[7]
tests/test_v66_ruled_reds.py::test_stand_in_node[8]
tests/test_v66_ruled_reds.py::test_stand_in_node[9]
tests/test_v66_ruled_reds.py::test_stand_in_node[10]
tests/test_v66_ruled_reds.py::test_stand_in_node[11]
tests/test_v66_ruled_reds.py::test_stand_in_node[12]
tests/test_v66_ruled_reds.py::test_stand_in_node[13]

14 tests collected in 0.09s
```

### 66-02-f4a-apply-out.txt

```text
APPLIED F4a tests/test_demo1a_certification_gate_record.py 4432b672088a5491e75da0a85c8dc6dfeac6d88c0af26cdfed6db9f322f9c3c7
APPLY_OK
```

### 66-02-f4a-judge.txt

```text
SUMMARY 66-02-f4a-base.txt 2 failed, 597 passed in 0.00s
SUMMARY 66-02-f4a-out.txt 1 failed, 598 passed in 166.85s (0:02:46)
NODES BASE 599 RUN 599 NEW 0 FLIPS 1
DELTA_OK
```

### 66-02-f4a-artcheck.txt

```text
ARTIFACT SAME tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin pinned FAILED run FAILED
ARTIFACTS_SAME
```

### 66-02-f4a-neg-apply-out.txt

```text
APPLIED F4a tests/test_demo1a_certification_gate_record.py 4432b672088a5491e75da0a85c8dc6dfeac6d88c0af26cdfed6db9f322f9c3c7
APPLY_OK
```

### 66-02-f4a-neg-judge.txt

```text
SUMMARY 66-02-f4a-neg-base.txt 2 failed, 597 passed in 0.00s
SUMMARY 66-02-f4a-neg-out.txt 2 failed, 597 passed in 169.55s (0:02:49)
NODES BASE 599 RUN 599 NEW 0 FLIPS 0
DELTA_OK
```

### 66-02-f4a-neg-artcheck.txt

```text
ARTIFACT SAME tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin pinned FAILED run FAILED
ARTIFACTS_SAME
```

### 66-02-f7a-apply-out.txt

```text
APPLIED F7a tests/test_demo1a_profile_boundaries.py 69141d4f7de7f3aa0448b7ef47fbf962cb0c8e720468ec37a4e4dddc25f796f1
APPLY_OK
```

### 66-02-f7a-judge.txt

```text
SUMMARY 66-02-f7a-base.txt 3 failed, 135 passed, 12 error in 0.00s
SUMMARY 66-02-f7a-out.txt 2 failed, 136 passed, 12 errors in 56.00s
NODES BASE 150 RUN 150 NEW 0 FLIPS 1
DELTA_OK
```

### 66-02-f7a-artcheck.txt

```text
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json] pinned PASSED run PASSED
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json] pinned None run None
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing pinned ERROR run ERROR
ARTIFACTS_SAME
```

### 66-02-f8a-apply-out.txt

```text
APPLIED F8a tests/test_demo1a_profile_boundaries.py 76db92c65791ef759c0ba3a896e2af9424a4e461fb513b3c48a1b7c47736da55
APPLY_OK
```

### 66-02-f8a-judge.txt

```text
SUMMARY 66-02-f8a-base.txt 3 failed, 135 passed, 12 error in 0.00s
SUMMARY 66-02-f8a-out.txt 2 failed, 136 passed, 12 errors in 54.66s
NODES BASE 150 RUN 150 NEW 0 FLIPS 1
DELTA_OK
```

### 66-02-f8a-artcheck.txt

```text
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json] pinned PASSED run PASSED
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json] pinned None run None
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing pinned ERROR run ERROR
ARTIFACTS_SAME
```

### 66-02-f78-apply-out.txt

```text
APPLIED F7a+F8a tests/test_demo1a_profile_boundaries.py c6650bc76aa8e70cbac6f02cc96703fa2a3b668feeb48ff0981b88efaf9ca4cf
APPLY_OK
```

### 66-02-f78-judge.txt

```text
SUMMARY 66-02-f78-base.txt 3 failed, 135 passed, 12 error in 0.00s
SUMMARY 66-02-f78-out.txt 1 failed, 137 passed, 12 errors in 54.59s
NODES BASE 150 RUN 150 NEW 0 FLIPS 2
DELTA_OK
```

### 66-02-f78-artcheck.txt

```text
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json] pinned PASSED run PASSED
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json] pinned None run None
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing pinned ERROR run ERROR
ARTIFACTS_SAME
```

### 66-02-f13a-apply-out.txt

```text
APPLIED F13a tests/suite_shards.json 053e0e5b1b077822a632b566e7f5b246fbeecec5bc6113a5d1412cb2ce2d0c16
APPLY_OK
```

### 66-02-f13a-judge.txt

```text
SUMMARY 66-02-f13a-base.txt 6 failed, 215 passed in 0.00s
SUMMARY 66-02-f13a-out.txt 6 failed, 229 passed in 358.28s (0:05:58)
DIFF changed tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned PASSED -> FAILED
NODES BASE 221 RUN 235 NEW 14 FLIPS 1
DELTA_DIFFERS
```

### 66-02-f13a-artcheck.txt

```text
ARTIFACT SAME tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_disclosures_are_present pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways pinned FAILED run FAILED
ARTIFACTS_SAME
```

### 66-02-f14a-apply-out.txt

```text
APPLIED F14a tests/test_v62_closing_packet.py 3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04
APPLIED F14a tests/v62_closing_packet.py 16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18
APPLY_OK
```

### 66-02-f14a-judge.txt

```text
SUMMARY 66-02-f14a-base.txt 34 failed, 81 passed in 0.00s
SUMMARY 66-02-f14a-out.txt 33 failed, 82 passed in 404.29s (0:06:44)
DIFF flip tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs BASE FAILED RUN FAILED
NODES BASE 115 RUN 115 NEW 0 FLIPS 2
DELTA_DIFFERS
```

### 66-02-f14a-artcheck.txt

```text
ARTIFACT SAME tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_disclosures_are_present pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_a_later_value_change_moves_no_independent_route pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_each_phase_success_criterion_cites_its_tests pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_from_k_on_the_packet_is_evaluated_at_k_alone pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_k_values_are_bound_to_ks_own_tree pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_one_figure_command_of_each_kind_reproduces_its_value pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_py_and_gate_values_are_bound_to_this_repository pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_py_and_gate_values_recompute_from_the_committed_blobs pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_service_figures_are_derived_by_code pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_frozen_subprocesses_load_no_network_module pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_states_the_claim_sweep_limits pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_states_the_number_sweep_limits pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_round_two_routes_around_the_number_sweep_are_closed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_service_figures_are_read_at_k_alone pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures pinned FAILED run FAILED
ARTIFACTS_SAME
```

### 66-02-all-apply-out.txt

```text
APPLIED F4a tests/test_demo1a_certification_gate_record.py 4432b672088a5491e75da0a85c8dc6dfeac6d88c0af26cdfed6db9f322f9c3c7
APPLIED F7a+F8a tests/test_demo1a_profile_boundaries.py c6650bc76aa8e70cbac6f02cc96703fa2a3b668feeb48ff0981b88efaf9ca4cf
APPLIED F13a tests/suite_shards.json 053e0e5b1b077822a632b566e7f5b246fbeecec5bc6113a5d1412cb2ce2d0c16
APPLIED F14a tests/test_v62_closing_packet.py 3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04
APPLIED F14a tests/v62_closing_packet.py 16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18
APPLY_OK
```

### 66-02-all-judge.txt

```text
SUMMARY 66-02-all-base.txt 40 failed, 906 passed, 12 error in 0.00s
SUMMARY 66-02-all-out.txt 36 failed, 924 passed, 12 errors in 658.27s (0:10:58)
DIFF flip tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs BASE FAILED RUN FAILED
DIFF changed tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned PASSED -> FAILED
NODES BASE 958 RUN 972 NEW 14 FLIPS 6
DELTA_DIFFERS
```

### 66-02-all-artcheck.txt

```text
ARTIFACT SAME tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin pinned FAILED run FAILED
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json] pinned PASSED run PASSED
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json] pinned None run None
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_disclosures_are_present pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_a_later_value_change_moves_no_independent_route pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_each_phase_success_criterion_cites_its_tests pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_from_k_on_the_packet_is_evaluated_at_k_alone pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_k_values_are_bound_to_ks_own_tree pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_one_figure_command_of_each_kind_reproduces_its_value pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_py_and_gate_values_are_bound_to_this_repository pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_py_and_gate_values_recompute_from_the_committed_blobs pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_service_figures_are_derived_by_code pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_frozen_subprocesses_load_no_network_module pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_states_the_claim_sweep_limits pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_states_the_number_sweep_limits pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_round_two_routes_around_the_number_sweep_are_closed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_service_figures_are_read_at_k_alone pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures pinned FAILED run FAILED
ARTIFACTS_SAME
```

### 66-02-f13a-e4.txt

```text
E4 f13a single extra flip OK
E4 f13a NODES line OK
E4 f13a E line OK
E4 f13a artifacts OK
E4 f13a FAILED line OK
E4_OK
```

### 66-02-f14a-e5.txt

```text
ACCEPT f14a DIFF lines exactly the ruled ones OK
ACCEPT f14a NODES line OK
ACCEPT f14a artifacts OK
ACCEPT f14a E5 E line OK
ACCEPT_OK
```

### 66-02-all-accept.txt

```text
ACCEPT all DIFF lines exactly the ruled ones OK
ACCEPT all NODES line OK
ACCEPT all artifacts OK
ACCEPT all E4 E line OK
ACCEPT all E5 E line OK
ACCEPT_OK
```

### 66-02-e4neg-out.txt

```text
ACCEPT_REFUSED run f7a
E4_REFUSED run f14a is not f13a or all
ACCEPT f14a DIFF lines exactly the ruled ones OK
ACCEPT f14a NODES line BAD
ACCEPT f14a artifacts OK
ACCEPT f14a E5 E line OK
ACCEPT_REFUSED
```

### 66-02-audit.txt

```text
AUDIT #4 MATCH_EXCEPT_CLONE_ROOT_PATH clone-E 4 base65-E 4 runs f4a:no-failure-block f4a-neg:other
AUDIT #7 MATCH clone-E 2 base65-E 2 runs f7a:no-failure-block f78:no-failure-block
AUDIT #8 MATCH clone-E 5 base65-E 5 runs f8a:no-failure-block f78:no-failure-block
AUDIT #13 MATCH clone-E 4 base65-E 4 runs f13a:no-failure-block
AUDIT #14 DIFFERS clone-E 1 base65-E 4 runs f14a:same-as-clone-base
AUDIT #15 MATCH clone-E 4 base65-E 4 runs f14a:no-failure-block

--- #4 tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
clone base E lines:
E           AssertionError: evidence/demo1a_runs
E           assert not True
E            +  where True = exists()
E            +    where exists = (WindowsPath('C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/d4b6a969-7d4e-4ddf-aac1-3c99d7089c67/scratchpad/66-02/66-02-clone') / 'evidence/demo1a_runs').exists
BASE65 E lines:
E           AssertionError: evidence/demo1a_runs
E           assert not True
E            +  where True = exists()
E            +    where exists = (WindowsPath('C:/temp/standars/hayes-verify') / 'evidence/demo1a_runs').exists
--- #7 tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set
clone base E lines:
E       AssertionError: assert 62 == 60
E        +  where 62 = len({'aa4_evidence_contract.py', 'aa4_fixture_evidence_provider.py', 'aa4_git_object_provider.py', 'aa4_github_app_launcher.py', 'aa4_live_runtime.py', 'aa4_real_evidence.py', ...})
BASE65 E lines:
E       AssertionError: assert 62 == 60
E        +  where 62 = len({'aa4_evidence_contract.py', 'aa4_fixture_evidence_provider.py', 'aa4_git_object_provider.py', 'aa4_github_app_launcher.py', 'aa4_live_runtime.py', 'aa4_real_evidence.py', ...})
--- #8 tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set
clone base E lines:
E       AssertionError: assert {'aa4_github_...trix.py', ...} == frozenset({'a...rix.py', ...})
E         
E         Extra items in the left set:
E         'ems_v2_decision_reader.py'
E         Use -v to get more diff
BASE65 E lines:
E       AssertionError: assert {'aa4_github_...trix.py', ...} == frozenset({'a...rix.py', ...})
E         
E         Extra items in the left set:
E         'ems_v2_decision_reader.py'
E         Use -v to get more diff
--- #13 tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor
clone base E lines:
E       AssertionError: assert ['shard count...63, not 9387'] == []
E         
E         Left contains one more item: 'shard counts sum to 8863, not 9387'
E         Use -v to get more diff
BASE65 E lines:
E       AssertionError: assert ['shard count...63, not 9387'] == []
E         
E         Left contains one more item: 'shard counts sum to 8863, not 9387'
E         Use -v to get more diff
--- #14 tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs
clone base E lines:
E           v62_closing_gate.CarryScanError: git show exited 128
BASE65 E lines:
E       AssertionError: assert b'# Phase 55 ...N-RECORD.**\n' == b'# Phase 55 ...N-RECORD.**\n'
E         
E         At index 2006 diff: b'2' != b'e'
E         Use -v to get more diff
--- #15 tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep
clone base E lines:
E       AssertionError: assert ['code: code ...ed from HEAD'] == []
E         
E         Left contains 2 more items, first extra item: 'code: code figure exit_codes: the packet holds 1 line(s) for it, not exactly the line computed from HEAD'
E         Use -v to get more diff
BASE65 E lines:
E       AssertionError: assert ['code: code ...ed from HEAD'] == []
E         
E         Left contains 2 more items, first extra item: 'code: code figure exit_codes: the packet holds 1 line(s) for it, not exactly the line computed from HEAD'
E         Use -v to get more diff
```

### 66-02-overlay-collect2-count.txt

```text
SHARD shard-1 57 recorded 46
SHARD shard-2 1534 recorded 1493
SHARD shard-3 1628 recorded 1151
SHARD shard-4 1498 recorded 1497
SHARD shard-5 1285 recorded 1305
SHARD shard-6 3404 recorded 3371
TOTAL 9406 recorded 9387
COLLECTED_LINE 9406
SHARDCOUNT_OK
```

### 66-02-ruff-out.txt

```text
All checks passed!
```

### 66-02-ruff-rc.txt

```text
RUFF_RC=0
```

### 66-02-applied-out.txt

```text
MATCH 66-02-all-apply-out.txt F4a tests/test_demo1a_certification_gate_record.py OK
MATCH 66-02-all-apply-out.txt F7a+F8a tests/test_demo1a_profile_boundaries.py OK
MATCH 66-02-all-apply-out.txt F13a tests/suite_shards.json OK
MATCH 66-02-all-apply-out.txt F14a tests/test_v62_closing_packet.py OK
MATCH 66-02-all-apply-out.txt F14a tests/v62_closing_packet.py OK
MATCH 66-02-f13a-apply-out.txt F13a tests/suite_shards.json OK
MATCH 66-02-f14a-apply-out.txt F14a tests/test_v62_closing_packet.py OK
MATCH 66-02-f14a-apply-out.txt F14a tests/v62_closing_packet.py OK
MATCH 66-02-f4a-apply-out.txt F4a tests/test_demo1a_certification_gate_record.py OK
MATCH 66-02-f4a-neg-apply-out.txt F4a tests/test_demo1a_certification_gate_record.py OK
MATCH 66-02-f78-apply-out.txt F7a+F8a tests/test_demo1a_profile_boundaries.py OK
MATCH 66-02-f7a-apply-out.txt F7a tests/test_demo1a_profile_boundaries.py OK
MATCH 66-02-f8a-apply-out.txt F8a tests/test_demo1a_profile_boundaries.py OK
COMBINED_SEEN 2
APPLIED_OK
```

### 66-02-fillcheck-out.txt

```text
FILLCHECK real FILL_OK
FILLCHECK one-line FILL_REFUSED
FILLCHECK unfenced FILL_REFUSED
FILLCHECK outside-section FILL_REFUSED
FILLCHECK_OK
```

### 66-02-rehearse-out.txt

```text
MIX all-fix DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 6 REBASELINED 9 OTHER 0 | PHASE PROCEED | PARSE_OK
  TEST #4 R66-C04 FIX F4a
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX all-rebaseline DURABILITY R66-D13 NOT_ASKED | COUNTS FIXED 0 REBASELINED 15 OTHER 0 | PHASE PROCEED | PARSE_OK
MIX recommended DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 5 REBASELINED 10 OTHER 0 | PHASE PROCEED | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX recommended-f4a DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 6 REBASELINED 9 OTHER 0 | PHASE PROCEED | PARSE_OK
  TEST #4 R66-C04 FIX F4a
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX label-disagree DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 4 REBASELINED 10 OTHER 1 | PHASE PAUSE R66-C07 | PARSE_OK
  TEST #7 R66-C07 OTHER (not an offered label; ask again)
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX partial DURABILITY R66-D13 NOT_ASKED | COUNTS FIXED 1 REBASELINED 6 OTHER 8 | PHASE PAUSE R66-C08,R66-C09,R66-C10,R66-C11,R66-C12,R66-C13,R66-C14,R66-C15 | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 UNRULED
  TEST #9 R66-C09 UNRULED
  TEST #10 R66-C10 UNRULED
  TEST #11 R66-C11 UNRULED
  TEST #12 R66-C12 UNRULED
  TEST #13 R66-C13 UNRULED
  TEST #14 R66-C14 UNRULED
  TEST #15 R66-C15 UNRULED
MIX refuse-file DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 4 REBASELINED 10 OTHER 1 | PHASE PAUSE R66-C13 | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a BLOCKED R66-P01
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX pause-one DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 5 REBASELINED 9 OTHER 1 | PHASE PAUSE R66-C09 | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #9 R66-C09 PAUSE
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX no-durability DURABILITY R66-D13 UNRULED | COUNTS FIXED 5 REBASELINED 10 OTHER 0 | PHASE PAUSE R66-D13 | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX split-f14a DURABILITY R66-D13 Standing re-record rule (Recommended) | SPLIT F14a selected for R66-C14 of R66-C14,R66-C15 | COUNTS FIXED 4 REBASELINED 11 OTHER 0 | PHASE PAUSE R66-C14,R66-C15 | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
MIX request-fix DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 5 REBASELINED 9 OTHER 1 | PHASE PAUSE R66-C02 | PARSE_OK
  TEST #2 R66-C02 REQUEST_FIX (pauses; a later checkpoint)
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
TAMPER question-edited PARSE_REFUSED R66-C01 subject, question or options differ from the question set
TAMPER cr-byte PARSE_REFUSED CR byte
TAMPER file-item-unneeded PARSE_REFUSED R66-P01 asked although no selected fix edits tests/suite_shards.json
REHEARSE_OK
```

### 66-02-vv-out.txt (E lines and summary; the plan's `-q -rA -vv`, net `-v`)

```text
E       AssertionError: assert ['ems_commit'...IES_MODIFIED'] == []
E         
E         Left contains 3 more items, first extra item: 'ems_commit'
E         
E         Full diff:
E         - []
E         + [
E         +     'ems_commit',...
E         
E         ...Full output truncated (3 lines hidden), use '-vv' to show
E       AssertionError: assert ['ems_commit'...IES_MODIFIED'] == []
E         
E         Left contains 3 more items, first extra item: 'ems_commit'
E         
E         Full diff:
E         - []
E         + [
E         +     'ems_commit',...
E         
E         ...Full output truncated (3 lines hidden), use '-vv' to show
======================== 2 failed in 429.77s (0:07:09) ========================
```

### 66-02-vv2-out.txt (E lines and summary; the R66-E1 `-rA -vv` re-run)

```text
E       AssertionError: assert ['ems_commit', 'ems_latest_tag', 'EXTERNAL_REPOSITORIES_MODIFIED'] == []
E         
E         Left contains 3 more items, first extra item: 'ems_commit'
E         
E         Full diff:
E         - []
E         + [
E         +     'ems_commit',
E         +     'ems_latest_tag',
E         +     'EXTERNAL_REPOSITORIES_MODIFIED',
E         + ]
E       AssertionError: assert ['ems_commit', 'ems_latest_tag', 'EXTERNAL_REPOSITORIES_MODIFIED'] == []
E         
E         Left contains 3 more items, first extra item: 'ems_commit'
E         
E         Full diff:
E         - []
E         + [
E         +     'ems_commit',
E         +     'ems_latest_tag',
E         +     'EXTERNAL_REPOSITORIES_MODIFIED',
E         + ]
======================== 2 failed in 428.36s (0:07:08) ========================
```

## Machine-read values

```text
FIXDIGEST F4a tests/test_demo1a_certification_gate_record.py 22330bfbe8aec2351e68763d5fd22a4b84bcb2f4565bd97895abe313dabf41b1 4432b672088a5491e75da0a85c8dc6dfeac6d88c0af26cdfed6db9f322f9c3c7 1e2c44df9f2bb254f31701aad54e58398dcafe9632319e27e43f37561f93eee4
FIXDIGEST F7a tests/test_demo1a_profile_boundaries.py 8722b76c4c9c211ca13511aea5e5a16d446a3e1140cc46d918c85b17f21748d4 69141d4f7de7f3aa0448b7ef47fbf962cb0c8e720468ec37a4e4dddc25f796f1 4c7451b179960e7d27a9892266a1e6afc547950cfc6a88272a8e81b4d304ee9f
FIXDIGEST F8a tests/test_demo1a_profile_boundaries.py 8722b76c4c9c211ca13511aea5e5a16d446a3e1140cc46d918c85b17f21748d4 76db92c65791ef759c0ba3a896e2af9424a4e461fb513b3c48a1b7c47736da55 90005e122285043693bd680bd549b9f231fcf02e09b01b069b11813239cd7da5
FIXDIGEST F13a tests/suite_shards.json cc7296357b0968aa4516bd603f926b4b7b7852f150cd0fdf52cbbd93e8b3ffce 053e0e5b1b077822a632b566e7f5b246fbeecec5bc6113a5d1412cb2ce2d0c16 a49b87b8d5d4d9c29b9112946e97d4a635f8fbe6e1ff307d32ee9ae4078ad17d
FIXDIGEST F14a tests/test_v62_closing_packet.py fb40391dcc97157568b37607aac70ebc5162b2e55672f1ed8acc6a97fb535d35 3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04 cbc4ff0638c9459bd3f3ac600649237b57db0c222e0b0ee9aa86d870b669726f
FIXDIGEST F14a tests/v62_closing_packet.py 479519133329f3e8f21aa7a81776f540508becd6577ac94ba2e58f4cf74a18aa 16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18 c9c1094b358966716b3fa9378c948dae558ca9ecd06a4c98721582c65cee9651
COMBINED F7a+F8a tests/test_demo1a_profile_boundaries.py c6650bc76aa8e70cbac6f02cc96703fa2a3b668feeb48ff0981b88efaf9ca4cf
MID23 'ems_latest_tag'
SHARDNOTE faithful real-tree read-only collect 57/1534/1628/1498/1305/3404, total 9426 (R66-E2); clone collects ignore tests/test_demo0_population_gate_mutation_kills.py (20 shard-5 nodes; its module scope resolves the sibling clone, which the scratch clone sits beside none of), so the overlay clone collects 57/1534/1628/1498/1285/3404, total 9406; clean clone (overlay stripped, same ignore) 57/1524/1624/1495/1273/3387, clean 9360; the 13 untracked manifest-listed developer test files carry 46 nodes; F13a 57/1534/1628/1498/1305/3418, total 9440 = 9426 + 14 stand-in nodes; #7 clean clone FAILED, AssertionError: assert 61 == 60; R66-E4 (`a9584b4ac4`): in the clone rehearsal (runs f13a and all only) F13a also turns `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` FAILED with `untracked manifest file gained: tests/test_v66_ruled_reds.py`, the pinned consequence of an uncommitted stand-in registry file; no pin is edited, and the registry plan must show that node PASSED in the real tree with `tests/test_v66_ruled_reds.py` and its R66-03 row committed in one commit, or STOP
```
