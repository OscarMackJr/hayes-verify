"""Phase 42 plan 03, the rejected-request journal: SC4, builder agreement, verifier, legs.

* SC4 / LIFE-05 / D42-17 / D42-19: a stage-1, stage-2 or stage-3 refusal appends exactly one
  `journal/NNNNNN-<CODE>.json` entry, creates no `runs/` directory and consumes no authorization.
  A past entry cannot be rewritten at write time, and an entry altered out of band is reported by
  `verify_journal` and blocks every later journal append.
* D42-20 / R42-03: an entry holds the reason code, the stage, the sha256 of the submitted value's
  canonical text, the request's authorization id when it is well formed, and the instant; never
  the request body.
* R42-02: the journal reason codes are exactly the refusal codes (21 since Phase 67, R67-10); the
  clock code is a caller error and is never journaled.
* R42-04 ("Accept now, anchor in 43"): the journal's backward chain cannot see its own tail; that
  limit is pinned here so a later fix is visible.
* Each journal check is load-bearing, disarmed in memory through the `monkeypatch` fixture
  parameter and restored.

The `verify_journal` tuples are the plan's pre-registered values, derived from the ruled
set-based algorithm. A tuple that does not reproduce is a developer stop, never a reason to tune
the module or the expectation. Every store is made by the test under `tmp_path`, beside a fake
repository root of its own; nothing is written under the real repository.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_store_journal.py
"""

from __future__ import annotations

import collections
import copy
import hashlib
import json
import re
from pathlib import Path
from typing import Final

import pytest
from jsonschema import Draft202012Validator
from test_run_service_authorization import (
    NOW,
    OTHER_AUTHORIZATION_ID,
    OTHER_DIGEST,
    OUT_OF_RANGE_INSTANTS,
    VALID_REQUEST,
)
from test_run_service_store import leg_problems
from test_run_service_store_records import _clean, _listing, _names, _outcome, _store, _submit

import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES
from hayes_verify.run_service_request import (
    AUTHORIZATION_DEFECT_CODES,
    PROFILE_REFUSAL_CODES,
    REQUEST_REFUSAL_CODES,
    canonical_text,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
JOURNAL_SCHEMA: Final[dict] = json.loads(
    (REPO_ROOT / "schemas" / "run_service_journal_entry.schema.json").read_text(encoding="utf-8")
)

GENESIS: Final[str] = "0" * 64
AUTHORIZATION_ID: Final[str] = VALID_REQUEST["run_authorization_id"]
OTHER_INSTANT: Final[str] = "2026-10-17T12:30:00Z"
NOT_GENESIS: Final[str] = hashlib.sha256(b"not the journal genesis").hexdigest()
ENTRY_KEYS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "sequence",
        "reason_code",
        "stage",
        "submitted_sha256",
        "authorization_id",
        "entered_at_utc",
        "previous_sha256",
    }
)
EXPECTED_JOURNAL_FINDING_CODES: Final[tuple[str, ...]] = (
    "JOURNAL_ENTRY_MALFORMED",
    "JOURNAL_ENTRY_MISSING",
    "JOURNAL_ENTRY_REORDERED",
    "JOURNAL_ENTRY_DUPLICATED",
    "JOURNAL_ENTRY_ALTERED",
    "JOURNAL_GENESIS_MISMATCH",
)
EXPECTED_JOURNAL_CODES: Final[list[str]] = [
    "STORE_JOURNAL_NOT_INTACT",
    "STORE_JOURNAL_SEQUENCE_TAKEN",
]
HAND_STRICTER_THAN_SCHEMA: Final[frozenset[str]] = frozenset(
    {"entered_at_utc:calendar_invalid"}
    | {"entered_at_utc:" + label for label, _value in OUT_OF_RANGE_INSTANTS}
)

# The saved original a race driver's wrapper calls; taken once, so wrappers never stack.
_ORIGINAL_JOURNAL_INTACT = store._journal_intact


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def _request(**changes) -> dict:
    request = copy.deepcopy(VALID_REQUEST)
    request.update(changes)
    return request


