---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
reviewed: 2026-10-01T00:40:00Z
depth: deep
round: 2 (confirmation review of the 31-REVIEW.md fix round)
head: 4d57a04b52
scope: "git diff 885bf46451 HEAD -- src tests .gitignore (14 fix commits), plus the packet edits in 4efe446c25"
finding_prefix: P31R2-
files_reviewed: 5
files_reviewed_list:
  - src/hayes_verify/demo1b_run.py
  - tests/test_demo1b_run.py
  - tests/test_demo1b_consumption_record.py
  - .gitignore
  - .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-GO-NO-GO-PACKET.md
findings:
  critical: 1
  warning: 4
  info: 4
  total: 9
status: issues_found
---

# Phase 31: Code Review Report, Round 2 (confirmation)

**Reviewed:** 2026-10-01T00:40:00Z
**Depth:** deep. The frozen `run_live_assessment` and every function it calls before its first
fetch were read in full.
**Files Reviewed:** 5
**Status:** issues_found

This file does not replace `31-REVIEW.md`. Round-1 IDs (`P31-`) are cited only to give their
verdicts. New findings use the `P31R2-` prefix.

## Summary

The fix round's mechanisms work as built:

- No handler between `main` and the first fetch catches the `BaseException` stops. There is no
  `except BaseException`, no bare `except:` and no `finally` on that stack.
- A pre-check that passes writes nothing and changes neither input. This was measured.
- The mirrored token rule agrees with the transport's rule on every adversarial input tried.
- 18 of 22 new mutants are killed.

The problems are in what the fix round *claims*, and in two partial closures:

1. The packet and `main`'s docstring still say that every local refusal comes before any record or
   request. At "Before any request" that is false, by construction. The run's own pre-GET checks
   run a second time after the record has been written. A probe in which the HEAD read fails at
   that second run consumed the authorization with zero requests (exit 14, record written). The
   window is the length of the pre-check, measured at 3.8 to 5.1 s, not "well under a second". The
   residual appears only in `31-REVIEW-FIX.md`, not in the packet the developer rules on, and it
   bears directly on the A-versus-B choice: point B has no such window.
2. The pre-check can write a governed `package.json` into the real run directory and consume
   nothing. Every later start is then refused with exit 24, so the authorization can be neither
   used nor consumed. The packet does not describe this state.
3. P31-WR-02 is half-fixed. A `GitReadError` from the profile gate's own blob read still escapes
   `main` as a traceback with empty stdout. This was measured.
4. Four mutants survive: the archived-marker re-check at both points (R09, R10), how specific the
   pre-check's catch is (R06), and two minor ones.

Safety: after every probe and every mutant, the real record, both real markers and
`evidence/demo1a_runs` were absent. Porcelain stayed at 265. The module was never run as a command,
and `main` was called only under `redirected_run_paths`.

## Round-1 verdicts

