# Phase 44 review rulings (R44-25..R44-50)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-28, after the code review
`44-REVIEW.md` was committed alone at `ba3a60db2f`. The question and selection below are verbatim.
The selection was the first option, marked "(Recommended)" by the orchestrator; selecting it is the
developer's ruling. No free-text note was given. This record adds nothing beyond what was selected.

Before asking, the orchestrator checked CR44-01 against source:
- `seal_problems` documents "Only presence is judged here, never the package's content"
  (`src/hayes_verify/run_service_terminal.py:587-588`).
- `_inspect` compares `package_sha256` against the stored package (`run_service_entry.py:729-732`).
- `_finishable` (`run_service_entry.py:751`) does not.

## R44-25, header "CR44 close" (verbatim)

**Question (verbatim):** The Phase 44 code review (44-REVIEW.md, ba3a60db2f) found 1 Critical, 9
Warnings and 6 Info. I confirmed the Critical from source. CR44-01: `_finishable`
(run_service_entry.py:751) relies on `seal_problems`, which by its own docstring checks only that the
package is present, never its digest. So FINISH_SEAL can append a durable 0007-SEALED and exit 0 over
a package.json that doesn't match the terminal record's package_sha256, and every later call then
exits 33 for good. The duplicate check at :729-732 does compare the digest. The headline Warnings:
WR44-01, an uncaught exception in a recovery path leaves a consumed run unsealed with no envelope;
WR44-04, the crash matrix's 'second consumption' check cannot fail, because ledger files are keyed by
authorization id; WR44-08, the two stale docstrings, confirmed. How should Phase 44 close?

**Options offered:**
- "Gap plan: CR44-01 only (Recommended)": Plan and execute one gap plan, 44-10, that adds the digest
  condition to `_finishable` and a named test with an in-memory disarm leg, then re-review that fix.
  The 9 Warnings and 6 Info get a disposition table carried into the Phase 44 verification, each
  asked separately later. No Warning is fixed now.
- "Gap plans: CR44-01 + Warnings": Plan gap plans for CR44-01 and the Warnings that need code or test
  changes (WR44-01..05, 07, 08, 09). WR44-06 is a consequence of R44-08 and goes to you separately.
  Longer close, with more review rounds likely.
- "Walk each finding first": Before any planning, I put each of the 16 findings to you one at a time,
  or in small batches, for a fix/accept/defer ruling.
- "Stop here": Leave Phase 44 open with the review committed. Nothing else is done this session.

**Selection (verbatim):** "Gap plan: CR44-01 only (Recommended)"

**Scope.**
- Rules: one gap plan, 44-10, for CR44-01 only, with a named test that has an in-memory disarm leg,
  followed by a re-review of that fix.
- Rules: no Warning is fixed now. WR44-01..09 and IN44-01..06 go into a disposition table carried
  into the Phase 44 verification.
- Does not rule: the disposition of any individual Warning or Info finding. Each is to be asked
  separately.

## R44-26, header "DS-17 token" (verbatim)

Source: the orchestrator's own AskUserQuestion, one call of one question, after the 44-10 executor
stopped at S15 in Task 1 step 4 with HEAD `b609f8a694` and nothing committed. The selection was the
first option, marked "(Recommended)" by the orchestrator; selecting it is the developer's ruling. No
free-text note was given.

**Context.** `$SP/44-10-tokens.txt` printed `ADDED_LINES 10` and `NEW_TOKENS ['CR44']`. The token
comes from the docstring wording that 44-10 step 3 asks for ("(D44-08, CR44-01)"). RED evidence is in
`$SP/44-10-red.txt` (`2 failed in 0.84s`). The GREEN edit and the appended tests were uncommitted at
the time of asking (porcelain 270). `$SP` =
`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/8ecafd3a-2725-4cf0-9f58-ed8b72df3aae/scratchpad`.

**Question (verbatim):** The 44-10 executor stopped at an S15 stop, which is correct: the plan
contradicts itself. Step 3 tells it to cite '(D44-08, CR44-01)' in `_finishable`'s docstring, but step
4's token check must print NEW_TOKENS [], and 'CR44' appears nowhere in run_service_entry.py at HEAD.
The check prints NEW_TOKENS ['CR44']. That check exists because a new spec-like token in src can
reclassify a DEMO-0 component. Everything else matched the plan: both new tests failed RED on real
assertions (2 failed: the run sealed RUN_OPENED with exit 0, then the next call gave exit 33), the
GREEN edit is in, and ruff is clean. Nothing is committed, and the two edits are uncommitted with
backups in the scratchpad. How should it proceed?

**Options offered:**
- "Drop CR44-01 from docstring (Recommended)": The docstring cites (D44-08) only. The executor resumes
  at step 4, which should then print NEW_TOKENS [], and finishes the plan unchanged otherwise. The
  deviation from step 3's wording is disclosed in the SUMMARY, citing this ruling. No DEMO-0 sweep.
- "Keep CR44, run DEMO-0 sweep": The docstring keeps (D44-08, CR44-01). The DEMO-0 sweep (about 2 h,
  background) runs and must show only the expected ids before 44-10 is closed.
- "Keep CR44, rule harmless": The docstring keeps CR44-01, the token is accepted as docstring-only with
  no sweep, and this is disclosed.

**Selection (verbatim):** "Drop CR44-01 from docstring (Recommended)"

**Scope.**
- Rules: the src docstring cites `(D44-08)` only, and the plan otherwise proceeds unchanged from step
  4.
- Does not rule: the wording of the test banner or test docstrings. The token check covers only
  `run_service_entry.py`.

# Dispositions of the Warning and Info findings (R44-27..R44-42)

Source: the orchestrator's own AskUserQuestion, four calls of four questions each, asked on
2026-10-27/28 after the gap-closure re-review `44-REVIEW-GAPCLOSURE.md` was committed alone at
`5c8ddbf283`. R44-25 required these to be asked separately. Each question had its own options, and
the option the orchestrator marked "(Recommended)" was listed first; every selection below was that
first option. No free-text note was given. The question texts below are verbatim. Each option's
description is shortened to its label except where it carries the substance of the ruling.

Common option descriptions:
- "Fix in gap plan": include the item in a Phase 44 gap plan.
- "Accept with rationale": no change; recorded as accepted.
- "Defer to tech debt": no change in Phase 44; carried as an open item.

## R44-27, header "WR44-01" (verbatim)

**Question:** WR44-01 (Phase 44 review, Warning): an uncoded exception on a recovery path (a demo3
KeyError or OSError, or a ValueError from terminal_record_for) escapes run(). The command prints no
envelope, exits outside the exit-code table, and the consumed run stays unsealed on every later call.
The suggested fix: on VERIFY_PACKAGE_THEN_SEAL, treat any uncoded rebuild exception as FAILED
interrupted. What should happen to WR44-01?

**Options:** "Fix in gap plan (Recommended)" (include it in a Phase 44 gap plan, with a test that
plants the exception and has an in-memory disarm leg) / "Accept with rationale" / "Defer to tech debt"

**Selection (verbatim):** "Fix in gap plan (Recommended)"

## R44-28, header "WR44-02" (verbatim)

**Question:** WR44-02 (Phase 44 review, Warning): on RESUME, an unreadable or wrong --fixture-dir makes
`_acceptance_digest` return None. That is replaced by 64 zeros and read as a changed corpus binding,
so the run is sealed BLOCKED for good. A fresh run with the same mistake exits 35 and writes nothing.
The suggested fix: when the digest is None on RESUME, return the exit-35 refusal with nothing written.
What should happen to WR44-02?

**Options:** "Fix in gap plan (Recommended)" (with a test of the unreadable fixture-dir on resume) /
"Accept with rationale" / "Defer to tech debt"

**Selection (verbatim):** "Fix in gap plan (Recommended)"

## R44-29, header "WR44-03" (verbatim)

**Question:** WR44-03 (Phase 44 review, Warning): when VERIFY_PACKAGE_THEN_SEAL cannot reproduce the
stored package from today's inputs, it seals FAILED beside a package that may be valid. The reviewer
says this contradicts the literal text of D44-14, and per R44-13 every later duplicate then exits 33.
The suggested fix: tell 'inputs don't bind to the manifest' apart from 'bytes differ'. This touches a
ruled decision (D44-14/R44-13), so a fix may need its own design ruling. What should happen to
WR44-03?

**Options:** "Defer to tech debt (Recommended)" (no change in Phase 44; carried as an open item,
because the fix needs a design ruling on D44-14/R44-13 first) / "Fix in gap plan" / "Accept with
rationale"

**Selection (verbatim):** "Defer to tech debt (Recommended)"

## R44-30, header "WR44-04" (verbatim)

**Question:** WR44-04 (Phase 44 review, Warning): the crash matrix's 'no second consumption' invariant
cannot fail. Ledger files are keyed by authorization id and every row uses one id, so the ledger
count is at most 1 by construction, and the planted value ledger=2 is one the real system cannot
produce. The suggested fix (test only): count `*-CONSUMED.json` events in the run log instead. What
should happen to WR44-04?

**Options:** "Fix in gap plan (Recommended)" (test-only: measure consumption from the run log, with a
planted control that the real system can produce) / "Accept with rationale" / "Defer to tech debt"

**Selection (verbatim):** "Fix in gap plan (Recommended)"

## R44-31, header "WR44-05" (verbatim)

**Question:** WR44-05 (Phase 44 review, Warning): the crash-matrix completeness test derives its
required write boundaries from one clean SEALED run plus one refused request. The publishes made by
BLOCKED seals, FAILED seals and the recovery seals have no rows, so a new write on those paths would
go unnoticed. The suggested fix (test only): extend the observed set with at least one BLOCKED-seal
run and one recovery seal. What should happen to WR44-05?

**Options:** "Fix in gap plan (Recommended)" (test-only: add the BLOCKED and recovery-seal publish
paths to the completeness check, with the new rows written by hand) / "Accept with rationale" /
"Defer to tech debt"

**Selection (verbatim):** "Fix in gap plan (Recommended)"

## R44-32, header "WR44-06" (verbatim)

**Question:** WR44-06 (Phase 44 review, Warning): this follows from R44-08. An authorization consumed
before Phase 44 never enters the ledger, so a different request can consume it again. The only threat
row the reviewer found, T-44-19, covers resuming the legacy run, not reuse by another request. The
reviewer advises against changing code against R44-08 and suggests an `accept` threat row naming this
residual risk. What should happen to WR44-06?

**Options:** "Accept with rationale (Recommended)" (no code change; a threat row with disposition
accept, naming legacy-consumed reuse by a different request, is added to the Phase 44 verification
and security record, with R44-08 as the rationale) / "Fix in gap plan" / "Defer to tech debt"

**Selection (verbatim):** "Accept with rationale (Recommended)"

## R44-33, header "WR44-07" (verbatim)

**Question:** WR44-07 (Phase 44 review, Warning): the ledger record's `manifest_sha256` is written but
never checked on read. Whether a record is 'this run's record' is decided from `run_id` alone, so a
record with the right run_id and a wrong manifest digest is trusted. The suggested fix: in
`_on_disk_state`, classify such a record as not intact. What should happen to WR44-07?

**Options:** "Fix in gap plan (Recommended)" (with a test that plants a mismatched manifest_sha256 and
has an in-memory disarm leg) / "Accept with rationale" / "Defer to tech debt"

**Selection (verbatim):** "Fix in gap plan (Recommended)"

## R44-34, header "WR44-08" (verbatim)

**Question:** WR44-08 (Phase 44 review, Warning, also flagged at 44-09): two 'What this proves' test
docstrings now state false claims. tests/test_run_service_command.py:19-20 says it 'passes an empty
frozenset', and tests/test_run_service_duplicate.py:22-23 says the duplicate is 'still handed to the
Phase 43 fresh path'. The suggested fix: rewrite both bullets to cite D44-03/D44-05/D44-17 and
D44-09..14. Docstring-only. What should happen to WR44-08?

**Options:** "Fix in gap plan (Recommended)" (docstring-only edit to the two test files; no assertion
changes) / "Accept with rationale" / "Defer to tech debt"

**Selection (verbatim):** "Fix in gap plan (Recommended)"

## R44-35, header "WR44-09" (verbatim)

**Question:** WR44-09 (Phase 44 review, Warning): the identity test's 'load-bearing' control (44-01)
disarms a helper defined in the test file and checks a wrapper that nothing else uses, so it cannot
catch a regression in production identity code. The suggested fix (test only): point the stability
claim at the end-to-end leg, and either drop the wrapper-disarm test or make it disarm the production
function. What should happen to WR44-09?

**Options:** "Fix in gap plan (Recommended)" (test-only: the disarm targets the production identity
function, additively; any change to an existing assertion comes back to the developer first) /
"Accept with rationale" / "Defer to tech debt"

**Selection (verbatim):** "Fix in gap plan (Recommended)"

## R44-36, header "GC44-01" (verbatim)

**Question:** GC44-01 (gap-closure re-review of the CR44-01 fix, Warning): the package-digest condition
now exists as two pasted copies, in `_on_disk_state` (:729-732) and `_finishable` (:766-770). No test
asserts they agree, and CR44-01 was exactly this kind of drift between the two. The suggested fix: one
shared helper both call, or an equivalence test across the FINISH_SEAL fixtures. What should happen to
GC44-01?

**Options:** "Fix in gap plan (Recommended)" (the planner picks the shared helper or the equivalence
test, either one with a test that fails if the copies diverge) / "Accept with rationale" / "Defer to
tech debt"

**Selection (verbatim):** "Fix in gap plan (Recommended)"

## R44-37, header "IN44-01" (verbatim)

**Question:** IN44-01 (Phase 44 review, Info): the crash matrix's `action` column is predicted from the
residue, not observed from what the entry actually dispatched, so a mis-routed action that happens to
produce the same outcome would pass. The suggested fix (test only): record the dispatched action
through a counting wrapper over `recovery.decide`. What should happen to IN44-01?

**Options:** "Fix in gap plan (Recommended)" (test-only, in the same gap plan as WR44-04/05, which
already touches the crash matrix) / "Accept with rationale" / "Defer to tech debt"

**Selection (verbatim):** "Fix in gap plan (Recommended)"

## R44-38, header "IN44-02" (verbatim)

**Question:** IN44-02 (Phase 44 review, Info): `read_consumption` and `read_consumed_ids` disagree about
a non-regular entry, such as a directory, at the ledger path. Either way the outcome is still a
refusal. The suggested fix: refuse with STORE_LEDGER_NOT_INTACT when the path exists but is not a file.
What should happen to IN44-02?

**Options:** "Accept with rationale (Recommended)" (no change; both readers already refuse, so nothing
fails open, and that is recorded) / "Fix in gap plan" / "Defer to tech debt"

**Selection (verbatim):** "Accept with rationale (Recommended)"

## R44-39, header "IN44-03" (verbatim)

**Question:** IN44-03 (Phase 44 review, Info): run_service_entry calls private (underscore) helpers of
other modules, such as chain._canonical_document and store._publish_exclusive. This is a style and
coupling issue with no behavior defect, and tests also rebind some of them by name. What should happen
to IN44-03?

**Options:** "Accept with rationale (Recommended)" (no change; renaming would churn names that tests and
gates pin by identity; recorded as known) / "Defer to tech debt" / "Fix in gap plan"

**Selection (verbatim):** "Accept with rationale (Recommended)"

## R44-40, header "IN44-04..06" (verbatim)

**Question:** IN44-04, IN44-05 and IN44-06 (Phase 44 review, Info) are, per the reviewer, already
covered by existing rulings: resume writes VALIDATED/AUTHORIZED at the resume instant before
re-checking the authorization (R44-09); the first clause of LEDGER_LIMITATION is false for ledgered
runs (R44-02); the schema accepts a cause on a non-caused BLOCKED code (R44-11). What should happen to
these three?

**Options:** "Record as ruled (Recommended)" (no change; each is recorded in the disposition table as
covered by its cited ruling: R44-09, R44-02, R44-11) / "Defer to tech debt" / "Ask me about each"

**Selection (verbatim):** "Record as ruled (Recommended)"

## R44-41, header "GC44-02" (verbatim)

**Question:** GC44-02 (re-review, Info): in the fixed `_finishable`, the `record is not None` check is
unreachable as a refusal once `seal_problems == ()`. It is harmless defense-in-depth, but no test can
make it load-bearing. What should happen to GC44-02?

**Options:** "Accept with rationale (Recommended)" (no change; kept as defense-in-depth and recorded;
if GC44-01 is fixed with a shared helper, this falls away with it) / "Fold into GC44-01 fix" / "Defer
to tech debt"

**Selection (verbatim):** "Accept with rationale (Recommended)"

## R44-42, header "GC44-03" (verbatim)

**Question:** GC44-03 (re-review, Info): the 44-10 commit dropped the resume-test estimate in
tests/suite_estimates.json from 17.76 s to 8.23 s while the test count rose from 31 to 33. That is a
measurement under one set of machine conditions, and shards run close to their 3600 s bound. What
should happen to GC44-03?

**Options:** "Accept with rationale (Recommended)" (no change; the estimate came from a fresh
single-file measurement per the plan, it is small next to the shard margin, and that is recorded) /
"Fix in gap plan" / "Defer to tech debt"

**Selection (verbatim):** "Accept with rationale (Recommended)"

## Disposition table (derived from the selections above; adds nothing)

