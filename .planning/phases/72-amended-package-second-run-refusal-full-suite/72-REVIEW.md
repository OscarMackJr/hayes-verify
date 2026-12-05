---
phase: 72-amended-package-second-run-refusal-full-suite
reviewed: 2026-12-05T18:03:48Z
depth: deep
files_reviewed: 19
files_reviewed_list:
  - src/hayes_verify/run_service_store.py
  - src/hayes_verify/run_service_entry.py
  - src/hayes_verify/riskmvp_fetch.py
  - docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md
  - docs/v67_run_package/RUN_AUTHORIZATION_DRAFT.json
  - docs/v67_run_package/RUN_PACKAGE.md
  - docs/v67_run_package/RUN_REQUEST_DRAFT.json
  - docs/v67_run_package/WALKTHROUGH.md
  - tests/suite_shards.json
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_ems_v2_output_regen.py
  - tests/test_riskmvp_fetch.py
  - tests/test_run_service_applicability_pin.py
  - tests/test_run_service_store_gates.py
  - tests/test_v61_closing_packet.py
  - tests/test_v66_gate_records.py
  - tests/test_v67_consumption_record.py
  - tests/test_v67_repin.py
  - tests/test_v67_run_package.py
findings:
  critical: 2
  warning: 4
  info: 8
  total: 14
status: issues_found
---

# Phase 72: Code Review Report

**Reviewed:** 2026-12-05T18:03:48Z
**Depth:** deep
**Files Reviewed:** 19
**Status:** issues_found

Scope: `git diff 262a85abba..81e7f23f34 -- <file>` for exactly the 19 files above. No git-log
fallback was used. All line numbers are at `81e7f23f34`. Intent was checked against 72-CONTEXT.md
(D72-01..12), 72-PLAN-RULINGS.md (R72-01..10, R72-06a, R72-E1), 72-RREC-MEASURE.md and the 72-0N
SUMMARY files.

## Summary

Most of what was checked holds:
- The v6.7 record's exclusive publish (mkstemp, write loop, fsync, `os.link`, the same bytes are
  idempotent, different bytes are `STORE_RECORD_EXISTS`, and the temporary file is always removed).
- The close-marker-then-record order, in both the run service and the fetch.
- The R72-E1 write condition (`run_service_entry.py:1695`).
- The fetch refusal placement: after the arguments, before `--out` and before any request.
- The shared overlap guard in `main`, `run` and `replay`.
- The drafts. I confirmed byte for byte that both drafts are the v6.6 drafts with only
  `RSA-V66-…` → `RSA-V67-…` changed.
- Each new in-memory leg in `test_v67_consumption_record.py`, `test_riskmvp_fetch.py`,
  `test_v67_run_package.py`, `test_v61_closing_packet.py`, `test_v66_gate_records.py` and
  `test_ems_v2_output_regen.py` disarms the clause it names and is not vacuous.

Two fail-opens of the RREC-01 / D72-04 refusals were found. Both are proven: one by a probe run
under temporary directories, one by code inspection.
1. **CR72-CR-01.** The "new starts only" exemption also bypasses the close-marker refusal. A v6.7
   run opened before the close but not yet consumed resumes after the close, consumes, writes the
   record and seals. R72-03's question named only the record refusal.
2. **CR72-CR-02.** The run service checks and writes the record under the caller-supplied
   `--repository-root`. The fetch derives its root from its own location. So a second
   repository-root directory that holds the pinned files bypasses the second-run refusal.

Of the remaining items:
- The CR71-WR-05 "fix" is never applied to the real tree.
- Sweep rule (d) is narrow enough that its `main` coverage is vacuous.
- An interrupted pre-consumption v6.7 run that meets a foreign record is left open and can never
  be sealed.
- R72-03's resume side has no test.

On the 72-03 subset-vs-equality question: the subset check (`tracked ⊆ rglob`) does **not**
weaken the sweep. The swept set is the rglob set, a superset of the tracked set, so every tracked
file is still swept, and the 13 untracked Wave 2D files are swept too. Plain equality would only
add a red caused by unrelated untracked work. What remains is an environment dependence, recorded
as IN-07.

## Critical Issues

### CR72-CR-01: The close-marker refusal is skipped for any run whose manifest already exists, so a pre-close, unconsumed v6.7 run consumes after the v6.7 close

**File:** `src/hayes_verify/run_service_entry.py:1933-1935` (refusal placed after `_existing_run`),
`:1527` (RESUME continues into `_run_opened`), `:1695-1698` (record write, no marker check)

