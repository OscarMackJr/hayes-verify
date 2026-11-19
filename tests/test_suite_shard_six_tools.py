"""Phase 40 plan 01: the estimate rule, the union check, the thirteen ids and the blob pins.

What this proves. The pure functions added to scripts/suite_shard_tools.py refuse an untimed
file with no estimate (D40-09), count a file with testcases at 0.0 s as timed (D40-11), merge
junit texts by sums, assign six shards deterministically, refuse a malformed estimates file
with one message per fault (D40-10), pick the lightest shard (D40-12), report an overlap, a gap,
a wrong failed set, an error id and a cut-off run in a union of runs (D40-13), keep the thirteen
expected failed ids equal to the eleven known ids and two DEMO-0 ids, and pin three records to their
blobs. Every refusal is exercised by an in-memory plant inside the test itself. Plan 40-04 adds
command-level controls: `main` in process over files under `tmp_path` for `assign` (six shards,
estimates, `REFUSED` with exit 1), `union-check` and `measure-record` (canonical record, the
collect-only count, the ceiling hold).

What this does not prove. It starts no pytest run, reads no real junit file and does not show
that six real shards are node-id equal to the whole tree; that is a later plan's measurement.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_suite_shard_six_tools.py
"""

from __future__ import annotations

import ast
import hashlib
import inspect
import json
import math
import os
import re
import runpy
import subprocess
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
from test_demo3_debt_suite_measurement import S13_TIMEOUT_IDS, _known_ids

from hayes_verify import demo1a_git_reader as reader

ROOT: Final[Path] = Path(__file__).resolve().parent.parent
MANIFEST_PATH: Final[Path] = ROOT / "tests" / "suite_shards.json"
ESTIMATES_PATH: Final[Path] = ROOT / "tests" / "suite_estimates.json"
TOOL_SOURCE: Final[Path] = ROOT / "scripts" / "suite_shard_tools.py"
TOOLS = runpy.run_path(str(TOOL_SOURCE))
EstimateError = TOOLS["EstimateError"]
RunOutputError = TOOLS["RunOutputError"]

PINNED_RECORDS: Final[tuple[tuple[str, str], ...]] = (
    (
        ".planning/suite-runtime/SUITE-MEASURE-PHASE-39.json",
        "27e9acbc81a1215870d2e44e583b5b4d08fe14bf",
    ),
    (
        ".planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md",
        "1e8a21ccf2a8e2a7615c26a132be8c36b727bbe2",
    ),
    (
        (
            ".planning/phases/38-closing-gate-run-request-blocking-ruling/"
            "38-CHECKPOINT-RUN-REQUEST-GATE.md"
        ),
        "1a62803a69036396552b6aaf19e7f8d9ca25e650",
    ),
)
DEMO0_PROVENANCE_IDS: Final[tuple[str, ...]] = (
    (
        "tests/test_demo0_summary.py::"
        "test_a_stale_provenance_value_is_detected"
    ),
    (
        "tests/test_demo0_summary.py::"
        "test_every_provenance_entry_resolves_to_the_emitted_value"
    ),
)
# The nine of scripts/suite_shard_tools.py `_KNOWN_FAILED_PAIRS`, in order (CR40-19).
KNOWN_NINE: Final[tuple[str, ...]] = (
    (
        "tests/test_demo1a_certification_gate_record.py::"
        "test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest"
    ),
    (
        "tests/test_demo1a_certification_replay.py::"
        "test_each_golden_replays_through_the_entry_point_and_reproduces"
    ),
    (
        "tests/test_demo1a_certification_replay.py::"
        "test_main_exits_non_zero_under_a_shadowed_hayes_verify"
    ),
    (
        "tests/test_demo1a_readonly_proof.py::"
        "test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch"
    ),
    (
        "tests/test_demo1a_readonly_proof.py::"
        "test_the_layers_hold_together_and_cover_what_they_claim"
    ),
    (
        "tests/test_demo1a_readonly_proof.py::"
        "test_no_reflog_identity_enters_the_record"
    ),
    (
        "tests/test_demo1a_reconciliation.py::"
        "test_the_committed_record_equals_a_fresh_build"
    ),
    (
        "tests/test_governance_coverage_phase_fourteen_checkpoint.py::"
        "test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries"
    ),
    (
        "tests/test_governance_gate_mutation_kills.py::"
        "test_the_mutation_harness_is_not_vacuous_and_restores_every_module"
    ),
)
PINS_FILE: Final[str] = "tests/test_demo3_debt_pins.py"
MEASURE_FILE: Final[str] = "tests/test_demo3_debt_suite_measurement.py"


def _case(stem: str, seconds: str, sub: str = "") -> str:
    classname = f"tests.{stem}" + (f".{sub}" if sub else "")
    return f'<testcase classname="{classname}" name="t" time="{seconds}"/>'


def _xml(*cases: str) -> str:
    return "<testsuites><testsuite>" + "".join(cases) + "</testsuite></testsuites>"


def _manifest_files() -> list[str]:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return sorted(path for shard in manifest["shards"] for path in shard["files"])


def _message(function, *args) -> str | None:
    try:
        function(*args)
    except EstimateError as exc:
        return str(exc)
    return None


def _run(passed=(), failed=(), skipped=(), errors=()) -> str:
    lines = ["collected output", "== short test summary info =="]
    lines += [f"PASSED {node}" for node in passed]
    lines += [f"FAILED {node} - AssertionError: x" for node in failed]
    lines += [f"SKIPPED {node} - because" for node in skipped]
    lines += [f"ERROR {node} - boom" for node in errors]
    summary = (
        f"{len(failed)} failed, {len(passed)} passed, {len(skipped)} skipped, "
        f"{len(errors)} error in 1.50s (0:00:01)"
    )
    return "\n".join(lines + [summary]) + "\n"


def test_assign_refuses_an_untimed_file_with_no_estimate() -> None:
    weigh = TOOLS["weigh"]
    known = ["tests/test_a.py", "tests/test_b.py"]
    seconds, cases = TOOLS["merged_junit"]([_xml(_case("test_a", "2.5"))], known)
    assert cases == {"tests/test_a.py": 1, "tests/test_b.py": 0}
    refusal = _message(weigh, seconds, cases, {})
    assert refusal == "untimed file with no estimate: tests/test_b.py"
    weights = weigh(seconds, cases, {"tests/test_b.py": 43.26})
    assert weights == {"tests/test_a.py": 2.5, "tests/test_b.py": 43.26}
    refusal = _message(weigh, seconds, cases, {"tests/test_a.py": 9.0, "tests/test_b.py": 1.0})
    assert refusal == "estimate for a timed file: tests/test_a.py"
    # A figure on either side that is not a finite, non-negative (estimate: positive) number.
    nan, inf = float("nan"), float("inf")
    for bad in (nan, inf, -inf, -7.0, True, None, "3", 10**400):
        refusal = _message(weigh, dict(seconds, **{"tests/test_a.py": bad}), cases, {})
        assert refusal == "junit seconds is not a finite non-negative number: tests/test_a.py", bad
    for bad in (0, -5, nan, inf, True, None, 0.0004, "3", 10**400):
        refusal = _message(weigh, seconds, cases, {"tests/test_b.py": bad})
        assert refusal == "estimate is not a finite positive number: tests/test_b.py", bad
    stray_time = TOOLS["merged_junit"]([_xml(_case("test_a", "nan"))], known)
    assert _message(weigh, stray_time[0], stray_time[1], {"tests/test_b.py": 1.0}) is not None
    assert weigh(seconds, cases, {"tests/test_b.py": 1}) == {
        "tests/test_a.py": 2.5,
        "tests/test_b.py": 1,
    }


def test_a_file_with_cases_at_zero_seconds_is_timed() -> None:
    known = ["tests/test_a.py", "tests/test_b.py"]
    text = _xml(_case("test_a", "0.0"))
    counts = TOOLS["file_case_counts_from_xml"](text, known)
    assert counts == {"tests/test_a.py": 1, "tests/test_b.py": 0}
    seconds, cases = TOOLS["merged_junit"]([text], known)
    weights = TOOLS["weigh"]({"tests/test_a.py": seconds["tests/test_a.py"]}, cases, {})
    assert weights == {"tests/test_a.py": 0.0}
    assert _message(TOOLS["weigh"], seconds, cases, {}) is not None


def test_merged_junit_seconds_equal_the_sum_of_the_inputs() -> None:
    known = ["tests/test_a.py", "tests/test_b.py"]
    first = _xml(_case("test_a", "0.5"), _case("test_a", "1.25", "TestX"))
    second = _xml(_case("test_a", "2.0"), _case("test_b", "4.0"))
    seconds, cases = TOOLS["merged_junit"]([first, second], known)
    assert seconds == {"tests/test_a.py": 3.75, "tests/test_b.py": 4.0}
    assert cases == {"tests/test_a.py": 3, "tests/test_b.py": 1}
    stray = _xml(_case("test_zzz", "1.0"))
    for function in (TOOLS["merged_junit"],):
        try:
            function([first, stray], known)
        except RunOutputError:
            refused = True
        else:
            refused = False
        assert refused
    # CR40-20 (test half): the stray text goes straight to the count function too.
    try:
        TOOLS["file_case_counts_from_xml"](stray, known)
    except RunOutputError as exc:
        assert "testcase maps to no known file" in str(exc), str(exc)
    else:
        raise AssertionError("a stray testcase was counted by file_case_counts_from_xml")
    try:
        TOOLS["file_case_counts_from_xml"]("<not xml", known)
    except RunOutputError:
        pass
    else:
        raise AssertionError("an unparseable junit text was accepted")


def test_the_junit_helpers_refuse_two_known_files_with_one_stem() -> None:
    """CR40-20 (tool half): two known files with one junit stem are refused, not merged."""
    known = ["tests/test_a.py", "tests/sub/test_a.py"]
    text = _xml(_case("test_a", "1.0"))
    message = "two known files share the junit stem 'test_a'"
    calls = (
        ("file_seconds_from_xml", lambda: TOOLS["file_seconds_from_xml"](text, known)),
        ("file_case_counts_from_xml", lambda: TOOLS["file_case_counts_from_xml"](text, known)),
        ("merged_junit", lambda: TOOLS["merged_junit"]([text], known)),
    )
    for name, call in calls:
        try:
            call()
        except TOOLS["RunOutputError"] as exc:
            assert str(exc) == message, name
        else:
            raise AssertionError(f"{name} accepted two known files with one junit stem")


def test_the_tool_docstring_says_it_launches_no_test_run() -> None:
    """CR40R5-06: the tool starts git (commit_ok), so its first line no longer says nothing."""
    doc = TOOLS["__doc__"]
    first = "Assign test files to shards and compare run outputs. Launches no test run."
    assert doc.startswith(first), doc.splitlines()[0]
    assert "Launches nothing" not in doc


