---
phase: 46-closing-gate-review-packet-blocking-ruling
reviewed: 2026-11-03T18:00:00Z
round: 7
depth: deep
head: 51e3576f3e
files_reviewed: 7
files_reviewed_list:
  - tests/v6_closing_gate.py
  - tests/test_v6_closing_gate.py
  - tests/v6_closing_packet.py
  - tests/test_v6_closing_packet.py
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-07-PLAN.md
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-08-PLAN.md
findings:
  critical: 0
  warning: 2
  info: 2
  total: 4
status: issues_found
---

# Phase 46: Code Review Report, round 7

**Reviewed:** 2026-11-03, HEAD 51e3576f3e
**Depth:** deep. I read the round-6 fix diff (`git diff e5e1fb6006 51e3576f3e`) and every function
it calls in both helper modules and both test files. I traced the new code against 46-07-PLAN.md,
46-08-PLAN.md and 46-01 section Standing rules. I then ran the 46-07 and 46-08 sequences, both
outcomes, in a fresh scratch clone of HEAD.
**Files Reviewed:** 7
**Status:** issues_found

## Summary

I measured every figure below myself with `./.venv/Scripts/python.exe`. I did not edit, stage or
commit anything in the repository. The porcelain count was 268 before this file, and HEAD is still
51e3576f3e. The scratch outputs are in the session scratchpad under `review-r7\`: `summary.txt`,
`seq-*.txt`, `probe_r7.txt` and `probe-*.txt`.

**No Critical.** No 46-07 or 46-08 step fails, and nothing lets a wrong, stale or agent-authored
record or packet value pass. Specifically:

- every Phase 46 test reads 0 failed in every state the brief names;
- every refused R is still refused;
- the packet on disk equals its blob at HEAD and the renderer's output (sha256
  `417407f1...b44e`, 0 CR).

**Round 6 is closed.** All four round-6 findings are closed at HEAD, and IN46R5-02 with them. The
new code (`_py_attribute`, the LocatorError path, `_bound_plant`) adds no red in any state.

**What is left.** Both Warnings concern the accuracy of the two new packet statements, which is
what the developer reads at the gate:

- **WR46R7-01.** `NUMBER_SWEEP_LIMITS` sets its own convention ("N for a digit"), and under that
  convention it understates five of the ten shapes. `Phase 13`, `R13-14` and this phase's own review
  id shape all pass the sweep, but the statement does not cover them.
- **WR46R7-02.** `CLAIM_SWEEP_LIMITS` reads as the list of what the claim sweep misses. It leaves
  out the widest gap measured: a claim whose subject is not the word "developer".
  `You accepted the service.` passes every sweep.

The two Info items are about the reach of `_bound_plant` from K on.

**Why the Warnings are not Critical.** Every figure in the packet still traces to its source and
passes every sweep. No planned step adds agent-prepared text before K. The defect is in two
disclosure lines about what the sweeps can catch, not in any value, record or ruling. Earlier
rounds rated disclosure defects as Info (IN46R5-04, IN46R6-01, IN46R6-02). These two are rated
Warning because the text is now on the packet and is measurably false or incomplete.

## Round-6 findings: closure at HEAD

| Id | Round-6 scenario, re-run at HEAD | Verdict |
|----|----------------------------------|---------|
| WR46R6-01 | **E3** (a later rename of `STOP_CODES`, committed after R): `113 passed in 277.43s (0:04:37)`, where round 6 read `1 failed`. **E3b** (`APPLICABILITY_FILE_CODES`, in another module): `113 passed in 302.90s (0:05:02)`. `_py_attribute` raises `LocatorError`, and all three callers' `except` tuples already catch it. In the renderer (`fig_line`, `derived_block`) the error is raised, not reported, which is correct for a write. `hasattr` catches only `AttributeError`. A module `__getattr__` that raises `AttributeError` also gives the `LocatorError` (`probe_r7.txt`). A changed type is caught as well: `len()` of a non-sized value raises `TypeError`, which `_fig_problems` catches, and a non-list derived value is a `LocatorError` (`derived_items`). | **Closed** |
| WR46R6-02 | **E4** (a later rename of `STATES`, with both src readers updated): `113 passed in 301.00s (0:05:01)`, where round 6 read `1 failed`. | **Closed.** The plant's reach from K on: IN46R7-01. |
| IN46R5-02 (with WR46R6-02) | **F** (V's four appends left uncommitted after R): `113 passed in 300.86s (0:05:00)`, where round 6 read `1 failed`. The before-K "differs from HEAD" check reads through `p.working_bytes` (`head_binding_problem` -> `content_id` -> `_working_blob_id`, `v6_closing_packet.py:210-218, 252-302`), so the planted bytes reach it. **Before K the fail-closed behaviour is kept:** in the new row **Apre** (V's four appends uncommitted at A, before K) the result is `11 failed, 102 passed in 235.79s (0:03:55)`, and `test_py_and_gate_values_are_bound_to_this_repository` is among the 11. | **Closed for the four src modules.** The gate file is not covered: IN46R7-02. |
| IN46R6-01 | `CLAIM_SWEEP_LIMITS` is line 13 of the packet, before its first section. It holds 0 digits and 0 non-ASCII characters. The number, ruling, claim and assessment sweeps all give `[]` on it. Each of its five clauses is true as measured: every stated form gives `[]` from the full agent-text sweep (`probe_r7.txt`). The fixer's added clause, "a verb outside its list", is also true: `The developer picked Accept as built.` gives `[]`. | **Closed as ruled (R46-17).** The statement is incomplete: WR46R7-02. |
| IN46R6-02 | `NUMBER_SWEEP_LIMITS` is line 11 of the packet. It holds 0 digits, 0 non-ASCII characters and passes every sweep. It now names one phrase per `ID_SHAPES` entry. | **Closed as ruled (R46-17).** Five phrases are inaccurate: WR46R7-01. |

## The sequence in a scratch clone

**Setup.**

- Clone: `git clone --shared --no-checkout` of this repository into `review-r7\clone`, local only.
  Settings: `core.longpaths true` and `core.autocrlf false`. The `origin` remote was removed
  (`git remote -v` count 0, also at cleanup), then 51e3576f3e was checked out.
- Dirty state mirrored for S13, by explicit paths only:
  - the 9 ` M` files, including `CLAUDE.md` (`0555b210...3ee2`) and
    `tests/demo3_run_request_draft.py` (`124adcc7...2e05`);
  - the untracked files under `src`, `tests` and `schemas`.
  - Porcelain count: 26.
- Interpreter: this repository's venv, through a junction. `PYTHONPATH` pointed at the clone's
  `src`, and all 23 runs logged `hayes_verify` resolving there.
- Runs: one pytest process at a time, each `-q --tb=short -p tests.aa4_suite_netblock`. "Both" means
  the two Phase 46 files (63 + 50 = 113 tests); "+pins" adds 46-08's two transport pins.
- **The mirror after switches.** After every switch to a branch at L, `CLAUDE.md` and the draft
  were copied from this repository by bytes, and `44-VERIFICATION.md` was written back from its
  blob. Every mirror line logged `0555b210...`, both swap paths ` M`, and porcelain 26.
- Records: every record is synthetic, written by `apply_answers` from `_base_answers()`, and
  existed only in the clone.
- Estimate rows: 46-07 Task 1 step 4 was simulated with the round-6 fixer's final single-file lines
  as inputs. No Phase 46 test reads those rows.
- Cleanup: the junction was removed with `rmdir`, the repository venv was checked (`repo venv ok
  3.12.10`), and the clone was deleted. Afterwards `%TEMP%` held no `v6t-*` and no `v6-frozen-*`
  entry.

**46-07, as its plan commits it.**

- Task 1 commits `tests/suite_estimates.json` (the two Phase 46 rows only) and its ledger section
  together.
- Task 2 commits its ledger section.
- The orchestrator then commits `46-07-SUMMARY.md` with appends to STATE.md, ROADMAP.md and
  REQUIREMENTS.md. That commit is K.

| Step | State in the clone | Porcelain | Result (pytest's final line) |
|------|--------------------|-----------|------------------------------|
| A | before K: 51e3576f3e, unchanged; Both | 26 | `113 passed in 336.00s (0:05:35)` |
| Apre (extra) | A, with V's four src appends uncommitted (before K); Both. Reverted by bytes from HEAD afterwards (porcelain 26) | 30 | `11 failed, 102 passed in 235.79s (0:03:55)`: fails closed, as intended |
| 07a | 46-07 Task 1: 51f4ef5f (estimates + ledger); Both | 26 | `113 passed in 323.55s (0:05:23)` |
| 07b | 46-07 Task 2: 5010326b (ledger); Both | 26 | `113 passed in 2532.27s (0:42:12)` (the slow run was the host, see below) |
| 07c | 46-07 SUMMARY + STATE, ROADMAP, REQUIREMENTS: b797573a (= K); Both | 26 | `113 passed in 318.66s (0:05:18)` |
| B | K line on disk, uncommitted. Task 1 verify printed `([], 'NOT_PERFORMED', True, 13, True)`. Step 2 printed `EXIT=0` and ` M tests/demo3_run_request_draft.py`. Both+pins | 27 | `115 passed in 281.00s (0:04:40)` |
| L, no R | L 6232d0d2 (ledger alone, on K). `K..HEAD` files: the ledger only; `K..T` `0`. Both | 26 | `113 passed in 284.86s (0:04:44)` |
| R | R dfaf3485 (record alone, one parent L, every call answered, dated 2026-11-01). The record has 0 CRs; `git diff --quiet HEAD -- $REC` and `K HEAD -- src` both printed `EXIT=0`. Both+pins | 26 | `115 passed in 290.75s (0:04:50)` |
| past R (D) | on R, these commits, then one uncommitted edit:<br>- 46-08-SUMMARY.md;<br>- S: a new 45 rulings file, appends to 45-VERIFICATION.md, 45-CONTEXT.md, STATE.md and the ledger, and a new schema;<br>- U: the developer's swap committed;<br>- T: a comment-only line in `run_service_lifecycle.py` (d7e08476);<br>- plus an uncommitted edit of 44-VERIFICATION.md.<br>Both | 25 | `113 passed in 281.27s (0:04:41)` |
| E | D, then V 72960706: `REFUSAL_CODES`, `STATES` and `STOP_CODES` each +1, `EXIT_ARGUMENTS_REFUSED = 36`, one more flag-table match. Both | 25 | `113 passed in 279.71s (0:04:39)` |
| E2 | D, then V2 606244fd: `REFUSAL_CODES = REFUSAL_CODES[:-1]`. Both | 25 | `113 passed in 287.26s (0:04:47)` |
| E3 | D, then V3 13debe75: `HALT_CODES = STOP_CODES`, `del STOP_CODES`. Both | 25 | `113 passed in 277.43s (0:04:37)` |
| E3b | D, then V3b 8348995e: `APPLICABILITY_FILE_REFUSALS = APPLICABILITY_FILE_CODES`, `del APPLICABILITY_FILE_CODES` in `run_service_entry.py`. Both | 25 | `113 passed in 302.90s (0:05:02)` |
| E4 | D, then V4 8d98f59b: `LIFECYCLE_STATES = STATES`, `del STATES`, and its two src readers updated. Both | 25 | `113 passed in 301.00s (0:05:01)` |
| F | D, with V's four appends uncommitted. Both. Reverted by bytes from HEAD afterwards. | 29 | `113 passed in 300.86s (0:05:00)` |
| decline + SUMMARY | a branch at L, mirror restored; `46-08-SUMMARY.md` (NOT PERFORMED, a test input) committed alone, 96dc9f29. Both | 26 | `113 passed in 327.58s (0:05:27)` |
| decline + STATE | then `.planning/STATE.md` committed alone, 84ca4c05. Both | 26 | `113 passed in 321.79s (0:05:21)` |
| R dated 2026-01-01 | a branch at L; R dated SYNTHETIC_PROVENANCE_DATE, b44755cd; gate file | 26 | `1 failed, 62 passed in 72.06s (0:01:12)`: the record test. Refused. |
| R relayed | a branch at L; provenance `Relayed by a subagent on 2026-11-01.`, 2ffb0c34; gate file | 26 | `4 failed, 59 passed in 61.03s (0:01:01)`. Refused. |
| R with agent prose | a branch at L; one agent sentence after an `**Option selected` line, b6f10784; gate file | 26 | `4 failed, 59 passed in 58.35s`. Refused. |
| R malformed | a branch at L; one `**Question as asked:**` line removed, c833307a; gate file | 26 | `4 failed, 59 passed in 58.75s`. Refused. |
| R after a SUMMARY | a branch at L; SUMMARY committed (358b12a5), then R on it, 725af64c; gate file | 26 | `4 failed, 59 passed in 59.16s`. Refused. |
| R crowded with STATE | a branch at L; the record and STATE.md in one commit, 4ced791e; gate file | 26 | `4 failed, 59 passed in 57.66s`. Refused. |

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

**Not measured.** Two further rename rows were attempted after the sequence:

- E3c, a rename of `AUTHORIZATION_REFUSAL_CODES`;
- E3d, a rename of `EXIT_STORE_REFUSED`.

Neither was measured. My extra driver's `git switch` to D was refused, because the mirrored
` M` swap paths differ from D, where U had committed them. So both commits landed on the
crowded-R branch instead. Their results (`4 failed`, the crowded row's four, and `5 failed`) are
not evidence for those states. The fifth failure was `GitReadError: cat-file commit d400aede...
failed` on an object that exists, during host memory pressure. Claude Code then stopped the
background shell for low memory. I did not restart it. WR46R6-01's class is covered by E3 and E3b,
and by `test_a_cited_name_its_module_lacks_is_a_problem`, which deletes all 18 names in memory.

**Not run.** As in rounds 5 and 6, I did not run 46-07 Task 2's 1.5 to 2-hour phase-gate pass. The
07b run's 42 minutes is the same 113 tests that took about 5 minutes in every other row. It was
measured during the host memory pressure noted above, not a test regression.

## Warnings

### WR46R7-01: `NUMBER_SWEEP_LIMITS` understates five of the ten id shapes under its own "N for a digit" convention

**File:**
- `tests/v6_closing_packet.py:1519-1524`: the added sentence;
- `tests/v6_closing_packet.py:1273-1284`: `ID_SHAPES`;
- `tests/test_v6_closing_packet.py:201-212, 219-231`: `ID_SHAPE_WORDS` and its test, which pin
  the phrases;
- packet line 11.

**Issue:** The sentence defines its notation: "with N for a digit and L for a capital letter". Read
that way, five phrases are narrower than the regex they name. Every row below gives `[]` from
`unmeasured_number_problems` (`probe_r7.txt`):

| Stated | Regex at HEAD | Passes the sweep, not covered by the statement |
|--------|---------------|-------------------------------------------------|
| `Phase N` | `Phase [0-9]{1,2}` | `Phase 13`, which is R46-17's own example |
| `vN.N` | `v[0-9]+\.[0-9]+` | `v13.145` |
| `T-N-N` | `T-[0-9]{1,2}-[0-9]{1,3}[a-z]?` | `T-13-145a` |
| `DNN-NN or RNN-NNN` | `[DR][0-9]{2}-[0-9]{2,3}` | `D13-145`, and `R13-14`, the shape of every R46 ruling id |
| `DEMO-N` | `DEMO-[0-9]+[A-Z]?` | `DEMO-123X` |

Two more inaccuracies:

- **The review id example is the wrong shape.** It is named "the review id shape LLNNLNN-NN".
  This phase's review ids, for example the CR46R7 shape, are LLNNLN-NN. Both pass.
- **"ending in a hyphen and a number" misses an optional capital.** The regex is
  `-[A-Z]?[0-9]{1,2}`, so `AB13-X4` passes. In the other direction, it overstates:
  `AB13-145` is caught.

The sentence also presents its list as complete ("The listed id shapes ... are:"). But
`HEADING_SHAPES` (`v6_closing_packet.py:1310-1314`) removes more on heading lines: `## Call 9` and
`## Phases 13-14 closed` both give `[]`.

