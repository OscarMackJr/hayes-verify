"""The DEMO-5 read model: one run's records in, the canonical results out (Phase 76).

D5READ-01: `build_results` is a pure function of the run records it is given as bytes (the
package, the run manifest, the terminal record, the events, the bound fixture manifest, and
optionally the retained set and a consumption record). Its rows follow `manifest.control_ids`,
never the package's control order.

D5READ-02: every source value is carried verbatim, never re-typed and never defaulted. Each carried
token is resolved through `demo5_semantics.lookup` with no default (D5SEM-03), so a token the
ruling never categorised stops the read model with code SEMANTICS_UNKNOWN_TOKEN.

D76-04: a control citing no evidence record is refused (ORIGIN_NO_EVIDENCE_CITED, raised by
`demo5_labels.evidence_origins` and never caught here); no row gets a default origin.

D76-08: the output is validated against `docs/demo5/RESULTS.schema.json` before it is returned,
and a failure is refused with code READ_OUTPUT_INVALID, so the read model fails closed.

D76-09: the run label is `demo5_labels.run_label` over the manifest, its digest and the optional
consumption record; `fixture_statement` and `known_limitations` are carried as record text and
never decide it. The label words are spelled only in `demo5_labels` (D76-14).

D76-17: each control's evidence origin is `demo5_labels.evidence_origins`; when the retained set
is supplied it is checked there, and its refusals propagate unchanged.

Agent picks (not rulings), as 76-06-PLAN.md section objective states:
* Inputs as bytes, so the manifest digest is computed here and the terminal's digests are checked.
  The bound fixture manifest is an input because `evidence_origins` needs it.
* Category key: a control's category is the table row for ("control_result.outcome", outcome, q),
  where q is `authority_gap_reason` for AUTHORITY_GAP, None for NOT_APPLICABLE, and otherwise the
  first condition code. A NOT_EVALUATED control's category is its accounting row. The
  `authority_gap_reason` of an AUTHORITY_GAP control is resolved as that category qualifier; on
  any other outcome it is resolved through its own field rows.
* Condition codes (G76-02, selected "Every code exact; R043 only for unruled trailing
  (Recommended)"): every condition code resolves to its own ruled ("control_result.outcome",
  outcome, code) row. The first code of an AUTHORITY_GAP or NOT_APPLICABLE control is looked up so
  too. A trailing code with a row for this outcome resolves to it; a trailing code ruled only for
  other outcomes is refused SEMANTICS_UNKNOWN_TOKEN with the key that has no row; only a trailing
  code with no "control_result.outcome" row at all resolves through the open trailing
  applicability row (R043), which still refuses a code its pattern rejects. Agent picks (not
  rulings): "ruled for a different outcome" counts only "control_result.outcome" rows whose
  qualifier is the code; the refusal is `demo5_semantics.UnknownToken`, its reason naming the
  outcomes the code is ruled for.
* Displays carried, not filled: a table display holding a placeholder such as `<reason_code>` is
  carried as ruled; filling it is the renderer's job (Phase 77).
* Binding refusals: READ_RECORDS_NOT_BOUND (run ids across the manifest, the terminal, the events
  and the package when it carries one; the terminal's digests against the bytes given; a package
  present exactly when SEALED; the last event's state equal to the terminal state),
  READ_CONTROL_SET_DIFFERS, READ_ACCOUNTING_DISAGREES and READ_PLACEHOLDERS_DISAGREE. The event
  hash chain is not re-verified here; the store's seal checker remains its checker.
* Fixture binding and placeholders in every terminal state (G76-03, selected "Fix both in the gap
  plan (Recommended)", its WR-03 part). For every state, a fixture manifest whose corpus digest
  is not the manifest's `fixture_corpus_sha256` is refused READ_RECORDS_NOT_BOUND, right after
  the record binding (agent pick (not a ruling): that code, through
  `demo5_labels.fixture_manifest_bound`, which `evidence_origins` also uses). The placeholders
  are cross-checked against the terminal's synthetic controls label in every state, as ruled at
  the 76-09 Task 1 checkpoint (record 76-CHECKPOINT-G03-PLACEHOLDERS.md, option id option-b),
  selected verbatim "option-b (Recommended)": "Refuse an undisclosed placeholder in every state;
  carry over-disclosure when nothing was evaluated". A SEALED run is refused
  READ_PLACEHOLDERS_DISAGREE on any difference, both directions; a BLOCKED or FAILED run is
  refused so only when a placeholder is one the label does not name, and a label naming a
  control that is not a placeholder is carried. A BLOCKED run stopped on row R018 or R019 binds
  the real corpus digest the run service read when it accepted the run (the 64-zero digest of
  `run_service_entry._resume_drift` belongs to the fresh manifest a resume compares and is never
  stored); by the time it stops, its corpus is unreadable or another corpus, so it is refused
  READ_RECORDS_NOT_BOUND for any parseable fixture manifest other than the original corpus
  bytes, and bytes that do not parse are now refused READ_RECORDS_UNREADABLE (Phase 81,
  IN-02/GI-01, D81-01). A retained set given for a non-SEALED run is refused
  READ_RECORDS_NOT_BOUND (Phase 81, IN-04, D81-02).
* A null control result (G76-03, selected "Fix both in the gap plan (Recommended)", its WR-01
  part): the accounting comparison reads a null result's outcome as None, so a control the run
  service writes with no result and no cited record reaches ORIGIN_NO_EVIDENCE_CITED (D76-04);
  one that still cites records is refused READ_CONTROL_RESULT_ABSENT. Neither is an uncoded
  TypeError. Row R048 (input_problem EVIDENCE_BUNDLE_MALFORMED) stays unreachable through this
  read model, as such a control is refused before its row is built. Rows R018 and R019 (BLOCKED
  on the fixture manifest or the corpus) are likewise unreachable through this read model unless
  the caller kept the original corpus bytes; recorded under GR76-02, selected "Accept; correct the
  record (Recommended)" (76-REVIEW-GAPS-RULINGS.md); pinned by
  `tests/test_demo5_read_model.py::test_a_run_blocked_on_its_fixture_corpus_is_refused_not_bound`.

Phase 81, IN-02/GI-01 and GI-02 (D81-01): one new code, READ_RECORDS_UNREADABLE, with a fixed
detail that holds no value. The order: each run record is parsed (bytes that are not JSON are
refused); the parsed records' shapes are checked before any binding check (the minimal set the
plants and the existing uses need, an agent pick); a control result that is not an object with
the fields this module reads is refused where it is first read; and each control's condition
codes are checked before its category qualifier and before any condition-code lookup: a code
that is null, not text, not a full match of the condition-code pattern, or repeated is refused.

It reads its arguments, the results schema by `read_bytes`, and the semantics table through
`demo5_semantics`. It reads no clock, no environment and no network, and it writes nothing.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Sequence
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_semantics as semantics

RECORD_KIND: Final[str] = "DEMO5_RESULTS"
SCHEMA_VERSION: Final[int] = 1
SCHEMA_PATH: Final[Path] = (
    Path(__file__).resolve().parents[2] / "docs" / "demo5" / "RESULTS.schema.json"
)

# The semantics-table fields this module resolves.
FIELD_OUTCOME: Final[str] = "control_result.outcome"
FIELD_TRAILING_CODE: Final[str] = "rationale.condition_codes.trailing_applicability_code"
FIELD_INPUT_PROBLEM: Final[str] = "evaluator_output.input_problem"
FIELD_APPLICABILITY_SOURCE: Final[str] = "evaluator_output.applicability_source"
FIELD_AUTHORITY_GAP_REASON: Final[str] = "control_result.authority_gap_reason"
FIELD_ACCOUNTING_STATE: Final[str] = "control_accounting.accounting_state"
FIELD_TERMINAL_STATE: Final[str] = "terminal.terminal_state"
FIELD_REASON_CODE: Final[str] = "terminal.reason_code"
FIELD_STOPPED_AT: Final[str] = "terminal.stopped_at"
FIELD_CAUSE_CODE: Final[str] = "terminal.cause_code"
FIELD_EVIDENCE_ORIGIN: Final[str] = "evidence_origin"

SEALED: Final[str] = "SEALED"
EVALUATED: Final[str] = "EVALUATED"
AUTHORITY_GAP: Final[str] = "AUTHORITY_GAP"
NOT_APPLICABLE: Final[str] = "NOT_APPLICABLE"

READ_OUTPUT_INVALID: Final[str] = "READ_OUTPUT_INVALID"
READ_RECORDS_NOT_BOUND: Final[str] = "READ_RECORDS_NOT_BOUND"
READ_CONTROL_SET_DIFFERS: Final[str] = "READ_CONTROL_SET_DIFFERS"
READ_ACCOUNTING_DISAGREES: Final[str] = "READ_ACCOUNTING_DISAGREES"
READ_PLACEHOLDERS_DISAGREE: Final[str] = "READ_PLACEHOLDERS_DISAGREE"
READ_CONTROL_RESULT_ABSENT: Final[str] = "READ_CONTROL_RESULT_ABSENT"
READ_RECORDS_UNREADABLE: Final[str] = "READ_RECORDS_UNREADABLE"

# Equal to the run service's condition-code pattern, held here as text; a test pins the equality.
_CONDITION_CODE_PATTERN: Final[str] = "[A-Z][A-Z0-9_]{2,63}"
_MANIFEST_KEYS: Final[tuple[str, ...]] = (
    "run_id",
    "control_ids",
    "fixture_corpus_sha256",
    "retained_set_sha256",
    "target_repository",
    "commit_sha",
)
_RESULT_KEYS: Final[tuple[str, ...]] = ("outcome", "authority_gap_reason", "rationale")


class ReadModelRefused(ValueError):
    """A refused read. `code` names the rule; the message never carries a filesystem path."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code


