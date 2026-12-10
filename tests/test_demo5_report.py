"""Phase 77 plan 02: the DEMO-5 Markdown report over the Phase 76 read model.

What this proves.
* D5RPT-01 / SC1 (D77-10..D77-14): every fixture render carries every section in order; the
  category sections follow the semantics table's order, read from data; an empty category says
  so; a control with no category gets the seventh section; the run header states the terminal
  state, reason code and stopped_at before the summary in every state.
* R77-P1 ("Read-model fields (Recommended)"): the control detail prints the support and the
  applicability dimensions, each value cited.
* D5TRACE-01 / SC2 (D77-01, D77-02, D77-04): every printed value is a claim that re-resolves
  against the store read from its tmp store root; planted drifts in a count, an outcome, a digest
  and a store byte are each caught; no digit stands outside a claim; pointers index the package
  by control id, not by manifest position; a derivation outside the registry is refused.
* D5LIM-01 / SC3 (D77-05..D77-09, AP77-01, AP77-03): the limitations section carries the four
  ruled statements verbatim and in order, with the four origin counts cited (zeros included),
  then the run record's own text, cited; the src sentences equal the discussion log's rows.
* The renderer's refusals: a value that could forge a claim (load-bearing, in memory), an
  unfilled display slot; no refusal or mismatch line carries the store root.

Every fixture comes from tests/demo5_run_fixtures.py through tests/demo5_report_support.py,
built under `tmp_path_factory`. Every plant is made in memory. Nothing outside the repository is
read, except that test 13 reads this phase's discussion log (in the repository) by content.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo5_report.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
import re
from pathlib import Path
from typing import Final

import demo5_report_support as support
import demo5_run_fixtures as runs
import pytest

from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_report as report
from hayes_verify import demo5_semantics as semantics

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
DISCUSSION_LOG: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "77-markdown-report-citations-limitations-redaction-determinism"
    / "77-DISCUSSION-LOG.md"
)
LIMITATIONS_HEADING: Final[str] = "## Limitations wording"
RULED_ROW_RE: Final[str] = r'^\| [^|]+ \| "([^"]+)"[^|]*\| ✓ \|$'

# ---------------------------------------------------------------------------------------------
# Pre-registered figures (77-02-PLAN.md section Pre-registered figures), never derived here.
# ---------------------------------------------------------------------------------------------

CONTROL_COUNT: Final[int] = 21
# Category counts in the table's category order.
CATEGORY_COUNTS: Final[dict[str, tuple[int, ...]]] = {
    "plain": (0, 5, 6, 0, 0, 10, 0),
    "retained": (0, 5, 5, 0, 1, 10, 0),
    "retained_matching": (0, 5, 5, 0, 1, 10, 0),
    "partial": (0, 5, 6, 0, 0, 10, 0),
    "blocked": (21, 0, 0, 0, 0, 0, 0),
    "failed": (21, 0, 0, 0, 0, 0, 0),
}
# Origin counts: synthetic fixture, target-fetched, mixed, supplied placeholder.
ORIGIN_COUNTS: Final[dict[str, tuple[int, ...]]] = {
    "plain": (17, 0, 0, 4),
    "retained": (14, 2, 1, 4),
    "retained_matching": (14, 2, 1, 4),
    "partial": (16, 0, 1, 4),
    "blocked": (0, 0, 0, 0),
    "failed": (0, 0, 0, 0),
}
EMPTY_COUNTS: Final[dict[str, int]] = {
    "plain": 4,
    "retained": 3,
    "retained_matching": 3,
    "partial": 4,
    "blocked": 6,
    "failed": 6,
}
SEALED_STATE: Final[tuple[object, ...]] = ("SEALED", None, None)
BLOCKED_STATE: Final[tuple[object, ...]] = ("BLOCKED", "SVC_BOUND_FILES_NOT_PINNED", "AUTHORIZED")
FAILED_STATE: Final[tuple[object, ...]] = ("FAILED", "SVC_FIXTURE_ASSEMBLY_REFUSED", "EVALUATING")
TERMINAL_FIGURES: Final[dict[str, tuple[object, ...]]] = {
    "plain": SEALED_STATE,
    "retained": SEALED_STATE,
    "retained_matching": SEALED_STATE,
    "partial": SEALED_STATE,
    "blocked": BLOCKED_STATE,
    "failed": FAILED_STATE,
}
RUN_STATE_DISPLAYS: Final[dict[str, str]] = {
    "plain": "Run sealed",
    "retained": "Run sealed",
    "retained_matching": "Run sealed",
    "partial": "Run sealed",
    "blocked": "Run blocked before evaluation (BLOCKED, SVC_BOUND_FILES_NOT_PINNED)",
    "failed": "Run did not complete (FAILED, SVC_FIXTURE_ASSEMBLY_REFUSED)",
}
ACCOUNTING_DISPLAYS: Final[dict[str, str]] = {
    "blocked": (
        "Not evaluated: the run stopped (BLOCKED, SVC_BOUND_FILES_NOT_PINNED) before this control"
    ),
    "failed": (
        "Not evaluated: the run stopped (FAILED, SVC_FIXTURE_ASSEMBLY_REFUSED) before this control"
    ),
}
SEALED_NAMES: Final[tuple[str, ...]] = ("plain", "retained", "retained_matching", "partial")
PLANTED_CONTROL: Final[str] = "EMS-CTRL-009"
EVALUATED_ENDINGS: Final[tuple[str, ...]] = (
    "/control_result/rationale/condition_codes",
    "/evaluator_output/unresolved_condition",
    "/evaluator_output/applicability_source",
    "/control_result/authority_gap_reason",
    "/evaluator_output/input_problem",
)

# ---------------------------------------------------------------------------------------------
# Fixtures and helpers.
# ---------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def renders(tmp_path_factory: pytest.TempPathFactory) -> dict[str, support.FixtureRender]:
    return support.build_fixture_renders(tmp_path_factory.mktemp("report_runs"))


def _dumps(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, indent=2).encode("utf-8") + b"\n"


def _rebound(
    records: runs.RunRecords, *, package: dict | None = None, terminal: dict | None = None
) -> runs.RunRecords:
    """Planted dicts re-serialised, the package digest rebound; no disk."""
    terminal_dict = json.loads(records.terminal) if terminal is None else terminal
    changes: dict = {}
    if package is not None:
        changes["package"] = _dumps(package)
        terminal_dict["package_sha256"] = hashlib.sha256(changes["package"]).hexdigest()
    changes["terminal"] = _dumps(terminal_dict)
    return records._replace(**changes)


def _code_of(call, *arguments, **keywords) -> str:
    with pytest.raises(report.ReportRefused) as raised:
        call(*arguments, **keywords)
    return raised.value.code


def _control(package: dict, control_id: str) -> dict:
    return next(c for c in package["controls"] if c["control_id"] == control_id)


def _run_id(records: runs.RunRecords) -> str:
    return json.loads(records.manifest)["run_id"]


def _categories() -> list[str]:
    return list(semantics.load_table()["categories"])


def _expected_counts(name: str) -> dict[str, int]:
    derive = citations.derive_citation
    expected = {
        derive("category_count", word): count
        for word, count in zip(_categories(), CATEGORY_COUNTS[name], strict=True)
    }
    for label, count in zip(report.ORIGIN_COUNT_ORDER, ORIGIN_COUNTS[name], strict=True):
        expected[derive("origin_count", label)] = count
    return expected


def _filled_origin_sentence(name: str) -> str:
    fragments = report.LIMIT_ORIGIN_COUNT_FRAGMENTS
    values = [str(CONTROL_COUNT)] + [str(count) for count in ORIGIN_COUNTS[name]]
    return fragments[0] + "".join(
        value + fragment for value, fragment in zip(values, fragments[1:], strict=True)
    )


def _claims_by_citation(lines: list[str]) -> dict[str, str]:
    return {
        claim["citation"]: claim["printed"]
        for claim in citations.extract_claims("\n".join(lines))
    }


def _control_block(text: str, control_id: str) -> list[str]:
    marker = citations.render_claim_value(control_id)
    heading = next(
        line
        for line in text.split("\n")
        if line.startswith("### Control **" + marker + "**")
    )
    return support.section(text, heading)


def section_problems(text: str) -> list[str]:
    """Each expected heading missing or doubled; `order` when all are present but misordered."""
    expected = [report.TITLE, report.HEADING_RUN, report.HEADING_SUMMARY]
    expected += ["## " + report.category_heading(word) for word in _categories()]
    expected += [report.HEADING_DETAIL] + ["### Control"] * CONTROL_COUNT
    expected += [report.HEADING_LIMITATIONS, report.HEADING_RECORD_TEXT]
    shapes = [
        "### Control" if line.startswith("### Control ") else line
        for line in support.headings(text)
    ]
    problems = [h for h in dict.fromkeys(expected) if shapes.count(h) != expected.count(h)]
    if not problems and shapes != expected:
        problems.append("order")
    return problems


def _category_headings(text: str) -> list[str]:
    lines = support.headings(text)
    start = lines.index(report.HEADING_SUMMARY) + 1
    end = lines.index(report.HEADING_DETAIL)
    return lines[start:end]


def order_problems(text: str, categories: list[str]) -> list[str]:
    """Each place the category sections depart from `categories`."""
    got = _category_headings(text)
    expected = ["## " + report.category_heading(word) for word in categories]
    if len(got) != len(expected):
        return [f"{len(got)} category sections for {len(expected)} categories"]
    return [f"{g} where {e}" for g, e in zip(got, expected, strict=True) if g != e]


def empty_section_problems(text: str) -> list[str]:
    """Each category section with no content at all."""
    return [
        heading
        for heading in _category_headings(text)
        if not [line for line in support.section(text, heading) if line.strip()]
    ]


def header_order_problems(text: str) -> list[str]:
    lines = text.split("\n")
    if lines.index(report.HEADING_RUN) > lines.index(report.HEADING_SUMMARY):
        return ["the run header follows the executive summary"]
    return []


def summary_count_problems(text: str, expected: dict[str, int]) -> list[str]:
    """The derivation argument of each summary count whose printed value is not `expected`."""
    printed = _claims_by_citation(support.section(text, report.HEADING_SUMMARY))
    problems = []
    for citation, count in expected.items():
        if printed.get(citation) != str(count):
            problems.append(citations.parse_derivation(citation)[1][0])
    return problems


def dimension_problems(
    block: list[str], control_id: str, evaluated: bool, accounting_index: int
) -> list[str]:
    """Each required dimension citation missing from one control's detail block (R77-P1)."""
    cited = list(_claims_by_citation(block))
    problems = []
    category = citations.derive_citation("category", control_id)
    if category not in cited:
        problems.append(category)
    if evaluated:
        endings: tuple[str, ...] = EVALUATED_ENDINGS
    else:
        endings = (f"/control_accounting/{accounting_index}/unresolved_condition",)
        if sum(1 for line in block if line.strip() == "- " + report.NOT_EVALUATED_OUTPUT) != 2:
            problems.append("not-evaluated output line")
    problems += [e for e in endings if not any(c.endswith(e) for c in cited)]
    return problems


