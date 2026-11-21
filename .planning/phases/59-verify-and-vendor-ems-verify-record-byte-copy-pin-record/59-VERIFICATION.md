---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
verified: 2026-11-21T15:30:42Z
verified_at_head: a34636bc30f1acd7515be0ce459d01f48de6972c
status: gaps_found
score: 4/5 roadmap success criteria fully verified (SC5 partial); 3/3 phase requirements satisfied
overrides_applied: 0
gaps:
  - truth: "ROADMAP 59-SC5: the ten EREG-01 test files rerun at the phase's end show no outcome change against the baseline"
    status: partial
    reason: >-
      The recorded phase-end rerun of the ten files (run A, 1089 passed, CHANGES 0) ran at 8afa7803ff
      (2026-11-20 20:47 -0500) inside plan 59-06. The phase did not end there. Gap plans 59-07 and 59-08
      then committed 14 more path changes up to HEAD a34636bc30. Outside .planning/ the only ones are
      tests/test_ems_v2_verify_record.py and tests/test_ems_v2_pin_copy.py. After 59-08, run B (348,
      RUNB-CHANGES 0) and POST_ROW_FILES (268, 0 red) were rerun, but run A was not. No ruling names this.
      R59E-01 and R59E-04 name the fixes and the review rounds, not the EREG rerun. No outcome change is
      observed or expected: the ten files read neither the two new test files nor the edited .py.txt
      checkers, as far as grep shows. This is a gap in how recent the evidence is, not a regression.
    artifacts:
      - path: ".planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-PHASE-END-RUN.txt"
        issue: "run_commit 8afa7803ff predates the 59-07/59-08 commits; the phase-end state at a34636bc30 is not what was measured"
    missing:
      - "Either rerun run A (the ten files, background, unpiped, no --basetemp) at HEAD and compare it with 59-EREG-BASELINE-RUN.txt node by node, recording the result"
      - "or a developer ruling, through the orchestrator's own AskUserQuestion, that accepts the 8afa7803ff run as Phase 59's phase-end EREG-01 result (override suggestion below)"
deferred: []
---

# Phase 59: Verify and Vendor -- EMS Verify Record, 2.0.3 Byte-Copy & Pin Record -- Verification Report

**Phase Goal:** Before any file names `1544dc19ba` as the current Hayes applicability pin, the developer's
three EMS verify steps have printed PASS and that is on the record (E1, E5, Q10). The v6.4 dispatch rule is
written down (Q9, Q11), and the EREG-01 baseline is measured before the first edit. A byte-copy is committed
with its git blob id, and a pin record under `docs/ems_v2/` declares the pin current (Q5, Q6). No agent
command runs in `../ems`.
**Verified:** 2026-11-21T15:30:42Z at HEAD `a34636bc30`
**Status:** gaps_found (one partial gap, SC5 recency; no regression observed)
**Re-verification:** No. This is the initial verification.