The test cannot see any of this. `test_the_number_sweep_limits_name_every_id_shape` checks only
two things: each pinned phrase occurs, and there are as many phrases as `ID_SHAPES` entries. So it
pins the inaccurate phrases as they are.

**Failure scenario:** The developer reads at the gate that the sweep skips `Phase N` and
`RNN-NNN` tokens, and so takes `Phase 13` or `R46-17`-shaped tokens as swept. A renderer line such
as "Closed in Phase 13." or "R13-14 holds." would carry a digit past the sweep that the stated
limits say it does not skip. At HEAD no such line holds a planted figure: the packet passes the
sweep. The defect is in the disclosure, and it reaches the developer through the frozen packet.

**Fix (before K; changes the packet, so stage, re-run `write_packet()`, commit together):**

- Describe each shape by its real widths, in words, so that the sentence still holds no digit.
  For example: "Phase and one or two digits; v, digits, a dot and digits; T, a hyphen, one or two
  digits, a hyphen, one to three digits and an optional small letter; D or R, two digits, a hyphen
  and two or three digits; DEMO, a hyphen, digits and an optional capital; ... ending in a hyphen,
  an optional capital and one or two digits, such as LLNN-NN, LLNN-LL-NN or the review id shape
  LLNNLN-NN".
- Add one clause for the heading shapes (a call number, a phase range).
- Update `ID_SHAPE_WORDS` to match. This is a Phase 46 pin before K, so it is not an S12 stop.
- Optionally add a planted leg that checks each phrase against its regex, so that a later widening
  of a regex goes red.