| Finding | Ruling | Disposition |
|---|---|---|
| CR44-01 | R44-25 | Fixed: 44-10, `024fe80430`; re-review `5c8ddbf283` |
| WR44-01 | R44-27 | Fix in gap plan |
| WR44-02 | R44-28 | Fix in gap plan |
| WR44-03 | R44-29 | Deferred to tech debt (needs a design ruling on D44-14/R44-13) |
| WR44-04 | R44-30 | Fix in gap plan (test only) |
| WR44-05 | R44-31 | Fix in gap plan (test only) |
| WR44-06 | R44-32 | Accepted; threat row with disposition accept, R44-08 rationale |
| WR44-07 | R44-33 | Fix in gap plan |
| WR44-08 | R44-34 | Fix in gap plan (docstrings only) |
| WR44-09 | R44-35 | Fix in gap plan (test only; additive) |
| GC44-01 | R44-36 | Fix in gap plan |
| IN44-01 | R44-37 | Fix in gap plan (test only) |
| IN44-02 | R44-38 | Accepted |
| IN44-03 | R44-39 | Accepted |
| IN44-04..06 | R44-40 | Covered by R44-09, R44-02, R44-11 |
| GC44-02 | R44-41 | Accepted |
| GC44-03 | R44-42 | Accepted |

**Scope.** These rulings choose dispositions only. They do not rule how the fix items are split
across gap plans, the method of any fix beyond what an option description states, or the regression
gate.

# 44-11 Task 1 checkpoint rulings (R44-43, R44-44)

Source: the orchestrator's own AskUserQuestion, one call of two questions, asked after the gap plans
44-11..44-13 were committed at `c1a0911f5d` and before any 44-11 executor was dispatched. This
performs 44-11 Task 1 (`checkpoint:decision`, `gate="blocking"`). The planner's option ids and the
substance of its option text were carried into the labels and descriptions. In both questions the
selection was the first option, which the orchestrator described as the planner's recommendation;
selecting it is the developer's ruling. No free-text note was given. Each ruling answers only its own
question.

## R44-43, header "44-11 Q1" (verbatim)

**Question:** 44-11 checkpoint Q1 (WR44-01, R44-27): on VERIFY_PACKAGE_THEN_SEAL, an uncoded error can
escape run() and leave the consumed run unsealed on every later call. The sources are the rebuild (a
demo3 KeyError, OSError or TypeError), the byte comparison (a TypeError from record_bytes) and the
SEALED record build (a ValueError from terminal_record_for). The decisions conflict: D44-14 seals a
byte mismatch FAILED 'interrupted', and R43-04 seals any uncoded error after CONSUMED as
SVC_RUN_RAISED_UNEXPECTEDLY. A second `except Exception` would break the pinned
`handler_profile(ENTRY) == {"exception": 1, ...}` at tests/test_run_service_entry_gates.py:544. Every
FAILED option also widens the deferred WR44-03 surface (FAILED beside a package that may be valid).
What should the guarded step do?

**Options offered:**
- "q1-a: FAILED interrupted, 2nd handler": Planner's recommendation. Matches D44-14's literal outcome
  and the R44-27 question text, with one reason code on the path, the same as a demo3 refusal. Re-pins
  the gate's "exception": 1 to 2 and rewords _run_opened's 'one handler' docstring.
- "q1-b: FAILED RAISED_UNEXPECTEDLY": Matches R43-04's code for any uncoded error after CONSUMED, so a
  raise is told apart from a mismatch. The same gate re-pin (1 to 2) and docstring change; a second
  FAILED reason on this path.
- "q1-c: interrupted, named classes": Catch only (KeyError, OSError, TypeError, ValueError) as FAILED
  interrupted. No new Exception handler, so the gate assertion and the docstring stay. Other classes,
  such as AttributeError or RecursionError, still escape, as an accepted residual pinned by a test leg.
- "q1-d: stop, re-discuss w/ WR44-03": Keeps the deferred D44-14/R44-13 design question whole. WR44-01
  stays open, 44-11 Task 3 is skipped, and gate (a) pre-registers 678.

**Selection (verbatim):** "q1-a: FAILED interrupted, 2nd handler"

**Scope.** This ruling selects option q1-a of 44-11 Task 1 Q1, including the change of the single
literal `"exception": 1` to `2` in `tests/test_run_service_entry_gates.py` and the rewording of the
`_run_opened` docstring that the option names. It does not authorize any other change to an existing
assertion.

## R44-44, header "44-11 Q2" (verbatim)

**Question:** 44-11 checkpoint Q2 (WR44-07, R44-33): a ledger record names this run, but its
manifest_sha256 differs from the stored manifest's sha256. The plan classifies it as not intact, exits
33 and writes nothing. The check runs in _on_disk_state, so it applies to every action, including an
intact sealed duplicate, which would then answer 33. Which reason code does it carry?

**Options offered:**
- "q2-a: STORE_LEDGER_NOT_INTACT": Planner's recommendation. The ledger's own store code (D44-03,
  D44-19, read_consumption). Raised as a store refusal, which _existing_run already answers as
  RUN_EXISTS with the run id, exit 33. Cost: a second store code for 'this run is not intact'.
- "q2-b: STORE_LOG_NOT_INTACT": D44-08's envelope, as the review worded it, reached through
  recovery.decide's domain check (REFUSE_NOT_INTACT). Cost: the reason no longer says which file is
  wrong, and it relies on the domain check rather than a row.

**Selection (verbatim):** "q2-a: STORE_LEDGER_NOT_INTACT"

**Scope.** This ruling selects option q2-a of 44-11 Task 1 Q2 and nothing else.

# 44-11 gate (a) stop rulings (R44-45, R44-46)

Source: the orchestrator's own AskUserQuestion, one call of two questions, after the 44-11 executor
stopped at Task 4 gate (a) with HEAD `f2dab219dd` (fix commits `14316ecdf2`, `f2dab219dd`) and
porcelain 268. Gate (a) read `1 failed, 679 passed in 316.66s (0:05:16)`
(`$SP/44-11-gate-a.txt`); the failure is
`tests/test_run_service_ledger.py::test_the_shared_tail_keeps_one_exception_handler`. In both
questions the selection was the first option, marked "(Recommended)" by the orchestrator; selecting
it is the developer's ruling. No free-text note was given. Each ruling answers only its own question.

## R44-45, header "DS-18 pin" (verbatim)

**Question:** 44-11 stopped at gate (a): `1 failed, 679 passed` against the pre-registered 680. Your
q1-a ruling (R44-43) added the second `except Exception` handler (`_verified_rebuild`), as authorized.
But a second pinned assertion counts handlers across the whole module:
tests/test_run_service_ledger.py:635 `assert len(_exception_handlers(tree)) == 1` (44-05, 30299caff8),
which now reads 2. R44-43 named only the entry_gates.py:544 pin. The test's other two assertions still
hold: `_run_opened` has exactly 1 handler and `run` has none. Both fix commits (14316ecdf2, f2dab219dd)
are in; nothing else ran yet. How should it proceed?

**Options offered:**
- "Re-pin :635 from 1 to 2 (Recommended)": Authorize changing that single literal 1 to 2, the same
  re-pin q1-a already made at entry_gates.py:544. Lines 636-637 are unchanged. The executor resumes:
  re-runs gate (a) (expects 680), then the DEMO-0 sweep, the purity node and the SUMMARY.
- "Re-rule Q1 as q1-c": Switch to catching only named classes with no second handler: f2dab219dd's
  handler and its entry-gate re-pin are reverted by hand and Task 3 is re-done. Other exception classes
  still escape, as an accepted residual.
- "Stop and re-plan 44-11": Pause 44-11 with both commits in place, and have the plan corrected first
  (including a full search for every pin the change touches).

**Selection (verbatim):** "Re-pin :635 from 1 to 2 (Recommended)"

**Scope.** This authorizes only the change of the single literal `1` to `2` in
`tests/test_run_service_ledger.py:635`. No other existing assertion may change.

## R44-46, header "Stale :10" (verbatim)

**Question:** The 44-11 executor also disclosed two now-stale docstrings in
tests/test_run_service_crash_matrix.py (:10 and :229), which still say 'the entry's single `except
Exception`'. Neither 44-11 nor any ruling authorizes editing them. Plan 44-12 edits that same file
next. What should happen to them?

**Options offered:**
- "Fold into 44-12 (Recommended)": 44-12's executor rewords both docstrings line-neutrally, docstring
  only, with no assertion change, and discloses it citing this ruling.
- "Defer to tech debt": Leave them; carry as an open item.
- "Accept as known": Leave them; record as known, no follow-up.

**Selection (verbatim):** "Fold into 44-12 (Recommended)"

**Scope.** This authorizes 44-12's executor to reword the two docstrings at
`tests/test_run_service_crash_matrix.py:10` and `:229`, line-neutrally and docstring-only, and nothing
else.


# Gap-closure re-review rulings (R44-47..R44-50)

Source: the orchestrator's own AskUserQuestion, one call of four questions, on 2026-10-28. It was
asked after the deep re-review of gap plans 44-11..44-13 was committed alone at `c0c9b5d398`
(`44-REVIEW-GAPCLOSURE-2.md`, GR44-01..06: 0 Critical, 2 Warning, 4 Info). HEAD was `c0c9b5d398` and
porcelain 268. No option was marked "(Recommended)". No free-text note was given. Each ruling answers
only its own question.

## R44-47, header "GR44-01" (verbatim)

**Question:** GR44-01 (Warning): 44-12's new recovery-row table covers only two recovery paths
(resume-drift BLOCKED and SEAL_FAILED_INTERRUPTED). The reviewer made the VERIFY_PACKAGE_THEN_SEAL
seal (the only recovery path that writes SEALED) publish an extra phantom.json in memory, and every
completeness test stayed green. The planner had set the other paths aside in threat row T-44-53c as
'accept', which you never ruled. What should happen?

**Options offered:**
- "Gap plan: add VERIFY seal rows": Another test-only gap plan (44-14) adds rows and completeness for
  the VERIFY_PACKAGE_THEN_SEAL seal path, with a phantom-publish control. Additive; about 1-2 h with
  gates.
- "Gap plan: all uncovered paths": 44-14 covers VERIFY_PACKAGE_THEN_SEAL plus the other T-44-53c paths
  (input-check / resume-auth / ledger-race BLOCKED seals, SEAL_BLOCKED_SPENT). Larger plan.
- "Accept T-44-53c, defer": Rule T-44-53c's accept as yours, record WR44-05 as partly closed, and
  carry the uncovered paths as tech debt. 44-12-SUMMARY's 'closed' gets a disclosure.

**Selection (verbatim):** "Gap plan: add VERIFY seal rows"

**Scope.** This authorizes a test-only gap plan 44-14 that adds rows and completeness for the
VERIFY_PACKAGE_THEN_SEAL seal path, with a phantom-publish control, additively. It does not rule on
the other paths T-44-53c names (input-check, resume-authorization and ledger-race BLOCKED seals,
SEAL_BLOCKED_SPENT). Those remain covered only by the planner's unruled accept row; they have not
been ruled.

## R44-48, header "GR44-02" (verbatim)

**Question:** GR44-02 (Warning): after the R44-45 re-pin, the handler-count gates say there are 2
`except Exception` handlers but not where the second one is. Moving it to wrap all of
`_existing_run`'s recovery (scratch copy) kept both gates green. Fixing it means adding one assertion
(e.g. `_verified_rebuild` has exactly 1 handler), which R44-45 did not authorize. What should happen?

**Options offered:**
- "Add the location assertion": Authorize one added assertion in tests/test_run_service_ledger.py
  pinning `_verified_rebuild` to exactly 1 handler (no existing line changes), done in the same gap
  plan as GR44-01, or alone if there is none.
- "Accept as known": Record it; the module-wide count of 2 plus `_run_opened`==1 and `run`==0 stay as
  the only pins.
- "Defer to tech debt": Carry it as an open item.

**Selection (verbatim):** "Add the location assertion"

**Scope.** This authorizes one added assertion in `tests/test_run_service_ledger.py` pinning
`_verified_rebuild` to exactly 1 `except Exception` handler, in gap plan 44-14. No existing line
changes.

## R44-49, header "GR44 Info" (verbatim)

