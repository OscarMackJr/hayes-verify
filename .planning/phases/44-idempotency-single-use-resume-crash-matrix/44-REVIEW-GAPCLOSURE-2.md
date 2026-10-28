---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-28T17:46:49Z
depth: deep
scope: git diff c1a0911f5d HEAD -- src tests (gap plans 44-11, 44-12, 44-13)
files_reviewed: 9
files_reviewed_list:
  - src/hayes_verify/run_service_entry.py
  - tests/test_run_service_resume.py
  - tests/test_run_service_crash_matrix.py
  - tests/test_run_service_identity.py
  - tests/test_run_service_command.py
  - tests/test_run_service_duplicate.py
  - tests/test_run_service_entry_gates.py
  - tests/test_run_service_ledger.py
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 2
  info: 4
  total: 6
status: issues_found
---

# Phase 44: Gap-Closure Code Review 2 (plans 44-11, 44-12, 44-13)

**Reviewed:** 2026-10-28T17:46:49Z
**Depth:** deep
**Files Reviewed:** 9
**Status:** issues_found (no Critical)

## Summary

I reviewed the exact diff `git diff c1a0911f5d HEAD -- src tests`. I traced every changed entry
function (`_on_disk_state`, `_ledger_class`, `_sealed_consistent`, `_finishable`,
`_verified_rebuild`, the RESUME branch of `_existing_run`) against `_seal`, `_sealed_record_for`,
`_acceptance_digest`, `_resume_drift`, `_run_opened`, `store.read_consumption`,
`chain.consumption_document` and `recovery.decide`. I checked each new test for what would make it
fail, and ran in-memory probes where a claim needed evidence.

I found no new fail-open path in `src`, and the src changes are sound:
- `_ledger_class` can only turn LEDGER_THIS_RUN into a refusal.
- `_sealed_consistent` is the old pair of copies merged with no change in meaning.
- `_verified_rebuild` re-raises `StoreRefusedError` and does not catch `BaseException`.
- The RESUME exit-35 check runs before any write.

Two Warnings concern the strength of the evidence, not the runtime behaviour:
- **GR44-01.** WR44-05 is only partly closed. A new publish on the VERIFY_PACKAGE_THEN_SEAL recovery
  seal still passes every completeness check. The rest of WR44-05 was set aside by a
  planner-written `accept` row, not by a developer ruling.
- **GR44-02.** The two handler-count gates re-pinned from 1 to 2 (R44-43, R44-45) no longer pin
  where the second `except Exception` lives. The `_run_opened` docstring's "two functions only"
  claim has no check behind it.

Four Info items record what is left over from the additive fixes.

**Evidence base.**
- Targeted nodes: `16 passed in 8.60s`. These were the seven new resume tests, the identity file,
  the two re-pinned gates, and the crash-matrix consumption and mis-route controls.
- The full `tests/test_run_service_crash_matrix.py`, run in the background: `81 passed in 31.26s`.
- Probe script:
  `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/8ecafd3a-2725-4cf0-9f58-ed8b72df3aae/scratchpad/gr44-probe.py`.
  It installs the netblock. Every rebinding goes through `pytest.MonkeyPatch()` and is undone in
  `finally`. Stores are under the scratchpad. The one mutated source is a scratch copy, deleted in
  `finally`. No tracked file was edited.

## Per-fix verdict table

