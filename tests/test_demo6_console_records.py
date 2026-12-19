"""Phase 88 console records (D88-07..D88-13; RCBND-03 pure half).

* D88-12: the console approval schema is closed, and the src hand check agrees with it under
  `Draft202012Validator`; the closed-key check is load-bearing in memory.
* D88-10: the approver is stored exactly as given; a blank approver is refused.
* D88-11: the authorization window is one hour, and the run service's own check refuses the end
  instant.
* D88-08: console ids have the minted shape.
* D88-09: the spent-id predicate refuses the v6.7 id, the v6.6 draft id, any id that is not
  console-minted (this covers the v4.1 authorization, which carries no id) and any ledgered id;
  each of its four checks is load-bearing in memory.
* D88-07: a stage error is `error <stage>: <ExcType>`, never a message, path or value.
* D88-13: both corpora are named and tracked.
"""

from __future__ import annotations

import copy
import json
import re
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Final

import pytest
from jsonschema import Draft202012Validator
from test_run_service_authorization import TARGET, TARGET_COMMIT

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo6_console_records as records
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_request as request_contract

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "console_approval.schema.json"
SCHEMA_BYTES: Final[bytes] = SCHEMA_PATH.read_bytes()
SCHEMA: Final[dict] = json.loads(SCHEMA_BYTES)
V66_DRAFT_PATH = REPO_ROOT / "docs" / "v66_run_package" / "RUN_AUTHORIZATION_DRAFT.json"

STAMP: Final[str] = "20261216T101500"
SUFFIX: Final[str] = "0A1B2C3D"
APPROVED_AT: Final[str] = "2026-12-16T10:15:00Z"
CREATED_AT: Final[str] = "2026-12-16T10:00:00Z"
REVIEW_ID: Final[str] = "REVIEW-20261216T101500-0A1B2C3D"
CONSOLE_ID: Final[str] = "RSA-CONSOLE-20261216T101500-0A1B2C3D"
LEDGERED_ID: Final[str] = "RSA-CONSOLE-20261215T090000-FFFF0000"
OTHER_ID: Final[str] = "RSA-PHASE41-TEST-01"
UNICODE_APPROVER: Final[str] = "  Z\u00ebta <b>&amp; \"q\" 'q'  "

VALID_APPROVAL: Final[dict] = {
    "record_kind": "CONSOLE_APPROVAL",
    "approver": "Ada Lovelace",
    "approved_at": APPROVED_AT,
    "review_id": REVIEW_ID,
    "authorization_id": CONSOLE_ID,
}

VALID_REVIEW: Final[dict] = {
    "record_kind": "CONSOLE_REVIEW",
    "review_id": REVIEW_ID,
    "authorization_id": CONSOLE_ID,
    "target_repository": TARGET,
    "commit_sha": TARGET_COMMIT,
    "corpus": "clean",
    "created_at": CREATED_AT,
}


def _without(record: dict, name: str) -> dict:
    return {key: value for key, value in record.items() if key != name}


def _never(*_arguments: object) -> bool:
    return False


AGREEMENT_CASES: Final[tuple[tuple[str, object, bool], ...]] = (
    ("valid", VALID_APPROVAL, True),
    ("valid_unicode_approver", {**VALID_APPROVAL, "approver": UNICODE_APPROVER}, True),
    ("extra_key", {**VALID_APPROVAL, "note": "x"}, False),
    ("missing_record_kind", _without(VALID_APPROVAL, "record_kind"), False),
    ("missing_approver", _without(VALID_APPROVAL, "approver"), False),
    ("missing_approved_at", _without(VALID_APPROVAL, "approved_at"), False),
    ("missing_review_id", _without(VALID_APPROVAL, "review_id"), False),
    ("missing_authorization_id", _without(VALID_APPROVAL, "authorization_id"), False),
    ("wrong_kind", {**VALID_APPROVAL, "record_kind": "CONSOLE_REVIEW"}, False),
    ("empty_approver", {**VALID_APPROVAL, "approver": ""}, False),
    ("blank_approver", {**VALID_APPROVAL, "approver": "   "}, False),
    ("approver_not_string", {**VALID_APPROVAL, "approver": 5}, False),
    ("instant_date_only", {**VALID_APPROVAL, "approved_at": "2026-12-16"}, False),
    (
        "instant_offset",
        {**VALID_APPROVAL, "approved_at": "2026-12-16T10:15:00+00:00"},
        False,
    ),
    ("instant_not_string", {**VALID_APPROVAL, "approved_at": 20}, False),
    (
        "review_id_lowercase",
        {**VALID_APPROVAL, "review_id": "REVIEW-20261216T101500-0a1b2c3d"},
        False,
    ),
    (
        "authorization_id_lowercase",
        {**VALID_APPROVAL, "authorization_id": "RSA-CONSOLE-20261216T101500-0a1b2c3d"},
        False,
    ),
    (
        "authorization_id_newline",
        {**VALID_APPROVAL, "authorization_id": CONSOLE_ID + "\n"},
        False,
    ),
    ("not_an_object", [VALID_APPROVAL], False),
)


