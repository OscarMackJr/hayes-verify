"""Phase 90 console views: pure renderers for the DEMO-6 review console's inspection screens.

This module turns the core's run status, results, control detail and run listing values into
HTML text, and renders the coded-refusal view (D90-05, D90-08, D90-09, D90-10, D90-11). It reads
no file, clock, entropy source, environment or network; the server passes every value in. Every
value a view interpolates goes through the pages module's one escaping home, `pages.escape`, and
every view is framed by `pages._page`, both called as module attributes at call time (D89-07).

Agent pick (Q8), not a ruling: one new module, apart from the pages and the server, holds the
inspection views; the module-count pin moves from 71 to 72 under OQ-9.
Agent pick (Q8), not a ruling: the views call the pages helpers as module attributes and
never import html, so the pages module stays the one escaping home and the one page frame.
Agent pick (Q8), not a ruling: a resolved value is shown as sorted, indented ASCII JSON, cut at
CAP_BYTES with a visible note; the full value is in the results JSON export.
Agent pick (Q8), not a ruling: each demo5 and store refusal code has one fixed plain sentence;
the console's own codes keep the pages explanations.
Agent pick (Q8), not a ruling: the store codes are taken from the store module's constants,
never retyped.
Agent pick (Q8), not a ruling: Run Status lists each recorded event's sequence and state, then
the results and export links for a sealed run, or the results step's code as a coded notice.
Agent pick (Q8), not a ruling: a run listing row that is not a run directory is shown as one
fixed sentence, with no name and no link.
Agent pick (Q8), not a ruling: each row's outcome and outcome display are shown verbatim; no
outcome is spelled here.
Agent pick (Q8), not a ruling: when the report step refuses, the Export page shows its code, and
the mismatch count, in place of the report link and keeps the results link (CR90G-WR-01, R90-C6).

The display cap is CAP_BYTES = 4096 bytes of a value's JSON text.
"""

from __future__ import annotations

import json
import re
from typing import Final

from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import demo5_semantics as semantics
from hayes_verify import demo6_console_pages as pages
from hayes_verify import demo6_console_records as records
from hayes_verify import run_service_store as store

CAP_BYTES: Final[int] = 4096
TRUNCATED_NOTE: Final[str] = (
    f"Value truncated at {CAP_BYTES} bytes; the full value is in the results JSON export."
)
FIXTURE_LABEL: Final[str] = pages.FIXTURE_LABEL
FALLBACK_TEXT: Final[str] = "The console refused this request."
NOT_A_RUN_TEXT: Final[str] = "A directory in the store is not a run directory."
NO_RUNS_TEXT: Final[str] = "No run is in this workspace's store."
EVENTS_TEXT: Final[str] = (
    "The recorded events are listed as the store holds them; the list is not a verified chain."
)
NOT_GIVEN_TEXT: Final[str] = "Not given"
REPORT_WITHHELD_TEXT: Final[str] = (
    "The results JSON of this run is offered as a download. The report is not offered; its "
    "refusal code is shown below."
)
STORE_CODE_PATTERN: Final[str] = "STORE_[A-Z_]+"

DEMO5_REFUSAL_MODULES: Final[tuple] = (citations, labels, read_model, report, semantics)
STORE_CODES: Final[tuple[str, ...]] = (
    store.STORE_RUN_ABSENT,
    store.STORE_LOG_NOT_INTACT,
    store.STORE_LEDGER_NOT_INTACT,
    *store.ROOT_REFUSAL_CODES,
)

