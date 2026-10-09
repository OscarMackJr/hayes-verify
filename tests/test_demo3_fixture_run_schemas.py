"""Phase 37 plan 03: the two closed fixture-run document schemas (D37-03, D37-05, D37-08, D37-09).

The package schema refuses a result stamped with the test-only marker by structure (T-36-48,
T-36-89); the test-only artifact schema admits nothing else. Every weakening control is made on an
in-memory deep copy or through `monkeypatch`; no schema file on disk is edited (R36-E7).

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_fixture_run_schemas.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import subprocess
from pathlib import Path

import demo3_evaluator_output_builder as eob
import demo3_fixture_run_schema_builder as builder
import demo3_schema_checks as checks
import pytest
from jsonschema import Draft202012Validator

import hayes_verify.demo3_control_evaluators as evaluators

REPO_ROOT = builder.REPO_ROOT
MEASUREMENT_PATH = REPO_ROOT / "docs" / "demo3" / "FIELD_LENGTH_MEASUREMENT.json"
PACKAGE_PIN = "a83d07fa51b3f00eb25723eac4ed2aeeaf1a32b833a85fdd138fefe80eedbbe8"
LIVE_PIN = "376e1d37cdce642e29f41f1ea38a716dc65426f690dd3544b282f163ca35131d"
CERTIFIED_PINS = {
    "schemas/demo1a_assessment_package.schema.json": PACKAGE_PIN,
    "schemas/demo1b_live_assessment_package.schema.json": LIVE_PIN,
}
FORBIDDEN_FIELDS = (
    "observed",
    "bundle",
    "content_text",
    "recorded_at_utc",
    "run_root",
    "output_directory",
    "acquired_records",
)
PACKAGE_PROPERTY_NAMES = frozenset(
    {
        "bindings",
        "cited_records",
        "content_sha256",
        "control_id",
        "control_result",
        "controls",
        "criteria_record",
        "design_record",
        "design_ruling_record",
        "ems_pin",
        "evaluator_output",
        "evidence_record_id",
        "fixture_corpus_sha256",
        "fixture_statement",
        "applicability_source",
        "condition_code",
        "detail",
        "expected",
        "input_problem",
        "mismatch_detail",
        "observed",
        "outcome",
        "path",
        "read",
        "record_kind",
        "ruling_commit",
        "schema_version",
        "sha256",
        "unresolved_condition",
    }
)


def _load(path: Path) -> dict:
    return json.loads(path.read_bytes().decode("utf-8"))


def _errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _property_names(schema: object) -> set[str]:
    found: set[str] = set()
    if isinstance(schema, dict):
        properties = schema.get("properties")
        if isinstance(properties, dict):
            found |= set(properties)
        for value in schema.values():
            found |= _property_names(value)
    elif isinstance(schema, list):
        for value in schema:
            found |= _property_names(value)
    return found


def _stamp(document: dict, index: int, value: object) -> dict:
    stamped = copy.deepcopy(document)
    stamped["controls"][index]["evaluator_output"]["applicability_source"] = value
    return stamped


def _repointed(schema: dict) -> dict:
    """An in-memory weakening: the item reference points at the `fixture_result` variant."""
    weakened = copy.deepcopy(schema)
    weakened["$defs"][eob.FIXTURE_VARIANT] = eob.build_evaluator_output_schema()["$defs"][
        eob.FIXTURE_VARIANT
    ]
    items = weakened["properties"]["controls"]["items"]["properties"]
    items["evaluator_output"] = {"$ref": "#/$defs/" + eob.FIXTURE_VARIANT}
    return weakened


@pytest.fixture(scope="module")
def samples() -> dict:
    return {
        evaluators.EMS_AUTHORITY: builder.sample_document(evaluators.EMS_AUTHORITY),
        evaluators.TEST_ONLY_SEAM: builder.sample_document(evaluators.TEST_ONLY_SEAM),
    }


@pytest.fixture(scope="module")
def package_schema() -> dict:
    return _load(builder.PACKAGE_SCHEMA_PATH)


@pytest.fixture(scope="module")
def artifact_schema() -> dict:
    return _load(builder.TEST_ONLY_SCHEMA_PATH)


@pytest.fixture(scope="module")
def pairs(package_schema: dict, artifact_schema: dict, samples: dict) -> list:
    return [
        (package_schema, samples[evaluators.EMS_AUTHORITY]),
        (artifact_schema, samples[evaluators.TEST_ONLY_SEAM]),
    ]


def _assert_closed_and_equal(path: Path, built: dict, schema: dict, sample: dict) -> None:
    Draft202012Validator.check_schema(schema)
    assert path.read_bytes() == checks.canonical_text(built).encode("utf-8")
    assert schema == built
    stripped = eob.schema_without_frozen_copies(schema)
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(stripped) == []
    assert checks.discovery_id_problems(schema) == []
    assert checks.name_shape_problems(stripped) == []
    assert _errors(schema, sample) == []


def test_the_package_schema_is_closed_and_equals_its_builder(
    package_schema: dict, samples: dict
) -> None:
    _assert_closed_and_equal(
        builder.PACKAGE_SCHEMA_PATH,
        builder.build_package_schema(),
        package_schema,
        samples[evaluators.EMS_AUTHORITY],
    )


def test_the_test_only_artifact_schema_is_closed_and_equals_its_builder(
    artifact_schema: dict, samples: dict
) -> None:
    _assert_closed_and_equal(
        builder.TEST_ONLY_SCHEMA_PATH,
        builder.build_test_only_artifact_schema(),
        artifact_schema,
        samples[evaluators.TEST_ONLY_SEAM],
    )


def test_package_schema_refuses_test_only_seam(package_schema: dict, samples: dict) -> None:
    real = samples[evaluators.EMS_AUTHORITY]
    assert _errors(package_schema, real) == []
    weakened = _repointed(package_schema)
    assert len(real["controls"]) == 21
    for index in range(21):
        stamped = _stamp(real, index, evaluators.TEST_ONLY_SEAM)
        assert _errors(package_schema, stamped), index
        assert _errors(weakened, stamped) == [], index
    assert _errors(package_schema, samples[evaluators.TEST_ONLY_SEAM])


def test_test_only_schema_refuses_ems_authority(artifact_schema: dict, samples: dict) -> None:
    seam = samples[evaluators.TEST_ONLY_SEAM]
    assert _errors(artifact_schema, seam) == []
    weakened = _repointed(artifact_schema)
    for index in range(21):
        real_stamp = _stamp(seam, index, evaluators.EMS_AUTHORITY)
        assert _errors(artifact_schema, real_stamp), index
        assert _errors(artifact_schema, _stamp(seam, index, None)), index
        assert _errors(weakened, real_stamp) == [], index
    assert _errors(artifact_schema, samples[evaluators.EMS_AUTHORITY])


def test_each_schema_refuses_the_other_record_kind_and_statement(
    package_schema: dict, artifact_schema: dict, samples: dict
) -> None:
    real = samples[evaluators.EMS_AUTHORITY]
    seam = samples[evaluators.TEST_ONLY_SEAM]
    assert _errors(package_schema, real) == [] and _errors(artifact_schema, seam) == []
    swapped_real = dict(real, record_kind=builder.TEST_ONLY_ARTIFACT_KIND)
    swapped_seam = dict(seam, record_kind=builder.PACKAGE_KIND)
    assert _errors(package_schema, swapped_real)
    assert _errors(artifact_schema, swapped_seam)
    missing = {key: value for key, value in seam.items() if key != "test_only_statement"}
    assert _errors(artifact_schema, missing)
    added = dict(real, test_only_statement=builder.TEST_ONLY_STATEMENT)
    assert _errors(package_schema, added)
    for schema, document in ((package_schema, real), (artifact_schema, seam)):
        text = document["fixture_statement"]
        assert _errors(schema, dict(document, fixture_statement=text[:-1] + "!"))
    altered = dict(seam, test_only_statement=seam["test_only_statement"][:-1] + "!")
    assert _errors(artifact_schema, altered)


def test_every_object_level_refuses_an_undeclared_key(pairs: list) -> None:
    for schema, sample in pairs:
        paths = checks.dict_node_paths(sample)
        assert len(paths) > 100
        for path in paths:
            injected = checks.inject_at(sample, path, "undeclared_key", "x")
            assert _errors(schema, injected), path


def test_the_schemas_have_no_field_for_bundles_observations_clock_or_run_root(
    package_schema: dict, artifact_schema: dict, pairs: list
) -> None:
    cases = ((package_schema, set()), (artifact_schema, {"test_only_statement"}))
    for schema, expected_extra in cases:
        names = _property_names(eob.schema_without_frozen_copies(schema))
        assert names == set(PACKAGE_PROPERTY_NAMES) | expected_extra
        assert not {"recorded_at_utc", "run_root", "output_directory", "bundle"} & names
        assert not {"content_text", "acquired_records"} & names
    for schema, sample in pairs:
        for name in FORBIDDEN_FIELDS:
            assert _errors(schema, dict(sample, **{name: "x"})), name
            injected = checks.inject_at(sample, ("controls", 0), name, "x")
            assert _errors(schema, injected), name


def test_the_schemas_admit_empty_and_non_empty_citation_lists(
    package_schema: dict, artifact_schema: dict, samples: dict
) -> None:
    real = samples[evaluators.EMS_AUTHORITY]
    seam = samples[evaluators.TEST_ONLY_SEAM]
    assert [item["cited_records"] for item in real["controls"]] == [[]] * 21
    assert _errors(package_schema, real) == []
    filled = [i for i, item in enumerate(seam["controls"]) if item["cited_records"]]
    assert filled
    assert _errors(artifact_schema, seam) == []
    base = ("controls", filled[0], "cited_records", 0)
    short = copy.deepcopy(seam)
    cited = short["controls"][filled[0]]["cited_records"][0]
    cited["content_sha256"] = cited["content_sha256"][:63]
    assert _errors(artifact_schema, short)
    extra = checks.inject_at(seam, base, "extra", "x")
    assert _errors(artifact_schema, extra)


def test_the_controls_array_is_21_in_binding_order(pairs: list) -> None:
    for schema, sample in pairs:
        assert len(sample["controls"]) == 21
        short = copy.deepcopy(sample)
        short["controls"].pop()
        assert _errors(schema, short)
        long = copy.deepcopy(sample)
        long["controls"].append(copy.deepcopy(long["controls"][0]))
        assert _errors(schema, long)
        swapped = copy.deepcopy(sample)
        controls = swapped["controls"]
        controls[0], controls[1] = controls[1], controls[0]
        assert _errors(schema, swapped)
        duplicated = copy.deepcopy(sample)
        duplicated["controls"][1] = copy.deepcopy(duplicated["controls"][0])
        assert _errors(schema, duplicated)


def test_the_bindings_block_is_closed_and_patterned(pairs: list) -> None:
    for schema, sample in pairs:
        for key in sample["bindings"]:
            gone = copy.deepcopy(sample)
            del gone["bindings"][key]
            assert _errors(schema, gone), key
        extra = copy.deepcopy(sample)
        extra["bindings"]["extra"] = "x"
        assert _errors(schema, extra)
        short_pin = copy.deepcopy(sample)
        short_pin["bindings"]["ems_pin"] = short_pin["bindings"]["ems_pin"][:39]
        assert _errors(schema, short_pin)
        upper = copy.deepcopy(sample)
        upper["bindings"]["fixture_corpus_sha256"] = upper["bindings"][
            "fixture_corpus_sha256"
        ].upper()
        assert _errors(schema, upper)
        moved = copy.deepcopy(sample)
        moved["bindings"]["design_record"]["path"] = "docs/demo3/OTHER.json"
        assert _errors(schema, moved)


def test_the_schema_caps_cite_the_measurement(package_schema: dict, artifact_schema: dict) -> None:
    measurement = _load(MEASUREMENT_PATH)
    for schema in (package_schema, artifact_schema):
        stripped = eob.schema_without_frozen_copies(schema)
        basis = builder.CAP_BASIS
        assert checks.cap_problems(stripped, cap_basis=basis, measurement=measurement) == []
        widened = copy.deepcopy(stripped)
        widened["$defs"][builder.DIGEST_DEF]["pattern"] = "^[0-9a-f]{65}$"
        assert checks.cap_problems(widened, cap_basis=basis, measurement=measurement)


def _normalised_sha256(relative: str) -> tuple[str, str]:
    raw = (REPO_ROOT / relative).read_bytes()
    return hashlib.sha256(raw).hexdigest(), hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()


def test_the_two_certified_package_schemas_are_byte_unchanged() -> None:
    for relative, pin in CERTIFIED_PINS.items():
        raw, normalised = _normalised_sha256(relative)
        assert pin in (raw, normalised), relative
    result = subprocess.run(
        ["git", "diff", "--quiet", "--", *CERTIFIED_PINS], cwd=REPO_ROOT, check=False
    )
    assert result.returncode == 0


def test_the_reference_constraint_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, samples: dict
) -> None:
    stamped = _stamp(samples[evaluators.EMS_AUTHORITY], 0, evaluators.TEST_ONLY_SEAM)

    def fixture_variant(_source: dict) -> dict:
        both = eob._enum(tuple(evaluators.APPLICABILITY_SOURCES))
        return eob._result_variant(eob._nullable(both))

    monkeypatch.setattr(builder, "_result_variant", fixture_variant)
    disarmed = len(_errors(builder.build_package_schema(), stamped))
    assert disarmed == 0
    monkeypatch.undo()
    restored = len(_errors(builder.build_package_schema(), stamped))
    assert restored >= 1
