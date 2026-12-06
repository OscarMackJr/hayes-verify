---
phase: 73-gates-amendment-owner-approval-wording-append-go-no-go
plan: 02
subsystem: governance gates (RGATE-01..03, RAMD-01)
tags: [v6.7, gates, amendment, sitting, owner-approval, go-no-go]
requires:
  - 73-01 (packet C73-PACKET, bound texts C73-BIND, rehearsed pin C73-PIN)
  - R73-P1, R73-P2 (53244072b8)
provides:
  - 73-CHECKPOINT-OWNER.md, 73-CHECKPOINT-WORDING.md, 73-CHECKPOINT-GONOGO.md (the developer's rulings, verbatim)
  - CLAUDE.md = the 8091-byte base + LF + the adopted v6.7 scope amendment (C73-APPEND)
  - the RAMD-01 prefix+adopted-suffix pin at HEAD (C73-RAMD), replacing the D71-03 whole-file pin
  - the committed-record binding of the sitting (C73-BOUND)
  - 73-PHASE-RECORD.md
affects:
  - 74 (reads C73-GONOGO and C73-APPEND)
tech-stack:
  added: []
  patterns: [suffix read from the committed record never a literal, committed-record tests with in-memory negative controls]
key-files:
  created:
    - .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-CHECKPOINT-OWNER.md
    - .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-CHECKPOINT-WORDING.md
    - .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-CHECKPOINT-GONOGO.md
    - .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-PHASE-RECORD.md
  modified:
    - CLAUDE.md
    - tests/test_v67_gate_records.py
    - tests/test_v67_run_package.py
decisions:
  - "RGATE-01: \"Approve the amended package\" (developer ruling, recorded in 73-CHECKPOINT-OWNER.md)"
  - "RGATE-02: \"Adopt as shown\" (developer ruling, recorded in 73-CHECKPOINT-WORDING.md)"
  - "RGATE-03: \"Go\" (developer ruling, recorded in 73-CHECKPOINT-GONOGO.md; Run permitted: yes)"
metrics:
  completed: 2026-12-06
  tasks: 5
  commits: 9
---

# Phase 73 Plan 02: The gate sitting -- owner approval, wording, append, go/no-go Summary

The developer approved the amended package, adopted the amendment wording as shown and answered Go. Each answer was
given in the orchestrator's own AskUserQuestion and is recorded verbatim in its own file, committed alone, in order.
The adopted text was appended to CLAUDE.md after the 8091-byte base in an append-only commit. The D71-03 whole-file
pin was replaced by the prefix+adopted-suffix pin, and the committed records are bound into the tests. The branch was
the full branch: no stop occurred, and all three gates were asked. Nothing was fetched or run.

## Commits

| Id | Commit | Subject | `git show --name-status --format=` |
|----|--------|---------|------------------------------------|
| C73-OWNER | `a14a0cf5329978c2bbf4c83895eaf7a7df3293e7` | docs(73): ruling -- owner approval (RGATE-01) | `A .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-CHECKPOINT-OWNER.md` |
| C73-WORDING | `f5da4c49c7975ba4b63262225082012aa50f96be` | docs(73): ruling -- amendment wording (RGATE-02) | `A .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-CHECKPOINT-WORDING.md` |
| C73-APPEND | `369a302be95ab551bd5b9cd8b8627713fb1c3c62` | docs(73): append the adopted v6.7 scope amendment to CLAUDE.md (RAMD-01) | `M CLAUDE.md` (numstat `31	0	CLAUDE.md`) |
| C73-RAMD | `5a7cd850437238aecc99f057a53d0e1c2eb96e29` | test(73-02): replace the D71-03 whole-file pin with the prefix+adopted-suffix pin (RAMD-01) | `M tests/test_v67_gate_records.py`, `M tests/test_v67_run_package.py` |
| C73-GONOGO | `8fd3c67eee547d61a5d9a87a15598143b63834f1` | docs(73): ruling -- go/no-go (RGATE-03) | `A .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-CHECKPOINT-GONOGO.md` |
| C73-BOUND | `c9198409c43cf4b97b1181579a797468780dd0e7` | test(73-02): bind the committed RGATE records (RDEBT-01, D71-04) | `M tests/test_v67_gate_records.py` (numstat `87	0`) |
| C73-PHASE | `257f29987772eb321bb1afa739f11c4cce63103e` | docs(73): phase record | `A .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-PHASE-RECORD.md` |
| C73-02-SUM | this commit | docs(73-02): summary | `A .planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-02-SUMMARY.md` |

No RGATE-02 edit round occurred, so no ROUND record or ROUND commit exists. PLAN_BASE
`73e74d2fba4e8bca4b9d5615a7d9d8e6f5b1c9c6`, PORC0 266. The porcelain count was 266 after every commit (Task 3 saw
268 transiently between C73-APPEND and C73-RAMD, then 266).

## The selections, quoted from the records

- RGATE-01 (`73-CHECKPOINT-OWNER.md`): `**Selected (verbatim):** "Approve the amended package"`; Notes `none`;
  `**Answer type:** option`; answered 2026-12-06.
- RGATE-02 (`73-CHECKPOINT-WORDING.md`): `**Selected (verbatim):** "Adopt as shown"`; Notes `none`;
  `**Answer type:** option`. The wording block is 2360 bytes UTF-8, sha256
  `0f1d50b1e80826297fde3d3864425ce11712834ca4b89af6a5562682276408dc`, the proposed template with both
  `<gate date>` tokens bound to 2026-12-06.
- RGATE-03 (`73-CHECKPOINT-GONOGO.md`): `**Selected (verbatim):** "Go"`; Notes `none`; `**Answer type:** option`;
  `**Asked after append commit:** 369a302be95ab551bd5b9cd8b8627713fb1c3c62`; `**Run permitted:** yes`.

## How the gates were asked and recorded (Tasks 1, 2, 4)

- Tasks 1, 2 and 4 were run by the orchestrator in the main session. Each went through its own AskUserQuestion,
  one question per call, with header `RGATE-0N`. The options were exactly `RGATE_OPTIONS` /
  `RGATE_OPTION_DESCRIPTIONS`, in order, and none was marked Recommended.
- Each question text was printed from the committed module to the scratchpad (`73-02-q1.txt`,
  `73-02-q2-round1.txt`, `73-02-q3.txt`) and passed unchanged. For RGATE-02 the asked text was
  `asked_wording_question(bind_gate_date(AMENDMENT_TEMPLATE, "2026-12-06"))`. The date was read from the committed
  owner record with `ANSWER_DATE_RE`, which matched exactly once.
- The orchestrator's scratch script `73-02-writerec.py` wrote the records. It uses the 73-01 rehearsal layout and
  refuses an existing path. Each pre-commit `rgate_record_problems` check printed `[]` and exited 0. Each record
  was committed alone. The `agent pick|auto-approv` marker grep printed 0 for each record.
- **Disclosure.** The orchestrator transcribed each printed question file into the AskUserQuestion call by hand,
  because no programmatic pass-through exists. The rgate checks and the wording-block equality check passed on the
  records. Byte equality between the scratch file and the transmitted question was not machine-checked.
- **Gates not asked:** none. RGATE-03 was asked after C73-APPEND, as `git log -1 --format=%H -- CLAUDE.md` =
  `369a302be95ab551bd5b9cd8b8627713fb1c3c62` confirms.

## Task 3 (append and pin replacement), as reported by its executor

- `APPEND_OK 10452 40c4cea4cf907670c775fb587c66ab7bf9d3d5eaa52962d879a8b95034a34df8`. C73-APPEND numstat
  `31	0	CLAUDE.md`, deletion grep 0.
- Runs (each exit 0):

  | Run | Result |
  |-----|--------|
  | P | `117 passed, 1 deselected` |
  | sweepP | `20 passed` |
  | A | `128 passed` |
  | B | `364 passed`, `RUNB_SAME` |
  | C | `72 passed` |

- RED line: `RED test_the_adopted_suffix_pin_is_load_bearing AssertionError`.
- The orchestrator independently verified the result after C73-RAMD:
  - HEAD `CLAUDE.md[:8091]` has sha256 `0555b210…`;
  - byte 8091 is LF;
  - the rest equals `wording_block` of the HEAD WORDING record;
  - CLAUDE.md has 0 CR.
- `test_the_adopted_wording_is_the_proposed_template_bound` was added, because no edit round occurred.

## Task 5 (this executor)

**Tests added to `tests/test_v67_gate_records.py` (C73-BOUND, +87/-0):**
- `_head_record(path)`: the HEAD blob as UTF-8, or None when absent at HEAD.
- `_committed_sitting()`: owner, wording and gonogo from HEAD, plus the HEAD CLAUDE.md blob and the swap base.
  `append_commit` is `git log -1 --format=%H -- CLAUDE.md` via `packet46._run_git` when HEAD CLAUDE.md is longer
  than 8091 bytes, else None.
- `test_the_committed_v67_gate_records_hold_one_sitting`: `rgate_sitting_problems(...) == []` over the committed
  records.
- `test_each_committed_wording_round_is_well_formed`: vacuous on this branch, because no ROUND file exists at HEAD.
- `test_the_committed_sitting_fails_without_its_owner_record`, in memory only. It checks three cases:
  - owner None gives `P0`;
  - the owner selection replaced by `Do not approve` gives `R2`, since a Go record exists (S1/S2 on the other
    branches);
  - the go/no-go Asked-after line replaced by `"b" * 40` gives `R4`.

**Checks on the edit:**
- `ruff check` and `ruff format --check` on that file only: both passed.
- Needle grep 0; CR count 0.
- The three new tests: `3 passed, 78 deselected`.
- The consumption-record sweep, run right after the edit and before the commit: `20 passed in 8.70s`, exit 0.

**Phase-end runs** (one at a time, background, at C73-BOUND; no other venv Python process before each):

| Run | Exit | pytest summary line |
|-----|------|---------------------|
| A | 0 | `131 passed in 6.46s` (128 + the 3 new tests) |
| B (`-rA`) | 0 | `364 passed in 248.01s (0:04:08)` |
| C | 0 | `72 passed in 55.27s` |

- Run B's sorted outcome lines (364) equal `73-01-rB-outcomes.txt` byte for byte: `cmp` exit 0, `RUNB_SAME`.
- Run C includes `tests/test_v67_consumption_record.py`, which passed.

**RED lines in phase-end Run A.** Each appears once:
- `RED P0`, `V1`, `A1`-`A3`, `T1`, `W1`-`W3`, `K1`, `Y1`, `R1`-`R6`, `S1`-`S5`, `O3`;
- `RED test_the_adopted_suffix_pin_is_load_bearing AssertionError`;
- `RED test_the_appended_claude_md_pin_is_load_bearing AssertionError`;
- the existing v6.6/v6.7 legs.

**Task 5 verify block output:**

```text
A 0 131 passed in 6.46s
B 0 364 passed in 248.01s (0:04:08)
C 0 72 passed in 55.27s
RUNB_SAME
3
NO_CONSUMPTION_RECORD
frozen_exit=0
266
PROBLEMS 1
```

The one dispatch `PROBLEM` is 73-02's `D.union`, where `files_modified` adds `CLAUDE.md`, as R73-P2 records.
CLAUDE.md's base check (`sha256(b[:8091])`) exited 0.

## Decisions, as ruled (verbatim summaries)

- **D73-01.** Owner slot "Developer is the sole owner and committer; approval is the RGATE-01 ruling recorded in
  73-CHECKPOINT-OWNER.md, dated <gate date>.", plus run slot RSA-V67-RISKMVP-42AA362C, bound only through RGATE-02.
- **D73-02.** Provenance paragraph plus section; the full text is shown; the RAMD-01 byte-for-byte pin.
- **D73-03.** One sitting, two plans.
- **D73-04.** One-page packet.
- **D71-03.** The whole-file pin is removed in 73-02 only.
- **R73-P1.** "Reword 2 places (Recommended)".
- **R73-P2.** "Append as drafted (Recommended)".

## Agent picks

- The commit split, with CLAUDE.md committed alone and then the tests — agent pick (not a ruling).
- The fail-closed stop on an RGATE-01/03 answer that is not exactly an offered one — agent pick (not a ruling). Not
  triggered.
- The `\n` line-break encoding — agent pick (not a ruling). Not needed: no answer contained line breaks.
- The RAMD-01 suffix comes from the committed record, never a literal (blocker 1) — orchestrator agent pick (not a
  ruling).
- The `**Answer type:**` line and rule T1 (blocker 2) — orchestrator agent pick (not a ruling).
- No classification text in any record (W3) — orchestrator agent pick (not a ruling).
- The `@SCRATCH@`, `@PLAN_BASE@` and `@PORC0@` placeholders (W4) — orchestrator agent pick (not a ruling).
- A re-ask only in a new sitting (W5) — orchestrator agent pick (not a ruling). Not triggered.
- In Task 5, the presence probe via `git cat-file -e` and the outcome extraction `grep -E '^(PASSED|FAILED|ERROR) ' |
  LC_ALL=C sort` — agent pick (not a ruling).

## Deviations from Plan

### Task 3 (reported by its executor)

1. **[Rule 1 - Bug]** The load-bearing leg calls `_assert_planted_appends_refused(_swap_blob(), suffix)`, not
   `(_swap_blob() + suffix, suffix)`. The helper already concatenates.
2. The module docstring had no D71-03 mention, so a bullet was added.
3. Section-header comments were added.
4. The append script makes extra checks: it refuses a double trailing LF, requires K1 to be False, and fixes the date
   at 2026-12-06.
5. Three pre-existing `ruff format` hunks in `tests/test_v67_run_package.py` were left as they are. The frozen check
   was run against HEAD, because `scripts/` has three pre-existing uncommitted Wave 2D edits.

### Task 5 (this executor)

1. **[Rule 1 - Bug] `_head_record` absence detection.** The plan says `blob_at` raises KeyError on an absent path.
   `packet46.blob_at` -> `_git_out` raises OSError on any non-zero git exit. So absence is probed explicitly with
   `git cat-file -e <HEAD>:<path>`, and only a present path is read with `blob_at`. A real git failure is therefore
   not mistaken for absence.
2. **Notes on the RDEBT-01 test:**
   - It asserts that the codes contain `P0`, `R2` and `R4`. It does not assert equality, because other codes (S1,
     S4) fire alongside them by construction.
   - The S2 branch is guarded by `head_claude != base`, since on a stop before adoption CLAUDE.md is the base and no
     S2 is expected.

No forbidden command was attempted: no git clean/reset/stash/checkout --/restore, no `--fix`, no `--basetemp`, no
full suite, no concurrent pytest, no network. There were no hand-reverts. The `.before.bytes` copy was saved as
`73-02-t5-gate_records.before.bytes` and not needed.

## Known Stubs

None.

## Self-Check

- The created files exist: `73-PHASE-RECORD.md`, and this SUMMARY, written before its commit.
- The commits exist in `git log`:
  - `c9198409c4`, `257f299877`;
  - the orchestrator/Task 3 commits `a14a0cf532`, `f5da4c49c7`, `369a302be9`, `5a7cd85043`, `8fd3c67eee`.
- STATE, ROADMAP and REQUIREMENTS were not edited (the orchestrator ticks them by hand).

## Self-Check: PASSED
