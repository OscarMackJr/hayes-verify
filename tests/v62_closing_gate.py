"""Phase 55 closing gate helper (55-02): the 40 pinned items, the ids each covers, the scan of
the committed v6.2 records for carried ids, and (Task 2) the questions, labels, descriptions,
recorded values and ask payloads (D55-05, R55-01, R55-05, R55-07, KGATE-03, KROUTE-01,
KCARRY-01).

Not a test file. It holds no ruling and states or presumes no answer to any item. The questions
are fixed here, verbatim, so nothing can be reworded at ask time; the test file pins every text by
digest. A ruling covers only the ids its question names (D55-05), so COVERS is the contract, and
`inventory_problems` proves it against the carried ids the committed records name.

Pattern of tests/v61_closing_gate.py importing tests/v6_closing_gate.py: the v6.1 names that read
no v6.1-bound global are imported by identity (IMPORTED_FROM_V61); every v6.1 function copied and
adapted here is listed in COPY_ADAPTED with its reason. No v6.1 module is edited or monkeypatched
at import. It imports nothing network-capable; git is read through `subprocess` only.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import v62_closing_gate as g; print(len(g.ITEM_IDS))"
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path
from typing import Final

import v61_closing_gate as g61

# ---------------------------------------------------------------------------------------------
# Names imported from the v6.1 gate module by identity (none reads a v6.1-bound global).
# ---------------------------------------------------------------------------------------------

NOT_RULING_NOW: Final[str] = g61.NOT_RULING_NOW
OTHER_LABEL: Final[str] = g61.OTHER_LABEL
NOT_YET_RULED: Final[str] = g61.NOT_YET_RULED
NOT_YET_ASKED: Final[str] = g61.NOT_YET_ASKED
SYNTHETIC_PROVENANCE_DATE: Final[str] = g61.SYNTHETIC_PROVENANCE_DATE
EM_DASH: Final[str] = g61.EM_DASH
NOTES_ENCODING: Final[str] = g61.NOTES_ENCODING
NOT_REPRESENTABLE: Final[str] = g61.NOT_REPRESENTABLE
REHEARSAL_TEXT: Final[str] = g61.REHEARSAL_TEXT
RUN_ACTION_WORDS: Final[tuple[str, ...]] = g61.RUN_ACTION_WORDS
MORE_RUN_ACTION_WORDS: Final[tuple[str, ...]] = g61.MORE_RUN_ACTION_WORDS
OPENING_COMMIT: Final[str] = g61.OPENING_COMMIT
PREFERENCE_RE: Final[re.Pattern[str]] = g61.PREFERENCE_RE
AGENT_CONCLUSION_PATTERN: Final[re.Pattern[str]] = g61.AGENT_CONCLUSION_PATTERN
REPO_ROOT: Final[Path] = g61.REPO_ROOT
wider_action_hits = g61.wider_action_hits
_id_list = g61._id_list

IMPORTED_FROM_V61: Final[tuple[str, ...]] = (
    "NOT_RULING_NOW",
    "OTHER_LABEL",
    "NOT_YET_RULED",
    "NOT_YET_ASKED",
    "SYNTHETIC_PROVENANCE_DATE",
    "EM_DASH",
    "NOTES_ENCODING",
    "NOT_REPRESENTABLE",
    "REHEARSAL_TEXT",
    "RUN_ACTION_WORDS",
    "MORE_RUN_ACTION_WORDS",
    "OPENING_COMMIT",
    "PREFERENCE_RE",
    "AGENT_CONCLUSION_PATTERN",
    "REPO_ROOT",
    "wider_action_hits",
    "_id_list",
)

# Each v6.1 function copied and adapted here, with the reason it is not imported.
COPY_ADAPTED: Final[dict[str, str]] = {
    "item_question": "v6.1's reads g61.ITEM_TITLES, g61.COVERS and its Phase 51 packet name",
    "no_action_problems": (
        "v6.1's reads g61.INTENT_VALUES, which lacks KEPT and WITHDRAWN"
    ),
}

# ---------------------------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------------------------

_PHASE_NAME: Final[str] = "55-closing-gate-review-packet-governed-suite-blocking-ruling"
PHASE_RELATIVE_DIR: Final[str] = f".planning/phases/{_PHASE_NAME}"
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / _PHASE_NAME
CHECKPOINT_PATH: Final[Path] = PHASE_DIR / "55-CHECKPOINT-CLOSING-GATE.md"
PACKET_NAME: Final[str] = "55-REVIEW-PACKET.md"
PACKET_RELATIVE_PATH: Final[str] = f"{PHASE_RELATIVE_DIR}/{PACKET_NAME}"

# ---------------------------------------------------------------------------------------------
# The items, fixed (D55-05, D55-07, R55-01, R55-05, R55-07)
# ---------------------------------------------------------------------------------------------

FINDING: Final[str] = "FINDING"
PICK: Final[str] = "PICK"
NEXT_PAIR: Final[str] = "NEXT_PAIR"

# D55-07: call 1 holds the gate-shape picks R55-01, R55-05 and R55-07, then V50R3-01.
ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    ("R55_01", "R55_05", "R55_07", "V50R3_01"),
    ("W52_01", "R52_03", "R52_01", "R52_02"),
    ("R53_01", "R53_04", "R53_05", "R53_06"),
    ("R53_07", "EMS53", "T11_HEADROOM", "P54_W1"),
    ("P54_W2", "P54_W4", "G_CR5129", "T_50_98"),
    ("NEXT", "NEXT_NONE", "RUN_FAILED", "RUN_CEILING"),
    ("RUN_STANDBY", "EMS55", "R54_01", "R54_02"),
    ("R54_03", "R54_04", "R54_05", "R54_06"),
    ("R54_07", "R54_08", "R54_09", "R54_10"),
    ("R55_02", "R55_03", "R55_04", "R55_06"),
)
ITEM_IDS: Final[tuple[str, ...]] = tuple(item for call in ASK_CALLS for item in call)

_FINDING_ITEMS: Final[tuple[str, ...]] = (
    "V50R3_01",
    "W52_01",
    "R53_01",
    "EMS53",
    "T11_HEADROOM",
    "P54_W1",
    "P54_W2",
    "P54_W4",
    "G_CR5129",
    "T_50_98",
    "RUN_FAILED",
    "RUN_CEILING",
    "RUN_STANDBY",
    "EMS55",
)
_NEXT_ITEMS: Final[tuple[str, ...]] = ("NEXT", "NEXT_NONE")

ITEM_KINDS: Final[dict[str, str]] = {
    item: (
        FINDING if item in _FINDING_ITEMS else NEXT_PAIR if item in _NEXT_ITEMS else PICK
    )
    for item in ITEM_IDS
}

ITEM_HEADERS: Final[dict[str, str]] = {
    "R55_01": "R55-01",
    "R55_05": "R55-05",
    "R55_07": "R55-07",
    "V50R3_01": "V50R3-01",
    "W52_01": "W52-01",
    "R52_03": "R52-03",
    "R52_01": "R52-01",
    "R52_02": "R52-02",
    "R53_01": "R53-01",
    "R53_04": "R53-04",
    "R53_05": "R53-05",
    "R53_06": "R53-06",
    "R53_07": "R53-07",
    "EMS53": "EMS 53",
    "T11_HEADROOM": "#11 headroom",
    "P54_W1": "54 W1",
    "P54_W2": "54 W2",
    "P54_W4": "54 W4",
    "G_CR5129": "CR5129*",
    "T_50_98": "T-50-98",
    "NEXT": "NEXT",
    "NEXT_NONE": "NEXT_NONE",
    "RUN_FAILED": "Failed ids",
    "RUN_CEILING": "Ceiling",
    "RUN_STANDBY": "Standby",
    "EMS55": "EMS 55",
    "R54_01": "R54-01",
    "R54_02": "R54-02",
    "R54_03": "R54-03",
    "R54_04": "R54-04",
    "R54_05": "R54-05",
    "R54_06": "R54-06",
    "R54_07": "R54-07",
    "R54_08": "R54-08",
    "R54_09": "R54-09",
    "R54_10": "R54-10",
    "R55_02": "R55-02",
    "R55_03": "R55-03",
    "R55_04": "R55-04",
    "R55_06": "R55-06",
}

ITEM_TITLES: Final[dict[str, str]] = {
    "R55_01": "Planning pick R55-01: one question per item, and the gate count",
    "R55_05": "Planning pick R55-05: the four suite items are always asked",
    "R55_07": "Planning pick R55-07: the options of NEXT and NEXT_NONE",
    "V50R3_01": (
        "V50R3-01: the committed Phase 50 SC5 reconfirm check reports problems at HEAD against "
        "the Phase 51 store-gates file"
    ),
    "W52_01": (
        "W52-01: the Phase 52 records check reports one problem at HEAD, in its whole-file "
        "ROADMAP leg"
    ),
    "R52_03": "Planning pick R52-03: W52-01 judged at commit 8eddc654d6, with nothing changed",
    "R52_01": "Planning pick R52-01: the Phase 52 mapping readings",
    "R52_02": "Planning pick R52-02: line citations that drift by one, disclosed and not edited",
    "R53_01": (
        "Ruling R53-01 on the gate wiring, carried out in Phase 55 by the --expected option "
        "(D55-02)"
    ),
    "R53_04": "Planning pick R53-04: research first",
    "R53_05": "Planning pick R53-05: one new name",
    "R53_06": "Planning pick R53-06: EMS Record 1 moved",
    "R53_07": "Planning pick R53-07: a differing EMS bracket is a stop for the developer",
    "EMS53": (
        "The Phase 53 EMS records 1, 2 and 3 differ in their commit line; the three rulings "
        "recorded on them"
    ),
    "T11_HEADROOM": (
        "The timeout headroom of the two-seeded-builds test (#11) in the Phase 53 shard-3 "
        "measurement"
    ),
    "P54_W1": (
        "Phase 54 verification warning W1: two substitute rows list fewer refs than their "
        "behaviour cells"
    ),
    "P54_W2": (
        "Phase 54 verification warning W2: the command cells of two S rows name deleted scratch "
        "scripts"
    ),
    "P54_W4": "Phase 54 verification warning W4: 54-VALIDATION.md reads nyquist_compliant false",
    "G_CR5129": (
        "The CR5129* review findings named in rulings R51-114 to R51-209, each ruled in Phase 51 "
        "and never put to the v6.1 gate"
    ),
    "T_50_98": (
        "T-50-98: the store-side global or nonlocal namespace binding, a plan disposition "
        "labelled an agent reading; D55-01 adds its fail-closed test"
    ),
    "NEXT": "The v6.0 closing-gate selection recorded for NEXT",
    "NEXT_NONE": "The v6.0 closing-gate selection recorded for NEXT_NONE",
    "RUN_FAILED": (
        "The failed ids of the governed six-shard suite at F, compared with the nine expected ids "
        "of KXF-01"
    ),
    "RUN_CEILING": "The seconds of each governed shard at F, against the 3600-second ceiling",
    "RUN_STANDBY": (
        "The Kernel-Power 506 and 507 standby events read for each governed shard, with the "
        "keep-awake helper of D55-04"
    ),
    "EMS55": (
        "The Phase 55 EMS records taken before the first shard and after the last (D55-06)"
    ),
    "R54_01": "Planning pick R54-01: record-check rows that cannot be repeated",
    "R54_02": "Planning pick R54-02: red-set clauses",
    "R54_03": "Planning pick R54-03: substitute-node rows and the HTST-04 item table",
    "R54_04": "Planning pick R54-04: the D48-08 gate row",
    "R54_05": "Planning pick R54-05: the shape of the two new tests N1 and N2",
    "R54_06": "Planning pick R54-06: which cells of a row change",
    "R54_07": "Planning pick R54-07: flags, boxes and the Approval line per ruled row",
    "R54_08": "Planning pick R54-08: checkpoint shape",
    "R54_09": "Planning pick R54-09: evidence form, plan split and commit form",
    "R54_10": "Planning pick R54-10: how D54-05 is carried out",
    "R55_02": "Planning pick R55-02: the v6.2 opening commit for SC1",
    "R55_03": "Planning pick R55-03: measured anomalies of the governed suite",
    "R55_04": "Planning pick R55-04: the SC1 wording against the two changed lines",
    "R55_06": "Planning pick R55-06: the freeze commit F",
}

# G_CR5129's Covers: every distinct CR5129* W/I id in the `## R51-114` .. `## R51-209` headings of
# 51-RULINGS-EXECUTE.md at CR5129_SOURCE_COMMIT, in first-seen order (cr5129_ids_at derives it).
CR5129_SOURCE_COMMIT: Final[str] = "63e3e95675"
CR5129_SOURCE_PATH: Final[str] = (
    ".planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/"
    "51-RULINGS-EXECUTE.md"
)
CR5129_IDS: Final[tuple[str, ...]] = (
    "CR5129-W1", "CR5129-W2", "CR5129-I1", "CR5129-I2", "CR5129-I3", "CR5129-I4", "CR5129-I5",
    "CR5129-I6", "CR5129R2-W1", "CR5129R2-I1", "CR5129R2-I2", "CR5129R2-I3", "CR5129R2-I4",
    "CR5129R2-I5", "CR5129R2-I6", "CR5129R2-I7", "CR5129R2-I8", "CR5129R2-I9", "CR5129R3-W1",
    "CR5129R3-I1", "CR5129R3-I2", "CR5129R3-I3", "CR5129R3-I4", "CR5129R3-I5", "CR5129R3-I6",
    "CR5129R4-W1", "CR5129R4-I1", "CR5129R4-I2", "CR5129R4-I3", "CR5129R4-I4", "CR5129R4-I5",
    "CR5129R4-I6", "CR5129R5-W1", "CR5129R5-W2", "CR5129R5-I1", "CR5129R5-I2", "CR5129R5-I3",
    "CR5129R5-I4", "CR5129R6-W1", "CR5129R6-I1", "CR5129R6-I2",
)

COVERS: Final[dict[str, tuple[str, ...]]] = {
    "R55_01": ("R55-01",),
    "R55_05": ("R55-05",),
    "R55_07": ("R55-07",),
    "V50R3_01": ("V50R3-01",),
    "W52_01": ("W52-01",),
    "R52_03": ("R52-03",),
    "R52_01": ("R52-01",),
    "R52_02": ("R52-02",),
    "R53_01": ("R53-01",),
    "R53_04": ("R53-04",),
    "R53_05": ("R53-05",),
    "R53_06": ("R53-06",),
    "R53_07": ("R53-07",),
    "EMS53": ("EMS53-RECORDS",),
    "T11_HEADROOM": ("T11-HEADROOM",),
    "P54_W1": ("54-W1",),
    "P54_W2": ("54-W2",),
    "P54_W4": ("54-W4",),
    "G_CR5129": CR5129_IDS,
    "T_50_98": ("T-50-98",),
    "NEXT": ("NEXT",),
    "NEXT_NONE": ("NEXT_NONE",),
    "RUN_FAILED": ("RUN55-FAILED-IDS",),
    "RUN_CEILING": ("RUN55-CEILING",),
    "RUN_STANDBY": ("RUN55-STANDBY",),
    "EMS55": ("EMS55-BRACKET",),
    "R54_01": ("R54-01",),
    "R54_02": ("R54-02",),
    "R54_03": ("R54-03",),
    "R54_04": ("R54-04",),
    "R54_05": ("R54-05",),
    "R54_06": ("R54-06",),
    "R54_07": ("R54-07",),
    "R54_08": ("R54-08",),
    "R54_09": ("R54-09",),
    "R54_10": ("R54-10",),
    "R55_02": ("R55-02",),
    "R55_03": ("R55-03",),
    "R55_04": ("R55-04",),
    "R55_06": ("R55-06",),
}

# The 53 ids no carry line names: each is covered by exactly one item all the same.
FIXED_INVENTORY: Final[tuple[str, ...]] = (
    "EMS53-RECORDS",
    "T11-HEADROOM",
    "54-W1",
    "54-W2",
    "54-W4",
    *CR5129_IDS,
    "T-50-98",
    "NEXT",
    "NEXT_NONE",
    "RUN55-FAILED-IDS",
    "RUN55-CEILING",
    "RUN55-STANDBY",
    "EMS55-BRACKET",
)

# ---------------------------------------------------------------------------------------------
# KCARRY-01: the carried-id scan over committed v6.2 records (two line forms, anchored at line
# start, CRLF-safe, fail-closed). It cannot see free prose; only a line-start carry line counts.
# ---------------------------------------------------------------------------------------------


class CarryScanError(ValueError):
    """A carry line the scan cannot read, or a git read that failed: never a silent []."""


_CARRY_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Carried to the packet:\*\* (.+)$")
_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (\S+) --")
CARRY_TEXT_PATH_RE: Final[re.Pattern[str]] = re.compile(
    r"^\.planning/(phases/5[2-5]-[^/]+/[^/]+\.md|v6\.2-[^/]+\.md)$"
)
RULINGS_PLAN_RELATIVE_PATH: Final[str] = f"{PHASE_RELATIVE_DIR}/55-RULINGS-PLAN.md"

# The 27 ids of the line-start carry lines committed at P0 (carry_pin_commit), sorted.
CARRY_PIN_IDS: Final[tuple[str, ...]] = (
    "R52-01",
    "R52-02",
    "R52-03",
    "R53-01",
    "R53-04",
    "R53-05",
    "R53-06",
    "R53-07",
    "R54-01",
    "R54-02",
    "R54-03",
    "R54-04",
    "R54-05",
    "R54-06",
    "R54-07",
    "R54-08",
    "R54-09",
    "R54-10",
    "R55-01",
    "R55-02",
    "R55-03",
    "R55-04",
    "R55-05",
    "R55-06",
    "R55-07",
    "V50R3-01",
    "W52-01",
)


def _lines(text: str) -> list[str]:
    """The lines of `text` split on LF, each with one trailing CR removed."""
    return [line.removesuffix("\r") for line in text.split("\n")]


def carried_ids(texts: dict[str, str]) -> list[tuple[str, str, int]]:
    """`(id, path, line)` for each id on a line-start carry line, paths in sorted order. An id
    list gives each id; `yes` gives the id of the nearest preceding `## <ID> --` heading of the
    same text. A `yes` with no such heading, or an empty id in a list, raises CarryScanError."""
    found: list[tuple[str, str, int]] = []
    for path, text in sorted(texts.items()):
        heading: str | None = None
        for number, line in enumerate(_lines(text), 1):
            head = _HEADING_RE.match(line)
            if head is not None:
                heading = head.group(1)
            carry = _CARRY_RE.match(line)
            if carry is None:
                continue
            value = carry.group(1).strip()
            if value == "yes":
                if heading is None:
                    raise CarryScanError(f"{path}:{number}: `yes` with no preceding heading")
                ids = [heading]
            else:
                ids = [part.strip() for part in value.split(",")]
                if any(not ident for ident in ids):
                    raise CarryScanError(f"{path}:{number}: an empty id in the carry line")
            found += [(ident, path, number) for ident in ids]
    return found


def _git(*args: str) -> bytes:
    """The stdout bytes of `git <args>` run in REPO_ROOT; a non-zero exit raises."""
    done = subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args], capture_output=True, check=False
    )
    if done.returncode != 0:
        raise CarryScanError(f"git {args[0]} exited {done.returncode}")
    return done.stdout


def _blob_text(commit: str, path: str) -> str:
    """The blob of `path` at `commit`, decoded UTF-8 (never cp1252), one trailing CR stripped
    per line."""
    try:
        text = _git("show", f"{commit}:{path}").decode("utf-8")
    except UnicodeDecodeError as error:
        raise CarryScanError(f"{path}@{commit}: not UTF-8") from error
    return "\n".join(_lines(text))


def committed_carry_texts(commit: str) -> dict[str, str]:
    """The decoded blobs, at `commit`, of every `.md` path under `.planning/phases/52-*` ..
    `55-*` and every `.planning/v6.2-*.md` that `git ls-tree` lists."""
    listed = _git("ls-tree", "-r", "-z", "--name-only", commit, ".planning")
    paths = [
        path
        for path in listed.decode("utf-8").split("\0")
        if path and CARRY_TEXT_PATH_RE.match(path) is not None
    ]
    return {path: _blob_text(commit, path) for path in paths}


def carried_at(commit: str) -> frozenset[str]:
    """The ids of every line-start carry line committed at `commit`."""
    return frozenset(ident for ident, _, _ in carried_ids(committed_carry_texts(commit)))


def carry_pin_commit() -> str:
    """P0: the one commit that added 55-RULINGS-PLAN.md. Any other count raises."""
    out = _git("log", "--diff-filter=A", "--format=%H", "--", RULINGS_PLAN_RELATIVE_PATH)
    lines = [line for line in out.decode("ascii").split("\n") if line.strip()]
    if len(lines) != 1:
        raise CarryScanError(f"{len(lines)} commits add {RULINGS_PLAN_RELATIVE_PATH}, not 1")
    return lines[0].strip()


_CR5129_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## R51-([0-9]+)\b")
_CR5129_ID_RE: Final[re.Pattern[str]] = re.compile(r"CR5129(?:R[0-9]+)?-[WI][0-9]+")
CR5129_HEADING_RANGE: Final[range] = range(114, 210)


def cr5129_ids(text: str) -> tuple[str, ...]:
    """Every distinct CR5129* W/I id in the `## R51-<n>` headings with 114 <= n <= 209, in
    first-seen order. Each of the 96 headings must appear exactly once, else CarryScanError."""
    seen: list[int] = []
    ids: list[str] = []
    for line in _lines(text):
        head = _CR5129_HEADING_RE.match(line)
        if head is None or int(head.group(1)) not in CR5129_HEADING_RANGE:
            continue
        seen.append(int(head.group(1)))
        ids += [ident for ident in _CR5129_ID_RE.findall(line) if ident not in ids]
    if sorted(seen) != list(CR5129_HEADING_RANGE):
        raise CarryScanError("the headings R51-114 .. R51-209 are not each present once")
    return tuple(ids)


def cr5129_ids_at(commit: str) -> tuple[str, ...]:
    """cr5129_ids over 51-RULINGS-EXECUTE.md as committed at `commit`."""
    return cr5129_ids(_blob_text(commit, CR5129_SOURCE_PATH))


INVENTORY_ARMED: bool = True


def inventory_problems(
    carried: list[tuple[str, str, int]], covers: dict[str, tuple[str, ...]]
) -> list[str]:
    """Pure: each carried id or FIXED_INVENTORY id covered by no item, each id covered by more
    than one item, and each covered id that is neither carried nor in FIXED_INVENTORY, sorted.
    `[]` when not armed."""
    if not INVENTORY_ARMED:
        return []
    carried_set = {ident for ident, _, _ in carried}
    counts: dict[str, int] = {}
    for ids in covers.values():
        for ident in ids:
            counts[ident] = counts.get(ident, 0) + 1
    problems = [f"{ident}: carried, covered by no item" for ident in carried_set - set(counts)]
    problems += [
        f"{ident}: inventory, covered by no item"
        for ident in set(FIXED_INVENTORY) - set(counts) - carried_set
    ]
    problems += [f"{ident}: covered by {n} items" for ident, n in counts.items() if n > 1]
    problems += [
        f"{ident}: covered, neither carried nor in the fixed inventory"
        for ident in set(counts) - carried_set - set(FIXED_INVENTORY)
    ]
    return sorted(problems)


# ---------------------------------------------------------------------------------------------
# 55-02 Task 2: the offered options, recorded values, option descriptions and questions, fixed
# (KGATE-03, D55-05, R55-07). No question quotes a source, so no quote span is needed (R55-07).
# ---------------------------------------------------------------------------------------------

ACCEPT_LABEL: Final[str] = "Accept the outcome as recorded"
FIX_LATER_LABEL: Final[str] = "Fix in a later milestone"
RATIFY_LABEL: Final[str] = "Ratify"
REOPEN_LABEL: Final[str] = "Reopen"
KEEP_LABELS: Final[dict[str, str]] = {
    item: f"Keep the v6.0 {item} selection" for item in _NEXT_ITEMS
}
WITHDRAW_LABELS: Final[dict[str, str]] = {
    item: f"Withdraw the v6.0 {item} selection" for item in _NEXT_ITEMS
}

ACCEPTED_AS_RECORDED: Final[str] = "ACCEPTED_AS_RECORDED"
FIX_LATER: Final[str] = "FIX_LATER"
RATIFIED: Final[str] = "RATIFIED"
REOPENED: Final[str] = "REOPENED"
KEPT: Final[str] = "KEPT"
WITHDRAWN: Final[str] = "WITHDRAWN"
NOT_RULED: Final[str] = "NOT_RULED"
INTENT_VALUES: Final[frozenset[str]] = frozenset(
    {ACCEPTED_AS_RECORDED, FIX_LATER, RATIFIED, REOPENED, KEPT, WITHDRAWN, NOT_RULED}
)


def _options(item: str) -> tuple[str, ...]:
    kind = ITEM_KINDS[item]
    if kind == FINDING:
        return (ACCEPT_LABEL, FIX_LATER_LABEL, NOT_RULING_NOW)
    if kind == PICK:
        return (RATIFY_LABEL, REOPEN_LABEL, NOT_RULING_NOW)
    return (KEEP_LABELS[item], WITHDRAW_LABELS[item], NOT_RULING_NOW)


OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {item: _options(item) for item in ITEM_IDS}

_KIND_VALUES: Final[dict[str, tuple[str, str, str]]] = {
    FINDING: (ACCEPTED_AS_RECORDED, FIX_LATER, NOT_RULED),
    PICK: (RATIFIED, REOPENED, NOT_RULED),
    NEXT_PAIR: (KEPT, WITHDRAWN, NOT_RULED),
}

LABEL_TO_VALUE: Final[dict[str, dict[str, str]]] = {
    item: dict(zip(OFFERED_OPTIONS[item], _KIND_VALUES[ITEM_KINDS[item]], strict=True))
    for item in ITEM_IDS
}


def _descriptions(item: str) -> tuple[str, str, str]:
    kind = ITEM_KINDS[item]
    if kind == FINDING:
        return (
            f"{item}: the outcome the packet records is kept for the ids this question names.",
            (
                f"{item}: the ids this question names are recorded for a fix in a later "
                "milestone; nothing is fixed in v6.2."
            ),
            f"{item}: the ids this question names stay NOT_RULED and open.",
        )
    if kind == PICK:
        return (
            f"{item}: the pick is recorded as ratified for the one id named.",
            (
                f"{item}: the pick is recorded as reopened for the one id named; nothing is "
                "changed in v6.2."
            ),
            f"{item}: the one id named stays NOT_RULED and open.",
        )
    return (
        f"{item}: the v6.0 selection is recorded as kept; nothing else is changed in v6.2.",
        f"{item}: the v6.0 selection is recorded as withdrawn; nothing else is changed in v6.2.",
        f"{item}: the one id named stays NOT_RULED and open.",
    )


OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
    item: dict(zip(OFFERED_OPTIONS[item], _descriptions(item), strict=True)) for item in ITEM_IDS
}

_OTHER_SENTENCE: Final[str] = (
    "Text typed under Other is recorded verbatim and never mapped onto an option."
)


def item_question(item: str) -> str:
    """The question of an item, built from its kind, its title and the ids it covers."""
    kind = ITEM_KINDS[item]
    if kind == FINDING:
        return (
            f"{ITEM_TITLES[item]}. Ids: {_id_list(COVERS[item])}. Source and recorded outcome: "
            f"{PACKET_NAME}, section {item}. Which outcome is recorded for exactly these ids? "
            f"An answer covers only the ids this question names. {_OTHER_SENTENCE}"
        )
    if kind == PICK:
        return (
            f"{ITEM_TITLES[item]}. Id: {_id_list(COVERS[item])}. The pick and its basis: "
            f"{PACKET_NAME}, section {item}. Is this pick ratified or reopened? An answer covers "
            f"only the one id named. {_OTHER_SENTENCE}"
        )
    return (
        "The v6.0 closing gate recorded a selection for NEXT and a selection for NEXT_NONE, a "
        "contradictory pair, and both stay NOT YET RULED; the record is quoted in "
        f"{PACKET_NAME}, section {item}. Is the v6.0 {item} selection kept or withdrawn? "
        f"Whichever is chosen, v6.2 changes nothing outside its records. {_OTHER_SENTENCE}"
    )


QUESTIONS: Final[dict[str, str]] = {item: item_question(item) for item in ITEM_IDS}


def ask_payload(index: int) -> list[dict]:
    """The four AskUserQuestion entries of call `index` (0-9), in ASK_CALLS order."""
    return [
        {
            "header": ITEM_HEADERS[item],
            "question": QUESTIONS[item],
            "multiSelect": False,
            "options": [
                {"label": label, "description": OPTION_DESCRIPTIONS[item][label]}
                for label in OFFERED_OPTIONS[item]
            ],
        }
        for item in ASK_CALLS[index]
    ]


def no_action_problems(options, descriptions, values) -> list[str]:
    """Pure: each label or description holding a RUN_ACTION_WORDS or MORE_RUN_ACTION_WORDS word
    (g61.wider_action_hits, which applies nothing while g61.WIDER_ACTION_RULE_ARMED is False),
    and each value outside this module's INTENT_VALUES."""
    problems = [
        f"label {label!r}: holds {word!r}" for label in options for word in wider_action_hits(label)
    ]
    problems += [
        f"description {text!r}: holds {word!r}"
        for text in descriptions
        for word in wider_action_hits(text)
    ]
    problems += [
        f"value {value!r}: not an intent value" for value in values if value not in INTENT_VALUES
    ]
    return problems