Every result below was produced by a command the verifier ran in its own process during this
verification. SUMMARY claims are cited only where they are the only record, and are marked as such.

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1 | `.planning/v6.4-DISPATCH-RULE.md` states Q9 with the exact permitted paths, and Q11. A committed check asserts that every v6.4 PLAN.md carries its permitted-paths section. A baseline of the ten EREG-01 files, with per-test outcomes, is committed before the first file outside `.planning/` is added. | VERIFIED | **The rule file.** It quotes Q9 and Q11 byte-for-byte as they appear in `.planning/v6.4-MILESTONE-START-RULINGS.md` (compared by reading both files). The five Q9 paths are listed in § The v6.4 rule.<br>**The check.** `59-DISPATCH-CHECK.py.txt` at HEAD prints `PLANS 8` / `PROBLEMS 0` with rc=0. `--self-test` prints `COVERAGE OK sub-rules=60 mutated=59 unreachable=1` / `SELF-TEST 99/99` with rc=0 and 0 FAIL lines. `grep -c "^## Permitted paths (v6.4 dispatch rule)"` gives 1 in each of 59-01..59-08.<br>**The baseline.** It was committed at 795b89251c and measured at `run_commit 4bb17d4313`. It has 1089 PASSED node lines for run A and 348 for run B. The first commit touching src/schemas/tests/scripts/docs/.gitignore/CLAUDE.md after the base is b550b89523. `git rev-list b550b89523 \| grep -c 795b89251c` = 1. Every commit from 2237ab9d23 through 795b89251c touches only `.planning/`. |
| SC2 | A Phase 59 record carries the developer's `!` output of the three verify steps verbatim, written by script. A committed check over it asserts three PASS results and the sha `1544dc19ba235d732c832d1651895550ed5a265d`. On a non-PASS, the phase stops. | VERIFIED (with disclosed deviations D-1, D-5) | **The record.** `59-EVER01-RECORD.md` was added once, at 42d8dc050d, and never modified. It holds the 13-line paste: steps (a) `{"status": "PASS", "mode": "AT_PIN", "deferred": ["PUBLICATION_RECORD_BINDING: ..."]}`, (b) `PASS` at 87a46d1 and (c) `PASS`. It states the D59-01 disclosures.<br>**The check.** `tests/test_ems_v2_verify_record.py` (rules V1-V9) passes. `test_the_record_has_no_problems` PASSED. V3 asserts status/mode/one deferred item, V5 and V6 the plain PASS lines, V7 the full pin line and V9 the three result keys. Each has a load-bearing mutant leg.<br>**The stop branch.** It was not exercised, because all three steps were PASS. |
| SC3 | The vendored copy and the pin record are first added in commits later than the commit adding the verify record and its check. The recorded blob id equals `git rev-parse HEAD:<copy path>`. A `tests/test_ems_v2_*.py` test checks the copy against `../ems` at the pin. | VERIFIED (with disclosed deviation D-2) | **Add order.** `git log --diff-filter=A`: verify record 42d8dc050d (19:23:59), check b550b89523 (19:27:28), then copy, sidecar and pin record all in 544f011779 (20:34:22). Each path has exactly one add commit. Ancestry: `git rev-list 544f011779` contains both 42d8dc050d and b550b89523 (count 1 each).<br>**Blob id.** The sidecar holds `e8637ed0aa94f616be1edcb96edb65a4d5a6843e` plus LF. `git rev-parse HEAD:docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` and `git hash-object` both give `e8637ed0aa94f616be1edcb96edb65a4d5a6843e`.<br>**Copy against EMS.** `test_the_copy_equals_the_authority_at_the_pin` PASSED (`-rA`). It reads `../ems` at 1544dc19ba through the four-verb reader. `test_the_pin_commit_is_the_2_0_3_publication` and `test_the_copy_and_pin_record_were_added_after_the_verify_record_and_its_test` PASSED.<br>**Location.** The copy is under `docs/ems_v2/`, not `tests/fixtures/ems_v2/`, which does not exist (D-2). |
| SC4 | The MDRT diff against 2237ab9d23 prints nothing, so the v1 chain keeps 62a8955. The added-paths diff lists only Q9 paths. | VERIFIED (with disclosed deviation D-3) | **MDRT** (output exact): `M	tests/suite_shards.json`. Nothing else.<br>**The manifest change** is +2/-0 (numstat `2 0`). The two lines `"tests/test_ems_v2_pin_copy.py",` and `"tests/test_ems_v2_verify_record.py",` are inserted at their sorted place in shard-3. Removing exactly those two lines from HEAD's manifest reproduces the 2237ab9d23 manifest byte for byte (`base==head-minus-rows: True`). Shard-3's list is sorted, and no non-`files` field changed. Each row landed in the same commit as its file: b550b89523 and dc362449fb are the only commits touching the manifest since the base.<br>**A diff** (output exact): `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`, `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json`, `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json.git-blob`, `tests/test_ems_v2_pin_copy.py`, `tests/test_ems_v2_verify_record.py`. All are under Q9 paths.<br>**The v1 constants.** `test_the_v1_chain_constants_keep_62a8955` passes (inside the 106). |
| SC5 | The ten EREG-01 files rerun at the phase's end show no outcome change against the baseline, or each change is ruled. | PARTIAL (gap) | **The recorded comparison.** The verifier re-ran `59-EREG-COMPARE.py.txt --baseline ... --phase-end ...`, which prints `UNCOMPARED C PASSED=33` / `RUNS A B` / `CHANGES 0` with rc=0. `--self-test` prints `COVERAGE OK sub-rules=21 mutated=21 unreachable=0` / `SELF-TEST 29/29`. The phase-end file has run A 1089 PASSED, B 348 and C 33, with no other outcome lines. `59-EREG-RULINGS.md` records that no question was needed.<br>**The gap.** That run A was taken at 8afa7803ff, before 59-07 and 59-08 (see the gap above). |

