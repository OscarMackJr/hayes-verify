"""Governance Coverage Phase 13, plan 13-02 (D13-02/D13-04).

Builds two things over
`.planning/phases/07-stream-evidence-readers/07-SECURITY.md` -- Phase 7's threat register:

1. An AST-based resolver proving every `test_*` identifier the register's mitigation cells cite
   resolves to a real, collected test function in the tree, or is named as a declared Finding.
2. A three-way enforcement-kind classifier (resolvable test / named shell command / `accept`
   disposition) that fails closed on any row that is none of the three.

Resolution here is `ast.parse` over source text -- exactly the shape
`_collected_test_function_names` and `_test_module_stems` already take in
`tests/test_portfolio_envelope_boundary_agreement.py` -- never a nested pytest invocation, which
would spin up a second session sharing this repository's fixed temporary-directory root with
whatever invoked this file. This module declares its own, fresh module-level constants; it
imports nothing from, and edits nothing in, that file, the Phase 9 certification-record gate
file, or either checkpoint-classifier copy scoped to Phase 6/`d4_15` and `d5_13`.

**What this gate does not cover.** It does not execute any of the shell commands the register
names as an enforcing check (a `git`- or interpreter-prefixed backtick string) -- it only
recognises that such a citation exists and classifies it `"command"`, never `"test"`. It does not
judge whether an `accept` row's own rationale is an adequate justification for the risk taken --
an `accept` disposition always classifies `"accept"`, regardless of what its rationale text
happens to contain.

**IN-03: the command-recognition allowlist is deliberately narrow, not an oversight.**
`_COMMAND_FIRST_TOKENS` is exactly `("git", "pytest", "./.venv/Scripts/python.exe")` -- a
`grep`-only enforcing check (as `07-SECURITY.md` names in `T-7-15`, `T-7-38`, `T-7-46`) is not
recognised as a command citation at all. Measured: all three of those rows also cite a
resolvable test in the same mitigation cell, so each classifies `"test"` today and nothing is
red. A future row whose *only* control is a `grep` gate would classify `"unclassified"` -- which
is red, not green -- so this narrowness is fail-closed by construction. No check is claimed for
the allowlist's own exhaustiveness; it is a documented, deliberate choice, not an enforced one.
"""

from __future__ import annotations

import ast
import re
from functools import lru_cache
from pathlib import Path
from typing import Final

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PHASE_SEVEN_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "07-stream-evidence-readers"
SECURITY_PATH: Final[Path] = PHASE_SEVEN_DIR / "07-SECURITY.md"
TESTS_DIR: Final[Path] = REPO_ROOT / "tests"


@lru_cache(maxsize=1)
def _security_document_text() -> str:
    """`07-SECURITY.md`'s full text, read once and cached. Not memoised at import time: a
    missing file must fail loudly the first time a test actually needs it, not at collection
    time for every other test module in the suite."""
    return SECURITY_PATH.read_text(encoding="utf-8")


@lru_cache(maxsize=1)
def _test_module_stems() -> frozenset[str]:
    """Every real `tests/test_*.py` module stem, derived from the tree rather than hand-written --
    the same "derive from a glob, assert non-empty" discipline
    `tests/test_portfolio_envelope_boundary_agreement.py`'s own `_test_module_stems` uses. A bare
    module filename mentioned in a register cell's prose must not be mistaken for a cited test
    function."""
    stems = frozenset(p.stem for p in TESTS_DIR.glob("test_*.py"))
    assert stems, "test module stem derivation found nothing -- vacuous derivation"
    return stems


def _collected_test_function_names(source_text: str) -> frozenset[str]:
    """Every top-level `def test_...`/`async def test_...` name in `source_text`, found by
    parsing the AST rather than grepping for the substring `def test_` -- which would also match
    a `test_` name mentioned inside a string literal or a comment. Copied verbatim in shape from
    the analog's own helper of the same name; no Phase 7-specific change is needed."""
    tree = ast.parse(source_text)
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith(
            "test_"
        ):
            names.add(node.name)
    return frozenset(names)


@lru_cache(maxsize=1)
def _all_collected_test_function_names() -> frozenset[str]:
    """The union of `_collected_test_function_names` over every real `tests/test_*.py` file --
    the resolution target for every citation the register makes, against whichever file each
    citation itself names."""
    names: set[str] = set()
    for path in TESTS_DIR.glob("test_*.py"):
        names |= _collected_test_function_names(path.read_text(encoding="utf-8"))
    assert names, "collected test function derivation found nothing -- vacuous derivation"
    return frozenset(names)


# --- Register and header parsing ---------------------------------------------------------

_REGISTER_ROW_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"^\|\s*T-7-\d+\s*\|.*\|\s*$", re.MULTILINE
)
_HEADER_ROW_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"^\|\s*Threat ID\s*\|.*\|\s*$", re.MULTILINE
)
_UNESCAPED_PIPE_PATTERN: Final[re.Pattern[str]] = re.compile(r"(?<!\\)\|")


def _split_table_row(row_line: str) -> tuple[str, ...]:
    """A markdown table row split on unescaped `|` only -- a cell containing a shell pipe (e.g.
    a `grep` pipeline) escapes it as a backslash-pipe, and a naive split on every `|` miscounts
    such a row's cells."""
    cells = _UNESCAPED_PIPE_PATTERN.split(row_line)
    return tuple(cell.strip() for cell in cells[1:-1])


def _register_rows(document_text: str) -> tuple[tuple[str, ...], ...]:
    """Every threat-register row in `document_text`, split into its own cells. Asserted
    non-empty: a renamed heading or an emptied table must fail loudly, not pass over nothing.

    WR-06: every row is also asserted to carry exactly the header's own cell count, derived from
    this same `document_text` via the module-level header parser -- never the cached
    real-document accessor, which would reintroduce the ambient-dependency shape WR-08 was fixed
    for. All 53 live rows currently have exactly 7 cells (measured: header 7,
    `Counter({7: 53})`), so nothing is broken today -- but an unescaped `|` in a future register
    edit shifts every later cell, silently truncating the Mitigation Plan cell or raising a bare
    `IndexError`, in a document whose entire premise is verbatim transcription of prose that
    routinely contains shell pipelines. The guard names the offending row(s) by their first cell
    rather than failing opaquely."""
    lines = [line for line in document_text.splitlines() if _REGISTER_ROW_PATTERN.match(line)]
    assert lines, "register-row derivation found nothing -- vacuous derivation"
    rows = tuple(_split_table_row(line) for line in lines)
    width = len(_header_cells(document_text))
    ragged = [row[0] for row in rows if len(row) != width]
    assert not ragged, (
        f"register row(s) do not have the header's {width} cells -- an unescaped `|` shifts "
        f"every later cell and silently truncates the Mitigation Plan, dropping citations: "
        f"{ragged}"
    )
    return rows


def _header_cells(document_text: str) -> tuple[str, ...]:
    """The threat-register table's own header row, split the same way a data row is -- so
    column position is derived from the document, never hard-coded."""
    match = _HEADER_ROW_PATTERN.search(document_text)
    assert match, "threat register header row not found -- vacuous derivation"
    return _split_table_row(match.group(0))


@lru_cache(maxsize=1)
def _real_header_cells() -> tuple[str, ...]:
    return _header_cells(_security_document_text())


def _column_index(header_cells: tuple[str, ...], name_prefix: str) -> int:
    """The index of the first header cell whose text (case-insensitively) starts with
    `name_prefix` -- e.g. `"Mitigation Plan"` matches the real header's longer cell text
    without a hard-coded position."""
    lowered_prefix = name_prefix.lower()
    for index, cell in enumerate(header_cells):
        if cell.strip().lower().startswith(lowered_prefix):
            return index
    raise AssertionError(f"no header column starts with {name_prefix!r}: {header_cells}")


