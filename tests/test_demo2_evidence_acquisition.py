"""ACQ-05 / SC3 tests: the six-class orchestrator.

Every seam here is a zero-argument stub built in the test; a real `SuppliedArtifactSeam` is used
only where the seam's own refusal is the thing under test. Nothing here is a developer ruling.
"""

from __future__ import annotations

import ast
import copy
import enum
import hashlib
import json
import re
from pathlib import Path

import demo3_schema_checks
import pytest
import test_aa4_launcher_purity
from test_aa4_launcher_purity import ALLOWED_IMPORTS, FIRST_PARTY, assert_pure, import_closure

import hayes_verify.demo1a_contracts as contracts
import hayes_verify.demo1a_profile_conditions as conditions
import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo2_supplied_artifact_seam as seam

REPO_ROOT = Path(__file__).resolve().parent.parent
MODULE_PATH = REPO_ROOT / "src" / "hayes_verify" / "demo2_evidence_acquisition.py"

CLASSES = acquisition.SIX_EVIDENCE_SOURCE_CLASSES
KWARG_BY_CLASS = {
    "EMS_REPOSITORY_EVIDENCE": "repository_evidence_provider",
    "EMS_PLATFORM_EVIDENCE": "platform_evidence_provider",
    "EMS_SERVICE_EVIDENCE": "service_evidence_provider",
    "EMS_ORGANIZATIONAL_EVIDENCE": "organizational_evidence_provider",
    "EMS_APPLICATION_EVIDENCE": "application_evidence_provider",
    "EMS_EMS_EVIDENCE": "ems_evidence_provider",
}
SUPPLIED = acquisition.SUPPLIED_EVIDENCE_SOURCE_CLASSES
COMMIT = "a" * 40


def _record(cls: str, n: int, **overrides) -> dict:
    record = {
        "evidence_record_id": f"EV-{n:04d}",
        "evidence_source_class": cls,
        "source": f"fixture:synthetic/{cls.lower()}/{n}",
        "acquisition_method": "FIXTURE_SUPPLIED_ARTIFACT",
        "recorded_at_utc": "2026-10-05T00:00:00Z",
        "content_sha256": hashlib.sha256(f"{cls}-{n}".encode()).hexdigest(),
    }
    record.update(overrides)
    return record


_DESIGN_SLOT_BY_CLASS = {
    "EMS_SERVICE_EVIDENCE": "S030_DR_TEST_RECORD",
    "EMS_ORGANIZATIONAL_EVIDENCE": "S052_ATTRIBUTION_RECORD",
    "EMS_APPLICATION_EVIDENCE": "S062_SCHEMA_INVENTORY",
    "EMS_EMS_EVIDENCE": "S075_EMS_SCAN_RECORD",
}


def _supplied_envelope(cls: str, held, **overrides) -> dict:
    envelope = {
        "evidence_source_class": cls,
        "slot_id": _DESIGN_SLOT_BY_CLASS[cls],
        "acquisition_form": "SUPPLIED_DIGEST_BOUND_ARTIFACT",
        "records": tuple(held),
        "unreadable_items": (),
        "read_error": None,
        "refused": None,
        "refusal_reasons": (),
        "checks": (),
        "provenance": {
            "issuer": "FIXTURE_SYNTHETIC",
            "supplied_by": "fixture author",
            "original_locator": "tests/fixtures/demo2/x",
        },
        "disclosure": {
            "catalog_evidence_authority": "Alpha evidence",
            "scope_registry_evidence_authority": "Alpha evidence",
            "catalog_scope": "ALPHA",
            "scope_registry_scope": "ALPHA",
            "evidence_authority_agreement": "AGREE",
            "premise_codes": (),
        },
    }
    envelope.update(overrides)
    return envelope


def _plain_envelope(held, **overrides) -> dict:
    envelope = {
        "records": tuple(held),
        "missing_paths": (),
        "read_error": None,
        "commit_sha": COMMIT,
    }
    envelope.update(overrides)
    return envelope


def _stub_seam(value: object):
    def _seam() -> object:
        return value

    return _seam


def _raising_seam():
    def _seam() -> dict:
        raise RuntimeError("the degraded seam could not answer")

    return _seam


def _profile() -> dict:
    return {
        "controls": [
            {"control_id": f"EMS-CTRL-{index:03d}", "evidence_source_classes": [cls]}
            for index, cls in enumerate(CLASSES, start=1)
        ]
    }


def _target(**overrides) -> dict:
    target = {"refusal": None, "repository_name": "owner/repo", "commit_sha": COMMIT}
    target.update(overrides)
    return target


def _minimum_counts(**overrides) -> dict:
    counts = dict.fromkeys(CLASSES, 1)
    counts.update(overrides)
    return counts


def _default_envelope(cls: str, index: int) -> dict:
    record = _record(cls, index * 10 + 1)
    if cls in SUPPLIED:
        return _supplied_envelope(cls, (record,))
    if cls == "EMS_REPOSITORY_EVIDENCE":
        return _plain_envelope((record,))
    return {"records": (record,), "read_error": None}


def _seams_with(**overrides) -> dict:
    """The nine keyword arguments with every class ACQUIRED, the named ones replaced. A name that
    is not an argument is rejected so a typo cannot leave a driver measuring nothing."""
    arguments: dict = {
        "profile_provider": _stub_seam(_profile()),
        "target_provider": _stub_seam(_target()),
        "minimum_counts": _minimum_counts(),
    }
    for index, cls in enumerate(CLASSES, start=1):
        arguments[KWARG_BY_CLASS[cls]] = _stub_seam(_default_envelope(cls, index))
    unknown = sorted(set(overrides) - set(arguments))
    assert not unknown, unknown
    arguments.update(overrides)
    return arguments


def _with_class_envelope(cls: str, envelope: object) -> dict:
    return _seams_with(**{KWARG_BY_CLASS[cls]: _stub_seam(envelope)})


def _statuses(result: dict) -> dict:
    return {cls: entry["status"] for cls, entry in result["classes"].items()}


BASELINE = _statuses(acquisition.acquire_six_class_evidence(**_seams_with()))


def test_the_baseline_acquires_every_class() -> None:
    assert BASELINE == dict.fromkeys(CLASSES, "ACQUIRED")
    result = acquisition.acquire_six_class_evidence(**_seams_with())
    assert result["run"]["state"] == "RUN_ACCEPTED"
    assert acquisition.observation_binding_problems(result) == []


# ---------------------------------------------------------------------------------------------
# Unavailable, incomplete, missing
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("cls", CLASSES)
def test_a_seam_that_raises_is_source_unavailable_not_missing(cls: str) -> None:
    result = acquisition.acquire_six_class_evidence(
        **_seams_with(**{KWARG_BY_CLASS[cls]: _raising_seam()})
    )
    entry = result["classes"][cls]
    assert entry["status"] == "SOURCE_UNAVAILABLE"
    assert entry["status"] != "EVIDENCE_MISSING"
    assert entry["source_failure"] == "SOURCE_FAILURE_SEAM_RAISED"
    assert entry["records"] == () and entry["observations"] == ()


def test_a_seam_that_answers_with_a_non_mapping_or_a_read_error_is_source_unavailable() -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    for bad in ([], None, "text", 3):
        entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, bad))[
            "classes"
        ][cls]
        assert entry["status"] == "SOURCE_UNAVAILABLE"
        assert entry["source_failure"] == "SOURCE_FAILURE_ANSWER_NOT_A_MAPPING"
    errored = _supplied_envelope(cls, (), read_error="could not read")
    entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, errored))[
        "classes"
    ][cls]
    assert entry["status"] == "SOURCE_UNAVAILABLE"
    assert entry["source_failure"] == "SOURCE_FAILURE_READ_ERROR"
    malformed = [
        _supplied_envelope(cls, (), records=None),
        _supplied_envelope(cls, (), records="abc"),
        _supplied_envelope(cls, (), unreadable_items=("",)),
        _supplied_envelope(cls, (), unreadable_items="abc"),
        _supplied_envelope(cls, (), unreadable_items=(3,)),
    ]
    for envelope in malformed:
        entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, envelope))[
            "classes"
        ][cls]
        assert entry["status"] == "SOURCE_UNAVAILABLE", envelope
        assert entry["source_failure"] == "SOURCE_FAILURE_ENVELOPE_MALFORMED"


def test_an_unreadable_declared_item_is_incomplete_not_missing() -> None:
    repo = "EMS_REPOSITORY_EVIDENCE"
    supplied = "EMS_SERVICE_EVIDENCE"
    cases = [
        (repo, _plain_envelope((), missing_paths=("docs/a.md",)), 0),
        (repo, _plain_envelope((_record(repo, 11),), missing_paths=("docs/a.md",)), 1),
        (supplied, _supplied_envelope(supplied, (), unreadable_items=("slot-a",)), 0),
        (
            supplied,
            _supplied_envelope(supplied, (_record(supplied, 31),), unreadable_items=("slot-a",)),
            1,
        ),
    ]
    for cls, envelope, kept in cases:
        entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, envelope))[
            "classes"
        ][cls]
        assert entry["status"] == "ACQUISITION_INCOMPLETE", (cls, kept)
        assert len(entry["records"]) == kept
        assert len(entry["observations"]) == kept
        assert entry["unreadable_items"] != ()


