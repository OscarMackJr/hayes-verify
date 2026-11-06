"""Phase 40 checkpoint record (40-02): the unruled list of pinned edits, put under test.

Decisions: D40-05 (the full list is built from the code into one unruled record before any
existing assertion is edited), D40-07 (no test is renamed or deleted) and D40-08 (one question
per group; a group not approved stays NOT YET RULED).

What this module holds. `ITEMS` is the item table and `BLOCKS` the eleven questions with their
options. `render_record` is the one writer of the record: the questions that name items are
assembled from `ITEMS`, so the table and the questions cannot drift. `parse_checkpoint`,
`checkpoint_problems`, `record_answer` and the routing functions read and extend the record as
text; none of them reads or writes a file. The tests judge the record on disk and, on in-memory
copies, every answered form the grammar accepts.

What it does not prove. These tests check structure only. No test can show that an answer is
the developer's: an agent could type the same bytes, and the only control for that is the
blocking human checkpoint of plan 40-03, asked through the orchestrator's own questions.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_suite_shard_signed_list.py
"""

from __future__ import annotations

import datetime
import hashlib
import re
from pathlib import Path
from typing import Final

ROOT: Final[Path] = Path(__file__).resolve().parent.parent
PHASE_DIR: Final[Path] = ROOT / ".planning" / "phases" / "40-six-shard-governed-suite"
RECORD_PATH: Final[Path] = PHASE_DIR / "40-CHECKPOINT-SHARD-EDITS.md"
GATE_PLAN_PATH: Final[Path] = PHASE_DIR / "40-03-PLAN.md"
OPENING_COMMIT: Final[str] = "409ceff8a261ff3277b10a16daf0138bcebef48b"

# Computed from the written record once it was final (see Task 1 of plan 40-02).
QUESTIONS_DIGEST: Final[str] = "8143038fe4fef9a84ba126bd11dbb980940c4efdf62c2e50b04766569103f5bb"
PREAMBLE_DIGEST: Final[str] = "c3b9e92d0f7e322c7d16fdee3f20ce07b5b870e4266630de989c0d4a37a7dfbb"
SKELETON_SHA256: Final[str] = "a0a51deba10494196af7f24af93d5ebc94a5c98330f660fa4dcd913bfaef75fb"

STATUSES: Final[tuple[str, ...]] = ("NOT PERFORMED", "PARTLY PERFORMED", "PERFORMED")
BLOCK_IDS: Final[tuple[str, ...]] = (
    "D1",
    "D2",
    "D3",
    "D4",
    "D5",
    "G1",
    "G2",
    "G3",
    "G4",
    "G5",
    "GM",
)
ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    ("D1", "D2", "D3", "D4"),
    ("D5", "G1", "G2", "G3"),
    ("G4", "G5", "GM"),
)
STEERING_WORDS: Final[tuple[str, ...]] = ("recommend", "suggest", "prefer", "default")
NOT_YET_ASKED: Final[str] = "NOT YET ASKED"
NOT_YET_RULED: Final[str] = "NOT YET RULED"
PROVENANCE: Final[str] = (
    "Asked by the orchestrator's own AskUserQuestion in the main session on {date}; "
    "not relayed through any subagent."
)
STATUS_LABEL: Final[str] = "**Status:**"
NOTES_LABEL: Final[str] = "**Free-text notes (verbatim):**"
FENCE: Final[str] = "````"
LABELS: Final[tuple[tuple[str, str], ...]] = (
    ("covers", "**Covers:**"),
    ("question", "**Question:**"),
    ("options", "**Options offered, in order:**"),
    ("ruling", "### Developer Ruling"),
    ("asked", "**Asked:**"),
    ("selection", "**Option selected (verbatim):**"),
    ("notes", NOTES_LABEL),
    ("provenance", "**Provenance:**"),
)
D2_ROUTE: Final[dict[str, str]] = {
    "Sixth group": "GM",
    "With G1": "G1",
    "With G2": "G2",
    "With G3": "G3",
}
MARKER: Final[str] = "Only if your answer to D2 was"
M4_DISCLOSURE: Final[str] = "Item M4 is already begun and is not approved."
M4_SENTENCE: Final[str] = (
    "Three M4 rows were added before this question was asked. If M4 is not approved, no "
    "further row is added, the work that needs one stops for you, and no agent removes the "
    "three rows unless you say so."
)
APPROVE_SENTENCE: Final[str] = (
    "`Approve` means the changes stated for these items may be made, and no others; "
    "`Not ruling now` leaves the items NOT YET RULED and their changes not made."
)
TYPED_SENTENCE: Final[str] = "A typed answer is recorded verbatim and approves nothing."
MIDDLE_SENTENCES: Final[dict[str, str]] = {
    "G3": (
        "The E7a nodes of plan 40-01 are already committed and additive; the five of plan "
        "40-04 follow this ruling."
    ),
    "G4": "The dispatch template is ruled by D3, not here.",
    "G5": "No Phase 38 or Phase 39 record is edited, re-opened or re-ruled.",
}

_HEADING: Final = re.compile(r"^## (D[1-5]|G[1-5]|GM) -- (.+)$")
_OPTION: Final = re.compile(r"^([1-9][0-9]*)\. `([^`]+)` :: (.+)$")
_DATE: Final = re.compile(r"^\d{4}-\d\d-\d\d$")
_NOTE_COUNT: Final = re.compile(r"^([1-9][0-9]*) lines$")
_ITEM_ID: Final = re.compile(r"\b([EMS][0-9]+a?) \(")
_COVER_ID: Final = re.compile(r"\b([EMS][0-9]+a?)\b")
_TASK_TAG: Final = re.compile(r"^<task\s+([^>]*)>$", re.MULTILINE)
_ATTRIBUTE: Final = re.compile(r'(\w+)="([^"]*)"')

