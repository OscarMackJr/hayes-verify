# Phase 33: Governed Suite Runtime (Sharded Full Suite) - Context

**Gathered:** 2026-10-04
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 33 makes the governed full suite fit the 2-hour in-session limit (SUITE-01..03, start ruling Q6).
The suite (178 `tests/test_*.py` files; 9 failed, 4974 passed, 1 skipped in 6843.91s at `813fffd2a9`) is
split into serial shards defined by one committed manifest of explicit test-file lists. A named test
proves the manifest is a true partition, and one sharded run is shown to be the same suite as one
unsharded run, node id for node id.

Fixed before this discussion and not re-opened:
- serial shards from a committed manifest, each a separate
  `./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock` command
  (research Fork 1, REQUIREMENTS.md design decisions);
- no `conftest.py` (`tests/test_aa4_suite_lint.py` asserts none exists), no `pyproject.toml` change
  (byte-pinned), no `--basetemp` override and never two pytest runs at once (guard hook);
- no `src/`, `schemas/` or `contracts/` change; no production behaviour changes.

Out of scope: speeding up individual tests; any pytest plugin or dependency; any change to test
assertions; anything in Phases 34-38.
</domain>

<decisions>
## Implementation Decisions

All D33-01..12 were selected by the developer at the orchestrator's own AskUserQuestion in the main
session on 2026-10-04 (verbatim selections in `33-DISCUSSION-LOG.md`). Rationale text is the option
description as offered, not the developer's words.

### Measurement runs
- **D33-01 One run, both jobs.** A single unsharded run with `--durations=0`, in the background, is both
  the SUITE-03 baseline (pass count, the nine failure ids) and the per-file timing source.
- **D33-02 If cut off: the developer runs it.** If the unsharded run is cut off at the 2-hour tool
  limit, the developer runs the same command in their own terminal (no time limit) and supplies the
  output. This is a stop for the developer, not a workaround.
- **D33-03 Exact node-id match.** "The same suite" (SUITE-03) means the same set of passed node ids, the
  same nine failed node ids and the same skipped id, compared as sets; counts alone are not enough.
- **D33-04 Sequence.** Commit the partition test plus a provisional (hand-made) manifest; run the
  unsharded baseline with durations at that commit; rebalance the manifest from the timings (manifest
  file only); then run the shards. The record states the two commits differ only in the manifest, with a
  `git diff --name-only` check proving it.

### Shard count & headroom
- **D33-05 Three shards.** About 38 min each at today's 1h54m, leaving room for the tests v5.0 adds.
- **D33-06 60-minute ceiling.** Every shard is measured under 60 minutes; when any shard passes 60
  minutes, re-sharding is due. A test reads the recorded times in the manifest.

### Assignment & manifest
- **D33-07 Script once, commit the result.** A committed script assigns files longest-first to the
  least-loaded shard, ties broken by path, no hashing. Its output is committed as explicit, reviewable
  per-shard file lists. The manifest, not the script, is the contract.
- **D33-08 `tests/suite_shards.json`.** Shard names, each shard's sorted file list and its measured
  seconds; pinned by the partition test.
- **D33-09 Unassigned files fail.** A new `tests/test_*.py` file that no shard lists fails the
  partition test; nothing is skipped or defaulted.
- **D33-10 Timings committed as a record.** The baseline run's per-file durations table is committed as
  the source the assignment came from; a record, not a test input.

### Running & placement
- **D33-11 Documented commands, no launcher.** Each shard is a plain background
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>` command, run one after
  another; a document gives the exact procedure. Nothing launches pytest on anyone's behalf.
- **D33-12 Placement by balance; checks between shards; dispatch template.** Walker and known-failure
  tests take no special shard (they read files from disk, not the collected set); the record states which
  shard each of the nine landed in. Before each shard: no running python
  (`ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0) and an unchanged full porcelain count; after the
  last, a node-id-exact comparison with the baseline. Phase 33 also commits a reusable executor dispatch
  template under `.planning/` holding the standing executor rules, cited by later dispatches.

### Claude's Discretion
- The provisional manifest's hand split (any disjoint, complete 3-way split).
- Exact names: the partition test file and functions, the assignment script, the procedure document and
  the dispatch template (respect the research naming advice: new test modules outside the
  `test_demo1a_phase*_governance` glob families, and check the Phase 15 discovery-token rule).
