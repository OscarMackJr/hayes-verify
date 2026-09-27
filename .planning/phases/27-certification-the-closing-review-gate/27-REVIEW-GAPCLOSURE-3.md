---
phase: 27-certification-the-closing-review-gate
reviewed: 2026-09-27T01:46:26Z
depth: deep
diff_base: d574234294
head: 44805f76b8
files_reviewed: 3
files_reviewed_list:
  - tests/test_demo1a_certification_gate_record.py
  - docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json
  - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md
findings:
  critical: 0
  warning: 2
  info: 3
  total: 5
status: issues_found
---

# Phase 27: Gap-Closure Confirmation Review, Round 4 (plan 27-19)

**Reviewed:** 2026-09-27T01:46:26Z
**Depth:** deep
**Files Reviewed:** 3 (diff `d574234294..44805f76b8`; the only source change is the 27-19 addition
to `tests/test_demo1a_certification_gate_record.py`, `:3825-4588`, 0 lines deleted)
**Status:** issues_found

This is a new file. `27-REVIEW.md` (CR-/WR-/IN-), `27-REVIEW-GAPCLOSURE.md` (GC-) and
`27-REVIEW-GAPCLOSURE-2.md` (GC2-) are unchanged, and their ids keep their meaning. Every finding
here uses the GC3- prefix.

## Summary

This round re-attacks every round-3 finding against HEAD `44805f76b8` and hunts for new fail-opens
in the 27-19 additions:
- `_code_spans`
- `_strict_ledger_binding_problems`
- `_strict_prediction_section_problems` / `_strict_prediction_text_problems`
- `_prediction_outcome_problems`
- the six new tests

All probing ran in memory from scratch scripts in the session scratchpad, outside the repository:
- `gc3_repro.py` (round 3, read-only; its legs are re-run inside `gc4_repro.py`);
- `gc4_repro.py`, which runs all nine measurement-side helpers (the six from round 3 plus the three
  strict ones) over each variant, with exceptions caught and reported as `RAISED`;
- `gc4_repro_b.py` (span-desync scan, D27-13 admission legs).

