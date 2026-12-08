"""Phase 77 plan 03: the evidence trace of the DEMO-5 Markdown report (D5TRACE-02, D77-03).

What this proves.
* D5TRACE-02 / D77-13 / SC2: in every SEALED fixture render, the Control detail lists each cited
  evidence record under its control, with its `evidence_record_id` and `content_sha256` (store
  pointers into package.json's `cited_records`), its own record origin
  (`derive:record_origin/<control>/<m>`) and its source class (`derive:source_class/<id>`); a
  control that was not evaluated says it cites no evidence record.
* The printed record origins are the pre-registered ones (77-03-PLAN.md section Pre-registered
  figures), taken from `demo5_labels.cited_record_origins`, never re-derived by the renderer.
* D77-03, selected "Refuse + state (Recommended)": with the retained set supplied, each
  target-fetched record's cited digest is re-verified against the materialised record's text and
  the row says so; without the set the row says it was not re-verified; no other row carries
  either state. A rewritten cited digest (Plant A, package digest recomputed, which the read model
  accepts) refuses the render, naming the record and no path; the rule is load-bearing (in-memory
  disarm and restore).
* D5TRACE-01 holds with the evidence rows: every printed value re-resolves, and a drifted record
  origin and a drifted source class are each caught.

Every fixture comes from tests/demo5_run_fixtures.py through tests/demo5_report_support.py,
built under `tmp_path_factory`. Every plant is made in memory. Nothing outside the repository is
read.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo5_report_trace.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Final

import demo5_report_support as support
import demo5_run_fixtures as runs
import pytest

from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_report as report

# ---------------------------------------------------------------------------------------------
# Pre-registered figures (77-03-PLAN.md section Pre-registered figures), never derived here.
# ---------------------------------------------------------------------------------------------

CITED_PER_RENDER: Final[int] = 24
CONTROL_COUNT: Final[int] = 21
SEALED_NAMES: Final[tuple[str, ...]] = ("plain", "retained", "retained_matching", "partial")
UNSEALED_NAMES: Final[tuple[str, ...]] = ("blocked", "failed")
# (target-fetched, synthetic fixture, supplied placeholder) per render.
RECORD_COUNTS: Final[dict[str, tuple[int, int, int]]] = {
    "plain": (0, 20, 4),
    "retained": (3, 17, 4),
    "retained_matching": (3, 17, 4),
    "partial": (1, 19, 4),
}
_FULL_PAIRS: Final[tuple[tuple[str, str], ...]] = (
    ("EMS-CTRL-033", "EV-0017"),
    ("EMS-CTRL-039", "EV-0019"),
    ("EMS-CTRL-042", "EV-0020"),
)
TARGET_PAIRS: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    "plain": (),
    "retained": _FULL_PAIRS,
    "retained_matching": _FULL_PAIRS,
    "partial": (("EMS-CTRL-039", "EV-0019"),),
}
PLANT_CONTROL: Final[str] = "EMS-CTRL-033"
PLANT_RECORD: Final[str] = "EV-0017"
PLANTED_DIGEST: Final[str] = hashlib.sha256(b"planted").hexdigest()
ROW_PREFIX: Final[str] = "  - Record "
# The two D77-03 states, verbatim from the ruling (never reworded); held here, not read from src,
# so a src rewording fails these tests.
REVERIFIED: Final[str] = "re-verified against the retained set"
NOT_REVERIFIED: Final[str] = "not re-verified: retained set not supplied"
EVIDENCE_NONE_LINE: Final[str] = "- Evidence: No evidence record is cited."
SUFFIX_REVERIFIED: Final[str] = "; " + REVERIFIED
SUFFIX_NOT_REVERIFIED: Final[str] = "; " + NOT_REVERIFIED


# ---------------------------------------------------------------------------------------------
# Fixtures and helpers.
# ---------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def renders(tmp_path_factory: pytest.TempPathFactory) -> dict[str, support.FixtureRender]:
    return support.build_fixture_renders(tmp_path_factory.mktemp("trace_runs"))


def _dumps(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, indent=2).encode("utf-8") + b"\n"


def _run_id(records: runs.RunRecords) -> str:
    return json.loads(records.manifest)["run_id"]


def _control_block(text: str, control_id: str) -> list[str]:
    marker = citations.render_claim_value(control_id)
    heading = next(
        line
        for line in text.split("\n")
        if line.startswith("### Control **" + marker + "**")
    )
    return support.section(text, heading)


def _rows(text: str, control_id: str) -> list[str]:
    return [line for line in _control_block(text, control_id) if line.startswith(ROW_PREFIX)]


def _citations(line: str) -> list[str]:
    return [claim["citation"] for claim in citations.extract_claims(line)]


def _printed(line: str, citation: str) -> object:
    [printed] = [
        claim["printed"]
        for claim in citations.extract_claims(line)
        if claim["citation"] == citation
    ]
    return json.loads(printed)


def _expected_row_citations(records: runs.RunRecords) -> dict[str, list[list[str]]]:
    """Per control, each cited record's four citations, from the package bytes."""
    package = json.loads(records.package)
    run_id = _run_id(records)
    derive = citations.derive_citation
    expected: dict[str, list[list[str]]] = {}
    for k, control in enumerate(package["controls"]):
        control_id = control["control_id"]
        expected[control_id] = [
            [
                citations.store_citation(
                    run_id, "package.json", "controls", k, "cited_records", m, field
                )
                for field in ("evidence_record_id", "content_sha256")
            ]
            + [
                derive("record_origin", control_id, str(m)),
                derive("source_class", entry["evidence_record_id"]),
            ]
            for m, entry in enumerate(control["cited_records"])
        ]
    return expected


