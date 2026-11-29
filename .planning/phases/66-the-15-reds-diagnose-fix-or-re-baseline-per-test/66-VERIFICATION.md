---
phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test
verified: 2026-11-29T03:45:00Z
status: passed
score: 4/4 must-haves verified
overrides_applied: 0
deferred:
  - truth: "No existing test outside the 15 changes outcome against BASE65 across the whole governed suite (not just the TARGETED66 set)"
    addressed_in: "Phase 69"
    evidence: "D66-06 (developer selection): the full suite stays at Phase 69. Phase 69 goal: 'The full governed suite runs once more and DREG-01 is verified.'"
---

# Phase 66: The 15 Reds -- Diagnose, Fix or Re-baseline Per Test -- Verification Report

**Phase Goal:** Each of the 15 tests red at both F (Phase 64) and F641 (Phase 64.1), as confirmed against the Phase 65 baseline, is diagnosed and then either fixed or re-baselined (Q4). Every re-baseline is the developer's ruling for that one test, recorded verbatim; recorded environmental causes, such as the DEMO-0 provenance tests that read live `../ems` HEAD, are named as such. No agent decides that a red is expected.
**Verified:** 2026-11-29T03:45:00Z (HEAD `163af8ea98`)
**Status:** passed
**Re-verification:** No. This is the initial verification; there was no earlier 66-VERIFICATION.md.

## Goal Achievement