**Issue:** `run()` calls `_v67_start_refusal` only after `_existing_run(...)` returns None. Any
stored manifest, including a run that has been opened but not consumed (the RESUME action), is
answered by `_existing_run`, which continues at `:1527` into `_run_opened`. `_run_opened` then
publishes the v6.7 record and the ledger record and acquires, and it never consults the close
marker.

R72-03's question (verbatim) was about the consumption **record** only: "RREC-01 refuses any run
start once the v6.7 consumption record exists … Refuse when the record exists and this run_id has
no stored manifest." D72-04 ("Every start is also refused after the v6.7 close") was not part of
that question. Yet the docstring at `:1899-1902` and `_v67_start_refusal`'s own docstring cite
R72-03 for both refusals. This conflicts with the amendment draft's "expires at the close of
milestone v6.7, used or not" (`CLAUDE_MD_AMENDMENT_DRAFT.md`). By the project's rule, a ruling
covers only what its question named.

**Proof:** scratch probe
`C:\Users\OMack\AppData\Local\Temp\claude\s\108095367919\scratchpad\probe_resume_after_close.py`.
Every root was under `tempfile`, and the real root was never passed. The probe opened a run under
`RSA-V67-RISKMVP-42AA362C`, interrupted it before `_run_opened`, planted
`.planning/v6.7-MILESTONE-AUDIT.md` and then called `run` again. Output:
```
opened, interrupted before the consumption point
record before: False
close marker planted: True
resume envelope: RUN_OPENED SEALED None
record after close: True
```
After the close, the run consumed and wrote the record. In a live run it would acquire. No test
covers this. `test_run_refuses_a_new_start_after_the_v67_close` only plants markers before a run
is opened.

**Fix:** Apply the close-marker check wherever the run consumes, not only for new starts. For
example, at the top of `_run_opened`'s consumption step:
```python
        if store.v67_close_marker_exists(repository_root=repository_root):
            return globals()["_seal"](..., terminal_state=lifecycle.BLOCKED,
                                      reason_code=SVC_AUTHORIZATION_EXPIRED, ...)
        if request["run_authorization_id"] == V67_RUN_AUTHORIZATION_ID:
            store.publish_v67_consumption_record(...)
```
Alternatively, call `store.v67_close_marker_exists` in `run()` before `_existing_run` for every
action that has not yet consumed. Keep duplicate and post-consumption recovery answered, since
that is the part R72-03 protects. Either way, take the scope of the exemption for the close marker
to the developer as its own question, and add a named test plus an in-memory leg for the resume
path.

### CR72-CR-02: The run service's second-run refusal is keyed to the caller-supplied `--repository-root`; any other directory holding the pinned files bypasses it

**File:** `src/hayes_verify/run_service_entry.py:1840-1848`, `:1933`, `:1695-1698`;
`src/hayes_verify/run_service_store.py:918-937`; contrast `src/hayes_verify/riskmvp_fetch.py:154`

**Issue:** `_v67_start_refusal(repository_root)`, `v67_consumption_record_exists` and
`publish_v67_consumption_record` all use the `repository_root` argument, which `main` takes from
`--repository-root` (`:2263`, `:2284`). Nothing else ties that argument to this repository. The
checks that use it are:
- `_read_pinned_bytes` (`:865-870`);
- `_bound_files_pinned` (`:662-676`), which only requires byte copies of the pinned applicability
  file and the five bound files.

The test helper `_case` (`tests/test_run_service_entry.py:279-293`) builds exactly such a root
from copies, which shows how little is needed.

So a second v6.7 run can start under `--repository-root <another checkout or a copied directory>`
together with a fresh `--store-root`. Its effects are:
- it finds no record and no close marker, so it is not refused;
- it writes its own record in that other root;
- its ledger is empty because the store root is new.

D72-01's stated purpose is "a fixed file in the repository … so a fresh store root cannot bypass
it". The fetch follows it: it derives `REPOSITORY_ROOT` from its own location, and its comment at
`riskmvp_fetch.py:151-152` says this is "so a fresh store root cannot bypass the check". The run
service, which is the side that actually consumes, does not. The two entries can therefore
disagree about which `.planning/` holds the record. `RUN_PACKAGE.md` § Consumption record and
`WALKTHROUGH.md` step 6 say the record is written "in this repository". That holds only because
the command template hard-codes `--repository-root C:/temp/standars/hayes-verify`, and the run
service does not enforce it.