ITEMS: Final[tuple[dict, ...]] = (
    {
        "id": "E1",
        "file": "tests/test_suite_shard_partition.py",
        "kind": "named",
        "nodes": ("SHARD_NAMES",),
        "change": "holds the six names `shard-1` to `shard-6` where it held three (D40-04)",
        "block": "G1",
    },
    {
        "id": "E2",
        "file": "tests/test_suite_shard_partition.py",
        "kind": "named",
        "nodes": ("manifest_shape_problems",),
        "change": (
            "its message reads `shards are not exactly shard-1 to shard-6`; its condition is "
            "not changed (D40-04)"
        ),
        "block": "G1",
    },
    {
        "id": "E3",
        "file": "tests/test_suite_shard_partition.py",
        "kind": "named",
        "nodes": ("test_the_manifest_has_the_pinned_shape_and_three_shards",),
        "change": (
            "plants six shards where it planted three, and a five-shard wrong-count control "
            "where it planted two; its name is kept (D40-04, D40-07)"
        ),
        "block": "G1",
    },
    {
        "id": "E4",
        "file": "tests/test_demo3_debt_pins.py",
        "kind": "named",
        "nodes": ("test_the_manifest_recorded_figures_equal_the_base_blob",),
        "change": (
            "the three lines that read the working-tree manifest are removed and nothing is "
            "added; the assertion on the blob at `87b5711700` stays; `RECORDED_FIGURES` is not "
            "edited (D40-02)"
        ),
        "block": "G2",
    },
    {
        "id": "E5",
        "file": "tests/test_demo3_debt_suite_measurement.py",
        "kind": "named",
        "nodes": ("test_the_measurement_record_holds_the_close_run_figures",),
        "change": (
            "both `snapshot_problems` calls read the manifest blob at "
            "`d0667e2278268d5721d66490372c3da5a63e0a42` where they read the working tree; the "
            "record, the planted controls and the name are not changed (D40-03)"
        ),
        "block": "G2",
    },
    {
        "id": "E5a",
        "file": "tests/test_demo3_debt_suite_measurement.py",
        "kind": "added",
        "nodes": ("manifest_at",),
        "change": (
            "added after `manifest_files_at`; returns the parsed manifest blob at a commit; no "
            "existing node is changed by it (D40-03)"
        ),
        "block": "G2",
    },
    {
        "id": "E6",
        "file": "scripts/suite_shard_tools.py",
        "kind": "named",
        "nodes": ("_cmd_assign",),
        "change": (
            "reads every `--junit` file, the estimates file and the shard count; prints "
            "`REFUSED` and exits 1 for an untimed file with no estimate; with one `--junit` "
            "and no new argument it behaves as before (D40-09, D40-10, D40-11)"
        ),
        "block": "G3",
    },
    {
        "id": "E7",
        "file": "scripts/suite_shard_tools.py",
        "kind": "named",
        "nodes": ("main", "<imports>",),
        "change": (
            "`--junit` becomes repeatable; `--shards`, `--estimates` and `--weights-out` are "
            "added; the commands `union-check` and `measure-record` are added; `hashlib` is "
            "imported; `compare`, `summarize` and `collect-check` are not changed (D40-13, "
            "D40-15)"
        ),
        "block": "G3",
    },
    {
        "id": "E7a",
        "file": "scripts/suite_shard_tools.py",
        "kind": "added",
        "nodes": (
            "S13_TIMEOUT_IDS",
            "EXPECTED_FAILED_IDS",
            "ESTIMATE_RULE",
            "ESTIMATE_KEYS",
            "ESTIMATE_ENTRY_KEYS",
            "EstimateError",
            "file_case_counts_from_xml",
            "merged_junit",
            "load_estimates",
            "weigh",
            "union_problems",
            "lightest_shard",
            "weight_table",
            "measured_manifest",
            "measurement_record",
            "_cmd_union_check",
            "_cmd_measure_record",
        ),
        "change": (
            "added beside the existing nodes; no existing node is changed by them (D40-09 to "
            "D40-13, D40-15)"
        ),
        "block": "G3",
    },
    {
        "id": "E9",
        "file": ".planning/suite-runtime/SUITE-SHARD-PROCEDURE.md",
        "kind": "whole-file",
        "nodes": (),
        "change": (
            "rewritten for six serial shards: no unsharded baseline (RS3), the assignment with "
            "estimates, the union check, the measurement record, the rule for a later new file "
            "and the one re-run rule (D40-09 to D40-16)"
        ),
        "block": "G4",
    },
    {
        "id": "E10",
        "file": ".planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md",
        "kind": "whole-file",
        "nodes": (),
        "change": (
            "rule 4 gains an exception for an edit that a developer-signed list names, and "
            "rules 1 and 15 stop naming a baseline run; or the file is left unedited (the "
            "planner's proposal under CONTEXT, Claude's Discretion; the choice is D3)"
        ),
        "block": "D3",
    },
    {
        "id": "M1",
        "file": "tests/suite_shards.json",
        "kind": "manifest",
        "nodes": (),
        "change": (
            "six shards assigned from the Phase 39 close-run timings and the estimates, "
            "`measured: false` (D40-01, D40-09, D40-11)"
        ),
        "block": "D2 route",
    },
    {
        "id": "M2",
        "file": "tests/suite_shards.json",
        "kind": "manifest",
        "nodes": (),
        "change": (
            "re-assigned once from the new six-shard timings, `measured: false`, only if a "
            "shard measures 3600 s or more (D40-14)"
        ),
        "block": "D2 route",
    },
    {
        "id": "M3",
        "file": "tests/suite_shards.json",
        "kind": "manifest",
        "nodes": (),
        "change": (
            "`measured: true` with the six counts, the six seconds and the collect-only total "
            "(D40-15)"
        ),
        "block": "D2 route",
    },
    {
        "id": "M4",
        "file": "tests/suite_shards.json",
        "kind": "manifest",
        "nodes": (),
        "change": (
            "one row per new Phase 40 test file: three were added before this checkpoint by "
            "plans 40-01 and 40-02, and up to two more follow in plan 40-08 (D40-01, D40-12)"
        ),
        "block": "D2 route",
    },
    {
        "id": "S1",
        "file": ".planning/phases/40-six-shard-governed-suite/40-SHARD-SUPERSESSION.md",
        "kind": "new-file",
        "nodes": (),
        "change": (
            "supersedes rows TD33-01, TD33-02, TD33-03 and the CARRIED_RESHARD answer going "
            "forward; neither source is edited (CONTEXT, Phase Boundary: \"superseded in a new "
            "record, never rewritten\"; the record's form is the planner's proposal)"
        ),
        "block": "G5",
    },
)

_HEADERS: Final[dict[str, str]] = {
    "D1": "List bound",
    "D2": "Manifest",
    "D3": "Template",
    "D4": "Second pass",
    "D5": "Slack rule",
    "G1": "Partition",
    "G2": "Phase 39 pin",
    "G3": "Shard tool",
    "G4": "Procedure",
    "G5": "TD33 rows",
    "GM": "Manifest set",
}

_COVERS: Final[dict[str, str]] = {
    "D1": "no item",
    "D2": "no item",
    "D3": "E10",
    "D4": "no item",
    "D5": "no item",
    "G1": "E1, E2, E3; and M1, M2, M3, M4 only if D2 is answered With G1",
    "G2": "E4, E5, E5a; and M1, M2, M3, M4 only if D2 is answered With G2",
    "G3": "E6, E7, E7a; and M1, M2, M3, M4 only if D2 is answered With G3",
    "G4": "E9",
    "G5": "S1",
    "GM": "M1, M2, M3, M4; asked only if D2 is answered Sixth group",
}

_LITERAL_QUESTIONS: Final[dict[str, str]] = {
    "D1": (
        "D40-06 requires every file that existed at the opening commit 409ceff8a2 and differs "
        "under tests/, scripts/ and .planning/suite-runtime/ to be on the signed list, with "
        "every changed existing node named. The comparison needs an end point, because later "
        "phases add manifest rows and Phase 45 changes the manifest's figures. Which end point "
        "is used? `B1 pinned closing commit`: the comparison ends at a commit id written into "
        "a late test file at the close of Phase 40; edits after that commit are not seen by "
        "the test, and the late file is in no measured shard run. `B2 HEAD-relative`: the "
        "comparison ends at HEAD each time the test runs. The list names files and nodes, not "
        "contents, so under B2 a later change to an already-listed node or to the manifest's "
        "figures is not caught; what B2 catches is a later edit to a pre-existing file or node "
        "that is not on the list. A later phase's legitimate edit of that kind turns the test "
        "red, and B2 has no registry through which that phase could sign the edit; the only "
        "way forward then is a new ruling on the test itself. `B3 per-phase lists`: as B2, but "
        "the approved set is the union of a registry of signed lists, one per phase, so a "
        "later phase can sign its own edits; this adds a signing duty to Phases 41 to 45. A "
        "typed answer is recorded verbatim and selects none of the three; no real completeness "
        "assertion is then written and ROADMAP criterion 4 is not claimed."
    ),
    "D2": (
        "Items M1, M2, M3 and M4 are edits to the manifest tests/suite_shards.json and are in "
        "none of the five groups of D40-08. Where are they ruled? `Sixth group`: block GM is "
        "asked on its own and rules the four items; G1, G2 and G3 then cover none of them. "
        "`With G1`, `With G2` or `With G3`: GM is not asked; that group's one answer rules its "
        "own items and the four M items together, and that group's question states the four M "
        "items in its final clause. Three M4 rows are already in the manifest, added before "
        "this checkpoint for new test files; the block chosen here is the one that rules them. "
        "A typed answer is recorded verbatim and selects no block; M1 to M4 are then ruled by "
        "no block, the six-shard manifest commit is not made and no further row is added."
    ),
    "D4": (
        "D40-14 is already ruled: a shard measured at 3600 s or more gets one automatic "
        "re-assignment and one re-run of all six shards, then a stop. The shard that holds "
        "only tests/test_demo0_summary_mutation_kills.py (2862.69 s alone) cannot be made "
        "lighter by re-assignment, and a pass costs about 4.5 to 5 hours. Does the one pass "
        "apply in every case? `Every case`: the pass runs whichever shard is at 3600 s or "
        "more. `Not single-file`: when every shard at 3600 s or more holds exactly one file, "
        "no pass runs and the work stops for you at once; otherwise the pass runs. If this "
        "question is not answered, D40-14 stands as ruled and the pass applies in every case. "
        "A typed answer is recorded verbatim and is a stop on any shard at 3600 s or more, "
        "because no agent interprets typed text. In every case the pass also needs item M2 "
        "approved."
    ),
    "D5": (
        "D40-12 places a later new test file on the shard with the lowest recorded seconds, "
        "lowest index on a tie. A measured shard's recorded count must stay at or above the "
        "AST floor of its files, so that shard can lack room for the new file. What happens "
        "then? `Next lightest`: the file goes to the shard with the lowest recorded seconds "
        "among those with room, lowest index on a tie. `Stop for me`: the work stops and "
        "reports the shard, its room and the room needed. A typed answer is recorded verbatim "
        "and is treated as a stop. This applies to the late test files of Phase 40; the "
        "procedure document of item E9 states the answer for later phases."
    ),
}

