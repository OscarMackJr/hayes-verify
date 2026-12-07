"""D5SEM-02: the semantics checkpoint questions, recorder and record rules, rehearsed in memory.

Q8 ruled "Blocking checkpoint in phase 75 (Recommended)". This module prepares what the
orchestrator needs to ask and record that checkpoint. It holds no ruling and writes no record:
every record built here is built in memory, from answered forms over fake commits, and the only
file `write_record` ever writes in a test is under `tmp_path`.

D75-10: one question per contested cluster C1-C9, one BULK question (the uncontested rows, as
drafted), one EXCL question (the excluded vocabularies), and a CONFIRM form for clusters redrafted
after an amendment request. No two clusters share a question.

D75-11: `asked_question(cluster, draft, draft_commit, texts)` computes each question from the
committed draft and the question constants at a cited commit (`questions_at`), so the
orchestrator prints it with `print_question` and asks it unchanged in its own AskUserQuestion.
The record carries each question, each option with its description, the selection, the notes and
the answer type verbatim, and states the relay path in its Source paragraph.

D75-12: `derive_status` gives "adopted" only for the adopt label with no notes. Any other offered
label but "Leave unruled", any typed answer and any notes give "amendment requested
(unconfirmed)", which counts only after the redrafted rows are shown back and confirmed.
`ruled_rows` counts a row (or an exclusion entry) as ruled only when an adopted section cited a
draft commit holding that exact row (or entry).

The option labels, the descriptions, the record layout, the rule codes, the record file name and
the fail-closed reading of alternatives, typed answers and notes are agent choices made for the
checkpoint, not rulings. The checkpoint is blocking and is never approved automatically, whatever
U1 or workflow.auto_advance says; CLAUDE.md section Human checkpoints governs it.

Reproduce with:
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo5_semantics_checkpoint.py
"""

from __future__ import annotations

import ast
import datetime
import functools
import hashlib
import json
import re
import subprocess
import unicodedata
from collections.abc import Callable
from pathlib import Path
from typing import Any, Final, NamedTuple

import pytest
import test_demo5_semantics_draft as draft_mod
import v6_closing_packet as packet46

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
MODULE_REL: Final[str] = "tests/test_demo5_semantics_checkpoint.py"
PHASE_REL: Final[str] = ".planning/phases/75-disclosure-semantics-gate"
DRAFT_JSON_REL: Final[str] = PHASE_REL + "/75-DRAFT-semantics-table.json"
DRAFT_MD_REL: Final[str] = PHASE_REL + "/75-DRAFT-semantics-table.md"

# ---------------------------------------------------------------------------------------------
# Question constants. Pure literals, so that questions_at(commit) reads them with ast.
# ---------------------------------------------------------------------------------------------

CLUSTER_QUESTION_LEADS: Final[dict[str, str]] = {
    "C1": (
        "Cluster C1: is HUMAN_REVIEW_REQUIRED reported as unresolved? This narrows D21-04, "
        "whose unresolved set holds UNSUPPORTED, HUMAN_REVIEW_REQUIRED and AUTHORITY_GAP, to "
        "HUMAN_REVIEW_REQUIRED alone."
    ),
    "C2": (
        "Cluster C2: where do the six Gate-2 evidence stops go? Each row shows the category "
        "the draft proposes for it."
    ),
    "C3": (
        "Cluster C3: which category do AUTHORITY_GAP and its three reasons take? The value is "
        "schema-legal, but the code never emits it."
    ),
    "C4": (
        "Cluster C4: which category does NOT_APPLICABLE take? The value is schema-legal, but "
        "the code never emits it."
    ),
    "C5": (
        "Cluster C5: which categories do COMPARISON_NOT_COMPARABLE and "
        "EVALUATOR_BINDING_ABSENT take?"
    ),
    "C6": (
        "Cluster C6: the run state stands as a separate run-level axis, with display texts for "
        "a FAILED run and a BLOCKED run (P2). Two consequences follow: under the separate run "
        'axis the roadmap category "blocked" has no member in the draft, and NOT_EVALUATED '
        'under a BLOCKED run is offered as "blocked" in an alternative option.'
    ),
    "C7": (
        "Cluster C7: evidence origin stands as a separate axis, with four labels and their "
        "display texts (Q7)."
    ),
    "C8": (
        "Cluster C8: cause_code and the trailing applicability-record code are open patterns, "
        "printed verbatim with no category."
    ),
    "C9": (
        "Cluster C9: UNSUPPORTED is split by gate, into unassessed for the Gate-1 codes and "
        "unsupported for the Gate-3 codes."
    ),
    "BULK": "Uncontested rows: are they adopted as drafted?",
    "EXCL": (
        "Excluded vocabularies: the draft leaves these vocabularies out of the table because a "
        "run-service package does not carry them. Each is listed with its reason. Each is a "
        "drafting choice and is not ruled until you rule it (D75-09)."
    ),
}

COMMON_TAIL: Final[str] = (
    "You have the full rendering of the draft at commit <draft commit>. Your answer rules only "
    "the rows listed in this question. Any answer other than the adopt option, including a "
    "typed answer or added notes, is redrafted and shown back to you for confirmation before "
    "it counts (D75-12). The options are agent-prepared."
)

CLUSTER_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "C1": ("Adopt as drafted", "Keep D21-04 unresolved", "Leave unruled"),
    "C2": ("Adopt as drafted", "All six as blocked", "All six as unresolved", "Leave unruled"),
    "C3": ("Adopt as drafted", "AUTHORITY_GAP as unsupported", "Leave unruled"),
    "C4": ("Adopt as drafted", "NOT_APPLICABLE as unassessed", "Leave unruled"),
    "C5": ("Adopt as drafted", "Both as unsupported", "Both as unassessed", "Leave unruled"),
    "C6": (
        "Adopt as drafted",
        "NOT_EVALUATED under BLOCKED as blocked",
        "Fold run states into categories",
        "Leave unruled",
    ),
    "C7": ("Adopt as drafted", "Leave unruled"),
    "C8": ("Adopt as drafted", "Leave unruled"),
    "C9": ("Adopt as drafted", "No split: all as unsupported", "Leave unruled"),
    "BULK": ("Adopt the uncontested rows as drafted", "Leave unruled"),
    "EXCL": ("Adopt the exclusions as drafted", "Leave unruled"),
}

CLUSTER_OPTION_DESCRIPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "C1": (
        (
            "HUMAN_REVIEW_REQUIRED is reported as unresolved, and UNSUPPORTED and AUTHORITY_GAP "
            "keep the categories drafted for them elsewhere."
        ),
        (
            "Unresolved keeps D21-04's wider set, so UNSUPPORTED, HUMAN_REVIEW_REQUIRED and "
            "AUTHORITY_GAP are all reported as unresolved."
        ),
        "This cluster stays unruled and is asked again at a later sitting.",
    ),
    "C2": (
        "The six Gate-2 evidence stops take the categories the draft proposes for them.",
        "All six Gate-2 evidence stops are reported as blocked.",
        "All six Gate-2 evidence stops are reported as unresolved.",
        "This cluster stays unruled and is asked again at a later sitting.",
    ),
    "C3": (
        (
            "AUTHORITY_GAP and its three reasons take the category the draft proposes, as "
            "schema-legal values the code never emits."
        ),
        "AUTHORITY_GAP is reported as unsupported, whatever its reason.",
        "This cluster stays unruled and is asked again at a later sitting.",
    ),
    "C4": (
        (
            "NOT_APPLICABLE takes the category the draft proposes, as a schema-legal value the "
            "code never emits."
        ),
        "NOT_APPLICABLE is reported as unassessed.",
        "This cluster stays unruled and is asked again at a later sitting.",
    ),
    "C5": (
        (
            "COMPARISON_NOT_COMPARABLE and EVALUATOR_BINDING_ABSENT take the categories the draft "
            "proposes for them."
        ),
        "Both are reported as unsupported.",
        "Both are reported as unassessed.",
        "This cluster stays unruled and is asked again at a later sitting.",
    ),
    "C6": (
        (
            "The run state stays a separate axis with the drafted display texts, so no row carries "
            'the category "blocked".'
        ),
        (
            'Controls left NOT_EVALUATED by a BLOCKED run are reported as "blocked", and the rest '
            "of the run axis stays as drafted."
        ),
        (
            "The run states are folded into the control categories instead of standing as a "
            "separate axis, and the rows are redrafted to show how."
        ),
        "This cluster stays unruled and is asked again at a later sitting.",
    ),
    "C7": (
        "Evidence origin stays a separate axis with the four drafted labels and display texts.",
        "This cluster stays unruled and is asked again at a later sitting.",
    ),
    "C8": (
        (
            "cause_code and the trailing applicability-record code are printed verbatim with no "
            "category."
        ),
        "This cluster stays unruled and is asked again at a later sitting.",
    ),
    "C9": (
        (
            "UNSUPPORTED is split by gate: the Gate-1 rows as unassessed and the Gate-3 rows as "
            "unsupported, as drafted."
        ),
        "Every UNSUPPORTED row is reported as unsupported, whatever the gate.",
        "This cluster stays unruled and is asked again at a later sitting.",
    ),
    "BULK": (
        "The listed uncontested rows are adopted with their drafted categories.",
        "The uncontested rows stay unruled and are asked again at a later sitting.",
    ),
    "EXCL": (
        "The listed vocabularies stay out of the table, for the reasons given.",
        "The exclusions stay unruled and are asked again at a later sitting.",
    ),
}

CONFIRM_FORM: Final[dict[str, Any]] = {
    "lead": (
        "Confirmation of cluster <cluster>: it was redrafted after your amendment request and "
        "is shown again. Its current rows are listed."
    ),
    "lead_excl": (
        "Confirmation of the excluded vocabularies: they were redrafted after your amendment "
        "request and are shown again. Every current entry is listed, the changed ones included."
    ),
    "options": ("Adopt the redrafted rows as shown", "Leave unruled"),
    "descriptions": (
        "The rows as redrafted and listed here are adopted.",
        "The redrafted rows stay unruled and are asked again at a later sitting.",
    ),
}

TEXT_CONSTANT_NAMES: Final[tuple[str, ...]] = (
    "CLUSTER_QUESTION_LEADS",
    "COMMON_TAIL",
    "CLUSTER_OPTIONS",
    "CLUSTER_OPTION_DESCRIPTIONS",
    "CONFIRM_FORM",
)

CLUSTER_HEADERS: Final[dict[str, str]] = {
    **{f"C{index}": f"Sem C{index}" for index in range(1, 10)},
    "BULK": "Sem bulk",
    "EXCL": "Sem excl",
}
CONFIRM_PREFIX: Final[str] = "CONFIRM-"
QUESTION_IDS: Final[tuple[str, ...]] = (*draft_mod.CONTESTED_CLUSTER_IDS, "BULK", "EXCL")
ADOPT_LABELS: Final[dict[str, str]] = {key: labels[0] for key, labels in CLUSTER_OPTIONS.items()}
UNRULED_LABEL: Final[str] = "Leave unruled"
STATUS_ADOPTED: Final[str] = "adopted"
STATUS_UNRULED: Final[str] = "unruled"
STATUS_AMENDMENT: Final[str] = "amendment requested (unconfirmed)"
STATUSES: Final[tuple[str, ...]] = (STATUS_ADOPTED, STATUS_UNRULED, STATUS_AMENDMENT)
ANSWER_TYPES: Final[tuple[str, ...]] = ("option", "typed")
RECORD_NAME_PATTERN: Final[str] = "75-CHECKPOINT-SEMANTICS-S{k}.md"