| Round-1 ID | Verdict | Basis |
|---|---|---|
| P31-CR-01 malformed token | **CLOSED** | The rule at `demo1b_run.py:531` is the same expression as `demo1b_github_transport.py:205-207`. Probe P4 agreed on a 1.8 MB token, NUL at either end, U+200B, U+200D, U+FEFF, a lone surrogate, an astral character, DEL, U+0080 and a 1-in-97 sweep of U+0300..U+10FFFF. Probe P9: exit 27 at both points, and the value appears in neither stdout nor stderr. Mutants R11, R12, R13 and R21 are killed. |
| P31-CR-02 pre-GET refusals after the record | **PARTIAL** | The mechanism is sound (see the attention-point answers below), and the ordering mutants R03, R04, R05, R07, R08 and R20 are killed. But the invariant still fails at "Before any request" through the second execution of the checks (P31R2-CR-01). A package-writing pre-check refusal also leaves an undocumented stuck state (P31R2-WR-01). |
| P31-WR-01 first-request refusal swallowed | **CLOSED** | `_FirstRequestRefused` crosses no `BaseException` handler. Nothing is retained, because `RetainingFetch` retains only after its fetch returns (`demo1b_retained_response_writer.py:194-200`). After exit 26 the next start exits 0 (existing test). R02, R16 and R22 are killed. One residual, near unreachable, is at P31R2-IN-04. |
| P31-WR-02 `GitReadError` unclassified | **PARTIAL** | Only the HEAD read is wrapped. The profile route's `GitReadError` still escapes (P31R2-WR-02). |
| P31-WR-03 archived marker | **CLOSED (behaviour)** | Behaviour is correct at all three checks (probes P7 and P8). The re-checks at the two consumption points are untested (P31R2-WR-03). |
| P31-WR-04 M03/M38 | **CLOSED** | Killed in the fixer's re-run (`fix31/mutant_summary_final.txt`). Not re-run here. |
| P31-WR-05 vacuous preflight | **CLOSED** | `test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record` drives `main` at both points through the real `make_fetch`/`github_get`. |
| P31-IN-01 fsync | **PARTIAL** | The fsync spy is added. The directory fsync is disclosed, not fixed. This is acceptable as disclosed. |
| P31-IN-02 tmp gitignore | **CLOSED** | `git check-ignore -v .planning/.consumption-abc.tmp` matches `.gitignore:14`. The record path is not ignored. |
| P31-IN-03 record line | **PARTIAL** | The three states are implemented. The suggested `try/finally` was not added, and the dangling-symlink "present" branch is untested (R17, P31R2-IN-02). |
| P31-IN-04 real-path guard | **PARTIAL** | `RUN_DIRECTORY` is now snapshotted. The guard still detects only after the fact, with no failure at setup. As disclosed. |

## Attention points: answers

**1. CR-02's design.**
- *Handlers on the stop's path.* The stack at the first fetch is `run_live_assessment` →
  `require_resolved_live_target` → `live_target_resolution` → `_repository_identity_matches` →
  `read_repository` → `RetainingFetch.__call__` → fetch. Everything that runs before it is the
  clock read, `live_target_contract_errors`, `_run_root_is_available`, `RetainingFetch.__init__`,
  `resolve_head_commit`, `require_approved_profile`, the provider constructor and
  `_resolve_profiled_applicability`. None of these holds an `except BaseException`, a bare
  `except:`, a `finally` or a context manager that is live at the time of the stop. Every handler
  in `demo1b_evidence_acquisition.py:971-1072` is `except Exception` or narrower.
  `demo1a_reconciliation.py:1795,2115` do have `except BaseException`, but they are not on this
  stack.
- *Writes.* Probe P1, with the pre-check passing, found no run directory, an empty record
  directory, zero requests and an unchanged contract and profile (deep-copy compare). The real
  record is never referenced by `pre_request_refusal`.
- *A refusal that writes.* Exit 7, and exit 14 when it comes from the outer `except Exception`,
  write `package.json` into `RUN_DIRECTORY`. That leaves no record and makes every next start exit
  24 (P3). See P31R2-WR-01. It fails closed, but it is undocumented.
- *Ordering.* The pre-check precedes `consume_before_any_request` on every path. The only path to
  the record is `STARTED_POINT == STARTED_BEFORE_ANY_REQUEST and result is None`, at
  `demo1b_run.py:599`. An exception escaping the pre-check (for example an `OSError` from the
  unguarded `_run_root_is_available`) propagates out of `main` before the record. R03 and R07 are
  killed.
- *The twice-run residual.* It is reachable and measured. See P31R2-CR-01.
- *Point B.* Confirmed: no pre-check is needed there. The run's pre-GET checks execute once, before
  the first fetch, and the first fetch is where the record is written. Point B has no
  second-execution window.

**2. CR-01.** See the verdict row. The equivalence test's own input set (U+0000..U+02FF plus a few
extras) is adequate here, because the two predicates are textually identical. Any single-character
mutation of either predicate's bounds shows up inside U+0000..U+00FF.

**3. WR-01.** Nothing is written. The next start after exit 26 runs (existing test). After exit
20 or 21 the next start is refused anyway, correctly.

**4. WR-02.** `except RuntimeError` is scoped to the one call at `demo1b_run.py:421-424`. It also
catches `RecursionError` and `NotImplementedError`, which would report a programming bug as exit 25
(P6). That still happens before any record, so it fails closed. The breadth is acceptable; see
P31R2-IN-01. The real gap is the route that was *not* wrapped (P31R2-WR-02).

