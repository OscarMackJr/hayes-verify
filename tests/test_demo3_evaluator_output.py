"""D36-13 tests: the evaluator-output contract is closed, cap-pinned, built by code, and refuses a
result stamped with the tests-only marker where a live result is required.

The schema `docs/demo3/EVALUATOR_OUTPUT.schema.json` has two variants over shared definitions:
`fixture_result` admits both applicability-source markers and `live_result` admits only the
real-authority marker or null. Nothing here is a developer ruling. The Phase 37 package schema's
own refusal of a stamped result is carried forward and is not built here.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_evaluator_output.py
"""

from __future__ import annotations

import copy
import functools
import hashlib
import json
import re
from pathlib import Path

import demo3_applicability_seam as seam
import demo3_degraded_matrix as dm
import demo3_design_gate as gate
import demo3_evaluator_output_builder as builder
import demo3_field_measurement as m
import demo3_fixture_content as fx
import demo3_schema_checks as checks
from jsonschema import Draft202012Validator

import hayes_verify.demo3_comparison_kinds as kinds
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators

REPO_ROOT = Path(__file__).resolve().parent.parent
MEASUREMENT_PATH = REPO_ROOT / "docs" / "demo3" / "FIELD_LENGTH_MEASUREMENT.json"
SEAM_MARKER = evaluators.TEST_ONLY_SEAM
LIVE_MARKER = evaluators.EMS_AUTHORITY
POSITIVE = builder.POSITIVE_OUTCOMES
FORBIDDEN_NAME = re.compile(
    r"score|grade|rating|percent|pct|ratio|rate|compli|certif|verdict|summary|tally",
    re.IGNORECASE,
)
FROZEN_NAME_EXEMPTIONS = frozenset({"rationale", "summary"})


def _schema() -> dict:
    return json.loads(builder.SCHEMA_PATH.read_bytes().decode("utf-8"))


def _measurement() -> dict:
    return json.loads(MEASUREMENT_PATH.read_bytes().decode("utf-8"))


def _fixture_validator() -> Draft202012Validator:
    return Draft202012Validator(builder.variant_schema(_schema(), builder.FIXTURE_VARIANT))


def _live_validator() -> Draft202012Validator:
    return Draft202012Validator(builder.variant_schema(_schema(), builder.LIVE_VARIANT))


def _outcome(wrapper: dict) -> object:
    body = wrapper["control_result"]
    return body["outcome"] if isinstance(body, dict) else None


def _bundles(case: dict) -> dict:
    return collectors.collect_every_control(case["acquisition_output"], case["observed_content"])


@functools.cache
def _pool() -> tuple[tuple[str, dict, dict], ...]:
    """(label, wrapper, case) from the clean, mismatch, unruled, degraded and real runs."""
    entries: list[tuple[str, dict, dict]] = []
    clean = fx.clean_case()
    for wrapper in evaluators.evaluate_every_control(
        _bundles(clean), clean["applicability"], clean["criteria"]
    ):
        entries.append(("clean", wrapper, clean))
    for control_id in dm.ASKED:
        case = fx.mismatch_case(control_id)
        entries.append(("mismatch", dm.evaluate_case(case, control_id), case))
    for control_id, value_ids in evaluators.REQUIRED_VALUE_IDS.items():
        for value_id in value_ids:
            criteria = copy.deepcopy(clean["criteria"])
            criteria[control_id]["ruled_values"][value_id] = evaluators.NOT_RULED
            case = dict(clean, criteria=criteria)
            entries.append(("unruled", dm.evaluate_case(case, control_id), case))
    for control_id in fx.CONTROL_IDS:
        for kind in dm.KINDS:
            case = fx.degraded_case(control_id, kind)
            entries.append(("degraded", dm.evaluate_case(case, control_id), case))
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    real = seam.ems_authority_records(gate.real_applicability_records(profile))
    for wrapper in evaluators.evaluate_every_control(_bundles(clean), real, clean["criteria"]):
        entries.append(("real", wrapper, clean))
    return tuple(entries)


def _first(label: str, outcome: str, source: str | None = None) -> dict:
    for entry_label, wrapper, _case in _pool():
        matches = entry_label == label and _outcome(wrapper) == outcome
        if matches and (source is None or wrapper["applicability_source"] == source):
            return copy.deepcopy(wrapper)
    raise ValueError((label, outcome, source))