| Finding | Ruling | Verdict | Reason |
|---|---|---|---|
| WR44-01 | R44-27, R44-43 (q1-a), R44-45 | **Closed** (as ruled) | `_verified_rebuild` (`run_service_entry.py:846-889`) turns an uncoded `Exception` from the rebuild, the comparison or the `_sealed_record_for` pre-check into None, so the run seals FAILED interrupted. `StoreRefusedError` is re-raised and `BaseException` is not caught. `test_an_uncoded_rebuild_error_is_sealed_not_raised` covers KeyError, OSError, TypeError, AttributeError, a refused SEALED record build, and a `BaseException` leg. `test_the_rebuild_error_guard_is_load_bearing` reproduces the escape when disarmed. The new handler loosened the existing handler gates: see GR44-02. It also widened WR44-03, as R44-43 disclosed: see "Deferred and accepted items". |
| WR44-02 | R44-28 | **Closed** for the stated case | `_existing_run:998-1002` returns exit 35 with nothing written when the fixture is unreadable on RESUME. The test covers an empty directory, an absent directory and a non-object manifest, checks the store is byte- and mtime-identical, and shows the same run then resumes to SEALED. Left over: the digest is read again in `_resume_drift`, which still falls back to 64 zeros (GR44-03, Info). |
| WR44-04 | R44-30 | **Closed** | `consumption_problems` (`test_run_service_crash_matrix.py:851-867`) counts `*-CONSUMED.json` in the run log and run directories, and checks the ledger record's `run_id`. Its control writes a real second CONSUMED through the real store once `_step_legal` is disarmed (`:966-992`). The old vacuous ledger checks are still in place (GR44-04, Info). |
| WR44-05 | R44-31 | **Not closed in full** | Covers the RESUME-drift BLOCKED seal and SEAL_FAILED_INTERRUPTED only. A new publish on VERIFY_PACKAGE_THEN_SEAL passes every check (probe P1). The remainder rests on planner-authored accept row T-44-53c, which no ruling made. See GR44-01. |
| WR44-07 | R44-33, R44-44 (q2-a) | **Closed** | `_ledger_class` (`:744-756`) refuses `STORE_LEDGER_NOT_INTACT` when the record names this run but binds another manifest's sha256. `_existing_run:944-947` turns that into RUN_EXISTS with the run id, exit 33. It is tested on the EVALUATING, AUTHORIZED and sealed legs, with no publish and the store byte- and mtime-identical. The disarm leg reproduces the trusted-record FAILED seal. |
| WR44-08 | R44-34 | **Closed** | Both headers now match the test bodies. `test_run_service_command.py:759-778` asserts the ledger-derived `consumed_ids`. `:807` asserts `RUN_EXISTS`. Every run in `test_run_service_duplicate.py` is driven as `"sealed"`. |
| WR44-09 | R44-35 | **Closed** (additively, as ruled) | `test_the_production_identity_is_load_bearing_end_to_end` (`test_run_service_identity.py:171-204`) plants into `request_contract.identity_of` and shows that the end-to-end run id and manifest split, then return once restored. The old wrapper-disarm test remains, as R44-35's "additively" allows (GR44-05, Info). |
| GC44-01 | R44-36 | **Closed** | `_sealed_consistent` (`:759-780`) is now the only copy. `_on_disk_state:720` and `_finishable:787` both look it up by name. One disarm reaches both the finish path and the duplicate path. `test_finishable_equals_the_post_append_seal_intact` shows the verdicts agree on three residues, with the real append forced. |
| IN44-01 | R44-37 | **Closed** | `dispatch_recorder` (`test_run_service_crash_matrix.py:870-893`) records only calls whose caller frame is `hayes_verify.run_service_entry`, and requires exactly one per dispatching row. The mis-route control (`:943-963`) shows the predicted column misses a mis-routed action and the recorded one catches it. |

R44-46, the two docstrings at `test_run_service_crash_matrix.py:10` and `:229`: reworded as
authorized. Both are accurate now that there are two `Exception` handlers.

## Warnings

### GR44-01: WR44-05 is only partly closed. A new publish on the VERIFY_PACKAGE_THEN_SEAL recovery seal is invisible to every completeness check (WARNING)

**File:** `tests/test_run_service_crash_matrix.py:1011-1031` (`RECOVERY_PATHS`, two paths only),
`:1426-1433`, `:698-711`; `src/hayes_verify/run_service_entry.py:1094-1115`;
`44-12-PLAN.md:442` (T-44-53c); `44-12-SUMMARY.md:31` ("WR44-05 ... closed").

**Issue.** WR44-05 listed the recovery paths' own publishes, naming VERIFY_PACKAGE_THEN_SEAL,
SEAL_BLOCKED_SPENT and SEAL_FAILED_INTERRUPTED, among others. It warned that "a new write on those
paths would go unnoticed". R44-31 chose "Fix in gap plan", whose option text was "add the BLOCKED
and recovery-seal publish paths to the completeness check".

44-12 added two paths: `drift` (RESUME, then a BLOCKED seal) and `interrupted` (R10, then
SEAL_FAILED_INTERRUPTED). It recorded the other paths under T-44-53c as `accept`. That disposition
was written by the planner and was never put to the developer. CLAUDE.md allows an agent to
recommend but not to rule, and a ruling covers only what its question named.

T-44-53c's rationale is "every BLOCKED and FAILED seal publishes through the same `_seal`". That
covers only a publish added inside `_seal`. It does not cover a publish added in a branch body of
`_existing_run`. VERIFY_PACKAGE_THEN_SEAL is also the only recovery path that writes a **SEALED**
record.