**5. Packet edits.** Three statements overclaim or omit:
- the refusal-order heading (line 118) and line 153, "at either started point those come before
  any record or request" (P31R2-CR-01);
- step 7's "consumes nothing", which says nothing about the package it may write (P31R2-WR-01);
- the exit list "7, 8, 10, 12 or 14", which omits 6 (P31R2-IN-03).

The remaining edits match the code.

## Critical Issues

### P31R2-CR-01: At "Before any request", a local refusal can still come after the record, and the packet says it cannot

**File:** `src/hayes_verify/demo1b_run.py:543-544, 597-619`;
`.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-GO-NO-GO-PACKET.md:118, 126, 153`

**Issue:** At point A, `main` runs the run's own pre-GET checks in `pre_request_refusal`, writes the
record, and then calls `assess`. `assess` runs every one of those checks again, from the start
clock through the EMS applicability resolution, with fresh git subprocess reads of both this
repository and `../ems`. Any of them failing on that second execution happens after the record and
before any request.

Probe P2 (`scratchpad/review31b/test_r2_probe.py::test_p2_...`) let the first two HEAD reads
succeed (the entry's and the pre-check's) and failed the third (the run's). The result:
`exit_code: 14`, `consumption_record: ... (written)`, `opener.requests == []`. The one-run
authorization was consumed with zero requests. That is exactly the failure class CR-02 was meant
to remove.

The pre-check took 3.8 s and 5.1 s in two measured runs (P1). So the window between the
pre-check's HEAD read and profile gate and the run's own is seconds long. That contradicts
`31-REVIEW-FIX.md`'s "well under a second". Triggering it takes a transient git or filesystem
failure, or a change, inside that window. That is unlikely, but it is not excluded.

Three governance statements remain unqualified:
- `main`'s docstring: "Every local refusal comes before any record or request".
- Packet line 118, in the same words.
- Packet line 153: "at either started point those come before any record or request".

The residual is disclosed only in the fix report, not in the packet the developer reads at the
blocking go/no-go gate. It is material to the D31-01 choice, because point B runs those checks once,
before its record, and has no such window. This is the class of prose-asserted control that
CLAUDE.md § Threat models exists to prevent.

**Fix:** The window cannot be removed at point A without collapsing A into B, so disclose it:

1. Packet § Command, line 118: replace the heading claim with "Every entry check comes before any
   record or request. At "Before any request", the run's own pre-request checks run once before
   the record (step 7) and once more inside the run, after it. A change or a transient git
   failure between the two (measured window: about 4-5 s) refuses after the record, with zero
   requests, and consumes the authorization. At "At first request" they run once, before the
   record."
2. Line 153: drop "at either started point" and state the same asymmetry.
3. § STARTED, the "Before any request" bullet: add that sentence. That is where the developer
   weighs A against B.
4. `main`'s docstring (`demo1b_run.py:543`): the same qualification.
5. Correct "well under a second" in the fix record's residual, or note the measured figure beside
   it.

Optionally, pin the asymmetry with a test that asserts P2's outcome (exit 14, record written, zero
requests at A when the third HEAD read fails), so that the disclosure stays true.

## Warnings

### P31R2-WR-01: A package-writing pre-check refusal leaves the authorization unconsumed but permanently blocked, and the packet does not say so

**File:** `src/hayes_verify/demo1b_run.py:471-486, 597-599`;
`src/hayes_verify/demo1b_evidence_acquisition.py:1046-1072` (the outer `except` clauses that fall
through to `write_live_package`); packet line 126

**Issue:** `pre_request_refusal` runs over the real `run_inputs`, so `run_root` is `RUN_DIRECTORY`.
Some refusals the pre-check can reach are not immediate refusals. They are governed stops, and the
run goes on to write a schema-valid `package.json` into `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698`:

- a `ProfileApprovalRefusedError` from `require_approved_profile`: exit 7;
- any other exception from the profile gate, or a `LiveTargetResolutionPreconditionError`: exit 14;
- a resolver check-1 or check-2 refusal: exit 6.

