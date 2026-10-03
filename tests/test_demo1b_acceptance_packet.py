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

import base64
import copy
import json
import re
from pathlib import Path
from typing import Final

import demo1b_acceptance_builder as builder
import demo1b_sealed_package as sealed
import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1b_github_transport as transport
from hayes_verify.demo1a_git_reader import read_blob_bytes
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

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
    # 32-03 Task 2's stated fallback: the run entry module is not imported here (importing it
    # would add this file to the binding-reach sweep's pinned set), so the four ruled paths are
    # compared as literals.
    assert builder.RULED_ACQUISITION_PATHS == (
        "README.md",
        "SECURITY.md",
        "CODEOWNERS",
        ".github/workflows/ci.yml",
    )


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


_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_DISCLOSURES_PATH: Final[Path] = _ROOT / "docs" / "demo1b" / "DEMO_1_ACCEPTANCE_DISCLOSURES.json"
_DEVELOPER_SELECTIONS: Final[tuple[str, ...]] = (
    "Stays one copy, disclosed (Recommended)",
    "Third status: not carried by the package",
    "Strict, with disclosed injection",
    "Not carried by the package (Recommended)",
    "Equal, each naming its rule (Recommended)",
)
_APPROVED_SCHEMAS: Final[tuple[str, ...]] = (
    "demo1b_live_assessment_package.schema.json",
    "demo1b_live_target_contract.schema.json",
)


def _disclosure_document() -> dict:
    return json.loads(_DISCLOSURES_PATH.read_bytes().decode("utf-8"))


def _not_predicted_inputs() -> dict:
    package = {
        "evidence_records": [
            {
                "evidence_record_id": f"EV-{number:04d}",
                "evidence_source_class": "EMS_REPOSITORY_EVIDENCE",
                "acquisition_method": "LIVE_GITHUB_COMMIT_TREE_BLOB_READ",
                "source": "live_github_api:oscarmackjr-twg/RiskMVP@" + _COMMIT + ":README.md",
                "recorded_at_utc": "2026-09-28T00:00:00Z",
                "content_sha256": _BODY_DIGEST,
            }
            for number in (1001, 1002)
        ]
    }
    return {
        "retained_records": _records(_TWELVE),
        "tree_body": _tree_body(),
        "ruled_paths": builder.RULED_ACQUISITION_PATHS,
        "package": package,
    }


def test_the_not_predicted_section_is_never_a_comparison_row() -> None:
    section = builder.not_predicted_section(**_not_predicted_inputs())
    assert set(section) == {
        "statement",
        "request_ledger",
        "evidence_records",
        "evidence_record_count",
        "ruled_paths",
        "retained_tree",
    }
    assert section["statement"] == builder.NOT_PREDICTED_STATEMENT
    assert section["statement"] == (
        "Nothing in this section was registered by the prediction. None of it is compared with "
        "the prediction and none of it is shown as a match."
    )
    assert set(section["retained_tree"]) == {
        "artifact_ids",
        "body_sha256",
        "entry_count",
        "truncated",
    }
    assert section["retained_tree"]["artifact_ids"] == ["RESP-0003", "RESP-0005", "RESP-0010"]
    assert section["retained_tree"]["body_sha256"] == _BODY_DIGEST
    assert section["evidence_record_count"] == 2
    seen = [key for key, _value in _walk(section)]
    assert seen
    for banned in ("status", "rule", "predicted", "observed"):
        assert banned not in seen, banned
    split = _not_predicted_inputs()
    split["retained_records"][4]["body_sha256"] = "ef" * 32
    refused = builder.LedgerShapeUnrecognisedError
    try:
        builder.not_predicted_section(**split)
    except refused:
        pass
    else:
        raise AssertionError("two tree reads with different body digests were accepted")


def _disclosure_problems(document: dict, root: Path) -> list[str]:
    problems: list[str] = []
    entries = document.get("disclosures", [])
    if [entry.get("disclosure_id") for entry in entries] != list(builder.DISCLOSURE_IDS):
        problems.append("the disclosure ids are not the pinned thirteen, in order")
    for entry in entries:
        name = str(entry.get("disclosure_id"))
        statement = entry.get("statement", "")
        sources = entry.get("sources", [])
        if not statement or not sources:
            problems.append(name + ": empty statement or no source")
        for source in sources:
            if not (root / source["path"]).is_file():
                problems.append(name + ": cited file is missing")
                continue
            quote = source.get("quote")
            if quote is not None:
                text = (root / source["path"]).read_bytes().decode("utf-8")
                lines = text.replace("\r\n", "\n").split("\n")
                if not any(quote in line for line in lines):
                    problems.append(name + ": a quote is not verbatim in " + source["path"])
                if '"' + quote + '"' not in statement:
                    problems.append(name + ": a quote is not quoted in the statement")
            commit = source.get("commit")
            if commit is not None and re.fullmatch(r"[0-9a-f]{40}", commit) is None:
                problems.append(name + ": a commit is not 40-hex")
    return problems


_PINNED_SENTENCES: Final[dict[str, str]] = {
    "W1": "All 21 controls resolved UNSUPPORTED at applicability in this run.",
    "W2": (
        "This phase's replay strips no pointer and uses no allowlist; it injects instead "
        "(see REPLAY_INJECTED_INPUTS)."
    ),
    "W3": "Carried from the v4.0 audit; it concerns the DEMO-1A goldens, not this package.",
    "W4": "Carried from the v4.0 audit.",
    "W5": (
        "Carried from the v4.0 audit; this phase's replay also takes its registry, seams and "
        "EMS root from the run's own pinned inputs."
    ),
    "SEAMLESS_CLASSES": (
        "The service, organizational, application and EMS evidence classes have no acquisition "
        "seam. The run acquired repository and platform evidence only."
    ),
    "NO_PER_CONTROL_PASS_CRITERION": (
        "No per-control pass criterion exists. Hayes sets no EMS value."
    ),
    "WORKFLOW_FILE_WORDING": (
        'The go/no-go packet said "the workflow file", singular. The run read two workflow '
        "files, .github/workflows/ci.yml and .github/workflows/deploy.yml. The developer's "
        "ruling covers that wording gap only."
    ),
    "ONE_COPY": (
        "The package is one copy on this machine, gitignored and uncommitted. The replay can be "
        "performed again only while that copy exists. The committed replay record is what "
        "survives its loss."
    ),
    "REPLAY_INJECTED_INPUTS": (
        "The replay was given the sealed start and finish instants and the sealed HEAD identity. "
        "It proves the run is deterministic given them; it does not independently reproduce "
        "them."
    ),
    "PREDICTED_FIELDS_NOT_CARRIED": (
        "The prediction registers a refusal position and a refusing check per control (D32-18), "
        "and a run exit code (D32-20). The package carries none of them. The run cannot confirm "
        "or refute them. Nothing was derived from source in their place, and the exit code is "
        "not compared with the recorded run output or with the replay."
    ),
    "ROWS_COMPARED_THROUGH_A_RULE": (
        "Three predicted fields have no same-named field in the package and are compared "
        "through a rule (D32-21): the refusal code by membership in the control's condition "
        "codes, applicability against the control's unresolved-condition code, and the target "
        "repository against the address composed from host, owner and name. Each such row names "
        "its rule and the package source it read. EQUAL on these rows is a match under the "
        "rule, not an identical-field match."
    ),
    "REPLAY_AND_EXIT_ARE_NOT_ACCEPTANCE": (
        "Exit code 0, a byte-identical replay and a sealed package are not acceptance."
    ),
}
_DECLARED_VOCABULARY: Final[re.Pattern[str]] = re.compile(
    r"compliant|compliance|score|grade|percent|pass rate|certified|%", re.IGNORECASE
)


