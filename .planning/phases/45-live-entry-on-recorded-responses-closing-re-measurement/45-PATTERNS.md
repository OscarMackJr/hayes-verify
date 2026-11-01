# Phase 45: Live Entry on Recorded Responses & Closing Re-measurement - Pattern Map

**Mapped:** 2026-10-31
**Files analyzed:** 17 (1 new src module, 1 new stage-1 test driver, 3 new test files, 1 new judge, 5 edited src modules, 1 edited schema, 1 edited script, 4 edited gate/gov tests)
**Analogs found:** 17 / 17 (the stage-1 driver and the origin index are composites). Line numbers are at the working tree on 2026-10-31 (HEAD `f4adad6624`). Re-read before hardcoding any line number in a plan task (research doc rule: planning-doc edits must be line-neutral).

Binding inputs: D45-01..D45-12 (`45-CONTEXT.md`), R45-01..R45-03 (`45-RULINGS-PLAN.md`; R45-03 keeps the D45-06 corpus and requires it to be disclosed as Phase 30 synthetic), and the Open Questions of `45-RESEARCH.md` (Q1 materialisation, Q2 package binding, Q3 refusal codes, Q4 one response per slot, Q5 `--fixture-dir` stays required). Nothing below decides an Open Question; each pattern is shaped so either answer fits.

**R45-03 disclosure (applies to every file that names the corpus).** `tests/fixtures/demo1b/transport/recorded_responses.json` is synthetic, authored in Phase 30 (repo id 999999999, README text "Synthetic fixture content for Phase 30; never a live capture"). Origin label `RETAINED_GITHUB_RESPONSE` means "came through the transport seam from the recorded corpus", never "came from GitHub". Every docstring, origin-index comment and judge statement that mentions the corpus must say so.

---

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/run_service_retained.py` (NEW) | pure service core (read, verify, index, materialise) | file-I/O read-only + transform | `run_service_recovery.py` (pure module shape, docstring contract) + `demo1b_retained_response_replay_provider.py` (set reader) | role-match (reader logic reimplemented, not imported) |
| `src/hayes_verify/run_service_entry.py` (EDIT: seams, `_seal`, `run` chain, parser, `main`) | orchestrator / CLI | request-response | itself: `_acquire_document :314`, `_rebuild_document :319`, `_parse_arguments :643`, `_run_opened :1269` | exact |
| `src/hayes_verify/run_service_chain.py` (EDIT: `MANIFEST_FIELDS` 12 to 13, `manifest_for`, well-formedness) | pure core | transform | itself `:104-118`, `:176-214` | exact |
| `src/hayes_verify/run_service_store.py` (EDIT: `submit_request` passes the new field) | store | CRUD (write-once) | itself `submit_request` (`fixture_corpus_sha256` pass-through) | exact |
| `src/hayes_verify/run_service_recovery.py` (EDIT: `DRIFT_BINDINGS`, `CAUSE_OF_BINDING`) | pure core | transform | itself `:130-152` | exact |
| `src/hayes_verify/run_service_terminal.py` (EDIT only if Open Q3 resolves to a new reason; default NO edit) | pure core | transform | itself `CAUSED_CODES` / `FIXTURE_ASSEMBLY_REFUSED` | exact |
| `schemas/run_service_manifest.schema.json` (EDIT: add `retained_set_sha256`, required, null or 64-hex) | contract | closed single record | itself (`fixture_corpus_sha256` property + `additionalProperties: false`) | exact |
| `tests/run_service_retained_stage1.py` (NEW, test-only driver) | test helper | event-driven read + retain | `tests/demo1b_recorded_github.py` (`RecordedOpener`) + `demo1b_retained_response_writer.RetainingFetch` | composite |
| `tests/test_run_service_retained.py` (NEW) | test | request-response over tmp stores | `tests/test_run_service_resume.py` + `tests/test_run_service_ledger.py` | role-match |
| `tests/test_run_service_retained_gates.py` (NEW) | test (AST/closure gates with planted controls) | static analysis | `tests/test_run_service_gates.py` + `tests/test_run_service_entry_gates.py` | exact |
| `tests/test_suite_shard_phase45_measurement.py` (NEW judge) | test (record judge) | file-I/O + git read | `tests/test_suite_shard_six_measurement.py` | exact |
| `scripts/suite_shard_tools.py` (EDIT: `--phase`) | script | batch | itself `measure-record` (`:517`, `:874-885`) | exact |
| `tests/test_suite_shard_six_tools.py` (EDIT, additive: `--phase` default test) | test | batch | itself `:598-640` | exact |
| `tests/test_run_service_entry_gates.py` (EDIT: `ENTRY_FIRST_PARTY`, `MEASURED_CLOSURE`, `len == 17`) | gate pin | static analysis | itself `:60-91`, `:391` | exact |
| `tests/test_demo1a_profile_boundaries.py` (EDIT: tripwire 59 to 60) | gate pin | static analysis | itself `:1154` + `new_since_phase_23` | exact |
| `tests/suite_shards.json` + `.planning/suite-runtime` estimates (EDIT per new test file) | config | batch | Phase 43/44 per-file shard assignment commits | exact |
| Phase 42-44 tests touched by the 13th field (named list in the research section "The `_seal` / acquisition seams") | test | mixed | themselves | exact |

---

## Pattern Assignments

### `src/hayes_verify/run_service_retained.py` (pure service core, read-only file-I/O)

**Analog 1 (module shape and contract docstring):** `src/hayes_verify/run_service_recovery.py` lines 1-60.

Copy the docstring shape: "What it decides / What it touches / Why by hand / Readings" and the `from __future__ import annotations`, `from typing import Final`, `Final` constants block. State in "What it touches": reads files only through `Path.read_bytes`, no clock, no environment, no module location, no network, no process, no write.

```python
from __future__ import annotations

