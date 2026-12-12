# Phase 84: Records, Recurrence Check & Disposition Sitting - Context

**Gathered:** 2026-12-12
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 84 delivers three things:

- **The recurrence check (CDREC-01).** A new test file enforces three rules on every phase from 84 on: R-SUM, R-VAL
  and R-INST. It is committed **before** the first `84-*-SUMMARY.md`. History is exempted only by the literal floor
  `FIRST_CHECKED_PHASE == 84`.
- **The debt record (CDREC-02).** One record retires AUD71-1..4. Each extent is re-measured at HEAD by a committed
  read-only check. No cited file is edited.
- **The sitting (CDDISP-01/02).** At a blocking `checkpoint:human-verify`, the developer rules on each of the 15
  proposed acceptances, plus one extra ask (D84-09). The orchestrator asks every question through its own
  `AskUserQuestion`, and nothing is auto-approved. Each declined item is routed to Phase 85 (code or tests) or
  Phase 86 (a checker).

Requirements: CDREC-01, CDREC-02, CDDISP-01 and CDDISP-02. Success criteria: ROADMAP.md § Phase 84.

Not in this phase:
- any source fix (AUD71-5, AUD71-6, CR83-IN-01/02 are Phase 85);
- the CHECK83 and ENDCHK successors (Phase 86);
- any edit to a v7.1 SUMMARY, VALIDATION, VERIFICATION or REVIEW file, or to CHECK83, ENDCHK, CHECK80, DEBTCHECK or
  SITCHECK83. `git diff --quiet 7a31b0fd21 HEAD` over those paths must exit 0 at every commit;
- the 14 audit-open items (Q3).
</domain>

<decisions>
## Implementation Decisions

The orchestrator asked every answer below through its own `AskUserQuestion` in the main session on 2026-12-12.
Every answer was the Recommended option. These decisions shape the check, the records and the sitting. They rule on
**no item**: the 15 items and the extra ask are ruled only at the sitting.

### Recurrence rules (CDREC-01)
- **D84-01. R-SUM uses two keys.** `requirements-completed: [...]` lists only the requirements a plan finished. An
  optional `requirements-contributed: [...]` lists the ones it only contributed to. Both are flow lists, with no free
  text and no inline `#` comment. Every id must exist in `.planning/REQUIREMENTS.md` at that commit and appear in the
  plan's own `requirements:` list. The free-text "contributes; not complete" form is not allowed from phase 84 on.
- **D84-02. R-VAL covers every passed phase, with no exemption by kind.** Every phase N >= 84 whose committed
  VERIFICATION is `status: passed` must have `<N>-VALIDATION.md` with `status` other than `draft`,
  `nyquist_compliant: true` and `wave_0_complete: true`. This includes record-only phases such as 84. Their
  validation map names the `.py.txt` checks and the recurrence test. There is no "not applicable" marker.
- **D84-03. R-INST clause (c) checks every cited sha.** A `verified:`/`reviewed:` instant must not be earlier than the
  committer time of **every** 10-40-hex sha that the file's body cites and that resolves. This is not limited to the
  newest cited sha.
- **D84-04. R-INST clause (b) is bounded by the commit that last set the line.** The upper bound is the committer
  time of the latest commit that changed that `verified:`/`reviewed:` line (for example via `git log -L` or a
  pickaxe on the line), not of the commit that added the file. A re-verification that rewrites VERIFICATION.md is
  then judged correctly. Clause (a) is unchanged: the instant is a full ISO-8601 instant and does not end in
  `T00:00:00Z`.
- **D84-05. The test reads HEAD blobs.** It follows the `tests/test_demo3_debt_records.py:1143-1180` pattern.
  Uncommitted in-flight files are not judged, and the end suite reads its frozen commit.

### Sitting shape (CDDISP-01/02)
- **D84-06. D80-01..03 carry over unchanged.**
  - There is one question per item, with up to 4 per `AskUserQuestion` call.
  - Each item offers "Accept", or "Decline", whose option text states the follow-up: the phase (85 or 86, under
    CDDISP-02) and the research's named test or plant.
  - The research's proposal is marked "(Recommended)" with a one-line reason. It is recorded as the agent's
    recommendation and never as a ruling.
  - A partial ruling closes only what it names.
- **D84-07. AUD71-7a..g are seven separate questions.** Same-cause pairs (7b/7c, 7f/7g) are not grouped.
- **D84-08. A declined AUD71-7b..e names its fix location in the option text.**
  - **7d and 7e** go to Phase 86: the missing plant goes into the v7.2 successor checker that inherits that leg. The
    v7.1 file stays byte-identical.
  - **7b and 7c** go to Phase 85: the scratch script is committed as `.py.txt` with its sha256 and a disclosure that
    its bytes are unproven.
  - The planner names the exact successor and plant in each option.
