---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 24
subsystem: run service (entry FINISH_SEAL stray-package finish) and its crash matrix
tags: [gap-closure, SC5, IDEM-06, R44-110, R44-111, R44-112, R44-113, R44-114, R44-116, R44-117, R44-118, R44-119, R44-95, src-change]
requires: ["44-23"]
provides:
  - "src/hayes_verify/run_service_entry.py::_finishable_beside_stray_package (reason set widened)"
  - "tests/test_run_service_crash_matrix.py::test_a_raised_seal_beside_its_package_finishes_under_r44_110"
  - "tests/test_run_service_crash_matrix.py::test_last_state_and_stopped_at_are_a_jointly_load_bearing_pair_under_r44_113"
  - "tests/test_run_service_crash_matrix.py::test_the_r44_56_exemption_branch_stays_unused_under_r44_112"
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
requirements-completed: [IDEM-01, IDEM-02, IDEM-03, IDEM-04, IDEM-05, IDEM-06]
---

# Phase 44 Plan 24: the RAISED residue beside its package finishes under R44-110 (summary)

A fresh run whose SEALED seal raises an uncoded error after `package.json` is published leaves,
through the R43-04 handler, a FAILED SVC_RUN_RAISED_UNEXPECTEDLY record (null cause, null package
digest, `stopped_at` EVALUATING) beside the package. Crashed after that `terminal.json` or before
its `0007-FAILED.json`, it now ends on the next ordinary invocation in its final event: FAILED
SVC_RUN_RAISED_UNEXPECTEDLY, exit 31, no package digest, one publish `0007-FAILED.json`, a store
byte-equal to the uncrashed run's, and a further duplicate exit 33 with nothing written, as row
86's is. Before this plan it ended STORE_LOG_NOT_INTACT, exit 33, on every invocation. This
executor made no selection and recorded no ruling.

## Authority

