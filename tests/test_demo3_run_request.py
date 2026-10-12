"""Phase 38 plan 03 tests: the run-authorization request (GATE-01, request half).

The request names the target as a proposal, every endpoint and class a live run could reach, and
the pre-registered live_reachable counts beside the observed figure, and it says plainly that it
authorizes no run. Every figure is checked against the source record it was copied from. Nothing
here is a developer ruling; the owner slot reads NOT_GIVEN.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_run_request.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
import re
from pathlib import Path
from typing import Final

import demo3_run_request_builder as b
import demo3_run_request_endpoints as endpoints
import demo3_run_request_imports as imports
import demo3_schema_checks as checks
import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

ROOT: Final[Path] = b.REPO_ROOT

PRE_REGISTERED_DIGESTS: Final[dict[str, str]] = {
    "docs/demo3/EXPECTED_COUNTS.json": (
        "ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e"
    ),
    "docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json": (
        "8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229"
    ),
    "docs/demo3/FIXTURE_RUN_PACKAGE.json": (
        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
    ),
    "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json": (
        "a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf"
    ),
    "docs/demo3/FIXTURE_RUN_COMPARISON.json": (
        "63c1234309362989051ed1f973794082ba6776960079c7b5d538fc5b08a55dcf"
    ),
    "docs/demo3/PER_CONTROL_DESIGN_RECORD.json": (
        "275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60"
    ),
    "docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json": (
        "3791ab5820bfe833dd25b01fbc91d0f421142370ef11281b112ec2f09262810e"
    ),
    "src/hayes_verify/demo1b_github_transport.py": (
        "47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0"
    ),
}
LIMITATION_CODES: Final[list[str]] = [
    "REAL_REPLY_SHAPES_UNVERIFIED_079_013",
    "SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075",
    "FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM",
    "CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042",
]


def _request() -> dict:
    return json.loads(b.REQUEST_PATH.read_bytes())


def _schema() -> dict:
    return json.loads(b.SCHEMA_PATH.read_bytes())


def _view() -> str:
    return b.VIEW_PATH.read_bytes().decode("utf-8")


def _errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _sha256_of(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def _head_blob_sha256(relative: str) -> str:
    head = reader.resolve_head_commit(repository_root=ROOT)
    blob = blob_at_commit(head, relative, repository_root=ROOT)
    assert blob is not None, relative
    return hashlib.sha256(reader.read_blob_bytes(blob, repository_root=ROOT)).hexdigest()


def _load(relative: str) -> dict:
    return json.loads((ROOT / relative).read_bytes().decode("utf-8"))


def _cited_pairs(node: object, found: list[tuple[str, str]]) -> list[tuple[str, str]]:
    if isinstance(node, dict):
        if "path" in node and "sha256" in node:
            found.append((node["path"], node["sha256"]))
        for value in node.values():
            _cited_pairs(value, found)
    elif isinstance(node, list):
        for value in node:
            _cited_pairs(value, found)
    return found


def _section(view: str, title: str) -> str:
    start = view.index("## " + title + "\n")
    rest = view[start + 3 + len(title) :]
    end = rest.find("\n## ")
    return rest if end == -1 else rest[:end]


def test_the_committed_request_equals_the_builder_output() -> None:
    rebuilt = b.build_run_request(repository_root=ROOT)
    assert b.REQUEST_PATH.read_bytes() == checks.canonical_text(rebuilt).encode("utf-8")
    assert b.SCHEMA_PATH.read_bytes() == checks.canonical_text(
        b.build_request_schema(rebuilt)
    ).encode("utf-8")
    assert b.VIEW_PATH.read_bytes() == b.render_request_markdown(rebuilt).encode("utf-8")
    for path in (b.REQUEST_PATH, b.SCHEMA_PATH, b.VIEW_PATH):
        data = path.read_bytes()
        assert b"\r" not in data, path.name
        assert data.endswith(b"\n") and not data.endswith(b"\n\n"), path.name
    shifted = copy.deepcopy(rebuilt)
    shifted["pre_registered_counts"]["post_criteria"]["fixture_evaluable_count"] += 1
    assert checks.canonical_text(shifted).encode("utf-8") != b.REQUEST_PATH.read_bytes()


def test_request_digests_equal_committed_files() -> None:
    request = _request()
    pairs = _cited_pairs(request, [])
    assert len(pairs) == 11, pairs
    for relative, digest in pairs:
        assert digest == _sha256_of(relative), relative
        assert digest == _head_blob_sha256(relative), relative
    cited = dict(pairs)
    for relative, digest in PRE_REGISTERED_DIGESTS.items():
        assert cited[relative] == digest, relative
    drifted = copy.deepcopy(request)
    drifted["design_record"]["sha256"] = "0" * 64
    assert drifted["design_record"]["sha256"] != _sha256_of(b.DESIGN_RECORD_PATH)


def test_the_counts_are_read_from_the_three_source_records() -> None:
    request = _request()["pre_registered_counts"]
    first = _load("docs/demo3/EXPECTED_COUNTS.json")
    second = _load("docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json")
    observed = _load("docs/demo3/FIXTURE_RUN_COMPARISON.json")
    for block, source in ((request["phase_34"], first), (request["post_criteria"], second)):
        assert block["live_reachable_count"] == source["live_reachable_count"]
        assert block["fixture_evaluable_count"] == source["fixture_evaluable_count"]
        assert block["live_reachable_reason_counts"] == source["live_reachable_reason_counts"]
    assert (request["phase_34"]["live_reachable_count"], request["post_criteria"][
        "live_reachable_count"]) == (0, 0)
    assert (request["phase_34"]["fixture_evaluable_count"], request["post_criteria"][
        "fixture_evaluable_count"]) == (0, 16)
    assert request["observed"]["count_pairs"] == observed["count_pairs"]
    assert request["observed"]["differ_marks"] == observed["differ_marks"]
    assert request["observed"]["control_total"] == observed["control_total"] == 21
    assert [p["mark"] for p in observed["count_pairs"]] == ["DIFFER", "AGREE", "AGREE", "AGREE"]
    assert observed["differ_marks"] == {"against_phase_34": 18, "against_post_criteria": 0}

    section = _section(_view(), "Pre-registered and observed counts")
    row = r"^\| {name} \| \S+ \| [0-9a-f]{{64}} \| (\d+) \| (\d+) \|$"
    for name, source in (("Phase 34", first), ("Post-criteria", second)):
        hit = re.search(row.format(name=name), section, re.MULTILINE)
        assert hit is not None, name
        assert (int(hit.group(1)), int(hit.group(2))) == (
            source["live_reachable_count"],
            source["fixture_evaluable_count"],
        )
    pairs = re.findall(
        r"^\| (\w+) \| (\w+) \| (\d+) \| (\d+) \| (\w+) \|$", section, re.MULTILINE
    )
    assert pairs == [
        (p["count_name"], p["expected_from"], str(p["expected_count"]),
         str(p["observed_count"]), p["mark"])
        for p in observed["count_pairs"]
    ]
    marks = re.findall(r"^DIFFER marks against (.+): (\d+)$", section, re.MULTILINE)
    assert marks == [("Phase 34", "18"), ("post-criteria", "0")]
    assert re.search(r"^Observed control total: 21$", section, re.MULTILINE) is not None
    reasons = re.findall(r"^live_reachable reasons, (.+): (\w+) (\d+)$", section, re.MULTILINE)
    assert reasons == [
        ("Phase 34", "EMS_NOT_APPLICABLE_RULE_ABSENT", "21"),
        ("Post-criteria", "EMS_NOT_APPLICABLE_RULE_ABSENT", "21"),
    ]


def test_the_two_candidate_runs_have_the_same_fields() -> None:
    first, second = _request()["candidate_runs"]
    assert [first["run_id"], second["run_id"]] == ["RUN_A", "RUN_B"]
    assert set(first) == set(second) == set(b.RUN_KEYS)
    assert len(first) == len(second) == 13
    assert first["outcome_known"] is True and second["outcome_known"] is False
    assert second["requestable_now"] is False
    assert second["expected_reason_code"] == "NOT_KNOWN"
    assert first["expected_reason_code"] == "EMS_NOT_APPLICABLE_RULE_ABSENT"
    for key in (
        "fixture_evaluable_count",
        "fixture_evaluable_basis",
        "fixture_evaluable_statement",
        "pre_registered_live_reachable_count",
        "control_total",
    ):
        assert first[key] == second[key], key
    assert first["fixture_evaluable_count"] == 16
    assert first["fixture_evaluable_basis"] == "FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM"
    assert first["expected_outcome"] == (
        "21 of 21 controls refused with EMS_NOT_APPLICABLE_RULE_ABSENT; live_reachable 0 of 21."
    )
    from demo3_design_gate import PREFERENCE_RE

    for run in (first, second):
        text = json.dumps(run).lower()
        assert "default" not in text and "baseline" not in text, run["run_id"]
        assert PREFERENCE_RE.search(text) is None, run["run_id"]
    assert PREFERENCE_RE.search("this one is recommended") is not None
    raw = b.REQUEST_PATH.read_bytes().decode("utf-8") + _view()
    assert PREFERENCE_RE.search(raw) is None


def test_the_target_proposal_is_copied_from_committed_records() -> None:
    proposal = _request()["target_proposal"]
    packet = _load("docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json")
    subject = packet["subject"]
    record = _load(subject["consumption_record"]["path"])["target"]
    claude = (ROOT / "CLAUDE.md").read_bytes().decode("utf-8")
    assert proposal["repository"] == record["repository_url"]
    assert proposal["commit"] == record["commit_sha"] == subject["target_commit_sha"]
    assert proposal["target_id"] == record["target_id"] == subject["target_id"]
    assert proposal["repository"] in claude and proposal["commit"] in claude
    list_a = _request()["endpoints"]["list_a"]
    assert proposal["repository"] == (
        "https://github.com/" + list_a["repository_owner"] + "/" + list_a["repository_name"]
    )
    assert proposal["label"] == "PROPOSAL -- NOT CONFIRMED"
    dates = re.findall(r"Appended (\d{4}-\d{2}-\d{2}) at v4\.1's opening", claude)
    assert dates == [proposal["pinned_on"]]
    assert proposal["staleness_statement"].startswith("Pinned on " + dates[0])
    profile = _request()["profile_and_classes"]
    assert (profile["profile_label"], profile["classes_label"]) == (
        record["profile"],
        record["evidence_source_classes"],
    )


def test_the_builder_refuses_disagreeing_sources() -> None:
    clean = b.load_sources(ROOT)
    assert b.build_run_request(repository_root=ROOT, sources=copy.deepcopy(clean)) == _request()
    commit = copy.deepcopy(clean)
    commit["consumption"]["target"]["commit_sha"] = "0" * 40
    target = copy.deepcopy(clean)
    target["packet"]["subject"]["target_id"] = "TARGET-elsewhere"
    claude = copy.deepcopy(clean)
    url = clean["consumption"]["target"]["repository_url"]
    claude["claude"] = claude["claude"].replace(url, "")
    for name, sources in (("commit", commit), ("target", target), ("claude", claude)):
        with pytest.raises(b.SourceDisagreementError):
            b.build_run_request(repository_root=ROOT, sources=sources)
        print("refused:", name)


def test_the_enumeration_is_inside_the_request_record() -> None:
    request = _request()
    block = request["endpoints"]
    design = _load(endpoints.DESIGN_RECORD_RELATIVE_PATH)
    assert block["list_a"] == endpoints.list_a(ROOT)
    assert block["source_entries"] == endpoints.source_entries(design, methods=["GET"])
    assert len(block["source_entries"]) == 11
    assert block["grouping_label"] == endpoints.GROUPING_LABEL
    classes = request["profile_and_classes"]
    assert len(classes["class_names"]) == 6
    assert classes["class_names"] == endpoints.class_names(design)
    assert request["target_proposal"]["list_a_statement"] == block["list_a"]["pinned_statement"]


def test_the_four_supplied_artifact_classes_are_listed_with_their_limitation() -> None:
    request = _request()
    block = request["profile_and_classes"]
    design = _load(endpoints.DESIGN_RECORD_RELATIVE_PATH)
    comparison = _load(b.COMPARISON_PATH)
    expected = [
        (row["control_id"], row["evidence_class"], slot["source"], slot["shape_basis"])
        for row in design["rows"]
        for slot in row["slots"]
        if slot["source"] == "SUPPLIED_DIGEST_BOUND_ARTIFACT"
    ]
    listed = [
        (c["control_id"], c["row_class"], c["source_code"], c["shape_basis"])
        for c in block["supplied_artifact_controls"]
    ]
    assert listed == expected
    assert [c[0][-3:] for c in listed] == ["030", "052", "062", "075"]
    pair = ("SUPPLIED_DIGEST_BOUND_ARTIFACT", "NO_REAL_EXEMPLAR")
    assert {(c[2], c[3]) for c in listed} == {pair}
    code = "SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075"
    found = next(x for x in comparison["limitations"] if x["code"] == code)
    assert block["supplied_limitation"] == found
    assert sum(c["control_count"] for c in block["class_counts"]) == 21
    assert sorted(c["control_count"] for c in block["class_counts"]) == [1, 1, 1, 1, 2, 15]
    assert request["hand_offs"]["limitations"] == comparison["limitations"]
    assert [x["code"] for x in comparison["limitations"]] == LIMITATION_CODES


_SHA_BASIS: Final[str] = "MEASURED:ACCEPTANCE_PACKET:subject.supported_control_profile_sha256"
_COUNTS: Final[str] = "/properties/pre_registered_counts/properties"
_READ: Final[str] = "/properties/target_proposal/properties/read_from/properties"
CAP_BASIS: Final[dict[str, str]] = {
    pointer: _SHA_BASIS
    for pointer in (
        _COUNTS + "/phase_34/properties/sha256",
        _COUNTS + "/post_criteria/properties/sha256",
        _COUNTS + "/observed/properties/sha256",
        _COUNTS + "/goldens/prefixItems/0/properties/sha256",
        _COUNTS + "/goldens/prefixItems/1/properties/sha256",
        _READ + "/consumption_record/properties/sha256",
        _READ + "/acceptance_packet/properties/sha256",
        "/properties/profile_and_classes/properties/profile/properties/sha256",
        "/properties/endpoints/properties/list_a/properties/transport_source/properties/sha256",
        "/properties/w1_request/properties/sha256",
        "/properties/design_record/properties/sha256",
    )
}
UNDECLARED_PATHS: Final[int] = 57
BARE_WORD: Final[re.Pattern[str]] = re.compile(r"(?i)\b" + "sup" + "ported" + r"\b")


def _node(schema: dict, pointer: str) -> dict:
    node = schema
    for part in pointer.split("/")[1:]:
        node = node[int(part)] if isinstance(node, list) else node[part]
    return node


def _enum_members(node: object) -> set[str]:
    found: set[str] = set()
    if isinstance(node, dict):
        if isinstance(node.get("enum"), list):
            found.update(x for x in node["enum"] if isinstance(x, str))
        for value in node.values():
            found |= _enum_members(value)
    elif isinstance(node, list):
        for value in node:
            found |= _enum_members(value)
    return found


def test_the_request_validates_against_its_closed_schema() -> None:
    schema, request = _schema(), _request()
    Draft202012Validator.check_schema(schema)
    assert _errors(schema, request) == []
    flips = (
        (("authorization_status",), "RUN_AUTHORIZED"),
        (("owner_approval", "status"), "GIVEN"),
        (("target_proposal", "label"), "CONFIRMED"),
        (("candidate_runs", 1, "outcome_known"), True),
    )
    for path, value in flips:
        flipped = copy.deepcopy(request)
        target = flipped
        for part in path[:-1]:
            target = target[part]
        assert target[path[-1]] != value
        target[path[-1]] = value
        assert _errors(schema, flipped), path


def test_every_object_level_rejects_an_undeclared_key() -> None:
    request, schema = _request(), _schema()
    paths = checks.dict_node_paths(request)
    assert len(paths) == UNDECLARED_PATHS
    for path in paths:
        mutated = checks.inject_at(request, path, "undeclared_key", "x")
        assert _errors(schema, mutated), f"no rejection at {path}"


def test_the_request_schema_is_closed_and_tightly_constrained() -> None:
    schema = _schema()
    assert schema["$id"] == b.SCHEMA_ID
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(schema) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []
    opened = copy.deepcopy(schema)
    del opened["properties"]["target_proposal"]["additionalProperties"]
    assert checks.open_object_problems(opened)


def test_the_request_caps_are_pinned_by_measured_values() -> None:
    schema, request = _schema(), _request()
    measurement = json.loads((ROOT / "docs/demo3/FIELD_LENGTH_MEASUREMENT.json").read_bytes())
    assert checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=measurement) == []
    pointer = next(iter(CAP_BASIS))
    narrow = copy.deepcopy(schema)
    _node(narrow, pointer)["pattern"] = r"^[0-9a-f]{63}$"
    assert checks.cap_problems(narrow, cap_basis=CAP_BASIS, measurement=measurement)
    invented = copy.deepcopy(schema)
    _node(invented, pointer)["maxLength"] = 10
    assert checks.cap_problems(invented, cap_basis=CAP_BASIS, measurement=measurement)
    members = _enum_members(schema)
    codes = [e["source_code"] for e in request["endpoints"]["source_entries"]]
    limits = [x["code"] for x in request["hand_offs"]["limitations"]]
    assert max(len(c) for c in codes) == 33 and max(len(c) for c in limits) == 56
    assert set(codes) <= members and set(limits) <= members
    assert "maxLength" not in json.dumps(schema)


def test_the_request_states_that_no_run_is_authorized() -> None:
    raw, view = b.REQUEST_PATH.read_bytes().decode("utf-8"), _view()
    schema_text = b.SCHEMA_PATH.read_bytes().decode("utf-8")
    assert b.MARKER_LINE in view.split("\n")
    assert _request()["authorization_status"] == "NO_RUN_AUTHORIZED"
    for statement in (b.NO_RUN_STATEMENT, b.GATE_SCOPE_STATEMENT):
        assert statement in raw and statement in view
    assert raw.count(b.NO_RUN_STATEMENT) + view.count(b.NO_RUN_STATEMENT) == 2
    assert len(b.AUTHORIZING_TERMS) == 11
    for text in (raw, schema_text, view):
        assert b.authorizing_text_problems(text) == []
    for term in b.AUTHORIZING_TERMS:
        for text in (raw, view):
            assert b.authorizing_text_problems(text + "\nplain " + term + " text") == [
                f"term present: {term}"
            ], term


def test_the_request_holds_no_words_of_approval() -> None:
    raw, view = b.REQUEST_PATH.read_bytes().decode("utf-8"), _view()
    claude = (ROOT / "CLAUDE.md").read_bytes().decode("utf-8")
    assert _request()["owner_approval"]["status"] == "NOT_GIVEN"
    assert b.approval_text_problems(raw, claude) == []
    assert b.approval_text_problems(view, claude) == []
    sentence = re.findall(r'owner approval evidenced by "([^"]*)"', claude)
    assert len(sentence) == 1
    assert len(b.approval_text_problems(raw + "\n" + sentence[0], claude)) == 1
    assert len(b.approval_text_problems(view + "\n" + " ".join(sentence[0].split()), claude)) == 1
    assert len(b.approval_text_problems(raw, "no such sentence here")) == 1


def test_the_committed_view_is_the_renderers_output() -> None:
    request, view = _request(), _view()
    assert b.markdown_problems(view, request) == []
    lines = view.split("\n")
    lines[10] = lines[10] + " changed"
    assert b.markdown_problems("\n".join(lines), request)


def test_no_bare_word_and_no_hayes_ems_value(tmp_path: Path) -> None:
    import demo3_fixture_run_hygiene as hygiene
    import demo3_w1_builder as w1

    paths = [b.REQUEST_PATH, b.SCHEMA_PATH, b.VIEW_PATH]
    for path in paths:
        assert BARE_WORD.search(path.read_bytes().decode("utf-8")) is None, path.name
    assert BARE_WORD.search("a sup" + "ported claim") is not None
    assert hygiene.hygiene_problems(paths) == []
    key = '"' + "not_applicable" + "_rule" + '"'
    planted = tmp_path / "planted.json"
    planted.write_bytes(("{" + key + ': "x"}\n').encode("utf-8"))
    assert w1.hayes_ems_value_problems([planted])
    planted.write_bytes(("{" + key + ": null}\n").encode("utf-8"))
    assert w1.hayes_ems_value_problems([planted]) == []
    token = tmp_path / "token.md"
    token.write_bytes(("applicability" + "_state\n").encode("utf-8"))
    assert hygiene.hygiene_problems([token])


def test_the_request_builder_imports_no_network_capable_module(tmp_path: Path) -> None:
    builder = Path(b.__file__).resolve()
    assert imports.import_problems(builder, repository_root=ROOT, strict=True) == []
    heads: set[str] = set()
    for node in ast.walk(ast.parse(Path(__file__).read_bytes().decode("utf-8"))):
        if isinstance(node, ast.Import):
            heads.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            heads.add(node.module.split(".")[0])
    assert heads.isdisjoint(imports.NETWORK_HEADS)
    sibling = tmp_path / "tests" / "planted_sibling.py"
    sibling.parent.mkdir()
    sibling.write_bytes(b"import urllib.request\n")
    reached = imports.import_problems(sibling, repository_root=tmp_path, strict=True)
    assert reached == ["planted_sibling.py: network-capable import urllib"]