def test_fewer_records_than_the_minimum_count_is_incomplete() -> None:
    cls = "EMS_APPLICATION_EVIDENCE"
    result = acquisition.acquire_six_class_evidence(
        **_seams_with(minimum_counts=_minimum_counts(**{cls: 2}))
    )
    entry = result["classes"][cls]
    assert entry["status"] == "ACQUISITION_INCOMPLETE"
    assert len(entry["records"]) == 1
    assert entry["minimum_count"] == 2
    assert {c: s for c, s in _statuses(result).items() if c != cls} == {
        c: s for c, s in BASELINE.items() if c != cls
    }


def test_a_clean_empty_answer_is_evidence_missing() -> None:
    for cls in CLASSES:
        envelope = (
            _supplied_envelope(cls, ())
            if cls in SUPPLIED
            else _plain_envelope((), commit_sha=COMMIT)
        )
        entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, envelope))[
            "classes"
        ][cls]
        assert entry["status"] == "EVIDENCE_MISSING", cls
        assert entry["source_failure"] is None
        assert entry["records"] == ()


def test_unavailable_incomplete_and_missing_are_pairwise_distinct() -> None:
    cls = "EMS_SERVICE_EVIDENCE"

    def status_of(seam_or_envelope: object, *, raises: bool = False) -> str:
        provider = _raising_seam() if raises else _stub_seam(seam_or_envelope)
        arguments = _seams_with(**{KWARG_BY_CLASS[cls]: provider})
        result = acquisition.acquire_six_class_evidence(**arguments)
        return result["classes"][cls]["status"]

    unavailable = status_of(None, raises=True)
    incomplete = status_of(_supplied_envelope(cls, (), unreadable_items=("x",)))
    missing = status_of(_supplied_envelope(cls, ()))
    assert (unavailable, incomplete, missing) == (
        "SOURCE_UNAVAILABLE",
        "ACQUISITION_INCOMPLETE",
        "EVIDENCE_MISSING",
    )
    assert len({unavailable, incomplete, missing}) == 3


# ---------------------------------------------------------------------------------------------
# Class isolation and the run chain
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("cls", [c for c in CLASSES if c != "EMS_ORGANIZATIONAL_EVIDENCE"])
def test_a_wrong_class_record_refuses_only_its_own_class(cls: str) -> None:
    stamped = "EMS_ORGANIZATIONAL_EVIDENCE"
    index = CLASSES.index(cls) + 1
    wrong = _record(stamped, index * 10 + 5)
    if cls in SUPPLIED:
        envelope = _supplied_envelope(cls, (wrong,))
    elif cls == "EMS_REPOSITORY_EVIDENCE":
        envelope = _plain_envelope((wrong,))
    else:
        envelope = {"records": (wrong,), "read_error": None}
    result = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, envelope))
    entry = result["classes"][cls]
    assert entry["status"] == "EVIDENCE_WRONG_CLASS"
    assert entry["records"] == () and entry["observations"] == ()
    assert {c: s for c, s in _statuses(result).items() if c != cls} == {
        c: s for c, s in BASELINE.items() if c != cls
    }
    # The class is never remapped: no returned record carries the requested class either.
    for other_cls, other in result["classes"].items():
        for record in other["records"]:
            assert record["evidence_source_class"] == other_cls


def test_one_unavailable_class_never_hides_another() -> None:
    for cls in CLASSES:
        result = acquisition.acquire_six_class_evidence(
            **_seams_with(**{KWARG_BY_CLASS[cls]: _raising_seam()})
        )
        statuses = _statuses(result)
        assert statuses[cls] == "SOURCE_UNAVAILABLE"
        assert {c: s for c, s in statuses.items() if c != cls} == dict.fromkeys(
            [c for c in CLASSES if c != cls], "ACQUIRED"
        )


def test_a_run_structural_failure_refuses_the_whole_run() -> None:
    cases = [
        ("EVIDENCE_TARGET_NOT_RESOLVED", {"target_provider": _stub_seam(_target(refusal="X"))}),
        ("EVIDENCE_TARGET_NOT_RESOLVED", {"target_provider": _raising_seam()}),
        ("EVIDENCE_TARGET_NOT_RESOLVED", {"target_provider": _stub_seam(_target(commit_sha=""))}),
        ("EVIDENCE_PROFILE_UNUSABLE", {"profile_provider": _stub_seam({"controls": []})}),
        ("EVIDENCE_PROFILE_UNUSABLE", {"profile_provider": _raising_seam()}),
        ("EVIDENCE_PROFILE_UNUSABLE", {"profile_provider": _stub_seam([])}),
        ("EVIDENCE_MINIMUM_COUNTS_UNUSABLE", {"minimum_counts": None}),
        ("EVIDENCE_MINIMUM_COUNTS_UNUSABLE", {"minimum_counts": {"EMS_SERVICE_EVIDENCE": 1}}),
        (
            "EVIDENCE_MINIMUM_COUNTS_UNUSABLE",
            {"minimum_counts": _minimum_counts(**{CLASSES[0]: True})},
        ),
        (
            "EVIDENCE_MINIMUM_COUNTS_UNUSABLE",
            {"minimum_counts": _minimum_counts(**{CLASSES[0]: 0})},
        ),
        (
            "EVIDENCE_MINIMUM_COUNTS_UNUSABLE",
            {"minimum_counts": _minimum_counts(**{CLASSES[0]: "1"})},
        ),
        (
            "EVIDENCE_MINIMUM_COUNTS_UNUSABLE",
            {"minimum_counts": {**_minimum_counts(), "EXTRA_CLASS": 1}},
        ),
    ]
    for code, overrides in cases:
        result = acquisition.acquire_six_class_evidence(**_seams_with(**overrides))
        assert result["run"]["state"] == "RUN_REFUSED", code
        assert result["run"]["primary_reason"] == code
        for cls, entry in result["classes"].items():
            assert entry["status"] == "CLASS_NOT_WALKED_RUN_REFUSED", (code, cls)
            assert entry["records"] == () and entry["observations"] == ()


# ---------------------------------------------------------------------------------------------
# Per-class refusals
# ---------------------------------------------------------------------------------------------


def _real_service_seam(**overrides):
    data = b"\xff\x00 synthetic service artifact"
    row = {
        "catalog_evidence_authority": "Service evidence",
        "scope_registry_evidence_authority": "Service evidence",
        "catalog_scope": "SERVICE",
        "scope_registry_scope": "SERVICE",
    }
    arguments = {
        "evidence_source_class": "EMS_SERVICE_EVIDENCE",
        "slot_id": "S030_DR_TEST_RECORD",
        "artifact_bytes": data,
        "supplied_digest": hashlib.sha256(data).hexdigest(),
        "provenance": {
            "issuer": "FIXTURE_SYNTHETIC",
            "supplied_by": "fixture author",
            "original_locator": "tests/fixtures/demo2/x",
        },
        "evidence_record_id": "EV-0301",
        "recorded_at_utc": "2026-10-05T00:00:00Z",
        "source": "fixture:synthetic/service",
        "ems_facts": row,
        "premise_codes": (),
    }
    arguments.update(overrides)
    return seam.SuppliedArtifactSeam(**arguments)


def test_a_seam_refusal_is_carried_and_not_read_as_missing() -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    wrong = hashlib.sha256(b"something else").hexdigest()
    result = acquisition.acquire_six_class_evidence(
        **_seams_with(service_evidence_provider=_real_service_seam(supplied_digest=wrong))
    )
    entry = result["classes"][cls]
    assert entry["status"] == "EVIDENCE_ARTIFACT_REFUSED"
    assert entry["status"] != "EVIDENCE_MISSING"
    assert entry["seam_refusal"] == "SUPPLIED_ARTIFACT_DIGEST_MISMATCH"
    assert entry["records"] == ()
    # A refusal that is not a code is marked, not trusted.
    odd = _supplied_envelope(cls, (), refused="not a code")
    entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, odd))["classes"][
        cls
    ]
    assert entry["status"] == "EVIDENCE_ARTIFACT_REFUSED"
    assert entry["seam_refusal"] == "SEAM_REFUSAL_NOT_A_CODE"


def test_a_real_seam_artifact_is_acquired_with_its_metadata() -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    result = acquisition.acquire_six_class_evidence(
        **_seams_with(service_evidence_provider=_real_service_seam())
    )
    entry = result["classes"][cls]
    assert entry["status"] == "ACQUIRED"
    assert entry["slot_id"] == "S030_DR_TEST_RECORD"
    assert entry["provenance"]["issuer"] == "FIXTURE_SYNTHETIC"
    assert entry["disclosure"]["evidence_authority_agreement"] == "AGREE"
    assert entry["seam_refusal"] is None
    assert acquisition.observation_binding_problems(result) == []


def _malformed_cases() -> list[tuple[str, dict]]:
    cls = "EMS_SERVICE_EVIDENCE"
    good = _record(cls, 301)
    without = {k: v for k, v in good.items() if k != "content_sha256"}
    return [
        ("missing field", without),
        ("extra field", dict(good, note="x")),
        ("bad id", dict(good, evidence_record_id="EV-30")),
        ("id letters", dict(good, evidence_record_id="EV-30A1")),
        ("class lower", dict(good, evidence_source_class="ems_service_evidence")),
        ("class short", dict(good, evidence_source_class="EM")),
        ("class digit first", dict(good, evidence_source_class="1MS_SERVICE_EVIDENCE")),
        ("method lower", dict(good, acquisition_method="fixture_supplied")),
        ("source space", dict(good, source="fixture:a b")),
        ("source too long", dict(good, source="fixture:" + "a" * 400)),
        ("source control", dict(good, source="fixture:a\x01b")),
        ("source newline", dict(good, source="fixture:ab\n")),
        ("timestamp", dict(good, recorded_at_utc="2026-10-05T00:00:00+00:00")),
        ("sha upper", dict(good, content_sha256="A" * 64)),
        ("sha short", dict(good, content_sha256="a" * 63)),
        ("not a dict", "record"),
    ]


