# Phase 87: Read-Model Residue Keys - Research

**Researched:** 2026-12-16 at HEAD ae0141e705 (branch `planning/aa4-d8-milestone`)
**Domain:** Fixed-detail shape-check refusals in `src/hayes_verify/demo5_read_model.py`, plus in-memory plant tests
**Confidence:** HIGH. Every line cited was read at HEAD, and the RED claim was measured with a scratch probe.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
- **D87-01:** The six row-level keys are required on every row: accounting `accounting_state`, `outcome`,
  `unresolved_condition` and `reason_code`; package-control `evaluator_output` and `cited_records`. Each uses the form
  `any("<key>" not in row for row in ...)`, the same as the existing `control_id` checks. Both writers always emit these
  keys on every row (`run_service_terminal.py:191,300-326`; `demo3_fixture_run.py:465-475`). A check is not limited to the
  rows or states where the key is read.
- **D87-02:** The checks test presence only. A present but wrong-typed value is out of scope; it is carried under D87-06.
- **D87-03:** Details are literal strings with no value and no path (D85-08):
  `the terminal record lacks reason_code`, `... lacks stopped_at`, `... lacks cause_code`, `... lacks known_limitations`;
  `an accounting row lacks accounting_state`, `... lacks outcome`, `... lacks unresolved_condition`, `... lacks reason_code`;
  `a package control lacks evaluator_output`, `a package control lacks cited_records`;
  `the package lacks fixture_statement`. Each must be unique among the source's string constants (`_source_strings()`).
- **D87-04:** Checks are grouped by record: terminal keys after the `terminal_state` check; accounting keys after the
  accounting-row `control_id` check; package-control keys after the package-control `control_id` check;
  `fixture_statement` with the package-side checks. Within a group, RCKEY-01 list order. Every package-side check is
  guarded by `package is not None`. Precedence stays terminal, then accounting, then package.
- **D87-05:** The residue beyond the 11 is listed by name, with file:line, in the plan SUMMARY under "Carried". The phase
  VERIFICATION checks that list one-to-one against `.planning/research/v8.0/RESEARCH.md` § 3. No separate carry file and
  no test that pins the residue.
- **D87-06:** The carried list also names one class § 3 does not: a residue key that is present but wrong-typed still
  escapes uncoded. VERIFICATION treats it as a disclosed addition, not a mismatch.
- **D87-07:** One plan, RED task first. Task 1 extends `MISSING_KEY_PLANTS`, `EXPECTED_MISSING_KEY_DETAIL`
  (and `MISSING_TERMINAL_KEYS` or an equivalent table) and `_missing_key_plant` with the 11 plants, runs them, records each
  of the 11 failing by its own `AssertionError`, and commits. Task 2 adds the 11 checks and shows all green. RED-before-fix
  is a hard acceptance criterion with a check per plant. ImportError, a collection error, or an uncoded `KeyError`
  escaping the test do not count as RED. Record RED evidence by hand (the TDD gate cannot parse pytest).