**Failure scenario (reproduced, probe P1).** I rebound `entry._verified_rebuild` in memory to
publish `phantom.json` into the run directory through the real `store._publish_exclusive`, then
delegate. This models a new write on the VERIFY branch. Results:
```
P1 clean observed == EXPECTED: True
P1 clean matrix_problems: []
P1 recovery observed == EXPECTED: True
P1 recovery problems: []
P1 row 18 published: ['phantom.json', 'terminal.json', '0007-SEALED.json'] row_problems: []
P1 row 19 published: ['phantom.json', 'terminal.json', '0007-SEALED.json'] row_problems: []
```
- Both completeness tests stay green.
- Rows 18 and 19 run the extra publish and `row_problems` reports nothing.
- By inspection, `test_finish_and_verify_paths_publish_only_missing_files` (`:698-711`) also passes:
  `phantom.json` is not on disk beforehand, and `package.json` is not republished.

So the gap WR44-05 described still exists on this path.

**Fix.**
- Add a third recovery path, `"verify": (9, "after", {})`, which is row 18's residue: durable
  package, no terminal record. Its recovery invocation publishes `terminal.json` and
  `0007-SEALED.json`. Add hand-written rows for both sides of each.
- At minimum, add an assertion to rows 18-19 that `driven["published"] == ["terminal.json",
  "0007-SEALED.json"]`.
- Whichever is chosen, put T-44-53c's remainder (SEAL_BLOCKED_SPENT, the FINISH_SEAL branch, the
  fresh FAILED and input-check BLOCKED seals, the ledger-race loser) to the developer as its own
  question, rather than leaving a planner-authored `accept` in place. Until then, 44-12-SUMMARY's
  "WR44-05 ... closed" overstates what was done.

### GR44-02: The re-pinned handler gates count two `except Exception` handlers but no longer pin where the second one is. The "two functions only" docstring has no check behind it (WARNING)

**File:** `tests/test_run_service_ledger.py:629-637`; `tests/test_run_service_entry_gates.py:543-544`;
`src/hayes_verify/run_service_entry.py:1144-1147` (docstring), `:887` (the handler).

**Issue.**
- **Before 44-11.** The ledger gate asserted one handler in the module and one in `_run_opened`.
  Together those fixed the only place where uncoded errors are swallowed (R43-04).
- **After R44-45.** It asserts two in the module, one in `_run_opened`, and none in `run`. The
  entry gate asserts `"exception": 2`.
- **What is missing.** Neither gate says the second handler is in `_verified_rebuild`. The
  `_run_opened` docstring now says "An uncoded error is caught in two functions only: this tail
  (R43-04) and `_verified_rebuild` (R44-27, R44-43)". Nothing enforces that. This is the
  "prose asserting a control" pattern CLAUDE.md prohibits.
- **Stale names.** The test names still read `..._catches_exception_once_...` and
  `..._keeps_one_exception_handler`.

**Failure scenario (reproduced, probe P3).** I made a scratch copy of the entry source, never the
tracked file, and moved the handler:
- `_verified_rebuild`'s `except Exception` became `except KeyError`;
- an `except Exception: return not_intact` was added to the outer `try` of `_existing_run`, which
  covers every recovery branch.

Both gates' assertions evaluated against the mutated source:
```
P3 handler_profile(mutated): {'exception': 2, 'base': 0, 'bare': 0}
P3 ledger gate on mutated: True True True | handlers in _verified_rebuild: 0 | in _existing_run: 1
```
Both gates pass, although the module now catches uncoded errors across all of recovery: FINISH_SEAL,
SEAL_FAILED_INTERRUPTED and RESUME before `_run_opened`.

**Fix.** Add one assertion beside the re-pinned literal:
`assert len(_exception_handlers(functions["_verified_rebuild"])) == 1`. It could also assert that
every other top-level function has none. R44-45 authorized only the change from `1` to `2`, so
adding an assertion or renaming either test needs its own developer ruling.

## Info

### GR44-03: RESUME reads the fixture digest twice. A failure on the second read still seals BLOCKED "input changed" (INFO)

**File:** `src/hayes_verify/run_service_entry.py:998-1002`, `:811-818`, `:1026-1039`

**Issue.**
- The R44-28 check calls `_acceptance_digest(fixture_directory)` and discards the result.
- `_resume_drift` then reads the fixture again, and still substitutes `"0" * 64` when that read
  fails.
- A read that succeeds once and then fails (a transient lock or I/O error) therefore seals
  BLOCKED `SVC_RESUME_INPUT_CHANGED` / `FIXTURE_CORPUS_SHA256`, permanently. WR44-02 named this
  class: "a path typo or a transient read failure".

