---
phase: 48-entry-seal-path
reviewed: 2026-11-04T00:00:00Z
depth: deep
files_reviewed: 12
files_reviewed_list:
  - src/hayes_verify/run_service_entry.py
  - tests/test_run_service_crash_matrix.py
  - tests/test_run_service_entry.py
  - tests/test_run_service_entry_gates.py
  - tests/test_run_service_ledger.py
  - tests/test_run_service_command.py
  - tests/test_run_service_resume.py
  - tests/test_run_service_single_use.py
  - tests/test_run_service_retained_seal.py
  - tests/test_run_service_duplicate.py
  - tests/test_run_service_retained_recovery.py
  - tests/test_run_service_retained_gaps.py
findings:
  critical: 1
  warning: 4
  info: 5
  total: 10
status: issues_found
---

# Phase 48: Code Review Report

**Reviewed:** 2026-11-04
**Depth:** deep
**Files Reviewed:** 12
**Status:** issues_found
**Diff range:** `139ff5d1c3..d15e3f2bac`, scoped to the 12 files above only (no git-log fallback scoping)

## Summary

I reviewed the Phase 48 seal-path change against D48-01..08 (`48-CONTEXT.md`), R48-01..06
(`48-RULINGS-PLAN.md`), R48-07..10 (`48-RULINGS-EXECUTE.md`) and `48-SEAL-PATH-RECORD.md`. I read
all of `src/hayes_verify/run_service_entry.py` and traced the helpers it calls in
`run_service_retained.py`, `run_service_store.py` and `demo3_fixture_run.py`. I do not
re-argue any ruled choice. The review asks whether the code does what the rulings say, and
whether it fails open anywhere.

Most of the change holds up. Design B's `else:` placement keeps every coded `_run_opened` seal
out of the broad handler's try body, and the AST rule plus its in-memory leg pin that. `main`'s
guard wraps exactly the `run()` call, and the store wraps its own `OSError`s, so `main` prints one
envelope. The D48-06 union uses `type(...) is frozenset`, and so does the store's check, so a
frozenset subclass cannot bypass it. D48-01/D48-02 move the binding check before publish, with
`_seal`'s backstop left as R48-03's accepted race.

There is one Critical, and I reproduced it. D48-05/R48-01 requires a VERIFY input that does not
bind to the manifest to refuse and leave the run open. One such input still gets through: a
retained set supplied for a fixture-only run (null binding). That run is sealed FAILED beside its
valid package and can never be recovered. The other findings are a stale docstring count, a
docstring claim this defect makes false, a load-bearing test that no longer proves its rule, and
a D48-07 read gate that is coarser than its stated contract.

No pytest was run (per instructions; the D48-08 gate ran 1487 passed). One read-only
reproduction script was run with `./.venv/Scripts/python.exe` against scratchpad temp
directories:
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\02361898-e7cb-437b-94c7-ead4400d481c\scratchpad\review48-repro1.py`.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR48-01: VERIFY over a retained set given for a fixture-only run burns the run FAILED beside its valid package

**File:** `src/hayes_verify/run_service_entry.py:1163-1167` (with `:535-537`, `:1208`, `:384-392`)

**Issue:** `_verify_inputs_refusal` delegates the retained-set check to `_retained_target_problem`,
which returns `None` at `:535-537` whenever the manifest's `retained_set_sha256` is null. It does
not look at whether a set was supplied. So a fixture-only run that stopped with a durable package
passes the pre-check even when the caller supplies `--retained-set`. `_verified_rebuild` then
calls `_rebuild_document` with `_stage_two_keywords(manifest, set)` (`:1208`, which gives
`retained_set_sha256=None`). `_stage_two_arguments` verifies the set and compares its digest with
`None` (`:388`), which always raises `RetainedSetRefusedError`. `_verified_rebuild` returns
`None`, and `:1486` seals FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`.

