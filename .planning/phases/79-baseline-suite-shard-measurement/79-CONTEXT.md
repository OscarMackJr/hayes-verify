# Phase 79: Baseline Suite & Shard Measurement - Context

**Gathered:** 2026-12-09
**Status:** Ready for planning

<domain>
## Phase Boundary

Before any v7.1 source or test edit, the governed six-shard suite runs once at a frozen commit, under
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`. The orchestrator runs it in the background; no executor runs
it. A committed pre-registration record lists the expected reds before the first shard starts. Per-shard seconds
are measured, and the procedure's Re-sharding rule applies to any shard at 3600 s or more (Q5; R72-E23). Requirements
CLBASE-01 and CLBASE-02; success criteria in ROADMAP.md § Phase 79.

Not in this phase:
- any source or test edit, apart from the measured seconds that `measure-record` writes to `tests/suite_shards.json`
  after the last pass;
- any disposition of a carried item, which is Phase 80;
- any fix, which is Phases 81 and 82.

A red outside the pre-registration is recorded as a baseline finding and held for the Phase 80 sitting.
</domain>

<decisions>
## Implementation Decisions

Every answer below was the Recommended option, asked by the orchestrator through its own `AskUserQuestion` in the
main session on 2026-12-09.

### Keep-awake (D79-01)
- The orchestrator runs a process-scoped background loop that calls `SetThreadExecutionState(0x80000003)` every 50 s
  for the whole run. It stops the loop afterwards, with TaskStop.
- No power setting is changed. The loop is disclosed in the run record (64.1-04 precedent).

### Stall handling (D79-02)
- Suppose a shard measures 3600 s or more, or a red is a timeout. The orchestrator first reads Kernel-Power events
  506 and 507 for that shard's window. This is a read-only `Get-WinEvent` call.
- If the window shows a stall: STOP, and ask the developer whether to re-run that shard or take the figure. The
  developer rules defect vs stall (R51-97).
- With no stall in the window, the Re-sharding rule applies as written: one automatic re-assignment, then one re-run
  of all six shards with `--pass-number 2`. A shard still at 3600 s or more after that re-run is a blocking developer
  stop (D40-14).

### Real-render store legs (D79-03)
- Before freezing, the orchestrator confirms that `C:/temp/v67-run/store` and `C:/temp/v70-render/` are present.
  Both were present on 2026-12-09.
- If any of the three store legs of `tests/test_demo5_real_render.py` is skipped or fails in the run: STOP and ask.
  This is a blocking stop, and OA-D7810 stays open until the developer rules.

### Plan shape (D79-04)
- **79-01**: the pre-registration record. Its commit is the frozen commit, and it is committed alone. It lists:
  - R66-C01..C12 from `.planning/v6.6-RULED-REDS.json`;
  - the two DEMO0-TIMEOUT ids, as `subprocess.TimeoutExpired` only;
  - the 72-10 CLASS findings carried forward (`72-COMPARE.md`).
- **79-02**: the orchestrator runs the six shards in the background, one at a time, under the procedure, with the
  keep-awake loop. Then `measure-record`. No commit lands while a shard runs.
- **79-03**: the node/CLASS record and the comparison with the 72-09/72-10 run (`72-WREG-CLASSIFY.py.txt`). The
  measured seconds go into `tests/suite_shards.json` through `measure-record --write-manifest`. Then the partition
  and six-measurement tests run. Baseline findings are listed for Phase 80.

### Claude's Discretion
- The record file names and paths under `.planning/phases/79-*/` and `.planning/suite-runtime/`.
- The exact form of the pre-registration record. It must be machine-checkable, so 79-03 can classify every red
  against it.
- Whether the 72 classifier is reused as is or copied into a 79 check (as a `.py.txt`, per the lint-gate memory).
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Binding rulings and requirements
- `.planning/v7.1-MILESTONE-START-RULINGS.md`: Q5 (baseline first, then once at the end), Q6 (done rule) and Q8
  (unattended; stop at gates).
- `.planning/REQUIREMENTS.md`: CLBASE-01 and CLBASE-02.
- `.planning/ROADMAP.md` § Phase 79: success criteria 1-4.
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`: preconditions, the six shards, the union check, the record and
  the Re-sharding rule.
- `.planning/v6.6-RULED-REDS.json`: R66-C01..C12.
- CLAUDE.md: interpreter binding (T-1-28) and the protected worktree (T-1-11).

### Precedent
- `.planning/phases/72-*/72-09-PLAN.md`, `72-09-SUMMARY.md`, `72-10-PLAN.md`, `72-10-SUMMARY.md`, `72-COMPARE.md`
  and `72-WREG-CLASSIFY.py.txt`: the last governed suite, and how it was classified.
- `.planning/suite-runtime/SUITE-SHARD-RUN-RECORD.md` and `SUITE-MEASURE-PHASE-55.json`: record formats.
- `.planning/research/v7.1/RESEARCH.md` § 2 (traps) and § 5 (Phase 79 grouping). Agent-written; not binding.
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `scripts/suite_shard_tools.py`: the `measure-record` subcommand, which writes the record and the manifest.
- `tests/suite_shards.json`: the six-shard manifest.
- `tests/test_suite_shard_partition.py`: `partition_problems`, `manifest_shape_problems` and `ceiling_problems`.
- `tests/test_suite_shard_six_measurement.py`.

### Facts measured at discussion time
- The partition helper returns `[]` at HEAD (research; reproduced in the v7.0 audit).
- The v6.7 store and the v7.0 render directory both exist.
- The full suite has not run since 72-09. Shard 3 measured 4242.12 s there.

### Integration Points
- Memory traps that apply:
  - concurrent pytest runs delete each other's `tmp_path`, and the guard denies them;
  - no `--basetemp` inside the repo;
  - a piped pytest exit code is the pipe's, not pytest's;
  - the executor watchdog kills a long foreground pytest.
</code_context>

<specifics>
## Specific Ideas

- The frozen commit is the 79-01 pre-registration commit. `git diff --quiet 45ea4b20c0 <frozen> -- src tests scripts`
  must exit 0.
</specifics>

<deferred>
## Deferred Ideas

- Whether closing on measurement alone satisfies R72-E23 when every shard is under 3600 s. This is asked at the Phase
  80 sitting (CLBASE-02).
</deferred>

---

*Phase: 79-baseline-suite-shard-measurement*
*Context gathered: 2026-12-09*