- **D87-08:** Verify set: `tests/test_demo5_read_model.py`, `tests/test_demo5_purity.py`,
  `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo5_report*.py`, and the two consumption sweeps
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` and
  `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`.
  `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` stays out (D78-10).

### Claude's Discretion
- The structure of the plant builder (one table keyed by record kind, or branches) is open, provided every plant is built
  in memory, asserts `planted != original`, and rebinds digests where a package changes (`_rebound`).
- The leg extension is open, provided `test_the_missing_key_refusals_are_load_bearing` asserts `KeyError` for all 16
  plants when the shape check is disarmed, and `test_the_missing_key_details_are_load_bearing` keeps exactly one survivor
  (its control plant) over all 16.

### Deferred Ideas (OUT OF SCOPE)
- Type checks on the residue keys (a wrong-typed value escapes uncoded). Carried by name (D87-06).
- The residue beyond the 11 (research § 3). Carried by name (D87-05), not fixed.
- Out of scope: any console code (Phases 88-91), any new refusal code, any type check.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| RCKEY-01 | 11 coded presence refusals, each RED by `AssertionError` before the fix, both legs covering all 16 plants, closure pins unchanged | Verified first-read sites (below), measured RED probe, test mechanics, `CLOSURE_PINS` check |
| RCKEY-02 | Every uncoded `KeyError` site beyond the 11 listed by name as carried | Residue table re-verified against current source (below) |
</phase_requirements>

## Summary

The milestone research (`.planning/research/v8.0/RESEARCH.md` § 3 and § 8) is correct against current source. Every
first-read line number in its key table matches HEAD without drift. I found no contradiction with CONTEXT or § 3. The
phase is 11 `if ...: return "<literal>"` lines in `_records_shape_problem` and 11 plant entries in one test file.

I measured the RED mechanics with a scratch probe, outside the repository. On the `plain` fixture, with the 11 keys
deleted one at a time (row-level plants on row 0 or control 0, `fixture_statement` on the package), `_build` raises an
uncoded `KeyError` for every one. It raises the same `KeyError` with `_records_shape_problem` disarmed. So each plant
reaches today's uncoded failure, and the existing test form turns that into an `AssertionError`, not an escaping
`KeyError`. See "Why RED is an AssertionError".

**Primary recommendation:** One plan, two tasks, as D87-07. Extend the three tables and `_missing_key_plant`, run, record
11 RED by hand. Then add the 11 checks in the D87-04 order and show green.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Presence refusal of run-record keys | Read model (`demo5_read_model._records_shape_problem`) | -- | The shape check runs first (`:503-507`), before binding, run section, origins and rows. |
| Coded refusal surface | `ReadModelRefused(READ_RECORDS_UNREADABLE, detail)` (`:151-156`, `:507`) | -- | Existing code reused. No new code (out of scope). |
| Key 10 `cited_records` | Read model shape check | `demo5_labels._cited_ids` (`:278`, first raise) | The check must sit before origins, so not in labels. |

## Standard Stack

No new library, no new module, no new import. Pytest `>=8,<9` already pinned.

### Package Legitimacy Audit
No external package is installed in this phase. Not applicable.

## Verified source state (HEAD ae0141e705)

`_records_shape_problem` is at `src/hayes_verify/demo5_read_model.py:178-218` (the CONTEXT's `:178-215` is the check
block; the function ends at `:218`). Current order [VERIFIED: file read]:

| Line | Check | Detail returned |
|---|---|---|
| 185-188 | package is a dict with list-of-dict `controls` | `the package is not an object with a list of controls` |
| 189-190 | manifest has `_MANIFEST_KEYS` | `the run manifest is not an object ...` |
| 191-196 | terminal dict, str label, list-of-dict `control_accounting` | `the terminal record is not an object ...` |
| 197-202 | `manifest_sha256`, `package_sha256`, `terminal_state` | `the terminal record lacks <key>` |
| 203-204 | accounting row `control_id` (every row) | `an accounting row lacks control_id` |
| 205-206 | package control `control_id` (every control, `package is not None`) | `a package control lacks control_id` |
| 207-208 | events | `an event record is not an object` |
| 209-214 | fixture manifest | `the fixture manifest is not ...` |
| 215-217 | supplied entry provenance | `a supplied entry's provenance is not an object` |

Insertion points (D87-04): terminal group between `:202` and `:203`; accounting group between `:204` and `:205`;
package-control group between `:206` and `:207`; `fixture_statement` after the package-control group, still before
`:207`. Suggested form, matching `:203-206`:

```python
    if "reason_code" not in terminal:
        return "the terminal record lacks reason_code"
    ...
    if any("accounting_state" not in row for row in terminal["control_accounting"]):
        return "an accounting row lacks accounting_state"
    ...
    if package is not None and any("evaluator_output" not in c for c in package["controls"]):
        return "a package control lacks evaluator_output"
    ...
    if package is not None and "fixture_statement" not in package:
        return "the package lacks fixture_statement"
```

Keep every new line at most 100 columns (ruff `E501` is selected, `pyproject.toml:33`, `line-length = 100`). The package
control lines need a short loop variable (`c` or `control`) to fit. Add no import and no module-level constant.

### First-read sites of the 11 keys (re-verified, all match research § 3)