This contradicts:
- D48-05 ("a retained set that does not match" is an unbound input that refuses, run stays open);
- R48-01 ("35 for ... a retained-set mismatch");
- the module docstring `:58-60` and `_verify_inputs_refusal`'s own docstring `:1149-1151`;
- D44-14's last clause, "no run ends FAILED beside a valid package".

This repository already classes a set given for a null binding as a mismatch (CR45R2-W3,
`_replay_retained_matches` `:474-476`). The command path has the same hole: `main` forwards
`--retained-set` to `run()`, and `run()` calls `_existing_run` before any retained acceptance
check (`:1735-1753`).

**Reproduced** (`review48-repro1.py`, real code, no stand-ins):
1. Make a VERIFY residue: the golden package at `0006-EVALUATING.json`, with this run's ledger
   record.
2. Run the next invocation with `retained_set_directory=<a valid Phase 30 synthetic set>`.

Observed:
- `_verify_inputs_refusal` returned `None`;
- the envelope was FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`, exit 31;
- `0007-FAILED.json` was written beside the byte-identical golden package;
- a further invocation with the bound inputs answered `RUN_EXISTS` / `STORE_LOG_NOT_INTACT`,
  exit 33.

The run is permanently unrecoverable even though its package was valid. One wrong flag on a
consumed run destroys it, which is exactly the WR44-03 class HSEAL-04 was meant to close. No
test covers it: the VERIFY tests cover a set omitted (F7), another set, and a mismatched target
(F8), all on retained runs. None covers a set given to a fixture-only run.

This also makes two statements in `48-SEAL-PATH-RECORD.md` false at HEAD:
- "On this reading the text and the code agree";
- its "No second package ... no run ends FAILED beside a valid package" clause mapping.

**Fix:** No new code is needed. Refuse with the existing 35, which R48-01 already assigns to "a
retained-set mismatch". In `_verify_inputs_refusal`, before the `_retained_target_problem` call:
```python
    if manifest.get("retained_set_sha256") is None and retained_set_directory is not None:
        # CR45R2-W3: a set given for a null binding does not bind to the manifest.
        return terminal.SVC_FIXTURE_MANIFEST_UNREADABLE
