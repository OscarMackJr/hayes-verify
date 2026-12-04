# Phase 69 -- final-suite comparison with BASE65 and the expected set (DREG-01, SC3)

Plan: 69-11 (`.planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-11-PLAN.md`, sha256
`aaba2d8d5307f7737ad3d698dd24964666cf6540d74ded976c73ed4256ce6257`, not edited). Dispatch rule:
`.planning/v6.6-DISPATCH-RULE.md`. Rules: 69 § Common (69-01-PLAN.md). Rulings in force: R69-07..R69-16
(69-EXECUTE-RULINGS.md).

## Result

`FINDINGS 1 (R69-07: the one pre-registered GONE node)`

Where 69-11-PLAN.md requires `FINDINGS 0`, R69-07 ("Accept exactly that one (Recommended)") records the line above.
The classifier's only finding is the single `CLASS.baselined` line for
`tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place`, which matches C69-X's `# GONE`
line and 67-07-SUMMARY.md. `69-11-r6907.py` printed `R6907_OK`.

BASE65 judge: `REAL_OK`, 0 `DIFF` lines, judge exit 0.

```text
SUMMARY 10 failed, 9524 passed, 1 skipped in 8837.27s
NODES BASE65 9395 RUN 9535 NEW 141 FLIPS 5 DESELECTED 1
REAL_OK
```

## Fixed values

- FROZEN = `f82ae03ab0d720686e0618b8dfb08e07c66a580e` (`docs(69-16): summary`). HEAD was FROZEN at every shard's
  pre-check and when the node record was written.
- PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`; P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`.
- C69-X = `8f1422634498d1d61519e68d56e8240271612ca4` (69-WREG-EXPECTED.txt sha256
  `e0f0de5b923eeb27be4cb78cf700520860638b572332fea8ddf1ffa994de7df7`, unchanged).
- C69-K = `a132b9e4a697dd3f486d2f5f168e50bfef25c2da` (69-WREG-CLASSIFY.py.txt, CLASS69, sha256
  `8417c01ef98f800f651c06cd48bdb7c52e33fcb84f570025c3b9825a24ca2c8a`, unchanged).
- BASE65 = `.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-BASELINE.txt`
  (sha256 `a0ca98b95e5b58f7be417d6a5c14e433bdfd9ccfaed6a77c6bb9d06f4ab09768`).
- CLASS69 baseline: `.planning/phases/64.1-close-gap-wbind-01-verify-path-citation-binding/64.1-WREG-BASELINE-F.txt`
  (sha256 `b3ebd646de6d40109344cb4ef6eadd5b14d3b4f19a54c9ce895e01361a34e691`).
- Ancestry (`git rev-list HEAD | grep -cx`): P0, PLANS_COMMIT, C69-X and C69-K each 1. Commit window foreign count 0.

## Admission (R69-11 (3), R69-15 (3))

`git log --format=%H a132b9e4a6..FROZEN -- . ':!.planning'` printed exactly, newest first:

```text
eed37552e7efc156473e6b365fa11675fb51c8f7   C69-FS  (69-16)
fc14832f24a66b5ede0ff680cce2774db52f6d40   C69-FT  (69-16)
70500b321cdc52f0a31c7864b403f051224fc500   C69-SG2 (69-16)
fe4b2e2abe970285769f019ecee300a05cc38a22   C69-P   (69-15)
bb7c59943a876ec7964bf35c4e4610a734545734   C69-SG  (69-15)
```

`git diff --name-only a132b9e4a6 FROZEN -- . ':!.planning'` printed exactly `src/hayes_verify/riskmvp_fetch.py`,
`tests/suite_shards.json`, `tests/test_riskmvp_fetch.py`, `tests/test_v66_gate_records.py`. PASS.

## Method

