# Phase 63: Binding Switch - Pattern Map

**Mapped:** 2026-11-23
**Files analyzed:** 14 new/modified paths
**Analogs found:** 13 / 14 (1 partial: the closure-absence assertion has only a helper analog)

All line numbers are at HEAD `b7a60e3f34`. Every python command starts with `./.venv/Scripts/python.exe`.
Edits are limited to the seam (REQUIREMENTS "Seam", `.planning/v6.5-DISPATCH-RULE.md`) plus R63-03's helper-only exception.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/run_service_request.py` (3 new constants after :94) | config/constants | request-response | same file `CONFIRMED_EMS_COMMIT`/`CONFIRMED_AUTHORITY_BLOB` :93-94, `AUTHORITY_PATH` :64 | exact |
| `src/hayes_verify/run_service_entry.py` (:221 sha, :578-585, :864-870) | service/validator | request-response | itself (`_applicability_bound`, `_pinned_records_bound`) | exact |
| `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` (install) | data file | file-I/O | staged `docs/ems_v2/ems_v2_run_records_2_0_3.json` (byte copy) | exact |
| `docs/ems_v2/ems_v2_run_records_v1_negative_control.json` (new, R63-01) | fixture | file-I/O | `docs/ems_v2/ems_v2_run_records_2_0_3.json` (ems_v2_ prefix, committed bytes) | role-match |
| `docs/ems_v2/ems_v2_pin_split_record.md` (new, WSPLIT-01) | committed record | n/a | `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` | exact |
| `tests/test_run_service_applicability_pin.py` | test | request-response | itself + `tests/test_run_service_command.py` PINNED_LEGS | exact |
| `tests/test_run_service_entry_sources.py` (split test, B-node rewrite) | test | request-response | itself (`_bound_manifest` :150) + PINNED_LEGS | role-match |
| `tests/test_run_service_request.py` (profile byte-unchanged) | test | transform | `test_injected_constants_equal_their_sources` :661-667 | exact |
| `tests/test_run_service_command.py` (`_changed_blob_bytes` :179-187 only, R63-03) | test helper | transform | itself | exact |
| `tests/test_ems_v2_decision_reader_purity.py` (WGATE-01 x2 + legs) | test | batch (disk walk) | itself :238-257 | exact |
| `tests/test_ems_v2_run_records_purity.py` (D63-04 WR-01..03) | test | transform (AST gate) | itself `_scope_problems` :366-384 | exact |
| `tests/test_run_service_entry.py` (4 B/P/T/D node edits only if ruled) | test | request-response | n/a | carry red per R63-02 |
| `tests/suite_shards.json` | config | n/a | no new test file is planned, so no row (R62-01 only if one is added) | n/a |
| WREG-01 compare record | script run | batch | `62-WREG-COMPARE.py.txt` in Phase 62 dir | exact |

## Pattern Assignments

### Constants in `run_service_request.py` (config)

