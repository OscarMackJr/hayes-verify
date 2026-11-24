---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 01
subsystem: v6.5 dispatch governance
tags: [dispatch-check, WOUT-01, D64-09, R64-04, RV24]
requires: [P0 065d493be4]
provides: [CHECK64 (64-DISPATCH-CHECK.py.txt) as the dispatch check of record, R64-01/R64-04/R64-06 verbatim in the dispatch rule, RV24 wording]
affects: [64-02..64-10 (every later plan runs CHECK64)]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK.py.txt
  modified:
    - .planning/v6.5-DISPATCH-RULE.md
    - tests/test_ems_v2_run_records_purity.py
decisions:
  - "s52 retargeted to tests/test_run_service_request_gates.py under the developer's ruling 'Retarget to seam path (Recommended)', 2026-11-24 (quoted in full under Deviations)"
metrics:
  completed: 2026-11-24
  tasks: 3
---

# Phase 64 Plan 01: CHECK64, the R64 dispatch-rule record, and the RV24 wording -- Summary

CHECK64 is a copy of the Phase 63 dispatch check with these additions:
- the WOUT-01 admission leg D11. Edits are identified by (path, line, old). The content check matches whole admitted ids per path. Completeness is enforced once 64-APPLY-RESULT.md exists;
- the D64-09 revision of D7, which reverts the ruled S2 items and then runs the inherited comparisons;
- the R64-04 revision of D10, which admits the W09 constant edits and one apply commit.

The dispatch rule now quotes R64-01, R64-04 and R64-06 verbatim, as an append. The RV24 correction is in
`_rulings_text`'s docstring and RV20 comment.

Dispatch rule cited: `.planning/v6.5-DISPATCH-RULE.md`. Permitted paths (64-01): tests/ `tests/test_ems_v2_run_records_purity.py`;
.planning/ `.planning/v6.5-DISPATCH-RULE.md`, `$PH64/64-DISPATCH-CHECK.py.txt`, `$PH64/64-01-SUMMARY.md`; nothing else.

## Commits

| Task | Commit | Name-status |
|------|--------|-------------|
| 1+2 (C64-1) | `85d234faee7f9badf800c5ca96e509b88b3404a5` | `A $PH64/64-DISPATCH-CHECK.py.txt`, `M .planning/v6.5-DISPATCH-RULE.md` |
| 3 (C64-2) | `a089f88155e3f13e2ec4b23739a16e878f5fb4f3` | `M tests/test_ems_v2_run_records_purity.py` |
| SUMMARY | this commit | `A $PH64/64-01-SUMMARY.md` |

PLAN_BASE = `e9f1359d29afb1d5cce42737ece09234658c1ed9`; P0 = `065d493be482a22c505c8203153b5ad3bcedc119`.

Byte facts:
- Dispatch rule: 17460 B `f1f3a8f7...8ada` -> 21835 B `c71538fcd60dfb9baff8ef8211da51626f69815d7508f3b2d14191acb089fee3`, no CR. The file at PLAN_BASE is a byte prefix of the new file.
- CHECK64 at C64-1: `ad0f2cd1334f3bb6c7e622e9746342d258ed395bf957b28ca91e9923c54957ce`.
- Purity test: 60725 B `796f80c0...d778` -> 60780 B `f75a92524845f63ab6fe7be4c673fcc4ebdaa09895d1a609b9e32104e6cd3615`.

## Verify outputs

**Task 1 `<automated>`.** Run as written, with the variables set, before C64-1 and after the s52 retarget:
```
RULE_APPEND_OK
SELF_EXIT=0
1
1
SELF-TEST 120/120
1
1
P0_OK
```

**Task 2 `<automated>`.** Run as written, after C64-1:
```
SELF_EXIT=0
1
control-D7-ruled 1
control-R64 1
control-dup-lines 1
control-subset 1
control-ruled-unapplied 1
control-partial-apply 1
mutant-half-id 1
mutant-split-id 1
mutant-incomplete-at-apply-result 1
mutant-noop-edit 2
SELF-TEST 120/120
END_EXIT=0
1
PROBLEMS 0
A	.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK.py.txt
M	.planning/v6.5-DISPATCH-RULE.md
```
- `git diff --quiet $PLAN_BASE HEAD -- $PH63/63-DISPATCH-CHECK.py.txt` exits 0 (CHECK63_UNTOUCHED).
- `grep -c FAIL` on the self-test output prints 0.

