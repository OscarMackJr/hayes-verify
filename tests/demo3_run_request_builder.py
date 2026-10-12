"""Committed, re-runnable builder for the Phase 38 run-authorization request (38-03, GATE-01).

Not a test file itself. It builds the one request record the developer rules on at GATE-02, its
closed schema and its markdown view. Every figure, code, label and digest is read from a committed
record; none is typed here. The request authorizes no run, holds no words of approval, and names
the target as a proposal that no agent has looked up. This module imports nothing that can reach a
network and never contacts the target repository.

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import demo3_run_request_builder as b; b.write_request_files()"
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
from pathlib import Path
from typing import Final

import demo3_run_request_endpoints as endpoints
import demo3_schema_checks as checks

REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent

REQUEST_RELATIVE_PATH: Final[str] = "docs/demo3/RUN_AUTHORIZATION_REQUEST.json"
SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/RUN_AUTHORIZATION_REQUEST.schema.json"
VIEW_RELATIVE_PATH: Final[str] = "docs/demo3/RUN_AUTHORIZATION_REQUEST.md"
REQUEST_PATH: Final[Path] = REPO_ROOT / REQUEST_RELATIVE_PATH
SCHEMA_PATH: Final[Path] = REPO_ROOT / SCHEMA_RELATIVE_PATH
VIEW_PATH: Final[Path] = REPO_ROOT / VIEW_RELATIVE_PATH

PHASE_34_COUNTS_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS.json"
POST_CRITERIA_COUNTS_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json"
COMPARISON_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_COMPARISON.json"
PACKAGE_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_PACKAGE.json"
TEST_ONLY_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json"
W1_REQUEST_PATH: Final[str] = "docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json"
DESIGN_RECORD_PATH: Final[str] = endpoints.DESIGN_RECORD_RELATIVE_PATH
ACCEPTANCE_PACKET_PATH: Final[str] = "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json"
CLAUDE_PATH: Final[str] = "CLAUDE.md"
CLAUDE_SECTION: Final[str] = "Scope amendment -- v4.1 DEMO-1B one-run acceptance"
PIN_DATE_RE: Final[re.Pattern[str]] = re.compile(
    r"Appended (\d{4}-\d{2}-\d{2}) at v4\.1's opening"
)
APPROVAL_RE: Final[re.Pattern[str]] = re.compile(r'owner approval evidenced by "([^"]*)"')
SCHEMA_ID: Final[str] = "https://hayes-verify.example/demo3/run_authorization_request.schema.json"

REQUEST_KIND: Final[str] = "DEMO3_RUN_AUTHORIZATION_REQUEST"
REQUEST_ID: Final[str] = "DEMO3-RUN-REQUEST-001"
AUTHORIZATION_STATUS: Final[str] = "NO_RUN_AUTHORIZED"
MARKER_LINE: Final[str] = "**Authorization status:** NO_RUN_AUTHORIZED"
PROPOSAL_LABEL: Final[str] = "PROPOSAL -- NOT CONFIRMED"
OWNER_STATUS: Final[str] = "NOT_GIVEN"
OWNER_SLOT: Final[str] = "<OWNER as ruled>"
NOT_KNOWN_CODE: Final[str] = "NOT_KNOWN"
SEAM_LIMITATION_CODE: Final[str] = "FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM"
SUPPLIED_LIMITATION_CODE: Final[str] = "SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075"
SUPPLIED_SOURCE_CODE: Final[str] = "SUPPLIED_DIGEST_BOUND_ARTIFACT"

NO_RUN_STATEMENT: Final[str] = (
    "This request, the draft Scope amendment and the review packet authorize no run. "
    "CLAUDE.md Section Scope governs unamended."
)
GATE_SCOPE_STATEMENT: Final[str] = (
    "The GATE-02 ruling is only a decision whether to request a new authorization. No answer "
    "starts a run, edits CLAUDE.md, changes the transport allowlist or sends the W1 request."
)
NO_EMS_VALUE_STATEMENT: Final[str] = "Hayes sets and assumes no EMS value."
NO_LIVE_ENTRY_STATEMENT: Final[str] = (
    "No live entry exists for the demo3 layer: the Phase 37 entry wires fixture providers only "
    "(D37-12), and v5.0 added no network-capable import. Either candidate run needs build work "
    "in a later milestone before it could start."
)
TWO_COUNTS_STATEMENT: Final[str] = (
    "Two counts are stated and never merged: fixture_evaluable and live_reachable."
)
RUN_A_LABEL: Final[str] = "Run A -- as things stand"
RUN_A_PRECONDITION: Final[str] = "A new authorization; nothing else changes."
RUN_A_UNKNOWN_REASON: Final[str] = "None: the outcome is pre-registered."
RUN_B_LABEL: Final[str] = "Run B -- conditional on an EMS answer to W1"
RUN_B_PRECONDITION: Final[str] = (
    "EMS publishes not_applicable_rule in answer to the W1 request. Until then Run B is not "
    "requestable as a run."
)
RUN_B_OUTCOME: Final[str] = "Not known."
RUN_B_UNKNOWN_REASON: Final[str] = (
    "The figure after an EMS answer is not known, because Hayes may not assume an EMS value. "
    "The pre-registered live_reachable count stays {n} until EMS answers."
)
FIXTURE_EVALUABLE_STATEMENT: Final[str] = (
    "fixture_evaluable rests on the test-only applicability seam. It is not a live prediction "
    "and not an upper bound."
)
STALENESS_STATEMENT: Final[str] = (
    "Pinned on {pinned_on}. No agent has checked whether it is still the commit the developer "
    "would want."
)
LOOKUP_STATEMENT: Final[str] = (
    "No agent has looked up, resolved, contacted or verified this repository or this commit. A "
    "different value given at GATE-02 is recorded verbatim and unverified."
)
PRIOR_APPROVAL_STATEMENT: Final[str] = (
    "The v4.1 owner approval was for one run, is consumed, and cannot be reused."
)
ASKED_AT_STATEMENT: Final[str] = (
    "A new owner-approval statement is asked at GATE-02, in the developer's own words, and "
    "recorded verbatim."
)
SUPPLIED_STATEMENT: Final[str] = (
    "Each of these four controls needs an artifact the developer supplies."
)
SLOT_NAMING_STATEMENT: Final[str] = (
    "A real acquisition must meet the slot-naming rule of the Phase 37 entry: each record's "
    "source names exactly its own design slot. The entry compares slot ids without regard to "
    "case and the collector compares them exactly (CR37-W3)."
)
SENDING_STATEMENT: Final[str] = "Sending the W1 request is the developer's act; no agent sends it."
PRECONDITION_STATEMENT: Final[str] = "Sending it is not a precondition of the run decision."

AUTHORIZING_TERMS: Final[tuple[str, ...]] = (
    "is hereby",
    "is authorized",
    "are authorized",
    "is permitted",
    "are permitted",
    "hereby authoriz",
    "Permitted, exactly once",
    "is approved",
    "approval is given",
    "may start",
    "may proceed",
)

RUN_KEYS: Final[tuple[str, ...]] = (
    "run_id",
    "label",
    "precondition",
    "requestable_now",
    "pre_registered_live_reachable_count",
    "control_total",
    "outcome_known",
    "expected_outcome",
    "expected_reason_code",
    "unknown_reason",
    "fixture_evaluable_count",
    "fixture_evaluable_basis",
    "fixture_evaluable_statement",
)
ENUM_KEYS: Final[frozenset[str]] = frozenset({"source_code", "code"})


class SourceDisagreementError(ValueError):
    """Two committed sources disagree on the target or on a bound digest."""


def _digest(repository_root: Path, relative: str) -> str:
    return hashlib.sha256((repository_root / relative).read_bytes()).hexdigest()


def _bound(repository_root: Path, relative: str) -> dict:
    return {"path": relative, "sha256": _digest(repository_root, relative)}


def _json(repository_root: Path, relative: str) -> dict:
    return json.loads((repository_root / relative).read_bytes().decode("utf-8"))


def load_sources(repository_root: Path) -> dict:
    """Every source read once; the consumption record is reached through the packet's citation."""
    packet = _json(repository_root, ACCEPTANCE_PACKET_PATH)
    consumption_path = packet["subject"]["consumption_record"]["path"]
    return {
        "counts_phase_34": _json(repository_root, PHASE_34_COUNTS_PATH),
        "counts_post_criteria": _json(repository_root, POST_CRITERIA_COUNTS_PATH),
        "comparison": _json(repository_root, COMPARISON_PATH),
        "w1": _json(repository_root, W1_REQUEST_PATH),
        "design": _json(repository_root, DESIGN_RECORD_PATH),
        "packet": packet,
        "consumption_path": consumption_path,
        "consumption": _json(repository_root, consumption_path),
        "claude": (repository_root / CLAUDE_PATH).read_bytes().decode("utf-8"),
        "list_a": endpoints.list_a(repository_root),
    }