def test_every_required_disclosure_is_present_and_cited() -> None:
    document = _disclosure_document()
    assert document["record_kind"] == "DEMO1_ACCEPTANCE_DISCLOSURES"
    assert document["schema_version"] == "1.0.0"
    entries = document["disclosures"]
    assert [entry["disclosure_id"] for entry in entries] == list(builder.DISCLOSURE_IDS)
    assert len(entries) == 13
    for entry in entries:
        assert set(entry) == {"disclosure_id", "title", "statement", "sources"}
        assert entry["statement"].strip()
        assert entry["sources"]
        assert _PINNED_SENTENCES[entry["disclosure_id"]] in entry["statement"]
        assert _DECLARED_VOCABULARY.search(entry["statement"]) is None, entry["disclosure_id"]
        for source in entry["sources"]:
            assert set(source) == {"path", "locator", "quote", "commit"}
            assert (_ROOT / source["path"]).is_file(), source["path"]
            assert source["locator"].strip()
    assert _DISCLOSURES_PATH.read_bytes() == sealed.canonical_json(document).encode("utf-8")
    assert b"\r" not in _DISCLOSURES_PATH.read_bytes()
    assert _disclosure_problems(document, _ROOT) == []
    missing = copy.deepcopy(document)
    del missing["disclosures"][7]
    assert _disclosure_problems(missing, _ROOT) != []


def test_every_disclosure_quote_is_verbatim_in_its_cited_source() -> None:
    document = _disclosure_document()
    assert _disclosure_problems(document, _ROOT) == []
    quoted_from_the_log = {
        source["quote"]
        for entry in document["disclosures"]
        for source in entry["sources"]
        if source["path"].endswith("DISCUSSION-LOG.md") and source["quote"] is not None
    }
    for selection in _DEVELOPER_SELECTIONS:
        assert selection in quoted_from_the_log, selection
    by_id = {entry["disclosure_id"]: entry for entry in document["disclosures"]}
    ruling = by_id["WORKFLOW_FILE_WORDING"]
    commits = [s["commit"] for s in ruling["sources"] if s["commit"] is not None]
    assert commits == ["1e53ee1c3bc50bf31d068c367f5132058fc09bd4"]
    limit = "not an acceptance of the run's result (Phase 32)"
    assert limit in [s["quote"] for s in ruling["sources"]]
    planted = copy.deepcopy(document)
    for entry in planted["disclosures"]:
        if entry["disclosure_id"] == "W2":
            entry["sources"][0]["quote"] = entry["sources"][0]["quote"].replace("looser", "tighter")
            entry["statement"] = entry["statement"].replace("looser", "tighter")
    found = _disclosure_problems(planted, _ROOT)
    assert any("W2" in problem and "verbatim" in problem for problem in found), found
    bad_commit = copy.deepcopy(document)
    bad_commit["disclosures"][7]["sources"][1]["commit"] = "1e53"
    assert _disclosure_problems(bad_commit, _ROOT) != []


def test_no_new_schema_id_or_record_kind_carries_a_discovery_token() -> None:
    docs = _ROOT / "docs" / "demo1b"
    schema_documents = {
        path.name: json.loads(path.read_bytes().decode("utf-8"))
        for path in sorted(docs.glob("*.schema.json"))
    }
    record_documents = {
        path.name: json.loads(path.read_bytes().decode("utf-8"))
        for path in sorted(docs.glob("*.json"))
        if not path.name.endswith(".schema.json")
    }
    assert schema_documents
    assert record_documents
    assert builder.discovery_token_problems(schema_documents, record_documents) == []
    approved = sorted(p.name for p in (_ROOT / "schemas").glob("demo1b_*.schema.json"))
    assert approved == sorted(_APPROVED_SCHEMAS)
    planted_schema = {"planted.schema.json": {"$id": "https://x.invalid/a/result.schema.json"}}
    planted_record = {"planted.json": {"record_kind": builder.BANNED_RECORD_KIND}}
    assert builder.discovery_token_problems(planted_schema, {}) != []
    assert builder.discovery_token_problems({}, planted_record) != []
    evidence_id = {"p.schema.json": {"$id": "https://x.invalid/evidence.schema.json"}}
    assert builder.discovery_token_problems(evidence_id, {}) != []


_SCHEMA_PATH: Final[Path] = _ROOT / "docs" / "demo1b" / "DEMO_1_ACCEPTANCE_PACKET.schema.json"
_STATE_NAMES: Final[tuple[str, ...]] = (
    "AUTHORITY_GAP",
    "FAIL",
    "HUMAN_REVIEW_REQUIRED",
    "NOT_APPLICABLE",
    "PASS",
    "UNSUPPORTED",
)
_RULE_PATH: Final[str] = "registry/archive_assessment_applicability_authority.json"
_SOURCE_AT: Final[str] = "live_github_api:oscarmackjr-twg/RiskMVP@" + _COMMIT + ":"
_EVIDENCE_SHAPES: Final[tuple[tuple[str, str, str, str], ...]] = (
    (
        "EV-0001",
        "EMS_REPOSITORY_EVIDENCE",
        "LIVE_GITHUB_REPOSITORY_METADATA_READ",
        "live_github_api:oscarmackjr-twg/RiskMVP:repository_metadata",
    ),
    (
        "EV-1001",
        "EMS_REPOSITORY_EVIDENCE",
        "LIVE_GITHUB_COMMIT_TREE_BLOB_READ",
        _SOURCE_AT + "README.md",
    ),
    (
        "EV-1002",
        "EMS_PLATFORM_EVIDENCE",
        "LIVE_GITHUB_REPOSITORY_METADATA_READ",
        "live_github_api:oscarmackjr-twg/RiskMVP:repository_metadata",
    ),
    (
        "EV-1003",
        "EMS_PLATFORM_EVIDENCE",
        "LIVE_GITHUB_WORKFLOW_BLOB_READ",
        _SOURCE_AT + ".github/workflows/ci.yml",
    ),
    (
        "EV-1004",
        "EMS_PLATFORM_EVIDENCE",
        "LIVE_GITHUB_WORKFLOW_BLOB_READ",
        _SOURCE_AT + ".github/workflows/deploy.yml",
    ),
)
_LONG_VALUES: Final[tuple[str, ...]] = (
    "LIVE_GITHUB_REPOSITORY_METADATA_READ",
    "LIVE_GITHUB_COMMIT_TREE_BLOB_READ",
    "PLATFORM_ALERT_FLAG_MAY_BE_ABSENT",
    "EMS_NOT_APPLICABLE_RULE_ABSENT",
    "DEMO1B_LIVE_ASSESSMENT_PACKAGE",
    _SOURCE_AT + ".github/workflows/deploy.yml",
)


