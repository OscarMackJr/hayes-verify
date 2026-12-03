---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 09
subsystem: governance-tests
tags: [DGATE-01, SC4, SC5, GATE-02, R69-02, P69-A3]
requires: [69-08]
provides: [tests/test_v66_gate_records.py, shard-6 row]
affects: [69-11, 69-12, 69-13]
key-files:
  created: [tests/test_v66_gate_records.py]
  modified: [tests/suite_shards.json]
decisions:
  - "Agent pick (not a ruling): SC5's unchanged consumption record is proven by 69-13 Task 3's named command checks, not by a test"
metrics:
  completed: 2026-12-02
  tasks: 2
  files: 2
---

# Phase 69 Plan 09: gate-record checks before the final suite — Summary

`tests/test_v66_gate_records.py` adds the executable SC4 check behind the two blocking records. A record is
either absent, meaning "not performed", or present in the verbatim 69-09 form. The file also pins GATE-02 and checks
the Phase 69 seam surface. It landed before the final suite runs, so the DREG-01 comparison covers it.

## Fixed values

- P0 `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`; PLANS_COMMIT `31ebd7586039d989c4fc22150be1a9bc2d353d2d`
- PLAN_BASE `707544003112c3bc5db8376310657c6fc820cd57`. The PLAN file's sha256 at PLANS_COMMIT is
  `1ae691cd5ddc5f397ec9f9b356321366c40708d6951deffa052358e0b7a38809` and matches the working tree.
- Ancestry 1. Commit window 0 at both start and close.
- Neither `69-CHECKPOINT-OWNER.md` nor `69-CHECKPOINT-GONOGO.md` exists, at start or at close (0 files).
- C69-GT is `87cb42c037f4918673e7d27c6a37d8e1d6a2444a`. Name-status: `M tests/suite_shards.json` and
  `A tests/test_v66_gate_records.py`.

## What was built

- The helper `gate_record_problems(text, question, options, other_question)` returns one problem per failed check:
  - G1: a single `# ` title, and it is the first line
  - G2: exactly one `**Source.** ` paragraph, and it names "the orchestrator's own AskUserQuestion"
  - G3: exactly one `## ` section
  - G4: each of the four field prefixes appears exactly once
  - G5: the question line is `"<constant>"`
  - G6: the options line equals the constant
  - G7: the selection is a non-empty quoted string
  - G8: the other gate's question does not appear
  - G9: no `agent pick` or `auto-approv` marker, case-insensitive
- The helper `gate_order_problems` applies the ordering rule:
  - O1: a go/no-go record exists without an owner record
  - O2: the owner and go/no-go records are the same text
- Six tests:
  - `test_the_owner_approval_record_is_absent_or_verbatim`
  - `test_the_go_no_go_record_is_absent_or_verbatim`
  - `test_the_gate_records_are_separate_and_in_order`
  - `test_the_gate_record_check_is_load_bearing`
  - `test_gate_02_ruling_record_is_unchanged_and_no_run_authorized`
  - `test_the_phase_69_surface_is_inside_the_ruled_seam`
- The constants `OWNER_QUESTION`, `OWNER_OPTIONS`, `GONOGO_QUESTION` and `GONOGO_OPTIONS` equal the EXTRACT lines
  after their `NAME: ` prefix. The rehearsal checked this by importing the module. Value lengths are 751, 44, 443
  and 14.
  - Extract `$SCRATCH/69-09-gate-questions.txt` has sha256
    `41c573646c65eb66379f7d282ea204d468ccdf58902920d571ddde54dc1e5500` (4 lines, 1320 B).
  - The plan pre-registers no sha256 for this block, so this value is a measurement, not a comparison.
- `PHASE_69_SEAM_EXISTING` and `PHASE_69_SEAM_NEW` each occur exactly once in both the dispatch rule and
  69-PLAN-RULINGS.md's rehearsed one-line form.
  - The seam test walks all 14 `69-*-PLAN.md`, including 69-14.
  - Every `files_modified` path outside `.planning/` is inside the seam.
