# v7.2 triage research -- every carried item reproduced at HEAD

- **Authority.** `.planning/v7.2-MILESTONE-START-RULINGS.md`, Q7 "One triage research (Recommended)". Scope Q3 "All
  v7.1 carries (Recommended)": the 14 audit-open items are OUT. Q4 "Retire by ruling + prevent (Recommended)". Q5
  "Once at end (Recommended)". Q6 "Every item disposed (Recommended)": each item is fixed with a named test or check,
  or accepted by a recorded developer ruling.
- **Inventory.** `.planning/milestones/v7.1-ROADMAP.md` § Known Gaps at Close (:295-428, read in full at HEAD).
- **HEAD at research.** `60fcd64dc7` (`60fcd64dc7706cf661b19f15421129ad292343ef`), branch `planning/aa4-d8-milestone`.
  Porcelain 266 before and after. Only reads were done: file reads, read-only git, three in-memory probe scripts kept in
  the session scratchpad (none in the tree), the read-only `--self-test` / `--check` / `--check-record` modes of the two
  v7.1 checkers, and no pytest. Nothing was staged or committed. This file is the only file written in the tree.
- **Status words.**
  - `STILL-OPEN`: the defect reproduces at HEAD at the cited lines.
  - `MOVED`: still open, but the cited lines drifted; the HEAD lines are given.
  - `ALREADY-CLOSED`: the closing commit is cited.