Self-test control lines:
```
control-A OK sha256 e3fe58a6c18a242da390521da7ae3da1278b5cb9006833ea97b97273740134c7 indexes [43, 44]
control-B OK ems_v2 rows at base 7
control-R63 OK
control-D7-ruled OK
control-D7-unmeasured OK
control-R64 OK
control-ruled-unapplied OK
control-partial-apply OK
control-subset OK
control-dup-lines OK
control-unanswered OK
COVERAGE OK sub-rules=90 mutated=89 unreachable=1
SELF-TEST 120/120
```
Each new sid prints armed / disarmed / restored. The sids and the mutants that target them:
- D2.r6401: s94.
- D2.r6404: s95.
- D4.candidate: s96.
- D4.new: s97 (the Phase 64 admission is limited to CANDIDATE_OUTPUTS).
- D7.object: mutant-D7-off-description, expecting D7.object and D7.lines.
- D7.ruled_values: mutant-D7-partial.
- D7.question: mutant-D7-question.
- D7.ruled_row: mutant-D7-row-unruled.
- D10.content: mutant-w09-unaccepted.
- D10.commit: mutant-w09-two-apply-commits.
- D11.pre_edits: mutant-pre-edits.
- D11.edits_parse: mutant-edits-start, mutant-edit-off-line, mutant-dup-site-missing, mutant-noop-edit-line, mutant-noop-edit-whole.
- D11.edits_frozen: mutant-edits-twice.
- D11.record_parse: mutant-record-dup-id.
- D11.question: mutant-record-question.
- D11.label: mutant-record-label.
- D11.content: mutant-half-id, mutant-split-id.
- D11.complete: mutant-incomplete-at-apply-result.
- D11.commit: mutant-apply-not-from-rulings.
- D11.stop: mutant-stop-then-apply, mutant-not-ruled-then-apply.
- D11.newgold: mutant-newgold-unadmitted.

Measured in the self-test:
- crash_matrix `94826fc0` sites at lines [1574, 1968, 3892, 3960, 3987, 4041, 4047, 4053, 4059, 4065], 10 in all, and :3892 equals :3960.
- The REGEN-row manifest is 16280 B, sha256 `f814d39cc357f15129e29ff2c36b057bc77d7285d0f294af06b00b7bbc8f1c8b`.

**CHECK64 `--end HEAD` at C64-1:**
```
PLANS 28
INFO D11 not yet applicable
INFO D11.complete not yet applicable
PROBLEMS 0
```

**63-check reading.** `63-DISPATCH-CHECK.py.txt --end HEAD` at C64-1 exited 1 with `PLANS 28` and `PROBLEMS 23`:
- 11 `[D4.new]` and 11 `[D4.new_glob]`, for 64-07's 11 outside-seam candidate outputs;
- 1 `[D4.r6303]`, for 64-07's `tests/test_run_service_command.py`.

This is exactly the planner's pre-registered 23. CHECK64 clears them, so the 63 check is no longer the check of record.

**Task 3 `<automated>`.** Recorded before this commit; the verify is re-run after it and reported to the orchestrator:
- `$SCRATCH/64-01-rv24check.py e9f1359d29afb1d5cce42737ece09234658c1ed9` printed `DIFFERING LINES [1175, 1176, 1180, 1181, 1182]` and `RV24_OK`, exit 0.
- `PYTEST_EXIT=0`. Summary line: `68 passed in 10.41s` (`tests/test_ems_v2_run_records_purity.py` and `tests/test_lint_line_length_regression.py`), with 0 FAILED/ERROR lines.
- `ruff check tests/test_ems_v2_run_records_purity.py`: `All checks passed!`.
- CHECK64 `--end HEAD` at C64-2: `PROBLEMS 0`.
- `git diff --quiet $PLAN_BASE HEAD -- $PH63/63-REVIEW-RULINGS.md` exits 0.
- WREG-PIN exits 0 in both forms (commit and worktree).

Porcelain snapshots. The before figures were 268 / 292 and `d84eeab9...2b8e62`. The after-snapshots and their `cmp` are taken after this commit; the results are in the executor's report to the orchestrator.

