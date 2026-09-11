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

import ast
import copy
import json
import os
import subprocess
from pathlib import Path
from typing import Final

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


def _deny_locked_scandir(original_scandir):
    def _deny(path=".", *args, **kwargs):
        if Path(str(path)).name == "locked":
            raise PermissionError(13, "synthetic access denied for GC2-WR-03", str(path))
        return original_scandir(path, *args, **kwargs)

    return _deny


def test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed(
    tmp_path, monkeypatch
) -> None:
    """GC2-WR-03: `_discovered_path_classifications` still called `full_path.rglob("*")` at HEAD,
    which silently swallows a `PermissionError` walking an unreadable subdirectory on this
    platform (15-REVIEW-GAPCLOSURE-2.md's own measurement). A read failure under a discovered
    directory must surface as one `UNRESOLVED` / `SOURCE_READ_FAILED` entry for the directory
    itself, never narrowed to whatever happened to be readable. `os.scandir` is monkeypatched to
    deny a directory literally named `locked` -- never a real permission bit, never the repository
    tree.

    Leg (a): `comp/a.py` committed, `comp/locked/b.py` untracked, `comp/locked/` denied.
    `_discovered_path_classifications(("comp",), repository_root=root)` must return exactly one
    entry: `comp`, `UNRESOLVED`, `SOURCE_READ_FAILED`, and `_component_git_tracking_note` of it
    must be non-empty and name `comp` and `SOURCE_READ_FAILED`. On HEAD this returns only
    `comp/a.py` as `PUBLISHED` with an empty note -- fails with `AssertionError`. Behavioural.

    Leg (b): the same fixture, monkeypatch removed -- non-vacuity, proving the fixture itself is
    not unmatchable regardless of the walker: `comp/a.py` `PUBLISHED`, `comp/locked/b.py`
    `CANDIDATE`.

    Leg (c): the discovered path itself is the denied directory (`locked`, with a committed file
    beneath it) -- one `UNRESOLVED` / `SOURCE_READ_FAILED` entry.

    Leg (d): the module's walker is monkeypatched to raise `FileNotFoundError` -- a directory
    vanishing between the `is_dir` check and the walk -- one `UNRESOLVED` / `SOURCE_READ_FAILED`
    entry.

    Leg (e): leg (a)'s entry validates, with zero errors, against the schema's
    `discovered_path_classifications` item subschema.
    """
    original_scandir = os.scandir

    root = _init_scratch_repository(tmp_path)
    _scratch_commit(root, "comp/a.py", "a = 1\n", "a")
    (root / "comp" / "locked").mkdir(parents=True, exist_ok=True)
    (root / "comp" / "locked" / "b.py").write_text("b = 1\n", encoding="utf-8")

    # Leg (a).
    with monkeypatch.context() as m:
        m.setattr(os, "scandir", _deny_locked_scandir(original_scandir))
        denied = demo0_authority_record._discovered_path_classifications(
            ("comp",), repository_root=root
        )
    assert denied == [
        {"path": "comp", "classification": "UNRESOLVED", "reason": "SOURCE_READ_FAILED"}
    ], denied
    note = demo0_authority_record._component_git_tracking_note(denied)
    assert note != "", "note must be non-empty when a walk failed"
    assert "comp" in note, note
    assert "SOURCE_READ_FAILED" in note, note

    # Leg (b): non-vacuity, monkeypatch removed.
    readable = demo0_authority_record._discovered_path_classifications(
        ("comp",), repository_root=root
    )
    readable_by_path = {entry["path"]: entry for entry in readable}
    assert readable_by_path["comp/a.py"]["classification"] == "PUBLISHED", readable
    assert readable_by_path["comp/locked/b.py"]["classification"] == "CANDIDATE", readable

    # Leg (c): the discovered path itself is the denied directory.
    _scratch_commit(root, "locked/c.py", "c = 1\n", "c")
    with monkeypatch.context() as m:
        m.setattr(os, "scandir", _deny_locked_scandir(original_scandir))
        denied_self = demo0_authority_record._discovered_path_classifications(
            ("locked",), repository_root=root
        )
    assert denied_self == [
        {"path": "locked", "classification": "UNRESOLVED", "reason": "SOURCE_READ_FAILED"}
    ], denied_self

    # Leg (d): the walker vanishes between the is_dir check and the walk.
    def _raise_file_not_found(base):
        raise FileNotFoundError(2, "synthetic vanished directory for GC2-WR-03", str(base))

    with monkeypatch.context() as m:
        m.setattr(demo0_authority_record, "_walk_files", _raise_file_not_found)
        vanished = demo0_authority_record._discovered_path_classifications(
            ("comp",), repository_root=root
        )
    assert vanished == [
        {"path": "comp", "classification": "UNRESOLVED", "reason": "SOURCE_READ_FAILED"}
    ], vanished

    # Leg (e): the denied entry validates against the schema's own item subschema.
    item_schema = _schema()["properties"]["component_inventory"]["items"]["properties"][
        "discovered_path_classifications"
    ]["items"]
    errors = list(Draft202012Validator(item_schema).iter_errors(denied[0]))
    assert errors == [], errors


