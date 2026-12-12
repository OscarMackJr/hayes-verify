# Phase 85: Suite Precheck & Code Fixes - Context

**Gathered:** 2026-12-12
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 85 delivers four things. Each fix is RED first.

- **AUD71-5 and the durable precheck (CDFIX-01).**
  `tests/test_v67_consumption_record.py::test_the_close_marker_and_record_checks_see_files_and_dangling_links` stops
  leaving dangling links under the basetemp. The dangling-link walk and the shard precheck, which today exist only at
  `C:/temp/v71-p83/83-dangling.py` and `83-precheck.sh`, become committed Python scripts under `scripts/`.
- **Coded read-model refusals (CDFIX-02).** This covers AUD71-6 and CR83-IN-01. In `src/hayes_verify/demo5_read_model.py`,
  a terminal missing `manifest_sha256`, `package_sha256` or `terminal_state`, and an accounting or package row missing
  `control_id`, get a coded refusal instead of an uncoded KeyError. A consumption record nested past the recursion
  limit no longer escapes as a RecursionError.
- **A fail-closed driver (CDFIX-03).** This covers CR83-IN-02. `main` in `scripts/demo5_real_render.py` returns a
  tested exit code on `resolve()`, listing, `build_inputs` and manifest-parse failures.
- **The 18 carried Phase 84 review findings (new CDFIX-04, D85-01..04).** Rulings R84-E1, R84-E2 and R84-E3 carried
  them here. All are fixed RED first:
  - from 84-REVIEW.md: WR-01..07 and IN-01..05;
  - CR84G-IN-01;
  - CR84G2-WR-01..03 and CR84G2-IN-01..02.

The Phase 84 sitting declined nothing (ROUTES 0), so no sitting item was routed here.

Requirements: CDFIX-01, CDFIX-02, CDFIX-03, and CDFIX-04 (added by D85-03). Success criteria: ROADMAP.md § Phase 85,
with a fifth criterion for CDFIX-04 (D85-03).

Not in this phase:
- the CHECK83 and ENDCHK successors (Phase 86);
- any governed suite run (v7.2 Q5: the end suite only, in Phase 86);
- the real-render pin `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256`, which only
  the end suite confirms (D78-10);
- any edit to `CLAUDE.md`, `.gitignore` or `pyproject.toml`, and any new or renamed `run_service_*` module (ROADMAP SC4);
- any edit to a Phase 84 record (SUMMARY, VALIDATION, VERIFICATION, REVIEW, sitting record, packet, REC72 or the
  rulings files). Only the two checkers DEBT72 and SIT84 are edited, under D85-02.
</domain>

<decisions>
## Implementation Decisions

On 2026-12-12 the orchestrator asked every question below through its own `AskUserQuestion` in the main session.
Every answer was the Recommended option, and none was free text.

### Carried Phase 84 findings (CDFIX-04)
- **D85-01. Fix all 18, RED first.** Each of the 18 findings gets a fix plus a named in-memory plant that is RED
  before the fix and GREEN after it. This is the 84-05/84-06 pattern. There is no sitting, and no finding is accepted
  without a ruling. If a planner or executor finds that a finding cannot be fixed additively, or that the fix needs an
  existing assertion changed, that is a STOP for a developer ruling, never an agent pick. T-84-58 still applies: an
  assertion change needs a ruling.
- **D85-02. The checker findings are fixed in place in Phase 85.** Seven findings are in the checkers
  `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` (DEBT72) and
  `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt` (SIT84): WR-03..07,
  IN-03 and IN-05. Each is fixed additively in its own file, and each fix adds a plant to that file's `--self-test`
  that is RED before the fix. Fixing them in place, rather than in Phase 86 or as successors, is ruled. After the
  edits, `--check-record` over the unchanged ruled records must still print `PROBLEMS 0`. That is
  `.planning/v7.2-RECORD-DEBT-RULINGS.md`, and `84-SITTING-RULINGS.md` with `84-SITTING-PACKET.md`. Git history keeps
  the bytes Phase 84 was judged by (93e438c85c and earlier). The new self-test totals (above 24 and 39) are
  pre-registered in each plan.
- **D85-03. A new requirement CDFIX-04 tracks the 18.** It is added by hand to `.planning/REQUIREMENTS.md` (§ CDFIX
  and the traceability table, Phase 85, Pending) and to ROADMAP § Phase 85 (the Requirements line and a fifth success
  criterion), listing the 18 ids. A SUMMARY that fixes some of them uses `requirements-completed: [CDFIX-04]` only in
  the plan that finishes the last one. Earlier plans use `requirements-contributed: [CDFIX-04]` (D84-01).
- **D85-04. The Phase 86 disposition table holds 50 rows (32 + 18).** It follows Q6 ("every item disposed"). The
  ROADMAP Phase 86 SC3 figure `ROWS 32` and CDEND-03's wording become `ROWS 50`, by hand, at the same time as D85-03.
  Phase 86 plans the table rows; Phase 85 only records each finding's fixing commit and named plant in its SUMMARYs.

