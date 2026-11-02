---
phase: 46-closing-gate-review-packet-blocking-ruling
fixed_at: 2026-11-02
review_path: .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-R4.md
iteration: 4
fix_scope: R46-12 (CR46R4-01, WR46R4-01, WR46R4-02) and R46-13 (IN46R4-01..IN46R4-05 where cheap; IN46R4-04 disclosed and tested)
findings_in_scope: 8
fixed: 8
skipped: 0
status: all_fixed
base: 655525ed3e
head_before_this_file: 9b75e4972e
---

# Phase 46: Code Review Fix Report, round 4

**Source review:** `46-REVIEW-R4.md` (round 4, committed at c49791f2d3).
**Rulings:** R46-12 and R46-13, as recorded verbatim in `46-RULINGS-EXECUTE.md`. This file
records what was changed. It is not a ruling, and it authors none.

**Summary:** 8 findings, 10 commits. The Critical and both Warnings are fixed. All 5 Info items
are fixed: IN46R4-01 in part (the numerals; invented id shapes are a stated limit), and
IN46R4-04 by a test, with a measured disclosure. One commit is a fix-up of the WR46R4-01 commit.
It was found by the clone sequence and is disclosed below. This file is committed last.

Each new check has a RED: a test failing on its own assertion, against the code before the fix
or with the rule absent. Each also has an in-memory load-bearing leg through the `monkeypatch`
fixture parameter. None is an ImportError. The RED and GREEN lines are verbatim in
`46-RED-OBSERVATIONS.md`, which was only appended to (283 lines added, 0 removed).

## Disposition by id

| Id | Disposition | Commit | RED | GREEN (packet file; gate file) |
|----|-------------|--------|-----|-------|
| CR46R4-01 | fixed | 075d3f62ac | `1 failed in 11.11s` | `37 passed in 198.47s (0:03:18)`; `63 passed in 59.47s` |
| WR46R4-01 | fixed | aabd91b582, fix-up 9b75e4972e | `1 failed in 1.05s`; fix-up: clone step E `1 failed, 105 passed in 225.51s (0:03:45)` | `39 passed in 206.62s (0:03:26)`; `63 passed in 59.97s`; fix-up `43 passed in 216.80s (0:03:36)`; `63 passed in 60.66s (0:01:00)` |
| WR46R4-02 | fixed (pattern adapted, below) | e4c8934aa0 | each form `current: False` (probe); `1 failed in 0.66s` | `40 passed in 206.48s (0:03:26)`; `63 passed in 60.48s (0:01:00)` |
| IN46R4-01 | fixed in part (No/Nl numerals; invented ids a stated limit) | ab528adbbe | `1 failed in 0.78s` | `43 passed in 224.97s (0:03:44)`; `63 passed in 67.44s (0:01:07)` |
| IN46R4-02 | fixed | e8247d2ce5 | `1 failed in 1.45s` (DID NOT RAISE) | `41 passed in 204.22s (0:03:24)`; `63 passed in 60.04s (0:01:00)` |
| IN46R4-03 | fixed | e7007deddc | n/a: no check; probe `[WinError 267]` before, `OK` after | `41 passed in 208.77s (0:03:28)`; `63 passed in 59.09s` |
| IN46R4-04 | test added; disclosure below | d29043b9cc | in memory, planted files pass when disarmed | `42 passed in 211.08s (0:03:31)`; `63 passed in 59.51s` |
| IN46R4-05 | fixed (plan text, line-neutral) | 4922e6e47d | n/a: no check | n/a: no test reads the plan |

Every commit that touched `tests/v6_closing_packet.py` was handled in the same order: stage,
`write_packet()`, then commit. The packet bytes never changed (sha256 `963a3155...1c4b`). No
cited module was edited.

## What changed, by id

### CR46R4-01: no R past L, and the decline path is rehearsed

- `_r_can_follow(sequence, holder)` is the named R-planting rule. R is planted only when the top
  of the sequence is L, either the real ledger commit at HEAD or the planted one. Past L with the
  record unruled, no R is planted.
- `_plant_ruled_sequence` takes two new arguments:
  - `after_l`: commits between L and the R decision. `SIM_DECLINE` is a commit holding
    `46-08-SUMMARY.md`, then one touching `.planning/STATE.md`.
  - `later`: one commit after everything, touching tracking and appending to the ledger.
- `test_the_k_and_r_tests_hold_over_a_ruled_head` reads the declined state as declined. It also
  runs the ten K, R and HEAD tests over a later commit past R.
- `test_the_ruled_head_rehearsal_is_load_bearing` returns early on the declined state, as the
  review asked.
- New: `test_the_k_and_r_tests_hold_after_a_decline`. The plant is L, the SUMMARY commit, the
  STATE commit and a later commit. A ruled record is offered all the same.
