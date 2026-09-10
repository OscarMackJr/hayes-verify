"""Coverage, resolvability and immutability gates over `15-REVIEW-DISPOSITIONS.md` -- the standalone
disposition record over `15-REVIEW.md`'s 28 findings (CR-01..CR-06, WR-01..WR-15, IN-01..IN-07).

Three hazards this file exists to prevent, none of them hypothetical in this project's history:

1. **An undispositioned finding.** A review with 28 named findings and a disposition table with
   fewer than 28 rows would let a real CRITICAL defect go unaddressed while every other artifact
   reports the phase closed. `test_every_review_finding_is_dispositioned_exactly_once` parses both
   documents' own ID sets and asserts they are equal, with no ID repeated.
2. **An invented enforcing check.** `CLAUDE.md` section "Threat models: a mitigation must name
   what enforces it" states a `mitigate`/`closed` row with no real, resolvable test is not a
   mitigation -- it is prose that reads like one.
   `test_every_closed_disposition_names_a_test_that_exists` resolves every `closed` row's
   `tests/<file>.py::<name>` citation with `ast.parse`, never a substring match, so a citation
   naming a real file but an invented function name is caught.
3. **An overwritten review.** Project memory records that the code-review workflow has
   overwritten a cited `REVIEW.md` before, destroying the finding IDs a disposition table names.
   `test_the_original_review_is_byte_unchanged_since_its_commit` compares the working file's git
   blob hash against the blob committed at `3df5b59574`, using read-only `--no-optional-locks`
   git calls.

A fourth test, `test_the_disposition_parser_reports_a_missing_and_an_undeclared_row`, proves the
first hazard's own detector is not vacuous: run over two synthetic tables (one missing an ID the
review declares, one carrying an ID the review never declares), the parser must name exactly the
missing ID and exactly the extra one.
"""

from __future__ import annotations

import ast
import re
import subprocess
from pathlib import Path

_REPO_ROOT: Path = Path(__file__).resolve().parents[1]

_PHASE_DIR = ".planning/phases/15-authority-resolution-discovery"
_REVIEW_REL_PATH = f"{_PHASE_DIR}/15-REVIEW.md"
_DISPOSITIONS_REL_PATH = f"{_PHASE_DIR}/15-REVIEW-DISPOSITIONS.md"
_REVIEW_PATH = _REPO_ROOT / _REVIEW_REL_PATH
_DISPOSITIONS_PATH = _REPO_ROOT / _DISPOSITIONS_REL_PATH

_REVIEW_COMMIT = "3df5b59574"

_REVIEW_ID_RE = re.compile(r"^### ((?:CR|WR|IN)-\d\d):", re.MULTILINE)
_DISPOSITION_ROW_RE = re.compile(
    r"^\|\s*((?:CR|WR|IN)-\d\d)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|\s*$", re.MULTILINE
)
_CITATION_RE = re.compile(r"(tests/[A-Za-z0-9_./]+\.py)::([A-Za-z0-9_]+)")


def _review_ids(text: str) -> frozenset[str]:
    """Every `### CR-NN:` / `### WR-NN:` / `### IN-NN:` finding heading in `15-REVIEW.md`'s own
    text, found by a line-anchored regex against the literal heading shape the review uses."""
    return frozenset(_REVIEW_ID_RE.findall(text))


def _disposition_rows(text: str) -> dict[str, dict[str, str]]:
    """Parses the five-column table `| ID | Severity | Disposition | Enforcing check or reason |
    Closing plan |`, keyed by the ID cell. A cell must not itself contain a literal `|`; every row
    this plan writes avoids one. Returns a dict so a duplicate ID silently overwrites its first
    occurrence -- callers that must detect duplication use the raw `re.findall` ID list instead."""
    rows: dict[str, dict[str, str]] = {}
    for match in _DISPOSITION_ROW_RE.finditer(text):
        finding_id, severity, disposition, enforcing, closing_plan = match.groups()
        rows[finding_id] = {
            "severity": severity.strip(),
            "disposition": disposition.strip(),
            "enforcing": enforcing.strip(),
            "closing_plan": closing_plan.strip(),
        }
    return rows


def _citations(cell: str) -> list[tuple[str, str]]:
    """Every `tests/<file>.py::<name>` span inside `cell`, as `(path, name)` pairs."""
    return _CITATION_RE.findall(cell)


def _defines_test(path: str, name: str) -> bool:
    """True only if `path` (repository-root-relative) exists and its AST contains a module-level
    `def <name>(` or `async def <name>(` -- never a substring match, so a citation naming a real
    file but an invented function is rejected rather than accidentally matched inside a docstring
    or a comment."""
    file_path = _REPO_ROOT / path
    if not file_path.is_file():
        return False
    tree = ast.parse(file_path.read_text(encoding="utf-8"))
    return any(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name
        for node in tree.body
    )


