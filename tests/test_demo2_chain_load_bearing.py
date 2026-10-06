"""ACQ-05 / D35-12: every chain position of both demo2 modules is load-bearing.

There are twenty positions: seven in the supplied-artifact seam, three run-structural checks and
ten per-class checks in the six-class orchestrator. Each has exactly one leg that drives the
position's own refusal, neutralises that one predicate through the module's globals, shows the
pre-registered follow-on answer, restores, and shows the refusal again. A class leg also shows the
other five classes' statuses unchanged by the disarm (D35-09). Nothing here is a developer ruling.
"""

from __future__ import annotations

import ast
import hashlib
import inspect
import textwrap

import pytest
from test_demo2_evidence_acquisition import (
    CLASSES,
    KWARG_BY_CLASS,
    _minimum_counts,
    _plain_envelope,
    _real_service_seam,
    _record,
    _seams_with,
    _stub_seam,
    _supplied_envelope,
    _target,
)

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo2_supplied_artifact_seam as seam

PLATFORM = "EMS_PLATFORM_EVIDENCE"
SERVICE = "EMS_SERVICE_EVIDENCE"
REPOSITORY = "EMS_REPOSITORY_EVIDENCE"
DATA = b"\xff\x00 synthetic service artifact"
DATA_DIGEST = hashlib.sha256(DATA).hexdigest()

_MODULE_OF = {"seam": seam, "run": acquisition, "class": acquisition}
_CHAIN_OF = {
    "seam": seam._SEAM_CHECKS,
    "run": acquisition._RUN_CHECKS,
    "class": acquisition._CLASS_CHECKS,
}


def _neutralised(_state: dict) -> bool:
    """The neutral form every leg rebinds its predicate to: `True` for any state, so that one
    chain position can no longer refuse anything. Named, so a traceback names the substitution."""
    return True


# ---------------------------------------------------------------------------------------------
# Answers read back from the returned `checks`
# ---------------------------------------------------------------------------------------------


def _entry_answer(entries: tuple, code: str) -> bool:
    answers = [entry["answer"] for entry in entries if entry["code"] == code]
    assert len(answers) == 1, f"{code} has {len(answers)} entries in checks, expected one"
    return answers[0]


def _seam_answer(envelope: dict, code: str) -> bool:
    return _entry_answer(envelope["checks"], code)


def _run_answer(result: dict, code: str) -> bool:
    return _entry_answer(result["run"]["checks"], code)


def _class_answer(result: dict, cls: str, code: str) -> bool:
    return _entry_answer(result["classes"][cls]["checks"], code)


def _statuses(result: dict) -> dict:
    return {cls: entry["status"] for cls, entry in result["classes"].items()}


def _others(result: dict, cls: str) -> dict:
    return {c: s for c, s in _statuses(result).items() if c != cls}


def _run(**overrides) -> dict:
    return acquisition.acquire_six_class_evidence(**_seams_with(**overrides))


def _in_class(cls: str, envelope: object) -> dict:
    return _run(**{KWARG_BY_CLASS[cls]: _stub_seam(envelope)})


def _good(cls: str, n: int) -> dict:
    return _record(cls, n)


# ---------------------------------------------------------------------------------------------
# Drivers. One defect each; the name carries the code it drives.
# ---------------------------------------------------------------------------------------------


def _drive_supplied_artifact_class_not_supplied() -> dict:
    return _real_service_seam(evidence_source_class=REPOSITORY)()


def _drive_supplied_artifact_not_bytes() -> dict:
    text = "a text artifact"
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return _real_service_seam(artifact_bytes=text, supplied_digest=digest)()


def _drive_supplied_artifact_digest_malformed() -> dict:
    return _real_service_seam(supplied_digest=DATA_DIGEST.upper())()


def _drive_supplied_artifact_digest_mismatch() -> dict:
    return _real_service_seam(supplied_digest=hashlib.sha256(b"other bytes").hexdigest())()


def _drive_supplied_artifact_provenance_incomplete() -> dict:
    provenance = {"issuer": "FIXTURE_SYNTHETIC", "supplied_by": "", "original_locator": "x"}
    return _real_service_seam(provenance=provenance)()


def _drive_supplied_artifact_issuer_unknown() -> dict:
    provenance = {"issuer": "VENDOR", "supplied_by": "fixture author", "original_locator": "x"}
    return _real_service_seam(provenance=provenance)()


