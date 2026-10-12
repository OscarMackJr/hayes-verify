"""Phase 37 comparison builder (37-08, D37-13..D37-16, R37-P4): not a test file.

Derives the observed two-count matrix from the two committed sealed documents only, sets it beside
both pre-registered expectations, and writes the comparison record, its closed schema and its
rendered view. The matrix is an observation read from each control's own result; nothing here
re-derives a figure from the design rows. A difference from the post-criteria record halts the
writer before any file is written (D37-14).

Writer (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe <scratch script calling write_outputs>
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Final

import demo3_fixture_run_corpus as corpus
import demo3_fixture_run_driver as driver
import demo3_fixture_run_schema_builder as schema_builder
import demo3_post_criteria_builder as pcb
import demo3_schema_checks as checks
from jsonschema import Draft202012Validator

import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.demo3_fixture_run as entry
from hayes_verify import demo3_support_derivation

REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_COMPARISON.json"
SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_COMPARISON.schema.json"
VIEW_RELATIVE_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_COMPARISON.md"
RECORD_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "FIXTURE_RUN_COMPARISON.json"
SCHEMA_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "FIXTURE_RUN_COMPARISON.schema.json"
VIEW_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "FIXTURE_RUN_COMPARISON.md"
SCHEMA_ID: Final[str] = "https://hayes-verify.example/demo3/fixture_run_comparison.schema.json"
RECORD_KIND: Final[str] = "DEMO3_FIXTURE_RUN_COMPARISON"
COMPARISON_STATEMENT: Final[str] = (
    "This record is a measurement on committed fixtures, set beside two pre-registered "
    "expectations. It carries no aggregate score and no compliance claim."
)
MISMATCH_STATEMENT: Final[str] = (
    "Reported beside the comparison. It does not enter either count."
)
AGREE: Final[str] = "AGREE"
DIFFER: Final[str] = "DIFFER"
MARKS: Final[tuple[str, ...]] = (AGREE, DIFFER)
EVALUATED: Final[tuple[str, ...]] = (
    evaluators.PASS,
    evaluators.FAIL,
    evaluators.HUMAN_REVIEW_REQUIRED,
)
FIXTURE_EVALUABLE: Final[str] = "fixture_evaluable"
LIVE_REACHABLE: Final[str] = "live_reachable"
STATES: Final[tuple[str, ...]] = (FIXTURE_EVALUABLE, LIVE_REACHABLE)
PHASE_34: Final[str] = "phase_34_counts"
POST_CRITERIA: Final[str] = "post_criteria_counts"
PHASE_34_RELATIVE_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS.json"
POST_CRITERIA_RELATIVE_PATH: Final[str] = "docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json"
PACKAGE_RELATIVE_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_PACKAGE.json"
TEST_ONLY_RELATIVE_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json"
PHASE_34_SHA256: Final[str] = "ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e"
POST_CRITERIA_SHA256: Final[str] = (
    "8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229"
)
PAIR_ORDER: Final[tuple[tuple[str, str], ...]] = (
    (FIXTURE_EVALUABLE, PHASE_34),
    (FIXTURE_EVALUABLE, POST_CRITERIA),
    (LIVE_REACHABLE, PHASE_34),
    (LIVE_REACHABLE, POST_CRITERIA),
)
LIMITATIONS: Final[tuple[tuple[str, str], ...]] = (
    (
        "REAL_REPLY_SHAPES_UNVERIFIED_079_013",
        (
            "The fixture figures say nothing about real reply shapes for control 079 "
            "(files.security) and control 013 (conditions on the rulesets list)."
        ),
    ),
    (
        "SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075",
        "The fixtures for controls 030, 052, 062 and 075 are synthetic placeholders.",
    ),
    (
        "FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM",
        "fixture_evaluable depends on the test-only applicability seam.",
    ),
    (
        "CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042",
        (
            "The clean fixture content for controls 013 and 042 was written to the "
            "developer-ruled criteria values (R37-P4)."
        ),
    ),
)
# Evaluator condition codes a result can carry, read by attribute from the enforced module.
_EVALUATOR_CODE_NAMES: Final[tuple[str, ...]] = (
    "EVALUATOR_NOT_INVOKED",
    "CRITERION_MATCHED",
    "FIELD_VALUE_MISMATCH",
    "PRESENCE_OBSERVED_HUMAN_REVIEW",
    "ARTIFACT_NOT_OBSERVED",
    "COMPARISON_NOT_COMPARABLE",
    "EVIDENCE_UNSUPPORTED",
    "EVIDENCE_TAMPERED",
    "EVIDENCE_MISSING",
    "EVIDENCE_CONFLICTING",
    "EVIDENCE_MALFORMED",
    "EVIDENCE_INSUFFICIENT",
    "EVIDENCE_BUNDLE_MALFORMED",
    "EVALUATOR_BINDING_ABSENT",
    "CRITERIA_MALFORMED",
    "CRITERION_NOT_ADMITTED",
    "CRITERION_NOT_DEVELOPER_RULED",
    "THRESHOLD_NOT_DEVELOPER_RULED",
    "PATTERN_NOT_DEVELOPER_RULED",
    "READING_NOT_DEVELOPER_RULED",
    "OWNER_ISSUED_RECORD_ONLY",
    "SHAPE_UNKNOWN",
    "EMS_ISSUED_RECORD_ONLY",
)
FAIL_CODE_NAMES: Final[tuple[str, ...]] = (
    "FIELD_VALUE_MISMATCH",
    "ARTIFACT_NOT_OBSERVED",
    "COMPARISON_NOT_COMPARABLE",
)
WORDING_PATTERN = re.compile(
    r"(?i)(\b(scor(e|es|ed|ing)|grade[sd]?|rating|percent(age)?|compliant|compliance"
    r"|non-?compliant|certif\w*|verdict)\b|[0-9]\s*%)"
)


class PostCriteriaDifferenceError(ValueError):
    """The observed matrix differs from the post-criteria pre-registration (D37-14, P14)."""


def _sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def reason_vocabulary() -> tuple[str, ...]:
    """Every reason or code value a cell of the record may carry, from enforced constants."""
    found: set[str] = set()
    for state in STATES:
        found |= set(pcb.REASON_VOCABULARY[state])
    found |= {getattr(evaluators, name) for name in _EVALUATOR_CODE_NAMES}
    return tuple(sorted(found))


def fail_code_vocabulary() -> tuple[str, ...]:
    return tuple(sorted(getattr(evaluators, name) for name in FAIL_CODE_NAMES))


# ---------------------------------------------------------------------------------------------
# The matrix rule: one function for every cell (D37-13)
# ---------------------------------------------------------------------------------------------


def observed_reason(evaluator_output: dict, regime: str) -> dict:
    """The observed `{value, reason}` of one control's own result under one regime."""
    result = evaluator_output["control_result"]
    codes = list(result["rationale"]["condition_codes"])
    first = codes[0] if codes else ""
    if regime == evaluators.TEST_ONLY_SEAM:
        if result["outcome"] in EVALUATED:
            return {"value": True, "reason": demo3_support_derivation.FIXTURE_EVALUABLE_REASON}
        return {"value": False, "reason": first}
    if regime == evaluators.EMS_AUTHORITY:
        invoked = evaluators.EVALUATOR_NOT_INVOKED not in codes
        stops = [c for c in codes if c in evaluators.APPLICABILITY_CODES]
        if (
            evaluator_output["applicability_source"] == evaluators.EMS_AUTHORITY
            and invoked
            and not stops
        ):
            return {"value": True, "reason": first}
        following = codes.index(evaluators.EVALUATOR_NOT_INVOKED) + 1 if not invoked else 0
        if following and following < len(codes):
            return {"value": False, "reason": codes[following]}
        return {"value": False, "reason": first}
    raise ValueError("unknown regime: " + str(regime))


