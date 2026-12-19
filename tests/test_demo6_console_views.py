"""Phase 90 plan 07: the console's inspection views (D90-05, D90-08..D90-11; RCVIEW-01, RCVIEW-02).

* D90-10: every demo5 refusal code (READ_*, ORIGIN_*, LABEL_*, SEMANTICS_*, REPORT_*, CITATION_*)
  and every store read code has one fixed plain explanation; the coded-refusal view shows the
  code, that text, the fixture-run label and the Run Status and runs-index links only.
* SC1: every view is framed by `pages._page`, so each has `lang`, one title, one h1 and the
  fixture-run label.
* D90-09: a resolved value is sorted, indented ASCII JSON in an escaped `<pre>`, cut at 4096 bytes
  with a visible note; Control Detail shows each citation row or its own coded row.
* D90-05, D90-08, D90-11: the runs index names refusals without echoing a non-run name; Run
  Status lists the recorded event states and the unsealed notice; Export offers two downloads.
* D89-07 kept: every view escapes through `pages.escape`, called at call time; the escaping is
  load-bearing in memory (RED line `views_escape`).

Agent picks (Q8), not rulings: the sample inputs, the planted value and the fixed sentences the
runs index is checked for. The inputs are in memory; no workspace and no run.

Reproduction (never a bare interpreter name, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo6_console_views.py
"""

from __future__ import annotations

import ast
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from typing import Final

import pytest
from test_run_service_authorization import TARGET, TARGET_COMMIT

from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import demo6_console_pages as pages
from hayes_verify import demo6_console_records as records
from hayes_verify import demo6_console_views as views
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_store as store

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
VIEWS_PATH: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "demo6_console_views.py"

PLANT: Final[str] = "<script>alert(1)</script>\"'&"
RUN_ID: Final[str] = "SVC-" + "a" * 64
OTHER_RUN_ID: Final[str] = "SVC-" + "b" * 64
CONTROL_IDS: Final[tuple[str, ...]] = request_contract.APPROVED_CONTROL_IDS
SEVEN_STATES: Final[tuple[str, ...]] = lifecycle.STATES[:7]
CODE_PATTERN: Final[str] = "(READ|ORIGIN|LABEL|SEMANTICS|REPORT|CITATION)_[A-Z_]+"
BANNED: Final[tuple[str, ...]] = (
    "\\",
    "/",
    "{",
    "}",
    "<",
    ">",
    "Traceback",
    "error ",
    "retained",
    "consumption",
)
FALLBACK_TEXT: Final[str] = "The console refused this request."
NOT_A_RUN_TEXT: Final[str] = "A directory in the store is not a run directory."
NO_RUNS_TEXT: Final[str] = "No run is in this workspace's store."

MANIFEST: Final[dict] = {
    "target_repository": TARGET,
    "commit_sha": TARGET_COMMIT,
    "control_ids": list(CONTROL_IDS),
}
RUN_LABEL: Final[dict] = {
    "case": labels.RUN_CASE_FIXTURE,
    "text": labels.RUN_LABEL_FIXTURE,
    "authorization_id": None,
    "target_repository": None,
    "commit_sha": None,
}
SMALL_VALUE: Final[dict] = {"content_sha256": "0" * 64, "evidence_record_id": "EVR-001"}
BIG_VALUE: Final[dict] = {"k": "x" * 10000}


def _dump(value: object) -> str:
    return json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)


def _row(control_id: str, *, plant: str | None = None) -> dict:
    text = plant if plant is not None else "Sample display of " + control_id
    return {
        "control_id": control_id,
        "outcome": "SAMPLE_OUTCOME",
        "outcome_display": text,
        "condition_codes": [plant if plant is not None else "SAMPLE_CONDITION"],
        "unresolved_condition": None,
        "mismatch_detail": {"field": plant if plant is not None else "sample mismatch"},
        "input_problem": None,
        "applicability_source": plant if plant is not None else "SAMPLE_SOURCE",
        "authority_gap_reason": None,
        "accounting_reason_code": "SAMPLE_REASON",
        "cited_records": [],
        "category": {"row_id": "sample", "category": "sample", "display": "Sample"},
        "accounting_state": "SAMPLE_ACCOUNTING",
        "evidence_origin": plant if plant is not None else labels.ORIGIN_SYNTHETIC,
        "origin_display": "Sample origin display",
    }