**Question:** Four Info findings remain: GR44-03 (RESUME reads the fixture digest twice; a read that
fails the second time permanently seals BLOCKED with the cause FIXTURE_CORPUS_SHA256 instead of
UNREADABLE; not a fail-open), GR44-04 (the old vacuous ledger checks still make their claims), GR44-05
(the old wrapper-disarm identity test and its 'load-bearing' bullet remain), and GR44-06 (the
crash-matrix header doesn't describe the 44-12 additions and says 44-09 is future work). How should
they be handled?

**Options offered:**
- "Accept all four as known": Record each in the rulings and the verification report; no code change.
- "Defer all four to tech debt": Carry them as open items for a later phase.
- "Fix GR44-06 docs only, accept rest": A line-neutral header docstring fix in the gap plan (if any),
  and the other three accepted as known.

**Selection (verbatim):** "Accept all four as known"

**Scope.** GR44-03, GR44-04, GR44-05 and GR44-06 are accepted as known, with no code change. They are
to be recorded in the verification report.

## R44-50, header "Full suite" (verbatim)

**Question:** Should the full regression suite (6 serial shards, about 5.5 h, in the background) run
before Phase 44 is verified and closed? Phase-subset gates so far: 727 passed; DEMO-0 sweep: only
expected failures.

**Options offered:**
- "Run it after any gap plan": Run the full suite once all of Phase 44's code is final, then run the
  verifier. Adds about 5.5 h.
- "Skip; close on subset gates": Close on gate (a) and the DEMO-0 sweep, and record that the full suite
  was not run for Phase 44.
- "Defer to milestone close": Run it once at the v6.0 milestone audit instead.

**Selection (verbatim):** "Run it after any gap plan"

**Scope.** The full suite runs once, after gap plan 44-14 is committed, and before gsd-verifier runs
for Phase 44.

# Verification gap ruling (R44-51)

Source: the orchestrator's own AskUserQuestion, one question, on 2026-10-29. It was asked after
`44-VERIFICATION.md` (gaps_found, 4/5, SC5 partial) was committed alone at `6e0a40a1a2`, and after the
governed full suite was recorded at `28a7a7a44c` (`44-FULL-SUITE.md`). HEAD was `6e0a40a1a2` and
porcelain 268. No option was marked "(Recommended)". No free-text note was given.

## R44-51, header "SC5 gap" (verbatim)

**Question:** Phase 44 verification came back gaps_found, 4/5 (committed at 6e0a40a1a2). SC5 is
partial. The crash matrix has no rows for these seal paths:
- the input-check, resume-authorization and ledger-race BLOCKED seals;
- SEAL_BLOCKED_SPENT;
- the FINISH_SEAL branch as its own source;
- the fresh FAILED seal.

A new publish on any of these paths would fail no completeness test. They rest only on the
planner-written accept rows T-44-53c and T-44-55c, which you have never ruled on; R44-47 covered only
the VERIFY_PACKAGE_THEN_SEAL rows. How should SC5 be closed?

**Options offered:**
- "Gap plan: all uncovered paths": A test-only gap plan, 44-15, adds rows and completeness checks for
  every listed seal path, each with a phantom-publish control, additively like 44-14. Then a review
  round, then a re-verify. The full suite was frozen at 424281070e, so you'd also need to rule on
  whether to run it again (about 3 h).
- "Accept the residual as yours": You accept the uncovered paths as known risk. The verification
  report records an override citing this ruling, and SC5 is marked passed with that override. No code
  change.
- "Defer to tech debt": SC5 stays partial and is carried as an open item beside WR44-03. Phase 44
  closes with gaps recorded, and nothing changes now.
- "Stop here; decide later": Leave Phase 44 open at gaps_found. ROADMAP.md and STATE.md stay
  untouched.

**Selection (verbatim):** "Gap plan: all uncovered paths"

**Scope.** This authorizes a test-only gap plan 44-15 that adds crash-matrix rows and completeness
checks, each with a phantom-publish control, additively, for the six seal paths the question lists.
It is followed by a review round and a re-verification. It does not rule on whether the full suite is
run again after 44-15; that is to be asked separately. It accepts nothing: T-44-53c and T-44-55c stay
unruled planner rows.

# Review round 3 rulings (R44-52..R44-55)

Source: the orchestrator's own AskUserQuestion, four questions in one call, on 2026-10-29. It was asked
after `44-REVIEW-GAPCLOSURE-3.md` (HR44-01..04: 0 Critical, 2 Warning, 2 Info) was committed alone at
`fb27abb5b3`. HEAD was `fb27abb5b3` and porcelain 268. No option was marked "(Recommended)". No
free-text note was given.

## R44-52, header "HR44 review" (verbatim)

**Question:** The deep review of gap plan 44-15 (44-REVIEW-GAPCLOSURE-3.md, fb27abb5b3) found 0
Critical, 2 Warning, 2 Info. The Warnings: HR44-01, the `spent` plant can't tell SEAL_BLOCKED_SPENT
from the resume-authorization seal, so threat row T-44-60's "that source only" claim has no test
behind it. HR44-02, `_unfault_and_check` checks only what its own remover reset, and the
assembly_changed and bound_changed faults leave the criteria file changed, so rows 63-66 and 71-74
run their next invocation over a changed tree. The Infos: HR44-03, FINISH_SEAL's completeness check
covers only its SEALED arm. HR44-04, no control shows a plant leaves sibling sources alone. How
should HR44-01..04 be disposed?

**Options offered:**
- "Fix all four (gap plan 44-16)": A test-only, additive gap plan 44-16 fixes HR44-01..04, followed by
  another review round. No src change.
- "Fix Warnings; accept Infos": 44-16 fixes HR44-01 and HR44-02 only. HR44-03 and HR44-04 are recorded
  as accepted known risk, citing this ruling.
- "Accept all four": No code change. All four are recorded as accepted known risk, citing this
  ruling, and re-verification can proceed.
- "Defer all four": Carried as open items beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix all four (gap plan 44-16)"

## R44-53, header "Extra paths" (verbatim)

**Question:** While planning 44-15, the planner found two more seal paths that have no crash-matrix
rows. Both sit only under its accept row T-44-66, which you have never ruled on: (a) the
FAILED-interrupted arm of VERIFY_PACKAGE_THEN_SEAL; (b) a resumed run (RESUME) continuing through
`_run_opened` to its seal. R44-51 named six paths and neither of these. How should these two paths
be handled?

**Options offered:**
- "Cover both in the next gap plan": Rows, completeness checks and phantom-publish controls for (a)
  and (b), additively, in the same test-only gap plan as any HR44 fixes (or a plan of their own if no
  HR44 fix is ruled).
- "Accept as known risk": T-44-66 stands as your accepted risk, citing this ruling. No code change.
- "Defer to tech debt": Recorded as an open item beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Cover both in the next gap plan"

## R44-54, header "Full suite" (verbatim)

**Question:** The governed six-shard full suite ran at 424281070e, before gap plan 44-15. Since then
44-15 has added test code only (tests/test_run_service_crash_matrix.py and its suite_estimates
entry). Gate (a) reads 789 passed and the crash matrix 143 passed. R44-51 left the rerun question
open. Should the governed full suite (about 3 h) run again before Phase 44 is re-verified?

**Options offered:**
- "Rerun after the last gap plan": Run it once, after any further gap plan (44-16) is committed and
  reviewed, and before re-verification. If no further gap plan is ruled, run it now.
- "Rerun now": Run it now on HEAD, and again after any further gap plan.
- "No rerun": Rely on gate (a) and the crash-matrix runs. The verification report records that the
  full suite predates 44-15, citing this ruling.

**Selection (verbatim):** "Rerun after the last gap plan"

## R44-55, header "Security rec" (verbatim)

**Question:** Ruling R44-32 accepted WR44-06 and names Phase 44's security record, but
44-SECURITY.md does not exist yet. 44-VERIFICATION.md points at it. What should happen with
44-SECURITY.md?

**Options offered:**
- "Create it before re-verify": Run gsd-secure-phase for Phase 44 (writes 44-SECURITY.md, recording
  the WR44-06 accept under R44-32) before the re-verification.
- "Create it after re-verify": Re-verify first, then run gsd-secure-phase before Phase 44 closes.
- "Record in verification only": No 44-SECURITY.md. The WR44-06 accept stays recorded in
  44-RULINGS-REVIEW.md and 44-VERIFICATION.md only.

**Selection (verbatim):** "Create it before re-verify"

**Scope.**
- R44-52 authorizes a test-only, additive gap plan 44-16 that fixes HR44-01..04, followed by a review
  round. It authorizes no src change. It accepts nothing.
- R44-53 adds to that same plan rows, completeness checks and phantom-publish controls for the two
  T-44-66 paths: (a) the FAILED-interrupted arm of VERIFY_PACKAGE_THEN_SEAL and (b) RESUME continuing
  through `_run_opened` to its seal. T-44-66 is not accepted by this ruling.
- R44-54 orders one governed full-suite run after 44-16 is committed and reviewed, before
  re-verification. If that review round leads to a further gap plan, this ruling does not say which
  plan is "the last"; that is to be asked if it arises.
- R44-55 orders gsd-secure-phase for Phase 44 to write 44-SECURITY.md before re-verification.
- None of these rules on T-44-53c, T-44-55c or T-44-59c, or on any finding a later review raises.

# Gap plan 44-16 checker ruling (R44-56)

Source: the orchestrator's own AskUserQuestion, one question, on 2026-10-29. It was asked after
gsd-plan-checker returned ISSUES FOUND (blocker B1) on the draft `44-16-PLAN.md`, which was then
uncommitted. HEAD was `9153751501`. The orchestrator first confirmed in
`tests/test_run_service_crash_matrix.py` (`recovery_row_problems`, :1389-1423) that "the run ends with
its final event" and `seal_problems == ()` are SC5 checks. No option was marked "(Recommended)". No
free-text note was given.

## R44-56, header "Rows 84-85" (verbatim)

**Question:** Gap plan 44-16 (draft, uncommitted) found a real SC5 counterexample in unchanged src. A
crash inside the FAILED-interrupted seal of VERIFY_PACKAGE_THEN_SEAL (rows 84-85: crash after
terminal.json, or before the final event) leaves a consumed run (ledger 1) that FINISH_SEAL refuses
on every later invocation: exit 33, STORE_LOG_NOT_INTACT, finding TERMINAL_RECORD_ORPHANED, and no
final event ever. That is "an accepted run without an outcome", which the crash matrix's own SC5
checks forbid. R44-13 (exit 33 accepted) named only a duplicate of a completed seal (row 86), so
nothing covers rows 84-85. The draft pins them by exempting them from the two SC5 checks; the
plan-checker blocked that framing. How should rows 84-85 be handled?

**Options offered:**
- "Pin as a named SC5 exception": 44-16 pins rows 84-85 as they behave today, in a separately named
  exception constant with its own test, and the plan and SUMMARY state SC5 is NOT met for them. SC5
  stays open for these two rows until you rule again before re-verification. No src change now.
- "Fix src in a further gap plan": A new src gap plan (44-17) makes recovery finish these runs with a
  final event. 44-16 leaves rows 84-85 out, or pins them as expected-to-change; 44-17 adds them as
  normal SC5 rows. R44-52 authorised test-only work, so this ruling authorises the src change. Adds a
  plan, a review round, and moves the full suite after 44-17.
- "Accept as known risk": Rows 84-85 are pinned and recorded as your accepted residual, citing this
  ruling. SC5 is marked passed with an override for these two rows.
- "Stop; decide later": Leave 44-16 uncommitted and unexecuted. Nothing else changes.

**Selection (verbatim):** "Pin as a named SC5 exception"

**Scope.** 44-16 pins rows 84-85 as unchanged src behaves today, in a separately named exception
constant with its own test, and the plan and its SUMMARY state that SC5 is not met for these two
rows. It accepts nothing and authorizes no src change. SC5 stays open for rows 84-85 until the
developer rules again, which must happen before Phase 44 is re-verified. Row 86 remains under R44-13.

# Review round 4 rulings (R44-57..R44-60)

Source: the orchestrator's own AskUserQuestion, four questions in one call, on 2026-10-29. It was asked
after `44-REVIEW-GAPCLOSURE-4.md` (JR44-01..06: 1 Critical, 2 Warning, 3 Info) was committed alone at
`6795456ed4`. HEAD was `6795456ed4` and porcelain 268. The orchestrator had confirmed JR44-01's
restore-then-compare order in `tests/test_run_service_crash_matrix.py:3603-3606` before asking. No
option was marked "(Recommended)". No free-text note was given.

## R44-57, header "JR44-01" (verbatim)

**Question:** JR44-01 (Critical), from the deep review of gap plan 44-16 (44-REVIEW-GAPCLOSURE-4.md,
6795456ed4). The restoring hook that was meant to fix HR44-02 (`_unfault_restore_and_check`,
tests/test_run_service_crash_matrix.py:3603-3606, also used by EXTRA_SEAL_TABLE at :4489-4490 and
repeated at :3801-3802) writes the snapshot back first and then asserts the tree equals the snapshot,
so that assertion cannot fail. Worse, it erases evidence: the reviewer's in-memory probe made the run
service write the criteria file and a stray file during the verify_failed sealing invocation, and
rows 83-86 and the completeness test still passed while the hook silently erased both paths. I
confirmed the restore-then-compare order in the code. The suggested fix is additive: a new hook that
compares the tree against what the fault is allowed to change BEFORE restoring, plus new table copies
and row tests that use it. How should JR44-01 be disposed?

**Options offered:**
- "Fix in gap plan 44-17": A test-only, additive gap plan 44-17 adds the compare-before-restore hook
  and new table copies and row tests that use it, with an in-memory RED leg showing a stray
  sealing-time write now fails. Then plan-checker, execution and another review round. No src change.
- "Accept as known risk": No code change. JR44-01 is recorded as your accepted residual, citing this
  ruling, and Phase 44 closes with it open.
- "Defer to tech debt": Carried as an open item beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix in gap plan 44-17"

## R44-58, header "JR44 Warn" (verbatim)

**Question:** Two Warnings from the same review (44-REVIEW-GAPCLOSURE-4.md). JR44-02: the seal
call-site pin (`test_every_seal_call_site_is_pinned_and_named`, :3346-3378 and :4674-4697) counts only
calls written `globals()["_seal"](...)` inside top-level functions, so a new seal call written bare,
via `globals().get`, in a class method or through an alias passes unnoticed (reviewer legs B1-B4).
JR44-03: `EXTRA_ACQUIRING_ROWS` (:4084, :4502-4503) is a third SC5 exemption (drops "SC5 acq_next"
for row 87 by prefix match) that no ruling names and no test pins; growing it goes unnoticed (legs
D10-D11). Its behaviour follows the precedent at :508 (acquisitions checked only after the ledger
record), but it contradicts the plan's claim that nothing else exempts a row. How should JR44-02 and
JR44-03 be disposed?

**Options offered:**
- "Fix both in 44-17": Same test-only, additive plan: a whole-module AST count that `_seal` appears
  only at its definition and the 14 pinned sites (plus a sweep of other src modules), and a pin of
  `EXTRA_ACQUIRING_ROWS == (87,)` with row 87's exact raw problem.
- "Fix JR44-03 only": Pin the third exemption in 44-17; JR44-02 is recorded as accepted known risk,
  citing this ruling.
- "Accept both": No code change. Both recorded as accepted known risk, citing this ruling.
- "Defer both": Carried as open items beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix both in 44-17"

## R44-59, header "JR44 Info" (verbatim)

**Question:** Three Infos from the same review (44-REVIEW-GAPCLOSURE-4.md). JR44-04: the HR44-02
module snapshot covers only `entry`, `store` and `fixture_run` (a never-undone rebinding of
`recovery.missing_accept_states` passed row 79), and the bound-file check is captured from the live
binding at fault time. JR44-05: a sibling `[]` check is implied by the equality asserted just before
it, and the ten earlier sited plants are never observed against the clean, recovery and VERIFY
sources. JR44-06: about 72 s of the crash matrix's new runtime repeats work (the crash matrix now
takes ~124 s). How should JR44-04, JR44-05 and JR44-06 be disposed?

**Options offered:**
- "Fix all three in 44-17": Additive: widen the snapshot to every run-service module and capture the
  bound-file check at import; add the missing sited-plant observations; any runtime trimming must be
  additive (no existing test removed or changed).
- "Fix JR44-04 and -05; accept -06": 44-17 fixes the snapshot and observation gaps; the runtime
  duplication is recorded as accepted, citing this ruling.
- "Accept all three": No code change. All three recorded as accepted known risk, citing this ruling.
- "Defer all three": Carried as open items beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix all three in 44-17"

## R44-60, header "Full suite" (verbatim)

**Question:** R44-54 ordered one governed full-suite run (about 3 h) after "the last gap plan", and
its scope said that if 44-16's review led to a further gap plan, which plan counts as last would be
asked. If you rule any JR44 fix above, a gap plan 44-17 follows. When should the full suite run?

**Options offered:**
- "After 44-17 and its review": The full suite runs once, after 44-17 is executed and its review
  round is done (and after any plan that review leads to, asked again if it arises), before
  gsd-secure-phase and re-verification. If no 44-17 is ruled, run it now on HEAD.
- "Now, and again after 44-17": Run it now on HEAD 6795456ed4, then again after 44-17 and its review.
- "Now only": Run it now on HEAD; 44-17 is covered by gate (a) and the crash-matrix runs, and the
  verification report records that the full suite predates 44-17, citing this ruling.

**Selection (verbatim):** "After 44-17 and its review"

**Scope.**
- R44-57, R44-58 and R44-59 authorize one test-only, additive gap plan 44-17 that fixes JR44-01
  through JR44-06 as their selected options describe, followed by plan-checker, execution and a
  review round. No src change. Nothing is accepted.
- JR44-06's runtime trimming must be additive: no existing test is removed or changed. If no sound
  additive trim exists, that is reported, not worked around.
- R44-60: the governed full suite runs once after 44-17 and its review round, before gsd-secure-phase
  (R44-55) and re-verification. If that review leads to a further plan, which plan is last is to be
  asked again.
- Unchanged: R44-56 (rows 84-85, SC5 not met, a new ruling needed before re-verification); T-44-53c,
  T-44-55c, T-44-59c and T-44-66 stay unruled.

# Review round 5 rulings (R44-61..R44-64)

Source: the orchestrator's own AskUserQuestion, four questions in one call, on 2026-10-29. It was asked
after `44-REVIEW-GAPCLOSURE-5.md` (KR44-01..08: 0 Critical, 3 Warning, 5 Info) was committed alone at
`8e4490374a`. HEAD was `8e4490374a` and porcelain 268. No option was marked "(Recommended)". No
free-text note was given.

## R44-61, header "KR44 Warn" (verbatim)

**Question:** The deep review of gap plan 44-17 (44-REVIEW-GAPCLOSURE-5.md, 8e4490374a) found 0
Critical, 3 Warning, 5 Info; JR44-01's tautology is confirmed gone. The Warnings: KR44-01, the
bound-file check "captured at import" (`REAL_BOUND_FILES_UNCHANGED`, crash matrix :4830/:4940) still
reaches four live globals at call time, so a pre-fault stand-in for `_bound_files_pinned` or
`_RUN_BOUND_FILE_CHECKS` passes over a changed tree (JR44-04 closed for one name only). KR44-02, five
one-line `_seal` spellings (bytes key, exec of a literal, .lower(), f-string key, getattr/__dict__ in
other modules) pass both new JR44-02 tests; the entry module has one non-constant globals() key and no
getattr/exec/eval, so an allowlist check would close it. KR44-03, the shard-ceiling projection
(44-17-shard-ceiling.py) subtracts today's 125.55 s from a shard-6 figure recorded before the crash
matrix file existed; the conclusion still holds on sound figures (2163.53 s < 3600), and R44-60's full
suite is the real measurement. How should KR44-01, -02 and -03 be disposed?

**Options offered:**
- "Fix all three in 44-18": A test-only, additive gap plan 44-18: snapshot and identity-check the
  bound-file chain's globals, add an allowlist check for dynamic name access in the entry module and
  src sweep, and a corrected shard projection. Then plan-checker, execution and another review round.
  No src change.
- "Fix KR44-01 and -02; accept -03": 44-18 fixes the two test-strength warnings; KR44-03 is recorded as
  accepted, citing this ruling, because R44-60's governed full suite measures the shards directly.
- "Accept all three": No code change. All three recorded as accepted known risk, citing this ruling;
  proceed to the full suite.
- "Defer all three": Carried as open items beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix all three in 44-18"

## R44-62, header "KR44 Info" (verbatim)

**Question:** Five Infos from the same review (44-REVIEW-GAPCLOSURE-5.md). KR44-04: an empty directory
created during sealing is neither seen nor restored (and next-invocation writes stay unchecked, already
disclosed). KR44-05: the wide snapshot compares module bindings by identity only, so an in-place
mutation (e.g. popping from `entry.PINNED_BOUND_FILE_SHA256S`) or a leak in a module the run service
calls into passes. KR44-06: the 9-node entitlement test repeats the hook's measurement, and one line
runs after the restore. KR44-07: the 44-17 SUMMARY's claim that caching starts is "unsound" is wrong (it
is excluded by R44-59's scope, not soundness). KR44-08: blind spot I-2 is narrower than the SUMMARY
states. How should KR44-04..08 be disposed?

**Options offered:**
- "Fix all five in 44-18": Additive: directories in the tree snapshot, value/content snapshot of
  mutable module state, a pre-restore measurement for the entitlement test, and corrections of record
  for KR44-07/-08 in the 44-18 SUMMARY.
- "Fix -04 and -05; record -06..-08": 44-18 fixes the two coverage gaps; KR44-06..08 are recorded as
  corrections of record in the 44-18 SUMMARY, citing this ruling, with no code change for them.
- "Accept all five": No code change. All five recorded as accepted, citing this ruling.
- "Defer all five": Carried as open items beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix all five in 44-18"

## R44-63, header "JR44-05 rows" (verbatim)

