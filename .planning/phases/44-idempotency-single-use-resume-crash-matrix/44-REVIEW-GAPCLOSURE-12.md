---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-31T00:00:00Z
depth: deep
scope: gap plan 44-24 (commits 8ed9cb4988, d7b61303c6; diff 2b7ed513b0..d7b61303c6)
finding_id_prefix: UR44-
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/run_service_entry.py
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 0
  info: 7
  total: 7
status: issues_found
---

# Phase 44: Code Review Report, gap closure 12 (plan 44-24)

**Reviewed:** 2026-10-31
**Depth:** deep
**Files Reviewed:** 3
**Status:** issues_found (Info only)

## Summary

I reviewed commit S `8ed9cb4988` (entry, `19 15`) and commit T `d7b61303c6` (crash matrix `278 8`,
estimates `2 2`) against `44-24-PLAN.md`, `44-24-SUMMARY.md`, rulings R44-106..R44-119 and
`44-REVIEW-GAPCLOSURE-11.md`. I traced the helper through `_on_disk_state`, `recovery.RULES` (R5),
`_sealed_consistent`, `terminal.seal_problems`, `terminal_record_for`, `_cause_ok`,
`STATE_OF_CODE` and `CAUSED_CODES`, and every writer of a RAISED record (`_run_opened`'s R43-04
handler is the only one; `run` and `_existing_run` have no `except Exception` that seals). I did
not run pytest.

**Confirmed mechanically (git and in-memory probes; no repository file written):**
- Blob sha256 and line counts match the SUMMARY at P, S and T: entry `033f8ea8…` (1654) ->
  `5e3293d3…` (1658); crash matrix `7d30fb26…` (9347) -> `76ea135b…` (9617); estimates ->
  `33aeeeb4…`. Entry is unchanged by T. `git diff --name-only 2b7ed513b0 HEAD` lists only the
  three files plus the SUMMARY.
- `-U0` hunks equal the SUMMARY's lists: five entry hunks and thirteen crash-matrix hunks. Removed
  lines are exactly S1 765-766, S2 796-804, S3 816, S4 957, S5 1120-1121, and C1 5051, C2 5755,
  C3 7246, C4 8573, C5 8574, C6 9239, C7 9245, C8 9257. Each is inside R44-110/111/112/116/117.
  The estimates edit is R44-119's `2 2`. No added line is over 100 columns.
- Scratch evidence the SUMMARY cites exists and says what it claims: `44-24-cm-1.txt`
  (`687 passed`), `44-24-red-green.txt` (`RED VERDICT: PASS 31/31`, `FIRED CHECK: PASS 23/23`,
  `HELPER SOURCE PINNED: True`), `44-24-red-pre.txt` (`4/4`), `44-24-m-vacuity.txt`
  (`VACUOUS ON THE COMMITTED T2: 5/5`), `44-24-gate-a.txt` (`1333 passed`), `44-24-s9.txt`
  (`1 passed`), `44-24-shard.txt` (`SHARD CEILING: PASS`). The four script sha256s match.

**Fail-open analysis of the widened helper.** In-memory probe `44-24-rev-probe.py`. Each record
was built with `terminal_record_for` over the clean manifest, with the final event appended and
the package left out:

```
RAISED ok (FAILED, null cause, stopped_at EVALUATING)  sealed_consistent(no pkg)=True
RAISED cause X                  terminal_record_for refuses: cause_code does not pair with reason_code
  raw-crafted                   sealed_consistent(no pkg)=False
BLOCKED RAISED                  terminal_record_for refuses: reason_code does not map to BLOCKED
  raw-crafted                   sealed_consistent(no pkg)=False
RAISED stopped_at ACQUIRING at an EVALUATING log  sealed_consistent(no pkg)=False
RAISED package_sha256 set       sealed_consistent(no pkg)=False
PACKAGE_PUBLISH_REFUSED (cause STORE_RECORD_EXISTS)   sealed_consistent(no pkg)=True
BOUND_FILES_CHANGED_DURING_RUN (null cause)           sealed_consistent(no pkg)=True
```

So the helper still finishes only these shapes:
- a FAILED record whose reason is INTERRUPTED or RAISED, with a null cause and a null package
  digest;
- `stopped_at` EVALUATING, at an EVALUATING log;
- ledger this run or absent;
- bound to this run's manifest;
- beside any stored package.

