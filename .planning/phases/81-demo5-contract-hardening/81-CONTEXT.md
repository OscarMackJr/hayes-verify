# Phase 81: demo5 Contract Hardening - Context

**Gathered:** 2026-12-09
**Status:** Ready for planning

<domain>
## Phase Boundary

The demo5 read model, labels, report, results schema and citations refuse malformed or unbound input with a code.
Every FIX row routed to Phase 81 is closed with the test that REQUIREMENTS names for it. The real render's pinned
bytes (sha256 `6f4cffb1…`, 68269 bytes) do not change.

The row set is fixed. The Phase 80 sitting accepted all 32 ACCEPT rows and declined none (C80-S 1f7073b217). No row
joined or left CLD5, so the scope is exactly CLD5-01..04 and CLGOV-01 as written in `.planning/REQUIREMENTS.md`:

- IN-01
- IN-02 with GI-01
- IN-03
- IN-04
- IN-05 with GI-06
- IN-07 (the `$id` part only)
- GI-02
- GI-05
- GI-07(b)
- CR77-WR-04
- CR77-IN-01
- CR77-IN-02
- CR77-IN-03
- CR77-IN-06

The accepted rows stay out, including IN-06, GI-04, CR77-IN-04/05/07, OA-7609, OA-I2 and the rest of IN-07. They
are not reopened here.

</domain>

<decisions>
## Implementation Decisions

### Refusal codes
- **D81-01:** Add as few new codes as possible. There is one new code, `READ_RECORDS_UNREADABLE`, in
  `demo5_read_model.py`. It covers:
  - the IN-02/GI-01 parse and shape failures;
  - the GI-02 condition-code refusals: a null or non-str element, a pattern mismatch, or a repeat, all refused before
    any lookup.
- **D81-02:** Every other new refusal reuses a code that already means the same thing:

  | Row | Code |
  |---|---|
  | IN-04: a retained set given for a non-SEALED run | `READ_RECORDS_NOT_BOUND` |
  | IN-01: a retained index for another materialised manifest | `ORIGIN_RETAINED_NOT_BOUND` |
  | GI-05: a non-fetched cited digest that differs from the base record's digest | `ORIGIN_RECORD_UNKNOWN` |

- **D81-03:** CR77-IN-03 works like this. `render_report` catches `CitationRefused` and re-raises `ReportRefused`,
  which carries the `CitationRefused`'s own `.code`. The detail never holds a path or a value, which is the existing
  `ReportRefused` contract. No new code is added.
- **D81-04:** If a plan finds that a reused code would be ambiguous to a caller or a test, it STOPs and asks. It
  does not mint a code silently.

### Real-data trip policy (trap 7)
- **D81-05:** The executor STOPs and the developer rules if any fix would:
  - refuse the real run;
  - make the real render report a hygiene hit;
  - move the `6f4cffb1` pin.

  This applies most likely to GI-05, IN-01 and the CR77-IN-06 detector. The agent narrows a fix only after a ruling
  says it may. The pin never moves without a ruling. Neither of these is an agent pick.
- **D81-06:** The pin test is
  `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256`. It runs:
  - in the last plan's verify set, as R80-40 ruled;
  - once more, at the end of the labels plan (81-02), as an early probe, so that a GI-05/IN-01 trip surfaces in the
    plan that caused it.

  The probe adds to R80-40 and does not change it. It is the D78-10 exclusion that is overridden, and only for that
  one test in those two places.

### IN-03 override form
- **D81-07:** `build_results`'s `table` and `schema` keyword overrides become private, `_table` and `_schema`. The
  one caller is `tests/test_demo5_read_model.py:520` (`schema=tightened`), and it is updated. The test
  `test_the_overrides_are_private_or_checked` asserts that the public signature has no `table` or `schema`
  parameter. There is no `$id` check on a supplied schema.

### Plan split and order
- **D81-08:** There are three plans, run sequentially:
  - **81-01: read model (CLD5-01).** IN-02/GI-01, GI-02, IN-03, IN-04, and the GI-07(b) docstring note.
  - **81-02: labels (CLD5-02).** IN-01, IN-05/GI-06 and GI-05. It also creates the public `content_digest(record)`
    in `demo5_labels.py` that CR77-IN-02 needs, and runs the early pin probe (D81-06).
  - **81-03: report, schema and citations (CLD5-03).**
    - IN-07 `$id`
    - CR77-WR-04
    - CR77-IN-01
    - CR77-IN-02: `demo5_report` switches to `labels.content_digest`, and `test_one_content_digest_formula` is added
      here.
    - CR77-IN-03
    - CR77-IN-06
    - The pin test runs in this plan's final verify set.
- **D81-09:** Every plan's verify set includes:
  - `tests/test_demo5_purity.py`, with `CLOSURE_PINS` unchanged;
  - `tests/test_lint_line_length_regression.py` (CLD5-04).

  The CLGOV-01 gates go in the verify set of every plan that adds a module or a test file. Under D81-10 no plan adds
  either. Each plan's threat model must still name these gates as the CLGOV-01 enforcement:
  - `test_run_service_pins.py`
  - `test_run_service_crash_matrix.py`
  - `test_ems_v2_output_regen.py`
  - `test_demo0_component_discovery.py`
  - `test_suite_shard_partition.py`

### Test files
- **D81-10:** No new test files are added. Every named test goes in the file that REQUIREMENTS names:
  - `tests/test_demo5_read_model.py`
  - `tests/test_demo5_labels.py`
  - `tests/test_demo5_report.py`
  - `tests/test_demo5_citations.py`
  - `tests/test_demo5_results_schema.py`
  - `tests/test_demo5_report_hygiene.py`

  As a result, `tests/suite_shards.json` and `tests/suite_estimates.json` are not edited.