def _live_package() -> dict:
    package = _package()
    package["package_kind"] = "DEMO1B_LIVE_ASSESSMENT_PACKAGE"
    package["run_manifest"] = {
        "run_id": "RUN-20261001T222230Z-0a1b2c3d",
        "started_at_utc": "2026-10-01T22:22:30Z",
        "finished_at_utc": "2026-10-01T22:22:41Z",
        "hayes_commit": "c" * 40,
    }
    package["per_state_counts"] = {
        **{state: 0 for state in _STATE_NAMES},
        "UNSUPPORTED": len(_CONTROL_IDS),
    }
    package["target_binding"]["target_id"] = "TARGET-riskmvp-live"
    package["target_binding"]["target_contract_sha256"] = "d" * 64
    for index, result in enumerate(package["control_results"]):
        result["evidence_citations"] = [_EVIDENCE_SHAPES[index][0]]
        result["applicability_rule_citations"] = [
            {"ems_commit": "b" * 40, "path": _RULE_PATH, "blob": "e" * 40}
        ]
    package["evidence_records"] = [
        {
            "evidence_record_id": shape[0],
            "evidence_source_class": shape[1],
            "acquisition_method": shape[2],
            "source": shape[3],
            "recorded_at_utc": "2026-10-01T22:22:31Z",
            "content_sha256": _BODY_DIGEST,
        }
        for shape in _EVIDENCE_SHAPES
    ]
    package["known_limitations"] = [
        {"limitation_code": "LIVE_PACKAGE_NOT_PROMOTED", "statement": "not promoted"},
        {"limitation_code": "PLATFORM_ALERT_FLAG_MAY_BE_ABSENT", "statement": "may be absent"},
    ]
    return package


def _committed_prediction_falsifiers() -> list[str]:
    path = _ROOT / "docs" / "demo1b" / "DEMO_1B_W1_PREDICTION.json"
    return json.loads(path.read_bytes().decode("utf-8"))["falsifiers"]


def _live_prediction() -> dict:
    prediction = _prediction()
    prediction["falsifiers"] = _committed_prediction_falsifiers()
    prediction["run"]["per_state_counts"] = {
        **{state: 0 for state in _STATE_NAMES},
        "UNSUPPORTED": len(_CONTROL_IDS),
    }
    for control in prediction["controls"]:
        control["predicted_refusing_check"] = (
            "src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal"
        )
    return prediction


def _packet_inputs() -> dict:
    return {
        "package": _live_package(),
        "package_sha256": "1a" * 32,
        "retained_records": _records(_TWELVE),
        "tree_body": _tree_body(),
        "ruled_paths": builder.RULED_ACQUISITION_PATHS,
        "prediction": _live_prediction(),
        "prediction_sha256": "2b" * 32,
        "consumption_record": {"started_point": "BEFORE_ANY_REQUEST"},
        "consumption_sha256": "3c" * 32,
        "consumption_commit": "4d" * 20,
        "replay_record": {"output_sha256": "5e" * 32},
        "replay_record_sha256": "6f" * 32,
        "disclosures": _disclosure_document()["disclosures"],
    }


def _synthetic_packet() -> dict:
    return builder.build_packet(**_packet_inputs())


def _schema() -> dict:
    return json.loads(_SCHEMA_PATH.read_bytes().decode("utf-8"))


def _schema_errors(schema: dict, document: object) -> list[str]:
    validator = Draft202012Validator(schema)
    return [error.message[:200] for error in validator.iter_errors(document)]


def test_the_packet_validates_against_its_closed_schema() -> None:
    schema = _schema()
    Draft202012Validator.check_schema(schema)
    assert b"\r" not in _SCHEMA_PATH.read_bytes()
    packet = _synthetic_packet()
    assert _schema_errors(schema, packet) == []
    assert packet["disclosures"] == _disclosure_document()["disclosures"]
    text = sealed.canonical_json(packet)
    for value in _LONG_VALUES:
        assert value in text, value
    assert len(_SOURCE_AT + ".github/workflows/deploy.yml") == 109
    assert [len(v) for v in _LONG_VALUES[:5]] == [36, 33, 33, 30, 30]
    assert set(packet) == set(schema["properties"])
    assert packet["what_this_packet_is_not"] == list(builder.WHAT_THIS_PACKET_IS_NOT)
    for removed in ("subject", "not_predicted", "disclosures"):
        broken = {key: value for key, value in packet.items() if key != removed}
        assert _schema_errors(schema, broken) != [], removed
    for dropped in ("profile_kind", "canonical_json_form", "contract_kind", "control_version"):
        assert dropped not in text


def _dict_node_paths(document: object) -> list[tuple[object, ...]]:
    paths: list[tuple[object, ...]] = []

    def _descend(node: object, path: tuple[object, ...]) -> None:
        if isinstance(node, dict):
            paths.append(path)
            for key, value in node.items():
                _descend(value, (*path, key))
        elif isinstance(node, list):
            for index, item in enumerate(node):
                _descend(item, (*path, index))

    _descend(document, ())
    return paths


def _inject_at(document: dict, path: tuple[object, ...], key: str, value: object) -> dict:
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated


def _schema_object_nodes(schema: object) -> list[dict]:
    nodes: list[dict] = []

    def _descend(node: object) -> None:
        if isinstance(node, dict):
            if node.get("type") == "object":
                nodes.append(node)
            for value in node.values():
                _descend(value)
        elif isinstance(node, list):
            for item in node:
                _descend(item)

    _descend(schema)
    return nodes


def _open_object_problems(schema: dict) -> list[str]:
    nodes = _schema_object_nodes(schema)
    if not nodes:
        return ["no object node"]
    return [
        f"object node without additionalProperties:false: {sorted(node)}"
        for node in nodes
        if node.get("additionalProperties") is not False
    ]