def limitation_problems(values_text: str, sentence: str) -> list[str]:
    """Each ruled statement missing from the limitations section, or out of order."""
    body = "\n".join(support.section(values_text, report.HEADING_LIMITATIONS))
    statements = {
        "not promoted": report.LIMIT_NOT_PROMOTED,
        "keyless chain": report.LIMIT_KEYLESS_CHAIN,
        "origin counts": sentence,
        "artifact presence": report.LIMIT_ARTIFACT_PRESENCE,
    }
    problems = [name for name, statement in statements.items() if statement not in body]
    if not problems:
        positions = [body.index(statement) for statement in statements.values()]
        positions.append(body.index(report.HEADING_RECORD_TEXT))
        if positions != sorted(positions):
            problems.append("order")
    return problems


# ---------------------------------------------------------------------------------------------
# Tests.
# ---------------------------------------------------------------------------------------------


def test_every_fixture_render_has_every_section(renders) -> None:
    assert sorted(renders) == sorted(support.FIXTURE_NAMES)
    for name, fixture in renders.items():
        assert section_problems(fixture.text) == [], name
    text = renders["plain"].text
    planted = text.replace(report.HEADING_LIMITATIONS + "\n", "", 1)
    assert planted != text
    assert section_problems(planted) == [report.HEADING_LIMITATIONS]


