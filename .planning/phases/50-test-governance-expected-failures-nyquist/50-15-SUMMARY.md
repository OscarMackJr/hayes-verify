---
phase: 50-test-governance-expected-failures-nyquist
plan: 15
subsystem: test-governance
tags: [R50-19, R50-20, R50-21, R50-22, R50-25, R50-26, R50-27, HTST-04, HNYQ-01, gap-closure]
requires: [50-14]
provides: [rule (c) at P0 with R5-IN42-03 and the R50-26 class-body rule, 21 escape plants, 5 class-attribute plants, 50-15 re-run node list, R50-21 re-confirmation check, R50-22 Phase 49 entry]
affects: [tests/test_run_service_store_gates.py, .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md]
tech-stack:
  added: []
  patterns: [in-memory disarm through monkeypatch, importlib-loaded RED legs, genuine RED against the unfixed code, append by bytes]
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-15-RERUN-NODES.txt
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-SC5-RECONFIRM-CHECK.py.txt
  modified:
    - tests/test_run_service_store_gates.py
    - .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md
decisions:
  - "None by the executor. Every change is the plan's Q8 ledger under R50-25, R50-26, R50-21 and R50-22, with the four orchestrator readings below."
metrics:
  completed: 2026-11-07
  tasks: 3
  files: 4
status: complete -- all three tasks by the executor; SUMMARY not committed (the orchestrator commits it)
requirements-completed: [HTST-02]
---

# Phase 50 Plan 15: rule (c) reverted to P0, the R50-26 class-body rule, R50-21 and R50-22 Summary

Rule (c) is P0's again (`fa2be5a67d~1`), with R5-IN42-03 kept under its own flag and one added
fail-closed rule: a namespace call bound in a class body is reported as "namespace bound in a
class body". All 21 scope escapes found in review rounds 1-3 and the 5 class-attribute plants
are must-fail tests. Each reaches `os` at runtime, and each was red at HEAD. Store_gates reads
109 passed and the re-run 188 passed. The R50-21 check confirms all 86 mapped Nyquist rows with 0
problems, and the R50-22 entry is appended to Phase 49's record of debt. HTST-04 is NOT fully
closed: the self-key escape stays open under R50-27 (below). This summary rules on nothing.

## Baseline

- `P0` = `49b213df9a` (the plan commit, as the plan defines it). The dispatch HEAD was
  `ec532820df` (the orchestrator's "track gap plan 50-15 by hand" commit, which touches only
  `.planning/ROADMAP.md` and `.planning/STATE.md`). `git diff --quiet 49b213df9a ec532820df --
  tests` held, so the store_gates file was byte-equal at both.