```
Then:
- Add a named test, `test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open`,
  modelled on `test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open`.
  It should assert exit 35, nothing written, `_rebuild_document` count 0, and a SEALED seal on
  the next invocation without the set.
- Update the `_verify_inputs_refusal` docstring list, and the D44-14 agreement section of the
  seal-path record.

This classifies "set given for a null binding" as a mismatch. That follows the CR45R2-W3
precedent, but it is the developer's call to confirm under Q8 before the fix is dispatched.

## Warnings

### WR48-01: `_run_opened` docstring says an uncoded error is caught in "three places only"; there are four

**File:** `src/hayes_verify/run_service_entry.py:1518-1519`

**Issue:** R48-10 added a fourth `except Exception` handler, the R48-09 fall-through in
`_existing_run` at `:1464`. `tests/test_run_service_entry_gates.py:596` and
`tests/test_run_service_ledger.py:635` both pin 4. The docstring still lists three places:
- this tail;
- `_verified_rebuild`;
- `main`'s guard.

The module docstring's R43-04 bullet (`:106-110`) also does not mention that `_existing_run`
swallows an uncoded pre-check error. Someone auditing "where can an uncoded error be swallowed"
from the docstring would miss the one handler that can turn an unbound input into a FAILED seal
(see IN48-01).

**Fix:** Change the sentence to "four places only: this tail's pre-seal body (R43-04),
`_verified_rebuild` (R44-27, R44-43), `_existing_run`'s VERIFY input pre-check, whose uncoded
error is no refusal (R48-09, R48-10), and `main`'s guard (D48-03)". Add one matching clause to
the R43-04 bullet.

### WR48-02: `_verified_rebuild` and `_verify_inputs_refusal` docstrings make claims the code does not meet

**File:** `src/hayes_verify/run_service_entry.py:1193-1195`, `:1154`

**Issue:**
- `_verified_rebuild` says: "`_existing_run` first checks that the supplied inputs bind to the
  manifest ..., so a None here means a manifest-bound rebuild differs." That is false in three
  cases:
  1. after an R48-09 fall-through, where no input check ran at all;
  2. for the null-binding-plus-set case in CR48-01;
  3. for unbound applicability records (R48-01 keeps those in the FAILED class, but they are
     not "manifest-bound").
- `_verify_inputs_refusal` says "the helpers it calls do not raise". The R48-09 handler at
  `:1464` exists because they can, at least through rebinding. And
  `retained.verify_retained_set` can raise `IndexError`/`RecursionError`, which neither
  `_READ_ERRORS` tuple lists.

These docstrings are what the seal-path record's D44-14 agreement reading relies on.

**Fix:** In `_verified_rebuild`, reword to "a None here means the rebuild from the supplied
inputs differs or raised; the pre-check refuses only the unbound causes it names". In
`_verify_inputs_refusal`, reword to "the helpers it calls are not expected to raise; an uncoded
error is answered by the caller as no refusal (R48-09)".

### WR48-03: `test_the_rebuild_target_recheck_is_load_bearing` no longer proves the rebuild re-check is load-bearing

**File:** `tests/test_run_service_retained_gaps.py:444-495`; the rule is at
`src/hayes_verify/run_service_entry.py:1199-1203`

**Issue:** After F8, the armed and restored legs are refused by the new pre-check
`_verify_inputs_refusal` (exit 35, `:1163-1167`), never by `_verified_rebuild`'s retained
re-check. The disarmed leg rebinds the shared `entry._retained_target_problem`, which turns off
both checks at once.

If `:1199-1203` were deleted, the test would stay green: armed still gives 35 from the
pre-check, and disarmed still gives SEALED. The only other disarm of the pre-check is
`tests/test_run_service_resume.py:611`, and it is fixture-only, where `_retained_target_problem`
returns `None` regardless. So no in-scope test fires the backstop that `_verified_rebuild`'s
docstring says "stays as the backstop".

For this mismatched-target case, nothing downstream catches the difference:
`_stage_two_arguments` does not compare the target, and `_expected_package_corpus` matches. The
re-check is the only guard, and it is now unpinned. The assertion changes were authorized
(R48-02 F8). The test's name and docstring now overstate what it proves.

**Fix:** Add a leg that rebinds only `_verify_inputs_refusal` to `lambda *_a, **_k: None`,
leaving `_retained_target_problem` armed, and expect FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`
from the re-check. Keep the both-disarmed leg expecting SEALED. If the existing legs are kept,
rename the test or add the new leg under the current name. Either way it needs the developer's
Q8 authorization as a new test, not an assertion change.

### WR48-04: The D48-07 read-list gate is owner-granular, so a new unnamed read inside an allow-listed function passes

**File:** `tests/test_run_service_entry_gates.py:653-705` (`ENTRY_READ_SITES`, `entry_read_sites`)

**Issue:** D48-07 says the test "fails if the module reads a file the docstring does not name".
The gate records only the top-level function that owns each read call, and compares that set
with four names. Each of these would pass unchanged:
- a second read added to `_expected_package_corpus`, for example
  `(directory / retained.MATERIALISED_DIRNAME / "manifest.json").read_bytes()`;
- a new `_read_json_file(parsed["something_else"])` call in `main`;
- a new path read in `_bound_files_pinned`.

The phrase check also only proves the four phrases are present. It never relates a phrase to
the path the code reads.

**Fix:** Pin each read call site, not each owner. For each owner, give the exact count of
read calls, plus the `ast.unparse` of the receiver or argument of each one. Examples:
- `_expected_package_corpus`: `(directory / retained.INDEX_NAME)`, count 1;
- `main`: `_read_json_file` called exactly twice, on `parsed['request']` and
  `parsed['authorization']`.

Then add an in-memory leg that plants a second read inside `_expected_package_corpus` and
expects a failure.

