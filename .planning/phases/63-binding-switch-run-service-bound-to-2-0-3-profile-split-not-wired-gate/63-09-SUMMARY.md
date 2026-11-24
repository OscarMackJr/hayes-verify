---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
plan: 09
subsystem: run-records builder byte pin (RV17) and the ruling record read at HEAD (RV19)
tags: [WREC-01, RV17, RV18, RV19, CR63R3-CR-01, CR63R3-WR-03, CR63R3-WR-04, gap-closure]
requires: [63-08]
provides:
  - BUILDER_BYTE_SHA256 (bedd48b579c7ff20d7759d5a2a4f7d23e8d3568f3a79274c6cbb8250e48ce9d3), RULED_BYTE_PREFIX, CODING_SMUGGLE_HEAD, CODING_SMUGGLE_TAIL, SMUGGLED_VALUE
  - _mod_bytes, _builder_byte_sha256, _ruled_byte_lines, _smuggled_constants
  - test_the_builder_is_pinned_by_its_bytes
  - _rulings_text reading 63-REVIEW-RULINGS.md at HEAD through git cat-file
affects: [64]
key-files:
  created:
    - .planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-09-SUMMARY.md
  modified:
    - tests/test_ems_v2_run_records_purity.py
decisions:
  - "Agent pick, not a ruling (pre-registered in 63-09-PLAN.md, within RV19's option text): WR-03 handled by reading the record via git cat-file blob, not by rewording"
  - "Agent pick, not a ruling (pre-registered in 63-09-PLAN.md): one new non-parametrized test; the 63-08 test is not edited"
metrics:
  completed: 2026-11-24
  tasks: 2
---

# Phase 63 Plan 09: builder byte pin (RV17), the ruling record read at HEAD (RV19), RV18 carried -- summary

One new test in the purity test file pins the run-records builder by the sha256 of its raw bytes
(`bedd48b579c7ff20d7759d5a2a4f7d23e8d3568f3a79274c6cbb8250e48ce9d3`), alongside the RV15 parsed-code pin, which is
unchanged. It requires that value to begin the `**Ruled builder byte sha256:**` line of 63-REVIEW-RULINGS.md, and
`_rulings_text` now reads that record at HEAD through `git cat-file blob`, so both ruled-line checks read committed
bytes. No src, docs or schemas file changed. The builder (`bedd48b5...ce9d3`) and the staged 2.0.3 records
(`f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6`) are byte-unchanged.

## Dispatch

Governed by `.planning/v6.5-DISPATCH-RULE.md`. Permitted paths (verbatim from the plan):

- src/: none
- schemas/: none
- tests/: `tests/test_ems_v2_run_records_purity.py`
- docs/: none
- scripts/: none
- .planning/ (only these): `.planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-09-SUMMARY.md`

P0 = `19060370013cdf164d46d17c1e213d59b4887925` (descent check `git rev-list HEAD | grep -cx` printed 1).
PLAN_BASE = `b800a9190a6b6b3b3b888c52a7257e70a2a92d65` (P0 plus one ROADMAP-only orchestrator commit).

## Commits

- **C63-9a** `ca914aceb5df9f748bd940e6505ac588ff610a2d`
  `test(63-09): pin the run-records builder by the sha256 of its raw bytes ...` (RV17, RV19).
  - Name-status: `M	tests/test_ems_v2_run_records_purity.py`. Its parent is PLAN_BASE.
  - Numstat: `123	1`. The one removed line is
    `    return (REPO_ROOT / RULINGS_RECORD).read_bytes().decode("utf-8")` (the working-tree return of `_rulings_text`).
  - Exactly five defs were added: `_mod_bytes`, `_builder_byte_sha256`, `_ruled_byte_lines`, `_smuggled_constants`,
    `test_the_builder_is_pinned_by_its_bytes`. No added line contains `_refusal`.
  - The purity file is now 58614 B with 0 CR and sha256 `23d8c6ea610bd1b7acf9c5669d1ffc5e2c65849f3c79f6267c44e2baf975c0e8`,
    byte-equal to the planner's pre-registered candidate.
- The SUMMARY commit (this file, alone).

## Tests

- Purity file: `60 passed in 1.47s`. The new node takes purity from 59 -> 60. Both pin tests and the 63-07 capability,
  construct, bypass, hygiene and import-closure tests are PASSED.
- ruff on the edited file: `All checks passed!`.
- Line-length regression: `8 passed in 2.78s`, `PYTEST_EXIT=0`.
- Run `seam` (the 63-04 Task 3 list): `14 failed, 196 passed in 38.73s`, `PYTEST_EXIT=1`. The 14 reds are exactly the
  R63-02 carried nodes. Judge `63-09-judge.py` is a three-line copy of the 63-08 judge, and it printed
  `CARRIED 98 sha 69647bf1; in this run's files 14`, `SEAM nodes 210 passed 196 red 14`, `NEW_63_05 14 all PASSED`,
  `SWEEPS nodes 10 PYTEST_EXIT=0` and `JUDGE_OK 63-09`.