- `N0` = 268, measured at Task 1 start.
- S1 prints `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- S7: `CLAUDE.md` sha256 starts `0555b210`, and `CLAUDE.md` and `tests/demo3_run_request_draft.py`
  are both ` M`. Checked at P0 and after every task.
- Backups (S32, S33), sha256 at backup, each equal to the P0 file:
  - `$SP/p50-15-store-gates.bak` `047ddc99d88b8d34bfdea144767f4bbbb171f63b15136884ae0f284c6d853395`
  - `$SP/p50-15-49-disposition.bak` `f17322335038fa4a91c235fd61edd413140a2ac6b6a53eb2bfd802cfe4933ae4`
  No hand revert was needed.

## Commits

| Task | Commit | Message | name-status |
|------|--------|---------|-------------|
| 2 (`C15`) | `9fb086663051e0988c6120e718fe47071817af9c` | fix(50-15): revert rule (c) to P0, keep R5-IN42-03, add the class-body rule, every review escape a must-fail plant (R50-25, R50-26) | `M tests/test_run_service_store_gates.py` |
| 2 | `486b896f3c` | docs(50-15): re-run of store_gates, its importers and the walkers after the P0 restore, 188 passed | `A .planning/phases/50-test-governance-expected-failures-nyquist/50-15-RERUN-NODES.txt` |
| 3 (A) | `1466cf8160` | docs(50-15): R50-21 record-only re-confirmation of the 86 mapped Nyquist rows after the last code commit | `A .planning/phases/50-test-governance-expected-failures-nyquist/50-SC5-RECONFIRM-CHECK.py.txt` |
| 3 (B) | `a3c24ba30a` | docs(50-15): append the R50-13 Phase 49 defect to 49-REVIEW-DISPOSITION.md (R50-22) | `M .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md` |

Task 1 commits nothing (as the plan states). After each commit, porcelain printed `268`,
`git diff --quiet -- pyproject.toml src schemas contracts .gitignore` printed `EXIT=0`, and
`git diff --quiet HEAD -- .planning/STATE.md` printed `EXIT=0` before it.

## Assertions against the § Q8 ledger

Measured by `$SP/p50-15-asserts.py` (AST level, keyed by enclosing function). Every function
other than ledger rows 6-11 holds the same multiset of 65 assert statements as P0.

| Row | Function | Removed (P0) | Added (C15) |
|-----|----------|--------------|-------------|
| 6 | `test_a_namespace_name_is_resolved_in_its_binding_scope` | `_namespace_rule_on(NAMESPACE_IN_ANOTHER_SCOPE) == []`; `_namespace_rule_on(NAMESPACE_SHADOWED_BY_A_PARAMETER) == []` | `... NAMESPACE_IN_ANOTHER_SCOPE) == [G]`; `... NAMESPACE_SHADOWED_BY_A_PARAMETER) == [B, G]`. The `[G]` and `[N]` assertions are unchanged. |
| 7 | `test_the_namespace_scope_rule_is_load_bearing` | `IN_ANOTHER_SCOPE == []`; `== [G]` with the scoping flag cleared; `== []` after undo | A, L1, L2, L3 (`[N, N]`), L4, R and R3 (`[N]`), exactly as § The new and rewritten tests |
| 8 | `test_a_namespace_load_in_a_default_decorator_or_declared_scope_is_policed` | both assertions (function removed) | none; superseded by row 10 |
| 9 | `test_the_namespace_evaluation_scope_rule_is_load_bearing` | all four assertions (function removed) | none; the flag no longer exists |
| 10 | `test_every_scope_escape_found_in_review_is_reported_by_rule_c` | (new) | `_namespace_rule_on(source) == list(expected), label`; `record_mutation_problems(path) == list(expected), label` |
| 11 | `test_a_namespace_bound_in_a_class_body_is_reported` | (new) | the same two statements over `NAMESPACE_CLASS_BODY_PLANTS` |

Here `B`, `G` and `N` are the plan's letters, written out as string literals in code. `git diff
-U0 P0 C15 -- tests/test_run_service_store_gates.py | grep '^-[^-]' | grep 'assert'` prints only
lines from the functions of rows 6-9.

Other ledger rows:
- Rows 1-3: rule (c) is the reference's, plus D1, D2 and D3, which `$SP/p50-15-p0-region.py`
  enforces.
- Row 4: the R50-03 plants comment is rewritten. The four constants are byte-unchanged.
- Row 5: `NAMESPACE_CR50_C1_PLANTS` and its comment are removed. Two new tuples were added (21
  and 5 rows). The five `c1_` sources were confirmed byte-equal (value and literal text) to the
  removed tuple's rows before removal: `C1-BYTE-EQUAL 5 /5`.
- Row 12: `namespace_bound_twice` is still one message.

The S11 pinned-prose check (`git grep -nF` of a 30-plus-character substring of every removed or
rewritten comment and docstring) found matches only in the file itself.

## Scripts and outputs

All scripts are in `$SP`
(`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\e629c1a8-5374-4189-8641-3b762d71e575\scratchpad`).
Each was run unpiped, exit code shown. The chain was re-run after the last commit, and every
script gave the same line.

| Script | Output | Exit |
|--------|--------|------|
| `p50-15-runtime.py` (S35) | `RUNTIME 26/26`. `c1_decorator` raised `TypeError` "module() argument 'name' must be str, ..." | 0 |
| `p50-15-red-each.py` (W4, at HEAD before the fix) | `HEAD-EMPTY 15 (named) HEAD-DIFFERS 19 HEAD-EQUAL 2 (c1_global, c1_nonlocal) CLASS-HEAD-EMPTY 5` | 0 |
| `p50-15-p0-region.py` | `P0-REGION OK (D1 D2 D3)` | 0 |
| `p50-15-asserts.py` | `ASSERTS OK 65 4 7 2 2` | 0 |
| `p50-15-red.py` | `LEGS 5/5` (legs below) | 0 |
| `p50-15-kept.py` | `KEPT 79 (1 R5-IN42-03 delta) PLANTS== R50-03== ESCAPES-AT-REF 21 CLASS-AT-REF [] STORE []` | 0 |
| `p50-15-nodes.py` | `STATUS {'PASSED': 188}`, per-file counts all `ok`, `EXTRA FILES []`, `MUST-PASS MISSING [] REMOVED PRESENT []`, `NODES OK` | 0 |
| `p50-15-append.py` (S33) | `BACKUP ... f173223...`, `OLD f173223... 3240`, `APPEND OK prefix 3240 added 1160 sha 65571ddb...` | 0 |

`p50-15-red.py` legs (in memory: the module was loaded by spec as `p50_15_store_gates`, with a
`pytest.MonkeyPatch()` undone in `finally`):
```
LEG count _bindings_of disarmed -> FAILED 'c1_default' (expected 'c1_default'); restored -> PASSED
LEG rule NAMESPACE_BINDING_RULE_ARMED disarmed -> FAILED 'c1_default' (expected 'c1_default'); restored -> PASSED
LEG once NAMESPACE_REPORT_ONCE_ARMED disarmed -> FAILED 'NAMESPACE_NAME_BOUND_TWICE' (expected 'NAMESPACE_NAME_BOUND_TWICE'); restored -> PASSED
LEG class NAMESPACE_CLASS_BODY_RULE_ARMED disarmed -> FAILED 'class_attr_folded' (expected 'class_attr_folded'); restored -> PASSED
LEG load _bindings_of=1 -> 21/21 escape rows non-empty and equal to their list without B; bad []
LEGS 5/5
```
The `once` leg fails on row 6's assertion with no message. The script places the failure at the
fourth assert's line span, using the traceback. No tracked test was disarmed on disk.

The two pre-registered controls both give `[]` under the edited code:
- a class-body subscript use;
- a binding in a method.

## Genuine RED (S29), `$SP/r50-15-red-pre.txt`

Both new tests were run by node id, in one background run, before any rule change. The result
was `2 failed in 10.90s` (12 s), with no ERROR, `AttributeError` or `ImportError`:
```
E           AssertionError: c1_default
E           assert ['namespace u...e: namespace'] == ['namespace n...mespace: get']
E           AssertionError: class_attr_folded
E           assert [] == ['namespace b...a class body']
FAILED tests/test_run_service_store_gates.py::test_every_scope_escape_found_in_review_is_reported_by_rule_c
FAILED tests/test_run_service_store_gates.py::test_a_namespace_bound_in_a_class_body_is_reported
```

## Runs (all background, one at a time, `ps -W` count 0 before each launch)

| Output | Files | Final summary line | Seconds |
|--------|-------|--------------------|---------|
| `$SP/r50-15-red-pre.txt` | the two new nodes | `2 failed in 10.90s` (the RED) | 12 |
| `$SP/r50-15-t2.txt` | store_gates | `109 passed in 3.00s` | 4 |
| `$SP/r50-15-rerun.txt` | store_gates, 3 importers, 3 walkers | `188 passed in 46.43s` | 47 |

`$SP/r50-15-t2.txt` has PASSED lines for:
- both new tests;
- both rewritten tests;
- `test_the_round_five_rules_are_load_bearing`;
- `test_the_helpers_are_imported_not_copied`.

The re-run includes `tests/test_lint_line_length_regression.py` (S8), with 8 passed.

## R50-16-style node list (`50-15-RERUN-NODES.txt`)

The S15 measurement prints `0 188 True`. PASSED counts per file, each equal to the registered
figure:

| File | PASSED |
|------|--------|
| store_gates | 109 |
| entry_gates | 19 |
| recovery_gates | 7 |
| terminal_gates | 8 |
| lint_line_length_regression | 8 |
| demo1b_consumption_record | 25 |
| aa4_suite_lint | 12 |

## R50-21 check (`50-SC5-RECONFIRM-CHECK.py.txt`)

S15: `0 295 True`, longest line 97, ASCII only. Both modes, unpiped:
```
MAPPED 86
ROWS ON CHANGED FILES 15
ROWS ON RERUN FILES 38
PROBLEMS 0
EXIT=0
```
```
s1 ok p1: p1 85 mapped rows, expected 86
s2 ok p2: p2 40:53: unresolved tests/test_zz_not_at_the_baseline.py
s3 ok p3: p3 40:53: references differ from the baseline row
s4 ok p4: p4 42:46: no def for tests/test_run_service_store_gates.py::test_a_namespace_name_is_resolved_in_its_binding_scope
s5 ok p5: p5 42:46: tests/test_run_service_store_gates.py changed, in no re-run list
s6 ok p6: p6 42:46: .planning/phases/50-test-governance-expected-failures-nyquist/50-15-RERUN-NODES.txt taken at other bytes of tests/test_run_service_store_gates.py
s7 ok p7: p7 42:46: tests/test_run_service_store_gates.py::test_a_namespace_name_is_resolved_in_its_binding_scope not PASSED in .planning/phases/50-test-governance-expected-failures-nyquist/50-15-RERUN-NODES.txt
s8 ok p8: p8 .planning/phases/50-test-governance-expected-failures-nyquist/50-15-RERUN-NODES.txt: line 'UNKNOWN tests/test_aa4_suite_lint.py::test_adjacent_comment_block_does_not_reach_past_a_non_comment_line'
s9 ok p7: p7 42:46: tests/test_run_service_store_gates.py::test_a_namespace_name_is_resolved_in_its_binding_scope not PASSED in .planning/phases/50-test-governance-expected-failures-nyquist/50-15-RERUN-NODES.txt
SELF-TEST 9/9
EXIT=0
```
The changed test files since BASELINE_COMMIT are crash_matrix, pins, store_gates and six_tools.
The check writes nothing and edits no VALIDATION file.

**W3 disclosure (R50-21 check).** p6 and p7 apply to every node whose file is in a re-run list,
even when that test file is byte-unchanged since BASELINE_COMMIT. The reason is that code those
tests import has changed:
- `scripts/suite_shard_tools.py` (50-14), for the tool readers;
- store_gates (50-13, 50-15), for its importers.

## R50-22 append

- The reader re-check printed nothing before the append:
  - `git grep -nF "49-REVIEW-DISPOSITION" -- tests scripts '*.py' '*.py.txt' '*.json'` exited 1,
    with no output;
  - the Grep tool over `.planning/phases/47-*` found no `49-REVIEW-DISPOSITION` and no
    `phases/49`.
- `git diff -U0 HEAD~1 HEAD -- <49 file> | grep -c '^-[^-]'` prints `0`.
- The file measures `0 67 True` under S15. It was 45 lines.
- The appended section is `## Phase 50 addition (R50-13, R50-22)`, with its own
  `| ID | Severity | Carried as |` header and one row, `R50-13-P49`.