from typing import Final

from hayes_verify import run_service_lifecycle as lifecycle
```

Imports allowed for the new module (so the closure bump is exactly +1 and `ENTRY_FIRST_PARTY` gains only itself): stdlib `base64`, `hashlib`, `json`, `re`, `pathlib.Path`, `typing`; first-party only modules already in `MEASURED_CLOSURE` (`run_service_chain` for `record_bytes` / `sha256_hex`, `demo3_fixture_run` for `fixture_corpus_sha256` and `serialize_record` if needed). Do NOT import `demo1b_retained_response_replay_provider` or `demo1b_retained_response_writer` (writer imports the transport; the provider is not in the closure and would make it 19).

**Analog 2 (set reader logic to reimplement):** `src/hayes_verify/demo1b_retained_response_replay_provider.py` lines 60-125.

```python
def _record_is_bound_to_its_file(record: object, stem: str) -> bool:
    return (
        isinstance(record, dict)
        and record.get("artifact_id") == stem
        and record.get("body_file") == f"{stem}.body"
    )
...
            served_ids = [record["artifact_id"] for record in self._artifacts]
            if served_ids != [f"RESP-{index:04d}" for index in range(1, len(served_ids) + 1)]:
                raise RetainedSetMalformed("retained set is not contiguous from RESP-0001")
```

Reimplement: list `DIR/retained_responses/RESP-*.json` by an explicit sorted `RESP-nnnn` name loop (no `iterdir()` order dependence, no `.resolve()`), require contiguity from `RESP-0001`, `artifact_id`/`body_file` binding, and a bare-name check so a `..`, separator or link name is refused (ASVS V5 row in research).

**Provenance record field set to verify against** (`demo1b_retained_response_writer.py:143-178`, `retain_response`): `artifact_id, body_byte_count, body_file, body_sha256, error, headers, method, retrieved_at_utc, status, url`. Stored body bytes are the raw response body; `body_sha256 = hashlib.sha256(body).hexdigest()`; json record is `json.dumps(record, indent=2, sort_keys=True) + "\n"`.

**D45-02 two chained equalities (core pattern; from research Code Examples, confirmed against the writer):**
```python
body = (root / "retained_responses" / f"{rid}.body").read_bytes()
assert hashlib.sha256(body).hexdigest() == provenance["body_sha256"]            # equality 1, stored bytes
content = base64.b64decode(json.loads(body)["content"].replace("\n", ""), validate=True)
text = content.decode("utf-8")      # non-UTF-8 -> its own refusal, never coerced
hashlib.sha256(text.encode("utf-8")).hexdigest() == record["content_sha256"]    # equality 2
```
`body_sha256` hashes the raw JSON (with base64); `content_sha256` hashes decoded text. Never equate them.

**Deterministic `retained_set_sha256` (Claude's discretion; research Anti-Patterns).** Hash a canonical sorted list of `(relative name, sha256 of bytes)` pairs over bodies, json files, the origin index (and the materialised manifest if Open Q1 is taken as recommended). Reuse the one canonical form: `chain.record_bytes` / `chain.sha256_hex` (`run_service_chain.py`). Pin with a golden-digest test plus one mutation test per file kind.

**Refusal pattern:** do not raise out of the module; return a closed value or raise one typed error that the entry catches once. Follow the entry's rule "catches `Exception` once and never `BaseException`" (`test_the_entry_catches_exception_once_and_never_base_exception`): the new module must contain no `except Exception` handler that the entry gate counts (`len(_exception_handlers(tree)) == 2` in `tests/test_run_service_ledger.py` counts the entry only, but keep the module handler-free anyway).

**Name and token traps (research Pitfall 6, `test_run_service_gates.py:141`):** module text, comments and docstrings must not contain `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`, nor the outcome tokens (`PASS` as a string constant, `CONTROL_OUTCOMES`, `RESOLVED_OUTCOMES`, `UNRESOLVED_OUTCOMES`). Spell origin labels as `RETAINED_GITHUB_RESPONSE` and `FIXTURE_SUPPLIED` only. Do not spell `__file__`, and call no `.resolve()`, `.absolute()`, `os.path.realpath`, `os.path.abspath`, `getcwd` (`MEASURED_LOCATION_READS` / `MEASURED_LOCATION_SITES` pins, 15 sites). Use no `open(...)` (closure `dynamic` must stay `[("hayes_verify.aa4_run_record_sink","open")]`), no `tempfile`, no `os`. Do not use an `aa4_`, `demo1a_`, `demo1b_`, `demo2_` or `demo3_` file prefix (`PINNED_COUNT = 45`, `tests/test_run_service_pins.py`).

---

### `src/hayes_verify/run_service_entry.py` (orchestrator, request-response)

**Analog:** itself. Edits are additive except the two docstrings and one call site.

**Seams to rewrite** (`:314-322`); keep `**arguments` so every existing monkeypatch stand-in stays valid (`tests/test_run_service_ledger.py:558`, `test_run_service_crash_matrix.py:532-533`):
```python
def _acquire_document(**arguments: object) -> object:
    """The counted acquisition seam (D44-16, R44-05); Phase 45 puts the real fetch here."""
    return fixture_run.build_document(**arguments)