- New: `test_the_decline_rehearsal_is_load_bearing`. With the round-3 rule restored in memory, it
  reports exactly `test_the_ruling_commit_follows_the_freeze_ledger_commit` with
  RULING_PARENT_PROBLEM. After `undo()` nothing fails.

### WR46R4-01: the independent routes read K's own tree from K on

All changes are in `tests/test_v6_closing_packet.py`. The packet module and the packet are not
touched.

- **Before K.** `_code_value` reads a service-module constant by direct import, as before. This
  keeps the second route apart from the renderer's `locate` path.
- **From K on.** `_code_value` reads from `_k_values(K)`. This route belongs to the test file
  alone:
  - `_write_src` writes K's `src` through the repository's git reader (`read_commit`,
    `read_tree`, `read_blob_bytes`), one tree and one blob at a time. It recomputes each blob id
    before writing.
  - `K_VALUES_PROGRAM` runs under `-I -B`.
  - `_k_binding_problems` refuses a service module not imported from its file in that tree, and
    any module loaded from this repository's `src` or `tests`.
  - None of it is shared with `FROZEN_PROGRAM`, `write_frozen_tree` or `frozen_report`.
- **What reads through it.** `_service_expected` (table-driven now), `_independent_value` and
  the four `STATES` legs (`_states()`). The entry text for `command_flags` is the working file
  before K and its blob at K from K on.
- **py FIG commands.** From K on, a py FIG command's own program runs over K's `src`
  (`_k_command_output`). The module's file is checked against that tree. Other kinds already
  read by object id.
- **New tests.**
  - `test_a_later_value_change_moves_no_independent_route` plants, in memory: one more refusal
    code, lifecycle state and stop code; exit code 36; and one more flag-table match. Before K
    the plant moves every route. At K, with HEAD standing in before K, it moves none.
  - `test_the_k_route_is_load_bearing` has three legs. With `_code_value` set to the import
    route, the plant leaks. A planted live lifecycle file is refused by `_k_binding_problems`.
    With `K_COMMAND_PREFIX` emptied, the py command imports this repository's module and is
    refused. After `undo()` each leg holds.
- **Phase 46 assertions changed (none older):**
  - `_service_expected`'s body;
  - the four `lifecycle.STATES` reads, now `_states()`;
  - line 371 of the old file, `_command_output(_checked_command(fig))`, now `_figure_output(fig)`.
- **Fix-up 9b75e4972e.** Under its disarm leg, `test_the_k_route_is_load_bearing` asserted
  `SERVICE_FIGURES + 1`, which holds only while the live value is K's. The before-K leg of the
  value test made the same assumption. Clone step E found it: `assert 23 == (21 + 1)`. Both legs
  now compare with the live values. This is the finding's own trap, inside the test that closes
  it.
- **Residuals, stated.**
  - The py FIG command text in the packet still names the installed package. A reader who runs
    it by hand after a later value change gets the live value. The tests run it over K's tree.
  - Renaming or removing one of the four run_service modules still breaks collection of both
    packet files, because both import them at module level. This was not asked and is not fixed.
  - `p.g.QUESTIONS` and the gate-module reads are outside the finding. The gate module is a
    Phase 46 file, so a change to it is already a developer stop.

### WR46R4-02: a sentence-scoped ruling-claim sweep

The review's pattern is used, with three adaptations. Each was measured with `probe_claim.py`,
which is in memory and read-only.

1. `pick` and `agree` are left out, because R46-12 named the forms it covers. `opts`, `opted` and
   `signed off` are added.
2. Bare "ruling" is not a verb. Only the named form "(the) developer's ruling is|was" is caught.
3. Verbs match in lower or initial-capital case only.