## Byte-unchanged paths and floor

- The `git diff --quiet P0 HEAD -- <the listed VALIDATION, map, check, 50-14 node list, importer,
  walker, suite json, src, schemas, pyproject.toml, .gitignore paths>; echo EXIT=$?` command
  printed `EXIT=0`.
- `git diff --name-only ec532820df HEAD` (the dispatch HEAD) lists exactly the four
  `files_modified` paths.
- `git diff --name-only 49b213df9a HEAD` lists the same four, plus `.planning/ROADMAP.md` and
  `.planning/STATE.md`. Those two come from the orchestrator's own `ec532820df`, committed after
  P0, not from this plan.
- Floor (S13): `[('shard-1', 8), ('shard-2', 758), ('shard-3', 751), ('shard-4', 896),
  ('shard-5', 806), ('shard-6', 1674)]`. Shard-6 is 1674, as registered.

## Orchestrator readings (not rulings), as the plan states them

1. **Keeping R5-IN42-03 is a reading.** The one-report-per-name guard is kept under its own flag,
   `NAMESPACE_REPORT_ONCE_ARMED`. So `namespace_bound_twice` and `NAMESPACE_NAME_BOUND_TWICE` stay
   at one message, where P0 exact gives two. Dropping the guard and the flag was the alternative.
