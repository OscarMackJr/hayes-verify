"""Phase 36 plan 02: the three demo3 modules keep their surface and the exemption is earned.

* The comparison and collector modules assign no outcome by the routing sweep's own rule; the
  evaluators module is the only one that does. The earning test, defined at the end of this file,
  proves every outcome it emits is the chain's single stop outcome under a declared code, or the
  verdict mapping's answer for the verdict the pure comparison returned.
* Every table the modules restate equals its source: the approved profile, the design record, the
  Phase 35 orchestrator, the Phase 21 vocabulary, the resolver's tokens and the test helpers.
* Verify before use (R36-P1): bytes that failed a Phase 35 digest or record check reach neither
  `json.loads` nor `decode`, and the control's observed fact is None.

Nothing here is a developer ruling, and no value here is a proposal for the D36-01 checkpoint.
"""

from __future__ import annotations

import ast
import collections
import copy
import importlib.util
import json
import re
from pathlib import Path

import demo3_applicability_seam as seam
import demo3_fixture_content as fx
import demo3_synthetic_criteria as sc
import pytest
import test_aa4_launcher_purity as purity
from test_demo1a_profile_boundaries import _assigns_an_outcome

import hayes_verify.demo1a_applicability_resolution as resolution
import hayes_verify.demo1a_contracts as contracts
import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo3_comparison_kinds as kinds
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC = REPO_ROOT / "src" / "hayes_verify"
PROFILE_PATH = REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json"
MODULE_NAMES = ("demo3_comparison_kinds", "demo3_control_collectors", "demo3_control_evaluators")
MODULES = {
    "demo3_comparison_kinds": kinds,
    "demo3_control_collectors": collectors,
    "demo3_control_evaluators": evaluators,
}
EXPECTED_TOPS = {
    "demo3_comparison_kinds": {"__future__", "json", "typing"},
    "demo3_control_collectors": {"__future__", "hashlib", "json", "typing"},
    "demo3_control_evaluators": {"__future__", "typing", "hayes_verify"},
}
TOPS_UNION = {"__future__", "hashlib", "hayes_verify", "json", "typing"}
EXPECTED_QUALITY_CODES = (
    "EVIDENCE_UNSUPPORTED",
    "EVIDENCE_TAMPERED",
    "EVIDENCE_MISSING",
    "EVIDENCE_CONFLICTING",
    "EVIDENCE_MALFORMED",
    "EVIDENCE_INSUFFICIENT",
)
EXPECTED_APPLICABILITY_CODES = (
    "APPLICABILITY_RECORD_ABSENT",
    "APPLICABILITY_RECORD_MALFORMED",
    "APPLICABILITY_SOURCE_UNSTAMPED",
    "EVALUATOR_NOT_INVOKED",
)
EXPECTED_CRITERION_CODES = (
    "RECORDED_REASON",
    "CRITERIA_MALFORMED",
    "CRITERION_NOT_ADMITTED",
    "CRITERION_NOT_DEVELOPER_RULED",
    "THRESHOLD_NOT_DEVELOPER_RULED",
    "PATTERN_NOT_DEVELOPER_RULED",
    "READING_NOT_DEVELOPER_RULED",
)
TOKEN_SHAPE = re.compile(r"[A-Z][A-Z0-9_]+")
# STOP_OUTCOME names the chain's one stop outcome. The RESOLVER_ constants restate the resolver's
# own tokens and are pinned to their source by a different test, not by equality with their name.
NAME_EXCEPTIONS = frozenset({"STOP_OUTCOME"})
NAME_EXCEPTION_PREFIX = "RESOLVER_"


def _source_of(name: str) -> str:
    return (SRC / f"{name}.py").read_bytes().decode("utf-8")


def _design_rows() -> tuple[dict, ...]:
    return tuple(fx.DESIGN_ROWS)


# ---------------------------------------------------------------------------------------------
# Import tops, outcome-freedom, restated tables
# ---------------------------------------------------------------------------------------------


def _direct_tops(source: str) -> set[str]:
    tops: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            tops.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            tops.add(node.module.split(".")[0])
    return tops


