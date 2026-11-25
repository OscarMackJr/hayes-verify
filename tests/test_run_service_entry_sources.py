"""Phase 43 plan 05, missing sources through the run and the applicability-check agreement.

* R43-02 (i) / D43-13 / TERM-03 / SC3: each missing-source plant of the pre-registered ground
  truth is run through `run()`. The run is SEALED with 21 EVALUATED rows; every row carries a
  named unresolved condition and no row is PASS or FAIL. Under real (pinned) authority every
  control stops at the applicability gate, so every row is UNSUPPORTED / EVALUATOR_NOT_INVOKED.
  That masking is pinned here on purpose: a later EMS re-pin turns this test red (T-43-13). The
  named EVIDENCE_* conditions are proven on the pure builder by plan 43-02's R43-02 (ii) test.
  The test now depends on its plant through the package and corpus digests (R43-16, CR43-06).
* R43-02 (iii): a dropped supplied class is FAILED with the demo3 cause FIXTURE_MANIFEST_UNUSABLE
  and 21 NOT_EVALUATED rows (T-43-39).
* D43-04 / T-43-07b: the entry's copied citation check agrees with the launcher's original
  `_citations_bound`, with the launcher's wanted triple set in memory to the 2.0.3 triple
  (D63-01), on planted record sets, and its two extra conditions (the manifest's control
  set and the package kind) are declared and asserted. Unbound records are refused before a run,
  exit 34, nothing written (R43-17, R43-19).

Every plant is a copy of the committed clean corpus, changed in memory and written under
`tmp_path`; every store is a fresh fake repository under `tmp_path` (`_case`). Expected codes are
literals.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_entry_sources.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Final

import pytest
from demo3_applicability_seam import seam_applicability_records
from demo3_fixture_run_corpus import CLEAN_DIRECTORY, canonical_bytes
from test_run_service_authorization import VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_entry import (
    HAYES_COMMIT,
    PACKAGE_GOLDEN_PATH,
    PINNED_RECORDS,
    _case,
    _files_under,
    _run,
    _sealed_state,
)

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.fixture_package_launcher as launcher
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_request as request_contract
from hayes_verify import run_service_chain as chain
from hayes_verify.run_service_request import (
    APPLICABILITY_AUTHORITY_BLOB,
    APPLICABILITY_AUTHORITY_PATH,
    APPLICABILITY_EMS_COMMIT,
    AUTHORITY_PATH,
    CONFIRMED_AUTHORITY_BLOB,
    CONFIRMED_EMS_COMMIT,
)

MISSING_SOURCE_PLANTS: Final[tuple[str, ...]] = (
    "drop_every_repository_record",
    "drop_every_platform_record",
    "drop_the_first_record",
    "every_minimum_count_99",
)
MASKED_ROW: Final[tuple[str, str]] = ("UNSUPPORTED", "EVALUATOR_NOT_INVOKED")
# R43-16 (CR43-06): each plant's sealed (package_sha256, bindings.fixture_corpus_sha256),
# pre-registered at planning (43-08-PLAN.md), and the clean run's pair.
PLANT_DIGESTS: Final[dict[str, tuple[str, str]]] = {
    "drop_every_repository_record": (
        "ea731681c62147a9d0b1ceea491203ada478057c25f533f4d801aeb0e0226d80",
        "ce099e92f38dce9c11233dd6e8ce39184f09092951768f471161a77f592dcf15",
    ),
    "drop_every_platform_record": (
        "cea706bb6504c2feea7c7d9a87f16ba2d5bb6176e27ab7335887ec1fcff2ca07",
        "13105fed76cbfe944a9a4acdf44058a55ab832f97f0e83096b73e4f656eaff1d",
    ),
    "drop_the_first_record": (
        "aeaa1396e191371e0f1eab01f898d1c5d1edb91e310509e775d28d47a2e03e33",
        "aa1b844eac2562793bd93d62a8da8d6ecd5d0a71350c7530ba31bf73661fc5be",
    ),
    "every_minimum_count_99": (
        "f767a3a22019948675c7957bbf07663541f1b652d0d244c0e37fd918d032fbc6",
        "9821d6b224418802c710fa5631310ec503fdfcdbf9108d4a491403a378e95644",
    ),
}
CLEAN_DIGESTS: Final[tuple[str, str]] = (
    "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
    "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31",
)

# Planted record sets, all stamped with real authority and holding the 21 ids: (entry, launcher).
AGREEING_SETS: Final[dict[str, tuple[bool, bool]]] = {
    "pinned": (True, True),
    "first_blob_changed": (False, False),
    "first_two_citations": (False, False),
    "first_no_citation": (False, False),
    "first_citation_extra_key": (False, False),
}
# The declared differences: the entry also requires the manifest's control set and the package
# kind, which the launcher's citation loop does not check.
DIFFERING_SETS: Final[dict[str, tuple[bool, bool]]] = {
    "one_control_missing": (False, True),
    "pinned_citations_seam_stamped": (False, True),
    "seam_stamped": (False, False),
}
UNBOUND_SETS: Final[tuple[str, ...]] = ("seam_stamped", "miscited", "one_control_missing")


def _clean_manifest() -> dict:
    return fixture_run.load_fixture(CLEAN_DIRECTORY)


def _write_plant(tmp_path: Path, name: str, manifest: dict) -> Path:
    directory = tmp_path / name
    directory.mkdir()
    (directory / "manifest.json").write_bytes(canonical_bytes(manifest))
    return directory


def _missing_source_plant(tmp_path: Path, plant: str) -> Path:
    manifest = _clean_manifest()
    records = manifest["records"]
    if plant == "drop_every_repository_record":
        manifest["records"] = [
            record
            for record in records
            if record["evidence_source_class"] != "EMS_REPOSITORY_EVIDENCE"
        ]
    elif plant == "drop_every_platform_record":
        manifest["records"] = [
            record
            for record in records
            if record["evidence_source_class"] != "EMS_PLATFORM_EVIDENCE"
        ]
    elif plant == "drop_the_first_record":
        manifest["records"] = records[1:]
    else:
        assert plant == "every_minimum_count_99", plant
        manifest["minimum_counts"] = {name: 99 for name in manifest["minimum_counts"]}
    assert manifest != _clean_manifest(), plant
    return _write_plant(tmp_path, plant, manifest)


def _plant_effects(package_bytes: bytes) -> tuple[str, ...]:
    """Which of the sealed package's two digests differ from the clean run's, in that order."""
    clean_package_sha256, clean_corpus_sha256 = CLEAN_DIGESTS
    effects: list[str] = []
    if hashlib.sha256(package_bytes).hexdigest() != clean_package_sha256:
        effects.append("package_sha256")
    bindings = json.loads(package_bytes)["bindings"]
    if bindings["fixture_corpus_sha256"] != clean_corpus_sha256:
        effects.append("fixture_corpus_sha256")
    return tuple(effects)


def _bound_manifest() -> dict:
    return chain.manifest_for(
        copy.deepcopy(VALID_REQUEST),
        copy.deepcopy(VALID_AUTHORIZATION),
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=fixture_run.fixture_corpus_sha256(_clean_manifest()),
    )


def _record_set(name: str) -> dict:
    records = copy.deepcopy(PINNED_RECORDS)
    first = min(records)
    citations = records[first]["applicability_rule_citations"]
    if name == "first_blob_changed":
        citations[0]["blob"] = "0" * 40
    elif name == "first_two_citations":
        citations.append(dict(citations[0]))
    elif name == "first_no_citation":
        records[first]["applicability_rule_citations"] = []
    elif name == "first_citation_extra_key":
        citations[0]["extra"] = "planted"
    elif name == "miscited":
        citations[0]["ems_commit"] = "1" * 40
    elif name == "one_control_missing":
        del records[first]
    elif name == "pinned_citations_seam_stamped":
        for record in records.values():
            record["applicability_source"] = "TEST_ONLY_SEAM"
    elif name == "seam_stamped":
        records = seam_applicability_records(sorted(PINNED_RECORDS))
    else:
        assert name == "pinned", name
    return records


# ---------------------------------------------------------------------------------------------
# R43-02 (i) and (iii) through the run
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("plant", MISSING_SOURCE_PLANTS)
def test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate(
    tmp_path: Path, plant: str
) -> None:
    clean = _clean_manifest()
    classes = [record["evidence_source_class"] for record in clean["records"]]
    assert (len(classes), classes.count("EMS_REPOSITORY_EVIDENCE")) == (20, 17)
    assert (classes.count("EMS_PLATFORM_EVIDENCE"), len(clean["supplied"])) == (3, 4)
    directory = _missing_source_plant(tmp_path, plant)
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, fixture_directory=directory)
    assert envelope["terminal_state"] == "SEALED", envelope
    assert entry.exit_code_of(envelope) == 0
    record = _sealed_state(store_root, repository_root, envelope["run_id"])["record"]
    if plant == "drop_every_platform_record":
        # R64-02 (N02): under the 2.0.3 records the gate no longer masks this plant;
        # its rows are evaluated, and the outcomes below were measured from the run.
        rows = record["control_accounting"]
        counts: dict[tuple, int] = {}
        for row in rows:
            condition = row["unresolved_condition"]
            code = None if condition is None else condition["condition_code"]
            key = (row["accounting_state"], row["outcome"], code)
            counts[key] = counts.get(key, 0) + 1
        assert counts == {
            ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 5,
            ("EVALUATED", "PASS", None): 9,
            ("EVALUATED", "UNSUPPORTED", "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"): 1,
            ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_MISSING"): 2,
            ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
            ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
        }, counts
        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
        fresh = fixture_run.load_fixture(directory)
        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
        # The committed clean package golden is the negative control on both digests.
        golden = PACKAGE_GOLDEN_PATH.read_bytes()
        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
        return
    assert record["terminal_state"] == "SEALED"
    if plant == "drop_every_repository_record":
        # R64-02 (N03): under the 2.0.3 records the gate no longer masks this plant;
        # its rows are evaluated, and the outcomes below were measured from the run.
        rows = record["control_accounting"]
        counts: dict[tuple, int] = {}
        for row in rows:
            condition = row["unresolved_condition"]
            code = None if condition is None else condition["condition_code"]
            key = (row["accounting_state"], row["outcome"], code)
            counts[key] = counts.get(key, 0) + 1
        assert counts == {
            ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 1,
            ("EVALUATED", "PASS", None): 1,
            ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_MISSING"): 15,
            ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
            ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
        }, counts
        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
        fresh = fixture_run.load_fixture(directory)
        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
        # The committed clean package golden is the negative control on both digests.
        golden = PACKAGE_GOLDEN_PATH.read_bytes()
        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
        return
    rows = record["control_accounting"]
    if plant == "drop_the_first_record":
        # R64-02 (N04): under the 2.0.3 records the gate no longer masks this plant;
        # its rows are evaluated, and the outcomes below were measured from the run.
        rows = record["control_accounting"]
        counts: dict[tuple, int] = {}
        for row in rows:
            condition = row["unresolved_condition"]
            code = None if condition is None else condition["condition_code"]
            key = (row["accounting_state"], row["outcome"], code)
            counts[key] = counts.get(key, 0) + 1
        assert counts == {
            ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 6,
            ("EVALUATED", "PASS", None): 9,
            ("EVALUATED", "UNSUPPORTED", "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"): 1,
            ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_MISSING"): 1,
            ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
            ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
        }, counts
        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
        fresh = fixture_run.load_fixture(directory)
        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
        # The committed clean package golden is the negative control on both digests.
        golden = PACKAGE_GOLDEN_PATH.read_bytes()
        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
        return
    assert len(rows) == 21
    if plant == "every_minimum_count_99":
        # R64-02 (N05): under the 2.0.3 records the gate no longer masks this plant;
        # its rows are evaluated, and the outcomes below were measured from the run.
        rows = record["control_accounting"]
        counts: dict[tuple, int] = {}
        for row in rows:
            condition = row["unresolved_condition"]
            code = None if condition is None else condition["condition_code"]
            key = (row["accounting_state"], row["outcome"], code)
            counts[key] = counts.get(key, 0) + 1
        assert counts == {
            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_INSUFFICIENT"): 21,
        }, counts
        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
        fresh = fixture_run.load_fixture(directory)
        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
        # The committed clean package golden is the negative control on both digests.
        golden = PACKAGE_GOLDEN_PATH.read_bytes()
        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
        return
    for row in rows:
        assert row["accounting_state"] == "EVALUATED", row
        condition = row["unresolved_condition"]
        assert type(condition) is dict, row
        assert type(condition["condition_code"]) is str and condition["condition_code"], row
        assert row["outcome"] not in ("PASS", "FAIL"), row
        assert (row["outcome"], condition["condition_code"]) == MASKED_ROW, row
    # R43-16 (CR43-06): the run depends on the plant through both digests; the committed clean
    # package golden is the negative control.
    package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
    corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
    assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
    assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fixture_run.load_fixture(directory))
    assert _plant_effects(package_bytes) == ("package_sha256", "fixture_corpus_sha256"), plant
    assert _plant_effects(PACKAGE_GOLDEN_PATH.read_bytes()) == ()


def test_a_dropped_supplied_class_fails_with_its_demo3_cause(tmp_path: Path) -> None:
    manifest = _clean_manifest()
    manifest["supplied"] = manifest["supplied"][1:]
    directory = _write_plant(tmp_path, "drop_the_first_supplied_entry", manifest)
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, fixture_directory=directory)
    assert envelope["terminal_state"] == "FAILED", envelope
    assert envelope["reason_code"] == "SVC_FIXTURE_ASSEMBLY_REFUSED"
    assert entry.exit_code_of(envelope) == 31
    state = _sealed_state(store_root, repository_root, envelope["run_id"])
    record = state["record"]
    assert record["terminal_state"] == "FAILED"
    assert record["reason_code"] == "SVC_FIXTURE_ASSEMBLY_REFUSED"
    assert record["cause_code"] == "FIXTURE_MANIFEST_UNUSABLE"
    assert record["stopped_at"] == "EVALUATING"
    assert state["package"] is None
    rows = record["control_accounting"]
    assert len(rows) == 21
    for row in rows:
        assert row["accounting_state"] == "NOT_EVALUATED", row
        assert row["reason_code"] == "SVC_FIXTURE_ASSEMBLY_REFUSED", row
        assert row["outcome"] is None, row
        assert row["unresolved_condition"] is None, row


# ---------------------------------------------------------------------------------------------
# D43-04: the copied citation check and the blocked-before-consumption stop
# ---------------------------------------------------------------------------------------------


def test_the_applicability_check_agrees_with_the_launcher_original(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # D63-01: the byte-pinned launcher still wants the v1 triple and refuses the 2.0.3 records.
    assert (
        launcher.resolution.CONFIRMED_EMS_PIN,
        launcher.resolution.EMS_APPLICABILITY_AUTHORITY_PATH,
        launcher.BOUND_AUTHORITY_BLOB,
    ) == (CONFIRMED_EMS_COMMIT, AUTHORITY_PATH, CONFIRMED_AUTHORITY_BLOB)
    assert launcher._citations_bound(_record_set("pinned")) is False
    # The launcher's wanted triple is set, in memory only, to the 2.0.3 triple; the loops below
    # then compare the two citation checks' shape over the same wanted triple.
    monkeypatch.setattr(launcher.resolution, "CONFIRMED_EMS_PIN", APPLICABILITY_EMS_COMMIT)
    monkeypatch.setattr(
        launcher.resolution, "EMS_APPLICABILITY_AUTHORITY_PATH", APPLICABILITY_AUTHORITY_PATH
    )
    monkeypatch.setattr(launcher, "BOUND_AUTHORITY_BLOB", APPLICABILITY_AUTHORITY_BLOB)
    manifest = _bound_manifest()
    for name, (entry_value, launcher_value) in AGREEING_SETS.items():
        records = _record_set(name)
        assert sorted(records) == manifest["control_ids"], name
        assert {record["applicability_source"] for record in records.values()} == {
            "EMS_AUTHORITY"
        }, name
        bound = entry._applicability_bound(records, manifest, CLEAN_DIRECTORY)
        original = launcher._citations_bound(records)
        assert bound == original, name
        assert (bound, original) == (entry_value, launcher_value), name
    assert [name for name, values in AGREEING_SETS.items() if values[0]] == ["pinned"]
    for name, (entry_value, launcher_value) in DIFFERING_SETS.items():
        records = _record_set(name)
        bound = entry._applicability_bound(records, manifest, CLEAN_DIRECTORY)
        original = launcher._citations_bound(records)
        assert (bound, original) == (entry_value, launcher_value), name
        assert bound is False, name


@pytest.mark.parametrize("name", UNBOUND_SETS)
def test_unbound_applicability_is_refused_before_a_run_at_exit_34_writing_nothing(
    tmp_path: Path, name: str
) -> None:
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, applicability_records=_record_set(name))
    assert (envelope["submission"], envelope["run_id"], envelope["terminal_state"]) == (
        None,
        None,
        None,
    ), envelope
    assert envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", envelope
    assert entry.exit_code_of(envelope) == 34
    assert not (store_root / "runs").exists()
    assert _files_under(store_root) == []


# ---------------------------------------------------------------------------------------------
# Plan 63-05 (WSPLIT-01, Q4, D63-01): the profile pin and the applicability authority, each
# checked in its own place, and the committed record that states the split
# ---------------------------------------------------------------------------------------------

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SPLIT_RECORD_PATH: Final[Path] = REPO_ROOT / "docs" / "ems_v2" / "ems_v2_pin_split_record.md"
SPLIT_RULING_LINE: Final[str] = (
    'ruling_q4: "Keep 347364b8, rule the split (Recommended)" '
    "(.planning/v6.5-MILESTONE-START-RULINGS.md, section Q4)"
)
SPLIT_DECISION_LINE: Final[str] = (
    'decision: D63-01 "Pin stays profile; 2.0.3 as constants (Recommended)" (63-CONTEXT.md)'
)
SPLIT_CHECKED_BY_LINE: Final[str] = (
    "profile_pin_checked_by: src/hayes_verify/run_service_request.py stage 1 "
    "_ems_authority_path_ok (authority_path against AUTHORITY_PATH, "
    "SVC_EMS_AUTHORITY_PATH_INVALID) and stage 2 _ems_pin_matches (against "
    "CONFIRMED_EMS_COMMIT, AUTHORITY_PATH, CONFIRMED_AUTHORITY_BLOB, SVC_EMS_PIN_MISMATCH); "
    "never by the citation checks"
)
SPLIT_WORDING_RULING_LINE: Final[str] = (
    'profile_pin_wording_ruling: RV2 "Fix test + record wording (Recommended)" '
    "(63-REVIEW-RULINGS.md, section RV2, CR63-WR-03); profile_pin_checked_by corrected by "
    "plan 63-07"
)
OLD_CHECKED_BY_LINE: Final[str] = (
    "profile_pin_checked_by: src/hayes_verify/run_service_request.py _ems_pin_matches against "
    "CONFIRMED_EMS_COMMIT, AUTHORITY_PATH, CONFIRMED_AUTHORITY_BLOB"
)


def _split_record_lines() -> tuple[str, ...]:
    """The record's required lines, built from the code's constants."""
    return (
        SPLIT_RULING_LINE,
        SPLIT_DECISION_LINE,
        "profile_sha256: " + request_contract.APPROVED_PROFILE_DIGEST,
        f"profile_ems_pin: {CONFIRMED_EMS_COMMIT} {AUTHORITY_PATH} {CONFIRMED_AUTHORITY_BLOB}",
        (
            f"applicability_authority: {APPLICABILITY_EMS_COMMIT} "
            f"{APPLICABILITY_AUTHORITY_PATH} {APPLICABILITY_AUTHORITY_BLOB}"
        ),
        "records_file_sha256: " + entry.PINNED_APPLICABILITY_SHA256,
        (
            "enforced_by: tests/test_run_service_entry_sources.py"
            "::test_each_pin_is_checked_in_its_own_place"
        ),
        SPLIT_CHECKED_BY_LINE,
        SPLIT_WORDING_RULING_LINE,
    )


def _split_record_problems(text: str) -> list[str]:
    problems: list[str] = []
    if "\r" in text:
        problems.append("carriage return in the record")
    lines = text.split("\n")
    for wanted in _split_record_lines():
        count = lines.count(wanted)
        if count != 1:
            problems.append(f"{count} occurrences of: {wanted}")
    return problems


def _v1_citation() -> list[dict[str, str]]:
    return [
        {
            "blob": CONFIRMED_AUTHORITY_BLOB,
            "ems_commit": CONFIRMED_EMS_COMMIT,
            "path": AUTHORITY_PATH,
        }
    ]


def _applicability_pin() -> dict[str, str]:
    return {
        "ems_commit": APPLICABILITY_EMS_COMMIT,
        "authority_path": APPLICABILITY_AUTHORITY_PATH,
        "authority_blob": APPLICABILITY_AUTHORITY_BLOB,
    }


def test_the_pin_split_record_states_the_ruled_split() -> None:
    text = SPLIT_RECORD_PATH.read_bytes().decode("utf-8")
    assert _split_record_problems(text) == []


def test_the_pin_split_record_check_is_load_bearing() -> None:
    text = SPLIT_RECORD_PATH.read_bytes().decode("utf-8")
    assert SPLIT_DECISION_LINE in text
    no_decision = text.replace(SPLIT_DECISION_LINE, SPLIT_DECISION_LINE.replace("D63-01 ", ""))
    assert _split_record_problems(no_decision) != []
    applicability_line = next(
        line for line in text.split("\n") if line.startswith("applicability_authority: ")
    )
    assert APPLICABILITY_AUTHORITY_BLOB in applicability_line
    wrong_blob = text.replace(
        applicability_line,
        applicability_line.replace(APPLICABILITY_AUTHORITY_BLOB, CONFIRMED_AUTHORITY_BLOB),
    )
    assert _split_record_problems(wrong_blob) != []
    no_ruling = "\n".join(line for line in text.split("\n") if line != SPLIT_RULING_LINE)
    assert _split_record_problems(no_ruling) != []
    assert _split_record_problems(text) == []


def test_the_pin_split_record_names_both_pin_checks() -> None:
    """RV2 (CR63-WR-03): the record names both request checks of the profile pin, each pair
    present in its stage's check tuple; the old single-check wording is refused."""
    assert (
        request_contract.SVC_EMS_AUTHORITY_PATH_INVALID, "_ems_authority_path_ok"
    ) in request_contract._REQUEST_CHECKS
    assert (
        request_contract.SVC_EMS_PIN_MISMATCH, "_ems_pin_matches"
    ) in request_contract._PROFILE_CHECKS
    text = SPLIT_RECORD_PATH.read_bytes().decode("utf-8")
    assert text.split("\n").count(SPLIT_CHECKED_BY_LINE) == 1
    old_wording = text.replace(SPLIT_CHECKED_BY_LINE, OLD_CHECKED_BY_LINE)
    assert _split_record_problems(old_wording) != []
    no_wording_ruling = "\n".join(
        line for line in text.split("\n") if line != SPLIT_WORDING_RULING_LINE
    )
    assert _split_record_problems(no_wording_ruling) != []
    assert _split_record_problems(text) == []


