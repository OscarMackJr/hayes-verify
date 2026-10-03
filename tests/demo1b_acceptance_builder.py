"""Pure comparison and observation functions for the DEMO-1B acceptance packet (32-03).

A tests-resident builder: it is not a test file, and it is not a `src` module, so the SEC-23-01
count is unchanged. It writes nothing, prints nothing, holds no `assert` statement (leak-scope
rule L1), reads no environment variable and imports only `base64`, `hashlib`, `json`, `re`,
`pathlib`, `typing` and `hayes_verify.demo1b_github_transport`.

`comparison_rows` marks every field the committed prediction registered in one of three states,
set by code: `EQUAL`, `DIFFERENT`, or `NOT_CARRIED_BY_THE_PACKAGE` (a field the package does not
carry is never compared with anything: D32-18, D32-20). Three fields are compared through a named
mapping (D32-21). There is no summary verdict and no tally anywhere in the output, and a
divergence is a `DIFFERENT` row, never an exception.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_acceptance_packet.py
"""

from __future__ import annotations

import base64
import hashlib
import json
import re
from pathlib import Path
from typing import Final

from hayes_verify import demo1b_github_transport as transport

STATUS_EQUAL: Final[str] = "EQUAL"
STATUS_DIFFERENT: Final[str] = "DIFFERENT"
STATUS_NOT_CARRIED: Final[str] = "NOT_CARRIED_BY_THE_PACKAGE"
STATUSES: Final[tuple[str, ...]] = (STATUS_EQUAL, STATUS_DIFFERENT, STATUS_NOT_CARRIED)

RULE_EQUALS: Final[str] = "EQUALS"
RULE_ORDERED_LIST_EQUALS: Final[str] = "ORDERED_LIST_EQUALS"
RULE_IS_MEMBER_OF: Final[str] = "IS_MEMBER_OF"
RULE_EQUALS_MAPPED_FIELD: Final[str] = "EQUALS_MAPPED_FIELD"
RULE_EQUALS_COMPOSED_REPOSITORY_URL: Final[str] = "EQUALS_COMPOSED_REPOSITORY_URL"
RULE_NOT_COMPARED: Final[str] = "NOT_COMPARED"

MAPPED_RULES: Final[frozenset[str]] = frozenset(
    {RULE_IS_MEMBER_OF, RULE_EQUALS_MAPPED_FIELD, RULE_EQUALS_COMPOSED_REPOSITORY_URL}
)

ROW_KEYS: Final[tuple[str, ...]] = (
    "control_id",
    "field",
    "rule",
    "observed_source",
    "predicted",
    "observed",
    "status",
)

# (field, rule, observed_source) in the pinned per-control order. A None source means the
# package does not carry the field.
PER_CONTROL_FIELDS: Final[tuple[tuple[str, str, str | None], ...]] = (
    ("predicted_outcome", RULE_EQUALS, "control_results[].outcome"),
    (
        "predicted_applicability",
        RULE_EQUALS_MAPPED_FIELD,
        "unresolved_conditions[].condition_code",
    ),
    (
        "predicted_condition_codes",
        RULE_ORDERED_LIST_EQUALS,
        "control_results[].rationale.condition_codes",
    ),
    (
        "predicted_refusal_code",
        RULE_IS_MEMBER_OF,
        "control_results[].rationale.condition_codes",
    ),
    ("predicted_refusal_position", RULE_NOT_COMPARED, None),
    ("predicted_refusing_check", RULE_NOT_COMPARED, None),
)

_REPOSITORY_SOURCE: Final[str] = (
    "target_binding.target_contract.repository"
    ".{repository_host,repository_owner,repository_name}"
)

# (field, rule, observed_source) in the pinned run-level order.
RUN_LEVEL_FIELDS: Final[tuple[tuple[str, str, str | None], ...]] = (
    ("run.exit_code", RULE_NOT_COMPARED, None),
    ("run.per_state_counts", RULE_EQUALS, "per_state_counts"),
    ("run.run_status", RULE_EQUALS, "run_status"),
    ("ems_pin", RULE_EQUALS, "authority_binding.ems_commit"),
    (
        "approved_profile.document_sha256",
        RULE_EQUALS,
        "authority_binding.supported_control_profile_sha256",
    ),
    ("target.commit", RULE_EQUALS, "target_binding.target_contract.repository.commit_sha"),
    ("target.repository", RULE_EQUALS_COMPOSED_REPOSITORY_URL, _REPOSITORY_SOURCE),
    ("controls[].control_id", RULE_ORDERED_LIST_EQUALS, "control_results[].control_id"),
)

PREDICTION_METADATA_NOT_COMPARED: Final[tuple[str, ...]] = (
    "approved_profile.path",
    "falsifiers",
    "measured_by",
    "measured_on",
    "phase",
    "reading_rule",
    "record_kind",
    "record_version",
    "refusal_position_walk",
    "supersession",
)

_MISSING: Final[object] = object()