- **Disposition words.** Every disposition below is a **proposed** disposition, an agent proposal and not a ruling.
  - `FIX`: names the check that would enforce the fix.
  - `ACCEPT-BY-RULING`: needs a recorded developer ruling (Q6; the start-rulings scope note "An agent pick may
    propose an acceptance but cannot record one").
- **Size.** S is under half a day with one or two files. M is one plan with several files or a new test file. L is
  multi-plan or long-running.
- **Line numbers.** Every file:line below is from my own read at HEAD. Where the source record's figure differs, both
  are given.

---

## 1. Summary

### 1.1 Counts

The scope is 32 in-scope items: AUD71-1..6 (6), AUD71-7 split into 7 sub-items, 15 Phase 83 review findings, the
shard-3 ceiling (1), and the 3 entries of "Other audit `tech_debt` notes" that need a disposition. The other 8 entries of
that list are record notes only (§ 6) and are not counted.

| Status | Count |
|---|---|
| STILL-OPEN | 31 |
| MOVED (still open, at new lines) | 1 (CR83-IN-04) |
| ALREADY-CLOSED | 0 |
| **Total** | **32** |

| Proposed disposition | Count |
|---|---|
| FIX | 17 |
| ACCEPT-BY-RULING | 15 |
| **Total** | **32** |

| Group | Items | FIX | ACCEPT | Notes |
|---|---|---|---|---|
| A. AUD71-1..6 | 6 | 2 (AUD71-5, AUD71-6) | 4 (AUD71-1..4, record-only, Q4) | |
| A. AUD71-7 sub-items | 7 | 0 | 7 | process; all past and closed records |
| B. CR83 / CR83G review findings | 15 | 13 | 2 (CR83-IN-03, CR83G-IN-02) | 11 of the 13 FIXes are "by supersession" (§ 4.1) |
| C. Shard-3 ceiling | 1 | 1 | 0 | fixed by the Q5 end suite under the Re-sharding rule |
| D. Other audit notes needing disposition | 3 | 1 (the recurrence check, D80-09) | 2 (V79-W1, V79-W2) | 8 more entries are record notes (§ 6) |

**The supersession caveat.** Eleven of the B-group FIXes (CR83-CR-03/04, WR-01/03/04, IN-04, IN-05, CR83G-WR-01..03,
CR83G-IN-01 -- see § 4.1 for the split) are proposed as fixes in the v7.2 successors of CHECK83 and ENDCHK, which the
v7.2 end suite and the v7.2 disposition table will need anyway. CHECK83 and ENDCHK stay byte-unchanged. If the
roadmap does not build those successors, all eleven become ACCEPT-BY-RULING proposals, and the split becomes 6 FIX and
26 ACCEPT.

### 1.2 Source records not found

- **None of the inventory's source records is missing.** Every file the archive cites was found at HEAD:
  - 83-REVIEW.md, 83-REVIEW-2.md and 83-REVIEW-RULINGS.md;
  - 80-VERIFICATION.md, 81-VERIFICATION.md and 83-VERIFICATION.md;
  - 83-03-SUMMARY.md and 83-05-SUMMARY.md;
  - SUITE-SHARD-PROCEDURE.md, at `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`;
  - CHECK80, DEBTCHECK, SITCHECK83, CHECK83 and ENDCHK.
- **The two scratch-only scripts of AUD71-7 still exist, outside the repository.** `C:/temp/v71-p80/80-01-rehearse.py`
  (sha256 `3e5f738f...`, 1659 B, 2026-12-09 16:39) and `C:/temp/v71-p80/80-03-routecheck.py` (sha256 `7c2d01f1...`,
  5621 B, 2026-12-09 17:38) are on disk.
  - No Phase 80 record pins their sha256: I grepped the phase directory for both prefixes and got 0 hits. So these
    bytes cannot be proven to be the bytes that ran.
  - Neither is re-runnable as an enforcement. `80-03-routecheck.py` reads `git diff -U0 HEAD` (the then-uncommitted
    edit). `80-01-rehearse.py` reads the scratch draft `C:/temp/v71-p80/80-DEBT-RECORD-DRAFT.md`. Both describe a
    moment before a commit.
- **The Phase 83 precheck scripts are scratch-only too.** These are not an inventory item, but they bear on AUD71-5
  and on the v7.2 end suite. `C:/temp/v71-p83/83-dangling.py` and `83-precheck.sh` exist on disk, and
  `git ls-files | grep -i 83-dangling` returns nothing.

---

## 2. Known traps that bear on the fixes (verified at HEAD)

1. **The real-render sha pin.** `tests/test_demo5_real_render.py:612`
   `test_the_real_render_matches_the_pinned_sha256` pins `6f4cffb1...` (:92). It re-renders the local store
   `C:/temp/v67-run/store`, which is present. D78-10 still keeps the file out of verify sets. A demo5 read-model change
   (AUD71-6, CR83-IN-01) must not change the real render's bytes. Shape checks on keys the real records carry do not,
   but the end suite is the first check of that.
2. **demo5 purity closure.** `tests/test_demo5_purity.py:107` `CLOSURE_PINS`. A new first-party import into
   `demo5_read_model` is a red. Neither proposed demo5 fix needs one.
3. **The consumption-record sweep reaches every test file.**
   `tests/test_demo1b_consumption_record.py:1197` `test_no_test_writes_the_real_consumption_record` walks all of
   `tests/`.
   - It refuses a rebinding of `monkeypatch` (`_REBIND_BANNED_EXCEPT_AS_PARAMETER`, :925), so
     `with pytest.MonkeyPatch.context() as monkeypatch:` is a red.
   - It has `.unlink()` rules (:1230, :1242).
   - The AUD71-5 fix adds an `unlink()` in `tests/test_v67_consumption_record.py`, so the fix's verify set must name
     this node. The v6.7 sweep in the same file skips its own home (`SWEEP_HOME`, :717), so it does not see the edit.
4. **Assigning a new test file to a shard.** The procedure's § "A new test file between measurements" is at
   SUITE-SHARD-PROCEDURE.md:98-106. The lowest recorded shard is now **shard-1, 545.67 s** (`tests/suite_shards.json`
   :27), not the 2992.53 s of v7.1's research. A new file gets an estimates entry from its own single-file run, and
   the D5GOV-01 verify-set four apply: `test_suite_shard_partition.py`, `test_run_service_pins.py`,
   `test_run_service_crash_matrix.py` and `test_demo0_component_discovery.py`.
5. **A re-shard without a measurement turns the suite red.** 83-RUN-RECORD.md:154-161: the `assign` at 7268bfbe23
   left `measured: false` and an empty cut-down estimates file. That turned two suite tests red, broke CHECK83's
   source pin, and gave `--check-effective` PROBLEMS 6. So no pre-emptive re-shard is possible before the v7.2 end
   suite; see item C.
6. **CHECK83's source pins are already stale at HEAD.**
   - `--check-record .planning/phases/83-end-suite-disposition-closure/83-PREREG.json` at HEAD prints
     `PROBLEM sources: .planning/REQUIREMENTS.md sha256 1fa241b9... != 676dc5bb...` and `PROBLEMS 1` (EXIT=1). The v7.1
     requirement ticks after FROZEN1 moved that file.
   - `--self-test` still prints `SELF-TEST 46/46`.
   - CHECK83 also pins `tests/suite_shards.json` (`2cf1402e...`, equal to HEAD today). A v7.2 re-shard and a v7.2
     REQUIREMENTS.md write each add a stale pin.
   - So CHECK83 cannot reproduce its own result of record at HEAD. This is the same class as V79-W1 (§ 5).
7. **ENDCHK reads CHECK83.** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:651-653`: the self-test reads CHECK83's
   `SIT_C: "..."` line by regex. Any edit of CHECK83 that reformats that line turns ENDCHK's self-test red.
8. **ENDCHK reads the test names of the v7.1 table at HEAD.** `row_problems` requires exactly one `def` at HEAD for
   each named test (`def_count`, around :345-347). Renaming or removing a test named in a FIXED row of
   `.planning/v7.1-DISPOSITION.md` makes `ENDCHK --check` print `END.test_missing`. One example:
   `test_a_claim_values_failure_is_a_hit_not_a_traceback` (the CR83-IN-03 test, `tests/test_demo5_real_render_driver.py`
   :622) is named there once.
   - At HEAD, `--check .planning/v7.1-DISPOSITION.md` prints `ROWS 65`, `EXTRA 37`, `PROBLEMS 0`, and `--self-test`
     prints `SELF-TEST 36/36`.
   - No test under `tests/` runs ENDCHK or CHECK83 (`grep -rln "83-PREREG-CHECK\|END-DISPOSITION" tests` finds
     nothing), so this is a record check, not a suite red.
9. **`.planning/*.py` breaks the lint gate.**
   `tests/test_lint_line_length_regression.py:744` `test_the_gate_surface_and_the_ruff_config_reach_agree` requires
   every tracked `.py` outside `src/`/`tests/` to be under `scripts/`. A planning-side checker is `.py.txt`.
10. **The pinned base-temp.** `pyproject.toml:28` `addopts = "--basetemp=.pytest-temp"`. SUITE-SHARD-PROCEDURE.md:44
    makes the precheck walk `.pytest-temp` for dangling links, and :46-49 forbid a base-temp override. The precheck
    also requires `git diff --quiet -- pyproject.toml`. So AUD71-5 cannot be fixed through pytest configuration (for
    example `tmp_path_retention_policy`); it must be fixed in the test.
11. **A precedent reader for SUMMARY keys exists.** `tests/test_demo3_debt_records.py:630` scopes `_SUMMARY_PATH` to
    phases 33-38, and :1143-1180 reads frontmatter from **HEAD blobs**, not the working tree. A new recurrence check
    does not interfere with it, and can follow its blob-reading pattern.

---

## 3. Group A -- AUD71-1..7 (close rulings C5-C11, `.planning/v7.1-CLOSE-RULINGS.md`, eb9914fa33)

### 3.1 AUD71-1..6

| id | Class | Status | HEAD evidence (command, output) | Proposed disposition | Size |
|---|---|---|---|---|---|
| AUD71-1 META-71 | record-only | STILL-OPEN | Scratch `measure_records.py` (frontmatter read of the 24 SUMMARYs of 79-83). **7 have no requirements key:** 81-01..03, 82-01..04. **17 carry `requirements: [...]`** and **0 carry `requirements-completed`**. "Contributes; not complete" count: **the archive says 7. My count is 6** with the exact text `contributes; not complete` in the frontmatter (83-01, 83-02 and 83-03 inline on the `requirements:` line; 83-05 as `status:`; 83-08 and 83-09 as `requirements_note:`). **It is 8** if 83-06 `requirements_note: contributes (pre-registration and the frozen commit); not complete` and 83-07 `... (the end-suite run half); not complete` are counted. Neither reading gives 7. | ACCEPT-BY-RULING (Q4 "Retire by ruling + prevent"), with the measured extent above and the 6/7/8 discrepancy disclosed. Prevention: rule R-SUM (§ 7). | S (record) |
| AUD71-2 Nyquist | record-only | STILL-OPEN | Same script. 79: no VALIDATION.md. 80: no VALIDATION.md. 81: approved / true / true. 82: approved / true / true. **83: `status: draft`, `nyquist_compliant: false`, `wave_0_complete: false`.** Matches the archive. | ACCEPT-BY-RULING (Q4). Prevention: rule R-VAL (§ 7). | S |
| AUD71-3 instants | record-only | STILL-OPEN | Same script; `git log --diff-filter=A --format='%h %cI'` per file. **83-VERIFICATION** `verified: 2026-12-11T00:00:00Z`, added 4b6203e35f 2026-12-11T22:53:16-05:00. **81-VERIFICATION** `2026-12-09T23:00:00Z`, before 81-REVIEW's add 46e480d53e 2026-12-09T22:14:23-05:00 (= 2026-12-10T03:14:23Z). **79** `2026-12-09T21:10:00Z` vs add 7802c71546 15:32:50-05:00 (= 20:32:50Z), so it post-dates its commit. **80** `2026-12-09T23:30:00Z` vs add 7e14005019 17:58:48-05:00 (= 22:58:48Z), also post-dating. **Placeholders** `reviewed: ...T00:00:00Z` in 81-REVIEW, 82-REVIEW-GAPS, 83-REVIEW and 83-REVIEW-2. 82-REVIEW (`20:02:02Z`, added 20:04:11Z) and 82-VERIFICATION (`23:50:00Z`, added 23:51:03Z) are consistent. Matches the archive. | ACCEPT-BY-RULING (Q4). Prevention: rule R-INST (§ 7). | S |
| AUD71-4 errata | record-only | STILL-OPEN (files byte-identical, as ruled C8) | (1) `83-VERIFICATION.md:16` lists c63cfc99df among the commits that "all resolve". `git log -1 c63cfc99df` gives `2026-12-06T17:28:43-05:00 docs(74-02): sitting records ...`. `grep -c c63cfc99df` over every file in the 83 directory gives 1 only in 83-VERIFICATION.md. (2) `83-VERIFICATION.md:15` "The 11 PRE lines are each tagged R66-C*". `grep '^CLASS83 PRE ' 83-CLASS-END.txt` tags give R66-C01..06 and R66-C09..12 (10) plus **R71-E1** (1). (3) `79-VERIFICATION.md:95` "There are 38 rows; ... 37". The last `<threat_model>` block of each plan holds 79-01: 11 (10 mitigate, T-79-SC accept), 79-02: 16 (16), 79-03: 12 (12). Total **39 rows, 38 mitigate**. The archive's note that 83-VERIFICATION has no per-requirement evidence table is confirmed by reading. | ACCEPT-BY-RULING (Q4; already "Disclose as errata" under C8; the retirement record restates the three corrections). | S |
| AUD71-5 `.pytest-temp` dangling links | test | STILL-OPEN | `tests/test_v67_consumption_record.py:143` `test_the_close_marker_and_record_checks_see_files_and_dangling_links`. :162 `nowhere = tmp_path / "nowhere"`. :170 `path.symlink_to(nowhere)` for 3 links (2 marker paths and `.planning/` + RECORD_NAME). :175-176 assert. **There is no unlink.** File last changed at ce3bf29d4e (82-02); the planting code is unchanged since 9568606b53. Today `find .pytest-temp -xtype l \| wc -l` gives 0, because R83-E02/E03 unlinked 3+3 (83-RUN-RECORD.md:177). The next suite run re-plants 3, and the precheck (SUITE-SHARD-PROCEDURE.md:44) reads DANGLING 3 before the next shard. The file is in shard-6 (`tests/suite_shards.json:363`). | **FIX.** Wrap the link loop so each planted link is unlinked in a `finally` (`path.unlink()` on the link only). The named enforcing test is `test_the_dangling_link_check_leaves_no_link_behind`: it runs the planting helper over a `tmp_path`, then asserts the walk `[p for p in tmp_path.rglob("*") if p.is_symlink() and not p.exists()] == []`. It carries an in-memory load-bearing leg: the same walk over a list holding one planted dangling link must be non-empty. The verify set adds `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (trap 3). The end-suite check is the precheck's DANGLING 0 before every shard. The DANGLING walk is scratch-only (§ 1.2); I propose committing it as `scripts/` code with a test, or the plan names its own copy. | S; `tests/test_v67_consumption_record.py` |
| AUD71-6 read-model shape residue | code | STILL-OPEN (**now probed**) | `src/hayes_verify/demo5_read_model.py:178-208` `_records_shape_problem` checks only: the package `controls` list, `_MANIFEST_KEYS`, the terminal `synthetic_controls_label` and `control_accounting`, events being dicts, the fixture lists, and provenance. Scratch `probe_readmodel.py` calls `build_results` in memory with hand-built minimal records. Output: `terminal without manifest_sha256 -> UNCODED KeyError` (:258); `terminal without terminal_state -> UNCODED KeyError` (:267); `accounting row without control_id -> UNCODED KeyError` (:276). An event `entered_state` of a list is refused with a code (READ_RECORDS_NOT_BOUND, :271). Also unchecked: `package_sha256` (:263), the package-control `control_id` (:278), and the terminal `reason_code`/`stopped_at`/`cause_code` (:508-510). | **FIX.** Extend `_records_shape_problem` to every key the read model indexes on the terminal, accounting rows, package controls and events. The named test is `test_a_run_record_missing_a_read_key_is_refused_unreadable` in `tests/test_demo5_read_model.py` (shard-1), parametrised over one plant per key, including the three probes above. Each plant must raise `ReadModelRefused(READ_RECORDS_UNREADABLE)`, never KeyError/TypeError. Traps 1-2: no new import; the real records carry every key, so the render bytes are unchanged, and the end suite confirms. Do not rename `test_malformed_inputs_refuse_with_a_code` (:1482), which is named in the v7.1 table (trap 8). | M; `demo5_read_model.py`, `tests/test_demo5_read_model.py` |

### 3.2 AUD71-7 process debt, split

| id | Source (HEAD lines) | Status | HEAD evidence | Proposed disposition | Size |
|---|---|---|---|---|---|
| AUD71-7a W-80-V1 | `80-VERIFICATION.md:97-99` (matches the archive) | STILL-OPEN (record) | The 80-02 verify `grep -c '^UNRULED '` cannot match SITCHECK's `PROBLEM S.unruled UNRULED P80-NN`. The figure 36 was confirmed by another grep (80-VERIFICATION :97-99). | ACCEPT-BY-RULING: plans are not edited after the fact, and the check itself was right. | S |
| AUD71-7b T-80-04 scratch-only | `80-01-PLAN.md:560` (the T-80-04 row names `$SP/80-01-rehearse.py`); `80-VERIFICATION.md:86-89` | STILL-OPEN | `git ls-files \| grep -i 80-01-rehearse` gives nothing. The script exists only at `C:/temp/v71-p80/80-01-rehearse.py`, unpinned, and depends on the scratch `80-DEBT-RECORD-DRAFT.md` (§ 1.2). | ACCEPT-BY-RULING: a rehearsal of a pre-sitting draft; the sitting is closed and its record is checked by the committed SITCHECK/DEBTCHECK. Committing the script now would commit unpinned bytes that re-check nothing. (FIX alternative S: commit it as `.py.txt` with its sha256 and a disclosure that its bytes are unproven.) | S |
| AUD71-7c T-80-34..36 scratch-only | `80-03-PLAN.md:338-339` (+ T-80-36 row); `80-VERIFICATION.md:86-89` | STILL-OPEN | `git ls-files \| grep -i 80-03-routecheck` gives nothing. `C:/temp/v71-p80/80-03-routecheck.py` reads `git diff -U0 HEAD` (its `diff_lines`), so re-run after the commit it reads an empty diff and is vacuous. | ACCEPT-BY-RULING (same reason; it cannot be made durable after the fact). | S |
| AUD71-7d DEBTCHECK `D.dispatch` second leg | `80-VERIFICATION.md:100-102` (matches); `.planning/v7.1-RECORD-DEBT-CHECK.py.txt:104-106` | STILL-OPEN | `dispatch_figure` refuses output lacking `PLANS`/`PROBLEMS` at :104-106. The only self-test plant for `D.dispatch` is the sha mismatch at :367-369. | ACCEPT-BY-RULING: the sub-id fires through the sha leg; the v7.1 debt record is closed. (FIX alternative S: one plant `dispatch_figure(DISPATCH_SHA256, "")` expecting `D.dispatch`.) | S |
| AUD71-7e SITCHECK `S.oasynth` `git cat-file` leg | `80-VERIFICATION.md:100-102`; `.planning/v7.1-DISPOSITION-CHECK.py.txt:232-235` (the resolve clause), :64 (`git cat-file -e`) | STILL-OPEN | The plants at :469-474 cover "line missing" and "a section names it". No plant makes `resolve` false (`record_problems(..., resolve=...)` is injectable at :218). | ACCEPT-BY-RULING (same reason; CHECK80 is in ENDCHK's `GOV_PATHS`). (FIX alternative S: a plant with `resolve=lambda c: False`.) | S |
| AUD71-7f 81-02 heredoc append | `81-VERIFICATION.md:178-180` (matches) | STILL-OPEN (record) | "Deviation 2, process breach: the Task 1 test block was appended with a quoted bash heredoc ... The executor checked the result: LF-only, 28 collected, ruff and line-length pass." | ACCEPT-BY-RULING: past, result checked. Forward mitigation is the dispatch prompt (name the Write/Edit rule in every dispatch), not a test. | S |
| AUD71-7g 83-03 shell append | `83-03-SUMMARY.md:44-45` (matches) | STILL-OPEN (record) | "the test block for Task 2 was appended to the test file with a shell append, not a script; no denial occurred." | ACCEPT-BY-RULING (same as 7f). | S |

---

## 4. Group B -- Phase 83 review findings

Source files and change history, by `git log --format='%h %cI %s' -3 -- <file>`:
- **CHECK83** (`83-PREREG-CHECK.py.txt`) was last changed at aa49d2aa72 (FROZEN1), **before** the review 7fa55d3f29.
  So every CR83 line is current at HEAD. Where the review's figure differs, the review was off, not the file.
- **ENDCHK** was changed at 7257e33bc0 (83-11), **after** 83-REVIEW and **before** 83-REVIEW-2 (633f2e3ca7). So the
  CR83-IN-04 lines moved, and the CR83G lines are current.
- **`demo5_read_model.py`** was last changed at 239587ca87, before the review.
- **`scripts/demo5_real_render.py`** was last changed at 2db26cf0a7, before the review.
- **`tests/test_demo5_real_render_driver.py`** was last changed at d48debbd99, before the review.
- **Ancestry.** `git rev-list HEAD | grep -cx <full sha>` gives 1 for 7fa55d3f29, 633f2e3ca7, 7257e33bc0, aa49d2aa72,
  ee7942e60d, c48ba1865f and 62b6b225a6.

### 4.1 CHECK83: fixing it versus superseding it

CHECK83 is frozen: its blob `9354d65b...` is at FROZEN1 aa49d2aa72, and its result of record is pass-1 `FINDINGS 0` /
`EFFECTIVE_OK`.
- **Fixing it in place** means a new commit edits the frozen checker.
  - The result of record can no longer be re-derived from the file at HEAD, only from `git show aa49d2aa72:...`.
  - The fix cannot be proven against the run it guarded, because no future run uses CHECK83.
  - ENDCHK's self-test regex on `SIT_C` (trap 7) has to be preserved.
  - CHECK83 already fails `--check-record` at HEAD on its REQUIREMENTS.md pin (trap 6), so a fixed CHECK83 would still
    not run clean.
  - R83-V01's second option warned of this ("its FROZEN1 blob pin then no longer matches HEAD").
- **Superseding it** means CHECK83 stays byte-unchanged as the v7.1 record, and the v7.2 end suite (Q5) gets its own
  pre-registration checker. That checker is a new `.py.txt` under the end-suite phase directory (trap 9), derived from
  CHECK83, with each CR83 finding fixed RED-first and a named self-test plant per finding. The risk the findings
  describe, an agent-authored or unbound ruling admitted by the pre-registration classifier, is a forward risk, and
  supersession closes it where it can recur.
- **The proposal is supersession.** The successor must also have the **pass-2 (Part R) registration form** that CHECK83
  lacked. That gap, together with the trap-5 reds, is why R83-E04 reverted the re-shard. Item C makes a pass 2 likely.

ENDCHK is the same case for the v7.2 disposition table: a successor `v7.2-END-DISPOSITION-CHECK.py.txt` derived from
ENDCHK carries CR83-IN-04 and the CR83G fixes. ENDCHK itself stays as the v7.1 record (`PROBLEMS 0`, `36/36` at HEAD).

### 4.2 Per-item table

| id | Source | Status | HEAD evidence | Proposed disposition (enforcing check) | Size |
|---|---|---|---|---|---|
| CR83-CR-03 | 83-REVIEW.md:85-106; R83-V01 | STILL-OPEN | `83-PREREG-CHECK.py.txt:608-634` `run_classify`: `--run-rulings` from any path (:620-621), never compared with `rec["run_rulings_path"]`, which only `check_record` checks (:437-438). `--prereg` is any JSON (:611). Source pins are taken from the record (:472-475). Last-wins `ruled = {r["node"]: r ...}` at **:480** (review :479). | FIX by supersession. In the successor's `--classify`, refuse (exit 2) unless the prereg path equals the committed record and its bytes equal `git show HEAD:<record>`, and unless the rulings path equals `rec["run_rulings_path"]` with `git diff --quiet HEAD -- <path>`. Report a node named by two rulings. Named self-test plants: `classify: rulings from an unpinned path`, `classify: uncommitted rulings`, `classify: node ruled twice`. | S (inside the successor plan, M overall) |
| CR83-CR-04 | 83-REVIEW.md:108-125; R83-V01 | STILL-OPEN | `rerun_problems` :664-707 iterates `reg.get("ruling_ids", [])` (:674) and `fix_state` over `reg["fix_commits"]` (:741). Both may be empty. `check_rerun` `need` (:713) checks key presence only. `f1 = reg["frozen1"]` at **:725** (review :723) is never compared with the FROZEN1 that `run_freeze` derives (:637). | FIX by supersession. Require `len(ruling_ids) >= 1`, `len(fix_commits) >= 1`, `frozen1 ==` the `--diff-filter=A` commit of the record, and each Fix ruling's node in a touched file or re-run shard. Plants: `rerun: empty ruling_ids`, `rerun: empty fix_commits`, `rerun: self-declared frozen1`. | S (in successor) |
| CR83-WR-01 | 83-REVIEW.md:129-145; R83-V01 | STILL-OPEN (**probed**) | `HEAD_ANY_RE = re.compile(r"^_+ .+ _+$")` at **:98** (review :94). `section_of` :450-462 breaks at it (:458). Probe: `HEAD_ANY_RE.match('_ _ _ _ ... _')` gives `True` (pytest's in-traceback separator). It matches on the bare function name (:451). | FIX by supersession: end a section only at a `^_{3,} \S.* _{3,}$` header that is not `^(_ )+_?$`, or at a banner, and match the file-qualified name. Plant: `section: chained TimeoutExpired then AssertionError is not PRE_TIMEOUT`. | S (in successor) |
| CR83-WR-03 | 83-REVIEW.md:157-166; R83-V01 | STILL-OPEN | `main` :1134-1135: `--compare79` is optional (need-set `{"--prereg", "--pass-dir"}`). `classify83` runs `P83.gone_unregistered` and `P83.node_count` only `if base79 is not None` (:583-604), and `P83.new_not_passed` only with base79 (:571). No INFO line is printed when it is absent. | FIX by supersession: make the baseline argument required (the v7.2 baseline is the v7.1 end suite, Q5). Plant: `classify: no baseline is a usage error`. | S (in successor) |
| CR83-WR-04 | 83-REVIEW.md:168-185; R83-V01 | STILL-OPEN | (1) `check_effective` :779-806 reads `83-RERUN-PASS{k}.json` if it exists (:797-798), with no commit or `check_rerun` check. (2) `effective_problems` keeps the first of two duplicates (`k > top[shard][0]`, strict, :758). (3) `name` is `\S+` (:782), so `../` is admitted. | FIX by supersession: report a duplicate `(k, shard)`, refuse `/`, `\` or `..` in name, and require the registration committed and `check_rerun` clean for k >= 2. Plants: `effective: duplicate COUNTED`, `effective: path in name`, `effective: uncommitted registration`. | S (in successor) |
| CR83-IN-01 | 83-REVIEW.md:200-207; R83-V05 | STILL-OPEN (**probed**) | `demo5_read_model.py:225-232` `_parse_consumption`: `except ValueError` only (:231). The other run records use `except (ValueError, RecursionError)` (:170). Probe: `_parse_consumption(b'['*200000)` raises `RecursionError`. | FIX. `except (ValueError, RecursionError)` raising `ReadModelRefused(READ_RECORDS_UNREADABLE)` for the recursion case. Named test `test_a_deeply_nested_consumption_record_is_refused_unreadable` in `tests/test_demo5_read_model.py`, next to the existing `test_a_deeply_nested_run_record_is_refused_unreadable` (:1656). It can be one plan with AUD71-6. | S |
| CR83-IN-02 | 83-REVIEW.md:209-218; R83-V05 | STILL-OPEN | `scripts/demo5_real_render.py:470-471` (`Path(...).resolve()` in `output_overlap_problems`). `main` :549-566: `listing(...)` (:550-551, :560-561), `build_inputs` (:553-558) and `json.loads(inputs["manifest"])` (:565) are outside any guard. | FIX. Guard each pre-render step the way `deliver` is guarded (`print("error " + _error_entry(step, e))`, non-zero exit). Named test `test_main_pre_render_failures_print_no_traceback_or_path` in `tests/test_demo5_real_render_driver.py` (shard-1; in-memory roots under `tmp_path`, never the real store), parametrised over a raising `listing`, a raising `build_inputs` and a bad manifest JSON. | S |
| CR83-IN-03 | 83-REVIEW.md:220-227; R83-V05 | STILL-OPEN | `scripts/demo5_real_render.py:286-287` nested `_limitation_hits`; :301 `_guarded(_limitation_hits, ...)`. `tests/test_demo5_real_render_driver.py:635` pins `["error _limitation_hits: PlantedError"]` inside `test_a_claim_values_failure_is_a_hit_not_a_traceback` (:622), which the v7.1 table names. | ACCEPT-BY-RULING: cosmetic operator text. A fix changes a pinned assertion of a test the v7.1 table names, and forced assertion changes go to the developer. (FIX alternative S: pass an explicit step name, change the :635 expectation to `error limitations: PlantedError`, and keep the test's name, per trap 8.) | ruling only (alt S) |
| CR83-IN-04 | 83-REVIEW.md:229-239 (cites ENDCHK :141-145, :262-264 before 83-11); R83-V05 | **MOVED** (and half-caught) | ENDCHK at HEAD: `parse_rulings` :163-181 overwrites `out[sid]` (:179). Section merge `env["rul"].update(...)` at :226-227. In-section `END.duplicate` at :305-306. Scratch `probe_endchk.py`: two `## R99-01 --` headings give one entry with the **later** selection (`"Accept"`), silently. **The cross-section half does not reproduce as stated.** The same id (IN-01) appended to section B fires `END.b_ids` (with `END.type_disagrees`), because section B's ids are bound to the 83 packet's BID list. It is caught, but not as `END.duplicate`. | FIX by supersession (in the v7.2 END check): report a ruling id seen twice in or across ruling files as `END.duplicate`. Plant: `duplicate ruling heading`. The cross-section half needs no fix while the A and B id sources are disjoint; record that. | S (in successor) |
| CR83-IN-05 | 83-REVIEW.md:241-248; R83-V05 | STILL-OPEN | `classify83` :511-516: any FAILED/ERROR on an `expected_red` node gives `line("PRE", ...)` at **:516** (review :504-509), with no reason check. Only the timeout-only list reads the section (:523-534). | FIX by supersession: register each expected red's first `E` line or exception class in the successor's prereg record and compare it (after WR-01's fix). Plant: `classify: registered red failing for a new reason`. The v7.2 prereg must then record these for the 11 reds (R66-C01..06, C09..12, R71-E1). | S-M (in successor; needs the 11 `E` lines from the v7.1 pass-1 outputs) |
| CR83G-WR-01 | 83-REVIEW-2.md:37-54; R83-V04 | STILL-OPEN (**probed**) | ENDCHK :366-373 (the `tid` block). `if tsec and tsec["sel"]` (:370) skips silently on an empty selection. :375-380 `ruling == "-"` returns. Probe: `env["rul"]["R83-T01"]["sel"] = []` with the OA-SUITE row's ruling cell `-` gives `check_table -> PROBLEMS 0 []`. The review's `:251-259` for `check_section` is wrong: `check_section` is at **:318-330**, and :251-259 is inside `parse_table`. | FIX by supersession: in the successor, a T row whose ruling section has not exactly one selection line, or whose `want_type` is None, is `END.accept_no_ruling`. Plant: `T selection emptied with ruling cell '-'`. | S (in successor) |
| CR83G-WR-02 | 83-REVIEW-2.md:56-64; R83-V04 | STILL-OPEN | ENDCHK :132-136 `load_class72`: hashes `raw`, then `runpy.run_path(str(ROOT / CLASS72), ...)` re-reads from disk (:136). `load_sitcheck` (:139-148) executes the hashed bytes (:147). | FIX by supersession: one `_load_pinned(path, pin, name)` that runs `exec(compile(raw, ...))` on the hashed bytes, used for every pinned loader. Plant: see WR-03. | S (in successor) |
| CR83G-WR-03 | 83-REVIEW-2.md:66-74; R83-V04 | STILL-OPEN | ENDCHK self-test :633-650: one case of planted bytes refused, one case of real bytes loaded. Neither tells which read was executed. | FIX by supersession: make the pin injectable, feed a snippet whose sha256 is the injected pin while the on-disk file differs, and assert the snippet's marker global is present. Named plant: `pinned loader executes the hashed bytes`. | S (in successor) |
| CR83G-IN-01 | 83-REVIEW-2.md:78-84; R83-V04 | STILL-OPEN | ENDCHK :359-364 `closed_evidence` has four clauses (commits, tests, ruling, touches). The plants at :617-623 cover the commit set and touches only. | FIX by supersession: two isolated plants (CLOSED with a test cell; CLOSED with a ruling cell) expecting `END.closed_evidence` alone. | S (in successor) |
| CR83G-IN-02 | 83-REVIEW-2.md:86-91; R83-V04 | STILL-OPEN | ENDCHK :58 `SITCHECK_SHA256` repeats CHECK83 `SIT_C`. The self-test at :651-653 reads it by regex and reports `none` on a format change. | ACCEPT-BY-RULING: CHECK83 stays byte-frozen under the § 4.1 proposal, so the regex target cannot change and the misleading message cannot occur. A successor that does not pin SITCHECK83 does not inherit the coupling. | ruling only |

---

## 5. Group C -- the shard-3 ceiling, and Group D items needing disposition

| id | Source | Status | HEAD evidence | Proposed disposition | Size |
|---|---|---|---|---|---|
| SHARD3-CEILING | archive :377-382; R83-E01, R83-E04; start ruling Q5 | STILL-OPEN | `tests/suite_shards.json:84` `"name": "shard-3"`, **:149 `"seconds": 3584.91`**, `measured: true`, `unsharded_collected` 10005. Last changed ee7942e60d (the R83-E04 restore). `83-RUN-RECORD.md:43`: pass-1 shard-3 `5 failed, 1662 passed in 3897.89s`. The gate test `tests/test_suite_shard_partition.py:407` `test_every_measured_shard_is_under_the_sixty_minute_ceiling` (`ceiling_problems` :141, `CEILING_SECONDS = 3600` :30) passes at HEAD **only because the manifest is stale** (SUITE-SHARD-PROCEDURE.md:263: "judged on the last measurement recorded in the manifest, not live"). The Re-sharding rule is at SUITE-SHARD-PROCEDURE.md:244-256 (one automatic re-assignment and one re-run of all six at a new frozen commit; still over 3600 s after that is a stop, D40-14). | **FIX, in the Q5 end suite.** Pre-register that the rule is expected to fire on shard-3. Plan the end-suite phase for two passes (about 5.5 h + about 3-4 h; v7.1 pass 2 max shard 1802.46 s, 83-RUN-RECORD.md:156-157). Close with the two `measure-record` calls (`--pass-number 2 --prior-record ...`), so the manifest is written **measured** from pass 2 and nothing is reverted. The enforcing checks are `test_every_measured_shard_is_under_the_sixty_minute_ceiling` over that written manifest, and `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` (:392), which also clears OBS82-V-01's 10005-vs-10050. **No pre-emptive re-shard** is possible (trap 5). The pre-registration checker successor needs the pass-2 form (§ 4.1). | L |
| D80-09 recurrence check | archive :387; D80-09 (80-CONTEXT.md:92, :202); superseded by start ruling Q4 | STILL-OPEN | No test or script checks SUMMARY `requirements-completed`, VALIDATION `nyquist_compliant` or placeholder instants for new phases. `grep -rln "requirements-completed\|nyquist_compliant" tests scripts` finds only `tests/test_demo3_debt_records.py` (scoped to phases 33-38, :630) and `tests/v62_closing_gate.py:221` (a Phase 54 statement). | **FIX** with the § 7 check. The named tests are listed there. | M |
| V79-W1 | archive :388-390; D80-05 "Disclose, no ruling (Recommended)" | STILL-OPEN (record) | `79-PREREG-CHECK.py.txt:51-52` pins `tests/suite_shards.json` at `724a88ce...`. `git show HEAD:tests/suite_shards.json \| sha256sum` gives `2cf1402e...`. CHECK83 has the same class at HEAD (trap 6). | ACCEPT-BY-RULING: a frozen checker's pin of a file the procedure re-measures. D80-05 recorded disclosure only, and Q6 needs a disposition. Name trap 6 (CHECK83's REQUIREMENTS.md pin) in the same ruling. | S |
| V79-W2 | archive :388-390; D80-05 | STILL-OPEN (record) | `grep -c R79-03 .planning/suite-runtime/SUITE-MEASURE-PHASE-79.json` gives 0. | ACCEPT-BY-RULING: a committed measurement record is not edited. R79-03 is recorded in 79-RULINGS.md and the archive. | S |

---

## 6. Group D -- "Other audit `tech_debt` notes", classified

| Entry (archive line) | Classification | Reason |
|---|---|---|
| Shard-3 over the ceiling (:377-382) | **Item** (§ 5, SHARD3-CEILING) | an open forward obligation, named in Q5 |
| Pass 2 at 7268bfbe23, `FINDINGS 3` / `--check-effective PROBLEMS 6` (:383) | record note | ruled "recorded and not counted" by R83-E04; nothing open |
| 11 reds remain red, pre-registered (:384-386) | record note | each is ruled (R66-C01..06 and C09..12 in `.planning/v6.6-RULED-REDS.json`, and R71-E1). The forward effect is that the v7.2 end-suite pre-registration must list the same 11 (Q5); see CR83-IN-05 for registering their reasons. |
| No SUMMARY requirements-key recurrence check, D80-09 (:387) | **Item** (§ 5) | Q4 now asks for prevention |
| V79-W1 / V79-W2 (:388-390) | **Items** (§ 5) | disclosed without a ruling (D80-05); Q6 needs each disposed |
| R79-03 (:391-393) | record note | the 4 findings were fixed in Phase 82 and PASSED in the end suite; the 79-02 checkpoint was "not triggered; not performed" |
| Phase 80 SC2 rests on the record (:394-395) | record note | a verification statement only the developer can confirm; there is no defect to fix. If the developer wants it closed, it needs a one-line ruling, which this research does not propose. |
| 83-05's runtime classifier denial, resumed on the relayed "Resume, I'll allow it" (:396-397; `83-05-SUMMARY.md:33`) | record note | a relayed ruling, recorded verbatim; nothing open |
| Record notes, audit § 8 (:398-402) | record note | the archive itself says "not items". I confirmed `.planning/REQUIREMENTS.md:328-335` still reads 32 FIX + 32 + 1 at HEAD; it is still the v7.1 file. |
| Synthetic-evidence disclosure (:403-405) | record note | a DEMO-8 readiness question; out of scope (REQUIREMENTS Out of Scope) |

---

## 7. Forward recurrence check (Q4 "Retire by ruling + prevent")

**Measured history, if no floor is applied** (scratch `measure_history.py`, over all 87 phase directories, highest phase
83):
- 414 of 830 SUMMARYs lack a clean `requirements-completed: [...]` line (5 have no frontmatter);
- 47 phases have a VERIFICATION.md but no compliant VALIDATION.md;
- 142 VERIFICATION/REVIEW files carry a `T00:00:00Z` instant.

So the check must exempt history by phase number. The proposal is a floor, `FIRST_CHECKED_PHASE = 84`. That exempts
every existing file: phases 01-83, including 64.1, 65.1 and 74.1, and the `51-29-REVIEW*` files. No existing file is
edited.

**Where it lives.** A new `tests/test_planning_record_frontmatter.py`:
- **Why a test and not a script.** Helpers stay in the test file, so there is no new src module, purity pin or
  discovery-token risk. A `.planning/*.py` would break the lint gate (trap 9), and a `.py.txt` is not run by the suite.
- **What it reads.** Files are read from **HEAD blobs**, following the `tests/test_demo3_debt_records.py:1143-1180`
  pattern. So an in-flight uncommitted file is not judged, and the end suite reads its frozen commit.
- **Shard.** It goes to shard-1 (lowest, 545.67 s), with an estimates entry from its single-file run and the D5GOV-01
  verify-set four (trap 4).
- **Plan verify sets.** Every v7.2 plan that writes a SUMMARY, VALIDATION, VERIFICATION or REVIEW should name it.

**Proposed rules.** Each rule has an in-memory `test_<rule>_is_load_bearing` leg: a plant that must fire, then the
rule removed and the plant passing. No on-disk disarm.

- **R-SUM** (`test_new_summaries_carry_a_requirements_completed_list`).
  - Every committed `.planning/phases/<N>-*/<N>-<MM>-SUMMARY.md` with N >= 84 has frontmatter.
  - The frontmatter has exactly one line `requirements-completed: [...]` (a flow list, possibly empty) with no inline
    `#` comment.
  - Each id matches `^[A-Z][A-Z0-9]+-\d{2}$`, appears in `.planning/REQUIREMENTS.md` at that commit, and appears in
    the plan's own `requirements:` list.
  - A plan that only contributes uses a separate `requirements-contributed: [...]` key. This replaces the free-text
    "contributes; not complete" forms behind AUD71-1's 6/7/8 ambiguity.
- **R-VAL** (`test_closed_new_phases_have_a_compliant_validation`). Every phase N >= 84 that has a committed
  `<N>-VERIFICATION.md` with `status: passed` also has `<N>-VALIDATION.md` with `status` other than `draft`,
  `nyquist_compliant: true` and `wave_0_complete: true`. Phases still in flight have no VERIFICATION and are not
  judged.
- **R-INST** (`test_new_verified_and_reviewed_instants_are_real`). For every committed `<N>-VERIFICATION*.md` and
  `<N>-REVIEW*.md` with N >= 84:
  - (a) `verified:`/`reviewed:` is a full ISO-8601 instant that does not end in `T00:00:00Z`;
  - (b) it is not later than the committer time of the commit that added the file (`git log --diff-filter=A`). This
    catches the 79/80 post-dating;
  - (c) it is not earlier than the committer time of any 10-40-hex commit the file's body cites that resolves. This
    catches the 81 case.
  - Clause (c) is the heaviest (one `git log` per cited sha). It can be a plan decision to scope it to the newest
    cited sha.
- **Floor and vacuity** (`test_the_recurrence_floor_is_pinned`):
  - `FIRST_CHECKED_PHASE == 84`, asserted literally, so the floor cannot be quietly raised.
  - Once any committed phase directory >= 84 holds a SUMMARY, each rule must have judged at least one file. This stops
    a broken glob from reading as a pass.
- **Exempt explicitly.** Phases <= 83 (all of history), by the floor only, with no per-file allowlist. The gsd SUMMARY
  template already asks for `requirements-completed` (`~/.claude/get-shit-done/templates/summary.md:41`). So R-SUM
  matches the workflow's own contract, and only this repo's `requirements:` habit has to change in v7.2 dispatches.

---

## 8. Roadmap implications (proposed)

1. **AUD71-5 first.** It is S and blocks the end-suite precheck. Put it with AUD71-6 and CR83-IN-01 (one demo5/test
   phase; the real-render pin is confirmed only by the end suite) and with CR83-IN-02 (driver).
2. **One records phase.** It holds the Q4 retirement ruling record (AUD71-1..4, AUD71-7a..g, V79-W1/W2 and
   CR83-IN-03 / CR83G-IN-02 proposed accepts, each asked separately) and the § 7 recurrence test. Create the test
   before the first SUMMARY of a phase >= 84 is committed, or accept that the phase holding it is the first judged.
3. **The end-suite phase last.** It builds the CHECK83 successor (CR83-CR-03/04, WR-01/03/04, IN-05, pass-2 form)
   RED-first **before** its freeze. It pre-registers the 11 reds with their reasons and the expected shard-3 re-shard,
   and runs two passes under the Re-sharding rule with `measure-record`. It then builds the ENDCHK successor (CR83-IN-04,
   CR83G-WR-01..03, CR83G-IN-01) for the v7.2 disposition table. Budget about 9-10 h of governed runtime, in the
   background (Modern Standby risk as before).
4. **Do not edit** CHECK83, ENDCHK, CHECK80, DEBTCHECK, SITCHECK83 or any v7.1 SUMMARY/VALIDATION/VERIFICATION/REVIEW
   file. Do not rename any test named in `.planning/v7.1-DISPOSITION.md` (trap 8).

## 9. Probes and commands run (all read-only)

- `git rev-parse HEAD`; `git status --porcelain | wc -l` gave 266 at the start and 266 after every probe.
- `git log --format='%h %cI %s' -3 -- <file>` for the 8 sources in § 4; `git rev-list HEAD | grep -cx <full sha>` for
  8 commits (all 1).
- `./.venv/Scripts/python.exe -B .planning/v7.1-END-DISPOSITION-CHECK.py.txt --self-test` gave `SELF-TEST 36/36`,
  EXIT=0. `--check .planning/v7.1-DISPOSITION.md` gave `ROWS 65`, `EXTRA 37`, `PROBLEMS 0`.
- `./.venv/Scripts/python.exe -B .planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt --self-test`
  gave `SELF-TEST 46/46`, EXIT=0. `--check-record .../83-PREREG.json` gave `PROBLEMS 1` (the REQUIREMENTS.md pin),
  EXIT=1.
- Scratch (session scratchpad, not in the tree):
  - `probe_endchk.py`: CR83G-WR-01 and CR83-IN-04;
  - `probe_readmodel.py`: AUD71-6;
  - `measure_records.py`: AUD71-1..3;
  - `measure_history.py`: § 7.
- One-liners: the `HEAD_ANY_RE` match (CR83-WR-01); `_parse_consumption(b'['*200000)` (CR83-IN-01); the
  `<threat_model>` row count of 79-01..03 (AUD71-4).
- `find .pytest-temp -xtype l | wc -l` gave 0.
- No pytest was run. `ps -W | grep -i venv | grep -ic "pytho[n]"` gave 0 before the checker runs.
