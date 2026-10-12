# Phase 39: Address Tech Debt 33-38 - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-12
**Phase:** 39-address-tech-debt-33-38
**Areas discussed:** Which gaps get a fix, Suite manifest figures, How acceptance is recorded,
Bookkeeping and close bar

Every question below was asked by the orchestrator's own AskUserQuestion in the main session. The
"User's choice" lines are the returned selections, verbatim. "(Recommended)" labels were the
orchestrator's. No answer here is an acceptance of any debt item, and none is a ruling on a GATE-02 item.

---

## Area selection

Question: "Which areas do you want to discuss for Phase 39 (Address Tech Debt 33-38)?" (multi-select)

**User's choice:** "Which gaps get a fix, Suite manifest figures, How acceptance is recorded, Bookkeeping
and close bar"

---

## Which gaps get a fix

### Additive (multi-select)

Question: "These four gaps can each be closed by a new test alone, with no edit to a shipped record or a
src file. Which does Phase 39 fix? Any left unselected goes to the acceptance list."

| Option | Description | Selected |
|--------|-------------|----------|
| G4 seam list | TEST_ONLY_TOPS names five tops by hand and none of the Phase 37/38 tests-side modules; a test that fails when one is missing | ✓ |
| I4 output schema | ACQUISITION_OUTPUT.schema.json never applied to the Phase 37 entry's acquisition output; a validating test with a negative control | ✓ |
| CR38R3-W2 control | History conditions of binding_problems have no negative control; planted-history tests | ✓ |
| CLAUDE.md citation | The run request cites the v4.1 amendment by name only; a separate test pinning the cited section's digest | ✓ |

**User's choice:** "G4 seam list, I4 output schema, CR38R3-W2 control, CLAUDE.md citation"

### CR38R3-W1

Question: "The ruling-record binding compares the working-tree checkpoint file to the blob at R
(tests/demo3_run_request_ruling_builder.py:623-625), so a checkout that converts line endings fails it
falsely. What does Phase 39 do? In every case RUN_REQUEST_RULING_RECORD.json must rebuild byte-identical."

| Option | Description | Selected |
|--------|-------------|----------|
| Fix in the builder (Recommended) | Make the on-disk comparison checkout-independent, RED-first with a planted CRLF checkout; stop if an assertion must change or the record's bytes move | ✓ |
| Add a test only | Builder untouched; a test documents the false failure, behaviour accepted | |
| Accept as is | Clean today and fails closed; acceptance list | |

**User's choice:** "Fix in the builder (Recommended)"

### CR38-W3

Question: "The Phase 38 network-import check is a denylist of ten heads, scans dynamic calls only in the
root module and does not resolve third-party packages. Seven 38-SECURITY.md rows are closed on it. What
does Phase 39 do?"

| Option | Description | Selected |
|--------|-------------|----------|
| Allowlist the closure (Recommended) | A test pins the Phase 38 builders' full import closure to an explicit allowlist, with a planted control; superseding rows | ✓ |
| Widen the denylist | Add the missing heads and scan dynamic calls across the closure | |
| Accept as is | Nothing network-capable is imported today; acceptance list | |

**User's choice:** "Allowlist the closure (Recommended)"

### G2 and G7

Question: "G2 (the entry assembles a schema-valid document over a refused acquisition run) and G7 (slot
ids admitted case-insensitively by the entry, matched exactly by the collector) are CR37-W2 and CR37-W3,
which you ruled 'Let stand' at GATE-02. Both fail closed. Does Phase 39 go beyond that ruling? Both bear
on Run A, and a fix edits src/hayes_verify/demo3_fixture_run.py and may move the goldens."

| Option | Description | Selected |
|--------|-------------|----------|
| Leave under the ruling | Accepted by citation to the GATE-02 record; no code change | ✓ |
| Add parity tests only | No src change; tests pin the refused-run and case behaviour | |
| Fix both in src | Entry reads the run state; case made to agree; RED-first | |

**User's choice:** "Leave under the ruling"

### G5

Question: "G5: src/hayes_verify/demo1a_git_reader.py has no replace-ref guard; only the Phase 37 launcher
binds the authority blob. The reader is certified and byte-pinned, so editing it needs your ruling. It
carries into any future run request."

