"""CERTIFY-02/CERTIFY-03: the DEMO-1B closing review gate's unruled skeleton record, its item
grammar, its mechanical disposition derivation, and the certifying measurement's internal
consistency.

**What this file proves, and what it cannot prove.** `27-CHECKPOINT-DEMO1B-GATE.md` is a skeleton:
every item reads `NOT YET ASKED` / `NOT YET RULED`, written by an executor that rules on nothing.
This module proves the skeleton's *shape*: every item named exactly once, in order, including one
`UNFIXED-<failure_id>` item per certifying-suite failure the certification itself marks
`UNFIXED_WITHIN_RULES` (derived, never hard-coded, D27-10); every item's ruling section unruled or,
in an in-memory variant only, correctly shaped; the Phase 21 parser (`ruling_record_problems`)
reading every item as `RULING_SECTION_NOT_YET_RULED`; no option label carrying a recommendation;
every header at most twelve characters; the PROFILE labels' counts matching the approved profile's
own measured control counts; and the mechanical derivation (`derive_dispositions`) never reading an
unruled item as anything but `NOT YET RULED`, and marking an adopted authorization without a named
target tuple `INCOMPLETE` (D27-09). None of this proves a future ruling is *authentic* -- no test
can. Authenticity is what the human checkpoint itself is for (CLAUDE.md Section Human checkpoints);
this module only proves the record's *shape* is honest about which items have been ruled on and
which have not, both before and after a ruling.

**This module never writes the record.** Every tampered or fully-ruled variant below is built in
memory (either from the committed text or from a hand-built synthetic record) and discarded.

**Why `ruling_record_problems` is imported at module level.** It is
`hayes_verify.demo1a_profile_consumption_gate`'s own Phase 21 gate, reused rather than
reimplemented; an absent or broken gate is a collection error for this whole file, never a silent
pass.

**Task 2's half** checks CERTIFY-03's written record, `DEMO_1A_CERTIFYING_MEASUREMENT.json`, for
internal honesty: every certifying-suite failure attributed, the v3.0 bar computed from the
record's own counts, a timeout rerun (if any) recorded beside -- never instead of -- the full run,
the fresh replay reproducing all three goldens, and every test file modified since the phase start
named with a non-empty statement. `_measurement_problems` is the one pure helper these checks
share; it never mutates anything, though it does its own read-only git reads (T-1-11: no verb
beyond `diff --name-status`/`log`, no write, no lock).

Reproduction (never an unbound interpreter invocation, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_certification_gate_record.py
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Final

from test_demo1a_certification import EXPECTED_GROUP_PATHS, _git_blob
from test_demo1a_certification_replay import CERTIFICATION_REPLAY_SCENARIOS

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_approval_gate as gate
from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    ruling_record_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "27-certification-the-closing-review-gate"
)
RECORD_PATH: Final[Path] = _PHASE_DIR / "27-CHECKPOINT-DEMO1B-GATE.md"
PACKET_PATH: Final[Path] = _PHASE_DIR / "27-REVIEW-PACKET.md"
CERTIFICATION_JSON_PATH: Final[Path] = REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_CERTIFICATION.json"
MEASUREMENT_JSON_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_CERTIFYING_MEASUREMENT.json"
)

# 27-04-PLAN.md's own start-revision pin, redeclared here rather than imported: a data constant,
# not behaviour, following the same convention `test_demo1a_phase27_governance.py` and
# `demo1a_profile_ancestry.py`'s supersession module each already use for their own copy.
PHASE_TWENTY_SEVEN_START_REVISION: Final[str] = "860f6aa110f29e8e9708e8e5254e448681afd792"

# Design decision 1 (27-07-PLAN.md): the twelve pinned items, their headers, titles and offered
# option labels, in the order the checkpoint asks them. The thirteenth-and-beyond items -- one
# `UNFIXED-<failure_id>` per certifying-suite failure the certification marks
# `UNFIXED_WITHIN_RULES` -- are derived by `unfixed_item_ids`, never hard-coded (D27-10).
FIXED_ITEM_IDS: Final[tuple[str, ...]] = (
    "CERT",
    "TARGET",
    "SHA",
    "OWNER",
    "PROFILE",
    "CLASSES",
    "AUTHZ",
    "SCOPE",
    "P23-5",
    "P23-6A",
    "P23-6B",
    "P23-7",
)

ITEM_HEADERS: Final[dict[str, str]] = {
    "CERT": "Cert package",
    "TARGET": "Target repo",
    "SHA": "Commit SHA",
    "OWNER": "Owner OK",
    "PROFILE": "Profile",
    "CLASSES": "Evidence cls",
    "AUTHZ": "Single-use",
    "SCOPE": "Scope amend",
    "P23-5": "EMS requests",
    "P23-6A": "Origin rows",
    "P23-6B": "EMS pin rec",
    "P23-7": "High risks",
}

ITEM_TITLES: Final[dict[str, str]] = {
    "CERT": "Acceptance of the DEMO-1A certification package",
    "TARGET": "DEMO-1B target repository",
    "SHA": "DEMO-1B exact commit SHA",
    "OWNER": "Evidence of the target owner's approval",
    "PROFILE": "DEMO-1B supported-control profile",
    "CLASSES": "DEMO-1B evidence-source classes",
    "AUTHZ": "Single-use authorization (agent draft)",
    "SCOPE": "CLAUDE.md Scope amendment (agent draft)",
    "P23-5": "Phase 23 open item 5: the EMS authority request register",
    "P23-6A": "Phase 23 open item 6: drawing on origin/main rows",
    "P23-6B": "Phase 23 open item 6: retiring RECORDED_EMS_PIN",
    "P23-7": "Phase 23 open item 7: risk acceptances rated high or above",
}

OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "CERT": ("Accept as build record", "Reject"),
    "TARGET": ("Leave unnamed for now", "Type it via Other"),
    "SHA": ("Leave unnamed for now", "Type it via Other"),
    "OWNER": ("Leave unnamed for now", "Type it via Other"),
    "PROFILE": ("Full profile: 21 controls", "Repo + platform: 17", "Repository only: 15"),
    "CLASSES": ("All six classes", "Repository + platform", "Repository only"),
    "AUTHZ": ("Adopt as drafted", "Adopt with edits", "Not adopt now"),
    "SCOPE": ("Adopt as drafted", "Adopt with edits", "Not adopt now"),
    "P23-5": ("Do not send now", "Send: recipient in Other"),
    "P23-6A": ("None may be drawn on", "Ask per row when needed"),
    "P23-6B": ("Keep RECORDED_EMS_PIN", "Retire for one pin record"),
    "P23-7": ("Accept as listed", "Reject as listed"),
}

# The two options every derived `UNFIXED-<failure_id>` item offers (design decision 1).
UNFIXED_OPTIONS: Final[tuple[str, ...]] = ("Carry open as disclosed", "Authorize a v4.1 fix")

# D27-07: these four items are marked in the packet as not a DEMO-1B precondition, so that ruling
# on one says nothing about another.
NOT_A_DEMO1B_PRECONDITION_ITEMS: Final[tuple[str, ...]] = ("P23-5", "P23-6A", "P23-6B", "P23-7")

# The three items whose selections together name the DEMO-1B target tuple AUTHZ binds (D27-09).
_TARGET_TUPLE_ITEMS: Final[tuple[str, ...]] = ("TARGET", "SHA", "OWNER")

# Grammar, copied from Phase 23's own record parser (`demo1a_profile_approval_gate`, the
# `_SELECTION_PATTERN` module attribute).
_SELECTION_PATTERN: Final[str] = r'^\*\*Option selected \(verbatim\):\*\* "(.+)"$'
_OPTION_LINE_RE: Final[re.Pattern[str]] = re.compile(_SELECTION_PATTERN, re.MULTILINE)
_NOTES_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r'^\*\*Free-text notes \(verbatim\):\*\* ("(?:[^"]*)"|none)$', re.MULTILINE
)
_PROVENANCE_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Provenance:\*\* .*AskUserQuestion.*$", re.MULTILINE
)
_ITEM_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (\S+) — ", re.MULTILINE)
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{2,4} Developer Ruling[ \t]*$")
_ANY_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{1,6} ")

# The synthetic label every in-memory fully-ruled variant carries. Not a label any item offers, so
# no text this module builds can be mistaken for a real ruling by a reader or a text search.
SYNTHETIC_OPTION: Final[str] = "SYNTHETIC-OPTION"

# A pytest `-q` summary line's own counts, e.g. "3 failed, 3980 passed, 1 skipped in 4063.47s
# (1:07:43)". `skipped` is optional -- a wholly-green run's line carries no such clause.
_SUMMARY_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"(\d+) failed, (\d+) passed(?:, (\d+) skipped)? in"
)


# ---------------------------------------------------------------------------------------------
# Readers
# ---------------------------------------------------------------------------------------------


def _read_record() -> str:
    return RECORD_PATH.read_text(encoding="utf-8")


def _certification() -> dict:
    return json.loads(CERTIFICATION_JSON_PATH.read_bytes().decode("utf-8"))


def _measurement() -> dict:
    return json.loads(MEASUREMENT_JSON_PATH.read_bytes().decode("utf-8"))


# ---------------------------------------------------------------------------------------------
# The item set, the grammar, the derivation
# ---------------------------------------------------------------------------------------------


def unfixed_item_ids(certification: dict) -> tuple[str, ...]:
    """Pure: one `UNFIXED-<failure_id>` per `close_run_failures` entry whose disposition is
    `UNFIXED_WITHIN_RULES`, in record order (D27-10). Never a count typed into this file."""
    return tuple(
        f"UNFIXED-{failure['failure_id']}"
        for failure in certification["close_run_failures"]
        if failure["disposition"] == "UNFIXED_WITHIN_RULES"
    )


def all_item_ids(certification: dict) -> tuple[str, ...]:
    """Pure: the pinned twelve items followed by the derived unfixed-failure items."""
    return FIXED_ITEM_IDS + unfixed_item_ids(certification)


def _unfixed_failure_id(item_id: str) -> str:
    return item_id[len("UNFIXED-") :]


def offered_options(item_id: str) -> tuple[str, ...]:
    """Pure: `item_id`'s offered option labels, in order."""
    if item_id.startswith("UNFIXED-"):
        return UNFIXED_OPTIONS
    return OFFERED_OPTIONS[item_id]