def _drive_supplied_artifact_record_fields_malformed() -> dict:
    return _real_service_seam(source="live:x")()


def _drive_evidence_target_not_resolved() -> dict:
    return _run(target_provider=_stub_seam(_target(refusal="TARGET_NOT_REGISTERED")))


def _drive_evidence_profile_unusable() -> dict:
    return _run(profile_provider=_stub_seam({"controls": []}))


def _drive_evidence_minimum_counts_unusable() -> dict:
    return _run(minimum_counts=_minimum_counts(**{SERVICE: 0}))


def _drive_source_unavailable() -> dict:
    envelope = {"records": (_good(PLATFORM, 21),), "read_error": "READ_FAILED"}
    return _in_class(PLATFORM, envelope)


def _drive_evidence_artifact_refused() -> dict:
    envelope = _supplied_envelope(
        SERVICE, (_good(SERVICE, 31),), refused="SUPPLIED_ARTIFACT_DIGEST_MISMATCH"
    )
    return _in_class(SERVICE, envelope)


def _drive_evidence_record_not_fixture_marked() -> dict:
    envelope = {"records": (_good(PLATFORM, 21) | {"source": "live:x"},), "read_error": None}
    return _in_class(PLATFORM, envelope)


def _drive_evidence_record_malformed() -> dict:
    envelope = {"records": (_good(PLATFORM, 21) | {"content_sha256": "XYZ"},), "read_error": None}
    return _in_class(PLATFORM, envelope)


def _drive_evidence_wrong_class() -> dict:
    envelope = {"records": (_good(SERVICE, 25),), "read_error": None}
    return _in_class(PLATFORM, envelope)


def _drive_evidence_record_id_not_unique() -> dict:
    second = _good(PLATFORM, 21) | {"source": "fixture:synthetic/another"}
    envelope = {"records": (_good(PLATFORM, 21), second), "read_error": None}
    return _in_class(PLATFORM, envelope)


def _drive_evidence_supplied_metadata_malformed() -> dict:
    provenance = {"issuer": "FIXTURE_SYNTHETIC", "supplied_by": "", "original_locator": "x"}
    envelope = _supplied_envelope(SERVICE, (_good(SERVICE, 31),), provenance=provenance)
    return _in_class(SERVICE, envelope)


def _drive_evidence_repository_commit_mismatch() -> dict:
    envelope = _plain_envelope((_good(REPOSITORY, 11),), commit_sha="b" * 40)
    return _in_class(REPOSITORY, envelope)


def _drive_acquisition_incomplete() -> dict:
    envelope = {
        "records": (_good(PLATFORM, 21),),
        "read_error": None,
        "unreadable_items": ("x",),
    }
    return _in_class(PLATFORM, envelope)


def _drive_evidence_missing() -> dict:
    return _in_class(PLATFORM, {"records": (), "read_error": None})


# ---------------------------------------------------------------------------------------------
# Pre-registered follow-ons, each an assertion over the driver's result with the predicate off
# ---------------------------------------------------------------------------------------------


def _seam_follow_refused_none(envelope: dict) -> None:
    assert envelope["refused"] is None, envelope["refusal_reasons"]
    assert envelope["refusal_reasons"] == ()


def _follow_class_not_supplied(envelope: dict) -> None:
    _seam_follow_refused_none(envelope)
    assert [r["evidence_source_class"] for r in envelope["records"]] == [REPOSITORY]


def _follow_digest_mismatch_next(envelope: dict) -> None:
    assert envelope["refused"] == "SUPPLIED_ARTIFACT_DIGEST_MISMATCH", envelope["refusal_reasons"]
    assert envelope["refusal_reasons"] == ("SUPPLIED_ARTIFACT_DIGEST_MISMATCH",)


def _follow_digest_recomputed(envelope: dict) -> None:
    _seam_follow_refused_none(envelope)
    assert len(envelope["records"]) == 1
    recorded = envelope["records"][0]["content_sha256"]
    assert recorded == DATA_DIGEST
    assert recorded != hashlib.sha256(b"other bytes").hexdigest()


def _follow_run_accepted_all_acquired(result: dict) -> None:
    assert result["run"]["state"] == "RUN_ACCEPTED", result["run"]["reasons"]
    assert result["run"]["primary_reason"] is None
    assert _statuses(result) == dict.fromkeys(CLASSES, "ACQUIRED")