| Option | Description | Selected |
|--------|-------------|----------|
| Guard additively (Recommended) | Reader untouched; a test that every demo2/demo3 caller sets the no-replace environment or binds its blob digest, planted replace ref as control | ✓ |
| Accept, carry to the run | Accepted and named as a precondition for the later milestone | |
| Edit the certified reader | Guard in the reader itself; a ruled change to a certified file | |

**User's choice:** "Guard additively (Recommended)"

### CR38R3-W3

Question: "CR38R3-W3: the 'draft authorizes nothing' test will go red when the adopted Scope amendment is
appended to CLAUDE.md at the next milestone's opening (T-38-44, accepted). What does Phase 39 do?"

| Option | Description | Selected |
|--------|-------------|----------|
| Record a hand-off (Recommended) | No test change; a written hand-off names the test and what the next opening must do | ✓ |
| Make it amendment-aware | Change the test now to tolerate an appended adopted amendment | |
| Accept as is | T-38-44 already accepts it | |

**User's choice:** "Record a hand-off (Recommended)"

### 37-SECURITY

Question: "37-SECURITY.md has an unregistered threat flag (network-loopback) and T-37-90's named test
over-claims what it enforces. Under CLAUDE.md a mitigate row must name a check that actually enforces it.
What does Phase 39 do?"

| Option | Description | Selected |
|--------|-------------|----------|
| Superseding rows (Recommended) | As 22-12: register the loopback threat and correct T-37-90 through new rows naming real tests; 37-SECURITY.md unchanged | ✓ |
| Re-dispose as accept | Superseding rows carry 'accept' with a rationale | |
| Accept as listed | Both go to the acceptance list as worded | |

**User's choice:** "Superseding rows (Recommended)"

### Residual

Question: "The remaining items in this area have no ruling of their own: F10 (supplied-class provenance
never reaches the Phase 37 document), F12 (unused fail code in the comparison vocabulary), CR37G-W2 (no
observed failing run for the zero-index test), CTRL-052 disagreement proven only by planted facts, and
the carried Info findings of all six phases. How are they handled?"

| Option | Description | Selected |
|--------|-------------|----------|
| Accept all, itemised (Recommended) | Each appears by id in the acceptance list; none fixed; any one can be pulled out | ✓ |
| Fix CR37G-W2, accept rest | Observe the zero-index test failing once, in memory | |
| Re-triage each first | Re-measure every one against the live tree, as Phase 14 did | |

**User's choice:** "Accept all, itemised (Recommended)"
**Notes:** This selects how the items are handled. The acceptance itself is given only at the checkpoint.

Area check: "Next area"

---

## Suite manifest figures

### Manifest

Question: "What does Phase 39 do about the stale figures in tests/suite_shards.json (recorded 4995
collected and about 2400 s per shard; today 6895 collected and 4663 to 5186 s per shard)? Your GATE-02
'Let stand' named the re-sharding threshold item; re-sharding now would be your own new decision."

| Option | Description | Selected |
|--------|-------------|----------|
| Sibling measurement record | Manifest untouched; a new committed record holds today's figures, dated and bound to a commit | ✓ |
| Refresh counts, not seconds | Update collected counts; seconds stay as the Phase 33 measurement | |
| Re-shard now | Five or six shards under 3600 s each; a measured run of about four hours | |
| Accept as is | No change; acceptance list | |

**User's choice:** "Sibling measurement record"

### Ceiling test

Question: "With the manifest untouched, the under-3600 test keeps passing on Phase 33 figures while every
real shard is over. How is that vacuous pass handled?"

| Option | Description | Selected |
|--------|-------------|----------|
| New test on the record (Recommended) | Existing test untouched; a new test asserts each shard under 7200 s and reports those over 3600 s | ✓ |
| Accept, disclosed | No new test; the record states the limit | |
| Make the old test read both | Change the existing test; only works with re-sharding | |

**User's choice:** "New test on the record (Recommended)"

### I2

Question: "I2: the manifest assigns 13 untracked Wave 2D test files, so a clean checkout would fail the
partition test. Those files belong to unrelated work and are never committed by this milestone. What does
Phase 39 do?"

| Option | Description | Selected |
|--------|-------------|----------|
| Pin the untracked set (Recommended) | A new test pins the manifest's untracked files to exactly those 13, with a planted control | ✓ |
| Accept as is | Listed for acceptance, no test | |
| Drop them from the manifest | Remove the 13; needs an assertion change | |