def item_header(item_id: str) -> str:
    """Pure: `item_id`'s pinned header (<=12 chars), or, for a derived unfixed-failure item,
    `"Open " + <failure id without its "DI-" prefix>` (design decision 1)."""
    if item_id.startswith("UNFIXED-"):
        failure_id = _unfixed_failure_id(item_id)
        return f"Open {failure_id.removeprefix('DI-')}"
    return ITEM_HEADERS[item_id]


def item_title(item_id: str) -> str:
    """Pure: `item_id`'s pinned title, or, for a derived unfixed-failure item, the fixed sentence
    naming the failure id verbatim (design decision 1)."""
    if item_id.startswith("UNFIXED-"):
        failure_id = _unfixed_failure_id(item_id)
        return f"Certifying-suite failure {failure_id} not fixable within the rules"
    return ITEM_TITLES[item_id]


def _item_sections(text: str) -> dict[str, str]:
    """Pure: each item's `### Developer Ruling` body, keyed by item id -- mirrors
    `ruling_record_problems`'s own line-based walk (normalise line endings, find headings, a body
    runs to the next heading of any level or the end of the text), but scoped per checkpoint item.
    An item whose `## <id> -- ...` heading appears more than once, or not at all, contributes no
    entry. Not filtered by any fixed id set: whatever heading the text carries is read, so this
    same function serves the committed record and any in-memory item subset a test builds."""
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalised.split("\n")

    starts: dict[str, list[int]] = {}
    for index, line in enumerate(lines):
        match = _ITEM_HEADING_RE.match(line)
        if match:
            starts.setdefault(match.group(1), []).append(index)

    sections: dict[str, str] = {}
    for item_id, indexes in starts.items():
        if len(indexes) != 1:
            continue
        start = indexes[0]
        end = next(
            (index for index in range(start + 1, len(lines)) if lines[index].startswith("## ")),
            len(lines),
        )
        item_lines = lines[start:end]

        ruling_start = next(
            (offset for offset, line in enumerate(item_lines) if _RULING_HEADING_RE.match(line)),
            None,
        )
        if ruling_start is None:
            continue
        ruling_end = next(
            (
                offset
                for offset in range(ruling_start + 1, len(item_lines))
                if _ANY_HEADING_RE.match(item_lines[offset])
            ),
            len(item_lines),
        )
        sections[item_id] = "\n".join(item_lines[ruling_start + 1 : ruling_end]).strip("\n")

    return sections