**Question:** JR44-05 open question (raised by the 44-17 planner and checker, recorded in
44-17-SUMMARY.md). 44-17 added observations showing each of the ten earlier sited plants leaves the
clean, recovery and VERIFY sources' publish observations unchanged. It does not drive the crash-matrix
rows themselves (each row's next invocation and SC5 checks) under each plant. Should rows also be
driven under each plant?

**Options offered:**
- "No; observations suffice": The publish observations under each plant are the completeness evidence;
  driving every row under every plant is not required. Recorded citing this ruling.
- "Yes, in 44-18": 44-18 also drives the rows of each sibling table under each sited plant and asserts
  row problems are unchanged. Adds substantial runtime to the crash matrix.
- "Defer": Carried as an open item beside WR44-03.

**Selection (verbatim):** "No; observations suffice"

## R44-64, header "Full suite" (verbatim)

**Question:** R44-60 ordered the governed full suite (about 3 h) once after 44-17 and its review, and
said that if that review led to a further plan, which plan counts as last would be asked again. If you
rule any fix above, a gap plan 44-18 follows. When should the full suite run?

**Options offered:**
- "After 44-18 and its review": Run it once after 44-18 is executed and reviewed (asked again if that
  review leads to yet another plan), before gsd-secure-phase and re-verification. If no 44-18 is ruled,
  run it now on HEAD.
- "Now, and again after 44-18": Run it now on HEAD 8e4490374a, then again after 44-18 and its review.
- "Now only": Run it now on HEAD; any 44-18 is covered by gate (a) and crash-matrix runs, and the
  verification report records that the full suite predates 44-18, citing this ruling.

**Selection (verbatim):** "After 44-18 and its review"

**Scope.**
- R44-61 and R44-62 authorize one test-only, additive gap plan 44-18 that fixes KR44-01 through KR44-08
  as the selected options describe (KR44-07 and KR44-08 as corrections of record in the 44-18 SUMMARY),
  followed by plan-checker, execution and a review round. No src change. Nothing is accepted.
- R44-63 settles JR44-05's open question: the publish observations under each sited plant suffice;
  rows are not driven under each plant.
- R44-64: the governed full suite runs once after 44-18 and its review round, before gsd-secure-phase
  (R44-55) and re-verification. If that review leads to a further plan, which plan is last is to be
  asked again.
- Unchanged: R44-56 (rows 84-85, SC5 not met, a new ruling needed before re-verification); T-44-53c,
  T-44-55c, T-44-59c and T-44-66 stay unruled.

# Gap plan 44-18 checker ruling (R44-65)

Source: the orchestrator's own AskUserQuestion, one question, on 2026-10-29. It was asked after
gsd-plan-checker returned ISSUES FOUND (0 blockers, 4 warnings) on the draft `44-18-PLAN.md`, which was
then uncommitted; warning W3 said I-3 / K7 is undisposed and needs a developer ruling. HEAD was
`fd8d9132ba`. No option was marked "(Recommended)". No free-text note was given.

## R44-65, header "I-3 writes" (verbatim)

**Question:** Gap plan 44-18 (draft, uncommitted) leaves one item undisposed: I-3 / probe K7. The
checked hook (44-17) measures the case tree only around the SEALING invocation; a stray src write to
the case repository during the NEXT invocation (the recovery/duplicate run each crash-matrix row
drives) is checked by nothing. Your R44-62 question mentioned it only in parentheses as "already
disclosed" and its selected option named only directories, so it is neither fixed nor accepted; the
plan-checker says it cannot reach phase close undisposed. How should next-invocation writes be handled?

**Options offered:**
- "Fix in 44-18": Add to the same test-only, additive plan: a checked copy of drive_seal_row that
  measures the case tree around the next invocation against an empty entitlement (nothing may change),
  with new row tests using it and an in-memory RED leg (K7) that now fails. Adds runtime and nodes.
- "Accept as known risk": No code change. Recorded as your accepted residual, citing this ruling.
- "Carry as open item": Recorded as an open item beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix in 44-18"

**Scope.** 44-18 also adds, test-only and additively, a checked copy of `drive_seal_row` that measures
the case tree around the next invocation against an empty entitlement, new row tests that use it, and
an in-memory RED leg (K7) that now fails. No src change. Nothing is accepted. R44-64 (full suite after
44-18 and its review) and R44-56 are unchanged.

# Gap plan 44-18 revision ruling (R44-66)

Source: the orchestrator's own AskUserQuestion, one question, on 2026-10-29. It was asked after the
planner's R44-65 revision of the draft `44-18-PLAN.md` (still uncommitted) reported that rows 1-44 are
not reached by the checked `drive_seal_row` copy. HEAD was `8a1d9b9cab`. No option was marked
"(Recommended)". No free-text note was given.

## R44-66, header "Rows 1-44" (verbatim)

**Question:** R44-65 ("Fix in 44-18") is now in the revised 44-18 draft as a checked copy of
drive_seal_row that requires the case tree (files and directories) to be unchanged around the next
invocation, covering all 60 rows drive_seal_row serves (SEAL 45-62, FRESH_FAILED 63-82, EXTRA 83-104),
with the K7 leg now failing. Rows 1-44 (the original ROWS, RECOVERY_ROWS and VERIFY_ROWS) are driven by
drive_row and the recovery and VERIFY drivers, which that copy does not reach, so a stray write during
THEIR next invocation is still unchecked. R44-65's question spoke of "each crash-matrix row", but its
selected option named only a drive_seal_row copy. Should rows 1-44 get the same next-invocation tree
check?

**Options offered:**
- "Yes, in 44-18": Add checked copies of drive_row and the recovery and VERIFY drivers (additively, same
  empty-entitlement tree check) and new row tests for rows 1-44, with RED legs. Adds about 44 nodes and
  runtime to the crash matrix; the plan is re-checked.
- "No; rows 45-104 suffice": Rows 1-44 stay without a next-invocation tree check; recorded as your
  accepted residual, citing this ruling.
- "Carry as open item": Recorded as an open item beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Yes, in 44-18"

**Scope.** 44-18 also adds, test-only and additively, checked copies of `drive_row` and the recovery and
VERIFY drivers applying the same empty-entitlement next-invocation tree check, new row tests for rows
1-44, and RED legs. No src change. Nothing is accepted. R44-64 and R44-56 are unchanged.

# Gap plan 44-18 checker round 2 ruling (R44-67)

Source: the orchestrator's own AskUserQuestion, one question, on 2026-10-29. It was asked after
gsd-plan-checker round 2 returned ISSUES FOUND (0 blockers, 4 warnings) on the draft `44-18-PLAN.md`,
which was then uncommitted; warning W-B said the earlier invocations are unchecked and unruled and need
a developer ruling before execution. HEAD was `4b00d1f7c2`. No option was marked "(Recommended)". No
free-text note was given.

## R44-67, header "Earlier runs" (verbatim)

**Question:** Gap plan 44-18 (draft, uncommitted) now checks the case tree around the NEXT invocation of
all 104 crash-matrix rows (R44-65, R44-66). The plan-checker found that the EARLIER invocations are
still unchecked and unruled: the crashed invocation of rows 1-62 (the first run of rows 1-24, the
crashed recovery/VERIFY run of rows 25-44, the crashed sealing run of rows 45-62), plus the clean
start-building run inside _crashed_case for rows 25-62. Because the next-invocation baseline is taken
after those runs, a stray write during them lands in the baseline and is invisible. (Rows 63-104 are
already covered by 44-17's sealing hook.) The checker's suggested fix adds 0 test nodes: at the start of
each next-invocation window, in all four checked drivers, also assert the case tree equals the pristine
tree (the five tracked case files at their tracked bytes plus the six directories), which covers every
earlier invocation for all 104 rows, with one RED leg per driver. How should the earlier invocations be
handled?

**Options offered:**
- "Fix in 44-18 (pristine check)": Add the pristine-tree assertion at the start of the next-invocation
  window in all four checked drivers, test-only and additive, with one in-memory RED leg per driver. 0
  new nodes.
- "Accept as known risk": No code change. Recorded as your accepted residual, citing this ruling.
- "Carry as open item": Recorded as an open item beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix in 44-18 (pristine check)"

**Scope.** 44-18 also asserts, test-only and additively, at the start of the next-invocation window in
all four checked drivers, that the case tree equals the pristine tree (the five tracked case files at
their tracked bytes plus the six directories), with one in-memory RED leg per driver. No src change.
Nothing is accepted. R44-64 and R44-56 are unchanged.

# Review round 6 rulings (R44-68..R44-71)

Source: the orchestrator's own AskUserQuestion, four questions in one call, on 2026-10-29. It was asked
after `44-REVIEW-GAPCLOSURE-6.md` (LR44-01..07: 0 Critical, 3 Warning, 4 Info) was committed alone at
`25177648b0`. HEAD was `25177648b0` and porcelain 268. Before asking, the orchestrator confirmed that
`src/hayes_verify/evaluator_registry.py` is untracked and is pinned at crash matrix :5951, and that
`git ls-files src` lists 82 .py files against 93 on disk. No option was marked "(Recommended)". No
free-text note was given.

## R44-68, header "LR44 Warn" (verbatim)

**Question:** The deep review of gap plan 44-18 (44-REVIEW-GAPCLOSURE-6.md, 25177648b0) found 0
Critical, 3 Warning, 4 Info; the next-invocation and pristine tree checks hold for all 104 rows (270
planted writes all caught). The Warnings: LR44-01, the src allowlist SRC_DYNAMIC_NAME_ACCESS (crash
matrix :5950-5955) pins a site in the UNTRACKED Wave 2D file src/hayes_verify/evaluator_registry.py,
because the sweep reads all 93 .py files on disk while git tracks 82; on a clean checkout of HEAD it
finds 27 sites against 28 pinned and fails (I confirmed the file is untracked and pinned at :5951).
LR44-02, six spellings reaching the builtins through sys.modules["builtins"] or
globals()["__builtins__"] resolve to entry._seal and pass both allowlist tests, while T-44-88 claims
builtins.* is covered. LR44-03, the one allowlisted site, _first_refusal (run_service_entry.py:439-444),
calls whatever global name it is passed, so a new call like _first_refusal((("X", "_SEAL".lower()),),
...) reaches _seal and passes every static test. How should LR44-01, -02 and -03 be disposed?

**Options offered:**
- "Fix all three in 44-19": A test-only, additive gap plan 44-19: a new sweep test over tracked src
  only (git ls-files) with its own tracked-only allowlist; flag builtins-module and __builtins__
  access; pin the exact call sites and literal arguments of _first_refusal. Then plan-checker,
  execution and another review round. No src change.
- "Fix LR44-01 only": 44-19 adds only the tracked-files sweep so a clean checkout passes; LR44-02 and
  -03 are recorded as accepted known risk, citing this ruling.
- "Accept all three": No code change. All three recorded as accepted known risk, citing this ruling;
  the clean-checkout failure is disclosed.
- "Defer all three": Carried as open items beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix all three in 44-19"

## R44-69, header "LR44 Info" (verbatim)

**Question:** Four Infos from the same review (44-REVIEW-GAPCLOSURE-6.md). LR44-04: three in-memory
leaks pass every check (an in-place `_bound_files_pinned.__code__` swap, a leaked `Path.open` stand-in,
a class-attribute change); the Path.open class is already disclosed in T-44-84. LR44-05 (part 1): the
44-18 checked copies for rows 22, 34 and 40 drop the originals' `published == []` line (the original row
tests still catch it, so nothing is missed today). LR44-06: the copy check (scratch script
44-18-copy-check.py) still passes if drive_row's copy opens its window after the next invocation, and
the invariant lives only in a scratch script, not a committed test. LR44-07: the WindowsPath pin and
flavour line are Windows-only while CI runs on ubuntu (no push is authorized this milestone). How should
LR44-04, LR44-05 part 1, LR44-06 and LR44-07 be disposed?

**Options offered:**
- "Fix all four in 44-19": Additive: code-object and class-attribute snapshot coverage and a Path.open
  pin; restore the published == [] check in new copies for rows 22/34/40; a committed test that asserts
  each inserted statement's position in every checked driver; make the flavour pin platform-aware.
- "Fix -05 and -06; accept -04, -07": 44-19 restores the published check and commits a positional copy
  test; LR44-04 and LR44-07 are recorded as accepted, citing this ruling.
- "Accept all four": No code change. All four recorded as accepted, citing this ruling.
- "Defer all four": Carried as open items beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix all four in 44-19"

## R44-70, header "Rows 1-40" (verbatim)

**Question:** LR44-05 (part 2) is new scope, older than 44-18: crash-matrix rows 1-40 (ROWS and
RECOVERY_ROWS) pin no next-invocation publishes anywhere. The reviewer showed a phantom publish keyed on
the crash residue (rather than on the recovery action) survives both the original and the new row tests
on rows 1, 2, 10, 21, 25, 26, 35 and 36; phantoms keyed on the other four recovery actions are caught by
completeness tests. This is GR44-01's class, which R44-47 closed for the VERIFY rows only. How should it
be handled?

**Options offered:**
- "Fix in 44-19": Test-only, additive: pin each row's exact next-invocation publishes for rows 1-40
  (hand-written, derived from observation, with a residue-keyed phantom control that now fails), as
  R44-47 did for VERIFY.
- "Accept as known risk": No code change. Recorded as your accepted residual, citing this ruling.
- "Carry as open item": Recorded as an open item beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix in 44-19"

## R44-71, header "Full suite" (verbatim)

**Question:** R44-64 ordered the governed full suite (about 3 h) once after 44-18 and its review, and
said that if that review led to a further plan, which plan counts as last would be asked again. If you
rule any fix above, a gap plan 44-19 follows. When should the full suite run?

**Options offered:**
- "After 44-19 and its review": Run it once after 44-19 is executed and reviewed (asked again if that
  review leads to yet another plan), before gsd-secure-phase and re-verification. If no 44-19 is ruled,
  run it now on HEAD.
- "Now, and again after 44-19": Run it now on HEAD 25177648b0, then again after 44-19 and its review.
- "Now only": Run it now on HEAD; any 44-19 is covered by gate (a) and crash-matrix runs, and the
  verification report records that the full suite predates 44-19, citing this ruling.

**Selection (verbatim):** "After 44-19 and its review"

**Scope.**
- R44-68, R44-69 and R44-70 authorize one test-only, additive gap plan 44-19 that fixes LR44-01 through
  LR44-07 and pins rows 1-40's next-invocation publishes, as the selected options describe, followed by
  plan-checker, execution and a review round. No src change. Nothing is accepted.
- R44-71: the governed full suite runs once after 44-19 and its review round, before gsd-secure-phase
  (R44-55) and re-verification. If that review leads to a further plan, which plan is last is to be
  asked again.
- Unchanged: R44-56 (rows 84-85, SC5 not met, a new ruling needed before re-verification); T-44-53c,
  T-44-55c, T-44-59c and T-44-66 stay unruled.

# Gap plan 44-19 checker rulings (R44-72..R44-74)

Source: the orchestrator's own AskUserQuestion, three questions in one call, on 2026-10-29. It was asked
after gsd-plan-checker returned ISSUES FOUND (2 blockers, 6 warnings) on the draft `44-19-PLAN.md`,
which was then uncommitted; blocker B1 and warnings W4 and W5 needed developer rulings. HEAD was
`66b7d85c2d`. No option was marked "(Recommended)". No free-text note was given.

## R44-72, header "LR44-01 edit" (verbatim)

**Question:** Plan-checker blocker B1 on draft gap plan 44-19: LR44-01 is not actually closed. 44-19
adds a NEW tracked-only src sweep as R44-68's option described, but 44-18's existing test
(`test_no_other_src_module_has_unlisted_dynamic_name_access`, crash matrix :5950-5955) still reads the
11 untracked Wave 2D src files and pins a site in the untracked `evaluator_registry.py`. So a clean
checkout of HEAD still fails that test (27 sites vs 28 pinned), and any Wave 2D edit in this worktree
can still fail a Phase 44 test. R44-68's option text said the new sweep was added "so a clean checkout
passes", which additive-only rules cannot deliver. How should the 44-18 sweep be handled?

**Options offered:**
- "Permit one edit in 44-19": Allow 44-19 one non-additive change: make 44-18's sweep read tracked src
  only (git ls-files) and drop the untracked evaluator_registry.py site from its allowlist. That
  commit's numstat is no longer N 0; the plan names the exact lines changed and the removed-line count,
  and everything else stays additive.
- "Accept the residual": No edit. A clean checkout fails 44-18's sweep and Wave 2D edits can trip it;
  recorded as your accepted residual, citing this ruling.
- "Defer to tech debt": Carried as an open item beside WR44-03. 44-19 adds only the new tracked-only
  sweep.

**Selection (verbatim):** "Permit one edit in 44-19"

## R44-73, header "Pre-next 1-62" (verbatim)

**Question:** Plan-checker W4 on draft 44-19: rows 1-62 never run the bound-file chain check before
their next invocation (LR44-04's title clause). The planner will add `_bound_chain_problems() == []` as
a post-undo line to every successor test regardless (so leaks are caught after each row). A check
BEFORE the next invocation for rows 1-62 would need a fifth checked copy of each driver; R44-69's
question named only the V1a/V2/V3 leaks, so this part is unruled. Should rows 1-62 also get a
pre-next-invocation chain check?

**Options offered:**
- "Post-undo line suffices": Rows 1-62 get the post-undo chain line only; no before-next chain check.
  Recorded citing this ruling.
- "Yes, in 44-19": Add, additively, checked driver copies that run the chain check before the next
  invocation for rows 1-62, with RED legs. Adds nodes and runtime.
- "Carry as open item": Recorded beside WR44-03. Nothing more now.

**Selection (verbatim):** "Post-undo line suffices"

## R44-74, header "44-18 flavour" (verbatim)

**Question:** Plan-checker W5 on draft 44-19: R44-69 said "make the flavour pin platform-aware". 44-19
adds a new platform-aware pin, but 44-18's existing line `type(Path()) is WindowsPath` (crash matrix
:5689) stays Windows-only and would fail off Windows. CI runs on ubuntu, though no push is authorized
this milestone. How should the old line be handled?

**Options offered:**
- "Permit one edit in 44-19": Allow 44-19 to change that one 44-18 line to the platform-aware form
  (named line, counted in the removed-line total).
- "Accept the residual": No edit; the old line stays Windows-only. Recorded as accepted, citing this
  ruling.
- "Defer to tech debt": Carried as an open item beside WR44-03.

**Selection (verbatim):** "Permit one edit in 44-19"

**Scope.**
- R44-72 permits exactly one non-additive change in 44-19: 44-18's sweep
  `test_no_other_src_module_has_unlisted_dynamic_name_access` reads tracked src only (git ls-files),
  and the untracked `evaluator_registry.py` site is dropped from its allowlist. The plan names the exact
  lines changed and the removed-line count.
- R44-74 permits changing the one 44-18 line `type(Path()) is WindowsPath` (crash matrix :5689) to the
  platform-aware form, counted in the same removed-line total.
- Every other change in 44-19 stays additive. No src change. Nothing else is permitted to be edited.
- R44-73: rows 1-62 get the `_bound_chain_problems() == []` post-undo line only; no before-next chain
  check is required.
- Nothing is accepted. R44-71 and R44-56 are unchanged.

# Review round 7 rulings (R44-75..R44-78)

Source: the orchestrator's own AskUserQuestion, four questions in one call, on 2026-10-30. It was asked
after `44-REVIEW-GAPCLOSURE-7.md` (MR44-01..08: 0 Critical, 3 Warning, 5 Info) was committed alone at
`fc1e709c40`. HEAD was `fc1e709c40` and porcelain 268. Before asking, the orchestrator read the
reviewer's probe output (scratch `mr44-probe-a.txt`), which shows every MR44-01/02/03 bypass leg
returning with no test firing. No option was marked "(Recommended)". No free-text note was given.

## R44-75, header "MR44 Warn" (verbatim)

**Question:** Deep review of gap plan 44-19 (44-REVIEW-GAPCLOSURE-7.md, fc1e709c40): 0 Critical, 3
Warning, 5 Info. Each Warning is a bypass the reviewer ran in memory that no test caught, against a
threat row 44-19 marks mitigated; I read the probe output and it confirms them. MR44-01: a
`globals()['_PINNED_CHECKS'] = (('X', '_seal'),)` store rebinds the table the pinned
`_first_refusal(_PINNED_CHECKS, data)` call uses, so it dispatches to `_seal`; all five static tests
pass (LR44-03 only partly closed; T-44-97). MR44-02: `getattr(sys, 'modules')['built'+'ins']` and
`pkgutil.resolve_name('builtins:eval')` reach the builtins and then `_seal`; `pydoc.locate`,
`inspect.getmembers_static` and `pkgutil.resolve_name` from recovery.py also reach `_seal` (LR44-02
only partly closed; T-44-96). MR44-03: the read-path pins cover reading the case tree but not listing
it; a leaked os.scandir or rglob filter hides a stray file written in the next invocation, and the
pristine, next-tree and post-undo lines all pass on rows 2, 25 and 87 (T-44-100). How should MR44-01,
-02 and -03 be disposed?

**Options offered:**
- "Fix all three in 44-20": Test-only, additive gap plan 44-20: catch globals()-subscript stores to the
  _first_refusal tables; flag getattr(sys,'modules'), pkgutil.resolve_name, pydoc.locate and inspect
  member access in the entry and tracked-src sweeps; pin os.scandir / Path.rglob / iterdir enumeration
  in the read-path pins. Then plan-checker, execution and a review round. No src change.
- "Fix -01 and -03; accept -02": 44-20 fixes the table rebinding and the enumeration gap; MR44-02's
  dynamic-resolution spellings are recorded as an accepted residual (an open-ended class), with T-44-96
  corrected, citing this ruling.
- "Accept all three": No code change. All three recorded as accepted residuals, and T-44-96, T-44-97
  and T-44-100 corrected to say so, citing this ruling.
- "Defer all three": Carried as open items beside WR44-03. Nothing changes now.

**Selection (verbatim):** "Fix all three in 44-20"

## R44-76, header "MR44-04" (verbatim)

**Question:** MR44-04 (Info, same review): 44-17's seal sweep
(test_no_other_src_module_refers_to_the_seal, crash matrix :5172) and three sibling run_service_*.py
globs still read files from disk, including the 11 untracked Wave 2D src files. A clean checkout
passes, but Wave 2D edits in this worktree can still fail a Phase 44 test. Making them tracked-only
means editing existing lines, which needs a new named non-additive permission like R44-72. How should
it be handled?

**Options offered:**
- "Permit the edit in 44-20": Allow 44-20 a named non-additive change making 44-17's seal sweep and the
  three sibling globs read tracked files only (git ls-files); the plan names the exact lines and the
  removed-line count; everything else stays additive.
- "Accept the residual": No edit. Wave 2D edits can trip these sweeps; recorded as your accepted
  residual, citing this ruling.
- "Defer to tech debt": Carried as an open item beside WR44-03.

**Selection (verbatim):** "Permit the edit in 44-20"

## R44-77, header "MR44 Info" (verbatim)

**Question:** Remaining Infos from the same review. MR44-05: after commit D the tracked-only sweeps no
longer look at untracked src that is importable in this worktree, and they read working-tree bytes for
the index's file list. MR44-06: commit D's platform-aware line resolves the path class at call time
instead of comparing with the import-time pin (other checks, _bound_chain_problems() and the
PATH_CLASS pin, still catch a rebinding). MR44-07: the next-invocation publish tables are mutable
lists; a module-level ROWS_NEXT_PUBLISHES[1].append(...) passes the shape check. MR44-08: the
'residue-keyed' phantom control is actually keyed on the invocation count, and it asserts the row check
stays blind, so it would fail if that check were strengthened. How should MR44-05..08 be disposed?

**Options offered:**
- "Fix all four in 44-20": Additive: an untracked-importable-src observation test, an import-time
  comparison beside the commit D line, immutable (tuple) copies or a frozen snapshot check of the
  publish tables, and a phantom control truly keyed on the residue with its blindness assertion
  reworded as a separate pin.
- "Fix -07 and -08; accept -05, -06": 44-20 hardens the tables and the phantom control; MR44-05 and
  MR44-06 recorded as accepted, citing this ruling.
- "Accept all four": No code change. All four recorded as accepted, citing this ruling.
- "Defer all four": Carried as open items beside WR44-03.

**Selection (verbatim):** "Fix all four in 44-20"

## R44-78, header "Full suite" (verbatim)

**Question:** R44-71 ordered the governed full suite (about 3 h) once after 44-19 and its review, and
said that if that review led to a further plan, which plan counts as last would be asked again. If you
rule any fix above, a gap plan 44-20 follows. When should the full suite run?

**Options offered:**
- "After 44-20 and its review": Run it once after 44-20 is executed and reviewed (asked again if that
  review leads to yet another plan), before gsd-secure-phase and re-verification. If no 44-20 is ruled,
  run it now on HEAD.
- "Now, and again after 44-20": Run it now on HEAD fc1e709c40, then again after 44-20 and its review.
- "Now only": Run it now on HEAD; any 44-20 is covered by gate (a) and crash-matrix runs, and the
  verification report records that the full suite predates 44-20, citing this ruling.

**Selection (verbatim):** "After 44-20 and its review"

**Scope.**
- R44-75 and R44-77 authorize one test-only gap plan 44-20 that fixes MR44-01 through MR44-03 and
  MR44-05 through MR44-08 additively, as the selected options describe, followed by plan-checker,
  execution and a review round. No src change. Nothing is accepted.
- R44-76 permits exactly one named non-additive change in 44-20: 44-17's seal sweep
  `test_no_other_src_module_refers_to_the_seal` and the three sibling run_service_*.py globs read
  tracked files only (git ls-files). The plan names the exact lines changed and the removed-line count.
  Every other change in 44-20 stays additive. Nothing else is permitted to be edited.
- R44-78: the governed full suite runs once after 44-20 and its review round, before gsd-secure-phase
  (R44-55) and re-verification. If that review leads to a further plan, which plan is last is to be
  asked again.
- Unchanged: R44-56 (rows 84-85, SC5 not met, a new ruling needed before re-verification); T-44-53c,
  T-44-55c, T-44-59c and T-44-66 stay unruled.

# Gap plan 44-20 checker rulings (R44-79..R44-82)

Source: the orchestrator's own AskUserQuestion, four questions in one call, on 2026-10-30. It was asked
after gsd-plan-checker round 1 returned ISSUES FOUND (0 blockers, 4 warnings, 4 info) on the draft
`44-20-PLAN.md`, which was then uncommitted, and listed four items no ruling covered. HEAD was
`282f573763`. No option was marked "(Recommended)". No free-text note was given.

## R44-79, header ":4980 glob" (verbatim)

**Question:** Plan-checker round 1 on draft gap plan 44-20: 0 blockers, 4 warnings (fixable by the
planner), and four items no ruling covers. First: R44-76 permitted making 44-17's seal sweep (:5172)
and the three sibling run_service_*.py globs (:5180, :6054, :6472) tracked-only. A fourth disk glob,
test_the_wide_fault_snapshot_covers_every_run_service_module at crash matrix :4980, also lists
run_service_*.py on disk; the planner measured that an untracked sibling file makes it fail. R44-76
named only three, so 44-20 leaves it. How should :4980 be handled?

**Options offered:**
- "Permit it in 44-20": Extend R44-76's edit to this fifth line: :4980 reads tracked files only, in the
  same edit commit D (numstat becomes 5 5, the plan names the exact line). Everything else stays
  additive.
- "Accept the residual": No edit. An untracked run_service_*.py in this worktree can fail that test;
  recorded as your accepted residual, citing this ruling.
- "Defer to tech debt": Carried as an open item beside WR44-03.

**Selection (verbatim):** "Permit it in 44-20"

## R44-80, header "MR44-05 idx" (verbatim)

**Question:** MR44-05's second half: the tracked-only sweeps take the file list from the git index but
read the working-tree bytes, so they are clean-checkout-true only while index and worktree agree.
R44-77's selected option named only an 'untracked-importable-src observation test', which 44-20
delivers; this half is neither fixed nor accepted. A committed check needs a second git call, which
fails 44-19's pin test_the_tracked_src_listing_runs_only_git_ls_files, or an edit of the pinned
_tracked_src_python_files body; both are non-additive. Today it is checked only by a scratch script at
commits A-D and the frozen-path diff. How should it be handled?

**Options offered:**
- "Permit an edit in 44-20": Allow 44-20 a named non-additive change to 44-19's pin and/or helper so a
  committed test compares the index (or HEAD) blob with the working-tree bytes for every swept src file;
  the plan names the exact lines and count.
- "Scratch check suffices": Keep the point-in-time scratch check at each commit plus the frozen-path
  diff; T-44-107 is reworded to say there is no committed gate, citing this ruling.
- "Defer to tech debt": Carried as an open item beside WR44-03.

**Selection (verbatim):** "Permit an edit in 44-20"

## R44-81, header "Cross-module" (verbatim)

**Question:** Cross-module rebinding of entry's _first_refusal check tables: R44-75 named only the
globals()-subscript store (MR44-01), which 44-20 closes. The checker notes a different spelling: a
function in another src module doing `entry._PINNED_CHECKS = ...` at runtime, before main, is not
caught by any static rule (the live vars(entry) check sees only module-level stores run at import). No
tracked src module names a check table today. How should it be handled?

**Options offered:**
- "Fix in 44-20": Additive: a tracked-src sweep that flags any attribute store or setattr naming one of
  entry's check tables (or any entry global) from another module, with RED legs.
- "Accept as residual": No code change; recorded as your accepted residual, citing this ruling.
- "Defer to review round": Leave open; the 44-20 review round reports on it and you rule then.

**Selection (verbatim):** "Fix in 44-20"

## R44-82, header "MR44-02 rest" (verbatim)

**Question:** MR44-02's disclosed residue: after 44-20, callables outside the named set can still
reach builtins or _seal without a static rule catching them (pickle, string.Formatter,
operator.attrgetter, functools, gc, ctypes, and strings built other than by + of literals). The plan
says nothing is accepted, so this stays open unless ruled. How should it be handled?

**Options offered:**
- "Accept as residual": Record the open-ended dynamic-resolution class as your accepted residual (it
  cannot be enumerated statically), citing this ruling; T-44-96 says so.
- "Fix in 44-20": Additive: extend the sweeps to flag imports of pickle, string, operator, functools,
  gc and ctypes in entry and tracked src, and non-literal string building near name lookups, with RED
  legs.
- "Defer to review round": Leave open; the 44-20 review round reports on it and you rule then.

**Selection (verbatim):** "Accept as residual"

**Scope.**
- R44-79 extends R44-76's one non-additive edit commit to a fifth named line: crash matrix :4980 in
  test_the_wide_fault_snapshot_covers_every_run_service_module reads tracked files only. Commit D's
  numstat becomes 5 5 (before any R44-80 change); the plan names the exact line.
- R44-80 permits a named non-additive change to 44-19's pin test_the_tracked_src_listing_runs_only_git_ls_files
  and/or the _tracked_src_python_files helper, so that a committed test compares the index (or HEAD)
  blob with the working-tree bytes for every swept src file. The plan names the exact lines and the
  removed-line count.
- R44-81 authorizes, additively in 44-20, a tracked-src sweep flagging any attribute store or setattr
  naming one of entry's check tables (or any entry global) from another module, with RED legs.
- R44-82 accepts, as the developer's residual, the open-ended dynamic-resolution class left after
  44-20's MR44-02 fix (pickle, string.Formatter, operator.attrgetter, functools, gc, ctypes, and strings
  built other than by + of literals). T-44-96 is to say so, citing this ruling. Only that class is
  accepted; the named MR44-02 spellings are still fixed under R44-75.