def test_assign_with_six_shards_returns_six_and_every_file_exactly_once() -> None:
    assign = TOOLS["assign"]
    table = {f"tests/test_{chr(97 + k)}.py": float(12 - k) for k in range(12)}
    shards, loads = assign(table, 6)
    assert len(shards) == 6 and len(loads) == 6
    assert all(shard == sorted(shard) for shard in shards)
    flat = [path for shard in shards for path in shard]
    assert len(flat) == len(set(flat)) == 12
    assert set(flat) == set(table)
    assert assign(table, 6) == (shards, loads)
    assert sum(loads) == sum(table.values())


def test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line() -> None:
    load = TOOLS["load_estimates"]
    known = _manifest_files()
    real = ESTIMATES_PATH.read_text(encoding="utf-8")
    assert real.endswith("\n") and "\r" not in real
    # The real file is closed and well-formed; its entries may be any untimed files, or none
    # (the pass-2 trim of plan 40-07 can leave `entries: []`), so no live entry is read.
    loaded = load(real, known)
    assert set(json.loads(real)) == TOOLS["ESTIMATE_KEYS"]
    assert all(type(v) is float and math.isfinite(v) and v > 0 for v in loaded.values())
    entry = {"path": MEASURE_FILE, "seconds": 43.26, "summary_line": "42 passed in 43.26s"}
    base = dict(json.loads(real), entries=[entry])
    assert load(json.dumps(base), known) == {MEASURE_FILE: 43.26}
    other = {"path": PINS_FILE, "seconds": 42.44, "summary_line": "18 passed in 42.44s"}

    def plant(**changes) -> str:
        data = json.loads(json.dumps(base))
        for key, value in changes.items():
            if key.startswith("entry_"):
                data["entries"][0][key[6:]] = value
            else:
                data[key] = value
        return json.dumps(data)

    def refuse(text: str) -> str | None:
        return _message(load, text, known)

    assert refuse(json.dumps(dict(base, extra=1))) == "estimates keys differ"
    assert refuse(plant(estimates_version=2)) == "estimates_version is not 1"
    assert refuse(plant(rule="another rule")) == "rule is not the stated rule"
    assert refuse(plant(entries={})) == "entries is not a list"
    odd = json.dumps(dict(base, entries=[dict(entry, extra=1)]))
    assert refuse(odd) == f"entry keys differ: {MEASURE_FILE}"
    assert refuse(plant(entry_path="tests/test_nowhere.py")) == (
        "entry for an unknown file: tests/test_nowhere.py"
    )
    twice = json.dumps(dict(base, entries=[entry, entry]))
    assert refuse(twice) == f"duplicate entry: {MEASURE_FILE}"
    unsorted = json.dumps(dict(base, entries=[entry, other]))
    assert refuse(unsorted) == "entries are not sorted by path"
    assert load(json.dumps(dict(base, entries=[other, entry])), known) == {
        PINS_FILE: 42.44,
        MEASURE_FILE: 43.26,
    }
    assert refuse(plant(entry_seconds=0)) == f"seconds is not a positive number: {MEASURE_FILE}"
    assert refuse(plant(entry_seconds=True)) == (
        f"seconds is not a positive number: {MEASURE_FILE}"
    )
    assert refuse(plant(entry_summary_line="no figure here")) == (
        f"summary line has no seconds figure: {MEASURE_FILE}"
    )
    assert refuse(plant(entry_seconds=44.0)) == (
        f"seconds differ from the summary line: {MEASURE_FILE}"
    )
    # Fail closed: a version, a figure, a path or a summary line that is not a passing run.
    for version in (1.0, True, "1", None):
        assert refuse(plant(estimates_version=version)) == "estimates_version is not 1", version
    positive = f"seconds is not a positive number: {MEASURE_FILE}"
    for bad in (float("inf"), float("-inf"), float("nan"), 10**400, "43.26", None, [43.26]):
        assert refuse(plant(entry_seconds=bad)) == positive, bad
    no_figure = f"summary line has no seconds figure: {MEASURE_FILE}"
    assert refuse(plant(entry_summary_line="42 passed in " + "9" * 400 + "s")) == no_figure
    overflow = "42 passed in " + "9" * 400 + "s"
    both = plant(entry_seconds=float("inf"), entry_summary_line=overflow)
    assert refuse(both) in (positive, no_figure)
    assert refuse(plant(entry_summary_line="42 passed in 1.2.3s")) == no_figure
    not_passing = f"summary line is not a passing run: {MEASURE_FILE}"
    for words in (
        "3 failed, 1 passed",
        "1 error",
        "1 passed, 1 error",
        "0 passed",
        "42 deselected",
        "42 bananas",
        "5 skipped",
    ):
        assert refuse(plant(entry_summary_line=f"{words} in 43.26s")) == not_passing, words
    assert refuse(plant(entry_summary_line="42 passed, 2 warnings in 43.26s")) is None
    unknown = f"entry for an unknown file: ['{MEASURE_FILE}']"
    assert refuse(plant(entry_path=[MEASURE_FILE])) == unknown
    for text in (None, 5, b"{}", "[", "[" * 100000):
        assert _message(load, text, known) is not None, text


CLOCK_SUFFIX: Final = re.compile(r" \(\d+:\d\d:\d\d\)$")


def _clock_suffix_rows(entries: list) -> list[str]:
    """The paths of the entries whose summary line ends in a ` (h:mm:ss)` clock suffix."""
    return [entry["path"] for entry in entries if CLOCK_SUFFIX.search(entry["summary_line"])]


def test_no_estimate_summary_line_carries_a_clock_suffix() -> None:
    """D50-12 / HTST-05: no estimate row carries the suffix; the seconds are unchanged."""
    entries = json.loads(ESTIMATES_PATH.read_text(encoding="utf-8"))["entries"]
    assert entries, "vacuous: the estimates file has no entries"
    found = _clock_suffix_rows(entries)
    assert found == [], f"{len(found)} rows carry a clock suffix: {found}"
    planted = {
        "path": "tests/test_planted.py",
        "seconds": 72.49,
        "summary_line": "4 passed in 72.49s (0:01:12)",
    }
    assert _clock_suffix_rows([*entries, planted]) == ["tests/test_planted.py"]
    for entry in entries:
        figure = re.search(r" in ([0-9.]+)s$", entry["summary_line"])
        assert figure is not None and float(figure.group(1)) == entry["seconds"], entry["path"]


def test_a_new_file_goes_to_the_lightest_shard_lowest_index_on_a_tie() -> None:
    lightest = TOOLS["lightest_shard"]

    def manifest(measured: bool, seconds: list) -> dict:
        shards = [{"name": f"shard-{k + 1}", "seconds": s} for k, s in enumerate(seconds)]
        return {"measured": measured, "shards": shards}

    assert lightest(manifest(True, [30.0, 10.0, 20.0, 40.0, 50.0, 60.0])) == "shard-2"
    assert lightest(manifest(True, [30.0, 10.0, 10.0, 40.0, 50.0, 60.0])) == "shard-2"
    assert lightest(manifest(True, [5.0, 5.0, 5.0])) == "shard-1"
    refusal = _message(lightest, manifest(False, [None, None, None]))
    assert refusal == "the manifest is not measured"
    real = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if real.get("measured") is True:
        assert lightest(real) in {shard["name"] for shard in real["shards"]}
    else:
        assert _message(lightest, real) == "the manifest is not measured"
    assert lightest(manifest(True, [5, 5.0, 7])) == "shard-1"
    # A shard figure that is not a finite non-negative number, or no shards at all, is refused.
    nan, inf = float("nan"), float("inf")
    for bad in (None, "9.0", nan, inf, -1.0, True, 10**400):
        assert _message(lightest, manifest(True, [bad, 5.0, 1.0])) is not None, bad
        assert _message(lightest, manifest(True, [5.0, 1.0, bad])) is not None, bad
    assert _message(lightest, manifest(True, [])) == "the manifest has no shards"
    assert _message(lightest, {"measured": True}) == "the manifest has no shards"
    assert _message(lightest, {"measured": True, "shards": [{"name": "shard-1"}]}) is not None
    assert _message(lightest, {"measured": True, "shards": [{"seconds": 1.0}]}) is not None
    assert _message(lightest, {"measured": True, "shards": ["shard-1"]}) is not None
    for unmeasured in (None, 1, "True", [True]):
        assert _message(lightest, dict(manifest(True, [1.0]), measured=unmeasured)) is not None
    assert _message(lightest, []) == "the manifest is not measured"


def test_union_check_reports_overlap_gap_failed_set_and_error_id() -> None:
    union = TOOLS["union_problems"]
    ids = [f"tests/test_a.py::t{k}" for k in range(1, 7)]
    f1 = "tests/test_a.py::f1"
    whole = ids + [f1]
    expected = (f1,)
    clean = [_run(passed=[ids[k]]) for k in range(5)] + [_run(passed=[ids[5]], failed=[f1])]
    assert union(whole, clean, expected) == []
    overlap = [_run(passed=[ids[0], ids[1]])] + clean[1:]
    assert any("id in two shards" in p for p in union(whole, overlap, expected))
    gap = clean[:1] + [_run(passed=[])] + clean[2:]
    assert any(p == f"id in no shard: {ids[1]}" for p in union(whole, gap, expected))
    extra = clean[:5] + [_run(passed=[ids[5], "tests/test_a.py::t99"], failed=[f1])]
    assert any("absent from the whole tree" in p for p in union(whole, extra, expected))
    other = ("tests/test_a.py::other",)
    assert any(p.startswith("failed set differs") for p in union(whole, clean, other))
    broken = clean[:5] + [_run(passed=[ids[5]], failed=[f1], errors=["tests/test_a.py::e1"])]
    problems = union(whole + ["tests/test_a.py::e1"], broken, expected)
    assert "error id: tests/test_a.py::e1" in problems
    cut = clean[:2] + ["no summary here\n"] + clean[3:]
    refused = union(whole, cut, expected)
    assert len(refused) == 1 and refused[0].startswith("run 3 refused: ")


def test_union_check_reports_xfail_and_xpass_ids() -> None:
    """CR40-09: an xfail or xpass id is reported, so such a run is never judged complete."""
    union = TOOLS["union_problems"]
    ids = [f"tests/test_a.py::t{k}" for k in range(1, 7)]
    xfail, xpass = "tests/test_a.py::x1", "tests/test_a.py::x2"
    clean = [_run(passed=[ids[k]]) for k in range(6)]
    lines = clean[0].splitlines()
    marked = "\n".join(lines[:-1] + [f"XFAIL {xfail}", f"XPASS {xpass}", lines[-1]]) + "\n"
    problems = union(ids + [xfail, xpass], [marked] + clean[1:], ())
    assert problems == [
        f"xfail id outside the expected set: {xfail}",
        f"xpass id outside the expected set: {xpass}",
    ], problems
    assert union(ids, clean, ()) == []


