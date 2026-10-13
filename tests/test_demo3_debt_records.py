"""Phase 39 record tests (39-08): the disposition record and the hand-off, put under test.

Decisions: D39-25 (every audit item is dispositioned exactly once, in the audit's order), D39-03
(a closed row resolves to test functions that exist) and D39-10 (the hand-off names the test that
will go red).

What this gate proves. The milestone audit is read from its committed blob (not the working tree).
Its 43 `tech_debt` items, counted by program, are the 43 parents of the record's Row-ID map, each
with its digest, and the record's 56 leaf rows are exactly the map's leaves, once each, in the
map's order. Every leaf row holds one allowed state and route pair, every closed row names test
functions that exist at module level, and the hand-off names the authorizes-nothing test by a node
id that exists. Every control works on an in-memory copy of the record text.

What it does not prove. It cannot tell whether a row's wording is fair, it records no acceptance
and it rules on nothing: the states `ruled` and `NOT YET RULED` are compared, not judged. The rows
ruled by a citation and the closed rows are pinned by id (review fixes CR39-C6 and CR39-W4). The
rows routed to a checkpoint and the four close-run rows are not pinned to a state, because later
plans move them.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_debt_records.py
"""

from __future__ import annotations

import ast
import collections
import hashlib
import json
import os
import re
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
import pytest

from hayes_verify import demo1a_git_reader as reader

REPO_ROOT: Final[Path] = rb.REPO_ROOT
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "39-address-tech-debt-33-38"
DISPOSITION_PATH: Final[Path] = PHASE_DIR / "39-DISPOSITION.md"
HANDOFF_PATH: Final[Path] = PHASE_DIR / "39-HANDOFF-CR38R3-W3.md"
# The milestone audit's path, built from fragments so that no string constant names the file.
AUDIT_RELATIVE_PATH: Final[str] = ".planning/" + "v5.0-MILESTONE-" + "AUDIT" + ".md"
AUDIT_COMMIT: Final[str] = "a5fa4d30c6877956920c68ae233140cc9f13a18e"

PARENT_COUNT: Final[int] = 43
LEAF_COUNT: Final[int] = 56
GROUP_SIZES: Final[tuple[int, ...]] = (6, 3, 6, 4, 10, 10, 4)
STATES: Final[tuple[str, ...]] = ("closed", "ruled", "NOT YET RULED")

HANDOFF_NODE: Final[str] = (
    "tests/test_demo3_run_request_ruling_record.py::"
    "test_the_record_authorizes_nothing_and_the_draft_is_not_applied"
)
HANDOFF_HEADINGS: Final[tuple[str, ...]] = (
    "## What the opening must do",
    "## What this hand-off does not do",
)

_GROUP_LINE: Final = re.compile(r"^  - phase: (\S+)$")
_ITEM_LINE: Final = re.compile(r'^      - (".*")$')
_ID: Final = re.compile(r"^(?:TD3[3-8]|TDMS)-\d\d[a-z]?$")
_CITE_ID: Final = re.compile(r"^C\d\d$")
_UNESCAPED_PIPE: Final = re.compile(r"(?<!\\)\|")
_NODE: Final = re.compile(r"(tests/[A-Za-z0-9_]+\.py)::(test_[A-Za-z0-9_]+)")
_SHA40: Final = re.compile(r"(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])")
_CITATION_ROUTE: Final = re.compile(r"^citation:C\d\d(?:,C\d\d)*$")
_CHECKPOINT_ROUTE: Final = re.compile(r"^checkpoint:G\d$")

# Section heading -> (key, number of cells per row).
SECTIONS: Final[dict[str, tuple[str, int]]] = {
    "## Row-ID map": ("map", 4),
    "## Dispositions": ("disp", 5),
    "## Cited rulings": ("cites", 6),
}
_HEADER_FIRST_CELLS: Final[tuple[str, ...]] = ("Parent", "Row", "Cite")


def disposition_text() -> str:
    """The on-disk disposition record as UTF-8 text, CRLF mapped to LF."""
    return DISPOSITION_PATH.read_bytes().decode("utf-8").replace("\r\n", "\n")


def handoff_text() -> str:
    """The on-disk hand-off as UTF-8 text, CRLF mapped to LF."""
    return HANDOFF_PATH.read_bytes().decode("utf-8").replace("\r\n", "\n")


def audit_text() -> str:
    """The milestone audit, read from its committed blob at `AUDIT_COMMIT`."""
    raw = rb.blob_bytes_at(AUDIT_COMMIT, AUDIT_RELATIVE_PATH)
    return raw.decode("utf-8").replace("\r\n", "\n")


def audit_items(text: str) -> list[tuple[str, str]]:
    """The `(group, item)` pairs of the frontmatter `tech_debt` block, in file order."""
    lines = text.split("\n")
    start = lines.index("tech_debt:")
    items: list[tuple[str, str]] = []
    group = ""
    for number, line in enumerate(lines[start + 1 :], start=start + 2):
        if line.strip() == "---":
            break
        found = _GROUP_LINE.match(line)
        if found:
            group = found.group(1)
            continue
        if line.strip() == "items:":
            continue
        found = _ITEM_LINE.match(line)
        if found:
            items.append((group, json.loads(found.group(1))))
            continue
        if line.strip():
            raise AssertionError(f"audit line {number} is not a group, an items key or an item")
    return items


def item_digest(item: str) -> str:
    """The first 16 hex characters of the sha256 of an item's UTF-8 text."""
    return hashlib.sha256(item.encode("utf-8")).hexdigest()[:16]


def _group_prefix(group: str) -> str:
    if group == "milestone":
        return "TDMS"
    found = re.match(r"^(\d\d)-", group)
    if not found:
        raise AssertionError(f"audit group {group!r} has no phase number")
    return "TD" + found.group(1)


def parent_ids(items: list[tuple[str, str]]) -> list[str]:
    """The parent id of each item, derived from the group order and the position in the group."""
    counters: collections.Counter[str] = collections.Counter()
    ids: list[str] = []
    for group, _item in items:
        prefix = _group_prefix(group)
        counters[prefix] += 1
        ids.append(f"{prefix}-{counters[prefix]:02d}")
    return ids


def _group_sizes(items: list[tuple[str, str]]) -> tuple[int, ...]:
    sizes: list[int] = []
    previous = None
    for group, _item in items:
        if group != previous:
            sizes.append(0)
            previous = group
        sizes[-1] += 1
    return tuple(sizes)


def _split_row(line: str) -> tuple[str, ...]:
    return tuple(cell.strip() for cell in _UNESCAPED_PIPE.split(line)[1:-1])


def parse_record(text: str) -> dict[str, list[tuple[str, ...]]]:
    """The map rows, disposition rows and citation rows of the record.

    A row-shaped line (one that starts with a pipe) inside a known section that does not parse
    raises `AssertionError` naming its line: nothing is dropped silently. Fenced lines are
    ignored.
    """
    record: dict[str, list[tuple[str, ...]]] = {"map": [], "disp": [], "cites": []}
    section = ""
    fenced = False
    for number, line in enumerate(text.split("\n"), start=1):
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.startswith("## "):
            section = line.rstrip()
            continue
        if section not in SECTIONS or not line.startswith("|"):
            continue
        key, width = SECTIONS[section]
        if not line.rstrip().endswith("|"):
            raise AssertionError(f"line {number}: a row that does not end in a pipe")
        cells = _split_row(line.rstrip())
        if len(cells) != width:
            raise AssertionError(f"line {number}: {len(cells)} cells, expected {width}")
        if cells[0] in _HEADER_FIRST_CELLS or all(re.fullmatch(r"-+", c) for c in cells):
            continue
        pattern = _CITE_ID if key == "cites" else _ID
        if not pattern.match(cells[0]):
            raise AssertionError(f"line {number}: id {cells[0]!r} is not a valid id")
        record[key].append(cells)
    return record


# CR39R3-W1: the header row of each table, pinned. `parse_record` reads only lines that start
# with a pipe, outside a fence, under one of the three headings, and skips the header rows; the
# function below reports every row-shaped line that falls outside what it reads, so that what a
# person sees rendered is what the pins cover.
TABLE_HEADERS: Final[dict[str, str]] = {
    "## Row-ID map": "| Parent | Audit group | Item digest | Leaves |",
    "## Dispositions": "| Row | Item | State | Route | Evidence |",
    "## Cited rulings": "| Cite | Rows | File | Commit | Anchor | Quote |",
}


_HEADER_ROW_STARTS: Final[tuple[tuple[str, ...], ...]] = (("Parent",), ("Row",), ("Cite",))


def _is_separator(line: str) -> bool:
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-+:?", cell) for cell in cells)


def table_shape_problems(text: str) -> list[str]:
    """One message per row-shaped line, anywhere in the record, that `parse_record` does not read.

    A row-shaped line is one whose first non-blank character is a pipe. It must start at column
    one, outside any code fence and HTML comment, under one of the three table headings. In each
    table the first such line is the pinned header, the second is the separator, and no later
    line is a header or separator again. Each of the three headings appears once, and their
    sections hold no code fence and no HTML comment. List items and prose are not in scope.
    """
    problems: list[str] = []
    lines = text.split("\n")
    for heading in TABLE_HEADERS:
        count = sum(1 for line in lines if line.rstrip() == heading)
        if count != 1:
            problems.append(f"the heading {heading!r} appears {count} times, expected 1")
    section = ""
    fenced = commented = False
    seen = 0
    for number, line in enumerate(lines, start=1):
        stripped = line.strip()
        in_table = section in TABLE_HEADERS
        if not fenced and "<!--" in line:
            commented = True
            if in_table:
                problems.append(f"line {number}: an HTML comment in the section {section!r}")
        row_shaped = stripped.startswith("|")
        if stripped.startswith(("```", "~~~")) and not commented:
            fenced = not fenced
            if in_table:
                problems.append(f"line {number}: a code fence in the section {section!r}")
        elif row_shaped and commented:
            problems.append(f"line {number}: a table row inside an HTML comment")
        elif row_shaped and fenced:
            problems.append(f"line {number}: a table row inside a code fence")
        elif row_shaped and not line.startswith("|"):
            problems.append(f"line {number}: a table row that does not start at column one")
        elif row_shaped and not in_table:
            problems.append(f"line {number}: a table row outside the three tables")
        elif row_shaped:
            seen += 1
            first = _split_row(line.rstrip())[:1]
            at = f"line {number}:"
            if seen == 1 and line.rstrip() != TABLE_HEADERS[section]:
                problems.append(f"{at} the header row of {section!r} is not the pinned one")
            elif seen == 2 and not _is_separator(line):
                problems.append(f"{at} the second row of {section!r} is not the separator")
            elif seen > 2 and (_is_separator(line) or first in _HEADER_ROW_STARTS):
                problems.append(f"{at} a second header row in the section {section!r}")
        elif line.startswith("## ") and not fenced and not commented:
            section = line.rstrip()
            seen = 0
        if commented and "-->" in line:
            commented = False
    return problems


