---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 07
subsystem: run-service entry
tags: [idempotency, resume, IDEM-03, IDEM-04, IDEM-05, SC4, D44-09, D44-10, D44-11, D44-12, R44-01, R44-04, R44-06, R44-09, R44-11, R44-21]
requires:
  - src/hayes_verify/run_service_recovery.py (RESUME, SEAL_BLOCKED_SPENT, manifest_drift, missing_accept_states; 44-03)
  - src/hayes_verify/run_service_entry.py (_existing_run, _run_opened; 44-02, 44-04, 44-05)
  - R44-11 (DS-4, 44-RULINGS-PLAN.md) and R44-21 (DS-14, 44-RULINGS-EXECUTE.md)
provides:
  - src/hayes_verify/run_service_terminal.py (SVC_RESUME_INPUT_CHANGED, SVC_RESUME_AUTHORIZATION_REFUSED in BLOCKED_CODES, STATE_OF_CODE, CAUSED_CODES)
  - schemas/run_service_terminal_record.schema.json (two BLOCKED codes in 22 enums; BLOCKED cause_code string-or-null)
  - src/hayes_verify/run_service_entry.py (RESUME and SEAL_BLOCKED_SPENT handlers, _resume_drift, _resume_authorization_refusal, _spent_by_another_run, ledger-race seal, replay binds the resume stops)
  - tests/test_run_service_resume.py (eleven pre-consumption tests)
affects:
  - plans 44-08 and 44-09 (real crash residues; resume is now the live path for pre-consumption residues)
tech-stack:
  added: []
  patterns: [resume handlers inside the existing StoreRefusedError try, seams looked up through globals(), inner try around publish_consumption]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_terminal.py
    - schemas/run_service_terminal_record.schema.json
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_terminal.py
    - tests/test_run_service_entry.py
    - tests/test_run_service_replay.py
    - tests/test_run_service_resume.py
    - tests/suite_estimates.json
decisions:
  - "Planner choices applied as written: code names, RUN_OPENED for resume outcomes, the three seams, caller errors before any write, the inner try around publish_consumption"
  - "_resume_drift is total: a request manifest_for refuses compares as no manifest, so manifest_drift names REQUEST_DIGEST (unreachable for a request whose run id matched)"
  - "R44-21: the cause_code:set grep reads 2 (the unchanged mutation label plus exactly one HAND_STRICTER member)"
metrics:
  completed: 2026-10-24
  tasks: 3
  files: 8
---

# Phase 44 Plan 07: Resume before consumption Summary

The same command with the same request now resumes an unsealed run that has no ledger record. It
appends whichever accept events are missing and compares all ten manifest bindings. It then
re-checks the authorization at the resume instant, and only then continues through the shared
tail `_run_opened`. A changed binding seals BLOCKED `SVC_RESUME_INPUT_CHANGED`, with that binding
upper-cased as the cause. A refused authorization seals BLOCKED `SVC_RESUME_AUTHORIZATION_REFUSED`,
with the stage-3 code as the cause. An authorization that another run already spent seals the same
way, and so does a lost ledger race; that loser seals at once and consumes nothing.

## Baseline and commits

- **Baseline.** N0 = **268**, measured first at HEAD `86d95b6696`. No venv python was running,
  and the invariant check gave EXIT=0.
- **S15 stop (DS-14).** Task 1 stopped once, with nothing committed (see Deviations). The
  developer ruled R44-21, which the orchestrator committed alone at `f3716aeb4c`. The three
  Task 1 files were re-checked by sha256 against the WIP note and were unchanged, then the
  work resumed.