def test_the_eleven_expected_failed_ids_equal_the_measurement_tests_known_ids() -> None:
    known = TOOLS["KNOWN_FAILED_IDS"]
    expected = TOOLS["EXPECTED_FAILED_IDS"]
    assert len(known) == 9
    assert tuple(known) == KNOWN_NINE, "KNOWN_NINE: the nine known ids differ from the literal"
    assert len(expected) == 13
    assert set(expected) == set(known) | set(S13_TIMEOUT_IDS) | set(DEMO0_PROVENANCE_IDS)
    assert len(set(expected)) == 13
    assert tuple(TOOLS["S13_TIMEOUT_IDS"]) == tuple(S13_TIMEOUT_IDS)


def test_the_expected_ids_add_exactly_the_two_demo0_provenance_ids() -> None:
    expected = tuple(TOOLS["EXPECTED_FAILED_IDS"])
    assert expected == (
        tuple(TOOLS["KNOWN_FAILED_IDS"]) + tuple(TOOLS["S13_TIMEOUT_IDS"]) + DEMO0_PROVENANCE_IDS
    )
    source = (ROOT / "tests" / "test_demo0_summary.py").read_text(encoding="utf-8")
    defs = {node.name for node in ast.parse(source).body if isinstance(node, ast.FunctionDef)}
    for node in DEMO0_PROVENANCE_IDS:
        path, name = node.split("::", 1)
        assert path == "tests/test_demo0_summary.py"
        assert name in defs
    assert len(_known_ids()) == 11
    assert _known_ids().isdisjoint(DEMO0_PROVENANCE_IDS)


def test_the_demo0_provenance_ids_rule_is_load_bearing() -> None:
    union = TOOLS["union_problems"]
    eleven = tuple(TOOLS["KNOWN_FAILED_IDS"]) + tuple(TOOLS["S13_TIMEOUT_IDS"])
    thirteen = eleven + DEMO0_PROVENANCE_IDS
    two = sorted(DEMO0_PROVENANCE_IDS)
    ids = [f"tests/test_a.py::t{k}" for k in range(1, 7)]
    whole = ids + sorted(thirteen)
    runs = [_run(passed=[ids[0]], failed=sorted(thirteen))]
    runs += [_run(passed=[ids[k]]) for k in range(1, 6)]
    assert union(whole, runs) == []
    assert union(whole, runs, eleven) == [f"failed set differs: unexpected {two} absent []"]
    passing = [_run(passed=[ids[0], *two], failed=sorted(eleven))] + runs[1:]
    assert union(whole, passing) == [f"failed set differs: unexpected [] absent {two}"]
    unknown = "tests/test_a.py::t_unknown"
    extra = [_run(passed=[ids[0]], failed=sorted(thirteen) + [unknown])] + runs[1:]
    assert union(whole + [unknown], extra) == [
        f"failed set differs: unexpected {[unknown]} absent []"
    ]
    default = inspect.signature(union).parameters["expected_failed"].default
    assert default == TOOLS["EXPECTED_FAILED_IDS"]


# All five clusters were kept (50-CHECKPOINT-XF.md, D50-04): the live list is the thirteen.
V61_KEPT_THIRTEEN: Final[tuple[str, ...]] = (
    (
        "tests/test_demo1a_certification_gate_record.py::"
        "test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest"
    ),
    (
        "tests/test_demo1a_certification_replay.py::"
        "test_each_golden_replays_through_the_entry_point_and_reproduces"
    ),
    (
        "tests/test_demo1a_certification_replay.py::"
        "test_main_exits_non_zero_under_a_shadowed_hayes_verify"
    ),
    (
        "tests/test_demo1a_readonly_proof.py::"
        "test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch"
    ),
    (
        "tests/test_demo1a_readonly_proof.py::"
        "test_the_layers_hold_together_and_cover_what_they_claim"
    ),
    (
        "tests/test_demo1a_readonly_proof.py::"
        "test_no_reflog_identity_enters_the_record"
    ),
    (
        "tests/test_demo1a_reconciliation.py::"
        "test_the_committed_record_equals_a_fresh_build"
    ),
    (
        "tests/test_governance_coverage_phase_fourteen_checkpoint.py::"
        "test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries"
    ),
    (
        "tests/test_governance_gate_mutation_kills.py::"
        "test_the_mutation_harness_is_not_vacuous_and_restores_every_module"
    ),
    (
        "tests/test_demo0_terminal_determinism.py::"
        "test_a_non_volatile_or_sibling_difference_between_builds_is_detected"
    ),
    (
        "tests/test_demo0_terminal_determinism.py::"
        "test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist"
    ),
    (
        "tests/test_demo0_summary.py::"
        "test_a_stale_provenance_value_is_detected"
    ),
    (
        "tests/test_demo0_summary.py::"
        "test_every_provenance_entry_resolves_to_the_emitted_value"
    ),
)


def test_the_v61_expected_ids_are_the_thirteen_kept_in_order() -> None:
    live = TOOLS["V61_EXPECTED_FAILED_IDS"]
    assert tuple(live) == V61_KEPT_THIRTEEN, "V61_KEPT_THIRTEEN: the live ids differ"
    assert tuple(live) == tuple(TOOLS["EXPECTED_FAILED_IDS"])
    default = inspect.signature(TOOLS["union_problems"]).parameters["expected_failed"].default
    assert default is live, "the union_problems default is not the live constant"
    assert "sorted(V61_EXPECTED_FAILED_IDS)" in inspect.getsource(TOOLS["measurement_record"])


def test_the_v61_default_reports_a_fixed_id_that_fails_again(
    tmp_path, capsys, monkeypatch
) -> None:
    live = tuple(TOOLS["V61_EXPECTED_FAILED_IDS"])
    fixed = live[12]
    assert fixed == DEMO0_PROVENANCE_IDS[1]
    reduced = tuple(node for node in live if node != fixed)
    assert len(reduced) == 12
    plant = _record_plant(tmp_path)
    argv = ["union-check", "--whole", plant["whole"]]
    for path in plant["runs"]:
        argv += ["--run", path]
    summary = f"whole {plant['count']} runs [14, 1, 1, 1, 1, 1] failed 13"
    monkeypatch.setattr(TOOLS["union_problems"], "__defaults__", (reduced,))
    assert TOOLS["main"](argv) == 1, "a fixed id failing again went unreported"
    assert capsys.readouterr().out.splitlines() == [
        f"failed set differs: unexpected {[fixed]} absent []",
        summary,
        "PROBLEMS 1",
    ]
    monkeypatch.undo()
    assert TOOLS["main"](argv) == 0
    assert capsys.readouterr().out.splitlines() == [summary, "PROBLEMS 0"]


def record_unchanged_problems(
    path: str, head_blob: str | None, pinned_blob: str, committed: bytes, on_disk: bytes
) -> list[str]:
    """Empty when a tracked record has its pinned blob at HEAD and the same bytes on disk."""
    problems: list[str] = []
    if head_blob is None:
        problems.append(f"{path} is not tracked at HEAD")
    elif head_blob != pinned_blob:
        problems.append(f"{path} blob {head_blob} != pinned {pinned_blob}")
    if b"\r" not in committed:
        on_disk = on_disk.replace(b"\r\n", b"\n")
    if on_disk != committed:
        problems.append(f"{path} on disk differs from its blob at HEAD")
    return problems


def test_the_three_records_are_byte_identical_to_their_pinned_blobs() -> None:
    head = reader.resolve_head_commit(repository_root=ROOT)
    blobs = reader.walk_blobs(head, repository_root=ROOT)
    for path, pinned in PINNED_RECORDS:
        head_blob = blobs[path][1] if path in blobs else None
        committed = rb.blob_bytes_at(head, path, repository_root=ROOT)
        on_disk = (ROOT / path).read_bytes()
        assert record_unchanged_problems(path, head_blob, pinned, committed, on_disk) == [], path
    path, pinned = PINNED_RECORDS[0]
    committed = rb.blob_bytes_at(head, path, repository_root=ROOT)
    on_disk = (ROOT / path).read_bytes()
    assert record_unchanged_problems(path, None, pinned, committed, on_disk) == [
        f"{path} is not tracked at HEAD"
    ]
    assert record_unchanged_problems(path, "0" * 40, pinned, committed, on_disk) == [
        f"{path} blob {'0' * 40} != pinned {pinned}"
    ]
    assert record_unchanged_problems(path, pinned, pinned, committed, on_disk + b" ") == [
        f"{path} on disk differs from its blob at HEAD"
    ]
    crlf = committed.replace(b"\n", b"\r\n")
    if b"\r" not in committed:
        assert record_unchanged_problems(path, pinned, pinned, committed, crlf) == []


# Command-level controls (plan 40-04): `main` is called in process over files under `tmp_path`.

ASSIGN_FILES: Final[tuple[str, ...]] = ("tests/test_a.py", "tests/test_b.py", "tests/test_c.py")


def _write(path: Path, text: str) -> str:
    path.write_text(text, encoding="utf-8", newline="\n")
    return str(path)


def _assign_plant(tmp_path: Path, entries: list) -> dict[str, str]:
    """Two junit files timing a and b, c untimed, a three-shard manifest, an estimates file."""
    shards = [{"name": f"shard-{k + 1}", "files": [path]} for k, path in enumerate(ASSIGN_FILES)]
    estimates = {"estimates_version": 1, "rule": TOOLS["ESTIMATE_RULE"], "entries": entries}
    return {
        "j1": _write(tmp_path / "one.xml", _xml(_case("test_a", "2.0"), _case("test_a", "0.5"))),
        "j2": _write(tmp_path / "two.xml", _xml(_case("test_b", "1.0"))),
        "manifest": _write(tmp_path / "manifest.json", json.dumps({"shards": shards})),
        "estimates": _write(tmp_path / "estimates.json", json.dumps(estimates)),
        "out": str(tmp_path / "out.json"),
        "weights": str(tmp_path / "weights.json"),
    }


def _six_assign_argv(plant: dict[str, str]) -> list[str]:
    return [
        "assign",
        "--junit",
        plant["j1"],
        "--junit",
        plant["j2"],
        "--manifest",
        plant["manifest"],
        "--shards",
        "6",
        "--estimates",
        plant["estimates"],
        "--write-manifest",
        plant["out"],
        "--weights-out",
        plant["weights"],
    ]


C_ENTRY: Final[dict] = {
    "path": "tests/test_c.py",
    "seconds": 3.5,
    "summary_line": "2 passed in 3.50s",
}