Why the adaptations: with the review's pattern as written, the whole skeleton gives 4 matches.
They are `developer's ruling`, `developer ruling`, `Developer Ruling`, and
``developer does not answer stays `NOT YET ASKED` and `NOT YET RULED``. The skeleton header is
pinned text, so that would be an S12 trip. With the adapted pattern the count is 0.

Measured 0 matches over each of these:

- the committed packet's agent-prepared text;
- the 152 pinned gate texts;
- the whole skeleton;
- for each of the 13 rehearsed answered forms, its agent-authored parts and its 322 answer
  values.

`test_every_round_four_claim_form_is_caught` asserts that, and that each of the seven named forms
gives exactly its claim. Its leg is the round-3 pattern, set through `monkeypatch`. The round-3
`CLAIM_FORM_PLANTS` give the same claim texts as before.

### IN46R4-01 (in part)

`_holds_numeral` reports a `\d` digit or any character of category No or Nl. That covers
circled digits, superscripts and Roman numerals. The plants are `\u` escapes, so the source stays
ASCII; the Edit tool first wrote them as literal characters, and they were rewritten by bytes
before any commit. The packet's agent-prepared text holds no No or Nl character.

Invented id shapes (`FIXED-13`, `v13.14`) are not fixed. That is a stated limit.

### IN46R4-02

`FULL_COMMIT_RE` is checked in two places:

- at the start of `write_frozen_tree`;
- in `frozen_report`, before its cache (`_frozen_report_at`) is reached.

`HEAD` and a 10-hex id are refused.

### IN46R4-03

The subprocess runs with `cwd=tree.anchor`, the drive root, not with `cwd=tree`.

- `-I` keeps the working directory off `sys.path`.
- The drive root holds none of this repository's directories (measured). So a relative read at
  import fails closed rather than reading the repository.
- The test file's own K route uses the same working directory.

`probe_longtemp.py` set `tempfile.tempdir` to a 298-character directory in the scratchpad:

- before: `ERROR NotADirectoryError [WinError 267]`;
- after: `OK 201 modules loaded`, tree path 317 characters.

### IN46R4-05

The 46-07-PLAN.md line 53 rule now reads "stages its files first, then re-runs
`write_packet()`, then commits the packet in the". **Line shift: none.** `git diff --numstat`
gives `1 1`. The plan holds 189 lines before and after, with 0 carriage returns and the same 10
non-ASCII bytes.

## IN46R4-04: disclosure

- The frozen subprocesses run outside `-p tests.aa4_suite_netblock` and outside the AA4
  confinement gate. That is unchanged.
- `test_the_frozen_subprocesses_load_no_network_module` checks the loaded files of both
  subprocesses, the renderer's and this file's. It finds no `socket.py`, `ssl` and no `http` or
  `asyncio` package.
- **The measurement differs from the review.** The C extension `_socket.pyd` *is* loaded, at
  import. The chain is `hayes_verify.demo3_fixture_run > jsonschema > jsonschema._format >
  jsonschema.exceptions > referencing.exceptions > referencing._core > typing_extensions >
  _socket` (`probe_socket.py`).
  - Nothing opens a socket.
  - The first draft of the test matched `_socket` and failed on the real report. The pattern
    was narrowed to the four modules the item names.
  - The `_socket` load is stated, not checked.
- The property still rests on what K's tree imports. No netblock is installed in the subprocess.

## The 46-08 sequence in a scratch clone

- **Clone.** `git clone --shared --no-checkout` of 9b75e4972e, the final fix commit, under
  `scratchpad\fix-r4\clone`. Settings: `core.longpaths true` and `core.autocrlf false`. `origin`
  was removed.
- **Dirty state mirrored for S13.**
  - The 9 ` M` files, including `CLAUDE.md` (`0555b210...3ee2`) and
    `tests/demo3_run_request_draft.py` (`124adcc7...2e05`).
  - The 17 untracked entries under `src`, `tests` and `schemas`.
  - Porcelain count: 26.
- **Interpreter.** This repository's venv, through a junction removed at the end. `PYTHONPATH`
  pointed at the clone's `src`, and `hayes_verify` resolved there.
- **Runs.** Each run covers both Phase 46 files, in one process, with `-p tests.aa4_suite_netblock`.
- **Records.** Every record is synthetic, written by `apply_answers` from `_base_answers()`. It
  is a test input and exists only in the clone. The clone and the junction are removed.

| Step | State in the clone | Result (pytest's final line) |
|------|--------------------|------------------------------|
| A | 9b75e4972e, unchanged | `106 passed in 275.84s (0:04:35)` |
| B | the ledger on disk holds `**Freeze commit K:** 9b75e4972e...`, uncommitted; the amended step-2 command prints `EXIT=0` and ` M tests/demo3_run_request_draft.py`; Task 1's verify prints `([], 'NOT_PERFORMED', True, 13, True)` | `106 passed in 235.15s (0:03:55)` |
| C | L 297434d563 (the ledger alone, on K); R cd705890ef (the record alone, on L, every call answered, dated 2026-11-01); 0 CRs; `git diff --quiet HEAD -- $REC` and `K HEAD -- src` both `EXIT=0` | `106 passed in 237.86s (0:03:57)` |
| D | C, then S 8c52a695 (a new 45 rulings file, appends to 45-VERIFICATION.md, 45-CONTEXT.md, STATE.md and the ledger, a new schema), T 9adb37d2 (a comment-only line in `run_service_lifecycle.py`), and an uncommitted edit of 44-VERIFICATION.md | `106 passed in 241.53s (0:04:01)` |
| E | D, then V f18f1461: `REFUSAL_CODES` +1, `STATES` +1, `STOP_CODES` +1, `EXIT_ARGUMENTS_REFUSED = 36` and a `"--later-planted": "` flag-table match, committed (live values measured 22, 10, 36, 12) | `106 passed in 235.75s (0:03:55)` |
| At L, no R | branch `decline` at L, record the skeleton | `106 passed in 241.31s (0:04:01)` |
| Decline, SUMMARY | `46-08-SUMMARY.md` (NOT PERFORMED, a test input) committed alone on L (8b204b86) | `106 passed in 243.27s (0:04:03)` |
| Decline, STATE | then `.planning/STATE.md` committed alone (e7b3e32e) | `106 passed in 246.20s (0:04:06)` |
| R dated 2026-01-01 | branch at L; R holds the record dated SYNTHETIC_PROVENANCE_DATE; gate file only | `1 failed, 62 passed in 54.78s`: `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`. Refused. |
| R relayed | branch at L; one provenance line `Relayed by a subagent on 2026-11-01.`; gate file only | `4 failed, 59 passed in 44.38s`: the record test, and the three rehearsal tests that run it. Refused. |
| R agent prose | branch at L; one agent sentence inside a ruling body; gate file only | `4 failed, 59 passed in 45.59s`: the same four tests. Refused. |