Probe P3 shows the result:
1. The first start prints exit 7, a `package:` path, a sha256 and `(not written)`.
2. The second start is refused with `RUN_DIRECTORY_PRESENT` (24), and the record is still absent.

The one local package slot is now taken by a package from a "run" that made zero requests. The
authorization is not consumed, but no start can proceed until someone deletes a directory under
`evidence/`. Whether that deletion and a retry is a permitted first run or a forbidden second one
is a governance question nothing records. Packet step 7 says only "consumes nothing".

Reachability is low. It needs the profile gate to refuse on the pre-check's call after
`load_approved_profile` accepted the same profile moments earlier. The same state was already
reachable at point B before this round. CR-02 has now added it at point A.

**Fix:** At minimum, disclose it in packet step 7 and in the exit-24 row: "a pre-request refusal
with exit 6, 7 or 14 may write `package.json` into the run directory without a record. Every later
start then refuses 24; the authorization is not consumed. Deleting the run directory to retry
needs a developer ruling."

Alternatively, point the pre-check's `run_root` at a fresh empty temporary directory outside
`evidence/`, and report a pre-check refusal as a refusal with `package: none`. Step 3 has already
checked the real run directory. The trade-off is that the run-root check is then exercised against
the real directory only in the run itself.

### P31R2-WR-02: P31-WR-02 is half-fixed: a `GitReadError` from the profile route still escapes `main` unclassified

**File:** `src/hayes_verify/demo1b_run.py:433-442`;
`src/hayes_verify/demo1a_profile_approval_gate.py:588-601`

**Issue:** The round-1 finding's title covered "any non-OSError/ValueError from the profile route".
The fix wraps only `resolve_head_commit`, in `_head_commit`.

`load_approved_profile` → `require_approved_profile` → `approved_profile_refusal` →
`_ruling_record_text` calls `reader.read_blob_bytes`, which raises `GitReadError` (a
`RuntimeError`) on a failed `cat-file`. Only `UnicodeDecodeError` is caught there, and
`build_run_inputs` catches only `ProfileApprovalRefusedError`, `OSError` and `ValueError`.

Probe P10 patched `read_blob_bytes` to raise `GitReadError`. `main` raised `GitReadError`, stdout
was `''`, and there was no record and no request. This happens before any record, so it fails
closed. But it is the same "traceback instead of exit 25" defect round 1 reported, on the route the
fix did not touch.

**Fix:** In `build_run_inputs`:
```python
    except demo1a_profile_approval_gate.ProfileApprovalRefusedError as exc:
        raise RunInputRefusedError(f"{type(exc).__name__}: {exc.code}") from exc
    except RunInputRefusedError:
        raise
    except (OSError, ValueError, RuntimeError) as exc:
        raise RunInputRefusedError(type(exc).__name__) from exc
```
The `RunInputRefusedError` re-raise is required, because it subclasses `RuntimeError` and is
raised inside the same `try` by `load_live_target_contract`. Once this is in place, `_head_commit`
is redundant. Add a `main` test that patches `profile_gate.reader.read_blob_bytes` to raise, at both
points, and expects exit 25 with no record and no request. No import row widens.

### P31R2-WR-03: The archived-marker re-check at both consumption points is untested (R09, R10 survive)

**File:** `src/hayes_verify/demo1b_run.py:583, 605`

**Issue:** `31-REVIEW-FIX.md` says that `main` passes the archived path "at step 1 and at both
started points". Deleting the archived path from the `consume_before_any_request` call (R09), or
from the `consuming_fetch` call (R10), passes all 117 tests in both Phase 31 test files. The only
`main`-level archived-marker test plants the marker before `main`, so step 1 always answers.

The current behaviour is correct:
- Probe P7, at point B with the archived marker planted inside `assess`: exit 20, no record, no
  request.
- Probe P8, at point A with the marker planted after `pre_request_refusal`: exit 20.

But nothing pins it.

**Fix:** Parametrize
`test_a_first_request_refusal_after_the_entry_checks_is_classified_not_swallowed` with an
`archived-marker-appears` case at point B. Add a point-A counterpart that wraps
`pre_request_refusal` and plants the root marker, the archived marker or the record after it
returns, expecting 20/20/21 with no record and no request.