def test_the_assign_command_refuses_and_exits_one_without_an_estimate(tmp_path, capsys) -> None:
    plant = _assign_plant(tmp_path, [])
    assert TOOLS["main"](_six_assign_argv(plant)) == 1
    out = capsys.readouterr().out
    assert out == "REFUSED untimed file with no estimate: tests/test_c.py\n"
    assert not Path(plant["out"]).exists() and not Path(plant["weights"]).exists()
    plant = _assign_plant(tmp_path, [C_ENTRY])
    assert TOOLS["main"](_six_assign_argv(plant)) == 0
    out = capsys.readouterr().out
    assert "REFUSED" not in out and out.count(" predicted seconds ") == 6
    manifest = json.loads(Path(plant["out"]).read_text(encoding="utf-8"))
    assert [s["name"] for s in manifest["shards"]] == [f"shard-{k}" for k in range(1, 7)]
    flat = [path for shard in manifest["shards"] for path in shard["files"]]
    assert sorted(flat) == list(ASSIGN_FILES) and len(flat) == len(set(flat))
    assert manifest["measured"] is False and manifest["unsharded_collected"] is None
    raw = Path(plant["weights"]).read_bytes()
    weights = json.loads(raw)
    assert raw.decode("utf-8") == json.dumps(weights, indent=2, sort_keys=True) + "\n"
    assert {path: row["source"] for path, row in weights.items()} == {
        "tests/test_a.py": "junit",
        "tests/test_b.py": "junit",
        "tests/test_c.py": "estimate",
    }
    assert weights["tests/test_c.py"] == {"seconds": 3.5, "cases": 0, "source": "estimate"}
    assert weights["tests/test_a.py"] == {"seconds": 2.5, "cases": 2, "source": "junit"}
    # A bad junit text and a malformed estimates file are refused the same way, with exit 1.
    _write(Path(plant["j2"]), "<not xml")
    assert TOOLS["main"](_six_assign_argv(plant)) == 1
    assert capsys.readouterr().out.startswith("REFUSED junit XML does not parse")
    plant = _assign_plant(tmp_path, [dict(C_ENTRY, seconds=4.0)])
    assert TOOLS["main"](_six_assign_argv(plant)) == 1
    out = capsys.readouterr().out
    assert out == "REFUSED seconds differ from the summary line: tests/test_c.py\n"
    zero = _six_assign_argv(_assign_plant(tmp_path, [C_ENTRY]))
    zero[zero.index("--shards") + 1] = "0"
    assert TOOLS["main"](zero) == 1
    assert capsys.readouterr().out.startswith("REFUSED")


def test_the_old_one_junit_assign_command_still_writes_three_shards(tmp_path, capsys) -> None:
    plant = _assign_plant(tmp_path, [])
    argv = ["assign", "--junit", plant["j1"], "--manifest", plant["manifest"]]
    assert TOOLS["main"](argv + ["--write-manifest", plant["out"]]) == 0
    out = capsys.readouterr().out.splitlines()
    assert out == [
        "shard-1 predicted seconds 2.50 files 1",
        "shard-2 predicted seconds 0.00 files 2",
        "shard-3 predicted seconds 0.00 files 0",
        "largest file seconds 2.50",
    ]
    # Untimed c weighs 0.0 with no refusal, as before; both zero files tie onto shard-2.
    manifest = json.loads(Path(plant["out"]).read_text(encoding="utf-8"))
    assert [shard["files"] for shard in manifest["shards"]] == [
        ["tests/test_a.py"],
        ["tests/test_b.py", "tests/test_c.py"],
        [],
    ]
    assert not Path(plant["weights"]).exists()


def _timed_run(passed=(), failed=(), seconds: str = "1.50") -> str:
    return _run(passed=passed, failed=failed).replace("1.50s (0:00:01)", f"{seconds}s")


def _record_plant(tmp_path: Path, seconds=("10.0",) * 6, drop: bool = False) -> dict:
    """A six-shard manifest, a collect-only text and six run texts that are the same suite."""
    expected = TOOLS["EXPECTED_FAILED_IDS"]
    failing_files = sorted({node.split("::", 1)[0] for node in expected})
    others = [
        "tests/test_demo3_debt_checkpoint.py",
        "tests/test_demo3_debt_pins.py",
        "tests/test_demo3_debt_records.py",
        "tests/test_p5.py",
        "tests/test_p6.py",
    ]
    files = [failing_files] + [[path] for path in others]
    shards = [
        {"name": f"shard-{k + 1}", "files": group, "collected": None, "seconds": None}
        for k, group in enumerate(files)
    ]
    manifest = {"manifest_version": 1, "measured": False, "unsharded_collected": None}
    manifest["shards"] = shards
    passed = [[f"{group[0]}::test_ok_{k}"] for k, group in enumerate(files)]
    whole = [node for ids in passed for node in ids] + sorted(expected)
    if drop:
        whole.append("tests/test_p6.py::test_never_run")
    texts = [
        _timed_run(passed=passed[k], failed=sorted(expected) if k == 0 else (), seconds=seconds[k])
        for k in range(6)
    ]
    collect = "\n".join(whole + [f"{len(whole)} tests collected in 0.42s"]) + "\n"
    runs = [_write(tmp_path / f"shard-{k + 1}.txt", text) for k, text in enumerate(texts)]
    return {
        "manifest": _write(tmp_path / "manifest.json", json.dumps(manifest, indent=2) + "\n"),
        "whole": _write(tmp_path / "collect-whole.txt", collect),
        "runs": runs,
        "count": len(whole),
        "texts": texts,
    }


# measure-record refuses a run commit the repository does not resolve as a commit (CR40R4-07),
# so the plants name the Phase 40 opening commit, which is in this repository's history.
RUN_COMMIT: Final[str] = "409ceff8a261ff3277b10a16daf0138bcebef48b"


def _record_argv(plant: dict, out: Path, number: int = 1, prior: str | None = None) -> list[str]:
    argv = ["measure-record", "--manifest", plant["manifest"], "--whole", plant["whole"]]
    for path in plant["runs"]:
        argv += ["--run", path]
    argv += ["--run-commit", RUN_COMMIT, "--measured-on", "2026-10-14"]
    argv += ["--run-order", "shard-6,shard-3,shard-1,shard-5,shard-2,shard-4"]
    argv += ["--pass-number", str(number), "--write-record", str(out / f"record-{number}.json")]
    argv += ["--write-manifest", str(out / f"manifest-{number}.json")]
    return argv + (["--prior-record", prior] if prior else [])


def test_the_union_check_command_prints_problems_and_exits_one(tmp_path, capsys) -> None:
    plant = _record_plant(tmp_path)
    argv = ["union-check", "--whole", plant["whole"]]
    for path in plant["runs"]:
        argv += ["--run", path]
    assert TOOLS["main"](argv) == 0
    out = capsys.readouterr().out.splitlines()
    assert out == [f"whole {plant['count']} runs [14, 1, 1, 1, 1, 1] failed 13", "PROBLEMS 0"]
    dropped = _record_plant(tmp_path, drop=True)
    assert TOOLS["main"](["union-check", "--whole", dropped["whole"]] + argv[3:]) == 1
    out = capsys.readouterr().out.splitlines()
    assert out[0] == "id in no shard: tests/test_p6.py::test_never_run"
    assert out[-1] == "PROBLEMS 1"


def test_union_check_prints_a_duplicates_problem_only_when_the_whole_repeats_an_id(
    tmp_path, capsys
) -> None:
    """CR40R4-08 under R50-01: a separate `duplicates N` problem line, the summary unchanged."""
    plant = _record_plant(tmp_path)
    argv = ["union-check", "--whole", plant["whole"]]
    for path in plant["runs"]:
        argv += ["--run", path]
    assert TOOLS["main"](argv) == 0
    summary = f"whole {plant['count']} runs [14, 1, 1, 1, 1, 1] failed 13"
    assert capsys.readouterr().out.splitlines() == [summary, "PROBLEMS 0"]
    text = Path(plant["whole"]).read_text(encoding="utf-8")
    _write(Path(plant["whole"]), text.splitlines()[0] + "\n" + text)
    code = TOOLS["main"](argv)
    out = capsys.readouterr().out.splitlines()
    repeated = f"whole {plant['count'] + 1} runs [14, 1, 1, 1, 1, 1] failed 13"
    assert out == ["duplicates 1", repeated, "PROBLEMS 1"], out
    assert code == 1


def test_collect_check_reports_an_empty_whole(tmp_path, capsys) -> None:
    """CR40R4-15: collect-check over an empty whole list is a problem, not a vacuous pass."""
    whole = tmp_path / "whole.txt"
    shard = tmp_path / "shard.txt"
    _write(whole, "")
    _write(shard, "")
    code = TOOLS["main"](["collect-check", "--whole", str(whole), "--shard", str(shard)])
    out = capsys.readouterr().out.splitlines()
    assert code == 1, out
    assert out == ["the whole list is empty", "whole 0 shards [0]", "PROBLEMS 1"]
    ids = "tests/test_a.py::t1\ntests/test_a.py::t2\n"
    _write(whole, ids)
    _write(shard, ids)
    assert TOOLS["main"](["collect-check", "--whole", str(whole), "--shard", str(shard)]) == 0
    assert capsys.readouterr().out.splitlines() == ["whole 2 shards [2]", "PROBLEMS 0"]


