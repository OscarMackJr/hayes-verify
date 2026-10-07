"""Phase 36 plan 01: the fixture helpers are contract-valid, digest-bound and test-only.

Every acquisition output built by `demo3_fixture_content` is checked against the frozen Phase 35
schema, every injected content entry against its Phase 35 digest, every degraded construction
against its pre-registered class status, and the seam and synthetic values against their stamps.
Nothing here is a developer ruling, and no value here is a proposal for the D36-01 checkpoint.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import demo3_applicability_seam as seam
import demo3_design_gate as gate
import demo3_field_measurement as m
import demo3_fixture_content as fx
import demo3_synthetic_criteria as sc
import demo3_w1_builder as w
import jsonschema

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo3_comparison_kinds as kinds

REPO_ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = REPO_ROOT / "tests"
SCHEMA_PATH = REPO_ROOT / "docs" / "demo3" / "ACQUISITION_OUTPUT.schema.json"
SCHEMA = json.loads(SCHEMA_PATH.read_bytes().decode("utf-8"))
HELPERS = (
    TESTS_DIR / "demo3_fixture_content.py",
    TESTS_DIR / "demo3_applicability_seam.py",
    TESTS_DIR / "demo3_synthetic_criteria.py",
)
ASKED = (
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
    "EMS-CTRL-039",
    "EMS-CTRL-042",
    "EMS-CTRL-079",
)
REQUIRED_VALUE_IDS = {
    "EMS-CTRL-010": {"REVIEW_COUNT"},
    "EMS-CTRL-013": {"TAG_PATTERN", "AGGREGATION"},
    "EMS-CTRL-014": {"SAMPLE_SIZE", "LINK_MINIMUM", "AGGREGATION"},
    "EMS-CTRL-039": {"REVIEW_COUNT", "AGGREGATION"},
    "EMS-CTRL-042": {"PATTERN"},
}


def _schema_errors(output: dict) -> list[str]:
    """Schema errors of one acquisition output after a JSON round trip (tuples become lists)."""
    document = json.loads(json.dumps(output))
    validator = jsonschema.Draft202012Validator(SCHEMA)
    return [error.message for error in validator.iter_errors(document)]


def _digest_problems(case: dict) -> list[str]:
    """Record ids whose injected bytes do not hash to the digest the output binds."""
    bound: dict[str, str] = {}
    for entry in case["acquisition_output"]["classes"].values():
        for record in entry["records"]:
            bound[record["evidence_record_id"]] = record["content_sha256"]
        for observation in entry["observations"]:
            bound.setdefault(observation["evidence_record_id"], observation["content_sha256"])
            if bound[observation["evidence_record_id"]] != observation["content_sha256"]:
                return [observation["evidence_record_id"]]
    return [
        record_id
        for record_id, item in case["observed_content"].items()
        if bound.get(record_id) != hashlib.sha256(item["content"]).hexdigest()
    ]


def _seam_problems(records: dict) -> list[str]:
    problems = []
    for control_id, record in records.items():
        if tuple(sorted(record)) != seam.SEAM_RECORD_KEYS:
            problems.append(f"{control_id}: keys")
        elif record["applicability_source"] != seam.TEST_ONLY_SEAM:
            problems.append(f"{control_id}: source")
    return problems


def _unprefixed(values) -> list[str]:
    return [value for value in values if not value.startswith(sc.SENTINEL_PREFIX)]


def _statuses(case: dict) -> dict:
    return {cls: entry["status"] for cls, entry in case["acquisition_output"]["classes"].items()}


def _all_cases():
    yield "clean", fx.clean_case()
    for control_id in ASKED:
        yield f"mismatch {control_id}", fx.mismatch_case(control_id)
    for control_id in fx.CONTROL_IDS:
        for kind in fx.DEGRADED_KINDS:
            yield f"{control_id} {kind}", fx.degraded_case(control_id, kind)


def test_every_constructed_acquisition_output_validates_against_the_phase_35_schema() -> None:
    checked = 0
    for name, case in _all_cases():
        assert _schema_errors(case["acquisition_output"]) == [], name
        checked += 1
    assert checked == 1 + 16 + 126
    planted = copy.deepcopy(fx.clean_case()["acquisition_output"])
    planted["classes"]["EMS_UNDECLARED_EVIDENCE"] = {}
    assert _schema_errors(planted) != []


def test_the_clean_case_binds_every_slot_by_digest() -> None:
    case = fx.clean_case()
    assert _digest_problems(case) == []
    assert acquisition.observation_binding_problems(case["acquisition_output"]) == []
    slot_ids = sorted(item["slot_id"] for item in case["observed_content"].values())
    assert slot_ids == sorted(fx.SLOT_ORDER)
    assert len(slot_ids) == 24
    planted = copy.deepcopy(case)
    first = next(iter(planted["observed_content"].values()))
    first["content"] = first["content"] + b"x"
    assert _digest_problems(planted) != []


def test_each_construction_produces_its_pre_registered_phase_35_status() -> None:
    product = {(c, k) for c in fx.CONTROL_IDS for k in fx.DEGRADED_KINDS}
    assert set(fx.CONSTRUCTIONS) == product
    assert set(fx.EXPECTED_STATUS) == product
    for control_id, kind in sorted(product):
        case = fx.degraded_case(control_id, kind)
        wanted = dict.fromkeys(acquisition.SIX_EVIDENCE_SOURCE_CLASSES, "ACQUIRED")
        expected = fx.EXPECTED_STATUS[(control_id, kind)]
        if expected is not None:
            wanted[fx.CLASS_BY_CONTROL[control_id]] = expected
        assert _statuses(case) == wanted, (control_id, kind)


def test_the_follow_on_table_is_the_pre_registered_one() -> None:
    results = {
        (c, k): fx.FOLLOW_ON(c, k, None) for c in fx.CONTROL_IDS for k in fx.DEGRADED_KINDS
    }
    clean = {key for key, value in results.items() if value == fx.CLEAN}
    changed = {key for key, value in results.items() if value == fx.CODE_CHANGED}
    assert len(clean) == 21 and len(changed) == 105
    assert clean == {(c, "insufficient") for c in fx.CONTROL_IDS}
    for control_id in fx.CONTROL_IDS:
        assert results[(control_id, "tampered")] == fx.CODE_CHANGED
        assert results[(control_id, "conflicting")] == fx.CODE_CHANGED


def test_mismatch_content_is_well_formed_and_differs_only_in_the_read_fact() -> None:
    assert tuple(sorted(fx.MISMATCH_CONTENT)) == ASKED
    clean = fx.clean_case()
    for control_id in ASKED:
        case = fx.mismatch_case(control_id)
        assert _schema_errors(case["acquisition_output"]) == []
        assert _digest_problems(case) == []
        own = set(fx.SLOTS_BY_CONTROL[control_id])
        differing = {
            item["slot_id"]
            for record_id, item in case["observed_content"].items()
            if item["content"] != clean["observed_content"][record_id]["content"]
        }
        assert differing and differing <= own, control_id
        assert set(case["observed_content"]) == set(clean["observed_content"])


def test_seam_records_are_stamped_test_only() -> None:
    records = seam.seam_applicability_records(fx.CONTROL_IDS)
    assert len(records) == 21
    assert _seam_problems(records) == []
    for record in records.values():
        assert record["applicability_source"] == "TEST_ONLY_SEAM"
    planted = seam.seam_applicability_records(["EMS-CTRL-009"])
    del planted["EMS-CTRL-009"]["applicability_source"]
    assert _seam_problems(planted) != []
    assert seam.seam_applicability_records(["EMS-CTRL-009"]) is not records


def test_the_ems_stamp_never_changes_a_resolver_value() -> None:
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    real = gate.real_applicability_records(profile)
    stamped = seam.ems_authority_records(real)
    assert len(real) == 21 and len(stamped) == 21
    for record in real:
        after = stamped[record["control_id"]]
        assert after["applicability_source"] == "EMS_AUTHORITY"
        assert {k: v for k, v in after.items() if k != "applicability_source"} == record
        for key in ("applicability", "code", "applicability_rule_citations"):
            assert after[key] == record[key]


def test_every_synthetic_string_carries_the_sentinel_prefix() -> None:
    assert len(sc.SYNTHETIC_VALUES) == 5
    assert _unprefixed(sc.SYNTHETIC_VALUES) == []
    strings: list[str] = []
    for kind, observed, criterion, _verdict in sc.KIND_CASES:
        if isinstance(observed, str) and kind != "TEXT_PATTERN_PRESENT":
            strings.append(observed)
        for key, value in criterion.items():
            if kind == "ARTIFACT_PRESENT" and key == "expected" and value == kinds.PRESENT:
                continue  # R36-E1: the engine's own fixed token, not a synthetic value
            strings.extend(value if isinstance(value, list) else [value])
    for entry in sc.all_admitted_test_criteria().values():
        for value_id, value in entry["ruled_values"].items():
            if isinstance(value, str) and value_id != "AGGREGATION":
                strings.append(value)
    strings = [item for item in strings if isinstance(item, str)]
    assert strings and _unprefixed(strings) == []
    assert _unprefixed(["a plain value"]) != []


def test_all_admitted_test_criteria_cover_exactly_the_sixteen_asked_controls() -> None:
    criteria = sc.all_admitted_test_criteria()
    assert tuple(sorted(criteria)) == ASKED
    rows = {row["control_id"]: row for row in fx.DESIGN_ROWS}
    for control_id, entry in criteria.items():
        assert tuple(sorted(entry)) == ("comparison_kind", "decision", "expected", "ruled_values")
        assert entry["decision"] == "ADMITTED"
        assert entry["comparison_kind"] == rows[control_id]["proposal"]["comparison_kind"]
        assert entry["expected"] == rows[control_id]["proposal"]["expected"]
        assert set(entry["ruled_values"]) == REQUIRED_VALUE_IDS.get(control_id, set())
    assert all_fresh(criteria)


def all_fresh(criteria: dict) -> bool:
    """A second call returns an independent mapping."""
    again = sc.all_admitted_test_criteria()
    again["EMS-CTRL-009"]["decision"] = "NOT_RULED"
    return criteria["EMS-CTRL-009"]["decision"] == "ADMITTED"


def test_no_phase_36_helper_lives_under_a_swept_fixture_directory() -> None:
    fixtures = TESTS_DIR / "fixtures"
    for path in HELPERS:
        assert path.is_file(), path
        assert path.parent == TESTS_DIR
        assert fixtures not in path.parents
    assert w.hayes_ems_value_problems(list(HELPERS)) == []