## RV24 wording (D64-08)

Only lines 1175-1176 (the docstring) and 1180-1182 (the RV20 comment) changed: 5 lines in, 5 lines out. The module AST
minus the docstring is unchanged, and so is the line count. `63-REVIEW-RULINGS.md` was not touched. The new text reads:
the record is "committed at HEAD of the repository `--git-dir` names", and "this is this repository's committed
record only while the test's environment and `.git` object store are not controlled by an adversary
(RV18/RV22/RV24 class)".

## Enforcing scratch script (64-01 § Common, W12)

`$SCRATCH/64-01-rv24check.py`, sha256 `538ddf231408ebbaa25f04019a2dce26199c8c24ffcf92a63fcf37f9cbaad26a`:

```python
"""64-01 Task 3 enforcing check (T-64-05): the RV24 edit of tests/test_ems_v2_run_records_purity.py is wording only.

Usage: ./.venv/Scripts/python.exe -B <this> <PLAN_BASE>   (run from the repository root)
Prints RV24_OK and exits 0 only if: equal line counts; every differing line lies in 1175-1182; the module ASTs are
equal after removing the docstring (first body statement) of the one `_rulings_text` FunctionDef in each (fails if
that function is not found exactly once); no line over 100 columns; no CR; the word `adversary` present.
"""
import ast
import subprocess
import sys
from pathlib import Path

PATH = "tests/test_ems_v2_run_records_purity.py"


def strip_docstring(src: str) -> str:
    tree = ast.parse(src)
    fns = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "_rulings_text"]
    if len(fns) != 1:
        raise SystemExit(f"RV24_BAD _rulings_text found {len(fns)} times")
    fn = fns[0]
    first = fn.body[0] if fn.body else None
    if not (isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str)):
        raise SystemExit("RV24_BAD _rulings_text has no docstring")
    fn.body = fn.body[1:]
    return ast.dump(tree, annotate_fields=True, include_attributes=False)


def main() -> int:
    base = sys.argv[1]
    old_b = subprocess.run(["git", "show", f"{base}:{PATH}"], capture_output=True, check=True).stdout
    new_b = Path(PATH).read_bytes()
    problems = []
    if b"\r" in new_b:
        problems.append("CR present")
    old_s, new_s = old_b.decode("utf-8"), new_b.decode("utf-8")
    old_l, new_l = old_s.split("\n"), new_s.split("\n")
    if len(old_l) != len(new_l):
        problems.append(f"line count {len(old_l)} -> {len(new_l)}")
    else:
        diff = [i + 1 for i, (a, b) in enumerate(zip(old_l, new_l)) if a != b]
        if not diff:
            problems.append("no line differs")
        outside = [n for n in diff if not 1175 <= n <= 1182]
        if outside:
            problems.append(f"lines outside 1175-1182 differ: {outside}")
        print(f"DIFFERING LINES {diff}")
    long_lines = [i + 1 for i, line in enumerate(new_l) if len(line) > 100]
    if long_lines:
        problems.append(f"lines over 100 columns: {long_lines}")
    if "adversary" not in new_s:
        problems.append("the word adversary is absent")
    if strip_docstring(old_s) != strip_docstring(new_s):
        problems.append("module AST minus the _rulings_text docstring differs")
    for p in problems:
        print(f"PROBLEM {p}")
    print("RV24_OK" if not problems else "RV24_BAD")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
```

Helper scripts, not enforcing checks (sha256 only):
- `$SCRATCH/64-01-rule-append.py`: `e7a345418434fb9dd10bfa4a6f53a44f70c19bafe72d4328967d6f661f1f8e6f`. It made the dispatch-rule append and asserted the three section pins against 64-RULINGS-PLAN.md at PLAN_BASE.
- `$SCRATCH/64-01-rv24edit.py`: `91ea94f20a4de5dc5d8387a5b79353c672070c4eb7dca775849106112d2ee075`.

## Deviations from Plan

**1. STOP, then a developer ruling: inherited strict mutant s52 retargeted.**

The first full self-test read `SELF-TEST 119/120`:
```
s52 FAIL armed sids ['D4.seam_absent', 'D4.seam_absent'], expected ['D4.seam_absent']
```
- Cause: s52 marks `tests/test_run_service_entry.py` absent at BASE for every plan, and since P0, 64-07-PLAN.md also lists that path.
- The unedited 63 check gives the same two problems; this was measured in memory with `$SCRATCH/64-01-s52-probe.py`.
- The executor stopped before committing anything. The orchestrator asked the developer, and the executor applied only the ruled change.

