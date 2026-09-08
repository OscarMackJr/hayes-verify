"""Plan `14-07` Task 2's resolver over `14-DEBT-CLOSURE.md` -- the final disposition record for
v1.0's 19 `tech_debt` items.

**Self-contained.** No private helper is imported from
`tests/test_governance_coverage_phase_seven_security.py` (Phase 13's own citation resolver) or from
`tests/test_governance_coverage_phase_fourteen_checkpoint.py` (plan `14-02`'s checkpoint gate).
Every constant and function below is declared fresh in this module's own namespace, copying the
**repaired semantics** those two files' own review history established -- CR-03 (a malformed row
raises rather than being silently dropped), CR-04 (a citation written inside a backtick span is
extracted, not discarded), WR-07 (a `../` traversal is caught by `Path.resolve()` containment, not
by a hopeful regex), and **WR-01's repair** (a row-shaped line inside a fenced code block is never
a row candidate, copying `tests/test_governance_coverage_phase_fourteen_checkpoint.py`'s
`_fenced_line_mask` semantics -- declared fresh here, not imported, per this module's own
self-containment design; `14-11` deliberately adds a fenced row-shaped line to
`14-DEBT-CLOSURE.md` as a live regression pin) -- in behaviour, not in code.

**What this gate proves.** `14-DEBT-CLOSURE.md`'s disposition table names, for every `discharged`
row, a `tests/<file>.py::<test_name>` citation. A citation is a sentence until something resolves
it: this module reads the citation, opens the named file, parses it with `ast`, and asserts a
function of that name is defined at module level there (an `ast.FunctionDef` or
`ast.AsyncFunctionDef` in the module's own top-level body) -- and, as of `14-10`, that the file's
own basename matches pytest's default `python_files` globs (`_matches_pytest_python_files`), a
*necessary but not sufficient* condition for pytest to collect it under the baseline command. It
also asserts every `accept` row carries a rationale that is not empty, and every
`requires-developer-disposition` row names a date and a next action -- so a row cannot close
Success Criterion 3 by assertion alone.

**What this gate does not prove.** A function defined at module level, in a file whose basename
matches `python_files`, is not proof that pytest would actually collect and run it -- that would
also require, among other things, the module to import cleanly and the function to take no
parameter pytest cannot resolve, conditions this static check does not evaluate. Proving those by
spawning a nested pytest collection run from inside this session is refused, and the refusal is
recorded with its reason in `_resolve_citation`'s own docstring, not merely here.

**What this gate does not do.** It does not judge whether an `accept` row's rationale is a *good*
rationale, and it does not execute any command the closure record cites as a reproducible-absence
check (`already-closed-deliberately` rows carrying no test citation, e.g. V1-14) -- those rows are
not covered by any of this file's four tests, by design: the resolver's job is citations that claim
to be tests, not every disposition value's own evidentiary shape.
"""

from __future__ import annotations

import ast
import fnmatch
import inspect
import re
from pathlib import Path
from typing import Final

import pytest

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PHASE_FOURTEEN_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "14-v1-0-debt-triage"
CLOSURE_PATH: Final[Path] = PHASE_FOURTEEN_DIR / "14-DEBT-CLOSURE.md"
TESTS_DIR: Final[Path] = REPO_ROOT / "tests"

_ALLOWED_DISPOSITIONS: Final[frozenset[str]] = frozenset(
    {
        "already-closed-deliberately",
        "discharged",
        "accept",
        "requires-developer-disposition",
    }
)

_ROW_LINE_PATTERN: Final[re.Pattern[str]] = re.compile(r"^\| V1-\d\d \|.*\|\s*$", re.MULTILINE)
_UNESCAPED_PIPE_PATTERN: Final[re.Pattern[str]] = re.compile(r"(?<!\\)\|")
_FENCE_RE: Final[re.Pattern[str]] = re.compile(r"^(`{3,}|~{3,})\s*$")

