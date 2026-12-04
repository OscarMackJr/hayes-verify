# Phase 71: Carried Debt -- CR69-WR-02, CR69-IN-01..07, WR66/IN66/IN67/CR651 - Context

**Gathered:** 2026-12-04
**Status:** Ready for planning

<domain>
## Phase Boundary

The phase fixes the review debt carried into v6.7, on fixtures only:
1. **RDEBT-01 (CR69-WR-02).** The v6.6 gate-record tests stop passing vacuously. They fail when
   `69-CHECKPOINT-OWNER.md` or `69-CHECKPOINT-GONOGO.md` is missing (shown in memory) and cross-check the two
   selections. The v6.7 gate records (RGATE-01..03) get the same treatment, rehearsed in memory (D71-04).
2. **RDEBT-02.** CR69-IN-01..07 are each fixed, with one named test or edit per item.
3. **RDEBT-03.** The 28 older items (WR66-01..11, IN66-01..03, IN67-01..05, CR651-W1/W2/I1..I3,
   CR651R2-W2/I1/I2, CR651R3-I1) are each fixed with one named test or edit, or ruled per item (D71-06..08).
4. **New by D71-01: the Phase 70 review debt.** CR70-WR-01..04 and CR70-IN-01..07 are fixed here. This adds
   requirement RDEBT-04 and a ROADMAP success criterion, edited by hand and citing D71-01.

Everything is fixture-only: no network access, fetch or run, and no full suite (start ruling Q4: the suite runs
once, in Phase 72). Targeted tests run at phase end.

Not in this phase:
- The package amendment (RPKG-01, Phase 72).
- The CLAUDE.md append and the binding of the gate tests to the real v6.7 records (RAMD-01/RGATE, Phase 73).
- Any edit to the first 8091 bytes of CLAUDE.md.
- Any edit to the five R70-03 frozen-by-record modules or to `docs/v66_run_package/**` and
  `tests/test_v66_run_package.py` (D70-02). An item whose fix needs one of these goes to D71-06.

</domain>

<decisions>
## Implementation Decisions

D71-01..D71-10 are the developer's selections through the orchestrator's own AskUserQuestion on 2026-12-04, in the
main session, with no subagent between question and answer. Every selection was the option marked "(Recommended)",
and no free-text notes were given. The verbatim questions and options are in 71-DISCUSSION-LOG.md. Items marked
"agent pick (not a ruling)" are the orchestrator's own.

### Where the Phase 70 review debt goes
- **D71-01 -- Fold all CR70 debt into Phase 71.** [Selected: "Fold all into Ph 71 (Recommended)"]
  - CR70-WR-01..04 and CR70-IN-01..07 (70-REVIEW.md, 1beb087d1d) are fixed in Phase 71.
  - A new requirement RDEBT-04 is added to REQUIREMENTS.md, and Phase 71's ROADMAP goal and success criteria are
    extended, both by hand at this discussion, citing D71-01.
  - WR-01 and WR-03 must close before Phase 72 and Phase 73 depend on them.
  - Agent pick (not a ruling): the id is RDEBT-04; it maps to Phase 71.
