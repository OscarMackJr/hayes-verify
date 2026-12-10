# Phase 81: demo5 Contract Hardening - Research

**Researched:** 2026-12-09
**Domain:** In-repo Python hardening of the demo5 read model, labels, report, citations and results schema (no external libraries, no new packages)
**Confidence:** HIGH for code sites and existing-test collisions (all read at HEAD); MEDIUM for the real-data behaviour of GI-05 and IN-01 (not run; the pin probe is the enforcement)

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
- **D81-01:** Add as few new codes as possible. There is one new code, `READ_RECORDS_UNREADABLE`, in `demo5_read_model.py`. It covers the IN-02/GI-01 parse and shape failures, and the GI-02 condition-code refusals: a null or non-str element, a pattern mismatch, or a repeat, all refused before any lookup.
- **D81-02:** Every other new refusal reuses a code that already means the same thing: IN-04 (a retained set given for a non-SEALED run) -> `READ_RECORDS_NOT_BOUND`; IN-01 (a retained index for another materialised manifest) -> `ORIGIN_RETAINED_NOT_BOUND`; GI-05 (a non-fetched cited digest that differs from the base record's digest) -> `ORIGIN_RECORD_UNKNOWN`.
- **D81-03:** CR77-IN-03: `render_report` catches `CitationRefused` and re-raises `ReportRefused`, which carries the `CitationRefused`'s own `.code`. The detail never holds a path or a value. No new code.
- **D81-04:** If a plan finds that a reused code would be ambiguous to a caller or a test, it STOPs and asks. It does not mint a code silently.
- **D81-05:** The executor STOPs and the developer rules if any fix would refuse the real run, make the real render report a hygiene hit, or move the `6f4cffb1` pin. Most likely GI-05, IN-01 and the CR77-IN-06 detector. The agent narrows a fix only after a ruling says it may. The pin never moves without a ruling. Neither is an agent pick.
- **D81-06:** The pin test is `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256`. It runs in the last plan's verify set (R80-40) and once more at the end of 81-02 as an early probe. The probe adds to R80-40; the D78-10 exclusion is overridden only for that one test in those two places.
- **D81-07:** `build_results`'s `table` and `schema` keyword overrides become private, `_table` and `_schema`. The one caller is `tests/test_demo5_read_model.py:520` (`schema=tightened`), updated. `test_the_overrides_are_private_or_checked` asserts the public signature has no `table` or `schema` parameter. There is no `$id` check on a supplied schema.
- **D81-08:** Three sequential plans. 81-01 read model (CLD5-01: IN-02/GI-01, GI-02, IN-03, IN-04, GI-07(b) docstring note). 81-02 labels (CLD5-02: IN-01, IN-05/GI-06, GI-05; creates public `content_digest(record)` in `demo5_labels.py`; early pin probe). 81-03 report, schema, citations (CLD5-03: IN-07 `$id`, CR77-WR-04, CR77-IN-01, CR77-IN-02 incl. `test_one_content_digest_formula`, CR77-IN-03, CR77-IN-06; pin test in the final verify set).
- **D81-09:** Every plan's verify set includes `tests/test_demo5_purity.py` (CLOSURE_PINS unchanged) and `tests/test_lint_line_length_regression.py`. CLGOV-01 gates go in the verify set of every plan that adds a module or test file; under D81-10 none does. Each plan's threat model must still name these gates as the CLGOV-01 enforcement: `test_run_service_pins.py`, `test_run_service_crash_matrix.py`, `test_ems_v2_output_regen.py`, `test_demo0_component_discovery.py`, `test_suite_shard_partition.py`.
- **D81-10:** No new test files. Every named test goes in the file REQUIREMENTS names (`test_demo5_read_model.py`, `test_demo5_labels.py`, `test_demo5_report.py`, `test_demo5_citations.py`, `test_demo5_results_schema.py`, `test_demo5_report_hygiene.py`). `tests/suite_shards.json` and `tests/suite_estimates.json` are not edited.
- **Carried:** R80-40 (pin in last verify set); R77-E1 (claim pattern stays text; no `re.compile` of it; demo5 src gains no first-party import); disarm legs in memory, never on disk (CR77-WR-04 with `MonkeyPatch.context`, IN-01); guard rules (`./.venv/Scripts/python.exe` only, one pytest at a time, no banned git verbs, lint only edited files, CLAUDE.md and `.gitignore` untouched); every `mitigate` threat row names its enforcing test; each ACCEPT cites a developer ruling.

### Claude's Discretion
- Exact wording of the docstring tests marked *(proposed)*: `test_build_results_documents_the_shadowed_not_bound_code`, `test_the_report_docstring_does_not_miscount_derivations`, `test_the_results_schema_id_names_its_file`.
- The form of `test_one_content_digest_formula`: identity of the function object, or an AST count of `hashlib.sha256(` in demo5 src.
- The CR77-IN-06 pattern itself: one segment, ended by a word boundary or by the end of the text. Still bound by D81-05.

### Deferred Ideas (OUT OF SCOPE)
None raised. Driver rows (CR78-*) and run-service rows belong to Phase 82. Accepted rows stay out: IN-06, GI-04, CR77-IN-04/05/07, OA-7609, OA-I2, the rest of IN-07 (IN-07 text and IN-07 display were ACCEPTED at the sitting).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CLD5-01 | Read model refuses malformed input with a code (IN-02/GI-01, GI-02, IN-03, IN-04, GI-07(b)) | Sections "FIX row map" rows 1-5; read-model constraints under Pitfalls 1-4 |
| CLD5-02 | Labels bind what they read (IN-01, IN-05/GI-06, GI-05) | Rows 6-8; Pitfalls 5-6 |
| CLD5-03 | Report, schema, citations (IN-07 `$id`, CR77-WR-04, -IN-01, -IN-02, -IN-03, -IN-06) | Rows 9-14; Pitfalls 7-9 |
| CLD5-04 | Real render bytes unchanged; no first-party import; no `re.compile` of the claim pattern | Validation Architecture; purity facts |
| CLGOV-01 | No run_service module, byte-pinned candidate, CLAUDE.md/.gitignore, or Phase 15 token edits | Pin inventory; Security/Governance |
</phase_requirements>

## Summary

Every FIX row has a precise current code site (HEAD, read in this session). Two findings change the plan and need a decision BEFORE planning is frozen: (1) IN-07 `$id` rename to `RESULTS.schema.json` directly contradicts an existing assertion in `tests/test_demo5_results_schema.py:387-389` (`"result" not in schema_id.lower()`), deliberately written in Phase 76; (2) GI-05 contradicts the `nulled` leg of `tests/test_demo5_labels.py::test_the_phase_75_origin_rule_contrast` (:836-839), which asserts that a changed digest under a null `retained_set_sha256` reads "synthetic fixture" with no refusal. Both are forced assertion changes to existing tests; per project memory, forced assertion changes go to the developer, not an agent pick.

Third, the early pin test cannot see a CR77-IN-06 hygiene hit: `test_the_real_render_matches_the_pinned_sha256` asserts only `result.refusal is None` and the sha/size. The redaction count over the real render is asserted only by `test_two_real_renders_are_byte_identical_and_every_check_is_clean` (:529), which D81-06 does not authorise. So D81-05's "real render reports a hygiene hit" STOP is unobservable inside the ruled verify sets unless that node is also run (or Phase 83's full suite is relied on).