The only null-cause FAILED reasons in `STATE_OF_CODE`/`CAUSED_CODES` are INTERRUPTED, RAISED and
BOUND_FILES_CHANGED_DURING_RUN, and T2's refused leg holds the third. A mutant that adds a caused
reason to the set is still refused by the `cause_code is None` check.

The only legitimate writer of a RAISED record beside a package is the R43-04 handler after
`publish_package`, which is the residue R44-110 targets. That handler cannot overwrite a SEALED
record that is already durable, because `publish_terminal_record` refuses `STORE_RECORD_EXISTS`
and FINISH_SEAL then finishes SEALED through `_finishable`. The VERIFY arm has no R43-04 handler,
so no RAISED record comes from a verified rebuild.

FAILED, exit 31, is the outcome the same R43-04 seal gives when nothing interrupts it. D44-14
fixes the outcome by the durable record, and the duplicate is exit 33, as R44-110's selected
option states. I found no shape that yields SEALED, BLOCKED, a foreign-manifest record or
another run's ledger. **No Critical, no Warning.**

**T5 (the new fault).**
- `_r44_110_sealed_seal_raising` is a closure over a per-call list. It fires only on the first
  `terminal_state == SEALED` call and is bound through the `monkeypatch` fixture and undone
  before the next invocation. No module-level state is written, so it cannot leak.
- `_run_opened`'s only SEALED `_seal` call is after `publish_package`. That `_sealed_record_for`
  is not `_seal`, and `log == R44_110_PUBLISHES[:index]` proves `package.json` was published
  before the fault. The R43-04 handler, its real `_seal(FAILED)`, the store, the crash and
  FINISH_SEAL are all the real code.
- The planted KeyError is raised before the real SEALED `_seal` is entered. That is
  outcome-equivalent to an exception inside it before the terminal publish, because `read_run`
  and `terminal_record_for` write nothing.

**T6 (exec of copied source).**
- The copy is read from `entry.__file__` at test time, so it cannot drift from the shipped bytes.
  `read_text` normalises CRLF.
- Each removal asserts `count == 1`, so a reformat or a removed check fails loudly. It cannot pass
  vacuously (but see UR44-05).
- The "without both" positive leg proves the residue reaches the helper. The "bound" leg asks
  the live binding.

**T2 spy.**
- `patch.setattr(entry, …)` rewrites the module dict, which `globals()[…]` reads at call time.
- `consulted == [False]` and `consulted == [True]` require exactly one call, so a refusal before
  the helper fails the leg. `44-24-red-green.txt` P1-P5 confirm this.
- There is no `with … as monkeypatch` and no binding of the name `monkeypatch`. The fresh
  `pytest.MonkeyPatch()` is bound to `patch`. Rule (u) of
  `test_no_test_writes_the_real_consumption_record` bans only the names `monkeypatch`,
  `_state_of` and `_tree_state`.
- Rule (l) (exec/compile) applies only to sources that know `demo1b_run`. The crash matrix has 0
  occurrences, so T6's `exec(compile(...))` is outside it, and `# noqa: S102` follows the existing
  convention (for example `tests/test_demo3_debt_closure_allowlist.py:353`).

**SUMMARY accuracy.**
- The R44-113 correction is accurate: SR44-01's measurement and the probe-helper-r1 rows for
  ACQ/CONS show `consistent(no pkg)=True` and `M-joint=True`.
- The authority list names orchestrator selections and developer rulings correctly.
- Commits, numstats, hunks, sha256s and gate figures match git and the scratch files.
- The reachability limit is stated honestly.

## Narrative Findings (AI reviewer)

## Info

### UR44-01: The `_existing_run` docstring now overstates what the stray-package finish accepts

**File:** `src/hayes_verify/run_service_entry.py:960-961` (S4, R44-117)

