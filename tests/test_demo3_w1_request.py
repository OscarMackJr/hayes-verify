"""W1-01 tests (34-04): the filed, untransmitted request to EMS governance for not_applicable_rule.

The request lists exactly the 21 profiled controls, is bound to the v4.1 measurement by recomputed
digests, states no answer and sets no EMS value, and is marked not transmitted. The authority
register it cites is read, digested and never edited.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_w1_request.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
import re
from typing import Final

import demo3_field_measurement as m
import demo3_schema_checks as checks
import demo3_w1_builder as w
import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_applicability_resolution import CONFIRMED_EMS_PIN
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

PREDICTION_SHA256: Final[str] = "33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704"
REGISTER_SHA256: Final[str] = "8a04b1fa37bb101701ad7992edac43ae992d22ee45d170974adcd689e24f9f3b"

FORBIDDEN_IMPORT_HEADS: Final[frozenset[str]] = frozenset(
    {
        "subprocess",
        "socket",
        "http",
        "urllib",
        "requests",
        "httpx",
        "ftplib",
        "telnetlib",
        "smtplib",
        "asyncio",
        "importlib",
    }
)

_SHA = "MEASURED:ACCEPTANCE_PACKET:subject.supported_control_profile_sha256"
CAP_BASIS: Final[dict[str, str]] = {
    "/properties/control_ids/items": "MEASURED:APPROVED_PROFILE:controls[].control_id",
    "/properties/cites_register/properties/sha256": _SHA,
    "/properties/v41_measurement/properties/w1_prediction/properties/sha256": _SHA,
    "/properties/v41_measurement/properties/acceptance_packet/properties/sha256": _SHA,
    "/properties/v41_measurement/properties/acceptance_record/properties/sha256": _SHA,
}


def _request() -> dict:
    return json.loads(w.REQUEST_PATH.read_bytes())


def _schema() -> dict:
    return json.loads(w.SCHEMA_PATH.read_bytes())


def _view() -> str:
    return w.VIEW_PATH.read_bytes().decode("utf-8")


def _errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _sha256_of(relative: str) -> str:
    return hashlib.sha256((m.REPO_ROOT / relative).read_bytes()).hexdigest()


def _head_blob_sha256(relative: str) -> str:
    head = reader.resolve_head_commit(repository_root=m.REPO_ROOT)
    blob = blob_at_commit(head, relative, repository_root=m.REPO_ROOT)
    assert blob is not None, relative
    raw = reader.read_blob_bytes(blob, repository_root=m.REPO_ROOT)
    return hashlib.sha256(raw).hexdigest()


def _network_import_problems(source: str) -> list[str]:
    heads: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            heads.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            heads.append(node.module.split(".")[0])
    return sorted(head for head in heads if head in FORBIDDEN_IMPORT_HEADS)


@pytest.fixture(scope="module")
def profile() -> dict:
    return m.approved_profile(repository_root=m.REPO_ROOT)


def test_request_lists_exactly_the_profile_controls(profile: dict) -> None:
    profile_ids = [control["control_id"] for control in profile["controls"]]
    request = _request()
    assert len(profile_ids) == 21
    assert request["control_ids"] == profile_ids
    trimmed = copy.deepcopy(request)
    trimmed["control_ids"] = trimmed["control_ids"][:-1]
    assert _errors(_schema(), trimmed)


def test_request_digests_equal_committed_files() -> None:
    request = _request()
    bound = request["v41_measurement"]
    cited = {
        bound["w1_prediction"]["path"]: bound["w1_prediction"]["sha256"],
        bound["acceptance_packet"]["path"]: bound["acceptance_packet"]["sha256"],
        bound["acceptance_record"]["path"]: bound["acceptance_record"]["sha256"],
        request["cites_register"]["path"]: request["cites_register"]["sha256"],
    }
    assert sorted(cited) == sorted(w.CITED_PATHS)
    for relative, digest in cited.items():
        assert b"\r" not in (m.REPO_ROOT / relative).read_bytes(), relative
        assert digest == _sha256_of(relative), relative
        assert digest == _head_blob_sha256(relative), relative
    assert bound["w1_prediction"]["sha256"] == PREDICTION_SHA256
    drifted = copy.deepcopy(request)
    drifted["v41_measurement"]["w1_prediction"]["sha256"] = "0" * 64
    assert drifted["v41_measurement"]["w1_prediction"]["sha256"] != _sha256_of(
        w.BOUND_FILES[0]
    )


def test_request_binds_the_pin_and_the_target() -> None:
    request = _request()
    packet = json.loads((m.REPO_ROOT / w.BOUND_FILES[1]).read_bytes())
    subject = packet["subject"]
    assert request["ems_pin"] == CONFIRMED_EMS_PIN == subject["ems_commit"]
    assert request["target"]["target_id"] == subject["target_id"]
    assert request["target"]["commit"] == subject["target_commit_sha"]
    claude = (m.REPO_ROOT / "CLAUDE.md").read_bytes().decode("utf-8")
    assert request["target"]["repository"] in claude


def test_request_is_not_transmitted_and_states_no_answer() -> None:
    request, view = _request(), _view()
    raw = w.REQUEST_PATH.read_bytes().decode("utf-8")
    assert request["transmission_status"] == "NOT_TRANSMITTED"
    assert w.MARKER_LINE in view.split("\n")
    assert w.answer_text_problems(raw) == []
    assert w.answer_text_problems(view) == []
    assert request["no_answer_statement"] in view
    assert len(w.ANSWER_OR_EMS_VALUE_TERMS) == 13
    for term in w.ANSWER_OR_EMS_VALUE_TERMS:
        assert w.answer_text_problems(raw + "\nplain " + term + " text") == [
            f"term present: {term}"
        ], term
        assert w.answer_text_problems(view + "\nplain " + term + " text") == [
            f"term present: {term}"
        ], term


def test_the_authority_register_is_byte_stable() -> None:
    register = w.REGISTER_PATH
    assert _sha256_of(register) == REGISTER_SHA256
    assert _sha256_of(register) == _head_blob_sha256(register)
    assert _request()["cites_register"]["sha256"] == REGISTER_SHA256
    assert _request()["cites_register"]["section"] in (m.REPO_ROOT / register).read_text(
        encoding="utf-8"
    )


def test_the_committed_request_equals_the_builder_output() -> None:
    rebuilt = w.build_w1_request(repository_root=m.REPO_ROOT)
    assert w.REQUEST_PATH.read_bytes() == checks.canonical_text(rebuilt).encode("utf-8")
    assert w.SCHEMA_PATH.read_bytes() == checks.canonical_text(
        w.build_w1_schema(rebuilt)
    ).encode("utf-8")
    for path in (w.REQUEST_PATH, w.SCHEMA_PATH, w.VIEW_PATH):
        assert b"\r" not in path.read_bytes(), path.name
    shifted = copy.deepcopy(rebuilt)
    shifted["v41_measurement"]["controls_refusing"] += 1
    assert checks.canonical_text(shifted).encode("utf-8") != w.REQUEST_PATH.read_bytes()


def test_the_request_validates_against_its_closed_schema() -> None:
    schema, request = _schema(), _request()
    Draft202012Validator.check_schema(schema)
    assert _errors(schema, request) == []
    assert schema["properties"]["transmission_status"]["const"] == "NOT_TRANSMITTED"
    sent = copy.deepcopy(request)
    sent["transmission_status"] = "TRANSMITTED"
    assert _errors(schema, sent)


def test_every_object_level_rejects_an_undeclared_key() -> None:
    request, schema = _request(), _schema()
    paths = checks.dict_node_paths(request)
    assert len(paths) == 1 + 1 + 1 + 3 + 1
    for path in paths:
        mutated = checks.inject_at(request, path, "undeclared_key", "x")
        assert _errors(schema, mutated), f"no rejection at {path}"


def test_the_request_schema_is_closed_and_tightly_constrained() -> None:
    schema = _schema()
    assert schema["$id"].endswith("demo3/w1_request.schema.json")
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(schema) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []
    ids = schema["properties"]["control_ids"]
    assert (ids["minItems"], ids["maxItems"], ids["uniqueItems"]) == (21, 21, True)
    opened = copy.deepcopy(schema)
    del opened["properties"]["target"]["additionalProperties"]
    assert checks.open_object_problems(opened)


def test_the_request_caps_are_pinned_by_measured_values(profile: dict) -> None:
    schema = _schema()
    measurement = json.loads(m.MEASUREMENT_PATH.read_bytes())
    assert checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=measurement) == []
    node = schema["properties"]["control_ids"]["items"]
    validator = Draft202012Validator(node)
    assert all(validator.is_valid(control["control_id"]) for control in profile["controls"])
    capped = copy.deepcopy(schema)
    capped["properties"]["control_ids"]["items"]["pattern"] = r"^[0-9a-f]{64}$"
    assert checks.cap_problems(capped, cap_basis=CAP_BASIS, measurement=measurement)


def test_the_committed_view_is_the_renderers_output() -> None:
    request, view = _request(), _view()
    assert w.markdown_problems(view, request) == []
    lines = view.split("\n")
    lines[10] = lines[10] + " changed"
    assert w.markdown_problems("\n".join(lines), request)


def test_no_bare_supported_word() -> None:
    for path in (w.REQUEST_PATH, w.SCHEMA_PATH, w.VIEW_PATH):
        text = path.read_bytes().decode("utf-8")
        assert re.search(r"(?i)\bsupported\b", text) is None, path.name
    assert re.search(r"(?i)\bsupported\b", "a supported claim") is not None


def test_the_request_builder_imports_no_network_capable_module() -> None:
    source = (m.REPO_ROOT / "tests" / "demo3_w1_builder.py").read_bytes().decode("utf-8")
    assert _network_import_problems(source) == []
    assert _network_import_problems("import socket\n") == ["socket"]
    assert _network_import_problems("from urllib.request import urlopen\n") == ["urllib"]
    assert _network_import_problems("import os, subprocess\n") == ["subprocess"]
