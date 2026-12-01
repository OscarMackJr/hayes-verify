---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 13
subsystem: ems-v2-output-regen-harness
tags: [gap-closure, CR67-01, WR67-01, WR67-02, X67-23, DOUT-01]
requires: [67-12]
provides:
  - "Phase 67 admission bound to the ruled after-bytes (ruled_after_67 / committed_ruled_67 / ruled_after_problem_67)"
  - "committed_halts_67 in the tree gate"
  - "apply_plan_67 START_COMMIT_67 precondition (_start_problem_67)"
affects: [67-14]
tech-stack:
  added: []
  patterns: ["sha-bound packet read at HEAD", "in-memory AssertionError disarm legs"]
key-files:
  created:
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-13-SUMMARY.md
  modified:
    - tests/test_ems_v2_output_regen.py
    - tests/suite_shards.json
decisions:
  - "Agent pick (not a ruling), from § Design: every section of a committed record must be a packet question, not only the Accept ones"
  - "Agent pick (not a ruling), from § Design: phase_67_step keeps its own START_COMMIT_67 check; only apply_plan_67 calls _start_problem_67"
  - "Agent pick (not a ruling), from § Dispatch W5 under X67-25: no STATE.md / ROADMAP.md tracking commit in the PLANS_COMMIT..67-14-close window"
metrics:
  completed: 2026-12-01
  duration: "about 27 min (10:49 to 11:16 PST)"
  tasks: 2
  files: 2
---

# Phase 67 Plan 13: Ruled after-bytes binding, committed-halt gate, apply67 START_COMMIT_67 check

Phase 67 admission is now bound to the exact after-bytes each ruled question was shown. These are read from
`67-WOUT-PACKET.md`, with X13 read from `67-WOUT-PACKET-X13R.md`. Each packet is bound by the sha256 its rulings
record cites. `phase_67_step`, `apply_plan_67` and so `--apply67` now refuse a re-emit that moves an admitted id's
bytes. They also fail closed when the packet cannot be read. The tree gate reports a halting committed record, and
`apply_plan_67` refuses a path that is not at its START_COMMIT_67 bytes.

Dispatch rule: `.planning/v6.6-DISPATCH-RULE.md`.

## Fixed values