**Score:** 4/5 success criteria fully verified; SC5 partial.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `.planning/v6.4-DISPATCH-RULE.md` | Q9 and Q11 verbatim, permitted paths, R59-01/R59-03 exception | VERIFIED | added c7fb8fe14d |
| `59-DISPATCH-CHECK.py.txt` | plan permitted-paths check | VERIFIED | PROBLEMS 0 at HEAD; SELF-TEST 99/99 |
| `59-EREG-BASELINE-RUN.txt` | baseline before first non-.planning add | VERIFIED | 795b89251c, run_commit 4bb17d4313 |
| `59-EVER01-RECORD.md` | verbatim paste by script + disclosures | VERIFIED | single commit 42d8dc050d |
| `tests/test_ems_v2_verify_record.py` | committed check, PASS x3 + pin sha | VERIFIED | in 106 passed; shard-3 row |
| `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` + `.git-blob` | byte copy + blob id | VERIFIED | blob e8637ed0aa equals HEAD and the EMS blob at the pin |
| `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` | declares 1544dc19ba current; v1 chain stays at 62a8955 | VERIFIED | `current_hayes_applicability_pin: 1544dc19ba235d732c832d1651895550ed5a265d`, `v1_chain_pin: 62a8955dc2...`, no `87a46d1` |
| `tests/test_ems_v2_pin_copy.py` | copy vs ../ems at pin, add order, pin record | VERIFIED | in 106 passed |
| `59-COPY-PRECHECK.py.txt` | in-memory sweeps on copy | VERIFIED | `--copy ... --blob e8637ed0aa...` prints `PROBLEMS 0`; SELF-TEST 25/25 |
| `59-EREG-COMPARE.py.txt`, `59-EREG-PHASE-END-RUN.txt`, `59-EREG-RESULT.md`, `59-EREG-RULINGS.md` | phase-end comparison recorded | VERIFIED (recency gap, SC5) | CHANGES 0 reproduced |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| test_ems_v2_verify_record.py | 59-EVER01-RECORD.md | reads the record bytes; V1 pins the paste sha256 `8c4f21a6...` | WIRED | `test_the_record_on_disk_is_the_committed_blob` |
| test_ems_v2_pin_copy.py | ../ems at 1544dc19ba | `blob_at_commit(PIN, registry/archive_assessment_applicability_authority_v2.json, EMS_ROOT)` | WIRED | PASSED live, no skip tokens permitted (`test_the_module_never_bypasses_a_check`) |
| test_ems_v2_pin_copy.py | add order in git history | first-parent walk from HEAD to 2237ab9d23 | WIRED | asserts the verify record and check add-commits equal 42d8dc050d and b550b89523 |
| suite_shards.json | the two new test files | shard-3 rows | WIRED | partition invariant kept; rows only |

### Data-Flow Trace (Level 4)

Not applicable. The phase renders no dynamic UI; its artifacts are records and checks over committed bytes.

