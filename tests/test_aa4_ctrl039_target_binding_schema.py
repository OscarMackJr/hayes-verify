"""Schema self-validity and shape conformance for the CTRL-039 frozen target binding artifact.

This file tests the artifact's *shape* only. The artifact's *values* are pinned by exactly one
test elsewhere -- `tests/test_aa4_live_runtime.py::test_frozen_binding_matches_target_tuple` --
under D2-04. No test in this file may assert a target value, so a reader who later adds one knows
it is a deliberate boundary being crossed, not an omission.
"""

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "schemas" / "aa4_ctrl039_target_binding.schema.json"
ARTIFACT = REPO_ROOT / "schemas" / "aa4_ctrl039_target_binding.json"


def _schema() -> dict:
    return json.loads(SCHEMA.read_text(encoding="utf-8-sig"))


def _artifact() -> dict:
    return json.loads(ARTIFACT.read_text(encoding="utf-8-sig"))


def test_schema_is_itself_valid():
    Draft202012Validator.check_schema(_schema())


def test_committed_artifact_validates():
    Draft202012Validator(_schema()).validate(_artifact())


def test_fixture_record_with_other_values_validates():
    # Non-vacuity control: proves the schema is shape-only rather than value-pinned. Without this,
    # a future edit that reintroduced const-pinning would silently break every round-trip fixture
    # in plan 02-04 and nothing here would notice.
    fixture = {
        "artifact_id": "AA4-CTRL039-TARGET-BINDING-1.0.0",
        "schema_version": "1.0.0",
        "target": {
            "repository_registry_identity": "REPO-999",
            "repository_identity": "example-org/example-repo",
            "immutable_repository_revision": "0" * 40,
            "scope": "FIXTURE_SCOPE",
        },
        "reviewer_identity": "fixture-reviewer",
    }
    Draft202012Validator(_schema()).validate(fixture)


def _mutate_missing_target(record: dict) -> dict:
    del record["target"]
    return record


def _mutate_missing_root_field(record: dict) -> dict:
    del record["reviewer_identity"]
    return record


def _mutate_revision_wrong_length(record: dict) -> dict:
    record["target"]["immutable_repository_revision"] = record["target"][
        "immutable_repository_revision"
    ][:-1]
    return record


def _mutate_revision_non_hex(record: dict) -> dict:
    revision = record["target"]["immutable_repository_revision"]
    record["target"]["immutable_repository_revision"] = "g" + revision[1:]
    return record


def _mutate_stray_root_key(record: dict) -> dict:
    record["operator"] = {"github_login": "someone"}
    return record


def _mutate_stray_target_key(record: dict) -> dict:
    record["target"]["extra_field"] = "should-not-be-here"
    return record


@pytest.mark.parametrize(
    ("mutate", "expected_match"),
    [
        (_mutate_missing_target, "'target' is a required property"),
        (_mutate_missing_root_field, "'reviewer_identity' is a required property"),
        (_mutate_revision_wrong_length, "does not match"),
        (_mutate_revision_non_hex, "does not match"),
        (_mutate_stray_root_key, "Additional properties are not allowed"),
        (_mutate_stray_target_key, "Additional properties are not allowed"),
    ],
)
def test_schema_rejects_malformed_record(mutate, expected_match):
    record = mutate(copy.deepcopy(_artifact()))
    with pytest.raises(ValidationError, match=expected_match):
        Draft202012Validator(_schema()).validate(record)