**User's choice:** "Pin the untracked set (Recommended)"

### SUITE-03

Question: "SUITE-03's unsharded baseline (4995 collected, measured once in Phase 33) has no executable
link to today's 6895-test suite. An unsharded run today would take roughly four hours, over the 2-hour
in-session limit that Phase 33 existed to meet."

| Option | Description | Selected |
|--------|-------------|----------|
| Accept as a one-time proof (Recommended) | The sibling record states the baseline is a Phase 33 snapshot | ✓ |
| Collect-only link | A test that the shards' live collect-only counts sum to the unsharded count | |
| Re-measure unsharded | One background unsharded run, recorded | |

**User's choice:** "Accept as a one-time proof (Recommended)"

### Record source

Question: "Which run supplies the seconds in the sibling measurement record? Phase 39 adds tests, so any
earlier measurement is already one step behind when the phase closes."

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 39 close run (Recommended) | Written from Phase 39's own three-shard close run, bound to that commit | ✓ |
| Phase 38 close run | The figures already in 38-SUITE-RUN.md | |
| Both, as two rows | Phase 38 run now, a second row at close | |

**User's choice:** "Phase 39 close run (Recommended)"

Area check: "Next area"

---

## How acceptance is recorded

### Form

Question: "The phase goal says remaining items are 'explicitly accepted by the developer'. What form does
that acceptance take? Under CLAUDE.md it can only be your own answer, recorded verbatim, never agent
text."

| Option | Description | Selected |
|--------|-------------|----------|
| Light checkpoint record | Disposition record plus a blocking checkpoint; verbatim, committed alone; no packet-by-code or K/R binding | ✓ |
| Full gate protocol | As Phases 27, 34, 36, 38 | |
| This discussion is it | Today's selections stand as the acceptance | |

**User's choice:** "Light checkpoint record"

### Granularity

Question: "How are the remaining items put to you at the checkpoint? A ruling covers only what its
question named, so every id an answer covers must appear in that question's text."

| Option | Description | Selected |
|--------|-------------|----------|
| One question per group (Recommended) | Six to eight questions, each naming its ids; Accept, Not ruling now, Other | ✓ |
| One question per item | Roughly thirty questions | |
| One question for all | A single question naming every id | |

**User's choice:** "One question per group (Recommended)"

### Already ruled

Question: "Items that already carry your ruling (the five GATE-02 'Let stand' items, CR37G-W1
Windows-only, the in-memory disarm substitution, the 11 known failures, CR34-01..13 carried 2026-10-05,
the R35-G4/G6 carried findings) are not asked again. How do they appear in the disposition record?"

| Option | Description | Selected |
|--------|-------------|----------|
| Cited with a test (Recommended) | Each row quotes source file and commit; a test checks commits exist and quotes match source bytes | ✓ |
| Cited, no test | Prose citation only | |
| Ask them again | Put them in the checkpoint too | |

**User's choice:** "Cited with a test (Recommended)"

### Unaccepted

Question: "If you answer 'Not ruling now', or pull an item out for a fix at the checkpoint, what happens
to the phase?"

| Option | Description | Selected |
|--------|-------------|----------|
| Fix pulled items, close honest | Pulled items get a gap plan before the close run; unruled items stay NOT YET RULED and the phase closes | ✓ |
| Phase stays open | Cannot close while any item is unruled | |
| Close, defer every fix | Pulled items handed to the next milestone | |

**User's choice:** "Fix pulled items, close honest"

### Orchestrator decisions

Question: "38-VERIFICATION.md disclosure 4 lists seven orchestrator decisions made in Phase 38 without
your instruction (for example the reworded OWNER option, free-text choices given under Other, List B
shown in three groups, CR38-W8 left unfixed). The audit says they remain open with you. How does the
checkpoint treat them?"

| Option | Description | Selected |
|--------|-------------|----------|
| One question, seven named (Recommended) | A single 'let stand' question quoting all seven, Other to overrule any one | ✓ |
| Seven separate questions | Each asked on its own | |
| Leave them disclosed | Not asked; carried forward | |

**User's choice:** "One question, seven named (Recommended)"

Area check: "Next area"

---

## Bookkeeping and close bar

### Stale records