def test_no_demo0_module_expands_a_directory_with_rglob() -> None:
    """GC2-WR-03's structural half: no `src/hayes_verify/demo0_*.py` module may expand a directory
    with `rglob` or a recursive (`**`) glob -- `pathlib.rglob` silently swallows a
    `PermissionError` walking an unreadable subdirectory on this platform, exactly the fail-open
    this plan closes. An AST pass reports any call whose function is an attribute named `rglob`,
    or a `glob` attribute call whose first argument is a string constant containing a double star.
    On HEAD, `demo0_authority_record.py` line 366 calls `full_path.rglob("*")`, so this reports
    that one site and fails with `AssertionError`. Behavioural. Asserts at least 5 modules were
    scanned (measured: exactly 5 `demo0_*.py` modules exist in the tree today, not the 6 the plan
    guessed -- GC2-WR-03 override rule 10), so the assertion cannot pass vacuously on an empty
    glob."""

    def _offending_calls(source: str, module_name: str) -> set[tuple[str, int]]:
        tree = ast.parse(source)
        offences: set[tuple[str, int]] = set()
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            func = node.func
            if not isinstance(func, ast.Attribute):
                continue
            if func.attr == "rglob":
                offences.add((module_name, node.lineno))
            elif func.attr == "glob" and node.args:
                first = node.args[0]
                if (
                    isinstance(first, ast.Constant)
                    and isinstance(first.value, str)
                    and "**" in first.value
                ):
                    offences.add((module_name, node.lineno))
        return offences

    demo0_dir = REPO_ROOT / "src" / "hayes_verify"
    modules = sorted(demo0_dir.glob("demo0_*.py"))
    assert len(modules) >= 5, f"vacuous scan -- only {len(modules)} demo0_*.py modules found"

    found: set[tuple[str, int]] = set()
    for module_path in modules:
        source = module_path.read_text(encoding="utf-8")
        found |= _offending_calls(source, module_path.stem)

    assert found == set(), f"rglob/recursive-glob directory expansion found at: {sorted(found)}"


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


# ---------------------------------------------------------------------------------------------
# Plan 15-22 (GC-WR-02, reader-backed layer): classify_source_with_activation_record
# ---------------------------------------------------------------------------------------------

_SCRATCH_WRITE_CONFIG: Final[tuple[str, ...]] = (
    "-c",
    "user.name=s",
    "-c",
    "user.email=s@invalid",
    "-c",
    "core.hooksPath=",
    "-c",
    "commit.gpgsign=false",
)


def _init_scratch_repository(base: Path, name: str = "scratch") -> Path:
    """A throwaway git repository under pytest's own `tmp_path` -- never `../ems`, never this
    repository -- copy-and-scoped from `tests/test_demo0_git_reader.py::_scratch_repository`
    (never imported: this module's own git writes must not depend on that file's fixtures).

    Sets repository-level `core.autocrlf=false`, unlike that sibling helper's own `true` (which
    deliberately reproduces a racy-index symptom for a different test). Measured on this machine:
    this repository's ambient `--system` gitconfig carries `core.autocrlf=true`; the reader's own
    `path_git_state` forces `GIT_CONFIG_NOSYSTEM=1` on every reader call (GC2-IN-07 -- not only
    `status`; closing off that system config on every call this module makes) while this helper's
    own `add`/`commit` calls run with no such override and therefore see the ambient `true` -- an
    asymmetry that made a freshly committed, byte-identical file read `modified: True` immediately
    after commit. An explicit repository-level `false` is read identically by both call sites
    regardless of `GIT_CONFIG_NOSYSTEM`, closing the asymmetry."""
    root = base / name
    root.mkdir()
    subprocess.run(
        ["git", "-c", "init.defaultBranch=main", "init", str(root)],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-C", str(root), "config", "core.autocrlf", "false"],
        check=True,
        capture_output=True,
    )
    return root


def _scratch_commit(root: Path, relative_path: str, content: str, message: str) -> None:
    """Writes `content` to `relative_path` under `root` and commits it, with `-c user.name=s -c
    user.email=s@invalid -c core.hooksPath= -c commit.gpgsign=false`, per this plan's own
    standing rules -- the only write path this section's tests use."""
    full_path = root / relative_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_text(content, encoding="utf-8")
    subprocess.run(
        ["git", "-C", str(root), *_SCRATCH_WRITE_CONFIG, "add", relative_path],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-C", str(root), *_SCRATCH_WRITE_CONFIG, "commit", "-m", message],
        check=True,
        capture_output=True,
    )


_SOURCE_PATH: Final[str] = "registry/source.json"
_RECORD_PATH: Final[str] = "records/activation.json"


def _baseline_record_content(
    source_path: str = _SOURCE_PATH, record_path: str = _RECORD_PATH
) -> str:
    return json.dumps(
        {"activation_record_path": record_path, "activated_source_path": source_path}
    )


def _baseline_scratch_repository(base: Path, name: str = "baseline") -> Path:
    """A scratch repository holding `registry/source.json` (committed, clean) and
    `records/activation.json` (committed, clean, bound to the source) -- this section's own
    `<behavior>`-specified baseline, used by every leg unless a leg says otherwise."""
    root = _init_scratch_repository(base, name)
    _scratch_commit(root, _SOURCE_PATH, '{"k": "v"}\n', "source")
    _scratch_commit(root, _RECORD_PATH, _baseline_record_content() + "\n", "record")
    return root