def _digest_of(value: object) -> str:
    return hashlib.sha256(canonical_text(value).encode("utf-8")).hexdigest()


def _journal_directory(store_root: Path) -> Path:
    return store_root / "journal"


def _read_journal(store_root: Path, repository_root: Path) -> tuple:
    return store.read_journal(store_root=store_root, repository_root=repository_root)


def _refuse(store_root: Path, repository_root: Path, request: object = 42, **overrides) -> str:
    outcome, name = _submit(store_root, repository_root, request, **overrides)
    assert outcome == "REQUEST_JOURNALED", (outcome, name)
    return name


def _three_refusals(store_root: Path, repository_root: Path) -> list[str]:
    return [
        _refuse(store_root, repository_root, 42),
        _refuse(store_root, repository_root, _request(profile_digest=OTHER_DIGEST)),
        _refuse(
            store_root,
            repository_root,
            _request(),
            consumed_ids=frozenset({AUTHORIZATION_ID}),
        ),
    ]


def _built_journal(genesis: str = GENESIS) -> list[tuple[str, bytes]]:
    """A four-entry journal built with the builder, chained from `genesis`."""
    codes = (
        "SVC_REQUEST_NOT_AN_OBJECT",
        "SVC_PROFILE_DIGEST_MISMATCH",
        "SVC_AUTHORIZATION_ABSENT",
        "SVC_REQUEST_UNKNOWN_FIELD",
    )
    entries: list[tuple[str, bytes]] = []
    previous = genesis
    for sequence, code in enumerate(codes, start=1):
        entry = chain.journal_entry_for(
            sequence=sequence,
            reason_code=code,
            submitted=sequence,
            entered_at_utc=NOW,
            previous_sha256=previous,
        )
        data = chain.record_bytes(entry)
        entries.append((chain.journal_entry_name(sequence, code), data))
        previous = hashlib.sha256(data).hexdigest()
    return entries


def _altered(pair: tuple[str, bytes], **changes) -> tuple[str, bytes]:
    """The same entry name with changed, re-canonicalised content."""
    name, data = pair
    document = json.loads(data.decode("utf-8"))
    document.update(changes)
    return name, chain.record_bytes(document)


def _plant_altered_middle_entry(store_root: Path, repository_root: Path) -> None:
    entries = _read_journal(store_root, repository_root)
    name, data = _altered(entries[1], entered_at_utc=OTHER_INSTANT)
    (_journal_directory(store_root) / name).write_bytes(data)


def _journal_outcome(call) -> str:
    """The code of the `StoreRefusedError` that `call` raises, or the entry name it returns."""
    try:
        return call()[1]
    except store.StoreRefusedError as refused:
        return refused.code


# ---------------------------------------------------------------------------------------------
# The reason codes and the pure builder (R42-02, R42-03, D42-20)
# ---------------------------------------------------------------------------------------------


def test_the_journal_stage_map_is_exactly_the_twenty_refusal_codes() -> None:
    """The journal reason codes are exactly the 21 refusal codes: 12 at stage 1, 4 at stage 2
    (SVC_EMS_PIN_SUPERSEDED joined in Phase 67, D67-05) and 5 at stage 3. The node id keeps its
    Phase 42 name by ruling (R67-10)."""
    codes = REQUEST_REFUSAL_CODES + PROFILE_REFUSAL_CODES + AUTHORIZATION_DEFECT_CODES
    assert chain.JOURNAL_REASON_CODES == codes
    assert len(codes) == len(set(codes)) == 21
    assert (len(REQUEST_REFUSAL_CODES), len(PROFILE_REFUSAL_CODES)) == (12, 4)
    assert len(AUTHORIZATION_DEFECT_CODES) == 5
    assert set(chain.STAGE_OF_CODE) == set(codes)
    assert collections.Counter(chain.STAGE_OF_CODE.values()) == {1: 12, 2: 4, 3: 5}
    for code in REQUEST_REFUSAL_CODES:
        assert chain.STAGE_OF_CODE[code] == 1, code
    for code in PROFILE_REFUSAL_CODES:
        assert chain.STAGE_OF_CODE[code] == 2, code
    for code in AUTHORIZATION_DEFECT_CODES:
        assert chain.STAGE_OF_CODE[code] == 3, code
    assert "SVC_CLOCK_INSTANT_INVALID" not in chain.STAGE_OF_CODE
    assert JOURNAL_SCHEMA["properties"]["reason_code"]["enum"] == list(codes)
    assert chain.REASON_CODE_PATTERN == "SVC_[A-Z0-9_]{1,60}"
    for code in codes:
        assert re.fullmatch("SVC_[A-Z0-9_]{1,60}", code) is not None, code