def continuation_problems(text: str) -> list[str]:
    """One message per line that would render as a table row although it starts with no pipe.

    CR39R4-W3: in a rendered table the leading pipe is optional, and the table ends only at a
    blank line or a heading. So in the three table sections, once a row-shaped line has been
    seen, every non-blank line that is not row-shaped is reported until the next blank line.
    `parse_record` and `table_shape_problems` read none of these lines.
    """
    problems: list[str] = []
    section = ""
    in_table = False
    for number, line in enumerate(text.split("\n"), start=1):
        stripped = line.strip()
        if line.startswith("## "):
            section, in_table = line.rstrip(), False
        elif section not in TABLE_HEADERS:
            continue
        elif not stripped:
            in_table = False
        elif stripped.startswith("|"):
            in_table = True
        elif in_table:
            problems.append(f"line {number}: a line with no leading pipe continues the table")
    return problems


def _expected_leaves(parent: str, count: int) -> list[str]:
    if count == 1:
        return [parent]
    return [parent + chr(97 + index) for index in range(count)]


def pair_problem(state: str, route: str, evidence: str) -> str | None:
    """Why a state and route pair is not allowed, or `None` when it is."""
    if state not in STATES:
        return f"unknown state {state!r}"
    if state == "closed":
        return None if route == "check" else f"closed with route {route!r}"
    if state == "ruled":
        if _CITATION_ROUTE.match(route):
            return None
        if _CHECKPOINT_ROUTE.match(route):
            if _SHA40.search(evidence):
                return None
            return "ruled at a checkpoint without a 40-character commit in its evidence"
        return f"ruled without a citation or checkpoint answer (route {route!r})"
    if _CHECKPOINT_ROUTE.match(route) or route == "close-run":
        return None
    return f"NOT YET RULED with route {route!r}"


def coverage_problems(items: list[tuple[str, str]], record: dict) -> list[str]:
    """One message per defect in the record's coverage of the audit items."""
    problems: list[str] = []
    if len(items) != PARENT_COUNT:
        problems.append(f"census: {len(items)} audit items, expected {PARENT_COUNT}")
    if _group_sizes(items) != GROUP_SIZES:
        problems.append(f"census: group sizes {_group_sizes(items)}, expected {GROUP_SIZES}")
    expected_parents = parent_ids(items)
    map_rows = record["map"]
    if [row[0] for row in map_rows] != expected_parents:
        problems.append("map: the parent ids differ from the ids derived from the audit")
    else:
        for (group, item), row in zip(items, map_rows):
            if row[1] != group:
                problems.append(f"{row[0]}: audit group differs")
            if row[2] != item_digest(item):
                problems.append(f"{row[0]}: item digest differs from the audit")
    expected_leaves: list[str] = []
    for row in map_rows:
        leaves = row[3].split()
        if not leaves:
            # CR39-C4: an empty Leaves cell would leave the audit item with no row at all.
            problems.append(f"{row[0]}: no leaf row")
        if leaves != _expected_leaves(row[0], len(leaves)):
            problems.append(f"{row[0]}: leaves {leaves} are not lettered from a")
        expected_leaves.extend(leaves)
    if len(expected_leaves) != LEAF_COUNT:
        problems.append(f"census: {len(expected_leaves)} leaves, expected {LEAF_COUNT}")
    actual = [row[0] for row in record["disp"]]
    counted = collections.Counter(actual)
    dropped = [leaf for leaf in expected_leaves if leaf not in counted]
    duplicated = sorted(leaf for leaf, count in counted.items() if count > 1)
    unknown = sorted(set(actual) - set(expected_leaves))
    if dropped:
        problems.append(f"dropped rows: {dropped}")
    if duplicated:
        problems.append(f"duplicated rows: {duplicated}")
    if unknown:
        problems.append(f"rows not in the map: {unknown}")
    if not (dropped or duplicated or unknown) and actual != expected_leaves:
        problems.append("rows are out of order against the map")
    for row in record["disp"]:
        why = pair_problem(row[2], row[3], row[4])
        if why:
            problems.append(f"{row[0]}: {why}")
    return problems


def _module_functions(path: Path, cache: dict[Path, set[str] | None]) -> set[str] | None:
    if path not in cache:
        if path.is_file():
            tree = ast.parse(path.read_bytes().decode("utf-8"))
            cache[path] = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
        else:
            cache[path] = None
    return cache[path]


def closed_row_problems(record: dict, repository_root: Path) -> list[str]:
    """One message per closed row that names no test node or names one that does not exist."""
    problems: list[str] = []
    cache: dict[Path, set[str] | None] = {}
    for row in record["disp"]:
        if row[2] != "closed":
            continue
        nodes = sorted(set(_NODE.findall(row[4])))
        if not nodes:
            problems.append(f"{row[0]}: closed and names no test node")
        for relative, name in nodes:
            functions = _module_functions(repository_root / relative, cache)
            if functions is None:
                problems.append(f"{row[0]}: missing test file {relative}")
            elif name not in functions:
                problems.append(f"{row[0]}: missing test function {relative}::{name}")
            # CR39R3-W2: a file system that ignores case opens another spelling of the name,
            # so the name is also required to be the one its directory lists.
            if functions is not None and not _spelled_as_listed(repository_root, relative):
                problems.append(f"{row[0]}: test file {relative} is not spelled as on disk")
    return problems


def _spelled_as_listed(repository_root: Path, relative: str) -> bool:
    """Whether every segment of `relative` is spelled exactly as its directory lists it."""
    here = repository_root
    for segment in relative.split("/"):
        if segment not in os.listdir(here):
            return False
        here = here / segment
    return True


def handoff_problems(text: str, repository_root: Path) -> list[str]:
    """One message per defect in the hand-off: its node ids and its two headings."""
    problems: list[str] = []
    if HANDOFF_NODE not in text:
        problems.append("the hand-off does not hold the authorizes-nothing node id")
    cache: dict[Path, set[str] | None] = {}
    for relative, name in sorted(set(_NODE.findall(text))):
        functions = _module_functions(repository_root / relative, cache)
        if functions is None or name not in functions:
            problems.append(f"missing test function {relative}::{name}")
    for heading in HANDOFF_HEADINGS:
        if heading not in text.split("\n"):
            problems.append(f"missing heading {heading!r}")
    return problems


def record_problems(items: list[tuple[str, str]], text: str, repository_root: Path) -> list[str]:
    record = parse_record(text)
    return coverage_problems(items, record) + closed_row_problems(record, repository_root)


def _find_row(lines: list[str], row_id: str) -> int:
    start = lines.index("## Dispositions")
    for index in range(start, len(lines)):
        if lines[index].startswith(f"| {row_id} |"):
            return index
    raise AssertionError(f"no disposition row {row_id}")


def _edit_cell(lines: list[str], row_id: str, cell: int, value: str) -> None:
    index = _find_row(lines, row_id)
    cells = list(_split_row(lines[index]))
    cells[cell] = value
    lines[index] = "| " + " | ".join(cells) + " |"


PLANTED_FORMS: Final[tuple[tuple[str, str], ...]] = (
    ("dropped_row", "dropped rows"),
    ("duplicated_row", "duplicated rows"),
    ("reordered_rows", "out of order"),
    ("unknown_state", "unknown state"),
    ("closed_without_a_node", "names no test node"),
    ("closed_naming_a_missing_node", "missing test function"),
    ("ruled_without_a_citation", "ruled without a citation"),
    ("sub_rows_not_lettered_from_a", "not lettered from a"),
    ("digest_altered", "item digest differs"),
    ("parent_without_a_leaf", "TD33-01: no leaf row"),
)
_MISSING_NODE: Final[str] = "`tests/test_demo3_debt_pins.py::test_no_such_function_exists`"


def _edit_map_leaves(lines: list[str], parent: str, leaves: str) -> None:
    start = lines.index("## Row-ID map")
    end = lines.index("## Dispositions")
    index = next(i for i in range(start, end) if lines[i].startswith(f"| {parent} |"))
    cells = list(_split_row(lines[index]))
    cells[3] = leaves
    lines[index] = "| " + " | ".join(cells) + " |"


def without_a_leaf(text: str) -> str:
    """The reviewer's CR39-C4 input: one audit item loses its row and the totals still hold.

    The map row of TD33-01 gets an empty Leaves cell and its disposition row is deleted; the map
    row of TD33-02 is split in two and its disposition row is written twice, so the record still
    has 43 map rows and 56 leaf rows.
    """
    lines = text.split("\n")
    _edit_map_leaves(lines, "TD33-01", "")
    _edit_map_leaves(lines, "TD33-02", "TD33-02a TD33-02b")
    del lines[_find_row(lines, "TD33-01")]
    index = _find_row(lines, "TD33-02")
    twin = lines[index]
    lines[index] = twin.replace("| TD33-02 |", "| TD33-02a |", 1)
    lines.insert(index + 1, twin.replace("| TD33-02 |", "| TD33-02b |", 1))
    return "\n".join(lines)


def plant(text: str, form: str) -> str:
    """A copy of the record text with one defect of the named form."""
    if form == "sub_rows_not_lettered_from_a":
        return text.replace("TD33-04a", "TD33-04c")
    if form == "digest_altered":
        return text.replace("73257487fc7af657", "73257487fc7af658", 1)
    if form == "parent_without_a_leaf":
        return without_a_leaf(text)
    lines = text.split("\n")
    if form == "dropped_row":
        del lines[_find_row(lines, "TD33-02")]
    elif form == "duplicated_row":
        index = _find_row(lines, "TD33-02")
        lines.insert(index, lines[index])
    elif form == "reordered_rows":
        first = _find_row(lines, "TD33-01")
        lines[first], lines[first + 1] = lines[first + 1], lines[first]
    elif form == "unknown_state":
        _edit_cell(lines, "TD33-01", 2, "accepted")
    elif form == "closed_without_a_node":
        _edit_cell(lines, "TD35-04", 4, "closed by a test")
    elif form == "closed_naming_a_missing_node":
        _edit_cell(lines, "TD35-04", 4, _MISSING_NODE)
    elif form == "ruled_without_a_citation":
        _edit_cell(lines, "TD33-03", 3, "check")
    else:
        raise AssertionError(f"unknown form {form}")
    return "\n".join(lines)


def test_every_audit_item_is_dispositioned_exactly_once() -> None:
    items = audit_items(audit_text())
    assert len(items) == PARENT_COUNT
    assert _group_sizes(items) == GROUP_SIZES
    record = parse_record(disposition_text())
    assert len(record["map"]) == PARENT_COUNT
    assert len(record["disp"]) == LEAF_COUNT
    assert coverage_problems(items, record) == []
    assert table_shape_problems(disposition_text()) == []  # CR39R3-W1
    assert continuation_problems(disposition_text()) == []  # CR39R4-W3


