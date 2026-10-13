# Phase 40: Six-Shard Governed Suite - Context

**Gathered:** 2026-10-13
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 40 makes every later full-suite run in v6.0 fit the 2-hour in-session limit with headroom
(SHARD-01..04; start ruling Q1; re-sharding rulings RS1-RS4). The governed suite runs as six serial
shards from the one committed manifest `tests/suite_shards.json`, assigned from the Phase 39
close-run timings, measured once at a frozen commit with each shard under 3600 s, and shown to be
the same suite. Every existing pinned assertion, procedure document or record the change touches is
named in the plan and superseded under the developer's recorded ruling.

Fixed before this discussion and not re-opened:
- six shards (RS2); Phase 39 close-run timings, no new unsharded baseline (RS3);
- fixture-only: no run against a target, no network, no credential, no push (CLAUDE.md § Scope,
  unamended; start ruling Q2);
- `pyproject.toml`, `.gitignore` and any `conftest.py` are not edited; no dependency or pytest
  plugin is added (REQUIREMENTS.md Out of Scope);
- `SUITE-MEASURE-PHASE-39.json`, `39-DISPOSITION.md` and the GATE-02 record stay byte-identical;
  rows TD33-01..03 are superseded in a new record, never rewritten;
- longest-first assignment with a path tie-break and no hashing; the manifest, not the script, is
  the contract; plain documented commands, nothing launches pytest on anyone's behalf (D33-07,
  D33-08, D33-11);
- an edit to any existing pinned assertion is a named developer stop, never decided by the planner
  or an executor (start ruling Q12; ROADMAP Phase 40 goal).

Out of scope: speeding up or splitting any individual test file; node-level sharding; the closing
re-measurement (SHARD-05, Phase 45); anything in Phases 41-46.
</domain>

<decisions>
## Implementation Decisions

All D40-01..16 were selected by the developer at the orchestrator's own AskUserQuestion in the main
session on 2026-10-13, one question per call (verbatim selections and every option offered are in
`40-DISCUSSION-LOG.md`). No subagent sat between any question and its answer. Rationale text below
is the option description as offered, not the developer's words. An option marked "(Recommended)"
was the orchestrator's recommendation; a selection of it is the developer's ruling.

### Manifest and pin supersession
- **D40-01 Edit the existing manifest.** `tests/suite_shards.json` becomes six shards and stays the
  one manifest, as SHARD-01 says. No second manifest file. The existing test files that pin it are
  re-keyed under the developer's ruling (D40-02..04, D40-05).
- **D40-02 Manifest-figure pin: history half only.** In
  `tests/test_demo3_debt_pins.py::test_the_manifest_recorded_figures_equal_the_base_blob` the
  assertion that the blob at `87b5711700` holds the Phase 33 figures stays; the working-tree lines
  are removed and nothing is added in their place. `RECORDED_FIGURES` is not edited. The developer
  did not select the offered option that adds a new test tying the manifest's figures to the new
  measurement record, so no such test is planned.
- **D40-03 Phase 39 measurement test reads the manifest at the run commit.** In
  `tests/test_demo3_debt_suite_measurement.py::test_the_measurement_record_holds_the_close_run_figures`
  both `snapshot_problems(...)` calls (lines 314 and 332 at HEAD `92ed4b1bdd`) read the manifest blob
  at `d0667e2278268d5721d66490372c3da5a63e0a42` instead of the working tree, using the reader the
  file already has for its files check. The record, the planted controls and the test name are
  unchanged.
- **D40-04 Partition test: the smallest edit.** In `tests/test_suite_shard_partition.py`,
  `SHARD_NAMES` becomes six names, the message at line 99 says six, and the shape test's planted
  manifests go from three to six with the wrong-count control from two to five. The planted
  three-shard manifests in the count, ceiling and partition-fire tests stay as written (their
  predicates never read the names). `CEILING_SECONDS = 3600` is untouched.