def _status(*, sealed: bool, results_code: str, plant: str | None = None) -> dict:
    states = SEVEN_STATES if sealed else SEVEN_STATES[:6]
    manifest = dict(MANIFEST)
    label = None
    if results_code == records.CONSOLE_OK:
        label = dict(RUN_LABEL)
    if plant is not None:
        manifest["target_repository"] = plant
        label = dict(RUN_LABEL, text=plant)
    return {
        "run_id": RUN_ID,
        "manifest": manifest,
        "event_states": tuple((f"{index:04d}", state) for index, state in enumerate(states, 1)),
        "sealed": sealed,
        "results_code": results_code,
        "run_label": label,
    }


def _results(*, plant: str | None = None) -> dict:
    label = dict(RUN_LABEL) if plant is None else dict(RUN_LABEL, text=plant)
    return {
        "run": {"run_id": RUN_ID, "run_label": label},
        "controls": [_row(control_id, plant=plant) for control_id in CONTROL_IDS],
    }


def _citation(index: int) -> str:
    return citations.store_citation(RUN_ID, "package.json", "controls", 0, "cited_records", index)


def _detail(value: object = SMALL_VALUE, *, plant: str | None = None) -> dict:
    valued = {
        "citation": plant if plant is not None else _citation(0),
        "origin": plant if plant is not None else labels.ORIGIN_SYNTHETIC,
        "code": None,
        "value": plant if plant is not None else value,
    }
    coded = {
        "citation": _citation(1),
        "origin": labels.ORIGIN_SYNTHETIC,
        "code": citations.CITATION_POINTER_INVALID,
        "value": None,
    }
    return {"row": _row(CONTROL_IDS[0], plant=plant), "citations": (valued, coded)}


def _index_rows(*, plant: str | None = None) -> tuple[dict, ...]:
    manifest = dict(MANIFEST)
    if plant is not None:
        manifest["target_repository"] = plant
    return (
        {"run_id": RUN_ID, "manifest": manifest, "event_count": 7},
        {"run_id": OTHER_RUN_ID, "refusal": store.STORE_RUN_ABSENT},
        {"run_id": "junk-" + PLANT, "refusal": "the directory name is not a run id"},
    )


class _Structure(HTMLParser):
    """Collects the language, titles, h1 count and link targets of one page."""

    def __init__(self) -> None:
        super().__init__()
        self.langs: list[object] = []
        self.titles: list[str] = []
        self.h1_count = 0
        self.hrefs: list[str] = []
        self._in_title = False

    def handle_starttag(self, tag, attrs) -> None:
        attributes = dict(attrs)
        if tag == "html":
            self.langs.append(attributes.get("lang"))
        elif tag == "title":
            self._in_title = True
            self.titles.append("")
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "a" and attributes.get("href") is not None:
            self.hrefs.append(attributes["href"])

    def handle_endtag(self, tag) -> None:
        if tag == "title":
            self._in_title = False

    def handle_data(self, data) -> None:
        if self._in_title:
            self.titles[-1] += data


def _structure(page: str) -> _Structure:
    parser = _Structure()
    parser.feed(page)
    parser.close()
    return parser


def _item_with(page: str, needle: str) -> str:
    """The one list item of the page that holds the needle."""
    items = [item.split("</li>", 1)[0] for item in page.split("<li>")[1:]]
    found = [item for item in items if needle in item]
    assert len(found) == 1, needle
    return found[0]


def _sample_pages() -> tuple[str, ...]:
    return (
        views.render_coded_refusal(read_model.READ_RECORDS_UNREADABLE, RUN_ID),
        views.render_runs_index(_index_rows()),
        views.render_run_status(_status(sealed=True, results_code=records.CONSOLE_OK)),
        views.render_run_status(
            _status(sealed=False, results_code=records.CONSOLE_RUN_NOT_SEALED)
        ),
        views.render_results(RUN_ID, _results()),
        views.render_control_detail(RUN_ID, _detail()),
        views.render_export(RUN_ID),
    )


# ---------------------------------------------------------------------------------------------
# D90-10: the explanation tables
# ---------------------------------------------------------------------------------------------


def test_every_demo5_refusal_code_has_a_fixed_explanation() -> None:
    swept = {
        value
        for module in views.DEMO5_REFUSAL_MODULES
        for value in vars(module).values()
        if type(value) is str and re.fullmatch(CODE_PATTERN, value)
    }
    assert len(swept) == 25
    assert set(views.DEMO5_EXPLANATIONS) == swept
    store_codes = {
        store.STORE_RUN_ABSENT,
        store.STORE_LOG_NOT_INTACT,
        store.STORE_LEDGER_NOT_INTACT,
    } | set(store.ROOT_REFUSAL_CODES)
    assert len(store_codes) == 8
    assert set(views.STORE_EXPLANATIONS) == store_codes
    assert not set(views.DEMO5_EXPLANATIONS) & set(pages.EXPLANATIONS)
    assert not set(views.STORE_EXPLANATIONS) & set(pages.EXPLANATIONS)
    assert not set(views.DEMO5_EXPLANATIONS) & set(views.STORE_EXPLANATIONS)