def _leaf_strings(value: object) -> list[str]:
    if isinstance(value, dict):
        return [leaf for item in value.values() for leaf in _leaf_strings(item)]
    if isinstance(value, list):
        return [leaf for item in value for leaf in _leaf_strings(item)]
    return [value] if isinstance(value, str) else []


def test_a_journal_entry_holds_the_refusal_and_never_the_body() -> None:
    defective = _request(unexpected_field="unexpected")
    without_id = _request()
    del without_id["run_authorization_id"]
    cases = (
        ("one_defect", defective, AUTHORIZATION_ID),
        ("list", [1, 2], None),
        ("string", "text", None),
        ("none", None, None),
        ("float", 1.5, None),
        ("lowercase_id", _request(run_authorization_id="rsa-lower"), None),
        ("integer_id", _request(run_authorization_id=42), None),
        ("absent_id", without_id, None),
    )
    body_values = sorted(
        {leaf for leaf in _leaf_strings(VALID_REQUEST) if leaf != AUTHORIZATION_ID}
    )
    assert VALID_REQUEST["target_repository"] in body_values
    assert VALID_REQUEST["commit_sha"] in body_values
    for label, submitted, expected_id in cases:
        entry = chain.journal_entry_for(
            sequence=1,
            reason_code="SVC_REQUEST_UNKNOWN_FIELD",
            submitted=submitted,
            entered_at_utc=NOW,
            previous_sha256=GENESIS,
        )
        assert set(entry) == ENTRY_KEYS, label
        assert entry["submitted_sha256"] == _digest_of(submitted), label
        assert entry["authorization_id"] == expected_id, label
        text = canonical_text(entry)
        for value in body_values:
            assert value not in text, (label, value)
    with pytest.raises(TypeError):
        chain.journal_entry_for(
            sequence=1,
            reason_code="SVC_REQUEST_NOT_AN_OBJECT",
            submitted={1, 2},
            entered_at_utc=NOW,
            previous_sha256=GENESIS,
        )
    for code in ("SVC_CLOCK_INSTANT_INVALID", "SVC_NOPE"):
        with pytest.raises(ValueError):
            chain.journal_entry_for(
                sequence=1,
                reason_code=code,
                submitted=42,
                entered_at_utc=NOW,
                previous_sha256=GENESIS,
            )