def _mitigation_cell(row_cells: tuple[str, ...], header_cells: tuple[str, ...]) -> str:
    """The row's Mitigation Plan cell, located by the header's own column position."""
    return row_cells[_column_index(header_cells, "Mitigation Plan")]


# --- Per-cell citation extraction ---------------------------------------------------------

# A `tests/` prefix followed by one or more `[A-Za-z0-9_-]+` segments separated by `/`, ending
# `.py` -- each segment forbids `.`, so `tests/../../etc/foo.py` (WR-07's traversal probe)
# cannot match at all, unlike the prior pattern's unrestricted `[A-Za-z0-9_./-]+` class.
_FILE_PATH_PATTERN: Final[str] = r"tests/[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*\.py"
_CELL_TOKEN_PATTERN: Final[re.Pattern[str]] = re.compile(
    rf"(?P<file>{_FILE_PATH_PATTERN})|(?P<name>\btest_[a-z0-9_]+)"
)
_BACKTICK_SPAN_PATTERN: Final[re.Pattern[str]] = re.compile(r"`([^`]*)`")
_COMMAND_FIRST_TOKENS: Final[tuple[str, ...]] = ("git", "pytest", "./.venv/Scripts/python.exe")


def _is_glob_mention(text: str, match: re.Match[str]) -> bool:
    """`True` when `match` is immediately followed by `*` in `text` -- the derive-not-enumerate
    answer to a bare naming-convention glob mention (a prose reference to every file under one
    prefix), which names a convention, not a citation of a real function or file."""
    end = match.end()
    return end < len(text) and text[end] == "*"


def _command_backtick_spans(cell_text: str) -> tuple[tuple[int, int], ...]:
    """Every backtick-quoted span in `cell_text` whose own content, stripped, begins `git`,
    `pytest`, or the pinned interpreter path -- a shell-command citation (this gate's Task 2
    classifies these), not a test-name citation, even when the command embeds a
    `path::test_name` argument or names several test files."""
    spans: list[tuple[int, int]] = []
    for match in _BACKTICK_SPAN_PATTERN.finditer(cell_text):
        content = match.group(1).strip()
        first_token = content.split()[0] if content else ""
        if first_token in _COMMAND_FIRST_TOKENS:
            spans.append((match.start(1), match.end(1)))
    return tuple(spans)


def _inside_any_span(position: int, spans: tuple[tuple[int, int], ...]) -> bool:
    return any(start <= position < end for start, end in spans)


_COMMAND_ARG_CITATION_PATTERN: Final[re.Pattern[str]] = re.compile(
    rf"(?P<file>{_FILE_PATH_PATTERN})::(?P<name>test_[a-z0-9_]+)"
)


def _command_span_citations(cell_text: str) -> frozenset[tuple[str | None, str]]:
    """`path::name` pairs passed as arguments inside `cell_text`'s command backtick spans.
    These are real citations of real functions -- the command form (recognised by
    `_command_backtick_spans`) is a *classification* fact that Task 2's
    `_cell_has_command_citation` acts on, not a licence for the resolver to skip the name the
    command names. Measured against the live register before this existed: two genuine,
    resolvable citations
    (`test_no_real_credential_or_key_material_in_the_repository`,
    `test_suite_wide_network_capable_imports_are_confined`, both `T-7-13`'s `07-10` block) sat
    inside this exact hole. Only a full `path::name` pairing is recovered here -- a bare
    `test_`-prefixed word inside a command (a filename fragment, a `-k` needle) is not, because
    it never matches this pattern's `::` requirement."""
    found: set[tuple[str | None, str]] = set()
    for start, end in _command_backtick_spans(cell_text):
        for match in _COMMAND_ARG_CITATION_PATTERN.finditer(cell_text[start:end]):
            found.add((match.group("file"), match.group("name")))
    return frozenset(found)


def _cell_citations(
    cell_text: str, module_stems: frozenset[str]
) -> frozenset[tuple[str | None, str]]:
    """Every test-name citation in one mitigation cell, as `(file_or_none, name)` pairs --
    the union of two sources. First, a left-to-right positional scan, tracking the last
    `tests/*.py` path seen; a `test_[a-z0-9_]+` match bound to that path (immediately preceded
    by `::`, or directly adjacent to the path itself) is emitted as `(current_file, name)`; any
    other match is emitted as `(None, name)`. This scan excludes a match equal to a real module
    stem (a bare file mention, not a function citation), a match immediately followed by `*` (a
    naming-convention glob mention), and any match lexically inside a command backtick span --
    a bare `test_`-prefixed word inside a command (a filename fragment, a `-k` needle) must not
    be mistaken for a citation by the scan. Second, `_command_span_citations`: a `path::name`
    pair written as a pytest *argument* inside a command span is nonetheless a citation of a
    real function, and is resolved here rather than dropped -- measured against the live
    register, two genuine, resolvable citations were inside that exact hole before this union
    existed. This is the one place the analog's simpler citation extractor is extended rather
    than pasted: Phase 7's cells carry bare `::name` continuations and embedded multi-file
    command citations that a document-wide, file-unaware scan cannot tell apart."""
    command_spans = _command_backtick_spans(cell_text)
    citations: set[tuple[str | None, str]] = set()
    current_file: str | None = None
    for match in _CELL_TOKEN_PATTERN.finditer(cell_text):
        if _inside_any_span(match.start(), command_spans):
            continue
        file_group = match.group("file")
        if file_group is not None:
            # Only a full `path::name` pairing opens a new citation context. A bare file
            # mention with no `::` immediately following it (form 3 -- a whole-file gate
            # reference in prose) must not hijack a later bare `::name` continuation that
            # belongs to the citation context opened earlier in the same cell.
            if cell_text[match.end() : match.end() + 2] == "::":
                current_file = file_group
            continue
        name = match.group("name")
        if name is None or _is_glob_mention(cell_text, match) or name in module_stems:
            continue
        preceding = cell_text[: match.start()]
        # IN-01: the second disjunct this line once carried (`current_file is not None and
        # preceding.endswith(current_file)`) was measured dead -- deleted, not narrowed. See
        # 13-11-SUMMARY.md for the byte-identical citation-set proof that justified deleting it
        # rather than restoring it with a counter-example.
        bound = preceding.endswith("::")
        citations.add((current_file if bound else None, name))
    citations |= _command_span_citations(cell_text)
    return frozenset(citations)


_SENTENCE_BOUNDARY_PATTERN: Final[re.Pattern[str]] = re.compile(r";|<br>|\.\s")

# The assertion vocabulary, derived from a live enumeration of all twenty command spans in
# 07-SECURITY.md's register (recorded in 13-11-SUMMARY.md), not pasted from 13-REVIEW.md's
# suggested `stays?\s+green` -- nine of the twenty spans write a bare `` ` green,`` with no
# preceding verb, and pasting the review's pattern verbatim would reclassify those nine
# genuine, named, asserted controls as unenforced. Per-form span counts measured at plan/task
# time: `exit(s|ing) 0` (3: T-7-10, T-7-11, T-7-26), `green` (10: T-7-13, one `stays green`
# plus nine bare), `is unchanged` (1: T-7-17), `no longer shows`/`shows?` (2: T-7-27, T-7-34),
# `equality` (1: T-7-17), `passes` (1: T-7-54). The two remaining spans (T-7-12's sentence-final
# form and T-7-24's `disambiguates` form) are not credited by this vocabulary; both rows already
# classify `"test"` via a separate citation in the same cell, so this does not move the census.
_COMMAND_ASSERTION_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"exit(?:s|ing)\s+0|green|passes|is unchanged|no longer shows|shows?|equality",
    re.IGNORECASE,
)