Everything else is mechanical. No new package, module, test file or first-party import is needed. One existing pair of tests (`test_the_null_control_result_rule_is_load_bearing`, :1194-1220) asserts `type(disarmed) is TypeError`, so IN-02 must use explicit shape checks, never a blanket `except TypeError`.

**Primary recommendation:** Implement IN-02/GI-01 as explicit, coded shape checks inside the existing helpers (not a catch-all); keep `_replaced_by_retained_set` and `_retained_digest_matches` as thin wrappers over a new public `labels.content_digest` so existing in-memory disarm legs keep working; wrap `render_report` by renaming its body to a private function and catching `CitationRefused` in a thin public wrapper; and put three developer questions (the `$id` test collision, the GI-05 contrast-leg change, the real-render hygiene count) to the orchestrator before dispatching 81-02 and 81-03.

## Architectural Responsibility Map

Single-tier Python library work (no browser/SSR/API/CDN/DB tiers). All capabilities live in the pure `hayes_verify.demo5_*` library tier; the only I/O is the schema read in `demo5_read_model` and test-side fixtures.

| Capability | Primary | Secondary | Rationale |
|------------|---------|-----------|-----------|
| Shape/parse refusal of run records | `demo5_read_model` | — | D81-01 puts the one new code here |
| Binding of retained index / cited digests | `demo5_labels` | `demo5_read_model` (propagates) | Labels owns origin derivation |
| Citation-to-ReportRefused translation | `demo5_report` | `demo5_citations` (raises) | D81-03 |
| `$id` naming | `docs/demo5/RESULTS.schema.json` | `tests/test_demo5_results_schema.py` | Data file plus its test |
| Hygiene detector | `tests/demo5_report_support.py` | `scripts/demo5_real_render.py` (imports it) | Test-support module, shared with driver |

## Standard Stack

No new libraries. Existing, already in the closure and allowlisted by `tests/test_demo5_purity.py` (`ALLOWED_TOPS`: `__future__, typing, json, re, pathlib, hashlib, functools, collections, jsonschema, hayes_verify`): [VERIFIED: tests/test_demo5_purity.py:48-61]

