# Phase 92 ruling record (D92-13)

This record is agent-written and rules on nothing. Every selection below is the developer's, given in the Phase 92
discussion of 2026-12-19 (`92-DISCUSSION-LOG.md`, CONTEXT commit e5b81cc328), and is quoted verbatim. The D92-06
sitting has its own record (`92-SITTING-D92-06.md`, d310123be8), which is not restated here. A ruling closes only what
its question named.

### R92-01 -- D92-05: the 18 CHECK91 findings accepted

**Source:** `92-DISCUSSION-LOG.md` § "Remaining review findings", table "CHECK91 (18 findings)".

**Options offered:**

| Option | Description | Selected |
|--------|-------------|----------|
| Accept, checker is spent (Recommended) | One ruling accepts all 18, because CHECK91 classified its one run and nothing reruns it. A future end-suite checker starts from a successor, as in v7.2, not from CHECK91. | ✓ |
| Carry to the next checker | Carry them as known flaws that the next milestone's end-suite checker must not inherit. | |
| Fix in CHECK91 | Fix them in place, even though it will not run again. This risks the kind of review loop R86-STOP-01 was ruled to stop. | |

**Selected:** "Accept, checker is spent (Recommended)"

**Effect:** D92-05. The 18 findings are accepted: CR91C-WR-01, CR91C-WR-02, CR91C-WR-03, CR91C-IN-01, CR91C-IN-02,
CR91C-IN-03, CR91C-IN-04, CR91C-IN-05 (`91-REVIEW-CHECK91.md`), and CR91R-WR-01, CR91R-WR-02, CR91R-IN-01,
CR91R-IN-02, CR91R-IN-03, CR91R-IN-04, CR91R-IN-05 (`91-REVIEW-CHECK91-R2.md`). No CHECK91 byte is edited.

Count note (agent-measured, not a ruling): the id ranges D92-05 names expand to the 15 ids above, and those two
review files contain no other `CR91C-`/`CR91R-` id. The figure "18" is carried as the discussion and CONTEXT state
it; this record accepts only the ids D92-05 names and adds none.

### R92-02 -- D92-02: the crash-matrix pin is updated, with the regen admission (R92-S2)

**Source:** `92-DISCUSSION-LOG.md` § "Code fixes in scope", table "Crash pin (AUD80-2)".

**Options offered:**

| Option | Description | Selected |
|--------|-------------|----------|
| Update the pin (Recommended) | Name the demo6_console -> run_service_entry reach in TRACKED_SRC_ENTRY_REACH, as the assertion message asks, so the test goes green and still catches any other new reach. | ✓ |
| Keep it red, carried | Leave the test red as an accepted red into the next milestone, under a new recorded ruling. | |

**Selected:** "Update the pin (Recommended)"

**Scope of the edit:** The regen-governance edit this needs was put to the developer as R92-S2 in
`92-SITTING-D92-06.md` (d310123be8), selected "Authorise it (Recommended)". That record's R92-S2 Effect, verbatim:

**Effect:** The D92-02 work includes the `POST_69_CHAIN` admission row, the `RULING_FILES` entry and an `R92-02`
ruling heading. The heading is committed before the crash-matrix edit commit, and that commit's subject names
`R92-02`.

**Effect (D92-02):** The `demo6_console.py -> run_service_entry` reach (88-02, 8a233fc8b7) is named in
`TRACKED_SRC_ENTRY_REACH` in `tests/test_run_service_crash_matrix.py`. The crash-matrix commit names R92-02 in its
subject. The R91-E03 accept is superseded for this one node,
`test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals`, and for nothing else.

### R92-03 -- D92-08: R7-IN-01..06 and the 43 section-E ids accepted and closed

**Source:** `92-DISCUSSION-LOG.md` § "Older carries", table "R7-IN and section E".

**Options offered:**

| Option | Description | Selected |
|--------|-------------|----------|
| Accept and close (Recommended) | Record them as accepted residuals in one ruling, with no file they cite edited. Two carries with no fix suggest no one will ever take them up; this ends the chain. | ✓ |
| Carry again | List them in the v8.0 Known Gaps for the next milestone, as v7.2 C5 did. | |
| Triage like console IN | Research proposes FIX or ACCEPT for each of the 49 ids; fix the FIX ones here. This is the largest option. | |

**Selected:** "Accept and close (Recommended)"

**Effect:** D92-08. R7-IN-01..06 and the 43 section-E ids are recorded as accepted residuals. No carry chain
continues, and no file they cite is edited.
