# Phase 34: Per-Control Evidence Design, W1 Request, Blocking Design Ruling - Pattern Map

**Mapped:** 2026-10-04
**Files analyzed:** 27 new/modified (see table)
**Analogs found:** 25 / 27 (2 partial, no exact analog for the derivation module's pure-function shape)

Rules honoured: read-only; no value quoted from `evidence/demo1a_runs/`; Python only as `./.venv/Scripts/python.exe`.
Copy, do not import or edit, the Phase 32 builders (CONTEXT). The one admitted import is the pure helper `tests/demo1b_sealed_package.py` (RESEARCH A8, planner choice).

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match |
|---|---|---|---|---|
| `tests/demo3_field_measurement.py` (helper) | utility | batch/file-I/O (read-only) | `tests/demo1b_sealed_package.py` (+ `retained_inventory`) | role-match |
| `scripts/` measurement entry (if any; RESEARCH prefers tests-resident) | utility | batch | `tests/demo1b_acceptance_builder.py` read-only loader (L1062+) | role-match |
| `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` (+ `.schema.json`) | config/record | transform | `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json` + `.schema.json` | role-match |
| `docs/demo3/DESIGN_RECORD.json` + `.schema.json` + `.md` | record + schema + view | transform | `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.{json,schema.json,md}` | exact |
| `tests/demo3_design_builder.py` (builder + renderer) | utility | transform | `tests/demo1b_acceptance_builder.py` (`build_packet`, `render_packet_markdown`, `markdown_problems`) | exact |
| `src/hayes_verify/demo3_support_derivation.py` | service (pure) | transform | none exact; allowlist pattern from `tests/test_demo1b_phase30_governance.py`; resolver shape from `demo1a_applicability_resolution.py` | partial |
| `docs/demo3/W1_REQUEST.json` + schema + `.md` | record | request-response (filed, not sent) | `docs/demo1b/DEMO_1B_W1_PREDICTION.{json,md}` and acceptance packet trio | role-match |
| `docs/demo3/DESIGN_RULING_RECORD.json` + schema | record | transform | `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.{json,schema.json}` | exact |
| `docs/demo3/EXPECTED_COUNTS.json` + schema + `.md` | record | transform | acceptance record + packet | role-match |
| `.planning/phases/34-*/34-REVIEW-PACKET.md` | doc | n/a | `32-ACCEPTANCE-REVIEW-PACKET.md` | exact |
| `.planning/phases/34-*/34-CHECKPOINT-DESIGN-GATE.md` | doc | event-driven (human) | `32-CHECKPOINT-ACCEPTANCE-GATE.md`, `28-CHECKPOINT-W1-GATE.md` | exact |
| `tests/test_demo3_field_measurement.py` | test | file-I/O | `tests/test_demo1b_acceptance_packet.py` L1425-1452 (sealed skip form) | role-match |
| `tests/test_demo3_schema_caps.py` | test | transform | `test_demo1b_acceptance_packet.py:1153` code-bearing enum test | role-match |
| `tests/test_demo3_design_record.py` | test | transform | `test_demo1b_acceptance_packet.py:982-1056` closed-schema tests | exact |
| `tests/test_demo3_support_derivation.py` | test | transform | `tests/test_demo1a_w1_diagnosis.py` + phase30 allowlist tests | role-match |
| `tests/test_demo3_w1_request.py` | test | transform | `test_demo1b_acceptance_packet.py:1673-1690` vocabulary sweep + planted control | role-match |
| `tests/test_demo3_w1_reach.py` | test | request-response | `tests/test_demo1a_w1_diagnosis.py:334-355` | exact |
| `tests/test_demo3_design_gate.py` | test | event-driven | `tests/test_demo1b_acceptance_gate_record.py` (:844-:950, :2320) | exact |
| `tests/test_demo3_design_ruling_record.py` | test | event-driven | `test_demo1b_acceptance_gate_record.py:2965-3004` | exact |
| `tests/test_demo3_expected_counts.py` | test | transform | same binding test | role-match |
| `tests/suite_shards.json` (additive edit) | config | n/a | existing `shards[].files` lists | exact |
| `tests/test_demo1a_profile_boundaries.py` (additive 44 to 45) | test/config | n/a | its own L1048-1094 and the Phase 30/31 bump history in its docstring | exact |

## Pattern Assignments

### `tests/demo3_design_builder.py` and `docs/demo3/DESIGN_RECORD.*` (builder/renderer, transform)

**Analog:** `tests/demo1b_acceptance_builder.py`

**Imports/header** (L19-28): `from __future__ import annotations`; stdlib `base64, hashlib, json, re`, `Path`, `Final`. Constants are `Final[tuple[str, ...]]` closed sets (`STATUSES` L33, `ROW_KEYS` L46, `PACKET_ENUMS` L640).

**Canonical text** (L116-118):
```python
def canonical_text(value: object) -> str:
    """Compact canonical JSON text of a value (sorted keys, no spaces)."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"))
```
Committed files use `sealed.canonical_json` (`demo1b_sealed_package.py:99-100`, `indent=2, sort_keys=True` plus newline); assert `b"\r" not in raw`.

**Renderer + view check** (L896-904 table helper; L1045-1059 view check):
```python
def _table(header: tuple[str, ...], rows: list[list[object]]) -> list[str]:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    ...
def markdown_problems(view_text: str, packet: dict) -> list[str]:
    expected = render_packet_markdown(packet)
    if view_text == expected:
        return []
    ...  # first differing line, split on "\n" never splitlines()
```
Also copy: `build_packet` (L765) shape (pure in-memory build, no `assert`), `CODE_BEARING_POINTERS` (L855) for the enum-of-measured-values policy, `discovery_token_problems` (L521-539) and `_DISCOVERY_ID_TOKENS = ("result","evidence")` (L518) so no `docs/demo3` `$id` carries those tokens. Read-only loader convention (L1062-1065): writes, copies and logs nothing.

### `tests/test_demo3_design_record.py` and cap/closed-schema tests (test, transform)

**Analog:** `tests/test_demo1b_acceptance_packet.py`

**Closed schema** (L982-994):
```python
def test_every_object_schema_declares_additional_properties_false() -> None:
    schema = _schema()
    assert _open_object_problems(schema) == []
    assert len(_schema_object_nodes(schema)) >= 20
    for node in _schema_object_nodes(schema):
        assert sorted(node["required"]) == sorted(node["properties"])
    without = copy.deepcopy(schema)
    del without["properties"]["subject"]["properties"]["replay_record"]["additionalProperties"]
    assert _open_object_problems(without) != []
```
**Negative control per object node** (L1007-1018): `_dict_node_paths(packet)`, count equals structural braces, `_inject_at(packet, path, "unexpected_extra_key", "intruder")` must give `_schema_errors != []`.
**Unconstrained string check** (L1040-1055): `_unconstrained_string_pointers` flags any string node with no `const`/`enum`/`pattern`. A no-exemplar field needs a structural `pattern` such as `^[^\r\n]+$` (RESEARCH A6), not an invented `maxLength`.
**Name ban** (L1021-1024): `_NAME_SHAPE` rejects `score|grade|...|ratio|rate|summary|tally`. Do not name Phase 34 keys `summary`, `count_summary`, `rate`.
These helpers are private to that file: copy them into the new test module.

### `tests/test_demo3_field_measurement.py` and `tests/demo3_field_measurement.py` (DESIGN-04)

**Analog:** `tests/demo1b_sealed_package.py`

**Sealed location, digest, skip reason** (L31-44):
```python
REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SEALED_RUN_DIRECTORY: Final[Path] = REPO_ROOT.joinpath(
    "evidence", "demo1a_runs", "demo1b" + "-riskmvp" + "-42aa362c7698"
)
SEALED_PACKAGE_SHA256: Final[str] = "7b236e26...48e7e"   # cite by constant; do not retype
PACKAGE_ABSENT_SKIP_REASON: Final[str] = ("DEMO-1B sealed package absent: ... This is a skip, not a pass.")
```
**Absence predicate** (L89-92): `return not run_directory.exists() and not run_directory.is_symlink()`.
**Only admitted skip form** (L79-82, `_SANCTIONED_SKIP_SOURCE`):
```python
if sealed.package_is_absent(sealed.SEALED_RUN_DIRECTORY):
    pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)
```
and the file-self-check `skip_site_problems(source)` (L223) applied via a `test_every_skip_in_this_file_is_guarded_by_the_absence_predicate` clone (analog in `test_demo1b_acceptance_packet.py:1452`).
**Leak scope** (L497-517): `leak_scope_problems(source, governed_functions=frozenset({...}), is_sealed_helper=False)` returns `[]` on clean source. Use it on the measurement helper's own source; keep any local variable names inside `LEAK_SAFE_NAMES` (L46-58) or per the rule set. Output only min/max/class/count; never print or assert on a value.
Tests that rebuild from the sealed package skip; tests of committed JSON against committed schema never skip. Pattern for no-leak: `test_the_packet_carries_no_retained_body_bytes` (`test_demo1b_acceptance_packet.py:1627`). Write nothing under `evidence/` (digest-pinned).

### `src/hayes_verify/demo3_support_derivation.py` (pure service, transform)

**Closest analogs (partial):** no existing pure two-count derivation. Use:
- Public-API-only calls into applicability: `resolve_control_applicability(control_id, *, ems_commit, ems_repository_root, target_classification=None)` (`demo1a_applicability_resolution.py:911`), record keys `control_id, applicability, code, ...`. The derivation takes those records as an argument (no import of the resolver is needed; pure, no `Path`, no git, no `open`).
- Import-allowlist check to copy for the new `test_demo3_derivation_imports_only_allowlist`: `tests/test_demo1b_phase30_governance.py:399-440` `_module_import_problems(source, row)` with `row = {"plain": frozenset(), "from": frozenset({"__future__","typing"}), "hayes": {}}`; and the planted-reach control at L717-739 (`test_the_import_allowlist_check_fires_on_planted_reaches`). Network check: `_offending_targets` L341-350 with `_NETWORK_CAPABLE_MODULES` (L32), and its planted cases at L653-668.
- Avoid (SEC-23-01, `test_demo1a_profile_boundaries.py:555-576`): any non-docstring string constant equal to a `CONTROL_OUTCOMES` member (`PASS`, `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP`, `NOT_APPLICABLE`), any reference to `CONTROL_OUTCOMES`/`RESOLVED_OUTCOMES`/`UNRESOLVED_OUTCOMES`, any profile path or loader. Phase 15 tokens: no literal `applicability_state`, filename without `live_evaluat`.
- Reason-code naming precedent: `EMS_NOT_APPLICABLE_RULE_ABSENT` (a code, not an outcome name).

### `tests/test_demo1a_profile_boundaries.py` (additive edit)

**Analog:** itself, L1075-1094. Add `"demo3_support_derivation.py"` to `new_since_phase_23` (L1075-1087), change `assert len(outside) == 44` to `45` (L1089), keep `len(outside - new_since_phase_23) == 35` (L1092) unchanged, extend the docstring with a "Phase 34 (D34-13)" paragraph in the style of the Phase 30/31 paragraphs (L1062-1071). Same commit as the module. Do not touch `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` (9).

### `tests/test_demo3_w1_reach.py` (W1-02, request-response)

**Analog:** `tests/test_demo1a_w1_diagnosis.py`

**Reader basis** (L125-130):
```python
def _approved_profile() -> dict:
    return gate.load_approved_profile(
        repository_root=REPO_ROOT,
        reachable_from=reader.resolve_head_commit(repository_root=REPO_ROOT),
    )
```
(`REPO_ROOT`/`EMS_ROOT = REPO_ROOT.parent / "ems"` at L50-51.)
**Core** (L342-355):
```python
for control_id in DIAGNOSED_CONTROL_IDS:
    record = r.resolve_control_applicability(
        control_id, ems_commit=r.CONFIRMED_EMS_PIN,
        ems_repository_root=EMS_ROOT, target_classification=None)
    assert record["code"] == r.EMS_NOT_APPLICABLE_RULE_ABSENT, control_id
    assert record["applicability"] == r.APPLICABILITY_UNRESOLVED, control_id
    outcome = gate.outcome_when_authority_absent(controls_by_id[control_id], record["code"])
    assert outcome == "UNSUPPORTED", control_id   # literal lives in a test, not src
```
No skip for absent `../ems` (fails, A5). Live-path sweep for `HAYES_HYPOTHETICAL_*`: model on `test_legs_two_rule_is_a_hayes_hypothetical_absent_from_the_pin` (diagnosis test L478) and `RECOGNISED_NOT_APPLICABLE_RULE_KIND` (`demo1a_applicability_resolution.py:128`), plus a planted tmp file proving the sweep fires (pattern: planted `tmp_path` module in `test_demo1b_phase30_governance.py:690-697`). The guard hook denies Bash mentioning `../ems`; Python code computing the path is fine.

### `tests/test_demo3_w1_request.py` and `docs/demo3/W1_REQUEST.*`

**Analog:** `docs/demo1b/DEMO_1B_W1_PREDICTION.{json,md}` (record shape) and `tests/test_demo1b_acceptance_packet.py:1673` / `:1690` (pinned-vocabulary sweep with planted-term control).
Digest test: recompute `hashlib.sha256(path.read_bytes()).hexdigest()` for the three files (D34-18 digests in RESEARCH § Digests); optionally also from the HEAD blob via `demo1a_git_reader.read_blob_bytes` (pattern at `test_demo1b_acceptance_gate_record.py:2983-2988`). Schema: `transmission_status` is `const "NOT_TRANSMITTED"`; no key named like `answer` carrying a value. Cite `EMSREQ-APPLIC-RULES` by reference only; `git diff --quiet -- docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` is the byte-stability command.

### `tests/test_demo3_design_gate.py`, `34-REVIEW-PACKET.md`, `34-CHECKPOINT-DESIGN-GATE.md`

**Analog:** `32-CHECKPOINT-ACCEPTANCE-GATE.md` (skeleton: header paragraphs "Written by an agent; every unasked or unruled field is unruled on purpose", "Only the orchestrator writes a ruling field, and only verbatim", "Committed alone, before any tracking write", "A partial ruling closes only what it covers", "Never auto-approvable"; then per item `## ITEM — ...`, `**Presented in:**`, `**Question as asked:**`, options, `### Developer Ruling`; items start `NOT YET ASKED`/`NOT YET RULED`). Also `28-CHECKPOINT-W1-GATE.md`.
Tests to adapt, not copy blindly (RESEARCH Pitfall 8): question-text fidelity (`test_demo1b_acceptance_gate_record.py:844`, `:863`), header max 12 chars (`:950`), no-recommendation regex `recommend|prefer|suggest|advis` (`:937`) conflicts with D34-20's labelled "(Recommended)"; write the Phase 34 rule explicitly. Agent-conclusion regex at `:1444`. Verbatim transcription test `:2320`. Fork ids over 12 chars (`NO_CRITERION_OUTCOME`, `CRITERIA_SOURCE`, `EMS_ACQUISITION`) need separate short headers.

### `tests/test_demo3_design_ruling_record.py`, `tests/test_demo3_expected_counts.py`

**Analog:** `tests/test_demo1b_acceptance_gate_record.py:2965-3004`
```python
raw = ACCEPTANCE_RECORD_PATH.read_bytes()
assert b"\r" not in raw
record = json.loads(raw.decode("utf-8"))
ruling = record["checkpoint"]["ruling_commit"]
assert demo1a_git_reader.is_ancestor(ruling, head, repository_root=root)
parents = demo1a_git_reader.read_commit(ruling, repository_root=root)["parents"]
assert len(parents) == 1
changed = demo1a_git_reader.diff_tree_blobs(parents[0], ruling, repository_root=root)
assert sorted(changed) == [_CHECKPOINT_RELATIVE_PATH]
blob_bytes = demo1a_git_reader.read_blob_bytes(blob, repository_root=root)
assert record["checkpoint"]["sha256_at_ruling_commit"] == hashlib.sha256(blob_bytes).hexdigest()
rebuilt = build_acceptance_record(checkpoint_text, ruling_commit=ruling, checkpoint_sha256=..., ...)
assert raw == (_canonical_text(rebuilt) + "\n").encode("utf-8")
```
Record fields to mirror: `checkpoint.path`, `checkpoint.ruling_commit`, `checkpoint.sha256_at_ruling_commit` (`docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json`). Builder takes `ruling_commit` as an argument (circularity). Add a pre-flight test that the committed checkpoint at HEAD carries a ruling, else the record states `NOT_PERFORMED`.

### `tests/suite_shards.json` (additive edit)

**Analog:** the existing list, `shards[].files` sorted `"tests/test_*.py"` strings (head of file: `manifest_version`, `measured`, `unsharded_collected`, `shards[{name,files,collected,seconds}]`). Append each new `tests/test_demo3_*.py` to exactly one shard, keeping the list sorted. Do not edit `collected` numbers. Helpers `tests/demo3_*.py` need no row. Checked by `tests/test_suite_shard_partition.py`.

## Shared Patterns

### Interpreter and environment
**Apply to:** every command in every plan. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>`; first command prints `hayes_verify.__file__`. No `git clean/reset/stash/checkout --`, no repo-wide ruff, no `--basetemp`, no second pytest process, background anything over a minute, read pytest's own summary line.

### Canonical JSON and LF bytes
**Source:** `tests/demo1b_sealed_package.py:95-100`. **Apply to:** all `docs/demo3/*.json`: `json.dumps(document, indent=2, sort_keys=True) + "\n"`, LF only, test asserts `b"\r" not in raw`.

### Closed schema family
**Source:** `tests/test_demo1b_acceptance_packet.py:982-1056`. **Apply to:** every `docs/demo3/*.schema.json`: `additionalProperties: false`, `required == properties`, every string `const`/`enum`/`pattern`, per-node extra-key negative control, no score/grade-shaped names.

### Record + view with view check
**Source:** `demo1b_acceptance_builder.py:987-1059`. **Apply to:** DESIGN_RECORD, W1_REQUEST, EXPECTED_COUNTS.

### Review packet, ruling committed alone, record built by code
**Source:** `32-CHECKPOINT-ACCEPTANCE-GATE.md` + binding test above. **Apply to:** 34-05/06/07.

### Repo pins to run after each edit
`tests/test_demo1a_profile_boundaries.py`, `tests/test_suite_shard_partition.py`, `tests/test_lint_line_length_regression.py` (new `.py` lines at most 100 chars, no long unsplittable token), `tests/test_aa4_suite_credential_sweep.py`, `tests/test_aa4_run_record_sink.py`; `tests/test_demo0_*.py` after the `src` module lands (backgrounded).

## No Analog Found

| File | Role | Data Flow | Reason |
|---|---|---|---|
| `src/hayes_verify/demo3_support_derivation.py` (pure `derive(rows, ruling, applicability_records)`) | service | transform | No existing pure two-count derivation or typed-ruling-with-`NOT_RULED` input; compose the import-allowlist and SEC-23-01 constraints above with RESEARCH Pattern 3 |
| Per-fork computed-consequence function and monotonicity/mutant tests | service/test | transform | New; no precedent for "NOT_RULED never moves toward evaluable" check (RESEARCH Pitfalls 3-4) |

## Metadata

**Analog search scope:** `tests/demo1b_*.py`, `tests/test_demo1b_*.py`, `tests/test_demo1a_w1_diagnosis.py`, `tests/test_demo1a_profile_boundaries.py`, `docs/demo1b/`, `.planning/phases/32-*/`, `tests/suite_shards.json`.
**Files scanned:** about 14 read (partial ranges), 1 grep sweep of each builder/helper definition list.
**Pattern extraction date:** 2026-10-04
**Notes for planner:** `docs/demo3/` does not exist yet. RESEARCH Open Question 1 (CTRL-052 disagreement not reproducible at the pin) and Question 2 (seven fork ids vs six questions) remain open; the 44 to 45 edit is pre-authorised by D34-13.