def _import_problems(path: Path, module_name: str, expected_tops: set[str]) -> list[str]:
    """Problems of one module: its direct import tops differ from the pre-registered set, its
    first-party closure reaches a top outside the union, or it has a dynamic or I/O call site."""
    problems: list[str] = []
    direct = _direct_tops(path.read_bytes().decode("utf-8"))
    if direct != expected_tops:
        problems.append(f"{module_name}: direct import tops {sorted(direct)}")
    tops, dynamic = purity.import_closure(path, module_name)
    if not tops <= TOPS_UNION:
        outside = sorted(tops - TOPS_UNION)
        problems.append(f"{module_name}: closure tops outside the union {outside}")
    if dynamic:
        problems.append(f"{module_name}: dynamic or I/O call sites {dynamic}")
    return problems


def test_the_three_modules_import_only_their_pre_registered_tops(tmp_path: Path) -> None:
    for name in MODULE_NAMES:
        problems = _import_problems(SRC / f"{name}.py", f"hayes_verify.{name}", EXPECTED_TOPS[name])
        assert problems == [], problems
    assert purity.import_closure(
        SRC / "demo3_control_evaluators.py", "hayes_verify.demo3_control_evaluators"
    )[0] == {"__future__", "typing", "hayes_verify", "json", "hashlib"}
    planted = tmp_path / "planted_module.py"
    planted.write_bytes(
        ("from __future__ import annotations\n\nimport json\n" + "im" + "port socket\n").encode()
    )
    reported = _import_problems(planted, "planted.planted_module", {"__future__", "json"})
    assert reported, "a planted extra import must be reported"
    assert any("socket" in problem for problem in reported), reported


def _assigners(sources: dict[str, str]) -> list[str]:
    return sorted(name for name, source in sources.items() if _assigns_an_outcome(source))


def test_the_comparison_and_collector_modules_assign_no_outcome(tmp_path: Path) -> None:
    outcome_free = ("demo3_comparison_kinds", "demo3_control_collectors")
    two = {name: _source_of(name) for name in outcome_free}
    assert _assigners(two) == []
    assert _assigns_an_outcome(_source_of("demo3_control_evaluators")) is True
    outcome = contracts.CONTROL_OUTCOMES[0]
    copy_path = tmp_path / "planted_collectors.py"
    planted_text = two["demo3_control_collectors"] + f"\n_PLANTED = {outcome!r}\n"
    copy_path.write_bytes(planted_text.encode("utf-8"))
    planted = {"planted_collectors": copy_path.read_bytes().decode("utf-8")}
    assert _assigners(planted) == ["planted_collectors"]
    for name in ("CONTROL_OUTCOMES", "RESOLVED_OUTCOMES", "UNRESOLVED_OUTCOMES"):
        for source in two.values():
            assert name not in source


def test_the_binding_table_equals_the_approved_profile() -> None:
    profile = json.loads(PROFILE_PATH.read_bytes().decode("utf-8"))
    triples = tuple(
        (control["control_id"], control["collector_id"], control["evaluator_id"])
        for control in profile["controls"]
    )
    assert collectors.CONTROL_BINDINGS == triples
    assert len(triples) == collectors.APPROVED_PROFILE_CONTROL_COUNT == 21
    assert tuple(row["control_id"] for row in _design_rows()) == tuple(t[0] for t in triples)
    for control_id, collector_id, evaluator_id in triples:
        suffix = control_id.lower().replace("-", "_")
        assert collector_id == f"hayes.collector.{suffix}"
        assert evaluator_id == f"hayes.evaluator.{suffix}"
        assert callable(getattr(collectors, f"collector_{suffix}"))
        assert callable(getattr(evaluators, f"evaluator_{suffix}"))


