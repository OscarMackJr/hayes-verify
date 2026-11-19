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


# ---------------------------------------------------------------------------------------------
# 55-03 Task 1: the checkpoint record grammar, the skeleton, apply_answers, the gate predicate
# and the in-memory rehearsal (KGATE-03, SC5, D55-05), copy-adapted from tests/v61_closing_gate.py
# lines 600-1537 and 1940-1966 so that every function reads this module's ITEM_IDS, ASK_CALLS,
# COVERS, QUESTIONS, OFFERED_OPTIONS, LABEL_TO_VALUE and paths. Nothing here holds or presumes a
# ruling: every rehearsed answer is a synthetic test input, built in memory, never written.
# ---------------------------------------------------------------------------------------------

# Bound from the v6.1 module by identity: constants, and functions that read no v6.1-bound item
# table, date or path (each reads only constants equal in both modules).
SECTION: Final[str] = g61.SECTION
RULING_HEADING_RE: Final[re.Pattern[str]] = g61.RULING_HEADING_RE
RULING_HEADING_LINE: Final[str] = g61.RULING_HEADING_LINE
FREE_TEXT_RECORDED: Final[str] = g61.FREE_TEXT_RECORDED
HEADER_STATEMENTS: Final[tuple[str, ...]] = g61.HEADER_STATEMENTS
MALFORMED: Final[str] = g61.MALFORMED
MALFORMED_PROBLEM: Final[str] = g61.MALFORMED_PROBLEM
ASKED_HEAD_PROBLEM: Final[str] = g61.ASKED_HEAD_PROBLEM
RULED_SHAPE_PROBLEM: Final[str] = g61.RULED_SHAPE_PROBLEM
PROVENANCE_SENTENCE_PROBLEM: Final[str] = g61.PROVENANCE_SENTENCE_PROBLEM
SINGLE_SELECT_SHAPE_REFUSAL: Final[str] = g61.SINGLE_SELECT_SHAPE_REFUSAL
NOT_ASKED_PROBLEM: Final[str] = g61.NOT_ASKED_PROBLEM
ASKED_NOT_ANSWERED_PROBLEM: Final[str] = g61.ASKED_NOT_ANSWERED_PROBLEM
PROVENANCE_NOT_RELAYED: Final[str] = g61.PROVENANCE_NOT_RELAYED
REHEARSAL_TEXT_PROBLEM: Final[str] = g61.REHEARSAL_TEXT_PROBLEM
REHEARSAL_DATE_PROBLEM: Final[str] = g61.REHEARSAL_DATE_PROBLEM
DATE_WINDOW_PROBLEM: Final[str] = g61.DATE_WINDOW_PROBLEM
NOT_ASKED: Final[str] = g61.NOT_ASKED
ASKED_UNANSWERED: Final[str] = g61.ASKED_UNANSWERED
OFFERED_OPTION: Final[str] = g61.OFFERED_OPTION
KIND_NOT_RULING_NOW: Final[str] = g61.KIND_NOT_RULING_NOW
OTHER_FREE_TEXT: Final[str] = g61.OTHER_FREE_TEXT
OTHER_NOT_RULED: Final[str] = g61.OTHER_NOT_RULED
OTHER_NOT_REPRESENTABLE: Final[str] = g61.OTHER_NOT_REPRESENTABLE
CLAUDE_COMMITTED_SHA256: Final[str] = g61.CLAUDE_COMMITTED_SHA256
CLAUDE_COMMITTED_BYTES: Final[int] = g61.CLAUDE_COMMITTED_BYTES
_OPTION_LINE_RE: Final[re.Pattern[str]] = g61._OPTION_LINE_RE
_NOTES_LINE_RE: Final[re.Pattern[str]] = g61._NOTES_LINE_RE
_PROVENANCE_LINE_RE: Final[re.Pattern[str]] = g61._PROVENANCE_LINE_RE
_QUESTION_PREFIX: Final[str] = g61._QUESTION_PREFIX
_OPTIONS_PREFIX: Final[str] = g61._OPTIONS_PREFIX
_QUESTION_LINE_RE: Final[re.Pattern[str]] = g61._QUESTION_LINE_RE
_OPTIONS_LINE_RE: Final[re.Pattern[str]] = g61._OPTIONS_LINE_RE
_PRESENTED_LINE_RE: Final[re.Pattern[str]] = g61._PRESENTED_LINE_RE
_COVERS_LINE_RE: Final[re.Pattern[str]] = g61._COVERS_LINE_RE
_NOTES_LABEL: Final[str] = g61._NOTES_LABEL
_HEADER_RULING_PROBLEM: Final[str] = g61._HEADER_RULING_PROBLEM
_DATE_RE: Final[re.Pattern[str]] = g61._DATE_RE
NotesNotRepresentableError = g61.NotesNotRepresentableError
RulingPresentError = g61.RulingPresentError
AnswerRefusedError = g61.AnswerRefusedError
encode_notes = g61.encode_notes
decode_notes = g61.decode_notes
write_lf = g61.write_lf
_normalise = g61._normalise
checkpoint_header = g61.checkpoint_header
_ruling_body = g61._ruling_body
_body_lines = g61._body_lines
_is_ruling_line = g61._is_ruling_line
provenance_date = g61.provenance_date
_head = g61._head
_today = g61._today
_ruled_body = g61._ruled_body
_is_unruled = g61._is_unruled
claude_md_problems = g61.claude_md_problems

GRAMMAR_IMPORTED_FROM_V61: Final[tuple[str, ...]] = (
    "SECTION",
    "RULING_HEADING_RE",
    "RULING_HEADING_LINE",
    "FREE_TEXT_RECORDED",
    "HEADER_STATEMENTS",
    "MALFORMED",
    "MALFORMED_PROBLEM",
    "ASKED_HEAD_PROBLEM",
    "RULED_SHAPE_PROBLEM",
    "PROVENANCE_SENTENCE_PROBLEM",
    "SINGLE_SELECT_SHAPE_REFUSAL",
    "NOT_ASKED_PROBLEM",
    "ASKED_NOT_ANSWERED_PROBLEM",
    "PROVENANCE_NOT_RELAYED",
    "REHEARSAL_TEXT_PROBLEM",
    "REHEARSAL_DATE_PROBLEM",
    "DATE_WINDOW_PROBLEM",
    "NOT_ASKED",
    "ASKED_UNANSWERED",
    "OFFERED_OPTION",
    "KIND_NOT_RULING_NOW",
    "OTHER_FREE_TEXT",
    "OTHER_NOT_RULED",
    "OTHER_NOT_REPRESENTABLE",
    "CLAUDE_COMMITTED_SHA256",
    "CLAUDE_COMMITTED_BYTES",
    "_OPTION_LINE_RE",
    "_NOTES_LINE_RE",
    "_PROVENANCE_LINE_RE",
    "_QUESTION_PREFIX",
    "_OPTIONS_PREFIX",
    "_QUESTION_LINE_RE",
    "_OPTIONS_LINE_RE",
    "_PRESENTED_LINE_RE",
    "_COVERS_LINE_RE",
    "_NOTES_LABEL",
    "_HEADER_RULING_PROBLEM",
    "_DATE_RE",
    "NotesNotRepresentableError",
    "RulingPresentError",
    "AnswerRefusedError",
    "encode_notes",
    "decode_notes",
    "write_lf",
    "_normalise",
    "checkpoint_header",
    "_ruling_body",
    "_body_lines",
    "_is_ruling_line",
    "provenance_date",
    "_head",
    "_today",
    "_ruled_body",
    "_is_unruled",
    "claude_md_problems",
)