**Issue:** The docstring says FINISH_SEAL finishes "when `_finishable_beside_stray_package` holds
for a FAILED record beside a package (R44-110)". Someone reading only that docstring would expect
any FAILED record beside a package to be finished. That includes FIXTURE_ASSEMBLY_REFUSED,
PACKAGE_PUBLISH_REFUSED and BOUND_FILES_CHANGED_DURING_RUN, all of which are refused, exit 33
(T2's BOUND_FILES leg pins one of them). It also cites only R44-110 and drops R44-106, which
introduced the helper. Behaviour is unaffected.

**Fix:** The next time src text is permitted, change it to: "holds for a FAILED interrupted or
RAISED record beside a package (R44-106, R44-110)". Until then, note it in the 44-24 review
disposition.

### UR44-02: The helper docstring's "byte for byte" sentence is false for two shapes the same docstring says it accepts

**File:** `src/hayes_verify/run_service_entry.py:802-806`

**Issue:** The docstring correctly says the helper cannot tell the VERIFY arm's record from the R11
record, and that "any bytes at `package.json`, from any origin, pass". It then says "The finished
run is byte for byte the one the same seal leaves when nothing interrupts it." That is not true
for two shapes:
- An R11 SEAL_FAILED_INTERRUPTED record that later gains a stray package. R11's uncrashed seal
  leaves no package.
- A RAISED record sealed *before* the publish (an uncoded error in `_acquire_document`, also
  `stopped_at` EVALUATING with a null cause) that later gains a stray package.

In both, the finished store has a `package.json` the uncrashed run never had. The sentence is
true only for the two residues 44-23 and 44-24 target: the VERIFY arm (rows 84-85) and the
post-publish R43-04 seal (T5).

**Fix:** Next src-text permission: "For the VERIFY arm's record and the R43-04 record sealed after
the package publish, the finished run is byte for byte …".

### UR44-03: A sibling residue is still refused and is not recorded as accepted: FAILED SVC_PACKAGE_PUBLISH_REFUSED beside a pre-existing package

**File:** `src/hayes_verify/run_service_entry.py:1305-1314` (publish refusal seal),
`:816-825` (helper reason/cause checks)

**Issue:** `publish_package` refuses `STORE_RECORD_EXISTS` exactly when `package.json` already
exists (`run_service_store.py:403-405`). `_run_opened` then seals FAILED PACKAGE_PUBLISH_REFUSED,
cause STORE_RECORD_EXISTS, beside that package. A crash between this record and its final event
leaves a consumed run whose record is seal-consistent without the package (probe: `True`), yet
both `_finishable` (presence mismatch) and the helper (reason and cause) refuse it. The result is
STORE_LOG_NOT_INTACT, exit 33, on every invocation: the SC5 class R44-106 and R44-110 closed for
the other two reasons.

Reaching it needs a `package.json` that the run did not write. That means a foreign writer or a
tampered store: RESUME needs `package_present` False (R8), and the VERIFY arm never publishes. So
the refusal is fail-closed and defensible. The 44-24 trust-boundary row says "every other
unfinishable shape is still refused", but no row of the threat register names this shape as
accepted.

**Fix:** No code change. Have the next gsd-secure-phase add an `accept` row: tamper-only
reachability, refusal is fail-closed, cite this finding. Optionally pin it with a refused T2 leg
`("EVALUATING", "this", "SVC_PACKAGE_PUBLISH_REFUSED", "EVALUATING", False)` (cause needed in
`_residue`) in a later additive edit.

### UR44-04: The RAISED shape has narrower test coverage than INTERRUPTED; T2's docstring says "only the shapes below"

**File:** `tests/test_run_service_crash_matrix.py:9239`, `:9256-9267`, `:9506-9512`

**Issue:**
- The RAISED reason is exercised only with ledger "this", a log at EVALUATING and the golden
  package (the T2 finished leg, and T5).
- The helper also finishes a RAISED record with **ledger absent**. R43-04 never writes that shape,
  because it fires only after `publish_consumption` and CONSUMED. The acceptance is inherited by
  ruling ("all its other checks unchanged"), but no test drives it.
- T6 pins the last_state/`stopped_at` pair only for INTERRUPTED. R43-04 can legitimately seal
  RAISED with `stopped_at` ACQUIRING: a non-store exception escaping the EVALUATING append. That
  record at an ACQUIRING log beside a package is refused only by that pair, and no leg covers it.
- T2's docstring ("finishes only the shapes below") reads as exhaustive, but the helper also
  finishes RAISED with ledger absent, and any package bytes.

None of this is a defect today; the probe shows the helper behaves as described.

**Fix:** In a later additive edit:
- add a T2 finished leg `("EVALUATING", None, "SVC_RUN_RAISED_UNEXPECTEDLY", "EVALUATING", False)`;
- add RAISED rows to T6's residue loop.

Or record that ledger-absent RAISED is accepted under R44-110.

### UR44-05: T6 is whitespace-coupled to the helper's current layout

**File:** `tests/test_run_service_crash_matrix.py:9405-9408` (`R44_113_LAST_STATE_CHECK`,
`R44_113_STOPPED_AT_CHECK`), `:9532-9534`

**Issue:** The two removal strings embed the exact newline, eight-space indent and `or `/`and `
placement. Any of these makes `assert source.count(check) == 1` fail:
- a `ruff format` rewrap;
- reordering the guard's disjuncts;
- an equivalent rewrite such as `lifecycle.EVALUATING != decision["last_state"]`.

The failure is loud (fail-closed, never vacuous). But in this repository, repairing it is a
non-additive test edit that needs a ruling.

**Fix:** Optional, at the next permitted test edit. Locate the two checks by AST: the
`ast.Compare` whose unparse is `decision['last_state'] != lifecycle.EVALUATING` and the one for
`record.get('stopped_at') == lifecycle.EVALUATING`. Drop them with an `ast.NodeTransformer`,
keeping the exactly-once assertion on the AST match.

### UR44-06: The 44-23 block header still says "docstrings above" say SC5 is not met

**File:** `tests/test_run_service_crash_matrix.py:9158-9160`

**Issue:** "Comments and docstrings above that say SC5 is not met for rows 84-85 record R44-56 as
it stood before 44-23". After C1-C5, no docstring says this any more. Only section comments do:
:4781, :5088, :5217, :6936, :8290, :8753, :8993, :9129. The sentence is harmless, but it is now
inaccurate.

**Fix:** Include `:9158` in any future text ruling ("Comments above that say …").

### UR44-07: Tracking items carried to the next gsd-secure-phase

**File:** `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md`,
`44-23-PLAN.md:571` (T-44-122), `44-24-PLAN.md:541,547,548,552`

**Issue:**
- `grep -c test_sc5_is_not_met_for_rows_84_and_85_under_r44_56 44-SECURITY.md` prints `6`, so
  SR44-07 is still open. R44-115 defers it to the next secure-phase.
- T-44-122's false "`_sealed_consistent` also refuses ACQUIRING" text survives in the committed
  44-23 PLAN, which R44-113 intentionally left unedited. A secure-phase that imports 44-23's rows
  verbatim would carry it into 44-SECURITY.md.
- Rows T-44-134, T-44-54g, T-44-74e and T-44-89e name only `$PROBE` scripts as their enforcing
  check. Those scripts live in the session temp scratchpad, not the tree, so they cannot be re-run
  once that directory is cleared.

**Fix:** In the next gsd-secure-phase:
- re-point the six SR44-07 rows (the command above must print `0`);
- import T-44-122 with T-44-131's correction ("jointly load-bearing; `_sealed_consistent` does not
  refuse ACQUIRING/CONSUMED"), not its 44-23 text;
- for the `$PROBE`-only rows, cite the committed outputs or name an in-tree check.

## Status of 44-REVIEW-GAPCLOSURE-11 findings

| ID | Status | Evidence |
|----|--------|----------|
| SR44-01 | Closed | T6 `test_last_state_and_stopped_at_are_a_jointly_load_bearing_pair_under_r44_113`; SUMMARY § The correction; the 44-23 files are not edited, by R44-113. Carry-forward of T-44-122 noted in UR44-07 |
| SR44-02 | Closed | `run_service_entry.py:819-820` reason set widened; T2 RAISED leg finished; T5 end to end; M-no-raised killed (T2, T5) |
| SR44-03 | Closed | `_SpiedResume` with `consulted == [True]` or `[False]` on every leg; P1-P5 killed in `44-24-red-green.txt`; 5/5 vacuous on the committed 44-23 T2 |
| SR44-04 | Closed | Helper docstring reworded (`:796-807`): R11 indistinguishability and "any bytes … pass". A residual inaccuracy is UR44-02 |
| SR44-05 | Closed | `_sealed_consistent` docstring names three callers (`:765-766`) |
| SR44-06 | Closed (by R44-112) | Dead constant and branch kept; T7 `test_the_r44_56_exemption_branch_stays_unused_under_r44_112` pins it as unreachable |
| SR44-07 | Open (deferred by R44-115) | 6 citations remain in 44-SECURITY.md; next gsd-secure-phase |
| SR44-08 | Closed | C1-C5 reworded (:5051, :5755, :7246, :8573-8574). A residual stale header is UR44-06 |

---

_Reviewed: 2026-10-31_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
