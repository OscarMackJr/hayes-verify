"""Committed, re-runnable builder for the W1 request to EMS governance (34-04, W1-01).

Not a test file itself. It builds the one request record asking EMS governance to publish a
`not_applicable_rule` for the 21 profiled controls, its closed schema and its markdown view. The
request is filed and never transmitted: transmitting it is the developer's act, and this module
imports nothing that can reach a network. It states no answer and sets no EMS value.

Also holds the live-path sweep helpers used by the W1-02 tests (34-04, D34-19).

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import demo3_w1_builder as w; w.write_w1_files()"
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Final

import demo3_field_measurement as m
import demo3_schema_checks as checks

from hayes_verify.demo1a_applicability_resolution import (
    CONFIRMED_EMS_PIN,
    EMS_NOT_APPLICABLE_RULE_ABSENT,
)

REQUEST_PATH: Final[Path] = m.REPO_ROOT / "docs" / "demo3" / "W1_NOT_APPLICABLE_RULE_REQUEST.json"
SCHEMA_PATH: Final[Path] = (
    m.REPO_ROOT / "docs" / "demo3" / "W1_NOT_APPLICABLE_RULE_REQUEST.schema.json"
)
VIEW_PATH: Final[Path] = m.REPO_ROOT / "docs" / "demo3" / "W1_NOT_APPLICABLE_RULE_REQUEST.md"
REGISTER_PATH: Final[str] = "docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md"
REGISTER_SECTION: Final[str] = "EMSREQ-APPLIC-RULES"
BOUND_FILES: Final[tuple[str, str, str]] = (
    "docs/demo1b/DEMO_1B_W1_PREDICTION.json",
    "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json",
    "docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json",
)
CITED_PATHS: Final[tuple[str, ...]] = (REGISTER_PATH, *BOUND_FILES)

REQUEST_KIND: Final[str] = "DEMO3_W1_NOT_APPLICABLE_RULE_REQUEST"
REQUEST_ID: Final[str] = "DEMO3-W1-REQ-001"
ADDRESSED_TO: Final[str] = "EMS governance"
REQUESTED_AUTHORITY: Final[str] = "not_applicable_rule"
REQUEST_STATEMENT: Final[str] = (
    "Hayes asks EMS governance to publish, for each listed control, a not_applicable_rule and "
    "its authority in a shape the Phase 22 resolver recognises, or to state that none will be "
    "published."
)
HAYES_SIDE_NOTE: Final[str] = (
    "The eight classification prerequisites the EMS applicability document lists, and the "
    "target contract's inability to carry them, are a Hayes-side contract fact recorded in "
    "EMSREQ-APPLIC-RULES; they are not part of this request."
)
APPLICABILITY_WHILE_OPEN: Final[str] = "APPLICABILITY_UNRESOLVED"
TRANSMISSION_STATUS: Final[str] = "NOT_TRANSMITTED"
TRANSMISSION_STATEMENT: Final[str] = (
    "Transmitting this request is the developer's act. Hayes has not transmitted it."
)
NO_ANSWER_STATEMENT: Final[str] = "Hayes states no answer to this request and sets no EMS value."
TARGET_ID: Final[str] = "TARGET-riskmvp-live"
TARGET_REPOSITORY: Final[str] = "https://github.com/oscarmackjr-twg/RiskMVP"
TARGET_COMMIT: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
MARKER_LINE: Final[str] = "**Transmission status:** NOT_TRANSMITTED"

ANSWER_OR_EMS_VALUE_TERMS: Final[tuple[str, ...]] = (
    "HAYES_HYPOTHETICAL",
    "CLASSIFICATION_MATCH",
    "KNOWN_TRUE",
    "KNOWN_FALSE",
    "EMS answered",
    "EMS has answered",
    "EMS replied",
    "the answer is",
    "the rule is",
    "has been transmitted",
    "transmitted on",
    '"TRANSMITTED"',
    "resolves as APPLICABLE",
)

LIVE_PATH_GLOBS: Final[tuple[str, ...]] = (
    "src/hayes_verify/demo2_*.py",
    "src/hayes_verify/demo3_*.py",
    "docs/demo3/*",
    "tests/fixtures/demo2/**/*",
    "tests/fixtures/demo3/**/*",
)

HAYES_EMS_VALUE_PATTERNS: Final[tuple[str, ...]] = (
    r"HAYES_HYPOTHETICAL_",
    r"RECOGNISED_NOT_APPLICABLE_RULE_KIND",
    r'"not_applicable_rule"\s*:\s*+(?!null)',
    r'"not_applicable_authority"\s*:\s*+(?!null)',
    r"\bKNOWN_TRUE\b",
    r"\bKNOWN_FALSE\b",
)


def _digest(repository_root: Path, relative: str) -> str:
    return hashlib.sha256((repository_root / relative).read_bytes()).hexdigest()


def _bound(repository_root: Path, relative: str) -> dict:
    return {"path": relative, "sha256": _digest(repository_root, relative)}


def refusing_controls(prediction: dict) -> int:
    """Controls whose own predicted refusal code is the rule-absent code, counted by code."""
    return sum(
        1
        for entry in prediction["controls"]
        if entry["predicted_refusal_code"] == EMS_NOT_APPLICABLE_RULE_ABSENT
    )


def build_w1_request(*, repository_root: Path) -> dict:
    """The request record: the 21 profile controls, the v4.1 measurement it is bound to, and the
    consts that mark it filed and not transmitted."""
    profile = m.approved_profile(repository_root=repository_root)
    prediction = json.loads((repository_root / BOUND_FILES[0]).read_bytes())
    return {
        "request_kind": REQUEST_KIND,
        "schema_version": "1",
        "request_id": REQUEST_ID,
        "addressed_to": ADDRESSED_TO,
        "requested_authority": REQUESTED_AUTHORITY,
        "request_statement": REQUEST_STATEMENT,
        "hayes_side_note": HAYES_SIDE_NOTE,
        "applicability_while_open": APPLICABILITY_WHILE_OPEN,
        "transmission_status": TRANSMISSION_STATUS,
        "transmission_statement": TRANSMISSION_STATEMENT,
        "no_answer_statement": NO_ANSWER_STATEMENT,
        "control_ids": [control["control_id"] for control in profile["controls"]],
        "cites_register": {
            "path": REGISTER_PATH,
            "section": REGISTER_SECTION,
            "sha256": _digest(repository_root, REGISTER_PATH),
        },
        "v41_measurement": {
            "w1_prediction": _bound(repository_root, BOUND_FILES[0]),
            "acceptance_packet": _bound(repository_root, BOUND_FILES[1]),
            "acceptance_record": _bound(repository_root, BOUND_FILES[2]),
            "refusal_code": EMS_NOT_APPLICABLE_RULE_ABSENT,
            "controls_refusing": refusing_controls(prediction),
        },
        "ems_pin": CONFIRMED_EMS_PIN,
        "target": {
            "target_id": TARGET_ID,
            "repository": TARGET_REPOSITORY,
            "commit": TARGET_COMMIT,
        },
    }


def answer_text_problems(text: str) -> list[str]:
    """One entry per answer or EMS-value term found in `text`."""
    return [f"term present: {term}" for term in ANSWER_OR_EMS_VALUE_TERMS if term in text]


def render_w1_request_markdown(request: dict) -> str:
    """The one renderer. Lines are joined by LF and the text ends with one LF."""
    bound = request["v41_measurement"]
    lines = [
        "# W1 request to EMS governance: not_applicable_rule",
        "",
        MARKER_LINE,
        "",
        f"Request id: {request['request_id']}",
        f"Addressed to: {request['addressed_to']}",
        f"Requested authority: {request['requested_authority']}",
        "",
        request["request_statement"],
        "",
        request["transmission_statement"],
        "",
        request["no_answer_statement"],
        "",
        request["hayes_side_note"],
        "",
        f"Applicability while this request is open: {request['applicability_while_open']}",
        "",
        "## Controls",
        "",
        *[f"- {control_id}" for control_id in request["control_ids"]],
        "",
        "## Bound to the v4.1 measurement",
        "",
        f"W1 prediction: {bound['w1_prediction']['path']}",
        f"W1 prediction sha256: {bound['w1_prediction']['sha256']}",
        f"Acceptance packet: {bound['acceptance_packet']['path']}",
        f"Acceptance packet sha256: {bound['acceptance_packet']['sha256']}",
        f"Acceptance record: {bound['acceptance_record']['path']}",
        f"Acceptance record sha256: {bound['acceptance_record']['sha256']}",
        f"Refusal code: {bound['refusal_code']}",
        f"Controls refusing: {bound['controls_refusing']}",
        "",
        "## Pin and target",
        "",
        f"EMS pin: {request['ems_pin']}",
        f"Target id: {request['target']['target_id']}",
        f"Target repository: {request['target']['repository']}",
        f"Target commit: {request['target']['commit']}",
        "",
        "## Register",
        "",
        f"Cites: {request['cites_register']['path']}",
        f"Cited section: {request['cites_register']['section']}",
        f"Register sha256: {request['cites_register']['sha256']}",
    ]
    return "\n".join(lines) + "\n"


def markdown_problems(view_text: str, request: dict) -> list[str]:
    """The first differing line, split on LF only, or `[]` when the view equals the renderer."""
    expected = render_w1_request_markdown(request).split("\n")
    actual = view_text.split("\n")
    for index in range(max(len(expected), len(actual))):
        want = expected[index] if index < len(expected) else None
        have = actual[index] if index < len(actual) else None
        if want != have:
            return [f"line {index + 1} differs: expected {want!r}, found {have!r}"]
    return []


def _obj(properties: dict) -> dict:
    return {
        "type": "object",
        "additionalProperties": False,
        "properties": properties,
        "required": sorted(properties),
    }


def _const(value: str) -> dict:
    return {"type": "string", "const": value}


def _sha() -> dict:
    return {"type": "string", "pattern": r"^[0-9a-f]{64}$"}


def _cited(path: str) -> dict:
    return _obj({"path": {"type": "string", "enum": [path]}, "sha256": _sha()})


def build_w1_schema(request: dict) -> dict:
    """The closed schema: every object closed, every string a const, an enum or a pattern."""
    schema = _obj(
        {
            "request_kind": _const(REQUEST_KIND),
            "schema_version": _const("1"),
            "request_id": _const(REQUEST_ID),
            "addressed_to": _const(ADDRESSED_TO),
            "requested_authority": _const(REQUESTED_AUTHORITY),
            "request_statement": _const(REQUEST_STATEMENT),
            "hayes_side_note": _const(HAYES_SIDE_NOTE),
            "applicability_while_open": _const(APPLICABILITY_WHILE_OPEN),
            "transmission_status": _const(TRANSMISSION_STATUS),
            "transmission_statement": _const(TRANSMISSION_STATEMENT),
            "no_answer_statement": _const(NO_ANSWER_STATEMENT),
            "control_ids": {
                "type": "array",
                "minItems": len(request["control_ids"]),
                "maxItems": len(request["control_ids"]),
                "uniqueItems": True,
                "items": {"type": "string", "pattern": r"^EMS-CTRL-[0-9]{3}$"},
            },
            "cites_register": _obj(
                {
                    "path": {"type": "string", "enum": [REGISTER_PATH]},
                    "section": _const(REGISTER_SECTION),
                    "sha256": _sha(),
                }
            ),
            "v41_measurement": _obj(
                {
                    "w1_prediction": _cited(BOUND_FILES[0]),
                    "acceptance_packet": _cited(BOUND_FILES[1]),
                    "acceptance_record": _cited(BOUND_FILES[2]),
                    "refusal_code": _const(EMS_NOT_APPLICABLE_RULE_ABSENT),
                    "controls_refusing": {"type": "integer", "minimum": 0},
                }
            ),
            "ems_pin": _const(CONFIRMED_EMS_PIN),
            "target": _obj(
                {
                    "target_id": _const(TARGET_ID),
                    "repository": _const(TARGET_REPOSITORY),
                    "commit": _const(TARGET_COMMIT),
                }
            ),
        }
    )
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "https://hayes-verify.example/demo3/w1_request.schema.json",
        **schema,
    }


def live_path_files(repository_root: Path) -> list[Path]:
    """Every regular file the live path owns, sorted: demo2/demo3 modules, records and fixtures."""
    found: set[Path] = set()
    for pattern in LIVE_PATH_GLOBS:
        found.update(path for path in repository_root.glob(pattern) if path.is_file())
    return sorted(found)


def hayes_ems_value_problems(paths: list[Path]) -> list[str]:
    """`path:pattern` per hit of a Hayes-supplied EMS value in any listed file."""
    problems: list[str] = []
    for path in paths:
        text = Path(path).read_bytes().decode("utf-8", errors="replace")
        problems.extend(
            f"{Path(path).as_posix()}:{pattern}"
            for pattern in HAYES_EMS_VALUE_PATTERNS
            if re.search(pattern, text) is not None
        )
    return problems


def write_w1_files() -> None:
    """Rebuild the request, its schema and its view; LF only."""
    request = build_w1_request(repository_root=m.REPO_ROOT)
    REQUEST_PATH.write_bytes(checks.canonical_text(request).encode("utf-8"))
    SCHEMA_PATH.write_bytes(checks.canonical_text(build_w1_schema(request)).encode("utf-8"))
    VIEW_PATH.write_bytes(render_w1_request_markdown(request).encode("utf-8"))
