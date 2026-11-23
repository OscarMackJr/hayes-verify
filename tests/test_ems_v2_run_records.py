"""Plan 62-03 (WBLD-01, WREC-01): the EMS 2.0.3 run records builder and its staged file.

What this proves. `hayes_verify.ems_v2_run_records` turns the v6.4 reader's decisions for the 21
approved controls into the closed 8-key record the byte-pinned Gate 1 accepts: every record is
stamped `EMS_AUTHORITY` (D62-01), cites the 2.0.3 triple (commit, v2 path, blob), maps only an
APPLICABLE decision to `RESOLVED_APPLICABLE` and refuses the whole build otherwise (D62-02), and
copies `resolution_basis` and the two `ems_*` fields from the reader and the 2.0.3 control entries
(D62-04). The staged file `docs/ems_v2/ems_v2_run_records_2_0_3.json` equals a fresh offline
derivation from the vendored copy and the classification record, byte for byte (D62-03).

What this does not prove. It does not install the staged records as the run service's live
records (Phase 63), and it reads no EMS checkout: the derivation is offline over the vendored copy.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_ems_v2_run_records.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Final

import pytest

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.ems_v2_decision_reader as reader
import hayes_verify.ems_v2_run_records as rr
import hayes_verify.run_service_chain as chain
import hayes_verify.run_service_request as request
from hayes_verify import demo3_fixture_run
from hayes_verify.run_service_request import APPROVED_CONTROL_IDS

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
STAGED_PATH: Final[Path] = REPO_ROOT / "docs/ems_v2/ems_v2_run_records_2_0_3.json"
STAGED_LENGTH: Final[int] = 15340
STAGED_SHA256: Final[str] = (
    "f1570977fa0001bd24e4b72394d036fb"
    "712967dca34d4e3a71dc0cad7937ccc6"
)
WANTED_COMMIT: Final[str] = "1544dc19ba235d732c832d1651895550ed5a265d"
WANTED_PATH: Final[str] = "registry/archive_assessment_applicability_authority_v2.json"
WANTED_BLOB: Final[str] = "e8637ed0aa94f616be1edcb96edb65a4d5a6843e"
WANTED_CITATIONS: Final[list[dict[str, str]]] = [
    {"blob": WANTED_BLOB, "ems_commit": WANTED_COMMIT, "path": WANTED_PATH}
]
PIN_RECORD_PATH: Final[Path] = REPO_ROOT / "docs/ems_v2/EMS_2_0_3_PIN_RECORD.md"
READER_INPUT_PATHS: Final[tuple[str, ...]] = (
    reader.AUTHORITY_PATH,
    reader.SIDECAR_PATH,
    reader.RECORD_PATH,
    reader.SCHEMA_PATH,
)
RULE_PUBLISHED_IDS: Final[tuple[str, ...]] = ("EMS-CTRL-030", "EMS-CTRL-039", "EMS-CTRL-052")
BAD_RESULTS: Final[tuple[str, ...]] = ("NOT_APPLICABLE", "APPLICABILITY_UNRESOLVED")
MUTANT_IDS: Final[tuple[str, ...]] = ("EMS-CTRL-009", "EMS-CTRL-030")


@pytest.fixture(scope="module")
def inputs() -> reader.ReaderInputs:
    return reader.load_inputs(REPO_ROOT)


@pytest.fixture(scope="module")
def read(inputs: reader.ReaderInputs) -> reader.DecisionRead:
    return reader.read_decisions(inputs)


@pytest.fixture(scope="module")
def controls(inputs: reader.ReaderInputs) -> dict[str, dict]:
    parsed, problems = reader.parse_inputs(inputs)
    assert problems == [] and parsed is not None, problems
    return {entry["control_id"]: entry for entry in parsed.doc["controls"]}


@pytest.fixture(scope="module")
def records() -> dict:
    return json.loads(STAGED_PATH.read_bytes().decode("utf-8"))


def _with_result(
    read: reader.DecisionRead, control_id: str, result: str
) -> reader.DecisionRead:
    """The read with one decision's result replaced, in memory only."""
    decisions = tuple(
        decision._replace(result=result) if decision.control_id == control_id else decision
        for decision in read.decisions
    )
    return read._replace(decisions=decisions)


