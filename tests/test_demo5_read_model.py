"""Phase 76 plan 06: the DEMO-5 read model over the run records.

What this proves.
* D5READ-01: the rows follow `manifest.control_ids` for all four fixture runs, a reordered package
  does not reorder them, a reordered manifest does, and the order rule is load-bearing.
* D5READ-02: every carried source value round-trips verbatim, type-exact, and the round-trip check
  reports each of five planted alterations.
* D5SEM-03: every carried token resolves to its ruled table row; an unknown token stops the read
  model with code SEMANTICS_UNKNOWN_TOKEN, a trailing condition code included.
* D76-08 / D5SCH-01: every output validates against docs/demo5/RESULTS.schema.json, and a schema
  failure is refused with code READ_OUTPUT_INVALID.
* The binding refusals (checker warning 8): records not bound to one another, control sets that
  differ from the manifest, and a SEALED accounting that disagrees with the package.
* D76-04, D76-09..17, D5LABEL-01..03: through the read model, a control citing no evidence is
  refused, the retained set is optional and checked when given, the three ruled run labels and
  each control's evidence origin reach the results, and the placeholders cross-check.
* SC1 and the read-model clause of D5SCH-02: no output spells the banned word or puts a
  percentage beside an outcome. The rendered-Markdown clause is carried to Phase 77 (R76-P4).

Every fixture comes from tests/demo5_run_fixtures.py (D76-15), built under `tmp_path_factory`.
Nothing outside the repository is read, and nothing under the v6.7 run directory. Every plant is
made in memory; the one written file is the synthetic case-c record under tmp_path (D76-18).
The R018/R019 pin drives two BLOCKED runs into tmp_path through test_run_service_entry._drive
and reads the committed mismatch corpus (D76-15, in-repo).

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo5_read_model.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import inspect
import json
import re
from pathlib import Path
from typing import Final

import demo5_run_fixtures as runs
import pytest
from demo3_fixture_run_corpus import MISMATCH_DIRECTORY
from jsonschema import Draft202012Validator
from test_demo1a_assessment_package_schema import _schema_object_nodes
from test_demo5_results_schema import extra_key_problems, object_paths, percent_problems
from test_demo5_semantics_table import banned_word_problems
from test_run_service_entry import _drive

import hayes_verify.demo3_fixture_run as fixture_run
from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import demo5_semantics as semantics
from hayes_verify import run_service_retained as retained
from hayes_verify import run_service_terminal

# ---------------------------------------------------------------------------------------------
# Pre-registered figures (76-06-PLAN.md section Pre-registered figures; the blocked row was
# pre-registered by the orchestrator before dispatch).
# ---------------------------------------------------------------------------------------------


def _ids(*numbers: str) -> list[str]:
    return [f"EMS-CTRL-{number}" for number in numbers]


ALL_CONTROLS: Final[list[str]] = _ids(
    "009", "010", "011", "012", "013", "014", "015", "017", "018", "019", "020",
    "021", "022", "030", "033", "039", "042", "052", "062", "075", "079",
)  # fmt: skip
PLAIN_ROWS: Final[dict[str, list[str]]] = {
    "R059": _ids("009", "010", "012", "013", "014", "015", "018", "019", "022", "039"),
    "R001": _ids("011", "017", "020", "021", "042", "079"),
    "R055": _ids("030", "052"),
    "R056": _ids("062"),
    "R057": _ids("075"),
    "R058": _ids("033"),
}
RETAINED_ROWS: Final[dict[str, list[str]]] = {
    **PLAIN_ROWS,
    "R001": _ids("011", "017", "020", "021", "079"),
    "R061": _ids("042"),
}
FAILED_ROWS: Final[dict[str, list[str]]] = {"R037": ALL_CONTROLS}
BLOCKED_ROWS: Final[dict[str, list[str]]] = {"R036": ALL_CONTROLS}
SEALED_EVENTS: Final[list[str]] = [
    "RECEIVED", "VALIDATED", "AUTHORIZED", "CONSUMED", "ACQUIRING", "EVALUATING", "SEALED",
]  # fmt: skip
FAILED_EVENTS: Final[list[str]] = [*SEALED_EVENTS[:-1], "FAILED"]
PLACEHOLDERS: Final[list[str]] = _ids("030", "052", "062", "075")
FAILED_PLACEHOLDERS: Final[list[str]] = _ids("052", "062", "075")
# Run-level rows: (run_state, reason_code, stopped_at, cause_code, accounting_state).
RUN_ROWS: Final[dict[str, tuple[str, str, str, str, str]]] = {
    "plain": ("R014", "R028", "R035", "R068", "R067"),
    "retained": ("R014", "R028", "R035", "R068", "R067"),
    "failed": ("R016", "R023", "R034", "R042", "R037"),
    "blocked": ("R015", "R020", "R031", "R068", "R036"),
}
PLAIN_UNRESOLVED: Final[list[str]] = _ids(
    "011", "017", "020", "021", "030", "033", "042", "052", "062", "075", "079"
)
RETAINED_UNRESOLVED: Final[list[str]] = [
    control for control in PLAIN_UNRESOLVED if control != "EMS-CTRL-042"
]
TWO_CITATIONS: Final[list[str]] = _ids("011", "022", "039")

ROW_FIELDS: Final[tuple[str, ...]] = (
    "outcome",
    "condition_codes",
    "unresolved_condition",
    "mismatch_detail",
    "input_problem",
    "applicability_source",
    "authority_gap_reason",
    "cited_records",
)
RUN_TERMINAL_FIELDS: Final[tuple[str, ...]] = (
    "terminal_state",
    "reason_code",
    "cause_code",
    "stopped_at",
    "known_limitations",
    "synthetic_controls_label",
)

# ---------------------------------------------------------------------------------------------
# Fixtures and helpers
# ---------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def plain(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.plain_run(tmp_path_factory.mktemp("read_plain"))


@pytest.fixture(scope="module")
def retained_replay(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.retained_run(tmp_path_factory.mktemp("read_retained"))


@pytest.fixture(scope="module")
def blocked(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.blocked_run(tmp_path_factory.mktemp("read_blocked"))


@pytest.fixture(scope="module")
def failed(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.failed_run(tmp_path_factory.mktemp("read_failed"))


@pytest.fixture(scope="module")
def partial_replay(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.partial_retained_run(tmp_path_factory.mktemp("read_partial"))


@pytest.fixture(scope="module")
def all_runs(
    plain: runs.RunRecords,
    retained_replay: runs.RunRecords,
    failed: runs.RunRecords,
    blocked: runs.RunRecords,
) -> dict[str, runs.RunRecords]:
    return {"plain": plain, "retained": retained_replay, "failed": failed, "blocked": blocked}


@pytest.fixture(scope="module")
def outputs(all_runs: dict[str, runs.RunRecords]) -> dict[str, dict]:
    return {name: _build(records) for name, records in all_runs.items()}


def _build(records: runs.RunRecords, **overrides: object) -> dict:
    arguments: dict = {
        "package": records.package,
        "manifest": records.manifest,
        "terminal": records.terminal,
        "events": records.events,
        "fixture_manifest": records.fixture_manifest,
        "retained_set": records.retained,
    }
    arguments.update(overrides)
    return read_model.build_results(**arguments)


def _dumps(value: object) -> bytes:
    return json.dumps(value, indent=2).encode()


def _rebound(
    records: runs.RunRecords,
    *,
    package: dict | None = None,
    manifest: dict | None = None,
    terminal: dict | None = None,
) -> runs.RunRecords:
    """Planted dicts re-serialised, the terminal's digests rebound to the new bytes; no disk."""
    terminal_dict = json.loads(records.terminal) if terminal is None else terminal
    changes: dict = {}
    if package is not None:
        changes["package"] = _dumps(package)
        terminal_dict["package_sha256"] = hashlib.sha256(changes["package"]).hexdigest()
    if manifest is not None:
        changes["manifest"] = _dumps(manifest)
        terminal_dict["manifest_sha256"] = hashlib.sha256(changes["manifest"]).hexdigest()
    changes["terminal"] = _dumps(terminal_dict)
    return records._replace(**changes)


def _package(records: runs.RunRecords) -> dict:
    assert records.package is not None
    return json.loads(records.package)


def _control(package: dict, control_id: str) -> dict:
    return next(control for control in package["controls"] if control["control_id"] == control_id)


def _row(results: dict, control_id: str) -> dict:
    return next(row for row in results["controls"] if row["control_id"] == control_id)


def _code_of(call, *arguments, **keywords) -> str:
    with pytest.raises(read_model.ReadModelRefused) as raised:
        call(*arguments, **keywords)
    return raised.value.code


def order_problems(results: dict, manifest: dict) -> list[str]:
    """Each place the rows depart from `manifest.control_ids`."""
    ids = [row["control_id"] for row in results["controls"]]
    expected = list(manifest["control_ids"])
    problems: list[str] = []
    if len(ids) != len(expected):
        problems.append(f"{len(ids)} rows for {len(expected)} manifest controls")
    for position, (got, want) in enumerate(zip(ids, expected)):
        if got != want:
            problems.append(f"row {position} is {got}, the manifest has {want}")
    return problems


def _same(got: object, source: object) -> bool:
    return json.dumps(got, sort_keys=True) == json.dumps(source, sort_keys=True)


def _source_row(control: dict) -> dict:
    output = control["evaluator_output"]
    result = output["control_result"]
    return {
        "outcome": result["outcome"],
        "condition_codes": result["rationale"]["condition_codes"],
        "unresolved_condition": output["unresolved_condition"],
        "mismatch_detail": output["mismatch_detail"],
        "input_problem": output["input_problem"],
        "applicability_source": output["applicability_source"],
        "authority_gap_reason": result["authority_gap_reason"],
        "cited_records": control["cited_records"],
    }


def _not_evaluated_source(accounting: dict) -> dict:
    return {
        "outcome": accounting["outcome"],
        "condition_codes": None,
        "unresolved_condition": accounting["unresolved_condition"],
        "mismatch_detail": None,
        "input_problem": None,
        "applicability_source": None,
        "authority_gap_reason": None,
        "cited_records": [],
    }


def round_trip_problems(results: dict, records: runs.RunRecords) -> list[str]:
    """Each carried value that is not its source value, compared type-exact."""
    terminal = json.loads(records.terminal)
    package = None if records.package is None else json.loads(records.package)
    problems: list[str] = []
    run = results["run"]
    for field in RUN_TERMINAL_FIELDS:
        if not _same(run[field], terminal[field]):
            problems.append(f"run {field} differs from the terminal")
    statement = None if package is None else package["fixture_statement"]
    if not _same(run["fixture_statement"], statement):
        problems.append("run fixture_statement differs from the package")
    accounting = {row["control_id"]: row for row in terminal["control_accounting"]}
    controls = {} if package is None else {c["control_id"]: c for c in package["controls"]}
    if sorted(row["control_id"] for row in results["controls"]) != sorted(accounting):
        problems.append("the row ids are not the accounting ids")
    for row in results["controls"]:
        control_id = row["control_id"]
        account = accounting.get(control_id)
        if account is None:
            continue
        if control_id in controls and account["accounting_state"] == "EVALUATED":
            source = _source_row(controls[control_id])
        else:
            source = _not_evaluated_source(account)
        for field in ROW_FIELDS:
            if not _same(row[field], source[field]):
                problems.append(f"{control_id} {field} differs from its source")
        if not _same(row["accounting_reason_code"], account["reason_code"]):
            problems.append(f"{control_id} accounting_reason_code differs from its source")
        if not _same(row["accounting_state"], account["accounting_state"]):
            problems.append(f"{control_id} accounting_state differs from its source")
    return problems


def _rows_by_table_row(results: dict) -> dict[str, list[str]]:
    grouped: dict[str, list[str]] = {}
    for row in results["controls"]:
        grouped.setdefault(row["category"]["row_id"], []).append(row["control_id"])
    return grouped


def _load_schema() -> dict:
    return json.loads(read_model.SCHEMA_PATH.read_bytes())


# ---------------------------------------------------------------------------------------------
# Task 1: rows, order, verbatim round trip, unknown-token stop, schema self-validation
# ---------------------------------------------------------------------------------------------