def evidence_row_problems(text: str, records: runs.RunRecords) -> list[str]:
    """Each control whose evidence rows are not its cited records' four claims, in order."""
    manifest = json.loads(records.manifest)
    expected = _expected_row_citations(records)
    problems: list[str] = []
    for control_id in manifest["control_ids"]:
        found = [_citations(row) for row in _rows(text, control_id)]
        if found != expected[control_id]:
            problems.append(control_id)
    return problems


def _record_origin_rows(text: str, records: runs.RunRecords) -> list[tuple[str, str, str, str]]:
    """(control id, record id, printed record origin, row) for every evidence row."""
    package = json.loads(records.package)
    out: list[tuple[str, str, str, str]] = []
    for control in package["controls"]:
        control_id = control["control_id"]
        rows = _rows(text, control_id)
        assert len(rows) == len(control["cited_records"]), control_id
        for m, (entry, row) in enumerate(zip(control["cited_records"], rows, strict=True)):
            citation = citations.derive_citation("record_origin", control_id, str(m))
            origin = _printed(row, citation)
            out.append((control_id, entry["evidence_record_id"], origin, row))
    return out


def _without_set(records: runs.RunRecords) -> runs.RunRecords:
    return records._replace(retained=None)


def _plant_a(records: runs.RunRecords) -> runs.RunRecords:
    """Plant A: EV-0017's cited digest on EMS-CTRL-033 rewritten, the package digest rebound."""
    package = json.loads(records.package)
    [control] = [c for c in package["controls"] if c["control_id"] == PLANT_CONTROL]
    [entry] = [e for e in control["cited_records"] if e["evidence_record_id"] == PLANT_RECORD]
    assert entry["content_sha256"] != PLANTED_DIGEST
    entry["content_sha256"] = PLANTED_DIGEST
    package_bytes = _dumps(package)
    terminal = json.loads(records.terminal)
    terminal["package_sha256"] = hashlib.sha256(package_bytes).hexdigest()
    planted = records._replace(package=package_bytes, terminal=_dumps(terminal))
    assert planted.package != records.package
    return planted


def _refusal(records: runs.RunRecords) -> report.ReportRefused:
    with pytest.raises(report.ReportRefused) as raised:
        support.render(records)
    return raised.value


def _plant_row(text: str) -> str:
    [row] = [
        line
        for line in _control_block(text, PLANT_CONTROL)
        if line.startswith(ROW_PREFIX) and PLANT_RECORD in line
    ]
    return row


def _root_forms(root: Path) -> list[str]:
    return [str(root), root.as_posix(), json.dumps(str(root))[1:-1]]


# ---------------------------------------------------------------------------------------------
# D5TRACE-02 / D77-13: the evidence rows.
# ---------------------------------------------------------------------------------------------


def test_every_cited_evidence_record_shows_id_digest_origin_and_source_class(renders) -> None:
    for name in SEALED_NAMES:
        fixture = renders[name]
        assert evidence_row_problems(fixture.text, fixture.records) == [], name
        rows = [line for line in fixture.text.split("\n") if line.startswith(ROW_PREFIX)]
        assert len(rows) == CITED_PER_RENDER, (name, len(rows))
        for row in rows:
            assert len(_citations(row)) == 4, (name, row)
    # Plant: one row's source-class claim removed.
    plain = renders["plain"]
    row = _rows(plain.text, PLANT_CONTROL)[0]
    cut = row[: row.index("; source class ")]
    assert cut != row
    planted = plain.text.replace(row, cut, 1)
    assert planted != plain.text
    assert evidence_row_problems(planted, plain.records) == [PLANT_CONTROL]


def test_the_record_origins_printed_are_the_pre_registered_ones(renders) -> None:
    for name in SEALED_NAMES:
        fixture = renders[name]
        rows = _record_origin_rows(fixture.text, fixture.records)
        printed = [origin for _, _, origin, _ in rows]
        counts = (
            printed.count(labels.ORIGIN_TARGET),
            printed.count(labels.ORIGIN_SYNTHETIC),
            printed.count(labels.ORIGIN_PLACEHOLDER),
        )
        assert len(printed) == CITED_PER_RENDER, name
        assert counts == RECORD_COUNTS[name], (name, counts)
        pairs = tuple(
            (control_id, record_id)
            for control_id, record_id, origin, _ in rows
            if origin == labels.ORIGIN_TARGET
        )
        assert sorted(pairs) == sorted(TARGET_PAIRS[name]), (name, pairs)