| # | Key | First uncoded read | Verified |
|---|---|---|---|
| 1 | terminal `reason_code` | `:522` (also `:537`) | yes |
| 2 | terminal `stopped_at` | `:523` (also `:536`) | yes |
| 3 | terminal `cause_code` | `:524` (also `:538`) | yes |
| 4 | terminal `known_limitations` | `:541` | yes |
| 5 | accounting `accounting_state` | `:526` (also `:430,445,453,468,566`) | yes |
| 6 | accounting `outcome` | `:303` (SEALED binding; also `:457`) | yes |
| 7 | accounting `unresolved_condition` | `:304`, short-circuited unless `:303` compares equal (also `:460`) | yes |
| 8 | accounting `reason_code` | `:442` (also `:465`) | yes |
| 9 | package control `evaluator_output` | `:301` (also `:356`, `:416`) | yes |
| 10 | package control `cited_records` | `demo5_labels.py:278` (`_cited_ids`); also `demo5_read_model.py:443` | yes |
| 11 | package `fixture_statement` | `:540`, only when the package is not None | yes |

Note for key 7: the `or` at `:303-304` short-circuits, so `plain` reaches the `KeyError` only because row 0's outcome
equals the package outcome. The every-row check (D87-01) removes that dependence.

### Measured RED probe (scratch script, not in the repo)

Probe at `C:\Users\OMack\AppData\Local\Temp\claude\s\501291747802\scratchpad\probe87.py`, run with
`./.venv/Scripts/python.exe -B`. It printed `hayes_verify.__file__` under this repository's `src`. Results on `plain`:

- 21 accounting rows, all `EVALUATED`; 21 package controls; the package is not None and carries `fixture_statement`.
  Row keys are exactly `accounting_state, control_id, outcome, reason_code, unresolved_condition`.
- All 11 plants (delete the key from `control_accounting[0]`, `controls[0]`, the terminal, or the package, digests
  rebound by `_rebound` for package changes) raise a bare `KeyError` on the unmodified source. The same 11 raise `KeyError`
  with `_records_shape_problem` swapped for a no-op. So each plant is reachable and the disarmed leg's `KeyError` assertion
  holds for all 11. [VERIFIED: probe output]
- `plain` has no NOT_EVALUATED row. The row checks are therefore exercised on EVALUATED rows only. The every-row form is
  what makes them state-independent. Do not add a NOT_EVALUATED plant; CONTEXT does not call for one.

## Test mechanics (tests/test_demo5_read_model.py at HEAD)

- Tables at `:1501-1519`: `MISSING_KEY_PLANTS` (5 names, `:1501-1507`), `MISSING_TERMINAL_KEYS` (3, maps plant to the
  terminal key to delete, `:1508-1512`), `EXPECTED_MISSING_KEY_DETAIL` (5, `:1513-1519`).
- `_missing_key_plant` (`:1523-1542`) has three branches (terminal key, accounting row 0 `control_id`, package control 0
  `control_id`). Each deep-copies, deletes, asserts `planted != original`, and returns `records._replace(...)` or
  `_rebound(records, package=...)`. `_rebound` (`:189-206`) re-serialises and rebinds `package_sha256` in the terminal.
  `_package` (`:209`) asserts the package is not None.
- `test_a_missing_run_record_key_refuses_with_a_code` (`:1553-1563`), parametrised over `MISSING_KEY_PLANTS`. It first
  asserts `_build(plain)["controls"]`. Then it asserts `type(raised) is ReadModelRefused`, `code == "READ_RECORDS_UNREADABLE"`,
  the `UNREADABLE_PREFIX` (`:1431`), that the detail is in `_source_strings()` (`:1434`), and that it equals
  `EXPECTED_MISSING_KEY_DETAIL[plant]`.
- `_raised_by` (`:1179`) uses `pytest.raises(Exception)` and returns the raised exception. So a `KeyError` is caught and
  returned, and the type assertion then fails.
- `test_the_missing_key_refusals_are_load_bearing` (`:1576-1590`) loops `MISSING_KEY_PLANTS`: setattr no-op shape check,
  assert `KeyError`, `monkeypatch.undo()`, assert coded refusal.
