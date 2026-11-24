---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
plan: 08
subsystem: run-records builder pin (RV15) and ruled-pin record check (RV16)
tags: [WREC-01, RV14, RV15, RV16, CR63-WR-01, CR63-WR-02, CR63R2-WR-01, CR63R2-WR-02, gap-closure]
requires: [63-07]
provides:
  - BUILDER_AST_SHA256 (ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e), BUILDER_AST_PYTHON, PIN_ROUTES, PIN_COMMENT_EDITS, RULINGS_RECORD, RULED_PIN_PREFIX
  - _builder_ast_sha256, _rulings_text, _ruled_pin_lines
  - test_the_builder_is_pinned_by_its_parsed_code
affects: [64]
key-files:
  created:
    - .planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-08-SUMMARY.md
  modified:
    - tests/test_ems_v2_run_records_purity.py
decisions:
  - "Agent pick, not a ruling (pre-registered in 63-08-PLAN.md): one non-parametrized test holds all seven routes and the RV16 assertion"
  - "Agent pick, not a ruling (pre-registered in 63-08-PLAN.md): the BUILDER_AST_PYTHON == (3, 12) assertion"
metrics:
  completed: 2026-11-24
  tasks: 2
---

# Phase 63 Plan 08: builder pin (RV15) and ruled-pin record check (RV16) -- summary

One test, in the purity test file only, pins the run-records builder by the sha256 of its parsed code
(`ast.dump(..., annotate_fields=True, include_attributes=False)`), and requires the pinned value to begin the
`**Ruled pin value:**` line of the committed 63-REVIEW-RULINGS.md. No src, docs or schemas file changed. The builder
(`bedd48b579c7ff20d7759d5a2a4f7d23e8d3568f3a79274c6cbb8250e48ce9d3`) and the staged 2.0.3 records
(`f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6`) are byte-unchanged, and every 63-07 gate stays as
committed.

## Dispatch

Governed by `.planning/v6.5-DISPATCH-RULE.md`. Permitted paths (verbatim from the plan):

- src/: none
- schemas/: none
- tests/: `tests/test_ems_v2_run_records_purity.py`
- docs/: none
- scripts/: none
- .planning/ (only these): `.planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-08-SUMMARY.md`

P0 = `2bbb4a8bf113f9c52512fc5096d8476b650782ea` (descent check `git rev-list HEAD | grep -cx` printed 1).
PLAN_BASE = `de64820db1249fa9e1254563dd572cd5681ad9d2`.

## Commits

- C63-8a `52916751119c7c14356ecbf3d1413cba46a6525d` -- name-status `M	tests/test_ems_v2_run_records_purity.py`,
  parent PLAN_BASE, numstat `141 0`. "test(63-08): pin the run-records builder by the sha256 of its parsed code
  (ast.dump without attributes) and require the ruled pin line in 63-REVIEW-RULINGS.md -- any builder edit fails until a
  re-pin is ruled; seven leak routes planted in memory, comment-only acceptance leg (RV15, RV16)"
- this SUMMARY, committed alone.

The purity file after C63-8a: 52492 B, 0 CR, sha256 `b8de37cdc342a209f159129ce7ec36341fa41bc75069e4850b0ab91c55a77b35`
(equal to the pre-registered candidate `63-08-pin-candidate2.py.txt`; the edit script also asserted byte equality with
it and with the block text taken from 63-08-PLAN.md). The diff adds exactly four defs (`_builder_ast_sha256`,
`_rulings_text`, `_ruled_pin_lines`, `test_the_builder_is_pinned_by_its_parsed_code`) and no `_refusal` text. The
WGATE-01 reader module name keeps its count (6 -> 6); the DEMO-1B run module name is absent (0).

## Pytest summary lines

| Run | Result | Exit file |
|---|---|---|
| purity file (Task 1 verify) | `59 passed` (58 before; +1 node, the pin test) | `PYTEST_EXIT=0` |
| line-length regression | `8 passed in 5.39s` | `PYTEST_EXIT=0` |
| collect-only, purity + entry_sources | `72 tests collected` (purity 59, entry_sources 13) | `PYTEST_EXIT=0` |
| `seam` (63-04 Task 3 list) | `14 failed, 196 passed in 40.53s` | `PYTEST_EXIT=1` |
| `sweeps` (consumption-record sweep, credential sweep, line-length regression) | `10 passed in 76.42s (0:01:16)` | `PYTEST_EXIT=0` |

