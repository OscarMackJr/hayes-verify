"""Phase 43 plan 05, missing sources through the run and the applicability-check agreement.

* R43-02 (i) / D43-13 / TERM-03 / SC3: each missing-source plant of the pre-registered ground
  truth is run through `run()`. The run is SEALED with 21 EVALUATED rows; every row carries a
  named unresolved condition and no row is PASS or FAIL. Under real (pinned) authority every
  control stops at the applicability gate, so every row is UNSUPPORTED / EVALUATOR_NOT_INVOKED.
  That masking is pinned here on purpose: a later EMS re-pin turns this test red (T-43-13). The
  named EVIDENCE_* conditions are proven on the pure builder by plan 43-02's R43-02 (ii) test.
* R43-02 (iii): a dropped supplied class is FAILED with the demo3 cause FIXTURE_MANIFEST_UNUSABLE
  and 21 NOT_EVALUATED rows (T-43-39).
* D43-04 / T-43-07b: the entry's copied citation check agrees with the launcher's original
  `_citations_bound` on planted record sets, and its two extra conditions (the manifest's control
  set and the package kind) are declared and asserted. Unbound records BLOCK before consumption.

Every plant is a copy of the committed clean corpus, changed in memory and written under
`tmp_path`; every store is a fresh fake repository under `tmp_path` (`_case`). Expected codes are
literals.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_entry_sources.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import pytest
from demo3_applicability_seam import seam_applicability_records
from demo3_fixture_run_corpus import CLEAN_DIRECTORY, canonical_bytes
from test_run_service_authorization import VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_entry import HAYES_COMMIT, PINNED_RECORDS, _case, _run, _sealed_state

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.fixture_package_launcher as launcher
import hayes_verify.run_service_entry as entry
from hayes_verify import run_service_chain as chain

MISSING_SOURCE_PLANTS: Final[tuple[str, ...]] = (
    "drop_every_repository_record",
    "drop_every_platform_record",
    "drop_the_first_record",
    "every_minimum_count_99",
)
MASKED_ROW: Final[tuple[str, str]] = ("UNSUPPORTED", "EVALUATOR_NOT_INVOKED")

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
def test_a_missing_source_through_the_run_is_a_named_condition_never_pass_or_fail(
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
    assert record["terminal_state"] == "SEALED"
    rows = record["control_accounting"]
    assert len(rows) == 21
    for row in rows:
        assert row["accounting_state"] == "EVALUATED", row
        condition = row["unresolved_condition"]
        assert type(condition) is dict, row
        assert type(condition["condition_code"]) is str and condition["condition_code"], row
        assert row["outcome"] not in ("PASS", "FAIL"), row
        assert (row["outcome"], condition["condition_code"]) == MASKED_ROW, row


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


def test_the_applicability_check_agrees_with_the_launcher_original() -> None:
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
def test_unbound_applicability_is_blocked_before_consumption(tmp_path: Path, name: str) -> None:
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, applicability_records=_record_set(name))
    assert envelope["terminal_state"] == "BLOCKED", envelope
    assert envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND"
    assert entry.exit_code_of(envelope) == 30
    state = _sealed_state(store_root, repository_root, envelope["run_id"])
    assert state["record"]["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND"
    assert state["record"]["stopped_at"] == "AUTHORIZED"
    assert state["names"][-1] == "0004-BLOCKED.json"
    entered = [json.loads(data)["entered_state"] for _name, data in state["events"]]
    assert "CONSUMED" not in entered
    assert not any("CONSUMED" in event_name for event_name in state["names"])