def _rebuild_document(**arguments: object) -> object:
    """The uncounted rebuild seam (D44-14, R44-05); Phase 45 puts the retained-response replay
    here."""
    return fixture_run.build_document(**arguments)
```
Rewrite both docstrings (D45-01: no fetch here; stage 2 runs over the retained set). Keep a non-retained branch in each that still calls `fixture_run.build_document`, because `test_the_acquisition_seam_is_the_one_counted_build` (`tests/test_run_service_ledger.py:565-600`) pins exactly `{_acquire_document, _rebuild_document, replay}` as the callers of `build_document`; moving the call out entirely is a non-additive edit to name line by line.

**Three call sites, not two:** `_run_opened` (`:1269`, via `globals()["_acquire_document"]`), `_verified_rebuild` (`:905`, via `_rebuild_document`) and `replay` (`:1527`, direct `fixture_run.build_document(**rebuilding)`). Thread one optional `retained_set_directory=None` through `run` / `_existing_run` / `_run_opened` / `_verified_rebuild` / `replay`.

**Call-time lookup pattern to follow** (`:1269-1273`):
```python
document = globals()["_acquire_document"](
    fixture_directory=fixture_directory,
    applicability_records=applicability_records,
    repository_root=repository_root,
)
```
Every new swappable step (retained verify, materialise, seal check) is looked up the same way via `globals()["name"]` so the in-memory disarm test can replace it.

**Parser (D45-10)** (`:643-669`): current rule `len(arguments) != 2 * len(flags)` with seven flags in a dict literal. New rule: 14 tokens (no retained flag) or 16 tokens (with `--retained-set`), each flag once, a value starting with `--` refused. Add `"--retained-set": "retained_set"` as an optional entry; add `retained_set` to `_PATH_FLAGS` (`:232`) so a relative path is exit 35 (R43-15). Update the docstring "closed hand-written parser of the seven flags" to "seven required flags and one optional".

**`_seal` check (D45-03):** `_seal(*, run_id, manifest, manifest_bytes, terminal_state, reason_code, cause_code, package, now, store_root, repository_root)` (`:510-559`), called through `globals()["_seal"]` at `:1215, :1249, :1276, :1291, :1302, :1311`. Add the check at the SEALED path only: if the recomputed retained binding differs from `manifest["retained_set_sha256"]`, seal FAILED with `SVC_FIXTURE_ASSEMBLY_REFUSED` and a new `cause_code` (Open Q3; `^[A-Z][A-Z0-9_]{2,63}$`, `terminal.py:318-322`). A check that compares the manifest only to itself is vacuous (research); the compared value must come from the package side or a recomputation.

**Error handling pattern to copy** (`:1274-1280` region, R43-26): the refusal from the build is caught as `fixture_run.FixtureRunRefusedError` and sealed through `globals()["_seal"](...)`; new retained refusals follow the same try/except shape and add no new top-level `except Exception` (counted: `len(_exception_handlers(tree)) == 2`, `_run_opened` has 1, `run` 0, `_verified_rebuild` 1 in `tests/test_run_service_ledger.py`).

---

### `src/hayes_verify/run_service_chain.py` + `run_service_store.py` + `run_service_recovery.py` + manifest schema (D45-04)

**Analog:** the existing `fixture_corpus_sha256` threading, field by field.

`run_service_chain.py:104-118` (`MANIFEST_FIELDS`, add `"retained_set_sha256"`, 12 to 13) and `manifest_for` `:176-214`:
```python
def manifest_for(request, authorization, *, hayes_code_commit: str, fixture_corpus_sha256: str) -> dict:
    ...
    if not _matches(request_contract.DIGEST_PATTERN, fixture_corpus_sha256):
        raise ValueError("fixture_corpus_sha256 must be 64 lowercase hex")
    ...
        "fixture_corpus_sha256": fixture_corpus_sha256,
