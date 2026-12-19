"""Phase 89 console pages: pure renderers for the DEMO-6 review console's preparation screens.

This module turns review records, approvals and coded results into HTML text. It reads no file,
clock, entropy source, environment or network; the server passes every value in. Every value a
renderer interpolates goes through one escaping home, `escape` (D89-07).

Agent pick (Q8), not a ruling: the renderers sit in their own module, apart from the server, so
this module stays under the core's no-network sweep and only the server carries the HTTP tops.
Agent pick (Q8), not a ruling: the adapter codes live here, outside the records result contract.
Agent pick (Q8), not a ruling: after a restart the result page says no start result is held in
this launch and points to the run listing; Phase 90's Run Status replaces that page.
Agent pick (Q8), not a ruling: Phase 89 has no run-listing route, so the pointer is text only.
Agent pick (Q8), not a ruling: the field names are target_repository, commit_sha, corpus and
approver, and the corpus is a select of the records module's corpus names.
Developer ruling R89-P1: html is an expected top; this module adds only html to the tops its
first-party imports already bring.
"""

from __future__ import annotations

import html
import re
from typing import Final

from hayes_verify import demo3_fixture_run
from hayes_verify import demo5_labels as labels
from hayes_verify import demo6_console_records as records
from hayes_verify import run_service_request as request_contract

FIXTURE_LABEL: Final[str] = labels.RUN_LABEL_FIXTURE
PACKAGE_KIND: Final[str] = demo3_fixture_run.PACKAGE_KIND
RUNS_PATH: Final[str] = "/runs"

FIXTURE_CORPUS_NOTICE: Final[str] = (
    "The fixture corpus is evaluated whatever target is typed. The target repository and commit "
    "are recorded as typed; nothing compares them with the fixture corpus."
)

# Disclosure 2, agent pick (Q8): the adapter codes, outside the records result contract.
CONSOLE_HOST_REFUSED: Final[str] = "CONSOLE_HOST_REFUSED"
CONSOLE_TOKEN_REFUSED: Final[str] = "CONSOLE_TOKEN_REFUSED"
CONSOLE_ORIGIN_REFUSED: Final[str] = "CONSOLE_ORIGIN_REFUSED"
CONSOLE_ROUTE_UNKNOWN: Final[str] = "CONSOLE_ROUTE_UNKNOWN"
CONSOLE_METHOD_REFUSED: Final[str] = "CONSOLE_METHOD_REFUSED"
CONSOLE_FORM_INVALID: Final[str] = "CONSOLE_FORM_INVALID"
CONSOLE_BODY_TOO_LARGE: Final[str] = "CONSOLE_BODY_TOO_LARGE"
CONSOLE_REQUEST_MALFORMED: Final[str] = "CONSOLE_REQUEST_MALFORMED"

ADAPTER_CODES: Final[tuple[str, ...]] = (
    CONSOLE_HOST_REFUSED,
    CONSOLE_TOKEN_REFUSED,
    CONSOLE_ORIGIN_REFUSED,
    CONSOLE_ROUTE_UNKNOWN,
    CONSOLE_METHOD_REFUSED,
    CONSOLE_FORM_INVALID,
    CONSOLE_BODY_TOO_LARGE,
    CONSOLE_REQUEST_MALFORMED,
)

# Disclosure 5, agent pick (Q8): the form field names.
FIELD_TARGET: Final[str] = "target_repository"
FIELD_COMMIT: Final[str] = "commit_sha"
FIELD_CORPUS: Final[str] = "corpus"
FIELD_APPROVER: Final[str] = "approver"

TARGET_FIELD_ERROR: Final[str] = (
    "Enter a GitHub repository address of the form https://github.com/owner/name, at most 200 "
    "characters, without a .git ending."
)
COMMIT_FIELD_ERROR: Final[str] = "Enter the full 40-character lowercase hexadecimal commit."
CORPUS_FIELD_ERROR: Final[str] = "Choose one of the listed corpora."
APPROVER_FIELD_ERROR: Final[str] = "Enter the approver's name."
APPROVER_CHARACTER_ERROR: Final[str] = (
    "Remove the control or invisible formatting characters from the approver's name."
)

RUN_LISTING_POINTER: Final[str] = (
    "The start may have run. Check this workspace's run listing before you start again."
)
NO_RESULT_TEXT: Final[str] = "No start result is held in this launch of the console."
# Phase 90 plan 09 (D90-06), agent pick (Q8): a review with no store ledger entry.
RUN_NOT_STARTED_TEXT: Final[str] = "Not started: no run is recorded for this review in the store."

