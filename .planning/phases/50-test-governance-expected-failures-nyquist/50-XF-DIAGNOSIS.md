# Phase 50 -- diagnosis of the 13 expected failures (HXF-01, D50-02)

Status: written by an agent (the plan 50-01 executor). This record rules on nothing. It authorizes
no code, count or assertion change (D50-02). It is the input to plan 50-02's fix-or-keep
checkpoint (D50-03), which the developer answers. Every judgement that is not read directly from
code, a record or a measurement is in § Agent readings and is labelled "agent reading, not a
ruling". Checked by `50-XF-CHECK.py.txt` (record mode, no argument).

## Rulings quoted (verbatim)

Sources are in `.planning/phases/50-test-governance-expected-failures-nyquist/`.

- D50-02, `50-CONTEXT.md:60`: "One plan, measured (Recommended)"
- D50-03, `50-CONTEXT.md:72`: "Checkpoint after diagnosis (Recommended)"
- D50-14, `50-CONTEXT.md:96`: "You run a ! command (Recommended)"
- R50-05, `50-RULINGS-PLAN.md:66`: "Before 50-01 (Recommended)"

## The EMS bracket

EMS record #1 is commit `074e970c77` (`50-EMS-RECORD.md` § Record 1, written by the orchestrator
from the developer's own `!` output, taken at this repository's HEAD `c6c5117b8a`). Its printed
lines, quoted from `50-EMS-RECORD.md:23-25`:

```
953901077f2a04fb3c7e335dfce392ca89950d3e
feature/ems-aa3-archive-applicability-authority
118
```

Both measurements of this plan (the one 13-id run and the one timed build) were made after that
commit, inside the bracket. No agent command named the EMS tree; the two scratch scripts were
scanned by `50-XF-CHECK.py.txt --scan-scripts` with `PROBLEMS 0`.

Disclosure (R50-05). Research made one read-only run of the 13 ids at HEAD `356174b047`, which
gave `13 failed in 1137.64s (0:18:57)` (`50-RESEARCH.md:587`), and read the EMS repository's
`.git/HEAD` with the Read tool (`50-RESEARCH.md:550`). Both took place before the bracket opened,
that is, before EMS record #1. That run is a prior measurement only; it does not replace this
plan's run, and it rules on nothing.

## The run (D50-02)

- `P0` = `074e970c77`; `N0` = 268.
- Command (one background run, process count 0 before launch):

```
./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <the 13 node ids, in the
order of EXPECTED_FAILED_IDS> > "$SP/r50-01-xf13.txt" 2>&1
```

- Final summary line, verbatim:

```
13 failed in 1094.13s (0:18:14)
```

- `50-XF-CHECK.py.txt --run "$SP/r50-01-xf13.txt"`: 13 `FAILED NODE` lines (the 13, in order),
  then `RUN PASS`, then `PROBLEMS 0`, exit 0.
- Each failure is for the cause pre-registered in `50-PREREGISTRATION.md` § A; see each section.

## The timed build (D50-02)

- Command: `[sys.executable, "-m", "hayes_verify.demo0_summary", "--output",
  "$SP/p50-01-demo0-summary.json"]`, cwd the repository root, `PYTHONHASHSEED=0`, no timeout,
  timed with `time.perf_counter()`, started after the 13-id run ended (process count 0).
- Return code: `0`. Output file written under the scratchpad (79961 bytes).
- Seconds: `333.37`. Margin against `_SUMMARY_BUILD_TIMEOUT = 180`
  (`tests/test_demo0_terminal_determinism.py:33`): `180 - 333.37 = -153.37`.
- Prior range: 178.6 to 190.6 s (`50-CONTEXT.md:311`; DI-26-06,
  `26-assessment-package-orchestration-entry-point/deferred-items.md:153-171`).
- This build's 333.37 s lies outside that prior range. The seconds were a measurement, not a
  prediction (`50-PREREGISTRATION.md` § A), so this is recorded, not explained.