The 65-03 procedure, carried. Six serial shards at FROZEN, each launched in the background by `69-11-shard.sh` with
`./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 -p tests.aa4_suite_netblock
--junitxml=... <the shard's files from tests/suite_shards.json>`, output unpiped to SCRATCH and its exit code written
as `PYTEST_EXIT=<rc>` to its own file. Before each shard `69-11-precheck.sh` printed `PRECHECK_OK`: HEAD == FROZEN,
0 venv python processes, porcelain 268 lines `cmp`-equal to the before-file, `git diff --quiet` over
`pyproject.toml src schemas contracts .gitignore`, no `conftest.py`, 0 dangling `.pytest-temp` entries, PowerOnline
True. After each shard `69-11-post.sh` ran the strict Kernel-Power read (`69-11-kp-strict.ps1`) over that shard's
window and appended the run-log entry. AC standby and AC display timeout read `0x00000000` before shard 1 (read only;
R69-08).

Classification: `69-11-classify-r3.sh`, which is `69-11-classify.sh` with one byte changed, `--collected
57,1534,1656,1498,1305,3485` in place of `...,3484` (R69-15 (2) "Dispatch figure"). C69-X's `# COLLECTED` line stays
3484 and is not used for shard 6. The BASE65 judge is the 66-04 judge, given the six outputs merged into one by the
67-12 merge, with the 71 pre-registered options of `69-11-options.txt`, unchanged. Neither script rules on anything.

## Digests

| Item | sha256 |
|---|---|
| CLASS69 `69-WREG-CLASSIFY.py.txt` | `8417c01ef98f800f651c06cd48bdb7c52e33fcb84f570025c3b9825a24ca2c8a` |
| Expected set `69-WREG-EXPECTED.txt` | `e0f0de5b923eeb27be4cb78cf700520860638b572332fea8ddf1ffa994de7df7` |
| Judge `69-11-judge.py` (66-04 `#### EXACT judge`) | `21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84` |
| Merge `69-11-merge.py` (67-12-SUMMARY.md `### 67-12-merge.py`) | `a15493a683e2aa101a9bcd3a7e6c37bb375dec3ce9d576de64a45126b2ab7de7` |
| KP script `69-11-kp-strict.ps1` | `44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5` |
| `69-11-classify-r3.sh` | `e7644fe977ab3ebe279c8589e01c4d872363f6bc30c7b53c06d9355734cc1f1b` |
| `69-11-classify.sh` (unchanged, not run in this attempt) | `d8a115e0f3475b6c68cb031f69750f73f37eae0e6e653588fc6bdcf86303057d` |
| `69-11-r6907.py` | `42742f07921312d1fd1a8bb23d0fa8b2e4c576328568d6b64fbafdc4937af53a` |
| `69-11-final.py` | `764c716b43f3bf96e44da14494579a7a5ae17ace6e64e91ed4d7724a3e2bab4c` |
| `69-11-options.txt` (71 lines) | `91b302df5e3ac73c683b7dc1979678bbe2a4f682cb470617082703f8d00087dc` |
| `69-11-files.txt` (307 manifest files) | `4a02156a34ba5dee76c882afc6bbbefca76d9b6d71ca19615cce2854dcbf854d` |
| `69-11-shard-1.txt` | `00bf0d6223b1e112b33387c0946f7c4ec19b15be401ae60b533ee1c9c39d7cce` |
| `69-11-shard-2.txt` | `5dfb2f31c3d04f80efa05feaa300f10244d45e44e41bd5691732520abe20fe96` |
| `69-11-shard-3.txt` | `29d2618f1d5333f0a148b929069e7629fe260062202a43caecb877382b0a0588` |
| `69-11-shard-4.txt` | `107c1022929c2d7ee445b96feb6cf405c4a1ad8c89069a0ad105ab959743943f` |
| `69-11-shard-5.txt` | `37c6de143227000ace748a8b6ffa15995d82cf5a549d013519a8810b6b8cb422` |
| `69-11-shard-6.txt` | `a7174258a88f9a25caab7a2f60eb17161d6147d1cb7d4fb75e4de9f230fa2889` |
| `69-11-class.txt` | `aeee0c3472b9f1b6a4786548685fc35b5581cf8e2403db13f21d2cf2c5eab86e` |
| `69-11-run.txt` (merged) | `16ad9bf730711d061939464c6da0767aac66c8d4577cb87c94f20840c7e33889` |
| `69-11-judge.txt` | `845fb45c5a047a61570a83cad70ebd6f9456b62b0f94735c19a74249bb0b791b` |
| `69-WREG-FINAL.txt` (C69-FR) | `0d66dff1b489b43d6b2bdfb67e8cd32bd54878f345c6550900b5fb463e62282c` |