def _agree(label: str, values: list) -> None:
    if any(value != values[0] for value in values[1:]):
        raise SourceDisagreementError(f"{label}: committed sources disagree: {values}")


def _target_checks(sources: dict) -> str:
    """Raises unless every source names the same target; returns the pinned date."""
    target = sources["consumption"]["target"]
    subject = sources["packet"]["subject"]
    list_a = sources["list_a"]
    claude = sources["claude"]
    _agree("commit", [target["commit_sha"], subject["target_commit_sha"]])
    _agree("target id", [target["target_id"], subject["target_id"]])
    _agree("repository owner", [target["repository_owner"], list_a["repository_owner"]])
    _agree("repository name", [target["repository_name"], list_a["repository_name"]])
    expected_url = f"https://{target['repository_host']}/{target['repository_owner']}/"
    _agree("repository url", [target["repository_url"], expected_url + target["repository_name"]])
    if target["repository_url"] not in claude:
        raise SourceDisagreementError("CLAUDE.md does not hold the repository url")
    if target["commit_sha"] not in claude:
        raise SourceDisagreementError("CLAUDE.md does not hold the commit")
    dates = PIN_DATE_RE.findall(claude)
    if len(dates) != 1:
        raise SourceDisagreementError(f"CLAUDE.md pin date matched {len(dates)} times")
    return dates[0]


