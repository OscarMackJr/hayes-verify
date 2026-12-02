"""TERM-01..TERM-04: the run service's terminal record, its closed schema and the R43-05 check.

What this proves.
* D43-09 / D43-14: `schemas/run_service_terminal_record.schema.json` is closed and canonical,
  every string is constrained, it has 67 object nodes, and its closedness helpers reach the 21
  `prefixItems` row nodes; a list-typed object node, which those helpers cannot see, is absent by
  this file's own walker. The AA4 sealed-run-record schema rejects every terminal record.
* TERM-02 / SC2 / D43-07 / D43-08: a record has exactly 21 rows built from the manifest's
  `control_ids` in profile order; 20-row, 22-row and reordered records are rejected by the schema
  and by `terminal_record_problems`; EVALUATED and NOT_EVALUATED are outside the outcomes.
* TERM-03 / D43-11 / D43-12: BLOCKED and FAILED differ by `terminal_state`, each carries a reason
  code and a stopped-at stage, the code-to-state table is complete and shaped, and the builder
  refuses what it must not seal.
* TERM-04 / SC4 / D43-14: a planted score field is rejected and the schema has no name of the
  reserved shape.
* The builder's validator and the schema agree on 46 labelled mutations, apart from a declared
  four-item hand-stricter set.
* R43-13: the two known limitations are the ruled texts. R43-02 (ii): the pure row builder over a
  stand-in artifact copies EVIDENCE_MISSING and EVIDENCE_INSUFFICIENT untouched, and the SEALED
  builder refuses the stand-in kind. R43-05: `seal_problems` reports each planted defect of a
  sealed run with its own code.

What this does not prove. It starts no run and writes no store; the run entry and replay are
plans 43-04 and 43-05. The SEALED digest is pinned for one injected Hayes commit and instant.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_terminal.py
"""

from __future__ import annotations

import collections
import copy
import hashlib
import json
import re
from collections.abc import Callable
from pathlib import Path
from typing import Final

import demo3_applicability_seam as seam
import demo3_fixture_run_corpus as corpus
import pytest
from demo3_schema_checks import (
    canonical_text,
    discovery_id_problems,
    name_shape_problems,
    open_object_problems,
    schema_object_nodes,
    unconstrained_string_pointers,
)
from jsonschema import Draft202012Validator
from test_run_service_authorization import NOW, VALID_AUTHORIZATION, VALID_REQUEST

from hayes_verify import demo3_fixture_run
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_store as store
from hayes_verify import run_service_terminal as terminal
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES, is_success_shaped

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "run_service_terminal_record.schema.json"
SCHEMA_TEXT: Final[str] = SCHEMA_PATH.read_text(encoding="utf-8")
SCHEMA: Final[dict] = json.loads(SCHEMA_TEXT)
VALIDATOR = Draft202012Validator(SCHEMA)
MANIFEST_SCHEMA: Final[dict] = json.loads(
    (REPO_ROOT / "schemas" / "run_service_manifest.schema.json").read_text(encoding="utf-8")
)
AA4_SCHEMA: Final[dict] = json.loads(
    (REPO_ROOT / "schemas" / "aa4_sealed_run_record.schema.json").read_text(encoding="utf-8")
)
PACKAGE_BYTES: Final[bytes] = (
    REPO_ROOT / "docs" / "demo3" / "FIXTURE_RUN_PACKAGE.json"
).read_bytes()

HAYES_COMMIT: Final[str] = hashlib.sha1(b"phase 43 stand-in hayes commit").hexdigest()
OTHER_HAYES_COMMIT: Final[str] = hashlib.sha1(b"phase 43 other stand-in hayes commit").hexdigest()
CLEAN_CORPUS_SHA256: Final[str] = "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31"
PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
SEALED_RECORD_SHA256: Final[str] = (
    "fa05c129034e865cdaa5e38a9cbb06baf73c1a8cf9613edfbc94dc873bbc0798"
)
SEALED_RECORD_LENGTH: Final[int] = 10137
CALENDAR_INVALID: Final[str] = "2026-02-30T00:00:00Z"
OTHER_INSTANT: Final[str] = "2026-10-17T12:05:00Z"
ASSEMBLY_CAUSE: Final[str] = demo3_fixture_run.RESULT_COUNT_UNEXPECTED
PUBLISH_CAUSE: Final[str] = store.STORE_WRITE_FAILED
LEDGER_SENTENCE: Final[str] = (
    "This run's authorization is recorded as consumed only by this run's CONSUMED event; no "
    "consumed-authorization ledger exists before Phase 44, so a different request naming the "
    "same authorization is not refused as already consumed."
)


def _manifest(hayes_code_commit: str = HAYES_COMMIT) -> dict:
    return chain.manifest_for(
        VALID_REQUEST,
        VALID_AUTHORIZATION,
        hayes_code_commit=hayes_code_commit,
        fixture_corpus_sha256=CLEAN_CORPUS_SHA256,
    )


MANIFEST: Final[dict] = _manifest()
MANIFEST_BYTES: Final[bytes] = chain.record_bytes(MANIFEST)
MANIFEST_SHA256: Final[str] = chain.sha256_hex(MANIFEST_BYTES)
CONTROL_IDS: Final[list[str]] = list(MANIFEST["control_ids"])