def test_the_binding_cardinality_guard_raises_on_a_short_and_a_long_table(tmp_path: Path) -> None:
    table = collectors.CONTROL_BINDINGS
    collectors._require_binding_cardinality("CONTROL_BINDINGS", table, 21)
    with pytest.raises(collectors.ControlBindingCardinalityError):
        collectors._require_binding_cardinality("CONTROL_BINDINGS", table[:-1], 21)
    with pytest.raises(collectors.ControlBindingCardinalityError):
        collectors._require_binding_cardinality("CONTROL_BINDINGS", table + (table[0],), 21)
    assert issubclass(collectors.ControlBindingCardinalityError, ValueError)
    source = _source_of("demo3_control_collectors")
    last_row = (
        '    ("EMS-CTRL-079", "hayes.collector.ems_ctrl_079",'
        ' "hayes.evaluator.ems_ctrl_079"),\n'
    )
    assert source.count(last_row) == 1
    planted = tmp_path / "planted_short_table.py"
    planted.write_bytes(source.replace(last_row, "").encode("utf-8"))
    spec = importlib.util.spec_from_file_location("planted_short_table", planted)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    with pytest.raises(ValueError) as caught:
        spec.loader.exec_module(module)
    assert caught.type.__name__ == "ControlBindingCardinalityError"


def test_the_restated_design_tables_equal_the_design_record() -> None:
    rows = _design_rows()
    assert collectors.CONTROL_CLASS == {row["control_id"]: row["evidence_class"] for row in rows}
    assert collectors.CONTROL_SLOTS == {
        row["control_id"]: tuple((slot["slot_id"], slot["shape_basis"]) for slot in row["slots"])
        for row in rows
    }
    assert sum(len(slots) for slots in collectors.CONTROL_SLOTS.values()) == 24
    assert collectors.READ_DESCRIPTIONS == {
        row["control_id"]: row["observation"]["reads"] for row in rows
    }
    criterion_rows = [row for row in rows if row["proposal"]["kind"] == "CRITERION"]
    assert evaluators.CRITERION_DESIGN == {
        row["control_id"]: (row["proposal"]["comparison_kind"], row["proposal"]["expected"])
        for row in criterion_rows
    }
    assert len(criterion_rows) == 17
    reason_rows = [row for row in rows if row["proposal"]["kind"] == "UNSUPPORTED_REASON"]
    recorded = {row["control_id"]: row["proposal"]["code"] for row in reason_rows}
    assert len(recorded) == 4
    assert {c: r for c, r in evaluators.RECORDED_REASONS.items() if c in recorded} == recorded
    assert set(evaluators.RECORDED_REASONS) == set(recorded) | {"EMS-CTRL-033"}
    assert evaluators.RECORDED_REASONS["EMS-CTRL-033"] == "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"
    slot_ids = {slot for slots in collectors.CONTROL_SLOTS.values() for slot, _shape in slots}
    assert set(collectors._FACT_SLOT.values()) <= slot_ids


def test_the_restated_phase_35_statuses_equal_the_acquisition_modules_own() -> None:
    assert collectors.PHASE_35_STATUSES == acquisition.CLASS_STATUSES
    assert len(set(collectors.PHASE_35_STATUSES)) == 12
    for status in collectors.PHASE_35_STATUSES:
        assert getattr(collectors, status) == status
        assert getattr(acquisition, status) == status
    assert collectors.CONTENT_BEARING_STATUSES == acquisition._RECORD_KEEPING_STATUSES
    classes = (
        collectors.EMS_REPOSITORY_EVIDENCE,
        collectors.EMS_PLATFORM_EVIDENCE,
        collectors.EMS_SERVICE_EVIDENCE,
        collectors.EMS_ORGANIZATIONAL_EVIDENCE,
        collectors.EMS_APPLICATION_EVIDENCE,
        collectors.EMS_EMS_EVIDENCE,
    )
    assert classes == acquisition.SIX_EVIDENCE_SOURCE_CLASSES
    assert collectors.SUPPLIED_CLASSES == acquisition.SUPPLIED_EVIDENCE_SOURCE_CLASSES
    for control_id, evidence_class in collectors.CONTROL_CLASS.items():
        if evidence_class in collectors.SUPPLIED_CLASSES:
            slots = collectors.CONTROL_SLOTS[control_id]
            assert slots[0][0] == acquisition.SUPPLIED_SLOT_ID_BY_CLASS[evidence_class]
            assert slots[0][1] == collectors.NO_REAL_EXEMPLAR