Judge `63-08-judge.py` (a three-line copy of `63-07-judge.py`, sha256 `733035e0...6def`):
`CARRIED 98 sha 69647bf1; in this run's files 14`, `SEAM nodes 210 passed 196 red 14 exit PYTEST_EXIT=1`,
`NEW_63_05 14 all PASSED`, `SWEEPS nodes 10 PYTEST_EXIT=0`, `JUDGE_OK 63-08`. The 14 seam reds are exactly the R63-02
carried nodes in this run's files (entry_sources 4, command 3, entry 7); no red node is off the carried list.

## Route digests, measured against the pre-registration

Measured with `_mod_text` patched in memory (`pytest.MonkeyPatch.context() as patch`), plants built from the
unpatched builder text. Every line equals the pre-registered value.

| Route | Measured digest | Pre-registered |
|---|---|---|
| `cr63_wr01_module_list_append` | `8b589e34e61d5cde0bf7234ee6a91f23d76fb6acb05d140f328a780495448b22` | equal |
| `cr63_wr02_exempt_self_rebind` | `ec2f8f3b462436ee3d9d1f06dacedcf99797893bfc5098817b9ad8b80e9635ac` | equal |
| `rv4_nested_def_closure` | `9ba69cebfd8602b7163a8ffc4dd63160f199641239cc54aa635917cc9d7e601e` | equal |
| `cr63r2_wr01_import_as_self` | `8d7538051c0f09652a37f6391c683589a31e80d240f1c0f9dd4a4ef31dcc86e8` | equal |
| `cr63r2_wr02_posonly_before_self` | `fc387f60319e7cdbcd3003f13d8a9afb50008d4230961aaaee82d2ad6b39eef5` | equal |
| `u1_unbound_init_without_super` | `c433bf2013191fb77db5a835fafbd57f38bd8f6c021ad397f8bc241b5002f858` | equal |
| `u2_shadowed_super` | `b1e94975fff79f4ae717dc8d230c8310f6cb3d1faede327f89eccade6a11c3e9` | equal |
| acceptance leg (`COMMENT`) | `ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e` | equal (the pin) |
| unpatched builder (`PIN`) | `ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e` | equal |
| `RULED` (`_ruled_pin_lines`, unpatched) | `1` | equal |

## RED proofs (in memory, test called directly)

Each mutation was applied inside `with pytest.MonkeyPatch.context() as patch:`; nothing on disk was disarmed.

- (a) `BUILDER_AST_SHA256` patched to `"0" * 64`: AssertionError.
- (b) `_builder_ast_sha256` patched to `lambda: BUILDER_AST_SHA256`: AssertionError (the disarm leg).
- (c) `BUILDER_AST_PYTHON` patched to `(3, 11)`: AssertionError (the interpreter assertion).
- (d) `PIN_COMMENT_EDITS` patched to a code edit (`    pass` before TRANSLATE_LINE): AssertionError (the acceptance leg).
- (e) `_rulings_text` patched to the record without its ruled-pin line (RV16): AssertionError.
- Restored: `RESTORED all pass`.

No ImportError, NameError or collection error was counted as RED.

## CHECK63

- After C63-8a: `--end HEAD` -> `PROBLEMS 0`; `--end HEAD --self-test` -> `SELF-TEST 93/93`.
- Before the SUMMARY commit: `--end HEAD` -> `PROBLEMS 0`; `--end HEAD --self-test` -> `SELF-TEST 93/93`.

## Rulings applied

- **RV15**, option selected verbatim: "Pin the builder (Recommended)" -- "One test, test-file only: pin a digest of the
  builder's parsed code (sha256 of ast.dump, so comments and whitespace don't trip it). Any edit fails until you rule a
  re-pin, with the existing gates re-run as a review aid. Closes all seven routes at once, because each needs an edit.
  This is the repo's existing byte-pin pattern; 63-07's gates stay as committed."
