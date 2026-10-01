---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
fixed_at: 2026-09-30
review_path: .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-REVIEW-2.md
iteration: 2
findings_in_scope: 9
fixed: 9
skipped: 0
status: all_fixed
---

# Phase 31: Code Review Fix Report, Round 2

**Source review:** `31-REVIEW-2.md` (P31R2- findings), scope "all" (Critical, Warning, Info).
**Iteration:** 2. This file does not replace `31-REVIEW-FIX.md`.

**Summary:** 9 findings in scope; 9 addressed (CR-01 and IN-04 by disclosure, as directed; the
rest by code and tests); 0 skipped. 11 commits, each `fix(31)`/`docs(31)` with the trailer. The
porcelain count was 265 after every commit.

## Fixed issues

### P31R2-CR-01: the twice-run pre-request checks at "Before any request" (disclosed, not redesigned)

**Commit:** `ac3d6bbcc1`. **Files:** `src/hayes_verify/demo1b_run.py`, `tests/test_demo1b_run.py`,
`31-GO-NO-GO-PACKET.md`, `31-RED-OBSERVATIONS.md`.

- `main`'s docstring now says that every entry check (steps 1-6) comes before any record or
  request, and that at "Before any request" the run's own pre-request checks run twice: once
  before the record and once inside the run after it. At "At first request" they run once. The
  step 7 comment says the same.
- Packet: the refusal-order heading, the exit-code note (old line 153) and both § STARTED bullets
  now state this, in neutral terms.
- Tests, labelled as documenting current behaviour, not endorsing it:
  - `test_a_check_failing_only_in_the_run_consumes_with_no_request`: HEAD reads 1 and 2 pass and
    read 3 fails. Result: exit 14, record written, 0 requests.
  - `test_the_run_checks_execute_twice_before_any_request_and_once_at_first_request`: HEAD reads
    are 3 at A and 2 at B.
- No pinned string or gate constant was changed. None of them was found false. See the note
  under Open items.

The measured window is the step-7 execution: 3.8 s and 5.1 s (31-REVIEW-2.md, probe P1). That
replaces round 1's "well under a second", which this report does not edit.

### P31R2-WR-01: the pre-check runs against a scratch run root

**Commits:** `f6420a26aa` (code, tests, packet step 7 and the exit-24 row) and `b5c35eb7f9` (the
§ STARTED "At first request" bullet).

- `pre_request_refusal` replaces only `fetch` and `run_root`. The run root is a fresh
  `tempfile.TemporaryDirectory`, removed afterwards with `ignore_cleanup_errors=True`.
- If the real run directory has appeared since step 3, the scratch root is made non-empty. The
  run's own run-root check then refuses (exit 8) and nothing is written into the real directory.
  This keeps the existing `[run-root-not-empty-before-any-request]` case green with no assertion
  changed.
- A pre-check refusal now reports `package: none`.
- Step 3 is kept. RED 4 shows that step 3 is what refuses the next start.
- Packet: it states that "At first request" still writes a package with no record on a packaged
  pre-request refusal, so later starts get 24. A new test documents this (exit 7 measured).
  Exits 6 and 14 on that route rest on the reviewer's code reading, not on a measurement here.

### P31R2-WR-02: a git read failure on the profile route is exit 25

**Commit:** `6fef003213`. `except RunInputRefusedError: raise`, then `except (OSError,
ValueError)`, then `except RuntimeError`. No import row widened. The test runs at both points.

### P31R2-WR-03: the close-marker and record re-check at both consumption points

**Commit:** `01d49829db`. One test covers {root marker, archived marker, record} x both points,
planted after step 1. Kills R09 and R10.

### P31R2-WR-04: the pre-check catches only its own stop

**Commit:** `d88bcc199e`. A `KeyboardInterrupt` from the pre-check's HEAD read propagates, with no
record, no request and no run directory. Kills R06.

### P31R2-IN-01: the exit-25 detail is printed, never the token

**Commit:** `98b23acf96`. `main` prints `detail: <detail>` and drops it if it contains the token.
Proof that the detail cannot carry the token:

- `build_run_inputs` is never given the token.
- An AST test pins all five `RunInputRefusedError` constructions to a string constant,
  `type(exc).__name__`, or the profile handler's `f"{type(exc).__name__}: {exc.code}"`.
- A planted-token test proves the backstop.

The packet's printed-lines paragraph is updated.

### P31R2-IN-02: `_record_line`'s symlink branch

**Commit:** `571531ae0a`. The helper is a local copy, so no test-helper import row widened. Kills
R17.

### P31R2-IN-03: exit 6 is in the pre-request exit list

**Commit:** `89ec1f0cde` (packet only).

### P31R2-IN-04: disclosed only

**Commit:** `b922d3c738` (packet step 5 only). No code change.

## Verification

- Final set, one background process: all `tests/test_demo1b_*.py`,
  `tests/test_demo1a_profile_boundaries.py`, the credential sweep, `tests/test_aa4_suite_offline.py`
  and both lint gates gave **576 passed in 641.61s**.
- The § STARTED edit `b5c35eb7f9` landed while that run was in progress. These were re-run after
  it: the gate record test, both lint gates and the credential sweep, **68 passed**.
- `-k preflight` still selects 12 tests.
- Mutants: the reviewer's 22 plus round 1's 45, four of them re-anchored with the same mutation
  (R03, R05, R06, M34). Result: **64 killed, 3 survived**. All 3 survivors are equivalent:
  - R14: equivalent, as the reviewer found.
  - R15 and M45: both remove `_head_commit`'s wrapping of the HEAD read. After WR-02,
    `build_run_inputs`' own `except RuntimeError` classifies that same error with the same detail,
    so `_head_commit` is redundant, as 31-REVIEW-2 predicted. Removing `_head_commit` was not in
    scope.
- No mutant left the real record, either marker or `evidence/demo1a_runs` behind.

## Open items for the orchestrator

- The pinned STARTED option "Before any request -- The record is written once every local check
  has passed ..." was judged not false: every check has passed once when the record is written.
  But it does not mention the second execution. The § STARTED prose next to it now does.
- `31-REVIEW-FIX.md`'s "well under a second" is left as written.

---

_Fixed: 2026-09-30_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 2_