def _error_paths(validator: Draft202012Validator, wrapper: dict) -> list[str]:
    return [
        ".".join(str(part) for part in error.absolute_path)
        for error in validator.iter_errors(wrapper)
    ]


def test_a_seam_stamped_result_is_rejected_where_a_live_result_is_required() -> None:
    live, fixture = _live_validator(), _fixture_validator()
    for outcome in ("PASS", "HUMAN_REVIEW_REQUIRED", "FAIL", "UNSUPPORTED"):
        wrapper = _first("clean" if outcome != "FAIL" else "mismatch", outcome)
        assert wrapper["applicability_source"] == SEAM_MARKER, outcome
        assert fixture.is_valid(wrapper), outcome
        assert not live.is_valid(wrapper), outcome
        assert "applicability_source" in _error_paths(live, wrapper), outcome
        # The negative control: the same wrapper stamped with real authority validates.
        stamped = dict(wrapper, applicability_source=LIVE_MARKER)
        assert live.is_valid(stamped), outcome
        assert fixture.is_valid(stamped), outcome
    real = [wrapper for label, wrapper, _case in _pool() if label == "real"]
    assert len(real) == 21
    for wrapper in real:
        assert wrapper["applicability_source"] == LIVE_MARKER
        assert live.is_valid(wrapper) and fixture.is_valid(wrapper), wrapper["control_id"]
    unknown = dict(_first("clean", "PASS"), applicability_source="SOMEWHERE_ELSE")
    assert not live.is_valid(unknown) and not fixture.is_valid(unknown)


def _lines_of(case: dict, control_id: str) -> set[str]:
    slots = set(fx.SLOTS_BY_CONTROL[control_id])
    lines: set[str] = set()
    for held in case["observed_content"].values():
        if held["slot_id"] in slots:
            lines.update(
                line.strip()
                for line in held["content"].decode("utf-8", errors="replace").splitlines()
                if line.strip()
            )
    return lines


def _text_read_controls() -> tuple[str, ...]:
    return tuple(
        control_id
        for control_id, (kind, _expected) in evaluators.CRITERION_DESIGN.items()
        if kind == kinds.TEXT_PATTERN_PRESENT
    )


def _control_chars(text: str) -> bool:
    return any(ord(char) < 0x20 or ord(char) == 0x7F for char in text)


def test_every_evaluator_output_validates_against_the_fixture_variant() -> None:
    fixture = _fixture_validator()
    pool = _pool()
    assert {_outcome(w) for _label, w, _case in pool} >= {
        "PASS",
        "FAIL",
        "HUMAN_REVIEW_REQUIRED",
        "UNSUPPORTED",
    }
    assert {label for label, _w, _case in pool} == {
        "clean",
        "mismatch",
        "unruled",
        "degraded",
        "real",
    }
    for label, wrapper, _case in pool:
        assert fixture.is_valid(wrapper), (label, wrapper["control_id"], _outcome(wrapper))
    # A planted undeclared key makes the same check fail.
    assert not fixture.is_valid(dict(pool[0][1], undeclared_key=1))

    # R36-E6: file text never enters the output; only its digest reference does.
    text_controls = _text_read_controls()
    assert text_controls, "no text-read control"
    for label, wrapper, case in pool:
        carried = [wrapper["control_result"]["rationale"]["summary"]]
        carried.extend((wrapper["mismatch_detail"] or {}).values())
        for control_id in text_controls:
            for line in _lines_of(case, control_id):
                for text in carried:
                    assert line not in text, (label, wrapper["control_id"], line)
    for label, wrapper, case in pool:
        if label == "mismatch" and wrapper["control_id"] == "EMS-CTRL-042":
            held = next(
                item
                for item in case["observed_content"].values()
                if item["slot_id"] == "S042_WORKFLOW_BLOB"
            )
            digest = "sha256:" + hashlib.sha256(held["content"]).hexdigest()
            assert wrapper["mismatch_detail"]["observed"] == digest
            assert _outcome(wrapper) == "FAIL"
            break
    else:
        raise AssertionError("no 042 mismatch wrapper")

    # R36-E6: a field fact carrying a control character is one JSON-escaped, schema-valid line.
    case = fx.clean_case()
    bundle = dict(
        collectors.collect_control_evidence(
            "EMS-CTRL-009", case["acquisition_output"], case["observed_content"]
        )
    )
    bundle["observed"] = "first\nsecond\tthird"
    planted = evaluators.evaluate_control(
        bundle, case["applicability"]["EMS-CTRL-009"], case["criteria"]["EMS-CTRL-009"]
    )
    assert _outcome(planted) == "FAIL"
    detail = planted["mismatch_detail"]
    assert detail["observed"] == json.dumps("first\nsecond\tthird")
    assert not _control_chars(detail["observed"])
    assert fixture.is_valid(planted)
    raw = copy.deepcopy(planted)
    raw["mismatch_detail"]["observed"] = "first\nsecond\tthird"
    assert not fixture.is_valid(raw)