def test_every_object_schema_declares_additional_properties_false() -> None:
    schema = _schema()
    assert _open_object_problems(schema) == []
    assert len(_schema_object_nodes(schema)) >= 20
    for node in _schema_object_nodes(schema):
        assert sorted(node["required"]) == sorted(node["properties"])
    without = copy.deepcopy(schema)
    del without["properties"]["subject"]["properties"]["replay_record"]["additionalProperties"]
    assert _open_object_problems(without) != []
    planted = copy.deepcopy(schema)
    planted["properties"]["planted"] = {"type": "object"}
    assert _open_object_problems(planted) != []
    assert _open_object_problems({}) == ["no object node"]


def _string_brace_count(node: object) -> int:
    if isinstance(node, str):
        return node.count("{")
    if isinstance(node, dict):
        return sum(_string_brace_count(v) for v in node.values())
    if isinstance(node, list):
        return sum(_string_brace_count(v) for v in node)
    return 0


def test_every_object_level_rejects_an_undeclared_key() -> None:
    schema = _schema()
    packet = _synthetic_packet()
    assert _schema_errors(schema, packet) == []
    paths = _dict_node_paths(packet)
    # One observed_source descriptor carries literal braces inside a string; they are not nodes.
    structural_braces = sealed.canonical_json(packet).count("{") - _string_brace_count(packet)
    assert len(paths) == structural_braces, (len(paths), structural_braces)
    assert len(paths) >= 60, len(paths)
    for path in paths:
        mutated = _inject_at(packet, path, "unexpected_extra_key", "intruder")
        assert _schema_errors(schema, mutated) != [], path or ("<root>",)


_NAME_SHAPE: Final[re.Pattern[str]] = re.compile(
    r"score|grade|rating|percent|pct|ratio|rate|compli|certif|verdict|summary|tally",
    re.IGNORECASE,
)
_DISCLOSURES_POINTER: Final[str] = "/properties/disclosures"


def _node_at(schema: dict, pointer: str) -> object:
    node: object = schema
    for segment in pointer.split("/")[1:]:
        node = node[int(segment)] if isinstance(node, list) else node[segment]
    return node


def _is_string_node(node: dict) -> bool:
    kind = node.get("type")
    return kind == "string" or (isinstance(kind, list) and "string" in kind)


def _unconstrained_string_pointers(schema: object, pointer: str = "") -> list[str]:
    """Pointers of every string node with no `const`, `enum` or `pattern`, outside the
    disclosures subtree."""
    if pointer == _DISCLOSURES_POINTER:
        return []
    found: list[str] = []
    if isinstance(schema, dict):
        constrained = any(key in schema for key in ("const", "enum", "pattern"))
        if _is_string_node(schema) and not constrained:
            found.append(pointer)
        for key, value in schema.items():
            found.extend(_unconstrained_string_pointers(value, pointer + "/" + key))
    elif isinstance(schema, list):
        for index, value in enumerate(schema):
            found.extend(_unconstrained_string_pointers(value, pointer + "/" + str(index)))
    return found


def _letter_class_problems(pattern: str) -> list[str]:
    """Character classes in a regular expression that are not a digit or hex-digit class."""
    problems: list[str] = []
    index = 0
    while index < len(pattern):
        char = pattern[index]
        if char == "\\":
            index += 2
            continue
        if char == "[":
            end = index + 1
            while end < len(pattern) and pattern[end] != "]":
                end += 2 if pattern[end] == "\\" else 1
            body = pattern[index + 1 : end]
            if body not in ("0-9", "0-9a-f"):
                problems.append(body)
            index = end
        index += 1
    return problems


def _patterns(schema: object) -> list[str]:
    found: list[str] = []
    if isinstance(schema, dict):
        if isinstance(schema.get("pattern"), str):
            found.append(schema["pattern"])
        for value in schema.values():
            found.extend(_patterns(value))
    elif isinstance(schema, list):
        for value in schema:
            found.extend(_patterns(value))
    return found


_ROW_FIELD_POINTERS: Final[tuple[str, ...]] = (
    "/properties/comparison/properties/per_control_rows/items/properties/",
    "/properties/comparison/properties/run_level_rows/items/properties/",
)
_REAL_TEXT_FORMS: Final[tuple[str, ...]] = (
    "null",
    "0",
    "21",
    "4",
    '"UNSUPPORTED"',
    '"NO_CONTROL_RESOLVED"',
    '["APPLICABILITY_UNRESOLVED","EMS_NOT_APPLICABLE_RULE_ABSENT","EVALUATOR_NOT_INVOKED"]',
    "[" + ",".join(f'"EMS-CTRL-{number:03d}"' for number in range(1, 22)) + "]",
    (
        '{"AUTHORITY_GAP":0,"FAIL":0,"HUMAN_REVIEW_REQUIRED":0,"NOT_APPLICABLE":0,'
        '"PASS":0,"UNSUPPORTED":21}'
    ),
    '"' + "ab" * 20 + '"',
    '"' + "cd" * 32 + '"',
    '"src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal"',
    '"https://github.com/oscarmackjr-twg/RiskMVP"',
)
_REFUSED_TEXT_FORMS: Final[tuple[str, ...]] = (
    "the run resolved every control and found nothing wrong",
    "a" * 32,
    '"SOME_OTHER_CODE"',
    '"https://github.com/someone-else/OtherRepo"',
    '"src/hayes_verify/other_module.py:_entry_refusal"',
    "[" + ",".join('"EMS-CTRL-001"' for _ in range(65)) + "]",
    "1234",
)


def test_every_packet_string_is_tightly_constrained() -> None:
    schema = _schema()
    assert _unconstrained_string_pointers(schema) == []
    planted = copy.deepcopy(schema)
    planted["properties"]["subject"]["properties"]["run_id"] = {"type": "string"}
    assert _unconstrained_string_pointers(planted) != []
    assert _unconstrained_string_pointers({"type": "string"}) == [""]
    pointers = [row + name for row in _ROW_FIELD_POINTERS for name in ("predicted", "observed")]
    assert len(pointers) == 4
    for pointer in pointers:
        node = _node_at(schema, pointer)
        node = node["anyOf"][0] if "anyOf" in node else node
        assert node["pattern"] == builder.PREDICTED_OBSERVED_PATTERN, pointer
        validator = Draft202012Validator(node)
        for text in _REAL_TEXT_FORMS:
            assert list(validator.iter_errors(text)) == [], (pointer, text)
        for text in _REFUSED_TEXT_FORMS:
            assert list(validator.iter_errors(text)) != [], (pointer, text)
    for pattern in _patterns(schema):
        assert _letter_class_problems(pattern) == [], pattern
    assert _letter_class_problems("^[A-Z0-9_]{1,31}$") == ["A-Z0-9_"]
    assert _letter_class_problems("^[0-9a-f]{40}$") == []


def _enum_values(node: dict) -> list:
    return list(node["enum"]) if "enum" in node else [node["const"]]