def _input_checks(repository_root: Path, sources: dict) -> None:
    inputs = sources["comparison"]["inputs"]
    cited = {
        "phase_34_counts": PHASE_34_COUNTS_PATH,
        "post_criteria_counts": POST_CRITERIA_COUNTS_PATH,
        "package": PACKAGE_PATH,
        "test_only_artifact": TEST_ONLY_PATH,
    }
    for name, relative in cited.items():
        _agree(name, [inputs[name]["path"], relative])
        _agree(name + " digest", [inputs[name]["sha256"], _digest(repository_root, relative)])
    ids = [row["control_id"] for row in sources["design"]["rows"]]
    _agree("control ids", [ids, sources["w1"]["control_ids"]])


def _limitation(sources: dict, code: str) -> dict:
    found = [x for x in sources["comparison"]["limitations"] if x["code"] == code]
    if len(found) != 1:
        raise SourceDisagreementError(f"limitation {code} found {len(found)} times")
    return copy.deepcopy(found[0])


def _count_block(counts: dict, relative: str, repository_root: Path) -> dict:
    return {
        **_bound(repository_root, relative),
        "live_reachable_count": counts["live_reachable_count"],
        "fixture_evaluable_count": counts["fixture_evaluable_count"],
        "live_reachable_reason_counts": copy.deepcopy(counts["live_reachable_reason_counts"]),
    }