### Sign-off of the pinned-edit list
- **D40-05 A blocking checkpoint before any pinned edit.** Today's answers fix the approach. The
  plan builds the full list from the code (every edited existing test node, both procedure
  documents, the TD33 rows and CARRIED_RESHARD, the shard tool's commands), and a
  `checkpoint:human-verify gate="blocking"` puts that list to the developer before the first
  existing assertion is edited. Anything found later that is not on the list is a new stop.
- **D40-06 "Touched" means any pre-existing file that differs.** The completeness test of success
  criterion 4 requires every file that existed at the phase's opening commit and differs at HEAD
  under `tests/`, `scripts/` and `.planning/suite-runtime/` to be on the signed list, and for test
  files every changed existing test function to be named. New files are not "touched". Nothing is
  exempt by being unlisted.
- **D40-07 Keep every test name.** Bodies are re-keyed; no existing test function is renamed or
  deleted. `test_the_manifest_has_the_pinned_shape_and_three_shards` keeps its name while checking
  six, and the signed list states that. The Phase 33 records citing it are not edited.
- **D40-08 One question per group at the checkpoint.** The items are grouped (as offered: the
  partition test, the Phase 39 pin tests, the shard tool commands, the procedure documents, the
  TD33 rows and CARRIED_RESHARD) and the developer answers each group. A group not approved stays
  NOT YET RULED and its edits are not made; the others proceed.

### Estimate rule for untimed files
- **D40-09 The file's own single-file run time.** The one stated rule of SHARD-02: an untimed
  file's estimate is the seconds pytest reports when that file is run alone, recorded with the
  summary line it came from. Assignment refuses an untimed file with no recorded entry.
- **D40-10 A separate committed estimates file.** A new file beside the manifest lists each untimed
  file, its seconds and its source summary line; the `assign` command reads it. The manifest's
  pinned key sets (`MANIFEST_KEYS`, `SHARD_KEYS`) are not edited.
- **D40-11 Junit time as measured; "timed" means at least one junit testcase.** A file with at
  least one testcase in the close-run junit files is timed and needs no estimate, including the two
  files measured at 0.0 s. The three files that gained tests after the run keep their junit time,
  and the record names them as under-counted. The real six-shard run settles it.
- **D40-12 A later new file goes to the lightest shard.** Once the manifest is measured, a new test
  file goes to the shard whose recorded seconds are lowest (lowest index on a tie) and gets an
  estimates entry under D40-09. Existing files are not re-assigned between measurements. This is
  the rule for Phase 40's own late files and for Phases 41-45.

### Measurement and same-suite proof
- **D40-13 Whole-tree collect-only is the reference.** At the frozen commit one whole-tree
  `--collect-only` gives the reference id set. The union of the six runs' ids must equal it, no id
  may appear in two shards, the failed set must equal the eleven known ids and no error id may
  appear. A new additive tool command does this; `compare` is left unchanged.
  `unsharded_collected` comes from that collection, never from the shard sum.
- **D40-14 A shard at 3600 s or more: one re-assignment and re-run, then stop.** The plan allows
  one automatic pass: re-assign from the new six-shard timings, commit, and run all six again at
  the new frozen commit. Both runs are recorded as measured, never adjusted. If a shard is still at
  or over 3600 s, stop for the developer. (The developer selected this over the recommended
  "record it and stop".)
- **D40-15 Figures go to the manifest and a new measurement record.** The six shards run at a
  frozen commit whose manifest reads `measured: false`. A following commit writes the new record
  beside `SUITE-MEASURE-PHASE-39.json`, built by code from the six output files, and sets the
  manifest to `measured: true` with the six collected counts, seconds and the collect-only total.
  The partition test's 3600 s ceiling then judges the new figures.
- **D40-16 The orchestrator runs the shards, in session.** As at the Phase 38 and 39 closes: each
  shard is launched in the background, one at a time, with the pre-shard checks before each and a
  check that the output file and a live process exist after each launch. No executor subagent runs
  a shard.

### Claude's Discretion
Not asked in this discussion. Each is the planner's to propose; where a choice edits an existing
file it goes on the D40-05 list and reaches the developer at the checkpoint.
- The shard tool's additive changes: a repeatable `--junit`, a shard-count argument, the estimates
  input, the name of the new union-check command. `assign(table, 3)` keeps its positional
  signature; `compare`, `summarize` and `collect-check` keep their behaviour.
- Where the eleven known failed ids are held for the new command (the tool's `KNOWN_FAILED_IDS`
  holds nine; the two S13 timeout ids are in `test_demo3_debt_suite_measurement.py`).
- The name and path of the estimates file, the new measurement record and its judging test, and
  the signed supersession record; the run order of the six shards; whether the standalone DEMO-0
  pass is repeated.
- The wording by which the two procedure documents state six shards and the RS3 departure from the
  unsharded-baseline step, within `ALLOWED_PYTEST_TOKENS`.
- The form of the record that supersedes rows TD33-01..03 and CARRIED_RESHARD going forward.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Requirements and rulings
- `.planning/REQUIREMENTS.md` — SHARD-01..04 (and SHARD-05 for what Phase 45 will re-measure); the
  Out of Scope table
- `.planning/ROADMAP.md` § Phase 40 — goal and the four success criteria
- `.planning/RESHARD-RULINGS-2026-10-13.md` — RS1-RS4 verbatim, and the hand-off facts (the list of
  what changing the shard count forces; where the close-run junit files are)
- `.planning/v6.0-MILESTONE-START-RULINGS.md` — Q1, Q2, Q11 (closing re-measurement), Q12 (forks
  ruled at each phase)
- `./CLAUDE.md` — threat-model rule (a mitigation names its enforcing check), § Human checkpoints,
  § Environment invariants, § Scope
- `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md` —
  CARRIED_RESHARD "Let stand" at R `d667f67bda`; not edited, re-opened or re-ruled

### Research (design input only)
- `.planning/research/v6.0/SUMMARY.md` — disagreements D12, D13; verified fact 2; "Pins that
  re-sharding must supersede"
- `.planning/research/v6.0/ARCHITECTURE.md` § 7 — data flow, the forced-edit table with node ids,
  the order that keeps every committed state green
- `.planning/research/v6.0/PITFALLS.md` — Pitfall 8 (8a-8e), Pitfall 15

### Pinned tests and files the change touches
- `tests/suite_shards.json` — the manifest (D40-01, D40-15)
- `tests/test_suite_shard_partition.py` — `SHARD_NAMES` line 34, shape predicate lines 97-100, shape
  test line 320, ceiling lines 30 and 141-153, docs test line 487
- `tests/test_demo3_debt_pins.py` — `RECORDED_FIGURES` lines 54-59, the figure pin lines 252-257
- `tests/test_demo3_debt_suite_measurement.py` — `_manifest()` lines 300-301, the snapshot calls
  lines 314 and 332, `RUN_COMMIT` line 470, `manifest_files_at` line 482, the untracked-set pin
  line 424, `ROWS_NAMING_THE_RUN_COMMIT` line 649
- `tests/test_demo3_debt_records.py` — the tests that pin `39-DISPOSITION.md` rows TD33-01..03
- `scripts/suite_shard_tools.py` — `assign` line 82, `file_seconds_from_xml` line 94,
  `KNOWN_FAILED_IDS` line 56, `compare` line 171, the CLI lines 311-332
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` and
  `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` — three shards and a baseline step today

### Records that must stay byte-identical
- `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json`
- `.planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md`
- `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md`
- `pyproject.toml` (`git diff --quiet -- pyproject.toml` exits 0)

### Prior phase context
- `.planning/phases/33-governed-suite-runtime-sharded-full-suite/33-CONTEXT.md` — D33-01..12
- `.planning/phases/39-address-tech-debt-33-38/39-CONTEXT.md` — D39-12 (the manifest-figure pin),
  D39-15 (the untracked manifest set)
- `.planning/phases/39-address-tech-debt-33-38/39-VALIDATION.md` — single-file gate timings of the
  nine `tests/test_demo3_debt_*.py` files (lines 59-67)
- `.planning/phases/39-address-tech-debt-33-38/39-SUITE-RUN.md` — the close run and its eleven ids
</canonical_refs>

<code_context>
## Existing Code Insights

Measured by the orchestrator in this session at HEAD `92ed4b1bdd` (read-only; nothing was run under
pytest and nothing was written to the repository). They are the orchestrator's measurements, not
developer rulings.

### Reusable Assets
- `scripts/suite_shard_tools.py`: `assign` already takes a shard count; `_manifest_dict` already
  emits `shard-{i}` for any count; `collect-check` and `collection_partition_problems` are already
  N-shard generic; `parse_run_output` refuses a cut-off run.
- `tests/test_demo3_debt_suite_measurement.py` already reads a manifest blob at a commit
  (`manifest_files_at`), which D40-03 reuses; the whole file is the pattern for the new record's
  judging test (a record built by code, canonical JSON, a planted control per limb).
- The close-run outputs are outside the repository at
  `C:\temp\standars\hayes-verify-run39-close-outputs\` (`shard-{1,2,3}.xml` and `.txt`). They are
  never copied in.

### Established Patterns
- A blocking checkpoint record is built by code as an unruled skeleton, asked only by the
  orchestrator, recorded verbatim and committed alone; a record built from it is bound to the
  ruling commit (Phases 38 and 39). Gate tests are rehearsed over answered forms before asking.
- Long pytest runs go to the background through `run_in_background`; the summary line is read from
  the output file, never from a piped exit code; one pytest process at a time.
- New test modules are swept by the governance gates (line-length carve-out pin, credential sweep,
  Phase 15 discovery tokens, consumption-record sweep); run them after adding a file.
- STATE.md, ROADMAP.md and the requirement ticks are written by hand; no `state.*`, `roadmap.*` or
  `phase.complete` helper.

### Integration Points
- The three close-run junit files map all 7141 testcases to a file in the current manifest; none
  is unmapped. Their testcase seconds sum to 16244.21 s over 241 files.
- One file has no measurement at all: `tests/test_demo3_debt_suite_measurement.py` (single-file
  gate timing `42 passed in 43.26s`, `39-VALIDATION.md` line 67). Two files were measured at 0.0 s
  (`tests/test_branch_rationale_consistency.py`, 3 testcases; `tests/test_github_api_invocation.py`,
  2 testcases). The tool seeds every file at 0.0 and cannot tell the two cases apart, so D40-11's
  definition needs the testcase count, not the seconds.
- Files that gained tests after `d0667e2278`: `tests/test_demo3_debt_checkpoint.py`,
  `tests/test_demo3_debt_pins.py`, `tests/test_demo3_debt_records.py`.
- `tests/test_demo0_summary_mutation_kills.py` is 2862.69 s alone. A trial six-way assignment with
  untimed files at zero gives loads of 2862.7 s for a one-file shard and about 2676.3 s for each of
  the other five (file counts 1, 46, 47, 48, 48, 51). These figures will move once estimates and
  Phase 40's own files are added; re-measure before pre-registering.
- The two S13 timeout ids are both in `tests/test_demo0_terminal_determinism.py`, so the research
  suggestion to put them on different shards cannot be done at file granularity.
- The manifest lists 13 untracked files that `test_the_manifest_untracked_files_are_pinned` pins;
  the six-way assignment must keep all 13 listed.
- The current manifest still holds the Phase 33 figures (4995 collected; 2375.44, 2321.62,
  2423.84 s), and the Phase 39 record's `manifest_snapshot` equals them.
</code_context>

<specifics>
## Specific Ideas

Orchestrator observations for the planner. None is a developer ruling.

- **Order that keeps every committed state green** (ARCHITECTURE § 7.1): additive tool changes and
  new tests first; the checkpoint; then the manifest at six shards with `measured: false` together
  with the re-keyed assertions; the frozen-commit measurement; then the record and
  `measured: true`.
- **D40-06 needs a bounded comparison.** Later phases add rows to the manifest, so a completeness
  test that compares the phase's opening commit with HEAD would go red in Phase 41. The plan must
  say how the comparison is bounded; if that needs a decision, it is asked at the checkpoint.
- **D40-14's second pass edits the manifest again.** The re-assignment and the second frozen commit
  should be named on the signed list in advance, so the automatic pass does not need a new stop.
- **Stated limit from D40-02 and D40-15.** No test ties the manifest's recorded figures to the new
  measurement record; the plan states this as a limit rather than adding the test.
- **Headroom.** The one-file shard has about 12 minutes under 3600 s. Every shard ran 7 to 13
  minutes slower at the Phase 39 close than at the Phase 38 close, on shards about twice as long,
  with no cause measured.
- **Wall time.** Six shards are about 4.6 hours of serial runs; a D40-14 second pass adds about as
  much again. Quote a range, not a figure.
- **Checkpoint mechanics.** The checkpoint is never satisfied by agent text and never
  auto-approvable; if it has not been performed the record says so; a partial ruling closes only
  the groups ruled on (CLAUDE.md § Human checkpoints; D40-08).
</specifics>

<deferred>
## Deferred Ideas

- Splitting or speeding up `tests/test_demo0_summary_mutation_kills.py`, the file that sets the
  floor of any file-level shard. Not this phase; a separate lever if the one-file shard runs out of
  headroom.
- Finding the cause of the 7 to 13 minute per-shard slow-down between the Phase 38 and Phase 39
  closes. Still unmeasured.
- The closing six-shard re-measurement is SHARD-05 in Phase 45, with its own record.

None of these came from the developer during the discussion; the discussion stayed within the
phase's scope.
</deferred>

---

*Phase: 40-six-shard-governed-suite*
*Context gathered: 2026-10-13*
