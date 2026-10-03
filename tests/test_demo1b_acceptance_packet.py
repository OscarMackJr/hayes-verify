"""The DEMO-1B acceptance packet's pure core, over small in-memory inputs (32-03, ACCEPT-02).

What this file proves: the prediction comparison marks every registered field in one of three
states by code, reads the actual condition codes from the control rationale, names the rule and
the package source of the three mapped comparisons, and never summarises. It reads no package and
no retained body; the real package is first read by 32-05.

Reproduction (never a bare `python`, T-1-28):
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_acceptance_packet.py
"""

from __future__ import annotations

import ast
import copy
import json
import re
from pathlib import Path
from typing import Final

import demo1b_acceptance_builder as builder
import demo1b_sealed_package as sealed

from hayes_verify import demo1b_github_transport as transport

_BUILDER_SOURCE: Final[Path] = Path(builder.__file__)
_FORBIDDEN_KEY: Final[re.Pattern[str]] = re.compile(
    r"summary|verdict|tally|total|match|agree|result", re.IGNORECASE
)
_REFUSAL: Final[str] = "EMS_NOT_APPLICABLE_RULE_ABSENT"
_UNRESOLVED: Final[str] = "APPLICABILITY_UNRESOLVED"
_CODES: Final[list[str]] = [_UNRESOLVED, _REFUSAL, "EVALUATOR_NOT_INVOKED"]
_CONTROL_IDS: Final[tuple[str, ...]] = ("EMS-CTRL-009", "EMS-CTRL-010", "EMS-CTRL-011")
_COMMIT: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"


def _prediction() -> dict:
    return {
        "approved_profile": {"document_sha256": "a" * 64, "path": "docs/x.json"},
        "controls": [
            {
                "control_id": control_id,
                "predicted_applicability": _UNRESOLVED,
                "predicted_condition_codes": list(_CODES),
                "predicted_outcome": "UNSUPPORTED",
                "predicted_refusal_code": _REFUSAL,
                "predicted_refusal_position": 4,
                "predicted_refusing_check": "src/x.py:_entry_refusal",
            }
            for control_id in _CONTROL_IDS
        ],
        "ems_pin": "b" * 40,
        "falsifiers": ["first falsifier.", "second falsifier."],
        "measured_by": ["tests/x.py"],
        "measured_on": "2026-09-27",
        "phase": "28-x",
        "reading_rule": "a rule.",
        "record_kind": "KIND",
        "record_version": "1.0.0",
        "refusal_position_walk": "a walk.",
        "run": {
            "exit_code": 0,
            "per_state_counts": {"PASS": 0, "UNSUPPORTED": len(_CONTROL_IDS)},
            "run_status": "NO_CONTROL_RESOLVED",
        },
        "supersession": "never edited.",
        "target": {
            "commit": _COMMIT,
            "repository": "https://github.com/oscarmackjr-twg/RiskMVP",
        },
    }


def _package() -> dict:
    return {
        "authority_binding": {
            "ems_commit": "b" * 40,
            "supported_control_profile_sha256": "a" * 64,
        },
        "control_results": [
            {
                "control_id": control_id,
                "outcome": "UNSUPPORTED",
                "rationale": {"condition_codes": list(_CODES)},
            }
            for control_id in _CONTROL_IDS
        ],
        "per_state_counts": {"PASS": 0, "UNSUPPORTED": len(_CONTROL_IDS)},
        "run_status": "NO_CONTROL_RESOLVED",
        "target_binding": {
            "target_contract": {
                "repository": {
                    "commit_sha": _COMMIT,
                    "repository_host": "github.com",
                    "repository_name": "RiskMVP",
                    "repository_owner": "oscarmackjr-twg",
                }
            }
        },
        "unresolved_conditions": [
            {"control_id": control_id, "condition_code": _UNRESOLVED, "detail": "d"}
            for control_id in _CONTROL_IDS
        ],
    }


def _rows(prediction: dict, package: dict) -> list[dict]:
    result = builder.comparison_rows(prediction, package)
    return [*result["per_control_rows"], *result["run_level_rows"]]


def _statuses(rows: list[dict], status: str) -> list[tuple[str | None, str]]:
    return [(row["control_id"], row["field"]) for row in rows if row["status"] == status]


