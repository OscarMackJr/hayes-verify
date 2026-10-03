"""Pure comparison and observation functions for the DEMO-1B acceptance packet (32-03).

A tests-resident builder: it is not a test file, and it is not a `src` module, so the SEC-23-01
count is unchanged. It writes nothing, prints nothing, holds no `assert` statement (leak-scope
rule L1), reads no environment variable and imports only `json` and `typing`.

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
from typing import Final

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