- **D84-09. CHECK83-PIN gets its own question as an extra ask.** CHECK83's stale `.planning/REQUIREMENTS.md` source
  pin (`--check-record` prints `PROBLEMS 1` at HEAD, research § 2 trap 6) is asked as a 16th question, not inside
  V79-W1. It is an **extra ask**, outside the 32 in-scope items:
  - the 15-item count of CDDISP-01 stands;
  - the sitting check counts it separately (Phase 80 pattern: rows plus extra asks);
  - Phase 86's disposition table carries it as an extra row, so `ROWS 32` is unchanged.

### Records and checks (CDREC-02, CDDISP-01)
- **D84-10. Two records, two checks** (D80-07/08 pattern).
  - **The debt record,** `.planning/v7.2-RECORD-DEBT-RULINGS.md`, states the re-measured extents of AUD71-1..4. It
    cites the sitting's rulings by id and does not copy their text.
  - **The debt check,** `.planning/v7.2-RECORD-DEBT-CHECK.py.txt`, re-measures at HEAD and prints figures equal to the
    record's and `PROBLEMS 0`.
  - **The sitting record,** `84-SITTING-RULINGS.md`, holds for every question:
    - the question as asked;
    - the options in order;
    - the selection, verbatim;
    - the relay path.
  - **The sitting check,** `84-SITTING-CHECK.py.txt`, prints `UNRULED 0` and `PROBLEMS 0`. It fails on:
    - an agent-authored selection;
    - an unequal SECTIONS / SELECTIONS / RELAY count;
    - a declined item with no named phase (the routing leg, CDDISP-02).
  - Each check is run as `./.venv/Scripts/python.exe -B`. Each has a `--self-test` with in-memory negative controls
    and an answered-form rehearsal.
- **D84-11. Location.** The two v7.2 records and the debt check sit at the `.planning/` root (the requirements'
  proposed names). `84-SITTING-PACKET.md`, `84-SITTING-RULINGS.md` and `84-SITTING-CHECK.py.txt` sit in the phase
  directory.
- **D84-12. AUD71-1 states two counts, each with its rule.** The exact text `contributes; not complete` gives 6. The
  count that also includes the 83-06/83-07 `requirements_note` forms gives 8. The record discloses that the archive's
  7 matches neither. The debt check reproduces both counts, and the AUD71-1 question shows all three numbers.

### Plan shape and verification
- **D84-13. Four plans.**
  - **84-01 (executor):** the recurrence test file alone. It includes:
    - an estimates entry from the file's single-file run, assigned to the lowest shard (shard-1, 545.67 s), by
      SUITE-SHARD-PROCEDURE.md § "A new test file between measurements";
    - the D5GOV-01 verify-set four.

    Its test commit comes before `84-01-SUMMARY.md`, and that SUMMARY is the first file the test judges.
  - **84-02 (executor):** the re-measure pass at HEAD, the packet, the debt-record draft, and both `.py.txt` checks
    with self-test and rehearsal.
  - **84-03 (the orchestrator only, never an executor):** the blocking sitting. Rulings stay in scratch until the last
    answer, then the record is committed alone and checked with `cmp`.
  - **84-04:** both records are finalised and both checks run. Declined items are routed into ROADMAP.md and
    REQUIREMENTS.md by hand.
- **D84-14. The recurrence test is in every verify set that commits a record.** Every v7.2 plan that writes a
  SUMMARY, VALIDATION, VERIFICATION or REVIEW names `tests/test_planning_record_frontmatter.py` in its verify set. It
  runs after that commit, because the test reads HEAD.
- **D84-15. The sitting follows 84-02 directly.** Under Q8 the run continues unattended up to the gate. There is no
  separate packet-review stop. Each question cites its packet row and gives one line of evidence (D80-11).

### Claude's Discretion
- The exact test-function names. The research's names are a starting point: `test_new_summaries_carry_a_requirements_completed_list`,
  `test_closed_new_phases_have_a_compliant_validation`, `test_new_verified_and_reviewed_instants_are_real`,
  `test_the_recurrence_floor_is_pinned`, and `test_<rule>_is_load_bearing` per rule. Any rename is recorded
  (REQUIREMENTS § Enforcement).
- The order of the sitting. A suggestion: AUD71-1..4, then AUD71-7a..g, then V79-W1, V79-W2 and CHECK83-PIN, then
  CR83-IN-03 and CR83G-IN-02.
- The one-line reason given for each "(Recommended)" mark.
- How clause (b) finds the commit that last set the line, provided it reads committed history only.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Binding rulings and requirements
- `.planning/v7.2-MILESTONE-START-RULINGS.md`:
  - Q3: all v7.1 carries, the 14 audit-open items out;
  - Q4: retire by ruling, plus a forward check (reverses D80-09);
  - Q5: one end suite, in Phase 86;
  - Q6: every item disposed;
  - Q8: unattended, stopping at gates.
- `.planning/REQUIREMENTS.md`: CDREC-01, CDREC-02, CDDISP-01 and CDDISP-02. Also § Frozen v7.1 records, § Enforcement
  (a *(proposed)* name may be renamed, and the rename recorded) and § Done rule.
- `.planning/ROADMAP.md` § Phase 84: success criteria 1-4.
- `CLAUDE.md`:
  - § Threat models (human checkpoints are never agent-authored or auto-approved, and a partial ruling closes only its
    part);
  - § Environment invariants (`./.venv/Scripts/python.exe`; the protected worktree);
  - § Scope.