- **Commit A: `dbe1f9895f`.** Message: `feat(44-07): implicit resume before consumption
  re-verifies every binding and the authorization (D44-09..D44-12, R44-01, R44-04, R44-06, R44-09,
  R44-11)`.
  - Name-status: exactly seven `M`:
    - `schemas/run_service_terminal_record.schema.json`
    - `src/hayes_verify/run_service_entry.py`
    - `src/hayes_verify/run_service_terminal.py`
    - `tests/suite_estimates.json`
    - `tests/test_run_service_entry.py`
    - `tests/test_run_service_replay.py`
    - `tests/test_run_service_terminal.py`
  - After the commit: porcelain 268, `git diff --quiet -- pyproject.toml src schemas contracts
    .gitignore` EXIT=0, the conftest/`__init__` check printed `0`, and nothing was deleted.
- **Commit B: `8655d1a3a6`.** Message: `test(44-07): resume re-verifies every manifest binding and
  refuses a planted drift (IDEM-05, SC4)`.
  - Name-status: `M tests/suite_estimates.json`, `M tests/test_run_service_resume.py`.
  - After the commit: porcelain 268, the full invariant EXIT=0, the conftest/`__init__` check
    printed `0`, and nothing was deleted.
- **Now.** With this SUMMARY written, porcelain is 269 (N0 + 1, this uncommitted file).

## R44-11 selection as read

Before any edit:
- `grep -c '^## R44-11, header "DS-4 causes" (verbatim)'` printed `1`.
- `grep -c 'Selection (verbatim):\*\* "Authorize the three edits (Recommended)"'` printed `1`.

The selection as read: **"Authorize the three edits (Recommended)"**.

## Pre-registered ground truth, confirmed

| Figure | Registered | Measured |
|---|---|---|
| Schema numstat | `72	23` | `72	23` |
| `"SVC_RESUME_INPUT_CHANGED"` / `"SVC_RESUME_AUTHORIZATION_REFUSED"` in the schema | 22 / 22 | 22 / 22 |
| `open_object_problems`, `unconstrained_string_pointers` | `[]`, `[]` | `[]`, `[]` |
| SEALED `cause_code` | `{"type": "null"}` | `{'type': 'null'}` |
| Schema object nodes (pinned 67) | unchanged | 67 before, 67 after |
| Code table after Task 1 | `{"BLOCKED": 6, "FAILED": 5}`, `11 + 6 + 13`, `["BLOCKED"] * 6`, `["FAILED"] * 5`, four-code `CAUSED_CODES` | the same; the disjointness loop passes unedited |
| MATRIX | `(18, 12, 6)` -> `(20, 14, 6)` | the same; entry collected 38 -> 40 |
| `assert len(mutations) == 46` | 1 | 1 |
| `"cause_code:set",` grep | 1 (plan text) | **2**, ruled by R44-21 (see Deviations) |
| `^def test_` in the resume file | 22 | 22 |

Before rewriting, the schema script `$SP/44-07-schema.py` checked the shapes it expected:
- the file was canonical;
- all 22 BLOCKED `reason_code` enums held exactly the four Phase 43 codes;
- BLOCKED `cause_code` was `{"type": "null"}`;
- FAILED `cause_code` was the registered shape.

It printed `SVC_RESUME_INPUT_CHANGED 22` and `SVC_RESUME_AUTHORIZATION_REFUSED 22`.

## Summary lines (verbatim)

| Run | File | Summary line |
|---|---|---|
| Task 1 verify (terminal + terminal gates) | `$SP/44-07-t1.txt` | `22 passed in 1.48s` |
| S9 sweep node, after the Task 2 test edits | `$SP/44-07-sweep-1.txt` | `1 passed in 22.92s` |
| single: `tests/test_run_service_entry.py` | `$SP/44-07-run_service_entry-single.txt` | `40 passed in 36.10s` |
| single: `tests/test_run_service_replay.py` | `$SP/44-07-run_service_replay-single.txt` | `14 passed in 18.90s` |
| single: `tests/test_run_service_terminal.py` | `$SP/44-07-run_service_terminal-single.txt` | `14 passed in 1.69s` |
| Task 2 verify (12 files) | `$SP/44-07-a.txt` | `178 passed in 211.64s (0:03:31)` |
| resume file, first draft run | `$SP/44-07-resume-draft.txt` | `31 passed in 23.14s` |
| S9 sweep node, after the resume edit | `$SP/44-07-sweep-2.txt` | `1 passed in 28.35s` |
| single: `tests/test_run_service_resume.py` | `$SP/44-07-resume-single.txt` | `31 passed in 17.76s` |
| Task 3 verify | `$SP/44-07-b.txt` | `84 passed in 71.26s (0:01:11)` |
| post-commit gates (line length, shard partition, shard-six tools, untracked pin, consumption sweep) | `$SP/44-07-post.txt` | `46 passed in 46.49s` |

