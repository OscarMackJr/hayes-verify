---
phase: 46-closing-gate-review-packet-blocking-ruling
fixed_at: 2026-11-02
review_path: .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-R5.md
iteration: 5
fix_scope: R46-14 (WR46R5-01, WR46R5-02) and R46-15 (IN46R5-01, IN46R5-03, IN46R5-04 where cheap; IN46R5-02 stated only, as directed)
findings_in_scope: 6
fixed: 5
skipped: 1
status: partial
base: f40e92a821
head_before_this_file: 24213d3732
---

# Phase 46: Code Review Fix Report, round 5

**Source review:** `46-REVIEW-R5.md` (round 5, committed at 41ed50b38a).
**Rulings:** R46-14 and R46-15, as recorded verbatim in `46-RULINGS-EXECUTE.md`. This file
records what was changed. It is not a ruling, and it authors none.

**Summary:** 6 findings, 7 commits before this file.

- Both Warnings are fixed.
- Of the 4 Info items, 3 are fixed (IN46R5-01, IN46R5-03, IN46R5-04). IN46R5-02 is stated only,
  as the brief directs; that is the one "skipped" in the frontmatter.
- Two extra commits are disclosed below:
  - a fix-up of WR46R5-01, found by the clone sequence (row E3);
  - a ledger-only follow-up of IN46R5-04, needed because its re-rendered packet can pass the gate
    file's on-disk check only once committed.
- This file is committed last. R46-14 says a short round 6 follows these fixes.

Each new check has a RED: a test failing on its own assertion, against the code before the fix
or with the rule absent. Each also has an in-memory load-bearing leg through the `monkeypatch`
fixture parameter. None is an ImportError. Three REDs differ from that shape, and each is
disclosed with its id below:

- WR46R5-01's rename leg: its RED is the defect's own `AttributeError`;
- WR46R5-01's fix-up: its RED is a clone row, the same `AttributeError`;
- IN46R5-01: its RED was observed on a first draft of the test.

The RED and GREEN lines are verbatim in `46-RED-OBSERVATIONS.md`. It was only appended to
(344 lines added, 0 removed), and it holds no carriage return and no `**Freeze commit K:**`
line.

## Disposition by id