def _category_ref(row: dict) -> dict:
    return {"row_id": row["row_id"], "category": row["category"], "display": row["display"]}


def _loads(data: bytes) -> object:
    """One run record parsed, or READ_RECORDS_UNREADABLE for bytes that are not JSON (IN-02).

    A record nested past the parser's recursion limit is refused the same way (CR81-WR-01).
    """
    try:
        return json.loads(data)
    except (ValueError, RecursionError):
        raise ReadModelRefused(READ_RECORDS_UNREADABLE, "a run record is not JSON") from None


def _is_list_of_dicts(value: object) -> bool:
    return isinstance(value, list) and all(isinstance(item, dict) for item in value)


def _records_shape_problem(
    package: object, manifest: object, terminal: object, events: object, fixture: object
) -> str | None:
    """The first shape problem of the parsed run records, as a fixed detail; None when none.

    The minimal set (GI-01, agent pick): what the ruled plants and the existing uses need.
    """
    if package is not None and (
        not isinstance(package, dict) or not _is_list_of_dicts(package.get("controls"))
    ):
        return "the package is not an object with a list of controls"
    if not isinstance(manifest, dict) or any(key not in manifest for key in _MANIFEST_KEYS):
        return "the run manifest is not an object with the keys the read model reads"
    if (
        not isinstance(terminal, dict)
        or not isinstance(terminal.get("synthetic_controls_label"), str)
        or not _is_list_of_dicts(terminal.get("control_accounting"))
    ):
        return "the terminal record is not an object with a text label and accounting rows"
    if "manifest_sha256" not in terminal:
        return "the terminal record lacks manifest_sha256"
    if "package_sha256" not in terminal:
        return "the terminal record lacks package_sha256"
    if "terminal_state" not in terminal:
        return "the terminal record lacks terminal_state"
    if "reason_code" not in terminal:
        return "the terminal record lacks reason_code"
    if "stopped_at" not in terminal:
        return "the terminal record lacks stopped_at"
    if "cause_code" not in terminal:
        return "the terminal record lacks cause_code"
    if "known_limitations" not in terminal:
        return "the terminal record lacks known_limitations"
    if any("control_id" not in row for row in terminal["control_accounting"]):
        return "an accounting row lacks control_id"
    if any("accounting_state" not in row for row in terminal["control_accounting"]):
        return "an accounting row lacks accounting_state"
    if any("outcome" not in row for row in terminal["control_accounting"]):
        return "an accounting row lacks outcome"
    if any("unresolved_condition" not in row for row in terminal["control_accounting"]):
        return "an accounting row lacks unresolved_condition"
    if any("reason_code" not in row for row in terminal["control_accounting"]):
        return "an accounting row lacks reason_code"
    if package is not None and any("control_id" not in control for control in package["controls"]):
        return "a package control lacks control_id"
    if package is not None and any("evaluator_output" not in c for c in package["controls"]):
        return "a package control lacks evaluator_output"
    if package is not None and any("cited_records" not in c for c in package["controls"]):
        return "a package control lacks cited_records"
    if package is not None and "fixture_statement" not in package:
        return "the package lacks fixture_statement"
    if not isinstance(events, list) or not all(isinstance(event, dict) for _name, event in events):
        return "an event record is not an object"
    if (
        not isinstance(fixture, dict)
        or not _is_list_of_dicts(fixture.get("records"))
        or not _is_list_of_dicts(fixture.get("supplied"))
    ):
        return "the fixture manifest is not an object with lists of records and supplied entries"
    for entry in fixture["supplied"]:
        if "provenance" in entry and not isinstance(entry["provenance"], dict):
            return "a supplied entry's provenance is not an object"
    return None