**Fix:** Have the refusal check a repository root the caller cannot choose, in addition to the
argument. Derive it once from the module location, as the fetch does, and refuse a new start if a
record or marker exists under either root:
```python
_OWN_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
def _v67_start_refusal(repository_root: Path) -> str | None:
    roots = (repository_root, _OWN_REPOSITORY_ROOT)
    if any(store.v67_close_marker_exists(repository_root=r) for r in roots): ...
    if any(store.v67_consumption_record_exists(repository_root=r) for r in roots): ...
```
For the v6.7 id, also refuse unless `Path(repository_root).resolve() == _OWN_REPOSITORY_ROOT`.
Then the one recorded run can only write the fixed file. Tests would inject the own-root through a
module global, read at call time, under `MonkeyPatch.context()`. Add named tests and in-memory
legs for both clauses, and run the v6.7 sweep. This changes the consumption design, so it needs a
ruling before a fix plan.

## Warnings

### CR72-WR-01: A pre-consumption v6.7 run that meets another run's record is left open forever with a generic `STORE_RECORD_EXISTS` (exit 33), never sealed

**File:** `src/hayes_verify/run_service_entry.py:1695-1698`, `:1733-1736`;
`src/hayes_verify/run_service_store.py:973-976`

**Issue:** If the v6.7 record already holds another run's bytes when `_run_opened` reaches
`:1696`, the publish raises `StoreRefusedError(STORE_RECORD_EXISTS)`. This happens in two cases:
the RESUME of a different v6.7-id run that was opened before the record, or the loser of a
concurrent start. The outer handler at `:1733` turns the refusal into an envelope without sealing.

The run stays at AUTHORIZED. Every later invocation resumes it and hits the same refusal, so it can
never be sealed. This is unlike the ledger-race loser at `:1712-1730`, which seals BLOCKED
`SVC_RESUME_AUTHORIZATION_REFUSED` (R44-06). The reason code is also the generic store code, not
one that names the v6.7 record, so the operator cannot tell it from a store-level collision.

Proof: scratch probe
`C:\Users\OMack\AppData\Local\Temp\claude\s\108095367919\scratchpad\probe_resume_foreign_record.py`,
using temporary roots only:
```
1 RUN_OPENED None STORE_RECORD_EXISTS exit 33
2 RUN_OPENED None STORE_RECORD_EXISTS exit 33
record kept: b'{"other": 1}\n'
```

**Fix:** Catch the v6.7 publish's `STORE_RECORD_EXISTS` separately, before the ledger publish, and
seal BLOCKED with the stored manifest. Use `reason_code=terminal.SVC_RESUME_AUTHORIZATION_REFUSED`
and a cause such as `SVC_CONSUMPTION_RECORD_EXISTS`, mirroring the R44-06 ledger-race branch. Add a
named test for each of the two paths.

### CR72-WR-02: R72-03's resume side is untested; only the duplicate of a SEALED run is shown

**File:** `tests/test_v67_consumption_record.py:487-500`

**Issue:** R72-03's selected option reads "Duplicate/resume answers for the one consumed run still
work, so it can be sealed. A named test covers both sides." The research motivation was "a run
interrupted after its consumption point can never be sealed".

The only test, `test_the_record_refuses_only_new_starts_and_a_duplicate_is_still_answered`,
replays a **sealed** run (RETURN_DUPLICATE). No test interrupts the v6.7 run after its consumption
point and then resumes it with the record present, which is the SEAL_FAILED_INTERRUPTED,
VERIFY_PACKAGE_THEN_SEAL or FINISH_SEAL path. So the property the ruling exists for is unproven.
The ordering leg, the refusal placed after `_existing_run`, is also not disarmed in memory: moving
`_v67_start_refusal` above `_existing_run` would turn only the duplicate test red.

**Fix:** Add `test_an_interrupted_consumed_v67_run_still_seals_after_its_record`. Interrupt after
`store.append_event(... CONSUMED ...)`, for example by raising from `_acquire_document` through a
custom `BaseException` that escapes the tail. Assert that the record exists, then resume and
assert a terminal state. Add a leg that moves the refusal ahead of the probe in memory and shows
the resume is refused.

### CR72-WR-03: The CR71-WR-05 fix is never applied to the real tree; the pre-commit blind spot it was raised for is unchanged

**File:** `tests/test_demo1a_profile_boundaries.py:1141-1206` (`untracked_fallback_bypasses`,
`test_an_untracked_outcome_assigning_module_is_surfaced`), `:1088-1101`

