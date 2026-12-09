"""The checks of the Phase 78 one-render driver (D5REAL-01, D78-05..D78-08, CR77-WR-02, VER77-W-1).

Every leg in this file runs on fixture renders and in-memory plants, so it needs neither the real
store nor the retained set. The store legs are added by plan 78-02, after the one render.

The driver lives under scripts/, which tests cannot import, so it is loaded with `runpy`; loading
it never renders, because its own `__name__` is not `__main__` there.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo5_real_render.py
"""

from __future__ import annotations

import ast
import hashlib
import re
import runpy
from pathlib import Path
from typing import Final

import demo5_report_support as support
import pytest
import test_aa4_launcher_purity
from test_demo5_report_trace import _plant_a

import hayes_verify
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import demo5_semantics as semantics

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
DRIVER_PATH: Final[Path] = REPO_ROOT / "scripts" / "demo5_real_render.py"
DRIVER: Final = runpy.run_path(str(DRIVER_PATH))
STORE_ROOT: Final[Path] = Path("C:/temp/v67-run/store")
RETAINED_PARENT: Final[Path] = Path("C:/temp/v67-run/retained-parent")
RETAINED_CHILD: Final[str] = "retained-riskmvp-42aa362c"
RUN_ID: Final[str] = "SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833"
OUTPUT_DIR: Final[Path] = Path("C:/temp/v70-render")
PRE_REGISTERED: Final[dict[str, object]] = {
    "terminal_state": "SEALED",
    "controls": 21,
    "events": 7,
    "known_limitations": 2,
    "origin_counts": "14/2/1/4",
    "category_counts": "0/5/5/0/1/10/0",
    "reverified_rows": 3,
    "run_label_case": labels.RUN_CASE_AUTHORIZED,
}
IMPORT_ALLOWLIST: Final[frozenset[str]] = frozenset(
    {
        "__future__",
        "argparse",
        "hashlib",
        "json",
        "sys",
        "collections.abc",
        "pathlib",
        "typing",
        "hayes_verify",
        "demo5_report_support",
        "test_demo5_results_schema",
        "test_demo5_semantics_table",
        "test_demo5_report",
    }
)
DETECTOR_IMPORTS: Final[dict[str, tuple[str, ...]]] = {
    "demo5_report_support": ("redaction_problems", "section", "claim_values", "store_records"),
    "test_demo5_results_schema": ("percent_problems",),
    "test_demo5_semantics_table": ("banned_word_problems",),
    "test_demo5_report": (
        "section_problems",
        "order_problems",
        "empty_section_problems",
        "header_order_problems",
        "summary_count_problems",
        "limitation_problems",
    ),
}
ALPHA_CODE: Final[str] = r"^[A-Z_]+$"


@pytest.fixture(scope="module")
def renders(tmp_path_factory: pytest.TempPathFactory) -> dict[str, support.FixtureRender]:
    return support.build_fixture_renders(tmp_path_factory.mktemp("real_render_runs"))


def _inputs(fixture: support.FixtureRender) -> dict:
    records = fixture.records
    return {
        "package": records.package,
        "manifest": records.manifest,
        "terminal": records.terminal,
        "events": records.events,
        "fixture_manifest": records.fixture_manifest,
        "retained_set": records.retained,
        "consumption": fixture.consumption,
    }


def _result(fixture: support.FixtureRender, **keywords):
    return DRIVER["render_checked"](
        _inputs(fixture), store_roots=[fixture.store_root], figures=None, **keywords
    )


def _counts(fixture: support.FixtureRender, text: str, figures: dict | None = None) -> dict:
    inputs = _inputs(fixture)
    return DRIVER["check_counts"](
        text,
        results=read_model.build_results(**inputs),
        rows_reverified=DRIVER["reverified_rows"](inputs),
        set_supplied=inputs["retained_set"] is not None,
        store_roots=[fixture.store_root],
        figures=figures,
    )


def _results(fixture: support.FixtureRender) -> dict:
    return read_model.build_results(**_inputs(fixture))


def _words() -> list[str]:
    return list(semantics.load_table()["categories"])


def _swapped(text: str, first: str, second: str) -> str:
    lines = text.split("\n")
    i, j = lines.index(first), lines.index(second)
    lines[i], lines[j] = lines[j], lines[i]
    return "\n".join(lines)


