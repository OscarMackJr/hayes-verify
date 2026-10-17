---
phase: 40-six-shard-governed-suite
verified: 2026-10-17T00:00:00Z
status: passed
score: 4/4 must-haves verified
overrides_applied: 0
deferred:
  - truth: "The two late test files (test_suite_shard_six_measurement.py, test_suite_shard_completeness_bound.py) are in a measured shard run"
    addressed_in: "Phase 45"
    evidence: "SHARD-05: 'After the last build phase and before the closing gate, all six shards are measured again at one frozen commit with their own record (Q11).'"
---

# Phase 40: Six-Shard Governed Suite Verification Report

**Phase Goal:** Every later full-suite run in this milestone fits the 2-hour in-session limit with
headroom, because the suite runs as six serial shards from one committed manifest, assigned from the
Phase 39 close-run timings, and the six-shard run is measured and proven to be the same suite. Each
pinned assertion, procedure document or record the change touches is named and superseded under a
recorded developer ruling.
**Verified:** 2026-10-17, at HEAD `2a4f9a8047` (branch `planning/aa4-d8-milestone`)
**Status:** passed
**Re-verification:** No. This is the first verification; no earlier 40-VERIFICATION.md existed.

Phase surface: `git diff --name-status 409ceff8a2 HEAD`. Outside `.planning/phases/40-*` it covers
these 17 paths. ROADMAP.md, REQUIREMENTS.md and STATE.md. Under `.planning/suite-runtime/`:
EXECUTOR-DISPATCH-TEMPLATE.md, SUITE-MEASURE-PHASE-40.json (A) and SUITE-SHARD-PROCEDURE.md.
`scripts/suite_shard_tools.py`. Under `tests/`: suite_estimates.json (A), suite_shards.json,
test_demo3_debt_pins.py, test_demo3_debt_suite_measurement.py, test_suite_shard_completeness.py (A),
test_suite_shard_completeness_bound.py (A), test_suite_shard_partition.py,
test_suite_shard_signed_list.py (A), test_suite_shard_six_measurement.py (A) and
test_suite_shard_six_tools.py (A). There are 82 commits in `409ceff8a2..HEAD`. No commit-message
grep was used.

## Goal Achievement

### Observable Truths

| # | Truth (ROADMAP SC) | Status | Evidence |
|---|---|---|---|
| 1 | One committed manifest lists explicit files for six shards. A named partition test fails on a planted dropped file and a planted duplicated file. The union of the six shards equals every collected test file. | VERIFIED | `tests/suite_shards.json`: six shards, 246 files, all unique. They equal the 246 `tests/test_*.py` files on disk, with none missing. At run commit 0ea7d9c5b2 the manifest's 244 files equal the 244 collected files. `test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file` passes. In memory, `partition_problems` returns `['tests/test_c.py is on disk but unassigned']` and `['tests/test_a.py is in shard-1 and shard-2']`, and `[]` on the real manifest. In pass-1, `collect-check.txt` and `union-check.txt` both end `PROBLEMS 0`. Independent recount: whole 7227 ids, union 7227, 0 duplicates, 0 missing, 0 extra. |
| 2 | Every test file has a Phase 39 close-run junit time or a recorded estimate under one stated rule. A named test fails when assignment gets an untimed file with no estimate. | VERIFIED | `40-ASSIGNMENT-WEIGHTS.json` has 244 files: 240 with source `junit` and 4 with source `estimate`. `tests/suite_estimates.json` has 6 entries: those 4 plus the 2 late files. Its rule is "the seconds of the file's own single-file run, with its summary line", and `load_estimates` checks it. `test_assign_refuses_an_untimed_file_with_no_estimate` and `test_the_assign_command_refuses_and_exits_one_without_an_estimate` both pass. In memory, `weigh` raises `EstimateError: untimed file with no estimate: tests/test_b.py`. |
| 3 | A new record shows six shards run serially at one frozen commit, each under 3600 s. Failed ids are the 11 known plus the 2 DEMO-0 provenance ids. The Phase 39 measurement record, 39-DISPOSITION and the GATE-02 record are byte-identical by named pin tests. `pyproject.toml` is unchanged. | VERIFIED | `SUITE-MEASURE-PHASE-40.json` names `run_commit` 0ea7d9c5b2… and `run_order` shard-6, 3, 1, 5, 2, 4. Each shard's preflight and post-check in `notes.txt` reads head=0ea7d9c5b2. The output files' timestamps run in series. Seconds: 2992.53, 3296.49, 3074.73, **3586.83**, 3241.42 and 2923.06. All are under 3600 and `shards_at_or_over_ceiling` is `[]`. `grep ^FAILED` over shard-*.txt gives 13 ids, the same as the record's `known_failed_ids`. The six output sha256 values recomputed with `sha256sum` match the record. The route command ended `EXIT 3`. The pin test `test_the_three_records_are_byte_identical_to_their_pinned_blobs` passes. `git hash-object` gives 27e9acbc, 1e8a21cc and 1a62803a, equal to the pins and to the blobs at 409ceff8a2. `git diff --quiet 409ceff8a2 HEAD -- pyproject.toml` gives EXIT=0, and so does the working tree. |
| 4 | A written record carries the developer's own answers and lists every pinned assertion and document the change touches, with how each is superseded. A named completeness test fails when a touched item is missing. | VERIFIED | `40-CHECKPOINT-SHARD-EDITS.md` was committed alone at R40 c9efeddc27. Its item table covers E1–E7a, E9, E10, M1–M4 and S1. Recorded selections, verbatim and dated 2026-10-14 by the orchestrator's AskUserQuestion: D1 "B1 pinned closing commit", D2 "Sixth group", D3 "Edit it", D4 "Every case", D5 "Next lightest", and "Approve" for G1–G5 and GM. The 40-09 edits are covered by the signed addendum `40-RULINGS-EXPECTED-IDS.md` (Q1–Q4 "Approve", Q5 "Rename pass-1 aside", Q6 "Approve"). `test_every_touched_pre_existing_file_and_node_is_on_the_signed_list` passes against BOUND e052f4612d. It removes each approved file item in memory and asserts the comparator reports it. Every path in the phase surface maps to an item or is a new file. The TD33 rows are superseded in `40-SHARD-SUPERSESSION.md` (S1); no source was edited. |