def test_each_pin_is_checked_in_its_own_place() -> None:
    """WSPLIT-01 (Q4, D63-01; corrected by RV2, CR63-WR-03): the request's profile pin is checked
    by stage 1 `_ems_authority_path_ok` (run_service_request.py:184-186,
    SVC_EMS_AUTHORITY_PATH_INVALID) and by stage 2 `_ems_pin_matches` (SVC_EMS_PIN_MISMATCH),
    never by the citation checks; the applicability authority is checked only by the records'
    citation checks (SVC_APPLICABILITY_NOT_BOUND, `_pinned_records_bound`). The manifest's pin is
    not read by the applicability check. Each request check is disarmed alone and both together,
    and the applicability check alone, in memory, and restored."""
    request_v1 = copy.deepcopy(VALID_REQUEST)
    request_v2 = copy.deepcopy(VALID_REQUEST)
    request_v2["ems_authority_pin"] = _applicability_pin()
    records_203 = copy.deepcopy(PINNED_RECORDS)
    records_v1 = copy.deepcopy(PINNED_RECORDS)
    for record in records_v1.values():
        record["applicability_rule_citations"] = _v1_citation()
    manifest = _bound_manifest()
    manifest_v2pin = copy.deepcopy(manifest)
    manifest_v2pin["ems_authority_pin"] = _applicability_pin()
    assert manifest_v2pin != manifest
    path_invalid = request_contract.SVC_EMS_AUTHORITY_PATH_INVALID
    pin_mismatch = request_contract.SVC_EMS_PIN_MISMATCH

    def input_refusal(records: dict, bound_manifest: dict) -> str | None:
        return entry._first_refusal(entry._INPUT_CHECKS, records, bound_manifest, CLEAN_DIRECTORY)

    assert request_contract.check_request(request_v1) is None
    assert request_contract.check_request(request_v2) == path_invalid
    assert request_contract.check_profile_and_control_set(request_v1) is None
    assert request_contract.check_profile_and_control_set(request_v2) == pin_mismatch
    for bound_manifest in (manifest, manifest_v2pin):
        assert input_refusal(records_203, bound_manifest) is None
        assert input_refusal(records_v1, bound_manifest) == "SVC_APPLICABILITY_NOT_BOUND"
    assert entry._pinned_records_bound(chain.record_bytes(records_203)) is True
    assert entry._pinned_records_bound(chain.record_bytes(records_v1)) is False
    # Leg S1: the stage 1 path check disarmed; only stage 1 flips.
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(request_contract, "_ems_authority_path_ok", lambda *_arguments: True)
        assert request_contract.check_request(request_v2) is None
        assert request_contract.check_profile_and_control_set(request_v2) == pin_mismatch
        assert input_refusal(records_v1, manifest) == "SVC_APPLICABILITY_NOT_BOUND"
    assert request_contract.check_request(request_v2) == path_invalid
    # Leg A: the stage 2 profile pin check disarmed; only stage 2 flips.
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(request_contract, "_ems_pin_matches", lambda *_arguments: True)
        assert request_contract.check_profile_and_control_set(request_v2) is None
        assert request_contract.check_request(request_v2) == path_invalid
        assert input_refusal(records_v1, manifest) == "SVC_APPLICABILITY_NOT_BOUND"
    assert request_contract.check_profile_and_control_set(request_v2) == pin_mismatch
    # Leg S1+A: both request checks disarmed; both stages accept, the input check still refuses.
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(request_contract, "_ems_authority_path_ok", lambda *_arguments: True)
        patch.setattr(request_contract, "_ems_pin_matches", lambda *_arguments: True)
        assert request_contract.check_request(request_v2) is None
        assert request_contract.check_profile_and_control_set(request_v2) is None
        assert input_refusal(records_v1, manifest) == "SVC_APPLICABILITY_NOT_BOUND"
    assert request_contract.check_request(request_v2) == path_invalid
    assert request_contract.check_profile_and_control_set(request_v2) == pin_mismatch
    # Leg B: the applicability check disarmed; only the input check flips.
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(entry, "_applicability_bound", lambda *_arguments: True)
        assert input_refusal(records_v1, manifest) is None
        assert request_contract.check_request(request_v2) == path_invalid
        assert request_contract.check_profile_and_control_set(request_v2) == pin_mismatch
    assert input_refusal(records_v1, manifest) == "SVC_APPLICABILITY_NOT_BOUND"
