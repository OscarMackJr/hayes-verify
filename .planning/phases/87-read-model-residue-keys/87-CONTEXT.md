# Phase 87: Read-Model Residue Keys - Context

**Gathered:** 2026-12-16
**Status:** Ready for planning

<domain>
## Phase Boundary

Add 11 presence checks to `_records_shape_problem` in `src/hayes_verify/demo5_read_model.py`, one for each read-model
residue key that v7.2 C6 carried. When a key is missing, the record is refused with `READ_RECORDS_UNREADABLE` and a
fixed literal detail, not an uncoded `KeyError`. The 11 keys are:
- terminal `reason_code`, `stopped_at`, `cause_code` and `known_limitations`;
- accounting `accounting_state`, `outcome`, `unresolved_condition` and `reason_code`;
- package-control `evaluator_output` and `cited_records`;
- package `fixture_statement`.

Each key gets an in-memory plant on the `plain` fixture that is shown RED by `AssertionError` before the fix. The two
load-bearing legs cover all of them. The demo5 closure pins stay unchanged. The residue beyond the 11 is listed by name
and carried, not fixed (RCKEY-01, RCKEY-02; ruling Q4).

Out of scope: any console code (Phases 88-91), any new refusal code, any type check, and any fix to the residue
beyond the 11.

</domain>

<decisions>
## Implementation Decisions

These are developer selections from this discussion. Every one was the Recommended option.

### Row-key strictness
- **D87-01:** The six row-level keys are required on **every row**:
  - accounting `accounting_state`, `outcome`, `unresolved_condition` and `reason_code`;
  - package-control `evaluator_output` and `cited_records`.

  Each uses the form `any("<key>" not in row for row in ...)`, the same as the existing `control_id` checks. Both
  writers always emit these keys on every row (`run_service_terminal.py:191,300-326`;
  `demo3_fixture_run.py:465-475`), so no record a writer produces is newly refused. A check is **not** limited to the
  rows or states where the key is read.
- **D87-02:** The checks test **presence only**. A present but wrong-typed value is out of scope; it is carried under
  D87-06.

### Detail wording and order
- **D87-03:** The details follow the existing Phase 85 form. Each is a literal string with no value and no path
  (D85-08):
  - `the terminal record lacks reason_code`, `... lacks stopped_at`, `... lacks cause_code`,
    `... lacks known_limitations`
  - `an accounting row lacks accounting_state`, `... lacks outcome`, `... lacks unresolved_condition`,
    `... lacks reason_code`
  - `a package control lacks evaluator_output`, `a package control lacks cited_records`
  - `the package lacks fixture_statement`

  Each detail must be unique among the source's string constants (the test checks `_source_strings()`). The two
  `reason_code` details differ by their prefix.
- **D87-04:** The checks are **grouped by record**:
  - the terminal keys go after the `terminal_state` check;
  - the accounting keys go after the accounting-row `control_id` check;
  - the package-control keys go after the package-control `control_id` check;
  - `fixture_statement` goes with the package-side checks.

  Within each group the keys follow the RCKEY-01 list order. Every package-side check is guarded by
  `package is not None`. The precedence stays terminal, then accounting, then package, as it is today.

### RCKEY-02 carry record
- **D87-05:** The residue beyond the 11 is listed by name, with file:line, in the plan SUMMARY under "Carried". The
  phase VERIFICATION checks that list one-to-one against `.planning/research/v8.0/RESEARCH.md` § 3. There is no
  separate carry file and no test that pins the residue. The § 3 list is:
  - the `evaluator_output` sub-keys `control_result`, `unresolved_condition`, `mismatch_detail`, `input_problem` and
    `applicability_source`;
  - a non-last event's `entered_state`;
  - a cited entry's `evidence_record_id` (`demo5_labels.py:278`);
  - `demo5_report.run_inputs` indexing a missing manifest or terminal (`demo5_report.py:609-610`).
- **D87-06:** The carried list also names one class that § 3 does not: a residue key that is **present but
  wrong-typed** still escapes uncoded (from D87-02). The VERIFICATION treats it as a disclosed addition to § 3, not a
  mismatch.

### Plan split and verify set
- **D87-07:** **One plan, with the RED task first**, as 85-02 did:
  - Task 1 extends `MISSING_KEY_PLANTS`, `EXPECTED_MISSING_KEY_DETAIL` (and `MISSING_TERMINAL_KEYS` or an equivalent
    table) and `_missing_key_plant` with the 11 plants. It runs them, records each of the 11 failing by its own
    `AssertionError`, and commits.
  - Task 2 adds the 11 checks and shows all of them green.

  RED-before-fix is a hard acceptance criterion with a check per plant. ImportError, a collection error, or an uncoded
  `KeyError` escaping the test do not count as RED. Record the RED evidence by hand, because the TDD gate cannot parse
  pytest.