# D90-10: one fixed plain explanation per demo5 refusal code; never a detail, path or traceback.
DEMO5_EXPLANATIONS: Final[dict[str, str]] = {
    read_model.READ_RECORDS_UNREADABLE: "One of the run's records could not be read.",
    read_model.READ_RECORDS_NOT_BOUND: (
        "The run's records are not bound to one another, or to the fixture corpus, by their"
        " digests."
    ),
    read_model.READ_CONTROL_SET_DIFFERS: "The run's records do not all name the same controls.",
    read_model.READ_ACCOUNTING_DISAGREES: (
        "The run's control accounting disagrees with the control results in its package."
    ),
    read_model.READ_PLACEHOLDERS_DISAGREE: (
        "The run's placeholder controls disagree with its synthetic controls label."
    ),
    read_model.READ_CONTROL_RESULT_ABSENT: (
        "An evaluated control has no control result in the run's package."
    ),
    read_model.READ_OUTPUT_INVALID: (
        "The results built from the run's records do not match the results schema."
    ),
    labels.ORIGIN_NO_EVIDENCE_CITED: (
        "An evaluated control cites no evidence record, so its evidence origin cannot be given."
    ),
    labels.ORIGIN_RECORD_UNKNOWN: (
        "A cited evidence record is not one of the records the run's evidence sources hold."
    ),
    labels.ORIGIN_SOURCE_NOT_SYNTHETIC: (
        "A fixture corpus record is not marked as synthetic, so it cannot be given a fixture"
        " origin."
    ),
    labels.ORIGIN_FIXTURE_NOT_BOUND: (
        "The fixture corpus given is not the one the run's records are bound to."
    ),
    labels.ORIGIN_RETAINED_WITHOUT_DIGEST: (
        "A replay set was given for a run whose manifest names no replay set digest."
    ),
    labels.ORIGIN_RETAINED_NOT_BOUND: (
        "The replay set given is not the one the run's manifest names."
    ),
    labels.ORIGIN_RETAINED_DISAGREES: (
        "The replay set's records disagree with the evidence records the run cites."
    ),
    labels.LABEL_CONSUMPTION_TARGET_DIFFERS: (
        "The ledger entry for this run names a target that differs from the run's manifest."
    ),
    semantics.UNKNOWN_TOKEN_CODE: (
        "A value in the run's records is not one the semantics table defines."
    ),
    report.REPORT_VALUE_UNSAFE: (
        "A value in the run's records holds characters the report cannot show safely."
    ),
    report.REPORT_DISPLAY_UNFILLED: "A report display text still has a field left unfilled.",
    report.REPORT_DERIVATION_UNKNOWN: (
        "A report claim names a derivation the report does not know."
    ),
    report.REPORT_RECORDS_NOT_ONE_RUN: (
        "The records given to the report are not all records of one run."
    ),
    report.REPORT_RETAINED_DIGEST_DIFFERS: (
        "A cited record is not in the replay set the run's manifest names."
    ),
    citations.CITATION_FORM_INVALID: "The citation is not of the form a run record citation takes.",
    citations.CITATION_NOT_IN_RUN_RECORDS: (
        "The citation names a record that is not one of this run's records."
    ),
    citations.CITATION_POINTER_INVALID: (
        "The citation points at a place the cited record does not have."
    ),
    citations.CITATION_RECORD_UNREADABLE: "The cited record could not be read.",
}

# D90-05, D90-10: one fixed plain explanation per store read code, keyed by the store constants.
STORE_EXPLANATIONS: Final[dict[str, str]] = {
    store.STORE_RUN_ABSENT: "The store holds no readable run under this id.",
    store.STORE_LOG_NOT_INTACT: "The run's event log in the store is not intact.",
    store.STORE_LEDGER_NOT_INTACT: "The store's ledger is not intact.",
    store.STORE_ROOT_UNDER_PROTECTED_TREE: (
        "The store folder sits inside a protected part of the repository."
    ),
    store.STORE_ROOT_UNDER_PLANNING: "The store folder sits inside the planning folder.",
    store.STORE_ROOT_IS_REPOSITORY_ROOT: "The store folder is the repository root itself.",
    store.STORE_ROOT_ABSENT: "The store folder does not exist.",
    store.STORE_ROOT_IS_A_LINK: "The store folder is a link.",
}


def explanation(code: object) -> str:
    """The fixed plain explanation of a code: the views tables, then the pages table, then the
    fixed fallback."""
    if type(code) is str:
        for table in (DEMO5_EXPLANATIONS, STORE_EXPLANATIONS, pages.EXPLANATIONS):
            if code in table:
                return table[code]
    return FALLBACK_TEXT


def capped_json(value: object) -> tuple[str, bool]:
    """The value as sorted, indented ASCII JSON, cut at CAP_BYTES, and whether it was cut.

    With ASCII output one character is one byte, so a cut never splits a character.
    """
    text = json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)
    if len(text) > CAP_BYTES:
        return (text[:CAP_BYTES], True)
    return (text, False)


def _run_path(run_id: object, suffix: str = "") -> str | None:
    """A run page path, only for a run id of the run-service shape."""
    if type(run_id) is str and re.fullmatch(citations.RUN_ID_PATTERN, run_id) is not None:
        return "/runs/" + run_id + suffix
    return None


def _inspection_path(run_id: str, suffix: str = "") -> str:
    """A path under a run the server has already matched; escaped where it is rendered."""
    return "/runs/" + str(run_id) + suffix


def _shown(value: object) -> object:
    return NOT_GIVEN_TEXT if value is None else value