def test_the_restated_outcome_and_resolver_tokens_match_their_sources() -> None:
    assert evaluators.OUTCOME_TOKENS == contracts.CONTROL_OUTCOMES
    assert evaluators.STOP_OUTCOME in contracts.UNRESOLVED_OUTCOMES
    assert (
        evaluators.RESOLVER_APPLICABILITY_UNRESOLVED == resolution.APPLICABILITY_UNRESOLVED
    )
    assert evaluators.RESOLVER_APPLICABLE == resolution.APPLICABLE
    assert evaluators.RESOLVER_RESOLVED_APPLICABLE == resolution.RESOLVED_APPLICABLE
    assert evaluators.RESOLVER_RESOLVED_NOT_APPLICABLE == resolution.RESOLVED_NOT_APPLICABLE


def test_the_seam_marker_and_value_ids_match_the_test_helpers() -> None:
    assert evaluators.EMS_AUTHORITY == seam.EMS_AUTHORITY
    assert evaluators.TEST_ONLY_SEAM == seam.TEST_ONLY_SEAM
    assert evaluators.APPLICABILITY_SOURCES == seam.APPLICABILITY_SOURCES
    assert {c: tuple(v) for c, v in evaluators.REQUIRED_VALUE_IDS.items()} == {
        c: tuple(v) for c, v in sc.REQUIRED_VALUE_IDS.items()
    }
    regime = sc.all_admitted_test_criteria()
    assert tuple(regime) == sc.ASKED_CONTROL_IDS
    for control_id, entry in regime.items():
        design = (entry["comparison_kind"], entry["expected"])
        assert evaluators.CRITERION_DESIGN[control_id] == design
        assert set(entry["ruled_values"]) == set(evaluators.REQUIRED_VALUE_IDS.get(control_id, ()))
        assert evaluators.criterion_availability_code(control_id, entry) is None
    record = seam.seam_applicability_records(["EMS-CTRL-009"])["EMS-CTRL-009"]
    assert evaluators._applicability_stop_of(record) is None
    assert evaluators._applicability_stop_of(dict(record, applicability_source=None)) is not None


# ---------------------------------------------------------------------------------------------
# Constants, chains, bare asserts
# ---------------------------------------------------------------------------------------------


def _constant_problems(module: object) -> list[str]:
    """Public token constants whose value is not their own name."""
    problems: list[str] = []
    for name, value in vars(module).items():
        if name.startswith("_") or name in NAME_EXCEPTIONS or not isinstance(value, str):
            continue
        if name.startswith(NAME_EXCEPTION_PREFIX):
            continue
        if TOKEN_SHAPE.fullmatch(value) and value != name:
            problems.append(f"{module.__name__}.{name} = {value!r}")
    return problems


def test_constants_equal_their_names_and_code_tuples_derive_from_their_chains() -> None:
    for module in MODULES.values():
        assert _constant_problems(module) == []
    assert evaluators.STOP_OUTCOME == "UNSUPPORTED"
    assert evaluators.EVIDENCE_QUALITY_CODES == EXPECTED_QUALITY_CODES
    assert evaluators.EVIDENCE_QUALITY_CODES == tuple(
        code for code, _name in evaluators._EVIDENCE_QUALITY_CHECKS
    )
    assert evaluators.APPLICABILITY_CODES == EXPECTED_APPLICABILITY_CODES
    assert evaluators.APPLICABILITY_CODES == tuple(
        code for code, _name in evaluators._APPLICABILITY_CHECKS
    )
    assert evaluators.CRITERION_CODES == EXPECTED_CRITERION_CODES
    assert evaluators.CRITERION_CODES == tuple(
        code for code, _name in evaluators._CRITERION_CHECKS
    )
    chains = (
        evaluators._APPLICABILITY_CHECKS,
        evaluators._EVIDENCE_QUALITY_CHECKS,
        evaluators._CRITERION_CHECKS,
    )
    for chain in chains:
        for code, predicate_name in chain:
            assert getattr(evaluators, code) == code
            assert callable(getattr(evaluators, predicate_name)), predicate_name
        assert len({code for code, _name in chain}) == len(chain)
    assert len(set(collectors.COLLECTOR_PROBLEMS)) == len(collectors.COLLECTOR_PROBLEMS) == 15
    assert set(collectors.VERIFICATION_PROBLEMS) < set(collectors.COLLECTOR_PROBLEMS)
    assert len(collectors.VERIFICATION_PROBLEMS) == 7
    assert kinds.VERDICTS == ("MATCH", "MISMATCH", "NOT_COMPARABLE")
    assert kinds.COMPARISON_KINDS == tuple(kinds.KIND_FUNCTION_NAMES)
    for function_name in kinds.KIND_FUNCTION_NAMES.values():
        assert callable(getattr(kinds, function_name))


