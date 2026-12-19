"""Phase 88 console records: the pure half of the DEMO-6 review console core.

This module builds and checks the records the console writes: the review record, the closed
approval record (D88-12), the run request and the one-hour run authorization (D88-11). It reads
no file, clock, entropy source, environment or network; the impure core passes those values in.

It also fixes the result contract that Phases 89 and 90 render: the `CONSOLE_*` result codes,
`ConsoleResult`, the stage names and the C7 error form `error <stage>: <ExcType>` (D88-07).

Agent pick (Q8), not a ruling: the v4.1 authorization carries no id, so the spent-id predicate
refuses it by structure, refusing every id that is not console-minted, beside the named v6.7 and
v6.6 draft ids and the workspace ledger.
Agent pick (Q8), not a ruling: the review and approval hand checks accept any id of the general
authorization pattern; the console-specific rule lives only in the spent-id predicate.
"""

from __future__ import annotations

import json
import re
import unicodedata
from datetime import UTC, datetime, timedelta
from typing import Final, NamedTuple

from hayes_verify import run_service_request as request_contract


class ConsoleResult(NamedTuple):
    """One coded result of a console core action; `value` is the payload or None."""

    code: str
    detail: str
    value: object


CONSOLE_OK: Final[str] = "CONSOLE_OK"
CONSOLE_WORKSPACE_PATH_EMPTY: Final[str] = "CONSOLE_WORKSPACE_PATH_EMPTY"
CONSOLE_WORKSPACE_PATH_RELATIVE: Final[str] = "CONSOLE_WORKSPACE_PATH_RELATIVE"
CONSOLE_WORKSPACE_PATH_LINK: Final[str] = "CONSOLE_WORKSPACE_PATH_LINK"
CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY: Final[str] = "CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY"
CONSOLE_WORKSPACE_PARENT_MISSING: Final[str] = "CONSOLE_WORKSPACE_PARENT_MISSING"
CONSOLE_WORKSPACE_FOREIGN: Final[str] = "CONSOLE_WORKSPACE_FOREIGN"
CONSOLE_WORKSPACE_MARKER_INVALID: Final[str] = "CONSOLE_WORKSPACE_MARKER_INVALID"
CONSOLE_SANDBOX_REFUSED: Final[str] = "CONSOLE_SANDBOX_REFUSED"
CONSOLE_CORPUS_UNKNOWN: Final[str] = "CONSOLE_CORPUS_UNKNOWN"
CONSOLE_REVIEW_INVALID: Final[str] = "CONSOLE_REVIEW_INVALID"
CONSOLE_REVIEW_UNKNOWN: Final[str] = "CONSOLE_REVIEW_UNKNOWN"
CONSOLE_APPROVER_MISSING: Final[str] = "CONSOLE_APPROVER_MISSING"
CONSOLE_APPROVAL_EXISTS: Final[str] = "CONSOLE_APPROVAL_EXISTS"
CONSOLE_APPROVAL_MISSING: Final[str] = "CONSOLE_APPROVAL_MISSING"
CONSOLE_APPROVAL_INVALID: Final[str] = "CONSOLE_APPROVAL_INVALID"
CONSOLE_AUTHORIZATION_SPENT: Final[str] = "CONSOLE_AUTHORIZATION_SPENT"
CONSOLE_COMMIT_UNREADABLE: Final[str] = "CONSOLE_COMMIT_UNREADABLE"
CONSOLE_BUSY: Final[str] = "CONSOLE_BUSY"
CONSOLE_ENVELOPE_MALFORMED: Final[str] = "CONSOLE_ENVELOPE_MALFORMED"
CONSOLE_STAGE_ERROR: Final[str] = "CONSOLE_STAGE_ERROR"
CONSOLE_RUN_ANSWERED: Final[str] = "CONSOLE_RUN_ANSWERED"
# G2I-02 (D89-01), agent pick (Q8): an invalid or over-long final workspace name.
CONSOLE_WORKSPACE_NAME_INVALID: Final[str] = "CONSOLE_WORKSPACE_NAME_INVALID"
# D90-03 (CR89G-IN-02), agent pick (Q8): an approver holding a Cc, Cf or Cs character (D92-01).
CONSOLE_APPROVER_INVALID: Final[str] = "CONSOLE_APPROVER_INVALID"
# Phase 90 plan 05 (D90-05, D90-08, D90-12, SC1), agent pick (Q8): the inspection reads' codes.
CONSOLE_RUN_UNKNOWN: Final[str] = "CONSOLE_RUN_UNKNOWN"
CONSOLE_RUN_NOT_SEALED: Final[str] = "CONSOLE_RUN_NOT_SEALED"
CONSOLE_CONTROL_UNKNOWN: Final[str] = "CONSOLE_CONTROL_UNKNOWN"
CONSOLE_REPORT_MISMATCH: Final[str] = "CONSOLE_REPORT_MISMATCH"
CONSOLE_RUN_NOT_FIXTURE: Final[str] = "CONSOLE_RUN_NOT_FIXTURE"

