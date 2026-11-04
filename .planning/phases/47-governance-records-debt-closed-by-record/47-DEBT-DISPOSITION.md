# Phase 47: DEBT_ALL disposition (HGOV-02, D47-02, D47-03, D47-04)

Status: agent-written (plan 47-01 Task 3, 2026-11-04). It disposes of every id of
`46-REVIEW-PACKET.md` § DEBT_ALL. It closes by record only what D47-02 allows: the B11 ids that
re-verify at HEAD. Every other id is listed OPEN against the v6.1 phase that owns it (D47-03,
D47-04). This record rules on nothing; the owner assignments are taken from the plan's pinned owner
table, and the readings marked in § Owner readings are agent readings, not rulings. It feeds the
Phase 51 review packet. The id-equality and rule check is `47-DEBT-ALL-CHECK.py.txt` in this
directory.

Expansion rules (from 47-01 Task 3): the entry `CR40-04, 05, 06, 09, 14 and Info items` gives the
five named ids plus the `### CR40-NN:` headings of `40-REVIEW.md` § `## Info` (CR40-15 .. CR40-22);
an entry of the form `<prefix><a>..<b>` gives each number from `a` to `b` zero-padded to the width of
`a` (with `CR45-I1..I5` and `CR45R2-I1..I3` read as prefix `CR45-I` and `CR45R2-I`); every other
entry is one id equal to its own text.

## Packet entries