def test_the_category_sections_follow_the_table_order(renders) -> None:
    categories = _categories()
    for name, fixture in renders.items():
        headings = _category_headings(fixture.text)
        assert headings == ["## " + report.category_heading(word) for word in categories], name
        assert headings[6] == "## No category", name
        assert order_problems(fixture.text, categories) == [], name
    swapped = [categories[1], categories[0], *categories[2:]]
    assert swapped != categories
    assert order_problems(renders["plain"].text, swapped) != []


def test_an_empty_category_says_so(renders) -> None:
    for name, fixture in renders.items():
        text = fixture.text
        assert text.split("\n").count(report.EMPTY_CATEGORY) == EMPTY_COUNTS[name], name
        body = [line for line in support.section(text, "## Blocked") if line.strip()]
        assert body == [report.EMPTY_CATEGORY], name
        summary = citations.extract_claims("\n".join(support.section(text, "## Executive summary")))
        prefix = citations.derive_citation("category_count", "x")[: -len("x")]
        assert sum(1 for c in summary if c["citation"].startswith(prefix)) == 7, name
        assert empty_section_problems(text) == [], name
    text = renders["plain"].text
    planted = text.replace(report.EMPTY_CATEGORY + "\n", "", 1)
    assert planted != text
    assert len(empty_section_problems(planted)) == 1