`$SP` = `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/f25859e8-61d9-4a63-b574-4e534a5ee723/scratchpad`.

The single-file lines and the estimate refreshes. Each estimate equals its line, written by
`$SP/44-07-estimates.py`, which keeps key order and checks the round trip:

| File | Old estimate | New estimate |
|---|---|---|
| entry | 58.89 | 36.1 |
| replay | 13.14 | 18.9 |
| terminal | 1.16 | 1.69 |
| resume | 4.74 | 17.76 |

The plan says "the five single-file lines", but this plan edits only four test files, so there are
four single-file lines. Shard-6 `collected` and `seconds` are unchanged (S14).

## Acceptance greps

| Check | Required | Result |
|---|---|---|
| `"BLOCKED": 6, "FAILED": 5` / `11 + 6 + 13` in the terminal test | 1 / 1 | 1 / 1 |
| `"cause_code:set",` in the terminal test | 2 (R44-21) | 2: line 376, the unchanged `_blocked_mutations` label; line 408, the one `HAND_STRICTER` member |
| `LEDGER_LIMITATION`/`KNOWN_LIMITATIONS` among the terminal module's changed lines | 0 | 0 |
| removed `code not in taken` lines | 0 | 0 |
| `(20, 14, 6)` assert | 1 | 1 |
| `globals()["_resume_drift"/"_resume_authorization_refusal"/"_run_opened"]` in the entry | >= 3 | 4 |
| `except Exception` in the entry | 1 | 1 |
| `terminal.SVC_RESUME_*` in the entry | >= 4 | 6 |
| T-43-12/52 test names or `TERMINAL_SHA256` among the entry test's changed lines (commit A) | 0 | 0 |
| `git diff --quiet HEAD~1 HEAD -- docs/run_service/TERMINAL_RECORD_GOLDEN.json` (commit A) | EXIT=0 | EXIT=0 |
| `with .* as monkeypatch` in the resume file | 0 | 0 |

`HAND_STRICTER` as committed (R44-21 asks for the set to be quoted):

```python
HAND_STRICTER: Final[frozenset[str]] = frozenset(
    {
        "sealed_at_utc:calendar_invalid",
        "row_reason_code:differs",
        "cause_code:assembly_without_cause",
        "cause_code:raised_with_cause",
        "cause_code:set",
    }
)
```

## Pinned sites edited, with the ruling each cites

- **`src/hayes_verify/run_service_terminal.py`** (R44-01 (c), D44-19):
  - the two constants;
  - their `BLOCKED_CODES`, `CAUSED_CODES` and `STATE_OF_CODE` entries;
  - the comment "nine entries" -> "eleven entries";
  - one docstring bullet;
  - the `cause_code` docstring sentence now reads "or the resume cause below, else null for the
    service's own checks".

  `LEDGER_LIMITATION` is untouched (R44-02).
- **`schemas/run_service_terminal_record.schema.json`** (R44-01 (c)), by script:
  - the two codes, in order, in the `oneOf[1]` root enum and the 21 row enums;
  - BLOCKED `cause_code` is now a deep copy of FAILED's.