- Only the two fixed record paths are read as gate records. 69-EXECUTE-RULINGS.md, 69-WOUT-RULINGS.md and the gate
  packet are never read by these tests.

## Rehearsal (in memory; `$SCRATCH/69-09-rehearse.txt`, sha256 cad668b6...f417f, last line `REHEARSAL_OK`)

- Answered forms were built for each gate: every offered option plus a typed free-text answer, each combined with three
  notes variants (none, free text, partial ruling). All 18 forms gave `[]`.
- The seven mutations each gave exactly one named problem, for both gates:

  | Mutation | Problem |
  |---|---|
  | no Source | G2 |
  | question reworded | G5 |
  | options reordered | G6 |
  | empty selection | G7 |
  | `Agent pick` marker | G9 |
  | other gate's question present | G8 |
  | prefix twice | G4 |

- Ordering rule:
  - All four owner x go/no-go option pairs gave `[]`.
  - A go/no-go record alone gave O1.
  - Both records absent gave `[]`.

## Measured figures

- Test file run with both records absent: `6 passed in 0.14s`, PYTEST_EXIT=0.
- ruff check on the new file: all checks passed. Line-length gate: 8 passed.
- Whole-tree `--collect-only` (background): `9534 tests collected`, exit 0, no unsharded file. The new file has 6
  nodes. Shards are now 57/1534/1656/1498/1305/3484 (shard-6 was 3478), and `unsharded_collected` went from 9528
  to 9534.
- `tests/suite_shards.json` sha256 went from `4b5bfef9...df46b` to `ac290829c086b78440376821b8c288c772d5297f34efa3631abb4cedb6b691ed`.
- Sweeps: `test_suite_shard_partition`, `test_aa4_suite_credential_sweep`, `test_demo1b_consumption_record` and
  `test_lint_line_length_regression` gave `73 passed in 55.31s`, PYTEST_EXIT=0, no `failed`.
- Delta checks: PORC_SAME (268), REFS_SAME (`ee9aa255…`) and SCRIPTS_SAME.
  - `git diff --name-only HEAD -- src tests schemas docs` printed only `tests/demo3_run_request_draft.py`.
  - The GATE-02 record, both run_service schemas and the v4.1 record and audit are unchanged since P0.
  - The archived audit is absent.

## Agent picks (not rulings)

- **Agent pick (not a ruling):** SC5's "unchanged consumption record" is proven by 69-13 Task 3's named command checks,
  not by a test. Those checks are `git diff --quiet "$P0" HEAD --` over the v4.1 record and marker, plus the absence of
  the archived marker. The T-31-05 sweep forbids any test from reaching those paths, so 69-VALIDATION.md's proposed test
  was not created.
- **Agent pick (not a ruling):** the gate question and option wording is agent-prepared. It is fixed verbatim from the
  plan's EXACT block, and no option is marked Recommended.
- **Agent pick (not a ruling):** `_present` turns CRLF into LF before checking a record, so a line-ending difference
  alone cannot make a genuine record fail. The content is still compared verbatim.

## Notes for 69-12 / 69-13 (record writers)

The checks are strict in these ways. Any one of them makes a genuine record go red, which is a STOP:

- The Source paragraph must contain the exact ASCII phrase `the orchestrator's own AskUserQuestion`, with a straight
  apostrophe.
- No text anywhere in the record may contain `auto-approv` or `agent pick`. This includes negated phrasing such as
  "never auto-approved".
- The record has exactly one `## ` heading and exactly one line starting `# `.
- Each of the four field prefixes appears exactly once.

## Deviations from Plan

- `ruff format --check` would reformat two signatures onto lines over 100 columns. The lint contract is `ruff check`
  plus the line-length gate, so formatting was not applied.
- A heredoc byte edit garbled `\r\n` in one line of the new file. It was fixed with the Edit tool before any test run,
  and nothing was committed in that state.

## Self-Check: PASSED

- `tests/test_v66_gate_records.py` exists, and commit 87cb42c037 is present.
- No STATE.md, ROADMAP.md or REQUIREMENTS.md write. No gsd-sdk tracking helper call. No checkpoint record created.