def _candidate_runs(sources: dict) -> list[dict]:
    post = sources["counts_post_criteria"]
    total, reached = post["control_total"], post["live_reachable_count"]
    reasons = post["live_reachable_reason_counts"]
    if len(reasons) != 1 or reasons[0]["count"] != total:
        raise SourceDisagreementError("post-criteria live_reachable reasons are not uniform")
    code = reasons[0]["reason"]
    basis = _limitation(sources, SEAM_LIMITATION_CODE)["code"]
    shared = {
        "pre_registered_live_reachable_count": reached,
        "control_total": total,
        "fixture_evaluable_count": post["fixture_evaluable_count"],
        "fixture_evaluable_basis": basis,
        "fixture_evaluable_statement": FIXTURE_EVALUABLE_STATEMENT,
    }
    run_a = {
        "run_id": "RUN_A",
        "label": RUN_A_LABEL,
        "precondition": RUN_A_PRECONDITION,
        "requestable_now": True,
        "outcome_known": True,
        "expected_outcome": (
            f"{total} of {total} controls refused with {code}; live_reachable {reached} of {total}."
        ),
        "expected_reason_code": code,
        "unknown_reason": RUN_A_UNKNOWN_REASON,
        **shared,
    }
    run_b = {
        "run_id": "RUN_B",
        "label": RUN_B_LABEL,
        "precondition": RUN_B_PRECONDITION,
        "requestable_now": False,
        "outcome_known": False,
        "expected_outcome": RUN_B_OUTCOME,
        "expected_reason_code": NOT_KNOWN_CODE,
        "unknown_reason": RUN_B_UNKNOWN_REASON.format(n=reached),
        **shared,
    }
    return [{key: run[key] for key in RUN_KEYS} for run in (run_a, run_b)]


def _supplied_controls(design: dict) -> list[dict]:
    found: list[dict] = []
    for row in design["rows"]:
        for slot in row["slots"]:
            if slot["source"] == SUPPLIED_SOURCE_CODE:
                found.append(
                    {
                        "control_id": row["control_id"],
                        "row_class": row["evidence_class"],
                        "source_code": slot["source"],
                        "shape_basis": slot["shape_basis"],
                    }
                )
    return found


def _class_counts(design: dict) -> list[dict]:
    names = endpoints.class_names(design)
    return [
        {
            "class_name": name,
            "control_count": sum(1 for row in design["rows"] if row["evidence_class"] == name),
        }
        for name in names
    ]