def ruled_selection(text: str) -> dict[str, str | None]:
    """Pure: each item found in `text`'s own verbatim selected label, or `None` for an item whose
    body is exactly `NOT_YET_RULED_SENTINEL`, missing, or carrying other than exactly one quoted
    selection line."""
    sections = _item_sections(text)
    selected: dict[str, str | None] = {}
    for item_id, body in sections.items():
        if body.strip() == NOT_YET_RULED_SENTINEL:
            selected[item_id] = None
            continue
        found = _OPTION_LINE_RE.findall(body)
        selected[item_id] = found[0] if len(found) == 1 else None
    return selected


def ruled_notes(text: str) -> dict[str, str | None]:
    """Pure: each item found in `text`'s own verbatim free-text notes, or `None` for an item whose
    body is unruled, missing, carries other than exactly one notes line, or whose notes line reads
    the literal `none`."""
    sections = _item_sections(text)
    notes: dict[str, str | None] = {}
    for item_id, body in sections.items():
        if body.strip() == NOT_YET_RULED_SENTINEL:
            notes[item_id] = None
            continue
        found = _NOTES_LINE_RE.findall(body)
        if len(found) != 1:
            notes[item_id] = None
            continue
        raw = found[0]
        notes[item_id] = None if raw == "none" else raw[1:-1]
    return notes


def _ruling_body_problems(item_id: str, body: str) -> list[str]:
    """Pure: the shape problems in one already-ruled body. Never called on a body that is exactly
    `NOT_YET_RULED_SENTINEL`: that is the correct unruled state, not a problem."""
    problems: list[str] = []
    if not _OPTION_LINE_RE.search(body):
        problems.append(f"{item_id}: missing a quoted 'Option selected (verbatim)' line")
    if not _NOTES_LINE_RE.search(body):
        problems.append(f"{item_id}: missing a 'Free-text notes (verbatim)' line")
    if not _PROVENANCE_LINE_RE.search(body):
        problems.append(f"{item_id}: missing an AskUserQuestion 'Provenance' line")
    return problems


def _record_shape_problems(text: str, certification: dict) -> list[str]:
    """Pure: every shape problem in `text`, over each of `all_item_ids(certification)`. A missing
    item is always a problem; an exactly-`NOT_YET_RULED_SENTINEL` body contributes none; any other
    body is checked by `_ruling_body_problems`."""
    sections = _item_sections(text)
    problems: list[str] = []
    for item_id in all_item_ids(certification):
        if item_id not in sections:
            problems.append(f"{item_id}: missing item section")
            continue
        body = sections[item_id]
        if body.strip() == NOT_YET_RULED_SENTINEL:
            continue
        problems.extend(_ruling_body_problems(item_id, body))
    return problems