def _follow_class_acquired(cls: str):
    def _follow(result: dict) -> None:
        assert result["run"]["state"] == "RUN_ACCEPTED"
        entry = result["classes"][cls]
        assert entry["status"] == "ACQUIRED", entry["reasons"]
        assert entry["primary_reason"] is None and entry["reasons"] == ()

    return _follow


def _follow_wrong_class_record_kept(result: dict) -> None:
    _follow_class_acquired(PLATFORM)(result)
    kept = result["classes"][PLATFORM]["records"]
    assert [r["evidence_source_class"] for r in kept] == [SERVICE]


LEGS = (
    ("seam", "SUPPLIED_ARTIFACT_CLASS_NOT_SUPPLIED", "_class_is_a_supplied_class",
     _drive_supplied_artifact_class_not_supplied, _follow_class_not_supplied),
    ("seam", "SUPPLIED_ARTIFACT_NOT_BYTES", "_artifact_is_bytes",
     _drive_supplied_artifact_not_bytes, _follow_digest_mismatch_next),
    ("seam", "SUPPLIED_ARTIFACT_DIGEST_MALFORMED", "_supplied_digest_is_well_formed",
     _drive_supplied_artifact_digest_malformed, _follow_digest_mismatch_next),
    ("seam", "SUPPLIED_ARTIFACT_DIGEST_MISMATCH", "_recomputed_digest_matches",
     _drive_supplied_artifact_digest_mismatch, _follow_digest_recomputed),
    ("seam", "SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE", "_provenance_is_complete",
     _drive_supplied_artifact_provenance_incomplete, _seam_follow_refused_none),
    ("seam", "SUPPLIED_ARTIFACT_ISSUER_UNKNOWN", "_issuer_is_in_the_closed_set",
     _drive_supplied_artifact_issuer_unknown, _seam_follow_refused_none),
    ("seam", "SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED", "_record_fields_are_well_formed",
     _drive_supplied_artifact_record_fields_malformed, _seam_follow_refused_none),
    ("run", "EVIDENCE_TARGET_NOT_RESOLVED", "_target_resolved",
     _drive_evidence_target_not_resolved, _follow_run_accepted_all_acquired),
    ("run", "EVIDENCE_PROFILE_UNUSABLE", "_profile_usable",
     _drive_evidence_profile_unusable, _follow_run_accepted_all_acquired),
    ("run", "EVIDENCE_MINIMUM_COUNTS_UNUSABLE", "_minimum_counts_usable",
     _drive_evidence_minimum_counts_unusable, _follow_run_accepted_all_acquired),
    ("class", "SOURCE_UNAVAILABLE", "_class_seam_answered",
     _drive_source_unavailable, _follow_class_acquired(PLATFORM)),
    ("class", "EVIDENCE_ARTIFACT_REFUSED", "_class_seam_refused_nothing",
     _drive_evidence_artifact_refused, _follow_class_acquired(SERVICE)),
    ("class", "EVIDENCE_RECORD_NOT_FIXTURE_MARKED", "_every_class_record_is_fixture_marked",
     _drive_evidence_record_not_fixture_marked, _follow_class_acquired(PLATFORM)),
    ("class", "EVIDENCE_RECORD_MALFORMED", "_every_class_record_is_well_formed",
     _drive_evidence_record_malformed, _follow_class_acquired(PLATFORM)),
    ("class", "EVIDENCE_WRONG_CLASS", "_every_class_record_carries_this_class",
     _drive_evidence_wrong_class, _follow_wrong_class_record_kept),
    ("class", "EVIDENCE_RECORD_ID_NOT_UNIQUE", "_every_class_record_id_is_unique",
     _drive_evidence_record_id_not_unique, _follow_class_acquired(PLATFORM)),
    ("class", "EVIDENCE_SUPPLIED_METADATA_MALFORMED", "_supplied_metadata_is_well_formed",
     _drive_evidence_supplied_metadata_malformed, _follow_class_acquired(SERVICE)),
    ("class", "EVIDENCE_REPOSITORY_COMMIT_MISMATCH", "_class_commit_binding_holds",
     _drive_evidence_repository_commit_mismatch, _follow_class_acquired(REPOSITORY)),
    ("class", "ACQUISITION_INCOMPLETE", "_class_acquisition_is_complete",
     _drive_acquisition_incomplete, _follow_class_acquired(PLATFORM)),
    ("class", "EVIDENCE_MISSING", "_class_has_records",
     _drive_evidence_missing, _follow_class_acquired(PLATFORM)),
)