def observed_matrix(package: dict, test_only_artifact: dict) -> list[dict]:
    """The 21 observed rows, a function of the two parsed documents and nothing else."""
    seam_by_id = {c["control_id"]: c["evaluator_output"] for c in test_only_artifact["controls"]}
    rows = []
    for control in package["controls"]:
        control_id = control["control_id"]
        rows.append(
            {
                "control_id": control_id,
                FIXTURE_EVALUABLE: observed_reason(
                    seam_by_id[control_id], evaluators.TEST_ONLY_SEAM
                ),
                LIVE_REACHABLE: observed_reason(
                    control["evaluator_output"], evaluators.EMS_AUTHORITY
                ),
            }
        )
    return rows


def mark_of(expected: object, observed: object) -> str:
    return AGREE if expected == observed else DIFFER


def compare_rows(observed_rows: list[dict], expected_record: dict) -> list[dict]:
    expected_by_id = {c["control_id"]: c for c in expected_record["controls"]}
    compared = []
    for row in observed_rows:
        expected = expected_by_id[row["control_id"]]
        cells = {}
        for state in STATES:
            want = {"value": expected[state]["value"], "reason": expected[state]["reason"]}
            cells[state] = {
                "expected_value": want["value"],
                "expected_reason": want["reason"],
                "mark": mark_of(want, row[state]),
            }
        compared.append(cells)
    return compared


