---
phase: 40-six-shard-governed-suite
plan: 07
subsystem: suite-runtime measurement
tags: [six-shard, measurement, union-check, route, D40-13, D40-14, SHARD-03]
requires: ["40-06", "R40 c9efeddc2761a241fb669a3c3b95a364d1ff3bcb", "40-RULINGS-PASS1-ACCEPT.md at 54ea270226"]
provides: [measured pass 1 outputs at C:/temp/standars/hayes-verify-run40-outputs/pass-1]
affects: [40-08 (measure-record refuses on the fourth attempt as written; see "What blocks 40-08"); 40-08 runs on the fifth attempt (plan 40-09)]
key-files:
  created:
    - .planning/phases/40-six-shard-governed-suite/40-RULINGS-PASS1-ACCEPT.md
  modified: []
decisions:
  - "Pass 1 at F 6b75962fe6 is the measured pass, by the developer's selection \"Accept as measured pass (Recommended)\" (40-RULINGS-PASS1-ACCEPT.md, 54ea270226)"
  - "The acceptance criterion `union-check.txt` ends `PROBLEMS 0` with 11 failed is NOT met (PROBLEMS 1, 13 failed); superseded for this pass by that selection, for the two test_demo0_summary ids only"
  - "Three earlier pass-1 attempts are void and are not measured passes"
  - "The fifth pass-1 attempt (plan 40-09) at F 0ea7d9c5b2 is the measured pass: union PROBLEMS 0 with the thirteen expected failed ids, route EXIT 3, every registered prediction met; by Q6 \"Approve\" of 40-RULINGS-EXPECTED-IDS.md"
metrics:
  completed: 2026-10-17 (fifth attempt; the fourth attempt 2026-10-16)
  tasks: 2
  files: 1
---

# Phase 40 Plan 07: The six-shard governed run Summary

Pass 1 ran all six shards serially at frozen commit F `6b75962fe6`, each under 3600 s (slowest
3458.57 s). The route command printed `EXIT 3`, so no second pass applies. Union-check reports
`PROBLEMS 1`: 13 failed instead of 11. The two extra are
`tests/test_demo0_summary.py` provenance ids, which read the sibling EMS checkout's live HEAD.
The developer accepted the pass as measured with that disclosed. Plan 40-08 cannot run on it as
written (see the last section).

This SUMMARY was written by hand by the orchestrator. No `state.*` helper was used.

## The measured pass (fourth attempt)

- F `6b75962fe6d59a9bb4b34ca8ba8e6df8e940830f`, N0 266.
- Run order `shard-6,shard-3,shard-1,shard-5,shard-2,shard-4` (registered).
- Run gate, printed line:
  `MISSING [] [] MANIFEST ['shard-1', 'shard-2', 'shard-3', 'shard-4', 'shard-5', 'shard-6'] False (True, True, True)`
- Collect-only: whole 7225; shards 46 1491 1151 1497 1305 1735; collect-check `PROBLEMS 0`; Task 1
  verify exit 0.
- Conditions: mains power; a keep-awake process (`SetThreadExecutionState(ES_CONTINUOUS |
  ES_SYSTEM_REQUIRED)`) ran from before the gate until the pass ended, by the developer's selection
  "Keep-awake process (Recommended)"; the EMS session ems-71 held commits in the EMS checkout for
  the pass, and was released at 07:58 on 2026-10-16.
- Between shard-2 (ended 00:25) and shard-4 (started 07:07) the run waited for the developer's
  answer to the "Shard-2" question; no test ran in that time and the tree did not move.

### Summary lines, verbatim, in run order

| Shard | Summary line | Check |
|-------|--------------|-------|
| shard-6 | `2 failed, 1732 passed, 1 skipped in 3458.57s (0:57:38)` | expected ids only |
| shard-3 | `6 failed, 1145 passed in 3293.75s (0:54:53)` | expected ids only |
| shard-1 | `46 passed in 2929.38s (0:48:49)` | OK |
| shard-5 | `1 failed, 1304 passed in 2995.95s (0:49:55)` | expected ids only |
| shard-2 | `2 failed, 1489 passed in 2921.04s (0:48:41)` | **2 unexpected** |
| shard-4 | `2 failed, 1495 passed in 2991.00s (0:49:51)` | expected ids only |