<!-- PACKET-ENTRIES:BEGIN -->
| # | Packet entry | Derived block | Expanded ids |
|---|---|---|---|
| 1 | `CR40-04, 05, 06, 09, 14 and Info items` | DEBT-ALL-40-VERIFICATION | CR40-04, CR40-05, CR40-06, CR40-09, CR40-14, CR40-15 .. CR40-22 (13) |
| 2 | `CR40R4-08..17` | DEBT-ALL-40-VERIFICATION | CR40R4-08 .. CR40R4-17 (10) |
| 3 | `CR40R7-02..04` | DEBT-ALL-40-VERIFICATION | CR40R7-02, CR40R7-03, CR40R7-04 (3) |
| 4 | `CR40R8-01..04` | DEBT-ALL-40-VERIFICATION | CR40R8-01 .. CR40R8-04 (4) |
| 5 | `The slowest shard, shard-4, ran 3586.83 s` | DEBT-ALL-40-VERIFICATION | itself (1) |
| 6 | `CR40R5-03` | DEBT-ALL-40-REVIEW-R5 | itself (1) |
| 7 | `CR40R5-04` | DEBT-ALL-40-REVIEW-R5 | itself (1) |
| 8 | `CR40R5-06` | DEBT-ALL-40-REVIEW-R5 | itself (1) |
| 9 | `CR40R5-07` | DEBT-ALL-40-REVIEW-R5 | itself (1) |
| 10 | `CR40R5-08` | DEBT-ALL-40-REVIEW-R5 | itself (1) |
| 11 | `CR40R5-09` | DEBT-ALL-40-REVIEW-R5 | itself (1) |
| 12 | `CR40R5-10` | DEBT-ALL-40-REVIEW-R5 | itself (1) |
| 13 | `IN41-01..07` | DEBT-ALL-41-VERIFICATION | IN41-01 .. IN41-07 (7) |
| 14 | `R2-IN42-02` | DEBT-ALL-42-VERIFICATION | itself (1) |
| 15 | `R5-IN42-01..03` | DEBT-ALL-42-RULINGS-REVIEW-5 | R5-IN42-01, R5-IN42-02, R5-IN42-03 (3) |
| 16 | `T-43-12` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 17 | `T-43-13` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 18 | `T-43-14` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 19 | `T-43-31` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 20 | `T-43-34` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 21 | `T-43-38` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 22 | `T-43-50` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 23 | `T-43-52` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 24 | `T-43-54` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 25 | `T-43-57` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 26 | `T-43-68` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 27 | `T-43-72` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 28 | `T-43-77` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 29 | `T-43-84` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 30 | `T-43-86` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 31 | `T-43-89` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 32 | `CR43-08` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 33 | `CR43-09` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 34 | `CR43-10` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 35 | `CR43-11` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 36 | `GC43-IN-05` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 37 | `GC43-IN-07` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 38 | `GC43-IN-08` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 39 | `GC43B-IN-01` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 40 | `GC43B-IN-02` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 41 | `GC43C-IN-01` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 42 | `GC43C-IN-02` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 43 | `GC43C-IN-03` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 44 | `GC43D-IN-01` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 45 | `GC43D-IN-02` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 46 | `GC43D-IN-03` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 47 | `GC43D-IN-04` | DEBT-ALL-43-VERIFICATION | itself (1) |
| 48 | `UR44-07` | DEBT-ALL-44-VERIFICATION | itself (1) |
| 49 | `R44-96` | DEBT-ALL-44-RULINGS-REVIEW | itself (1) |
| 50 | `R44-97` | DEBT-ALL-44-RULINGS-REVIEW | itself (1) |
| 51 | `R44-99` | DEBT-ALL-44-RULINGS-REVIEW | itself (1) |
| 52 | `R44-100` | DEBT-ALL-44-RULINGS-REVIEW | itself (1) |
| 53 | `R44-103` | DEBT-ALL-44-RULINGS-REVIEW | itself (1) |
| 54 | `R44-105` | DEBT-ALL-44-RULINGS-REVIEW | itself (1) |
| 55 | `R44-113` | DEBT-ALL-44-RULINGS-REVIEW | itself (1) |
| 56 | `R44-114` | DEBT-ALL-44-RULINGS-REVIEW | itself (1) |
| 57 | `R44-115` | DEBT-ALL-44-RULINGS-REVIEW | itself (1) |
| 58 | `R44-119` | DEBT-ALL-44-RULINGS-REVIEW | itself (1) |
| 59 | `CR45-I1..I5` | DEBT-ALL-45-RULINGS-EXECUTE | CR45-I1 .. CR45-I5 (5) |
| 60 | `CR45R2-I1..I3` | DEBT-ALL-45-RULINGS-EXECUTE | CR45R2-I1, CR45R2-I2, CR45R2-I3 (3) |
| 61 | `CR45R2-W2` | DEBT-ALL-45-RULINGS-EXECUTE | itself (1) |
| 62 | `CR45R2-W3` | DEBT-ALL-45-RULINGS-EXECUTE | itself (1) |
| 63 | `CR45R3-I1` | DEBT-ALL-45-VERIFICATION | itself (1) |
| 64 | `45-07 amended its own commit before any other commit` | DEBT-ALL-45-VERIFICATION | itself (1) |
| 65 | `The 45-07 judge waives three Phase 40 binding messages` | DEBT-ALL-45-VERIFICATION | itself (1) |
| 66 | `The 13 known failing ids are pre-existing and unchanged` | DEBT-ALL-45-VERIFICATION | itself (1) |
| 67 | `CR45R3-I2` | DEBT-ALL-45-REVIEW-3 | itself (1) |
<!-- PACKET-ENTRIES:END -->

67 entries, expanding to 107 ids.

## B11 re-verification at HEAD

Measured at HEAD `209ef83c27` (the 47-01 Task 1 commit). Nothing was edited. The decision rule
(47-01 Task 2): an id is CLOSED BY RECORD when every cited line reads as pre-registered and every
node naming it PASSED; otherwise it is OPEN with its fallback owner.

Lines printed at HEAD:

```
--- tests/test_run_service_crash_matrix.py:715
def test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation(
--- tests/test_run_service_crash_matrix.py:794
def test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation(
--- tests/test_run_service_ledger.py:192
def test_a_second_consumption_of_one_authorization_is_refused_whichever_run_attempts_it(
--- tests/test_run_service_ledger.py:479
def test_a_run_publishes_its_ledger_record_before_consumed(
--- tests/test_run_service_store_gates.py:17
  A namespace call with an argument (`vars(x)`, `locals(x)`, another object's `__dict__`) fails.
--- tests/test_run_service_store_gates.py:665
            problems.append(f"namespace call with an argument: {node.func.id}")
--- tests/test_run_service_store_gates.py:1400
        "namespace call with an argument: vars",
--- tests/test_run_service_store_gates.py:1596
def test_the_store_offers_no_delete_and_no_overwrite() -> None:
--- tests/test_run_service_store_gates.py:1619
def test_the_no_delete_gate_fires_on_planted_modules(
--- .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md:261
**Phase 43 residuals T-43-12 and T-43-52: closed on the next invocation.** 43-VERIFICATION.md
--- .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-02-PLAN.md:409
| T-43-14 | Elevation | ... | mitigate | closed by the ledger: `tests/test_run_service_ledger.py::test_a_second_consumption_of_one_authorization_is_refused_whichever_run_attempts_it` and `::test_a_run_publishes_its_ledger_record_before_consumed` (Tasks 1 and 2); ...
--- .planning/phases/42-run-store-persistent-lifecycle/42-07-PLAN.md:93
| T-42-50 | Tampering | ... called with an argument (`vars(x)`, `locals(x)`), ... | mitigate | ... `test_the_no_delete_gate_fires_on_planted_modules`; ...
--- .planning/phases/42-run-store-persistent-lifecycle/42-VERIFICATION.md:209
| `42-06-PLAN.md` T-42-50 | - | `vars(x)` refusal not stated in the row (R5-IN42-01); 42-07 T-42-50 now states it | Info | resolved in the 42-07 restatement |
--- grep -n "read_bytes\|read_text\|open(\|\.read()" src/hayes_verify/run_service_entry.py
420:        index = json.loads((directory / retained.INDEX_NAME).read_bytes().decode("utf-8"))
593:            data = (Path(repository_root) / relative).read_bytes()
788:        return (Path(repository_root) / PINNED_APPLICABILITY_RELATIVE_PATH).read_bytes()
838:        return True, json.loads(Path(path).read_bytes().decode("utf-8"))
--- src/hayes_verify/run_service_entry.py:5-8
(D43-01); this module creates no directory and imports no `os`, `io`, `shutil` or `tempfile`
module. The only files it reads itself are the command's request and authorization files, the
pinned applicability file and the five bound files of `PINNED_BOUND_FILE_SHA256S`; the fixture is
read through demo3.
--- _expected_package_corpus references
406:def _expected_package_corpus(manifest: dict, retained_set_directory: object) -> str | None:
1139:        expected = globals()["_expected_package_corpus"](manifest, retained_set_directory)
1819:        expected = globals()["_expected_package_corpus"](manifest, retained_set_directory)
```

(The 44-02-PLAN.md:409 and 42-07-PLAN.md:93 rows are long; `...` marks text elided here only.)

The test run was one background process, launched with `ps -W | grep -i venv | grep -ic "pytho[n]"`
printing `0` before and after, the porcelain count at 268 (= N0) before launch, and
`hayes_verify.__file__` resolving to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`:

```
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped -p tests.aa4_suite_netblock
  tests/test_run_service_crash_matrix.py::test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation
  tests/test_run_service_crash_matrix.py::test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation
  tests/test_run_service_ledger.py::test_a_second_consumption_of_one_authorization_is_refused_whichever_run_attempts_it
  tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed
  tests/test_run_service_store_gates.py::test_the_store_offers_no_delete_and_no_overwrite
  tests/test_run_service_store_gates.py::test_the_no_delete_gate_fires_on_planted_modules