- `test_the_missing_key_details_are_load_bearing` (`:1597-1625`): control plant `terminal_no_manifest_sha256`; asserts
  `set(EXPECTED_MISSING_KEY_DETAIL) == set(MISSING_KEY_PLANTS)` and every detail in `_source_strings()`; the `merged`
  mutant returns the control's detail for any problem; it calls the parametrised test body for every plant and collects
  the ones that did not raise `AssertionError`; it asserts `survived == [control_plant]`.

### Why RED is an AssertionError (and not an escaping KeyError)

Before the fix, `_build(records)` raises `KeyError`. `_raised_by` captures it and `type(raised) is ReadModelRefused`
fails with `AssertionError` (`assert ... , (plant, repr(raised))`). The `KeyError` never leaves the test. This holds for
all 11 (probe). Therefore, with the three tables and builder extended and the source untouched:

- `test_a_missing_run_record_key_refuses_with_a_code[<each of the 11 new ids>]` fails with `AssertionError` (11 failures).
- `test_the_missing_key_refusals_are_load_bearing` fails: the disarmed `KeyError` assertion passes, then the restored
  `type(restored) is ReadModelRefused` fails with `AssertionError` on the first new plant.
- `test_the_missing_key_details_are_load_bearing` fails with `AssertionError`: its first line
  `all(detail in sources ...)` fails because the new details are not yet source constants.
- The 5 existing plants stay green.

Two traps the executor must avoid in Task 1: (a) the tables, builder and all new plant ids must be added in one commit so
that there is no `KeyError` or `KeyError`-from-lookup at collection (a plant id missing from `EXPECTED_MISSING_KEY_DETAIL`
would raise `KeyError` inside the test body; keep the three tables in lockstep); (b) the RED run must be scoped to
`tests/test_demo5_read_model.py` and must produce `AssertionError` lines, not `ImportError`. Per 85-02 SUMMARY, pytest's
short summary on this host carries no ` - AssertionError` suffix, so prove "by its own AssertionError" with
`grep -c "^E   AssertionError"` over the saved output and a forbidden-error grep (`KeyError` as a failure line,
`ImportError`, `ERROR collecting`), per plant, and record by hand.

### Suggested plant ids and the table shape

16 plants = 5 existing + 11 new. Suggested new ids (match the existing `terminal_no_*`, `accounting_row_no_*`,
`package_control_no_*` style):

| Plant id | Delete | Expected detail |
|---|---|---|
| `terminal_no_reason_code` | `terminal["reason_code"]` | `the terminal record lacks reason_code` |
| `terminal_no_stopped_at` | `terminal["stopped_at"]` | `the terminal record lacks stopped_at` |
| `terminal_no_cause_code` | `terminal["cause_code"]` | `the terminal record lacks cause_code` |
| `terminal_no_known_limitations` | `terminal["known_limitations"]` | `the terminal record lacks known_limitations` |
| `accounting_row_no_accounting_state` | `control_accounting[0]["accounting_state"]` | `an accounting row lacks accounting_state` |
| `accounting_row_no_outcome` | `control_accounting[0]["outcome"]` | `an accounting row lacks outcome` |
| `accounting_row_no_unresolved_condition` | `control_accounting[0]["unresolved_condition"]` | `an accounting row lacks unresolved_condition` |
| `accounting_row_no_reason_code` | `control_accounting[0]["reason_code"]` | `an accounting row lacks reason_code` |
| `package_control_no_evaluator_output` | `package["controls"][0]["evaluator_output"]` | `a package control lacks evaluator_output` |
| `package_control_no_cited_records` | `package["controls"][0]["cited_records"]` | `a package control lacks cited_records` |
| `package_no_fixture_statement` | `package["fixture_statement"]` | `the package lacks fixture_statement` |

The simplest builder: extend `MISSING_TERMINAL_KEYS` with the four terminal plants; add a second dict (for example
`MISSING_ROW_KEYS`) for the four accounting-row plants and a third for the two package-control plants; keep one branch
for `package_no_fixture_statement`. This is Claude's discretion (CONTEXT); the `_missing_key_plant` branches must still
`assert planted != original, plant` and use `_rebound(records, package=...)` for the three package-side plants. Control
plant for the details leg stays `terminal_no_manifest_sha256`.

