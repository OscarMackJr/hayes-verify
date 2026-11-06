---
phase: 50-test-governance-expected-failures-nyquist
plan: 06
subsystem: test-governance
tags: [docstring-limits, shard-procedure, ur44-07, governance-record, htst-04]
requires: [50-05]
provides:
  - "D50-10: the eight Phase 40 checker limits stated in their functions' docstrings"
  - "D50-09 procedure half: nine bullets under SUITE-SHARD-PROCEDURE.md § Stated limits (4 -> 13)"
  - "50-GOVERNANCE-RECORD.md: UR44-07 addendum, accept rows, HTST-04 id map, closed-by-record items, CR45R2-I1 rename mapping"
  - "50-RECORD-CHECK.py.txt: PROBLEMS 0, SELF-TEST 6/6"
affects:
  - tests/test_suite_shard_signed_list.py
  - tests/test_suite_shard_completeness.py
  - .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-RECORD-CHECK.py.txt
  modified:
    - tests/test_suite_shard_signed_list.py
    - tests/test_suite_shard_completeness.py
    - .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md
decisions:
  - "Agent reading, not a ruling: CR40-15 is placed in preamble_digest (the review's File: line :976-984), not checkpoint_problems (ledger row 3), under the plan's differing-File rule"
  - "Agent reading, not a ruling: the CR40R4-10 stated limit names the remainder, because a test already compares each written output_sha256 with its file (tests/test_suite_shard_six_tools.py:1305)"
  - "Agent reading, not a ruling: only test_the_phase_45_ceiling_list_is_truthful is named as a Phase 45 ceiling check, the only test in that file whose body asserts the 3600-second ceiling"
metrics:
  started: 2026-11-06T18:01:04Z
  completed: 2026-11-06T18:20Z
  tasks: "3 of 3; 3 commits"