### WR46R7-02: `CLAIM_SWEEP_LIMITS` leaves out the widest measured gap, a claim whose subject is not "developer"

**File:**
- `tests/v6_closing_packet.py:1527-1532`: `CLAIM_SWEEP_LIMITS`;
- `tests/v6_closing_packet.py:1430-1439`: `_SENTENCE_GAP` and `RULING_CLAIM_RE`;
- `tests/test_v6_closing_packet.py:236-262`: `CLAIM_LIMIT_WORDS` and its test;
- packet line 13.

**Issue:** The statement reads as the list of what the claim sweep misses. Each of these passes the
full agent-text sweep (number, ruling, claim and assessment; `[]` in `probe_r7.txt`), and none
falls under any stated clause:

- **another subject:** `You accepted the service.`, `The owner accepted the service.`,
  `The user approved Accept as built.`;
- **distance:** more than 60 characters between "developer" and the verb
  (`The developer, having read every section of this packet with care over several days, accepted
  the service.`), or more than 20 between a passive verb and "by"
  (`Accepted as built, after a long and careful review of every section, by the developer.`);
- **order:** the verb before the developer without "by" (`Accepted as built, the developer said.`,
  `Accepted as built: the developer.`);
- **a full stop between them:** `A note from the developer. Accepted as built.` The statement
  names only the semicolon;