**Issue:** CR71-WR-05 said a new `src/hayes_verify/*.py` that bypasses the fallback stays invisible
until it is committed. It asked for "a separate assertion that every untracked `*.py` in
`_MODULE_DIR` is either absent or not a fallback bypass, so a new bypassing module is red before
its commit."

The Phase 72 function is called only with stubs: a planted name and a stub reporter. Its own
docstring says it "is never asserted over the real worktree". No test calls it with its defaults,
so a real uncommitted bypassing module is still invisible to every test before its commit, which
is exactly the defect. D72-08 said WR-05 is "fixed … with a named test and a load-bearing leg". What
landed is a disclosure plus a proven-on-stubs helper; it does not fix the defect. The 72-05 SUMMARY
records it as an agent pick.

**Fix:** Either assert `untracked_fallback_bypasses()` over the real module directory, restricted
to `src/hayes_verify/` (`git ls-files --others --exclude-standard -- src/hayes_verify`, so the
Wave 2D paths elsewhere are not read), or record WR-05 as carried or closed by a developer ruling,
not as fixed.

### CR72-WR-04: v6.7 sweep rule (d) recognises only the literal name `REPO_ROOT`, and its `main` coverage is vacuous

**File:** `tests/test_v67_consumption_record.py:574-575`, `:672-687`, `:813`

**Issue:** Rule (d) flags a `run`/`main`/`replay`/publish call only when a **keyword**
`repository_root=` is bound to a `Name` or `Attribute` spelled exactly `REPO_ROOT`. It misses
several shapes:
- The real root under any other name. The tree already uses `REPOSITORY_ROOT`
  (`tests/demo3_fixture_run_driver.py:28,73`, `tests/test_aa4_git_object_provider.py`), `_REPO_ROOT`
  (`tests/test_demo0_component_discovery.py`) and `ROOT`.
- `Path(__file__).resolve().parents[1]` inline.
- `**kwargs` dictionaries.
- `entry.main([... "--repository-root", str(REPO_ROOT) ...])`. `main(argv)` takes no
  `repository_root` keyword at all, so including `"main"` in `RUN_CALL_NAMES` can never match a
  real call. The "also" plant `entry.main([], repository_root=x.REPO_ROOT)` (`:813`) is a shape that
  would raise TypeError if executed, so it proves nothing about `main`.

A test that runs the v6.7 id against the real root is the one way a test could write the real
record, and it passes the sweep under any spelling other than `REPO_ROOT`.

**Fix:** For (d), resolve what the root expression refers to rather than its name. Flag any
`repository_root=` keyword, and any `"--repository-root"` string constant in a list passed to
`main`, whose value is not a name bound from `tmp_path` or `_case(...)`. Or flag any module-level
name assigned from `Path(__file__)...parents[...]` that reaches such a call. Add plants for
`REPOSITORY_ROOT=`, an inline `Path(__file__).resolve().parents[1]` and the `main` argv form,
each with a leg.

## Info

### CR72-IN-01: `.upper()` applies Python's full case mapping, so 102 BMP characters expand and give false-positive overlaps

**File:** `src/hayes_verify/run_service_entry.py:1007`; `tests/test_v67_run_package.py:605-606`,
`:638-639`

**Issue:** `str.upper()` is a full (one-to-many) mapping. NTFS's `$UpCase` table is one-to-one.
Measured: `paths_overlap('C:/s/straße', 'C:/s/STRASSE/r')` and `paths_overlap('C:/s/ﬁle',
'C:/s/FILE/r')` are both True, and 102 BMP characters have a multi-character upper form. The
result fails closed (a legitimate pair is refused, exit 35), but the new test docstring's claim that
the rows "fold as NTFS does" is not established. `'\u212a'` vs `'k'` is now False, which matches
NTFS.

**Fix:** Fold per character with a one-to-one mapping: `"".join(c.upper() if len(c.upper()) == 1
else c for c in name)`. Add a `ß`/`SS` row expected False, and reword the docstring.

### CR72-IN-02: The `_remove_temporary` allowlist is enforced only when there are two or more call sites

**File:** `tests/test_run_service_store_gates.py:1010-1014`

**Issue:** With exactly one `_remove_temporary` call, the caller's name is never checked against
`REMOVE_TEMPORARY_CALLERS`. So a lone call inside `publish_other` is admitted. The test
`test_the_remove_temporary_allowlist_admits_only_the_two_named_callers` plants a stray only as a
second caller.