def _review(corpus: str = "clean") -> dict:
    return records.build_review(
        review_id=REVIEW_ID,
        authorization_id=CONSOLE_ID,
        target_repository=TARGET,
        commit_sha=TARGET_COMMIT,
        corpus=corpus,
        created_at=CREATED_AT,
    )


def _approval(approved_at: str, approver: str = "Ada Lovelace") -> dict:
    return records.build_approval(
        approver=approver,
        approved_at=approved_at,
        review_id=REVIEW_ID,
        authorization_id=CONSOLE_ID,
    )


def test_the_approval_schema_is_closed_and_well_formed() -> None:
    Draft202012Validator.check_schema(SCHEMA)
    assert SCHEMA["additionalProperties"] is False
    assert sorted(SCHEMA["required"]) == sorted(SCHEMA["properties"])
    assert set(SCHEMA["properties"]) == records.APPROVAL_FIELDS
    assert SCHEMA["properties"]["record_kind"]["const"] == records.CONSOLE_APPROVAL_KIND
    SCHEMA_BYTES.decode("ascii")
    assert b"\r" not in SCHEMA_BYTES
    assert SCHEMA_BYTES.endswith(b"\n")
    assert SCHEMA["$id"].endswith("/schemas/console_approval.schema.json")


@pytest.mark.parametrize(
    ("record", "expected_valid"),
    [(case[1], case[2]) for case in AGREEMENT_CASES],
    ids=[case[0] for case in AGREEMENT_CASES],
)
def test_the_approval_schema_and_hand_check_agree(record: object, expected_valid: bool) -> None:
    """D88-12: the schema and the src hand check agree; no calendar-invalid instant is fed,
    since the hand check is stricter there by design, as in the authorization schema."""
    record = copy.deepcopy(record)
    assert Draft202012Validator(SCHEMA).is_valid(record) is expected_valid
    assert (records.approval_problem(record) is None) is expected_valid


def test_an_approval_with_a_control_or_format_approver_is_a_problem() -> None:
    """CR90-IN-05 (D91-11): the stored-approval hand check refuses a Cc or Cf approver, as the
    approver typing check does; it is kept out of AGREEMENT_CASES, because the schema's \\S
    pattern cannot express Cc/Cf."""
    for approver in ("Ada" + chr(0x200B) + "Lovelace", chr(0x202E) + "A", "Ada" + chr(0x01)):
        assert records.approval_problem({**VALID_APPROVAL, "approver": approver}) is not None, (
            repr(approver)
        )


def test_an_approval_with_a_lone_surrogate_approver_is_a_problem() -> None:
    """CR91-WR-01 (D92-01): a lone surrogate (category Cs) in the approver is refused by both the
    typing check and the stored-approval hand check; it is kept out of AGREEMENT_CASES, because
    the schema's \\S pattern cannot express Cs, as for Cc/Cf."""
    approver = "Ada" + chr(0xD800)
    assert records.approver_problem(approver) == records.CONSOLE_APPROVER_INVALID
    assert records.approval_problem({**VALID_APPROVAL, "approver": approver}) is not None