Nothing in the repository was written apart from this file. `evidence/` is absent. The porcelain
count is 265 before and after. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_demo1a_certification_gate_record.py` gives `60 passed in 16.86s`, `EXIT=0`.

**Round-3 outcome.** GC2-CR-01 is closed. The strict ledger binding now pins every run-specific
replay field (the run id's shape, sealed path, canonical digest, `sealed_file_sha256`, the table's
row order and distinctness, and `removed_paths`) to the ledger's own sealed-file table, in order.
The strongest remaining transplant is the superseded f8d913d32d replay with every ledger-bound
value copied in. That transplant is **byte-equal** to the honest replay (`N-A`: `True`), so it
carries no residual pre-fix content. GC2-WR-02 is closed. GC2-WR-01 is partially closed (GC3-WR-01).

**No new Critical.** Neither new Warning lets a replay or a suite run from a tree other than the
fixed one pass:
- GC3-WR-01 lets a precondition field name a non-fixed commit.
- GC3-WR-02 lets an unpredicted count of timeout failures pass.

**Code-span parsing.** Whole-section split pairing is correctly synchronised in all three bound
sections at HEAD. The backtick counts are 138, 124 and 386, all even. No span begins with
whitespace or contains ` -> ` (`gc4_repro_b.py`). Every span that split pairing yields and
per-line pairing does not is a genuine multi-line span. Two stray backticks that keep the count
even would desync the pairing silently, but that is reachable only by editing the ledger. It is
the accepted limit T-27-124/T-27-137 and is not reported.

**Purity legs.** The three purity legs call the helpers under a raising `subprocess.run` and
`_git_show_text`, and assert both an honest and a tampered result, so they exercise real code
paths. Two of them guard functions whose bodies contain no git call at all, so those legs are
trivially true, but they are not wrong. The prediction leg covers only the early-return path for a
non-40-hex `prediction_commit`, which is the path that matters for argv safety.

**Rulings respected.** Nothing below recommends reverting anything R27-01..R27-04 or the CERT
checkpoint ruled. No recorded ruling is re-ruled, questioned or edited. GC2-WR-03 remains flagged
for the developer, and no recommendation is made on it here.

## Round-3 dispositions (27-REVIEW-GAPCLOSURE-2.md)

| Id | Disposition | Re-attack evidence (`gc4_repro.py` unless noted) |
|----|-------------|--------------------------------------------------|
| GC2-CR-01 | CLOSED | **R3-A**, the round-3 transplant with trivial tokens: 9 problems, all from `strict_ledger`. The test's own leg (1)-(4) fires on `0`, `False`, `265` and `EXIT=0`. **N-A**: the pre-fix replay with the ledger's run ids, sealed paths, digests, `sealed_file_sha256` and `removed_paths` copied in equals the honest replay exactly, so nothing pre-fix survives. **N-C**: the only 40-hex span in the `27-16 Task 1` section is `7d4bd9db…`, so `run_head` = the prediction commit or the certifying commit fires (2 and 3 problems). **N-D**: `measured_at_head` = the certifying commit (a legitimate span of `27-16 Task 3`) is still caught by the 27-18 time window (3 problems). |
| GC2-WR-01 | PARTIALLY CLOSED | **R3-B**: 5 problems. **R3-D** (subset): fires in `strict_prediction` and `outcome`. The superset, reversed and flag-only legs fire in the new test. **Residual: GC3-WR-01.** `head_at_task1` is bound to *any* 40-hex span of the section, not to the HEAD the section records. |
| GC2-WR-02 | CLOSED | **R3-C**: 2 problems (`summary_line`, `full_suite.passed`). R3-D's unpredicted failures fire too. The comparison runs both ways (a predicted failure that did not occur, and an unpredicted one) and rejects duplicates. **Residual in the new D27-13 admission: GC3-WR-02.** |
| GC2-WR-03 | CARRIED | Flagged for the developer (27-19-SUMMARY § Carried). Unchanged: `tests/test_demo1a_phase27_governance.py` has no diff since `d574234294`. `git ls-files --eol` still reads `i/lf w/crlf` for `generated/demo/demo_0_external_target_criteria.json`, so the dependence round 3 described still holds. |
| GC2-IN-01 | CLOSED (new helpers) / CARRIED (27-18 helper) | Strict-helper legs (11) and (12) return problems. Re-run against `_certifying_run_provenance_problems`: **R3-F** still gives `RAISED TypeError: expected str, bytes or os.PathLike object, not NoneType`. **R3-F2** still gives `RAISED TypeError: '>' not supported between instances of 'NoneType' and 'int'`. Carried by design (G11). A similar residual in the new outcome helper is GC3-IN-03. |
| GC2-IN-02 | CARRIED | By design. The 27-18 time-window code is unchanged. |
| GC2-IN-03 | CARRIED | By design. The governance file is unchanged. |
| Earlier carried items | CARRIED | Round-1 IN-01..IN-05, IN-07, WR-08 (ambient half) and WR-09 (clean-run half); GC-IN-01, GC-IN-03 (observation), GC-IN-04..06, GC-IN-07 (observations) and GC-IN-08. `tests/test_demo1a_certification_replay.py` has no diff. The 27-18 substring helpers are byte-identical and are superseded in effect, as disclosed. |

## Narrative Findings (AI reviewer)

## Warnings

### GC3-WR-01: `head_at_task1` binds to any 40-hex span of the prediction section, including the pre-fix certifying commit and a blob id

**File:** `tests/test_demo1a_certification_gate_record.py:4055-4059` (`_strict_prediction_section_problems`)

**Issue:** The strict check is "40 lowercase hex characters, and a whole code span of the
`## 27-15 Task 1` section". At `prediction_commit` that section has five 40-hex spans:
- `ca2b3d18…`: the real HEAD, and `prediction_commit^`;
- `11fbac04…`: the re-certifying commit;
- `f8d913d32d…`: the **superseded pre-fix certifying commit**;
- `c04c2bee…` and `6c51f987…`: two **blob** ids (`git cat-file -t c04c2bee…` gives `blob`).

No other helper reads `head_at_task1`. A grep finds no use outside the 27-18 and 27-19 prediction
helpers.

**Reproduced (`gc4_repro.py` N-B).** `head_at_task1` was set to each of `f8d913d32d6a…`,
`c04c2bee21ea…` and `11fbac04aa88…` in turn. Each time, **all nine helpers report 0 problems in
total**. The record's preconditions can therefore claim they were measured at the pre-fix tree, or
at an object that is not a commit, with no ledger edit.

This is a record-field-only fail-open of the precondition binding. It is not of the suite or
replay provenance, which `run_head` and `measured_at_head` carry and which stay closed. Hence it is
a Warning, not a Critical.

**Fix** (additive; reverts nothing ruled). Bind structurally to what the ledger says the value is:
```python
# in _strict_prediction_text_problems, after the 40-hex validation of prediction_commit:
try:
    parent = _git_rev_parse(f"{prediction_commit}^")  # read-only rev-parse; ca2b3d18... today
except subprocess.CalledProcessError:
    return [f"prediction_commit {prediction_commit!r}: parent unresolvable"]
if preconditions.get("head_at_task1") != parent:
    problems.append(f"head_at_task1 {head_at_task1!r} != prediction_commit^ {parent!r}")
```
Alternatively, in the pure helper, require the span to sit in its own context: the section's
`` **`git rev-parse HEAD`** -> `X` `` line, or "Measured at HEAD `X`". Add planted legs for the
pre-fix commit and the blob id.

