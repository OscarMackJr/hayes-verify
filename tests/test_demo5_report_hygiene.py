"""Phase 77 plan 04: output hygiene of the DEMO-5 Markdown report.

What this proves.
* D5RED-01 / SC4: no fixture render (the six, plus the retained run rendered without its set)
  carries an absolute path, any form of its store root, or a token shape. The token patterns are
  imported from tests/test_aa4_launcher_purity.py and tests/test_aa4_suite_credential_sweep.py,
  never retyped. One planted control per class is caught, each built at run time. A URL, a store
  citation with a JSON pointer, a derive: citation and the ruled limitation sentences pass clean.
* D5DET-01 / SC4: two renders of the same bytes are byte-identical with no carriage return; two
  independent fixture builds render byte-identically; child processes with PYTHONHASHSEED 0 and
  1 print the in-process render's sha256; a counter-appending stand-in renderer is reported. No
  clock or environment read stays enforced by tests/test_demo5_purity.py.
* D5SCH-02, Markdown clause / SC5 (carried from Phase 76 by R76-P4, "Carry to Phase 77 SC"): the
  imported `percent_problems` finds no percentage beside an outcome or category word in any
  render; two plants are caught.
* D5SEM-03: no render spells the banned word (imported `banned_word_problems`); a fragment-built
  plant is caught.
* D76-14 / scope: demo5_report.py and demo5_citations.py spell no run-label text and no word
  live, hold no planning-directory string, import no run_service_ or demo0_ module and make no
  file read or write call; no Phase 77 file names the v6.7 run directory.

Every fixture comes from tests/demo5_run_fixtures.py through tests/demo5_report_support.py,
built under `tmp_path_factory`. Every plant is built in memory at run time; no string here holds
a whole token shape, drive path, store root, banned word, planning-directory name or v6.7 run
directory name. Nothing outside the repository is read.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo5_report_hygiene.py
"""

from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import demo5_report_support as support
import demo5_run_fixtures as runs
import pytest
import test_aa4_launcher_purity
from test_demo5_read_model import label_text_problems
from test_demo5_results_schema import percent_problems
from test_demo5_semantics_table import banned_word_problems

from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_report as report

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
REPORT_SOURCE = SRC / "hayes_verify" / "demo5_report.py"
CITATIONS_SOURCE = SRC / "hayes_verify" / "demo5_citations.py"
WITHOUT_SET = "retained_without_set"

Inputs = dict[str, tuple[runs.RunRecords, bytes | None]]

CHILD = """
import hashlib, sys
from pathlib import Path
sys.path.insert(0, sys.argv[2])
from hayes_verify import demo5_report
d = Path(sys.argv[1])
events = tuple((p.name, p.read_bytes()) for p in sorted((d / "events").iterdir()))
text = demo5_report.render_report(
    package=(d / "package.json").read_bytes(),
    manifest=(d / "manifest.json").read_bytes(),
    terminal=(d / "terminal.json").read_bytes(),
    events=events,
    fixture_manifest=(d / "fixture_manifest.json").read_bytes(),
    retained_set=((d / "materialised.json").read_bytes(), (d / "index.json").read_bytes()),
    consumption=None,
)
print(hashlib.sha256(text.encode("utf-8")).hexdigest())
"""


class Seven:
    """The six fixture renders plus the retained run rendered without its set."""

    def __init__(self, fixtures: dict[str, support.FixtureRender]) -> None:
        self.fixtures = fixtures
        without = fixtures["retained"].records._replace(retained=None)
        self.inputs: Inputs = {
            name: (fixture.records, fixture.consumption) for name, fixture in fixtures.items()
        }
        self.inputs[WITHOUT_SET] = (without, None)
        self.texts = {name: fixture.text for name, fixture in fixtures.items()}
        self.texts[WITHOUT_SET] = support.render(without)
        self.store_roots = sorted({fixture.store_root for fixture in fixtures.values()})


@pytest.fixture(scope="module")
def renders(tmp_path_factory: pytest.TempPathFactory) -> Seven:
    seven = Seven(support.build_fixture_renders(tmp_path_factory.mktemp("hygiene_runs")))
    assert len(seven.texts) == 7
    return seven


def double_render_problems(
    render_fn: Callable[[runs.RunRecords, bytes | None], str], inputs: Inputs
) -> list[str]:
    """Each input whose two renders differ, or whose render carries a carriage return."""
    problems: list[str] = []
    for name, (records, consumption) in inputs.items():
        first = render_fn(records, consumption)
        second = render_fn(records, consumption)
        if first != second:
            problems.append(f"{name}: two renders differ")
        if "\r" in first or "\r" in second:
            problems.append(f"{name}: carriage return")
    return problems