def test_the_reader_backed_resolver_activates_only_a_committed_record_bound_to_the_source(
    monkeypatch, tmp_path
) -> None:
    """GC-WR-02 (reader-backed layer): the only impure producer of activation facts,
    `classify_source_with_activation_record`, reads the record's git state and committed blob
    content from the repository itself, never from a caller-supplied dict. Legs (a)-(d) are this
    section's own `<behavior>`; leg (e) spies on the module's own `read_blob_bytes_at` and on
    `Path.open`/`Path.read_text` to prove the record's content is read from the blob, never the
    working tree."""
    # (a) baseline: committed, clean record bound to a committed, clean source -> ACTIVATED.
    root_a = _baseline_scratch_repository(tmp_path, "leg_a")
    result_a = demo0_authority_record.classify_source_with_activation_record(
        _SOURCE_PATH, activation_record_path=_RECORD_PATH, repository_root=root_a
    )
    assert result_a["classification"] == "ACTIVATED", result_a
    assert result_a["reason"] == "SOURCE_ACTIVATED_BY_PUBLISHED_RECORD", result_a

    # (b) committed record naming another source -> PUBLISHED.
    root_b = _init_scratch_repository(tmp_path, "leg_b")
    _scratch_commit(root_b, _SOURCE_PATH, '{"k": "v"}\n', "source")
    other_record = json.dumps(
        {"activation_record_path": _RECORD_PATH, "activated_source_path": "registry/other.json"}
    )
    _scratch_commit(root_b, _RECORD_PATH, other_record + "\n", "record")
    result_b = demo0_authority_record.classify_source_with_activation_record(
        _SOURCE_PATH, activation_record_path=_RECORD_PATH, repository_root=root_b
    )
    assert result_b["classification"] == "PUBLISHED", result_b

    # (c) the committed record modified in the working tree -> PUBLISHED (the record's own state
    # is not PUBLISHED, even though the resolver's blob read still sees the committed content).
    root_c = _baseline_scratch_repository(tmp_path, "leg_c")
    (root_c / _RECORD_PATH).write_text(_baseline_record_content() + "\nmodified\n", "utf-8")
    result_c = demo0_authority_record.classify_source_with_activation_record(
        _SOURCE_PATH, activation_record_path=_RECORD_PATH, repository_root=root_c
    )
    assert result_c["classification"] == "PUBLISHED", result_c

    # (d) an untracked record file -> PUBLISHED (no blob exists at HEAD for that path).
    root_d = _init_scratch_repository(tmp_path, "leg_d")
    _scratch_commit(root_d, _SOURCE_PATH, '{"k": "v"}\n', "source")
    record_full_path = root_d / _RECORD_PATH
    record_full_path.parent.mkdir(parents=True, exist_ok=True)
    record_full_path.write_text(_baseline_record_content() + "\n", encoding="utf-8")
    result_d = demo0_authority_record.classify_source_with_activation_record(
        _SOURCE_PATH, activation_record_path=_RECORD_PATH, repository_root=root_d
    )
    assert result_d["classification"] == "PUBLISHED", result_d

    # (e) spies: read_blob_bytes_at called exactly once, at HEAD, for the record path; the
    # record path is never opened from the working tree.
    root_e = _baseline_scratch_repository(tmp_path, "leg_e")
    read_blob_calls: list[tuple[str, str]] = []
    real_read_blob_bytes_at = demo0_authority_record.read_blob_bytes_at

    def _spy_read_blob_bytes_at(commit, path, *, repository_root):
        read_blob_calls.append((commit, path))
        return real_read_blob_bytes_at(commit, path, repository_root=repository_root)

    monkeypatch.setattr(demo0_authority_record, "read_blob_bytes_at", _spy_read_blob_bytes_at)

    tree_opens: list[str] = []
    real_path_open = Path.open
    real_path_read_text = Path.read_text

    def _touches_record(path_obj: Path) -> bool:
        return str(path_obj).replace("\\", "/").endswith(_RECORD_PATH)

    def _spy_path_open(self, *args, **kwargs):
        if _touches_record(self):
            tree_opens.append(str(self))
        return real_path_open(self, *args, **kwargs)

    def _spy_path_read_text(self, *args, **kwargs):
        if _touches_record(self):
            tree_opens.append(str(self))
        return real_path_read_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, "open", _spy_path_open)
    monkeypatch.setattr(Path, "read_text", _spy_path_read_text)

    head_commit = demo0_authority_record.resolve_head_commit(repository_root=root_e)["commit"]

    result_e = demo0_authority_record.classify_source_with_activation_record(
        _SOURCE_PATH, activation_record_path=_RECORD_PATH, repository_root=root_e
    )

    assert result_e["classification"] == "ACTIVATED", result_e
    assert read_blob_calls == [(head_commit, _RECORD_PATH)], read_blob_calls
    assert tree_opens == [], (
        f"the record path was opened from the working tree, not only the committed blob: "
        f"{tree_opens}"
    )