def canonical_text(value: object) -> str:
    """Compact canonical JSON text of a value (sorted keys, no spaces)."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def row_state(predicted: object, observed: object, *, carried: bool, rule: str) -> str:
    """The status of one row, set by code. A field the package does not carry is
    `NOT_CARRIED_BY_THE_PACKAGE` whatever `observed` holds; a missing observation is `DIFFERENT`."""
    if not carried or rule == RULE_NOT_COMPARED:
        return STATUS_NOT_CARRIED
    if observed is _MISSING:
        return STATUS_DIFFERENT
    if rule == RULE_IS_MEMBER_OF:
        same = isinstance(observed, list) and predicted in observed
    elif rule == RULE_ORDERED_LIST_EQUALS:
        same = isinstance(predicted, list) and isinstance(observed, list) and predicted == observed
    else:
        same = predicted == observed
    return STATUS_EQUAL if same else STATUS_DIFFERENT


def _row(
    control_id: str | None,
    field: str,
    rule: str,
    source: str | None,
    predicted: object,
    observed: object,
) -> dict:
    carried = source is not None
    status = row_state(predicted, observed, carried=carried, rule=rule)
    shown = carried and observed is not _MISSING
    return {
        "control_id": control_id,
        "field": field,
        "rule": rule,
        "observed_source": source,
        "predicted": canonical_text(predicted),
        "observed": (canonical_text(observed) if shown else "null") if carried else None,
        "status": status,
    }


def _dig(document: object, *path: str) -> object:
    node = document
    for key in path:
        if not isinstance(node, dict) or key not in node:
            return _MISSING
        node = node[key]
    return node


def _entries(package: dict, key: str) -> list[dict]:
    entries = package.get(key) if isinstance(package, dict) else None
    if not isinstance(entries, list):
        return []
    return [entry for entry in entries if isinstance(entry, dict)]


def _one_for_control(entries: list[dict], control_id: str) -> dict | None:
    found = [entry for entry in entries if entry.get("control_id") == control_id]
    return found[0] if len(found) == 1 else None


def _composed_repository_url(package: dict) -> object:
    repository = _dig(package, "target_binding", "target_contract", "repository")
    if not isinstance(repository, dict):
        return _MISSING
    parts = [repository.get(k) for k in ("repository_host", "repository_owner", "repository_name")]
    if not all(isinstance(part, str) for part in parts):
        return _MISSING
    return "https://" + parts[0] + "/" + parts[1] + "/" + parts[2]


def _control_rows(control: dict, package: dict) -> list[dict]:
    control_id = control["control_id"]
    result = _one_for_control(_entries(package, "control_results"), control_id)
    unresolved = _one_for_control(_entries(package, "unresolved_conditions"), control_id)
    codes = _dig(result, "rationale", "condition_codes") if result is not None else _MISSING
    observed_by_field = {
        "predicted_outcome": _dig(result, "outcome") if result is not None else _MISSING,
        "predicted_applicability": (
            _dig(unresolved, "condition_code") if unresolved is not None else _MISSING
        ),
        "predicted_condition_codes": codes,
        "predicted_refusal_code": codes,
    }
    rows = []
    for field, rule, source in PER_CONTROL_FIELDS:
        observed = observed_by_field.get(field, _MISSING)
        rows.append(_row(control_id, field, rule, source, control.get(field), observed))
    return rows


def _run_level_rows(prediction: dict, package: dict) -> list[dict]:
    controls = [c.get("control_id") for c in prediction.get("controls", [])]
    results = _entries(package, "control_results")
    pairs = {
        "run.exit_code": (_dig(prediction, "run", "exit_code"), _MISSING),
        "run.per_state_counts": (
            _dig(prediction, "run", "per_state_counts"),
            _dig(package, "per_state_counts"),
        ),
        "run.run_status": (_dig(prediction, "run", "run_status"), _dig(package, "run_status")),
        "ems_pin": (_dig(prediction, "ems_pin"), _dig(package, "authority_binding", "ems_commit")),
        "approved_profile.document_sha256": (
            _dig(prediction, "approved_profile", "document_sha256"),
            _dig(package, "authority_binding", "supported_control_profile_sha256"),
        ),
        "target.commit": (
            _dig(prediction, "target", "commit"),
            _dig(package, "target_binding", "target_contract", "repository", "commit_sha"),
        ),
        "target.repository": (
            _dig(prediction, "target", "repository"),
            _composed_repository_url(package),
        ),
        "controls[].control_id": (controls, [result.get("control_id") for result in results]),
    }
    rows = []
    for field, rule, source in RUN_LEVEL_FIELDS:
        predicted, observed = pairs[field]
        rows.append(_row(None, field, rule, source, predicted, observed))
    return rows


def comparison_rows(prediction: dict, package: dict) -> dict:
    """Every registered prediction field against the package, one row each, in pinned order.
    Never raises on a divergence and never omits a row; carries no summary or tally."""
    per_control: list[dict] = []
    for control in prediction.get("controls", []):
        per_control.extend(_control_rows(control, package))
    return {
        "per_control_rows": per_control,
        "run_level_rows": _run_level_rows(prediction, package),
        "falsifiers_as_registered": list(prediction.get("falsifiers", [])),
        "prediction_metadata_not_compared": list(PREDICTION_METADATA_NOT_COMPARED),
    }


# The four repository paths the run acquired. Not imported from the run entry: a test
# (`test_the_ruled_paths_are_the_run_entrys_acquisition_paths`) pins this tuple to four literals
# per 32-03's stated fallback, and no test compares it with the run entry's
# `REPOSITORY_ACQUISITION_PATHS`.
RULED_ACQUISITION_PATHS: Final[tuple[str, ...]] = (
    "README.md",
    "SECURITY.md",
    "CODEOWNERS",
    ".github/workflows/ci.yml",
)

_CONTROL_KEY: Final[str] = "control_id"


def _leaf_paths(node: object, prefix: str) -> list[str]:
    if isinstance(node, dict) and node:
        paths: list[str] = []
        for key, value in node.items():
            paths.extend(_leaf_paths(value, prefix + "." + key if prefix else key))
        return paths
    return [prefix]


def _is_covered(path: str, covered: set[str]) -> bool:
    return any(path == known or path.startswith(known + ".") for known in covered)


def uncovered_prediction_keys(prediction: dict) -> list[str]:
    """Prediction keys that are neither compared nor listed as metadata. A key of a control other
    than `control_id` must be a per-control field; every other leaf path of the document must be a
    run-level field, under `controls`, or in `PREDICTION_METADATA_NOT_COMPARED`."""
    registered = {field for field, _rule, _source in PER_CONTROL_FIELDS}
    uncovered: list[str] = []
    for control in prediction.get("controls", []):
        for key in control:
            if key != _CONTROL_KEY and key not in registered:
                uncovered.append("controls[]." + key)
    covered = {field for field, _rule, _source in RUN_LEVEL_FIELDS if "[]" not in field}
    covered.update(PREDICTION_METADATA_NOT_COMPARED)
    covered.add("controls")
    for key, value in prediction.items():
        for path in _leaf_paths(value, key):
            if not _is_covered(path, covered):
                uncovered.append(path)
    return uncovered


LEDGER_DERIVATION_RULE: Final[str] = (
    "The stage of each request is derived from request order, because the retained records "
    "carry no stage field: the first three reads are the target resolution, the reads from "
    "the second repository read to the end are the platform provider, and the reads between "
    "are the repository provider."
)

STAGE_TARGET_RESOLUTION: Final[str] = "TARGET_RESOLUTION"
STAGE_REPOSITORY_PROVIDER: Final[str] = "REPOSITORY_PROVIDER"
STAGE_PLATFORM_PROVIDER: Final[str] = "PLATFORM_PROVIDER"

KIND_REPOSITORY: Final[str] = "REPOSITORY"
KIND_COMMIT: Final[str] = "COMMIT"
KIND_TREE: Final[str] = "TREE"
KIND_BLOB: Final[str] = "BLOB"

_FORTY_HEX: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")
_SIXTY_FOUR_HEX: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{64}")
_OPENING_KINDS: Final[tuple[str, ...]] = (KIND_REPOSITORY, KIND_COMMIT, KIND_TREE)
_EVIDENCE_LIST_KEYS: Final[tuple[str, ...]] = (
    "evidence_record_id",
    "evidence_source_class",
    "acquisition_method",
    "source",
    "content_sha256",
)


class LedgerShapeUnrecognisedError(ValueError):
    """The retained records or the tree body do not have a recognised shape."""


def url_kind(url: str) -> str:
    """The kind of a retained request url, for the pinned target repository only. The url itself
    never enters an output."""
    base = transport.repository_url()
    if not isinstance(url, str):
        raise LedgerShapeUnrecognisedError("request url shape is not recognised")
    if url == base:
        return KIND_REPOSITORY
    shapes = (
        (KIND_COMMIT, base + "/commits/", ""),
        (KIND_TREE, base + "/git/trees/", "?recursive=1"),
        (KIND_BLOB, base + "/git/blobs/", ""),
    )
    for kind, prefix, suffix in shapes:
        if url.startswith(prefix) and url.endswith(suffix):
            middle = url[len(prefix) : len(url) - len(suffix)]
            if _FORTY_HEX.fullmatch(middle):
                return kind
    raise LedgerShapeUnrecognisedError("request url shape is not recognised")


def _checked_record(record: object) -> tuple[str, str, str]:
    clean = (
        isinstance(record, dict)
        and record.get("method") == "GET"
        and record.get("error") is None
        and isinstance(record.get("status"), int)
        and not isinstance(record.get("status"), bool)
        and record.get("status") == 200
        and isinstance(record.get("artifact_id"), str)
        and isinstance(record.get("body_sha256"), str)
        and _SIXTY_FOUR_HEX.fullmatch(record["body_sha256"]) is not None
    )
    if not clean:
        raise LedgerShapeUnrecognisedError("a retained request is not a clean GET")
    return record["artifact_id"], url_kind(record.get("url")), record["body_sha256"]


def request_ledger(retained_records: list[dict]) -> dict:
    """The retained-request ledger by stage, derived from request order. Raises
    `LedgerShapeUnrecognisedError` on any shape other than the recognised one."""
    if not isinstance(retained_records, list):
        raise LedgerShapeUnrecognisedError("retained records are not a list")
    checked = [_checked_record(record) for record in retained_records]
    kinds = [kind for _artifact, kind, _digest in checked]
    if tuple(kinds[:3]) != _OPENING_KINDS:
        raise LedgerShapeUnrecognisedError("the opening reads are not repository, commit, tree")
    later = [i for i, kind in enumerate(kinds) if i > 0 and kind == KIND_REPOSITORY]
    if not later:
        raise LedgerShapeUnrecognisedError("there is no second repository read")
    boundary = later[0]
    stage_of = [
        (
            STAGE_TARGET_RESOLUTION
            if index < 3
            else STAGE_REPOSITORY_PROVIDER
            if index < boundary
            else STAGE_PLATFORM_PROVIDER
        )
        for index in range(len(checked))
    ]
    stages = [
        {
            "stage": stage,
            "request_count": stage_of.count(stage),
            "artifact_ids": [
                checked[i][0] for i in range(len(checked)) if stage_of[i] == stage
            ],
        }
        for stage in (STAGE_TARGET_RESOLUTION, STAGE_REPOSITORY_PROVIDER, STAGE_PLATFORM_PROVIDER)
    ]
    return {
        "derivation_rule": LEDGER_DERIVATION_RULE,
        "every_request_is_a_get_with_status_200_and_no_error": True,
        "request_total": len(checked),
        "stages": stages,
        "artifacts": [
            {
                "artifact_id": checked[i][0],
                "stage": stage_of[i],
                "url_kind": checked[i][1],
                "body_sha256": checked[i][2],
            }
            for i in range(len(checked))
        ],
    }


def evidence_record_list(package: dict) -> dict:
    """The package's evidence records as identifiers and digests only, in package order."""
    records = package.get("evidence_records") if isinstance(package, dict) else None
    if not isinstance(records, list) or not all(isinstance(r, dict) for r in records):
        raise LedgerShapeUnrecognisedError("evidence records are not a list of records")
    listed = [{key: record.get(key) for key in _EVIDENCE_LIST_KEYS} for record in records]
    return {"evidence_records": listed, "evidence_record_count": len(listed)}