- Run `sweeps` (consumption-record sweep node, credential sweep node, line-length regression): `10 passed in 28.12s`,
  `PYTEST_EXIT=0`. The sweeps accept the committed purity file, including its git read.

## Digests against the pre-registration (`63-09-digests.txt`, 11 lines, all equal)

```
BYTE bedd48b579c7ff20d7759d5a2a4f7d23e8d3568f3a79274c6cbb8250e48ce9d3
AST ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e
SMUGGLE_BYTE 71cfaccc93255994fa76609a5d13285622c809a846557451eb876dfe889d4f72
SMUGGLE_AST_TEXT ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e
SMUGGLE_AST_BYTES c66883258b6ce2abf5af432e29719992b7aca14bb2ba49948ab9f4bedbd7d285
SMUGGLE_CONSTANTS 1 0
COMMENT_BYTE 7de67c4e45a3dd9dd4055f3fd91e7f412162269d3d85777699b09ac805d5f93c
COMMENT_AST ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e
RULED_BYTE 1
RULED_PIN 1
COMMITTED_EQUALS_WORKTREE True
```

The smuggle keeps the parsed-code (text) digest at the pin while its byte digest is not the byte pin, and the
interpreter's parse of the bytes holds one `SMUGGLED` constant (zero in the text parse).

## RED proofs (`63-09-red1.txt`, in memory only, each an AssertionError at its pre-registered line)

```
RED (a) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert _builder_byte_sha256() == BUILDER_BYTE_SHA256, (
RED (b) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert _builder_byte_sha256() != BUILDER_BYTE_SHA256
RED (c) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert _smuggled_constants(smuggled) == 1
RED (d) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert _ruled_byte_lines(BUILDER_BYTE_SHA256) == 1, (
RED (e) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert _ruled_byte_lines(BUILDER_BYTE_SHA256) == 1, (
RED (f) AssertionError test_the_builder_is_pinned_by_its_parsed_code at: assert _ruled_pin_lines(BUILDER_AST_SHA256) == 1, ("no ruled pin line (RV16)", RULINGS_RECORD)
RED (g) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert _builder_byte_sha256() != BUILDER_BYTE_SHA256
RED (h) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert _ruled_byte_lines(BUILDER_BYTE_SHA256) == 0
RESTORED all pass
```

Patches: (a) `BUILDER_BYTE_SHA256` set to `"0" * 64`; (b) `_builder_byte_sha256` always returns the pin; (c)
`CODING_SMUGGLE_TAIL` without the escape; (d) `_rulings_text` drops the ruled-byte line; (e) and (f) the module's
`subprocess.run` replaced by a fake that returns the record without the ruled-byte line or the ruled-pin line; (g) the
byte helper and constant swapped for the parsed-code ones, with `_ruled_byte_lines` forced to 1; (h) `_rulings_text`
reverted to a working-tree read. Each plant was built from the clean text in its own `pytest.MonkeyPatch.context()`;
nothing was disarmed on disk.

## CHECK63

After C63-9a: `PLANS 17`, `PROBLEMS 0`; `--self-test`: `COVERAGE OK sub-rules=73 mutated=72 unreachable=1`,
`SELF-TEST 93/93`. Before the SUMMARY commit: `PROBLEMS 0` and `SELF-TEST 93/93`.

## Rulings applied

- **RV17**, option selected (verbatim): "Add a byte pin (Recommended)". This is applied in Task 1: the byte assertion,
  the smuggle and comment legs, and the ruled-byte record check with its leg.
- **RV18**, option selected (verbatim): "Carry to Phase 64 (Recommended)". The accept rows are T-63-108 and T-63-109,
  with no code.
- **RV19**, option selected (verbatim): "Fix with CR-01 in 63-09 (Recommended)". WR-03 is handled in Task 1, WR-04 in
  this SUMMARY, and IN-01..03 are carried.

## Agent picks of this plan