RESULT_CODES: Final[tuple[str, ...]] = (
    CONSOLE_OK,
    CONSOLE_WORKSPACE_PATH_EMPTY,
    CONSOLE_WORKSPACE_PATH_RELATIVE,
    CONSOLE_WORKSPACE_PATH_LINK,
    CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY,
    CONSOLE_WORKSPACE_PARENT_MISSING,
    CONSOLE_WORKSPACE_FOREIGN,
    CONSOLE_WORKSPACE_MARKER_INVALID,
    CONSOLE_SANDBOX_REFUSED,
    CONSOLE_CORPUS_UNKNOWN,
    CONSOLE_REVIEW_INVALID,
    CONSOLE_REVIEW_UNKNOWN,
    CONSOLE_APPROVER_MISSING,
    CONSOLE_APPROVAL_EXISTS,
    CONSOLE_APPROVAL_MISSING,
    CONSOLE_APPROVAL_INVALID,
    CONSOLE_AUTHORIZATION_SPENT,
    CONSOLE_COMMIT_UNREADABLE,
    CONSOLE_BUSY,
    CONSOLE_ENVELOPE_MALFORMED,
    CONSOLE_STAGE_ERROR,
    CONSOLE_RUN_ANSWERED,
    CONSOLE_WORKSPACE_NAME_INVALID,
    CONSOLE_APPROVER_INVALID,
    CONSOLE_RUN_UNKNOWN,
    CONSOLE_RUN_NOT_SEALED,
    CONSOLE_CONTROL_UNKNOWN,
    CONSOLE_REPORT_MISMATCH,
    CONSOLE_RUN_NOT_FIXTURE,
)

# D88-07; one stage per public core function (agent pick, Q8).
STAGES: Final[tuple[str, ...]] = (
    "workspace",
    "review",
    "approval",
    "start",
    "listing",
    "inspection",
)

CONSOLE_APPROVAL_KIND: Final[str] = "CONSOLE_APPROVAL"
CONSOLE_REVIEW_KIND: Final[str] = "CONSOLE_REVIEW"
WORKSPACE_MARKER_KIND: Final[str] = "CONSOLE_WORKSPACE"
WORKSPACE_MARKER_NAME: Final[str] = "console-workspace.json"

# D88-12: the closed approval record's fields.
APPROVAL_FIELDS: Final[frozenset[str]] = frozenset(
    {"record_kind", "approver", "approved_at", "review_id", "authorization_id"}
)
# Agent pick (Q8): the review record's shape.
REVIEW_FIELDS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "review_id",
        "authorization_id",
        "target_repository",
        "commit_sha",
        "corpus",
        "created_at",
    }
)

CONSOLE_ID_PREFIX: Final[str] = "RSA-CONSOLE-"
REVIEW_ID_PREFIX: Final[str] = "REVIEW-"
CONSOLE_ID_PATTERN: Final[str] = "RSA-CONSOLE-[0-9]{8}T[0-9]{6}-[0-9A-F]{8}"
REVIEW_ID_PATTERN: Final[str] = "REVIEW-[0-9]{8}T[0-9]{6}-[0-9A-F]{8}"
STAMP_PATTERN: Final[str] = "[0-9]{8}T[0-9]{6}"
SUFFIX_PATTERN: Final[str] = "[0-9A-F]{8}"

# Agent pick (Q8): built from fragments; its home is checked by test.
V66_DRAFT_AUTHORIZATION_ID: Final[str] = "RSA-V66-" + "RISKMVP-42AA362C"

# D88-13: both corpora.
CORPUS_NAMES: Final[tuple[str, ...]] = ("clean", "mismatch")
# D88-11: the authorization window is one hour.
APPROVAL_WINDOW_SECONDS: Final[int] = 3600

SPENT_V67_DETAIL: Final[str] = "the v6.7 authorization id"
SPENT_V66_DRAFT_DETAIL: Final[str] = "the v6.6 draft authorization id"
NOT_CONSOLE_MINTED_DETAIL: Final[str] = (
    "not a console-minted id; this covers the v4.1 authorization, which carries no id"
)
LEDGERED_DETAIL: Final[str] = "an id in the workspace ledger"
# CR88-IN-03 (D89-01), agent pick (Q8): an unmarked directory holding only layout names.
HALF_BUILT_WORKSPACE_DETAIL: Final[str] = (
    "half-built workspace: remove the directory and open it again"
)