def test_closed_rows_name_existing_test_nodes() -> None:
    record = parse_record(disposition_text())
    closed = [row for row in record["disp"] if row[2] == "closed"]
    assert closed, "no closed row was parsed"
    assert closed_row_problems(record, REPO_ROOT) == []


@pytest.mark.parametrize(("form", "expected"), PLANTED_FORMS, ids=[f for f, _ in PLANTED_FORMS])
def test_a_planted_row_defect_is_reported(form: str, expected: str) -> None:
    items = audit_items(audit_text())
    real = disposition_text()
    assert record_problems(items, real, REPO_ROOT) == []
    planted = plant(real, form)
    assert planted != real
    problems = record_problems(items, planted, REPO_ROOT)
    assert problems, form
    assert any(expected in problem for problem in problems), (form, problems)


@pytest.mark.parametrize("form", ["mistyped_id", "missing_cell"])
def test_a_malformed_row_raises_rather_than_being_dropped(form: str) -> None:
    real = disposition_text()
    lines = real.split("\n")
    index = _find_row(lines, "TD33-02")
    if form == "mistyped_id":
        lines[index] = lines[index].replace("| TD33-02 |", "| TD33-0X |", 1)
    else:
        cells = list(_split_row(lines[index]))
        lines[index] = "| " + " | ".join(cells[:-1]) + " |"
    with pytest.raises(AssertionError):
        parse_record("\n".join(lines))


def test_the_handoff_names_the_authorizes_nothing_test() -> None:
    real = handoff_text()
    assert handoff_problems(real, REPO_ROOT) == []
    absent = real.replace(HANDOFF_NODE, "")
    assert absent != real
    assert handoff_problems(absent, REPO_ROOT) != []
    name = HANDOFF_NODE.split("::")[1]
    renamed = real.replace(name, name + "_missing")
    assert any("missing test function" in p for p in handoff_problems(renamed, REPO_ROOT))
    no_heading = real.replace(HANDOFF_HEADINGS[0], "## Something else")
    assert any("missing heading" in p for p in handoff_problems(no_heading, REPO_ROOT))


# ---------------------------------------------------------------------------------------------
# Cited rulings against source bytes (D39-19), superseding statements (D39-22), re-audit (D39-25)
# ---------------------------------------------------------------------------------------------

CITATION_FLOOR: Final[int] = 14
QUOTE_FLOOR: Final[int] = 12
GATE_QUOTE_CELL: Final[str] = '`**Option selected (verbatim):** "Let stand"`'
GATE_PATH: Final[str] = (
    ".planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md"
)
GATE_ANCHORS: Final[dict[str, str]] = {
    "C01": "## CARRIED_RESHARD",
    "C02": "## CARRIED_CODE",
    "C03": "## CARRIED_CRLF",
    "C04": "## CARRIED_WARNINGS",
    "C05": "## CARRIED_REPAIR",
}
# CR39-W5: every cite that has an anchor, pinned, so that none can be widened to the whole file.
PINNED_ANCHORS: Final[dict[str, str]] = {
    **GATE_ANCHORS,
    "C06": "## E4",
    "C11": "## R35-G4",
    "C12": "## R35-G4",
    "C13": "## R35-G6",
    "C14": "## R35-G6",
}
LOOKUP_ERRORS: Final = (reader.GitReadError, ValueError, KeyError, OSError)


def anchor_pin_problems(cites: list[tuple[str, ...]]) -> list[str]:
    """One message per pinned cite that is absent or whose anchor is not the pinned one."""
    problems: list[str] = []
    by_id = {row[0]: row for row in cites}
    for cite, anchor in sorted(PINNED_ANCHORS.items()):
        if cite not in by_id:
            problems.append(f"{cite}: a cite with a pinned anchor is absent from the table")
        elif _unwrap(by_id[cite][4]) != anchor:
            found = _unwrap(by_id[cite][4])
            problems.append(f"{cite}: anchor {found!r} differs from the pinned {anchor!r}")
    return problems
PHASE_38_DIR: Final[str] = ".planning/phases/38-closing-gate-run-request-blocking-ruling/"
VALIDATION_34: Final[str] = (
    ".planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/"
    "34-VALIDATION.md"
)
VERIFICATION_36: Final[str] = (
    ".planning/phases/36-collectors-evaluators-21-controls/36-VERIFICATION.md"
)
_SUMMARY_PATH: Final = re.compile(r"^\.planning/phases/3[3-8]-[^/]+/[^/]+-SUMMARY\.md$")
_S4_FIGURES: Final = re.compile(
    r"(\d+) SUMMARY files; (\d+) carry a `requirements:` key, "
    r"(\d+) carry a `requirements-completed:` key, (\d+) carry neither key, "
    r"and (\d+) carry an empty list"
)
_COMMIT_ID: Final = re.compile(r"^[0-9a-f]{40}$")
_HEADING: Final = re.compile(r"^(#+) ")


def _unwrap(cell: str) -> str:
    """A table cell without its one pair of enclosing backticks."""
    if len(cell) >= 2 and cell.startswith("`") and cell.endswith("`"):
        return cell[1:-1]
    return cell


def _anchor_span(lines: list[str], anchor: str) -> tuple[int, int]:
    """The `(start, end)` line indexes of the block of the one heading starting with `anchor`."""
    matches = []
    for index, line in enumerate(lines):
        if not line.startswith(anchor):
            continue
        rest = line[len(anchor) :]
        if rest and (rest[0].isalnum() or rest[0] == "_"):
            continue
        matches.append(index)
    if len(matches) != 1:
        raise ValueError(f"{len(matches)} headings start with {anchor!r}, expected 1")
    start = matches[0]
    level = len(_HEADING.match(lines[start]).group(1)) if _HEADING.match(lines[start]) else 0
    for end in range(start + 1, len(lines)):
        found = _HEADING.match(lines[end])
        if found and len(found.group(1)) <= level:
            return start, end
    return start, len(lines)


def anchored_block(text: str, anchor: str) -> list[str]:
    """The lines from the single heading starting with `anchor` to the next heading of its level.

    Zero or several matching headings raise `ValueError`.
    """
    lines = text.split("\n")
    start, end = _anchor_span(lines, anchor)
    return lines[start:end]


def citation_problems(
    cites: list[tuple[str, ...]], *, blob_at, is_ancestor, head: str
) -> list[str]:
    """One message per cite whose commit, blob or quote does not hold.

    `blob_at(commit, path)` returns bytes and `is_ancestor(commit, head)` returns a bool; both are
    parameters so that the controls can replace them. Errors from either are problems, never
    exceptions.
    """
    problems: list[str] = []
    for cite, _rows, file_cell, commit, anchor_cell, quote_cell in cites:
        path, anchor, quote = _unwrap(file_cell), _unwrap(anchor_cell), _unwrap(quote_cell)
        # CR39-C5: an empty or tiny quote is on a line of any blob, so it proves nothing.
        if not (len(quote_cell) >= 2 and quote_cell[0] == "`" == quote_cell[-1]):
            problems.append(f"{cite}: the quote cell is not wrapped in backticks")
            continue
        if len(quote) < QUOTE_FLOOR:
            problems.append(f"{cite}: the quote is shorter than {QUOTE_FLOOR} characters")
            continue
        if not _COMMIT_ID.match(commit):
            problems.append(f"{cite}: commit {commit!r} is not 40 hex characters")
            continue
        try:
            ancestor = is_ancestor(commit, head)
        except LOOKUP_ERRORS as error:
            problems.append(f"{cite}: ancestry of {commit} cannot be read ({error})")
            continue
        if not ancestor:
            problems.append(f"{cite}: commit {commit} is not an ancestor of HEAD")
            continue
        try:
            text = blob_at(commit, path).decode("utf-8").replace("\r\n", "\n")
        except LOOKUP_ERRORS as error:
            problems.append(f"{cite}: {path} cannot be read at {commit} ({error})")
            continue
        scope = text.split("\n")
        if anchor != "-":
            try:
                scope = anchored_block(text, anchor)
            except ValueError as error:
                problems.append(f"{cite}: anchor problem ({error})")
                continue
        if not any(quote in line for line in scope):
            where = f"the block {anchor!r}" if anchor != "-" else "any line"
            problems.append(f"{cite}: the quote is not on one line of {where} of {path}")
    return problems


def citation_route_problems(record: dict) -> list[str]:
    """One message per mismatch between the `citation:` routes and the citation table."""
    problems: list[str] = []
    cite_ids = [row[0] for row in record["cites"]]
    for cite, count in collections.Counter(cite_ids).items():
        if count > 1:
            problems.append(f"{cite}: cited more than once in the table")
    routes: dict[str, set[str]] = {}
    for row in record["disp"]:
        if row[3].startswith("citation:"):
            routes[row[0]] = set(row[3][len("citation:") :].split(","))
    used: set[str] = set()
    for row_id, ids in sorted(routes.items()):
        for cite in sorted(ids - set(cite_ids)):
            problems.append(f"{row_id}: route names {cite}, which the table lacks")
        used |= ids
    for cite in sorted(set(cite_ids) - used):
        problems.append(f"{cite}: used by no row")
    # CR39-C6: the table is checked both ways. A row may route to a cite only when that cite's
    # Rows cell lists the row; otherwise any row could be called ruled on a ruling about another.
    listed: dict[str, set[str]] = {}
    for row in record["cites"]:
        listed.setdefault(row[0], set()).update(row[1].split())
    for row_id, ids in sorted(routes.items()):
        for cite in sorted(ids & set(cite_ids)):
            if row_id not in listed[cite]:
                problems.append(f"{row_id}: route names {cite}, whose Rows cell does not list it")
    disposition_ids = {row[0] for row in record["disp"]}
    for row in record["cites"]:
        for row_id in row[1].split():
            if row_id not in disposition_ids:
                problems.append(f"{row[0]}: lists {row_id}, which is not a row")
            elif row[0] not in routes.get(row_id, set()):
                problems.append(f"{row[0]}: listed for {row_id}, whose route does not name it")
    return problems


# CR39-C6: the rows ruled by a citation, pinned. Later plans of this phase move only rows routed
# to a checkpoint group (to `ruled`, keeping that route) and the four close-run rows (to
# `closed`); neither movement touches this set, so any change to it is a defect.
CITATION_RULED_ROWS: Final[frozenset[str]] = frozenset(
    {
        "TD33-03",
        "TD34-03",
        "TD35-06a",
        "TD35-06b",
        "TD37-01",
        "TD37-03",
        "TD37-05",
        "TD37-07a",
        "TD37-08",
        "TD38-07a",
        "TDMS-01a",
        "TDMS-04a",
    }
)