def test_the_measure_record_command_builds_a_canonical_record_from_the_outputs(
    tmp_path, capsys
) -> None:
    seconds = ("12.5", "3.25", "7.0", "1.5", "9.75", "2.0")
    plant = _record_plant(tmp_path, seconds=seconds)
    out = tmp_path / "out"
    out.mkdir()
    assert TOOLS["main"](_record_argv(plant, out)) == 0
    printed = capsys.readouterr().out
    assert "MANIFEST measured" in printed and "CEILING" not in printed
    raw = (out / "record-1.json").read_bytes()
    record = json.loads(raw)
    assert b"\r" not in raw
    assert raw.decode("utf-8") == json.dumps(record, indent=2, sort_keys=True) + "\n"
    assert record["record_kind"] == "suite-shard-measurement" and record["phase"] == "40"
    assert record["unsharded_collected"] == plant["count"] == 19
    run = record["runs"][0]
    whole_sha = hashlib.sha256(Path(plant["whole"]).read_bytes()).hexdigest()
    assert run["collect_only"] == {
        "source": "collect-only",
        "collected": 19,
        "output_sha256": whole_sha,
    }
    for shard, text, figure in zip(run["shards"], plant["texts"], seconds):
        assert shard["seconds"] == float(figure)
        assert shard["summary_line"] == text.splitlines()[-1]
        assert shard["summary_line"].endswith(f" in {figure}s")
    assert run["failed_ids"] == sorted(TOOLS["EXPECTED_FAILED_IDS"])
    assert record["known_failed_ids"] == sorted(TOOLS["EXPECTED_FAILED_IDS"])
    assert run["shards_at_or_over_ceiling"] == [] and run["collected_total"] == 19
    assert record["measured_pass"] == 1 and record["ceiling_seconds"] == 3600
    assert len(record["under_counted_files"]) == 3
    manifest = json.loads((out / "manifest-1.json").read_text(encoding="utf-8"))
    assert manifest["measured"] is True and manifest["unsharded_collected"] == 19
    assert [s["seconds"] for s in manifest["shards"]] == [float(f) for f in seconds]
    assert [s["collected"] for s in manifest["shards"]] == [14, 1, 1, 1, 1, 1]
    assert "manifest_snapshot" not in record
    # A second pass appends to the prior record and keeps the first pass byte for byte.
    argv = _record_argv(plant, out, number=2, prior=str(out / "record-1.json"))
    assert TOOLS["main"](argv) == 0
    second = json.loads((out / "record-2.json").read_bytes())
    assert [r["pass"] for r in second["runs"]] == [1, 2] and second["measured_pass"] == 2
    assert second["runs"][0] == record["runs"][0]
    capsys.readouterr()
    assert TOOLS["main"](_record_argv(plant, out, number=3, prior=str(out / "record-1.json"))) == 1
    assert capsys.readouterr().out.startswith("REFUSED")


def test_measure_record_phase_flag_defaults_to_40(tmp_path) -> None:
    plant = _record_plant(tmp_path)
    raws = {}
    cases = (("default", []), ("forty", ["--phase", "40"]), ("fortyfive", ["--phase", "45"]))
    for name, extra in cases:
        out = tmp_path / name
        out.mkdir()
        assert TOOLS["main"](_record_argv(plant, out) + extra) == 0
        raws[name] = (out / "record-1.json").read_bytes()
    assert raws["default"] == raws["forty"]
    base, moved = json.loads(raws["default"]), json.loads(raws["fortyfive"])
    assert base["phase"] == "40" and moved["phase"] == "45"
    moved["phase"] = "40"
    assert moved == base


def test_the_measure_record_command_refuses_a_bad_union_and_holds_the_manifest_at_the_ceiling(
    tmp_path, capsys
) -> None:
    out = tmp_path / "out"
    out.mkdir()
    plant = _record_plant(tmp_path, drop=True)
    assert TOOLS["main"](_record_argv(plant, out)) == 1
    assert capsys.readouterr().out.startswith("REFUSED union check: 1 problems")
    assert sorted(p.name for p in out.iterdir()) == []
    # An id run in a shard that does not list its file is refused.
    plant = _record_plant(tmp_path)
    pins, five = "tests/test_demo3_debt_pins.py::test_ok_2", "tests/test_p5.py::test_ok_4"
    _write(Path(plant["runs"][2]), plant["texts"][2].replace(pins, five))
    _write(Path(plant["runs"][4]), plant["texts"][4].replace(five, pins))
    assert TOOLS["main"](_record_argv(plant, out)) == 1
    assert capsys.readouterr().out == f"REFUSED shard-3 ran an id outside its files: {five}\n"
    assert sorted(p.name for p in out.iterdir()) == []
    plant = _record_plant(tmp_path, seconds=("10.0", "10.0", "10.0", "3600.0", "10.0", "10.0"))
    assert TOOLS["main"](_record_argv(plant, out)) == 1
    printed = capsys.readouterr().out.splitlines()
    assert printed[-1] == "CEILING shard-4"
    record = json.loads((out / "record-1.json").read_bytes())
    assert record["runs"][0]["shards_at_or_over_ceiling"] == ["shard-4"]
    assert not (out / "manifest-1.json").exists()


def test_the_weight_table_reproduces_the_assignment(tmp_path, capsys) -> None:
    plant = _assign_plant(tmp_path, [C_ENTRY])
    assert TOOLS["main"](_six_assign_argv(plant)) == 0
    capsys.readouterr()
    written = json.loads(Path(plant["weights"]).read_text(encoding="utf-8"))
    manifest = json.loads(Path(plant["out"]).read_text(encoding="utf-8"))
    xml = [Path(plant[key]).read_text(encoding="utf-8") for key in ("j1", "j2")]
    seconds, cases = TOOLS["merged_junit"](xml, list(ASSIGN_FILES))
    table = TOOLS["weight_table"](seconds, cases, {"tests/test_c.py": 3.5})
    assert table == written
    shards = TOOLS["assign"]({path: row["seconds"] for path, row in table.items()}, 6)[0]
    assert shards == [shard["files"] for shard in manifest["shards"]]
    assert _message(TOOLS["weight_table"], seconds, cases, {}) == (
        "untimed file with no estimate: tests/test_c.py"
    )


# Review round 4 (CR40R4-06): the shard-sum refusal, the collect-only count and the skipped term.

KNOWN_SKIP: Final[str] = (
    "tests/test_demo1a_run_entrypoint.py::"
    "test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed"
)


def _skip_plant(tmp_path: Path, skipped: str = KNOWN_SKIP) -> dict:
    """The record plant with one skipped id added to shard-5, its file listed in that shard."""
    plant = _record_plant(tmp_path)
    manifest = json.loads(Path(plant["manifest"]).read_text(encoding="utf-8"))
    files = manifest["shards"][4]["files"]
    manifest["shards"][4]["files"] = sorted(set(files) | {skipped.split("::", 1)[0]})
    _write(Path(plant["manifest"]), json.dumps(manifest, indent=2) + "\n")
    text = _run(passed=["tests/test_p5.py::test_ok_4"], skipped=[skipped])
    text = text.replace("1.50s (0:00:01)", "10.0s")
    _write(Path(plant["runs"][4]), text)
    plant["texts"][4] = text
    lines = Path(plant["whole"]).read_text(encoding="utf-8").splitlines()
    ids = [line for line in lines if "::" in line] + [skipped]
    _write(Path(plant["whole"]), "\n".join(ids + [f"{len(ids)} tests collected in 0.42s"]) + "\n")
    plant["count"] = len(ids)
    return plant


def test_the_measure_record_command_refuses_shard_counts_that_miss_the_collect_only_count(
    tmp_path, capsys
) -> None:
    out = tmp_path / "out"
    out.mkdir()
    plant = _record_plant(tmp_path)
    text = Path(plant["whole"]).read_text(encoding="utf-8")
    doubled = text.splitlines()[0] + "\n" + text
    _write(Path(plant["whole"]), doubled)
    assert TOOLS["main"](_record_argv(plant, out)) == 1
    assert capsys.readouterr().out == "REFUSED shard counts sum to 19, collect-only to 20\n"
    assert sorted(p.name for p in out.iterdir()) == []
    # Control: the same plant without the doubled line is recorded from the collect-only lines.
    _write(Path(plant["whole"]), text)
    assert TOOLS["main"](_record_argv(plant, out)) == 0
    capsys.readouterr()
    record = json.loads((out / "record-1.json").read_bytes())
    own = sum(1 for line in text.splitlines() if "::" in line)
    assert record["unsharded_collected"] == own == record["runs"][0]["collect_only"]["collected"]


def test_unsharded_collected_is_the_collect_only_count_not_the_shard_sum() -> None:
    manifest = {"manifest_version": 1, "measured": False, "unsharded_collected": None}
    manifest["shards"] = [
        {"name": f"shard-{k}", "files": [f"tests/test_{k}.py"], "collected": None, "seconds": None}
        for k in (1, 2)
    ]
    built = TOOLS["measured_manifest"](manifest, [3, 4], [1.0, 2.0], 9)
    assert sum(s["collected"] for s in built["shards"]) == 7
    assert built["unsharded_collected"] == 9
    assert [s["collected"] for s in built["shards"]] == [3, 4]


def test_a_skipped_id_is_collected_in_its_shard_and_partitioned(tmp_path, capsys) -> None:
    out = tmp_path / "out"
    out.mkdir()
    plant = _skip_plant(tmp_path)
    assert plant["count"] == 20
    assert TOOLS["main"](_record_argv(plant, out)) == 0
    assert "MANIFEST measured" in capsys.readouterr().out
    record = json.loads((out / "record-1.json").read_bytes())
    shard = record["runs"][0]["shards"][4]
    assert (shard["collected"], shard["passed"], shard["skipped"]) == (2, 1, 1)
    assert record["runs"][0]["collected_total"] == 20 == record["unsharded_collected"]
    manifest = json.loads((out / "manifest-1.json").read_text(encoding="utf-8"))
    assert [s["collected"] for s in manifest["shards"]] == [14, 1, 1, 1, 2, 1]
    # The skipped id run in no shard is a gap in the union, not a pass.
    union = TOOLS["union_problems"]
    whole = TOOLS["_ids"](plant["whole"])
    texts = list(plant["texts"])
    texts[4] = _run(passed=["tests/test_p5.py::test_ok_4"]).replace("1.50s (0:00:01)", "10.0s")
    assert union(whole, plant["texts"]) == []
    assert union(whole, texts) == [f"id in no shard: {KNOWN_SKIP}"]


def test_union_check_refuses_a_skipped_id_outside_the_known_set(tmp_path, capsys) -> None:
    union = TOOLS["union_problems"]
    (tmp_path / "known").mkdir()
    (tmp_path / "new").mkdir()
    known = _skip_plant(tmp_path / "known")
    assert union(TOOLS["_ids"](known["whole"]), known["texts"]) == []
    new = "tests/test_p5.py::test_skipped_here"
    fresh = _skip_plant(tmp_path / "new", skipped=new)
    problems = union(TOOLS["_ids"](fresh["whole"]), fresh["texts"])
    assert problems == [f"skipped id outside the known set: {new}"]
    argv = ["union-check", "--whole", fresh["whole"]]
    for path in fresh["runs"]:
        argv += ["--run", path]
    assert TOOLS["main"](argv) == 1
    out = capsys.readouterr().out.splitlines()
    assert out[0] == f"skipped id outside the known set: {new}" and out[-1] == "PROBLEMS 1"
    record_out = tmp_path / "out"
    record_out.mkdir()
    assert TOOLS["main"](_record_argv(fresh, record_out)) == 1
    assert capsys.readouterr().out.startswith("REFUSED union check: 1 problems")
    assert sorted(p.name for p in record_out.iterdir()) == []


# Review round 4 (CR40R4-07): measure-record's inputs are validated, each with a planted control.


def _with(argv: list[str], flag: str, value: str) -> list[str]:
    changed = list(argv)
    changed[changed.index(flag) + 1] = value
    return changed