_READS_ITEMS: Final[str] = "reads g61.ITEM_IDS (25 items), not this module's 40"
COPY_ADAPTED.update(
    {
        "_expected_options_line": "v6.1's reads g61.OFFERED_OPTIONS",
        "covers_line": "v6.1's reads g61.COVERS",
        "agent_authored_checkpoint_text": (
            "kept beside the grammar it serves; the body is v6.1's line for line"
        ),
        "_heading_line": "v6.1's reads g61.ITEM_TITLES",
        "_heading_starts": f"v6.1's {_READS_ITEMS}",
        "_heading_problem": "v6.1's calls g61._heading_starts",
        "_item_blocks": "v6.1's calls g61._heading_starts",
        "_ruling_body_problem": "kept beside _item_bodies; the body is v6.1's line for line",
        "_item_bodies": "v6.1's calls g61._item_blocks",
        "_item_line": "v6.1's calls g61._item_blocks",
        "_question_region": "kept beside _item_blocks; the body is v6.1's line for line",
        "asked_question": "v6.1's calls g61._item_blocks",
        "offered_labels": "v6.1's calls g61._item_line",
        "ruled_selection": f"v6.1's {_READS_ITEMS}",
        "_notes_token": "v6.1's calls g61._item_bodies",
        "free_text_notes": "v6.1's calls g61._notes_token",
        "decoded_notes": "v6.1's calls g61.free_text_notes",
        "_misplaced_ruling_problems": f"v6.1's {_READS_ITEMS}",
        "_notes_problems": "v6.1's reads g61.OFFERED_OPTIONS",
        "asked_item_problems": f"v6.1's {_READS_ITEMS} and g61.QUESTIONS",
        "checkpoint_state": f"v6.1's {_READS_ITEMS}",
        "_skeleton_header": "v6.1's names Phase 51, HGATE-04 and the v6.1 packet path",
        "render_checkpoint_skeleton": f"v6.1's {_READS_ITEMS} and its packet name",
        "_blocks_of": "v6.1's calls g61._item_blocks",
        "asked_head": "v6.1's renders the v6.1 skeleton and reads g61.QUESTIONS",
        "_ruled_head_problems": "v6.1's calls g61.asked_head",
        "_ruled_shape_problems": "kept beside _ruled_head_problems; v6.1's line for line",
        "record_problems": "v6.1's renders the v6.1 skeleton",
        "write_skeleton": "v6.1's writes g61.CHECKPOINT_PATH, the Phase 51 record",
        "selection_kind": "v6.1's reads g61.OFFERED_OPTIONS",
        "ruled_value": "v6.1's reads g61.LABEL_TO_VALUE",
        "closed_ids": "v6.1's reads g61.COVERS and g61.CLOSING_VALUES (no KEPT, WITHDRAWN)",
        "free_text_items": f"v6.1's {_READS_ITEMS}",
        "in_ruling_window": "v6.1's reads g61.PHASE_OPENING_DATE (2026-11-07)",
        "_check_date": (
            "v6.1's calls g61.in_ruling_window; this one also refuses the rehearsal date "
            "unless the caller is the rehearsal"
        ),
        "_notes_line_for": "v6.1's reads g61.OFFERED_OPTIONS",
        "apply_answers": (
            "v6.1's reads g61.ITEM_IDS and g61.QUESTIONS; this one takes `rehearsal`"
        ),
        "_answered": "v6.1's calls g61.ruled_selection",
        "_unasked_problems": f"v6.1's {_READS_ITEMS}",
        "_relay_problems": f"v6.1's {_READS_ITEMS}",
        "gate_problems": "v6.1's calls g61.record_problems",
        "rehearsal_typed_text": "kept beside the rehearsal; the body is v6.1's line for line",
        "rehearsal_answers": "v6.1's names v6.1 items and forms",
        "rehearse": "v6.1's reads g61.ASK_CALLS and calls g61.apply_answers",
        "rehearsal_problems": f"v6.1's {_READS_ITEMS}",
        "open_after_ruling": "v6.1's reads g61.COVERS",
    }
)

# The values that mean "ruled on" (closed_ids). NOT_RULED and FREE_TEXT_RECORDED close nothing.
CLOSING_VALUES: Final[frozenset[str]] = frozenset(
    {ACCEPTED_AS_RECORDED, FIX_LATER, RATIFIED, REOPENED, KEPT, WITHDRAWN}
)
# The values whose ids stay open after a ruling (open_after_ruling).
OPEN_VALUES: Final[frozenset[str]] = frozenset({FIX_LATER, REOPENED})


def _expected_options_line(item: str) -> str:
    """Copy-adapted from v61_closing_gate._expected_options_line, which reads
    g61.OFFERED_OPTIONS."""
    return "; ".join(f"`{label}`" for label in OFFERED_OPTIONS[item])


def covers_line(item: str) -> str:
    """Copy-adapted from v61_closing_gate.covers_line, which reads g61.COVERS. The item's Covers
    ids line: its COVERS ids joined by `, `."""
    return f"**Covers ids:** {_id_list(COVERS[item])}"


def agent_authored_checkpoint_text(text: str) -> str:
    """Copy-adapted from v61_closing_gate.agent_authored_checkpoint_text, which reads nothing
    item-bound (kept here beside the grammar). The parts of a record written by code: the header,
    each item heading, each `Presented in` line and each `Covers ids` line."""
    lines = _normalise(text).split("\n")
    kept: list[str] = []
    in_ruling = False
    seen_item = False
    for line in lines:
        if line.startswith("## "):
            in_ruling = False
            seen_item = True
            kept.append(line)
            continue
        if RULING_HEADING_RE.match(line):
            in_ruling = True
            continue
        if in_ruling:
            continue
        if not seen_item or _PRESENTED_LINE_RE.match(line) or _COVERS_LINE_RE.match(line):
            kept.append(line)
    return "\n".join(kept)