Every pinned script's sha256 was re-checked against the 69-11-PAUSED.md table before use; all 16 matched.

## Shards

| Shard | Exit | Summary line | KP read | Window (local) | TimeoutExpired |
|---|---|---|---|---|---|
| 1 | `PYTEST_EXIT=0` | `57 passed in 464.67s (0:07:44)` | `read ok events 0` | 01:04:11..01:11:57 | 0 |
| 2 | `PYTEST_EXIT=1` | `2 failed, 1532 passed in 895.49s (0:14:55)` | `read ok events 0` | 01:12:12..01:27:09 | 0 |
| 3 | `PYTEST_EXIT=1` | `4 failed, 1652 passed in 3025.80s (0:50:25)` | `read ok events 0` | 01:27:20..02:17:47 | 0 |
| 4 | `PYTEST_EXIT=0` | `1498 passed in 1359.03s (0:22:39)` | `read ok events 0` | 02:18:10..02:40:50 | 0 |
| 5 | `PYTEST_EXIT=1` | `1 failed, 1304 passed in 912.05s (0:15:12)` | `read ok events 0` | 02:41:05..02:56:18 | 0 |
| 6 | `PYTEST_EXIT=1` | `3 failed, 3481 passed, 1 skipped in 2180.23s (0:36:20)` | `read ok events 0` | 02:56:29..03:32:50 | 0 |

All on 2026-12-04. Every `.err` file is empty. No shard was cut and none owed a D64-13 re-run, because no KP event
and no TimeoutExpired occurred (R69-15 (3)). The `# command:` count in 69-WREG-FINAL.txt is therefore 6. Collected
(effective nodes): 57, 1534, 1656, 1498, 1305, 3485, total 9535.

Merge (`69-11-merge.py`, six inputs in shard order):

```text
MERGED 6 groups NODES 9535 SUMMARY 10 failed, 9524 passed, 1 skipped in 8837.27s
MERGE_OK
```

## CLASS69 output

`69-11-class.exit` = `1` (the expected exit for `FINDINGS 1`). Lines other than per-node `CLASS ACCEPTED/NAMED/PRIOR/
BASELINED` lines, verbatim:

```text
INFO BASELINE files 302 node-files 302 nodes 9387 lines 9387 runs shard-1=57 shard-2=1534 shard-3=1622 shard-4=1498 shard-5=1305 shard-6=3371
INFO COLLECTED shard-1 effective nodes 57 collected 57
INFO COLLECTED shard-2 effective nodes 1534 collected 1534
INFO COLLECTED shard-3 effective nodes 1656 collected 1656
INFO COLLECTED shard-4 effective nodes 1498 collected 1498
INFO COLLECTED shard-5 effective nodes 1305 collected 1305
INFO COLLECTED shard-6 effective nodes 3485 collected 3485
CLASS NO_BASELINE_PASS tests/test_riskmvp_fetch.py::test_the_output_rename_retries_only_a_permission_error_within_the_ruled_waits PASSED
FINDING BASELINED tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place baseline PASSED -> run ABSENT [CLASS.baselined]
COUNTS CARRIED=0 KEEPOLD=0 ACCEPTED=145 NAMED=8 PRIOR=10 ASK_IF_RED=0 BASELINED=9371 NO_BASELINE_PASS=1 NO_BASELINE_RED=0 NO_BASELINE_OTHER=0
FINDINGS 1
```

