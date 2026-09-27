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
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

from test_demo1a_certification import EXPECTED_GROUP_PATHS, _git_blob
from test_demo1a_certification_replay import CERTIFICATION_REPLAY_SCENARIOS
from test_demo1a_golden_package_sweep_coverage import _GOLDEN_REPRODUCTION_IGNORED_POINTERS

from hayes_verify import demo0_summary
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
    `RULING_SECTION_NOT_YET_RULED` per item still unruled there, in order, and nothing else. This
    holds before the 27-09 ruling (every item unruled) and after it (only unanswered items). On the
    fully-unruled and fully-ruled synthetic copies it reports every item and none. With exactly one
    item reset to unruled, it reports exactly one."""
    certification = _certification()
    text = _read_record()
    ids = all_item_ids(certification)
    selections = ruled_selection(text)

    problems = ruling_record_problems(text)
    expected = {
        f"RULING_SECTION_NOT_YET_RULED: {index + 1}"
        for index, item_id in enumerate(ids)
        if selections.get(item_id) is None
    }
    assert set(problems) == expected
    assert len(problems) == len(expected)
    assert not any(
        problem.startswith(("NO_RULING_SECTION", "RULING_SECTION_EMPTY")) for problem in problems
    )

    fully_unruled = _ruled_variant(text, certification, unrule=frozenset(ids))
    assert set(ruling_record_problems(fully_unruled)) == {
        f"RULING_SECTION_NOT_YET_RULED: {index + 1}" for index in range(len(ids))
    }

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
    """Over the committed record, every item still unruled there derives `NOT YET RULED` and no
    ruled item does -- before the 27-09 ruling and after it. Over the fully-unruled synthetic copy,
    every item derives `NOT YET RULED`."""
    certification = _certification()
    text = _read_record()
    ids = all_item_ids(certification)
    selections = ruled_selection(text)
    derived = derive_dispositions(text, certification)
    assert set(derived) == set(ids)
    for item_id in ids:
        is_unruled = selections.get(item_id) is None
        assert (derived[item_id] == NOT_YET_RULED_SENTINEL) == is_unruled, item_id

    fully_unruled = _ruled_variant(text, certification, unrule=frozenset(ids))
    assert set(derive_dispositions(fully_unruled, certification).values()) == {
        NOT_YET_RULED_SENTINEL
    }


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


# R27-03 (1): the one pinned window node id `_measurement_problems`'s inserted branch admits.
# Written as parenthesised implicit concatenation (G10): the literal is over 100 columns as one
# token.
_MEASUREMENT_WINDOW_NODE_IDS: Final[tuple[str, ...]] = (
    (
        "tests/test_demo1a_certification_gate_record.py::"
        "test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification"
    ),
)

# R27-01's pinned pre-fix-reference literals (27-CLOSE-RULINGS.md's own R27-01 context note): the
# orchestrator's own read of the developer's `.scratch/certify.log` on 2026-09-26, whose bytes are
# not held.
PRE_FIX_REFERENCE_HEAD: Final[str] = "074858bff62f56de2a72e249abe578b896afa23b"
PRE_FIX_REFERENCE_SUMMARY_LINE: Final[str] = (
    "2 failed, 4011 passed, 1 skipped in 7035.64s (1:57:15)"
)
PRE_FIX_REFERENCE_FAILURE_IDS: Final[tuple[str, ...]] = ("DI-26-01", "DI-26-02")

# Design decision 1 (27-16-PLAN.md): the f8d913d32d measurement package this re-certifying
# measurement supersedes by record. The same literals `test_demo1a_certification.py` already
# pins for its own certification-side check, redeclared here rather than imported -- the
# established convention this file's own `RULING_RECORD_COMMIT` and that module's own
# `GATE_RULING_COMMIT` each already follow.
SUPERSEDED_MEASUREMENT_COMMIT: Final[str] = "92176e20b251c6accd0abc11fcc3060605eb6c4c"
SUPERSEDED_MEASUREMENT_BLOB: Final[str] = "6fdc060bf55676aa4534a537d9916ee5988e90a6"


def _predicted_window_assertion_line(new_blob: str, superseded_blob: str) -> str:
    """Pure: R27-03 (1)'s predicted window assertion line -- pytest `-q`'s own truncation of a
    40-character blob-comparison string to its first 12 and last 13 characters (planner-measured
    2026-09-26; 27-15 registered the concrete line and confirmed it against the observed one)."""
    return (
        f"E       AssertionError: assert '{new_blob[:12]}...{new_blob[-13:]}' == "
        f"'{superseded_blob[:12]}...{superseded_blob[-13:]}'"
    )


def _git_rev_list(revision: str) -> frozenset[str]:
    """Read-only git: every commit id `git rev-list <revision>` prints, as a set (T-1-11: no verb
    beyond `rev-list`, no write, no lock; no merge verb is used). Redeclared here rather than
    imported from `test_demo1a_certification`'s own `_git_rev_list` -- the established convention
    this file's own `RULING_RECORD_COMMIT`/that module's `GATE_RULING_COMMIT` already follow, and
    the only way to add this read without touching either module's existing import line (G11)."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "rev-list", revision],
        capture_output=True,
        text=True,
        check=True,
    )
    return frozenset(completed.stdout.split())