def test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path(
    monkeypatch, tmp_path
) -> None:
    """GC-WR-02: a self-naming, a nonexistent, and a `..`/absolute/NUL-carrying record path must
    never activate their source through the resolver -- each gives PUBLISHED. For the
    self-naming and escaping legs, a spy on the module's own `path_git_state` proves the record
    path is never separately measured (T-15-333/T-15-334)."""
    real_path_git_state = demo0_authority_record.path_git_state

    # Self-naming leg: activation_record_path == source_path.
    root_self = _init_scratch_repository(tmp_path, "self_naming")
    self_naming_path = "registry/self.json"
    self_content = json.dumps(
        {"activation_record_path": self_naming_path, "activated_source_path": self_naming_path}
    )
    _scratch_commit(root_self, self_naming_path, self_content + "\n", "self")

    self_calls: list[str] = []

    def _spy_self(path, *, repository_root, _calls=self_calls):
        _calls.append(path)
        return real_path_git_state(path, repository_root=repository_root)

    monkeypatch.setattr(demo0_authority_record, "path_git_state", _spy_self)

    result_self = demo0_authority_record.classify_source_with_activation_record(
        self_naming_path, activation_record_path=self_naming_path, repository_root=root_self
    )
    assert result_self["classification"] == "PUBLISHED", result_self
    assert self_calls == [self_naming_path], (
        "a self-naming record must measure the source's own path exactly once, and must never "
        f"issue a second, record-specific call: {self_calls}"
    )

    # Self-naming leg, GC2-WR-01: the record names the leading-dot-slash spelling of its own
    # path as both activation_record_path and activated_source_path. A blob spy proves the
    # record is never read either, on top of the path_git_state spy above.
    root_self_dotslash = _init_scratch_repository(tmp_path, "self_naming_dotslash")
    self_dotslash_source_path = "registry/source.json"
    self_dotslash_spelling = "./" + self_dotslash_source_path
    self_dotslash_content = json.dumps(
        {
            "activation_record_path": self_dotslash_spelling,
            "activated_source_path": self_dotslash_source_path,
        }
    )
    _scratch_commit(
        root_self_dotslash, self_dotslash_source_path, self_dotslash_content + "\n", "self"
    )

    self_dotslash_calls: list[str] = []

    def _spy_self_dotslash(path, *, repository_root, _calls=self_dotslash_calls):
        _calls.append(path)
        return real_path_git_state(path, repository_root=repository_root)

    monkeypatch.setattr(demo0_authority_record, "path_git_state", _spy_self_dotslash)

    self_dotslash_blob_calls: list[str] = []
    real_read_blob_bytes_at = demo0_authority_record.read_blob_bytes_at

    def _spy_self_dotslash_blob(commit, path, *, repository_root, _calls=self_dotslash_blob_calls):
        _calls.append(path)
        return real_read_blob_bytes_at(commit, path, repository_root=repository_root)

    monkeypatch.setattr(demo0_authority_record, "read_blob_bytes_at", _spy_self_dotslash_blob)

    result_self_dotslash = demo0_authority_record.classify_source_with_activation_record(
        self_dotslash_source_path,
        activation_record_path=self_dotslash_spelling,
        repository_root=root_self_dotslash,
    )
    assert result_self_dotslash["classification"] == "PUBLISHED", result_self_dotslash
    assert self_dotslash_calls == [self_dotslash_source_path], (
        "a leading-dot-slash self-naming record must measure the source's own path exactly "
        f"once, and must never issue a second, record-specific call: {self_dotslash_calls}"
    )
    assert self_dotslash_blob_calls == [], (
        "a leading-dot-slash self-naming record path must never be read: "
        f"{self_dotslash_blob_calls}"
    )
    monkeypatch.setattr(demo0_authority_record, "read_blob_bytes_at", real_read_blob_bytes_at)

    # Nonexistent record path leg: relative, not self-naming, never committed.
    root_missing = _init_scratch_repository(tmp_path, "missing_record")
    _scratch_commit(root_missing, _SOURCE_PATH, '{"k": "v"}\n', "source")
    missing_record_path = "no/such/record.json"

    result_missing = demo0_authority_record.classify_source_with_activation_record(
        _SOURCE_PATH, activation_record_path=missing_record_path, repository_root=root_missing
    )
    assert result_missing["classification"] == "PUBLISHED", result_missing

    # Escaping-path legs: is_repository_relative_path refuses each before path_git_state is ever
    # called for the record path.
    root_escaping = _init_scratch_repository(tmp_path, "escaping")
    _scratch_commit(root_escaping, _SOURCE_PATH, '{"k": "v"}\n', "source")

    for escaping_path in ("../outside.json", "/abs.json", "a\x00b.json"):
        escaping_calls: list[str] = []

        def _spy_escaping(path, *, repository_root, _calls=escaping_calls):
            _calls.append(path)
            return real_path_git_state(path, repository_root=repository_root)

        monkeypatch.setattr(demo0_authority_record, "path_git_state", _spy_escaping)

        result_escaping = demo0_authority_record.classify_source_with_activation_record(
            _SOURCE_PATH, activation_record_path=escaping_path, repository_root=root_escaping
        )
        assert result_escaping["classification"] == "PUBLISHED", (escaping_path, result_escaping)
        assert escaping_calls == [_SOURCE_PATH], (
            f"escaping record path {escaping_path!r} must never reach a path_git_state call for "
            f"the record itself: {escaping_calls}"
        )