def _command_assertion_window(cell_text: str, span_end: int) -> str:
    """Up to 120 characters of `cell_text` following a command span's end, truncated at the
    first `;`, `<br>`, or sentence terminator (a `.` followed by whitespace) -- the span's own
    sentence, not the whole cell. Bounding here, rather than splitting only on `;`, is what
    makes CR-05's reproduction fail (its assertion-free clause ends at a `;`) and what correctly
    excludes the one measured span whose own sentence ends immediately
    (`` `. The continuous form ...``, T-7-12)."""
    window = cell_text[span_end : span_end + 120]
    boundary = _SENTENCE_BOUNDARY_PATTERN.search(window)
    return window[: boundary.start()] if boundary else window


def _cell_has_command_citation(cell_text: str) -> bool:
    """`True` only when at least one `git`/`pytest`/interpreter-prefixed backtick span in
    `cell_text` is followed, within its own sentence, by an assertion drawn from
    `_COMMAND_ASSERTION_PATTERN` -- `CLAUDE.md` requires "a named command *with its assertion*",
    so a command named as a threat rather than as a control (CR-05's `git clean -fd` risk
    mention) no longer classifies `"command"`.

    What this predicate does and does not assert: it asserts that a command is *named with its
    assertion*, satisfying the letter of `CLAUDE.md`'s rule. It does not, and cannot, assert
    that the command is re-runnable today. `T-7-34`'s trailing text
    (`` ` to show the scratch file gone before committing``) is a genuine assertion attached to
    a named command, so it still classifies `"command"` after this fix -- even though
    `07-SECURITY.md`'s own Verification Method calls that command "a one-time Task-3 attestation
    ... not independently re-runnable today." That re-runnability question is a semantic
    judgement no regular expression settles; plan `13-14`'s disposition table records it
    `accept` with this reasoning, and this predicate is deliberately not widened to exclude
    `T-7-34` by an accident of wording."""
    for _, end in _command_backtick_spans(cell_text):
        if _COMMAND_ASSERTION_PATTERN.search(_command_assertion_window(cell_text, end)):
            return True
    return False


# --- Findings-section derivation ---------------------------------------------------------