def _heading_line(item: str) -> str:
    """Copy-adapted from v61_closing_gate._heading_line, which reads g61.ITEM_TITLES."""
    return f"## {item} {EM_DASH} {ITEM_TITLES[item]}"


def _heading_starts(lines: list[str]) -> dict[str, list[int]]:
    """Copy-adapted from v61_closing_gate._heading_starts, which reads g61.ITEM_IDS. Every
    recognised item heading, by item: the line indexes at which it occurs."""
    by_line = {_heading_line(item): item for item in ITEM_IDS}
    starts: dict[str, list[int]] = {}
    for index, line in enumerate(lines):
        item = by_line.get(line)
        if item is not None:
            starts.setdefault(item, []).append(index)
    return starts


def _heading_problem(lines: list[str], item: str) -> str | None:
    """Copy-adapted from v61_closing_gate._heading_problem, which reads g61._heading_starts."""
    if len(_heading_starts(lines).get(item, [])) != 1:
        return f"{item}: item heading is duplicated or missing"
    return None


def _item_blocks(lines: list[str]) -> dict[str, tuple[int, int]]:
    """Copy-adapted from v61_closing_gate._item_blocks, which reads g61._heading_starts. Each
    item with exactly one recognised heading: its block runs to the next recognised heading."""
    starts = _heading_starts(lines)
    every = sorted(index for indexes in starts.values() for index in indexes)
    blocks: dict[str, tuple[int, int]] = {}
    for item, indexes in starts.items():
        if len(indexes) != 1:
            continue
        start = indexes[0]
        blocks[item] = (start, next((i for i in every if i > start), len(lines)))
    return blocks


def _ruling_body_problem(item: str, body: str) -> str | None:
    """Copy-adapted from v61_closing_gate._ruling_body_problem, which reads nothing item-bound
    (kept beside _item_bodies). A ruled body is exactly an option line, a notes line and a
    provenance line."""
    found = _body_lines(body)
    if not found or _OPTION_LINE_RE.match(found[0]) is None:
        return f"{item}: ruling body is neither the sentinel nor exactly one option line"
    if (
        len(found) != 3
        or not found[1].startswith(_NOTES_LABEL)
        or _NOTES_LINE_RE.match(found[1]) is None
        or _PROVENANCE_LINE_RE.match(found[2]) is None
    ):
        return f"{item}: ruling body carries a line outside its three-line grammar"
    return None


def _item_bodies(text: str) -> dict[str, str]:
    """Copy-adapted from v61_closing_gate._item_bodies, which reads g61._item_blocks."""
    lines = _normalise(text).split("\n")
    bodies: dict[str, str] = {}
    for item, block in _item_blocks(lines).items():
        body = _ruling_body(lines, block)
        if body is not None:
            bodies[item] = body
    return bodies


def _item_line(text: str, item: str, pattern: re.Pattern[str]) -> str | None:
    """Copy-adapted from v61_closing_gate._item_line, which reads g61._item_blocks."""
    lines = _normalise(text).split("\n")
    block = _item_blocks(lines).get(item)
    if block is None:
        return None
    for line in lines[block[0] : block[1]]:
        match = pattern.match(line)
        if match:
            return match.group(1)
    return None


def _question_region(lines: list[str], block: tuple[int, int]) -> str | None:
    """Copy-adapted from v61_closing_gate._question_region, which reads nothing item-bound (kept
    beside _item_blocks). The recorded question of a block."""
    start, end = block
    at = next((i for i in range(start, end) if _QUESTION_LINE_RE.match(lines[i])), None)
    if at is None:
        return None
    first = _QUESTION_LINE_RE.match(lines[at])
    assert first is not None
    options = next((i for i in range(at + 1, end) if _OPTIONS_LINE_RE.match(lines[i])), None)
    if options is None:
        return first.group(1)
    stop = options - 1 if options - 1 > at and lines[options - 1] == "" else options
    return "\n".join([first.group(1), *lines[at + 1 : stop]])


def asked_question(text: str, item: str) -> str | None:
    """Copy-adapted from v61_closing_gate.asked_question, which reads g61._item_blocks. The
    item's recorded question, or None while it still reads NOT YET ASKED."""
    lines = _normalise(text).split("\n")
    block = _item_blocks(lines).get(item)
    if block is None:
        return None
    question = _question_region(lines, block)
    if question is None or question.strip() == NOT_YET_ASKED:
        return None
    return question


def offered_labels(text: str, item: str) -> tuple[str, ...] | None:
    """Copy-adapted from v61_closing_gate.offered_labels, which reads g61._item_line."""
    line = _item_line(text, item, _OPTIONS_LINE_RE)
    if line is None or line.strip() == NOT_YET_ASKED:
        return None
    return tuple(part.strip().strip("`") for part in line.split(";"))


def ruled_selection(text: str) -> dict[str, str | None]:
    """Copy-adapted from v61_closing_gate.ruled_selection, which reads g61.ITEM_IDS. Each item's
    verbatim selected label, or None."""
    bodies = _item_bodies(text)
    selected: dict[str, str | None] = {}
    for item in ITEM_IDS:
        body = bodies.get(item)
        if body is None or body.strip() == NOT_YET_RULED:
            selected[item] = None
            continue
        found = _body_lines(body)
        match = _OPTION_LINE_RE.match(found[0]) if found else None
        selected[item] = match.group(1) if match else None
    return selected


def _notes_token(text: str, item: str) -> str | None:
    """Copy-adapted from v61_closing_gate._notes_token, which reads g61._item_bodies."""
    body = _item_bodies(text).get(item)
    if body is None or body.strip() == NOT_YET_RULED:
        return None
    found = _NOTES_LINE_RE.findall(body)
    return found[0] if len(found) == 1 else None


def free_text_notes(text: str, item: str) -> str | None:
    """Copy-adapted from v61_closing_gate.free_text_notes, which reads g61._notes_token. The
    escaped body between the quotes; None for `none` and `NOT REPRESENTABLE`."""
    token = _notes_token(text, item)
    if token is None or token in ("none", NOT_REPRESENTABLE):
        return None
    return token[1:-1]