def test_every_code_bearing_field_is_an_exact_enumeration_of_this_runs_values() -> None:
    schema = _schema()
    assert set(builder.CODE_BEARING_POINTERS.values()) == set(builder.PACKET_ENUMS)
    for pointer, key in builder.CODE_BEARING_POINTERS.items():
        node = _node_at(schema, pointer)
        assert _enum_values(node) == list(builder.PACKET_ENUMS[key]), pointer
    packet = _synthetic_packet()
    assert _schema_errors(schema, packet) == []
    outside: list[tuple[tuple[object, ...], str]] = [
        (("subject", "package_kind"), "SOME_OTHER_PACKAGE_KIND"),
        (("subject", "target_id"), "TARGET-another"),
        (("subject", "target_commit_sha"), "9" * 40),
        (("subject", "consumption_record", "started_point"), "AFTER_THE_RUN"),
        (("subject", "consumption_record", "path"), "docs/other.json"),
        (("subject", "prediction", "path"), "docs/other.json"),
        (("subject", "replay_record", "path"), "docs/other.json"),
        (("run_status",), "PARTIALLY_RESOLVED"),
        (("controls", 0, "outcome"), "PARTIALLY_RESOLVED"),
        (("controls", 0, "condition_codes", 0), "SOME_NEW_CONDITION"),
        (("controls", 0, "applicability_rule_citation_paths", 0), "registry/other.json"),
        (("known_limitation_codes", 0), "SOME_NEW_LIMITATION"),
        (("comparison", "per_control_rows", 0, "field"), "predicted_other"),
        (("comparison", "per_control_rows", 0, "rule"), "EQUALS_LOOSELY"),
        (("comparison", "per_control_rows", 0, "status"), "MOSTLY_EQUAL"),
        (("comparison", "per_control_rows", 0, "observed_source"), "package.anything"),
        (("comparison", "run_level_rows", 0, "field"), "run.other"),
        (("comparison", "run_level_rows", 1, "rule"), "EQUALS_LOOSELY"),
        (("comparison", "run_level_rows", 1, "status"), "MOSTLY_EQUAL"),
        (("comparison", "run_level_rows", 1, "observed_source"), "package.anything"),
        (("comparison", "falsifiers_as_registered", 0), "Any control is wrong."),
        (("comparison", "prediction_metadata_not_compared", 0), "other.path"),
        (("not_predicted", "request_ledger", "derivation_rule"), "Derived some other way."),
        (("not_predicted", "request_ledger", "stages", 0, "stage"), "SOME_NEW_STAGE"),
        (("not_predicted", "request_ledger", "artifacts", 0, "stage"), "SOME_NEW_STAGE"),
        (("not_predicted", "request_ledger", "artifacts", 0, "url_kind"), "ISSUES"),
        (("not_predicted", "evidence_records", 0, "evidence_source_class"), "EMS_OTHER_EVIDENCE"),
        (("not_predicted", "evidence_records", 0, "acquisition_method"), "LIVE_GITHUB_OTHER_READ"),
        (("not_predicted", "evidence_records", 1, "source"), _SOURCE_AT + "LICENSE"),
        (("not_predicted", "ruled_paths", 0, "path"), "LICENSE"),
    ]
    for path, value in outside:
        mutated = copy.deepcopy(packet)
        target = mutated
        for segment in path[:-1]:
            target = target[segment]
        target[path[-1]] = value
        assert _schema_errors(schema, mutated) != [], path
    source_node = _node_at(schema, _ROW_FIELD_POINTERS[0] + "observed_source/anyOf/0")
    assert builder.OBSERVED_SOURCES == tuple(source_node["enum"])
    assert len(builder.OBSERVED_SOURCES) == 10
    sources = {source for _field, _rule, source in builder.PER_CONTROL_FIELDS if source}
    sources |= {source for _field, _rule, source in builder.RUN_LEVEL_FIELDS if source}
    assert sources == set(builder.OBSERVED_SOURCES)
    composed = builder.COMPOSED_REPOSITORY_URL_SOURCE
    assert [s for s in builder.OBSERVED_SOURCES if "://" in s] in ([], [composed])
    assert [s for s in builder.OBSERVED_SOURCES if "{" in s] == [composed]
    carriers = [
        row["field"]
        for row in packet["comparison"]["run_level_rows"]
        if row["observed_source"] == composed
    ]
    assert carriers == ["target.repository"]
    assert not [
        row
        for row in packet["comparison"]["per_control_rows"]
        if row["observed_source"] == composed
    ]
    not_carried = copy.deepcopy(packet)
    assert not_carried["comparison"]["run_level_rows"][0]["observed_source"] is None
    assert _schema_errors(schema, not_carried) == []
    for bad_id in ("NOT-A-CONTROL", "EMS-CTRL-9", 7):
        mutated = copy.deepcopy(packet)
        mutated["comparison"]["per_control_rows"][0]["control_id"] = bad_id
        assert _schema_errors(schema, mutated) != [], bad_id
    run_level = copy.deepcopy(packet)
    assert run_level["comparison"]["run_level_rows"][0]["control_id"] is None
    run_level["comparison"]["run_level_rows"][0]["control_id"] = "EMS-CTRL-001"
    assert _schema_errors(schema, run_level) == []


def _property_names(schema: object) -> list[str]:
    names: list[str] = []
    if isinstance(schema, dict):
        properties = schema.get("properties")
        if isinstance(properties, dict):
            names.extend(properties)
        for value in schema.values():
            names.extend(_property_names(value))
    elif isinstance(schema, list):
        for value in schema:
            names.extend(_property_names(value))
    return names


def _shaped_names(schema: object) -> list[str]:
    return [name for name in _property_names(schema) if _NAME_SHAPE.search(name)]


def test_no_schema_property_name_is_score_grade_percentage_or_compliance_shaped() -> None:
    schema = _schema()
    names = _property_names(schema)
    assert len(names) >= 80, len(names)
    assert _shaped_names(schema) == []
    planted = copy.deepcopy(schema)
    planted["properties"]["overall_score"] = {"type": "integer"}
    planted["properties"]["subject"]["properties"]["compliance_state"] = {"type": "string"}
    assert set(_shaped_names(planted)) == {"overall_score", "compliance_state"}


def _integer_pointers(schema: object, pointer: str = "") -> set[str]:
    """Packet pointers of every integer node: a `properties` step names a key, an `items` step
    is `*`."""
    found: set[str] = set()
    if not isinstance(schema, dict):
        return found
    kind = schema.get("type")
    if kind == "integer" or (isinstance(kind, list) and "integer" in kind):
        found.add(pointer)
    for name, child in (schema.get("properties") or {}).items():
        found |= _integer_pointers(child, pointer + "/" + name)
    if isinstance(schema.get("items"), dict):
        found |= _integer_pointers(schema["items"], pointer + "/*")
    for branch in schema.get("anyOf") or []:
        found |= _integer_pointers(branch, pointer)
    return found