def test_the_view_explanations_are_fixed_plain_text() -> None:
    assert len(views.DEMO5_EXPLANATIONS) == 25
    assert len(views.STORE_EXPLANATIONS) == 8
    for table in (views.DEMO5_EXPLANATIONS, views.STORE_EXPLANATIONS):
        for code, text in table.items():
            assert type(text) is str and text.strip(), code
            for banned in BANNED:
                assert banned not in text, (code, banned)
    for code, text in views.DEMO5_EXPLANATIONS.items():
        assert views.explanation(code) == text
    for code, text in views.STORE_EXPLANATIONS.items():
        assert views.explanation(code) == text
    assert views.explanation(records.CONSOLE_RUN_NOT_SEALED) == pages.EXPLANATIONS[
        records.CONSOLE_RUN_NOT_SEALED
    ]
    assert views.explanation("UNKNOWN_PLANT") == FALLBACK_TEXT
    assert views.explanation(None) == FALLBACK_TEXT


# ---------------------------------------------------------------------------------------------
# SC1 and D89-07: frame and escaping
# ---------------------------------------------------------------------------------------------


def test_every_view_has_lang_title_one_h1_and_the_fixture_label() -> None:
    rendered = _sample_pages()
    assert len(rendered) == 7
    for page in rendered:
        assert pages.escape(labels.RUN_LABEL_FIXTURE) in page
        structure = _structure(page)
        assert structure.langs == ["en"]
        assert len(structure.titles) == 1 and structure.titles[0].strip()
        assert structure.h1_count == 1


def test_every_view_escapes_its_values() -> None:
    escaped = pages.escape(PLANT)
    in_pre = pages.escape(_dump(PLANT))
    planted = (
        views.render_coded_refusal(PLANT, RUN_ID),
        views.render_runs_index(_index_rows(plant=PLANT)),
        views.render_run_status(
            _status(sealed=True, results_code=records.CONSOLE_OK, plant=PLANT)
        ),
        views.render_results(RUN_ID, _results(plant=PLANT)),
        views.render_control_detail(RUN_ID, _detail(plant=PLANT)),
        views.render_export(PLANT),
    )
    for page in planted:
        assert escaped in page
        assert "<script>" not in page
    detail = planted[4]
    assert in_pre in detail
    assert pages.escape(_dump({"field": PLANT})) in detail


def test_the_view_escaping_is_load_bearing(monkeypatch, capsys) -> None:
    page = views.render_results(RUN_ID, _results(plant=PLANT))
    assert pages.escape(PLANT) in page
    assert "<script>" not in page
    monkeypatch.setattr(pages, "escape", str)
    disarmed = views.render_results(RUN_ID, _results(plant=PLANT))
    with pytest.raises(AssertionError):
        assert "<script>" not in disarmed
    with capsys.disabled():
        print("\nRED views_escape AssertionError")
    monkeypatch.undo()
    page = views.render_results(RUN_ID, _results(plant=PLANT))
    assert pages.escape(PLANT) in page
    assert "<script>" not in page


# ---------------------------------------------------------------------------------------------
# D90-09: the display cap
# ---------------------------------------------------------------------------------------------


def test_a_value_over_the_cap_is_truncated_with_a_note() -> None:
    assert views.CAP_BYTES == 4096
    full = _dump(BIG_VALUE)
    assert len(full) > 10000
    assert views.capped_json(BIG_VALUE) == (full[:4096], True)
    small = _dump(SMALL_VALUE)
    assert len(small) == 125
    assert views.capped_json(SMALL_VALUE) == (small, False)
    big_page = views.render_control_detail(RUN_ID, _detail(BIG_VALUE))
    assert pages.escape(views.TRUNCATED_NOTE) in big_page
    assert pages.escape(full[:4096]) + "</pre>" in big_page
    assert pages.escape(full[:4097]) not in big_page
    small_page = views.render_control_detail(RUN_ID, _detail(SMALL_VALUE))
    assert pages.escape(small) in small_page
    assert pages.escape(views.TRUNCATED_NOTE) not in small_page


def _truncated_note_value(tree: ast.Module) -> ast.expr:
    """The value of the module-level TRUNCATED_NOTE assignment (CR90-IN-03)."""
    for node in tree.body:
        if (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id == "TRUNCATED_NOTE"
        ):
            return node.value
    raise AssertionError("no TRUNCATED_NOTE assignment")