def count_pairs(observed_rows: list[dict], phase_34: dict, post_criteria: dict) -> list[dict]:
    expected_records = {PHASE_34: phase_34, POST_CRITERIA: post_criteria}
    pairs = []
    for state, source in PAIR_ORDER:
        expected_count = expected_records[source][state + "_count"]
        observed_count = sum(1 for row in observed_rows if row[state]["value"])
        pairs.append(
            {
                "count_name": state,
                "expected_from": source,
                "expected_count": expected_count,
                "observed_count": observed_count,
                "mark": mark_of(expected_count, observed_count),
            }
        )
    return pairs


def mismatch_run(fixture_directory: Path | None = None) -> dict:
    """Run the entry in memory on the mismatch fixture under the stand-in; write nothing."""
    directory = corpus.MISMATCH_DIRECTORY if fixture_directory is None else fixture_directory
    document = entry.build_document(
        fixture_directory=Path(directory),
        applicability_records=driver.seam_records(),
        repository_root=driver.REPOSITORY_ROOT,
    )
    failing = []
    for control in document["controls"]:
        result = control["evaluator_output"]["control_result"]
        if result["outcome"] == evaluators.FAIL:
            failing.append(
                {
                    "control_id": control["control_id"],
                    "condition_code": result["rationale"]["condition_codes"][0],
                }
            )
    return {
        "statement": MISMATCH_STATEMENT,
        "fixture_corpus_sha256": document["bindings"]["fixture_corpus_sha256"],
        "document_sha256": _sha256(checks.canonical_text(document).encode("utf-8")),
        "failing_controls": failing,
    }


def load_sources() -> dict:
    """The four input files as `(raw bytes, parsed document)`, read from this tree."""
    paths = {
        "package": PACKAGE_RELATIVE_PATH,
        "test_only_artifact": TEST_ONLY_RELATIVE_PATH,
        PHASE_34: PHASE_34_RELATIVE_PATH,
        POST_CRITERIA: POST_CRITERIA_RELATIVE_PATH,
    }
    sources = {}
    for name, relative in paths.items():
        raw = (REPO_ROOT / relative).read_bytes()
        sources[name] = (raw, json.loads(raw.decode("utf-8")))
    return sources


def _differ_count(pairs: list[dict], compared: list[dict], source: str) -> int:
    total = sum(1 for pair in pairs if pair["expected_from"] == source and pair["mark"] == DIFFER)
    for cells in compared:
        total += sum(1 for state in STATES if cells[state]["mark"] == DIFFER)
    return total


def build_comparison(sources: dict | None = None) -> dict:
    """The comparison record, a function of the four parsed inputs and the mismatch run."""
    sources = load_sources() if sources is None else sources
    rows = observed_matrix(sources["package"][1], sources["test_only_artifact"][1])
    against_34 = compare_rows(rows, sources[PHASE_34][1])
    against_post = compare_rows(rows, sources[POST_CRITERIA][1])
    pairs = count_pairs(rows, sources[PHASE_34][1], sources[POST_CRITERIA][1])
    controls = [
        {
            "control_id": row["control_id"],
            "observed": {state: row[state] for state in STATES},
            "against_phase_34": against_34[index],
            "against_post_criteria": against_post[index],
        }
        for index, row in enumerate(rows)
    ]
    relative = {
        "package": PACKAGE_RELATIVE_PATH,
        "test_only_artifact": TEST_ONLY_RELATIVE_PATH,
        PHASE_34: PHASE_34_RELATIVE_PATH,
        POST_CRITERIA: POST_CRITERIA_RELATIVE_PATH,
    }
    return {
        "record_kind": RECORD_KIND,
        "schema_version": "1",
        "statement": COMPARISON_STATEMENT,
        "commands": {
            "package": driver.PACKAGE_COMMAND,
            "test_only_artifact": driver.TEST_ONLY_COMMAND,
        },
        "inputs": {
            name: {"path": relative[name], "sha256": _sha256(sources[name][0])}
            for name in relative
        },
        "control_total": 21,
        "count_pairs": pairs,
        "controls": controls,
        "differ_marks": {
            "against_phase_34": _differ_count(pairs, against_34, PHASE_34),
            "against_post_criteria": _differ_count(pairs, against_post, POST_CRITERIA),
        },
        "mismatch_run": mismatch_run(),
        "limitations": [{"code": code, "statement": text} for code, text in LIMITATIONS],
    }