# GC2-WR-01: five spellings of the record's own path, none of them self-naming (the record names
# a different file than the source). A baseline scratch repository commits the record at its
# canonical path (_RECORD_PATH) but the record's own content declares one of these spellings as
# its `activation_record_path` -- so if the resolver, called with that same spelling, could
# resolve it to the same committed blob, the binding would be self-consistent.
_NON_CANONICAL_RESOLVER_RECORD_SPELLINGS: Final[tuple[tuple[str, str], ...]] = (
    ("leading dot-slash", "./" + _RECORD_PATH),
    ("doubled separator", "records//activation.json"),
    ("interior dot segment", "records/./activation.json"),
    ("backslash", "records\\activation.json"),
    ("trailing separator", _RECORD_PATH + "/"),
)


def test_the_reader_backed_resolver_refuses_every_non_canonical_record_spelling(
    monkeypatch, tmp_path
) -> None:
    """GC2-WR-01: a record whose own `activation_record_path` is not already in canonical form
    must never activate the source through the resolver, and -- refuse before any read -- the
    resolver must never call `path_git_state` or `read_blob_bytes_at` for the record's own
    spelled path at all. Each leg gives `PUBLISHED`, a spy on `path_git_state` records only the
    source path, and a spy on `read_blob_bytes_at` records no call."""
    real_path_git_state = demo0_authority_record.path_git_state
    real_read_blob_bytes_at = demo0_authority_record.read_blob_bytes_at

    for label, spelling in _NON_CANONICAL_RESOLVER_RECORD_SPELLINGS:
        root = _init_scratch_repository(tmp_path, label.replace(" ", "_"))
        _scratch_commit(root, _SOURCE_PATH, '{"k": "v"}\n', "source")
        record_content = json.dumps(
            {"activation_record_path": spelling, "activated_source_path": _SOURCE_PATH}
        )
        _scratch_commit(root, _RECORD_PATH, record_content + "\n", "record")

        path_calls: list[str] = []

        def _spy_path_git_state(path, *, repository_root, _calls=path_calls):
            _calls.append(path)
            return real_path_git_state(path, repository_root=repository_root)

        blob_calls: list[str] = []

        def _spy_read_blob_bytes_at(commit, path, *, repository_root, _calls=blob_calls):
            _calls.append(path)
            return real_read_blob_bytes_at(commit, path, repository_root=repository_root)

        monkeypatch.setattr(demo0_authority_record, "path_git_state", _spy_path_git_state)
        monkeypatch.setattr(
            demo0_authority_record, "read_blob_bytes_at", _spy_read_blob_bytes_at
        )

        result = demo0_authority_record.classify_source_with_activation_record(
            _SOURCE_PATH, activation_record_path=spelling, repository_root=root
        )
        assert result["classification"] == "PUBLISHED", (label, spelling, result)
        assert path_calls == [_SOURCE_PATH], (
            f"non-canonical record spelling {label} ({spelling!r}) must never reach a "
            f"path_git_state call for the record itself: {path_calls}"
        )
        assert blob_calls == [], (
            f"non-canonical record spelling {label} ({spelling!r}) must never be read: "
            f"{blob_calls}"
        )

        monkeypatch.setattr(demo0_authority_record, "path_git_state", real_path_git_state)
        monkeypatch.setattr(
            demo0_authority_record, "read_blob_bytes_at", real_read_blob_bytes_at
        )