Shard-2's two unexpected ids, both asserting `['ems_commit', ..., 'EXTERNAL_REPOSITORIES_MODIFIED'] == []`:
- `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
- `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`

### The nineteen SHA256 lines, verbatim

```
SHA256 collect-whole.txt 1adae2985ca4c3ebf5b66739050364e7d27ab08771f1cd0725ed5507547f711a
SHA256 collect-shard-1.txt b054875e50b05400c44a609cfe7156f9160ae90d986c2403165fd7b164775271
SHA256 collect-shard-2.txt 77a97c0ff40b9ed0d37e0f2d9f593a2b302c1be9b7c8d37130f2bec6784996b6
SHA256 collect-shard-3.txt 6aac4763720d386c77e4612e47cd771b76941124bf10234e536f452d0b493e70
SHA256 collect-shard-4.txt d8ec54c8164af2c6ba2efca0225a9e13030d0ab57d1258ff037f0eedd19f5647
SHA256 collect-shard-5.txt 900c43a3f3368f7a5884d6ac5c786309dd7856ff3dc6a78ec1efa03f90ae4e39
SHA256 collect-shard-6.txt 0cd44d3c59d02a90e0fefacc766253ae33c885ca0492e19c63d17490d574f611
SHA256 shard-6.txt 55cb6a7410e9fb33a5026c07614ab5e43a994b1f10a29d71dbaa09e34ecb498a
SHA256 shard-6.xml 76446bbb8dbb444e502d56f850441901543dcdc28bb3d6d72103059bb9356cee
SHA256 shard-3.txt e00726ff60aa026ade6cf864c086cc4df791dc3de81ffa45ff7b6527442c088e
SHA256 shard-3.xml f3614d59baa87d96bddc0955132904465523a4afaaed06647605c564c6fc558e
SHA256 shard-1.txt 459a30d2607c5949eaa9e73e0306a9592e29cabd31842d7576458e460fd07013
SHA256 shard-1.xml 80e4c72f0f3cba26a7ed13108af7b64e2b2eb1becf134c7dc59be18715cb2804
SHA256 shard-5.txt a4232a919782f8ca4a425cb2489ba535892effec2bc492ba29b82e0ca066a5e9
SHA256 shard-5.xml 2779187a7bf5f5db029df1f8ddd1e1f005cb49c73460103e8e7059728de56403
SHA256 shard-2.txt c38a12ecb7e9e545bbbacabe9ebd4a3170a9ffbec7c1a9949bab628f458ef9be
SHA256 shard-2.xml ed94fb07868b043061b00729953b0adfde1ac688a649d2656baadc5ff30d3c08
SHA256 shard-4.txt a151705f9052d9f8d11e9dbbd66a2d90ff63e39d3698e3fbc8b175ce1a3d4889
SHA256 shard-4.xml 1b1ae378206477429eb8beebfcbbb78145f6186352df2f4f0f050d637a4e5846
```

### Union check, route and verify

- `union-check.txt`:
  ```
  failed set differs: unexpected ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value'] absent []
  whole 7225 runs [46, 1491, 1151, 1497, 1305, 1735] failed 13
  PROBLEMS 1
  ```
- Route command `pass-1`, printed line and exit line:
  ```
  PASS pass-1 OVER [] M2 True D4 Every case TYPED False SINGLE False SECOND_PASS False EXIT 3
  EXIT=3
  ```
- Task 2 verify, first half: `7225 1 [2929.38, 2921.04, 3293.75, 2991.0, 2995.95, 3458.57]`, exit 1.
  Second half: `(19, [], [], 0)`, exit 0.
- After the sixth shard: HEAD F, porcelain 266, `git diff --quiet HEAD --` exit 0 for `STATE.md`
  and `40-CHECKPOINT-SHARD-EDITS.md`. Every pre-flight read HEAD F, porcelain 266, no test process.

### Route taken

All six under 3600 s, one pass (exit 3). The union-check stop was put to the developer; selection
(verbatim): "Accept as measured pass (Recommended)". Acceptance criteria not met, and disclosed:
`union-check.txt` ends `PROBLEMS 1` with 13 failed (criterion: `PROBLEMS 0`, 11); Task 2's verify
first half exits 1.

## Void attempts (not measured passes; outputs kept byte-identical)

| Attempt | F | Outcome | Outputs | Record |
|---------|---|---------|---------|--------|
| 1 | `b6ee76ff92` | shard-6 `29 failed, 1699 passed, 1 skipped, 6 errors in 2357.21s`, shell stopped under memory pressure; `summarize` raised on byte `0xa7` | `pass-1-void-memory` | `40-RULINGS-PASS1-VOID.md` (6f85b24298), 1cef38d147 |
| 2 | `ee20fb61f9` | shard-6 `2 failed, 1732 passed, 1 skipped in 3189.89s`; shard-3 `175 failed, 955 passed, 21 errors in 1185.69s` (commit-charge exhaustion); stopped, rebooted | `pass-1-void-commit-charge` | 81243411b5, f9781cf820, 9ec381cbf8 |
| 3 | `9ec381cbf8` | all six ran; machine suspended during shards 1, 4 and 6; union `PROBLEMS 1`, 14 failed; route `OVER ['shard-1', 'shard-4', 'shard-6'] ... EXIT 0` not acted on | `pass-1-void-suspend` | `40-RULINGS-PASS1-VOID-3.md` (6af8f8a908, addendum 6b75962fe6) |

Each rename was checked by sha256 before and after (`void-before.sha`/`void-after.sha`,
`void2-after-rename.sha`, `void3-before.sha`/`void3-after.sha` beside the directories). For
attempt 2 no before-hash was taken (a PowerShell alias shadowed the hashing function); every
`SHA256` line in its `notes.txt` re-matched after the rename.

## Deviations

1. **Shell.** Git Bash crashed at start-up (exit 5, `add_item`) throughout, so every command ran
   through PowerShell. pytest was launched as `cmd /c ".venv\Scripts\python.exe -m pytest ... > file 2>&1"`
   for byte-exact output; a scratch `preflight.ps1` stood in for the bash pre-flight.
2. **Collect-only.** The six per-shard collect-only runs ran one after another in one foreground
   call.
3. **Union-check invocation.** The first call passed one `--run` with six paths and exited 2 on
   argparse usage. It was re-run with six `--run` arguments, as the plan says; the kept
   `union-check.txt` is from the re-run.
4. **Acceptance criterion** `PROBLEMS 0` with 11 failed: not met, superseded by the developer's
   selection (above).

## What blocks 40-08 (orchestrator's finding; not ruled)

- `measure-record` calls `union_problems` and raises `RunOutputError` on any problem
  (`scripts/suite_shard_tools.py:693-695`), so on this pass it prints `REFUSED`.
- 40-08's `must_haves` say it runs only after `PROBLEMS 0`; its verify and
  `test_the_failed_ids_are_exactly_the_eleven` expect exactly the eleven `EXPECTED_FAILED_IDS`.
- The Q3 option text said "go on to 40-08". It did not say that 40-08 refuses on this pass as
  written, and the orchestrator found this only after the selection. How 40-08 proceeds is put to
  the developer; nothing is changed until then.

## Cause of the two extra failures (orchestrator's reading, not confirmed)

The two tests compare the committed DEMO-0 summary with a fresh reading of
`C:\temp\standars\ems` (`demo0_summary.measure_repository_identities`). The EMS session committed
there on 2026-10-15, before F. Holding EMS commits during the pass did not help, which fits a HEAD
that had already moved. The guard denies commands touching the EMS checkout, so its HEAD was not
read from here.

## Carried review items

Not addressed in this plan, carried as before: CR40R4-08..17, CR40R5-03, CR40R5-04,
CR40R5-06..10, CR40R7-02..04.

## Self-Check

- Outputs: `C:/temp/standars/hayes-verify-run40-outputs/pass-1` holds `collect-whole.txt`,
  `collect-shard-{1..6}.txt`, `collect-check.txt`, `shard-{1..6}.txt`, `shard-{1..6}.xml`,
  `union-check.txt`, `run-commit.txt`, `notes.txt`; the 19-line hash assertion exits 0.
- Commit 54ea270226 exists and adds only `40-RULINGS-PASS1-ACCEPT.md`.

## The fifth attempt (plan 40-09)

Written by hand by the orchestrator after the sixth shard, under 40-09 Task 5 steps 8-9. This is
the measured pass for 40-08. Everything above this section describes the fourth attempt and is
left as written.

- F `0ea7d9c5b20864fd8ddee73b753c400d2562c287`, N0 266. Every pre-flight (seven collect-only runs,
  the collect-check and six shards) read HEAD F, porcelain 266 and no test process.
- Run order `shard-6,shard-3,shard-1,shard-5,shard-2,shard-4` (registered).
- Run gate, printed line:
  `MISSING [] [] MANIFEST ['shard-1', 'shard-2', 'shard-3', 'shard-4', 'shard-5', 'shard-6'] False (True, True, True)`
- Collect-only: whole 7227; shards 46 1493 1151 1497 1305 1735; collect-check `PROBLEMS 0`.
- Conditions (`40-RULINGS-PASS1-FIFTH.md`): the keep-awake process, by the selection "Keep-awake
  process"; the EMS checkout detached at 62a8955 with its stash not popped, by the selection
  "Launch with EMS as is" (the earlier "Restored and held" did not hold); ems-71 held commits and
  was told when the pass ended. The "Over 3600 s" selection was "Stop for my ruling"; it did not
  come into play.
- DEMO-0 pre-check, before the rename: `2 failed, 42 passed in 1552.63s (0:25:52)`; the pre-check
  assertion printed 2 and the two ids, `[]` errors, exit 0.
- The fourth attempt was moved aside by the rename command of 40-09 Task 5 step 7, allowed by the
  selection Q5 "Rename pass-1 aside" of `40-RULINGS-EXPECTED-IDS.md`, to
  `C:/temp/standars/hayes-verify-run40-outputs/pass-1-fourth-ems-drift`, with
  `C:/temp/standars/hayes-verify-run40-outputs/fourth-before.sha` and
  `C:/temp/standars/hayes-verify-run40-outputs/fourth-after.sha` byte-equal (23 files). It is not
  void.
- The selection Q6 of `40-RULINGS-EXPECTED-IDS.md`, verbatim: "Approve".

### Summary lines, verbatim, in run order

| Shard | Summary line | Check |
|-------|--------------|-------|
| shard-6 | `2 failed, 1732 passed, 1 skipped in 2923.06s (0:48:43)` | expected ids only |
| shard-3 | `6 failed, 1145 passed in 3074.73s (0:51:14)` | expected ids only |
| shard-1 | `46 passed in 2992.53s (0:49:52)` | OK |
| shard-5 | `1 failed, 1304 passed in 3241.42s (0:54:01)` | expected ids only |
| shard-2 | `2 failed, 1491 passed in 3296.49s (0:54:56)` | expected ids only |
| shard-4 | `2 failed, 1495 passed in 3586.83s (0:59:46)` | expected ids only |

Shard-2's two failures are the two DEMO-0 provenance ids, now in `EXPECTED_FAILED_IDS`. Slowest
shard: shard-4, 3586.83 s, 13.17 s under the ceiling.

### The nineteen SHA256 lines, verbatim

```
SHA256 collect-whole.txt 67ffcf4260013d57ad1a54bf05e634054dacd3a7c868f2fd95da88499cff2d2b
SHA256 collect-shard-1.txt 3221769bcc06ef6eda17c8ac9b032546adfc7b1d2b38a12487062ffab30ffff3
SHA256 collect-shard-2.txt f4ee32e1d7bef5a73fbbf657f8cafd1344d6db9c6ab15cbed5e29d9ebb22d33f
SHA256 collect-shard-3.txt 0252601b3c7c0293f88e480e07ec5d4a5112dd85c371ed227da57edc9f7a2c52
SHA256 collect-shard-4.txt a4e647f99d4ce85b815e49b2b43ea75d97685d292902da2d4b99219d593cecf6
SHA256 collect-shard-5.txt dac7542b829028f9338c1da359ee12ee2dcef1f46fea682e1c498c6cc37f73d6
SHA256 collect-shard-6.txt 73ab00577e207f39e72d0dbed467eacc6467242877a84a3e1094087226fc6e69
SHA256 shard-6.txt 1c8ae9fc595abc2320f7e4e6f6abf54dd6ac46f67adde79b6e33481ce4bb012f
SHA256 shard-6.xml 5ccac9f4fd594c1a12c3beb37559b48114fb62c50f621c3940df29f11b35b212
SHA256 shard-3.txt b1a1756b2015e7117bb4200523bb0942107a73ba36d08438a022048720632d12
SHA256 shard-3.xml 275142ffc28e9441ad8a275bd4450150515f2c97313c387cf7f13c3f08ab3cb4
SHA256 shard-1.txt aa890cf5f5d1d1c51e9f23616a2fe3ca42d57b35b52b125a1d65896e598a421c
SHA256 shard-1.xml a789135c275e0b525c4fbf6ba6b74ec89e970c1344590356a3d368fe1fe39a32
SHA256 shard-5.txt 50aba3e1055d9c716e44d598a6f018187c22bbd4e9d2387724a73b75a6a2b39e
SHA256 shard-5.xml 70929111a6e1f697181793ab2669cad4f237ffdf7e0a9012ffe4be23c2130087
SHA256 shard-2.txt 5c423d9a5674a8da14d4b753097cf709418f2588c0f49402bfee7571a38e0364
SHA256 shard-2.xml 0ad2df34c7466685833bdd6bcabacd5ec4067dfe1e5db6eb1dc18364a7ecc3f2
SHA256 shard-4.txt 97b5bd7652c5441e6325d7397a9045e450339ed04d0255abafdd17e9bab52b33
SHA256 shard-4.xml ad24f2a79c192aa87f695d31aa5418dd7f9404fb3b085753be32107f41ff07fd
```

### Union check, route, verify and comparison

- `union-check.txt`:
  ```
  whole 7227 runs [46, 1493, 1151, 1497, 1305, 1735] failed 13
  PROBLEMS 0
  ```
- Route command `pass-1`, printed line and exit line:
  ```
  PASS pass-1 OVER [] M2 True D4 Every case TYPED False SINGLE False SECOND_PASS False EXIT 3
  EXIT=3
  ```
- Task 2 verify, first half: `7227 0 [2992.53, 3296.49, 3074.73, 3586.83, 3241.42, 2923.06]`, exit 0.
  Second half: `(19, [], [], 0)`, exit 0.
- After the sixth shard: HEAD F, porcelain 266, `git diff --quiet HEAD --` exit 0 for `STATE.md`
  and `40-CHECKPOINT-SHARD-EDITS.md`.
- 40-09 comparison command (`pass-1` against the `PREDICT` lines of `40-09-SUMMARY.md`):
  ```
  {'whole': '7227', 'collect': '46 1493 1151 1497 1305 1735', 'failed': '0 2 6 2 1 2', 'union': 'failed 13 PROBLEMS 0'}
  DIFFER {}
  ```
  exit 0.

### Route taken and stops

All six under 3600 s, one pass (exit 3); no second pass. No stop was reached during the pass.

### Deviations

1. As for the fourth attempt: PowerShell with `cmd /c` launches; the collect-only runs ran one
   after another in one call.
2. The union-check was first called without `--whole` and exited 2 on argparse usage; it was
   re-run as the plan says, and the kept `union-check.txt` is from the re-run.
3. The plan's commands were run by a scratch script that takes each command's `-c` code from the
   plan's bytes (up to the last `" `, with `\"` unescaped), not retyped.
4. `notes.txt` holds one extra `LAUNCH shard-4` time line.