def ruled_path_listing(
    tree_body: bytes, ruled_paths: tuple[str, ...], evidence_records: list
) -> dict:
    """The ruled paths against the retained tree listing, parsed in memory. Emits only the entry
    count, the truncated flag, and per ruled path a boolean and the evidence record ids."""
    try:
        body = json.loads(tree_body)
        tree = body["tree"]
        truncated = body["truncated"]
        listed = {entry["path"] for entry in tree}
        entry_count = len(tree)
        if not isinstance(truncated, bool) or not all(isinstance(p, str) for p in listed):
            raise LedgerShapeUnrecognisedError("tree body shape is not recognised")
    except Exception:  # noqa: BLE001
        raise LedgerShapeUnrecognisedError("tree body shape is not recognised") from None
    return {
        "entry_count": entry_count,
        "truncated": truncated,
        "ruled_paths": [
            {
                "path": path,
                "listed_in_retained_tree": path in listed,
                "evidence_record_ids": [
                    record.get("evidence_record_id")
                    for record in evidence_records
                    if isinstance(record, dict)
                    and isinstance(record.get("source"), str)
                    and record["source"].endswith(":" + path)
                ],
            }
            for path in ruled_paths
        ],
    }


DISCLOSURE_IDS: Final[tuple[str, ...]] = (
    "W1",
    "W2",
    "W3",
    "W4",
    "W5",
    "SEAMLESS_CLASSES",
    "NO_PER_CONTROL_PASS_CRITERION",
    "WORKFLOW_FILE_WORDING",
    "ONE_COPY",
    "REPLAY_INJECTED_INPUTS",
    "PREDICTED_FIELDS_NOT_CARRIED",
    "ROWS_COMPARED_THROUGH_A_RULE",
    "REPLAY_AND_EXIT_ARE_NOT_ACCEPTANCE",
)

NOT_PREDICTED_STATEMENT: Final[str] = (
    "Nothing in this section was registered by the prediction. None of it is compared with "
    "the prediction and none of it is shown as a match."
)


def not_predicted_section(
    *, retained_records: list[dict], tree_body: bytes, ruled_paths: tuple[str, ...], package: dict
) -> dict:
    """What the prediction never registered: the request ledger, the evidence list, the ruled
    paths and the retained tree. It is never a comparison row. Every `TREE` read must share one
    body digest, else `LedgerShapeUnrecognisedError`."""
    ledger = request_ledger(retained_records)
    evidence = evidence_record_list(package)
    listing = ruled_path_listing(tree_body, ruled_paths, evidence["evidence_records"])
    tree_reads = [a for a in ledger["artifacts"] if a["url_kind"] == KIND_TREE]
    digests = {a["body_sha256"] for a in tree_reads}
    if len(digests) != 1:
        raise LedgerShapeUnrecognisedError("the tree reads do not share one body digest")
    return {
        "statement": NOT_PREDICTED_STATEMENT,
        "request_ledger": ledger,
        "evidence_records": evidence["evidence_records"],
        "evidence_record_count": evidence["evidence_record_count"],
        "ruled_paths": listing["ruled_paths"],
        "retained_tree": {
            "artifact_ids": [a["artifact_id"] for a in tree_reads],
            "body_sha256": next(iter(digests)),
            "entry_count": listing["entry_count"],
            "truncated": listing["truncated"],
        },
    }


BANNED_RECORD_KIND: Final[str] = "AUTHORIZATION_OF_RECORD"
_DISCOVERY_ID_TOKENS: Final[tuple[str, ...]] = ("result", "evidence")


def discovery_token_problems(schema_documents: dict, record_documents: dict) -> list[str]:
    """Names of documents that carry a DEMO-0 discovery token: a schema `$id` containing
    `result` or `evidence`, or a record whose `record_kind` is the authorization kind."""
    problems: list[str] = []
    for name, schema in schema_documents.items():
        schema_id = schema.get("$id", "") if isinstance(schema, dict) else ""
        for token in _DISCOVERY_ID_TOKENS:
            if token in schema_id:
                problems.append(name + ": $id carries " + token)
    for name, record in record_documents.items():
        if isinstance(record, dict) and record.get("record_kind") == BANNED_RECORD_KIND:
            problems.append(name + ": record_kind is " + BANNED_RECORD_KIND)
    return problems