- **D71-02 -- CR70-WR-01: a refusal in the run service.** [Selected: "Refusal in run service (Recommended)"]
  - `src/hayes_verify/run_service_entry.py` already receives `store_root` and `retained_set`. It refuses at start
    when the two overlap, either way, using the D70-06 rules: both paths absolute; Windows case and separators
    normalised; nothing resolved on disk.
  - The same normalisation also closes CR70-WR-02: trailing dots and spaces stripped, and the `\\?\` / `\\.\`
    prefixes reduced, so these spellings of one directory are seen as overlapping.
  - The refusal is backed by a named fixture test and an in-memory load-bearing leg.
  - `docs/v67_run_package/RUN_PACKAGE.md` is reworded to name that refusal rather than claim the template test
    checks the typed paths.
  - No new `run_service_*` module: the crash matrix pins the module names (memory: crash-matrix pins run_service
    module names). An existing module is edited.
  - Agent pick (not a ruling): one normaliser function is shared by the run-service refusal and the v67 package test
    helper, rather than two copies. Research to confirm that the import direction (test imports src) is allowed.
  - Agent pick (not a ruling): the mismatch clause (`--retained-set` is not the fetch's `--out`) stays a package
    template check. The run service never sees the fetch's `--out`; the retained-set digest binding already covers
    a wrong directory.
- **D71-03 -- CR70-WR-03: pin the whole CLAUDE.md until Phase 73.** [Selected: "Pin the whole file until Ph 73
  (Recommended)"]
  - A test asserts `HEAD:CLAUDE.md` is exactly 8091 B, sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
  - Phase 73's RAMD-01 plan replaces it, in the same plan that appends, with prefix plus the exact ruled suffix.
  - Any unruled append before then turns the test red.
  - Agent pick (not a ruling): it lives in `tests/test_v67_run_package.py` next to the prefix test.

### Gate-record tests (RDEBT-01)
- **D71-04 -- v6.7 records: rehearse in memory now, bind in Phase 73.** [Selected: "Rehearse in memory, bind in
  Ph 73 (Recommended)"]
  - Phase 71 writes the record-checking helpers for RGATE-01 (owner approval), RGATE-02 (amendment adoption) and
    RGATE-03 (go/no-go). They cover presence, a verbatim selection that is one of the offered labels or a free-text
    answer, and the order rules: "Go" requires an approving owner record and an adopted amendment.
  - The helpers are rehearsed over answered record forms built in memory, including each refusal case, per
    memory "rehearse gate tests over a ruled record" (Ph 39: tests passing unruled, 19 of 40 red once answered).
  - Phase 73 adds the binding to the real committed records in the plan that records each gate.
  - No v6.7 gate record path is created or pinned on disk in Phase 71. Record names may be fixed as constants.
- **D71-05 -- v6.6 records: pinned by bytes at the ruling commits.** [Selected: "Bytes at the ruling commits
  (Recommended)"]
  - The working bytes of `69-CHECKPOINT-OWNER.md` equal the blob at `bc00f8ef1a`; those of
    `69-CHECKPOINT-GONOGO.md` equal the blob at `24dbfe1c27`.
  - Order rule: "Go" requires the owner selection "Approve the run package". It is made load-bearing with the
    in-memory pair `tests/test_v66_gate_records.py` already builds (CR69-WR-02 names lines 243/246).
  - The selection must be one of the offered labels or a free-text answer (the G7 gap).
  - Missing-record legs run in memory. The pinned records are never deleted or renamed on disk.

### Items that need a ruling (RDEBT-03, and the folded CR70 items)
- **D71-06 -- Asked at plan time, after research.** [Selected: "Plan time, after research (Recommended)"]
  - Research classifies every item (28 RDEBT-03, 7 RDEBT-02, 11 CR70, and CR69-WR-02) as in-seam or
    ruling-needed. It names the exact file and the pin each fix would move: a byte-pinned file (for example
    `64-WOUT-EDITS.json` pins, memory "byte-pin tests catch ruled test edits"), a frozen-by-record module, a v66
    package file, or a path outside the seam.
  - Before the planner writes plans, the orchestrator asks one AskUserQuestion per ruling-needed item, together
    with the Phase 71 seam ruling (R70-01: appended verbatim before the first plan).
  - No ruling-needed item is fixed before its ruling (ROADMAP SC3).
- **D71-07 -- Per-item options: fix / carry / close.** [Selected: "Fix / carry / close (Recommended)"]
  - Fix: the seam is extended, the pinned file changes, and its byte pin moves in the same plan.
  - Carry: left open to a later milestone.
  - Close as won't-fix, with a stated reason.
  - Each answer is recorded verbatim.
- **D71-08 -- Stale or wrong suggested fixes are asked too.** [Selected: "Ask me per item (Recommended)"]
  - An in-seam item whose review-suggested fix research finds wrong or no longer applicable is asked like a
    ruling-needed item: fix differently / close / carry.
  - No item is closed silently by an agent.

### Phase 70 agent picks, now ruled
- **D71-09 -- Open Question 4 ratified: leftover named on every refusal path.** [Selected: "Ratify: every path
  (Recommended)"]
  - The shipped 70-03 behaviour stands, including `FETCH_FAILED` "<Type>; leftover <path>".
  - The missing test for that leg (CR70-WR-04) is added in Phase 71 under D71-01.
- **D71-10 -- RGATE seam-by-ruling line ratified.** [Selected: "Ratify (Recommended)"]
  - RGATE-01..03 get a seam appended verbatim by ruling before their phase's first plan, like the other later
    requirements.
  - `.planning/v6.7-DISPATCH-RULE.md` is append-only (prefix pinned), so this ratification is recorded here and in
    the Phase 71 seam ruling. The Phase 70 bytes are never edited.

### Claude's Discretion
- Plan count, waves and order. Agent pick (not a ruling): CR70-WR-01/02/03 first, because Phases 72 and 73
  depend on them; then RDEBT-01; then the item fixes grouped by file. Plans run strictly one after another, since
  only one pytest may run at a time.
- The exact refusal code and detail wording for the D71-02 overlap refusal. It must not reuse a code with
  different meaning, and the crash-matrix and refusal-code tables must be checked for pinned code lists before
  planning.
- Test names and helper names.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Milestone rulings and requirements
- `.planning/v6.7-MILESTONE-START-RULINGS.md` -- Q2 (debt scope, verbatim), Q4 (full suite once, in Phase 72).
- `.planning/REQUIREMENTS.md` § RDEBT (RDEBT-01..03, and RDEBT-04 added by D71-01).
- `.planning/ROADMAP.md` § Phase 71 -- goal and success criteria (extended by D71-01).
- `.planning/v6.7-DISPATCH-RULE.md` -- seam per requirement; § Phase seams (the exact three-line form the Phase 71
  seam must be appended in); append-only, prefix pinned. Check: `.planning/v6.7-DISPATCH-CHECK.py.txt`.
- `.planning/phases/70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba/70-CONTEXT.md` and
  `70-PLAN-RULINGS.md` -- D70-01..06, R70-01..04 (R70-03 frozen modules; D70-06 normalisation).
- `CLAUDE.md` -- § Threat models (every `mitigate` row names its check), § Environment invariants, § Scope. Never
  edit the first 8091 bytes.

### Review findings being fixed
- `.planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-REVIEW.md` -- CR69-WR-02,
  CR69-IN-01..07.
- `.planning/phases/70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba/70-REVIEW.md` -- CR70-WR-01..04,
  CR70-IN-01..07; `70-VERIFICATION.md` disclosures 2-5 (each WR confirmed by reproduction).
- `.planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-REVIEW.md` -- WR66-01..11, IN66-01..03.
- `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-REVIEW.md` -- IN67-01..05.
- `.planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-REVIEW.md`, `65.1-REVIEW-R2.md`,
  `65.1-REVIEW-R3.md` -- CR651-W1/W2/I1..I3, CR651R2-W2/I1/I2, CR651R3-I1.
- `.planning/v6.6-CLOSE-RULINGS.md`, `.planning/v6.6-EXECUTION-RULINGS.md` -- the X66-U1 carry of these items.

### Gate records
- `.planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-CHECKPOINT-OWNER.md`
  (committed bc00f8ef1a) and `69-CHECKPOINT-GONOGO.md` (24dbfe1c27) -- read only; never deleted or edited.
- `tests/test_v66_gate_records.py` -- the vacuous `absent_or_verbatim` tests and `gate_order_problems`.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `tests/test_v66_gate_records.py` -- record parsing, `gate_order_problems`, and the in-memory pair (CR69-WR-02
  :243/:246) to make the order rule load-bearing.
- `tests/test_v67_run_package.py` -- `paths_overlap`, `retained_set_mismatch`, the prefix test and its
  load-bearing legs (70-04). The D71-02 normaliser and the D71-03 whole-file pin sit here or are imported here.
- `src/hayes_verify/run_service_entry.py` -- receives `store_root` (:264) and the optional `retained_set`
  (:268, `_retained_keyword`, `retained_set_directory`). It is the natural seat of the D71-02 refusal.
- `src/hayes_verify/riskmvp_fetch.py` -- `_remove_temp`, `_with_leftover` (70-03), for the CR70-WR-04 test.

### Established Patterns
- Load-bearing legs are in memory only (`pytest.MonkeyPatch.context() as patch`, never `as monkeypatch`); no
  on-disk disarm (memory: classifier denies on-disk disarm legs).
- RED is an AssertionError, never an ImportError (memory: executors substitute ImportError for RED).
- New test files join shard 6 with the collected counts updated in `tests/suite_shards.json` (R70-04 precedent).

### Integration Points
- The crash matrix pins the `run_service_*` module names (memory). An edit to `run_service_entry.py` is allowed; a
  new module is not.
- Refusal-code tables or crash-matrix expectations may pin the entry's refusal set. Research must grep before
  planning.
- `tests/test_v61_closing_packet.py` / gate re-pin (CR70-IN-02/03) sit in the R70-04 seam files; the R70-03
  frozen modules stay untouched.

</code_context>

<specifics>
## Specific Ideas

- CR70-WR-02's measured failing spellings: `C:/s/r.`, `C:/s/r ` (trailing space), `//?/C:/s/r` and `//./C:/s/r`,
  each against `C:/s/r/retained`. Use them as fixture cases.
- Order rule wording from CR69-WR-02: "Go" requires owner selection "Approve the run package".
- The CR70-IN items are small. For example, IN-05 makes `placeholder_problems` report a short command line as a
  named problem instead of raising IndexError, and IN-07 makes `_LAST_RMTREE` order-independent.

</specifics>

<deferred>
## Deferred Ideas

None raised in discussion. Any per-item "carry" ruling under D71-07 is recorded in the plan-time rulings file, not
here.

</deferred>

---

*Phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651*
*Context gathered: 2026-12-04*