def _first_member(text: str) -> tuple[int, str]:
    lines = text.split("\n")
    index = next(i for i, line in enumerate(lines) if line.startswith("- **"))
    return index, lines[index]


def _moved_member(text: str) -> str:
    """The first member line moved to the top of another category section."""
    lines = text.split("\n")
    index, line = _first_member(text)
    del lines[index]
    target = next(i for i in range(index, len(lines)) if lines[i].startswith("## "))
    lines.insert(target + 2, line)
    return "\n".join(lines)


def import_problems(source: str) -> list[str]:
    """Each imported module that is neither on the allowlist nor under hayes_verify."""
    found: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ""]
        else:
            continue
        found += [
            name
            for name in names
            if name not in IMPORT_ALLOWLIST and name.split(".")[0] != "hayes_verify"
        ]
    return found


def test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist() -> None:
    assert DRIVER["STORE_ROOT"] == STORE_ROOT
    assert DRIVER["RETAINED_PARENT"] == RETAINED_PARENT
    assert DRIVER["RETAINED_CHILD_NAME"] == RETAINED_CHILD
    assert DRIVER["RUN_ID"] == RUN_ID
    assert DRIVER["OUTPUT_DIR"] == OUTPUT_DIR
    for root in (STORE_ROOT, RETAINED_PARENT, REPO_ROOT):
        assert not OUTPUT_DIR.is_relative_to(root), root.name
    assert DRIVER["__name__"] != "__main__"
    source = DRIVER_PATH.read_text(encoding="utf-8")
    assert import_problems(source) == []
    assert import_problems(source + "\nimport socket\n") == ["socket"]


def test_the_battery_passes_every_fixture_render(renders) -> None:
    assert sorted(renders) == sorted(support.FIXTURE_NAMES)
    for name, fixture in renders.items():
        result = _result(fixture)
        assert result.refusal is None, name
        assert list(result.counts) == list(DRIVER["CHECK_NAMES"]), name
        assert {k: v for k, v in result.counts.items() if v} == {}, name
        assert result.text == fixture.text, name


def test_each_check_fires_on_its_plant(renders) -> None:
    fixture = renders["retained_matching"]
    clean = fixture.text
    assert {k: v for k, v in _counts(fixture, clean).items() if v} == {}
    words = _words()
    first_heading = "## " + report.category_heading(words[0])
    second_heading = "## " + report.category_heading(words[1])
    lines = clean.split("\n")
    first_row = next(line for line in lines if "; " + report.REVERIFIED in line)
    summary_value = re.compile(r"(\*\*)(\d+)(\*\* \(source: `derive:category_count)")

    def raised(match: re.Match[str]) -> str:
        return match.group(1) + str(int(match.group(2)) + 1) + match.group(3)

    plants = {
        "redaction": clean + "\n" + "C" + ":" + chr(92) + "x\n",
        "percentage": clean + "\nPASS 50%\n",
        "banned word": clean + "\n" + "COMPL" + "IANT\n",
        "sections": clean + "\n" + report.HEADING_RUN + "\n",
        "category order": _swapped(clean, first_heading, second_heading),
        "empty sections": clean.replace(report.EMPTY_CATEGORY, "", 1),
        "header order": _swapped(clean, report.HEADING_RUN, report.HEADING_SUMMARY),
        "limitations": clean.replace(
            report.LIMIT_KEYLESS_CHAIN, report.LIMIT_KEYLESS_CHAIN[:-1], 1
        ),
        "summary counts": summary_value.sub(raised, clean, count=1),
        "membership": _moved_member(clean),
        "reverification lines": clean.replace(
            "; " + report.REVERIFIED, "; " + report.NOT_REVERIFIED, 1
        ),
    }
    assert first_row.endswith(report.REVERIFIED)
    assert sorted(plants) == sorted(n for n in DRIVER["CHECK_NAMES"] if n != "figures")
    for name, plant in plants.items():
        assert plant != clean, name
        counts = _counts(fixture, plant)
        assert counts[name] > 0, name
    rows = DRIVER["reverified_rows"](_inputs(fixture))
    derived = DRIVER["derived_figures"](_results(fixture), rows)
    assert _counts(fixture, clean, derived)["figures"] == 0
    assert _counts(fixture, clean, {**derived, "controls": derived["controls"] + 1})["figures"] > 0


