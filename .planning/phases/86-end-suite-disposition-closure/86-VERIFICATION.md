---
phase: 86-end-suite-disposition-closure
verified: 2026-12-16T03:50:33Z
status: passed
score: 4/4 must-haves verified
overrides_applied: 0
head: 8305a08877
phase_base: 8e340fca6e
---

# Phase 86: End Suite & Disposition Closure Verification Report

**Phase Goal (ROADMAP.md, verbatim):** Before the freeze, two successors are built RED first:
- **A pre-registration checker** that succeeds CHECK83. It fixes CR83-CR-03/04, WR-01/03/04 and IN-05, and adds the
  pass-2 registration form.
- **A disposition checker** that succeeds ENDCHK. It fixes CR83-IN-04, CR83G-WR-01..03 and CR83G-IN-01.

The governed six-shard suite then runs once at a frozen commit, in the background, by the orchestrator. The 11 v7.1
reds are pre-registered with their reasons. If shard-3 exceeds 3600 s, the Re-sharding rule applies, with
`measure-record` and a pass 2 (Q5). A disposition table accounts for all 62 in-scope items (32, plus the 18 CDFIX-04 findings; D85-04; plus CR85-IN-03..08 and CR85G-IN-01..06; R85-C1).

**Verified:** 2026-12-16, at HEAD 8305a08877 (phase base 8e340fca6e)
**Status:** passed
**Re-verification:** No. This is the initial verification. Plans 86-01..15 and 86-17..21 ran before it; 86-16 was
stopped before any file existed (R86-STOP-01 / R86-R6-V02 in 86-R6-STOP-RULINGS.md), so its absence is not a gap.

