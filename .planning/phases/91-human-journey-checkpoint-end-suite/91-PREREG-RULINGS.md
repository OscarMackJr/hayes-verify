# Phase 91 pre-registration ruling

The orchestrator asked this question on 2026-12-18, in the main session, through its own AskUserQuestion call
(multiSelect false), before dispatching the 91-05 executor. No subagent asked, relayed or answered it. The question
and the option labels and descriptions below are copied verbatim as asked. The selection is copied verbatim as the
tool returned it. It rules only the measure-record route after the last pass of the Phase 91 end suite.

## R91-P01 -- measure-record route (header "Manifest")

**Question as asked:** R91-P01 (measure-record route, 91-05 Task 1): after the last pass of the Phase 91 end suite, how should the shard manifest be recorded? `suite_shard_tools.py measure-record` refuses on its union check whenever the registered reds fail, as measured in v7.1 and v7.2. The precedent is R86-P2-Q2A ("A1: measured manifest (Recommended)", 86-QR2A-RULING.md bfff04dd66). It ruled this for v7.2 only, so it is cited here and not presumed to carry. D91-12 stands under both options: pass 1 records shard 6's real seconds in the run record. (I lean towards the first option: it is proven, needs no extra commit or confirmation run, and the real shard-6 figure is already kept in the run record. Neither option is marked recommended, because the planner did not presume the answer.)

**Options offered, in order:**
- "Same route as R86-P2-Q2A" -- "Proven in v7.2. With a D86-05 pass 2, measure-record is not called; the manifest is written from the pass-2 seconds by suite_shard_tools measured_manifest, the FROZEN1 estimates file is restored, the two are committed together and alone after the last pass (C91-M) and confirmed. With no pass 2, the manifest and the estimates file are not touched. Cost: with no pass 2 the manifest keeps shard 6's recorded 1747.43 s; the real pass-1 figure lives only in the run record."
- "Also write the pass-1 seconds when there is no pass 2" -- "The manifest then carries shard 6's real seconds. With no pass 2, after the last pass the manifest is written from the pass-1 counted outputs by measured_manifest and committed alone (C91-M), then confirmed by the partition, six-tools and six-measurement test files; with a pass 2, the first option's branch applies. Cost: one more commit and confirmation run after the suite; it changes tests/suite_shards.json, which every later freeze pins."

**Selection (verbatim):** "Same route as R86-P2-Q2A"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