2. **Keeping the two R50-03 test names is a reading.**
   `test_a_namespace_name_is_resolved_in_its_binding_scope` and
   `test_the_namespace_scope_rule_is_load_bearing` are nodes in the Nyquist baseline evidence,
   selected through `42:46`, `42:48` and `45:47`. Their bodies are rewritten to P0, and the two
   50-13 tests are removed.
3. **Replacing S30 for this plan is a reading.** "Remove the R50-03/50-13 scoping" is read as
   authorizing exactly the § Q8 ledger's assertion changes, and no others. `ASSERTS OK 65 4 7 2 2`
   enforces this.
4. **The R50-26 narrowing is a reading.** `_bound_in_class_body` fires only when the call is
   directly the value of an `Assign`, `AnnAssign`, `AugAssign` or `NamedExpr`. Every other
   class-body shape already fails closed through P0's fall-through message.

## Carried to the Phase 51 gate (R50-20, R50-25, R50-27)

None of the items below is fixed.

- R50-25-R5-IN42-02 Under P0, rule (c) reports "namespace name bound more than once" and polices loads module-wide for a name that is bound to a namespace call in one scope and re-used in another (`NAMESPACE_IN_ANOTHER_SCOPE` gives `[G]`; `NAMESPACE_SHADOWED_BY_A_PARAMETER` gives `[B, G]`). This fails closed and is accepted as debt under R50-25, selected option (verbatim): "Revert rule (c) to P0 (Recommended)".
- R50-27-SELF-KEY An open Critical that predates Phase 50, carried under R50-27, selected option (verbatim): "Execute 50-15 now; carry this to 51 (Recommended)". The escape reads a namespace back out of itself by key: `namespace = globals()` then `x = globals()["namespace"].get("o" + "s")`, and the `locals()[...]`, `vars()[...]` and `namespace["namespace"]` variants. Rule (c) gives `[]`, and the code reaches `os` (orchestrator reproduction, R50-27 context). The real store module does none of this (its keys are checked at `src/hayes_verify/run_service_store.py:206-334`, per R50-27). Structural finding: rule (c) is a denylist of shapes, and five review/check rounds found five escape families. Proposal, for the developer to scope at Phase 51: replace the denylist with an allowlist that limits the store module's namespace use to the exact shapes it uses today, so that anything else fails. HTST-04 is recorded as not fully closed.
- CR50R2-W1 "the W3 string-argument widening leaves out `breakpointhook`, although the attribute rule includes it; `__breakpointhook__` is caught by neither" -- `tests/test_run_service_crash_matrix.py:9170-9173`, `:9203`; residual blanket text at `:9083` and `:9221` (50-REVIEW-R2.md, 50e3c6f400). Carried under R50-20, selected option (verbatim): "Carry W1, I1, I2 to Phase 51 (Recommended)".
- CR50R2-I1 "under R50-14, a single namespace binding in a `global`-declaring scope is reported as "bound more than once"" -- `tests/test_run_service_store_gates.py:720-737`, as read at `:856-862` (50-REVIEW-R2.md, 50e3c6f400). This plan removes those lines (`_evaluated_bindings_of` no longer exists), so the finding no longer applies to HEAD; it is kept as a record, not as open debt.
- CR50R2-I2 "three of the four W2 pin assertions follow from the first" -- `tests/test_run_service_pins.py:253-256` (50-REVIEW-R2.md, 50e3c6f400). Carried under R50-20.

