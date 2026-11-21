---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
verified: 2026-11-21T16:02:38Z
verified_at_head: 629a968aaf3f4de57a02e959daaffae9964c522b
status: passed
score: 5/5 roadmap success criteria verified; 3/3 phase requirements satisfied
overrides_applied: 0
re_verification:
  previous_status: gaps_found
  previous_score: 4/5 (SC5 partial)
  previous_report_commit: e99e08733c
  gaps_closed:
    - "ROADMAP 59-SC5: the ten EREG-01 test files rerun at the phase's end show no outcome change against the baseline -- closed by R59E-08 ('Re-run the ten files (Recommended)', 91c719f9c7) and 59-EREG-SC5-RERUN.txt (e99e08733c, run_commit 91c719f9c7); the verifier's own compare run prints RUNS A B / CHANGES 0"
  gaps_remaining: []
  regressions: []
gaps: []
deferred: []
---

# Phase 59: Verify and Vendor -- EMS Verify Record, 2.0.3 Byte-Copy & Pin Record -- Verification Report

**Phase Goal:** Before any file names `1544dc19ba` as the current Hayes applicability pin, the developer's
three EMS verify steps have printed PASS and that is on the record (E1, E5, Q10). The v6.4 dispatch rule is
written down (Q9, Q11), and the EREG-01 baseline is measured before the first edit. A byte-copy is committed
with its git blob id, and a pin record under `docs/ems_v2/` declares the pin current (Q5, Q6). No agent
command runs in `../ems`.
**Verified:** 2026-11-21T16:02:38Z at HEAD `629a968aaf`
**Status:** passed
**Re-verification:** Yes. This follows the first-round report committed at e99e08733c (gaps_found, 4/5, SC5
partial), after ruling R59E-08 and the SC5 re-run.

Every result below was produced by a command the verifier ran in its own process during this
verification, unless it is marked as taken from the first round or from a SUMMARY. SUMMARY claims are cited
only where they are the only record, and are marked as such.

## Re-verification (round 2)

**What was re-measured for the gap (SC5).**

| Check | Command / method | Result | Status |
|-------|------------------|--------|--------|
| Compare, pinned 4-argument form | `./.venv/Scripts/python.exe -B 59-EREG-COMPARE.py.txt --baseline 59-EREG-BASELINE-RUN.txt --phase-end 59-EREG-SC5-RERUN.txt` (no options) | `RUNS A B` / `CHANGES 0`, rc=0 (not piped) | PASS |
| Compare self-test | `... --self-test` | `COVERAGE OK sub-rules=21 mutated=21 unreachable=0` / `SELF-TEST 29/29`, rc=0, 0 FAIL lines | PASS |
| run_commit descends from 59-08 | `git rev-list 91c719f9c7... \| grep -cx <full sha>` for a34636bc30, b226fb18ae, 820eb1778a | 1 each; run_commit itself is in `git rev-list HEAD` (count 1) | PASS |
| Nothing between 59-08 and run_commit outside .planning/ | `git diff --name-only a34636bc30 91c719f9c7` | only `59-RULINGS-EXECUTE.md` (the R59E-08 append) | PASS |
| Nothing between run_commit and HEAD outside .planning/ | `git diff --name-only 91c719f9c7 HEAD` | 5 paths, all under `.planning/` (REQUIREMENTS.md, SC5-RERUN, SC5-RESULT, VALIDATION, VERIFICATION); 0 outside | PASS |
| Command lines equal the baseline's | byte comparison (script reading both files as bytes) of every `# command:` line per run | run A EQUAL, run B EQUAL; `worktree_diff_names`, `worktree_diff_sha256` (`d84eeab9...`) and `pytest_exit` lines also EQUAL; only `run_commit` differs; 0 CR bytes in either file | PASS |
| Record integrity | `git hash-object` vs `git rev-parse HEAD:<path>` | SC5-RERUN `e08c0475...`, SC5-RESULT `dd5cc367...`, BASELINE `93a43a3c...`, COMPARE `19dd61bd...`: disk equals HEAD; SC5-RERUN and SC5-RESULT each have a single commit (e99e08733c); BASELINE still only 795b89251c | PASS |
| Run windows | from the record header | A: 15:39:37Z-15:50:14Z, `1089 passed in 635.89s`, `pytest_exit: 0`; B: 15:50:45Z-15:56:24Z, `348 passed in 338.50s`, `pytest_exit: 0`; `kernel_power_506_507: none` for both | taken from the record (not re-run, per dispatch) |