def _section_text(document_text: str, heading: str) -> str:
    """`document_text` sliced from `heading` (an exact `## ...` line) to the next level-two
    heading or the end of the document. Asserts the heading exists -- a renamed or removed
    heading is a loud failure, not a silently empty section."""
    pattern = re.compile(rf"^{re.escape(heading)}\s*$(.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)
    match = pattern.search(document_text)
    assert match, f"heading {heading!r} not found -- vacuous derivation"
    return match.group(1)


def _bare_cited_test_names(text: str, module_stems: frozenset[str]) -> frozenset[str]:
    """Every `test_[a-z0-9_]+` identifier named anywhere in `text`, minus real module stems and
    glob-pattern mentions -- the document-wide scan used for prose sections (Findings) that
    carry no per-cell file-binding structure to track."""
    names: set[str] = set()
    for match in re.finditer(r"\btest_[a-z0-9_]+", text):
        if _is_glob_mention(text, match):
            continue
        names.add(match.group(0))
    return frozenset(names) - module_stems


_FINDING_HEADING_PATTERN: Final[re.Pattern[str]] = re.compile(r"^### Finding \d+.*$", re.MULTILINE)
_UNRESOLVED_KEYWORD_PATTERN: Final[re.Pattern[str]] = re.compile(r"unresolv", re.IGNORECASE)


def _finding_subsections(findings_section_text: str) -> tuple[str, ...]:
    """Every `### Finding N ...` subsection's own text, bounded to the next `### ` heading or the
    end of the section -- so a keyword or identifier in one Finding's prose is never attributed
    to a different, adjacent Finding.

    WR-09: returns an empty tuple when the `## Findings` section exists but declares no findings
    at all. A clean register -- the desirable end state -- is a valid, green state, distinct from
    a renamed or deleted `## Findings` heading, which `_section_text` already fails on loudly
    before this function ever runs. The `unresolved == declared` and `unclassified == declared`
    equalities in the two gates below still bind against the empty set produced here, which is
    the behaviour that makes this relaxation safe -- asserted directly by
    `test_the_phase_seven_citation_resolver_can_actually_fire`'s empty-Findings leg, not assumed."""
    headings = list(_FINDING_HEADING_PATTERN.finditer(findings_section_text))
    if not headings:
        return ()
    sections = []
    for index, heading in enumerate(headings):
        end = (
            headings[index + 1].start()
            if index + 1 < len(headings)
            else len(findings_section_text)
        )
        sections.append(findings_section_text[heading.start() : end])
    return tuple(sections)


@lru_cache(maxsize=8)
def _declared_unresolvable(document_text: str) -> frozenset[str]:
    """The `test_*` identifiers named inside a `### Finding` subsection whose own text declares
    the citation unresolved/unresolvable -- detected by the keyword `unresolv`, never a
    hand-listed name. A Finding that merely mentions a real test's name as supporting evidence
    (e.g. explaining a disposition escalation) contributes no names, because its own subsection
    carries no such keyword."""
    findings_text = _section_text(document_text, "## Findings")
    stems = _test_module_stems()
    names: set[str] = set()
    for subsection in _finding_subsections(findings_text):
        if _UNRESOLVED_KEYWORD_PATTERN.search(subsection):
            names |= _bare_cited_test_names(subsection, stems)
    return frozenset(names)


# --- Task 1: the citation resolver gate ---------------------------------------------------


def test_every_phase_seven_security_test_citation_resolves() -> None:
    """D13-02's executable resolver gate. Every `test_*` identifier cited across
    `07-SECURITY.md`'s register must resolve to a real, collected test function -- unless
    `07-SECURITY.md`'s own `## Findings` section names it, in which case it is a declared, known
    gap, not a silent one. The equality below is checked in both directions: an unresolved
    citation the Findings section does not declare is red, and a declared Finding whose citation
    in fact resolves is also red."""
    assert SECURITY_PATH.is_file(), f"expected {SECURITY_PATH} to exist -- the register is missing"
    text = _security_document_text()
    stems = _test_module_stems()
    header = _real_header_cells()
    rows = _register_rows(text)
    collected = _all_collected_test_function_names()

    cited: set[tuple[str | None, str]] = set()
    for row in rows:
        cited |= _cell_citations(_mitigation_cell(row, header), stems)
    assert cited, (
        "extracted zero test citations from the register -- a vacuous extraction would let "
        "this gate pass over an empty or renamed document"
    )

    unresolved = frozenset(name for _, name in cited if name not in collected)
    declared = _declared_unresolvable(text)
    assert unresolved == declared, (
        f"unresolved citation set does not equal the register's own declared Findings -- "
        f"unresolved but undeclared: {sorted(unresolved - declared)}, "
        f"declared but resolving: {sorted(declared - unresolved)}"
    )

    wrong_file_offenders: list[tuple[str, str]] = []
    for file, name in cited:
        if file is None or name in declared:
            continue
        candidate_path = (REPO_ROOT / file).resolve()
        assert candidate_path.is_relative_to(TESTS_DIR), (
            f"cited file {file} resolves outside tests/: {candidate_path}"
        )
        assert candidate_path.is_file(), f"cited file {file} does not exist"
        resolved_here = _collected_test_function_names(candidate_path.read_text(encoding="utf-8"))
        if name not in resolved_here:
            wrong_file_offenders.append((file, name))
    assert not wrong_file_offenders, (
        f"citation(s) resolve somewhere in the tree but not in their own cited file: "
        f"{wrong_file_offenders}"
    )


def test_the_phase_seven_citation_resolver_can_actually_fire() -> None:
    """D10-04/D11-02's mandatory non-vacuity control, reproduced Phase-7-shaped. Thirteen legs:
    the analog's four (invented prefixed name, real name, invented unprefixed name, stem-versus-
    function discrimination), a fifth proving the Findings pin is checked in both directions, a
    sixth proving the bare `::name` continuation form binds to the file named earlier in the
    same cell, a seventh (CR-04) proving an invented name written as a `path::name` pytest
    argument *inside* a command span is extracted and reported unresolved, an eighth proving
    the recovery does not over-correct (a command span naming a real test file with no `::name`
    pairing, plus a bare module-stem mention outside the span, still contributes no citation),
    a ninth (WR-07) proving a traversal-shaped path contributes no citation, a tenth
    proving the narrowed path pattern did not also drop the ordinary, non-traversal
    `path::name` form, an eleventh (WR-04) proving a block citing only a declared-unresolvable
    name classifies `"unclassified"`, not `"test"`, a twelfth (the WR-04 non-over-correction
    direction) proving the same name genuinely resolving still classifies `"test"`, and a
    thirteenth (WR-09, both directions) proving `_declared_unresolvable` returns the empty
    frozenset for a document whose `## Findings` section exists but declares nothing, while
    still raising for a document with no `## Findings` heading at all."""
    stems = _test_module_stems()
    collected = _all_collected_test_function_names()

    invented = "test_this_name_was_never_shipped_in_phase_seven"
    cited_1 = _cell_citations(f"the enforcing check is `{invented}`.", stems)
    assert cited_1 == frozenset({(None, invented)}), cited_1
    unresolved_1 = frozenset(name for _, name in cited_1 if name not in collected)
    assert unresolved_1 == frozenset({invented}), (
        f"leg 1 failed: an invented citation was not reported unresolved (got {unresolved_1})"
    )

    real_name = min(collected)
    real_cell = f"the enforcing check is `{real_name}`, which genuinely exists."
    cited_2 = _cell_citations(real_cell, stems)
    unresolved_2 = frozenset(name for _, name in cited_2 if name not in collected)
    assert unresolved_2 == frozenset(), (
        f"leg 2 failed: a real citation was reported unresolved (got {unresolved_2})"
    )

    invented_unprefixed = "test_zzz_never_shipped_anywhere_in_phase_seven_at_all"
    cited_3 = _cell_citations(f"see `{invented_unprefixed}`.", stems)
    assert cited_3 == frozenset({(None, invented_unprefixed)}), cited_3
    unresolved_3 = frozenset(name for _, name in cited_3 if name not in collected)
    assert unresolved_3 == frozenset({invented_unprefixed}), unresolved_3

    stem = min(stems)
    stem_cell = f"`tests/{stem}.py::{real_name}` and also the module `{stem}`."
    cited_4 = _cell_citations(stem_cell, stems)
    cited_names_4 = {name for _, name in cited_4}
    assert real_name in cited_names_4, cited_names_4
    assert stem not in cited_names_4, cited_names_4

    synthetic_document = (
        "## Findings\n\n"
        "### Finding 1 -- a synthetic over-declaration\n\n"
        f"This Finding declares `{real_name}` as unresolved, but it genuinely resolves "
        "against the real tree.\n\n"
        "## Verification Method\n"
    )
    declared_5 = _declared_unresolvable(synthetic_document)
    unresolved_5 = frozenset(name for name in (real_name,) if name not in collected)
    assert real_name in declared_5, declared_5
    assert unresolved_5 == frozenset(), unresolved_5
    assert unresolved_5 != declared_5, (
        "leg 5 failed: an over-declared Finding naming a citation that genuinely resolves must "
        "mismatch the (empty) unresolved set -- a subtraction-only check would wrongly pass this"
    )

    other_real_name = sorted(collected)[1]
    continuation_cell = f"`tests/{stem}.py::{real_name}`, `::{other_real_name}`"
    cited_6 = _cell_citations(continuation_cell, stems)
    assert cited_6 == frozenset(
        {(f"tests/{stem}.py", real_name), (f"tests/{stem}.py", other_real_name)}
    ), cited_6

    # Leg 7 (CR-04, the fail-open direction): an invented name written as a `path::name`
    # pytest argument inside a command span is extracted and reported unresolved -- this is
    # the leg that would have caught the defect.
    invented_command_arg = "test_a_control_that_was_never_written"
    command_cell = (
        f"enforced by `./.venv/Scripts/python.exe -m pytest -q "
        f"tests/{stem}.py::{invented_command_arg} -x` staying green"
    )
    cited_7 = _cell_citations(command_cell, stems)
    assert cited_7 == frozenset({(f"tests/{stem}.py", invented_command_arg)}), cited_7
    unresolved_7 = frozenset(name for _, name in cited_7 if name not in collected)
    assert unresolved_7 == frozenset({invented_command_arg}), (
        f"leg 7 failed: an invented path::name citation inside a command span was not "
        f"reported unresolved (got {unresolved_7})"
    )

    # Leg 8 (the non-over-correction direction): a command span naming a real test file with
    # no `::name` pairing, plus a bare `test_`-prefixed word that is a module stem, still
    # contributes no citation -- the positional scan's span exclusion is intact.
    no_pairing_cell = f"`git diff --quiet -- tests/{stem}.py` exits 0, and also `{stem}`."
    cited_8 = _cell_citations(no_pairing_cell, stems)
    assert cited_8 == frozenset(), (
        f"leg 8 failed: a command span with no ::name pairing plus a bare module-stem "
        f"mention contributed a citation (got {cited_8})"
    )

    # Leg 9 (WR-07, the fail-open direction): a traversal-shaped path never forms a *file-bound*
    # citation -- `_FILE_PATH_PATTERN`'s narrowed segment class cannot match a path containing
    # `..`, so no `(file, name)` pair naming a path outside `tests/` is ever produced, and the
    # read site can never be steered there. Deviating from this plan's own Step A text, which
    # anticipated an *empty* result: the bare `test_x` token still surfaces as an unbound
    # `(None, "test_x")` citation, because `_CELL_TOKEN_PATTERN`'s `name` alternative matches it
    # independently of the failed `file` alternative. Suppressing that too would be an
    # over-correction -- an invented name in this exact position must still be reported
    # unresolved by the main gate, which it is. Recorded in 13-11-SUMMARY.md.
    traversal_cell = "see `tests/../../etc/foo.py::test_x`"
    cited_9 = _cell_citations(traversal_cell, stems)
    assert cited_9 == frozenset({(None, "test_x")}), (
        f"leg 9 failed: a traversal-shaped path formed a file-bound citation (got {cited_9})"
    )
    assert all(file is None for file, _ in cited_9), (
        f"leg 9 failed: a traversal-shaped path was bound to a file (got {cited_9})"
    )

    # Leg 10 (the non-over-correction direction): an ordinary `tests/name.py::test_x` form,
    # with no traversal segment, still resolves -- proves the narrowed pattern did not also
    # drop the genuine form.
    ordinary_cell = f"see `tests/{stem}.py::{real_name}`"
    cited_10 = _cell_citations(ordinary_cell, stems)
    assert cited_10 == frozenset({(f"tests/{stem}.py", real_name)}), cited_10

    # Leg 11 (WR-04, the fail-open direction): a block whose only citation exists solely as a
    # declared-unresolvable Finding classifies "unclassified", not "test" -- the escape hatch
    # CLAUDE.md names first (a register naming a check that does not exist, declaring it in
    # `## Findings`, and being credited as enforced). Measured pre-fix: this exact synthetic
    # classified "test".
    wr04_invented = "test_wr04_synthetic_never_shipped_anywhere"
    wr04_declared_doc = (
        "## Findings\n\n"
        f"### Finding 1 -- a synthetic declared-unresolvable citation\n\n"
        f"This Finding declares `{wr04_invented}` as unresolved.\n\n"
        "## Verification Method\n"
    )
    wr04_declared = _declared_unresolvable(wr04_declared_doc)
    wr04_block = f"the enforcing check is `{wr04_invented}`, declared as a Finding."
    wr04_kind = _block_enforcement_kind(wr04_block, "mitigate", stems, collected, wr04_declared)
    assert wr04_kind == "unclassified", (
        f"leg 11 failed: a block citing only a declared-unresolvable name classified "
        f"{wr04_kind!r}, not 'unclassified' -- a declared gap must not be credited as enforced"
    )

    # Leg 12 (the non-over-correction direction): the *same* name, when it genuinely resolves,
    # still classifies "test" -- proves the WR-04 fix keys on non-existence in `collected`, not
    # merely on the name's presence in `declared`.
    wr04_resolving_block = f"the enforcing check is `{real_name}`, declared as a Finding."
    wr04_resolving_declared = frozenset({real_name})
    wr04_resolving_kind = _block_enforcement_kind(
        wr04_resolving_block, "mitigate", stems, collected, wr04_resolving_declared
    )
    assert wr04_resolving_kind == "test", (
        f"leg 12 failed: a genuinely resolving name that also happens to be declared classified "
        f"{wr04_resolving_kind!r}, not 'test'"
    )

    # Leg 13 (WR-09, both directions): `_declared_unresolvable` returns the empty frozenset for
    # a document whose `## Findings` section exists but declares no findings, and still raises
    # for a document with no `## Findings` heading at all. Measured pre-fix: the empty-Findings
    # direction raised `AssertionError: no '### Finding N' subsections found`.
    wr09_empty_doc = (
        "## Findings\n\nNothing to declare in this register right now.\n\n## Verification Method\n"
    )
    wr09_empty_declared = _declared_unresolvable(wr09_empty_doc)
    assert wr09_empty_declared == frozenset(), (
        f"leg 13 failed: an empty (but present) Findings section did not derive to the empty "
        f"set (got {wr09_empty_declared})"
    )
    wr09_missing_heading_doc = "## Verification Method\nno Findings heading at all here.\n"
    wr09_missing_heading_raised = False
    try:
        _declared_unresolvable(wr09_missing_heading_doc)
    except AssertionError as exc:
        wr09_missing_heading_raised = True
        assert "not found" in str(exc), (
            f"leg 13 failed: wrong-shaped failure for a missing '## Findings' heading: {exc}"
        )
    assert wr09_missing_heading_raised, (
        "leg 13 failed: a document with no '## Findings' heading did not raise"
    )


def test_a_ragged_register_row_is_a_loud_failure() -> None:
    """WR-06: `_register_rows` asserts every row carries the header's own cell count before
    returning, so an unescaped `|` in a future register edit -- which shifts every later cell
    and silently truncates the Mitigation Plan, dropping citations -- fails loudly instead of
    passing over a shortened or lengthened row. Measured live distribution over the real
    register: header cell count 7, and every one of its 53 rows also carries 7 cells
    (`Counter({7: 53})`) -- recorded so this guard's own addition is demonstrably a no-op
    against today's tree. A synthetic register is built in this test's own body, in both
    directions plus the clean-parse control, so the guard is what is under test, never the real
    fixture."""
    # Row IDs must match `_REGISTER_ROW_PATTERN`'s literal `T-7-\d+` prefix -- the same pattern
    # that scopes `_register_rows` to real threat-register rows in `07-SECURITY.md`.
    header_line = "| Threat ID | Category | Component | Disposition | Mitigation Plan |"
    clean_row_line = "| T-7-901 | Tampering | synthetic | mitigate | enforced by `x` |"
    clean_document = f"{header_line}\n{clean_row_line}\n"
    clean_rows = _register_rows(clean_document)
    assert clean_rows == (("T-7-901", "Tampering", "synthetic", "mitigate", "enforced by `x`"),), (
        f"clean-parse control failed: {clean_rows}"
    )

    too_wide_row_line = (
        "| T-7-902 | Tampering | synthetic | mitigate | enforced by `x` | one cell too many |"
    )
    too_wide_document = f"{header_line}\n{too_wide_row_line}\n"
    too_wide_raised = False
    try:
        _register_rows(too_wide_document)
    except AssertionError as exc:
        too_wide_raised = True
        assert "T-7-902" in str(exc), f"too-wide leg failed: row not named in message: {exc}"
    assert too_wide_raised, "too-wide leg failed: an over-width row did not raise"

    too_narrow_row_line = "| T-7-903 | Tampering | synthetic | mitigate |"
    too_narrow_document = f"{header_line}\n{too_narrow_row_line}\n"
    too_narrow_raised = False
    try:
        _register_rows(too_narrow_document)
    except AssertionError as exc:
        too_narrow_raised = True
        assert "T-7-903" in str(exc), f"too-narrow leg failed: row not named in message: {exc}"
    assert too_narrow_raised, "too-narrow leg failed: an under-width row did not raise"


# --- Task 2: the three-way enforcement-kind classifier ------------------------------------

_UNCLASSIFIABLE_KEYWORD_PATTERN: Final[re.Pattern[str]] = re.compile(r"unclassif", re.IGNORECASE)
_THREAT_ID_PATTERN: Final[re.Pattern[str]] = re.compile(r"T-7-\d+")


def _findings_declared_unclassifiable_row_ids(document_text: str) -> frozenset[str]:
    """The `T-7-NN` IDs named inside a `### Finding` subsection whose own text declares the row
    unclassifiable under D13-04's three-way split -- detected by the keyword `unclassif`
    (covering both adjective and noun forms), never by a hand-listed ID. A Finding about a
    different concern (register-identifier reuse, a disposition escalation) contributes no IDs
    even though it names a `T-7-NN` identifier of its own."""
    findings_text = _section_text(document_text, "## Findings")
    ids: set[str] = set()
    for subsection in _finding_subsections(findings_text):
        if _UNCLASSIFIABLE_KEYWORD_PATTERN.search(subsection):
            ids.update(_THREAT_ID_PATTERN.findall(subsection))
    return frozenset(ids)


_PLAN_BLOCK_PATTERN: Final[re.Pattern[str]] = re.compile(r"\*\*(?P<plan>07-\d{2}):\*\*")


def _plan_blocks(mitigation_cell: str) -> tuple[tuple[str, str], ...]:
    """Each `**07-NN:**`-labelled block of an aggregate `Mitigation Plan` cell, as `(plan, text)`
    pairs. The delimiter is the plan label, never `<br><br>` -- the register's own note above the
    threat table states the transcription convention ("every plan's own cell is transcribed
    verbatim below, labelled by plan"), and a single plan's own cell can itself contain a
    `<br><br>`. A cell carrying no plan label at all (a row cited by exactly one plan) is returned
    as one block whose plan is the empty string. Measured, re-derived at task time rather than
    quoted from the plan: 91 blocks total over the live register's 53 rows -- exactly
    `07-SECURITY.md`'s own frontmatter `threats_total`."""
    marks = list(_PLAN_BLOCK_PATTERN.finditer(mitigation_cell))
    if not marks:
        return (("", mitigation_cell),)
    bounds = [m.start() for m in marks] + [len(mitigation_cell)]
    return tuple(
        (marks[i].group("plan"), mitigation_cell[bounds[i] : bounds[i + 1]])
        for i in range(len(marks))
    )


def _block_enforcement_kind(
    block_text: str,
    disposition_cell: str,
    module_stems: frozenset[str],
    collected: frozenset[str],
    declared: frozenset[str],
) -> str:
    """Classifies one `(plan, text)` block into exactly one of `"test"`, `"command"`,
    `"accept"`, `"unclassified"`, in that precedence order: `accept` first, from the row's shared
    Disposition cell; then `test`, if this block's own text cites at least one name that is
    genuinely collected; then `unclassified`, if this block's own text instead cites a name that
    exists only as a declared-unresolvable Finding; then `command`, if this block's own text
    carries a shell-command backtick span with its own assertion; else `unclassified`. This is
    D13-04's fail-closed rule made executable at plan-time-cell granularity rather than at row
    granularity (CR-06).

    WR-04: a citation that resolves only via `declared` -- i.e. exists nowhere in the collected
    tree and is named solely inside a `## Findings` subsection declaring it unresolved -- no
    longer manufactures a `"test"` verdict. `declared` suppresses `test_every_phase_seven_
    security_test_citation_resolves`'s *resolution* failure (the `unresolved == declared`
    equality there is unchanged and correct), not this function's *enforcement* verdict. A row
    whose only citation is a declared-unresolvable name is a known, recorded gap -- it must
    itself be declared in `07-SECURITY.md`'s unclassifiable Findings, which is the governance
    record this split makes possible: crediting it `"test"` would let a register name an
    enforcing check that does not exist, declare the gap in prose, and still be credited as
    enforced -- the exact escape hatch `CLAUDE.md` § "What does not satisfy it" names first.
    Measured pre-fix: a synthetic block citing only a declared-unresolvable name classified
    `"test"`; the same name, genuinely resolving, still classifies `"test"` after this split --
    proving the change keys on non-existence, not on the declaration itself.

    WR-03: the disposition cell is split on `/` and `,`, and each part stripped and lowered;
    `accept` is returned only when the resulting set is exactly `{"accept"}`. A compound cell such
    as `T-7-21`'s `accept / mitigate` cannot be resolved to one kind at the granularity the cell is
    written at, so it returns `unclassified` rather than falling through to whatever the block's
    own text happens to cite -- failing closed is the only honest answer for a cell that names two
    answers at once.

    WR-08: `declared` arrives as a parameter. No module-level read of the real document occurs
    inside this function, so a synthetic caller controls its own declared-unresolvable set instead
    of being silently classified against `07-SECURITY.md`'s real Findings.
    """
    dispositions = {
        part.strip()
        for part in re.split(r"[/,]", disposition_cell.strip().lower())
        if part.strip()
    }
    if dispositions == {"accept"}:
        return "accept"
    if "accept" in dispositions:
        # A compound disposition cannot be classified as one kind at plan-block granularity
        # either -- see the measured T-7-21 case in 13-REVIEW.md's WR-03.
        return "unclassified"

    citations = _cell_citations(block_text, module_stems)
    if any(name in collected for _, name in citations):
        return "test"
    if any(name in declared for _, name in citations):
        # WR-04: a declared-unresolvable citation is a known gap, not an enforcing check --
        # it must not be credited as "test" merely because a Finding paragraph names it.
        return "unclassified"
    if _cell_has_command_citation(block_text):
        return "command"
    return "unclassified"


_ROW_KIND_PRECEDENCE: Final[tuple[str, ...]] = ("accept", "test", "command")


def _row_enforcement_kind(
    row_cells: tuple[str, ...],
    module_stems: frozenset[str],
    collected: frozenset[str],
    header_cells: tuple[str, ...] | None = None,
    declared: frozenset[str] | None = None,
) -> str:
    """Classifies one register row as the rollup of its own per-plan-time mitigation blocks
    (CR-06), never as a single aggregate unit. `_plan_blocks` splits the row's Mitigation Plan
    cell on the register's own `**07-NN:**` label convention, and `_block_enforcement_kind`
    classifies each resulting block individually, with the row's one shared Disposition cell
    passed to every one of them.

    Rollup rule: `unclassified` if *any* block is `unclassified` -- a green verdict driven by one
    enforced block must never hide an unenforced sibling, which is exactly how the pre-fix `any()`
    roll-up let nine empty `07-01`..`07-09` blocks hide beneath one real `07-10` citation.
    Otherwise, where more than one genuine kind is present across the row's blocks, the row takes
    the *weakest* one present: `_ROW_KIND_PRECEDENCE` is scanned from its weak end (`command`)
    toward its strong end (`accept`), returning the first kind actually present -- so a row mixing
    a command-only block with a test-citing block is described by its weaker `command` control,
    never inflated by its stronger `test` sibling. This is why the old `any()` roll-up was wrong in
    the first place: `CLAUDE.md`'s rule is per-cell, and the register's own accounting
    (`threats_total: 91`) is per plan, not per distinct threat identifier.

    `header_cells` and `declared` default to `None` and, when omitted, are each resolved from the
    real document at call time (`_header_cells(_security_document_text())` and
    `_declared_unresolvable(_security_document_text())` respectively) -- so the two real call
    sites (`_enforcement_kind_census`, `_unclassified_row_ids`) are unchanged in behaviour. A
    caller may instead pass an explicit synthetic header and an explicit synthetic declared set
    (WR-08), so a synthetic control is never interpreted against the real register's column order
    or the real document's Findings.
    """
    if header_cells is None:
        header_cells = _header_cells(_security_document_text())
    if declared is None:
        declared = _declared_unresolvable(_security_document_text())

    disposition_cell = row_cells[_column_index(header_cells, "Disposition")]
    mitigation = _mitigation_cell(row_cells, header_cells)
    kinds = [
        _block_enforcement_kind(text, disposition_cell, module_stems, collected, declared)
        for _, text in _plan_blocks(mitigation)
    ]
    if "unclassified" in kinds:
        return "unclassified"
    for kind in reversed(_ROW_KIND_PRECEDENCE):
        if kind in kinds:
            return kind
    return "unclassified"


_THREATS_TOTAL_FRONTMATTER_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"^threats_total:\s*(\d+)\s*$", re.MULTILINE
)