# D89-08: one fixed plain explanation per code; never a detail, path or traceback.
EXPLANATIONS: Final[dict[str, str]] = {
    records.CONSOLE_OK: "The action completed.",
    records.CONSOLE_WORKSPACE_PATH_EMPTY: "No workspace folder was given. Give one and try again.",
    records.CONSOLE_WORKSPACE_PATH_RELATIVE: (
        "The workspace folder must be given as a full path from the drive or root."
    ),
    records.CONSOLE_WORKSPACE_PATH_LINK: (
        "The workspace folder, or a folder above it, is a link. Choose a folder that is not a link."
    ),
    records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY: (
        "The workspace folder overlaps the Hayes repository. Choose a folder outside it."
    ),
    records.CONSOLE_WORKSPACE_PARENT_MISSING: (
        "The folder that should hold the workspace does not exist. Create it first."
    ),
    records.CONSOLE_WORKSPACE_FOREIGN: (
        "The workspace folder holds files the console did not write. If it is a half-built "
        "workspace, remove that folder and open the workspace again."
    ),
    records.CONSOLE_WORKSPACE_MARKER_INVALID: (
        "The workspace marker file is not the one the console writes. Choose another folder."
    ),
    records.CONSOLE_SANDBOX_REFUSED: (
        "The run sandbox in this workspace could not be prepared. Open a new workspace."
    ),
    records.CONSOLE_CORPUS_UNKNOWN: "The chosen corpus is not one of the listed corpora.",
    records.CONSOLE_REVIEW_INVALID: (
        "The review could not be made into a valid run request. Check the fields and try again."
    ),
    records.CONSOLE_REVIEW_UNKNOWN: "No review with that id exists in this workspace.",
    records.CONSOLE_APPROVER_MISSING: "The approver's name is missing. Enter it and approve again.",
    records.CONSOLE_APPROVAL_EXISTS: "This review is already approved; it can be approved once.",
    records.CONSOLE_APPROVAL_MISSING: "This review has no approval yet. Approve it first.",
    records.CONSOLE_APPROVAL_INVALID: (
        "The stored approval for this review is not a valid approval record."
    ),
    records.CONSOLE_AUTHORIZATION_SPENT: (
        "This authorization id has already been used for a start. Create a new review."
    ),
    records.CONSOLE_COMMIT_UNREADABLE: (
        "The Hayes repository commit could not be read, so no run was started."
    ),
    records.CONSOLE_BUSY: "Another start is in progress. Wait for it to finish.",
    records.CONSOLE_ENVELOPE_MALFORMED: (
        "The run gave an answer the console could not read. The run may still have happened."
    ),
    records.CONSOLE_STAGE_ERROR: (
        "An unexpected failure stopped this action. Nothing further was attempted."
    ),
    records.CONSOLE_RUN_ANSWERED: "The run service answered the start.",
    records.CONSOLE_WORKSPACE_NAME_INVALID: (
        "The workspace folder name is not a valid folder name. Choose a shorter, plain name."
    ),
    records.CONSOLE_APPROVER_INVALID: (
        "The approver's name holds a control or invisible formatting character."
    ),
    records.CONSOLE_RUN_UNKNOWN: "No run with this id is in this workspace's store.",
    records.CONSOLE_RUN_NOT_SEALED: (
        "The run has not been sealed. Its recorded events are shown on Run Status; results,"
        " control detail and export need a sealed run."
    ),
    records.CONSOLE_CONTROL_UNKNOWN: "The control is not one of this run's controls.",
    records.CONSOLE_REPORT_MISMATCH: (
        "The report was not offered, because some of its claims do not re-resolve against the"
        " run's records. The results JSON is still offered."
    ),
    records.CONSOLE_RUN_NOT_FIXTURE: (
        "The run's label is not the fixture-run label, so the console does not show it."
    ),
    CONSOLE_HOST_REFUSED: "The request named a host the console does not serve.",
    CONSOLE_TOKEN_REFUSED: (
        "The request did not carry this launch's access token. Use the address the console printed."
    ),
    CONSOLE_ORIGIN_REFUSED: "The form was sent from a page the console did not serve.",
    CONSOLE_ROUTE_UNKNOWN: "The console has no page at that address.",
    CONSOLE_METHOD_REFUSED: "The console does not accept that kind of request at this address.",
    CONSOLE_FORM_INVALID: "The form was not one the console sent. Open the page and try again.",
    CONSOLE_BODY_TOO_LARGE: "The form sent more data than the console accepts.",
    CONSOLE_REQUEST_MALFORMED: "The request could not be read.",
}