def _certification_last_commit() -> str:
    """Read-only git: the commit that last changed docs/demo1a/DEMO_1A_CERTIFICATION.json at HEAD
    (T-1-11: `log` only, no write, no lock)."""
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "log",
            "--format=%H",
            "-1",
            "--",
            "docs/demo1a/DEMO_1A_CERTIFICATION.json",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return completed.stdout.strip()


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
        elif code == "MEASUREMENT-RECORD-PENDING":
            # R27-03 (1), developer ruling (e5295bebda, "Allow both, scoped"): admits exactly
            # this one pinned failure class, for the single window test, only while
            # certifying_commit is the commit that last changed the certification, and only
            # when its assertion line matches the predicted one. Each unmet condition is its
            # own named problem; this elif is inserted before the pre-existing branch below and
            # removes or edits no line of it (G11, T-27-110).
            if node_id not in _MEASUREMENT_WINDOW_NODE_IDS:
                problems.append(
                    f"{node_id}: classified MEASUREMENT-RECORD-PENDING but is not the pinned "
                    "measurement window node id"
                )
            recertifying_commit = measurement.get("certifying_commit")
            last_certification_commit = _certification_last_commit()
            if recertifying_commit != last_certification_commit:
                problems.append(
                    "MEASUREMENT-RECORD-PENDING: measurement.certifying_commit "
                    f"{recertifying_commit!r} != the certification's own last-changed commit "
                    f"{last_certification_commit!r}"
                )
            recorded_line = measurement.get("failure_assertion_lines", {}).get(node_id)
            expected_line = _predicted_window_assertion_line(
                measurement.get("certification_record_blob", ""),
                certification.get("supersedes", {}).get("record_blob", ""),
            )
            preconditions_line = measurement.get("preconditions", {}).get(
                "predicted_window_assertion_line"
            )
            if recorded_line != expected_line:
                problems.append(
                    "MEASUREMENT-RECORD-PENDING: failure_assertion_lines[node_id] "
                    f"{recorded_line!r} != the predicted line {expected_line!r}"
                )
            if recorded_line != preconditions_line:
                problems.append(
                    "MEASUREMENT-RECORD-PENDING: failure_assertion_lines[node_id] "
                    f"{recorded_line!r} != preconditions.predicted_window_assertion_line "
                    f"{preconditions_line!r}"
                )
        elif node_id not in non_fixed_node_ids:
            problems.append(
                f"{node_id}: not a disclosed non-fixed close_run_failure and not DI-26-06-TIMEOUT"
            )

    summary_line = full_suite.get("summary_line", "")
    failed, passed, skipped = _parse_summary_counts(summary_line)
    problems.extend(_summary_line_problems(summary_line))

    if len(failed_node_ids) != failed or len(set(failed_node_ids)) != len(failed_node_ids):
        problems.append(
            f"failed_node_ids has {len(failed_node_ids)} ids "
            f"({len(set(failed_node_ids))} distinct); summary says {failed} failed"
        )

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

    suite_bar = certification.get("suite_bar", {})
    if v3_0_bar.get("v3_0_failed_node_ids") != suite_bar.get("v3_0_failed_node_ids"):
        problems.append(
            f"v3_0_bar.v3_0_failed_node_ids {v3_0_bar.get('v3_0_failed_node_ids')!r} != "
            f"certification.suite_bar.v3_0_failed_node_ids "
            f"{suite_bar.get('v3_0_failed_node_ids')!r}"
        )
    if v3_0_bar.get("v3_0_passed") != suite_bar.get("v3_0_passed"):
        problems.append(
            f"v3_0_bar.v3_0_passed {v3_0_bar.get('v3_0_passed')!r} != "
            f"certification.suite_bar.v3_0_passed {suite_bar.get('v3_0_passed')!r}"
        )
    expected_passed_not_smaller_bar = passed >= suite_bar.get("v3_0_passed", 0)
    if v3_0_bar.get("passed_not_smaller") != expected_passed_not_smaller_bar:
        problems.append(
            f"v3_0_bar.passed_not_smaller {v3_0_bar.get('passed_not_smaller')!r} != "
            f"{expected_passed_not_smaller_bar} (passed={passed}, "
            f"certification.suite_bar.v3_0_passed={suite_bar.get('v3_0_passed')!r})"
        )
    expected_outside = [classification.get(n) for n in failed_node_ids if n not in v3_0_failed]
    if v3_0_bar.get("failures_outside_the_d2_residuals") != expected_outside:
        problems.append(
            "v3_0_bar.failures_outside_the_d2_residuals "
            f"{v3_0_bar.get('failures_outside_the_d2_residuals')!r} != {expected_outside!r}"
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


# ---------------------------------------------------------------------------------------------
# 27-16 (R27-01, R27-03 (1)): the re-certifying measurement's own supersession, pre-fix-reference
# and resolution checks. `_measurement_problems`'s R27-03 (1) branch (above) is exercised by the
# tests in this section too, through the honest synthetic record and the real committed one.
# ---------------------------------------------------------------------------------------------


def _recertification_measurement_problems(measurement: dict, certification: dict) -> list[str]:
    """Pure over its two dict arguments, plus this function's own read-only git reads (T-1-11: no
    verb beyond `show`/`rev-list`, no write, no lock): every problem in `measurement`'s own
    supersession, pre-fix-reference and resolution fields (R27-01, R27-03 (1); design decision 4,
    27-16-PLAN.md) -- a failed node id whose certification entry carries a developer `resolution`
    (the resolution contradicted by measurement), a `superseded_measurement` field disagreeing
    with a fresh `git show`/`git rev-parse` read or with `certification['supersedes']
    ['certifying_commit']`, a `preconditions.prediction_commit` unreachable from `run_head`, or a
    `pre_fix_reference` disagreeing with any of R27-01's pinned figures. Empty over an honest
    re-certifying record."""
    problems: list[str] = []
    measurement_path = "docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json"

    failed_node_ids = set(measurement.get("full_suite", {}).get("failed_node_ids", []))
    for failure in certification.get("close_run_failures", []):
        if "resolution" not in failure:
            continue
        if failure["node_id"] in failed_node_ids:
            problems.append(
                f"{failure['failure_id']}: the developer's resolution is contradicted by "
                "measurement -- its node id reappears as a certifying failure"
            )

    superseded = measurement.get("superseded_measurement", {})
    record_commit = superseded.get("record_commit")
    if record_commit != SUPERSEDED_MEASUREMENT_COMMIT:
        problems.append(
            f"superseded_measurement.record_commit {record_commit!r} != "
            f"{SUPERSEDED_MEASUREMENT_COMMIT!r}"
        )
    elif _git_blob(record_commit, measurement_path) != superseded.get("record_blob"):
        problems.append(
            f"superseded_measurement.record_blob {superseded.get('record_blob')!r} != the blob "
            f"git rev-parse reports at {record_commit!r}"
        )
    expected_certifying_commit = certification.get("supersedes", {}).get("certifying_commit")
    if superseded.get("certifying_commit") != expected_certifying_commit:
        problems.append(
            f"superseded_measurement.certifying_commit {superseded.get('certifying_commit')!r} "
            f"!= certification.supersedes.certifying_commit {expected_certifying_commit!r}"
        )
    if record_commit:
        try:
            superseded_record = json.loads(_git_show_text(record_commit, measurement_path))
            expected_summary_line = superseded_record.get("full_suite", {}).get("summary_line")
        except (subprocess.CalledProcessError, json.JSONDecodeError):
            expected_summary_line = None
        if superseded.get("summary_line") != expected_summary_line:
            problems.append(
                f"superseded_measurement.summary_line {superseded.get('summary_line')!r} != "
                f"{expected_summary_line!r} (read from the blob at {record_commit!r})"
            )

    preconditions = measurement.get("preconditions", {})
    prediction_commit = preconditions.get("prediction_commit")
    run_head = measurement.get("run_head")
    if not prediction_commit:
        problems.append("preconditions.prediction_commit is missing")
    elif not run_head:
        problems.append("run_head is missing")
    elif prediction_commit not in _git_rev_list(run_head):
        problems.append(
            f"preconditions.prediction_commit {prediction_commit!r} not in "
            f"git rev-list {run_head!r}"
        )

    pre_fix = measurement.get("pre_fix_reference", {})
    if pre_fix.get("head") != PRE_FIX_REFERENCE_HEAD:
        problems.append(
            f"pre_fix_reference.head {pre_fix.get('head')!r} != {PRE_FIX_REFERENCE_HEAD!r}"
        )
    if pre_fix.get("summary_line") != PRE_FIX_REFERENCE_SUMMARY_LINE:
        problems.append(
            f"pre_fix_reference.summary_line {pre_fix.get('summary_line')!r} != "
            f"{PRE_FIX_REFERENCE_SUMMARY_LINE!r}"
        )
    close_rulings_text = (_PHASE_DIR / "27-CLOSE-RULINGS.md").read_text(encoding="utf-8")
    if PRE_FIX_REFERENCE_SUMMARY_LINE not in close_rulings_text:
        problems.append(
            "PRE_FIX_REFERENCE_SUMMARY_LINE does not occur verbatim in 27-CLOSE-RULINGS.md"
        )
    if tuple(pre_fix.get("failure_ids", [])) != PRE_FIX_REFERENCE_FAILURE_IDS:
        problems.append(
            f"pre_fix_reference.failure_ids {pre_fix.get('failure_ids')!r} != "
            f"{list(PRE_FIX_REFERENCE_FAILURE_IDS)!r}"
        )
    failure_by_id = {
        failure["failure_id"]: failure for failure in certification.get("close_run_failures", [])
    }
    expected_failed_node_ids = [
        failure_by_id[failure_id]["node_id"]
        for failure_id in PRE_FIX_REFERENCE_FAILURE_IDS
        if failure_id in failure_by_id
    ]
    if pre_fix.get("failed_node_ids") != expected_failed_node_ids:
        problems.append(
            f"pre_fix_reference.failed_node_ids {pre_fix.get('failed_node_ids')!r} != "
            f"{expected_failed_node_ids!r}"
        )
    if pre_fix.get("summary_line"):
        pre_fix_failed, _passed, _skipped = _parse_summary_counts(pre_fix["summary_line"])
        if pre_fix_failed != len(pre_fix.get("failed_node_ids", [])):
            problems.append(
                f"pre_fix_reference: parsed failed count {pre_fix_failed} != "
                f"len(failed_node_ids) {len(pre_fix.get('failed_node_ids', []))}"
            )
    if pre_fix.get("role") != "PRE_FIX_REFERENCE":
        problems.append(f"pre_fix_reference.role {pre_fix.get('role')!r} != 'PRE_FIX_REFERENCE'")
    if pre_fix.get("is_certifying_run") is not False:
        problems.append(
            f"pre_fix_reference.is_certifying_run {pre_fix.get('is_certifying_run')!r} != False"
        )
    if pre_fix.get("log_bytes_held") is not False:
        problems.append(
            f"pre_fix_reference.log_bytes_held {pre_fix.get('log_bytes_held')!r} != False"
        )
    interpretation = str(pre_fix.get("interpretation", ""))
    for required in ("interpretation", "figures sheet", "not a developer ruling"):
        if required not in interpretation:
            problems.append(f"pre_fix_reference.interpretation is missing {required!r}")
    certifying_commit = measurement.get("certifying_commit")
    pre_fix_head = pre_fix.get("head")
    if pre_fix_head and certifying_commit:
        if pre_fix_head == certifying_commit:
            problems.append("pre_fix_reference.head equals certifying_commit")
        elif pre_fix_head not in _git_rev_list(certifying_commit):
            problems.append(
                f"pre_fix_reference.head {pre_fix_head!r} not in "
                f"git rev-list {certifying_commit!r}"
            )

    return problems


def _synthetic_recertifying_measurement(certification: dict) -> dict:
    """An honest, in-memory-only re-certifying measurement built entirely from real, read-only git
    reads and the live certification -- never the committed measurement file (which, until this
    plan's own Task 3 GREEN commit, still names the superseded f8d913d32d package). Passes both
    `_measurement_problems` and `_recertification_measurement_problems` unchanged; every field a
    test tampers with is named in
    `test_the_recertification_measurement_check_fires_on_a_planted_inconsistency`. Never written
    anywhere."""
    certifying_commit = _certification_last_commit()
    certification_record_blob = _git_blob(
        certifying_commit, "docs/demo1a/DEMO_1A_CERTIFICATION.json"
    )
    superseded_record_blob = certification["supersedes"]["record_blob"]
    window_node_id = _MEASUREMENT_WINDOW_NODE_IDS[0]
    assertion_line = _predicted_window_assertion_line(
        certification_record_blob, superseded_record_blob
    )

    modified_paths = _modified_test_paths(PHASE_TWENTY_SEVEN_START_REVISION, certifying_commit)

    superseded_measurement_record = json.loads(
        _git_show_text(
            SUPERSEDED_MEASUREMENT_COMMIT, "docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json"
        )
    )
    superseded_summary_line = superseded_measurement_record["full_suite"]["summary_line"]

    failure_by_id = {
        failure["failure_id"]: failure for failure in certification["close_run_failures"]
    }
    pre_fix_failed_node_ids = [
        failure_by_id[failure_id]["node_id"] for failure_id in PRE_FIX_REFERENCE_FAILURE_IDS
    ]

    summary_line = "1 failed, 1 passed in 1.00s"
    return {
        "record_type": "DEMO1A_CERTIFYING_MEASUREMENT",
        "certification_record": "docs/demo1a/DEMO_1A_CERTIFICATION.json",
        "certifying_commit": certifying_commit,
        "certification_record_blob": certification_record_blob,
        "measured_at_head": certifying_commit,
        "run_head": certifying_commit,
        "preconditions": {
            "prediction_commit": certifying_commit,
            "predicted_window_assertion_line": assertion_line,
        },
        "full_suite": {
            "command": "synthetic, in-memory only, never run",
            "summary_line": summary_line,
            "exit_line": "EXIT=1",
            "output_sha256": "0" * 64,
            "passed": 1,
            "failed": 1,
            "skipped": 0,
            "failed_node_ids": [window_node_id],
        },
        "failure_classification": {window_node_id: "MEASUREMENT-RECORD-PENDING"},
        "failure_assertion_lines": {window_node_id: assertion_line},
        "timeout_rerun": None,
        "v3_0_bar": {
            "v3_0_passed": certification["suite_bar"]["v3_0_passed"],
            "v3_0_failed_node_ids": certification["suite_bar"]["v3_0_failed_node_ids"],
            "passed_not_smaller": 1 >= certification["suite_bar"]["v3_0_passed"],
            "failures_only_the_two_d2_residuals": False,
            "failures_outside_the_d2_residuals": ["MEASUREMENT-RECORD-PENDING"],
        },
        "tests_modified_since_phase_start": [
            {"path": path, "statement": f"synthetic control: {path} is not touched by this test"}
            for path in modified_paths
        ],
        "superseded_measurement": {
            "record_commit": SUPERSEDED_MEASUREMENT_COMMIT,
            "record_blob": SUPERSEDED_MEASUREMENT_BLOB,
            "certifying_commit": certification["supersedes"]["certifying_commit"],
            "summary_line": superseded_summary_line,
        },
        "pre_fix_reference": {
            "head": PRE_FIX_REFERENCE_HEAD,
            "summary_line": PRE_FIX_REFERENCE_SUMMARY_LINE,
            "failure_ids": list(PRE_FIX_REFERENCE_FAILURE_IDS),
            "failed_node_ids": pre_fix_failed_node_ids,
            "role": "PRE_FIX_REFERENCE",
            "is_certifying_run": False,
            "log_bytes_held": False,
            "interpretation": (
                "Orchestrator interpretation, not a developer ruling: R27-01's 'figures sheet' "
                "is read as this measurement record, so the pre-fix reference is retained here."
            ),
        },
        "record_states": "synthetic, in-memory only, never written",
    }


def test_the_recertifying_measurement_records_supersession_and_pre_fix_reference() -> None:
    """The real, committed record -- the plan's own
    `test_the_recertifying_measurement_records_its_supersession_its_pre_fix_reference_and_every_
    resolution` (123 columns as a `def` line, over the 100-column gate and not in the pinned
    D12-20 exemption set) shortened here, every assertion and docstring intent unchanged (27-14's
    own precedent for this exact situation). Fails RED (Task 2) against the still-superseded
    measurement, which names f8d913d32d and carries neither `superseded_measurement` nor
    `pre_fix_reference`; passes GREEN (Task 3) once the record is rewritten for the re-certifying
    commit."""
    measurement = _measurement()
    certification = _certification()
    assert _measurement_problems(measurement, certification) == []
    assert _recertification_measurement_problems(measurement, certification) == []


def test_the_recertification_measurement_check_fires_on_a_planted_inconsistency() -> None:
    """The synthetic honest record is built from real, read-only git and certification data --
    never the committed measurement file, so this control never depends on it. Every variant
    below is a deep, in-memory copy; nothing is written anywhere."""
    certification = _certification()
    synthetic = _synthetic_recertifying_measurement(certification)
    assert _measurement_problems(synthetic, certification) == []
    assert _recertification_measurement_problems(synthetic, certification) == []

    window_node_id = _MEASUREMENT_WINDOW_NODE_IDS[0]

    # (i) the window class on another node id
    other_node_id = json.loads(json.dumps(synthetic))
    planted_id = "tests/test_planted.py::test_planted"
    other_node_id["full_suite"]["failed_node_ids"] = [planted_id]
    other_node_id["failure_classification"] = {planted_id: "MEASUREMENT-RECORD-PENDING"}
    other_node_id["failure_assertion_lines"] = {
        planted_id: synthetic["failure_assertion_lines"][window_node_id]
    }
    assert any(
        "not the pinned measurement window node id" in problem
        for problem in _measurement_problems(other_node_id, certification)
    )

    # (ii) the window class with certifying_commit set to the superseded commit
    wrong_commit = json.loads(json.dumps(synthetic))
    wrong_commit["certifying_commit"] = certification["supersedes"]["certifying_commit"]
    assert any(
        "MEASUREMENT-RECORD-PENDING" in problem
        for problem in _measurement_problems(wrong_commit, certification)
    )

    # (iii) the window class with its recorded E line altered by one character
    altered_line = json.loads(json.dumps(synthetic))
    original = altered_line["failure_assertion_lines"][window_node_id]
    replacement = "0" if original[-1] != "0" else "1"
    altered_line["failure_assertion_lines"][window_node_id] = original[:-1] + replacement
    assert any(
        "MEASUREMENT-RECORD-PENDING" in problem
        for problem in _measurement_problems(altered_line, certification)
    )

    # (iv) the window class with no recorded E line
    missing_line = json.loads(json.dumps(synthetic))
    missing_line["failure_assertion_lines"] = {}
    assert any(
        "MEASUREMENT-RECORD-PENDING" in problem
        for problem in _measurement_problems(missing_line, certification)
    )

    # (v) DI-25-03b's node id added to failed_node_ids (and classified) while the certification
    # records its resolution
    di_25_03b = next(
        failure
        for failure in certification["close_run_failures"]
        if failure["failure_id"] == "DI-25-03b"
    )
    resolution_contradicted = json.loads(json.dumps(synthetic))
    resolution_contradicted["full_suite"]["failed_node_ids"].append(di_25_03b["node_id"])
    resolution_contradicted["failure_classification"][di_25_03b["node_id"]] = "DI-25-03b"
    assert any(
        "DI-25-03b" in problem
        for problem in _recertification_measurement_problems(
            resolution_contradicted, certification
        )
    )

    # (vi) pre_fix_reference.summary_line altered by one character
    pre_fix_altered = json.loads(json.dumps(synthetic))
    line = pre_fix_altered["pre_fix_reference"]["summary_line"]
    replacement = "0" if line[-1] != "0" else "1"
    pre_fix_altered["pre_fix_reference"]["summary_line"] = line[:-1] + replacement
    assert any(
        "summary_line" in problem
        for problem in _recertification_measurement_problems(pre_fix_altered, certification)
    )

    # (vii) is_certifying_run: true
    is_certifying = json.loads(json.dumps(synthetic))
    is_certifying["pre_fix_reference"]["is_certifying_run"] = True
    assert any(
        "is_certifying_run" in problem
        for problem in _recertification_measurement_problems(is_certifying, certification)
    )

    # (viii) log_bytes_held: true
    log_bytes = json.loads(json.dumps(synthetic))
    log_bytes["pre_fix_reference"]["log_bytes_held"] = True
    assert any(
        "log_bytes_held" in problem
        for problem in _recertification_measurement_problems(log_bytes, certification)
    )

    # (ix) interpretation without 'not a developer ruling'
    interpretation = json.loads(json.dumps(synthetic))
    interpretation["pre_fix_reference"]["interpretation"] = (
        "Orchestrator interpretation: R27-01's 'figures sheet' is read as this measurement "
        "record."
    )
    assert any(
        "interpretation" in problem
        for problem in _recertification_measurement_problems(interpretation, certification)
    )

    # (x) superseded_measurement.record_blob altered
    blob_altered = json.loads(json.dumps(synthetic))
    blob_altered["superseded_measurement"]["record_blob"] = "0" * 40
    assert any(
        "record_blob" in problem
        for problem in _recertification_measurement_problems(blob_altered, certification)
    )

    # (xi) preconditions.prediction_commit set to a commit not reachable from run_head
    unreachable = json.loads(json.dumps(synthetic))
    unreachable["preconditions"]["prediction_commit"] = "f" * 40
    assert any(
        "prediction_commit" in problem
        for problem in _recertification_measurement_problems(unreachable, certification)
    )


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

    assert _replay_output_problems(replay) == []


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


# ---------------------------------------------------------------------------------------------
# 27-10: CR-01/CR-02's measurement-check legs, CR-03's measurement-check half, and WR-09's clause
# half (27-REVIEW.md; the reviewer's repro.py, read-only, outside this repository).
# ---------------------------------------------------------------------------------------------


def test_the_measurement_check_fires_on_an_omitted_certifying_failure() -> None:
    """Every variant is a deep, in-memory copy of the committed measurement -- nothing is written
    anywhere. Reproduces 27-REVIEW.md's CR-01 leg: the one certifying failure outside the two
    v3.0 D2 residuals is removed from both `full_suite.failed_node_ids` and
    `failure_classification`, while the summary line still says '3 failed'.

    **27-16 disclosed deviation (Rule 1).** This test originally hard-coded DI-25-03b as that one
    outside-the-residuals failure -- true from 27-10 through 27-15, while DI-25-03b's node id was
    still a certifying failure. The re-certifying measurement (27-16) honestly records that
    DI-25-03b now passes (the developer's resolution, confirmed by measurement); the one failure
    outside the two v3.0 D2 residuals is now the pinned R27-03 (1) window node id instead. The
    victim is generalised to whichever node id the committed record's own
    `v3_0_bar.failures_outside_the_d2_residuals` names, preserving this test's exact original
    behaviour and intent (CR-01 does not care which id is hidden) without hard-coding either
    literal."""
    measurement = _measurement()
    certification = _certification()
    victim_node_id = next(
        node_id
        for node_id in measurement["full_suite"]["failed_node_ids"]
        if node_id not in set(measurement["v3_0_bar"]["v3_0_failed_node_ids"])
    )

    hidden = json.loads(json.dumps(measurement))
    hidden["full_suite"]["failed_node_ids"].remove(victim_node_id)
    hidden["failure_classification"].pop(victim_node_id)
    hidden["v3_0_bar"]["failures_only_the_two_d2_residuals"] = True
    hidden["v3_0_bar"]["failures_outside_the_d2_residuals"] = []
    problems = _measurement_problems(hidden, certification)
    assert any("failed_node_ids" in problem for problem in problems), problems

    duplicated = json.loads(json.dumps(measurement))
    duplicated["full_suite"]["failed_node_ids"].append(
        duplicated["full_suite"]["failed_node_ids"][0]
    )
    problems = _measurement_problems(duplicated, certification)
    assert any("failed_node_ids" in problem for problem in problems), problems


def test_the_measurement_check_fires_on_a_self_supplied_residual_set() -> None:
    """Every variant is a deep, in-memory copy of the committed measurement -- nothing is written
    anywhere. Reproduces 27-REVIEW.md's CR-02 leg: the v3.0 residual set the measurement checks
    itself against is supplied by the measurement, never bound to `certification.suite_bar`."""
    measurement = _measurement()
    certification = _certification()

    widened = json.loads(json.dumps(measurement))
    widened["v3_0_bar"]["v3_0_failed_node_ids"] = list(widened["full_suite"]["failed_node_ids"])
    widened["v3_0_bar"]["failures_only_the_two_d2_residuals"] = True
    widened["v3_0_bar"]["failures_outside_the_d2_residuals"] = []
    problems = _measurement_problems(widened, certification)
    assert any("v3_0_failed_node_ids" in problem for problem in problems), problems

    zeroed = json.loads(json.dumps(measurement))
    zeroed["v3_0_bar"]["v3_0_passed"] = 0
    problems = _measurement_problems(zeroed, certification)
    assert any("v3_0_passed" in problem for problem in problems), problems

    cleared = json.loads(json.dumps(measurement))
    cleared["v3_0_bar"]["failures_outside_the_d2_residuals"] = []
    problems = _measurement_problems(cleared, certification)
    assert any("failures_outside_the_d2_residuals" in problem for problem in problems), problems


def _replay_output_problems(replay: dict) -> list[str]:
    """Pure: every consistency problem `replay` (a `measurement["replay"]`-shaped dict) carries --
    the four checks `test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
    already made (`all_reproduce`, the scenario path order, `output_sha256`'s own digest, and each
    scenario's `golden_canonical_sha256`), plus CR-03's measurement-check half (27-REVIEW.md):
    `hayes_verify_origin_in_repository`, `ignored_pointers`, and, per scenario, `reproduces`,
    `sealed`, `replay_exit_code`'s shape, and `replayed_stripped_sha256 == golden_stripped_sha256`
    against a fresh strip of the committed golden. No check demands `replay_exit_code == 0`
    (measured: the refusal golden replays with `6`). Empty over an honest replay record."""
    problems: list[str] = []
    output = replay["output"]

    if output.get("all_reproduce") is not True:
        problems.append("all_reproduce is not True")

    if output.get("hayes_verify_origin_in_repository") is not True:
        problems.append("hayes_verify_origin_in_repository is not True")

    scenario_paths = tuple(scenario["golden_path"] for scenario in output["scenarios"])
    expected_paths = tuple(path for path, _recipe in CERTIFICATION_REPLAY_SCENARIOS)
    if scenario_paths != expected_paths:
        problems.append(f"scenario paths {scenario_paths!r} != {expected_paths!r}")

    computed = hashlib.sha256(contracts.canonical_json_bytes(output) + b"\n").hexdigest()
    if replay.get("output_sha256") != computed:
        problems.append(f"output_sha256 {replay.get('output_sha256')!r} != {computed!r}")

    expected_ignored = sorted(_GOLDEN_REPRODUCTION_IGNORED_POINTERS)
    if output.get("ignored_pointers") != expected_ignored:
        problems.append(
            f"ignored_pointers {output.get('ignored_pointers')!r} != {expected_ignored!r}"
        )

    for scenario in output["scenarios"]:
        golden_path = scenario["golden_path"]
        golden = json.loads((REPO_ROOT / golden_path).read_bytes().decode("utf-8"))
        expected_sha = contracts.document_sha256(golden)
        if scenario.get("golden_canonical_sha256") != expected_sha:
            problems.append(f"{golden_path}: golden_canonical_sha256 != {expected_sha!r}")

        if scenario.get("reproduces") is not True:
            problems.append(f"{golden_path}: reproduces is not True")
        if scenario.get("sealed") is not True:
            problems.append(f"{golden_path}: sealed is not True")
        if not isinstance(scenario.get("replay_exit_code"), int):
            problems.append(f"{golden_path}: replay_exit_code is not an int")

        expected_stripped = contracts.document_sha256(
            demo0_summary.strip_volatile_fields(
                golden, pointers=_GOLDEN_REPRODUCTION_IGNORED_POINTERS
            )
        )
        replayed_stripped = scenario.get("replayed_stripped_sha256")
        golden_stripped = scenario.get("golden_stripped_sha256")
        if not (replayed_stripped == golden_stripped == expected_stripped):
            problems.append(
                f"{golden_path}: replayed_stripped_sha256 {replayed_stripped!r}, "
                f"golden_stripped_sha256 {golden_stripped!r}, fresh strip "
                f"{expected_stripped!r} disagree"
            )

    return problems


def _mutated_replay(mutate) -> dict:
    """An in-memory copy of the committed measurement's `replay` record with `mutate` applied to
    its `output` dict and `output_sha256` recomputed to match -- isolating one tampered field the
    way 27-REVIEW.md's CR-03 leg recomputed the digest after mutating `output`. Never written
    anywhere."""
    variant = json.loads(json.dumps(_measurement()["replay"]))
    mutate(variant["output"])
    variant["output_sha256"] = hashlib.sha256(
        contracts.canonical_json_bytes(variant["output"]) + b"\n"
    ).hexdigest()
    return variant


def test_the_replay_output_check_fires_on_a_shadowed_or_non_reproducing_output() -> None:
    """Every variant is a deep, in-memory copy of the committed replay output -- nothing is written
    anywhere. Reproduces 27-REVIEW.md's CR-03 leg exactly, then isolates each field the reviewer's
    combined leg touched."""
    committed_replay = _measurement()["replay"]

    def _shadow(output: dict) -> None:
        output["hayes_verify_origin_in_repository"] = False
        output["scenarios"][0]["reproduces"] = False
        output["scenarios"][0]["replayed_stripped_sha256"] = "0" * 64
        output["scenarios"][0]["replay_exit_code"] = 3
        output["scenarios"][0]["sealed"] = False

    assert _replay_output_problems(_mutated_replay(_shadow)) != []

    def _origin_false(output: dict) -> None:
        output["hayes_verify_origin_in_repository"] = False

    assert _replay_output_problems(_mutated_replay(_origin_false)) != []

    def _not_reproduces(output: dict) -> None:
        output["scenarios"][0]["reproduces"] = False

    assert _replay_output_problems(_mutated_replay(_not_reproduces)) != []

    def _not_sealed(output: dict) -> None:
        output["scenarios"][0]["sealed"] = False

    assert _replay_output_problems(_mutated_replay(_not_sealed)) != []

    def _replayed_altered(output: dict) -> None:
        output["scenarios"][0]["replayed_stripped_sha256"] = "1" * 64

    assert _replay_output_problems(_mutated_replay(_replayed_altered)) != []

    def _golden_altered(output: dict) -> None:
        output["scenarios"][0]["golden_stripped_sha256"] = "2" * 64
        output["scenarios"][0]["replayed_stripped_sha256"] = "2" * 64

    assert _replay_output_problems(_mutated_replay(_golden_altered)) != []

    def _pointer_dropped(output: dict) -> None:
        output["ignored_pointers"] = output["ignored_pointers"][1:]

    assert _replay_output_problems(_mutated_replay(_pointer_dropped)) != []

    assert _replay_output_problems(committed_replay) == []


def _summary_clauses(line: str) -> dict[str, int]:
    """Pure: every `N <word>` clause before the first ' in ' in a pytest `-q` summary line, keyed by
    the word. E.g. "3 failed, 3980 passed, 1 skipped in 4063.47s" -> `{"failed": 3, "passed": 3980,
    "skipped": 1}`."""
    head = line.split(" in ", 1)[0]
    clauses: dict[str, int] = {}
    for part in head.split(", "):
        match = re.fullmatch(r"(\d+) (\w+)", part.strip())
        if match:
            clauses[match.group(2)] = int(match.group(1))
    return clauses


_KNOWN_SUMMARY_CLAUSE_WORDS: Final[frozenset[str]] = frozenset(
    {"failed", "passed", "skipped", "warning", "warnings"}
)


def _summary_line_problems(line: str) -> list[str]:
    """Pure (WR-09's clause half, 27-REVIEW.md): one problem per summary-line clause word outside
    `_KNOWN_SUMMARY_CLAUSE_WORDS`, naming the word, plus one if any comma-separated part before
    ' in ' does not match `_summary_clauses`' own `(\\d+) (\\w+)` pattern. The clean-run half
    (parsing a line with no `failed` clause) is not implemented here -- carried, see this plan's
    must_haves; `_parse_summary_counts` and `_SUMMARY_LINE_RE` are unchanged."""
    problems: list[str] = []
    head = line.split(" in ", 1)[0]
    for part in head.split(", "):
        stripped = part.strip()
        match = re.fullmatch(r"(\d+) (\w+)", stripped)
        if match is None:
            problems.append(f"unparseable summary clause: {stripped!r}")
            continue
        word = match.group(2)
        if word not in _KNOWN_SUMMARY_CLAUSE_WORDS:
            problems.append(f"unknown summary clause: {word!r}")
    return problems


def test_the_summary_line_grammar_flags_unknown_clauses() -> None:
    assert _summary_clauses("3 failed, 3980 passed, 1 skipped in 4063.47s (1:07:43)") == {
        "failed": 3,
        "passed": 3980,
        "skipped": 1,
    }
    assert _summary_line_problems("3 failed, 3980 passed, 1 skipped, 5 warnings in 4.00s") == []

    for line, word in (
        ("1 failed, 2 passed, 1 error in 3.00s", "error"),
        ("2 passed, 1 xfailed in 1.00s", "xfailed"),
        ("2 passed, 1 xpassed in 1.00s", "xpassed"),
        ("2 passed, 3 deselected in 1.00s", "deselected"),
    ):
        problems = _summary_line_problems(line)
        assert problems != [], line
        assert any(word in problem for problem in problems), (line, problems)


# ---------------------------------------------------------------------------------------------
# 27-14 (R27-01): the re-certification's gate-projection design (T-27-92) and the ruled-text
# citation check for DI-25-03b's developer resolution (T-27-91). Design decisions 1-3,
# 27-14-PLAN.md. Pins a design, not a defect: the live item set and every UNFIXED question must
# stay exactly what the developer ruled from, so the committed ruled record needs no edit.
# ---------------------------------------------------------------------------------------------


def _gate_projection_problems(live: dict, gate_time: dict) -> list[str]:
    """Pure: every drift between `live` (the certification as it stands now) and `gate_time` (the
    certification the developer ruled from, at `RULING_RECORD_COMMIT`) that the gate-time ruled
    record cannot survive unedited -- a changed `all_item_ids` set, a gate-time close-run failure
    whose live entry (`resolution` removed) no longer matches it, or a changed UNFIXED question.
    Empty over an honest re-certification."""
    problems: list[str] = []

    live_ids = all_item_ids(live)
    gate_ids = all_item_ids(gate_time)
    if live_ids != gate_ids:
        problems.append(f"all_item_ids {live_ids} != {gate_ids}")

    live_by_id = {failure["failure_id"]: failure for failure in live["close_run_failures"]}
    for failure in gate_time["close_run_failures"]:
        failure_id = failure["failure_id"]
        live_failure = live_by_id.get(failure_id)
        if live_failure is None:
            problems.append(f"{failure_id}: missing from the live certification")
            continue
        projected = {key: value for key, value in live_failure.items() if key != "resolution"}
        if projected != failure:
            problems.append(f"{failure_id}: live entry (resolution removed) != gate-time entry")

    for item_id in unfixed_item_ids(gate_time):
        live_question = question_text(item_id, live, {}, [])
        gate_question = question_text(item_id, gate_time, {}, [])
        if live_question != gate_question:
            problems.append(f"{item_id}: UNFIXED question changed since the ruling")

    return problems


def test_the_gate_item_set_and_unfixed_questions_are_unchanged_since_the_ruling() -> None:
    assert _gate_projection_problems(_certification(), _gate_time_certification()) == []


def test_the_gate_projection_check_fires_on_a_changed_unfixed_entry() -> None:
    """Every variant is a deep, in-memory copy of the live certification -- nothing is written
    anywhere."""
    gate_time = _gate_time_certification()
    live = _certification()

    reason_altered = json.loads(json.dumps(live))
    victim = next(
        failure
        for failure in reason_altered["close_run_failures"]
        if failure["failure_id"] == "DI-25-03b"
    )
    victim["reason"] = victim["reason"] + " -- altered for the negative control"
    assert _gate_projection_problems(reason_altered, gate_time) != []

    disposition_changed = json.loads(json.dumps(live))
    victim = next(
        failure
        for failure in disposition_changed["close_run_failures"]
        if failure["failure_id"] == "DI-25-03b"
    )
    victim["disposition"] = "FIXED_IN_PHASE_27"
    assert _gate_projection_problems(disposition_changed, gate_time) != []

    ninth_planted = json.loads(json.dumps(live))
    ninth_planted["close_run_failures"].append(
        {
            "failure_id": "PLANTED-09",
            "di_id": "DI-99-99",
            "node_id": "tests/test_planted.py::test_planted",
            "disposition": "UNFIXED_WITHIN_RULES",
            "reason": "planted for the negative control",
            "evidence": "n/a",
        }
    )
    assert _gate_projection_problems(ninth_planted, gate_time) != []


def test_every_certification_resolution_cites_the_developers_ruled_text() -> None:
    certification = _certification()
    with_resolution = [
        failure for failure in certification["close_run_failures"] if "resolution" in failure
    ]
    assert with_resolution, "no live failure carries a resolution"

    for failure in with_resolution:
        resolution = failure["resolution"]
        ruling = resolution["ruling"]
        item_id = "UNFIXED-" + failure["failure_id"]
        assert ruling["item"] == item_id, ruling

        record_text = _git_show_text(ruling["ruling_commit"], ruling["path"])
        selection = ruled_selection(record_text).get(item_id)
        assert selection is not None, item_id
        notes = ruled_notes(record_text).get(item_id) or ""
        for commit in resolution["commits"]:
            assert commit[:10] in notes, (commit, notes)

    supersedes = certification["supersedes"]
    cert_ruling = supersedes["cert_ruling"]
    cert_record_text = _git_show_text(cert_ruling["ruling_commit"], cert_ruling["path"])
    assert ruled_selection(cert_record_text).get("CERT") == "Accept as build record"


# ---------------------------------------------------------------------------------------------
# 27-08: the review packet -- pinned questions, option descriptions, and fidelity checks
# ---------------------------------------------------------------------------------------------

_GOLDEN_PACKAGE_PATH: Final[Path] = (
    REPO_ROOT
    / "tests"
    / "fixtures"
    / "demo1a"
    / "golden"
    / "phase26-fixture-repository-run"
    / "package.json"
)

# The two evidence-source classes an acquisition seam exists for today (ACQUIRE-01;
# `demo1a_repository_evidence_provider.py`, `demo1a_platform_evidence_provider.py`).
_REACHABLE_CLASSES: Final[frozenset[str]] = frozenset(
    {"EMS_REPOSITORY_EVIDENCE", "EMS_PLATFORM_EVIDENCE"}
)

# The four controls whose sole evidence-source class carries no acquisition seam (measured against
# the approved profile below; restated here only as the design decision's own worked example, never
# read by a check in place of the derivation).
_FOUR_SEAM_CONTROL_IDS: Final[tuple[str, ...]] = (
    "EMS-CTRL-030",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
)

# Design decision 1 (27-08-PLAN.md): each pinned item's question, exactly as it will be asked.
# `{p23_7_sentence}` is filled by `question_text`, never typed into the packet by hand.
QUESTIONS: Final[dict[str, str]] = {
    "CERT": (
        "Do you accept the DEMO-1A certification package "
        "(docs/demo1a/DEMO_1A_CERTIFICATION.json, its generated view, and the certifying "
        "measurement docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json) as a record of the verified "
        "build? It certifies the build, never any target's compliance. Your answer here does not "
        "change how any other item is asked or recorded. (27-REVIEW-PACKET.md § CERT)"
    ),
    "TARGET": (
        "Which repository is DEMO-1B's single target? § TARGET states the criteria it must "
        "meet. To name one, choose Other and type it: it is recorded verbatim, and no agent "
        "verifies, looks up, resolves or contacts it. (27-REVIEW-PACKET.md § TARGET)"
    ),
    "SHA": (
        "Which exact commit of that repository does DEMO-1B assess? The criterion is a full "
        "40-hex commit SHA. To give it, choose Other and type it: it is recorded verbatim and "
        "never resolved against any repository. (27-REVIEW-PACKET.md § SHA)"
    ),
    "OWNER": (
        "What evidence shows the target's owner approved the DEMO-1B run? § OWNER states "
        "what counts. To give it, choose Other and type it: it is recorded verbatim and never "
        "verified or followed up by an agent. (27-REVIEW-PACKET.md § OWNER)"
    ),
    "PROFILE": (
        "Which supported-control profile should DEMO-1B run? Each option's excluded controls, "
        "and how they would resolve, are in § PROFILE, measured from the approved profile and "
        "the fixture golden. No option carries a preference. (27-REVIEW-PACKET.md § PROFILE)"
    ),
    "CLASSES": (
        "Which evidence-source classes may DEMO-1B acquire? § CLASSES cites, per class, what "
        "acquisition exists in this codebase and what is not verified about a read-only GitHub API "
        "run. No option carries a preference. (27-REVIEW-PACKET.md § CLASSES)"
    ),
    "AUTHZ": (
        "Do you adopt the agent-drafted single-use authorization in § AUTHZ? Adopting it is "
        "your act. If the target repository, commit SHA and owner approval are not all named at "
        "this gate, an adopted authorization is recorded as incomplete and is not valid until a "
        "later ruling binds them (D27-09). For Adopt with edits, give your edited wording; it is "
        "recorded verbatim. (27-REVIEW-PACKET.md § AUTHZ)"
    ),
    "SCOPE": (
        "Do you adopt the agent-drafted CLAUDE.md Scope amendment in § SCOPE, for v4.1's "
        "opening? CLAUDE.md is not edited in v4.0, whatever you choose. For Adopt with edits, "
        "give your edited wording; it is recorded verbatim. (27-REVIEW-PACKET.md § SCOPE)"
    ),
    "P23-5": (
        "Not a DEMO-1B precondition. Should the EMS authority request register "
        "(docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md) be sent, and if so, to whom? Hayes wrote "
        "it; sending it is not Hayes's act. (27-REVIEW-PACKET.md § P23-5)"
    ),
    "P23-6A": (
        "Not a DEMO-1B precondition. May any later phase draw on an origin/main row? No v4.0 "
        "phase has drawn on one. (27-REVIEW-PACKET.md § P23-6A)"
    ),
    "P23-6B": (
        "Not a DEMO-1B precondition. Should RECORDED_EMS_PIN be retired in favour of one "
        "milestone-wide pin record? (27-REVIEW-PACKET.md § P23-6B)"
    ),
    "P23-7": (
        "Not a DEMO-1B precondition. Do you accept the risk acceptances rated high or above that "
        "are listed in § P23-7? {p23_7_sentence} (27-REVIEW-PACKET.md § P23-7)"
    ),
}

_UNFIXED_QUESTION_TEMPLATE: Final[str] = (
    "The certifying run still fails {node_id} ({failure_id}), which Phase 27 could not fix "
    "within the rules: {reason} How is it handled? (27-REVIEW-PACKET.md § UNFIXED-{failure_id})"
)

# Design decision 2 (27-08-PLAN.md): pinned, verbatim option descriptions for every item whose
# labels are not generated from the records. PROFILE and CLASSES are generated by
# `option_descriptions` below, from the approved profile and the fixture golden.
OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
    "CERT": {
        "Accept as build record": (
            "Accepted as a record of the verified DEMO-1A build; not a compliance claim about "
            "any target."
        ),
        "Reject": (
            "Recorded verbatim; say why in the notes. Every other item is still asked "
            "(D27-03, D27-04)."
        ),
    },
    "TARGET": {
        "Leave unnamed for now": "Recorded NOT NAMED. v4.1 cannot open until it is named.",
        "Type it via Other": (
            "Choose Other and type the value; it is recorded verbatim, never verified or "
            "contacted."
        ),
    },
    "AUTHZ": {
        "Adopt as drafted": "The drafted wording becomes yours, as written.",
        "Adopt with edits": (
            "Give your edited wording; it is recorded verbatim and becomes the adopted text."
        ),
        "Not adopt now": "Nothing is adopted; v4.1 cannot open without it.",
    },
    "P23-5": {
        "Do not send now": "The register stays written and unsent.",
        "Send: recipient in Other": (
            "Choose Other and type to whom; it is recorded verbatim. Sending is not an agent's "
            "act."
        ),
    },
    "P23-6A": {
        "None may be drawn on": "Later phases draw on no origin/main row.",
        "Ask per row when needed": (
            "Each row a later phase wants is put to you as its own question."
        ),
    },
    "P23-6B": {
        "Keep RECORDED_EMS_PIN": "The pin constant stays as it is.",
        "Retire for one pin record": (
            "A later phase replaces it with one milestone-wide pin record; nothing changes in "
            "v4.0."
        ),
    },
    "P23-7": {
        "Accept as listed": "The listed acceptances are accepted, as listed.",
        "Reject as listed": "The listed acceptances are rejected; say why in the notes.",
    },
}
OPTION_DESCRIPTIONS["SHA"] = dict(OPTION_DESCRIPTIONS["TARGET"])
OPTION_DESCRIPTIONS["OWNER"] = dict(OPTION_DESCRIPTIONS["TARGET"])
OPTION_DESCRIPTIONS["SCOPE"] = dict(OPTION_DESCRIPTIONS["AUTHZ"])