### Driver exit codes (CDFIX-03)
- **D85-05. One new code per stage, 7 to 10.** A failure of `resolve()` returns 7, `listing()` returns 8,
  `build_inputs()` returns 9, and the manifest `json.loads` (with its `retained_set_sha256` read) returns 10. The
  existing codes 0 and 2-6 keep their meaning, and no existing leg's expected code changes.
- **D85-06. The output is the `_error_entry` line.** Each failure prints `error <stage> <ExcType>: <msg>` through the
  existing `_error_entry` helper, as the deliver path does: a hit, never a traceback (D82-02). Each leg asserts the
  exit code and the stage token.
- **D85-07. A per-stage guard, and nothing written.** Each call is wrapped where it stands. A failure returns before
  render or deliver. Each leg runs over a fixture store and asserts that the output directory is still empty or absent
  afterwards.

### Read-model refusals (CDFIX-02)
- **D85-08. Reuse `READ_RECORDS_UNREADABLE`.** The missing-key checks extend `_records_shape_problem`, and each
  missing key gets its own fixed detail with no path in the message (CR81/GI-01 pattern). No new refusal code enters
  the vocabulary.
- **D85-09. Deep nesting in the consumption record is treated like non-JSON bytes.** `_parse_consumption` catches
  `(ValueError, RecursionError)` and passes the bytes on, so deep nesting gives the same "case b" outcome as unreadable
  bytes. This mirrors `_loads` (CR81-WR-01).
- **D85-10. Five plants, in memory.** The plants are `manifest_sha256`, `package_sha256`, `terminal_state`,
  `control_id` and deep nesting. `control_id` has two legs, the accounting row and the package row, in one
  parametrised test. All are built from the existing fixture builders in memory, and each is RED first by its own
  assertion, never by ImportError or KeyError collection. `tests/test_demo5_purity.py` stays green.

### AUD71-5 and the scripts (CDFIX-01)
- **D85-11. Unlink in a `finally`.** The AUD71-5 test keeps every existing assertion and removes each link it made in
  a try/finally, so no link dangles even when an assertion fails. A new named test fails if a dangling link remains
  under that test's `tmp_path` after it runs. It is RED first against the unfixed test. Any `.unlink()` form must pass
  the consumption-record sweep (`tests/test_demo1b_consumption_record.py`).
- **D85-12. Port both scripts to Python.** `scripts/` gains a dangling walk that prints `DANGLING <n>`, and a shard
  precheck that takes the frozen sha and N0 as arguments, prints the `CHECK ...` lines and ends `PRECHECK_OK` or
  `PRECHECK_FAIL <what>`. The precheck runs from the repository root, with no hard-coded `cd`. Both run via
  `./.venv/Scripts/python.exe`, are ruff-clean, and stay inside the line-length regression gate. The suggested names
  `scripts/suite_dangling_walk.py` and `scripts/suite_precheck.py` are not binding. Phase 86's end suite uses them.
- **D85-13. Both scripts are tested over fixture trees.** One test file, assigned to a shard, contains both. The walk
  is shown to count a planted dangling link. The precheck is shown failing on a wrong-head and a porcelain-mismatch
  fixture through an injected runner, with no real git mutation and no real process kill.

### Claude's Discretion
- Plan order and wave shape. A suggestion: CDFIX-01 first, because it unblocks Phase 86's precheck; then CDFIX-02 and
  CDFIX-03; then CDFIX-04, grouped by file (the recurrence test, DEBT72, SIT84).
- The exact fixed detail strings, test names and script names.
- How the precheck counts venv Python processes in a way that can be tested (an injected runner).
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Binding rulings and requirements
- `.planning/v7.2-MILESTONE-START-RULINGS.md`: Q5 (one end suite, in Phase 86), Q6 (every item disposed), Q8
  (unattended, stopping at gates).
- `.planning/REQUIREMENTS.md`: CDFIX-01..03, and CDFIX-04 once added (D85-03). Also § Enforcement and § Done rule.
- `.planning/ROADMAP.md` § Phase 85: success criteria 1-4, and SC5 for CDFIX-04 once added.
- `.planning/phases/84-records-recurrence-check-disposition-sitting/84-EXECUTION-RULINGS.md`: R84-E1, R84-E2 and
  R84-E3, the rulings that carried the 18 findings here. Each finding is fixed as its review describes it.
- `CLAUDE.md`: § Threat models (every mitigation names an executable check), § Environment invariants, § Scope.

### The 18 findings (verbatim sources)
- `.planning/phases/84-records-recurrence-check-disposition-sitting/84-REVIEW.md` (f6179207ad): WR-01..07 at
  :214-298, IN-01..05 at :300-330.
- `.planning/phases/84-records-recurrence-check-disposition-sitting/84-REVIEW-GAPS.md` (96baee3596): CR84G-IN-01 at
  :138.
- `.planning/phases/84-records-recurrence-check-disposition-sitting/84-REVIEW-GAPS-2.md` (e03e07d110):
  CR84G2-WR-01..03 and IN-01..02 at :66-160.
- `tests/test_planning_record_frontmatter.py`, the recurrence test. It is edited here. It judges this phase's own
  SUMMARYs, VALIDATION, VERIFICATION and REVIEW (D84-14: run it after each record commit).