(Each shard's `INFO SHARD` and `INFO KP ... READ events 0` lines are omitted above; they are in `69-11-class.txt`.)

`69-11-r6907.py 69-11-class.txt 69-11-class.exit 69-WREG-EXPECTED.txt`:

```text
CLASS_EXIT 1
LAST_LINE FINDINGS 1
FINDING_LINES 1
ADMITTED FINDING BASELINED tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place baseline PASSED -> run ABSENT [CLASS.baselined]
C69X_GONE_LINES 1
R6907_OK
```

The new 69-16 node appears on exactly one line of `69-11-class.txt`, as `CLASS NO_BASELINE_PASS ... PASSED`, with
`NO_BASELINE_PASS=1` in COUNTS. No other no-baseline line exists. This is the outcome R69-15 (2) named.

## Every changed outcome and the record that covers it

Judged against BASE65 over the 307 manifest files: `NEW 141`, `FLIPS 5`, `DESELECTED 1`, 0 `DIFF`. Every other BASE65
node kept its BASE65 outcome.

| Change | Nodes | Covering record |
|---|---|---|
| GONE (deselect) | `tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place` | R69-07; C69-X `# GONE`; 67-07-SUMMARY.md; 67-COMPARE.md Options row 1 |
| FAILED -> PASSED | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | DRED-01 R66-C07 (F7a), `.planning/v6.6-RULED-REDS.json` |
| FAILED -> PASSED | `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set` | DRED-01 R66-C08 (F8a) |
| FAILED -> PASSED | `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | DRED-01 R66-C13 (F13a) |
| FAILED -> PASSED | `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` | DRED-01 R66-C14 (F14a) |
| FAILED -> PASSED | `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep` | DRED-01 R66-C15 (F14a) |
| NEW file, 38 nodes PASSED | `tests/test_riskmvp_fetch.py` | 68-03 and 68-05 SUMMARY (R68-05 new path); pin R69-12 (69-15, C69-P); the new rename node R69-14, R69-15 (69-16, C69-FT/C69-FS) |
| NEW file, 6 nodes PASSED | `tests/test_v66_gate_records.py` | 69-09-SUMMARY.md; constant lines R69-11 (2) (C69-SG) and R69-16 (2) (C69-SG2) |
| NEW file, 15 nodes PASSED | `tests/test_v66_ruled_reds.py` | 66-06, 66-07 and 66-09 SUMMARY |
| NEW file, 9 nodes PASSED | `tests/test_v66_run_package.py` | 69-08-PLAN.md, 69-08-SUMMARY.md |
| NEW file, 13 nodes PASSED | `tests/test_v67_repin.py` | 67-06-PLAN.md; 67-06, 67-07 and 67-14 SUMMARY |
| NEW node, 60 PASSED | `--new-node` values of `69-11-options.txt` | C69-X ACCEPTED, per `69-11-options-sources.tsv`: 65-04 (3), 65-05 (13), 65.1-02 (1), 65.1-03 (4), 65.1-04 (10), 67-06 (1), 67-08 (6), 67-09 (1), 67-12 (5), 67-13 (5), 69-04 (2), 69-05 (7), 69-14 (2) SUMMARY records |

NEW 141 = 60 `--new-node` + 81 nodes in the five `--new-file` files (38 + 6 + 15 + 9 + 13).

The ten red nodes are each FAILED in BASE65 and so unchanged by the judge. Each is a PRIOR line of C69-X, with a
DRED-01 re-baseline (environmental) in `.planning/v6.6-RULED-REDS.json`:

| Shard | Red node | Record |
|---|---|---|
| 2 | `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` | R66-C02 |
| 2 | `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` | R66-C03 |
| 3 | `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | R66-C04 |
| 3 | `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` | R66-C09 |
| 3 | `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` | R66-C10 |
| 3 | `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` | R66-C11 |
| 5 | `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | R66-C12 |
| 6 | `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` | R66-C01 |
| 6 | `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | R66-C05 |
| 6 | `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | R66-C06 |

The shard-3 FAILED line set is byte-identical (CR-stripped) to the `.f3` attempt's shard 3. The one SKIPPED node,
`tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`, is
SKIPPED in BASE65 as well, so the judge found no change.

The fetch nodes named as STOPs in the dispatch all PASSED in shard 6:
`tests/test_riskmvp_fetch.py::test_no_exit_path_prints_or_writes_the_token` (R69-13),
`tests/test_riskmvp_fetch.py::test_the_fetch_output_seals_offline_through_the_run_service` (R69-09, R69-14), and
`tests/test_riskmvp_fetch.py::test_the_output_rename_retries_only_a_permission_error_within_the_ruled_waits` (69-16).

## DOUT-01 in Phase 69

DOUT-01 moved these files in Phase 69, and each was ruled per file. 69-07 (C69-A
`f3eb710b1d0825b3cbb2faac315f3ace14244224`) applied Y01..Y10 at their ruled afters (69-WOUT-RULINGS.md), all
regenerated by the committed harness `--apply69`. The one golden output that moved is
`docs/run_service/TERMINAL_RECORD_GOLDEN.json` (Y01, 7374 B -> 7649 B, sha256 `c039470a...f259`; it now carries
`synthetic_controls_label`). Y02..Y10 are the nine run-service test files that pin its digests and lengths
(69-07-SUMMARY.md § The apply). Under R69-09 and R69-12, 69-15 moved one more pin,
`tests/test_riskmvp_fetch.py` line 76 `TERMINAL_RECORD_SHA256` (`a5ae4e93...` -> `fc9f6bbf...`), at a blocking per-file
checkpoint (C69-P `fe4b2e2abe`). No other golden moved. The final run passed
`tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration`.

## R69-01

The assessment `package.json` built by `demo3_fixture_run.py` stays unlabelled (R69-01, "Run package + terminal only
(Recommended)"). The synthetic label is in the Phase 69 run package (`docs/v66_run_package/`), the terminal record
and the walkthrough only.

## Deferred (D69-04, X66-U1)

- D69-04, carried by record to the next milestone, not fixed in Phase 69: CR68-IN-01..07, CR65-IN-02..05,
  CR641-I1..I4 and the three Phase 67 re-verification Info items. CR68-IN-08 is the one exception: shard-6 `seconds`
  is re-measured from this run (69-11 Task 3).
- X66-U1, already deferred: WR66-01..11, IN66-01..03, IN67-01..05 and the CR651 items.

## Earlier attempts and kept outputs

Earlier 69-11 attempts are recorded in SCRATCH by reference. None of their outputs is counted here.

- `69-11-PAUSED.md` (sha256 `132cdf5a...3901`): the 9d1350c057 attempt was paused for a workstation move, with shard 3
  cut. Its outputs are kept as `.cut` and `.f1`.
- R69-08 and R69-09 cover the 8343ac1ec9 attempt: a shard-3 standby, then the stale fetch pin. Its outputs are kept
  as `.f2`.
- `69-11-PAUSED-2.md` (`1052a26f...e3a7`), `69-11-PAUSED-3.md` (`f0b99708...0284`) and `69-11-PAUSED-4.md`
  (`0daf488e...8197`) cover the b54ffa9d66 attempt. R69-14 then superseded it, so it was not classified. Its outputs
  are kept as `.f3` (R69-15 (3)). The rename list, with each file's sha256, is `69-11-f3-renames.txt` (`b5099fe6...0eb2`).
  It lists 57 renames, including `69-11-suite_shards.json.f3.before.bytes`, and nothing was deleted.

The `.cut`, `.f1`, `.f2` and `.f3` outputs are kept in SCRATCH and are not counted.

## Agent picks (not rulings)

- Agent pick (not a ruling): the `.f3` rename scheme, from 69-16-SUMMARY.md § For 69-11.
- Agent pick (not a ruling): `69-11-classify-r3.sh` is a new script, byte-identical to `69-11-classify.sh` except
  `3484` -> `3485` in the `--collected` line. That is one byte; `diff` shows that one line. The pinned
  `69-11-classify.sh` was not edited.
- Agent pick (not a ruling): the merge and judge were driven by a session-scratchpad wrapper. It passed the 71 lines
  of `69-11-options.txt` as `flag value` pairs, unchanged.

## Scope

No live run, network call, GitHub use or token was involved. Every pytest carried `-p tests.aa4_suite_netblock`, and
only one ran at a time. Neither `hayes_verify.riskmvp_fetch` nor `hayes_verify.run_service_entry` was run as a command.
