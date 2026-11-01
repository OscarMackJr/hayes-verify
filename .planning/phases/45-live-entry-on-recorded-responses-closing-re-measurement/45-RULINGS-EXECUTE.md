---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
date: 2026-11-01
source: the orchestrator's own AskUserQuestion in the /gsd-execute-phase 45 session, one call of one question, after the 45-03 executor raised an S15 developer stop following its source commit b3ac4bc5e4
covers: R45-04 (the four tests/test_run_service_crash_matrix.py run-service module pins); nothing else
---

# Phase 45: developer rulings during execution

The selection was the first option, marked "(Recommended)". The orchestrator relayed it, and selecting
it is the developer's ruling. No free-text note was given. The question and option texts below are the
text shown to the developer.

Before asking, the orchestrator reproduced the stop at HEAD 3cc5fead9c+b3ac4bc5e4. It ran the four
named nodes of `tests/test_run_service_crash_matrix.py` and got `4 failed in 1.31s`. It also measured
the pins by AST: `TRACKED_RUN_SERVICE_FILES` 7, `RUN_SERVICE_MODULE_NAMES` 8 (:4795),
`RUN_SERVICE_REACH_NAMES` 16 (:5396) and `RUN_SERVICE_IMPORT_CLOSURE` 17 (:7917).

## R45-04, header "45-03 S15" (verbatim)

**Question:** 45-03 stopped (S15) after its source commit b3ac4bc5e4. I reproduced 4 failures, all in
tests/test_run_service_crash_matrix.py. Each comes from a pin that lists the run-service modules by
name and has no entry for the new run_service_retained module (D45-09):
(1) TRACKED_RUN_SERVICE_FILES lists 7 names; the listing on disk now has 8.
(2) RUN_SERVICE_MODULE_NAMES (8) and its RUN_SERVICE_MODULES list: entry now binds run_service_retained.
(3) RUN_SERVICE_REACH_NAMES (16).
(4) RUN_SERVICE_IMPORT_CLOSURE (17); this matches the D45-09 MEASURED_CLOSURE 17->18 bump.
The fix is additive and confined to that one file: add one name to each pin (7->8, 8->9, 16->17,
17->18) and import the module into RUN_SERVICE_MODULES. Docstrings that say "seven names" would change
to "eight". No assertion is weakened, and no src file or other test changes. D45-09 lists the only
permitted count bumps and these four are not among them, so this needs your ruling. How should Phase 45
proceed?

**Options offered:**
- "Authorize the four additions (Recommended)": A continuation executor adds run_service_retained to the
  four crash-matrix pins (7->8, 8->9, 16->17, 17->18) and to RUN_SERVICE_MODULES, in its own commit. It
  then re-runs every test_run_service_*.py and the DEMO-0 check, and finishes 45-03. Recorded as R45-04.
  Nothing else moves.
- "Stop the phase": Leave b3ac4bc5e4 committed with the 4 crash-matrix tests red, and stop Phase 45 for
  re-discussion of D45-09.
- "Revert 45-02/45-03 source": Hand-revert the run_service_retained module and the entry wiring, and
  replan with a design that adds no module the crash matrix counts. This would contradict D45-09's
  one-new-module ruling.

**Selected:** "Authorize the four additions (Recommended)"

**Scope.** The ruling covers only the edits named in the question, all in
`tests/test_run_service_crash_matrix.py`:
- one `hayes_verify.run_service_retained` / `run_service_retained.py` entry in each of the four pins;
- the module in `RUN_SERVICE_MODULES`;
- the "seven names" docstring wording that those pins' tests carry.

Any other count change, or any edit to another file to make these tests pass, is still a developer stop.

## R45-05 and R45-06 (one call, two questions), after the pre-freeze code review

Source: the orchestrator's own AskUserQuestion, one call of two questions, after `45-REVIEW.md`
(committed alone at 1a1f8413ba) and before plan 45-06's freeze. Before asking, the orchestrator
reproduced CR45-C1 and CR45-C2 with its own scratch test, which printed `C1 SEALED None`,
`C2 replay substituted-tampered ()` and `C2 replay fresh-bound ('REPLAY_STOP_DIFFERS',)`. For R45-05 the
selection was the first option, marked "(Recommended)". For R45-06 it was all three options, each
marked "(Recommended)". Selecting them is the developer's ruling. No free-text note was given.

