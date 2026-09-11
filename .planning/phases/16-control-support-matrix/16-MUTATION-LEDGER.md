# 16-MUTATION-LEDGER.md -- the mutation-kill registry for the control support matrix

**Written:** 2026-09-11, plan `16-03`, Task 1.

## Why this document exists

ROADMAP SC2 requires D16-07's rename/absence arm and both CTRL-03 inversions to be proved by
mutation instead of by a green run over data that never exercises them, and each inversion must
be observed RED against its named defect before it is trusted. D15-08's discipline is followed:
mutants live in a registry, each has a named killer, a sweep proves each is killed, and this
ledger is pinned to the registry so it cannot silently drift from the code that proves it.

Plan `16-04` extends this ledger with M16-07 and M16-08, two leak mutants that attack D16-04's
candidate-isolation invariant (T-16-20): no candidate value may ever reach a published field,
state, or count. Both are killed by `test_candidate_isolation_holds`, defined in
`tests/test_demo0_control_support_matrix.py` and imported here by basename (the killer runs
in-process the same way every other killer does).

`tests/test_demo0_control_support_matrix_mutation_kills.py::_MUTANTS` is this table's executable
twin. `tests/test_demo0_control_support_matrix_mutation_kills.py::test_the_mutation_ledger_matches_the_registry`
parses this table's five columns and asserts, per mutant, that the (kind, swapped attribute,
killer, message substring) tuple matches `_MUTANTS` exactly.

## The eight mutants, killed

| ID | Kind | Swapped attribute | Killer | Expected substring |
|---|---|---|---|---|
| M16-01 | input | `load_matrix_sources` | `test_every_real_row_confirms_identity` | `IDENTITY_NAME_MISMATCH` |
| M16-02 | input | `load_matrix_sources` | `test_every_real_row_confirms_identity` | `IDENTITY_NAME_ABSENT` |
| M16-03 | code | `_evaluate_evaluator_condition` | `test_machine_ready_inversion_unsupported_evaluator` | `MACHINE_READY` |
| M16-04 | code | `select_machine_support_state` | `test_machine_ready_inversion_unsupported_evaluator` | `MACHINE_READY` |
| M16-05 | code | `_evaluate_evidence_condition` | `test_eligibility_inversion_no_evidence_authority` | `demo_eligible` |
| M16-06 | code | `derive_demo_eligible` | `test_eligibility_inversion_no_evidence_authority` | `demo_eligible` |
| M16-07 | code | `_attach_candidate_classification` | `test_candidate_isolation_holds` | `published field` |
| M16-08 | code | `compute_derived_counts` | `test_candidate_isolation_holds` | `published field` |

## What each mutant attacks

- **M16-01** (D16-07): `load_matrix_sources` is swapped for a wrapper that returns a deep copy of
  the real sources with EMS-CTRL-042's catalog `control_name` appended with `" (renamed)"`, so it
  no longer agrees with the (unmutated) scope-registry name. Killed by
  `test_every_real_row_confirms_identity`, which walks every row from `m.classify_control_rows`
  and requires condition 1 DEMONSTRATED for all of them.
- **M16-02** (D16-07): the same wrapper shape, instead deleting EMS-CTRL-042's catalog
  `control_name` entirely. Killed by the same control, which now observes `IDENTITY_NAME_ABSENT`.
- **M16-03** (CTRL-03 inversion 1, D16-13): `_evaluate_evaluator_condition` is swapped for a
  defect that returns DEMONSTRATED `EVALUATOR_CONFIRMED` regardless of the registry row's
  `supported` flag. Killed by `test_machine_ready_inversion_unsupported_evaluator`, which builds
  an all-green row (`_all_green_sources`), flips `supported` to `False`, and requires the state to
  stay `UNSUPPORTED` rather than becoming `MACHINE_READY`.
- **M16-04** (CTRL-03 inversion 1, D16-13): `select_machine_support_state` is swapped for a
  defect that returns `MACHINE_READY` whenever conditions 3, 4, 7, 8 and 9 are DEMONSTRATED,
  ignoring condition 5 entirely. Killed by the same control as M16-03.
- **M16-05** (CTRL-03 inversion 2): `_evaluate_evidence_condition` is swapped for a defect that
  returns DEMONSTRATED `EVIDENCE_AUTHORITY_AGREED` unconditionally. Killed by
  `test_eligibility_inversion_no_evidence_authority`, which builds an all-green row (condition 6
  replaced via a nested `apply_mutant` on `_evaluate_target_technology_condition`, since D16-09
  otherwise makes it constant), removes the evidence authority in three different ways, and
  requires `demo_eligible` to stay `False` each time.
- **M16-06** (CTRL-03 inversion 2): `derive_demo_eligible` is swapped for a defect that ignores
  key `"3"` entirely when deriving eligibility. Killed by the same control as M16-05.
- **M16-07** (D16-04, T-16-20): `_attach_candidate_classification` is swapped for a defect that
  calls through to the real function and then also overwrites the published `machine_support_
  state` and `demo_eligible` with the candidate row's own values. Killed by
  `test_candidate_isolation_holds` (`tests/test_demo0_control_support_matrix.py`), which builds
  the matrix twice -- once over real inputs, once with every candidate input made maximally
  favourable -- and requires every published field to stay identical between the two builds.
- **M16-08** (D16-04, T-16-20): `compute_derived_counts` is swapped for a defect that substitutes
  a row's own `candidate_classification.candidate_demo_eligible` (when present) for its
  `demo_eligible` before counting. Killed by the same control as M16-07, via its recomputation of
  `compute_derived_counts` over the merged (candidate-carrying) rows against the stored
  `derived_counts`.

## How to add a mutant

1. Write the replacement factory in `tests/test_demo0_control_support_matrix_mutation_kills.py`,
   starting from `_fresh_sources()` (a deep copy of `_REAL_SOURCES`) for an "input" mutant, or
   defining a standalone replacement function for a "code" mutant that swaps one evaluator or
   derivation function -- never a fixture written to disk, never a second live read.
2. Add a `Mutant(...)` entry to `_MUTANTS` naming the killer test and a message substring specific
   enough to discriminate it from every other declared mutant's substring.
3. Add the matching row to this table's own five-column table, by hand, transcribing the killer
   test name and the message substring the registry asserts on.
4. Run
   `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py --basetemp=.pytest-temp`
   and confirm `test_the_mutation_ledger_matches_the_registry` and
   `test_every_declared_mutant_is_killed_by_its_named_control` both still pass.

If a mutant is declared but its killer test never fails, that is a finding about the *control*:
strengthen the control, never delete the mutant to make the ledger pass.

## Self-count

```
./.venv/Scripts/python.exe -c "
import re, pathlib
t = pathlib.Path('.planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md').read_text(encoding='utf-8')
row_re = re.compile(r'^\| (M16-\d\d) \|')
rows = [m.group(1) for line in t.splitlines() if (m := row_re.match(line))]
print(len(rows), len(set(rows)))
"
8 8
```

---

*Phase: 16-control-support-matrix*
*Plan: 16-03 Task 1 (M16-01/M16-02), Task 2 (M16-03..M16-06)*
*Written: 2026-09-11*