def decoded_notes(text: str, item: str) -> str | None:
    """Copy-adapted from v61_closing_gate.decoded_notes, which reads g61.free_text_notes. The
    typed text, exactly as given, or None."""
    escaped = free_text_notes(text, item)
    if escaped is None:
        return None
    try:
        return decode_notes(escaped)
    except ValueError:
        return None


def _misplaced_ruling_problems(lines: list[str]) -> list[str]:
    """Copy-adapted from v61_closing_gate._misplaced_ruling_problems, which reads g61.ITEM_IDS.
    A ruling line outside every item block, then each item holding one before its ruling
    heading."""
    blocks = _item_blocks(lines)
    outside_every_block = False
    misplaced: set[str] = set()
    for index, line in enumerate(lines):
        if not _is_ruling_line(line):
            continue
        owner = next((item for item, (s, e) in blocks.items() if s <= index < e), None)
        if owner is None:
            outside_every_block = True
            continue
        start, end = blocks[owner]
        ruling = next((i for i in range(start, end) if RULING_HEADING_RE.match(lines[i])), None)
        if ruling is None or index < ruling:
            misplaced.add(owner)
    problems = [_HEADER_RULING_PROBLEM] if outside_every_block else []
    problems.extend(
        f"{item}: ruling line outside its ruling body" for item in ITEM_IDS if item in misplaced
    )
    return problems


def _notes_problems(text: str, item: str, selected: str) -> list[str]:
    """Copy-adapted from v61_closing_gate._notes_problems, which reads g61.OFFERED_OPTIONS."""
    problems: list[str] = []
    token = _notes_token(text, item)
    if token is None:
        return problems
    if token == NOT_REPRESENTABLE:
        if selected != OTHER_LABEL:
            problems.append(f"{item}: NOT REPRESENTABLE beside a selection other than Other")
        return problems
    if token != "none":
        try:
            decode_notes(token[1:-1])
        except ValueError as error:
            problems.append(f"{item}: notes body is refused by decode_notes ({error})")
    if selected in OFFERED_OPTIONS[item] and token != "none":
        problems.append(f"{item}: quoted notes beside an offered label")
    if selected == OTHER_LABEL and not (decoded_notes(text, item) or "").strip():
        problems.append(f"{item}: selection 'Other' without free-text notes")
    return problems


def asked_item_problems(text: str) -> list[str]:
    """Copy-adapted from v61_closing_gate.asked_item_problems, which reads g61.ITEM_IDS and
    g61.QUESTIONS. An asked item carries its pinned question and options; a selection is one
    offered label, or Other with notes; a ruled item carries the provenance sentence."""
    problems: list[str] = []
    selections = ruled_selection(text)
    bodies = _item_bodies(text)
    lines = _normalise(text).split("\n")
    for item in ITEM_IDS:
        heading_problem = _heading_problem(lines, item)
        if heading_problem is not None:
            problems.append(heading_problem)
            continue
        question = asked_question(text, item)
        asked = question is not None
        if asked:
            if question != QUESTIONS[item]:
                problems.append(f"{item}: recorded question does not match QUESTIONS")
            if offered_labels(text, item) != OFFERED_OPTIONS[item]:
                problems.append(f"{item}: recorded options do not match OFFERED_OPTIONS")
        body = bodies.get(item, "")
        if body.strip() == NOT_YET_RULED:
            continue
        body_problem = _ruling_body_problem(item, body)
        if body_problem is not None:
            problems.append(body_problem)
        selected = selections.get(item)
        if selected is None:
            continue
        if not asked:
            problems.append(f"{item}: ruled but never recorded as asked")
        elif selected not in OFFERED_OPTIONS[item] and selected != OTHER_LABEL:
            problems.append(f"{item}: selection {selected!r} is not offered or Other")
        if body_problem is None:
            problems.extend(_notes_problems(text, item, selected))
        if not _PROVENANCE_LINE_RE.search(bodies.get(item, "")):
            problems.append(f"{item}: ruled without an AskUserQuestion provenance line")
        elif provenance_date(bodies.get(item, "")) is None:
            problems.append(PROVENANCE_SENTENCE_PROBLEM.format(item=item))
    problems.extend(_misplaced_ruling_problems(lines))
    return problems


def checkpoint_state(text: str) -> str:
    """Copy-adapted from v61_closing_gate.checkpoint_state, which reads g61.ITEM_IDS. MALFORMED
    when the item headings are not exactly ITEM_IDS, each once; else NOT_PERFORMED only when every
    item holds the sentinel and no ruling line lies outside a ruling body; else PERFORMED."""
    bodies = _item_bodies(text)
    lines = _normalise(text).split("\n")
    if any(_heading_problem(lines, item) is not None for item in ITEM_IDS):
        return MALFORMED
    unruled = all(
        bodies.get(item, "").strip() == NOT_YET_RULED for item in ITEM_IDS
    ) and not _misplaced_ruling_problems(lines)
    return "NOT_PERFORMED" if unruled else "PERFORMED"


def _skeleton_header() -> list[str]:
    """Copy-adapted from v61_closing_gate._skeleton_header, which names Phase 51, HGATE-04 and
    the v6.1 packet path. The seven HEADER_STATEMENTS are v6.1's, bound by identity."""
    s = HEADER_STATEMENTS
    return [
        "# Phase 55 -- KGATE-03 Closing Gate Checkpoint Record",
        "",
        (
            "**What this record is (KGATE-03).** The committed record of Phase 55's blocking "
            "checkpoint, the v6.2 closing gate. It holds "
            f"{len(ITEM_IDS)} items, asked in {len(ASK_CALLS)} fixed calls of four items: "
            f"{', '.join(ITEM_IDS)}. Each item covers exactly the ids on its Covers ids line. "
            f"{s[6]}"
        ),
        "",
        (
            f"**{s[0]}** Every field below reading `{NOT_YET_ASKED}` or `{NOT_YET_RULED}` was "
            f"left that way by the code that wrote this skeleton. {s[5]}"
        ),
        "",
        (
            f"**{s[1]}** The orchestrator, never a subagent, asks each call in the main session. "
            "After each answer it alone writes the item's question as asked, its options offered "
            "in order and the three lines under its Developer Ruling heading, exactly as "
            "AskUserQuestion returned them. Text typed under Other is recorded verbatim and is "
            "never mapped onto an offered option. It is stored on one line in the escaped form "
            f"{NOTES_ENCODING}; text that cannot be stored is recorded as {NOT_REPRESENTABLE}."
        ),
        "",
        (
            f"**{s[2]}** Once answered, it is committed by itself, with an explicit path, before "
            "any tracking file is touched."
        ),
        "",
        (
            f"**{s[3]}** An item not asked stays `{NOT_YET_ASKED}` and `{NOT_YET_RULED}`. An "
            "item answered Not ruling now closes none of its ids; they stay open and carry "
            "forward."
        ),
        "",
        (
            f"**{s[4]}** An executor that reaches the checkpoint task halts and returns; it does "
            "not call AskUserQuestion and does not write to this file."
        ),
        "",
        (
            "**Where the material lives.** Every question exactly as it is asked, with its "
            f"sources, is in `{PACKET_RELATIVE_PATH}`, section by section."
        ),
        "",
    ]