def _synthetic_ruling_body(
    *, option: str = SYNTHETIC_OPTION, provenance_date: str = "2026-01-01"
) -> str:
    """An in-memory, clearly-synthetic post-ruling body in the pinned format. Never written to any
    file."""
    return "\n".join(
        [
            f'**Option selected (verbatim):** "{option}"',
            "**Free-text notes (verbatim):** none",
            (
                "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main "
                f"session on {provenance_date}; not relayed through any subagent."
            ),
        ]
    )


def _synthetic_unruled_section(item_id: str, title: str) -> str:
    """A hand-built, in-memory-only `## <id> -- ...` section in the pinned unruled skeleton
    grammar. Never written anywhere -- used only to build synthetic full records for tests that
    must not depend on the committed record's presence."""
    return "\n".join(
        [
            f"## {item_id} — {title}",
            "",
            f"**Presented in:** 27-REVIEW-PACKET.md § {item_id}",
            "",
            "**Question as asked:** NOT YET ASKED",
            "",
            "**Options offered, in order:** NOT YET ASKED",
            "",
            "### Developer Ruling",
            "",
            NOT_YET_RULED_SENTINEL,
            "",
        ]
    )


def _synthetic_record(certification: dict) -> str:
    """An in-memory-only, fully-unruled record carrying every item of
    `all_item_ids(certification)`, in order, in the pinned skeleton grammar. Never written
    anywhere -- built so a test can exercise the shape checks without depending on the committed
    record's presence."""
    return "\n".join(
        _synthetic_unruled_section(item_id, item_title(item_id))
        for item_id in all_item_ids(certification)
    )


def _synthetic_item_section(item_id: str, title: str, *, selected: str, notes: str | None) -> str:
    """A hand-built, in-memory-only `## <id> -- ...` section carrying one already-ruled body, for
    tests that need a minimal synthetic record rather than the committed one. Never written
    anywhere."""
    notes_line = "none" if notes is None else f'"{notes}"'
    return "\n".join(
        [
            f"## {item_id} — {title}",
            "",
            f"**Presented in:** 27-REVIEW-PACKET.md § {item_id}",
            "",
            "**Question as asked:** NOT YET ASKED",
            "",
            "**Options offered, in order:** NOT YET ASKED",
            "",
            "### Developer Ruling",
            "",
            f'**Option selected (verbatim):** "{selected}"',
            f"**Free-text notes (verbatim):** {notes_line}",
            (
                "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main "
                "session on 2026-01-01; not relayed through any subagent."
            ),
            "",
        ]
    )


def _ruled_variant(
    text: str,
    certification: dict,
    *,
    unrule: frozenset[str] = frozenset(),
    options: dict[str, str] | None = None,
) -> str:
    """An in-memory copy of `text` with every pinned item's ruling body **rewritten**: to
    `NOT_YET_RULED_SENTINEL` for items named in `unrule`, and otherwise to
    `_synthetic_ruling_body(option=...)` -- `options[item_id]` where given, `SYNTHETIC_OPTION`
    elsewhere. Never leaves this process."""
    labels = dict(options or {})
    ids = set(all_item_ids(certification))
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalised.split("\n")

    starts: dict[str, int] = {}
    for index, line in enumerate(lines):
        match = _ITEM_HEADING_RE.match(line)
        if match and match.group(1) in ids:
            starts[match.group(1)] = index

    item_starts = sorted(starts.items(), key=lambda pair: pair[1])
    out: list[str] = list(lines)
    for position in reversed(range(len(item_starts))):
        item_id, start = item_starts[position]
        end = item_starts[position + 1][1] if position + 1 < len(item_starts) else len(lines)
        ruling_start = next(
            (offset for offset in range(start, end) if _RULING_HEADING_RE.match(lines[offset])),
            None,
        )
        if ruling_start is None:
            continue
        ruling_end = next(
            (
                offset
                for offset in range(ruling_start + 1, end)
                if _ANY_HEADING_RE.match(lines[offset])
            ),
            end,
        )
        body = (
            NOT_YET_RULED_SENTINEL
            if item_id in unrule
            else _synthetic_ruling_body(option=labels.get(item_id, SYNTHETIC_OPTION))
        )
        out[ruling_start + 1 : ruling_end] = ["", body, ""]
    return "\n".join(out)


def _drop_item_section(text: str, item_id: str) -> str:
    """An in-memory copy of `text` with `item_id`'s whole `## <id> -- ...` section removed."""
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalised.split("\n")
    start = next(
        index
        for index, line in enumerate(lines)
        if (match := _ITEM_HEADING_RE.match(line)) and match.group(1) == item_id
    )
    end = next(
        (index for index in range(start + 1, len(lines)) if lines[index].startswith("## ")),
        len(lines),
    )
    return "\n".join(lines[:start] + lines[end:])