**Analog:** same file, lines 64 and 93-94.
```python
AUTHORITY_PATH: Final[str] = "registry/archive_assessment_applicability_authority.json"   # :64
CONFIRMED_EMS_COMMIT: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"            # :93
CONFIRMED_AUTHORITY_BLOB: Final[str] = "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"        # :94
```
Add directly after :94 (names are the research's agent pick):
```python
APPLICABILITY_EMS_COMMIT: Final[str] = "1544dc19ba235d732c832d1651895550ed5a265d"
APPLICABILITY_AUTHORITY_PATH: Final[str] = (
    "registry/archive_assessment_applicability_authority_v2.json"
)
APPLICABILITY_AUTHORITY_BLOB: Final[str] = "e8637ed0aa94f616be1edcb96edb65a4d5a6843e"
```
No import added (closure-neutral). `_ems_pin_matches` (:206-219) stays untouched and keeps comparing to `CONFIRMED_*`/`AUTHORITY_PATH`:
```python
def _ems_pin_matches(request: object) -> bool:
    commit = _pin_field(request, "ems_commit"); path = _pin_field(request, "authority_path")
    blob = _pin_field(request, "authority_blob")
    return (type(commit) is str and ... and commit == CONFIRMED_EMS_COMMIT
            and path == AUTHORITY_PATH and blob == CONFIRMED_AUTHORITY_BLOB)
```

### `run_service_entry.py` re-pointing (validator)

**Analog:** itself. Sites:
- `:220-221` `PINNED_APPLICABILITY_SHA256: Final[str] = (` ... replace literal with `f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6`.
- `_applicability_bound` :576-585 currently:
```python
pin = manifest.get("ems_authority_pin") if isinstance(manifest, dict) else None
if not isinstance(pin, dict):
    return False
wanted = {"ems_commit": pin.get("ems_commit"), "path": pin.get("authority_path"),
          "blob": pin.get("authority_blob")}
```
  Becomes `if not isinstance(manifest, dict): return False` and `wanted` from `request_contract.APPLICABILITY_*`. Keep the 3-arg signature (:596 still reads `manifest.get("control_ids")`). Also update the docstring line :574 ("taken from the manifest's EMS pin").
- `_pinned_records_bound` :864-870 `wanted` list uses the three new constants (key order `ems_commit`, `path`, `blob` as today).
Update the module docstring near :157 that says "confirmed EMS triple". Editing this file turns `tests/test_v62_closing_packet.py` red (R63-04): first plan editing it must record `test_v6_closing_packet.py` and `test_v62_closing_packet.py` before/after.

### Install of staged bytes (data, file-I/O)

Byte copy of `docs/ems_v2/ems_v2_run_records_2_0_3.json` (15340 B, sha `f1570977...ccc6`) over `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` (13711 B, `149c4187...`), in the same commit as the sha literal, test constants, and citation switch (Pitfall 1). Copy with a byte-exact method (repo has `autocrlf=true`; the research's first clone rewrote CRLF). Verify with sha256, never git add normalisation.

### `tests/test_run_service_applicability_pin.py` (test)

**Analog:** itself. Edit `:50-53` constants:
```python
PINNED_RECORDS_SHA256: Final[str] = (
    "149c4187faf3df6f8d30adefb2ebc1adfb686e0461eb5cc21845727ef53ed61d"   # -> f1570977...ccc6
)
PINNED_RECORDS_LENGTH: Final[int] = 13711                                # -> 15340
```
Rewrite `test_the_pinned_records_are_bound_to_the_confirmed_triple` (:86-108) to use the new constants and drop the `fixture_package_launcher._citations_bound` lines (:103, :108; Pitfall 4). Remove or replace `test_the_pinned_records_equal_a_fresh_resolution` (:111-112, uses the live EMS clone; resolution is at the v1 pin) with a byte-equality test against the staged file. Imports to add follow the existing block (:30-41): `import hayes_verify.run_service_entry as entry`, new constants from `hayes_verify.run_service_request`.

**In-memory leg pattern for leg 1 / leg 2** (research sketch, built on PINNED_LEGS below). Use the `monkeypatch: pytest.MonkeyPatch` parameter only:
```python
def test_a_v1_citing_records_file_is_refused_by_the_citation_check(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    data = _staged_with_v1_citation()          # chain.record_bytes(records with v1 triple)
    monkeypatch.setattr(entry, "PINNED_APPLICABILITY_SHA256", chain.sha256_hex(data))
    assert entry._first_refusal(entry._PINNED_CHECKS, data) == "SVC_APPLICABILITY_FILE_NOT_BOUND"
    monkeypatch.setattr(entry, "_pinned_records_bound", lambda *_a: True)   # disarm
    assert entry._first_refusal(entry._PINNED_CHECKS, data) is None
    monkeypatch.undo()                                                       # restore
```
Caution: after `undo()` the sha is the real pin again, so a restored check refuses with DIGEST_MISMATCH; to prove the citation check restored, re-set the sha patch and re-assert NOT_BOUND. Leg 1 disarms `_pinned_file_digest_matches` and feeds the v1 fixture bytes (sha asserted `149c4187...`). Refusal codes are `SVC_APPLICABILITY_FILE_DIGEST_MISMATCH` (leg 1) and `SVC_APPLICABILITY_FILE_NOT_BOUND` (leg 2), both exit 34, not the CONTEXT wording.

### In-memory disarm/restore load-bearing leg (PINNED_LEGS) - primary pattern

**Analog:** `tests/test_run_service_command.py:619-715`.

Drivers (:619-634), one per check, named `_drive_<code lower>` (enforced by `leg_problems`, defined in `tests/test_run_service_store.py:745-756` / `tests/test_demo3_fixture_run_seal.py:319`):
```python
def _drive_svc_applicability_file_not_bound(tmp_path, monkeypatch, capsys) -> tuple:
    case = _command_case(tmp_path)
    planted = _changed_blob_bytes()
    case["pinned"].write_bytes(planted)
    monkeypatch.setattr(entry, "PINNED_APPLICABILITY_SHA256", hashlib.sha256(planted).hexdigest())
    return _pinned_outcome(case, capsys)
```
Table and follow-ons (:637-660):
```python
PINNED_LEGS: Final[tuple] = (
    ("SVC_APPLICABILITY_FILE_DIGEST_MISMATCH", "_pinned_file_digest_matches",
     _drive_svc_applicability_file_digest_mismatch), ...)
PINNED_FOLLOW_ONS: Final[dict[str, tuple]] = {
    "SVC_APPLICABILITY_FILE_DIGEST_MISMATCH": ("SVC_APPLICABILITY_FILE_NOT_BOUND", 34),
    "SVC_APPLICABILITY_FILE_NOT_BOUND": ("SVC_APPLICABILITY_NOT_BOUND", 34), ...}
```
Disarm/restore loop (:700-711), the form to copy:
```python
for code, predicate_name, driver in PINNED_LEGS:
    before = driver(tmp_path, monkeypatch, capsys);  monkeypatch.undo()
    monkeypatch.setattr(entry, predicate_name, lambda *_arguments: True)
    follow_on = driver(tmp_path, monkeypatch, capsys); monkeypatch.undo()
    restored = driver(tmp_path, monkeypatch, capsys);  monkeypatch.undo()
    assert before == (code, 34); assert follow_on == PINNED_FOLLOW_ONS[code]
    assert follow_on != before;  assert restored == (code, 34)
```
Rule: disarm is `monkeypatch.setattr(..., lambda *_arguments: True)`, always followed by `monkeypatch.undo()`; no on-disk disarm (classifier denies it). Include "before / disarmed / restored" three readings.

**R63-03 helper edit (only one line of `tests/test_run_service_command.py`, :182):**
```python
blob = request_contract.CONFIRMED_AUTHORITY_BLOB      # -> request_contract.APPLICABILITY_AUTHORITY_BLOB
```
No other byte of that file changes (the commit must show a 1-line diff; the planner should name a `git diff --numstat` check).

### Sweep-safe monkeypatch form

**Source:** `tests/test_demo1b_consumption_record.py:925` (`_REBIND_BANNED_EXCEPT_AS_PARAMETER = {"monkeypatch"}`), rule (u) at :960, sweep `test_no_test_writes_the_real_consumption_record`.
- Allowed: `def test_x(monkeypatch: pytest.MonkeyPatch)` then `monkeypatch.setattr(mod, "name", value)` (as at :90-92, :265).
- Allowed where a context is unavoidable: `with pytest.MonkeyPatch.context() as patch:`.
- Forbidden: `with pytest.MonkeyPatch.context() as monkeypatch:`, aliasing/passing `monkeypatch` on, any binding of the name other than the parameter. Also keep the string `demo1b_run` out of new test files (rule w).

### WSPLIT-01 `test_each_pin_is_checked_in_its_own_place` (test)

**Home:** `tests/test_run_service_entry_sources.py`. **Analog:** `_bound_manifest()` at :150-156:
```python
def _bound_manifest() -> dict:
    return chain.manifest_for(copy.deepcopy(VALID_REQUEST), copy.deepcopy(VALID_AUTHORIZATION),
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=fixture_run.fixture_corpus_sha256(_clean_manifest()))
```
plus `_record_set` (:159-) which deep-copies `PINNED_RECORDS` and edits `applicability_rule_citations`. Legs follow the PINNED_LEGS shape: disarm `request_contract._ems_pin_matches` and `entry._applicability_bound` in memory, observe flip, `undo()`, observe refusal restored. Build triples from `CONFIRMED_*`/`AUTHORITY_PATH` and `APPLICABILITY_*`; do not hand-type hex.

Also rewrite `test_the_applicability_check_agrees_with_the_launcher_original` (:264) as agreement of shape (Pitfall 4), and the four `..._masked_by_the_applicability_gate` nodes stay carried red (M).

### Profile byte-unchanged (test)

**Analog:** `tests/test_run_service_request.py:661-667`:
```python
def test_injected_constants_equal_their_sources() -> None:
    profile = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
    assert APPROVED_PROFILE_DIGEST == document_sha256(profile)
```
New `test_the_approved_profile_is_byte_unchanged`: `hashlib.sha256(PROFILE_PATH.read_bytes()).hexdigest() == APPROVED_PROFILE_DIGEST` (`347364b8...`). Named command check for the ruling record (CLAUDE.md rule): `git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json .planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md` exits 0.

### `ems_v2_`-prefixed committed docs (`docs/ems_v2/`)

Existing: `EMS_2_0_3_PIN_RECORD.md`, `ems_v2_applicability_authority_2_0_3.json` (+ `.git-blob`), `ems_v2_decision_view_riskmvp_42aa362c.md`, `ems_v2_run_records_2_0_3.json`, `ems_v2_target_classification_riskmvp_42aa362c.json`.

**Analog for `ems_v2_pin_split_record.md`:** `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`: a title, "Written by ... It rules on nothing." line, then `key: value` lines (`current_hayes_applicability_pin:`, `ems_authority_path:`, `git_blob:`, `v1_chain_pin:`, `rulings:`). Copy that key:value shape; state profile `347364b8` + `ems_pin` 62a8955 governing control selection, 2.0.3 triple bound separately, Q4 ruling quoted ("Keep 347364b8, rule the split (Recommended)", `.planning/v6.5-MILESTONE-START-RULINGS.md:81-90`), D63-01, and the accepted consequence. A test (same file as the split test) reads the record and asserts it contains both triples and `D63-01`; give that test an in-memory load-bearing leg (a mutated text must fail the predicate).

**Analog for the v1 fixture copy (R63-01):** `docs/ems_v2/ems_v2_run_records_2_0_3.json` as a byte-checked committed fixture. Pin sha `149c4187...` and length 13711 in a test; add a test that `PINNED_PATH` bytes no longer equal it; the run service must never read it (assert no `src/` file names it, using the `files_naming_the_reader` walk shape with a different token, or a plain byte search). Note `.gitattributes`/autocrlf: write bytes exactly.

### WGATE-01 not-wired gate (test)

**Analog:** `tests/test_ems_v2_decision_reader_purity.py`.

Walker (:116-128), returns paths relative to `src_root.parent`, so `REPO_ROOT / "tests"` yields `tests/...`:
```python
def files_naming_the_reader(src_root: Path) -> tuple[list[str], int]:
    token = READER_TOKEN.encode("ascii")
    for path in src_root.rglob("*.py"):
        if "__pycache__" in path.parts: continue
        scanned += 1
        if token in path.read_bytes(): hits.append(path.relative_to(src_root.parent).as_posix())
    return sorted(hits), scanned
```
Existing src gate (:238-241) and load-bearing walk (:244-257):
```python
def test_no_other_src_module_names_the_decision_reader() -> None:
    hits, scanned = files_naming_the_reader(REPO_ROOT / "src")
    assert hits == [MOD, "src/hayes_verify/ems_v2_run_records.py"], hits
    assert scanned >= 80, scanned

def test_the_not_wired_walk_is_load_bearing(tmp_path: Path) -> None:
    package = tmp_path / "src" / "hayes_verify"; (package / "__pycache__").mkdir(parents=True)
    (package / "ems_v2_decision_reader.py").write_bytes(MOD_PATH.read_bytes())
    (package / "__pycache__" / "x.py").write_bytes(b"# ems_v2_decision_reader\n")
    importer = package / "cli_like.py"; importer.write_bytes(b"from hayes_verify import ems_v2_decision_reader\n")
    hits, scanned = files_naming_the_reader(tmp_path / "src")
    assert hits == ["src/hayes_verify/cli_like.py", MOD], hits; assert scanned == 2
    importer.unlink() ...
```
New tests copy this: `test_no_other_test_module_names_the_decision_reader` with the exact five-path list from research (`test_ems_v2_decision_reader.py`, `..._decision_reader_purity.py`, `..._decision_view.py`, `..._run_records.py`, `..._run_records_purity.py`) and a measured `scanned >=` figure (measure at planning; note the `tests` walk includes this file itself, which holds the token via `READER_TOKEN` and `MOD`); a tmp_path load-bearing leg planting `tests/test_planted.py` containing the token and asserting it appears in hits (tmp_path only, never write under real `tests/`; Pitfall 7).

**Closure assertion analog:** `tests/test_run_service_crash_matrix.py:7969-7993` `_run_service_import_closure()` returns `dict[str, Path]` (module name -> file) from the entry's static closure; `_hayes_imports(tree, package)` :7950-7966 is the AST import extractor; `RUN_SERVICE_IMPORT_CLOSURE` :7928-7947 lists 18 names. Purity file already has `import test_run_service_crash_matrix as crash`. Shape:
```python
def test_the_reader_is_outside_every_run_service_import_closure() -> None:
    closure = crash._run_service_import_closure()
    assert set(RUN_SERVICE_MODULES) <= set(closure)           # the eight run_service_* modules
    assert "hayes_verify.ems_v2_decision_reader" not in closure
```
No analog exists for the planted leg of this assertion (see "No Analog Found"). Closest: build the leg in memory by calling `crash._hayes_imports(ast.parse("from hayes_verify import ems_v2_decision_reader\n"), "hayes_verify")` and asserting it yields the reader name, then show that a closure containing it is refused by the predicate you factor out. Factor the predicate into a pure helper taking a closure mapping so the leg needs no disk write.

### D63-04 builder scope gate (test)

**Analog:** `tests/test_ems_v2_run_records_purity.py`, `_scope_problems` :366-384, allowlists :306-326, `FORBIDDEN_SCOPE_NAMES` :327-333, `WRITER = "write_staged"` :334, plant table `ROUND2_PLANTS` :416- (tuple of `(name, ((old, new), ...), frozenset(expected names))`).
```python
def _scope_problems(source: str) -> list[str]:
    tree = ast.parse(source); aliases = _import_aliases(tree); inside = _writer_body_ids(tree)
    problems: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute): name = node.attr
        elif isinstance(node, ast.Name): name = aliases.get(node.id, node.id)
        else: continue
        if not _allowed(name, id(node) in inside):
            problems.append(f"scope: {name} at line {node.lineno}")
    return problems
```
Extend with a node-type branch before the `else: continue`: `ast.Match`/`MatchClass`/`MatchMapping`, `ast.Global`/`ast.Nonlocal`, and `ast.Attribute` with `ctx` `Store`/`Del` (except the single `self.problems` target in `RunRecordsRefusal.__init__`); each emits `f"scope: <kind> at line N"`. Add the five WR-01 plants and `smuggle_attr_store`/`smuggle_global` to the plant table, each shown red against the old gate first (apply the old function in memory) then refused. WR-03: add `WRITER_ONLY = frozenset({"build_records_bytes","data","load_inputs","replace","repo_root","target","tmp","with_name","write_bytes"})` and assert `WRITER_ALLOWED - OUTSIDE_ALLOWED == WRITER_ONLY` and `OUTSIDE_ALLOWED & (WRITER_ONLY | {"write_text","rename","absolute","samefile"}) == frozenset()`, extending `test_no_scope_allowlist_admits_a_forbidden_name` (:396-398). Staged bytes and builder src do not change.

### Crash-matrix lists (must stay unchanged)

`RUN_SERVICE_MODULE_NAMES` (`test_run_service_crash_matrix.py:4804`), `RUN_SERVICE_REACH_NAMES` (:5406), `RUN_SERVICE_IMPORT_CLOSURE` (:7928), `TRACKED_RUN_SERVICE_FILES` (:8031), `ENTRY_FIRST_PARTY` (`test_run_service_entry_gates.py:63`), `MEASURED_CLOSURE` (:77). No new module and no new import means none moves. Guard: run `test_the_run_service_import_closure_holds_only_tracked_src`, `test_the_tracked_run_service_files_are_pinned`, `test_run_service_entry_gates.py`, `test_run_service_pins.py` after each src edit.

## Shared Patterns

### Interpreter and lint
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>`; one pytest at a time; never `--basetemp`. Lint only edited files, then `tests/test_lint_line_length_regression.py`; never `--fix` or repo-wide ruff. After adding any test function, run `tests/test_suite_shard_partition.py` and `tests/test_suite_shard_completeness.py`.

### Threat rows (CLAUDE.md rule)
Each `mitigate` row names its enforcing test. Use research T-63-01..13: `test_the_real_v1_bytes_are_refused_by_the_sha_pin`, `test_a_v1_citing_records_file_is_refused_by_the_citation_check`, `test_the_installed_records_equal_the_staged_records_byte_for_byte`, `test_each_pin_is_checked_in_its_own_place`, `test_the_approved_profile_is_byte_unchanged`, `test_no_other_test_module_names_the_decision_reader`, `test_the_reader_is_outside_every_run_service_import_closure`. T-63-08 and the dispositions are a human checkpoint, never agent-written. Parse the last `<threat_model>` block when auditing.

### Dispatch check
`./.venv/Scripts/python.exe -B <62-DISPATCH-CHECK.py.txt> --end HEAD` must print `PROBLEMS 0` (add R63-03 helper-line exception to the permitted-paths record by the developer-ruled route).

### Credential sweep
40-hex literals for the 2.0.3 commit/blob do not match `gh[pousr]_`, `github_pat_`, PEM patterns (`tests/test_aa4_suite_credential_sweep.py:144-146`).

## No Analog Found

| File/Assertion | Role | Data Flow | Reason |
|---|---|---|---|
| planted leg for "reader outside every run_service closure" | test | transform | Only the closure builder and `_hayes_imports` exist; no existing test plants an extra import into a closure and asserts refusal. Plan a pure predicate over a closure mapping and plant in memory. |

## Metadata

**Analog search scope:** `tests/` (command, applicability_pin, entry_sources, request, crash_matrix :7925-8004, decision_reader_purity, run_records_purity, demo1b_consumption_record), `src/hayes_verify/run_service_{entry,request}.py`, `docs/ems_v2/`.
**Files scanned:** about 14 read, 6 grepped
**Pattern extraction date:** 2026-11-23