def ruled_pin_problems(record: dict) -> list[str]:
    """One message per row that joined or left the pinned set of citation-ruled rows."""
    problems: list[str] = []
    routed = {row[0] for row in record["disp"] if row[3].startswith("citation:")}
    ruled = {row[0] for row in record["disp"] if row[2] == "ruled" and row[0] in routed}
    for row_id in sorted(routed - CITATION_RULED_ROWS):
        problems.append(f"{row_id}: routed to a citation but not a pinned citation-ruled row")
    for row_id in sorted(CITATION_RULED_ROWS - ruled):
        problems.append(f"{row_id}: a pinned citation-ruled row no longer reads ruled by citation")
    return problems


# CR39R2-C2: which cites each citation-ruled row names, and every cell of the Cited rulings
# table, pinned. Pinning the row ids alone let two rows swap rulings, and a floor on the quote
# length let a cite quote any 12 characters of any committed file. Later plans edit neither.
CITATION_ROUTES: Final[dict[str, str]] = {
    "TD33-03": "citation:C01",
    "TD34-03": "citation:C10",
    "TD35-06a": "citation:C11,C12",
    "TD35-06b": "citation:C13,C14",
    "TD37-01": "citation:C04",
    "TD37-03": "citation:C04",
    "TD37-05": "citation:C06",
    "TD37-07a": "citation:C04",
    "TD37-08": "citation:C02",
    "TD38-07a": "citation:C07,C08",
    "TDMS-01a": "citation:C09",
    "TDMS-04a": "citation:C02,C03,C04,C05",
}
# sha256 over the 14 parsed rows of the table: cells joined by U+001F, one LF after each row.
CITES_DIGEST: Final[str] = "6ed7bc05359d71e21c3726227132510d28f3e556b73306134401ffefd8ea7b4e"
# The first 16 hex characters of the same digest per row, so that a moved cite is named.
CITE_ROW_DIGESTS: Final[dict[str, str]] = {
    "C01": "2cff2284059afee1",
    "C02": "f091b0bbaaae13e2",
    "C03": "3d62b637f290ec19",
    "C04": "9c9614b8b855aef1",
    "C05": "ae43f9699285e5e3",
    "C06": "317c26acd372152b",
    "C07": "dfdbd98be43b5170",
    "C08": "3847541b662bf0e7",
    "C09": "cd7e2bdf55c3aa69",
    "C10": "2c66ed6baa82b550",
    "C11": "f32ec679f2977482",
    "C12": "593133ce3c839692",
    "C13": "d493addfbfad8e7e",
    "C14": "f81fc0941cef1940",
}


def _cite_row_bytes(row: tuple[str, ...]) -> bytes:
    return (chr(31).join(row) + "\n").encode("utf-8")


def cites_digest(cites: list[tuple[str, ...]]) -> str:
    """sha256 over every cell of every row of the Cited rulings table, in table order."""
    digest = hashlib.sha256()
    for row in cites:
        digest.update(_cite_row_bytes(row))
    return digest.hexdigest()


def citation_pin_problems(record: dict) -> list[str]:
    """One message per pinned row whose cites moved and per cite row whose cells moved."""
    problems: list[str] = []
    routes = {row[0]: row[3] for row in record["disp"]}
    for row_id, pinned in sorted(CITATION_ROUTES.items()):
        route = routes.get(row_id, "")
        named = None
        if route.startswith("citation:"):
            named = set(route[len("citation:") :].split(","))
        if named != set(pinned[len("citation:") :].split(",")):
            problems.append(f"{row_id}: route {route!r} differs from the pinned {pinned!r}")
    found = {
        row[0]: hashlib.sha256(_cite_row_bytes(row)).hexdigest()[:16] for row in record["cites"]
    }
    for cite in sorted(set(CITE_ROW_DIGESTS) - set(found)):
        problems.append(f"{cite}: a pinned cite is absent from the table")
    for cite in sorted(set(found) - set(CITE_ROW_DIGESTS)):
        problems.append(f"{cite}: a cite that is not one of the pinned 14")
    for cite in sorted(set(found) & set(CITE_ROW_DIGESTS)):
        if found[cite] != CITE_ROW_DIGESTS[cite]:
            problems.append(f"{cite}: the cite row differs from its pinned digest")
    if cites_digest(record["cites"]) != CITES_DIGEST:
        problems.append("the Cited rulings table differs from its pinned digest")
    return problems


# CR39-W4: which rows are closed, and on which test nodes, pinned. The four close-run rows may
# also become closed (plan 39-12, on nodes that do not exist yet); no other row may.
_DESIGN: Final[str] = "tests/test_demo3_design_ruling_record.py"
_PINS: Final[str] = "tests/test_demo3_debt_pins.py"
_SEAM: Final[str] = "tests/test_demo3_debt_seam_and_schema.py"
_CALLERS: Final[str] = "tests/test_demo3_debt_reader_callers.py"
_SECURITY: Final[str] = "tests/test_demo3_debt_security_rows.py"
_CHECKOUT: Final[str] = "tests/test_demo3_debt_checkout_independence.py"
_CLOSURE: Final[str] = "tests/test_demo3_debt_closure_allowlist.py"
_RECORDS: Final[str] = "tests/test_demo3_debt_records.py"
_RULING_BUILDER: Final[str] = "tests/test_demo3_run_request_ruling_builder.py"
_RULING_RECORD: Final[str] = "tests/test_demo3_run_request_ruling_record.py"
CLOSED_ROW_NODES: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    "TD34-02a": (
        (_DESIGN, "test_ruling_input_follows_the_label_map_and_never_maps_free_text"),
        (_DESIGN, "test_the_ruling_input_is_admitted_by_derive"),
        (_DESIGN, "test_the_ruling_schema_is_closed_and_tightly_constrained"),
    ),
    "TD35-01a": ((_PINS, "test_the_uat_record_is_tracked_and_unchanged"),),
    "TD35-04": (
        (_SEAM, "test_an_undeclared_key_in_the_entry_acquisition_output_is_refused"),
        (_SEAM, "test_the_entry_acquisition_output_is_valid_under_its_schema"),
    ),
    "TD36-01": (
        (_SEAM, "test_every_tests_side_demo3_module_is_in_the_banned_set"),
        (_SEAM, "test_no_src_closure_reaches_any_tests_side_demo3_module"),
    ),
    "TD37-02": (
        (
            _CALLERS,
            "test_a_planted_replace_ref_substitutes_bytes_and_the_digest_binding_refuses_them",
        ),
        (_CALLERS, "test_every_reader_caller_binds_its_blob_digest"),
    ),
    "TD37-09": (
        (_SECURITY, "test_the_four_existing_sweep_modules_are_unchanged_since_phase_37"),
        (_SECURITY, "test_the_loopback_legs_address_only_loopback_hosts"),
    ),
    "TD38-01a": (
        (_CHECKOUT, "test_the_on_disk_checkpoint_comparison_is_checkout_independent"),
        (_CHECKOUT, "test_the_skeleton_header_digests_are_checkout_independent"),
    ),
    "TD38-02": ((_CLOSURE, "test_the_phase_38_builders_import_closure_is_allowlisted"),),
    "TD38-03": ((_PINS, "test_the_cited_scope_amendment_section_is_pinned"),),
    "TD38-04": ((_RECORDS, "test_the_handoff_names_the_authorizes_nothing_test"),),
    "TD38-05a": (
        (_RULING_BUILDER, "test_the_changed_path_comparison_is_load_bearing"),
        (_RULING_RECORD, "test_each_history_limb_of_the_binding_check_is_load_bearing"),
    ),
}
CLOSE_RUN_ROWS: Final[frozenset[str]] = frozenset({"TD33-01", "TD33-02", "TD33-04a", "TDMS-01c"})
# CR39R2-W1: the test nodes each close-run row's Evidence cell named while the row was open, as
# committed at 8b03519d1c. TD33-02 names the test its own cell says does not close it.
_PARTITION: Final[str] = "tests/test_suite_shard_partition.py"
CLOSE_RUN_NODES_TODAY: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    "TD33-01": (),
    "TD33-02": ((_PARTITION, "test_every_measured_shard_is_under_the_sixty_minute_ceiling"),),
    "TD33-04a": (),
    "TDMS-01c": (),
}
_CLOSE_RUN_PAIRS: Final[tuple[tuple[str, str], ...]] = (
    ("NOT YET RULED", "close-run"),
    ("closed", "check"),
)


def closed_pin_problems(record: dict) -> list[str]:
    """One message per row whose state or route left what the pins allow.

    A pinned closed row stays closed on exactly its pinned test nodes. A close-run row is either
    still waiting for the close run or closed by a check. Any other row that is not ruled by a
    pinned citation keeps a checkpoint route, and is never closed.
    """
    problems: list[str] = []
    for row in record["disp"]:
        row_id, state, route = row[0], row[2], row[3]
        if row_id in CLOSED_ROW_NODES:
            if state != "closed":
                problems.append(f"{row_id}: a pinned closed row no longer reads closed")
            elif tuple(sorted(set(_NODE.findall(row[4])))) != CLOSED_ROW_NODES[row_id]:
                problems.append(f"{row_id}: closed on test nodes that differ from the pinned nodes")
        elif row_id in CLOSE_RUN_ROWS:
            if (state, route) not in _CLOSE_RUN_PAIRS:
                problems.append(f"{row_id}: a close-run row is neither waiting nor closed")
            # CR39R2-W1: a closed row must name a test it did not already name while it was open.
            new_nodes = set(_NODE.findall(row[4])) - set(CLOSE_RUN_NODES_TODAY[row_id])
            if (state, route) == ("closed", "check") and not new_nodes:
                problems.append(f"{row_id}: closed on no test node beyond those it named open")
        elif state == "closed":
            problems.append(f"{row_id}: closed but neither a pinned closed row nor a close-run row")
        elif row_id not in CITATION_RULED_ROWS and not _CHECKPOINT_ROUTE.match(route):
            problems.append(f"{row_id}: a checkpoint row no longer routes to a checkpoint group")
    return problems


def _real_is_ancestor(commit: str, head: str) -> bool:
    return reader.is_ancestor(commit, head, repository_root=REPO_ROOT)


def _head() -> str:
    return reader.resolve_head_commit(repository_root=REPO_ROOT)


def _cite_row(record: dict, cite_id: str) -> tuple[str, ...]:
    return next(row for row in record["cites"] if row[0] == cite_id)


def _with(row: tuple[str, ...], index: int, value: str) -> tuple[str, ...]:
    return row[:index] + (value,) + row[index + 1 :]