STYLESHEET: Final[bytes] = (
    b"body { font-family: sans-serif; max-width: 48rem; margin: 2rem auto; padding: 0 1rem; }\n"
    b".field-error { color: #8b0000; font-weight: bold; }\n"
    b".notice { border: 2px solid #444; padding: 0.5rem; }\n"
    b".fixture-label { font-weight: bold; background: #ffe; padding: 0.25rem; }\n"
)


def escape(value: object) -> str:
    """The one escaping home (D89-07): `html.escape(str(value), quote=True)`."""
    return html.escape(str(value), quote=True)


def field_problems(
    *, target_repository: object, commit_sha: object, corpus: object
) -> dict[str, str]:
    """Each field whose value fails the request shape, mapped to its fixed error."""
    problems: dict[str, str] = {}
    if (
        type(target_repository) is not str
        or len(target_repository) > request_contract.TARGET_REPOSITORY_MAX_LENGTH
        or re.fullmatch(request_contract.TARGET_REPOSITORY_PATTERN, target_repository) is None
    ):
        problems[FIELD_TARGET] = TARGET_FIELD_ERROR
    if (
        type(commit_sha) is not str
        or re.fullmatch(request_contract.COMMIT_SHA_PATTERN, commit_sha) is None
    ):
        problems[FIELD_COMMIT] = COMMIT_FIELD_ERROR
    if type(corpus) is not str or corpus not in records.CORPUS_NAMES:
        problems[FIELD_CORPUS] = CORPUS_FIELD_ERROR
    return problems


def _page(title: str, body: str) -> str:
    """The page frame: language, title, stylesheet link and the fixture label first."""
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        "<title>" + escape(title) + "</title>\n"
        '<link rel="stylesheet" href="' + escape("/static/console.css") + '">\n'
        "</head>\n"
        "<body>\n"
        '<p class="fixture-label">' + escape(FIXTURE_LABEL) + "</p>\n" + body + "</body>\n"
        "</html>\n"
    )


def _notice() -> str:
    return '<p class="notice"><strong>' + escape(FIXTURE_CORPUS_NOTICE) + "</strong></p>\n"


def _heading(text: str) -> str:
    return "<h1>" + escape(text) + "</h1>\n"


def _described_by(field: str, error: object) -> str:
    if error is None:
        return ""
    return ' aria-describedby="' + escape(field + "-error") + '"'


def _field_error(field: str, error: object) -> str:
    if error is None:
        return ""
    return (
        '<p class="field-error" id="' + escape(field + "-error") + '">' + escape(error) + "</p>\n"
    )


def _text_field(field: str, label: str, value: object, error: object) -> str:
    return (
        "<div>\n"
        '<label for="' + escape(field) + '">' + escape(label) + "</label>\n"
        '<input type="text" id="'
        + escape(field)
        + '" name="'
        + escape(field)
        + '" value="'
        + escape(value)
        + '"'
        + _described_by(field, error)
        + ">\n"
        + _field_error(field, error)
        + "</div>\n"
    )


def _definitions(rows: tuple[tuple[str, object], ...]) -> str:
    items = "".join(
        "<dt>" + escape(term) + "</dt>\n<dd>" + escape(value) + "</dd>\n" for term, value in rows
    )
    return "<dl>\n" + items + "</dl>\n"


def _link(href: str, text: str) -> str:
    return '<p><a href="' + escape(href) + '">' + escape(text) + "</a></p>\n"


def _review_path(review_id: object, action: str) -> str:
    return "/reviews/" + str(review_id) + "/" + action


def _sentence(text: str) -> str:
    return "<p>" + escape(text) + "</p>\n"