- **other characters inside a word:** the acute accent U+00B4, the fullwidth apostrophe U+FF07 or
  the prime U+2032 as an apostrophe; a zero-width space U+200B, a word joiner U+2060 or a ZWJ U+200D
  inside the verb; a Cyrillic letter U+0435 inside the verb. The statement names only the soft
  hyphen and U+02BC.

The second-person form matters most. The packet is addressed to the developer, and "You ..." is
the natural way to misstate a ruling to them.

**Failure scenario:** A renderer edit before K adds `You accepted this in R46-12.` to an
agent-prepared section. `test_the_committed_packet_passes_every_sweep` passes, and the packet's own
statement of the sweep's limits does not warn the developer that such a claim is unchecked. No such
edit is planned, which is why this is a Warning and not a Critical.

**Fix (before K; R46-17 ruled "State the limits only", so the statement, not the pattern):**

- Add the measured classes to the statement in words, with no digit. For example: "...; a claim
  whose subject is not the word developer, such as you or the owner; a verb more than sixty
  characters after the developer, or before the developer without by; a full stop between them;
  or any other character, invisible or look-alike, inside a word."
- Add the new phrases to `CLAIM_LIMIT_WORDS`.
- If the orchestrator would rather widen `RULING_CLAIM_RE` to `you`, measure it first over
  `_claim_sweep_texts()` and `_all_texts()`. The pinned question texts address the developer, so
  any match there is an S12 stop.

