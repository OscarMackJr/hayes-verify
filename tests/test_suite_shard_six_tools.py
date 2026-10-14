"""Phase 40 plan 01: the estimate rule, the union check, the eleven ids and the blob pins.

What this proves. The pure functions added to scripts/suite_shard_tools.py refuse an untimed
file with no estimate (D40-09), count a file with testcases at 0.0 s as timed (D40-11), merge
junit texts by sums, assign six shards deterministically, refuse a malformed estimates file
with one message per fault (D40-10), pick the lightest shard (D40-12), report an overlap, a gap,
a wrong failed set, an error id and a cut-off run in a union of runs (D40-13), keep the eleven
expected failed ids equal to the measurement test's known ids, and pin three records to their
blobs. Every refusal is exercised by an in-memory plant inside the test itself.

What this does not prove. It starts no pytest run, reads no real junit file and does not show
that six real shards are node-id equal to the whole tree; that is a later plan's measurement.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_suite_shard_six_tools.py
"""

from __future__ import annotations

import json
import math
import runpy
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
from test_demo3_debt_suite_measurement import S13_TIMEOUT_IDS

from hayes_verify import demo1a_git_reader as reader

ROOT: Final[Path] = Path(__file__).resolve().parent.parent
MANIFEST_PATH: Final[Path] = ROOT / "tests" / "suite_shards.json"
ESTIMATES_PATH: Final[Path] = ROOT / "tests" / "suite_estimates.json"
TOOLS = runpy.run_path(str(ROOT / "scripts" / "suite_shard_tools.py"))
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
    try:
        TOOLS["file_case_counts_from_xml"]("<not xml", known)
    except RunOutputError:
        pass
    else:
        raise AssertionError("an unparseable junit text was accepted")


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
    loaded = load(real, known)
    assert loaded[MEASURE_FILE] == 43.26
    assert all(type(v) is float and math.isfinite(v) and v > 0 for v in loaded.values())
    base = json.loads(real)
    entry = next(e for e in base["entries"] if e["path"] == MEASURE_FILE)
    base = dict(base, entries=[entry])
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


def test_the_eleven_expected_failed_ids_equal_the_measurement_tests_known_ids() -> None:
    known = TOOLS["KNOWN_FAILED_IDS"]
    expected = TOOLS["EXPECTED_FAILED_IDS"]
    assert len(known) == 9
    assert len(expected) == 11
    assert set(expected) == set(known) | set(S13_TIMEOUT_IDS)
    assert len(set(expected)) == 11
    assert tuple(TOOLS["S13_TIMEOUT_IDS"]) == tuple(S13_TIMEOUT_IDS)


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