def render_new_review(
    *, values: dict[str, str] | None = None, errors: dict[str, str] | None = None
) -> str:
    """The New Review screen."""
    typed = values if values is not None else {}
    problems = errors if errors is not None else {}
    chosen = typed.get(FIELD_CORPUS)
    options = "".join(
        '<option value="'
        + escape(name)
        + '"'
        + (" selected" if chosen == name else "")
        + ">"
        + escape(name)
        + "</option>\n"
        for name in records.CORPUS_NAMES
    )
    corpus_error = problems.get(FIELD_CORPUS)
    corpus_field = (
        "<div>\n"
        '<label for="' + escape(FIELD_CORPUS) + '">' + escape("Corpus") + "</label>\n"
        '<select id="'
        + escape(FIELD_CORPUS)
        + '" name="'
        + escape(FIELD_CORPUS)
        + '"'
        + _described_by(FIELD_CORPUS, corpus_error)
        + ">\n"
        + options
        + "</select>\n"
        + _field_error(FIELD_CORPUS, corpus_error)
        + "</div>\n"
    )
    body = (
        _heading("New review")
        + _notice()
        + '<form method="post" action="'
        + escape("/reviews")
        + '">\n'
        + _text_field(
            FIELD_TARGET,
            "Target repository",
            typed.get(FIELD_TARGET, ""),
            problems.get(FIELD_TARGET),
        )
        + _text_field(
            FIELD_COMMIT, "Commit", typed.get(FIELD_COMMIT, ""), problems.get(FIELD_COMMIT)
        )
        + corpus_field
        + '<button type="submit">'
        + escape("Create review")
        + "</button>\n</form>\n"
    )
    return _page("New review", body)


def render_target(review: dict, package_kind: object) -> str:
    """The Target and Classification screen."""
    review_id = review["review_id"]
    problems = field_problems(
        target_repository=review["target_repository"],
        commit_sha=review["commit_sha"],
        corpus=review["corpus"],
    )
    # CR89-IN-11: defensive. The server stores a review only after `field_problems` passes, so
    # its routes never reach this branch; `test_every_renderer_escapes_its_values` in
    # tests/test_demo6_console_pages.py exercises it with planted field values.
    if problems:
        shape = "".join(_sentence(problem) for problem in problems.values())
    else:
        shape = _sentence(
            "The repository address and the commit both match the shape a run request requires."
        )
    if type(package_kind) is str and package_kind == PACKAGE_KIND:
        kind = (
            "<p>"
            + escape("The pinned package records are of the fixture package kind:")
            + " <code>"
            + escape(package_kind)
            + "</code></p>\n"
        )
    elif type(package_kind) is str:
        kind = (
            "<p>"
            + escape("The pinned package records are of another kind:")
            + " <code>"
            + escape(package_kind)
            + "</code></p>\n"
        )
    else:
        kind = _sentence("The pinned package records carry no recognised package kind.")
    body = (
        _heading("Target and classification")
        + _notice()
        + _definitions(
            (
                ("Review id", review_id),
                ("Target repository", review["target_repository"]),
                ("Commit", review["commit_sha"]),
                ("Corpus", review["corpus"]),
            )
        )
        + shape
        + kind
        + _link(_review_path(review_id, "plan"), "Review plan")
    )
    return _page("Target and classification", body)


def render_plan(review: dict) -> str:
    """The Review Plan screen."""
    review_id = review["review_id"]
    controls = "".join(
        "<li>" + escape(control_id) + "</li>\n"
        for control_id in request_contract.APPROVED_CONTROL_IDS
    )
    body = (
        _heading("Review plan")
        + _notice()
        + _sentence(
            "The review evaluates the approved profile's "
            + str(len(request_contract.APPROVED_CONTROL_IDS))
            + " controls, in this order. There is nothing to choose."
        )
        + "<ol>\n"
        + controls
        + "</ol>\n"
        + _definitions(
            (
                ("Profile digest", request_contract.APPROVED_PROFILE_DIGEST),
                ("EMS commit", request_contract.CONFIRMED_EMS_COMMIT),
            )
        )
        + _link(_review_path(review_id, "authorize"), "Authorization")
    )
    return _page("Review plan", body)


def render_authorize(
    review: dict,
    approval: dict | None,
    *,
    approver_value: str = "",
    approver_error: str | None = None,
    run_link: str | None = None,
    run_note: str | None = None,
    run_explanation: str | None = None,
) -> str:
    """The Authorization screen.

    Phase 90 plan 09 (D90-06): `run_link` is the run id of the review's ledger entry, already
    full-matched by the server; `run_note` is the not-started text or a refusal code.
    `run_explanation` is the refusal code's fixed explanation, given by the server only with a
    code (CR90-IN-06, D91-11).
    """
    review_id = review["review_id"]
    if approval is None:
        approve = (
            '<form method="post" action="'
            + escape(_review_path(review_id, "approve"))
            + '">\n'
            + _text_field(FIELD_APPROVER, "Approver", approver_value, approver_error)
            + '<button type="submit">'
            + escape("Approve")
            + "</button>\n</form>\n"
        )
    else:
        approve = _definitions(
            (("Approver", approval["approver"]), ("Approved at", approval["approved_at"]))
        )
    body = (
        _heading("Authorization")
        + _notice()
        + _definitions(
            (
                ("Review id", review_id),
                ("Authorization id", review["authorization_id"]),
            )
        )
        + approve
        + '<form method="post" action="'
        + escape(_review_path(review_id, "start"))
        + '">\n<button type="submit">'
        + escape("Start fixture run")
        + "</button>\n</form>\n"
        + _run_line(run_link, run_note, run_explanation)
    )
    return _page("Authorization", body)