def _agreement_cases() -> list[tuple[str, dict]]:
    valid_previous = hashlib.sha256(b"journal agreement previous").hexdigest()
    assert valid_previous.upper() != valid_previous
    base = {
        "sequence": 1,
        "reason_code": "SVC_REQUEST_NOT_AN_OBJECT",
        "submitted": 42,
        "entered_at_utc": NOW,
        "previous_sha256": valid_previous,
    }
    variations: list[tuple[str, str, object]] = [
        *(("reason_code", code, code) for code in chain.JOURNAL_REASON_CODES),
        ("reason_code", "SVC_CLOCK_INSTANT_INVALID", "SVC_CLOCK_INSTANT_INVALID"),
        ("reason_code", "trailing_newline", "SVC_REQUEST_NOT_AN_OBJECT\n"),
        ("sequence", "0", 0),
        ("sequence", "1", 1),
        ("sequence", "999999", 999999),
        ("sequence", "1000000", 1000000),
        ("sequence", "true", True),
        ("previous_sha256", "valid", valid_previous),
        ("previous_sha256", "uppercase", valid_previous.upper()),
        ("previous_sha256", "hex63", valid_previous[:63]),
        ("entered_at_utc", "valid", NOW),
        ("entered_at_utc", "plus_offset", "2026-10-17T12:00:00+00:00"),
        ("entered_at_utc", "trailing_newline", NOW + "\n"),
        ("entered_at_utc", "calendar_invalid", "2026-02-30T00:00:00Z"),
        *(("entered_at_utc", label, value) for label, value in OUT_OF_RANGE_INSTANTS),
    ]
    return [(f"{field}:{label}", {**base, field: value}) for field, label, value in variations]


def _naive_entry(inputs: dict) -> dict:
    """The entry a builder with no checks would write from the same inputs."""
    return {
        "record_kind": "RUN_SERVICE_JOURNAL_ENTRY",
        "sequence": inputs["sequence"],
        "reason_code": inputs["reason_code"],
        "stage": chain.STAGE_OF_CODE.get(inputs["reason_code"], 1),
        "submitted_sha256": _digest_of(inputs["submitted"]),
        "authorization_id": None,
        "entered_at_utc": inputs["entered_at_utc"],
        "previous_sha256": inputs["previous_sha256"],
    }


def test_the_journal_builder_agrees_with_its_schema() -> None:
    validator = Draft202012Validator(JOURNAL_SCHEMA)
    cases = _agreement_cases()
    labels = [label for label, _inputs in cases]
    assert len(labels) == len(set(labels)) == 22 + 1 + 5 + 3 + 4 + 6
    for required in (
        "reason_code:trailing_newline",
        "reason_code:SVC_CLOCK_INSTANT_INVALID",
        *HAND_STRICTER_THAN_SCHEMA,
    ):
        assert required in labels, required
    assert "reason_code:trailing_newline" not in HAND_STRICTER_THAN_SCHEMA

    def builder_accepts(inputs: dict) -> bool:
        try:
            entry = chain.journal_entry_for(**inputs)
        except ValueError:
            return False
        assert validator.is_valid(entry), inputs
        return True

    verdicts = {
        label: (builder_accepts(inputs), validator.is_valid(_naive_entry(inputs)))
        for label, inputs in cases
    }
    disagreements = {label: pair for label, pair in verdicts.items() if pair[0] != pair[1]}
    assert set(disagreements) == set(HAND_STRICTER_THAN_SCHEMA), disagreements
    for label in HAND_STRICTER_THAN_SCHEMA:
        assert disagreements[label] == (False, True), label
    assert verdicts["reason_code:trailing_newline"] == (False, False)
    assert any(pair == (True, True) for pair in verdicts.values())
    assert any(pair == (False, False) for pair in verdicts.values())

    # I1: the authorization id is derived, never refused; neither side carries a newline form.
    newline_id = AUTHORIZATION_ID + "\n"
    naive = _naive_entry(cases[0][1])
    assert validator.is_valid({**naive, "authorization_id": AUTHORIZATION_ID})
    assert not validator.is_valid({**naive, "authorization_id": newline_id})
    derived = chain.journal_entry_for(
        sequence=1,
        reason_code="SVC_RUN_AUTHORIZATION_ID_INVALID",
        submitted=_request(run_authorization_id=newline_id),
        entered_at_utc=NOW,
        previous_sha256=GENESIS,
    )
    assert derived["authorization_id"] is None
    assert validator.is_valid(derived)


