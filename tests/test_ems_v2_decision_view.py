"""EVIEW-01, SC2 and SC3 (plan 61-03): the committed EMS 2.0.3 decision view.

It regenerates the committed decision view from the vendored v2 copy and the Phase 60 target
record through `hayes_verify.ems_v2_decision_reader.render_decision_view` and compares bytes
(D61-06). The expected figures are pre-registered literals (61-01, Common) and an independent
count of the copy computed here, never a value read back from the reader. Three in-memory legs
show that the view follows the copy and the record. It reads no planning record and rules on
nothing.

Writer (the only way the view is written, from the repository root):
    ./.venv/Scripts/python.exe -B -c "import sys; sys.path.insert(0, 'tests'); \
        import test_ems_v2_decision_view as m; m.write_decision_view()"

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_ems_v2_decision_view.py
"""

from __future__ import annotations

import collections
import hashlib
import json
import os
from collections.abc import Callable
from pathlib import Path
from typing import Final

import pytest

import hayes_verify.ems_v2_decision_reader as reader

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
VIEW: Final[str] = "docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md"
VIEW_PATH: Final[Path] = REPO_ROOT / VIEW
COPY: Final[str] = "docs/ems_v2/ems_v2_applicability_authority_2_0_3.json"
SIDECAR: Final[str] = COPY + ".git-blob"
RECORD: Final[str] = "docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json"

EXPECTED_BLOB: Final[str] = "e8637ed0aa94f616be1edcb96edb65a4d5a6843e"
EXPECTED_STATE_COUNTS: Final[dict[str, int]] = {
    "RULE_PUBLISHED": 3,
    "NO_RULE_WILL_BE_PUBLISHED": 18,
    "NOT_YET_DECIDED": 59,
}
EXPECTED_RESULT_COUNTS: Final[dict[str, int]] = {
    "APPLICABLE": 21,
    "NOT_APPLICABLE": 0,
    "APPLICABILITY_UNRESOLVED": 59,
}
NO_RULE_IDS: Final[tuple[str, ...]] = tuple(
    f"EMS-CTRL-{n:03d}"
    for n in (9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 33, 42, 62, 75, 79)
)
PRODUCTION_RULE: Final[str] = (
    '{"combination":"ALL_CONDITIONS_MUST_MATCH",'
    '"conditions":[{"field":"production","state":"KNOWN_FALSE"}]}'
)
AI_RULE: Final[str] = (
    '{"combination":"ALL_CONDITIONS_MUST_MATCH",'
    '"conditions":[{"field":"ai_enabled","state":"KNOWN_FALSE"}]}'
)
RULE_IDS: Final[dict[str, str]] = {
    "EMS-CTRL-030": PRODUCTION_RULE,
    "EMS-CTRL-039": PRODUCTION_RULE,
    "EMS-CTRL-052": AI_RULE,
}
ALWAYS: Final[str] = "ALWAYS"
ALL_MET: Final[str] = "ALL_NAMED_FIELDS_KNOWN_AND_ALL_CONDITIONS_MET"
NOT_ALL_MET: Final[str] = "ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET"
TITLE: Final[str] = "# EMS 2.0.3 decision view (Hayes)"

Edit = Callable[[dict], None]


def _copy() -> tuple[dict, bytes]:
    """The vendored copy parsed here, independent of the reader, and its bytes."""
    raw = (REPO_ROOT / COPY).read_bytes()
    return json.loads(raw), raw


def _record() -> dict:
    return json.loads((REPO_ROOT / RECORD).read_bytes())


def _render(inputs: reader.ReaderInputs) -> bytes:
    return reader.render_decision_view(reader.read_decisions(inputs))


def _real() -> bytes:
    """REAL: the view rendered from the repository inputs (proved equal to the committed view)."""
    return _render(reader.load_inputs(REPO_ROOT))


def _rows(view: bytes) -> list[list[str]]:
    """The table rows after the `|---|` line, each split into its cells."""
    lines = view.decode("ascii").split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith("|---|"))
    rows: list[list[str]] = []
    for line in lines[start + 1 :]:
        if not line:
            continue
        assert line.startswith("| ") and line.endswith(" |"), line
        rows.append(line[2:-2].split(" | "))
    return rows


def _header(view: bytes) -> dict[str, str]:
    """The `key: value` lines (the third block, before the blank line that ends it)."""
    blocks = view.decode("ascii").split("\n\n")
    header: dict[str, str] = {}
    for line in blocks[2].split("\n"):
        key, sep, value = line.partition(": ")
        assert sep, line
        assert key not in header, key
        header[key] = value
    return header


def _rows_by_id(view: bytes) -> dict[str, list[str]]:
    return {row[0]: row for row in _rows(view)}