@pytest.mark.parametrize(("label", "record"), _malformed_cases())
def test_a_malformed_record_is_refused_in_every_frozen_way(label: str, record: object) -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    envelope = _supplied_envelope(cls, (record,))
    entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, envelope))[
        "classes"
    ][cls]
    assert entry["status"] in ("EVIDENCE_RECORD_MALFORMED", "EVIDENCE_RECORD_NOT_FIXTURE_MARKED")
    if label != "not a dict":
        assert entry["status"] == "EVIDENCE_RECORD_MALFORMED", label
    assert entry["records"] == ()


def test_a_non_fixture_source_is_refused_before_the_shape() -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    for source in ("https://example.invalid/x", "fixture:", "FIXTURE:abc"):
        envelope = _supplied_envelope(cls, (_record(cls, 301, source=source),))
        entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, envelope))[
            "classes"
        ][cls]
        assert entry["status"] == "EVIDENCE_RECORD_NOT_FIXTURE_MARKED", source


def test_a_cross_class_record_id_collision_refuses_both_classes() -> None:
    service, organizational = "EMS_SERVICE_EVIDENCE", "EMS_ORGANIZATIONAL_EVIDENCE"
    result = acquisition.acquire_six_class_evidence(
        **_seams_with(
            service_evidence_provider=_stub_seam(
                _supplied_envelope(service, (_record(service, 777),))
            ),
            organizational_evidence_provider=_stub_seam(
                _supplied_envelope(organizational, (_record(organizational, 777),))
            ),
        )
    )
    statuses = _statuses(result)
    assert statuses[service] == statuses[organizational] == "EVIDENCE_RECORD_ID_NOT_UNIQUE"
    others = [c for c in CLASSES if c not in (service, organizational)]
    assert {c: statuses[c] for c in others} == dict.fromkeys(others, "ACQUIRED")
    # A repeat inside one class is refused as well.
    twin = _supplied_envelope(service, (_record(service, 41), _record(service, 41)))
    entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(service, twin))[
        "classes"
    ][service]
    assert entry["status"] == "EVIDENCE_RECORD_ID_NOT_UNIQUE"


def test_supplied_metadata_must_be_well_formed() -> None:
    cls = "EMS_ORGANIZATIONAL_EVIDENCE"
    record = _record(cls, 41)
    good = _supplied_envelope(cls, (record,))
    broken = [
        dict(good, slot_id=""),
        dict(good, slot_id="lower"),
        dict(good, disclosure=None),
        dict(good, disclosure={**good["disclosure"], "evidence_authority_agreement": "MAYBE"}),
        dict(good, disclosure={**good["disclosure"], "premise_codes": "abc"}),
        dict(good, disclosure={**good["disclosure"], "catalog_scope": None}),
        dict(good, provenance=None),
        dict(good, provenance={**good["provenance"], "issuer": "VENDOR"}),
        dict(good, provenance={**good["provenance"], "supplied_by": " "}),
        dict(good, provenance={**good["provenance"], "extra": "x"}),
    ]
    for envelope in broken:
        entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, envelope))[
            "classes"
        ][cls]
        assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED", envelope
        assert entry["slot_id"] is None and entry["provenance"] is None
    # The repository class carries none of the three.
    repo = "EMS_REPOSITORY_EVIDENCE"
    stray = _plain_envelope((_record(repo, 11),), slot_id="S_X")
    entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(repo, stray))["classes"][
        repo
    ]
    assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"


def test_the_repository_commit_must_equal_the_contracted_commit() -> None:
    repo = "EMS_REPOSITORY_EVIDENCE"
    records = (_record(repo, 11),)
    for envelope in (
        _plain_envelope(records, commit_sha="b" * 40),
        _plain_envelope(records, commit_sha=None),
        {"records": records, "read_error": None},
    ):
        result = acquisition.acquire_six_class_evidence(**_with_class_envelope(repo, envelope))
        assert result["classes"][repo]["status"] == "EVIDENCE_REPOSITORY_COMMIT_MISMATCH"
        assert result["classes"][repo]["records"] == ()
    # Another class never needs a commit.
    assert BASELINE["EMS_PLATFORM_EVIDENCE"] == "ACQUIRED"


# ---------------------------------------------------------------------------------------------
# Observations, calls, shape
# ---------------------------------------------------------------------------------------------


def test_every_kept_record_has_a_digest_bound_observation_reference() -> None:
    result = acquisition.acquire_six_class_evidence(**_seams_with())
    assert acquisition.observation_binding_problems(result) == []
    for entry in result["classes"].values():
        assert len(entry["observations"]) == len(entry["records"]) == 1
        observation = entry["observations"][0]
        assert observation["observation_kind"] == "OPAQUE_DIGEST_REFERENCE"
        assert observation["evidence_record_id"] == entry["records"][0]["evidence_record_id"]
        assert observation["content_sha256"] == entry["records"][0]["content_sha256"]
    tampered = copy.deepcopy(result)
    tampered["classes"][CLASSES[2]]["observations"][0]["content_sha256"] = "0" * 64
    assert acquisition.observation_binding_problems(tampered) != []
    dropped = copy.deepcopy(result)
    dropped["classes"][CLASSES[3]]["observations"] = ()
    assert acquisition.observation_binding_problems(dropped) != []
    duplicated = copy.deepcopy(result)
    first, second = CLASSES[2], CLASSES[3]
    shared = duplicated["classes"][first]["records"][0]["evidence_record_id"]
    duplicated["classes"][second]["records"][0]["evidence_record_id"] = shared
    duplicated["classes"][second]["observations"][0]["evidence_record_id"] = shared
    assert acquisition.observation_binding_problems(duplicated) != []
    for junk in (None, [], {"classes": None}, {"classes": {"X": 3}}):
        assert acquisition.observation_binding_problems(junk) != []


def test_the_seams_are_each_called_exactly_once() -> None:
    counts: dict[str, int] = {}

    def counting(name: str, inner):
        def _seam() -> object:
            counts[name] = counts.get(name, 0) + 1
            return inner()

        return _seam

    arguments = _seams_with()
    wrapped = {
        name: (counting(name, value) if callable(value) else value)
        for name, value in arguments.items()
    }
    acquisition.acquire_six_class_evidence(**wrapped)
    assert counts == {name: 1 for name in arguments if name != "minimum_counts"}
    assert len(counts) == 8
    # A refused run still calls every seam once.
    counts.clear()
    refused = _seams_with(target_provider=_stub_seam(_target(refusal="X")))
    wrapped = {
        name: (counting(name, value) if callable(value) else value)
        for name, value in refused.items()
    }
    acquisition.acquire_six_class_evidence(**wrapped)
    assert counts == {name: 1 for name in refused if name != "minimum_counts"}


def test_the_acquisition_never_raises_when_a_seam_raises() -> None:
    arguments = {name: _raising_seam() for name in _seams_with() if name != "minimum_counts"}
    result = acquisition.acquire_six_class_evidence(minimum_counts=_minimum_counts(), **arguments)
    assert result["run"]["state"] == "RUN_REFUSED"
    assert set(result["classes"]) == set(CLASSES)
    # A seam returning junk never raises either.
    junk = {name: _stub_seam(object()) for name in arguments}
    acquisition.acquire_six_class_evidence(minimum_counts=_minimum_counts(), **junk)


def test_the_result_has_exactly_the_contract_keys() -> None:
    class_keys = {
        "evidence_source_class",
        "status",
        "primary_reason",
        "reasons",
        "checks",
        "records",
        "observations",
        "unreadable_items",
        "source_failure",
        "seam_refusal",
        "slot_id",
        "provenance",
        "disclosure",
        "minimum_count",
    }
    accepted = acquisition.acquire_six_class_evidence(**_seams_with())
    refused = acquisition.acquire_six_class_evidence(
        **_seams_with(target_provider=_stub_seam(_target(refusal="X")))
    )
    for result in (accepted, refused):
        assert set(result) == {"module", "schema_version", "mode", "run", "classes"}
        assert set(result["run"]) == {"state", "primary_reason", "reasons", "checks"}
        assert tuple(result["classes"]) == CLASSES
        for cls, entry in result["classes"].items():
            assert set(entry) == class_keys
            assert entry["evidence_source_class"] == cls
            assert tuple(entry["records"] and entry["records"][0]) in (
                (),
                acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS,
            )
    assert accepted["module"] == "demo2_evidence_acquisition"
    assert accepted["mode"] == "FIXTURES_ONLY"
    entry = refused["classes"][CLASSES[0]]
    assert entry["minimum_count"] is None and entry["checks"] == ()


# ---------------------------------------------------------------------------------------------
# Declared vocabulary and purity
# ---------------------------------------------------------------------------------------------


