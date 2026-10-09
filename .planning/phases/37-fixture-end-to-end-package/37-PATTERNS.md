# Phase 37: Fixture End-to-End Package - Pattern Map

**Mapped:** 2026-10-09
**Files analyzed:** 22 new or modified (file names are planner discretion; the names below are placeholders)
**Analogs found:** 20 / 22 (two have only a partial analog, listed under No Analog Found)

Rulings applied: R37-P1 (two src modules, 50 -> 52), R37-P2 (opening plan is read-only), R37-P3 (empty
citation lists), R37-P4 (clean fixture 013/042 authored to ruled values, fourth limitation code).

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo3_fixture_run.py` (entry) | service/entry | batch (fixture dir -> acquire -> collect -> evaluate -> seal) | `src/hayes_verify/demo1a_run_entrypoint.py` `_run_pipeline` + `demo1a_assessment_package_writer.seal_package` | role-match |
| `src/hayes_verify/<launcher>.py` (outside `demo2_`/`demo3_`/`demo1a_`) | entry / CLI | request-response (argv -> applicability -> entry) | `demo1a_run_entrypoint.main` (`:919-1039`, `_applicability_records_for` `:898-916`) | role-match |
| `docs/demo3/<package>.schema.json` | schema (closed) | transform | `tests/demo3_evaluator_output_builder.py` `build_evaluator_output_schema` (`live_result` variant) | exact |
| `docs/demo3/<seam artifact>.schema.json` | schema (closed) | transform | same builder, `fixture_result` variant with `_const(TEST_ONLY_SEAM)` | exact |
| `docs/demo3/<package>.json`, `<seam artifact>.json` (goldens) | record | file-I/O | `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` (golden-equals-builder-output) | role-match |
| `docs/demo3/<comparison>.json`, `.schema.json`, `.md` | record + schema + view | transform | `tests/demo3_post_criteria_builder.py` (record, schema, renderer, `markdown_problems`) | exact |
| `tests/demo3_run_fixtures/clean/`, `.../mismatch/` | fixture data | file-I/O | `tests/demo3_fixture_content.py` `CLEAN_CONTENT` / `MISMATCH_CONTENT` + `tests/demo2_fixture_corpus.py` | role-match |
| `tests/demo3_fixture_run_builder.py` | builder (schemas, goldens, corpus digest) | transform | `tests/demo3_evaluator_output_builder.py` + `demo3_post_criteria_builder.py` | exact |
| `tests/demo3_fixture_run_comparison_builder.py` | builder (matrix fn, record, schema, view) | transform | `tests/demo3_post_criteria_builder.py` | exact |
| `tests/test_demo3_fixture_run_end_to_end.py` | test | batch | `tests/test_demo3_expected_counts_post_criteria.py` | role-match |
| `tests/test_demo3_fixture_run_replay.py` | test (child process) | request-response | `tests/test_demo1a_run_entrypoint.py:1087-1130` | exact |
| `tests/test_demo3_fixture_run_schemas.py` | test | transform | `tests/test_demo3_expected_counts_post_criteria.py:211-315` | exact |
| `tests/test_demo3_fixture_run_slot_check.py` (disarm leg) | test | transform | `tests/test_demo3_chain_load_bearing.py:54-80` | exact |
| `tests/test_demo3_fixture_run_confinement.py` (seam reach, closure) | test | static analysis | `tests/test_demo3_seam_isolation.py` | exact |
| `tests/test_demo3_fixture_run_comparison.py` | test | transform | `tests/test_demo3_expected_counts_post_criteria.py` | role-match |
| `tests/test_demo3_fixture_run_hygiene.py` | test | static analysis | `tests/test_demo3_layer_hygiene.py`, `test_demo3_w1_reach.py`, `test_demo2_fixture_sweep.py` | role-match |
| `tests/suite_shards.json` (edit) | config | n/a | commit `493273afa2`, `de0e3e44f2` (one inserted row) | exact |
| `tests/test_demo1a_profile_boundaries.py` (edit, R37-P1) | test pin | n/a | commit `493273afa2` (R36-P2 bump) | exact |

## Pattern Assignments

### `src/hayes_verify/demo3_fixture_run.py` (entry, batch)

**Analogs:** `demo1a_run_entrypoint.py` (pipeline shape), `demo1a_assessment_package_writer.py` (confinement and atomic write), `tests/demo3_fixture_content.py::build_case` (the exact wiring of the six providers).

**Imports/closure rule.** The module must import only `demo2_evidence_acquisition`, `demo2_supplied_artifact_seam`, `demo3_control_collectors`, `demo3_control_evaluators`, `aa4_run_record_sink`, the writer helpers, `jsonschema`, and stdlib `hashlib, json, os, pathlib`. It must not import `demo1a_applicability_resolution`, `demo1a_git_reader`, `demo1a_run_entrypoint` or any `demo1a_profile_*` (they reach `subprocess`; `test_demo2_layer_confinement.py:31-37`). Style of imports (`demo1a_run_entrypoint.py:108-131`):
```python
from __future__ import annotations
...
from hayes_verify import demo1a_assessment_package_writer as writer
from hayes_verify import demo1a_contracts as contracts
```
Spell the marker only by attribute: `evaluators.TEST_ONLY_SEAM` / `evaluators.EMS_AUTHORITY`. The literal `TEST_ONLY_SEAM` as a string constant anywhere in src but the evaluators fails `marker_problems` (`test_demo3_seam_isolation.py:238-262`). The word `tests` as a string constant inside any `demo3_*` module fails `name_spelling_problems` (`:179-191`). Do not spell any outcome token or `CONTROL_OUTCOMES` (SEC-23-01 routing-exemption set, `test_demo1a_profile_boundaries.py:547-559`, pinned at 10, `:1052-1053`). Do not spell the five Phase 15 discovery tokens (`test_demo2_layer_confinement.py:55-61`). No bare `assert` in demo3 src (module-surface test bans it); refuse with a named code instead.

**Provider wiring to copy** (from `tests/demo3_fixture_content.py`, but rebuilt from on-disk data because src cannot import `tests`):

Acquisition profile derived from design rows (`:333-339`):
```python
def _profile() -> dict:
    return {
        "controls": [
            {"control_id": row["control_id"], "evidence_source_classes": [row["evidence_class"]]}
            for row in DESIGN_ROWS
        ]
    }