def _assert_note_follows_the_cap(value: ast.expr) -> None:
    """The note is an f-string with one formatted part, the name CAP_BYTES."""
    assert isinstance(value, ast.JoinedStr)
    formatted = [part for part in value.values if isinstance(part, ast.FormattedValue)]
    assert len(formatted) == 1
    assert isinstance(formatted[0].value, ast.Name)
    assert formatted[0].value.id == "CAP_BYTES"


def _note_for_cap(value: ast.JoinedStr, cap: int) -> str:
    """The note text rebuilt from its parts with another cap, in memory (no eval)."""
    parts = []
    for part in value.values:
        if isinstance(part, ast.Constant):
            parts.append(part.value)
        else:
            parts.append(str(cap))
    return "".join(parts)


def test_the_truncation_note_names_the_cap() -> None:
    """CR90-IN-03 (D92-06): the note is built from CAP_BYTES, so it names the cap in force."""
    assert str(views.CAP_BYTES) in views.TRUNCATED_NOTE
    tree = ast.parse(VIEWS_PATH.read_text(encoding="utf-8"))
    _assert_note_follows_the_cap(_truncated_note_value(tree))
    value = _truncated_note_value(tree)
    assert _note_for_cap(value, views.CAP_BYTES) == views.TRUNCATED_NOTE


def test_the_truncation_note_is_load_bearing(capsys) -> None:
    """CR90-IN-03: another cap changes the note; the old literal form fails the shape check."""
    value = _truncated_note_value(ast.parse(VIEWS_PATH.read_text(encoding="utf-8")))
    assert isinstance(value, ast.JoinedStr)
    rebuilt = _note_for_cap(value, 5)
    assert "5 bytes" in rebuilt
    assert "4096" not in rebuilt
    planted = ast.parse(
        'TRUNCATED_NOTE: Final[str] = (\n'
        '    "Value truncated at 4096 bytes; the full value is in the results JSON export."\n'
        ')\n'
    )
    with pytest.raises(AssertionError):
        _assert_note_follows_the_cap(_truncated_note_value(planted))
    with capsys.disabled():
        print("\nRED truncation_note_literal AssertionError")


# ---------------------------------------------------------------------------------------------
# D90-10: the coded-refusal view
# ---------------------------------------------------------------------------------------------


def test_the_coded_refusal_view_shows_code_explanation_and_links_only() -> None:
    for code in (
        read_model.READ_RECORDS_UNREADABLE,
        store.STORE_RUN_ABSENT,
        records.CONSOLE_RUN_NOT_SEALED,
        "UNKNOWN_PLANT",
    ):
        page = views.render_coded_refusal(code, RUN_ID)
        assert "<code>" + pages.escape(code) + "</code>" in page
        assert pages.escape(views.explanation(code)) in page
        assert views.explanation(code).strip()
        assert 'href="/runs/' + RUN_ID + '"' in page
        assert 'href="/runs"' in page
        assert "Traceback" not in page
        assert sorted(_structure(page).hrefs) == ["/runs", "/runs/" + RUN_ID]
        for run_id in (None, "../x"):
            unlinked = views.render_coded_refusal(code, run_id)
            assert 'href="/runs"' in unlinked
            assert 'href="/runs/' not in unlinked
            assert "../x" not in unlinked
            assert "Traceback" not in unlinked
    counted = views.render_coded_refusal(records.CONSOLE_REPORT_MISMATCH, RUN_ID, count=3)
    assert ">3<" in counted
    assert "Traceback" not in counted
    assert ">3<" not in views.render_coded_refusal(records.CONSOLE_REPORT_MISMATCH, RUN_ID)


# ---------------------------------------------------------------------------------------------
# D90-05, D90-08, D90-09, D90-11: the inspection screens
# ---------------------------------------------------------------------------------------------


def test_the_runs_index_view_names_refusals_without_echoing_non_run_names() -> None:
    page = views.render_runs_index(_index_rows())
    assert 'href="/runs/' + RUN_ID + '"' in page
    assert OTHER_RUN_ID in page
    assert store.STORE_RUN_ABSENT in page
    assert pages.escape(views.explanation(store.STORE_RUN_ABSENT)) in page
    assert pages.escape(NOT_A_RUN_TEXT) in page
    assert pages.escape(TARGET) in page
    assert "junk-" not in page
    assert PLANT not in page
    assert pages.escape(PLANT) not in page
    assert "alert" not in page
    empty = views.render_runs_index(())
    assert pages.escape(NO_RUNS_TEXT) in empty
    assert 'href="/runs/' not in empty