```
Add `retained_set_sha256: str | None = None` (default `None` keeps the ten test call sites in `test_run_service_chain.py`, `_resume_drift` `:834-860` and `_pre_run_applicability_refusal` `:447-484` valid). Validate: `None` or `DIGEST_PATTERN`. The key is always written. Extend `manifest_is_well_formed` (`~:331-369`) with the null-or-64-hex rule.

`run_service_recovery.py:130-152`: append `"retained_set_sha256"` to `DRIFT_BINDINGS` (10 to 11) and `"retained_set_sha256": "RETAINED_SET_SHA256"` to `CAUSE_OF_BINDING`.

`schemas/run_service_manifest.schema.json`: copy the `fixture_corpus_sha256` property block; use `"type": ["string", "null"]` with `"pattern": "^[0-9a-f]{64}$"` (pattern applies to strings only) and add the key to `required`. Keep `"additionalProperties": false` (D41-14).

**Tests that move with these edits (name each in the plan; counts from research):** `tests/test_run_service_chain.py:329` (`len(mutations) == 12 + 1 + 10 + 2 + 1 + 1 + 1 + 1`, becomes 13 and 11 plus a null/64-hex pair), `tests/test_run_service_recovery.py:415-417` (`len(bindings) == 10` becomes 11), and every file that hand-builds a manifest: `test_run_service_chain.py` (13 mentions), `_entry.py` (3), `_entry_sources.py` (7), `_recovery.py` (2), `_replay.py` (2), `_resume.py` (5), `_store.py` (6), `_store_records.py` (2), `_store_sealed.py` (9), `_terminal.py` (1), and `tests/demo3_run_request_packet.py` (2, builder). Any other manifest edit is a new developer stop.

---

### `tests/run_service_retained_stage1.py` (test-only driver, event-driven read and retain)

**Analog:** `tests/demo1b_recorded_github.py` lines 61-135 (`RecordedFetch`, `RecordedOpener`) composed with `RetainingFetch` (`demo1b_retained_response_writer.py:180-198`).

```python
class RetainingFetch:
    def __init__(self, fetch, *, root: Path) -> None: ...
    def __call__(self, url: str):
        response = self._fetch(url)
        artifact_id = f"RESP-{self._next_index:04d}"
        self._next_index += 1
        retain_response(response, artifact_id=artifact_id, root=self._root)
        self.artifact_ids.append(artifact_id)
        return response
```
`RecordedOpener.__call__(request)` reads only `request.get_method()`, `request.full_url`, `request.get_header("Authorization")` and records `(method, url, authorization)` in `self.requests`. Compose (research Code Examples):
```python
opener  = double.RecordedOpener()
fetch   = transport.make_fetch(token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
                               clock=double.fixed_clock, opener=opener)
retained = RetainingFetch(fetch, root=dir_)
transport.read_repository(retained); transport.read_commit(retained, commit_sha=double.COMMIT_SHA)
transport.read_tree(retained, tree_sha=double.TREE_SHA)
transport.read_blob(retained, blob_sha=double.CI_BLOB_SHA)   # once per served slot (Open Q4)
```
This is LIVE-04's "same code path below the opener seam": `make_fetch` runs the real allowlist, token, Request, `classify_response` and typed-read decoding; only the socket call is replaced. The driver also writes the origin index (D45-07) and, if Open Q1 is taken as recommended, `DIR/materialised/manifest.json`. Name: not `demo1b_*` (Pitfall 8). Carry the netblock reproduction line in its docstring: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`. Run `tests/test_demo1b_phase30_governance.py` and `tests/test_demo2_layer_confinement.py` after adding it. Docstring must carry the R45-03 disclosure.

---

### `tests/test_run_service_retained_gates.py` (AST import gates with planted controls)