Question: "Several shipped records now say something untrue or incomplete: 38-VERIFICATION.md disclosure
8 (says no security record exists), 36-VERIFICATION.md (no fingerprint), 34-VALIDATION.md (unticked
latency box), and SUMMARY frontmatter with inconsistent requirements keys. Editing a verified record can
stale its digest. How are they corrected?"

| Option | Description | Selected |
|--------|-------------|----------|
| Supersede, never edit (Recommended) | The disposition record states the current truth and names what it supersedes; shipped records unchanged | ✓ |
| Edit in place | Correct each record and re-run its digest or verifier | |
| Accept as listed | No correction | |

**User's choice:** "Supersede, never edit (Recommended)"

### 35-UAT

Question: "35-UAT.md is untracked, status 'testing', 6 of 6 tests pending, and points at a demo script
from an earlier session's scratchpad. What does Phase 39 do with it?"

| Option | Description | Selected |
|--------|-------------|----------|
| Commit as not performed | Committed unchanged; the record states the UAT was not performed | ✓ |
| Perform it with me | Rebuild the script and run the six checks with the developer | |
| Leave untracked | Listed for acceptance | |

**User's choice:** "Commit as not performed"

### Audit file

Question: ".planning/v5.0-MILESTONE-AUDIT.md is the phase's source list and is untracked. When does it
enter history, and is the audit re-run at close?"

| Option | Description | Selected |
|--------|-------------|----------|
| Commit now, re-audit at close (Recommended) | Committed unchanged as Phase 39's first act; /gsd-audit-milestone re-run after the close run | ✓ |
| Commit now, no re-audit | The disposition record is the closing statement | |
| Keep untracked | Cite the per-phase records instead | |

**User's choice:** "Commit now, re-audit at close (Recommended)"

### Close bar

Question: "What must the re-run audit read for Phase 39 to have met its goal? Some items can only ever be
accepted (synthetic placeholders, unverified reply shapes, the 11 known failures), so the audit will
still list them."

| Option | Description | Selected |
|--------|-------------|----------|
| Every item dispositioned (Recommended) | A named test: every audit id appears exactly once as closed, ruled or NOT YET RULED; the re-audit may still read tech_debt | ✓ |
| Audit reads 'passed' | The re-audit must return status passed | |
| No unruled item | The goal is unmet while any item reads NOT YET RULED | |

**User's choice:** "Every item dispositioned (Recommended)"

### Run mode

Question: "How does Phase 39 run? The standing stops of D38-17 are a change to a bound record's bytes, a
forced change to an existing assertion, an edit to a pinned or certified file, and any Critical review
finding."

| Option | Description | Selected |
|--------|-------------|----------|
| Unattended to the checkpoint (Recommended) | Stops only at the acceptance checkpoint and the standing stops | ✓ |
| Stop after planning | Wait before any execution | |
| Stop after each fix plan | Each fix shown first | |

**User's choice:** "Unattended to the checkpoint (Recommended)"

Area check: "Done with this area"

---

## Closing questions

Question: "We've discussed which gaps get a fix, the suite manifest figures, how acceptance is recorded,
and bookkeeping and the close bar. Which gray areas remain unclear?"

**User's choice:** "I'm ready for context"

Question: "The ROADMAP's Phase 39 Requirements and Success Criteria read TBD, to be set here. Do I write
the four drafted criteria and TD-01..TD-05 into ROADMAP.md and REQUIREMENTS.md by hand?"

| Option | Description | Selected |
|--------|-------------|----------|
| Write them as drafted | ROADMAP § Phase 39 gets the four criteria and the ids; REQUIREMENTS.md gains a TD section and five rows, unticked | ✓ |
| Context only | The draft goes into 39-CONTEXT.md only | |

**User's choice:** "Write them as drafted"

---

## Claude's Discretion

- File, module, record and test names; the disposition record's format and row-id scheme; where the
  sibling measurement record lives.
- How the cited CLAUDE.md section's digest is taken so append-only edits elsewhere do not break it.
- Shard placement of the new tests; the checkpoint's grouping (pinned by test).

## Deferred Ideas

- Re-sharding the suite under 3600 s per shard (GATE-02: Let stand).
- Fixing G2 and G7 in `src/`; a replace-ref guard inside the certified reader.
- Performing the Phase 35 UAT.
- Real exemplars for the four supplied artifacts; real reply shapes for 079 and 013.
- Making the "draft authorizes nothing" test amendment-aware.
- Re-measuring the unsharded baseline.