- Every other change in 44-20 stays additive. No src change. R44-75..R44-78, R44-56, and the unruled
  status of T-44-53c, T-44-55c, T-44-59c and T-44-66 are unchanged.

# Gap plan 44-20 execution rulings (R44-83..R44-84)

Source: the orchestrator's own AskUserQuestion, two questions in one call, on 2026-10-30. It was asked
after the 44-20 executor stopped (S15) after commit D `309e8822d4` (commits A-D in; commit E and the
SUMMARY not done). Before asking, the orchestrator confirmed that crash matrix line 8014 is the only
`rglob("*.py")` match and that the plan's Task 1 step 5 prescribes it. HEAD was `309e8822d4` and
porcelain 268. No option was marked "(Recommended)". No free-text note was given.

## R44-83, header "Grep count" (verbatim)

**Question:** Gap plan 44-20's executor stopped after commit D (A-D committed, crash matrix 673, every
RED and EDIT CHECK D passed; commit E and the SUMMARY not done). The stop is a self-contradiction in
the plan: Task 4's acceptance requires `grep -c 'rglob("*.py")'` on the crash matrix to print 0, but
Task 1 step 5 prescribes, word for word, line 8014 `on_disk = {path.resolve() for path in
(entry_tests.REPO_ROOT / "src").rglob("*.py")}` (MR44-05's names-only observation of untracked
importable src, R44-77), so it prints 1. 44-17's old rglob loop is gone (I confirmed: line 8014 is the
only match). Reaching 0 would need a non-additive edit of a Task 1 line, which no ruling permits. How
should this be handled?

**Options offered:**
- "Expect 1; continue": Treat line 8014 as the one expected match (the criterion's intent, 44-17's
  loop removed, is met); the executor resumes with commit E and Task 6, and the SUMMARY records the
  corrected count and cites this ruling. No committed byte changes.
- "Stop; re-plan": Halt 44-20 here; the plan's acceptance text is corrected and re-checked before
  commit E.

**Selection (verbatim):** "Expect 1; continue"

## R44-84, header "ruff format" (verbatim)

**Question:** Also disclosed by the executor: after commit D, `ruff format --check` on the crash
matrix reports 1 file would be reformatted, because the shorter line 4980 lets ruff collapse the
`files = {...}` comprehension (4978-4981) onto one line. Applying it would break commit D's ruled
`5 5`. No test enforces ruff format; `ruff check` passes and the line-length regression passes (8).
How should it be handled?

**Options offered:**
- "Leave unformatted": No change; recorded in the SUMMARY as a known format drift caused by the
  R44-79 edit, citing this ruling.
- "Permit a format commit": Allow one extra non-additive commit after E that applies only ruff
  format's collapse of lines 4978-4981 (named lines, checked by numstat), nothing else.
- "Defer to tech debt": Carried as an open item beside WR44-03.

**Selection (verbatim):** "Leave unformatted"

**Scope.**
- R44-83: Task 4's `rglob("*.py")` acceptance count is 1, the one match being crash matrix line 8014
  prescribed by Task 1 step 5. The executor resumes 44-20 at Task 5 (commit E) and Task 6; the SUMMARY
  records the corrected count citing R44-83. No committed byte changes because of this ruling.
- R44-84: the crash matrix stays as commit D left it with respect to ruff format; the SUMMARY records
  the format drift at lines 4978-4981 as caused by the R44-79 edit, citing R44-84. No format commit.