- `.planning/v7.1-CLOSE-RULINGS.md`: C5-C11, the source of AUD71-1..7.

### Item evidence
- `.planning/research/v7.2/RESEARCH.md`. It is agent-written and not binding.
  - § 2: the traps. Trap 4 covers shard assignment; trap 6 is CHECK83's stale pin; trap 9 explains why checks are
    `.py.txt`; trap 11 is the HEAD-blob reader.
  - § 3: AUD71-1..7 with HEAD evidence, proposals and FIX alternatives.
  - § 4.2: CR83-IN-03 and CR83G-IN-02.
  - § 5: V79-W1 and V79-W2.
  - § 7: the recurrence check rules and the measured history (414/47/142), which is why the floor is needed.
- `.planning/milestones/v7.1-ROADMAP.md` § Known Gaps at Close (:295-428): the inventory.
- `.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt` (CHECK83): frozen. It is read only for
  the CHECK83-PIN evidence.

### Precedent (record formats)
- `.planning/phases/80-disposition-sitting-record-only-retirement/80-CONTEXT.md`: D80-01..12, the shape this phase
  follows.
- `.planning/phases/80-disposition-sitting-record-only-retirement/80-SITTING-PACKET.md` and `80-SITTING-RULINGS.md`:
  the packet and sitting-record formats.
- `.planning/phases/83-end-suite-disposition-closure/83-SITTING-PACKET.md`, `83-SITTING-RULINGS.md` and
  `83-SITTING-CHECK.py.txt`: the latest sitting check, with self-test and answered-form rehearsal.
- `.planning/v7.1-RECORD-DEBT-RULINGS.md` and `.planning/v7.1-RECORD-DEBT-CHECK.py.txt`: the v7.1 debt record and
  check. Both are frozen and serve as models only.
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:98-106`: § "A new test file between measurements".
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `tests/test_demo3_debt_records.py:1143-1180` reads SUMMARY frontmatter from HEAD blobs. The recurrence test follows
  its pattern but does not share its `_SUMMARY_PATH` scope (phases 33-38, :630).
- `83-SITTING-CHECK.py.txt` and `v7.1-RECORD-DEBT-CHECK.py.txt` give the structure of both new checks: `--self-test`,
  `--check`, and a final `PROBLEMS <n>` line.
- `~/.claude/get-shit-done/templates/summary.md:41` already asks for `requirements-completed`. R-SUM matches the
  workflow's own contract. Only this repo's `requirements:` habit changes, in v7.2 dispatches.

### Established Patterns
- **Rulings stay in scratch until the last answer.** They are then committed alone, and the copy is checked with
  `cmp`.
- **Tracking is by hand.** ROADMAP.md (CRLF), REQUIREMENTS.md and STATE.md (LF) are edited with byte-safe edits. The
  guard denies `gsd-sdk` tracking calls.
- **Load-bearing legs run in memory** (`test_<rule>_is_load_bearing`), never as an on-disk disarm. The classifier
  denies on-disk disarm legs.

### Integration Points (memory traps that apply)
- **Shard assignment.** A new test file needs an estimates entry and must pass `tests/test_suite_shard_partition.py`,
  `test_run_service_pins.py`, `test_run_service_crash_matrix.py` and `test_demo0_component_discovery.py`.
- **The consumption-record sweep walks every test file.** `tests/test_demo1b_consumption_record.py:1197` covers this.
  The new test must not rebind `monkeypatch` or use banned `.unlink()` forms.
- **No `.py` file under `.planning/`**, because it breaks the lint gate. Checks are `.py.txt`.
- **A ruling covers only what its question named.** Check each item against its question before filing it.
- **Rehearse the checks over a ruled record.** In Phase 39, checks passed over the unruled form and failed once it
  was answered.
- **Relayed rulings trip the poisoning flag.** Adjudicate from the orchestrator's own `AskUserQuestion`.
- **Executors substitute ImportError for RED.** Per-rule disarm and restore is a hard acceptance condition.
</code_context>

<specifics>
## Specific Ideas

- **The sitting has exactly these questions.** The 15 items:
  - AUD71-1, AUD71-2, AUD71-3, AUD71-4;
  - AUD71-7a, 7b, 7c, 7d, 7e, 7f, 7g;
  - V79-W1, V79-W2;
  - CR83-IN-03, CR83G-IN-02.

  The extra ask is CHECK83-PIN. The packet holds exactly these 16 rows.
- **The recurrence test judges its own phase.** 84-01-SUMMARY is the first file judged. That SUMMARY must therefore
  carry `requirements-completed: [CDREC-01]`, and Phase 84's VERIFICATION and REVIEW must have real instants.
- **Phase 84 needs a compliant VALIDATION.md before its VERIFICATION is committed as passed** (D84-02).
</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within the phase scope.
</deferred>

---

*Phase: 84-records-recurrence-check-disposition-sitting*
*Context gathered: 2026-12-12*