def _walk(node: object):
    if isinstance(node, dict):
        for key, value in node.items():
            yield key, value
            yield from _walk(value)
    elif isinstance(node, list):
        for item in node:
            yield from _walk(item)


def test_the_comparison_covers_every_registered_field_and_has_no_summary() -> None:
    result = builder.comparison_rows(_prediction(), _package())
    assert set(result) == {
        "per_control_rows",
        "run_level_rows",
        "falsifiers_as_registered",
        "prediction_metadata_not_compared",
    }
    per_control = result["per_control_rows"]
    field_order = [field for field, _rule, _source in builder.PER_CONTROL_FIELDS]
    assert len(per_control) == len(_CONTROL_IDS) * 6
    for index, control_id in enumerate(_CONTROL_IDS):
        block = per_control[index * 6 : index * 6 + 6]
        assert [row["control_id"] for row in block] == [control_id] * 6
        assert [row["field"] for row in block] == field_order
    run_fields = [row["field"] for row in result["run_level_rows"]]
    assert run_fields == [
        "run.exit_code",
        "run.per_state_counts",
        "run.run_status",
        "ems_pin",
        "approved_profile.document_sha256",
        "target.commit",
        "target.repository",
        "controls[].control_id",
    ]
    for row in [*per_control, *result["run_level_rows"]]:
        assert tuple(row) == builder.ROW_KEYS
        assert row["status"] in builder.STATUSES
    assert result["falsifiers_as_registered"] == _prediction()["falsifiers"]
    assert result["prediction_metadata_not_compared"] == list(
        builder.PREDICTION_METADATA_NOT_COMPARED
    )
    for key, value in _walk(result):
        assert _FORBIDDEN_KEY.search(key) is None, key
        assert isinstance(value, bool) or not isinstance(value, int), key
    assert "DIFFERENT" not in {row["status"] for row in per_control}


def test_a_planted_divergence_is_reported_as_different() -> None:
    baseline = _rows(_prediction(), _package())
    assert _statuses(baseline, builder.STATUS_DIFFERENT) == []

    def different_after(mutate) -> list[tuple[str | None, str]]:
        package = _package()
        mutate(package)
        rows = _rows(_prediction(), package)
        assert len(rows) == len(baseline)
        return _statuses(rows, builder.STATUS_DIFFERENT)

    def outcome(package: dict) -> None:
        package["control_results"][1]["outcome"] = "PASS"

    def code_order(package: dict) -> None:
        package["control_results"][0]["rationale"]["condition_codes"].reverse()

    def run_status(package: dict) -> None:
        package["run_status"] = "SOMETHING_ELSE"

    def count(package: dict) -> None:
        package["per_state_counts"]["PASS"] = 1

    def ems(package: dict) -> None:
        package["authority_binding"]["ems_commit"] = "c" * 40

    def drop(package: dict) -> None:
        del package["control_results"][2]

    assert different_after(outcome) == [("EMS-CTRL-010", "predicted_outcome")]
    assert different_after(code_order) == [("EMS-CTRL-009", "predicted_condition_codes")]
    assert different_after(run_status) == [(None, "run.run_status")]
    assert different_after(count) == [(None, "run.per_state_counts")]
    assert different_after(ems) == [(None, "ems_pin")]
    dropped = different_after(drop)
    assert (None, "controls[].control_id") in dropped
    assert ("EMS-CTRL-011", "predicted_outcome") in dropped
    assert ("EMS-CTRL-011", "predicted_condition_codes") in dropped
    assert ("EMS-CTRL-011", "predicted_refusal_code") in dropped
    assert all(control in (None, "EMS-CTRL-011") for control, _field in dropped)
    package = _package()
    del package["control_results"][2]
    rows = _rows(_prediction(), package)
    missing = [
        row
        for row in rows
        if row["control_id"] == "EMS-CTRL-011" and row["field"] == "predicted_outcome"
    ]
    assert missing[0]["observed"] == "null"