```
Target stub (`:342-343`): `{"refusal": None, "repository_name": "owner/repo", "commit_sha": COMMIT}`.
Plain-class record shape (`:322-330`) and envelopes (`:375-394`):
```python
{"evidence_record_id": record_id, "evidence_source_class": cls,
 "source": f"fixture:synthetic/{slot_id.lower()}/{record_id}",
 "acquisition_method": "FIXTURE_PUBLISHED_REPLY",
 "recorded_at_utc": "2026-10-05T00:00:00Z",   # Phase 37: fixture-supplied, no clock
 "content_sha256": hashlib.sha256(content).hexdigest()}
# repository class envelope:  {"records": records, "missing_paths": (), "read_error": None, "commit_sha": COMMIT}
# platform class envelope:    {"records": records, "read_error": None}
```
Call and observed-content map (`:445-470`):
```python
output = acquisition.acquire_six_class_evidence(profile_provider=..., target_provider=...,
    repository_evidence_provider=..., ..., minimum_counts=counts)   # eight zero-arg seams
observed = {record_id: {"slot_id": slot_id, "content": data} ...}
```
Then `collectors.collect_every_control(output, observed)` and `evaluators.evaluate_every_control(bundles, applicability_records, criteria)`; refuse when `acquisition.observation_binding_problems(output)` is non-empty (`demo2_evidence_acquisition.py:1078`) or the wrapper count is not 21.

Supplied classes: use `SuppliedArtifactSeam` built from the four recorded sidecars, as `tests/demo2_fixture_corpus.py:69-86`:
```python
sidecar_doc = sidecar(cls)
row = design_row(sidecar_doc["control_id"])
arguments = {"evidence_source_class": ..., "slot_id": ..., "artifact_bytes": ...,
  "supplied_digest": ..., "provenance": dict(...), "evidence_record_id": ..., "recorded_at_utc": ...,
  "source": ..., "ems_facts": dict(row["ems_facts"]),
  "premise_codes": tuple(item["code"] for item in row["disclosures"])}