The ruling, verbatim (as relayed by the orchestrator from its own AskUserQuestion, 2026-11-24):

**Question as asked (verbatim):** "Plan 64-01 STOP: CHECK64's self-test reads 119/120. The one failure is the inherited Phase 63 mutant s52 (D4.seam_absent). It marks tests/test_run_service_entry.py absent at BASE for every plan, and since P0, plan 64-07 also lists that path, so the mutant fires twice: ['D4.seam_absent', 'D4.seam_absent'] where it expects one. This is not caused by 64-01's edits; it is the same class as s56, which you ruled to retarget at Phase 63 ('Tests seam path'). The plan doesn't cover changing an inherited mutant. How should s52 be fixed?"

**Options offered, in order:**

- `Retarget to seam path (Recommended)` -- "Point s52 at tests/test_run_service_request_gates.py, a seam path that no v6.5 plan lists, in the same form as s56. The expected result stays one D4.seam_absent, the mutant no longer depends on the plans in the tree, and the change is recorded in CHECK64's header. The executor then resumes 64-01: re-run verifies, commit C64-1, then Task 3."
- `Expect two firings` -- "Keep s52's target and change its expected list to ['D4.seam_absent','D4.seam_absent']. This ties the mutant to 64-07 listing the path."
- `Stop the phase` -- "Halt 64-01 here for replanning. The uncommitted dispatch-rule append and CHECK64 stay in the tree for your review."

**Option selected (verbatim):** "Retarget to seam path (Recommended)"

**Free-text notes (verbatim):** none

Applied as ruled:
- s52's `list_on` and `be` target is now `tests/test_run_service_request_gates.py`, and its expected list is still `["D4.seam_absent"]`.
- An s56-style comment citing the ruling sits above s52, and the change is recorded in the header paragraph.
- Measured: no v6.5 plan lists `tests/test_run_service_request_gates.py` in files_modified (count 0).

**2. [Rule 3, implied by the plan's D10 design] s92 and control-R63 name C63-4.**

The revised D10.commit identifies the records-install commit by its hash. So 63's synthetic id "c1" was replaced by `C63_4` in s92 and control-R63. s93 keeps "c1", and it still fires D10.commit. This is recorded in the header.

**3. [Rule 3, implied by D7.ruled_row] Inherited manifest mutants carry an S1 record.**

`manifest_case`, `list_end_case` and `first_entry_case` now set a synthetic S1 `Add the row` record for their synthetic row. Without it, the new D7.ruled_row sid would also fire on s70-s81. This is recorded in the header.

**4. D10.content reads E63, not BASE.**

As the plan specifies, D10.content admits only the E63 bytes, or the E63 bytes with every W09 edit under a W09 Accept. It no longer admits `rev == BASE` bytes, which 63's predicate did.

**5. Task order.**

Task 1 and Task 2 were written in one pass. Task 1's verify was run on the complete CHECK64, before C64-1 as the plan orders.

## Design notes (agent readings, not rulings)

- **D11.content and D11.complete.** When `D11.edits_parse` finds a structural failure (the table is not parsable, or its ids are not the 22 in order), the table is treated as unusable and these two checks are skipped. `D11.edits_parse` reports the failure. Semantic findings (old not at its line, literal count, overlap, no-op) leave the table in use.
- **D11.commit.** A content commit descending from the edits commit must descend from some rulings commit. The record at that commit must admit every content path the commit touches.
- **D10.commit.** The single later commit must descend from the first rulings commit that admits W09, and must touch only admitted paths.
- **Record and packet sources are optional.** `64-SUITE-*`, `64-WOUT-*` and `64-APPLY-RESULT.md` are read with `show_opt`; when one is absent, that is a fact and not a LOAD problem.

## Known Stubs

None.

## Threat Flags

None. No network, auth, or trust-boundary surface was added. Everything this plan added is governance text and an offline check.

## Self-Check: PASSED

- The three committed files exist.
- C64-1 `85d234faee` and C64-2 `a089f88155` are in `git log`.
- STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched.