def _require_utc(moment) -> None:
    if moment.utcoffset() != timedelta(0):
        raise ValueError("the moment must be an aware UTC datetime")


def stamp_text(moment) -> str:
    """The `yyyymmddThhmmss` stamp of an aware UTC moment (D88-08)."""
    _require_utc(moment)
    return moment.strftime("%Y%m%dT%H%M%S")


def instant_text(moment) -> str:
    """The `Z` instant text of an aware UTC moment, the form `is_utc_instant` accepts."""
    _require_utc(moment)
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


def _require_stamp_and_suffix(stamp: object, suffix: object) -> None:
    if not (
        type(stamp) is str
        and type(suffix) is str
        and re.fullmatch(STAMP_PATTERN, stamp) is not None
        and re.fullmatch(SUFFIX_PATTERN, suffix) is not None
    ):
        raise ValueError("the stamp or the suffix is malformed")


def console_authorization_id(stamp: str, suffix: str) -> str:
    """`RSA-CONSOLE-<stamp>-<suffix>`, 36 characters (D88-08)."""
    _require_stamp_and_suffix(stamp, suffix)
    return CONSOLE_ID_PREFIX + stamp + "-" + suffix


def review_id_for(stamp: str, suffix: str) -> str:
    """`REVIEW-<stamp>-<suffix>`, the review id paired with the minted authorization id."""
    _require_stamp_and_suffix(stamp, suffix)
    return REVIEW_ID_PREFIX + stamp + "-" + suffix


def build_review(
    *, review_id, authorization_id, target_repository, commit_sha, corpus, created_at
) -> dict:
    """The seven-field review record, values as given."""
    return {
        "record_kind": CONSOLE_REVIEW_KIND,
        "review_id": review_id,
        "authorization_id": authorization_id,
        "target_repository": target_repository,
        "commit_sha": commit_sha,
        "corpus": corpus,
        "created_at": created_at,
    }


def _matches(pattern: str, value: object) -> bool:
    return type(value) is str and re.fullmatch(pattern, value) is not None


def review_problem(record: object) -> str | None:
    """The first defect of a review record as a fixed detail, or None."""
    if type(record) is not dict:
        return "the review is not an object"
    if set(record) != REVIEW_FIELDS:
        return "the review fields are not the review record's fields"
    if record["record_kind"] != CONSOLE_REVIEW_KIND:
        return "the review record kind is wrong"
    if not _matches(REVIEW_ID_PATTERN, record["review_id"]):
        return "the review id is malformed"
    if not _matches(request_contract.AUTHORIZATION_ID_PATTERN, record["authorization_id"]):
        return "the authorization id is malformed"
    if record["corpus"] not in CORPUS_NAMES:
        return "the corpus is not a known corpus"
    if not request_contract.is_utc_instant(record["created_at"]):
        return "the creation instant is malformed"
    if request_contract.check_request(build_request(record)) is not None:
        return "the review does not make a valid run request"
    return None


def build_approval(*, approver, approved_at, review_id, authorization_id) -> dict:
    """The five-field approval record; every value is stored exactly as given (D88-10)."""
    return {
        "record_kind": CONSOLE_APPROVAL_KIND,
        "approver": approver,
        "approved_at": approved_at,
        "review_id": review_id,
        "authorization_id": authorization_id,
    }


# D92-01 (CR91-WR-01) adds Cs: a lone surrogate reaches a stored approval only through a planted
# file (json.loads decodes `\ud800`), and it cannot be UTF-8 encoded on a page. Co and Cn are not
# added (the declined option).
_REFUSED_CATEGORIES: Final[frozenset[str]] = frozenset({"Cc", "Cf", "Cs"})


def _has_control_or_format(text: str) -> bool:
    """True when any character's Unicode category is Cc, Cf or Cs (D90-03, R90-P1, D92-01)."""
    return any(unicodedata.category(character) in _REFUSED_CATEGORIES for character in text)


def approver_problem(approver: object) -> str | None:
    """The result code for an approver a reviewer typed, or None when it is acceptable.

    A missing or blank approver is CONSOLE_APPROVER_MISSING; one holding any character whose
    Unicode category is Cc, Cf or Cs is CONSOLE_APPROVER_INVALID (D90-03, CR89G-IN-02, D92-01;
    developer ruling R90-P1 puts this check in the core).
    """
    if type(approver) is not str or re.search(r"\S", approver) is None:
        return CONSOLE_APPROVER_MISSING
    if _has_control_or_format(approver):
        return CONSOLE_APPROVER_INVALID
    return None