return SuppliedArtifactSeam(**arguments)
```
The entry reads `ems_facts` and `premise_codes` from `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`.

**Slot-naming check (D37-06).** Re-implement the public predicate from `CONTROL_SLOTS`; do not import private `_slot_is_bound`. Source to mirror, `demo3_control_collectors.py:441-457`:
```python
source = record.get("source")
if not isinstance(source, str) or not source.startswith(_SOURCE_PREFIX):  # "fixture:"
    return False
segments = {segment.lower() for segment in source[len(_SOURCE_PREFIX) :].split("/")}
named_slots = {design for design in _DESIGN_SLOT_IDS if design.lower() in segments}
return named_slots == {slot_id}
```
Applies to repository and platform classes only; supplied classes bind through the class entry's `slot_id`.

**Document kind from stamps.** All `EMS_AUTHORITY` -> package schema; all seam -> seam schema; mixed or absent -> named refusal. One code path.

**Sealing (Q2).** `seal_package` cannot be used (it first calls `demo1a_contracts.assessment_package_problems`, `writer:387-389`, and would raise `PACKAGE_SCHEMA_INVALID`). Copy its order but swap the validator, and reuse the byte helpers by name:
```python
# demo1a_assessment_package_writer.py:391-412 (shape to copy)
target = _confined_target(segments, root=root)          # :205
normalised_root = _normalised(root)
already_sealed = target.exists()
...
data = serialize_record(document).encode("utf-8")        # aa4_run_record_sink.py:101, indent=2, sort_keys, "\n"
residue = _atomic_write_bytes(data, output_path=target, root=normalised_root)   # :327
```
Validate with `Draft202012Validator(new_schema)` before touching the filesystem. Return value (path, sha256, byte count) stays out of the file. Add a signature-pin test over the two underscore helpers (inspect parameters plus one `tmp_path` round-trip). Refusal type to reuse: `writer.PackageSealRefusedError(code, detail)` (`:63-70`); new codes are the entry's own.

**Output confinement (D37-12).** The writer only confines inside the given root. Add in the entry a refusal for an out-dir under the repository `evidence/` or `generated/` or a link; the link logic to copy is `demo1a_run_entrypoint.py:166-200` (`_WINDOWS_MOUNT_POINT_TAG = 0xA0000003`, `_require_unlinked_output_root`, lexical containment in `_run_root_segments` `:147-163`: `candidate != root and root not in candidate.parents`). Do not let any refusal `detail` carry an absolute path into a sealed document (replay drift).

**No volatile fields (D37-09).** No clock, no run id, no root. Contrast `demo1a_run_entrypoint.py:300` `packages_agree_except_volatile` and `default_clock` `:329`, both of which Phase 37 must not use.

---

### `src/hayes_verify/<launcher>.py` (CLI, request-response)

**Analog:** `demo1a_run_entrypoint.main` (`:919-1039`).

Argparse and ems-root default to copy (`:928-958`):
```python
parser = argparse.ArgumentParser(description="...")
parser.add_argument("--ems-repository-root", default=None, help="... defaults to the sibling 'ems' directory ...")
args = parser.parse_args(argv)
ems_repository_root = (Path(args.ems_repository_root) if args.ems_repository_root is not None
                       else REPOSITORY_ROOT.parent / "ems")