# ---------------------------------------------------------------------------------------------
# The packet's closed-schema vocabulary (32-04 Task 2): every code-bearing field is an exact
# enumeration of the values this run's package holds. An unknown value fails closed at schema
# validation; no executor widens an enumeration.
# ---------------------------------------------------------------------------------------------

COMPOSED_REPOSITORY_URL_SOURCE: Final[str] = _REPOSITORY_SOURCE

OBSERVED_SOURCES: Final[tuple[str, ...]] = (
    "control_results[].outcome",
    "unresolved_conditions[].condition_code",
    "control_results[].rationale.condition_codes",
    "per_state_counts",
    "run_status",
    "authority_binding.ems_commit",
    "authority_binding.supported_control_profile_sha256",
    "target_binding.target_contract.repository.commit_sha",
    "control_results[].control_id",
    COMPOSED_REPOSITORY_URL_SOURCE,
)

_TARGET_COMMIT: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
_SOURCE_BASE: Final[str] = "live_github_api:oscarmackjr-twg/RiskMVP"
_SOURCE_AT_COMMIT: Final[str] = _SOURCE_BASE + "@" + _TARGET_COMMIT + ":"

EVIDENCE_SOURCES: Final[tuple[str, ...]] = (
    _SOURCE_BASE + ":repository_metadata",
    _SOURCE_AT_COMMIT + "README.md",
    _SOURCE_AT_COMMIT + ".github/workflows/ci.yml",
    _SOURCE_AT_COMMIT + ".github/workflows/deploy.yml",
)

# Built from fragments so no constant carries a pinned run-record path in one piece (P32-H14).
CONSUMPTION_RECORD_PATH: Final[str] = ".planning/v4.1-DEMO1B-" + "CONSUMP" + "TION" + ".json"
PREDICTION_PATH: Final[str] = "docs/demo1b/DEMO_1B_W1_PREDICTION.json"
REPLAY_RECORD_PATH: Final[str] = "docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json"
CITATION_PATH: Final[str] = "registry/archive_assessment_applicability_authority.json"
EARLIER_READING_PATH: Final[str] = (
    ".planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-RED-OBSERVATIONS.md"
)
EARLIER_READING_SECTION: Final[str] = (
    "31-06 follow-up -- the three open observations, by inspection of the retained responses"
)
EARLIER_READING_ROLE: Final[str] = (
    "earlier reading, cited; not the source of any figure in this packet"
)

WHAT_THIS_PACKET_IS_NOT: Final[tuple[str, ...]] = (
    "This packet makes no compliance claim about the target repository.",
    "This packet carries no aggregate score, grade or percentage.",
    "Exit code 0, a byte-identical replay and a sealed package are not acceptance.",
    (
        "Acceptance is the developer's ruling at the blocking checkpoint; nothing in this "
        "packet records it or implies it."
    ),
)

COMPARISON_STATEMENT: Final[str] = (
    "Each row is marked by code and names its rule and the package source it read. There is no "
    "summary and no verdict. A row marked NOT_CARRIED_BY_THE_PACKAGE is neither a match nor a "
    "divergence: the run cannot confirm or refute that predicted field. A row whose rule is "
    "IS_MEMBER_OF, EQUALS_MAPPED_FIELD or EQUALS_COMPOSED_REPOSITORY_URL is compared through "
    "that rule; EQUAL on such a row is a match under the rule, not an identical-field match."
)

_STATES: Final[tuple[str, ...]] = (
    "AUTHORITY_GAP",
    "FAIL",
    "HUMAN_REVIEW_REQUIRED",
    "NOT_APPLICABLE",
    "PASS",
    "UNSUPPORTED",
)
_CONDITION_CODES: Final[tuple[str, ...]] = (
    "APPLICABILITY_UNRESOLVED",
    "EMS_NOT_APPLICABLE_RULE_ABSENT",
    "EVALUATOR_NOT_INVOKED",
)
_RUN_STATUS: Final[str] = "NO_CONTROL_RESOLVED"
_STAGES: Final[tuple[str, ...]] = (
    STAGE_TARGET_RESOLUTION,
    STAGE_REPOSITORY_PROVIDER,
    STAGE_PLATFORM_PROVIDER,
)

REGISTERED_FALSIFIERS: Final[tuple[str, ...]] = (
    "Any control's outcome is other than UNSUPPORTED.",
    (
        "Any control's refusal code is other than EMS_NOT_APPLICABLE_RULE_ABSENT, or its "
        "condition codes differ from the three predicted."
    ),
    "per_state_counts is other than UNSUPPORTED 21 with every other state 0.",
    "run_status is other than NO_CONTROL_RESOLVED, or the exit code is other than 0.",
    (
        "An acquisition read error (403, 404, rate limit, truncated or paginated-away listing) "
        "produces a governed stop instead of a sealed package."
    ),
    (
        "Applicability is resolved at an EMS commit other than ems_pin, or against a profile "
        "whose document_sha256 differs from approved_profile.document_sha256."
    ),
    "The run's control set differs from the 21 control ids named here.",
)

PACKET_ENUMS: Final[dict[str, tuple[str, ...]]] = {
    "package_kind": ("DEMO1B_LIVE_ASSESSMENT_PACKAGE",),
    "target_id": ("TARGET-riskmvp-live",),
    "target_commit_sha": (_TARGET_COMMIT,),
    "started_point": ("BEFORE_ANY_REQUEST", "AT_FIRST_REQUEST"),
    "consumption_path": (CONSUMPTION_RECORD_PATH,),
    "prediction_path": (PREDICTION_PATH,),
    "replay_path": (REPLAY_RECORD_PATH,),
    "run_status": (_RUN_STATUS,),
    "control_outcome": _STATES,
    "condition_code": _CONDITION_CODES,
    "citation_path": (CITATION_PATH,),
    "limitation_code": ("LIVE_PACKAGE_NOT_PROMOTED", "PLATFORM_ALERT_FLAG_MAY_BE_ABSENT"),
    "row_field": (
        "predicted_outcome",
        "predicted_applicability",
        "predicted_condition_codes",
        "predicted_refusal_code",
        "predicted_refusal_position",
        "predicted_refusing_check",
        "run.exit_code",
        "run.per_state_counts",
        "run.run_status",
        "ems_pin",
        "approved_profile.document_sha256",
        "target.commit",
        "target.repository",
        "controls[].control_id",
    ),
    "row_rule": (
        RULE_EQUALS,
        RULE_ORDERED_LIST_EQUALS,
        RULE_IS_MEMBER_OF,
        RULE_EQUALS_MAPPED_FIELD,
        RULE_EQUALS_COMPOSED_REPOSITORY_URL,
        RULE_NOT_COMPARED,
    ),
    "row_status": STATUSES,
    "observed_source": OBSERVED_SOURCES,
    "falsifier": REGISTERED_FALSIFIERS,
    "prediction_metadata": PREDICTION_METADATA_NOT_COMPARED,
    "stage": _STAGES,
    "url_kind": (KIND_REPOSITORY, KIND_COMMIT, KIND_TREE, KIND_BLOB),
    "ledger_derivation_rule": (LEDGER_DERIVATION_RULE,),
    "evidence_source_class": ("EMS_REPOSITORY_EVIDENCE", "EMS_PLATFORM_EVIDENCE"),
    "acquisition_method": (
        "LIVE_GITHUB_COMMIT_TREE_BLOB_READ",
        "LIVE_GITHUB_REPOSITORY_METADATA_READ",
        "LIVE_GITHUB_WORKFLOW_BLOB_READ",
    ),
    "evidence_source": EVIDENCE_SOURCES,
    "ruled_path": RULED_ACQUISITION_PATHS,
}