def _number_nodes(schema: object) -> int:
    count = 0
    if isinstance(schema, dict):
        kind = schema.get("type")
        if kind == "number" or (isinstance(kind, list) and "number" in kind):
            count += 1
        count += sum(_number_nodes(value) for value in schema.values())
    elif isinstance(schema, list):
        count += sum(_number_nodes(value) for value in schema)
    return count


def test_the_schema_admits_integers_only_at_the_pinned_pointers() -> None:
    schema = _schema()
    assert _integer_pointers(schema) == set(builder.PACKET_INTEGER_POINTERS)
    assert len(builder.PACKET_INTEGER_POINTERS) == 11
    assert _number_nodes(schema) == 0
    planted = copy.deepcopy(schema)
    planted["properties"]["tally_free_extra"] = {"type": "integer"}
    assert _integer_pointers(planted) != set(builder.PACKET_INTEGER_POINTERS)
    planted_number = copy.deepcopy(schema)
    planted_number["properties"]["control_count"] = {"type": "number"}
    assert _number_nodes(planted_number) == 1


_TEMPLATE_VOCABULARY: Final[re.Pattern[str]] = re.compile(
    r"(?i)compliant|compliance|score|grade|percent|pass rate|certified|\ball\b"
    r"|\b[0-9]+ of [0-9]+\b|matches|as expected|as predicted"
)
_NOT_ACCEPTANCE: Final[str] = (
    "Exit code 0, a byte-identical replay and a sealed package are not acceptance."
)


def _packet_values(node: object) -> list[str]:
    """Every string, key and rendered scalar in the packet, longest first."""
    found: set[str] = set()
    stack = [node]
    while stack:
        item = stack.pop()
        if isinstance(item, dict):
            found.update(item)
            stack.extend(item.values())
        elif isinstance(item, list):
            stack.extend(item)
        elif isinstance(item, str):
            found.add(item)
        else:
            found.add(builder.canonical_text(item))
    return sorted((v for v in found if v), key=len, reverse=True)


def test_the_markdown_view_is_generated_from_the_packet() -> None:
    packet = _synthetic_packet()
    view = builder.render_packet_markdown(packet)
    assert view == builder.render_packet_markdown(packet)
    assert view.endswith("\n") and not view.endswith("\n\n")
    changed = copy.deepcopy(packet)
    changed["comparison"]["per_control_rows"][0]["status"] = "DIFFERENT"
    assert builder.render_packet_markdown(changed) != view
    shortened = copy.deepcopy(packet)
    removed = shortened["disclosures"].pop(5)["disclosure_id"]
    assert "### " + removed + " -- " in view
    assert "### " + removed + " -- " not in builder.render_packet_markdown(shortened)
    for control in packet["controls"]:
        assert control["control_id"] in view
    for state, number in packet["per_state_counts"].items():
        assert "- " + state + ": " + str(number) in view
    rows = packet["comparison"]["per_control_rows"] + packet["comparison"]["run_level_rows"]
    assert rows
    for row in rows:
        assert row["rule"] in view and row["status"] in view
        if row["observed_source"] is not None:
            assert row["observed_source"] in view
    for sentence in packet["what_this_packet_is_not"]:
        assert sentence in view
    for disclosure in packet["disclosures"]:
        assert disclosure["disclosure_id"] in view
    assert "%" not in view
    template = view
    for value in _packet_values(packet):
        template = template.replace(value, "")
    assert template.strip()
    assert _TEMPLATE_VOCABULARY.search(template) is None, _TEMPLATE_VOCABULARY.search(template)


def test_the_markdown_problems_helper_fires_on_an_edit_anywhere() -> None:
    packet = _synthetic_packet()
    view = builder.render_packet_markdown(packet)
    assert builder.markdown_problems(view, packet) == []
    lines = view.split("\n")
    appended = builder.markdown_problems(view + "tail", packet)
    assert appended != [] and appended[0].startswith("line " + str(len(lines)) + ":")
    where = lines.index("## Subject")
    deleted = lines[:where] + lines[where + 1 :]
    problems = builder.markdown_problems("\n".join(deleted), packet)
    assert problems != [] and problems[0].startswith("line " + str(where + 1) + ":")
    edited = list(lines)
    edited[where] = edited[where].replace("Subject", "Subjecx")
    problems = builder.markdown_problems("\n".join(edited), packet)
    assert problems != [] and problems[0].startswith("line " + str(where + 1) + ":")


def test_the_packet_states_that_exit_zero_a_replay_and_a_seal_are_not_acceptance() -> None:
    packet = _synthetic_packet()
    assert _NOT_ACCEPTANCE in packet["what_this_packet_is_not"]
    wanted = "REPLAY_AND_EXIT_ARE_NOT_ACCEPTANCE"
    disclosure = [d for d in packet["disclosures"] if d["disclosure_id"] == wanted]
    assert len(disclosure) == 1
    assert _NOT_ACCEPTANCE in disclosure[0]["statement"]
    first_screen = "\n".join(builder.render_packet_markdown(packet).split("\n")[:30])
    assert _NOT_ACCEPTANCE in first_screen


# ---------------------------------------------------------------------------------------------
# 32-05: the committed packet and its view (ACCEPT-02, D32-06, D32-07, D32-11).
# ---------------------------------------------------------------------------------------------

_PACKET_PATH: Final[Path] = _ROOT / "docs" / "demo1b" / "DEMO_1_ACCEPTANCE_PACKET.json"
_VIEW_PATH: Final[Path] = _ROOT / "docs" / "demo1b" / "DEMO_1_ACCEPTANCE_PACKET.md"
# The consumption record's path handed to `blob_at_commit`, assembled at run time from
# fragments (32-05 Task 2, P32-H14; developer ruling "Approve the fragment constant").
_CONSUMPTION_RELATIVE: Final[str] = ".planning/v4.1-DEMO1B-" + "CONSUMP" + "TION" + ".json"

PACKET_SHA256: Final[str] = (
    "e35c66c50603dfc8084840b4d64bd93527f508f9a0c05134c68b933035944518"
)
PACKET_VIEW_SHA256: Final[str] = (
    "11e2dfcda52d2428dd8d67cfa83120b1fbe94d767c6eba5eb080084abd4f35c5"
)


def _committed_packet() -> dict:
    return json.loads(_PACKET_PATH.read_bytes().decode("utf-8"))


def test_the_committed_packet_validates_against_its_closed_schema() -> None:
    schema = _schema()
    packet = _committed_packet()
    assert packet["record_kind"] == "DEMO1_ACCEPTANCE_PACKET"
    assert _schema_errors(schema, packet) == []
    assert packet["disclosures"] == _disclosure_document()["disclosures"]
    assert packet["what_this_packet_is_not"] == list(builder.WHAT_THIS_PACKET_IS_NOT)