```
Entry-point tail (`:1038-1039`): `if __name__ == "__main__": raise SystemExit(main())`. Binary stdout write for byte exactness, `:1018-1021`: `sys.stdout.buffer.write(data)`. Refusal marker to stderr as one `json.dumps(marker, sort_keys=True)` line, `:1026-1034`.

Applicability resolution (pattern, `demo1a_run_entrypoint.py:913-916`; per-control form is what the pre-registrations name, `tests/demo3_design_gate.py:287-297`): `applicability_resolution.resolve_control_applicability(control_id, ems_commit=CONFIRMED_EMS_PIN, ems_repository_root=..., target_classification=None)` for the 21 design-record ids, then stamp as `tests/demo3_applicability_seam.py:34-42` does:
```python
stamped[control_id] = dict(record, applicability_source=EMS_AUTHORITY)   # adds one key, nothing else
```
(use `evaluators.EMS_AUTHORITY` by attribute; the launcher is inside the rglob marker sweep). The launcher accepts only `--fixture-dir`, `--out-dir`, `--ems-repository-root`; no applicability argument. Run as `./.venv/Scripts/python.exe -m hayes_verify.<launcher> ...`.

It is outside both closure sweeps (not `demo2_*`/`demo3_*`) but inside `SRC.rglob("*.py")` name and marker sweeps. Add its closure to the seam sweep through the importable `seam_reach_problems` in a new test; do not edit the existing test.

---

### `tests/demo3_fixture_run_builder.py` and `docs/demo3/<package|seam>.schema.json` (schema builder, transform)

**Analog:** `tests/demo3_evaluator_output_builder.py`.

Reuse by import: `frozen_copy_defs()` (`:99-114`), `_closed`, `_const`, `_enum`, `_nullable`, `_guarded_text` (`:128-155`), `variant_schema`, `schema_without_frozen_copies` (`:120-125`), `CAP_BASIS`/`STRUCTURAL_ONLY_FIELDS` (`:50-58`).

Package per-result definition is the `live_result` variant; the seam artifact uses a stricter one. Lines 191-219:
```python
def _result_variant(source_schema: dict) -> dict:
    variant = _closed({"control_id": ..., "control_result": ..., "unresolved_condition": ...,
        "applicability_source": source_schema, "mismatch_detail": ..., "input_problem": ...})
    variant["allOf"] = [_stamp_rule()]
    return variant