The two `reason_code` details differ by their prefix (`the terminal record lacks reason_code` and
`an accounting row lacks reason_code`), so neither is a substring-only duplicate; each is a distinct string constant.
Uniqueness in `_source_strings()` is a set membership test, so the real requirement is only that each constant exists
exactly as written. A unique-constants guard is already implied by the details leg (the merged mutant makes any shared
detail fail for non-control plants).

## Pins and gates that the edit could move (grep of tests/)

Searched `demo5_read_model|_records_shape_problem` over `tests/` [VERIFIED: grep]. Hits outside the read-model test file:

| File | What it does with the read model | Moves under the edit? |
|---|---|---|
| `tests/test_demo5_purity.py:43,67,153,185,233` | `CLOSURE_PINS["demo5_read_model"]` pins tops, first_party and dynamic closure | No. Presence checks add no import and no dynamic call. Never edit the pins (`:105-106`: "a difference is a STOP"). |
| `tests/test_demo1a_profile_boundaries.py:601,1575` | `demo5_read_model.py` is a filename in `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` and in the outside-module list (`len(outside) == 67`, research § 0 item 5); `_assigns_an_outcome` looks for string constants equal to a member of `CONTROL_OUTCOMES` | No. No module is added. The new details are sentences, not outcome tokens. |
| `tests/test_demo5_real_render.py:37`, `test_demo5_real_render_driver.py:38` | import the module and render | The real-render sha256 pin is out of the verify set (D78-10). Real records carry all 11 keys, so bytes cannot change; the end suite (Phase 91) confirms. |
| `tests/test_demo5_report_hygiene.py:46,337` | imports `label_text_problems` from `test_demo5_read_model` | The new test code must keep `label_text_problems` defined in that module (`__module__ == "test_demo5_read_model"` is asserted at `:337`). Do not move or rename it. |
| `tests/suite_shards.json:343`, `tests/suite_estimates.json:36` | shard assignment and runtime estimate for the file | No new file, so no shard change. The estimate may drift by a few tenths of a second; not a gate. |

- **Byte pin / sha256 on the read-model source:** none found. Grep found no `sha256` pin of `demo5_read_model.py` itself
  in the files above. The only byte pin is the real-render output pin (out of set).
- **Branch or literal counting of `_records_shape_problem`:** none found. No test counts its branches, its literals, or an
  exhaustive detail list. The only detail checks are the per-plant `EXPECTED_*` tables (`:1513`, and
  `UNREADABLE_PLANTS` for the older GI-02 set). Adding 11 constants does not move any figure.
- **Line-length gate:** `ruff` `E501` at 100. The memory note says "ruff clean is not the lint contract", the line-length
  regression gate pins carve-outs. The edited files are already in the verify discipline; run
  `tests/test_lint_line_length_regression.py` once at the phase gate (it is seconds-scale in 85-02 form) if the planner
  wants it. Not in D87-08; offered as an optional addition, not a requirement.