- Nothing else changes: R44-75..R44-82, R44-56, and the unruled status of T-44-53c, T-44-55c,
  T-44-59c and T-44-66 are unchanged.

# Review round 8 rulings (R44-85..R44-89)

Source: the orchestrator's own AskUserQuestion, on 2026-10-30, in two calls: four questions (R44-85..R44-88),
then one question (R44-89) asked because those selections create gap plan 44-21 and R44-78 required the
"last plan" question to be asked again. Both were asked after `44-REVIEW-GAPCLOSURE-8.md` (NR44-01..05:
0 Critical, 3 Warning, 2 Info) was committed alone at `cef9615959`. HEAD was `cef9615959` and porcelain 268.
Before asking, the orchestrator read the reviewer's probe output (scratch `nr44-probe-a.txt`: X-annassign,
X-parameter, X-for, X-package and X-walrus each 0 of 17 static tests fail; SEMANTIC first_refusal returns
None; CRLF-committed leg fails) and `nr44-pyver.txt` (3.14 lacks the three pathlib internals; 3.12 has
them), and confirmed `git config --get core.autocrlf` prints `false`. No option was marked "(Recommended)".
No free-text note was given.

## R44-85, header "NR44-01" (verbatim)

**Question:** Deep review of gap plan 44-20 (44-REVIEW-GAPCLOSURE-8.md, committed cef9615959): 0 Critical, 3
Warning, 2 Info. MR44-01..08 are all closed. NR44-01 (Warning): R44-81's new cross-module sweep
(test_no_other_tracked_src_module_rebinds_an_entry_global) only catches stores through a plain alias of
entry. Five other spellings in another src module rebind an entry check predicate
(_pinned_file_digest_matches) and no static test fails: an annotated alias, a function parameter, a
for-loop target, package.run_service_entry.<name> after `import hayes_verify as package`, and a walrus
alias. _first_refusal then returns no refusal. I checked the probe output and it confirms all five.
T-44-113 claims 'any entry global'. How should NR44-01 be disposed?

**Options offered:**
- "Fix in 44-21": Test-only, additive gap plan 44-21: widen the sweep to resolve every name bound to entry
  (annotated alias, parameter, for target, walrus, package attribute chain), with RED legs; T-44-113
  corrected. Then checker, execution and a review round.
- "Accept as residual": No code change; the five spellings recorded as your accepted residual and T-44-113
  reworded to say only plain-alias stores are enforced, citing this ruling.
- "Defer to tech debt": Carried as an open item beside WR44-03; nothing changes now.

**Selection (verbatim):** "Fix in 44-21"

## R44-86, header "NR44-02" (verbatim)

**Question:** NR44-02 (Warning): 44-20's MR44-03 enumeration pins resolve CPython 3.12 pathlib internals at
import (_make_selector, _make_child_relpath, _scandir). On 3.13+ these do not exist, so the whole crash
matrix (675 tests) fails to collect; the reviewer showed this on 3.14. pyproject says requires-python
>=3.11 (3.11 also lacks with_segments). The venv is 3.12, so nothing fails today. How should NR44-02 be
disposed?

**Options offered:**
- "Fix in 44-21": Additive: the pins look the internals up defensively and a version-gated test asserts the
  enumeration path that does exist on the running interpreter, so collection never fails; RED legs.
- "Accept: pin to 3.12": No code change; recorded as your accepted residual that the crash matrix is valid
  on CPython 3.12 only, citing this ruling.
- "Defer to tech debt": Carried as an open item beside WR44-03.

**Selection (verbatim):** "Fix in 44-21"

## R44-87, header "NR44-03" (verbatim)

**Question:** NR44-03 (Warning): test_every_swept_src_file_matches_its_head_blob strips CR before comparing
and calls that 'git's autocrlf clean conversion', but this repo has core.autocrlf=false (I checked). So if
a CRLF src file is ever committed as it sits on disk (7 tracked src files are CRLF in the worktree today),
the test fails permanently even with src fully committed; the reviewer reproduced this in memory. The fix
(accept either the raw or the CR-stripped bytes matching the HEAD blob, and correct T-44-107's wording)
edits lines of 44-20's own test, so it is non-additive. How should NR44-03 be handled?

**Options offered:**
- "Permit the edit in 44-21": Allow 44-21 a named non-additive edit of that test's comparison (the plan
  names exact lines and the removed-line count) so raw or normalised bytes matching the HEAD blob both
  pass; T-44-107 corrected; RED legs.
- "Fix additively in 44-21": No edit; add a sibling test that documents the raw-bytes case and reword
  T-44-107. The existing test still fails if a CRLF src file is committed raw.
- "Accept as residual": No change; recorded as your accepted residual that committing a CRLF src file raw
  breaks this test, and T-44-107 reworded, citing this ruling.

**Selection (verbatim):** "Permit the edit in 44-21"

## R44-88, header "NR44 Info" (verbatim)

**Question:** The two Infos. NR44-04: the governed full suite (R44-78) now contains the HEAD-blob test,
which fails hours in if any tracked src file differs from HEAD; a one-node pre-flight would catch that
first. NR44-05: the HEAD-blob test hard-codes SHA-1, so a SHA-256 repository would read every file as
drifted (code reading only). How should NR44-04 and NR44-05 be disposed?

**Options offered:**
- "Pre-flight; accept -05": Before the governed full suite I run that single node (and git diff --quiet --
  src) first and stop if it fails; NR44-05 recorded as accepted (repo is SHA-1), citing this ruling. No
  code change.
- "Fix both in 44-21": Additive: a pre-flight check documented for the suite run plus a
  hash-algorithm-aware blob comparison, with RED legs.
- "Accept both": No change; both recorded as accepted, citing this ruling.

**Selection (verbatim):** "Pre-flight; accept -05"

## R44-89, header "Full suite" (verbatim)

**Question:** Your rulings just now create gap plan 44-21. R44-78 put the governed full suite (about 3 h,
now 6 shards of roughly 5.5 h in total) after 44-20 and its review, and said that if that review led to
another plan, I would ask again which plan counts as last. When should the full suite run? Under your
NR44-04 ruling it is preceded in every case by a one-node pre-flight of the HEAD-blob test plus git diff
--quiet -- src.

**Options offered:**
- "After 44-21 and its review": Run it once after 44-21 is executed and reviewed (asked again if that review
  leads to yet another plan), before gsd-secure-phase and re-verification.
- "Now, and again after 44-21": Run it now on HEAD cef9615959, then again after 44-21 and its review.
- "Now only": Run it now on HEAD; 44-21 is covered by gate (a) and crash-matrix runs, and the verification
  report records that the full suite predates 44-21, citing this ruling.

**Selection (verbatim):** "After 44-21 and its review"

**Scope.**
- R44-85 and R44-86 authorize one test-only gap plan 44-21 that fixes NR44-01 and NR44-02 additively, as
  the selected options describe (T-44-113 corrected), followed by plan-checker, execution and a review
  round. No src change.
- R44-87 permits exactly one named non-additive edit in 44-21: the comparison in 44-20's
  test_every_swept_src_file_matches_its_head_blob, so that raw or CR-stripped bytes matching the HEAD blob
  both pass; T-44-107 corrected; RED legs. The plan names the exact lines and the removed-line count.
  Every other change in 44-21 stays additive.
- R44-88: NR44-04 is handled operationally, with no code change: before the governed full suite the
  orchestrator runs test_every_swept_src_file_matches_its_head_blob alone and `git diff --quiet -- src`,
  and stops if either fails. NR44-05 (SHA-1 hard-coded) is accepted as the developer's residual; the
  repository is SHA-1.
- R44-89: the governed full suite runs once after 44-21 and its review round, before gsd-secure-phase
  (R44-55) and re-verification; if that review leads to a further plan, which plan is last is to be asked
  again. This supersedes R44-78's timing only.
- Unchanged: R44-75..R44-84, R44-56 (rows 84-85, SC5 not met, a new ruling needed before
  re-verification); T-44-53c, T-44-55c, T-44-59c and T-44-66 stay unruled.

# Gap plan 44-21 planner rulings (R44-90..R44-92)

Source: the orchestrator's own AskUserQuestion, three questions in one call, on 2026-10-30. It was asked
after gsd-planner wrote the draft `44-21-PLAN.md` (uncommitted, before any plan-checker round) and
returned two UNRULED ITEMS plus a reading of R44-85 to confirm. Before asking, the orchestrator read crash
matrix lines 8324-8326, 8338-8340, 8387, 8392, 8497, 8676-8677, 8741-8742 and 8758 at HEAD and confirmed
they hold the text the planner named. HEAD was `917e8db802` and porcelain 269 (268 plus the draft plan).
No option was marked "(Recommended)". No free-text note was given.

## R44-90, header "NR44-02 edit" (verbatim)

**Question:** Gap plan 44-21 is drafted (not committed). NR44-02 cannot be fixed additively as R44-86's
option assumed: the Python-3.12-only pathlib lookups run at import in 44-20's committed lines (crash
matrix 8324-8326 and 8338-8340), so on 3.13+ the file raises AttributeError before any appended code runs
(I confirmed the lines; the planner reproduced it in memory). A real fix needs a named non-additive edit
of 5 lines (8325, 8339, 8387, 8392: look the internals up with an _ABSENT default; 8497: the win32
label-set gate also requires Python 3.12), plus 80 appended lines (numstat 85 5) with RED legs. Editing
only 8325/8339 would let it collect but every enumeration check would fail on 3.13+. Caveat: 3.13 is not
installed here; only 3.14 was measured. How should NR44-02 be handled?

**Options offered:**
- "Permit the 5-line edit": Allow 44-21 one named non-additive commit C editing exactly lines 8325, 8339,
  8387, 8392 and 8497 (5 removed, 5 added) plus the 80-line appended block, checked by an edit-check
  script; RED legs; T-44-114 mitigated.
- "Accept: valid on 3.12 only": No edit; Task 3 dropped. Recorded as your accepted residual that the crash
  matrix only collects on CPython 3.12, citing this ruling; T-44-114 becomes accept. Supersedes R44-86's
  fix.
- "Defer to tech debt": Task 3 dropped; NR44-02 carried as an open item beside WR44-03, recorded as open
  (not accepted).

**Selection (verbatim):** "Permit the 5-line edit"

## R44-91, header "NR44-03 text" (verbatim)

**Question:** R44-87 permitted only the comparison line of test_every_swept_src_file_matches_its_head_blob.
The false wording ('git's autocrlf clean conversion'; this repo has core.autocrlf=false) also sits in
44-20's section comment (crash matrix 8676-8677) and the test docstring (8741-8742), 4 lines. As drafted,
44-21 leaves them and corrects the record in commit B's message and the SUMMARY (T-44-117). How should
those 4 lines be handled?

**Options offered:**
- "Permit rewording them": Extend R44-87's edit commit B to those 4 named lines (comment 8676-8677,
  docstring 8741-8742), rewording them to the true behaviour; numstat becomes 44 5 instead of 40 1,
  checked by the edit-check script.
- "Leave; correct in record": No edit of those lines; commit B's message and the SUMMARY record that the
  in-file wording is wrong, citing this ruling.

**Selection (verbatim):** "Permit rewording them"

## R44-92, header "R44-85 read" (verbatim)

**Question:** The planner's reading of R44-85 ('resolve every name bound to entry'): instead of tracking
each binding form, the new sweep flags in every other tracked src module (a) any import, attribute or name
run_service_entry and any star import from hayes_verify, and (b) any store, delete, setattr or delattr of
any of entry's 93 globals on any base object. This catches all five reviewer spellings (RED legs
predicted 19/19) and today flags 0 sites in the 81 other tracked src files, but it is stricter than the
option's wording: no other module may reference entry at all (allowlist empty). Does that reading satisfy
R44-85?

**Options offered:**
- "Yes, adopt it": The stricter 'no other module touches entry' sweep is the R44-85 fix; any future
  legitimate reference must be added to the allowlist in a reviewed change.
- "No, track bindings": Planner revises Task 1 to follow each binding form (annotated alias, parameter,
  for target, walrus, package attribute chain) to entry, rather than banning any reference.

**Selection (verbatim):** "Yes, adopt it"

**Scope.**
- R44-90 permits exactly one further named non-additive commit C in 44-21: crash matrix lines 8325, 8339,
  8387, 8392 and 8497 (as numbered at HEAD `917e8db802`; the plan restates them at commit C's base), 5
  removed and 5 added, plus the 80-line appended block, numstat 85 5, checked by an edit-check script, with
  RED legs; T-44-114 is mitigated. This is how R44-86's fix is delivered.
- R44-91 extends R44-87's edit commit B to four more named lines: the section comment at crash matrix
  8676-8677 and the docstring at 8741-8742, reworded to the true behaviour; commit B's numstat becomes
  44 5, checked by the edit-check script.
- R44-92 adopts the planner's reading of R44-85: the new sweep bans any reference to run_service_entry
  (import, attribute or name), any star import from hayes_verify, and any store, delete, setattr or
  delattr of any entry global on any base, in every other tracked src module; the allowlist starts empty
  and any future entry must be added in a reviewed change.
- Every other change in 44-21 stays additive. No src change. R44-75..R44-89, R44-56, and the unruled status
  of T-44-53c, T-44-55c, T-44-59c and T-44-66 are unchanged.

# Gap plan 44-21 checker rulings (R44-93..R44-94)

Source: the orchestrator's own AskUserQuestion, on 2026-10-30, in two calls of one question each. Both were
asked after gsd-plan-checker round 1 on the draft `44-21-PLAN.md` returned ISSUES FOUND (1 blocker, 2
warnings, 5 info) and listed one UNRULED item (R44-93); R44-94 concerns the checker's Info I3, which the
planner could not fix without a ruling. HEAD was `1770d101aa` and porcelain 269 (268 plus the draft plan).
No option was marked "(Recommended)". No free-text note was given.

## R44-93, header "Estimates" (verbatim)

**Question:** Plan-checker round 1 on gap plan 44-21 lists one item no ruling names. Each of commits A, B and
C also refreshes the crash matrix's runtime entry in tests/suite_estimates.json (numstat 2 2, so 2 lines
replaced each time, 6 in total). That is non-additive. The plan relies on its standing template rule S14
(exception (b)), the same way 44-15 through 44-20 did without a separate ruling. R44-85..R44-92 do not
mention it. How should it be handled?

**Options offered:**
- "Permit it in 44-21": Allow the 2 2 refresh of the crash-matrix entry in tests/suite_estimates.json in
  commits A, B and C, that entry only, checked by numstat; recorded as ruled for 44-21 (and as the basis for
  the 44-15..44-20 precedent).
- "Once, in the last commit": Refresh the entry only once, in commit C, with 2 2; commits A and B leave
  suite_estimates.json untouched.
- "Do not refresh": Leave suite_estimates.json unchanged in 44-21; the shard-ceiling check uses its own
  projection and the stale estimate is disclosed in the SUMMARY.

**Selection (verbatim):** "Permit it in 44-21"

## R44-94, header "Line 8743" (verbatim)

**Question:** One more small item from 44-21's plan-checker (Info I3). The docstring line 8743 of
test_every_swept_src_file_matches_its_head_blob still says '(the one sanctioned read_bytes)', but 44-21's
new _raw_blob_id adds a second read_bytes per src file, so the sentence becomes inaccurate. R44-91 permits
rewording only 8676-8677 and 8741-8742. How should line 8743 be handled?

**Options offered:**
- "Permit rewording 8743": Extend commit B's edit to line 8743 as well (one-for-one replacement); commit B
  numstat becomes 45 6, checked by the edit-check script.
- "Leave; record residual": No edit; the SUMMARY records the inaccurate wording at 8743 as a known residual,
  citing this ruling.

**Selection (verbatim):** "Permit rewording 8743"

**Scope.**
- R44-93 permits, in 44-21 only, the 2 2 refresh of the crash-matrix entry in tests/suite_estimates.json in
  each of commits A, B and C, that entry only, checked by numstat. Recorded as ruled for 44-21 and as the
  basis for the 44-15..44-20 precedent; it rules nothing about any later plan.
- R44-94 extends commit B's named edit (R44-87, R44-91) to crash matrix line 8743, a one-for-one docstring
  replacement; commit B's numstat becomes 45 6, checked by the edit-check script.
- Every other change in 44-21 stays as R44-85..R44-92 rule. No src change. R44-56 and the unruled status of
  T-44-53c, T-44-55c, T-44-59c and T-44-66 are unchanged.

# Developer delegation for unattended continuation (R44-95)

Source: the developer's own chat message on 2026-10-30, typed while the 44-21 executor was running (after
commit A `1067953417`). It was not an AskUserQuestion selection. It is recorded verbatim and committed
alone, after the 44-21 executor finished (SUMMARY `68c646fffc`), so it does not sit between that plan's
commits.

## R44-95, developer message (verbatim)

"go as far as you can, eg. gap phases, unattended using recommended options"

**How the orchestrator applies it (its reading, not part of the message).**
- Each later decision the GSD loop would put to the developer (review-finding dispositions, gap-plan scope,
  planner or checker unruled items, which plan is last for the full suite) is still written as a question
  with options, one option marked "(Recommended)", and the orchestrator takes that option. Each is recorded
  here as "Orchestrator selection under R44-95 (the recommended option)", never as a developer selection.
- The recommended option fixes rather than accepts any Critical or Warning where a test-only fix is
  possible. A non-additive edit is still named line by line, as R44-72, R44-76, R44-87 and R44-90 were.