- **RV16**, option selected verbatim: "Mitigate via ruling record (Recommended)" -- "Add the assertion to the pin test,
  and T-63-89 becomes 'mitigate' naming it. This ruling, recorded verbatim, carries the digest
  ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e as the ruled pin value. Test-file only; one
  assertion; the numstat moves slightly."
- **RV14**, developer message verbatim (typed directly, not an AskUserQuestion selection): "\"Stop and rethink\""

## Corrections and RV14 record

Correction: 63-07-SUMMARY.md and its threat row T-63-50 claimed CR63-WR-02 closed; CR63R2-WR-01 and CR63R2-WR-02 (63-REVIEW-R2.md) showed that claim was only partly true. CR63-WR-02 is now closed by the builder pin under RV15.
The correction sentence above is agent-written, not ruled.
RV6, RV7 and RV9-RV13 stay recorded but unrealised: under RV14 no gate rule from them is planned, committed or executed.

63-07-SUMMARY.md, 63-07-PLAN.md and 63-REVIEW-RULINGS.md were not edited.

Threat rows of this plan that close each route, all enforced by `test_the_builder_is_pinned_by_its_parsed_code` and the
Task 1 verify `DIGEST_NOT_PREREGISTERED`:

- T-63-80: CR63-WR-01 family, route `cr63_wr01_module_list_append`;
- T-63-81: CR63-WR-02 family, route `cr63_wr02_exempt_self_rebind`;
- T-63-82: the RV4 nested-def route, `rv4_nested_def_closure`;
- T-63-83: CR63R2-WR-01, `cr63r2_wr01_import_as_self`;
- T-63-84: CR63R2-WR-02, `cr63r2_wr02_posonly_before_self`;
- T-63-85: U1, `u1_unbound_init_without_super`;
- T-63-86: U2, `u2_shadowed_super`;
- T-63-89: the RV16 record check (`_ruled_pin_lines(BUILDER_AST_SHA256) == 1`, its in-memory leg, RED proof (e)). It
  raises the bar for a re-pin, which now needs a committed ruling-record line carrying the new digest; it does not
  prove a human ruled it.

Interpreter note: under RV15, `ast.dump` text can change between Python versions, so a venv change off Python 3.12 can
change the digest and needs a re-pin ruling. The explicit `BUILDER_AST_PYTHON` version assertion is an agent pick; the
test never bypasses itself on another version.

## Pending

round-3 re-review of the 63-08 diff pending (RV15); Phase 63 not closed until done

## Carried debt

- RV8 (CR63R2-IN-02, CR63R2-IN-03);
- RV3 (CR63-IN-01..04);
- RV5 (N2, the container rule);
- CR63R2-IN-01 (RV7's rebind-only plant, unrealised under RV14);
- CR62-IN-01..07, CR62R2-IN-01..04, CR62R3-IN-01;
- the R63-02 98 carried nodes (sha256 `69647bf1...dfdf4`);
- the R63-04 and P1 packet nodes;
- F2, F3 and F4, with F2 widened by 1 node (the new pin test). `tests/suite_shards.json` was not edited;
- T-63-98 (agent pick, checker round 2): 63-REVIEW-RULINGS.md is now a test input. Moving or archiving the Phase 63
  directory, re-encoding the record, or a later append that starts a second line with the ruled-pin prefix turns the
  purity test red (fails closed). Whoever closes the milestone must keep the record in place.

## Deviations from Plan

None in the committed bytes. One scratch-runner bug, fixed before any figure was recorded: the first version of
`63-08-red1.py` built each route's plant while `_mod_text` was still patched to the previous route, so plants
compounded and six route digests (and the COMMENT digest) differed from the pre-registration. The test itself builds
its plants before patching; the runner was corrected to do the same, and the recorded `63-08-digests.txt` then matched
all ten pre-registered lines. Nothing in the repository was touched by either run.

## Known Stubs

None.

## Self-Check: PASSED

- `tests/test_ems_v2_run_records_purity.py` sha256 `b8de37cd...7b35`: FOUND.
- C63-8a `52916751119c7c14356ecbf3d1413cba46a6525d`: FOUND in `git log`.