def test_the_measure_record_command_refuses_a_bad_date_commit_order_or_pass_number(
    tmp_path, capsys
) -> None:
    out = tmp_path / "out"
    out.mkdir()
    plant = _record_plant(tmp_path)
    argv = _record_argv(plant, out)
    blob = PINNED_RECORDS[0][1]
    zeros = "0" * 40
    cases = (
        ("--measured-on", "2026-99-99", "measured-on is not a valid date: 2026-99-99"),
        ("--measured-on", "2026-02-30", "measured-on is not a valid date: 2026-02-30"),
        ("--measured-on", "20261014", "measured-on is not a date"),
        ("--run-commit", zeros, f"run commit is not a commit in the repository: {zeros}"),
        ("--run-commit", blob, f"run commit is not a commit in the repository: {blob}"),
        ("--run-commit", RUN_COMMIT.upper(), "run commit is not 40 lowercase hex characters"),
        ("--pass-number", "3", "pass number 3 is not 1 or 2"),
        ("--pass-number", "0", "pass number 0 is not 1 or 2"),
        ("--pass-number", "2", "pass 2 is not pass 1"),
    )
    for flag, value, message in cases:
        assert TOOLS["main"](_with(argv, flag, value)) == 1, value
        assert capsys.readouterr().out == f"REFUSED {message}\n", value
        assert sorted(p.name for p in out.iterdir()) == [], value
    # Six shards whose names are not the six shard names: the order matches them and is refused.
    manifest = json.loads(Path(plant["manifest"]).read_text(encoding="utf-8"))
    letters = list("abcdef")
    for shard, letter in zip(manifest["shards"], letters):
        shard["name"] = letter
    renamed = _write(tmp_path / "renamed.json", json.dumps(manifest, indent=2) + "\n")
    odd = _with(_with(argv, "--manifest", renamed), "--run-order", ",".join(letters))
    assert TOOLS["main"](odd) == 1
    message = f"run order {letters} is not a permutation of the six shard names"
    assert capsys.readouterr().out == f"REFUSED {message}\n"
    assert sorted(p.name for p in out.iterdir()) == []
    # Control: the unchanged arguments are recorded.
    assert TOOLS["main"](argv) == 0
    assert "MANIFEST measured" in capsys.readouterr().out


_GIT_CONFIG: Final[tuple[str, ...]] = (
    "-c",
    "user.name=p50",
    "-c",
    "user.email=p50@invalid",
    "-c",
    "commit.gpgsign=false",
    "-c",
    "tag.gpgsign=false",
)


def _git(repository: Path, *args: str) -> str:
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    done = subprocess.run(
        ["git", *_GIT_CONFIG, *args], cwd=repository, env=env, capture_output=True, check=True
    )
    return done.stdout.decode("ascii").strip()


def _tool_in_a_temporary_repository(tmp_path: Path, *, tag: bool) -> tuple[dict, str, str | None]:
    """A `git init` repository under tmp_path with one empty commit (and, if `tag`, one
    annotated tag), holding a copy of TOOL_SOURCE at scripts/suite_shard_tools.py, so the
    loaded tool's repository root is that repository. Returns the tools, the commit id and the
    tag object id."""
    repository = tmp_path / "repository"
    (repository / "scripts").mkdir(parents=True)
    _git(repository, "init", "-q")
    _git(repository, "commit", "-q", "--allow-empty", "-m", "p50")
    tag_id = None
    if tag:
        _git(repository, "tag", "-a", "p50-tag", "-m", "p50")
        tag_id = _git(repository, "rev-parse", "p50-tag")
        assert _git(repository, "cat-file", "-t", tag_id) == "tag"
        commit = _git(repository, "rev-parse", "p50-tag^{commit}")
        assert commit != tag_id
    else:
        commit = _git(repository, "rev-parse", "HEAD^{commit}")
    copy = repository / "scripts" / "suite_shard_tools.py"
    copy.write_bytes(Path(TOOL_SOURCE).read_bytes())
    return runpy.run_path(str(copy)), commit, tag_id


def test_commit_ok_refuses_an_annotated_tag_and_ignores_git_dir(
    tmp_path, capsys, monkeypatch
) -> None:
    """CR40R5-04: the run commit must be of type commit (a tag that peels to one is refused),
    and an inherited GIT_DIR does not redirect the check to another repository."""
    tools, commit, tag_id = _tool_in_a_temporary_repository(tmp_path, tag=True)
    (tmp_path / "plant").mkdir()
    plant = _record_plant(tmp_path / "plant")
    out = tmp_path / "out"
    out.mkdir()
    argv = _record_argv(plant, out)
    code = tools["main"](_with(argv, "--run-commit", tag_id))
    printed = capsys.readouterr().out
    assert code == 1, f"the annotated tag id was accepted as a run commit: exit {code}"
    assert printed == f"REFUSED run commit is not a commit in the repository: {tag_id}\n"
    assert sorted(p.name for p in out.iterdir()) == []
    accepted = _with(argv, "--run-commit", commit)
    assert tools["main"](accepted) == 0
    capsys.readouterr()
    elsewhere = tmp_path / "not-a-repository"
    elsewhere.mkdir()
    monkeypatch.setenv("GIT_DIR", str(elsewhere))
    code = tools["main"](accepted)
    printed = capsys.readouterr().out
    assert code == 0, f"GIT_DIR redirected the commit check: exit {code}, {printed!r}"


def test_the_measure_record_command_refuses_a_prior_record_that_does_not_recheck(
    tmp_path, capsys
) -> None:
    out = tmp_path / "out"
    out.mkdir()
    forged_dir = tmp_path / "forged"
    forged_dir.mkdir()
    plant = _record_plant(tmp_path)
    assert TOOLS["main"](_record_argv(plant, out)) == 0
    capsys.readouterr()
    good = json.loads((out / "record-1.json").read_bytes())

    def set_in(*path_and_value):
        *path, value = path_and_value

        def change(data: dict) -> None:
            target = data
            for key in path[:-1]:
                target = target[key]
            target[path[-1]] = value

        return change

    def drop(*path):
        def change(data: dict) -> None:
            target = data
            for key in path[:-1]:
                target = target[key]
            del target[path[-1]]

        return change

    def twice(data: dict) -> None:
        data["runs"].append(dict(data["runs"][0], **{"pass": 2}))

    first = good["runs"][0]["shards"][0]
    cases = (
        ("kind", set_in("record_kind", "other"), (
            "the prior record is not a suite-shard-measurement record"
        )),
        ("extra", set_in("extra", 1), "the prior record's shape does not match a record"),
        ("nostmt", drop("statements"), "the prior record's shape does not match a record"),
        ("schema", set_in("schema_version", 2), "the prior record's shape does not match a record"),
        ("pass", set_in("measured_pass", 2), "the prior record's measured pass is not 1: 2"),
        ("tworuns", twice, "the prior record does not hold exactly pass 1"),
        ("runextra", set_in("runs", 0, "extra", 1), "the prior run's shape does not match a run"),
        ("shardkey", drop("runs", 0, "shards", 0, "output_sha256"), (
            "the prior run's shape does not match a run"
        )),
        ("failed", set_in("runs", 0, "failed_ids", ["anything"]), "the failed ids"),
        ("total", set_in("runs", 0, "collect_only", "collected", 1), "the collected total"),
        ("source", set_in("runs", 0, "collect_only", "source", "shard sum"), (
            "the collect-only source"
        )),
        ("seconds", set_in("runs", 0, "shards", 0, "seconds", 1.0), "the seconds"),
        ("count", set_in("runs", 0, "shards", 0, "collected", first["collected"] + 1), (
            "the shard counts, the collected total"
        )),
        ("sha", set_in("runs", 0, "shards", 0, "output_sha256", "x"), "the sha256 values"),
        ("name", set_in("runs", 0, "shards", 0, "name", "shard-9"), "the six shards"),
        ("ceiling", set_in("runs", 0, "shards_at_or_over_ceiling", ["shard-1"]), (
            "the ceiling list"
        )),
        ("order", set_in("runs", 0, "run_order", ["shard-1"] * 6), "the run order"),
        ("zeros", set_in("runs", 0, "run_commit", "0" * 40), "the run commit"),
        ("notcommit", set_in("runs", 0, "run_commit", "not a commit"), "the run commit"),
    )
    for name, change, message in cases:
        data = json.loads(json.dumps(good))
        change(data)
        path = _write(forged_dir / f"{name}.json", json.dumps(data))
        assert TOOLS["main"](_record_argv(plant, out, number=2, prior=path)) == 1, name
        printed = capsys.readouterr().out
        if message.startswith("the prior"):
            assert printed == f"REFUSED {message}\n", name
        else:
            assert printed == f"REFUSED the prior run does not re-check: {message}\n", name
        assert sorted(p.name for p in out.iterdir()) == ["manifest-1.json", "record-1.json"]
    # Control: the real pass-1 record re-checks, and its pass-2 record is not a pass-1 prior.
    assert TOOLS["main"](_record_argv(plant, out, number=2, prior=str(out / "record-1.json"))) == 0
    capsys.readouterr()
    second = (out / "record-2.json").read_bytes()
    again = _record_argv(plant, out, number=2, prior=str(out / "record-2.json"))
    assert TOOLS["main"](again) == 1
    assert capsys.readouterr().out == "REFUSED the prior record's measured pass is not 1: 2\n"
    assert (out / "record-2.json").read_bytes() == second


# Review round 5 (CR40R5-02): one forged prior record per limb of each compound re-check.


def _forged(good: dict, change) -> dict:
    data = json.loads(json.dumps(good))
    change(data)
    return data