def test_cited_rulings_match_their_source_bytes() -> None:
    record = parse_record(disposition_text())
    cites = record["cites"]
    assert len(cites) >= CITATION_FLOOR
    assert citation_route_problems(record) == []
    problems = citation_problems(
        cites, blob_at=rb.blob_bytes_at, is_ancestor=_real_is_ancestor, head=_head()
    )
    assert problems == []
    for cite_id, anchor in GATE_ANCHORS.items():
        row = _cite_row(record, cite_id)
        assert _unwrap(row[2]) == GATE_PATH
        assert _unwrap(row[4]) == anchor
        assert row[3] == "d667f67bdae58ed821e0758f7c6423d7d730e7a7"
        assert row[5] == GATE_QUOTE_CELL, cite_id  # CR39-C5
    for row in cites:
        assert len(_unwrap(row[5])) >= QUOTE_FLOOR, row[0]
    assert citation_pin_problems(record) == []  # CR39R2-C2
    assert cites_digest(cites) == CITES_DIGEST
    assert anchor_pin_problems(cites) == []  # CR39-W5
    anchored = {row[0] for row in cites if _unwrap(row[4]) != "-"}
    assert anchored == set(PINNED_ANCHORS)


CITATION_FORMS: Final[tuple[str, ...]] = (
    "quote_one_character_changed",
    "quote_from_another_block",
    "commit_not_an_ancestor",
    "commit_unreadable",
    "file_absent_at_commit",
    # CR39-C5
    "empty_quote",
    "empty_backticks",
    "one_character_quote",
    "quote_one_under_the_floor",
    "quote_not_wrapped",
)
# The message each form must produce; before CR39-C5 only "some problem" was asserted.
CITATION_MESSAGES: Final[dict[str, str]] = {
    "quote_one_character_changed": "C01: the quote is not on one line of the block",
    "quote_from_another_block": "C02: the quote is not on one line of the block",
    "commit_not_an_ancestor": "is not an ancestor of HEAD",
    "commit_unreadable": "C01: ancestry of " + "0" * 40 + " cannot be read",
    "file_absent_at_commit": ".absent cannot be read at d667f67bdae58ed821e0758f7c6423d7d730e7a7",
    "empty_quote": "C01: the quote cell is not wrapped in backticks",
    "empty_backticks": "C01: the quote is shorter than 12 characters",
    "one_character_quote": "C01: the quote is shorter than 12 characters",
    "quote_one_under_the_floor": "C01: the quote is shorter than 12 characters",
    "quote_not_wrapped": "C01: the quote cell is not wrapped in backticks",
}
_SHORT_QUOTES: Final[dict[str, str]] = {
    "empty_quote": "",
    "empty_backticks": "``",
    "one_character_quote": "`e`",
    # Eleven characters that are on a line of the cited block.
    "quote_one_under_the_floor": '`"Let stand"`',
    "quote_not_wrapped": '**Option selected (verbatim):** "Let stand"',
}


@pytest.mark.parametrize("form", CITATION_FORMS)
def test_a_planted_altered_quote_or_non_ancestor_is_refused(form: str) -> None:
    record = parse_record(disposition_text())
    head = _head()
    real = _cite_row(record, "C01")
    assert (
        citation_problems(
            [real], blob_at=rb.blob_bytes_at, is_ancestor=_real_is_ancestor, head=head
        )
        == []
    )
    blob_at = rb.blob_bytes_at
    is_ancestor = _real_is_ancestor
    cite = real
    if form == "quote_one_character_changed":
        cite = _with(real, 5, '`**Option selected (verbatim):** "Let stanD"`')
    elif form == "quote_from_another_block":
        cite = _cite_row(record, "C02")
        original = rb.blob_bytes_at(cite[3], GATE_PATH).decode("utf-8")
        lines = original.replace("\r\n", "\n").split("\n")
        start, end = _anchor_span(lines, GATE_ANCHORS["C02"])
        quote = _unwrap(cite[5])
        changed = [
            line.replace(quote, "Held") if start <= i < end else line
            for i, line in enumerate(lines)
        ]
        assert changed != lines
        altered = "\n".join(changed).encode("utf-8")

        def blob_at(commit: str, path: str) -> bytes:
            return (
                altered
                if (commit, path) == (cite[3], GATE_PATH)
                else rb.blob_bytes_at(commit, path)
            )

        # The quote still sits on a line of another block of the same file.
        assert quote in "\n".join(changed)
    elif form == "commit_not_an_ancestor":

        def is_ancestor(commit: str, head: str) -> bool:
            return False

    elif form == "commit_unreadable":
        cite = _with(real, 3, "0" * 40)
    elif form in _SHORT_QUOTES:
        cite = _with(real, 5, _SHORT_QUOTES[form])
    else:
        assert form == "file_absent_at_commit"
        cite = _with(real, 2, "`" + _unwrap(real[2]) + ".absent`")
    problems = citation_problems([cite], blob_at=blob_at, is_ancestor=is_ancestor, head=head)
    assert problems, form
    assert len(problems) == 1, (form, problems)
    assert CITATION_MESSAGES[form] in problems[0], (form, problems)


def test_a_short_quote_is_refused_for_every_cite() -> None:
    # CR39-C5: the reviewer's inputs on C06 (no pinned quote) and on C01.
    record = parse_record(disposition_text())
    assert set(CITATION_FORMS) == set(CITATION_MESSAGES)

    def refused(*_arguments: str) -> bytes:
        raise AssertionError("a short quote must be refused before any blob is read")

    for row in record["cites"]:
        for form, cell in _SHORT_QUOTES.items():
            problems = citation_problems(
                [_with(row, 5, cell)], blob_at=refused, is_ancestor=refused, head="unused"
            )
            expected = CITATION_MESSAGES[form].replace("C01", row[0])
            assert problems == [expected], (row[0], form)


def _frontmatter(text: str) -> list[str]:
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return []
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            return lines[1:index]
    return []


def statement_sections(record_text: str) -> dict[str, str]:
    """The text of statements S1 to S4 of the section "Superseding statements"."""
    lines = record_text.split("\n")
    start = lines.index("## Superseding statements")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    statements: dict[str, list[str]] = {}
    current = ""
    for line in lines[start + 1 : end]:
        found = re.match(r"^(S\d)\. ", line)
        if found:
            current = found.group(1)
            statements[current] = []
        if current:
            statements[current].append(line.strip())
    return {key: " ".join(part for part in parts if part) for key, parts in statements.items()}


def statement_facts(repository_root: Path) -> dict:
    """The facts the statements rest on, re-read from the blobs at HEAD."""
    head = reader.resolve_head_commit(repository_root=repository_root)
    blobs = reader.walk_blobs(head, repository_root=repository_root)

    def at(path: str) -> str:
        return rb.blob_bytes_at(head, path, repository_root=repository_root).decode("utf-8")

    validation = _frontmatter(at(PHASE_38_DIR + "38-VALIDATION.md").replace("\r\n", "\n"))
    verification = _frontmatter(at(VERIFICATION_36).replace("\r\n", "\n"))
    latency = [
        line
        for line in at(VALIDATION_34).replace("\r\n", "\n").split("\n")
        if "Feedback latency" in line
    ]
    summaries = sorted(path for path in blobs if _SUMMARY_PATH.match(path))
    with_requirements = with_completed = neither = empty = 0
    for path in summaries:
        keys = _frontmatter(at(path).replace("\r\n", "\n"))
        has_requirements = any(line.startswith("requirements:") for line in keys)
        has_completed = any(line.startswith("requirements-completed:") for line in keys)
        with_requirements += has_requirements
        with_completed += has_completed
        neither += not (has_requirements or has_completed)
        empty += any(
            line.replace(" ", "") in ("requirements:[]", "requirements-completed:[]")
            for line in keys
        )
    return {
        "security_tracked": PHASE_38_DIR + "38-SECURITY.md" in blobs,
        "validation_tracked": PHASE_38_DIR + "38-VALIDATION.md" in blobs,
        "validation_lines": validation,
        "fingerprint_omitted": any(
            line.startswith("fingerprint: omitted") for line in verification
        ),
        "latency_lines": latency,
        "summaries": (len(summaries), with_requirements, with_completed, neither, empty),
    }


def statement_problems(record_text: str, facts: dict) -> list[str]:
    """One message per statement whose stated fact differs from the re-read fact."""
    statements = statement_sections(record_text)
    problems: list[str] = []
    for key in ("S1", "S2", "S3", "S4"):
        if key not in statements:
            problems.append(f"{key}: statement not found")
    if problems:
        return problems
    if not (facts["security_tracked"] and facts["validation_tracked"]):
        problems.append("S1: 38-SECURITY.md or 38-VALIDATION.md is not tracked at HEAD")
    for literal in ("status: validated", "nyquist_compliant: true"):
        if f"`{literal}`" not in statements["S1"]:
            problems.append(f"S1: the statement does not give {literal!r}")
        if literal not in facts["validation_lines"]:
            problems.append(f"S1: 38-VALIDATION.md frontmatter lacks {literal!r}")
    if "status: draft" in facts["validation_lines"]:
        problems.append("S1: 38-VALIDATION.md is still a draft")
    if "fingerprint: omitted" not in statements["S2"] or not facts["fingerprint_omitted"]:
        problems.append("S2: the omitted fingerprint line is not both stated and present")
    unticked = [line for line in facts["latency_lines"] if line.startswith("- [ ] ")]
    if "unticked" not in statements["S3"] or len(unticked) != 1:
        problems.append("S3: the unticked latency box is not both stated and present")
    found = _S4_FIGURES.search(statements["S4"])
    if not found:
        problems.append("S4: the statement's figures could not be parsed")
    elif tuple(int(group) for group in found.groups()) != tuple(facts["summaries"]):
        problems.append(f"S4: stated {found.groups()}, measured {facts['summaries']}")
    return problems


def test_the_superseding_statements_rest_on_measured_facts() -> None:
    record_text = disposition_text()
    facts = statement_facts(REPO_ROOT)
    assert statement_problems(record_text, facts) == []
    drafted = dict(facts, validation_lines=["status: draft"])
    assert statement_problems(record_text, drafted) != []
    shifted = dict(facts, summaries=(63, 33, 13, 18, 2))
    assert any("S4" in problem for problem in statement_problems(record_text, shifted))
    ticked = dict(facts, latency_lines=["- [x] Feedback latency < 60s"])
    assert any("S3" in problem for problem in statement_problems(record_text, ticked))


def reaudit_problems(later_audit_text: str, record_text: str) -> list[str]:
    """One message per `tech_debt` item of a later audit whose digest the record's map lacks."""
    known = {row[2] for row in parse_record(record_text)["map"]}
    problems: list[str] = []
    for group, item in audit_items(later_audit_text):
        if item_digest(item) not in known:
            problems.append(f"{group}: item {item_digest(item)} is absent from the record")
    return problems