# RCODE: the ten codes a comparison row may hold in `predicted` or `observed`.
_RCODES: Final[tuple[str, ...]] = (*_STATES, *_CONDITION_CODES, _RUN_STATUS)
_P_RCODE: Final[str] = "(?:" + "|".join(_RCODES) + ")"
_P_QRCODE: Final[str] = '"' + _P_RCODE + '"'
_P_N: Final[str] = "[0-9]{1,3}"
_P_QCTRL: Final[str] = '"EMS-CTRL-[0-9]{3}"'
_P_CODE_LIST: Final[str] = r"\[(?:" + _P_QRCODE + "(?:," + _P_QRCODE + r"){0,7})?\]"
_P_CTRL_LIST: Final[str] = r"\[(?:" + _P_QCTRL + "(?:," + _P_QCTRL + r"){0,63})?\]"
_P_PAIR: Final[str] = '"' + _P_RCODE + '":' + _P_N
_P_OBJECT: Final[str] = r"\{" + _P_PAIR + "(?:," + _P_PAIR + r"){0,7}\}"
_P_REFUSING_CHECK: Final[str] = (
    r'"src/hayes_verify/demo1a_applicability_resolution\.py:_entry_refusal"'
)
_P_REPOSITORY: Final[str] = r'"https://github\.com/oscarmackjr-twg/RiskMVP"'

_P_ALTERNATIVES: Final[tuple[str, ...]] = (
    "null",
    _P_N,
    _P_QRCODE,
    _P_CODE_LIST,
    '"[0-9a-f]{40}"',
    '"[0-9a-f]{64}"',
    _P_CTRL_LIST,
    _P_OBJECT,
    _P_REFUSING_CHECK,
    _P_REPOSITORY,
)

PREDICTED_OBSERVED_PATTERN: Final[str] = "^(?:" + "|".join(_P_ALTERNATIVES) + ")$"

PACKET_INTEGER_POINTERS: Final[frozenset[str]] = frozenset(
    {
        *("/per_state_counts/" + state for state in _STATES),
        "/control_count",
        "/not_predicted/request_ledger/request_total",
        "/not_predicted/request_ledger/stages/*/request_count",
        "/not_predicted/evidence_record_count",
        "/not_predicted/retained_tree/entry_count",
    }
)


def _get(document: object, *path: str) -> object:
    node = document
    for key in path:
        if not isinstance(node, dict) or key not in node:
            return None
        node = node[key]
    return node


def _packet_controls(package: dict) -> list[dict]:
    controls = []
    for result in _entries(package, "control_results"):
        citations = result.get("applicability_rule_citations")
        controls.append(
            {
                "control_id": result.get("control_id"),
                "outcome": result.get("outcome"),
                "condition_codes": _get(result, "rationale", "condition_codes"),
                "evidence_citation_ids": result.get("evidence_citations"),
                "applicability_rule_citation_paths": [
                    c.get("path") for c in citations if isinstance(c, dict)
                ]
                if isinstance(citations, list)
                else None,
            }
        )
    return controls


def build_packet(
    *,
    package: dict,
    package_sha256: str,
    retained_records: list[dict],
    tree_body: bytes,
    ruled_paths: tuple[str, ...],
    prediction: dict,
    prediction_sha256: str,
    consumption_record: dict,
    consumption_sha256: str,
    consumption_commit: str,
    replay_record: dict,
    replay_record_sha256: str,
    disclosures: list[dict],
) -> dict:
    """The acceptance packet, assembled from values already read. Pure: no file read, no clock, no
    environment, no git. It never raises on a `DIFFERENT` row and never validates or coerces a
    code; the closed schema does that."""
    repository = ("target_binding", "target_contract", "repository")
    manifest = package.get("run_manifest")
    results = _entries(package, "control_results")
    limitations = _entries(package, "known_limitations")
    return {
        "record_kind": "DEMO1_ACCEPTANCE_PACKET",
        "schema_version": "1.0.0",
        "what_this_packet_is_not": list(WHAT_THIS_PACKET_IS_NOT),
        "subject": {
            "package_sha256": package_sha256,
            "package_kind": package.get("package_kind"),
            "target_id": _get(package, "target_binding", "target_id"),
            "target_commit_sha": _get(package, *repository, "commit_sha"),
            "target_contract_sha256": _get(package, "target_binding", "target_contract_sha256"),
            "ems_commit": _get(package, "authority_binding", "ems_commit"),
            "supported_control_profile_sha256": _get(
                package, "authority_binding", "supported_control_profile_sha256"
            ),
            "hayes_commit": _get(manifest, "hayes_commit"),
            "run_id": _get(manifest, "run_id"),
            "started_at_utc": _get(manifest, "started_at_utc"),
            "finished_at_utc": _get(manifest, "finished_at_utc"),
            "consumption_record": {
                "path": CONSUMPTION_RECORD_PATH,
                "commit": consumption_commit,
                "sha256": consumption_sha256,
                "started_point": _get(consumption_record, "started_point"),
            },
            "prediction": {"path": PREDICTION_PATH, "sha256": prediction_sha256},
            "replay_record": {
                "path": REPLAY_RECORD_PATH,
                "sha256": replay_record_sha256,
                "output_sha256": _get(replay_record, "output_sha256"),
            },
        },
        "per_state_counts": package.get("per_state_counts"),
        "control_count": len(results),
        "run_status": package.get("run_status"),
        "controls": _packet_controls(package),
        "known_limitation_codes": [entry.get("limitation_code") for entry in limitations],
        "comparison": {
            **comparison_rows(prediction, package),
            "statement": COMPARISON_STATEMENT,
        },
        "not_predicted": not_predicted_section(
            retained_records=retained_records,
            tree_body=tree_body,
            ruled_paths=ruled_paths,
            package=package,
        ),
        "earlier_reading": {
            "path": EARLIER_READING_PATH,
            "section": EARLIER_READING_SECTION,
            "role": EARLIER_READING_ROLE,
        },
        "disclosures": disclosures,
    }


_SUBJECT: Final[str] = "/properties/subject/properties/"
_CONSUMPTION: Final[str] = _SUBJECT + "consumption_record/properties/"
_CONTROL_ITEM: Final[str] = "/properties/controls/items/properties/"
_COMPARISON: Final[str] = "/properties/comparison/properties/"
_LEDGER: Final[str] = "/properties/not_predicted/properties/request_ledger/properties/"
_NOT_PREDICTED: Final[str] = "/properties/not_predicted/properties/"
_ROW_ITEM: Final[tuple[str, ...]] = (
    _COMPARISON + "per_control_rows/items/properties/",
    _COMPARISON + "run_level_rows/items/properties/",
)