def render_checkpoint_skeleton() -> str:
    """Copy-adapted from v61_closing_gate.render_checkpoint_skeleton, which reads g61.ITEM_IDS
    and its packet name. The unruled record: header, then per item its heading, `Presented in`,
    `Covers ids`, the question and options lines reading NOT YET ASKED, and the ruling heading
    over the sentinel."""
    lines = _skeleton_header()
    for item in ITEM_IDS:
        lines += [
            _heading_line(item),
            "",
            f"**Presented in:** {PACKET_NAME} {SECTION} {item}",
            "",
            covers_line(item),
            "",
            f"{_QUESTION_PREFIX}{NOT_YET_ASKED}",
            "",
            f"{_OPTIONS_PREFIX}{NOT_YET_ASKED}",
            "",
            RULING_HEADING_LINE,
            "",
            NOT_YET_RULED,
            "",
        ]
    return "\n".join(lines)


def _blocks_of(text: str) -> dict[str, list[str]]:
    """Copy-adapted from v61_closing_gate._blocks_of, which reads g61._item_blocks."""
    lines = _normalise(text).split("\n")
    return {item: lines[s:e] for item, (s, e) in _item_blocks(lines).items()}


def asked_head(item: str) -> list[str]:
    """Copy-adapted from v61_closing_gate.asked_head, which renders the v6.1 skeleton and reads
    g61.QUESTIONS. The skeleton's lines of `item` before its ruling heading, as asked."""
    head = _head(_blocks_of(render_checkpoint_skeleton())[item]) or []
    out: list[str] = []
    for line in head:
        if _QUESTION_LINE_RE.match(line):
            out.extend(f"{_QUESTION_PREFIX}{QUESTIONS[item]}".split("\n"))
            continue
        if _OPTIONS_LINE_RE.match(line):
            line = f"{_OPTIONS_PREFIX}{_expected_options_line(item)}"
        out.append(line)
    return out


def _ruled_head_problems(item: str, block: list[str]) -> list[str]:
    """Copy-adapted from v61_closing_gate._ruled_head_problems, which reads g61.asked_head."""
    if _head(block) != asked_head(item):
        return [ASKED_HEAD_PROBLEM.format(item=item)]
    return []


def _ruled_shape_problems(item: str, block: list[str]) -> list[str]:
    """Copy-adapted from v61_closing_gate._ruled_shape_problems, which reads nothing item-bound
    (kept beside _ruled_head_problems)."""
    head = _head(block)
    if head is None:
        return []
    rest = block[len(head):]
    body = [line for line in rest[1:] if line.strip()]
    if rest != [RULING_HEADING_LINE, "", *body, ""]:
        return [RULED_SHAPE_PROBLEM.format(item=item)]
    return []


def record_problems(text: str) -> list[str]:
    """Copy-adapted from v61_closing_gate.record_problems, which renders the v6.1 skeleton.
    Problems of a record against the code-built skeleton; holds over the skeleton and over any
    ruled form."""
    problems: list[str] = []
    if "\r" in text:
        problems.append("record: carriage return present")
    skeleton = render_checkpoint_skeleton()
    if checkpoint_header(text) != checkpoint_header(skeleton):
        problems.append("record: header differs from the skeleton's header")
    if checkpoint_state(text) == MALFORMED:
        problems.append(MALFORMED_PROBLEM)
    problems.extend(asked_item_problems(text))
    selections = ruled_selection(text)
    found = _blocks_of(text)
    expected = _blocks_of(skeleton)
    for item in ITEM_IDS:
        ruled = selections.get(item) is not None
        if not ruled and item in found and found[item] != expected[item]:
            problems.append(f"{item}: unruled item differs from the skeleton's block")
        if ruled and item in found:
            problems.extend(_ruled_head_problems(item, found[item]))
            problems.extend(_ruled_shape_problems(item, found[item]))
    return problems


def write_skeleton(path: Path = CHECKPOINT_PATH) -> None:
    """Copy-adapted from v61_closing_gate.write_skeleton, which writes g61.CHECKPOINT_PATH. Write
    the skeleton, refusing (RulingPresentError) a file that is not the skeleton byte for byte."""
    if path.exists():
        data = path.read_bytes()
        if data != render_checkpoint_skeleton().encode("utf-8"):
            raise RulingPresentError(f"{path.name} is not the skeleton byte for byte")
    write_lf(path, render_checkpoint_skeleton())


def selection_kind(text: str, item: str) -> str:
    """Copy-adapted from v61_closing_gate.selection_kind, which reads g61.OFFERED_OPTIONS. One of
    the seven selection kinds; typed text under Other is a recorded answer on every item."""
    selected = ruled_selection(text).get(item)
    asked = asked_question(text, item) is not None
    if selected is None:
        return ASKED_UNANSWERED if asked else NOT_ASKED
    if selected == OTHER_LABEL:
        if _notes_token(text, item) == NOT_REPRESENTABLE:
            return OTHER_NOT_REPRESENTABLE
        typed = decoded_notes(text, item)
        if typed is not None and typed.strip():
            return OTHER_FREE_TEXT
        return OTHER_NOT_RULED
    if selected == NOT_RULING_NOW:
        return KIND_NOT_RULING_NOW
    if selected in OFFERED_OPTIONS[item]:
        return OFFERED_OPTION
    return ASKED_UNANSWERED


def ruled_value(text: str, item: str) -> str:
    """Copy-adapted from v61_closing_gate.ruled_value, which reads g61.LABEL_TO_VALUE. The
    offered label's value; FREE_TEXT_RECORDED for typed text; NOT_RULED otherwise."""
    kind = selection_kind(text, item)
    if kind == OFFERED_OPTION:
        return LABEL_TO_VALUE[item][ruled_selection(text)[item]]
    if kind == OTHER_FREE_TEXT:
        return FREE_TEXT_RECORDED
    return NOT_RULED