| Id | Disposition | Commit | RED | GREEN (packet file; gate file) |
|----|-------------|--------|-----|-------|
| WR46R5-01 | fixed | a01597175c, fix-up 24213d3732 | `1 failed, 1 passed in 8.37s` (`assert 21 != 21`, in-memory removal); `1 failed in 0.77s` (new assertion); rename leg `1 failed in 4.48s` (`AttributeError`); fix-up: clone pass 1 row E3, `AttributeError: STOP_CODES` | `43 passed in 236.53s (0:03:56)`; `63 passed in 68.60s (0:01:08)`; fix-up `47 passed in 253.87s (0:04:13)`; `63 passed in 65.74s (0:01:05)` |
| WR46R5-02 | fixed (the review's candidate pattern, measured) | a508de8d60 | `1 failed in 0.71s`; each of the 10 new forms `[]` in memory | `44 passed in 267.59s (0:04:27)`; `63 passed in 77.14s (0:01:17)` |
| IN46R5-01 | fixed | 96f9005e27 | `1 failed in 3.75s` (`'raised UnicodeDecodeError' == '9'`); probe before and after | `45 passed in 292.82s (0:04:52)`; `63 passed in 73.74s (0:01:13)` |
| IN46R5-02 | stated only (below) | none | n/a | n/a |
| IN46R5-03 | fixed (plan text, line-neutral) | 46a81a7feb | n/a: no check; `--collect-only` 21/63 before, 23/63 after | n/a: no test reads the plan |
| IN46R5-04 | fixed (statement in the packet; CJK numerals swept) | 103f5ead4a, ledger follow-up 62fe4d86d0 | `2 failed in 0.94s` | at 103f5ead4a: `47 passed in 280.46s (0:04:40)`; `63 passed in 74.60s (0:01:14)` |

Every commit that touched `tests/v6_closing_packet.py` was handled in the same order: stage,
`write_packet()`, then commit. The packet bytes stayed `963a3155...1c4b` through WR46R5-01,
WR46R5-02 and IN46R5-01. IN46R5-04 changes them on purpose (`290fa945...dc8f`), and the
re-rendered packet is in that commit. The fix-up keeps `290fa945...dc8f`. No cited module was
edited.

## What changed, by id

### WR46R5-01: the later-value plant is K's value and one more

All changes are in `tests/test_v6_closing_packet.py`.

- `_later_shadow(alias)` builds each planted module from the values the routes check. Every name
  the service figures read (`SERVICE_COUNTS`, `SERVICE_EXITS`) and each planted name
  (`LATER_ITEMS`) comes through `_code_value`: K's value from K on, the import before K. The
  live module adds only its other upper-case names, read with `dir()`, which never raises.
- So the plant is always K's value and one more. A later removal can no longer make it equal K's
  value, and a later rename of a cited name no longer raises `AttributeError` in either test.
- `test_the_k_route_is_load_bearing` sets K before it plants. Its disarm leg now asserts
  `moved == SERVICE_FIGURES["refusal_codes"] + 1`.
- New leg in the same test: `terminal.STOP_CODES` deleted in memory
  (`monkeypatch.delattr(..., raising=False)` since the fix-up), as a later rename would leave it.
  The K route still gives `SERVICE_FIGURES`, and the import route reads the plant.
- **Phase 46 assertion changed (none older):** the disarm leg's
  `moved == len(request.REFUSAL_CODES) != SERVICE_FIGURES["refusal_codes"]`.
- **REDs.** In memory, by scratch pytest plugins that write no file:
  - `r5_live_removal` removes one refusal code from the imported module;
  - `r5_old_later` rebinds `_later_values` to the round-4 helper.

  RED 1 (round-4 code, removal): `assert 21 != 21`. RED 2 (new assertion, round-4 helper,
  removal): `assert 21 == (21 + 1)`. RED 3 (rename leg, round-4 helper) is the defect's own
  `AttributeError`, raised in the round-4 helper. It is not an assertion of the leg, and it is
  disclosed as such.
- **Fix-up 24213d3732.** Clone pass 1 (at 62fe4d86d0) added row E3, a committed later rename of
  `STOP_CODES` after R. That row found the round's own trap: the new rename leg called
  `monkeypatch.delattr(terminal, "STOP_CODES")`, which raises once the name is really gone
  (`AttributeError: STOP_CODES`). It now passes `raising=False`. No assertion changed. The fixed
  file was checked in the clone at E3 before the commit, and the leg passed.
- **Clone proof (pass 2, at 24213d3732):** rows E (later addition), E2 (later removal) and E3
  (later rename of `STOP_CODES`), all committed after R. See the clone table.
- **What a later rename still breaks, measured at E3.** `test_a_later_code_edit_moves_no_k_value`
  (WR46R3-02) stays red after a committed rename of `STOP_CODES`. Its last leg pins the before-K
  renderer route, and the renderer's `_py_value` reads `terminal.STOP_CODES` from the live module
  (`tests/v6_closing_packet.py:618`). That is not one of the two tests WR46R5-01 names, and
  fixing it would mean changing the renderer. So it is stated as a limit here, as the brief allows,
  and not fixed. It is in the same class as IN46R5-02, and round 6 should weigh it.

### WR46R5-02: the ruling-claim pattern is no narrower than round 3's

The review's candidate pattern, with one addition the review asked for (the typographic
apostrophe). The module's compiled pattern was compared with the probed one and is equal.

- Verbs match in any case. `signed off` takes `\s+` between its words.
- The record's status token is kept out by the lookbehind ``(?<!`NOT YET )``, not by case.
- `_SENTENCE_GAP` is `(?:[^.;\n]|\.(?=\w)|\n(?!\s*\n))`: one line break (not a blank line) and a
  "." followed by a word character stay inside the sentence.
- `_POSSESSIVE` is `['\u2019]s`, written as an escape.