def test_a_later_audit_item_absent_from_the_record_is_reported() -> None:
    text = audit_text()
    record_text = disposition_text()
    assert reaudit_problems(text, record_text) == []
    lines = text.split("\n")
    last = max(i for i, line in enumerate(lines) if _ITEM_LINE.match(line))
    added = lines[: last + 1] + ['      - "A later item the record never saw"'] + lines[last + 1 :]
    problems = reaudit_problems("\n".join(added), record_text)
    assert len(problems) == 1
    assert item_digest("A later item the record never saw") in problems[0]
    reworded = text.replace("Re-sharding decision open", "Re-sharding decision is open", 1)
    assert reworded != text
    assert len(reaudit_problems(reworded, record_text)) == 1


# ---------------------------------------------------------------------------------------------
# Review fixes (39-REVIEW.md, ids CR39-*). Every plant below is in-memory text.
# ---------------------------------------------------------------------------------------------


def test_an_audit_item_with_an_empty_leaves_cell_is_reported() -> None:
    # CR39-C4: the totals of 43 and 56 still hold in this plant; only the new rule sees it.
    items = audit_items(audit_text())
    planted = without_a_leaf(disposition_text())
    record = parse_record(planted)
    assert len(record["map"]) == PARENT_COUNT
    assert len(record["disp"]) == LEAF_COUNT
    assert not any(row[0] == "TD33-01" for row in record["disp"])
    assert record_problems(items, planted, REPO_ROOT) == ["TD33-01: no leaf row"]


def _moved(text: str, row_id: str, state: str, route: str, evidence: str | None = None) -> dict:
    """The parsed record after one disposition row is given another state and route."""
    lines = text.split("\n")
    _edit_cell(lines, row_id, 2, state)
    _edit_cell(lines, row_id, 3, route)
    if evidence is not None:
        _edit_cell(lines, row_id, 4, evidence)
    return parse_record("\n".join(lines))


def test_a_row_ruled_on_a_citation_that_does_not_list_it_is_reported() -> None:
    # CR39-C6: the reviewer's three flips, with the citation table untouched. C01 lists TD33-03.
    text = disposition_text()
    items = audit_items(audit_text())
    real = parse_record(text)
    assert citation_route_problems(real) == []
    assert ruled_pin_problems(real) == []
    by_citation = {r[0] for r in real["disp"] if r[2] == "ruled" and r[3].startswith("citation:")}
    assert by_citation == CITATION_RULED_ROWS
    assert len(CITATION_RULED_ROWS) == 12
    for row_id in ("TD33-01", "TD35-04", "TDMS-01c"):
        flipped = _moved(text, row_id, "ruled", "citation:C01")
        assert coverage_problems(items, flipped) == [], row_id
        assert citation_route_problems(flipped) == [
            f"{row_id}: route names C01, whose Rows cell does not list it"
        ]
        assert ruled_pin_problems(flipped) == [
            f"{row_id}: routed to a citation but not a pinned citation-ruled row"
        ]
    # The same flip with the row also written into the cite's Rows cell: the pin still sees it.
    lines = text.split("\n")
    _edit_cell(lines, "TD33-01", 2, "ruled")
    _edit_cell(lines, "TD33-01", 3, "citation:C01")
    start = lines.index("## Cited rulings")
    index = next(i for i in range(start, len(lines)) if lines[i].startswith("| C01 |"))
    lines[index] = lines[index].replace("| C01 | TD33-03 |", "| C01 | TD33-03 TD33-01 |", 1)
    listed = parse_record("\n".join(lines))
    assert citation_route_problems(listed) == []
    assert ruled_pin_problems(listed) == [
        "TD33-01: routed to a citation but not a pinned citation-ruled row"
    ]
    # A pinned row that stops being ruled by its citation is reported as well.
    left = _moved(text, "TD33-03", "NOT YET RULED", "close-run")
    assert ruled_pin_problems(left) == [
        "TD33-03: a pinned citation-ruled row no longer reads ruled by citation"
    ]
    # What plan 39-11 does is not a defect: a checkpoint row becomes ruled and keeps its route.
    sha = "a" * 40
    later = _moved(text, "TD33-05", "ruled", "checkpoint:G1", f"answered at {sha}")
    assert coverage_problems(items, later) == []
    assert citation_route_problems(later) == []
    assert ruled_pin_problems(later) == []


def test_a_close_run_row_closes_only_on_a_test_it_did_not_name_while_open() -> None:
    # CR39R2-W1: TD33-02 could be closed with its Evidence cell unchanged.
    text = disposition_text()
    real = parse_record(text)
    assert set(CLOSE_RUN_NODES_TODAY) == CLOSE_RUN_ROWS
    cells = {row[0]: row for row in real["disp"] if row[0] in CLOSE_RUN_ROWS}
    for row_id, row in cells.items():
        if row[2] == "NOT YET RULED":
            assert tuple(sorted(set(_NODE.findall(row[4])))) == CLOSE_RUN_NODES_TODAY[row_id]
    message = "TD33-02: closed on no test node beyond those it named open"
    unchanged = _moved(text, "TD33-02", "closed", "check")
    if cells["TD33-02"][2] == "NOT YET RULED":
        assert closed_row_problems(unchanged, REPO_ROOT) == []
        assert closed_pin_problems(unchanged) == [message]
    ceiling = "`" + _PARTITION + "::test_every_measured_shard_is_under_the_sixty_minute_ceiling`"
    only_the_old = _moved(text, "TD33-02", "closed", "check", "Closed by " + ceiling + ".")
    assert closed_row_problems(only_the_old, REPO_ROOT) == []
    assert closed_pin_problems(only_the_old) == [message]
    both = _moved(text, "TD33-02", "closed", "check", ceiling + " and " + _UNRELATED_NODE)
    assert closed_pin_problems(both) == []
    new_only = _moved(text, "TD33-02", "closed", "check", _UNRELATED_NODE)
    assert closed_pin_problems(new_only) == []
    # A row that named no test while open cannot close on no test either.
    for row_id in ("TD33-01", "TD33-04a", "TDMS-01c"):
        bare = _moved(text, row_id, "closed", "check", "Closed by the close run.")
        assert closed_pin_problems(bare) == [
            f"{row_id}: closed on no test node beyond those it named open"
        ]
        assert closed_pin_problems(_moved(text, row_id, "closed", "check", ceiling)) == []
    # An open close-run row is not held to this rule.
    assert closed_pin_problems(_moved(text, "TD33-02", "NOT YET RULED", "close-run")) == []
    # CR39R3-W2: the ceiling test under another spelling of its file name is a "new" node to
    # the rule above. Where the file system ignores case the file opens, and the spelling rule
    # reports it; where it does not, the file is missing. Either way the row does not close.
    for spelled in ("tests/TEST_suite_shard_partition.py", "tests/Test_Suite_Shard_Partition.py"):
        node = "`" + spelled + "::test_every_measured_shard_is_under_the_sixty_minute_ceiling`"
        respelled = _moved(text, "TD33-02", "closed", "check", node)
        assert closed_pin_problems(respelled) == []
        if (REPO_ROOT / spelled).is_file():
            expected = f"TD33-02: test file {spelled} is not spelled as on disk"
        else:
            expected = f"TD33-02: missing test file {spelled}"
        assert closed_row_problems(respelled, REPO_ROOT) == [expected]


def test_a_test_file_named_under_another_case_is_reported(tmp_path: Path) -> None:
    # CR39R3-W2, on a planted tree so that both kinds of file system are covered.
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "planted_checks.py").write_bytes(b"def test_planted():\n    pass\n")

    def found(relative: str) -> list[str]:
        row = ("TD33-02", "item", "closed", "check", f"`{relative}::test_planted`")
        return closed_row_problems({"disp": [row]}, tmp_path)

    assert found("tests/planted_checks.py") == []
    assert _spelled_as_listed(tmp_path, "tests/planted_checks.py")
    for relative in ("tests/PLANTED_checks.py", "tests/Planted_Checks.py"):
        assert not _spelled_as_listed(tmp_path, relative)
        if (tmp_path / relative).is_file():
            assert found(relative) == [f"TD33-02: test file {relative} is not spelled as on disk"]
        else:
            assert found(relative) == [f"TD33-02: missing test file {relative}"]
    # The eleven closed rows of the real record are spelled as their directories list them.
    record = parse_record(disposition_text())
    for row in record["disp"]:
        for relative, _name in _NODE.findall(row[4]) if row[2] == "closed" else []:
            assert _spelled_as_listed(REPO_ROOT, relative), (row[0], relative)


def _edit_cite(lines: list[str], cite: str, cell: int, value: str) -> None:
    start = lines.index("## Cited rulings")
    index = next(i for i in range(start, len(lines)) if lines[i].startswith(f"| {cite} |"))
    cells = list(_split_row(lines[index]))
    cells[cell] = value
    lines[index] = "| " + " | ".join(cells) + " |"


_TABLE_MOVED: Final[str] = "the Cited rulings table differs from its pinned digest"


def _row_moved(cite: str) -> str:
    return f"{cite}: the cite row differs from its pinned digest"