def test_a_positive_outcome_requires_an_applicability_stamp() -> None:
    live, fixture = _live_validator(), _fixture_validator()
    for outcome in POSITIVE:
        wrapper = _first("clean" if outcome != "FAIL" else "mismatch", outcome)
        assert fixture.is_valid(wrapper), outcome
        unstamped = dict(wrapper, applicability_source=None)
        assert not fixture.is_valid(unstamped), outcome
        assert not live.is_valid(unstamped), outcome
    # The negative control: a stop outcome with no stamp is valid in both variants.
    stop = dict(_first("clean", "UNSUPPORTED"), applicability_source=None)
    assert fixture.is_valid(stop) and live.is_valid(stop)
    for label, wrapper, _case in _pool():
        if wrapper["input_problem"] is None and _outcome(wrapper) in POSITIVE:
            assert wrapper["applicability_source"] is not None, label


def test_the_committed_schema_is_the_builders_output() -> None:
    schema = _schema()
    Draft202012Validator.check_schema(schema)
    raw = builder.SCHEMA_PATH.read_bytes()
    assert raw == checks.canonical_text(builder.build_evaluator_output_schema()).encode("utf-8")
    assert b"\r" not in raw
    assert schema["$id"] == builder.SCHEMA_ID
    assert builder.SCHEMA_ID.endswith("demo3/evaluator_output.schema.json")
    assert checks.discovery_id_problems(schema) == []

    # The frozen copies equal their certified source, byte for byte but for the prefix rewrite.
    package = builder._load(builder.PACKAGE_SCHEMA_PATH)["$defs"]
    contract = builder._load(builder.DEFS_SCHEMA_PATH)["$defs"]
    assert schema["$defs"]["control_result"] == builder._rewrite_references(
        package["control_result"]
    )
    for name in builder.FROZEN_COPY_DEFS:
        if name != "control_result":
            assert schema["$defs"][name] == builder._rewrite_references(contract[name]), name
    own = {"mismatch_detail", "unresolved_condition", "fixture_result", "live_result"}
    assert set(schema["$defs"]) == set(builder.FROZEN_COPY_DEFS) | own

    # Enums are the module's own constants.
    fixture = schema["$defs"]["fixture_result"]["properties"]
    live = schema["$defs"]["live_result"]["properties"]
    assert fixture["applicability_source"]["anyOf"][1]["enum"] == list(
        evaluators.APPLICABILITY_SOURCES
    )
    assert live["applicability_source"]["anyOf"][1] == {"type": "string", "const": LIVE_MARKER}
    for variant in (fixture, live):
        assert variant["input_problem"]["anyOf"][1]["enum"] == [
            evaluators.EVIDENCE_BUNDLE_MALFORMED
        ]
    for name in ("fixture_result", "live_result"):
        rule = schema["$defs"][name]["allOf"][0]
        outcomes = rule["if"]["properties"]["control_result"]["properties"]["outcome"]["enum"]
        assert outcomes == list(POSITIVE)
    assert schema["$ref"] == "#/$defs/fixture_result"
    assert builder.variant_schema(schema, "live_result")["$ref"] == "#/$defs/live_result"

    # A planted one-byte change is detected by the same comparison.
    changed = raw.replace(b"EMS_AUTHORITY", b"EMS_AUTHORITX", 1)
    assert changed != raw
    assert changed != checks.canonical_text(builder.build_evaluator_output_schema()).encode("utf-8")