def test_the_committed_packet_equals_a_rebuild_from_the_sealed_package() -> None:
    if sealed.package_is_absent(sealed.SEALED_RUN_DIRECTORY):
        pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)
    rebuilt = sealed.canonical_json(
        builder.build_packet_from_run_directory(sealed.SEALED_RUN_DIRECTORY)
    )
    committed = _PACKET_PATH.read_bytes()
    assert sealed.sha256_hex(rebuilt.encode("utf-8")) == sealed.sha256_hex(committed)


def test_the_committed_packet_and_view_are_pinned_by_digest() -> None:
    packet_bytes = _PACKET_PATH.read_bytes()
    view_bytes = _VIEW_PATH.read_bytes()
    assert sealed.sha256_hex(packet_bytes) == PACKET_SHA256
    assert sealed.sha256_hex(view_bytes) == PACKET_VIEW_SHA256
    assert b"\r" not in packet_bytes
    assert b"\r" not in view_bytes
    text = packet_bytes.decode("utf-8")
    assert text == sealed.canonical_json(json.loads(text))


def test_the_committed_view_is_the_renderers_output() -> None:
    view_text = _VIEW_PATH.read_bytes().decode("utf-8")
    assert builder.markdown_problems(view_text, _committed_packet()) == []
    assert view_text.startswith("# DEMO-1 Acceptance Packet\n")


def test_every_skip_in_this_file_is_guarded_by_the_absence_predicate() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    assert sealed.skip_site_problems(source) == []


# ---------------------------------------------------------------------------------------------
# 32-05 Task 2: what the committed packet holds (D32-09, D32-11, D32-18, D32-20, D32-21).
# ---------------------------------------------------------------------------------------------

_PREDICTION_SHA256: Final[str] = (
    "33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704"
)
_ROW_NOT_CARRIED: Final[frozenset[str]] = frozenset(
    {"predicted_refusal_position", "predicted_refusing_check", "run.exit_code"}
)
_MAPPED_ROWS: Final[frozenset[tuple[str, str, str]]] = frozenset(
    {
        (
            "predicted_refusal_code",
            "IS_MEMBER_OF",
            "control_results[].rationale.condition_codes",
        ),
        (
            "predicted_applicability",
            "EQUALS_MAPPED_FIELD",
            "unresolved_conditions[].condition_code",
        ),
        (
            "target.repository",
            "EQUALS_COMPOSED_REPOSITORY_URL",
            builder.COMPOSED_REPOSITORY_URL_SOURCE,
        ),
    }
)


def _committed_file_json(relative: str) -> dict:
    return json.loads((_ROOT / relative).read_bytes().decode("utf-8"))


def test_the_committed_packet_has_no_different_row() -> None:
    packet = _committed_packet()
    per_control = packet["comparison"]["per_control_rows"]
    run_level = packet["comparison"]["run_level_rows"]
    assert [row for row in per_control + run_level if row["status"] == "DIFFERENT"] == []
    prediction = _committed_file_json(builder.PREDICTION_PATH)
    control_ids = [c["control_id"] for c in prediction["controls"]]
    fields = [field for field, _rule, _source in builder.PER_CONTROL_FIELDS]
    assert len(control_ids) == 21
    assert len(per_control) == 126
    assert [(r["control_id"], r["field"]) for r in per_control] == [
        (control_id, field) for control_id in control_ids for field in fields
    ]
    assert len(run_level) == 8
    assert [r["field"] for r in run_level] == [f for f, _r, _s in builder.RUN_LEVEL_FIELDS]
    rows = per_control + run_level
    not_carried = {r["field"] for r in rows if r["status"] == "NOT_CARRIED_BY_THE_PACKAGE"}
    assert not_carried == _ROW_NOT_CARRIED
    for row in rows:
        carried = row["status"] != "NOT_CARRIED_BY_THE_PACKAGE"
        assert carried == (row["field"] not in _ROW_NOT_CARRIED)
        triple = (row["field"], row["rule"], row["observed_source"])
        assert (row["rule"] in builder.MAPPED_RULES) == (triple in _MAPPED_ROWS)
    mapped = [r for r in rows if r["rule"] in builder.MAPPED_RULES]
    assert {(r["field"], r["rule"], r["observed_source"]) for r in mapped} == set(_MAPPED_ROWS)
    assert len(mapped) == 21 + 21 + 1


def test_the_three_run_observations_are_rederived_from_the_package() -> None:
    packet = _committed_packet()
    section = packet["not_predicted"]
    ledger = section["request_ledger"]
    stages = ledger["stages"]
    assert [s["request_count"] for s in stages] == [3, 4, 5]
    assert ledger["request_total"] == 12
    assert [s["artifact_ids"] for s in stages] == [
        ["RESP-0001", "RESP-0002", "RESP-0003"],
        ["RESP-0004", "RESP-0005", "RESP-0006", "RESP-0007"],
        ["RESP-0008", "RESP-0009", "RESP-0010", "RESP-0011", "RESP-0012"],
    ]
    kinds = [a["url_kind"] for a in ledger["artifacts"]]
    assert kinds == [
        *("REPOSITORY", "COMMIT", "TREE"),
        *("COMMIT", "TREE", "BLOB", "BLOB"),
        *("REPOSITORY", "COMMIT", "TREE", "BLOB", "BLOB"),
    ]
    assert len({a["body_sha256"] for a in ledger["artifacts"]}) == 6
    ids = [e["evidence_record_id"] for e in section["evidence_records"]]
    assert ids == ["EV-0001", "EV-0002", "EV-1001", "EV-1002", "EV-1003"]
    assert section["evidence_record_count"] == 5
    ruled = {r["path"]: r for r in section["ruled_paths"]}
    assert ruled["README.md"]["listed_in_retained_tree"] is True
    assert ruled["README.md"]["evidence_record_ids"] == ["EV-0002"]
    assert ruled[".github/workflows/ci.yml"]["listed_in_retained_tree"] is True
    assert ruled[".github/workflows/ci.yml"]["evidence_record_ids"] == ["EV-0001", "EV-1002"]
    for absent in ("SECURITY.md", "CODEOWNERS"):
        assert ruled[absent]["listed_in_retained_tree"] is False
        assert ruled[absent]["evidence_record_ids"] == []
    tree = section["retained_tree"]
    assert tree["entry_count"] == 488
    assert tree["truncated"] is False
    assert tree["artifact_ids"] == ["RESP-0003", "RESP-0005", "RESP-0010"]
    assert len(packet["controls"]) == 21
    assert all(c["evidence_citation_ids"] == [] for c in packet["controls"])
    assert packet["per_state_counts"]["UNSUPPORTED"] == 21
    assert packet["control_count"] == 21