### P31R2-WR-04: How specific the pre-check's stop catch is goes untested (R06 survives); a widened catch would turn Ctrl-C into "checks passed"

**File:** `src/hayes_verify/demo1b_run.py:482-485`

**Issue:** Mutant R06 changes `except _StoppedAtFirstFetch:` to `except BaseException:`, and all 117
tests pass. Under that mutant, a `KeyboardInterrupt` during the pre-check is read as "every check
passed". At "Before any request" the record is then written and the live run starts. A developer
pressing Ctrl-C to abort during the roughly 4-5 s pre-check would consume the authorization
instead. The current code is correct: probe P5 confirms the interrupt propagates and no record is
written. But the property is unguarded.

**Fix:** Add a test in which a pre-check call (for example the second `resolve_head_commit`) raises
`KeyboardInterrupt`. Assert that it propagates out of `main` with no record and no request.

## Info

### P31R2-IN-01: Exit 25's detail is never shown, so a programming bug in the HEAD read is indistinguishable from a refused contract

**File:** `src/hayes_verify/demo1b_run.py:416-424, 520-522, 590-591`

**Issue:** `except RuntimeError` also catches `RecursionError` and `NotImplementedError` (R14
survives as an equivalent). That is acceptable, because it happens before any record. However,
`_refused` prints only `exc.code`, so the type-name detail `RunInputRefusedError` carries is
dropped. Probe P6 printed only `refusal: RUN_INPUT_REFUSED`.

**Fix:** Optionally print `detail: <type name or code>` for exit 25. The detail is never a message
or a token.

### P31R2-IN-02: `_record_line`'s dangling-symlink branch is untested (R17 survives)

**File:** `src/hayes_verify/demo1b_run.py:513`

**Fix:** Reuse `_read_as_a_dangling_symlink` from `test_demo1b_consumption_record.py` for one
record-line case.

### P31R2-IN-03: The packet's list of pre-request exit codes omits 6

**File:** packet lines 126 and 153

**Issue:** Resolver checks 1-2 (`TARGET_SHA_TOO_SHORT`, `TARGET_REPOSITORY_NOT_REGISTERED`) and
its preconditions run before the first fetch (`demo1b_live_target_resolution.py:316-331`), so the
pre-check can return exit 6, or 14 from a precondition error, and write a package. With the
hash-pinned contract and the constant registry this is unreachable, but the list is presented as
complete.

**Fix:** Write "6, 7, 8, 10, 12 or 14", or say "the run's own pre-request exit codes".

### P31R2-IN-04: At "At first request", a non-`ConsumptionRefusedError` from the record write is not stopped

**File:** `src/hayes_verify/demo1b_run.py:360-373`

**Issue:** `_stopping_on_refusal` converts only `ConsumptionRefusedError`. Any other exception from
`consuming_fetch`'s write path reaches `run_live_assessment`'s `except Exception`, which writes a
governed package with no record. That covers the `ValueError` from `consumption_record`'s
`RUN_DIRECTORY.relative_to(REPOSITORY_ROOT)` (observed in this review when a probe ran with a
basetemp outside the repository) and an exception from `on_recorded`. The result is exit 14, and
the next start is refused with 24, the P31-WR-01 state. With the constant production paths this is
unreachable.

**Fix:** Optionally catch `Exception` in `_stopping`, record a synthetic
`CONSUMPTION_RECORD_WRITE_FAILED` refusal, and stop with exit 26.

## Mutant table (round 2)

Harness: `scratchpad/review31b/` (`make_mutants.py`, `mutplugin.py`, `run_mutants.sh`). It uses
in-memory exec under the real `__file__`, and the tracked source is never written. Each mutant was
run against `tests/test_demo1b_consumption_record.py` and `tests/test_demo1b_run.py` with `-x -p
tests.aa4_suite_netblock`, one process at a time. The unmutated baseline gave 117 passed in 209.52 s.
`test_demo1b_go_no_go_gate_record.py` was omitted, because no mutant touches the packet or the
started-point pin.