def derive_dispositions(text: str, certification: dict) -> dict[str, str]:
    """Pure: the orchestrator's own mechanical derivation over `text`, one disposition string per
    `all_item_ids(certification)` (design decision 3, `27-07-PLAN.md`). Never infers, and has no
    stop rule (D27-03). An unruled item is always `NOT_YET_RULED_SENTINEL` -- checked first, before
    any item-specific rule, so no later branch can ever read an unruled item as anything else."""
    selections = ruled_selection(text)
    notes = ruled_notes(text)
    result: dict[str, str] = {}
    for item_id in all_item_ids(certification):
        selected = selections.get(item_id)
        if selected is None:
            result[item_id] = NOT_YET_RULED_SENTINEL
            continue
        note = notes.get(item_id)

        if item_id == "CERT":
            result[item_id] = "ACCEPTED" if selected == "Accept as build record" else "REJECTED"
        elif item_id in _TARGET_TUPLE_ITEMS:
            named = selected == "Other" and bool(note and note.strip())
            line = "NAMED" if named else "NOT NAMED"
            if item_id == "SHA":
                stripped_note = (note or "").strip()
                shape_ok = bool(note) and re.fullmatch(r"[0-9a-f]{40}", stripped_note) is not None
                line += "; SHA_SHAPE_MATCH" if shape_ok else "; SHA_SHAPE_MISMATCH"
            result[item_id] = line
        elif item_id in ("AUTHZ", "SCOPE"):
            if selected == "Adopt as drafted":
                base = "ADOPTED AS DRAFTED"
            elif selected == "Adopt with edits":
                base = "ADOPTED WITH EDITS"
            else:
                base = "NOT ADOPTED"
            if item_id == "AUTHZ" and base != "NOT ADOPTED":
                target_named = all(
                    result.get(tuple_item, "").startswith("NAMED")
                    for tuple_item in _TARGET_TUPLE_ITEMS
                )
                if not target_named:
                    base += "; INCOMPLETE: target tuple not named (D27-09)"
            result[item_id] = base
        elif selected == "Other":
            result[item_id] = f"OTHER ({note if note is not None else 'none'})"
        else:
            result[item_id] = f"SELECTED: {selected}"
    return result


# ---------------------------------------------------------------------------------------------
# The twelve tests
# ---------------------------------------------------------------------------------------------


def test_the_record_names_every_item_exactly_once_in_order() -> None:
    certification = _certification()
    text = _read_record()
    found = _ITEM_HEADING_RE.findall(text)
    expected = list(all_item_ids(certification))
    assert found == expected, found
    for item_id in expected:
        heading = f"## {item_id} — {item_title(item_id)}"
        assert text.count(heading + "\n") == 1, item_id


def test_the_record_carries_one_item_per_unfixed_failure_in_the_certification() -> None:
    certification = _certification()
    expected = unfixed_item_ids(certification)
    text = _read_record()
    found = tuple(item for item in _ITEM_HEADING_RE.findall(text) if item.startswith("UNFIXED-"))
    assert found == expected, found

    unfixed_failure_ids = tuple(
        failure["failure_id"]
        for failure in certification["close_run_failures"]
        if failure["disposition"] == "UNFIXED_WITHIN_RULES"
    )
    assert expected == tuple(f"UNFIXED-{failure_id}" for failure_id in unfixed_failure_ids)


def test_every_item_has_exactly_one_developer_ruling_section() -> None:
    certification = _certification()
    text = _read_record()
    sections = _item_sections(text)
    ids = set(all_item_ids(certification))
    assert set(sections) == ids, ids - set(sections)

    total = len(re.findall(r"^#{2,4} Developer Ruling[ \t]*$", text, re.MULTILINE))
    assert total == len(ids)


def test_every_ruling_section_is_unruled_or_carries_verbatim_provenance() -> None:
    """Holds on the committed skeleton -- every body is exactly `NOT_YET_RULED_SENTINEL`, so no
    problem is possible -- and will hold unchanged once the orchestrator writes the rulings. The
    next two tests prove it actually fires on a malformed ruled body, so passing here is not
    vacuous."""
    certification = _certification()
    assert _record_shape_problems(_read_record(), certification) == []


def test_the_record_shape_check_fires_on_a_malformed_ruling() -> None:
    """In-memory variants only -- this test never reads or writes the committed record."""
    certification = _certification()

    body_missing_provenance = (
        '**Option selected (verbatim):** "SYNTHETIC-OPTION"\n'
        "**Free-text notes (verbatim):** none"
    )
    problems = _ruling_body_problems("CERT", body_missing_provenance)
    assert any("Provenance" in problem for problem in problems), problems

    body_unquoted_option = (
        "**Option selected (verbatim):** SYNTHETIC-OPTION\n"
        "**Free-text notes (verbatim):** none\n"
        "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session "
        "on 2026-01-01; not relayed through any subagent."
    )
    problems = _ruling_body_problems("CERT", body_unquoted_option)
    assert any("Option selected" in problem for problem in problems), problems

    synthetic = _synthetic_record(certification)
    missing_item = _drop_item_section(synthetic, "CERT")
    problems = _record_shape_problems(missing_item, certification)
    assert any(problem.startswith("CERT: missing item section") for problem in problems), problems


def test_the_record_shape_check_accepts_a_fully_ruled_variant() -> None:
    """An in-memory-only synthetic record, every body replaced by a synthetic ruled body in the
    pinned post-ruling format. `SYNTHETIC-OPTION` is not a label any item offers, so nothing here
    reads as a real ruling. Never reads or writes the committed record."""
    certification = _certification()
    synthetic = _synthetic_record(certification)
    ruled = _ruled_variant(synthetic, certification)
    assert _record_shape_problems(ruled, certification) == []
    assert ruling_record_problems(ruled) == []
    assert NOT_YET_RULED_SENTINEL not in "\n".join(_item_sections(ruled).values())