def test_no_render_carries_a_path_a_store_root_or_a_token(renders: Seven) -> None:
    for name, text in renders.texts.items():
        assert support.redaction_problems(text, store_roots=renders.store_roots) == [], name
    plain = renders.texts["plain"]
    assert plain.endswith("\n")
    plants = (
        ("token shape", test_aa4_launcher_purity._KEY_MATERIAL_PATTERNS[4] + "x" * 36),
        ("store root", str(renders.fixtures["plain"].store_root)),
        ("absolute path", "C" + ":" + chr(92) + "x"),
        ("absolute path", " /" + "home" + "/" + "x"),
    )
    for expected, addition in plants:
        planted = plain + addition
        assert planted != plain
        problems = support.redaction_problems(planted, store_roots=renders.store_roots)
        assert any(problem.startswith(expected) for problem in problems), (expected, problems)


def test_the_redaction_detector_passes_urls_and_pointers(renders: Seven) -> None:
    clean = (
        "https://github.com/a/b",
        "runs/SVC-" + "a" * 64 + "/package.json#/controls/3/evaluator_output/input_problem",
        "derive:origin_count/synthetic fixture",
        report.LIMIT_NOT_PROMOTED,
        report.LIMIT_KEYLESS_CHAIN,
        report.LIMIT_ARTIFACT_PRESENCE,
    )
    for text in clean:
        assert support.redaction_problems(text, store_roots=renders.store_roots) == [], text


# ---------------------------------------------------------------------------------------------
# Phase 81 plan 03: CR77-IN-06, a one-segment posix path is caught.
# ---------------------------------------------------------------------------------------------

POSIX_ROOT: str = "absolute path: posix root"


def test_a_one_segment_posix_path_is_caught(renders: Seven, monkeypatch) -> None:
    roots = renders.store_roots
    plain = renders.texts["plain"]
    for addition in (" /tmp", "\n/tmp", " (/srv)"):
        problems = support.redaction_problems(plain + addition, store_roots=roots)
        assert POSIX_ROOT in problems, (addition, problems)
    clean = (
        "https://github.com/a/b",
        "runs/SVC-" + "a" * 64 + "/package.json#/controls/3/evaluator_output/input_problem",
        "derive:origin_count/synthetic fixture",
        report.LIMIT_NOT_PROMOTED,
        report.LIMIT_KEYLESS_CHAIN,
        report.LIMIT_ARTIFACT_PRESENCE,
    )
    for text in clean:
        assert support.redaction_problems(text, store_roots=roots) == [], text
    for name, text in renders.texts.items():
        assert support.redaction_problems(text, store_roots=roots) == [], name
    # Leg: the two-segment pattern of BASE, compiled here, misses the one-segment plant.
    base_patterns = tuple(
        (name, re.compile(r"(?<![\w#:/.~-])/[A-Za-z0-9._~-]+/") if name == "posix root" else rx)
        for name, rx in support.ABSOLUTE_PATH_PATTERNS
    )
    monkeypatch.setattr(support, "ABSOLUTE_PATH_PATTERNS", base_patterns)
    assert POSIX_ROOT not in support.redaction_problems(plain + " /tmp", store_roots=roots)
    monkeypatch.undo()
    assert POSIX_ROOT in support.redaction_problems(plain + " /tmp", store_roots=roots)


def test_two_renders_of_the_same_inputs_are_byte_identical(renders: Seven) -> None:
    assert double_render_problems(support.render, renders.inputs) == []
    for name, (records, consumption) in renders.inputs.items():
        text = support.render(records, consumption)
        assert text == renders.texts[name], name
        assert "\r" not in text, name


def test_two_independent_fixture_runs_render_identically(
    renders: Seven, tmp_path_factory: pytest.TempPathFactory
) -> None:
    second = support.build_fixture_renders(tmp_path_factory.mktemp("hygiene_runs_b"))
    assert sorted(second) == sorted(support.FIXTURE_NAMES)
    for name in support.FIXTURE_NAMES:
        assert second[name].store_root != renders.fixtures[name].store_root, name
        assert second[name].text == renders.fixtures[name].text, name


def test_the_render_does_not_depend_on_the_hash_seed(renders: Seven, tmp_path: Path) -> None:
    records = renders.fixtures["retained"].records
    assert records.package is not None
    assert records.retained is not None
    names = [name for name, _ in records.events]
    assert names == sorted(names)
    directory = tmp_path / "inputs"
    (directory / "events").mkdir(parents=True)
    (directory / "package.json").write_bytes(records.package)
    (directory / "manifest.json").write_bytes(records.manifest)
    (directory / "terminal.json").write_bytes(records.terminal)
    for name, data in records.events:
        (directory / "events" / name).write_bytes(data)
    (directory / "fixture_manifest.json").write_bytes(records.fixture_manifest)
    (directory / "materialised.json").write_bytes(records.retained[0])
    (directory / "index.json").write_bytes(records.retained[1])
    expected = hashlib.sha256(renders.texts["retained"].encode("utf-8")).hexdigest()
    for seed in ("0", "1"):
        env = dict(os.environ)
        env["PYTHONHASHSEED"] = seed
        done = subprocess.run(
            [sys.executable, "-c", CHILD, str(directory), str(SRC)],
            cwd=REPO_ROOT,
            env=env,
            capture_output=True,
            timeout=180,
            check=False,
        )
        assert done.returncode == 0, (seed, done.stderr.decode("utf-8", "replace")[-2000:])
        assert done.stdout.decode("ascii").strip() == expected, seed