**How the phase base was found:** 86-01-SUMMARY names C86-K 00eb90f32d as 86-01's first commit. `git log --oneline -3
00eb90f32d` gives its parent 8e340fca6e (the 86-01 plan amendment after the executor's Task 1 STOP), whose own parent
is the round-1 planning commit ae4d23aadd. `git log 8e340fca6e..HEAD` holds 83 commits.

All evidence below is the verifier's own runs unless marked **(record)**. Scratch: `C:/temp/v72-p86/verify86/`
(`checks.sh` and its outputs, `probe.py`/`probe.txt`, `refusal_probe.py`/`.txt`, `record_probe.py`/`.txt`,
`red_probe.py`/`.txt`, `pytest-targeted.txt`). Every interpreter call used `./.venv/Scripts/python.exe`.

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Success criterion | Status | Evidence |
|---|---|---|---|
| 1 | The successor pre-registration checker's `--self-test` passes in full, with one named plant per CR83 finding and for the pass-2 form. CHECK83 is byte-identical to 7a31b0fd21 (CDEND-01) | VERIFIED | **Re-ran:** CHECK86 (`86-PREREG-CHECK.py.txt`, sha256 `be7cd227…8c82`, equal to the value R86-R6-V02 fixed) `--self-test` gives `SELF-TEST 151/151`, EXIT=0, 0 FAIL lines. The plant labels named in 86-03/86-04-SUMMARY are present as `ok` lines, among them `classify: node ruled twice`, `classify: rulings from an unpinned path`, `classify: prereg is not the committed record` (CR-03), `rerun: empty ruling_ids` and `rerun: empty fix_commits` (CR-04), `section: two-underscore header is found` (WR-01), `classify: no baseline is a usage error` (WR-03), `effective: duplicate COUNTED` and `effective: uncommitted registration` (WR-04), `record: expected red without a registered reason` and `classify: registered red failing for a new reason` (IN-05), and 19 `pass-2:` cases. **Independent RED re-run** (`red_probe.txt`): the same in-memory inputs given to CHECK83 and CHECK86. For CR-04 with empty `ruling_ids`/`fix_commits`, OLD gives `[]` and NEW gives two `P86.rerun_mismatch`. For WR-01, OLD `HEAD_ANY_RE` matches an in-traceback `_ _ _` separator and NEW does not (a real header still matches). For WR-03, NEW `classify_opts` without `--baseline` gives `None`, so the call is a usage error. For IN-05, OLD has no `reason_ok`. **CHECK83** `.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt`: the working-tree sha256 and `git show 7a31b0fd21:` sha256 are both `298380e2…fa59`, `git diff --quiet 7a31b0fd21 HEAD` exits 0, and `git log 7a31b0fd21..HEAD` on it has 0 commits. **Taken from record:** the per-plant RED runs against the 7a31b0fd21 blob (86-03 `SELF-TEST 47/58`, 86-04 `54/82` and `54/83`) and the later gap-plan RED runs (86-07..15). The CR-03 and WR-04 REDs were not re-run by me. |
| 2 | The successor checker prints `FINDINGS 0` over the committed node record. The three real-render store legs and every FIXED item's named test are PASSED, not skipped. `tests/suite_shards.json` carries measured seconds, with no shard at or over 3600 s after the rule is applied (CDEND-02) | VERIFIED | **Re-ran:** CHECK86 `--classify --prereg 86-PREREG-PASS2.json --pass-dir C:/temp/v72-p86/run/effective --baseline 83-WREG-END.txt --run-rulings 86-RUN-RULINGS.md` gives `COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 2 nodes 10117` / `FINDINGS 0`, EXIT=0. Its CR-stripped output equals the committed `86-CLASS-END.txt` byte for byte. The six effective outputs' sha256 equal the pass-2 values in 86-RUN-RECORD.md and in 86-WREG-END.txt's `# source` line. `--check-record` over 86-PREREG.json and 86-PREREG-PASS2.json each give `PROBLEMS 0`. `derive_red` at FROZEN1 732965c3af and FROZEN_R 3186ef00ca gives the same 11 ids (R66-C01..06, R66-C09..12, R71-E1) as the record's `expected_red`, and every entry passes `reason_ok`. **My parse of 86-WREG-END.txt** (`probe.txt`): 12 blocks, with counts equal to the run record's 12 summary lines. Pass 2 has 10117 nodes, no duplicates: PASSED 10103, FAILED 13, SKIPPED 1. The 13 FAILED are the 11 registered reds plus R86-E02/E03's two nodes, and no registered red passed. The three store legs (`tests/test_demo5_real_render.py::test_the_inputs_are_unchanged_by_the_render`, `::test_the_real_render_matches_the_pinned_sha256`, `::test_two_real_renders_are_byte_identical_and_every_check_is_clean`) are PASSED. The ledger has 94 entries (TEST 56, CHECK 38) over 41 ids and 35 distinct TEST nodes, and 0 of them are not PASSED in pass 2. All 38 CHECK labels are present in their checkers. The one SKIPPED node is the registered known skip (`test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`). The 13 failures are not FIXED tests or store legs. **Manifest at HEAD** (= C86-M 1f9bb9e0db; `git diff --quiet 1f9bb9e0db HEAD -- tests/suite_shards.json tests/suite_estimates.json` exits 0): `measured: true`, seconds 2062.52/2681.43/2129.42/1803.02/1803.57/1747.43 (max 2681.43 < 3600), collected sum 10117 = `unsharded_collected`, and 327 files, distinct, equal to the 327 `tests/test_*.py` on disk. The estimates at HEAD equal FROZEN1's. **Targeted tests at HEAD** (`pytest-targeted.txt`): partition 11, six_tools 45, six_measurement 18, completeness 4, frontmatter 15 and demo5_real_render 18 give `111 passed`, 0 skipped, EXIT=0. The partition run includes `test_every_measured_shard_is_under_the_sixty_minute_ceiling` on the measured manifest. R86-E02/E03's nodes pass on the committed manifest. **Taken from record:** the run itself. That is pass 1 at FROZEN1 (shard-3 3686.40 s, which fired the rule), pass 2 at FROZEN_R, the per-shard seconds as measured, the Kernel-Power reads, the keep-awake log, `STORELEG … BAD 0`, the effective-copy check and the collect checks. I did not run the suite. |
| 3 | The disposition checker's `--self-test` passes in full and its `--check` prints `ROWS 62` (R85-C1) and `PROBLEMS 0`. ENDCHK is byte-identical to 7a31b0fd21 (CDEND-03) | VERIFIED | **Re-ran:** END72 (`.planning/v7.2-END-DISPOSITION-CHECK.py.txt`, sha256 `ce4cfd06…8e0e`) `--self-test` gives `SELF-TEST 106/106`, EXIT=0, 0 FAIL. It includes the 86-05 RED-named plants `T selection emptied with ruling cell '-'`, `T selection names both FIXED and ACCEPTED`, `T selection doubled` (CR83G-WR-01), `duplicate ruling heading` and `… across files` (CR83-IN-04), `closed_evidence: CLOSED with a test cell` / `… ruling cell` (CR83G-IN-01) and `pinned loader executes the hashed bytes` (CR83G-WR-02). `--check .planning/v7.2-DISPOSITION.md` gives `ROWS 62`, `EXTRA 6`, `PROBLEMS 0`, EXIT=0, with 56 NODEPASS lines, all `PASS 2 PASSED`. SIT86 `--self-test` gives `80/80`. SIT86 `--check-record 86-SITTING-RULINGS.md --packet 86-SITTING-PACKET.md` gives `UNRULED 0` / `PROBLEMS 0`, and `--tally` gives `TALLY FIX 0 ACCEPT 12 PLACEMENT LEFT-OUT`. **ENDCHK** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt`: the working-tree and 7a31b0fd21 sha256 are both `a2c78e20…50f2`, `git diff --quiet` exits 0, and it has 0 commits since 7a31b0fd21. **Refusal probes (mine, in memory over the committed table, `refusal_probe.txt`):** control gives `PROBLEMS 0`. Blanking a FIXED row's test cell (`-` or empty) gives `END.test_missing`. Blanking its commit cell gives `END.commit_unresolved`. Blanking an ACCEPTED row's ruling cell gives `END.accept_no_ruling`. An empty or `""` selection cell gives `END.selection_not_verbatim`. Deleting a row gives `ROWS 61` with `END.a_ids`. An empty table gives 68 problems. **Taken from record:** the END72 RED runs against the ENDCHK bytes (86-05 `SELF-TEST 49/66`, and 86-06/09/10/13's) and CR83G-WR-03's read-distinguishing plants. My grep of my own output confirms only that the related `check evidence:` and `inputs:` cases are present. |
| 4 | No run, fetch, network access, push, merge, dispatch, activation or promotion occurs | VERIFIED | `git diff --name-status 8e340fca6e HEAD` outside the phase directory is only `A .planning/v7.2-DISPOSITION.md`, `A .planning/v7.2-END-DISPOSITION-CHECK.py.txt` and `M tests/suite_shards.json`. There is no `src/`, `scripts/`, CLAUDE.md, .gitignore, pyproject.toml, `evidence/` or consumption-record change. `.planning/v6.7-RISKMVP-CONSUMPTION.json` was last touched at f71011899d (Phase 74). `git branch -r --contains` for 8e340fca6e and for HEAD prints nothing, so no phase commit is on any remote-tracking ref (local refs only; no fetch was made). All 12 `# command` lines in 86-WREG-END.txt load `-p tests.aa4_suite_netblock`. The governed end suite is the phase's required test run, not a § Scope run. **Taken from record:** that no network access occurred during the run (the netblock plugin's effect was not re-observed). |