**Score:** 4/4 truths verified

### Deferred Items

| # | Item | Addressed In | Evidence |
|---|---|---|---|
| 1 | The two late test files, now on shard-6, are in no measured shard run, so manifest shard-6 `collected` 1735 and `seconds` 2923.06 do not include them. | Phase 45 | SHARD-05: all six shards are measured again at one frozen commit before the closing gate. |

### Required Artifacts

| Artifact | Status | Details |
|---|---|---|
| `tests/suite_shards.json` | VERIFIED | `measured: true`, `unsharded_collected` 7227, six shards with collected/seconds equal to the record. At 0ea7d9c5b2 it was `measured: false` with 244 files. Since then only shard-6 has gained the 2 late files. |
| `tests/suite_estimates.json` | VERIFIED | Version 1, the stated rule, 6 entries. Each entry's seconds equal its own summary line. |
| `scripts/suite_shard_tools.py` | VERIFIED | `weigh`, `load_estimates`, `union_problems`, `measured_manifest`, `measurement_record`, `union-check` and `measure-record` (891 lines). It is wired: the partition and six-tools tests run it through `runpy`. |
| `.planning/suite-runtime/SUITE-MEASURE-PHASE-40.json` | VERIFIED | Its figures match the external pass-1 outputs byte for byte (sha256), and its six shard file lists equal the manifest at the run commit. |
| `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` | VERIFIED | Rewritten under G4 (E9) and X5. It documents six serial shards and the `--junit`/`--estimates` assign. |
| The six Phase 40 test files | VERIFIED | `68 passed in 67.65s (0:01:07)` |
| `40-CHECKPOINT-SHARD-EDITS.md`, `40-RULINGS-EXPECTED-IDS.md`, `40-SHARD-SUPERSESSION.md` | VERIFIED | They are present and hold the verbatim selections quoted above. |

### Key Link Verification