# A `tests/` path (word characters, `.`, `/`, `-` -- deliberately permissive, including `.` so a
# `../` traversal probe still matches the pattern rather than being rejected by the regex itself;
# WR-07's containment fix, not the regex, is what must catch a traversal) followed by `::` and a
# `test_...` identifier.
_CITATION_PATTERN: Final[re.Pattern[str]] = re.compile(r"tests/[\w./-]+\.py::test_[A-Za-z0-9_]+")
_BACKTICK_SPAN_PATTERN: Final[re.Pattern[str]] = re.compile(r"`([^`]*)`")
_ISO_DATE_PATTERN: Final[re.Pattern[str]] = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")


def _closure_document_text() -> str:
    return CLOSURE_PATH.read_text(encoding="utf-8")


def _split_row(line: str) -> tuple[str, ...]:
    """A markdown table row split on unescaped `|` only, matching Phase 13's own
    `_split_table_row` discipline -- a cell containing a shell pipe escapes it as `\\|`, and a
    naive split on every `|` would miscount such a row's cells."""
    cells = _UNESCAPED_PIPE_PATTERN.split(line)
    return tuple(cell.strip() for cell in cells[1:-1])


def _fenced_line_mask(lines: list[str]) -> list[bool]:
    """`True` at index `i` when `lines[i]` is either fence content or a fence delimiter line
    itself -- i.e. a line that must never be treated as a row candidate.

    WR-01's repair (`14-REVIEW.md`), copying
    `tests/test_governance_coverage_phase_fourteen_checkpoint.py::_fenced_line_mask`'s semantics
    exactly (declared fresh here, not imported, per this module's self-containment design): a line
    whose stripped text is a run of three or more backtick characters, or three or more tilde
    characters, opens a fence when none is open; while a fence is open, only a line whose stripped
    text is a run of the *same* fence character, of length greater than or equal to the opening
    run's length, closes it -- a shorter or differently-charactered run is ordinary fenced content,
    which is what makes nested fences of mismatched lengths resolve correctly rather than closing
    the outer fence early. A fence left open at end of document stays open for the rest of the
    document.
    """
    mask = [False] * len(lines)
    fence_char: str | None = None
    fence_len = 0
    for index, line in enumerate(lines):
        stripped = line.strip()
        if fence_char is None:
            match = _FENCE_RE.match(stripped)
            if match:
                fence_char = match.group(1)[0]
                fence_len = len(match.group(1))
                mask[index] = True
            continue
        mask[index] = True
        if stripped and set(stripped) == {fence_char} and len(stripped) >= fence_len:
            fence_char = None
            fence_len = 0
    return mask


def _closure_rows(document_text: str) -> tuple[tuple[str, str, str, str], ...]:
    """Every `V1-NN` row in `document_text`, split into `(id, item, disposition, evidence)`.

    CR-03's repair, generalised to this document's own row shape: a row that does not split into
    exactly 4 cells **raises** `AssertionError` rather than being silently dropped -- a row missing
    a cell (an unescaped `|` inside a citation's command example, for instance) must fail loudly,
    not vanish from the 19-row count.

    WR-01's repair: a row-shaped line inside a fenced code block (backtick- or tilde-delimited,
    including nested fences of mismatched lengths and a fence left unterminated at end of
    document) is never a row candidate -- see `_fenced_line_mask`.
    `test_the_closure_row_parser_ignores_rows_inside_a_fenced_block` is the check that proves this,
    in both directions: legs 1, 3 and 5 pin the inflation/fabrication direction across a plain
    fence, a duplicate-ID fence and a nested fence; leg 4 proves a real row after a closed fence is
    still found (no over-suppression); leg 6 proves CR-03's raise still fires for a genuinely
    unfenced malformed row while no longer firing for the same shape inside a fence.
    """
    all_lines = document_text.splitlines()
    fenced = _fenced_line_mask(all_lines)
    lines = [
        line
        for index, line in enumerate(all_lines)
        if not fenced[index] and _ROW_LINE_PATTERN.match(line)
    ]
    assert lines, "no V1-NN rows found in the closure record -- vacuous derivation"
    rows: list[tuple[str, str, str, str]] = []
    for line in lines:
        cells = _split_row(line)
        if len(cells) != 4:
            raise AssertionError(
                f"malformed closure row, expected 4 cells (ID | Item | Disposition | Evidence), "
                f"found {len(cells)}: {line!r}"
            )
        rows.append((cells[0], cells[1], cells[2], cells[3]))
    return tuple(rows)


