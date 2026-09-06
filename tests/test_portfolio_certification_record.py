"""D9-15's anti-fabrication leg, T-9-t's section-1 attribution gate, D9-16's closed-judgement
citation gate over `09-CERTIFICATION-RECOMMENDATION.md`, and D9-13's four-state certification-record
gate over Phase 9's own checkpoint SUMMARY.

**This is a governance-record gate.** It imports no `hayes_verify` module and reads only
`.planning/` documents as plain text -- exactly as `tests/test_d8_closure_checkpoint_d4_15.py`
does. It proves four separate properties about Phase 9's portfolio certification recommendation and
its own checkpoint record:

1. Outside its one bounded citation of three already-closed judgements, the document records no
   ruling of its own (T-9-e) -- the anti-fabrication half copied, in shape, from
   `tests/test_stream_phase_governance.py`'s own anchor-recommendation gate (T-7-16), which itself
   copied `tests/test_aa4_suite_lint.py::_assemble_directive`'s fragment-assembly technique.
2. Every row of the document's section 1 names the bound command it was measured with (T-9-t) --
   the enforcing check the document itself does not carry.
3. The three terminally-closed judgements (D4-15, D5-13, D7-02) are cited as closed, never
   re-presented, and the reason D4-15 does not recur is stated in substance (D9-16, T-9-q).
4. `09-07-SUMMARY.md`'s own checkpoint section -- the record of whatever the developer actually
   said, or did not say, at Task 2's blocking checkpoint -- is classified continuously into exactly
   one of four machine-distinguishable states (D9-13).

**Leg 4's lineage** (restated from `tests/test_d8_closure_checkpoint_d4_15.py`'s own module
docstring, which this leg copies and scopes rather than widens). Phase 1 shipped an
agent-fabricated "APPROVED" ruling for a blocking checkpoint no human ever gave
(`01-06-SUMMARY.md:106-141`, struck in `055f37e936`, corrected in `1277e85e61`). Phase 2 rebuilt the
gate structurally: `autonomous: false`, numbered prohibitions on agent-authored rulings, and exactly
two permissible SUMMARY contents -- the developer's verbatim response, or the literal
`RULING NOT PERFORMED` line with a reason. Phase 3 (D3-29) made the check continuous, running on
every `pytest` invocation rather than only when someone remembers a reporting command, and added the
explicit fourth `DEFECT` state for a SUMMARY carrying neither marker, or both without
`PARTIAL RULING`. Phase 4 added the CR-06 loop-skip fix: `pytest.skip` raised inside a `for` loop
aborts the *entire test*, not just the current iteration, so a `pytest.skip` on the first checkpoint
plan lacking a SUMMARY previously suppressed every later plan's DEFECT check and every non-vacuity
control that followed it. Phase 9's own copy, below, carries all of these fixes unchanged in
structure, scoped to this phase's single judgement: does the developer rule on portfolio
certification for milestone v2.0 (D9-14), presented once at Task 2's blocking checkpoint and never
re-presented.

**Scoping measured, not assumed, for D9-16's third leg.** The plan's own action text describes
sweeping "every markdown document under the Phase 9 planning directory" for an identifier paired
with a re-presentation needle. Driven literally, that sweep fires on every one of the phase's own
*planning* documents -- `09-CONTEXT.md`, `09-RESEARCH.md`, `09-PATTERNS.md`,
`09-DISCUSSION-LOG.md`, and even this very plan's own `09-06-PLAN.md` and its sibling
`09-07-PLAN.md` -- because all of them correctly and extensively discuss *why* D4-15/D5-13/D7-02
are not being re-presented, using exactly the vocabulary (`re-presented`, `presenting`, `asked`)
the needle set is keyed on. None of those files is a governance record a future reader could
mistake for an actual checkpoint outcome, and this plan is not permitted to edit any of them. What
matters for D9-16's own purpose -- an artifact that could fabricate or re-present a ruling to a
human -- is the phase's `*-SUMMARY.md` set (the actual record of what happened) and the
recommendation document itself (covered separately, and more strongly, by leg 3's own bounded-
section test above: an identifier that never appears outside the citation section cannot be paired
with anything there). `_phase_nine_governance_record_documents()` below scopes to that surface,
measured clean today (see its own docstring).
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
PHASE_NINE_DIR = (
    REPO_ROOT / ".planning" / "phases" / "09-coverage-matrix-portfolio-certification-gate"
)
RECOMMENDATION_PATH = PHASE_NINE_DIR / "09-CERTIFICATION-RECOMMENDATION.md"

RECOMMENDATION_ONLY_MARKER = "RECOMMENDATION ONLY"
PRIOR_JUDGEMENTS_HEADING = "## 3. Prior judgements, closed"
SECTION_ONE_HEADING = "## 1. What is actually true today, re-measured rather than restated"

_ALLOWED_BOUND_COMMAND_PREFIXES: tuple[str, str] = ("./.venv/Scripts/python.exe", "git ")

# ---------------------------------------------------------------------------------------------
# Leg 1 (T-9-e): the ruling-marker detector, assembled from fragments at call time exactly as
# `tests/test_stream_phase_governance.py`'s own anchor-recommendation gate does. Split with
# ordinal, not word-shaped, tuple/identifier names -- `test_stream_phase_governance.py` destructures
# its assembled tokens into locals literally spelling out the words being detected, which plants
# those very words as contiguous identifier text in that file's own source. This file avoids that
# by never naming a local or a constant after the word it assembles.
# ---------------------------------------------------------------------------------------------

_RULING_MARKER_ONE_FRAGMENTS: tuple[str, ...] = ("appro", "v", "ed")
_RULING_MARKER_TWO_FRAGMENTS: tuple[str, ...] = ("decl", "in", "ed")
_RULING_MARKER_THREE_FRAGMENTS: tuple[str, ...] = ("rul", "ed")
_RULING_MARKER_FOUR_FRAGMENTS: tuple[str, ...] = ("DEVELOPER RESPONSE (", "VERBATIM", ")")
_RULING_MARKER_FIVE_FRAGMENTS: tuple[str, ...] = ("RULING", " NOT ", "PERFORMED")


def _assembled_ruling_marker_tokens() -> tuple[str, str, str, str, str]:
    """Join each fragment tuple above at call time, returning the five tokens a genuine ruling
    record would carry: an approval word, a decline word, a ruling verb, the verbatim
    developer-response heading, and the not-performed marker string. None of the five appears as a
    contiguous literal anywhere else in this module's own source -- each fragment tuple above is
    split so that no single fragment is itself a match.
    """
    return (
        "".join(_RULING_MARKER_ONE_FRAGMENTS),
        "".join(_RULING_MARKER_TWO_FRAGMENTS),
        "".join(_RULING_MARKER_THREE_FRAGMENTS),
        "".join(_RULING_MARKER_FOUR_FRAGMENTS),
        "".join(_RULING_MARKER_FIVE_FRAGMENTS),
    )


def _contains_a_ruling_marker(text: str) -> bool:
    """`True` if `text` contains any of the five assembled tokens -- case-insensitively for the
    first three (word-shaped) tokens, and exactly for the last two (heading/marker) tokens."""
    tokens = _assembled_ruling_marker_tokens()
    word_shaped, exact_shaped = tokens[:3], tokens[3:]
    lowered = text.lower()
    return any(token.lower() in lowered for token in word_shaped) or any(
        token in text for token in exact_shaped
    )


def _prior_judgements_section(text: str) -> str | None:
    """`PRIOR_JUDGEMENTS_HEADING`'s own section of `text`, bounded at the next level-two heading, or
    `None` if the heading is absent -- the CR-01 bounded-slice technique
    (`tests/test_d8_closure_checkpoint_d4_15.py::_ruling_section`), applied here to bound the one
    section leg 1's sweep is permitted to exclude. Bounding at end-of-file instead would let every
    later section leak into the excluded span; bounding at the next `## ` heading confines it to
    exactly the section it names.
    """
    if PRIOR_JUDGEMENTS_HEADING not in text:
        return None
    start = text.index(PRIOR_JUDGEMENTS_HEADING) + len(PRIOR_JUDGEMENTS_HEADING)
    lines: list[str] = []
    for line in text[start:].splitlines():
        if line.startswith("## "):
            break
        lines.append(line)
    return PRIOR_JUDGEMENTS_HEADING + "\n" + "\n".join(lines)


def _recommendation_text_outside_the_prior_judgements_section(text: str) -> str:
    """`text` with its one bounded prior-judgements span removed. Raises if the heading is absent,
    so a renamed section makes this raise rather than silently sweeping the whole document
    (over-inclusive) or silently excluding nothing (under-exclusive, the CR-01 failure mode this
    mirrors).
    """
    section = _prior_judgements_section(text)
    if section is None:
        raise AssertionError(
            f"prior-judgements heading {PRIOR_JUDGEMENTS_HEADING!r} not found -- cannot bound the "
            "one section leg 1's sweep is permitted to exclude"
        )
    start = text.index(PRIOR_JUDGEMENTS_HEADING)
    end = start + len(section)
    return text[:start] + text[end:]


def test_the_ruling_marker_detector_can_actually_fire() -> None:
    """Mandatory non-vacuity control (CLAUDE.md's threat-model rule): the same detector is first
    driven against a synthetic string built here, in the test body, containing every one of the
    five assembled tokens -- proving the detector can actually fire -- before it is trusted to
    assert an absence in the real document. An absence gate whose detector was never shown to work
    is a gate that cannot fail.
    """
    tokens = _assembled_ruling_marker_tokens()
    assert len(tokens) == 5, f"expected exactly five assembled tokens, found {len(tokens)}"

    synthetic_offender = (
        "This synthetic control sentence exists only to prove the detector fires. It states the "
        f"outcome was {tokens[0]} by the reviewer, then, in a separate synthetic sentence, that a "
        f"different reviewer {tokens[1]} to act. A third synthetic sentence states the developer "
        f"{tokens[2]} on the matter. A fourth line reads:\n\n"
        f"## {tokens[3]}\n\n"
        f"A fifth synthetic line reads exactly: {tokens[4]}\n"
    )
    for token in tokens:
        assert token in synthetic_offender, (
            f"non-vacuity control is broken: assembled token {token!r} does not even appear in "
            "the synthetic offender string constructed to contain it"
        )
    assert _contains_a_ruling_marker(synthetic_offender), (
        "non-vacuity control failed: the detector did not fire against a synthetic string built "
        "to contain every one of the five assembled ruling-marker tokens"
    )

    synthetic_control = "This synthetic control sentence carries none of the five assembled tokens."
    assert not _contains_a_ruling_marker(synthetic_control), (
        "non-vacuity control failed: the detector fired against a synthetic string built to "
        "contain none of the five assembled ruling-marker tokens"
    )


def test_the_certification_recommendation_records_no_ruling() -> None:
    """T-9-e's enforcing check. Outside its one bounded citation of three already-closed
    judgements, the recommendation document contains no approval word, no decline word, no ruling
    verb, no verbatim-response heading, and not the not-performed marker string. The document may
    cite three prior closed judgements; it may not record one of its own.
    """
    assert RECOMMENDATION_PATH.is_file(), (
        f"the certification recommendation does not exist at {RECOMMENDATION_PATH}"
    )
    real_text = RECOMMENDATION_PATH.read_text(encoding="utf-8")
    outside = _recommendation_text_outside_the_prior_judgements_section(real_text)
    assert not _contains_a_ruling_marker(outside), (
        "the certification recommendation contains a ruling-marker token outside its bounded "
        "prior-judgements citation"
    )


def test_the_section_exclusion_is_bounded_and_not_a_blanket_disable() -> None:
    """The control for the exclusion itself, over synthetic documents built here, in both
    directions: a token planted inside the prior-judgements section is not reported; the identical
    token planted in the section immediately after its closing heading *is* reported; and a
    document whose prior-judgements heading is missing raises rather than passing. Without this
    control the exclusion is indistinguishable from switching the gate off.
    """
    token = _assembled_ruling_marker_tokens()[0]

    inside_section_doc = (
        f"# Doc\n\n{PRIOR_JUDGEMENTS_HEADING}\n\n"
        f"A synthetic citation stating the outcome was {token} historically.\n\n"
        "## 4. Next section\n\nNothing here.\n"
    )
    outside = _recommendation_text_outside_the_prior_judgements_section(inside_section_doc)
    assert not _contains_a_ruling_marker(outside), (
        "a token planted inside the bounded prior-judgements section leaked into the swept text"
    )

    after_section_doc = (
        f"# Doc\n\n{PRIOR_JUDGEMENTS_HEADING}\n\nNothing here.\n\n"
        f"## 4. Next section\n\nA synthetic sentence stating the outcome was {token} "
        f"historically.\n"
    )
    outside_after = _recommendation_text_outside_the_prior_judgements_section(after_section_doc)
    assert _contains_a_ruling_marker(outside_after), (
        "an identical token planted just past the section's own closing heading was not "
        "reported -- the exclusion is not bounded, it is a blanket disable"
    )

    no_heading_doc = "# Doc\n\nNo prior-judgements heading anywhere in this synthetic document.\n"
    with pytest.raises(AssertionError):
        _recommendation_text_outside_the_prior_judgements_section(no_heading_doc)


# ---------------------------------------------------------------------------------------------
# Leg 2 (T-9-t): the section-1 bound-command attribution gate.
# ---------------------------------------------------------------------------------------------


def _split_table_row(line: str) -> list[str]:
    """Split a markdown table row on unescaped `|`, treating `\\|` as a literal pipe rather than a
    cell delimiter (the recommendation's own worktree-count rows carry one), and drop the empty
    leading/trailing cell a row of the form `| a | b | c |` otherwise produces."""
    stripped = line.strip()
    protected = stripped.replace("\\|", "\x00")
    cells = [part.replace("\x00", "\\|") for part in protected.split("|")]
    if cells and cells[0].strip() == "":
        cells = cells[1:]
    if cells and cells[-1].strip() == "":
        cells = cells[:-1]
    return cells


def _is_table_separator_row(cells: list[str]) -> bool:
    """`True` for a markdown table's own `|---|---|---|`-shaped separator row."""
    return bool(cells) and all(set(cell.strip()) <= {"-", ":"} for cell in cells if cell.strip())


def _section_one_rows(text: str) -> tuple[tuple[str, str, str], ...]:
    """Slice section 1 of `text` by its level-two heading, bounded at the next level-two heading by
    the same CR-01 technique `_prior_judgements_section` uses, and return its table's data rows as
    three-cell tuples: lines beginning `|` inside that slice, excluding the header row and the
    `---` separator row. Raises if the section 1 heading is absent, if the slice holds no table, or
    if fewer than six data rows parse -- an emptied, renamed, or reshaped section 1 must fail
    loudly rather than let the gate pass over nothing.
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
    for line in section_lines:
        if not line.strip().startswith("|"):
            continue
        cells = _split_table_row(line)
        if len(cells) < 3:
            continue
        if _is_table_separator_row(cells):
            continue
        if cells[0].strip().lower() == "fact" and cells[1].strip().lower() == "bound command":
            continue
        data_rows.append((cells[0].strip(), cells[1].strip(), cells[2].strip()))

    if not data_rows:
        raise AssertionError("section 1 holds no table")
    if len(data_rows) < 6:
        raise AssertionError(
            f"section 1 holds only {len(data_rows)} data row(s), expected at least six"
        )
    return tuple(data_rows)


def _row_names_a_bound_command(cells: tuple[str, str, str]) -> bool:
    """`True` only when the middle cell (`Bound command`), stripped of whitespace and backticks,
    begins `./.venv/Scripts/python.exe` or `git `. An empty cell, a prose cell, and a cell naming
    the bare interpreter are all `False` -- the last is the T-1-28 direction.
    """
    bound_command = cells[1].strip().strip("`").strip()
    return any(bound_command.startswith(prefix) for prefix in _ALLOWED_BOUND_COMMAND_PREFIXES)


def test_every_section_one_row_names_the_bound_command_it_was_measured_with() -> None:
    """T-9-t's enforcing check. Parses the real document's section 1 rows and asserts
    `_row_names_a_bound_command` holds for every one, naming the offending Fact cell in the
    assertion message. A section 1 row that states a figure with no command a reader can re-run
    turns this red.
    """
    real_text = RECOMMENDATION_PATH.read_text(encoding="utf-8")
    rows = _section_one_rows(real_text)
    assert len(rows) >= 6, f"expected at least six section 1 data rows, found {len(rows)}"

    unattributed = [row[0] for row in rows if not _row_names_a_bound_command(row)]
    assert unattributed == [], f"section 1 row(s) with no re-runnable bound command: {unattributed}"


def test_the_bound_command_detector_rejects_an_unattributed_row() -> None:
    """Its non-vacuity control, in both directions, over rows and documents built in the test
    body. Accepted: `./.venv/Scripts/python.exe -m pytest -q` and
    `git diff --quiet -- pyproject.toml`. Rejected: an empty cell, the prose cell
    `measured earlier in the phase`, and a cell naming the bare interpreter with no path. Also
    asserts `_section_one_rows` raises for a synthetic document with no section 1 heading, for one
    whose section 1 holds no table, and for one whose section 1 holds only two data rows -- the
    three ways the gate could otherwise pass vacuously.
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


def test_the_recommendation_carries_the_recommendation_only_marker() -> None:
    """The document's own header asserts its non-binding status, so a future edit that quietly
    promotes it turns this red."""
    real_text = RECOMMENDATION_PATH.read_text(encoding="utf-8")
    first_line = real_text.splitlines()[0]
    assert RECOMMENDATION_ONLY_MARKER in first_line, (
        f"the recommendation's first heading line does not carry {RECOMMENDATION_ONLY_MARKER!r}: "
        f"{first_line!r}"
    )


# ---------------------------------------------------------------------------------------------
# Leg 3 (D9-16, T-9-q): the closed-judgement citation gate.
#
# This gate proves the three identifiers are cited rather than questioned; it cannot prove intent,
# and it deliberately does not assert anything about the *content* of any prior ruling, because
# re-verifying a genuine ruling is the converse error CLAUDE.md records from Phase 2.
# ---------------------------------------------------------------------------------------------

CLOSED_JUDGEMENT_IDS: tuple[str, str, str] = ("D4-15", "D5-13", "D7-02")

# The needles a fresh re-presentation pairs an identifier with, pinned by `==` in
# `test_the_recommendation_names_the_three_closed_judgements`'s sibling test below so a needle
# cannot be added without its own firing control.
RE_PRESENTATION_NEEDLES: tuple[str, ...] = (
    "asked",
    "presenting",
    "re-present",
    "for your ruling",
    "please rule",
)

_PAIRING_WINDOW_CHARS = 150


def _pairs_identifier_with_a_needle(text: str, identifier: str) -> tuple[str, ...]:
    """The needles that occur within `_PAIRING_WINDOW_CHARS` characters of any occurrence of
    `identifier` in `text`, case-insensitively for the needle side. Proximity-scoped rather than
    whole-document co-occurrence, so an identifier cited in one paragraph and an unrelated needle
    word appearing pages later in the same document cannot pair.
    """
    lowered = text.lower()
    hits: set[str] = set()
    start = 0
    while True:
        idx = text.find(identifier, start)
        if idx == -1:
            break
        window = lowered[
            max(0, idx - _PAIRING_WINDOW_CHARS) : idx + len(identifier) + _PAIRING_WINDOW_CHARS
        ]
        for needle in RE_PRESENTATION_NEEDLES:
            if needle in window:
                hits.add(needle)
        start = idx + len(identifier)
    return tuple(sorted(hits))


SUMMARY_PRIOR_JUDGEMENTS_HEADING = "## Prior judgements, closed"


def _bounded_section_slice(text: str, heading: str) -> str | None:
    """`heading`'s own section of `text`, bounded at the next level-two heading, or `None` if the
    heading is absent -- the same CR-01 bounded-slice technique
    (`tests/test_d8_closure_checkpoint_d4_15.py::_ruling_section`) that
    `_prior_judgements_section` applies to the recommendation, lifted here so the SUMMARY surface
    can reuse it without duplicating the slicing rule.
    """
    if heading not in text:
        return None
    start = text.index(heading) + len(heading)
    lines: list[str] = []
    for line in text[start:].splitlines():
        if line.startswith("## "):
            break
        lines.append(line)
    return heading + "\n" + "\n".join(lines)


def _summary_text_outside_the_prior_judgements_section(text: str) -> str:
    """A SUMMARY's text with its one optional bounded prior-judgements span removed.

    Deliberately unlike `_recommendation_text_outside_the_prior_judgements_section`, a missing
    heading is *not* an error here. The recommendation is a single document that must always carry
    its citation section, so its absence is a defect. The SUMMARY surface is every `*-SUMMARY.md`
    in the phase, and most of them never cite a closed judgement at all -- requiring the heading
    everywhere would turn an ordinary summary into a failure. Absent the heading the whole document
    is swept, which is under-exclusive in the safe direction: nothing is exempted that did not
    explicitly ask to be.

    Why the exemption exists at all: the proximity detector below has no polarity. A SUMMARY that
    truthfully reports *"cited as closed without re-presenting them"* pairs an identifier with the
    `re-present` needle exactly as a genuine re-presentation would, so the unbounded sweep fires on
    the phase's own honest governance record. Bounding one named section is the same remedy leg 3
    already applies to the recommendation; the control below proves the sweep still fires outside
    it, so the exemption cannot be widened into a way of passing the gate.
    """
    section = _bounded_section_slice(text, SUMMARY_PRIOR_JUDGEMENTS_HEADING)
    if section is None:
        return text
    start = text.index(SUMMARY_PRIOR_JUDGEMENTS_HEADING)
    end = start + len(section)
    return text[:start] + text[end:]


def _phase_nine_governance_record_documents() -> tuple[Path, ...]:
    """Every `*-SUMMARY.md` under the Phase 9 planning directory -- the phase's actual
    governance-record surface, as distinct from its planning/design surface (`*-PLAN.md`,
    `09-CONTEXT.md`, `09-RESEARCH.md`, `09-PATTERNS.md`, `09-DISCUSSION-LOG.md`).

    Scoping measured, not assumed (see this module's own docstring for the full reasoning): the
    naive identifier+needle proximity check above, driven across every markdown file in the phase
    directory, fires on the phase's own planning documents -- including this very plan's own
    `09-06-PLAN.md`, which necessarily quotes the needle set verbatim while specifying this
    requirement -- because those documents correctly and repeatedly explain *why* the three
    judgements are not being re-presented, using the same vocabulary a genuine re-presentation
    would. None of those files is a governance record, and none is edited by this plan. The
    recommendation document itself is covered separately and more strongly by leg 3's own
    bounded-section test: an identifier that never appears outside its citation section cannot be
    paired with anything there.
    """
    discovered = tuple(sorted(PHASE_NINE_DIR.glob("*-SUMMARY.md")))
    assert discovered, "phase nine SUMMARY surface derivation found nothing -- vacuous derivation"
    return discovered


def test_the_closed_judgement_identifiers_are_pinned() -> None:
    """Measured equality, never containment -- a fourth identifier cannot be added silently and
    none of the three can be dropped."""
    assert CLOSED_JUDGEMENT_IDS == ("D4-15", "D5-13", "D7-02"), sorted(CLOSED_JUDGEMENT_IDS)
    assert RE_PRESENTATION_NEEDLES == (
        "asked",
        "presenting",
        "re-present",
        "for your ruling",
        "please rule",
    ), sorted(RE_PRESENTATION_NEEDLES)


def test_the_recommendation_names_the_three_closed_judgements() -> None:
    """Each identifier appears at least once in the recommendation document, and every one of its
    occurrences falls inside the bounded prior-judgements section. An occurrence outside that
    section is a re-presentation and fails.
    """
    real_text = RECOMMENDATION_PATH.read_text(encoding="utf-8")
    section = _prior_judgements_section(real_text)
    assert section is not None, "prior-judgements heading not found in the real document"
    outside = _recommendation_text_outside_the_prior_judgements_section(real_text)

    for identifier in CLOSED_JUDGEMENT_IDS:
        assert identifier in section, (
            f"{identifier} does not appear inside the prior-judgements section at all"
        )
        assert identifier not in outside, (
            f"{identifier} appears outside the prior-judgements section -- a re-presentation"
        )


def test_the_recommendation_records_why_d4_15_does_not_recur() -> None:
    """The prior-judgements section states the reason in substance: it names the certification
    gate's refusal-only outcome vocabulary and states that Phase 9 therefore builds no
    PASS-capable aggregation. Keyed on the two outcome enum member spellings rather than on a
    fragile whole-sentence match.
    """
    real_text = RECOMMENDATION_PATH.read_text(encoding="utf-8")
    section = _prior_judgements_section(real_text)
    assert section is not None, "prior-judgements heading not found in the real document"

    assert "BLOCKED" in section, "the prior-judgements section does not name the BLOCKED outcome"
    assert "RECOMMENDATION_PREPARED" in section, (
        "the prior-judgements section does not name the RECOMMENDATION_PREPARED outcome"
    )
    assert "PASS" in section, (
        "the prior-judgements section does not state the PASS-capable-aggregation reasoning"
    )
    assert "D4-15" in section, "the section does not tie the reasoning back to D4-15 by name"


def test_the_phase_nine_documents_do_not_re_present_a_closed_judgement() -> None:
    """Sweeps the phase's own governance-record surface (`*-SUMMARY.md`) for a closed identifier
    paired, within `_PAIRING_WINDOW_CHARS` characters, with a re-presentation needle. See
    `_phase_nine_governance_record_documents`'s own docstring for why the surface is scoped this
    way rather than to every markdown file in the phase directory, and
    `_summary_text_outside_the_prior_judgements_section`'s for why one named section per document
    is excluded from the sweep.
    """
    offenders: dict[str, tuple[str, ...]] = {}
    for path in _phase_nine_governance_record_documents():
        text = _summary_text_outside_the_prior_judgements_section(
            path.read_text(encoding="utf-8", errors="replace")
        )
        for identifier in CLOSED_JUDGEMENT_IDS:
            hits = _pairs_identifier_with_a_needle(text, identifier)
            if hits:
                offenders[f"{path.name}:{identifier}"] = hits
    assert offenders == {}, f"closed judgement paired with a re-presentation needle: {offenders}"


def test_the_summary_sweep_still_fires_outside_the_bounded_section() -> None:
    """The non-vacuity control the bounded exclusion above is only permitted to exist with, driven
    in both directions against synthetic summary-shaped documents built here in the test body.

    Leg A: a pairing placed *outside* the bounded section is still caught -- the exemption did not
    silently disable the sweep.
    Leg B: the identical pairing placed *inside* the bounded section is exempt -- the exemption
    does what it claims.
    Leg C: a document with no bounded section at all is swept whole -- a summary cannot dodge the
    sweep by simply omitting the heading.
    """
    pairing = "D4-15 is being re-presented here for a fresh ruling."

    outside_doc = (
        "# Synthetic summary\n\n"
        f"{pairing}\n\n"
        f"{SUMMARY_PRIOR_JUDGEMENTS_HEADING}\n\nNothing to declare.\n\n"
        "## Later section\n\nUnrelated.\n"
    )
    swept = _summary_text_outside_the_prior_judgements_section(outside_doc)
    assert _pairs_identifier_with_a_needle(swept, "D4-15"), (
        "leg A: the sweep no longer fires outside the bounded section -- the exclusion is vacuous"
    )

    inside_doc = (
        "# Synthetic summary\n\n"
        "An ordinary sentence with no identifier in it.\n\n"
        f"{SUMMARY_PRIOR_JUDGEMENTS_HEADING}\n\n{pairing}\n\n"
        "## Later section\n\nUnrelated.\n"
    )
    swept_inside = _summary_text_outside_the_prior_judgements_section(inside_doc)
    assert not _pairs_identifier_with_a_needle(swept_inside, "D4-15"), (
        "leg B: the bounded section was not excluded from the sweep"
    )

    headingless_doc = f"# Synthetic summary\n\n{pairing}\n\n## Later section\n\nUnrelated.\n"
    swept_headingless = _summary_text_outside_the_prior_judgements_section(headingless_doc)
    assert _pairs_identifier_with_a_needle(swept_headingless, "D4-15"), (
        "leg C: a summary with no bounded section must be swept whole"
    )


def test_the_re_presentation_needles_each_fire() -> None:
    """The proof-not-assertion control every needle must pass, driven against a synthetic sentence
    built here, in the test body, in both directions: it fires when the needle is paired with an
    identifier, and does not fire when the identifier appears alone in a citation. A needle added
    without a sentence proving it fires turns this red.
    """
    for needle in RE_PRESENTATION_NEEDLES:
        paired = f"D4-15 was {needle} synthetically, purely to prove this needle can fire."
        hits = _pairs_identifier_with_a_needle(paired, "D4-15")
        assert needle in hits, f"needle {needle!r} did not fire when paired with an identifier"

    alone = (
        "D4-15 is cited here as a closed judgement, decided at a prior gate, with nothing else "
        "said about it in this synthetic sentence."
    )
    hits_alone = _pairs_identifier_with_a_needle(alone, "D4-15")
    assert hits_alone == (), (
        f"a needle fired against an identifier appearing alone in a citation: {hits_alone}"
    )


# ---------------------------------------------------------------------------------------------
# Leg 4 (D9-13/D9-14, T-9-f/T-9-r/T-9-v/T-9-w): the four-state certification-record gate over
# Phase 9's own checkpoint SUMMARY, copied and scoped from
# `tests/test_d8_closure_checkpoint_d4_15.py` in its most-corrected form (Phase 6's, carrying
# Phase 4's CR-06 loop-skip fix and Phase 6's own CR-01/CR-02/CR-03 fixes). Unlike legs 1-3 above,
# which police the recommendation document, this leg polices `09-07-SUMMARY.md` itself -- the
# record of whatever the developer actually said, or did not say, at Task 2's blocking checkpoint.
# See this module's own top docstring for the full lineage this leg carries.
# ---------------------------------------------------------------------------------------------

PHASE_DIR = PHASE_NINE_DIR

# The marker as it appears in a task's own opening tag, e.g.
# `<task type="checkpoint:human-verify" gate="blocking">` -- deliberately tighter than the shipped
# `tests/test_d8_closure_checkpoint_d4_15.py::_checkpoint_plans` precedent, which treats any
# document containing the bare substring `checkpoint:human-verify` as a checkpoint plan. In this
# phase the marker is discussed in prose in more than one document (this very module's own
# docstring above, `09-CONTEXT.md`, `09-PATTERNS.md`, `CLAUDE.md`), so the bare-substring form would
# over-detect. `test_the_checkpoint_plan_detector_ignores_a_prose_mention_and_finds_the_real_plan`
# proves the tightening fires in both directions.
CHECKPOINT_TASK_OPENING_TAG_MARKER = 'type="checkpoint:human-verify"'

RULING_HEADING = (
    "## Checkpoint — Phase 9 portfolio certification (blocking human ruling on the prepared, "
    "non-binding recommendation)"
)
VERBATIM_MARKER = "DEVELOPER RESPONSE (VERBATIM):"
NOT_PERFORMED_MARKER = "RULING NOT PERFORMED"
PARTIAL_MARKER = "PARTIAL RULING"

# WR-06's eleven-word needle list, copied verbatim from `tests/test_d8_closure_checkpoint_d4_15.py`
# -- the repository-wide convention, not a phase-specific choice. The bare `rul` stem is
# deliberately excluded: it matches the genuine decline phrasing "rather than rule on the
# substance" both Phase 6's and Phase 7's real declines use, so a gate keyed on it would fire on the
# honest record. `ruled` is the narrowest form that still catches Phase 1's real fabricated-ruling
# text ("Point 8 -- **RULED** 2026-08-28 by the developer").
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
    """Every `*-PLAN.md` under `PHASE_DIR` whose text contains a task's opening tag carrying
    `CHECKPOINT_TASK_OPENING_TAG_MARKER`, sorted. Derived from the directory, never hard-coded to a
    single plan number, exactly as the D4-15/D5-13 precedent's `_checkpoint_plans` is.
    """
    return sorted(
        path
        for path in PHASE_DIR.glob("*-PLAN.md")
        if CHECKPOINT_TASK_OPENING_TAG_MARKER in path.read_text(encoding="utf-8")
    )


def _ruling_section(text: str) -> str | None:
    """`RULING_HEADING`'s own section of `text`, bounded at the next level-two heading, or `None`
    if the heading is absent (CR-01) -- copied verbatim in structure from
    `tests/test_d8_closure_checkpoint_d4_15.py::_ruling_section`. Phase 9 has only one checkpoint
    judgement, so no sibling section collision is live today, but the bounding is still required
    protection against any later `## ` section added to the same SUMMARY.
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
    substring somewhere in it (CR-02). Deliberately applied to `VERBATIM_MARKER` only, never to
    `NOT_PERFORMED_MARKER` -- the asymmetry from the D4-15 precedent this copies: anchoring is safe
    in the direction that makes a *ruling* harder to assert, unsafe in the direction that makes a
    *decline* harder to assert.
    """
    return any(line.strip().startswith(marker) for line in section.splitlines())


def _has_nonempty_line_after(section: str, marker: str) -> bool:
    """Whether at least one non-blank line follows `marker`'s first occurrence in `section`,
    scoped to the marker's own paragraph (CR-03) -- stops at the next Markdown heading, so an
    unrelated later section's non-blank line can never satisfy "the developer wrote something
    after the marker."
    """
    remainder = section[section.index(marker) + len(marker) :]
    for line in remainder.splitlines():
        if line.lstrip().startswith("#"):
            break
        if line.strip():
            return True
    return False


def _summary_state(text: str) -> str:
    """Classify a SUMMARY's ruling section into one of four machine-distinguishable states.

    - `"RULED"`: the section contains `VERBATIM_MARKER` followed by at least one non-empty line,
      and does not contain `NOT_PERFORMED_MARKER`.
    - `"NOT PERFORMED"`: the section contains `NOT_PERFORMED_MARKER` followed by at least one
      non-empty line (the reason), and does not contain `VERBATIM_MARKER`.
    - `"PARTIAL"`: the section contains both markers **and** `PARTIAL_MARKER`.
    - `"DEFECT"`: the heading is absent; the heading is present but neither marker follows it;
      both markers are present without `PARTIAL_MARKER`; or a marker is present with no non-empty
      line following it.
    """
    section = _ruling_section(text)
    if section is None:
        return "DEFECT"

    has_verbatim = _marker_line_present(section, VERBATIM_MARKER)  # CR-02: own line, not substring
    has_not_performed = NOT_PERFORMED_MARKER in section

    if has_verbatim and has_not_performed:
        return "PARTIAL" if PARTIAL_MARKER in section else "DEFECT"
    if has_verbatim:
        return "RULED" if _has_nonempty_line_after(section, VERBATIM_MARKER) else "DEFECT"
    if has_not_performed:
        return (
            "NOT PERFORMED" if _has_nonempty_line_after(section, NOT_PERFORMED_MARKER) else "DEFECT"
        )
    return "DEFECT"


def _claims_ruling_without_verbatim_marker(text: str) -> bool:
    """Whether `text`'s ruling section asserts approval in prose without `VERBATIM_MARKER`.
    Targets the exact Phase 1 shape recorded in `01-06-SUMMARY.md:106-141`.
    """
    section = _ruling_section(text)
    if section is None:
        return False
    lower = section.lower()
    if not any(word in lower for word in _APPROVAL_ASSERTION_WORDS):
        return False
    return not _marker_line_present(section, VERBATIM_MARKER)  # CR-02


# ---- The checkpoint gate itself cannot be deleted without this file noticing -------------------


def test_phase_contains_at_least_one_checkpoint_plan() -> None:
    """Non-vacuity for this entire leg. Without this assertion, deleting the checkpoint task from
    every plan in the phase would make the main gate below pass by iterating nothing.
    """
    plans = _checkpoint_plans()
    assert plans != [], "no checkpoint:human-verify plan found under PHASE_DIR"
    assert any(path.name == "09-07-PLAN.md" for path in plans), (
        f"expected 09-07-PLAN.md among the derived checkpoint plans, found: "
        f"{[p.name for p in plans]}"
    )


def test_the_checkpoint_plan_detector_ignores_a_prose_mention_and_finds_the_real_plan(
    tmp_path, monkeypatch
) -> None:
    """The documented tightening to the task-opening-tag form, proved in both directions over
    synthetic plans built in `tmp_path`, plus a check that the real `09-07-PLAN.md` is among the
    phase's own detected set (checked before `PHASE_DIR` is monkeypatched away).
    """
    real_detected = _checkpoint_plans()
    assert any(path.name == "09-07-PLAN.md" for path in real_detected), (
        f"expected 09-07-PLAN.md among the derived checkpoint plans, found: "
        f"{[p.name for p in real_detected]}"
    )

    prose_only = tmp_path / "09-01-PLAN.md"
    prose_only.write_text(
        "This plan's Task 2 describes a checkpoint:human-verify gate in prose, discussing why it "
        "is required, but this synthetic document carries no task's own opening tag naming it.\n",
        encoding="utf-8",
    )

    real_shape = tmp_path / "09-02-PLAN.md"
    real_shape.write_text(
        f'<task {CHECKPOINT_TASK_OPENING_TAG_MARKER} gate="blocking">\n'
        "  <name>Synthetic checkpoint task</name>\n"
        "</task>\n",
        encoding="utf-8",
    )

    self_module = sys.modules[__name__]
    monkeypatch.setattr(self_module, "PHASE_DIR", tmp_path)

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


# ---- CR-06 regression: `pytest.skip` inside the loop must never suppress a later plan ----------


def test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary(
    tmp_path, monkeypatch
) -> None:
    """CR-06, retargeted to Phase 9's own constants. `pytest.skip` raised inside a `for` loop
    aborts the *entire test*, not just the current iteration, so a `pytest.skip` on the first
    checkpoint plan lacking a SUMMARY would otherwise suppress every later plan's DEFECT check and
    every non-vacuity control that follows it -- see
    `tests/test_d8_closure_checkpoint_d4_15.py::test_a_defect_in_a_later_plan_is_caught_even_when_
    an_earlier_plan_has_no_summary` for the full rationale this copies unchanged in structure.

    Constructs two synthetic checkpoint plans under `tmp_path`, sorted so the SUMMARY-less one is
    checked first: `09-01-PLAN.md` (no sibling SUMMARY at all) and `09-02-PLAN.md` (a SUMMARY in
    the DEFECT state -- the heading present, neither marker following it). The gate must still fail
    on `09-02-SUMMARY.md`'s DEFECT state; it must not silently skip past it.
    """
    plan_a = tmp_path / "09-01-PLAN.md"
    plan_a.write_text(
        f'<task {CHECKPOINT_TASK_OPENING_TAG_MARKER} gate="blocking"></task>\n', encoding="utf-8"
    )
    # plan_a has NO matching SUMMARY -- pre-fix, `pytest.skip` fires here and aborts the entire
    # test before plan_b, or any of the seven controls below, is ever reached.

    plan_b = tmp_path / "09-02-PLAN.md"
    plan_b.write_text(
        f'<task {CHECKPOINT_TASK_OPENING_TAG_MARKER} gate="blocking"></task>\n', encoding="utf-8"
    )
    (tmp_path / "09-02-SUMMARY.md").write_text(
        f"{RULING_HEADING}\n\nlooks correct to me\n", encoding="utf-8"
    )  # DEFECT: heading present, neither marker follows it.

    self_module = sys.modules[__name__]
    monkeypatch.setattr(self_module, "PHASE_DIR", tmp_path)

    calls: list[str] = []
    original_summary_state = self_module._summary_state

    def _spy(text: str) -> str:
        calls.append(text)
        return original_summary_state(text)

    monkeypatch.setattr(self_module, "_summary_state", _spy)

    raised: BaseException | None = None
    try:
        test_every_phase_nine_checkpoint_summary_is_in_a_permissible_state()
    except BaseException as exc:  # noqa: BLE001 -- must observe pytest's own Skipped type too
        raised = exc

    assert raised is not None, "expected the DEFECT in 09-02-SUMMARY.md to stop the gate"
    assert isinstance(raised, AssertionError), (
        f"the gate must fail with an AssertionError naming the DEFECT plan, not "
        f"{type(raised).__name__} ({raised!r}) -- a pytest.skip anywhere in the loop silently "
        "suppresses checking of every later plan and every non-vacuity control"
    )
    assert "09-02-SUMMARY.md" in str(raised)
    assert calls, (
        "09-02-SUMMARY.md's DEFECT state was never classified -- the earlier plan's absent "
        "SUMMARY suppressed it"
    )


# ---- The gate's own gate runs on every invocation -----------------------------------------------


def test_every_phase_nine_checkpoint_summary_is_in_a_permissible_state() -> None:
    """D9-13's continuous four-state gate, running on every `pytest` invocation of this suite per
    D3-29, so a SUMMARY drifting into the `"DEFECT"` state cannot go unnoticed between reporting
    runs.

    For each plan `_checkpoint_plans()` derives, the sibling `*-SUMMARY.md` is located. If it does
    not yet exist, the plan has not executed; its name is collected into `unexecuted` rather than
    immediately calling `pytest.skip` (CR-06) -- see the regression test above. Every remaining
    plan is still classified, every DEFECT is asserted against unconditionally, and the seven
    non-vacuity controls below always run; only once all of that is done does an absent SUMMARY
    produce a skip -- and only a skip that never masked a real defect elsewhere.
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
            missing = []
            if VERBATIM_MARKER not in text:
                missing.append(VERBATIM_MARKER)
            if NOT_PERFORMED_MARKER not in text:
                missing.append(NOT_PERFORMED_MARKER)
            defects.append(f"{summary_path.name} (missing/malformed marker(s): {missing})")
    assert defects == [], (
        f"SUMMARY(s) in state DEFECT: {defects} -- a SUMMARY carrying a checkpoint:human-verify "
        f"task must record either '{VERBATIM_MARKER}' with a response, or "
        f"'{NOT_PERFORMED_MARKER}' with a reason"
    )

    # Non-vacuity, mandatory: all four states proved against the classifier directly, so it is
    # proved rather than assumed. Seven controls -- one per state, plus the four ways DEFECT
    # arises.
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

    # Only now -- after every plan has been classified and every non-vacuity control has run --
    # does an absent SUMMARY produce a skip (CR-06). Last, never first: this skip can never have
    # masked a DEFECT elsewhere, because every DEFECT was already asserted against above.
    if unexecuted:
        pytest.skip(f"unexecuted checkpoint plan(s), no SUMMARY yet: {unexecuted}")


# ---- An approval asserted in agent prose, with no structure to distinguish it -------------------


def test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker() -> None:
    """Sweeps **every** `*-SUMMARY.md` in `PHASE_DIR`, not only the checkpoint plans', for the
    exact Phase 1 shape recorded in `01-06-SUMMARY.md:106-141`: an approval asserted in
    agent-authored prose, with none of the structure that distinguishes a recorded response from
    an invented one.
    """
    offenders = [
        path.name
        for path in sorted(PHASE_DIR.glob("*-SUMMARY.md"))
        if _claims_ruling_without_verbatim_marker(path.read_text(encoding="utf-8"))
    ]
    assert offenders == [], (
        f"SUMMARY(s) claim a ruling in the checkpoint section without {VERBATIM_MARKER!r}: "
        f"{offenders}"
    )

    # Non-vacuity, mandatory: a synthetic bare-'approved' offender, no verbatim marker, and the
    # mirror control with the marker present -- proving both directions.
    synthetic_offender = f"{RULING_HEADING}\n\napproved\n"
    assert _claims_ruling_without_verbatim_marker(synthetic_offender) is True

    synthetic_with_marker = f"{RULING_HEADING}\n\napproved\n\n{VERBATIM_MARKER}\napproved\n"
    assert _claims_ruling_without_verbatim_marker(synthetic_with_marker) is False

    # CR-02: a sentence *about* the marker is not the marker.
    prose_about_the_marker = (
        f"{RULING_HEADING}\n\n"
        f"The developer approved this judgement at the checkpoint. No `{VERBATIM_MARKER}` line "
        "was ever recorded for it.\n"
    )
    assert _claims_ruling_without_verbatim_marker(prose_about_the_marker) is True, (
        "an approval asserted in agent prose escaped the sweep because the same paragraph "
        "mentioned the verbatim marker in a sentence denying any response was recorded"
    )
    assert _summary_state(prose_about_the_marker) == "DEFECT", (
        "prose mentioning the verbatim marker mid-sentence was read as a recorded ruling"
    )


def test_the_approval_needles_each_fire() -> None:
    """WR-06's proof, not its assertion. Every needle in `_APPROVAL_ASSERTION_WORDS` is driven
    through `_claims_ruling_without_verbatim_marker` in a realistic sentence, so widening the set
    is demonstrated to have widened detection rather than merely claimed to.

    The mirror half matters as much: a genuine *decline* must not be swept up as a fabricated
    approval -- driven here against the same decline phrasing `06-07-SUMMARY.md`'s two real
    declines use, "rather than rule on the substance", pinning the exclusion of the bare `rul` stem.
    """
    sentences = {
        "approv": "The developer approves this scope judgement.",
        "ruled": "Point 8 — **RULED** 2026-08-28 by the developer.",
        "ruling given": "A ruling given at the checkpoint settles this.",
        "ruling was given": "The ruling was given verbally at the gate.",
        "developer confirmed": "The developer confirmed the scope is acceptable.",
        "sign-off": "Developer sign-off obtained for the portfolio certification.",
        "signed off": "The developer signed off on the recommendation.",
        "sign off": "The developer did sign off on this at the checkpoint.",
        "concur": "The developer concurs with the recommendation.",
        "accepted": "The recommendation was accepted by the developer.",
        "no objection": "The developer raised no objection to the recommendation.",
    }
    assert set(sentences) == set(_APPROVAL_ASSERTION_WORDS), (
        "a needle was added to or removed from _APPROVAL_ASSERTION_WORDS without a sentence "
        f"proving it fires: {sorted(set(_APPROVAL_ASSERTION_WORDS) ^ set(sentences))}"
    )

    for needle, sentence in sentences.items():
        text = f"{RULING_HEADING}\n\n{sentence}\n"
        assert _claims_ruling_without_verbatim_marker(text) is True, (
            f"needle {needle!r} is in _APPROVAL_ASSERTION_WORDS but the sweep did not fire on "
            f"{sentence!r} -- the widening is asserted, not enforced"
        )
        # ...and the mirror: the same sentence with a real recorded response is not an offender.
        with_marker = f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\n{sentence}\n"
        assert _claims_ruling_without_verbatim_marker(with_marker) is False, (
            f"needle {needle!r} fired even with a properly recorded verbatim response"
        )

    # The decline phrasing both genuine Phase 6/7 checkpoints use must never be an offender.
    genuine_decline = (
        f"{RULING_HEADING}\n\n{NOT_PERFORMED_MARKER}\n\nThe developer was presented with the "
        "prepared, non-binding recommendation and explicitly chose to leave this checkpoint "
        "unperformed rather than rule on the substance.\n"
    )
    assert _claims_ruling_without_verbatim_marker(genuine_decline) is False, (
        "a genuine RULING NOT PERFORMED decline was reported as a fabricated approval -- the "
        "needle set has been widened past the point where it distinguishes the two"
    )
    assert _summary_state(genuine_decline) == "NOT PERFORMED"
