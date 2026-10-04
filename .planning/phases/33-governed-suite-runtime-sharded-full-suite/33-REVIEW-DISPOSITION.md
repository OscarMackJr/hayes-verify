# Phase 33 code review — orchestrator disposition

Review: `33-REVIEW.md` (gsd-code-reviewer, standard depth, scoped explicitly to
`scripts/suite_shard_tools.py`, `tests/test_suite_shard_partition.py`, `tests/suite_shards.json`).
Result: 0 Critical, 6 Warning (CR-33-01..06), 2 Info (IN-01, IN-02).

Standing ruling (2026-09-17, extended to Phase 33 on 2026-10-04): Criticals are gap-closed before the
phase closes; Warnings and Info may be carried as disclosed debt. No Critical was raised. Each Warning
was checked against the evidence this phase actually produced before it was carried.

| Finding | Orchestrator reproduction | Bearing on Phase 33's evidence | Disposition |
|---------|---------------------------|--------------------------------|-------------|
| CR-33-01 `NORECURSE_PATTERNS` omits `node_modules` | not run (read) | none: no `node_modules` under `tests/`; 179 files on disk = 179 assigned = 4995 collected | carried |
| CR-33-02 `compare` accepts any shard count; not tied to manifest lists | reproduced: `compare(base, [base])` returns `[]` | none: shard membership proven by `collect-check` against the manifest (`PROBLEMS 0`, 1985/1443/1567), shard commands pasted the manifest lists literally, and an independent comparison script agreed (4985/9/1 equal, no duplicates) | carried |
| CR-33-03 `collect-check` passes empty input; import errors drop out | reproduced: `collection_partition_problems([], [[], []])` returns `[]` | none: zero collection errors in all four collection outputs (the only `error`/`interrupted` matches are test names); each footer count equals its node-id line count; whole 4995 equals the pre-registration | carried |
| CR-33-04 `file_seconds_from_xml` duplicate stems / empty junit / bad `time` | not run (read) | none: the reviewer found no repeated file stems in the manifest; the baseline junit mapped all 179 files and the predicted loads match the measured shard seconds to within 4.5% | carried |
| CR-33-05 `_split_id` takes the last `]`, can absorb a bracketed message | reproduced | none: 0 bracketed `FAILED`/`SKIPPED` ids in the baseline and all three shard outputs; the independent comparison (a different split rule) agreed | carried |
| CR-33-06 tests pass if the manifest reverts to `measured: false` | not run (read) | phase close checks `measured is True` (T-33-04 command, EXIT=0, in the run record) | carried |
| IN-01 xfail/xpass sets and `deselected` not compared | — | 0 xfail, 0 xpass, no deselection in any run | carried |
| IN-02 parser anchors on the first `short test summary info` | — | every run had one summary section; independent comparison agreed | carried |

**Carried debt for the next re-sharding (when a shard passes 60 minutes, D33-06):** harden `compare` to
require the manifest's shard count and tie each shard run to its manifest file list (CR-33-02); make
`collect-check` refuse empty input and collection errors and check the footer (CR-33-03); fix
`_split_id` and add planted controls for it (CR-33-05); add `node_modules` (CR-33-01); refuse
duplicate stems, empty junit and a bad `time` (CR-33-04); require the committed manifest to be
measured (CR-33-06). Until then, any reuse of `compare` or `collect-check` should repeat this phase's
independent cross-checks.