**First pass.** A first clone of ab528adbbe read `106 passed` at A, B, C and D, and at E
`1 failed, 105 passed`. That E failure is the fix-up's RED. The table above is the full second
pass on the final fix commit.

**Two clone-only slips in the first pass.** S and V were committed with directory pathspecs, so
they also took in the mirrored untracked schema and `src` files. The second pass used explicit
paths only.

## Audit: every K-, R- and HEAD-dependent test over every state

**Scope.** The audit covered every test in the two files that reads K, R, HEAD, the ledger on
disk or the record on disk:

- the ten `SIM_TESTS`;
- the four rehearsal tests and their two load-bearing legs;
- `test_the_freeze_commit_line_is_read_exactly`;
- the packet file's `_evaluation`/`_freeze` users, which are the quote, FIG, service, criteria,
  SHARD, cited-source, K-mode, frozen-report and network tests.

**Method.** Each state was reached for real and both files were run whole: in this repository at
every commit, and in the clone at every state. The table above records the results.

| State | Where it was run | Result |
|-------|------------------|--------|
| before K | this repository at every commit; clone A | green |
| K on disk | clone B | green |
| at L, no R | clone "At L, no R" | green |
| at R | clone C | green |
| past R, later commits | clone D (byte change) and E (value change) | green |
| past L, no R, SUMMARY then STATE | clone "Decline" rows | green |

**In-memory rehearsals.** Every state is also rehearsed in memory, before K, by
`_plant_ruled_sequence`: L with R, L with the decline, and either one with a later commit.

**What the audit found.** One test that held in only some states: the fix-up above, found at E.
No other test was found that holds only unruled, only ruled, or only before K.

## Other disclosures

- **No amend.** The one wrong commit, aabd91b582, is followed by the fix-up 9b75e4972e.
- **A heredoc misfire.** A heredoc-quoted Python edit misread its escapes. Its own assert stopped
  it before any write, and the edits were then made with the Edit tool.
- **The RED for WR46R4-02.** The RED ran over the module before the fix, written back from the
  scratchpad backup of HEAD's bytes. The fixed module was then restored, and its sha256 checked
  equal to the backup (`46f4d9f6...68bf8`).
- **Guard.** No command was denied by the guard hook.

## Checks held after every commit

- The porcelain count was 268 (N0).
- `git show --name-status --format= HEAD` listed exactly the finding's files.
- No commit message contained a tracking-helper string.
- `ruff check` passed on the edited files only. `_reach_offenders` gave `{}`. The widest line was
  100 columns. No edited Python file held a tab, a CR or a non-ASCII byte.
- `tests/test_lint_line_length_regression.py` read `8 passed` after the commits that added code.
- `46-CHECKPOINT-CLOSING-GATE.md` is byte-unchanged (`a6f7e0a3...0515`), still the unruled
  skeleton. The ledger holds no `**Freeze commit K:**` line.
- `git diff --quiet 655525ed3e HEAD -- src schemas pyproject.toml .gitignore CLAUDE.md` printed
  `EXIT=0`. The Phase 38/39 gate files are unchanged since 068b5237e1 (`EXIT=0`).
- S13 held:
  - `CLAUDE.md` is `0555b210...3ee2`;
  - the draft is `124adcc7...2e05`;
  - both still read ` M`;
  - `git diff --quiet ba327723bc HEAD -- CLAUDE.md` printed `EXIT=0`.

---

_Fixed: 2026-11-02_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 4_