**Score:** 4/4 truths verified.

### Required Artifacts

| Artifact | Expected | Status | Details |
|---|---|---|---|
| `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt` | CHECK86, the CHECK83 successor | VERIFIED | 151/151; record, classify and refusal probes above; last changed 599d5b5880 (86-15) |
| `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` | END72, the ENDCHK successor | VERIFIED | 106/106; `--check` gives ROWS 62 EXTRA 6 PROBLEMS 0 |
| `.planning/phases/86-end-suite-disposition-closure/86-SITTING-CHECK.py.txt` | SIT86 | VERIFIED | 80/80; sitting record UNRULED 0 PROBLEMS 0 |
| `.planning/v7.2-DISPOSITION.md` | 62 counted rows + EXTRA 6, plus § E | VERIFIED | sections A–D counted by END72; § E holds 43 rows (my awk count) |
| `86-PREREG.json`, `86-PREREG-PASS2.json` | pass-1 and pass-2 pre-registrations | VERIFIED | `--check-record` PROBLEMS 0 for both; record-side probes below |
| `86-WREG-END.txt`, `86-CLASS-END.txt` | node record and classification | VERIFIED | parsed independently; CLASS reproduced byte-equal |
| `86-FIXED-LEDGER.json` | FIXED evidence ledger | VERIFIED | `86-17-write.py --check-only`: ENTRIES 94, IDS 41, KEYSETS_OK, CANONICAL_OK, LEDGER_PROBLEMS 0 |
| `tests/suite_shards.json` | measured manifest, every shard < 3600 s | VERIFIED | see SC2 |

### Key Link Verification