# ---------------------------------------------------------------------------------------------
# Closed schema
# ---------------------------------------------------------------------------------------------


def _object(properties: dict) -> dict:
    return {
        "additionalProperties": False,
        "properties": properties,
        "required": sorted(properties),
        "type": "object",
    }


def _const(value: object) -> dict:
    kind = "string" if isinstance(value, str) else "integer"
    return {"const": value, "type": kind}


def _state_cell(state: str) -> dict:
    cell = _object(
        {
            "reason": {"enum": list(reason_vocabulary()), "type": "string"},
            "value": {"type": "boolean"},
        }
    )
    if state == FIXTURE_EVALUABLE:
        true_reason = demo3_support_derivation.FIXTURE_EVALUABLE_REASON
        cell["if"] = {"properties": {"value": {"const": True}}, "required": ["value"]}
        cell["then"] = {"properties": {"reason": {"const": true_reason}}}
        cell["else"] = {"properties": {"reason": {"not": {"const": true_reason}}}}
    return cell


def _expected_cell() -> dict:
    return _object(
        {
            "expected_reason": {"enum": list(reason_vocabulary()), "type": "string"},
            "expected_value": {"type": "boolean"},
            "mark": {"enum": list(MARKS), "type": "string"},
        }
    )


def build_comparison_schema(record: dict) -> dict:
    del record
    digest = {"pattern": r"^[0-9a-f]{64}$", "type": "string"}
    control_ids = list(driver.CONTROL_IDS)
    codes = [code for code, _ in LIMITATIONS]
    statements = [text for _, text in LIMITATIONS]
    count = {"maximum": 21, "minimum": 0, "type": "integer"}

    def _input(path: str, pinned: str | None) -> dict:
        return _object(
            {
                "path": _const(path),
                "sha256": _const(pinned) if pinned is not None else digest,
            }
        )

    properties = {
        "commands": _object(
            {
                "package": _const(driver.PACKAGE_COMMAND),
                "test_only_artifact": _const(driver.TEST_ONLY_COMMAND),
            }
        ),
        "control_total": _const(21),
        "controls": {
            "allOf": [
                {
                    "prefixItems": [
                        {"properties": {"control_id": {"const": cid}}} for cid in control_ids
                    ]
                }
            ],
            "items": _object(
                {
                    "against_phase_34": _object(
                        {state: _expected_cell() for state in STATES}
                    ),
                    "against_post_criteria": _object(
                        {state: _expected_cell() for state in STATES}
                    ),
                    "control_id": {"enum": control_ids, "type": "string"},
                    "observed": _object({state: _state_cell(state) for state in STATES}),
                }
            ),
            "maxItems": 21,
            "minItems": 21,
            "type": "array",
        },
        "count_pairs": {
            "allOf": [
                {
                    "prefixItems": [
                        {
                            "properties": {
                                "count_name": {"const": state},
                                "expected_from": {"const": source},
                            }
                        }
                        for state, source in PAIR_ORDER
                    ]
                }
            ],
            "items": _object(
                {
                    "count_name": {"enum": list(STATES), "type": "string"},
                    "expected_count": count,
                    "expected_from": {"enum": [PHASE_34, POST_CRITERIA], "type": "string"},
                    "mark": {"enum": list(MARKS), "type": "string"},
                    "observed_count": count,
                }
            ),
            "maxItems": 4,
            "minItems": 4,
            "type": "array",
        },
        "differ_marks": _object(
            {
                "against_phase_34": {"maximum": 88, "minimum": 0, "type": "integer"},
                "against_post_criteria": {"maximum": 88, "minimum": 0, "type": "integer"},
            }
        ),
        "inputs": _object(
            {
                "package": _input(PACKAGE_RELATIVE_PATH, None),
                POST_CRITERIA: _input(POST_CRITERIA_RELATIVE_PATH, POST_CRITERIA_SHA256),
                PHASE_34: _input(PHASE_34_RELATIVE_PATH, PHASE_34_SHA256),
                "test_only_artifact": _input(TEST_ONLY_RELATIVE_PATH, None),
            }
        ),
        "limitations": {
            "allOf": [
                {
                    "prefixItems": [
                        {"properties": {"code": {"const": c}, "statement": {"const": s}}}
                        for c, s in LIMITATIONS
                    ]
                }
            ],
            "items": _object(
                {
                    "code": {"enum": codes, "type": "string"},
                    "statement": {"enum": statements, "type": "string"},
                }
            ),
            "maxItems": 4,
            "minItems": 4,
            "type": "array",
        },
        "mismatch_run": _object(
            {
                "document_sha256": digest,
                "failing_controls": {
                    "items": _object(
                        {
                            "condition_code": {
                                "enum": list(fail_code_vocabulary()),
                                "type": "string",
                            },
                            "control_id": {"enum": control_ids, "type": "string"},
                        }
                    ),
                    "maxItems": 21,
                    "type": "array",
                },
                "fixture_corpus_sha256": digest,
                "statement": _const(MISMATCH_STATEMENT),
            }
        ),
        "record_kind": _const(RECORD_KIND),
        "schema_version": _const("1"),
        "statement": _const(COMPARISON_STATEMENT),
    }
    schema = _object(properties)
    schema["$id"] = SCHEMA_ID
    schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
    return schema