# The class each class-chain driver acts on.
_AFFECTED = {
    "SOURCE_UNAVAILABLE": PLATFORM,
    "EVIDENCE_ARTIFACT_REFUSED": SERVICE,
    "EVIDENCE_RECORD_NOT_FIXTURE_MARKED": PLATFORM,
    "EVIDENCE_RECORD_MALFORMED": PLATFORM,
    "EVIDENCE_WRONG_CLASS": PLATFORM,
    "EVIDENCE_RECORD_ID_NOT_UNIQUE": PLATFORM,
    "EVIDENCE_SUPPLIED_METADATA_MALFORMED": SERVICE,
    "EVIDENCE_REPOSITORY_COMMIT_MISMATCH": REPOSITORY,
    "ACQUISITION_INCOMPLETE": PLATFORM,
    "EVIDENCE_MISSING": PLATFORM,
}


def _primary_of(chain: str, code: str, result: dict) -> str | None:
    if chain == "seam":
        return result["refused"]
    if chain == "run":
        return result["run"]["primary_reason"]
    return result["classes"][_AFFECTED[code]]["primary_reason"]


def _answer_of(chain: str, code: str, result: dict) -> bool:
    if chain == "seam":
        return _seam_answer(result, code)
    if chain == "run":
        return _run_answer(result, code)
    return _class_answer(result, _AFFECTED[code], code)


def _assert_refused_with(chain: str, code: str, result: dict) -> None:
    assert _primary_of(chain, code, result) == code, result
    assert _answer_of(chain, code, result) is False
    if chain == "run":
        assert result["run"]["state"] == "RUN_REFUSED"
        assert set(_statuses(result).values()) == {"CLASS_NOT_WALKED_RUN_REFUSED"}
    if chain == "class":
        assert result["run"]["state"] == "RUN_ACCEPTED"
        assert result["classes"][_AFFECTED[code]]["status"] == code


@pytest.mark.parametrize(
    ("chain", "code", "predicate_name", "driver", "follow_on"),
    LEGS,
    ids=[leg[1] for leg in LEGS],
)
def test_the_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, chain: str, code: str, predicate_name: str, driver, follow_on
) -> None:
    module = _MODULE_OF[chain]
    assert (code, predicate_name) in _CHAIN_OF[chain], (code, predicate_name)

    before = driver()
    _assert_refused_with(chain, code, before)
    others_before = _others(before, _AFFECTED[code]) if chain == "class" else None
    if chain == "class":
        assert others_before == dict.fromkeys(others_before, "ACQUIRED")

    monkeypatch.setattr(module, predicate_name, _neutralised)

    after = driver()
    follow_on(after)
    assert _answer_of(chain, code, after) is True
    if chain == "class":
        assert _others(after, _AFFECTED[code]) == others_before

    monkeypatch.undo()

    restored = driver()
    _assert_refused_with(chain, code, restored)


# ---------------------------------------------------------------------------------------------
# Chain integrity
# ---------------------------------------------------------------------------------------------


def test_every_chain_position_has_exactly_one_load_bearing_leg() -> None:
    declared = (
        set(seam._SEAM_CHECKS) | set(acquisition._RUN_CHECKS) | set(acquisition._CLASS_CHECKS)
    )
    legged = {(code, predicate) for _chain, code, predicate, _driver, _follow in LEGS}
    assert len(LEGS) == 20
    assert len(legged) == len(LEGS), "a position has two legs"
    assert legged == declared, {
        "unlegged": sorted(declared - legged),
        "undeclared": sorted(legged - declared),
    }
    for chain, code, predicate, driver, _follow in LEGS:
        assert (code, predicate) in _CHAIN_OF[chain]
        assert driver.__name__ == "_drive_" + code.lower()


def test_each_declared_demo2_code_is_individually_reachable() -> None:
    collected = []
    for chain, code, _predicate, driver, _follow in LEGS:
        primary = _primary_of(chain, code, driver())
        assert primary == code
        collected.append(primary)
    assert len(collected) == len(set(collected)), f"two drivers returned one code: {collected}"
    declared = (
        set(seam.SEAM_REFUSAL_CODES)
        | set(acquisition.RUN_REFUSAL_CODES)
        | set(acquisition.CLASS_REFUSAL_CODES)
    )
    assert set(collected) == declared, {
        "undriven": sorted(declared - set(collected)),
        "undeclared": sorted(set(collected) - declared),
    }