UNFIXED_OPTION_DESCRIPTIONS: Final[dict[str, str]] = {
    "Carry open as disclosed": (
        "The failure stays disclosed in the certification and carries into v4.1."
    ),
    "Authorize a v4.1 fix": "Authorizes planning a fix in v4.1; authorizes no change in v4.0.",
}

_PACKET_ITEM_TOKEN_RE: Final[re.Pattern[str]] = re.compile(
    r"^(#{2,3}) (CERT|TARGET|SHA|OWNER|PROFILE|CLASSES|AUTHZ|SCOPE|P23-5|P23-6A|P23-6B|P23-7|"
    r"UNFIXED-\S+?)(?:\s|$)",
    re.MULTILINE,
)


def _golden_package() -> dict:
    return json.loads(_GOLDEN_PACKAGE_PATH.read_bytes().decode("utf-8"))


def _profile_control_ids_by_class(profile: dict) -> dict[str, tuple[str, ...]]:
    """Pure: each evidence_source_class -> the sorted control ids that carry it. Every approved
    control carries exactly one class (proven by `test_the_profile_labels_state_the_measured_
    counts`); this walk asserts that shape again rather than assuming it."""
    by_class: dict[str, list[str]] = {}
    for control in profile["controls"]:
        classes = control["evidence_source_classes"]
        assert len(classes) == 1, control
        by_class.setdefault(classes[0], []).append(control["control_id"])
    return {cls: tuple(sorted(ids)) for cls, ids in by_class.items()}


def _excluded_control_ids(profile: dict, *, classes: frozenset[str]) -> tuple[str, ...]:
    """Pure: the sorted control ids whose sole evidence-source class is not in `classes`."""
    by_class = _profile_control_ids_by_class(profile)
    return tuple(
        sorted(
            control_id
            for cls, ids in by_class.items()
            if cls not in classes
            for control_id in ids
        )
    )


def _format_control_id_list(ids: tuple[str, ...]) -> str:
    """Pure: `('EMS-CTRL-030', 'EMS-CTRL-052')` -> `'EMS-CTRL-030, 052'` -- the first id whole, the
    rest by their numeric suffix, matching design decision 2's own worked example verbatim."""
    ordered = sorted(ids)
    first, *rest = ordered
    return ", ".join([first, *(control_id.removeprefix("EMS-CTRL-") for control_id in rest)])


def _four_seam_sentence(profile: dict, golden: dict) -> str:
    """Pure: design decision 2's four-seam sentence, generated from the fixture golden and the
    profile -- never hand-typed twice."""
    no_seam_ids = _excluded_control_ids(profile, classes=_REACHABLE_CLASSES)
    total = len(profile["controls"])
    unsupported = golden["per_state_counts"]["UNSUPPORTED"]
    assert unsupported == total, (unsupported, total)
    return (
        f"In the fixture golden all {total} resolve UNSUPPORTED; the four controls with no "
        f"acquisition seam ({_format_control_id_list(no_seam_ids)}) resolve UNSUPPORTED whatever "
        "the transport."
    )


def _subset_sentence() -> str:
    """Pure: design decision 2's subset sentence, written after reading `demo1a_profile_approval_
    gate.py`'s approval binding in source (`_digest_as_ruled`): the approved profile's controls are
    pinned to the digest Phase 23's M2 ruling carried for R1 (21 controls), so a 17- or
    15-control document is not itself an approved profile under that gate."""
    return (
        "demo1a_profile_approval_gate.py's approval chain (_digest_as_ruled) binds the approved "
        "profile's controls to the digest Phase 23's M2 ruling carried for R1 (21 controls); a "
        "17- or 15-control document is not itself an approved profile under that gate. Selecting "
        "this option scopes which of the already-approved 21 controls' results DEMO-1B's run "
        "declares in scope; it does not produce, or require producing, a new approved-profile "
        "document."
    )


def option_descriptions(item_id: str, *, profile: dict, golden: dict) -> dict[str, str]:
    """Pure: `item_id`'s offered option labels mapped to their descriptions, in order. PROFILE and
    CLASSES are generated from `profile` and `golden` (design decision 2); every other item's
    descriptions are the pinned literals above."""
    if item_id.startswith("UNFIXED-"):
        return dict(UNFIXED_OPTION_DESCRIPTIONS)
    if item_id == "PROFILE":
        four_seam = _four_seam_sentence(profile, golden)
        subset = _subset_sentence()
        repo_platform_excluded = _excluded_control_ids(profile, classes=_REACHABLE_CLASSES)
        repo_only_excluded = _excluded_control_ids(
            profile, classes=frozenset({"EMS_REPOSITORY_EVIDENCE"})
        )
        full_label, repo_platform_label, repo_only_label = OFFERED_OPTIONS["PROFILE"]
        return {
            full_label: f"The Phase 23 approved profile, unchanged; excludes none. {four_seam}",
            repo_platform_label: (
                f"Excludes {_format_control_id_list(repo_platform_excluded)}, which are then "
                f"outside the run's declared scope and not assessed. {subset}"
            ),
            repo_only_label: f"Excludes {_format_control_id_list(repo_only_excluded)}. {subset}",
        }
    if item_id == "CLASSES":
        all_label, repo_platform_label, repo_only_label = OFFERED_OPTIONS["CLASSES"]
        no_seam_count = len(set(profile["evidence_source_classes"]) - _REACHABLE_CLASSES)
        return {
            all_label: (
                f"{no_seam_count} of the six classes have no acquisition seam in this codebase "
                "(§ CLASSES)."
            ),
            repo_platform_label: "The two classes Phase 24 built a fixture-backed seam for.",
            repo_only_label: "The repository class alone.",
        }
    return dict(OPTION_DESCRIPTIONS[item_id])


def _p23_7_sentence(threat_rows: list[dict]) -> str:
    """Pure: design decision 1's two filled sentences for {p23_7_sentence}, never typed."""
    assert len(threat_rows) >= 40, len(threat_rows)
    accepted_high = [
        row
        for row in threat_rows
        if row["disposition"] == "accept" and row["severity"] in ("high", "critical")
    ]
    if not accepted_high:
        return (
            "The list is empty: no Phase 27 plan's threat register rates an accepted risk high "
            f"or above ({len(threat_rows)} rows measured), and the Phase 24-26 registers carry no "
            "severity rating."
        )
    ids = ", ".join(row["threat_id"] for row in accepted_high)
    return f"The list: {ids}."


def question_text(
    item_id: str, certification: dict, measurement: dict, threat_rows: list[dict]
) -> str:
    """Pure: `item_id`'s question exactly as it will be asked, every brace filled from the
    committed records, never typed. `measurement` is accepted for a uniform call shape across every
    item, even where today's fixed items do not read it."""
    assert isinstance(measurement, dict)
    if item_id.startswith("UNFIXED-"):
        failure_id = _unfixed_failure_id(item_id)
        failure = next(
            failure
            for failure in certification["close_run_failures"]
            if failure["failure_id"] == failure_id
        )
        return _UNFIXED_QUESTION_TEMPLATE.format(
            node_id=failure["node_id"], failure_id=failure_id, reason=failure["reason"]
        )
    if item_id == "P23-7":
        return QUESTIONS["P23-7"].format(p23_7_sentence=_p23_7_sentence(threat_rows))
    return QUESTIONS[item_id]


_THREAT_MODEL_START_RE: Final[re.Pattern[str]] = re.compile(r"<threat_model>")
_THREAT_ROW_RE: Final[re.Pattern[str]] = re.compile(
    r"^\| (T-27-\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| (.+) \|$", re.MULTILINE
)


def _last_threat_model_block(text: str) -> str | None:
    """Pure: the **last** `<threat_model>...</threat_model>` block in `text`, or `None`. A plan may
    mention the literal tag earlier in prose (a verify one-liner); taking the first match would
    read that prose instead of the real register."""
    starts = [match.start() for match in _THREAT_MODEL_START_RE.finditer(text)]
    if not starts:
        return None
    start = starts[-1]
    end = text.find("</threat_model>", start)
    if end == -1:
        return None
    return text[start:end]


def phase_twenty_seven_threat_rows() -> list[dict]:
    """Pure (over the committed tree): every STRIDE row of the last `<threat_model>` block of every
    `27-NN-PLAN.md` in this phase directory, in file order. Asserts a total row count of at least
    40, so this parse cannot pass vacuously (design decision 4)."""
    rows: list[dict] = []
    for plan_path in sorted(_PHASE_DIR.glob("27-*-PLAN.md")):
        text = plan_path.read_text(encoding="utf-8")
        block = _last_threat_model_block(text)
        if block is None:
            continue
        for match in _THREAT_ROW_RE.finditer(block):
            rows.append(
                {
                    "threat_id": match.group(1),
                    "category": match.group(2).strip(),
                    "component": match.group(3).strip(),
                    "severity": match.group(4).strip(),
                    "disposition": match.group(5).strip(),
                    "mitigation_plan": match.group(6).strip(),
                    "plan": plan_path.name,
                }
            )
    assert len(rows) >= 40, len(rows)
    return rows


def _read_packet() -> str:
    return PACKET_PATH.read_text(encoding="utf-8")


def _section_body(lines: list[str], start: int, level: int) -> tuple[str, int]:
    """Pure: the body of the heading at `lines[start]` (of `level` `#`s) -- from the next line to
    the line before the next heading of the same or a shallower level, or the end of `lines`."""
    prefixes = tuple(f"{'#' * n} " for n in range(1, level + 1))
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if lines[index].startswith(prefixes):
            end = index
            break
    return "\n".join(lines[start + 1 : end]), end


def _packet_sections(text: str) -> dict[str, str]:
    """Pure: every heading in `text` whose token is a checkpoint item id, keyed by id, holding the
    section body. An id that heads more than one section (the compact `### <Id>` entry under
    '## Questions as they will be asked', and the fuller `## <Id> ...` material section) keeps its
    **last** section's body, since every material section is written after the compact one
    (the pinned section order)."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    sections: dict[str, str] = {}
    for index, line in enumerate(lines):
        match = _PACKET_ITEM_TOKEN_RE.match(line)
        if not match:
            continue
        level = len(match.group(1))
        body, _end = _section_body(lines, index, level)
        sections[match.group(2)] = body
    return sections


def _questions_block(text: str) -> str:
    """Pure: the body of the '## Questions as they will be asked' section alone."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    start = next(
        index
        for index, line in enumerate(lines)
        if line.strip() == "## Questions as they will be asked"
    )
    body, _end = _section_body(lines, start, 2)
    return body


def _question_item_sections(text: str) -> dict[str, str]:
    """Pure: each item's compact `### <Id>` body inside the 'Questions as they will be asked'
    section only -- never a later material `## <Id>` section, even one repeating the id token."""
    block_lines = _questions_block(text).split("\n")
    sections: dict[str, str] = {}
    for index, line in enumerate(block_lines):
        match = re.match(r"^### (\S+)", line)
        if not match:
            continue
        body, _end = _section_body(block_lines, index, 3)
        sections[match.group(1)] = body
    return sections


_QUESTION_AS_ASKED_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Question as asked:\*\* (.+)$")
_OPTIONS_OFFERED_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Options offered, in order:\*\* (.+)$"
)