defs[FIXTURE_VARIANT] = _result_variant(_nullable(_enum(tuple(evaluators.APPLICABILITY_SOURCES))))
defs[LIVE_VARIANT]    = _result_variant(_nullable(_const(evaluators.EMS_AUTHORITY)))
```
Package: 21 results each `$ref live_result` (refuses `TEST_ONLY_SEAM` structurally, T-36-48/T-36-89). Seam artifact: per-result `applicability_source` `_const(evaluators.TEST_ONLY_SEAM)` required non-null, plus const record kind and const test-only statement (D37-03).

Closed-root pattern from the post-criteria builder (`:173-179`, `:272-352`): `_object(properties)` sets `additionalProperties False`, `required == sorted(properties)`; const text helper `_path(value) -> {"const": value, "type": "string"}`; `controls` array uses `minItems/maxItems 21` plus `allOf[{"prefixItems": [{"properties":{"control_id":{"const":cid}}} ...]}]` to pin the order; `$id` and `$schema` added last.

Traps (from `tests/demo3_schema_checks.py`): `NAME_SHAPE` (`:49-52`) rejects property names containing `score|grade|rating|percent|pct|ratio|rate|compli|certif|verdict|summary|tally` (use `statement`, not `summary`); `$id` must not contain `result` or `evidence` (`DISCOVERY_ID_TOKENS`, `:54`), so use `.../demo3/fixture_run_package.schema.json`. Every string node needs `const|enum|pattern` (`unconstrained_string_pointers`, `:127`). Digests use `^[0-9a-f]{64}$`, commits `^[0-9a-f]{40}$` (`MEASURED_PATTERNS`, `:29-33`); each new string cap cites `FIELD_LENGTH_MEASUREMENT.json` via a `MEASURED:<source>:<field>` or `NO_REAL_EXEMPLAR:<kind>` entry (`:35-47`).

D37-08 bindings block (copy shape from `build_post_criteria_counts`, `demo3_post_criteria_builder.py:102-127`): `design_record {path, sha256}`, `design_ruling_record {path, sha256, ruling_commit}`, `criteria_record {path, sha256, ruling_commit}`, `applicability_basis {ems_pin, authority_path, authority_blob, resolver}`, plus corpus digest and a const fixture statement.

Writer idiom (`demo3_evaluator_output_builder.py:229-230`, `demo3_post_criteria_builder.py` `write_outputs`): `path.write_bytes(canonical_text(doc).encode("utf-8"))`, LF only via `checks.canonical_text` (`demo3_schema_checks.py:61-62`).

---

### `tests/demo3_fixture_run_comparison_builder.py` and the comparison record, schema, `.md` (builder + renderer)

**Analog:** `tests/demo3_post_criteria_builder.py`.

Copy: constants block (`:28-66`: `RECORD_RELATIVE_PATH`, `SCHEMA_RELATIVE_PATH`, `VIEW_RELATIVE_PATH`, `SCHEMA_ID`, statement constants as `Final[str]`); `build_*` as a pure function over inputs read from committed files (`build_inputs()` `:147-165` reads bytes, hashes them with `_sha256`); `_state_schema` if/then/else coupling of value to reason (`:211-222`); `_counts_coupling` anyOf over 0..21 (`:237-258`); `REASON_VOCABULARY` derived from enforced constants, never retyped (`:193-204`); renderer `_table` and `render_*_markdown` (`:360-399+`), a function of `record` alone; `markdown_problems(view, record)`.

Matrix function (D37-13, one function, tested): reads only the two committed documents. Mapping verified by research against the pre-registration with 0 differences: seam document, result outcome in the evaluated set -> `fixture_evaluable` true, reason `FIXTURE_EVALUABLE_UNDER_RULING`, else reason is `rationale.condition_codes[0]`; package document, `live_reachable` true only if `EVALUATOR_NOT_INVOKED` absent from the codes and source is `EMS_AUTHORITY`, else reason is the code after `EVALUATOR_NOT_INVOKED`. Keep this in `tests/` so no new src module spells an outcome token (the evaluated-set constant is spelled in `test_demo3_expected_counts_post_criteria.py:32`: `EVALUATED = ("PASS", "FAIL", "HUMAN_REVIEW_REQUIRED")`).

AGREE/DIFFER marks per control against both `EXPECTED_COUNTS.json` and `EXPECTED_COUNTS_POST_CRITERIA.json` (row shape `{"control_id", "fixture_evaluable": {"reason","value"}, "live_reachable": {"reason","value"}}`). A DIFFER against the post-criteria record is a D37-14 stop; the Phase 34 fixture 0 -> 16 difference is expected and reported without stopping.

---

### Test files: schema battery (`test_demo3_fixture_run_schemas.py`, comparison tests)

**Analog:** `tests/test_demo3_expected_counts_post_criteria.py:211-315`.

Closed-schema battery to copy line for line, per new schema (`:211-237`):
```python
Draft202012Validator.check_schema(schema)
assert _errors(schema, record) == []
assert schema == pb.build_post_criteria_schema(record)
assert pb.SCHEMA_PATH.read_bytes() == checks.canonical_text(schema).encode("utf-8")
assert checks.open_object_problems(schema) == []
assert checks.unconstrained_string_pointers(schema) == []
assert checks.name_shape_problems(schema) == []
assert checks.discovery_id_problems(schema) == []
measurement = json.loads(m.MEASUREMENT_PATH.read_bytes())
assert checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=measurement) == []
capped = copy.deepcopy(schema)
capped["properties"]["criteria_record"]["properties"]["ruling_commit"]["pattern"] = r"^[0-9a-f]{64}$"
assert checks.cap_problems(capped, cap_basis=CAP_BASIS, measurement=measurement)   # negative control
```
Every-object-level undeclared-key rejection (`:240-248`) using `checks.dict_node_paths` and `checks.inject_at`. Incoherent-record table (`:272-315`) as the model for the "each schema rejects the other's document, both directions" test (D37-03): in-memory `copy.deepcopy` mutation with `_errors(schema, doc) != []` per labelled row. Statement-const check (`:170-177`). View check (`:318-328`): committed view equals renderer, no `\r`, `markdown_problems` returns a problem after an appended word and after an appended line. Rebuild equality with a flipped-field negative control (`:100-110`).

Schema-weakening REDs are done in memory only (R36-E7); never edit a schema file on disk.

Digest/commit recompute tests (D37-08) follow `test_post_criteria_counts_bind_to_the_criteria_ruling_commit` (`:80-97`) and `test_the_phase_34_counts_are_byte_unchanged` (`:141-150`): `hashlib.sha256(path.read_bytes()).hexdigest()`, `reader.is_ancestor(commit, head, repository_root=...)`, `blob_at_commit`. The SC1 byte-unchanged test pins `schemas/demo1a_assessment_package.schema.json` sha256 `a83d07fa51b3f00e...` and `schemas/demo1b_live_assessment_package.schema.json` sha256 `376e1d37cdce642e...`.

---

### `tests/test_demo3_fixture_run_replay.py` (child process, request-response)

**Analog:** `tests/test_demo1a_run_entrypoint.py:1087-1141`.

```python
completed = subprocess.run(
    [sys.executable, "-m", "hayes_verify.demo1a_run_entrypoint", *argv],
    cwd=REPO_ROOT, capture_output=True, check=False, timeout=600)   # no text=True: raw bytes