def _reason_agreement(entries: tuple, primary: object, reasons: tuple) -> None:
    failing = tuple(entry["code"] for entry in entries if not entry["answer"])
    assert reasons == failing
    assert primary == (reasons[0] if reasons else None)


def test_the_reason_list_and_the_primary_reason_agree() -> None:
    for chain, _code, _predicate, driver, _follow in LEGS:
        result = driver()
        if chain == "seam":
            _reason_agreement(result["checks"], result["refused"], result["refusal_reasons"])
            continue
        run = result["run"]
        _reason_agreement(run["checks"], run["primary_reason"], run["reasons"])
        for entry in result["classes"].values():
            _reason_agreement(entry["checks"], entry["primary_reason"], entry["reasons"])
            status = entry["primary_reason"] or (
                "CLASS_NOT_WALKED_RUN_REFUSED" if run["state"] == "RUN_REFUSED" else "ACQUIRED"
            )
            assert entry["status"] == status


def _spy(monkeypatch: pytest.MonkeyPatch, module, chain: tuple) -> dict:
    """Wrap every predicate of `chain` so each call's state and answer is kept."""
    calls: dict = {}
    for _code, name in chain:
        original = getattr(module, name)
        calls[name] = (original, [])

        def _wrapped(state, _original=original, _log=calls[name][1]):
            answer = _original(state)
            _log.append((state, answer))
            return answer

        monkeypatch.setattr(module, name, _wrapped)
    return calls


def _answers_in_result(chain: str, code: str, result: dict) -> list:
    if chain == "seam":
        return [_seam_answer(result, code)]
    if chain == "run":
        return [_run_answer(result, code)]
    return [_class_answer(result, cls, code) for cls in CLASSES]


def test_every_check_entry_records_its_predicate_answer(monkeypatch: pytest.MonkeyPatch) -> None:
    for chain, code, predicate, driver, _follow in LEGS:
        calls = _spy(monkeypatch, _MODULE_OF[chain], _CHAIN_OF[chain])
        result = driver()
        original, log = calls[predicate]
        assert log, (code, "the named predicate was never called")
        recomputed = [bool(original(state)) for state, _answer in log]
        recorded = _answers_in_result(chain, code, result)
        assert recorded == [bool(answer) for _state, answer in log] == recomputed, (chain, code)
        monkeypatch.undo()


# ---------------------------------------------------------------------------------------------
# 35-06: conditions inside a position (R35-G1, R35-G2). Each helper below is one condition of an
# existing chain position; neutralising it must change the pre-registered outcome, and restoring
# it must bring the refusal back. No new chain position and no new refusal code.
# ---------------------------------------------------------------------------------------------


def _always_true(*_args, **_kwargs) -> bool:
    """The neutral form a condition leg rebinds its helper to: `True` for any arguments. Named, so
    a traceback names the substitution."""
    return True


def _class_status(cls: str, status: str, **extra):
    """A before/after check: `cls` reads `status`, any `extra` entry fields hold, and the other
    five classes are `ACQUIRED`."""

    def _check(result: dict) -> None:
        assert result["run"]["state"] == "RUN_ACCEPTED", result["run"]["reasons"]
        entry = result["classes"][cls]
        assert entry["status"] == status, (entry["status"], entry["reasons"])
        for field, value in extra.items():
            assert entry[field] == value, field
        assert _others(result, cls) == dict.fromkeys(_others(result, cls), "ACQUIRED")

    return _check


def _seam_refused(code: str | None):
    def _check(envelope: dict) -> None:
        assert envelope["refused"] == code, envelope["refusal_reasons"]
        if code is None:
            assert envelope["refusal_reasons"] == ()

    return _check


def _drive_seam_provenance_with_edge_space() -> dict:
    provenance = {
        "issuer": "FIXTURE_SYNTHETIC",
        "supplied_by": " fixture author",
        "original_locator": "x",
    }
    return _real_service_seam(provenance=provenance)()


def _drive_class_provenance_with_edge_space() -> dict:
    provenance = dict(_supplied_envelope(SERVICE, ())["provenance"], supplied_by=" x")
    held = (_good(SERVICE, 31),)
    return _in_class(SERVICE, _supplied_envelope(SERVICE, held, provenance=provenance))


def _drive_class_declared_item_with_edge_space() -> dict:
    envelope = {
        "records": (_good(PLATFORM, 21),),
        "read_error": None,
        "unreadable_items": (" x",),
    }
    return _in_class(PLATFORM, envelope)