- **WR-03: read via git, not reword** (agent pick, not a ruling; within RV19's option text "read the committed record
  via git, or reword to 'working tree', measured first"). Measured first by the planner:
  - tests already run git (`tests/test_aa4_suite_credential_sweep.py:197`);
  - the suite-wide subprocess confinement gate is scoped to `aa4_*` / `test_aa4_*` files, and the other subprocess
    governance tests do not reach this file;
  - the consumption-record sweep's rule (l) and the credential predicate both give `{}` on the candidate;
  - `git cat-file blob HEAD:<record>` equals the working-tree bytes, and `core.autocrlf` is `false`.
  Rewording would have left "committed" false in closed records. `cat-file blob` was picked over `git show` as
  plumbing (no textconv, no pager).
- **One new non-parametrized test** (+1 node); the 63-08 test is not edited (agent pick, not a ruling).
- **`_mod_bytes`** is a patchable reader beside `_mod_text`, and the legs patch both together (agent pick, not a
  ruling).
- **The smuggle is shown live by `ast.parse(bytes)`**, not by exec (agent pick, not a ruling).
- **The new test repeats the `BUILDER_AST_PYTHON` assertion** (agent pick, not a ruling).
- **The in-test git leg and RED (e)-(h)** go beyond the required legs (agent pick, not a ruling).
- **Dispositions `accept`** for T-63-106, T-63-119 and T-63-120 (agent pick, not a ruling).

## Corrections and records

Correction: 63-08-SUMMARY.md stated that the builder is pinned by its parsed code, that CR63-WR-02 is now closed by the builder pin under RV15, and that T-63-80, T-63-81, T-63-82, T-63-83 and T-63-86 close their routes; CR63R3-CR-01 (63-REVIEW-R3.md) showed that a coding declaration hides those five routes from the parsed-code pin and every 63-07 gate. They are refused only from 63-09 on, by the byte pin under RV17, and the round-4 re-review has not yet confirmed that.
The correction sentence above is agent-written, not ruled.
RV19 (CR63R3-WR-03): _rulings_text now reads the ruling record at HEAD through git cat-file, so the word committed in the 63-08 docstrings, in T-63-89 and in 63-08-SUMMARY.md holds from 63-09 on; at 63-08 the read was of the working tree.
RV18: CR63R3-WR-01 (a planted .pyc in the git-ignored __pycache__) and CR63R3-WR-02 (import-time rebinding from another module, a .pth file or sitecustomize) are carried to Phase 64 as accept rows T-63-108 and T-63-109; no code for them is planned or committed in 63-09.
RV17 accepted cost: any edit to the builder, including a comment or whitespace only edit, now fails test_the_builder_is_pinned_by_its_bytes until the developer rules a re-pin.
round-4 re-review of the 63-09 diff pending (RV17); Phase 63 not closed until done

63-08-SUMMARY.md, 63-08-PLAN.md, 63-07-SUMMARY.md, 63-07-PLAN.md, 63-REVIEW-R3.md and 63-REVIEW-RULINGS.md were not
edited.

## Threat rows of this plan and their enforcing checks

- T-63-100 (CR63R3-CR-01 smuggle): `test_the_builder_is_pinned_by_its_bytes`, with its armed byte assertion and its
  smuggle leg; RED (b), (c) and (g); the digest lines `SMUGGLE_AST_TEXT`, `SMUGGLE_BYTE` and `SMUGGLE_CONSTANTS 1 0`.
- T-63-101 (the five re-expressed routes and the other two): `test_the_builder_is_pinned_by_its_bytes` (any byte
  change fails it); Task 1 verify `PIN_CONSTANT_DIFFERS` and `PURITY_BYTES_DIFFER`.
- T-63-102 (the byte pin made vacuous): RED (a), (b), (c) and (g), plus `RESTORED all pass`; Task 1 verify
  `RED_PROOF_MISSING` and `RED_TARGET_DIFFERS`.
- T-63-103 (a byte-pin constant other than the ruled value): Task 1 verify `PIN_CONSTANT_DIFFERS`,
  `PURITY_BYTES_DIFFER` and `RULED_RECORD_DIFFERS`; the digest line `BYTE bedd48b5...ce9d3`.
- T-63-104 (a byte re-pin without a ruling): `_ruled_byte_lines(BUILDER_BYTE_SHA256) == 1` in the new test, plus its
  in-memory leg and RED (d); the digest line `RULED_BYTE 1`. This raises the bar for a re-pin; it does not prove that a
  human ruled it.
- T-63-105 (CR63R3-WR-03, an uncommitted ruled line counts): `_rulings_text` runs `git cat-file blob HEAD:<record>`;
  the in-test git leg and RED (e), (f) and (h); Task 1 verify `READER_NOT_COMMITTED`; the digest line
  `COMMITTED_EQUALS_WORKTREE True`.

## Carried debt

- RV18: CR63R3-WR-01 and CR63R3-WR-02 (accept rows T-63-108, T-63-109).
- CR63R3-IN-01, CR63R3-IN-02 and CR63R3-IN-03 (RV19; T-63-119, T-63-120).
- RV8: CR63R2-IN-02, CR63R2-IN-03.
- RV3: CR63-IN-01..04.
- RV5: N2.
- CR63R2-IN-01 (RV7, unrealised under RV14).
- CR62-IN-01..07, CR62R2-IN-01..04, CR62R3-IN-01.
- The R63-02 98 carried nodes (sha256 `69647bf1...dfdf4`); 14 of them are in the seam files and red as carried.
- The R63-04 and P1 packet nodes.
- F2, F3 and F4, with F2 widened by 1 node (the byte-pin test; 2 since 63-07).
- T-63-98 (agent pick, checker round 2, carried from 63-08). 63-REVIEW-RULINGS.md is a test input, now read at HEAD
  for two ruled lines (`**Ruled pin value:**` and `**Ruled builder byte sha256:**`). Moving or archiving the Phase 63
  directory, re-encoding the record, or a later commit that starts a second line with either prefix turns the purity
  test red once committed (fails closed). Whoever closes the milestone must keep the record in place.

`tests/suite_shards.json` was not edited.

## Deviations from Plan

None. Every pre-registered figure was reproduced.