| Name | Value |
|------|-------|
| P0 | `0015b48a90156ced3603670e90f7bba521d63658` |
| PLANS_COMMIT | `30a5ee342ec16d054b071f719e69885a1e6c4734` |
| PLAN_BASE (`git rev-parse HEAD` at Task 1) | `30a5ee342ec16d054b071f719e69885a1e6c4734` |
| 67-13-PLAN.md sha256 | `f551f0046092cf3bc07f67f6cb72406560edc06692e1d47ca9fd009836ce85e8` (equals the prompt's value) |
| C67-G3 | `ab47771abd2ed5bf70f4cd77f6c97afecd4c5b8b` |

C67-G3 name-status:

```
M	tests/suite_shards.json
M	tests/test_ems_v2_output_regen.py
```

After C67-G3: `tests/test_ems_v2_output_regen.py` is 3732 lines, sha256
`ab9eaef57562cc25cea5a262a4827ab561a464ae4526b21fd8cbd0889cf13086`. `tests/suite_shards.json` sha256 is
`580e6299b026941423d77169e2a1b3485fef2fb5a8437b5e32e3b1effa47efc0`.

## Ruling map

- X67-23, selected: "Gap-close all 4 now (Recommended)" -- "Plan and execute a Phase 67 gap plan (plan-phase --gaps)
  for CR67-01 and WR67-01..03 before closing. For CR67-01, each admitted id's after-bytes must equal the sha in its
  ruled question, with a load-bearing leg. Additive harness changes, re-verified afterwards, and the phase closes only
  once they land. The 5 Info items go to Phase 69 like WR66/IN66."
  - CR67-01 -> Task 1 (ruled_after_67, committed_ruled_67, ruled_after_problem_67, phase_67_step / apply_plan_67
    changes, tests 1-3)
  - WR67-01 -> Task 1 (committed_halts_67 in admitted_tree_problems, test 4)
  - WR67-02 -> Task 1 (_start_problem_67 in apply_plan_67, test 5)
  - WR67-03 -> 67-14 (not this plan)
- X67-25, selected: "Revise all, widen check (Recommended)" -- these plans as revised.
- DOUT-01 / D67-02 apply unchanged. No output was regenerated or written, and no output was accepted by an agent.
  The 13 applied outputs, both packets, both records and 67-WOUT-EDITS.json are byte-unchanged (RULED_FILES_SAME).

## Pre-registered facts (all held at start; no STOP)

- Ancestry `git rev-list HEAD | grep -cx "$PLANS_COMMIT"`: `1`. `git log --format=%H "$PLANS_COMMIT..HEAD" | wc -l`: `0`.
- Harness at P0: 3293 lines, sha256 `1b18d24a...37433bb`, 30 test defs. `suite_shards.json` sha256 `e6e92daf...6e3b11`.
  Recorded counts: unsharded 9464, shards 57 / 1534 / 1640 / 1498 / 1305 / 3430. The harness is in shard-3.
- Packets: 162333 B `22c26b81...9a156ea2` and 7963 B `c9d0ba90...86493311`. Records: `a415ba7b...d9d49cd5725` and
  `b1eaefbd...b0af1e9feb35`. 67-WOUT-EDITS.json `71cd2b7c...cd372a7e1`. entry_sources `85cdad00...203d9de3a`. All equal.
- Porcelain count 268; origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`. CHECK66 `PLANS 36` / `PROBLEMS 0` and
  `SELF-TEST 58/58`.

## § Design names as implemented (tests/test_ems_v2_output_regen.py)

- Constants beside RULINGS_REASK_67 / PACKET_REASK_67: `PACKET_67`, `AFTER_LINE_67`, `QUESTION_LINE_67`,
  `HEX64_67` (the 64-hex regex with no hex neighbour).
- Immediately before `phase_67_step`: `_section_lines_67`, `_citation_problem_67`, `_question_shows_67`,
  `packet_after_67`, `ruled_after_67`, `committed_ruled_67`, `ruled_after_problem_67`, `_start_problem_67`.
- Beside `committed_reask_67`: `committed_halts_67`.
- Changed: `phase_67_step` (keyword `ruled`, `committed_ruled_67()` inside the existing try, the ruled check in the
  final branch, and one docstring sentence). `apply_plan_67` (keyword `ruled`, read after the drift check with a
  RecordError becoming `ApplyRefused("the ruled after-bytes cannot be read: ...")`, the WR67-02 check before `after`,
  the CR67-01 check after `after`, and the tree check left last). The signature is now one parameter per line,
  because adding `ruled` pushed the one-line form past 100 columns. `admitted_tree_problems` appends the committed
  halts after the step problems.
- `_main_apply67` is unchanged. It calls `apply_plan_67` with the default, so `--apply67` reads the committed packets.
- Tests, after the last existing test: `_RULED_IDS_67` and helpers `_ruled_refusal_67`, `_apply_refusal_67`,
  `_admits_the_ruled_ids_67` and `_start_commit_refusal_67`. The five tests are:
  1. `test_the_ruled_after_bytes_are_read_from_the_committed_packets`
  2. `test_admission_is_bound_to_the_ruled_after_bytes`
  3. `test_the_ruled_bytes_binding_is_load_bearing`
  4. `test_the_committed_phase_67_record_admits_the_ruled_ids_and_does_not_halt`
  5. `test_apply67_refuses_a_path_not_at_its_start_commit_bytes`

  No length or digest is typed in them.

## 67-13-ruled.txt (in full)

```
X02 docs/run_service/TERMINAL_RECORD_GOLDEN.json 7374 6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755
X03 tests/test_run_service_entry.py 66080 dee2d1694ce7a05372262ddbb5de918957d7266d69d5b5b0093bfd8bb06547b6
X04 tests/test_run_service_replay.py 39787 c73b5295fe44ca043eba70a875b09b016daf9c7a926fb16b576e1731d7668465
X05 tests/test_run_service_resume.py 83616 f5233ae4d5dfdbcc6d2f1d68a33dcfd7586ed26d7b61c69a3446027de16bc070
X07 tests/test_run_service_crash_matrix.py 420671 d4f7bdc7fd15236bc3c54f0c284b972ec77913dde4ba2948b730ac6ab5bbfa83
X08 tests/test_run_service_retained_seal.py 13426 4da7094aca19d781fce6385e158a4cfec7481e933e98697d81abe5e3fc91384f
X09 tests/test_run_service_command.py 54312 084d90d9bad3a4d3ff74d2765db8664cd01f6a53afa8ac84484f8173dae27733
X12 tests/test_run_service_duplicate.py 19282 97ce7139f581affe537d2ec67f559b0a341183e438610c8c3eec4aef6e4a0736
X13 tests/test_run_service_ledger.py 26466 5799463e95b3a79407f5cf1456e1d48409eb52ccd5c9afa4e8dd6346a5da8c2e
X15 tests/test_run_service_identity.py 10158 37af0f34351b05a68fae2cf35693b4a234ae011789f4a5eca614a604009d9ed3
X16 tests/test_run_service_single_use.py 18206 aca467b9281ea5b8bdd8c2cf488154b35e0f384fe73c3d0b66de4a8f6eb9be6d
X17 tests/test_run_service_store_sealed.py 21542 6d1ec950bdea98dfdb34a1e08da2d9372a3636e7d08bc28916726cd5a46c5839
X18 tests/test_run_service_terminal.py 38482 9f1eea918efe3e68793993021441b0028e54846814176eaa4506a47ea72230ed
RULED_SAME
```

## 67-13-additive.txt (in full)

```
CHANGED admitted_tree_problems
CHANGED apply_plan_67
CHANGED phase_67_step
ADDED AFTER_LINE_67
ADDED HEX64_67
ADDED PACKET_67
ADDED QUESTION_LINE_67
ADDED _RULED_IDS_67
ADDED _admits_the_ruled_ids_67
ADDED _apply_refusal_67
ADDED _citation_problem_67
ADDED _question_shows_67
ADDED _ruled_refusal_67
ADDED _section_lines_67
ADDED _start_commit_refusal_67
ADDED _start_problem_67
ADDED committed_halts_67
ADDED committed_ruled_67
ADDED packet_after_67
ADDED ruled_after_67
ADDED ruled_after_problem_67
ADDED test_admission_is_bound_to_the_ruled_after_bytes
ADDED test_apply67_refuses_a_path_not_at_its_start_commit_bytes
ADDED test_the_committed_phase_67_record_admits_the_ruled_ids_and_does_not_halt
ADDED test_the_ruled_after_bytes_are_read_from_the_committed_packets
ADDED test_the_ruled_bytes_binding_is_load_bearing
ADDITIVE_OK
```

## 67-13-shards-out.txt (in full)

```
SHARD shard-1 57 57
SHARD shard-2 1534 1534
SHARD shard-3 1640 1645
SHARD shard-4 1498 1498
SHARD shard-5 1305 1305
SHARD shard-6 3430 3430
TOTAL 9464 9469
SHARDS_OK
```

The `dry` run went to `67-13-shards-dry.txt`. It has the same SHARD and TOTAL lines and ends with `SHARDS_DRY_OK`.
The file now reads `9469 [57, 1534, 1645, 1498, 1305, 3430]`. Only those two lines of the file changed.

## Run summaries

Every run used `./.venv/Scripts/python.exe` in the background with `run_in_background`. Each was preceded by the
process check (it printed `0`), and each wrote its exit to its own file.

| Run | Output | Exit | Summary line |
|-----|--------|------|--------------|
| Harness, Task 1 | 67-13-regen.txt | `PYTEST_EXIT=0` | `35 passed in 348.49s (0:05:48)`, PASSED 35, FAILED/ERROR 0 |
| Whole-tree collect (R66-E2) | 67-13-collect.txt | `PYTEST_EXIT=0` | `9469 tests collected in 22.83s`; RC_WROTE_NOTHING |
| Shard readers (7 files) | 67-13-readers.txt | `PYTEST_EXIT=0` | `147 passed in 136.82s (0:02:16)`, FAILED/ERROR 0 |
| Consumption sweep node | 67-13-sweep.txt | `PYTEST_EXIT=0` | `1 passed in 89.15s`, PASSED `test_no_test_writes_the_real_consumption_record` |
| Harness, Task 2 | 67-13-regen2.txt | `PYTEST_EXIT=0` | `35 passed in 451.96s (0:07:31)`, PASSED 35, FAILED/ERROR 0 |
| Lint regression | 67-13-lint.txt | `PYTEST_EXIT=0` | `8 passed in 9.82s` |

RED evidence comes from the committed in-memory legs. Test 3 passes only if all three disarms
(`ruled_after_problem_67` -> None, `_citation_problem_67` -> None, `_question_shows_67` -> True) made their rule test
raise AssertionError: `failed == [True, True, True]`, and only AssertionError is caught. Test 4's three planted
variants fail its helper under `pytest.raises(AssertionError)`. Test 5's `_start_problem_67` disarm makes its helper
raise AssertionError. The ImportError, NameError and collection-error count in 67-13-regen.txt is `0`.

## Lint

`./.venv/Scripts/python.exe -m ruff check tests/test_ems_v2_output_regen.py` printed `All checks passed!` (exit 0).
`tests/test_lint_line_length_regression.py`: 8 passed. Lines over 100 columns: `0`. `monkeypatch` or `inspect`
rebinding grep: `0`.

## Delta checks

- `git diff --quiet HEAD -- "$PH67" <13 output paths> tests/test_run_service_entry_sources.py`: `RULED_FILES_SAME`.
- `git diff --name-only HEAD -- src tests schemas docs`: only `tests/demo3_run_request_draft.py`. This is the X67-02
  reading: the pre-existing developer path, with its porcelain line unchanged and sha256 `124adcc7...2b05`.
- X67-15: the 3 pre-existing modified `scripts/` paths have porcelain lines unchanged (PORC_SAME). This plan wrote
  none of them. Their sha256 values after C67-G3 are:
  - Build-Wave2DPriority2RemainingBacklog.ps1: `e1e108e6267ed69205501a259de4a2e3851c4f146db7ceddd80cf3a208cd4ff4`
  - Protect-HayesVerifyDefaultBranch.ps1: `073dcb9f6988e6d61bde8b516363e213061c7429511d77ec20ca189295ac02e4`
  - build_priority2_remaining_backlog.py: `9702c88fb20cfff0a7d2f564ea5d2dc701859b8452af947c16127ac6495a942a`

  Disclosure: I did not record their sha256 at plan start, so "sha256 unchanged from the plan start" rests on the
  unchanged porcelain and on this plan having no write path to them. It is not a measured before/after pair.
- `git status --porcelain` before and after C67-G3: `PORC_SAME` (268 lines).
- origin/main: `REFS_SAME` (`ee9aa255451591e1e64c611b2ffbcb6e60e43ede`).
- `git status --porcelain -uall --ignored` around the collect: `RC_WROTE_NOTHING`.
- CHECK66: `PLANS 36` / `PROBLEMS 0`; `--self-test`: `SELF-TEST 58/58`.
- `../ems` count over `67-13-*.py`: `0`.

## Scripts (outside the repository, under SCRATCH)

| Script | sha256 |
|--------|--------|
| 67-13-ruled.py | `738bda6c7e3cef9d5a2af7d052c4fd2d432ebb5a66e42ec1d1c2cf05dc560332` |
| 67-13-additive.py | `05cb6976e2c618a4c97a3a7e51c9b9b2108181df69d1b2e59e2365efca7ff3c2` |
| 67-13-shards.py | `5e09fbf5fb06179f38fb4ab447118f8bf3075a7035ae6cd8f1dd54e55f939a2c` |

The hand-revert sources were taken before the first write: `67-13-test_ems_v2_output_regen.py.before.bytes` and
`67-13-suite_shards.json.before.bytes`. Each was `cmp`-equal to its file at PLAN_BASE. No revert was needed.

## Deviations from Plan

**1. [Rule 3 - Blocking] The refs snapshot was first taken in the wrong form.** At setup I wrote
`67-13-refs-before.txt` as `git for-each-ref` over all refs, where 67 § Common defines it as
`git rev-parse refs/remotes/origin/main`. The all-refs before/after pair differs only in
`refs/heads/planning/aa4-d8-milestone`, which C67-G3 moved (2 diff lines). I renamed that pair to
`67-13-allrefs-{before,after}.txt` and kept it. `67-13-refs-before.txt` was rebuilt from the origin/main line of
the setup-time all-refs snapshot, which was taken before any write. It is `ee9aa255...`, the value also printed by
the first setup command. `67-13-refs-after.txt` is the § Common command. cmp gives `REFS_SAME`. Nothing was re-typed.

**2. Dry-run marker.** `67-13-shards.py` prints `SHARDS_DRY_OK` in `dry` mode and `SHARDS_OK` only after `write`.
The dry output went to its own file (`67-13-shards-dry.txt`), so `67-13-shards-out.txt` holds one `SHARDS_` line.

## Disclosures

- Harness runtime: the plan estimated "~31 s plus the new tests". The measured runs took 348 s and 452 s. The new
  tests re-run the emit, the step and the tree gate several times. Test 3 calls test 2 twice and test 1 three times.
  Both runs stayed under the 900 s cap (X67-08).
- I1 (from § Design): test 1's value-equals-tree assert adds a derived tree pin over the 13 paths. A later ruled
  change to any of them in Phase 68 or 69 needs a ruling that covers this pin.
- The dead `reask is None` branch in `reasked_67` is left in place (IN67-05, carried to Phase 69).
- IN67-01..IN67-05 are carried to Phase 69 under X67-23. WR67-03 is 67-14.
- Agent pick (not a ruling): every section of a committed record must be a packet question, not only the Accept
  ones (§ Design).
- Agent pick (not a ruling): `phase_67_step` keeps its own START_COMMIT_67 check unchanged. Only `apply_plan_67`
  calls `_start_problem_67`, so its disarm moves nothing else (§ Design).
- Agent pick (not a ruling), W5 under X67-25: no STATE.md or ROADMAP.md tracking commit, and no gsd-sdk
  state/roadmap/requirements/phase helper, was run. The `PLANS_COMMIT..HEAD` count is 2 at this plan's close.
- `ruff format --diff` reports formatting differences across pre-existing parts of the file. Format is not part of
  the lint contract, and no formatter was run.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: tests/test_ems_v2_output_regen.py and tests/suite_shards.json, both in C67-G3 `ab47771abd`.
- FOUND: C67-G3 `ab47771abd2ed5bf70f4cd77f6c97afecd4c5b8b` on HEAD.