The ten files and run B were not re-run by the verifier. The dispatch named the transcript as the evidence,
and a re-run would duplicate about 16 minutes of measurement.

**R59E-08, quoted verbatim from 59-RULINGS-EXECUTE.md (committed at 91c719f9c7).**

> **Question as asked:** Phase 59's verifier passed 4 of 5 success criteria. The gap is SC5: the end-of-phase run of the ten EREG-01 regression test files was taken at 8afa7803ff, during 59-06. Plans 59-07 and 59-08 came after that run. Outside .planning/, those two plans changed only tests/test_ems_v2_pin_copy.py and tests/test_ems_v2_verify_record.py. The verifier found that none of the ten files reads either of them, and no ruling covers the stale run. How should SC5 be closed?

Option selected (verbatim): "Re-run the ten files (Recommended)", whose text is: "The orchestrator re-runs run A
(the ten files) at HEAD in the background, using the 59-06 method, and compares it with the baseline using the
59-EREG-COMPARE script. Any change in outcome comes back to you test by test and is not repaired. The verifier
then runs again." Free-text notes (verbatim): none.

**Does the record do what the selected option says?**
- Run A at HEAD: yes. run_commit 91c719f9c7 was HEAD when the run was taken; it is the R59E-08 commit, and it
  contains every 59-08 commit.
- In the background, 59-06 method: the record says one background pytest, process count 0, no `--basetemp`,
  Kernel-Power read. The command line is byte-equal to the baseline's run A command, which is the 59-06 form.
  The process-count and background claims are the orchestrator's (59-EREG-SC5-RESULT.md); the verifier cannot
  re-observe them.
- Compared with the baseline using 59-EREG-COMPARE: yes, reproduced here (`CHANGES 0`).
- Changes back to the developer test by test: none arose, so none was owed.
- The verifier runs again: this report.

Running B as well is beyond the option text. It is a disclosed deviation, not a problem (D-9 below).