def _drive_class_empty_with_junk_provenance() -> dict:
    junk = {"issuer": "VENDOR", "x": 1}
    return _in_class(SERVICE, _supplied_envelope(SERVICE, (), provenance=junk))


def _drive_class_reasons_without_a_refusal() -> dict:
    envelope = _supplied_envelope(
        SERVICE, (_good(SERVICE, 31),), refusal_reasons=("SUPPLIED_ARTIFACT_DIGEST_MISMATCH",)
    )
    return _in_class(SERVICE, envelope)


def _in_service_with(disclosure: dict) -> dict:
    held = (_good(SERVICE, 31),)
    return _in_class(SERVICE, _supplied_envelope(SERVICE, held, disclosure=disclosure))


def _drive_seam_slot_of_another_class() -> dict:
    return _real_service_seam(slot_id="S075_EMS_SCAN_RECORD")()


def _drive_class_authority_with_edge_space() -> dict:
    base = _supplied_envelope(SERVICE, ())["disclosure"]
    disclosure = dict(base, catalog_evidence_authority=" A", scope_registry_evidence_authority=" A")
    return _in_service_with(disclosure)


def _drive_class_slot_of_another_class() -> dict:
    envelope = _supplied_envelope(
        SERVICE, (_good(SERVICE, 31),), slot_id="S075_EMS_SCAN_RECORD"
    )
    return _in_class(SERVICE, envelope)


def _drive_class_form_that_is_not_supplied() -> dict:
    ems = "EMS_EMS_EVIDENCE"
    envelope = _supplied_envelope(ems, (_good(ems, 61),), acquisition_form="LIVE_API_PULL")
    return _in_class(ems, envelope)


def _drive_class_envelope_naming_another_class() -> dict:
    envelope = _supplied_envelope(
        SERVICE, (_good(SERVICE, 31),), evidence_source_class="EMS_EMS_EVIDENCE"
    )
    return _in_class(SERVICE, envelope)


def _drive_class_scope_over_the_cap() -> dict:
    base = _supplied_envelope(SERVICE, ())["disclosure"]
    disclosure = dict(base, catalog_scope="A" * 13, scope_registry_scope="A" * 13)
    return _in_service_with(disclosure)


def _drive_class_premise_code_in_lower_case() -> dict:
    base = _supplied_envelope(SERVICE, ())["disclosure"]
    disclosure = dict(base, premise_codes=("lower",))
    return _in_service_with(disclosure)


def _drive_class_agreement_that_contradicts_its_values() -> dict:
    base = _supplied_envelope(SERVICE, ())["disclosure"]
    disclosure = dict(
        base,
        catalog_evidence_authority="Organizational evidence",
        scope_registry_evidence_authority="Service evidence",
    )
    return _in_service_with(disclosure)


def _drive_class_unavailable_beside_a_shared_record_id() -> dict:
    envelope = {"records": (_good(PLATFORM, 11),), "read_error": "READ_FAILED"}
    return _in_class(PLATFORM, envelope)


def _repository_unique_while_platform_is_unavailable(result: dict) -> None:
    _class_status(PLATFORM, "SOURCE_UNAVAILABLE")(result)
    assert result["classes"][REPOSITORY]["status"] == "ACQUIRED"


def _repository_counts_the_unavailable_platform(result: dict) -> None:
    statuses = _statuses(result)
    assert statuses[REPOSITORY] == "EVIDENCE_RECORD_ID_NOT_UNIQUE"
    assert statuses[PLATFORM] == "SOURCE_UNAVAILABLE"
    named = {REPOSITORY, PLATFORM}
    assert {c: s for c, s in statuses.items() if c not in named} == dict.fromkeys(
        [c for c in CLASSES if c not in named], "ACQUIRED"
    )


_MALFORMED = "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
_EMS = "EMS_EMS_EVIDENCE"

