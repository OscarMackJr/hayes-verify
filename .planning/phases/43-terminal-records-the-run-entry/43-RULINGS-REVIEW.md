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