def test_the_reader_backed_resolver_never_raises_a_candidate_row_d15_19(tmp_path) -> None:
    """D15-19 (option C), re-verified through the resolver: a draft-named, untracked, or
    tracked-but-modified source stays CANDIDATE even with a valid, committed record bound to it
    -- an activation record can never raise any of these three rows past their own precedence."""
    # Draft-named, committed, clean source.
    root_draft = _init_scratch_repository(tmp_path, "draft")
    draft_source_path = "registry/policy.draft.json"
    _scratch_commit(root_draft, draft_source_path, '{"k": "v"}\n', "source")
    draft_record_path = "records/activation.json"
    draft_record_content = json.dumps(
        {"activation_record_path": draft_record_path, "activated_source_path": draft_source_path}
    )
    _scratch_commit(root_draft, draft_record_path, draft_record_content + "\n", "record")

    result_draft = demo0_authority_record.classify_source_with_activation_record(
        draft_source_path, activation_record_path=draft_record_path, repository_root=root_draft
    )
    assert result_draft["classification"] == "CANDIDATE", result_draft
    assert result_draft["reason"] == "SOURCE_DRAFT_NAMED", result_draft

    # Untracked source, valid committed record bound to it.
    root_untracked = _init_scratch_repository(tmp_path, "untracked")
    untracked_source_path = "registry/untracked_source.json"
    untracked_full = root_untracked / untracked_source_path
    untracked_full.parent.mkdir(parents=True, exist_ok=True)
    untracked_full.write_text('{"k": "v"}\n', encoding="utf-8")  # never committed
    untracked_record_path = "records/activation.json"
    untracked_record_content = json.dumps(
        {
            "activation_record_path": untracked_record_path,
            "activated_source_path": untracked_source_path,
        }
    )
    _scratch_commit(root_untracked, untracked_record_path, untracked_record_content + "\n", "rec")

    result_untracked = demo0_authority_record.classify_source_with_activation_record(
        untracked_source_path,
        activation_record_path=untracked_record_path,
        repository_root=root_untracked,
    )
    assert result_untracked["classification"] == "CANDIDATE", result_untracked
    assert result_untracked["reason"] == "SOURCE_UNTRACKED", result_untracked

    # Tracked-but-modified source, valid committed record bound to it.
    root_modified = _init_scratch_repository(tmp_path, "modified")
    modified_source_path = "registry/modified_source.json"
    _scratch_commit(root_modified, modified_source_path, '{"k": "v"}\n', "source")
    (root_modified / modified_source_path).write_text('{"k": "changed"}\n', encoding="utf-8")
    modified_record_path = "records/activation.json"
    modified_record_content = json.dumps(
        {
            "activation_record_path": modified_record_path,
            "activated_source_path": modified_source_path,
        }
    )
    _scratch_commit(root_modified, modified_record_path, modified_record_content + "\n", "rec")

    result_modified = demo0_authority_record.classify_source_with_activation_record(
        modified_source_path,
        activation_record_path=modified_record_path,
        repository_root=root_modified,
    )
    assert result_modified["classification"] == "CANDIDATE", result_modified
    assert result_modified["reason"] == "SOURCE_TRACKED_BUT_MODIFIED", result_modified


# ---------------------------------------------------------------------------------------------
# Plan 15-22 Task 2: the AST guard pinning classify_source_with_activation_record as the only
# production source of activation facts
# ---------------------------------------------------------------------------------------------

_ACTIVATION_FACT_KEYWORDS: Final[frozenset[str]] = frozenset(
    {"activation_record", "activation_record_git_state", "record_git_state"}
)

_ACTIVATION_FACT_ALLOWLIST: Final[frozenset[tuple[str, str]]] = frozenset(
    {
        ("demo0_authority_record", "classify_source_with_activation_record"),
        ("demo0_source_classifier", "classify_from_git_state"),
        ("demo0_source_classifier", "classify_source"),
    }
)

# GC2-IN-02: the three names whose double-star unpacking, or aliased import, must also be caught
# -- the guard's own reason for existing (T-15-337) is that these three are the only production
# producers of an activation fact, so a call reaching one of them by any shape is a site.
_ACTIVATION_FACT_CALLEES: Final[frozenset[str]] = frozenset(
    {"classify_source", "classify_from_git_state", "published_activation_record"}
)


def _callee_name(func: ast.expr) -> str | None:
    """The plain name a call's function expression resolves to -- `f()` yields `f`'s `id`,
    `obj.f()` yields `f`'s `attr`; anything else (a call result, a subscript, ...) yields `None`,
    since no static name exists to compare against `_ACTIVATION_FACT_CALLEES`."""
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        return func.attr
    return None


class _ActivationFactCallVisitor(ast.NodeVisitor):
    """Walks a parsed module, collecting one `(module_name, enclosing_function_name)` tuple per
    `ast.Call` node carrying at least one keyword named in `_ACTIVATION_FACT_KEYWORDS` -- a
    module-level call (outside any `def`) yields `"<module>"`. GC2-IN-02 widens this two ways:

    1. A `**kw` unpacking keyword (`kw.arg is None`) also counts as a site, when the call's own
       callee name is one of `_ACTIVATION_FACT_CALLEES` -- `visit_Call` cannot see *inside* the
       unpacked dict, so it trusts the callee name instead, exactly as the direct-keyword check
       trusts the keyword's own name.
    2. `visit_ImportFrom` records `(module_name, "<alias:NAME>")` whenever one of
       `_ACTIVATION_FACT_CALLEES` is imported under an `asname` different from itself -- an alias
       that reaches the sink under a name no keyword-based or callee-name check would recognise as
       the original."""

    def __init__(self, module_name: str) -> None:
        self._module_name = module_name
        self._function_stack: list[str] = []
        self.sites: set[tuple[str, str]] = set()

    def _enclosing(self) -> str:
        return self._function_stack[-1] if self._function_stack else "<module>"

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_Call(self, node: ast.Call) -> None:
        keyword_names = {kw.arg for kw in node.keywords if kw.arg is not None}
        has_unpacking = any(kw.arg is None for kw in node.keywords)
        is_unpacked_callee = has_unpacking and _callee_name(node.func) in _ACTIVATION_FACT_CALLEES
        if (keyword_names & _ACTIVATION_FACT_KEYWORDS) or is_unpacked_callee:
            self.sites.add((self._module_name, self._enclosing()))
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        for alias in node.names:
            if (
                alias.name in _ACTIVATION_FACT_CALLEES
                and alias.asname is not None
                and alias.asname != alias.name
            ):
                self.sites.add((self._module_name, f"<alias:{alias.asname}>"))
        self.generic_visit(node)