def build_run_request(*, repository_root: Path, sources: dict | None = None) -> dict:
    """The request record, in the field order of the plan; raises when sources disagree."""
    sources = load_sources(repository_root) if sources is None else sources
    pinned_on = _target_checks(sources)
    _input_checks(repository_root, sources)
    target = sources["consumption"]["target"]
    design, comparison = sources["design"], sources["comparison"]
    list_a = sources["list_a"]
    return {
        "record_kind": REQUEST_KIND,
        "schema_version": "1.0.0",
        "request_id": REQUEST_ID,
        "authorization_status": AUTHORIZATION_STATUS,
        "statements": {
            "no_run": NO_RUN_STATEMENT,
            "gate_scope": GATE_SCOPE_STATEMENT,
            "no_ems_value": NO_EMS_VALUE_STATEMENT,
            "no_live_entry": NO_LIVE_ENTRY_STATEMENT,
            "two_counts": TWO_COUNTS_STATEMENT,
        },
        "candidate_runs": _candidate_runs(sources),
        "pre_registered_counts": {
            "phase_34": _count_block(
                sources["counts_phase_34"], PHASE_34_COUNTS_PATH, repository_root
            ),
            "post_criteria": _count_block(
                sources["counts_post_criteria"], POST_CRITERIA_COUNTS_PATH, repository_root
            ),
            "observed": {
                **_bound(repository_root, COMPARISON_PATH),
                "control_total": comparison["control_total"],
                "count_pairs": copy.deepcopy(comparison["count_pairs"]),
                "differ_marks": copy.deepcopy(comparison["differ_marks"]),
            },
            "goldens": [
                _bound(repository_root, PACKAGE_PATH),
                _bound(repository_root, TEST_ONLY_PATH),
            ],
        },
        "target_proposal": {
            "label": PROPOSAL_LABEL,
            "repository": target["repository_url"],
            "commit": target["commit_sha"],
            "target_id": target["target_id"],
            "repository_owner": target["repository_owner"],
            "repository_name": target["repository_name"],
            "pinned_on": pinned_on,
            "staleness_statement": STALENESS_STATEMENT.format(pinned_on=pinned_on),
            "lookup_statement": LOOKUP_STATEMENT,
            "list_a_statement": list_a["pinned_statement"],
            "read_from": {
                "consumption_record": _bound(repository_root, sources["consumption_path"]),
                "acceptance_packet": _bound(repository_root, ACCEPTANCE_PACKET_PATH),
                "scope_amendment": {"path": CLAUDE_PATH, "section": CLAUDE_SECTION},
            },
        },
        "owner_approval": {
            "status": OWNER_STATUS,
            "prior_approval_statement": PRIOR_APPROVAL_STATEMENT,
            "asked_at_statement": ASKED_AT_STATEMENT,
            "slot": OWNER_SLOT,
        },
        "profile_and_classes": {
            "profile_label": target["profile"],
            "classes_label": target["evidence_source_classes"],
            "profile": copy.deepcopy(design["profile"]),
            "control_ids": [row["control_id"] for row in design["rows"]],
            "class_names": endpoints.class_names(design),
            "class_counts": _class_counts(design),
            "supplied_artifact_controls": _supplied_controls(design),
            "supplied_statement": SUPPLIED_STATEMENT,
            "supplied_limitation": _limitation(sources, SUPPLIED_LIMITATION_CODE),
        },
        "endpoints": {
            "list_a": copy.deepcopy(list_a),
            "grouping_label": endpoints.GROUPING_LABEL,
            "source_entries": endpoints.source_entries(design, methods=list_a["methods"]),
        },
        "hand_offs": {
            "limitations": copy.deepcopy(comparison["limitations"]),
            "slot_naming_statement": SLOT_NAMING_STATEMENT,
        },
        "w1_request": {
            **_bound(repository_root, W1_REQUEST_PATH),
            "transmission_status": sources["w1"]["transmission_status"],
            "sending_statement": SENDING_STATEMENT,
            "precondition_statement": PRECONDITION_STATEMENT,
        },
        "design_record": _bound(repository_root, DESIGN_RECORD_PATH),
    }


def _cell(value: object) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _ref(label: str, bound: dict) -> str:
    return f"{label}: {bound['path']} sha256 {bound['sha256']}"


def _table(header: list[str], rows: list[list[object]]) -> list[str]:
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join(" --- " for _ in header) + "|"]
    lines.extend("| " + " | ".join(_cell(cell) for cell in row) + " |" for row in rows)
    return lines


def _runs_section(runs: list[dict]) -> list[str]:
    rows = [[key, runs[0][key], runs[1][key]] for key in RUN_KEYS]
    return ["## Candidate runs", "", *_table(["Field", "Run A", "Run B"], rows), ""]