### Observable Truths (ROADMAP SC1-SC4)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | A written diagnosis record lists all 15 node ids. Each has its observed failure at F, F641 and BASE65 and a diagnosed cause, and an environmental cause is named as environmental, with evidence. | VERIFIED | `66-DIAGNOSIS.md` has rows `## #1` through `## #15` (lines 43-377), each giving the full node id, `Observed: FAILED at F, F641 and BASE65`, the E-line sha256 prefixes for F / F641 / BASE65 / fresh, a Location, a Cause class and a Cause. The 10 ENVIRONMENTAL rows name their evidence. #1-#3 read the live sibling `ems` clone: the committed `demo_0_summary.json` pins `62a8955`, the live identity has moved, and the 3-item mismatch list was measured by the R66-E1 `-vv` re-run. #4-#6 come from the authorized DEMO-1B package under `evidence/demo1a_runs` (`.gitignore:12`, `a0117dfbeb`). #9-#12 come from the 0-byte `.git/logs/refs/remotes/origin/main` (empty-digest REFS snapshot) while the ref still equals the pinned commit. Assumptions are labelled (A1: #1's sub-code is not measured; A6). #14's F prefix differs from F641/BASE65 (`1b40...` vs `6739...`), which the diagnosis and question R66-C14 disclose ("the byte moved between F and F641"). Every source shard file is listed with its sha256. `test_every_row_agrees_with_its_diagnosis_row_and_base65` cross-checks each record row against this file and BASE65. |
| 2 | Each test is either fixed (and passes in a targeted run at the phase end) or re-baselined with a verbatim developer ruling for that test from a blocking checkpoint. No ruling is agent-authored or auto-approved. | VERIFIED | **Fixed (5):** #7 F7a, #8 F8a (`3d28ed1a43`), #13 F13a (`182943cef5`, re-recorded at `bc3079a9a2`), and #14/#15 F14a (`e34cb82cac`). TARGETED66 (66-07-SUMMARY) shows `CHANGED ... FAILED -> PASSED` for exactly these 5, `10 failed, 2335 passed`, `COMPARE_OK`, `EXPECT_OK`. **Re-confirmed by this verifier at HEAD `163af8ea98`, which is after 66-09:** a targeted run of the 5 fixed nodes gave `5 passed in 66.34s`, `PYTEST_EXIT=0` (scratch `66-verify-fixed5.txt`). **Re-baselined (10):** #1-#6 and #9-#12. Each has its own section `R66-C01`..`R66-C06` and `R66-C09`..`R66-C12` in `66-RULINGS-CHECKPOINT.md`, with the verbatim question, the options in order and `Selected (verbatim)` for that one node. That file was committed alone at C66-R `6c05dee9f0` and has not been touched since (`git log` on it shows that one commit; the tree is clean against HEAD). 66-03 is `autonomous: false` with `<task type="checkpoint:human-verify" gate="blocking">`. Its SUMMARY records 20 answers from the developer in the orchestrator's `AskUserQuestion` (6 batches, answers sha256 `dba9f727...e182`, `RENDER_STABLE`), and parse gave `PHASE PROCEED` with `Unanswered: none`. Agent choices across the SUMMARYs are labelled "Agent pick (not a ruling)" (51 occurrences in 14 files). The per-file permits R66-P01..P04 cover every non-`.planning` file the fixes edited. |
| 3 | A test-count check over the record asserts 15 rows, each fixed or carrying a ruling reference, and no "expected" disposition without a ruling. | VERIFIED | `tests/test_v66_ruled_reds.py` asserts exactly 15 rows equal to the 15 `CLASS PRIOR` nodes of 65-WREG-RESULT.md, in order (`population_problems`). Each disposition must be in {FIXED, REBASELINED} with a matching expected_outcome. Each `ruling_id` must match `R66-C\d\d`, equal `R66-C{n:02d}`, and resolve to a rulings section whose subject is that node and whose verbatim selection equals the row label and agrees with the disposition and cause. The split is 5 FIXED / 10 REBASELINED. Plants include `expected_disposition`, `missing_ruling_id` and `unknown_ruling_id`. Run by this verifier: `./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider tests/test_v66_ruled_reds.py` gave `15 passed in 0.29s`, exit 0. **Refusal paths, read in the code rather than probed:** a missing record, rulings, diagnosis or BASE65 file fails through `assert path.is_file()`. A ruling section with no `Selected (verbatim)` line is dropped from `ruling_sections`, so the row reports "no section". A missing R66-D13 section is now reported (CR66-01 fixed at `bc3079a9a2`, lines 230-234, with a planted control). A REBASELINED row whose selection is "Leave and pause" or "Request a pinned fix" fails `label_agrees`. The residual fail-open paths are the reviewer's WR66-01/02/04/07 (a missing diagnosis field matching null, an empty BASE65 prefix, duplicate sections where the last wins, unchecked field types). None of them lets a row carry an expected-red disposition without a resolvable ruling section for its node. They are carried debt under R66-E8 (listed below). |
| 4 | No agent makes a `../ems` command or change, and every existing test outside the 15 whose outcome changes against the baseline is named by a Phase 66 plan or was put to the developer for that test. | VERIFIED | Every commit in the phase that touches paths outside `.planning` (`git diff --name-status 49eaac7322 HEAD -- . ':!.planning'`) touches only these 6 hayes paths: `tests/suite_shards.json` (R66-P01), `tests/test_demo1a_profile_boundaries.py` (R66-P02), `tests/test_v62_closing_packet.py` (R66-P03), `tests/v62_closing_packet.py` (R66-P04), `tests/test_v66_ruled_reds.py` (new, R66-03) and `tests/test_ems_v2_decision_reader_purity.py` (R66-E6/R66-08). Every SUMMARY that names `../ems` does so only to report a token count of 0 over its scratch scripts. The one in-code `dest.parent / "ems"` (66-02 clone script) is a refusal guard on the scratch clone's destination. `scripts/claude_hooks/guard.py` exists and denied this verifier's own grep that named the token. Existing tests #1-#3 read the sibling clone read-only when run; that is disclosed as an agent reading, not a ruling (66-07), and is an accepted threat row (T-66-71/T-66-125). **Changed outcomes outside the 15:** the reader-namer node `test_ems_v2_decision_reader_purity.py::test_no_other_test_module_names_the_decision_reader` flipped and was put to the developer as R66-E6 ("Gap plan: admit the file (Recommended)"), then closed by 66-08 (`09c5232e91`). This verifier re-ran that file: `17 passed` with the manifest-untracked pin node, exit 0. The 45 NEW nodes are named in 66-07-PLAN.md `#### EXACT new-ids` (31 from 65.1, 14 from the registry test), and 66-09's one added node is named by 66-09. `GONE 0`. The 66-09 changes were judged by `66-04-judge.py real` over set-pre (542 passed) and set-post (189 passed), both `REAL_OK`, with 0 DIFF. |

**Score:** 4/4 truths verified

### Deferred Items