def _activation_fact_call_sites(source: str, module_name: str) -> set[tuple[str, str]]:
    """Parses `source` with `ast` and returns one `(module_name, enclosing_function_name)` tuple
    per call site supplying an activation-fact keyword -- structural, never a text search, so a
    renamed-but-equivalent call site is still caught."""
    tree = ast.parse(source)
    visitor = _ActivationFactCallVisitor(module_name)
    visitor.visit(tree)
    return visitor.sites


def _activation_fact_scanned_modules() -> tuple[Path, ...]:
    """GC2-IN-02: every production module the activation-fact guard reads, sorted -- every
    `src/hayes_verify/*.py` module, not only `demo0_*.py`. Widened from the original `demo0_*.py`
    glob (Task 2 Step A's own behaviour-preserving extraction) because a non-`demo0_*` module
    (a later phase's row builder, for instance) is exactly as capable of fabricating an activation
    fact as a `demo0_*` one, and the narrower glob left it unscanned."""
    demo0_dir = REPO_ROOT / "src" / "hayes_verify"
    return tuple(sorted(demo0_dir.glob("*.py")))


def test_only_the_reader_backed_resolver_supplies_activation_facts() -> None:
    """GC-WR-02 / D15-09: the only production call sites across `src/hayes_verify/*.py`
    that ever supply `activation_record` / `activation_record_git_state` / `record_git_state`
    are this plan's reader-backed resolver, and the classifier's own internal forwarding
    (`classify_from_git_state` -> `classify_source` -> `published_activation_record`). Fails in
    both directions: a new call site anywhere, or a pinned site that no longer exists."""
    found: set[tuple[str, str]] = set()
    for module_path in _activation_fact_scanned_modules():
        source = module_path.read_text(encoding="utf-8")
        found |= _activation_fact_call_sites(source, module_path.stem)

    assert found == _ACTIVATION_FACT_ALLOWLIST, (
        "activation facts crossed a production call site outside the pinned allowlist -- "
        f"found: {sorted(found)}, allowlist: {sorted(_ACTIVATION_FACT_ALLOWLIST)}"
    )


def test_the_activation_fact_guard_flags_a_call_outside_the_allowlist() -> None:
    """Non-vacuity: `_activation_fact_call_sites` genuinely detects a forbidden call site, not
    merely agreeing with the real tree by coincidence.

    Direct-keyword leg: a synthetic source whose `_source_ledger` function hand-builds activation
    facts must be reported.

    Leg (i) (GC2-IN-02, `**` unpacking): a synthetic `_source_ledger` builds a dict of activation
    facts and calls `classify_from_git_state(p, s, **kw)` -- the double-star form the direct-
    keyword check cannot see (`kw.arg is None` for a `**kw` keyword). Must also report
    `("demo0_authority_record", "_source_ledger")`. On HEAD (`visit_Call` collecting only
    `kw.arg is not None`) this is not reported -- fails with `AssertionError`. Behavioural.

    Leg (ii) (GC2-IN-02, aliased import): a synthetic module imports `classify_from_git_state`
    from the classifier under a different local name. The helper must report an alias site for
    that module. On HEAD (no `visit_ImportFrom`) this is not reported -- fails with
    `AssertionError`. Behavioural.
    """
    synthetic_source = (
        "def _source_ledger():\n"
        "    return classify_from_git_state(\n"
        "        p, s, activation_record={}, activation_record_git_state={}\n"
        "    )\n"
    )
    sites = _activation_fact_call_sites(synthetic_source, "demo0_authority_record")
    assert ("demo0_authority_record", "_source_ledger") in sites, sites

    unpacking_source = (
        "def _source_ledger():\n"
        "    kw = {'activation_record': {}, 'activation_record_git_state': {}}\n"
        "    return classify_from_git_state(p, s, **kw)\n"
    )
    unpacking_sites = _activation_fact_call_sites(unpacking_source, "demo0_authority_record")
    assert ("demo0_authority_record", "_source_ledger") in unpacking_sites, unpacking_sites

    alias_source = (
        "from hayes_verify.demo0_source_classifier import classify_from_git_state as _cfgs\n"
    )
    alias_sites = _activation_fact_call_sites(alias_source, "some_other_module")
    assert any(
        module_name == "some_other_module" and site.startswith("<alias:")
        for module_name, site in alias_sites
    ), alias_sites


def test_the_activation_fact_guard_reaches_every_production_module() -> None:
    """GC2-IN-02: the set of names `_activation_fact_scanned_modules()` reads must equal every
    `src/hayes_verify/*.py` module name, derived independently by this test's own glob -- not
    merely `demo0_*.py`. On the Step A helper (still scoped to `demo0_*.py`) this fails, naming
    exactly the non-demo0 modules missed. Behavioural. Asserts at least 29 modules were found by
    the independent glob, so the comparison cannot pass vacuously."""
    scanned_names = {module_path.name for module_path in _activation_fact_scanned_modules()}
    every_module_name = {
        module_path.name for module_path in (REPO_ROOT / "src" / "hayes_verify").glob("*.py")
    }
    assert len(every_module_name) >= 29, (
        f"vacuous scan -- only {len(every_module_name)} src/hayes_verify/*.py modules found"
    )
    assert scanned_names == every_module_name, (
        "the activation-fact guard misses production modules: "
        f"{sorted(every_module_name - scanned_names)}"
    )