def test_a_no_category_control_has_its_own_section(renders) -> None:
    plain = renders["plain"].records
    package = json.loads(plain.package)
    terminal = json.loads(plain.terminal)
    planted_package = copy.deepcopy(package)
    result = _control(planted_package, PLANTED_CONTROL)["evaluator_output"]["control_result"]
    result["outcome"] = "NOT_APPLICABLE"
    result["rationale"]["condition_codes"] = []
    for row in terminal["control_accounting"]:
        if row["control_id"] == PLANTED_CONTROL:
            row["outcome"] = "NOT_APPLICABLE"
    planted = _rebound(plain, package=planted_package, terminal=terminal)
    assert planted.package != plain.package and planted.terminal != plain.terminal
    text = support.render(planted)
    no_category = "\n".join(support.section(text, "## No category"))
    assert citations.render_claim_value(PLANTED_CONTROL) in no_category
    derive = citations.derive_citation
    printed = _claims_by_citation(support.section(text, report.HEADING_SUMMARY))
    assert printed[derive("category_count", "criterion matched")] == "9"
    assert printed[derive("category_count", "no category")] == "1"
    assert report.claim_mismatches(
        text, records=support.records_map(planted), fixture_manifest=planted.fixture_manifest
    ) == []


def test_the_run_header_precedes_the_summary_in_every_state(renders) -> None:
    for name, fixture in renders.items():
        text = fixture.text
        assert header_order_problems(text) == [], name
        run_claims = _claims_by_citation(support.section(text, report.HEADING_RUN))
        state, reason, stopped = TERMINAL_FIGURES[name]
        figures = {"terminal_state": state, "reason_code": reason, "stopped_at": stopped}
        for field, value in figures.items():
            hits = [p for c, p in run_claims.items() if c.endswith("terminal.json#/" + field)]
            assert hits == [citations.render_claim_value(value)], (name, field)
        display = run_claims[citations.derive_citation("run_state_display")]
        assert display == citations.render_claim_value(RUN_STATE_DISPLAYS[name]), name
        if name in ACCOUNTING_DISPLAYS:
            claims = citations.extract_claims(text)
            prefix = citations.derive_citation("accounting_display", "x")[: -len("x")]
            shown = {c["printed"] for c in claims if c["citation"].startswith(prefix)}
            assert shown == {citations.render_claim_value(ACCOUNTING_DISPLAYS[name])}, name
            categories = {
                c["printed"] for c in claims if c["citation"].startswith("derive:category/")
            }
            assert categories == {citations.render_claim_value("unassessed")}, name
    lines = renders["blocked"].text.split("\n")
    run_start = lines.index(report.HEADING_RUN)
    summary_start = lines.index(report.HEADING_SUMMARY)
    summary_end = summary_start + 1
    while not lines[summary_end].startswith("## "):
        summary_end += 1
    moved = (
        lines[:run_start]
        + lines[summary_start:summary_end]
        + lines[run_start:summary_start]
        + lines[summary_end:]
    )
    planted = "\n".join(moved)
    assert planted != renders["blocked"].text
    assert header_order_problems(planted) != []


