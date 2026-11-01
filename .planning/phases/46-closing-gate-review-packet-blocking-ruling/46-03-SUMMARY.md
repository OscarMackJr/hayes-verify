---
phase: 46-closing-gate-review-packet-blocking-ruling
plan: 03
subsystem: closing-gate
tags: [SGATE-02, gate, multi-select, R46-01, R46-02, R46-04, R46-05, D46-02, D46-04, D46-12]
requires:
  - 46-02 (single-select record grammar in tests/v6_closing_gate.py)
provides:
  - tests/v6_closing_gate.py (parse_multi_selection, render_multi_selection, ruled_multi_selection, ruled_multi_value, pair_state, CONTRADICTORY/CONSISTENT/INCOMPLETE, PAIR_ITEMS, REQUIRED_ITEMS, gate_problems, PROVENANCE_PROBLEM, REHEARSAL_TEXT, REHEARSAL_FORM_NAMES, rehearsal_forms, rehearse)
  - tests/test_v6_closing_gate.py (37 tests)
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md (the unruled skeleton, written by write_skeleton)
affects: [46-04, 46-05, 46-06, 46-07, 46-08]
tech-stack:
  added: []
  patterns: [additive grammar layer beside Phase 38's single-select lines, in-memory rehearsal applied call by call, RED over first drafts with checks absent, in-memory monkeypatch disarm legs]
key-files:
  created:
    - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
  modified:
    - tests/v6_closing_gate.py
    - tests/test_v6_closing_gate.py
    - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-RED-OBSERVATIONS.md
decisions:
  - "R46-04 (developer): the 46-02 test inputs at L494-546 were amended so ACCEPT_WHY is always applied with ACCEPT \"Do not accept\" in the same answers; every property is still checked."
  - "R46-05 (developer): ruled_value(NEXT) is NOT_RULED when the pair is contradictory or NEXT is unanswered, otherwise the mapped values joined by \"; \"; ruled_multi_value gives the tuple."
  - "The gate_problems load-bearing leg uses a provenance line that names AskUserQuestion but is not the orchestrator's sentence, because a removed provenance line is also caught by the 46-02 grammar."
metrics:
  duration: about 1 h 40 min, including the S12 stop and the ruling
  completed: 2026-11-01
---

# Phase 46 Plan 03: Multi-select NEXT, gate_problems and the rehearsal Summary

NEXT is now recorded as a verbatim `**Options selected (verbatim):** "a"; "b"` line, or the
selection is refused. If NEXT_NONE is `None now -- close v6.0 only` and NEXT holds any step, both
answers stay recorded and both items read CONTRADICTORY / NOT_RULED. ACCEPT_WHY exists only after
ACCEPT is `Do not accept`. `gate_problems` is the SC2 predicate under R46-02. It returns 13
problems on the skeleton, and `[]` on every complete rehearsed form. All 13 rehearsed forms pass
every record check in memory. The unruled record is on disk, written by `write_skeleton`.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 | 6c97668a78 | feat(46-03): multi-select NEXT grammar, the NEXT/NEXT_NONE pair rule and the conditional ACCEPT_WHY |
| 2 | 4634ac3603 | feat(46-03): gate_problems predicate and the in-memory rehearsal over every answered form |
| 3 | 6cd832bce6 | feat(46-03): unruled closing-gate record written by write_skeleton, bound by the committed-record test |

- N0 was 268 at the first dispatch (HEAD 75427a7917) and 268 at the resume (HEAD d5e340e799).
- The porcelain count was 268 after each commit.
- Each commit lists exactly its three files (`git show --name-status`).

## S12 stop and the rulings

- **The stop.** The first dispatch stopped under S12 before any edit. Task 1's ACCEPT_WHY condition
  contradicted the 46-02 tests at L494-546: an in-memory probe refused all five of their inputs.
- **The rulings.** The developer ruled R46-04 ("Amend 46-02 inputs (Recommended)") and R46-05
  ("Use that reading"). The orchestrator recorded both in `46-RULINGS-EXECUTE.md` at d5e340e799.
- **The conflict, measured.** I ran the final module against the unamended tests:
  `3 failed, 12 passed`.

**46-02 lines changed under R46-04.** Line numbers are at d5e340e799, and nothing outside L494-546
was touched.

- **L495.** The NBSP refusal now applies `_with_trigger("ACCEPT_WHY", "Other", nbsp)`. The
  `__cause__` assertion is unchanged.
- **L498.** `recorded = _applied("ACCEPT_WHY", ...)` is now an `apply_answers` call over
  `_with_trigger(...)`, with the same `not_representable` flag. The NOT REPRESENTABLE,
  selection_kind, ruled_value and record_problems assertions are unchanged.
- **L504 and L505.** The two flagged refusals now pass trigger-bearing answers. Each is therefore
  refused for its own notes reason, not for the condition.
- **L515, L524 and L543.** `_applied(...)` became `_applied_with_trigger(...)`. Every loop
  assertion is unchanged.
- **Added lines.**
  - A comment line after L493.
  - The helpers `_with_trigger` and `_applied_with_trigger` after L508.
  - `every["ACCEPT"] = ("Do not accept", None)` after L528.
- **The 13-provenance count (L532).** It needed no change, because all 13 single-select items are
  still applied.

## Evidence

Every run used `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`
unless noted. The venv process count was 0 before each launch.

- **Task 1.**
  - **RED.** The first draft had the duplicate check, the contradiction rule, the conditional
    refusal and the conditional record problem absent. Result: `4 failed, 15 passed in 1.05s`, each
    on its own assertion (`DID NOT RAISE` and `'CONSISTENT' == 'CONTRADICTORY'`).
  - **GREEN.** `19 passed in 0.85s`. The final module's sha256 (`46c4cb6b...42d5`) matched the
    backup.
- **Task 2.**
  - **RED, draft A.** The three gate checks were absent: `2 failed, 21 passed`.
  - **RED, draft B.** The rehearsal was planted with CRLF output and a dropped form name:
    `4 failed, 19 passed`.
  - **GREEN.** `23 passed in 1.08s`. The final module's sha256 (`cf906bca...79ca2`) matched the
    backup.
  - **Acceptance one-liner.** It prints `13 ['do_not_accept_without_reason', 'partial_call_1']`.
- **Task 3.**
  - **The record.** `write_skeleton()` wrote it, and the check prints `True 0 NOT_PERFORMED`.
  - **The test file.** `37 passed in 1.16s` after the commit.
  - **No gate_problems call on disk.** `grep -n "gate_problems("` shows no call on text read from
    `CHECKPOINT_PATH`.
- **Rehearsal.** All 13 forms gave `record_problems == []`, PERFORMED, the skeleton header, no CR,
  the typed text round trip, and a NEXT line that re-renders identically: 0 failed.
- **Load-bearing legs.** All are in memory, through the `monkeypatch` fixture parameter.
  - `_duplicate_labels`.
  - `_is_contradictory`.
  - `_provenance_problems`.
  - `_unasked_problems`.
  - `as monkeypatch:` occurs 0 times.
- **Lint and shape.**
  - Ruff is clean on both files.
  - `tests/test_lint_line_length_regression.py` gave `8 passed` after each commit.
  - Max column is 100, LF only, no tab, ASCII, and one trailing LF.
  - `_reach_offenders` returns `{}`.
- **Other checks.**
  - The credential sweep with the record present: `29 passed in 48.94s`.
  - The shard partition, six_tools and completeness checks: `41 passed in 32.79s`.
  - The Phase 38/39 gate files show no change from `068b5237e1`: `EXIT=0`.
  - The `pyproject.toml src schemas contracts .gitignore` diff gives `EXIT=0`, and the
    conftest/`__init__` count is 0.
- **Module lines removed in Task 1.** Each is inside an extended function:
  - `asked_item_problems`: 2.
  - `record_problems`: 1.
  - `selection_kind`: 1.
  - `ruled_value`: 1.
  - `apply_answers`: 5.
  - `MULTI_SELECT_BODY_PROBLEM`, `MULTI_SELECT_REFUSAL` and `_RULING_LINE_PREFIXES` are
    byte-identical. The tuple gained one inserted line.
- **S13 after each task.**
  - The CLAUDE.md sha256 is `0555b210...3ee2`.
  - CLAUDE.md and tests/demo3_run_request_draft.py both show ` M`.
  - `git diff --quiet ba327723bc HEAD -- CLAUDE.md` gives `EXIT=0`.

## Deviations from Plan

**1. [R46-04, developer ruling] 46-02 assertions changed.** Task 1's "the test file is additive"
criterion does not hold for its commit: `git diff --numstat` shows 7 removed lines. All seven are
the R46-04 lines listed above. Tasks 2 and 3 are additive (0 removed).

**2. The gate_problems disarm leg.** The plan asks for disarming "the provenance requirement" so
that the removed-provenance form passes. But removing a line also breaks the 46-02 three-line
grammar, which `record_problems` checks, so no single in-memory disarm can make that form pass. The
leg therefore disarms `_provenance_problems` over a provenance line that names AskUserQuestion but
is not the orchestrator's sentence. It also asserts that the removed form stays caught under the
disarm. The main gate test still covers the removed, replaced, non-grammar-line and bad-date forms.

**3. The NEXT selection kind.** When Other is among NEXT's labels, `selection_kind` reads the Other
kind (OTHER_FREE_TEXT, OTHER_NOT_REPRESENTABLE or OTHER_NOT_RULED). Otherwise it reads
OFFERED_OPTION. A duplicate or unoffered label reads ASKED_UNANSWERED. The plan left this open.

**4. Two new refusal names.** `MULTI_SELECT_SHAPE_REFUSAL` and `SINGLE_SELECT_SHAPE_REFUSAL` carry
the new messages. `MULTI_SELECT_REFUSAL` stays defined but is no longer used. The orchestrator
confirmed this approach before the resume.

There was no runtime denial. No pinned or certified file changed, and no assertion changed outside
the R46-04 range.

## Notes for the orchestrator

- The provisional `tests/suite_estimates.json` row for `tests/test_v6_closing_gate.py` is still
  `5 passed in 0.41s`. The file now holds 37 tests. I left it alone; plan 46-07 refreshes it.
- The full suite was not run, which is not in this plan.

## Known Stubs

None. The record on disk is the intended unruled skeleton (D46-04), not a stub.

## Self-Check: PASSED

- Commits 6c97668a78, 4634ac3603 and 6cd832bce6 are in `git log`.
- `46-CHECKPOINT-CLOSING-GATE.md` exists and equals the skeleton.
- No test process is still running.
- This SUMMARY is uncommitted, so porcelain reads N0 + 1 = 269.