def _rows() -> tuple[tuple[str, str, str, str], ...]:
    return _closure_rows(_closure_document_text())


def _backtick_spans(cell_text: str) -> tuple[tuple[int, int], ...]:
    return tuple(
        (match.start(1), match.end(1)) for match in _BACKTICK_SPAN_PATTERN.finditer(cell_text)
    )


def _inside_any_span(position: int, spans: tuple[tuple[int, int], ...]) -> bool:
    return any(start <= position < end for start, end in spans)


def _cell_citations(
    cell_text: str, *, discard_backtick_span_citations: bool = False
) -> frozenset[str]:
    """Every `tests/<path>.py::test_name` citation in `cell_text`, as whole `path::name` strings.

    `discard_backtick_span_citations`, when `True`, drops any citation whose match position falls
    inside a backtick-quoted span. **This parameter exists for exactly one purpose: this module's
    own mandatory RED capture, reproducing CR-04's original defect** (`_cell_citations` in
    `tests/test_governance_coverage_phase_seven_security.py` once discarded every citation written
    inside a command backtick span). It defaults to `False` and every call in this file's own four
    tests uses that default -- every citation in `14-DEBT-CLOSURE.md` is written inside backticks
    (Markdown convention for a code or test name), so a resolver that discarded backtick-span
    citations by default would validate nothing at all. See the RED-capture note in this module's
    own docstring history (recorded in `14-07-SUMMARY.md`) for the captured failure this parameter
    reproduces on demand.
    """
    spans = _backtick_spans(cell_text) if discard_backtick_span_citations else ()
    found: set[str] = set()
    for match in _CITATION_PATTERN.finditer(cell_text):
        if discard_backtick_span_citations and _inside_any_span(match.start(), spans):
            continue
        found.add(match.group(0))
    return frozenset(found)


_PYTEST_PYTHON_FILES_GLOBS: Final[tuple[str, ...]] = ("test_*.py", "*_test.py")


def _matches_pytest_python_files(basename: str) -> bool:
    """`True` when `basename` matches either of pytest's **default** `python_files` globs
    (`test_*.py`, `*_test.py`), matched case-sensitively via `fnmatch.fnmatchcase`.

    This is pytest's *default*, not a configured value: `pyproject.toml`'s
    `[tool.pytest.ini_options]` block (:25-28) declares only `testpaths` and `addopts`, no
    `python_files` override, so the default is what genuinely governs collection under this
    tree's baseline command. If a future `pyproject.toml` change adds a `python_files` override,
    this predicate becomes wrong -- and loudly so, because it is pinned directly by
    `test_the_python_files_predicate_discriminates_and_is_actually_called` (legs 1-3) against
    synthetic filename strings, not against the live configuration, so a drift is a test failure
    to investigate, not a silent divergence.

    `fnmatchcase` is stricter than pytest is on case-insensitive filesystems (e.g. Windows), a
    deliberate conservatism: every citation in `14-DEBT-CLOSURE.md` today, and every citation
    `14-11` adds, names a lowercase `test_*.py` file, so this conservatism never rejects a real
    citation in this tree.

    Matching is **necessary, not sufficient**, for pytest to collect a test from `basename` under
    the baseline command -- a matching file could still fail to import, or define no such
    function, or define it in a shape pytest does not collect as a test item.
    """
    return any(fnmatch.fnmatchcase(basename, glob) for glob in _PYTEST_PYTHON_FILES_GLOBS)