def _all_levels_instance() -> dict:
    wrapper = _first("clean", "HUMAN_REVIEW_REQUIRED")
    wrapper["mismatch_detail"] = {"read": "a read", "expected": "present", "observed": "false"}
    wrapper["control_result"]["applicability_rule_citations"] = [
        {"ems_commit": "a" * 40, "path": "docs/rule.json", "blob": "b" * 40}
    ]
    return wrapper


def test_every_object_level_rejects_an_undeclared_key() -> None:
    schema = _schema()
    assert checks.open_object_problems(schema) == []
    opened = copy.deepcopy(schema)
    del opened["$defs"]["mismatch_detail"]["additionalProperties"]
    assert checks.open_object_problems(opened) != []

    instance = _all_levels_instance()
    live_instance = dict(instance, applicability_source=LIVE_MARKER)
    for validator, document in (
        (_fixture_validator(), instance),
        (_live_validator(), live_instance),
    ):
        assert validator.is_valid(document)
        paths = checks.dict_node_paths(document)
        assert len(paths) >= 6
        for path in paths:
            planted = checks.inject_at(document, path, "undeclared_key", 1)
            assert not validator.is_valid(planted), path


def test_the_evaluator_output_schema_caps_are_pinned_by_measured_values() -> None:
    schema = _schema()
    stripped = builder.schema_without_frozen_copies(schema)
    measurement = _measurement()

    def caps(document: dict) -> list[str]:
        return checks.cap_problems(document, cap_basis=builder.CAP_BASIS, measurement=measurement)

    assert caps(stripped) == []
    assert checks.unconstrained_string_pointers(stripped) == []
    assert set(builder.STRUCTURAL_ONLY_FIELDS) == set(builder.CAP_BASIS)
    listed = {entry["field_kind"] for entry in measurement["no_real_exemplar"]}
    for pointer, basis in builder.CAP_BASIS.items():
        assert basis.startswith("NO_REAL_EXEMPLAR:"), pointer
        assert basis[len("NO_REAL_EXEMPLAR:") :] in listed, basis
        node: object = stripped
        for segment in pointer.split("/")[1:]:
            node = node[segment]  # type: ignore[index]
        assert node["pattern"] == checks.STRUCTURAL_PATTERN, pointer  # type: ignore[index]
        assert "maxLength" not in node, pointer  # type: ignore[operator]

    invented = copy.deepcopy(stripped)
    invented["$defs"]["mismatch_detail"]["properties"]["observed"]["maxLength"] = 80
    assert caps(invented) != []
    unbased = dict(builder.CAP_BASIS)
    del unbased[builder.STRUCTURAL_ONLY_FIELDS[0]]
    assert checks.cap_problems(stripped, cap_basis=unbased, measurement=measurement) != []


def _new_name_problems(schema: dict) -> list[str]:
    return checks.name_shape_problems(builder.schema_without_frozen_copies(schema))


def _frozen_name_problems(schema: dict) -> list[str]:
    frozen = {name: schema["$defs"][name] for name in builder.FROZEN_COPY_DEFS}
    return [
        problem
        for problem in checks.name_shape_problems(frozen)
        if problem.rsplit(": ", 1)[1] not in FROZEN_NAME_EXEMPTIONS
    ]


def test_no_property_name_is_a_forbidden_word() -> None:
    schema = _schema()
    assert _new_name_problems(schema) == []
    assert _frozen_name_problems(schema) == []
    frozen = {name: schema["$defs"][name] for name in builder.FROZEN_COPY_DEFS}
    exempt_hits = {
        problem.rsplit(": ", 1)[1] for problem in checks.name_shape_problems(frozen)
    }
    assert exempt_hits == FROZEN_NAME_EXEMPTIONS
    assert FORBIDDEN_NAME.search("rationale") and FORBIDDEN_NAME.search("summary")

    # Planted names: one among the new definitions, one inside a frozen copy beyond the exemption.
    own = copy.deepcopy(schema)
    own["$defs"]["mismatch_detail"]["properties"]["sc" + "ore"] = {"type": "null"}
    assert _new_name_problems(own) != []
    inside = copy.deepcopy(schema)
    inside["$defs"]["control_result"]["properties"]["ver" + "dict_note"] = {"type": "null"}
    assert _frozen_name_problems(inside) != []