def _counts_section(counts: dict) -> list[str]:
    phase_34, post, observed = counts["phase_34"], counts["post_criteria"], counts["observed"]
    rows = [
        [name, block["path"], block["sha256"], block["live_reachable_count"],
         block["fixture_evaluable_count"]]
        for name, block in (("Phase 34", phase_34), ("Post-criteria", post))
    ]
    pairs = [
        [p["count_name"], p["expected_from"], p["expected_count"], p["observed_count"], p["mark"]]
        for p in observed["count_pairs"]
    ]
    lines = ["## Pre-registered and observed counts", ""]
    lines += _table(["Pre-registration", "Path", "sha256", "live_reachable", "fixture_evaluable"],
                    rows)
    lines.append("")
    for name, block in (("Phase 34", phase_34), ("Post-criteria", post)):
        found = block["live_reachable_reason_counts"]
        reasons = "; ".join(f"{x['reason']} {x['count']}" for x in found)
        lines.append(f"live_reachable reasons, {name}: {reasons}")
    lines += ["", f"Observed record: {observed['path']}", f"Observed sha256: {observed['sha256']}",
              f"Observed control total: {observed['control_total']}", ""]
    lines += _table(["Count", "Expected from", "Expected", "Observed", "Mark"], pairs)
    marks = observed["differ_marks"]
    lines += ["", f"DIFFER marks against Phase 34: {marks['against_phase_34']}",
              f"DIFFER marks against post-criteria: {marks['against_post_criteria']}", ""]
    for golden in counts["goldens"]:
        lines.append(f"Golden: {golden['path']} sha256 {golden['sha256']}")
    return [*lines, ""]


def _target_section(proposal: dict) -> list[str]:
    read = proposal["read_from"]
    return [
        "## Target proposal",
        "",
        f"Label: {proposal['label']}",
        f"Repository: {proposal['repository']}",
        f"Commit: {proposal['commit']}",
        f"Target id: {proposal['target_id']}",
        f"Repository owner: {proposal['repository_owner']}",
        f"Repository name: {proposal['repository_name']}",
        f"Pinned on: {proposal['pinned_on']}",
        "",
        proposal["staleness_statement"],
        "",
        proposal["lookup_statement"],
        "",
        proposal["list_a_statement"],
        "",
        _ref("Read from", read["consumption_record"]),
        _ref("Read from", read["acceptance_packet"]),
        "Read from: {path}, section {section}".format(**read["scope_amendment"]),
        "",
    ]


def _profile_section(block: dict) -> list[str]:
    classes = [[c["class_name"], c["control_count"]] for c in block["class_counts"]]
    supplied = [
        [c["control_id"], c["row_class"], c["source_code"], c["shape_basis"]]
        for c in block["supplied_artifact_controls"]
    ]
    return [
        "## Profile and classes",
        "",
        f"Profile: {block['profile_label']}",
        f"Classes: {block['classes_label']}",
        f"Profile file: {block['profile']['path']} sha256 {block['profile']['sha256']}",
        f"Control ids ({len(block['control_ids'])}): " + ", ".join(block["control_ids"]),
        "",
        *_table(["Class", "Controls"], classes),
        "",
        block["supplied_statement"],
        "",
        *_table(["Control", "Row class", "Source code", "Shape basis"], supplied),
        "",
        "Limitation {code}: {statement}".format(**block["supplied_limitation"]),
        "",
    ]


def _endpoints_section(block: dict) -> list[str]:
    a = block["list_a"]
    templates = [f"- {name}: {text}" for name, text in zip(a["path_names"], a["path_templates"])]
    lines = [
        "## Endpoints -- List A (built)",
        "",
        f"Host: {a['host']}",
        f"Scheme: {a['scheme']}",
        f"Base url: {a['base_url']}",
        f"Methods: {', '.join(a['methods'])}",
        f"Repository: {a['repository_owner']}/{a['repository_name']}",
        _ref("Transport source", a["transport_source"]),
        "",
        *templates,
        "",
        a["pinned_statement"],
        "",
        "## Sources by group",
        "",
        block["grouping_label"],
        "",
    ]
    for group in endpoints.GROUP_ORDER:
        entries = [e for e in block["source_entries"] if e["group"] == group]
        rows = [
            [e["source_code"], e["status"], ", ".join(e["controls"]), e["slot_count"],
             " ".join(e["notes"])]
            for e in entries
        ]
        lines += [f"### {group}", "",
                  *_table(["Source code", "Status", "Controls", "Slots", "Notes"], rows), ""]
    return lines