# ---------------------------------------------------------------------------------------------
# D77-03: re-verification against the retained set.
# ---------------------------------------------------------------------------------------------


def test_each_fetched_record_states_its_reverification(renders) -> None:
    expected_with_set = {"retained": 3, "retained_matching": 3, "partial": 1}
    for name, count in expected_with_set.items():
        fixture = renders[name]
        rows = _record_origin_rows(fixture.text, fixture.records)
        target = [row for _, _, origin, row in rows if origin == labels.ORIGIN_TARGET]
        assert len(target) == count, name
        assert all(row.endswith(SUFFIX_REVERIFIED) for row in target), name
        assert NOT_REVERIFIED not in fixture.text, name
    retained = renders["retained"]
    without = _without_set(retained.records)
    text = support.render(without)
    rows = _record_origin_rows(text, without)
    target = [row for _, _, origin, row in rows if origin == labels.ORIGIN_TARGET]
    assert len(target) == 3
    assert all(row.endswith(SUFFIX_NOT_REVERIFIED) for row in target)
    assert REVERIFIED not in text.replace(NOT_REVERIFIED, "")
    for name in ("plain", "blocked", "failed"):
        fixture_text = renders[name].text
        assert REVERIFIED not in fixture_text, name
        assert NOT_REVERIFIED not in fixture_text, name
    for name in SEALED_NAMES:
        fixture = renders[name]
        for _, _, origin, row in _record_origin_rows(fixture.text, fixture.records):
            if origin != labels.ORIGIN_TARGET:
                assert REVERIFIED not in row, (name, row)
                assert NOT_REVERIFIED not in row, (name, row)


def test_a_retained_digest_mismatch_refuses_the_render(renders) -> None:
    retained = renders["retained"]
    planted = _plant_a(retained.records)
    refused = _refusal(planted)
    assert refused.code == report.REPORT_RETAINED_DIGEST_DIFFERS
    assert PLANT_RECORD in str(refused)
    for form in _root_forms(retained.store_root) + _root_forms(retained.repository_root):
        assert form.lower() not in str(refused).lower()
    text = support.render(_without_set(planted))
    assert _plant_row(text).endswith(SUFFIX_NOT_REVERIFIED)


def test_the_retained_reverification_is_load_bearing(renders, monkeypatch) -> None:
    planted = _plant_a(renders["retained"].records)
    assert _refusal(planted).code == report.REPORT_RETAINED_DIGEST_DIFFERS

    def stand_in(record: dict | None, cited_sha256: str) -> bool:
        return True

    monkeypatch.setattr(report, "_retained_digest_matches", stand_in)
    text = support.render(planted)
    assert _plant_row(text).endswith(SUFFIX_REVERIFIED)
    monkeypatch.undo()
    assert _refusal(planted).code == report.REPORT_RETAINED_DIGEST_DIFFERS


# ---------------------------------------------------------------------------------------------
# D5TRACE-01 with the evidence rows, and the not-evaluated controls.
# ---------------------------------------------------------------------------------------------


def test_every_printed_value_re_resolves_with_the_evidence_rows(renders) -> None:
    for name, fixture in renders.items():
        problems = support.mismatches(
            fixture.text, fixture.store_map, fixture.records, fixture.consumption
        )
        assert problems == [], (name, problems)
    retained = renders["retained"]
    without = _without_set(retained.records)
    text = support.render(without)
    assert support.mismatches(text, retained.store_map, without) == []
    # Plant: EV-0017's record origin printed synthetic fixture where it resolves target-fetched.
    package = json.loads(retained.records.package)
    [control] = [c for c in package["controls"] if c["control_id"] == PLANT_CONTROL]
    m = [e["evidence_record_id"] for e in control["cited_records"]].index(PLANT_RECORD)
    citation = citations.derive_citation("record_origin", PLANT_CONTROL, str(m))
    original = citations.render_claim(labels.ORIGIN_TARGET, citation)
    assert original in retained.text
    planted = retained.text.replace(
        original, citations.render_claim(labels.ORIGIN_SYNTHETIC, citation), 1
    )
    assert planted != retained.text
    problems = support.mismatches(planted, retained.store_map, retained.records)
    assert len(problems) == 1, problems
    # Plant: a source-class claim changed.
    source = citations.derive_citation("source_class", PLANT_RECORD)
    claim = next(c for c in citations.extract_claims(retained.text) if c["citation"] == source)
    value = json.loads(claim["printed"])
    planted = retained.text.replace(
        citations.render_claim(value, source),
        citations.render_claim(value + "_CHANGED", source),
        1,
    )
    assert planted != retained.text
    problems = support.mismatches(planted, retained.store_map, retained.records)
    assert len(problems) == 1, problems


def test_a_not_evaluated_control_cites_no_evidence(renders) -> None:
    for name in UNSEALED_NAMES:
        text = renders[name].text
        lines = text.split("\n")
        assert lines.count(EVIDENCE_NONE_LINE) == CONTROL_COUNT, name
        assert "derive:record_origin" not in text, name
        assert not any(line.startswith(ROW_PREFIX) for line in lines), name