def test_the_phase_twenty_one_parser_reads_exactly_the_unruled_items_as_not_yet_ruled() -> None:
    """`ruling_record_problems`, over the committed record, reports one
    `RULING_SECTION_NOT_YET_RULED` per item, in order. On the fully-ruled synthetic copy it reports
    none. With exactly one item reset to unruled, it reports exactly one."""
    certification = _certification()
    text = _read_record()
    ids = all_item_ids(certification)

    problems = ruling_record_problems(text)
    expected = {f"RULING_SECTION_NOT_YET_RULED: {index + 1}" for index in range(len(ids))}
    assert set(problems) == expected
    assert len(problems) == len(ids)
    assert not any(
        problem.startswith(("NO_RULING_SECTION", "RULING_SECTION_EMPTY")) for problem in problems
    )

    fully_ruled = _ruled_variant(text, certification)
    assert ruling_record_problems(fully_ruled) == []

    one_reset = _ruled_variant(text, certification, unrule=frozenset({ids[0]}))
    assert ruling_record_problems(one_reset) == ["RULING_SECTION_NOT_YET_RULED: 1"]


def test_no_option_label_carries_a_recommendation() -> None:
    for options in OFFERED_OPTIONS.values():
        for label in options:
            assert not re.search(r"(?i)recommend", label), label
    for label in UNFIXED_OPTIONS:
        assert not re.search(r"(?i)recommend", label), label


def test_every_header_is_at_most_twelve_characters() -> None:
    certification = _certification()
    for item_id in all_item_ids(certification):
        header = item_header(item_id)
        assert len(header) <= 12, (item_id, header)