**Regression checks of SC1-SC4 and the requirements at HEAD** are in the truths table and the spot-checks
below. All held.

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1 | `.planning/v6.4-DISPATCH-RULE.md` states Q9 with the exact permitted paths, and Q11. A committed check asserts that every v6.4 PLAN.md carries its permitted-paths section. A baseline of the ten EREG-01 files, with per-test outcomes, is committed before the first file outside `.planning/` is added. | VERIFIED (round 2 regression check: holds) | **Round 2.** `59-DISPATCH-CHECK.py.txt --end HEAD` prints `PLANS 8` / `PROBLEMS 0`, rc=0. `--self-test` prints `COVERAGE OK sub-rules=60 mutated=59 unreachable=1` / `SELF-TEST 99/99`, rc=0, 0 FAIL lines. The baseline is unchanged since 795b89251c (single commit, disk equals HEAD).<br>**First round (carried).** The rule file quotes Q9 and Q11 byte-for-byte as they appear in `.planning/v6.4-MILESTONE-START-RULINGS.md` (compared by reading both files). The five Q9 paths are listed in § The v6.4 rule. `grep -c "^## Permitted paths (v6.4 dispatch rule)"` gives 1 in each of 59-01..59-08. The baseline was committed at 795b89251c and measured at `run_commit 4bb17d4313`. It has 1089 PASSED node lines for run A and 348 for run B. The first commit touching src/schemas/tests/scripts/docs/.gitignore/CLAUDE.md after the base is b550b89523. `git rev-list b550b89523 \| grep -c 795b89251c` = 1. Every commit from 2237ab9d23 through 795b89251c touches only `.planning/`. |
| SC2 | A Phase 59 record carries the developer's `!` output of the three verify steps verbatim, written by script. A committed check over it asserts three PASS results and the sha `1544dc19ba235d732c832d1651895550ed5a265d`. On a non-PASS, the phase stops. | VERIFIED (with disclosed deviations D-1, D-5; round 2: holds) | **Round 2.** `59-EVER01-RECORD.md` still has a single commit, 42d8dc050d. The 106-test run passes, which includes `tests/test_ems_v2_verify_record.py`.<br>**First round (carried).** The record holds the 13-line paste: steps (a) `{"status": "PASS", "mode": "AT_PIN", "deferred": ["PUBLICATION_RECORD_BINDING: ..."]}`, (b) `PASS` at 87a46d1 and (c) `PASS`. It states the D59-01 disclosures. `tests/test_ems_v2_verify_record.py` (rules V1-V9): `test_the_record_has_no_problems` PASSED. V3 asserts status/mode/one deferred item, V5 and V6 the plain PASS lines, V7 the full pin line and V9 the three result keys. Each has a load-bearing mutant leg.<br>**The stop branch.** It was not exercised, because all three steps were PASS. |
| SC3 | The vendored copy and the pin record are first added in commits later than the commit adding the verify record and its check. The recorded blob id equals `git rev-parse HEAD:<copy path>`. A `tests/test_ems_v2_*.py` test checks the copy against `../ems` at the pin. | VERIFIED (with disclosed deviation D-2; round 2: holds) | **Round 2.** `git log --diff-filter=A`: verify record 42d8dc050d, check b550b89523, copy and pin record 544f011779, pin-copy test dc362449fb, one add commit each. The sidecar holds `e8637ed0aa94f616be1edcb96edb65a4d5a6843e`, and `git rev-parse HEAD:docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` gives the same. The 106-test run, which includes `test_the_copy_equals_the_authority_at_the_pin`, passes. No path under docs/tests/src/schemas/scripts changed between a34636bc30 and HEAD.<br>**First round (carried).** Add times: verify record 19:23:59, check 19:27:28, copy, sidecar and pin record 20:34:22. Ancestry: `git rev-list 544f011779` contains both 42d8dc050d and b550b89523 (count 1 each). `git hash-object` also gives `e8637ed0aa...`. `test_the_copy_equals_the_authority_at_the_pin` PASSED (`-rA`); it reads `../ems` at 1544dc19ba through the four-verb reader. `test_the_pin_commit_is_the_2_0_3_publication` and `test_the_copy_and_pin_record_were_added_after_the_verify_record_and_its_test` PASSED.<br>**Location.** The copy is under `docs/ems_v2/`, not `tests/fixtures/ems_v2/`, which does not exist (D-2). |
| SC4 | The MDRT diff against 2237ab9d23 prints nothing, so the v1 chain keeps 62a8955. The added-paths diff lists only Q9 paths. | VERIFIED (with disclosed deviation D-3; round 2: holds) | **Round 2** (output exact). `git diff --name-status --diff-filter=MDRT 2237ab9d23 HEAD -- src schemas tests scripts docs .gitignore` prints `M	tests/suite_shards.json` and nothing else; `git diff --numstat` for the manifest gives `2 0`. `git diff --name-only --diff-filter=A 2237ab9d23 HEAD -- src schemas tests scripts docs` prints `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`, `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json`, `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json.git-blob`, `tests/test_ems_v2_pin_copy.py`, `tests/test_ems_v2_verify_record.py`. All are under Q9 paths. Both outputs are identical to the first round.<br>**First round (carried).** The two lines `"tests/test_ems_v2_pin_copy.py",` and `"tests/test_ems_v2_verify_record.py",` are inserted at their sorted place in shard-3. Removing exactly those two lines from HEAD's manifest reproduces the 2237ab9d23 manifest byte for byte (`base==head-minus-rows: True`). Shard-3's list is sorted, and no non-`files` field changed. Each row landed in the same commit as its file: b550b89523 and dc362449fb are the only commits touching the manifest since the base. `test_the_v1_chain_constants_keep_62a8955` passes (inside the 106). |
| SC5 | The ten EREG-01 files rerun at the phase's end show no outcome change against the baseline, or each change is ruled. | VERIFIED (gap closed by R59E-08 and the re-run; disclosed deviation D-9) | **The re-run.** `59-EREG-SC5-RERUN.txt` (e99e08733c) has run A at run_commit 91c719f9c7, `1089 passed`, `pytest_exit: 0`, and run B, `348 passed`, `pytest_exit: 0`. run_commit descends from every 59-08 commit, and only `.planning/` paths changed between it and HEAD, so it measures the phase-end code state.<br>**The comparison.** The verifier re-ran the pinned 4-argument form: `RUNS A B` / `CHANGES 0`, rc=0. `--self-test`: `SELF-TEST 29/29`, `COVERAGE OK sub-rules=21 mutated=21 unreachable=0`. The run A and run B command lines are byte-equal to the baseline's.<br>**No change arose,** so no per-test question was owed.<br>**History.** The first-round gap was that the earlier phase-end run (59-EREG-PHASE-END-RUN.txt, run A at 8afa7803ff) predated 59-07 and 59-08 (D-8, now closed). |