def _record_asked_question(text: str, item_id: str) -> str | None:
    """Pure: `item_id`'s own 'Question as asked' line from the checkpoint record `text`, or `None`
    when the item's section is not found uniquely or still reads NOT YET ASKED."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    starts = [
        index
        for index, line in enumerate(lines)
        if (match := _ITEM_HEADING_RE.match(line)) and match.group(1) == item_id
    ]
    if len(starts) != 1:
        return None
    start = starts[0]
    end = next(
        (index for index in range(start + 1, len(lines)) if lines[index].startswith("## ")),
        len(lines),
    )
    section = lines[start:end]
    question = next(
        (match.group(1) for line in section if (match := _QUESTION_AS_ASKED_RE.match(line))), None
    )
    if question is None or question.strip() == "NOT YET ASKED":
        return None
    return question


def _option_lines(body: str) -> list[str]:
    """Pure: every `- <label> -- <description>` line in `body`, in the order it appears."""
    return [line for line in body.split("\n") if line.startswith("- ")]


def _packet_fidelity_problems(
    packet_text: str,
    certification: dict,
    measurement: dict,
    profile: dict,
    golden: dict,
    threat_rows: list[dict],
) -> list[str]:
    """Pure: every fidelity problem `packet_text` carries against the committed records. Empty over
    an honest packet. Never reads or writes any file itself -- every input is already loaded."""
    problems: list[str] = []
    ids = all_item_ids(certification)
    question_sections = _question_item_sections(packet_text)
    material_sections = _packet_sections(packet_text)

    for item_id in ids:
        if item_id not in question_sections:
            problems.append(f"{item_id}: missing from the Questions section")
            continue
        body = question_sections[item_id]
        header_line = f"**Header:** {item_header(item_id)}"
        if header_line not in body:
            problems.append(f"{item_id}: header line missing or wrong")
        question_line = (
            f"**Question:** {question_text(item_id, certification, measurement, threat_rows)}"
        )
        if question_line not in body:
            problems.append(f"{item_id}: question line missing or wrong")
        descriptions = option_descriptions(item_id, profile=profile, golden=golden)
        expected_lines = [
            f"- {label} -- {descriptions[label]}" for label in offered_options(item_id)
        ]
        if _option_lines(body) != expected_lines:
            problems.append(f"{item_id}: option lines missing, altered or out of order")

    repo_platform_excluded = _excluded_control_ids(profile, classes=_REACHABLE_CLASSES)
    repo_only_excluded = _excluded_control_ids(
        profile, classes=frozenset({"EMS_REPOSITORY_EVIDENCE"})
    )
    for control_id in {*repo_platform_excluded, *repo_only_excluded}:
        if control_id not in packet_text:
            problems.append(f"{control_id}: excluded control id missing from the packet")

    for item_id in NOT_A_DEMO1B_PRECONDITION_ITEMS:
        if "Not a DEMO-1B precondition." not in material_sections.get(item_id, ""):
            problems.append(f"{item_id}: missing 'Not a DEMO-1B precondition.'")

    return problems


def _synthetic_packet_text(
    certification: dict,
    measurement: dict,
    profile: dict,
    golden: dict,
    threat_rows: list[dict],
) -> str:
    """An in-memory-only, minimal packet carrying exactly what `_packet_fidelity_problems` checks.
    Never written anywhere -- used only so `test_the_packet_fidelity_check_fires_on_a_dropped_or_
    altered_row` can hold before the real packet exists and after, without depending on it."""
    lines = [
        "Prepared by an agent. It rules on nothing.",
        "",
        "## Questions as they will be asked",
        "",
    ]
    for item_id in all_item_ids(certification):
        lines.append(f"### {item_id}")
        lines.append("")
        lines.append(f"**Header:** {item_header(item_id)}")
        lines.append("")
        lines.append(
            f"**Question:** {question_text(item_id, certification, measurement, threat_rows)}"
        )
        lines.append("")
        descriptions = option_descriptions(item_id, profile=profile, golden=golden)
        for label in offered_options(item_id):
            lines.append(f"- {label} -- {descriptions[label]}")
        lines.append("")

    repo_platform_excluded = _excluded_control_ids(profile, classes=_REACHABLE_CLASSES)
    repo_only_excluded = _excluded_control_ids(
        profile, classes=frozenset({"EMS_REPOSITORY_EVIDENCE"})
    )
    lines.append("## PROFILE")
    lines.append("")
    lines.append("Excluded: " + ", ".join({*repo_platform_excluded, *repo_only_excluded}))
    lines.append("")

    for item_id in NOT_A_DEMO1B_PRECONDITION_ITEMS:
        lines.append(f"## {item_id}")
        lines.append("")
        lines.append("Not a DEMO-1B precondition.")
        lines.append("")

    return "\n".join(lines)


# ---------------------------------------------------------------------------------------------
# Tests 20-30 (27-08-PLAN.md's own numbering)
# ---------------------------------------------------------------------------------------------


def test_the_packet_opens_prepared_by_an_agent_ruling_on_nothing() -> None:
    packet_text = _read_packet()
    first_paragraph = packet_text.split("\n\n", 1)[0]
    assert "Prepared by an agent. It rules on nothing." in first_paragraph


def test_the_packet_presents_every_item_with_its_header_question_and_options_verbatim() -> None:
    certification = _certification()
    measurement = _measurement()
    threat_rows = phase_twenty_seven_threat_rows()
    packet_text = _read_packet()
    sections = _question_item_sections(packet_text)
    ids = all_item_ids(certification)
    assert set(sections) == set(ids), set(ids) - set(sections)

    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    profile = gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)
    golden = _golden_package()

    for item_id in ids:
        body = sections[item_id]
        assert f"**Header:** {item_header(item_id)}" in body, item_id
        expected_question = question_text(item_id, certification, measurement, threat_rows)
        assert f"**Question:** {expected_question}" in body, item_id
        descriptions = option_descriptions(item_id, profile=profile, golden=golden)
        expected_lines = [
            f"- {label} -- {descriptions[label]}" for label in offered_options(item_id)
        ]
        assert _option_lines(body) == expected_lines, item_id

    record_text = _read_record()
    for item_id in ids:
        recorded_question = _record_asked_question(record_text, item_id)
        if recorded_question is not None:
            assert recorded_question == question_text(
                item_id, certification, measurement, threat_rows
            )

    assert (
        _packet_fidelity_problems(
            packet_text,
            _gate_time_certification(),
            _gate_time_measurement(),
            profile,
            golden,
            threat_rows,
        )
        == []
    )


def test_the_profile_and_class_sections_list_every_excluded_control() -> None:
    packet_text = _read_packet()
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    profile = gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)
    golden = _golden_package()

    repo_platform_excluded = _excluded_control_ids(profile, classes=_REACHABLE_CLASSES)
    assert set(repo_platform_excluded) == set(_FOUR_SEAM_CONTROL_IDS)
    repo_only_excluded = _excluded_control_ids(
        profile, classes=frozenset({"EMS_REPOSITORY_EVIDENCE"})
    )
    for control_id in {*repo_platform_excluded, *repo_only_excluded}:
        assert control_id in packet_text, control_id

    assert str(golden["per_state_counts"]["UNSUPPORTED"]) in packet_text
    assert "UNSUPPORTED" in packet_text

    certification = _gate_time_certification()
    measurement = _gate_time_measurement()
    threat_rows = phase_twenty_seven_threat_rows()
    assert (
        _packet_fidelity_problems(
            packet_text, certification, measurement, profile, golden, threat_rows
        )
        == []
    )


def test_every_class_placement_cites_its_evidence() -> None:
    packet_text = _read_packet()
    assert "src/hayes_verify/demo1a_repository_evidence_provider.py" in packet_text
    assert "src/hayes_verify/demo1a_platform_evidence_provider.py" in packet_text
    assert "no acquisition seam" in packet_text
    assert "ACQUIRE-01" in packet_text
    assert "not verified" in packet_text


def test_the_packet_names_no_candidate_target() -> None:
    """The forbidden names are built from fragments below, so this test file is not itself a match
    surface for any of them."""
    packet_text = _read_packet().lower()
    fragments = (
        ("diagram", "telerik", "blazor"),
        ("tele", "rik"),
        ("pb", "connect"),
        ("home", "town"),
        ("blu", "to"),
    )
    for parts in fragments:
        forbidden = "".join(parts)
        assert forbidden not in packet_text, forbidden


def test_the_drafts_are_labelled_agent_drafts_and_bind_placeholders() -> None:
    packet_text = _read_packet()
    sections = _packet_sections(packet_text)
    placeholders = (
        "<TARGET as ruled>",
        "<SHA as ruled>",
        "<OWNER as ruled>",
        "<PROFILE as ruled>",
        "<CLASSES as ruled>",
    )
    for item_id in ("AUTHZ", "SCOPE"):
        body = sections[item_id]
        assert "AGENT DRAFT -- NOT ADOPTED" in body, item_id
        for placeholder in placeholders:
            assert placeholder in body, (item_id, placeholder)
    assert "CLAUDE.md is not edited in v4.0" in sections["SCOPE"]


def test_every_phase_twenty_three_item_is_marked_not_a_demo1b_precondition() -> None:
    certification = _certification()
    measurement = _measurement()
    threat_rows = phase_twenty_seven_threat_rows()
    packet_text = _read_packet()
    sections = _packet_sections(packet_text)
    for item_id in NOT_A_DEMO1B_PRECONDITION_ITEMS:
        question = question_text(item_id, certification, measurement, threat_rows)
        assert "Not a DEMO-1B precondition." in question, item_id
        assert "Not a DEMO-1B precondition." in sections[item_id], item_id

    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    profile = gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)
    golden = _golden_package()
    assert (
        _packet_fidelity_problems(
            packet_text,
            _gate_time_certification(),
            _gate_time_measurement(),
            profile,
            golden,
            threat_rows,
        )
        == []
    )


def test_the_high_risk_list_is_derived_from_the_phase_twenty_seven_threat_registers() -> None:
    threat_rows = phase_twenty_seven_threat_rows()
    assert len(threat_rows) >= 40, len(threat_rows)
    accepted_high = [
        row
        for row in threat_rows
        if row["disposition"] == "accept" and row["severity"] in ("high", "critical")
    ]
    packet_text = _read_packet()
    sections = _packet_sections(packet_text)
    if accepted_high:
        for row in accepted_high:
            assert row["threat_id"] in sections["P23-7"], row["threat_id"]
    else:
        assert "list is empty" in sections["P23-7"]


def test_the_cert_section_quotes_the_certifying_summary_line_verbatim() -> None:
    measurement = _gate_time_measurement()
    packet_text = _read_packet()
    assert measurement["full_suite"]["summary_line"] in packet_text
    v3_0_bar = measurement["v3_0_bar"]
    for key in ("passed_not_smaller", "failures_only_the_two_d2_residuals"):
        token = "true" if v3_0_bar[key] else "false"
        assert token in packet_text
    assert "green" not in packet_text.lower()
    assert _cert_bar_problems(packet_text, measurement) == []


def test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row() -> None:
    """In memory. Nothing here reads or writes the committed packet."""
    certification = _certification()
    measurement = _measurement()
    threat_rows = phase_twenty_seven_threat_rows()
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    profile = gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)
    golden = _golden_package()
    args = (certification, measurement, profile, golden, threat_rows)

    honest = _synthetic_packet_text(*args)
    assert _packet_fidelity_problems(honest, *args) == []

    repo_platform_excluded = _excluded_control_ids(profile, classes=_REACHABLE_CLASSES)
    dropped_control = honest.replace(repo_platform_excluded[0], "zzz-dropped-zzz")
    dropped_control_problems = _packet_fidelity_problems(dropped_control, *args)
    assert any(repo_platform_excluded[0] in problem for problem in dropped_control_problems)

    altered_label = honest.replace("Carry open as disclosed", "Carry open, disclosed", 1)
    assert altered_label != honest
    assert _packet_fidelity_problems(altered_label, *args) != []

    ids = all_item_ids(certification)
    victim = next(item_id for item_id in ids if len(offered_options(item_id)) >= 2)
    descriptions = option_descriptions(victim, profile=profile, golden=golden)
    label_a, label_b = offered_options(victim)[0], offered_options(victim)[1]
    line_a = f"- {label_a} -- {descriptions[label_a]}"
    line_b = f"- {label_b} -- {descriptions[label_b]}"
    reordered = honest.replace(f"{line_a}\n{line_b}", f"{line_b}\n{line_a}", 1)
    assert reordered != honest
    assert _packet_fidelity_problems(reordered, *args) != []

    # The **last** occurrence of the phrase is the one in the final material section
    # (`## P23-7`) -- the compact 'Questions as they will be asked' entries, which also carry the
    # phrase as part of their question text, all precede every material section in document order.
    marker = "Not a DEMO-1B precondition."
    last_index = honest.rindex(marker)
    dropped_precondition = honest[:last_index] + honest[last_index + len(marker) :]
    assert dropped_precondition != honest
    assert any(
        "Not a DEMO-1B precondition" in problem
        for problem in _packet_fidelity_problems(dropped_precondition, *args)
    )


def test_the_questions_section_carries_no_recommendation_and_no_percent_sign() -> None:
    packet_text = _read_packet()
    questions_block = _questions_block(packet_text)
    assert not re.search(r"(?i)recommend", questions_block)
    assert "%" not in packet_text


# ---------------------------------------------------------------------------------------------
# 27-11: CR-04 (an unrecorded or altered ruling), CR-05 (the offered options, the selected label
# and the mechanical derivation table), WR-05 (the packet's v3.0-comparison line) and WR-06 (the
# fidelity helper applied to the committed packet)
# ---------------------------------------------------------------------------------------------

# The commit that recorded the developer's thirteen rulings (27-09-SUMMARY.md § Task 2 --
# Checkpoint Status). CLAUDE.md § "Never re-open a genuinely-performed checkpoint" forbids
# un-recording or altering any of them; the checks below compare the record at this commit with
# the record at HEAD and author nothing.
RULING_RECORD_COMMIT: Final[str] = "e92a5c7ad69653a36d3b977fa19e79033edbba5c"

# R27-03 (2): the measurement blob the packet's CERT section was generated from, at
# `RULING_RECORD_COMMIT` -- measured by the planner (27-11-PLAN.md), pinned here so a later
# rewrite of the live measurement (27-16) cannot silently change what this file compares the
# packet with.
PACKET_SOURCE_MEASUREMENT_BLOB: Final[str] = "6fdc060bf55676aa4534a537d9916ee5988e90a6"


def _git_show_text(revision: str, path: str) -> str:
    """Read-only: `path`'s text at `revision`, via `git show` (T-1-11: no verb beyond `show`, no
    write, no lock). Decodes the raw bytes as UTF-8 explicitly (mirrors `_git_show_bytes` in
    `test_demo1a_certification.py`): `subprocess.run(..., text=True)` would decode with this
    process's locale-preferred encoding instead, corrupting the record's own em dashes on
    Windows."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "show", f"{revision}:{path}"],
        capture_output=True,
        check=True,
    )
    return completed.stdout.decode("utf-8")


def _gate_time_certification() -> dict:
    """Pure read-only (R27-03 (2)): the certification record as it stood at
    `RULING_RECORD_COMMIT` -- the record the packet was generated from and the developer ruled on,
    never the live one."""
    path = CERTIFICATION_JSON_PATH.relative_to(REPO_ROOT).as_posix()
    return json.loads(_git_show_text(RULING_RECORD_COMMIT, path))


def _gate_time_measurement() -> dict:
    """Pure read-only (R27-03 (2)): the measurement record as it stood at
    `RULING_RECORD_COMMIT` -- the record the packet's CERT section quotes, never the live one."""
    path = MEASUREMENT_JSON_PATH.relative_to(REPO_ROOT).as_posix()
    return json.loads(_git_show_text(RULING_RECORD_COMMIT, path))


def _record_offered_options_line(text: str, item_id: str) -> str | None:
    """Pure: `item_id`'s own 'Options offered, in order' line from record text `text`, or `None`
    when the item's section is not found uniquely (mirrors `_record_asked_question`, reading
    `_OPTIONS_OFFERED_RE` instead of `_QUESTION_AS_ASKED_RE`)."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    starts = [
        index
        for index, line in enumerate(lines)
        if (match := _ITEM_HEADING_RE.match(line)) and match.group(1) == item_id
    ]
    if len(starts) != 1:
        return None
    start = starts[0]
    end = next(
        (index for index in range(start + 1, len(lines)) if lines[index].startswith("## ")),
        len(lines),
    )
    section = lines[start:end]
    return next(
        (match.group(1) for line in section if (match := _OPTIONS_OFFERED_RE.match(line))), None
    )


def _unrecorded_ruling_problems(then_text: str, now_text: str) -> list[str]:
    """Pure (CR-04; CLAUDE.md § "Never re-open a genuinely-performed checkpoint"): every item
    `ruled_selection(then_text)` reads as ruled, and any difference at `now_text` in its
    selection, its notes (`ruled_notes`), its whole `### Developer Ruling` body (so the
    provenance line is covered), its `Question as asked` line or its `Options offered` line --
    each reported, naming the item. Monotonic: an item unruled at `then_text` may later be ruled
    without being reported here (design decision 1, 27-11-PLAN.md)."""
    problems: list[str] = []
    then_selection = ruled_selection(then_text)
    then_notes = ruled_notes(then_text)
    then_sections = _item_sections(then_text)
    now_selection = ruled_selection(now_text)
    now_notes = ruled_notes(now_text)
    now_sections = _item_sections(now_text)
    for item_id, selected in then_selection.items():
        if selected is None:
            continue
        if now_selection.get(item_id) != selected:
            problems.append(
                f"{item_id}: selection changed since {RULING_RECORD_COMMIT} "
                f"({selected!r} -> {now_selection.get(item_id)!r})"
            )
        if now_notes.get(item_id) != then_notes.get(item_id):
            problems.append(f"{item_id}: notes changed since {RULING_RECORD_COMMIT}")
        if now_sections.get(item_id) != then_sections.get(item_id):
            problems.append(
                f"{item_id}: Developer Ruling body changed since {RULING_RECORD_COMMIT}"
            )
        then_question = _record_asked_question(then_text, item_id)
        now_question = _record_asked_question(now_text, item_id)
        if now_question != then_question:
            problems.append(f"{item_id}: Question as asked changed since {RULING_RECORD_COMMIT}")
        then_options = _record_offered_options_line(then_text, item_id)
        now_options = _record_offered_options_line(now_text, item_id)
        if now_options != then_options:
            problems.append(f"{item_id}: Options offered changed since {RULING_RECORD_COMMIT}")
    return problems


def _offered_and_selected_problems(text: str, certification: dict) -> list[str]:
    """Pure (CR-05): for each item of `all_item_ids(certification)` whose 'Options offered, in
    order' line in `text` is not `NOT YET ASKED`, the line must equal each of
    `offered_options(item_id)`'s labels, backtick-quoted and joined by "; "; for each item
    `ruled_selection` reads as ruled, the selection must be an offered label or `Other`. Each
    problem names its item."""
    problems: list[str] = []
    selections = ruled_selection(text)
    for item_id in all_item_ids(certification):
        options_line = _record_offered_options_line(text, item_id)
        if options_line is not None and options_line != "NOT YET ASKED":
            expected = "; ".join(f"`{label}`" for label in offered_options(item_id))
            if options_line != expected:
                problems.append(
                    f"{item_id}: Options offered line {options_line!r} != {expected!r}"
                )
        selected = selections.get(item_id)
        if selected is not None and selected not in (*offered_options(item_id), "Other"):
            problems.append(f"{item_id}: selected {selected!r} is not an offered label or Other")
    return problems


_DERIVATION_ROW_RE: Final[re.Pattern[str]] = re.compile(
    r"^\| (\S+) \| (.+?) \| (.+) \|$", re.MULTILINE
)


def _derivation_table_problems(text: str, certification: dict) -> list[str]:
    """Pure (CR-05): the '## Disposition derivation (orchestrator, mechanical)' table's rows,
    parsed with `_DERIVATION_ROW_RE` (the header row's id `Item` is skipped by name; the
    separator row's dashes never match the pattern's required space after each pipe), must
    equal, over exactly `all_item_ids(certification)`: the row ids in order,
    `ruled_selection(text)`'s selections and `derive_dispositions(text, certification)`'s
    dispositions (design decision 2, 27-11-PLAN.md)."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    heading = "## Disposition derivation (orchestrator, mechanical)"
    start = next((index for index, line in enumerate(lines) if line.strip() == heading), None)
    if start is None:
        return ["Disposition derivation section missing"]
    body, _end = _section_body(lines, start, 2)

    rows = [
        (match.group(1), match.group(2), match.group(3))
        for match in _DERIVATION_ROW_RE.finditer(body)
        if match.group(1) != "Item"
    ]

    problems: list[str] = []
    expected_ids = list(all_item_ids(certification))
    row_ids = [row[0] for row in rows]
    if row_ids != expected_ids:
        problems.append(f"derivation table ids {row_ids} != {expected_ids}")

    row_selected = {row[0]: row[1] for row in rows}
    expected_selected = ruled_selection(text)
    row_disposition = {row[0]: row[2] for row in rows}
    expected_disposition = derive_dispositions(text, certification)

    for item_id in expected_ids:
        if item_id not in row_selected:
            continue
        if row_selected[item_id] != expected_selected.get(item_id):
            problems.append(
                f"{item_id}: derivation table selection {row_selected[item_id]!r} != "
                f"ruled_selection {expected_selected.get(item_id)!r}"
            )
        if row_disposition[item_id] != expected_disposition.get(item_id):
            problems.append(
                f"{item_id}: derivation table disposition {row_disposition[item_id]!r} != "
                f"derive_dispositions {expected_disposition.get(item_id)!r}"
            )
    return problems


def _cert_bar_problems(packet_text: str, measurement: dict) -> list[str]:
    """Pure (WR-05): the v3.0-comparison line, built exactly as the 27-08 builder builds it from
    `measurement`'s own `v3_0_bar`, must occur as a whole line inside the packet's CERT material
    section, and `measurement["full_suite"]["summary_line"]` must occur in that same section.
    Binds the exact rendered booleans and residual list, never a bare `true`/`false` token
    anywhere in the packet."""
    problems: list[str] = []
    sections = _packet_sections(packet_text)
    cert_section = sections.get("CERT", "")
    v3_0_bar = measurement.get("v3_0_bar", {})
    outside = v3_0_bar.get("failures_outside_the_d2_residuals", [])
    outside_text = ", ".join(outside) if outside else "none"
    expected_line = (
        f"**The v3.0 comparison, as computed:** v3.0 passed {v3_0_bar.get('v3_0_passed')}; "
        "passed_not_smaller is "
        f"{'true' if v3_0_bar.get('passed_not_smaller') else 'false'}; "
        "failures_only_the_two_d2_residuals is "
        f"{'true' if v3_0_bar.get('failures_only_the_two_d2_residuals') else 'false'}; "
        f"failures outside the two D2 residuals: {outside_text}."
    )
    if expected_line not in cert_section.split("\n"):
        problems.append(f"CERT: v3.0 comparison line missing or altered: {expected_line!r}")
    summary_line = measurement.get("full_suite", {}).get("summary_line", "")
    if summary_line and summary_line not in cert_section:
        problems.append(f"CERT: summary line {summary_line!r} not found")
    return problems


def test_no_recorded_ruling_has_been_unrecorded_or_altered_since_the_ruling_commit() -> None:
    """CR-04 (27-REVIEW.md); CLAUDE.md § "Never re-open a genuinely-performed checkpoint".
    Compares the record at `RULING_RECORD_COMMIT` with the record at HEAD and authors nothing.
    Non-vacuity: the pin commit's own record must already carry at least one ruled item."""
    record_rel_path = RECORD_PATH.relative_to(REPO_ROOT).as_posix()
    at_ruling = _git_show_text(RULING_RECORD_COMMIT, record_rel_path)
    ruled_at_pin = {
        item_id: selected
        for item_id, selected in ruled_selection(at_ruling).items()
        if selected is not None
    }
    assert ruled_at_pin, "the ruling commit's own record carries no ruled item"
    assert _unrecorded_ruling_problems(at_ruling, _read_record()) == []


def test_the_unrecorded_ruling_check_fires_on_a_reverted_or_altered_ruling() -> None:
    """CR-04, negative control, in memory only: repro3's exact unrecording of CERT, and one
    altered field each for OWNER (notes), P23-5 (provenance) and SHA (selection) -- each reported,
    naming its item. Never reads the record at any commit but `RULING_RECORD_COMMIT`, never
    writes."""
    record_rel_path = RECORD_PATH.relative_to(REPO_ROOT).as_posix()
    at_ruling = _git_show_text(RULING_RECORD_COMMIT, record_rel_path)
    text = _read_record()

    cert_ruled_lines = (
        '**Option selected (verbatim):** "Accept as build record"\n'
        "**Free-text notes (verbatim):** none\n"
        "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session "
        "on 2026-09-25; not relayed through any subagent."
    )
    assert text.count(cert_ruled_lines) == 1
    unrecorded = text.replace(cert_ruled_lines, NOT_YET_RULED_SENTINEL)
    assert unrecorded != text
    problems = _unrecorded_ruling_problems(at_ruling, unrecorded)
    assert any(problem.startswith("CERT") for problem in problems), problems

    owner_notes_before = (
        '"Developer is the sole owner and committer; approval is this ruling. Dated."'
    )
    owner_notes_after = (
        '"Developer is the sole owner and committer; approval is this ruling. Dated!"'
    )
    assert text.count(owner_notes_before) == 1
    owner_altered = text.replace(owner_notes_before, owner_notes_after)
    assert owner_altered != text
    problems = _unrecorded_ruling_problems(at_ruling, owner_altered)
    assert any(problem.startswith("OWNER") for problem in problems), problems

    p23_5_provenance_before = (
        "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session "
        "on 2026-09-25. It returned this label with no recipient; a follow-up "
        "AskUserQuestion for the recipient was interrupted by the developer before any "
        "answer, so no recipient is recorded. Not relayed through any subagent."
    )
    p23_5_provenance_after = p23_5_provenance_before.replace(
        "Not relayed through any subagent.", "Not relayed through any other subagent."
    )
    assert text.count(p23_5_provenance_before) == 1
    p23_5_altered = text.replace(p23_5_provenance_before, p23_5_provenance_after)
    assert p23_5_altered != text
    problems = _unrecorded_ruling_problems(at_ruling, p23_5_altered)
    assert any(problem.startswith("P23-5") for problem in problems), problems

    sha_ruled_before = (
        '**Option selected (verbatim):** "Other"\n'
        '**Free-text notes (verbatim):** "42aa362c76980a934fbaa470e603b48c7ef4b0b7"'
    )
    sha_ruled_after = (
        '**Option selected (verbatim):** "Leave unnamed for now"\n'
        '**Free-text notes (verbatim):** "42aa362c76980a934fbaa470e603b48c7ef4b0b7"'
    )
    assert text.count(sha_ruled_before) == 1
    sha_altered = text.replace(sha_ruled_before, sha_ruled_after)
    assert sha_altered != text
    problems = _unrecorded_ruling_problems(at_ruling, sha_altered)
    assert any(problem.startswith("SHA") for problem in problems), problems


def test_every_asked_item_records_exactly_its_offered_options_and_an_offered_selection() -> None:
    """CR-05, real: over the committed record, every item's offered-options line equals the
    pinned labels and every selection is an offered label or `Other`."""
    certification = _certification()
    assert _offered_and_selected_problems(_read_record(), certification) == []