def test_the_summary_counts_are_the_pre_registered_ones(renders) -> None:
    for name, fixture in renders.items():
        assert summary_count_problems(fixture.text, _expected_counts(name)) == [], name
    text = renders["retained"].text
    citation = citations.derive_citation("category_count", "criterion matched")
    planted = text.replace(
        citations.render_claim(10, citation), citations.render_claim(11, citation), 1
    )
    assert planted != text
    assert summary_count_problems(planted, _expected_counts("retained")) == [
        "criterion matched"
    ]


def test_every_printed_value_re_resolves(renders) -> None:
    for name, fixture in renders.items():
        problems = support.mismatches(
            fixture.text, fixture.store_map, fixture.records, fixture.consumption
        )
        assert problems == [], (name, problems)
        cited = [claim["citation"] for claim in citations.extract_claims(fixture.text)]
        assert any(c.startswith(citations.DERIVE_PREFIX) for c in cited), name
        assert any(c.startswith("runs/") for c in cited), name


def test_a_planted_drift_is_caught(renders) -> None:
    # (a) a count.
    retained = renders["retained"]
    citation = citations.derive_citation("origin_count", "synthetic fixture")
    planted = retained.text.replace(
        citations.render_claim(14, citation), citations.render_claim(15, citation), 1
    )
    assert planted != retained.text
    problems = support.mismatches(planted, retained.store_map, retained.records)
    assert len(problems) == 1 and "printed 15 resolved 14" in problems[0], problems

    # (b) an outcome.
    plain = renders["plain"]
    package = json.loads(plain.records.package)
    k = [c["control_id"] for c in package["controls"]].index(PLANTED_CONTROL)
    outcome = citations.store_citation(
        _run_id(plain.records),
        "package.json",
        "controls",
        k,
        "evaluator_output",
        "control_result",
        "outcome",
    )
    original = citations.render_claim("PASS", outcome)
    assert original in plain.text
    planted = plain.text.replace(original, citations.render_claim("FAIL", outcome))
    assert planted != plain.text
    assert len(support.mismatches(planted, plain.store_map, plain.records)) == 1

    # (c) a digest.
    digest = next(
        claim
        for claim in citations.extract_claims(plain.text)
        if claim["citation"].endswith("terminal.json#/manifest_sha256")
    )
    value = json.loads(digest["printed"])
    changed = ("0" if value[0] != "0" else "1") + value[1:]
    planted = plain.text.replace(
        citations.render_claim(value, digest["citation"]),
        citations.render_claim(changed, digest["citation"]),
    )
    assert planted != plain.text
    assert len(support.mismatches(planted, plain.store_map, plain.records)) == 1

    # (d) a store byte.
    terminal_path = citations.store_citation(_run_id(plain.records), "terminal.json").split(
        "#"
    )[0]
    terminal = json.loads(plain.store_map[terminal_path])
    terminal["known_limitations"][0] = terminal["known_limitations"][0] + " (changed)"
    planted_map = dict(plain.store_map)
    planted_map[terminal_path] = _dumps(terminal)
    assert planted_map != plain.store_map
    problems = support.mismatches(plain.text, planted_map, plain.records)
    assert len(problems) == 1 and "#/known_limitations/0" in problems[0], problems


def test_no_number_stands_outside_a_claim(renders) -> None:
    for name, fixture in renders.items():
        assert re.search(r"\d", support.claim_free(fixture.text)) is None, name
    planted = renders["plain"].text + "14\n"
    assert re.search(r"\d", support.claim_free(planted)) is not None