- **D87-08:** The verify set is research's set as is:
  - `tests/test_demo5_read_model.py`
  - `tests/test_demo5_purity.py`
  - `tests/test_demo1a_profile_boundaries.py`
  - `tests/test_demo5_report*.py`
  - the two consumption-record sweeps over test code:
    `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` and
    `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`

  `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` stays out (D78-10), and the end
  suite (Phase 91) confirms it.

### Claude's Discretion
- The exact structure of the plant builder (one table keyed by record kind, or branches) is open, provided every plant
  is built in memory, asserts `planted != original`, and rebinds digests where a package changes (`_rebound`).
- The leg extension is open, provided `test_the_missing_key_refusals_are_load_bearing` asserts `KeyError` for all 16
  plants when the shape check is disarmed, and `test_the_missing_key_details_are_load_bearing` keeps exactly one
  survivor (its control plant) over all 16.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Scope and rulings
- `.planning/v8.0-MILESTONE-START-RULINGS.md` — Q4 (only the 11 keys, and first), Q7 (one end suite) and Q8
  (unattended; agent picks are recorded as picks)
- `.planning/REQUIREMENTS.md` — RCKEY-01 and RCKEY-02, with their enforcement text
- `.planning/ROADMAP.md` § Phase 87 — the three success criteria
- `.planning/v7.2-CLOSE-RULINGS.md:112-135` — C6 (the 11 keys carried) and C7 (`error <stage>: <ExcType>`, for later
  phases)

### Research and pattern
- `.planning/research/v8.0/RESEARCH.md` § 3 — the key table, first-read sites, the AUD71-6 pattern, the residue list
  and the verify set; § 8 has the phase-87 sketch
- `.planning/phases/85-suite-precheck-code-fixes/85-02-SUMMARY.md` — the AUD71-6 precedent (e50e3cd215): RED
  evidence, D85-08 details and D85-10 in-memory plants
- `CLAUDE.md` — threat-model rule (every `mitigate` row names its test), interpreter binding, protected worktree

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `_records_shape_problem` (`src/hayes_verify/demo5_read_model.py:178-215`): the existing presence-check block, to
  extend in place.
- In `tests/test_demo5_read_model.py`:
  - the tables `MISSING_KEY_PLANTS`, `MISSING_TERMINAL_KEYS` and `EXPECTED_MISSING_KEY_DETAIL` (`:1501-1519`);
  - `_missing_key_plant` (`:1523-1541`);
  - `test_a_missing_run_record_key_refuses_with_a_code` (`:1553-1563`);
  - the load-bearing legs (`:1576-1625`);
  - the helpers `_source_strings` (`:1434`), `_rebound`, `_package` and the `plain` fixture.

### Established Patterns
- No import and no constant may be added to the read model. `tests/test_demo5_purity.py` `CLOSURE_PINS` (`:107-244`)
  pins its closure, so `run_service_terminal` cannot be imported for its key sets.
- `monkeypatch` may appear only as a test parameter (consumption-sweep rule (u)).
- Lint only the edited files, using `./.venv/Scripts/python.exe` only.

### Integration Points
- Key 10 (`cited_records`) is first read in `demo5_labels._cited_ids`, through `evidence_origins` (stage 4, only when
  SEALED). The check belongs in the read-model shape check, which runs first, not in labels.
- Key 7 (`unresolved_condition`) on `plain` reaches `KeyError` only because `plain`'s outcomes agree with the package.
  An every-row check makes the refusal independent of that.
- Key 11 is read only when the package is not None (`:540`).
- The Phase 90 coded-refusal views will display these details. That is why D87-03 keeps one style.

</code_context>

<specifics>
## Specific Ideas

- Under Q8, the choices the developer did not discuss are recorded as agent picks, never as rulings.

</specifics>

<deferred>
## Deferred Ideas

- Type checks on the residue keys (a wrong-typed value escapes uncoded). Not admitted by Q4; carried by name (D87-06).
- The residue beyond the 11 (research § 3). Carried by name (D87-05), not fixed.

</deferred>

---

*Phase: 87-read-model-residue-keys*
*Context gathered: 2026-12-16*
