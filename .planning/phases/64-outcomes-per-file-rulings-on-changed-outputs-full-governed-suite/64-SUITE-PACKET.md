# Phase 64 -- suite packet (D64-09 manifest numbers; B1/B2 full-run basis)

Agent-written by the orchestrator in plan 64-08 Task 1. It records measurements and offers options; it rules on
nothing. Rulings are recorded only in `64-SUITE-RULINGS.md`, from the orchestrator's own AskUserQuestion. An option
marked "(Recommended)" is an agent recommendation with its basis stated; selecting it is the developer's act.

## Measured at HEAD

HEAD `57be9da609`. `./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock` printed `9387 tests collected in 9.80s` (exit 0); the collected ids are partitioned by the manifest's file lists; floors are the partition test's own `ast_floor` over the HEAD tree. UNASSIGNED 0. HEAD manifest 16280 B sha256 `f814d39cc357f15129e29ff2c36b057bc77d7285d0f294af06b00b7bbc8f1c8b`.

| Shard | Recorded `collected` | Collected now | AST floor | Delta |
|---|---|---|---|---|
| shard-1 | 46 | 57 | 19 | +11 |
| shard-2 | 1493 | 1534 | 786 | +41 |
| shard-3 | 1151 | 1622 | 1096 | +471 |
| shard-4 | 1497 | 1498 | 897 | +1 |
| shard-5 | 1305 | 1305 | 806 | +0 |
| shard-6 | 1735 | 3371 | 1748 | +1636 |
| sum | 7227 (`unsharded_collected`) | 9387 | | +2160 |

No change (the Stop state) reads: shape []; counts ["shard-6 records 1735 below floor 1748"]; ceiling []; partition []; partition tests red: test_the_recorded_collected_counts_sum_and_clear_the_ast_floor. That red is the carried F2 node.

Facts for every option:

- `seconds` is not re-measured by any option. The last whole-suite measure (`.planning/suite-runtime/SUITE-MEASURE-PHASE-55.json`, 2026-11-18) put shard-6 at 4121.48 s, over the 3600 s ceiling; the manifest's recorded seconds are older and all under it.
- Files lists are unchanged by every option (membership is complete: research § F2).
- Consequences are measured with the partition test's own functions (`manifest_shape_problems`, `count_problems`, `ceiling_problems`, `partition_problems`) over each candidate's bytes. Separately, each candidate was committed in a scratch clone at HEAD and the nine test files that read the manifest were run there; the clone lacks the 13 untracked Wave 2D test files the manifest lists, so its own HEAD state is the comparison (`8 failed, 204 passed` at HEAD; the per-option delta is what is quoted). Off-tree measure, named as such.
- A finding against research § F2: option 1 (`Minimal`) does not clear F2. With only shard-6 and the sum moved, the six counts sum to 8863, not 9387, so the counts test stays red.

## S2 -- tests/suite_shards.json numbers

