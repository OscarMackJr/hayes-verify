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

from typing import Final, NamedTuple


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
)

# D88-07; one stage per public core function (agent pick, Q8).
STAGES: Final[tuple[str, ...]] = ("workspace", "review", "approval", "start", "listing")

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


def stamp_text(moment) -> str:
    return ""  # 88-01 skeleton


def instant_text(moment) -> str:
    return ""  # 88-01 skeleton


def console_authorization_id(stamp: str, suffix: str) -> str:
    return ""  # 88-01 skeleton


def review_id_for(stamp: str, suffix: str) -> str:
    return ""  # 88-01 skeleton


def build_review(
    *, review_id, authorization_id, target_repository, commit_sha, corpus, created_at
) -> dict:
    return {}  # 88-01 skeleton


def review_problem(record: object) -> str | None:
    return None  # 88-01 skeleton


def build_approval(*, approver, approved_at, review_id, authorization_id) -> dict:
    return {}  # 88-01 skeleton


def approval_problem(record: object) -> str | None:
    return None  # 88-01 skeleton


def _approval_keys_problem(record: object) -> bool:
    return False  # 88-01 skeleton


def build_request(review: dict) -> dict:
    return {}  # 88-01 skeleton


def build_authorization(review: dict, approval: dict) -> dict:
    return {}  # 88-01 skeleton


def spent_id_problem(
    authorization_id: object, *, v67_id: str, ledger: frozenset[str]
) -> str | None:
    return None  # 88-01 skeleton


def _is_v67_id(value: object, v67_id: str) -> bool:
    return False  # 88-01 skeleton


def _is_v66_draft_id(value: object) -> bool:
    return False  # 88-01 skeleton


def _is_not_console_minted(value: object) -> bool:
    return False  # 88-01 skeleton


def _is_ledgered(value: object, ledger: frozenset[str]) -> bool:
    return False  # 88-01 skeleton


def stage_error(stage: str, error: BaseException) -> str:
    return ""  # 88-01 skeleton


def record_bytes(record: object) -> bytes:
    return b""  # 88-01 skeleton


MARKER_BYTES: Final[bytes] = record_bytes(
    {"marker_version": 1, "record_kind": WORKSPACE_MARKER_KIND}
)