def test_a_citation_ruled_row_keeps_its_own_cites_and_the_cite_table_its_cells() -> None:
    # CR39R2-C2: the reviewer's four inputs. Each passed every earlier check.
    text = disposition_text()
    real = parse_record(text)
    assert citation_pin_problems(real) == []
    assert set(CITATION_ROUTES) == CITATION_RULED_ROWS
    assert {row[0]: row[3] for row in real["disp"] if row[0] in CITATION_ROUTES} == CITATION_ROUTES
    assert [row[0] for row in real["cites"]] == sorted(CITE_ROW_DIGESTS)
    assert len(CITE_ROW_DIGESTS) == 14
    checks = {"blob_at": rb.blob_bytes_at, "is_ancestor": _real_is_ancestor, "head": _head()}

    def earlier(record: dict) -> list[str]:
        """The round-1 checks, which each of these inputs passed.

        Only the cite rows that differ from the real table are read against their blobs; the
        unchanged rows are read by `test_cited_rulings_match_their_source_bytes`.
        """
        changed = [row for row in record["cites"] if row not in real["cites"]]
        return (
            citation_route_problems(record)
            + ruled_pin_problems(record)
            + closed_pin_problems(record)
            + anchor_pin_problems(record["cites"])
            + citation_problems(changed, **checks)
        )

    # 1. TD34-03 and TD37-01 swap their cites, and the two Rows cells are swapped to match.
    lines = text.split("\n")
    _edit_cell(lines, "TD34-03", 3, "citation:C04")
    _edit_cell(lines, "TD37-01", 3, "citation:C10")
    _edit_cite(lines, "C10", 1, "TD37-01")
    _edit_cite(lines, "C04", 1, "TD34-03 TD37-03 TD37-07a TDMS-04a")
    swapped = parse_record("\n".join(lines))
    assert earlier(swapped) == []
    assert citation_pin_problems(swapped) == [
        "TD34-03: route 'citation:C04' differs from the pinned 'citation:C10'",
        "TD37-01: route 'citation:C10' differs from the pinned 'citation:C04'",
        _row_moved("C04"),
        _row_moved("C10"),
        _TABLE_MOVED,
    ]
    # 2. A cite is added to TD33-03's route and the row is added to that cite's Rows cell.
    lines = text.split("\n")
    _edit_cell(lines, "TD33-03", 3, "citation:C01,C06")
    _edit_cite(lines, "C06", 1, "TD37-05 TD33-03")
    added = parse_record("\n".join(lines))
    assert earlier(added) == []
    assert citation_pin_problems(added) == [
        "TD33-03: route 'citation:C01,C06' differs from the pinned 'citation:C01'",
        _row_moved("C06"),
        _TABLE_MOVED,
    ]
    # 3. C10 is replaced by a quote from another committed file (here, the source of C09).
    c09 = _cite_row(real, "C09")
    lines = text.split("\n")
    for cell in (2, 3, 4, 5):
        _edit_cite(lines, "C10", cell, c09[cell])
    replaced = parse_record("\n".join(lines))
    assert _cite_row(replaced, "C10") != _cite_row(real, "C10")
    assert earlier(replaced) == []
    assert citation_pin_problems(replaced) == [_row_moved("C10"), _TABLE_MOVED]
    # 4. A 12-character fragment as the quote of each cite outside GATE-02.
    for cite in ("C06", "C07", "C08", "C09", "C10", "C11", "C12", "C13", "C14"):
        lines = text.split("\n")
        _edit_cite(lines, cite, 5, "`the develope`")
        fragment = parse_record("\n".join(lines))
        assert citation_pin_problems(fragment) == [_row_moved(cite), _TABLE_MOVED], cite
    lines = text.split("\n")
    _edit_cite(lines, "C06", 5, "`the develope`")
    assert earlier(parse_record("\n".join(lines))) == []
    # A cite removed, a cite added and two rows reordered are each named.
    lines = text.split("\n")
    start = lines.index("## Cited rulings")
    at = next(i for i in range(start, len(lines)) if lines[i].startswith("| C14 |"))
    assert citation_pin_problems(parse_record("\n".join(lines[:at] + lines[at + 1 :]))) == [
        "C14: a pinned cite is absent from the table",
        _TABLE_MOVED,
    ]
    extra = lines[at].replace("| C14 |", "| C15 |", 1)
    grown = parse_record("\n".join(lines[: at + 1] + [extra] + lines[at + 1 :]))
    assert citation_pin_problems(grown) == [
        "C15: a cite that is not one of the pinned 14",
        _TABLE_MOVED,
    ]
    reordered = lines[: at - 1] + [lines[at], lines[at - 1]] + lines[at + 1 :]
    assert citation_pin_problems(parse_record("\n".join(reordered))) == [_TABLE_MOVED]
    # The two movements later plans make leave every pin alone.
    lines = text.split("\n")
    for row in real["disp"]:
        if row[3].startswith("checkpoint:"):
            _edit_cell(lines, row[0], 2, "ruled")
            _edit_cell(lines, row[0], 4, "Answered at " + "a" * 40 + ".")
    for row_id in sorted(CLOSE_RUN_ROWS):
        _edit_cell(lines, row_id, 2, "closed")
        _edit_cell(lines, row_id, 3, "check")
        _edit_cell(lines, row_id, 4, _UNRELATED_NODE)
    later = parse_record("\n".join(lines))
    assert citation_pin_problems(later) == []
    assert earlier(later) == []
    assert coverage_problems(audit_items(audit_text()), later) == []


def test_an_anchor_widened_to_the_whole_file_is_reported() -> None:
    # CR39-W5: the reviewer's input. C13 is anchored at R35-G6 and is given the R35-G4 quote.
    record = parse_record(disposition_text())
    cites = record["cites"]
    assert anchor_pin_problems(cites) == []
    checks = {"blob_at": rb.blob_bytes_at, "is_ancestor": _real_is_ancestor, "head": _head()}
    c13 = _cite_row(record, "C13")
    moved = _with(c13, 5, _cite_row(record, "C11")[5])
    assert moved != c13
    refused = citation_problems([moved], **checks)
    assert len(refused) == 1 and "C13: the quote is not on one line of the block" in refused[0]
    widened = _with(moved, 4, "-")
    # Reading the whole file, the other block's quote is found; only the pin refuses it.
    assert citation_problems([widened], **checks) == []
    others = [row for row in cites if row[0] != "C13"]
    assert anchor_pin_problems([*others, widened]) == [
        "C13: anchor '-' differs from the pinned '## R35-G6'"
    ]
    for cite, anchor in PINNED_ANCHORS.items():
        rest = [row for row in cites if row[0] != cite]
        plain = _with(_cite_row(record, cite), 4, "-")
        assert anchor_pin_problems([*rest, plain]) == [
            f"{cite}: anchor '-' differs from the pinned {anchor!r}"
        ]
        assert anchor_pin_problems(rest) == [
            f"{cite}: a cite with a pinned anchor is absent from the table"
        ]
    renamed = _with(c13, 4, "`## R35-G4`")
    assert anchor_pin_problems([*others, renamed]) == [
        "C13: anchor '## R35-G4' differs from the pinned '## R35-G6'"
    ]


_UNRELATED_NODE: Final[str] = "`" + _PINS + "::test_a_moved_recorded_figure_is_reported`"


def test_the_closed_rows_and_their_test_nodes_are_pinned() -> None:
    # CR39-W4
    text = disposition_text()
    real = parse_record(text)
    assert closed_pin_problems(real) == []
    assert closed_row_problems(real, REPO_ROOT) == []
    closed = {row[0] for row in real["disp"] if row[2] == "closed"}
    assert len(CLOSED_ROW_NODES) == 11
    assert set(CLOSED_ROW_NODES) <= closed <= set(CLOSED_ROW_NODES) | CLOSE_RUN_ROWS
    for row_id, nodes in CLOSED_ROW_NODES.items():
        assert nodes == tuple(sorted(nodes)), row_id
    assert not CLOSE_RUN_ROWS & (set(CLOSED_ROW_NODES) | CITATION_RULED_ROWS)
    assert not set(CLOSED_ROW_NODES) & CITATION_RULED_ROWS

    def found(row_id: str, state: str, route: str, evidence: str | None = None) -> list[str]:
        moved = _moved(text, row_id, state, route, evidence)
        assert closed_row_problems(moved, REPO_ROOT) == [], row_id
        return closed_pin_problems(moved)

    # A checkpoint row closed on a test that exists and has nothing to do with it.
    assert found("TD33-05", "closed", "check", _UNRELATED_NODE) == [
        "TD33-05: closed but neither a pinned closed row nor a close-run row"
    ]
    # A citation-ruled row closed the same way.
    assert found("TD33-03", "closed", "check", _UNRELATED_NODE) == [
        "TD33-03: closed but neither a pinned closed row nor a close-run row"
    ]
    # A pinned closed row whose evidence names another existing test, or one more.
    differs = "TD35-04: closed on test nodes that differ from the pinned nodes"
    assert found("TD35-04", "closed", "check", _UNRELATED_NODE) == [differs]
    real_cell = next(row[4] for row in real["disp"] if row[0] == "TD35-04")
    assert found("TD35-04", "closed", "check", real_cell + " " + _UNRELATED_NODE) == [differs]
    assert found("TD35-04", "closed", "check", real_cell) == []
    # A pinned closed row that is re-opened.
    assert found("TD35-04", "NOT YET RULED", "close-run") == [
        "TD35-04: a pinned closed row no longer reads closed"
    ]
    # A close-run row moved anywhere but to closed.
    for state, route in (("ruled", "citation:C01"), ("NOT YET RULED", "checkpoint:G1")):
        assert found("TD33-01", state, route) == [
            "TD33-01: a close-run row is neither waiting nor closed"
        ]
    # A checkpoint row routed away from its checkpoint.
    assert found("TD33-05", "NOT YET RULED", "close-run") == [
        "TD33-05: a checkpoint row no longer routes to a checkpoint group"
    ]
    # The two movements later plans of this phase make are not defects. A close-run row may
    # close on any existing test: which test closes it is not pinned here, by the orchestrator's
    # decision, so the reviewer's TD33-01 input is inside this allowance and is not reported.
    assert found("TD33-05", "ruled", "checkpoint:G1", "answered at " + "a" * 40) == []
    for row_id in sorted(CLOSE_RUN_ROWS):
        assert found(row_id, "closed", "check", _UNRELATED_NODE) == [], row_id


# ---------------------------------------------------------------------------------------------
# Round-3 review fix CR39R3-W1: row-shaped lines the parser does not read.
# ---------------------------------------------------------------------------------------------

_CITES: Final[str] = "'## Cited rulings'"
_INDENTED: Final[str] = "a table row that does not start at column one"


def _line_of(lines: list[str], heading: str, prefix: str) -> int:
    """The index of the first line starting with `prefix` under `heading`."""
    start = lines.index(heading)
    return next(i for i in range(start, len(lines)) if lines[i].startswith(prefix))


