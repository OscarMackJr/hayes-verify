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

RUN_LISTING_POINTER: Final[str] = (
    "The start may have run. Check this workspace's run listing before you start again."
)
NO_RESULT_TEXT: Final[str] = "No start result is held in this launch of the console."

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


def render_new_review(
    *, values: dict[str, str] | None = None, errors: dict[str, str] | None = None
) -> str:
    """The New Review screen."""
    return ""  # 89-03 skeleton


def render_target(review: dict, package_kind: object) -> str:
    """The Target and Classification screen."""
    return ""  # 89-03 skeleton


def render_plan(review: dict) -> str:
    """The Review Plan screen."""
    return ""  # 89-03 skeleton


def render_authorize(
    review: dict,
    approval: dict | None,
    *,
    approver_value: str = "",
    approver_error: str | None = None,
) -> str:
    """The Authorization screen."""
    return ""  # 89-03 skeleton


def render_result(review_id: str, outcome: tuple[str, object, object] | None) -> str:
    """The minimal start result page."""
    return ""  # 89-03 skeleton


def render_refusal(code: str, *, exit_code: object = None) -> str:
    """A coded refusal page: the code and its fixed explanation only."""
    return ""  # 89-03 skeleton


def render_continue(location: str) -> str:
    """A page with one link onward."""
    return ""  # 89-03 skeleton
