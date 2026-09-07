---
phase: 08-identity-preservation-non-substitution
plan: 03
subsystem: testing
tags: [ident-01, independent-re-read, byte-comparability, non-vacuity, personal-identifier]

# Dependency graph
requires:
  - phase: 08-02
    provides: >-
      the per-stream identity map (`identity` field, `IDENTITY_SOURCES` constants, three presence
      states) this plan proves byte-comparable
provides:
  - >-
    Two independent-re-read comparison legs (value equality, blob-hash equality) over every
    non-NOT_DECLARED identity entry in all three stream adapters, each with an exact per-stream
    count assertion so the loop cannot pass on an empty comparison
  - >-
    A module-local, never-imported-from-the-adapter `_independent_walk` in each of the three
    adapter test files, itself proven by a non-vacuity control before being trusted
  - >-
    Ordered (label, presence) equality controls per stream, guarding against a future record
    silently starting to declare a currently-NOT_DECLARED kind
  - >-
    CPP3's reviewer identity verified by relational fact only, with an in-file self-check that its
    value is never a substring of the test file's own source
affects:
  - 08-04 (D8-06's runtime provenance binding builds on the same IDENTITY_SOURCES/identity surface)
  - 09 (Phase 9's certification gate may cite these tests as the closure of IDENT-01)

tech-stack:
  added: []
  patterns:
    - >-
      Per-file duplicated `_independent_walk`, written fresh in each of the three adapter test
      files rather than imported from the adapter under test or shared across test files -- a walk
      borrowed from the module under test would prove only that the adapter agrees with itself
    - >-
      Exact per-stream count assertions (4/2 AA4, 2/1 Ruby, 3/1 CPP3) as the load-bearing
      non-vacuity mechanism for the comparison loops, distinct from and in addition to the
      value-equality assertions themselves
    - >-
      Personal-identifier comparison never uses a literal on either side
      (`envelope_value == independently_reread_value`), backed by an in-file self-check
      (`value not in Path(__file__).read_text(...)`)

key-files:
  created: []
  modified:
    - tests/test_stream_adapter_aa4.py
    - tests/test_stream_adapter_ruby.py
    - tests/test_stream_adapter_cpp3.py

decisions:
  - >-
    Rephrased the walker's own docstring (all three files) to describe the adapter's dotted-field
    walker by role rather than by its literal name `_walk_dotted_field`, after the plan's own
    acceptance criterion (`grep -c '_walk_dotted_field' ... returns 0`) caught the literal
    appearing in prose explaining why it is not imported -- the design is unchanged, only the
    literal mention was removed, mirroring 07-01's and 07-03's precedent for the same class of
    self-trip.
requirements-completed: [IDENT-01]

metrics:
  duration: ~70min
  completed: 2026-09-02
---

# Phase 8 Plan 03: Independent re-read byte comparison for every stream's identity Summary

IDENT-01 is now executable: 16 new tests across the three adapter test files re-read every
declared identity value straight through `read_blob_bytes_at` (never through the adapter under
test), parse it with a fresh module-local walker, and assert both value equality and blob-hash
equality against the envelope's own `detail.blob_sha256_by_artifact` entry -- each comparison loop
guarded by an exact per-stream count assertion (AA4 4/2, Ruby 2/1, CPP3 3/1) so a loop that
silently compares nothing fails.

## What Was Built

**Task 1 (AA4)** added `_independent_walk`, a non-vacuity control for the walker itself
(distinguishing a present-`null` value, an absent key, and a dotted path whose first segment is
not a dict), `test_every_declared_identity_value_equals_an_independent_reread` (leg 1, count == 4),
`test_every_declared_identity_value_sits_in_a_blob_whose_hash_the_envelope_records` (leg 2,
distinct-artifact count == 2, keeping the shipped D7-14 non-circularity guard), and
`test_the_identity_presence_classes_match_the_measured_record` (the ordered `(label, presence)`
equality control: target DECLARED, authorization DECLARED, reviewer DECLARED_NULL, evidence
NOT_DECLARED, certification DECLARED).

**Task 2 (Ruby)** mirrored Task 1's four tests with Ruby's own counts (2 declared entries, 1
distinct artifact) and ordered presence list (target/authorization/reviewer NOT_DECLARED, evidence
and certification DECLARED). Added
`test_the_three_not_declared_identity_entries_carry_the_structural_null_triple`, asserting Ruby's
three NOT_DECLARED entries explicitly rather than only skipping them inside the comparison loop, so
a future record that starts declaring a target, authorization or reviewer identity turns this test
red. Added `test_the_evidence_identity_is_the_blob_oid_the_record_declares_and_the_manifest_pins`,
binding the evidence identity value to the citation in `envelope["citations"]` whose
`cited_by_field` is `published_closure.blob_oid` -- the one place a stream's identity and its own
citation set name the same object.

**Task 3 (CPP3)** mirrored Tasks 1-2 with CPP3's own counts (3 declared entries, 1 distinct
artifact) and ordered presence list (target/certification NOT_DECLARED, authorization/reviewer/
evidence DECLARED). Added `test_the_reviewer_identity_is_verified_without_writing_its_value`: the
comparison `envelope_value == independently_reread_value` is performed with neither side ever a
literal, and the test additionally reads its own source text
(`Path(__file__).read_text(encoding="utf-8")`) and asserts the reviewer's value is not a substring
of it -- a structural self-check that makes this file unable to acquire the literal in a later edit
without turning red. Added `test_the_evidence_identity_is_the_field_cr01_left_unguarded`, binding
CPP3's evidence identity (`review_git_blob_oid`) to its citation and, in its docstring, to the
divergence gate plan 08-01 repaired.

## RED Observations

All three required RED observations were performed exactly as the plan specifies, and each was
reverted with the file confirmed byte-identical to its pre-mutation state before the task was
considered complete.

**Task 1 (AA4).** `entry["field_path"]` was temporarily replaced with the fixed literal
`"no_such_field"` inside `test_every_declared_identity_value_equals_an_independent_reread`. Result:

```
walked_value, present = _independent_walk(independently_parsed, "no_such_field")
>           assert present
E           assert False
tests\test_stream_adapter_aa4.py:239: AssertionError
1 failed, 2 passed, 15 deselected in 3.77s
```

Restored; `./.venv/Scripts/python.exe -m pytest tests/test_stream_adapter_aa4.py -q` then reported
20 passed, 0 failed.

**Task 1's tautology check (also required by the plan, ahead of Task 2).** Before believing the
comparison test, `assert walked_value == entry["value"]` was temporarily replaced with
`assert walked_value == walked_value` -- a literal self-comparison. Result: the test still passed
(`1 passed in 4.62s`), including its count assertion, confirming the plan's point exactly: the
*count* assertion is what stops the loop from passing on an *empty* comparison; it is not, and was
never claimed to be, a substitute for the value-equality assertion itself catching a tautological
rewrite of that same assertion. Restored; the file's own RED/green cycle above was re-run clean
afterward.

**Task 2 (Ruby).** Ruby's `target` entry in the ordered-list assertion inside
`test_the_identity_presence_classes_match_the_measured_record` was temporarily changed from
`("target", "NOT_DECLARED")` to `("target", "DECLARED")`. Result:

```
E       AssertionError: assert [('target', '..., 'DECLARED')] == [('target', '..., 'DECLARED')]
E         At index 0 diff: ('target', 'NOT_DECLARED') != ('target', 'DECLARED')
tests\test_stream_adapter_ruby.py:333: AssertionError
1 failed in 4.18s
```

Restored; `./.venv/Scripts/python.exe -m pytest tests/test_stream_adapter_ruby.py -q` then reported
28 passed, 0 failed.

**Task 3 (CPP3).** The real reviewer value (read live via the real provider, never typed as a
literal into any committed file) was appended as a temporary trailing comment line to
`tests/test_stream_adapter_cpp3.py`, inside a single atomic Python script that wrote the mutation,
ran both gates, and restored the original file content in a `finally` block regardless of outcome.
Both gates failed as required:

```
SELF-CHECK RC: 1
FAILED tests/test_stream_adapter_cpp3.py::test_the_reviewer_identity_is_verified_without_writing_its_value
GOVERNANCE RC: 1
FAILED tests/test_stream_phase_governance.py::test_no_phase_seven_file_carries_the_cpp3_approver_identifier
```

After restoration, `grep -c "temporary non-vacuity probe" tests/test_stream_adapter_cpp3.py` and a
case-insensitive grep for the identifier's domain token both returned `0`, and
`git diff --stat -- tests/test_stream_adapter_cpp3.py` showed only this plan's own committed
additions (170 insertions) -- no residue of the inserted comment. The file was then confirmed green:
`./.venv/Scripts/python.exe -m pytest tests/test_stream_adapter_cpp3.py -q` reported 30 passed, 0
failed.

## Verification Performed

**Task 1:** `tests/test_stream_adapter_aa4.py -k "identity or independent_walk" -x -q` -> 5 passed
(floor: at least 5). `grep -c '_walk_dotted_field' tests/test_stream_adapter_aa4.py` -> 0 (after the
docstring rephrase documented under Decisions). Literal `4` and `2` count assertions both present
in the file. `grep -c 'twgglobal' tests/test_stream_adapter_aa4.py` -> 0.
`./.venv/Scripts/python.exe -m ruff check tests/test_stream_adapter_aa4.py` -> all checks passed.
Full file: 20 passed, 0 failed.

**Task 2:** `tests/test_stream_adapter_ruby.py -k "identity or independent_walk or evidence" -x -q`
-> 7 passed (floor: at least 6). `grep -c '_walk_dotted_field'` -> 0. Literal `2` and `1` count
assertions both present. `./.venv/Scripts/python.exe -m ruff check tests/test_stream_adapter_ruby.py`
-> all checks passed. Full file: 28 passed, 0 failed.

**Task 3:** `tests/test_stream_adapter_cpp3.py -k "identity or independent_walk or evidence or
reviewer" -x -q` -> 7 passed (floor: at least 6). `grep -c '_walk_dotted_field'` -> 0. Literal `3`
and `1` count assertions both present.
`./.venv/Scripts/python.exe -m pytest tests/test_stream_phase_governance.py -k approver -q` -> 2
passed, 0 failed (proves no edited file acquired the approver's domain token).
`./.venv/Scripts/python.exe -m ruff check tests/test_stream_adapter_cpp3.py` -> all checks passed.
The nine-file wave-boundary sweep named in the plan's acceptance criteria (three adapter test
files, the reader, phase governance, and the four Phase-5 suite-wide sweeps) -> **186 passed, 0
failed**.

**Full suite, before this plan (measured at 08-02 close, re-confirmed live):** 959 passed, 0
failed. **Full suite, after this plan:** **975 passed, 0 failed**, 251.50s -- exactly 959 + 16 (4
new AA4 tests + 6 new Ruby tests + 6 new CPP3 tests), nothing else regressed.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Walker docstring's own literal name of the adapter's function tripped the
plan's own `_walk_dotted_field`-absence gate**
- **Found during:** Task 1, first verification run of the file's own grep acceptance criterion
- **Issue:** `_independent_walk`'s docstring explained "written fresh rather than importing the
  adapter's own `_walk_dotted_field`" -- the literal function name in prose made
  `grep -c '_walk_dotted_field' tests/test_stream_adapter_aa4.py` return `1`, not `0`, even though
  no import of that function exists anywhere in the file. This is the same self-trip class 07-01
  and 07-03 recorded: an offender-literal sweep matches prose describing the offender, not only an
  actual violation.
- **Fix:** Rephrased the docstring in all three adapter test files to describe the adapter's
  dotted-field walker by role ("the adapter's own equivalent dotted-field walker") rather than by
  its literal name. The design and the comparison behaviour are unchanged.
- **Files modified:** `tests/test_stream_adapter_aa4.py`, `tests/test_stream_adapter_ruby.py`,
  `tests/test_stream_adapter_cpp3.py`
- **Commit:** folded into each task's own commit (`cebc6c1ab7`, `db30f13ecf`, `8c6626582d`
  respectively), since it is a same-task correction discovered while turning that task's own
  acceptance criterion green.