- Header: S2 numbers
- Question: Phase 64, D64-09 (F2): tests/suite_shards.json records stale counts (unsharded_collected 7227; collect-only at HEAD 57be9da609 now 9387; shard-6 records 1735 below its AST floor 1748, the carried F2 red). Which manifest numbers go in before the full run? Exact bytes, diffs and measured consequences are in 64-SUITE-PACKET.md section S2. No option re-measures seconds (Phase 55 measured shard-6 at 4121 s, over the 3600 s ceiling).
- Option 1 label: Minimal: shard-6 and the sum
- Option 1 description: Manifest becomes 16280 B sha256 cc7296357b0968aa; files unchanged; other manifest readers (clone delta vs HEAD): none; shape []; counts ["shard counts sum to 8863, not 9387"]; ceiling []; partition []; partition tests red: test_the_recorded_collected_counts_sum_and_clear_the_ast_floor
- Option 1 items: shards[5].collected 1735 -> 3371; unsharded_collected 7227 -> 9387
- Option 2 label: Numbers only, all six (Recommended)
- Option 2 description: Manifest becomes 16280 B sha256 193eb02e0c8fd69c; files unchanged; other manifest readers (clone delta vs HEAD): none; shape []; counts []; ceiling []; partition []; partition tests red: none
- Option 2 items: shards[0].collected 46 -> 57; shards[1].collected 1493 -> 1534; shards[2].collected 1151 -> 1622; shards[3].collected 1497 -> 1498; shards[5].collected 1735 -> 3371; unsharded_collected 7227 -> 9387
- Option 3 label: Unmeasured form
- Option 3 description: Manifest becomes 16265 B sha256 6561881b15645e17; files unchanged; other manifest readers (clone delta vs HEAD): newly red tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them; shape []; counts []; ceiling []; partition []; partition tests red: none
- Option 3 items: measured true -> false; unsharded_collected 7227 -> null; shards[0].collected 46 -> null; shards[1].collected 1493 -> null; shards[2].collected 1151 -> null; shards[3].collected 1497 -> null; shards[4].collected 1305 -> null; shards[5].collected 1735 -> null; shards[0].seconds 2992.53 -> null; shards[1].seconds 3296.49 -> null; shards[2].seconds 3074.73 -> null; shards[3].seconds 3586.83 -> null; shards[4].seconds 3241.42 -> null; shards[5].seconds 2923.06 -> null
- Option 4 label: Stop
- Option 4 description: No manifest change; the phase pauses before the full run.

Recommendation basis (agent, not a ruling): option 2 is the only measured form that clears F2 with no partition red and no other reader turning red; it follows the Phase 33 "S" precedent (numbers only). Its caveat is the stale `seconds` (fact above).

### Option 1 -- Minimal: shard-6 and the sum: 16280 B sha256 `cc7296357b0968aa4516bd603f926b4b7b7852f150cd0fdf52cbbd93e8b3ffce`

```diff
--- a/tests/suite_shards.json
+++ b/tests/suite_shards.json
@@ -1,7 +1,7 @@
 {
   "manifest_version": 1,
   "measured": true,
-  "unsharded_collected": 7227,
+  "unsharded_collected": 9387,
   "shards": [
     {
       "name": "shard-1",
@@ -344,7 +344,7 @@
         "tests/test_v6_closing_gate.py",
         "tests/test_v6_closing_packet.py"
       ],
-      "collected": 1735,
+      "collected": 3371,
       "seconds": 2923.06
     }
   ]
```

### Option 2 -- Numbers only, all six: 16280 B sha256 `193eb02e0c8fd69cde1bb3d4bd94df20a1d1380091f51c89a0da87b4cfdfaf29`

```diff
--- a/tests/suite_shards.json
+++ b/tests/suite_shards.json
@@ -1,14 +1,14 @@
 {
   "manifest_version": 1,
   "measured": true,
-  "unsharded_collected": 7227,
+  "unsharded_collected": 9387,
   "shards": [
     {
       "name": "shard-1",
       "files": [
         "tests/test_demo0_summary_mutation_kills.py"
       ],
-      "collected": 46,
+      "collected": 57,
       "seconds": 2992.53
     },
     {
@@ -62,7 +62,7 @@
         "tests/test_test_quality_ctrl026_ctrl032_ctrl060.py",
         "tests/test_test_quality_family.py"
       ],
-      "collected": 1493,
+      "collected": 1534,
       "seconds": 3296.49
     },
     {
@@ -130,7 +130,7 @@
         "tests/test_v62_closing_gate.py",
         "tests/test_v62_closing_packet.py"
       ],
-      "collected": 1151,
+      "collected": 1622,
       "seconds": 3074.73
     },
     {
@@ -186,7 +186,7 @@
         "tests/test_governance_gate_mutation_kills.py",
         "tests/test_stream_mutation_proof.py"
       ],
-      "collected": 1497,
+      "collected": 1498,
       "seconds": 3586.83
     },
     {
@@ -344,7 +344,7 @@
         "tests/test_v6_closing_gate.py",
         "tests/test_v6_closing_packet.py"
       ],
-      "collected": 1735,
+      "collected": 3371,
       "seconds": 2923.06
     }
   ]
```

### Option 3 -- Unmeasured form: 16265 B sha256 `6561881b15645e17d9dfb460aab96c0ab85647a82bb44436f788a620e3c70aed`