def test_the_derivation_table_equals_derive_dispositions_over_the_record() -> None:
    """CR-05, real: the '## Disposition derivation' table's ids, selections and dispositions
    equal `all_item_ids`, `ruled_selection` and `derive_dispositions` over the committed
    record."""
    certification = _certification()
    assert _derivation_table_problems(_read_record(), certification) == []


def test_the_offered_selected_and_table_checks_fire_on_a_tampered_record() -> None:
    """CR-05, negative control, in memory only: repro2's three edits applied one at a time and
    together over the committed text, plus the UNFIXED-DI-25-03b table row dropped. Never
    writes."""
    certification = _certification()
    text = _read_record()

    offered_before = "**Options offered, in order:** `Accept as build record`; `Reject`"
    offered_after = "**Options offered, in order:** `Accept as build record (Recommended)`"
    selection_before = '**Option selected (verbatim):** "Accept as build record"'
    selection_after = '**Option selected (verbatim):** "Accept as build record (Recommended)"'
    row_before = "| CERT | Accept as build record | ACCEPTED |"
    row_after = "| CERT | Accept | ACCEPTED |"
    assert text.count(offered_before) == 1
    assert text.count(selection_before) == 1
    assert text.count(row_before) == 1

    offered_only = text.replace(offered_before, offered_after)
    assert offered_only != text
    assert any(
        problem.startswith("CERT")
        for problem in _offered_and_selected_problems(offered_only, certification)
    )

    selection_only = text.replace(selection_before, selection_after)
    assert selection_only != text
    assert any(
        problem.startswith("CERT")
        for problem in _offered_and_selected_problems(selection_only, certification)
    )
    assert any(
        problem.startswith("CERT")
        for problem in _derivation_table_problems(selection_only, certification)
    )

    table_only = text.replace(row_before, row_after)
    assert table_only != text
    assert any(
        problem.startswith("CERT")
        for problem in _derivation_table_problems(table_only, certification)
    )

    combined = (
        text.replace(offered_before, offered_after)
        .replace(selection_before, selection_after)
        .replace(row_before, row_after)
    )
    assert combined != text
    assert any(
        problem.startswith("CERT")
        for problem in _offered_and_selected_problems(combined, certification)
    )
    assert any(
        problem.startswith("CERT")
        for problem in _derivation_table_problems(combined, certification)
    )

    dropped_row_marker = "| UNFIXED-DI-25-03b | Other | OTHER ("
    row_start = text.index(dropped_row_marker)
    row_end = text.index("\n", row_start)
    dropped_row = text[:row_start] + text[row_end + 1 :]
    assert dropped_row != text
    assert any(
        "derivation table ids" in problem
        for problem in _derivation_table_problems(dropped_row, certification)
    )


def test_the_cert_section_quotes_the_v3_0_comparison_line_exactly() -> None:
    """WR-05, real: the packet's CERT section quotes the exact rendered v3.0-comparison line
    built from the gate-time measurement's own `v3_0_bar` (R27-03 (2)), not any bare
    `true`/`false`."""
    measurement = _gate_time_measurement()
    assert _cert_bar_problems(_read_packet(), measurement) == []


def test_the_cert_bar_check_fires_on_an_altered_comparison_line() -> None:
    """WR-05, negative control, in memory only. Altering the `passed_not_smaller` token inside
    the CERT-section line (other `true` tokens remain elsewhere in the packet) is reported; so is
    removing the line outright."""
    measurement = _gate_time_measurement()
    packet_text = _read_packet()

    line = (
        "**The v3.0 comparison, as computed:** v3.0 passed 2481; passed_not_smaller is true; "
        "failures_only_the_two_d2_residuals is false; failures outside the two D2 residuals: "
        "DI-25-03b."
    )
    assert packet_text.count(line) == 1

    altered = packet_text.replace(
        "passed_not_smaller is true; failures_only_the_two_d2_residuals is false",
        "passed_not_smaller is false; failures_only_the_two_d2_residuals is false",
    )
    assert altered != packet_text
    assert "true" in altered  # other `true` tokens remain in the packet (measured: 5 more)
    assert _cert_bar_problems(altered, measurement) != []

    removed = packet_text.replace(line + "\n", "")
    assert removed != packet_text
    assert _cert_bar_problems(removed, measurement) != []


def test_the_committed_packet_passes_the_fidelity_helper() -> None:
    """WR-06: `_packet_fidelity_problems` applied to the committed packet, against the gate-time
    records the developer ruled from (R27-03 (2)). No failing-first control exists for this: the
    committed packet already passes it; WR-06's negative control is the pre-existing
    `test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row`."""
    certification = _gate_time_certification()
    measurement = _gate_time_measurement()
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    profile = gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)
    golden = _golden_package()
    threat_rows = phase_twenty_seven_threat_rows()
    assert (
        _packet_fidelity_problems(
            _read_packet(), certification, measurement, profile, golden, threat_rows
        )
        == []
    )


def test_the_packet_and_its_source_measurement_are_unchanged_since_the_ruling() -> None:
    """R27-03 (2)'s pin: the packet the developer ruled on stays byte-frozen since
    `RULING_RECORD_COMMIT`, and its source measurement's blob there is the one this file pins."""
    packet_rel_path = PACKET_PATH.relative_to(REPO_ROOT).as_posix()
    measurement_rel_path = MEASUREMENT_JSON_PATH.relative_to(REPO_ROOT).as_posix()
    assert _git_blob("HEAD", packet_rel_path) == _git_blob(RULING_RECORD_COMMIT, packet_rel_path)
    assert (
        _git_blob(RULING_RECORD_COMMIT, measurement_rel_path) == PACKET_SOURCE_MEASUREMENT_BLOB
    )


# ---------------------------------------------------------------------------------------------
# 27-18: GC-CR-01 (Critical), GC-WR-01, GC-WR-02, WR-08 (partial) and GC-IN-02
# (27-REVIEW-GAPCLOSURE.md). Everything below is an addition; no line above this banner is
# touched (G11, R27-01).
# ---------------------------------------------------------------------------------------------

# The ledger's own repository-relative path, read through `_git_show_text` -- never the working
# tree, so a checkout state can never change what these checks bind to.
_LEDGER_REL_PATH: Final[str] = (_PHASE_DIR / "27-RED-OBSERVATIONS.md").relative_to(
    REPO_ROOT
).as_posix()

# The three exact ledger heading lines design decisions 2, 3 and 6 (27-18-PLAN.md) bind to.
_PREDICTION_SECTION_HEADING: Final[str] = (
    "## 27-15 Task 1 -- re-certifying run, preconditions and prediction"
)
_RUN_RESULT_SECTION_HEADING: Final[str] = "## 27-16 Task 1 -- re-certifying run, result"
_REPLAY_SECTION_HEADING: Final[str] = (
    "## 27-16 Task 3 -- fresh replay and the re-certifying measurement record"
)

# GC-CR-01, design decision 3: a replay scenario's own `run_id` is `RUN-` plus the driver's
# `started_at_utc`, compacted (`demo1a_run_entrypoint.build_run_id`).
_RUN_ID_RE: Final[re.Pattern[str]] = re.compile(r"^RUN-(\d{8}T\d{6}Z)-[0-9a-f]{8}$")


def _ledger_section(text: str, heading: str) -> str | None:
    """Pure: `text`'s own section under `heading` -- every line after the line exactly equal to
    `heading`, up to (not including) the next line starting `## ` -- or `None` when `heading` is
    not present as its own line."""
    lines = text.splitlines()
    try:
        start = lines.index(heading)
    except ValueError:
        return None
    section_lines: list[str] = []
    for line in lines[start + 1 :]:
        if line.startswith("## "):
            break
        section_lines.append(line)
    return "\n".join(section_lines)


def _git_rev_list_or_none(revision: str) -> frozenset[str] | None:
    """`_git_rev_list`, wrapped so an unresolvable revision is a named problem for its caller,
    never an exception (T-1-11: the same read-only `rev-list` verb, no write, no lock)."""
    try:
        return _git_rev_list(revision)
    except subprocess.CalledProcessError:
        return None