**Score:** 5/5 success criteria verified.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `.planning/v6.4-DISPATCH-RULE.md` | Q9 and Q11 verbatim, permitted paths, R59-01/R59-03 exception | VERIFIED | added c7fb8fe14d |
| `59-DISPATCH-CHECK.py.txt` | plan permitted-paths check | VERIFIED | `--end HEAD`: PROBLEMS 0 at 629a968aaf; SELF-TEST 99/99 |
| `59-EREG-BASELINE-RUN.txt` | baseline before first non-.planning add | VERIFIED | 795b89251c, run_commit 4bb17d4313; unchanged since |
| `59-EVER01-RECORD.md` | verbatim paste by script + disclosures | VERIFIED | single commit 42d8dc050d |
| `tests/test_ems_v2_verify_record.py` | committed check, PASS x3 + pin sha | VERIFIED | in 106 passed; shard-3 row |
| `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` + `.git-blob` | byte copy + blob id | VERIFIED | blob e8637ed0aa equals HEAD and the EMS blob at the pin |
| `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` | declares 1544dc19ba current; v1 chain stays at 62a8955 | VERIFIED | `current_hayes_applicability_pin: 1544dc19ba235d732c832d1651895550ed5a265d`, `v1_chain_pin: 62a8955dc2...`, no `87a46d1` (first round; file unchanged since) |
| `tests/test_ems_v2_pin_copy.py` | copy vs ../ems at pin, add order, pin record | VERIFIED | in 106 passed |
| `59-COPY-PRECHECK.py.txt` | in-memory sweeps on copy | VERIFIED | first round: `--copy ... --blob e8637ed0aa...` prints `PROBLEMS 0`; SELF-TEST 25/25 (not re-run; no change since a34636bc30 outside .planning/, and this file is unchanged) |
| `59-EREG-COMPARE.py.txt`, `59-EREG-PHASE-END-RUN.txt`, `59-EREG-RESULT.md`, `59-EREG-RULINGS.md` | first phase-end comparison recorded | VERIFIED (superseded for SC5 by the re-run) | first-round CHANGES 0 at 8afa7803ff |
| `59-EREG-SC5-RERUN.txt`, `59-EREG-SC5-RESULT.md` | SC5 re-run under R59E-08 | VERIFIED | single commit e99e08733c; disk equals HEAD; CHANGES 0 reproduced |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| test_ems_v2_verify_record.py | 59-EVER01-RECORD.md | reads the record bytes; V1 pins the paste sha256 `8c4f21a6...` | WIRED | `test_the_record_on_disk_is_the_committed_blob` |
| test_ems_v2_pin_copy.py | ../ems at 1544dc19ba | `blob_at_commit(PIN, registry/archive_assessment_applicability_authority_v2.json, EMS_ROOT)` | WIRED | PASSED live, no skip tokens permitted (`test_the_module_never_bypasses_a_check`) |
| test_ems_v2_pin_copy.py | add order in git history | first-parent walk from HEAD to 2237ab9d23 | WIRED | asserts the verify record and check add-commits equal 42d8dc050d and b550b89523 |
| suite_shards.json | the two new test files | shard-3 rows | WIRED | partition invariant kept; rows only |
| 59-EREG-SC5-RERUN.txt | 59-EREG-BASELINE-RUN.txt | 59-EREG-COMPARE pinned run set A B, baseline sha256 pin | WIRED | `RUNS A B` / `CHANGES 0` |