def test_the_journal_schema_ties_the_stage_to_the_reason_code() -> None:
    # WR42-04 (review ruling Q3): a stage that is not its reason code's is refused by the schema,
    # as `verify_journal` already refuses it (the `stage_changed` plant).
    validator = Draft202012Validator(JOURNAL_SCHEMA)
    verdicts: dict[tuple[str, int], tuple[bool, bool]] = {}
    for code in chain.JOURNAL_REASON_CODES:
        entry = chain.journal_entry_for(
            sequence=1,
            reason_code=code,
            submitted=42,
            entered_at_utc=NOW,
            previous_sha256=GENESIS,
        )
        for stage in (1, 2, 3):
            document = {**entry, "stage": stage}
            pair = (chain.journal_entry_name(1, code), chain.record_bytes(document))
            hand = chain.verify_journal((pair,)) == ()
            verdicts[(code, stage)] = (validator.is_valid(document), hand)
    disagreements = {key: pair for key, pair in verdicts.items() if pair[0] != pair[1]}
    assert disagreements == {}, disagreements
    accepted = sorted(key for key, pair in verdicts.items() if pair == (True, True))
    ruled = sorted((code, chain.STAGE_OF_CODE[code]) for code in chain.JOURNAL_REASON_CODES)
    assert accepted == ruled
    assert len(verdicts) == 63 and len(accepted) == 21


# ---------------------------------------------------------------------------------------------
# verify_journal over planted defects (D42-19) and the tail limit (R42-04)
# ---------------------------------------------------------------------------------------------


def test_verify_journal_reports_each_planted_defect() -> None:
    entries = _built_journal()
    first, second, third, fourth = entries
    duplicate = chain.journal_entry_for(
        sequence=2,
        reason_code="SVC_EMS_PIN_MISMATCH",
        submitted="a second entry at sequence 2",
        entered_at_utc=NOW,
        previous_sha256=hashlib.sha256(first[1]).hexdigest(),
    )
    duplicate_pair = (
        chain.journal_entry_name(2, "SVC_EMS_PIN_MISMATCH"),
        chain.record_bytes(duplicate),
    )
    plants = {
        "clean": (tuple(entries), ()),
        "removed": ((first, third, fourth), (("JOURNAL_ENTRY_MISSING", 2),)),
        "reordered": ((first, third, second, fourth), (("JOURNAL_ENTRY_REORDERED", 2),)),
        "altered": (
            (first, _altered(second, entered_at_utc=OTHER_INSTANT), third, fourth),
            (("JOURNAL_ENTRY_ALTERED", 2),),
        ),
        "genesis": (tuple(_built_journal(NOT_GENESIS)), (("JOURNAL_GENESIS_MISMATCH", 1),)),
        "duplicated": (
            (first, second, third, fourth, duplicate_pair),
            (("JOURNAL_ENTRY_DUPLICATED", 2),),
        ),
        "stage_changed": (
            (first, _altered(second, stage=3), third, fourth),
            (("JOURNAL_ENTRY_MALFORMED", 2), ("JOURNAL_ENTRY_MISSING", 2)),
        ),
    }
    observed = {label: chain.verify_journal(planted) for label, (planted, _e) in plants.items()}
    expected = {label: wanted for label, (_planted, wanted) in plants.items()}
    assert observed == expected


def test_the_tail_limit_of_the_journal_is_pinned() -> None:
    entries = _built_journal()
    altered_tail = (*entries[:3], _altered(entries[3], entered_at_utc=OTHER_INSTANT))
    assert altered_tail[3][1] != entries[3][1]
    assert chain.verify_journal(altered_tail) == ()
    assert chain.verify_journal(tuple(entries[:3])) == ()


def test_journal_codes_equal_their_names_and_carry_no_outcome_token() -> None:
    assert chain.JOURNAL_FINDING_CODES == EXPECTED_JOURNAL_FINDING_CODES
    for code in EXPECTED_JOURNAL_FINDING_CODES:
        assert getattr(chain, code) == code, code
    for code in EXPECTED_JOURNAL_CODES:
        assert getattr(store, code) == code, code
    codes = EXPECTED_JOURNAL_FINDING_CODES + tuple(EXPECTED_JOURNAL_CODES)
    assert len(set(codes)) == len(codes) == 8
    for code in codes:
        assert code not in CONTROL_OUTCOMES, code