def test_the_membership_check_is_load_bearing(renders) -> None:
    check = DRIVER["membership_problems"]
    for name in ("plain", "retained_matching"):
        fixture = renders[name]
        assert check(fixture.text, _results(fixture)) == [], name
    fixture = renders["retained_matching"]
    results = _results(fixture)
    clean = fixture.text
    lines = clean.split("\n")
    index, line = _first_member(clean)
    deleted = "\n".join(lines[:index] + lines[index + 1 :])
    doubled = "\n".join(lines[: index + 1] + [line] + lines[index + 1 :])
    plants = {"moved": _moved_member(clean), "deleted": deleted, "doubled": doubled}
    for name, plant in plants.items():
        assert plant != clean, name
        assert check(plant, results) != [], name


def test_the_reverification_line_check_is_load_bearing(renders) -> None:
    check = DRIVER["reverification_problems"]
    fixture = renders["retained_matching"]
    inputs = _inputs(fixture)
    expected = DRIVER["reverified_rows"](inputs)
    assert expected >= 1
    clean = fixture.text
    assert check(clean, expected_rows=expected, set_supplied=True) == []
    lines = clean.split("\n")
    forged_at = next(
        i
        for i, line in enumerate(lines)
        if line.startswith("  - Record ")
        and not line.endswith(report.REVERIFIED)
        and not line.endswith(report.NOT_REVERIFIED)
    )
    forged = lines.copy()
    forged[forged_at] += "; " + report.REVERIFIED
    forged_text = "\n".join(forged)
    assert forged_text != clean
    assert check(forged_text, expected_rows=expected, set_supplied=True) != []
    turned = clean.replace("; " + report.REVERIFIED, "; " + report.NOT_REVERIFIED, 1)
    assert turned != clean
    assert check(turned, expected_rows=expected, set_supplied=True) != []
    unset = report.render_report(**{**inputs, "retained_set": None})
    assert unset != clean
    assert check(unset, expected_rows=expected, set_supplied=False) == []
    assert check(unset, expected_rows=expected, set_supplied=True) != []


def test_the_figure_check_is_load_bearing(renders) -> None:
    assert DRIVER["PRE_REGISTERED"] == PRE_REGISTERED
    fixture = renders["retained_matching"]
    rows = DRIVER["reverified_rows"](_inputs(fixture))
    derived = DRIVER["derived_figures"](_results(fixture), rows)
    check = DRIVER["figure_problems"]
    assert check(derived, derived) == []
    changes = {"terminal_state": "FAILED", "origin_counts": "0/0/0/0", "category_counts": "1"}
    for key, value in changes.items():
        assert derived[key] != value, key
        assert check({**derived, key: value}, derived) == [key], key


def test_a_refusal_or_a_nondeterministic_render_writes_nothing(renders, tmp_path) -> None:
    retained = renders["retained"]
    refused = _result(retained._replace(records=_plant_a(retained.records)))
    assert refused.refusal == report.REPORT_RETAINED_DIGEST_DIFFERS
    assert refused.text is None
    calls: list[int] = []

    def stand_in(**inputs: object) -> str:
        calls.append(1)
        return retained.text + "x" * len(calls)

    unstable = _result(retained, render_fn=stand_in)
    assert unstable.refusal == DRIVER["NOT_IDENTICAL"]
    assert unstable.text is None
    clean = _result(retained)
    assert clean.refusal is None
    hit = clean._replace(counts={**clean.counts, "redaction": 1})
    output = tmp_path / "out"
    for result in (refused, unstable, hit):
        assert DRIVER["deliver"](result, output, "r.md") == "refused: not clean"
        assert not output.exists()
    for code in (refused.refusal, unstable.refusal):
        assert re.match(ALPHA_CODE, code), len(code)


