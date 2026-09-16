"""The reconciliation record rendered as the markdown Phase 21's contracts review will read.

**Why a rendering rather than a second document.** The tracked markdown under `docs/demo1a/` is
produced by `render_record_markdown` from the tracked JSON record and by nothing else, and
`::test_the_committed_markdown_equals_a_fresh_render` compares the committed bytes against a fresh
render of the committed record. An authored companion document would be free to drift from the
record every other test in this phase guards; a rendering cannot, because drift is a failing test.

**One row per population path (D20-02).** Section 7 carries exactly one table row for each of the
record's population paths -- not one per group, and not one per judged path. The 287 rows no
judgement slice has reached yet render as `unjudged` in the technical and final columns rather
than being omitted, because a reader counting rows must see the whole population and not only the
part this wave happened to judge.

**Cell escaping is a correctness property, not cosmetics.** A rationale carrying a pipe or a
newline would otherwise split one row into two, or shift every later cell one column left, and the
resulting table would misattribute a rationale to the wrong path while still looking like a valid
table. `::test_a_pipe_and_newline_in_a_rationale_stay_in_one_row` drives that case directly.

Reproduction (never a bare interpreter, T-1-28: a sibling worktree shadows `hayes_verify`):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_reconciliation_markdown.py
"""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_reconciliation as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

MARKDOWN_RELATIVE_PATH: Final[str] = "docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md"
RECORD_RELATIVE_PATH: Final[str] = "docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json"

# Pre-registered: the population is pinned at 289 by plan 20-01's own named test. Repeated here so
# that a renderer silently dropping a group's subsection fails on the count as well as on the set.
POPULATION_COUNT: Final[int] = 289

REVIEW_STATE: Final[str] = "AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER"

_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (.+)$", re.MULTILINE)


@pytest.fixture(scope="module")
def committed_record() -> dict:
    return json.loads((REPO_ROOT / RECORD_RELATIVE_PATH).read_bytes().decode("utf-8"))


@pytest.fixture(scope="module")
def rendered(committed_record: dict) -> str:
    return m.render_record_markdown(committed_record)


def _committed_markdown_bytes() -> bytes:
    """Raw bytes, never `read_text`: universal-newline translation would silently convert a CRLF
    back to LF and hide exactly the defect `::test_the_markdown_has_no_carriage_return` looks for.
    """
    return (REPO_ROOT / MARKDOWN_RELATIVE_PATH).read_bytes()


def _rows_section(text: str) -> str:
    """Everything after the section 7 heading. Scoped deliberately: population paths also appear
    in the capability figures and the scope-limitation counterparts, and a whole-document count
    would conflate a citation with a row."""
    marker = f"## {m.MARKDOWN_SECTION_TITLES[-1]}"
    assert marker in text, marker
    return text.split(marker, 1)[1]


def _row_paths(text: str) -> list[str]:
    """The first cell of every data row in section 7, in document order.

    Header rows and the `|---|` separators are skipped by inspecting the first cell rather than by
    counting lines, so a changed column count cannot make this silently read the wrong field.
    """
    paths: list[str] = []
    for line in _rows_section(text).splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        first = stripped.strip("|").split("|")[0].strip()
        if not first or first == "path" or set(first) <= set("-: "):
            continue
        paths.append(first)
    return paths


def test_the_committed_markdown_equals_a_fresh_render(committed_record: dict) -> None:
    """T-20-55. The tracked markdown is a rendering of the tracked record and nothing else.

    Compared as bytes against a fresh render of the committed JSON, so an edit to the markdown --
    or a change to the renderer that was never re-run -- fails here rather than reaching Phase 21's
    reviewer as a document that quietly disagrees with the record it claims to present.
    """
    expected = m.render_record_markdown(committed_record)
    if not expected.endswith("\n"):
        expected += "\n"
    assert _committed_markdown_bytes() == expected.encode("utf-8")


def test_the_markdown_has_no_carriage_return(rendered: str) -> None:
    """LF on disk and LF in the blob, like every other artifact this phase writes. Checked on the
    committed bytes and on the renderer's own output, because only the first would catch a
    checkout conversion and only the second would catch a renderer emitting CRLF itself."""
    assert b"\r" not in _committed_markdown_bytes()
    assert "\r" not in rendered