- **`tests/test_run_service_terminal.py`** (numstat `12	4`):
  - `test_the_code_table_is_complete_and_shaped`: the four count/`CAUSED_CODES` edits (R44-01 (c),
    D44-19);
  - DS-4 site 2: the two `causes` entries, `"HAYES_CODE_COMMIT"` and `"SVC_AUTHORIZATION_EXPIRED"`
    (R44-11);
  - DS-4 site 3: `"cause_code:set"` in `HAND_STRICTER` (R44-11, R44-21).
- **`tests/test_run_service_entry.py`** (numstat `58	2`; the removed lines are the old count
  assert and the old `if row[2] == "BLOCKED":`):
  - the two MATRIX rows after `blocked_bound_file_not_pinned` and `(18, 12, 6)` -> `(20, 14, 6)`
    (R44-01 (a));
  - two additive `_drive` branches: `store.submit_request`, then the run with
    `sha1(b"phase 44 other hayes commit")` or at `2026-11-02T00:00:00Z` (R44-01 (a));
  - DS-4 site 1, exactly as 44-06 states it, plus `import re` for its full-match (R44-11).
- **`src/hayes_verify/run_service_entry.py`**:
  - `replay`'s BLOCKED branch: a new first branch for the two resume codes binds
    `stored_record["cause_code"]`, with a comment; every other BLOCKED code keeps its derivation
    (R44-01 (d));
  - the remaining Task 2 edits (plan exception (d)).
- **`tests/test_run_service_replay.py`** (numstat `50	0`, R44-01 (d)):
  - `test_a_drift_blocked_run_replays_from_its_stored_record`;
  - `test_a_resume_authorization_blocked_run_replays_from_its_stored_record`;
  - their shared private helper.

No other existing assertion went red.

## Deviations from Plan

1. **[Plan text, ruling R44-21 (DS-14)] The `"cause_code:set",` grep prints 2, not 1.**
   - **Problem:** at HEAD `86d95b6696` the grep already printed `1`, because the existing
     `_blocked_mutations` label `("cause_code:set", _set(...` is followed by a comma too. So the
     ruled site-3 edit gives `2` by construction.
   - **What happened:** I stopped under S15 with nothing committed, and the developer ruled
     "Accept 2: label + member (Recommended)" (R44-21, committed at `f3716aeb4c`).
   - **Result:** the acceptance now reads `2`: the unchanged label and exactly one
     `HAND_STRICTER` member, quoted above.
2. **[Discretion] `_resume_drift` is total.** If `chain.manifest_for` raises TypeError or
   ValueError, the fresh manifest is None. `recovery.manifest_drift` then names `REQUEST_DIGEST`,
   the first binding. This is unreachable for a request whose run id matched a stored manifest,
   and the plan specifies the function's return type.
3. **[Discretion] `_spent_by_another_run`.** It returns False when the ledger has no record, and
   lets a store refusal propagate. In the race path, a propagated refusal reaches the tail's
   existing handler (exit 33).
4. **[Discretion] The caller errors sit inside the handlers' `try`, after the manifest parse.**
   - TypeError and ValueError are not `StoreRefusedError`, so they propagate.
   - Nothing is written before them: `_on_disk_state` and the manifest parse only read.
   - `test_resume_raises_the_same_caller_errors_before_writing` pins this.
5. **[Wording] Docstrings.**
   - The entry module's "Existing runs" paragraph no longer says the fresh path holds the run
     "until plan 44-07 takes it over".
   - A "Resume" paragraph was added to the entry module, and a pre-consumption paragraph to
     `_existing_run`.
   - The `_existing_run` hand-over comment now names only START_FRESH.
   - The resume test file's module docstring gained a "Before consumption" bullet, and its
     "does not prove" sentence no longer names plan 44-07.

   None of these lines spells `except Exception`.
6. **[Additive] Imports.** `import re` was added to the entry test, for DS-4 site 1's full-match.
   `MISMATCH_DIRECTORY` was added to the resume file's import from `demo3_fixture_run_corpus`.