### GC3-WR-02: The D27-13 timeout admission is unbounded and does not require the rerun D27-13 mandates

**File:** `tests/test_demo1a_certification_gate_record.py:4178-4194`, `:4199-4200` (`_prediction_outcome_problems`)

**Issue:** Every failed node id with all three of the following is admitted, with no cap and no
requirement that `timeout_rerun` be recorded:
- classified `DI-26-06-TIMEOUT`;
- under `tests/test_demo0_terminal_determinism.py::`;
- `di_26_06_timeout_may_appear is True`.

The pre-registered text the flag is bound to says "**Two** `TimeoutExpired` failures … may also
appear; if they do, … that file is rerun alone" (27-15 Task 1, step 8). `_measurement_problems`
checks only the converse direction, a rerun recorded without a timeout (`:1035-1042`). Nothing
requires a rerun *when* a timeout is present.

**Reproduced (`gc4_repro_b.py` N-G2).** Five planted
`tests/test_demo0_terminal_determinism.py::test_tN` failures were added, each classified
`DI-26-06-TIMEOUT`. The counts were set to `8 failed, 4036 passed, 1 skipped`,
`v3_0_bar.failures_outside_the_d2_residuals` was extended to match, and `timeout_rerun` was left
`null`. **All nine helpers report 0 problems.**

A record whose outcome diverged from the prediction by any number of determinism-file failures,
with no rerun, therefore passes the check written to close GC2-WR-02. The honest record has zero
admissions, and this leaves the "not produced at the fixed tree" class untouched. Hence it is a
Warning.

**Fix** (additive):
```python
if admitted > 2:
    problems.append(f"{admitted} DI-26-06-TIMEOUT admissions exceed the pre-registered two")
if admitted and measurement.get("timeout_rerun") is None:
    problems.append("DI-26-06-TIMEOUT admitted but timeout_rerun is not recorded (D27-13)")
```
Add planted legs for three admissions, and for one admission with `timeout_rerun = null`. The
existing positive control at `:4540-4550` would then need a non-null `timeout_rerun` in its
synthetic record. That leg is new in 27-19 and not a ruled assertion.

## Info

### GC3-IN-01: `full_suite.summary_line`'s duration clause is bound to nothing

**File:** `tests/test_demo1a_certification_gate_record.py:4204-4211`
**Issue:** The outcome check pins the counts but accepts any `in <float>s( (h:mm:ss))?` tail. With
`summary_line = "3 failed, 4041 passed, 1 skipped in 1.00s"`, all nine helpers report 0 problems
(`gc4_repro.py` N-E). The ledger's `## 27-16 Task 1` records the verbatim line in an indented code
block (`:3190`), so it is not a code span.
**Fix:** require `summary_line` to equal a stripped line of the `27-16 Task 1` section, for example
`summary_line in (line.strip() for line in t1.splitlines())`.

### GC3-IN-02: `replay_exit_code` is shape-only; the ledger's recorded `0`, `0`, `6` are not bound

**File:** `tests/test_demo1a_certification_gate_record.py:1711-1712` (pre-existing `_replay_output_problems`); `:3937-3973` (the strict helper does not add it)
**Issue:** Setting the refusal golden's `replay_exit_code` from 6 to 0, and resealing
`output_sha256`, gives 0 problems from all nine helpers (`gc4_repro.py` N-F). This is the
pre-existing CR-03 design ("No check demands `replay_exit_code == 0`"), not a 27-19 regression.
27-19's strict binding covers the table fields only, and the ledger does record
`` `0`, `0`, `6` `` (`27-RED-OBSERVATIONS.md:3388`).
**Fix:** optionally pin the per-scenario exit codes to the ledger's recorded triple, or to a
constant beside `CERTIFICATION_REPLAY_SCENARIOS`.

### GC3-IN-03: `_prediction_outcome_problems` can raise despite "never raises", and accepts bool counts

**File:** `tests/test_demo1a_certification_gate_record.py:4181-4187`, `:4213-4222`
**Issue:** Two gaps:
- **Raises.** An unhashable entry in `failed_node_ids`, for example `["x"]`, raises
  `TypeError: unhashable type: 'list'` at `seen.add` and at `failure_classification.get`
  (`gc4_repro.py` N-H). This fails closed.
- **Accepts bools.** `full_suite.skipped = True` passes, because `True == 1` (N-I). The strict
  ledger helper excludes `bool` for `failed` (`:3922`); the outcome helper does not do the same.

**Fix:** skip, and report, non-`str` node ids before hashing. Compare counts with
`type(x) is int and x == expected`.

---

_Reviewed: 2026-09-27T01:46:26Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