def _record(**changes: object) -> dict:
    arguments: dict = {
        "manifest": copy.deepcopy(MANIFEST),
        "manifest_sha256": MANIFEST_SHA256,
        "terminal_state": lifecycle.SEALED,
        "stopped_at": None,
        "reason_code": None,
        "cause_code": None,
        "package": json.loads(PACKAGE_BYTES),
        "sealed_at_utc": NOW,
    }
    arguments.update(changes)
    return terminal.terminal_record_for(**arguments)


def _sealed() -> dict:
    return _record()


def _blocked(stopped_at: str = lifecycle.AUTHORIZED) -> dict:
    return _record(
        terminal_state=lifecycle.BLOCKED,
        stopped_at=stopped_at,
        reason_code=terminal.SVC_FIXTURE_CORPUS_MISMATCH,
        package=None,
    )


def _failed_assembly() -> dict:
    return _record(
        terminal_state=lifecycle.FAILED,
        stopped_at=lifecycle.EVALUATING,
        reason_code=terminal.SVC_FIXTURE_ASSEMBLY_REFUSED,
        cause_code=ASSEMBLY_CAUSE,
        package=None,
    )


def _accepted(record: object) -> tuple[bool, bool]:
    """(the schema accepts, the hand validator accepts)."""
    return VALIDATOR.is_valid(record), terminal.terminal_record_problems(record, MANIFEST) == ()


def _list_typed_object_pointers(node: object, pointer: str = "") -> list[str]:
    """Pointers of every schema node whose `type` is a list containing "object"."""
    found: list[str] = []
    if type(node) is dict:
        kind = node.get("type")
        if type(kind) is list and "object" in kind:
            found.append(pointer)
        for key, value in node.items():
            found.extend(_list_typed_object_pointers(value, pointer + "/" + key))
    elif type(node) is list:
        for index, value in enumerate(node):
            found.extend(_list_typed_object_pointers(value, pointer + "/" + str(index)))
    return found


def _rows_of(record: dict) -> list[dict]:
    return record["control_accounting"]


def _changed(record: dict, change: Callable[[dict], None]) -> dict:
    mutated = copy.deepcopy(record)
    change(mutated)
    return mutated