## Info

### IN48-01: The R48-09 fall-through skips the whole pre-check chain, not just the check that raised

**File:** `src/hayes_verify/run_service_entry.py:1455-1467`, `:1156-1168`

**Issue:** The single `try` around `_verify_inputs_refusal` means one raising helper discards
every later check. If `_acceptance_digest` raises, the corpus and retained checks are never
reached. If `verify_retained_set` raises `IndexError`/`RecursionError` on a malformed set (an
unbound input; outside both `_READ_ERRORS` tuples), the run falls through. `_verified_rebuild`'s
broad handler then turns the same error into FAILED interrupted. The run is burned rather than
refused.

R48-09/R48-10 ruled this outcome ("an uncoded error inside the pre-check is treated as 'no
refusal'"), so this is recorded, not re-argued.

**Fix:** None required under the ruling. Consider listing it as a residue in the Phase 51 packet
beside R48-03's race.

### IN48-02: The pre-publish check re-codes a bindings-less document from BOUND_FILES_CHANGED to ASSEMBLY_REFUSED

**File:** `src/hayes_verify/run_service_entry.py:1622-1627`

**Issue:** `_pre_publish_problem` now runs before `_document_bindings_pinned`. For a document
without `bindings`, `package_binding_problem` catches the `KeyError` and returns
`RETAINED_SET_UNREADABLE`. The run seals FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED` with that cause,
where P0 sealed `SVC_BOUND_FILES_CHANGED_DURING_RUN` (null cause). A document whose bound-record
bindings are unpinned and whose corpus binding also differs moves the same way.

Real `build_document` always emits `bindings`, so this is reachable only through a stand-in or
the A-B-A tree case R43-25 targets. It is an unruled side effect of the ordering under Q8's
"any other code change".

**Fix:** Record it in the Phase 51 packet, or evaluate `pinned` before `_pre_publish_problem` if
the developer prefers P0's code for this case.

### IN48-03: Two coded-seal parameter cases share one target key, so the test cannot tell their sites apart

**File:** `tests/test_run_service_entry.py:702-708`, `:745-774`

**Issue:** `assembly_changed` and `bound_changed` both target
`("FAILED", "SVC_BOUND_FILES_CHANGED_DURING_RUN")`. If `assembly_changed` reached the `else:`
seal instead of the handler seal, the test would still pass. The crash matrix's
ordinal-disarm test covers the site identity, so this is only redundancy loss.

**Fix:** Record the caller line through `sys._getframe(1)`, as `_disarm_run_opened_site` does,
and assert the ordinal.

### IN48-04: The coded-seal placement rule is lexical only

**File:** `tests/test_run_service_entry_gates.py:338-361`

**Issue:** `coded_seals_in_exception_try_bodies` matches only literal `globals()["_seal"](...)`
calls inside a broad `try` body. Two things would bypass it:
- a direct `_seal(...)` call;
- a coded seal reached through a helper called inside a broad `try` body.

The crash-matrix call-site pin uses the same matcher (`_seal_call_sites`,
`test_run_service_crash_matrix.py:3353`), so neither gate covers these.

**Fix:** Also assert that the module has no bare `_seal(` Name calls, and that no function
called inside `_run_opened`'s broad body (an allowlist) contains a seal call.

### IN48-05: F6's second leg asserts less than the dedicated refusal helper does

**File:** `tests/test_run_service_resume.py:408-415`

**Issue:** The unbound-fixture leg checks:
- reason 35;
- rebuild count 0;
- no `terminal.json`.

It does not check `_target_snapshot` equality, `run_id is None`, or that a later bound
invocation seals. `_assert_refused_and_left_open` / `_assert_sealed_by_the_bound_inputs` do all
three. The dedicated test `test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open`
covers the same input fully, so nothing is lost overall.

**Fix:** Optionally route the leg through `_assert_refused_and_left_open`.

---

_Reviewed: 2026-11-04_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