**Analog 1:** `tests/test_run_service_gates.py` (whole file; docstring lines 1-14 for the contract) and `tests/test_run_service_entry_gates.py`.

Imports pattern (`test_run_service_gates.py:16-37`): `import_closure`, `assert_pure` from `test_aa4_launcher_purity`; `network_reach_problems`, `FORBIDDEN_TOPS`, `DISCOVERY_TOKENS` from `test_demo2_layer_confinement`; `first_party_imports` from `test_run_service_chain_gates` (AST, lines 58-80); `first_party_closure_paths`, `environment_variable_reads`, `write_problems` from `test_run_service_entry_gates`. Import helpers, never copy them (`test_the_helpers_are_imported_not_copied`, which pins each helper's `__module__`).

**Planted-control pattern** (`test_run_service_gates.py:111-137`): plant text under `tmp_path`, assembled from string fragments so the gate file is never its own offender:
```python
def _plant(tmp_path: Path, text: str, name: str = "planted_module") -> list[tuple[Path, str]]:
    path = tmp_path / f"{name}.py"
    path.write_bytes(text.encode("utf-8"))
    return [(path, f"planted.{name}")]

@pytest.mark.parametrize(("name", "text", "expected"), _PLANTS, ids=[p[0] for p in _PLANTS])
def test_the_network_sweep_fires_on_planted_violations(tmp_path, name, text, expected):
    planted = _plant(tmp_path, text, name)
    problems = network_reach_problems(planted)
    assert any(expected in problem for problem in problems), (name, problems)
```
Use fragments like `"im" + "port " + "o" + "s\n"` for planted offenders.

**Gates to write here (names from research Validation map):**
- `test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport` (D45-10): AST walk over every `src/hayes_verify/*.py` using the `first_party_imports` shape; the allowed importers are exactly `demo1b_live_platform_evidence_provider`, `demo1b_live_repository_evidence_provider`, `demo1b_live_target_resolution`, `demo1b_retained_response_writer` (today's set; re-measure at plan time). Planted-violation control: a `run_service_*`-named planted file importing the transport must be reported. The positive result asserts the flagged set is empty and that the planted control is non-empty.
- `test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` (D45-03): AST over src for callers of `build_document`; same planted-control shape. Coordinate with `test_the_acquisition_seam_is_the_one_counted_build` so the two do not contradict.
- `test_the_command_flag_set_is_closed_at_eight`, `test_the_request_schema_is_closed_and_has_no_mode`, `test_the_four_unserved_classes_remain_supplied_artifacts` (mode-enumeration trio of D45-10; schema half follows the `additionalProperties: false` pattern).
- Re-assert by name `test_the_transport_digest_is_bound` (`tests/test_demo3_run_request_endpoints.py:156`) and the allowlist pins `test_the_http_verb_allowlist_is_pinned_to_exactly_get` (`tests/test_demo1b_github_transport.py:53`) and `test_only_the_four_ruled_repository_paths_are_admitted` (`:109`) for SC1, without editing them.

**Analog 2 (import-allowlist check with planted reaches):** `tests/test_demo1b_phase30_governance.py:705-735` (`_module_import_problems(source, row)` over per-module allowlist rows, with `test_the_import_allowlist_check_fires_on_planted_reaches` feeding planted sources). Copy that "check function plus planted list" structure for the transport-importer gate if a per-module row is easier than a set equality.

---

### In-memory `test_<rule>_is_load_bearing` disarm (applies to every new rule in `test_run_service_retained.py` and `_gates.py`)

**Rule (CONTEXT Established Patterns, memory "classifier denies on-disk disarm legs"):** the disarm is in memory, held on a second `pytest.MonkeyPatch()`; ImportError never counts as RED; never `with ... as monkeypatch:` (v4.1 consumption sweep, full suite only); the test shows refused, disarmed, restored.

**Analog A, fixture-injected `monkeypatch` three-leg shape:** `tests/test_run_service_resume.py:777-801`:
```python
def test_the_drift_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    # Refused.
    ...
    assert refused["terminal_state"] == "BLOCKED", refused
    # Disarmed: the changed commit is no longer seen and the run continues to its seal.
    monkeypatch.setattr(entry, "_resume_drift", lambda *_arguments, **_keywords: None)
    ...
    assert disarmed["terminal_state"] == "SEALED", disarmed
    # Restored.
    monkeypatch.undo()
    ...
    assert restored["reason_code"] == "SVC_RESUME_INPUT_CHANGED", restored
```
and `tests/test_run_service_ledger.py:601-615` (`(present, disarmed, restored) == (True, False, True)`).

**Analog B, explicit second `pytest.MonkeyPatch()` (use this form when the leg needs its own patch object):** `tests/test_run_service_crash_matrix.py:9439-9444`:
```python
patch = pytest.MonkeyPatch()
try:
    patch.setattr(entry, "_finishable_beside_stray_package", spy)
    return self._module._next(store_root, repository_root, **overrides)
finally:
    patch.undo()
```
Per CONTEXT, the Phase 45 form is: keep the fixture `monkeypatch` for ordinary stubs and hold each disarm on a separate `pytest.MonkeyPatch()` with `try/finally: patch.undo()`.

**Analog C (gate disarm via collapsed helper):** `tests/test_run_service_entry_gates.py:464-487` replaces a gate helper (`module_location_sites`) with a collapsed version through `setitem(globals(), ...)`, shows planted equals clean while disarmed, then undoes and shows the planted differs.

Disarm targets for Phase 45 (each swapped by name through `globals()["..."]` in the entry): the `_seal` retained-binding check (`test_the_seal_retained_binding_check_is_load_bearing`), the stage-2 digest equalities, the target-equality check, the UTF-8 refusal, the `retained_set_sha256` drift entry. A leg that moves the module away and gets ImportError proves nothing (memory: executors substitute ImportError for RED); the disarm must leave the module importable and make the check a no-op.

---

### `tests/test_run_service_retained.py` (request-response over temp stores)

**Analog:** `tests/test_run_service_resume.py` (helpers `_unconsumed`, `_next`, `_sealed_state`, `_assert_resume_blocked`) and `tests/test_run_service_ledger.py` (`_case`, `_run`, `_record_publishes`). Copy the case-builder and assertion helpers by import from those test modules where they are importable; do not copy bodies. Tests to carry (research Validation map): `test_retained_body_digest_equals_stored_bytes`, `test_decoded_content_digest_equals_the_record`, `test_a_planted_record_with_no_retained_response_is_refused` (SC3), `test_a_non_utf8_blob_is_refused_with_its_own_code` (planted `\xff` blob with a correct blob sha, built in memory, because the real corpus is pure ASCII), `test_the_manifest_binds_the_retained_set_digest`, `test_a_package_whose_retained_binding_differs_is_failed`, `test_drift_names_the_retained_set_digest`, retained-run target-equality both ways (URL form `https://github.com/<owner>/<name>` versus `owner/repo` form must be normalised explicitly), a golden `retained_set_sha256` plus one mutation test per file kind, and a sweep over a produced retained set for synthetic token fragments. Crash matrix: add refusal-path rows only (tampered or unreadable set after acceptance seals FAILED); stage 2 adds no write boundary, so `tests/test_run_service_crash_matrix.py` (8.7k lines) is edited additively, if at all.

---

### `tests/test_suite_shard_phase45_measurement.py` (the new judge)

**Analog:** `tests/test_suite_shard_six_measurement.py` (Phase 40 judge). Copy its structure:

Docstring contract (lines 1-22): "What this proves / What this does not prove / Reproduction (never a bare interpreter)", and the statement that the file is in no measured shard run because a test that reads the record cannot be inside the tree the run measured.

Constants and loader (lines 28-60):
```python
ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RECORD_RELATIVE: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-40.json"   # Phase 45: ...-PHASE-45.json
THIS_RELATIVE: Final[str] = "tests/test_suite_shard_six_measurement.py"
MANIFEST_RELATIVE: Final[str] = "tests/suite_shards.json"
TOOLS: Final = runpy.run_path(str(ROOT / "scripts" / "suite_shard_tools.py"))
EXPECTED_FAILED_IDS: Final[tuple[str, ...]] = tuple(TOOLS["EXPECTED_FAILED_IDS"])
# The commit each pass measured, copied from the record as literals: a change is deliberate.
RUN_COMMITS: Final[tuple[str, ...]] = ("0ea7d9c5b20864fd8ddee73b753c400d2562c287",)
CEILING_SECONDS: Final[int] = 3600
```
Closed key sets `RECORD_KEYS` (12 keys), `RUN_KEYS` (8), `SHARD_KEYS` (9), `COLLECT_KEYS`, `STATEMENT_KEYS`; regexes `_SHA40`, `_SHA64`, `_DATE`, `_SUMMARY_SECONDS`. Helper functions to reuse or mirror: `summary_seconds`, `over_ceiling`, `canonical_problems`, `shard_problems`, `run_problems`, `record_problems`, `tree_at`, `manifest_at`, `binding_problems`; tests `test_the_record_is_canonical_and_holds_six_shards_per_pass`, `test_every_shard_of_the_measured_pass_is_under_the_ceiling`, `test_the_failed_ids_are_exactly_the_thirteen`. Each limb has an in-memory planted control with its own message.

Deviations Phase 45 must make (research, D45-11, D45-12):
- Path and `RUN_COMMITS` point at `SUITE-MEASURE-PHASE-45.json` and the frozen commit; the record's `phase` is `"45"`.
- Drop the weights limb: Phase 40 used `WEIGHTS_BY_PASS` / `40-ASSIGNMENT-WEIGHTS.json` (`assignment_at`, `weights_problems`). Phase 45 does no re-sharding, so replace it with: the manifest blob at the frozen commit has the six shards, covers the whole collect-only set, and no id is in two shards.
- The ceiling test must not require "under 3600 s". Per D45-12 a shard at or over the ceiling is recorded as measured and flagged: assert that `shards_at_or_over_ceiling` equals `over_ceiling(run)` (the record's own flag is truthful), not that it is empty. A shard-4 hit is a likely, reportable outcome.
- Statements: the tool text still cites D40-02 (phase-neutral); the judge must accept the record's statements as the tool writes them.
- Committed after the measurement and outside the measured tree; it is the only file the post-freeze commit adds besides the record and manifest.

Also copy the 13-id check, where DEMO-0 provenance ids are a known pair (`DEMO0_PROVENANCE_IDS`) and a failed id outside the 13 stops the phase.

---

### `scripts/suite_shard_tools.py` (`--phase`, batch)

**Analog:** itself. Hard-coded literal `"phase": "40",` in the record dict (`:517`) and parser (`:874-885`).

```python
    p_rec = sub.add_parser("measure-record")
    p_rec.add_argument("--manifest", required=True)
    ...
    p_rec.add_argument("--prior-record")
    p_rec.add_argument("--write-record", required=True)
    p_rec.add_argument("--write-manifest")
    p_rec.set_defaults(func=_cmd_measure_record)
```
Add `p_rec.add_argument("--phase", default="40")` and replace the literal with the argument value; the build function receives it through `_cmd_measure_record` (`:643`). The `--prior-record` validation hard-codes the 12-key record shape (`~:745-760`): leave it. `EXPECTED_FAILED_IDS` (`:249`, `:521`) and `union_problems` (`:401-407`) are untouched (D45-12).

**Test (additive) in `tests/test_suite_shard_six_tools.py`:** extend the pattern of `test_the_measure_record_command_builds_a_canonical_record_from_the_outputs` (`:598-640`), which uses `_record_plant` / `_record_argv` and `TOOLS["main"]([...])`. Run the same planted outputs three times (no flag, `--phase 40`, `--phase 45`) and assert: the first two are byte-identical, and the third differs only in the `phase` value. This is the only available proof that "the Phase 40 record still rebuilds byte for byte" (the repo keeps only `output_sha256`, not the originals). Name: `test_measure_record_phase_flag_defaults_to_40`.

---

### Gate pin edits (counts, D45-09)

**`tests/test_run_service_entry_gates.py`:** `ENTRY_FIRST_PARTY` (`:60-70`) gains `"hayes_verify.run_service_retained"` (7 to 8); `MEASURED_CLOSURE` (`:72-91`) gains the same (16 to 17 names) and the assertion `assert len(closure) == 17` (`:391`) becomes 18. The check `set(closure) == MEASURED_CLOSURE | {ENTRY_NAME}` then holds only if the new module's first-party imports stay inside the existing closure. `MEASURED_LOCATION_READS` / `MEASURED_LOCATION_SITES` (15 sites) must not change.

**`tests/test_demo1a_profile_boundaries.py`:** `assert len(outside) == 59` (`:1154`) becomes 60, and `"run_service_retained.py"` is added to the `new_since_phase_23` frozenset (the following assertion `len(outside - new_since_phase_23) == 35` must still hold). Extend the docstring history (`:1056-1125`) additively. This goes in the same commit as the module (D45-09).

Run the quick gate set after the module commit (commit src first: `test_every_swept_src_file_matches_its_head_blob` fails on uncommitted tracked src):
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -p no:cacheprovider tests/test_run_service_gates.py tests/test_run_service_entry_gates.py tests/test_run_service_pins.py` (34 passed, 14 s today), then the tripwire alone, then all `tests/test_demo0_*.py` in the background (discovery-token collision check).

---

## Shared Patterns

### Closure purity and no-location contract
**Source:** `tests/test_run_service_entry_gates.py:381-400`, `tests/test_run_service_gates.py:103-126`
**Apply to:** `run_service_retained.py` and every edit to `run_service_entry.py`
Assertions that must keep holding: `network_reach_problems(service_modules()) == []`; `environment_variable_reads(closure) == []`; `set(module_location_reads(closure)) == MEASURED_LOCATION_READS`; the closure's only dynamic site is `aa4_run_record_sink`'s `open`; `write_problems(ENTRY) == []` (the entry writes only through the store).

### Call-time lookup via `globals()`
**Source:** `run_service_entry.py:1269` (`globals()["_acquire_document"](...)`), six `globals()["_seal"]` sites
**Apply to:** every new swappable step in the entry (retained verify, materialise, seal check) so a disarm test can replace it.

### Closed schemas and closed parser
**Source:** `schemas/run_service_manifest.schema.json` (`additionalProperties: false`), `_parse_arguments` (`:643-669`)
**Apply to:** the 13th manifest field, the eighth flag, and the "no mode field" gate.

### Refusal as data, one catch
**Source:** `run_service_entry.py` R43-26 `except fixture_run.FixtureRunRefusedError` block after the acquisition call; `terminal.py:318-322` (`cause_code` free-form within `^[A-Z][A-Z0-9_]{2,63}$` for `CAUSED_CODES`)
**Apply to:** all new retained refusals (UTF-8, seal mismatch, target mismatch, body-digest mismatch). Default: cause codes under `SVC_FIXTURE_ASSEMBLY_REFUSED` (FAILED). A new top-level reason code means edits to `BLOCKED_CODES`/`FAILED_CODES`, `STATE_OF_CODE`, the terminal-record schema enums (~10 repeats) and exit mapping, with count assertions: a count change outside D45-09 and therefore a developer stop (research Pitfall 3, Open Q3).

### Planted controls assembled from fragments
**Source:** `tests/test_run_service_gates.py:111-137`, `tests/test_run_service_entry_gates.py:402-436`
**Apply to:** every new static gate; plants are written under `tmp_path`, offending tokens are split (`"im" + "port o" + "s"`).

### Threat-model mitigation naming (CLAUDE.md)
**Apply to:** every plan's `<threat_model>`: each `mitigate` row names an existing or same-plan-created test. Candidate mapping from research: tampered body to `test_retained_body_digest_equals_stored_bytes`; substituted set after acceptance to `test_drift_names_the_retained_set_digest` plus the seal-mismatch test; path traversal or link to planted-link and `..` tests; live read via flag or env to the flag-set, no-mode and transport-import AST tests; token leakage to the retained-set token sweep. The SHARD-05 gate and any go/no-go stays `checkpoint:human-verify`, never auto-approved.

### Environment invariants
Python only as `./.venv/Scripts/python.exe`; lint only edited files; one pytest process at a time; background every long run; no `.gitignore` edit; no own `--basetemp` (`pyproject.toml` `addopts` supplies `.pytest-temp`); no gsd helper whose name starts `state.`, `roadmap.`, `requirements.` or `phase.`.

---

## No Analog Found

| File | Role | Data Flow | Reason |
|---|---|---|---|
| Origin index file inside the retained set (D45-07; format, not a code file) | data file | file-I/O | No existing per-record origin index. Compose from `PROVENANCE_FIELDS` (`demo1b_retained_response_writer.py:42-53`) and the `fixture_corpus_sha256` digest; closed-key, canonical bytes (`chain.record_bytes`). Planner defines the layout (Claude's discretion) and pins it with a golden digest. |
| Retained-set binding inside the demo3 package (Open Q2) | contract | n/a | The demo3 package schema is closed and unchangeable; its only digest is `bindings.fixture_corpus_sha256`, which `_assemble` computes from the manifest `build_document` was given (`demo3_fixture_run.py:492`). `_verified_rebuild :916` and `replay :1529-1533` compare it to `manifest["fixture_corpus_sha256"]` and will diverge for a materialised manifest. Planner must resolve per Open Q2 option (a) or (b); no codebase analog. |
| A runtime materialiser that needs a directory (Open Q1) | service | file-I/O | `build_document` takes a directory and reads `manifest.json` via `load_fixture` (`demo3_fixture_run.py:149-152`); run-time code may not write or use `tempfile`. Recommended in research: stage 1 writes `DIR/materialised/manifest.json`, stage 2 re-derives it in memory and refuses unless byte-equal. Needs a one-line confirmation. |

## Metadata

**Analog search scope:** `src/hayes_verify/run_service_*.py`, `src/hayes_verify/demo1b_*`, `src/hayes_verify/demo3_fixture_run.py`, `tests/test_run_service_*.py`, `tests/test_suite_shard_*.py`, `tests/demo1b_recorded_github.py`, `scripts/suite_shard_tools.py`, `schemas/run_service_manifest.schema.json`, `.planning/suite-runtime/`.
**Files scanned:** about 30 (targeted reads, no whole-file loads of the 1.6k-line entry or the 8.7k-line crash matrix).
**Pattern extraction date:** 2026-10-31
