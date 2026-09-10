"""Prove `generated/demo/demo_0_authority_record.json` carries no placeholder and is internally
consistent -- the OUT-03 precursor check plus the record-level checks that catch a hand-written or
drifted record the schema alone (plan `15-07`) cannot catch.

Every assertion here checks the **committed record against itself**, or against the code that
produced it -- never against a fresh measurement of `../ems`, which is a live sibling worktree that
advances without notice (T-15-65, `15-08-PLAN.md`'s own `<interfaces>` block). The one exception,
`test_a_freshly_built_record_has_the_same_key_structure_as_the_committed_one`, compares **key
structure only**, deliberately never values.

Plan `15-08` Task 2. Each test names the gate it is:
`::test_the_committed_record_validates_against_the_committed_schema` (the OUT-03 precursor check),
`::test_no_required_field_is_a_placeholder` (T-15-15),
`::test_the_drift_field_agrees_with_the_records_own_two_commits` (T-15-62),
`::test_both_dirty_counts_are_present_and_the_authoritative_one_is_named` (AUTH-01 / Claude's
Discretion),
`::test_every_ledger_rows_admission_agrees_with_its_own_classification` (T-15-61),
`::test_the_component_inventory_carries_seventeen_rows_one_per_spec_item` (D15-14),
`::test_the_record_agrees_with_the_written_component_inventory_document` (T-15-63),
`::test_a_freshly_built_record_has_the_same_key_structure_as_the_committed_one` (T-15-60),
`::test_every_collection_in_the_record_is_deterministically_ordered` (T-15-64).
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo0_authority_record, demo0_population_gate
from hayes_verify.demo0_component_discovery import COMPONENT_STATUSES, DECLARED_COMPONENTS
from hayes_verify.demo0_source_classifier import eligibility_authority_admission

REPO_ROOT = Path(__file__).resolve().parents[1]
RECORD_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"
SCHEMA_PATH = REPO_ROOT / "schemas" / "demo0_authority_record.schema.json"
INVENTORY_DOC_PATH = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "15-authority-resolution-discovery"
    / "15-COMPONENT-INVENTORY.md"
)

# The nine placeholder tokens, matched case-insensitively against every string leaf in the
# record. The literal string "null" (not the JSON value None) is included -- a value that reads
# "null" as text is exactly as much a placeholder as an empty string.
_PLACEHOLDER_TOKENS = frozenset(
    {"", "TBD", "TODO", "PLACEHOLDER", "FIXME", "N/A", "XXX", "CHANGEME", "<fill>", "null"}
)


def _record() -> dict:
    return json.loads(RECORD_PATH.read_text(encoding="utf-8"))


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def test_the_committed_record_validates_against_the_committed_schema() -> None:
    """The OUT-03 precursor check: the artifact this phase writes must validate against the
    schema plan `15-07` shipped, with `additionalProperties: false` everywhere. On failure,
    reports the first error's `json_path` and `message` rather than the raw exception, so a
    validation break names exactly which field broke it."""
    validator = Draft202012Validator(_schema())
    errors = sorted(validator.iter_errors(_record()), key=lambda e: list(e.path))
    if errors:
        first = errors[0]
        pytest.fail(f"{first.json_path}: {first.message}")


def _walk_leaves(node: object, path: str = "$") -> list[tuple[str, object]]:
    """Every leaf (non-dict, non-list) value in `node`, paired with its dotted/bracketed path."""
    leaves: list[tuple[str, object]] = []
    if isinstance(node, dict):
        for key, value in node.items():
            leaves.extend(_walk_leaves(value, f"{path}.{key}"))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            leaves.extend(_walk_leaves(value, f"{path}[{index}]"))
    else:
        leaves.append((path, node))
    return leaves


# Fields where a JSON `null` is a real answer, each with its own stated rule -- never a blanket
# "null is fine everywhere" exemption.
#
#   1. `authority_refusal_reason` -- null is permitted only where `authority_admitted` is True
#      (an admitted row has nothing to refuse).
#   2. `search_error` -- null is permitted only where `status` is not "unresolved" (a component
#      whose search did not fail has no search error to report).
#   3. `content_declared_status` -- null is permitted unconditionally: a source carrying no
#      declared status of its own is a real, measured answer, not a missing one (D15-06).
#   4. `ems.latest_tag` -- null is permitted only as D15-18's tagless answer (a genuinely tagless
#      repository has no reachable tag to report), which the schema now permits (plan 15-15,
#      WR-14). An empty string is never a legitimate answer on this field, at either layer.
def _placeholder_offences(record: dict) -> list[str]:
    """Every placeholder or null-rule offence found in `record`, one string per offence -- empty
    means the record carries none. Walks every leaf and asserts none is a member of the
    nine-token placeholder set, case-insensitively, except `.notes` leaves (handled by their own
    rule below, IN-06); separately enforces the four null rules stated above the walk, plus
    WR-04's provider_error rule. A "-- vacuous derivation" guard requires at least 60 leaves
    visited first, so a walk over an empty or near-empty record could never pass by having
    nothing to check."""
    offences: list[str] = []
    leaves = _walk_leaves(record)
    assert len(leaves) >= 60, f"walk visited only {len(leaves)} leaves -- vacuous derivation"

    for path, value in leaves:
        if path.endswith(".notes"):
            continue  # component_inventory notes have their own rule below (IN-06)
        if isinstance(value, str):
            normalized = value.strip().upper()
            if normalized in {tok.upper() for tok in _PLACEHOLDER_TOKENS}:
                offences.append(f"{path} is a placeholder token: {value!r}")

    # IN-06: the notes exemption applies only where the value is exactly "" AND the row's own
    # spec_item's declaration in DECLARED_COMPONENTS also ships "" -- never by whitespace-
    # stripping, and never for all 17 rows. Every other component's notes, including whitespace-
    # only, is checked against the full placeholder token set exactly like any other string leaf.
    declared_notes_by_spec_item = {d.spec_item: d.notes for d in DECLARED_COMPONENTS}
    for component in record["component_inventory"]:
        notes = component["notes"]
        declared_notes = declared_notes_by_spec_item.get(component["spec_item"])
        if notes == "" and declared_notes == "":
            continue
        normalized = notes.strip().upper()
        if normalized in {tok.upper() for tok in _PLACEHOLDER_TOKENS}:
            offences.append(
                f"component_inventory[spec_item={component['spec_item']}].notes is a "
                f"placeholder token: {notes!r}"
            )

    for row in record["source_ledger"]:
        if row["authority_refusal_reason"] is None and row["authority_admitted"] is not True:
            offences.append(
                f"{row['path']}: authority_refusal_reason is null but authority_admitted "
                "is False"
            )

    for component in record["component_inventory"]:
        if component["search_error"] is None and component["status"] == "unresolved":
            offences.append(
                f"spec_item {component['spec_item']}: search_error is null but status is "
                "unresolved"
            )

    for row in record["source_ledger"]:
        # Rule 3 -- unconditional. No offence possible beyond "this key exists", already proven
        # by schema validation; stated here so the rule is documented alongside the other three.
        assert "content_declared_status" in row

    # WR-04: a record whose identity resolution failed, populated from fallback defaults, is not
    # a valid record -- the schema now enforces `const: null` on both fields (plan 15-15), and the
    # placeholder sweep enforces it independently here too, so a hand-edited or pre-schema record
    # cannot slip a populated provider_error past this check either.
    hayes_verify_error = record["hayes_verify"]["provider_error"]
    if hayes_verify_error is not None:
        offences.append(f"hayes_verify.provider_error is populated: {hayes_verify_error!r}")
    ems_error = record["ems"]["provider_error"]
    if ems_error is not None:
        offences.append(f"ems.provider_error is populated: {ems_error!r}")

    return offences


def test_no_required_field_is_a_placeholder() -> None:
    """T-15-15: asserts `_placeholder_offences` finds nothing wrong with the committed record."""
    offences = _placeholder_offences(_record())
    assert not offences, offences


def test_the_placeholder_sweep_rejects_a_populated_provider_error_and_whitespace_notes() -> None:
    """IN-06 / WR-04: `_placeholder_offences` must flag (a) a populated
    `hayes_verify.provider_error`, (b) a populated `ems.provider_error`, (c) a component whose OWN
    declaration ships non-empty `notes` but whose record carries an exact-empty string, and (d)
    the declared-empty component's `notes` written as whitespace-only -- each mutation of the
    committed record yields at least one offence naming its path, and the unmutated committed
    record yields none. Every declared-empty/non-empty component is read from `DECLARED_COMPONENTS`
    itself, never hard-coded."""
    baseline = _record()
    assert _placeholder_offences(baseline) == []

    populated_hayes_verify_error = copy.deepcopy(baseline)
    populated_hayes_verify_error["hayes_verify"]["provider_error"] = "COMMIT_RESOLUTION_FAILED"
    assert _placeholder_offences(populated_hayes_verify_error), (
        "a populated hayes_verify.provider_error must be flagged"
    )

    populated_ems_error = copy.deepcopy(baseline)
    populated_ems_error["ems"]["provider_error"] = "STATUS_RESOLUTION_FAILED"
    assert _placeholder_offences(populated_ems_error), (
        "a populated ems.provider_error must be flagged"
    )

    non_empty_declaration = next(d for d in DECLARED_COMPONENTS if d.notes != "")
    wrongly_emptied = copy.deepcopy(baseline)
    for component in wrongly_emptied["component_inventory"]:
        if component["spec_item"] == non_empty_declaration.spec_item:
            component["notes"] = ""
    assert _placeholder_offences(wrongly_emptied), (
        "an exact-empty notes value on a component whose own declaration is non-empty must be "
        "flagged"
    )

    empty_declaration = next(d for d in DECLARED_COMPONENTS if d.notes == "")
    whitespace_notes = copy.deepcopy(baseline)
    for component in whitespace_notes["component_inventory"]:
        if component["spec_item"] == empty_declaration.spec_item:
            component["notes"] = "   "
    assert _placeholder_offences(whitespace_notes), (
        "whitespace-only notes must never be exempt, even on the declared-empty component"
    )


def test_the_drift_field_agrees_with_the_records_own_two_commits() -> None:
    """T-15-62: recomputes `commit_drift_from_pin` from the record's own `resolved_commit` and
    `recorded_pin` fields and asserts it agrees, in both directions -- never re-running git, so
    this cannot go red because `../ems` advanced."""
    ems = _record()["ems"]
    expected_drift = ems["resolved_commit"] != ems["recorded_pin"]
    assert ems["commit_drift_from_pin"] == expected_drift
    if expected_drift:
        assert ems["resolved_commit"] != ems["recorded_pin"]
    else:
        assert ems["resolved_commit"] == ems["recorded_pin"]


def test_both_dirty_counts_are_present_and_the_authoritative_one_is_named() -> None:
    """AUTH-01 / Claude's Discretion, made executable: both dirty-path counts are recorded, the
    filtered count never exceeds the raw one, the filter patterns are non-empty, and the named
    authoritative field is a real key on the `ems` object."""
    ems = _record()["ems"]
    assert isinstance(ems["dirty_path_count_raw"], int)
    assert isinstance(ems["dirty_path_count_filtered"], int)
    assert ems["dirty_path_count_filtered"] <= ems["dirty_path_count_raw"]
    assert len(ems["filtered_path_patterns"]) > 0
    assert ems["authoritative_dirty_path_count_field"] in ems


def test_every_ledger_rows_admission_agrees_with_its_own_classification() -> None:
    """T-15-61: recomputes each row's admission through `eligibility_authority_admission` and
    asserts the row's own `authority_admitted` / `authority_refusal_reason` match. A row claiming
    admission its own classification would not grant is the exact inversion AUTH-02 forbids."""
    record = _record()
    assert len(record["source_ledger"]) == 11
    for row in record["source_ledger"]:
        recomputed = eligibility_authority_admission(
            row["classification"], source_path=row["path"]
        )
        assert row["authority_admitted"] == recomputed["admitted"], row
        assert row["authority_refusal_reason"] == recomputed["refusal_reason"], row


def test_the_component_inventory_carries_seventeen_rows_one_per_spec_item() -> None:
    """D15-14: exactly 17 rows, `spec_item` values exactly `1..17` in ascending order (TEST-01's
    ordering precursor), no duplicate, and every `status` a member of `COMPONENT_STATUSES`."""
    components = _record()["component_inventory"]
    assert len(components) == 17
    spec_items = [c["spec_item"] for c in components]
    assert spec_items == sorted(spec_items)
    assert spec_items == list(range(1, 18)), spec_items
    assert len(set(spec_items)) == 17
    for component in components:
        assert component["status"] in COMPONENT_STATUSES, component


def _parse_component_inventory_table(text: str) -> list[tuple[int, str]]:
    """Parse `15-COMPONENT-INVENTORY.md` § 4's `| # | ... | Status | Notes |` table into
    `(spec_item, status)` pairs, reading only the first and seventh cell of every data row (a row
    whose first cell is a bare integer)."""
    pairs: list[tuple[int, str]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 7 or not cells[0].isdigit():
            continue
        pairs.append((int(cells[0]), cells[6]))
    return pairs


def test_the_record_agrees_with_the_written_component_inventory_document() -> None:
    """T-15-63: parses `15-COMPONENT-INVENTORY.md` § 4's own table and asserts its 17
    `(spec_item, status)` pairs equal the record's -- the written record SC4 grades and the
    machine record Phase 16 reads must not drift. Asserts the parse found 17 rows first, so a
    table-format change that silently stops matching cannot pass by finding nothing to compare."""
    text = INVENTORY_DOC_PATH.read_text(encoding="utf-8")
    written_pairs = _parse_component_inventory_table(text)
    assert len(written_pairs) == 17, f"parsed {len(written_pairs)} rows, expected 17"

    record_pairs = [
        (c["spec_item"], c["status"]) for c in _record()["component_inventory"]
    ]
    assert sorted(written_pairs) == sorted(record_pairs)


def _fake_ems_identity(*, provider_error: str) -> dict:
    """A synthetic `resolve_repository_identity`-shaped EMS identity with `commit: None` and the
    given `provider_error` -- the two legs CR-05's own fix must both block on, since
    `resolve_repository_identity` never leaves `commit` `None` with `provider_error` still `None`
    (every sub-resolver failure is named)."""
    return {
        "commit": None,
        "branch": "feature/ems-synthetic",
        "latest_tag": None,
        "tag_command": "git describe --tags --abbrev=0",
        "dirty_paths": (),
        "dirty_path_count_raw": None,
        "dirty_path_count_filtered": None,
        "dirty_path_count_unit": "status_porcelain_entry_untracked_normal",
        "filtered_path_patterns": (".pytest*",),
        "authoritative_dirty_path_count_field": "dirty_path_count_raw",
        "recorded_pin": demo0_authority_record.RECORDED_EMS_PIN,
        "commit_drift_from_pin": None,
        "provider_error": provider_error,
    }


def _fake_hayes_identity() -> dict:
    return {
        "commit": "a" * 40,
        "branch": "planning/aa4-d8-milestone",
        "latest_tag": None,
        "tag_command": "git describe --tags --abbrev=0",
        "dirty_paths": (),
        "dirty_path_count_raw": 0,
        "dirty_path_count_filtered": 0,
        "dirty_path_count_unit": "status_porcelain_entry_untracked_normal",
        "filtered_path_patterns": (".pytest*",),
        "authoritative_dirty_path_count_field": "dirty_path_count_raw",
        "recorded_pin": None,
        "commit_drift_from_pin": None,
        "provider_error": None,
    }


def test_an_unresolved_ems_commit_blocks_the_population_gate(monkeypatch) -> None:
    """CR-05: with the EMS identity's `commit` unresolved -- either `COMMIT_RESOLUTION_FAILED` or
    `REPOSITORY_CONFINEMENT_FAILED` -- `build_authority_record`'s own `population_gate_result` must
    be `BLOCKED` with `POPULATION_AUTHORITY_UNRESOLVED`, never a `READY_FOR_SPECIFICATION` computed
    from a working-tree (CANDIDATE) read of `../ems`'s real registry files (D15-01).
    `_source_ledger` and `_component_inventory` are stubbed to cheap, empty results so this test
    stays fast and never depends on their own real behaviour -- only the population leg is under
    test here."""
    monkeypatch.setattr(demo0_authority_record, "_source_ledger", lambda **_kwargs: [])
    monkeypatch.setattr(demo0_authority_record, "_component_inventory", lambda **_kwargs: [])

    for provider_error in ("COMMIT_RESOLUTION_FAILED", "REPOSITORY_CONFINEMENT_FAILED"):

        def _fake_resolve_repository_identity(
            *, repository_root, recorded_pin=None, _pe=provider_error
        ):
            if recorded_pin is not None:
                return _fake_ems_identity(provider_error=_pe)
            return _fake_hayes_identity()

        monkeypatch.setattr(
            demo0_authority_record,
            "resolve_repository_identity",
            _fake_resolve_repository_identity,
        )

        record = demo0_authority_record.build_authority_record(
            hayes_repository_root=REPO_ROOT, ems_repository_root=REPO_ROOT.parent / "ems"
        )
        gate = record["population_gate_result"]
        assert gate["DEMO_0_STATUS"] == "BLOCKED", (provider_error, gate)
        assert gate["BLOCKING_REASON"] is not None
        assert gate["BLOCKING_REASON"].startswith("POPULATION_AUTHORITY_UNRESOLVED:"), (
            provider_error,
            gate["BLOCKING_REASON"],
        )
        assert gate["VALIDATED_CONTROL_IDS"] == [], (provider_error, gate)


def test_a_population_load_failure_is_recorded_under_its_own_load_error(monkeypatch) -> None:
    """WR-15: a load failure at the resolved EMS commit must be recorded under its own named
    `load_error`, never collapsed into `POPULATION_CATALOG_MALFORMED`'s generic text. Since
    gap-closure plan `15-18` (GC-WR-01), `demo0_authority_record` no longer imports or calls
    `load_population_sources` at all -- the gate performs its own blob read -- so the seam this
    test synthetically fails has moved to `demo0_population_gate.load_population_sources` (the
    commit resolves normally; only the source load itself is synthetically failed).
    `_source_ledger`/`_component_inventory` are again stubbed for speed."""
    monkeypatch.setattr(demo0_authority_record, "_source_ledger", lambda **_kwargs: [])
    monkeypatch.setattr(demo0_authority_record, "_component_inventory", lambda **_kwargs: [])

    load_error = "LOAD_CATALOG_PARSE_FAILED: synthetic"

    def _fake_load_population_sources(*, ems_repository_root, commit):
        return {
            "catalog": None,
            "corroborator": None,
            "read_mode": "blob",
            "catalog_path": "registry/control_catalog.yaml",
            "corroborator_path": "registry/wave2d/scope.json",
            "load_error": load_error,
        }

    monkeypatch.setattr(
        demo0_population_gate, "load_population_sources", _fake_load_population_sources
    )

    record = demo0_authority_record.build_authority_record(
        hayes_repository_root=REPO_ROOT, ems_repository_root=REPO_ROOT.parent / "ems"
    )
    gate = record["population_gate_result"]
    assert gate["DEMO_0_STATUS"] == "BLOCKED", gate
    assert gate["BLOCKING_REASON"] is not None
    assert gate["BLOCKING_REASON"].startswith(load_error), gate["BLOCKING_REASON"]
    assert gate["load_error"] == load_error, gate


def _key_paths(node: object, path: str = "$") -> set[str]:
    """The recursive set of key paths in `node` -- dict keys and `[]` for list membership, never
    list-index-specific (a list whose item count differs run to run, e.g. `dirty_paths`-derived
    counts, must not spuriously widen this set)."""
    paths: set[str] = set()
    if isinstance(node, dict):
        for key, value in node.items():
            child = f"{path}.{key}"
            paths.add(child)
            paths |= _key_paths(value, child)
    elif isinstance(node, list):
        for value in node:
            paths |= _key_paths(value, f"{path}[]")
    return paths


def test_the_writer_refuses_a_schema_invalid_record(tmp_path) -> None:
    """IN-01: `write_authority_record` must validate before it ever opens the output path -- a
    schema-invalid record must never reach disk. Mutates a copy of the committed record so
    `ems.provider_error` is populated (WR-04's own `const: null` backstop), which the schema
    already rejects (plan 15-15) -- what's new here is that the *writer itself* must refuse, not
    merely a test that separately re-validates the file after the fact."""
    invalid_record = copy.deepcopy(_record())
    invalid_record["ems"]["provider_error"] = "STATUS_RESOLUTION_FAILED"
    output_path = tmp_path / "invalid.json"

    with pytest.raises(demo0_authority_record.AuthorityRecordInvalidError):
        demo0_authority_record.write_authority_record(invalid_record, output_path=output_path)

    assert not output_path.exists(), "a schema-invalid record was written to disk"


def test_the_record_is_reproducible_from_its_named_entry_point(tmp_path) -> None:
    """IN-01: the committed record must be reproducible from a named entry point, not only from an
    invocation nothing in the tree can repeat. `DEFAULT_OUTPUT_PATH` names the committed record's
    own path; `main` builds against this repository and `../ems`, writes, and returns `0`."""
    assert demo0_authority_record.DEFAULT_OUTPUT_PATH.as_posix().endswith(
        "generated/demo/demo_0_authority_record.json"
    ), demo0_authority_record.DEFAULT_OUTPUT_PATH

    output_path = tmp_path / "reproduced.json"
    exit_code = demo0_authority_record.main(["--output", str(output_path)])
    assert exit_code == 0

    written = json.loads(output_path.read_text(encoding="utf-8"))
    errors = list(Draft202012Validator(_schema()).iter_errors(written))
    assert errors == [], errors[:1]


def test_every_component_carries_structured_path_classifications() -> None:
    """IN-04 / WR-07 (directory half): every component row carries
    `discovered_path_classifications` -- a list of `{path, classification, reason}` dicts sorted
    by `path`, never a directory represented as one entry. Component 5's discovered directory
    (`src/hayes_verify/evaluator_families`) must be represented by one entry per file beneath it
    (`__pycache__` excluded), and the directory's own path must never itself appear as an entry."""
    fresh = demo0_authority_record.build_authority_record(
        hayes_repository_root=REPO_ROOT, ems_repository_root=REPO_ROOT.parent / "ems"
    )
    components = fresh["component_inventory"]
    assert len(components) == 17

    for component in components:
        classifications = component["discovered_path_classifications"]
        assert isinstance(classifications, list), component
        paths = [entry["path"] for entry in classifications]
        assert paths == sorted(paths), (component["spec_item"], paths)
        for entry in classifications:
            assert set(entry) == {"path", "classification", "reason"}, entry
            assert not (REPO_ROOT / entry["path"]).is_dir(), entry

    component_5 = next(c for c in components if c["spec_item"] == 5)
    classification_paths = {
        entry["path"] for entry in component_5["discovered_path_classifications"]
    }
    assert "src/hayes_verify/evaluator_families" not in classification_paths, classification_paths
    on_disk_files = {
        str(p.relative_to(REPO_ROOT)).replace("\\", "/")
        for p in (REPO_ROOT / "src/hayes_verify/evaluator_families").rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    }
    assert on_disk_files, "vacuous derivation -- no on-disk files found under evaluator_families"
    assert classification_paths == on_disk_files, (classification_paths, on_disk_files)


def test_the_dirty_count_unit_is_named() -> None:
    """WR-06: `ems.dirty_path_count_unit` must equal the reader's own declared unit
    (`demo0_git_reader.DIRTY_PATH_COUNT_UNIT`) -- named, not merely implied by prose."""
    from hayes_verify.demo0_git_reader import DIRTY_PATH_COUNT_UNIT

    fresh = demo0_authority_record.build_authority_record(
        hayes_repository_root=REPO_ROOT, ems_repository_root=REPO_ROOT.parent / "ems"
    )
    assert fresh["ems"]["dirty_path_count_unit"] == DIRTY_PATH_COUNT_UNIT


def test_a_freshly_built_record_has_the_same_key_structure_as_the_committed_one() -> None:
    """T-15-60: rebuilds the record live and compares **key structure only** -- the recursive set
    of key paths -- against the committed one. Deliberately never compares values: `../ems` is a
    live worktree whose commit, branch, tag and dirty count all move, and a value comparison would
    be permanently red within days (T-15-65). Asserts the derived key-path set is non-empty before
    comparing, so an accidentally-empty fresh build could not vacuously pass."""
    fresh = demo0_authority_record.build_authority_record(
        hayes_repository_root=REPO_ROOT, ems_repository_root=REPO_ROOT.parent / "ems"
    )
    fresh_keys = _key_paths(fresh)
    committed_keys = _key_paths(_record())
    assert len(fresh_keys) > 0, "fresh build produced no key paths -- vacuous derivation"
    assert fresh_keys == committed_keys


def _assert_sorted(items: list, *, label: str) -> None:
    assert list(items) == sorted(items), f"{label} is not sorted: {items!r}"


def test_every_collection_in_the_record_is_deterministically_ordered() -> None:
    """TEST-01's precursor (T-15-64): `component_inventory` sorted by `spec_item`; `source_ledger`
    in `CITED_SOURCE_PATHS`' own declared order (not re-sorted); `MISSING_CONTROL_IDS`,
    `DUPLICATE_CONTROL_IDS`, `filtered_path_patterns`, and every component's `discovered_paths`
    sorted."""
    record = _record()

    component_spec_items = [c["spec_item"] for c in record["component_inventory"]]
    _assert_sorted(component_spec_items, label="component_inventory spec_item order")

    ledger_paths = [row["path"] for row in record["source_ledger"]]
    declared_order = [path for _repository, path in demo0_authority_record.CITED_SOURCE_PATHS]
    assert ledger_paths == declared_order

    gate = record["population_gate_result"]
    _assert_sorted(gate["MISSING_CONTROL_IDS"], label="MISSING_CONTROL_IDS")
    _assert_sorted(gate["DUPLICATE_CONTROL_IDS"], label="DUPLICATE_CONTROL_IDS")
    _assert_sorted(record["ems"]["filtered_path_patterns"], label="ems.filtered_path_patterns")

    for component in record["component_inventory"]:
        _assert_sorted(
            component["discovered_paths"],
            label=f"component_inventory[{component['spec_item']}].discovered_paths",
        )