- **developer ruling R44-110** ("Widen in gap plan 44-24 (Recommended)") authorized the src change
  for this purpose only: the stray-package finish helper also accepts a FAILED
  SVC_RUN_RAISED_UNEXPECTEDLY record (all its other checks unchanged), and T2's RAISED leg becomes
  a finished leg (S3, S2's reason text, C8, T5).
- **developer ruling R44-111** ("Fix in 44-24 (Recommended)") permitted S1-S2 (the
  `_sealed_consistent` and helper docstrings).
- **developer ruling R44-112** ("Reword the 4, keep dead code (Recommended)") permitted C1-C3 and
  C5, kept `SC5_UNRULED_EXCEPTION_PROBLEMS` and its branch, and required T7.
- **developer ruling R44-116** ("Permit :8573, :9239, :9245 (Recommended)") permitted C4, C6 and
  C7.
- **developer ruling R44-117** ("Reword them in commit S (Recommended)") permitted S4 and S5
  (comment and docstring text only).
- **orchestrator selection R44-113** and **orchestrator selection R44-114** (made under the
  developer's R44-95 delegation) were applied additively (T6; the T2 spy).
- **orchestrator selection R44-118** kept T5 and its one in-memory one-shot fault.
- **orchestrator selection R44-119** permitted the `2 2` crash-matrix estimate refresh.
- R44-115 needed no 44-24 change: the next gsd-secure-phase re-points T-44-76, T-44-83, T-44-83b,
  T-44-83c and SC5-R44-56.

All are recorded verbatim in `44-RULINGS-REVIEW.md` (R44-110..R44-115 at `d155e25276`,
R44-116..R44-119 alone at `0545d7fdbf`). Everything CLAUDE.md § Scope forbids stayed forbidden; no
live run, push, merge, dispatch or binding activation was made.

## The correction (R44-113)

The 44-23 PLAN, the 44-23 SUMMARY (§ Planner's readings, item 2) and T-44-122 said the helper's
last_state check is a redundant guard because every residue it refuses "is also refused by the
`stopped_at` check and by `_sealed_consistent`". The `_sealed_consistent` half is false.
`_sealed_consistent` with the package left out **does not refuse** a FAILED
SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION record at ACQUIRING or CONSUMED whose `stopped_at` agrees
with the log:

- `probe_acquiring.py` (planning, sha256 `1bff5f22...a410a64b`) reproduced
  `sealed_consistent(pkg=None): True` for ACQUIRING/ACQUIRING and CONSUMED/CONSUMED interrupted
  records, each `with pkg: ('TERMINAL_PACKAGE_PRESENCE_MISMATCH',)`.
- `$PROBE/44-24-probe-helper-r1.txt` (the probe over the final candidate; candidate helper segment
  sha256 `15e5e39f6968a50cbd310f8d2a515874ad12ff128ad56a8c2bb5aa75cabd1de0`, 37 lines; the
  draft-candidate output `44-24-probe-helper.txt` is not cited):

```
ACQ this I                 action=FINISH_SEAL final=0006-FAILED.json _finishable=False consistent(no pkg)=True HEAD=False candidate=False M-no-interrupted=False M-no-raised=False M-no-reason=False M-joint=True S-state=False S-stopped=False
CONS this I                action=FINISH_SEAL final=0005-FAILED.json _finishable=False consistent(no pkg)=True HEAD=False candidate=False M-no-interrupted=False M-no-raised=False M-no-reason=False M-joint=True S-state=False S-stopped=False
```

- This executor's own RED green legs (below): M-joint T2 and M-joint T6 killed; S-state T2 and
  S-stopped T2 returned (each of the pair covers the other).

So last_state and `stopped_at` are a **jointly load-bearing** pair: the helper as bound refuses
such a record beside a package, so does an exact copy with either check removed, and an exact copy
with both removed finishes it. T6 and M-joint pin it. The committed 44-23 files were not edited.

## The reachability limit (T-44-136, accepted under R44-110)

The RAISED residue is **fault-only** reachable: no crash-matrix row and no earlier plant reaches
it (the `raised` and `finish_failed` paths fault before any package is published; the sited plants
publish a phantom and never raise). T5 plants the one fault in memory (a one-shot
`_raise_planted_uncoded_error` KeyError at the SEALED seal, composed with the existing
`crashing_seam`); the residue, the crash and the finish are the real `_run_opened`, `_seal`, store
and FINISH_SEAL. No real source of the fault is exercised.

## Planner's readings (repeated; none is a ruling)

1. T2's refused slot: with the RAISED leg moved to `finished`, a new refused FAILED
   SVC_BOUND_FILES_CHANGED_DURING_RUN leg (a record the real code never seals beside a package)
   keeps the reason-check removal killed (M-no-reason). It is inserted.
2. The spy without a signature change: T2 rebinds its local `resume_tests` to `_SpiedResume`,
   whose `_next` installs the spy on a fresh MonkeyPatch undone in `finally`. No
   `with ... as monkeypatch:` is written.
3. T5's fault is new; the rest is existing machinery (kept by orchestrator selection R44-118).
4. T6 reads the helper from the entry file; its "bound" variant asks the live binding.

## Commits

- N0 = 268 (porcelain at start). `P` = `2b7ed513b0b0412e6299b3555337d32a653d8554` (plan commit,
  parent `0545d7fdbf7c4499576df31e4b825a37613a79af`). `git diff --stat a5b53403f9 P -- src tests
  scripts pyproject.toml` empty; venv interpreter processes 0.
- Commit S `8ed9cb49889cc5df27991011264b19383cdc349a`
  `fix(44-24): the stray-package finish also accepts the R43-04 handler's FAILED SVC_RUN_RAISED_UNEXPECTEDLY record; its docstrings and the FINISH_SEAL comment are corrected (R44-110, R44-111, R44-117)`
  numstat `19	15	src/hayes_verify/run_service_entry.py`.
- Commit T `d7b61303c620442112381c03494ccbba02f21285`
  `test(44-24): the RAISED residue beside its package finishes; T2 is spied and widened, the last_state/stopped_at pair and the unused R44-56 branch are pinned (R44-110, R44-112, R44-113, R44-114, R44-116)`
  numstat `2	2	tests/suite_estimates.json` and `278	8	tests/test_run_service_crash_matrix.py`.
- SUMMARY commit: recorded in the return to the orchestrator (a commit cannot name its own hash).

## Edits, line by line

src (entry sha256 `033f8ea887de056855887c40214f84be8ac212dc0de1a92e02922ec88973a845`, 1654 lines
-> `5e3293d31a54f3b2c68ebca96fbf7dbfe2dacc41b517dce3c7674a82627e8013`, 1658 lines), applied only by
`44-24-cand-src.py` (sha256 `c8ce8356...f8bb`). 15 removed lines, old numbers at `d155e25276`:
S1 765-766 (R44-111, `_sealed_consistent` docstring, now naming three callers); S2 796-804
(R44-111 and R44-110, the helper's 9-line docstring, now 12 lines); S3 816 (R44-110, the reason
check, now the two-member set); S4 957 (R44-117, `_existing_run` docstring line); S5 1120-1121
(R44-117, the FINISH_SEAL comment). 2 + 9 + 1 + 1 + 2 = 15.

Crash matrix (`7d30fb2607c8bc09086954cf1bb13dec318bc3384aa5f040046f0b78f105685a`, 9347 lines ->
`76ea135bd0861109f96f6a6cb958ddf4a4d0b0c46854bd2ede9dd3f426852452`, 9617 lines), applied only by
`44-24-cand-tests.py` (sha256 `241cd96c...9f21`) with block `44-24-cand-block.txt` (sha256
`3d6e799a...7d126b15`, 253 lines). 8 removed lines, old numbers: C1 5051, C2 5755, C3 7246, C4 8573,
C5 8574 (R44-112 for C1-C3 and C5; R44-116 for C4); C6 9239, C7 9245 (R44-116, T2's docstring);
C8 9257 (R44-110, the RAISED leg leaves `refused`, joining `finished` at new 9259; the BOUND_FILES
leg takes its refused slot at new 9264).

`44-24-cand-tests.py` printed `applied docstring line` 5051, 5755, 7246, 8573, 8574, 9239, 9245,
then the six T2 labels (refused BOUND_FILES leg; RAISED joins finished; spy and note; per-leg reset;
finished-leg checks; refused-leg check), `after sha256 76ea135b...2452`, `lines 9617`.
`44-24-cand-src.py` printed five `applied` lines (R44-111 `_sealed_consistent` docstring, R44-111
helper docstring, R44-110 reason set, R44-117 `_existing_run` docstring, R44-117 FINISH_SEAL
comment), `after sha256 5e3293d3...8013`, `lines 1658`.

Estimates (orchestrator selection R44-119): the crash-matrix entry only, via `44-20-estimate.py`:
`"684 passed in 270.63s"` -> `"687 passed in 269.69s"`, seconds 270.63 -> 269.69; new sha256
`33aeeeb4f2aeadb44a9c76180d41e06bf271e19cdde678951c6ece675f4b57f5`.

Edit checks (`44-24-edit-check.py`, sha256 `85f7b0f0...fc43`):

```
44-24-edit-crash-pre.txt:  EDIT CHECK BASE: 2b7ed513b0b0412e6299b3555337d32a653d8554
                           EDIT CHECK CRASH: PASS 278 8
44-24-edit-entry-pre.txt:  EDIT CHECK BASE: 2b7ed513b0b0412e6299b3555337d32a653d8554
                           EDIT CHECK ENTRY: PASS 19 15
44-24-edit-entry.txt (--committed, HEAD~1 == P):
                           EDIT CHECK BASE: 2b7ed513b0b0412e6299b3555337d32a653d8554
                           EDIT CHECK ENTRY: PASS 19 15
44-24-edit-crash.txt (--committed, HEAD~1 == S):
                           EDIT CHECK BASE: 8ed9cb49889cc5df27991011264b19383cdc349a
                           EDIT CHECK CRASH: PASS 278 8
44-24-edit-estimates.txt (--committed, HEAD~1 == S):
                           EDIT CHECK BASE: 8ed9cb49889cc5df27991011264b19383cdc349a
                           EDIT CHECK ESTIMATES: PASS 2 2
```

Entry hunks `@@ -765,2 +765,2 @@`, `@@ -796,9 +796,12 @@`, `@@ -816 +819,2 @@`, `@@ -957 +961 @@`,
`@@ -1120,2 +1124,2 @@`. Crash hunks: the thirteen of the plan, `@@ -5051 +5051 @@` through
`@@ -9347,0 +9365,253 @@`, with the eight removed lines C1-C8 printed by number and text. Estimates
hunk `@@ -47,2 +47,2 @@`, removed 47 `      "seconds": 270.63,` and 48
`      "summary_line": "684 passed in 270.63s"`, added 47 `      "seconds": 269.69,` and 48
`      "summary_line": "687 passed in 269.69s"`.

Lint: crash matrix `ruff check` `All checks passed!`; `ruff format --check --diff` shows only the
pre-existing R44-84 hunk `@@ -4952,10 +4952,7 @@`; hook tokens, `evaluator_registry`,
`evaluator_families` and `with .* as monkeypatch` each 0. Entry `ruff check` `All checks passed!`,
`ruff format --check` `1 file already formatted`. Line-length regression `8 passed in 3.28s`
before S (`ll-s-pre`) and `8 passed in 2.68s` after T (`ll-t`).

## RED evidence (in memory; every disarm on `held`)

Pre (HEAD src, candidate tests), `44-24-red-pre.txt`:

```
crash matrix: C:\temp\standars\hayes-verify\tests\test_run_service_crash_matrix.py
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG restored T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["terminal_state"] == lifecycle.FAILED, (leg, envelope); fired [] (0.6s)
    message: (('EVALUATING', 'this', 'SVC_RUN_RAISED_UNEXPECTEDLY', 'EVALUATING', False), {'journal_entry': None, 'package_sha256': None, 'reason_code': 'STORE_LOG_NOT_INTAC
LEG restored T5: AssertionError at test_a_raised_seal_beside_its_package_finishes_under_r44_110: assert envelope["submission"] == store.SUBMISSION_RUN_OPENED, (index, envelope); fired [] (0.5s)
    message: (10, {'journal_entry': None, 'package_sha256': None, 'reason_code': 'STORE_LOG_NOT_INTACT', 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', 'run_id': 'SVC-fce1b7e
LEG restored T6: returned; fired [] (1.5s)
LEG restored T7: returned; fired [] (0.2s)
RED VERDICT: PASS 4/4
tracked files untouched: True
read_text restored: True
stores left: []
```

Green (committed src S), `44-24-red-green.txt` (message lines omitted here; they are in the file):

```
crash matrix: C:\temp\standars\hayes-verify\tests\test_run_service_crash_matrix.py
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
HELPER SOURCE PINNED: True
LEG D-false T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["terminal_state"] == lifecycle.FAILED, (leg, envelope); fired ['called'] (0.2s)
LEG D-false T5: AssertionError at test_a_raised_seal_beside_its_package_finishes_under_r44_110: assert envelope["submission"] == store.SUBMISSION_RUN_OPENED, (index, envelope); fired ['called'] (0.6s)
LEG D-true T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope); fired ['called'] (0.8s)
LEG M-no-interrupted T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["terminal_state"] == lifecycle.FAILED, (leg, envelope); fired ['called'] (0.2s)
LEG M-no-interrupted T1: AssertionError at test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106: assert envelope["submission"] == store.SUBMISSION_RUN_OPENED, (number, envelope); fired ['called'] (0.7s)
LEG M-no-raised T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["terminal_state"] == lifecycle.FAILED, (leg, envelope); fired ['called'] (0.7s)
LEG M-no-raised T5: AssertionError at test_a_raised_seal_beside_its_package_finishes_under_r44_110: assert envelope["submission"] == store.SUBMISSION_RUN_OPENED, (index, envelope); fired ['called'] (0.5s)
LEG M-no-reason T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope); fired ['called'] (1.3s)
LEG M-joint T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope); fired ['called'] (0.8s)
LEG M-joint T6: AssertionError at test_last_state_and_stopped_at_are_a_jointly_load_bearing_pair_under_r44_113: assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope); fired ['called'] (0.2s)
LEG M-ledger T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope); fired ['called'] (0.9s)
LEG M-consistent T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert envelope["reason_code"] == "STORE_LOG_NOT_INTACT", (leg, envelope); fired ['called'] (1.4s)
LEG S-state T2: returned; fired ['called'] (1.4s)
LEG S-stopped T2: returned; fired ['called'] (1.4s)
LEG M-none T2: returned; fired ['called'] (1.5s)
LEG P1 T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert consulted == [False], (leg, consulted); fired ['pre-empted refusal 1'] (0.9s)
LEG P2 T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert consulted == [False], (leg, consulted); fired ['pre-empted refusal 2'] (1.0s)
LEG P3 T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert consulted == [False], (leg, consulted); fired ['pre-empted refusal 3'] (1.1s)
LEG P4 T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert consulted == [False], (leg, consulted); fired ['pre-empted refusal 4'] (1.5s)
LEG P5 T2: AssertionError at test_the_stray_package_finish_is_narrow_under_r44_106: assert consulted == [False], (leg, consulted); fired ['pre-empted refusal 5'] (1.5s)
LEG R-rows T7: AssertionError at test_the_r44_56_exemption_branch_stays_unused_under_r44_112: assert SC5_UNRULED_EXCEPTION_ROWS == (); fired ['compared'] (0.0s)
LEG R-read T7: AssertionError at test_the_r44_56_exemption_branch_stays_unused_under_r44_112: assert len(reads) == 1, [node.lineno for node in reads]; fired ['read'] (0.1s)
LEG R-guard T7: AssertionError at test_the_r44_56_exemption_branch_stays_unused_under_r44_112: assert guards == ["row[0] in SC5_UNRULED_EXCEPTION_ROWS"], guards; fired ['read'] (0.2s)
LEG restored T1: returned; fired [] (0.9s)
LEG restored T2: returned; fired [] (1.4s)
LEG restored T3: returned; fired [] (0.6s)
LEG restored T4: returned; fired [] (0.9s)
LEG restored T5: returned; fired [] (0.9s)
LEG restored T6: returned; fired [] (1.2s)
LEG restored T7: returned; fired [] (0.1s)
LEG restored row84: returned; fired [] (0.3s)
RED VERDICT: PASS 31/31
FIRED CHECK: PASS 23/23
tracked files untouched: True
read_text restored: True
stores left: []
```

S-state T2, S-stopped T2 and M-none T2 returned as measured; they are recorded, never claimed.
The committed (44-23) T2's vacuity, measured at planning (`$PROBE/44-24-m-vacuity.txt`, via
`44-24-probe-vacuity.py`): each of its five refused legs refused before the helper still passed,
`VACUOUS ON THE COMMITTED T2: 5/5`; on the new T2 the same five refusals (P1-P5) are killed at the
spy line. No disarm was made on disk.

## Gates and node runs

- HEAD-blob pre-flight after S, `44-24-blob.txt`: `1 passed in 0.82s`; both `git diff --quiet`
  src commands exited 0 before every crash-matrix, RED-green and gate run.
- Crash matrix, `44-24-cm-1.txt`: `687 passed in 269.69s (0:04:29)`.
- S9 node `test_no_test_writes_the_real_consumption_record`, `44-24-s9.txt`: `1 passed in 26.66s`.
- Gate (a) (44-22's command), `44-24-gate-a.txt`: `1333 passed in 599.00s (0:09:58)`.
- `tests/test_demo1b_consumption_record.py`, `44-24-cr.txt`: `25 passed in 42.18s`.
- Purity `test_first_party_origin_outside_repo_is_rejected`, `44-24-purity.txt`: `1 passed in 0.11s`.
- Offline `test_suite_wide_network_capable_imports_are_confined`, `44-24-offline.txt`: `1 passed in 0.44s`.
- `.pytest-temp` dangling links before DEMO-0: `0`.
- DEMO-0 sweep (`tests/test_demo0_*.py`), `44-24-demo0.txt`: `4 failed, 1115 passed in 3542.92s
  (0:59:02)`. No R44-23 timeout occurred; no node was re-run.
- DEMO-0 classification (`44-23-classify.py`), `44-24-demo0-classify.txt`:

```
SUMMARY 4 failed, 1115 passed in 3542.92s (0:59:02)
FAILED ['tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected']
EXPECTED_HIT ['tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected']
UNEXPECTED []
ERRORS []
```

- (c) `git diff --quiet -- pyproject.toml contracts .gitignore schemas` `EXIT=0`;
  `git diff --name-only P HEAD` prints exactly `src/hayes_verify/run_service_entry.py`,
  `tests/suite_estimates.json`, `tests/test_run_service_crash_matrix.py`.
- (d) Clean checkout `44-20-clean-checkout.py --final`, `44-24-clean.txt`:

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

- (e) Shard projection `44-24-shard-ceiling.py`, `44-24-shard.txt`:

```
anchor: 424281070e shard-6 measured 1957.07 crash-matrix estimate then 33.63 runs 269.69 max 269.69 projected 2193.13
suite_shards.json shard-6 2923.06 predates the crash matrix and is not used
SHARD CEILING: PASS
```

- (f) `git show HEAD:tests/suite_estimates.json` holds `"summary_line": "687 passed in 269.69s"`,
  equal to `44-24-cm-1.txt`'s; `test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line`
  passed inside gate (a).
- Porcelain: 268 at start; 269 between Task 1 and commit T (270 for the moment between the
  estimate refresh and commit T); 268 after commit T and after the gates. Venv interpreter
  processes: 0 before every launch.

The full suite was not run by this plan. R44-88's pre-flight, the review round, the governed full
suite, gsd-secure-phase (which also handles R44-115) and re-verification are orchestrator steps
after this plan (R44-110 Scope).

## Deviations from Plan

None: every edit is the measured bytes, and every pre-registered figure was met (RED pre 4/4;
crash matrix 687; RED green 31/31, FIRED 23/23, helper source pinned; gate (a) 1333; consumption
record 25; line-length 8; purity, S9, offline and HEAD-blob 1 each; DEMO-0 `4 failed, 1115
passed`, `UNEXPECTED []`, `ERRORS []`; numstats `19 15`, `278 8`, `2 2`).

Executor notes (not deviations):
- Gate (a) ran in 599.00 s, one second under the 600-900 s runtime estimate (not a gate).
- The S9 node, line-length runs and HEAD-blob node were also run in the background as a
  precaution; each was one process at a time.

## Known Stubs

None.

## Self-Check: PASSED

S, T and P exist in `git rev-list HEAD`; entry, crash matrix and estimates hold the sha256
recorded above; every scratch output cited exists in the session scratchpad.