def _assert_lines(source: str) -> list[int]:
    return [node.lineno for node in ast.walk(ast.parse(source)) if isinstance(node, ast.Assert)]


def test_no_phase_36_module_carries_a_bare_assert() -> None:
    for name in MODULE_NAMES:
        assert _assert_lines(_source_of(name)) == [], name
    assert _assert_lines("def planted(x):\n    assert x\n") == [2]


# ---------------------------------------------------------------------------------------------
# R36-P1: verify before use
# ---------------------------------------------------------------------------------------------


class _Recorder:
    def __init__(self) -> None:
        self.loads: list = []
        self.decodes: list = []


class _SpyBytes(bytes):
    """A byte string that records the instance every time `decode` is called on it."""

    recorder: _Recorder | None = None

    def decode(self, encoding: str = "utf-8", errors: str = "strict") -> str:
        if _SpyBytes.recorder is not None:
            _SpyBytes.recorder.decodes.append(self)
        return bytes.decode(self, encoding, errors)


def _wrap(observed_content: dict) -> dict:
    return {
        record_id: {"slot_id": entry["slot_id"], "content": _SpyBytes(entry["content"])}
        for record_id, entry in observed_content.items()
    }


def _leaks(control_id: str, wrapped: dict, recorder: _Recorder) -> list[str]:
    """The control's first slot, if its bytes reached `json.loads` or `decode`. Every case of the
    test corrupts exactly that slot by construction, so the slot is named from the fixture and
    never from the collector's own answer."""
    seen = {id(item) for item in recorder.loads} | {id(item) for item in recorder.decodes}
    bad = fx.SLOTS_BY_CONTROL[control_id][0]
    return sorted(
        entry["slot_id"]
        for entry in wrapped.values()
        if entry["slot_id"] == bad and id(entry["content"]) in seen
    )


def _collect_under_spies(control_id: str, case: dict, recorder: _Recorder) -> tuple[dict, dict]:
    wrapped = _wrap(case["observed_content"])
    recorder.loads.clear()
    recorder.decodes.clear()
    bundle = collectors.collect_control_evidence(
        control_id, case["acquisition_output"], wrapped
    )
    return bundle, wrapped


def _first_slot_variants() -> list[tuple[str, dict, str]]:
    """Three clean-case variants of control 009 whose first slot fails one verification check."""
    first = collectors.CONTROL_SLOTS["EMS-CTRL-009"][0][0]
    record_id = fx.RECORD_ID_BY_SLOT[first]
    evidence_class = collectors.CONTROL_CLASS["EMS-CTRL-009"]
    appended = fx.clean_case()
    appended["observed_content"][record_id]["content"] += b"x"
    digest_only = fx.clean_case()
    for record in digest_only["acquisition_output"]["classes"][evidence_class]["records"]:
        if record["evidence_record_id"] == record_id:
            record["content_sha256"] = fx.TAMPER_DIGEST
    rekeyed = fx.clean_case()
    rekeyed["observed_content"]["EV-9999"] = rekeyed["observed_content"].pop(record_id)
    return [
        ("CONTENT_DIGEST_MISMATCH", appended, "one byte appended"),
        ("RECORD_OBSERVATION_DIGEST_MISMATCH", digest_only, "record digest replaced"),
        ("CONTENT_RECORD_UNKNOWN", rekeyed, "entry re-keyed to an unknown record id"),
    ]