_D3_TAIL: Final[str] = (
    "`Edit it`: rule 4 gains the words 'except an edit the signed record of Phase 40 names', "
    "and rules 1 and 15 say 'a collection or shard run' where they say baseline. `Leave "
    "unedited`: the file is not edited and is named on this list as not edited; dispatch "
    "prompts cite the signed record for the listed edits. Both pass the documents test. A "
    "typed answer is recorded verbatim and the file is then not edited."
)

_OPTIONS: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    "D1": (
        (
            "B1 pinned closing commit",
            (
                "Compare the opening commit with a commit id fixed at the close of Phase 40, "
                "in a late test file."
            ),
        ),
        (
            "B2 HEAD-relative",
            (
                "Compare the opening commit with HEAD each time the test runs, against this "
                "one list."
            ),
        ),
        (
            "B3 per-phase lists",
            (
                "Compare the opening commit with HEAD against the union of one signed list per "
                "phase."
            ),
        ),
    ),
    "D2": (
        (
            "Sixth group",
            "Block GM is asked on its own and rules M1, M2, M3 and M4.",
        ),
        (
            "With G1",
            (
                "G1's one answer rules M1, M2, M3 and M4 together with E1, E2 and E3; GM is "
                "not asked."
            ),
        ),
        (
            "With G2",
            (
                "G2's one answer rules M1, M2, M3 and M4 together with E4, E5 and E5a; GM is "
                "not asked."
            ),
        ),
        (
            "With G3",
            (
                "G3's one answer rules M1, M2, M3 and M4 together with E6, E7 and E7a; GM is "
                "not asked."
            ),
        ),
    ),
    "D3": (
        (
            "Edit it",
            "Rules 1, 4 and 15 of the dispatch template are edited as the question states.",
        ),
        (
            "Leave unedited",
            "The dispatch template is not edited and is named on the list as not edited.",
        ),
    ),
    "D4": (
        (
            "Every case",
            "The one pass runs whichever shard is at 3600 s or more.",
        ),
        (
            "Not single-file",
            "No pass when every shard at 3600 s or more holds one file; the work stops for you.",
        ),
    ),
    "D5": (
        (
            "Next lightest",
            "Use the lowest-seconds shard that has room, lowest index on a tie.",
        ),
        (
            "Stop for me",
            "Stop and report the shard, its room and the room needed.",
        ),
    ),
    "G1": (
        (
            "Approve",
            (
                "The items this question names are approved as stated; nothing else is "
                "covered. M1 to M4 are covered only under the condition in its final clause."
            ),
        ),
        (
            "Not ruling now",
            "The items stay NOT YET RULED and their edits are not made.",
        ),
    ),
    "G2": (
        (
            "Approve",
            (
                "The items this question names are approved as stated; nothing else is "
                "covered. M1 to M4 are covered only under the condition in its final clause."
            ),
        ),
        (
            "Not ruling now",
            "The items stay NOT YET RULED and their edits are not made.",
        ),
    ),
    "G3": (
        (
            "Approve",
            (
                "The items this question names are approved as stated; nothing else is "
                "covered. M1 to M4 are covered only under the condition in its final clause."
            ),
        ),
        (
            "Not ruling now",
            "The items stay NOT YET RULED and their edits are not made.",
        ),
    ),
    "G4": (
        (
            "Approve",
            "The items this question names are approved as stated; nothing else is covered.",
        ),
        (
            "Not ruling now",
            "The items stay NOT YET RULED and their edits are not made.",
        ),
    ),
    "G5": (
        (
            "Approve",
            "The items this question names are approved as stated; nothing else is covered.",
        ),
        (
            "Not ruling now",
            "The items stay NOT YET RULED and their edits are not made.",
        ),
    ),
    "GM": (
        (
            "Approve",
            "The items this question names are approved as stated; nothing else is covered.",
        ),
        (
            "Not ruling now",
            "The items stay NOT YET RULED and their edits are not made.",
        ),
    ),
}

_PREAMBLE: Final[tuple[tuple[str, str], ...]] = (
    (
        "note",
        (
            "**What this record is.** This is an agent-prepared record of a blocking "
            "checkpoint. It holds no ruling until the developer answers. Every ruling field "
            "below reads NOT YET ASKED or NOT YET RULED, on purpose, until the developer's own "
            "answer is written there."
        ),
    ),
    (
        "norec",
        "**No recommendation.** This record holds no recommendation and marks no option.",
    ),
    (
        "d407",
        (
            "**D40-07.** No test is renamed or deleted. "
            "`test_the_manifest_has_the_pinned_shape_and_three_shards` keeps its name while "
            "checking six shards."
        ),
    ),
    (
        "disclosure",
        (
            "**Disclosure.** (a) Three `files` rows were added to the manifest before this "
            "checkpoint for the new test files, and more would be added after it (item M4). "
            "They are already made; this record discloses them and the question of the D2 "
            "route asks about them. A row-only change is compared as parsed data and is not an "
            "assertion edit, but it is an edit to a pinned file and the planner does not rule "
            "on it. Item M4 is already begun and is not approved. If the answer is not an "
            "approval: no further row is added, plan 40-05 and the row additions of plan 40-08 "
            "are stops, the orchestrator tells the developer so directly after the ruling "
            "commit, and no agent removes or reverts the three rows unless the developer says "
            "so. (b) `SHARD_NAMES` and `manifest_shape_problems` are not test functions and "
            "change (E1, E2). (c) The tool gained additive nodes before this checkpoint (E7a). "
            "(d) The manifest commit needs G1, G2, G3 and the D2 route all approved; if any is "
            "not, it is not made."
        ),
    ),
    (
        "limits",
        (
            "**Stated limits.** No test ties the manifest's recorded figures to the new "
            "measurement record (D40-02, D40-15). The node comparison uses `ast.dump`, so a "
            "comment-only edit is seen at file level only. A node added to a pre-existing file "
            "is not compared node by node (D40-06 counts changed existing nodes): the file "
            "must be on an approved item, and no test checks that an `added` item names every "
            "new node. For `scripts/suite_shard_tools.py` alone a plan command, which is not a "
            "test, compares the file's new top-level node names with E7a's tuple and exits "
            "non-zero on any difference: plan 40-01 Task 1 runs it before this checkpoint over "
            "the first twelve names, and plan 40-04 Tasks 1 and 2 run it after G3 is approved "
            "over all seventeen. It runs at those points and at no later time, and no such "
            "command exists for E5a."
        ),
    ),
    (
        "writer",
        (
            "**Only the orchestrator writes a ruling field, and only verbatim.** The "
            "orchestrator asks the questions through its own AskUserQuestion calls in the main "
            "session and writes each answer through `record_answer`. No subagent asks a "
            "question, writes an answer or states which answer it expects. This checkpoint is "
            "never auto-approved, whatever the workflow mode. If a checkpoint has not been "
            "performed, the correct record is that it has not been performed."
        ),
    ),
    (
        "covers",
        (
            "**A ruling covers only what its question named.** The blocks are independent: an "
            "answer to one never implies an answer to another, and a block left NOT YET ASKED "
            "stays unruled. A typed answer is recorded verbatim and approves nothing."
        ),
    ),
    (
        "items",
        (
            "**Item table.** The table lists every item. Each Change cell is the sentence that "
            "the ruling question repeats. The Ruled by column names the block whose answer "
            "rules the item; `D2 route` means block GM when D2 is answered `Sixth group`, and "
            "block G1, G2 or G3 when D2 is answered `With G1`, `With G2` or `With G3`. M4 is "
            "on that route too. Until that block is answered `Approve`, M4 is disclosed and "
            "not approved."
        ),
    ),
)



def node_cell(item: dict) -> str:
    """The Node cell of an item, rendered from its kind and its nodes (never typed)."""
    names = ", ".join(f"`{name}`" for name in item["nodes"])
    kind = item["kind"]
    if kind == "named":
        return names
    if kind == "added":
        return "new: " + names
    return {"whole-file": "whole file", "manifest": "manifest", "new-file": "new file"}[kind]


def item_statement(item: dict) -> str:
    """The sentence a question uses for an item: id, file, Node cell and the Change cell."""
    return f"{item['id']} ({item['file']}; {node_cell(item)}): {item['change']}."


_BY_ID: Final[dict[str, dict]] = {item["id"]: item for item in ITEMS}
M_IDS: Final[tuple[str, ...]] = ("M1", "M2", "M3", "M4")


def _statements(ids: tuple[str, ...] | list[str]) -> str:
    return " ".join(item_statement(_BY_ID[ident]) for ident in ids)


def _own_ids(block_id: str) -> list[str]:
    """The ids of the items that the table assigns to `block_id` (GM: the D2 route items)."""
    wanted = "D2 route" if block_id == "GM" else block_id
    return [item["id"] for item in ITEMS if item["block"] == wanted]