def _committed_blob_sha256(commit: str, path: str) -> str | None:
    blob = blob_at_commit(commit, path, repository_root=_ROOT)
    if blob is None:
        return None
    return sealed.sha256_hex(read_blob_bytes(blob, repository_root=_ROOT))


def test_the_packet_binds_the_package_prediction_consumption_and_replay_digests() -> None:
    subject = _committed_packet()["subject"]
    assert subject["package_sha256"] == sealed.SEALED_PACKAGE_SHA256
    prediction_bytes = (_ROOT / builder.PREDICTION_PATH).read_bytes()
    assert subject["prediction"]["sha256"] == sealed.sha256_hex(prediction_bytes)
    assert subject["prediction"]["sha256"] == _PREDICTION_SHA256
    consumption = subject["consumption_record"]
    assert consumption["commit"] == "a0117dfbeb998b9ab98c88c49b53ba5a0414d120"
    working_tree = sealed.sha256_hex((_ROOT / _CONSUMPTION_RELATIVE).read_bytes())
    assert consumption["sha256"] == working_tree
    assert consumption["sha256"] == _committed_blob_sha256(
        consumption["commit"], _CONSUMPTION_RELATIVE
    )
    replay_bytes = (_ROOT / builder.REPLAY_RECORD_PATH).read_bytes()
    replay = json.loads(replay_bytes.decode("utf-8"))
    assert subject["replay_record"]["sha256"] == sealed.sha256_hex(replay_bytes)
    assert subject["replay_record"]["output_sha256"] == replay["output_sha256"]
    consumption_record = _committed_file_json(_CONSUMPTION_RELATIVE)
    assert subject["started_at_utc"] == consumption_record["started_at_utc"]


def _float_leaf_count(document: object) -> int:
    if isinstance(document, float):
        return 1
    if isinstance(document, dict):
        return sum(_float_leaf_count(value) for value in document.values())
    if isinstance(document, list):
        return sum(_float_leaf_count(value) for value in document)
    return 0


def test_the_packet_carries_integers_only_at_the_pinned_pointers() -> None:
    packet = _committed_packet()
    pointers = builder.integer_leaf_pointers(packet)
    assert len(pointers) == 13
    assert set(pointers) == set(builder.PACKET_INTEGER_POINTERS)
    assert all(pointer in builder.PACKET_INTEGER_POINTERS for pointer in pointers)
    assert _float_leaf_count(packet) == 0
    planted = copy.deepcopy(packet)
    planted["subject"]["planted_integer"] = 7
    assert "/subject/planted_integer" in builder.integer_leaf_pointers(planted)
    assert builder.integer_leaf_pointers({"flag": True, "n": 3}) == ["/n"]


# ---------------------------------------------------------------------------------------------
# 32-05 Task 3: the body-byte sweep and the vocabulary sweep (D32-05, D32-08 part 2).
# ---------------------------------------------------------------------------------------------

_VOCABULARY_TERMS: Final[tuple[str, ...]] = (
    "compliant",
    "compliance",
    "score",
    "grade",
    "percent",
    "%",
    "pass rate",
    "certified",
)


def test_the_packet_carries_no_retained_body_bytes() -> None:
    if sealed.package_is_absent(sealed.SEALED_RUN_DIRECTORY):
        pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)
    view_text = _VIEW_PATH.read_bytes().decode("utf-8")
    result = builder.sealed_body_sweep_problems(
        sealed.SEALED_RUN_DIRECTORY, _committed_packet(), view_text
    )
    assert set(result) == {"body_text_count", "problems"}
    assert result["problems"] == []
    assert result["body_text_count"] >= 12


def test_the_body_sweep_fires_on_a_planted_slice() -> None:
    leaf = 'alpha line one\nbeta line two quoted "gamma" delta epsilon zeta eta theta'
    blob = "plain decoded blob content: kappa lambda mu nu xi omicron pi rho sigma tau"
    commit = builder.BODY_SWEEP_MASKS[0]
    repository = builder.BODY_SWEEP_MASKS[1]
    raw = json.dumps(
        {
            "note": leaf,
            "content": base64.b64encode(blob.encode("utf-8")).decode("ascii"),
            "encoding": "base64",
            "ref": commit + " " + repository,
        }
    ).encode("utf-8")
    raw_text = raw.decode("utf-8")
    bodies = builder.body_corpus(raw)

    def problems(text: str) -> list[str]:
        return builder.body_sweep_problems([("probe", text)], bodies)

    assert leaf[:40] not in raw_text
    assert blob[:40] not in raw_text
    assert problems("prefix " + raw_text[10:50] + " suffix") != []
    assert problems("prefix " + leaf[:40] + " suffix") != []
    assert problems("prefix " + blob[:40] + " suffix") != []
    assert problems("prefix " + blob[:31] + " suffix") == []
    assert commit in raw_text and repository in raw_text
    assert problems(commit) == []
    assert problems(repository) == []
    assert problems(commit + repository) == []
    assert all("sha256" in p and blob[:20] not in p for p in problems(blob[:40]))
    with pytest.raises(builder.LedgerShapeUnrecognisedError):
        builder.body_sweep_problems([("probe", blob)], [])


def test_no_packet_text_carries_the_pinned_vocabulary_beyond_the_counted_exceptions() -> None:
    packet = _committed_packet()
    view_text = _VIEW_PATH.read_bytes().decode("utf-8")
    expected = [
        (kind, locator, term)
        for kind, locator, term, count in builder.PINNED_VOCABULARY_EXCEPTIONS
        for _ in range(count)
    ]
    assert sorted(builder.vocabulary_hits(packet, view_text)) == sorted(expected)
    assert len(expected) == 8
    assert builder.vocabulary_problems(packet, view_text) == []


def _unexpected(problems: list[str]) -> list[str]:
    return [problem for problem in problems if problem.startswith("unexpected")]


def test_the_vocabulary_sweep_fires_on_a_planted_term() -> None:
    packet = _committed_packet()
    view_text = _VIEW_PATH.read_bytes().decode("utf-8")
    assert len(_VOCABULARY_TERMS) == 8
    for term in _VOCABULARY_TERMS:
        in_leaf = copy.deepcopy(packet)
        in_leaf["what_this_packet_is_not"].append("plain " + term + " text")
        assert _unexpected(builder.vocabulary_problems(in_leaf, view_text)) != [], term
        planted_view = view_text + "\nplain " + term + " text"
        assert _unexpected(builder.vocabulary_problems(packet, planted_view)) != [], term
    shouted = copy.deepcopy(packet)
    shouted["what_this_packet_is_not"].append("plain CERTIFIED text")
    assert _unexpected(builder.vocabulary_problems(shouted, view_text)) != []
    unused = (*builder.PINNED_VOCABULARY_EXCEPTIONS, ("json", "/nowhere", "score", 1))
    assert builder.vocabulary_problems(packet, view_text, unused) != []
