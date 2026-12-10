"""The checks of the Phase 78 one-render driver (D5REAL-01, D78-05..D78-08, CR77-WR-02, VER77-W-1).

Most legs run on fixture renders and in-memory plants. Plan 78-02 adds three store legs that
re-render the real data in memory (writing nothing) and skip with a stated reason when the
local store is absent, and two record legs over the committed tree. The sha256 of the one
render is pinned here after that render (D78-09); the record is compared to the constant
and never parsed for it.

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
import test_demo5_report
import test_demo5_results_schema
import test_demo5_semantics_table
from test_demo5_report_trace import _plant_a

import hayes_verify
from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import demo5_semantics as semantics
from hayes_verify import run_service_store as store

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
EXPECTED_RENDER_SHA256: Final[str] = (
    "6f4cffb19df3c54375b445b7d11948842bd829c4e5ee1f9812d1c30918cf9b16"
)
EXPECTED_RENDER_BYTES: Final[int] = 68269
STORE_LISTING_SHA256: Final[str] = (
    "94f2367a9dbce1caf843752e0a7c5c69d04bd0d6f2f9f1fe08e403072960707f"
)
RETAINED_LISTING_SHA256: Final[str] = (
    "3f836dc2b0a896e0ad72f50180aa04aed7fa90756344429bd4d8ea22933b31f0"
)
RETAINED_SET_SHA256: Final[str] = (
    "aca80fe1f0b257fc995e3eee504015dd756c5ad543b25aa8fca691d41b7a3e5d"
)
RECORD_PATH: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "78-the-one-real-render" / "78-RENDER-RECORD.md"
)
CONSUMPTION_PATH: Final[Path] = REPO_ROOT / (".planning/" + store.V67_CONSUMPTION_RECORD_NAME)
FIXTURE_MANIFEST_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "demo3_run_fixtures" / "clean" / "manifest.json"
)
_SHA: Final[str] = r"([0-9a-f]{64})"


def _label(name: str, value: str) -> tuple[str, str]:
    return (f"**{name}:** ", rf"^\*\*{re.escape(name)}:\*\* `{value}`$")


CITED_LINES: Final[dict[str, tuple[str, str]]] = {
    "render_sha256": _label("Render sha256", _SHA),
    "render_bytes": _label("Render bytes", r"(\d+)"),
    "render_name": _label("Render file name", r"(riskmvp-42aa362c-report\.md)"),
    "head": _label("HEAD at render", r"([0-9a-f]{40})"),
    "porcelain_before": _label("Porcelain before render", r"(\d+)"),
    "porcelain_after": _label("Porcelain after render", r"(\d+)"),
    "store_before": _label("Store listing before", _SHA),
    "store_after": _label("Store listing after", _SHA),
    "store_files": _label("Store files", r"(\d+)"),
    "retained_before": _label("Retained-parent listing before", _SHA),
    "retained_after": _label("Retained-parent listing after", _SHA),
    "retained_files": _label("Retained-parent files", r"(\d+)"),
    "retained_set": _label("Manifest retained_set_sha256", _SHA),
    "consumption": _label("Consumption record sha256", _SHA),
    "fixture_manifest": _label("Fixture manifest sha256", _SHA),
    "terminal_state": _label("Terminal state", r"([A-Z_]+)"),
    "controls": _label("Controls", r"(\d+)"),
    "events": _label("Events", r"(\d+)"),
    "known_limitations": _label("Known limitations", r"(\d+)"),
    "origin_counts": _label("Origin counts", r"(\d+(?:/\d+){3})"),
    "category_counts": _label("Category counts", r"(\d+(?:/\d+){6})"),
    "reverified_rows": _label("Re-verified target-fetched rows", r"(\d+)"),
    "run_label_case": _label("Run label case", r"([a-z_]+)"),
}
FIGURE_LABELS: Final[dict[str, str]] = {
    "terminal_state": "terminal_state",
    "controls": "controls",
    "events": "events",
    "known_limitations": "known_limitations",
    "origin_counts": "origin_counts",
    "category_counts": "category_counts",
    "reverified_rows": "reverified_rows",
    "run_label_case": "run_label_case",
}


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
    # R82-P1: fixture-derived figures; a planted refusal gets None (refused before figures).
    try:
        figures = DRIVER["derived_figures"](
            _results(fixture), DRIVER["reverified_rows"](_inputs(fixture))
        )
    except DRIVER["_REFUSALS"]:
        figures = None
    return DRIVER["render_checked"](
        _inputs(fixture), store_roots=[fixture.store_root], figures=figures, **keywords
    )


def _counts(fixture: support.FixtureRender, text: str, figures: dict | None = None) -> dict:
    inputs = _inputs(fixture)
    if figures is None:
        # R82-P1: absent figures are a hit (CR78-IN-01), so derive them from the fixture.
        figures = DRIVER["derived_figures"](_results(fixture), DRIVER["reverified_rows"](inputs))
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


def uncalled_detectors(source: str) -> list[str]:
    """The sorted imported detectors that the source neither calls nor hands to `_guarded`.

    A detector counts as called when an `ast.Call` names it as its function, or when a
    `_guarded(...)` call passes it as the first positional argument (CR78-IN-02).
    """
    names = {name for group in DETECTOR_IMPORTS.values() for name in group}
    reached: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
            continue
        reached.add(node.func.id)
        first = node.args[0] if node.args else None
        if node.func.id == "_guarded" and isinstance(first, ast.Name):
            reached.add(first.id)
    return sorted(names - reached)


class _UnguardPercent(ast.NodeTransformer):
    """Replaces each `_guarded(percent_problems, ...)` call by the constant 0, in memory."""

    def __init__(self) -> None:
        self.replaced = 0

    def visit_Call(self, node: ast.Call) -> ast.AST:
        self.generic_visit(node)
        first = node.args[0] if node.args else None
        guarded = isinstance(node.func, ast.Name) and node.func.id == "_guarded"
        if guarded and isinstance(first, ast.Name) and first.id == "percent_problems":
            self.replaced += 1
            return ast.copy_location(ast.Constant(0), node)
        return node


def test_each_imported_detector_is_called(renders, monkeypatch) -> None:
    source = DRIVER_PATH.read_text(encoding="utf-8")
    assert uncalled_detectors(source) == []
    transformer = _UnguardPercent()
    tree = transformer.visit(ast.parse(source))
    assert transformer.replaced == 1
    assert uncalled_detectors(ast.unparse(tree)) == ["percent_problems"]
    modules = {
        "demo5_report_support": support,
        "test_demo5_report": test_demo5_report,
        "test_demo5_results_schema": test_demo5_results_schema,
        "test_demo5_semantics_table": test_demo5_semantics_table,
    }
    calls: dict[str, int] = {}

    def counting(name: str, original):
        def wrapper(*arguments, **keywords):
            calls[name] += 1
            return original(*arguments, **keywords)

        wrapper.__name__ = name
        return wrapper

    for module_name, group in DETECTOR_IMPORTS.items():
        for name in group:
            if name == "store_records":
                continue
            calls[name] = 0
            module = modules[module_name]
            monkeypatch.setattr(module, name, counting(name, getattr(module, name)))
    assert len(calls) == 11
    fixture = renders["retained_matching"]
    figures = DRIVER["derived_figures"](
        _results(fixture), DRIVER["reverified_rows"](_inputs(fixture))
    )
    result = DRIVER["render_checked"](
        _inputs(fixture), store_roots=[fixture.store_root], figures=figures
    )
    assert result.refusal is None
    assert {name: count for name, count in result.counts.items() if count} == {}
    assert {name: count for name, count in calls.items() if count < 1} == {}, calls


def _real_inputs() -> dict:
    if not STORE_ROOT.is_dir() or not (RETAINED_PARENT / RETAINED_CHILD).is_dir():
        pytest.skip(
            "the local v6.7 store or retained set is absent; it lives outside the repository "
            "(D78-08)"
        )
    return DRIVER["build_inputs"](
        store_root=STORE_ROOT,
        retained_child=RETAINED_PARENT / RETAINED_CHILD,
        repository_root=REPO_ROOT,
        run_id=RUN_ID,
    )


def _real_result():
    return DRIVER["render_checked"](
        _real_inputs(),
        store_roots=[STORE_ROOT, RETAINED_PARENT, REPO_ROOT],
        figures=DRIVER["PRE_REGISTERED"],
    )


def test_the_real_render_matches_the_pinned_sha256() -> None:
    result = _real_result()
    assert result.refusal is None
    assert result.sha256 == EXPECTED_RENDER_SHA256
    assert result.byte_size == EXPECTED_RENDER_BYTES


def test_two_real_renders_are_byte_identical_and_every_check_is_clean() -> None:
    first = _real_result()
    second = _real_result()
    assert first.refusal is None
    assert len(first.counts) == len(DRIVER["CHECK_NAMES"]) == 12
    assert {name: count for name, count in first.counts.items() if count} == {}
    assert first.figures == DRIVER["PRE_REGISTERED"]
    assert first.sha256 == second.sha256


def test_the_inputs_are_unchanged_by_the_render() -> None:
    _real_inputs()
    store_rows = DRIVER["listing"](STORE_ROOT)
    retained_rows = DRIVER["listing"](RETAINED_PARENT)
    result = _real_result()
    assert result.refusal is None
    store_after = DRIVER["listing"](STORE_ROOT)
    retained_after = DRIVER["listing"](RETAINED_PARENT)
    assert DRIVER["listing_digest"](store_rows) == STORE_LISTING_SHA256
    assert len(store_rows.splitlines()) == 11
    assert DRIVER["listing_digest"](retained_rows) == RETAINED_LISTING_SHA256
    assert len(retained_rows.splitlines()) == 14
    assert store_after == store_rows
    assert retained_after == retained_rows


def _record_values(text: str) -> tuple[dict[str, str], list[str]]:
    values: dict[str, str] = {}
    problems: list[str] = []
    lines = text.splitlines()
    for name, (prefix, pattern) in CITED_LINES.items():
        prefixed = sum(1 for line in lines if line.startswith(prefix))
        found = re.findall(pattern, text, flags=re.MULTILINE)
        if prefixed != 1 or len(found) != 1:
            problems.append(name)
        else:
            values[name] = found[0]
    return values, problems


def _sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _record_problems(text: str) -> list[str]:
    values, problems = _record_values(text)
    expected = {
        "render_sha256": EXPECTED_RENDER_SHA256,
        "render_bytes": str(EXPECTED_RENDER_BYTES),
        "store_before": STORE_LISTING_SHA256,
        "store_after": STORE_LISTING_SHA256,
        "store_files": "11",
        "retained_before": RETAINED_LISTING_SHA256,
        "retained_after": RETAINED_LISTING_SHA256,
        "retained_files": "14",
        "retained_set": RETAINED_SET_SHA256,
        "consumption": _sha256_of(CONSUMPTION_PATH),
        "fixture_manifest": _sha256_of(FIXTURE_MANIFEST_PATH),
    }
    for name, wanted in expected.items():
        if name in values and values[name] != wanted:
            problems.append(name)
    if "porcelain_before" in values and values["porcelain_before"] != values.get(
        "porcelain_after"
    ):
        problems.append("porcelain_after")
    for name, key in FIGURE_LABELS.items():
        if name in values and values[name] != str(DRIVER["PRE_REGISTERED"][key]):
            problems.append(name)
    for check in DRIVER["CHECK_NAMES"]:
        if text.splitlines().count(f"- Check `{check}`: `0`") != 1:
            problems.append("check " + check)
    blocks = re.findall(r"```text\n(.*?)```", text, flags=re.DOTALL)
    digests = ("store_before", "store_after", "retained_before", "retained_after")
    if len(blocks) != len(digests):
        problems.append("listing blocks")
    for block, name in zip(blocks, digests, strict=False):
        if name in values and DRIVER["listing_digest"](block) != values[name]:
            problems.append("listing " + name)
    return problems


def test_the_record_cites_the_pinned_render() -> None:
    text = RECORD_PATH.read_text(encoding="utf-8")
    assert _record_problems(text) == []
    flipped = "0" if EXPECTED_RENDER_SHA256[0] != "0" else "1"
    plant = text.replace(EXPECTED_RENDER_SHA256, flipped + EXPECTED_RENDER_SHA256[1:])
    assert "render_sha256" in _record_problems(plant)
    plant = text.replace("- Check `redaction`: `0`", "- Check `redaction`: `1`")
    assert "check redaction" in _record_problems(plant)


def test_the_record_holds_hashes_and_counts_only() -> None:
    text = RECORD_PATH.read_text(encoding="utf-8")
    roots = [STORE_ROOT, RETAINED_PARENT, REPO_ROOT]
    forbidden = (
        "(source: ",
        "#/",
        "derive:",
        report.LIMIT_NOT_PROMOTED,
        report.LIMIT_KEYLESS_CHAIN,
        report.LIMIT_ARTIFACT_PRESENCE,
        report.REVERIFIED,
        report.NOT_REVERIFIED,
        "claim_" + "mismatches",
    )

    def problems(candidate: str) -> list[str]:
        found: list[str] = []
        if citations.extract_claims(candidate) != ():
            found.append("claims")
        found += [f"forbidden {index}" for index, bit in enumerate(forbidden) if bit in candidate]
        if len(re.findall(r"```text\n", candidate)) != 4:
            found.append("fence count")
        for block in re.findall(r"```text\n(.*?)```", candidate, flags=re.DOTALL):
            row = r"^[0-9a-f]{64}  [A-Za-z0-9._/-]+$"
            if any(re.match(row, line) is None for line in block.splitlines()):
                found.append("fence row")
        if support.redaction_problems(candidate, store_roots=roots):
            found.append("redaction")
        return found

    assert problems(text) == []
    claim = citations.render_claim("x", "runs/a/manifest.json")
    assert "claims" in problems(text + "\n" + claim + "\n")
    assert problems(text + "\n" + report.LIMIT_KEYLESS_CHAIN + "\n") != []