def closed_ids(text: str) -> frozenset[str]:
    """Copy-adapted from v61_closing_gate.closed_ids, which reads g61.COVERS and
    g61.CLOSING_VALUES. The union of COVERS[item] over the items whose recorded value is one of
    CLOSING_VALUES ("ruled on"); a partial ruling closes only the ids its answers name. Pure."""
    return frozenset(
        ident
        for item in ITEM_IDS
        if ruled_value(text, item) in CLOSING_VALUES
        for ident in COVERS[item]
    )


def free_text_items(text: str) -> tuple[str, ...]:
    """Copy-adapted from v61_closing_gate.free_text_items, which reads g61.ITEM_IDS. The items
    recorded FREE_TEXT_RECORDED, in ITEM_IDS order; they close nothing."""
    return tuple(item for item in ITEM_IDS if ruled_value(text, item) == FREE_TEXT_RECORDED)


# The name the 55-03 plan gives the same reading: the items answered with typed text.
typed_answer_items = free_text_items

# The first day a v6.2 ruling can be asked: the date Phase 55's context was gathered
# (55-CONTEXT.md, 2026-11-18). A real ruling is dated from here to today.
PHASE_OPENING_DATE: Final[str] = "2026-11-18"
REHEARSAL_DATE_REFUSAL: Final[str] = "asked_on is SYNTHETIC_PROVENANCE_DATE outside the rehearsal"


def in_ruling_window(date: str) -> bool:
    """Copy-adapted from v61_closing_gate.in_ruling_window, which reads g61.PHASE_OPENING_DATE.
    True when the ISO date lies from PHASE_OPENING_DATE to today, both included."""
    return PHASE_OPENING_DATE <= date <= _today()


def _check_date(asked_on: str, rehearsal: bool) -> None:
    """Copy-adapted from v61_closing_gate._check_date, which reads g61.in_ruling_window. A date
    shaped YYYY-MM-DD that is a calendar day and lies in the ruling window; the rehearsal's own
    date only when `rehearsal` is True."""
    import datetime

    if not isinstance(asked_on, str) or _DATE_RE.fullmatch(asked_on) is None:
        raise AnswerRefusedError("asked_on is not shaped YYYY-MM-DD")
    try:
        datetime.date.fromisoformat(asked_on)
    except ValueError as error:
        raise AnswerRefusedError("asked_on is not a calendar date") from error
    if asked_on == SYNTHETIC_PROVENANCE_DATE:
        if not rehearsal:
            raise AnswerRefusedError(REHEARSAL_DATE_REFUSAL)
        return
    if not in_ruling_window(asked_on):
        raise AnswerRefusedError("asked_on is before PHASE_OPENING_DATE or after today")


def _notes_line_for(item: str, label: str, typed: str | None, flagged: bool) -> str:
    """Copy-adapted from v61_closing_gate._notes_line_for, which reads g61.OFFERED_OPTIONS. The
    right-hand side of the notes line, or AnswerRefusedError."""
    if label == OTHER_LABEL:
        if flagged:
            if typed is not None:
                try:
                    encode_notes(typed)
                except NotesNotRepresentableError:
                    return NOT_REPRESENTABLE
                raise AnswerRefusedError(f"{item}: text flagged not representable is representable")
            return NOT_REPRESENTABLE
        if typed is None or not typed.strip():
            raise AnswerRefusedError(f"{item}: Other without text")
        try:
            return f'"{encode_notes(typed)}"'
        except NotesNotRepresentableError as error:
            raise AnswerRefusedError(f"{item}: {error}") from error
    if flagged:
        raise AnswerRefusedError(f"{item}: NOT REPRESENTABLE beside a label other than Other")
    if label not in OFFERED_OPTIONS[item]:
        raise AnswerRefusedError(f"{item}: label {label!r} is neither offered nor Other")
    if typed is not None:
        raise AnswerRefusedError(f"{item}: text beside the offered label {label!r}")
    return "none"


def apply_answers(
    text: str,
    answers: dict[str, tuple[str, str | None]],
    *,
    asked_on: str,
    not_representable: frozenset[str] = frozenset(),
    rehearsal: bool = False,
) -> str:
    """Copy-adapted from v61_closing_gate.apply_answers, which reads g61.ITEM_IDS and
    g61.QUESTIONS. A new text in which each named item's question, options line and ruling body
    are filled: the label verbatim, typed text through `encode_notes`, the provenance line with
    `asked_on`. Pure; refuses with AnswerRefusedError before changing anything, and never
    overwrites an item that is already ruled. SYNTHETIC_PROVENANCE_DATE is accepted only with
    `rehearsal=True` (the in-memory rehearsal); every other date must lie in the ruling window."""
    _check_date(asked_on, rehearsal)
    lines = _normalise(text).split("\n")
    blocks = _item_blocks(lines)
    bodies = _item_bodies(text)
    if not set(not_representable) <= set(answers):
        raise AnswerRefusedError("not_representable names an item with no answer")
    notes_lines: dict[str, str] = {}
    for item, (label, typed) in answers.items():
        if item not in ITEM_IDS:
            raise AnswerRefusedError(f"unknown item {item!r}")
        if not isinstance(label, str):
            raise AnswerRefusedError(SINGLE_SELECT_SHAPE_REFUSAL.format(item=item))
        if item not in blocks:
            raise AnswerRefusedError(f"{item}: item heading is duplicated or missing")
        if not _is_unruled(bodies.get(item)):
            raise AnswerRefusedError(f"{item}: already ruled, or has no ruling section")
        start, end = blocks[item]
        block = lines[start:end]
        if not any(_QUESTION_LINE_RE.match(line) for line in block):
            raise AnswerRefusedError(f"{item}: no question line to fill")
        if not any(_OPTIONS_LINE_RE.match(line) for line in block):
            raise AnswerRefusedError(f"{item}: no options line to fill")
        notes_lines[item] = _notes_line_for(item, label, typed, item in not_representable)
    for item, (start, end) in sorted(blocks.items(), key=lambda pair: -pair[1][0]):
        if item not in answers:
            continue
        out: list[str] = []
        in_ruling = False
        for line in lines[start:end]:
            if RULING_HEADING_RE.match(line):
                body = _ruled_body(answers[item][0], notes_lines[item], asked_on)
                out += [line, "", body, ""]
                in_ruling = True
                continue
            if in_ruling:
                continue
            if _QUESTION_LINE_RE.match(line):
                out.extend(f"{_QUESTION_PREFIX}{QUESTIONS[item]}".split("\n"))
                continue
            if _OPTIONS_LINE_RE.match(line):
                line = f"{_OPTIONS_PREFIX}{_expected_options_line(item)}"
            out.append(line)
        lines[start:end] = out
    return "\n".join(lines)