def test_a_field_the_package_does_not_carry_is_never_equal_or_different() -> None:
    not_carried = {"predicted_refusal_position", "predicted_refusing_check", "run.exit_code"}
    plain = _package()
    planted = _package()
    planted["exit_code"] = 0
    planted["predicted_refusal_position"] = 4
    planted["predicted_refusing_check"] = "src/x.py:_entry_refusal"
    for control_result in planted["control_results"]:
        control_result["exit_code"] = 0
        control_result["refusal_position"] = 4
    for package in (plain, planted, {}):
        rows = _rows(_prediction(), package)
        marked = [row for row in rows if row["field"] in not_carried]
        assert len(marked) == len(_CONTROL_IDS) * 2 + 1
        for row in marked:
            assert row["status"] == builder.STATUS_NOT_CARRIED
            assert row["observed"] is None
            assert row["observed_source"] is None
            assert row["rule"] == builder.RULE_NOT_COMPARED
        others = [row for row in rows if row["field"] not in not_carried]
        assert all(row["status"] != builder.STATUS_NOT_CARRIED for row in others)
    assert builder.row_state(0, 0, carried=False, rule=builder.RULE_EQUALS) == (
        builder.STATUS_NOT_CARRIED
    )
    assert builder.row_state(0, 0, carried=True, rule=builder.RULE_NOT_COMPARED) == (
        builder.STATUS_NOT_CARRIED
    )


def test_the_builder_is_leak_scope_clean() -> None:
    builder_source = _BUILDER_SOURCE.read_text(encoding="utf-8")
    assert sealed.leak_scope_problems(builder_source, governed_functions=None) == []
    own_source = Path(__file__).read_text(encoding="utf-8")
    assert sealed.leak_scope_problems(own_source, governed_functions=frozenset()) == []
    planted = builder_source + "\nassert False\n"
    assert sealed.leak_scope_problems(planted, governed_functions=None) != []


def _rules_by_field(rows: list[dict]) -> dict[str, str]:
    return {row["field"]: row["rule"] for row in rows if row["rule"] in builder.MAPPED_RULES}


def test_the_actual_condition_codes_are_read_from_the_control_rationale() -> None:
    package = _package()
    package["unresolved_conditions"][0]["condition_code"] = "SOMETHING_ELSE"
    rows = _rows(_prediction(), package)
    codes = next(
        row
        for row in rows
        if row["control_id"] == "EMS-CTRL-009" and row["field"] == "predicted_condition_codes"
    )
    assert codes["status"] == builder.STATUS_EQUAL
    assert codes["observed_source"] == "control_results[].rationale.condition_codes"
    changed = _package()
    changed["control_results"][0]["rationale"]["condition_codes"] = [_UNRESOLVED, _REFUSAL]
    rows = _rows(_prediction(), changed)
    codes = next(
        row
        for row in rows
        if row["control_id"] == "EMS-CTRL-009" and row["field"] == "predicted_condition_codes"
    )
    assert codes["status"] == builder.STATUS_DIFFERENT
    assert codes["observed"] == json.dumps([_UNRESOLVED, _REFUSAL], separators=(",", ":"))


def test_a_mapped_row_names_its_rule_and_its_package_source() -> None:
    rows = _rows(_prediction(), _package())
    expected = {
        "predicted_refusal_code": (
            builder.RULE_IS_MEMBER_OF,
            "control_results[].rationale.condition_codes",
        ),
        "predicted_applicability": (
            builder.RULE_EQUALS_MAPPED_FIELD,
            "unresolved_conditions[].condition_code",
        ),
        "target.repository": (
            builder.RULE_EQUALS_COMPOSED_REPOSITORY_URL,
            (
                "target_binding.target_contract.repository"
                ".{repository_host,repository_owner,repository_name}"
            ),
        ),
    }
    mapped = [row for row in rows if row["rule"] in builder.MAPPED_RULES]
    assert {row["field"] for row in mapped} == set(expected)
    assert len(mapped) == len(_CONTROL_IDS) * 2 + 1
    for row in mapped:
        assert (row["rule"], row["observed_source"]) == expected[row["field"]]
        assert row["observed"] not in (None, "null")
        assert row["status"] == builder.STATUS_EQUAL
    assert len(_rules_by_field(rows)) == 3

    def different_fields(mutate) -> set[str]:
        package = _package()
        mutate(package)
        found = _rows(_prediction(), package)
        return {r["field"] for r in found if r["status"] == builder.STATUS_DIFFERENT}

    def drop_refusal(package: dict) -> None:
        codes = package["control_results"][0]["rationale"]["condition_codes"]
        codes.remove(_REFUSAL)

    def change_unresolved(package: dict) -> None:
        package["unresolved_conditions"][1]["condition_code"] = "OTHER_CODE"

    def change_owner(package: dict) -> None:
        package["target_binding"]["target_contract"]["repository"]["repository_owner"] = "x"

    assert "predicted_refusal_code" in different_fields(drop_refusal)
    assert different_fields(change_unresolved) == {"predicted_applicability"}
    assert different_fields(change_owner) == {"target.repository"}