- `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` (DEBT72) and `84-SITTING-CHECK.py.txt` (SIT84): edited in place (D85-02).

### CDFIX-01..03 evidence
- `.planning/research/v7.2/RESEARCH.md` (agent-written, not binding). § 3 covers AUD71-5 and AUD71-6. § 4 covers
  CR83-IN-01/02. Trap 3 says the consumption-record sweep belongs in the verify set.
- `C:/temp/v71-p83/83-dangling.py` and `C:/temp/v71-p83/83-precheck.sh`: the scratch originals of the two scripts.
- `.planning/v7.1-CLOSE-RULINGS.md`: C9 and C10, the source of AUD71-5/6.
- `.planning/phases/83-end-suite-disposition-closure/83-REVIEW*.md`: CR83-IN-01 and CR83-IN-02.
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `scripts/demo5_real_render.py`:
  - `main` (:518-584) holds codes 2-6.
  - `_error_entry` is the error-line helper. The deliver path (:577-581) shows the pattern for D85-06.
  - Its keyword injection (`store_root`, `retained_parent`, `render_fn`, ...) lets legs run over fixture stores (D82-04).
- `src/hayes_verify/demo5_read_model.py`:
  - `ReadModelRefused(code, detail)` (:151);
  - `_loads` already catches `(ValueError, RecursionError)` (:170);
  - `_records_shape_problem` (:178) returns fixed details;
  - `_parse_consumption` (:225) catches only ValueError.
- `tests/test_planning_record_frontmatter.py` has the in-memory plant harness: `overlay=` dicts, `review_as` and the
  `test_<rule>_is_load_bearing` legs. The CR84G2 and 84-REVIEW recurrence-test findings reuse it.

### Established Patterns
- **RED by assertion only.** A RED is the plant's AssertionError, recorded verbatim. It is never an ImportError,
  NameError, KeyError or collection error. Executors have substituted those before.
- **Plants and disarm legs live in memory, never on disk.** The classifier denies on-disk disarm legs. No
  `monkeypatch`, `sys.modules`, `importlib` or `exec` may appear in the text of a test file.
- **Tracking is by hand.** ROADMAP.md (CRLF), REQUIREMENTS.md and STATE.md (LF) are edited with byte-safe scripts.
- **No `.py` under `.planning/`.** The checkers stay `.py.txt`. New scripts go under `scripts/`.

### Integration Points (traps)
- **Byte and figure pins.** `tests/test_demo1a_profile_boundaries.py` names `demo5_read_model`. Its module-scope
  figures (R66-C07) may pin that module's measured set, so check it after the read-model edit. Shard files and
  83-PREREG/83-ASSIGNMENT json also name the touched files. The 83 records are frozen and are not edited.
  `tests/suite_shards.json` and `tests/suite_estimates.json` gain entries only for new test files.
- **New test files** need a shard assignment and must pass `tests/test_suite_shard_partition.py`,
  `test_run_service_pins.py`, `test_run_service_crash_matrix.py` and `test_demo0_component_discovery.py`. A new
  `scripts/` module may reclassify discovery tokens (the Phase 15 collision), so run `tests/test_demo0_*.py` after
  adding one.
- **Consumption-record sweep.** `tests/test_demo1b_consumption_record.py` and `tests/test_v67_consumption_record.py`
  sweep every test file. `.unlink()` and rebinding forms in the AUD71-5 fix and the new test must pass them.
- **The recurrence test judges this phase.** Every 85-*-SUMMARY needs a `requirements-completed:` flow list (or
  `requirements-contributed:`, D84-01). 85-VALIDATION.md must be compliant before a passed 85-VERIFICATION (D84-02).
  `verified:`/`reviewed:` must be real UTC instants written after every commit the file cites.
- **One pytest at a time, run in the background.** Never `--basetemp`, and never the full suite.
</code_context>

<specifics>
## Specific Ideas

- **The 18 ids, exactly:**
  - WR-01, WR-02, WR-03, WR-04, WR-05, WR-06, WR-07;
  - IN-01, IN-02, IN-03, IN-04, IN-05 (84-REVIEW.md);
  - CR84G-IN-01;
  - CR84G2-WR-01, CR84G2-WR-02, CR84G2-WR-03, CR84G2-IN-01, CR84G2-IN-02.

  Several findings remove or merge an existing assertion. CR84G2-IN-01 is an example: :645 and :650 are the same
  check. Under D85-01 each such removal is a STOP for a ruling, unless the fix can keep the assertion.
- **The CR84G2-WR-01 fix:** `is_midnight` must not raise on `0001-01-01T00:00:00+05:00` or
  `9999-12-31T23:00:00-05:00`. The orchestrator's reproduction is at `C:/temp/v72-p84/84-06-orch-wr01.py`.
</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within the phase scope. The changes to ROWS 50 (D85-04) and to CDFIX-04 (D85-03) were
ruled here and are applied by hand at this context commit.
</deferred>

---

*Phase: 85-suite-precheck-code-fixes*
*Context gathered: 2026-12-12*