`test_every_round_five_claim_form_is_caught`:

- `CLAIM_FORM_PLANTS_R5`: ten forms, each reporting exactly its claim. Three are all capitals,
  three are broken across a line, three hold a "." inside the sentence, and one has a
  typographic apostrophe.
- `CLAIM_STOP_PLANTS`: a blank line, a full stop before a space and a semicolon end the sentence.
- `_narrowed_plants()`: every plant the round-3 pattern catches is also caught (all three plant
  sets), so a later narrowing goes red.
- Load-bearing legs: with the round-4 pattern restored, every new form gives `[]` and six plants
  are narrowed. With the lookbehind removed, the skeleton gives one match.

**Measured 0 matches with the fixed module**, in memory:

| Text set | Texts | Matches |
|----------|-------|---------|
| the committed packet's agent-prepared text | 1 | 0 |
| the pinned gate texts | 152 | 0 |
| the whole skeleton (holds `NOT YET RULED` 17 times) | 1 | 0 |
| the 13 rehearsed forms' agent-authored parts | 13 | 0 |
| their answer values | 322 | 0 |
| the agent-recorded quote bodies | 2 | 0 |
| the gate's option and question texts (`_all_texts()`) | 126 | 0 |

The first five sets are the ones `test_every_round_four_claim_form_is_caught` asserts, and it
reads the module's pattern, so the new pattern is held to them by test. All seven round-4 forms
and all seven round-3 forms still report exactly their claims.

### IN46R5-01: the K command route holds under a non-ASCII temp path

- `_k_command_output` passes `K_COMMAND_OPTIONS`, `-X utf8`, to its child. That is a
  command-line option, which `-I` does not ignore. The two JSON routes are unchanged.
- `test_the_k_command_route_holds_under_a_non_ascii_temp_path` runs the route with the temp root
  at `t\u00e9mp` and at `t\u00e9mp-\u65e5\u672c` (escapes in the source). Each root is made inside
  a system temp directory that the test removes. Whole-repository walkers read the repository's
  basetemp `.pytest-temp`, so nothing non-ASCII is left there.
- Load-bearing leg: with `K_COMMAND_OPTIONS` set to `()`, the route raises; after `undo()` it
  reproduces the value. The leg runs only where `locale.getencoding()` is not UTF-8, because
  there the option changes nothing. On this machine it is `cp1252`, so the leg runs.
- **The RED was observed on a first draft that used `tmp_path`.** That draft was moved to a system
  temp root before the commit. The assertion is unchanged, and the disarm leg reproduces the same
  failure in memory.
- **Probe**, before the fix and after it:

  | Temp root | Before | After |
  |-----------|--------|-------|
  | `t\u00e9mp` | `UnicodeDecodeError` in this file | `OK` |
  | `t\u00e9mp-\u65e5\u672c` | `CalledProcessError`; the child raised `UnicodeEncodeError` (`charmap`) | `OK` |

  Both JSON routes, the renderer's and this file's `_k_report`, printed `OK` under both roots,
  before and after.

### IN46R5-03: 46-07's rehearsal step selects both K and R hold rehearsals

`46-07-PLAN.md` Task 1 step 2 (line 92) and the T-46-61 row (line 182) now read
`-k "rehears or gate_fails or record_is_the_skeleton or k_and_r"`. `--collect-only` gives
`21/63 tests collected (42 deselected)` before and `23/63 tests collected (40 deselected)` after.
The two added nodes are `test_the_k_and_r_tests_hold_over_a_ruled_head` and
`test_the_k_and_r_tests_hold_after_a_decline`.

**Line shift: none.** `git diff --numstat` gives `2 2`. Lines 92 and 182 were changed in place,
by a byte replacement. The plan holds 189 lines before and after, with 0 carriage returns and
the same 10 non-ASCII bytes.

### IN46R5-04: the number sweep's limits are in the packet; CJK numerals are swept

