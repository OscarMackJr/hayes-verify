# Phase 43 review rulings (R43-15, R43-16)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-21, after the code review
`43-REVIEW.md` (committed alone at `d51818aa36`). The questions and selections below are verbatim.
This record adds nothing beyond what was selected. CR43-05 and CR43-02 were selected for the gap
plan without a stated method; their method is asked separately and recorded in its own section
when ruled.

## R43-15, header "CR43-01" (verbatim)

**Question (verbatim):** CR43-01 (Critical, confirmed): the `-m` command accepts relative paths for
all five path flags. They resolve against the working directory, which D43-16 forbids ("Nothing
comes from ... the cwd"). The T-43-48 test passes only absolute paths, so it cannot go RED. How
should the gap plan fix it?

**Selection (verbatim):** "Refuse non-absolute (Recommended)"

**Option description (verbatim):** In `main`, after parsing: any of `--request`,
`--authorization`, `--fixture-dir`, `--store-root` or `--repository-root` that is not absolute, or
is empty, is exit 35 with nothing read or written. The parser's token grammar (R43-14) is
unchanged. Add a relative-path test that can go RED, and add absolute/resolve/realpath/abspath to
the location gate's names.

## R43-16, header "Warnings" (verbatim, multi-select)

**Question (verbatim):** The review also found 5 Warnings. Two were reproduced as contradicting a
ruling: CR43-04 (a non-object JSON manifest opens a run then BLOCKs, where R43-03 says exit 35 with
nothing written) and CR43-05 (a BLOCKED run permanently occupies the run id, so a corrected retry
gets exit 33, against D43-10's intent). The others are CR43-02 (repository-root files are
unpinned), CR43-03 (package presence is not bound to terminal_state) and CR43-06 (the
missing-source test cannot go RED). Which go into the gap plan?

**Selections (verbatim):** "CR43-04 manifest", "CR43-03 + CR43-06", "CR43-05 retry",
"CR43-02 repo pin"

**Option descriptions (verbatim):**
- "CR43-04 manifest": Make a JSON manifest that is not an object refuse at exit 35 before any run
  opens, as an absent manifest already does (R43-03).
- "CR43-03 + CR43-06": Bind package presence to terminal_state in seal_problems/replay, and make
  the missing-source test able to go RED. These are test and refusal-path tightening, with no ruled
  behaviour changed.
- "CR43-05 retry": A behaviour decision about D43-10/R43-11: whether a BLOCKED run may be
  superseded. Choosing this adds a follow-up question about how, before anything is planned.
- "CR43-02 repo pin": Pin the criteria, design records and package schema read from
  --repository-root. This is larger and touches D43-02.

## R43-17, header "CR43-05" (verbatim)

**Question (verbatim):** CR43-05: a run that BLOCKs on an input check (e.g.
SVC_APPLICABILITY_NOT_BOUND, exit 30) has already written its manifest under the request's run id,
so a corrected retry with the same authorization gets STORE_RECORD_EXISTS (exit 33) forever in that
store. How should Phase 43 handle it?

**Selection (verbatim):** "Pre-run checks (Recommended)"

**Option description (verbatim):** Move the input checks that need no store (applicability binding
against the request's own pin, and the like) before submit_request, so they refuse at exit 35/34
with nothing written and the authorization stays usable. Store-dependent checks still BLOCK after
opening. This changes D43-10/R43-11's ordering for those checks.

## R43-18, header "CR43-02" (verbatim)

**Question (verbatim):** CR43-02: the criteria ruling, the design record, the design ruling and
both package schemas are read from `--repository-root` with no pin, so a substituted tree seals
SEALED with exit 0. How should they be pinned?

**Selection (verbatim):** "Entry pin table (Recommended)"

**Option description (verbatim):** A closed `PINNED_BOUND_FILE_SHA256S` table in run_service_entry
(five digests measured from the tree at HEAD). `main` checks it before submission (exit 34, nothing
written), as for the applicability file. `run` checks it before CONSUMED (BLOCKED). The manifest
schema is unchanged.

## Not ruled

- Which input checks count as "need no store" under R43-17. The option says "applicability binding
  against the request's own pin, and the like". The gap planner must list each check it moves,
  with the reason it needs no store. Any check whose classification is not plain is a developer
  stop, not a planner choice.
- How R43-17's pre-run refusals map onto the existing exit codes 35/34. The planner proposes the
  mapping, and anything outside 34/35 is a developer stop.
- The Info findings CR43-07..CR43-11 were not asked about and are not ruled.

## R43-19, header "CR43-05 how" (verbatim)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-22: plan 43-10 Task 1's blocking
checkpoint, with the question and options exactly as that plan prepared them.

**Question (verbatim):** R43-17 left two things to the planner: which input checks 'need no
store', and how a pre-run refusal maps onto exits 34/35. The proposal: (1) the applicability-binding
check runs before submit_request as a copy over the request's own in-memory manifest, and the
post-open check stays; (2) the fixture-readable and corpus-match checks stay post-open, because
their pre-run form is already R43-03's acceptance read and what they check is a change after the
run opens; (3) the bound-file check stays where R43-18 put it; (4) a pre-run refusal is exit 34
with reason SVC_APPLICABILITY_NOT_BOUND and nothing written, and it runs only for a request the pure
contract accepts. How should CR43-05 be implemented?

**Selection (verbatim):** "Pre-run copy, exit 34 (Recommended)"

**Option description (verbatim):** all four points as proposed.

## R43-20, header "FAILED pkg" (verbatim)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-22, in the same call as R43-19.
The question covers the FAILED cases that the reviewer flagged and R43-16's option text did not
name.

**Question (verbatim):** CR43-03 ("package present iff SEALED"): the reviewer said two FAILED cases
need a decision, and R43-16's option text did not name them. In a FAILED run whose package publish
was refused (PUBLISH_REFUSED), or that raised unexpectedly after the package was written
(RAISED_UNEXPECTEDLY), a package file may exist beside a FAILED record. Plan 43-08 currently treats
any package beside a non-SEALED record as a presence finding, and edits the
`failed_package_publish_refused` SC1 matrix row to expect it. Is that right?

**Selection (verbatim):** "Strict iff SEALED (Recommended)"

**Option description (verbatim):** As planned: a package beside any BLOCKED or FAILED record is
TERMINAL_PACKAGE_PRESENCE_MISMATCH, including the two FAILED cases; the SC1 matrix row edit (43-08
E4) stands.

## R43-21, header "GC43 gaps" (verbatim, multi-select; superseded in part by R43-23)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-22, after the gap-closure re-review
`43-REVIEW-GAPCLOSURE.md` (committed alone at `3eea015cf9`).

**Question (verbatim):** The gap-closure re-review (43-REVIEW-GAPCLOSURE.md, 3eea015cf9) closed
CR43-01..06 as ruled, with 0 Critical. It raised 2 new Warnings and 8 Info items. GC43-WR-01: run()
checks the bound-file pin once, before build_document re-reads the files, and replay of a SEALED
run never re-checks the pin. A file changed after the check (reproduced) seals SEALED, exit 0, and
replays clean over the same tree. GC43-WR-02: the location gate counts (module, name) pairs, not
sites. It says 8, but there are 15 sites, so a new .absolute() in the store passes unseen. Which go
into another gap plan before verification?

**Selections (verbatim):** "GC43-WR-01 window", "GC43-WR-02 sites", "Docstrings IN-01..04",
"None: accept, verify"

**Option descriptions (verbatim):**
- "GC43-WR-01 window": Close the check-then-use window and the SEALED-replay gap. Needs a new FAILED
  stop code or replay code (a D43-12 table change); the method is the next question.
- "GC43-WR-02 sites": Make the location gate count (module, name, line) sites, pin the 15 measured
  sites, add a planted second .absolute() so it can go RED, and fix the docstring. Test-only.
- "Docstrings IN-01..04": Correct the stale run_service_entry.py docstrings (module paragraph,
  main's Order:, SC1 classes, the 'opens no file' claim). Comments only, no behaviour change.
- "None: accept, verify": Plan nothing more. Record WR-01 and WR-02 as accepted with an accept
  threat row each, and go straight to gsd-verifier.

The selections contradict each other (the last excludes the first three). The orchestrator did not
infer which was meant and asked again (R43-23).

## R43-22, header "WR-01 how" (verbatim)

Asked in the same call as R43-21.

**Question (verbatim):** If GC43-WR-01 goes into the gap plan: how should the bound-file window be
closed?

**Selection (verbatim):** "Recheck + replay code (Recommended)"

**Option description (verbatim):** run() re-runs the bound-file chain after build_document and
before sealing; a mismatch seals FAILED with a new stop code. Replay's SEALED branch adds new
finding REPLAY_BOUND_FILES_NOT_PINNED. Both are D43-12 table additions, ruled by this choice.

## R43-23, header "GC43 gaps" (verbatim)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-22, to resolve R43-21.

**Question (verbatim):** Your selection for the GC43 gap plan included the three fixes (WR-01
window, WR-02 sites, docstrings IN-01..04) and also "None: accept, verify", which excludes them.
Which did you mean?

**Selection (verbatim):** "Plan all three fixes (Recommended)"

**Option description (verbatim):** One more gap round: WR-01 by recheck + replay code (as you just
ruled), WR-02 site-counting gate, and the docstring corrections. Then re-review and verify.

R43-21's "None: accept, verify" is therefore not in force. R43-22 is in force.

## Not ruled (R43-21..R43-23)

- The name of R43-22's new FAILED stop code. The option says "a new stop code" and names only the
  replay finding `REPLAY_BOUND_FILES_NOT_PINNED`. The planner proposes the name; it is not ruled
  until the developer sees it.
- GC43-IN-05..IN-08 were not offered and are not ruled. CR43-07..CR43-11 remain unruled.

## R43-24, header "WR-01 code" (verbatim)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-23: plan 43-12 Task 1's blocking
checkpoint (`checkpoint:human-action`), with the question and options exactly as that plan prepared
them. This settles the name that the "Not ruled (R43-21..R43-23)" section left open.

**Question (verbatim):** R43-22 adds a FAILED stop for a bound file that no longer matches its
pinned digest when build_document returns (run re-runs the bound-file chain after the build and
before sealing; no package is written). The name was left to the planner. Which code should the
D43-12 table, the 22 FAILED schema enums and the terminal record use? A run sealed with it replays
() over the pinned tree and REPLAY_STOP_DIFFERS over the changed tree (the existing FAILED replay
path, unchanged).

**Selection (verbatim):** "SVC_BOUND_FILES_CHANGED_DURING_RUN (Recommended)"

**Option description (verbatim):** Names what happened: a bound file changed between the run's pin
check and the end of build_document. Distinct from the BLOCKED SVC_BOUND_FILES_NOT_PINNED (refused
before CONSUMED). Schema becomes 85877 B, e1f08fb6...

The selection is one of the prepared options, not free text, so the plan's pre-registered schema
figures apply: 85877 B, sha256
`e1f08fb6bf692fee8b71b0894d549f6ab8ca2483f6af469a5a951a58a0dc7056`.

Recording note: the first commit of this section (`e920c8680c`) committed this file empty. The
orchestrator's append script opened the file for writing before encoding failed on a non-ASCII
character. The following commit restores the file byte-for-byte from `13012a4f10` and appends this
section. Nothing above this section differs from `13012a4f10`.

## R43-25, header "GC43B-WR-01" (verbatim)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-23, after the round-3 confirmation
review `43-REVIEW-GAPCLOSURE-2.md` (committed alone at `129a52b458`).

**Question (verbatim):** Round-3 review (43-REVIEW-GAPCLOSURE-2.md, 129a52b458): 0 Critical;
GC43-WR-01/02 closed. New GC43B-WR-01: a record changed inside the build and RESTORED before the
post-build recheck still seals SEALED, exit 0 (reproduced: package 09f45171..., the
disarmed-recheck package). T-43-84 accepted this on the rationale that demo3 does not expose the
digests it read. That rationale is false: the document's bindings carry sha256 for the three
records. How should it be handled?

**Selection (verbatim):** "Check bindings (Recommended)"

**Option description (verbatim):** Gap plan: after build_document, compare document['bindings']
sha256 for the three records against PINNED_BOUND_FILE_SHA256S; mismatch seals FAILED with the
already-ruled SVC_BOUND_FILES_CHANGED_DURING_RUN. No new code. The two schemas stay covered only by
the recheck and replay.

## R43-26, header "GC43B-WR-02" (verbatim)

Asked in the same call as R43-25.

**Question (verbatim):** GC43B-WR-02: if a bound-file change makes demo3 itself refuse (unreadable
file, invalid document), the run seals FAILED SVC_FIXTURE_ASSEMBLY_REFUSED, not the new code, and
replay gives REPLAY_STOP_DIFFERS over both the changed and the pinned tree, so no tree confirms that
honest record. How should it be handled?

**Selection (verbatim):** "Recheck first (Recommended)"

**Option description (verbatim):** Gap plan: in the demo3-refusal handler (run_service_entry.py:710),
consult _bound_files_unchanged first; if the files changed, seal FAILED
SVC_BOUND_FILES_CHANGED_DURING_RUN instead. Widens which runs get the ruled code; no new code.

## R43-27, header "GC43B Info" (verbatim, multi-select; superseded by R43-28)

Asked in the same call as R43-25.

**Question (verbatim):** The four Info items (GC43B-IN-01..04: location gate blind to aliased
imports/getattr; a disarm leg that cannot fail; remaining IN-04 docstring errors at :70-73 and
:253; the test-only schema's {} case untested). Include any in the gap plan?

**Selections (verbatim):** "IN-03 docstrings", "IN-04 test-only {}", "None of the Info"

**Option descriptions (verbatim):**
- "IN-03 docstrings": Correct run_service_entry.py :70-73 (bound-file pin also cwd-dependent for a
  relative root) and :253 ('the one read seam'). Comments only.
- "IN-04 test-only {}": Add the test-only schema {} variant to both new tests. Test-only.
- "None of the Info": Defer all four Info items, unruled, as with CR43-07..11.

The selections contradict each other. The orchestrator did not infer which was meant and asked
again (R43-28).

## R43-28, header "GC43B Info" (verbatim)

**Question (verbatim):** Your Info selection included IN-03 docstrings and IN-04 test-only {}, and
also "None of the Info", which excludes them. Which did you mean?

**Selection (verbatim):** "Include IN-03 and IN-04 (Recommended)"

**Option description (verbatim):** Add both to the gap plan with the two Warning fixes: the
:70-73/:253 docstring corrections and the test-only schema {} variant. IN-01 and IN-02 deferred,
unruled.

R43-27's "None of the Info" is therefore not in force.

## Not ruled (R43-25..R43-28)

- GC43B-IN-01 and GC43B-IN-02 are deferred and unruled. CR43-07..CR43-11 and GC43-IN-05..IN-08
  remain unruled.

## R43-29, header "43-13 legs" (verbatim)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-23, before plan 43-13 was committed
or dispatched: the planner reported that R43-25's bindings check forces a change to four existing
tests (a developer stop under rule 14 if met during execution).

**Question (verbatim):** Plan 43-13 (R43-25 bindings check) breaks four EXISTING disarm legs,
measured with the fix simulated: they switch off a bound-file check while the changed criteria
file stays on disk, expecting SEALED package 09f45171...; with the new bindings check they seal
FAILED SVC_BOUND_FILES_CHANGED_DURING_RUN. The four: test_the_run_bound_file_check_has_one_load_bearing_leg,
test_the_bound_file_recheck_is_load_bearing (leg 2), test_the_sealed_replay_bound_file_check_is_load_bearing
(leg 4), test_every_bound_file_check_has_exactly_one_leg. How should they be repaired?

**Selection (verbatim):** "Insert one disarm line (Recommended)"

**Option description (verbatim):** In each of the four legs, add one line after its existing
disarm: monkeypatch.setattr(entry, "_document_bindings_pinned", lambda *_arguments: True). No
assertion or expected value changes; the legs keep proving the old check is load-bearing in
isolation. The plan records the four failures first; any other failure text is a stop.

## R43-30, header "GC43C-WR-01" (verbatim)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-23, after the round-4 confirmation
review `43-REVIEW-GAPCLOSURE-3.md` (committed alone at `6292b6405c`).

**Question (verbatim):** Round-4 review (43-REVIEW-GAPCLOSURE-3.md, 6292b6405c): 0 Critical;
GC43B-WR-01/02 and IN-03/04 closed, R43-29 followed exactly. New GC43C-WR-01: a bound file changed
and RESTORED inside the build, where the change makes demo3 refuse, seals
SVC_FIXTURE_ASSEMBLY_REFUSED (the recheck sees a pinned tree), and replay gives REPLAY_STOP_DIFFERS
on every tree (reproduced 4/4; a transient Windows read failure takes the same path). No test or
accept row covers it. How should it be handled?

**Selection (verbatim):** "Accept + pin test (Recommended)"

**Option description (verbatim):** Gap plan 43-14: add a T-43 accept row with rationale (a
transient or restored change leaves no trace any check can see; the record is honest about demo3's
refusal) plus a test leg pinning the measured outcome (ASSEMBLY_REFUSED, replay STOP_DIFFERS). Test
and record only; no src change.

## R43-31, header "GC43C Info" (verbatim, multi-select)

Asked in the same call as R43-30.

**Question (verbatim):** The three Info items (GC43C-IN-01: leg 5 doesn't plant four guard shapes
of the bindings predicate; IN-02: T-43-88 cites the wrong SC1 row as evidence; IN-03: R43-29 leg 2
now proves the pair, not the recheck alone — wording only). Include any in a gap plan?

**Selections (verbatim):** "Defer all Info"

**Option description (verbatim):** Leave GC43C-IN-01..03 deferred, unruled. Do not combine with
the others.

## Not ruled (R43-30..R43-31)

- GC43C-IN-01..IN-03 are deferred and unruled, as are GC43B-IN-01/02, CR43-07..CR43-11 and
  GC43-IN-05..IN-08.

## R43-32, header "Full suite" (verbatim)

Asked by the orchestrator at its own AskUserQuestion on 2026-10-23, after the round-5 confirmation
review `43-REVIEW-GAPCLOSURE-4.md` (`81b58ef031`) and the verification `43-VERIFICATION.md`
(`d6c04735ce`).

**Question (verbatim):** Phase 43 verified passed 5/5 (43-VERIFICATION.md, d6c04735ce); review
rounds ended at 0 Critical / 0 Warning. 43-VALIDATION.md:27 makes the governed six-shard full suite
'a separate developer decision' (~5.5 h, background). Phase 42 ran it before closing. How should
Phase 43 close?

**Selection (verbatim):** "Run full suite first (Recommended)"

**Option description (verbatim):** Run the governed six-shard suite at HEAD (~5.5 h, background,
one shard at a time), check the failures against EXPECTED_FAILED_IDS, record 43-FULL-SUITE.md, then
tick SVC-02/TERM-01..04 by hand and mark Phase 43 Complete.

## R43-33, header "GC43D Info" (verbatim)

Asked in the same call as R43-32.

**Question (verbatim):** The four GC43D Info items from the round-5 review (leg 6 contrast passes
even without demo3 refusing; leg 6 lacks a schema-variant contrast; leg 5 asserts
_bound_files_pinned not _bound_files_unchanged; stale test docstring). Include any in a gap plan
before closing?

**Selection (verbatim):** "Defer all, unruled (Recommended)"

**Option description (verbatim):** Leave GC43D-IN-01..04 deferred and unruled, as with the earlier
Info items; they are disclosed in 43-VERIFICATION.md.

## Not ruled (R43-32..R43-33)

- GC43D-IN-01..IN-04 are deferred and unruled, with every earlier deferred Info and CR43-07..CR43-11.
