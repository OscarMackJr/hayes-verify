"""D9-15's anti-fabrication leg, T-9-t's section-1 attribution gate, and D9-16's closed-judgement
citation gate over `09-CERTIFICATION-RECOMMENDATION.md`.

**This is a governance-record gate.** It imports no `hayes_verify` module and reads only
`.planning/` documents as plain text -- exactly as `tests/test_d8_closure_checkpoint_d4_15.py`
does. It proves three separate properties about the Phase 9 portfolio certification recommendation:

1. Outside its one bounded citation of three already-closed judgements, the document records no
   ruling of its own (T-9-e) -- the anti-fabrication half copied, in shape, from
   `tests/test_stream_phase_governance.py`'s own anchor-recommendation gate (T-7-16), which itself
   copied `tests/test_aa4_suite_lint.py::_assemble_directive`'s fragment-assembly technique.
2. Every row of the document's section 1 names the bound command it was measured with (T-9-t) --
   the enforcing check the document itself does not carry.
3. The three terminally-closed judgements (D4-15, D5-13, D7-02) are cited as closed, never
   re-presented, and the reason D4-15 does not recur is stated in substance (D9-16, T-9-q).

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

from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
PHASE_NINE_DIR = REPO_ROOT / ".planning" / "phases" / "09-coverage-matrix-portfolio-certification-gate"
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
        f"## 4. Next section\n\nA synthetic sentence stating the outcome was {token} historically.\n"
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
        window = lowered[max(0, idx - _PAIRING_WINDOW_CHARS) : idx + len(identifier) + _PAIRING_WINDOW_CHARS]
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