def test_the_approval_closed_key_check_is_load_bearing(monkeypatch, capsys) -> None:
    extra = {**VALID_APPROVAL, "note": "x"}
    assert records.approval_problem(extra) is not None
    monkeypatch.setattr(records, "_approval_keys_problem", _never)
    with pytest.raises(AssertionError):
        assert records.approval_problem(extra) is not None
    with capsys.disabled():
        print("RED approval_closed_keys AssertionError")
    monkeypatch.undo()
    assert records.approval_problem(extra) is not None


def test_the_approval_keeps_the_approver_as_given() -> None:
    """D88-10: no strip, no escaping."""
    approval = _approval(APPROVED_AT, approver=UNICODE_APPROVER)
    assert approval == {
        "record_kind": "CONSOLE_APPROVAL",
        "approver": UNICODE_APPROVER,
        "approved_at": APPROVED_AT,
        "review_id": REVIEW_ID,
        "authorization_id": CONSOLE_ID,
    }
    assert records.approval_problem(approval) is None
    assert json.loads(records.record_bytes(approval)) == approval


def test_the_authorization_window_is_one_hour() -> None:
    """D88-11: the window is built here; the run service's own check refuses a late start."""
    review = _review()
    approval = _approval(APPROVED_AT)
    assert set(review) == records.REVIEW_FIELDS
    assert set(approval) == records.APPROVAL_FIELDS
    authorization = records.build_authorization(review, approval)
    assert set(authorization) == request_contract.AUTHORIZATION_FIELDS
    assert authorization["record_kind"] == request_contract.AUTHORIZATION_RECORD_KIND
    assert authorization["authorization_id"] == CONSOLE_ID
    assert authorization["window_start_utc"] == "2026-12-16T10:15:00Z"
    assert authorization["window_end_utc"] == "2026-12-16T11:15:00Z"
    assert authorization["scope"] == {
        "target_repository": TARGET,
        "commit_sha": TARGET_COMMIT,
        "profile_digest": request_contract.APPROVED_PROFILE_DIGEST,
    }
    late = records.build_authorization(review, _approval("2026-12-31T23:30:00Z"))
    assert set(late) == request_contract.AUTHORIZATION_FIELDS
    assert late["window_start_utc"] == "2026-12-31T23:30:00Z"
    assert late["window_end_utc"] == "2027-01-01T00:30:00Z"
    request = records.build_request(review)
    assert set(request) == request_contract.REQUEST_FIELDS
    start = authorization["window_start_utc"]
    end = authorization["window_end_utc"]
    assert request_contract.evaluate_request(request, authorization, frozenset(), start) is None
    assert (
        request_contract.evaluate_request(request, authorization, frozenset(), end)
        == request_contract.SVC_AUTHORIZATION_EXPIRED
    )


def test_the_console_ids_have_the_minted_shape() -> None:
    """D88-08."""
    moment = datetime(2026, 12, 16, 10, 15, 0, tzinfo=UTC)
    assert records.stamp_text(moment) == STAMP
    assert records.instant_text(moment) == "2026-12-16T10:15:00Z"
    minted = records.console_authorization_id(STAMP, SUFFIX)
    assert minted == CONSOLE_ID
    assert len(minted) == 36
    assert re.fullmatch(request_contract.AUTHORIZATION_ID_PATTERN, minted) is not None
    assert re.fullmatch(records.CONSOLE_ID_PATTERN, minted) is not None
    assert records.review_id_for(STAMP, SUFFIX) == REVIEW_ID
    with pytest.raises(ValueError):
        records.console_authorization_id(STAMP, "0a1b2c3d")
    with pytest.raises(ValueError):
        records.console_authorization_id(STAMP, "0A1B2C3")
    with pytest.raises(ValueError):
        records.console_authorization_id("20261216101500", SUFFIX)
    with pytest.raises(ValueError):
        records.review_id_for(STAMP, "0a1b2c3d")
    with pytest.raises(ValueError):
        records.review_id_for("20261216101500", SUFFIX)
    naive = moment.replace(tzinfo=None)
    with pytest.raises(ValueError):
        records.stamp_text(naive)
    with pytest.raises(ValueError):
        records.instant_text(naive)
    assert records.instant_text(moment + timedelta(hours=1)) == "2026-12-16T11:15:00Z"