```diff
--- a/tests/suite_shards.json
+++ b/tests/suite_shards.json
@@ -1,15 +1,15 @@
 {
   "manifest_version": 1,
-  "measured": true,
-  "unsharded_collected": 7227,
+  "measured": false,
+  "unsharded_collected": null,
   "shards": [
     {
       "name": "shard-1",
       "files": [
         "tests/test_demo0_summary_mutation_kills.py"
       ],
-      "collected": 46,
-      "seconds": 2992.53
+      "collected": null,
+      "seconds": null
     },
     {
       "name": "shard-2",
@@ -62,8 +62,8 @@
         "tests/test_test_quality_ctrl026_ctrl032_ctrl060.py",
         "tests/test_test_quality_family.py"
       ],
-      "collected": 1493,
-      "seconds": 3296.49
+      "collected": null,
+      "seconds": null
     },
     {
       "name": "shard-3",
@@ -130,8 +130,8 @@
         "tests/test_v62_closing_gate.py",
         "tests/test_v62_closing_packet.py"
       ],
-      "collected": 1151,
-      "seconds": 3074.73
+      "collected": null,
+      "seconds": null
     },
     {
       "name": "shard-4",
@@ -186,8 +186,8 @@
         "tests/test_governance_gate_mutation_kills.py",
         "tests/test_stream_mutation_proof.py"
       ],
-      "collected": 1497,
-      "seconds": 3586.83
+      "collected": null,
+      "seconds": null
     },
     {
       "name": "shard-5",
@@ -243,8 +243,8 @@
         "tests/test_stream_git_object_provider.py",
         "tests/test_stream_identity_authority.py"
       ],
-      "collected": 1305,
-      "seconds": 3241.42
+      "collected": null,
+      "seconds": null
     },
     {
       "name": "shard-6",
@@ -344,8 +344,8 @@
         "tests/test_v6_closing_gate.py",
         "tests/test_v6_closing_packet.py"
       ],
-      "collected": 1735,
-      "seconds": 2923.06
+      "collected": null,
+      "seconds": null
     }
   ]
 }
```

## B1 -- full-run comparison basis

- Header: B1 basis
- Question: Phase 64, full-run comparison basis (64-RESEARCH.md, Comparison basis for the full run): the WGOV-01 baseline (62-WREG-BASELINE-RUN.txt runs A/B/C at 09c6665017) covers 98 of the suite's test files; for about two-thirds of the nodes there is no node-level before. How should the 64-09 classifier judge each node of the full run?
- Option 1 label: Baselined + no-baseline split (Recommended)
- Option 1 description: BASELINED nodes (files in runs A/B/C) are compared with A/B/C and any changed outcome is a finding; NO_BASELINE-PASS nodes are info only; NO_BASELINE-RED nodes are reported with their Phase 55 status (in its 9 failed ids, not failed at v6.2, or file absent at v6.2) and handled per B2.
- Option 2 label: Baselined files only
- Option 2 description: Only nodes in the baselined files are judged against A/B/C; every other node's outcome is listed in the run record without a comparison or a question.
- Option 3 label: Stop
- Option 3 description: No full run; the phase pauses before 64-09.

Recommendation basis (agent, not a ruling): research's recommendation; it is the only option under which a red with no baseline is still seen and classified.

## B2 -- NO_BASELINE reds

- Header: B2 no-base
- Question: Phase 64, D64-14: how are NO_BASELINE reds (red in the full run, with no node-level baseline) handled?
- Option 1 label: Ask per test, grouped by file (Recommended)
- Option 1 description: Each such red is put to you through AskUserQuestion in the Accept/Carry pair form (R64-07), grouped by file, before the phase closes.
- Option 2 label: List in the record, no ask
- Option 2 description: They are listed in 64-WREG-RESULT.md with their Phase 55 status and carried; no question is asked.
- Option 3 label: Stop
- Option 3 description: No full run; the phase pauses before 64-09.

Recommendation basis (agent, not a ruling): D64-14 already rules per-test asks grouped by file for full-run reds.