def test_the_measure_record_command_refuses_a_prior_record_forged_in_one_limb(
    tmp_path, capsys
) -> None:
    out = tmp_path / "out"
    out.mkdir()
    forged_dir = tmp_path / "forged"
    forged_dir.mkdir()
    plant = _record_plant(tmp_path)
    assert TOOLS["main"](_record_argv(plant, out)) == 0
    capsys.readouterr()
    good = json.loads((out / "record-1.json").read_bytes())
    total = good["unsharded_collected"]
    expected = len(TOOLS["EXPECTED_FAILED_IDS"])
    assert good["runs"][0]["shards"][0]["failed"] == expected

    def unshard(data: dict) -> None:
        data["unsharded_collected"] = total + 1

    def run_total(data: dict) -> None:
        data["runs"][0]["collected_total"] = total + 1

    def known(data: dict) -> None:
        data["known_failed_ids"] = []

    def shard_failed(data: dict) -> None:
        row = data["runs"][0]["shards"][0]
        row["failed"], row["passed"] = 0, row["passed"] + expected

    def only_sha(data: dict) -> None:
        data["runs"][0]["collect_only"]["output_sha256"] = "x"

    def swapped(data: dict) -> None:
        rows = data["runs"][0]["shards"]
        rows[0], rows[1] = rows[1], rows[0]

    def only_extra(data: dict) -> None:
        data["runs"][0]["collect_only"]["extra"] = 1

    def pass_true(data: dict) -> None:
        data["measured_pass"] = True

    def dropped(data: dict) -> None:
        data["runs"][0]["shards"][5]["files"] = []

    def stray(data: dict) -> None:
        data["runs"][0]["shards"][5]["files"].append("tests/test_not_listed.py")

    recheck = "the prior run does not re-check: "
    cases = (
        ("unsharded", unshard, recheck + "the collected total"),
        ("runtotal", run_total, recheck + "the collected total"),
        ("known", known, recheck + "the failed ids"),
        ("shardfailed", shard_failed, recheck + "the failed ids"),
        ("onlysha", only_sha, recheck + "the sha256 values"),
        ("swapped", swapped, recheck + "the six shards"),
        ("onlyextra", only_extra, "the prior run's shape does not match a run"),
        ("passtrue", pass_true, "the prior record's measured pass is not 1: True"),
        ("dropped", dropped, "pass 1 shards do not cover the manifest's files"),
        ("stray", stray, "pass 1 shards do not cover the manifest's files"),
    )
    for name, change, message in cases:
        path = _write(forged_dir / f"{name}.json", json.dumps(_forged(good, change)))
        assert TOOLS["main"](_record_argv(plant, out, number=2, prior=path)) == 1, name
        assert capsys.readouterr().out == f"REFUSED {message}\n", name
        assert sorted(p.name for p in out.iterdir()) == ["manifest-1.json", "record-1.json"], name
    # Control: the unforged copy, written the same way, re-checks and builds pass 2.
    path = _write(forged_dir / "unforged.json", json.dumps(_forged(good, lambda data: None)))
    assert TOOLS["main"](_record_argv(plant, out, number=2, prior=path)) == 0
    assert capsys.readouterr().out.startswith("RECORD pass 2 collected ")


def test_measure_record_rechecks_a_prior_record_under_a_reduced_live_list(
    tmp_path, capsys, monkeypatch
) -> None:
    """A ruled-fixed id does not make every pass 2 refuse (CR50-W1, R50-15).

    The live expected-failure list is reduced to 12 ids in memory. Pass 1 writes a record that
    holds those 12, and pass 2 re-checks that record against the same live list in both limbs of
    "the failed ids", then writes its own record.
    """
    out = tmp_path / "out"
    out.mkdir()
    live = tuple(TOOLS["V61_EXPECTED_FAILED_IDS"])
    fixed = live[12]
    assert fixed == DEMO0_PROVENANCE_IDS[1]
    reduced = tuple(node for node in live if node != fixed)
    assert len(reduced) == 12
    plant = _record_plant(tmp_path)
    ok = Path(plant["whole"]).read_text(encoding="utf-8").splitlines()[0]
    shard_one = _timed_run(passed=[ok, fixed], failed=sorted(reduced), seconds="10.0")
    _write(Path(plant["runs"][0]), shard_one)
    namespace = TOOLS["_cmd_measure_record"].__globals__
    monkeypatch.setitem(namespace, "V61_EXPECTED_FAILED_IDS", reduced)
    monkeypatch.setattr(TOOLS["union_problems"], "__defaults__", (reduced,))
    assert TOOLS["main"](_record_argv(plant, out)) == 0, "pass 1 refused under the reduced list"
    one = json.loads((out / "record-1.json").read_bytes())
    assert one["known_failed_ids"] == sorted(reduced)
    assert one["runs"][0]["failed_ids"] == sorted(reduced)
    capsys.readouterr()
    prior = str(out / "record-1.json")
    assert TOOLS["main"](_record_argv(plant, out, number=2, prior=prior)) == 0, (
        "pass 2 refused a prior record built under the live list"
    )
    assert capsys.readouterr().out.startswith("RECORD pass 2 collected ")
    monkeypatch.undo()


# 40-RULINGS-PASS1-VOID Q1/Q3: union-check and measure-record decode run outputs and the
# collect-only output with errors='replace', so a cp1252 byte a failing test prints is read.

TRACEBACK_LINE: Final[bytes] = b'E       assert "\xa7 1" == "x"'


def _byte_plant(base: Path, bad: bytes) -> dict:
    """The record plant, with one traceback line holding `bad` in every run and collect file."""
    base.mkdir()
    plant = _record_plant(base)
    line = TRACEBACK_LINE.replace(b"\xa7", bad)
    for path in plant["runs"] + [plant["whole"]]:
        raw = Path(path).read_bytes()
        Path(path).write_bytes(line + b"\n" + raw)
    return plant


def test_union_check_and_measure_record_read_a_non_utf8_byte_in_a_traceback_line(
    tmp_path, capsys
) -> None:
    bad = _byte_plant(tmp_path / "bad", b"\xa7")
    clean = _byte_plant(tmp_path / "clean", b"S")
    raw = Path(bad["runs"][0]).read_bytes()
    assert b"\xa7" in raw and b"\xa7" in Path(bad["whole"]).read_bytes()
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError:
        strict_refuses = True
    else:
        strict_refuses = False
    assert strict_refuses
    lines = {}
    for name, plant in (("bad", bad), ("clean", clean)):
        argv = ["union-check", "--whole", plant["whole"]]
        for path in plant["runs"]:
            argv += ["--run", path]
        assert TOOLS["main"](argv) == 0, name
        lines[name] = capsys.readouterr().out.splitlines()
    assert lines["bad"] == lines["clean"]
    summary = f"whole {bad['count']} runs [14, 1, 1, 1, 1, 1] failed 13"
    assert lines["bad"] == [summary, "PROBLEMS 0"]
    records = {}
    for name, plant in (("bad", bad), ("clean", clean)):
        out = tmp_path / f"out-{name}"
        out.mkdir()
        assert TOOLS["main"](_record_argv(plant, out)) == 0, name
        assert capsys.readouterr().out.startswith("RECORD pass 1 collected 19"), name
        records[name] = json.loads((out / "record-1.json").read_bytes())
    run = records["bad"]["runs"][0]
    assert run["collect_only"]["output_sha256"] == hashlib.sha256(
        Path(bad["whole"]).read_bytes()
    ).hexdigest()
    for row, path in zip(run["shards"], bad["runs"]):
        assert row["output_sha256"] == hashlib.sha256(Path(path).read_bytes()).hexdigest()

    def figures(record: dict) -> dict:
        data = json.loads(json.dumps(record))
        for one in data["runs"]:
            one["collect_only"].pop("output_sha256")
            for row in one["shards"]:
                row.pop("output_sha256")
        return data

    assert figures(records["bad"]) == figures(records["clean"])
    assert records["bad"]["unsharded_collected"] == records["clean"]["unsharded_collected"] == 19


def test_a_non_utf8_byte_in_a_failed_tail_parses_and_in_an_id_fails_closed(
    tmp_path, capsys
) -> None:
    """CR40R7-03: a non-UTF-8 byte after `FAILED <id> - ` is read as text, and the same byte
    inside an id fails closed. A pinning test: the behaviour already holds (40-REVIEW-R7)."""
    plants = {}
    for name in ("clean", "tail", "inside"):
        (tmp_path / name).mkdir()
        plants[name] = _record_plant(tmp_path / name)
    node = min(TOOLS["EXPECTED_FAILED_IDS"]).encode("ascii")
    path, test_name = node.split(b"::", 1)
    runs = {name: Path(plant["runs"][0]) for name, plant in plants.items()}
    raw = runs["tail"].read_bytes()
    clean_line = b"FAILED " + node + b" - AssertionError: x"
    assert clean_line in raw
    runs["tail"].write_bytes(raw.replace(clean_line, clean_line[:-1] + b"\xa7", 1))
    raw = runs["inside"].read_bytes()
    runs["inside"].write_bytes(
        raw.replace(clean_line, b"FAILED " + path + b"::\xa7" + test_name + b" - x", 1)
    )
    outputs = {}
    for name, plant in plants.items():
        argv = ["union-check", "--whole", plant["whole"]]
        for run in plant["runs"]:
            argv += ["--run", run]
        code = TOOLS["main"](argv)
        outputs[name] = (code, capsys.readouterr().out.splitlines())
    summary = f"whole {plants['clean']['count']} runs [14, 1, 1, 1, 1, 1] failed 13"
    assert outputs["clean"] == (0, [summary, "PROBLEMS 0"])
    assert outputs["tail"] == outputs["clean"], outputs["tail"]
    code, out = outputs["inside"]
    assert code == 1, out
    assert out[-1].startswith("PROBLEMS ") and int(out[-1].split()[1]) > 0, out


def test_measure_record_reads_the_collect_only_file_once(tmp_path, capsys, monkeypatch) -> None:
    """CR40R7-02: the collect-only file is read once, so the bytes hashed are the bytes counted."""
    tools, commit, _ = _tool_in_a_temporary_repository(tmp_path, tag=False)
    (tmp_path / "plant").mkdir()
    plant = _record_plant(tmp_path / "plant")
    out = tmp_path / "out"
    out.mkdir()
    whole = Path(plant["whole"])
    reads: list[str] = []
    original = Path.read_bytes

    def counting(self: Path) -> bytes:
        if Path(self) == whole:
            reads.append(str(self))
        return original(self)

    monkeypatch.setattr(Path, "read_bytes", counting)
    code = tools["main"](_with(_record_argv(plant, out), "--run-commit", commit))
    count = len(reads)
    monkeypatch.undo()
    printed = capsys.readouterr().out
    assert code == 0, f"measure-record exited {code}: {printed!r}"
    assert count == 1, f"the collect-only file was read {count} times"
    record = json.loads((out / "record-1.json").read_bytes())
    sha = hashlib.sha256(whole.read_bytes()).hexdigest()
    assert record["runs"][0]["collect_only"]["output_sha256"] == sha


def test_the_compare_default_is_the_v61_expected_ids() -> None:
    """KWR-01: start ruling Q9 "Default to V61 ids (Recommended)".

    R53-02 "Add one test (Recommended)". It proves the ruled default of `compare` by identity
    with the live constant and adds no rule.
    """
    default = inspect.signature(TOOLS["compare"]).parameters["expected_failed"].default
    assert default is TOOLS["V61_EXPECTED_FAILED_IDS"], (
        "the compare default is not the live V61 constant (KWR-01, Q9)"
    )