def test_the_read_model_reproduces_the_pre_registered_rows(
    all_runs: dict[str, runs.RunRecords], outputs: dict[str, dict]
) -> None:
    expected_rows = {
        "plain": PLAIN_ROWS,
        "retained": RETAINED_ROWS,
        "failed": FAILED_ROWS,
        "blocked": BLOCKED_ROWS,
    }
    expected_placeholders = {
        "plain": PLACEHOLDERS,
        "retained": PLACEHOLDERS,
        "failed": FAILED_PLACEHOLDERS,
        "blocked": PLACEHOLDERS,
    }
    table = semantics.load_table()
    for name, results in outputs.items():
        grouped = _rows_by_table_row(results)
        assert {key: sorted(value) for key, value in grouped.items()} == {
            key: sorted(value) for key, value in expected_rows[name].items()
        }, name
        assert results["run"]["placeholder_controls"] == expected_placeholders[name], name
        terminal = json.loads(all_runs[name].terminal)
        state = terminal["terminal_state"]
        run_state, reason, stopped, cause, accounting = RUN_ROWS[name]
        assert results["run"]["run_state"]["row_id"] == run_state, name
        found = (
            semantics.lookup(table, "terminal.reason_code", terminal["reason_code"], state),
            semantics.lookup(table, "terminal.stopped_at", terminal["stopped_at"], state),
            semantics.lookup(table, "terminal.cause_code", terminal["cause_code"], None),
        )
        assert [row["row_id"] for row in found] == [reason, stopped, cause], name
        accounting_rows = {
            semantics.lookup(
                table,
                "control_accounting.accounting_state",
                row["accounting_state"],
                state,
            )["row_id"]
            for row in terminal["control_accounting"]
        }
        assert accounting_rows == {accounting}, name
    assert outputs["plain"]["run"]["event_states"] == SEALED_EVENTS
    assert outputs["retained"]["run"]["event_states"] == SEALED_EVENTS
    assert outputs["failed"]["run"]["event_states"] == FAILED_EVENTS
    blocked_events = outputs["blocked"]["run"]["event_states"]
    assert len(blocked_events) == 4 and blocked_events[-1] == "BLOCKED", blocked_events
    for name in ("failed", "blocked"):
        terminal = json.loads(all_runs[name].terminal)
        assert terminal["package_sha256"] is None and all_runs[name].package is None, name
    for name in ("plain", "retained"):
        terminal = json.loads(all_runs[name].terminal)
        records = all_runs[name]
        assert records.package is not None
        assert terminal["package_sha256"] == hashlib.sha256(records.package).hexdigest()
        assert terminal["manifest_sha256"] == hashlib.sha256(records.manifest).hexdigest()
    for name, expected in (("plain", PLAIN_UNRESOLVED), ("retained", RETAINED_UNRESOLVED)):
        results = outputs[name]
        unresolved = [r["control_id"] for r in results["controls"] if r["unresolved_condition"]]
        assert unresolved == expected, name
        two = [r["control_id"] for r in results["controls"] if len(r["cited_records"]) == 2]
        assert two == TWO_CITATIONS, name
        for row in results["controls"]:
            assert row["input_problem"] is None
            assert row["applicability_source"] == "EMS_AUTHORITY"
            assert row["authority_gap_reason"] is None
            assert len(row["condition_codes"]) == 1


def test_rows_follow_manifest_control_ids(
    all_runs: dict[str, runs.RunRecords], outputs: dict[str, dict]
) -> None:
    for name, records in all_runs.items():
        manifest = json.loads(records.manifest)
        assert manifest["control_ids"] == ALL_CONTROLS, name
        results = outputs[name]
        assert [row["control_id"] for row in results["controls"]] == manifest["control_ids"]
        assert order_problems(results, manifest) == [], name


def test_a_reordered_package_does_not_reorder_the_rows(
    plain: runs.RunRecords, retained_replay: runs.RunRecords, outputs: dict[str, dict]
) -> None:
    for name, records in (("plain", plain), ("retained", retained_replay)):
        package = _package(records)
        reordered = copy.deepcopy(package)
        reordered["controls"].reverse()
        assert reordered != package, name
        planted = _rebound(records, package=reordered)
        assert planted.package != records.package, name
        assert _build(planted) == outputs[name], name


def test_the_rows_follow_a_reordered_manifest(plain: runs.RunRecords) -> None:
    manifest = json.loads(plain.manifest)
    rotated = copy.deepcopy(manifest)
    rotated["control_ids"] = manifest["control_ids"][1:] + manifest["control_ids"][:1]
    assert rotated["control_ids"] != manifest["control_ids"]
    results = _build(_rebound(plain, manifest=rotated))
    assert [row["control_id"] for row in results["controls"]] == rotated["control_ids"]
    assert order_problems(results, rotated) == []
    assert order_problems(results, manifest) != []


def test_the_manifest_order_rule_is_load_bearing(
    plain: runs.RunRecords, outputs: dict[str, dict]
) -> None:
    manifest = json.loads(plain.manifest)
    results = outputs["plain"]
    assert order_problems(results, manifest) == []

    reversed_rows = copy.deepcopy(results)
    reversed_rows["controls"].reverse()
    assert reversed_rows != results
    problems = order_problems(reversed_rows, manifest)
    assert "row 0 is EMS-CTRL-079, the manifest has EMS-CTRL-009" in problems, problems

    dropped = copy.deepcopy(results)
    del dropped["controls"][5]
    assert dropped != results
    problems = order_problems(dropped, manifest)
    assert "20 rows for 21 manifest controls" in problems, problems


def test_every_source_value_round_trips_verbatim(
    all_runs: dict[str, runs.RunRecords], outputs: dict[str, dict]
) -> None:
    for name, records in all_runs.items():
        assert round_trip_problems(outputs[name], records) == [], name
    mismatch = _row(outputs["retained"], "EMS-CTRL-042")["mismatch_detail"]
    source = _control(_package(all_runs["retained"]), "EMS-CTRL-042")
    assert mismatch is not None
    assert mismatch == source["evaluator_output"]["mismatch_detail"]


def test_the_round_trip_check_is_load_bearing(
    all_runs: dict[str, runs.RunRecords], outputs: dict[str, dict]
) -> None:
    def planted(name: str, change) -> list[str]:
        results = copy.deepcopy(outputs[name])
        change(results)
        assert results != outputs[name], name
        return round_trip_problems(results, all_runs[name])

    def truncate(results: dict) -> None:
        detail = _row(results, "EMS-CTRL-042")["mismatch_detail"]
        detail["observed"] = detail["observed"][:-1]

    def second_code(results: dict) -> None:
        _row(results, "EMS-CTRL-011")["condition_codes"].append("CRITERION_MATCHED")

    def lowercase_cause(results: dict) -> None:
        results["run"]["cause_code"] = results["run"]["cause_code"].lower()

    def no_reason(results: dict) -> None:
        results["run"]["reason_code"] = None

    def digest_digit(results: dict) -> None:
        cited = _row(results, "EMS-CTRL-009")["cited_records"][0]
        digit = cited["content_sha256"][0]
        cited["content_sha256"] = ("0" if digit != "0" else "1") + cited["content_sha256"][1:]

    plants = {
        "042 observed truncated": (
            "retained",
            truncate,
            "EMS-CTRL-042 mismatch_detail differs from its source",
        ),
        "011 second code": (
            "plain",
            second_code,
            "EMS-CTRL-011 condition_codes differs from its source",
        ),
        "cause lowercased": ("failed", lowercase_cause, "run cause_code differs from the terminal"),
        "reason none": ("blocked", no_reason, "run reason_code differs from the terminal"),
        "cited digit": (
            "plain",
            digest_digit,
            "EMS-CTRL-009 cited_records differs from its source",
        ),
    }
    for label, (name, change, needle) in plants.items():
        assert planted(name, change) == [needle], label


def test_every_output_validates_against_the_results_schema(outputs: dict[str, dict]) -> None:
    validator = Draft202012Validator(_load_schema())
    for name, results in outputs.items():
        validator.validate(results)
        assert read_model.results_problems(results, _load_schema()) == [], name
        assert results["record_kind"] == read_model.RECORD_KIND
        assert results["schema_version"] == 1


def test_a_schema_failure_is_refused(plain: runs.RunRecords, outputs: dict[str, dict]) -> None:
    schema = _load_schema()
    tightened = copy.deepcopy(schema)
    tightened["properties"]["run"]["properties"]["run_id"]["maxLength"] = 3
    assert tightened != schema
    assert _code_of(_build, plain, _schema=tightened) == read_model.READ_OUTPUT_INVALID

    results = outputs["plain"]
    assert read_model.results_problems(results, schema) == []
    on_run = copy.deepcopy(results)
    on_run["run"]["note"] = "x"
    on_row = copy.deepcopy(results)
    on_row["controls"][0]["note"] = "x"
    on_root = copy.deepcopy(results)
    on_root["coverage_ratio"] = 0.5
    expected_paths = {"on_run": "$.run: ", "on_row": "$.controls[0]: ", "on_root": "$: "}
    for label, planted in (("on_run", on_run), ("on_row", on_row), ("on_root", on_root)):
        assert planted != results, label
        problems = read_model.results_problems(planted, schema)
        assert problems, label
        assert any(problem.startswith(expected_paths[label]) for problem in problems), problems


def test_an_unknown_token_stops_the_read_model(plain: runs.RunRecords) -> None:
    package = _package(plain)

    unruled = copy.deepcopy(package)
    codes = _control(unruled, "EMS-CTRL-009")["evaluator_output"]["control_result"]["rationale"]
    codes["condition_codes"][0] = "NOT_A_RULED_CODE"
    assert unruled != package
    with pytest.raises(semantics.UnknownToken) as raised:
        _build(_rebound(plain, package=unruled))
    assert raised.type is semantics.UnknownToken
    assert raised.value.code == semantics.UNKNOWN_TOKEN_CODE == "SEMANTICS_UNKNOWN_TOKEN"
    assert raised.value.key == ("control_result.outcome", "PASS", "NOT_A_RULED_CODE")

    trailing = copy.deepcopy(package)
    rationale = _control(trailing, "EMS-CTRL-011")["evaluator_output"]["control_result"]
    rationale["rationale"]["condition_codes"].append("lowercase_trailing_code")
    assert trailing != package
    with pytest.raises(read_model.ReadModelRefused) as raised:
        _build(_rebound(plain, package=trailing))
    assert raised.type is read_model.ReadModelRefused
    assert raised.value.code == "READ_RECORDS_UNREADABLE"


# ---------------------------------------------------------------------------------------------
# Task 2: binding refusals (checker warning 8)
# ---------------------------------------------------------------------------------------------


def _one_character_changed(text: str) -> str:
    last = text[-1]
    return text[:-1] + ("0" if last != "0" else "1")


def test_each_binding_refusal_fires(
    plain: runs.RunRecords, retained_replay: runs.RunRecords, failed: runs.RunRecords
) -> None:
    for records in (plain, retained_replay, failed):
        assert _build(records)["controls"]

    def terminal_with(records: runs.RunRecords, field: str) -> runs.RunRecords:
        terminal = json.loads(records.terminal)
        terminal[field] = _one_character_changed(terminal[field])
        assert terminal != json.loads(records.terminal), field
        return records._replace(terminal=_dumps(terminal))

    not_bound = read_model.READ_RECORDS_NOT_BOUND
    assert "run_id" in json.loads(plain.terminal)
    assert _code_of(_build, terminal_with(plain, "manifest_sha256")) == not_bound
    assert _code_of(_build, terminal_with(retained_replay, "package_sha256")) == not_bound
    assert _code_of(_build, terminal_with(plain, "run_id")) == not_bound
    assert failed.package is None and plain.package is not None
    assert _code_of(_build, failed, package=plain.package) == not_bound
    events = list(failed.events)
    last_name, last_bytes = events[-1]
    last_event = json.loads(last_bytes)
    assert last_event["entered_state"] != "SEALED"
    last_event["entered_state"] = "SEALED"
    planted_events = (*events[:-1], (last_name, _dumps(last_event)))
    assert planted_events != failed.events
    assert _code_of(_build, failed, events=planted_events) == not_bound

    differs = read_model.READ_CONTROL_SET_DIFFERS
    package = _package(plain)
    fewer = copy.deepcopy(package)
    del fewer["controls"][3]
    assert fewer != package
    assert _code_of(_build, _rebound(plain, package=fewer)) == differs
    terminal = json.loads(plain.terminal)
    short = copy.deepcopy(terminal)
    del short["control_accounting"][3]
    assert short != terminal
    assert _code_of(_build, plain._replace(terminal=_dumps(short))) == differs

    disagrees = read_model.READ_ACCOUNTING_DISAGREES
    failing = copy.deepcopy(terminal)
    assert failing["control_accounting"][0]["outcome"] == "PASS"
    failing["control_accounting"][0]["outcome"] = "FAIL"
    assert failing != terminal
    assert _code_of(_build, _rebound(plain, terminal=failing)) == disagrees
    unresolved = copy.deepcopy(terminal)
    row = next(r for r in unresolved["control_accounting"] if r["unresolved_condition"])
    row["unresolved_condition"]["detail"] = row["unresolved_condition"]["detail"] + " planted"
    assert unresolved != terminal
    assert _code_of(_build, _rebound(plain, terminal=unresolved)) == disagrees


# ---------------------------------------------------------------------------------------------
# Task 3: origins, labels, placeholders, output text and the per-path extra key
# ---------------------------------------------------------------------------------------------