# ------------------------------------------------------------------------------------------
# GC-WR-04 items 7-8, GC-IN-05, GC-IN-06 (plan 15-24) -- the two contradictions the schema cannot
# express, an interrupted write's blast radius, and main's named exit for an unwritable record.
# ------------------------------------------------------------------------------------------


def test_the_writer_refuses_a_drift_flag_that_contradicts_the_two_commits(tmp_path) -> None:
    """GC-WR-04 item 7: `commit_drift_from_pin` must agree with whether `resolved_commit` actually
    differs from `recorded_pin`. This cross-field relationship cannot be expressed in JSON Schema;
    on current code the writer performs no such check at all, so the record is written unchanged --
    behavioural, not an API-shape RED."""
    record = copy.deepcopy(_record())
    record["ems"]["commit_drift_from_pin"] = not record["ems"]["commit_drift_from_pin"]
    output_path = tmp_path / "contradictory_drift.json"

    with pytest.raises(demo0_authority_record.AuthorityRecordInvalidError):
        demo0_authority_record.write_authority_record(record, output_path=output_path)

    assert not output_path.exists(), "a semantically contradictory record was written to disk"


def test_the_writer_refuses_a_filtered_dirty_count_above_the_raw_count(tmp_path) -> None:
    """GC-WR-04 item 8: `dirty_path_count_filtered` must never exceed `dirty_path_count_raw`. This
    cannot be expressed in JSON Schema; on current code the writer performs no such check, so the
    record is written unchanged -- behavioural, not an API-shape RED."""
    record = copy.deepcopy(_record())
    record["ems"]["dirty_path_count_filtered"] = record["ems"]["dirty_path_count_raw"] + 1
    output_path = tmp_path / "contradictory_dirty_count.json"

    with pytest.raises(demo0_authority_record.AuthorityRecordInvalidError):
        demo0_authority_record.write_authority_record(record, output_path=output_path)

    assert not output_path.exists(), "a semantically contradictory record was written to disk"


def test_an_interrupted_write_leaves_the_previous_record_intact(tmp_path, monkeypatch) -> None:
    """GC-IN-05: `write_authority_record` must never truncate the previously committed record on a
    failed write. `output_path` is pre-filled with a marker the interrupted write must not disturb.
    `json.dump`, as seen by the record module, is monkeypatched to write a partial fragment to its
    file argument and then raise `OSError` -- simulating a mid-write interrupt. On current code,
    `output_path` is opened directly and truncated before the write, so the interrupt leaves a
    truncated, partially-written file behind -- behavioural, not an API-shape RED."""
    output_path = tmp_path / "record.json"
    output_path.write_text("PREVIOUS\n", encoding="utf-8")

    def _interrupting_dump(obj, fh, *args, **kwargs):
        fh.write('{"partial": true')
        raise OSError("synthetic interrupt")

    monkeypatch.setattr(demo0_authority_record.json, "dump", _interrupting_dump)

    with pytest.raises(OSError):
        demo0_authority_record.write_authority_record(_record(), output_path=output_path)

    assert output_path.read_text(encoding="utf-8") == "PREVIOUS\n"
    tmp_sibling = output_path.with_name(output_path.name + ".tmp")
    assert not tmp_sibling.exists()


def test_an_unwritable_record_exits_with_a_named_code_not_a_traceback(
    tmp_path, monkeypatch, capsys
) -> None:
    """GC-IN-06: an unresolved-authority build (identity resolution failed) must exit with a named
    code and a one-line message, never an uncaught traceback. On current code
    `AuthorityRecordInvalidError` propagates straight out of `main` uncaught -- this is the RED."""
    unwritable_record = copy.deepcopy(_record())
    unwritable_record["ems"]["provider_error"] = "COMMIT_RESOLUTION_FAILED"

    def _fake_build_authority_record(*, hayes_repository_root, ems_repository_root):
        return unwritable_record

    monkeypatch.setattr(
        demo0_authority_record, "build_authority_record", _fake_build_authority_record
    )

    output_path = tmp_path / "r.json"
    exit_code = demo0_authority_record.main(["--output", str(output_path)])

    assert isinstance(exit_code, int)
    assert exit_code != 0
    captured = capsys.readouterr()
    first_line = captured.err.splitlines()[0] if captured.err else ""
    assert first_line.startswith("AuthorityRecordInvalidError:"), captured.err
    assert not output_path.exists()
    assert exit_code == demo0_authority_record.EXIT_AUTHORITY_RECORD_INVALID


def test_the_committed_record_carries_no_semantic_contradiction() -> None:
    """Positive control for `_semantic_contradictions`, added after GREEN (not a RED): the
    committed record itself carries neither of the two contradictions items 7-8 name."""
    assert demo0_authority_record._semantic_contradictions(_record()) == []