def test_the_determinism_check_is_load_bearing(renders: Seven) -> None:
    calls = [0]

    def counting(records: runs.RunRecords, consumption: bytes | None) -> str:
        calls[0] += 1
        return support.render(records, consumption) + str(calls[0])

    problems = double_render_problems(counting, renders.inputs)
    assert calls[0] == 2 * len(renders.inputs)
    assert problems == [f"{name}: two renders differ" for name in renders.inputs], problems
    assert double_render_problems(report_render, renders.inputs) == []


def report_render(records: runs.RunRecords, consumption: bytes | None) -> str:
    return report.render_report(
        package=records.package,
        manifest=records.manifest,
        terminal=records.terminal,
        events=records.events,
        fixture_manifest=records.fixture_manifest,
        retained_set=records.retained,
        consumption=consumption,
    )


def test_no_percentage_sits_beside_an_outcome_in_a_render(renders: Seven) -> None:
    for name, text in renders.texts.items():
        assert percent_problems(text) == [], name
    plain = renders.texts["plain"]
    planted = plain + "\ncriterion matched 48%\n"
    assert planted != plain
    problems = percent_problems(planted)
    assert any("percent after 'criterion matched'" in p for p in problems), problems
    assert any("number percent '48%'" in p for p in problems), problems
    planted = plain + "\nPASS 50%\n"
    assert planted != plain
    problems = percent_problems(planted)
    assert any("percent after 'PASS'" in p for p in problems), problems


def test_no_render_spells_the_banned_word(renders: Seven) -> None:
    assert banned_word_problems(dict(renders.texts)) == []
    plain = renders.texts["plain"]
    planted = plain + "COMPL" + "IANT"
    assert planted != plain
    assert banned_word_problems({"planted": planted}) == ["planted: spells the banned word"]


def test_the_report_modules_never_spell_a_label_or_read_planning() -> None:
    for path in (REPORT_SOURCE, CITATIONS_SOURCE):
        source = path.read_text(encoding="utf-8")
        assert label_text_problems(source) == [], path.name
        assert support.report_source_problems(source) == [], path.name
    source = REPORT_SOURCE.read_text(encoding="utf-8")
    plants = (
        ("\nPLANTED = " + repr(labels.RUN_LABEL_FIXTURE) + "\n", label_text_problems, "label text"),
        (
            "\nPLANTED = " + repr("." + "planning" + "/x") + "\n",
            support.report_source_problems,
            "planning string",
        ),
        (
            "\nfrom hayes_verify import run_service" + "_store\n",
            support.report_source_problems,
            "forbidden import",
        ),
        (
            "\nX = Path('a').read" + "_bytes()\n",
            support.report_source_problems,
            "file call read_bytes",
        ),
    )
    for addition, predicate, expected in plants:
        planted = source + addition
        assert planted != source
        problems = predicate(planted)
        assert any(expected in problem for problem in problems), (expected, problems)


def test_the_report_tests_name_no_v67_run_path() -> None:
    needle = "v67" + "-run"
    swept = (
        "tests/test_demo5_citations.py",
        "tests/test_demo5_report.py",
        "tests/test_demo5_report_trace.py",
        "tests/test_demo5_report_hygiene.py",
        "tests/demo5_report_support.py",
        "src/hayes_verify/demo5_report.py",
        "src/hayes_verify/demo5_citations.py",
    )
    texts = {relative: (REPO_ROOT / relative).read_text(encoding="utf-8") for relative in swept}
    assert [relative for relative, text in texts.items() if needle in text] == []
    planted = {**texts, "planted": texts[swept[-1]] + needle}
    assert planted["planted"] != texts[swept[-1]]
    assert [relative for relative, text in planted.items() if needle in text] == ["planted"]


def test_the_sweep_helpers_are_imported_not_copied() -> None:
    patterns = test_aa4_launcher_purity._KEY_MATERIAL_PATTERNS
    assert support._KEY_MATERIAL_PATTERNS is patterns
    assert percent_problems.__module__ == "test_demo5_results_schema"
    assert banned_word_problems.__module__ == "test_demo5_semantics_table"
    assert label_text_problems.__module__ == "test_demo5_read_model"
    names = ("percent_problems", "banned_word_problems", "label_text_problems")
    for path in (Path(__file__), Path(support.__file__)):
        source = path.read_text(encoding="utf-8")
        for name in names:
            assert "def " + name + "(" not in source, (path.name, name)
        for substring in patterns:
            assert substring not in source, path.name