### Data-Flow Trace (Level 4)

Not applicable. The phase renders no dynamic UI; its artifacts are records and checks over committed bytes.

### Behavioral Spot-Checks

Round 2 (run by this verifier at HEAD 629a968aaf):

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| v6.4 tests | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_verify_record.py tests/test_ems_v2_pin_copy.py` | `106 passed in 16.02s`, PYTEST_EXIT=0 (exit captured unpiped) | PASS |
| dispatch check | `59-DISPATCH-CHECK.py.txt --end HEAD` | `PLANS 8` / `PROBLEMS 0`, rc=0 | PASS |
| dispatch self-test | `... --self-test` | `SELF-TEST 99/99`, 0 FAIL | PASS |
| EREG compare (SC5 re-run) | 4-argument form, no options | `RUNS A B` / `CHANGES 0`, rc=0 | PASS |
| EREG compare self-test | `... --self-test` | `SELF-TEST 29/29`, 0 FAIL | PASS |
| SC4 MDRT | `git diff --name-status --diff-filter=MDRT 2237ab9d23 HEAD -- src schemas tests scripts docs .gitignore` | `M	tests/suite_shards.json` only | PASS (D-3) |
| SC4 A | `git diff --name-only --diff-filter=A 2237ab9d23 HEAD -- src schemas tests scripts docs` | five Q9-path files | PASS |

First round (carried, at a34636bc30): key nodes per-node with `-rA` gave 4 PASSED (`4 passed in 13.71s`); copy
precheck `SELF-TEST 25/25` and `PROBLEMS 0`; `ruff check tests/test_ems_v2_verify_record.py
tests/test_ems_v2_pin_copy.py` gave `All checks passed!`. These were not re-run, because neither test file nor
the precheck changed after a34636bc30.

One pytest process at a time, in the foreground, with no `--basetemp`. The process count was 0 before the run.
Pass or fail was read from pytest's summary line and an unpiped exit code, never from a piped exit code. No full
suite was run, and neither run A nor run B was re-run by the verifier (ruling Q3; the dispatch named the
transcript as the evidence).

### Probe Execution

No `scripts/*/tests/probe-*.sh` is declared by the phase. Step 7c is not applicable.

### Requirements Coverage

| Requirement | Source Plan | Status | Evidence |
|-------------|-------------|--------|----------|
| EGOV-01 | 59-01, 59-06, 59-07, 59-08 | SATISFIED | SC1 rule file and check, `--end HEAD` PROBLEMS 0 over 8 plans, SELF-TEST 99/99 (round 2) |
| EVER-01 | 59-03, 59-07, 59-08 | SATISFIED (disclosed D-1, D-5) | SC2; the run was the developer's own PowerShell, not `!`, as ruled in D59-01 |
| EPIN-01 | 59-04, 59-05, 59-07, 59-08 | SATISFIED (disclosed D-2) | SC3/SC4; the copy is under docs/ems_v2/ per R59-02 |
| EREG-01 | 59-02, 59-06, 59-07, 59-08 | NOT CLOSED HERE (verified in Phase 61, by design) | Phase 59's part holds: baseline measured before the first non-.planning add, and phase-end comparison at a post-59-08 commit with CHANGES 0 |

All IDs in plan frontmatter are accounted for. REQUIREMENTS.md maps no other ID to Phase 59, so there are no
orphans. The [x] ticks on EGOV-01, EVER-01 and EPIN-01 (629a968aaf) are the orchestrator's bookkeeping and were
not used as evidence (D-11). The verdicts above come from the checks.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| (none) | - | `TBD`/`FIXME`/`XXX`/`TODO`/`HACK`/`PLACEHOLDER` | - | first round: grep over both tests, the pin record, the dispatch rule, three checkers and two records, no hits. Round 2: grep over 59-EREG-SC5-RESULT.md and 59-EREG-SC5-RERUN.txt, no hits |

**Threat-model audit (CLAUDE.md rule; first round, carried).** A scripted check covered every row of the last
`<threat_model>` block of 59-01..59-08: 113 rows, 101 `mitigate` and 12 `accept`. Every `mitigate` row names a
check, and every named `test_*` function exists in the tree. This is a heuristic audit (pattern match on the
mitigation cell), not a semantic review of each row. No plan was added or edited since, so it was not re-run.

### Disclosed Deviations (departures from the literal SC/ROADMAP wording, each with its authority)

D-1 to D-7 are carried from the first round unchanged. D-8 is now closed. D-9 to D-11 are new in round 2.

**D-1. SC2 / EVER-01 / the goal: "the developer's `!` output".** The three steps were not run through `!`. The
developer ran them in their own PowerShell in a different clone (`C:\Users\OMack\ems`) and pasted the
terminal text. The paste reached the file through model text, and nothing outside the paste can confirm the
bytes. Authority: **D59-01**, committed at f443a6cb86 (59-DISCUSSION-LOG.md; 59-CONTEXT.md, with the line
count corrected at 257c663782). The question was asked as follows:

> "D59-01: You ran the three EMS verify steps in your own PowerShell in C:\Users\OMack\ems and pasted the terminal text: (a) --validate --at-pin gave PASS, mode AT_PIN, one deferred item PUBLICATION_RECORD_BINDING; (b) --validate at 87a46d147413 gave PASS; (c) the notice builder --validate on the feature branch gave PASS. Q10 said 'your pasted `!` output'. How should the EVER-01 record treat this paste?"

The option selected was "The paste counts, disclose it (Recommended)": "The record commits your paste byte for
byte from the saved copy, and states that it came from your own terminal in C:\Users\OMack\ems rather than
through `!`. You ran it and you supplied it, which is the substance of Q10. The check asserts (a) PASS + AT_PIN +
exactly one deferred item, then (b) PASS, then (c) PASS."

The record states both disclosures. The different clone is reconciled by **D59-02** ("../ems, you fetch the
pin (Recommended)", same commit). The developer's `!` fetch and `cat-file -t` output (`commit`) is embedded in
59-EPIN01-COPY-RECORD.md. The transcription-through-model-text limit is inherent in the ruled option, which
adopts a paste. The verifier cannot confirm the paste against its saved scratch copy, which sits in another
session's scratchpad. Within the repo, V1 pins its sha256 (`8c4f21a6...`) and the record has a single commit.

**D-2. SC3 / EPIN-01 / the goal: the copy goes "under `tests/fixtures/ems_v2/`".** It went to `docs/ems_v2/`.
Authority: **R59-02**, committed at 818a63c7bf (59-RULINGS-PLAN.md). Question as asked:

> "R59-02 (fixture census). tests/test_demo2_fixture_sweep.py pins EXPECTED_CENSUS json_files=34 across all of tests/fixtures/, and scans every fixture for EMS record-like keys (signature, attestation, findings, issued_by...) and an EMS issuer, including as text in non-JSON files. D59-03 put the vendored 2.0.3 copy in tests/fixtures/ems_v2/, which would make the count 35 and expose bytes I can't see to that key scan. Where should the copy go?"

The option selected was "docs/ems_v2/ instead (Recommended)": "The copy and its blob-id sidecar go under
docs/ems_v2/, also a Q9-permitted path that no fixture sweep reads. ... D59-03's command changes only in its
target directory."

**D-3. SC4: the MDRT diff should print nothing, but it prints `M	tests/suite_shards.json`.** Authority:
**R59-01**, committed at 818a63c7bf, selected "Allow row-append only (Recommended)": "A narrow exception to Q9 for
v6.4: each new tests/test_ems_v2_*.py file's path is appended to one shard's files list in suite_shards.json, in
the same commit, with no other byte of the manifest changed (seconds, collected and shard order kept). A test
checks that. Any other test the edit turns red (e.g. the v6.2 packet) comes to you."

The row form was settled by **R59-03**, committed at 0de446f5e4, selected "Yes, sorted insert in shard-3
(Recommended)": "Each new row is one added line at its sorted position in shard-3's files list, and no existing
line changes. The check stays the same: removing the ems_v2 rows gives back the manifest at 2237ab9d23, byte for
byte."

The verifier measured this: two inserted lines, no deleted line, removal gives the base bytes, sorted, and same
commit as each file. The test-file check R59-01 requires is leg D7 of the dispatch check, which is a `.py.txt`,
not a pytest test. That is within "A test checks that" read as "a committed check". It is noted, not counted
as a gap. Round 2 re-measured the MDRT output and numstat `2 0`; both are unchanged.

**D-4. ROADMAP Q6 / the goal: "the developer shows the 2.0.3 authority with `!`" (Q6 offered `git show`).** The
bytes never passed through the conversation. The developer listed the candidates (`! git -C ../ems ls-tree`)
and wrote the file by `cmd //c` redirection of `cat-file blob`. The orchestrator checked the blob id.
Authority: **D59-03**, committed at f443a6cb86, selected "You copy it with cmd redirection (Recommended)".

The ls-tree listed four candidates, which D59-03 makes a stop for the developer. The developer was asked twice
(59-EPIN01-COPY-RECORD.md, committed at 544f011779):
- First answer, verbatim: "registry/archive_assessment_applicability_authority.json".
- That blob was the v1 authority, so the question was asked again: "authority_v2.json instead".
Both answers are on the record.

The `//c` form is the R59-02 scope note's "settled first by the developer's probe". That note is the
orchestrator's reading, not ruled text. It is harmless here because blob-id equality proves the bytes.

**D-5. SC2: the full sha `1544dc19ba235d732c832d1651895550ed5a265d` is not in the paste.** The paste shows only
`1544dc1`. The record's `pin:` line takes the full sha from ruling **E1** (aca959a35f, question text: "pins
EMS-AA3-ARCHIVE-APPLICABILITY-AUTHORITY-2.0.3 at 1544dc19ba235d732c832d1651895550ed5a265d"), and the record
says so. V4 ties the abbreviation to the full sha. `test_the_pin_commit_is_the_2_0_3_publication` ties the full
sha to the EMS commit subject. SC2's literal requirement, that a check over the record asserts the sha, holds.
This is disclosed so that it is not read as the paste having printed the full sha.

**D-6. ROADMAP "Plans: 6 plans (59-01..59-06)".** Eight plans exist. 59-07 and 59-08 are gap-closure plans
authorised by:
- **R59E-01**, committed at 5aa0e4add0: "Gap-close all 9 warnings (Recommended)".
- **R59E-04**, committed at df4d5d45d3: "Gap-close all 5, no further review (Recommended)".

Their in-execution departures are ruled as follows:
- R59E-02, committed at 993e11c298: "Record as measured, go on (Recommended)".
- R59E-03, committed at fc5c2441bd: "Compare with CRs stripped (Recommended)".
- R59E-05, committed at ae28f1d802: "Re-target to absent names (Recommended)".
- R59E-06, committed at 7b375d88ad: "Judge Q4 on its D1 part only (Recommended)".
- R59E-07, committed at 7b375d88ad: "Yes, within R59E-05 (Recommended)".

The ROADMAP plan list and checkboxes are the orchestrator's tracking, not an SC.

**D-7 (information).** Historical figures no longer reproduce:
- the `SELF-TEST 18/18` (59-01), `9/9` and `6/6` lines;
- 59-EREG-RESULT.md's `PLANS 6`;
- the baseline-against-itself `CHANGES 0`, which now gives `FORMAT.identical`.

They no longer reproduce because the checkers were strengthened. 59-07-SUMMARY and 59-08-SUMMARY § Notes
disclose this. The current values were re-measured above.

During the phase-end run A window, Kernel-Power 506 and 507 were recorded (01:48:07Z and 01:57:02Z). The run
still completed: 1089 passed with exit 0. (This is the 8afa7803ff run. The round-2 re-run records
`kernel_power_506_507: none` for both windows.)

**D-8 (CLOSED in round 2).** First-round text: "SC5's phase-end rerun of the ten files predates 59-07 and 59-08.
No ruling covers it." It is now ruled and closed. Authority: **R59E-08**, committed at 91c719f9c7, option
selected (verbatim) "Re-run the ten files (Recommended)"; the question is quoted in full in § Re-verification
above. The re-run is 59-EREG-SC5-RERUN.txt (e99e08733c, run_commit 91c719f9c7, a descendant of a34636bc30).
The verifier's own compare run prints `RUNS A B` / `CHANGES 0`. The first-round override suggestion
(accept the 8afa7803ff run) was not taken; the developer chose the other option, so no override is recorded.

**D-9 (new). Run B was re-run beyond R59E-08's option text, after an A-only comparison was tried first.** The
selected option names run A only. The orchestrator first compared A alone with `--runs A --uncompared ""`. That
printed `FORMAT run B absent from the phase-end record [FORMAT.absent]` / `RUNS A` / `CHANGES 1` /
`COMPARE_EXIT=1`, which is a run-set refusal, not an outcome change. The orchestrator then re-ran B and compared in
the pinned 4-argument form. Disclosed by the orchestrator in 59-EREG-SC5-RESULT.md § Disclosure, and in the record
header ("run B is an agent choice (planner), not a ruling").

The verifier's judgement: this is a disclosed deviation, not a problem.
- B is a read-only, fixture-only test run of the same kind A is. It authorizes nothing and changes no file outside
  the record. The worktree diff sha256 is unchanged across both windows.
- It was needed to use the comparison the option names. Since 59-08 (WR59R2-03), `59-EREG-COMPARE.py.txt` pins run
  set A B for Phase 59 and refuses any other set, as shown by its self-test leg e23 `FORMAT.runs`.
- It does not widen the ruling. Its result (`348 passed`, CHANGES 0) is extra evidence, and it is not counted as
  something R59E-08 approved.
- Two limits remain. The A-only attempt is known only from the orchestrator's transcription, because its record
  was overwritten before commit. And that attempt used the `--runs`/`--uncompared` options, which the R59E-08
  option did not name. Neither affects the committed result: the committed comparison is the pinned form, and
  the verifier reproduced it.

**D-10 (new, information). R59E-08's question slightly strengthened the first-round finding.** The question
says "The verifier found that none of the ten files reads either of them". The first-round report said "as far
as grep shows". The developer chose the re-run, which measures rather than relying on that claim, so the
difference had no effect on the outcome. It is recorded so that the question is not read as a stronger finding
than the verifier made.

**D-11 (new, information). Requirement ticks.** 629a968aaf ticked EGOV-01, EVER-01 and EPIN-01 in
`.planning/REQUIREMENTS.md` and set 59-VALIDATION.md to validated, before this run. The diff changes only the
three checkboxes and three status cells. The verifier did not use them as evidence. Each requirement was judged
from the checks above, and the judgement agrees with the ticks. EREG-01 stays unticked, which is correct: it
closes in Phase 61.

### Human Verification Required

None. The D59-01 paste-authenticity limit was ruled, and the ruling accepted it. The SC5 decision was ruled
(R59E-08) and carried out.

### Gaps Summary

No gaps remain. The single first-round gap (SC5, recency of the phase-end run) is closed by measurement. Run A
of the ten EREG-01 files was taken at 91c719f9c7, which contains every 59-07 and 59-08 commit, with only
`.planning/` changes between it and HEAD. Its command line is byte-equal to the baseline's, and the pinned
compare prints `CHANGES 0` when the verifier runs it.

Everything else still holds when checked against the code and git history at 629a968aaf:
- verify-first ordering;
- blob identity, both to HEAD and to `../ems` at the pin;
- the pin record;
- the v1 chain at 62a8955;
- new files only, with the ruled manifest-row exception measured as rows only;
- the dispatch rule and its check.

---

_Verified: 2026-11-21T16:02:38Z (round 2; round 1 at 2026-11-21T15:30:42Z, a34636bc30)_
_Verifier: Claude (gsd-verifier)_
