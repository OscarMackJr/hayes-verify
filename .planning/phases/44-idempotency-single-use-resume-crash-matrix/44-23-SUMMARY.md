---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 23
subsystem: run service (entry FINISH_SEAL) and its crash matrix
tags: [gap-closure, SC5, IDEM-06, R44-106, R44-107, R44-108, R44-109, R44-95, src-change]
requires: ["44-22"]
provides:
  - "src/hayes_verify/run_service_entry.py::_finishable_beside_stray_package"
  - "tests/test_run_service_crash_matrix.py::test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106"
  - "tests/test_run_service_crash_matrix.py::test_the_stray_package_finish_is_narrow_under_r44_106"
  - "tests/test_run_service_crash_matrix.py::test_the_stray_package_finish_is_load_bearing"
  - "tests/test_run_service_crash_matrix.py::test_no_row_is_exempted_from_the_final_event_check_under_r44_106"
affects:
  - src/hayes_verify/run_service_entry.py
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
key-files:
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_crash_matrix.py
    - tests/suite_estimates.json
decisions: []
metrics:
  tasks: 3
  completed: 2026-10-31
---

# Phase 44 Plan 23: src fix for crash-matrix rows 84-85 under R44-106 (summary)

A crash inside the FAILED-interrupted seal of VERIFY_PACKAGE_THEN_SEAL (crash-matrix rows 84 and
85) now ends in its final event on the next ordinary invocation: FINISH_SEAL appends the final
event citing the durable record (FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION, exit 31, terminal
record sha256 `053498a10e9ba451e406bc164e34d0940c59cda2dbf57c7b41b8e12b46d9cba3`, one publish
`0007-FAILED.json`). Before this plan both rows ended STORE_LOG_NOT_INTACT, exit 33, with no final
event, on every invocation. The finished run is byte for byte the run row 86 leaves. Nothing in
this plan is a ruling.

## Authority

- **developer ruling R44-106** ("Fix in a src gap plan") authorized the src change for this
  purpose only; everything CLAUDE.md § Scope forbids stays forbidden.
- **developer ruling R44-107** ("Closed by later mitigation") closed T-44-53c, T-44-55c, T-44-59c
  and T-44-66; this plan does not reopen them.
- **developer ruling R44-108** ("Exempt like row 86 (Recommended)") ruled the seal-finding
  exemption: rows 84-85's remaining `TERMINAL_PACKAGE_PRESENCE_MISMATCH` (row 86's finding) is
  exempted through the new `R44_106_FINISHED_ROWS = (84, 85)`, naming exactly row 86's problem
  string; R44-13 is not widened.
- **developer ruling R44-109** ("Permit all as named (Recommended)") permitted exactly the named
  edits: crash-matrix E1-E8 (54 removed lines), the entry src change (`:921` and `:1083` removed,
  44 lines added, under R44-106), the `2 2` crash-matrix estimate refresh, and leaving the 12 older
  "SC5 not met" comments unedited as history. Its Scope ends "Nothing else may be edited." All four
  selections are recorded verbatim in `44-RULINGS-REVIEW.md` (R44-108/R44-109 committed alone at
  `8caebfbf01`).