These sit beside CR50-I1..I5 and the R50-17/R50-18 items already carried in `50-14-SUMMARY.md`.

### Notes

- "Round-2 plan check I1: outside the KEPT set, the comprehension fix dropped 'bound more than once' when the second binding is a comprehension target — moot after the revert."
- "Round-2 plan check I2: the C1 fix removed three HEAD reports on shapes that never reach os (HEAD over-reported there); walrus-in-comprehension shapes count against the enclosing scope (PEP 572)."

## Deviations from Plan

None that changes a figure, an assertion or a path. Four disclosures:

1. **Task 1 spacing.** Task 1's insert-only edit left one blank line before the escape test and
   three after the class-body test. This was not committed and ruff does not check it. Task 2's
   anchored edit restored the standard two blank lines, so C15 has no spacing irregularity.
   Task 1's `git diff -U0 | grep -c '^-[^-]'` printed `0`, as required.
2. **S33 step 5, fragment assertion.** The old bytes of `49-REVIEW-DISPOSITION.md` already contain
   the real run-directory name, in the CR49-W3 paragraph written in Phase 49. So the S34 assertion
   in `$SP/p50-15-append.py` is applied to the appended bytes (S34: "No new text ..."), not the
   whole file. The prefix, no-CR and one-final-LF assertions are applied to the whole file. Agent
   reading, not a ruling.
3. **`P0` vs dispatch HEAD.** Per the plan's definition, `P0` is the plan commit `49b213df9a`.
   That is why the `--name-only P0 HEAD` listing carries the orchestrator's two tracking files.
   See § Byte-unchanged paths.
4. **`p50-15-red-each.py` is a Task 1 script.** It asserts HEAD's rule (c), so it is not part of
   the post-commit re-run chain.

## Threat Flags

None. No new network endpoint, auth path, file access pattern or schema change. The new tests
write only under `tmp_path`.

## Next

The round-3 review of this plan's diff, which the orchestrator runs.

## Self-Check: PASSED

- All four plan files are present on disk:
  - `tests/test_run_service_store_gates.py`;
  - `50-15-RERUN-NODES.txt`;
  - `50-SC5-RECONFIRM-CHECK.py.txt`;
  - `49-REVIEW-DISPOSITION.md`.
- All four commits are in `git log 49b213df9a..HEAD`: `9fb0866630`, `486b896f3c`, `1466cf8160`
  and `a3c24ba30a`.