# Built from fragments, so this module's own text never trips the sweeps or rule M1.
MARKERS: Final[tuple[str, ...]] = ("agent " + "pick", "auto-" + "approv", draft_mod.BANNED_WORD)
VISIBLE_LF: Final[str] = "\\" + "n"
FENCE: Final[str] = "`" * 3

HEX40: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")
TITLE_RE: Final[re.Pattern[str]] = re.compile(
    r"# Phase 75 -- semantics ruling, sitting ([1-9][0-9]*) \(D5SEM-02\)"
)
DATE_RE: Final[re.Pattern[str]] = re.compile(r"answered on (\d{4}-\d{2}-\d{2})\.")
RELAY_PHRASE: Final[str] = (
    "asked by the orchestrator's own AskUserQuestion in the main session; no subagent sat "
    "between any question and its answer"
)
UNMARKED_PHRASE: Final[str] = "none was marked Recommended"
DRAFT_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"\*\*Draft:\*\* `" + re.escape(DRAFT_JSON_REL) + r"` at commit (\S+), sha256 (\S+), "
    r"draft_version (\S+)\."
)
RENDER_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"\*\*Rendering shown:\*\* `" + re.escape(DRAFT_MD_REL) + r"` at commit (\S+), sha256 (\S+)\."
)
QUESTIONS_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"\*\*Questions printed from:\*\* `" + re.escape(MODULE_REL) + r"` at commit (\S+)\."
)
SECTION_RE: Final[re.Pattern[str]] = re.compile(r"## (\S+) -- (.*)")
NOT_ASKED_HEADING: Final[str] = "## Clusters not asked in this sitting"
NOT_ASKED_RE: Final[re.Pattern[str]] = re.compile(r"- (\S+) -- unruled \(not asked\)")
UNRULED_PREFIX: Final[str] = "**Unruled after this sitting:** "
AMENDED_PREFIX: Final[str] = "**Amendment requested:** "

Q_PREFIX: Final[str] = "**Question (verbatim):** "
O_PREFIX: Final[str] = "**Options offered, in order:** "
SEL_PREFIX: Final[str] = "**Selected (verbatim):** "
NOTES_PREFIX: Final[str] = "**Free-text notes (verbatim):** "
TYPE_PREFIX: Final[str] = "**Answer type:** "
STATUS_PREFIX: Final[str] = "**Status:** "
ROWS_PREFIX: Final[str] = "**Rows covered:** "
SECTION_PREFIXES: Final[tuple[str, ...]] = (
    Q_PREFIX,
    O_PREFIX,
    SEL_PREFIX,
    NOTES_PREFIX,
    TYPE_PREFIX,
    STATUS_PREFIX,
    ROWS_PREFIX,
)
ANSWER_KEYS: Final[frozenset[str]] = frozenset(
    {"sitting", "answer_date", "draft_commit", "questions_commit", "asked", "not_asked"}
)
ENTRY_KEYS: Final[frozenset[str]] = frozenset({"cluster", "selected", "notes", "answer_type"})


class QuestionTexts(NamedTuple):
    leads: dict[str, str]
    common_tail: str
    options: dict[str, tuple[str, ...]]
    descriptions: dict[str, tuple[str, ...]]
    confirm: dict[str, Any]


CURRENT_TEXTS: Final[QuestionTexts] = QuestionTexts(
    CLUSTER_QUESTION_LEADS,
    COMMON_TAIL,
    CLUSTER_OPTIONS,
    CLUSTER_OPTION_DESCRIPTIONS,
    CONFIRM_FORM,
)

DraftAt = Callable[[str], tuple[str, str]]
TextsAt = Callable[[str], QuestionTexts]


class RecordRefused(ValueError):
    """An answer the record grammar cannot carry, or a malformed answers file."""


# ---------------------------------------------------------------------------------------------
# Reading at a commit
# ---------------------------------------------------------------------------------------------


def texts_from_source(source: str) -> QuestionTexts:
    """The question constants of a module source, by ast and literal_eval only."""
    found: dict[str, Any] = {}
    for node in ast.parse(source).body:
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            name, value = node.target.id, node.value
        elif (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
        ):
            name, value = node.targets[0].id, node.value
        else:
            continue
        if name in TEXT_CONSTANT_NAMES and value is not None:
            found[name] = ast.literal_eval(value)
    missing = [name for name in TEXT_CONSTANT_NAMES if name not in found]
    if missing:
        raise ValueError(f"question constants missing: {missing}")
    return QuestionTexts(*(found[name] for name in TEXT_CONSTANT_NAMES))


@functools.cache
def questions_at(commit: str) -> QuestionTexts:
    """The question constants of this module as committed at `commit`."""
    if not HEX40.fullmatch(commit):
        raise ValueError(f"questions commit is not 40-hex: {commit!r}")
    blob = packet46.blob_at(REPO_ROOT, commit, MODULE_REL)
    return texts_from_source(blob.decode("utf-8"))


def git_draft_at(commit: str) -> tuple[str, str]:
    """The draft JSON text and its Markdown text as committed at `commit`."""
    if not HEX40.fullmatch(commit):
        raise ValueError(f"draft commit is not 40-hex: {commit!r}")
    json_text = packet46.blob_at(REPO_ROOT, commit, DRAFT_JSON_REL).decode("utf-8")
    md_text = packet46.blob_at(REPO_ROOT, commit, DRAFT_MD_REL).decode("utf-8")
    return json_text, md_text


# ---------------------------------------------------------------------------------------------
# Questions
# ---------------------------------------------------------------------------------------------


def base_cluster(cluster: str) -> str:
    return cluster.removeprefix(CONFIRM_PREFIX)


def is_known_cluster(cluster: str) -> bool:
    return base_cluster(cluster) in QUESTION_IDS


def header_for(cluster: str) -> str:
    if cluster.startswith(CONFIRM_PREFIX):
        return "Confirm " + base_cluster(cluster)
    return CLUSTER_HEADERS[cluster]


def cluster_items(cluster: str, draft: dict) -> list[dict]:
    """The rows (or, for EXCL, the exclusion entries) a question over `cluster` covers."""
    base = base_cluster(cluster)
    if base == "EXCL":
        return list(draft["excluded_vocabularies"])
    row_cluster = draft_mod.UNCONTESTED if base == "BULK" else base
    return [row for row in draft["rows"] if row["cluster"] == row_cluster]


def item_ids(cluster: str, draft: dict) -> list[str]:
    key = "excl_id" if base_cluster(cluster) == "EXCL" else "row_id"
    return [item[key] for item in cluster_items(cluster, draft)]


def _row_text(row: dict) -> str:
    value = "null" if row["value"] is None else row["value"]
    qualifier = "" if row["qualifier"] is None else f"/{row['qualifier']}"
    return f"{row['row_id']} {row['field']}={value}{qualifier} -> {row['proposed_category']}"


def _excl_text(entry: dict) -> str:
    return f"{entry['excl_id']} {entry['name']} -- {entry['reason']}"


def asked_question(cluster: str, draft: dict, draft_commit: str, texts: QuestionTexts) -> str:
    """The question text, computed from the draft and the question constants (D75-11)."""
    base = base_cluster(cluster)
    if cluster.startswith(CONFIRM_PREFIX):
        if base == "EXCL":
            lead = texts.confirm["lead_excl"]
        else:
            lead = texts.confirm["lead"].replace("<cluster>", base)
    else:
        lead = texts.leads[cluster]
    render = _excl_text if base == "EXCL" else _row_text
    items = "; ".join(render(item) for item in cluster_items(cluster, draft))
    tail = texts.common_tail.replace("<draft commit>", draft_commit)
    return f"{lead} Rows: [{items}]. {tail}"


def options_for(cluster: str, texts: QuestionTexts) -> tuple[tuple[str, ...], tuple[str, ...]]:
    if cluster.startswith(CONFIRM_PREFIX):
        return tuple(texts.confirm["options"]), tuple(texts.confirm["descriptions"])
    return tuple(texts.options[cluster]), tuple(texts.descriptions[cluster])


def section_title(cluster: str, draft: dict) -> str:
    base = base_cluster(cluster)
    if base == "EXCL":
        title = "Excluded vocabularies"
    else:
        row_cluster = draft_mod.UNCONTESTED if base == "BULK" else base
        titles = {entry["id"]: entry["title"] for entry in draft["clusters"]}
        title = titles[row_cluster]
    return f"confirmation of the redrafted {title}" if cluster != base else title


def print_question(cluster: str, draft_commit: str, questions_commit: str, out_path: Any) -> None:
    """Write the question, its labels and their descriptions for the orchestrator, UTF-8, LF."""
    json_text, _md_text = git_draft_at(draft_commit)
    texts = questions_at(questions_commit)
    question = asked_question(cluster, json.loads(json_text), draft_commit, texts)
    labels, descriptions = options_for(cluster, texts)
    lines = [
        f"Header: {header_for(cluster)}",
        f"Question: {question}",
        "Labels: " + " | ".join(labels),
        *(f"- {label}: {text}" for label, text in zip(labels, descriptions, strict=True)),
    ]
    Path(out_path).write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


# ---------------------------------------------------------------------------------------------
# Status, escaping and the recorder
# ---------------------------------------------------------------------------------------------


def derive_status(
    cluster: str,
    selected: str,
    notes: str | None,
    texts: QuestionTexts = CURRENT_TEXTS,
    *,
    answer_type: str | None = None,
) -> str:
    """D75-12, fail closed: only a clean adopt is adopted; WR-07: any typed answer is an
    amendment, even one whose text equals an offered label."""
    labels, _descriptions = options_for(cluster, texts)
    if notes is not None or answer_type == "typed":
        return STATUS_AMENDMENT
    if selected == labels[0]:
        return STATUS_ADOPTED
    if selected == UNRULED_LABEL:
        return STATUS_UNRULED
    return STATUS_AMENDMENT


def uncarriable(text: str) -> list[str]:
    """Why the record grammar cannot carry `text` verbatim (an LF is escaped, not refused)."""
    reasons: list[str] = []
    if "\r" in text:
        reasons.append("a CR")
    if VISIBLE_LF in text:
        reasons.append("a literal backslash-n")
    if FENCE in text:
        reasons.append("a code fence")
    if any(ord(char) < 0x20 and char not in "\n\r" for char in text):
        reasons.append("a control character")
    if _separator_or_c1(text):
        reasons.append("a line separator or C1 control")
    return reasons


def _separator_or_c1(text: str) -> bool:
    """IN-03: a Cc, Zl or Zp character the two checks above do not already refuse."""
    return any(
        ord(char) >= 0x20 and unicodedata.category(char) in ("Cc", "Zl", "Zp") for char in text
    )


