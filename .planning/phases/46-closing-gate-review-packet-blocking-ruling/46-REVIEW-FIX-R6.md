---
phase: 46-closing-gate-review-packet-blocking-ruling
fixed_at: 2026-11-03
review_path: .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-R6.md
iteration: 6
fix_scope: R46-16 (WR46R6-01, WR46R6-02, fix both) and R46-17 (IN46R6-01, IN46R6-02, state the limits only)
findings_in_scope: 4
fixed: 4
skipped: 0
status: all_fixed
base: e5e1fb6006
head_before_this_file: b779935753
---

# Phase 46: Code Review Fix Report, round 6

**Source review:** `46-REVIEW-R6.md` (round 6, committed at 20018684a0).
**Rulings:** R46-16 (fix both Warnings, then round 7) and R46-17 (state the limits only), as
recorded verbatim in `46-RULINGS-EXECUTE.md`. This file records what was changed. It is
not a ruling, and it authors none. R46-16 says review round 7 follows these fixes.

**Summary:** 4 findings, 4 commits before this file, one per finding. No fix-up commit.

- Both Warnings are fixed, each additively. WR46R6-02's plant also closes IN46R5-02 (row F, an
  uncommitted later edit), measured in memory and in the clone.
- Both Info items are stated in the packet, as R46-17 rules. No matching code changed:
  `RULING_CLAIM_RE`, `ID_SHAPES` and `unmeasured_number_problems` are byte-unchanged.
- The packet changes twice, on purpose, in the two Info commits. Each was re-rendered after
  staging (stage, `write_packet()`, commit) and is in its own commit.

Each new check has a RED (the test failing on its own assertion, against the code before the fix)
and an in-memory load-bearing leg through the `monkeypatch` fixture parameter. WR46R6-02 adds no
check; it changes a test's setup, and its RED and GREEN were measured in memory by a scratch
plugin (disclosed below). The RED and GREEN lines are verbatim in `46-RED-OBSERVATIONS.md`. It
was only appended to (0 lines removed), and it holds no carriage return and no
`**Freeze commit K:**` line.

## Disposition by id