- How the node-id comparison is computed from the run outputs (e.g. `-rA` or `--junitxml` to a scratchpad
  path outside the repo), so long as no pytest configuration changes.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Requirements and rulings
- `.planning/REQUIREMENTS.md` — SUITE-01, SUITE-02, SUITE-03 and the design decisions section
- `.planning/ROADMAP.md` — § Phase 33 success criteria
- `.planning/v5.0-MILESTONE-START-RULINGS.md` — Q6 (suite phase first), Q10 (roadmap approval)
- `./CLAUDE.md` — threat-model rule (named enforcing checks), environment invariants, protected worktree

### Research
- `.planning/research/v5.0/SUMMARY.md` — Fork 1 (resolved), suite-split sub-forks, per-phase pitfalls
- `.planning/research/v5.0/PITFALLS.md` — Pitfalls 1, 2, 11, 19 (partition, basetemp and walkers,
  `.gitignore` pin, executor behaviours)
- `.planning/research/v5.0/ARCHITECTURE.md` — suite-split section and do-not-touch list

### Pins this phase must not break
- `tests/test_aa4_suite_lint.py` — `test_pytest_configuration_is_unmodified_and_declares_no_addopts_change`
  (no `conftest.py`; `addopts == "--basetemp=.pytest-temp"`; `testpaths == ["tests"]`; no
  `tests/__init__.py`)
- `tests/test_demo1a_phase27_governance.py` — `test_pyproject_toml_is_byte_identical_to_its_v3_0_blob`
- `tests/aa4_suite_netblock.py` — the netblock plugin, reused as-is
- `tests/test_demo1a_reconciliation.py` — `.gitignore` is a pinned population path (blob `131669fb`)
- `scripts/claude_hooks/guard.py` — denies bare pytest, `--basetemp`, and a second concurrent pytest

### Baseline evidence
- `.planning/phases/32-demo-1-acceptance-certification/32-VERIFICATION.md` — § Full suite at the phase
  close: 9 failed, 4974 passed, 1 skipped in 6843.91s at `813fffd2a9`, with the nine failure node ids
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable assets
- `tests/aa4_suite_netblock.py` — loaded with `-p`; every shard command uses it unchanged.
- The nine known-failure node ids are listed in `32-VERIFICATION.md` and `32-RESEARCH.md` § Current
  known-failure set; DI-26-01/02, DI-28-SUITE-01 x4, DI-31-SUITE-01 x3.

### Established patterns
- Long pytest runs go to the background with output to a scratchpad file; the summary line is read from
  pytest itself, never from a piped exit code.
- Governance sweeps scan new test modules and scripts: network-import confinement, credential sweep,
  line-length carve-out pin, helper-import pins, Phase 15 raw-token discovery. Run the line-length test
  and `tests/test_demo0_*.py` after adding files; never route around a sweep.
- `.pytest-temp/` is the fixed basetemp (gitignored); leftover state there has broken whole-repo walkers
  before (Phase 31). Check it before bisecting a walker failure.

### Integration points
- New files: `tests/suite_shards.json`, a partition test module, an assignment script, a procedure
  document, the durations record, the dispatch template. No existing file is edited except additively
  where a governance pin requires a row for a new module.
</code_context>

<specifics>
## Specific Ideas

- The unsharded baseline will run close to the 2-hour ceiling (Phase 32: 1h54m, six minutes spare). D33-02
  governs a cut-off.
- Pre-register before the runs: unsharded expectation `9 failed, <4974 + Phase 33's new tests> passed,
  1 skipped`, the same nine ids.
- The partition test's negative control plants an unassigned and a doubly assigned file in an in-memory
  manifest, never in `tests/`.
</specifics>

<deferred>
## Deferred Ideas

- Making individual slow tests faster (the DEMO-0 sampling alone is ~56 min) — a separate lever, not
  this phase.
- A `-p` plugin hosting shard options — unvetted (research Fork 1 note); not needed under D33-11.
</deferred>

---

*Phase: 33-governed-suite-runtime-sharded-full-suite*
*Context gathered: 2026-10-04*