| # | Item | Addressed In | Evidence |
|---|------|--------------|----------|
| 1 | Whole-suite outcome changes outside the TARGETED66 set (the full governed six-shard suite) | Phase 69 | D66-06 (developer selection). Phase 69 goal: "The full governed suite runs once more and DREG-01 is verified." Its classifier reads `.planning/v6.6-RULED-REDS.json`. |

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `66-DIAGNOSIS.md` | 15-row diagnosis with F/F641/BASE65 observations and causes | VERIFIED | 1988 lines. The 15 rows, the source sha256 table, the fix EXACT pairs and the rehearsal outputs are all present. C66-D `9155463335`. |
| `66-RULINGS-CHECKPOINT.md` | Verbatim per-test rulings | VERIFIED | 15 R66-C sections, R66-P01..P04 and R66-D13, with P05 "not asked". Committed alone at `6c05dee9f0` and unchanged since. |
| `.planning/v6.6-RULED-REDS.json` | 15-row ruled-reds record | VERIFIED | sha256 `b4012ba0...ffc1`, equal to the 66-06/66-07/66-09 pins. Rows 1-15 with R66-C01..C15, 5 FIXED / 10 REBASELINED, and the standing rule R66-D13. |
| `tests/test_v66_ruled_reds.py` | Count and ruling gate with plants | VERIFIED | sha256 `eef16309...bbff`, equal to the 66-09 pin. 15 tests pass. `ruff check` on this one file: `All checks passed!` |
| `tests/suite_shards.json` | F13a counts plus the 66-09 re-record | VERIFIED | sha256 `5e6211b0...1d9d`. 66-09's whole-tree collect gave `9441`, `SHARDCOUNT_OK`, and #13 PASSED in this verifier's run. |
| `tests/test_demo1a_profile_boundaries.py` | F7a (tracked-only, 61) and F8a (exemption, 11) | VERIFIED | The `3d28ed1a43` diff matches the R66-P02 scope, and #7/#8 PASSED. |
| `tests/v62_closing_packet.py`, `tests/test_v62_closing_packet.py` | F14a binds to `packet_commit()` | VERIFIED | A one-line change in each file (`e34cb82cac`), and #14/#15 PASSED. |
| `tests/test_ems_v2_decision_reader_purity.py` | R66-E6 admission, pins 7/6/6 | VERIFIED | `09c5232e91`, and the file passes. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `v6.6-RULED-REDS.json` rows | `66-RULINGS-CHECKPOINT.md` sections | `ruling_problems` (subject == node, selected == label) | WIRED | The test passes, and the `unknown_ruling_id` and `label_disagrees` plants are load-bearing. |
| Record rows | `66-DIAGNOSIS.md` rows and BASE65 | `diagnosis_problems` (sha256-pinned BASE65, FAILED lines, FIXDIGEST) | WIRED | Passes. |
| Record rows | 65-WREG-RESULT.md `CLASS PRIOR` | `population_problems` | WIRED | Passes, with the 14/16/duplicate/foreign plants. |
| TARGETED66 compare | Record | `66-07-compare.py` (`REGISTRY FIXED 5 REBASELINED 10 RUN_REDS 10`) | WIRED | Per 66-07-SUMMARY; the record digest is unchanged since that run. |

### Data-Flow Trace (Level 4)

Not applicable. The phase delivers records and tests, not rendering artifacts. The record-to-test flow is checked under Key Links.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Ruled-reds gate passes | `./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider tests/test_v66_ruled_reds.py` | `15 passed in 0.29s`, exit 0 | PASS |
| The 5 fixed nodes pass at HEAD (after 66-09) | `pytest -q -rA -p no:cacheprovider <5 node ids>` (background, unpiped exit file) | `5 passed in 66.34s`, `PYTEST_EXIT=0`, 5 `PASSED` lines | PASS |
| R66-E6 gap closed; manifest-untracked pin holds | `pytest -q -rA -p no:cacheprovider tests/test_ems_v2_decision_reader_purity.py tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` | `17 passed`, exit 0 | PASS |
| Phase files match their pinned digests, with no uncommitted drift | `sha256sum` plus `git diff --quiet HEAD --` | `b4012ba0`, `eef16309`, `5e6211b0`, `CLEAN` | PASS |

Before each run, a process check (`ps -W | grep -i venv | grep -ic "pytho[n]"`) printed 0. None of the runs used `--basetemp`.

### Probe Execution

Step 7c: SKIPPED. No `scripts/*/tests/probe-*.sh` is declared by any Phase 66 plan.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| DRED-01 | 66-01..66-09 | Each of the 15 reds is diagnosed, then fixed or re-baselined, with every re-baseline ruled per test; environmental causes are named; no agent decides a red is expected | SATISFIED | SC1-SC4 above. I checked each line of the hand-tick derivation in commit `163af8ea98` against the tree and found it accurate. It omits one point: the TARGETED66 run predates 66-09. 66-09's own set-pre/set-post `REAL_OK` judges cover that, and so does this verifier's run of the 5 fixed nodes at HEAD. No other requirement maps to Phase 66, so none is orphaned. |

### Threat-Model Rule (CLAUDE.md)

I wrote a scripted every-row audit over the last `<threat_model>` block of each plan (scratch `66-verify-threats.py`). It found 105 rows: 96 `mitigate` and 9 `accept`, with 0 rows lacking a named check (a backticked test, script or command, or a "Task N verify"). Every `tests/...py[::test_*]` reference in a mitigation cell exists in the tree, and `scripts/claude_hooks/guard.py` exists. By plan, rows/mitigate/accept: 66-01 11/10/1, 66-02 18/16/2, 66-03 9/8/1, 66-04 9/8/1, 66-05 9/9/0, 66-06 12/11/1, 66-07 9/8/1, 66-08 12/11/1, 66-09 16/15/1. 66-03's T-66-30 names the blocking `checkpoint:human-verify` as its mitigation, as the CLAUDE.md rule on human checkpoints allows.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| The 6 phase-modified test/manifest files | -- | No TBD/FIXME/XXX/TODO/HACK markers | -- | None |
| `tests/test_v66_ruled_reds.py` | 184-192, 240-261 | Duplicate sections, last wins; a missing field matches null (WR66-01/02/04/07) | Warning (carried, R66-E8) | Residual fail-open paths in the cross-checks. None of them admits an unruled expected-red. |