## Info

### IN46R7-01: From K on, `_bound_plant` hides a shadowed in-process lifecycle module from the binding test

**File:** `tests/test_v6_closing_packet.py:1211-1225` (`_bound_plant`), `:1228-1261`

**Issue:** From K on, the plant replaces `PY_MODULES[LIFECYCLE_MODULE]` with a namespace. It sets
`__file__` to this repository's path and `STATES` to K's value. So the first and last legs check
the plant against itself. They no longer show that the imported lifecycle module is this
repository's file, which is the T-1-28 binding the test is named for.

I measured this in memory with `review-r7\plug\r7_probe.py`, which plants K as HEAD and then, before
the test runs, replaces the imported lifecycle module with a copy whose `__file__` is the sibling
worktree's:

- with the fix: `1 passed`;
- with the round-5 setup (`-old`): `1 failed`, with the `_bound_problem` `LocatorError`;
- before K (`-prek`): `1 failed`. The fixer's choice to plant nothing before K keeps the check
  where it matters.

**Why Info, not Warning:** From K on, no packet value is read from the in-process module. The
values come from K's tree in an isolated subprocess, and `_k_binding_problems` binds that. The
test's shadow and disarm legs still prove `_bound_problem` works. So no wrong value can pass. What
is lost is a claim the docstring still makes for every state.