def test_the_profile_labels_state_the_measured_counts() -> None:
    """The PROFILE option labels' counts equal the approved profile's own measured control counts
    (27-05's measured figures: 15 repository, 2 platform, 1 each for the other four), so a label
    cannot overstate them."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    profile = gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)
    counts: dict[str, int] = {}
    for control in profile["controls"]:
        classes = control["evidence_source_classes"]
        assert len(classes) == 1, control
        counts[classes[0]] = counts.get(classes[0], 0) + 1

    total = sum(counts.values())
    repository = counts.get("EMS_REPOSITORY_EVIDENCE", 0)
    platform = counts.get("EMS_PLATFORM_EVIDENCE", 0)
    assert total == 21
    assert repository == 15
    assert repository + platform == 17

    full_label, repo_platform_label, repo_only_label = OFFERED_OPTIONS["PROFILE"]
    assert str(total) in full_label, full_label
    assert str(repository + platform) in repo_platform_label, repo_platform_label
    assert str(repository) in repo_only_label, repo_only_label


def test_the_derivation_marks_an_authorization_without_a_named_tuple_incomplete() -> None:
    """Synthetic in-memory texts only -- never the committed record, never written anywhere."""
    certification = _certification()

    unnamed_text = "\n".join(
        [
            _synthetic_item_section(
                "TARGET", ITEM_TITLES["TARGET"], selected="Leave unnamed for now", notes=None
            ),
            _synthetic_item_section(
                "SHA", ITEM_TITLES["SHA"], selected="Leave unnamed for now", notes=None
            ),
            _synthetic_item_section(
                "OWNER", ITEM_TITLES["OWNER"], selected="Leave unnamed for now", notes=None
            ),
            _synthetic_item_section(
                "AUTHZ", ITEM_TITLES["AUTHZ"], selected="Adopt as drafted", notes=None
            ),
        ]
    )
    derived = derive_dispositions(unnamed_text, certification)
    assert "INCOMPLETE" in derived["AUTHZ"], derived["AUTHZ"]

    named_text = "\n".join(
        [
            _synthetic_item_section(
                "TARGET", ITEM_TITLES["TARGET"], selected="Other", notes="example-org/example-repo"
            ),
            _synthetic_item_section("SHA", ITEM_TITLES["SHA"], selected="Other", notes="a" * 40),
            _synthetic_item_section(
                "OWNER", ITEM_TITLES["OWNER"], selected="Other", notes="owner confirmed by email"
            ),
            _synthetic_item_section(
                "AUTHZ", ITEM_TITLES["AUTHZ"], selected="Adopt as drafted", notes=None
            ),
        ]
    )
    derived = derive_dispositions(named_text, certification)
    assert "INCOMPLETE" not in derived["AUTHZ"], derived["AUTHZ"]
    assert derived["AUTHZ"] == "ADOPTED AS DRAFTED"


def test_the_derivation_never_reads_an_unruled_item_as_anything_but_not_yet_ruled() -> None:
    certification = _certification()
    text = _read_record()
    derived = derive_dispositions(text, certification)
    assert set(derived) == set(all_item_ids(certification))
    assert set(derived.values()) == {NOT_YET_RULED_SENTINEL}


# ---------------------------------------------------------------------------------------------
# Task 2: the certifying measurement's internal consistency
# ---------------------------------------------------------------------------------------------


def _parse_summary_counts(summary_line: str) -> tuple[int, int, int]:
    """Pure: `(failed, passed, skipped)` parsed from a pytest `-q` summary line. `skipped` is `0`
    when the line carries no `skipped` clause."""
    match = _SUMMARY_LINE_RE.search(summary_line)
    assert match is not None, summary_line
    failed = int(match.group(1))
    passed = int(match.group(2))
    skipped = int(match.group(3)) if match.group(3) else 0
    return failed, passed, skipped


def _modified_test_paths(start_revision: str, end_revision: str) -> tuple[str, ...]:
    """Read-only git: the sorted `M` (modified) paths under `tests/` between two revisions."""
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "diff",
            "--name-status",
            start_revision,
            end_revision,
            "--",
            "tests",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    modified: list[str] = []
    for line in completed.stdout.splitlines():
        if not line:
            continue
        status, path = line.split("\t", 1)
        if status == "M":
            modified.append(path)
    return tuple(sorted(modified))


def _measurement_problems(measurement: dict, certification: dict) -> list[str]:
    """Pure over its two dict arguments, plus this function's own read-only git reads (never a
    mutation): every internal-consistency problem in `measurement` against `certification` -- an
    unattributed certifying-suite failure, a `FIXED_IN_PHASE_27` node id reappearing as a failure,
    a full-suite count disagreeing with its own summary line, a v3.0-bar boolean disagreeing with
    the counts it is computed from, a `timeout_rerun` recorded without a `DI-26-06-TIMEOUT`
    classification or a positive `full_suite.failed`, or a `tests_modified_since_phase_start` entry
    that is missing, extra, or carries an empty statement. Empty over an honest record."""
    problems: list[str] = []

    close_run_failures = certification["close_run_failures"]
    fixed_node_ids = {
        failure["node_id"]
        for failure in close_run_failures
        if failure["disposition"] == "FIXED_IN_PHASE_27"
    }
    non_fixed_node_ids = {
        failure["node_id"]
        for failure in close_run_failures
        if failure["disposition"] != "FIXED_IN_PHASE_27"
    }

    full_suite = measurement.get("full_suite", {})
    failed_node_ids = full_suite.get("failed_node_ids", [])
    classification = measurement.get("failure_classification", {})

    for node_id in failed_node_ids:
        if node_id in fixed_node_ids:
            problems.append(
                f"{node_id}: a FIXED_IN_PHASE_27 node id appears as a certifying failure"
            )
        code = classification.get(node_id)
        if code is None:
            problems.append(f"{node_id}: not attributed in failure_classification")
            continue
        if code == "DI-26-06-TIMEOUT":
            if not node_id.startswith("tests/test_demo0_terminal_determinism.py::"):
                problems.append(
                    f"{node_id}: classified DI-26-06-TIMEOUT but is not a "
                    "test_demo0_terminal_determinism.py node id"
                )
        elif node_id not in non_fixed_node_ids:
            problems.append(
                f"{node_id}: not a disclosed non-fixed close_run_failure and not DI-26-06-TIMEOUT"
            )

    summary_line = full_suite.get("summary_line", "")
    failed, passed, skipped = _parse_summary_counts(summary_line)
    if full_suite.get("failed") != failed:
        problems.append(f"full_suite.failed {full_suite.get('failed')!r} != {failed} (parsed)")
    if full_suite.get("passed") != passed:
        problems.append(f"full_suite.passed {full_suite.get('passed')!r} != {passed} (parsed)")
    if full_suite.get("skipped") != skipped:
        problems.append(f"full_suite.skipped {full_suite.get('skipped')!r} != {skipped} (parsed)")

    v3_0_bar = measurement.get("v3_0_bar", {})
    expected_passed_not_smaller = passed >= 2481
    if v3_0_bar.get("passed_not_smaller") != expected_passed_not_smaller:
        problems.append(
            f"v3_0_bar.passed_not_smaller {v3_0_bar.get('passed_not_smaller')!r} != "
            f"{expected_passed_not_smaller} (passed={passed})"
        )
    v3_0_failed = set(v3_0_bar.get("v3_0_failed_node_ids", []))
    expected_only_two = set(failed_node_ids) == v3_0_failed
    if v3_0_bar.get("failures_only_the_two_d2_residuals") != expected_only_two:
        problems.append(
            "v3_0_bar.failures_only_the_two_d2_residuals disagrees with the failed-node-id sets"
        )

    timeout_rerun = measurement.get("timeout_rerun")
    if timeout_rerun is not None:
        if "DI-26-06-TIMEOUT" not in classification.values():
            problems.append(
                "timeout_rerun is recorded but no failed id is classified DI-26-06-TIMEOUT"
            )
        if full_suite.get("failed", 0) <= 0:
            problems.append("timeout_rerun is recorded but full_suite.failed is not > 0")

    certifying_commit = measurement.get("certifying_commit")
    recorded = measurement.get("tests_modified_since_phase_start", [])
    if certifying_commit:
        expected_modified = _modified_test_paths(
            PHASE_TWENTY_SEVEN_START_REVISION, certifying_commit
        )
        recorded_paths = tuple(entry.get("path") for entry in recorded)
        if recorded_paths != expected_modified:
            problems.append(
                f"tests_modified_since_phase_start paths {recorded_paths} != {expected_modified}"
            )
    for entry in recorded:
        if not str(entry.get("statement", "")).strip():
            problems.append(f"{entry.get('path')}: empty statement")

    return problems


def test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification() -> None:
    measurement = _measurement()
    certifying_commit = measurement["certifying_commit"]
    certification_path = "docs/demo1a/DEMO_1A_CERTIFICATION.json"

    blob_at_commit = _git_blob(certifying_commit, certification_path)
    assert blob_at_commit == measurement["certification_record_blob"]
    blob_at_head = _git_blob("HEAD", certification_path)
    assert blob_at_head == blob_at_commit

    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "log",
            "--format=%H",
            "-1",
            certifying_commit,
            "--",
            certification_path,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    assert completed.stdout.strip() == certifying_commit

    all_paths = [path for paths in EXPECTED_GROUP_PATHS.values() for path in paths]
    diff = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "diff",
            "--quiet",
            certifying_commit,
            "HEAD",
            "--",
            *all_paths,
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert diff.returncode == 0


def test_every_certifying_run_failure_is_attributed() -> None:
    measurement = _measurement()
    certification = _certification()
    assert _measurement_problems(measurement, certification) == []

    close_run_failures = certification["close_run_failures"]
    fixed_node_ids = {
        failure["node_id"]
        for failure in close_run_failures
        if failure["disposition"] == "FIXED_IN_PHASE_27"
    }
    for node_id in measurement["full_suite"]["failed_node_ids"]:
        assert node_id not in fixed_node_ids, node_id
        assert node_id in measurement["failure_classification"], node_id


def test_the_measurement_computes_the_v3_0_bar_from_its_own_counts() -> None:
    measurement = _measurement()
    certification = _certification()
    assert _measurement_problems(measurement, certification) == []

    full_suite = measurement["full_suite"]
    failed, passed, skipped = _parse_summary_counts(full_suite["summary_line"])
    assert full_suite["passed"] == passed
    assert full_suite["failed"] == failed
    assert full_suite["skipped"] == skipped

    v3_0_bar = measurement["v3_0_bar"]
    assert v3_0_bar["passed_not_smaller"] == (passed >= 2481)
    assert v3_0_bar["failures_only_the_two_d2_residuals"] == (
        set(full_suite["failed_node_ids"]) == set(v3_0_bar["v3_0_failed_node_ids"])
    )


def test_the_timeout_rerun_is_recorded_beside_never_instead_of_the_full_run() -> None:
    measurement = _measurement()
    certification = _certification()
    assert _measurement_problems(measurement, certification) == []

    timeout_rerun = measurement.get("timeout_rerun")
    if timeout_rerun is not None:
        assert "DI-26-06-TIMEOUT" in measurement["failure_classification"].values()
        assert measurement["full_suite"]["failed"] > 0

    text = MEASUREMENT_JSON_PATH.read_text(encoding="utf-8")
    assert "green" not in text.lower()


def test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest() -> None:
    measurement = _measurement()
    replay = measurement["replay"]
    output = replay["output"]
    assert output["all_reproduce"] is True

    scenario_paths = tuple(scenario["golden_path"] for scenario in output["scenarios"])
    assert scenario_paths == tuple(path for path, _recipe in CERTIFICATION_REPLAY_SCENARIOS)

    computed = hashlib.sha256(contracts.canonical_json_bytes(output) + b"\n").hexdigest()
    assert replay["output_sha256"] == computed

    for scenario in output["scenarios"]:
        golden = json.loads((REPO_ROOT / scenario["golden_path"]).read_bytes().decode("utf-8"))
        assert scenario["golden_canonical_sha256"] == contracts.document_sha256(golden)

    removed = replay["removed_paths"]
    assert len(removed) > 0
    for path in removed:
        assert not (REPO_ROOT / path).exists(), path


def test_the_measurement_lists_every_modified_test_file_since_the_phase_start() -> None:
    measurement = _measurement()
    certification = _certification()
    assert _measurement_problems(measurement, certification) == []

    expected = _modified_test_paths(
        PHASE_TWENTY_SEVEN_START_REVISION, measurement["certifying_commit"]
    )
    recorded = measurement["tests_modified_since_phase_start"]
    assert tuple(entry["path"] for entry in recorded) == expected
    for entry in recorded:
        assert entry["statement"].strip() != "", entry


def test_the_measurement_check_fires_on_a_planted_inconsistency() -> None:
    """Every variant below is a deep, in-memory copy -- nothing is written anywhere."""
    measurement = _measurement()
    certification = _certification()
    assert _measurement_problems(measurement, certification) == []

    flipped = json.loads(json.dumps(measurement))
    flipped["v3_0_bar"]["passed_not_smaller"] = not flipped["v3_0_bar"]["passed_not_smaller"]
    assert any(
        "passed_not_smaller" in problem
        for problem in _measurement_problems(flipped, certification)
    )

    unattributed = json.loads(json.dumps(measurement))
    victim = next(iter(unattributed["failure_classification"]))
    unattributed["failure_classification"].pop(victim)
    assert any(
        "not attributed" in problem
        for problem in _measurement_problems(unattributed, certification)
    )

    dropped = json.loads(json.dumps(measurement))
    dropped["tests_modified_since_phase_start"] = dropped["tests_modified_since_phase_start"][:-1]
    assert any(
        "tests_modified_since_phase_start" in problem
        for problem in _measurement_problems(dropped, certification)
    )
