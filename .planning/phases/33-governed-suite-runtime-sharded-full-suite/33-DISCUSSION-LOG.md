# Phase 33: Governed Suite Runtime (Sharded Full Suite) - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in 33-CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-10-04
**Phase:** 33-governed-suite-runtime-sharded-full-suite
**Areas discussed:** Measurement runs, Shard count & headroom, Assignment & manifest, Running & placement

Every question was asked through the orchestrator's own AskUserQuestion in the main session; no
subagent sat between a question and its answer. "(Recommended)" marks the orchestrator's
recommendation as offered. Area selection (multi-select): "Measurement runs, Shard count & headroom,
Assignment & manifest, Running & placement".

---

## Measurement runs

| Question | Options offered | Selected (verbatim) |
|---|---|---|
| How should the unsharded baseline and the per-file timings be measured? | One run, both jobs (Recommended); Two separate runs; Reuse Phase 32's run | "One run, both jobs (Recommended)" |
| If the unsharded run is cut off at the 2-hour tool limit before finishing, what then? | You run it (Recommended); Split for timing only; Stop and ask | "You run it (Recommended)" |
| When the sharded run is compared with the baseline (SUITE-03), what counts as 'the same'? | Exact node-id match (Recommended); Counts + failure ids | "Exact node-id match (Recommended)" |
| Both runs must happen at the same commit. Which? | After the manifest lands (Recommended); Before any change | "After the manifest lands (Recommended)" |
| OK to measure the baseline at a commit with a provisional manifest, then rebalance the manifest from the timings before the sharded run? | Yes, that sequence (Recommended); Re-run baseline after | "Yes, that sequence (Recommended)" |

**Notes:** the orchestrator raised the follow-up question because "one run, both jobs" and "after the
manifest lands" conflict: the timings are needed to build the final manifest.

## Shard count & headroom

| Question | Options offered | Selected (verbatim) |
|---|---|---|
| How many shards? | 3 shards (Recommended); 2 shards; 4 shards | "3 shards (Recommended)" |
| What is the per-shard ceiling that counts as 'measured headroom' (SUITE-01)? | 60 minutes (Recommended); 90 minutes; No fixed ceiling | "60 minutes (Recommended)" |

## Assignment & manifest

| Question | Options offered | Selected (verbatim) |
|---|---|---|
| How should test files be assigned to the 3 shards after the timings are measured? | Script once, commit result (Recommended); Hand assignment | "Script once, commit result (Recommended)" |
| Where should the manifest live, in what format? | tests/ JSON (Recommended); .planning/ JSON | "tests/ JSON (Recommended)" |
| When a later phase adds a new test file, what happens? | Partition test fails (Recommended); Default to last shard | "Partition test fails (Recommended)" |
| Should the measured per-file times be committed? | Yes, as a record (Recommended); No | "Yes, as a record (Recommended)" |

## Running & placement

| Question | Options offered | Selected (verbatim) |
|---|---|---|
| How are the shards run at each phase close? | Documented commands (Recommended); Print-only helper | "Documented commands (Recommended)" |
| Where should the whole-repo walker tests and the nine known failures go? | Wherever balance puts them (Recommended); Pin walkers to shard 1 | "Wherever balance puts them (Recommended)" |
| Between shards, what is checked? | Process + tree check (Recommended); Process check only | "Process + tree check (Recommended)" |
| Should Phase 33 also write a reusable executor dispatch template, as the pitfalls research suggests? | Yes (Recommended); No | "Yes (Recommended)" |

## Claude's Discretion
- The provisional manifest's hand split; exact file and function names; how the node-id comparison is
  computed, without any pytest configuration change.

## Deferred Ideas
- Speeding up individual slow tests; a `-p` plugin hosting shard options.

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-04; not relayed through any subagent.