| Id | Disposition | Commit | RED | GREEN (packet file; gate file) |
|----|-------------|--------|-----|-------|
| WR46R6-01 | fixed | ec94e87ee6 | `1 failed in 1.01s` (`AssertionError: ["raised AttributeError: ... 'BLOCKED_CODES'"]`) | `48 passed in 252.14s (0:04:12)`; `63 passed in 72.79s (0:01:12)` |
| WR46R6-02 | fixed (test setup only; IN46R5-02 row F closed with it, measured) | 69b092ae0d | in memory, scratch plugin at a stand-in K: e4-old `1 failed in 0.71s` (the defect's own `LocatorError`); f-old `1 failed in 0.60s` (`assert ['FIG planted...rs from HEAD'] == []`) | e4 `1 passed in 5.41s`, f `1 passed in 5.46s`; `48 passed in 265.30s (0:04:25)`; `63 passed in 65.50s (0:01:05)` |
| IN46R6-02 | stated in the packet (R46-17) | 1332fdb906 | `1 failed in 0.73s` (`assert ['LLNNLNN-NN'..., 'vN.N', ...] == []`) | at the commit: `49 passed in 256.42s (0:04:16)`; `63 passed in 70.03s (0:01:10)` |
| IN46R6-01 | stated in the packet (R46-17) | b779935753 | `1 failed in 0.79s` (`assert ['the ruling-...irst section'] == []`) | `50 passed in 265.75s (0:04:25)` (before the commit, same bytes); at the commit `63 passed in 68.08s (0:01:08)` |

The line-length regression test read `8 passed` after every edit and at each commit that changed
the packet.

## Packet bytes

| After | sha256 | Change |
|-------|--------|--------|
| e5e1fb6006 (base) | `290fa945f7fbd634e6e3449169be3f3064c122a1a611642ab63ea6ec1e7edc8f` | |
| ec94e87ee6 (WR46R6-01) | `290fa945f7fbd634e6e3449169be3f3064c122a1a611642ab63ea6ec1e7edc8f` | none: re-rendered after staging, bytes equal |
| 69b092ae0d (WR46R6-02) | `290fa945f7fbd634e6e3449169be3f3064c122a1a611642ab63ea6ec1e7edc8f` | none: a test file only |
| 1332fdb906 (IN46R6-02) | `44513b7a04260e1e05bb64e1d87c2fc8702f763e63d2e6fd8a92ea3d79cae3c8` | one line (`1 1`) |
| b779935753 (IN46R6-01) | `417407f1458ed5f0f97f142a6c16af8827e3dfa104b7d640bbbdc232a5b3b44e` | two lines added (`2 0`) |

The new packet holds 0 CR. Its characters outside ASCII are the ones it held before; neither new
statement adds one.

## What changed, by id

### WR46R6-01: a cited name its module lacks is a problem, not an escape

- `tests/v6_closing_packet.py`: `_py_value` reads the name through a new helper,
  `_py_attribute(module, module_name, name, locator)`. When `hasattr` is false it raises
  `LocatorError("py locator <locator>: <module> defines no <name>")`. The `except` tuples at
  `_fig_problems`, `figure_problems` and `block_problems` already catch `LocatorError`, so each
  line or block reports its own problem. While every name exists, the value read is the same, and
  the packet bytes are unchanged (`290fa945...dc8f`).
- `tests/test_v6_closing_packet.py`: `test_a_cited_name_its_module_lacks_is_a_problem` deletes, in
  memory (`monkeypatch.delattr(..., raising=False)`), all 18 names the py FIG rows outside the
  lifecycle module cite, on the before-K path. It asserts:
  - 18 FIG problems (`CITED_NAMES_OUTSIDE_LIFECYCLE`) and 10 derived-block problems
    (`CITED_BLOCKS_OUTSIDE_LIFECYCLE`, measured), each in the result of `figure_problems` or
    `block_problems` of the committed packet;
  - load-bearing leg: with `_py_attribute` set to a bare `getattr`, both checks raise
    `AttributeError` again; after `monkeypatch.undo()` both report every problem.
- `raising=False` keeps the test green where a name is really gone (rows E3 and E3b).

### WR46R6-02: the binding test survives a later rename of `STATES`

- `tests/test_v6_closing_packet.py` only. A new helper, `_bound_plant(monkeypatch)`, sets the
  before-K pin (`evaluation_commit` to `None`), at the start of
  `test_py_and_gate_values_are_bound_to_this_repository` and again after each of its two
  `monkeypatch.undo()` calls. The shadow's `STATES` is `_states()`. No assertion changed.
- From K on (`_freeze()` is not `None`), the plant adds:
  - `PY_MODULES[LIFECYCLE_MODULE]`: a module built from `_states()` (K's STATES, by this file's
    own route) with `__file__` this repository's lifecycle file;
  - `p.working_bytes` for the lifecycle path: its blob at HEAD.
- **Before K nothing more is planted.** This differs from the review's sketch, which planted in
  every state. Before K the test still reads the live imported module and the working file, so
  what it proves before K (the real module's binding, and the working file equal to HEAD) is
  unchanged. The cost: the plant's own lines run only from K on. They were measured in memory at
  a stand-in K, and on real commits in the clone from row B on.
- **IN46R5-02 is closed by the same plant, measured.** The before-K "differs from HEAD" check
  reads the working file through `p.working_bytes`
  (`head_binding_problem` -> `content_id` -> `_working_blob_id`), not through `git diff`, so the
  planted bytes reach it. In memory, f-old (an uncommitted later edit, round-5 setup) is red on the
  test's own assertion and f is green. Clone row F is below.
- **RED, disclosed.** The plug-in `fix-r6\plug\r6fix_probe.py` (scratchpad, writes no file) plants
  K as HEAD through `_freeze`, then deletes `STATES` from the imported module (`e4`) or reads the
  lifecycle file's working bytes as HEAD's plus one line (`f`). `-old` restores the round-5 setup.
  The e4-old RED is the defect's own `LocatorError` (since WR46R6-01), not an assertion of the test.

### IN46R6-02: the number sweep's limits name the id shapes

- `NUMBER_SWEEP_LIMITS` keeps its round-5 sentence (its three `words` assertions are unchanged),
  and adds one, in words and letters only (N for a digit, L for a capital letter):

  > The listed id shapes, with N for a digit and L for a capital letter, are: a date NNNN-NN-NN;
  > Phase N; a version vN.N; a lower-case hex token of seven to forty characters holding a letter;
  > a threat id T-N-N; a decision or ruling id DNN-NN or RNN-NNN; DEMO-N; SHARD-NN; a word of two
  > to eight capitals, a hyphen and two digits, such as LL-NN; and a token opening with two
  > capitals and two digits and ending in a hyphen and a number, such as LLNN-NN, LLNN-LL-NN or
  > the review id shape LLNNLNN-NN.

- **It names all ten `ID_SHAPES` entries**, not only the seven forms R46-17's question listed (a
  date, `Phase 13`, v13.14, hex, T-13-14, AB13-14, CR13R14-01). Those seven are six shapes (the
  AB and CR forms are one). The other four are `DEMO-N`, `SHARD-NN`, the
  capitals-hyphen-two-digits word and the D/R decision and ruling ids. A partial list would repeat the gap IN46R6-02 names. No code changed.
  Disclosed for the orchestrator to judge against the ruling's wording.
- New test `test_the_number_sweep_limits_name_every_id_shape`: one phrase per `ID_SHAPES` entry
  (`ID_SHAPE_WORDS`, `len == len(p.ID_SHAPES)`), each in the statement, and no decimal digit in
  it. Load-bearing leg: with the statement cut to its round-5 sentence, all ten phrases are
  reported missing; after `monkeypatch.undo()`, none. A shape added to `ID_SHAPES` later and not
  stated turns it red.

### IN46R6-01: the ruling-claim sweep's limits are stated in the packet

- New `CLAIM_SWEEP_LIMITS`, rendered as its own line after `NUMBER_SWEEP_LIMITS`, before the
  first section:

  > The ruling-claim sweep over agent-prepared lines does not catch a claim made with a noun, such
  > as decision, choice, approval or sign-off; a claim naming developers in the plural; a soft
  > hyphen or a modifier-letter apostrophe inside a word; a semicolon between the developer and
  > the verb; or a verb outside its list.

- The four classes R46-17's question named are there. "A verb outside its list" is added: the
  review measured `said yes to` and `picked` passing (IN46R6-01's list), and the noun clause does
  not cover them. No code changed. Disclosed beside IN46R6-02's.
- New test `test_the_packet_states_the_claim_sweep_limits`, the shape of the round-5 limits test:
  the statement is a line before the first section of the committed and the rendered packet,
  holds each of the nine `CLAIM_LIMIT_WORDS` and no decimal digit; without it, a problem.
  Load-bearing leg: `CLAIM_SWEEP_LIMITS` set to `PACKET_OPENING` makes the packet without the line
  pass; after `monkeypatch.undo()` the problem is back.

### Both new statements pass every sweep

Each holds 0 decimal digits and 0 non-ASCII characters. In memory, the number sweep, the ruling
sweep (`ruling_text_problems`, with CLAUDE.md at the opening commit) and `RULING_CLAIM_RE` give
`[]` on each (`fix-r6\probe_limits.py`). On the re-rendered packet,
`test_the_committed_packet_passes_every_sweep` (number, ruling, words, agent-text and assessment
sweeps) and `test_every_round_four_claim_form_is_caught` pass, in every clone state below.

## The state sequence in a scratch clone

- **Clone.** One pass, a fresh `git clone --shared --no-checkout` of b779935753 (the final fix
  commit) under `scratchpad\fix-r6\clone`. Settings: `core.longpaths true`, `core.autocrlf
  false`. The `origin` remote was removed (`git remote -v` count 0, also at cleanup).
- **Dirty state mirrored for S13**, by explicit paths only: the 9 ` M` files, including
  `CLAUDE.md` (`0555b210...3ee2`) and `tests/demo3_run_request_draft.py` (`124adcc7...2e05`), and
  the untracked entries under `src`, `tests` and `schemas`. Porcelain count: 26.
- **Interpreter.** This repository's venv, through a junction. `PYTHONPATH` pointed at the
  clone's `src`; all 22 runs logged `hayes_verify` resolving to the clone's `src`.
- **Runs.** One pytest process at a time, each `-q --tb=short -p tests.aa4_suite_netblock`.
  "Both" is both Phase 46 files in one process (63 + 50 = 113 tests); "+pins" adds 46-08's two
  transport pins.
- **The mirror after switches.** After every switch to a branch at L, `CLAUDE.md` and the draft
  were copied from this repository by bytes and `44-VERIFICATION.md` was written back from its
  blob. Every mirror line logged `0555b210...`, both swap paths ` M`, and porcelain 26.
- **Records.** Every record is synthetic, written by `apply_answers` from `_base_answers()`, and
  existed only in the clone.
- **46-07 as its plan commits it.** Task 1 commits `tests/suite_estimates.json` (the two Phase 46
  rows only, set to this round's lines `63 passed in 68.08s (0:01:08)` and
  `50 passed in 265.75s (0:04:25)`) and its ledger section together. Task 2 commits its ledger
  section. Then `46-07-SUMMARY.md` is committed with appends to STATE.md, ROADMAP.md and
  REQUIREMENTS.md; that commit is K.
- **Cleanup.** The junction was removed with `rmdir`, the repository venv checked
  (`repo venv ok 3.12.10`), and the clone deleted. `%TEMP%` held no `v6t-*` and no `v6-frozen-*`
  entry afterwards.
- Driver, sim and outputs: `scratchpad\fix-r6\driver.sh`, `sim.py` (adds mode `rename_other`),
  `summary.txt` and `seq-*.txt`, adapted from the round-6 reviewer's.

| Step | State in the clone (at b779935753) | Porcelain | Result (pytest's final line) |
|------|-------------------------------------|-----------|------------------------------|
| A | before K: b779935753, unchanged; Both | 26 | `113 passed in 322.33s (0:05:22)` |
| 07a | 46-07 Task 1: ca5c61f4 (estimates + ledger); Both | 26 | `113 passed in 306.55s (0:05:06)` |
| 07b | 46-07 Task 2: 213f4ab1 (ledger); Both | 26 | `113 passed in 317.19s (0:05:17)` |
| 07c | 46-07 SUMMARY + STATE, ROADMAP, REQUIREMENTS: 36fa26dc (= K); Both | 26 | `113 passed in 310.61s (0:05:10)` |
| B | K line on disk, uncommitted. Task 1 verify printed `([], 'NOT_PERFORMED', True, 13, True)`; step 2 printed `EXIT=0` and ` M tests/demo3_run_request_draft.py`. Both+pins | 27 | `115 passed in 290.92s (0:04:50)` |
| L, no R | L 49e62fa1 (ledger alone, on K). `K..HEAD` files: the ledger only; `K..T` `0`. Both | 26 | `113 passed in 288.59s (0:04:48)` |
| R | R 2706c2e0 (record alone, one parent L, every call answered, dated 2026-11-01). 0 CR; `git diff --quiet HEAD -- $REC` and `K HEAD -- src` both `EXIT=0`. Both+pins | 26 | `115 passed in 286.24s (0:04:46)` |
| past R (D) | on R: 46-08-SUMMARY.md; S (a new 45 rulings file, appends to 45-VERIFICATION.md, 45-CONTEXT.md, STATE.md and the ledger, a new schema); U (the developer's swap committed); T (a comment-only line in `run_service_lifecycle.py`), e158509b; plus an uncommitted edit of 44-VERIFICATION.md. Both | 25 | `113 passed in 281.52s (0:04:41)` |
| E | D, then V 3a738673: `REFUSAL_CODES`, `STATES` and `STOP_CODES` each +1, `EXIT_ARGUMENTS_REFUSED = 36`, one more flag-table match. Both | 25 | `113 passed in 287.11s (0:04:47)` |
| E2 | D, then V2 afca1ef0: `REFUSAL_CODES = REFUSAL_CODES[:-1]`. Both | 25 | `113 passed in 282.44s (0:04:42)` |
| E3 | D, then V3 ecac05e0: `HALT_CODES = STOP_CODES`, `del STOP_CODES`. Both | 25 | `113 passed in 278.91s (0:04:38)` (round 6: `1 failed`) |
| E3b | D, then V3b 921dfa11: `APPLICABILITY_FILE_REFUSALS = APPLICABILITY_FILE_CODES`, `del APPLICABILITY_FILE_CODES` in `run_service_entry.py` (a FIG line and a derived block cite it; no other src module reads it). Both | 25 | `113 passed in 274.26s (0:04:34)` |
| E4 | D, then V4 4684cb6f: `LIFECYCLE_STATES = STATES`, `del STATES`, and its two src readers (`run_service_chain.py`, `run_service_recovery.py`) updated. Both | 25 | `113 passed in 279.02s (0:04:39)` (round 6: `1 failed`) |
| F (measured) | D, with V's four appends uncommitted. Both. Reverted by bytes from HEAD afterwards. | 29 | `113 passed in 283.89s (0:04:43)` (round 6: `1 failed`, IN46R5-02) |
| decline + SUMMARY | a branch at L, mirror restored; `46-08-SUMMARY.md` (NOT PERFORMED, a test input) committed alone, 4271e80d. Both | 26 | `113 passed in 293.05s (0:04:53)` |
| decline + STATE | then `.planning/STATE.md` committed alone, 64df30f2. Both | 26 | `113 passed in 299.83s (0:04:59)` |
| R dated 2026-01-01 | a branch at L; R dated SYNTHETIC_PROVENANCE_DATE, a2942cd1; gate file | 26 | `1 failed, 62 passed in 65.09s (0:01:05)`: the record test. Refused. |
| R relayed | a branch at L; provenance `Relayed by a subagent on 2026-11-01.`, 916c9b77; gate file | 26 | `4 failed, 59 passed in 50.24s`. Refused. |
| R with agent prose | a branch at L; one agent sentence after an `**Option selected` line, 5a378a40; gate file | 26 | `4 failed, 59 passed in 48.99s`. Refused. |
| R malformed | a branch at L; one `**Question as asked:**` line removed, a4d09927; gate file | 26 | `4 failed, 59 passed in 49.65s`. Refused. |
| R after a SUMMARY | a branch at L; SUMMARY committed, then R on it, 98025d2a; gate file | 26 | `4 failed, 59 passed in 49.59s`. Refused. |
| R crowded with STATE | a branch at L; the record and STATE.md in one commit, 05c5a3b0; gate file | 26 | `4 failed, 59 passed in 51.45s`. Refused. |

In the refused rows:

- **The record rows** (relayed, agent prose, malformed) fail
  `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` and the three rehearsals that run
  it: `test_the_k_and_r_tests_hold_over_a_ruled_head`,
  `test_the_k_and_r_tests_hold_after_a_decline` and `test_the_decline_rehearsal_is_load_bearing`.
- **The placement rows** (after a SUMMARY, crowded) fail
  `test_the_ruling_commit_follows_the_freeze_ledger_commit` and the same three rehearsals.
- **The 2026-01-01 row** fails the record test alone.

**The passed counts match.** B and R both read 115 (113 plus the two pins), as 46-08 Task 2
requires. Every other non-refused state reads 113 passed, 0 failed.

**Row F, as measured.** With WR46R6-02's plant, an uncommitted later edit of the four cited
modules after R leaves both files green. IN46R5-02 is therefore closed by measurement, not only
stated. Its fail-closed behaviour before K is unchanged, because the plant adds nothing before K.

**Not run.** As in rounds 5 and 6, 46-07 Task 2's 1.5 to 2-hour phase-gate pass was not run.

## Checks held after every commit

- The porcelain count was 268 (N0).
- `git show --name-status --format= HEAD` listed exactly the finding's files:
  - ec94e87ee6: the ledger, `tests/test_v6_closing_packet.py`, `tests/v6_closing_packet.py`;
  - 69b092ae0d: the ledger, `tests/test_v6_closing_packet.py`;
  - 1332fdb906 and b779935753: the ledger, the packet, both test-module files.
- No commit message contained a tracking-helper string.
- Lint and shape, on the edited files only:
  - `ruff check` passed;
  - `_reach_offenders` gave `{}`;
  - the widest line was 100 columns;
  - no edited Python file held a tab, a CR or a non-ASCII byte. The Edit tool wrote no literal
    non-ASCII character this round (each file's non-ASCII byte count was checked: 0).
- `46-CHECKPOINT-CLOSING-GATE.md` is byte-unchanged (`a6f7e0a3...0515`) and still the unruled
  skeleton. The ledger holds no `**Freeze commit K:**` line.
- `git diff --quiet e5e1fb6006 HEAD -- src schemas CLAUDE.md .gitignore pyproject.toml` printed
  `EXIT=0`.
- S13 held:
  - `CLAUDE.md` is `0555b210...3ee2`;
  - the draft is `124adcc7...2e05`;
  - both still read ` M`;
  - `git diff --quiet ba327723bc HEAD -- CLAUDE.md` printed `EXIT=0`.
- **Guard and runtime.** No command was denied.

## Final runs

As the brief directs, this file is committed last. The final runs, one file at a time at the
last fix commit's code, follow that commit and are reported to the orchestrator, not here.

---

_Fixed: 2026-11-03_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 6_