def test_the_terminal_schema_is_closed_and_every_string_is_constrained() -> None:
    assert open_object_problems(SCHEMA) == []
    assert unconstrained_string_pointers(SCHEMA) == []
    assert name_shape_problems(SCHEMA) == []
    assert discovery_id_problems(SCHEMA) == []
    assert SCHEMA_TEXT == canonical_text(SCHEMA)
    assert SCHEMA["$id"] == (
        "https://hayes-verify.local/schemas/run_service_terminal_record.schema.json"
    )
    assert "result" not in SCHEMA["$id"]
    assert "evidence" not in SCHEMA["$id"]
    assert SCHEMA["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    Draft202012Validator.check_schema(SCHEMA)
    assert len(schema_object_nodes(SCHEMA)) == 67
    assert _list_typed_object_pointers(SCHEMA) == []


def test_the_closedness_helpers_see_every_row_node() -> None:
    def last_row(schema: dict) -> dict:
        return schema["oneOf"][0]["properties"]["control_accounting"]["prefixItems"][20]

    opened = copy.deepcopy(SCHEMA)
    del last_row(opened)["additionalProperties"]
    assert open_object_problems(opened) != []
    unpatterned = copy.deepcopy(SCHEMA)
    del last_row(unpatterned)["properties"]["outcome"]["pattern"]
    pointers = unconstrained_string_pointers(unpatterned)
    assert pointers != []
    assert all("/prefixItems/20/" in pointer for pointer in pointers), pointers
    blind = copy.deepcopy(SCHEMA)
    rows = blind["oneOf"][0]["properties"]["control_accounting"]["prefixItems"]
    rows.append({"properties": {"x": {"const": "y", "type": "string"}}, "type": ["object", "null"]})
    assert open_object_problems(blind) == []
    assert _list_typed_object_pointers(blind) == [
        "/oneOf/0/properties/control_accounting/prefixItems/21"
    ]


def test_the_rows_follow_the_profile_and_number_exactly_21() -> None:
    record = _sealed()
    rows = _rows_of(record)
    assert [row["control_id"] for row in rows] == CONTROL_IDS
    assert len(rows) == 21
    data = chain.record_bytes(record)
    assert len(data) == SEALED_RECORD_LENGTH
    assert chain.sha256_hex(data) == SEALED_RECORD_SHA256
    profile_order = MANIFEST_SCHEMA["properties"]["control_ids"]["const"]
    assert profile_order == CONTROL_IDS
    for branch in SCHEMA["oneOf"]:
        nodes = branch["properties"]["control_accounting"]["prefixItems"]
        assert [node["properties"]["control_id"]["const"] for node in nodes] == profile_order
    extra_condition = dict(rows[-1]["unresolved_condition"], control_id="EMS-CTRL-999")
    extra_row = dict(rows[-1], control_id="EMS-CTRL-999", unresolved_condition=extra_condition)
    planted = {
        "20_rows": _changed(record, lambda r: r["control_accounting"].pop()),
        "22_rows": _changed(record, lambda r: r["control_accounting"].append(extra_row)),
        "swapped": _changed(
            record, lambda r: r["control_accounting"].insert(0, r["control_accounting"].pop(1))
        ),
    }
    for label, mutated in planted.items():
        assert VALIDATOR.is_valid(mutated) is False, label
        problems = terminal.terminal_record_problems(mutated, MANIFEST)
        assert problems == ("TERMINAL_ROWS_MISMATCH",), (label, problems)
    package = json.loads(PACKAGE_BYTES)
    short = copy.deepcopy(package)
    short["controls"].pop()
    with pytest.raises(ValueError):
        terminal.control_accounting_for(short, CONTROL_IDS)
    swapped = copy.deepcopy(package)
    swapped["controls"].insert(0, swapped["controls"].pop(1))
    with pytest.raises(ValueError):
        terminal.control_accounting_for(swapped, CONTROL_IDS)


def test_the_accounting_states_are_outside_the_outcomes() -> None:
    assert terminal.EVALUATED not in CONTROL_OUTCOMES
    assert terminal.NOT_EVALUATED not in CONTROL_OUTCOMES
    assert terminal.ACCOUNTING_STATES == ("EVALUATED", "NOT_EVALUATED")


def test_blocked_and_failed_differ_by_a_field_and_carry_reason_and_stopped_at() -> None:
    causes = {
        terminal.SVC_FIXTURE_ASSEMBLY_REFUSED: ASSEMBLY_CAUSE,
        terminal.SVC_PACKAGE_PUBLISH_REFUSED: PUBLISH_CAUSE,
        terminal.SVC_RESUME_INPUT_CHANGED: "HAYES_CODE_COMMIT",
        terminal.SVC_RESUME_AUTHORIZATION_REFUSED: "SVC_AUTHORIZATION_EXPIRED",
    }
    built: dict[str, dict] = {}
    for code in terminal.STOP_CODES:
        state = terminal.STATE_OF_CODE[code]
        stopped_at = lifecycle.AUTHORIZED if state == lifecycle.BLOCKED else lifecycle.EVALUATING
        record = _record(
            terminal_state=state,
            stopped_at=stopped_at,
            reason_code=code,
            cause_code=causes.get(code),
            package=None,
        )
        assert _accepted(record) == (True, True), code
        assert record["reason_code"] == code
        assert record["stopped_at"] == stopped_at
        for row in _rows_of(record):
            assert row["accounting_state"] == "NOT_EVALUATED"
            assert row["reason_code"] == code
            assert row["outcome"] is None
            assert row["unresolved_condition"] is None
        built[code] = record
    blocked = built[terminal.SVC_FIXTURE_CORPUS_MISMATCH]
    failed = built[terminal.SVC_FIXTURE_ASSEMBLY_REFUSED]
    assert blocked["terminal_state"] == "BLOCKED"
    assert failed["terminal_state"] == "FAILED"
    late_block = dict(blocked, stopped_at=lifecycle.CONSUMED)
    early_failure = dict(failed, stopped_at=lifecycle.AUTHORIZED)
    for planted in (late_block, early_failure):
        assert VALIDATOR.is_valid(planted) is False
        problems = terminal.terminal_record_problems(planted, MANIFEST)
        assert problems == ("TERMINAL_STATE_PAIRING_MISMATCH",), problems


def _set(path: tuple, value: object) -> Callable[[dict], None]:
    def change(record: dict) -> None:
        target = record
        for step in path[:-1]:
            target = target[step]
        target[path[-1]] = value

    return change


def _remove(key: str) -> Callable[[dict], None]:
    def change(record: dict) -> None:
        del record[key]

    return change


def _with_rows(change_rows: Callable[[list], None]) -> Callable[[dict], None]:
    def change(record: dict) -> None:
        change_rows(record["control_accounting"])

    return change


def _all_rows_reason(code: str) -> Callable[[dict], None]:
    def change(record: dict) -> None:
        record["reason_code"] = code
        for row in record["control_accounting"]:
            row["reason_code"] = code

    return change


def _sealed_mutations(sealed: dict) -> list[tuple[str, dict]]:
    condition = ("control_accounting", 0, "unresolved_condition")
    code = sealed["control_accounting"][0]["unresolved_condition"]["condition_code"]
    extra_row = dict(sealed["control_accounting"][-1], control_id="EMS-CTRL-999")
    changes: list[tuple[str, Callable[[dict], None]]] = [
        (f"missing:{key}", _remove(key)) for key in sorted(terminal.TERMINAL_FIELDS)
    ]
    changes += [
        ("root:score", _set(("score",), 0)),
        ("row:percent", _set(("control_accounting", 0, "percent"), 0)),
        ("rows:20", _with_rows(lambda rows: rows.pop())),
        ("rows:22", _with_rows(lambda rows: rows.append(extra_row))),
        ("rows:swapped", _with_rows(lambda rows: rows.insert(0, rows.pop(1)))),
        ("record_kind:wrong", _set(("record_kind",), chain.EVENT_RECORD_KIND)),
        ("stopped_at:evaluating", _set(("stopped_at",), lifecycle.EVALUATING)),
        ("reason_code:set", _set(("reason_code",), terminal.SVC_FIXTURE_CORPUS_MISMATCH)),
        ("package_sha256:null", _set(("package_sha256",), None)),
        ("package_sha256:uppercase", _set(("package_sha256",), PACKAGE_SHA256.upper())),
        (
            "row_accounting_state:not_evaluated",
            _set(("control_accounting", 0, "accounting_state"), "NOT_EVALUATED"),
        ),
        ("row_outcome:mixed_case", _set(("control_accounting", 0, "outcome"), "Unsupported")),
        ("row_condition:extra_key", _set((*condition, "extra"), "x")),
        ("row_condition:trailing_newline", _set((*condition, "condition_code"), code + "\n")),
        ("known_limitations:one", _set(("known_limitations",), [terminal.FIXTURE_LIMITATION])),
        (
            "known_limitations:altered",
            _set(("known_limitations", 1), terminal.LEDGER_LIMITATION + " "),
        ),
        ("sealed_at_utc:offset_form", _set(("sealed_at_utc",), "2026-10-17T12:00:00+00:00")),
        ("sealed_at_utc:calendar_invalid", _set(("sealed_at_utc",), CALENDAR_INVALID)),
        ("run_id:63_hex", _set(("run_id",), sealed["run_id"][:-1])),
        ("schema_version:2", _set(("schema_version",), "2")),
    ]
    # CR43-10, D49-07: the first conditioned row's condition names another profile control.
    rows = sealed["control_accounting"]
    conditioned = next(i for i, row in enumerate(rows) if row["unresolved_condition"] is not None)
    own = rows[conditioned]["control_id"]
    other = next(control for control in CONTROL_IDS if control != own)
    other_condition = ("control_accounting", conditioned, "unresolved_condition", "control_id")
    changes.append(("row_condition:control_id_differs", _set(other_condition, other)))
    return [("sealed/" + label, _changed(sealed, change)) for label, change in changes]


def _blocked_mutations(blocked: dict) -> list[tuple[str, dict]]:
    changes: list[tuple[str, Callable[[dict], None]]] = [
        ("stopped_at:consumed", _set(("stopped_at",), lifecycle.CONSUMED)),
        ("stopped_at:null", _set(("stopped_at",), None)),
        ("reason_code:failed_code", _set(("reason_code",), terminal.SVC_FIXTURE_ASSEMBLY_REFUSED)),
        ("cause_code:set", _set(("cause_code",), ASSEMBLY_CAUSE)),
        ("package_sha256:set", _set(("package_sha256",), PACKAGE_SHA256)),
        (
            "row_accounting_state:evaluated",
            _set(("control_accounting", 0, "accounting_state"), "EVALUATED"),
        ),
        (
            "row_reason_code:differs",
            _set(("control_accounting", 0, "reason_code"), terminal.SVC_APPLICABILITY_NOT_BOUND),
        ),
        ("row_outcome:set", _set(("control_accounting", 0, "outcome"), "FAIL")),
    ]
    return [("blocked/" + label, _changed(blocked, change)) for label, change in changes]


def _failed_mutations(failed: dict) -> list[tuple[str, dict]]:
    changes: list[tuple[str, Callable[[dict], None]]] = [
        ("stopped_at:authorized", _set(("stopped_at",), lifecycle.AUTHORIZED)),
        ("reason_code:blocked_code", _set(("reason_code",), terminal.SVC_FIXTURE_CORPUS_MISMATCH)),
        ("cause_code:assembly_without_cause", _set(("cause_code",), None)),
        ("cause_code:raised_with_cause", _all_rows_reason(terminal.SVC_RUN_RAISED_UNEXPECTEDLY)),
        ("cause_code:lowercase", _set(("cause_code",), ASSEMBLY_CAUSE.lower())),
    ]
    return [("failed/" + label, _changed(failed, change)) for label, change in changes]


HAND_STRICTER: Final[frozenset[str]] = frozenset(
    {
        "sealed_at_utc:calendar_invalid",
        "row_reason_code:differs",
        "cause_code:assembly_without_cause",
        "cause_code:raised_with_cause",
        "cause_code:set",
        "row_condition:control_id_differs",
    }
)


def test_the_builder_agrees_with_the_schema() -> None:
    sealed, blocked, failed = _sealed(), _blocked(), _failed_assembly()
    for base in (sealed, blocked, failed):
        assert _accepted(base) == (True, True)
    mutations = _sealed_mutations(sealed) + _blocked_mutations(blocked) + _failed_mutations(failed)
    assert len(mutations) == 48
    assert len({label for label, _record in mutations}) == 48
    observed = {label: _accepted(mutated) for label, mutated in mutations}
    expected = {
        label: (True, False) if label.split("/", 1)[1] in HAND_STRICTER else (False, False)
        for label, _record in mutations
    }
    assert observed == expected
    stricter = {label.split("/", 1)[1] for label, pair in observed.items() if pair[0]}
    assert stricter == HAND_STRICTER


def test_a_planted_score_field_is_rejected() -> None:
    assert name_shape_problems(SCHEMA) == []
    record = _sealed()
    scored = dict(record, score=97)
    row_scored = copy.deepcopy(record)
    row_scored["control_accounting"][0]["compliance_percent"] = 100
    for planted in (scored, row_scored):
        assert VALIDATOR.is_valid(planted) is False
        assert terminal.terminal_record_problems(planted, MANIFEST) == ("TERMINAL_FIELDS_MISMATCH",)
    planted_schema = copy.deepcopy(SCHEMA)
    planted_schema["oneOf"][0]["properties"]["score"] = {"maximum": 100, "type": "integer"}
    assert name_shape_problems(planted_schema) == [
        "property name matches the reserved shape: score"
    ]


def test_the_code_table_is_complete_and_shaped() -> None:
    assert set(terminal.STATE_OF_CODE) == set(terminal.STOP_CODES)
    states = collections.Counter(terminal.STATE_OF_CODE.values())
    assert states == {"BLOCKED": 6, "FAILED": 5}
    codes = terminal.STOP_CODES + terminal.VALIDATOR_FINDING_CODES + terminal.SEAL_FINDING_CODES
    assert len(codes) == 11 + 6 + 14
    assert len(set(codes)) == len(codes)
    for code in codes:
        assert getattr(terminal, code) == code
        assert not is_success_shaped(code), code
        assert code not in CONTROL_OUTCOMES
    taken = (
        request_contract.REQUEST_REFUSAL_CODES
        + request_contract.PROFILE_REFUSAL_CODES
        + request_contract.AUTHORIZATION_DEFECT_CODES
        + chain.JOURNAL_REASON_CODES
    )
    for code in terminal.STOP_CODES:
        assert terminal.STATE_OF_CODE[code] in ("BLOCKED", "FAILED")
        assert re.fullmatch(chain.REASON_CODE_PATTERN, code) is not None, code
        assert code not in taken
    assert [terminal.STATE_OF_CODE[c] for c in terminal.BLOCKED_CODES] == ["BLOCKED"] * 6
    assert [terminal.STATE_OF_CODE[c] for c in terminal.FAILED_CODES] == ["FAILED"] * 5
    blocked_branch, failed_branch = SCHEMA["oneOf"][1], SCHEMA["oneOf"][2]
    assert blocked_branch["properties"]["reason_code"]["enum"] == list(terminal.BLOCKED_CODES)
    assert failed_branch["properties"]["reason_code"]["enum"] == list(terminal.FAILED_CODES)
    assert terminal.CAUSED_CODES == frozenset(
        {
            "SVC_FIXTURE_ASSEMBLY_REFUSED",
            "SVC_PACKAGE_PUBLISH_REFUSED",
            "SVC_RESUME_INPUT_CHANGED",
            "SVC_RESUME_AUTHORIZATION_REFUSED",
        }
    )


def test_the_known_limitations_are_the_ruled_texts() -> None:
    assert terminal.KNOWN_LIMITATIONS[0] == demo3_fixture_run.FIXTURE_STATEMENT
    assert terminal.KNOWN_LIMITATIONS[1] == LEDGER_SENTENCE
    assert len(terminal.KNOWN_LIMITATIONS) == 2
    assert terminal.PACKAGE_RECORD_KIND == demo3_fixture_run.PACKAGE_KIND
    for branch in SCHEMA["oneOf"]:
        items = branch["properties"]["known_limitations"]["prefixItems"]
        assert [item["const"] for item in items] == list(terminal.KNOWN_LIMITATIONS)


def _stand_in_artifact(tmp_path: Path, name: str, change: Callable[[dict], None]) -> dict:
    manifest = corpus.load_manifest(corpus.CLEAN_DIRECTORY)
    change(manifest)
    directory = tmp_path / name
    directory.mkdir()
    (directory / corpus.MANIFEST_NAME).write_bytes(corpus.canonical_bytes(manifest))
    return demo3_fixture_run.build_document(
        fixture_directory=directory,
        applicability_records=seam.seam_applicability_records(CONTROL_IDS),
        repository_root=REPO_ROOT,
    )


def _drop_repository_records(manifest: dict) -> None:
    manifest["records"] = [
        record
        for record in manifest["records"]
        if record["evidence_source_class"] != "EMS_REPOSITORY_EVIDENCE"
    ]


def _raise_every_minimum(manifest: dict) -> None:
    manifest["minimum_counts"] = dict.fromkeys(manifest["minimum_counts"], 99)


STAND_IN_TALLIES: Final[dict[str, dict[tuple[str, str | None], int]]] = {
    "dropped_repository": {
        ("UNSUPPORTED", "EVIDENCE_MISSING"): 15,
        ("PASS", None): 1,
        ("UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
        ("HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 1,
        ("UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
        ("UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
    },
    "minimum_99": {("UNSUPPORTED", "EVIDENCE_INSUFFICIENT"): 21},
}


def test_a_missing_source_is_copied_untouched_from_a_stand_in_artifact(tmp_path: Path) -> None:
    plants = {
        "dropped_repository": _drop_repository_records,
        "minimum_99": _raise_every_minimum,
    }
    for name, change in plants.items():
        artifact = _stand_in_artifact(tmp_path, name, change)
        assert artifact["record_kind"] == demo3_fixture_run.TEST_ONLY_ARTIFACT_KIND
        rows = terminal.control_accounting_for(artifact, CONTROL_IDS)
        tally: collections.Counter = collections.Counter()
        for row, control in zip(rows, artifact["controls"], strict=True):
            output = control["evaluator_output"]
            assert row["unresolved_condition"] == output["unresolved_condition"]
            condition = row["unresolved_condition"]
            code = None if condition is None else condition["condition_code"]
            tally[(row["outcome"], code)] += 1
            if code in ("EVIDENCE_MISSING", "EVIDENCE_INSUFFICIENT"):
                assert row["outcome"] == "UNSUPPORTED", (name, row)
                assert row["outcome"] not in ("PASS", "FAIL")
        assert dict(tally) == STAND_IN_TALLIES[name], name
        with pytest.raises(ValueError):
            _record(package=artifact)


def test_the_aa4_sealed_record_schema_rejects_the_terminal_kind() -> None:
    quarantine = Draft202012Validator(AA4_SCHEMA)
    for record in (_sealed(), _blocked(), _failed_assembly()):
        assert VALIDATOR.is_valid(record) is True
        assert quarantine.is_valid(record) is False, record["terminal_state"]


def test_the_builder_refuses_what_it_must_not_seal() -> None:
    malformed = copy.deepcopy(MANIFEST)
    malformed["control_ids"] = CONTROL_IDS[:-1]
    blocked = {
        "terminal_state": lifecycle.BLOCKED,
        "stopped_at": lifecycle.AUTHORIZED,
        "reason_code": terminal.SVC_FIXTURE_CORPUS_MISMATCH,
        "package": None,
    }
    failed = {
        "terminal_state": lifecycle.FAILED,
        "stopped_at": lifecycle.EVALUATING,
        "reason_code": terminal.SVC_FIXTURE_ASSEMBLY_REFUSED,
        "cause_code": ASSEMBLY_CAUSE,
        "package": None,
    }
    refused: dict[str, dict] = {
        "malformed_manifest": {"manifest": malformed},
        "manifest_sha256_63_hex": {"manifest_sha256": MANIFEST_SHA256[:-1]},
        "sealed_at_calendar_invalid": {"sealed_at_utc": CALENDAR_INVALID},
        "sealed_with_reason": {"reason_code": terminal.SVC_FIXTURE_CORPUS_MISMATCH},
        "blocked_with_failed_code": dict(
            blocked, reason_code=terminal.SVC_PACKAGE_PUBLISH_REFUSED, cause_code=PUBLISH_CAUSE
        ),
        "failed_after_authorized": dict(failed, stopped_at=lifecycle.AUTHORIZED),
        "assembly_without_cause": dict(failed, cause_code=None),
        "raised_with_cause": dict(failed, reason_code=terminal.SVC_RUN_RAISED_UNEXPECTEDLY),
        "blocked_with_package": dict(blocked, package=json.loads(PACKAGE_BYTES)),
    }
    not_refused: list[str] = []
    for label, changes in refused.items():
        try:
            _record(**changes)
        except ValueError:
            continue
        not_refused.append(label)
    assert not_refused == []


def _log(
    manifest_bytes: bytes, steps: tuple[tuple[str, str, str | None, str | None], ...]
) -> tuple[tuple[str, bytes], ...]:
    """Events built with `chain.event_for`, each citing the one before (or the manifest)."""
    run_id = json.loads(manifest_bytes)["run_id"]
    previous = chain.sha256_hex(manifest_bytes)
    events: list[tuple[str, bytes]] = []
    for sequence, (state, instant, cited, reason) in enumerate(steps, start=1):
        document = chain.event_for(
            run_id=run_id,
            sequence=sequence,
            entered_state=state,
            entered_at_utc=instant,
            previous_sha256=previous,
            terminal_record_sha256=cited,
            reason_code=reason,
        )
        data = chain.record_bytes(document)
        events.append((chain.event_name(sequence, state), data))
        previous = chain.sha256_hex(data)
    return tuple(events)


_BEFORE_BLOCK: Final[tuple[tuple[str, str, None, None], ...]] = (
    (lifecycle.RECEIVED, NOW, None, None),
    (lifecycle.VALIDATED, NOW, None, None),
    (lifecycle.AUTHORIZED, NOW, None, None),
)


def _blocked_log(
    cited: str,
    *,
    reason: str = terminal.SVC_FIXTURE_CORPUS_MISMATCH,
    instant: str = NOW,
    manifest_bytes: bytes = MANIFEST_BYTES,
) -> tuple[tuple[str, bytes], ...]:
    return _log(manifest_bytes, (*_BEFORE_BLOCK, (lifecycle.BLOCKED, instant, cited, reason)))


def test_seal_problems_cross_checks_the_record_and_its_final_event() -> None:
    record = _blocked()
    assert record["sealed_at_utc"] == NOW
    data = chain.record_bytes(record)
    cited = chain.sha256_hex(data)
    events = _blocked_log(cited)

    def problems(
        manifest_bytes: bytes,
        log: object,
        terminal_bytes: bytes | None,
        package_bytes: bytes | None = None,
    ) -> tuple:
        return terminal.seal_problems(
            manifest_bytes=manifest_bytes,
            events=log,
            terminal_bytes=terminal_bytes,
            package_bytes=package_bytes,
        )

    assert problems(MANIFEST_BYTES, events, data) == ()
    assert problems(MANIFEST_BYTES, events, None) == ("TERMINAL_RECORD_MISSING",)
    assert problems(MANIFEST_BYTES, events[:-1], data) == ("TERMINAL_RECORD_ORPHANED",)
    assert problems(MANIFEST_BYTES, events[:-1], None) == ("TERMINAL_RUN_UNSEALED",)
    other_cited = _blocked_log(chain.sha256_hex(b"another terminal record"))
    assert problems(MANIFEST_BYTES, other_cited, data) == ("TERMINAL_CITATION_MISMATCH",)
    other_reason = _blocked_log(cited, reason=terminal.SVC_APPLICABILITY_NOT_BOUND)
    assert problems(MANIFEST_BYTES, other_reason, data) == ("TERMINAL_REASON_MISMATCH",)
    other_instant = _blocked_log(cited, instant=OTHER_INSTANT)
    assert problems(MANIFEST_BYTES, other_instant, data) == ("TERMINAL_INSTANT_MISMATCH",)
    early = chain.record_bytes(_blocked(stopped_at=lifecycle.VALIDATED))
    early_log = _blocked_log(chain.sha256_hex(early))
    assert problems(MANIFEST_BYTES, early_log, early) == ("TERMINAL_STOPPED_AT_MISMATCH",)
    loose = json.dumps(record).encode("utf-8")
    assert loose != data
    loose_log = _blocked_log(chain.sha256_hex(loose))
    assert problems(MANIFEST_BYTES, loose_log, loose) == ("TERMINAL_RECORD_MALFORMED",)
    other_manifest = chain.record_bytes(_manifest(OTHER_HAYES_COMMIT))
    assert other_manifest != MANIFEST_BYTES
    assert problems(other_manifest, events, data) == (
        "TERMINAL_CHAIN_NOT_INTACT",
        "TERMINAL_MANIFEST_MISMATCH",
    )
    failed_event = chain.event_for(
        run_id=MANIFEST["run_id"],
        sequence=5,
        entered_state=lifecycle.FAILED,
        entered_at_utc=NOW,
        previous_sha256=chain.sha256_hex(events[-1][1]),
        terminal_record_sha256=cited,
        reason_code=terminal.SVC_RUN_RAISED_UNEXPECTEDLY,
    )
    appended = events + ((chain.event_name(5, lifecycle.FAILED), chain.record_bytes(failed_event)),)
    assert problems(MANIFEST_BYTES, appended, data) == (
        "TERMINAL_CHAIN_NOT_INTACT",
        "TERMINAL_FINAL_EVENT_MISPLACED",
    )
    sealed = chain.record_bytes(_sealed())
    sealed_steps = (
        *_BEFORE_BLOCK,
        (lifecycle.CONSUMED, NOW, None, None),
        (lifecycle.ACQUIRING, NOW, None, None),
        (lifecycle.EVALUATING, NOW, None, None),
        (lifecycle.SEALED, NOW, chain.sha256_hex(sealed), None),
    )
    assert problems(MANIFEST_BYTES, _log(MANIFEST_BYTES, sealed_steps), sealed, PACKAGE_BYTES) == ()


def test_seal_problems_binds_package_presence_to_terminal_state(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """R43-16 / R43-20 (CR43-03): a package is present exactly when the final event is SEALED."""
    planted = b"planted package bytes\n"
    mismatch = ("TERMINAL_PACKAGE_PRESENCE_MISMATCH",)
    assert terminal.TERMINAL_PACKAGE_PRESENCE_MISMATCH == "TERMINAL_PACKAGE_PRESENCE_MISMATCH"
    assert terminal.SEAL_FINDING_CODES[-2] == terminal.TERMINAL_PACKAGE_PRESENCE_MISMATCH
    assert terminal.SEAL_FINDING_CODES[-1] == terminal.TERMINAL_PACKAGE_CONTENT_MISMATCH

    def problems(log: object, terminal_bytes: bytes | None, package_bytes: bytes | None) -> tuple:
        return terminal.seal_problems(
            manifest_bytes=MANIFEST_BYTES,
            events=log,
            terminal_bytes=terminal_bytes,
            package_bytes=package_bytes,
        )

    blocked = chain.record_bytes(_blocked())
    blocked_log = _blocked_log(chain.sha256_hex(blocked))
    assert problems(blocked_log, blocked, None) == ()
    assert problems(blocked_log, blocked, planted) == mismatch
    failed = chain.record_bytes(
        _record(
            terminal_state=lifecycle.FAILED,
            stopped_at=lifecycle.EVALUATING,
            reason_code=terminal.SVC_RUN_RAISED_UNEXPECTEDLY,
            package=None,
        )
    )
    failed_reason = terminal.SVC_RUN_RAISED_UNEXPECTEDLY
    failed_steps = (
        *_BEFORE_BLOCK,
        (lifecycle.CONSUMED, NOW, None, None),
        (lifecycle.ACQUIRING, NOW, None, None),
        (lifecycle.EVALUATING, NOW, None, None),
        (lifecycle.FAILED, NOW, chain.sha256_hex(failed), failed_reason),
    )
    failed_log = _log(MANIFEST_BYTES, failed_steps)
    assert problems(failed_log, failed, None) == ()
    assert problems(failed_log, failed, planted) == mismatch
    sealed = chain.record_bytes(_sealed())
    sealed_steps = (*failed_steps[:-1], (lifecycle.SEALED, NOW, chain.sha256_hex(sealed), None))
    sealed_log = _log(MANIFEST_BYTES, sealed_steps)
    assert problems(sealed_log, sealed, PACKAGE_BYTES) == ()
    assert problems(sealed_log, sealed, None) == mismatch
    assert problems(blocked_log[:-1], None, planted) == ("TERMINAL_RUN_UNSEALED",)

    monkeypatch.setattr(terminal, "_package_presence_ok", lambda *_arguments: True)
    assert problems(blocked_log, blocked, planted) == ()
    assert problems(failed_log, failed, planted) == ()
    assert problems(sealed_log, sealed, None) == ()
    monkeypatch.undo()
    assert problems(blocked_log, blocked, planted) == mismatch
    assert problems(failed_log, failed, planted) == mismatch
    assert problems(sealed_log, sealed, None) == mismatch


def _package_logs() -> dict[str, tuple[tuple[tuple[str, bytes], ...], bytes]]:
    """The BLOCKED, FAILED and SEALED (log, terminal bytes) pairs of the presence test."""
    blocked = chain.record_bytes(_blocked())
    failed = chain.record_bytes(
        _record(
            terminal_state=lifecycle.FAILED,
            stopped_at=lifecycle.EVALUATING,
            reason_code=terminal.SVC_RUN_RAISED_UNEXPECTEDLY,
            package=None,
        )
    )
    before_final = (
        *_BEFORE_BLOCK,
        (lifecycle.CONSUMED, NOW, None, None),
        (lifecycle.ACQUIRING, NOW, None, None),
        (lifecycle.EVALUATING, NOW, None, None),
    )
    failed_final = (
        lifecycle.FAILED,
        NOW,
        chain.sha256_hex(failed),
        terminal.SVC_RUN_RAISED_UNEXPECTEDLY,
    )
    sealed = chain.record_bytes(_sealed())
    sealed_final = (lifecycle.SEALED, NOW, chain.sha256_hex(sealed), None)
    return {
        "blocked": (_blocked_log(chain.sha256_hex(blocked)), blocked),
        "failed": (_log(MANIFEST_BYTES, (*before_final, failed_final)), failed),
        "sealed": (_log(MANIFEST_BYTES, (*before_final, sealed_final)), sealed),
    }


def _package_problems(
    log: object, terminal_bytes: object, package_bytes: object
) -> tuple[str, ...]:
    return terminal.seal_problems(
        manifest_bytes=MANIFEST_BYTES,
        events=log,
        terminal_bytes=terminal_bytes,
        package_bytes=package_bytes,
    )


SWAPPED_PACKAGE_BYTES: Final[bytes] = chain.record_bytes({"swapped": "other canonical bytes"})


def test_a_swapped_sealed_package_is_a_content_mismatch() -> None:
    """T-43-63, D49-06 (HTRM-01): a SEALED run's package must be the bytes its record cites."""
    content = ("TERMINAL_PACKAGE_CONTENT_MISMATCH",)
    presence = ("TERMINAL_PACKAGE_PRESENCE_MISMATCH",)
    planted = b"planted package bytes\n"
    assert terminal.TERMINAL_PACKAGE_CONTENT_MISMATCH == "TERMINAL_PACKAGE_CONTENT_MISMATCH"
    assert SWAPPED_PACKAGE_BYTES != PACKAGE_BYTES
    assert chain.sha256_hex(PACKAGE_BYTES) == PACKAGE_SHA256
    logs = _package_logs()
    sealed_log, sealed = logs["sealed"]
    assert _package_problems(sealed_log, sealed, SWAPPED_PACKAGE_BYTES) == content
    assert _package_problems(sealed_log, sealed, PACKAGE_BYTES) == ()
    assert _package_problems(sealed_log, sealed, None) == presence
    for state in ("blocked", "failed"):
        log, data = logs[state]
        assert _package_problems(log, data, planted) == presence, state
        assert _package_problems(log, data, SWAPPED_PACKAGE_BYTES) == presence, state
    # T-49-32: total, never raises, on an odd package or an unjudgeable record.
    as_text = _package_problems(sealed_log, sealed, PACKAGE_BYTES.decode("utf-8"))
    assert type(as_text) is tuple
    unjudgeable = chain.record_bytes(dict(_sealed(), package_sha256=0))
    final = (lifecycle.SEALED, NOW, chain.sha256_hex(unjudgeable), None)
    unjudgeable_steps = (
        *_BEFORE_BLOCK,
        (lifecycle.CONSUMED, NOW, None, None),
        (lifecycle.ACQUIRING, NOW, None, None),
        (lifecycle.EVALUATING, NOW, None, None),
        final,
    )
    unjudgeable_log = _log(MANIFEST_BYTES, unjudgeable_steps)
    odd = _package_problems(unjudgeable_log, unjudgeable, SWAPPED_PACKAGE_BYTES)
    assert type(odd) is tuple
    assert terminal.TERMINAL_PACKAGE_CONTENT_MISMATCH not in odd


def test_the_package_content_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """D49-06: with `_package_content_ok` disarmed in memory, a swapped package passes."""
    content = ("TERMINAL_PACKAGE_CONTENT_MISMATCH",)
    sealed_log, sealed = _package_logs()["sealed"]
    assert _package_problems(sealed_log, sealed, SWAPPED_PACKAGE_BYTES) == content
    monkeypatch.setattr(terminal, "_package_content_ok", lambda *_arguments: True)
    assert _package_problems(sealed_log, sealed, SWAPPED_PACKAGE_BYTES) == ()
    monkeypatch.undo()
    assert _package_problems(sealed_log, sealed, SWAPPED_PACKAGE_BYTES) == content


def test_the_row_condition_control_id_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """CR43-10, D49-07 (HTRM-02): a row's unresolved condition must name the row's control."""
    malformed = ("TERMINAL_VALUE_MALFORMED",)
    mutated = dict(_sealed_mutations(_sealed()))["sealed/row_condition:control_id_differs"]
    assert VALIDATOR.is_valid(mutated) is True
    assert terminal.terminal_record_problems(mutated, MANIFEST) == malformed
    monkeypatch.setattr(terminal, "_condition_matches_row", lambda _row: True)
    assert terminal.terminal_record_problems(mutated, MANIFEST) == ()
    monkeypatch.undo()
    assert terminal.terminal_record_problems(mutated, MANIFEST) == malformed