TEST_AUTHORIZATION: Final[str] = "RSA-DEMO5-TEST-01"
NOT_ABOUT_THE_TARGET: Final[str] = "not a finding about the target"
SOURCE_PATH: Final[Path] = Path(read_model.__file__)


def _label_code_of(call, *arguments, **keywords) -> str:
    with pytest.raises(labels.LabelRefused) as raised:
        call(*arguments, **keywords)
    return raised.value.code


def _authorized(records: runs.RunRecords, directory: Path) -> tuple[bytes, dict]:
    consumption = runs.write_matching_record(records, directory, TEST_AUTHORIZATION)
    return consumption, _build(records, consumption=consumption)


def _origin_split(results: dict) -> dict[str, list[str]]:
    split: dict[str, list[str]] = {}
    for row in results["controls"]:
        split.setdefault(row["evidence_origin"], []).append(row["control_id"])
    return split


def test_a_control_citing_no_evidence_is_refused_by_the_read_model(
    retained_replay: runs.RunRecords,
) -> None:
    package = _package(retained_replay)
    planted = copy.deepcopy(package)
    _control(planted, "EMS-CTRL-009")["cited_records"] = []
    assert planted != package
    code = _label_code_of(_build, _rebound(retained_replay, package=planted))
    assert code == labels.ORIGIN_NO_EVIDENCE_CITED == "ORIGIN_NO_EVIDENCE_CITED"


def test_the_retained_set_is_optional_and_a_disagreement_is_refused(
    plain: runs.RunRecords, retained_replay: runs.RunRecords, outputs: dict[str, dict]
) -> None:
    assert retained_replay.retained is not None
    without = _build(retained_replay, retained_set=None)
    assert without["controls"] == outputs["retained"]["controls"]
    assert [r["evidence_origin"] for r in without["controls"]] == [
        r["evidence_origin"] for r in outputs["retained"]["controls"]
    ]

    materialised, index_bytes = retained_replay.retained
    index = json.loads(index_bytes)
    flipped = copy.deepcopy(index)
    [entry] = [e for e in flipped["records"] if e["evidence_record_id"] == "EV-0018"]
    entry["origin"] = retained.ORIGIN_RETAINED
    assert flipped != index
    code = _label_code_of(_build, retained_replay, retained_set=(materialised, _dumps(flipped)))
    assert code == labels.ORIGIN_RETAINED_DISAGREES

    code = _label_code_of(_build, plain, retained_set=retained_replay.retained)
    assert code == labels.ORIGIN_RETAINED_WITHOUT_DIGEST


def test_the_run_label_reaches_the_results_in_its_three_cases(
    plain: runs.RunRecords,
    retained_replay: runs.RunRecords,
    outputs: dict[str, dict],
    tmp_path: Path,
) -> None:
    fixture_label = outputs["plain"]["run"]["run_label"]
    assert fixture_label["case"] == labels.RUN_CASE_FIXTURE
    assert fixture_label["text"] == labels.RUN_LABEL_FIXTURE
    assert fixture_label["authorization_id"] is None

    unmatched = outputs["retained"]["run"]["run_label"]
    assert unmatched["case"] == labels.RUN_CASE_UNMATCHED
    assert unmatched["text"] == labels.RUN_LABEL_UNMATCHED
    assert unmatched["authorization_id"] is None

    consumption, authorized_results = _authorized(retained_replay, tmp_path)
    record = json.loads(consumption)
    authorized = authorized_results["run"]["run_label"]
    assert authorized == {
        "case": labels.RUN_CASE_AUTHORIZED,
        "text": labels.RUN_LABEL_AUTHORIZED.format(
            authorization=record["authorization_id"],
            repository=record["target_repository"],
            sha=record["commit_sha"],
        ),
        "authorization_id": record["authorization_id"],
        "target_repository": record["target_repository"],
        "commit_sha": record["commit_sha"],
    }
    assert record["authorization_id"] == TEST_AUTHORIZATION
    assert not re.search(r"\blive\b", authorized["text"], re.IGNORECASE)

    changed = dict(record)
    changed["run_id"] = _one_character_changed(record["run_id"])
    assert changed != record
    path = tmp_path / "changed_record.json"
    path.write_bytes(json.dumps(changed, sort_keys=True, indent=2).encode("utf-8"))
    results = _build(retained_replay, consumption=path.read_bytes())
    assert results["run"]["run_label"] == unmatched

    for planted in (b"not json", b"[1, 2]"):
        assert planted != consumption
        results = _build(retained_replay, consumption=planted)
        assert results["run"]["run_label"]["text"] == labels.RUN_LABEL_UNMATCHED, planted
        assert results["run"]["run_label"] == unmatched, planted

    plain_with_record = _build(plain, consumption=runs.write_matching_record(plain, tmp_path, "X"))
    assert plain_with_record["run"]["run_label"] == fixture_label


def test_a_malformed_consumption_record_gives_case_b_through_the_read_model(
    retained_replay: runs.RunRecords, outputs: dict[str, dict], tmp_path: Path
) -> None:
    """76-07, G76-04: WR-04's record (another kind and version, an injected id) reads case b."""
    consumption = runs.write_matching_record(retained_replay, tmp_path, TEST_AUTHORIZATION)
    record = json.loads(consumption)
    authorized = _build(retained_replay, consumption=consumption)["run"]["run_label"]
    assert authorized["case"] == labels.RUN_CASE_AUTHORIZED
    planted = {
        **record,
        "record_kind": "ANYTHING",
        "schema_version": 999,
        "authorization_id": "X\n\n# Authorized live assessment",
    }
    assert planted != record
    path = tmp_path / "wr04_record.json"
    path.write_bytes(json.dumps(planted, sort_keys=True, indent=2).encode("utf-8"))
    label = _build(retained_replay, consumption=path.read_bytes())["run"]["run_label"]
    assert label == outputs["retained"]["run"]["run_label"]
    assert label["case"] == labels.RUN_CASE_UNMATCHED
    assert label["text"] == labels.RUN_LABEL_UNMATCHED
    assert "#" not in label["text"] and "\n" not in label["text"]


def test_fixture_text_is_carried_verbatim_and_never_decides_the_label(
    plain: runs.RunRecords, outputs: dict[str, dict]
) -> None:
    package = _package(plain)
    planted_package = copy.deepcopy(package)
    planted_package["fixture_statement"] = labels.RUN_LABEL_UNMATCHED + " (planted statement)"
    assert planted_package != package
    terminal = json.loads(plain.terminal)
    planted_terminal = copy.deepcopy(terminal)
    planted_terminal["known_limitations"] = ["Planted limitation one.", "Planted limitation two."]
    assert planted_terminal != terminal
    results = _build(_rebound(plain, package=planted_package, terminal=planted_terminal))
    run = results["run"]
    assert run["fixture_statement"] == planted_package["fixture_statement"]
    assert run["known_limitations"] == planted_terminal["known_limitations"]
    assert run["run_label"] == outputs["plain"]["run"]["run_label"]
    assert run["run_label"]["text"] == labels.RUN_LABEL_FIXTURE
    assert outputs["plain"]["run"]["fixture_statement"] == package["fixture_statement"]


def test_every_row_carries_its_evidence_origin(outputs: dict[str, dict]) -> None:
    retained_split = _origin_split(outputs["retained"])
    assert {origin: len(ids) for origin, ids in retained_split.items()} == {
        labels.ORIGIN_SYNTHETIC: 14,
        labels.ORIGIN_TARGET: 2,
        labels.ORIGIN_MIXED: 1,
        labels.ORIGIN_PLACEHOLDER: 4,
    }
    assert retained_split[labels.ORIGIN_TARGET] == _ids("033", "042")
    assert retained_split[labels.ORIGIN_MIXED] == _ids("039")
    assert retained_split[labels.ORIGIN_PLACEHOLDER] == PLACEHOLDERS

    plain_split = _origin_split(outputs["plain"])
    assert {origin: len(ids) for origin, ids in plain_split.items()} == {
        labels.ORIGIN_SYNTHETIC: 17,
        labels.ORIGIN_PLACEHOLDER: 4,
    }
    assert plain_split[labels.ORIGIN_PLACEHOLDER] == PLACEHOLDERS

    for name in ("plain", "retained"):
        for row in outputs[name]["controls"]:
            assert row["accounting_state"] == "EVALUATED"
            assert row["evidence_origin"] is not None, (name, row["control_id"])
            assert row["origin_display"], (name, row["control_id"])
            if row["evidence_origin"] in (labels.ORIGIN_SYNTHETIC, labels.ORIGIN_PLACEHOLDER):
                assert NOT_ABOUT_THE_TARGET in row["origin_display"], (name, row["control_id"])
    for name in ("failed", "blocked"):
        for row in outputs[name]["controls"]:
            assert row["accounting_state"] == "NOT_EVALUATED"
            assert row["evidence_origin"] is None and row["origin_display"] is None


def test_a_partial_retained_set_builds_with_and_without_the_set(
    partial_replay: runs.RunRecords,
) -> None:
    """76-07, G76-01: a set serving only S039 builds, and 033 and 042 stay synthetic fixture."""
    assert partial_replay.retained is not None
    with_set = _build(partial_replay)
    without = _build(partial_replay, retained_set=None)
    assert without["controls"] == with_set["controls"]
    for control_id in _ids("033", "042"):
        row = _row(with_set, control_id)
        assert row["evidence_origin"] == labels.ORIGIN_SYNTHETIC, control_id
        assert NOT_ABOUT_THE_TARGET in row["origin_display"], control_id
    assert _row(with_set, "EMS-CTRL-039")["evidence_origin"] == labels.ORIGIN_MIXED
    split = _origin_split(with_set)
    assert {origin: len(ids) for origin, ids in split.items()} == {
        labels.ORIGIN_SYNTHETIC: 16,
        labels.ORIGIN_MIXED: 1,
        labels.ORIGIN_PLACEHOLDER: 4,
    }
    grouped = _rows_by_table_row(with_set)
    assert {key: sorted(value) for key, value in grouped.items()} == {
        key: sorted(value) for key, value in PLAIN_ROWS.items()
    }
    assert with_set["run"]["run_state"]["row_id"] == "R014"
    assert with_set["run"]["run_label"]["case"] == labels.RUN_CASE_UNMATCHED
    assert without["run"]["run_label"] == with_set["run"]["run_label"]


def test_the_placeholders_reach_the_results_and_a_disagreement_is_refused(
    plain: runs.RunRecords, outputs: dict[str, dict]
) -> None:
    assert outputs["plain"]["run"]["placeholder_controls"] == PLACEHOLDERS
    assert outputs["retained"]["run"]["placeholder_controls"] == PLACEHOLDERS
    assert outputs["failed"]["run"]["placeholder_controls"] == FAILED_PLACEHOLDERS

    terminal = json.loads(plain.terminal)
    planted = copy.deepcopy(terminal)
    assert "EMS-CTRL-030, " in planted["synthetic_controls_label"]
    planted["synthetic_controls_label"] = planted["synthetic_controls_label"].replace(
        "EMS-CTRL-030, ", ""
    )
    assert planted != terminal
    code = _code_of(_build, _rebound(plain, terminal=planted))
    assert code == read_model.READ_PLACEHOLDERS_DISAGREE


def _serialised(outputs: dict[str, dict]) -> dict[str, str]:
    return {name: json.dumps(results, sort_keys=True) for name, results in outputs.items()}


def test_no_results_output_spells_the_banned_word(outputs: dict[str, dict]) -> None:
    texts = _serialised(outputs)
    assert len(texts) == 4
    assert banned_word_problems(texts) == []
    planted = copy.deepcopy(outputs["plain"])
    planted["run"]["fixture_statement"] = "criterion matched, " + "COMPL" + "IANT" + " in caps"
    assert planted != outputs["plain"]
    problems = banned_word_problems({**texts, "planted": json.dumps(planted)})
    assert problems == ["planted: spells the banned word"]


def test_no_percentage_sits_beside_an_outcome_in_the_results(outputs: dict[str, dict]) -> None:
    texts = _serialised(outputs)
    for name, text in texts.items():
        assert percent_problems(text) == [], name
    planted = copy.deepcopy(outputs["plain"])
    planted["controls"][0]["outcome_display"] = "PASS 50%"
    assert planted != outputs["plain"]
    problems = percent_problems(json.dumps(planted))
    assert any("percent after 'PASS'" in problem for problem in problems), problems
    assert any("number percent '50%'" in problem for problem in problems), problems


def test_an_extra_key_at_every_output_object_path_is_refused(
    retained_replay: runs.RunRecords, outputs: dict[str, dict], tmp_path: Path
) -> None:
    schema = _load_schema()
    _, authorized = _authorized(retained_replay, tmp_path)
    assert authorized["run"]["run_label"]["case"] == labels.RUN_CASE_AUTHORIZED
    instances = [outputs["plain"], authorized, outputs["failed"], outputs["blocked"]]
    counts = [len(object_paths(instance)) for instance in instances]
    assert all(count > 0 for count in counts), counts
    assert len(_schema_object_nodes(schema)) > 0
    assert extra_key_problems(schema, instances) == []