- R44-95 (the developer's delegation) covers the loop around 44-23 (checker, review, suite timing);
  any selection made in that loop is an orchestrator selection, not a developer ruling. This
  executor made no selection.

**SC5.** SC5's final-event check now holds for every row; no row is exempted from it
(`SC5_UNRULED_EXCEPTION_ROWS == ()`). SC5 counts as met for rows 84-85 with this named finding
(`TERMINAL_PACKAGE_PRESENCE_MISMATCH`, row 86's) once 44-23 is verified (R44-108). It is not yet
verified: the review round, the governed full suite, gsd-secure-phase and re-verification follow
this plan (R44-106 Scope).

## The design (as planned)

FINISH_SEAL appends the final event when `_finishable` holds, or when the new
`_finishable_beside_stray_package` holds. The helper finishes only the VERIFY arm's FAILED record
beside its unverified package: log at EVALUATING; ledger this run or absent; a package stored;
record FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION with a null cause, a null package digest and
`stopped_at` EVALUATING; and `_sealed_consistent` holding with the package left out, so a record
bound to a foreign manifest still refuses. It is looked up through `globals()` at call time after
`_finishable` (R44-36 pattern). `RULES`, `ACTIONS`, `seal_problems`, `_finishable`,
`_sealed_consistent` and every `_seal` call site are unchanged; no import was added. The finished
run is byte for byte the run row 86 leaves (T1 asserts the store tree, less the crash's own
`.record-*.tmp`, equals row 86's), so its one remaining seal finding is row 86's, and a further
duplicate is R44-13's exit 33.

Rejected (from the plan): (a) changing `seal_problems` / `_package_presence_ok` to accept FAILED
beside a package -- changes row 86 and overturns R44-13, R43-16 and R43-20; (b) changing the VERIFY
arm not to seal FAILED beside a package -- changes rows 83 and 86 and every 44-16 boundary pin, and
is the deferred WR44-03 question (R44-29); (c) a ninth recovery action -- changes `ACTIONS`, the
totality tests and the `decide` table pins for no behavioural gain; (d) any seal-clean design --
impossible without (a) or (b), since the published FAILED record and the stray package can be
neither rewritten nor deleted (D42-06, R42-01).

## Planner's readings (repeated; none is a ruling)

1. The helper's ten checks, in source order: last_state EVALUATING; ledger this run or absent; a
   package stored; record is a dict; `terminal_state` FAILED; `reason_code`
   SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION; `cause_code` null; `package_sha256` null; `stopped_at`
   EVALUATING; `_sealed_consistent` with the package left out.
2. Three checks are independently load-bearing: the ledger check, the reason check and
   `_sealed_consistent` (killed by T2's foreign-manifest leg only). The other seven -- last_state,
   package presence, the dict check, `terminal_state`, `cause_code`, `package_sha256`,
   `stopped_at` -- are redundant guards. The last_state check is a redundant guard, not
   independently load-bearing: every residue it refuses (a log at ACQUIRING) is also refused by the
   `stopped_at` check and by `_sealed_consistent`. No RED kill is claimed for any of the seven.
3. The twelve older comments saying SC5 is (still) not met for rows 84-85 (R44-56) are left
   unedited as history (R44-109); the new block's header states that R44-106 supersedes them.

## Commits

- N0 = 268 (porcelain at start). `P` = `1be40f4b676cbe2cb4d6736eea0578db1ff2e906` (plan commit,
  parent `8caebfbf01`).
- Commit S `e5b08c431fa5fb972d402b3768393e4783ca388b`
  `fix(44-23): FINISH_SEAL finishes the VERIFY arm's FAILED record beside its unverified package, so a crash in that seal still ends in its final event (R44-106)`
  numstat `44	2	src/hayes_verify/run_service_entry.py`.
- Commit T `a5b53403f9e35c004d83de6f4e2faae8ce58ee2e`
  `test(44-23): rows 84-85 end in their final event; the R44-56 pin is replaced and the finish is pinned narrow and load-bearing (R44-106)`
  numstat `2	2	tests/suite_estimates.json` and `233	54	tests/test_run_service_crash_matrix.py`.
- SUMMARY commit: recorded in the return to the orchestrator (a commit cannot name its own hash).

## Edits, line by line (permitted by R44-109)

src (entry sha256 `72e529d2...17a88` -> `033f8ea887de056855887c40214f84be8ac212dc0de1a92e02922ec88973a845`,
1654 lines), hunks `@@ -794,0 +795,35 @@`, `@@ -921 +956,2 @@`, `@@ -1083 +1119,7 @@`. The two
removed src lines: `:921` (the `_existing_run` docstring line "appends the final event citing the
stored terminal record when `_finishable`, else") and `:1083` (`if not
globals()["_finishable"](found, chain.record_bytes(event), name):`).

Crash matrix (`04a2bc69...c77e1` -> `7d30fb2607c8bc09086954cf1bb13dec318bc3384aa5f040046f0b78f105685a`,
9168 -> 9347 lines), 54 removed lines, old numbers: E1 3819-3823 (5, section comment); E2 3955-3956
(2, `EXTRA_SEAL_NEXT` rows 84-85); E3 4086-4090 (5, the R44-56 comment and
`SC5_UNRULED_EXCEPTION_ROWS = (84, 85)`, now `()`); E3b insertion after 4099 (0 removed,
`R44_106_FINISHED_ROWS = (84, 85)`); E4 4125-4126 (2, row 84 `"-"`/`33` -> `"FAILED"`/`31`); E5
4139-4140 (2, row 85 likewise); E6 4498 (1, docstring); E7 4506 (1, the `elif` gaining
`R44_106_FINISHED_ROWS`); E8 4757-4792 (36, `test_sc5_is_not_met_for_rows_84_and_85_under_r44_56`
and its 2 trailing blank lines, replaced by T4). 5+2+5+2+2+1+1+36 = 54. Appended block 202 lines
(sha256 `6eb29c54593d2eb9c1f8e95f023bd891ed8f6fd728ba9875a43f89cab75d1941`).

Estimates: the crash-matrix entry only, `2 2`: `"681 passed in 272.43s"` -> `"684 passed in 270.63s"`
(seconds 272.43 -> 270.63), via `44-20-estimate.py` (sha256 `887b65dff6e6f583d7180118b2bcbe07832eaecf3f820f6f0e08616c06a6f20b`).

`44-SECURITY.md` rows T-44-76, T-44-83, T-44-83b, T-44-83c and SC5-R44-56 cite the deleted
`test_sc5_is_not_met_for_rows_84_and_85_under_r44_56`; the next gsd-secure-phase re-points them
(R44-109 Scope). This plan did not edit `44-SECURITY.md`.

Edit checks (`44-23-edit-check.py`; base sha256, new sha256, numstat and exact `-U0` hunk list):

```
44-23-edit-crash-pre.txt: EDIT CHECK BASE: 1be40f4b676cbe2cb4d6736eea0578db1ff2e906
                          EDIT CHECK CRASH: PASS 233 54
44-23-edit-entry-pre.txt: EDIT CHECK BASE: 1be40f4b676cbe2cb4d6736eea0578db1ff2e906
                          EDIT CHECK ENTRY: PASS 44 2
44-23-edit-entry.txt (--committed, HEAD~1 == P):
                          EDIT CHECK BASE: 1be40f4b676cbe2cb4d6736eea0578db1ff2e906
                          EDIT CHECK ENTRY: PASS 44 2
44-23-edit-crash.txt (--committed, HEAD~1 == S):
                          EDIT CHECK BASE: e5b08c431fa5fb972d402b3768393e4783ca388b
                          EDIT CHECK CRASH: PASS 233 54
```

Edit scripts: `44-23-cand-tests.py` printed `applied` for E1, E2, E3, E3b, E4, E5, E6 (table E6+E7),
`E7 pin test removed lines 36` (table E8), after-sha256 `7d30fb26...685a` 9347 lines;
`44-23-cand-src.py` printed before/after sha256 as above and `lines 1654`.

Lint: crash matrix `ruff check` `All checks passed!`; `ruff format --check --diff` shows only the
pre-existing R44-84 hunk `@@ -4952,10 +4952,7 @@`; hook tokens, `evaluator_registry`,
`evaluator_families` and `with .* as monkeypatch` each 0. Entry `ruff check` `All checks passed!`,
`ruff format --check` `1 file already formatted`. Line-length regression `8 passed` before S
(`ll-s-pre`) and after T (`ll-t`).

## RED evidence (in memory; every disarm on `held`)

Pre (HEAD src, candidate tests), `44-23-red-pre.txt`:

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG restored T1: AssertionError at test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106: assert envelope["submission"] == store.SUBMISSION_RUN_OPENED, (number, envelope); fired [] (0.6s)
LEG restored T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["terminal_state"] == lifecycle.FAILED, (leg, envelope); fired [] (0.2s)
LEG restored T4: AssertionError at test_no_row_is_exempted_from_the_final_event_check_under_r44_106: assert raw == list(R44_13_RULED_PROBLEMS), (number, raw); fired [] (0.3s)
LEG restored row84: AssertionError at test_extra_seal_matrix_rows: assert extra_seal_row_problems(row, observed) == [], (; fired [] (0.3s)
RED VERDICT: PASS 4/4
tracked files untouched: True
read_text restored: True
stores left: []
```

T3 alone at HEAD src (`44-23-red-pre-t3.txt`): `1 failed in 0.79s`, `AttributeError: <module
'hayes_verify.run_service_entry' ...> has no attribute '_finishable_beside_stray_package'` at
`monkeypatch.setattr(entry, "_finishable_beside_stray_package", ...)` (crash matrix :9312).
Recorded only; an AttributeError is not a RED and is not counted.

Green (committed src S), `44-23-red-green.txt`:

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
HELPER SOURCE PINNED: True
LEG D-false T1: AssertionError at test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106: assert envelope["submission"] == store.SUBMISSION_RUN_OPENED, (number, envelope); fired ['called'] (0.6s)
LEG D-false T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["terminal_state"] == lifecycle.FAILED, (leg, envelope); fired ['called'] (0.2s)
LEG D-false T3: AssertionError at test_the_stray_package_finish_is_load_bearing: assert restored["terminal_state"] == lifecycle.FAILED, restored; fired ['called'] (0.6s)
LEG D-false T4: AssertionError at test_no_row_is_exempted_from_the_final_event_check_under_r44_106: assert raw == list(R44_13_RULED_PROBLEMS), (number, raw); fired ['called'] (0.3s)
LEG D-false row84: AssertionError at test_extra_seal_matrix_rows: assert extra_seal_row_problems(row, observed) == [], (; fired ['called'] (0.3s)
LEG D-true T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope); fired ['called'] (0.5s)
LEG M-ledger T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope); fired ['called'] (0.7s)
LEG M-reason T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope); fired ['called'] (0.9s)
LEG M-consistent T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope); fired ['called'] (1.4s)
LEG S-state T2: returned; fired ['called'] (1.4s)
LEG S-package T2: returned; fired ['called'] (1.2s)
LEG S-dict T2: returned; fired ['called'] (1.2s)
LEG S-terminal_state T2: returned; fired ['called'] (1.3s)
LEG S-cause T2: returned; fired ['called'] (1.2s)
LEG S-digest T2: returned; fired ['called'] (1.3s)
LEG S-stopped T2: returned; fired ['called'] (1.2s)
LEG M-none T2: returned; fired ['called'] (1.2s)
LEG restored T1: returned; fired [] (0.9s)
LEG restored T2: returned; fired [] (1.2s)
LEG restored T3: returned; fired [] (0.6s)
LEG restored T4: returned; fired [] (0.9s)
LEG restored row84: returned; fired [] (0.3s)
RED VERDICT: PASS 22/22
FIRED CHECK: PASS 17/17
tracked files untouched: True
read_text restored: True
stores left: []
```

The seven S- legs (redundant guards) returned as measured; they are recorded, never claimed as
load-bearing. No disarm was made on disk.

## Gates and node runs

- HEAD-blob pre-flight after S, `44-23-blob.txt`: `1 passed in 0.38s`; both `git diff --quiet`
  src commands exited 0 before every crash-matrix, RED-green and gate run.
- Crash matrix, `44-23-cm-1.txt`: `684 passed in 270.63s (0:04:30)`.
- S9 node `test_no_test_writes_the_real_consumption_record`, `44-23-s9.txt`: `1 passed in 26.63s`.
- Gate (a) (44-22's command), `44-23-gate-a.txt`: `1330 passed in 633.25s (0:10:33)`.
- `tests/test_demo1b_consumption_record.py`, `44-23-cr.txt`: `25 passed in 47.19s`.
- Purity `test_first_party_origin_outside_repo_is_rejected`, `44-23-purity.txt`: `1 passed in 0.10s`.
- Offline `test_suite_wide_network_capable_imports_are_confined`, `44-23-offline.txt`: `1 passed in 0.46s`.
- `.pytest-temp` dangling links before DEMO-0: `0`.
- DEMO-0 sweep (`tests/test_demo0_*.py`), `44-23-demo0.txt`: `4 failed, 1115 passed in 3538.57s
  (0:58:58)`. No R44-23 git-timeout occurred; no node was re-run.
- DEMO-0 classification (`44-23-classify.py`, reading `EXPECTED_FAILED_IDS` from
  `scripts/suite_shard_tools.py`), `44-23-demo0-classify.txt`:

```
SUMMARY 4 failed, 1115 passed in 3538.57s (0:58:58)
FAILED ['tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected']
EXPECTED_HIT ['tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected']
UNEXPECTED []
ERRORS []
```

- (c) `git diff --quiet -- pyproject.toml contracts .gitignore schemas` `EXIT=0`;
  `git diff --name-only P HEAD -- src` prints only `src/hayes_verify/run_service_entry.py`.
- (d) Clean checkout `44-20-clean-checkout.py --final`, `44-23-clean.txt`:

```
CLEAN (15 nodes and the 44-17 disclosure): each untracked 0, diff exit 0
44-17 SEAL SWEEP READS UNTRACKED: 0
RUN-SERVICE GLOBS ON DISK: 0
LS-FILES EQUALS LS-TREE: True (82 = 82)
SRC WORKTREE EQUALS HEAD: True
SRC INDEX EQUALS HEAD: True
read_text and glob restored: True
tracked files untouched: True
read_text restored: True
stores left: []
CLEAN CHECKOUT EQUIVALENT: PASS 15/15
```

- (e) Shard projection `44-23-shard-ceiling.py`, `44-23-shard.txt`:

```
anchor: 424281070e shard-6 measured 1957.07 crash-matrix estimate then 33.63 runs 270.63 max 270.63 projected 2194.07
suite_shards.json shard-6 2923.06 predates the crash matrix and is not used
SHARD CEILING: PASS
```

- Porcelain: 268 at start; 269 between Task 1 and commit T (the edited crash matrix); 268 after
  commit T, after the gates and after the SUMMARY commit. Venv interpreter processes: 0 before every
  launch.

The full suite was not run by this plan. R44-88's pre-flight, the review round, the governed full
suite, gsd-secure-phase and re-verification are orchestrator steps after this plan (R44-106 Scope).

## Deviations from Plan

None in the repository: every edit is the measured bytes, and every pre-registered figure was
met (RED pre 4/4; crash matrix 684; RED green 22/22, FIRED 17/17, helper source pinned; gate (a)
1330; consumption record 25; line-length 8; purity, S9, offline and HEAD-blob 1 each; DEMO-0
`4 failed, 1115 passed`, `UNEXPECTED []`, `ERRORS []`; numstats `44 2`, `233 54`, `2 2`).

Executor notes (not deviations from any ruled edit):
- `$SP` equals `$PROBE` in this session, so `44-20-estimate.py` read `44-23-cm-1.txt` in place;
  no copy was made.
- The crash-matrix run used T-44-125's command as written (without `-p no:cacheprovider`);
  `.pytest_cache` is ignored, and porcelain stayed as predicted.
- `44-23-shard-ceiling.py` reads the one crash-matrix run this plan makes (`44-23-cm-1.txt`), where
  44-22's read two; the projection, anchor assertions and allowed-set check are otherwise 44-22's.
- The DEMO-0 sweep took 0:58:58, under the 1-2 h runtime estimate (not a gate).
- Runtime of the crash matrix 270.63 s and gate (a) 633.25 s (gate (a) slightly above the
  470-600 s estimate; not a gate).

## Known Stubs

None.

## Self-Check: PASSED

S, T and the plan commit exist in `git rev-list HEAD`; entry, crash matrix and estimates hold the
sha256 recorded above; every scratch output cited exists in the session scratchpad.