def render_request_markdown(request: dict) -> str:
    """The one renderer. Lines are joined by LF and the text ends with one LF."""
    statements, owner = request["statements"], request["owner_approval"]
    hand_offs = request["hand_offs"]
    w1 = request["w1_request"]
    lines = [
        f"# Run-authorization request {request['request_id']}",
        "",
        MARKER_LINE,
        "",
        *[f"{statements[key]}\n" for key in
          ("no_run", "gate_scope", "no_ems_value", "no_live_entry", "two_counts")],
        *_runs_section(request["candidate_runs"]),
        *_counts_section(request["pre_registered_counts"]),
        *_target_section(request["target_proposal"]),
        "## Owner approval",
        "",
        f"Status: {owner['status']}",
        f"Slot: {owner['slot']}",
        "",
        owner["prior_approval_statement"],
        "",
        owner["asked_at_statement"],
        "",
        *_profile_section(request["profile_and_classes"]),
        *_endpoints_section(request["endpoints"]),
        "## Hand-offs from Phase 37",
        "",
        *[f"- {x['code']}: {x['statement']}" for x in hand_offs["limitations"]],
        "",
        hand_offs["slot_naming_statement"],
        "",
        "## W1 request",
        "",
        f"Path: {w1['path']}",
        f"sha256: {w1['sha256']}",
        f"Transmission status: {w1['transmission_status']}",
        "",
        w1["sending_statement"],
        "",
        w1["precondition_statement"],
        "",
        _ref("Design record", request["design_record"]),
    ]
    return "\n".join(lines) + "\n"


def markdown_problems(view_text: str, request: dict) -> list[str]:
    """The first differing line, split on LF only, or `[]` when the view equals the renderer."""
    expected = render_request_markdown(request).split("\n")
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


def _exact(value: object, key: str = "") -> dict:
    """A schema node admitting exactly `value`; a digest is a pinned pattern, a code an enum."""
    if isinstance(value, bool):
        return {"type": "boolean", "const": value}
    if isinstance(value, int):
        return {"type": "integer", "const": value}
    if isinstance(value, str):
        if key == "sha256":
            return _sha()
        if key in ENUM_KEYS:
            return {"type": "string", "enum": [value]}
        return _const(value)
    if isinstance(value, list):
        if not value:
            return {"type": "array", "maxItems": 0}
        return {
            "type": "array",
            "minItems": len(value),
            "maxItems": len(value),
            "prefixItems": [_exact(item, key) for item in value],
            "items": False,
        }
    if isinstance(value, dict):
        return _obj({name: _exact(item, name) for name, item in value.items()})
    raise TypeError(f"no schema form for {type(value).__name__}")


def build_request_schema(request: dict) -> dict:
    """The closed schema: every object closed, every string a const, an enum or a pinned pattern."""
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": SCHEMA_ID,
        **_exact(request),
    }


def authorizing_text_problems(text: str) -> list[str]:
    """One entry per authorizing term found in `text`, compared without regard to case."""
    folded = text.lower()
    return [f"term present: {term}" for term in AUTHORIZING_TERMS if term.lower() in folded]


def _collapsed(text: str) -> str:
    return " ".join(text.split())


def approval_text_problems(text: str, claude_text: str) -> list[str]:
    """A problem when the v4.1 approval sentence occurs in `text`, and when it cannot be captured
    exactly once from `claude_text` (fail closed)."""
    captured = APPROVAL_RE.findall(claude_text)
    if len(captured) != 1 or not _collapsed(captured[0]):
        return [f"approval sentence captured {len(captured)} times"]
    if _collapsed(captured[0]) in _collapsed(text):
        return ["words of the v4.1 owner approval are present"]
    return []


def write_request_files() -> None:
    """Rebuild the request, its schema and its view; LF only."""
    request = build_run_request(repository_root=REPO_ROOT)
    REQUEST_PATH.write_bytes(checks.canonical_text(request).encode("utf-8"))
    SCHEMA_PATH.write_bytes(checks.canonical_text(build_request_schema(request)).encode("utf-8"))
    VIEW_PATH.write_bytes(render_request_markdown(request).encode("utf-8"))
