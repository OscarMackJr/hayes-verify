---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 13
subsystem: REGEN (tests/test_ems_v2_output_regen.py) -- --apply refusal path
tags: [gap-closure, WR64-03, CR64-01, D64-05, WOUT-01]
requires: [64-12 (C64-G1, CHECK64R2 the check of record)]
provides: [halt_reasons, committed_halts, apply_plan(halts=...) refusal, main --apply halt refusal, admitted_ids malformed-heading refusal]
affects: [tests/suite_shards.json REGEN shard `collected` figure (5 short, not edited here)]
key-files:
  modified:
    - tests/test_ems_v2_output_regen.py
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-13-SUMMARY.md
decisions: []
metrics:
  tasks: 2
  completed: 2026-11-25
---

# Phase 64 Plan 13: REGEN --apply refuses a halting record Summary

REGEN `--apply` now refuses, with exit 3 and before `regenerate` runs or anything is written, when the committed
`64-WOUT-RULINGS.md` holds a selected `Stop` (with ` (Recommended)` stripped), a selected `Not ruled.`, or any `## ` line
that is not a section heading `## <ID> -- `. `apply_plan` takes the halt reasons as a required keyword-only argument
and raises `ApplyRefused` when it is non-empty. `admitted_ids` raises `RecordError` on a malformed heading, which
closes the CR64-01 class inside REGEN. This closes WR64-03.