def label_text_problems(source: str) -> list[str]:
    """Each string constant of `source` spelling a ruled label text or the word live (D76-14)."""
    fixed = (
        labels.RUN_LABEL_FIXTURE,
        labels.RUN_LABEL_UNMATCHED,
        labels.RUN_LABEL_AUTHORIZED.split("{", 1)[0],
    )
    problems: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            problems.extend(
                f"label text at line {node.lineno}" for text in fixed if text in node.value
            )
            if re.search(r"\blive\b", node.value, re.IGNORECASE):
                problems.append(f"the word live at line {node.lineno}")
    return problems


def test_the_read_model_never_spells_a_label_text() -> None:
    source = SOURCE_PATH.read_text(encoding="utf-8")
    assert labels.RUN_LABEL_AUTHORIZED.split("{", 1)[0].strip()
    assert label_text_problems(source) == []
    planted = source + "\nPLANTED = " + repr(labels.RUN_LABEL_FIXTURE) + "\n"
    assert planted != source
    assert label_text_problems(planted) == [f"label text at line {planted.count(chr(10))}"]


def store_read_problems(source: str) -> list[str]:
    """A planning-record string, a run_service import, or a read other than the schema's."""
    problems: list[str] = []
    read_calls: list[ast.Call] = []
    path_calls = 0
    for node in ast.walk(ast.parse(source)):
        is_text = isinstance(node, ast.Constant) and isinstance(node.value, str)
        if is_text and ".planning" in node.value:  # type: ignore[attr-defined]
            problems.append(f"planning string at line {node.lineno}")  # type: ignore[attr-defined]
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ""] + [alias.name for alias in node.names]
        else:
            names = []
        problems.extend(
            f"run_service import {name}" for name in names if "run_service_" in name
        )
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Attribute) and node.func.attr == "read_bytes":
                read_calls.append(node)
            if isinstance(node.func, ast.Name) and node.func.id == "Path":
                path_calls += 1
    if len(read_calls) != 1:
        problems.append(f"{len(read_calls)} read_bytes calls")
    for call in read_calls:
        receiver = call.func.value  # type: ignore[attr-defined]
        if not (isinstance(receiver, ast.Name) and receiver.id == "SCHEMA_PATH"):
            problems.append(f"read_bytes not on SCHEMA_PATH at line {call.lineno}")
    if path_calls != 1:
        problems.append(f"{path_calls} Path constructions")
    return problems


def test_the_read_model_reads_no_planning_record_and_no_store() -> None:
    source = SOURCE_PATH.read_text(encoding="utf-8")
    assert store_read_problems(source) == []

    with_planning = source + "\nPLANTED = '.planning/x'\n"
    assert with_planning != source
    lines = with_planning.count("\n")
    assert store_read_problems(with_planning) == [f"planning string at line {lines}"]

    second_read = source + "\nPLANTED = Path('x').read_bytes()\n"
    assert second_read != source
    lines = second_read.count("\n")
    assert store_read_problems(second_read) == [
        "2 read_bytes calls",
        f"read_bytes not on SCHEMA_PATH at line {lines}",
        "2 Path constructions",
    ]

    store_import = source + "\nfrom hayes_verify import run_service_" + "store\n"
    assert store_read_problems(store_import) == ["run_service import run_service_store"]


# ---------------------------------------------------------------------------------------------
# Plan 76-08 Task 1: every condition code resolves to its own ruled row (G76-02, D5SEM-03).
# G76-02 selected "Every code exact; R043 only for unruled trailing (Recommended)".
# ---------------------------------------------------------------------------------------------


def _with_result(
    records: runs.RunRecords,
    control_id: str,
    outcome: str,
    codes: list[str],
    gap_reason: str | None = None,
) -> runs.RunRecords:
    """One control's outcome, gap reason and condition codes planted, its accounting row kept
    in step, both digests rebound; the plant is asserted to differ from its original."""
    package = _package(records)
    planted = copy.deepcopy(package)
    result = _control(planted, control_id)["evaluator_output"]["control_result"]
    result["outcome"] = outcome
    result["authority_gap_reason"] = gap_reason
    result["rationale"]["condition_codes"] = list(codes)
    assert planted != package, (control_id, outcome, codes)
    terminal = json.loads(records.terminal)
    row = next(r for r in terminal["control_accounting"] if r["control_id"] == control_id)
    row["outcome"] = outcome
    return _rebound(records, package=planted, terminal=terminal)


def _unknown_key_of(call, *arguments, **keywords) -> tuple:
    with pytest.raises(semantics.UnknownToken) as raised:
        call(*arguments, **keywords)
    assert raised.type is semantics.UnknownToken
    assert raised.value.code == "SEMANTICS_UNKNOWN_TOKEN"
    return raised.value.key


def _g76_02_refusal_plants(
    plain: runs.RunRecords, retained_replay: runs.RunRecords
) -> list[tuple[str, runs.RunRecords, tuple]]:
    outcome_field = read_model.FIELD_OUTCOME
    unruled = "UNRULED_FIRST_CODE"
    return [
        (
            "PASS+EVIDENCE_TAMPERED",
            _with_result(plain, "EMS-CTRL-009", "PASS", ["CRITERION_MATCHED", "EVIDENCE_TAMPERED"]),
            (outcome_field, "PASS", "EVIDENCE_TAMPERED"),
        ),
        (
            "FAIL+CRITERION_MATCHED",
            _with_result(
                retained_replay,
                "EMS-CTRL-042",
                "FAIL",
                ["ARTIFACT_NOT_OBSERVED", "CRITERION_MATCHED"],
            ),
            (outcome_field, "FAIL", "CRITERION_MATCHED"),
        ),
        (
            "UNSUPPORTED+CRITERION_MATCHED",
            _with_result(
                plain, "EMS-CTRL-033", "UNSUPPORTED", ["EVALUATOR_NOT_INVOKED", "CRITERION_MATCHED"]
            ),
            (outcome_field, "UNSUPPORTED", "CRITERION_MATCHED"),
        ),
        (
            "AUTHORITY_GAP unruled first",
            _with_result(
                plain, "EMS-CTRL-009", "AUTHORITY_GAP", [unruled], "EVIDENCE_AUTHORITY_MISSING"
            ),
            (outcome_field, "AUTHORITY_GAP", unruled),
        ),
        (
            "AUTHORITY_GAP unruled first and second",
            _with_result(
                plain,
                "EMS-CTRL-009",
                "AUTHORITY_GAP",
                [unruled, "ANOTHER_ONE"],
                "EVIDENCE_AUTHORITY_MISSING",
            ),
            (outcome_field, "AUTHORITY_GAP", unruled),
        ),
        (
            "NOT_APPLICABLE unruled first",
            _with_result(plain, "EMS-CTRL-009", "NOT_APPLICABLE", [unruled]),
            (outcome_field, "NOT_APPLICABLE", unruled),
        ),
    ]


def test_each_condition_code_resolves_to_its_own_ruled_row(
    plain: runs.RunRecords, retained_replay: runs.RunRecords
) -> None:
    for name, records, key in _g76_02_refusal_plants(plain, retained_replay):
        assert _unknown_key_of(_build, records) == key, name

    positives = [
        (
            _with_result(plain, "EMS-CTRL-009", "AUTHORITY_GAP", [], "EVIDENCE_AUTHORITY_MISSING"),
            "EMS-CTRL-009",
            [],
            "R008",
        ),
        (_with_result(plain, "EMS-CTRL-009", "NOT_APPLICABLE", []), "EMS-CTRL-009", [], "R011"),
        (
            _with_result(
                plain,
                "EMS-CTRL-033",
                "UNSUPPORTED",
                ["EVALUATOR_NOT_INVOKED", "EMS_NOT_APPLICABLE_RULE_ABSENT"],
            ),
            "EMS-CTRL-033",
            ["EVALUATOR_NOT_INVOKED", "EMS_NOT_APPLICABLE_RULE_ABSENT"],
            "R047",
        ),
        (
            _with_result(
                plain, "EMS-CTRL-033", "UNSUPPORTED", ["EVALUATOR_NOT_INVOKED", "EVIDENCE_MISSING"]
            ),
            "EMS-CTRL-033",
            ["EVALUATOR_NOT_INVOKED", "EVIDENCE_MISSING"],
            "R047",
        ),
    ]
    for records, control_id, codes, row_id in positives:
        row = _row(_build(records), control_id)
        assert row["category"]["row_id"] == row_id, (control_id, codes)
        assert row["condition_codes"] == codes, (control_id, codes)
    table = semantics.load_table()
    assert read_model._ruled_outcomes_of(table, "EVIDENCE_MISSING") == {"UNSUPPORTED"}
    assert read_model._ruled_outcomes_of(table, "EMS_NOT_APPLICABLE_RULE_ABSENT") == set()
    assert read_model._ruled_outcomes_of(table, "CRITERION_MATCHED") == {"PASS"}


def test_an_unruled_trailing_code_resolves_through_r043_as_ruled(plain: runs.RunRecords) -> None:
    """G76-02 as worded: a well-formed trailing code with no control_result.outcome row on any
    outcome resolves through R043 and builds, after any first code. R043's own reason text speaks
    only of the Gate-1 applicability code. This pins the as-worded reach as an observation for the
    developer, not a ruling: a later ruling that narrows R043 turns this test red."""
    codes = ["CRITERION_MATCHED", "WELL_FORMED_UNRULED"]
    table = semantics.load_table()
    assert read_model._ruled_outcomes_of(table, "WELL_FORMED_UNRULED") == set()
    row = _row(_build(_with_result(plain, "EMS-CTRL-009", "PASS", codes)), "EMS-CTRL-009")
    assert row["category"]["row_id"] == "R059"
    assert row["condition_codes"] == codes