def test_the_run_status_view_lists_event_states_and_the_unsealed_notice() -> None:
    sealed = views.render_run_status(_status(sealed=True, results_code=records.CONSOLE_OK))
    positions = [
        sealed.find(">" + f"{index:04d}" + " " + state + "<")
        for index, state in enumerate(SEVEN_STATES, 1)
    ]
    assert all(position >= 0 for position in positions)
    assert positions == sorted(positions)
    assert 'href="/runs/' + RUN_ID + '/results"' in sealed
    assert 'href="/runs/' + RUN_ID + '/export"' in sealed
    unsealed = views.render_run_status(
        _status(sealed=False, results_code=records.CONSOLE_RUN_NOT_SEALED)
    )
    for page in (sealed, unsealed):
        assert pages.escape(TARGET) in page
        assert pages.escape(TARGET_COMMIT) in page
        assert ">21<" in page
    assert records.CONSOLE_RUN_NOT_SEALED in unsealed
    assert pages.escape(pages.EXPLANATIONS[records.CONSOLE_RUN_NOT_SEALED]) in unsealed
    assert ">0006 " + SEVEN_STATES[5] + "<" in unsealed
    assert ">0007 " not in unsealed
    assert "/results" not in unsealed
    assert "/export" not in unsealed
    refused = views.render_run_status(
        _status(sealed=True, results_code=read_model.READ_RECORDS_UNREADABLE)
    )
    assert read_model.READ_RECORDS_UNREADABLE in refused
    assert pages.escape(views.explanation(read_model.READ_RECORDS_UNREADABLE)) in refused
    assert "/results" not in refused


def test_the_control_detail_view_shows_each_citation_row_and_its_code() -> None:
    detail = _detail()
    row = detail["row"]
    page = views.render_control_detail(RUN_ID, detail)
    for value in (
        row["outcome"],
        row["outcome_display"],
        row["condition_codes"][0],
        row["applicability_source"],
        row["accounting_state"],
        row["accounting_reason_code"],
        row["evidence_origin"],
    ):
        assert pages.escape(value) in page, value
    assert "<pre>" + pages.escape(_dump(row["mismatch_detail"])) + "</pre>" in page
    valued = _item_with(page, pages.escape(_citation(0)))
    assert "<pre>" + pages.escape(_dump(SMALL_VALUE)) + "</pre>" in valued
    assert pages.escape(labels.ORIGIN_SYNTHETIC) in valued
    coded = _item_with(page, pages.escape(_citation(1)))
    assert citations.CITATION_POINTER_INVALID in coded
    assert pages.escape(views.explanation(citations.CITATION_POINTER_INVALID)) in coded
    assert "<pre>" not in coded
    assert pages.escape(report.NO_EVIDENCE_CITED) not in page
    bare = views.render_control_detail(RUN_ID, {"row": row, "citations": ()})
    assert pages.escape(report.NO_EVIDENCE_CITED) in bare


def test_the_results_view_shows_each_row_verbatim_and_links_its_control() -> None:
    results = _results()
    page = views.render_results(RUN_ID, results)
    assert len(results["controls"]) == 21
    for row in results["controls"]:
        assert pages.escape(row["outcome_display"]) in page
        assert 'href="/runs/' + RUN_ID + "/controls/" + row["control_id"] + '"' in page
    assert pages.escape(labels.RUN_LABEL_FIXTURE) in page


def test_the_export_view_offers_two_download_links() -> None:
    page = views.render_export(RUN_ID)
    prefix = "/runs/" + RUN_ID + "/export/"
    downloads = [href for href in _structure(page).hrefs if href.startswith(prefix)]
    assert downloads == [prefix + "report.md", prefix + "results.json"]


def test_the_export_view_offers_the_report_for_an_ok_report_code() -> None:
    """CR90G2-IN-01 (D91-11): an OK report code is not a refusal; the view is the default one."""
    shown = views.render_export(RUN_ID, report_code=records.CONSOLE_OK)
    assert shown == views.render_export(RUN_ID)


def test_the_views_module_has_one_escaping_home_and_no_outcome_literal() -> None:
    tree = ast.parse(VIEWS_PATH.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert all(alias.name.split(".")[0] != "html" for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            assert (node.module or "").split(".")[0] != "html"
        elif isinstance(node, ast.Call):
            name = None
            if isinstance(node.func, ast.Name):
                name = node.func.id
            elif isinstance(node.func, ast.Attribute):
                name = node.func.attr
            assert name not in ("open", "print"), name
        elif isinstance(node, ast.Constant) and type(node.value) is str:
            assert node.value not in ("PASS", "FAIL", "AUTHORITY_GAP", "NOT_APPLICABLE")