def test_the_support_and_applicability_dimensions_are_cited(renders) -> None:
    for name in ("plain", "retained", "blocked"):
        fixture = renders[name]
        terminal = json.loads(fixture.records.terminal)
        for j, row in enumerate(terminal["control_accounting"]):
            control_id = row["control_id"]
            evaluated = row["accounting_state"] == "EVALUATED"
            assert evaluated == (name != "blocked"), (name, control_id)
            block = _control_block(fixture.text, control_id)
            assert dimension_problems(block, control_id, evaluated, j) == [], (name, control_id)
    block = _control_block(renders["plain"].text, PLANTED_CONTROL)
    planted = [line for line in block if not line.strip().startswith("- Input problem:")]
    assert planted != block
    assert dimension_problems(planted, PLANTED_CONTROL, True, 0) == [
        "/evaluator_output/input_problem"
    ]


def test_the_pointers_follow_the_package_order_not_the_manifest_order(renders) -> None:
    plain = renders["plain"].records
    package = json.loads(plain.package)
    reversed_package = copy.deepcopy(package)
    reversed_package["controls"] = list(reversed(package["controls"]))
    planted = _rebound(plain, package=reversed_package)
    assert planted.package != plain.package
    text = support.render(planted)
    manifest_ids = json.loads(plain.manifest)["control_ids"]
    shown = [
        json.loads(citations.extract_claims(line)[0]["printed"])
        for line in support.headings(text)
        if line.startswith("### Control ")
    ]
    assert shown == manifest_ids
    pointer = "#/controls/20/evaluator_output/control_result/outcome"
    block = _control_block(text, PLANTED_CONTROL)
    assert any(c.endswith(pointer) for c in _claims_by_citation(block))
    assert report.claim_mismatches(
        text, records=support.records_map(planted), fixture_manifest=planted.fixture_manifest
    ) == []


def test_the_limitations_carry_the_four_ruled_statements(renders) -> None:
    for name, fixture in renders.items():
        values_text = support.claim_values(fixture.text)
        sentence = _filled_origin_sentence(name)
        assert limitation_problems(values_text, sentence) == [], name
        body = "\n".join(support.section(values_text, report.HEADING_LIMITATIONS))
        assert "artifact presence is not operating effectiveness" in body.lower(), name
        record = _claims_by_citation(support.section(fixture.text, report.HEADING_RECORD_TEXT))
        fixture_claims = [c for c in record if c.endswith("fixture_statement")]
        assert len(fixture_claims) == 1, name
        if name in SEALED_NAMES:
            assert fixture_claims[0].endswith("package.json#/fixture_statement"), name
        else:
            assert fixture_claims[0] == citations.derive_citation("fixture_statement"), name
            assert record[fixture_claims[0]] == "null", name
        known = sorted(c.rsplit("#", 1)[1] for c in record if "#/known_limitations/" in c)
        assert known == ["/known_limitations/0", "/known_limitations/1"], name
    values_text = support.claim_values(renders["plain"].text)
    sentence = _filled_origin_sentence("plain")
    removals = {
        "not promoted": report.LIMIT_NOT_PROMOTED,
        "keyless chain": report.LIMIT_KEYLESS_CHAIN,
        "origin counts": sentence,
        "artifact presence": report.LIMIT_ARTIFACT_PRESENCE,
    }
    for label, statement in removals.items():
        planted = values_text.replace(statement, "", 1)
        assert planted != values_text, label
        assert limitation_problems(planted, sentence) == [label], label


def test_the_limitation_sentences_are_the_ruled_ones() -> None:
    text = DISCUSSION_LOG.read_bytes().decode("utf-8").replace("\r\n", "\n")
    body = text.split("\n" + LIMITATIONS_HEADING + "\n", 1)[1].split("\n## ", 1)[0]
    ruled = re.findall(RULED_ROW_RE, body, flags=re.MULTILINE)
    fragments = report.LIMIT_ORIGIN_COUNT_FRAGMENTS
    origin_sentence = fragments[0] + "".join(
        letter + fragment
        for letter, fragment in zip(("N", "a", "b", "c", "d"), fragments[1:], strict=True)
    )
    src = [
        report.LIMIT_NOT_PROMOTED,
        report.LIMIT_KEYLESS_CHAIN,
        origin_sentence,
        report.LIMIT_ARTIFACT_PRESENCE,
    ]
    assert ruled == src
    planted = report.LIMIT_KEYLESS_CHAIN.replace("every", "each", 1)
    assert planted != report.LIMIT_KEYLESS_CHAIN
    assert [*ruled[:1], planted, *ruled[2:]] != src