7. **[Lint, by hand] Ruff findings in the resume file's first draft.**
   - Ruff reported `RUF059` (unused `run_id` unpackings in the new tests) in two passes: three
     findings, then two more once those were renamed. In all, I renamed seven unpackings to
     `_run_id`, which included the two refused legs that had not yet been flagged.
   - It also reported one format finding, a signature that fits on one line, which I joined by
     Edit.
   - No `--fix` was used.

**R44-17.** The guard's one-pytest message never appeared, so there were no R44-17 occurrences. No
runtime denial occurred.

**Background runs.** Every test run was started with a `ps` count of 0 beforehand. Each was
launched through `run_in_background` into `$SP` and read only from its summary line. To wait, I
used a bounded foreground loop over the output file, and each completion notice arrived before
the next launch.

**Disarms.** Every disarm is a `monkeypatch.setattr` through the fixture parameter, followed by
`monkeypatch.undo()`:

| Test | Seam rebound | Refused | Disarmed | Restored |
|---|---|---|---|---|
| `test_the_drift_check_is_load_bearing` | `_resume_drift` | BLOCKED | SEALED | BLOCKED |
| `test_the_resume_authorization_check_is_load_bearing` | `_resume_authorization_refusal` | BLOCKED | SEALED | BLOCKED |
| `test_the_race_loser_seal_is_load_bearing` | `_spent_by_another_run` | BLOCKED, exit 30 | exit 33 `STORE_RECORD_EXISTS`, stays at AUTHORIZED | BLOCKED |

The six planted-binding cases rebind `chain.manifest_for` the same way. No tracked file was edited
to disarm.

**Backups.**
- `$SP/44-07-bak-*` with `$SP/44-07-bak.sha256`, taken at HEAD before any edit.
- `$SP/44-07-bak2-*` with `$SP/44-07-bak2.sha256`, taken after commit A for Task 3.
- None was needed.
- The WIP note is `$SP/44-07-wip.md`.

## TDD gate compliance

Tasks 2 and 3 are `tdd="true"`. The plan orders them as a `feat` commit (A, with the ruled pin
edits and the replay tests) followed by a `test` commit (B), so no failing `test(...)` commit
comes before `feat(...)`. This is the same shape as 44-05. The RED legs are in memory: the three
load-bearing tests above. Each shows the refusal disappear when its seam is disarmed and come back
once it is restored.

## Threat surface

There is no new surface beyond the plan's threat model. Each mitigation the plan names is a test
that now exists and passes:

| Threat | Test |
|---|---|
| T-44-07 | `test_resume_refuses_a_changed_binding` (ten bindings), `test_the_drift_check_is_load_bearing` |
| T-44-07b | `test_resume_appends_then_compares_then_rechecks_the_authorization` |
| T-44-08 | `test_resume_rechecks_the_authorization_at_the_resume_instant`, `test_the_resume_authorization_check_is_load_bearing`, `test_a_run_whose_authorization_another_run_spent_seals_blocked_at_resume` |
| T-44-01b | `test_the_ledger_race_loser_seals_blocked_at_once_and_consumes_nothing`, `test_the_race_loser_seal_is_load_bearing` |
| T-44-08b | `test_resume_raises_the_same_caller_errors_before_writing` |
| T-44-28 | `test_a_blocked_resume_is_final_and_its_duplicate_returns_30` |
| T-44-29 | the two replay tests |
| T-44-25d | the Task 1 and Task 2 acceptance commands above |

## Known Stubs

None. `_existing_run` returns None only for START_FRESH, which needs no manifest, so the probe
never reaches it.

## Self-Check: PASSED

- `git log` contains `dbe1f9895f` and `8655d1a3a6`. All eight modified files exist at those
  commits.
- Porcelain is 269 = N0 + 1, this uncommitted SUMMARY.md.