def test_every_prediction_key_is_compared_or_listed_as_metadata() -> None:
    path = Path(__file__).resolve().parents[1] / "docs" / "demo1b" / "DEMO_1B_W1_PREDICTION.json"
    prediction = json.loads(path.read_text(encoding="utf-8"))
    registered = {field for field, _rule, _source in builder.PER_CONTROL_FIELDS}
    for control in prediction["controls"]:
        assert set(control) - {"control_id"} <= registered
    assert builder.uncovered_prediction_keys(prediction) == []
    planted = copy.deepcopy(prediction)
    planted["unregistered_top_level"] = 1
    planted["controls"][0]["predicted_extra"] = 1
    found = builder.uncovered_prediction_keys(planted)
    assert "unregistered_top_level" in found
    assert "controls[].predicted_extra" in found


def test_the_ruled_paths_are_the_run_entrys_acquisition_paths() -> None:
    # Read from the run entry's source by AST, never imported: importing it would put this file
    # in the binding-reach sweep's pinned set. Its file name is built from fragments (P32-H14).
    entry_name = "demo1b" + "_run" + ".py"
    entry_path = Path(__file__).resolve().parents[1] / "src" / "hayes_verify" / entry_name
    tree = ast.parse(entry_path.read_text(encoding="utf-8"))
    literals = [
        node.value
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "REPOSITORY_ACQUISITION_PATHS"
        and node.value is not None
    ]
    assert len(literals) == 1
    assert builder.RULED_ACQUISITION_PATHS == ast.literal_eval(literals[0])


_SHA: Final[str] = "ab" * 20
_BODY_DIGEST: Final[str] = "cd" * 32


def _url(kind: str) -> str:
    if kind == builder.KIND_REPOSITORY:
        return transport.repository_url()
    if kind == builder.KIND_COMMIT:
        return transport.commit_url(commit_sha=_SHA)
    if kind == builder.KIND_TREE:
        return transport.tree_url(tree_sha=_SHA)
    return transport.blob_url(blob_sha=_SHA)


_R: Final[str] = builder.KIND_REPOSITORY
_C: Final[str] = builder.KIND_COMMIT
_T: Final[str] = builder.KIND_TREE
_B: Final[str] = builder.KIND_BLOB
_TWELVE: Final[tuple[str, ...]] = (_R, _C, _T, _C, _T, _B, _B, _R, _C, _T, _B, _B)


def _records(kinds: tuple[str, ...]) -> list[dict]:
    return [
        {
            "artifact_id": f"RESP-{index:04d}",
            "body_sha256": _BODY_DIGEST,
            "error": None,
            "method": "GET",
            "status": 200,
            "url": _url(kind),
        }
        for index, kind in enumerate(kinds, start=1)
    ]


def test_the_request_ledger_groups_requests_by_stage() -> None:
    ledger = builder.request_ledger(_records(_TWELVE))
    assert ledger["request_total"] == 12
    assert ledger["every_request_is_a_get_with_status_200_and_no_error"] is True
    assert ledger["derivation_rule"] == builder.LEDGER_DERIVATION_RULE
    stages = ledger["stages"]
    assert [(s["stage"], s["request_count"]) for s in stages] == [
        ("TARGET_RESOLUTION", 3),
        ("REPOSITORY_PROVIDER", 4),
        ("PLATFORM_PROVIDER", 5),
    ]
    assert [s["artifact_ids"][0] for s in stages] == ["RESP-0001", "RESP-0004", "RESP-0008"]
    assert [a["url_kind"] for a in ledger["artifacts"]] == list(_TWELVE)
    assert [a["stage"] for a in ledger["artifacts"]] == (
        ["TARGET_RESOLUTION"] * 3 + ["REPOSITORY_PROVIDER"] * 4 + ["PLATFORM_PROVIDER"] * 5
    )
    assert "https://" not in sealed.canonical_json(ledger)