def _with_doc(inputs: reader.ReaderInputs, edit: Edit) -> reader.ReaderInputs:
    """The copy edited in memory, re-serialised, with the sidecar recomputed for the new bytes."""
    doc = json.loads(inputs.authority_bytes)
    edit(doc)
    data = (json.dumps(doc, indent=2, sort_keys=True) + "\n").encode("utf-8")
    sidecar = (reader.blob_id(data) + "\n").encode("ascii")
    return inputs._replace(authority_bytes=data, sidecar_bytes=sidecar)


def _with_record(inputs: reader.ReaderInputs, edit: Edit) -> reader.ReaderInputs:
    """The record edited in memory, re-serialised with its key order kept."""
    record = json.loads(inputs.record_bytes)
    edit(record)
    data = (json.dumps(record, indent=2) + "\n").encode("utf-8")
    return inputs._replace(record_bytes=data)


def _compact(rule: object) -> str:
    if rule is None:
        return "none"
    return json.dumps(rule, sort_keys=True, separators=(",", ":"))


def write_decision_view() -> None:
    """Write the generated decision view (encoded first, then a temp file and `os.replace`)."""
    data = _render(reader.load_inputs(REPO_ROOT))
    temp = VIEW_PATH.with_name(VIEW_PATH.name + ".tmp")
    temp.write_bytes(data)
    os.replace(temp, VIEW_PATH)


def test_the_pre_registered_figures_hold() -> None:
    read = reader.read_decisions(reader.load_inputs(REPO_ROOT))
    assert dict(read.state_counts) == EXPECTED_STATE_COUNTS
    assert dict(read.result_counts) == EXPECTED_RESULT_COUNTS
    assert len(read.decisions) == 80
    assert len(NO_RULE_IDS) == 18
    seen: set[str] = set()
    for decision in read.decisions:
        cid = decision.control_id
        if cid in RULE_IDS:
            assert decision.decision_state == "RULE_PUBLISHED", cid
            assert decision.result == "APPLICABLE", cid
            assert decision.resolution_condition == NOT_ALL_MET, cid
            assert decision.not_applicable_rule == RULE_IDS[cid], cid
            seen.add(cid)
        elif cid in NO_RULE_IDS:
            assert decision.decision_state == "NO_RULE_WILL_BE_PUBLISHED", cid
            assert decision.result == "APPLICABLE", cid
            assert decision.resolution_condition == ALWAYS, cid
            assert decision.not_applicable_rule == "none", cid
            seen.add(cid)
        else:
            assert decision.decision_state == "NOT_YET_DECIDED", cid
            assert decision.result == "APPLICABILITY_UNRESOLVED", cid
            assert decision.resolution_condition == ALWAYS, cid
    assert seen == set(RULE_IDS) | set(NO_RULE_IDS)


def test_the_view_counts_are_read_from_the_copy() -> None:
    doc, _ = _copy()
    counted = collections.Counter(c["not_applicable_decision_state"] for c in doc["controls"])
    header = _header(_real())
    shown = {
        key[len("decision_state_") :]: int(value)
        for key, value in header.items()
        if key.startswith("decision_state_")
    }
    assert shown == dict(counted)
    assert int(header["controls"]) == len(doc["controls"]) == sum(counted.values())

    def flip(edited: dict) -> None:
        target = next(
            c for c in edited["controls"] if c["not_applicable_decision_state"] == "NOT_YET_DECIDED"
        )
        target["not_applicable_decision_state"] = "NO_RULE_WILL_BE_PUBLISHED"

    flipped = _header(_render(_with_doc(reader.load_inputs(REPO_ROOT), flip)))
    assert flipped["decision_state_NOT_YET_DECIDED"] == "58"
    assert flipped["decision_state_NO_RULE_WILL_BE_PUBLISHED"] == "19"
    assert flipped["decision_state_RULE_PUBLISHED"] == "3"


def test_the_decision_view_is_the_generator_output() -> None:
    assert VIEW_PATH.read_bytes() == _render(reader.load_inputs(REPO_ROOT))


def test_the_view_lists_every_control_once_in_order() -> None:
    doc, _ = _copy()
    controls = doc["controls"]
    rows = _rows(_real())
    assert len(rows) == 80 == len(controls)
    assert [row[0] for row in rows] == [c["control_id"] for c in controls]
    assert len({row[0] for row in rows}) == 80
    read = reader.read_decisions(reader.load_inputs(REPO_ROOT))
    for row, control, decision in zip(rows, controls, read.decisions, strict=True):
        assert len(row) == 7, row
        assert row[1] == control["control_name"]
        assert row[2] == control["not_applicable_decision_state"]
        assert row[3] == decision.result
        assert row[4] == decision.resolution_condition
        assert row[5] == _compact(control["not_applicable_rule"])
        assert row[6] == control["default_applicability_result"]