def test_a_clean_result_is_written_once_as_bytes(renders, tmp_path) -> None:
    result = _result(renders["plain"])
    output = tmp_path / "out"
    assert DRIVER["deliver"](result, output, "r.md") == "written"
    written = sorted(output.iterdir())
    assert [path.name for path in written] == ["r.md"]
    data = written[0].read_bytes()
    assert hashlib.sha256(data).hexdigest() == result.sha256
    assert len(data) == result.byte_size
    assert b"\r" not in data
    assert DRIVER["deliver"](result, output, "r.md") == "refused: output directory not empty"
    assert written[0].read_bytes() == data
    other = tmp_path / "planted"
    other.mkdir()
    (other / "x.md").write_bytes(b"x")
    assert DRIVER["deliver"](result, other, "r.md") == "refused: output directory not empty"
    assert [path.name for path in other.iterdir()] == ["x.md"]


def test_the_driver_refuses_a_shadowed_package() -> None:
    elsewhere = REPO_ROOT.parent / "elsewhere" / "src" / "hayes_verify" / "__init__.py"
    assert DRIVER["shadow_problems"](str(elsewhere), REPO_ROOT) != []
    assert DRIVER["shadow_problems"](hayes_verify.__file__, REPO_ROOT) == []


def _tree(base: Path) -> Path:
    root = base / "tree"
    (root / "nested").mkdir(parents=True)
    (root / "b.bin").write_bytes(b"bbb")
    (root / "a.bin").write_bytes(b"a")
    (root / "nested" / "c.bin").write_bytes(b"ccccc")
    return root


def test_the_listing_is_path_sorted_and_read_only(tmp_path) -> None:
    root = _tree(tmp_path)
    before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
    text = DRIVER["listing"](root)
    rows = text.splitlines()
    assert len(rows) == 3
    assert text.endswith("\n")
    assert all(re.match(r"^[0-9a-f]{64}  \S+$", row) for row in rows)
    paths = [row.split("  ", 1)[1] for row in rows]
    assert paths == sorted(paths) == ["a.bin", "b.bin", "nested/c.bin"]
    expected = hashlib.sha256(text.encode("utf-8")).hexdigest()
    assert DRIVER["listing_digest"](text) == expected
    assert DRIVER["listing"](root) == text
    assert {p: p.read_bytes() for p in root.rglob("*") if p.is_file()} == before


def test_the_driver_output_lines_carry_hashes_and_counts_only(renders, tmp_path) -> None:
    fixture = renders["plain"]
    result = _result(fixture)
    figures = DRIVER["derived_figures"](_results(fixture), 0)
    result = result._replace(figures=figures)
    text = DRIVER["listing"](_tree(tmp_path))
    listings = {
        "store before": text,
        "store after": text,
        "retained before": text,
        "retained after": text,
    }
    digests = {
        "consumption_sha256": "1" * 64,
        "fixture_manifest_sha256": "2" * 64,
        "retained_set_sha256": "3" * 64,
    }
    lines = DRIVER["summary_lines"](result, listings, digests)
    forms = (
        r"^[a-z0-9_]+: ([0-9a-f]{64}|\d+|[A-Z_]+)$",
        r"^check [a-z ]+: \d+$",
        r"^figure [a-z_]+: ([A-Za-z_]+|\d+(/\d+)*)$",
        r"^listing [a-z]+ (before|after): [0-9a-f]{64} files=\d+$",
        r"^--- [a-z]+ (before|after) ---$",
        r"^[0-9a-f]{64}  \S+$",
    )
    assert len(lines) > 12
    for n, line in enumerate(lines):
        matched = sum(1 for form in forms if re.match(form, line))
        assert matched == 1, n
        assert "(source: " not in line
        assert "#/" not in line
        assert "derive:" not in line
    assert support.redaction_problems("\n".join(lines), store_roots=[tmp_path]) == []


def test_the_detectors_are_imported_not_copied() -> None:
    source = DRIVER_PATH.read_text(encoding="utf-8")
    tree = ast.parse(source)
    pairs = {
        (node.module, alias.name)
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
        for alias in node.names
    }
    names = [name for group in DETECTOR_IMPORTS.values() for name in group]
    assert len(names) == 12
    for module, group in DETECTOR_IMPORTS.items():
        for name in group:
            assert (module, name) in pairs, name
    defined = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    assert defined.isdisjoint(names)
    own = Path(__file__).read_text(encoding="utf-8")
    needle = "claim_" + "mismatches("
    for text in (source, own):
        assert needle not in text
        for n, pattern in enumerate(test_aa4_launcher_purity._KEY_MATERIAL_PATTERNS):
            assert pattern not in text, n