- `NUMBER_SWEEP_LIMITS` is rendered after the opening statements, before the first section:

  > The number sweep over agent-prepared lines does not catch a number spelled out in words, a
  > number inside a token shaped like a listed id whether or not that id exists, or a Roman
  > numeral written in ASCII letters.

- `_holds_numeral` also reports a letter of category Lo that has a numeric value
  (`_has_numeric_value`). That is how the CJK numerals are coded, and the change is one helper
  and one clause. The rule is limited to Lo, so `NUMERAL_CATEGORIES` stays the only rule for No
  and Nl, and its existing disarm leg is unchanged. The packet's characters outside ASCII are
  U+00A7, U+00D7, U+0430 and U+2026, none of category Lo.
- Tests:
  - `test_the_packet_states_the_number_sweep_limits`, with a disarm leg on
    `NUMBER_SWEEP_LIMITS`;
  - `test_a_cjk_numeral_is_swept`, with a disarm leg on `_has_numeric_value`.
- The packet changed by one line and one blank line, and is in the same commit.
- **Ledger follow-up commit 62fe4d86d0.** The packet is re-rendered, so before the commit the
  gate file read `4 failed, 59 passed in 46.51s`. Every failure was the IN46R3-03 on-disk check
  (`46-REVIEW-PACKET.md: the copy on disk differs from its blob at HEAD`), directly or through
  the three rehearsals that run it. That check can pass only once the packet is committed. So:
  - both files were run at 103f5ead4a itself, and read `63 passed in 74.60s (0:01:14)` and
    `47 passed in 280.46s (0:04:40)`;
  - those lines were recorded in that ledger-only commit.

  The commit itself is not red.

## IN46R5-02: stated, not fixed

As ruled in R46-15 and directed by the brief, this item is stated only, and no code changed.

- `test_py_and_gate_values_are_bound_to_this_repository` pins the before-K path in every state.
  It sets `evaluation_commit` to `None`, even after K.
- On that path a cited module's working file must equal HEAD. So from K on, an uncommitted edit
  to `src/hayes_verify/run_service_lifecycle.py` turns that test red with
  `FIG planted_py: src/hayes_verify/run_service_lifecycle.py differs from HEAD`.
- The red clears once the edit is committed: review rows F and E, and this round's row E. It
  fails closed.
- **A related limit, by inspection (not measured).** The same test builds its shadow from the live
  `lifecycle.STATES` (`tests/test_v6_closing_packet.py:1155`). A later commit that renames
  `STATES` would therefore turn that one test red for good. Such a rename also needs an edit to
  `run_service_chain.py`, which reads `lifecycle.STATES` at import. This is the before-K pin, not
  the WR46R5-01 route, and it is not fixed.
- The round-4 residuals still stand:
  - renaming a whole run_service module breaks collection of both packet files;
  - the py FIG command text in the packet names the installed package.

## The state sequence in a scratch clone