def _run_line(
    run_link: str | None, run_note: str | None, run_explanation: str | None = None
) -> str:
    """The review's run from the ledger (D90-06): a Run Status link, a note, or nothing; a
    refusal code's explanation follows the Run definition when given (CR90-IN-06)."""
    shown = ""
    if run_link is not None:
        shown += _link(RUNS_PATH + "/" + run_link, "Run Status")
    if run_note is not None:
        shown += _definitions((("Run", run_note),))
    if run_explanation is not None:
        shown += _sentence(run_explanation)
    return shown


def _explanation(code: object) -> str | None:
    if type(code) is not str:
        return None
    return EXPLANATIONS.get(code)


def render_result(
    review_id: str,
    outcome: tuple[str, object, object] | None,
    *,
    run_link: str | None = None,
    run_note: str | None = None,
    run_explanation: str | None = None,
) -> str:
    """The minimal start result page.

    Phase 90 plan 09 (D90-06, D90-07): the run line as on the Authorization screen, and a link
    to the runs index wherever the run-listing sentence is shown.
    """
    if outcome is None:
        body = (
            _heading("Start result")
            + _definitions((("Review id", review_id),))
            + _sentence(NO_RESULT_TEXT)
            + _sentence(RUN_LISTING_POINTER)
            + _link(RUNS_PATH, "Runs")
            + _run_line(run_link, run_note, run_explanation)
        )
        return _page("Start result", body)
    code, exit_code, run_id = outcome
    shown_run_id = run_id if run_id is not None else "No run id was given."
    shown_exit_code = exit_code if exit_code is not None else "No exit code was given."
    body = _heading("Start result") + _definitions(
        (
            ("Review id", review_id),
            ("Result code", code),
            ("Exit code", shown_exit_code),
            ("Run id", shown_run_id),
        )
    )
    explanation = _explanation(code)
    if code != records.CONSOLE_RUN_ANSWERED and explanation is not None:
        body += _sentence(explanation)
    if code == records.CONSOLE_ENVELOPE_MALFORMED:
        body += _sentence(RUN_LISTING_POINTER) + _link(RUNS_PATH, "Runs")
    body += _run_line(run_link, run_note, run_explanation)
    return _page("Start result", body)


def render_refusal(
    code: str, *, exit_code: object = None, links: tuple[tuple[str, str], ...] = ()
) -> str:
    """A coded refusal page: the code, its fixed explanation and the caller's fixed links only.

    Phase 90 plan 02 (D90-04, CR89G-IN-05): each (href, text) link is rendered escaped by `_link`.
    """
    explanation = _explanation(code)
    if explanation is None:
        explanation = "The console refused this request."
    body = (
        _heading("Refused") + "<p><code>" + escape(code) + "</code></p>\n" + _sentence(explanation)
    )
    for href, text in links:
        body += _link(href, text)
    # CR90-IN-02, CR89-IN-11: defensive. No server route calls `_refuse` with an exit code, so
    # this branch is unreachable from the server's routes; it has no Runs link because no route
    # reaches it to need one, and it points to the run listing in text instead.
    # `test_the_malformed_envelope_page_shows_the_exit_code_and_points_to_the_run_listing` in
    # tests/test_demo6_console_pages.py exercises it.
    if code == records.CONSOLE_ENVELOPE_MALFORMED:
        shown_exit_code = exit_code if exit_code is not None else "No exit code was given."
        body += _definitions((("Exit code", shown_exit_code),)) + _sentence(RUN_LISTING_POINTER)
    return _page("Refused", body)


def render_continue(location: str) -> str:
    """A page with one link onward."""
    return _page("Continue", _heading("Continue") + _link(location, "Continue"))