```

Final summary line, verbatim: `84 passed in 4.40s` (0 failed, 0 errors). The six node ids all
PASSED; `test_the_no_delete_gate_fires_on_planted_modules` is parametrized and ran 79 cases, all
PASSED, including `[vars_of_tempfile_os]`, the plant at `tests/test_run_service_store_gates.py:1397-1401`
whose expected problem is `namespace call with an argument: vars`.

Decisions:

- **T-43-12: CLOSED BY RECORD (owner 47).** `tests/test_run_service_crash_matrix.py:715` reads as
  pre-registered; the record `44-VERIFICATION.md:261`; the node PASSED.
- **T-43-52: CLOSED BY RECORD (owner 47).** `tests/test_run_service_crash_matrix.py:794` reads as
  pre-registered; the record `44-VERIFICATION.md:261`; the node PASSED.
- **T-43-14: CLOSED BY RECORD (owner 47).** `tests/test_run_service_ledger.py:192` and `:479` read as
  pre-registered; the record `44-02-PLAN.md:409`; both nodes PASSED.
- **R5-IN42-01: CLOSED BY RECORD (owner 47).** `tests/test_run_service_store_gates.py:17` (docstring),
  `:665` (enforcement) and `:1400` (plant) read as pre-registered; the records `42-07-PLAN.md:93` and
  `42-VERIFICATION.md:209`; both store-gate nodes PASSED.
- **CR43-09: OPEN (owner 48).** The closure criterion is "every file read this module performs itself
  is named by the :5-8 list". The module's own reads are `:420`, `:593`, `:788` and `:838`. `:420`
  reads the retained set's `retained.INDEX_NAME` in `_expected_package_corpus` (`:406`, called at
  `:1139` in `_verified_package` and at `:1819`), and the `:5-8` list does not name it. The stale
  file-handling claim CR43-09 named is stale again, so it is not closed.

No measured figure differed from the plan's pre-registration.

## Disposition by id

<!-- DEBT-IDS:BEGIN -->
| Id | Group | Disposition | Owner | Evidence |
|---|---|---|---|---|
| `CR40-04` | B1 | OPEN | 50 | scoping B1; HTST-04 |
| `CR40-05` | B2 | OPEN | 50 | scoping B2; HTST-04 |
| `CR40-06` | B2 | OPEN | 50 | scoping B2; HTST-04 |
| `CR40-09` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40-14` | B1 | OPEN | 50 | scoping B1; HTST-04 |
| `CR40-15` | B1 | OPEN | 50 | scoping B1 (40-REVIEW.md Info); HTST-04 |
| `CR40-16` | B1 | OPEN | 50 | scoping B1 (40-REVIEW.md Info); HTST-04 |
| `CR40-17` | B1 | OPEN | 50 | scoping B1 (40-REVIEW.md Info); HTST-04 |
| `CR40-18` | B1 | OPEN | 50 | scoping B1 (40-REVIEW.md Info); HTST-04 |
| `CR40-19` | B4 | OPEN | 50 | scoping B4 (40-REVIEW.md Info); HTST-04 |
| `CR40-20` | B4 | OPEN | 50 | scoping B4 (40-REVIEW.md Info); HTST-04 |
| `CR40-21` | B6 | OPEN | 51 gate | scoping B6 (40-REVIEW.md Info); D47-03 |
| `CR40-22` | B6 | OPEN | 51 gate | scoping B6 (40-REVIEW.md Info); D47-03 |
| `CR40R4-08` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R4-09` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R4-10` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R4-11` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R4-12` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R4-13` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R4-14` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R4-15` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R4-16` | B5 | OPEN | 51 gate | scoping B5; lapse for v6.1 recorded in .planning/v6.1-DISPATCH-RULE.md, template text unchanged, so not closed by record under D47-02 |
| `CR40R4-17` | B5 | OPEN | 50 | scoping B5; HTST-04 (owner reading, see below) |
| `CR40R7-02` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R7-03` | B4 | OPEN | 50 | scoping B4; HTST-04 |
| `CR40R7-04` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R8-01` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
| `CR40R8-02` | B4 | OPEN | 50 | scoping B4; HTST-04 |
| `CR40R8-03` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
| `CR40R8-04` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
| `The slowest shard, shard-4, ran 3586.83 s` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
| `CR40R5-03` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R5-04` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R5-06` | B3 | OPEN | 50 | scoping B3; HTST-04 |
| `CR40R5-07` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
| `CR40R5-08` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
| `CR40R5-09` | B4 | OPEN | 50 | scoping B4; HTST-04 |
| `CR40R5-10` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
| `IN41-01` | B7 | OPEN | 49 | scoping B7; HCON-02 |
| `IN41-02` | B7 | OPEN | 49 | scoping B7; HCON-02 |
| `IN41-03` | B7 | OPEN | 49 | scoping B7; HCON-02 |
| `IN41-04` | B7 | OPEN | 49 | scoping B7; HCON-02 |
| `IN41-05` | B8 | OPEN | 50 | scoping B8; HTST-03 (owner reading, see below) |
| `IN41-06` | B7 | OPEN | 49 | scoping B7; HCON-02 |
| `IN41-07` | B7 | OPEN | 49 | scoping B7; HCON-02 |
| `R2-IN42-02` | B9 | OPEN | 49 | scoping B9; HSTO-02 |
| `R5-IN42-01` | B11 | CLOSED BY RECORD | 47 | tests/test_run_service_store_gates.py:17 docstring, tests/test_run_service_store_gates.py:665 enforcement, tests/test_run_service_store_gates.py:1400 plant; .planning/phases/42-run-store-persistent-lifecycle/42-07-PLAN.md:93 and .planning/phases/42-run-store-persistent-lifecycle/42-VERIFICATION.md:209; test_the_store_offers_no_delete_and_no_overwrite and test_the_no_delete_gate_fires_on_planted_modules[vars_of_tempfile_os] PASSED at 209ef83c27 |
| `R5-IN42-02` | B10 | OPEN | 50 | scoping B10; HTST-04 |
| `R5-IN42-03` | B10 | OPEN | 50 | scoping B10; HTST-04 |
| `T-43-12` | B11 | CLOSED BY RECORD | 47 | tests/test_run_service_crash_matrix.py:715; .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md:261; test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation PASSED at 209ef83c27 |
| `T-43-13` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-14` | B11 | CLOSED BY RECORD | 47 | tests/test_run_service_ledger.py:192 and tests/test_run_service_ledger.py:479; .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-02-PLAN.md:409; both ledger nodes PASSED at 209ef83c27 |
| `T-43-31` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-34` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-38` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-50` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-52` | B11 | CLOSED BY RECORD | 47 | tests/test_run_service_crash_matrix.py:794; .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md:261; test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation PASSED at 209ef83c27 |
| `T-43-54` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-57` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-68` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-72` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-77` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-84` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-86` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `T-43-89` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `CR43-08` | B13 | OPEN | 48 | scoping B13; HSEAL-02 |
| `CR43-09` | B11 | OPEN | 48 | B11 re-opened at HEAD (Task 2): src/hayes_verify/run_service_entry.py:420 read of retained.INDEX_NAME is not in the :5-8 list (owner reading, see below) |
| `CR43-10` | B14 | OPEN | 49 | scoping B14; HTRM-02 |
| `CR43-11` | B16 | OPEN | 50 | scoping B16; HTST-04 |
| `GC43-IN-05` | B15 | OPEN | 49 | scoping B15; HTRM-02 (owner reading, see below) |
| `GC43-IN-07` | B15 | OPEN | 49 | scoping B15; HTRM-02 (owner reading, see below) |
| `GC43-IN-08` | W3 | FIXED IN 47 (D47-06) | 47 | `.planning/phases/43-terminal-records-the-run-entry/43-VALIDATION.md:65` |
| `GC43B-IN-01` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
| `GC43B-IN-02` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
| `GC43C-IN-01` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
| `GC43C-IN-02` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
| `GC43C-IN-03` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
| `GC43D-IN-01` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
| `GC43D-IN-02` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
| `GC43D-IN-03` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
| `GC43D-IN-04` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
| `UR44-07` | B17 | OPEN | 50 | scoping B17; HTST-04 |
| `R44-96` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
| `R44-97` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
| `R44-99` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `R44-100` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
| `R44-103` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
| `R44-105` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
| `R44-113` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
| `R44-114` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
| `R44-115` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
| `R44-119` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
| `CR45-I1` | B19 | OPEN | 49 | scoping B19; HRET-03 |
| `CR45-I2` | B19 | OPEN | 49 | scoping B19; HRET-03 |
| `CR45-I3` | B19 | OPEN | 49 | scoping B19; HRET-03 (owner reading, see below) |
| `CR45-I4` | B19 | OPEN | 49 | scoping B19; HRET-03 |
| `CR45-I5` | B19 | OPEN | 49 | scoping B19; HRET-03 |
| `CR45R2-I1` | B20 | OPEN | 50 | scoping B20; HTST-04 |
| `CR45R2-I2` | B21 | OPEN | 51 gate (no clear owner) | scoping B21; linked to CR45-W2 in Phase 48 but named by no v6.1 requirement or criterion |
| `CR45R2-I3` | B20 | OPEN | 50 | scoping B20; HTST-04 |
| `CR45R2-W2` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
| `CR45R2-W3` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
| `CR45R3-I1` | B19/B20 | OPEN | 49 | scoping B19/B20; HRET-03 |
| `45-07 amended its own commit before any other commit` | B22 | OPEN | 51 gate (no clear owner) | scoping B22; named by no v6.1 requirement or criterion |
| `The 45-07 judge waives three Phase 40 binding messages` | B22 | OPEN | 51 gate (no clear owner) | scoping B22; named by no v6.1 requirement or criterion |
| `The 13 known failing ids are pre-existing and unchanged` | B23 | OPEN | 50 | scoping B23; HXF-01/HXF-02 |
| `CR45R3-I2` | B19/B20 | OPEN | 49 | scoping B19/B20; HRET-03 |
<!-- DEBT-IDS:END -->

Expected per-owner counts (plan 47-01 Task 3, with Task 2's result as pre-registered): 47 closed 4,
47 open 1 (GC43-IN-08, until 47-02 Task 2), 48: 2, 49: 26, 50: 36, 51 gate: 35, 51 gate (no clear
owner): 3; total 107. B6 and B12 (24 ids) are all OPEN with owner `51 gate` (D47-03).

## Owner readings (agent reading, not a ruling)

Each of these is an agent reading from the plan's pinned owner table, stated so it can be corrected.
None is a developer ruling.

1. GC43-IN-05 and GC43-IN-07 go to 49. The scoping suggested 48 "if chosen", but HTRM-02 names
   them.
2. CR45-I3 goes to 49. The scoping suggested 48 "if chosen", but HRET-03 names it.
3. GC43B-IN-01/02, GC43C-IN-01..03 and GC43D-IN-01..04 go to 49, because Phase 49 criterion 3 names
   "each GC43 item", although HTST-04's self-evidence gaps overlap.
4. IN41-05 goes to 50: HTST-03 owns its HEAD leg, while HCON-02 names IN41-01..07 in Phase 49.
5. CR43-09 goes to 48. No requirement or criterion names it; the HSEAL-04 `_verified_package` path
   calls `_expected_package_corpus`, which holds the read at
   `src/hayes_verify/run_service_entry.py:420`.
6. CR40R4-17 goes to 50 under HTST-04. No requirement or criterion names it; it is
   SUITE-SHARD-PROCEDURE.md text, the shard tooling HTST-04 covers.

## Check output (as of the 47-01 Task 3 commit)

`./.venv/Scripts/python.exe .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-ALL-CHECK.py.txt`
(exit 0):

```
ENTRIES packet=67 record=67 missing=0 extra=0
IDS expanded=107 record=107 missing=0 extra=0 duplicates=0
OWNERS 47 closed: 4; 47 open: 1; 48: 2; 49: 26; 50: 36; 51 gate: 35; 51 gate (no clear owner): 3; total 107
PROBLEMS 0
```

`./.venv/Scripts/python.exe .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-ALL-CHECK.py.txt --self-test`
(exit 0):

```
m1 caught: id missing: CR40-04
m2 caught: id extra: ZZ-00
m3 caught: D47-03: T-43-13 is not OPEN with Owner 51 gate
m4 caught: missing heading: ## Owner readings (agent reading, not a ruling)
m5 caught: D47-06: GC43-IN-08 is FIXED IN 47 but 43-VALIDATION.md is not in its post-state
SELF-TEST 5/5
```

Plan 47-02 Task 2 later changes the GC43-IN-08 row to FIXED IN 47 (D47-06); 47-02-SUMMARY.md
carries the re-run check output.