### Behavioral Spot-Checks (all run by the verifier)

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| v6.4 tests | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_verify_record.py tests/test_ems_v2_pin_copy.py` | `106 passed in 14.24s`, PYTEST_EXIT=0 | PASS |
| key nodes, per-node | same with `-rA` on 4 nodes | 4 PASSED (`4 passed in 13.71s`) | PASS |
| dispatch check | `59-DISPATCH-CHECK.py.txt` | `PLANS 8` / `PROBLEMS 0` | PASS |
| dispatch self-test | `... --self-test` | `SELF-TEST 99/99` | PASS |
| copy precheck | `--self-test`; `--copy docs/ems_v2/... --blob e8637ed0...` | `SELF-TEST 25/25`; `PROBLEMS 0` | PASS |
| EREG compare | `--self-test`; baseline vs phase-end | `SELF-TEST 29/29`; `CHANGES 0` | PASS |
| lint (only the two phase test files) | `ruff check tests/test_ems_v2_verify_record.py tests/test_ems_v2_pin_copy.py` | `All checks passed!` | PASS |

One pytest process at a time, in the foreground, with no `--basetemp`. The process count was 0 before the run. Pass or fail was read from pytest's summary line, never from a piped exit code. No full suite was run, and run A was not rerun (ruling Q3; the dispatch limited the verifier to targeted runs).

### Probe Execution

No `scripts/*/tests/probe-*.sh` is declared by the phase. Step 7c is not applicable.

### Requirements Coverage

| Requirement | Source Plan | Status | Evidence |
|-------------|-------------|--------|----------|
| EGOV-01 | 59-01, 59-06, 59-07, 59-08 | SATISFIED | SC1 rule file and check, PROBLEMS 0 over 8 plans, SELF-TEST 99/99 |
| EVER-01 | 59-03, 59-07, 59-08 | SATISFIED (disclosed D-1) | SC2; the run was the developer's own PowerShell, not `!`, as ruled in D59-01 |
| EPIN-01 | 59-04, 59-05, 59-07, 59-08 | SATISFIED (disclosed D-2) | SC3/SC4; the copy is under docs/ems_v2/ per R59-02 |
| EREG-01 | 59-02, 59-06, 59-07, 59-08 | NOT CLOSED HERE (verified in Phase 61, by design) | baseline measured before the first non-.planning add (VERIFIED); phase-end comparison performed and recorded (VERIFIED), but before 59-07/59-08 (gap) |

All IDs in plan frontmatter are accounted for. REQUIREMENTS.md maps no other ID to Phase 59, so there are no
orphans. The unticked checkboxes are deliberate, because the orchestrator ticks them by hand, so they are not a gap.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| (none) | - | `TBD`/`FIXME`/`XXX`/`TODO`/`HACK`/`PLACEHOLDER` | - | grep over both tests, the pin record, the dispatch rule, three checkers and two records: no hits |

**Threat-model audit (CLAUDE.md rule).** A scripted check covered every row of the last `<threat_model>` block of
59-01..59-08: 113 rows, 101 `mitigate` and 12 `accept`. Every `mitigate` row names a check, and every named
`test_*` function exists in the tree. This is a heuristic audit (pattern match on the mitigation cell), not a
semantic review of each row.

### Disclosed Deviations (departures from the literal SC/ROADMAP wording, each with its authority)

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
as a gap.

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
still completed: 1089 passed with exit 0.

**D-8 (not ruled, which makes it the gap).** SC5's phase-end rerun of the ten files predates 59-07 and 59-08.
No ruling covers it. See the Gaps Summary.

### Human Verification Required

None beyond the gap's decision. The D59-01 paste-authenticity limit was ruled, and the ruling accepted it.

### Gaps Summary

There is one gap, and it is partial. The phase-end EREG-01 rerun of the ten files was taken at 8afa7803ff,
during 59-06, which was then planned as the phase end. The two gap-closure plans, 59-07 and 59-08, came after it
and changed:
- the three `.py.txt` checkers;
- the two new `tests/test_ems_v2_*.py` files.

They reran run B (`RUNB-CHANGES 0`) and POST_ROW_FILES (268 passed, 0 red) at their end, but not run A. That
claim is taken from the SUMMARYs: the verifier did not reproduce those background runs, because ruling Q3 and the
dispatch limited it to targeted runs.

Nothing suggests an outcome change, since none of the ten files reads the changed paths. Even so, SC5's literal
"at the phase's end" is not met, and no developer ruling names the omission. Phase 61 SC5 reruns the ten files
against this baseline later. It is not counted as deferred, because Phase 61 must also state "the EREG-01 result
for each of phases 59, 60 and 61", and Phase 59's stated result would otherwise rest on a pre-gap-closure run.

There are two ways to close it:
- **(a) Rerun run A at HEAD.** In the background, unpiped, with no `--basetemp`, and Kernel-Power read for the
  window. Compare it node by node with 59-EREG-COMPARE and record the result.
- **(b) A developer ruling.** If the developer accepts the 8afa7803ff run, add the following to this file's
  frontmatter:

```yaml
overrides:
  - must_have: "ROADMAP 59-SC5: the ten EREG-01 test files rerun at the phase's end show no outcome change against the baseline"
    reason: "Run A at 8afa7803ff (59-06) is accepted as Phase 59's phase-end result; 59-07/59-08 changed only .planning checkers and the two new test files, and run B and POST_ROW_FILES were rerun after 59-08 with no change"
    accepted_by: "<developer>"
    accepted_at: "<ISO timestamp>"
```

Everything else holds when checked against the code and git history:
- verify-first ordering;
- blob identity, both to HEAD and to `../ems` at the pin;
- the pin record;
- the v1 chain at 62a8955;
- new files only, with the ruled manifest-row exception measured as rows only;
- the dispatch rule and its check.

---

_Verified: 2026-11-21T15:30:42Z_
_Verifier: Claude (gsd-verifier)_