def test_the_condition_code_rule_is_load_bearing(
    plain: runs.RunRecords, retained_replay: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    def pre_gap(table: dict, outcome: str, codes: list | None) -> None:
        """WR-02 as reviewed: every trailing code through R043; no first-code lookup."""
        for code in (codes or [])[1:]:
            semantics.lookup(table, read_model.FIELD_TRAILING_CODE, code, None)

    chosen = {
        "PASS+EVIDENCE_TAMPERED",
        "AUTHORITY_GAP unruled first",
        "NOT_APPLICABLE unruled first",
    }
    plants = [
        plant for plant in _g76_02_refusal_plants(plain, retained_replay) if plant[0] in chosen
    ]
    assert len(plants) == 3

    monkeypatch.setattr(read_model, "_resolve_condition_codes", pre_gap)
    for name, records, _key in plants:
        assert _build(records)["controls"], name

    monkeypatch.undo()
    for name, records, key in plants:
        assert _unknown_key_of(_build, records) == key, name


# ---------------------------------------------------------------------------------------------
# Plan 76-08 Task 2: a null control_result is refused by code (G76-03 WR-01 part, D76-04).
# G76-03 selected "Fix both in the gap plan (Recommended)".
# ---------------------------------------------------------------------------------------------


def _null_result(records: runs.RunRecords, *, keep_cited: bool) -> runs.RunRecords:
    package = _package(records)
    planted = copy.deepcopy(package)
    control = _control(planted, "EMS-CTRL-009")
    control["evaluator_output"]["control_result"] = None
    if not keep_cited:
        control["cited_records"] = []
    assert planted != package
    terminal = json.loads(records.terminal)
    row = next(r for r in terminal["control_accounting"] if r["control_id"] == "EMS-CTRL-009")
    assert row["outcome"] is not None
    row["outcome"] = None
    return _rebound(records, package=planted, terminal=terminal)


def _raised_by(call, *arguments, **keywords) -> Exception:
    with pytest.raises(Exception) as raised:
        call(*arguments, **keywords)
    return raised.value


def test_a_null_control_result_is_refused_by_code(plain: runs.RunRecords) -> None:
    no_cited = _raised_by(_build, _null_result(plain, keep_cited=False))
    assert type(no_cited) is labels.LabelRefused, repr(no_cited)
    assert no_cited.code == labels.ORIGIN_NO_EVIDENCE_CITED == "ORIGIN_NO_EVIDENCE_CITED"

    cited = _raised_by(_build, _null_result(plain, keep_cited=True))
    assert type(cited) is read_model.ReadModelRefused, repr(cited)
    assert cited.code == "READ_CONTROL_RESULT_ABSENT"
    assert read_model.READ_CONTROL_RESULT_ABSENT == "READ_CONTROL_RESULT_ABSENT"


def test_the_null_control_result_rule_is_load_bearing(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    no_cited = _null_result(plain, keep_cited=False)
    cited = _null_result(plain, keep_cited=True)

    def indexed_outcome(output: dict) -> object:
        return output["control_result"]["outcome"]

    monkeypatch.setattr(read_model, "_package_outcome", indexed_outcome)
    disarmed = _raised_by(_build, no_cited)
    assert type(disarmed) is TypeError, repr(disarmed)
    monkeypatch.undo()
    restored = _raised_by(_build, no_cited)
    assert type(restored) is labels.LabelRefused, repr(restored)
    assert restored.code == "ORIGIN_NO_EVIDENCE_CITED"

    def unchecked_result(control: dict) -> dict:
        return control["evaluator_output"]["control_result"]

    monkeypatch.setattr(read_model, "_require_control_result", unchecked_result)
    disarmed = _raised_by(_build, cited)
    assert type(disarmed) is TypeError, repr(disarmed)
    monkeypatch.undo()
    restored = _raised_by(_build, cited)
    assert type(restored) is read_model.ReadModelRefused, repr(restored)
    assert restored.code == "READ_CONTROL_RESULT_ABSENT"


# ---------------------------------------------------------------------------------------------
# Plan 76-09 Task 2: the fixture manifest is bound and the placeholders are cross-checked in every
# terminal state (G76-03 WR-03 part, selected "Fix both in the gap plan (Recommended)"; the
# non-SEALED consequence ruled at the 76-09 Task 1 checkpoint, option-b).
# ---------------------------------------------------------------------------------------------


def _with_label(records: runs.RunRecords, dropped: str) -> runs.RunRecords:
    """The terminal's synthetic_controls_label without `dropped`, rebound in memory."""
    terminal = json.loads(records.terminal)
    planted = copy.deepcopy(terminal)
    assert dropped in planted["synthetic_controls_label"]
    planted["synthetic_controls_label"] = planted["synthetic_controls_label"].replace(dropped, "")
    assert planted != terminal
    return _rebound(records, terminal=planted)


def test_the_fixture_manifest_is_bound_in_every_terminal_state(
    plain: runs.RunRecords, blocked: runs.RunRecords, failed: runs.RunRecords
) -> None:
    not_bound = read_model.READ_RECORDS_NOT_BOUND
    clean = runs.CLEAN_MANIFEST_PATH.read_bytes()
    assert clean != failed.fixture_manifest
    assert _code_of(_build, failed, fixture_manifest=clean) == not_bound
    assert blocked.fixture_manifest != failed.fixture_manifest
    assert _code_of(_build, blocked, fixture_manifest=failed.fixture_manifest) == not_bound
    assert plain.fixture_manifest != failed.fixture_manifest
    assert _code_of(_build, plain, fixture_manifest=failed.fixture_manifest) == not_bound
    for records in (plain, blocked, failed):
        assert _build(records)["controls"]


def test_the_fixture_binding_is_load_bearing(
    failed: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    clean = runs.CLEAN_MANIFEST_PATH.read_bytes()
    assert clean != failed.fixture_manifest

    def unbound(manifest: dict, fixture: dict) -> None:
        return None

    monkeypatch.setattr(read_model, "_check_fixture_binding", unbound)
    disarmed = _build(failed, fixture_manifest=clean)
    assert disarmed["run"]["terminal_state"] == "FAILED"
    assert disarmed["run"]["placeholder_controls"] == PLACEHOLDERS
    monkeypatch.undo()
    code = _code_of(_build, failed, fixture_manifest=clean)
    assert code == read_model.READ_RECORDS_NOT_BOUND


def test_the_placeholders_are_cross_checked_in_every_terminal_state(
    plain: runs.RunRecords,
    blocked: runs.RunRecords,
    failed: runs.RunRecords,
    outputs: dict[str, dict],
) -> None:
    disagree = read_model.READ_PLACEHOLDERS_DISAGREE
    # option-b: a label naming a control that is not a placeholder is carried when nothing was
    # evaluated, so the legal FAILED run builds with its own placeholders.
    assert outputs["failed"]["run"]["placeholder_controls"] == FAILED_PLACEHOLDERS
    assert outputs["blocked"]["run"]["placeholder_controls"] == PLACEHOLDERS
    # An undisclosed placeholder is refused in every state.
    assert _code_of(_build, _with_label(blocked, "EMS-CTRL-030, ")) == disagree
    assert _code_of(_build, _with_label(failed, "EMS-CTRL-052, ")) == disagree
    assert _code_of(_build, _with_label(plain, "EMS-CTRL-030, ")) == disagree
    # SEALED still refuses both directions: a label naming a non-placeholder too.
    terminal = json.loads(plain.terminal)
    extra = copy.deepcopy(terminal)
    extra["synthetic_controls_label"] = extra["synthetic_controls_label"].replace(
        "EMS-CTRL-030, ", "EMS-CTRL-030, EMS-CTRL-079, "
    )
    assert extra != terminal
    assert _code_of(_build, _rebound(plain, terminal=extra)) == disagree


def test_the_placeholder_cross_check_is_load_bearing(
    blocked: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    planted = _with_label(blocked, "EMS-CTRL-030, ")

    def unchecked(placeholders: list[str], label: str, terminal_state: str) -> None:
        return None

    monkeypatch.setattr(read_model, "_check_placeholders", unchecked)
    disarmed = _build(planted)
    assert disarmed["run"]["terminal_state"] == "BLOCKED"
    assert disarmed["run"]["placeholder_controls"] == PLACEHOLDERS
    assert "EMS-CTRL-030" not in disarmed["run"]["synthetic_controls_label"]
    monkeypatch.undo()
    assert _code_of(_build, planted) == read_model.READ_PLACEHOLDERS_DISAGREE


# ---------------------------------------------------------------------------------------------
# 76-10 Task 1: a cited digest of the wrong shape is refused by the read model (GR76-01)
# ---------------------------------------------------------------------------------------------

# Plant markers (kept local, agent pick): the entry's own digest upper-cased, and the key deleted.
UPPER_CASE: Final[object] = object()
MISSING_KEY: Final[object] = object()
WRONG_SHAPE_PLANTS: Final[dict[str, object]] = {
    "None": None,
    "empty": "",
    "int": 5,
    "upper case": UPPER_CASE,
    "missing key": MISSING_KEY,
}


def _with_cited_digest(package: dict, control_id: str, record_id: str, plant: object) -> dict:
    """A deep copy of `package` with one cited entry's content_sha256 planted."""
    planted = copy.deepcopy(package)
    cited = _control(planted, control_id)["cited_records"]
    [entry] = [e for e in cited if e["evidence_record_id"] == record_id]
    if plant is MISSING_KEY:
        del entry["content_sha256"]
    elif plant is UPPER_CASE:
        entry["content_sha256"] = entry["content_sha256"].upper()
    else:
        entry["content_sha256"] = plant
    assert planted != package, (control_id, record_id)
    return planted


def test_a_cited_digest_of_the_wrong_shape_is_refused_by_the_read_model(
    plain: runs.RunRecords, retained_replay: runs.RunRecords
) -> None:
    assert len(WRONG_SHAPE_PLANTS) == 5
    for name, plant in WRONG_SHAPE_PLANTS.items():
        for run_name, records in (("retained", retained_replay), ("plain", plain)):
            planted = _with_cited_digest(_package(records), "EMS-CTRL-033", "EV-0017", plant)
            rebound = _rebound(records, package=planted)
            for retained_set in (records.retained, None):
                where = (name, run_name, retained_set is None)
                raised = _raised_by(_build, rebound, retained_set=retained_set)
                assert type(raised) is labels.LabelRefused, (*where, type(raised).__name__)
                assert raised.code == labels.ORIGIN_RECORD_UNKNOWN, where


# ---------------------------------------------------------------------------------------------
# 76-10 Task 2: a run BLOCKED on rows R018 / R019 binds the real corpus digest (GR76-02)
# ---------------------------------------------------------------------------------------------

BLOCKED_ON_FIXTURE: Final[tuple[tuple[str, str], ...]] = (
    ("blocked_fixture_unreadable", "SVC_FIXTURE_MANIFEST_UNREADABLE"),
    ("blocked_corpus_mismatch", "SVC_FIXTURE_CORPUS_MISMATCH"),
)


def test_a_run_blocked_on_its_fixture_corpus_is_refused_not_bound(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    clean = runs.CLEAN_MANIFEST_PATH.read_bytes()
    other = (MISMATCH_DIRECTORY / "manifest.json").read_bytes()
    assert other != clean
    for case, reason_code in BLOCKED_ON_FIXTURE:
        result = _drive(case, tmp_path, monkeypatch)
        monkeypatch.undo()
        records = runs._records(
            result["envelope"], result["store_root"], result["repository_root"], clean, None
        )
        terminal = json.loads(records.terminal)
        assert terminal["terminal_state"] == "BLOCKED", case
        assert terminal["reason_code"] == reason_code, case
        assert records.package is None, case
        manifest = json.loads(records.manifest)
        assert manifest["fixture_corpus_sha256"] != "0" * 64, case
        assert labels.fixture_manifest_bound(manifest, json.loads(clean)), case
        code = _code_of(_build, records, fixture_manifest=other)
        assert code == read_model.READ_RECORDS_NOT_BOUND, case
        # Contrast leg (agent pick): with the original corpus bytes the run builds.
        results = _build(records)
        assert results["run"]["terminal_state"] == "BLOCKED", case
        assert results["run"]["reason_code"] == reason_code, case
        assert results["run"]["run_state"]["row_id"] == "R015", case
        assert results["run"]["placeholder_controls"] == PLACEHOLDERS, case


# ---------------------------------------------------------------------------------------------
# Phase 81 plan 01 Task 1: IN-02/GI-01 and GI-02. Malformed run records and malformed condition
# codes are refused with the one new code READ_RECORDS_UNREADABLE (D81-01), never uncoded.
# ---------------------------------------------------------------------------------------------

UNREADABLE_PLANTS: Final[tuple[str, ...]] = (
    "provenance_null",
    "bad_json_byte",
    "control_result_dict",
    "control_result_list",
    "control_result_zero",
    "control_result_str",
    "condition_codes_dict",
    "label_not_str",
    "manifest_without_fixture_digest",
)
CONTROL_RESULT_PLANTS: Final[dict[str, object]] = {
    "control_result_dict": {},
    "control_result_list": [],
    "control_result_zero": 0,
    "control_result_str": "x",
}
CONDITION_CODE_PLANTS: Final[tuple[list, ...]] = (
    ["CRITERION_MATCHED", None],
    [None],
    ["CRITERION_MATCHED", 7],
    ["CRITERION_MATCHED", "criterion_matched"],
    ["CRITERION_MATCHED", "CRITERION_MATCHED"],
)
UNREADABLE_PREFIX: Final[str] = "READ_RECORDS_UNREADABLE: "


def _source_strings() -> set[str]:
    """Every string constant of the read-model source."""
    tree = ast.parse(SOURCE_PATH.read_text(encoding="utf-8"))
    return {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }


def _unreadable_plant(records: runs.RunRecords, plant: str) -> tuple[runs.RunRecords, dict]:
    """One malformed input built in memory, digests rebound; the records and the build keywords."""
    if plant == "provenance_null":
        fixture = json.loads(records.fixture_manifest)
        planted_fixture = copy.deepcopy(fixture)
        planted_fixture["supplied"][0]["provenance"] = None
        assert planted_fixture != fixture
        manifest = json.loads(records.manifest)
        manifest["fixture_corpus_sha256"] = fixture_run.fixture_corpus_sha256(planted_fixture)
        rebound = _rebound(records, manifest=manifest)
        return rebound, {"fixture_manifest": _dumps(planted_fixture)}
    if plant == "bad_json_byte":
        return records._replace(terminal=records.terminal + b"\xff"), {}
    if plant in CONTROL_RESULT_PLANTS or plant == "condition_codes_dict":
        package = _package(records)
        planted_package = copy.deepcopy(package)
        output = _control(planted_package, "EMS-CTRL-009")["evaluator_output"]
        if plant == "condition_codes_dict":
            output["control_result"]["rationale"]["condition_codes"] = {"CRITERION_MATCHED": 1}
        else:
            output["control_result"] = CONTROL_RESULT_PLANTS[plant]
        assert planted_package != package, plant
        return _rebound(records, package=planted_package), {}
    if plant == "label_not_str":
        terminal = json.loads(records.terminal)
        planted_terminal = copy.deepcopy(terminal)
        planted_terminal["synthetic_controls_label"] = 7
        assert planted_terminal != terminal
        return records._replace(terminal=_dumps(planted_terminal)), {}
    assert plant == "manifest_without_fixture_digest", plant
    manifest = json.loads(records.manifest)
    planted_manifest = copy.deepcopy(manifest)
    del planted_manifest["fixture_corpus_sha256"]
    assert planted_manifest != manifest
    return _rebound(records, manifest=planted_manifest), {}


@pytest.mark.parametrize("plant", UNREADABLE_PLANTS)
def test_malformed_inputs_refuse_with_a_code(plain: runs.RunRecords, plant: str) -> None:
    assert _build(plain)["controls"]
    records, overrides = _unreadable_plant(plain, plant)
    raised = _raised_by(_build, records, **overrides)
    assert type(raised) is read_model.ReadModelRefused, (plant, repr(raised))
    assert raised.code == "READ_RECORDS_UNREADABLE", plant
    message = str(raised)
    assert message.startswith(UNREADABLE_PREFIX), message
    assert message[len(UNREADABLE_PREFIX) :] in _source_strings(), message
    assert read_model.READ_RECORDS_UNREADABLE == "READ_RECORDS_UNREADABLE"


# ---------------------------------------------------------------------------------------------
# Phase 85 plan 02 (CDFIX-02; AUD71-6, CR83-IN-01): a run record missing a key the binding check
# reads is refused READ_RECORDS_UNREADABLE with a fixed detail (D85-08), and a consumption record
# nested past the recursion limit gives case b like non-JSON bytes (D85-09). Plants in memory
# (D85-10).
# ---------------------------------------------------------------------------------------------

MISSING_KEY_PLANTS: Final[tuple[str, ...]] = (
    "terminal_no_manifest_sha256",
    "terminal_no_package_sha256",
    "terminal_no_terminal_state",
    "accounting_row_no_control_id",
    "package_control_no_control_id",
    # Phase 87 (RCKEY-01; D87-03, D87-07): the eleven residue keys, in RCKEY-01 order.
    "terminal_no_reason_code",
    "terminal_no_stopped_at",
    "terminal_no_cause_code",
    "terminal_no_known_limitations",
    "accounting_row_no_accounting_state",
    "accounting_row_no_outcome",
    "accounting_row_no_unresolved_condition",
    "accounting_row_no_reason_code",
    "package_control_no_evaluator_output",
    "package_control_no_cited_records",
    "package_no_fixture_statement",
)
MISSING_TERMINAL_KEYS: Final[dict[str, str]] = {
    "terminal_no_manifest_sha256": "manifest_sha256",
    "terminal_no_package_sha256": "package_sha256",
    "terminal_no_terminal_state": "terminal_state",
    "terminal_no_reason_code": "reason_code",
    "terminal_no_stopped_at": "stopped_at",
    "terminal_no_cause_code": "cause_code",
    "terminal_no_known_limitations": "known_limitations",
}
MISSING_ACCOUNTING_ROW_KEYS: Final[dict[str, str]] = {
    "accounting_row_no_accounting_state": "accounting_state",
    "accounting_row_no_outcome": "outcome",
    "accounting_row_no_unresolved_condition": "unresolved_condition",
    "accounting_row_no_reason_code": "reason_code",
}
MISSING_PACKAGE_CONTROL_KEYS: Final[dict[str, str]] = {
    "package_control_no_evaluator_output": "evaluator_output",
    "package_control_no_cited_records": "cited_records",
}
EXPECTED_MISSING_KEY_DETAIL: Final[dict[str, str]] = {
    "terminal_no_manifest_sha256": "the terminal record lacks manifest_sha256",
    "terminal_no_package_sha256": "the terminal record lacks package_sha256",
    "terminal_no_terminal_state": "the terminal record lacks terminal_state",
    "accounting_row_no_control_id": "an accounting row lacks control_id",
    "package_control_no_control_id": "a package control lacks control_id",
    "terminal_no_reason_code": "the terminal record lacks reason_code",
    "terminal_no_stopped_at": "the terminal record lacks stopped_at",
    "terminal_no_cause_code": "the terminal record lacks cause_code",
    "terminal_no_known_limitations": "the terminal record lacks known_limitations",
    "accounting_row_no_accounting_state": "an accounting row lacks accounting_state",
    "accounting_row_no_outcome": "an accounting row lacks outcome",
    "accounting_row_no_unresolved_condition": "an accounting row lacks unresolved_condition",
    "accounting_row_no_reason_code": "an accounting row lacks reason_code",
    "package_control_no_evaluator_output": "a package control lacks evaluator_output",
    "package_control_no_cited_records": "a package control lacks cited_records",
    "package_no_fixture_statement": "the package lacks fixture_statement",
}
DEEP_CONSUMPTION: Final[bytes] = b"[" * 200000


def _missing_key_plant(records: runs.RunRecords, plant: str) -> runs.RunRecords:
    """One run record with one key the binding check reads removed, built in memory."""
    if plant in MISSING_TERMINAL_KEYS:
        terminal = json.loads(records.terminal)
        planted = copy.deepcopy(terminal)
        del planted[MISSING_TERMINAL_KEYS[plant]]
        assert planted != terminal, plant
        return records._replace(terminal=_dumps(planted))
    if plant in MISSING_ACCOUNTING_ROW_KEYS:
        terminal = json.loads(records.terminal)
        planted = copy.deepcopy(terminal)
        del planted["control_accounting"][0][MISSING_ACCOUNTING_ROW_KEYS[plant]]
        assert planted != terminal, plant
        return records._replace(terminal=_dumps(planted))
    if plant in MISSING_PACKAGE_CONTROL_KEYS:
        package = _package(records)
        planted_package = copy.deepcopy(package)
        del planted_package["controls"][0][MISSING_PACKAGE_CONTROL_KEYS[plant]]
        assert planted_package != package, plant
        return _rebound(records, package=planted_package)
    if plant == "package_no_fixture_statement":
        package = _package(records)
        planted_package = copy.deepcopy(package)
        del planted_package["fixture_statement"]
        assert planted_package != package, plant
        return _rebound(records, package=planted_package)
    if plant == "accounting_row_no_control_id":
        terminal = json.loads(records.terminal)
        planted = copy.deepcopy(terminal)
        del planted["control_accounting"][0]["control_id"]
        assert planted != terminal, plant
        return records._replace(terminal=_dumps(planted))
    assert plant == "package_control_no_control_id", plant
    package = _package(records)
    planted_package = copy.deepcopy(package)
    del planted_package["controls"][0]["control_id"]
    assert planted_package != package, plant
    return _rebound(records, package=planted_package)


def _outcome(call, *arguments, **keywords):
    """The call's result, or the class name of what it raised; never raises itself."""
    try:
        return call(*arguments, **keywords)
    except Exception as error:  # noqa: BLE001 -- the class name is the outcome under test
        return type(error).__name__


@pytest.mark.parametrize("plant", MISSING_KEY_PLANTS)
def test_a_missing_run_record_key_refuses_with_a_code(plain: runs.RunRecords, plant: str) -> None:
    assert _build(plain)["controls"]
    records = _missing_key_plant(plain, plant)
    raised = _raised_by(_build, records)
    assert type(raised) is read_model.ReadModelRefused, (plant, repr(raised))
    assert raised.code == "READ_RECORDS_UNREADABLE", plant
    message = str(raised)
    assert message.startswith(UNREADABLE_PREFIX), message
    assert message[len(UNREADABLE_PREFIX) :] in _source_strings(), message
    assert message[len(UNREADABLE_PREFIX) :] == EXPECTED_MISSING_KEY_DETAIL[plant], message


def test_a_deeply_nested_consumption_record_gives_case_b(
    retained_replay: runs.RunRecords,
) -> None:
    reference = _build(retained_replay, consumption=b"not json")["run"]["run_label"]
    assert reference["case"] == labels.RUN_CASE_UNMATCHED
    outcome = _outcome(_build, retained_replay, consumption=DEEP_CONSUMPTION)
    assert isinstance(outcome, dict), outcome
    assert outcome["run"]["run_label"] == reference


def test_the_missing_key_refusals_are_load_bearing(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    def no_shape_problem(*arguments: object) -> None:
        return None

    for plant in MISSING_KEY_PLANTS:
        records = _missing_key_plant(plain, plant)
        monkeypatch.setattr(read_model, "_records_shape_problem", no_shape_problem)
        disarmed = _raised_by(_build, records)
        assert type(disarmed) is KeyError, (plant, repr(disarmed))
        monkeypatch.undo()
        restored = _raised_by(_build, records)
        assert type(restored) is read_model.ReadModelRefused, (plant, repr(restored))
        assert restored.code == "READ_RECORDS_UNREADABLE", plant


# Phase 85 plan 10 (CDFIX-02; CR85-WR-04, R85-E3, D85-08): each plant pins its own detail, shown
# by the review's merged-check mutant, in memory (D85-10).


def test_the_missing_key_details_are_load_bearing(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    control_plant = "terminal_no_manifest_sha256"
    assert set(EXPECTED_MISSING_KEY_DETAIL) == set(MISSING_KEY_PLANTS)
    sources = _source_strings()
    assert all(detail in sources for detail in EXPECTED_MISSING_KEY_DETAIL.values())
    original = read_model._records_shape_problem

    def merged(*arguments: object) -> str | None:
        if original(*arguments) is None:
            return None
        return EXPECTED_MISSING_KEY_DETAIL[control_plant]

    monkeypatch.setattr(read_model, "_records_shape_problem", merged)
    survived: list[str] = []
    control_raised = True
    for plant in MISSING_KEY_PLANTS:
        try:
            test_a_missing_run_record_key_refuses_with_a_code(plain, plant)
        except AssertionError:
            continue
        survived.append(plant)
        if plant == control_plant:
            control_raised = False
    monkeypatch.undo()
    assert not control_raised, control_plant
    assert survived == [control_plant], f"mutant survives: {survived}"
    for plant in MISSING_KEY_PLANTS:
        test_a_missing_run_record_key_refuses_with_a_code(plain, plant)


# Phase 87 plan 02 (RCKEY-01; D87-01, 87-REVIEW WR-01): a row-level key missing from the last row
# or control only, row 0 intact, refuses with its own detail; a row-0-only mutant of each of the
# eight row checks, swapped in memory, is killed by its last-row plant.

LAST_ROW_ACCOUNTING_KEYS: Final[dict[str, str]] = {
    "accounting_row_no_control_id": "control_id",
    **MISSING_ACCOUNTING_ROW_KEYS,
}
LAST_ROW_PACKAGE_CONTROL_KEYS: Final[dict[str, str]] = {
    "package_control_no_control_id": "control_id",
    **MISSING_PACKAGE_CONTROL_KEYS,
}
LAST_ROW_PLANTS: Final[tuple[str, ...]] = (
    *LAST_ROW_ACCOUNTING_KEYS,
    *LAST_ROW_PACKAGE_CONTROL_KEYS,
)


def _last_row_plant(records: runs.RunRecords, plant: str) -> runs.RunRecords:
    """One row-level key removed from the last row or control only, row 0 intact, in memory."""
    if plant in LAST_ROW_ACCOUNTING_KEYS:
        key = LAST_ROW_ACCOUNTING_KEYS[plant]
        terminal = json.loads(records.terminal)
        planted = copy.deepcopy(terminal)
        rows = planted["control_accounting"]
        assert len(rows) > 1, (plant, len(rows))
        del rows[-1][key]
        assert key in rows[0], plant
        assert planted != terminal, plant
        return records._replace(terminal=_dumps(planted))
    key = LAST_ROW_PACKAGE_CONTROL_KEYS[plant]
    package = _package(records)
    planted_package = copy.deepcopy(package)
    controls = planted_package["controls"]
    assert len(controls) > 1, (plant, len(controls))
    del controls[-1][key]
    assert key in controls[0], plant
    assert planted_package != package, plant
    return _rebound(records, package=planted_package)


def _row_zero_only(original, plant: str):
    """The shape check with the plant's own row check reading row 0 only; the rest unchanged."""
    accounting = plant in LAST_ROW_ACCOUNTING_KEYS
    key = (LAST_ROW_ACCOUNTING_KEYS if accounting else LAST_ROW_PACKAGE_CONTROL_KEYS)[plant]

    def mutant(package, manifest, terminal, events, fixture):
        if accounting:
            terminal = copy.deepcopy(terminal)
            for row in terminal["control_accounting"][1:]:
                row.setdefault(key, None)
        else:
            package = copy.deepcopy(package)
            for control in package["controls"][1:]:
                control.setdefault(key, None)
        return original(package, manifest, terminal, events, fixture)

    return mutant


@pytest.mark.parametrize("plant", LAST_ROW_PLANTS)
def test_a_key_missing_from_the_last_row_refuses_with_a_code(
    plain: runs.RunRecords, plant: str
) -> None:
    raised = _raised_by(_build, _last_row_plant(plain, plant))
    assert type(raised) is read_model.ReadModelRefused, (plant, repr(raised))
    assert raised.code == "READ_RECORDS_UNREADABLE", plant
    assert str(raised) == UNREADABLE_PREFIX + EXPECTED_MISSING_KEY_DETAIL[plant], str(raised)


def test_the_every_row_checks_are_load_bearing(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert len(LAST_ROW_PLANTS) == 8
    assert set(LAST_ROW_PLANTS) <= set(MISSING_KEY_PLANTS)
    original = read_model._records_shape_problem
    for plant in LAST_ROW_PLANTS:
        records = _last_row_plant(plain, plant)
        monkeypatch.setattr(read_model, "_records_shape_problem", _row_zero_only(original, plant))
        test_a_missing_run_record_key_refuses_with_a_code(plain, plant)
        mutated = _raised_by(_build, records)
        monkeypatch.undo()
        assert type(mutated) is KeyError, (plant, repr(mutated))
        key = {**LAST_ROW_ACCOUNTING_KEYS, **LAST_ROW_PACKAGE_CONTROL_KEYS}[plant]
        assert mutated.args == (key,), (plant, repr(mutated))
        test_a_key_missing_from_the_last_row_refuses_with_a_code(plain, plant)
    assert read_model._records_shape_problem is original


def test_the_deep_consumption_guard_is_load_bearing(
    retained_replay: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    reference = _build(retained_replay, consumption=b"not json")["run"]["run_label"]

    def value_error_only(consumption: bytes | None) -> object:
        if consumption is None:
            return None
        try:
            return json.loads(consumption)
        except ValueError:
            return consumption

    monkeypatch.setattr(read_model, "_parse_consumption", value_error_only)
    assert _outcome(_build, retained_replay, consumption=DEEP_CONSUMPTION) == "RecursionError"
    monkeypatch.undo()
    restored = _outcome(_build, retained_replay, consumption=DEEP_CONSUMPTION)
    assert isinstance(restored, dict), restored
    assert restored["run"]["run_label"] == reference


def test_the_unreadable_rules_are_load_bearing(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    def plain_loads(data: bytes) -> object:
        return json.loads(data)

    def no_shape_problem(*arguments: object) -> None:
        return None

    def indexed_outcome(output: dict) -> object:
        return output["control_result"]["outcome"]

    legs = (
        ("_loads", plain_loads, "bad_json_byte", ValueError),
        ("_records_shape_problem", no_shape_problem, "provenance_null", AttributeError),
        ("_package_outcome", indexed_outcome, "control_result_dict", KeyError),
    )
    for name, stand_in, plant, expected in legs:
        records, overrides = _unreadable_plant(plain, plant)
        monkeypatch.setattr(read_model, name, stand_in)
        disarmed = _raised_by(_build, records, **overrides)
        assert not isinstance(disarmed, read_model.ReadModelRefused), (name, repr(disarmed))
        assert isinstance(disarmed, expected), (name, repr(disarmed))
        monkeypatch.undo()
        restored = _raised_by(_build, records, **overrides)
        assert type(restored) is read_model.ReadModelRefused, (name, repr(restored))
        assert restored.code == "READ_RECORDS_UNREADABLE", name


def test_a_null_or_repeated_condition_code_is_refused_before_lookup(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    seen: list[tuple[str, object]] = []
    original_qualifier = read_model._category_qualifier
    original_resolve = read_model._resolve_condition_codes

    def qualifier_recorder(outcome: str, codes: list | None, gap_reason: object) -> object:
        seen.append(("qualifier", copy.deepcopy(codes)))
        return original_qualifier(outcome, codes, gap_reason)

    def resolve_recorder(table: dict, outcome: str, codes: list | None) -> None:
        seen.append(("resolve", copy.deepcopy(codes)))
        return original_resolve(table, outcome, codes)

    monkeypatch.setattr(read_model, "_category_qualifier", qualifier_recorder)
    monkeypatch.setattr(read_model, "_resolve_condition_codes", resolve_recorder)
    for codes in CONDITION_CODE_PLANTS:
        records = _with_result(plain, "EMS-CTRL-009", "PASS", codes)
        seen.clear()
        raised = _raised_by(_build, records)
        assert type(raised) is read_model.ReadModelRefused, (codes, repr(raised))
        assert raised.code == "READ_RECORDS_UNREADABLE", codes
        assert all(received != codes for _, received in seen), (codes, seen)

    # Positive control: EMS-CTRL-009 of the unplanted run carries ["CRITERION_MATCHED"].
    seen.clear()
    row = _row(_build(plain), "EMS-CTRL-009")
    assert row["condition_codes"] == ["CRITERION_MATCHED"]
    assert ("qualifier", ["CRITERION_MATCHED"]) in seen
    assert ("resolve", ["CRITERION_MATCHED"]) in seen
    assert read_model._CONDITION_CODE_PATTERN == run_service_terminal.CONDITION_CODE_PATTERN


def test_the_condition_code_shape_rule_is_load_bearing(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    codes = ["CRITERION_MATCHED", "CRITERION_MATCHED"]
    repeated = _with_result(plain, "EMS-CTRL-009", "PASS", codes)
    assert _code_of(_build, repeated) == "READ_RECORDS_UNREADABLE"

    def no_problem(codes: object) -> None:
        return None

    # Disarmed, the repeat passes every lookup and only the results schema refuses it, later and
    # under another code (measured: READ_OUTPUT_INVALID, not a build).
    monkeypatch.setattr(read_model, "_condition_code_problem", no_problem)
    assert _code_of(_build, repeated) == read_model.READ_OUTPUT_INVALID
    monkeypatch.undo()
    assert _code_of(_build, repeated) == "READ_RECORDS_UNREADABLE"


# ---------------------------------------------------------------------------------------------
# Phase 81 plan 01 Task 2: IN-03 private overrides (D81-07), IN-04 a retained set for a run that
# did not seal is refused READ_RECORDS_NOT_BOUND (D81-02), GI-07(b) the shadowed code documented.
# ---------------------------------------------------------------------------------------------

BASE_BUILD_RESULTS_DOC: Final[str] = (
    "The canonical results of one run, schema-validated (D5READ-01, D5READ-02, D76-08)."
)
SHADOW_NOTE_CODES: Final[tuple[str, ...]] = ("READ_RECORDS_NOT_BOUND", "ORIGIN_FIXTURE_NOT_BOUND")


def override_problems(names: list[str]) -> list[str]:
    """One line per public `table` or `schema` override among `names`."""
    return [f"public override {name}" for name in names if name in ("table", "schema")]


def shadow_note_problems(doc: str | None) -> list[str]:
    """One line per NOT_BOUND code the docstring omits, and one when it never says shadow."""
    text = doc or ""
    problems = [f"{code} is not named" for code in SHADOW_NOTE_CODES if code not in text]
    if "shadow" not in text:
        problems.append("the word shadow is absent")
    return problems


def test_the_overrides_are_private_or_checked() -> None:
    parameters = inspect.signature(read_model.build_results).parameters
    assert "table" not in parameters
    assert "schema" not in parameters
    for name in ("_table", "_schema"):
        assert parameters[name].kind is inspect.Parameter.KEYWORD_ONLY, name
        assert parameters[name].default is None, name
    names = list(parameters)
    assert override_problems(names) == []
    assert override_problems([*names, "table"]) == ["public override table"]


def test_a_retained_set_for_a_non_sealed_run_is_refused(
    failed: runs.RunRecords, blocked: runs.RunRecords, retained_replay: runs.RunRecords
) -> None:
    assert retained_replay.retained is not None
    for records in (failed, blocked):
        assert records.retained is None
        assert _build(records)["controls"]
        with pytest.raises(read_model.ReadModelRefused) as raised:
            _build(records, retained_set=retained_replay.retained)
        assert raised.value.code == read_model.READ_RECORDS_NOT_BOUND
        message = str(raised.value)
        assert "\\" not in message, message
        assert ":/" not in message, message


def test_the_non_sealed_retained_set_rule_is_load_bearing(
    failed: runs.RunRecords, retained_replay: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    def always_bound(terminal_state: str, retained_set: object) -> bool:
        return True

    monkeypatch.setattr(read_model, "_retained_set_bound", always_bound)
    disarmed = _build(failed, retained_set=retained_replay.retained)
    assert disarmed["run"]["terminal_state"] == "FAILED"
    monkeypatch.undo()
    code = _code_of(_build, failed, retained_set=retained_replay.retained)
    assert code == read_model.READ_RECORDS_NOT_BOUND


def test_build_results_documents_the_shadowed_not_bound_code() -> None:
    assert shadow_note_problems(read_model.build_results.__doc__) == []
    assert shadow_note_problems(BASE_BUILD_RESULTS_DOC) == [
        "READ_RECORDS_NOT_BOUND is not named",
        "ORIGIN_FIXTURE_NOT_BOUND is not named",
        "the word shadow is absent",
    ]


# ---------------------------------------------------------------------------------------------
# Phase 83 plan 03 Task 1: R83-01 (CR81-WR-01) a deeply nested record is refused unreadable, and
# R83-02 (CR81-WR-02) a corrupt packaged schema is not blamed on the run records (D83-03).
# ---------------------------------------------------------------------------------------------


def test_a_deeply_nested_run_record_is_refused_unreadable(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    deep = plain._replace(terminal=b"[" * 200000)
    raised = _raised_by(_build, deep)
    assert type(raised) is read_model.ReadModelRefused, repr(raised)
    assert raised.code == "READ_RECORDS_UNREADABLE", repr(raised)
    message = str(raised)
    assert message.startswith(UNREADABLE_PREFIX), message
    assert message[len(UNREADABLE_PREFIX) :] in _source_strings(), message

    def plain_loads(data: bytes) -> object:
        return json.loads(data)

    monkeypatch.setattr(read_model, "_loads", plain_loads)
    assert isinstance(_raised_by(_build, deep), RecursionError)
    monkeypatch.undo()
    assert _code_of(_build, deep) == "READ_RECORDS_UNREADABLE"


def test_a_corrupt_packaged_schema_is_not_reported_as_a_run_record(
    plain: runs.RunRecords, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    corrupt = tmp_path / "corrupt.schema.json"
    corrupt.write_bytes(b"not json")
    monkeypatch.setattr(read_model, "SCHEMA_PATH", corrupt)
    raised = _raised_by(_build, plain)
    blamed = isinstance(raised, read_model.ReadModelRefused) and (
        raised.code == "READ_RECORDS_UNREADABLE"
    )
    assert not blamed, repr(raised)
    assert isinstance(raised, ValueError), repr(raised)
    assert not isinstance(raised, read_model.ReadModelRefused), repr(raised)
    monkeypatch.undo()
    controls = _build(plain)["controls"]
    assert isinstance(controls, list) and controls


# ---------------------------------------------------------------------------------------------
# Phase 83 plan 03 Task 2: R83-03 (CR81-WR-03) the condition-code shape rule refuses before any
# lookup on the branches that have no downstream net; the repeat branch has the schema's net.
# ---------------------------------------------------------------------------------------------

NO_NET_CONDITION_CODE_PLANTS: Final[tuple[list, ...]] = (
    ["CRITERION_MATCHED", 7],
    ["CRITERION_MATCHED", "criterion_matched"],
)


def _lookup_saw_the_codes(seen: list[tuple[str, object]], codes: list) -> bool:
    """True when a recorded lookup received exactly these codes."""
    return any(received == codes for _, received in seen)


def test_the_condition_code_shape_rule_refuses_before_any_lookup_on_each_branch(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    seen: list[tuple[str, object]] = []
    original_qualifier = read_model._category_qualifier
    original_resolve = read_model._resolve_condition_codes

    def qualifier_recorder(outcome: str, codes: list | None, gap_reason: object) -> object:
        seen.append(("qualifier", copy.deepcopy(codes)))
        return original_qualifier(outcome, codes, gap_reason)

    def resolve_recorder(table: dict, outcome: str, codes: list | None) -> None:
        seen.append(("resolve", copy.deepcopy(codes)))
        return original_resolve(table, outcome, codes)

    def repeat_only(codes: object) -> str | None:
        if isinstance(codes, list) and len(codes) != len(set(map(repr, codes))):
            return "a condition code is repeated"
        return None

    monkeypatch.setattr(read_model, "_category_qualifier", qualifier_recorder)
    monkeypatch.setattr(read_model, "_resolve_condition_codes", resolve_recorder)
    planted = [
        _with_result(plain, "EMS-CTRL-009", "PASS", codes) for codes in NO_NET_CONDITION_CODE_PLANTS
    ]
    for codes, records in zip(NO_NET_CONDITION_CODE_PLANTS, planted, strict=True):
        seen.clear()
        raised = _raised_by(_build, records)
        assert not _lookup_saw_the_codes(seen, codes), (codes, seen, repr(raised))
        assert type(raised) is read_model.ReadModelRefused, (codes, repr(raised))
        assert raised.code == "READ_RECORDS_UNREADABLE", codes

    # Disarm leg, in memory: a repeat-only rule lets each plant reach the lookups.
    with pytest.MonkeyPatch.context() as mutant:
        mutant.setattr(read_model, "_condition_code_problem", repeat_only)
        for codes, records in zip(NO_NET_CONDITION_CODE_PLANTS, planted, strict=True):
            seen.clear()
            _raised_by(_build, records)
            assert _lookup_saw_the_codes(seen, codes), (codes, seen)

    # Restore leg: the mutant is gone, the rule refuses before the lookups again.
    for codes, records in zip(NO_NET_CONDITION_CODE_PLANTS, planted, strict=True):
        seen.clear()
        assert _code_of(_build, records) == "READ_RECORDS_UNREADABLE"
        assert not _lookup_saw_the_codes(seen, codes), (codes, seen)


# ---------------------------------------------------------------------------------------------
# Phase 92 plan 03 (D92-09, AUD80-6): the RCKEY-02 Carried list is pinned, not fixed. The rows
# are 87-01-SUMMARY.md section Carried (the eight uncoded read-model KeyError sites) plus the
# D87-06 wrong-typed values. Row 9 is pinned as measured (92-03 probe): only a wrong-typed
# `evaluator_output` or `cited_records` escapes uncoded; the other nine residue keys wrong-typed
# are coded. Row 8's key text carries the run id, filled in from the plain run's manifest. A
# fixed row returns a value or a coded refusal and turns the parametrised test red; the list must
# then be updated deliberately. demo5_read_model.py, demo5_labels.py and demo5_report.py are not
# changed for this item (D92-09).
# ---------------------------------------------------------------------------------------------

RCKEY02_CARRIED: Final[tuple[tuple[str, str, str], ...]] = (
    ("evaluator_output_no_control_result", "KeyError", "control_result"),
    ("evaluator_output_no_unresolved_condition", "KeyError", "unresolved_condition"),
    ("evaluator_output_no_mismatch_detail", "KeyError", "mismatch_detail"),
    ("evaluator_output_no_input_problem", "KeyError", "input_problem"),
    ("evaluator_output_no_applicability_source", "KeyError", "applicability_source"),
    ("first_event_no_entered_state", "KeyError", "entered_state"),
    ("cited_record_no_evidence_record_id", "KeyError", "evidence_record_id"),
    ("run_inputs_no_manifest", "KeyError", "runs/{run_id}/manifest.json"),
    ("run_inputs_no_terminal", "KeyError", "runs/{run_id}/terminal.json"),
    ("evaluator_output_is_a_number", "TypeError", ""),
    ("evaluator_output_is_a_list", "TypeError", ""),
    ("evaluator_output_is_an_object_without_its_keys", "KeyError", "control_result"),
    ("cited_records_is_a_number", "TypeError", ""),
    ("cited_records_is_a_list_of_numbers", "TypeError", ""),
    ("cited_records_is_an_object", "TypeError", ""),
)
RCKEY02_WRONG_TYPED: Final[dict[str, tuple[str, object]]] = {
    "evaluator_output_is_a_number": ("evaluator_output", 5),
    "evaluator_output_is_a_list": ("evaluator_output", [1]),
    "evaluator_output_is_an_object_without_its_keys": ("evaluator_output", {"a": 1}),
    "cited_records_is_a_number": ("cited_records", 5),
    "cited_records_is_a_list_of_numbers": ("cited_records", [1]),
    "cited_records_is_an_object": ("cited_records", {"a": 1}),
}
# The deletion sweep's raw outcomes as (record kind, key), measured by the 92-03 probe over the
# plain run: 417 single-key deletions, 135 raw KeyError (21 controls x 5 evaluator_output keys,
# 24 cited records, 6 non-last events), 64 unread keys (a value), the rest coded. A new uncoded
# read grows the set or the count; a fix shrinks them; both fail.
RCKEY02_SWEEP_RAW: Final[frozenset[tuple[str, str]]] = frozenset(
    {
        ("evaluator_output", "control_result"),
        ("evaluator_output", "unresolved_condition"),
        ("evaluator_output", "mismatch_detail"),
        ("evaluator_output", "input_problem"),
        ("evaluator_output", "applicability_source"),
        ("cited_record", "evidence_record_id"),
        ("event", "entered_state"),
    }
)
RCKEY02_SWEEP_RAW_DELETIONS: Final[int] = 135
_RCKEY02_CODED: Final[tuple[type[Exception], ...]] = (
    read_model.ReadModelRefused,
    labels.LabelRefused,
    citations.CitationRefused,
    report.ReportRefused,
    semantics.UnknownToken,
)


def _with_package_change(records: runs.RunRecords, change) -> runs.RunRecords:
    package = _package(records)
    planted = copy.deepcopy(package)
    change(planted)
    assert planted != package
    return _rebound(records, package=planted)


def _without_event_key(records: runs.RunRecords, index: int, key: str) -> runs.RunRecords:
    events = sorted(records.events)
    name, data = events[index]
    event = json.loads(data)
    del event[key]
    events[index] = (name, _dumps(event))
    return records._replace(events=tuple(events))


def _run_store_map(records: runs.RunRecords, *, omit: str) -> dict[str, bytes]:
    run_id = json.loads(records.manifest)["run_id"]
    by_name = {
        "manifest.json": records.manifest,
        "terminal.json": records.terminal,
        "package.json": records.package,
    }
    return {
        citations.store_citation(run_id, name).split("#", 1)[0]: data
        for name, data in by_name.items()
        if name != omit and data is not None
    }


def _rckey02_plant(records: runs.RunRecords, label: str):
    """The call and its argument for the plant of `label` (D92-09)."""
    if label.startswith("run_inputs_no_"):
        omitted = label[len("run_inputs_no_") :] + ".json"
        return report.run_inputs, _run_store_map(records, omit=omitted)
    if label == "first_event_no_entered_state":
        return _build, _without_event_key(records, 0, "entered_state")
    if label.startswith("evaluator_output_no_"):
        key = label[len("evaluator_output_no_") :]
        return _build, _with_package_change(
            records, lambda package: package["controls"][0]["evaluator_output"].pop(key)
        )
    if label == "cited_record_no_evidence_record_id":
        return _build, _with_package_change(
            records,
            lambda package: package["controls"][0]["cited_records"][0].pop("evidence_record_id"),
        )
    key, value = RCKEY02_WRONG_TYPED[label]
    return _build, _with_package_change(
        records, lambda package: package["controls"][0].__setitem__(key, value)
    )


def _rckey02_outcome(records: runs.RunRecords, label: str):
    """The plant of `label` called through `_outcome`: a value or the raised class name."""
    call, argument = _rckey02_plant(records, label)
    return _outcome(call, argument)


def _assert_rckey02_carried(records: runs.RunRecords, label: str) -> None:
    """Row `label` of RCKEY02_CARRIED still escapes with its pinned class and key."""
    _label, expected_class, expected_key = next(row for row in RCKEY02_CARRIED if row[0] == label)
    outcome = _rckey02_outcome(records, label)
    assert outcome == expected_class, (label, outcome)
    if expected_class == "KeyError":
        run_id = json.loads(records.manifest)["run_id"]
        call, argument = _rckey02_plant(records, label)
        raised = _raised_by(call, argument)
        assert type(raised) is KeyError, (label, repr(raised))
        assert raised.args == (expected_key.format(run_id=run_id),), (label, raised.args)


def _sweep_deletions(records: runs.RunRecords):
    """Each single-key deletion of the plain run's records: (record kind, key, planted records)."""
    terminal = json.loads(records.terminal)
    package = _package(records)
    manifest = json.loads(records.manifest)

    def terminal_without(change) -> runs.RunRecords:
        planted = copy.deepcopy(terminal)
        change(planted)
        return records._replace(terminal=_dumps(planted))

    for key in list(terminal):
        yield "terminal", key, terminal_without(lambda planted, k=key: planted.pop(k))
    for index, row in enumerate(terminal["control_accounting"]):
        for key in list(row):
            yield "accounting_row", key, terminal_without(
                lambda planted, i=index, k=key: planted["control_accounting"][i].pop(k)
            )
    for key in list(package):
        yield "package", key, _with_package_change(records, lambda p, k=key: p.pop(k))
    for index, control in enumerate(package["controls"]):
        for key in list(control):
            yield "package_control", key, _with_package_change(
                records, lambda p, i=index, k=key: p["controls"][i].pop(k)
            )
        for key in list(control["evaluator_output"]):
            yield "evaluator_output", key, _with_package_change(
                records, lambda p, i=index, k=key: p["controls"][i]["evaluator_output"].pop(k)
            )
        for cited_index, cited in enumerate(control["cited_records"]):
            for key in list(cited):
                yield "cited_record", key, _with_package_change(
                    records,
                    lambda p, i=index, c=cited_index, k=key: (
                        p["controls"][i]["cited_records"][c].pop(k)
                    ),
                )
    for key in list(manifest):
        planted_manifest = copy.deepcopy(manifest)
        del planted_manifest[key]
        yield "manifest", key, _rebound(records, manifest=planted_manifest)
    for index, (_name, data) in enumerate(sorted(records.events)):
        for key in list(json.loads(data)):
            yield "event", key, _without_event_key(records, index, key)


def _rckey02_sweep_raw(records: runs.RunRecords) -> tuple[frozenset[tuple[str, str]], int]:
    """The (record kind, key) pairs whose deletion escapes uncoded, and the raw deletion count."""
    raw: set[tuple[str, str]] = set()
    count = 0
    for kind, key, planted in _sweep_deletions(records):
        try:
            _build(planted)
        except _RCKEY02_CODED:
            continue
        except Exception:  # noqa: BLE001 -- any uncoded class is a raw outcome
            raw.add((kind, key))
            count += 1
    return frozenset(raw), count


def _assert_rckey02_sweep(records: runs.RunRecords) -> None:
    raw, count = _rckey02_sweep_raw(records)
    assert raw == RCKEY02_SWEEP_RAW, sorted(raw ^ RCKEY02_SWEEP_RAW)
    assert count == RCKEY02_SWEEP_RAW_DELETIONS, count


@pytest.mark.parametrize("label", [row[0] for row in RCKEY02_CARRIED])
def test_the_rckey02_carried_sites_still_escape_uncoded(
    plain: runs.RunRecords, label: str
) -> None:
    assert isinstance(_build(plain), dict)
    _assert_rckey02_carried(plain, label)


def test_the_rckey02_wrong_typed_keys_beyond_the_two_are_coded(plain: runs.RunRecords) -> None:
    """Row 9 as measured: the other nine residue keys wrong-typed give a coded refusal."""
    terminal_keys = ("reason_code", "stopped_at", "cause_code", "known_limitations")
    row_keys = ("accounting_state", "outcome", "unresolved_condition", "reason_code")
    for value in (5, [1], {"a": 1}):
        plants = []
        for key in terminal_keys:
            terminal = json.loads(plain.terminal)
            terminal[key] = value
            plants.append((f"terminal {key}", plain._replace(terminal=_dumps(terminal))))
        for key in row_keys:
            terminal = json.loads(plain.terminal)
            terminal["control_accounting"][0][key] = value
            plants.append((f"accounting row {key}", plain._replace(terminal=_dumps(terminal))))
        plants.append(
            (
                "package fixture_statement",
                _with_package_change(
                    plain, lambda package, v=value: package.__setitem__("fixture_statement", v)
                ),
            )
        )
        for name, planted in plants:
            raised = _raised_by(_build, planted)
            assert isinstance(raised, _RCKEY02_CODED), (name, value, repr(raised))


def test_every_unguarded_key_deletion_is_coded_or_pinned(plain: runs.RunRecords) -> None:
    assert isinstance(_build(plain), dict)
    _assert_rckey02_sweep(plain)


def test_the_rckey02_pins_are_load_bearing(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    row_one = RCKEY02_CARRIED[0][0]
    original_outcome = read_model._package_outcome

    def fixed_package_outcome(output: dict) -> object:
        try:
            return original_outcome(output)
        except KeyError:
            raise read_model.ReadModelRefused(
                read_model.READ_RECORDS_UNREADABLE, "fixed in memory"
            ) from None

    monkeypatch.setattr(read_model, "_package_outcome", fixed_package_outcome)
    assert _rckey02_outcome(plain, row_one) == "ReadModelRefused"
    with pytest.raises(AssertionError):
        _assert_rckey02_carried(plain, row_one)
    monkeypatch.undo()
    _assert_rckey02_carried(plain, row_one)

    original_build = read_model.build_results

    def new_raw_site(**arguments: object) -> dict:
        terminal = arguments["terminal"]
        assert isinstance(terminal, bytes)
        if "sealed_at_utc" not in json.loads(terminal):
            raise KeyError("sealed_at_utc")
        return original_build(**arguments)

    assert ("terminal", "sealed_at_utc") not in RCKEY02_SWEEP_RAW
    monkeypatch.setattr(read_model, "build_results", new_raw_site)
    raw, _count = _rckey02_sweep_raw(plain)
    assert ("terminal", "sealed_at_utc") in raw
    with pytest.raises(AssertionError):
        _assert_rckey02_sweep(plain)
    monkeypatch.undo()
    _assert_rckey02_sweep(plain)