### R45-05, header "CR45 gaps" (verbatim)

**Question:** Code review before the SHARD-05 freeze found 2 Criticals, and I reproduced both
independently. CR45-C1: a fixture-only run whose --fixture-dir points at a retained set's materialised/
directory seals the retained package with retained_set_sha256 null and no target check, so the inner
document is emitted without its outer record (an SC3/D45-03 gap). CR45-C2: replay of a FAILED retained
run compares only refusal codes. It returns () over a substituted, tampered set and REPLAY_STOP_DIFFERS
over the bound set itself. Test 7 in tests/test_run_service_retained_recovery.py (written by 45-04)
asserts that inverted behaviour. The standing rule says gap-close Criticals, but the C2 fix changes test
7's assertions, which is your call. How should the gap plan 45-08 run, before 45-06's freeze?

**Options offered:**
- "Fix C1+C2, flip test 7 (Recommended)": Gap plan 45-08 does three things. It refuses a fixture-only run
  whose fixture carries fixture:retained/ aliases, both at acceptance and in stage 2. For a retained
  FAILED replay it requires a set-digest match, otherwise REPLAY_CORPUS_MISMATCH, and binds the stored
  cause_code. It changes test 7 to expect REPLAY_CORPUS_MISMATCH over the substituted set and () over the
  bound set. It adds load-bearing legs and reuses only the 14 existing cause codes and existing
  reason/finding codes; any new code or count is a stop.
- "Fix C1 only, defer C2": Close C1 now. Carry C2 as disclosed debt into the Phase 46 review packet, and
  leave test 7 as written.
- "Stop for re-discussion": Pause Phase 45 before the freeze and discuss both findings.

**Selected:** "Fix C1+C2, flip test 7 (Recommended)"

### R45-06, header "Warnings" (verbatim, multi-select)

**Question:** Which of the review's Warnings should 45-08 also fix? All fixes are additive and reuse
existing cause codes. CR45-W2 (package published before the seal check) stays carried, as threat
T-45-31 already accepts it.

**Options offered:**
- "W3+W4 verify gaps (Recommended)": W3: a FIXTURE_SUPPLIED index entry's fixture_corpus_sha256 is never
  checked (a forged f*64 passes). W4: a retained response's provenance status/error is never checked
  (status 500 passes). Both are fail-opens in verification.
- "W5 vacuous gate tests (Recommended)": Two *_is_load_bearing tests in
  tests/test_run_service_retained_gates.py (:158, :459) assert only the stub's return value. Rewrite
  their disarm legs to exercise the real gate.
- "W1 acceptance TOCTOU (Recommended)": The target is checked on one read of the set and the digest is
  bound from a second read. Check both on one verified view, and re-check the target in stage 2.

**Selected:** "W3+W4 verify gaps (Recommended)", "W5 vacuous gate tests (Recommended)", "W1 acceptance
TOCTOU (Recommended)"

**Scope.** These rulings cover CR45-C1, CR45-C2 (including the test 7 assertion change), CR45-W1,
CR45-W3, CR45-W4 and CR45-W5. CR45-W2 and CR45-W6 stay carried: W6 is closed by C1's natural-path test.
CR45-I1..I5 are not ruled. A new reason, cause or finding code, any other count change, or any other
assertion change is still a developer stop.

## Orchestrator record after re-review 2 (no developer question asked; not a developer ruling)

`45-REVIEW-2.md` reviewed the gap commit 8eb1c66549. It reports CR45R2-C1 Critical, three Warnings
(W1..W3) and three Info items (I1..I3). The orchestrator reproduced CR45R2-C1 independently with its own
scratch test. A retained run made to raise in acquisition ends FAILED `SVC_RUN_RAISED_UNEXPECTEDLY`. Its
replay printed `()` over the bound set and `()` over an empty directory.

