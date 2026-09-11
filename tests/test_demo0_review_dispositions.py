"""Coverage, resolvability and immutability gates over `15-REVIEW-DISPOSITIONS.md` -- the standalone
disposition record over `15-REVIEW.md`'s 28 findings (CR-01..CR-06, WR-01..WR-15, IN-01..IN-07) --
and over `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`, the sibling record over `15-REVIEW-GAPCLOSURE.md`'s
own 15 gap-closure findings (GC-WR-01..GC-WR-09, GC-IN-01..GC-IN-06).

Four hazards this file exists to prevent, none of them hypothetical in this project's history:

1. **An undispositioned finding.** A review with 28 named findings and a disposition table with
   fewer than 28 rows would let a real CRITICAL defect go unaddressed while every other artifact
   reports the phase closed. `test_every_review_finding_is_dispositioned_exactly_once` parses both
   documents' own ID sets and asserts they are equal, with no ID repeated. The same shape guards
   the gap-closure record: `test_every_gap_closure_review_finding_is_dispositioned_exactly_once`
   does the identical check over `15-REVIEW-GAPCLOSURE.md`'s 15 `GC-` findings.
2. **An invented enforcing check, behind a real one (GC-IN-02).** `CLAUDE.md` section "Threat
   models: a mitigation must name what enforces it" states a `mitigate`/`closed` row with no real,
   resolvable test is not a mitigation -- it is prose that reads like one. The gap-closure review
   found this file's own gate resolved only the *first* citation in a row's cell, so a row citing
   one real test and one invented one still passed. `_closed_row_problems` now requires **every**
   citation in a closed row's cell to resolve -- a full `tests/<file>.py::<name>` span, a bare
   `::<name>` continuation resolved against the nearest preceding file mention, or a bare
   `test_<name>` token resolved the same way -- never a substring match, so an invented function
   name is caught wherever it sits in the cell.
   `test_the_citation_checker_rejects_a_row_with_one_invented_citation` proves the new rule catches
   what the old any-one-resolves rule missed; `test_every_closed_disposition_names_a_test_that_
   exists` and `test_every_closed_gap_closure_disposition_names_only_tests_that_exist` apply it to
   both real documents.
3. **An overwritten review.** Project memory records that the code-review workflow has
   overwritten a cited `REVIEW.md` before, destroying the finding IDs a disposition table names.
   `test_the_original_review_is_byte_unchanged_since_its_commit` compares the working file's git
   blob hash against the blob committed at `3df5b59574`, using read-only `--no-optional-locks`
   git calls. `test_the_gap_closure_review_is_byte_unchanged_since_its_commit` does the same for
   `15-REVIEW-GAPCLOSURE.md` against `9b378754d6`.
4. **History rewritten under an append-only claim.** `15-REVIEW-DISPOSITIONS.md` now carries a
   dated amendment, appended after its original content, naming the ten rows the gap-closure
   re-review found closed only for the measured shape.
   `test_the_round_one_disposition_record_only_grows` proves the bytes committed at `3be830fedf`
   are an exact prefix of the working file's own bytes -- the amendment can only ever be appended
   after them, never rewrite one.
   `test_the_amendment_supersedes_exactly_the_ten_partially_closed_rows` proves the amendment names
   exactly those ten rows, each paired with its superseding `GC-` finding, with every citation in
   the amendment's own closing-check cells resolving too.

A fifth test, `test_the_disposition_parser_reports_a_missing_and_an_undeclared_row`, proves the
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
_DISPOSITIONS_COMMIT = "3be830fedf"

# The gap-closure review and its own, sibling disposition record (GC-IN-02, Plan 15-26).
_GC_REVIEW_REL_PATH = f"{_PHASE_DIR}/15-REVIEW-GAPCLOSURE.md"
_GC_DISPOSITIONS_REL_PATH = f"{_PHASE_DIR}/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md"
_GC_REVIEW_PATH = _REPO_ROOT / _GC_REVIEW_REL_PATH
_GC_DISPOSITIONS_PATH = _REPO_ROOT / _GC_DISPOSITIONS_REL_PATH

_GC_REVIEW_COMMIT = "9b378754d6"

_REVIEW_ID_RE = re.compile(r"^### ((?:CR|WR|IN)-\d\d):", re.MULTILINE)
_DISPOSITION_ROW_RE = re.compile(
    r"^\|\s*((?:CR|WR|IN)-\d\d)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|\s*$", re.MULTILINE
)
_CITATION_RE = re.compile(r"(tests/[A-Za-z0-9_./]+\.py)::([A-Za-z0-9_]+)")

# The gap-closure review's own `### GC-(WR|IN)-NN:` heading vocabulary, and its disposition
# table's row shape -- deliberately a *different* regex from `_DISPOSITION_ROW_RE` above (which
# requires a bare `CR-`/`WR-`/`IN-` prefix immediately after the leading `|`, so it can never
# match a `GC-` row). This is what lets `_closed_row_problems`, run over the *whole*
# `15-REVIEW-DISPOSITIONS.md` file after its amendment is appended, still score only the 28
# round-one rows -- the amendment's own `GC-`-prefixed rows never match `_DISPOSITION_ROW_RE`.
_GC_REVIEW_ID_RE = re.compile(r"^### (GC-(?:WR|IN)-\d\d):", re.MULTILINE)
_GC_DISPOSITION_ROW_RE = re.compile(
    r"^\|\s*(GC-(?:WR|IN)-\d\d)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|\s*$", re.MULTILINE
)

# The amendment heading `15-REVIEW-DISPOSITIONS.md` carries after its original content, and the
# exact ten-row supersession map `<interfaces>` in `15-26-PLAN.md` specifies -- superseded
# round-one row ID -> the `GC-` finding that supersedes it.
_AMENDMENT_HEADING = (
    "## Amendment: rows the gap-closure re-review found closed only for the measured shape"
)
_EXPECTED_AMENDMENT_PAIRINGS: dict[str, str] = {
    "CR-03": "GC-WR-05",
    "CR-05": "GC-WR-01",
    "CR-06": "GC-WR-02",
    "WR-01": "GC-WR-07",
    "WR-04": "GC-WR-04",
    "WR-09": "GC-WR-03",
    "WR-10": "GC-WR-06",
    "WR-12": "GC-WR-08",
    "IN-05": "GC-IN-01",
    "IN-07": "GC-IN-03",
}

# The three citation forms `_citations` resolves (GC-IN-02). `_FILE_MENTION_RE` finds every
# `tests/<file>.py` mention (whether or not followed by `::`), used to resolve the two bare forms
# below against the nearest *preceding* file mention in the same cell.
_FILE_MENTION_RE = re.compile(r"tests/[A-Za-z0-9_./]+\.py")
# A bare `::<name>` continuation -- excluded when it is the `::` half of a full citation already
# matched by `_CITATION_RE` (that `::` is always immediately preceded by `.py`).
_BARE_COLON_NAME_RE = re.compile(r"(?<!\.py)::([A-Za-z0-9_]+)")
# A bare `test_<name>` token that is not itself part of a file mention: excluded when immediately
# preceded by `::` (a full citation's own function name) or `/` (the tail of a `tests/` path
# segment), and when immediately followed by `.py` (a file's own module stem).
_BARE_TEST_TOKEN_RE = re.compile(r"(?<!::)(?<!/)\btest_[A-Za-z0-9_]+\b(?!\.py)")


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


def _gc_disposition_rows(text: str) -> dict[str, dict[str, str]]:
    """Same five-column shape as `_disposition_rows`, over the gap-closure disposition record's
    own `GC-(WR|IN)-NN` ID vocabulary (`_GC_DISPOSITION_ROW_RE`)."""
    rows: dict[str, dict[str, str]] = {}
    for match in _GC_DISPOSITION_ROW_RE.finditer(text):
        finding_id, severity, disposition, enforcing, closing_plan = match.groups()
        rows[finding_id] = {
            "severity": severity.strip(),
            "disposition": disposition.strip(),
            "enforcing": enforcing.strip(),
            "closing_plan": closing_plan.strip(),
        }
    return rows


def _citations(cell: str) -> list[tuple[str, str]]:
    """Every citation inside `cell`, as `(path, name)` pairs, resolved in three forms (GC-IN-02):
    a full `tests/<file>.py::<name>` span; a bare `::<name>` continuation, resolved against the
    nearest preceding `tests/<file>.py` mention in the same cell; and a bare `test_<name>` token
    that is not itself part of a file mention, resolved the same way. `_closed_row_problems` then
    requires every one of these to resolve, not merely the first."""
    file_mentions = [(match.start(), match.group(0)) for match in _FILE_MENTION_RE.finditer(cell)]

    def _nearest_preceding_file(pos: int) -> str | None:
        preceding = [path for start, path in file_mentions if start < pos]
        return preceding[-1] if preceding else None

    citations: list[tuple[str, str]] = list(_CITATION_RE.findall(cell))
    for match in _BARE_COLON_NAME_RE.finditer(cell):
        path = _nearest_preceding_file(match.start())
        if path is not None:
            citations.append((path, match.group(1)))
    for match in _BARE_TEST_TOKEN_RE.finditer(cell):
        path = _nearest_preceding_file(match.start())
        if path is not None:
            citations.append((path, match.group(0)))
    return citations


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


def _closed_row_problems(text: str) -> list[str]:
    """Every problem in `text`'s five-column disposition table: a disposition value other than
    `closed`/`corrected`/`accept`; a `closed` row with no citation, or with any citation that does
    not resolve to a real, module-level test function (GC-IN-02: every citation must resolve, not
    merely one); or an `accept` row with an empty reason cell. An empty list means the table is
    clean.

    Works over either vocabulary: `_disposition_rows` (this file's own round-one `(CR|WR|IN)-NN`
    shape) is tried first; `_gc_disposition_rows` (the gap-closure record's `GC-(WR|IN)-NN` shape)
    is tried only if the first found nothing. Because `_disposition_rows`'s own regex never
    matches a `GC-` row, calling this over the *whole* `15-REVIEW-DISPOSITIONS.md` file --
    amendment included -- still scores only the 28 round-one rows; the amendment's own `GC-` rows
    mean something different in each column and are checked separately, by
    `test_the_amendment_supersedes_exactly_the_ten_partially_closed_rows`."""
    rows = _disposition_rows(text)
    if not rows:
        rows = _gc_disposition_rows(text)
    if not rows:
        return ["no disposition rows parsed"]

    problems: list[str] = []
    for finding_id, row in rows.items():
        if row["disposition"] not in {"closed", "corrected", "accept"}:
            problems.append(
                f"{finding_id}: disposition {row['disposition']!r} is not closed/corrected/accept"
            )
            continue
        if row["disposition"] == "closed":
            citations = _citations(row["enforcing"])
            if not citations:
                problems.append(f"{finding_id}: closed row carries no tests/<file>.py::<name>")
                continue
            unresolved = [c for c in citations if not _defines_test(*c)]
            if unresolved:
                problems.append(f"{finding_id}: citation(s) do not resolve to a real test: "
                                 f"{unresolved}")
        elif row["disposition"] == "accept" and not row["enforcing"]:
            problems.append(f"{finding_id}: accept row carries no reason")
    return problems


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
    """T-15-242 (strengthened by GC-IN-02). Every row's disposition is one of
    `closed`/`corrected`/`accept`; every `closed` row's citations all AST-resolve to real,
    module-level test functions -- every citation, not merely one; every `accept` row carries a
    non-empty reason cell. See `_closed_row_problems`."""
    disposition_text = _DISPOSITIONS_PATH.read_text(encoding="utf-8")
    assert _closed_row_problems(disposition_text) == []


def test_the_citation_checker_rejects_a_row_with_one_invented_citation() -> None:
    """T-15-381 (GC-IN-02). A closed row citing one real test and one invented one must be
    reported -- every citation has to resolve, not merely one. Under the pre-fix any-one-resolves
    rule this synthetic row passed silently; `_closed_row_problems` must now name it."""
    real = (
        "tests/test_demo0_git_reader.py::"
        "test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception"
    )
    invented = "tests/test_demo0_git_reader.py::test_that_does_not_exist"
    table = (
        "| ID | Severity | Disposition | Enforcing check or reason | Closing plan |\n"
        "|---|---|---|---|---|\n"
        f"| CR-01 | CRITICAL | closed | {real} and {invented} | 15-20 |\n"
    )
    problems = _closed_row_problems(table)
    assert any("CR-01" in p and "test_that_does_not_exist" in p for p in problems), problems


def test_every_gap_closure_review_finding_is_dispositioned_exactly_once() -> None:
    """T-15-382. The `### GC-(WR|IN)-NN:` heading set in `15-REVIEW-GAPCLOSURE.md` (15 in all: 9
    WR, 6 IN) must equal `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`'s own row-ID set, with no ID
    repeated in the table."""
    review_text = _GC_REVIEW_PATH.read_text(encoding="utf-8")
    review_ids = frozenset(_GC_REVIEW_ID_RE.findall(review_text))
    warning_ids = {i for i in review_ids if i.startswith("GC-WR-")}
    info_ids = {i for i in review_ids if i.startswith("GC-IN-")}
    assert len(review_ids) == 15, sorted(review_ids)
    assert (len(warning_ids), len(info_ids)) == (9, 6), (len(warning_ids), len(info_ids))

    disposition_text = _GC_DISPOSITIONS_PATH.read_text(encoding="utf-8")
    raw_row_ids = re.findall(r"^\|\s*(GC-(?:WR|IN)-\d\d)\s*\|", disposition_text, re.MULTILINE)
    assert len(raw_row_ids) == len(set(raw_row_ids)), "a GC finding ID appears twice in the table"

    row_ids = frozenset(_gc_disposition_rows(disposition_text))
    missing, extra = _id_gap(review_ids, row_ids)
    assert not missing and not extra, (sorted(missing), sorted(extra))


def test_every_closed_gap_closure_disposition_names_only_tests_that_exist() -> None:
    """T-15-382. The same `_closed_row_problems` rule, applied to
    `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`: every `closed`/`corrected`/`accept` disposition is
    well-formed, and every `closed` row's citations all resolve."""
    disposition_text = _GC_DISPOSITIONS_PATH.read_text(encoding="utf-8")
    assert _closed_row_problems(disposition_text) == []


def test_the_gap_closure_review_is_byte_unchanged_since_its_commit() -> None:
    """T-15-385. `git hash-object` of the working `15-REVIEW-GAPCLOSURE.md` must equal
    `git rev-parse 9b378754d6:<path>` -- both read-only, `--no-optional-locks` calls. Passes
    today (nothing has touched this file yet); its non-vacuity is the Step D probe recorded in
    `15-GAP-RED-OBSERVATIONS.md`."""
    working_hash = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(_REPO_ROOT),
            "hash-object",
            "--",
            _GC_REVIEW_REL_PATH,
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
            f"{_GC_REVIEW_COMMIT}:{_GC_REVIEW_REL_PATH}",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    assert working_hash == committed_hash, (working_hash, committed_hash)


def test_the_round_one_disposition_record_only_grows() -> None:
    """T-15-384. The bytes committed at `3be830fedf` -- CRLF normalised to LF on both sides -- must
    be an exact prefix of the working file's own bytes: the amendment only ever appends after
    them, never rewrites one. Passes today (nothing has been appended yet); its non-vacuity is the
    Step D probe recorded in `15-GAP-RED-OBSERVATIONS.md`."""
    committed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(_REPO_ROOT),
            "show",
            f"{_DISPOSITIONS_COMMIT}:{_DISPOSITIONS_REL_PATH}",
        ],
        capture_output=True,
        check=True,
    ).stdout
    working = _DISPOSITIONS_PATH.read_bytes()
    committed_lf = committed.replace(b"\r\n", b"\n")
    working_lf = working.replace(b"\r\n", b"\n")
    assert working_lf.startswith(committed_lf), (
        "committed bytes are not a prefix of the working file"
    )