def _approval_keys_problem(record: object) -> bool:
    return set(record) != APPROVAL_FIELDS


def approval_problem(record: object) -> str | None:
    """The first defect of an approval record as a fixed detail, or None (D88-12). It checks
    by hand what `schemas/console_approval.schema.json` states. The hand check is stricter than
    the schema on the approver, because the schema's `\\S` pattern cannot express Cc/Cf/Cs
    (CR90-IN-05, D91-11, D92-01)."""
    if type(record) is not dict:
        return "the approval is not an object"
    if _approval_keys_problem(record):
        return "the approval fields are not the approval record's fields"
    if record["record_kind"] != CONSOLE_APPROVAL_KIND:
        return "the approval record kind is wrong"
    approver = record["approver"]
    if type(approver) is not str or re.search(r"\S", approver) is None:
        return "the approver is missing"
    if _has_control_or_format(approver):
        return "the approver holds a control, format or surrogate character"
    if not request_contract.is_utc_instant(record["approved_at"]):
        return "the approval instant is malformed"
    if not _matches(REVIEW_ID_PATTERN, record["review_id"]):
        return "the review id is malformed"
    if not _matches(request_contract.AUTHORIZATION_ID_PATTERN, record["authorization_id"]):
        return "the authorization id is malformed"
    return None


def build_request(review: dict) -> dict:
    """The run request a review stands for, pinned to the approved profile and EMS pin."""
    return {
        "target_repository": review["target_repository"],
        "commit_sha": review["commit_sha"],
        "profile_digest": request_contract.APPROVED_PROFILE_DIGEST,
        "control_ids": list(request_contract.APPROVED_CONTROL_IDS),
        "ems_authority_pin": {
            "ems_commit": request_contract.CONFIRMED_EMS_COMMIT,
            "authority_path": request_contract.AUTHORITY_PATH,
            "authority_blob": request_contract.CONFIRMED_AUTHORITY_BLOB,
        },
        "run_authorization_id": review["authorization_id"],
    }


def build_authorization(review: dict, approval: dict) -> dict:
    """The run authorization: the window opens at the approval instant and closes one hour
    later (D88-11). The run service's own check enforces it; nothing here does."""
    start = approval["approved_at"]
    opened = datetime.strptime(start, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    end = instant_text(opened + timedelta(seconds=APPROVAL_WINDOW_SECONDS))
    return {
        "record_kind": request_contract.AUTHORIZATION_RECORD_KIND,
        "authorization_id": approval["authorization_id"],
        "window_start_utc": start,
        "window_end_utc": end,
        "scope": {
            "target_repository": review["target_repository"],
            "commit_sha": review["commit_sha"],
            "profile_digest": request_contract.APPROVED_PROFILE_DIGEST,
        },
    }


def spent_id_problem(
    authorization_id: object, *, v67_id: str, ledger: frozenset[str]
) -> str | None:
    """The detail of the first spent-id rule the id meets, or None (D88-09)."""
    if _is_v67_id(authorization_id, v67_id):
        return SPENT_V67_DETAIL
    if _is_v66_draft_id(authorization_id):
        return SPENT_V66_DRAFT_DETAIL
    if _is_not_console_minted(authorization_id):
        return NOT_CONSOLE_MINTED_DETAIL
    if _is_ledgered(authorization_id, ledger):
        return LEDGERED_DETAIL
    return None


def _is_v67_id(value: object, v67_id: str) -> bool:
    return value == v67_id


def _is_v66_draft_id(value: object) -> bool:
    return value == V66_DRAFT_AUTHORIZATION_ID


def _is_not_console_minted(value: object) -> bool:
    return type(value) is not str or re.fullmatch(CONSOLE_ID_PATTERN, value) is None


def _is_ledgered(value: object, ledger: frozenset[str]) -> bool:
    return value in ledger


def stage_error(stage: str, error: BaseException) -> str:
    """The C7 form `error <stage>: <ExcType>`: never the message, a path or a value (D88-07)."""
    return "error " + stage + ": " + type(error).__name__


def record_bytes(record: object) -> bytes:
    """Sorted-key, 2-space, ASCII-escaped JSON with one trailing LF."""
    return (json.dumps(record, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode(
        "ascii"
    )


MARKER_BYTES: Final[bytes] = record_bytes(
    {"marker_version": 1, "record_kind": WORKSPACE_MARKER_KIND}
)
