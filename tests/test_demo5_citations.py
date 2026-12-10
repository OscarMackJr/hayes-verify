"""Phase 77 plan 01: the citation mechanism of the DEMO-5 Markdown report (demo5_citations).

What this proves.
* D77-04: the inline claim form is demo0_report's. The pattern text (held as text, R77-E1) and
  the rendered claims equal demo0_report's over str, int, None, list, dict and a non-ASCII str;
  test_the_claim_form_parity_is_load_bearing is the leg: an in-memory one-character plant makes
  the parity predicate false, and it is true again after (CR77-WR-04).
* D77-01: a store citation is `runs/<run_id>/<file>#<pointer>`, built only from a run-service run
  id and a fixed record name; a drive-shaped run id or a `../` file name is refused, so a
  citation never carries a store root.
* D77-02: derivation citations `derive:<name>[/<arg>...]` parse back to their parts; an empty or
  upper-case name, a backtick, a `#`, a `**` or a missing prefix is refused.
* D5TRACE-01: a store citation resolves only as a key of the caller's records map. `..`, a drive
  path, a leading slash, a backslash, an unknown file, another run id and an empty path half are
  each refused, every refusal next to its positive control; the closed-set rule is load-bearing
  (an in-memory disarm of `_record_bytes` lets the `..` plant resolve, and `undo` refuses it
  again). Pointers walk strictly per RFC 6901.

Every plant is made in memory; nothing outside the repository is read.

Reproduction (never a bare interpreter, T-1-28):
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_citations.py
"""

from __future__ import annotations

import json

import pytest

from hayes_verify import demo0_report, run_service_chain
from hayes_verify import demo5_citations as citations

RID = "SVC-" + "a" * 64
OTHER_RID = "SVC-" + "b" * 64
VALID_PATH = "runs/" + RID + "/manifest.json"
VALID = VALID_PATH + "#/run_id"
RECORDS = {VALID_PATH: json.dumps({"run_id": RID}, sort_keys=True).encode("utf-8")}
VALUES = ("x", 14, None, ["a", 1], {"b": 1, "a": 2}, "caf" + chr(233))
POINTER_DOCUMENT = {"a": [1, 2], "s": "x"}


def _code_of(call, *arguments) -> str:
    with pytest.raises(citations.CitationRefused) as caught:
        call(*arguments)
    return caught.value.code


def test_the_claim_form_is_demo0_reports() -> None:
    assert citations.CLAIM_PATTERN_TEXT == demo0_report.CLAIM_PATTERN.pattern
    for value in VALUES:
        assert citations.render_claim(value, "c") == demo0_report.render_claim(value, "c")
        assert citations.render_claim_value(value) == demo0_report.render_claim_value(value)
    assert citations.RUN_ID_PATTERN == run_service_chain.RUN_ID_PATTERN
    planted = "X" + citations.CLAIM_PATTERN_TEXT[1:]
    assert planted != citations.CLAIM_PATTERN_TEXT
    assert planted != demo0_report.CLAIM_PATTERN.pattern


def test_a_rendered_claim_is_extracted_back() -> None:
    for value in VALUES:
        text = "a " + citations.render_claim(value, "runs/x#/y") + " b"
        claims = citations.extract_claims(text)
        assert claims == demo0_report.extract_claims(text)
        assert len(claims) == 1
        assert claims[0]["printed"] == citations.render_claim_value(value)
        assert claims[0]["citation"] == "runs/x#/y"
        assert claims[0]["offset"] == 2


def test_the_pointer_walk_follows_rfc_6901() -> None:
    document = {"a": [1, 2], "s": "x", "m~n": 1, "a/b": 2, "": 7}
    assert citations.walk_pointer(document, "") is document
    assert citations.walk_pointer(document, "/a/0") == 1
    assert citations.walk_pointer(document, "/a~1b") == 2
    assert citations.walk_pointer(document, "/m~0n") == 1
    assert citations.walk_pointer(document, "/") == 7


@pytest.mark.parametrize(
    "pointer",
    [
        pytest.param("a", id="no-leading-slash"),
        pytest.param("/a/01", id="leading-zero"),
        pytest.param("/a/-1", id="negative"),
        pytest.param("/a/ 1", id="spaced"),
        pytest.param("/a/5", id="out-of-range"),
        pytest.param("/missing", id="missing-key"),
        pytest.param("/s/x", id="through-scalar"),
        pytest.param("/", id="empty-key-absent"),
    ],
)
def test_a_malformed_pointer_is_refused(pointer: str) -> None:
    assert citations.walk_pointer(POINTER_DOCUMENT, "/a/1") == 2
    code = _code_of(citations.walk_pointer, POINTER_DOCUMENT, pointer)
    assert code == citations.CITATION_POINTER_INVALID