assert completed.returncode == entrypoint.EXIT_OK, completed.stderr
...
assert completed.stdout == sealed_bytes, measurement
assert b"\r" not in completed.stdout, measurement
```
`sys.executable` is the venv interpreter because pytest was launched from it. Differences for Phase 37: always pass `--out-dir` under `tmp_path` (the analog writes to the real `evidence/` and needs a `finally` cleanup, `:1099-1141`; do not repeat that, `tests/test_aa4_run_record_sink.py:127` asserts `evidence/` does not exist). Second run goes to a different empty directory (`PACKAGE_ALREADY_SEALED` otherwise). Compare raw file bytes and sha256. Keep two children per document; share the clean-fixture run through a module-scoped fixture.

Replay byte-compare idiom from `tests/test_demo1b_live_package_replay.py` (`package_bytes_equal` = digest of replayed bytes equals digest of sealed bytes, `:671`) is a weaker model; prefer the demo1a form above plus raw `==` on bytes.

---

### `tests/test_demo3_fixture_run_slot_check.py` and every new check: disarm and restore leg

**Analog:** `tests/test_demo3_chain_load_bearing.py:54-80` (load-bearing leg) and `:120-134` (a disarm is a rebinding, never an import failure).

```python
def test_the_check_is_load_bearing(monkeypatch, chain, code, predicate_name, driver, follow_on):
    assert callable(getattr(evaluators, predicate_name)), predicate_name
    before = driver()
    assert dm.outcome_of(before) == evaluators.STOP_OUTCOME, before
    assert dm.position_of(before) == code, (dm.codes_of(before), code)

    monkeypatch.setattr(evaluators, predicate_name, dm.neutralised)   # disarm: rebind to a stub
    after = driver()
    follow_on(after)                                                   # pre-registered follow-on

    monkeypatch.undo()                                                 # restore
    restored = driver()
    assert (dm.outcome_of(restored), dm.codes_of(restored)) == (dm.outcome_of(before), dm.codes_of(before))