- Not covered by R44-95, and left for the developer: R44-56 (rows 84-85, SC5 not met) needs a new
  developer ruling before re-verification; any `checkpoint:human-verify` gate (project CLAUDE.md: never
  auto-approvable, never satisfied by agent-authored text); and anything project CLAUDE.md section Scope forbids
  (no live run, push, merge, workflow dispatch or binding activation).
- Unchanged: R44-75..R44-94; T-44-53c, T-44-55c, T-44-59c and T-44-66 stay unruled unless a question taken
  under R44-95 names them.

# Review round 9 dispositions under R44-95 (R44-96..R44-99)

Source: NOT a developer selection. These are orchestrator selections under R44-95 (the developer's
delegation "go as far as you can, eg. gap phases, unattended using recommended options"), taken on
2026-10-31 after `44-REVIEW-GAPCLOSURE-9.md` (PR44-01..03: 0 Critical, 2 Warning, 1 Info) was committed
alone at `3a2b3c7980`. HEAD was `3a2b3c7980` and porcelain 268. Before selecting, the orchestrator read the
reviewer's probe output (scratch `pr44-probe-a.txt`: F1-getframe-f_locals and both F2-traceback-f_locals
legs fail 0 of 19 static tests; SEMANTIC shows entry._pinned_records_bound rebound and the table returning
None; G1 every-CRLF-to-CRCRLF returns while the AST differs; G0 returns, G2 and G3 fail) and
`pr44-314-all.txt` (679 passed on CPython 3.14.4). Each question below is written as it would have been
asked; the option marked "(Recommended)" is the one taken. The developer did not see these questions.

## R44-96, header "PR44-01"

**Question:** PR44-01 (Warning): another tracked src module can rebind an entry global without naming entry,
by walking the call stack (sys._getframe or exc.__traceback__.tb_frame) to _first_refusal's frame and
writing through f_locals into its `namespace` (entry's globals). Real call paths exist (chain.sha256_hex,
fixture_run.document_kind_of). No static test fires. How should it be disposed?

**Options:**
- "Fix in 44-22 (Recommended)": test-only, additive: a sweep
  test_no_other_tracked_src_module_introspects_frames with an empty allowlist flagging frame and
  traceback introspection (_getframe, f_back, f_locals, tb_frame, tb_next, gi_frame, cr_frame, ag_frame,
  __traceback__, exc_info, settrace, setprofile, monitoring, call_tracing, and imports of traceback), RED
  legs F1/F2, T-44-113b amended.
- "Accept as residual": recorded as accepted under R44-82's open-ended class.
- "Defer to tech debt".

**Selection (orchestrator under R44-95):** "Fix in 44-22 (Recommended)"

## R44-97, header "PR44-02"

**Question:** PR44-02 (Warning): 44-21's CR-stripped acceptance branch lets a real change through when a src
file is committed raw with CRLF and every CRLF then becomes CR CR LF on disk (G1 returns; the AST differs).
Latent today (all HEAD src blobs LF; 0 of 82 files keep a CR after stripping). How should it be disposed?

**Options:**
- "Fix additively in 44-22 (Recommended)": add test_no_swept_src_file_holds_a_cr_after_crlf_stripping
  (no tracked src file holds a CR after CRLF-to-LF stripping), G1 as a RED leg, G0/Z1 as returning legs,
  T-44-107b's residual extended. No existing line edited.
- "Edit line 8758 in 44-22": a named one-line non-additive edit of the comparison.
- "Accept as residual".

**Selection (orchestrator under R44-95):** "Fix additively in 44-22 (Recommended)"

## R44-98, header "PR44-03"

**Question:** PR44-03 (Info): on 3.13+ line 8497 skips the enumeration label-set check (the 3.14 set is a
stable 7 labels) and the docstring still says "nine"; the independent C os.scandir reader still backs it,
so it does not fail open. How should it be disposed?

**Options:**
- "Accept; correct the record (Recommended)": no code change; 44-22's SUMMARY records the skip and the
  stale "nine" wording as accepted, citing this selection.
- "Pin the 3.14 set in 44-22": additive pin of the 7-label set for 3.14.

**Selection (orchestrator under R44-95):** "Accept; correct the record (Recommended)"

## R44-99, header "Full suite"

**Question:** R44-89 put the governed full suite after 44-21 and its review, and said to ask again if that
review led to another plan. R44-96/R44-97 create gap plan 44-22. When should the full suite run?

**Options:**
- "After 44-22 and its review (Recommended)": once, after 44-22 is executed and reviewed, preceded by
  R44-88's pre-flight; if that review leads to yet another plan, ask again.
- "Now, and again after 44-22".

**Selection (orchestrator under R44-95):** "After 44-22 and its review (Recommended)"

**Scope.**
- R44-96 and R44-97 authorize one test-only, fully additive gap plan 44-22 (no line edits, no src change)
  that fixes PR44-01 and PR44-02 as the selected options describe, followed by plan-checker, execution and a
  review round. The crash-matrix entry's 2 2 refresh in tests/suite_estimates.json in each 44-22 commit is
  selected on the same footing as R44-93.
- R44-98 accepts PR44-03 as an orchestrator selection under R44-95, not a developer ruling.
- R44-99 supersedes R44-89's timing only.
- Unchanged: R44-56 (rows 84-85, SC5 not met) still needs a developer ruling before re-verification;
  T-44-53c, T-44-55c, T-44-59c and T-44-66 stay unruled.

# Gap plan 44-22 planner items under R44-95 (R44-100..R44-101)

Source: NOT a developer selection. Orchestrator selections under R44-95, taken on 2026-10-31 after
gsd-planner wrote the draft `44-22-PLAN.md` (uncommitted, before any plan-checker round) and returned two
items no ruling or selection covers. HEAD was `d82813c061` and porcelain 269 (268 plus the draft plan). The
option marked "(Recommended)" is the one taken. The developer did not see these questions.

## R44-100, header "String args"

**Question:** R44-96's option lists attributes, names and imports. The draft 44-22 sweep also flags call
arguments whose string folds to a listed frame name or "traceback" (e.g. getattr(frame, "f_" + "locals"),
import_module("trace" + "back")); 44-18 covers computed names only, so without this those literal
spellings pass. It flags 0 sites today and never looks at docstrings. Keep it?

**Options:**
- "Keep it (Recommended)": the string-argument kind, its 2 samples and the T-getattr RED leg stay; red-1
  16/16.
- "Remove it": drop the kind, re-measure (red-1 15/15, 19 samples).

**Selection (orchestrator under R44-95):** "Keep it (Recommended)"

## R44-101, header "Z5 residual"

**Question:** 44-21's disclosed residual Z5: a CRLF-only change on disk to a src file committed with LF is
invisible to the HEAD-blob test (it compares CR-stripped bytes). No ruling has accepted it. Line-ending-only
changes do not change the Python token stream or AST; any other change is still caught, and PR44-02's new
test catches a stray CR. How should it be disposed?

**Options:**
- "Accept as residual (Recommended)": recorded as accepted, citing this selection; 44-22's SUMMARY says
  so. No code change.
- "Fix in 44-22": an additive check that every LF-committed src file is LF on disk (would fail today: 7
  tracked src files are CRLF on disk).

**Selection (orchestrator under R44-95):** "Accept as residual (Recommended)"

**Scope.** R44-100 adds the string-argument kind to R44-96's sweep. R44-101 accepts Z5 (line-ending-only
differences against an LF blob) as an orchestrator selection under R44-95, not a developer ruling. 44-22
stays fully additive. Everything else unchanged, including R44-56 and the unruled T-44-53c, T-44-55c,
T-44-59c and T-44-66.

# Gap plan 44-22 checker item under R44-95 (R44-102)

Source: NOT a developer selection. Orchestrator selection under R44-95, taken on 2026-10-31 after
gsd-plan-checker round 1 on the draft `44-22-PLAN.md` returned ISSUES FOUND (2 blockers, 1 warning, 2 info)
and listed one UNRULED item. HEAD was `87bea20865` and porcelain 269 (268 plus the draft plan). The checker's
probe (scratch `44-22-chk1-evade.txt`) shows five spellings that no sweep from 44-18 to the draft 44-22
flags and that rebind a caller's namespace at runtime on 3.12; its `44-22-chk1-fixmeasure.txt` shows the
widened rule flagging 0 sites today in the 81 other tracked src files and catching all five. The option
marked "(Recommended)" is the one taken. The developer did not see this question.

## R44-102, header "Frame sweep"

**Question:** The draft 44-22 frame sweep can be evaded by match-class keyword patterns
(ast.MatchClass.kwd_attrs such as f_back=, f_locals=, __traceback__=, tb_frame=) on frames or exceptions
obtained through sys._current_frames, logging.currentframe or sys.exception() (E1, E3, E4), and by dotted
attrgetter strings such as "f_back.f_locals" (E2, E5; operator.attrgetter is in R44-82's accepted class).
The plan's claim "no other tracked src module can read a frame or a traceback" is therefore false. Each
review round so far has found a further spelling; frame introspection is an open-ended class. How should
it be disposed?

**Options:**
- "Widen and narrow the claims (Recommended)": widen block 1 additively as measured (a pattern kind for
  MatchClass kwd_attrs naming a listed name; a string-argument match on any dot-separated part of the folded
  string; the frame-source names _current_frames, _current_exceptions, currentframe, last_traceback,
  last_exc), with samples and RED legs E1-E5; and rewrite every claim (truths, Purpose, Task 1 done,
  T-44-113b/c) to say only that the listed spellings are flagged, disclosing that frame introspection
  beyond them is an open-ended class accepted on the same footing as R44-82.
- "Widen only": widen as above, keep the broad claim.
- "Narrow only": no widening; claims limited to the listed spellings; E1-E5 accepted as residual.

**Selection (orchestrator under R44-95):** "Widen and narrow the claims (Recommended)"

**Scope.** R44-102 extends R44-96/R44-100's sweep, still fully additive (block 1 grows; no existing line
edited), and accepts, as an orchestrator selection under R44-95, frame and traceback introspection by
spellings outside the listed set as an open-ended residual on the same footing as R44-82. Every 44-22 claim
names only what is enforced. Everything else unchanged, including R44-56 and the unruled T-44-53c,
T-44-55c, T-44-59c and T-44-66.

# Gap plan 44-22 final-check item under R44-95 (R44-103)

Source: NOT a developer selection. Orchestrator selection under R44-95, taken on 2026-10-31 after
gsd-plan-checker round 3 (final) on the draft `44-22-PLAN.md` returned PASSED with one warning and one UNRULED
item. HEAD was `0af271504e` and porcelain 269 (268 plus the draft plan). The option marked "(Recommended)" is
the one taken. The developer did not see this question.

## R44-103, header "All-threads names"

**Question:** The 44-22 planner added threading.settrace_all_threads and threading.setprofile_all_threads to
FRAME_INTROSPECTION_NAMES (2 more samples; 21 names, 30 samples), beyond the five frame-source names
R44-102's option listed. They are additive, measured at 0 sites in every tracked and untracked src file,
and only tighten the sweep. Keep them?

**Options:**
- "Keep them (Recommended)": the two names and their samples stay as planned (block 1 143 lines, sha256
  02c9fe176895194da9832f2c632b9e3d80ac2a8fb352cbb0d9be1236b85a7079); 44-22's SUMMARY cites this selection.
- "Remove them": drop both names and samples and re-measure every figure.

**Selection (orchestrator under R44-95):** "Keep them (Recommended)"

**Scope.** R44-103 extends R44-102's widening by the two names; 44-22 stays fully additive. Everything else
unchanged, including R44-56 and the unruled T-44-53c, T-44-55c, T-44-59c and T-44-66.

# Review round 10 dispositions under R44-95 (R44-104..R44-105)

Source: NOT a developer selection. Orchestrator selections under R44-95, taken on 2026-10-31 after
`44-REVIEW-GAPCLOSURE-10.md` (QR44-01..04: 0 Critical, 0 Warning, 4 Info) was committed alone at
`02e7600749`. HEAD was `02e7600749` and porcelain 268. Before selecting, the orchestrator read
`qr44-probe-a.txt` (P1-pdb-commands: no frame sweep or 44-18 site; every static leg returns). The option
marked "(Recommended)" is the one taken. The developer did not see these questions.

## R44-104, header "QR44 Info"

**Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
"messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
(R44-82 class) are not flagged. How should QR44-01..04 be disposed?

**Options:**
- "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
  found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
  variable get_field strings). QR44-02's true statement: string constants that are call arguments are
  checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
  not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
  a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
  must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
  matrix 9157-9160.
- "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
- "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.

**Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"

## R44-105, header "Full suite"

**Question:** R44-99 put the governed full suite after 44-22 and its review, and said to ask again if that
review led to another plan. R44-104 creates no further plan. Which plan is last?

**Options:**
- "44-22 is last; run it now (Recommended)": 44-22 is the last gap plan before the governed full suite. Run
  R44-88's pre-flight (test_every_swept_src_file_matches_its_head_blob alone, and git diff --quiet -- src),
  stop if either fails, then the governed six-shard full suite on HEAD, before gsd-secure-phase.
- "Plan 44-23 first".

**Selection (orchestrator under R44-95):** "44-22 is last; run it now (Recommended)"

**Scope.** R44-104 accepts QR44-01..04 as orchestrator selections under R44-95 and records the corrected
statements above. R44-105 names 44-22 as the last gap plan before the governed full suite. Unchanged: R44-56
(rows 84-85, SC5 not met) still needs a developer ruling before re-verification; T-44-53c, T-44-55c,
T-44-59c and T-44-66 stay unruled.

# Developer rulings after gsd-secure-phase (R44-106..R44-107)

Source: the developer's own AskUserQuestion selections (DEVELOPER rulings, not orchestrator selections),
two questions in one call, on 2026-10-31. They were asked after `44-SECURITY.md` was committed alone at
`73ea32d136` (214 items, 213 closed, threats_open 1: SC5-R44-56). HEAD was `73ea32d136` and porcelain 268.
No option was marked "(Recommended)". No free-text note was given.

## R44-106, header "Rows 84-85" (verbatim)

**Question:** Phase 44 has reached the point R44-95 leaves to you. Everything up to here ran unattended: gap
plans 44-21 and 44-22 are done and reviewed (last review: 0 Critical, 0 Warning), the governed full suite
passed (8459 passed, 13 expected failures, union PROBLEMS 0; 44-FULL-SUITE-2.md), and gsd-secure-phase wrote
44-SECURITY.md (73ea32d136): 213 of 214 items closed. The one open item is SC5 for crash-matrix rows 84-85
(R44-56): a crash inside the FAILED-interrupted seal of VERIFY_PACKAGE_THEN_SEAL leaves a consumed run with
no final event, exit 33 forever. It is pinned by a test but not fixed (src unchanged since 44-11).
Re-verification cannot pass while it is open. How should rows 84-85 be handled?

**Options offered:**
- "Fix in a src gap plan": Plan 44-23, a src change so a crash in the FAILED-interrupted seal still ends in
  a final event (or a defined recoverable state), with RED legs, checker, execution, review, then the full
  suite again (~3.5 h) and secure-phase again.
- "Accept as your residual": Record rows 84-85 as your accepted residual (SC5 met with a named, accepted
  exception); 44-SECURITY.md gets an accepted-risk entry citing this ruling, and re-verification proceeds.
- "Defer to a later phase": SC5 stays not met for rows 84-85; it is carried as tech debt into a later phase,
  and re-verification records Phase 44 as gaps_found on that item.

**Selection (verbatim):** "Fix in a src gap plan"

## R44-107, header "4 old rows" (verbatim)

**Question:** The security auditor marked the four never-ruled threats T-44-53c, T-44-55c, T-44-59c and
T-44-66 as CLOSED because later plans added mitigations for what they describe (rows and completeness
checks from 44-14..44-16 under R44-51/R44-53; R44-54 and the full suite for T-44-59c). It accepted nothing
on your behalf. Is that closure acceptable?

**Options offered:**
- "Closed by later mitigation": Record your ruling that T-44-53c, T-44-55c, T-44-59c and T-44-66 are closed
  by the later mitigations the audit names; they stop being 'unruled'.
- "Mark as superseded": Record them as superseded by the named later rows rather than closed in their own
  right.
- "Review each first": I put each one to you separately with its evidence before anything is recorded.

**Selection (verbatim):** "Closed by later mitigation"

**Scope.**
- R44-106 supersedes R44-56's open status as to disposition: rows 84-85 are to be FIXED by a src gap plan
  44-23 (a crash inside the FAILED-interrupted seal of VERIFY_PACKAGE_THEN_SEAL must still end in a final
  event, or in a defined recoverable state), with RED legs, plan-checker, execution and a review round,
  followed by the governed full suite again and gsd-secure-phase again. SC5 stays not met until that fix is
  verified. A src change is authorized for this purpose only; everything CLAUDE.md section Scope forbids
  stays forbidden.
- R44-107: T-44-53c, T-44-55c, T-44-59c and T-44-66 are closed by the later mitigations 44-SECURITY.md
  names; they are no longer unruled.
- R44-95's delegation continues to apply to the loop around 44-23 (its checker, review and suite-timing
  questions), recorded as orchestrator selections. Unchanged: R44-75..R44-105.

# Developer rulings on src gap plan 44-23 (R44-108..R44-109)