def _names(problems: tuple[str, ...], control_id: str) -> bool:
    return any(control_id in problem and "not APPLICABLE" in problem for problem in problems)


def _staged_problems(data: bytes) -> list[str]:
    """One problem per failed property of the staged bytes: length, sha256, CR."""
    problems: list[str] = []
    if len(data) != STAGED_LENGTH:
        problems.append(f"length: {len(data)} is not {STAGED_LENGTH}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != STAGED_SHA256:
        problems.append(f"sha256: {digest} is not {STAGED_SHA256}")
    if b"\r" in data:
        problems.append("cr: a CR")
    return problems


def _citation_problems(records: dict) -> list[str]:
    """One problem per record not stamped EMS_AUTHORITY, and one per record whose citations are
    not exactly the 2.0.3 triple."""
    problems: list[str] = []
    for control_id, record in records.items():
        if record.get("applicability_source") != evaluators.EMS_AUTHORITY:
            problems.append(f"{control_id}: stamp {record.get('applicability_source')!a}")
        if record.get("applicability_rule_citations") != WANTED_CITATIONS:
            problems.append(f"{control_id}: citations are not the 2.0.3 triple")
    return problems


def test_the_staged_records_equal_a_fresh_derivation(inputs: reader.ReaderInputs) -> None:
    staged = STAGED_PATH.read_bytes()
    fresh = rr.build_records_bytes(inputs, APPROVED_CONTROL_IDS)
    assert fresh == staged
    assert _staged_problems(staged) == []
    assert chain.record_bytes(json.loads(staged.decode("utf-8"))) == staged


def test_the_staged_digest_check_is_load_bearing() -> None:
    """One flipped byte, in memory only: the helper the test above relies on reports it."""
    staged = STAGED_PATH.read_bytes()
    changed = bytearray(staged)
    changed[len(changed) // 2] ^= 0x01
    problems = _staged_problems(bytes(changed))
    assert len(problems) == 1, problems
    assert problems[0].startswith("sha256:"), problems
    assert _staged_problems(staged) == []


def test_the_records_cover_exactly_the_approved_controls(records: dict) -> None:
    assert len(records) == 21
    assert tuple(records) == tuple(APPROVED_CONTROL_IDS)
    assert list(records) == [binding[0] for binding in collectors.CONTROL_BINDINGS]
    for control_id, record in records.items():
        assert record["control_id"] == control_id


def test_every_record_is_stamped_and_cites_the_2_0_3_authority(records: dict) -> None:
    assert evaluators.EMS_AUTHORITY == "EMS_AUTHORITY"
    assert _citation_problems(records) == []
    assert demo3_fixture_run.document_kind_of(records) == demo3_fixture_run.PACKAGE_KIND


def test_the_citation_check_is_load_bearing(records: dict) -> None:
    """Another blob on one record, in a deep copy: the helper reports exactly that record."""
    other = copy.deepcopy(records)
    target = list(other)[len(other) // 2]
    other[target]["applicability_rule_citations"][0]["blob"] = "0" * 40
    problems = _citation_problems(other)
    assert problems == [f"{target}: citations are not the 2.0.3 triple"], problems
    assert _citation_problems(records) == []


def test_every_record_is_resolved_applicable(records: dict) -> None:
    for control_id, record in records.items():
        assert record["applicability"] == "APPLICABLE", control_id
        assert record["code"] == "RESOLVED_APPLICABLE", control_id


def test_the_resolution_basis_keys_are_fixed(records: dict, read: reader.DecisionRead) -> None:
    assert rr.BASIS_KEYS == ("decision_state", "resolution_condition")
    decisions = {decision.control_id: decision for decision in read.decisions}
    pairs: Counter[tuple[str, str]] = Counter()
    for control_id, record in records.items():
        basis = record["resolution_basis"]
        assert set(basis) == set(rr.BASIS_KEYS), control_id
        assert basis["decision_state"] == decisions[control_id].decision_state, control_id
        assert basis["resolution_condition"] == decisions[control_id].resolution_condition
        pairs[(basis["decision_state"], basis["resolution_condition"])] += 1
    assert pairs == Counter(
        {
            ("NO_RULE_WILL_BE_PUBLISHED", "ALWAYS"): 18,
            ("RULE_PUBLISHED", "ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET"): 3,
        }
    )
    published = sorted(
        control_id
        for control_id, record in records.items()
        if record["resolution_basis"]["decision_state"] == "RULE_PUBLISHED"
    )
    assert tuple(published) == RULE_PUBLISHED_IDS


def test_the_copied_fields_equal_the_2_0_3_control_entries(
    records: dict, controls: dict[str, dict]
) -> None:
    for control_id, record in records.items():
        entry = controls[control_id]
        assert record["ems_unresolved_reason"] == entry["unresolved_reason"], control_id
        assert (
            record["ems_required_non_repository_authority"]
            == entry["required_non_repository_authority"]
        ), control_id
    reasons = Counter(record["ems_unresolved_reason"] for record in records.values())
    assert reasons == Counter(
        {"CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED": 21}
    )
    authorities = Counter(
        record["ems_required_non_repository_authority"] for record in records.values()
    )
    assert authorities == Counter(
        {
            "REPOSITORY_CONTENT_ONLY": 15,
            "PLATFORM": 2,
            "SERVICE": 1,
            "ORGANIZATION": 1,
            "APPLICATION": 1,
            "EMS": 1,
        }
    )


def test_gate_one_accepts_every_record(records: dict) -> None:
    for control_id, record in records.items():
        assert set(record) == evaluators._APPLICABILITY_RECORD_KEYS, control_id
        assert evaluators._applicability_malformed(record) is False, control_id
        assert evaluators._applicability_unstamped(record) is False, control_id
        assert evaluators._applicability_not_resolved(record) is False, control_id


def test_the_serialiser_equals_the_run_service_form(records: dict) -> None:
    built = rr.canonical_bytes(records)
    assert built == chain.record_bytes(records)
    assert built == request.canonical_text(records).encode("utf-8")
    assert built == STAGED_PATH.read_bytes()


def test_the_pin_record_literals_match_the_builder_constants(
    inputs: reader.ReaderInputs,
) -> None:
    pin_record = PIN_RECORD_PATH.read_bytes()
    for literal in (rr.EMS_COMMIT, rr.AUTHORITY_PATH_IN_EMS, rr.EXPECTED_BLOB):
        assert literal.encode("ascii") in pin_record, literal
    assert rr.EMS_COMMIT == WANTED_COMMIT
    assert rr.AUTHORITY_PATH_IN_EMS == WANTED_PATH
    assert rr.EXPECTED_BLOB == WANTED_BLOB
    assert reader.blob_id(inputs.authority_bytes) == rr.EXPECTED_BLOB
    assert inputs.sidecar_bytes[:40] == rr.EXPECTED_BLOB.encode("ascii")


def test_a_non_applicable_decision_never_yields_resolved_applicable(
    read: reader.DecisionRead, controls: dict[str, dict]
) -> None:
    for bad in BAD_RESULTS:
        for control_id in MUTANT_IDS:
            mutant = _with_result(read, control_id, bad)
            with pytest.raises(rr.RunRecordsRefusal) as caught:
                rr.translate(mutant, controls, APPROVED_CONTROL_IDS)
            assert _names(caught.value.problems, control_id), caught.value.problems
    # A real reader decision that is not APPLICABLE, selected alongside the 21, also refuses.
    other = next(
        decision
        for decision in read.decisions
        if decision.result != "APPLICABLE" and decision.control_id not in APPROVED_CONTROL_IDS
    )
    with pytest.raises(rr.RunRecordsRefusal) as caught:
        rr.translate(read, controls, APPROVED_CONTROL_IDS + (other.control_id,))
    assert _names(caught.value.problems, other.control_id), caught.value.problems


def test_the_non_applicable_refusal_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, read: reader.DecisionRead, controls: dict[str, dict]
) -> None:
    mutant = _with_result(read, "EMS-CTRL-009", "APPLICABILITY_UNRESOLVED")
    with pytest.raises(rr.RunRecordsRefusal):
        rr.translate(mutant, controls, APPROVED_CONTROL_IDS)
    with monkeypatch.context() as patch:
        patch.setattr(rr, "_non_applicable_problems", lambda decisions, control_ids: [])
        built = rr.translate(mutant, controls, APPROVED_CONTROL_IDS)
        assert isinstance(built, dict)
        assert built["EMS-CTRL-009"]["code"] == "RESOLVED_APPLICABLE"
    with pytest.raises(rr.RunRecordsRefusal) as caught:
        rr.translate(mutant, controls, APPROVED_CONTROL_IDS)
    assert _names(caught.value.problems, "EMS-CTRL-009"), caught.value.problems


def test_the_builder_refuses_the_whole_input_listing_every_problem(
    read: reader.DecisionRead, controls: dict[str, dict]
) -> None:
    edited = copy.deepcopy(controls)
    edited["EMS-CTRL-012"]["unresolved_reason"] = ""
    ids = APPROVED_CONTROL_IDS + ("EMS-CTRL-010", "EMS-CTRL-999")
    with pytest.raises(rr.RunRecordsRefusal) as caught:
        rr.translate(read._replace(authority_blob="0" * 40), edited, ids)
    problems = caught.value.problems
    assert any("EMS-CTRL-010" in p and "more than once" in p for p in problems), problems
    assert any("EMS-CTRL-999" in p and "no decision" in p for p in problems), problems
    assert any("authority blob" in p and "0" * 40 in p for p in problems), problems
    assert any("EMS-CTRL-012" in p and "unresolved_reason" in p for p in problems), problems
    assert str(caught.value) == "; ".join(problems)


def _copy_reader_inputs(root: Path) -> None:
    for relative in READER_INPUT_PATHS:
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((REPO_ROOT / relative).read_bytes())


def test_the_writer_writes_the_staged_bytes_and_refuses_before_writing(tmp_path: Path) -> None:
    good = tmp_path / "good"
    _copy_reader_inputs(good)
    data = rr.write_staged(good, APPROVED_CONTROL_IDS)
    assert (good / rr.STAGED_PATH).read_bytes() == STAGED_PATH.read_bytes()
    assert data == STAGED_PATH.read_bytes()
    refused = tmp_path / "refused"
    _copy_reader_inputs(refused)
    with pytest.raises(rr.RunRecordsRefusal):
        rr.write_staged(refused, APPROVED_CONTROL_IDS + ("EMS-CTRL-999",))
    assert not (refused / rr.STAGED_PATH).exists()


def _listing(directory: Path) -> list[str]:
    return sorted(path.name for path in directory.iterdir())


OLD_STAGED: Final[bytes] = b'{"old": "staged bytes"}\n'


def test_a_refused_build_keeps_an_existing_staged_file_and_leaves_no_temporary(
    tmp_path: Path,
) -> None:
    _copy_reader_inputs(tmp_path)
    target = tmp_path / rr.STAGED_PATH
    target.write_bytes(OLD_STAGED)
    before = _listing(target.parent)
    with pytest.raises(rr.RunRecordsRefusal):
        rr.write_staged(tmp_path, APPROVED_CONTROL_IDS + ("EMS-CTRL-999",))
    assert target.read_bytes() == OLD_STAGED
    assert _listing(target.parent) == before


def test_a_successful_write_replaces_the_staged_file_and_leaves_no_temporary(
    tmp_path: Path,
) -> None:
    _copy_reader_inputs(tmp_path)
    target = tmp_path / rr.STAGED_PATH
    target.write_bytes(OLD_STAGED)
    before = _listing(target.parent)
    data = rr.write_staged(tmp_path, APPROVED_CONTROL_IDS)
    assert data == STAGED_PATH.read_bytes()
    assert target.read_bytes() == data
    assert _listing(target.parent) == before


def test_an_interrupted_write_keeps_an_existing_staged_file(tmp_path: Path) -> None:
    """A write that fails partway, in memory only: the existing staged file is byte-identical,
    because the builder writes a sibling temporary file and only then moves it over the target."""
    _copy_reader_inputs(tmp_path)
    target = tmp_path / rr.STAGED_PATH
    target.write_bytes(OLD_STAGED)

    def half_then_fail(self: Path, data: bytes) -> int:
        with self.open("wb") as handle:
            handle.write(data[: len(data) // 2])
        raise OSError("the write failed partway")

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(Path, "write_bytes", half_then_fail)
        with pytest.raises(OSError, match="failed partway"):
            rr.write_staged(tmp_path, APPROVED_CONTROL_IDS)
    assert target.read_bytes() == OLD_STAGED