- `git status --porcelain -- generated evidence | sha256sum` was equal before and after the build.

Note, as fact: an id in the expected set that passes is reported by `union_problems` as `absent`
(`scripts/suite_shard_tools.py:409-413`), so the S13 pair can make Phase 51's `union-check` report
a problem by timing alone (`50-CONTEXT.md:311`).

## The thirteen

### #1 tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest

- **Def:** tests/test_demo1a_certification_gate_record.py:1530
- **Cluster:** DEMO-1A certification
- **Observed:** FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
- **Cause:** the assertion `assert not (REPO_ROOT / path).exists(), path` at
  `tests/test_demo1a_certification_gate_record.py:1549` fails for `evidence/demo1a_runs`
  (`AssertionError: evidence/demo1a_runs`, `assert not True`). The certification measurement lists
  that path as removed after the replay; the authorized DEMO-1B run created it afterwards. Prior
  record: DI-31-SUITE-01 carries this failure as disclosed
  (`31-one-run-go-no-go-checkpoint-the-authorized-run/31-RED-OBSERVATIONS.md:1391`, `:1407`,
  `:1411`).
- **Measured:** `evidence/` exists; `evidence/demo1a_runs` exists and holds one entry,
  `demo1b-riskmvp-42aa362c7698`.
- **Prior records:** DI-31-SUITE-01 ("Fix 9, carry 3 (Recommended)", the 3 carried).

### #2 tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces

- **Def:** tests/test_demo1a_certification_replay.py:297
- **Cluster:** DEMO-1A certification
- **Observed:** FAILED tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
- **Cause:** every replay assertion before it passed; the last assertion,
  `assert (REPO_ROOT / "evidence").exists() is False` at
  `tests/test_demo1a_certification_replay.py:315`, fails (`assert True is False`). Prior record:
  DI-31-SUITE-01 (`31-one-run-go-no-go-checkpoint-the-authorized-run/31-RED-OBSERVATIONS.md:1391`,
  `:1411`).