def _certifying_run_provenance_problems(measurement: dict) -> list[str]:
    """GC-CR-01 (27-REVIEW-GAPCLOSURE.md), design decisions 2-3 (27-18-PLAN.md): every problem in
    binding the certifying run (`run_head`) and the replay (bound to `measured_at_head`) to a
    tree that descends from `certifying_commit`, is reachable from HEAD, has no digested path
    changed since `certifying_commit`, and is bound to the committed ledger through
    `_ledger_binding_problems`. GC-IN-02 (design decision 4): the recorded exit lines against the
    run's own counts. Never raises on a malformed record -- a missing key, an unresolvable
    revision or an unparseable run id is a problem string, never an exception. Empty over an
    honest record."""
    problems: list[str] = []
    certifying_commit = measurement.get("certifying_commit")
    digested_paths = [path for paths in EXPECTED_GROUP_PATHS.values() for path in paths]

    def _suite_leg(field: str) -> None:
        field_value = measurement.get(field)
        if not field_value:
            problems.append(f"{field} is missing")
            return
        ancestors = _git_rev_list_or_none(field_value)
        if ancestors is None:
            problems.append(f"{field} {field_value!r} does not resolve")
            return
        if certifying_commit not in ancestors:
            problems.append(
                f"certifying_commit {certifying_commit!r} is not an ancestor of {field} "
                f"{field_value!r}"
            )
        head_ancestors = _git_rev_list_or_none("HEAD")
        if head_ancestors is None or field_value not in head_ancestors:
            problems.append(f"{field} {field_value!r} is not reachable from HEAD")
        diff = subprocess.run(
            [
                "git",
                "--no-optional-locks",
                "-C",
                str(REPO_ROOT),
                "diff",
                "--name-only",
                certifying_commit,
                field_value,
                "--",
                *digested_paths,
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        changed = [line for line in diff.stdout.splitlines() if line]
        if diff.returncode != 0 or changed:
            problems.append(
                f"{field}: digested path(s) changed since certifying_commit: "
                f"{changed if changed else diff.returncode}"
            )

    _suite_leg("run_head")
    _suite_leg("measured_at_head")

    replay = measurement.get("replay", {})
    measured_at_head = measurement.get("measured_at_head")
    measured_at_head_ct: int | None = None
    successor_ct: int | None = None
    if measured_at_head:
        committer_time = subprocess.run(
            [
                "git",
                "--no-optional-locks",
                "-C",
                str(REPO_ROOT),
                "log",
                "-1",
                "--format=%ct",
                measured_at_head,
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if committer_time.returncode == 0 and committer_time.stdout.strip():
            measured_at_head_ct = int(committer_time.stdout.strip())
        successors = subprocess.run(
            [
                "git",
                "--no-optional-locks",
                "-C",
                str(REPO_ROOT),
                "rev-list",
                "--reverse",
                "--first-parent",
                "--ancestry-path",
                f"{measured_at_head}..HEAD",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        successor_lines = [line for line in successors.stdout.split() if line]
        if successors.returncode == 0 and successor_lines:
            successor_time = subprocess.run(
                [
                    "git",
                    "--no-optional-locks",
                    "-C",
                    str(REPO_ROOT),
                    "log",
                    "-1",
                    "--format=%ct",
                    successor_lines[0],
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            if successor_time.returncode == 0 and successor_time.stdout.strip():
                successor_ct = int(successor_time.stdout.strip())

    for scenario in replay.get("output", {}).get("scenarios", []):
        run_id = scenario.get("run_id", "") or ""
        match = _RUN_ID_RE.match(run_id)
        if not match:
            problems.append(f"run_id {run_id!r} does not match {_RUN_ID_RE.pattern!r}")
            continue
        try:
            instant = (
                datetime.strptime(match.group(1), "%Y%m%dT%H%M%SZ")
                .replace(tzinfo=UTC)
                .timestamp()
            )
        except ValueError:
            problems.append(f"run_id {run_id!r}: unparseable instant")
            continue
        if measured_at_head_ct is not None and instant < measured_at_head_ct:
            problems.append(
                f"run_id {run_id!r}: instant precedes measured_at_head's committer time"
            )
        if successor_ct is not None and instant >= successor_ct:
            problems.append(
                f"run_id {run_id!r}: instant is at or after the first-parent successor's "
                "committer time"
            )

    if replay.get("exit_line") != "EXIT=0":
        problems.append(f"replay.exit_line {replay.get('exit_line')!r} != 'EXIT=0'")

    full_suite = measurement.get("full_suite", {})
    expected_exit_line = "EXIT=1" if full_suite.get("failed", 0) > 0 else "EXIT=0"
    if full_suite.get("exit_line") != expected_exit_line:
        problems.append(
            f"full_suite.exit_line {full_suite.get('exit_line')!r} != {expected_exit_line!r}"
        )

    ledger_text = _git_show_text("HEAD", _LEDGER_REL_PATH)
    problems.extend(_ledger_binding_problems(measurement, ledger_text))

    return problems


def _ledger_binding_problems(measurement: dict, ledger_text: str) -> list[str]:
    """GC-CR-01 (27-REVIEW-GAPCLOSURE.md), design decisions 2-3 (27-18-PLAN.md), pure over its two
    arguments: `run_head` bound in backticks to the `## 27-16 Task 1` ledger section;
    `measured_at_head`, every scenario's `sealed_path_under_run_output_root` and every scenario's
    `replayed_canonical_sha256` bound in backticks to the `## 27-16 Task 3` ledger section. One
    problem per missing value, each naming its own field. Empty when every value is present."""
    problems: list[str] = []

    run_result_section = _ledger_section(ledger_text, _RUN_RESULT_SECTION_HEADING)
    run_head = measurement.get("run_head")
    if run_result_section is None or f"`{run_head}`" not in run_result_section:
        problems.append(
            f"run_head {run_head!r} is not bound in backticks to {_RUN_RESULT_SECTION_HEADING!r}"
        )

    replay_section = _ledger_section(ledger_text, _REPLAY_SECTION_HEADING)
    measured_at_head = measurement.get("measured_at_head")
    if replay_section is None or f"`{measured_at_head}`" not in replay_section:
        problems.append(
            f"measured_at_head {measured_at_head!r} is not bound in backticks to "
            f"{_REPLAY_SECTION_HEADING!r}"
        )

    scenarios = measurement.get("replay", {}).get("output", {}).get("scenarios", [])
    for scenario in scenarios:
        sealed_path = scenario.get("sealed_path_under_run_output_root")
        if replay_section is None or f"`{sealed_path}`" not in replay_section:
            problems.append(
                f"sealed_path_under_run_output_root {sealed_path!r} is not bound in backticks "
                f"to {_REPLAY_SECTION_HEADING!r}"
            )
        canonical_sha = scenario.get("replayed_canonical_sha256")
        if replay_section is None or f"`{canonical_sha}`" not in replay_section:
            problems.append(
                f"replayed_canonical_sha256 {canonical_sha!r} is not bound in backticks to "
                f"{_REPLAY_SECTION_HEADING!r}"
            )

    return problems


def _classification_label_problems(measurement: dict, certification: dict) -> list[str]:
    """GC-WR-01 (27-REVIEW-GAPCLOSURE.md), design decision 5 (27-18-PLAN.md): every failed node
    id's classification label must equal the certification's own `failure_id` for that node id;
    the pinned R27-03 (1) window node id must be classified `MEASUREMENT-RECORD-PENDING`, and no
    other node id may be; every `failure_classification` key must be a failed node id. A
    `DI-26-06-TIMEOUT` label is left to `_measurement_problems`'s own existing branch. Empty over
    an honest record."""
    problems: list[str] = []
    failed_node_ids = measurement.get("full_suite", {}).get("failed_node_ids", [])
    classification = measurement.get("failure_classification", {})
    failure_by_node = {
        failure["node_id"]: failure for failure in certification.get("close_run_failures", [])
    }

    for node_id in failed_node_ids:
        code = classification.get(node_id)
        if code is None or code == "DI-26-06-TIMEOUT":
            continue
        if node_id in _MEASUREMENT_WINDOW_NODE_IDS:
            if code != "MEASUREMENT-RECORD-PENDING":
                problems.append(
                    f"{node_id}: classified {code!r}, the pinned window node id must be "
                    "'MEASUREMENT-RECORD-PENDING'"
                )
            continue
        if code == "MEASUREMENT-RECORD-PENDING":
            problems.append(
                f"{node_id}: classified MEASUREMENT-RECORD-PENDING but is not the pinned "
                "measurement window node id"
            )
            continue
        failure = failure_by_node.get(node_id)
        if failure is None:
            continue
        if code != failure["failure_id"]:
            problems.append(
                f"{node_id}: classified {code!r}, certification names {failure['failure_id']!r}"
            )

    for node_id in classification:
        if node_id not in failed_node_ids:
            problems.append(f"{node_id}: failure_classification key is not a failed node id")

    return problems


def _prediction_section_problems(
    measurement: dict, section: str | None, parent_section: str | None
) -> list[str]:
    """GC-WR-02 (27-REVIEW-GAPCLOSURE.md), design decision 6 (27-18-PLAN.md), pure over its three
    arguments: every problem in `measurement`'s own pre-registered prediction against the ledger
    section text its caller already read. `section` is the `## 27-15 Task 1` section at
    `preconditions.prediction_commit`; `parent_section` is the same section at that commit's
    parent, or `None` when genuinely absent (the healthy state)."""
    problems: list[str] = []

    if section is None:
        problems.append(
            f"prediction_commit: the {_PREDICTION_SECTION_HEADING!r} section is missing at "
            "the prediction commit"
        )
        return problems
    if parent_section is not None:
        problems.append(
            f"prediction_commit: the {_PREDICTION_SECTION_HEADING!r} section is already "
            "present at its parent"
        )

    preconditions = measurement.get("preconditions", {})
    prediction = preconditions.get("prediction", {})

    predicted_summary_line = prediction.get("predicted_summary_line")
    if not predicted_summary_line or f"`{predicted_summary_line}`" not in section:
        problems.append(
            f"predicted_summary_line {predicted_summary_line!r} is not in the section verbatim"
        )

    expected_failed_node_ids = prediction.get("expected_failed_node_ids") or []
    if not expected_failed_node_ids:
        problems.append("expected_failed_node_ids is empty")
    else:
        for node_id in expected_failed_node_ids:
            if f"`{node_id}`" not in section:
                problems.append(
                    f"expected_failed_node_ids: {node_id!r} is not in the section verbatim"
                )

    predicted_window_assertion_line = preconditions.get("predicted_window_assertion_line")
    expected_window_text = f"PREDICTED WINDOW ASSERTION LINE = {predicted_window_assertion_line}"
    if not predicted_window_assertion_line or f"`{expected_window_text}`" not in section:
        problems.append(
            "predicted_window_assertion_line "
            f"{predicted_window_assertion_line!r} is not in the section verbatim"
        )

    head_at_task1 = preconditions.get("head_at_task1")
    if not head_at_task1 or f"`{head_at_task1}`" not in section:
        problems.append(f"head_at_task1 {head_at_task1!r} is not in the section verbatim")

    if prediction.get("di_26_06_timeout_may_appear") and "may also appear" not in section:
        problems.append(
            "di_26_06_timeout_may_appear is true but 'may also appear' is not in the section"
        )

    return problems


def _prediction_text_problems(measurement: dict) -> list[str]:
    """GC-WR-02 (27-REVIEW-GAPCLOSURE.md), design decision 6 (27-18-PLAN.md): reads
    `_LEDGER_REL_PATH` at `preconditions.prediction_commit` and at that commit's parent through
    `_git_show_text`, slices both with `_ledger_section`, and returns the pure
    `_prediction_section_problems`. A `CalledProcessError` reading either revision is a named
    problem, never an exception."""
    prediction_commit = measurement.get("preconditions", {}).get("prediction_commit")
    if not prediction_commit:
        return ["preconditions.prediction_commit is missing"]

    try:
        commit_text = _git_show_text(prediction_commit, _LEDGER_REL_PATH)
    except subprocess.CalledProcessError:
        return [f"prediction_commit {prediction_commit!r}: {_LEDGER_REL_PATH} unreadable"]
    section = _ledger_section(commit_text, _PREDICTION_SECTION_HEADING)

    try:
        parent_text = _git_show_text(f"{prediction_commit}^", _LEDGER_REL_PATH)
    except subprocess.CalledProcessError:
        parent_section = None
    else:
        parent_section = _ledger_section(parent_text, _PREDICTION_SECTION_HEADING)

    return _prediction_section_problems(measurement, section, parent_section)


def test_the_certifying_run_and_the_replay_ran_on_the_recertified_tree() -> None:
    """GC-CR-01 (27-REVIEW-GAPCLOSURE.md), design decisions 2-3 (27-18-PLAN.md). The committed
    record's own `run_head` and `measured_at_head` both descend from `certifying_commit`, are
    both reachable from HEAD, and neither's digested paths differ from `certifying_commit`; the
    replay is bound to `measured_at_head` by its own run ids and by the committed ledger. A guard
    against the new helper being the only thing passing: `_measurement_problems` and
    `_recertification_measurement_problems` are also `[]` on the same record."""
    measurement = _measurement()
    certification = _certification()
    assert _measurement_problems(measurement, certification) == []
    assert _recertification_measurement_problems(measurement, certification) == []
    assert _certifying_run_provenance_problems(measurement) == []


def test_the_provenance_check_fires_on_a_pre_fix_run_or_a_transplanted_replay() -> None:
    """GC-CR-01 (27-REVIEW-GAPCLOSURE.md), design decisions 2-3 (27-18-PLAN.md). Reproduces
    `gc_repro2.py` (in the orchestrator's own session scratchpad) exactly, then isolates every
    leg the reviewer's combined transplant touched. Every variant is a deep, in-memory copy of the
    committed measurement -- nothing is written anywhere."""
    measurement = _measurement()
    certification = _certification()
    superseded_commit = certification["supersedes"]["certifying_commit"]
    old_measurement = json.loads(
        _git_show_text(
            SUPERSEDED_MEASUREMENT_COMMIT, "docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json"
        )
    )

    # (1) gc_repro2's transplant exactly.
    leg1 = json.loads(json.dumps(measurement))
    leg1["replay"] = old_measurement["replay"]
    leg1["run_head"] = superseded_commit
    leg1["measured_at_head"] = superseded_commit
    leg1["preconditions"]["prediction_commit"] = superseded_commit
    problems1 = _certifying_run_provenance_problems(leg1)
    assert any("run_head" in p for p in problems1), problems1
    assert any("measured_at_head" in p for p in problems1), problems1

    # (2) gc_repro2's run_head/prediction_commit set to the pre-fix reference head.
    leg2 = json.loads(json.dumps(measurement))
    leg2["run_head"] = PRE_FIX_REFERENCE_HEAD
    leg2["preconditions"]["prediction_commit"] = PRE_FIX_REFERENCE_HEAD
    problems2 = _certifying_run_provenance_problems(leg2)
    assert any("run_head" in p for p in problems2), problems2
    assert any(
        "tests/test_demo1a_certification_replay.py" in p for p in problems2
    ), problems2

    # (3) gc_repro [A]: leg (2) plus measured_at_head at the pre-fix reference head.
    leg3 = json.loads(json.dumps(leg2))
    leg3["measured_at_head"] = PRE_FIX_REFERENCE_HEAD
    problems3 = _certifying_run_provenance_problems(leg3)
    assert any("measured_at_head" in p for p in problems3), problems3

    # (4) Only `replay` replaced by the superseded record's.
    leg4 = json.loads(json.dumps(measurement))
    leg4["replay"] = old_measurement["replay"]
    problems4 = _certifying_run_provenance_problems(leg4)
    assert any("run_id" in p for p in problems4), problems4

    # (5) measured_at_head set to the record's own run_head.
    leg5 = json.loads(json.dumps(measurement))
    leg5["measured_at_head"] = measurement["run_head"]
    problems5 = _certifying_run_provenance_problems(leg5)
    assert any("run_id" in p for p in problems5), problems5

    # (6) run_head set to an unresolvable revision -- reported, not raised.
    leg6 = json.loads(json.dumps(measurement))
    leg6["run_head"] = "f" * 40
    problems6 = _certifying_run_provenance_problems(leg6)
    assert any("run_head" in p for p in problems6), problems6

    # (7) Scenario 0's run_id moved after the first-parent successor's committer time.
    def _late_run_id(output: dict) -> None:
        output["scenarios"][0]["run_id"] = "RUN-20260926T200300Z-55fedd9c"

    leg7 = json.loads(json.dumps(measurement))
    leg7["replay"] = _mutated_replay(_late_run_id)
    problems7 = _certifying_run_provenance_problems(leg7)
    assert any("run_id" in p for p in problems7), problems7

    # (8) replay.exit_line contradicting the replay driver's own refusal contract.
    leg8 = json.loads(json.dumps(measurement))
    leg8["replay"]["exit_line"] = "EXIT=1"
    problems8 = _certifying_run_provenance_problems(leg8)
    assert any("exit_line" in p for p in problems8), problems8

    # (9) full_suite.exit_line contradicting full_suite.failed > 0.
    leg9 = json.loads(json.dumps(measurement))
    leg9["full_suite"]["exit_line"] = "EXIT=0"
    problems9 = _certifying_run_provenance_problems(leg9)
    assert any("exit_line" in p for p in problems9), problems9

    # (10) The rewritten-run-id transplant: the superseded replay, each scenario's run_id and
    # sealed_path_under_run_output_root replaced by the committed record's, output_sha256
    # recomputed. The existing replay-output check cannot see it.
    transplant_replay = json.loads(json.dumps(old_measurement["replay"]))
    for index, scenario in enumerate(transplant_replay["output"]["scenarios"]):
        committed_scenario = measurement["replay"]["output"]["scenarios"][index]
        scenario["run_id"] = committed_scenario["run_id"]
        scenario["sealed_path_under_run_output_root"] = committed_scenario[
            "sealed_path_under_run_output_root"
        ]
    transplant_replay["output_sha256"] = hashlib.sha256(
        contracts.canonical_json_bytes(transplant_replay["output"]) + b"\n"
    ).hexdigest()
    assert _replay_output_problems(transplant_replay) == []

    leg10 = json.loads(json.dumps(measurement))
    leg10["replay"] = transplant_replay
    problems10 = _certifying_run_provenance_problems(leg10)
    assert any("replayed_canonical_sha256" in p for p in problems10), problems10

    # Isolating legs against the pure `_ledger_binding_problems`, each a single `str.replace`
    # over the committed ledger text.
    ledger_text = _git_show_text("HEAD", _LEDGER_REL_PATH)

    leg11_ledger = ledger_text.replace(measurement["run_head"], "0" * 40)
    problems11 = _ledger_binding_problems(measurement, leg11_ledger)
    assert len(problems11) == 1, problems11
    assert "run_head" in problems11[0], problems11

    leg12_ledger = ledger_text.replace(measurement["measured_at_head"], "0" * 40)
    problems12 = _ledger_binding_problems(measurement, leg12_ledger)
    assert len(problems12) == 1, problems12
    assert "measured_at_head" in problems12[0], problems12

    scenario_0 = measurement["replay"]["output"]["scenarios"][0]
    leg13_ledger = ledger_text.replace(
        scenario_0["sealed_path_under_run_output_root"],
        "RUN-00000000T000000Z-00000000/package.json",
    )
    problems13 = _ledger_binding_problems(measurement, leg13_ledger)
    assert len(problems13) == 1, problems13
    assert "sealed_path_under_run_output_root" in problems13[0], problems13

    leg14_ledger = ledger_text.replace(scenario_0["replayed_canonical_sha256"], "0" * 64)
    problems14 = _ledger_binding_problems(measurement, leg14_ledger)
    assert len(problems14) == 1, problems14
    assert "replayed_canonical_sha256" in problems14[0], problems14

    assert _ledger_binding_problems(measurement, ledger_text) == []
    assert _certifying_run_provenance_problems(measurement) == []


def test_every_failure_label_is_the_certifications_failure_id_for_its_node() -> None:
    """GC-WR-01 (27-REVIEW-GAPCLOSURE.md), design decision 5 (27-18-PLAN.md). The committed
    record's own failure classification labels agree exactly with the certification's own
    `failure_id` for each node, and the pinned window node id carries
    `MEASUREMENT-RECORD-PENDING` -- both on the real record."""
    assert _classification_label_problems(_measurement(), _certification()) == []


def test_the_label_check_fires_on_a_swapped_or_invented_label() -> None:
    """GC-WR-01, design decision 5 (27-18-PLAN.md). Reproduces `gc_repro.py` [B]/[B2], plus the
    window-relabel and extra-key legs the reviewer's sketch did not cover. Every variant is a
    deep, in-memory copy of the committed measurement -- nothing is written anywhere."""
    measurement = _measurement()
    certification = _certification()
    failed_node_ids = measurement["full_suite"]["failed_node_ids"]
    classification = measurement["failure_classification"]
    node_di_26_01 = next(n for n in failed_node_ids if classification[n] == "DI-26-01")
    node_di_26_02 = next(n for n in failed_node_ids if classification[n] == "DI-26-02")

    swapped = json.loads(json.dumps(measurement))
    swapped["failure_classification"][node_di_26_01] = "DI-26-02"
    swapped["failure_classification"][node_di_26_02] = "DI-26-01"
    problems_swapped = _classification_label_problems(swapped, certification)
    assert any("DI-26-01" in p for p in problems_swapped), problems_swapped

    invented = json.loads(json.dumps(measurement))
    invented["failure_classification"][node_di_26_01] = "ANYTHING"
    problems_invented = _classification_label_problems(invented, certification)
    assert any("ANYTHING" in p for p in problems_invented), problems_invented

    window_node_id = _MEASUREMENT_WINDOW_NODE_IDS[0]
    relabelled = json.loads(json.dumps(measurement))
    relabelled["failure_classification"][window_node_id] = "DI-26-01"
    problems_relabelled = _classification_label_problems(relabelled, certification)
    assert any(
        "MEASUREMENT-RECORD-PENDING" in p for p in problems_relabelled
    ), problems_relabelled

    extra_key = json.loads(json.dumps(measurement))
    extra_key["failure_classification"]["tests/test_planted.py::test_planted"] = "DI-26-01"
    problems_extra_key = _classification_label_problems(extra_key, certification)
    assert any("test_planted" in p for p in problems_extra_key), problems_extra_key


def test_the_prediction_is_the_text_committed_at_the_prediction_commit() -> None:
    """GC-WR-02 (27-REVIEW-GAPCLOSURE.md), design decision 6 (27-18-PLAN.md). The committed
    record's own prediction, every expected failed node id, the predicted window assertion line
    and `head_at_task1` all appear verbatim in the `## 27-15 Task 1` ledger section as committed
    at `preconditions.prediction_commit`, and that section is absent at the parent commit."""
    assert _prediction_text_problems(_measurement()) == []


def test_the_prediction_check_fires_on_a_rewritten_prediction() -> None:
    """GC-WR-02, design decision 6 (27-18-PLAN.md). Reproduces `gc_repro.py` [D], plus the node-
    id, window-line, prediction-commit-moved and isolating legs the reviewer's sketch did not
    cover. Every variant is a deep, in-memory copy of the committed measurement -- nothing is
    written anywhere."""
    measurement = _measurement()

    rewritten_summary = json.loads(json.dumps(measurement))
    rewritten_summary["preconditions"]["prediction"]["predicted_summary_line"] = (
        "0 failed, 1 passed"
    )
    rewritten_summary["preconditions"]["prediction"]["expected_failed_node_ids"] = []
    problems_summary = _prediction_text_problems(rewritten_summary)
    assert any("predicted_summary_line" in p for p in problems_summary), problems_summary

    rewritten_node_id = json.loads(json.dumps(measurement))
    node_ids = rewritten_node_id["preconditions"]["prediction"]["expected_failed_node_ids"]
    node_ids[0] = node_ids[0][:-1] + ("0" if node_ids[0][-1] != "0" else "1")
    problems_node_id = _prediction_text_problems(rewritten_node_id)
    assert any(
        "expected_failed_node_ids" in p for p in problems_node_id
    ), problems_node_id

    rewritten_window_line = json.loads(json.dumps(measurement))
    line = rewritten_window_line["preconditions"]["predicted_window_assertion_line"]
    rewritten_window_line["preconditions"]["predicted_window_assertion_line"] = line[
        :-1
    ] + ("0" if line[-1] != "0" else "1")
    problems_window_line = _prediction_text_problems(rewritten_window_line)
    assert any(
        "predicted_window_assertion_line" in p for p in problems_window_line
    ), problems_window_line

    moved_commit = json.loads(json.dumps(measurement))
    moved_commit["preconditions"]["prediction_commit"] = measurement["run_head"]
    problems_moved_commit = _prediction_text_problems(moved_commit)
    assert any(
        "prediction_commit" in p for p in problems_moved_commit
    ), problems_moved_commit

    changed_head_at_task1 = json.loads(json.dumps(measurement))
    head_at_task1 = changed_head_at_task1["preconditions"]["head_at_task1"]
    changed_head_at_task1["preconditions"]["head_at_task1"] = head_at_task1[:-1] + (
        "0" if head_at_task1[-1] != "0" else "1"
    )
    problems_head_at_task1 = _prediction_text_problems(changed_head_at_task1)
    assert len(problems_head_at_task1) == 1, problems_head_at_task1
    assert "head_at_task1" in problems_head_at_task1[0], problems_head_at_task1

    prediction_commit = measurement["preconditions"]["prediction_commit"]
    section = _ledger_section(
        _git_show_text(prediction_commit, _LEDGER_REL_PATH), _PREDICTION_SECTION_HEADING
    )
    assert section is not None
    tampered_section = section.replace("may also appear", "may appear")
    problems_timeout_leg = _prediction_section_problems(measurement, tampered_section, None)
    assert len(problems_timeout_leg) == 1, problems_timeout_leg
    assert "di_26_06_timeout_may_appear" in problems_timeout_leg[0], problems_timeout_leg


# ---------------------------------------------------------------------------------------------
# 27-19 (GC2-CR-01, GC2-WR-01, GC2-WR-02, GC2-IN-01 in the new helpers only). Everything below
# this banner is an addition (G11, R27-01's "No relaxation of any existing assertion"): no line
# above this banner is touched. The 27-18 helpers above this banner (`_ledger_binding_problems`,
# `_prediction_section_problems`, `_prediction_text_problems`,
# `_certifying_run_provenance_problems`) are unedited and still run in their own tests; the strict
# helpers below supersede their ledger-token and prediction-token legs in effect, per
# 27-19-PLAN.md design decision 1. `27-REVIEW-GAPCLOSURE-2.md` round 3 found that the 27-18
# ledger binding is a substring test (`` f"`{value}`" in section ``): a one-character value, or
# text lying between two code spans, satisfies it -- the strict helpers below bind by exact whole
# code span instead (design decision 2).
# ---------------------------------------------------------------------------------------------

_HEX40_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")
_HEX64_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{64}")
_STRICT_RUN_ID_RE: Final[re.Pattern[str]] = re.compile(r"RUN-\d{8}T\d{6}Z-[0-9a-f]{8}")
_PREDICTED_SUMMARY_RE: Final[re.Pattern[str]] = re.compile(
    r"(\d+) failed, (\d+) passed(?:, (\d+) skipped)?"
)
_NUMBERED_NODE_ID_RE: Final[re.Pattern[str]] = re.compile(
    r"^\s+\d+\. `(tests/[^`]+)`$", re.MULTILINE
)
_SEALED_TABLE_ROW_RE: Final[re.Pattern[str]] = re.compile(
    r"^\| `(RUN-\d{8}T\d{6}Z-[0-9a-f]{8})/package\.json` \| `([0-9a-f]{64})` \|$",
    re.MULTILINE,
)


def _code_spans(text: str | None) -> frozenset[str]:
    """Design decision 2 (27-19-PLAN.md), pure: the odd-indexed segments of `text` split on the
    backtick character -- i.e. every whole inline code span, paired whole-section rather than
    per-line so a span that wraps across a line break is still one token -- or the empty set when
    `text` is `None`. A section with an odd backtick count desynchronises this pairing; callers
    report that shape as its own problem rather than trusting the resulting span set."""
    if text is None:
        return frozenset()
    return frozenset(text.split("`")[1::2])


def _strict_ledger_binding_problems(measurement: dict, ledger_text: str) -> list[str]:
    """GC2-CR-01 (27-REVIEW-GAPCLOSURE-2.md), design decision 3 (27-19-PLAN.md), pure over its two
    arguments: supersedes, in effect, the 27-18 `_ledger_binding_problems` for the ledger-token
    leg -- exact whole-code-span, shape-checked binding rather than a substring test. Never
    raises: a missing or malformed value is a problem string, never an exception (GC2-IN-01).
    Every problem starts with the field it names; a 40-hex shape failure reads exactly
    `<field> <value!r> is not a 40-hex commit id`."""
    problems: list[str] = []

    def _hex40_whole_span_problem(
        field: str, value: object, spans: frozenset[str], heading: str
    ) -> str | None:
        if not isinstance(value, str) or not _HEX40_RE.fullmatch(value):
            return f"{field} {value!r} is not a 40-hex commit id"
        if value not in spans:
            return f"{field} {value!r} is not a whole span of {heading!r}"
        return None

    run_result_section = _ledger_section(ledger_text, _RUN_RESULT_SECTION_HEADING)
    if run_result_section is None:
        problems.append(f"{_RUN_RESULT_SECTION_HEADING!r} section is missing")
    elif run_result_section.count("`") % 2:
        problems.append(f"{_RUN_RESULT_SECTION_HEADING!r} section has an unpaired backtick")
    run_result_spans = _code_spans(run_result_section)

    replay_section = _ledger_section(ledger_text, _REPLAY_SECTION_HEADING)
    if replay_section is None:
        problems.append(f"{_REPLAY_SECTION_HEADING!r} section is missing")
    elif replay_section.count("`") % 2:
        problems.append(f"{_REPLAY_SECTION_HEADING!r} section has an unpaired backtick")
    replay_spans = _code_spans(replay_section)

    run_head = measurement.get("run_head")
    problem = _hex40_whole_span_problem(
        "run_head", run_head, run_result_spans, _RUN_RESULT_SECTION_HEADING
    )
    if problem:
        problems.append(problem)

    measured_at_head = measurement.get("measured_at_head")
    problem = _hex40_whole_span_problem(
        "measured_at_head", measured_at_head, replay_spans, _REPLAY_SECTION_HEADING
    )
    if problem:
        problems.append(problem)

    certifying_commit = measurement.get("certifying_commit")
    problem = _hex40_whole_span_problem(
        "certifying_commit", certifying_commit, replay_spans, _REPLAY_SECTION_HEADING
    )
    if problem:
        problems.append(problem)

    full_suite = measurement.get("full_suite")
    if not isinstance(full_suite, dict):
        problems.append("full_suite is missing or not a dict")
        full_suite = {}
    failed = full_suite.get("failed")
    if not isinstance(failed, int) or isinstance(failed, bool):
        problems.append(f"full_suite.failed {failed!r} is not an int")

    replay = measurement.get("replay")
    if not isinstance(replay, dict):
        problems.append("replay is missing or not a dict")
        replay = {}
    output = replay.get("output")
    if not isinstance(output, dict):
        output = {}
    scenarios = output.get("scenarios")
    if not isinstance(scenarios, list) or not scenarios:
        problems.append("replay.output.scenarios is not a non-empty list")
        scenarios = []

    scenario_triples: list[tuple[object, object, object]] = []
    for index, scenario in enumerate(scenarios):
        if not isinstance(scenario, dict):
            problems.append(f"scenario {index}: is not a dict")
            scenario_triples.append((None, None, None))
            continue

        run_id = scenario.get("run_id")
        run_id_valid = isinstance(run_id, str) and bool(_STRICT_RUN_ID_RE.fullmatch(run_id))
        if not run_id_valid:
            problems.append(
                f"scenario {index}: run_id {run_id!r} does not match "
                f"{_STRICT_RUN_ID_RE.pattern!r}"
            )

        sealed_path = scenario.get("sealed_path_under_run_output_root")
        expected_sealed_path = f"{run_id}/package.json" if run_id_valid else None
        if (
            not run_id_valid
            or sealed_path != expected_sealed_path
            or sealed_path not in replay_spans
        ):
            problems.append(
                f"scenario {index}: sealed_path_under_run_output_root {sealed_path!r} != "
                f"{expected_sealed_path!r} or is not a whole span of "
                f"{_REPLAY_SECTION_HEADING!r}"
            )

        digest = scenario.get("replayed_canonical_sha256")
        digest_valid = isinstance(digest, str) and bool(_HEX64_RE.fullmatch(digest))
        if not digest_valid or digest not in replay_spans:
            problems.append(
                f"scenario {index}: replayed_canonical_sha256 {digest!r} is not a 64-hex "
                f"whole span of {_REPLAY_SECTION_HEADING!r}"
            )

        scenario_triples.append((run_id, sealed_path, digest))

    expected_sealed_file_sha256 = [
        {
            "golden_path": scenario.get("golden_path") if isinstance(scenario, dict) else None,
            "sealed_path_under_run_output_root": (
                scenario.get("sealed_path_under_run_output_root")
                if isinstance(scenario, dict)
                else None
            ),
            "sha256": (
                scenario.get("replayed_canonical_sha256")
                if isinstance(scenario, dict)
                else None
            ),
        }
        for scenario in scenarios
    ]
    if replay.get("sealed_file_sha256") != expected_sealed_file_sha256:
        problems.append(
            "replay.sealed_file_sha256 does not equal the scenarios' own golden_path, "
            "sealed_path_under_run_output_root and replayed_canonical_sha256 triples"
        )

    table_rows = _SEALED_TABLE_ROW_RE.findall(replay_section or "")
    if len(set(table_rows)) != len(table_rows):
        problems.append("table row: the sealed-file table rows are not distinct")
    elif len(table_rows) != len(scenario_triples):
        problems.append(
            "table row: the sealed-file table row count differs from the scenario count"
        )
    else:
        expected_triples = [
            (run_id, f"{run_id}/package.json", digest) for run_id, digest in table_rows
        ]
        if scenario_triples != expected_triples:
            problems.append(
                "table row: the scenarios' ordered (run_id, sealed path, digest) triples "
                "differ from the ledger's own sealed-file table rows, in order"
            )

    expected_removed_paths: list[str] = [
        f"evidence/demo1a_runs/{run_id}/package.json" for run_id, _, _ in scenario_triples
    ]
    expected_removed_paths.extend(
        f"evidence/demo1a_runs/{run_id}" for run_id, _, _ in scenario_triples
    )
    expected_removed_paths.append("evidence/demo1a_runs")
    expected_removed_paths.append("evidence")
    if replay.get("removed_paths") != expected_removed_paths:
        problems.append(
            "replay.removed_paths does not equal the scenarios' own run ids' removal paths, "
            "in order"
        )

    return problems


def _strict_prediction_section_problems(measurement: dict, section: str | None) -> list[str]:
    """GC2-WR-01 (27-REVIEW-GAPCLOSURE-2.md), design decision 4 (27-19-PLAN.md), pure over its two
    arguments: supersedes, in effect, the 27-18 `_prediction_section_problems` for the
    prediction-token leg -- exact whole-code-span, shape-checked binding, and exact
    (order-preserving, no-subset, no-superset) node-id-list equality against the section's own
    numbered list. Never raises. Every problem starts with the field it names."""
    problems: list[str] = []
    if section is None:
        problems.append(
            f"prediction_commit: the {_PREDICTION_SECTION_HEADING!r} section is missing at "
            "the prediction commit"
        )
        return problems
    if section.count("`") % 2:
        problems.append(f"{_PREDICTION_SECTION_HEADING!r} section has an unpaired backtick")

    preconditions = measurement.get("preconditions")
    if not isinstance(preconditions, dict):
        preconditions = {}
    prediction = preconditions.get("prediction")
    if not isinstance(prediction, dict):
        prediction = {}
    spans = _code_spans(section)

    head_at_task1 = preconditions.get("head_at_task1")
    if not isinstance(head_at_task1, str) or not _HEX40_RE.fullmatch(head_at_task1):
        problems.append(f"head_at_task1 {head_at_task1!r} is not a 40-hex commit id")
    elif head_at_task1 not in spans:
        problems.append(f"head_at_task1 {head_at_task1!r} is not a whole span of the section")

    predicted_summary_line = prediction.get("predicted_summary_line")
    if not isinstance(predicted_summary_line, str) or not _PREDICTED_SUMMARY_RE.fullmatch(
        predicted_summary_line
    ):
        problems.append(
            f"predicted_summary_line {predicted_summary_line!r} does not match "
            f"{_PREDICTED_SUMMARY_RE.pattern!r}"
        )
    elif predicted_summary_line not in spans:
        problems.append(
            f"predicted_summary_line {predicted_summary_line!r} is not a whole span of "
            "the section"
        )

    expected_failed_node_ids = prediction.get("expected_failed_node_ids")
    if not isinstance(expected_failed_node_ids, list):
        expected_failed_node_ids = []
    numbered_node_ids = _NUMBERED_NODE_ID_RE.findall(section)
    if not numbered_node_ids:
        problems.append("expected_failed_node_ids: the section's own numbered list is empty")
    if expected_failed_node_ids != numbered_node_ids:
        problems.append(
            f"expected_failed_node_ids {expected_failed_node_ids!r} != the section's own "
            f"numbered list {numbered_node_ids!r}"
        )

    predicted_window_assertion_line = preconditions.get("predicted_window_assertion_line")
    expected_window_span = f"PREDICTED WINDOW ASSERTION LINE = {predicted_window_assertion_line}"
    if predicted_window_assertion_line is None or expected_window_span not in spans:
        problems.append(
            "predicted_window_assertion_line "
            f"{predicted_window_assertion_line!r} is not a whole span of the section"
        )

    di_26_06_timeout_may_appear = prediction.get("di_26_06_timeout_may_appear")
    section_says_may_appear = "may also appear" in section
    if not isinstance(di_26_06_timeout_may_appear, bool) or (
        di_26_06_timeout_may_appear != section_says_may_appear
    ):
        problems.append(
            f"di_26_06_timeout_may_appear {di_26_06_timeout_may_appear!r} != "
            f"{section_says_may_appear!r} (the section's own 'may also appear' text)"
        )

    return problems


def _strict_prediction_text_problems(measurement: dict) -> list[str]:
    """GC2-WR-01 (27-REVIEW-GAPCLOSURE-2.md), design decision 4 (27-19-PLAN.md): supersedes, in
    effect, the 27-18 `_prediction_text_problems`. Validates `preconditions.prediction_commit` as
    a 40-hex commit id **before** it reaches any git argv (T-1-11), then reads `_LEDGER_REL_PATH`
    at it through `_git_show_text`, slices with `_ledger_section`, and returns the pure
    `_strict_prediction_section_problems`. A `subprocess.CalledProcessError` reading the revision
    is a named problem, never an exception."""
    preconditions = measurement.get("preconditions")
    if not isinstance(preconditions, dict):
        preconditions = {}
    prediction_commit = preconditions.get("prediction_commit")
    if not isinstance(prediction_commit, str) or not _HEX40_RE.fullmatch(prediction_commit):
        return [f"prediction_commit {prediction_commit!r} is not a 40-hex commit id"]
    try:
        commit_text = _git_show_text(prediction_commit, _LEDGER_REL_PATH)
    except subprocess.CalledProcessError:
        return [f"prediction_commit {prediction_commit!r}: {_LEDGER_REL_PATH} unreadable"]
    section = _ledger_section(commit_text, _PREDICTION_SECTION_HEADING)
    return _strict_prediction_section_problems(measurement, section)


def _prediction_outcome_problems(measurement: dict) -> list[str]:
    """GC2-WR-02 (27-REVIEW-GAPCLOSURE-2.md), design decision 5 (27-19-PLAN.md), pure, never
    raises: compares the pre-registered prediction with the measured `full_suite` outcome. No
    27-18 helper performed this comparison, so nothing is superseded here -- it closes a gap the
    27-18 helpers never addressed. A `DI-26-06-TIMEOUT` failure under
    `tests/test_demo0_terminal_determinism.py::` is admitted, moving one count from passed to
    failed, only when `di_26_06_timeout_may_appear` is `True` (D27-13)."""
    problems: list[str] = []
    preconditions = measurement.get("preconditions")
    if not isinstance(preconditions, dict):
        preconditions = {}
    prediction = preconditions.get("prediction")
    if not isinstance(prediction, dict):
        prediction = {}

    predicted_summary_line = prediction.get("predicted_summary_line")
    match = (
        _PREDICTED_SUMMARY_RE.fullmatch(predicted_summary_line)
        if isinstance(predicted_summary_line, str)
        else None
    )
    if match is None:
        problems.append(
            f"predicted_summary_line {predicted_summary_line!r} does not match "
            f"{_PREDICTED_SUMMARY_RE.pattern!r}"
        )
        return problems
    predicted_failed = int(match.group(1))
    predicted_passed = int(match.group(2))
    predicted_skipped = int(match.group(3)) if match.group(3) is not None else None

    full_suite = measurement.get("full_suite")
    if not isinstance(full_suite, dict):
        full_suite = {}
    failed_node_ids = full_suite.get("failed_node_ids")
    if not isinstance(failed_node_ids, list):
        failed_node_ids = []
    expected_failed_node_ids = prediction.get("expected_failed_node_ids")
    if not isinstance(expected_failed_node_ids, list):
        expected_failed_node_ids = []
    failure_classification = measurement.get("failure_classification")
    if not isinstance(failure_classification, dict):
        failure_classification = {}
    di_26_06_timeout_may_appear = prediction.get("di_26_06_timeout_may_appear")

    for node_id in expected_failed_node_ids:
        if node_id not in failed_node_ids:
            problems.append(f"expected failure {node_id!r} did not occur")

    admitted = 0
    seen: set[str] = set()
    duplicate_found = False
    for node_id in failed_node_ids:
        if node_id in seen:
            duplicate_found = True
        seen.add(node_id)
        if node_id in expected_failed_node_ids:
            continue
        classified_timeout = failure_classification.get(node_id) == "DI-26-06-TIMEOUT"
        in_prefix = isinstance(node_id, str) and node_id.startswith(
            "tests/test_demo0_terminal_determinism.py::"
        )
        if classified_timeout and in_prefix and di_26_06_timeout_may_appear is True:
            admitted += 1
            continue
        problems.append(f"unpredicted failure {node_id!r}")

    if duplicate_found:
        problems.append("full_suite.failed_node_ids contains a duplicate")

    expected_failed = predicted_failed + admitted
    expected_passed = predicted_passed - admitted
    expected_line = f"{expected_failed} failed, {expected_passed} passed"
    if predicted_skipped is not None:
        expected_line += f", {predicted_skipped} skipped"
    duration_re = re.compile(
        re.escape(expected_line) + r" in \d+(?:\.\d+)?s(?: \(\d+:\d{2}:\d{2}\))?"
    )
    summary_line = full_suite.get("summary_line")
    if not isinstance(summary_line, str) or not duration_re.fullmatch(summary_line):
        problems.append(
            f"full_suite.summary_line {summary_line!r} does not match {expected_line!r}"
        )

    failed = full_suite.get("failed")
    if failed != expected_failed:
        problems.append(f"full_suite.failed {failed!r} != {expected_failed}")
    passed = full_suite.get("passed")
    if passed != expected_passed:
        problems.append(f"full_suite.passed {passed!r} != {expected_passed}")
    if predicted_skipped is not None:
        skipped = full_suite.get("skipped")
        if skipped != predicted_skipped:
            problems.append(f"full_suite.skipped {skipped!r} != {predicted_skipped}")

    return problems


def test_the_strict_ledger_binding_holds_on_the_committed_record() -> None:
    """GC2-CR-01 (27-REVIEW-GAPCLOSURE-2.md), design decision 3 (27-19-PLAN.md). The committed
    record's own `run_head`, `measured_at_head`, `certifying_commit`, and every scenario's own
    sealed path and canonical digest, all bind by exact whole code span to the committed ledger."""
    ledger_text = _git_show_text("HEAD", _LEDGER_REL_PATH)
    assert _strict_ledger_binding_problems(_measurement(), ledger_text) == []


def test_the_strict_ledger_binding_fires_on_short_tokens_swapped_digests_and_malformed_records(
    monkeypatch,
) -> None:
    """GC2-CR-01, design decision 3 (27-19-PLAN.md). Reproduces `gc3_repro.py` [A] (all four short
    tokens), the swapped-digest, permutation and duplicated-triple legs, the isolating
    ledger-substitution legs, the unpaired-backtick leg, the `removed_paths` leg and GC2-IN-01's
    never-raises legs ([F], [F2]). Every variant is a deep, in-memory copy of the committed
    measurement or the committed ledger text -- nothing is written anywhere."""
    measurement = _measurement()
    ledger_text = _git_show_text("HEAD", _LEDGER_REL_PATH)
    old_measurement = json.loads(
        _git_show_text(
            SUPERSEDED_MEASUREMENT_COMMIT, "docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json"
        )
    )

    # (1)-(4) gc3_repro.py [A] exactly, once per short token.
    leg_a_zero = None
    for token in ("0", "False", "265", "EXIT=0"):
        leg = json.loads(json.dumps(measurement))
        transplant_replay = json.loads(json.dumps(old_measurement["replay"]))
        for scenario in transplant_replay["output"]["scenarios"]:
            scenario["run_id"] = "RUN-20260926T194800Z-00000000"
            scenario["sealed_path_under_run_output_root"] = token
            scenario["replayed_canonical_sha256"] = token
        leg["replay"] = transplant_replay
        if token == "0":
            leg_a_zero = leg
        problems = _strict_ledger_binding_problems(leg, ledger_text)
        assert any(
            "sealed_path_under_run_output_root" in p for p in problems
        ), (token, problems)
        assert any("replayed_canonical_sha256" in p for p in problems), (token, problems)
    assert leg_a_zero is not None

    # (5) Scenarios 0 and 1 swap `replayed_canonical_sha256`; `sealed_file_sha256` follows.
    leg5 = json.loads(json.dumps(measurement))
    scenarios5 = leg5["replay"]["output"]["scenarios"]
    scenarios5[0]["replayed_canonical_sha256"], scenarios5[1]["replayed_canonical_sha256"] = (
        scenarios5[1]["replayed_canonical_sha256"],
        scenarios5[0]["replayed_canonical_sha256"],
    )
    sealed5 = leg5["replay"]["sealed_file_sha256"]
    sealed5[0]["sha256"], sealed5[1]["sha256"] = sealed5[1]["sha256"], sealed5[0]["sha256"]
    problems5 = _strict_ledger_binding_problems(leg5, ledger_text)
    assert any("table row" in p for p in problems5), problems5

    # (6) `sealed_file_sha256[0].sha256` replaced alone.
    leg6 = json.loads(json.dumps(measurement))
    leg6["replay"]["sealed_file_sha256"][0]["sha256"] = "0" * 64
    problems6 = _strict_ledger_binding_problems(leg6, ledger_text)
    assert any("sealed_file_sha256" in p for p in problems6), problems6

    # (7) Scenario 0's sealed path set to scenario 1's own sealed path.
    leg7 = json.loads(json.dumps(measurement))
    scenarios7 = leg7["replay"]["output"]["scenarios"]
    scenarios7[0]["sealed_path_under_run_output_root"] = scenarios7[1][
        "sealed_path_under_run_output_root"
    ]
    problems7 = _strict_ledger_binding_problems(leg7, ledger_text)
    assert any("sealed_path_under_run_output_root" in p for p in problems7), problems7

    # (8) Scenario 0's run_id set to a malformed value, sealed path following it.
    leg8 = json.loads(json.dumps(measurement))
    scenarios8 = leg8["replay"]["output"]["scenarios"]
    scenarios8[0]["run_id"] = "RUN-X"
    scenarios8[0]["sealed_path_under_run_output_root"] = "RUN-X/package.json"
    problems8 = _strict_ledger_binding_problems(leg8, ledger_text)
    assert any("run_id" in p for p in problems8), problems8

    # (9) `run_head` truncated to its own first 10 characters.
    leg9 = json.loads(json.dumps(measurement))
    leg9["run_head"] = leg9["run_head"][:10]
    problems9 = _strict_ledger_binding_problems(leg9, ledger_text)
    assert any("run_head" in p for p in problems9), problems9

    # (10) `measured_at_head` trivialised.
    leg10 = json.loads(json.dumps(measurement))
    leg10["measured_at_head"] = "0"
    problems10 = _strict_ledger_binding_problems(leg10, ledger_text)
    assert any("measured_at_head" in p for p in problems10), problems10

    # (11) gc3 [F]: `certifying_commit` deleted -- returned, not raised.
    leg11 = json.loads(json.dumps(measurement))
    del leg11["certifying_commit"]
    problems11 = _strict_ledger_binding_problems(leg11, ledger_text)
    assert any("certifying_commit" in p for p in problems11), problems11

    # (12) gc3 [F2]: `full_suite.failed = None` -- returned, not raised.
    leg12 = json.loads(json.dumps(measurement))
    leg12["full_suite"]["failed"] = None
    problems12 = _strict_ledger_binding_problems(leg12, ledger_text)
    assert any("full_suite.failed" in p for p in problems12), problems12

    # (13) `replay.output.scenarios` emptied.
    leg13 = json.loads(json.dumps(measurement))
    leg13["replay"]["output"]["scenarios"] = []
    problems13 = _strict_ledger_binding_problems(leg13, ledger_text)
    assert any("scenarios" in p for p in problems13), problems13

    # (14) The `replay` key deleted -- returned, not raised.
    leg14 = json.loads(json.dumps(measurement))
    del leg14["replay"]
    problems14 = _strict_ledger_binding_problems(leg14, ledger_text)
    assert any("scenarios" in p for p in problems14), problems14

    # Isolating legs, each a single `str.replace` over the committed ledger text.
    leg15_ledger = ledger_text.replace(measurement["run_head"], "0" * 40)
    problems15 = _strict_ledger_binding_problems(measurement, leg15_ledger)
    assert len(problems15) == 1, problems15
    assert "run_head" in problems15[0], problems15

    leg16_ledger = ledger_text.replace(measurement["measured_at_head"], "0" * 40)
    problems16 = _strict_ledger_binding_problems(measurement, leg16_ledger)
    assert len(problems16) == 1, problems16
    assert "measured_at_head" in problems16[0], problems16

    # (17) An unpaired backtick inserted right after the `## 27-16 Task 3` heading line,
    # anchored on newlines so only the heading line itself matches.
    leg17_ledger = ledger_text.replace(
        "\n" + _REPLAY_SECTION_HEADING + "\n",
        "\n" + _REPLAY_SECTION_HEADING + "\n" + chr(96) + "\n",
        1,
    )
    problems17 = _strict_ledger_binding_problems(measurement, leg17_ledger)
    assert any("unpaired backtick" in p for p in problems17), problems17

    # (18) Whole-triple permutation: scenarios and `sealed_file_sha256` both reversed.
    leg18 = json.loads(json.dumps(measurement))
    leg18["replay"]["output"]["scenarios"] = list(
        reversed(leg18["replay"]["output"]["scenarios"])
    )
    leg18["replay"]["sealed_file_sha256"] = list(reversed(leg18["replay"]["sealed_file_sha256"]))
    problems18 = _strict_ledger_binding_problems(leg18, ledger_text)
    assert any("table row" in p for p in problems18), problems18

    # (19) Duplicated triple: scenario 2 replaced by a copy of scenario 0.
    leg19 = json.loads(json.dumps(measurement))
    leg19["replay"]["output"]["scenarios"][2] = json.loads(
        json.dumps(leg19["replay"]["output"]["scenarios"][0])
    )
    leg19["replay"]["sealed_file_sha256"][2] = json.loads(
        json.dumps(leg19["replay"]["sealed_file_sha256"][0])
    )
    problems19 = _strict_ledger_binding_problems(leg19, ledger_text)
    assert any("table row" in p for p in problems19), problems19

    # (20) `replay.removed_paths` replaced by the superseded record's own `removed_paths`.
    leg20 = json.loads(json.dumps(measurement))
    leg20["replay"]["removed_paths"] = old_measurement["replay"]["removed_paths"]
    problems20 = _strict_ledger_binding_problems(leg20, ledger_text)
    assert any("removed_paths" in p for p in problems20), problems20

    # (21) Purity: no unvalidated record value reaches git.
    recorded: list[tuple] = []

    def _raising_recorder(*args, **kwargs):
        recorded.append((args, kwargs))
        raise AssertionError("git was called")

    monkeypatch.setattr(subprocess, "run", _raising_recorder)
    monkeypatch.setitem(globals(), "_git_show_text", _raising_recorder)
    honest_result = _strict_ledger_binding_problems(measurement, ledger_text)
    tampered_result = _strict_ledger_binding_problems(leg_a_zero, ledger_text)
    monkeypatch.undo()
    assert honest_result == [], honest_result
    assert tampered_result != [], tampered_result
    assert recorded == [], recorded

    assert _strict_ledger_binding_problems(_measurement(), ledger_text) == []


def test_the_strict_prediction_binding_holds_on_the_committed_record() -> None:
    """GC2-WR-01 (27-REVIEW-GAPCLOSURE-2.md), design decision 4 (27-19-PLAN.md). The committed
    record's own `head_at_task1`, `predicted_summary_line`, `expected_failed_node_ids`, the
    predicted window assertion line and `di_26_06_timeout_may_appear` all bind by exact whole
    code span (or exact list equality) to the ledger section committed at
    `preconditions.prediction_commit`."""
    assert _strict_prediction_text_problems(_measurement()) == []


def test_the_strict_prediction_binding_fires_on_trivial_tokens_or_a_partial_node_id_list(
    monkeypatch,
) -> None:
    """GC2-WR-01, design decision 4 (27-19-PLAN.md). Reproduces `gc3_repro.py` [B] and [D], plus
    the superset, reversed, flag-only and `prediction_commit`-as-git-argv legs. Every variant is a
    deep, in-memory copy of the committed measurement -- nothing is written anywhere."""
    measurement = _measurement()
    prediction_commit = measurement["preconditions"]["prediction_commit"]
    section = _ledger_section(
        _git_show_text(prediction_commit, _LEDGER_REL_PATH), _PREDICTION_SECTION_HEADING
    )
    assert section is not None

    # gc3 [B] exactly.
    leg_b = json.loads(json.dumps(measurement))
    leg_b["preconditions"]["head_at_task1"] = "0"
    leg_b["preconditions"]["prediction"]["predicted_summary_line"] = "265"
    leg_b["preconditions"]["prediction"]["expected_failed_node_ids"] = ["False"]
    leg_b["preconditions"]["prediction"]["di_26_06_timeout_may_appear"] = False
    problems_b = _strict_prediction_text_problems(leg_b)
    for token in (
        "head_at_task1",
        "predicted_summary_line",
        "expected_failed_node_ids",
        "di_26_06_timeout_may_appear",
    ):
        assert any(token in p for p in problems_b), (token, problems_b)

    # gc3 [D]: only the first predicted node id kept.
    leg_d = json.loads(json.dumps(measurement))
    prediction_d = leg_d["preconditions"]["prediction"]
    prediction_d["expected_failed_node_ids"] = prediction_d["expected_failed_node_ids"][:1]
    problems_d = _strict_prediction_text_problems(leg_d)
    assert any("expected_failed_node_ids" in p for p in problems_d), problems_d

    # A superset: the first node id appended again.
    leg_superset = json.loads(json.dumps(measurement))
    node_ids_superset = leg_superset["preconditions"]["prediction"]["expected_failed_node_ids"]
    node_ids_superset.append(node_ids_superset[0])
    problems_superset = _strict_prediction_text_problems(leg_superset)
    assert any("expected_failed_node_ids" in p for p in problems_superset), problems_superset

    # The list reversed.
    leg_reversed = json.loads(json.dumps(measurement))
    prediction_reversed = leg_reversed["preconditions"]["prediction"]
    prediction_reversed["expected_failed_node_ids"] = list(
        reversed(prediction_reversed["expected_failed_node_ids"])
    )
    problems_reversed = _strict_prediction_text_problems(leg_reversed)
    assert any("expected_failed_node_ids" in p for p in problems_reversed), problems_reversed

    # `di_26_06_timeout_may_appear = False` alone -- exactly one problem.
    leg_flag = json.loads(json.dumps(measurement))
    leg_flag["preconditions"]["prediction"]["di_26_06_timeout_may_appear"] = False
    problems_flag = _strict_prediction_text_problems(leg_flag)
    assert len(problems_flag) == 1, problems_flag
    assert "di_26_06_timeout_may_appear" in problems_flag[0], problems_flag

    # `prediction_commit = "--output=x"`: no unvalidated record value reaches a git argv.
    leg_commit = json.loads(json.dumps(measurement))
    leg_commit["preconditions"]["prediction_commit"] = "--output=x"
    recorded: list[tuple] = []

    def _raising_recorder(*args, **kwargs):
        recorded.append((args, kwargs))
        raise AssertionError("git was called")

    monkeypatch.setattr(subprocess, "run", _raising_recorder)
    monkeypatch.setitem(globals(), "_git_show_text", _raising_recorder)
    problems_commit = _strict_prediction_text_problems(leg_commit)
    monkeypatch.undo()
    assert recorded == [], recorded
    assert any(
        p == "prediction_commit '--output=x' is not a 40-hex commit id" for p in problems_commit
    ), problems_commit

    # Isolating, pure legs.
    tampered_section = section.replace("may also appear", "may appear")
    problems_timeout = _strict_prediction_section_problems(measurement, tampered_section)
    assert len(problems_timeout) == 1, problems_timeout
    assert "di_26_06_timeout_may_appear" in problems_timeout[0], problems_timeout

    problems_empty = _strict_prediction_section_problems({}, section)
    assert problems_empty != [], problems_empty


def test_the_measured_outcome_matches_the_pre_registered_prediction() -> None:
    """GC2-WR-02 (27-REVIEW-GAPCLOSURE-2.md), design decision 5 (27-19-PLAN.md). The committed
    record's own measured `full_suite` figures match the pre-registered prediction exactly, with
    zero `DI-26-06-TIMEOUT` admissions needed."""
    assert _prediction_outcome_problems(_measurement()) == []


def test_the_outcome_check_fires_on_a_diverged_result_and_admits_only_the_d27_13_timeout_variant(
    monkeypatch,
) -> None:
    """GC2-WR-02, design decision 5 (27-19-PLAN.md). Reproduces `gc3_repro.py` [C], plus the
    unpredicted-failure, missing-failure, D27-13-admission and GC2-IN-01 legs. Every variant is a
    deep, in-memory copy of the committed measurement -- nothing is written anywhere."""
    measurement = _measurement()

    # gc3 [C] exactly.
    leg_c = json.loads(json.dumps(measurement))
    leg_c["full_suite"]["summary_line"] = "3 failed, 3990 passed, 1 skipped in 4266.66s (1:11:06)"
    leg_c["full_suite"]["passed"] = 3990
    problems_c = _prediction_outcome_problems(leg_c)
    assert any("summary_line" in p for p in problems_c), problems_c
    assert any("full_suite.passed" in p for p in problems_c), problems_c

    # An unpredicted planted failure appended.
    leg_unpredicted = json.loads(json.dumps(measurement))
    leg_unpredicted["full_suite"]["failed_node_ids"].append("tests/test_planted.py::test_planted")
    problems_unpredicted = _prediction_outcome_problems(leg_unpredicted)
    assert any("unpredicted" in p for p in problems_unpredicted), problems_unpredicted

    # The window node id removed from `failed_node_ids`.
    leg_missing = json.loads(json.dumps(measurement))
    window_node_id = _MEASUREMENT_WINDOW_NODE_IDS[0]
    leg_missing["full_suite"]["failed_node_ids"] = [
        n for n in leg_missing["full_suite"]["failed_node_ids"] if n != window_node_id
    ]
    problems_missing = _prediction_outcome_problems(leg_missing)
    assert any("did not occur" in p for p in problems_missing), problems_missing

    # Positive control (D27-13): an admitted timeout extra.
    timeout_node_id = "tests/test_demo0_terminal_determinism.py::test_planted_timeout"
    leg_timeout = json.loads(json.dumps(measurement))
    leg_timeout["full_suite"]["failed_node_ids"].append(timeout_node_id)
    leg_timeout["failure_classification"][timeout_node_id] = "DI-26-06-TIMEOUT"
    leg_timeout["full_suite"]["summary_line"] = (
        "4 failed, 4040 passed, 1 skipped in 4266.66s (1:11:06)"
    )
    leg_timeout["full_suite"]["failed"] = 4
    leg_timeout["full_suite"]["passed"] = 4040
    assert _prediction_outcome_problems(leg_timeout) == []

    # The same, with the flag false.
    leg_timeout_no_flag = json.loads(json.dumps(leg_timeout))
    leg_timeout_no_flag["preconditions"]["prediction"]["di_26_06_timeout_may_appear"] = False
    problems_no_flag = _prediction_outcome_problems(leg_timeout_no_flag)
    assert any("unpredicted" in p for p in problems_no_flag), problems_no_flag

    # The same, with the node id outside the D27-13 prefix.
    leg_timeout_outside = json.loads(json.dumps(leg_timeout))
    outside_node_id = "tests/test_planted.py::test_planted_timeout"
    leg_timeout_outside["full_suite"]["failed_node_ids"][-1] = outside_node_id
    del leg_timeout_outside["failure_classification"][timeout_node_id]
    leg_timeout_outside["failure_classification"][outside_node_id] = "DI-26-06-TIMEOUT"
    problems_outside = _prediction_outcome_problems(leg_timeout_outside)
    assert any("unpredicted" in p for p in problems_outside), problems_outside

    # `predicted_summary_line = None` -- returned, not raised.
    leg_none = json.loads(json.dumps(measurement))
    leg_none["preconditions"]["prediction"]["predicted_summary_line"] = None
    problems_none = _prediction_outcome_problems(leg_none)
    assert any("predicted_summary_line" in p for p in problems_none), problems_none

    # Purity: no unvalidated record value reaches git.
    recorded: list[tuple] = []

    def _raising_recorder(*args, **kwargs):
        recorded.append((args, kwargs))
        raise AssertionError("git was called")

    monkeypatch.setattr(subprocess, "run", _raising_recorder)
    monkeypatch.setitem(globals(), "_git_show_text", _raising_recorder)
    honest_result = _prediction_outcome_problems(measurement)
    diverged_result = _prediction_outcome_problems(leg_c)
    monkeypatch.undo()
    assert honest_result == [], honest_result
    assert diverged_result != [], diverged_result
    assert recorded == [], recorded


# ---------------------------------------------------------------------------------------------
# 27-20 (GC3-WR-02/T-27-129, GC3-WR-01). Everything below this banner is an addition (G11,
# R27-01's "No relaxation of any existing assertion"): no line above this banner is touched.
# `_prediction_outcome_problems` is superseded in effect, not edited, for the D27-13 cap -- the
# new `_timeout_admission_problems` below runs beside it, in its own tests. `27-SECURITY.md`
# records T-27-129 OPEN: the D27-13 admission above has no cap and no rerun requirement, so five
# planted determinism-file timeouts with `timeout_rerun = None` pass every helper unnoticed. The
# two checks below close that gap (GC3-WR-02, superseding T-27-129's D27-13 half as T-27-139) and
# separately bind `head_at_task1` to git's own first parent of `prediction_commit` (GC3-WR-01).
# ---------------------------------------------------------------------------------------------

# Design decision 2 (27-20-PLAN.md): bound below to the ledger's own D27-13 note at the record's
# own `prediction_commit`, not merely asserted in prose.
_D27_13_TIMEOUT_PREFIX: Final[str] = "tests/test_demo0_terminal_determinism.py::"
_D27_13_MAX_TIMEOUT_ADMISSIONS: Final[int] = 2


def _git_rev_parse_parent(commit: str) -> str:
    """Read-only git (T-1-11): the first parent of `commit`, via `git rev-parse --verify
    <commit>^` (`^` names the first parent; no verb beyond `rev-parse`, no write, no lock, no
    merge verb). Decodes stdout as UTF-8 explicitly, stripped -- mirrors `_git_show_text` above.
    Raises `subprocess.CalledProcessError` when the revision does not resolve (a blob id, or a
    commit with no parent); `_head_at_task1_parent_problems` converts that into a named problem."""
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "rev-parse",
            "--verify",
            f"{commit}^",
        ],
        capture_output=True,
        check=True,
    )
    return completed.stdout.decode("utf-8").strip()


def _timeout_admission_problems(measurement: dict) -> list[str]:
    """GC3-WR-02 (T-27-129), design decision 3 (27-20-PLAN.md), pure, no git, never raises:
    supersedes, in effect, the unbounded D27-13 admission inside `_prediction_outcome_problems`
    (not edited here -- that function still admits any count; this one is the effective cap). An
    admission is every entry of `full_suite.failed_node_ids` that is a `str` and whose
    `failure_classification` value is `DI-26-06-TIMEOUT`, counted independently of the prediction
    and the flag -- a superset of `_prediction_outcome_problems`'s own `admitted`, so this fails
    closed where that helper does not. More than `_D27_13_MAX_TIMEOUT_ADMISSIONS` admissions, one
    outside `_D27_13_TIMEOUT_PREFIX`, or any admission recorded without the D27-13 rerun
    (`command`, `summary_line`, `exit_line`, 27-06-PLAN.md's `timeout_rerun` shape) is a problem
    string, never an exception."""
    problems: list[str] = []
    full_suite = measurement.get("full_suite")
    if not isinstance(full_suite, dict):
        full_suite = {}
    classification = measurement.get("failure_classification")
    if not isinstance(classification, dict):
        classification = {}
    failed_node_ids = full_suite.get("failed_node_ids")
    if not isinstance(failed_node_ids, list):
        problems.append(f"full_suite.failed_node_ids {failed_node_ids!r} is not a list")
        return problems

    admissions = [
        node_id
        for node_id in failed_node_ids
        if isinstance(node_id, str) and classification.get(node_id) == "DI-26-06-TIMEOUT"
    ]

    if len(admissions) > _D27_13_MAX_TIMEOUT_ADMISSIONS:
        problems.append(
            f"DI-26-06-TIMEOUT admissions {len(admissions)} exceed the pre-registered two"
        )

    for node_id in admissions:
        if not node_id.startswith(_D27_13_TIMEOUT_PREFIX):
            problems.append(
                f"DI-26-06-TIMEOUT admission {node_id!r} is outside {_D27_13_TIMEOUT_PREFIX!r}"
            )

    if admissions:
        timeout_rerun = measurement.get("timeout_rerun")
        if not isinstance(timeout_rerun, dict):
            problems.append(f"timeout_rerun {timeout_rerun!r} is not recorded (D27-13)")
        else:
            for key in ("command", "summary_line", "exit_line"):
                value = timeout_rerun.get(key)
                if not isinstance(value, str) or not value.strip():
                    problems.append(f"timeout_rerun.{key} {value!r} is not recorded")
            command = timeout_rerun.get("command")
            if (
                isinstance(command, str)
                and command.strip()
                and "tests/test_demo0_terminal_determinism.py" not in command
            ):
                problems.append(f"timeout_rerun.command {command!r} does not rerun that file")

    return problems


def _head_at_task1_parent_problems(measurement: dict) -> list[str]:
    """GC3-WR-01, design decision 4 (27-20-PLAN.md), never raises. `preconditions.prediction_commit`
    and `preconditions.head_at_task1` are each shape-checked against `_HEX40_RE` before any git
    call; either failure is `<field> <value!r> is not a 40-hex commit id` (both reported if both
    fail), and any shape failure returns without calling git. Then `_git_rev_parse_parent` runs on
    `prediction_commit`; a `subprocess.CalledProcessError` becomes `prediction_commit <value!r>:
    parent unresolvable`. A mismatch with `head_at_task1` is `head_at_task1 <value!r> !=
    prediction_commit^ <parent!r>`. This binds `head_at_task1` to what the `## 27-15 Task 1`
    section says it is -- the HEAD the prediction was committed on -- which the 27-19 whole-span
    check cannot, since that section also carries the pre-fix and re-certifying commits and two
    blob ids as spans."""
    problems: list[str] = []
    preconditions = measurement.get("preconditions")
    if not isinstance(preconditions, dict):
        preconditions = {}
    prediction_commit = preconditions.get("prediction_commit")
    head_at_task1 = preconditions.get("head_at_task1")

    shape_failed = False
    if not isinstance(prediction_commit, str) or not _HEX40_RE.fullmatch(prediction_commit):
        problems.append(f"prediction_commit {prediction_commit!r} is not a 40-hex commit id")
        shape_failed = True
    if not isinstance(head_at_task1, str) or not _HEX40_RE.fullmatch(head_at_task1):
        problems.append(f"head_at_task1 {head_at_task1!r} is not a 40-hex commit id")
        shape_failed = True
    if shape_failed:
        return problems

    try:
        parent = _git_rev_parse_parent(prediction_commit)
    except subprocess.CalledProcessError:
        problems.append(f"prediction_commit {prediction_commit!r}: parent unresolvable")
        return problems

    if head_at_task1 != parent:
        problems.append(f"head_at_task1 {head_at_task1!r} != prediction_commit^ {parent!r}")

    return problems


def test_the_timeout_admissions_hold_on_the_committed_record() -> None:
    """GC3-WR-02 (T-27-129), design decisions 2-3 (27-20-PLAN.md). The committed record's own
    `full_suite.failed_node_ids` carries zero `DI-26-06-TIMEOUT` admissions, so
    `_timeout_admission_problems` is `[]`; the pre-registered cap of two is bound to the ledger's
    own D27-13 note at the record's own `prediction_commit`, never merely asserted in prose."""
    measurement = _measurement()
    assert _timeout_admission_problems(measurement) == []
    assert _D27_13_MAX_TIMEOUT_ADMISSIONS == 2
    prediction_commit = measurement["preconditions"]["prediction_commit"]
    section = _ledger_section(
        _git_show_text(prediction_commit, _LEDGER_REL_PATH), _PREDICTION_SECTION_HEADING
    )
    assert section is not None
    d27_13_note = (
        "Two `TimeoutExpired` failures in "
        "`tests/test_demo0_terminal_determinism.py`"
    )
    assert d27_13_note in section, section


def test_the_timeout_admission_check_caps_two_requires_the_prefix_and_the_rerun(
    monkeypatch,
) -> None:
    """GC3-WR-02 (T-27-129), design decision 3 (27-20-PLAN.md). Reproduces the reviewer's
    gc4_repro_b.py N-G2 (five planted timeouts, `timeout_rerun = None`) exactly, plus three and
    five planted with a full rerun, one and two planted with no rerun, each rerun field missing
    or malformed in turn, a command naming another file, a planted id outside the determinism-file
    prefix, a non-dict `timeout_rerun`, a non-list `full_suite.failed_node_ids`, the positive
    controls, and purity against an unvalidated git call. Every variant is a deep, in-memory copy
    of the committed measurement -- nothing is written anywhere."""
    base = _measurement()

    def planted(k: int, rerun: object) -> dict:
        record = json.loads(json.dumps(base))
        full_suite = record["full_suite"]
        for i in range(k):
            node_id = f"tests/test_demo0_terminal_determinism.py::test_t{i}"
            full_suite["failed_node_ids"].append(node_id)
            record["failure_classification"][node_id] = "DI-26-06-TIMEOUT"
        full_suite["failed"] = 3 + k
        full_suite["passed"] = 4041 - k
        full_suite["summary_line"] = (
            f"{3 + k} failed, {4041 - k} passed, 1 skipped in 4266.66s (1:11:06)"
        )
        record["v3_0_bar"]["failures_outside_the_d2_residuals"].extend(
            ["DI-26-06-TIMEOUT"] * k
        )
        record["timeout_rerun"] = rerun
        return record

    rerun = {
        "command": (
            "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "
            "tests/test_demo0_terminal_determinism.py"
        ),
        "summary_line": "12 passed in 100.00s",
        "exit_line": "EXIT=0",
    }

    # (1) gc4_repro_b.py N-G2 exactly: five planted, `timeout_rerun = None`.
    problems1 = _timeout_admission_problems(planted(5, None))
    assert len(problems1) == 2, problems1
    assert any("exceed the pre-registered two" in p for p in problems1), problems1
    assert any("timeout_rerun" in p for p in problems1), problems1

    # (2) Three planted, a full rerun.
    problems2 = _timeout_admission_problems(planted(3, rerun))
    assert len(problems2) == 1, problems2
    assert "exceed the pre-registered two" in problems2[0], problems2

    # (3) Five planted, a full rerun.
    problems3 = _timeout_admission_problems(planted(5, rerun))
    assert len(problems3) == 1, problems3
    assert "exceed the pre-registered two" in problems3[0], problems3

    # (4) One planted, no rerun.
    problems4 = _timeout_admission_problems(planted(1, None))
    assert len(problems4) == 1, problems4
    assert "timeout_rerun" in problems4[0], problems4

    # (5) Two planted, no rerun.
    problems5 = _timeout_admission_problems(planted(2, None))
    assert len(problems5) == 1, problems5
    assert "timeout_rerun" in problems5[0], problems5

    # (6) One planted, each rerun field missing or malformed in turn.
    leg6_exit = planted(1, dict(rerun))
    leg6_exit["timeout_rerun"]["exit_line"] = None
    problems6_exit = _timeout_admission_problems(leg6_exit)
    assert len(problems6_exit) == 1, problems6_exit
    assert "timeout_rerun.exit_line" in problems6_exit[0], problems6_exit

    leg6_command = planted(1, dict(rerun))
    del leg6_command["timeout_rerun"]["command"]
    problems6_command = _timeout_admission_problems(leg6_command)
    assert len(problems6_command) == 1, problems6_command
    assert "timeout_rerun.command" in problems6_command[0], problems6_command

    leg6_summary = planted(1, dict(rerun))
    leg6_summary["timeout_rerun"]["summary_line"] = "  "
    problems6_summary = _timeout_admission_problems(leg6_summary)
    assert len(problems6_summary) == 1, problems6_summary
    assert "timeout_rerun.summary_line" in problems6_summary[0], problems6_summary

    # (7) One planted, the rerun's own command names another test file.
    leg7 = planted(1, dict(rerun))
    leg7["timeout_rerun"]["command"] = (
        "./.venv/Scripts/python.exe -m pytest -q tests/test_planted.py"
    )
    problems7 = _timeout_admission_problems(leg7)
    assert len(problems7) == 1, problems7
    assert "does not rerun that file" in problems7[0], problems7

    # (8) One planted, its id moved outside the prefix, classification moved with it.
    leg8 = planted(1, dict(rerun))
    outside_id = "tests/test_planted.py::test_planted_timeout"
    planted_id = leg8["full_suite"]["failed_node_ids"][-1]
    leg8["full_suite"]["failed_node_ids"][-1] = outside_id
    del leg8["failure_classification"][planted_id]
    leg8["failure_classification"][outside_id] = "DI-26-06-TIMEOUT"
    problems8 = _timeout_admission_problems(leg8)
    assert len(problems8) == 1, problems8
    assert "is outside" in problems8[0], problems8

    # (9) `timeout_rerun = "x"` -- returned, not raised.
    problems9 = _timeout_admission_problems(planted(1, "x"))
    assert any("timeout_rerun" in p for p in problems9), problems9

    # (10) `full_suite.failed_node_ids = None` -- returned, not raised; `{}` never raises.
    leg10 = json.loads(json.dumps(base))
    leg10["full_suite"]["failed_node_ids"] = None
    problems10 = _timeout_admission_problems(leg10)
    assert any("full_suite.failed_node_ids" in p for p in problems10), problems10
    assert _timeout_admission_problems({}) != []

    # (11) Positive controls: a rerun that names the file, one and two admissions.
    assert _timeout_admission_problems(planted(1, rerun)) == []
    assert _timeout_admission_problems(planted(2, rerun)) == []

    # (12) Purity: no unvalidated record value reaches git, on the honest and a tampered record.
    recorded: list[tuple] = []

    def _raising_recorder(*args, **kwargs):
        recorded.append((args, kwargs))
        raise AssertionError("git was called")

    honest_record = _measurement()
    tampered_record = planted(5, None)
    monkeypatch.setattr(subprocess, "run", _raising_recorder)
    monkeypatch.setitem(globals(), "_git_show_text", _raising_recorder)
    honest_result = _timeout_admission_problems(honest_record)
    tampered_result = _timeout_admission_problems(tampered_record)
    monkeypatch.undo()
    assert honest_result == [], honest_result
    assert tampered_result != [], tampered_result
    assert recorded == [], recorded

    assert _timeout_admission_problems(_measurement()) == []


def test_head_at_task1_is_the_first_parent_of_the_prediction_commit() -> None:
    """GC3-WR-01 (27-20-PLAN.md design decision 4). The committed record's own `head_at_task1`
    equals git's own first parent of `preconditions.prediction_commit`."""
    assert _head_at_task1_parent_problems(_measurement()) == []


def test_the_head_at_task1_check_fires_on_a_non_parent_commit_or_an_unvalidated_value(
    monkeypatch,
) -> None:
    """GC3-WR-01, design decision 4 (27-20-PLAN.md). Reproduces the superseded pre-fix certifying
    commit, the re-certifying commit and a blob id each as `head_at_task1`, a blob id as
    `prediction_commit`, both fields shape-checked before any git call, and GC3-IN-01's
    never-raises legs. Every variant is a deep, in-memory copy of the committed measurement --
    nothing is written anywhere."""
    measurement = _measurement()

    # (1) The superseded pre-fix certifying commit.
    leg1 = json.loads(json.dumps(measurement))
    leg1["preconditions"]["head_at_task1"] = "f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc"
    problems1 = _head_at_task1_parent_problems(leg1)
    assert len(problems1) == 1, problems1
    assert "head_at_task1" in problems1[0], problems1
    assert "prediction_commit^" in problems1[0], problems1

    # (2) The re-certifying commit.
    leg2 = json.loads(json.dumps(measurement))
    leg2["preconditions"]["head_at_task1"] = "11fbac04aa88ff26ef69806fbf4600dddcc2a601"
    problems2 = _head_at_task1_parent_problems(leg2)
    assert len(problems2) == 1, problems2
    assert "head_at_task1" in problems2[0], problems2
    assert "prediction_commit^" in problems2[0], problems2

    # (3) A blob id, 40-hex-shaped but not a commit.
    leg3 = json.loads(json.dumps(measurement))
    leg3["preconditions"]["head_at_task1"] = "c04c2bee21ea13ce853532ffe6af5542fbebf4fd"
    problems3 = _head_at_task1_parent_problems(leg3)
    assert len(problems3) == 1, problems3
    assert "head_at_task1" in problems3[0], problems3
    assert "prediction_commit^" in problems3[0], problems3

    # (4) `prediction_commit` a blob id -- its parent is unresolvable.
    leg4 = json.loads(json.dumps(measurement))
    leg4["preconditions"]["prediction_commit"] = "6c51f98742186ed7d134754932f62792c5c509b0"
    problems4 = _head_at_task1_parent_problems(leg4)
    assert len(problems4) == 1, problems4
    assert "parent unresolvable" in problems4[0], problems4

    # (5) Purity: an unvalidated record value never reaches a git argv.
    recorded: list[tuple] = []

    def _raising_recorder(*args, **kwargs):
        recorded.append((args, kwargs))
        raise AssertionError("git was called")

    monkeypatch.setattr(subprocess, "run", _raising_recorder)
    monkeypatch.setitem(globals(), "_git_show_text", _raising_recorder)

    leg_head_shape = json.loads(json.dumps(measurement))
    leg_head_shape["preconditions"]["head_at_task1"] = "--output=x"
    problems_head_shape = _head_at_task1_parent_problems(leg_head_shape)

    leg_commit_shape = json.loads(json.dumps(measurement))
    leg_commit_shape["preconditions"]["prediction_commit"] = "--output=x"
    problems_commit_shape = _head_at_task1_parent_problems(leg_commit_shape)

    monkeypatch.undo()

    assert any(
        p == "head_at_task1 '--output=x' is not a 40-hex commit id" for p in problems_head_shape
    ), problems_head_shape
    assert any(
        p == "prediction_commit '--output=x' is not a 40-hex commit id"
        for p in problems_commit_shape
    ), problems_commit_shape
    assert recorded == [], recorded

    # (6) `_head_at_task1_parent_problems({})`: both fields missing -- two problems, not raised.
    problems_empty = _head_at_task1_parent_problems({})
    assert len(problems_empty) == 2, problems_empty

    assert _head_at_task1_parent_problems(_measurement()) == []