def _condition_code_problem(codes: object) -> str | None:
    """A fixed detail unless the codes are None or distinct well-formed codes (GI-02)."""
    if codes is None:
        return None
    if not isinstance(codes, list):
        return "the condition codes are not a list"
    for code in codes:
        if not isinstance(code, str) or re.fullmatch(_CONDITION_CODE_PATTERN, code) is None:
            return "a condition code is not a well-formed code"
    if len(codes) != len(set(codes)):
        return "a condition code is repeated"
    return None


def _parse_consumption(consumption: bytes | None) -> object:
    """None stays None; bytes that are not JSON are passed on as they are, so they give case b.

    A record nested past the parser's recursion limit is passed on the same way (D85-09, as
    `_loads` does for CR81-WR-01).
    """
    if consumption is None:
        return None
    try:
        return json.loads(consumption)
    except (ValueError, RecursionError):
        return consumption


def results_problems(results: dict, schema: dict) -> list[str]:
    """Every schema error of `results`, sorted, each prefixed by its JSON path."""
    validator = Draft202012Validator(schema)
    return sorted(f"{error.json_path}: {error.message}" for error in validator.iter_errors(results))


def _check_binding(
    package: dict | None,
    package_bytes: bytes | None,
    manifest: dict,
    manifest_sha256: str,
    terminal: dict,
    events: list[tuple[str, dict]],
) -> None:
    run_ids = [("terminal", terminal.get("run_id"))]
    run_ids.extend((f"event {name}", event.get("run_id")) for name, event in events)
    if package is not None and "run_id" in package:
        run_ids.append(("package", package["run_id"]))
    for source, run_id in run_ids:
        if run_id != manifest["run_id"]:
            raise ReadModelRefused(
                READ_RECORDS_NOT_BOUND, f"the {source} run id is not the manifest's"
            )
    if terminal["manifest_sha256"] != manifest_sha256:
        raise ReadModelRefused(
            READ_RECORDS_NOT_BOUND, "the terminal's manifest digest is not the manifest given"
        )
    package_sha256 = None if package_bytes is None else hashlib.sha256(package_bytes).hexdigest()
    if terminal["package_sha256"] != package_sha256:
        raise ReadModelRefused(
            READ_RECORDS_NOT_BOUND, "the terminal's package digest is not the package given"
        )
    if (package is not None) != (terminal["terminal_state"] == SEALED):
        raise ReadModelRefused(
            READ_RECORDS_NOT_BOUND, "a package is given exactly when the run is SEALED"
        )
    if not events or events[-1][1].get("entered_state") != terminal["terminal_state"]:
        raise ReadModelRefused(
            READ_RECORDS_NOT_BOUND, "the last event's state is not the terminal state"
        )
    expected = list(manifest["control_ids"])
    id_lists = [("accounting", [row["control_id"] for row in terminal["control_accounting"]])]
    if package is not None:
        id_lists.append(("package", [control["control_id"] for control in package["controls"]]))
    for source, ids in id_lists:
        if len(ids) != len(set(ids)) or set(ids) != set(expected) or len(ids) != len(expected):
            raise ReadModelRefused(
                READ_CONTROL_SET_DIFFERS, f"the {source} control ids are not the manifest's"
            )
    if package is not None:
        controls = {control["control_id"]: control for control in package["controls"]}
        for row in terminal["control_accounting"]:
            output = controls[row["control_id"]]["evaluator_output"]
            if (
                row["outcome"] != _package_outcome(output)
                or row["unresolved_condition"] != output["unresolved_condition"]
            ):
                raise ReadModelRefused(
                    READ_ACCOUNTING_DISAGREES,
                    f"the accounting row of {row['control_id']} differs from the package",
                )