# Schema pointer -> the PACKET_ENUMS key whose values the node's `enum` or `const` must equal.
CODE_BEARING_POINTERS: Final[dict[str, str]] = {
    _SUBJECT + "package_kind": "package_kind",
    _SUBJECT + "target_id": "target_id",
    _SUBJECT + "target_commit_sha": "target_commit_sha",
    _CONSUMPTION + "started_point": "started_point",
    _CONSUMPTION + "path": "consumption_path",
    _SUBJECT + "prediction/properties/path": "prediction_path",
    _SUBJECT + "replay_record/properties/path": "replay_path",
    "/properties/run_status": "run_status",
    _CONTROL_ITEM + "outcome": "control_outcome",
    _CONTROL_ITEM + "condition_codes/items": "condition_code",
    _CONTROL_ITEM + "applicability_rule_citation_paths/items": "citation_path",
    "/properties/known_limitation_codes/items": "limitation_code",
    **{row + "field": "row_field" for row in _ROW_ITEM},
    **{row + "rule": "row_rule" for row in _ROW_ITEM},
    **{row + "status": "row_status" for row in _ROW_ITEM},
    **{row + "observed_source/anyOf/0": "observed_source" for row in _ROW_ITEM},
    _COMPARISON + "falsifiers_as_registered/items": "falsifier",
    _COMPARISON + "prediction_metadata_not_compared/items": "prediction_metadata",
    _LEDGER + "derivation_rule": "ledger_derivation_rule",
    _LEDGER + "stages/items/properties/stage": "stage",
    _LEDGER + "artifacts/items/properties/stage": "stage",
    _LEDGER + "artifacts/items/properties/url_kind": "url_kind",
    _NOT_PREDICTED + "evidence_records/items/properties/evidence_source_class": (
        "evidence_source_class"
    ),
    _NOT_PREDICTED + "evidence_records/items/properties/acquisition_method": (
        "acquisition_method"
    ),
    _NOT_PREDICTED + "evidence_records/items/properties/source": "evidence_source",
    _NOT_PREDICTED + "ruled_paths/items/properties/path": "ruled_path",
}


# ---------------------------------------------------------------------------------------------
# The one renderer (32-11, D32-06): the `.md` view is a function of the packet alone. It computes
# no count, sum or grouping the packet does not already carry, and its fixed template strings
# carry no pinned vocabulary, tally, proportion or verdict wording (D32-08).
# ---------------------------------------------------------------------------------------------


def _cell(value: object) -> str:
    return value if isinstance(value, str) else canonical_text(value)


def _table(header: tuple[str, ...], rows: list[list[object]]) -> list[str]:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    for row in rows:
        lines.append("| " + " | ".join(_cell(value) for value in row) + " |")
    return lines


def _flat_lines(node: object, prefix: str) -> list[str]:
    if isinstance(node, dict):
        lines: list[str] = []
        for key, value in node.items():
            lines.extend(_flat_lines(value, prefix + key))
        return lines
    return ["- " + prefix + ": " + _cell(node)]


def _flat_nested(node: dict) -> list[str]:
    lines: list[str] = []
    for key, value in node.items():
        if isinstance(value, dict):
            lines.extend(_flat_lines(value, key + "."))
        else:
            lines.append("- " + key + ": " + _cell(value))
    return lines


def _row_tables(rows: list[dict]) -> list[str]:
    header = ("field", "rule", "observed source", "predicted", "observed", "status")
    lines: list[str] = []
    current: object = _MISSING
    body: list[list[object]] = []
    for row in rows:
        if row.get("control_id") != current and body:
            lines.extend(_table(header, body) + [""])
            body = []
        if row.get("control_id") != current:
            current = row.get("control_id")
            if current is not None:
                lines.extend(["### " + _cell(current), ""])
        body.append(
            [row[key] for key in ("field", "rule", "observed_source", "predicted", "observed")]
            + [row["status"]]
        )
    if body:
        lines.extend(_table(header, body) + [""])
    return lines


def _not_predicted_lines(section: dict) -> list[str]:
    ledger = section["request_ledger"]
    lines = [section["statement"], "", "### Request ledger", ""]
    scalars = {key: ledger[key] for key in ledger if key not in ("stages", "artifacts")}
    lines.extend(_flat_nested(scalars))
    lines.append("")
    for stage in ledger["stages"]:
        lines.append("- " + _cell(stage["stage"]) + ": " + _cell(stage["request_count"]))
        lines.append("  " + _cell(stage["artifact_ids"]))
    lines.append("")
    artifacts = ledger["artifacts"]
    lines.extend(
        _table(
            ("artifact", "stage", "url kind", "body digest"),
            [[a["artifact_id"], a["stage"], a["url_kind"], a["body_sha256"]] for a in artifacts],
        )
    )
    count = _cell(section["evidence_record_count"])
    lines.extend(["", "### Evidence records", "", "- count: " + count])
    records = section["evidence_records"]
    if records:
        keys = tuple(records[0])
        lines.append("")
        lines.extend(_table(keys, [[record[key] for key in keys] for record in records]))
    lines.extend(["", "### Ruled paths against the retained tree", ""])
    lines.extend(
        _table(
            ("path", "listed in retained tree", "evidence records"),
            [
                [p["path"], p["listed_in_retained_tree"], p["evidence_record_ids"]]
                for p in section["ruled_paths"]
            ],
        )
    )
    lines.extend(["", "### Retained tree", ""])
    lines.extend(_flat_nested(section["retained_tree"]))
    return lines


def render_packet_markdown(packet: dict) -> str:
    """The `.md` view of the packet: the only renderer, a function of `packet` alone."""
    lines = ["# DEMO-1 Acceptance Packet", ""]
    lines.extend("- " + statement for statement in packet["what_this_packet_is_not"])
    lines.extend(["", "## Subject", ""])
    lines.extend(_flat_nested(packet["subject"]))
    lines.extend(["", "## Per-state counts", ""])
    for state, number in packet["per_state_counts"].items():
        lines.append("- " + state + ": " + _cell(number))
    lines.append("- control_count: " + _cell(packet["control_count"]))
    lines.append("- run_status: " + _cell(packet["run_status"]))
    lines.extend(["", "## Controls", ""])
    lines.extend(
        _table(
            ("control", "outcome", "condition codes", "evidence citations", "rule citations"),
            [
                [
                    c["control_id"],
                    c["outcome"],
                    c["condition_codes"],
                    c["evidence_citation_ids"],
                    c["applicability_rule_citation_paths"],
                ]
                for c in packet["controls"]
            ],
        )
    )
    comparison = packet["comparison"]
    lines.extend(["", "## Comparison with the pre-registered prediction", ""])
    lines.extend([comparison["statement"], ""])
    lines.extend(_row_tables(comparison["per_control_rows"]))
    lines.extend(["### Run level", ""])
    lines.extend(_row_tables(comparison["run_level_rows"]))
    lines.extend(["### Falsifiers as registered", ""])
    lines.extend("- " + falsifier for falsifier in comparison["falsifiers_as_registered"])
    lines.extend(["", "### Prediction metadata not compared", ""])
    lines.extend("- " + name for name in comparison["prediction_metadata_not_compared"])
    lines.extend(["", "## Not predicted", ""])
    lines.extend(_not_predicted_lines(packet["not_predicted"]))
    lines.extend(["", "## Known limitation codes", ""])
    lines.extend("- " + code for code in packet["known_limitation_codes"])
    lines.extend(["", "## Disclosures", ""])
    for disclosure in packet["disclosures"]:
        lines.extend(
            ["### " + disclosure["disclosure_id"] + " -- " + disclosure["title"], ""]
        )
        lines.extend([disclosure["statement"], "", "Sources:", ""])
        for source in disclosure["sources"]:
            lines.append(
                "- " + _cell(source["path"]) + " (" + _cell(source["locator"]) + "): "
                + _cell(source["quote"])
            )
        lines.append("")
    lines.extend(["## Earlier reading", ""])
    lines.extend(_flat_nested(packet["earlier_reading"]))
    return "\n".join(lines) + "\n"