def test_the_view_bytes_are_ascii_lf_with_one_final_newline() -> None:
    real = _real()
    text = real.decode("ascii")
    assert b"\r" not in real
    assert real.endswith(b"\n") and not real.endswith(b"\n\n")
    assert text.split("\n")[0] == TITLE


def test_the_view_header_names_the_blob_and_the_record() -> None:
    doc, raw = _copy()
    record = _record()
    header = _header(_real())
    sidecar_line = (REPO_ROOT / SIDECAR).read_bytes().decode("ascii").split("\n")[0]
    computed = hashlib.sha1(b"blob %d\x00" % len(raw) + raw).hexdigest()
    assert header["authority_blob"] == sidecar_line == computed == EXPECTED_BLOB
    assert header["authority_copy"] == COPY
    assert header["authority_id"] == doc["authority_id"]
    assert header["authority_version"] == doc["version"]
    assert header["target_record"] == RECORD
    assert header["target_repository"] == record["target"]["repository"]
    assert header["target_commit"] == record["target"]["commit"]
    facts = [
        (key[len("fact_") :], value) for key, value in header.items() if key.startswith("fact_")
    ]
    assert facts == list(record["facts"].items())
    assert len(facts) == 8
    prerequisites = {tuple(c["classification_prerequisites"]) for c in doc["controls"]}
    treatments = {c["classification_unknown_treatment"] for c in doc["controls"]}
    assert len(prerequisites) == 1 and len(treatments) == 1
    assert header["classification_prerequisites"] == ", ".join(next(iter(prerequisites)))
    assert header["classification_unknown_treatment"] == next(iter(treatments))


def _changed_rows(view: bytes, real: bytes) -> set[str]:
    before = _rows_by_id(real)
    after = _rows_by_id(view)
    return {cid for cid in before.keys() & after.keys() if before[cid] != after[cid]}


def test_the_view_follows_the_copy_and_the_record(monkeypatch: pytest.MonkeyPatch) -> None:
    real = _real()
    inputs = reader.load_inputs(REPO_ROOT)

    def unresolve(doc: dict) -> None:
        for row in doc["not_applicable_semantics"]["resolution"]:
            if row["decision_state"] == "RULE_PUBLISHED" and row["condition"] == NOT_ALL_MET:
                row["result"] = "APPLICABILITY_UNRESOLVED"

    with pytest.raises(reader.DecisionReaderRefusal, match="DR13:"):
        _render(_with_doc(inputs, unresolve))
    with monkeypatch.context() as patch:
        patch.setitem(reader.REFUSAL_RULES, "DR13", lambda parsed: [])
        leg_a = _render(_with_doc(inputs, unresolve))
    assert leg_a != real
    assert _changed_rows(leg_a, real) == set(RULE_IDS)
    for cid in RULE_IDS:
        assert _rows_by_id(leg_a)[cid][3] == "APPLICABILITY_UNRESOLVED"
    assert _header(leg_a)["result_APPLICABLE"] == "18"
    assert _header(leg_a)["result_APPLICABILITY_UNRESOLVED"] == "62"

    def production_false(record: dict) -> None:
        record["facts"]["production"] = "KNOWN_FALSE"

    leg_b = _render(_with_record(inputs, production_false))
    assert leg_b != real
    assert _changed_rows(leg_b, real) == {"EMS-CTRL-030", "EMS-CTRL-039"}
    for cid in ("EMS-CTRL-030", "EMS-CTRL-039"):
        row = _rows_by_id(leg_b)[cid]
        assert row[3] == "NOT_APPLICABLE" and row[4] == ALL_MET
    header_b = _header(leg_b)
    assert header_b["fact_production"] == "KNOWN_FALSE"
    assert header_b["result_APPLICABLE"] == "19"
    assert header_b["result_NOT_APPLICABLE"] == "2"
    assert header_b["result_APPLICABILITY_UNRESOLVED"] == "59"

    def drop_last(doc: dict) -> None:
        doc["controls"] = [c for c in doc["controls"] if c["control_id"] != "EMS-CTRL-080"]

    leg_c = _render(_with_doc(inputs, drop_last))
    assert leg_c != real
    rows_c = _rows(leg_c)
    assert len(rows_c) == 79
    assert "EMS-CTRL-080" not in {row[0] for row in rows_c}
    assert _header(leg_c)["controls"] == "79"
    assert _changed_rows(leg_c, real) == set()

    assert _render(reader.load_inputs(REPO_ROOT)) == real


def test_the_module_never_bypasses_a_check() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    tokens = ("pytest." + "sk" + "ip", "sk" + "ipif", "importorsk" + "ip", "x" + "fail")
    for token in tokens:
        assert token not in source, token