| ID | Mutation | Result | First killing test |
|---|---|---|---|
| R01 | `_StoppedAtFirstFetch(BaseException)` → `(Exception)` | KILLED | `test_a_consumed_authorization_is_refused_before_any_record_or_request` (14 ≠ 21) |
| R02 | `_FirstRequestRefused(BaseException)` → `(Exception)` | KILLED | `test_a_first_request_record_write_failure_exits_26_...` |
| R03 | record written before the pre-check | KILLED | `test_a_failing_pre_request_check_...[start-clock-raises-before-any-request]` |
| R04 | `pre_request_refusal` discards a refusal (`return None`) | KILLED | same |
| R05 | the pre-check uses the real fetch | KILLED | `test_a_consumed_authorization_...` (0 ≠ 21) |
| R06 | pre-check catches `BaseException` | **SURVIVED** | (P31R2-WR-04) |
| R07 | record written despite a pre-check refusal | KILLED | `test_a_failing_pre_request_check_...[start-clock-raises-...]` |
| R08 | the run re-runs after a pre-check refusal | KILLED | `test_a_failing_pre_request_check_...[profile-before-any-request]` |
| R09 | point A: archived marker not re-checked | **SURVIVED** | (P31R2-WR-03) |
| R10 | point B: archived marker not re-checked | **SURVIVED** | (P31R2-WR-03) |
| R11 | token rule admits DEL | KILLED | `test_the_entry_token_rule_is_the_transport_token_rule` |
| R12 | token rule admits `""` | KILLED | same |
| R13 | token rule admits space | KILLED | `test_a_malformed_credential_...[trailing-space-before-any-request]` |
| R14 | `_head_commit` catches `Exception` | SURVIVED (equivalent) | (P31R2-IN-01) |
| R15 | HEAD read not wrapped | KILLED | `test_a_failed_head_read_is_refused_as_a_run_input_...[before-any-request]` |
| R16 | every first-request refusal → 26 | KILLED | `test_a_first_request_refusal_after_the_entry_checks_...[record-appears]` |
| R17 | `_record_line` ignores a symlinked record | **SURVIVED** | (P31R2-IN-02) |
| R18 | `on_recorded` never called | KILLED | `test_the_preflight_absent_path_makes_no_consumption_difference[at-first-request]` |
| R19 | point A `record_written` flag missing | KILLED | `test_main_prints_exactly_the_exit_code_package_path_sha256_and_record_path` |
| R20 | stop fetch returns instead of raising | KILLED | `test_a_consumed_authorization_...` |
| R21 | entry token-shape check removed | KILLED | `test_a_malformed_credential_...[trailing-space-before-any-request]` |
| R22 | `main` catches the wrong stop type | KILLED | `test_a_first_request_record_write_failure_exits_26_...` |

The result is 18 killed and 4 survived (R06, R09, R10, R17), plus R14, which survives as an
equivalent mutant. Every probe and mutant ended with the real record, both real markers and
`evidence/demo1a_runs` absent.

## Probes (scratchpad/review31b/test_r2_probe.py)

| Probe | What it established |
|---|---|
| P1 | A passing pre-check creates no run directory and no record-directory entry, makes no request and mutates neither input. Elapsed 3.821 s and 5.099 s. |
| P2 | Point A, third HEAD read fails: exit 14, record **written**, 0 requests (P31R2-CR-01). |
| P3 | Point A, pre-check profile refusal: exit 7 with `package.json` written and no record; the next start exits 24 (P31R2-WR-01). |
| P4 | Token rules agree on the adversarial set (1.8 MB, NUL, ZWSP, ZWJ, BOM, lone surrogate, astral, DEL, U+0080, sweep). |
| P5 | A `KeyboardInterrupt` in the pre-check propagates, and there is no record. |
| P6 | A `NotImplementedError` from the HEAD read gives exit 25; the detail is not printed. |
| P7/P8 | An archived marker planted mid-run gives exit 20 at B and at A, with no record. |
| P9 | A malformed token (trailing ZWSP) gives 27 at both points; the value is never echoed. |
| P10 | A `GitReadError` from the profile gate's blob read escapes `main` with empty stdout (P31R2-WR-02). |

---

_Reviewed: 2026-10-01T00:40:00Z_
_Reviewer: Claude (gsd-code-reviewer), round 2_
_Depth: deep_