def markdown_problems(view_text: str, packet: dict) -> list[str]:
    """`[]` when `view_text` is exactly what `render_packet_markdown` renders for `packet`;
    otherwise one problem naming the first differing line number. Splits on newline (never
    `splitlines()`) so an appended trailing line is compared against padding."""
    expected = render_packet_markdown(packet)
    if view_text == expected:
        return []
    want_lines = expected.split("\n")
    got_lines = view_text.split("\n")
    for index in range(max(len(want_lines), len(got_lines))):
        want = want_lines[index] if index < len(want_lines) else None
        got = got_lines[index] if index < len(got_lines) else None
        if want != got:
            return ["line " + str(index + 1) + ": expected " + repr(want) + ", got " + repr(got)]
    return []


# ---------------------------------------------------------------------------------------------
# The read-only loader (32-05, D32-07): reads the sealed package and the committed inputs, and
# builds the packet in memory. It writes, copies and logs nothing, and holds no `assert`.
# ---------------------------------------------------------------------------------------------

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
CONSUMPTION_RECORD_COMMIT: Final[str] = "a0117dfbeb998b9ab98c88c49b53ba5a0414d120"
DISCLOSURES_PATH: Final[str] = "docs/demo1b/DEMO_1_ACCEPTANCE_DISCLOSURES.json"
PACKET_PATH: Final[str] = "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json"
PACKET_VIEW_PATH: Final[str] = "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.md"
_PACKAGE_FILE: Final[str] = "package.json"
_RETAINED_DIRNAME: Final[str] = "retained_responses"
_ARTIFACT_STEM: Final[re.Pattern[str]] = re.compile(r"RESP-[0-9]{4}")