def _retained_set_bound(terminal_state: str, retained_set: object) -> bool:
    """True exactly when no retained set is given or the run sealed (Phase 81, IN-04, D81-02)."""
    return retained_set is None or terminal_state == SEALED


def _check_fixture_binding(manifest: dict, fixture: dict) -> None:
    """READ_RECORDS_NOT_BOUND unless the fixture manifest is the corpus the run binds (G76-03)."""
    if not labels.fixture_manifest_bound(manifest, fixture):
        raise ReadModelRefused(
            READ_RECORDS_NOT_BOUND, "the fixture manifest is not the one the run binds"
        )


def _check_placeholders(
    placeholders: list[str], synthetic_controls_label: str, terminal_state: str
) -> None:
    """The placeholders against the terminal's label, in every state (G76-03, option-b)."""
    if terminal_state == SEALED:
        disagreements = labels.placeholder_label_problems(placeholders, synthetic_controls_label)
    else:
        disagreements = [
            f"label omits placeholder {control}"
            for control in labels.placeholders_the_label_omits(
                placeholders, synthetic_controls_label
            )
        ]
    if disagreements:
        raise ReadModelRefused(READ_PLACEHOLDERS_DISAGREE, "; ".join(disagreements))


def _package_outcome(output: dict) -> object:
    """The package outcome of one evaluator output; None when its control result is null."""
    result = output["control_result"]
    if result is None:
        return None
    if not isinstance(result, dict) or "outcome" not in result:
        raise ReadModelRefused(
            READ_RECORDS_UNREADABLE, "a control result is not an object with an outcome"
        )
    return result["outcome"]