Source: the developer's own AskUserQuestion selections (DEVELOPER rulings), two questions in one call, on
2026-10-31, asked after gsd-planner wrote the draft `44-23-PLAN.md` (uncommitted, before any plan-checker
round) and returned UNRULED ITEMS U1-U4. HEAD was `6874fcde90` and porcelain 269 (268 plus the draft plan).
Each question marked one option "(Recommended)" (the planner's or orchestrator's recommendation). No
free-text note was given.

## R44-108, header "U1 finding" (verbatim)

**Question:** Src gap plan 44-23 is drafted (not yet checked). Design: FINISH_SEAL learns to finish the one
record shape a crash in the FAILED-interrupted seal leaves, so rows 84-85 now end in their final event
(FAILED, exit 31) on the next ordinary invocation, and the finished run is byte-identical to row 86's. But,
exactly like row 86, its seal check still reports TERMINAL_PACKAGE_PRESENCE_MISMATCH (the unverified package
stays beside the FAILED record). Row 86 carries that finding under your R44-13. R44-106 ruled the final
event, not this finding. How should rows 84-85's remaining finding be handled?

**Options offered:**
- "Exempt like row 86 (Recommended)": A new R44_106_FINISHED_ROWS = (84, 85) constant exempts exactly row
  86's problem string for these two rows; SC5 counts as met for 84-85 with this named finding, citing this
  ruling. Planner's recommendation.
- "Widen R44-13 to 84-86": Fold 84-85 into R44_13_RULED_ROWS = (84, 85, 86), extending R44-13 itself rather
  than adding a new constant.
- "No exemption; re-plan": The finding must not be exempted; the planner redesigns (a seal-clean outcome
  would change row 86 and overturn R44-13).

**Selection (verbatim):** "Exempt like row 86 (Recommended)"

## R44-109, header "U2-U4 edits" (verbatim)

**Question:** 44-23 must change existing test lines because the fix flips pinned behaviour: 54 lines in the
crash matrix (E1-E8) -- rows 84/85's expected outcome ('-'/33 to FAILED/31), EXTRA_SEAL_NEXT entries,
SC5_UNRULED_EXCEPTION_ROWS (84, 85) to (), comments/docstring, one elif gaining the new constant, and
deleting the 44-16 pin test_sc5_is_not_met_for_rows_84_and_85_under_r44_56 (replaced by a new test
asserting no row is exempted from the final-event check). Plus src entry: 2 lines changed, 44 added. Also:
12 older comments saying 'SC5 not met for rows 84-85' would be left as history, and the crash-matrix
estimate refreshed 2 2. Permit these?

**Options offered:**
- "Permit all as named (Recommended)": Permit exactly E1-E8 (54 removed lines, named in the plan), leave the
  12 older comments as history superseded by the new block header, and the 2 2 estimate refresh;
  edit-check scripts verify the exact lines. 44-SECURITY.md rows citing the deleted pin are re-pointed at
  the next secure-phase.
- "Permit, but update comments": As above, plus also rewrite the 12 older 'SC5 not met' comments (more
  non-additive lines, named in the plan).
- "Keep the old pin": Do not delete test_sc5_is_not_met_for_rows_84_and_85_under_r44_56; the planner must
  find a way to keep it (it asserts the old behaviour, so it would have to be inverted rather than kept).

**Selection (verbatim):** "Permit all as named (Recommended)"

**Scope.**
- R44-108: rows 84-85's remaining TERMINAL_PACKAGE_PRESENCE_MISMATCH finding after the 44-23 fix is exempted
  through a new R44_106_FINISHED_ROWS = (84, 85) constant naming exactly row 86's problem string; SC5 counts
  as met for rows 84-85 with this named finding once 44-23 is verified. R44-13 is not widened.
- R44-109 permits in 44-23 exactly the named crash-matrix edits E1-E8 (54 removed lines, including deleting
  test_sc5_is_not_met_for_rows_84_and_85_under_r44_56, replaced by a new test), the src change to
  src/hayes_verify/run_service_entry.py (2 lines changed, 44 added, under R44-106), the 2 2 crash-matrix
  estimate refresh, and leaving the 12 older "SC5 not met" comments unedited as history. Edit-check scripts
  verify the exact lines. The next gsd-secure-phase re-points the 44-SECURITY.md rows that cite the deleted
  pin. Nothing else may be edited.
- R44-95 continues to apply to the 44-23 checker/review/suite-timing loop. Unchanged: R44-75..R44-107.

# Developer rulings on review 44-REVIEW-GAPCLOSURE-11 (R44-110..R44-112) and orchestrator selections (R44-113..R44-115)

Source for R44-110..R44-112: the developer's own AskUserQuestion selections (DEVELOPER rulings), three
questions in one call, on 2026-10-31, asked after gsd-code-reviewer wrote `44-REVIEW-GAPCLOSURE-11.md`
(SR44-01..08: 0 Critical, 3 Warning, 5 Info) over 44-23. HEAD was `409490bc38`. Each question marked one
option "(Recommended)" (the orchestrator's recommendation). No free-text note was given. Before asking,
the orchestrator reran the reviewer's in-memory probe (`probe_acquiring.py`, no file written) and read
`run_service_entry.py:1255-1331`; SR44-01's output reproduced and SR44-02's path exists as described.

## R44-110, header "SR44-02" (verbatim)

**Question:** Review SR44-02 (44-REVIEW-GAPCLOSURE-11.md, Warning): the 44-23 fix finishes only a FAILED
record with reason SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION. Suppose an unexpected exception escapes
_seal(SEALED) after the package is published (run_service_entry.py :1302-1327), and the run then crashes
before its final event. The FAILED SVC_RUN_RAISED_UNEXPECTEDLY record left beside the package still ends
with no final event and exit 33 forever, the same SC5 failure R44-106 fixed for rows 84-85. Only a fault
after the publish reaches it, and no crash-matrix row covers it. One T2 test leg now pins the refusal. How
should it be handled?

**Options offered:**
- "Widen in gap plan 44-24 (Recommended)": src change: the helper accepts {INTERRUPTED,
  RAISED_UNEXPECTEDLY}; T2's RAISED leg becomes a finished leg (FAILED, exit 31, duplicates exit 33 as row
  86), with RED legs, checker, review, then full suite and secure-phase.
- "Accept as your residual": No src change. The RAISED shape is recorded as an accepted residual
  (fault-only reachability). T2 leg's docstring is amended to say the refusal is a ruled residual;
  44-SECURITY.md gets an accepted-risk row citing this ruling.
- "Defer to a later phase": Carry it as tech debt; re-verification records it as a known gap.

**Selection (verbatim):** "Widen in gap plan 44-24 (Recommended)"

## R44-111, header "src docs" (verbatim)

**Question:** Review SR44-04/SR44-05 (Info) are wrong docstrings in src/hayes_verify/run_service_entry.py.
The new helper's docstring (:795-805) says it targets only the VERIFY arm's record, but it cannot tell
that record from the identical R11 one. The _sealed_consistent docstring (:762-766) lists two callers,
and there are now three. Fixing either is a non-additive src edit, which R44-106 does not cover. Fix them?

**Options offered:**
- "Fix in 44-24 (Recommended)": Permit rewording exactly those two docstrings (named lines, edit-check
  verified), in the same src commit as any SR44-02 change, or as a docstring-only src commit if SR44-02 is
  accepted.
- "Leave; note in review": No src edit; the inaccuracy is recorded in the review disposition only.

**Selection (verbatim):** "Fix in 44-24 (Recommended)"

## R44-112, header "Stale text" (verbatim)

**Question:** Review SR44-08 (Info): four test docstrings R44-109 left unedited as history (crash matrix
:5051, :5755, :7246, :8574) belong to tests that still run, and each says 'SC5 is not met for rows
84-85', the opposite of what the tests now require. SR44-06 (Info): SC5_UNRULED_EXCEPTION_PROBLEMS and
its branch (:4100, :4517) are now dead code. Edit them?

**Options offered:**
- "Reword the 4, keep dead code (Recommended)": Permit a named non-additive rewording of those 4
  docstring lines in 44-24; leave SC5_UNRULED_EXCEPTION_PROBLEMS and its branch (harmless while T4 pins
  the rows at ()), adding a pin that it stays unused.
- "Reword 4 and remove dead code": Also delete the dead constant and branch (more non-additive lines,
  named in the plan).
- "Leave all as history": No edits; record in the review disposition.

**Selection (verbatim):** "Reword the 4, keep dead code (Recommended)"

## Orchestrator selections under R44-95 (not developer rulings)

- R44-113 (SR44-01, Warning): fix in 44-24 additively. Pin that the helper's last_state and `stopped_at`
  checks are jointly load-bearing (an in-memory leg removing both must finish a residue the shipped
  helper refuses), and correct the false "_sealed_consistent also refuses ACQUIRING" claim in the 44-24
  SUMMARY and threat register (the committed 44-23 PLAN, SUMMARY and T-44-122 are not edited; the 44-24
  SUMMARY records the correction). Recommended option of the orchestrator's own triage.
- R44-114 (SR44-03, Warning): fix in 44-24 additively. Each T2 refused leg asserts, through a delegating
  spy, that the helper was consulted and returned False, so a refusal before the helper cannot pass.
- R44-115 (SR44-07, Info): no 44-24 change; the next gsd-secure-phase re-points T-44-76, T-44-83,
  T-44-83b, T-44-83c and SC5-R44-56 (as R44-109 already orders). SR44-06 is ruled by R44-112.

**Scope.**
- R44-110 authorizes a src change in gap plan 44-24 for this purpose only: the stray-package finish
  helper also accepts a FAILED SVC_RUN_RAISED_UNEXPECTEDLY record (all its other checks unchanged), and
  T2's RAISED leg becomes a finished leg. RED legs, plan-checker, execution and a review round follow,
  then the governed full suite and gsd-secure-phase again. Changing T2's existing RAISED leg is a
  non-additive test edit the plan must name line by line.
- R44-111 permits rewording exactly the two named docstrings in src/hayes_verify/run_service_entry.py
  (:762-766 and :795-805), named line by line and verified by an edit-check script.
- R44-112 permits rewording exactly the four named docstring lines (crash matrix :5051, :5755, :7246,
  :8574), keeps SC5_UNRULED_EXCEPTION_PROBLEMS and its branch, and requires a new pin that it stays
  unused. Nothing else non-additive is permitted.
- Everything CLAUDE.md section Scope forbids stays forbidden. R44-95 continues to apply to the 44-24
  checker/review/suite-timing loop. Unchanged: R44-75..R44-109.

# Developer rulings on draft gap plan 44-24 (R44-116..R44-117) and orchestrator selections (R44-118..R44-119)

Source for R44-116..R44-117: the developer's own AskUserQuestion selections (DEVELOPER rulings), two
questions in one call, on 2026-10-31, asked after gsd-planner wrote the draft `44-24-PLAN.md` (uncommitted,
before any plan-checker round) and returned UNRULED ITEMS U1-U5. HEAD was `d155e25276` and porcelain 269
(268 plus the draft plan). Each question marked one option "(Recommended)" (the orchestrator's
recommendation). No free-text note was given.

## R44-116, header "Test text" (verbatim)

**Question:** Gap plan 44-24 is drafted, not yet checked. Rewording only what R44-112 named leaves a broken
sentence in one crash-matrix docstring: the claim starts on :8573 and only :8574 is permitted. After the
RAISED widening, T2's own docstring (:9239, :9245) says the helper 'finishes only the VERIFY arm's FAILED
record' and talks of 'two finishable shapes', and both become untrue. Permit these extra test-line
rewordings?

**Options offered:**
- "Permit :8573, :9239, :9245 (Recommended)": Three more named non-additive docstring lines in the crash
  matrix, verified line by line by the edit-check script.
- "Permit :8573 only": Fix the broken sentence; T2's docstring keeps its old text plus an added comment
  saying it predates R44-110.
- "No extra edits": Keep the plan as drafted: :8574 alone, plus additive comments.

**Selection (verbatim):** "Permit :8573, :9239, :9245 (Recommended)"

## R44-117, header "src text" (verbatim)

**Question:** In src/hayes_verify/run_service_entry.py, the _existing_run docstring (:956-957) and the
FINISH_SEAL comment (:1120-1121) still name only the VERIFY arm's record. After R44-110 the helper also
finishes RAISED records, and it never could tell VERIFY's record from R11's. R44-111 permitted only the
two docstrings at :762-766 and :795-805. Reword these four src lines as well?

**Options offered:**
- "Reword them in commit S (Recommended)": Four more named non-additive src comment/docstring lines in
  the same src commit; no behaviour change; edit-check verified.
- "Leave them": Keep them unedited; the 44-24 SUMMARY records them as stale text.

**Selection (verbatim):** "Reword them in commit S (Recommended)"

## Orchestrator selections under R44-95 (not developer rulings)

- R44-118 (U4): keep T5 and its one new in-memory one-shot fault at the SEALED seal (reusing
  `_raise_planted_uncoded_error` and `crashing_seam`), so the RAISED residue is driven end to end; the
  fault-only reachability stays recorded as accepted under R44-110 (T-44-136). The planner's
  recommendation as drafted.
- R44-119 (U5): permit the `2 2` crash-matrix estimate refresh in `tests/suite_estimates.json` for 44-24,
  as R44-109 permitted it for 44-23 (a measured-runtime record, no assertion changed).

**Scope.**
- R44-116 permits, in addition to R44-112's four lines, exactly crash matrix :8573, :9239 and :9245
  (line numbers at HEAD `d155e25276`), named line by line and verified by the edit-check script.
- R44-117 permits, in addition to R44-111's two docstrings, exactly src/hayes_verify/run_service_entry.py
  :956-957 and :1120-1121 (line numbers at HEAD `d155e25276`), comment/docstring text only, in commit S,
  verified by the edit-check script.
- Nothing else non-additive is permitted. R44-95 continues to apply to the 44-24 checker/review/suite
  loop. Unchanged: R44-75..R44-115.

# Developer rulings on review 44-REVIEW-GAPCLOSURE-12 (R44-120..R44-121)

Source: the developer's own AskUserQuestion selections (DEVELOPER rulings), two questions in one call, on
2026-10-31, asked after gsd-code-reviewer wrote `44-REVIEW-GAPCLOSURE-12.md` (UR44-01..07: 0 Critical,
0 Warning, 7 Info) over 44-24. HEAD was `202d3454f6`. Each question marked one option "(Recommended)" (the
orchestrator's recommendation). No free-text note was given.

## R44-120, header "UR44-03" (verbatim)

**Question:** Review UR44-03 (44-REVIEW-GAPCLOSURE-12.md, Info): run_service_entry.py :1305-1314. A run's
package publish can be refused because a package file already exists (STORE_RECORD_EXISTS). It then seals
FAILED PACKAGE_PUBLISH_REFUSED beside that package. If it crashes before its final event, the run stays exit
33 forever, the same SC5 shape as before. Only a tampered store or a foreign writer can plant the
pre-existing package; the run's own code path never does. Nothing records it as accepted. How should it be
handled?

**Options offered:**
- "Accept as residual (Recommended)": No src change. Record it as an accepted residual (reachable only by
  store tampering or a foreign writer); the next gsd-secure-phase adds an accepted-risk row citing this
  ruling. Proceed to the full suite.
- "Fix in gap plan 44-25": Another src gap plan widening the finish to this shape too, with checker, review,
  then full suite (~another 3-4 h of loop before the suite).

**Selection (verbatim):** "Accept as residual (Recommended)"

## R44-121, header "Info items" (verbatim)

**Question:** Review UR44-01/UR44-02 (Info) are two remaining src docstring inaccuracies in
run_service_entry.py. :960-961 says 'a FAILED record' but only two reasons are accepted. :802-806 says
'byte for byte the uncrashed seal', which is not true for the R11 shape or the pre-publish RAISED shape.
Fixing them is a non-additive src edit needing another src gap plan. UR44-04/05/06 (test-coverage and
wording Info) are additive or test-text items. What should happen to these Info items?

**Options offered:**
- "Accept all; record only (Recommended)": No further plan. UR44-01/02/04/05/06 are accepted as recorded in
  the review; UR44-07 goes to the next gsd-secure-phase (re-point the deleted pin's citations, note
  T-44-122's superseded text, and cite repository checks instead of scratchpad-only scripts where
  possible). 44-24 is the last plan before the full suite.
- "Fix in gap plan 44-25": One more gap plan for the docstrings (src, non-additive) and the UR44-04
  coverage additions, with checker and review, then the full suite.

**Selection (verbatim):** "Accept all; record only (Recommended)"

**Scope.**
- R44-120: the FAILED SVC_PACKAGE_PUBLISH_REFUSED (cause STORE_RECORD_EXISTS) record beside a pre-existing
  package, crashed before its final event, is an accepted residual (reachable only by store tampering or
  a foreign writer). No src change. The next gsd-secure-phase adds an accepted-risk row citing R44-120.
- R44-121: UR44-01, UR44-02, UR44-04, UR44-05 and UR44-06 are accepted as recorded in
  44-REVIEW-GAPCLOSURE-12.md; no gap plan 44-25. UR44-07 (and SR44-07) go to the next gsd-secure-phase.
  44-24 is the last plan before the governed full suite, which runs next after the R44-88 pre-flight.
- Unchanged: R44-75..R44-119. Everything CLAUDE.md section Scope forbids stays forbidden.