def _code_block(code: object) -> str:
    """A code in `<code>` and its fixed explanation; never a detail."""
    return (
        "<p><code>"
        + pages.escape(code)
        + "</code></p>\n"
        + pages._sentence(explanation(code))
    )


def _value_block(value: object) -> str:
    """A value as capped JSON in an escaped `<pre>`, with the note when it was cut (D90-09)."""
    text, cut = capped_json(value)
    block = "<pre>" + pages.escape(text) + "</pre>\n"
    if cut:
        block += pages._sentence(TRUNCATED_NOTE)
    return block


def _subheading(text: str) -> str:
    return "<h2>" + pages.escape(text) + "</h2>\n"


def _manifest_rows(manifest: object) -> str:
    """The manifest's target, commit and control count, each by name (D90-08)."""
    if type(manifest) is not dict:
        return pages._sentence("The run manifest is not a readable record.")
    control_ids = manifest.get("control_ids")
    count = len(control_ids) if type(control_ids) is list else NOT_GIVEN_TEXT
    return pages._definitions(
        (
            ("Target repository", _shown(manifest.get("target_repository"))),
            ("Commit", _shown(manifest.get("commit_sha"))),
            ("Controls", count),
        )
    )


def render_coded_refusal(
    code: str,
    run_id: object,
    *,
    count: int | None = None,
    links: tuple[tuple[str, str], ...] = (),
    self_link: bool = True,
) -> str:
    """The coded-refusal view (D90-10): the code, its fixed explanation, the optional mismatch
    count, a Run Status link for a well-formed run id and the runs-index link; nothing else.

    D91-11: `links` are extra (path, label) links rendered before "Runs" (CR90-IN-09); with
    `self_link` False the Run Status link is omitted (CR90G-IN-01, ruling R91-F01)."""
    body = pages._heading("Refused") + _code_block(code)
    if count is not None:
        body += pages._definitions((("Mismatched claims", count),))
    path = _run_path(run_id) if self_link else None
    if path is not None:
        body += pages._link(path, "Run status")
    for link_path, label in links:
        body += pages._link(link_path, label)
    body += pages._link(pages.RUNS_PATH, "Runs")
    return pages._page("Refused", body)


def _index_item(row: dict) -> str:
    run_id = row.get("run_id")
    path = _run_path(run_id)
    refusal = row.get("refusal")
    if "manifest" in row and refusal is None and path is not None:
        return (
            "<li>"
            + pages._link(path, run_id)
            + _manifest_rows(row["manifest"])
            + pages._definitions((("Recorded events", _shown(row.get("event_count"))),))
            + "</li>\n"
        )
    if type(refusal) is str and re.fullmatch(STORE_CODE_PATTERN, refusal) is not None:
        named = pages._link(path, run_id) if path is not None else ""
        return "<li>" + named + _code_block(refusal) + "</li>\n"
    return "<li>" + pages._sentence(NOT_A_RUN_TEXT) + "</li>\n"


def render_runs_index(rows) -> str:
    """The runs index (D90-05): every row, a refused run with its code, and a directory that is
    not a run as one fixed sentence whose name is neither shown nor linked."""
    body = pages._heading("Runs")
    if rows:
        body += "<ul>\n" + "".join(_index_item(row) for row in rows) + "</ul>\n"
    else:
        body += pages._sentence(NO_RUNS_TEXT)
    return pages._page("Runs", body)


def render_run_status(status: dict, *, result_path: str | None = None) -> str:
    """Run Status (D90-08): the manifest, each recorded event's sequence and state in order, then
    the run label and the Results and Export links, or the results step's code as a notice.

    D91-11 (CR90-IN-09): `result_path`, when given, links to the start result this launch holds
    for the run."""
    run_id = status["run_id"]
    events = "".join(
        "<li>" + pages.escape(str(sequence) + " " + str(state)) + "</li>\n"
        for sequence, state in status["event_states"]
    )
    body = (
        pages._heading("Run status")
        + pages._definitions((("Run id", run_id),))
        + _manifest_rows(status["manifest"])
        + _subheading("Recorded events")
        + pages._sentence(EVENTS_TEXT)
        + "<ol>\n"
        + events
        + "</ol>\n"
    )
    # The core sets the run label only when the results step answered CONSOLE_OK.
    label = status.get("run_label")
    if status.get("sealed") is True and type(label) is dict:
        body += (
            pages._definitions((("Run label", label.get("text")),))
            + pages._link(_inspection_path(run_id, "/results"), "Results")
            + pages._link(_inspection_path(run_id, "/export"), "Export")
        )
    else:
        body += _code_block(status["results_code"])
    if result_path is not None:
        body += pages._link(result_path, "Start result")
    body += pages._link(pages.RUNS_PATH, "Runs")
    return pages._page("Run status", body)


