---
phase: 22-ems-classification-applicability-resolution
plan: 12
subsystem: applicability-resolution
tags: [gap-closure, security-audit, gc2-wr-02, in-06, t-22-100, t-22-40, t-22-25, t-22-42, tdd, mutant-matrix]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-11's module and test files as committed; 22-REVIEW-GAPCLOSURE-2.md GC2-WR-02; 22-REVIEW.md IN-06; the round-3 reviewer's gc2_mutant_plugin.py and the planner's p12_gov_* plugins"
provides:
  - "Three non-printable authority refs (newline_in_ref, nul_in_ref, line_separator_in_ref) as items of test_a_mapping_authority_outside_the_recognised_shape_refuses; the ref clause's printable conjunct is now held by a test"
  - "_EXPECTED_PLAN_FILES (twelve) and _EXPECTED_RECORD_DOCUMENTS (nineteen), _unreached, _directory_holding, a directory parameter on _globbed_paths and _scanned_paths"
  - "Two reach-check legs that observe the scanner over a tmp_path directory, each observed failing under an input-ignoring scanner and under a neutralised _unreached"
  - "Superseding rows T-22-109..T-22-112 (in 22-12-PLAN.md) have their named checks run and recorded"
affects: [23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 4374     # chars/4 over the added lines of the two task commits (17496 chars); excludes this SUMMARY
  tasks: 2
  commits: 2       # measured: git rev-list --count a3cc514455..HEAD before this SUMMARY's commit
  plan_head_before: a3cc514455c366b27f6f74627eade3bc0e3ad020

tech-stack:
  added: []
  patterns:
    - "A conjunct inside a shared helper is held by input values that reach only it, not by a leg that neutralises the shared helper"
    - "A reach check observes the scanner over a constructed directory, looked up by name at call time, so an input-ignoring scanner fails it"

key-files:
  created:
    - .planning/phases/22-ems-classification-applicability-resolution/22-12-SUMMARY.md
  modified:
    - tests/test_demo1a_applicability_resolution.py
    - tests/test_demo1a_phase22_governance.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "All design choices are the PLANNER's (22-12-PLAN.md design decisions 1-3). This executor made no ruling; D22-07 and D22-08 were not re-opened."
  - "T-22-100, T-22-40, T-22-25 and T-22-42 are superseded by T-22-109..T-22-112 and RED paragraphs; 22-02, 22-04 and 22-11 PLANs are not edited."

patterns-established:
  - "_unreached(expected, directory) + _directory_holding: complete directory reads [], altered directory reads exactly the altered name"

requirements-completed: [APPLIC-02, APPLIC-03]  # the plan's own list; REQUIREMENTS.md not ticked (override 10)

duration: about 55 min
completed: 2026-09-19
---

# Phase 22 Plan 12: GC2-WR-02 Non-Printable Refs and IN-06 Scanner-Observing Reach Legs Summary

**What changed.** Tests and planning records only. Two gaps are closed:

- **GC2-WR-02.** Three new refs are now refused: `"x\ny"`, `"x\x00y"` and `"x\u2028y"`. Each is
  non-empty and stripped but not printable. Deleting the ref clause's printable conjunct in memory
  used to leave the whole file green. It now fails exactly those three items.
- **IN-06.** Every phase-22 plan and record present at Task 2 is now declared and reach-asserted.
  Both reach legs fail if the scanner stops reading its input.

No `src/` or `schemas/` byte changed.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | `b36e0dc23d` test(22-12): three non-printable authority refs kill the ref_without_printable mutant (GC2-WR-02) | `tests/test_demo1a_applicability_resolution.py`, `22-RED-OBSERVATIONS.md` |
| 2 | `3c720484cd` test(22-12): twelve plans and nineteen records reach-asserted by legs that observe the scanner (IN-06) | `tests/test_demo1a_phase22_governance.py`, `22-RED-OBSERVATIONS.md` |

`git show --name-status --format= HEAD` listed exactly the two files after each commit.

## Task 1: GC2-WR-02 (T-22-109)

Every figure below is followed by what the plan pre-registered. All of them matched.

| Run | Install line | Summary line, verbatim | Pre-registered |
|-----|--------------|------------------------|----------------|
| Step 1: whole committed file, `ref_without_printable` | `[gc2-mutant] installed ref_without_printable over r._authority_ref_recognised` | `292 passed in 215.21s (0:03:35)` | `292 passed` |
| `-k` mapping subset, real | -- | `10 passed, 285 deselected in 12.18s` | same |
| `-k`, `ref_without_printable` | present | `3 failed, 7 passed, 285 deselected in 7.42s` | same |
| `-k`, `no_kind_check` | present | `2 failed, 8 passed, 285 deselected in 7.50s` | same |
| `-k`, `no_ref_check` | present | `6 failed, 4 passed, 285 deselected in 8.67s` | same |
| `-k`, `no_keyset_check` | present | `1 failed, 9 passed, 285 deselected in 9.15s` | same |
| Whole file, real (verify 1) | -- | `295 passed in 211.48s (0:03:31)` | `295 passed` |
| Whole file, `ref_without_printable` (verify 2) | present | `3 failed, 292 passed in 211.76s (0:03:31)` | `3 failed, 292 passed` |

Failing ids in the subset runs:

- **`ref_without_printable`**: `[newline_in_ref]`, `[nul_in_ref]` and `[line_separator_in_ref]`.
  The whole-file run under this mutant failed exactly these three.
- **`no_kind_check`**: `wrong_kind` and `rule_kind_as_authority_kind`.
- **`no_ref_check`**: the six ref values (`empty_ref`, `unstripped_ref`, `integer_ref`, and the three
  new values).
- **`no_keyset_check`**: `extra_scope_key`.

This is the failing assertion from the subset run under `ref_without_printable`, verbatim:

```
E       AssertionError: assert ('RESOLVED_NO...PPLICABLE', 1) == ('EMS_NOT_APP...NRESOLVED', 1)
E         At index 0 diff: 'RESOLVED_NOT_APPLICABLE' != 'EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED'
```

The other Task 1 checks:

- **Raw bytes.** The check printed `(0, 0, 0)` and `EXIT=0`: no raw NUL, no raw U+2028 and no CR
  bytes in the file.
- **Ruff.** Ruff reported `All checks passed!`.
- **Line-length gate.** It read `1 failed, 7 passed in 4.78s`, the carried baseline. Its `arrived:`
  list names only `src/hayes_verify/demo1a_reconciliation.py`, and `left: []`.
- **The six named existing tests** all passed, inside the `295 passed` run. They include the three
  clause legs and both synthetic-reach tests.

## Task 2: IN-06 (T-22-110) and the superseding rows' checks (T-22-111, T-22-112)

Again, every figure matched its pre-registration.

| Run | Install line | Summary line, verbatim | Pre-registered |
|-----|--------------|------------------------|----------------|
| Step 1: committed file, `p12_gov_stub_scanner` | `[p12-gov] installed input-ignoring scanner over test_demo1a_phase22_governance._scanned_paths` | `6 passed in 0.15s` | `6 passed` |
| After the edit, real (verify 1) | -- | `8 passed in 4.46s` | `8 passed` |
| After the edit, `p12_gov_stub_scanner` | present | `2 failed, 6 passed in 0.20s` | same |
| After the edit, `p12_gov_neutral_unreached` | `[p12-gov] installed neutralised _unreached over test_demo1a_phase22_governance._unreached` | `2 failed, 6 passed in 0.23s` | same |
| Named-row run of the five existing tests | -- | `5 passed, 290 deselected in 2.63s` | same |

**Where the plugin runs failed.** In both plugin runs, exactly two tests failed:
`test_the_scanner_reach_check_fires_on_a_withheld_plan` and
`test_the_scanner_reach_check_fires_on_a_record_renamed_out_of_the_glob`. Each failed at its
altered-directory assertion:

- `assert [] == ['22-03-PLAN.md']`
- `assert [] == ['22-CONTEXT.md']`

**The one-liners.** Each printed exactly the pre-registered value:

| Check | Output |
|-------|--------|
| Step-2 probe of the committed declared set | `(8, 19)` |
| Completeness (verify 2), run before this SUMMARY existed | `(12, 19, [])`, `EXIT=0` |
| Threat-row closure audit (verify 3) | `(13, [])`, `EXIT=0` |

**T-22-111's command.** `git log --format= --numstat -- .../22-CONTEXT.md` printed `EXIT=0` and
three lines:

- `26 0`
- `67 0`
- `148 0`

The deleted-lines column is `0` on every line.

**Lint.** Ruff reported `All checks passed!` on the governance file. The line-length gate read
`1 failed, 7 passed in 1.85s`, with the same `arrived:` list: only
`src/hayes_verify/demo1a_reconciliation.py`.

**Plan-end glob (verify 4).** It ran over 23 files, backgrounded, after Task 2 was committed:

`972 passed in 833.65s (0:13:53)` (pre-registered: `972 passed`).

That run also kept both settled rulings green:

- **D22-07:** all eighty real controls still resolve unresolved.
- **D22-08:** the synthetic fixture still reaches both resolving branches.

DEMO-0 was not run, because no `src/` or `schemas/` file changed.

## Superseding threat rows (in 22-12-PLAN.md; committed cells not edited)

| New row | Supersedes | Its named check, run here |
|---------|------------|---------------------------|
| T-22-109 | T-22-100's Mitigation Plan cell in `22-11-PLAN.md`, for the printable conjunct | The three new mapping items. The whole file reads `3 failed, 292 passed` under `ref_without_printable` |
| T-22-110 | T-22-40's cell in `22-04-PLAN.md` | The two reach tests and the two scanner-observing legs. The legs read `2 failed, 6 passed` under each plugin |
| T-22-111 | T-22-25's cell in `22-02-PLAN.md` | Three D22-07/D22-08 tests and the CONTEXT numstat command |
| T-22-112 | T-22-42's cell in `22-04-PLAN.md` | The two origin-main tests, which exercise `_origin_main_record_problems` |

One `git diff --quiet` printed `EXIT=0` over all of these: STATE, ROADMAP and REQUIREMENTS, the
CONTEXT file, the three REVIEW files, the 22-02, 22-04 and 22-11 plans, `src/` and `schemas/`.

## Stated limits of the IN-06 fix

1. **Later documents are not declared.** A document created after Task 2's commit is swept by the
   glob but not reach-asserted. That includes this SUMMARY and any later security, verification or
   UAT record.
2. **The legs use a constructed directory.** They observe the scanner over a `tmp_path` directory,
   not over the phase directory itself.
3. **Phase 21 is untouched.** Its governance file keeps the IN-06-shaped leg.

## Open items (carried debt, not closed by this plan)

- **GC2-WR-01:** lone-surrogate escapes pass the strict reader. The fix is a `src/` change.
- **GC2-IN-01:** `1e400` parses to `inf`.
- **GC-IN-02:** the citation gate checks shape, not provenance.
- **Round-1 IN-03:** passthrough under a semantics refusal, and passthrough types are unvalidated.
- **IN-04:** `_with` shadows `copy`.
- **IN-05:** blank lines before the 22-04 RED section.
- **The cited-unread-record observation.**
- **The Phase 21 governance file's IN-06-shaped leg.**

## Records and invariants

- **`22-RED-OBSERVATIONS.md`.** Two sections were appended, `22-12 Task 1` and `22-12 Task 2`,
  taking the file from 24 to 26 `## 22-` sections with `CR 0`. The numstat deleted-lines column
  was `0` on both commits (`81 0` and `94 0`).
- **Porcelain.** 265 lines after each commit, with no new `??` path.
- **`../ems`.** Read with `git -C ../ems status --porcelain`: `EXIT=0` and 116 lines after each
  task.
- **Interpreter.** Every Python run used the venv interpreter. Every test-runner process ran one at
  a time, and none used `--basetemp`.

## Deviations from Plan

None of the substance. Four process facts are disclosed.

1. **Edits made during the reproduction run.** Task 1's three test-file edits went in while the
   step-1 reproduction was still running. Its collection had finished (progress stood at 24%), so
   the run had already imported the committed file, and its `292 passed` is the committed file's.
2. **One raw U+2028, fixed before any test used it.**
   - *What happened:* the first edit wrote the third value's character raw, not as its escape.
   - *How it was caught:* a byte inspection.
   - *The fix:* a byte-level replacement with the six-character escape, before any test ran over
     the edited file. The raw-bytes check then printed `(0, 0, 0)`.
   - *The same in the RED draft:* the Task 1 RED draft picked up the same raw character. It was
     replaced in the scratchpad before the section was appended. Both facts are disclosed in the
     22-12 Task 1 RED section.
   - *The same in this SUMMARY:* its first write carried one raw U+2028 in the "What changed"
     paragraph. A write-time hook flagged it, and it was replaced by the escape text before this
     file was committed. A scan of this SUMMARY and of the RED file for format, separator and
     control characters then printed `[]` for both.
3. **Glob run after the commit.** Task 2's plan text puts the glob before the commit. The glob ran
   after it instead, because the dispatch's hard rule 3 required committing green work before the
   long glob. The result was the same: `972 passed`.
4. **Excerpts, not full output.** The quoted failing assertions drop pytest's blank `E` line and its
   `Use -v` hint.

## Known Stubs

None.

## Self-Check: PASSED

- **Files.** `tests/test_demo1a_applicability_resolution.py`, `tests/test_demo1a_phase22_governance.py`
  and `22-RED-OBSERVATIONS.md` all exist and are modified in the listed commits.
- **Commits.** `b36e0dc23d` and `3c720484cd` are present in `git log`.