def test_digest_failed_content_is_never_parsed(monkeypatch: pytest.MonkeyPatch) -> None:
    recorder = _Recorder()
    _SpyBytes.recorder = recorder
    real_loads = json.loads

    def spy_loads(source, *args, **kwargs):
        recorder.loads.append(source)
        return real_loads(source, *args, **kwargs)

    monkeypatch.setattr(collectors.json, "loads", spy_loads)
    try:
        cases: list[tuple[str, str, dict]] = []
        for control_id in fx.CONTROL_IDS:
            cases.append((control_id, "tampered", fx.degraded_case(control_id, "tampered")))
            if fx.CONSTRUCTIONS[(control_id, "conflicting")] == "content":
                conflicting = fx.degraded_case(control_id, "conflicting")
                cases.append((control_id, "conflicting", conflicting))
        for expected, case, label in _first_slot_variants():
            cases.append(("EMS-CTRL-009", f"{label} -> {expected}", case))
        for control_id, label, case in cases:
            bundle, wrapped = _collect_under_spies(control_id, case, recorder)
            assert _leaks(control_id, wrapped, recorder) == [], (control_id, label)
            assert bundle["observed"] is None, (control_id, label, bundle["problems"])
            assert set(bundle["problems"]) & set(collectors.VERIFICATION_PROBLEMS), (
                control_id,
                label,
            )
            if "->" in label:
                assert label.split("-> ")[1] in bundle["problems"], (label, bundle["problems"])
        clean = fx.clean_case()
        wrapped_clean = _wrap(clean["observed_content"])
        recorder.loads.clear()
        recorder.decodes.clear()
        bundles = collectors.collect_every_control(clean["acquisition_output"], wrapped_clean)
        parsed = {id(item) for item in recorder.loads}
        decoded = {id(item) for item in recorder.decodes}
        content_by_slot = {e["slot_id"]: e["content"] for e in wrapped_clean.values()}
        for control_id, slots in collectors.CONTROL_SLOTS.items():
            for slot_id, shape in slots:
                if shape == collectors.PUBLISHED_API_SHAPE:
                    assert id(content_by_slot[slot_id]) in parsed, (control_id, slot_id)
        assert id(content_by_slot["S042_WORKFLOW_BLOB"]) in decoded
        supplied_slots = {
            collectors.CONTROL_SLOTS[c][0][0]
            for c, cls in collectors.CONTROL_CLASS.items()
            if cls in collectors.SUPPLIED_CLASSES
        }
        supplied = [e["content"] for e in wrapped_clean.values() if e["slot_id"] in supplied_slots]
        assert len(supplied) == 4
        assert not {id(item) for item in supplied} & (parsed | decoded)
        for bundle in bundles.values():
            assert bundle["problems"] == []
        read = [c for c, b in bundles.items() if b["observed"] is not None]
        assert len(read) == 16
    finally:
        _SpyBytes.recorder = None


# ---------------------------------------------------------------------------------------------
# The earning test
# ---------------------------------------------------------------------------------------------


def _all_cases() -> list[tuple[str, dict]]:
    cases = [("clean", fx.clean_case())]
    cases.extend((f"mismatch {c}", fx.mismatch_case(c)) for c in fx.MISMATCH_CONTENT)
    for control_id in fx.CONTROL_IDS:
        for kind in fx.DEGRADED_KINDS:
            cases.append((f"{control_id} {kind}", fx.degraded_case(control_id, kind)))
    return cases


def _declared_stop_codes() -> set[str]:
    return (
        set(evaluators.APPLICABILITY_CODES)
        | set(evaluators.EVIDENCE_QUALITY_CODES)
        | (set(evaluators.CRITERION_CODES) - {evaluators.RECORDED_REASON})
        | set(evaluators.RECORDED_REASONS.values())
    )