def _read_bytes(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except Exception:  # noqa: BLE001
        raise LedgerShapeUnrecognisedError("a required input could not be read") from None


def _parse_json_bytes(raw: bytes) -> object:
    try:
        return json.loads(raw.decode("utf-8"))
    except Exception:  # noqa: BLE001
        raise LedgerShapeUnrecognisedError("a required input is not JSON") from None


def _digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _json_dict(raw: bytes) -> dict:
    parsed = _parse_json_bytes(raw)
    if not isinstance(parsed, dict):
        raise LedgerShapeUnrecognisedError("a required input is not a JSON object")
    return parsed


def _retained_pairs(run_directory: Path) -> list[tuple[dict, bytes]]:
    """Every retained record with its body bytes, in artifact order. Each record's own
    `body_sha256` must equal its body file's sha256."""
    directory = Path(run_directory) / _RETAINED_DIRNAME
    try:
        stems = sorted(path.stem for path in directory.glob("RESP-*.json"))
    except Exception:  # noqa: BLE001
        raise LedgerShapeUnrecognisedError("the retained set could not be listed") from None
    if not stems or not all(_ARTIFACT_STEM.fullmatch(stem) for stem in stems):
        raise LedgerShapeUnrecognisedError("the retained set is not recognised")
    pairs: list[tuple[dict, bytes]] = []
    for stem in stems:
        record = _json_dict(_read_bytes(directory / (stem + ".json")))
        body = _read_bytes(directory / (stem + ".body"))
        if record.get("body_sha256") != _digest(body):
            raise LedgerShapeUnrecognisedError("a retained body does not match its record")
        pairs.append((record, body))
    return pairs


def load_packet_inputs(run_directory: Path) -> dict:
    """Read-only: the package bytes, the retained records, the first `TREE` read's body, the
    committed prediction, consumption record, replay record and disclosure file, each with its
    sha256. The keys are exactly `build_packet`'s keyword arguments."""
    root = Path(run_directory)
    package_bytes = _read_bytes(root / _PACKAGE_FILE)
    pairs = _retained_pairs(root)
    records = [record for record, _body in pairs]
    tree_bodies = [body for record, body in pairs if url_kind(record.get("url")) == KIND_TREE]
    if not tree_bodies:
        raise LedgerShapeUnrecognisedError("there is no tree read")
    prediction_bytes = _read_bytes(REPO_ROOT / PREDICTION_PATH)
    consumption_bytes = _read_bytes(REPO_ROOT / CONSUMPTION_RECORD_PATH)
    replay_bytes = _read_bytes(REPO_ROOT / REPLAY_RECORD_PATH)
    disclosures = _json_dict(_read_bytes(REPO_ROOT / DISCLOSURES_PATH)).get("disclosures")
    if not isinstance(disclosures, list):
        raise LedgerShapeUnrecognisedError("the disclosure file is not recognised")
    return {
        "package": _json_dict(package_bytes),
        "package_sha256": _digest(package_bytes),
        "retained_records": records,
        "tree_body": tree_bodies[0],
        "ruled_paths": RULED_ACQUISITION_PATHS,
        "prediction": _json_dict(prediction_bytes),
        "prediction_sha256": _digest(prediction_bytes),
        "consumption_record": _json_dict(consumption_bytes),
        "consumption_sha256": _digest(consumption_bytes),
        "consumption_commit": CONSUMPTION_RECORD_COMMIT,
        "replay_record": _json_dict(replay_bytes),
        "replay_record_sha256": _digest(replay_bytes),
        "disclosures": disclosures,
    }


def build_packet_from_run_directory(run_directory: Path) -> dict:
    """The packet built from the sealed run directory and the committed inputs, in memory."""
    return build_packet(**load_packet_inputs(run_directory))


def integer_leaf_pointers(document: object, prefix: str = "") -> list[str]:
    """The pointer of every integer leaf of a document, booleans excluded, array items as `*`."""
    if isinstance(document, bool):
        return []
    if isinstance(document, int):
        return [prefix]
    if isinstance(document, dict):
        return [
            pointer
            for key, value in document.items()
            for pointer in integer_leaf_pointers(value, prefix + "/" + key)
        ]
    if isinstance(document, list):
        return [
            pointer
            for value in document
            for pointer in integer_leaf_pointers(value, prefix + "/*")
        ]
    return []


# ---------------------------------------------------------------------------------------------
# The sweeps (32-05 Task 3, D32-05, D32-08 part 2): no retained body bytes, no pinned vocabulary
# beyond counted exceptions. A problem names a pointer or line and a digest, never the window.
# ---------------------------------------------------------------------------------------------

BODY_SWEEP_WINDOW: Final[int] = 32
BODY_SWEEP_MASKS: Final[tuple[str, ...]] = (
    _TARGET_COMMIT,
    "https://github.com/" + "oscarmackjr-twg/RiskMVP",
)


def _string_leaves(node: object, pointer: str) -> list[tuple[str, str]]:
    if isinstance(node, str):
        return [(pointer, node)]
    if isinstance(node, dict):
        return [
            leaf
            for key, value in node.items()
            for leaf in _string_leaves(value, pointer + "/" + key)
        ]
    if isinstance(node, list):
        return [
            leaf
            for index, value in enumerate(node)
            for leaf in _string_leaves(value, pointer + "/" + str(index))
        ]
    return []


def packet_text_units(packet: dict, view_text: str) -> list[tuple[str, str]]:
    """Every string leaf of the packet (labelled by JSON pointer) and every line of the view
    (labelled by line number)."""
    units = [("json " + pointer, leaf) for pointer, leaf in _string_leaves(packet, "")]
    for number, line in enumerate(view_text.split("\n"), 1):
        units.append(("md line " + str(number), line))
    return units


def _parse_or_none(text: str) -> object:
    try:
        try:
            return json.loads(text)
        except ValueError:
            return None
    except Exception:  # noqa: BLE001
        raise LedgerShapeUnrecognisedError("a body text could not be examined") from None


def _blob_text(parsed: dict) -> str | None:
    content = parsed.get("content")
    if not isinstance(content, str) or parsed.get("encoding") != "base64":
        return None
    try:
        try:
            return base64.b64decode(content).decode("utf-8", errors="replace")
        except ValueError:
            return None
    except Exception:  # noqa: BLE001
        raise LedgerShapeUnrecognisedError("a blob body could not be examined") from None


def body_corpus(raw: bytes) -> list[str]:
    """The texts one retained body is swept as: its bytes decoded with replacement, every string
    leaf of it where it parses as JSON, and the decoded content of a base64 blob."""
    try:
        text = raw.decode("utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        raise LedgerShapeUnrecognisedError("a body could not be decoded") from None
    texts = [text]
    parsed = _parse_or_none(text)
    if parsed is not None:
        texts.extend(leaf for _pointer, leaf in _string_leaves(parsed, ""))
    if isinstance(parsed, dict):
        blob = _blob_text(parsed)
        if blob is not None:
            texts.append(blob)
    return texts


def _windows(texts: list[str]) -> set[str]:
    seen: set[str] = set()
    for text in texts:
        for start in range(len(text) - BODY_SWEEP_WINDOW + 1):
            seen.add(text[start : start + BODY_SWEEP_WINDOW])
    return seen


def body_sweep_problems(packet_texts: list[tuple[str, str]], bodies: list[str]) -> list[str]:
    """One problem per 32-character window of a packet text, after the two pinned masks, that
    occurs in any body text. Empty `bodies` raises `LedgerShapeUnrecognisedError`."""
    if not bodies:
        raise LedgerShapeUnrecognisedError("there are no body texts to sweep")
    seen = _windows(bodies)
    problems: list[str] = []
    for label, text in packet_texts:
        masked = text
        for mask in BODY_SWEEP_MASKS:
            masked = masked.replace(mask, " ")
        for start in range(len(masked) - BODY_SWEEP_WINDOW + 1):
            window = masked[start : start + BODY_SWEEP_WINDOW]
            if window in seen:
                problems.append(label + ": window sha256 " + _digest(window.encode("utf-8")))
    return problems


def sealed_body_sweep_problems(run_directory: Path, packet: dict, view_text: str) -> dict:
    """The governed sealed reader: reads the retained bodies in memory and sweeps the packet and
    its view against them. Returns exactly `{"body_text_count": n, "problems": [...]}`."""
    bodies = [text for _record, raw in _retained_pairs(run_directory) for text in body_corpus(raw)]
    problems = body_sweep_problems(packet_text_units(packet, view_text), bodies)
    return {"body_text_count": len(bodies), "problems": problems}


VOCABULARY_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"compliant|compliance|score|grade|percent|%|pass rate|certified", re.IGNORECASE
)

_NOT_ACCEPTANCE_LINES: Final[tuple[str, ...]] = tuple(
    "- " + sentence for sentence in WHAT_THIS_PACKET_IS_NOT[:2]
)

# (kind, locator, term, count). In the view the locator is the sha256 of the rendered line.
PINNED_VOCABULARY_EXCEPTIONS: Final[tuple[tuple[str, str, str, int], ...]] = (
    ("json", "/what_this_packet_is_not/0", "compliance", 1),
    ("json", "/what_this_packet_is_not/1", "score", 1),
    ("json", "/what_this_packet_is_not/1", "grade", 1),
    ("json", "/what_this_packet_is_not/1", "percent", 1),
    ("md", _digest(_NOT_ACCEPTANCE_LINES[0].encode("utf-8")), "compliance", 1),
    ("md", _digest(_NOT_ACCEPTANCE_LINES[1].encode("utf-8")), "score", 1),
    ("md", _digest(_NOT_ACCEPTANCE_LINES[1].encode("utf-8")), "grade", 1),
    ("md", _digest(_NOT_ACCEPTANCE_LINES[1].encode("utf-8")), "percent", 1),
)


def vocabulary_hits(packet: dict, view_text: str) -> list[tuple[str, str, str]]:
    """Every (kind, locator, lowercased term) hit of the vocabulary pattern: JSON string leaves by
    pointer, view lines by the line's sha256."""
    hits: list[tuple[str, str, str]] = []
    for pointer, leaf in _string_leaves(packet, ""):
        found = VOCABULARY_PATTERN.finditer(leaf)
        hits.extend(("json", pointer, m.group(0).lower()) for m in found)
    for line in view_text.split("\n"):
        digest = _digest(line.encode("utf-8"))
        hits.extend(("md", digest, m.group(0).lower()) for m in VOCABULARY_PATTERN.finditer(line))
    return hits


def vocabulary_problems(
    packet: dict,
    view_text: str,
    exceptions: tuple[tuple[str, str, str, int], ...] = PINNED_VOCABULARY_EXCEPTIONS,
) -> list[str]:
    """Hits not covered by the counted exceptions, and exceptions whose count is not met."""
    found: dict[tuple[str, str, str], int] = {}
    for hit in vocabulary_hits(packet, view_text):
        found[hit] = found.get(hit, 0) + 1
    allowed = {(kind, locator, term): count for kind, locator, term, count in exceptions}
    problems: list[str] = []
    for key, count in sorted(found.items()):
        if allowed.get(key) != count:
            problems.append("unexpected " + key[0] + " hit " + key[2] + " at " + key[1][:24])
    for key, count in sorted(allowed.items()):
        if key not in found:
            problems.append("exception unused: " + key[0] + " " + key[2] + " at " + key[1][:24])
    return problems