@pytest.mark.parametrize(
    "citation",
    [
        pytest.param("runs/" + RID + "/../manifest.json#/run_id", id="dotdot"),
        pytest.param("C" + ":/" + VALID, id="drive"),
        pytest.param("/" + VALID, id="leading-slash"),
        pytest.param(VALID_PATH.replace("/", chr(92)) + "#/run_id", id="backslash"),
        pytest.param("runs/" + RID + "/other.json#/run_id", id="unknown-file"),
        pytest.param("runs/" + OTHER_RID + "/manifest.json#/run_id", id="other-run-id"),
        pytest.param("#/run_id", id="empty-path-half"),
    ],
)
def test_a_citation_outside_the_run_records_is_refused(citation: str) -> None:
    assert citations.resolve_store_citation(VALID, RECORDS) == RID
    code = _code_of(citations.resolve_store_citation, citation, RECORDS)
    assert code == citations.CITATION_NOT_IN_RUN_RECORDS


def test_unparseable_record_bytes_are_refused() -> None:
    assert citations.resolve_store_citation(VALID, RECORDS) == RID
    code = _code_of(citations.resolve_store_citation, VALID, {VALID_PATH: b"{"})
    assert code == citations.CITATION_RECORD_UNREADABLE


def test_a_store_citation_is_built_only_from_a_run_id_and_a_known_file() -> None:
    built = citations.store_citation(RID, "terminal.json", "control_accounting", 3, "outcome")
    assert built == "runs/" + RID + "/terminal.json#/control_accounting/3/outcome"
    assert citations.store_citation(RID, "package.json", "a/b~c").endswith("#/a~1b~0c")
    event = citations.store_citation(RID, "events/0001-RECEIVED.json", "entered_state")
    assert event == "runs/" + RID + "/events/0001-RECEIVED.json#/entered_state"
    refused = [
        ("SVC-" + "a" * 63, "manifest.json"),
        ("svc-" + "a" * 64, "manifest.json"),
        ("C" + ":/" + "x", "manifest.json"),
        (RID, "../manifest.json"),
        (RID, "events/1-RECEIVED.json"),
        (RID, "other.json"),
    ]
    for run_id, file_name in refused:
        code = _code_of(citations.store_citation, run_id, file_name, "run_id")
        assert code == citations.CITATION_FORM_INVALID


def test_a_derivation_citation_parses() -> None:
    assert citations.derive_citation("control_count") == "derive:control_count"
    origin = citations.derive_citation("origin_count", "synthetic fixture")
    assert origin == "derive:origin_count/synthetic fixture"
    parsed = citations.parse_derivation("derive:record_origin/EMS-CTRL-033/0")
    assert parsed == ("record_origin", ("EMS-CTRL-033", "0"))
    for name, args in (
        ("control_count", ()),
        ("origin_count", ("synthetic fixture",)),
        ("record_origin", ("EMS-CTRL-033", "0")),
    ):
        built = citations.derive_citation(name, *args)
        assert citations.parse_derivation(built) == (name, args)


@pytest.mark.parametrize(
    "citation",
    [
        pytest.param("derive:", id="empty-name"),
        pytest.param("derive:Control_count", id="upper-case"),
        pytest.param("derive:x/a" + chr(96) + "b", id="backtick"),
        pytest.param("derive:x/a#b", id="hash"),
        pytest.param("derive:x/a**b", id="double-star"),
        pytest.param("control_count", id="missing-prefix"),
    ],
)
def test_a_malformed_derivation_citation_is_refused(citation: str) -> None:
    assert citations.parse_derivation("derive:x/ab") == ("x", ("ab",))
    code = _code_of(citations.parse_derivation, citation)
    assert code == citations.CITATION_FORM_INVALID


def test_the_closed_set_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    plant = "runs/" + RID + "/../manifest.json#/run_id"
    armed = _code_of(citations.resolve_store_citation, plant, RECORDS)
    assert armed == citations.CITATION_NOT_IN_RUN_RECORDS
    only_value = next(iter(RECORDS.values()))

    def stand_in(records, path: str) -> bytes:
        return only_value

    monkeypatch.setattr(citations, "_record_bytes", stand_in)
    assert citations.resolve_store_citation(plant, RECORDS) == RID
    monkeypatch.undo()
    restored = _code_of(citations.resolve_store_citation, plant, RECORDS)
    assert restored == citations.CITATION_NOT_IN_RUN_RECORDS


# ---------------------------------------------------------------------------------------------
# Phase 81 plan 03: CR77-WR-04, the claim-form parity is a named, load-bearing predicate.
# ---------------------------------------------------------------------------------------------


def _claim_form_parity() -> bool:
    """True exactly when the claim pattern text is demo0_report's (D77-04)."""
    return citations.CLAIM_PATTERN_TEXT == demo0_report.CLAIM_PATTERN.pattern


def test_the_claim_form_parity_is_load_bearing() -> None:
    assert _claim_form_parity() is True
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(citations, "CLAIM_PATTERN_TEXT", "X" + citations.CLAIM_PATTERN_TEXT[1:])
        assert _claim_form_parity() is False
    assert _claim_form_parity() is True