def _declared_threats_total(document_text: str) -> int:
    """`07-SECURITY.md`'s own frontmatter `threats_total` value, parsed from `document_text` and
    returned as an `int`. Asserts the key is present -- a renamed or removed key fails loudly.

    WR-01/WR-02: this is the census's oracle. `_enforcement_kind_census`'s total must be pinned
    to a figure the *register itself records*, not to a literal quoted from this file's own
    commit -- which is precisely the objection `_enforcement_kind_census`'s own docstring raises
    about a future reader (plan `13-03`) quoting figures from here instead of re-deriving them.
    The value is read from the document's frontmatter text, a source `_plan_blocks` never
    touches, so the equality this enables (`sum(census.values()) == _declared_threats_total(...)`)
    is genuinely falsifiable: a `_plan_blocks` that under- or over-splits moves the derived total
    away from this independently-sourced figure, which the pre-WR-01/WR-02 self-referential
    `block_count` comparison could never detect (demonstrated in `13-13-SUMMARY.md`: a
    deliberately mis-split synthetic splitter still satisfied that comparison)."""
    match = _THREATS_TOTAL_FRONTMATTER_PATTERN.search(document_text)
    assert match, "frontmatter key 'threats_total' not found -- vacuous derivation"
    return int(match.group(1))


def _enforcement_kind_census() -> dict[str, int]:
    """Per-*plan-block* counts over the real register (CR-06), not per row -- exposed so plan
    `13-03` can re-derive the measured split rather than quote it from this file's own commit.
    This answers a different question from `07-SECURITY.md`'s own row-level Headline: the
    Headline asks "does this row cite a test anywhere", and this census asks "does this plan's
    own cell name one" -- so its denominator is the register's own 91 plan-time occurrences
    (`threats_total`), not the table's 53 distinct threat rows.

    WR-01: a reader following this docstring's instruction to re-derive the split now
    re-derives figures that *agree* with the register, checkably rather than coincidentally --
    `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` pins
    `sum(census.values()) == _declared_threats_total(_security_document_text())`, parsed from
    this same document's own frontmatter, not hard-coded here. `07-SECURITY.md`'s own
    `## Per-plan enforcement census` section (added by plan `13-12`) is where the two are
    reconciled in writing."""
    header = _header_cells(_security_document_text())
    declared = _declared_unresolvable(_security_document_text())
    rows = _register_rows(_security_document_text())
    stems = _test_module_stems()
    collected = _all_collected_test_function_names()
    disposition_index = _column_index(header, "Disposition")
    census: dict[str, int] = {"test": 0, "command": 0, "accept": 0, "unclassified": 0}
    for row in rows:
        disposition_cell = row[disposition_index]
        mitigation = _mitigation_cell(row, header)
        for _, block_text in _plan_blocks(mitigation):
            kind = _block_enforcement_kind(
                block_text, disposition_cell, stems, collected, declared
            )
            census[kind] += 1
    return census