### Open Debt and Disclosures (carried, not gaps of this phase)

- **Code review `66-REVIEW.md`:** Critical CR66-01 (the R66-D13 check failed open) is **closed** by 66-09 under R66-E7 (`bc3079a9a2`). The fix is at lines 230-234, and the control `test_a_missing_r66_d13_section_is_reported` was shown RED (`1 failed, 14 passed`) and then GREEN. The developer carried the rest to Phase 69 as disclosed open debt under ruling R66-E8 ("Carry to Phase 69 (Recommended)"):
  - WR66-01 -- the diagnosis cross-check passes when a field line is missing and the record holds null
  - WR66-02 -- a malformed BASE65 prefix line becomes `""` and matches an empty record prefix
  - WR66-03 -- `base65_eline_sha256_prefix` is checked only against agent-authored text, never against BASE65
  - WR66-04 -- with duplicate ruling sections, the last one silently wins
  - WR66-05 -- most checks have no planted control
  - WR66-06 -- `ruled_red_nodes` hands consumers an expected-red set from an unvalidated record
  - WR66-07 -- row field types are unchecked (`n: true` passes as row 1)
  - WR66-08 -- F14a fixes `render_packet`'s code section to the previous packet commit, with no override
  - WR66-09 -- F7a measures HEAD's tree, while the pin and every sibling scope test read the working tree
  - WR66-10 -- F8a's exemption rationale for `ems_v2_decision_reader.py` has no enforcing check
  - WR66-11 -- admitting the boundaries file to READER_NAMERS_TESTS lets it import the reader unnoticed
  - IN66-01 -- the R66-D13 subject and 66-03's offered labels are not checked
  - IN66-02 -- the `render_packet` docstring is stale after F14a
  - IN66-03 -- `render_packet(root=...)` mixes the `root` and `REPO_ROOT` repositories
- **Orchestrator deviation (66-08):** the 66-08 dispatch prompt left out PLANS3 and the plan's sha256, both of which 66-08 § Dispatch required. The executor measured them (66-08-SUMMARY deviation 1, PLANS3 = HEAD at dispatch with parent P2), and the orchestrator confirmed PLANS3 = `0d0bd0d530`.
- **66-09-PLAN.md stray markup:** before committing the plan (PLANS4 `c8c657831f`), the orchestrator stripped a stray trailing `</content>` by bytes, and the dispatch stated the sha256 after the strip. This verifier found the committed and on-disk sha256 both `c9acbba4...0571`, and the file ends `</output>\n` with no stray tag.
- **Full governed six-shard suite** is deferred to Phase 69 by D66-06. That is not a gap (see Deferred Items).
- **`66-DIAGNOSIS.md` FIXDIGEST F13a line** keeps the manifest digest from before 66-09 as history (66-09-SUMMARY disclosure 3). The live manifest digest is `5e6211b0...1d9d`.
- **STATE.md `stopped_at` is stale.** The orchestrator rewrites it by hand after verification. This verifier did not edit it.
- **Ruling authenticity:** the record says the 20 selections came from the developer in the orchestrator's own `AskUserQuestion`. This verifier cannot authenticate that from the tree. It did check that the record is committed alone, has not changed since, carries no free-text notes, matches the record's rows and the parse output, and is labelled throughout as distinct from agent picks. Only the orchestrator can confirm the selections are genuine.

### Human Verification Required

None. Every success criterion is checkable by record, code inspection or a targeted test. The per-test judgements were made at the 66-03 blocking checkpoint.

### Gaps Summary

No gaps. All 15 reds are diagnosed with their F/F641/BASE65 observations and causes. 5 are fixed and pass at HEAD (re-run by this verifier). 10 are re-baselined, each with its own verbatim selection from the blocking checkpoint. The registry gate holds 15 rows and passes. The one outcome change outside the 15 went to the developer (R66-E6) and was closed by 66-08. The remaining review findings are disclosed debt that the developer carried to Phase 69 (R66-E8), and the full-suite check is deferred to Phase 69 by D66-06.

---

_Verified: 2026-11-29T03:45:00Z_
_Verifier: Claude (gsd-verifier)_