# ---------------------------------------------------------------------------------------------
# SC4 through the store: one entry per refusal, no run, nothing consumed (D42-17, LIFE-05)
# ---------------------------------------------------------------------------------------------


def test_each_refusal_stage_appends_one_journal_entry_and_no_run(tmp_path: Path) -> None:
    stages = (
        (1, "SVC_REQUEST_NOT_AN_OBJECT", 42, frozenset()),
        (2, "SVC_PROFILE_DIGEST_MISMATCH", _request(profile_digest=OTHER_DIGEST), frozenset()),
        (3, "SVC_AUTHORIZATION_ALREADY_CONSUMED", _request(), frozenset({AUTHORIZATION_ID})),
    )
    for stage, code, request, consumed_ids in stages:
        store_root, repository_root = _store(tmp_path)
        name = f"000001-{code}.json"
        outcome = _submit(store_root, repository_root, request, consumed_ids=consumed_ids)
        assert outcome == ("REQUEST_JOURNALED", name), stage
        assert _listing(store_root) == ["journal", f"journal/{name}"], stage
        assert not (store_root / "runs").exists()
        entries = _read_journal(store_root, repository_root)
        assert [entry_name for entry_name, _data in entries] == [name]
        entry = json.loads(entries[0][1].decode("utf-8"))
        assert entry["stage"] == stage
        assert entry["reason_code"] == code
        assert entry["sequence"] == 1
        assert entry["previous_sha256"] == GENESIS
        assert entry["entered_at_utc"] == NOW
        assert entry["submitted_sha256"] == _digest_of(request)
        assert entry["authorization_id"] == (None if request == 42 else AUTHORIZATION_ID)
        assert chain.verify_journal(entries) == ()


def test_read_journal_round_trips_a_journaled_refusal(tmp_path: Path) -> None:
    """W2 / D49-05: `read_journal` is the operator and test read side of the journal; by design
    no service code consumes it. A refusal journaled at submission reads back as exactly one
    `(name, bytes)` entry holding the journal file's own bytes and the refusal's code."""
    store_root, repository_root = _store(tmp_path)
    name = _refuse(store_root, repository_root, 42)
    entries = _read_journal(store_root, repository_root)
    assert len(entries) == 1
    assert _names(_journal_directory(store_root)) == [name]
    entry_name, data = entries[0]
    assert entry_name == name
    assert data == (_journal_directory(store_root) / name).read_bytes()
    assert json.loads(data.decode("utf-8"))["reason_code"] == "SVC_REQUEST_NOT_AN_OBJECT"