def _unclassified_row_plan_pairs() -> frozenset[tuple[str, str]]:
    """Every `(T-7-NN, plan)` pair whose own plan-time mitigation block this classifier could not
    place in one of the three machine-recognised kinds (CR-06) -- reported per plan so the gate's
    own failure message can name the offending cell, not only the threat ID it belongs to."""
    header = _header_cells(_security_document_text())
    declared = _declared_unresolvable(_security_document_text())
    rows = _register_rows(_security_document_text())
    stems = _test_module_stems()
    collected = _all_collected_test_function_names()
    threat_id_index = _column_index(header, "Threat ID")
    disposition_index = _column_index(header, "Disposition")
    pairs: set[tuple[str, str]] = set()
    for row in rows:
        disposition_cell = row[disposition_index]
        mitigation = _mitigation_cell(row, header)
        for plan, block_text in _plan_blocks(mitigation):
            kind = _block_enforcement_kind(
                block_text, disposition_cell, stems, collected, declared
            )
            if kind == "unclassified":
                pairs.add((row[threat_id_index], plan))
    return frozenset(pairs)


def _unclassified_row_ids() -> frozenset[str]:
    """The `T-7-NN` IDs of every register row carrying **at least one** unclassified plan-time
    block (CR-06) -- a row is unclassified if any of its own plan cells is, so an unenforced
    block can no longer hide behind a sibling block that cites a real test."""
    return frozenset(row_id for row_id, _plan in _unclassified_row_plan_pairs())