```
Apply to: the slot-naming refusal (drive a planted zero-slot, two-slot and wrong-slot `source`; disarm by rebinding the entry's predicate attribute; the entry no longer refuses while the collector still marks `SLOT_RECORD_MISMATCH`; undo; refusal returns), the out-dir confinement refusals (`evidence/`, `generated/`, link, outside root), the stamp-kind refusal, and the observation-binding refusal. Add a table-completeness test like `test_every_chain_position_has_exactly_one_load_bearing_leg` (`:83-99`) with negative controls (a duplicated and a missing leg are reported). Never use a moved module or an ImportError as the RED.

Helper pattern for spies when needed: `monkeypatch.context()` with `patch.setattr(collectors.json, "loads", spy)` (`test_demo3_pregate_refusals.py:444-460`).

---

### `tests/test_demo3_fixture_run_confinement.py` (static closure and marker sweeps)

**Analog:** `tests/test_demo3_seam_isolation.py`.

Import and reuse, additively, `seam_reach_problems`, `name_spelling_problems`, `marker_problems`, `TEST_ONLY_TOPS`, `TRANSITIVE_WIDENING` (`:40-74`, `:179-191`, `:238-262`). Entry module is swept automatically by `demo3_modules()` (`SRC.glob("demo3_*.py")`, `:77-78`); the launcher needs an explicit `[(SRC/"<launcher>.py", "hayes_verify.<launcher>")]` pass. Planted controls build fragment-joined text so the test file never spells an import contiguously (`IMP = "im" + "port "`, `:87-103`) and fire via `_plant(tmp_path, text, name)` (`:81-84`); `MARKER = "TEST_ONLY_" + "SEAM"` (`:53`). `import_closure` comes from `test_aa4_launcher_purity` (`:31`); D35-15 forbidden tops and dynamic calls are in `test_demo2_layer_confinement.py:31-37`; its `network_reach_problems` (`:65-76`) is importable.

---

### `tests/demo3_run_fixtures/clean/` and `.../mismatch/` (fixture data)

**Analogs:** `tests/demo3_fixture_content.py` (`CLEAN_CONTENT` `:126-161`, `MISMATCH_CONTENT` `:163-214`), `tests/demo2_fixture_corpus.py`, the four recorded supplied sidecars in `tests/fixtures/demo2/{service,organizational,application,ems}/`.

Place outside `tests/fixtures/` (census pin `EXPECTED_CENSUS = {"json_files": 34, "ems_class_fixture_files": 2}`, `test_demo2_fixture_sweep.py:29,93,136-137`). Do not copy `CLEAN_CONTENT` bytes for 013 and 042: they carry `SYNTHETIC_ONLY_*` strings (`:136`, `:155-157`: `sc.SYNTHETIC_ONLY_TAG_PATTERN`, `sc.SYNTHETIC_ONLY_SCANNER_TOKEN`), which the docs-wide sweep refuses. R37-P4: author 013 to tag include `refs/tags/*` (same `_rulesets_bytes` shape, `:107-121`) and 042 to contain `checkov` in the workflow text (`_WORKFLOW_TEXT + "    steps:\n      - run: checkov\n"`, `:124`, `:155-157`).

Mismatch content mirrors `MISMATCH_CONTENT` (e.g. 009 `{"enforce_admins": {"enabled": False}}`, `:164`), well-formed but non-conforming, chosen with ruled values so it reaches `FAIL`; it must not enter the counts.

Line-ending-robust storage (research Q4, inference): hold each repository/platform content as a string inside one JSON manifest and compute the corpus digest from the canonical re-serialisation plus the four artifact digests, not from raw file bytes. `.gitattributes` and `.gitignore` are pinned; do not edit.

Reuse `fixture_sweep_problems(root)` (importable from `test_demo2_fixture_sweep.py`) on the new root, and `hayes_ems_value_problems` from `tests/demo3_w1_builder.py:86-101` plus a `SYNTHETIC_ONLY_` byte sweep (`test_demo3_layer_hygiene.py:136-140`).

---

### `tests/test_demo3_fixture_run_hygiene.py` (static sweep)

**Analogs:** `tests/test_demo3_layer_hygiene.py` (hard-coded 34-file and 9-file lists, `:104-117`; do not edit), `tests/test_demo3_w1_reach.py:113-118`, `tests/test_demo3_synthetic_criteria_sweep.py:50-56`. Write a new sibling that sweeps only the Phase 37 files for discovery tokens (`test_demo2_layer_confinement.py:55-62`: built from fragments), the bare banned word (`BARE_WORD = re.compile(r"(?i)\b" + "sup" + "ported" + r"\b")`), Hayes EMS value patterns, `SYNTHETIC_ONLY_`, and aggregate-score/compliance wording on the new `.json`, `.md` and schemas (D37-15).

---

### `tests/suite_shards.json` (edit)

**Analog:** commits `493273afa2` (36-02: `tests/suite_shards.json | 1 +`) and `de0e3e44f2` (36-19):
```diff
         "tests/test_demo3_chain_load_bearing.py",
+        "tests/test_demo3_close_refusals.py",
         "tests/test_demo3_comparison_kinds.py",
```
One inserted row per new `test_*.py`, alphabetical within the shard, `collected` and `unsharded_collected` left alone in both precedents (the partition test checks the sum and an AST lower bound: `test_suite_shard_partition.py:181-194`; the research's "bump collected" is not what the precedents did, so the planner should treat a bump as optional and verify with `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`). Place all new rows in shard-1 (the research's recommendation; shortest). Helper modules without a `test_` prefix need no row. Land each row in the same commit as its test module (`test_every_test_file_is_assigned_to_exactly_one_shard`, `:338`).

---

### `tests/test_demo1a_profile_boundaries.py` (R37-P1 edit)

**Analog:** commit `493273afa2` (R36-P2). Current text, `:1090-1121`:
```python
    Phase 36 (R36-P2, developer selection 2026-10-07, '3 modules: 47→50, 9→10 (Recommended)'):
    ... taking the count from 47 to 50."""
    new_since_phase_23 = frozenset({ ..., "demo3_control_evaluators.py", })
    assert len(outside) == 50
    assert len(outside - new_since_phase_23) == 35
```
Edit exactly: append a `Phase 37 (R37-P1, developer selection 2026-10-09, 'Pre-register 2, 50 -> 52 (Recommended)')` paragraph to the docstring, add the two module file names to `new_since_phase_23`, change `== 50` to `== 52`. `== 35` is unchanged. Each bump lands in the same commit as its module (entry first, 50 -> 51 is not authorised as a separate state by R37-P1's text, so land both modules and the single bump together or bump per module in sequence; the ruling says "each bump in the same commit as its module"). Do not touch `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` (`:547-559`, count 10); keeping outcome tokens out of the new src modules is what avoids that second edit.

---

## Shared Patterns

### Canonical bytes and LF only
**Source:** `src/hayes_verify/aa4_run_record_sink.py:101-109`; `tests/demo3_schema_checks.py:61-62`
```python
def serialize_record(record: dict) -> str:
    return json.dumps(record, indent=2, sort_keys=True) + "\n"
```
**Apply to:** the entry (sealed files), every builder (`canonical_text`), every golden and record. Assert `b"\r" not in raw` as the Phase 36 tests do.

### Committed file equals builder output
**Source:** `tests/test_demo3_expected_counts_post_criteria.py:100-110`
**Apply to:** package, seam artifact (run entry into `tmp_path`, compare to committed bytes, D37-11), comparison record, three schemas, `.md` view.

### Closed schema checks
**Source:** `tests/demo3_schema_checks.py` (`open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems`, `discovery_id_problems`, `cap_problems`)
**Apply to:** all three new schemas.

### Seam isolation and pin avoidance (what src may not spell)
**Source:** `tests/test_demo3_seam_isolation.py`, `tests/test_demo2_layer_confinement.py`, `tests/test_demo1a_profile_boundaries.py:547-559`
**Apply to:** both new src modules. No `subprocess`/network tops in the `demo3_*` closure, no marker literal, no `tests` string constant in a `demo3_*` module, no outcome token or `CONTROL_OUTCOMES` name, no profile-approval path token (`_approved_path_consumption_offences`), no discovery token.

### Disarm and restore
**Source:** `tests/test_demo3_chain_load_bearing.py:54-80`
**Apply to:** every named check in the threat model (CLAUDE.md rule: a `mitigate` row names its enforcing test).

### Background, interpreter, and lint discipline
**Source:** CLAUDE.md, project memory. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>`; never `--basetemp`; lint only edited files; run `tests/test_lint_line_length_regression.py` after lint; run all `tests/test_demo0_*.py` in the background after the first src module lands.

## No Analog Found

| File / need | Role | Data Flow | Reason |
|---|---|---|---|
| Real-authority launcher in a non-`demo3_*` module that stamps `EMS_AUTHORITY` | CLI | request-response | Only partial analogs: `demo1a_run_entrypoint.main` (argparse, ems-root default) and `tests/demo3_applicability_seam.ems_authority_records` (stamp). No existing src module stamps an applicability source. |
| Fresh-process replay for a package with no volatile fields | test | request-response | Closest is `test_demo1a_run_entrypoint.py:1087-1130`, which compares stdout to the sealed file within one run; no existing test runs a second process into a different directory and compares raw bytes of two sealed files. Compose from the child-process idiom plus raw `read_bytes` equality. |

R37-P3: no analog is needed for the "empty citation lists" field; the schema simply admits what `control_result.evidence_citations` gives (`[]` for an unresolved wrapper) and a named test pins the 21 empty lists under real authority.

## Metadata

**Analog search scope:** `src/hayes_verify/`, `tests/` (demo1a, demo1b, demo2, demo3 families), `tests/suite_shards.json`, commits `493273afa2` and `de0e3e44f2`, the three Phase 37 planning documents.
**Files read:** 17 (plus three Phase 37 documents).
**Pattern extraction date:** 2026-10-09.