def _limitation_plant(records: runs.RunRecords, value: str) -> runs.RunRecords:
    terminal = json.loads(records.terminal)
    terminal["known_limitations"][0] = value
    planted = records._replace(terminal=_dumps(terminal))
    assert planted.terminal != records.terminal
    return planted


def test_a_value_that_could_forge_a_claim_is_refused(renders) -> None:
    plain = renders["plain"].records
    for value in ("a" + chr(96) + "b", "a" + "*" * 2 + "b"):
        planted = _limitation_plant(plain, value)
        assert _code_of(support.render, planted) == report.REPORT_VALUE_UNSAFE, value


def test_the_value_safety_rule_is_load_bearing(renders, monkeypatch) -> None:
    planted = _limitation_plant(renders["plain"].records, "a" + chr(96) + "b")
    assert _code_of(support.render, planted) == report.REPORT_VALUE_UNSAFE
    monkeypatch.setattr(report, "_value_safe", lambda rendered: True)
    assert isinstance(support.render(planted), str)
    monkeypatch.undo()
    assert _code_of(support.render, planted) == report.REPORT_VALUE_UNSAFE


def test_an_unfilled_display_placeholder_is_refused() -> None:
    slotted = "x " + report.REASON_CODE_SLOT
    assert _code_of(report._filled_display, slotted, None) == report.REPORT_DISPLAY_UNFILLED
    assert report._filled_display(slotted, "CODE") == "x CODE"
    assert report._filled_display(None, None) is None


def _root_forms(root: Path) -> list[str]:
    return [str(root), root.as_posix(), json.dumps(str(root))[1:-1]]


def test_no_refusal_or_mismatch_line_carries_the_store_root(renders) -> None:
    plain = renders["plain"]
    retained = renders["retained"]
    rooted = plain.store_root.as_posix() + "/runs/" + _run_id(plain.records)
    planted = plain.text + citations.render_claim(1, rooted + "/manifest.json#/run_id") + "\n"
    first = support.mismatches(planted, plain.store_map, plain.records)
    assert len(first) == 1 and "refused:" in first[0], first
    citation = citations.derive_citation("origin_count", "synthetic fixture")
    drift = retained.text.replace(
        citations.render_claim(14, citation), citations.render_claim(15, citation), 1
    )
    assert drift != retained.text
    second = support.mismatches(drift, retained.store_map, retained.records)
    assert len(second) == 1, second
    forms = _root_forms(plain.store_root) + _root_forms(retained.store_root)
    for line in first + second:
        for form in forms:
            assert form.lower() not in line.lower()


def test_a_derivation_outside_the_registry_is_refused(renders) -> None:
    plain = renders["plain"]
    for citation in ("derive:unknown_name", "derive:category/EMS-CTRL-999"):
        planted = plain.text + citations.render_claim(1, citation) + "\n"
        problems = support.mismatches(planted, plain.store_map, plain.records)
        assert len(problems) == 1, (citation, problems)
        assert report.REPORT_DERIVATION_UNKNOWN in problems[0], (citation, problems)


# ---------------------------------------------------------------------------------------------
# Phase 81 plan 03: CR77-IN-01 (docstring count), CR77-IN-02 (one content digest formula, D81-08)
# and CR77-IN-03 (a citation refusal re-raised as ReportRefused with its own code, D81-03).
# ---------------------------------------------------------------------------------------------

_NUMBER_WORD_LIST: Final[tuple[str, ...]] = (
    "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
    "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen",
    "nineteen", "twenty",
)  # fmt: skip
NUMBER_WORDS: Final[dict[str, int]] = {
    word: n for n, word in enumerate(_NUMBER_WORD_LIST, start=1)
}