# WR-01: measured fresh in plan 13-13 (2026-09-08), never copied from a prior plan's SUMMARY --
# run `_enforcement_kind_census()` and read the result. Agrees exactly with plan 13-12's own
# recorded census (13-12-SUMMARY.md's Task 2 capture: `{'test': 69, 'command': 12, 'accept': 6,
# 'unclassified': 4}`), sourced independently in this session. This is an exact pin, and the
# cost is stated honestly: any legitimate register edit or cited-test rename turns
# `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` red until this
# constant is re-derived and 13-CITATION-VERIFICATION-RECORD.md / 07-SECURITY.md's own
# per-plan-census section are reconciled against the new figure. That is the intended property,
# not a defect -- the census must not be able to drift silently, which is what
# `_enforcement_kind_census`'s own docstring promises plan `13-03`. Same trade-off, deliberately,
# as `12-LINT-MEASUREMENT.md`'s `GI-05` row.
_EXPECTED_PER_PLAN_CENSUS: Final[dict[str, int]] = {
    "test": 69,
    "command": 12,
    "accept": 6,
    "unclassified": 4,
}


def test_every_phase_seven_register_row_is_one_of_the_three_enforcement_kinds() -> None:
    """D13-04's fail-closed rule, made executable at plan-block granularity (CR-06). A row is
    unclassified if **any** of its own plan-time mitigation cells is -- an unenforced plan block
    can no longer hide behind a sibling block that cites a real test. The set of unclassified row
    IDs must equal `07-SECURITY.md`'s own declared unclassifiable set by `==`, checked in both
    directions -- an undeclared unclassifiable row is red, and a declared-but-now-classifiable row
    is also red. A non-vacuity guard additionally asserts the derived block count strictly exceeds
    the row count: without it, a future change silently collapsing `_plan_blocks` back to one
    block per row would restore CR-06's fail-open with every test in this file still green."""
    text = _security_document_text()
    unclassified = _unclassified_row_ids()
    declared = _findings_declared_unclassifiable_row_ids(text)
    assert unclassified == declared, (
        f"unclassified row-ID set does not equal the register's declared Findings -- "
        f"unclassified but undeclared: {sorted(unclassified - declared)}, "
        f"declared but now classifiable: {sorted(declared - unclassified)}"
    )

    census = _enforcement_kind_census()
    block_count = sum(census.values())
    row_count = len(_register_rows(text))
    assert block_count > row_count, (
        f"block count {block_count} does not exceed row count {row_count} -- a classifier that "
        f"collapsed back to one block per row would restore CR-06's fail-open beneath a green "
        f"gate, and this is the guard that would catch it"
    )