# ---------------------------------------------------------------------------------------------
# Rendered view
# ---------------------------------------------------------------------------------------------


def _table(header: tuple[str, ...], rows: list[list[str]]) -> list[str]:
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return lines


def _flag(value: bool) -> str:
    return "true" if value else "false"


def _cell_text(value: bool, reason: str) -> str:
    return _flag(value) + " " + reason


def render_comparison_markdown(record: dict) -> str:
    """The `.md` view: the only renderer, a function of `record` alone."""
    lines = ["# DEMO-3 Fixture Run Comparison", "", record["statement"], ""]
    lines.extend(["## Commands", ""])
    lines.append("- package: `" + record["commands"]["package"] + "`")
    lines.append("- test-only artifact: `" + record["commands"]["test_only_artifact"] + "`")
    lines.extend(["", "## Bound inputs", ""])
    for name in ("package", "test_only_artifact", PHASE_34, POST_CRITERIA):
        entry_ = record["inputs"][name]
        lines.append("- " + name + ": " + entry_["path"] + " " + entry_["sha256"])
    lines.extend(["", "## Observed counts", ""])
    total = str(record["control_total"])
    for state in STATES:
        observed = sum(1 for c in record["controls"] if c["observed"][state]["value"])
        lines.append("- " + state + ": " + str(observed) + " of " + total)
    lines.extend(["", "## Count pairs", ""])
    lines.extend(
        _table(
            ("count", "expected from", "expected", "observed", "mark"),
            [
                [
                    p["count_name"],
                    p["expected_from"],
                    str(p["expected_count"]),
                    str(p["observed_count"]),
                    p["mark"],
                ]
                for p in record["count_pairs"]
            ],
        )
    )
    lines.extend(["", "## Differences", ""])
    lines.append(
        "- " + DIFFER + " marks against the Phase 34 record: "
        + str(record["differ_marks"]["against_phase_34"])
    )
    lines.append(
        "- " + DIFFER + " marks against the post-criteria record: "
        + str(record["differ_marks"]["against_post_criteria"])
    )
    for title, key in (
        ("Per control against the Phase 34 record", "against_phase_34"),
        ("Per control against the post-criteria record", "against_post_criteria"),
    ):
        lines.extend(["", "## " + title, ""])
        rows = []
        for control in record["controls"]:
            row = [control["control_id"]]
            for state in STATES:
                cell = control[key][state]
                observed = control["observed"][state]
                row.extend(
                    [
                        _cell_text(observed["value"], observed["reason"]),
                        _cell_text(cell["expected_value"], cell["expected_reason"]),
                        cell["mark"],
                    ]
                )
            rows.append(row)
        lines.extend(
            _table(
                (
                    "control",
                    "fixture_evaluable observed",
                    "expected",
                    "mark",
                    "live_reachable observed",
                    "expected",
                    "mark",
                ),
                rows,
            )
        )
    mismatch = record["mismatch_run"]
    lines.extend(["", "## Mismatch run", "", mismatch["statement"], ""])
    lines.append("- fixture corpus: " + mismatch["fixture_corpus_sha256"])
    lines.append("- document: " + mismatch["document_sha256"])
    lines.append("")
    lines.extend(
        _table(
            ("control", "condition code"),
            [[f["control_id"], f["condition_code"]] for f in mismatch["failing_controls"]],
        )
    )
    lines.extend(["", "## Limitations", ""])
    lines.extend(
        _table(("code", "statement"), [[x["code"], x["statement"]] for x in record["limitations"]])
    )
    return "\n".join(lines) + "\n"