def _group_question(block_id: str) -> str:
    ids = _own_ids(block_id)
    parts = [f"{block_id} asks for your ruling on {', '.join(ids)}.", _statements(ids)]
    if block_id in MIDDLE_SENTENCES:
        parts.append(MIDDLE_SENTENCES[block_id])
    parts += [APPROVE_SENTENCE, TYPED_SENTENCE]
    if block_id in ("G1", "G2", "G3"):
        parts.append(
            f"{MARKER} `With {block_id}`, this answer also rules M1, M2, M3 and M4, which "
            f"are: {_statements(M_IDS)} {M4_SENTENCE} If your answer to D2 was anything "
            "else, this answer covers none of M1, M2, M3 and M4."
        )
    if block_id == "GM":
        parts.append(
            "This question is asked only if your answer to D2 was `Sixth group`. "
            + M4_SENTENCE
        )
    return " ".join(parts)


def _build_blocks() -> tuple[dict, ...]:
    questions = dict(_LITERAL_QUESTIONS)
    questions["D3"] = f"D3 asks for your ruling on E10. {_statements(['E10'])} {_D3_TAIL}"
    for block_id in ("G1", "G2", "G3", "G4", "G5", "GM"):
        questions[block_id] = _group_question(block_id)
    return tuple(
        {
            "id": block_id,
            "header": _HEADERS[block_id],
            "covers": _COVERS[block_id],
            "question": questions[block_id],
            "options": _OPTIONS[block_id],
        }
        for block_id in BLOCK_IDS
    )


BLOCKS: Final[tuple[dict, ...]] = _build_blocks()


def _item_table_lines() -> list[str]:
    lines = ["| Id | File | Node | Change | Ruled by |", "|----|------|------|--------|----------|"]
    for item in ITEMS:
        cells = (item["id"], item["file"], node_cell(item), item["change"], item["block"])
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def _block_lines(block: dict) -> list[str]:
    lines = [
        f"## {block['id']} -- {block['header']}",
        "",
        f"{LABELS[0][1]} {block['covers']}",
        "",
        f"{LABELS[1][1]} {block['question']}",
        "",
        LABELS[2][1],
    ]
    for number, (label, description) in enumerate(block["options"], start=1):
        lines.append(f"{number}. `{label}` :: {description}")
    lines += [
        "",
        LABELS[3][1],
        "",
        f"{LABELS[4][1]} {NOT_YET_ASKED}",
        f"{LABELS[5][1]} {NOT_YET_RULED}",
        f"{LABELS[6][1]} {NOT_YET_RULED}",
        f"{LABELS[7][1]} {NOT_YET_ASKED}",
        "",
    ]
    return lines


def render_record() -> str:
    """The unruled record, LF only: preamble, item table, eleven blocks. The one writer."""
    paragraphs = dict(_PREAMBLE)
    lines = [
        "# Phase 40 -- Shard Edits Checkpoint Record",
        "",
        f"{STATUS_LABEL} NOT PERFORMED",
        "",
        (
            f"**Opening commit.** `{OPENING_COMMIT}`. Every comparison of this record is made "
            "against that commit."
        ),
        "",
    ]
    for key in ("note", "norec", "d407", "disclosure", "limits", "writer", "covers", "items"):
        lines += [paragraphs[key], ""]
    lines += _item_table_lines()
    lines.append("")
    for block in BLOCKS:
        lines += _block_lines(block)
    return "\n".join(lines)


# ---------------------------------------------------------------------------------------------
# Parsing and checking the record
# ---------------------------------------------------------------------------------------------


def _label_value(line: str, label: str) -> str | None:
    """The text after `label` on `line`, or `None` when the line is not that field."""
    if line == label:
        return ""
    if line.startswith(label + " "):
        return line[len(label) + 1 :]
    return None


def parse_checkpoint(text: str) -> tuple[str, list[dict]]:
    """The status line and one mapping per block; raises `ValueError` on anything unparsed.

    Block keys: id, header, covers, question, options (a list of `label` and `description`
    mappings), asked, selection, notes, fence (the fenced lines joined by LF, or `None`),
    provenance. A typed note is stored as `<N> lines` on the notes line, a line of four
    backticks, exactly N lines, and a line of four backticks. The N lines are never inspected.
    """
    lines = text.split("\n")
    statuses: list[str] = []
    blocks: list[dict] = []
    step = 0
    index = 0
    while index < len(lines):
        number = index + 1
        line = lines[index]
        index += 1
        if line.startswith("## "):
            if blocks and step != len(LABELS):
                raise ValueError(f"line {number}: block {blocks[-1]['id']} is incomplete")
            found = _HEADING.match(line)
            if not found:
                raise ValueError(f"line {number}: the heading does not parse")
            blocks.append({"id": found.group(1), "header": found.group(2), "fence": None})
            step = 0
            continue
        if not blocks:
            if line.startswith(STATUS_LABEL):
                value = _label_value(line, STATUS_LABEL)
                if not value:
                    raise ValueError(f"line {number}: the status line does not parse")
                statuses.append(value)
            continue
        if not line.strip():
            continue
        if step >= len(LABELS):
            raise ValueError(f"line {number}: text after the last field of {blocks[-1]['id']}")
        key, label = LABELS[step]
        value = _label_value(line, label)
        if value is None:
            raise ValueError(f"line {number}: expected the field {label}")
        step += 1
        if key == "ruling":
            if value:
                raise ValueError(f"line {number}: text on the ruling heading")
            continue
        if key == "options":
            if value:
                raise ValueError(f"line {number}: text on the options heading")
            found_options: list[dict] = []
            while index < len(lines):
                option = _OPTION.match(lines[index])
                if not option:
                    break
                if int(option.group(1)) != len(found_options) + 1:
                    raise ValueError(f"line {index + 1}: the options are not counted from 1")
                found_options.append({"label": option.group(2), "description": option.group(3)})
                index += 1
            if not found_options:
                raise ValueError(f"line {number}: the options heading has no option line")
            blocks[-1]["options"] = found_options
            continue
        blocks[-1][key] = value
        if key == "notes":
            counted = _NOTE_COUNT.match(value)
            if counted:
                count = int(counted.group(1))
                if index >= len(lines) or lines[index] != FENCE:
                    raise ValueError(f"line {index + 1}: the opening fence is not four backticks")
                close = index + 1 + count
                if close >= len(lines) or lines[close] != FENCE:
                    raise ValueError(
                        "a fenced note is not closed by a line of four backticks "
                        f"after its {count} stated lines"
                    )
                blocks[-1]["fence"] = "\n".join(lines[index + 1 : close])
                index = close + 1
            elif index < len(lines) and lines[index].startswith(FENCE):
                raise ValueError(f"line {index + 1}: a fenced note without a stated line count")
    if blocks and step != len(LABELS):
        raise ValueError(f"block {blocks[-1]['id']} is incomplete")
    if len(statuses) != 1:
        raise ValueError(f"{len(statuses)} status lines, expected 1")
    if not blocks:
        raise ValueError("no block was found")
    return statuses[0], blocks


def _holds_an_answer(block: dict) -> bool:
    return block["asked"] != NOT_YET_ASKED or block["selection"] != NOT_YET_RULED


def derived_status(blocks: list[dict]) -> str:
    """NOT PERFORMED when nothing is asked; PERFORMED when the core blocks are asked.

    PERFORMED needs D1 to D5 and G1 to G5 asked, and GM asked or D2 answered with a
    `With G<n>` label (then GM is never asked). Anything else with an answer is PARTLY.
    """
    asked = {block["id"] for block in blocks if block["asked"] != NOT_YET_ASKED}
    if not asked:
        if any(_holds_an_answer(block) for block in blocks):
            return "PARTLY PERFORMED"
        return "NOT PERFORMED"
    core = {f"D{n}" for n in range(1, 6)} | {f"G{n}" for n in range(1, 6)}
    d2 = next((block for block in blocks if block["id"] == "D2"), None)
    routed = d2 is not None and d2["selection"] in {f'"With G{n}"' for n in (1, 2, 3)}
    if core <= asked and ("GM" in asked or routed):
        return "PERFORMED"
    return "PARTLY PERFORMED"


def note_count(note: str) -> str:
    """The text the notes line carries for a typed note: its number of LF-separated lines."""
    return f"{len(note.split(chr(10)))} lines"