CONDITION_LEGS = (
    ("seam", "_value_is_structural", _drive_seam_provenance_with_edge_space,
     _seam_refused("SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE"), _seam_refused(None)),
    ("class", "_value_is_structural", _drive_class_provenance_with_edge_space,
     _class_status(SERVICE, "EVIDENCE_SUPPLIED_METADATA_MALFORMED"),
     _class_status(SERVICE, "ACQUIRED")),
    ("class", "_value_is_structural", _drive_class_declared_item_with_edge_space,
     _class_status(PLATFORM, "SOURCE_UNAVAILABLE"),
     _class_status(PLATFORM, "ACQUISITION_INCOMPLETE", unreadable_items=(" x",))),
    ("class", "_provenance_is_absent_or_sound", _drive_class_empty_with_junk_provenance,
     _class_status(SERVICE, "EVIDENCE_SUPPLIED_METADATA_MALFORMED"),
     _class_status(SERVICE, "EVIDENCE_MISSING")),
    ("class", "_refusal_reasons_are_empty", _drive_class_reasons_without_a_refusal,
     _class_status(SERVICE, "EVIDENCE_ARTIFACT_REFUSED"),
     _class_status(SERVICE, "ACQUIRED")),
    ("seam", "_slot_is_bound_to_the_class", _drive_seam_slot_of_another_class,
     _seam_refused("SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED"), _seam_refused(None)),
    ("class", "_value_is_structural", _drive_class_authority_with_edge_space,
     _class_status(SERVICE, _MALFORMED), _class_status(SERVICE, "ACQUIRED")),
    ("class", "_slot_is_the_design_slot", _drive_class_slot_of_another_class,
     _class_status(SERVICE, _MALFORMED), _class_status(SERVICE, "ACQUIRED")),
    ("class", "_envelope_is_the_supplied_form", _drive_class_form_that_is_not_supplied,
     _class_status(_EMS, _MALFORMED), _class_status(_EMS, "ACQUIRED")),
    ("class", "_envelope_names_its_own_class", _drive_class_envelope_naming_another_class,
     _class_status(SERVICE, _MALFORMED), _class_status(SERVICE, "ACQUIRED")),
    ("class", "_disclosure_values_are_in_contract", _drive_class_scope_over_the_cap,
     _class_status(SERVICE, _MALFORMED), _class_status(SERVICE, "ACQUIRED")),
    ("class", "_premise_codes_are_codes", _drive_class_premise_code_in_lower_case,
     _class_status(SERVICE, _MALFORMED), _class_status(SERVICE, "ACQUIRED")),
    ("class", "_agreement_matches_the_values", _drive_class_agreement_that_contradicts_its_values,
     _class_status(SERVICE, _MALFORMED), _class_status(SERVICE, "ACQUIRED")),
    ("class", "_keeps_records_apart_from_uniqueness",
     _drive_class_unavailable_beside_a_shared_record_id,
     _repository_unique_while_platform_is_unavailable, _repository_counts_the_unavailable_platform),
)


@pytest.mark.parametrize(
    ("module_key", "helper_name", "driver", "before", "after"),
    CONDITION_LEGS,
    ids=[f"{leg[0]}-{leg[1]}-{n}" for n, leg in enumerate(CONDITION_LEGS)],
)
def test_each_condition_inside_a_position_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, module_key: str, helper_name: str, driver, before, after
) -> None:
    module = _MODULE_OF[module_key]
    assert callable(getattr(module, helper_name)), helper_name

    before(driver())

    monkeypatch.setattr(module, helper_name, _always_true)
    after(driver())
    monkeypatch.undo()

    before(driver())


_CONDITION_HELPERS = {
    ("seam", "_value_is_structural"): ("_provenance_is_complete",),
    ("seam", "_slot_is_bound_to_the_class"): ("_record_fields_are_well_formed",),
    ("class", "_value_is_structural"): (
        "_provenance_is_sound",
        "_declared_items_well_formed",
        "_disclosure_values_are_in_contract",
    ),
    ("class", "_slot_is_the_design_slot"): ("_supplied_metadata_is_well_formed",),
    ("class", "_envelope_is_the_supplied_form"): ("_supplied_metadata_is_well_formed",),
    ("class", "_envelope_names_its_own_class"): ("_supplied_metadata_is_well_formed",),
    ("class", "_disclosure_values_are_in_contract"): ("_disclosure_is_sound",),
    ("class", "_premise_codes_are_codes"): ("_disclosure_is_sound",),
    ("class", "_agreement_matches_the_values"): ("_disclosure_is_sound",),
    ("class", "_provenance_is_absent_or_sound"): ("_supplied_metadata_is_well_formed",),
    ("class", "_refusal_reasons_are_empty"): ("_class_seam_refused_nothing",),
    ("class", "_keeps_records_apart_from_uniqueness"): ("_walk_classes",),
}