| From | To | Via | Status | Details |
|---|---|---|---|---|
| CHECK86 `--classify` | committed prereg and run rulings | `binding_refusal` (CR83-CR-03) | WIRED | `--run-rulings` omitted gives usage error (EXIT=2, my run); self-test binding cases pass |
| CHECK86 `--check-record` | RR + R71-E1 derivation | `derive_red(Src(AT))` | WIRED | derived 11 == recorded 11 at FROZEN1 and FROZEN_R |
| PREREG-PASS2 pass-2 reds | 86-RUN-RULINGS.md Accept sections | `derived_problems` | WIRED | `RULED 2` via `## R86-E02`/`## R86-E03` |
| END72 FIXED rows | 86-WREG-END.txt pass-2 PASSED | `passed_nodes` / NODEPASS | WIRED | 56/56 `PASS 2 PASSED` |
| END72 section C | SIT86 `--tally` | `sitting_tally` | WIRED | `TALLY FIX 0 ACCEPT 12 PLACEMENT LEFT-OUT` |

### Refusal paths probed (missing and empty fields, not only wrong values)

| Gate | Input | Result |
|---|---|---|
| CHECK86 `reason_ok` | `{}`; empty `exc_class`; empty `eline_sha256` | all `False` (a well-formed reason gives `True`) |
| CHECK86 `reason_problem` | no `reason` key; `reason: None` | `no registered reason` |
| CHECK86 `rerun_problems` | `ruling_ids`/`fix_commits` empty, and keys absent | two `P86.rerun_mismatch` each |
| CHECK86 `record_problems` at FROZEN_R | control | 0 |
| | `expected_red[0].reason` deleted, or `{}` | `P86.reason_missing` + `P86.record` |
| | `store_legs` deleted | `P86.record` key set differs, `P86.ledger` ×4 |
| | `expected_pass` emptied | 40 problems (`P86.ledger` per FIXED node, `P86.derived`) |
| | `expected_red` emptied | `P86.record` (canonical bytes); `check_record` also compares to `derive_red` (11) |
| CHECK86 `classify_opts` | `--run-rulings` omitted; `--baseline` omitted | `None` (usage error, EXIT=2 on the CLI) |
| END72 | blank or `-` cells, a deleted row, an empty table | see SC3 |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| CHECK86 self-test | `86-PREREG-CHECK.py.txt --self-test` | `SELF-TEST 151/151` | PASS |
| END72 self-test / check | `--self-test`; `--check .planning/v7.2-DISPOSITION.md` | `106/106`; `ROWS 62 EXTRA 6 PROBLEMS 0` | PASS |
| Classification reproduces | `--classify … --run-rulings 86-RUN-RULINGS.md` | `FINDINGS 0`, byte-equal to 86-CLASS-END.txt | PASS |
| § E check (round-7 version) | `C:/temp/v72-p86/86-21-echeck-r7.py` | `ECHECK_OK`, four negatives fire | PASS |
| Targeted tests | pytest on 6 files | `111 passed`, 0 skipped | PASS |
| Frontmatter gate | `tests/test_planning_record_frontmatter.py` | 15 passed (within the 111) | PASS |

### Probe Execution

No `scripts/*/tests/probe-*.sh` is declared by the phase. Step 7c: not applicable.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|---|---|---|---|---|
| CDEND-01 | 86-03, 86-04, 86-07..15 | CHECK83 successor, RED first, plants per finding, pass-2 form; CHECK83 unchanged | SATISFIED | SC1 |
| CDEND-02 | 86-17..20 | governed suite once at a frozen commit; 11 reds pre-registered; re-sharding with pass 2; FINDINGS 0; store legs and FIXED tests PASSED | SATISFIED | SC2. `measure-record` was not called; the A1 measured-manifest route ruled in R86-P2-Q2A replaced it (record). |
| CDEND-03 | 86-01, 86-02, 86-05, 86-06, 86-21 | 62-row table, END72 successor | SATISFIED | SC3 |

The REQUIREMENTS.md boxes are still unticked. The orchestrator ticks them after this report, so that is not a gap. No
orphaned requirement maps to Phase 86.

### Anti-Patterns Found

No `TBD`, `FIXME` or `XXX` appears in the two checkers, SIT86, the table, `tests/suite_shards.json`, the run record or
the phase SUMMARYs (grep, 0 hits).