def test_every_population_path_appears_exactly_once_in_the_rows_section(
    rendered: str, committed_record: dict
) -> None:
    """D20-02, the whole point of the rendering. One row per path -- every path, exactly one row.

    Set equality plus a length check: the first would pass if a path were rendered twice, and the
    second would pass if one path were duplicated while another went missing.
    """
    paths = _row_paths(rendered)
    expected = [row["path"] for row in committed_record["rows"]]

    assert len(expected) == POPULATION_COUNT == committed_record["population_count"]
    assert len(paths) == POPULATION_COUNT, len(paths)
    assert sorted(paths) == sorted(expected)
    assert len(set(paths)) == len(paths), "a population path is rendered more than once"


def test_the_markdown_sections_are_the_declared_titles_in_order(rendered: str) -> None:
    """The seven level-2 headings are exactly the declared titles, in declared order. Equality
    rather than containment, so a section added without being declared, or a declared section the
    renderer never emits, both fail."""
    assert _HEADING_RE.findall(rendered) == list(m.MARKDOWN_SECTION_TITLES)
    assert len(m.MARKDOWN_SECTION_TITLES) == 7


def test_a_pipe_and_newline_in_a_rationale_stay_in_one_row(committed_record: dict) -> None:
    """A rationale carrying a pipe would otherwise shift every later cell one column left, and one
    carrying a newline would split a row in two -- in both cases producing a table that still
    parses while attributing a rationale to the wrong path.

    Driven on a deep copy: the committed record is never mutated.
    """
    mutated = copy.deepcopy(committed_record)
    judged = [row for row in mutated["rows"] if row["judgement"] is not None]
    assert judged, "the record carries no judged row to drive this case"

    row = judged[0]
    row["judgement"]["rationale"] = "alpha | beta\ngamma"

    rendered = m.render_record_markdown(mutated)
    matching = [
        line
        for line in _rows_section(rendered).splitlines()
        if line.strip().startswith("|") and line.strip().strip("|").split("|")[0].strip()
        == row["path"]
    ]
    assert len(matching) == 1, matching

    line = matching[0]
    assert "alpha \\| beta" in line
    assert "gamma" in line
    # And the row still renders the same number of columns as the header.
    header = next(
        candidate
        for candidate in _rows_section(rendered).splitlines()
        if candidate.strip().startswith("| path ")
    )
    assert line.count("|") - line.count("\\|") == header.count("|")


def test_the_markdown_states_the_record_is_not_reviewed_by_the_developer(rendered: str) -> None:
    """Whatever else a reader takes from this document, they must not take it for a reviewed one.
    The review state is carried verbatim, not paraphrased (CLAUDE.md, Human checkpoints)."""
    assert REVIEW_STATE in rendered


def test_the_cli_writes_both_the_record_and_the_markdown(tmp_path: Path) -> None:
    """One command writes the record and its rendering, so the two cannot be produced at different
    times from different inputs. Driven entirely under `tmp_path`: neither tracked artifact is
    touched by this test."""
    record_path = tmp_path / "record.json"
    markdown_path = tmp_path / "record.md"

    exit_code = m.main(
        ["--output", str(record_path), "--markdown-output", str(markdown_path)]
    )
    assert exit_code == 0
    assert record_path.is_file()
    assert markdown_path.is_file()

    written = json.loads(record_path.read_bytes().decode("utf-8"))
    expected = m.render_record_markdown(written)
    if not expected.endswith("\n"):
        expected += "\n"
    assert markdown_path.read_bytes() == expected.encode("utf-8")
    assert not markdown_path.with_name(markdown_path.name + ".tmp").exists()


def test_summary_only_writes_neither_file(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    """`--summary-only` builds and checks and writes nothing -- now including the markdown. A flag
    that wrote one of the two would make the pair drift apart exactly when it is being checked."""
    record_path = tmp_path / "record.json"
    markdown_path = tmp_path / "record.md"

    exit_code = m.main(
        [
            "--summary-only",
            "--output",
            str(record_path),
            "--markdown-output",
            str(markdown_path),
        ]
    )
    assert exit_code == 0
    assert not record_path.exists()
    assert not markdown_path.exists()

    # The summary itself is still printed, so the flag remains useful rather than merely inert.
    assert json.loads(capsys.readouterr().out)["population_count"] == POPULATION_COUNT