def _answered(text: str, item: str) -> bool:
    """Copy-adapted from v61_closing_gate._answered, which reads g61.ruled_selection."""
    return ruled_selection(text).get(item) is not None


def _unasked_problems(text: str) -> list[str]:
    """Copy-adapted from v61_closing_gate._unasked_problems, which reads g61.ITEM_IDS. Each item
    not asked, or asked and not answered, in ITEM_IDS order."""
    problems: list[str] = []
    for item in ITEM_IDS:
        if asked_question(text, item) is None:
            problems.append(NOT_ASKED_PROBLEM.format(item=item))
        elif not _answered(text, item):
            problems.append(ASKED_NOT_ANSWERED_PROBLEM.format(item=item))
    return problems


def _relay_problems(text: str, rehearsal: bool) -> list[str]:
    """Copy-adapted from v61_closing_gate._relay_problems, which reads g61.ITEM_IDS. Each
    answered item whose provenance is not the orchestrator's sentence with a date this reading
    accepts: with `rehearsal` only SYNTHETIC_PROVENANCE_DATE; otherwise a date in the ruling
    window, never the synthetic one."""
    bodies = _item_bodies(text)
    problems: list[str] = []
    for item in ITEM_IDS:
        if not _answered(text, item):
            continue
        date = provenance_date(bodies.get(item, ""))
        if rehearsal:
            relayed = date == SYNTHETIC_PROVENANCE_DATE
        else:
            relayed = (
                date is not None and date != SYNTHETIC_PROVENANCE_DATE and in_ruling_window(date)
            )
        if not relayed:
            problems.append(PROVENANCE_NOT_RELAYED.format(item=item))
    return problems


def gate_problems(text: str, *, rehearsal: bool = False) -> list[str]:
    """Copy-adapted from v61_closing_gate.gate_problems, which reads g61.record_problems. The
    gate predicate: record_problems, then one `<item>: not asked` per item still NOT YET ASKED
    (or `asked, not answered`), then one `<item>: provenance not relayed` per answered item whose
    provenance is not the orchestrator's own AskUserQuestion with an accepted date, then (unless
    `rehearsal`) the REHEARSAL_TEXT tag. The 40 `not asked` lines on the skeleton; `[]` only when
    every item carries a relayed answer. Pure apart from the calendar date."""
    problems = record_problems(text) + _unasked_problems(text) + _relay_problems(text, rehearsal)
    if not rehearsal and REHEARSAL_TEXT in text:
        problems.append(REHEARSAL_TEXT_PROBLEM)
    return problems


# The rehearsal. Every answer below is a synthetic test input, never a developer statement and
# never written to disk: it is applied through apply_answers, call by call, to
# render_checkpoint_skeleton() with SYNTHETIC_PROVENANCE_DATE.
REHEARSAL_FORMS: Final[tuple[str, ...]] = (
    "all-first",
    "all-second",
    "all-not-ruling",
    "partial",
    "typed",
)
# The typed form answers this item under Other; no call follows the call that holds it.
TYPED_ITEMS: Final[tuple[str, ...]] = ("R53_04",)


def rehearsal_typed_text(item: str) -> str:
    """Copy-adapted from v61_closing_gate.rehearsal_typed_text (kept beside the rehearsal).
    Typed text with a double quote, a backslash and a non-ASCII letter, tagged with its item."""
    return (
        f'{REHEARSAL_TEXT} on {item}, with a "quote", a ' + chr(92) + " backslash and the letter "
        + chr(0xE9)
    )


def _first_label(item: str) -> str:
    return OFFERED_OPTIONS[item][0]


def rehearsal_answers(name: str) -> dict[str, tuple[str, str | None]]:
    """Copy-adapted from v61_closing_gate.rehearsal_answers, which names v6.1 items and forms.
    The answers of the rehearsed form `name`, one of REHEARSAL_FORMS."""
    if name == "all-first":
        return {item: (_first_label(item), None) for item in ITEM_IDS}
    if name == "all-second":
        return {item: (OFFERED_OPTIONS[item][1], None) for item in ITEM_IDS}
    if name == "all-not-ruling":
        return {item: (NOT_RULING_NOW, None) for item in ITEM_IDS}
    if name == "partial":
        return {item: (_first_label(item), None) for call in ASK_CALLS[:2] for item in call}
    if name == "typed":
        answers: dict[str, tuple[str, str | None]] = {}
        for call in ASK_CALLS:
            for item in call:
                if item in TYPED_ITEMS:
                    answers[item] = (OTHER_LABEL, rehearsal_typed_text(item))
                else:
                    answers[item] = (_first_label(item), None)
            if any(item in TYPED_ITEMS for item in call):
                break
        return answers
    raise KeyError(name)


def rehearse(name: str) -> str:
    """Copy-adapted from v61_closing_gate.rehearse, which reads g61.ASK_CALLS and calls
    g61.apply_answers. The form `name` applied to render_checkpoint_skeleton() through
    apply_answers only, call by call in ASK_CALLS order. In memory only; dated
    SYNTHETIC_PROVENANCE_DATE, so `gate_problems` reports it unless read with `rehearsal=True`."""
    answers = rehearsal_answers(name)
    text = render_checkpoint_skeleton()
    for call in ASK_CALLS:
        part = {item: answers[item] for item in call if item in answers}
        if part:
            text = apply_answers(
                text, part, asked_on=SYNTHETIC_PROVENANCE_DATE, rehearsal=True
            )
    return text


REHEARSAL_MARKS_ARMED: bool = True


def rehearsal_problems(text: str) -> list[str]:
    """Copy-adapted from v61_closing_gate.rehearsal_problems, which reads g61.ITEM_IDS. Every
    mark of a rehearsal: one REHEARSAL_DATE_PROBLEM per answered item dated
    SYNTHETIC_PROVENANCE_DATE, one DATE_WINDOW_PROBLEM per answered item dated outside the
    ruling window, then REHEARSAL_TEXT_PROBLEM when the tag is anywhere. `[]` when not armed."""
    if not REHEARSAL_MARKS_ARMED:
        return []
    bodies = _item_bodies(text)
    problems: list[str] = []
    for item in ITEM_IDS:
        if not _answered(text, item):
            continue
        date = provenance_date(bodies.get(item, ""))
        if date == SYNTHETIC_PROVENANCE_DATE:
            problems.append(REHEARSAL_DATE_PROBLEM.format(item=item))
        elif date is not None and not in_ruling_window(date):
            problems.append(DATE_WINDOW_PROBLEM.format(item=item))
    if REHEARSAL_TEXT in text:
        problems.append(REHEARSAL_TEXT_PROBLEM)
    return problems