def _require_control_result(control: dict) -> dict:
    """The control's result, or READ_CONTROL_RESULT_ABSENT (G76-03, WR-01 part)."""
    result = control["evaluator_output"]["control_result"]
    if result is None:
        raise ReadModelRefused(
            READ_CONTROL_RESULT_ABSENT, f"control {control['control_id']} has no control result"
        )
    if (
        not isinstance(result, dict)
        or any(key not in result for key in _RESULT_KEYS)
        or not isinstance(result["rationale"], dict)
        or "condition_codes" not in result["rationale"]
    ):
        raise ReadModelRefused(
            READ_RECORDS_UNREADABLE, "a control result lacks a field the read model reads"
        )
    return result


def _category_qualifier(outcome: str, codes: list | None, gap_reason: object) -> object:
    if outcome == AUTHORITY_GAP:
        return gap_reason
    if outcome == NOT_APPLICABLE:
        return None
    return codes[0] if codes else None


def _ruled_outcomes_of(table: dict, code: str) -> frozenset[str]:
    """The outcome of every "control_result.outcome" row whose qualifier is `code`."""
    return frozenset(
        row["value"]
        for row in table["rows"]
        if row["field"] == FIELD_OUTCOME and row["qualifier"] == code
    )


def _resolve_condition_codes(table: dict, outcome: str, codes: list | None) -> None:
    """Each condition code against its own ruled row (G76-02); R043 only for codes ruled nowhere."""
    if not codes:
        return
    if outcome in (AUTHORITY_GAP, NOT_APPLICABLE):
        semantics.lookup(table, FIELD_OUTCOME, outcome, codes[0])
    for code in codes[1:]:
        ruled = _ruled_outcomes_of(table, code)
        if outcome in ruled:
            semantics.lookup(table, FIELD_OUTCOME, outcome, code)
        elif ruled:
            raise semantics.UnknownToken(
                (FIELD_OUTCOME, outcome, code), f"ruled only for outcome(s) {sorted(ruled)}"
            )
        else:
            semantics.lookup(table, FIELD_TRAILING_CODE, code, None)