### Required disclosures (R86-R7-V03 and the dispatch)

**R7-IN-01..06 (86-REVIEW-R7.md, 30e0b41e9d).** These are carried, not fixed, to the milestone audit, as
R86-R7-V03 ruled ("Carry, no § E rows"):

- **R7-IN-01:** 86-21-SUMMARY calls the 56 TEST entries "the ledger's 56 TEST nodes". There are 35 distinct nodes,
  which I re-measured. The unit is wrong, not the count.
- **R7-IN-02:** END72 judges SHARD3-CEILING FIXED on a vacuous pass-2 PASSED. The manifest at FROZEN_R was
  `measured: false`, and the test passes an unmeasured manifest. The real evidence is the A1 confirmation, which is
  disclosed in the table's Notes (R86-P2-03). My HEAD run of the ceiling test passed on the measured manifest.
- **R7-IN-03:** The round-2 frontmatter mixes date conventions (local dates and UTC instants).
- **R7-IN-04:** 13 of the 327 manifest files are untracked Wave 2D test files holding 46 pass-2 nodes. So the
  `collected` and `unsharded_collected 10117` figures cannot be reproduced from a clean checkout. This is
  pre-existing.
- **R7-IN-05:** CHECK86 `--check-record … --at <abbreviated sha>` fails closed. It needs a full 40-hex sha.
- **R7-IN-06:** The RED commit f4e1b050c0 appears only in CR84G2-WR-03's Commit(s) cell, not in the other rows that
  share it.

**§ E of `.planning/v7.2-DISPOSITION.md`** carries **43 uncounted ids** (R86-P2-01). They are not counted in ROWS or
EXTRA, and END72 does not read § E. I counted 43 rows myself. R86-R7-V01 is applied: the route cells of R2C-I-a,
R2C-I-b and R2C-I-d read `R86-R7-V01; 86-R2C-RULINGS.md § Not ruled`. 8305a08877 changes exactly 3 table lines, and
END72 `--check` still prints PROBLEMS 0 after it.

**Run-time rulings (86-RUN-RULINGS.md, committed alone at 04049dba76):**

- **R86-E01:** pass-2 shard-1's precheck failed (`CHECK venv 1`), so nothing was launched. The ruling was "Relaunch
  shard-1 (Recommended)".
- **R86-E02:** the pass-2 red `tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix`.
  The ruling was "Accept".
- **R86-E03:** the pass-2 red
  `tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them`.
  The ruling was "Accept".

Without the run rulings, `--classify` gives `FINDINGS 2` (**(record)**: 86-19 class-2). With them, it gives
`FINDINGS 0`, which I re-ran. Both nodes pass at HEAD in my targeted run.

**Other disclosures:**

- **R7-WR-01 and R7-WR-02** were corrected by appended sections (R86-R7-V02, 8305a08877), and I checked both. The
  SHARD3-CEILING commit cell is an agent pick, not a ruling. Keep-awake was stopped at 19:15:45-05:00, before the four
  A1 confirmation processes (19:18:33–19:19:01).
- **`--classify` input.** It reads the six raw pass-2 outputs under `C:/temp/v72-p86/run/effective`, which are outside
  the repository. The committed artifact is 86-WREG-END.txt, which pins their sha256. A clean clone can check the
  hashes but cannot re-run the classification. That is acceptable for this record, but it is worth noting at the
  milestone audit together with R7-IN-04.
- **No `measure-record` call.** The goal text names `measure-record`. The run record says it was not called and
  that the A1 manifest write (R86-P2-Q2A, developer ruling) was used instead.

### Human Verification Required

None. Every developer checkpoint in this phase (the sitting, the gap-routing rulings, R86-STOP-01 and the run-time
rulings) is already recorded verbatim in committed ruling files. This verification needs no further human judgement.

### Gaps Summary

None. All four Success Criteria hold at HEAD 8305a08877. The checker results, the classification and the table check
were reproduced. The figures I took from committed records rather than re-running are marked **(record)** above. They
are the suite run itself, the per-shard seconds as measured, the Kernel-Power and keep-awake facts, and the per-plan
RED runs against the predecessor blobs other than the CR-04, WR-01, WR-03 and IN-05 checks I re-ran.

Porcelain: 266 before this report, 267 with it.

---

_Verified: 2026-12-16T03:50:33Z_
_Verifier: Claude (gsd-verifier)_