def test_the_spent_id_predicate_refuses_each_spent_id() -> None:
    """D88-09. The v4.1 authorization carries no id, so the structural rule (a start needs a
    console-minted id) is what refuses it (Section Disclosure of plan 88-01; agent pick, Q8)."""
    ledger = frozenset({LEDGERED_ID})
    v67_id = entry.V67_RUN_AUTHORIZATION_ID

    def problem(value: object) -> str | None:
        return records.spent_id_problem(value, v67_id=v67_id, ledger=ledger)

    assert problem(v67_id) == records.SPENT_V67_DETAIL
    assert problem(records.V66_DRAFT_AUTHORIZATION_ID) == records.SPENT_V66_DRAFT_DETAIL
    for value in (OTHER_ID, None, 5, "RSA-CONSOLE-20261216T101500-0a1b2c3d"):
        assert problem(value) == records.NOT_CONSOLE_MINTED_DETAIL
    assert problem(LEDGERED_ID) == records.LEDGERED_DETAIL
    assert problem(CONSOLE_ID) is None


def test_each_spent_id_check_is_load_bearing(monkeypatch, capsys) -> None:
    ledger = frozenset({LEDGERED_ID})
    v67_id = entry.V67_RUN_AUTHORIZATION_ID

    def problem(value: object) -> str | None:
        return records.spent_id_problem(value, v67_id=v67_id, ledger=ledger)

    assert problem(v67_id) == records.SPENT_V67_DETAIL
    monkeypatch.setattr(records, "_is_v67_id", _never)
    with pytest.raises(AssertionError):
        assert problem(v67_id) == records.SPENT_V67_DETAIL
    with capsys.disabled():
        print("RED spent_is_v67_id AssertionError")
    monkeypatch.undo()
    assert problem(v67_id) == records.SPENT_V67_DETAIL

    v66_id = records.V66_DRAFT_AUTHORIZATION_ID
    assert problem(v66_id) == records.SPENT_V66_DRAFT_DETAIL
    monkeypatch.setattr(records, "_is_v66_draft_id", _never)
    with pytest.raises(AssertionError):
        assert problem(v66_id) == records.SPENT_V66_DRAFT_DETAIL
    with capsys.disabled():
        print("RED spent_is_v66_draft_id AssertionError")
    monkeypatch.undo()
    assert problem(v66_id) == records.SPENT_V66_DRAFT_DETAIL

    assert problem(OTHER_ID) == records.NOT_CONSOLE_MINTED_DETAIL
    monkeypatch.setattr(records, "_is_not_console_minted", _never)
    with pytest.raises(AssertionError):
        assert problem(OTHER_ID) == records.NOT_CONSOLE_MINTED_DETAIL
    with capsys.disabled():
        print("RED spent_is_not_console_minted AssertionError")
    monkeypatch.undo()
    assert problem(OTHER_ID) == records.NOT_CONSOLE_MINTED_DETAIL

    assert problem(LEDGERED_ID) == records.LEDGERED_DETAIL
    monkeypatch.setattr(records, "_is_ledgered", _never)
    with pytest.raises(AssertionError):
        assert problem(LEDGERED_ID) == records.LEDGERED_DETAIL
    with capsys.disabled():
        print("RED spent_is_ledgered AssertionError")
    monkeypatch.undo()
    assert problem(LEDGERED_ID) == records.LEDGERED_DETAIL


def test_the_v66_draft_id_matches_its_home() -> None:
    draft = json.loads(V66_DRAFT_PATH.read_text(encoding="utf-8"))
    assert draft["authorization_id"] == records.V66_DRAFT_AUTHORIZATION_ID


def test_the_stage_error_is_the_c7_form() -> None:
    """D88-07: the exception's type name only, never its message, path or value."""
    for stage in records.STAGES:
        text = records.stage_error(stage, OSError("C:\\leak\\secret-value 42"))
        assert text == "error " + stage + ": OSError"
        for leaked in ("leak", "secret", "42", "\\"):
            assert leaked not in text
    assert records.stage_error("review", KeyError("k")).endswith(": KeyError")