def _resolve_citation(citation: str) -> None:
    """Assert `citation` (a `tests/<path>.py::test_name` string) resolves to a function defined at
    module level, in a real file inside `tests/` whose basename also matches pytest's default
    `python_files` globs. Raises `AssertionError`, naming the citation and the reason, on a
    traversal escape, a missing file, a non-collectable basename, or a missing function --
    `ast.parse` is used for the function-definition check, not a text search, so a test name
    mentioned only in a docstring or a comment does not satisfy this.

    **Necessary, not sufficient.** This proves a module-level `ast.FunctionDef` or
    `ast.AsyncFunctionDef` of the cited name exists in a file pytest's default `python_files`
    globs would consider, via `_matches_pytest_python_files`
    (`test_the_python_files_predicate_discriminates_and_is_actually_called` proves that condition
    genuinely fires, and fires for its own reason, distinct from the pre-existing `ast` check).
    It does **not** prove pytest would actually collect and run the function.

    **The subprocess route is refused, in writing, with its reason.** Proving actual collection
    would mean spawning a nested pytest collection run, per citation, from inside this already
    running pytest session. That is refused: this tree pins a fixed `--basetemp=.pytest-temp`
    (`pyproject.toml:28`), shared by every pytest invocation in this working directory, so a
    nested run would collide with the running session's own live `tmp_path` and the two would
    delete each other's temporary state (`14-VALIDATION.md` § Concurrency hazard). The residual
    this leaves -- a cited function that is defined, correctly named, in a correctly-named file,
    and still not collectible for some other reason -- is accepted, not hidden."""
    file_part, separator, name = citation.partition("::")
    assert separator and name, f"citation has no ::name part: {citation}"
    candidate = (REPO_ROOT / file_part).resolve()
    assert candidate.is_relative_to(TESTS_DIR), (
        f"citation escapes tests/ after Path.resolve() (WR-07's containment fix): "
        f"{citation} resolves to {candidate}"
    )
    assert candidate.is_file(), f"citation names a file that does not exist: {citation}"
    assert _matches_pytest_python_files(candidate.name), (
        f"citation names a file whose basename does not match pytest's default python_files "
        f"globs {_PYTEST_PYTHON_FILES_GLOBS}, so pytest would never collect it: {citation}"
    )
    tree = ast.parse(candidate.read_text(encoding="utf-8"))
    defined = {
        node.name for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    assert name in defined, (
        f"citation names a function not defined at module level in {file_part}: {citation}"
    )


def _is_substantive_rationale(evidence: str) -> bool:
    """`True` when `evidence` carries content beyond whitespace and beyond a bare citation-shaped
    token -- CLAUDE.md's own "Threat models" rule requires an `accept` row to carry a rationale,
    not merely a disposition value repeated as a citation."""
    stripped = evidence.strip()
    without_citations = _CITATION_PATTERN.sub("", stripped)
    without_markup = re.sub(r"[`|]", "", without_citations).strip()
    return len(without_markup) >= 40


def _names_date_and_next_action(evidence: str) -> bool:
    """`True` when `evidence` contains an ISO-shaped date (`YYYY-MM-DD`) and the phrase
    "next action" (case-insensitive) -- the two things a `requires-developer-disposition` row must
    state per this plan's own Task 1 action text."""
    return bool(_ISO_DATE_PATTERN.search(evidence)) and "next action" in evidence.lower()


def _synthetic_row_line(row_id: str, item: str, disposition: str, evidence: str) -> str:
    return f"| {row_id} | {item} | {disposition} | {evidence} |"


# --- Tests ------------------------------------------------------------------------------------


def test_the_closure_record_covers_all_nineteen_items() -> None:
    """The same 19-row, 19-distinct-ID count `14-DEBT-CLOSURE.md` § 2 asserts of itself, re-derived
    here from this file's own parse -- so a row dropped between that section's prose and the table
    itself fails here too, not only in the document's own self-count command."""
    rows = _rows()
    ids = [row[0] for row in rows]
    assert len(ids) == 19, f"expected 19 V1-NN rows, found {len(ids)}: {ids}"
    assert len(set(ids)) == 19, f"duplicate V1-NN id(s) present: {ids}"
    bad = [
        (row_id, disposition)
        for row_id, _item, disposition, _evidence in rows
        if disposition not in _ALLOWED_DISPOSITIONS
    ]
    assert not bad, f"row(s) with a disposition outside the four allowed values: {bad}"


def test_every_discharged_row_cites_a_resolvable_test() -> None:
    """Every `discharged` row carries at least one citation, and every citation it carries resolves
    to a function defined at module level, in a file whose basename matches pytest's default
    `python_files` globs -- necessary conditions for pytest to collect it, proved by `ast` and by
    `_matches_pytest_python_files`, not sufficient proof that pytest actually would. The assertion
    message names the row ID and the unresolvable citation, per this plan's own acceptance
    criteria."""
    problems: list[str] = []
    for row_id, _item, disposition, evidence in _rows():
        if disposition != "discharged":
            continue
        citations = _cell_citations(evidence)
        if not citations:
            problems.append(f"{row_id}: discharged row carries no citation at all")
            continue
        for citation in citations:
            try:
                _resolve_citation(citation)
            except AssertionError as exc:
                problems.append(f"{row_id}: {citation} -- {exc}")
    assert not problems, f"discharged row(s) with an unresolvable or missing citation: {problems}"


def test_every_accept_row_carries_a_nonempty_rationale() -> None:
    """Every `accept` row's evidence cell carries substantive content -- more than whitespace, more
    than a bare citation-shaped token repeated back."""
    thin = [
        row_id
        for row_id, _item, disposition, evidence in _rows()
        if disposition == "accept" and not _is_substantive_rationale(evidence)
    ]
    assert not thin, f"accept row(s) without a substantive rationale: {thin}"


def test_every_pending_row_names_a_date_and_a_next_action() -> None:
    """Every `requires-developer-disposition` row names an ISO-shaped date and a next action. If
    there are no such rows this test passes trivially -- paired with the mandatory non-vacuity
    control in `test_the_closure_record_resolver_can_actually_fire`, which drives this same
    predicate against a synthetic row so an empty `pending` list here is never mistaken for
    coverage."""
    incomplete = [
        row_id
        for row_id, _item, disposition, evidence in _rows()
        if disposition == "requires-developer-disposition"
        and not _names_date_and_next_action(evidence)
    ]
    assert not incomplete, (
        f"pending row(s) missing an ISO date or a named 'next action': {incomplete}"
    )


def test_the_closure_record_resolver_can_actually_fire() -> None:
    """The non-vacuity gate, mandatory. Drives the parser and resolver against **synthetic** table
    text, asserting each of six fabrication shapes fails individually, plus one positive control
    that resolves -- so this module is not simply rejecting everything.
    """
    real_citation = (
        "tests/test_aa4_run_orchestration.py::"
        "test_every_sealed_record_passed_through_the_single_validation_site"
    )

    # Positive control: a real citation resolves cleanly, with no exception.
    _resolve_citation(real_citation)

    # Control 1: a `discharged` row citing a test file that does not exist at all.
    row1 = _synthetic_row_line(
        "V1-91",
        "synthetic control 1",
        "discharged",
        "closes via `tests/test_does_not_exist.py::test_nothing`.",
    )
    (row1_parsed,) = _closure_rows(row1)
    citations1 = _cell_citations(row1_parsed[3])
    assert citations1, "control 1 setup produced no citations to test against"
    assert any(_fails_to_resolve(c) for c in citations1), (
        "control 1 (nonexistent test file) did not fail to resolve as expected"
    )

    # Control 2: a `discharged` row citing a real file but a function name that file does not
    # define.
    row2 = _synthetic_row_line(
        "V1-92",
        "synthetic control 2",
        "discharged",
        "closes via `tests/test_aa4_run_orchestration.py::test_this_function_was_never_written`.",
    )
    (row2_parsed,) = _closure_rows(row2)
    citations2 = _cell_citations(row2_parsed[3])
    assert citations2, "control 2 setup produced no citations to test against"
    assert any(_fails_to_resolve(c) for c in citations2), (
        "control 2 (undefined function in a real file) did not fail to resolve as expected"
    )

    # Control 3: a `discharged` row with an entirely empty evidence cell.
    row3 = _synthetic_row_line("V1-93", "synthetic control 3", "discharged", "")
    (row3_parsed,) = _closure_rows(row3)
    citations3 = _cell_citations(row3_parsed[3])
    assert not citations3, "control 3 setup should have produced zero citations"

    # Control 4: an `accept` row whose evidence cell is whitespace-only.
    row4 = _synthetic_row_line("V1-94", "synthetic control 4", "accept", "   ")
    (row4_parsed,) = _closure_rows(row4)
    assert not _is_substantive_rationale(row4_parsed[3]), (
        "control 4 (whitespace-only accept cell) was wrongly accepted as substantive"
    )

    # Control 5: a citation using `../` to point outside `tests/` -- WR-07's traversal probe.
    traversal_citation = "tests/../../etc/passwd.py::test_nothing"
    assert _fails_to_resolve(traversal_citation), (
        "control 5 (traversal citation) did not fail to resolve as expected"
    )

    # Control 6: a row with the wrong column count -- must raise, not be silently dropped (CR-03).
    malformed_line = "| V1-95 | synthetic control 6 | discharged |"
    with pytest.raises(AssertionError, match="malformed closure row"):
        _closure_rows(malformed_line)

    # Non-vacuity control for test_every_pending_row_names_a_date_and_a_next_action: a synthetic
    # pending row missing its next-action phrase must be caught by the same predicate that test
    # calls, so an empty `requires-developer-disposition` set in the real document is never
    # mistaken for that test having covered anything.
    row7 = _synthetic_row_line(
        "V1-96", "synthetic control 7", "requires-developer-disposition", "presented 2026-09-08."
    )
    (row7_parsed,) = _closure_rows(row7)
    assert not _names_date_and_next_action(row7_parsed[3]), (
        "control 7 (pending row missing 'next action') was wrongly accepted as complete"
    )


def test_the_closure_row_parser_ignores_rows_inside_a_fenced_block() -> None:
    """WR-01 (`14-REVIEW.md`), the sibling defect to CR-01 in the checkpoint gate: a `V1-NN`
    row-shaped line inside a fenced code block must not be parsed as a real disposition row. Six
    legs, each asserted individually so a regression names exactly which shape broke.
    """
    row_a = _synthetic_row_line("V1-01", "Item A", "discharged", "closes via `tests/x.py::test_a`.")
    row_b = _synthetic_row_line("V1-02", "Item B", "accept", "a rationale, not a citation at all.")

    # Legs 1-2 (WR-01, the inflation direction; and the setup is real, not vacuous).
    fenced_impostor = _synthetic_row_line(
        "V1-91", "fenced impostor", "discharged", "closes via `tests/x.py::test_fake`."
    )
    leg1_doc = f"{row_a}\n{row_b}\n\n```\n{fenced_impostor}\n```\n"
    raw_row_shaped_lines = sum(
        1 for line in leg1_doc.splitlines() if _ROW_LINE_PATTERN.match(line)
    )
    assert raw_row_shaped_lines == 3, (
        "leg 2 (setup non-vacuity): the fixture must contain three row-shaped lines when scanned "
        "without fence awareness, or leg 1 could pass vacuously"
    )
    leg1_rows = _closure_rows(leg1_doc)
    leg1_ids = [row[0] for row in leg1_rows]
    assert len(leg1_rows) == 2, (
        f"leg 1 (WR-01 inflation direction): a fenced row-shaped line inflated the row count: "
        f"{leg1_ids}"
    )
    assert "V1-91" not in leg1_ids, (
        "leg 1 (WR-01 inflation direction): a fenced impostor row's ID was returned as real"
    )

    # Leg 3 (duplicate-ID direction). A fenced block repeats an ID that also appears as a real
    # row -- exactly one occurrence of that ID must survive the parse.
    fenced_duplicate = _synthetic_row_line(
        "V1-01", "fenced duplicate", "accept", "a fabricated duplicate of a real ID."
    )
    leg3_doc = f"{row_a}\n{row_b}\n\n```\n{fenced_duplicate}\n```\n"
    leg3_ids = [row[0] for row in _closure_rows(leg3_doc)]
    assert leg3_ids.count("V1-01") == 1, (
        f"leg 3 (duplicate-ID direction): a fenced block repeating a real row's ID inflated its "
        f"count: {leg3_ids}"
    )

    # Leg 4 (no over-suppression). A real row appearing after a closed fenced block is still
    # returned.
    row_c = _synthetic_row_line("V1-03", "Item C", "discharged", "closes via `tests/x.py::test_c`.")
    leg4_doc = f"{row_a}\n\n```\nno row-shaped line in here, just prose\n```\n\n{row_c}\n"
    leg4_ids = [row[0] for row in _closure_rows(leg4_doc)]
    assert leg4_ids == ["V1-01", "V1-03"], (
        f"leg 4 (no over-suppression): a real row after a closed fence went missing: {leg4_ids}"
    )

    # Leg 5 (nested fences). A four-backtick fence containing a three-backtick fence and a
    # row-shaped line -- that row must not be returned, and the inner fence must not
    # desynchronise the tracker and close the outer fence early.
    nested_impostor = _synthetic_row_line(
        "V1-92", "nested impostor", "discharged", "closes via `tests/x.py::test_nested`."
    )
    leg5_doc = (
        f"{row_a}\n\n"
        f"````\nouter fence opens\n\n```\ninner fence\n{nested_impostor}\n```\n\n"
        f"more outer content\n````\n"
    )
    leg5_ids = [row[0] for row in _closure_rows(leg5_doc)]
    assert leg5_ids == ["V1-01"], (
        f"leg 5 (nested fences): the inner three-backtick run desynchronised the tracker and "
        f"either closed the outer four-backtick fence early or dropped the real row: {leg5_ids}"
    )

    # Leg 6 (CR-03 preserved). A genuinely malformed unfenced row still raises; the same
    # malformed row inside a fence does not raise and is not returned.
    malformed_row = "| V1-95 | synthetic control 6 | discharged |"
    with pytest.raises(AssertionError, match="malformed closure row"):
        _closure_rows(malformed_row)

    leg6_fenced_doc = f"{row_a}\n\n```\n{malformed_row}\n```\n"
    leg6_ids = [row[0] for row in _closure_rows(leg6_fenced_doc)]
    assert leg6_ids == ["V1-01"], (
        f"leg 6 (fenced malformed): a malformed row inside a fence must not raise and must not "
        f"be counted: {leg6_ids}"
    )


def _fails_to_resolve(citation: str) -> bool:
    try:
        _resolve_citation(citation)
    except AssertionError:
        return True
    return False


_RETIRED_WORD_PATTERN: Final[re.Pattern[str]] = re.compile(r"\bcollected\b")


def test_the_citation_resolvers_own_claim_matches_what_it_enforces() -> None:
    """IN-01 (`14-REVIEW.md`): the resolver's own claim about what it proves must match what it
    actually enforces. Four legs, each asserted individually. `__doc__` attributes are read as
    attributes on the imported module and function objects -- never by grepping the file's text --
    so a comment or a string literal elsewhere in the file cannot satisfy this.
    """
    module_doc = __doc__ or ""
    test_doc = test_every_discharged_row_cites_a_resolvable_test.__doc__ or ""
    record_text = CLOSURE_PATH.read_text(encoding="utf-8")

    # Leg 1: the retired word is absent from this module's __doc__.
    assert not _RETIRED_WORD_PATTERN.search(module_doc), (
        "leg 1: the retired word 'collected' is present in this module's own __doc__"
    )
    # Leg 2: the retired word is absent from test_every_discharged_row_cites_a_resolvable_test's
    # own __doc__.
    assert not _RETIRED_WORD_PATTERN.search(test_doc), (
        "leg 2: the retired word 'collected' is present in "
        "test_every_discharged_row_cites_a_resolvable_test.__doc__"
    )
    # Leg 3: the retired word is absent from 14-DEBT-CLOSURE.md's own text.
    assert not _RETIRED_WORD_PATTERN.search(record_text), (
        "leg 3: the retired word 'collected' is present in 14-DEBT-CLOSURE.md's text"
    )
    # Leg 4 (non-vacuity): the replacement phrase is genuinely present in both __doc__ values --
    # without this, legs 1-3 would pass vacuously against an empty docstring.
    assert "defined at module level" in module_doc, (
        "leg 4 (non-vacuity): replacement phrase 'defined at module level' missing from this "
        "module's own __doc__"
    )
    assert "defined at module level" in test_doc, (
        "leg 4 (non-vacuity): replacement phrase 'defined at module level' missing from "
        "test_every_discharged_row_cites_a_resolvable_test.__doc__"
    )


def test_the_python_files_predicate_discriminates_and_is_actually_called() -> None:
    """IN-01's genuine strengthening (`14-REVIEW.md`), and this plan's own repair of its first
    draft's vacuous control (`<measured_facts>` items 5-7). Six legs, each asserted individually.
    Legs 1-3 drive `_matches_pytest_python_files` against synthetic filename strings only -- no
    real file is opened, so no leg can be satisfied by a coincidence of some real file's contents.
    Legs 4-6 pin the resolver's actual call site, behaviourally and structurally.
    """
    accepts = ("test_x.py", "test_aa4_run_orchestration.py", "x_test.py", "governance_test.py")
    rejects = (
        "aa4_suite_netblock.py",
        "conftest.py",
        "d8_closure_structural_map.py",
        "testing.py",
        "mytest.py",
        "test_x.txt",
        "test_x.py.bak",
    )

    # Leg 1 (accepts). Every collectable basename returns True.
    accept_results = [_matches_pytest_python_files(name) for name in accepts]
    assert accept_results == [True] * len(accepts), (
        f"leg 1 (accepts): a collectable basename was rejected: "
        f"{list(zip(accepts, accept_results))}"
    )

    # Leg 2 (rejects). Every non-collectable basename returns False. These are filename strings;
    # no file is opened, so no leg can be satisfied by a coincidence of some real file's contents.
    reject_results = [_matches_pytest_python_files(name) for name in rejects]
    assert reject_results == [False] * len(rejects), (
        f"leg 2 (rejects): a non-collectable basename was accepted: "
        f"{list(zip(rejects, reject_results))}"
    )

    # Leg 3 (not a constant function). Both tuples are non-empty and the predicate returned True
    # for at least one input and False for at least one -- catches a predicate stubbed to a
    # constant, which legs 1 and 2 taken separately would not.
    assert accepts and rejects, "leg 3 setup: both literal tuples must be non-empty"
    assert any(accept_results), "leg 3: predicate never returned True -- looks like a constant"
    assert not all(reject_results), (
        "leg 3: predicate never returned False -- looks like a constant"
    )

    # Leg 4 (behavioural call-site pin, the discriminator). This citation names a real file
    # (`tests/aa4_suite_netblock.py`) whose basename does NOT match python_files, and which also
    # does not define a module-level `test_nothing` -- the pre-existing check would fail on it
    # too. Only the new check produces a message containing `python_files`; match= is the entire
    # point.
    with pytest.raises(AssertionError, match="python_files"):
        _resolve_citation("tests/aa4_suite_netblock.py::test_nothing")

    # Leg 5 (the discriminator's other side). This citation names a real file whose basename DOES
    # match python_files, so the new check passes and the pre-existing "not defined at module
    # level" check is what fires instead -- proving the two messages are distinct and that each
    # citation fails for its own stated reason.
    with pytest.raises(AssertionError, match="not defined at module level"):
        _resolve_citation(
            "tests/test_aa4_run_orchestration.py::test_this_function_was_never_written"
        )

    # Leg 6 (structural call-site pin, subordinate to leg 4). Walk _resolve_citation's own source
    # and assert it contains a real call to _matches_pytest_python_files -- makes a silently
    # deleted call site visible even if someone were to reproduce leg 4's message elsewhere.
    tree = ast.parse(inspect.getsource(_resolve_citation))
    called = any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "_matches_pytest_python_files"
        for node in ast.walk(tree)
    )
    assert called, (
        "leg 6 (structural pin): _resolve_citation's own source contains no call to "
        "_matches_pytest_python_files"
    )
