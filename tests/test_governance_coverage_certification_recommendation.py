"""D13-15's copy-and-scope sibling of `tests/test_portfolio_certification_record.py`, itself copied
from `tests/test_d8_closure_checkpoint_d4_15.py`, scoped to Phase 13's own re-put CERT-03
recommendation and its own checkpoint SUMMARY.

**This is a governance-record gate.** It imports no `hayes_verify` module and reads only
`.planning/` documents as plain text -- exactly as both prior copies do. It proves four separate
properties about Phase 13's `13-CERTIFICATION-RECOMMENDATION.md` and its own checkpoint record:

1. The document's first heading line carries the non-binding marker (GOV-04's own restatement of
   T-9-e's marker half), so a future edit that quietly promotes it turns this red.
2. Every row of the document's section 1 names the bound command it was measured with -- the
   Phase-13 sibling of T-9-t's attribution gate.
3. `13-09-SUMMARY.md` -- the record of whatever the developer actually said, or did not say, at
   plan `13-09` Task 1's blocking checkpoint -- is classified continuously into exactly one of four
   machine-distinguishable states (the Phase-13 sibling of D9-13).
4. No `*-SUMMARY.md` under this phase's own planning directory asserts an approval in agent prose
   without the verbatim-response marker on its own line (the Phase-13 sibling of the Phase 1
   anti-fabrication sweep).

**Two copies is what this project's precedent has already chosen, twice** (D13-15). Every constant
below is declared fresh and locally in this module's own namespace. Nothing in
`tests/test_portfolio_certification_record.py` or `tests/test_d8_closure_checkpoint_d4_15.py` is
read from, imported, or modified by this file.

**The house recipe for copy three.** `tests/test_d8_closure_checkpoint_d4_15.py`'s original
`_checkpoint_plans` matched on the bare substring `checkpoint:human-verify`. Phase 9's copy
tightened this to a task's own opening-tag form, because Phase 9's own planning prose discussed the
marker narratively more than once and the bare form over-detected those prose mentions as
checkpoint plans. Phase 13's planning prose discusses the marker the same way -- this very module's
own docstring, `13-CONTEXT.md`, `13-PATTERNS.md`, `CLAUDE.md`, and, measured directly against the
real tree, `13-01-PLAN.md` itself -- so this copy carries the same tightened form, unwidened, its
value copied verbatim from the analog rather than retyped from any plan's prose.

**Why this file ships no closed-judgement re-presentation sweep.** Phase 9's copy carries one,
scoped to `D4-15`/`D5-13`/`D7-02` -- third-party judgements Phase 9's own document could
accidentally re-present. Phase 13 has no equivalent: this phase's own recommendation cites those
same three identifiers only inside its own bounded `## 3. Prior judgements, closed` section, and
this phase's one live judgement, CERT-03, is not a *prior* closed judgement this phase could
re-present -- it is the very question plan `13-09` puts. Building a sweep with nothing of substance
to sweep for would be a fourth copy of a mechanism this phase does not need; the decision and its
reasoning are recorded in `13-08-SUMMARY.md` rather than mechanically copied here.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
PHASE_THIRTEEN_DIR = REPO_ROOT / ".planning" / "phases" / "13-governance-coverage"
RECOMMENDATION_PATH = PHASE_THIRTEEN_DIR / "13-CERTIFICATION-RECOMMENDATION.md"

RECOMMENDATION_ONLY_MARKER = "RECOMMENDATION ONLY"
SECTION_ONE_HEADING = "## 1. What is actually true today, re-measured rather than restated"

# Command tokens compared against the first whitespace-delimited token of a cell (IN-06): the
# previous prefix form carried a trailing space on "git " to stop "github-something" matching, but
# no matching delimiter on the interpreter entry, so a cell reading
# "./.venv/Scripts/python.exeX -m pytest -q" -- a single, mangled token -- would have been
# accepted as a prefix match even though it is not the pinned interpreter.
_ALLOWED_BOUND_COMMAND_TOKENS: tuple[str, str] = ("./.venv/Scripts/python.exe", "git")

# ---------------------------------------------------------------------------------------------
# Leg 1 (marker gate) and Leg 2 (T-13-t's own sibling: section-1 bound-command attribution).
# ---------------------------------------------------------------------------------------------


def test_the_phase_thirteen_recommendation_carries_the_recommendation_only_marker() -> None:
    """The document's own header asserts its non-binding status, on the first heading line only --
    do not relax this to "anywhere in the document"; if drafting makes it awkward, the document's
    first line is what changes, not this assertion."""
    real_text = RECOMMENDATION_PATH.read_text(encoding="utf-8")
    first_line = real_text.splitlines()[0]
    assert RECOMMENDATION_ONLY_MARKER in first_line, (
        f"the recommendation's first heading line does not carry {RECOMMENDATION_ONLY_MARKER!r}: "
        f"{first_line!r}"
    )


def _split_table_row(line: str) -> list[str]:
    """Split a markdown table row on unescaped `|`, treating `\\|` as a literal pipe rather than a
    cell delimiter, and drop the empty leading/trailing cell a row of the form `| a | b | c |`
    otherwise produces."""
    stripped = line.strip()
    protected = stripped.replace("\\|", "\x00")
    cells = [part.replace("\x00", "\\|") for part in protected.split("|")]
    if cells and cells[0].strip() == "":
        cells = cells[1:]
    if cells and cells[-1].strip() == "":
        cells = cells[:-1]
    return cells


def _is_table_separator_row(cells: list[str]) -> bool:
    """`True` for a markdown table's own `|---|---|---|`-shaped separator row. Requires at least
    one non-blank cell (CR-03): `all(...)` over an empty generator is vacuously `True`, so a row of
    entirely blank cells (`|  |  |  |`) used to be classified a separator and silently dropped by
    `_section_one_rows`, exactly like the column-dropping row CR-03 also fixes."""
    return (
        bool(cells)
        and any(cell.strip() for cell in cells)
        and all(set(cell.strip()) <= {"-", ":"} for cell in cells if cell.strip())
    )


def _section_one_rows(text: str) -> tuple[tuple[str, str, str], ...]:
    """Slice section 1 of `text` by its level-two heading, bounded at the next level-two heading,
    and return its table's data rows as three-cell tuples. Raises if the section 1 heading is
    absent, if the slice holds no table, if any row is malformed, or if fewer than six data rows
    parse -- an emptied, renamed, or reshaped section 1 must fail loudly rather than let the gate
    pass over nothing.

    A malformed row -- fewer than three cells, or every cell blank -- is collected and reported
    rather than silently discarded (CR-03). The rows this gate exists to catch are precisely the
    ones that state a figure with no command a reader can re-run, and a row too narrow to carry one
    (`| Fact | Measured |`, two cells) is the shape most likely to violate that property; discarding
    it let the gate report no unattributed rows even though one was present. The separator test
    runs before the malformed-row test, and `_is_table_separator_row` itself now requires at least
    one non-blank cell, so an all-blank row is reported as malformed rather than absorbed as a
    separator.
    """
    if SECTION_ONE_HEADING not in text:
        raise AssertionError(f"section 1 heading {SECTION_ONE_HEADING!r} not found")
    start = text.index(SECTION_ONE_HEADING) + len(SECTION_ONE_HEADING)
    section_lines: list[str] = []
    for line in text[start:].splitlines():
        if line.startswith("## "):
            break
        section_lines.append(line)

    data_rows: list[tuple[str, str, str]] = []
    malformed: list[str] = []
    for line in section_lines:
        if not line.strip().startswith("|"):
            continue
        cells = _split_table_row(line)
        if _is_table_separator_row(cells):
            continue
        if len(cells) < 3 or not any(cell.strip() for cell in cells):
            malformed.append(line.strip())
            continue
        if cells[0].strip().lower() == "fact" and cells[1].strip().lower() == "bound command":
            continue
        data_rows.append((cells[0].strip(), cells[1].strip(), cells[2].strip()))

    if malformed:
        raise AssertionError(f"section 1 holds malformed table row(s): {malformed}")
    if not data_rows:
        raise AssertionError("section 1 holds no table")
    if len(data_rows) < 6:
        raise AssertionError(
            f"section 1 holds only {len(data_rows)} data row(s), expected at least six"
        )
    return tuple(data_rows)


def _row_names_a_bound_command(cells: tuple[str, str, str]) -> bool:
    """`True` only when the middle cell (`Bound command`), stripped of whitespace and backticks,
    has `./.venv/Scripts/python.exe` or `git` as its first whitespace-delimited token (IN-06). An
    empty cell, a prose cell, a cell naming the bare interpreter, and a cell whose first token
    merely starts with the pinned interpreter's path (e.g. a mangled
    `./.venv/Scripts/python.exeX`) are all `False` -- the last is the T-1-28 direction's own
    asymmetry made exact: comparing the *whole first token*, not a prefix of the cell, is what
    keeps a mangled interpreter path from matching.
    """
    bound_command = cells[1].strip().strip("`").strip()
    if not bound_command:
        return False
    first_token = bound_command.split(maxsplit=1)[0]
    return first_token in _ALLOWED_BOUND_COMMAND_TOKENS


def test_every_phase_thirteen_section_one_row_names_the_bound_command_it_was_measured_with() -> (
    None
):
    """The Phase-13 sibling of T-9-t's enforcing check. Parses the real document's section 1 rows
    and asserts `_row_names_a_bound_command` holds for every one, naming the offending Fact cell in
    the assertion message. A section 1 row that states a figure with no command a reader can re-run
    turns this red.
    """
    real_text = RECOMMENDATION_PATH.read_text(encoding="utf-8")
    rows = _section_one_rows(real_text)
    assert len(rows) >= 6, f"expected at least six section 1 data rows, found {len(rows)}"

    unattributed = [row[0] for row in rows if not _row_names_a_bound_command(row)]
    assert unattributed == [], f"section 1 row(s) with no re-runnable bound command: {unattributed}"


def test_the_phase_thirteen_bound_command_detector_rejects_an_unattributed_row() -> None:
    """Its non-vacuity control, in both directions, over rows and documents built in the test body.
    Accepted: `./.venv/Scripts/python.exe -m pytest -q` and `git diff --quiet -- pyproject.toml`.
    Rejected: an empty cell, the prose cell `measured earlier in the phase`, and a cell naming the
    bare interpreter with no path. Also asserts `_section_one_rows` raises for a synthetic document
    with no section 1 heading, for one whose section 1 holds no table, for one whose section 1
    holds only two data rows, for one whose section 1 carries a row that drops its Bound command
    column (CR-03), and for one whose section 1 carries a row of entirely blank cells (CR-03) --
    the five ways the gate could otherwise pass vacuously. A final leg confirms the CR-03 raise
    does not over-fire: a clean six-row document with a normal separator row still parses.
    """
    accepted_python = ("Fact A", "`./.venv/Scripts/python.exe -m pytest -q`", "Measured A")
    accepted_git = ("Fact B", "`git diff --quiet -- pyproject.toml`", "Measured B")
    assert _row_names_a_bound_command(accepted_python)
    assert _row_names_a_bound_command(accepted_git)

    rejected_empty = ("Fact C", "", "Measured C")
    rejected_prose = ("Fact D", "measured earlier in the phase", "Measured D")
    rejected_bare_interpreter = ("Fact E", "`python -m pytest -q`", "Measured E")
    assert not _row_names_a_bound_command(rejected_empty)
    assert not _row_names_a_bound_command(rejected_prose)
    assert not _row_names_a_bound_command(rejected_bare_interpreter)

    # IN-06: a cell whose first token merely starts with the pinned interpreter's path -- a
    # mangled "./.venv/Scripts/python.exeX" -- is rejected too. Comparing on the first
    # whitespace-delimited token, not on a bare `str.startswith` prefix, is what this control pins.
    rejected_mangled_interpreter = (
        "Fact F",
        "`./.venv/Scripts/python.exeX -m pytest -q`",
        "Measured F",
    )
    assert not _row_names_a_bound_command(rejected_mangled_interpreter)

    no_heading_doc = "# Doc\n\nNo section 1 heading anywhere in this synthetic document.\n"
    with pytest.raises(AssertionError):
        _section_one_rows(no_heading_doc)

    no_table_doc = f"# Doc\n\n{SECTION_ONE_HEADING}\n\nProse only, no table at all.\n\n## 2. Next\n"
    with pytest.raises(AssertionError):
        _section_one_rows(no_table_doc)

    two_row_doc = (
        f"# Doc\n\n{SECTION_ONE_HEADING}\n\n"
        "| Fact | Bound command | Measured |\n"
        "|---|---|---|\n"
        "| A | `git status` | x |\n"
        "| B | `git status` | y |\n"
        "\n## 2. Next\n"
    )
    with pytest.raises(AssertionError):
        _section_one_rows(two_row_doc)

    def _six_good_rows() -> str:
        return "".join(f"| F{n} | `git status` | m{n} |\n" for n in range(6))

    # CR-03, direction 1: a row that drops its Bound command column (two cells, Fact cell reads
    # F-UNATTRIBUTED) is reported, not silently discarded. Measured pre-fix: this row vanished and
    # _section_one_rows returned six clean rows with no unattributed row found.
    column_dropping_doc = (
        f"# Doc\n\n{SECTION_ONE_HEADING}\n\n"
        "| Fact | Bound command | Measured |\n"
        "|---|---|---|\n"
        f"{_six_good_rows()}"
        "| F-UNATTRIBUTED | measured earlier |\n"
        "\n## 2. Next\n"
    )
    with pytest.raises(AssertionError):
        _section_one_rows(column_dropping_doc)

    # CR-03, direction 2: a row of entirely blank cells is reported too, not absorbed by
    # `_is_table_separator_row`'s vacuous `all()` over an empty generator.
    blank_row_doc = (
        f"# Doc\n\n{SECTION_ONE_HEADING}\n\n"
        "| Fact | Bound command | Measured |\n"
        "|---|---|---|\n"
        f"{_six_good_rows()}"
        "|  |  |  |\n"
        "\n## 2. Next\n"
    )
    with pytest.raises(AssertionError):
        _section_one_rows(blank_row_doc)

    # CR-03, direction 3 (non-over-fire): a clean six-row document with a normal separator row
    # still parses to exactly six rows -- the new raise is not keying on the separator row itself.
    clean_doc = (
        f"# Doc\n\n{SECTION_ONE_HEADING}\n\n"
        "| Fact | Bound command | Measured |\n"
        "|---|---|---|\n"
        f"{_six_good_rows()}"
        "\n## 2. Next\n"
    )
    clean_rows = _section_one_rows(clean_doc)
    assert len(clean_rows) == 6, (
        f"expected exactly six rows from a clean document, got {len(clean_rows)}"
    )


# ---------------------------------------------------------------------------------------------
# Leg 3: the four-state `_summary_state` classifier over Phase 13's own checkpoint SUMMARY, copied
# in structure from `tests/test_portfolio_certification_record.py`, scoped to a fresh,
# Phase-13-authored `RULING_HEADING` and this phase's own `PHASE_THIRTEEN_DIR`.
# ---------------------------------------------------------------------------------------------

# The marker as it appears in a task's own opening tag, e.g.
# `<task type="checkpoint:human-verify" gate="blocking">` -- copied verbatim in value from the
# analog rather than retyped from this file's own prose above, which discusses the marker
# narratively. See this module's own docstring for why the tightened form is required here too.
CHECKPOINT_TASK_OPENING_TAG_MARKER = 'type="checkpoint:human-verify"'

RULING_HEADING = (
    "## Checkpoint — Phase 13 CERT-03 re-put (blocking human ruling on the prepared, "
    "non-binding recommendation)"
)
VERBATIM_MARKER = "DEVELOPER RESPONSE (VERBATIM):"
NOT_PERFORMED_MARKER = "RULING NOT PERFORMED"
PARTIAL_MARKER = "PARTIAL RULING"

# The three field markers a ruling section can carry. Used by `_has_nonempty_line_after` to bound
# a marker's own response paragraph at the *next* field marker's line, not only at a Markdown
# heading -- see that function's docstring for the CR-01 measurement this fixes.
_RULING_SECTION_FIELD_MARKERS: tuple[str, ...] = (
    VERBATIM_MARKER,
    PARTIAL_MARKER,
    NOT_PERFORMED_MARKER,
)

# The repository-wide convention, copied verbatim from the analog -- not a phase-specific choice.
# The bare `rul` stem is deliberately excluded: it matches genuine decline phrasing ("rather than
# rule on the substance") this repository's real declines use.
_APPROVAL_ASSERTION_WORDS: tuple[str, ...] = (
    "approv",
    "ruled",
    "ruling given",
    "ruling was given",
    "developer confirmed",
    "sign-off",
    "signed off",
    "sign off",
    "concur",
    "accepted",
    "no objection",
)


def _checkpoint_plans() -> list[Path]:
    """Every `*-PLAN.md` under `PHASE_THIRTEEN_DIR` whose text contains a task's opening tag
    carrying `CHECKPOINT_TASK_OPENING_TAG_MARKER`, sorted. Derived from the directory, never
    hard-coded to a single plan number, exactly as both prior copies' `_checkpoint_plans` are.
    """
    return sorted(
        path
        for path in PHASE_THIRTEEN_DIR.glob("*-PLAN.md")
        if CHECKPOINT_TASK_OPENING_TAG_MARKER in path.read_text(encoding="utf-8")
    )


def _ruling_section(text: str) -> str | None:
    """`RULING_HEADING`'s own section of `text`, bounded at the next level-two heading, or `None`
    if the heading is absent -- copied verbatim in structure from the analog. Phase 13 has only one
    checkpoint judgement, so no sibling section collision is live today, but the bounding is still
    required protection against any later `## ` section added to the same SUMMARY.
    """
    if RULING_HEADING not in text:
        return None
    start = text.index(RULING_HEADING) + len(RULING_HEADING)
    lines: list[str] = []
    for line in text[start:].splitlines():
        if line.startswith("## "):
            break
        lines.append(line)
    return RULING_HEADING + "\n" + "\n".join(lines)


def _marker_line_present(section: str, marker: str) -> bool:
    """Whether `marker` opens a line of its own in `section`, rather than merely occurring as a
    substring somewhere in it. Deliberately applied to `VERBATIM_MARKER` only, never to
    `NOT_PERFORMED_MARKER` -- the asymmetry copied from the analog: anchoring is safe in the
    direction that makes a *ruling* harder to assert, unsafe in the direction that makes a *decline*
    harder to assert.
    """
    return any(line.strip().startswith(marker) for line in section.splitlines())


def _has_nonempty_line_after(section: str, marker: str) -> bool:
    """Whether at least one non-blank line follows `marker`'s own *line-anchored* occurrence in
    `section` -- the same occurrence `_marker_line_present` keys on -- scoped to the marker's own
    paragraph. The scan stops at the next Markdown heading, or at the next line opening a
    *different* member of `_RULING_SECTION_FIELD_MARKERS` -- whichever comes first.

    Scoping to the line-anchored occurrence, rather than the first substring occurrence anywhere,
    is CR-02's fix: a section that discusses `marker` narratively in prose before recording it
    empty on its own line used to have this function scan from the *prose* occurrence, so the tail
    of the prose sentence satisfied "the developer wrote something after it" even though the
    marker's own line-anchored occurrence had nothing following it. Measured before this fix:
    `_marker_line_present` returned `True` (the second, line-anchored occurrence) while this
    function returned `True` from the tail of a sentence after the FIRST, inline occurrence, so
    `_summary_state` classified `RULED` on a ruling section with no recorded response.

    Stopping at a different field marker's own line is CR-01's fix, applied here rather than only
    in `_summary_state`'s PARTIAL branch, because the PARTIAL branch's non-emptiness check calls
    this same function. Without this stop, a PARTIAL-shaped section whose verbatim response is
    empty -- `VERBATIM_MARKER` immediately followed by a blank line and then `PARTIAL_MARKER`'s own
    line, with no response text of its own -- has this function walk past the blank line, find
    `PARTIAL_MARKER`'s line non-blank, and report a response that was never written for
    `VERBATIM_MARKER`. Measured: driving the CR-01/CR-02 fixes *without* this marker-boundary
    still classified CR-01's `partial_empty` document `PARTIAL`, not `DEFECT` -- `13-REVIEW.md`'s
    suggested fix for CR-01 is silent on this interaction, and the fix in this file adds it so the
    plan's own acceptance criterion (both Step A documents classify `DEFECT`) is met. If no
    line-anchored occurrence of `marker` exists at all, this returns `False`.
    """
    lines = section.splitlines()
    for index, line in enumerate(lines):
        if not line.strip().startswith(marker):
            continue
        trailing = line.strip()[len(marker) :].strip()
        if trailing:
            return True
        for following in lines[index + 1 :]:
            stripped_following = following.lstrip()
            if stripped_following.startswith("#"):
                break
            if any(
                stripped_following.startswith(other_marker)
                for other_marker in _RULING_SECTION_FIELD_MARKERS
                if other_marker != marker
            ):
                break
            if following.strip():
                return True
        return False
    return False


def _summary_state(text: str) -> str:
    """Classify a SUMMARY's ruling section into one of four machine-distinguishable states.

    - `"RULED"`: the section contains `VERBATIM_MARKER` followed by at least one non-empty line,
      and does not contain `NOT_PERFORMED_MARKER`.
    - `"NOT PERFORMED"`: the section contains `NOT_PERFORMED_MARKER` followed by at least one
      non-empty line (the reason), and does not contain `VERBATIM_MARKER`.
    - `"PARTIAL"`: the section contains both markers **and** `PARTIAL_MARKER`, **and** both
      `VERBATIM_MARKER` and `NOT_PERFORMED_MARKER` are each followed by at least one non-empty
      line -- a partial ruling with no recorded response for either half closes nothing and must
      not classify as one (CLAUDE.md § Human checkpoints: "A partial ruling closes only the part
      ruled on").
    - `"DEFECT"`: the heading is absent; the heading is present but neither marker follows it;
      both markers are present without `PARTIAL_MARKER`; the PARTIAL shape is present but either
      marker has no non-empty line following it; or a marker is present with no non-empty line
      following it.
    """
    section = _ruling_section(text)
    if section is None:
        return "DEFECT"

    has_verbatim = _marker_line_present(section, VERBATIM_MARKER)
    has_not_performed = NOT_PERFORMED_MARKER in section

    if has_verbatim and has_not_performed:
        # CR-01: this branch used to return "PARTIAL" as soon as PARTIAL_MARKER was present,
        # without checking that either marker was followed by a recorded response. Measured
        # before this fix: a section carrying VERBATIM_MARKER with nothing after it, plus
        # PARTIAL_MARKER and NOT_PERFORMED_MARKER, classified 'PARTIAL' -- a passing state for a
        # governance record asserting a developer partially ruled with zero recorded words.
        if PARTIAL_MARKER not in section:
            return "DEFECT"
        if not _has_nonempty_line_after(section, VERBATIM_MARKER):
            return "DEFECT"
        if not _has_nonempty_line_after(section, NOT_PERFORMED_MARKER):
            return "DEFECT"
        return "PARTIAL"
    if has_verbatim:
        return "RULED" if _has_nonempty_line_after(section, VERBATIM_MARKER) else "DEFECT"
    if has_not_performed:
        return (
            "NOT PERFORMED" if _has_nonempty_line_after(section, NOT_PERFORMED_MARKER) else "DEFECT"
        )
    return "DEFECT"


def _checkpoint_headed_sections(text: str) -> list[str]:
    """Every `## `-level section of `text` whose heading contains `checkpoint`, case-insensitively,
    each bounded at the next `## ` heading (or the end of the document) and including its own
    heading line. A document with no checkpoint-headed section returns an empty list.

    Two such sections exist across the real Phase 13 SUMMARY surface today, in `13-08-SUMMARY.md`
    (`` ## `_checkpoint_plans()` output `` -- an incidental substring match, not a ruling section)
    and `13-09-SUMMARY.md` (the genuine `RULING_HEADING`); neither carries an offending combination
    (measured in `_claims_ruling_without_verbatim_marker`'s own docstring, below).
    """
    lines = text.splitlines()
    sections: list[str] = []
    current: list[str] | None = None
    for line in lines:
        if line.startswith("## "):
            if current is not None:
                sections.append("\n".join(current))
            current = [line] if "checkpoint" in line.lower() else None
            continue
        if current is not None:
            current.append(line)
    if current is not None:
        sections.append("\n".join(current))
    return sections


def _claims_ruling_without_verbatim_marker(text: str) -> bool:
    """Whether any `## `-level, checkpoint-headed section of `text` asserts approval in prose
    without `VERBATIM_MARKER` opening a line of its own *inside that same section* (WR-05).

    **Not scoped to this module's one 118-character exact ruling-heading string.** The pre-fix
    version returned `False` outright whenever the document lacked that one heading verbatim, em
    dash and all. Eight of the phase's nine real SUMMARYs at review time passed unconditionally,
    with no content inspected, and a fabricated approval recorded under a drifted or renamed
    checkpoint heading was invisible to the sweep. Scoping to an exact heading string is exactly
    what would let that fabrication through; this scope instead matches any `## `-level heading
    containing `checkpoint`, case-insensitively, so a heading that drifts in punctuation, wording,
    or the exact phrase still falls inside the sweep.

    **The whole-document scope (the review's first-offered fix) was measured against this very
    directory, not left untried, and rejected.** Re-measured immediately before this rescope
    landed, over all thirteen `*-SUMMARY.md` files then on disk: an unscoped "approval word
    anywhere, `VERBATIM_MARKER` opening a line anywhere in the document" test fires on **five**
    genuine SUMMARYs -- `13-01-SUMMARY.md` (`approv`, `accepted`), `13-05-SUMMARY.md` (`ruled`),
    `13-08-SUMMARY.md` (`ruled`), `13-10-SUMMARY.md` (`approv`, `ruled`, `accepted`), and
    `13-12-SUMMARY.md` (`sign-off`, `accepted`) -- every one of them ordinary technical prose, none
    a fabricated ruling. (`13-REVIEW.md`'s own plan-time measurement, taken over the nine SUMMARYs
    that existed then, found three of these five; the other two are this gap-closure wave's own
    `accept`-dense dispositions, growing the false-positive set exactly as this file's
    `13-14-PLAN.md` context predicted it would.) The checkpoint-headed scope below fires on none of
    the thirteen.

    **The marker check is scoped to the same section as the approval word, never to the whole
    document.** `_marker_line_present` is called on `section`, the one checkpoint-headed section
    under test, not on `text` -- a `VERBATIM_MARKER` recorded honestly under an unrelated `##`
    heading elsewhere in the same SUMMARY does not excuse a fabricated approval under a *different*
    checkpoint heading.

    **A false positive here is answered by renaming the offending SUMMARY's heading, never by
    relaxing this assertion.** A gap-closure SUMMARY records a code repair, not a ruling; if one
    ever grows a `## `-level heading containing `checkpoint` that also carries an approval word
    with no recorded marker, the fix is that heading's own wording, not a widened exemption here.
    """
    for section in _checkpoint_headed_sections(text):
        lower = section.lower()
        if not any(word in lower for word in _APPROVAL_ASSERTION_WORDS):
            continue
        if not _marker_line_present(section, VERBATIM_MARKER):
            return True
    return False


def _phase_thirteen_governance_record_documents() -> tuple[Path, ...]:
    """Every `*-SUMMARY.md` under the Phase 13 planning directory -- the phase's actual
    governance-record surface, as distinct from its planning/design surface (`*-PLAN.md`,
    `13-CONTEXT.md`, `13-RESEARCH.md`, `13-PATTERNS.md`, `13-VALIDATION.md`,
    `13-CERTIFICATION-RECOMMENDATION.md`, `13-COVERAGE-RECORD.md`).
    """
    discovered = tuple(sorted(PHASE_THIRTEEN_DIR.glob("*-SUMMARY.md")))
    assert discovered, (
        "phase thirteen SUMMARY surface derivation found nothing -- vacuous derivation"
    )
    return discovered


def test_the_phase_thirteen_summary_state_classifier_distinguishes_all_seven_controls() -> None:
    """The seven controls named in this function's name are the set inherited from
    `tests/test_portfolio_certification_record.py` and `tests/test_d8_closure_checkpoint_d4_15.py`
    (`RULED`, `NOT PERFORMED`, `PARTIAL`, and DEFECT controls 1-4), proved directly against the
    classifier over synthetic text built here, before the classifier is trusted to assert anything
    about the real `13-09-SUMMARY.md`. DEFECT controls 5 and 6 below were added by this gap-closure
    wave (CR-01, CR-02) and are additional to that inherited seven -- this function is not renamed
    (see `<interfaces>` in `13-10-PLAN.md`), so a later reader of the "seven" in its own name should
    read this docstring for the actual, current count of nine."""
    ruled_text = f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\napproved\n"
    assert _summary_state(ruled_text) == "RULED"

    not_performed_text = f"{RULING_HEADING}\n\n{NOT_PERFORMED_MARKER}\nno ruling given\n"
    assert _summary_state(not_performed_text) == "NOT PERFORMED"

    partial_text = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\npoint 1 only\n\n"
        f"{PARTIAL_MARKER}\n{NOT_PERFORMED_MARKER} for the remainder\n"
    )
    assert _summary_state(partial_text) == "PARTIAL"

    # DEFECT control 1: heading absent entirely.
    assert _summary_state("no heading at all") == "DEFECT"

    # DEFECT control 2: heading present, neither marker follows it.
    assert _summary_state(f"{RULING_HEADING}\n\nlooks correct to me\n") == "DEFECT"

    # DEFECT control 3: both markers present, but without PARTIAL_MARKER.
    both_no_partial = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\nsome text\n\n{NOT_PERFORMED_MARKER}\nreason\n"
    )
    assert _summary_state(both_no_partial) == "DEFECT"

    # DEFECT control 4 (CR-03): the marker is present and immediately followed by a blank line and
    # then a later, unrelated heading with content.
    empty_response_then_later_section = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\n\n## Verification\nAll tests pass.\n"
    )
    assert _summary_state(empty_response_then_later_section) == "DEFECT"

    # DEFECT control 5 (CR-01): the PARTIAL shape (both markers plus PARTIAL_MARKER) but with an
    # empty verbatim response. Measured pre-fix result: 'PARTIAL' -- this is the exact defect CR-01
    # names, a governance record asserting a partial ruling with zero recorded developer words.
    partial_empty = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\n\n"
        f"{PARTIAL_MARKER}\n{NOT_PERFORMED_MARKER} for the remainder\n"
    )
    assert _summary_state(partial_empty) == "DEFECT"

    # DEFECT control 6 (CR-02): a narrative, inline mention of VERBATIM_MARKER precedes its own
    # line-anchored occurrence, which has nothing recorded after it. Measured pre-fix result:
    # 'RULED' -- the tail of the prose sentence after the first, inline occurrence satisfied the
    # emptiness check for the second, line-anchored one.
    narrative_then_empty = (
        f"{RULING_HEADING}\n\n"
        "The convention is that a ruling is recorded under DEVELOPER RESPONSE (VERBATIM): on its "
        "own line.\n\n"
        f"{VERBATIM_MARKER}\n\n## Verification\nAll tests pass.\n"
    )
    assert _summary_state(narrative_then_empty) == "DEFECT"

    # Confirms CR-01's new rejection keys on emptiness, not on the PARTIAL shape itself: the
    # positive partial_text control above (non-empty response on both markers) still classifies
    # PARTIAL after this fix.
    assert _summary_state(partial_text) == "PARTIAL"


def test_a_developer_response_quoting_the_not_performed_marker_classifies_defect() -> None:
    """WR-10, pinned rather than silently re-scoped. `has_not_performed = NOT_PERFORMED_MARKER in
    section` (`_summary_state`) is a plain, deliberately unanchored substring test. A genuine
    verbatim developer response that happens to *quote* the decline phrase -- e.g. "don't record
    this as RULING NOT PERFORMED, I'm approving it" -- therefore sets both `has_verbatim` and
    `has_not_performed`, and without `PARTIAL_MARKER` present the record classifies `DEFECT`.

    (1) **This is fail-closed, not a fail-open.** A genuinely-performed checkpoint is reported as a
    malformed record, never as an unperformed one -- the record does not silently disappear or get
    misread as a decline; it surfaces as something a human must look at.

    (2) **The scan stays unanchored on purpose.** `_marker_line_present`'s own docstring records the
    asymmetry this control pins: "anchoring is safe in the direction that makes a *ruling* harder to
    assert, unsafe in the direction that makes a *decline* harder to assert." Anchoring
    `NOT_PERFORMED_MARKER` the same way `VERBATIM_MARKER` is anchored would make a genuine decline
    easier to miss, which is the exact direction the analog this file copies exists to protect
    against. No regex can distinguish a quoted phrase inside a developer's own words from a
    genuinely recorded one, so the unanchored scan is kept and the false-DEFECT direction is
    accepted instead (`13-REVIEW.md` WR-10, disposition `accept` in plan `13-14`'s table).

    (3) **This control pins the behaviour rather than removing it.** A future adjudicator meeting a
    surprising `DEFECT` against a record they believe genuine should find the explanation here, not
    have to rediscover it from the source.

    (4) **No real record is affected today.** `13-09-SUMMARY.md`'s live ruling section contains no
    occurrence of `NOT_PERFORMED_MARKER` (measured directly against the real file, not asserted
    here -- this control is built entirely from synthetic text in both directions, never from the
    real record's own words).
    """
    quoting_response = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\n"
        f"don't record this as {NOT_PERFORMED_MARKER}, I'm approving it\n"
    )
    assert _summary_state(quoting_response) == "DEFECT"

    non_quoting_response = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\n" "don't decline this, I'm approving it\n"
    )
    assert _summary_state(non_quoting_response) == "RULED"


def test_phase_thirteen_contains_at_least_one_checkpoint_plan() -> None:
    """Non-vacuity for this entire leg. Without this assertion, deleting the checkpoint task from
    every plan in the phase would make the main gate below pass by iterating nothing.

    Asserted by membership, not exact-set equality (WR-11): `_checkpoint_plans`' own docstring
    promises the set is "derived from the directory, never hard-coded to a single plan number", but
    this test used to assert `== ["13-09-PLAN.md"]` -- the identical hard-coded expectation this
    docstring disclaims. A later Phase 13 plan carrying a `checkpoint:human-verify` task must be
    *classified* by `test_the_phase_thirteen_ruling_record_classifies_into_exactly_one_state`, not
    treated as a gate defect here just because it enlarges the derived set.
    """
    plans = _checkpoint_plans()
    assert plans != [], "no checkpoint:human-verify plan found under PHASE_THIRTEEN_DIR"
    assert "13-09-PLAN.md" in [path.name for path in plans], (
        f"the known checkpoint plan is absent from the derived set: {[p.name for p in plans]}"
    )


def test_the_phase_thirteen_checkpoint_plan_detector_ignores_a_prose_mention_and_finds_real_plan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The documented tightening to the task-opening-tag form, proved in both directions over
    synthetic plans built in `tmp_path`. The real-plan-set membership check lives in
    `test_phase_thirteen_contains_at_least_one_checkpoint_plan` (WR-11); this test's own
    responsibility is only the pre-monkeypatch non-vacuity of the real derived set, checked before
    `PHASE_THIRTEEN_DIR` is monkeypatched away, and the detector's both-direction behaviour over
    `tmp_path`. `13-01-PLAN.md` is the real, measured example of a document that discusses the
    marker in prose without carrying a task's own opening tag; the bare-substring form would have
    over-detected it.
    """
    real_detected = _checkpoint_plans()
    assert real_detected != [], "no checkpoint:human-verify plan found under PHASE_THIRTEEN_DIR"

    prose_only = tmp_path / "13-01-PLAN.md"
    prose_only.write_text(
        "This plan's Task 2 describes a checkpoint:human-verify gate in prose, discussing why it "
        "is required, but this synthetic document carries no task's own opening tag naming it.\n",
        encoding="utf-8",
    )

    real_shape = tmp_path / "13-02-PLAN.md"
    real_shape.write_text(
        f'<task {CHECKPOINT_TASK_OPENING_TAG_MARKER} gate="blocking">\n'
        "  <name>Synthetic checkpoint task</name>\n"
        "</task>\n",
        encoding="utf-8",
    )

    self_module = sys.modules[__name__]
    monkeypatch.setattr(self_module, "PHASE_THIRTEEN_DIR", tmp_path)

    synthetic_detected = _checkpoint_plans()
    assert prose_only not in synthetic_detected, (
        "a prose mention of the marker was detected as a checkpoint plan -- the task-opening-tag "
        "tightening did not fire"
    )
    assert real_shape in synthetic_detected, (
        "a task's genuine opening-tag marker was not detected -- the tightening over-corrected"
    )
    assert synthetic_detected == [real_shape], (
        f"expected exactly the one synthetic plan carrying the opening-tag marker, found: "
        f"{synthetic_detected}"
    )


def test_no_phase_thirteen_summary_claims_a_ruling_without_the_verbatim_marker() -> None:
    """Sweeps **every** `*-SUMMARY.md` in `PHASE_THIRTEEN_DIR` for the exact Phase 1 shape: an
    approval asserted in agent-authored prose, with none of the structure that distinguishes a
    recorded response from an invented one. The two-direction non-vacuity control: a synthetic
    offender with an approval word and no verbatim marker fires; an honest decline, phrased the way
    this repository's genuine declines are, does not.
    """
    offenders = [
        path.name
        for path in _phase_thirteen_governance_record_documents()
        if _claims_ruling_without_verbatim_marker(path.read_text(encoding="utf-8"))
    ]
    assert offenders == [], (
        f"SUMMARY(s) claim a ruling in the checkpoint section without {VERBATIM_MARKER!r}: "
        f"{offenders}"
    )

    synthetic_offender = f"{RULING_HEADING}\n\napproved\n"
    assert _claims_ruling_without_verbatim_marker(synthetic_offender) is True, (
        "non-vacuity control failed: a synthetic bare-approval offender did not fire"
    )

    genuine_decline = (
        f"{RULING_HEADING}\n\n{NOT_PERFORMED_MARKER}\n\nThe developer was presented with the "
        "prepared, non-binding recommendation and explicitly chose to leave this checkpoint "
        "unperformed rather than rule on the substance.\n"
    )
    assert _claims_ruling_without_verbatim_marker(genuine_decline) is False, (
        "a genuine RULING NOT PERFORMED decline was reported as a fabricated approval"
    )
    assert _summary_state(genuine_decline) == "NOT PERFORMED"

    # WR-05, leg 1: a fabricated approval recorded under a checkpoint heading that DRIFTS from the
    # exact RULING_HEADING string -- different wording entirely, only the word "Checkpoint" shared
    # -- fires. This is the leg that would have caught WR-05: the pre-fix version returned False
    # unconditionally whenever RULING_HEADING's own 118-character string was absent, so a
    # fabrication recorded under any other checkpoint-headed section was invisible.
    drifted_heading_fabrication = (
        "## Checkpoint -- an entirely different re-put, worded nothing like RULING_HEADING\n\n"
        "approved\n"
    )
    assert _claims_ruling_without_verbatim_marker(drifted_heading_fabrication) is True, (
        "a fabricated approval under a drifted checkpoint heading was not caught -- WR-05's "
        "single-heading scoping is still in effect"
    )

    # WR-05, leg 2: approval words in ordinary prose, with NO checkpoint-headed section anywhere in
    # the document, do not fire -- the direction that keeps the sweep usable against the gap-closure
    # wave's own accept-dense SUMMARYs (measured: 13-01/13-05/13-08/13-10/13-12 all use these words
    # in ordinary prose outside any checkpoint-headed section; see the module docstring above).
    ordinary_prose_no_checkpoint_section = (
        "## Accomplishments\n\n"
        "This plan's disposition table records six findings as accepted, with the developer's "
        "prior ruled decision cited by name and no re-opening of it.\n"
    )
    assert _claims_ruling_without_verbatim_marker(ordinary_prose_no_checkpoint_section) is False, (
        "ordinary prose using approval words outside any checkpoint-headed section fired -- the "
        "rescoped sweep over-fires on genuine SUMMARY prose"
    )

    # WR-05, leg 3: a checkpoint-headed section carrying an approval word AND VERBATIM_MARKER
    # opening a line of its own, inside that same section, does not fire -- a genuinely recorded
    # ruling under a drifted heading is not an offender merely because the heading is not
    # RULING_HEADING verbatim.
    checkpoint_with_recorded_marker = (
        "## Checkpoint -- a drifted heading, this time with a real recorded response\n\n"
        f"approved\n\n{VERBATIM_MARKER}\nI read them end to end and approve.\n"
    )
    assert _claims_ruling_without_verbatim_marker(checkpoint_with_recorded_marker) is False, (
        "a checkpoint-headed section carrying both an approval word and the verbatim marker on "
        "its own line was reported as fabricated"
    )


# ---- The gate's own gate runs on every invocation; the skip is last, after every DEFECT assertion
# ---- and every non-vacuity control above has already run, and is not lexically inside any `for`
# ---- block. ---------------------------------------------------------------------------------


def test_the_phase_thirteen_ruling_record_classifies_into_exactly_one_state() -> None:
    """D13-15's own sibling of D9-13's continuous gate, running on every `pytest` invocation of this
    suite. For each plan `_checkpoint_plans()` derives, the sibling `*-SUMMARY.md` is located. If it
    does not yet exist, the plan has not executed; its name is collected into `unexecuted` rather
    than immediately calling `pytest.skip` -- so every remaining plan is still classified and every
    non-vacuity control above still runs regardless of how early an unexecuted plan is encountered.

    Every other Phase 13 `*-SUMMARY.md` is separately checked: either it is free of `RULING_HEADING`
    entirely, or, if it does carry that exact heading, it must classify as something other than
    `DEFECT` -- a SUMMARY that merely mentions a marker in prose, with no real ruling section
    following the heading, is exactly the `DEFECT` shape this asserts against.

    Only once both loops above have completed does an absent SUMMARY produce a skip -- last, never
    first: this skip can never have masked a DEFECT elsewhere, because every DEFECT was already
    asserted against above, and every non-vacuity control in this file already ran, in file order,
    before this test began.
    """
    unexecuted: list[str] = []
    defects: list[str] = []
    for plan_path in _checkpoint_plans():
        summary_path = plan_path.with_name(plan_path.name.replace("-PLAN.md", "-SUMMARY.md"))
        if not summary_path.is_file():
            unexecuted.append(summary_path.name)
            continue
        text = summary_path.read_text(encoding="utf-8")
        if _summary_state(text) == "DEFECT":
            defects.append(summary_path.name)
    assert defects == [], (
        f"SUMMARY(s) in state DEFECT: {defects} -- a SUMMARY carrying a checkpoint:human-verify "
        f"task must record either '{VERBATIM_MARKER}' with a response, or "
        f"'{NOT_PERFORMED_MARKER}' with a reason"
    )

    ruling_heading_offenders: list[str] = []
    for path in _phase_thirteen_governance_record_documents():
        text = path.read_text(encoding="utf-8")
        if RULING_HEADING in text and _summary_state(text) == "DEFECT":
            ruling_heading_offenders.append(path.name)
    assert ruling_heading_offenders == [], (
        f"SUMMARY(s) carrying {RULING_HEADING!r} but classifying DEFECT: {ruling_heading_offenders}"
    )

    if unexecuted:
        pytest.skip(f"unexecuted checkpoint plan(s), no SUMMARY yet: {unexecuted}")