def test_the_declared_demo2_codes_are_derived_from_the_enforced_chains() -> None:
    run_codes = (
        "EVIDENCE_TARGET_NOT_RESOLVED",
        "EVIDENCE_PROFILE_UNUSABLE",
        "EVIDENCE_MINIMUM_COUNTS_UNUSABLE",
    )
    class_codes = (
        "SOURCE_UNAVAILABLE",
        "EVIDENCE_ARTIFACT_REFUSED",
        "EVIDENCE_RECORD_NOT_FIXTURE_MARKED",
        "EVIDENCE_RECORD_MALFORMED",
        "EVIDENCE_WRONG_CLASS",
        "EVIDENCE_RECORD_ID_NOT_UNIQUE",
        "EVIDENCE_SUPPLIED_METADATA_MALFORMED",
        "EVIDENCE_REPOSITORY_COMMIT_MISMATCH",
        "ACQUISITION_INCOMPLETE",
        "EVIDENCE_MISSING",
    )
    assert acquisition.RUN_REFUSAL_CODES == tuple(c for c, _p in acquisition._RUN_CHECKS)
    assert acquisition.RUN_REFUSAL_CODES == run_codes
    assert acquisition.CLASS_REFUSAL_CODES == tuple(c for c, _p in acquisition._CLASS_CHECKS)
    assert acquisition.CLASS_REFUSAL_CODES == class_codes
    for code, predicate in (*acquisition._RUN_CHECKS, *acquisition._CLASS_CHECKS):
        assert getattr(acquisition, code) == code
        assert callable(getattr(acquisition, predicate))
    assert acquisition.CLASS_STATUSES == (
        ("ACQUIRED",) + class_codes + ("CLASS_NOT_WALKED_RUN_REFUSED",)
    )
    for name in (
        "ACQUIRED",
        "CLASS_NOT_WALKED_RUN_REFUSED",
        "RUN_ACCEPTED",
        "RUN_REFUSED",
        "SEAM_REFUSAL_NOT_A_CODE",
        *acquisition.SOURCE_FAILURE_KINDS,
    ):
        assert getattr(acquisition, name) == name
    assert len(acquisition.SOURCE_FAILURE_KINDS) == 4


def test_the_six_classes_equal_the_profile_vocabulary() -> None:
    assert set(acquisition.SIX_EVIDENCE_SOURCE_CLASSES) == set(
        conditions.EVIDENCE_SOURCE_CLASS_BY_EMS_TEXT.values()
    )
    assert len(acquisition.SIX_EVIDENCE_SOURCE_CLASSES) == 6
    assert acquisition.SUPPLIED_EVIDENCE_SOURCE_CLASSES == seam.SUPPLIED_EVIDENCE_SOURCE_CLASSES
    assert acquisition.SUPPLIED_ISSUERS == seam.ISSUERS
    assert acquisition.SUPPLIED_PROVENANCE_FIELDS == seam.PROVENANCE_FIELDS
    assert acquisition.AGREE == seam.AGREE and acquisition.DISAGREE == seam.DISAGREE
    assert acquisition.FIXTURE_SOURCE_PREFIX == seam.FIXTURE_SOURCE_PREFIX
    assert acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS == seam.EVIDENCE_RECORD_FIELDS


def test_no_status_or_code_equals_a_control_outcome() -> None:
    vocabulary = {
        *acquisition.CLASS_STATUSES,
        *acquisition.RUN_REFUSAL_CODES,
        *acquisition.SOURCE_FAILURE_KINDS,
        acquisition.RUN_ACCEPTED,
        acquisition.RUN_REFUSED,
        acquisition.SEAM_REFUSAL_NOT_A_CODE,
        acquisition.OBSERVATION_KIND_OPAQUE_DIGEST_REFERENCE,
    }
    assert not vocabulary & set(contracts.CONTROL_OUTCOMES)


def test_the_orchestrator_import_closure_is_allowlisted() -> None:
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})
    assert FIRST_PARTY == "hayes_verify"
    assert_pure(MODULE_PATH, "hayes_verify.demo2_evidence_acquisition")
    tops, dynamic = import_closure(MODULE_PATH, "hayes_verify.demo2_evidence_acquisition")
    assert tops == {"__future__", "typing"}
    assert dynamic == []
    assert import_closure is test_aa4_launcher_purity.import_closure


# ---------------------------------------------------------------------------------------------
# 35-06 Task 1 (R35-G1): structural values, empty-class provenance, refusal reasons
# ---------------------------------------------------------------------------------------------

_STRUCTURAL_LABELS = (
    ("edge-leading", " x"),
    ("edge-trailing", "x "),
    ("embedded-newline", "a\nb"),
    ("embedded-tab", "a\tb"),
    ("trailing-newline", "x\n"),
    ("nul", "a\x00b"),
)


def _service_entry(envelope: object) -> dict:
    cls = "EMS_SERVICE_EVIDENCE"
    result = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, envelope))
    return result["classes"][cls]


@pytest.mark.parametrize(
    ("field", "value"),
    [
        pytest.param(field, value, id=f"{field}-{label}")
        for field in ("supplied_by", "original_locator")
        for label, value in _STRUCTURAL_LABELS
    ],
)
def test_provenance_that_is_not_structural_is_refused(field: str, value: str) -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    provenance = dict(_supplied_envelope(cls, ())["provenance"], **{field: value})
    entry = _service_entry(_supplied_envelope(cls, (_record(cls, 31),), provenance=provenance))
    assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
    assert entry["provenance"] is None
    assert entry["records"] == ()


def test_provenance_on_an_empty_class_is_none_or_sound() -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    junk = {"issuer": "VENDOR", "x": 1}
    entry = _service_entry(_supplied_envelope(cls, (), provenance=junk))
    assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
    assert entry["provenance"] is None
    entry = _service_entry(_supplied_envelope(cls, (), provenance=None))
    assert entry["status"] == "EVIDENCE_MISSING"
    errored = _supplied_envelope(cls, (), provenance=junk, read_error="X")
    entry = _service_entry(errored)
    assert entry["status"] == "SOURCE_UNAVAILABLE"
    assert entry["provenance"] is None
    sound = _supplied_envelope(cls, ())["provenance"]
    entry = _service_entry(_supplied_envelope(cls, (), provenance=dict(sound, supplied_by=" x")))
    assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"


def test_a_declared_item_that_is_not_structural_is_source_unavailable() -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    for item in (" x", "x ", "a\nb", "x\n", "a\x00b"):
        entry = _service_entry(_supplied_envelope(cls, (), unreadable_items=(item,)))
        assert entry["status"] == "SOURCE_UNAVAILABLE", repr(item)
        assert entry["source_failure"] == "SOURCE_FAILURE_ENVELOPE_MALFORMED"
        assert entry["unreadable_items"] != ()
        assert all(acquisition._value_is_structural(x) for x in entry["unreadable_items"])
    repo = "EMS_REPOSITORY_EVIDENCE"
    envelope = _plain_envelope((), missing_paths=(" docs/a.md",))
    entry = acquisition.acquire_six_class_evidence(**_with_class_envelope(repo, envelope))[
        "classes"
    ][repo]
    assert entry["status"] == "SOURCE_UNAVAILABLE"
    assert entry["source_failure"] == "SOURCE_FAILURE_ENVELOPE_MALFORMED"
    assert entry["unreadable_items"] == ("' docs/a.md'",)
    assert _service_entry(_supplied_envelope(cls, (), unreadable_items=(" x",)))[
        "unreadable_items"
    ] == ("' x'",)
    errored = _supplied_envelope(cls, (), read_error="X", unreadable_items=("",))
    entry = _service_entry(errored)
    assert entry["source_failure"] == "SOURCE_FAILURE_READ_ERROR"
    assert entry["unreadable_items"] == ("''",)


def test_refusal_reasons_without_a_refusal_are_refused() -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    reasons = ("SUPPLIED_ARTIFACT_DIGEST_MISMATCH",)
    held = (_record(cls, 31),)
    entry = _service_entry(_supplied_envelope(cls, held, refusal_reasons=reasons))
    assert entry["status"] == "EVIDENCE_ARTIFACT_REFUSED"
    assert entry["records"] == ()
    entry = _service_entry(_supplied_envelope(cls, (), refusal_reasons=reasons))
    assert entry["status"] == "EVIDENCE_ARTIFACT_REFUSED"
    assert entry["status"] != "EVIDENCE_MISSING"
    for bad in ("x", None):
        entry = _service_entry(_supplied_envelope(cls, held, refusal_reasons=bad))
        assert entry["status"] == "EVIDENCE_ARTIFACT_REFUSED", repr(bad)
    entry = _service_entry(_supplied_envelope(cls, held, refusal_reasons=()))
    assert entry["status"] == "ACQUIRED"
    assert BASELINE["EMS_PLATFORM_EVIDENCE"] == "ACQUIRED"


_STRUCTURAL_CORPUS = (
    "x",
    "a b",
    "ok-value",
    "a\u2028b",
    "Organizational evidence",
    "tests/fixtures/demo2/x",
    "",
    " ",
    "\t",
    " x",
    "x ",
    "a\tb",
    "a\nb",
    "x\n",
    "a\rb",
    "a\x00b",
    "a\x1cb",
    "x\x7f",
    "\u00a0x",
    "x\u00a0",
    "\u0085",
    "\x1c",
    "x\x0b",
)