def escape(text: str) -> str:
    return text.replace("\n", VISIBLE_LF)


def unescape(text: str) -> str:
    return text.replace(VISIBLE_LF, "\n")


def _refuse_answers(answers: object) -> dict:
    """The answers, checked for shape and carriable text; RecordRefused otherwise."""
    if not isinstance(answers, dict) or set(answers) != ANSWER_KEYS:
        raise RecordRefused("answers keys")
    sitting = answers["sitting"]
    if not (isinstance(sitting, int) and not isinstance(sitting, bool) and sitting >= 1):
        raise RecordRefused("sitting is not an integer >= 1")
    date = answers["answer_date"]
    if not (isinstance(date, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", date)):
        raise RecordRefused("answer_date is not YYYY-MM-DD")
    for key in ("draft_commit", "questions_commit"):
        if not (isinstance(answers[key], str) and HEX40.fullmatch(answers[key])):
            raise RecordRefused(f"{key} is not 40-hex")
    if not isinstance(answers["asked"], list) or not isinstance(answers["not_asked"], list):
        raise RecordRefused("asked and not_asked must be lists")
    for entry in answers["asked"]:
        if not isinstance(entry, dict) or set(entry) != ENTRY_KEYS:
            raise RecordRefused("asked entry keys")
        if not (isinstance(entry["cluster"], str) and is_known_cluster(entry["cluster"])):
            raise RecordRefused(f"unknown cluster {entry['cluster']!r}")
        if not (isinstance(entry["selected"], str) and entry["selected"]):
            raise RecordRefused(f"{entry['cluster']}: empty or non-text selection")
        if entry["notes"] is not None and not (isinstance(entry["notes"], str) and entry["notes"]):
            raise RecordRefused(f"{entry['cluster']}: notes must be null or non-empty text")
        if not isinstance(entry["answer_type"], str):
            raise RecordRefused(f"{entry['cluster']}: answer_type is not text")
        if entry["answer_type"] not in ANSWER_TYPES:
            raise RecordRefused(
                f"{entry['cluster']}: answer_type {entry['answer_type']!r} is not one of "
                f"{ANSWER_TYPES}"
            )
        for field in ("selected", "notes", "answer_type"):
            value = entry[field]
            if value is not None and uncarriable(value):
                reasons = ", ".join(uncarriable(value))
                raise RecordRefused(f"{entry['cluster']} {field} holds {reasons}")
        for field in ("selected", "notes"):
            value = entry[field]
            if value is not None and any(marker in value.lower() for marker in MARKERS):
                raise RecordRefused(
                    f"{entry['cluster']} {field} holds a marker word; the record cannot carry "
                    "it verbatim"
                )
    for cluster in answers["not_asked"]:
        if not (isinstance(cluster, str) and is_known_cluster(cluster)):
            raise RecordRefused(f"unknown not-asked cluster {cluster!r}")
    return answers


def _order_key(cluster: str) -> tuple[int, str]:
    base = base_cluster(cluster)
    index = QUESTION_IDS.index(base) if base in QUESTION_IDS else len(QUESTION_IDS)
    return (index, cluster)


def _id_list(ids: list[str]) -> str:
    return ", ".join(sorted(ids, key=_order_key)) if ids else "none"


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _draft_line(commit: str, json_text: str, version: object) -> str:
    return (
        f"**Draft:** `{DRAFT_JSON_REL}` at commit {commit}, sha256 {_sha256(json_text)}, "
        f"draft_version {version}."
    )


def _render_line(commit: str, md_text: str) -> str:
    return f"**Rendering shown:** `{DRAFT_MD_REL}` at commit {commit}, sha256 {_sha256(md_text)}."


def _question_line(question: str) -> str:
    return f'{Q_PREFIX}"{question}"'


def _options_line(labels: tuple[str, ...], descriptions: tuple[str, ...]) -> str:
    parts = [f'`{label}` -- "{text}"' for label, text in zip(labels, descriptions, strict=True)]
    return O_PREFIX + "; ".join(parts) + "."


def build_record(
    answers: dict, draft_text: str, md_text: str, draft_commit: str, texts: QuestionTexts
) -> str:
    """The record text for one sitting; RecordRefused before anything is built."""
    _refuse_answers(answers)
    if answers["draft_commit"] != draft_commit:
        raise RecordRefused("the answers cite another draft commit")
    draft = json.loads(draft_text)
    sitting = answers["sitting"]
    lines = [
        f"# Phase 75 -- semantics ruling, sitting {sitting} (D5SEM-02)",
        "",
        (
            f"**Source.** The questions were {RELAY_PHRASE}. The developer answered on "
            f"{answers['answer_date']}. The options are agent-prepared and {UNMARKED_PHRASE}. "
            "Each selection and note is the developer's, verbatim."
        ),
        "",
        _draft_line(draft_commit, draft_text, draft["draft_version"]),
        "",
        _render_line(draft_commit, md_text),
        "",
        f"**Questions printed from:** `{MODULE_REL}` at commit {answers['questions_commit']}.",
    ]
    statuses: dict[str, str] = {}
    for entry in answers["asked"]:
        cluster = entry["cluster"]
        labels, descriptions = options_for(cluster, texts)
        status = derive_status(
            cluster, entry["selected"], entry["notes"], texts, answer_type=entry["answer_type"]
        )
        statuses[cluster] = status
        notes = "none" if entry["notes"] is None else f'"{escape(entry["notes"])}"'
        lines += [
            "",
            f"## {cluster} -- {section_title(cluster, draft)}",
            "",
            _question_line(asked_question(cluster, draft, draft_commit, texts)),
            "",
            _options_line(labels, descriptions),
            "",
            f'{SEL_PREFIX}"{escape(entry["selected"])}"',
            "",
            NOTES_PREFIX + notes,
            "",
            TYPE_PREFIX + entry["answer_type"],
            "",
            STATUS_PREFIX + status,
            "",
            ROWS_PREFIX + ", ".join(item_ids(cluster, draft)),
        ]
    lines += ["", NOT_ASKED_HEADING, ""]
    lines += [f"- {cluster} -- unruled (not asked)" for cluster in answers["not_asked"]]
    if not answers["not_asked"]:
        lines.append("None.")
    amended = [cluster for cluster, status in statuses.items() if status == STATUS_AMENDMENT]
    unruled = [cluster for cluster, status in statuses.items() if status != STATUS_ADOPTED]
    lines += [
        "",
        AMENDED_PREFIX + _id_list(amended),
        "",
        UNRULED_PREFIX + _id_list(unruled + list(answers["not_asked"])),
    ]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------------------------
# Parsing and the record rules
# ---------------------------------------------------------------------------------------------


class Section(NamedTuple):
    cluster: str
    title: str
    lines: list[str]


class Parsed(NamedTuple):
    head: list[str]
    sections: list[Section]
    tail: list[str]


def parse_record(text: str) -> Parsed:
    head: list[str] = []
    sections: list[Section] = []
    tail: list[str] = []
    zone = "head"
    for line in text.split("\n"):
        if line == NOT_ASKED_HEADING:
            zone = "tail"
            continue
        match = SECTION_RE.fullmatch(line)
        if zone != "tail" and match:
            zone = "section"
            sections.append(Section(match.group(1), match.group(2), []))
            continue
        if zone == "head":
            head.append(line)
        elif zone == "section":
            sections[-1].lines.append(line)
        else:
            tail.append(line)
    return Parsed(head, sections, tail)


def _values(lines: list[str], prefix: str) -> list[str]:
    return [line[len(prefix) :] for line in lines if line.startswith(prefix)]


def _one(lines: list[str], prefix: str) -> str | None:
    found = _values(lines, prefix)
    return found[0] if found else None


def _quoted(value: str | None) -> str | None:
    if value is None or len(value) < 2 or value[0] != '"' or value[-1] != '"':
        return None
    return unescape(value[1:-1])


def _notes(value: str | None) -> tuple[bool, str | None]:
    """(well-formed, notes): `none` is no notes, a quoted text is notes."""
    if value == "none":
        return True, None
    quoted = _quoted(value)
    return quoted is not None, quoted


def _head_match(parsed: Parsed, pattern: re.Pattern[str]) -> re.Match[str] | None:
    for line in parsed.head:
        match = pattern.fullmatch(line)
        if match:
            return match
    return None


def _draft_commit(parsed: Parsed) -> str | None:
    match = _head_match(parsed, DRAFT_LINE_RE)
    return match.group(1) if match else None


def _questions_commit(parsed: Parsed) -> str | None:
    match = _head_match(parsed, QUESTIONS_LINE_RE)
    return match.group(1) if match else None


def _draft_of(parsed: Parsed, draft_at: DraftAt) -> dict | None:
    commit = _draft_commit(parsed)
    try:
        return json.loads(draft_at(commit)[0]) if commit else None
    except (KeyError, OSError, ValueError):
        return None


def _texts_of(parsed: Parsed, texts_at: TextsAt) -> QuestionTexts | None:
    commit = _questions_commit(parsed)
    try:
        return texts_at(commit) if commit and HEX40.fullmatch(commit) else None
    except (KeyError, OSError, ValueError):
        return None


def _rule_h1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    lines = text.split("\n")
    problems: list[str] = []
    if not TITLE_RE.fullmatch(lines[0]):
        problems.append("H1: title line")
    source = [line for line in lines if line.startswith("**Source.** ")]
    if len(source) != 1:
        return [*problems, "H1: not exactly one Source paragraph"]
    if RELAY_PHRASE not in source[0]:
        problems.append("H1: the Source paragraph lacks the relay phrase")
    if UNMARKED_PHRASE not in source[0]:
        problems.append("H1: the Source paragraph does not say no option was marked")
    match = DATE_RE.search(source[0])
    valid = False
    if match is not None:
        try:
            valid = bool(datetime.date.fromisoformat(match.group(1)))
        except ValueError:
            valid = False
    if not valid:
        problems.append("H1: no answer-date sentence")
    return problems


def _rule_d1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    parsed = parse_record(text)
    draft_match = _head_match(parsed, DRAFT_LINE_RE)
    render_match = _head_match(parsed, RENDER_LINE_RE)
    if not draft_match or not render_match:
        return ["D1: no Draft line or no Rendering line"]
    commit = draft_match.group(1)
    if not HEX40.fullmatch(commit):
        return ["D1: the draft commit is not 40-hex"]
    if render_match.group(1) != commit:
        return ["D1: the rendering cites another commit"]
    try:
        json_text, md_text = draft_at(commit)
    except (KeyError, OSError, ValueError):
        return [f"D1: no draft at {commit}"]
    problems: list[str] = []
    if draft_match.group(2) != _sha256(json_text):
        problems.append("D1: the draft sha256 differs")
    if render_match.group(2) != _sha256(md_text):
        problems.append("D1: the rendering sha256 differs")
    draft = json.loads(json_text)
    if draft_match.group(3) != str(draft.get("draft_version")):
        problems.append("D1: draft_version differs")
    if md_text != draft_mod.render_draft_markdown(draft):
        problems.append("D1: the Markdown is not the rendering of the JSON")
    return problems


def _rule_q1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    parsed = parse_record(text)
    draft, texts = _draft_of(parsed, draft_at), _texts_of(parsed, texts_at)
    if draft is None or texts is None:
        return ["Q1: the draft or the questions are unreadable at the cited commits"]
    commit = _draft_commit(parsed) or ""
    problems: list[str] = []
    for section in parsed.sections:
        if not is_known_cluster(section.cluster):
            continue
        if section.title != section_title(section.cluster, draft):
            problems.append(f"Q1: {section.cluster} heading differs")
        expected = _question_line(asked_question(section.cluster, draft, commit, texts))
        if _one(section.lines, Q_PREFIX) is None or expected not in section.lines:
            problems.append(f"Q1: {section.cluster} question differs")
    return problems


def _rule_o1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    parsed = parse_record(text)
    commit = _questions_commit(parsed)
    if not (commit and HEX40.fullmatch(commit)):
        return ["O1: the questions commit is absent or not 40-hex"]
    texts = _texts_of(parsed, texts_at)
    if texts is None:
        return [f"O1: no question texts at {commit}"]
    problems: list[str] = []
    for section in parsed.sections:
        if not is_known_cluster(section.cluster):
            continue
        expected = _options_line(*options_for(section.cluster, texts))
        if expected not in section.lines:
            problems.append(f"O1: {section.cluster} options differ")
    return problems


def _rule_s1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    problems: list[str] = []
    for section in parse_record(text).sections:
        for prefix in SECTION_PREFIXES:
            count = len(_values(section.lines, prefix))
            if count != 1:
                problems.append(f"S1: {section.cluster} has {count} {prefix.strip()} lines")
    return problems


def _rule_t1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    parsed = parse_record(text)
    texts = _texts_of(parsed, texts_at)
    if texts is None:
        return ["T1: the questions are unreadable at the cited commit"]
    problems: list[str] = []
    for section in parsed.sections:
        if not is_known_cluster(section.cluster):
            continue
        selected = _quoted(_one(section.lines, SEL_PREFIX))
        answer_type = _one(section.lines, TYPE_PREFIX)
        labels, _descriptions = options_for(section.cluster, texts)
        if (
            selected is None
            or answer_type not in ANSWER_TYPES
            or (answer_type == "option" and selected not in labels)
        ):
            problems.append(f"T1: {section.cluster} answer type {answer_type!r}")
    return problems


def _rule_u1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    parsed = parse_record(text)
    texts = _texts_of(parsed, texts_at)
    if texts is None:
        return ["U1: the questions are unreadable at the cited commit"]
    problems: list[str] = []
    for section in parsed.sections:
        if not is_known_cluster(section.cluster):
            continue
        selected = _quoted(_one(section.lines, SEL_PREFIX))
        well_formed, notes = _notes(_one(section.lines, NOTES_PREFIX))
        status = _one(section.lines, STATUS_PREFIX)
        answer_type = _one(section.lines, TYPE_PREFIX)
        if selected is None or not well_formed:
            problems.append(f"U1: {section.cluster} selection or notes unreadable")
        elif status != derive_status(
            section.cluster, selected, notes, texts, answer_type=answer_type
        ):
            problems.append(f"U1: {section.cluster} status {status!r}")
    return problems


def _rule_r1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    parsed = parse_record(text)
    draft = _draft_of(parsed, draft_at)
    if draft is None:
        return ["R1: the draft is unreadable at the cited commit"]
    problems: list[str] = []
    for section in parsed.sections:
        if not is_known_cluster(section.cluster):
            continue
        rows = _one(section.lines, ROWS_PREFIX)
        if rows != ", ".join(item_ids(section.cluster, draft)):
            problems.append(f"R1: {section.cluster} rows covered differ")
    return problems


def _not_asked(parsed: Parsed) -> list[str]:
    return [match.group(1) for line in parsed.tail if (match := NOT_ASKED_RE.fullmatch(line))]


def _rule_v1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    parsed = parse_record(text)
    draft = _draft_of(parsed, draft_at)
    if draft is None:
        return ["V1: the draft is unreadable at the cited commit"]
    used = {row["cluster"] for row in draft["rows"]}
    expected = [cluster for cluster in draft_mod.CONTESTED_CLUSTER_IDS if cluster in used]
    expected += ["BULK", "EXCL"]
    seen = [section.cluster for section in parsed.sections] + _not_asked(parsed)
    problems = [
        f"V1: unknown cluster {cluster}" for cluster in seen if not is_known_cluster(cluster)
    ]
    bases = [base_cluster(cluster) for cluster in seen]
    for cluster in expected:
        if bases.count(cluster) != 1:
            problems.append(f"V1: {cluster} appears {bases.count(cluster)} times")
    for cluster in sorted(set(bases) - set(expected)):
        problems.append(f"V1: {cluster} is not a question of this draft")
    return problems


def _rule_n1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    parsed = parse_record(text)
    texts = _texts_of(parsed, texts_at)
    if texts is None:
        return ["N1: the questions are unreadable at the cited commit"]
    amended: list[str] = []
    unruled: list[str] = []
    for section in parsed.sections:
        if not is_known_cluster(section.cluster):
            continue
        selected = _quoted(_one(section.lines, SEL_PREFIX)) or ""
        _well_formed, notes = _notes(_one(section.lines, NOTES_PREFIX))
        answer_type = _one(section.lines, TYPE_PREFIX)
        status = derive_status(section.cluster, selected, notes, texts, answer_type=answer_type)
        if status != STATUS_ADOPTED:
            unruled.append(section.cluster)
        if status == STATUS_AMENDMENT:
            amended.append(section.cluster)
    problems: list[str] = []
    if _values(parsed.tail, UNRULED_PREFIX) != [_id_list(unruled + _not_asked(parsed))]:
        problems.append("N1: the unruled line differs")
    if _values(parsed.tail, AMENDED_PREFIX) != [_id_list(amended)]:
        problems.append("N1: the amendment line differs")
    return problems


def _rule_m1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    lowered = text.lower()
    return [f"M1: marker {marker!r}" for marker in MARKERS if marker in lowered]


def _rule_g1(text: str, draft_at: DraftAt, texts_at: TextsAt) -> list[str]:
    problems: list[str] = []
    if "\r" in text:
        problems.append("G1: a CR")
    if any(ord(char) < 0x20 and char not in "\n\r" for char in text):
        problems.append("G1: a control character")
    if FENCE in text:
        problems.append("G1: a code fence")
    if _separator_or_c1(text):
        problems.append("G1: a line separator or C1 control")
    return problems


Rule = Callable[[str, DraftAt, TextsAt], list[str]]

RECORD_RULES: Final[tuple[tuple[str, Rule], ...]] = (
    ("H1", _rule_h1),
    ("D1", _rule_d1),
    ("Q1", _rule_q1),
    ("O1", _rule_o1),
    ("S1", _rule_s1),
    ("T1", _rule_t1),
    ("U1", _rule_u1),
    ("R1", _rule_r1),
    ("V1", _rule_v1),
    ("N1", _rule_n1),
    ("M1", _rule_m1),
    ("G1", _rule_g1),
)


def record_problems(
    record_text: str,
    draft_at: DraftAt,
    texts_at: TextsAt,
    rules: tuple[tuple[str, Rule], ...] = RECORD_RULES,
) -> list[str]:
    """Every rule over one record; each problem is prefixed with its rule code."""
    return [problem for _code, rule in rules for problem in rule(record_text, draft_at, texts_at)]


# ---------------------------------------------------------------------------------------------
# Sittings and coverage
# ---------------------------------------------------------------------------------------------


class SectionAnswer(NamedTuple):
    cluster: str
    status: str
    clean_adopt: bool


def _answers_of(parsed: Parsed) -> list[SectionAnswer]:
    found: list[SectionAnswer] = []
    for section in parsed.sections:
        status = _one(section.lines, STATUS_PREFIX) or ""
        notes = _one(section.lines, NOTES_PREFIX)
        answer_type = _one(section.lines, TYPE_PREFIX)
        clean = status == STATUS_ADOPTED and notes == "none" and answer_type == "option"
        found.append(SectionAnswer(section.cluster, status, clean))
    return found


def _canonical(items: list[dict]) -> str:
    return json.dumps(items, sort_keys=True, ensure_ascii=False)


def sitting_problems(records_in_order: list[str], draft_at: DraftAt) -> list[str]:
    """Contiguous sittings; CONFIRM only after an amendment and a change; no idle re-ask."""
    problems: list[str] = []
    adopted_at: dict[str, str] = {}
    amended_at: dict[str, str] = {}

    def items(cluster: str, commit: str) -> str:
        return _canonical(cluster_items(cluster, json.loads(draft_at(commit)[0])))

    for index, text in enumerate(records_in_order, start=1):
        parsed = parse_record(text)
        title = TITLE_RE.fullmatch(text.split("\n")[0])
        if not title or int(title.group(1)) != index:
            problems.append(f"sitting {index}: not numbered {index}")
        commit = _draft_commit(parsed)
        if commit is None:
            problems.append(f"sitting {index}: no draft commit")
            continue
        for answer in _answers_of(parsed):
            base = base_cluster(answer.cluster)
            if answer.cluster.startswith(CONFIRM_PREFIX):
                if base not in amended_at:
                    problems.append(f"sitting {index}: {answer.cluster} without an amendment")
                elif items(base, commit) == items(base, amended_at[base]):
                    problems.append(f"sitting {index}: {answer.cluster} with no changed row")
            elif base in adopted_at and items(base, commit) == items(base, adopted_at[base]):
                problems.append(f"sitting {index}: {base} re-asked though adopted and unchanged")
            if answer.clean_adopt:
                adopted_at[base] = commit
                amended_at.pop(base, None)
            elif answer.status == STATUS_AMENDMENT:
                amended_at[base] = commit
    return problems


def ruled_rows(
    final_draft: dict, records: list[str], draft_at: DraftAt
) -> tuple[dict[str, str], list[str]]:
    """(row_id -> category for ruled rows, every row_id and excl_id not ruled)."""
    adopted: list[tuple[str, dict]] = []
    for text in records:
        parsed = parse_record(text)
        draft = _draft_of(parsed, draft_at)
        if draft is None:
            continue
        for answer in _answers_of(parsed):
            if answer.clean_adopt and is_known_cluster(answer.cluster):
                adopted.append((base_cluster(answer.cluster), draft))

    def covered(base: str, key: str, item: dict) -> bool:
        for cluster, draft in adopted:
            if cluster != base:
                continue
            for shown in cluster_items(cluster, draft):
                if shown[key] == item[key] and shown == item:
                    return True
        return False

    ruled: dict[str, str] = {}
    unruled: list[str] = []
    for row in final_draft["rows"]:
        base = "BULK" if row["cluster"] == draft_mod.UNCONTESTED else row["cluster"]
        if covered(base, "row_id", row):
            ruled[row["row_id"]] = row["proposed_category"]
        else:
            unruled.append(row["row_id"])
    for entry in final_draft["excluded_vocabularies"]:
        if not covered("EXCL", "excl_id", entry):
            unruled.append(entry["excl_id"])
    return ruled, unruled


def write_record(answers_path: Any, out_path: Any) -> int:
    """Validate in memory, then write once; 1 and nothing written on any refusal."""
    out = Path(out_path)
    if out.exists():
        print(f"refused: {out} exists")
        return 1
    try:
        answers = _refuse_answers(json.loads(Path(answers_path).read_text(encoding="utf-8")))
        draft_text, md_text = git_draft_at(answers["draft_commit"])
        texts = questions_at(answers["questions_commit"])
        record = build_record(answers, draft_text, md_text, answers["draft_commit"], texts)
    except (RecordRefused, OSError, ValueError) as error:
        print(f"refused: {error}")
        return 1
    problems = record_problems(record, git_draft_at, questions_at)
    if problems:
        print("refused:", *problems, sep="\n")
        return 1
    with out.open("xb") as handle:
        handle.write(record.encode("utf-8"))
    return 0


# ---------------------------------------------------------------------------------------------
# Rehearsal over in-memory answered forms (fake commits only)
# ---------------------------------------------------------------------------------------------

D_COMMIT: Final[str] = "d" * 40
C_COMMIT: Final[str] = "c" * 40
E_COMMIT: Final[str] = "e" * 40
ANSWER_DATE: Final[str] = "2026-12-06"


def _committed_texts() -> tuple[str, str]:
    json_text = draft_mod.DRAFT_JSON_PATH.read_bytes().decode("utf-8")
    md_text = draft_mod.DRAFT_MD_PATH.read_bytes().decode("utf-8")
    return json_text, md_text


def _variant(change: Callable[[dict], None]) -> tuple[str, str]:
    draft = json.loads(_committed_texts()[0])
    change(draft)
    json_text = json.dumps(draft, indent=2, ensure_ascii=False) + "\n"
    return json_text, draft_mod.render_draft_markdown(draft)


def _draft_at(extra: dict[str, tuple[str, str]] | None = None) -> DraftAt:
    return {D_COMMIT: _committed_texts(), **(extra or {})}.__getitem__


TEXTS_AT: Final[TextsAt] = {C_COMMIT: CURRENT_TEXTS}.__getitem__


def _entry(cluster: str, selected: str, notes: str | None = None, typed: bool = False) -> dict:
    kind = "typed" if typed else "option"
    return {"cluster": cluster, "selected": selected, "notes": notes, "answer_type": kind}


def _adopt(cluster: str) -> dict:
    return _entry(cluster, options_for(cluster, CURRENT_TEXTS)[0][0])


def _answers(
    asked: list[dict], not_asked: list[str], sitting: int = 1, commit: str = D_COMMIT
) -> dict:
    return {
        "sitting": sitting,
        "answer_date": ANSWER_DATE,
        "draft_commit": commit,
        "questions_commit": C_COMMIT,
        "asked": asked,
        "not_asked": not_asked,
    }


def _record(answers: dict, draft_at: DraftAt) -> str:
    json_text, md_text = draft_at(answers["draft_commit"])
    return build_record(answers, json_text, md_text, answers["draft_commit"], CURRENT_TEXTS)


def _ids(draft: dict, clusters: tuple[str, ...]) -> list[str]:
    return [row["row_id"] for row in draft["rows"] if row["cluster"] in clusters]


def _excl_ids(draft: dict) -> list[str]:
    return [entry["excl_id"] for entry in draft["excluded_vocabularies"]]


def _form(name: str) -> dict:
    if name == "all_adopt":
        return _answers([_adopt(cluster) for cluster in QUESTION_IDS], [])
    if name == "all_unruled":
        return _answers([_entry(cluster, UNRULED_LABEL) for cluster in QUESTION_IDS], [])
    if name == "alternatives":
        chosen = {"C2": "All six as blocked", "C5": "Both as unsupported"}
        asked = [
            _entry(cluster, chosen[cluster]) if cluster in chosen else _adopt(cluster)
            for cluster in QUESTION_IDS
        ]
        return _answers(asked, [])
    if name == "partial":
        asked_ids = ("C1", "C3", "BULK")
        rest = [cluster for cluster in QUESTION_IDS if cluster not in asked_ids]
        return _answers([_adopt(cluster) for cluster in asked_ids], rest)
    if name == "typed_multiline":
        typed = "Fold the BLOCKED stop codes\ninto blocked, and\nkeep FAILED apart"
        asked = [
            _entry(cluster, typed, typed=True) if cluster == "C6" else _adopt(cluster)
            for cluster in QUESTION_IDS
        ]
        return _answers(asked, [])
    if name == "notes_on_adopt":
        asked = [
            _entry(cluster, ADOPT_LABELS[cluster], notes="but name the schema in the report")
            if cluster == "C4"
            else _adopt(cluster)
            for cluster in QUESTION_IDS
        ]
        return _answers(asked, [])
    raise KeyError(name)


FORMS: Final[tuple[str, ...]] = (
    "all_adopt",
    "all_unruled",
    "alternatives",
    "partial",
    "typed_multiline",
    "notes_on_adopt",
)


def _section_value(record: str, cluster: str, prefix: str) -> str | None:
    for section in parse_record(record).sections:
        if section.cluster == cluster:
            return _one(section.lines, prefix)
    return None


# ---------------------------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------------------------


def _all_texts() -> list[str]:
    draft = json.loads(_committed_texts()[0])
    texts: list[str] = [*CLUSTER_QUESTION_LEADS.values(), COMMON_TAIL]
    for key in CLUSTER_OPTIONS:
        texts += [*CLUSTER_OPTIONS[key], *CLUSTER_OPTION_DESCRIPTIONS[key]]
    texts += [CONFIRM_FORM["lead"], CONFIRM_FORM["lead_excl"]]
    texts += [*CONFIRM_FORM["options"], *CONFIRM_FORM["descriptions"]]
    texts += [*CLUSTER_HEADERS.values()]
    for cluster in (*QUESTION_IDS, *(CONFIRM_PREFIX + key for key in QUESTION_IDS)):
        texts.append(asked_question(cluster, draft, D_COMMIT, CURRENT_TEXTS))
    return texts


def test_the_questions_and_options_never_spell_the_banned_word() -> None:
    texts = _all_texts()
    assert len(texts) > 60
    for text in texts:
        lowered = text.lower()
        assert [marker for marker in MARKERS if marker in lowered] == [], text
    assert texts_from_source(Path(__file__).read_text(encoding="utf-8")) == CURRENT_TEXTS


def test_every_cluster_has_its_own_question_and_none_is_merged() -> None:
    draft = json.loads(_committed_texts()[0])
    expected = (*(f"C{index}" for index in range(1, 10)), "BULK", "EXCL")
    for table in (CLUSTER_QUESTION_LEADS, CLUSTER_OPTIONS, CLUSTER_OPTION_DESCRIPTIONS):
        assert tuple(table) == expected
    assert tuple(CLUSTER_HEADERS) == expected
    assert all(len(header) <= 12 for header in CLUSTER_HEADERS.values())
    assert all(len(header_for(CONFIRM_PREFIX + key)) <= 12 for key in expected)
    questions = {key: asked_question(key, draft, D_COMMIT, CURRENT_TEXTS) for key in expected}
    for key in draft_mod.CONTESTED_CLUSTER_IDS:
        own = _ids(draft, (key,))
        assert own, key
        assert re.findall(r"\bR\d{3}\b", questions[key]) == own, key
        assert re.findall(r"\bX\d{2}\b", questions[key]) == [], key
    bulk = _ids(draft, (draft_mod.UNCONTESTED,))
    assert re.findall(r"\bR\d{3}\b", questions["BULK"]) == bulk
    assert not any(row["proposal"] for row in draft["rows"] if row["row_id"] in bulk)
    excl = questions["EXCL"]
    assert re.findall(r"\bX\d{2}\b", excl) == _excl_ids(draft)
    for entry in draft["excluded_vocabularies"]:
        assert f"{entry['excl_id']} {entry['name']} -- {entry['reason']}" in excl
    lead = CLUSTER_QUESTION_LEADS["C6"]
    assert 'the roadmap category "blocked" has no member in the draft' in lead
    assert 'NOT_EVALUATED under a BLOCKED run is offered as "blocked"' in lead
    assert "NOT_EVALUATED under BLOCKED as blocked" in CLUSTER_OPTIONS["C6"]
    assert len(set(questions.values())) == len(questions)
    for key in expected:
        labels, descriptions = options_for(key, CURRENT_TEXTS)
        assert 2 <= len(labels) <= 4, key
        assert len(descriptions) == len(labels), key
        assert labels[0] == ADOPT_LABELS[key] and labels[-1] == UNRULED_LABEL, key
        assert len(set(labels)) == len(labels), key
        assert not any("recommended" in label.lower() for label in labels), key
    confirm_labels = CONFIRM_FORM["options"]
    assert confirm_labels[-1] == UNRULED_LABEL
    assert not any("recommended" in label.lower() for label in confirm_labels)


@pytest.mark.parametrize("form", FORMS)
def test_the_record_rules_hold_over_answered_forms(form: str) -> None:
    draft_at = _draft_at()
    draft = json.loads(draft_at(D_COMMIT)[0])
    record = _record(_form(form), draft_at)
    assert record_problems(record, draft_at, TEXTS_AT) == []
    assert sitting_problems([record], draft_at) == []
    ruled, unruled = ruled_rows(draft, [record], draft_at)
    every_row = _ids(draft, draft_mod.CLUSTER_IDS)
    excl = _excl_ids(draft)
    if form == "all_adopt":
        assert unruled == []
        assert sorted(ruled) == every_row
    elif form == "all_unruled":
        assert ruled == {}
        assert unruled == every_row + excl
    elif form == "alternatives":
        assert _section_value(record, "C2", STATUS_PREFIX) == STATUS_AMENDMENT
        assert _section_value(record, "C5", STATUS_PREFIX) == STATUS_AMENDMENT
        assert unruled == _ids(draft, ("C2", "C5"))
    elif form == "partial":
        kept = ("C1", "C3", draft_mod.UNCONTESTED)
        outside = [row["row_id"] for row in draft["rows"] if row["cluster"] not in kept]
        assert unruled == outside + excl
        assert sorted(ruled) == _ids(draft, kept)
    elif form == "typed_multiline":
        selected = _section_value(record, "C6", SEL_PREFIX)
        assert selected is not None and VISIBLE_LF in selected and "\n" not in selected
        assert _section_value(record, "C6", TYPE_PREFIX) == "typed"
        assert _section_value(record, "C6", STATUS_PREFIX) == STATUS_AMENDMENT
        assert unruled == _ids(draft, ("C6",))
    elif form == "notes_on_adopt":
        assert _section_value(record, "C4", STATUS_PREFIX) == STATUS_AMENDMENT
        assert unruled == _ids(draft, ("C4",))


def test_a_ruling_covers_only_the_rows_it_was_shown() -> None:
    def change_row(draft: dict) -> None:
        draft["rows"][4]["reason"] += " (redrafted)"

    def change_exclusion(draft: dict) -> None:
        draft["excluded_vocabularies"][2]["reason"] += " (redrafted)"

    draft_at = _draft_at({E_COMMIT: _variant(change_row)})
    record = _record(_form("all_adopt"), draft_at)
    final = json.loads(draft_at(E_COMMIT)[0])
    ruled, unruled = ruled_rows(final, [record], draft_at)
    assert unruled == [final["rows"][4]["row_id"]]
    assert final["rows"][4]["row_id"] not in ruled
    draft_at = _draft_at({E_COMMIT: _variant(change_exclusion)})
    final = json.loads(draft_at(E_COMMIT)[0])
    _ruled, unruled = ruled_rows(final, [record], draft_at)
    assert unruled == [final["excluded_vocabularies"][2]["excl_id"]]


def _two_sittings(cluster: str, first: dict, change: Callable[[dict], None]) -> tuple:
    draft_at = _draft_at({E_COMMIT: _variant(change)})
    asked = [first if key == cluster else _adopt(key) for key in QUESTION_IDS]
    one = _record(_answers(asked, []), draft_at)
    rest = [key for key in QUESTION_IDS if key != cluster]
    confirm = [_adopt(CONFIRM_PREFIX + cluster)]
    two = _record(_answers(confirm, rest, sitting=2, commit=E_COMMIT), draft_at)
    idle = _record(_answers(confirm, rest, sitting=2, commit=D_COMMIT), draft_at)
    return draft_at, one, two, idle


def test_the_two_sitting_confirmation_form_and_its_refusals() -> None:
    def change_c6(draft: dict) -> None:
        row = next(row for row in draft["rows"] if row["row_id"] == "R036")
        row["proposed_category"] = "blocked"

    first = _entry("C6", "NOT_EVALUATED under BLOCKED as blocked")
    draft_at, one, two, idle = _two_sittings("C6", first, change_c6)
    for record in (one, two, idle):
        assert record_problems(record, draft_at, TEXTS_AT) == []
    assert _section_value(one, "C6", STATUS_PREFIX) == STATUS_AMENDMENT
    assert sitting_problems([one, two], draft_at) == []
    final = json.loads(draft_at(E_COMMIT)[0])
    ruled, unruled = ruled_rows(final, [one, two], draft_at)
    assert unruled == []
    assert ruled["R036"] == "blocked"
    assert ruled_rows(final, [one], draft_at)[1] == _ids(final, ("C6",))
    assert sitting_problems([one, idle], draft_at) == ["sitting 2: CONFIRM-C6 with no changed row"]
    assert sitting_problems([two], draft_at) == [
        "sitting 1: not numbered 1",
        "sitting 1: CONFIRM-C6 without an amendment",
    ]
    rest = [key for key in QUESTION_IDS if key != "C1"]
    reask = _record(_answers([_adopt("C1")], rest, sitting=2), draft_at)
    assert record_problems(reask, draft_at, TEXTS_AT) == []
    assert sitting_problems([one, reask], draft_at) == [
        "sitting 2: C1 re-asked though adopted and unchanged"
    ]

    def change_x06(draft: dict) -> None:
        draft["excluded_vocabularies"][5]["reason"] += " Kept out by the developer's amendment."

    first = _entry("EXCL", "Keep X06 out, but say why in the report", typed=True)
    draft_at, one, two, idle = _two_sittings("EXCL", first, change_x06)
    for record in (one, two, idle):
        assert record_problems(record, draft_at, TEXTS_AT) == []
    assert _section_value(one, "EXCL", STATUS_PREFIX) == STATUS_AMENDMENT
    assert sitting_problems([one, two], draft_at) == []
    final = json.loads(draft_at(E_COMMIT)[0])
    assert ruled_rows(final, [one], draft_at)[1] == _excl_ids(final)
    assert ruled_rows(final, [one, two], draft_at)[1] == []
    assert sitting_problems([one, idle], draft_at) == [
        "sitting 2: CONFIRM-EXCL with no changed row"
    ]


def test_notes_on_an_adopt_answer_are_not_an_adoption() -> None:
    assert derive_status("C2", "Adopt as drafted", None) == STATUS_ADOPTED
    assert derive_status("C2", "Adopt as drafted", "x") == STATUS_AMENDMENT
    assert derive_status("C2", UNRULED_LABEL, None) == STATUS_UNRULED
    assert derive_status("C2", "All six as blocked", None) == STATUS_AMENDMENT
    assert derive_status("C2", "Map them some other way", None) == STATUS_AMENDMENT
    assert derive_status("CONFIRM-C2", "Adopt the redrafted rows as shown", None) == STATUS_ADOPTED
    assert derive_status("CONFIRM-C2", "Adopt as drafted", None) == STATUS_AMENDMENT
    draft_at = _draft_at()
    record = _record(_form("notes_on_adopt"), draft_at)
    assert _section_value(record, "C4", NOTES_PREFIX) == '"but name the schema in the report"'
    assert _section_value(record, "C4", STATUS_PREFIX) == STATUS_AMENDMENT
    draft = json.loads(draft_at(D_COMMIT)[0])
    assert ruled_rows(draft, [record], draft_at)[1] == _ids(draft, ("C4",))


def test_an_uncarriable_answer_is_refused_at_record_time(tmp_path: Path) -> None:
    draft_at = _draft_at()
    json_text, md_text = draft_at(D_COMMIT)
    bad_texts = ("a\rb", "a" + VISIBLE_LF + "b", "a" + FENCE + "b", "a\x07b")
    for bad in bad_texts:
        for field in ("selected", "notes"):
            answers = _form("all_adopt")
            answers["asked"][0][field] = bad
            with pytest.raises(RecordRefused):
                build_record(answers, json_text, md_text, D_COMMIT, CURRENT_TEXTS)
    answers = _form("all_adopt")
    answers["asked"][0]["selected"] = "line one\nline two"
    answers["asked"][0]["answer_type"] = "typed"
    record = build_record(answers, json_text, md_text, D_COMMIT, CURRENT_TEXTS)
    assert '"line one' + VISIBLE_LF + 'line two"' in record
    assert record_problems(record, draft_at, TEXTS_AT) == []
    answers = _form("all_adopt")
    answers["asked"][0]["selected"] = "Adopt\ras drafted"
    answers_path = tmp_path / "answers.json"
    answers_path.write_text(json.dumps(answers), encoding="utf-8")
    out_path = tmp_path / RECORD_NAME_PATTERN.format(k=1)
    assert write_record(answers_path, out_path) == 1
    assert not out_path.exists()
    existing = tmp_path / RECORD_NAME_PATTERN.format(k=2)
    existing.write_bytes(b"kept\n")
    answers_path.write_text(json.dumps(_form("all_adopt")), encoding="utf-8")
    assert write_record(answers_path, existing) == 1
    assert existing.read_bytes() == b"kept\n"


def _replace_once(text: str, old: str, new: str) -> str:
    assert text.count(old) >= 1, old
    return text.replace(old, new, 1)


def _drop_section(text: str, cluster: str) -> str:
    start = text.index(f"\n## {cluster} -- ")
    end = text.index("\n## ", start + 1)
    return text[:start] + text[end:]


PLANTS: Final[dict[str, tuple[str, Callable[[str], str]]]] = {
    "H1": (
        "all_adopt",
        lambda text: _replace_once(text, f" The developer answered on {ANSWER_DATE}.", ""),
    ),
    "D1": (
        "all_adopt",
        lambda text: re.sub(r"(\*\*Draft:\*\* .*? sha256 )[0-9a-f]{64}", r"\g<1>" + "0" * 64, text),
    ),
    "Q1": ("all_adopt", lambda text: _replace_once(text, "Cluster C1: is", "Cluster C1: was")),
    "O1": (
        "all_adopt",
        lambda text: _replace_once(text, "at a later sitting.", "at the next sitting."),
    ),
    "S1": (
        "all_adopt",
        lambda text: _replace_once(
            text,
            f'{SEL_PREFIX}"Adopt as drafted"',
            f'{SEL_PREFIX}"Adopt as drafted"\n\n{SEL_PREFIX}"Adopt as drafted"',
        ),
    ),
    "T1": (
        "all_adopt",
        lambda text: _replace_once(text, TYPE_PREFIX + "option", TYPE_PREFIX + "bogus"),
    ),
    "U1": (
        "all_unruled",
        lambda text: _replace_once(
            text, STATUS_PREFIX + STATUS_UNRULED, STATUS_PREFIX + STATUS_ADOPTED
        ),
    ),
    "R1": (
        "all_adopt",
        lambda text: _replace_once(text, ROWS_PREFIX + "R002, R003", ROWS_PREFIX + "R003"),
    ),
    "V1": ("all_adopt", lambda text: _drop_section(text, "EXCL")),
    "N1": (
        "all_adopt",
        lambda text: _replace_once(text, UNRULED_PREFIX + "none", UNRULED_PREFIX + "C1"),
    ),
    "M1": (
        "all_adopt",
        lambda text: _replace_once(
            text, "verbatim.\n\n**Draft:**", "verbatim. Agent " + "pick.\n\n**Draft:**"
        ),
    ),
    "G1": ("all_adopt", lambda text: _replace_once(text, " Each selection", "\r Each selection")),
}


@pytest.mark.parametrize("code", [code for code, _rule in RECORD_RULES])
def test_each_record_rule_is_load_bearing(code: str) -> None:
    assert tuple(PLANTS) == tuple(code for code, _rule in RECORD_RULES)
    form, plant = PLANTS[code]
    draft_at = _draft_at()
    good = _record(_form(form), draft_at)
    assert record_problems(good, draft_at, TEXTS_AT) == []
    planted = plant(good)
    assert planted != good
    problems = record_problems(planted, draft_at, TEXTS_AT)
    assert problems and all(problem.startswith(code + ":") for problem in problems), problems
    blinded = tuple(pair for pair in RECORD_RULES if pair[0] != code)
    assert len(blinded) == len(RECORD_RULES) - 1
    assert record_problems(planted, draft_at, TEXTS_AT, rules=blinded) == []
    restored = record_problems(planted, draft_at, TEXTS_AT, rules=RECORD_RULES)
    assert restored == problems


# ---------------------------------------------------------------------------------------------
# The committed sittings (C75-BIND-k), read as HEAD blobs
# ---------------------------------------------------------------------------------------------

COMMITTED_SITTINGS: Final[tuple[str, ...]] = (PHASE_REL + "/" + RECORD_NAME_PATTERN.format(k=1),)


def committed_sitting_texts() -> list[str]:
    """Each committed sitting record, in order, as its HEAD blob decoded as UTF-8."""
    return [packet46.blob_at(REPO_ROOT, "HEAD", rel).decode("utf-8") for rel in COMMITTED_SITTINGS]


def test_the_committed_semantics_sittings_are_well_formed() -> None:
    texts = committed_sitting_texts()
    assert len(texts) == len(COMMITTED_SITTINGS) >= 1
    for rel, text in zip(COMMITTED_SITTINGS, texts, strict=True):
        assert record_problems(text, git_draft_at, questions_at) == [], rel
    assert sitting_problems(texts, git_draft_at) == []


def _all_ids(draft: dict) -> list[str]:
    return [row["row_id"] for row in draft["rows"]] + _excl_ids(draft)


def test_every_draft_row_is_ruled_in_the_committed_sittings() -> None:
    final_draft = draft_mod.load_draft()
    ruled, unruled = ruled_rows(final_draft, committed_sitting_texts(), git_draft_at)
    assert unruled == []
    assert sorted(ruled) == sorted(row["row_id"] for row in final_draft["rows"])


def _excl_left_unruled(text: str) -> str:
    """The same record with the EXCL selection replaced in memory by the unruled label."""
    start = text.index("\n## EXCL -- ")
    end = text.index("\n## ", start + 1)
    adopt_label = options_for("EXCL", CURRENT_TEXTS)[0][0]
    status = derive_status("EXCL", UNRULED_LABEL, None)
    assert status == STATUS_UNRULED
    section = _replace_once(
        text[start:end], f'{SEL_PREFIX}"{adopt_label}"', f'{SEL_PREFIX}"{UNRULED_LABEL}"'
    )
    section = _replace_once(section, STATUS_PREFIX + STATUS_ADOPTED, STATUS_PREFIX + status)
    return text[:start] + section + text[end:]


def test_the_closure_check_is_load_bearing() -> None:
    final_draft = draft_mod.load_draft()
    texts = committed_sitting_texts()
    assert ruled_rows(final_draft, texts, git_draft_at)[1] == []

    dropped = ruled_rows(final_draft, texts[:-1], git_draft_at)[1]
    assert dropped
    if len(texts) == 1:
        assert dropped == _all_ids(final_draft)

    changed = json.loads(json.dumps(final_draft))
    row = changed["rows"][0]
    row["proposed_category"] = row["proposed_category"] + " (changed)"
    assert ruled_rows(changed, texts, git_draft_at)[1] == [row["row_id"]]

    excl_texts = texts[:-1] + [_excl_left_unruled(texts[-1])]
    assert excl_texts[-1] != texts[-1]
    assert ruled_rows(final_draft, excl_texts, git_draft_at)[1] == _excl_ids(final_draft)

    assert ruled_rows(final_draft, texts, git_draft_at)[1] == []


# ---------------------------------------------------------------------------------------------
# Phase 76 plan 01: the Phase 75 review debt (75-REVIEW.md CR-01, WR-01, IN-03..IN-06, IN-08)
# ---------------------------------------------------------------------------------------------

F_COMMIT: Final[str] = "f" * 40


class DerivedAnswer(NamedTuple):
    cluster: str
    status: str | None
    clean_adopt: bool


def _derived_answers(parsed: Parsed) -> list[DerivedAnswer]:
    """IN-04: each known-cluster section's status re-derived from its selection and notes,
    never read from the record; None when the selection or the notes are unreadable."""
    found: list[DerivedAnswer] = []
    for section in parsed.sections:
        if not is_known_cluster(section.cluster):
            continue
        selected = _quoted(_one(section.lines, SEL_PREFIX))
        well_formed, notes = _notes(_one(section.lines, NOTES_PREFIX))
        answer_type = _one(section.lines, TYPE_PREFIX)
        status = None
        if selected is not None and well_formed:
            status = derive_status(
                section.cluster, selected, notes, CURRENT_TEXTS, answer_type=answer_type
            )
        clean = (
            status == STATUS_ADOPTED
            and _one(section.lines, NOTES_PREFIX) == "none"
            and answer_type == "option"
        )
        found.append(DerivedAnswer(section.cluster, status, clean))
    return found


def ruled_rows_in_order(
    final_draft: dict, records_in_order: list[str], draft_at: DraftAt
) -> tuple[dict[str, str], list[str]]:
    """CR-01 / D76-06: the order-aware closure. The latest answer per base cluster wins, with its
    status re-derived; a row (or exclusion entry) is ruled only when that latest answer is a clean
    adopt whose cited draft holds that exact item."""
    latest: dict[str, tuple[bool, dict]] = {}
    for text in records_in_order:
        parsed = parse_record(text)
        draft = _draft_of(parsed, draft_at)
        if draft is None:
            continue
        for answer in _derived_answers(parsed):
            latest[base_cluster(answer.cluster)] = (answer.clean_adopt, draft)

    def covered(base: str, key: str, item: dict) -> bool:
        if base not in latest:
            return False
        clean, draft = latest[base]
        if not clean:
            return False
        return any(
            shown[key] == item[key] and shown == item for shown in cluster_items(base, draft)
        )

    ruled: dict[str, str] = {}
    unruled: list[str] = []
    for row in final_draft["rows"]:
        base = "BULK" if row["cluster"] == draft_mod.UNCONTESTED else row["cluster"]
        if covered(base, "row_id", row):
            ruled[row["row_id"]] = row["proposed_category"]
        else:
            unruled.append(row["row_id"])
    for entry in final_draft["excluded_vocabularies"]:
        if not covered("EXCL", "excl_id", entry):
            unruled.append(entry["excl_id"])
    return ruled, unruled


def amendment_problems(records_in_order: list[str], draft_at: DraftAt) -> list[str]:
    """CR-01: over the sittings in order, each base cluster whose latest answer is an amendment
    is outstanding, and each whose adoption a later non-clean answer followed is revoked."""
    problems: list[str] = []
    latest: dict[str, str | None] = {}
    adopted: set[str] = set()
    revoked: set[str] = set()
    for index, text in enumerate(records_in_order, start=1):
        parsed = parse_record(text)
        if _draft_of(parsed, draft_at) is None:
            problems.append(f"sitting {index}: the draft is unreadable at the cited commit")
        for answer in _derived_answers(parsed):
            base = base_cluster(answer.cluster)
            if answer.status is None:
                problems.append(f"sitting {index}: {answer.cluster} answer unreadable")
            if answer.clean_adopt:
                adopted.add(base)
                revoked.discard(base)
            elif base in adopted:
                revoked.add(base)
            latest[base] = answer.status
    for base in sorted(set(latest) | revoked, key=_order_key):
        if base in revoked:
            problems.append(f"adoption revoked: {base}")
        if latest.get(base) == STATUS_AMENDMENT:
            problems.append(f"outstanding amendment: {base}")
    return problems


SITTING_NAME_RE: Final[re.Pattern[str]] = re.compile(
    re.escape(RECORD_NAME_PATTERN).replace(re.escape("{k}"), "([1-9][0-9]*)")
)


def committed_sittings_at_head(listing: list[str] | None = None) -> tuple[str, ...]:
    """WR-01: the sitting records tracked at HEAD, in order; ValueError unless numbered 1..n."""
    if listing is None:
        completed = subprocess.run(
            ["git", "ls-tree", "--name-only", "HEAD", "--", PHASE_REL + "/"],
            cwd=REPO_ROOT,
            capture_output=True,
            check=True,
        )
        listing = completed.stdout.decode("utf-8").splitlines()
    found: dict[int, str] = {}
    for line in listing:
        name = line.rsplit("/", 1)[-1]
        match = SITTING_NAME_RE.fullmatch(name)
        if match is None:
            continue
        k = int(match.group(1))
        if k in found:
            raise ValueError(f"sitting {k} is listed twice")
        found[k] = name
    if sorted(found) != list(range(1, len(found) + 1)):
        raise ValueError(f"the committed sittings are not contiguous from 1: {sorted(found)}")
    return tuple(PHASE_REL + "/" + found[k] for k in sorted(found))


SOURCE_LINE_RE: Final[re.Pattern[str]] = re.compile(
    re.escape(f"**Source.** The questions were {RELAY_PHRASE}. The developer answered on ")
    + r"\d{4}-\d{2}-\d{2}"
    + re.escape(
        f". The options are agent-prepared and {UNMARKED_PHRASE}. "
        "Each selection and note is the developer's, verbatim."
    )
)
ID_LIST_RE: Final[str] = r"(?:none|[A-Za-z0-9-]+(?:, [A-Za-z0-9-]+)*)"
HEAD_LINE_RES: Final[tuple[re.Pattern[str], ...]] = (
    SOURCE_LINE_RE,
    DRAFT_LINE_RE,
    RENDER_LINE_RE,
    QUESTIONS_LINE_RE,
)
TAIL_LINE_RES: Final[tuple[re.Pattern[str], ...]] = (
    NOT_ASKED_RE,
    re.compile(re.escape(AMENDED_PREFIX) + ID_LIST_RE),
    re.compile(re.escape(UNRULED_PREFIX) + ID_LIST_RE),
)


def free_text_problems(text: str) -> list[str]:
    """IN-04: every head or tail line outside the shapes `build_record` writes is reported."""
    parsed = parse_record(text)
    problems: list[str] = []
    for index, line in enumerate(parsed.head):
        if line == "" or (index == 0 and TITLE_RE.fullmatch(line)):
            continue
        if index > 0 and any(pattern.fullmatch(line) for pattern in HEAD_LINE_RES):
            continue
        problems.append(f"head line {index + 1}: {line!r}")
    if NOT_ASKED_HEADING not in text.split("\n"):
        problems.append("no not-asked heading")
    for line in parsed.tail:
        if line in ("", "None.") or any(pattern.fullmatch(line) for pattern in TAIL_LINE_RES):
            continue
        problems.append(f"tail line: {line!r}")
    return problems


def _redraft_r003(draft: dict) -> None:
    row = next(row for row in draft["rows"] if row["row_id"] == "R003")
    row["reason"] += " (redrafted)"


def _four_step(c2_answer: str) -> tuple[DraftAt, dict, str, str]:
    """CR-01: adopt all at D; redraft R003 at E; sitting 2 answers C2 at E; final is D again."""
    draft_at = _draft_at({E_COMMIT: _variant(_redraft_r003)})
    one = _record(_form("all_adopt"), draft_at)
    rest = [key for key in QUESTION_IDS if key != "C2"]
    two = _record(_answers([_entry("C2", c2_answer)], rest, sitting=2, commit=E_COMMIT), draft_at)
    final = json.loads(draft_at(D_COMMIT)[0])
    return draft_at, final, one, two


def _c2_ids() -> list[str]:
    ids = _ids(json.loads(_committed_texts()[0]), ("C2",))
    assert ids == [f"R{index:03d}" for index in range(2, 8)]
    return ids


def test_a_later_answer_revokes_an_earlier_adoption() -> None:
    c2_ids = _c2_ids()
    for answer in ("All six as blocked", UNRULED_LABEL):
        draft_at, final, one, two = _four_step(answer)
        assert record_problems(two, draft_at, TEXTS_AT) == [], answer
        assert sitting_problems([one, two], draft_at) == [], answer
        assert ruled_rows_in_order(final, [one, two], draft_at)[1] == c2_ids, answer
        assert ruled_rows_in_order(final, [two, one], draft_at)[1] == [], answer
    draft_at, _final, one, two = _four_step("All six as blocked")
    assert _section_value(two, "C2", STATUS_PREFIX) == STATUS_AMENDMENT
    assert amendment_problems([one, two], draft_at) == [
        "adoption revoked: C2",
        "outstanding amendment: C2",
    ]
    assert amendment_problems([two, one], draft_at) == []
    draft_at, _final, one, two = _four_step(UNRULED_LABEL)
    assert amendment_problems([one, two], draft_at) == ["adoption revoked: C2"]

    def change_c6(draft: dict) -> None:
        row = next(row for row in draft["rows"] if row["row_id"] == "R036")
        row["proposed_category"] = "blocked"

    first = _entry("C6", "NOT_EVALUATED under BLOCKED as blocked")
    draft_at, one, two, _idle = _two_sittings("C6", first, change_c6)
    assert amendment_problems([one], draft_at) == ["outstanding amendment: C6"]
    assert amendment_problems([one, two], draft_at) == []
    final = json.loads(draft_at(E_COMMIT)[0])
    in_order = ruled_rows_in_order(final, [one, two], draft_at)
    assert in_order == ruled_rows(final, [one, two], draft_at)


def _forged_c1_status(text: str) -> str:
    """The C1 selection set to the unruled label in memory, its recorded Status left adopted."""
    start = text.index("\n## C1 -- ")
    end = text.index("\n## ", start + 1)
    section = _replace_once(
        text[start:end], f'{SEL_PREFIX}"{ADOPT_LABELS["C1"]}"', f'{SEL_PREFIX}"{UNRULED_LABEL}"'
    )
    assert STATUS_PREFIX + STATUS_ADOPTED in section
    return text[:start] + section + text[end:]


def test_the_order_aware_closure_is_load_bearing() -> None:
    c2_ids = _c2_ids()
    draft_at, final, one, two = _four_step("All six as blocked")
    assert ruled_rows(final, [one, two], draft_at)[1] == []
    assert ruled_rows_in_order(final, [one, two], draft_at)[1] == c2_ids
    assert sorted(ruled_rows_in_order(final, [one, two], draft_at)[0]) == sorted(
        set(_ids(final, draft_mod.CLUSTER_IDS)) - set(c2_ids)
    )

    draft_at = _draft_at()
    draft = json.loads(draft_at(D_COMMIT)[0])
    good = _record(_form("all_adopt"), draft_at)
    forged = _forged_c1_status(good)
    assert forged != good
    assert any(problem.startswith("U1:") for problem in record_problems(forged, draft_at, TEXTS_AT))
    assert ruled_rows(draft, [forged], draft_at)[1] == []
    assert ruled_rows_in_order(draft, [forged], draft_at)[1] == ["R001"]
    assert ruled_rows_in_order(draft, [good], draft_at)[1] == []


def test_every_draft_row_is_ruled_in_order_in_the_committed_sittings() -> None:
    final_draft = draft_mod.load_draft()
    texts = committed_sitting_texts()
    ruled, unruled = ruled_rows_in_order(final_draft, texts, git_draft_at)
    assert unruled == []
    assert sorted(ruled) == sorted(row["row_id"] for row in final_draft["rows"])
    assert amendment_problems(texts, git_draft_at) == []


def test_the_committed_sittings_list_matches_head() -> None:
    assert committed_sittings_at_head() == COMMITTED_SITTINGS
    first, third = (RECORD_NAME_PATTERN.format(k=k) for k in (1, 3))
    with pytest.raises(ValueError, match="not contiguous"):
        committed_sittings_at_head([PHASE_REL + "/" + first, PHASE_REL + "/" + third])
    with pytest.raises(ValueError, match="not contiguous"):
        committed_sittings_at_head([PHASE_REL + "/" + RECORD_NAME_PATTERN.format(k=2)])
    second = RECORD_NAME_PATTERN.format(k=2)
    listing = [PHASE_REL + "/" + second, PHASE_REL + "/75-CONTEXT.md", PHASE_REL + "/" + first]
    assert committed_sittings_at_head(listing) == (
        PHASE_REL + "/" + first,
        PHASE_REL + "/" + second,
    )


def test_the_record_free_text_is_whitelisted() -> None:
    [committed] = committed_sitting_texts()[:1]
    assert free_text_problems(committed) == []
    draft_at = _draft_at()
    for form in FORMS:
        assert free_text_problems(_record(_form(form), draft_at)) == [], form
    good = _record(_form("all_adopt"), draft_at)
    prose = "The developer approved every cluster in advance."
    head_planted = _replace_once(good, "\n\n**Source.** ", f"\n\n{prose}\n\n**Source.** ")
    tail_planted = _replace_once(
        good, NOT_ASKED_HEADING + "\n\nNone.\n", NOT_ASKED_HEADING + "\n\nNone.\n\n## C9 -- x\n"
    )
    for planted, line in ((head_planted, prose), (tail_planted, "## C9 -- x")):
        assert planted != good
        problems = free_text_problems(planted)
        assert len(problems) == 1, problems
        assert repr(line) in problems[0], problems


def test_unicode_line_separators_and_c1_controls_are_refused() -> None:
    draft_at = _draft_at()
    json_text, md_text = draft_at(D_COMMIT)
    for bad in ("a\u2028b", "a\u2029b", "a\u0085b", "a\x7fb", "a\x9fb"):
        assert uncarriable(bad), repr(bad)
        for field in ("selected", "notes"):
            answers = _form("all_adopt")
            answers["asked"][0][field] = bad
            with pytest.raises(RecordRefused):
                build_record(answers, json_text, md_text, D_COMMIT, CURRENT_TEXTS)
        assert _rule_g1(f"x{bad}y\n", draft_at, TEXTS_AT), repr(bad)
    assert uncarriable("line one\nline two") == []
    good = _record(_form("all_adopt"), draft_at)
    planted = _replace_once(good, " Each selection", "\u2029 Each selection")
    problems = record_problems(planted, draft_at, TEXTS_AT)
    assert problems and all(problem.startswith("G1:") for problem in problems), problems


def test_an_unknown_answer_type_and_a_marker_word_are_refused_before_building() -> None:
    json_text, md_text = _draft_at()(D_COMMIT)
    answers = _form("all_adopt")
    answers["asked"][0]["answer_type"] = "bogus"
    with pytest.raises(RecordRefused, match="answer_type 'bogus'"):
        build_record(answers, json_text, md_text, D_COMMIT, CURRENT_TEXTS)
    for marker in MARKERS:
        for field in ("selected", "notes"):
            answers = _form("all_adopt")
            answers["asked"][0][field] = "Keep it, " + marker.capitalize() + " noted"
            expected = f"{answers['asked'][0]['cluster']} {field} holds a marker word"
            with pytest.raises(RecordRefused, match=expected):
                build_record(answers, json_text, md_text, D_COMMIT, CURRENT_TEXTS)


def _unrendered() -> tuple[str, str]:
    json_text, md_text = _committed_texts()
    return json_text, md_text + "Appended after the rendering.\n"


def _point_at_unrendered(text: str) -> str:
    moved = text.replace(D_COMMIT, F_COMMIT)
    sha = _sha256(_unrendered()[1])
    return re.sub(r"(\*\*Rendering shown:\*\* .*? sha256 )[0-9a-f]{64}", r"\g<1>" + sha, moved)


def _plant_unknown_cluster(text: str) -> str:
    text = _replace_once(
        text,
        NOT_ASKED_HEADING + "\n\nNone.\n",
        NOT_ASKED_HEADING + "\n\n- C10 -- unruled (not asked)\n",
    )
    return _replace_once(text, UNRULED_PREFIX + "none", UNRULED_PREFIX + "C10")


BRANCH_PLANTS: Final[dict[str, tuple[str, str, Callable[[str], str]]]] = {
    "H1-relay": (
        "H1",
        "lacks the relay phrase",
        lambda text: _replace_once(text, RELAY_PHRASE, "relayed to the developer"),
    ),
    "H1-unmarked": (
        "H1",
        "does not say no option was marked",
        lambda text: _replace_once(text, UNMARKED_PHRASE, "the first was marked Recommended"),
    ),
    "D1-render-sha": (
        "D1",
        "the rendering sha256 differs",
        lambda text: re.sub(
            r"(\*\*Rendering shown:\*\* .*? sha256 )[0-9a-f]{64}", r"\g<1>" + "0" * 64, text
        ),
    ),
    "D1-version": (
        "D1",
        "draft_version differs",
        lambda text: re.sub(r"draft_version \S+\.", "draft_version 999.", text, count=1),
    ),
    "D1-render-equality": ("D1", "is not the rendering of the JSON", _point_at_unrendered),
    "Q1-heading": (
        "Q1",
        "C1 heading differs",
        lambda text: _replace_once(text, "\n## C1 -- ", "\n## C1 -- Renamed: "),
    ),
    "V1-unknown-cluster": ("V1", "unknown cluster C10", _plant_unknown_cluster),
    "N1-amendment-line": (
        "N1",
        "the amendment line differs",
        lambda text: _replace_once(text, AMENDED_PREFIX + "none", AMENDED_PREFIX + "C1"),
    ),
}


@pytest.mark.parametrize("branch", tuple(BRANCH_PLANTS))
def test_each_record_rule_branch_is_load_bearing(branch: str) -> None:
    code, fragment, plant = BRANCH_PLANTS[branch]
    draft_at = _draft_at({F_COMMIT: _unrendered()})
    good = _record(_form("all_adopt"), draft_at)
    assert record_problems(good, draft_at, TEXTS_AT) == []
    planted = plant(good)
    assert planted != good
    problems = record_problems(planted, draft_at, TEXTS_AT)
    assert problems and all(problem.startswith(code + ":") for problem in problems), problems
    assert any(fragment in problem for problem in problems), problems
    blinded = tuple(pair for pair in RECORD_RULES if pair[0] != code)
    assert record_problems(planted, draft_at, TEXTS_AT, rules=blinded) == []


# ---------------------------------------------------------------------------------------------
# Phase 76 plan 02: WR-07 (75-REVIEW.md), closed as ruled in 76-CHECKPOINT-WR07.md
# ---------------------------------------------------------------------------------------------


def test_a_typed_answer_equal_to_a_label_is_an_amendment() -> None:
    """WR-07: a genuinely typed answer whose text equals an offered label is recorded truthfully
    as `typed`, passes every rule, is an amendment, and rules no row."""
    draft_at = _draft_at()
    answers = _form("all_adopt")
    assert answers["asked"][0]["cluster"] == "C1"
    answers["asked"][0] = _entry("C1", "Adopt as drafted", typed=True)
    record = _record(answers, draft_at)
    assert _section_value(record, "C1", TYPE_PREFIX) == "typed"
    assert _section_value(record, "C1", STATUS_PREFIX) == STATUS_AMENDMENT
    assert record_problems(record, draft_at, TEXTS_AT) == []
    draft = json.loads(draft_at(D_COMMIT)[0])
    ruled, unruled = ruled_rows_in_order(draft, [record], draft_at)
    assert unruled == _ids(draft, ("C1",))
    assert not set(ruled) & set(_ids(draft, ("C1",)))
    assert derive_status("C1", "Adopt as drafted", None, answer_type="typed") == STATUS_AMENDMENT
    assert derive_status("C1", "Adopt as drafted", None, answer_type="option") == STATUS_ADOPTED
    assert derive_status("C1", UNRULED_LABEL, None, answer_type="typed") == STATUS_AMENDMENT