| Library | Use here |
|---------|----------|
| `re` | already imported by labels/citations; `demo5_read_model` does not import it yet. Adding `import re` there is allowed (`re` is in ALLOWED_TOPS and already in the read model's pinned closure through labels, `CLOSURE_PINS["demo5_read_model"]["tops"]` includes `re`) [VERIFIED: purity test :153-171] |
| `hashlib`, `json` | existing |
| `pytest` (`MonkeyPatch`, `.context()`) | in-memory disarm legs |

**Package Legitimacy Audit:** No external packages installed or recommended. slopcheck not applicable. Packages removed: none. Packages flagged: none.

**Installation:** none.

## Interpreter and pytest invocation

Always `./.venv/Scripts/python.exe` (3.12.10 confirmed present) [VERIFIED: `--version`]. The repo's own reproduce line is
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <paths>` (e.g. test_demo5_purity.py docstring; `tests/aa4_suite_netblock.py` exists) [VERIFIED]. Never `--basetemp`. One pytest at a time; check with `ps -W | grep -i venv | grep -ic "pytho[n]"` (0 at research time). Fixture-building tests (`runs.retained_run`, etc.) drive the real run service in `tmp_path`, so run each plan's subset with `run_in_background`.

## FIX row map (current site -> behaviour -> target -> test -> file)

Line numbers are HEAD (verified by reading; `demo5_read_model.py` and `RESULTS.schema.json` unchanged since the Phase 76 base).

| # | Row | Site (file:line) | Current behaviour | Target (per D81) | Named test and file |
|---|-----|------------------|-------------------|------------------|---------------------|
| 1 | IN-02 + GI-01 | `demo5_read_model.py:368-373` bare `json.loads`; `:238-243` `_package_outcome` (`result["outcome"]`); `:246-253` `_require_control_result` checks only `is None`; `:256-261`, `:273-288` slice/index `codes`; `:301` `result["rationale"]["condition_codes"]`; labels `:225`/`:281` `.get("provenance", {}).get`, `:234`/`:247` `re.findall` on label, `:253` `manifest["fixture_corpus_sha256"]` | Uncoded `JSONDecodeError`/`KeyError`/`TypeError`/`AttributeError` | `ReadModelRefused(READ_RECORDS_UNREADABLE, <fixed text>)`, new constant at the code block `:120-125`. Pre-validate in the read model (see Pitfall 1) | `test_malformed_inputs_refuse_with_a_code`, parametrised over `provenance: null`, a bad JSON byte, `control_result` `{}`/`[]`/`0`/`"x"`, `condition_codes` as a dict, a non-str label, a manifest without `fixture_corpus_sha256` -> `tests/test_demo5_read_model.py` |
| 2 | GI-02 | `demo5_read_model.py:273-288` `_resolve_condition_codes`; `:301-305` `_evaluated_row` calls `_category_qualifier(outcome, codes, ...)` (`codes[0]`) and `semantics.lookup` at `:304` BEFORE `_resolve_condition_codes` at `:305` | A null element at index >=1 makes `_ruled_outcomes_of(table, None)` match R011; repeats and pattern mismatches reach lookup | Refuse a null/non-str element, a pattern mismatch, or a repeat with `READ_RECORDS_UNREADABLE` BEFORE `_category_qualifier` and before every lookup (so validate at the top of `_evaluated_row`, not inside `_resolve_condition_codes`) | `test_a_null_or_repeated_condition_code_is_refused_before_lookup` -> `test_demo5_read_model.py` |
| 3 | IN-03 | `demo5_read_model.py:363-364` params `table`, `schema`; `:375-376` | Public override keywords | Rename to keyword-only `_table`, `_schema` (D81-07). Update the one caller `tests/test_demo5_read_model.py:520` to `_schema=tightened` (the `_build(**overrides)` helper at `:169-179` passes it straight through) | `test_the_overrides_are_private_or_checked`: `inspect.signature(read_model.build_results).parameters` has no `table`/`schema` and has `_table`/`_schema` -> `test_demo5_read_model.py` |
| 4 | IN-04 | `demo5_read_model.py:414-419` (`retained_set` read only when SEALED) | A retained set for a non-SEALED run is silently ignored | `ReadModelRefused(READ_RECORDS_NOT_BOUND, ...)` when `retained_set is not None` and the run is not SEALED-with-package; place right after `_check_binding` (terminal state is known there) | `test_a_retained_set_for_a_non_sealed_run_is_refused` -> `test_demo5_read_model.py` (plant: `failed`/`blocked` fixture with `retained_set=plain_or_retained.retained`) |
| 5 | GI-07(b) | `demo5_read_model.py:366` one-line docstring; `:213-218` `_check_fixture_binding` makes `READ_RECORDS_NOT_BOUND` shadow labels' `ORIGIN_FIXTURE_NOT_BOUND` (`demo5_labels.py:426-429`) | Undocumented shadowing | Extend the `build_results` function docstring with a note naming both codes | `test_build_results_documents_the_shadowed_not_bound_code` (*proposed*): assert `build_results.__doc__` contains both code names; plus an in-memory plant (a docstring lacking the note fails the same predicate) -> `test_demo5_read_model.py` |
| 6 | IN-01 | `demo5_labels.py:387-419` `_retained_origins`; bound only by `index["base_fixture_corpus_sha256"]` (`:395`) and `fixture_corpus_sha256(materialised) == package["bindings"][...]` (`:399-405`) | `index["materialised_manifest_sha256"]` never compared | After `:399-405`, refuse `ORIGIN_RETAINED_NOT_BOUND` unless `index.get("materialised_manifest_sha256") == fixture_run.fixture_corpus_sha256(materialised)` (compute the digest once; reuse for `:400`). Put the comparison in a module-global predicate called by name so an in-memory `monkeypatch.setattr` disarm reaches it | `test_a_retained_index_for_another_materialised_manifest_is_refused` + in-memory disarm leg -> `test_demo5_labels.py` |
| 7 | IN-05 + GI-06 | `demo5_labels.py:134` `_CONTROL_ID_PATTERN = r"EMS-CTRL-\d{3}"`; uses `:234` (`placeholder_label_problems`), `:247` (`placeholders_the_label_omits`) | `placeholder_label_problems(['EMS-CTRL-030'], 'EMS-CTRL-0301') == []` (reproduced by the research row; code read confirms) | `r"\bEMS-CTRL-[0-9]{3}\b"`; `\b` is Unicode-aware, so a non-ASCII digit after the id also breaks the boundary | `test_a_control_id_prefix_is_not_a_match` (`0301` and a non-ASCII digit, BOTH functions) -> `test_demo5_labels.py` |
| 8 | GI-05 | `demo5_labels.py:330-347` `_cited_kind`; `:341-342` returns for a non-fetched kind with no digest comparison | A synthetic/placeholder cited digest that differs from the base record's is accepted ("synthetic") | If the record id is in `base_records` and kind is not "fetched" and `cited != content_digest(base)`, `LabelRefused(ORIGIN_RECORD_UNKNOWN, ...)`. MUST use `base_records.get(id)`: supplied (placeholder) ids are not in `records` (clean fixture: ids EV-0016/0021/0022/0023 are supplied only, intersection empty) [VERIFIED: manifest read]. Skip when `base_records is None` (the retained-set derivation path, `_origins_over(package, manifest, kinds)` at `:419`, passes no base records) | `test_a_non_fetched_cited_digest_that_differs_from_the_base_is_refused` + load-bearing leg -> `test_demo5_labels.py` |
| 9 | IN-07 `$id` | `docs/demo5/RESULTS.schema.json:3` ends `READ_MODEL.schema.json` | `$id` names a file that does not exist | `$id` ends `/RESULTS.schema.json` (one-line edit; keep the file's key order and 2-space JSON form). SEE Open Question 1: collides with an existing test | `test_the_results_schema_id_names_its_file` (*proposed*): `schema["$id"].endswith("/RESULTS.schema.json")` and basename equals `SCHEMA_PATH.name` -> `test_demo5_results_schema.py` |
| 10 | CR77-WR-04 | `tests/test_demo5_citations.py:54-56` `planted != CLAIM_PATTERN_TEXT` is true by construction | Vacuous control | Extract a named predicate (e.g. `_claim_form_parity()` returning `citations.CLAIM_PATTERN_TEXT == demo0_report.CLAIM_PATTERN.pattern`); in `with pytest.MonkeyPatch.context() as mp:` set `citations.CLAIM_PATTERN_TEXT` to the plant, assert the predicate is False; after the context, assert True. Never on disk | `test_the_claim_form_parity_is_load_bearing` -> `test_demo5_citations.py` |
| 11 | CR77-IN-01 | `demo5_report.py:34` "the twelve names"; `len(DERIVATION_NAMES) == 14` (`:108`) | Wrong count | Prefer dropping the number ("the names of `DERIVATION_NAMES`"), since a count drifts; at minimum "fourteen" | `test_the_report_docstring_does_not_miscount_derivations` (*proposed*): `"twelve" not in report.__doc__`, and no number word in that bullet differs from `len(DERIVATION_NAMES)`; load-bearing leg = the same predicate over a planted docstring string -> `test_demo5_report.py` |
| 12 | CR77-IN-02 | `demo5_report.py:270-275` `_retained_digest_matches` and `demo5_labels.py:319-322` `_replaced_by_retained_set`: same `sha256(content_text.encode("utf-8"))` twice | Duplicated formula | Public `labels.content_digest(record: dict) -> str` (created in 81-02). `_replaced_by_retained_set` -> `cited != content_digest(record)`; `_retained_digest_matches` -> `record is not None and labels.content_digest(record) == cited`. Keep both private names (existing in-memory legs monkeypatch them by name: `test_demo5_labels.py:895`, and the report's "called by its module-global name" comment at `:300`). After the switch `import hashlib` in `demo5_report.py` becomes unused (only use is `:274`): remove it or ruff F401 fires on that file | `test_one_content_digest_formula` -> `test_demo5_report.py`. Recommended form: AST count of `hashlib.sha256(` calls whose argument subtree mentions `content_text` across `src/hayes_verify/demo5_*.py` equals 1, plus `report.labels.content_digest is labels.content_digest`; load-bearing leg = the counter over a planted source with a second formula returns 2 |
| 13 | CR77-IN-03 | `demo5_report.py:396-398` `store()` -> `citations.resolve_store_citation`; `:385` `_run_records`; `:401` `derive_citation`; step-1 `_derivations` also calls `derive_citation`. Only wrap today: `run_inputs` `:569-572` | `CitationRefused` escapes `render_report` | Rename the body to a private `_render(...)`, make public `render_report(...)` a thin wrapper: `try: return _render(...) except citations.CitationRefused as exc: raise ReportRefused(exc.code, "a citation was refused") from exc`. Do NOT re-indent the 200-line body inside a `try` (diff size and line-length gate). `ReadModelRefused`/`LabelRefused`/`UnknownToken` keep propagating unchanged (they are NOT CitationRefused) | `test_render_report_raises_only_report_refused` -> `test_demo5_report.py`. Plants: a malformed run id (rebound manifest/terminal/events) and an in-memory `monkeypatch.setattr(citations, "resolve_store_citation", raiser)`; assert `type(exc) is ReportRefused` and `exc.code == CitationRefused.code`; disarm leg = plain `_render` raises `CitationRefused` |
| 14 | CR77-IN-06 | `tests/demo5_report_support.py:214` `("posix root", re.compile(r"(?<![\w#:/.~-])/[A-Za-z0-9._~-]+/"))` | Needs a trailing `/`; `/tmp` is not caught | Allow one segment: keep the look-behind, end the segment with `(?:/\|\b\|$)`-style alternation (exact text is discretionary). Imported by `scripts/demo5_real_render.py:227` (`redaction_problems`), so the real-render redaction count moves with it | `test_a_one_segment_posix_path_is_caught` -> `test_demo5_report_hygiene.py`: plants `plain + " /tmp"` and a bare end-of-text `/tmp`; contrast = the existing `clean` tuple of `test_the_redaction_detector_passes_urls_and_pointers` (:135-145) and all 7 fixture renders still return `[]` |

## Existing-test collisions (a planner must schedule these edits)

| Collision | Where | Why | Required action |
|-----------|-------|-----|-----------------|
| `$id` lower-case "result" ban | `tests/test_demo5_results_schema.py:383-389`: `schema_id = schema["$id"].lower(); assert "result" not in schema_id` | `.../RESULTS.schema.json` lower-cases to contain "result". Phase 76-05 chose `READ_MODEL` on purpose ("neither `result` nor `evidence`", 76-05-SUMMARY:66) [VERIFIED]. The real discovery code compares case-sensitively and only walks `schemas/` and `contracts/schemas/` (`demo0_component_discovery.py:658-683, 686-691`), so `RESULTS` in `docs/demo5/` cannot reclassify component 11 [VERIFIED: source read]; the other two guards of the same kind are case-sensitive (`demo3_schema_checks.py:54,167`; `test_demo1a_assessment_package_schema.py:490-496`) | Open Question 1: developer must rule before 81-03 edits line 387 (drop `.lower()` or change the assertion) |
| GI-05 vs R76-P3 contrast leg | `tests/test_demo5_labels.py:836-839`: `nulled = evidence_origins(changed_package, plain_manifest, plain_fixture)` asserts "synthetic fixture" for 033/042 | The changed digests sit on records whose kind is synthetic because `retained_set_sha256` is null; GI-05 now refuses that | Open Question 2: that leg must change to expect `ORIGIN_RECORD_UNKNOWN`; also reword `demo5_labels.py:41-48` ("no refusal is added for it") and the test's comment at `:818-820`. The `digest_only` (:823-825) and `flipped` (:833-835) legs are unaffected |
| Disarm tests assert `TypeError` exactly | `tests/test_demo5_read_model.py:1194-1220` (`_package_outcome` and `_require_control_result` replaced, `type(disarmed) is TypeError`) | A blanket `except TypeError -> READ_RECORDS_UNREADABLE` around `build_results` would turn these red | IN-02 uses explicit checks inside the existing helpers; the `None` plant must still reach `READ_CONTROL_RESULT_ABSENT`/`ORIGIN_NO_EVIDENCE_CITED` unchanged |
| Docstring promises uncoded failure | `demo5_read_model.py:64-67` ("fails at parsing, uncoded, for bytes that do not parse (carried, not ruled)") | IN-02 makes that coded | Reword; no test pins the old text [VERIFIED: grep of tests for `uncoded`/`JSONDecodeError`: none] |
| One `Path(`, one `read_bytes`, no `.planning`, no word "live" in any string constant of the read model | `tests/test_demo5_read_model.py:926-979` (`store_read_problems`), `:905-914` (`label_text_problems`) | New code/docstrings/messages in `demo5_read_model.py` | Keep `SCHEMA_PATH.read_bytes()` the only read; do not construct another `Path`; avoid the word "live" and the ruled label texts in any string, docstring included. With `_schema`: `json.loads(SCHEMA_PATH.read_bytes()) if _schema is None else _schema` |

## Pin, closure and name-list inventory

| Gate | Trips on | Phase 81 exposure |
|------|----------|-------------------|
| `tests/test_demo5_purity.py` (`CLOSURE_PINS` :107-244; `ALLOWED_FIRST_PARTY` :62-74) | any new first-party import into a demo5 module; a clock/write/dynamic call; Phase 15 discovery tokens (`DISCOVERY_TOKENS`, `test_demo2_layer_confinement.py:55-61`: `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`) in src text | `labels.content_digest` is inside labels, which `demo5_report` already imports: closure unchanged [VERIFIED: pins list `demo5_labels` in report's first_party]. `import re` into the read model: allowed and already in its pinned closure. The condition-code pattern must be a TEXT constant in the read model: importing `run_service_terminal.CONDITION_CODE_PATTERN` (`"[A-Z][A-Z0-9_]{2,63}"`, `run_service_terminal.py:152`) is a purity red [VERIFIED]; pin its equality in a test instead (as `test_the_claim_form_is_demo0_reports` does for the claim pattern) |
| R77-E1 | `re.compile` of the claim pattern in demo5 src | No demo5 src uses `re.compile` today [VERIFIED: grep]. Keep it so. `tests/demo5_report_support.py` already compiles regexes, but that is test-side support, not demo5 src |
| `tests/test_demo5_report_hygiene.py::test_the_report_tests_name_no_v67_run_path` (:277-292) | the substring `v67` + `-run` in `test_demo5_citations.py`, `test_demo5_report.py`, `test_demo5_report_trace.py`, `test_demo5_report_hygiene.py`, `demo5_report_support.py`, `demo5_report.py`, `demo5_citations.py` | Do not write that path in any new plant or comment |
| `test_demo5_report_hygiene.py::test_the_sweep_helpers_are_imported_not_copied` (:295-307) | key-material substrings or a re-defined `percent_problems`/`banned_word_problems`/`label_text_problems` in the hygiene test or `demo5_report_support.py` | The new `/tmp` plant must not contain such substrings |
| `report_source_problems` (`demo5_report_support.py:257-`) | `.planning`/v67 strings, `run_service_`/`demo0_` imports, file read/write calls in report source | Do not add any to `demo5_report.py` |
| `tests/test_ems_v2_output_regen.py` | edits to byte-pinned candidates (`_WHOLE_OWNER`, `module_paths()`, `test_run_service_entry_sources.py`, paths in `64-/67-/69-WOUT-EDITS.json`) | Grep of the regen test and the three WOUT JSONs for `demo5` / `RESULTS.schema` / `READ_MODEL.schema`: no match [VERIFIED]. No phase-81 file is a candidate. Run it anyway per D81-09 |
| `tests/test_run_service_pins.py`, `tests/test_run_service_crash_matrix.py` (four module-name lists) | a new/renamed `run_service_*` module | None added; `run_service_retained.py` is read only. Run per D81-09 |
| `tests/test_suite_shard_partition.py`, `tests/suite_shards.json`/`suite_estimates.json` | a test file not in exactly one shard | All six target test files are already in shard-1's list (`suite_shards.json:10-22` lists them) [VERIFIED]; no file added (D81-10) |
| `tests/test_demo0_component_discovery.py` | schema `$id` substrings under `schemas/` and `contracts/schemas/`; Phase 15 tokens | `docs/demo5/` is not a walked dir; `RESULTS` is uppercase and the match is case-sensitive [VERIFIED: source read]. Run per D81-09 |
| `tests/test_lint_line_length_regression.py` | the exact set of E501 single-token carve-outs; a long unsplittable literal | Run after linting; a 64-char hex or long regex literal on one line is the likely trip. Lint ONLY edited files with `./.venv/Scripts/python.exe -m ruff check <file>`; never `--fix`, never repo-wide |
| `tests/test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees` | CLAUDE.md edits | Do not touch CLAUDE.md. `.gitignore` is covered by `test_demo1a_reconciliation.py` (end suite only): do not touch it |

## Tests that read the real store (do NOT run per plan)

- `tests/test_demo5_real_render.py` is excluded as a whole file by D78-10 (it re-reads `C:/temp/v67-run/store` and `retained-parent`, both present on this machine) [VERIFIED: `ls`]. Store-reading nodes: `test_the_real_render_matches_the_pinned_sha256` (:522), `test_two_real_renders_are_byte_identical_and_every_check_is_clean` (:529), `test_the_inputs_are_unchanged_by_the_render` (:539), via `_real_inputs()` (:500-511, skips if the store is absent).
- D81-06 authorises ONLY `::test_the_real_render_matches_the_pinned_sha256`: end of 81-02 (probe) and the last verify set of 81-03.
- The other nodes in that file (`:237`, `:251`, `:261`, `:304`, `:322`, `:352`, `:365`, `:390`, `:409`, `:424`, `:440`, `:476`, `:605`, `:615`) are fixture/record based. Two are directly exposed to CR77-IN-06 because they run `redaction_problems` on fixture renders and driver output lines: `test_the_battery_passes_every_fixture_render` (:251) and `test_the_driver_output_lines_carry_hashes_and_counts_only` (:440, calls `support.redaction_problems` at :473). They are still outside the ruling. See Open Question 3.

## Architecture Patterns

### Pattern A: coded, explicit shape checks (IN-02 / GI-01 / GI-02)
**What:** a small number of `_unreadable(detail)`-style raises of `ReadModelRefused(READ_RECORDS_UNREADABLE, <fixed string>)` at the sites that currently fail uncoded. The message is a fixed string; never include a value or path (existing contract at `ReadModelRefused` :128-133).
**Where (derived from the named plants):**
- parse: `_loads(data)` helper over `json.loads` catching `ValueError` (covers `JSONDecodeError` and `UnicodeDecodeError`), plus a `dict` type check for package/manifest/terminal/fixture and for each event. Do NOT route `consumption` through it: `_parse_consumption` deliberately passes bad consumption bytes through to give label case b (:140-147). The retained-set `json.loads` at `:418` also needs the helper.
- manifest keys needed before first use: `run_id`, `control_ids`, `fixture_corpus_sha256`, `retained_set_sha256`, `target_repository`, `commit_sha` (`_check_binding` :169-190, `_check_fixture_binding` -> labels :253, `run` dict :395-399).
- fixture manifest: `supplied`/`records` lists of dicts; each supplied entry `provenance` absent or a dict (labels :225/:281 use `.get("provenance", {})`, so `null` raises `AttributeError`). Note a `provenance: null` plant changes the fixture bytes, so the test must rebind the manifest's `fixture_corpus_sha256` (as `test_each_origin_refusal_fires` does at :706-709) or the earlier `READ_RECORDS_NOT_BOUND` fires first.
- terminal: `synthetic_controls_label` must be `str` (labels `re.findall`); `control_accounting` rows are dicts.
- control result: `_package_outcome` (:238) is called inside `_check_binding` BEFORE `_require_control_result`, so `{}`/`[]`/`0`/`"x"` must be refused in `_package_outcome` (non-dict, non-None, or no `outcome` key) and again in `_require_control_result`. `None` must keep its current path.
- `condition_codes`: `list` or `None` only (a dict currently fails at `codes[0]`/`codes[1:]`).
- GI-02 element rule, top of `_evaluated_row` (before `_category_qualifier`): each element `str`, `re.fullmatch("[A-Z][A-Z0-9_]{2,63}", code)`, no duplicates.
**Do not** wrap `build_results` in `except (KeyError, TypeError, AttributeError)`; it hides real bugs and breaks the two TypeError-asserting disarm tests above.

### Pattern B: in-memory load-bearing leg
Existing idiom in this codebase: a module-global predicate called by its global name at call time, blinded via `monkeypatch.setattr(module, "_name", stand_in)`, assert the plant is NOT refused, `monkeypatch.undo()`, assert it IS refused. Examples: `test_demo5_labels.py:884-904` (`_replaced_by_retained_set`), `test_demo5_read_model.py:1129-1153`. The classifier denies on-disk disarm edits (memory: classifier-denies-on-disk-disarm-legs); name such legs `test_<rule>_is_load_bearing`, blind exactly one predicate, and put the substitution rule in every executor dispatch. Each new refusal therefore needs its check in its own named module-level function: IN-01 (`_index_names_the_materialised_manifest`), GI-05 (a named non-fetched-digest predicate), GI-02 (a named condition-code validator), IN-04 (named check), IN-02 (the `_loads`/shape helpers).

### Anti-Patterns to Avoid
- Importing `run_service_terminal`/`run_service_*` into demo5 src for the code pattern (purity red).
- `re.compile` anywhere in demo5 src.
- Editing `CLOSURE_PINS`, `suite_shards.json`, `suite_estimates.json`, CLAUDE.md, `.gitignore`.
- Re-indenting `render_report`'s body inside a `try`.
- Indexing `base_records[id]` for a cited placeholder id (KeyError): use `.get`.
- A new test file (D81-10).

## Don't Hand-Roll

| Problem | Don't build | Use instead |
|---------|-------------|-------------|
| Content digest of a record | a second `sha256(content_text...)` | one `labels.content_digest` |
| Canonical corpus digest | a new serialiser | `demo3_fixture_run.fixture_corpus_sha256` (already imported by labels); it equals `run_service_retained`'s `materialised_manifest_sha256` form, because both are sha256 of `json.dumps(indent=2, sort_keys=True)+"\n"` UTF-8 (`run_service_request.canonical_text` :308-310, `chain.record_bytes` :148-150) [VERIFIED] |
| Schema validation of the output | custom validator | existing `Draft202012Validator` path |
| Citation errors | new report code | `exc.code` of `CitationRefused` |

## Common Pitfalls

1. **Blanket exception catch** (above): breaks `test_the_null_control_result_rule_is_load_bearing`. Verification: that test still passes unmodified.
2. **`provenance: null` plant refused as NOT_BOUND instead of UNREADABLE** because the fixture bytes changed: rebind `fixture_corpus_sha256` in the manifest in the plant.
3. **GI-02 placed in `_resolve_condition_codes`** is too late: `_evaluated_row` calls `_category_qualifier` (`codes[0]`) and `semantics.lookup` first. Validate at the top of `_evaluated_row`.
4. **Read-model source sweeps** (word "live", labels' ruled texts, one `Path(`, one `read_bytes`, `.planning` strings) apply to docstrings too, since they are `ast.Constant` strings.
5. **GI-05 on placeholders:** supplied ids are absent from `base_records`; `.get` and skip. Also skip when `base_records is None`.
6. **IN-01 missing key:** use `index.get("materialised_manifest_sha256")` so a malformed index reads as NOT_BOUND, not `KeyError`.
7. **`import hashlib` left unused in `demo5_report.py`** after CR77-IN-02: ruff F401 on that file.
8. **CR77-IN-06 over-matching:** the look-behind `(?<![\w#:/.~-])` is what keeps URLs, `#/pointer`, `derive:x/y` and `runs/.../file#/a/b` clean; keep it. Verify with the existing clean tuple and all 7 fixture renders, then the real render (Open Question 3). A trailing `-`/`.`/`~` in the segment class interacts with `\b`; test `/tmp.`, `/tmp-x`, `/tmp)`.
9. **Docstring-only rows still need a load-bearing leg** (SC1): apply the same predicate to a planted string and show it fails.
10. **Early probe attribution:** the 81-02 probe covers 81-01 and 81-02 changes together (`READ_RECORDS_UNREADABLE` repeats/pattern, IN-04, IN-01, IN-05, GI-05). A red there cannot be bisected with git undo verbs; see Open Question 4.

## Code Examples

### GI-05 shape (labels)
```python
# Source: demo5_labels.py:330-347 at HEAD, with the GI-05 branch added (design, not yet written)
def content_digest(record: dict) -> str:
    return hashlib.sha256(record["content_text"].encode("utf-8")).hexdigest()

def _non_fetched_digest_differs(record: dict | None, cited_sha256: str) -> bool:
    return record is not None and content_digest(record) != cited_sha256   # called by global name

# in _cited_kind, replacing `if kind != "fetched" or base_records is None: return kind`:
if kind != "fetched":
    if base_records is not None and _non_fetched_digest_differs(
        base_records.get(entry["evidence_record_id"]), cited
    ):
        raise LabelRefused(ORIGIN_RECORD_UNKNOWN, f"record {entry['evidence_record_id']} cites a digest other than the base's")
    return kind
if base_records is None:
    return kind
```

### CR77-IN-03 shape (report)
```python
def render_report(*, package, manifest, terminal, events, fixture_manifest,
                  retained_set=None, consumption=None) -> str:
    try:
        return _render_report(package=package, manifest=manifest, terminal=terminal, events=events,
                              fixture_manifest=fixture_manifest, retained_set=retained_set,
                              consumption=consumption)
    except citations.CitationRefused as exc:
        raise ReportRefused(exc.code, "a citation was refused") from exc
```

### CR77-WR-04 shape (citations test)
```python
def _claim_form_parity() -> bool:
    return citations.CLAIM_PATTERN_TEXT == demo0_report.CLAIM_PATTERN.pattern

def test_the_claim_form_parity_is_load_bearing() -> None:
    assert _claim_form_parity() is True
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(citations, "CLAIM_PATTERN_TEXT", "X" + citations.CLAIM_PATTERN_TEXT[1:])
        assert _claim_form_parity() is False
    assert _claim_form_parity() is True
```
(`test_the_claim_form_is_demo0_reports` should also call `_claim_form_parity()` so the leg guards the real assertion.)

## State of the Art
Not applicable (internal hardening; no external library change). `jsonschema` `Draft202012Validator` already in use.

## Runtime State Inventory
Not a rename/refactor/migration phase in the data sense. The `$id` rename touches only the schema file text; `$id` is not a stored key, registry key or retrieved URI: no test or src resolves by `$id` (`grep` for `RESULTS.schema`, `READ_MODEL.schema` across `*.py` found only the results-schema test's `SCHEMA_PATH` and `:387`). Stored data / live services / OS state / secrets / build artifacts: none (verified by grep; nothing in `.planning` is read by code). The only on-machine state is the read-only real store used by the pin test.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The real run's retained index `materialised_manifest_sha256` equals `fixture_corpus_sha256(materialised)` | Row 6 | IN-01 would refuse the real run (D81-05 STOP). Basis: `_materialised_bytes_match` checks it at seal time and both are the same canonical form; not run against the real store |
| A2 | Every non-fetched cited digest in the real run equals the base record's digest | Row 8 | GI-05 would refuse the real run (STOP). Basis: origin counts 14/2/1/4 and "replaced" only for workflow slots; not run |
| A3 | No real condition-code list repeats a code or violates `[A-Z][A-Z0-9_]{2,63}` | Row 2 | GI-02 refuses the real run (STOP) |
| A4 | The new one-segment posix pattern reads 0 over the real render | Row 14 | Hygiene hit (STOP); not observable inside the ruled verify sets |
| A5 | Real label text names ids as `EMS-CTRL-NNN` followed by a non-word character (so `\b` holds) | Row 7 | `READ_PLACEHOLDERS_DISAGREE` on the real run |
| A6 | `docs/demo5/` is not scanned by component discovery (default dirs are `schemas`, `contracts/schemas`) | Row 9 | Low; verified from source for the default dirs. The 17-component declarations may override `schema_dirs`; not enumerated |

## Open Questions (RESOLVED)

Resolutions, added at planning:
- Q1 is RESOLVED by developer ruling R81-P1.
- Q2 is RESOLVED by R81-P2.
- Q3 and Q4 are RESOLVED by R81-P3. It chose option (a), so the three nodes run in 81-03's final set. It also declined the pin run after 81-01.
- Q5 is RESOLVED as a researcher/planner assessment ("no STOP"). It is not a developer ruling.

The rulings are in 81-PLANNING-RULINGS.md.

1. **IN-07 `$id` vs `test_demo5_results_schema.py:387-389`.** The ruled FIX renames `$id` to `RESULTS.schema.json`; an existing test forbids lower-case "result" in `$id` (deliberate in Phase 76). Discovery itself is case-sensitive and does not walk `docs/`, so the rename is safe in effect, but the assertion must change (drop `.lower()` so it matches the real case-sensitive discovery semantics, same as the two sibling guards). Recommendation: ask the developer to approve that one-line assertion change before 81-03 is dispatched; do not leave it to the executor.
2. **GI-05 vs the R76-P3 contrast leg (`test_demo5_labels.py:836-839`).** GI-05 is ruled FIX, which reverses the Phase 76 behaviour "a differing digest under a null digest reads synthetic, no refusal". The leg must expect `ORIGIN_RECORD_UNKNOWN`. Recommendation: the 81-02 plan states this as a named forced edit, and the orchestrator confirms with the developer (same class as Q1); if declined, GI-05 must be narrowed, which D81-05 says needs a ruling.
3. **CR77-IN-06's real-render zero is not observable in the ruled sets.** The pin test does not assert hygiene counts. Options: (a) developer extends D81-06 to also run `test_two_real_renders_are_byte_identical_and_every_check_is_clean` once in 81-03's final set, and the two fixture-based detector-exposed nodes (`:251`, `:440`); (b) rely on the Phase 83 suite and record that gap. Recommendation: (a), one ask covering all three.
4. **Optional: run the pin node once at the end of 81-01 as well.** 81-01 (GI-02 repeat/pattern, IN-04, IN-02) can refuse the real run; the 81-02 probe would then conflate it with the labels changes. This needs the same ruling class as D81-06. Recommendation: ask once together with Q3; if declined, the probe still works and a red is resolved by reading the refusal code in the pin test's failure output.
5. **Reused-code ambiguity (D81-04 check).** Reading the code, no reuse is ambiguous to a caller: `READ_RECORDS_NOT_BOUND` already means "records not bound to the run" (IN-04 fits); `ORIGIN_RETAINED_NOT_BOUND` already covers digest-binding refusals in `_retained_origins` (IN-01 fits); `ORIGIN_RECORD_UNKNOWN` is already raised by `_cited_kind` for cited-digest problems (GR76-01) (GI-05 fits). One residual: a GI-05 refusal and an unknown-record refusal share a code, distinguishable only by the message. Assessed as acceptable; no STOP.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | all tests | yes | 3.12.10 | none (never bare python) |
| Local v6.7 store `C:/temp/v67-run/store` and `retained-parent` | pin test only | yes (directories present) | — | node skips if absent (`_real_inputs`); the pin then cannot be evidenced, record it as not performed |
| ruff (venv) | per-file lint | not probed; invoked as `./.venv/Scripts/python.exe -m ruff check <file>` per CLAUDE.md practice | — | — |

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (venv), plugin `-p tests.aa4_suite_netblock` |
| Config file | repo pytest config (not changed); no `--basetemp` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <node ids>` (background anything >1 min; one pytest at a time) |
| Full suite | NEVER in this phase (hours); Phase 83 owns it |

### Phase Requirements -> Test Map

| Req | Behavior | Test | Command (prefix `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`) | Status |
|-----|----------|------|------|--------|
| CLD5-01 IN-02/GI-01 | coded refusal on malformed input | `test_malformed_inputs_refuse_with_a_code` | `tests/test_demo5_read_model.py::test_malformed_inputs_refuse_with_a_code` | Wave 0 in plan 81-01 (new test, existing file) |
| CLD5-01 GI-02 | null/pattern/repeat code refused first | `test_a_null_or_repeated_condition_code_is_refused_before_lookup` (+ `..._is_load_bearing`) | `tests/test_demo5_read_model.py -k "condition_code"` | new |
| CLD5-01 IN-03 | private overrides | `test_the_overrides_are_private_or_checked`; updated `test_a_schema_failure_is_refused` | `tests/test_demo5_read_model.py -k "overrides or schema_failure"` | new + edit :520 |
| CLD5-01 IN-04 | retained set for non-SEALED refused | `test_a_retained_set_for_a_non_sealed_run_is_refused` | `tests/test_demo5_read_model.py::test_a_retained_set_for_a_non_sealed_run_is_refused` | new |
| CLD5-01 GI-07(b) | docstring note | `test_build_results_documents_the_shadowed_not_bound_code` | `tests/test_demo5_read_model.py -k shadowed` | new |
| CLD5-02 IN-01 | index bound to materialised manifest | `test_a_retained_index_for_another_materialised_manifest_is_refused` (+ disarm leg) | `tests/test_demo5_labels.py -k "materialised_manifest"` | new |
| CLD5-02 IN-05/GI-06 | whole-id match | `test_a_control_id_prefix_is_not_a_match` | `tests/test_demo5_labels.py::test_a_control_id_prefix_is_not_a_match` | new |
| CLD5-02 GI-05 | non-fetched digest must equal base | `test_a_non_fetched_cited_digest_that_differs_from_the_base_is_refused` (+ leg); edit of `test_the_phase_75_origin_rule_contrast` | `tests/test_demo5_labels.py -k "non_fetched or origin_rule_contrast"` | new + forced edit (Q2) |
| CLD5-03 IN-07 | `$id` names its file | `test_the_results_schema_id_names_its_file`; edited `test_the_schema_is_draft_2020_12_and_its_id_avoids_discovery_substrings` | `tests/test_demo5_results_schema.py` (file is fast, no run fixtures) | new + forced edit (Q1) |
| CLD5-03 CR77-WR-04 | parity leg load-bearing | `test_the_claim_form_parity_is_load_bearing` | `tests/test_demo5_citations.py` (fast) | new |
| CLD5-03 CR77-IN-01 | docstring count | `test_the_report_docstring_does_not_miscount_derivations` | `tests/test_demo5_report.py -k docstring` | new |
| CLD5-03 CR77-IN-02 | one digest formula | `test_one_content_digest_formula` | `tests/test_demo5_report.py -k content_digest` | new |
| CLD5-03 CR77-IN-03 | only ReportRefused | `test_render_report_raises_only_report_refused` | `tests/test_demo5_report.py -k raises_only` | new |
| CLD5-03 CR77-IN-06 | one-segment path caught | `test_a_one_segment_posix_path_is_caught` | `tests/test_demo5_report_hygiene.py -k one_segment` | new |
| CLD5-04 | purity/closure unchanged | `tests/test_demo5_purity.py` | whole file (fast) | exists |
| CLD5-04 | line-length gate | `tests/test_lint_line_length_regression.py` | whole file | exists |
| CLD5-04 | real render pin | `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` | single node; end of 81-02 (probe) and 81-03 last set ONLY | exists; store read |
| CLGOV-01 | governance gates | `tests/test_run_service_pins.py`, `test_run_service_crash_matrix.py`, `test_ems_v2_output_regen.py`, `test_demo0_component_discovery.py`, `test_suite_shard_partition.py`, `test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees` | named in each plan's threat model; under D81-10 no plan adds a module/test file, so D81-09 does not require running them per plan, but running them in the last plan's set is cheap insurance (the crash matrix and regen test can be slow: background) | exist |

### Sampling Rate and per-plan verify sets
- **81-01 (read model):** `tests/test_demo5_read_model.py` (whole file; builds 4-5 run fixtures, background) + `tests/test_demo5_purity.py` + `tests/test_lint_line_length_regression.py`. Lint `src/hayes_verify/demo5_read_model.py` and `tests/test_demo5_read_model.py` only.
- **81-02 (labels):** `tests/test_demo5_labels.py` + `tests/test_demo5_read_model.py` (IN-04/IN-01 reach the read model; GI-05 and IN-05 change its behaviour) + `tests/test_demo5_report_trace.py` (plant A digest) + purity + line-length; THEN the pin node once (probe). Lint the two labels files.
- **81-03 (report/schema/citations):** `tests/test_demo5_report.py`, `tests/test_demo5_report_trace.py`, `tests/test_demo5_report_hygiene.py`, `tests/test_demo5_citations.py`, `tests/test_demo5_results_schema.py`, `tests/test_demo5_labels.py` (content_digest refactor), `tests/test_demo5_read_model.py` (schema `$id` is read by `build_results`), purity, line-length; LAST: the pin node, plus the five CLGOV-01 gate files and the CLAUDE.md test. If Q3(a) is approved, add the three extra real-render nodes after the pin.
- **Phase gate:** the pin node green with the sha256 `6f4cffb1...` and 68269 bytes before `/gsd-verify-work`; full suite is Phase 83's.

### Wave 0 Gaps
None for infrastructure (all six target files, `tests/demo5_run_fixtures.py`, and shard assignment exist). New tests are added inside existing files.

## Security Domain

`security_enforcement` not read as disabled; applicable controls are input validation and information-leak discipline.

| ASVS | Applies | Control |
|------|---------|---------|
| V5 Input validation | yes | explicit coded shape checks (`READ_RECORDS_UNREADABLE`), JSON Schema output validation (existing) |
| V7 Error handling/logging | yes | refusal details are fixed strings; never a path or value (`ReadModelRefused`, `ReportRefused`, `CitationRefused` contracts) |
| V2/V3/V4/V6 | no | no auth, session, access control or crypto introduced (sha256 over content only) |

| Threat pattern | STRIDE | Mitigation (enforcing check to cite in each plan's `<threat_model>`) |
|----------------|--------|-----------------------------------------------------------------------|
| Malformed record crashes the read with an uncoded error | DoS / Tampering | `test_malformed_inputs_refuse_with_a_code` |
| Condition-code tamper reaches lookup | Tampering | `test_a_null_or_repeated_condition_code_is_refused_before_lookup` |
| Retained set silently ignored for non-SEALED run | Tampering | `test_a_retained_set_for_a_non_sealed_run_is_refused` |
| Retained index for another manifest accepted | Spoofing | `test_a_retained_index_for_another_materialised_manifest_is_refused` + disarm leg |
| Substituted non-fetched digest mislabels origin | Tampering | `test_a_non_fetched_cited_digest_that_differs_from_the_base_is_refused` |
| Control-id prefix match mislabels a placeholder | Tampering | `test_a_control_id_prefix_is_not_a_match` |
| Path leak in a refusal | Information disclosure | `test_render_report_raises_only_report_refused` (fixed detail); `test_a_one_segment_posix_path_is_caught`; existing `test_no_refusal_or_mismatch_line_carries_the_store_root` |
| Real render bytes drift | Tampering/Repudiation | `test_the_real_render_matches_the_pinned_sha256` (pin) |
| Governance drift (new module/test file, CLAUDE.md, .gitignore, Phase 15 token) | Elevation (process) | the five D81-09 gates, `test_claude_md_is_unchanged_over_committed_trees`, `test_demo5_purity.py` |
| Real-render hygiene hit unobserved | Information disclosure | needs Q3(a); otherwise write it as `accept` with the Phase 83 suite as the check and cite a developer ruling (v7.1 Q6/Q8). Do not write it as `mitigate` without a named check |

## Sources

### Primary (HIGH; read in this session at HEAD)
- `src/hayes_verify/demo5_read_model.py`, `demo5_labels.py`, `demo5_report.py`, `demo5_citations.py`, `run_service_retained.py:385-415,690-796`, `demo3_fixture_run.py:155`, `run_service_request.py:308`, `demo0_component_discovery.py:658-691`
- `tests/test_demo5_purity.py`, `test_demo5_read_model.py`, `test_demo5_labels.py`, `test_demo5_citations.py`, `test_demo5_report.py`, `test_demo5_report_hygiene.py`, `test_demo5_report_trace.py`, `test_demo5_results_schema.py`, `test_demo5_real_render.py`, `demo5_report_support.py`, `demo5_run_fixtures.py`, `scripts/demo5_real_render.py`
- `.planning/research/v7.1/RESEARCH.md` rows IN-01..IN-07, GI-01..GI-07, CR77-*; `.planning/REQUIREMENTS.md` CLD5/CLGOV; ROADMAP Phase 81; CONTEXT D81-01..10; `76-REVIEW.md` IN-07; 76-05-SUMMARY (id rationale); 78-CONTEXT D78-10
- Project memory notes named in the brief (classifier, byte-pin, crash-matrix, rule-c, phase-81)

### Not verified
- Behaviour of GI-05, IN-01, GI-02 and the new detector against the real store (no real-store test was run; the brief forbids it outside the ruled places).

## Metadata

**Confidence breakdown:**
- Code sites and target shapes: HIGH (read directly)
- Existing-test collisions: HIGH (read directly; two of them contradict ruled FIX text and need the developer)
- Real-data safety of GI-05/IN-01/GI-02/detector: MEDIUM-LOW until the probe runs
- Pitfalls: HIGH

**Research date:** 2026-12-09
**Valid until:** until any demo5 src/test file or the schema changes (the research is HEAD-bound; line numbers shift after 81-01)