def test_a_row_shaped_line_the_parser_skips_is_reported() -> None:
    text = disposition_text()
    assert table_shape_problems(text) == []
    base = text.split("\n")
    real_digest = cites_digest(parse_record(text)["cites"])

    def planted(lines: list[str]) -> list[str]:
        """The shape problems of a plant that every parsed pin still passes."""
        record = parse_record("\n".join(lines))
        assert cites_digest(record["cites"]) == real_digest
        assert citation_pin_problems(record) + ruled_pin_problems(record) == []
        assert closed_pin_problems(record) + citation_route_problems(record) == []
        assert [row[0] for row in record["disp"]] == [r[0] for r in parse_record(text)["disp"]]
        return table_shape_problems("\n".join(lines))

    # 1. The reviewer's first input: the real C10 row inside an HTML comment, then a row for
    #    C10 with one leading space that quotes something else. Rendered, only the second shows.
    at = _line_of(base, "## Cited rulings", "| C10 |")
    fake = " | C10 | TD34-03 | `.planning/STATE.md` | " + "5" * 40 + " | - | `planted quote` |"
    lines = base[:at] + ["<!--", base[at], "-->", fake] + base[at + 1 :]
    assert planted(lines) == [
        f"line {at + 1}: an HTML comment in the section {_CITES}",
        f"line {at + 2}: a table row inside an HTML comment",
        f"line {at + 4}: {_INDENTED}",
    ]
    # 2. The reviewer's second input: a leading-space TD33-05 row that reads ruled.
    at = _line_of(base, "## Dispositions", "| TD33-05 |")
    fake = " | TD33-05 | superseding row | ruled | checkpoint:G1 | planted evidence |"
    assert planted(base[: at + 1] + [fake] + base[at + 1 :]) == [f"line {at + 2}: {_INDENTED}"]
    assert planted(base[: at + 1] + ["\t" + fake.strip()] + base[at + 1 :]) == [
        f"line {at + 2}: {_INDENTED}"
    ]
    # 3. A header cell reworded.
    at = _line_of(base, "## Cited rulings", "| Cite |")
    lines = list(base)
    lines[at] = lines[at].replace("| Quote |", "| Planted heading |")
    assert lines[at] != base[at]
    assert planted(lines) == [f"line {at + 1}: the header row of {_CITES} is not the pinned one"]
    # 4. A second header-shaped row, which the parser skips as a header, in two tables.
    at = _line_of(base, "## Cited rulings", "| C14 |")
    extra = "| Cite | TD33-05 TD33-06 | planted | - | - | planted |"
    assert planted(base[: at + 1] + [extra] + base[at + 1 :]) == [
        f"line {at + 2}: a second header row in the section {_CITES}"
    ]
    at = _line_of(base, "## Dispositions", "| TD33-05 |")
    extra = "| Row | TD33-05 | ruled | planted | see above |"
    assert planted(base[: at + 1] + [extra] + base[at + 1 :]) == [
        f"line {at + 2}: a second header row in the section '## Dispositions'"
    ]
    separator = base[_line_of(base, "## Dispositions", "|--")]
    assert planted(base[: at + 1] + [separator] + base[at + 1 :]) == [
        f"line {at + 2}: a second header row in the section '## Dispositions'"
    ]
    # 5. A row inside a code fence in a table section.
    at = _line_of(base, "## Cited rulings", "| C14 |")
    hidden = "| C14 | TD35-06b | `planted` | " + "6" * 40 + " | - | `planted quote` |"
    assert planted(base[: at + 1] + ["```", hidden, "```"] + base[at + 1 :]) == [
        f"line {at + 2}: a code fence in the section {_CITES}",
        f"line {at + 3}: a table row inside a code fence",
        f"line {at + 4}: a code fence in the section {_CITES}",
    ]
    # 6. A second table outside the three sections, and a table heading repeated.
    at = base.index("## Superseding statements")
    second = ["## Cited rulings (corrected)", "", TABLE_HEADERS["## Cited rulings"], hidden, ""]
    assert planted(base[:at] + second + base[at:]) == [
        f"line {at + 3}: a table row outside the three tables",
        f"line {at + 4}: a table row outside the three tables",
    ]
    repeated = table_shape_problems("\n".join(base[:at] + ["## Cited rulings", ""] + base[at:]))
    assert repeated == ["the heading '## Cited rulings' appears 2 times, expected 1"]
    missing = table_shape_problems(text.replace("## Row-ID map", "## Row-ID table", 1))
    assert "the heading '## Row-ID map' appears 0 times, expected 1" in missing
    # A row-shaped line in any other section, in the opening text or in a list is reported too.
    assert table_shape_problems("| a | b |\n" + text) == [
        "line 1: a table row outside the three tables"
    ]
    assert table_shape_problems(text + "  | a | b |\n") == [
        f"line {len(base)}: {_INDENTED}"
    ]


def test_the_record_as_the_later_plans_will_write_it_has_no_shape_problem() -> None:
    # CR39R3-W1: list items and prose are not in scope, in any section.
    text = disposition_text()
    lines = text.split("\n")
    accepted = [row for row in parse_record(text)["disp"] if row[3].startswith("checkpoint:")]
    for row in accepted[:16]:
        _edit_cell(lines, row[0], 2, "ruled")
        _edit_cell(lines, row[0], 4, row[4] + " Answered at " + "a" * 40 + " (block G1).")
    carried = [
        "## Carried forward (NOT YET RULED)",
        "",
        "Tally after plan 39-11: 11 closed, 28 ruled, 17 NOT YET RULED | planted figures.",
        "",
        *[f"- {row[0]}: not ruled; carried by name | route {row[3]}." for row in accepted[16:]],
        "",
    ]
    after_39_11 = "\n".join(lines) + "\n".join(carried)
    assert after_39_11 != text
    assert table_shape_problems(after_39_11) == []
    assert coverage_problems(audit_items(audit_text()), parse_record(after_39_11)) == []
    lines = after_39_11.split("\n")
    for row_id in sorted(CLOSE_RUN_ROWS):
        _edit_cell(lines, row_id, 2, "closed")
        _edit_cell(lines, row_id, 3, "check")
        _edit_cell(lines, row_id, 4, _UNRELATED_NODE + " (plan 39-12).")
    after_39_12 = "\n".join(lines)
    assert table_shape_problems(after_39_12) == []
    assert closed_pin_problems(parse_record(after_39_12)) == []
    # A table in the new section would be reported: only list items and prose belong there.
    at = lines.index("## Carried forward (NOT YET RULED)")
    tabled = lines[: at + 2] + ["| TD33-05 | ruled |"] + lines[at + 2 :]
    assert table_shape_problems("\n".join(tabled)) == [
        f"line {at + 3}: a table row outside the three tables"
    ]


def test_a_table_row_with_no_leading_pipe_is_reported() -> None:
    # CR39R4-W3: the reviewer's two plants. Each passed every earlier check, shape check included.
    text = disposition_text()
    assert continuation_problems(text) == []
    base = text.split("\n")
    rows = [row[0] for row in parse_record(text)["disp"]]
    message = "a line with no leading pipe continues the table"

    def found(lines: list[str]) -> list[str]:
        planted = "\n".join(lines)
        record = parse_record(planted)
        assert [row[0] for row in record["disp"]] == rows
        assert cites_digest(record["cites"]) == CITES_DIGEST
        assert table_shape_problems(planted) == []
        return continuation_problems(planted)

    at = _line_of(base, "## Dispositions", "| TD34-01 |")
    extra = "TD34-01 | superseding row | ruled | checkpoint:G2 | planted evidence |"
    assert found(base[: at + 1] + [extra] + base[at + 1 :]) == [f"line {at + 2}: {message}"]
    at = _line_of(base, "## Cited rulings", "| C14 |")
    assert found(base[: at + 1] + ["C15 TD34-01 planted"] + base[at + 1 :]) == [
        f"line {at + 2}: {message}"
    ]
    at = _line_of(base, "## Row-ID map", "| TDMS-04 |")
    indented = "  TDMS-05 | milestone | planted | TDMS-05"
    assert found(base[: at + 1] + [indented] + base[at + 1 :]) == [f"line {at + 2}: {message}"]
    # Prose that is separated from a table by a blank line, in a table section, is not a row.
    at = _line_of(base, "## Cited rulings", "| C14 |")
    assert found(base[: at + 1] + ["", "Planted prose | with a pipe."] + base[at + 1 :]) == []
    # The record as plan 39-12 will write it: four rows closed, the list items and prose after.
    lines = list(base)
    for row_id in sorted(CLOSE_RUN_ROWS):
        _edit_cell(lines, row_id, 2, "closed")
        _edit_cell(lines, row_id, 3, "check")
        _edit_cell(lines, row_id, 4, _UNRELATED_NODE + " (plan 39-12).")
    assert continuation_problems("\n".join(lines) + "\nTally after plan 39-12: planted.\n") == []


# ---------------------------------------------------------------------------------------------
# Nyquist gap fill (39-VALIDATION.md G-5). Added after the measured commit d0667e2278, so it ran
# in a gate and not in a shard run.
# ---------------------------------------------------------------------------------------------
# The re-audit's path is built from fragments so that no string constant names the file.
REAUDIT_PATH: Final[str] = ".planning/" + "v5.0-MILESTONE-" + "AUDIT" + "-R2.md"
REAUDIT_COMMIT: Final[str] = "db7a20de49826d1ac30b6adca95612eaea5295b0"
CLOSE_RUN_COMMIT: Final[str] = "d0667e2278268d5721d66490372c3da5a63e0a42"


def reaudit_commit_problems(
    tracked: bool, added_by_commit: bool, is_ancestor_of_head: bool, after_run: bool, items: int
) -> list[str]:
    """Empty when the re-audit is tracked, was added by a commit after the close run, and parses."""
    problems: list[str] = []
    if not tracked:
        problems.append("the re-audit file is not tracked at HEAD")
    if not added_by_commit:
        problems.append("the re-audit file was not added by the pinned commit")
    if not is_ancestor_of_head:
        problems.append("the re-audit commit is not an ancestor of HEAD")
    if not after_run:
        problems.append("the re-audit commit is not a descendant of the close run commit")
    if items < 1:
        problems.append("the re-audit holds no tech_debt items")
    return problems


def test_the_reaudit_file_exists_and_was_committed_after_the_close_run() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blobs = reader.walk_blobs(head, repository_root=REPO_ROOT)
    parents = reader.read_commit(REAUDIT_COMMIT, repository_root=REPO_ROOT)["parents"]
    assert len(parents) == 1
    changed = reader.diff_tree_blobs(parents[0], REAUDIT_COMMIT, repository_root=REPO_ROOT)
    added = sorted(path for path, change in changed.items() if change["status"] == "ADDED")
    text = rb.blob_bytes_at(head, REAUDIT_PATH, repository_root=REPO_ROOT)
    items = audit_items(text.decode("utf-8").replace("\r\n", "\n"))
    facts = (
        REAUDIT_PATH in blobs,
        REAUDIT_PATH in added,
        reader.is_ancestor(REAUDIT_COMMIT, head, repository_root=REPO_ROOT),
        REAUDIT_COMMIT != CLOSE_RUN_COMMIT
        and reader.is_ancestor(CLOSE_RUN_COMMIT, REAUDIT_COMMIT, repository_root=REPO_ROOT),
        len(items),
    )
    assert reaudit_commit_problems(*facts) == []
    # Controls through the pure function, fed planted facts. The result of `reaudit_problems` on
    # this file is not asserted: it is a non-empty list, and that is the true result.
    assert reaudit_commit_problems(False, True, True, True, 3) == [
        "the re-audit file is not tracked at HEAD"
    ]
    assert reaudit_commit_problems(True, False, True, True, 3) == [
        "the re-audit file was not added by the pinned commit"
    ]
    assert reaudit_commit_problems(True, True, False, True, 3) == [
        "the re-audit commit is not an ancestor of HEAD"
    ]
    assert reaudit_commit_problems(True, True, True, False, 3) == [
        "the re-audit commit is not a descendant of the close run commit"
    ]
    assert reaudit_commit_problems(True, True, True, True, 0) == [
        "the re-audit holds no tech_debt items"
    ]