def test_the_v62_expected_ids_are_the_nine_ruled_under_d53() -> None:
    """KXF-01, D53-01..D53-05: the v6.2 expected failed set, V61 less #8-#11.

    The count 13 -> 9 is authorized by D53-03 and D53-04. This is the set Phase 55 compares
    against (KGATE-02); `union_problems`' default stays V61 (R53-01), so the absent-four leg
    below records the hazard Phase 55 carries.
    """
    live = tuple(TOOLS["V61_EXPECTED_FAILED_IDS"])
    v62 = tuple(TOOLS["V62_EXPECTED_FAILED_IDS"])
    fixed = V61_KEPT_THIRTEEN[7:11]
    assert "V62_FIXED_IDS" not in TOOLS
    assert v62 == tuple(V61_KEPT_THIRTEEN[i] for i in (0, 1, 2, 3, 4, 5, 6, 11, 12))
    assert len(v62) == 9
    assert len(set(v62)) == 9
    assert set(v62) < set(live)
    assert set(live) - set(v62) == set(fixed)
    assert live == V61_KEPT_THIRTEEN
    union = TOOLS["union_problems"]
    ids = [f"tests/test_a.py::t{k}" for k in range(1, 7)]
    whole = ids + sorted(live)
    runs = [_run(passed=[ids[0], *fixed], failed=sorted(v62))]
    runs += [_run(passed=[ids[k]]) for k in range(1, 6)]
    assert union(whole, runs, v62) == []
    four = sorted(fixed)
    assert union(whole, runs, live) == [f"failed set differs: unexpected [] absent {four}"]
    again = [_run(passed=[ids[0], *fixed[1:]], failed=sorted(v62 + (fixed[0],)))]
    assert union(whole, again + runs[1:], v62) == [
        f"failed set differs: unexpected {[fixed[0]]} absent []"
    ]


PHASE_51_RECORD: Final[Path] = ROOT / ".planning" / "suite-runtime" / "SUITE-MEASURE-PHASE-51.json"
PHASE_51_FAILED_ID_CHECK_ARMED = True


def phase_51_record_problems(record: dict, expected) -> list[str]:
    """One message per failed condition of the Phase 51 record (51-VALIDATION.md:61, HGATE-02)."""
    problems: list[str] = []
    runs = record.get("runs", [])
    if record.get("phase") != "51":
        problems.append(f"phase is {record.get('phase')!r}, not '51'")
    if len(runs) != 1:
        problems.append(f"{len(runs)} runs, not 1")
        return problems
    run = runs[0]
    shards = run.get("shards", [])
    names = [shard.get("name") for shard in shards]
    if names != [f"shard-{k}" for k in range(1, 7)]:
        problems.append(f"shard names are {names}, not shard-1..shard-6")
    if not re.fullmatch(r"[0-9a-f]{40}", str(run.get("run_commit", ""))):
        problems.append(f"run_commit {run.get('run_commit')!r} is not one full commit")
    if run.get("collected_total") != run.get("collect_only", {}).get("collected"):
        problems.append("collected_total differs from collect_only collected")
    if PHASE_51_FAILED_ID_CHECK_ARMED:
        wanted = sorted(expected)
        if run.get("failed_ids") != wanted:
            problems.append("failed_ids differ from the expected ids")
        if record.get("known_failed_ids") != wanted:
            problems.append("known_failed_ids differ from the expected ids")
        if sum(shard.get("failed", 0) for shard in shards) != len(expected):
            problems.append("the shard failed counts do not sum to the expected count")
    return problems


def test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen() -> None:
    """51-VALIDATION.md:61 (HGATE-02), record leg only, settled by test (D54-02, R54-05).

    The committed Phase 51 record holds one run of six shards at one commit, and its failed ids
    are exactly the thirteen V61 expected ids. The run leg (that the run happened as recorded)
    is a residual for the developer (R54-01); this test settles the record leg. A planted copy
    with a fourteenth failed id must be reported.
    """
    record = json.loads(PHASE_51_RECORD.read_bytes())
    expected = TOOLS["V61_EXPECTED_FAILED_IDS"]
    assert len(expected) == 13
    assert phase_51_record_problems(record, expected) == []
    run = record["runs"][0]
    assert run["run_commit"] == "efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf"
    assert run["collected_total"] == 8929
    planted = json.loads(json.dumps(record))
    planted["runs"][0]["failed_ids"].append("tests/test_planted.py::test_fourteenth")
    assert phase_51_record_problems(planted, expected) != [], (
        "the record check does not report a fourteenth id"
    )


def test_the_phase_51_record_check_is_load_bearing(monkeypatch) -> None:
    """In-memory disarm of the failed-id comparison (R54-05, D54-02, 51-VALIDATION.md:61).

    With the comparison disarmed the planted fourteenth id goes unreported, so the record test
    must fail with its pinned message; after undo it passes again. Nothing is written.
    """
    import pytest

    monkeypatch.setitem(globals(), "PHASE_51_FAILED_ID_CHECK_ARMED", False)
    with pytest.raises(AssertionError, match="does not report a fourteenth id"):
        test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen()
    monkeypatch.undo()
    test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen()


def test_union_check_under_expected_v62_passes_the_nine_and_v61_reports_the_four(
    tmp_path, capsys
) -> None:
    """D55-02 / R53-01 (KGATE-02): `union-check --expected v62` compares with the nine.

    A run failing exactly the nine V62 ids and passing #8-#11 passes under `--expected v62`;
    the same argv with no flag compares with the thirteen V61 ids and names the four as absent.
    """
    live = tuple(TOOLS["V61_EXPECTED_FAILED_IDS"])
    v62 = tuple(TOOLS["V62_EXPECTED_FAILED_IDS"])
    fixed = [node for node in live if node not in v62]
    assert len(fixed) == 4
    plant = _record_plant(tmp_path)
    ok = Path(plant["whole"]).read_text(encoding="utf-8").splitlines()[0]
    shard_one = _timed_run(passed=[ok, *fixed], failed=sorted(v62), seconds="10.0")
    _write(Path(plant["runs"][0]), shard_one)
    argv = ["union-check", "--whole", plant["whole"]]
    for path in plant["runs"]:
        argv += ["--run", path]
    summary = f"whole {plant['count']} runs [14, 1, 1, 1, 1, 1] failed 9"
    assert TOOLS["main"](argv + ["--expected", "v62"]) == 0, "the nine refused under v62"
    assert capsys.readouterr().out.splitlines() == [summary, "PROBLEMS 0"]
    assert TOOLS["main"](argv) == 1, "the default did not compare with the thirteen"
    assert capsys.readouterr().out.splitlines() == [
        f"failed set differs: unexpected [] absent {sorted(fixed)}",
        summary,
        "PROBLEMS 1",
    ]


def test_measure_record_under_expected_v62_records_the_nine_and_rechecks_pass_two(
    tmp_path, capsys
) -> None:
    """D55-02 / R53-01 (KGATE-02): `measure-record --expected v62` records the nine.

    Pass 1 records `known_failed_ids` as the sorted nine, pass 2 re-checks that record under
    `--expected v62`, and a pass-1 record written under the default (the thirteen) is refused
    under `--expected v62` by the existing "the failed ids" check. No record key is added.
    """
    live = tuple(TOOLS["V61_EXPECTED_FAILED_IDS"])
    v62 = sorted(TOOLS["V62_EXPECTED_FAILED_IDS"])
    fixed = [node for node in live if node not in v62]
    plant_dir = tmp_path / "v62"
    plant_dir.mkdir()
    plant = _record_plant(plant_dir)
    ok = Path(plant["whole"]).read_text(encoding="utf-8").splitlines()[0]
    shard_one = _timed_run(passed=[ok, *fixed], failed=v62, seconds="10.0")
    _write(Path(plant["runs"][0]), shard_one)
    out = tmp_path / "out"
    out.mkdir()
    flag = ["--expected", "v62"]
    assert TOOLS["main"](_record_argv(plant, out) + flag) == 0, "pass 1 refused under v62"
    raw = (out / "record-1.json").read_bytes()
    one = json.loads(raw)
    assert one["known_failed_ids"] == v62
    assert one["runs"][0]["failed_ids"] == v62
    assert len(one) == 12
    capsys.readouterr()
    prior = str(out / "record-1.json")
    assert TOOLS["main"](_record_argv(plant, out, number=2, prior=prior) + flag) == 0, (
        "pass 2 refused a prior record built under v62"
    )
    assert capsys.readouterr().out.startswith("RECORD pass 2 collected ")
    old_dir = tmp_path / "v61"
    old_dir.mkdir()
    old_plant = _record_plant(old_dir)
    old_out = tmp_path / "old"
    old_out.mkdir()
    assert TOOLS["main"](_record_argv(old_plant, old_out)) == 0
    old = json.loads((old_out / "record-1.json").read_bytes())
    assert old["known_failed_ids"] == sorted(TOOLS["V61_EXPECTED_FAILED_IDS"])
    capsys.readouterr()
    old_prior = str(old_out / "record-1.json")
    argv = _record_argv(plant, out, number=2, prior=old_prior) + flag
    assert TOOLS["main"](argv) == 1, "a v61 prior record was accepted under v62"
    assert capsys.readouterr().out.splitlines() == [
        "REFUSED the prior run does not re-check: the failed ids"
    ]


def test_the_expected_option_defaults_to_v61_and_refuses_other_values(tmp_path, capsys) -> None:
    """D55-02 / R53-01: `--expected` takes only v61 or v62, and v61 is the default.

    For both commands `--expected v63` is an argparse error (exit 2), and `--expected v61`
    gives byte-identical output to no flag over the same plant: the thirteen, as before.
    """
    import pytest

    plant = _record_plant(tmp_path)
    union = ["union-check", "--whole", plant["whole"]]
    for path in plant["runs"]:
        union += ["--run", path]
    bad_out = tmp_path / "bad"
    bad_out.mkdir()
    for argv in (union, _record_argv(plant, bad_out)):
        with pytest.raises(SystemExit) as raised:
            TOOLS["main"](argv + ["--expected", "v63"])
        assert raised.value.code == 2
        assert "invalid choice: 'v63'" in capsys.readouterr().err, argv[0]
    assert not (bad_out / "record-1.json").exists()
    assert TOOLS["main"](union + ["--expected", "v61"]) == 0, "union-check refused under v61"
    explicit = capsys.readouterr().out
    assert TOOLS["main"](union) == 0
    assert capsys.readouterr().out == explicit
    assert explicit.endswith("failed 13\nPROBLEMS 0\n")
    records = {}
    for name, extra in (("explicit", ["--expected", "v61"]), ("default", [])):
        out = tmp_path / name
        out.mkdir()
        assert TOOLS["main"](_record_argv(plant, out) + extra) == 0, name
        records[name] = ((out / "record-1.json").read_bytes(), capsys.readouterr().out)
    assert records["explicit"] == records["default"]
    known = json.loads(records["default"][0])["known_failed_ids"]
    assert known == sorted(TOOLS["V61_EXPECTED_FAILED_IDS"])