def test_every_emitted_outcome_is_a_chain_stop_or_the_verdict_mapping(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    mapping_calls: list[tuple] = []
    compare_calls: list[tuple] = []
    aggregate_calls: list[tuple] = []
    real_compare = kinds.compare
    real_aggregate = kinds.aggregate
    real_mapping = evaluators._outcome_for_verdict

    def spy_compare(kind, observed, criterion):
        answer = real_compare(kind, observed, criterion)
        snapshot = copy.deepcopy((kind, observed, criterion))
        compare_calls.append((len(mapping_calls), snapshot, answer))
        return answer

    def spy_aggregate(verdicts, aggregation):
        answer = real_aggregate(verdicts, aggregation)
        aggregate_calls.append((len(mapping_calls), copy.deepcopy((verdicts, aggregation)), answer))
        return answer

    def spy_mapping(verdict, control_id):
        answer = real_mapping(verdict, control_id)
        mapping_calls.append((control_id, copy.deepcopy(verdict), copy.deepcopy(answer)))
        return answer

    monkeypatch.setattr(kinds, "compare", spy_compare)
    monkeypatch.setattr(kinds, "aggregate", spy_aggregate)
    monkeypatch.setattr(evaluators, "_outcome_for_verdict", spy_mapping)

    declared = _declared_stop_codes()
    emitted: collections.Counter = collections.Counter()
    derived: collections.Counter = collections.Counter()
    total = 0
    for label, case in _all_cases():
        mapping_calls.clear()
        compare_calls.clear()
        aggregate_calls.clear()
        bundles = collectors.collect_every_control(
            case["acquisition_output"], case["observed_content"]
        )
        results = evaluators.evaluate_every_control(
            bundles, case["applicability"], case["criteria"]
        )
        assert len(results) == 21, label
        mapped = {}
        for index, (control_id, verdict, answer) in enumerate(mapping_calls):
            assert control_id not in mapped, (label, control_id)
            compares = [call[2] for call in compare_calls if call[0] == index]
            aggregates = [call[2] for call in aggregate_calls if call[0] == index]
            if control_id in evaluators._LIST_CONTROLS:
                assert len(aggregates) <= 1, (label, control_id)
                assert aggregates or not compares, (label, control_id)
                spied = aggregates[0] if aggregates else kinds.NOT_COMPARABLE
            else:
                assert len(compares) == 1 and not aggregates, (label, control_id)
                spied = compares[0]
            assert verdict == spied, (label, control_id, verdict, spied)
            mapped[control_id] = answer
        for wrapper in results:
            control_id = wrapper["control_id"]
            assert wrapper["input_problem"] is None, (label, control_id)
            result = wrapper["control_result"]
            outcome = result["outcome"]
            codes = tuple(result["rationale"]["condition_codes"])
            if control_id in mapped:
                assert (outcome, codes) == (mapped[control_id][0], (mapped[control_id][1],)), (
                    label,
                    control_id,
                    outcome,
                    codes,
                )
                derived[mapped[control_id][0]] += 1
            else:
                assert outcome == evaluators.STOP_OUTCOME, (label, control_id, outcome, codes)
                assert len(codes) == 1 and codes[0] in declared, (label, control_id, codes)
                derived[evaluators.STOP_OUTCOME] += 1
            emitted[outcome] += 1
            total += 1
    assert total == (1 + 16 + 126) * 21
    assert emitted == derived
    assert emitted[evaluators.PASS] > 0 and emitted[evaluators.FAIL] > 0
    assert emitted[evaluators.HUMAN_REVIEW_REQUIRED] > 0 and emitted[evaluators.STOP_OUTCOME] > 0

    stamped = dict(next(iter(fx.clean_case()["applicability"].values())))
    unresolved = dict(
        stamped,
        applicability_source=evaluators.EMS_AUTHORITY,
        applicability=evaluators.RESOLVER_APPLICABILITY_UNRESOLVED,
        code="EMS_NOT_APPLICABLE_RULE_ABSENT",
    )
    mapping_calls.clear()
    clean = fx.clean_case()
    bundles = collectors.collect_every_control(
        clean["acquisition_output"], clean["observed_content"]
    )
    records = {c: dict(unresolved, control_id=c) for c in fx.CONTROL_IDS}
    for wrapper in evaluators.evaluate_every_control(bundles, records, clean["criteria"]):
        result = wrapper["control_result"]
        assert result["outcome"] == evaluators.STOP_OUTCOME
        assert result["rationale"]["condition_codes"] == [
            evaluators.EVALUATOR_NOT_INVOKED,
            "EMS_NOT_APPLICABLE_RULE_ABSENT",
        ]
        assert wrapper["applicability_source"] == evaluators.EMS_AUTHORITY
    assert mapping_calls == []