def derivation_count_problems(doc: str, count: int) -> list[str]:
    """Each number word or digit run on a `DERIVATION_NAMES` line of `doc` that is not `count`,
    and one more when `twelve` appears anywhere in `doc`."""
    problems: list[str] = []
    for line in doc.splitlines():
        if "DERIVATION_NAMES" not in line:
            continue
        for token in re.findall(r"[A-Za-z]+|[0-9]+", line):
            value = int(token) if token.isdigit() else NUMBER_WORDS.get(token.lower())
            if value is not None and value != count:
                problems.append(f"miscount {value} on a DERIVATION_NAMES line")
    if "twelve" in doc:
        problems.append("the word twelve")
    return problems


def test_the_report_docstring_does_not_miscount_derivations() -> None:
    count = len(report.DERIVATION_NAMES)
    assert derivation_count_problems(report.__doc__, count) == []
    planted = "- Derivation names: the twelve names of `DERIVATION_NAMES`."
    assert len(derivation_count_problems(planted, 14)) == 2
    assert derivation_count_problems(planted.replace("twelve", "fourteen"), 14) == []


def _is_content_digest_call(node: ast.AST) -> bool:
    if not (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "sha256"
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "hashlib"
    ):
        return False
    return any(
        isinstance(inner, ast.Constant) and inner.value == "content_text"
        for argument in node.args
        for inner in ast.walk(argument)
    )


def content_digest_formula_count(sources: dict[str, str]) -> int:
    """The number of `hashlib.sha256(...)` calls over `content_text` across `sources`."""
    return sum(
        1
        for source in sources.values()
        for node in ast.walk(ast.parse(source))
        if _is_content_digest_call(node)
    )


def test_one_content_digest_formula() -> None:
    sources = {
        path.name: path.read_text(encoding="utf-8")
        for path in sorted(Path(report.__file__).parent.glob("demo5_*.py"))
    }
    assert content_digest_formula_count(sources) == 1
    assert report.labels.content_digest is labels.content_digest
    assert not hasattr(report, "hashlib")
    record = {"content_text": "x"}
    assert report._retained_digest_matches(record, labels.content_digest(record)) is True
    assert report._retained_digest_matches(None, "0" * 64) is False
    second = (
        "import hashlib\n\n\ndef second(record):\n"
        "    return hashlib.sha256(record['content_text'].encode('utf-8')).hexdigest()\n"
    )
    assert content_digest_formula_count({**sources, "planted": second}) == 2


def test_render_report_raises_only_report_refused(renders, monkeypatch) -> None:
    plain = renders["plain"].records

    def refuse(citation: str, records: object) -> object:
        raise citations.CitationRefused(citations.CITATION_NOT_IN_RUN_RECORDS, "planted")

    monkeypatch.setattr(citations, "resolve_store_citation", refuse)
    with pytest.raises(Exception) as raised:
        support.render(plain)
    exc = raised.value
    assert type(exc) is report.ReportRefused
    assert exc.code == citations.CITATION_NOT_IN_RUN_RECORDS
    assert str(exc) == citations.CITATION_NOT_IN_RUN_RECORDS + ": a citation was refused"
    assert type(exc.__cause__) is citations.CitationRefused
    # Disarm leg: the private body still raises the CitationRefused; only the wrapper translates.
    with pytest.raises(citations.CitationRefused):
        report._render_report(
            package=plain.package,
            manifest=plain.manifest,
            terminal=plain.terminal,
            events=plain.events,
            fixture_manifest=plain.fixture_manifest,
            retained_set=plain.retained,
            consumption=None,
        )
    monkeypatch.undo()
    assert support.render(plain) == renders["plain"].text
    # Contrast: a read-model refusal still propagates as its own class.
    terminal = json.loads(plain.terminal)
    digest = terminal["manifest_sha256"]
    terminal["manifest_sha256"] = digest[:-1] + ("1" if digest[-1] == "0" else "0")
    planted = plain._replace(terminal=_dumps(terminal))
    with pytest.raises(Exception) as contrast:
        support.render(planted)
    assert type(contrast.value) is report.read_model.ReadModelRefused
