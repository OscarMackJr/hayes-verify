"""Pure comparison and observation functions for the DEMO-1B acceptance packet (32-03).

A tests-resident builder: it is not a test file, and it is not a `src` module, so the SEC-23-01
count is unchanged. It writes nothing, prints nothing, holds no `assert` statement (leak-scope
rule L1), reads no environment variable and imports only `json`, `re`, `typing` and
`hayes_verify.demo1b_github_transport`.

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

import json
import re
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


# The four repository paths the run acquired, equal to the run entry's
# `REPOSITORY_ACQUISITION_PATHS` (a test pins the equality).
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