No other deviations. The comparison legs, count assertions, ordered presence controls, and the
CPP3 reviewer/evidence tests all match the plan's action text.

## Threat Model Resolution

| Threat ID | Disposition | Verified |
|---|---|---|
| T-8-15 | mitigate | The literal `4`/`2` (AA4), `2`/`1` (Ruby), `3`/`1` (CPP3) count assertions, each observed present in its file by grep and each proven load-bearing by Task 1's required tautology check (see § RED Observations) |
| T-8-16 | mitigate | `_independent_walk` in all three files, never importing the adapter's `_walk_dotted_field` (`grep -c` returns 0 in all three), each proven by its own non-vacuity control before being trusted |
| T-8-17 | mitigate | The blob-hash leg (`test_every_declared_identity_value_sits_in_a_blob_whose_hash_the_envelope_records`) in all three files, keeping the shipped D7-14 re-serialisation-inequality guard |
| T-8-18 | mitigate | `test_the_reviewer_identity_is_verified_without_writing_its_value`'s in-file self-check, plus the shipped `test_no_phase_seven_file_carries_the_cpp3_approver_identifier`, both observed failing against a deliberately inserted literal (§ RED Observations, Task 3) before being trusted |
| T-8-19 | mitigate | `test_the_identity_presence_classes_match_the_measured_record` in all three files, ordered-list equality, observed failing against a single-entry mutation (§ RED Observations, Task 2) |
| T-8-20 | mitigate | Only the three named test files were edited; every ruff invocation was file-scoped; no `git clean`/`reset`/`stash`/`checkout --` (blanket) was run at any point; the one scoped, atomic insert-run-restore for Task 3's RED observation left no residue (confirmed by grep and `git diff --stat`) |
| T-8-21 | mitigate | Every command in this plan used `./.venv/Scripts/python.exe`; the Phase-7 interpreter-binding gate re-ran green as part of the wave-boundary sweep |
| T-8-22 | accept | No test in this plan uses `tmp_path`; carried unchanged per the plan's own register |
| T-8-SC | accept | No package installed; carried unchanged per the plan's own register |

## Self-Check: PASSED

- `tests/test_stream_adapter_aa4.py` -- FOUND
- `tests/test_stream_adapter_ruby.py` -- FOUND
- `tests/test_stream_adapter_cpp3.py` -- FOUND
- Commit `cebc6c1ab7` (Task 1) -- FOUND in `git log --oneline --all`
- Commit `db30f13ecf` (Task 2) -- FOUND in `git log --oneline --all`
- Commit `8c6626582d` (Task 3) -- FOUND in `git log --oneline --all`

## Next Phase Readiness

IDENT-01 is now backed by a real, observed-red-before-trusted executable gate across all three
streams and can be marked complete in `REQUIREMENTS.md`. Plan 08-04 (D8-06's runtime provenance
binding) builds directly on the same `IDENTITY_SOURCES`/`identity` surface this plan proved
byte-comparable. No blockers.

---
*Phase: 08-identity-preservation-non-substitution*
*Completed: 2026-09-02*