def _id_gap(
    review_ids: frozenset[str], row_ids: frozenset[str]
) -> tuple[frozenset[str], frozenset[str]]:
    """`(missing, extra)`: IDs the review declares but the table does not, and IDs the table
    carries but the review does not declare."""
    return review_ids - row_ids, row_ids - review_ids


def _synthetic_table(ids: frozenset[str]) -> str:
    """A well-formed five-column table over exactly `ids`, for the parser's own non-vacuity test.
    Disposition/citation content is a placeholder -- this helper exercises ID-set parsing only."""
    header = "| ID | Severity | Disposition | Enforcing check or reason | Closing plan |\n"
    header += "|---|---|---|---|---|\n"
    body = "".join(f"| {i} | INFO | closed | placeholder | 15-17 |\n" for i in sorted(ids))
    return header + body


def test_every_review_finding_is_dispositioned_exactly_once() -> None:
    """T-15-241. The ID set parsed from `15-REVIEW.md`'s own headings (asserted to be 28: 6 CR,
    15 WR, 7 IN) must equal the disposition table's ID set, with no ID repeated in the table."""
    review_text = _REVIEW_PATH.read_text(encoding="utf-8")
    review_ids = _review_ids(review_text)
    critical = {i for i in review_ids if i.startswith("CR-")}
    warning = {i for i in review_ids if i.startswith("WR-")}
    info = {i for i in review_ids if i.startswith("IN-")}
    assert len(review_ids) == 28, sorted(review_ids)
    assert (len(critical), len(warning), len(info)) == (6, 15, 7), (
        len(critical),
        len(warning),
        len(info),
    )

    disposition_text = _DISPOSITIONS_PATH.read_text(encoding="utf-8")
    raw_row_ids = re.findall(r"^\|\s*((?:CR|WR|IN)-\d\d)\s*\|", disposition_text, re.MULTILINE)
    assert len(raw_row_ids) == len(set(raw_row_ids)), "a finding ID appears twice in the table"

    row_ids = frozenset(_disposition_rows(disposition_text))
    missing, extra = _id_gap(review_ids, row_ids)
    assert not missing and not extra, (sorted(missing), sorted(extra))


def test_every_closed_disposition_names_a_test_that_exists() -> None:
    """T-15-242. Every row's disposition is one of `closed`/`corrected`/`accept`; every `closed`
    row carries at least one `tests/<file>.py::<name>` citation that AST-resolves to a real,
    module-level test function; every `accept` row carries a non-empty reason cell."""
    disposition_text = _DISPOSITIONS_PATH.read_text(encoding="utf-8")
    rows = _disposition_rows(disposition_text)
    assert rows, "no disposition rows parsed"

    for finding_id, row in rows.items():
        assert row["disposition"] in {"closed", "corrected", "accept"}, (
            finding_id,
            row["disposition"],
        )
        if row["disposition"] == "closed":
            citations = _citations(row["enforcing"])
            assert citations, (finding_id, "closed row carries no tests/<file>.py::<name>")
            resolved = [(p, n) for p, n in citations if _defines_test(p, n)]
            assert resolved, (finding_id, citations, "no citation resolves to a real test")
        if row["disposition"] == "accept":
            assert row["enforcing"], (finding_id, "accept row carries no reason")


def test_the_original_review_is_byte_unchanged_since_its_commit() -> None:
    """T-15-243. `git hash-object` of the working `15-REVIEW.md` must equal `git rev-parse
    3df5b59574:<path>` -- both read-only calls, `--no-optional-locks` (CR-01's own discipline)."""
    working_hash = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(_REPO_ROOT),
            "hash-object",
            "--",
            _REVIEW_REL_PATH,
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    committed_hash = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(_REPO_ROOT),
            "rev-parse",
            f"{_REVIEW_COMMIT}:{_REVIEW_REL_PATH}",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    assert working_hash == committed_hash, (working_hash, committed_hash)


def test_the_disposition_parser_reports_a_missing_and_an_undeclared_row() -> None:
    """The parser's own non-vacuity leg: over a synthetic table missing a declared ID, `_id_gap`
    names exactly that ID as missing; over a synthetic table carrying an undeclared ID, `_id_gap`
    names exactly that ID as extra."""
    review_ids = (
        frozenset(f"CR-{i:02d}" for i in range(1, 7))
        | frozenset(f"WR-{i:02d}" for i in range(1, 16))
        | frozenset(f"IN-{i:02d}" for i in range(1, 8))
    )

    missing_table = _synthetic_table(review_ids - {"CR-03"})
    row_ids_missing = frozenset(_disposition_rows(missing_table))
    missing, extra = _id_gap(review_ids, row_ids_missing)
    assert missing == {"CR-03"}, sorted(missing)
    assert not extra, sorted(extra)

    extra_table = _synthetic_table(review_ids | {"WR-99"})
    row_ids_extra = frozenset(_disposition_rows(extra_table))
    missing2, extra2 = _id_gap(review_ids, row_ids_extra)
    assert not missing2, sorted(missing2)
    assert extra2 == {"WR-99"}, sorted(extra2)