### Carried forward (not re-asked)
- **R80-40:** the pin runs in Phase 81's last verify set.
- **R77-E1:** the claim pattern stays as text. demo5 src has no `re.compile` of it and gains no first-party import.
- **Disarm legs are in memory, never on disk.** This covers CR77-WR-04 (`MonkeyPatch.context`) and IN-01. See the
  memory notes on the classifier denying on-disk disarm legs and on `test_<rule>_is_load_bearing`.
- **The guard's rules apply:**
  - `./.venv/Scripts/python.exe` only;
  - one pytest at a time;
  - no banned git verbs;
  - lint only the files a task edits;
  - CLAUDE.md and `.gitignore` are not touched (CLGOV-01).
- **Threat-model rule (CLAUDE.md).** Every `mitigate` row names its enforcing test. Each ACCEPT in this phase must
  cite a developer ruling (v7.1 Q6/Q8).

### Claude's Discretion
- The exact wording of the docstring tests marked *(proposed)* in REQUIREMENTS:
  - `test_build_results_documents_the_shadowed_not_bound_code`
  - `test_the_report_docstring_does_not_miscount_derivations`
  - `test_the_results_schema_id_names_its_file`
- The form of `test_one_content_digest_formula`: the identity of the function object, or an AST count of
  `hashlib.sha256(` in demo5 src.
- The CR77-IN-06 pattern itself: one segment, ended by a word boundary or by the end of the text. It is still bound
  by D81-05.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Scope and rulings
- `.planning/ROADMAP.md` § Phase 81: the goal and SC1-SC4.
- `.planning/REQUIREMENTS.md` § CLD5 and § CLGOV: the named tests per row, and the CLGOV-01 gate list.
- `.planning/research/v7.1/RESEARCH.md` rows IN-01..IN-07, GI-01..GI-07 and CR77-*: file:line evidence, the fix
  shape, and the trap-7 notes. See also the traps list (traps 1-7, 11, 12).
- `.planning/phases/80-disposition-sitting-record-only-retirement/80-SITTING-RULINGS.md`: every row accepted, and
  R80-40 (pin placement).
- `.planning/v7.1-MILESTONE-START-RULINGS.md`: Q6 (done means fixed with a named test, or accepted by ruling) and Q8
  (unattended, stop at gates).
- `CLAUDE.md`: threat-model rule, environment invariants, scope.

### Source review records
- `.planning/phases/76-results-contract-schema-read-model-labels/76-REVIEW.md`: IN-01..IN-07.
- `.planning/phases/76-results-contract-schema-read-model-labels/76-REVIEW-GAPS.md`: GI-01..GI-07.
- `.planning/phases/77-markdown-report-citations-limitations-redaction-determinism/77-REVIEW.md`: CR77-*.

### Code
- `src/hayes_verify/demo5_read_model.py`: `build_results` at :354, the codes at :121, `_check_binding`, and the
  `_require_control_result` and `_resolve_condition_codes` helpers.
- `src/hayes_verify/demo5_labels.py`:
  - `_CONTROL_ID_PATTERN` at :134;
  - `_cited_kind`, `_replaced_by_retained_set` and `_retained_origins`;
  - the `ORIGIN_*` codes at :126-132.
- `src/hayes_verify/demo5_report.py`: `ReportRefused` at :162, `_retained_digest_matches`, `render_report`.
- `src/hayes_verify/demo5_citations.py`: `CitationRefused` at :88, which carries `.code`.
- `src/hayes_verify/run_service_retained.py` :115, :399, :488 and :725: the index's `materialised_manifest_sha256`.
  Read only; no `run_service_*` edit (CLGOV-01).
- `docs/demo5/RESULTS.schema.json`: `$id` at :3.
- `tests/test_demo5_purity.py`: `CLOSURE_PINS` at :107.
- `tests/demo5_report_support.py`: the posix-root detector at :214, which `scripts/demo5_real_render.py` imports.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `CitationRefused.code` and `ReportRefused(code, detail)` share one shape, so D81-03 is a plain re-raise.
- `ORIGIN_RETAINED_NOT_BOUND` and `ORIGIN_RECORD_UNKNOWN` already exist in `demo5_labels.py`. `READ_RECORDS_NOT_BOUND`
  already exists in `demo5_read_model.py`.
- `demo5_report` already imports `demo5_labels`. A public `labels.content_digest` therefore leaves the closure pins
  unchanged, and `tests/test_demo5_purity.py` confirms it.

### Established Patterns
- Refusals carry a code. The detail never holds a path or a value.
- Load-bearing legs work by disarming the rule in memory and asserting that the test goes red, then restoring it.
- The schema `$id` does not appear in the report. The IN-07 rename should not touch the render bytes.

### Integration Points
- `build_results` is called by the report and by `scripts/demo5_real_render.py`. The IN-03 rename changes only the
  test caller at :520.
- The real store is read only by `tests/test_demo5_real_render.py`, which runs only where D81-06 says.

</code_context>

<specifics>
## Specific Ideas

- GI-05 and IN-01 are the rows most likely to trip on the real data: 14 synthetic records plus 4 placeholder records
  must still pass. 81-02's early probe exists for exactly this.
- The CR77-IN-06 detector change must leave the fixture renders, and the real render, at 0 hits.

</specifics>

<deferred>
## Deferred Ideas

None raised. The driver rows (CR78-*) and the run-service rows belong to Phase 82 (CLDRV/CLRS), as routed.

</deferred>

---

*Phase: 81-demo5-contract-hardening*
*Context gathered: 2026-12-09*