Dispatch: governed by `.planning/v6.5-DISPATCH-RULE.md`; permitted paths `tests/test_ems_v2_output_regen.py` and
this SUMMARY. G0 `6868b854b451f22c33bfa418f67d033703b72200`; PLAN_BASE `c2e67742534f39b9f5ef2aeafaa76073f04178c5`
(measured at Task 1 start, equal to the orchestrator's dispatch measure). SCRATCH
`/c/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64`.
No Python path argument used SCRATCH, so the `C:/...` substitution was not needed.

## Commits

| Commit | Task | Paths |
|--------|------|-------|
| `35d9030fea7352d05f6bd901165daaf67cada80d` (C64-G2) | Task 1: `test(64-13): REGEN --apply refuses a halting record (WR64-03) and a malformed section heading (CR64-01 in REGEN)` | `M tests/test_ems_v2_output_regen.py` |
| this SUMMARY commit | Task 2 | `A .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-13-SUMMARY.md` |

REGEN sha256: `56b7c6f15234d545c2a252c3441a3bcb0e504b1537bb6e8319590230e21bc9d9` at PLAN_BASE, and
`f02fa15a970d9fcaaa14c09e2d5c1e04eccc67b0d6a18a5ba28f3c115d5a1727` at C64-G2 (+144 / -10 lines).

## What changed in REGEN

1. `SECTION_HEADING = r"^## (\S+) -- "`, `_malformed_headings(lines)`. `admitted_ids` uses the constant.
2. `halt_reasons(text) -> list[str]` (pure). For each CR-stripped line in order, it returns
   `"malformed section heading <line!r>"`, `"Not ruled."` or `"Stop"`.
3. `admitted_ids`: before its section loop, it raises `RecordError("malformed section heading ... (CR64-01)")`.
4. `committed_halts()`: `halt_reasons` of the record blob at HEAD, or `[]` when the record is absent.
5. `apply_plan(ids, admitted, table, fresh, tree, *, halts: list[str])`: keyword-only, no default. Its first statement
   raises `ApplyRefused("the committed record halts (D64-05): " + "; ".join(halts))`. The three call sites in
   `test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line` gained `halts=[]`, and the `main` call site passes
   `halts=halts`.
6. `main --apply`: right after `committed_admission()` and before `regenerate`, it computes `halts = committed_halts()`.
   If that is non-empty, it prints `refused: the committed record halts (D64-05): ...` to stderr and returns 3.

No other REGEN behaviour changed. All 12 pre-existing REGEN tests pass. The only change to them is the three
`halts=[]` call sites.

## The five new tests and what each proves

| Test | Proves | In-memory disarm/restore reading |
|------|--------|----------------------------------|
| `test_the_halt_reasons_name_stop_not_ruled_and_malformed_headings` | Over a record holding P01 `Stop` and N07 `Not ruled.`, `halt_reasons` gives `["Stop", "Not ruled."]`, and the same with CRLF line endings. With W13's heading written `## W13 - some/path` and `## W13 – some/path` (en dash), it gives the malformed-heading reason followed by those two. | Each cause removed in memory removes exactly its own reason: P01 `Keep old` gives `["Not ruled."]` and N07 `Keep red` gives `["Stop"]`. `Stop (Recommended)` is still `Stop`. The all-answered record gives `[]` and still admits `{"W09", "N01"}`. |
| `test_admitted_ids_refuses_a_malformed_heading` | `admitted_ids` raises `RecordError` (match `malformed section heading`) for both malformed W13 variants (T-64-131). | Control: the well-formed record admits `{"W09", "N01"}`. Restore: re-writing the planted heading well-formed parses again to `{"W09", "N01"}`. |
| `test_apply_refuses_a_halting_record` | `apply_plan(["W09"], {"W09"}, {}, {}, {}, halts=["Stop"])` raises `ApplyRefused` matching `the committed record halts \(D64-05\): Stop` (T-64-130). | With `halts=[]`, the same call raises `ApplyRefused` matching `has no entry in the committed edits table`. The halt is therefore the refusing cause (T-64-134). |
| `test_main_apply_refuses_a_halting_record_before_regenerating(monkeypatch: pytest.MonkeyPatch, tmp_path, capsys)` | The test patches `committed_halts` to `["Stop"]`, `regenerate` and `apply_plan` to raise AssertionError, and `_inside_repository` to `False`. `main(["--work", <tmp>/work, "--apply", "W01"])` then returns 3, prints the refusal to stderr, and leaves the work dir empty. | With `committed_halts` re-patched to `list` (gives `[]`), the same call raises `AssertionError("regenerate ran")`, so the refusal is the halt (T-64-134). |
| `test_the_committed_record_does_not_halt_and_admits_21_ids` | Over the real `64-WOUT-RULINGS.md` at HEAD, `halt_reasons == []` and `admitted_ids == {N01..N07, W01..W14}`. This was rehearsed over the ruled record (T-64-132). | With a selected `"Stop"` line planted in memory, the result is `["Stop"]`. With `## W13 - planted` planted, the result is `["malformed section heading '## W13 - planted'"]`. |

Every disarm leg runs in memory through the `monkeypatch` parameter or a different in-memory text. None uses
`with ... as monkeypatch:`, rebinds `monkeypatch`, or writes an on-disk mutant. REGEN imports neither `demo1b_run` nor
`ems_v2_decision_reader`.

## RED readings (stubs: `halt_reasons` and `committed_halts` returning `[]`, `apply_plan`/`main` not refusing, `admitted_ids` unchanged)

Command: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <the five nodes>`. The venv process
count was 0 before launch. It ran in the background, unpiped, writing to `$SCRATCH/64-13-red-out.txt`. Exit file:
`PYTEST_EXIT=1`. Summary line: `5 failed in 2.63s`. Every failure was an assertion, with no ImportError, NameError
or collection error:

```
E       AssertionError: assert [] == ['Stop', 'Not ruled.']
E           Failed: DID NOT RAISE <class 'test_ems_v2_output_regen.RecordError'>
E       AssertionError: Regex pattern did not match.
E        Regex: 'the committed record halts \\(D64-05\\): Stop'
E        Input: 'W09 has no entry in the committed edits table'
E       AssertionError: regenerate ran
E       AssertionError: assert [] == ['Stop']
FAILED tests/test_ems_v2_output_regen.py::test_the_halt_reasons_name_stop_not_ruled_and_malformed_headings
FAILED tests/test_ems_v2_output_regen.py::test_admitted_ids_refuses_a_malformed_heading
FAILED tests/test_ems_v2_output_regen.py::test_apply_refuses_a_halting_record
FAILED tests/test_ems_v2_output_regen.py::test_main_apply_refuses_a_halting_record_before_regenerating
FAILED tests/test_ems_v2_output_regen.py::test_the_committed_record_does_not_halt_and_admits_21_ids
5 failed in 2.63s
```

The committed-record test is red under the stub through its planted-Stop leg (`assert [] == ['Stop']`). Its first
two assertions are the no-misfire guard and hold with or without the fix.

## GREEN, lint and line-length readings

- REGEN alone (`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py`,
  venv count 0 first, background, unpiped, output to `$SCRATCH/64-13-regen-out.txt`): `PYTEST_EXIT=0`, summary
  `17 passed in 39.21s`, no FAILED or ERROR line. Each of the five new tests is PASSED (count 1 each).
- `./.venv/Scripts/python.exe -m ruff check tests/test_ems_v2_output_regen.py`: `All checks passed!`. Never run with
  `--fix`. One PIE807 finding on a draft `lambda: []` was fixed by hand to `list` before the RED run.
- `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py`
  (venv count 0 first): `PYTEST_EXIT=0`, summary `8 passed in 12.81s`.

## Task 1 automated verify (as written; output verbatim)

```
PYTEST_EXIT=0
17 passed in 39.21s
1
1
1
1
1
All checks passed!
PYTEST_EXIT=0
8 passed in 12.81s
M	tests/test_ems_v2_output_regen.py
ONLY_REGEN
PROBLEMS 0
```

The last line is CHECK64R2 (`$PH64/64-DISPATCH-CHECK-R2.py.txt`) `--end HEAD` at C64-G2: `PROBLEMS 0`.

## Enforcing scratch scripts

None. Every acceptance criterion and threat row is enforced by a named REGEN test, a named command
(`git diff --quiet ... && echo ONLY_REGEN`, `ruff check`, the line-length regression test) or CHECK64R2, which is a
committed file. No scratch script was written.

## Note on the suite manifest (plan-checker INFO)

After C64-G2, the `collected` figure of the REGEN shard in `tests/suite_shards.json` (the shard whose `files` list
holds `tests/test_ems_v2_output_regen.py`, manifest line 113) is **5 short** of the real collection. REGEN collects 17
nodes where it collected 12, because the five new nodes are counted nowhere. This plan's permitted paths do not
include the manifest, so it was not edited. A later manifest ruling or full-run check must expect that 5-node gap.

## Note on the full governed run

The five new REGEN nodes did not exist at the 64-09 full governed run (F `2fa5dfca9d`). They are no-baseline nodes,
proven only by this targeted REGEN run (17 passed). Whether a further full governed run is wanted is the developer's
call, not this plan's. No executor ran the full suite.

## Deviations from Plan

- None in scope or paths.
- Agent pick, recorded here: the main-path test also patches `apply_plan` to raise, and reads stderr through
  `capsys`. Both are in memory and strengthen "writes nothing".
- Agent pick, recorded here: the committed-record test carries two planted in-memory legs, so it has a disarm reading
  like every other new check.

## Threat Flags

None. No new surface; the change only adds refusals.

## Self-Check: PASSED

- `tests/test_ems_v2_output_regen.py` modified at `35d9030fea`. `git show --name-status --format= HEAD` at that commit
  printed exactly `M	tests/test_ems_v2_output_regen.py`.
- CHECK64R2 `--end HEAD` printed `PROBLEMS 0` at C64-G2.