def test_a_refusal_consumes_no_authorization(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    ledger = frozenset({OTHER_AUTHORIZATION_ID})
    snapshot = set(ledger)
    first = _refuse(
        store_root, repository_root, _request(unexpected_field="x"), consumed_ids=ledger
    )
    second = _refuse(
        store_root, repository_root, _request(profile_digest=OTHER_DIGEST), consumed_ids=ledger
    )
    assert first == "000001-SVC_REQUEST_UNKNOWN_FIELD.json"
    assert second == "000002-SVC_PROFILE_DIGEST_MISMATCH.json"
    for _name, data in _read_journal(store_root, repository_root):
        assert json.loads(data.decode("utf-8"))["authorization_id"] == AUTHORIZATION_ID
    assert set(ledger) == snapshot
    assert type(ledger) is frozenset
    held = ledger
    outcome, run_id = _submit(store_root, repository_root, _request(), consumed_ids=held)
    assert outcome == "RUN_OPENED"
    assert held is ledger
    assert set(ledger) == snapshot
    assert _names(store_root) == ["journal", "runs"]
    assert _names(store_root / "runs") == [run_id]
    for relative in _listing(store_root):
        assert relative.startswith(("journal", f"runs/{run_id}")) or relative == "runs", relative
        lowered = relative.casefold()
        assert "ledger" not in lowered and "consum" not in lowered, relative
    assert _names(_journal_directory(store_root)) == [first, second]


def test_journal_entries_chain_from_the_genesis_constant(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    names = _three_refusals(store_root, repository_root)
    assert [name[:7] for name in names] == ["000001-", "000002-", "000003-"]
    entries = _read_journal(store_root, repository_root)
    assert [name for name, _data in entries] == names
    assert chain.JOURNAL_GENESIS_SHA256 == GENESIS
    documents = [json.loads(data.decode("utf-8")) for _name, data in entries]
    cited = [GENESIS] + [hashlib.sha256(data).hexdigest() for _name, data in entries[:-1]]
    assert [document["previous_sha256"] for document in documents] == cited
    for (name, data), document in zip(entries, documents, strict=True):
        assert data == chain.record_bytes(document), name
    assert chain.verify_journal(entries) == ()
    validator = Draft202012Validator(JOURNAL_SCHEMA)
    for document in documents:
        assert validator.is_valid(document), document


def test_a_past_journal_entry_cannot_be_rewritten(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    names = _three_refusals(store_root, repository_root)
    journal_directory = _journal_directory(store_root)
    entries = _read_journal(store_root, repository_root)
    second_path = journal_directory / entries[1][0]
    original = second_path.read_bytes()
    other = chain.record_bytes(
        chain.journal_entry_for(
            sequence=2,
            reason_code="SVC_EMS_PIN_MISMATCH",
            submitted="other",
            entered_at_utc=NOW,
            previous_sha256=hashlib.sha256(entries[0][1]).hexdigest(),
        )
    )
    with pytest.raises(store.StoreRefusedError) as raised:
        store._publish_exclusive(other, record_path=second_path)
    assert raised.value.code == "STORE_RECORD_EXISTS"
    assert second_path.read_bytes() == original
    assert _names(journal_directory) == names

    _plant_altered_middle_entry(store_root, repository_root)
    assert second_path.read_bytes() != original
    planted = _read_journal(store_root, repository_root)
    assert chain.verify_journal(planted) == (("JOURNAL_ENTRY_ALTERED", 2),)
    assert _outcome(lambda: _submit(store_root, repository_root, 42)) == (
        "STORE_JOURNAL_NOT_INTACT"
    )
    assert _names(journal_directory) == names
    assert len(_names(journal_directory)) == 3


# ---------------------------------------------------------------------------------------------
# Load-bearing journal legs (in-memory disarm, rule 11)
# ---------------------------------------------------------------------------------------------


def _drive_store_journal_not_intact(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
    store_root, repository_root = _store(tmp_path)
    _three_refusals(store_root, repository_root)
    _plant_altered_middle_entry(store_root, repository_root)
    return _journal_outcome(lambda: _submit(store_root, repository_root, 42))


def _drive_store_journal_sequence_taken(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
    store_root, repository_root = _store(tmp_path)
    _refuse(store_root, repository_root, 42)
    journal_directory = _journal_directory(store_root)

    def racing(*arguments, **keywords) -> bool:
        plant = journal_directory / "000002-SVC_REQUEST_NOT_AN_OBJECT.json"
        plant.write_bytes(b"race plant\n")
        return _ORIGINAL_JOURNAL_INTACT(*arguments, **keywords)

    monkeypatch.setattr(store, "_journal_intact", racing)
    return _journal_outcome(lambda: _submit(store_root, repository_root, 42))


JOURNAL_LEGS: Final[tuple] = tuple(
    (code, predicate_name, globals()["_drive_" + code.lower()])
    for code, predicate_name in store._JOURNAL_CHECKS
)


@pytest.mark.parametrize(
    ("code", "predicate_name", "driver"), JOURNAL_LEGS, ids=[leg[0] for leg in JOURNAL_LEGS]
)
def test_each_journal_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, code: str, predicate_name: str, driver
) -> None:
    assert (code, predicate_name) in store._JOURNAL_CHECKS
    before = driver(tmp_path, monkeypatch)
    monkeypatch.setattr(store, predicate_name, lambda *_a, **_k: True)
    disarmed = driver(tmp_path, monkeypatch)
    monkeypatch.undo()
    restored = driver(tmp_path, monkeypatch)
    assert before == code, (before, code)
    assert disarmed != code, (disarmed, code)
    assert restored == code, (restored, code)


def test_every_journal_code_has_exactly_one_leg() -> None:
    declared = set(store._JOURNAL_CHECKS)
    problems = leg_problems(JOURNAL_LEGS, declared)
    assert _clean(problems), problems
    assert len(JOURNAL_LEGS) == 2
    assert [code for code, _predicate, _driver in JOURNAL_LEGS] == EXPECTED_JOURNAL_CODES
    duplicated = leg_problems(JOURNAL_LEGS + (JOURNAL_LEGS[0],), declared)
    assert duplicated["duplicated"] == [(JOURNAL_LEGS[0][0], JOURNAL_LEGS[0][1])], duplicated
    missing = leg_problems(JOURNAL_LEGS[1:], declared)
    assert missing["unlegged"] == [(JOURNAL_LEGS[0][0], JOURNAL_LEGS[0][1])], missing
    assert not _clean(duplicated)
    assert not _clean(missing)


# ---------------------------------------------------------------------------------------------
# The authorization id (R42-03) and a non-JSON request
# ---------------------------------------------------------------------------------------------


def test_the_journal_records_the_requests_authorization_id_only_when_well_formed(
    tmp_path: Path,
) -> None:
    store_root, repository_root = _store(tmp_path)
    names = [
        _refuse(store_root, repository_root, _request(run_authorization_id=OTHER_AUTHORIZATION_ID)),
        _refuse(store_root, repository_root, 42),
        _refuse(store_root, repository_root, _request(run_authorization_id="rsa-x")),
    ]
    assert names == [
        "000001-SVC_AUTHORIZATION_ABSENT.json",
        "000002-SVC_REQUEST_NOT_AN_OBJECT.json",
        "000003-SVC_RUN_AUTHORIZATION_ID_INVALID.json",
    ]
    entries = _read_journal(store_root, repository_root)
    recorded = [json.loads(data.decode("utf-8"))["authorization_id"] for _name, data in entries]
    assert OTHER_AUTHORIZATION_ID != AUTHORIZATION_ID
    assert recorded == [OTHER_AUTHORIZATION_ID, None, None]
    assert chain.verify_journal(entries) == ()


def test_an_unreadable_journal_entry_refuses_with_store_journal_not_intact(tmp_path: Path) -> None:
    # WR42-05 (review rulings Q3, Q4): a read failure under journal/ is a StoreRefusedError.
    store_root, repository_root = _store(tmp_path)
    first = _refuse(store_root, repository_root, 42)
    journal_directory = _journal_directory(store_root)
    (journal_directory / "000009-X.json").mkdir()
    before = _names(journal_directory)
    outcomes = []
    for call in (
        lambda: _read_journal(store_root, repository_root),
        lambda: _submit(store_root, repository_root, 42),
    ):
        with pytest.raises(store.StoreRefusedError) as raised:
            call()
        outcomes.append((raised.value.code, raised.value.detail))
    for code, detail in outcomes:
        assert code == "STORE_JOURNAL_NOT_INTACT"
        assert detail.startswith("read: ") and "Error" in detail, detail
        assert str(journal_directory) not in detail and "000009" not in detail, detail
    assert _names(journal_directory) == before == sorted([first, "000009-X.json"])
    assert not (store_root / "runs").exists()


def test_a_non_json_request_raises_before_any_write(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    with pytest.raises(TypeError):
        _submit(store_root, repository_root, {1, 2})
    assert _listing(store_root) == []