def test_the_corpus_names_are_the_two_tracked_corpora() -> None:
    """D88-13."""
    assert records.CORPUS_NAMES == ("clean", "mismatch")
    for name in records.CORPUS_NAMES:
        assert (REPO_ROOT / "tests" / "demo3_run_fixtures" / name / "manifest.json").is_file()


def test_the_built_request_passes_the_request_check() -> None:
    review = _review()
    assert set(review) == records.REVIEW_FIELDS
    request = records.build_request(review)
    assert set(request) == request_contract.REQUEST_FIELDS
    assert request_contract.check_request(request) is None
    assert request_contract.check_profile_and_control_set(request) is None
    assert request["run_authorization_id"] == review["authorization_id"]
    assert request["profile_digest"] == request_contract.APPROVED_PROFILE_DIGEST
    assert request["control_ids"] == list(request_contract.APPROVED_CONTROL_IDS)


def test_the_review_check_refuses_each_defect() -> None:
    valid = _review()
    assert set(valid) == records.REVIEW_FIELDS
    assert valid == VALID_REVIEW
    assert records.review_problem(valid) is None
    defects = (
        [valid],
        {**valid, "note": "x"},
        _without(valid, "corpus"),
        {**valid, "record_kind": "CONSOLE_APPROVAL"},
        {**valid, "review_id": "REVIEW-20261216T101500-0a1b2c3d"},
        {**valid, "authorization_id": "RSA-CONSOLE-20261216T101500-0a1b2c3d"},
        {**valid, "corpus": "Clean"},
        {**valid, "corpus": "../clean"},
        {**valid, "created_at": "2026-12-16"},
        {**valid, "target_repository": TARGET + ".git"},
        {**valid, "commit_sha": TARGET_COMMIT[:39]},
    )
    for defect in defects:
        assert records.review_problem(defect) is not None
    # Section Disclosure: the console rule is the spent predicate's, not the review check's.
    spent = {**valid, "authorization_id": entry.V67_RUN_AUTHORIZATION_ID}
    assert records.review_problem(spent) is None


def test_the_record_bytes_are_sorted_ascii_json() -> None:
    assert records.record_bytes({"b": 1, "a": "\u00eb"}) == b'{\n  "a": "\\u00eb",\n  "b": 1\n}\n'
    assert records.MARKER_BYTES.endswith(b"\n")
    assert json.loads(records.MARKER_BYTES.decode("ascii")) == {
        "marker_version": 1,
        "record_kind": "CONSOLE_WORKSPACE",
    }


def test_the_result_codes_are_distinct_and_named() -> None:
    codes = records.RESULT_CODES
    assert len(codes) == 29
    assert len(set(codes)) == 29
    for code in codes:
        assert code.startswith("CONSOLE_")
        assert code not in contracts.CONTROL_OUTCOMES
    assert records.CONSOLE_STAGE_ERROR in codes
    assert records.CONSOLE_RUN_ANSWERED in codes
    assert records.CONSOLE_WORKSPACE_NAME_INVALID in codes
    assert records.CONSOLE_APPROVER_INVALID in codes
    assert records.CONSOLE_RUN_UNKNOWN in codes
    assert records.CONSOLE_RUN_NOT_SEALED in codes
    assert records.CONSOLE_CONTROL_UNKNOWN in codes
    assert records.CONSOLE_REPORT_MISMATCH in codes
    assert records.CONSOLE_RUN_NOT_FIXTURE in codes


def test_approver_problem_refuses_cc_and_cf_only() -> None:
    """D90-03 (CR89G-IN-02, R90-P1): a Cc or Cf character in the approver is refused."""
    for approver in (
        "Ada\u200bLovelace",
        "\u202eA",
        "Ada\u2066x",
        "\ufeffAda",
        "Ada\x01",
        "\x01",
        "Ada\tLovelace",
    ):
        assert records.approver_problem(approver) == records.CONSOLE_APPROVER_INVALID, approver
    for approver in ("Ada Lovelace", "Jos\u00e9", "Zo\u00eb", "Ada\u00a0Lovelace", "\u674e"):
        assert records.approver_problem(approver) is None, approver
    for approver in ("", "   ", None, 7):
        assert records.approver_problem(approver) == records.CONSOLE_APPROVER_MISSING, approver