status: COMPLETE (no stop; disclosures 1-5 for the orchestrator's judgement)
---

# Phase 50 Plan 06: the records and prose that close HTST-04 Summary

The eight Phase 40 checker limits (D50-10) are stated in their functions' docstrings, with no code
or assertion change; the AST of both files is equal to `P0` once function docstrings are removed.
Nine D50-09 stated limits are in the shard procedure, prose only. `50-GOVERNANCE-RECORD.md` records
the D50-08 UR44-07 addendum (five rows `accept`, two re-pointed to tests that exist), the T-50-20
and T-50-43 accept rows, the 34 HTST-04 ids plus IN41-05 with HEAD `path:line`, the closed-by-record
items and the CR45R2-I1 rename mapping. `50-RECORD-CHECK.py.txt` checks it with six negative
controls. Items added: none; no test function was added, so no floor moved.

## Baseline

- `P0` = `a48c96d781`; `N0` = `268`; venv python processes at start `0`.
- `Q0` = `2815128e88` (`git log --diff-filter=A --format=%h -- $PH/50-PREREGISTRATION.md`).
- S1: `hayes_verify` resolves to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- § H re-measured at P0: procedure blob `98f38d8ecf8f8c08bec752fa5e4aee23e8024bf6`, 265 LF lines, §
  Stated limits `:259-265` with 4 bullets; template blob `6de48d7211c95dfedc017f5e04a99a8aa6ee85a7`.
- S7: `sha256sum CLAUDE.md` printed `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`
  at start and after every commit; both developer files ` M`, never staged.
- S3 backups (`$SP` = the session scratchpad's `50-06\`), each equal to its P0 file:
  `p50-06-signed-list.bak` `8b640867...07d1`, `p50-06-completeness.bak` `1bc713e7...4e68`,
  `p50-06-procedure.bak` `4631ede3...44b2`. No revert was needed.
- QUOTES re-measured from the source bytes (`$SP/p50-06-quotes.py`): all fourteen occur once, on
  the registered line, with the registered chars and sha256[:16]. No figure differed.

## Commits

| Task | Commit | Files (`git show --name-status --format= HEAD`) | Porcelain after |
|---|---|---|---|
| 1 | `831d11536d` docs(50-06): state the eight Phase 40 checker limits in their docstrings (D50-10) | `M tests/test_suite_shard_completeness.py`, `M tests/test_suite_shard_signed_list.py` | 268 |
| 2 | `0f57cb40f1` docs(50-06): record the D50-09 stated limits in the shard procedure (D50-09) | `M .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` | 268 |
| 3 | `1a0d10f762` docs(50-06): the UR44-07 addendum, the accept rows and the HTST-04 id map (D50-08, D50-06, HTST-04) | `A $PH/50-GOVERNANCE-RECORD.md`, `A $PH/50-RECORD-CHECK.py.txt` | 268 |

After every commit: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` printed
`EXIT=0`; the conftest/`__init__` check printed `0`; `git diff --quiet HEAD -- .planning/STATE.md`
exited 0 before each commit. With this SUMMARY written and uncommitted, porcelain is `269`.

## Runs (final summary line verbatim, read from the file, never through a pipe)

| Output | Scope | Final line |
|---|---|---|
| `r50-06-t1.txt` | Task 1: signed_list, completeness, completeness_bound, partition | `25 passed in 106.57s (0:01:46)` |
| `r50-06-t1-len.txt` | line length after commit 1 | `8 passed in 3.75s` |
| `r50-06-t2.txt` | Task 2: partition | `11 passed in 1.77s` |
| `r50-06-all.txt` | plan end: the eight files of 50-04's plan-end set | `129 passed in 315.32s (0:05:15)` |

- `r50-06-t1.txt`: 25 PASSED lines, 0 FAILED/ERROR (9 + 4 + 1 + 11, as registered).
- `r50-06-t2.txt`: PASSED line for
  `tests/test_suite_shard_partition.py::test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags`.
- `r50-06-all.txt`: 129 PASSED, 0 FAILED/ERROR; PASSED lines for both re-point targets.
- Tasks 2 and 3 touched no `.py` file, so the line-length test ran once, after commit 1.

## Task 1: the D50-10 docstring limits

| Ledger row | Item | Function | HEAD line of the sentence |
|---|---|---|---|
| 1 | CR40-04 (`40-REVIEW.md:241`) | `gate_plan_problems` (`:1268`) | `tests/test_suite_shard_signed_list.py:1271` |
| 2 | CR40-14 (`:504`), CR40-17 (`:557`), CR40-18 (`:564`) | `record_answer` (`:1140`) | `:1157`, `:1160`, `:1161` |
| 3 | CR40-15 (`:539`) | **`preamble_digest`** (`:982`), see Disclosure 1 | `:989` |
| 4 | CR40-16 (`:549`) | `_valid_date` (`:909`), docstring added | `:912` |
| 5 | CR40-05 (`:273`) | `touched_paths` (`:64`) | `tests/test_suite_shard_completeness.py:69` |
| 6 | CR40-06 (`:297`) | `manifest_change` (`:206`) | `tests/test_suite_shard_completeness.py:209` |

- S11 pre-edit greps (`git grep -nF "<30 chars>" -- tests scripts`): each closing passage matched
  only its own file, except `not exactly one blocking checkpoint`, which also matched
  `tests/test_demo3_debt_checkpoint.py:425`. That is the docstring of a separate copy of
  `gate_plan_problems` in another module, not a reader of this file's text; see Disclosure 2.
- `grep -c "an empty typed answer counts as asked" tests/test_suite_shard_signed_list.py`: `1`.
- Each of the eight ids counts `P0=0`, now `1` over the two files.
- `git diff -U0 P0 HEAD` removed lines: 2, both the closing line of a one-line docstring
  (`gate_plan_problems`, `manifest_change`), the S22 exception. Ruff: `All checks passed!`.
- `git diff --quiet P0 HEAD -- .planning/phases/40-six-shard-governed-suite/40-CHECKPOINT-SHARD-EDITS.md`:
  `EXIT=0`. No test def was removed or renamed; completeness (incl. `:712-722`) passed.

**AST equality, `$SP/p50-06-ast.py`** (run as `p50-06-ast.py a48c96d781 HEAD`, exit 0):

```python
"""Plan 50-06 Task 1: prove that only function docstrings changed between P0 and HEAD.

Usage: p50-06-ast.py <P0> <NEW> where NEW is a commit, or WORKTREE for the working-tree files.
"""

import ast
import subprocess
import sys
from pathlib import Path

PATHS = ("tests/test_suite_shard_signed_list.py", "tests/test_suite_shard_completeness.py")


def text_at(ref: str, path: str) -> str:
    if ref == "WORKTREE":
        return Path(path).read_bytes().decode("utf-8")
    out = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, check=True)
    return out.stdout.decode("utf-8")


def strip_docstrings(tree: ast.AST) -> ast.AST:
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body
            if (
                body
                and isinstance(body[0], ast.Expr)
                and isinstance(body[0].value, ast.Constant)
                and isinstance(body[0].value.value, str)
            ):
                node.body = body[1:] or [ast.Pass()]
    return tree


def main() -> int:
    old_ref, new_ref = sys.argv[1], sys.argv[2]
    ok = True
    for path in PATHS:
        old = ast.parse(text_at(old_ref, path))
        new = ast.parse(text_at(new_ref, path))
        equal = ast.dump(old) == ast.dump(new)
        print(f"{path} ast-equal {equal}")
        stripped = ast.dump(strip_docstrings(old)) == ast.dump(strip_docstrings(new))
        print(f"{path} ast-equal-without-docstrings {stripped}")
        ok = ok and not equal and stripped
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output (`$SP/p50-06-ast.txt`):

```text
tests/test_suite_shard_signed_list.py ast-equal False
tests/test_suite_shard_signed_list.py ast-equal-without-docstrings True
tests/test_suite_shard_completeness.py ast-equal False
tests/test_suite_shard_completeness.py ast-equal-without-docstrings True
```

## Task 2: the D50-09 stated limits

Nine bullets appended after the last existing bullet of `## Stated limits` (heading `:259`), one
hunk `@@ -265,0 +266,25 @@`, 0 removed lines; § Stated limits now holds 13 bullets. HEAD lines:
CR40R4-09 `:266`, CR40R4-10 `:269`, CR40R4-11 `:273`, CR40R4-12 `:275`, CR40R4-13 `:277`,
CR40R4-14 `:280`, CR40R5-03 `:283`, CR40R4-17 `:286` (holds `a signed manifest edit`),
CR40R4-15 `:288`. Each id occurs once; `grep -c "a signed manifest edit"` prints `1`. The added
lines hold no fence, no interpreter path and not the word that names the test runner. S15:
`0 290 True`. Longest added line 98. Template diff P0..HEAD `EXIT=0`.

## Task 3: the record and its check

- S15: record `0 209 True`; check `0 224 True`; the check's longest line is 100 columns.
- Check, no argument (exit 0): `PROBLEMS 0`.
- Check `--self-test` (exit 0):

```text
baseline problems 0
m1 matched: quote missing from record: D50-08
m2 matched: item without file:line: CR40-17
m3 matched: re-point target not found once: test_every_measured_shard_is_under_the_sixty_minute_ceilinx
m4 matched: accept missing for: T-44-134
m5 matched: agent-readings heading missing
m6 matched: rename mapping missing: T-45-51
SELF-TEST 6/6
```

- Both outputs were pasted under the record's `## Check output`, and the check re-run afterwards:
  byte-identical outputs (`cmp`), and `PROBLEMS 0` again after the commit.
- `git diff --quiet Q0 HEAD -- <the 40, 44, 47 and 49 phase directories>`: `EXIT=0`.
  `git diff --quiet Q0 HEAD -- src schemas pyproject.toml .gitignore tests/suite_shards.json`:
  `EXIT=0`. Working tree `git diff --quiet -- 44-SECURITY.md 45-04-PLAN.md 45-08-PLAN.md`: `EXIT=0`.
  `40-CHECKPOINT-SHARD-EDITS.md` and the dispatch template, Q0..HEAD: `EXIT=0`.
- Re-point targets: `tests/test_suite_shard_partition.py:407`
  `test_every_measured_shard_is_under_the_sixty_minute_ceiling` and
  `tests/test_suite_shard_phase45_measurement.py:140` `test_the_phase_45_ceiling_list_is_truthful`,
  each a `def` found once under `tests/`. `grep -n "^def test_"` over the Phase 45 file lists six
  tests (`:116`, `:140`, `:164`, `:176`, `:216`, `:253`); only `:140` asserts the 3600-second ceiling
  in its body (Disclosure 4).
- UR44-07 rows at HEAD as registered: `:367`, `:368`, `:372`, `:382`, `:388`, `:389`, `:393`; parts
  1-2 at `:97-110`.
- The CR45R2-I1 rename is recorded with the name as committed at `5dcdd7ff7a`:
  `test_replay_of_a_failed_retained_run_keeps_its_bound_cause`
  (`tests/test_run_service_retained_recovery.py:296`).
- A scratch cite-walk (`$SP/p50-06-cites.py`) printed the cited line for every full-path cite in
  the record. It found one wrong cite before the commit, `SUITE-SHARD-PROCEDURE.md:262` (the end of
  the first limit), corrected to `:263` (the ceiling limit).

## Disclosures (for the orchestrator's judgement; each an agent reading, not a ruling)

1. **CR40-15 placement (ledger row 3).** The review's `File:` line names
   `tests/test_suite_shard_signed_list.py:976-984` and `:826-827`. `:976-984` is `preamble_digest`,
   at the review's time and at P0 (the file was unchanged in that range). The plan's rule for a
   differing `File:` line directs the function the review names, so the sentence is in
   `preamble_digest`'s docstring, not `checkpoint_problems`'s. It states both halves: the status
   line's position, and the whitespace-only lines that give no `checkpoint_problems` message.
   `:826-827` is the blank-line skip inside `parse_checkpoint`, not edited.
2. **S11 second match.** `not exactly one blocking checkpoint` also matches
   `tests/test_demo3_debt_checkpoint.py:425`, the docstring of that module's own copy of
   `gate_plan_problems`. It reads no text of the edited file, so it is not a pin. The edited line
   keeps its words; only its closing quotes moved to a new line.
3. **CR40R4-10 wording.** The plan's bullet text reads "nothing pins or compares a shard's
   `output_sha256`". At HEAD that is no longer wholly true:
   `test_union_check_and_measure_record_read_a_non_utf8_byte_in_a_traceback_line` asserts each
   written value equals the sha256 of its output file (`tests/test_suite_shard_six_tools.py:1305`,
   added at `1ea7599cfc`, Phase 40). The bullet therefore states the remainder: a committed
   record's values are checked only as 64 hex characters, and nothing compares them with the
   files or with the SHA256 lines a run's notes quote. D50-09 rules the item recorded as a limit,
   and CONTEXT leaves the wording to discretion, so this was not treated as a stop. Likewise
   CR40R4-13: `measure-record` now takes `--phase` (default `40`), so the bullet names that
   default and the fixed statements rather than a fixed phase.
4. **The Phase 45 ceiling checks.** Only `test_the_phase_45_ceiling_list_is_truthful` asserts the
   ceiling in its body. It proves the record's ceiling list truthful; it does not itself require
   a shard under 3600 s. The under-ceiling assertion is the partition test's, over the manifest's
   last recorded measurement. The record states this. `test_planted_phase_45_record_defects_are_reported`
   and `test_the_phase_45_record_is_canonical_and_holds_six_shards` reach the ceiling only through
   helpers and are listed, not named as targets.
5. **The plan's self-test count.** The plan's text says "five in-memory cases" and then lists six
   (m1-m6) and requires `SELF-TEST 6/6`. The check runs the six. Also, the plan's example of agent
   readings names 50-03 ledger row 5, which `50-03-PLAN.md:107` does not label as one; the record
   says so rather than listing it.

No prose was found false outside what this plan writes (S24). No runtime denial occurred. No figure
differed from `50-PREREGISTRATION.md` or this plan's registered figures. No tracking file was
edited and no gsd-sdk helper was called.

## Threat surface

None new. The record check reads files and runs one read-only `git diff --quiet` with `GIT_*`
dropped from its environment; it writes nothing.

## Output for the orchestrator: the re-plan

The initial plan set ends here. The re-plan, made from the committed `50-CHECKPOINT-XF.md`
(`f36c7e50d6`), plans in order:
1. the HXF fix plans for the clusters ruled fixed: none, because 50-02 kept all five clusters (all
   13 ids) as expected failures;
2. the D50-04 constant plan, which edits `scripts/suite_shard_tools.py` and
   `tests/test_suite_shard_six_tools.py` after 50-04 and follows the R50-06 answer;
3. EMS record #2, the developer's `!` command after the last HXF plan (D50-14, R50-05);
4. the R50-07 extra run, after the last code commit;
5. the D50-15 gate, with its expected failures pre-registered from the HXF rulings;
6. the D50-13 Nyquist pass, last, with its blocking end-of-phase checkpoint.

None of these is planned or started by the initial set.

**W10, open item for the re-plan (not decided here).** The R50-07 run and the D50-15 gate both
read the EMS tree, because the DEMO-0 provenance tests do. In the order above they would run after
EMS record #2 closes the bracket. The re-plan must either place EMS record #2 after both runs, or
put the ordering to the developer. This plan does not choose.

## Self-Check: PASSED

- Files: `50-GOVERNANCE-RECORD.md`, `50-RECORD-CHECK.py.txt`, the two test files and the procedure
  exist at HEAD. This SUMMARY is at `$PH/50-06-SUMMARY.md`, uncommitted, for the orchestrator.
- Commits: `831d11536d`, `0f57cb40f1` and `1a0d10f762` are each in `git log --oneline a48c96d781..HEAD`.