def test_the_structural_predicates_equal_the_contract_pattern() -> None:
    schema_path = REPO_ROOT / "docs" / "demo3" / "ACQUISITION_OUTPUT.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    control_pattern = schema["$defs"]["no_control_characters"]["not"]["pattern"]

    def contract(text: str) -> bool:
        structural = re.search(demo3_schema_checks.STRUCTURAL_PATTERN, text) is not None
        return structural and re.search(control_pattern, text) is None

    assert len(_STRUCTURAL_CORPUS) == 23
    for text in _STRUCTURAL_CORPUS:
        answer = contract(text)
        assert seam._value_is_structural(text) is answer, repr(text)
        assert acquisition._value_is_structural(text) is answer, repr(text)
    accepted = [text for text in _STRUCTURAL_CORPUS if contract(text)]
    assert accepted == list(_STRUCTURAL_CORPUS[:6])
    assert re.search(demo3_schema_checks.STRUCTURAL_PATTERN, "x\n")


# ---------------------------------------------------------------------------------------------
# 35-06 Task 2 (R35-G1): slot, disclosure, premise, agreement and supplied form
# ---------------------------------------------------------------------------------------------

_DESIGN_RECORD_ROW_BY_CLASS = {
    "EMS_SERVICE_EVIDENCE": "EMS-CTRL-030",
    "EMS_ORGANIZATIONAL_EVIDENCE": "EMS-CTRL-052",
    "EMS_APPLICATION_EVIDENCE": "EMS-CTRL-062",
    "EMS_EMS_EVIDENCE": "EMS-CTRL-075",
}


def _supplied_entry(cls: str, envelope: object) -> dict:
    result = acquisition.acquire_six_class_evidence(**_with_class_envelope(cls, envelope))
    return result["classes"][cls]


def _good_supplied(cls: str, **overrides) -> dict:
    own_default = (CLASSES.index(cls) + 1) * 10 + 1
    return _supplied_envelope(cls, (_record(cls, own_default),), **overrides)


@pytest.mark.parametrize("cls", SUPPLIED)
def test_a_slot_other_than_the_design_slot_is_refused(cls: str) -> None:
    own = _DESIGN_SLOT_BY_CLASS[cls]
    others = [slot for other, slot in _DESIGN_SLOT_BY_CLASS.items() if other != cls]
    assert len(others) == 3 and own not in others
    for wrong in (*others, "S_SYNTHETIC_SLOT"):
        entry = _supplied_entry(cls, _good_supplied(cls, slot_id=wrong))
        assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED", wrong
        assert entry["slot_id"] is None
    assert _supplied_entry(cls, _good_supplied(cls))["status"] == "ACQUIRED"
    if cls == "EMS_SERVICE_EVIDENCE":
        refusing = _real_service_seam(slot_id="S075_EMS_SCAN_RECORD")
        entry = _supplied_entry(cls, refusing())
        assert entry["status"] == "EVIDENCE_ARTIFACT_REFUSED"
        assert entry["seam_refusal"] == "SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED"


_DISCLOSURE_PAIRS = {
    "authority": ("catalog_evidence_authority", "scope_registry_evidence_authority"),
    "scope": ("catalog_scope", "scope_registry_scope"),
}
_DISCLOSURE_VALUES = (
    ("over-cap", {"authority": "A" * 24, "scope": "A" * 13}),
    ("empty", {"authority": "", "scope": ""}),
    ("edge-space", {"authority": " A", "scope": " A"}),
    ("embedded-newline", {"authority": "A\nB", "scope": "A\nB"}),
    ("trailing-newline", {"authority": "A\n", "scope": "A\n"}),
    ("nul", {"authority": "A\x00B", "scope": "A\x00B"}),
)


@pytest.mark.parametrize(
    ("pair", "value"),
    [
        pytest.param(pair, values[pair], id=f"{pair}-{label}")
        for pair in _DISCLOSURE_PAIRS
        for label, values in _DISCLOSURE_VALUES
    ],
)
def test_a_disclosure_value_outside_the_contract_is_refused(pair: str, value: str) -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    left, right = _DISCLOSURE_PAIRS[pair]
    disclosure = dict(_good_supplied(cls)["disclosure"], **{left: value, right: value})
    entry = _supplied_entry(cls, _good_supplied(cls, disclosure=disclosure))
    assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
    assert entry["disclosure"] is None