def _evaluated_row(
    table: dict,
    control: dict,
    accounting: dict,
    terminal_state: str,
    origin: str,
) -> dict:
    result = _require_control_result(control)
    output = control["evaluator_output"]
    outcome = result["outcome"]
    codes = result["rationale"]["condition_codes"]
    code_problem = _condition_code_problem(codes)
    if code_problem is not None:
        raise ReadModelRefused(READ_RECORDS_UNREADABLE, code_problem)
    gap_reason = result["authority_gap_reason"]
    qualifier = _category_qualifier(outcome, codes, gap_reason)
    category = semantics.lookup(table, FIELD_OUTCOME, outcome, qualifier)
    _resolve_condition_codes(table, outcome, codes)
    semantics.lookup(table, FIELD_INPUT_PROBLEM, output["input_problem"], None)
    semantics.lookup(table, FIELD_APPLICABILITY_SOURCE, output["applicability_source"], None)
    if outcome != AUTHORITY_GAP:
        semantics.lookup(table, FIELD_AUTHORITY_GAP_REASON, gap_reason, None)
    semantics.lookup(table, FIELD_ACCOUNTING_STATE, accounting["accounting_state"], terminal_state)
    origin_row = semantics.lookup(table, FIELD_EVIDENCE_ORIGIN, origin, None)
    return {
        "control_id": control["control_id"],
        "outcome": outcome,
        "outcome_display": semantics.outcome_display(outcome),
        "condition_codes": codes,
        "unresolved_condition": output["unresolved_condition"],
        "mismatch_detail": output["mismatch_detail"],
        "input_problem": output["input_problem"],
        "applicability_source": output["applicability_source"],
        "authority_gap_reason": gap_reason,
        "accounting_reason_code": accounting["reason_code"],
        "cited_records": control["cited_records"],
        "category": _category_ref(category),
        "accounting_state": accounting["accounting_state"],
        "evidence_origin": origin,
        "origin_display": origin_row["display"],
    }


def _not_evaluated_row(table: dict, accounting: dict, terminal_state: str) -> dict:
    category = semantics.lookup(
        table, FIELD_ACCOUNTING_STATE, accounting["accounting_state"], terminal_state
    )
    return {
        "control_id": accounting["control_id"],
        "outcome": accounting["outcome"],
        "outcome_display": None,
        "condition_codes": None,
        "unresolved_condition": accounting["unresolved_condition"],
        "mismatch_detail": None,
        "input_problem": None,
        "applicability_source": None,
        "authority_gap_reason": None,
        "accounting_reason_code": accounting["reason_code"],
        "cited_records": [],
        "category": _category_ref(category),
        "accounting_state": accounting["accounting_state"],
        "evidence_origin": None,
        "origin_display": None,
    }