- **Measured:** `evidence/` exists (same listing as #1).
- **Prior records:** DI-31-SUITE-01.

### #3 tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify

- **Def:** tests/test_demo1a_certification_replay.py:402
- **Cluster:** DEMO-1A certification
- **Observed:** FAILED tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
- **Cause:** the shadowed-import assertions at `:443-447` passed; the last assertion,
  `assert (REPO_ROOT / "evidence").exists() is False` at
  `tests/test_demo1a_certification_replay.py:448`, fails (`assert True is False`). Prior record:
  DI-31-SUITE-01 (`31-one-run-go-no-go-checkpoint-the-authorized-run/31-RED-OBSERVATIONS.md:1391`,
  `:1411`).
- **Measured:** `evidence/` exists (same listing as #1).
- **Prior records:** DI-31-SUITE-01.

### #4 tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch

- **Def:** tests/test_demo1a_readonly_proof.py:483
- **Cluster:** reflog
- **Observed:** FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
- **Cause:** the ref-value assertion at `tests/test_demo1a_readonly_proof.py:489` passes; the
  `assert newest is not None` at `tests/test_demo1a_readonly_proof.py:491` fails
  (`assert None is not None`), because the `origin/main` reflog has no entry. Prior record:
  DI-28-SUITE-01 (`28-w1-diagnosis-blocking-ruling/deferred-items.md:113`, `:133`, `:146`).
- **Measured:** `.git/logs/refs/remotes/origin/main` is 0 bytes (sha256 `e3b0c442...b855`, the
  empty digest); `git rev-parse refs/remotes/origin/main` prints
  `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`, equal to `ORIGIN_MAIN_COMMIT`
  (`tests/test_demo1a_readonly_proof.py:63`).
- **Prior records:** DI-28-SUITE-01.

### #5 tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim

- **Def:** tests/test_demo1a_readonly_proof.py:523
- **Cluster:** reflog
- **Observed:** FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
- **Cause:** `assert live_proof["all_layers_hold"] is True` at
  `tests/test_demo1a_readonly_proof.py:524` fails (`assert False is True`): the `REF` layer does
  not hold once its newest reflog entry is absent (#4). Prior record: DI-28-SUITE-01
  (`28-w1-diagnosis-blocking-ruling/deferred-items.md:113`, `:126`).
- **Measured:** reflog 0 bytes (as #4).
- **Prior records:** DI-28-SUITE-01.

### #6 tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record

- **Def:** tests/test_demo1a_readonly_proof.py:1142
- **Cluster:** reflog
- **Observed:** FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
- **Cause:** the test reads the last line of the `origin/main` reflog; the file is empty, so the
  identity segment is empty and the assertion at `tests/test_demo1a_readonly_proof.py:1151` fails
  ("the reflog line carries no identity segment, so this sweep has nothing to do"). Prior record:
  DI-28-SUITE-01 (`28-w1-diagnosis-blocking-ruling/deferred-items.md:113`, `:127`).
- **Measured:** reflog 0 bytes (as #4).
- **Prior records:** DI-28-SUITE-01.

### #7 tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build

- **Def:** tests/test_demo1a_reconciliation.py:742
- **Cluster:** reflog
- **Observed:** FAILED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
- **Cause:** `assert fresh_path.read_bytes() == m.RECORD_PATH.read_bytes()` at
  `tests/test_demo1a_reconciliation.py:750` fails, "At index 4381 diff: b'f' != b't'". The
  committed record's `REF` layer reads `"holds": true` and the fresh build computes `false`,
  because of the empty reflog (#4). Prior record: DI-28-SUITE-01
  (`28-w1-diagnosis-blocking-ruling/deferred-items.md:113`, `:128-130`).
- **Measured:** `m.RECORD_PATH` is `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json`
  (`src/hayes_verify/demo1a_reconciliation.py:114`, `:140`), 819249 bytes; its bytes 4331-4431 are
  `'\n      {\n        "layer": "REF",\n        "holds": true,\n        "reason": null,\n'` plus
  `'        "covers": [\n'`. Byte 4381 is the `t` of that `true`.
- **Prior records:** DI-28-SUITE-01.

### #8 tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries

- **Def:** tests/test_governance_coverage_phase_fourteen_checkpoint.py:1549
- **Cluster:** fence-mask
- **Observed:** FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
- **Cause:** `assert offenders == []` at
  `tests/test_governance_coverage_phase_fourteen_checkpoint.py:1589` fails with
  `["14-14-SUMMARY.md :: 118 :: '## Task 3 -- ... Status'", "14-14-SUMMARY.md :: 124 :: '## Task 5
  -- ... Status'"]`. The two lines are example text inside a fence in the committed
  `14-14-SUMMARY.md`, which the real `_fenced_line_mask` masks. Prior record: DI-26-01
  (`26-assessment-package-orchestration-entry-point/deferred-items.md:12`).
- **Measured:** `14-v1-0-debt-triage/14-14-SUMMARY.md:115` opens a four-backtick fence;
  `:117` and `:121` open three-backtick fences; `:118` reads `## Task 3 -- ... Status` and `:124`
  reads `## Task 5 -- ... Status`; `:123` is an 8-space-indented inner closer; `:116` reads "note
  the 8-space-indented inner closer -- the exact defect shape".
- **Prior records:** DI-26-01; DI-28-SUITE-01 lists it as `V3_0_ACCEPTED_RESIDUAL`.

### #9 tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module

- **Def:** tests/test_governance_gate_mutation_kills.py:835
- **Cluster:** fence-mask
- **Observed:** FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
- **Cause:** the unmutated-baseline assertion at
  `tests/test_governance_gate_mutation_kills.py:855` fails because the baseline of module
  `test_governance_coverage_phase_fourteen_checkpoint` is not green; the one failing test named
  in its message is #8, with #8's two offenders. Prior record: DI-26-02
  (`26-assessment-package-orchestration-entry-point/deferred-items.md:23`).
- **Measured:** as #8.
- **Prior records:** DI-26-02 (downstream of DI-26-01); DI-28-SUITE-01 `V3_0_ACCEPTED_RESIDUAL`.

### #10 tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected

- **Def:** tests/test_demo0_terminal_determinism.py:185
- **Cluster:** S13 timeouts
- **Observed:** FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
- **Cause:** no assertion ran. `_build_pair` (`tests/test_demo0_terminal_determinism.py:186`)
  calls `subprocess.run` at `tests/test_demo0_terminal_determinism.py:83` with
  `timeout=_SUMMARY_BUILD_TIMEOUT` (`:89`, `:33`, value 180), and the `hayes_verify.demo0_summary
  --output` build raised `subprocess.TimeoutExpired` ("timed out after 180 seconds"). Prior
  record: DI-26-06 (`26-assessment-package-orchestration-entry-point/deferred-items.md:135`,
  `:153-171`).
- **Measured:** the one timed build took 333.37 s, return code 0 (§ The timed build).
- **Prior records:** DI-26-06; `S13_TIMEOUT_IDS` (`scripts/suite_shard_tools.py:239-248`).

### #11 tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist

- **Def:** tests/test_demo0_terminal_determinism.py:143
- **Cluster:** S13 timeouts
- **Observed:** FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
- **Cause:** no assertion ran. `_build_pair` (`tests/test_demo0_terminal_determinism.py:146`)
  raised `subprocess.TimeoutExpired` at `tests/test_demo0_terminal_determinism.py:83` on the
  first (seed 0) build, as in #10. Prior record: DI-26-06
  (`26-assessment-package-orchestration-entry-point/deferred-items.md:135`).
- **Measured:** the one timed build took 333.37 s, return code 0.
- **Prior records:** DI-26-06; `S13_TIMEOUT_IDS`.

### #12 tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected

- **Def:** tests/test_demo0_summary.py:407
- **Cluster:** provenance
- **Observed:** FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
- **Cause:** the first assertion, `assert _provenance_mismatches(committed) == []` at
  `tests/test_demo0_summary.py:409`, fails with a 2-item list, first item `'ems_commit'`, last
  ending `IES_MODIFIED'` (`EXTERNAL_REPOSITORIES_MODIFIED`), so the planted stale-value control
  after it does not run. `_provenance_mismatches` (`tests/test_demo0_summary.py:373-379`) compares
  the committed summary with the live sibling EMS checkout (`tests/test_demo0_summary.py:41`).
  Prior records: `40-six-shard-governed-suite/40-RULINGS-PASS1-ACCEPT.md:120`, `:140`, and
  `40-six-shard-governed-suite/40-RULINGS-EXPECTED-IDS.md:7`, `:13`.
- **Measured:** the committed `generated/demo/demo_0_summary.json:4` reads `"ems_commit":
  "62a8955dc28d9458cd1167fad314926e057c31fc"`, `:185` the branch
  `feature/ems-aa3-archive-applicability-authority`, `:187` `"ems_dirty_path_count": 116`, `:195`
  `"EXTERNAL_REPOSITORIES_MODIFIED": 0`. EMS record #1 printed HEAD
  `953901077f2a04fb3c7e335dfce392ca89950d3e`, that same branch, and 118 porcelain lines.
- **Prior records:** Phase 40 Addendum 3 Q6 ("List them as known failures (Recommended)");
  `40-RULINGS-EXPECTED-IDS.md` Q1 ("Approve").

### #13 tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value

- **Def:** tests/test_demo0_summary.py:403
- **Cluster:** provenance
- **Observed:** FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
- **Cause:** `assert _provenance_mismatches(_committed_summary()) == []` at
  `tests/test_demo0_summary.py:404` fails with the same 2-item list as #12 (`'ems_commit'` first).
  Prior records: `40-six-shard-governed-suite/40-RULINGS-PASS1-ACCEPT.md:120`, `:140`.
- **Measured:** as #12.
- **Prior records:** Phase 40 Addendum 3 Q6; `40-RULINGS-EXPECTED-IDS.md` Q1.

## Clusters

The columns "Fix paths" and "Outside?" are an agent reading, not a ruling. "Outside?" asks
whether a path lies outside the v6.1 permitted-path rule or CLAUDE.md § Scope. Each row's cells
are written out in the note of the same name below the table.

| Cluster | Ids | Shared cause | Fix paths | Outside? |
|---|---|---|---|---|
| DEMO-1A certification | #1-#3 | `evidence/` now exists | note C1 | yes, every path (C1) |
| reflog | #4-#7 | origin/main reflog is 0 bytes | note C2 | yes, every path (C2) |
| fence-mask | #8, #9 | fenced headings at `14-14-SUMMARY.md:118`, `:124` | note C3 | yes (C3) |
| S13 timeouts | #10, #11 | build exceeds the 180 s timeout | note C4 | yes (C4) |
| provenance | #12, #13 | DEMO-0 summary vs live EMS identity | note C5 | yes, every path (C5) |

- **C1 (agent reading, not a ruling).** Fix paths: the absence assertions in
  `tests/test_demo1a_certification_gate_record.py` and `tests/test_demo1a_certification_replay.py`
  (certification-digested; `31-RED-OBSERVATIONS.md:1402` option 3 says re-certification), or
  `evidence/demo1a_runs`. Outside: `evidence/` is always forbidden and bounded by CLAUDE.md §
  Scope amendment; neither test file is in any Phase 50 permitted-path list.
- **C2 (agent reading, not a ruling).** Fix paths: the reflog itself (DI-28-SUITE-01 says it
  cannot be recreated without fabrication, phase 28 `deferred-items.md:146`); or the assertions
  in `tests/test_demo1a_readonly_proof.py`; or a supersession record plus a rebuilt
  `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json`. Outside: `.git/` is not a repository
  file; the tests and the `docs/demo1a/` record are not in Phase 50's list.
- **C3 (agent reading, not a ruling).** Fix paths:
  `.planning/phases/14-v1-0-debt-triage/14-14-SUMMARY.md`, or the mask or check in
  `tests/test_governance_coverage_phase_fourteen_checkpoint.py`. Outside: the summary is a
  completed phase's file (S4 byte-unchanged); the test is not in Phase 50's list.
- **C4 (agent reading, not a ruling).** Fix paths: `tests/test_demo0_terminal_determinism.py:33`,
  or the build cost in `src/hayes_verify/demo0_summary.py`. Outside: neither is in Phase 50's
  list; its `src/` list is "none".
- **C5 (agent reading, not a ruling).** Fix paths: the sibling EMS tree, or a regenerated
  `generated/demo/demo_0_summary.json`, or `tests/test_demo0_summary.py`. Outside: the EMS tree
  and `generated/` are always forbidden; the test is not in Phase 50's list.

## Agent readings (agent reading, not a ruling)

- Each id's cluster agrees with `50-PREREGISTRATION.md` § A; sizes 3, 4, 2, 2, 2. The cluster is
  read from the cause shown in this run; it is an agent reading, not a ruling.
- #5 and #7 are attributed to the empty reflog (the same cause as #4) from the record's `REF`
  layer byte and DI-28-SUITE-01; this run's output for #5 shows only `all_layers_hold` False.
- #9 is attributed to #8 because its failure message names only #8's test and offenders.
- #12 and #13 now mismatch on `ems_commit`, where Phase 40 Addendum 3 recorded `ems_branch`. The
  EMS checkout's HEAD has moved since then (record #1). The first and last items are read from the
  truncated pytest repr; the middle of the list is not shown, but "2 more items" bounds it to two.
- The timed build took 333.37 s, about 1.8 times the prior range's upper end. No cause is
  claimed. The build ran alone (process count 0 at launch), straight after an 18-minute run.
- The § Clusters columns on fix paths and scope are readings for 50-02. Fix or keep is the
  developer's decision at that checkpoint (D50-03); nothing here recommends either.