def test_every_condition_helper_is_legged_and_called_by_its_position() -> None:
    assert len(CONDITION_LEGS) == 14
    legged = {(leg[0], leg[1]) for leg in CONDITION_LEGS}
    assert legged == set(_CONDITION_HELPERS)
    assert len(legged) == 12
    for (module_key, helper_name), callers in _CONDITION_HELPERS.items():
        module = _MODULE_OF[module_key]
        assert callable(getattr(module, helper_name)), helper_name
        for caller in callers:
            source = inspect.getsource(getattr(module, caller))
            assert f"{helper_name}(" in source, (module_key, helper_name, caller)


# ---------------------------------------------------------------------------------------------
# 35-08 Task 1 (R35-G4, CR35R2-W1): intra-class uniqueness is decided in pass A. The helper has
# its own tuple because CONDITION_LEGS and _CONDITION_HELPERS are pinned by existing assertions.
# ---------------------------------------------------------------------------------------------


def _drive_class_internal_duplicate_sharing_the_repository_id() -> dict:
    held = (_good(PLATFORM, 21), _good(PLATFORM, 21), _good(PLATFORM, 11))
    return _in_class(PLATFORM, {"records": held, "read_error": None})


def _repository_kept_while_platform_repeats_an_id(result: dict) -> None:
    statuses = _statuses(result)
    assert statuses[PLATFORM] == "EVIDENCE_RECORD_ID_NOT_UNIQUE"
    assert statuses[REPOSITORY] == "ACQUIRED"
    named = {REPOSITORY, PLATFORM}
    assert {c: s for c, s in statuses.items() if c not in named} == dict.fromkeys(
        [c for c in CLASSES if c not in named], "ACQUIRED"
    )


def _repository_counts_the_repeating_platform(result: dict) -> None:
    statuses = _statuses(result)
    assert statuses[REPOSITORY] == "EVIDENCE_RECORD_ID_NOT_UNIQUE"
    assert statuses[PLATFORM] == "EVIDENCE_RECORD_ID_NOT_UNIQUE"
    named = {REPOSITORY, PLATFORM}
    assert {c: s for c, s in statuses.items() if c not in named} == dict.fromkeys(
        [c for c in CLASSES if c not in named], "ACQUIRED"
    )


CONDITION_LEGS_35_08 = (
    ("class", "_record_ids_are_unique_within",
     _drive_class_internal_duplicate_sharing_the_repository_id,
     _repository_kept_while_platform_repeats_an_id,
     _repository_counts_the_repeating_platform),
    ("class", "_record_ids_are_unique_within", _drive_evidence_record_id_not_unique,
     _class_status(PLATFORM, "EVIDENCE_RECORD_ID_NOT_UNIQUE"),
     _class_status(PLATFORM, "ACQUIRED")),
)


@pytest.mark.parametrize(
    ("module_key", "helper_name", "driver", "before", "after"),
    CONDITION_LEGS_35_08,
    ids=[f"{leg[0]}-{leg[1]}-{n}" for n, leg in enumerate(CONDITION_LEGS_35_08)],
)
def test_each_35_08_condition_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, module_key: str, helper_name: str, driver, before, after
) -> None:
    module = _MODULE_OF[module_key]
    assert callable(getattr(module, helper_name)), helper_name

    before(driver())

    monkeypatch.setattr(module, helper_name, _always_true)
    after(driver())
    monkeypatch.undo()

    before(driver())


def _source_calls_by_name(source: str, name: str) -> bool:
    """`source` holds a real call to the bare name `name`; a docstring mention does not count."""
    return any(
        isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == name
        for node in ast.walk(ast.parse(textwrap.dedent(source)))
    )


def test_every_35_08_condition_helper_is_legged_and_called_by_its_position() -> None:
    helper = "_record_ids_are_unique_within"
    assert len(CONDITION_LEGS_35_08) == 2
    legged = {(leg[0], leg[1]) for leg in CONDITION_LEGS_35_08}
    assert legged == {("class", helper)}
    assert legged.isdisjoint(set(_CONDITION_HELPERS))
    docstring_only = 'def f():\n    """_record_ids_are_unique_within(state)"""\n'
    real_call = "def f(state):\n    return _record_ids_are_unique_within(state)\n"
    assert not _source_calls_by_name(docstring_only, helper)
    assert _source_calls_by_name(real_call, helper)
    for caller in ("_walk_classes", "_every_class_record_id_is_unique"):
        source = inspect.getsource(getattr(acquisition, caller))
        assert _source_calls_by_name(source, helper), caller