- **Consumption-record sweeps:** the rules are enforced over test code by AST (`tests/test_demo1b_consumption_record.py`
  around `:709-781,925,960`). Rule (u): `monkeypatch` may be bound only as a function parameter (the constant
  `_REBIND_BANNED_EXCEPT_AS_PARAMETER = {"monkeypatch"}`, `:925`). So the two existing legs keep
  `monkeypatch: pytest.MonkeyPatch` as a parameter and no new plant helper may rebind, alias, or pass `monkeypatch` on.
  Plant builders take no `monkeypatch`. Rule (l) (a reader's name rebinding) is satisfied by not reassigning
  `read_model._records_shape_problem` except through `monkeypatch.setattr(read_model, "_records_shape_problem", ...)`.
  Reuse the existing legs' form verbatim.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| Plant digest rebinding | a new hash helper | `_rebound(records, package=...)` (`:189`) | It rebinds `package_sha256` in the terminal; a stale digest would give `READ_RECORDS_NOT_BOUND` instead of the planted failure. |
| Reading the key sets of the writers | `from hayes_verify.run_service_terminal import ROW_FIELDS` | literal key names | `CLOSURE_PINS` forbids the new import. |
| A type check on a residue key | `isinstance` checks | none (D87-02) | Out of scope; carried (D87-06). |
| An on-disk plant | files written under `tmp_path` | in-memory `records._replace(...)` | D85-10; classifier denies on-disk disarm legs (memory). |

## Common Pitfalls

### Pitfall 1: A plant that fails for the wrong reason
**What goes wrong:** deleting a package key without `_rebound` makes `_check_binding` raise `READ_RECORDS_NOT_BOUND`
(a coded refusal, so the test would be green before the fix for the wrong reason, or red with a different detail).
**How to avoid:** every package-side plant (`evaluator_output`, `cited_records`, `fixture_statement`) goes through
`_rebound`. Assert `planted != original`.
**Warning signs:** a plant passes in Task 1 (no RED).

### Pitfall 2: Detail present only in the test
**What goes wrong:** a detail constant mistyped between source and `EXPECTED_MISSING_KEY_DETAIL`.
**How to avoid:** the test asserts `message[len(UNREADABLE_PREFIX):] in _source_strings()` and equality to the table.

### Pitfall 3: Precedence shift
**What goes wrong:** an every-row check placed before an earlier existing check changes which refusal wins for already
malformed inputs (for example the `control_id` plants).
**How to avoid:** follow D87-04 exactly: terminal group after `:202`, accounting group after `:204`, package group after
`:206`. The existing 5 plants stay green because each deletes only its own key.

### Pitfall 4: In-repo basetemp leftovers
**What goes wrong:** `pyproject.toml:28` sets `addopts = "--basetemp=.pytest-temp"`, so pytest writes an in-repo
`.pytest-temp`. Two pytest processes in one tree delete each other's directories, and a dangling junction fails the
whole-repo walkers (memory notes).
**How to avoid:** one pytest at a time, never pass `--basetemp`, check no pytest runs first
(`ps -W | grep -i venv | grep -ic "pytho[n]"` prints `0`). `.pytest-temp` already exists in this tree (ignored).

### Pitfall 5: Executor reaches for forbidden git undo
**What goes wrong:** to restore the RED state an executor uses `git checkout --` or `git stash` (T-1-11).
**How to avoid:** name the hand-revert path: Task 1 is its own commit, so the RED state is `HEAD` of Task 1; do not
revert source by git verbs. The source is not touched until Task 2.

### Pitfall 6: Writing a scratch file under `.planning/*.py` or in the repo
Use the session scratchpad for RED evidence files. Compare `git status --porcelain | wc -l` before and after each task
(baseline at this research: 266).

## Residue beyond the 11 (RCKEY-02), re-verified at HEAD

This is the list the SUMMARY "Carried" section must name, with current file:line. All still match research § 3
[VERIFIED: read of the cited lines]:

| Item | Current sites |
|---|---|
| `evaluator_output["control_result"]` | `demo5_read_model.py:344`, `:356` |
| `evaluator_output["unresolved_condition"]` | `:304`, `:437` |
| `evaluator_output["mismatch_detail"]` | `:438` |
| `evaluator_output["input_problem"]` | `:426` |
| `evaluator_output["applicability_source"]` | `:427` |
| non-last event `entered_state` | `:539` (only the last event uses `.get`, `:285`) |
| cited entry `evidence_record_id` | `demo5_labels.py:278` |
| `demo5_report.run_inputs` indexing a missing manifest or terminal | `demo5_report.py:609-610` |
| (D87-06 addition) a present but wrong-typed residue key | any of the 11 keys, escapes uncoded |

Line numbers for the first six rows were checked by grep over the source; `demo5_report.py:609-610` and
`demo5_labels.py:278` follow research § 3 and were not re-read beyond `:278`, which was read. The VERIFICATION step
compares the SUMMARY list to this table one-to-one, with the D87-06 row disclosed as an addition (D87-05/06).

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|---|---|---|---|---|
| `./.venv/Scripts/python.exe` | every command | yes | resolves `hayes_verify` under this repo's `src` (probe printed it) | none needed |
| pytest | tests | yes | `>=8,<9` pinned; `77 passed in 7.47s` for the two baseline files | none needed |
| `ps` (Git Bash) | one-pytest-at-a-time check | yes | prints `0` now | none needed |

No external service, network or credential. Nothing missing.

## Validation Architecture

`workflow.nyquist_validation` is absent from `.planning/config.json` per the 85-RESEARCH precedent, so this section is
included.

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest `>=8,<9` |
| Config file | `pyproject.toml` (`addopts = "--basetemp=.pytest-temp"`; do not pass `--basetemp`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo5_read_model.py` |
| Full suite command | none in this phase (Q7: one end suite, Phase 91; never run it here) |

Baseline measured at HEAD: `tests/test_demo5_read_model.py` plus `tests/test_demo5_purity.py` give `77 passed in 7.47s`,
exit 0. After the phase the read-model file gains 11 parametrised cases of
`test_a_missing_run_record_key_refuses_with_a_code` (the two legs keep their names and iterate over 16 plants).

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| RCKEY-01 | each of the 11 missing keys refuses `READ_RECORDS_UNREADABLE` with its fixed detail, detail is a source constant | unit (parametrised) | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code` | yes (11 new ids in Wave 0 = Task 1) |
| RCKEY-01 | with the shape check disarmed all 16 plants raise `KeyError`, restored all refuse | load-bearing leg | `... tests/test_demo5_read_model.py::test_the_missing_key_refusals_are_load_bearing` | yes (extended by Task 1) |
| RCKEY-01 | merged-detail mutant survives only on the control plant over all 16 | load-bearing leg | `... tests/test_demo5_read_model.py::test_the_missing_key_details_are_load_bearing` | yes (extended by Task 1) |
| RCKEY-01 | demo5 closure unchanged | structural | `... tests/test_demo5_purity.py` | yes |
| RCKEY-01 | profile boundaries / module count unchanged | structural | `... tests/test_demo1a_profile_boundaries.py` | yes |
| RCKEY-01 | report tests still green on real records carrying all 11 keys | regression | `... tests/test_demo5_report.py tests/test_demo5_report_hygiene.py tests/test_demo5_report_trace.py` | yes |
| RCKEY-01 | no test writes the real consumption records | sweep | `... tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` and `... tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` | yes |
| RCKEY-02 | residue listed by name, one-to-one against research § 3 plus the D87-06 addition | written record | read the plan SUMMARY "Carried" section against `.planning/research/v8.0/RESEARCH.md:216-221` (code inspection; no test, D87-05) | n/a (SUMMARY, Task 2) |

RED evidence (Task 1, recorded by hand under the scratchpad, one file or one block per plant): the command above run on
the Task 1 commit with the source untouched. Per plant the record must show: node id, the `E   AssertionError` line, and
no `KeyError`/`ImportError`/`ERROR collecting` failure line. Expected: 11 failures of the parametrised test, plus the two
legs failing by `AssertionError`; the 5 pre-existing plants pass.

### Sampling Rate
- **Per task commit:** `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo5_read_model.py tests/test_demo5_purity.py` (about 8 s). Task 1 expects the RED set; Task 2 expects green.
- **Per plan (after the last commit):** the D87-08 set: read model, purity, `test_demo1a_profile_boundaries.py`,
  `tests/test_demo5_report*.py`, and the two sweep node ids; plus `./.venv/Scripts/python.exe -m ruff check` of the two
  edited files only (never repo-wide, never `--fix`).
- **Phase gate:** the D87-08 set green, the removed-assert count `git diff -U0 <BASE> HEAD -- tests/test_demo5_read_model.py | grep -cE '^-\s*assert'` prints `0`, `git status --porcelain | wc -l` equal to the recorded N0, and
  `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printing a path under this repository's `src`.
  `test_the_real_render_matches_the_pinned_sha256` stays out. No full suite.

### Wave 0 Gaps
- [ ] The 11 plants and their table entries (Task 1 creates them; this is the RED task).
- [ ] RED evidence under the scratchpad, per plant (hand-recorded; the TDD gate cannot parse pytest).
- [ ] No framework install and no new fixture needed: `plain` already provides 21 rows, 21 controls and a package.

## Security Domain

`security_enforcement` is not set to false, so this applies. The phase is an input-validation hardening of an internal
read model.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | -- |
| V3 Session Management | no | -- |
| V4 Access Control | no (no real store, record or target touched) | the two consumption sweeps in the verify set |
| V5 Input Validation | yes | fixed-detail coded refusal in `_records_shape_problem` |
| V6 Cryptography | no | -- |
| V7 Error Handling / Logging | yes | details are literals with no value or path |

### Known Threat Patterns
| Pattern | STRIDE | Standard Mitigation (named executable check) |
|---------|--------|----------------------------------------------|
| A missing key escapes as an uncoded `KeyError` | Denial of service / repudiation of the refusal contract | `test_a_missing_run_record_key_refuses_with_a_code` over 11 new ids; `test_the_missing_key_refusals_are_load_bearing` proves the check is the only barrier (disarm gives `KeyError`) |
| A refusal detail embeds a value or path | Information disclosure | `assert message[len(UNREADABLE_PREFIX):] in _source_strings()` inside the parametrised test (literal constants only) |
| Two checks merged so a plant passes with the wrong detail | Tampering | `test_the_missing_key_details_are_load_bearing` (`survived == [control_plant]` over 16) |
| A fix weakens an existing assertion | Tampering | `git diff -U0 <BASE> HEAD -- tests/test_demo5_read_model.py \| grep -cE '^-\s*assert'` prints `0` |
| The edit changes the demo5 import closure | Tampering | `tests/test_demo5_purity.py` (`CLOSURE_PINS`, unchanged) |
| A test touches the real consumption record or store | Elevation of privilege | `test_no_test_writes_the_real_consumption_record` and `test_no_v67_record` sweep `test_no_test_writes_the_real_v67_record` |
| Bare `python` analyses the sibling worktree (T-1-28) | Spoofing | phase-gate `print(hayes_verify.__file__)` under this repo's `src`; `scripts/claude_hooks/guard.py` denial |
| Protected worktree disturbed (T-1-11) | Tampering | `git status --porcelain \| wc -l` equal to the recorded N0 per task; no `git clean/reset/stash/checkout --`; lint only edited files |

The residue beyond the 11 is an accepted risk (Disposition `accept`, rationale: Q4 admits only the 11; carried by name,
D87-05).

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | `demo5_report.py:609-610` still holds the `run_inputs` indexing | Residue table | The SUMMARY would cite a wrong line; low impact. The planner/executor should re-read it when writing "Carried". |
| A2 | `tests/test_lint_line_length_regression.py` is cheap and relevant | Pins | Optional addition only; skip it if D87-08 is to be followed literally. |

All other claims were read at HEAD or measured by the probe.

## Open Questions

None blocking. One choice for the planner: whether to add `test_lint_line_length_regression.py` to the phase gate
(optional, A2). CONTEXT D87-08 lists the verify set as ruled; adding a test is an agent pick, not a ruling.

## Sources

### Primary (HIGH confidence)
- `src/hayes_verify/demo5_read_model.py` (read `:140-270`, `:286-310`, `:498-547`, greps of the 11 read sites)
- `src/hayes_verify/demo5_labels.py:277-283`
- `src/hayes_verify/run_service_terminal.py:189-190,296-330`; `src/hayes_verify/demo3_fixture_run.py:460-480`
- `tests/test_demo5_read_model.py` (`:1-135`, `:172-215`, `:1179`, `:1420-1635`)
- `tests/test_demo5_purity.py:100-160`; `tests/test_demo1a_profile_boundaries.py:584-606`
- `tests/test_demo1b_consumption_record.py` (rule (u) text at `:925-960`); `pyproject.toml:25-33`
- `.planning/research/v8.0/RESEARCH.md` § 0, § 3, § 8; `.planning/phases/85-suite-precheck-code-fixes/85-02-SUMMARY.md`;
  `85-RESEARCH.md:770-844` (Validation and Security form)
- Measured: baseline pytest run (77 passed, 7.47 s, exit 0) and the scratch probe, both under `./.venv/Scripts/python.exe`

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, nothing new.
- Architecture: HIGH, one function plus one test file.
- Pitfalls: HIGH for 1-3 (measured or read), MEDIUM for 4-6 (from project memory, not re-measured).

**Research date:** 2026-12-16. **Valid until:** the next commit that touches `demo5_read_model.py` or
`tests/test_demo5_read_model.py`; re-read the line numbers then.