def test_the_disclosure_caps_are_the_contract_caps() -> None:
    schema_path = REPO_ROOT / "docs" / "demo3" / "ACQUISITION_OUTPUT.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    for cls in SUPPLIED:
        node = schema["properties"]["classes"]["properties"][cls]["properties"]["disclosure"]
        fields = node["anyOf"][1]["properties"]
        for name in ("catalog_evidence_authority", "scope_registry_evidence_authority"):
            assert fields[name]["maxLength"] == acquisition._AUTHORITY_VALUE_MAX_LENGTH == 23
            assert fields[name]["minLength"] == 1
        for name in ("catalog_scope", "scope_registry_scope"):
            assert fields[name]["maxLength"] == acquisition._SCOPE_VALUE_MAX_LENGTH == 12
            assert fields[name]["minLength"] == 1
    cls = "EMS_SERVICE_EVIDENCE"
    at_cap = {
        "catalog_evidence_authority": "Organizational evidence",
        "scope_registry_evidence_authority": "Organizational evidence",
        "catalog_scope": "ORGANIZATION",
        "scope_registry_scope": "ORGANIZATION",
    }
    disclosure = dict(_good_supplied(cls)["disclosure"], **at_cap)
    assert _supplied_entry(cls, _good_supplied(cls, disclosure=disclosure))["status"] == "ACQUIRED"
    over_cap = {
        "catalog_evidence_authority": "Service evidence",
        "scope_registry_evidence_authority": "Service evidence",
        "catalog_scope": "ORGANIZATIONAL_UNIT",
        "scope_registry_scope": "ORGANIZATIONAL_UNIT",
    }
    real = _real_service_seam(ems_facts=over_cap)
    envelope = real()
    assert envelope["refused"] is None
    assert _supplied_entry(cls, envelope)["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
    lower = _real_service_seam(premise_codes=("lower",))()
    assert lower["refused"] is None
    assert _supplied_entry(cls, lower)["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"


@pytest.mark.parametrize(
    "code",
    [
        pytest.param("lower", id="lower"),
        pytest.param("", id="empty"),
        pytest.param("A B", id="space"),
        pytest.param("A\n", id="trailing-newline"),
        pytest.param("1ABC", id="digit-first"),
        pytest.param(3, id="non-string"),
    ],
)
def test_a_premise_code_outside_the_code_shape_is_refused(code: object) -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    disclosure = dict(_good_supplied(cls)["disclosure"], premise_codes=(code,))
    entry = _supplied_entry(cls, _good_supplied(cls, disclosure=disclosure))
    assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
    ok = dict(_good_supplied(cls)["disclosure"], premise_codes=("A_1", "B"))
    assert _supplied_entry(cls, _good_supplied(cls, disclosure=ok))["status"] == "ACQUIRED"


def test_an_agreement_that_contradicts_its_values_is_refused() -> None:
    cls = "EMS_SERVICE_EVIDENCE"
    base = _good_supplied(cls)["disclosure"]
    differing = dict(
        base,
        catalog_evidence_authority="Organizational evidence",
        scope_registry_evidence_authority="Service evidence",
    )
    assert differing["evidence_authority_agreement"] == "AGREE"
    entry = _supplied_entry(cls, _good_supplied(cls, disclosure=differing))
    assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
    equal_but_disagree = dict(base, evidence_authority_agreement="DISAGREE")
    entry = _supplied_entry(cls, _good_supplied(cls, disclosure=equal_but_disagree))
    assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
    honest = dict(differing, evidence_authority_agreement="DISAGREE")
    assert _supplied_entry(cls, _good_supplied(cls, disclosure=honest))["status"] == "ACQUIRED"
    assert _supplied_entry(cls, _good_supplied(cls))["status"] == "ACQUIRED"


@pytest.mark.parametrize("cls", SUPPLIED)
def test_an_envelope_that_is_not_the_supplied_form_is_refused(cls: str) -> None:
    other = next(candidate for candidate in SUPPLIED if candidate != cls)
    broken = [_good_supplied(cls, acquisition_form="LIVE_API_PULL")]
    missing_form = _good_supplied(cls)
    del missing_form["acquisition_form"]
    broken.append(missing_form)
    broken.append(_good_supplied(cls, evidence_source_class=other))
    for envelope in broken:
        entry = _supplied_entry(cls, envelope)
        assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED", envelope.keys()
        assert entry["slot_id"] is None
        assert entry["provenance"] is None
        assert entry["disclosure"] is None
    assert _supplied_entry(cls, _good_supplied(cls))["status"] == "ACQUIRED"


def test_the_restated_slot_and_form_bindings_equal_their_sources() -> None:
    record_path = REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json"
    rows = {row["control_id"]: row for row in json.loads(record_path.read_text("utf-8"))["rows"]}
    from_record = {
        cls: rows[row_id]["slots"][0]["slot_id"]
        for cls, row_id in _DESIGN_RECORD_ROW_BY_CLASS.items()
    }
    assert all(len(rows[row_id]["slots"]) == 1 for row_id in _DESIGN_RECORD_ROW_BY_CLASS.values())
    assert acquisition.SUPPLIED_SLOT_ID_BY_CLASS == seam.SLOT_ID_BY_CLASS
    assert seam.SLOT_ID_BY_CLASS == _DESIGN_SLOT_BY_CLASS == from_record
    assert acquisition.SUPPLIED_ARTIFACT_FORM == seam.SUPPLIED_ARTIFACT_FORM
    assert len(acquisition.SUPPLIED_SLOT_ID_BY_CLASS) == 4
    assert set(acquisition.SUPPLIED_SLOT_ID_BY_CLASS) == set(
        acquisition.SUPPLIED_EVIDENCE_SOURCE_CLASSES
    )


# ---------------------------------------------------------------------------------------------
# 35-06 Task 3 (R35-G2): record-id uniqueness counts only record-keeping classes
# ---------------------------------------------------------------------------------------------

_PLATFORM = "EMS_PLATFORM_EVIDENCE"
_REPOSITORY = "EMS_REPOSITORY_EVIDENCE"
_SERVICE = "EMS_SERVICE_EVIDENCE"


def _platform_with_the_repository_id(**fields) -> dict:
    envelope = {"records": (_record(_PLATFORM, 11),), "read_error": None}
    envelope.update(fields)
    return envelope


def _dropping_cases() -> list:
    reason = "SUPPLIED_ARTIFACT_DIGEST_MISMATCH"
    return [
        pytest.param(
            _PLATFORM,
            _platform_with_the_repository_id(read_error="X"),
            "SOURCE_UNAVAILABLE",
            "ACQUIRED",
            id="unavailable",
        ),
        pytest.param(
            _PLATFORM,
            {"records": (_record(_PLATFORM, 11, source="live:x"),), "read_error": None},
            "EVIDENCE_RECORD_NOT_FIXTURE_MARKED",
            "ACQUIRED",
            id="not-fixture-marked",
        ),
        pytest.param(
            _PLATFORM,
            {"records": (_record(_PLATFORM, 11, content_sha256="XYZ"),), "read_error": None},
            "EVIDENCE_RECORD_MALFORMED",
            "ACQUIRED",
            id="malformed",
        ),
        pytest.param(
            _PLATFORM,
            {"records": (_record(_SERVICE, 11),), "read_error": None},
            "EVIDENCE_WRONG_CLASS",
            "ACQUIRED",
            id="wrong-class",
        ),
        pytest.param(
            _SERVICE,
            _supplied_envelope(_SERVICE, (_record(_SERVICE, 11),), refused=reason),
            "EVIDENCE_ARTIFACT_REFUSED",
            "ACQUIRED",
            id="artifact-refused",
        ),
        pytest.param(
            _PLATFORM,
            _platform_with_the_repository_id(slot_id="S_X"),
            "EVIDENCE_RECORD_ID_NOT_UNIQUE",
            "ACQUIRED",
            id="metadata-malformed",
        ),
        pytest.param(
            _PLATFORM,
            _platform_with_the_repository_id(unreadable_items=("x",)),
            "EVIDENCE_RECORD_ID_NOT_UNIQUE",
            "EVIDENCE_RECORD_ID_NOT_UNIQUE",
            id="incomplete-keeper",
        ),
        pytest.param(
            _PLATFORM,
            {
                "records": (_record(_PLATFORM, 21), _record(_PLATFORM, 21), _record(_PLATFORM, 11)),
                "read_error": None,
            },
            "EVIDENCE_RECORD_ID_NOT_UNIQUE",
            "ACQUIRED",
            id="internal-duplicate",
        ),
    ]


@pytest.mark.parametrize(("affected", "envelope", "status", "repository"), _dropping_cases())
def test_a_class_that_drops_its_records_never_refuses_another_by_record_id(
    affected: str, envelope: dict, status: str, repository: str
) -> None:
    result = acquisition.acquire_six_class_evidence(**_with_class_envelope(affected, envelope))
    statuses = _statuses(result)
    assert statuses[affected] == status
    assert statuses[_REPOSITORY] == repository
    named = {affected, _REPOSITORY}
    assert {c: s for c, s in statuses.items() if c not in named} == dict.fromkeys(
        [c for c in CLASSES if c not in named], "ACQUIRED"
    )
    # A class that dropped its records never leaks them into the output.
    if status != "ACQUIRED":
        assert result["classes"][affected]["records"] == ()


# ---------------------------------------------------------------------------------------------
# 35-08 Task 1 (R35-G4, CR35R2-W1): a class whose only defect is an internal duplicate id
# ---------------------------------------------------------------------------------------------


def _internal_duplicate_envelope(cls: str) -> dict:
    """`cls` answers its own default record twice and a record carrying another class's default
    id (11, or 21 when `cls` is the repository)."""
    index = CLASSES.index(cls) + 1
    own = index * 10 + 1
    colliding = 21 if cls == _REPOSITORY else 11
    held = (_record(cls, own), _record(cls, own), _record(cls, colliding))
    if cls in SUPPLIED:
        return _supplied_envelope(cls, held)
    if cls == _REPOSITORY:
        return _plain_envelope(held)
    return {"records": held, "read_error": None}


@pytest.mark.parametrize("cls", CLASSES)
def test_an_internal_duplicate_never_refuses_another_class(cls: str) -> None:
    result = acquisition.acquire_six_class_evidence(
        **_with_class_envelope(cls, _internal_duplicate_envelope(cls))
    )
    statuses = _statuses(result)
    assert statuses[cls] == "EVIDENCE_RECORD_ID_NOT_UNIQUE"
    assert result["classes"][cls]["records"] == ()
    others = {c: s for c, s in statuses.items() if c != cls}
    assert others == dict.fromkeys(others, "ACQUIRED")


# ---------------------------------------------------------------------------------------------
# 35-08 Task 2 (R35-G4, CR35R2-W2, D35-10): no seam answer makes the acquisition raise
# ---------------------------------------------------------------------------------------------


def _boom(*_args, **_kwargs):
    raise RuntimeError("a hostile seam value was asked for something")


class _RaisingRepr:
    __repr__ = _boom


class _HostileStr(str):
    __getitem__ = __iter__ = __len__ = __eq__ = __ne__ = __hash__ = __repr__ = __str__ = _boom


class _RaisingClassAttribute:
    @property
    def __class__(self):
        raise RuntimeError("a hostile seam value was asked for its class")

    __repr__ = _boom


class _RaisingEq:
    __eq__ = __ne__ = __hash__ = __repr__ = _boom


class _HostileDict(dict):
    get = __getitem__ = __iter__ = keys = items = values = __contains__ = __len__ = _boom


class _HostileList(list):
    __iter__ = __len__ = __getitem__ = _boom


def _hostile_metaclass_instance() -> object:
    """An instance of a class whose metaclass makes `__name__` and `__eq__` raise. Built inside the
    function: a module-level class with a hostile metaclass is left out of pytest's collection walk
    on purpose."""

    class _Meta(type):
        @property
        def __name__(cls):
            raise RuntimeError("a hostile metaclass was asked for its name")

        __eq__ = _boom
        __hash__ = type.__hash__

    class _Victim(metaclass=_Meta):
        pass

    return _Victim()


def _deeply_nested_list(depth: int) -> list:
    nested: list = []
    for _ in range(depth):
        nested = [nested]
    return nested


def _self_referential_list() -> list:
    looped: list = []
    looped.append(looped)
    return looped


# id -> (item builder, expected carried tuple). Every hostile value is built by a zero-argument
# builder, never at import time.
_HOSTILE_DECLARED_ITEMS = {
    "raising-repr": (_RaisingRepr, ("<_RaisingRepr>",)),
    "hostile-str-subclass": (lambda: _HostileStr(" x"), ("' x'",)),
    "deep-nesting": (lambda: _deeply_nested_list(100_000), ("<list>",)),
    "self-referential": (_self_referential_list, ("<list>",)),
    "raising-class-attribute": (_RaisingClassAttribute, ("<_RaisingClassAttribute>",)),
    "hostile-metaclass": (_hostile_metaclass_instance, ("<unnamed>",)),
}


def _service_envelope_with(**fields) -> dict:
    return _supplied_envelope(_SERVICE, (_record(_SERVICE, 31),), **fields)


def _provenance_supplied_by_hostile_str() -> dict:
    provenance = dict(_service_envelope_with()["provenance"])
    provenance["supplied_by"] = _HostileStr("fixture author")
    return _service_envelope_with(provenance=provenance)


def _disclosure_with(**fields) -> dict:
    return dict(_service_envelope_with()["disclosure"], **fields)


# id -> (seam keyword, answer builder, affected class or None, expected status, expected
# source_failure). `None` as the affected class means every class is expected ACQUIRED.
_HOSTILE_SEAM_ANSWERS = {
    "dict-subclass-envelope": (
        KWARG_BY_CLASS[_SERVICE],
        lambda: _HostileDict(_default_envelope(_SERVICE, 3)),
        _SERVICE, "ACQUIRED", None,
    ),
    "list-subclass-records": (
        KWARG_BY_CLASS[_SERVICE],
        lambda: _supplied_envelope(
            _SERVICE, (), records=_HostileList([_record(_SERVICE, 31)])
        ),
        _SERVICE, "ACQUIRED", None,
    ),
    "str-subclass-provenance": (
        KWARG_BY_CLASS[_SERVICE], _provenance_supplied_by_hostile_str,
        _SERVICE, "ACQUIRED", None,
    ),
    "raising-eq-form": (
        KWARG_BY_CLASS[_SERVICE],
        lambda: _service_envelope_with(acquisition_form=_RaisingEq()),
        _SERVICE, "EVIDENCE_SUPPLIED_METADATA_MALFORMED", None,
    ),
    "raising-eq-agreement": (
        KWARG_BY_CLASS[_SERVICE],
        lambda: _service_envelope_with(
            disclosure=_disclosure_with(evidence_authority_agreement=_RaisingEq())
        ),
        _SERVICE, "EVIDENCE_SUPPLIED_METADATA_MALFORMED", None,
    ),
    "raising-eq-record-field": (
        KWARG_BY_CLASS[_PLATFORM],
        lambda: {
            "records": (_record(_PLATFORM, 21, evidence_source_class=_RaisingEq()),),
            "read_error": None,
        },
        _PLATFORM, "EVIDENCE_RECORD_MALFORMED", None,
    ),
    "raising-class-answer": (
        KWARG_BY_CLASS[_SERVICE], _RaisingClassAttribute,
        _SERVICE, "SOURCE_UNAVAILABLE", "SOURCE_FAILURE_ANSWER_NOT_A_MAPPING",
    ),
    "hostile-metaclass-answer": (
        KWARG_BY_CLASS[_SERVICE], _hostile_metaclass_instance,
        _SERVICE, "SOURCE_UNAVAILABLE", "SOURCE_FAILURE_ANSWER_NOT_A_MAPPING",
    ),
    "hostile-target-answer": (
        "target_provider", lambda: _HostileDict(_target()), None, "ACQUIRED", None,
    ),
}


def _hostile_item_result(name: str) -> dict:
    item = _HOSTILE_DECLARED_ITEMS[name][0]()
    envelope = _service_envelope_with(unreadable_items=(item,))
    return acquisition.acquire_six_class_evidence(**_with_class_envelope(_SERVICE, envelope))


def _hostile_answer_result(name: str) -> dict:
    keyword, builder, _affected, _status, _failure = _HOSTILE_SEAM_ANSWERS[name]
    return acquisition.acquire_six_class_evidence(**_seams_with(**{keyword: _stub_seam(builder())}))


@pytest.mark.parametrize("name", list(_HOSTILE_DECLARED_ITEMS))
def test_a_hostile_declared_item_never_makes_the_acquisition_raise(name: str) -> None:
    result = _hostile_item_result(name)
    entry = result["classes"][_SERVICE]
    assert entry["status"] == "SOURCE_UNAVAILABLE"
    assert entry["source_failure"] == "SOURCE_FAILURE_ENVELOPE_MALFORMED"
    assert entry["unreadable_items"] == _HOSTILE_DECLARED_ITEMS[name][1]
    others = {c: s for c, s in _statuses(result).items() if c != _SERVICE}
    assert others == dict.fromkeys(others, "ACQUIRED")
    assert json.dumps(result)


@pytest.mark.parametrize("name", list(_HOSTILE_SEAM_ANSWERS))
def test_a_hostile_seam_answer_never_makes_the_acquisition_raise(name: str) -> None:
    _keyword, _builder, affected, status, failure = _HOSTILE_SEAM_ANSWERS[name]
    result = _hostile_answer_result(name)
    assert result["run"]["state"] == "RUN_ACCEPTED"
    statuses = _statuses(result)
    if affected is None:
        assert statuses == dict.fromkeys(CLASSES, "ACQUIRED")
    else:
        assert statuses[affected] == status
        assert result["classes"][affected]["source_failure"] == failure
        others = {c: s for c, s in statuses.items() if c != affected}
        assert others == dict.fromkeys(others, "ACQUIRED")
    if name == "str-subclass-provenance":
        carried = result["classes"][_SERVICE]["provenance"]["supplied_by"]
        assert carried == "fixture author"
        assert type(carried) is str
    assert json.dumps(result)


_RAW_VALUE_RENDERERS = {"repr", "str", "ascii", "format"}
_BOUNDARY_FUNCTIONS = {"_call_seam", "_plain", "_plain_key", "_carried_item", "_type_name_of"}


def _raw_value_call_problems(source: str) -> list[str]:
    """Calls that would run a method of a raw seam value: a renderer called by name anywhere, an
    `isinstance` inside a boundary function, and a `_call_seam` that never calls `_plain`."""
    problems: list[str] = []
    calls_plain = False
    for node in ast.walk(ast.parse(source)):
        renderer = (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in _RAW_VALUE_RENDERERS
        )
        if renderer:
            problems.append(f"line {node.lineno}: {node.func.id} called by name")
        if isinstance(node, ast.FunctionDef) and node.name in _BOUNDARY_FUNCTIONS:
            for inner in ast.walk(node):
                if isinstance(inner, ast.Call) and isinstance(inner.func, ast.Name):
                    if inner.func.id == "isinstance":
                        problems.append(f"line {inner.lineno}: isinstance in {node.name}")
                    if node.name == "_call_seam" and inner.func.id == "_plain":
                        calls_plain = True
    if not calls_plain:
        problems.append("_call_seam holds no call to _plain")
    return problems


def test_the_orchestrator_never_calls_a_method_of_a_raw_seam_answer() -> None:
    text = MODULE_PATH.read_text(encoding="utf-8")
    assert _raw_value_call_problems(text) == []
    planted = text + "\n\ndef _planted(item):\n    return repr(item)\n"
    assert _raw_value_call_problems(planted) != []


# ---------------------------------------------------------------------------------------------
# 35-10 (R35-G6, CR35R3-W1, D35-10): the boundary copy is bounded in work and inside the guard
# ---------------------------------------------------------------------------------------------


def _shared_list_dag(levels: int) -> list:
    """`["v"]` wrapped `levels` times as `[x, x]`: `levels + 1` containers, 2**levels paths."""
    node: list = ["v"]
    for _ in range(levels):
        node = [node, node]
    return node


def _shared_dict_dag(levels: int) -> dict:
    node: dict = {"leaf": "v"}
    for _ in range(levels):
        node = {"a": node, "b": node}
    return node


def _list_holding_itself_twice() -> list:
    looped: list = []
    looped.append(looped)
    looped.append(looped)
    return looped


def _envelope_holding_itself() -> dict:
    envelope = _service_envelope_with()
    envelope["annex"] = envelope
    return envelope


def _nested_value(depth: int) -> object:
    value: object = "v"
    for _ in range(depth):
        value = [value]
    return value


class _CopyWorkExceeded(Exception):
    """Raised by the counting wrapper once the boundary copy exceeds its work ceiling."""


_COPY_CALL_CEILING = 5_000


def _counted_acquisition(arguments: dict) -> tuple[dict, int]:
    """Run the acquisition with `acquisition._plain` replaced by a counting wrapper that sees every
    recursive call, and return the result and the number of `_plain` calls."""
    saved = acquisition._plain
    calls = [0]

    def _counting(value, *rest):
        calls[0] += 1
        if calls[0] > _COPY_CALL_CEILING:
            raise _CopyWorkExceeded(calls[0])
        return saved(value, *rest)

    acquisition._plain = _counting
    try:
        result = acquisition.acquire_six_class_evidence(**arguments)
    finally:
        acquisition._plain = saved
    return result, calls[0]


# id -> (arguments builder, affected class or None, expected status, expected source_failure,
# expected unreadable_items or None). Every class not named is expected ACQUIRED.
_SHARED_SEAM_ANSWERS = {
    "shared-dag-ignored-key": (
        lambda: _with_class_envelope(
            _SERVICE, _service_envelope_with(annex=_shared_list_dag(60))
        ),
        None, "ACQUIRED", None, None,
    ),
    "shared-dag-declared-item": (
        lambda: _with_class_envelope(
            _SERVICE, _service_envelope_with(unreadable_items=(_shared_list_dag(60),))
        ),
        _SERVICE, "SOURCE_UNAVAILABLE", "SOURCE_FAILURE_ENVELOPE_MALFORMED", ("<list>",),
    ),
    "shared-dag-records": (
        lambda: _with_class_envelope(
            _PLATFORM, {"records": _shared_list_dag(60), "read_error": None}
        ),
        _PLATFORM, "EVIDENCE_RECORD_NOT_FIXTURE_MARKED", None, (),
    ),
    "shared-dict-dag": (
        lambda: _with_class_envelope(
            _SERVICE, _service_envelope_with(annex=_shared_dict_dag(60))
        ),
        None, "ACQUIRED", None, None,
    ),
    "cyclic-list-twice": (
        lambda: _with_class_envelope(
            _SERVICE, _service_envelope_with(annex=_list_holding_itself_twice())
        ),
        None, "ACQUIRED", None, None,
    ),
    "cyclic-envelope": (
        lambda: _with_class_envelope(_SERVICE, _envelope_holding_itself()),
        None, "ACQUIRED", None, None,
    ),
    "shared-dag-target": (
        lambda: _seams_with(
            target_provider=_stub_seam(dict(_target(), annex=_shared_list_dag(60)))
        ),
        None, "ACQUIRED", None, None,
    ),
    "shared-dag-profile": (
        lambda: _seams_with(
            profile_provider=_stub_seam(dict(_profile(), annex=_shared_list_dag(60)))
        ),
        None, "ACQUIRED", None, None,
    ),
}


def _shared_answer_result(name: str) -> tuple[dict, int]:
    return _counted_acquisition(_SHARED_SEAM_ANSWERS[name][0]())


@pytest.mark.parametrize("name", list(_SHARED_SEAM_ANSWERS))
def test_a_shared_or_cyclic_seam_answer_is_copied_in_bounded_work(name: str) -> None:
    _builder, affected, status, failure, items = _SHARED_SEAM_ANSWERS[name]
    result, count = _shared_answer_result(name)
    # The lower bound proves the wrapper sees the recursion: the DAGs alone hold 61 containers.
    assert 61 <= count <= _COPY_CALL_CEILING
    assert result["run"]["state"] == "RUN_ACCEPTED"
    statuses = _statuses(result)
    if affected is None:
        assert statuses == dict.fromkeys(CLASSES, "ACQUIRED")
    else:
        assert statuses[affected] == status
        assert result["classes"][affected]["source_failure"] == failure
        if items is not None:
            assert result["classes"][affected]["unreadable_items"] == items
        others = {c: s for c, s in statuses.items() if c != affected}
        assert others == dict.fromkeys(others, "ACQUIRED")
    assert json.dumps(result)


# id -> (seam keyword, answer builder, exception type, expected run primary or None, affected
# class or None).
_COPY_FAILURES = {
    "memory-error-service": (
        KWARG_BY_CLASS[_SERVICE], lambda: _default_envelope(_SERVICE, 3),
        MemoryError, None, _SERVICE,
    ),
    "recursion-error-service": (
        KWARG_BY_CLASS[_SERVICE], lambda: _default_envelope(_SERVICE, 3),
        RecursionError, None, _SERVICE,
    ),
    "memory-error-repository": (
        KWARG_BY_CLASS[_REPOSITORY], lambda: _default_envelope(_REPOSITORY, 1),
        MemoryError, None, _REPOSITORY,
    ),
    "memory-error-profile": (
        "profile_provider", _profile, MemoryError, "EVIDENCE_PROFILE_UNUSABLE", None,
    ),
    "memory-error-target": (
        "target_provider", _target, MemoryError, "EVIDENCE_TARGET_NOT_RESOLVED", None,
    ),
}


def _copy_failure_result(name: str) -> dict:
    """Run the acquisition with the one seam's answer making the boundary copy raise."""
    keyword, builder, exception_type, _primary, _affected = _COPY_FAILURES[name]
    answer = builder()
    saved = acquisition._plain

    def _failing(value, *rest):
        if value is answer:
            raise exception_type("the boundary copy failed")
        return saved(value, *rest)

    acquisition._plain = _failing
    try:
        arguments = _seams_with(**{keyword: _stub_seam(answer)})
        return acquisition.acquire_six_class_evidence(**arguments)
    finally:
        acquisition._plain = saved


@pytest.mark.parametrize("name", list(_COPY_FAILURES))
def test_a_failure_inside_the_boundary_copy_never_makes_the_acquisition_raise(name: str) -> None:
    _keyword, _builder, _exception_type, primary, affected = _COPY_FAILURES[name]
    result = _copy_failure_result(name)
    if primary is not None:
        assert result["run"]["state"] == "RUN_REFUSED"
        assert result["run"]["primary_reason"] == primary
        assert _statuses(result) == dict.fromkeys(CLASSES, "CLASS_NOT_WALKED_RUN_REFUSED")
    else:
        assert result["run"]["state"] == "RUN_ACCEPTED"
        entry = result["classes"][affected]
        assert entry["status"] == "SOURCE_UNAVAILABLE"
        assert entry["source_failure"] == "SOURCE_FAILURE_ENVELOPE_MALFORMED"
        assert entry["unreadable_items"] == ()
        others = {c: s for c, s in _statuses(result).items() if c != affected}
        assert others == dict.fromkeys(others, "ACQUIRED")
    assert json.dumps(result)


def _same_plain_value(left: object, right: object) -> bool:
    """Equal values of identical builtin types, compared structurally and in key order."""
    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        if list(left) != list(right):
            return False
        return all(_same_plain_value(left[key], right[key]) for key in left)
    if isinstance(left, (list, tuple)):
        if len(left) != len(right):
            return False
        return all(_same_plain_value(a, b) for a, b in zip(left, right, strict=True))
    return left == right


_PLAIN_ANSWERS = {
    **{
        f"default-{cls}": (lambda cls=cls, index=index: _default_envelope(cls, index))
        for index, cls in enumerate(CLASSES, start=1)
    },
    "target": _target,
    "profile": _profile,
    "real-seam-envelope": lambda: _real_service_seam()(),
}


@pytest.mark.parametrize("name", list(_PLAIN_ANSWERS))
def test_a_plain_seam_answer_is_copied_unchanged(name: str) -> None:
    answer = _PLAIN_ANSWERS[name]()
    copied, failure = acquisition._call_seam(_stub_seam(answer))
    assert failure is None
    assert _same_plain_value(copied, answer)


def _str_enum_issuer_envelope() -> dict:
    class _Issuer(enum.StrEnum):
        OWNER = "OWNER"

    provenance = dict(_service_envelope_with()["provenance"], issuer=_Issuer.OWNER)
    return _service_envelope_with(provenance=provenance)


_LEGITIMATE_STATUS_ANSWERS = {
    "ignored-key-depth-60": lambda: _service_envelope_with(annex=_nested_value(60)),
    "ignored-key-depth-63": lambda: _service_envelope_with(annex=_nested_value(63)),
    "ignored-key-depth-64": lambda: _service_envelope_with(annex=_nested_value(64)),
    "ignored-key-depth-70": lambda: _service_envelope_with(annex=_nested_value(70)),
    "str-enum-issuer": _str_enum_issuer_envelope,
}


@pytest.mark.parametrize("name", list(_LEGITIMATE_STATUS_ANSWERS))
def test_a_legitimately_deep_or_enum_valued_answer_keeps_its_status(name: str) -> None:
    envelope = _LEGITIMATE_STATUS_ANSWERS[name]()
    result = acquisition.acquire_six_class_evidence(**_with_class_envelope(_SERVICE, envelope))
    assert result["run"]["state"] == "RUN_ACCEPTED"
    assert _statuses(result) == dict.fromkeys(CLASSES, "ACQUIRED")
    if name == "str-enum-issuer":
        carried = result["classes"][_SERVICE]["provenance"]["issuer"]
        assert carried == "OWNER"
        assert type(carried) is str


# ---------------------------------------------------------------------------------------------
# 35-12 (R35-G8, CR35R4-W1, D35-10): the copy never depends on key order or first depth
# ---------------------------------------------------------------------------------------------


def _wrapped_in_lists(value: object, depth: int) -> object:
    """`value` wrapped in `depth` single-member lists."""
    for _ in range(depth):
        value = [value]
    return value


def _service_envelope_led_by(base: dict, key: str, value: object, reverse: bool) -> dict:
    """`base` with `key` placed first in insertion order, the whole order reversed on request."""
    items = [(key, value), *base.items()]
    if reverse:
        items.reverse()
    return dict(items)


def _self_holding_envelope_led_by_annex(reverse: bool) -> dict:
    envelope = _service_envelope_led_by(_service_envelope_with(), "annex", None, reverse)
    envelope["annex"] = envelope
    return envelope


def _records_aliased_deep_under_an_earlier_key(reverse: bool) -> dict:
    base = _service_envelope_with()
    return _service_envelope_led_by(
        base, "aaa_note", _wrapped_in_lists(base["records"], 62), reverse
    )


def _disclosure_aliased_deep_under_an_earlier_key(reverse: bool) -> dict:
    base = _service_envelope_with()
    return _service_envelope_led_by(
        base, "aaa_note", _wrapped_in_lists(base["disclosure"], 62), reverse
    )


_KEY_ORDER_ANSWERS = {
    "annex-first-self-holding-envelope": _self_holding_envelope_led_by_annex,
    "records-aliased-62-deep-under-an-earlier-key": _records_aliased_deep_under_an_earlier_key,
    "disclosure-aliased-62-deep-under-an-earlier-key": (
        _disclosure_aliased_deep_under_an_earlier_key
    ),
}


def _key_order_result(name: str, reverse: bool) -> tuple[dict, int]:
    return _counted_acquisition(_with_class_envelope(_SERVICE, _KEY_ORDER_ANSWERS[name](reverse)))


# b36682b273, which had no memo, reads all three ACQUIRED (35-REVIEW-R4 § CR35R4-W1).
@pytest.mark.parametrize("name", list(_KEY_ORDER_ANSWERS))
def test_a_shared_container_keeps_its_status_whatever_its_first_depth(name: str) -> None:
    result, count = _key_order_result(name, False)
    baseline = _counted_acquisition(_seams_with())[1]
    assert baseline < count <= _COPY_CALL_CEILING
    assert result["run"]["state"] == "RUN_ACCEPTED"
    assert _statuses(result) == dict.fromkeys(CLASSES, "ACQUIRED")
    assert json.dumps(result)


@pytest.mark.parametrize("name", list(_KEY_ORDER_ANSWERS))
def test_the_boundary_copy_is_independent_of_key_order(name: str) -> None:
    forward, forward_count = _key_order_result(name, False)
    backward, backward_count = _key_order_result(name, True)
    assert max(forward_count, backward_count) <= _COPY_CALL_CEILING
    assert forward == backward