| From | To | Via | Status |
|---|---|---|---|
| partition test | manifest + disk | `partition_problems(manifest, discover_test_files(ROOT))` | WIRED (`[]` on the real tree) |
| measurement record | pass-1 outputs | `output_sha256` per shard and the collect-only output | WIRED (all 7 hashes match) |
| manifest@run | record shard `files` | equality per shard | WIRED (6/6 True) |
| bound test | R40 record | `approved_items(RECORD_PATH)` with `tree_facts(OPENING_COMMIT, BOUND)` | WIRED |
| six-tools pin test | Phase 39 / 38 records | `PINNED_RECORDS` blob ids compared with HEAD and disk | WIRED |
| manifest figures | measurement record | none; D40-02 limit | NOT TIED (stated limit, see below) |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| Phase 40 tests | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` over the 6 `test_suite_shard_*` files | `68 passed in 67.65s (0:01:07)` | PASS |
| Phase 39 pin and measurement tests (E4/E5/E5a) | the same command over `tests/test_demo3_debt_pins.py` and `tests/test_demo3_debt_suite_measurement.py` | `60 passed in 52.16s` | PASS |
| Independent union recount | `./.venv/Scripts/python.exe -I` scratch script over pass-1 collect files | whole 7227 = union 7227; dups 0; missing 0; extra 0 | PASS |
| Failed-id set | `grep ^FAILED shard-*.txt` | 13 ids, equal to the record's `known_failed_ids` | PASS |
| pyproject unchanged | `git diff --quiet 409ceff8a2 HEAD -- pyproject.toml` | EXIT=0 | PASS |
| Fourth attempt preserved | `cmp fourth-before.sha fourth-after.sha` | identical | PASS |

The worktree porcelain count was 266 before and after these runs. No pytest process was running
before they started.

### Probe Execution

None declared. Step 7c does not apply.

### Requirements Coverage

| Requirement | Status | Evidence |
|---|---|---|
| SHARD-01 | SATISFIED | Truth 1 |
| SHARD-02 | SATISFIED | Truth 2 |
| SHARD-03 | SATISFIED | Truth 3. The Phase 39 record's blob is unchanged. |
| SHARD-04 | SATISFIED | Truth 4. 39-DISPOSITION and GATE-02 are byte-identical. |
| SHARD-05 | Not this phase | Mapped to Phase 45 (Pending) |

There are no orphaned requirements.

### Anti-Patterns Found

The phase's tests/, scripts/ and suite-runtime files contain no TBD, FIXME, XXX, TODO or HACK
markers. Info only: `test_the_manifest_has_the_pinned_shape_and_three_shards` keeps "three" in its
name while it asserts six. This is ruled: E3 says "its name is kept", approved under G1. The local
name `eleven` holds 13 (CR40R8-02, carried).

### Disclosures carried (not gaps)

- The fourth pass-1 attempt ended union-check `PROBLEMS 1`: two DEMO-0 provenance ids were
  unexpected, whole 7225. Under the developer's Q5 and Q6 rulings it was renamed to
  `pass-1-fourth-ems-drift`, and its sha256 lists are identical before and after. The fifth attempt
  supersedes it as the measured pass.
- For the fifth pass, EMS was detached at 62a8955 with its stash not popped, by the developer's
  selection "Launch with EMS as is" (`notes.txt`; 40-07-SUMMARY:183-184; 40-09-SUMMARY:125).
- The slowest shard, shard-4, ran 3586.83 s, 13.17 s under the 3600 s ceiling. That headroom is thin
  for SHARD-05.
- D40-02 (stated limit): no test ties the manifest's recorded figures to the measurement record. The
  check that `unsharded_collected` equals the collect-only count ran once and is not a test.
- Under D1/B1 (stated limit): edits after BOUND e052f4612d are not seen by the bound test. That
  includes 5a8f9a18dd's manifest row and estimate entry.
- `under_counted_files`: three demo3 debt files were weighed at their junit time (D40-11).
- Supersession residual T-40-69 and residual CR40R3-01 (developer: "Keep, state residual
  (Recommended)").
- Carried review items: CR40-04, 05, 06, 09, 14 and Info items. CR40R4-08..17. CR40R5-03, 04 and
  06..10. CR40R7-02..04. CR40R8-01..04. All Criticals across review rounds 1–8 are fixed or ruled;
  rounds 6 to 8 report 0 Critical.

### Human Verification Required

None. The developer checkpoints were performed and recorded verbatim. This verifier records them as
written and does not re-rule them.

### Gaps Summary

There are no gaps. All four roadmap criteria hold in code, in records, and in the external pass-1
outputs, which were checked independently. The deferred item (late files unmeasured) is SHARD-05 in
Phase 45.

---

_Verified: 2026-10-17_
_Verifier: Claude (gsd-verifier)_