def test_the_amendment_supersedes_exactly_the_ten_partially_closed_rows() -> None:
    """T-15-383. The text after `_AMENDMENT_HEADING` holds a table pairing each of the ten rows
    the gap-closure re-review found closed only for the measured shape with its superseding `GC-`
    finding, exactly as `_EXPECTED_AMENDMENT_PAIRINGS` maps them -- and every citation in the
    amendment's own closing-check cells resolves."""
    text = _DISPOSITIONS_PATH.read_text(encoding="utf-8")
    assert _AMENDMENT_HEADING in text, "amendment heading not found"
    amendment_text = text.split(_AMENDMENT_HEADING, 1)[1]

    superseded_to_gc: dict[str, str] = {}
    citations: list[tuple[str, str]] = []
    for match in _GC_DISPOSITION_ROW_RE.finditer(amendment_text):
        gc_id, superseded, _shape, closing_check, _plan = match.groups()
        superseded_to_gc[superseded.strip()] = gc_id
        citations.extend(_citations(closing_check))

    assert superseded_to_gc == _EXPECTED_AMENDMENT_PAIRINGS, superseded_to_gc
    assert citations, "no citations found in the amendment's closing-check cells"
    unresolved = [c for c in citations if not _defines_test(*c)]
    assert not unresolved, unresolved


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
