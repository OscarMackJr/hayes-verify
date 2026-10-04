"""DESIGN-01 tests (34-02): the per-control design record, its closed schema and its view.

Every row is a Hayes proposal; these tests prove the record has exactly the 21 approved-profile
controls, a closed schema, mechanical fork tags, and facts read from the EMS registries at the pin.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_design_record.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
from typing import Final

import demo3_design_builder as b
import demo3_field_measurement as m
import demo3_schema_checks as checks
import pytest
import yaml
from jsonschema import Draft202012Validator

PROFILED_CONTROL_IDS: Final[tuple[str, ...]] = (
    "EMS-CTRL-009",
    "EMS-CTRL-010",
    "EMS-CTRL-011",
    "EMS-CTRL-012",
    "EMS-CTRL-013",
    "EMS-CTRL-014",
    "EMS-CTRL-015",
    "EMS-CTRL-017",
    "EMS-CTRL-018",
    "EMS-CTRL-019",
    "EMS-CTRL-020",
    "EMS-CTRL-021",
    "EMS-CTRL-022",
    "EMS-CTRL-030",
    "EMS-CTRL-033",
    "EMS-CTRL-039",
    "EMS-CTRL-042",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
    "EMS-CTRL-079",
)

PINNED_REASON_CODES: Final[tuple[str, ...]] = (
    "EMS_ISSUED_RECORD_ONLY",
    "OWNER_ISSUED_RECORD_ONLY",
    "SHAPE_UNKNOWN",
)

PINNED_FORK_IDS: Final[tuple[str, ...]] = (
    "SEAM",
    "CRITERIA_SOURCE",
    "NO_CRITERION_OUTCOME",
    "VOCABULARY",
    "PRESENCE_ONLY",
    "EMS_ACQUISITION",
    "CTRL_033",
)

PINNED_FIXTURE_EVALUABLE: Final[str] = (
    "A control is fixture-evaluable when, under the recorded design ruling, a Phase 36 evaluator "
    "could compare fixture-supplied observed content against an admitted criterion for it: its "
    "design row proposes a criterion rather than recording an unsupported reason, and every "
    "gating design fork the row depends on is ruled to a value that admits it. A fork that is "
    "not ruled never admits it."
)

PINNED_LIVE_REACHABLE: Final[str] = (
    "A control is live-reachable when real EMS applicability authority at the confirmed pin "
    "resolves it as applicable, its design row proposes a criterion, and every gating design "
    "fork the row depends on, other than the test-only applicability seam, is ruled to a value "
    "that admits it. A fork that is not ruled never admits it. Live-reachable states what a "
    "live run could reach; it authorizes no run."
)

_SHA = "MEASURED:ACCEPTANCE_PACKET:subject.supported_control_profile_sha256"
_COMMIT = "MEASURED:ACCEPTANCE_PACKET:subject.ems_commit"
_NODE = "/properties/rows/items/properties"
CAP_BASIS: Final[dict[str, str]] = {
    "/properties/ems_pin": "MEASURED:APPROVED_PROFILE:ems_pin.ems_commit",
    "/properties/ems_sources/items/properties/blob": _COMMIT,
    "/properties/ems_sources/items/properties/sha256": _SHA,
    "/properties/measurement/properties/sha256": _SHA,
    "/properties/profile/properties/approval_ruling_commit": (
        "MEASURED:APPROVED_PROFILE:approval.ruling_record.commit"
    ),
    "/properties/profile/properties/sha256": _SHA,
    f"{_NODE}/control_id": "MEASURED:APPROVED_PROFILE:controls[].control_id",
    f"{_NODE}/disclosures/items/properties/note": "NO_REAL_EXEMPLAR:DISCLOSURE_NOTE_PROSE",
    f"{_NODE}/observation/properties/reads": "NO_REAL_EXEMPLAR:OBSERVATION_READ_PATH",
    f"{_NODE}/observation/properties/statement": "NO_REAL_EXEMPLAR:OBSERVATION_STATEMENT_PROSE",
    f"{_NODE}/proposal/oneOf/0/properties/expected": "NO_REAL_EXEMPLAR:CRITERION_EXPECTED_VALUE",
    f"{_NODE}/proposal/oneOf/0/properties/statement": (
        "NO_REAL_EXEMPLAR:CRITERION_STATEMENT_PROSE"
    ),
    f"{_NODE}/proposal/oneOf/1/properties/note": "NO_REAL_EXEMPLAR:UNSUPPORTED_REASON_NOTE_PROSE",
}


def _record() -> dict:
    return json.loads(b.RECORD_PATH.read_bytes())


def _schema() -> dict:
    return json.loads(b.SCHEMA_PATH.read_bytes())


def _view() -> str:
    return b.VIEW_PATH.read_bytes().decode("utf-8")


def _errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _sha256_of(path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _row(record: dict, control_id: str) -> dict:
    return next(row for row in record["rows"] if row["control_id"] == control_id)


def _tag_problems(rows: list[dict]) -> list[str]:
    return [
        row["control_id"]
        for row in rows
        if list(row["fork_dependencies"]) != list(b.required_fork_tags(row))
    ]


@pytest.fixture(scope="module")
def profile() -> dict:
    return m.approved_profile(repository_root=m.REPO_ROOT)


@pytest.fixture(scope="module")
def documents() -> dict:
    return m.ems_documents_at_pin(ems_root=m.EMS_ROOT)


def test_rows_are_exactly_the_profile_controls_in_order(profile: dict) -> None:
    profile_ids = [control["control_id"] for control in profile["controls"]]
    record = _record()
    assert tuple(profile_ids) == PROFILED_CONTROL_IDS
    assert [row["control_id"] for row in record["rows"]] == list(PROFILED_CONTROL_IDS)
    assert {row["proposal_label"] for row in record["rows"]} == {"Hayes proposal"}
    relabelled = copy.deepcopy(record)
    relabelled["rows"][0]["proposal_label"] = "Hayes ruling"
    assert _errors(_schema(), relabelled)


def test_row_evidence_class_equals_profile_class(profile: dict) -> None:
    by_id = {c["control_id"]: c["evidence_source_classes"][0] for c in profile["controls"]}
    for row in _record()["rows"]:
        assert row["evidence_class"] == by_id[row["control_id"]]
        assert {slot["evidence_class"] for slot in row["slots"]} == {row["evidence_class"]}


def test_the_committed_record_equals_the_builder_output(profile: dict, documents: dict) -> None:
    raw = b.RECORD_PATH.read_bytes()
    assert b"\r" not in raw
    rebuilt = b.build_design_record(
        profile=profile,
        documents=documents,
        measurement_sha256=_sha256_of(m.MEASUREMENT_PATH),
        profile_sha256=_sha256_of(m.REPO_ROOT / b.PROFILE_PATH),
    )
    assert raw == checks.canonical_text(rebuilt).encode("utf-8")


def test_the_record_cites_the_profile_and_measurement_digests(profile: dict) -> None:
    record = _record()
    packet = json.loads((m.REPO_ROOT / "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json").read_bytes())
    digest = _sha256_of(m.REPO_ROOT / b.PROFILE_PATH)
    assert record["profile"]["sha256"] == digest
    assert digest == packet["subject"]["supported_control_profile_sha256"]
    assert record["measurement"]["sha256"] == _sha256_of(m.MEASUREMENT_PATH)
    assert (
        record["profile"]["approval_ruling_commit"]
        == (profile["approval"]["ruling_record"]["commit"])
    )


def test_the_record_validates_against_its_closed_schema() -> None:
    schema = _schema()
    Draft202012Validator.check_schema(schema)
    assert _errors(schema, _record()) == []


def test_every_object_level_rejects_an_undeclared_key() -> None:
    record, schema = _record(), _schema()
    paths = checks.dict_node_paths(record)
    rows = record["rows"]
    independent = 1 + 1 + len(record["ems_sources"]) + 1 + 1
    for row in rows:
        independent += 1 + 1 + len(row["slots"]) + 1 + 1 + len(row["disclosures"])
    assert len(paths) == independent
    for path in paths:
        mutated = checks.inject_at(record, path, "undeclared_key", "x")
        assert _errors(schema, mutated), f"no rejection at {path}"


def test_the_design_schema_is_closed_and_tightly_constrained() -> None:
    schema = _schema()
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(schema) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []
    opened = copy.deepcopy(schema)
    del opened["properties"]["profile"]["additionalProperties"]
    assert checks.open_object_problems(opened)


def test_the_design_schema_caps_are_pinned_by_measured_values(profile: dict) -> None:
    schema = _schema()
    measurement = json.loads(m.MEASUREMENT_PATH.read_bytes())
    assert checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=measurement) == []
    node = schema["properties"]["rows"]["items"]["properties"]["control_id"]
    validator = Draft202012Validator(node)
    assert all(validator.is_valid(control["control_id"]) for control in profile["controls"])
    capped = copy.deepcopy(schema)
    capped["properties"]["rows"]["items"]["properties"]["control_id"]["maxLength"] = 5
    assert checks.cap_problems(capped, cap_basis=CAP_BASIS, measurement=measurement)


def test_unsupported_reason_codes_are_the_pinned_set() -> None:
    proposal = _schema()["properties"]["rows"]["items"]["properties"]["proposal"]
    branch = next(node for node in proposal["oneOf"] if "code" in node["properties"])
    assert tuple(branch["properties"]["code"]["enum"]) == PINNED_REASON_CODES
    assert b.UNSUPPORTED_REASON_CODES == PINNED_REASON_CODES
    codes = {row["proposal"]["code"] for row in _record()["rows"] if "code" in row["proposal"]}
    assert codes <= set(PINNED_REASON_CODES)


def test_proposal_kind_follows_the_class_rule() -> None:
    for row in _record()["rows"]:
        kind, code = b.proposal_kind_for_class(row["evidence_class"])
        assert row["proposal"]["kind"] == kind, row["control_id"]
        assert row["proposal"].get("code") == code, row["control_id"]


def test_fork_tags_follow_the_tagging_rule() -> None:
    record = _record()
    assert _tag_problems(record["rows"]) == []
    assert tuple(record["fork_ids"]) == PINNED_FORK_IDS
    assert _row(record, "EMS-CTRL-075")["fork_dependencies"] == [
        "NO_CRITERION_OUTCOME",
        "EMS_ACQUISITION",
    ]
    assert [r["control_id"] for r in record["rows"] if "CTRL_033" in r["fork_dependencies"]] == [
        "EMS-CTRL-033"
    ]
    planted = copy.deepcopy(record["rows"])
    target = next(row for row in planted if "SEAM" in row["fork_dependencies"])
    target["fork_dependencies"].remove("SEAM")
    assert _tag_problems(planted) == [target["control_id"]]


def test_unruled_thresholds_are_explicit() -> None:
    for row in _record()["rows"]:
        proposal = row["proposal"]
        if proposal["kind"] != "CRITERION":
            continue
        unruled = bool(proposal["unruled_thresholds"])
        assert (proposal["expected"] == "UNRULED") == unruled, row["control_id"]
        if proposal["comparison_kind"] == "FIELD_AT_LEAST":
            assert unruled, row["control_id"]


def test_every_slot_names_a_declared_minimum_and_its_shape_basis() -> None:
    for row in _record()["rows"]:
        assert row["slots"], row["control_id"]
        for slot in row["slots"]:
            assert slot["shape_basis"] == b.shape_basis_for_source(slot["source"])
            assert slot["minimum_count_basis"] == "DECLARED"
            assert isinstance(slot["minimum_count"], int) and slot["minimum_count"] >= 1


def _registries(documents: dict) -> tuple[dict, dict, dict]:
    authority_path, catalog_path, registry_path = m.EMS_DOCUMENT_PATHS
    authority = json.loads(documents[authority_path][1])["controls"]
    catalog = yaml.safe_load(documents[catalog_path][1])["controls"]
    registry = yaml.safe_load(documents[registry_path][1])["controls"]
    return tuple({c["control_id"]: c for c in rows} for rows in (authority, catalog, registry))


def test_ems_facts_equal_the_registries_at_the_pin(documents: dict) -> None:
    authority, catalog, registry = _registries(documents)
    record = _record()
    for row in record["rows"]:
        cid, facts = row["control_id"], row["ems_facts"]
        assert row["control_name"] == catalog[cid]["control_name"]
        assert facts["catalog_scope"] == catalog[cid]["scope"]
        assert facts["catalog_evidence_authority"] == catalog[cid]["evidence_authority"]
        assert facts["scope_registry_scope"] == registry[cid]["scope"]
        assert facts["scope_registry_evidence_authority"] == registry[cid]["evidence_authority"]
        assert facts["classification_status"] == catalog[cid]["classification_status"]
        assert (
            facts["required_non_repository_authority"]
            == (authority[cid]["required_non_repository_authority"])
        )
        assert facts["archive_evidence_capability"] == authority[cid]["archive_evidence_capability"]
        assert facts["catalog_description_present"] == bool(catalog[cid].get("description"))
        assert facts["not_applicable_rule_present"] == (
            authority[cid]["not_applicable_rule"] is not None
        )
    assert record["ems_pin"] == m.CONFIRMED_EMS_PIN
    for source in record["ems_sources"]:
        blob_id, raw = documents[source["path"]]
        assert source["blob"] == blob_id
        assert source["sha256"] == hashlib.sha256(raw).hexdigest()


def test_ctrl_052_evidence_authority_is_recorded_as_found_at_the_pin(
    profile: dict, documents: dict
) -> None:
    _authority, catalog, registry = _registries(documents)
    record = _record()
    row = _row(record, "EMS-CTRL-052")
    facts = row["ems_facts"]
    assert facts["catalog_scope"] == catalog["EMS-CTRL-052"]["scope"]
    assert facts["catalog_evidence_authority"] == catalog["EMS-CTRL-052"]["evidence_authority"]
    assert facts["scope_registry_scope"] == registry["EMS-CTRL-052"]["scope"]
    assert (
        facts["scope_registry_evidence_authority"]
        == (registry["EMS-CTRL-052"]["evidence_authority"])
    )
    agree = (
        catalog["EMS-CTRL-052"]["scope"] == registry["EMS-CTRL-052"]["scope"]
        and catalog["EMS-CTRL-052"]["evidence_authority"]
        == registry["EMS-CTRL-052"]["evidence_authority"]
    )
    assert facts["evidence_authority_agreement"] == ("AGREE" if agree else "DISAGREE")
    profiled = next(c for c in profile["controls"] if c["control_id"] == "EMS-CTRL-052")
    assert row["evidence_class"] == profiled["evidence_source_classes"][0]
    code = "EVIDENCE_AUTHORITY_DISAGREEMENT_NOT_REPRODUCED_AT_PIN"
    assert [d["code"] for d in row["disclosures"]] == [code]
    assert all(r["disclosures"] == [] for r in record["rows"] if r["control_id"] != "EMS-CTRL-052")


def test_defined_terms_are_the_pinned_text() -> None:
    terms = _record()["defined_terms"]
    assert terms["fixture_evaluable"] == b.FIXTURE_EVALUABLE_DEFINITION == PINNED_FIXTURE_EVALUABLE
    assert terms["live_reachable"] == b.LIVE_REACHABLE_DEFINITION == PINNED_LIVE_REACHABLE


def test_the_committed_view_is_the_renderers_output() -> None:
    record, view = _record(), _view()
    assert b"\r" not in b.VIEW_PATH.read_bytes()
    assert b.markdown_problems(view, record) == []
    lines = view.split("\n")
    lines[10] = lines[10] + " changed"
    assert b.markdown_problems("\n".join(lines), record)


def _without_names(text: str, record: dict) -> str:
    for row in record["rows"]:
        text = text.replace(row["control_name"], "")
    return text


def test_no_bare_supported_word_and_no_preference_wording() -> None:
    record = _record()
    docs = [b.RECORD_PATH, b.SCHEMA_PATH, b.VIEW_PATH]
    for path in docs:
        text = path.read_bytes().decode("utf-8")
        assert re.search(r"(?i)\bsupported\b", text) is None, path.name
    wording = r"(?i)recommend|prefer(?!ence\.)|suggest|advis"
    for path in (b.RECORD_PATH, b.VIEW_PATH):
        text = _without_names(path.read_bytes().decode("utf-8"), record)
        assert re.search(wording, text) is None, path.name
    leaked = _without_names("a recommendation", record)
    assert re.search(wording, leaked) is not None