def render_results(run_id: str, results: dict) -> str:
    """The Results screen: each row's outcome and outcome display verbatim, linked to its
    Control Detail."""
    items = "".join(
        "<li>"
        + pages._link(
            _inspection_path(run_id, "/controls/" + str(row["control_id"])), row["control_id"]
        )
        + pages._definitions(
            (
                ("Outcome", _shown(row["outcome"])),
                ("Outcome display", _shown(row["outcome_display"])),
            )
        )
        + "</li>\n"
        for row in results["controls"]
    )
    body = (
        pages._heading("Results")
        + pages._definitions(
            (("Run id", run_id), ("Run label", results["run"]["run_label"]["text"]))
        )
        + "<ol>\n"
        + items
        + "</ol>\n"
        + pages._link(_inspection_path(run_id), "Run status")
        + pages._link(_inspection_path(run_id, "/export"), "Export")
        + pages._link(pages.RUNS_PATH, "Runs")
    )
    return pages._page("Results", body)


def _citation_item(entry: dict) -> str:
    """One cited record: its citation and origin, then its capped value or its own code."""
    rows = pages._definitions((("Citation", entry["citation"]), ("Origin", entry["origin"])))
    if entry["code"] is not None:
        return "<li>" + rows + _code_block(entry["code"]) + "</li>\n"
    return "<li>" + rows + _value_block(entry["value"]) + "</li>\n"


def render_control_detail(run_id: str, detail: dict) -> str:
    """Control Detail (D90-09): the row's fields, its mismatch detail and each cited record."""
    row = detail["row"]
    codes = row["condition_codes"]
    shown_codes = ", ".join(str(code) for code in codes) if type(codes) is list else None
    body = (
        pages._heading("Control detail")
        + pages._definitions(
            (
                ("Run id", run_id),
                ("Control", row["control_id"]),
                ("Outcome", _shown(row["outcome"])),
                ("Outcome display", _shown(row["outcome_display"])),
                ("Condition codes", _shown(shown_codes)),
                ("Applicability source", _shown(row["applicability_source"])),
                ("Accounting state", _shown(row["accounting_state"])),
                ("Accounting reason", _shown(row["accounting_reason_code"])),
                ("Evidence origin", _shown(row["evidence_origin"])),
                ("Origin display", _shown(row["origin_display"])),
            )
        )
        + _subheading("Mismatch detail")
        + _value_block(row["mismatch_detail"])
        + _subheading("Cited records")
    )
    if detail["citations"]:
        body += "<ol>\n" + "".join(_citation_item(entry) for entry in detail["citations"])
        body += "</ol>\n"
    else:
        body += pages._sentence(report.NO_EVIDENCE_CITED)
    body += (
        pages._link(_inspection_path(run_id, "/results"), "Results")
        + pages._link(_inspection_path(run_id), "Run status")
        + pages._link(pages.RUNS_PATH, "Runs")
    )
    return pages._page("Control detail", body)


def render_export(run_id: str, *, report_code: str | None = None, count: int | None = None) -> str:
    """The Export screen (D90-11): the report and the results JSON as two downloads.

    The report link is offered only when the report step answers OK (report_code None);
    otherwise its code, and the optional mismatch count, never the lines, stand in its place,
    and the results JSON stays offered (D90-12, CR90G-WR-01, R90-C6). A report code of
    CONSOLE_OK is the OK answer, not a refusal (CR90G2-IN-01, D91-11).
    """
    if report_code is None or report_code == records.CONSOLE_OK:
        body = (
            pages._heading("Export")
            + pages._sentence(
                "The report and the results JSON of this run are offered as downloads."
            )
            + pages._link(_inspection_path(run_id, "/export/report.md"), "Report (report.md)")
        )
    else:
        body = (
            pages._heading("Export")
            + pages._sentence(REPORT_WITHHELD_TEXT)
            + _code_block(report_code)
        )
        if count is not None:
            body += pages._definitions((("Mismatched claims", count),))
    body += (
        pages._link(_inspection_path(run_id, "/export/results.json"), "Results (results.json)")
        + pages._link(_inspection_path(run_id), "Run status")
        + pages._link(pages.RUNS_PATH, "Runs")
    )
    return pages._page("Export", body)
