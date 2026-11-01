"""LIFE-02 / LIFE-03: the run manifest, the lifecycle events and the hash chain (D42-07..D42-18).

* D42-10: the manifest, event and journal-entry schemas are closed Draft 2020-12 contracts, every
  string is constrained, and each file is in canonical form.
* D42-18 / LIFE-02: the manifest binds every ruled input and nothing else; the request record
  digest is not the request identity digest (Pitfall 5).
* D42-11..D42-15: event kinds are the nine lifecycle states with the identity map; final events
  cite a terminal record digest and only they do; BLOCKED and FAILED carry an `SVC_*` reason code
  and only they do. The terminal digest is a stand-in byte string's, so no terminal schema is
  invented here.
* The manifest and event builders agree with their schemas under `Draft202012Validator`, apart
  from the declared calendar-invalid instants (WR41-03 style, Pitfall 4).
* D42-16 / LIFE-03 / SC2 / R42-04: `verify_chain` reports a removed, reordered and altered middle
  event each with its own code, and a clean log as `()`; the tail limit is pinned.
* IN41-04: the current state is the fold of the states entered after RECEIVED.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_chain.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Final

import pytest
from demo3_schema_checks import (
    canonical_text as schema_canonical_text,
)
from demo3_schema_checks import (
    discovery_id_problems,
    name_shape_problems,
    open_object_problems,
    unconstrained_string_pointers,
)
from jsonschema import Draft202012Validator
from test_run_service_authorization import (
    NOW,
    OUT_OF_RANGE_INSTANTS,
    VALID_AUTHORIZATION,
    VALID_REQUEST,
)

import hayes_verify.run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES
from hayes_verify.run_service_request import (
    APPROVED_CONTROL_IDS,
    APPROVED_PROFILE_DIGEST,
    AUTHORITY_PATH,
    CONFIRMED_AUTHORITY_BLOB,
    CONFIRMED_EMS_COMMIT,
    request_digest,
    run_id_for,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = REPO_ROOT / "schemas"
SCHEMA_STEMS: Final[tuple[str, ...]] = (
    "run_service_manifest",
    "run_service_event",
    "run_service_journal_entry",
)
SCHEMA_TEXTS: Final[dict[str, str]] = {
    stem: (SCHEMA_DIR / f"{stem}.schema.json").read_text(encoding="utf-8") for stem in SCHEMA_STEMS
}
SCHEMAS: Final[dict[str, dict]] = {stem: json.loads(text) for stem, text in SCHEMA_TEXTS.items()}
MANIFEST_SCHEMA: Final[dict] = SCHEMAS["run_service_manifest"]
EVENT_SCHEMA: Final[dict] = SCHEMAS["run_service_event"]

HAYES_COMMIT: Final[str] = hashlib.sha1(b"stand-in hayes code commit").hexdigest()
OTHER_HAYES_COMMIT: Final[str] = hashlib.sha1(b"another stand-in hayes code commit").hexdigest()
TERMINAL_SHA256: Final[str] = hashlib.sha256(b"stand-in terminal record bytes").hexdigest()
FIXTURE_CORPUS_SHA256: Final[str] = hashlib.sha256(b"stand-in fixture corpus").hexdigest()
STAND_IN_REASON: Final[str] = "SVC_AUTHORIZATION_ALREADY_CONSUMED"
CALENDAR_INVALID: Final[str] = "2026-02-30T00:00:00Z"
MANIFEST_KEYS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "run_id",
        "request_digest",
        "request_record_sha256",
        "authorization_record_sha256",
        "profile_document_sha256",
        "ems_authority_pin",
        "control_ids",
        "target_repository",
        "commit_sha",
        "hayes_code_commit",
        "fixture_corpus_sha256",
        "retained_set_sha256",
    }
)
MANIFEST_DIGEST_KEYS: Final[tuple[str, ...]] = (
    "request_digest",
    "request_record_sha256",
    "authorization_record_sha256",
    "profile_document_sha256",
    "fixture_corpus_sha256",
)

R, V, A, C = lifecycle.RECEIVED, lifecycle.VALIDATED, lifecycle.AUTHORIZED, lifecycle.CONSUMED


def _request() -> dict:
    return copy.deepcopy(VALID_REQUEST)


def _authorization() -> dict:
    return copy.deepcopy(VALID_AUTHORIZATION)


def _manifest() -> dict:
    return chain.manifest_for(
        _request(), _authorization(),
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
    )


MANIFEST_BYTES: Final[bytes] = chain.record_bytes(_manifest())
RUN_ID: Final[str] = run_id_for(VALID_REQUEST)


def _instant(index: int) -> str:
    return f"2026-10-18T12:00:{index:02d}Z"


def _ruled_extras(state: str) -> dict:
    extras: dict = {}
    if state in lifecycle.FINAL_STATES:
        extras["terminal_record_sha256"] = TERMINAL_SHA256
    if state in (lifecycle.BLOCKED, lifecycle.FAILED):
        extras["reason_code"] = STAND_IN_REASON
    return extras


def _log(states: tuple[str, ...]) -> tuple[tuple[str, bytes], ...]:
    """A chained log entering `states` in order, built with the builders."""
    previous = chain.sha256_hex(MANIFEST_BYTES)
    events: list[tuple[str, bytes]] = []
    for sequence, state in enumerate(states, start=1):
        event = chain.event_for(
            run_id=RUN_ID,
            sequence=sequence,
            entered_state=state,
            entered_at_utc=_instant(sequence),
            previous_sha256=previous,
            **_ruled_extras(state),
        )
        data = chain.record_bytes(event)
        events.append((chain.event_name(sequence, state), data))
        previous = chain.sha256_hex(data)
    return tuple(events)


def _altered(item: tuple[str, bytes], instant: str) -> tuple[str, bytes]:
    """The same event with another valid instant, re-canonicalised under the same name."""
    name, data = item
    document = json.loads(data.decode("utf-8"))
    document["entered_at_utc"] = instant
    return name, chain.record_bytes(document)


@pytest.mark.parametrize("stem", SCHEMA_STEMS)
def test_the_three_schemas_are_closed_and_every_string_is_constrained(stem: str) -> None:
    schema = SCHEMAS[stem]
    text = SCHEMA_TEXTS[stem]
    assert open_object_problems(schema) == []
    assert unconstrained_string_pointers(schema) == []
    assert name_shape_problems(schema) == []
    assert discovery_id_problems(schema) == []
    assert text == schema_canonical_text(schema)
    assert schema["$id"] == f"https://hayes-verify.local/schemas/{stem}.schema.json"
    assert "result" not in schema["$id"]
    assert "evidence" not in schema["$id"]
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert "result_states" not in schema
    assert "evaluation_states" not in schema
    assert "AUTHORIZATION_OF_" + "RECORD" not in text
    Draft202012Validator.check_schema(schema)
    if stem == "run_service_journal_entry":
        reason = schema["properties"]["reason_code"]
        assert reason["enum"] == list(chain.JOURNAL_REASON_CODES)
        assert len(reason["enum"]) == 20


def test_the_manifest_binds_every_ruled_input() -> None:
    request = _request()
    authorization = _authorization()
    manifest = chain.manifest_for(
        request, authorization,
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
    )
    assert set(manifest) == MANIFEST_KEYS
    assert manifest["record_kind"] == chain.MANIFEST_RECORD_KIND
    assert manifest["run_id"] == run_id_for(request)
    assert manifest["request_digest"] == request_digest(request)
    request_bytes = chain.record_bytes(request)
    assert manifest["request_record_sha256"] == hashlib.sha256(request_bytes).hexdigest()
    authorization_bytes = chain.record_bytes(authorization)
    expected = hashlib.sha256(authorization_bytes).hexdigest()
    assert manifest["authorization_record_sha256"] == expected
    assert manifest["profile_document_sha256"] == APPROVED_PROFILE_DIGEST
    assert manifest["ems_authority_pin"] == {
        "ems_commit": CONFIRMED_EMS_COMMIT,
        "authority_path": AUTHORITY_PATH,
        "authority_blob": CONFIRMED_AUTHORITY_BLOB,
    }
    assert manifest["control_ids"] == sorted(APPROVED_CONTROL_IDS)
    assert len(manifest["control_ids"]) == 21
    assert manifest["target_repository"] == request["target_repository"]
    assert manifest["commit_sha"] == request["commit_sha"]
    assert manifest["hayes_code_commit"] == HAYES_COMMIT
    assert manifest["fixture_corpus_sha256"] == FIXTURE_CORPUS_SHA256

    other = chain.manifest_for(
        _request(), _authorization(),
        hayes_code_commit=OTHER_HAYES_COMMIT,
        fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
    )
    assert other["hayes_code_commit"] == OTHER_HAYES_COMMIT
    assert HAYES_COMMIT != OTHER_HAYES_COMMIT
    assert chain.sha256_hex(chain.record_bytes(other)) != chain.sha256_hex(MANIFEST_BYTES)

    changed_authorization = _authorization()
    changed_authorization["window_end_utc"] = "2026-12-01T00:00:00Z"
    changed = chain.manifest_for(
        _request(), changed_authorization,
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
    )
    differing = {key for key in MANIFEST_KEYS if changed[key] != manifest[key]}
    assert differing == {"authorization_record_sha256"}


def test_the_request_record_digest_is_not_the_identity_digest() -> None:
    sorted_manifest = _manifest()
    # Pitfall 5: a sorted, stage-1-valid request has the same bytes as its identity, so the two
    # digests coincide; only a shuffled control list shows that they bind different inputs.
    assert sorted_manifest["request_record_sha256"] == sorted_manifest["request_digest"]
    shuffled = _request()
    shuffled["control_ids"] = list(reversed(shuffled["control_ids"]))
    assert shuffled["control_ids"] != VALID_REQUEST["control_ids"]
    manifest = chain.manifest_for(
        shuffled, _authorization(),
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
    )
    assert manifest["request_digest"] == sorted_manifest["request_digest"]
    assert manifest["run_id"] == sorted_manifest["run_id"]
    assert manifest["request_record_sha256"] != sorted_manifest["request_record_sha256"]
    assert manifest["control_ids"] == sorted(APPROVED_CONTROL_IDS)


def test_the_manifest_builder_refuses_what_it_must_not_bind() -> None:
    missing_commit = _request()
    del missing_commit["commit_sha"]
    wrong_profile = _request()
    wrong_profile["profile_digest"] = hashlib.sha256(b"not the approved profile").hexdigest()
    request_cases: tuple[object, ...] = (42, missing_commit, wrong_profile)
    for request in request_cases:
        with pytest.raises(ValueError):
            chain.manifest_for(
                request, _authorization(),
                hayes_code_commit=HAYES_COMMIT,
                fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
            )
    for authorization in (None, [], "record", 42):
        with pytest.raises(ValueError):
            chain.manifest_for(
                _request(), authorization,
                hayes_code_commit=HAYES_COMMIT,
                fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
            )
    for commit in (HAYES_COMMIT[:39], HAYES_COMMIT.upper(), 42, None, HAYES_COMMIT + "\n"):
        with pytest.raises(ValueError):
            chain.manifest_for(
                _request(), _authorization(),
                hayes_code_commit=commit,
                fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
            )


def test_the_manifest_builder_agrees_with_its_schema() -> None:
    validator = Draft202012Validator(MANIFEST_SCHEMA)
    manifest = _manifest()
    assert validator.is_valid(manifest)
    mutations: list[tuple[str, dict]] = []
    for key in sorted(MANIFEST_KEYS):
        removed = copy.deepcopy(manifest)
        del removed[key]
        mutations.append((f"removed:{key}", removed))
    extra = copy.deepcopy(manifest)
    extra["status"] = "RECEIVED"
    mutations.append(("extra_key", extra))
    for key in MANIFEST_DIGEST_KEYS:
        upper = copy.deepcopy(manifest)
        upper[key] = manifest[key].upper()
        assert upper[key] != manifest[key]
        mutations.append((f"upper:{key}", upper))
        short = copy.deepcopy(manifest)
        short[key] = manifest[key][:63]
        mutations.append((f"short:{key}", short))
    twenty = copy.deepcopy(manifest)
    twenty["control_ids"] = manifest["control_ids"][:20]
    mutations.append(("control_ids:20", twenty))
    twenty_two = copy.deepcopy(manifest)
    twenty_two["control_ids"] = [*manifest["control_ids"], "EMS-CTRL-999"]
    mutations.append(("control_ids:22", twenty_two))
    kind = copy.deepcopy(manifest)
    kind["record_kind"] = chain.EVENT_RECORD_KIND
    mutations.append(("record_kind", kind))
    short_commit = copy.deepcopy(manifest)
    short_commit["hayes_code_commit"] = HAYES_COMMIT[:39]
    mutations.append(("hayes_code_commit:39", short_commit))
    profile = copy.deepcopy(manifest)
    profile["profile_document_sha256"] = hashlib.sha256(b"another profile").hexdigest()
    mutations.append(("profile_document_sha256:other", profile))
    pin = copy.deepcopy(manifest)
    pin["ems_authority_pin"]["resolver"] = "registry"
    mutations.append(("ems_authority_pin:extra", pin))
    accepted = [label for label, mutated in mutations if validator.is_valid(mutated)]
    assert accepted == []
    assert len(mutations) == 13 + 1 + 10 + 2 + 1 + 1 + 1 + 1


UNAPPROVED_CONTROL_IDS: Final[list[str]] = [f"EMS-CTRL-{number}" for number in range(100, 121)]
OTHER_EMS_COMMIT: Final[str] = "1" * 40


def test_the_manifest_schema_pins_the_control_set_and_the_ems_commit() -> None:
    # WR42-04 (review ruling Q3): the schema refuses what stage 2 of the builder refuses.
    validator = Draft202012Validator(MANIFEST_SCHEMA)
    assert CONFIRMED_EMS_COMMIT != OTHER_EMS_COMMIT
    assert len(UNAPPROVED_CONTROL_IDS) == 21
    assert not set(UNAPPROVED_CONTROL_IDS) & set(APPROVED_CONTROL_IDS)
    repeated = [min(APPROVED_CONTROL_IDS)] * 21
    request_values: dict[str, tuple[str, object]] = {
        "control_ids:repeated": ("control_ids", repeated),
        "control_ids:unapproved": ("control_ids", UNAPPROVED_CONTROL_IDS),
        "ems_commit:other": ("ems_commit", OTHER_EMS_COMMIT),
    }
    verdicts: dict[str, tuple[bool, bool, bool]] = {}
    for label, (key, value) in request_values.items():
        request = _request()
        naive = _manifest()
        if key == "ems_commit":
            request["ems_authority_pin"]["ems_commit"] = value
            naive["ems_authority_pin"]["ems_commit"] = value
        else:
            request[key] = value
            naive[key] = value
        try:
            chain.manifest_for(
                request, _authorization(),
                hayes_code_commit=HAYES_COMMIT,
                fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
            )
        except ValueError:
            builder = False
        else:
            builder = True
        verdicts[label] = (
            builder,
            validator.is_valid(naive),
            chain.manifest_is_well_formed(naive),
        )
    unsorted = _manifest()
    unsorted["control_ids"] = list(reversed(unsorted["control_ids"]))
    verdicts["control_ids:unsorted_document"] = (
        False,
        validator.is_valid(unsorted),
        chain.manifest_is_well_formed(unsorted),
    )
    assert verdicts == {label: (False, False, False) for label in verdicts}, verdicts
    manifest = _manifest()
    assert (validator.is_valid(manifest), chain.manifest_is_well_formed(manifest)) == (True, True)


def test_the_manifest_schema_pins_the_authority_blob() -> None:
    # R2-WR42-04 (round-2 ruling Q4) / T-42-46: the schema refuses a non-confirmed authority_blob,
    # as stage 2 of the builder and `manifest_is_well_formed` do.
    validator = Draft202012Validator(MANIFEST_SCHEMA)
    other_blob = "1" * 40
    assert other_blob != CONFIRMED_AUTHORITY_BLOB
    verdicts: dict[str, tuple[bool, bool, bool]] = {}
    for label, blob in (("authority_blob:other", other_blob), ("confirmed", None)):
        request = _request()
        naive = _manifest()
        if blob is not None:
            request["ems_authority_pin"]["authority_blob"] = blob
            naive["ems_authority_pin"]["authority_blob"] = blob
        try:
            chain.manifest_for(
                request, _authorization(),
                hayes_code_commit=HAYES_COMMIT,
                fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
            )
        except ValueError:
            builder = False
        else:
            builder = True
        verdicts[label] = (
            builder,
            validator.is_valid(naive),
            chain.manifest_is_well_formed(naive),
        )
    assert verdicts == {
        "authority_blob:other": (False, False, False),
        "confirmed": (True, True, True),
    }, verdicts


def test_the_run_id_digest_binding_is_hand_stricter_than_the_schema() -> None:
    # R2-WR42-04 (round-2 ruling Q4) / T-42-45: JSON Schema cannot compare two fields, so a run_id
    # that is not its request digest is a declared hand-stricter case: the schema accepts it and
    # `manifest_is_well_formed` refuses it.
    validator = Draft202012Validator(MANIFEST_SCHEMA)
    manifest = _manifest()
    assert (validator.is_valid(manifest), chain.manifest_is_well_formed(manifest)) == (True, True)
    mismatched = _manifest()
    mismatched["run_id"] = "SVC-" + "0" * 64
    assert mismatched["run_id"] != "SVC-" + mismatched["request_digest"]
    verdict = (validator.is_valid(mismatched), chain.manifest_is_well_formed(mismatched))
    assert verdict == (True, False), verdict


def test_the_event_kinds_are_exactly_the_nine_states() -> None:
    assert chain.EVENT_KINDS == lifecycle.STATES
    assert len(chain.EVENT_KINDS) == 9
    for state in lifecycle.STATES:
        assert chain.state_entered_by(state) == state
    for wrong in ("REQUESTED", "received", "", None):
        with pytest.raises(ValueError):
            chain.state_entered_by(wrong)
    assert chain.event_name(1, "RECEIVED") == "0001-RECEIVED.json"
    expected = "000001-SVC_REQUEST_NOT_AN_OBJECT.json"
    assert chain.journal_entry_name(1, "SVC_REQUEST_NOT_AN_OBJECT") == expected
    for name in chain.EVENT_KINDS + chain.CHAIN_FINDING_CODES + chain.JOURNAL_FINDING_CODES:
        assert name not in CONTROL_OUTCOMES, name


COMBINATIONS: Final[tuple[tuple[bool, bool], ...]] = (
    (False, False),
    (True, False),
    (False, True),
    (True, True),
)


def _event_inputs(state: str, terminal: bool, reason: bool) -> dict:
    inputs: dict = {
        "run_id": RUN_ID,
        "sequence": 2,
        "entered_state": state,
        "entered_at_utc": NOW,
        "previous_sha256": chain.sha256_hex(MANIFEST_BYTES),
    }
    if terminal:
        inputs["terminal_record_sha256"] = TERMINAL_SHA256
    if reason:
        inputs["reason_code"] = STAND_IN_REASON
    return inputs


def _raises(inputs: dict) -> bool:
    try:
        chain.event_for(**inputs)
    except ValueError:
        return True
    return False


TERMINAL_STATES: Final[frozenset[str]] = frozenset({"SEALED", "BLOCKED", "FAILED"})
REASON_STATES: Final[frozenset[str]] = frozenset({"BLOCKED", "FAILED"})


def test_final_events_cite_the_terminal_record_and_only_they_do() -> None:
    # The ruled sets are spelled out here, not read from the lifecycle module, so a change to
    # `FINAL_STATES` cannot move the expectation along with the code (D42-14, D42-15).
    assert lifecycle.FINAL_STATES == TERMINAL_STATES
    for state in lifecycle.STATES:
        ruled = (state in TERMINAL_STATES, state in REASON_STATES)
        for terminal, reason in COMBINATIONS:
            inputs = _event_inputs(state, terminal, reason)
            assert _raises(inputs) == ((terminal, reason) != ruled), (state, terminal, reason)
        built = chain.event_for(**_event_inputs(state, *ruled))
        assert ("terminal_record_sha256" in built) == ruled[0]
        assert ("reason_code" in built) == ruled[1]
    short = _event_inputs(lifecycle.SEALED, True, False)
    short["terminal_record_sha256"] = TERMINAL_SHA256[:63]
    assert _raises(short)
    for bad_reason in ("svc_lower", "ORCH_X", "SVC_" + "A" * 61):
        for state in (lifecycle.BLOCKED, lifecycle.FAILED):
            inputs = _event_inputs(state, True, True)
            inputs["reason_code"] = bad_reason
            assert _raises(inputs), (state, bad_reason)


EVENT_HAND_STRICTER_THAN_SCHEMA: Final[frozenset[str]] = frozenset(
    {"entered_at_utc:calendar_invalid"}
    | {"entered_at_utc:" + label for label, _value in OUT_OF_RANGE_INSTANTS}
)


def _event_agreement_cases() -> list[tuple[str, dict]]:
    cases: list[tuple[str, dict]] = []
    for state in lifecycle.STATES:
        for terminal, reason in COMBINATIONS:
            label = f"combination:{state}:{int(terminal)}{int(reason)}"
            cases.append((label, _event_inputs(state, terminal, reason)))
    for state, suffix in ((lifecycle.BLOCKED, ""), (lifecycle.FAILED, "_failed")):
        valid = _event_inputs(state, True, True)
        cases.append(("reason_code:valid" + suffix, valid))
        newline = _event_inputs(state, True, True)
        newline["reason_code"] = STAND_IN_REASON + "\n"
        cases.append(("reason_code:trailing_newline" + suffix, newline))
        for bad_label, bad_reason in (
            ("lower", "svc_lower"),
            ("foreign", "ORCH_X"),
            ("too_long", "SVC_" + "A" * 61),
        ):
            bad = _event_inputs(state, True, True)
            bad["reason_code"] = bad_reason
            cases.append((f"reason_code:{bad_label}{suffix}", bad))
    for label, sequence in (("0", 0), ("1", 1), ("9999", 9999), ("10000", 10000), ("true", True)):
        inputs = _event_inputs(lifecycle.VALIDATED, False, False)
        inputs["sequence"] = sequence
        cases.append((f"sequence:{label}", inputs))
    for label, run_id in (("valid", RUN_ID), ("hex63", RUN_ID[:-1]), ("upper", RUN_ID.upper())):
        inputs = _event_inputs(lifecycle.VALIDATED, False, False)
        inputs["run_id"] = run_id
        cases.append((f"run_id:{label}", inputs))
    previous = chain.sha256_hex(MANIFEST_BYTES)
    for label, digest in (("valid", previous), ("upper", previous.upper())):
        inputs = _event_inputs(lifecycle.VALIDATED, False, False)
        inputs["previous_sha256"] = digest
        cases.append((f"previous_sha256:{label}", inputs))
    instants = (
        ("valid", NOW),
        ("offset_form", NOW[:-1] + "+00:00"),
        ("trailing_newline", NOW + "\n"),
        ("calendar_invalid", CALENDAR_INVALID),
        *OUT_OF_RANGE_INSTANTS,
    )
    for label, instant in instants:
        inputs = _event_inputs(lifecycle.VALIDATED, False, False)
        inputs["entered_at_utc"] = instant
        cases.append((f"entered_at_utc:{label}", inputs))
    return cases


def _naive_event(inputs: dict) -> dict:
    """The dict `event_for` would return, assembled from the same inputs without validation."""
    return {"record_kind": chain.EVENT_RECORD_KIND, **inputs}


def test_the_event_builder_agrees_with_its_schema() -> None:
    validator = Draft202012Validator(EVENT_SCHEMA)
    cases = _event_agreement_cases()
    labels = [label for label, _inputs in cases]
    assert len(labels) == len(set(labels))
    for required in (
        "reason_code:trailing_newline",
        "reason_code:trailing_newline_failed",
        *EVENT_HAND_STRICTER_THAN_SCHEMA,
    ):
        assert required in labels, required
    # I1: the guarded schema pattern and the builder's fullmatch both refuse the newline form.
    assert "reason_code:trailing_newline" not in EVENT_HAND_STRICTER_THAN_SCHEMA
    disagreements = {
        label: (not _raises(inputs), validator.is_valid(_naive_event(inputs)))
        for label, inputs in cases
        if (not _raises(inputs)) != validator.is_valid(_naive_event(inputs))
    }
    assert set(disagreements) == set(EVENT_HAND_STRICTER_THAN_SCHEMA), disagreements
    for label in EVENT_HAND_STRICTER_THAN_SCHEMA:
        assert disagreements[label] == (False, True), label
    assert any(validator.is_valid(_naive_event(inputs)) for _label, inputs in cases)
    assert any(not validator.is_valid(_naive_event(inputs)) for _label, inputs in cases)
    for _label, inputs in cases:
        if not _raises(inputs):
            assert validator.is_valid(chain.event_for(**inputs)), inputs


def test_verify_chain_reports_each_planted_defect_with_its_own_code() -> None:
    log = _log((R, V, A, C))
    assert chain.verify_chain(MANIFEST_BYTES, log) == ()

    removed = (log[0], log[2], log[3])
    assert chain.verify_chain(MANIFEST_BYTES, removed) == (("CHAIN_EVENT_MISSING", 2),)

    reordered = (log[0], log[2], log[1], log[3])
    assert chain.verify_chain(MANIFEST_BYTES, reordered) == (("CHAIN_EVENT_REORDERED", 2),)

    altered = (log[0], _altered(log[1], "2026-10-18T13:00:00Z"), log[2], log[3])
    assert altered[1][1] != log[1][1]
    assert chain.verify_chain(MANIFEST_BYTES, altered) == (("CHAIN_EVENT_ALTERED", 2),)

    other_manifest = MANIFEST_BYTES.replace(HAYES_COMMIT.encode(), OTHER_HAYES_COMMIT.encode())
    assert other_manifest != MANIFEST_BYTES
    assert chain.verify_chain(other_manifest, log) == (("CHAIN_MANIFEST_MISMATCH", 1),)

    fork = chain.event_for(
        run_id=RUN_ID,
        sequence=2,
        entered_state=lifecycle.BLOCKED,
        entered_at_utc=_instant(9),
        previous_sha256=chain.sha256_hex(log[0][1]),
        terminal_record_sha256=TERMINAL_SHA256,
        reason_code=STAND_IN_REASON,
    )
    forked = (*log, ("0002-BLOCKED.json", chain.record_bytes(fork)))
    assert chain.verify_chain(MANIFEST_BYTES, forked) == (("CHAIN_EVENT_DUPLICATED", 2),)

    assert chain.verify_chain(MANIFEST_BYTES, _log((R, C))) == (("CHAIN_TRANSITION_ILLEGAL", 2),)
    assert chain.verify_chain(MANIFEST_BYTES, _log((V, A))) == (("CHAIN_TRANSITION_ILLEGAL", 1),)
    left_final = _log((R, V, A, lifecycle.BLOCKED, C))
    assert chain.verify_chain(MANIFEST_BYTES, left_final) == (("CHAIN_TRANSITION_ILLEGAL", 5),)
    assert chain.verify_chain(MANIFEST_BYTES, _log((R, R))) == (("CHAIN_TRANSITION_ILLEGAL", 2),)

    malformed_then_gap = (("CHAIN_EVENT_MALFORMED", 2), ("CHAIN_EVENT_MISSING", 2))
    misnamed = (log[0], ("0002-AUTHORIZED.json", log[1][1]), log[2], log[3])
    assert chain.verify_chain(MANIFEST_BYTES, misnamed) == malformed_then_gap
    loose_bytes = json.dumps(json.loads(log[1][1]), indent=None, sort_keys=True).encode("utf-8")
    assert loose_bytes != log[1][1]
    loose = (log[0], (log[1][0], loose_bytes), log[2], log[3])
    assert chain.verify_chain(MANIFEST_BYTES, loose) == malformed_then_gap


FOREIGN_RUN_ID: Final[str] = "SVC-" + "b" * 64
MIXED_RUN_ID: Final[str] = "SVC-" + "c" * 64


def _log_over(manifest: bytes, run_ids: tuple[str, ...]) -> tuple[tuple[str, bytes], ...]:
    """A chained R, V, A... log from the digest of `manifest`, event N carrying `run_ids[N-1]`."""
    states = (R, V, A, C)[: len(run_ids)]
    previous = chain.sha256_hex(manifest)
    events: list[tuple[str, bytes]] = []
    for sequence, (state, run_id) in enumerate(zip(states, run_ids, strict=True), start=1):
        event = chain.event_for(
            run_id=run_id,
            sequence=sequence,
            entered_state=state,
            entered_at_utc=_instant(sequence),
            previous_sha256=previous,
        )
        data = chain.record_bytes(event)
        events.append((chain.event_name(sequence, state), data))
        previous = chain.sha256_hex(data)
    return tuple(events)


def test_verify_chain_binds_the_log_to_its_manifest() -> None:
    # CR42-02 (review ruling Q2, "New code, fix now"): the manifest must parse as a canonical
    # manifest, also when the log is empty, and every event must carry the manifest's run id.
    assert chain.CHAIN_RUN_MISMATCH == "CHAIN_RUN_MISMATCH"
    assert chain.CHAIN_RUN_MISMATCH in chain.CHAIN_FINDING_CODES
    assert chain.verify_chain(MANIFEST_BYTES, ()) == ()
    assert chain.verify_chain(MANIFEST_BYTES, _log_over(MANIFEST_BYTES, (RUN_ID,) * 3)) == ()

    mismatch = (("CHAIN_MANIFEST_MISMATCH", 1),)
    garbage = b"not a manifest at all"
    assert chain.verify_chain(garbage, _log_over(garbage, (RUN_ID,) * 3)) == mismatch
    assert chain.verify_chain(None, ()) == mismatch
    assert chain.verify_chain(garbage, ()) == mismatch
    assert chain.verify_chain(None, _log((R, V, A))) == mismatch
    bound_nothing = chain.record_bytes(
        {"record_kind": chain.MANIFEST_RECORD_KIND, "run_id": "SVC-" + "d" * 64, "anything": [1]}
    )
    assert chain.verify_chain(bound_nothing, _log_over(bound_nothing, (RUN_ID,) * 3)) == mismatch
    assert chain.verify_chain(bound_nothing, ()) == mismatch
    loose = json.dumps(json.loads(MANIFEST_BYTES), sort_keys=True).encode("utf-8")
    assert loose != MANIFEST_BYTES
    assert chain.verify_chain(loose, _log_over(loose, (RUN_ID,) * 3)) == mismatch
    relabelled = _manifest()
    relabelled["run_id"] = FOREIGN_RUN_ID
    relabelled_bytes = chain.record_bytes(relabelled)
    assert chain.verify_chain(relabelled_bytes, ()) == mismatch

    foreign = _log_over(MANIFEST_BYTES, (FOREIGN_RUN_ID,) * 3)
    assert chain.verify_chain(MANIFEST_BYTES, foreign) == (
        ("CHAIN_RUN_MISMATCH", 1),
        ("CHAIN_RUN_MISMATCH", 2),
        ("CHAIN_RUN_MISMATCH", 3),
    )
    mixed = _log_over(MANIFEST_BYTES, (RUN_ID, MIXED_RUN_ID, RUN_ID))
    assert chain.verify_chain(MANIFEST_BYTES, mixed) == (("CHAIN_RUN_MISMATCH", 2),)


def test_the_tail_limit_of_the_chain_is_pinned() -> None:
    log = _log((R, V, A, C))
    last_altered = (*log[:3], _altered(log[3], "2026-10-18T14:00:00Z"))
    assert last_altered[3][1] != log[3][1]
    assert chain.verify_chain(MANIFEST_BYTES, last_altered) == ()
    assert chain.verify_chain(MANIFEST_BYTES, log[:3]) == ()
    assert chain.__doc__ is not None
    assert "R42-04" in chain.__doc__


def test_current_state_folds_the_entered_states_after_received() -> None:
    assert chain.current_state(_log((R, V, A))) == lifecycle.AUTHORIZED
    assert chain.current_state(_log((R, V, A, lifecycle.BLOCKED))) == lifecycle.BLOCKED
    happy = (R, V, A, C, lifecycle.ACQUIRING, lifecycle.EVALUATING, lifecycle.SEALED)
    assert chain.current_state(_log(happy)) == lifecycle.SEALED
    assert chain.current_state(_log((R,))) == lifecycle.RECEIVED
    assert chain.current_state(()) is None
    assert chain.current_state(_log((V, A))) is None
    assert chain.current_state(_log((R, V, C))) is None
    assert chain.current_state((("0001-RECEIVED.json", b"\xff\xfe"),)) is None


def test_chain_codes_equal_their_names_and_carry_no_outcome_token() -> None:
    codes = chain.CHAIN_FINDING_CODES + chain.JOURNAL_FINDING_CODES
    # 13 at 42-01; CHAIN_RUN_MISMATCH is the one code review ruling CR42-02 added.
    assert len(codes) == 14
    assert len(set(codes)) == len(codes)
    for code in codes:
        assert getattr(chain, code) == code, code
        assert code not in CONTROL_OUTCOMES, code


RETAINED_SET_SHA256: Final[str] = hashlib.sha256(b"stand-in retained set").hexdigest()
RETAINED_MALFORMED: Final[tuple[object, ...]] = (
    RETAINED_SET_SHA256.upper(),
    RETAINED_SET_SHA256[:63],
    42,
    "",
    RETAINED_SET_SHA256 + "\n",
)


def _manifest_with_retained(value: object) -> dict:
    return chain.manifest_for(
        _request(), _authorization(),
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
        retained_set_sha256=value,
    )


def test_the_manifest_binds_a_retained_set_digest_or_null() -> None:
    validator = Draft202012Validator(MANIFEST_SCHEMA)
    plain = _manifest()
    assert plain["retained_set_sha256"] is None
    assert validator.is_valid(plain)
    assert chain.manifest_is_well_formed(plain)
    bound = _manifest_with_retained(RETAINED_SET_SHA256)
    assert bound["retained_set_sha256"] == RETAINED_SET_SHA256
    assert validator.is_valid(bound)
    assert chain.manifest_is_well_formed(bound)
    for bad in RETAINED_MALFORMED:
        with pytest.raises(ValueError):
            _manifest_with_retained(bad)
        planted = copy.deepcopy(plain)
        planted["retained_set_sha256"] = bad
        assert not validator.is_valid(planted), bad
        assert not chain.manifest_is_well_formed(planted), bad
    removed = copy.deepcopy(plain)
    del removed["retained_set_sha256"]
    assert not validator.is_valid(removed)
    assert not chain.manifest_is_well_formed(removed)


def test_retained_binding_ok_is_load_bearing() -> None:
    upper = RETAINED_SET_SHA256.upper()
    planted = _manifest()
    planted["retained_set_sha256"] = upper

    def refused() -> bool:
        try:
            _manifest_with_retained(upper)
        except ValueError:
            return not chain.manifest_is_well_formed(planted)
        return False

    assert refused()
    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(chain, "_retained_binding_ok", lambda _value: True)
        assert _manifest_with_retained(upper)["retained_set_sha256"] == upper
        assert chain.manifest_is_well_formed(planted)
        assert not refused()
    finally:
        patch.undo()
    assert refused()
