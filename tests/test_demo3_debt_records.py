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
and it rules on nothing: the states `ruled` and `NOT YET RULED` are compared, not judged. How many
rows sit in each state is not pinned, because later plans move rows between states.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_debt_records.py
"""

from __future__ import annotations

import ast
import collections
import hashlib
import json
import re
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
import pytest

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
    return problems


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
)
_MISSING_NODE: Final[str] = "`tests/test_demo3_debt_pins.py::test_no_such_function_exists`"


def plant(text: str, form: str) -> str:
    """A copy of the record text with one defect of the named form."""
    if form == "sub_rows_not_lettered_from_a":
        return text.replace("TD33-04a", "TD33-04c")
    if form == "digest_altered":
        return text.replace("73257487fc7af657", "73257487fc7af658", 1)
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