def open_after_ruling(text: str) -> frozenset[str]:
    """Copy-adapted from v61_closing_gate.open_after_ruling, which reads g61.COVERS. The union of
    COVERS[item] over the items answered Reopen or Fix in a later milestone (REOPENED or
    FIX_LATER): ruled on, yet open and carried forward. Pure."""
    return frozenset(
        ident
        for item in ITEM_IDS
        if ruled_value(text, item) in OPEN_VALUES
        for ident in COVERS[item]
    )


# ---------------------------------------------------------------------------------------------
# 55-03 Task 2: the committed record read from git, the kept-rulings rule and the post-freeze
# chain rule (KGATE-03, SC5, R55-06). New in v6.2. The governed suite runs at F before the
# ruling, so nothing here requires the record to be ruled; every rule is pure over its inputs.
# ---------------------------------------------------------------------------------------------

CHECKPOINT_RELATIVE_PATH: Final[str] = f"{PHASE_RELATIVE_DIR}/55-CHECKPOINT-CLOSING-GATE.md"
MEASURE_RELATIVE_PATH: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-55.json"
MISMATCH_RELATIVE_PATH: Final[str] = f"{PHASE_RELATIVE_DIR}/55-SUITE-MISMATCH.md"
RUN_RECORD_RELATIVE_PATH: Final[str] = f"{PHASE_RELATIVE_DIR}/55-RUN-RECORD.md"
EMS_RECORD_RELATIVE_PATH: Final[str] = f"{PHASE_RELATIVE_DIR}/55-EMS-RECORD.md"
# The records commit REC holds the packet, the run record and exactly one of the two suite
# records, and nothing outside this set.
RECORDS_SET: Final[frozenset[str]] = frozenset(
    {MEASURE_RELATIVE_PATH, MISMATCH_RELATIVE_PATH, RUN_RECORD_RELATIVE_PATH, PACKET_RELATIVE_PATH}
)
SUITE_RECORDS: Final[frozenset[str]] = frozenset({MEASURE_RELATIVE_PATH, MISMATCH_RELATIVE_PATH})
# After R, a commit touching any of these (or the EMS record, or RECORDS_SET) is a problem.
FROZEN_PREFIXES: Final[tuple[str, ...]] = ("src/", "schemas/", "scripts/", "tests/")


def committed_checkpoint_text(commit: str = "HEAD") -> str:
    """The checkpoint record as committed at `commit`: the `git show` bytes decoded UTF-8 (never
    the working tree, never cp1252). A failed git read raises CarryScanError."""
    return _git("show", f"{commit}:{CHECKPOINT_RELATIVE_PATH}").decode("utf-8")


ChainRow = tuple[str, tuple[str, ...], frozenset[str]]
CHAIN_ARMED: bool = True


def _records_commit_problem(files: frozenset[str]) -> str | None:
    """Why `files` is not a records commit's set, or None."""
    if not files <= RECORDS_SET:
        return f"holds {sorted(files - RECORDS_SET)}, outside the records set"
    if PACKET_RELATIVE_PATH not in files or RUN_RECORD_RELATIVE_PATH not in files:
        return "lacks the packet or the run record"
    if len(files & SUITE_RECORDS) != 1:
        return "holds not exactly one of the measurement and mismatch records"
    return None


def _after_r_problem(files: frozenset[str]) -> str | None:
    """Why a commit after R may not touch `files`, or None."""
    if CHECKPOINT_RELATIVE_PATH in files and files != {CHECKPOINT_RELATIVE_PATH}:
        return f"touches the checkpoint with {sorted(files - {CHECKPOINT_RELATIVE_PATH})}"
    frozen = sorted(
        path
        for path in files
        if path.startswith(FROZEN_PREFIXES)
        or path in RECORDS_SET
        or path == EMS_RECORD_RELATIVE_PATH
    )
    if frozen:
        return f"touches {frozen} after R"
    return None


def post_freeze_chain_problems(rows: list[ChainRow]) -> list[str]:
    """Pure. `rows` are the commits after F, oldest first, as `(sha, parents, files)`. Accepted:
    an optional first row whose files are exactly {EMS record} (E2); then REC, the first row that
    touches RECORDS_SET, whose files hold the packet, the run record and exactly one of the
    measurement and mismatch records, and nothing outside RECORDS_SET; then R, the first later
    row that touches the checkpoint, whose files are exactly {checkpoint}; after R, a row that
    touches the checkpoint touches only it, and no row touches `src/`, `schemas/`, `scripts/`,
    `tests/`, the EMS record or RECORDS_SET. A merge row is a problem anywhere; any other row
    before REC, or between REC and R, is a problem. A chain that ends before REC or before R is
    not a problem (state-tolerant). At most one problem per row. `[]` when not armed."""
    if not CHAIN_ARMED:
        return []
    problems: list[str] = []
    stage = "before REC"
    for index, (sha, parents, files) in enumerate(rows):
        tag = sha[:10]
        if len(parents) > 1:
            problems.append(f"{tag}: a merge commit after F")
            continue
        if stage == "before REC":
            if index == 0 and files == {EMS_RECORD_RELATIVE_PATH}:
                continue
            if files & RECORDS_SET:
                stage = "before R"
                why = _records_commit_problem(files)
                if why is not None:
                    problems.append(f"REC {tag}: {why}")
                continue
            problems.append(f"{tag}: a commit after F before the records commit")
            continue
        if stage == "before R":
            if CHECKPOINT_RELATIVE_PATH in files:
                stage = "after R"
                if files != {CHECKPOINT_RELATIVE_PATH}:
                    problems.append(f"R {tag}: touches {sorted(files)}, not the checkpoint alone")
                continue
            problems.append(f"{tag}: a commit between the records commit and R")
            continue
        why = _after_r_problem(files)
        if why is not None:
            problems.append(f"{tag}: {why}")
    return problems


def kept_rulings_problems(earlier: str, later: str) -> list[str]:
    """Pure. One problem per item ruled in `earlier` (a ruling body that is not the sentinel)
    whose ruling body in `later` is absent or not equal to it, character for character."""
    before = _item_bodies(earlier)
    after = _item_bodies(later)
    return [
        f"{item}: the ruling body in the earlier record is not kept in the later one"
        for item in ITEM_IDS
        if item in before
        and before[item].strip() != NOT_YET_RULED
        and after.get(item) != before[item]
    ]