**Fix:** Check every caller name against the allowlist regardless of count, and add a single-stray
plant.

### CR72-IN-03: `replay` answers an overlap with `REPLAY_RECORDS_UNREADABLE`

**File:** `src/hayes_verify/run_service_entry.py:2072-2073`

**Issue:** The overlap refusal reuses the code for unreadable records, so a caller cannot tell an
overlap from a corrupt store. The test docstring's "reads nothing past the guard"
(`tests/test_v67_run_package.py:736-737`) is not checked by any read spy. The leg is still
non-vacuous, because disarmed it answers `REPLAY_CORPUS_MISMATCH`.

**Fix:** Add a distinct replay finding code, for example `REPLAY_ROOTS_OVERLAP`, if the pinned
replay tests allow it. Otherwise document the reuse in `REPLAY_FINDING_CODES`.

### CR72-IN-04: The fetch's close-marker clause has no per-clause in-memory leg

**File:** `tests/test_riskmvp_fetch.py` (the `test_the_fetch_consumption_refusal_is_load_bearing`
leg disarms all of `_consumption_problem`)

**Issue:** SC2 asks for a leg showing that "each refusal clause matters". On the fetch side only the
whole function is disarmed. The close-marker clause is covered by behaviour tests, not by a leg.
The dangling-symlink branch (`or marker.is_symlink()`) is untested on the fetch side.

**Fix:** Add a leg that disarms only the marker loop, for example by patching
`V67_CLOSE_MARKER_PATHS` to `()` in memory, and add a dangling-link case.

### CR72-IN-05: The fetch's derived root is not checked to be a repository

**File:** `src/hayes_verify/riskmvp_fetch.py:154-161`, `:699-711`

**Issue:** `Path(__file__).resolve().parents[2]` is correct for the editable install (measured:
`C:\temp\standars\hayes-verify`). If the module is ever loaded from a non-editable install, the
derived root is `.venv/Lib`. There no record or marker can exist, and the guard silently passes.
`test_the_fetch_and_the_run_service_name_the_same_record_and_markers` pins this only in the test
environment.

**Fix:** Refuse, with a distinct code, when `REPOSITORY_ROOT / ".planning"` is not a directory.

### CR72-IN-06: "before any target read" in the package is broader than the code

**File:** `docs/v67_run_package/RUN_PACKAGE.md` § Consumption record; `WALKTHROUGH.md` step 6;
`src/hayes_verify/run_service_entry.py:1940-1951`

**Issue:** Before the consumption point, `run()` hashes the retained set, which is fetched target
material, and checks its acceptance (`retained.retained_set_sha256`, `_retained_acceptance_problem`).
The record is written before **acquisition**, which matches D72-02's D44-02 point, but not before
"any target read".

**Fix:** Say "before acquisition" or "before the target material is evaluated", and update the
pinned `RECORD_WRITE_STATEMENT` in `tests/test_v67_run_package.py` with it.

### CR72-IN-07: The v6.7 sweep reads untracked test files, so its result depends on unrelated work

**File:** `tests/test_v67_consumption_record.py:728-756`

**Issue:** The 72-03 subset check does not weaken coverage (see Summary). However, the swept set is
the rglob set, so the 13 untracked Wave 2D test files are parsed and decoded as UTF-8. A
non-UTF-8 untracked file makes `read_text` raise `UnicodeDecodeError` (an error, not rule (e)).
Rule hits in unrelated untracked work turn this test red on this machine only.

**Fix:** Decode with `errors="strict"` inside a try, and report failures as rule (e). Name the
untracked names in the failure message so a red can be told apart from tracked violations.

### CR72-IN-08: The new draft byte comparisons read the v6.7 drafts from the working tree but the v6.6 drafts from HEAD

**File:** `tests/test_v67_run_package.py:979-983`, `test_the_v67_request_draft_is_proven_against_head`,
`test_the_v67_authorization_draft_validates_under_the_derived_schema_only`

**Issue:** `_draft_bytes` reads `PACKAGE_DIR / name` from disk and compares it byte for byte with
the HEAD blob of the v6.6 draft after replacement. The check is line-ending sensitive (CRLF under
autocrlf) and does not prove the **committed** draft, despite the "proven against HEAD" name. The
CONTEXT pattern says "Gate and package tests read committed blobs".

**Fix:** Read the v6.7 drafts through `packet46.blob_at(REPO_ROOT, "HEAD", ...)`, as `_v66_text`
does.

---

_Reviewed: 2026-12-05T18:03:48Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