def build_results(
    *,
    package: bytes | None,
    manifest: bytes,
    terminal: bytes,
    events: Sequence[tuple[str, bytes]],
    fixture_manifest: bytes,
    retained_set: tuple[bytes, bytes] | None = None,
    consumption: bytes | None = None,
    _table: dict | None = None,
    _schema: dict | None = None,
) -> dict:
    """The canonical results of one run, schema-validated (D5READ-01, D5READ-02, D76-08).

    A fixture manifest the run does not bind is refused here with READ_RECORDS_NOT_BOUND by
    `_check_fixture_binding`, before `demo5_labels.evidence_origins` could raise its own
    ORIGIN_FIXTURE_NOT_BOUND, so the read-model code shadows the labels code (Phase 81, GI-07(b)).
    `_table` and `_schema` are private, test-only overrides (Phase 81, IN-03, D81-07).
    """
    # 1. Parse.
    package_dict = None if package is None else _loads(package)
    manifest_dict = _loads(manifest)
    terminal_dict = _loads(terminal)
    event_dicts = [(name, _loads(data)) for name, data in sorted(events)]
    fixture_dict = _loads(fixture_manifest)
    consumption_value = _parse_consumption(consumption)
    manifest_sha256 = hashlib.sha256(manifest).hexdigest()
    table = semantics.load_table() if _table is None else _table
    schema = json.loads(SCHEMA_PATH.read_bytes()) if _schema is None else _schema
    shape_problem = _records_shape_problem(
        package_dict, manifest_dict, terminal_dict, event_dicts, fixture_dict
    )
    if shape_problem is not None:
        raise ReadModelRefused(READ_RECORDS_UNREADABLE, shape_problem)

    # 2. Binding refusals.
    _check_binding(
        package_dict, package, manifest_dict, manifest_sha256, terminal_dict, event_dicts
    )
    if not _retained_set_bound(terminal_dict["terminal_state"], retained_set):
        raise ReadModelRefused(
            READ_RECORDS_NOT_BOUND, "a retained set is given for a run that did not seal"
        )
    _check_fixture_binding(manifest_dict, fixture_dict)

    # 3. Run section.
    terminal_state = terminal_dict["terminal_state"]
    run_state = semantics.lookup(table, FIELD_TERMINAL_STATE, terminal_state, None)
    semantics.lookup(table, FIELD_REASON_CODE, terminal_dict["reason_code"], terminal_state)
    semantics.lookup(table, FIELD_STOPPED_AT, terminal_dict["stopped_at"], terminal_state)
    semantics.lookup(table, FIELD_CAUSE_CODE, terminal_dict["cause_code"], None)
    for row in terminal_dict["control_accounting"]:
        semantics.lookup(table, FIELD_ACCOUNTING_STATE, row["accounting_state"], terminal_state)
    placeholders = list(labels.placeholder_controls(fixture_dict))
    _check_placeholders(placeholders, terminal_dict["synthetic_controls_label"], terminal_state)
    run = {
        "run_id": manifest_dict["run_id"],
        "target_repository": manifest_dict["target_repository"],
        "commit_sha": manifest_dict["commit_sha"],
        "manifest_sha256": manifest_sha256,
        "retained_set_sha256": manifest_dict["retained_set_sha256"],
        "terminal_state": terminal_state,
        "stopped_at": terminal_dict["stopped_at"],
        "reason_code": terminal_dict["reason_code"],
        "cause_code": terminal_dict["cause_code"],
        "event_states": [event["entered_state"] for _, event in event_dicts],
        "fixture_statement": None if package_dict is None else package_dict["fixture_statement"],
        "known_limitations": terminal_dict["known_limitations"],
        "synthetic_controls_label": terminal_dict["synthetic_controls_label"],
        "run_label": labels.run_label(manifest_dict, manifest_sha256, consumption_value),
        "run_state": _category_ref(run_state),
        "placeholder_controls": placeholders,
    }

    # 4. Origins.
    origins: dict[str, str] = {}
    if terminal_state == SEALED and package_dict is not None:
        retained_pair = None
        if retained_set is not None:
            retained_pair = (_loads(retained_set[0]), _loads(retained_set[1]))
        origins = labels.evidence_origins(package_dict, manifest_dict, fixture_dict, retained_pair)

    # 5. Rows, in the manifest's control order.
    accounting_by_id = {row["control_id"]: row for row in terminal_dict["control_accounting"]}
    controls_by_id = (
        {}
        if package_dict is None
        else {control["control_id"]: control for control in package_dict["controls"]}
    )
    rows = []
    for control_id in manifest_dict["control_ids"]:
        accounting = accounting_by_id[control_id]
        if accounting["accounting_state"] == EVALUATED:
            rows.append(
                _evaluated_row(
                    table,
                    controls_by_id[control_id],
                    accounting,
                    terminal_state,
                    origins[control_id],
                )
            )
        else:
            rows.append(_not_evaluated_row(table, accounting, terminal_state))

    # 6. Assemble and validate.
    results = {
        "record_kind": RECORD_KIND,
        "schema_version": SCHEMA_VERSION,
        "run": run,
        "controls": rows,
    }
    problems = results_problems(results, schema)
    if problems:
        raise ReadModelRefused(READ_OUTPUT_INVALID, "; ".join(problems))
    return results