- **Two passes.**
  - Pass 1 cloned 62fe4d86d0. Its row E3 found the WR46R5-01 fix-up. Its outputs are kept
    under `scratchpad\fix-r5\pass1\`.
  - Pass 2 cloned 24213d3732, the final fix commit, into a fresh clone. The table is pass 2.
- **Clone.** `git clone --shared --no-checkout` under `scratchpad\fix-r5\clone`. Settings:
  `core.longpaths true` and `core.autocrlf false`. The `origin` remote was removed.
- **Dirty state mirrored for S13**, by explicit paths only:
  - the 9 ` M` files, including `CLAUDE.md` (`0555b210...3ee2`) and
    `tests/demo3_run_request_draft.py` (`124adcc7...2e05`);
  - the 17 untracked entries under `src`, `tests` and `schemas`.
  - Porcelain count: 26.
- **Interpreter.** This repository's venv, through a junction removed at the end. `PYTHONPATH`
  pointed at the clone's `src`, and `hayes_verify` resolved there in every run.
- **Runs.** One pytest process at a time, each with `-p tests.aa4_suite_netblock`. "Both" is both
  Phase 46 files in one process; "+pins" adds 46-08's two transport pins.
- **Records.** Every record is synthetic, written by `apply_answers` from `_base_answers()`. It
  exists only in the clone, and the clone is removed.
- **The mirror after branch switches.** The review's pass-1 slip is avoided. After every switch
  to a branch at L, the mirror is restored by bytes:
  - `CLAUDE.md` and the draft are copied from this repository's working copies;
  - `44-VERIFICATION.md` is written back from its blob at HEAD.

  Each run logs its porcelain count and the two swap paths' status.
- **46-07 as its plan commits it.** Task 1 commits the two estimate rows and its ledger section
  together. The rows were set to this round's own final lines, `63 passed in 65.74s (0:01:05)` and
  `47 passed in 253.87s (0:04:13)`. Task 2 commits its ledger section. Then the orchestrator
  commits `46-07-SUMMARY.md` with appends to STATE.md, ROADMAP.md and REQUIREMENTS.md, and that
  commit is K.

| Step | State in the clone (pass 2, at 24213d3732) | Porcelain | Result (pytest's final line) |
|------|---------------------------------------------|-----------|------------------------------|
| A | before K: 24213d3732, unchanged; Both | 26 | `110 passed in 328.96s (0:05:28)` |
| 07a | 46-07 Task 1: 0d886909 (`tests/suite_estimates.json` + ledger); Both | 26 | `110 passed in 303.22s (0:05:03)` |
| 07b | 46-07 Task 2: e5054091 (ledger); Both | 26 | `110 passed in 312.92s (0:05:12)` |
| 07c | 46-07 SUMMARY + STATE, ROADMAP, REQUIREMENTS: f214c160 (= K); Both | 26 | `110 passed in 298.37s (0:04:58)` |
| B | K on disk, uncommitted. Task 1 verify printed `([], 'NOT_PERFORMED', True, 13, True)`. Step 2 printed `EXIT=0` and ` M tests/demo3_run_request_draft.py`. Both+pins | 27 | `112 passed in 268.44s (0:04:28)` |
| L, no R | L 16f2b791 (ledger alone, on K). `K..HEAD` files: the ledger only; `K..T` `0`. Both | 26 | `110 passed in 276.49s (0:04:36)` |
| R | R b5394ee4 (record alone, on L, every call answered, dated 2026-11-01). The record holds 0 CRs; `git diff --quiet HEAD -- $REC` and `K HEAD -- src` both printed `EXIT=0`. Both+pins | 26 | `112 passed in 280.59s (0:04:40)` |
| past R (D) | on R: 46-08-SUMMARY.md; S (a new 45 rulings file, appends to 45-VERIFICATION.md, 45-CONTEXT.md, STATE.md and the ledger, a new schema); U (the developer's swap committed); T (a comment-only line in `run_service_lifecycle.py`), b3525355; plus an uncommitted edit of 44-VERIFICATION.md. Both | 25 | `110 passed in 273.83s (0:04:33)` |
| E | D, then V 3b8f7bd6: `REFUSAL_CODES`, `STATES` and `STOP_CODES` each +1, `EXIT_ARGUMENTS_REFUSED = 36`, one more flag-table match. Both | 25 | `110 passed in 275.45s (0:04:35)` |
| E2 | D, then V2 244ae081: `REFUSAL_CODES = REFUSAL_CODES[:-1]`. Both | 25 | `110 passed in 273.05s (0:04:33)` |
| E3 (extra) | D, then V3 465330b5: `HALT_CODES = STOP_CODES`, `del STOP_CODES`. Both | 25 | `1 failed, 109 passed in 266.19s (0:04:26)`: `test_a_later_code_edit_moves_no_k_value` only, the stated limit |
| decline + SUMMARY | a branch at L, mirror restored; `46-08-SUMMARY.md` (NOT PERFORMED, a test input) committed alone, 8467bbad. Both | 26 | `110 passed in 284.17s (0:04:44)` |
| decline + STATE | then `.planning/STATE.md` committed alone, 7724a3bb. Both | 26 | `110 passed in 283.63s (0:04:43)` |
| R dated 2026-01-01 | a branch at L; R dated SYNTHETIC_PROVENANCE_DATE; gate file | 26 | `1 failed, 62 passed in 59.53s`: the record test. Refused. |
| R relayed | a branch at L; one provenance line `Relayed by a subagent on 2026-11-01.`; gate file | 26 | `4 failed, 59 passed in 51.17s`. Refused. |
| R with agent prose | a branch at L; one agent sentence after an `**Option selected` line; gate file | 26 | `4 failed, 59 passed in 48.57s`. Refused. |
| R malformed | a branch at L; one `**Question as asked:**` line removed; gate file | 26 | `4 failed, 59 passed in 49.34s`. Refused. |
| R after a SUMMARY | a branch at L; SUMMARY committed, then R on it; gate file | 26 | `4 failed, 59 passed in 51.34s`. Refused. |
| R crowded with STATE | a branch at L; the record and STATE.md in one commit; gate file | 26 | `4 failed, 59 passed in 46.23s`. Refused. |

"Both" is 110 tests: 63 in the gate file and 47 in the packet file. "+pins" adds the two
transport pins.

In the refused rows:

- **The record rows** (relayed, agent prose, malformed) fail:
  - `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`;
  - the three rehearsals that run it: `test_the_k_and_r_tests_hold_over_a_ruled_head`,
    `test_the_k_and_r_tests_hold_after_a_decline` and `test_the_decline_rehearsal_is_load_bearing`.
- **The placement rows** (after a SUMMARY, crowded) fail
  `test_the_ruling_commit_follows_the_freeze_ledger_commit` and the same three rehearsals.
- **The 2026-01-01 row** fails the record test alone.

Each refused R is refused by the gate file. Each record row was checked after its switch: the
mirror logged `0555b210...`, both swap paths ` M`, and porcelain 26.

**Pass 1 (at 62fe4d86d0)** gave the same results in every row but one. E3 read
`2 failed, 108 passed in 254.37s (0:04:14)`: the stated limit, and the rename-leg trap
the fix-up closed.

## Checks held after every commit

- The porcelain count was 268 (N0).
- `git show --name-status --format= HEAD` listed exactly the finding's files.
- No commit message contained a tracking-helper string.
- Lint and shape:
  - `ruff check` passed on the edited files only;
  - `_reach_offenders` gave `{}`;
  - the widest line was 100 columns;
  - no edited Python file held a tab, a CR or a non-ASCII byte.
- `tests/test_lint_line_length_regression.py` read `8 passed` after every commit that added code.
- **The Edit tool wrote literal characters four times**: for `\u2019` in each file, and for the
  temp-root names and the CJK plants. Each was rewritten by bytes to its `\u` escape before any
  commit, and the non-ASCII byte count was checked to be 0.
- `46-CHECKPOINT-CLOSING-GATE.md` is byte-unchanged (`a6f7e0a3...0515`) and still the unruled
  skeleton. The ledger holds no `**Freeze commit K:**` line.
- `git diff --quiet f40e92a821 HEAD -- src schemas pyproject.toml .gitignore CLAUDE.md` printed
  `EXIT=0`. The Phase 38/39 gate files are unchanged since 068b5237e1 (`EXIT=0`).
- S13 held:
  - `CLAUDE.md` is `0555b210...3ee2`;
  - the draft is `124adcc7...2e05`;
  - both still read ` M`;
  - `git diff --quiet ba327723bc HEAD -- CLAUDE.md` printed `EXIT=0`.
- **Guard and runtime.** No command was denied by the guard hook. The runtime refused one
  foreground `sleep 30` chained with a `tail` of a run's output file: a wait, not a repository
  operation. It was not retried. After that, waits used the background-task notices and
  bounded `timeout 170 tail -f` reads of output files. S12 names a runtime denial as a stop.
  This is disclosed for the orchestrator to judge; no repository command was refused.

## Final runs

As the brief directs, this file is committed last. The final runs, one file at a time at the
last fix commit's code, follow that commit and are reported to the orchestrator, not here.

---

_Fixed: 2026-11-02_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 5_