def _valid_date(value: str) -> bool:
    """Whether `value` matches `_DATE` and names a real calendar date.

    Limit (CR40-16, 40-REVIEW.md:549): any calendar date is accepted, such as `0001-01-01`,
    `9999-12-31` or a date earlier than the record's own commit, and the fixed provenance
    sentence then states that date.
    """
    if not _DATE.match(value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def block_problems(block: dict) -> list[str]:
    """Why a block's four ruling fields are neither all unruled nor all filled correctly."""
    unruled = [
        block["asked"] == NOT_YET_ASKED,
        block["selection"] == NOT_YET_RULED,
        block["notes"] == NOT_YET_RULED and block["fence"] is None,
        block["provenance"] == NOT_YET_ASKED,
    ]
    if all(unruled):
        return []
    if any(unruled):
        return ["the ruling fields are half-filled"]
    problems: list[str] = []
    if not _valid_date(block["asked"]):
        problems.append("the asked field is not a date")
    offered = {f'"{option["label"]}"' for option in block["options"]}
    selection = block["selection"]
    if selection != "Other" and selection not in offered:
        problems.append("the selection is not an offered label")
    elif selection == "Other":
        if block["fence"] is None or block["notes"] != note_count(block["fence"]):
            problems.append("an Other selection carries no fenced note")
    elif block["notes"] != "none" or block["fence"] is not None:
        problems.append("a label selection carries notes other than none")
    if block["provenance"] != PROVENANCE.format(date=block["asked"]):
        problems.append("the provenance sentence is not the fixed one")
    return problems


def _option_pairs(block: dict) -> list[tuple[str, str]]:
    pairs = []
    for option in block["options"]:
        if isinstance(option, dict):
            pairs.append((option["label"], option["description"]))
        else:
            pairs.append((option[0], option[1]))
    return pairs


def questions_digest(blocks) -> str:
    """sha256 over each block's id, header, covers, question and, in order, its options."""
    digest = hashlib.sha256()
    for block in blocks:
        head = f"{block['id']}\n{block['header']}\n{block['covers']}\n{block['question']}\n"
        digest.update(head.encode("utf-8"))
        for label, description in _option_pairs(block):
            digest.update(f"{label}\n{description}\n".encode())
        digest.update(b"--\n")
    return digest.hexdigest()


def _preamble_lines(text: str) -> list[str]:
    lines = text.split("\n")
    first = next((i for i, line in enumerate(lines) if line.startswith("## ")), len(lines))
    return lines[:first]


def preamble_digest(text: str) -> str:
    """sha256 over every line before the first block heading, the status line left out.

    The parser reads only the status line there, so without this pin a sentence that describes
    an answer could be added above the blocks, and the item table could be edited. The status
    line is left out because it changes when the developer rules.

    Limit (CR40-15, 40-REVIEW.md:539): the status line is left out wherever it stands, so its
    position above the first block is not pinned. Whitespace-only lines inside a block (NBSP,
    U+3000, blank lines after GM) and a trailing space on a ruling heading also give no
    `checkpoint_problems` message; only the skeleton test sees them. No text can be added so.
    """
    kept = [line for line in _preamble_lines(text) if not line.startswith(STATUS_LABEL)]
    return hashlib.sha256("\n".join(kept).encode("utf-8")).hexdigest()


def _steering_text(text: str, blocks: list[dict]) -> list[str]:
    """Every string of the record outside the typed notes: preamble, headers, questions."""
    found = list(_preamble_lines(text))
    for block in blocks:
        found += [block["header"], block["covers"], block["question"]]
        for label, description in _option_pairs(block):
            found += [label, description]
    return found


def checkpoint_problems(text: str) -> list[str]:
    """One message per structural or wording defect in the record; empty when it is sound."""
    problems: list[str] = []
    if "\r" in text:
        problems.append("the record holds a CR byte")
    try:
        status, blocks = parse_checkpoint(text)
    except ValueError as exc:
        return problems + [f"the record does not parse: {exc}"]
    if status not in STATUSES:
        problems.append(f"status {status!r} is not one of the three")
    elif status != derived_status(blocks):
        problems.append(f"status {status} differs from the derived {derived_status(blocks)}")
    if [block["id"] for block in blocks] != list(BLOCK_IDS):
        problems.append("the blocks are not D1 to D5, G1 to G5 and GM once each, in order")
    for block in blocks:
        problems += [f"{block['id']}: {why}" for why in block_problems(block)]
    if questions_digest(blocks) != QUESTIONS_DIGEST:
        problems.append("the headers, covers, questions and options differ from the pinned digest")
    if preamble_digest(text) != PREAMBLE_DIGEST:
        problems.append("the text before the first block differs from its pinned digest")
    if any("(Recommended)" in found for found in _steering_text(text, blocks)):
        problems.append("the record marks an option as recommended")
    return problems


# ---------------------------------------------------------------------------------------------
# Building an answered record (pure; no file is read or written)
# ---------------------------------------------------------------------------------------------


def _structural(lines: list[str]) -> list[int]:
    """The indexes of the lines that are not inside a counted note."""
    found: list[int] = []
    index = 0
    while index < len(lines):
        found.append(index)
        value = _label_value(lines[index], NOTES_LABEL)
        counted = _NOTE_COUNT.match(value) if value else None
        if counted and index + 1 < len(lines) and lines[index + 1] == FENCE:
            found.append(index + 1)
            index += 2 + int(counted.group(1))
        else:
            index += 1
    return found


def _block_span(lines: list[str], block: str) -> tuple[int, int]:
    """The `(start, end)` of a block; a heading typed inside a note is not a heading."""
    outside = _structural(lines)
    start = next(i for i in outside if lines[i].startswith(f"## {block} -- "))
    end = next((i for i in outside if i > start and lines[i].startswith("## ")), len(lines))
    return start, end


def with_answer(
    text: str, block: str, selection: str, note: str, asked_on: str, provenance: str | None = None
) -> str:
    """A copy of `text` with the four ruling fields of one block rewritten.

    A selection of `Other` writes the line count of `note` on the notes line and `note` inside
    a fence of four backticks; any other selection writes `note` on the notes line. The status
    line is not touched. Used by `record_answer` and by planted cases only.
    """
    lines = text.split("\n")
    start, end = _block_span(lines, block)
    inside = [i for i in _structural(lines) if start <= i < end]
    first = next(i for i in inside if lines[i].startswith("**Asked:**"))
    last = next(i for i in inside if i >= first and lines[i].startswith("**Provenance:**"))
    sentence = PROVENANCE.format(date=asked_on) if provenance is None else provenance
    if selection == "Other":
        notes = [f"{NOTES_LABEL} {note_count(note)}", FENCE, *note.split("\n"), FENCE]
    else:
        notes = [f"{NOTES_LABEL} {note}"]
    lines[first : last + 1] = [
        f"**Asked:** {asked_on}",
        f"**Option selected (verbatim):** {selection}",
        *notes,
        f"**Provenance:** {sentence}",
    ]
    return "\n".join(lines)


def with_status(text: str, status: str) -> str:
    lines = text.split("\n")
    index = next(i for i, line in enumerate(lines) if line.startswith(STATUS_LABEL))
    lines[index] = f"{STATUS_LABEL} {status}"
    return "\n".join(lines)


def rederived(text: str) -> str:
    """`text` with its status line set to the status its blocks derive."""
    _status, blocks = parse_checkpoint(text)
    return with_status(text, derived_status(blocks))


def unruled_form(text: str) -> str:
    """An in-memory copy of `text` as the record read before any answer: the skeleton.

    Every block's four ruling fields are set back to their unruled values and the status line
    reads `NOT PERFORMED`. Everything else is copied unchanged. It is never written to disk.
    """
    lines = text.split("\n")
    outside = _structural(lines)
    heads = [i for i in outside if lines[i].startswith("## ")]
    kept = lines[: heads[0]]
    for position, start in enumerate(heads):
        end = heads[position + 1] if position + 1 < len(heads) else len(lines)
        inside = [i for i in outside if start <= i < end]
        first = next(i for i in inside if lines[i].startswith("**Asked:**"))
        last = next(i for i in inside if i >= first and lines[i].startswith("**Provenance:**"))
        kept += lines[start:first]
        kept += [
            f"**Asked:** {NOT_YET_ASKED}",
            f"**Option selected (verbatim):** {NOT_YET_RULED}",
            f"{NOTES_LABEL} {NOT_YET_RULED}",
            f"**Provenance:** {NOT_YET_ASKED}",
        ]
        kept += lines[last + 1 : end]
    return with_status("\n".join(kept), "NOT PERFORMED")


def _unruled(block: dict) -> bool:
    return (
        block["asked"] == NOT_YET_ASKED
        and block["selection"] == NOT_YET_RULED
        and block["notes"] == NOT_YET_RULED
        and block["fence"] is None
        and block["provenance"] == NOT_YET_ASKED
    )


def record_answer(
    text: str, block: str, asked_on: str, *, label: str | None = None, typed: str | None = None
) -> str:
    """The record text with one unruled block answered and the status line re-derived.

    This is the one renderer of an answered block, so that the record is written by code and
    not by hand. It is pure: it reads no file and writes none, and it decides nothing. The
    caller passes what the question dialog returned: `label`, one of the labels that block
    offers, without quotes, or `typed`, the text typed under Other, unchanged. Exactly one is
    given. `block` is a block id and `asked_on` is `YYYY-MM-DD`.

    Raises `ValueError`, and returns nothing, when the answer cannot be stored: neither or both
    of `label` and `typed`; a label that the named block does not offer; a malformed date;
    typed text holding a CR byte; a block that is absent or already holds anything; or a result
    that does not parse back to exactly this answer with every other block unchanged and no
    problem.

    Limits (D50-10), stated as they hold. CR40-14 (40-REVIEW.md:504): no ask order is enforced.
    A group can be answered before D2, and GM while D2 is typed or unasked; the record carries
    dates only. Under a typed D2 with GM unasked, `derived_status` reads PARTLY PERFORMED.
    CR40-17 (40-REVIEW.md:557): an empty typed answer counts as asked, and a whitespace-only one
    is stored the same way; neither approves anything. CR40-18 (40-REVIEW.md:564): typed text
    holding a lone surrogate is returned here, and fails only when the record is encoded.
    """
    if (label is None) == (typed is None):
        raise ValueError("give exactly one of label and typed")
    if not _valid_date(asked_on):
        raise ValueError(f"{asked_on!r} is not a YYYY-MM-DD date")
    if typed is not None and "\r" in typed:
        raise ValueError("typed text holding a CR byte cannot be stored")
    _status, before = parse_checkpoint(text)
    target = [found for found in before if found["id"] == block]
    if len(target) != 1:
        raise ValueError(f"{len(target)} blocks are headed {block}, expected 1")
    if label is not None and label not in [option["label"] for option in target[0]["options"]]:
        raise ValueError(f"{label!r} is not offered by block {block}")
    if not _unruled(target[0]):
        raise ValueError(f"block {block} already holds an answer")
    selection = "Other" if label is None else f'"{label}"'
    note = "none" if typed is None else typed
    answered = rederived(with_answer(text, block, selection, note, asked_on))
    _status, after = parse_checkpoint(answered)
    expected = dict(
        target[0],
        asked=asked_on,
        selection=selection,
        notes="none" if typed is None else note_count(typed),
        fence=typed,
        provenance=PROVENANCE.format(date=asked_on),
    )
    wanted = [expected if found["id"] == block else found for found in before]
    if after != wanted:
        raise ValueError(f"the answer rendered for {block} does not parse back unchanged")
    problems = checkpoint_problems(answered)
    if problems:
        raise ValueError(f"the answered record has problems: {problems}")
    return answered


# ---------------------------------------------------------------------------------------------
# Routing: what an answer rules (pure)
# ---------------------------------------------------------------------------------------------


def _find(text: str, block: str) -> dict:
    found = [b for b in parse_checkpoint(text)[1] if b["id"] == block]
    if len(found) != 1:
        raise ValueError(f"{len(found)} blocks are headed {block}")
    return found[0]


def decision(text: str, block: str) -> str | None:
    """The selected label of a block, or `None` when it is unruled or answered `Other`.

    An unsound record raises."""
    _sound(text)
    selection = _find(text, block)["selection"]
    if len(selection) >= 2 and selection.startswith('"') and selection.endswith('"'):
        return selection[1:-1]
    return None


def asked(text: str, block: str) -> bool:
    """True when the block holds an answer, a label or typed text; False when NOT YET ASKED.

    An unsound record raises."""
    _sound(text)
    return _find(text, block)["asked"] != NOT_YET_ASKED


def _sound(text: str) -> None:
    problems = checkpoint_problems(text)
    if problems:
        raise ValueError(f"the record is not sound, so nothing is read from it: {problems}")


def approved_blocks(text: str) -> set[str]:
    """The blocks answered exactly `"Approve"`. An unsound record raises."""
    _sound(text)
    return {
        block["id"]
        for block in parse_checkpoint(text)[1]
        if block["id"].startswith("G") and decision(text, block["id"]) == "Approve"
    }


def approved_items(text: str) -> set[str]:
    """The item ids ruled: a G item when its block is approved; M1 to M4 by the D2 route; E10
    when D3 is `"Edit it"`. No item is approved without an answer, and an `Other` approves
    nothing. On the unruled record this is the empty set; an unsound record raises."""
    approved = approved_blocks(text)
    items: set[str] = set()
    for item in ITEMS:
        if item["block"] in approved:
            items.add(item["id"])
    route = D2_ROUTE.get(decision(text, "D2") or "")
    if route is not None and route in approved:
        items.update(M_IDS)
    if decision(text, "D3") == "Edit it":
        items.add("E10")
    return items


# ---------------------------------------------------------------------------------------------
# The gate plan
# ---------------------------------------------------------------------------------------------


def gate_plan_problems(plan_text: str) -> list[str]:
    """Defects in the gate plan: not `autonomous: false`, or not exactly one blocking checkpoint.

    Limit (CR40-04, 40-REVIEW.md:241): the frontmatter check looks for one line equal to
    `autonomous: false`, and the task check counts tags. So a second `autonomous: true` key, a
    human task inside an HTML comment or a code fence, or a human task whose body is emptied or
    replaced still gives `[]`. The check is single-use, for the Phase 40 gate plan (D50-10).
    """
    problems: list[str] = []
    lines = plan_text.split("\n")
    front: list[str] = []
    if lines and lines[0] == "---" and "---" in lines[1:]:
        front = lines[1 : lines.index("---", 1)]
    if "autonomous: false" not in front:
        problems.append("the plan frontmatter does not say autonomous: false")
    blocking = 0
    for attrs in _TASK_TAG.findall(plan_text):
        found = dict(_ATTRIBUTE.findall(attrs))
        if found.get("type") == "checkpoint:human-verify":
            if found.get("gate") == "blocking":
                blocking += 1
            else:
                problems.append("a human-verify checkpoint task lacks the blocking gate")
    if blocking != 1:
        problems.append(f"{blocking} blocking human-verify tasks, expected exactly 1")
    return problems


# ---------------------------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------------------------

ASKED_ON: Final[str] = "2026-10-13"


def record_text() -> str:
    """The on-disk record as UTF-8 text; the bytes are not altered."""
    return RECORD_PATH.read_bytes().decode("utf-8")


def gate_plan_text() -> str:
    return GATE_PLAN_PATH.read_bytes().decode("utf-8").replace("\r\n", "\n")


def question_item_ids(question: str) -> list[str]:
    """The item ids a question states: those followed by a space and an opening bracket."""
    seen: dict[str, None] = {}
    for found in _ITEM_ID.findall(question):
        seen.setdefault(found)
    return list(seen)


def covers_ids(covers: str) -> list[str]:
    seen: dict[str, None] = {}
    for found in _COVER_ID.findall(covers):
        seen.setdefault(found)
    return list(seen)


def parse_item_table(text: str) -> list[dict]:
    """The rows of the record's item table, as mappings from the five column names."""
    rows = []
    for line in _preamble_lines(text):
        if not line.startswith("| E") and not line.startswith("| M") and not line.startswith("| S"):
            continue
        cells = line[2:-2].split(" | ")
        assert len(cells) == 5, line
        rows.append(dict(zip(("Id", "File", "Node", "Change", "Ruled by"), cells, strict=True)))
    return rows


def _replace_in_block(text: str, block: str, old: str, new: str) -> str:
    lines = text.split("\n")
    start, end = _block_span(lines, block)
    for index in range(start, end):
        if old in lines[index]:
            lines[index] = lines[index].replace(old, new, 1)
            return "\n".join(lines)
    raise AssertionError(f"{old!r} not found in {block}")


def _answered(choices: dict) -> str:
    """The unruled record with each listed block answered; a tuple is a typed answer."""
    text = render_record()
    for block in BLOCK_IDS:
        if block not in choices:
            continue
        value = choices[block]
        if isinstance(value, tuple):
            text = record_answer(text, block, ASKED_ON, typed=value[1])
        else:
            text = record_answer(text, block, ASKED_ON, label=value)
    return text


def _first_label(block: str) -> str:
    return next(entry for entry in BLOCKS if entry["id"] == block)["options"][0][0]


ALL_IDS: Final[set[str]] = {item["id"] for item in ITEMS}


def test_the_record_on_disk_is_sound_and_states_its_status() -> None:
    raw = RECORD_PATH.read_bytes()
    assert raw.count(b"\r") == 0
    text = raw.decode("utf-8")
    assert checkpoint_problems(text) == []
    status, blocks = parse_checkpoint(text)
    assert status in STATUSES
    assert status == derived_status(blocks)
    assert [block["id"] for block in blocks] == list(BLOCK_IDS)
    assert len(blocks) == 11
    for block in blocks:
        assert block_problems(block) == [], block["id"]
        assert 2 <= len(block["options"]) <= 4, block["id"]


def test_the_unruled_form_of_the_record_is_the_rendered_skeleton() -> None:
    text = record_text()
    assert unruled_form(text) == render_record()
    skeleton = render_record()
    assert hashlib.sha256(skeleton.encode("utf-8")).hexdigest() == SKELETON_SHA256
    assert "\r" not in skeleton
    assert not skeleton.endswith("\n\n")
    # After any answer the unruled form is still the skeleton.
    typed = _answered({"D1": ("typed", "one\ntwo"), "G2": "Not ruling now", "GM": "Approve"})
    assert typed != skeleton
    assert unruled_form(typed) == skeleton
    everything = _answered(
        {
            "D1": _first_label("D1"),
            "D2": "With G1",
            "D3": "Edit it",
            "G1": "Approve",
            "G4": ("typed", "## G1 -- x\n" + FENCE),
        }
    )
    assert unruled_form(everything) == skeleton


def test_the_questions_are_pinned_and_askable() -> None:
    text = record_text()
    _status, blocks = parse_checkpoint(text)
    assert questions_digest(blocks) == QUESTIONS_DIGEST
    assert questions_digest(BLOCKS) == QUESTIONS_DIGEST
    flat = [name for call in ASK_CALLS for name in call]
    assert sorted(flat) == sorted(BLOCK_IDS) and len(flat) == len(set(flat)) == 11
    assert [len(call) for call in ASK_CALLS] == [4, 4, 3]
    assert ASK_CALLS[0] == ("D1", "D2", "D3", "D4")
    for block in BLOCKS:
        name = block["id"]
        assert len(block["header"]) <= 12, name
        assert 2 <= len(block["options"]) <= 4, name
        assert "\n" not in block["question"] and len(block["question"]) <= 2650, name
        for label, description in block["options"]:
            assert 0 < len(label) <= 30, (name, label)
            assert "\n" not in description and 0 < len(description) <= 160, (name, label)
        words_of = [block["header"], block["question"]]
        for pair in block["options"]:
            words_of += list(pair)
        for found in words_of:
            for word in STEERING_WORDS:
                assert word not in found.lower(), (name, word)
    assert "(Recommended)" not in text
    assert preamble_digest(text) == PREAMBLE_DIGEST
    assert [block["id"] for block in BLOCKS] == list(BLOCK_IDS)


def test_every_listed_item_is_named_by_the_question_that_rules_it() -> None:
    text = record_text()
    _status, blocks = parse_checkpoint(text)
    by_id = {block["id"]: block for block in blocks}
    assert len(ITEMS) == 16 and len(_BY_ID) == 16
    for item in ITEMS:
        assert set(item) == {"id", "file", "kind", "nodes", "change", "block"}
        assert item["kind"] in {"named", "added", "whole-file", "manifest", "new-file"}
        assert bool(item["nodes"]) == (item["kind"] in {"named", "added"}), item["id"]
    for name in ("D1", "D2", "D4", "D5"):
        assert by_id[name]["covers"] == "no item", name
        assert question_item_ids(by_id[name]["question"]) == [], name
    for name in ("G4", "G5", "GM", "D3"):
        ids = question_item_ids(by_id[name]["question"])
        assert ids == _own_ids(name) == covers_ids(by_id[name]["covers"]), name
    for name in ("G1", "G2", "G3"):
        question = by_id[name]["question"]
        before, marker, after = question.partition(MARKER)
        assert marker == MARKER, name
        assert question_item_ids(before) == _own_ids(name), name
        assert question_item_ids(after) == list(M_IDS), name
        covers = by_id[name]["covers"]
        assert covers_ids(covers) == _own_ids(name) + list(M_IDS), name
        assert covers.endswith(f"only if D2 is answered With {name}"), name
        assert f"`With {name}`" in after, name
    # Every Change cell occurs word for word in every question whose answer can rule it.
    for item in ITEMS:
        askers = [item["block"]]
        if item["block"] == "D2 route":
            askers = ["GM", "G1", "G2", "G3"]
        for name in askers:
            assert item_statement(item) in by_id[name]["question"], (item["id"], name)
    for name in ("GM", "G1", "G2", "G3"):
        assert M4_SENTENCE in by_id[name]["question"], name
    assert M4_DISCLOSURE in "\n".join(_preamble_lines(text))
    rows = parse_item_table(text)
    assert [row["Id"] for row in rows] == [item["id"] for item in ITEMS]
    assert set(rows[0]) == {"Id", "File", "Node", "Change", "Ruled by"}
    for row, item in zip(rows, ITEMS, strict=True):
        assert row["Node"] == node_cell(item), item["id"]
        assert row["File"] == item["file"] and row["Change"] == item["change"], item["id"]
        assert row["Ruled by"] == item["block"], item["id"]
    assert {row["Id"] for row in rows} == ALL_IDS


TYPED_FORMS: Final[tuple[str, ...]] = (
    "one line of typed text",
    "line one\nline two\nline three",
    "````",
    "before\n````\nafter",
    "## D1 -- x\n**Status:** PERFORMED",
    "",
    "  indented, with a | pipe and `ticks`  ",
)


def test_every_answer_form_is_buildable_and_parses_back() -> None:
    base = render_record()
    for block in BLOCKS:
        name = block["id"]
        for label, _description in block["options"]:
            out = record_answer(base, name, ASKED_ON, label=label)
            assert checkpoint_problems(out) == [], (name, label)
            parsed = _find(out, name)
            assert (parsed["selection"], parsed["notes"], parsed["fence"]) == (
                f'"{label}"',
                "none",
                None,
            )
            assert decision(out, name) == label and asked(out, name)
            assert [b["id"] for b in parse_checkpoint(out)[1]] == list(BLOCK_IDS)
        for typed in TYPED_FORMS:
            out = record_answer(base, name, ASKED_ON, typed=typed)
            assert checkpoint_problems(out) == [], (name, typed)
            parsed = _find(out, name)
            assert parsed["selection"] == "Other" and parsed["fence"] == typed
            assert parsed["notes"] == note_count(typed)
            assert decision(out, name) is None and asked(out, name)
            later = next(b for b in BLOCK_IDS if b != name)
            both = record_answer(out, later, ASKED_ON, label=_first_label(later))
            assert _find(both, name)["fence"] == typed and checkpoint_problems(both) == []
    refusals = [
        {"block": "D1", "label": "Approve"},
        {"block": "G1", "label": "B1 pinned closing commit"},
        {"block": "G1", "label": "Other"},
        {"block": "G1", "label": "Approve", "typed": "both"},
        {"block": "G1"},
        {"block": "G1", "typed": "carriage\rreturn"},
        {"block": "G6", "label": "Approve"},
        {"block": "G1", "label": "Approve", "date": "2026-02-30"},
        {"block": "G1", "label": "Approve", "date": "12 Oct 2026"},
        {"block": "G1", "label": "Approve", "date": "2026-1-1"},
    ]
    for case in refusals:
        arguments = dict(case)
        block = arguments.pop("block")
        date = arguments.pop("date", ASKED_ON)
        try:
            record_answer(base, block, date, **arguments)
        except ValueError:
            continue
        raise AssertionError(f"a refused form was stored: {case}")
    once = record_answer(base, "G1", ASKED_ON, label="Approve")
    try:
        record_answer(once, "G1", ASKED_ON, label="Not ruling now")
    except ValueError:
        pass
    else:
        raise AssertionError("a second answer to one block was stored")
    assert base == render_record()


def _rehearsals() -> dict[str, dict]:
    groups = {name: "Approve" for name in ("G1", "G2", "G3", "G4", "G5")}
    core = {"D1": _first_label("D1"), "D3": "Edit it", "D4": _first_label("D4")}
    core["D5"] = _first_label("D5")
    return {
        "approved_sixth_group": {**core, "D2": "Sixth group", **groups, "GM": "Approve"},
        "approved_with_g1": {**core, "D2": "With G1", **groups},
        "every_group_not_ruling_now": {
            **core,
            "D2": "Sixth group",
            "D3": "Leave unedited",
            **{name: "Not ruling now" for name in (*groups, "GM")},
        },
        "g2_typed": {**core, "D2": "With G1", **groups, "G2": ("typed", "typed text")},
        "only_call_one": {
            "D1": _first_label("D1"),
            "D2": "Sixth group",
            "D3": "Edit it",
            "D4": _first_label("D4"),
        },
        "sixth_group_without_gm": {**core, "D2": "Sixth group", **groups},
        "d4_typed": {**core, "D2": "With G2", **groups, "D4": ("typed", "typed d4")},
        "d2_typed": {**core, "D2": ("typed", "typed d2"), **groups, "GM": "Approve"},
    }


def test_rehearsed_answered_forms_stay_sound() -> None:
    skeleton = render_record()
    forms = _rehearsals()
    want: dict[str, tuple[str, set[str]]] = {
        "approved_sixth_group": ("PERFORMED", set(ALL_IDS)),
        "approved_with_g1": ("PERFORMED", set(ALL_IDS)),
        "every_group_not_ruling_now": ("PERFORMED", set()),
        "g2_typed": ("PERFORMED", ALL_IDS - {"E4", "E5", "E5a"}),
        "only_call_one": ("PARTLY PERFORMED", {"E10"}),
        "sixth_group_without_gm": ("PARTLY PERFORMED", ALL_IDS - set(M_IDS)),
        "d4_typed": ("PERFORMED", set(ALL_IDS)),
        "d2_typed": ("PERFORMED", ALL_IDS - set(M_IDS)),
    }
    assert set(want) == set(forms)
    for name, choices in forms.items():
        text = _answered(choices)
        assert checkpoint_problems(text) == [], name
        status, blocks = parse_checkpoint(text)
        assert status == derived_status(blocks) == want[name][0], name
        assert approved_items(text) == want[name][1], name
        assert unruled_form(text) == skeleton, name
        route = D2_ROUTE.get(decision(text, "D2") or "")
        if route is None or route not in approved_blocks(text):
            assert not set(M_IDS) & approved_items(text), name
    d4_typed = _answered(forms["d4_typed"])
    d4_unasked = _answered({k: v for k, v in forms["only_call_one"].items() if k != "D4"})
    assert decision(d4_typed, "D4") is None and asked(d4_typed, "D4")
    assert decision(d4_unasked, "D4") is None and not asked(d4_unasked, "D4")


def test_routing_approves_only_what_was_ruled() -> None:
    skeleton = render_record()
    assert approved_items(skeleton) == set() and approved_blocks(skeleton) == set()
    for name in BLOCK_IDS:
        assert not asked(skeleton, name) and decision(skeleton, name) is None
    groups = {name: "Approve" for name in ("G1", "G2", "G3", "G4", "G5")}
    sixth = _answered({"D2": "Sixth group", "GM": "Approve"})
    assert approved_items(sixth) == set(M_IDS)
    # GM never rules M1 to M4 under a With G<n> label, and G<n> never under Sixth group.
    assert approved_items(_answered({"D2": "With G1", "GM": "Approve"})) == set()
    assert approved_items(_answered({"D2": "Sixth group", "G1": "Approve"})) == {"E1", "E2", "E3"}
    with_g1 = _answered({"D2": "With G1", "G1": "Approve"})
    assert approved_items(with_g1) == {"E1", "E2", "E3", *M_IDS}
    assert approved_items(_answered({"D2": "With G2", "G1": "Approve"})) == {"E1", "E2", "E3"}
    assert approved_items(_answered({"D2": "With G1", "G1": "Not ruling now"})) == set()
    typed_route = {"D2": ("typed", "x"), **groups, "GM": "Approve"}
    assert not set(M_IDS) & approved_items(_answered(typed_route))
    assert not set(M_IDS) & approved_items(_answered({**groups, "GM": "Approve"}))
    # E10 only when D3 is exactly "Edit it".
    assert approved_items(_answered({"D3": "Edit it"})) == {"E10"}
    assert approved_items(_answered({"D3": "Leave unedited"})) == set()
    assert approved_items(_answered({"D3": ("typed", "Edit it")})) == set()
    assert approved_items(_answered({"D1": _first_label("D1")})) == set()
    # An Other answer approves and selects nothing; an approval rules exactly its items.
    other = _answered({"G1": ("typed", "Approve"), "G2": "Approve"})
    assert approved_items(other) == {"E4", "E5", "E5a"} and approved_blocks(other) == {"G2"}
    assert decision(other, "G1") is None and asked(other, "G1")
    assert approved_items(_answered({"G3": "Approve"})) == {"E6", "E7", "E7a"}
    assert approved_items(_answered({"G4": "Approve"})) == {"E9"}
    assert approved_items(_answered({"G5": "Approve"})) == {"S1"}
    assert asked(_answered({"D5": _first_label("D5")}), "D5")
    assert not asked(_answered({"D5": _first_label("D5")}), "D4")
    # A record that is not sound approves nothing: it raises.
    broken = with_status(sixth, "NOT PERFORMED")
    try:
        approved_items(broken)
    except ValueError:
        pass
    else:
        raise AssertionError("an unsound record was read")
    # `decision` and `asked` refuse an unsound record too, whatever the defect.
    reworded = _replace_in_block(skeleton, "D1", "requires every file", "requires each file")
    unasked, asked_line = f"**Asked:** {NOT_YET_ASKED}", f"**Asked:** {ASKED_ON}"
    half = _replace_in_block(skeleton, "D1", unasked, asked_line)
    for unsound in (broken, reworded, half, _drop_block(skeleton, "D5")):
        assert checkpoint_problems(unsound), "the plant is sound"
        for read in (decision, asked):
            try:
                read(unsound, "D1")
            except ValueError:
                continue
            raise AssertionError(f"{read.__name__} read an unsound record")


def _drop_block(text: str, block: str) -> str:
    lines = text.split("\n")
    start, end = _block_span(lines, block)
    return "\n".join(lines[:start] + lines[end:])


def _planted() -> list[tuple[str, str, str]]:
    base = render_record()
    status_line = f"{STATUS_LABEL} NOT PERFORMED\n"
    assert base.count(status_line) == 1
    first_option = f"1. `{BLOCKS[0]['options'][0][0]}` :: {BLOCKS[0]['options'][0][1]}"
    return [
        (
            "half_filled_block",
            _replace_in_block(base, "D1", f"**Asked:** {NOT_YET_ASKED}", f"**Asked:** {ASKED_ON}"),
            "half-filled",
        ),
        (
            "question_reworded",
            _replace_in_block(base, "D1", "requires every file", "requires each file"),
            "differ from the pinned digest",
        ),
        (
            "option_label_changed",
            _replace_in_block(base, "D1", "2. `B2 HEAD-relative` ::", "2. `B2 HEAD relative` ::"),
            "differ from the pinned digest",
        ),
        (
            "option_description_changed",
            _replace_in_block(base, "D1", "each time the test runs, against", "once, against"),
            "differ from the pinned digest",
        ),
        (
            "option_marked_recommended",
            _replace_in_block(base, "D1", first_option, first_option + " (Recommended)"),
            "marks an option as recommended",
        ),
        ("status_differs", with_status(base, "PERFORMED"), "differs from the derived"),
        ("block_deleted", _drop_block(base, "D5"), "once each, in order"),
        (
            "sentence_added_to_the_preamble",
            base.replace(status_line, status_line + "\nA sentence added above the blocks.\n", 1),
            "text before the first block differs",
        ),
    ]


def test_planted_record_defects_are_reported() -> None:
    base = render_record()
    assert checkpoint_problems(base) == []
    for name, planted, expected in _planted():
        assert planted != base, name
        problems = checkpoint_problems(planted)
        assert any(expected in problem for problem in problems), (name, problems)


def test_the_gate_plan_is_not_autonomous_and_blocks_on_a_human() -> None:
    real = gate_plan_text()
    assert gate_plan_problems(real) == []
    autonomous = real.replace("autonomous: false", "autonomous: true", 1)
    assert autonomous != real
    assert gate_plan_problems(autonomous), "autonomous: true was not reported"
    lines = real.split("\n")
    typed = [i for i, l in enumerate(lines) if l.startswith("<task") and "checkpoint:" in l]
    assert len(typed) == 1
    auto = list(lines)
    auto[typed[0]] = auto[typed[0]].replace("checkpoint:human-verify", "auto")
    assert gate_plan_problems("\n".join(auto)), "an auto-typed checkpoint was not reported"
    ungated = list(lines)
    ungated[typed[0]] = ungated[typed[0]].replace(' gate="blocking"', "")
    assert ungated[typed[0]] != lines[typed[0]]
    assert gate_plan_problems("\n".join(ungated)), "a missing blocking gate was not reported"