**Reading of R45-05 (orchestrator, recorded here so it can be checked).** R45-05's selected option says
"For a retained FAILED replay it requires a set-digest match, otherwise REPLAY_CORPUS_MISMATCH". The
text names no reason class, so it covers every FAILED replay of a manifest with a non-null
`retained_set_sha256`. Plan 45-08 implemented it for `SVC_FIXTURE_ASSEMBLY_REFUSED` only. CR45R2-C1 is
therefore an incomplete implementation of R45-05, and gap plan 45-09 completes it under R45-05. The same
option says "refuses a fixture-only run whose fixture carries fixture:retained/ aliases". CR45R2-W1's
case and path variants of that alias are the same alias, so 45-09 also closes them under R45-05.

**Agent selections under the standing delegation** (developer ruling 2026-09-17, reaffirmed 2026-11-01,
"keep going, run unattended"; "decide Criticals and design questions yourself and report afterwards"):
45-09 also fixes CR45R2-W2 (refuse a retained set that serves no retained record) and CR45R2-W3 (no raw
traceback from a malformed set in replay). Both are recorded as orchestrator selections, not developer
rulings. CR45R2-I1..I3 are carried.

**Limits that still stop for the developer:**
- a new reason, cause or finding code;
- any count or pin change;
- any change to an existing test's assertion, including one that today asserts `()` for a FAILED retained replay.

## R45-07 and R45-08 (one call, two questions), on 45-VERIFICATION.md's two human items

Source: the orchestrator's own AskUserQuestion, one call of two questions, after `45-VERIFICATION.md`
(status human_needed, 5/5, committed alone at d400aedebd). Each selection was the first option, marked
"(Recommended)". Selecting it is the developer's ruling. No free-text note was given.

### R45-07, header "CR45R3-W1" (verbatim)

**Question:** Phase 45 verification scored 5/5 with no gaps but stays human_needed on two judgements.
First, CR45R3-W1: the retained-alias check refuses every true alias spelling (case, ./, /, backslash,
//, supplied), but not look-alike sources such as 'fixture: retained/', 'fixture:retained_/',
'fixture:re-tained/', a zero-width space, a Cyrillic 'а', or '%2F'. A fixture-only run over such a
hand-edited manifest seals SEALED without an outer record. Its package is not byte-identical to the
retained package, and nothing downstream reads those strings as retained. Fixing it now changes src
after the SHARD-05 freeze, which voids the ~2.6 h measurement and forces a repeat. How should
CR45R3-W1 be handled?

**Options offered:**
- "Carry as disclosed debt (Recommended)": Keep the measurement. List CR45R3-W1 in the Phase 46 review
  packet as carried debt, with its reproduction. A later milestone can add an ASCII allowlist for
  fixture sources.
- "Fix now and re-measure": Gap plan 45-10 adds an ASCII allowlist (or equivalent) for fixture source
  strings. Then 45-06's gate and 45-07's six shards are repeated at a new frozen commit (several hours).

**Selected:** "Carry as disclosed debt (Recommended)"

### R45-08, header "Dirty tree" (verbatim)

**Question:** Second: the six shards ran with four pre-session uncommitted edits in the working tree:
tests/demo3_run_request_draft.py (your pending re-pin, imported by several demo3 tests) and three
scripts/ Wave 2D files. The Phase 44 suite ran the same way. The record names commit 34b8330f96, and
45-07-SUMMARY discloses the four files, so 'the tree at the frozen commit' describes committed trees,
not the exact executing tree. Do you accept the SHARD-05 record with that disclosure?

**Options offered:**
- "Accept with disclosure (Recommended)": Accept SUITE-MEASURE-PHASE-45.json as recorded. The disclosure
  is carried into the Phase 46 review packet, as at Phase 44.
- "Re-measure on a clean tree": You first commit or set aside your four edits yourself; agents may not
  stash or reset here. Then the six shards are repeated.

**Selected:** "Accept with disclosure (Recommended)"

**Scope.** These two rulings resolve only the two human items in 45-VERIFICATION.md. Both the carried
debt and the disclosure must appear in the Phase 46 review packet.