def markdown_problems(view_text: str, record: dict) -> list[str]:
    """`[]` when `view_text` is exactly the renderer's output; else the first differing line."""
    expected = render_comparison_markdown(record)
    if view_text == expected:
        return []
    want_lines, got_lines = expected.split("\n"), view_text.split("\n")
    for index in range(max(len(want_lines), len(got_lines))):
        want = want_lines[index] if index < len(want_lines) else None
        got = got_lines[index] if index < len(got_lines) else None
        if want != got:
            return ["line " + str(index + 1) + ": expected " + repr(want) + ", got " + repr(got)]
    return []


# ---------------------------------------------------------------------------------------------
# Wording sweep
# ---------------------------------------------------------------------------------------------


def _strings_of(node: object) -> list[str]:
    found: list[str] = []
    if isinstance(node, dict):
        for key, value in node.items():
            found.append(str(key))
            found.extend(_strings_of(value))
    elif isinstance(node, list):
        for value in node:
            found.extend(_strings_of(value))
    elif isinstance(node, str):
        found.append(node)
    return found


def _without_disclaimers(text: str) -> str:
    for sentence in (COMPARISON_STATEMENT, schema_builder.FIXTURE_STATEMENT):
        text = text.replace(sentence, "")
    return text


def wording_problems(document_or_text: object) -> list[str]:
    """Every key, string value or text line that reads as a score, grade, percentage or claim of
    compliance, after the two pinned disclaimer sentences are removed by exact match."""
    if isinstance(document_or_text, str):
        pieces = document_or_text.split("\n")
    else:
        pieces = _strings_of(document_or_text)
    problems = []
    for piece in pieces:
        found = WORDING_PATTERN.search(_without_disclaimers(piece).replace("_", " "))
        if found:
            problems.append("wording " + repr(found.group(0)) + " in " + repr(piece[:80]))
    return problems


# ---------------------------------------------------------------------------------------------
# Writer
# ---------------------------------------------------------------------------------------------


def post_criteria_difference(record: dict) -> bool:
    """True when the record holds any difference from the post-criteria pre-registration."""
    return record["differ_marks"]["against_post_criteria"] != 0


def write_outputs(directory: Path | None = None, sources: dict | None = None) -> None:
    """Write the record, its schema and its view as LF-only UTF-8 bytes, only when the record
    has no difference from the post-criteria pre-registration and validates (D37-14)."""
    record = build_comparison(sources)
    if post_criteria_difference(record):
        raise PostCriteriaDifferenceError("the matrix differs from the post-criteria record")
    schema = build_comparison_schema(record)
    if not Draft202012Validator(schema).is_valid(record):
        raise ValueError("the record does not validate against its schema")
    base = REPO_ROOT / "docs" / "demo3" if directory is None else Path(directory)
    (base / "FIXTURE_RUN_COMPARISON.json").write_bytes(
        checks.canonical_text(record).encode("utf-8")
    )
    (base / "FIXTURE_RUN_COMPARISON.schema.json").write_bytes(
        checks.canonical_text(schema).encode("utf-8")
    )
    (base / "FIXTURE_RUN_COMPARISON.md").write_bytes(
        render_comparison_markdown(record).encode("utf-8")
    )