**Fix:** State it in the docstring: "from K on this test proves `_bound_problem`'s logic only; the
K route's binding is `test_k_values_are_bound_to_ks_own_tree`'s". No code change is needed.

### IN46R7-02: From K on, an uncommitted edit of `tests/v6_closing_gate.py` still turns the binding test red

**File:** `tests/test_v6_closing_packet.py:1249-1252` (the gate leg), `:1211-1225`

**Issue:** The plant covers only `LIFECYCLE_PATH`. The gate leg still reads the live `g` and the
working bytes of `tests/v6_closing_gate.py` on the before-K path. So `head_binding_problem` fires
when that file differs from HEAD.

Measured in memory with the same plugin (K planted as HEAD, the gate file's working bytes read as
HEAD's plus one comment line): `1 failed`, `AssertionError: assert ['derived ITE...rs from HEAD'] ==
[]` at `:1252`, with or without the fix. The fix record's statement that IN46R5-02 is "closed by
measurement" holds for the four src modules that row F edits, not for the gate file.

**Why Info:** the gate file is Phase 46's own surface, so a later edit of it is already an edit of
a Phase 46 file. The red clears on commit, as IN46R5-02 did.

**Fix:** Either plant `GATE_PATH`'s HEAD bytes in `_bound_plant` the same way, from K on only, or
scope the "closed" wording to the four src modules wherever IN46R5-02's closure is carried forward.

## Not raised

- **`_py_attribute`'s docstring** says "every caller turns into a problem". The two renderers
  (`fig_line`, `derived_block`) raise it instead, which is correct for a write.
- **A gate-module rename** (`GATE_NAMES`, `gate_value`'s bare `getattr`) would raise
  `AttributeError` past `block_problems`. But `g.ITEM_IDS` is read when `v6_closing_packet` is
  imported (`HEADING_SHAPES`), so such a rename fails every Phase 46 test at import. That is the
  same as a module rename, and outside WR46R6-01's class.
- **The new statements and the other sweeps.** "approval" and "sign-off" pass the v4.1
  approval-word and hygiene sweeps: `test_the_committed_packet_passes_every_sweep` is green in every
  state above.
- **46-07 Task 1's `NEWEST` assertion** reads this file: one line matches `^  critical: `, and it
  reads `  critical: 0`.

---

_Reviewed: 2026-11-03_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
_Round: 7_