def test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them() -> None:
    """D10-04/D11-02's mandatory non-vacuity control for the three-way classifier, now driven at
    plan-block granularity (CR-06). Every synthetic row is classified against a synthetic header
    and an explicit (empty) declared set built in this test body, never the real document's (WR-08)
    -- so a reordered real header or a new real Finding cannot silently change what a synthetic
    control means. Twelve legs: one synthetic row of each recognised kind classifies as that kind;
    a synthetic row shaped like `T-7-52` (a checkpoint task type plus an `autonomous: false`
    frontmatter mention -- neither a test, a command, nor an `accept`) classifies `unclassified`;
    the `accept` precedence holds even when an `accept` row's own rationale contains a genuinely
    resolvable `test_` name; a seventh leg (CR-05) proves a command named as the *threat* rather
    than as the control classifies `unclassified`; an eighth leg proves an assertion word lying
    beyond the command's own sentence boundary does not satisfy the detector; a ninth leg (CR-06)
    proves nine unenforced plan blocks hiding beneath one genuinely enforced tenth block classify
    `unclassified`, and that `_plan_blocks` itself reports all ten blocks; a tenth leg proves the
    rollup does not over-fire (three blocks each citing a resolvable test still classify `test`);
    an eleventh and twelfth leg (WR-03) prove a compound `accept / mitigate` disposition fails
    closed to `unclassified` while the plain lowercase and capitalised `accept` forms still
    classify `accept`; and the real register's own census is non-vacuous."""
    stems = _test_module_stems()
    collected = _all_collected_test_function_names()
    real_name = min(collected)
    other_real_name = sorted(collected)[1]

    synthetic_header: tuple[str, ...] = (
        "Threat ID",
        "Category",
        "Component",
        "Plans",
        "Disposition",
        "Mitigation Plan",
        "Status",
    )
    synthetic_declared: frozenset[str] = frozenset()

    def _synthetic_row(threat_id: str, disposition: str, mitigation: str) -> tuple[str, ...]:
        return (
            threat_id,
            "Tampering",
            "a synthetic component",
            "07-01",
            disposition,
            mitigation,
            "closed",
        )

    def _classify(row: tuple[str, ...]) -> str:
        return _row_enforcement_kind(
            row, stems, collected, synthetic_header, synthetic_declared
        )

    test_row = _synthetic_row("T-99-01", "mitigate", f"enforced by `{real_name}`")
    assert _classify(test_row) == "test"

    command_row = _synthetic_row(
        "T-99-02", "mitigate", "`git diff --quiet -- some/synthetic/file` exits 0"
    )
    assert _classify(command_row) == "command"

    accept_row = _synthetic_row(
        "T-99-03", "accept", "the risk is taken deliberately; no control is written"
    )
    assert _classify(accept_row) == "accept"

    checkpoint_row = _synthetic_row(
        "T-99-04",
        "mitigate",
        'Task 3 is `checkpoint:human-verify gate="blocking"`; the plan carries '
        "`autonomous: false`.",
    )
    assert _classify(checkpoint_row) == "unclassified"

    accept_with_test_name_row = _synthetic_row(
        "T-99-05",
        "accept",
        f"the risk is taken; unrelated to this rationale, `{real_name}` genuinely exists",
    )
    assert _classify(accept_with_test_name_row) == "accept"

    # Leg 7 (CR-05): a command named as the threat rather than as the control -- CR-05's own
    # synthetic cell, reproduced verbatim -- classifies unclassified, not command.
    cr05_risk_mention_row = _synthetic_row(
        "T-99-06",
        "mitigate",
        "The risk is that a stray `git clean -fd` would destroy the worktree; nothing "
        "prevents it.",
    )
    assert _classify(cr05_risk_mention_row) == "unclassified", (
        "CR-05 leg failed: a command named as the threat rather than as the control still "
        "classified command"
    )

    # Leg 8: an assertion word lying beyond the command's own sentence boundary (here, a
    # period-plus-whitespace after "destructive.") does not satisfy the detector -- proves the
    # window is bounded at the sentence, not merely split on ";".
    assertion_beyond_sentence_row = _synthetic_row(
        "T-99-07",
        "mitigate",
        "`git clean -fd` would be destructive. The command is asserted to exit 0 elsewhere.",
    )
    assert _classify(assertion_beyond_sentence_row) == "unclassified", (
        "sentence-boundary leg failed: an assertion word beyond the command's own sentence "
        "satisfied the detector"
    )

    # Leg 9 (CR-06): nine unenforced 07-01 blocks plus one genuinely-enforced 07-10 block
    # classify unclassified, not test -- and _plan_blocks itself must report all ten blocks, so
    # the fail-open this leg exists to close cannot resurface as a rollup-counting bug instead.
    cr06_mitigation = "**07-01:** no control is named at all <br><br> " * 9 + (
        f"**07-10:** `{real_name}`"
    )
    cr06_row = _synthetic_row("T-99-08", "mitigate", cr06_mitigation)
    assert _classify(cr06_row) == "unclassified", (
        "CR-06 leg failed: nine unenforced plan blocks hid beneath one enforced sibling"
    )
    assert len(_plan_blocks(cr06_mitigation)) == 10, (
        f"CR-06 leg failed: expected ten plan blocks, got {len(_plan_blocks(cr06_mitigation))}"
    )

    # Leg 10 (the non-over-correction direction): three blocks, each citing a resolvable test,
    # classify test -- proves the rollup keys on an unenforced block and not merely on more than
    # one block being present.
    three_test_mitigation = (
        f"**07-01:** `{real_name}` <br><br> "
        f"**07-02:** `{other_real_name}` <br><br> "
        f"**07-03:** `{real_name}`"
    )
    three_test_row = _synthetic_row("T-99-09", "mitigate", three_test_mitigation)
    assert _classify(three_test_row) == "test", (
        "over-correction leg failed: three genuinely test-enforced blocks did not classify test"
    )

    # Legs 11-12 (WR-03): a compound disposition fails closed; the plain lowercase and
    # capitalised forms still classify accept.
    compound_row = _synthetic_row(
        "T-99-10", "accept / mitigate", "the risk is taken; no control is written"
    )
    assert _classify(compound_row) == "unclassified", (
        "WR-03 leg failed: a compound accept / mitigate disposition did not fail closed"
    )

    lowercase_accept_row = _synthetic_row(
        "T-99-11", "accept", "the risk is taken deliberately; no control is written"
    )
    assert _classify(lowercase_accept_row) == "accept"

    capitalised_accept_row = _synthetic_row(
        "T-99-12", "Accept", "the risk is taken deliberately; no control is written"
    )
    assert _classify(capitalised_accept_row) == "accept"

    # WR-02: the real register's own census, pinned by assertions that can actually fail --
    # replacing the tautological `sum(census.values()) == block_count` comparison, which held
    # even when `_plan_blocks` was deliberately mis-split to return one block per row instead of
    # the register's real 91 (demonstrated in 13-13-SUMMARY.md's Step A capture), because both
    # sides of that comparison were derived by re-invoking the same (possibly buggy) splitter --
    # never an independent oracle.
    census = _enforcement_kind_census()

    # Leg (i): every kind the classifier recognises is actually exercised by the real register --
    # an empty kind means the classifier is not exercising all three machine-recognised kinds
    # against real input.
    assert census["test"] > 0 and census["command"] > 0 and census["accept"] > 0, (
        f"census {census} has an empty kind -- the classifier is not exercising all three kinds "
        f"against the real register"
    )

    # Leg (ii) (WR-01's reconciliation): the census's own total is pinned to
    # `07-SECURITY.md`'s own frontmatter `threats_total` -- a source independent of
    # `_plan_blocks` and every other function under test here. This is falsifiable: a
    # `_plan_blocks` that under- or over-splits moves `sum(census.values())` away from this
    # independently-sourced figure. The failure message names both hypotheses a reader should
    # check.
    declared_total = _declared_threats_total(_security_document_text())
    assert sum(census.values()) == declared_total, (
        f"census {census} sums to {sum(census.values())}, not 07-SECURITY.md's own frontmatter "
        f"threats_total ({declared_total}) -- either the register's own threats_total or its "
        f"register rows changed, or _plan_blocks is now splitting mitigation cells differently; "
        f"reconcile against 13-CITATION-VERIFICATION-RECORD.md and 07-SECURITY.md's own "
        f"'## Per-plan enforcement census' section (added by plan 13-12)"
    )

    # Leg (iii) (WR-01's exact pin): the measured per-kind split itself, so a silent drift in any
    # one kind -- not just the total -- turns this test red. Derived fresh in this session (see
    # 13-13-SUMMARY.md), not copied from any prior plan's SUMMARY; the value agrees with plan
    # 13-12's own recorded census. This is an exact pin, deliberately: any legitimate register
    # edit or cited-test rename turns it red until the figure is re-derived and the record
    # updated -- the same trade-off 12-LINT-MEASUREMENT.md's GI-05 row records, and precisely
    # what stops the census from drifting silently, which is what its own docstring promises
    # plan 13-03.
    assert census == _EXPECTED_PER_PLAN_CENSUS, (
        f"census {census} no longer matches the measured per-plan split "
        f"{_EXPECTED_PER_PLAN_CENSUS} -- either 07-SECURITY.md's register changed, or a test "
        f"this register cites was renamed, moved or deleted; reconcile against "
        f"13-CITATION-VERIFICATION-RECORD.md and 07-SECURITY.md's own "
        f"'## Per-plan enforcement census' section (added by plan 13-12), then re-derive this "
        f"constant and update both records"
    )