def test_the_request_ledger_refuses_an_unrecognised_order() -> None:
    refused = builder.LedgerShapeUnrecognisedError

    def refuses(records: list[dict]) -> bool:
        try:
            builder.request_ledger(records)
        except refused:
            return True
        return False

    assert not refuses(_records(_TWELVE))
    assert refuses(_records((_R, _C, _T, _C, _T, _B)))
    assert refuses(_records((_C, _R, _T, _C, _R, _B)))
    unknown = _records(_TWELVE)
    unknown[4]["url"] = transport.repository_url() + "/issues"
    assert refuses(unknown)
    not_ok = _records(_TWELVE)
    not_ok[5]["status"] = 404
    assert refuses(not_ok)
    not_get = _records(_TWELVE)
    not_get[5]["method"] = "POST"
    assert refuses(not_get)
    errored = _records(_TWELVE)
    errored[5]["error"] = "timeout"
    assert refuses(errored)


_MARKER_PATH: Final[str] = "marker/secret-listing-path.txt"
_MARKER_SHA: Final[str] = "9f" * 20


def _tree_body() -> bytes:
    entries = [
        {"path": "README.md", "sha": _MARKER_SHA, "type": "blob"},
        {"path": ".github/workflows/ci.yml", "sha": _MARKER_SHA, "type": "blob"},
        {"path": _MARKER_PATH, "sha": _MARKER_SHA, "type": "blob"},
    ]
    document = {"sha": _SHA, "tree": entries, "truncated": False, "url": "https://x.invalid/t"}
    return json.dumps(document).encode("utf-8")


def test_the_ruled_path_listing_emits_only_booleans_counts_and_ruled_paths() -> None:
    evidence = [
        {"evidence_record_id": "EV-1001", "source": "live_github_api:README.md"},
        {"evidence_record_id": "EV-0001", "source": "live_github_api:repository"},
    ]
    listing = builder.ruled_path_listing(_tree_body(), builder.RULED_ACQUISITION_PATHS, evidence)
    assert set(listing) == {"entry_count", "truncated", "ruled_paths"}
    assert listing["entry_count"] == 3
    assert listing["truncated"] is False
    by_path = {row["path"]: row for row in listing["ruled_paths"]}
    assert list(by_path) == list(builder.RULED_ACQUISITION_PATHS)
    for row in by_path.values():
        assert set(row) == {"path", "listed_in_retained_tree", "evidence_record_ids"}
    assert by_path["README.md"]["listed_in_retained_tree"] is True
    assert by_path["README.md"]["evidence_record_ids"] == ["EV-1001"]
    assert by_path[".github/workflows/ci.yml"]["listed_in_retained_tree"] is True
    assert by_path["SECURITY.md"]["listed_in_retained_tree"] is False
    assert by_path["SECURITY.md"]["evidence_record_ids"] == []
    assert by_path["CODEOWNERS"]["listed_in_retained_tree"] is False
    text = sealed.canonical_json(listing)
    assert _MARKER_PATH not in text
    assert _MARKER_SHA not in text
    assert "x.invalid" not in text
    refused = builder.LedgerShapeUnrecognisedError
    try:
        builder.ruled_path_listing(b"not json " + _MARKER_PATH.encode(), (), [])
    except refused as error:
        assert _MARKER_PATH not in str(error)
        assert error.__cause__ is None
    else:
        raise AssertionError("a malformed tree body was accepted")


def test_the_evidence_record_list_carries_identifiers_and_digests_only() -> None:
    package = {
        "evidence_records": [
            {
                "evidence_record_id": f"EV-{number:04d}",
                "evidence_source_class": "LIVE_GITHUB_API",
                "acquisition_method": "GET",
                "source": "live_github_api:README.md",
                "recorded_at_utc": "2026-09-28T00:00:00Z",
                "content_sha256": _BODY_DIGEST,
            }
            for number in (1, 2, 1001)
        ]
    }
    result = builder.evidence_record_list(package)
    assert set(result) == {"evidence_records", "evidence_record_count"}
    assert result["evidence_record_count"] == len(result["evidence_records"]) == 3
    for entry in result["evidence_records"]:
        assert set(entry) == {
            "evidence_record_id",
            "evidence_source_class",
            "acquisition_method",
            "source",
            "content_sha256",
        }
    assert [e["evidence_record_id"] for e in result["evidence_records"]] == [
        "EV-0001",
        "EV-0002",
        "EV-1001",
    ]
    assert "recorded_at_utc" not in sealed.canonical_json(result)