**Reproduced (probe P2).** `entry._fixture_manifest` was rebound to succeed on the first call and
raise OSError after that:
```
P2 resume envelope: BLOCKED SVC_RESUME_INPUT_CHANGED 30 cause: FIXTURE_CORPUS_SHA256 fixture reads: 2
P2 next call with a healthy fixture: RUN_EXISTS BLOCKED SVC_RESUME_INPUT_CHANGED 30
P2 fresh analog: BLOCKED SVC_FIXTURE_MANIFEST_UNREADABLE 30 fixture reads: 2
```
The fresh path has the same window: it re-reads in `_INPUT_CHECKS` and burns the run too. So
this is not a fail-open, and the window is far narrower than WR44-02's. The resume path still
calls an unreadable input a *changed* one, which is the misattribution WR44-02 objected to.

**Fix.** Compute the digest once at `:1000` and pass it into `_resume_drift`, dropping the 64-zero
fallback. Alternatively, return exit 35 from `_resume_drift`'s caller when the digest is None.

### GR44-04: The vacuous "second consumption" checks WR44-04 named are still asserted under their old claims (INFO)

**File:** `tests/test_run_service_crash_matrix.py:502-504`, `:638-643`, `:650-657`

**Issue.** These were kept additively alongside the new run-log measure:
- `row_problems` still reports `"SC5 ledger: a second consumption"` from a count that is at most 1
  by construction.
- `test_the_row_check_fires_on_a_planted_divergence` still plants `("ledger", 2)`, a value the
  real system cannot produce.
- `test_no_row_yields_a_second_consumption_or_an_accepted_run_without_an_outcome` still proves its
  named property only through `max(ledger) == 1`, and does not call `consumption_problems`.

The real check is now `test_each_row_dispatches_its_action_and_consumes_at_most_once`. The older
names still claim what only the new test proves.

**Fix.** With a ruling, have `test_no_row_yields_...` also assert `consumption_problems(...) == []`
for each driven row, and reword the `row_problems` message to "ledger records".

### GR44-05: WR44-09's wrapper-disarm test and its header claim remain (INFO)

**File:** `tests/test_run_service_identity.py:10-12`, `:157-168`

**Issue.**
- `test_the_volatile_member_detector_is_load_bearing` still disarms the test-local
  `volatile_members` and checks the test-local wrapper. The header bullet still calls this
  "load-bearing".
- The new test is sound, but it plants into `identity_of` rather than disarming it, so the header
  word "disarmed" at `:13` describes a plant.
- R44-35 required additive changes, so this is recorded only.

### GR44-06: The crash-matrix module header does not describe the 44-12 additions (INFO)

**File:** `tests/test_run_service_crash_matrix.py:3-21`

**Issue.**
- The "What this proves" header still describes only `ROWS` and its clean-run completeness.
- `RECOVERY_ROWS`, the run-log consumption measure and the dispatch record are documented only in
  section comments (`:827-835`, `:995-1006`).
- `:19-21` still says the per-row outcomes are "asserted ... in plan 44-09", as if that were future
  work.

WR44-08's own rationale applies: audits read these headers as the record of what is proven.

**Fix.** A docstring-only addition listing R44-30, R44-31 and R44-37, under its own ruling.

## Deferred and accepted items: did the fixes make them worse?

- **WR44-03 (deferred, R44-29): worse, as ruled.**
  - Before 44-11, an uncoded rebuild error escaped and left the run unsealed. Now any `Exception`
    on the VERIFY path seals FAILED beside a possibly valid package, and every later call answers
    33. That includes a transient `OSError`, and also `MemoryError` and `RecursionError`, which
    are `Exception` subclasses.
  - `_assert_rebuild_error_sealed` (`test_run_service_resume.py`) pins exactly this outcome:
    `_checker == ("TERMINAL_PACKAGE_PRESENCE_MISMATCH",)`, then exit 33.
  - The R44-43 question said in so many words that "Every FAILED option also widens the deferred
    WR44-03 surface", and T-44-45d records it. So I do not re-raise it. It should be part of the
    D44-14/R44-13 design ruling when WR44-03 is taken up.
- **GC44-02 (accepted, R44-41): not worse.** R44-41 expected it to "fall away" with a shared
  helper, but `record is not None` survives at `:778`. It is still unreachable as a refusal and
  still harmless.
- **WR44-06, IN44-02, IN44-03, GC44-03: not worse.**
  - IN44-03: the new code adds two more private cross-module reaches, `chain._canonical_document`
    at `:777` and `store._publish_exclusive` in tests. These fall within the accepted class.
  - GC44-03: the crash-matrix estimate says `81 passed in 43.54s`, and I measured
    `81 passed in 31.26s`, so the estimate is conservative.

---

_Reviewed: 2026-10-28T17:46:49Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
