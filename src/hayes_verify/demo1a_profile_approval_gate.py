"""PROFILE-02: the Phase 23 approval gate. Only a profile the developer's recorded selections
approve, verbatim, is consumable.

**What the Phase 21 gate leaves open.** The Phase 21 gate's `profile_consumption_refusal` proves
that *a* ruling was recorded, in recorded history, at the cited commit. It never reads what
the ruling says (accepted row T-21-18) and it never checks the EMS pin. An all-"Reject" record, or
a profile pinned to another EMS commit, passes it. `tests/test_demo1a_profile_approval_gate.py`
reproduces both gaps against the unchanged Phase 21 gate.

**What this module adds (T-21-18 closed, T-21-98 strengthened).** `approved_profile_refusal` calls
the Phase 21 gate first and returns its code unchanged. It then refuses, first match wins, in
`APPROVAL_GATE_REFUSAL_CODES` order: a pin other than the confirmed EMS pin; a ruling record at a
path other than the Phase 23 record's; a ruling record cited at any commit but
`PROFILE_RULING_RECORD_COMMIT`; a `profile_id` other than `PROFILE_ID`; any of the seven
profile-content items whose verbatim selected option is not a pinned approving option, or which is
unruled; an `approval.approved_on` other than the date the record's own M2 provenance line
carries; controls whose digest is not the digest the M2 question carried for the selected rule; a
version other than the ruled Hayes-local `1.0.0`; root classes other than the ruled projection (the
sorted classes the controls use, each in the six-token vocabulary). It never interprets ruling
prose: it matches pinned verbatim labels, a pinned digest line and one mechanically-read date only,
and a free-text `Other` approves nothing.

**The record's commit, pinned as well as its path (CR-01 of `23-REVIEW.md`; plan 23-09).** Until
plan 23-09 the gate proved only that the cited record was at the Phase 23 record's **path**, and
read what it said at whatever commit the profile itself named. The M2 question line in that record
is the only source of the ruled controls digest, so an ordinary commit on the trusted branch
editing the record, together with a profile citing that new commit and carrying the matching
controls, was consumed. `_record_commit_is_the_ruled_commit` closes that: the cited commit must be
`PROFILE_RULING_RECORD_COMMIT`, the commit the developer's selections were recorded in, and any
other is refused `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT`. The record's **blob** is
deliberately not pinned as well: a commit id already determines the blob at a path, so a second
constant would add nothing against an actor who cannot rewrite history, and rewriting this
repository's history is outside the threat model -- the accepted row T-23-84 of `23-09-PLAN.md`
carries that rationale, and the commit pin fails closed under a rewrite rather than open.

**The document's own identity and the date it claims (WR-01 of `23-REVIEW.md`; plan 23-11).**
Until plan 23-11 the gate bound the controls, the classes, the versions, the pin, the record path
and the record commit -- but not the profile's own **identity**, and not the governance date it
claimed. `PROFILE_ID` was declared here and referenced only by `approved_profile_from_candidate`,
never by a predicate the gate called, so two documents carrying different `profile_id` values and
the same ruled controls were both consumable and a later phase keying on the id could be handed
either; and `approval.approved_on` was free text within the schema's date shape, including a date
before the ruling commit. `_profile_id_as_ruled` refuses any other identity
`PROFILE_ID_NOT_AS_RULED`. `_approved_on_as_ruled` refuses any date but the one
`approved_on_from_record` reads from M2's own provenance line in the record at the pinned commit,
`PROFILE_APPROVED_ON_NOT_AS_RULED`; a date that cannot be read that way is a refusal and never a
default, so no agent ever supplies, normalises or interprets the developer's date.

**A stated limit: `load_approved_profile` reads the working tree.** D23-03 and D23-04 bind every
other Phase 23 read to a committed object; this one does not. `load_approved_profile` reads
`APPROVED_PROFILE_PATH` from the filesystem under `repository_root`, so in a dirty worktree the
bytes it hands `require_approved_profile` need not be the bytes at any commit. This is recorded
as a limit, not as a reassurance. What bounds it is that every field the gate cares about is
pinned to something outside the document: the controls to the digest M2's question carries
(`_digest_as_ruled`), the identity to `PROFILE_ID` (`_profile_id_as_ruled`), the date to the
record's provenance line (`_approved_on_as_ruled`), the versions to the ruled Hayes-local fill
(`_version_fill_as_ruled`) and the root classes to the projection of the controls'
(`_source_classes_as_ruled`). An uncommitted edit to any of them is therefore refused rather than
consumed. `::test_load_approved_profile_refuses_an_absent_or_non_strict_document` is the item
that exercises the loader, over a `tmp_path` root with no repository; changing the loader to read
a committed object would change what that item exercises, and is out of scope here.

**One declared order, enforced (IN-01 of `23-REVIEW.md`; plan 23-11).**
`APPROVAL_GATE_REFUSAL_CODES` was a second literal that nothing in this module read: no code
derived the `if` chain from it, so the declared order and the enforced order could drift, and a
code could be declared there and wired nowhere. `_APPROVAL_CHECKS` is now the single declaration
-- `(code, predicate name)` in the enforced order -- `approved_profile_refusal` walks it, and
`APPROVAL_GATE_REFUSAL_CODES` is derived from it beneath the two loader codes. The two therefore
cannot drift. In `tests/test_demo1a_profile_approval_gate.py`,
`::test_the_declared_refusal_order_is_the_enforced_order` proves the derivation and the
first-match-wins order; `::test_the_derived_chain_is_load_bearing` rebinds `_APPROVAL_CHECKS` to
the same pairs in a different order and observes a doubly-wrong profile report the other code,
which is what proves the tuple is read at call time rather than closed over -- the same property
every `*_is_load_bearing` leg in that file depends on.

**Branch, projection and loader.** `profile_branch` derives `CANDIDATE_EMPTY`, `PROFILE_APPROVED`
or `PROFILE_NOT_APPROVED` mechanically from a record's text. `approved_profile_from_candidate`
projects a ruled rule's candidate controls into a profile whose controls digest equals the
candidate's, and raises for an empty or unknown rule rather than padding (D23-09, D23-10).
`load_approved_profile` reads `APPROVED_PROFILE_PATH` strictly and passes it through
`require_approved_profile`, so a loaded document is returned only once the gate consumes it.

**The authority-absent fallback (D23-22, PROFILE-04; plan 23-05).** `outcome_when_authority_absent`
is the one place an absent authority becomes an outcome. For each of the fourteen
`AUTHORITY_ABSENT_REASONS` (the resolver's `RESOLUTION_CODES` less its two resolving codes, derived
at import) it returns the profiled control's own `when_authority_absent`, which must be a member of
`UNRESOLVED_FALLBACK_OUTCOMES` (read from the C2 defs schema's `unresolved_fallback_outcome`, never
retyped). For the two `AUTHORITY_PRESENT_REASONS` it returns `None`: the fallback does not decide
and a later evaluator does. An unknown reason, a missing value or a value outside the subset
raises; no value is chosen, improved or defaulted (D23-14).

**D23-16 as revised in 23-04-PLAN.md (orchestrator decision 2; an agent decision, not a developer
ruling).** D23-16 as written bound only the membership item. The revision binds every checkpoint
item whose content lands in the profile, all seven of `RULING_ITEM_IDS`. It strengthens the gate
and removes nothing from it. An "approving" option means only "a profile may be built from this
content"; it is not a recommendation, and every option is the developer's to choose.

**D23-17.** The Phase 21 schema, defs and gate are C2-approved and byte-unchanged. This module
composes the gate; every new refusal code lives here.

**The ruling-record grammar (pinned in 23-04-PLAN.md).**
- Item section: a line `## <Id> \\u2014 <title>` (an em dash), running to the next line that
  begins `## `. A missing section, or an id whose heading appears more than once, reads unruled.
- Question: exactly one line in the section, outside the ruling body, beginning
  `**Question as asked:** `.
- Ruling body: after the line matching the Phase 21 `RULING_SECTION_HEADING_PATTERN`, to the next
  heading of any level. The selection is the one line matching `_SELECTION_PATTERN`; zero or
  several such lines, more than one ruling heading in the section, or the `NOT YET RULED`
  sentinel in the body, read unruled.

**Git access.** Only through the Phase 21 gate's `blob_at_commit` and
`hayes_verify.demo1a_git_reader.read_blob_bytes`. No path string this module builds is passed to
git.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_approval_gate.py
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final

from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_conditions as conditions
from hayes_verify import demo1a_profile_consumption_gate as phase21_gate

PHASE_TWENTY_THREE_RULING_RECORD_PATH: Final[str] = (
    ".planning/phases/23-supported-control-profile-its-approval-gate/"
    "23-CHECKPOINT-PROFILE-REVIEW.md"
)
# The commit in which the developer's seven verbatim selections were recorded: the ruling record
# was committed alone there, and it is the newest of the exactly two commits over the record's
# path. Measured with git, never typed from memory, and re-measured at plan 23-09.
# `tests/test_demo1a_profile_ancestry.py` proves it the first ruled version of the record -- every
# item ruled here, none ruled at its parent, nothing else touched by the commit, and the record's
# blob unchanged since -- in
# `::test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record`. That file
# binds this same constant rather than declaring a second literal, so one pin serves the module
# and the test tree.
PROFILE_RULING_RECORD_COMMIT: Final[str] = "3c8e899f0cc489028e50396e6c0dd38f7355289a"
APPROVED_PROFILE_PATH: Final[str] = "docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json"
PROFILE_ID: Final[str] = "PROFILE-demo1a-supported-controls"
HAYES_PROFILE_LOCAL_VERSION: Final[str] = "1.0.0"

# The seven checkpoint items, in the order plan 23-07 asks them (23-04-PLAN.md's table, verbatim).
RULING_ITEM_IDS: Final[tuple[str, ...]] = ("O6", "M1", "M2", "V1", "E1", "F1", "B1")
RULING_ITEM_TITLES: Final[dict[str, str]] = {
    "O6": "Condition 6 ownership by the Phase 27 target gate",
    "M1": "Membership rule kind",
    "M2": "Non-empty membership rule and candidate set",
    "V1": "control_version and profile_version fill",
    "E1": "Evidence-source class vocabulary",
    "F1": "when_authority_absent and human_review_triggers",
    "B1": "Collector and evaluator binding ids",
}
OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "O6": ("Accept: Phase 27 owns it", "Reject: it excludes"),
    "M1": ("A non-empty rule", "R0: empty", "R4: empty"),
    "M2": ("R1: 21 controls", "R2: 17 controls", "R2P: 15 controls", "R3: 66 controls"),
    "V1": ("Hayes-local 1.0.0", "No profile until EMS"),
    "E1": ("Approve", "Reject", "Amend"),
    "F1": ("Approve", "Reject", "Amend"),
    "B1": ("Approve", "Reject", "Amend"),
}
APPROVING_OPTIONS: Final[dict[str, frozenset[str]]] = {
    "O6": frozenset({"Accept: Phase 27 owns it"}),
    "M1": frozenset({"A non-empty rule"}),
    "M2": frozenset(OFFERED_OPTIONS["M2"]),
    "V1": frozenset({"Hayes-local 1.0.0"}),
    "E1": frozenset({"Approve"}),
    "F1": frozenset({"Approve"}),
    "B1": frozenset({"Approve"}),
}
# Selections under which no rule admits a control (condition 6 is NOT_DEMONSTRATED for all 80).
EMPTY_CANDIDATE_OPTIONS: Final[dict[str, frozenset[str]]] = {
    "O6": frozenset({"Reject: it excludes"}),
    "M1": frozenset({"R0: empty", "R4: empty"}),
}
# The selected rule is the M2 label's text before the colon.
RULE_BY_M2_OPTION: Final[dict[str, str]] = {
    label: label.split(":", 1)[0] for label in OFFERED_OPTIONS["M2"]
}

PROFILE_DOCUMENT_ABSENT: Final[str] = "PROFILE_DOCUMENT_ABSENT"
PROFILE_DOCUMENT_UNREADABLE: Final[str] = "PROFILE_DOCUMENT_UNREADABLE"
PROFILE_EMS_PIN_NOT_CONFIRMED: Final[str] = "PROFILE_EMS_PIN_NOT_CONFIRMED"
PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE: Final[str] = (
    "PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE"
)
PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT: Final[str] = (
    "PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT"
)
PROFILE_ID_NOT_AS_RULED: Final[str] = "PROFILE_ID_NOT_AS_RULED"
PROFILE_RULED_OPTION_NOT_APPROVING: Final[str] = "PROFILE_RULED_OPTION_NOT_APPROVING"
PROFILE_APPROVED_ON_NOT_AS_RULED: Final[str] = "PROFILE_APPROVED_ON_NOT_AS_RULED"
PROFILE_CONTROLS_DIGEST_NOT_AS_RULED: Final[str] = "PROFILE_CONTROLS_DIGEST_NOT_AS_RULED"
PROFILE_VERSION_FILL_NOT_AS_RULED: Final[str] = "PROFILE_VERSION_FILL_NOT_AS_RULED"
PROFILE_SOURCE_CLASSES_NOT_AS_RULED: Final[str] = "PROFILE_SOURCE_CLASSES_NOT_AS_RULED"

# The refusal chain, declared exactly once: `(code, predicate name)` in the enforced order --
# the pin, the record path, the record commit, the profile id, the ruled options, the approval
# date, the controls digest, the version fill, the source classes. First match wins.
#
# `approved_profile_refusal` walks this tuple and resolves each predicate **by name, in the
# module's own namespace, at call time**, so a rebinding of a predicate -- or of this tuple --
# is observed (override 30). Every predicate is called with the same two arguments, the profile
# and the ruling record's text at the cited commit; the ones that do not need the text take it
# and ignore it. That uniform call shape is a deliberate choice: the alternative is branching on
# each predicate's arity inside the chain, which would make the chain itself the thing a reader
# has to verify.
#
# The two codes plan 23-11 adds sit where they do for a stated reason (WR-01). The identity check
# comes immediately after the record-commit check, because a document's own identity is more
# fundamental than the content of the ruling it cites: which document this is settles before what
# it claims. The date check comes immediately after the ruled-option check, because the date is
# read from the same record text the option check has just proved approving, and reporting a date
# disagreement over a record whose selections are not approving would name the lesser fault.
_APPROVAL_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (PROFILE_EMS_PIN_NOT_CONFIRMED, "_pin_confirmed"),
    (PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE, "_record_path_is_phase_twenty_three"),
    (PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT, "_record_commit_is_the_ruled_commit"),
    (PROFILE_ID_NOT_AS_RULED, "_profile_id_as_ruled"),
    (PROFILE_RULED_OPTION_NOT_APPROVING, "_ruled_options_all_approving"),
    (PROFILE_APPROVED_ON_NOT_AS_RULED, "_approved_on_as_ruled"),
    (PROFILE_CONTROLS_DIGEST_NOT_AS_RULED, "_digest_as_ruled"),
    (PROFILE_VERSION_FILL_NOT_AS_RULED, "_version_fill_as_ruled"),
    (PROFILE_SOURCE_CLASSES_NOT_AS_RULED, "_source_classes_as_ruled"),
)

# The two document codes are the **loader's own**: `load_approved_profile` raises them before the
# gate ever runs, no chain predicate can produce them, and they are therefore not in
# `_APPROVAL_CHECKS`. They are declared first because the loader runs first.
_LOADER_REFUSAL_CODES: Final[tuple[str, ...]] = (
    PROFILE_DOCUMENT_ABSENT,
    PROFILE_DOCUMENT_UNREADABLE,
)

# Derived, never hand-written (IN-01 of `23-REVIEW.md`). Until plan 23-11 this tuple was a second
# literal that nothing read, so the declared order and the enforced order could drift and a code
# could be declared here and wired nowhere. It is now the loader's two codes followed by the
# chain's, in the chain's order, so the declared order **is** the enforced order by construction.
# In `tests/test_demo1a_profile_approval_gate.py`,
# `::test_the_declared_refusal_order_is_the_enforced_order` proves it, and
# `::test_the_derived_chain_is_load_bearing` proves the derivation is not cosmetic.
# The eight Phase 21 codes precede all of these -- `approved_profile_refusal` returns any of them
# unchanged before any code here -- and are deliberately not restated.
APPROVAL_GATE_REFUSAL_CODES: Final[tuple[str, ...]] = _LOADER_REFUSAL_CODES + tuple(
    code for code, _predicate in _APPROVAL_CHECKS
)

# The three branches `profile_branch` derives (D23-09).
CANDIDATE_EMPTY: Final[str] = "CANDIDATE_EMPTY"
PROFILE_APPROVED: Final[str] = "PROFILE_APPROVED"
PROFILE_NOT_APPROVED: Final[str] = "PROFILE_NOT_APPROVED"

# Each declared capability control paired with the test that gates it, checked by `ast` against
# the real top-level `def`s of `tests/test_demo1a_profile_approval_gate.py`:
# `::test_every_declared_capability_control_names_a_gate_that_exists`.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    ("ruled_options", "test_the_ruled_option_parser_reads_exactly_the_verbatim_selection"),
    ("APPROVING_OPTIONS", "test_the_option_check_is_load_bearing"),
    ("PHASE_TWENTY_THREE_RULING_RECORD_PATH", "test_the_record_path_check_is_load_bearing"),
    ("PROFILE_RULING_RECORD_COMMIT", "test_the_ruling_commit_check_is_load_bearing"),
    ("ruled_rule_digests", "test_the_digest_check_is_load_bearing"),
    ("HAYES_PROFILE_LOCAL_VERSION", "test_the_version_fill_check_is_load_bearing"),
    ("approved_profile_refusal", "test_the_refusal_precedence_is_first_match_wins"),
    ("profile_branch", "test_profile_branch_is_mechanical"),
    (
        "approved_profile_from_candidate",
        "test_the_approved_profile_projection_is_schema_valid_and_digest_equal",
    ),
    (
        "_candidate_pin_confirmed",
        "test_the_candidate_pin_precondition_is_load_bearing",
    ),
    (
        "load_approved_profile",
        "test_load_approved_profile_refuses_an_absent_or_non_strict_document",
    ),
    ("outcome_when_authority_absent", "test_the_fallback_subset_check_is_load_bearing"),
    (
        "AUTHORITY_ABSENT_REASONS",
        "test_the_fallback_reasons_and_outcomes_are_derived_not_retyped",
    ),
    ("PROFILE_ID", "test_the_profile_id_check_is_load_bearing"),
    ("approved_on_from_record", "test_the_approved_on_check_is_load_bearing"),
    ("_APPROVAL_CHECKS", "test_the_derived_chain_is_load_bearing"),
)

# The authority-present reasons: the resolver's two resolving codes. For these the fallback does
# not decide (D23-22).
AUTHORITY_PRESENT_REASONS: Final[tuple[str, ...]] = (
    resolution.RESOLVED_NOT_APPLICABLE,
    resolution.RESOLVED_APPLICABLE,
)
# The authority-absent reasons: every other resolver code, in the resolver's order (fourteen).
AUTHORITY_ABSENT_REASONS: Final[tuple[str, ...]] = tuple(
    code for code in resolution.RESOLUTION_CODES if code not in AUTHORITY_PRESENT_REASONS
)
# The C2 subset a profiled control's `when_authority_absent` may hold, read from the defs schema's
# `unresolved_fallback_outcome` (the `allOf` member carrying the restricting enum).
UNRESOLVED_FALLBACK_OUTCOMES: Final[tuple[str, ...]] = tuple(
    next(
        part["enum"]
        for part in contracts.load_schema(contracts.CONTRACT_DEFS_SCHEMA_NAME)["$defs"][
            "unresolved_fallback_outcome"
        ]["allOf"]
        if "enum" in part
    )
)

_PROFILE_SCHEMA_VERSION: Final[str] = "1.0.0"
_PROFILE_KIND: Final[str] = "DEMO1A_SUPPORTED_CONTROL_PROFILE"
_DEVELOPER_RULING_RECORD: Final[str] = "DEVELOPER_RULING_RECORD"
_DIGEST_ITEM: Final[str] = "M2"
# The six evidence-source class tokens (D23-12).
_SOURCE_CLASS_VOCABULARY: Final[frozenset[str]] = frozenset(
    conditions.EVIDENCE_SOURCE_CLASS_BY_EMS_TEXT.values()
)
_M2_DIGEST_RE: Final[re.Pattern[str]] = re.compile(r"\b(R1|R2P|R2|R3) sha256:([0-9a-f]{64})\b")

_ITEM_HEADING_RE: Final[re.Pattern[str]] = re.compile(
    "^## (" + "|".join(re.escape(item) for item in RULING_ITEM_IDS) + ") \u2014 .+$"
)
_SECTION_END_PREFIX: Final[str] = "## "
_QUESTION_PREFIX: Final[str] = "**Question as asked:** "
_SELECTION_PATTERN: Final[str] = r'^\*\*Option selected \(verbatim\):\*\* "(.*)"$'
_SELECTION_RE: Final[re.Pattern[str]] = re.compile(_SELECTION_PATTERN)
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(
    phase21_gate.RULING_SECTION_HEADING_PATTERN
)
_ANY_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{1,6} ")

# The provenance grammar the approval date is read through (plan 23-11).
#
# The item is `_DIGEST_ITEM`: M2 is the item whose verbatim selection names the membership rule
# the profile is projected from, so its provenance line is the one that dates the ruling the
# profile embodies. One name, derived, never a second literal.
_PROVENANCE_ITEM: Final[str] = _DIGEST_ITEM
_PROVENANCE_PREFIX: Final[str] = "**Provenance:** "
# 23-08-PLAN.md pinned the date as `on (<date>);` -- a semicolon immediately after it. The
# committed record reads `... asked and answered on 2026-09-19 through ...`, so that pattern
# matches nothing at all. Measurement wins (23-01-PLAN.md override 13): the date is read at a
# word boundary after the word `on`, and the developer's record is not reworded to suit a regular
# expression. `23-RED-OBSERVATIONS.md`'s "Disclosed substitution" section records the same.
_PROVENANCE_DATE_RE: Final[re.Pattern[str]] = re.compile(r"\bon ([0-9]{4}-[0-9]{2}-[0-9]{2})\b")


class ProfileApprovalPreconditionError(ValueError):
    """A caller argument the projection cannot honour: a rule outside R1, R2, R2P and R3, a rule
    with no member, or a record that is not a candidate record (D23-09: never padded)."""


class AuthorityReasonUnknownError(ValueError):
    """A reason that is neither an authority-absent nor an authority-present resolver code."""


class ProfileApprovalRefusedError(ValueError):
    """Raised when the Phase 23 gate refuses a profile; carries `code` and `detail`."""

    def __init__(self, code: str, *, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


# ---------------------------------------------------------------------------------------------
# The record parser (pure)
# ---------------------------------------------------------------------------------------------


def _lines(text: str) -> list[str]:
    return text.replace("\r\n", "\n").replace("\r", "\n").split("\n")


def _item_sections(text: str) -> dict[str, list[str] | None]:
    """Each item's section lines (after its heading, up to the next `## ` line), or `None` when
    its heading is absent or appears more than once."""
    lines = _lines(text)
    starts: dict[str, list[int]] = {item: [] for item in RULING_ITEM_IDS}
    for index, line in enumerate(lines):
        match = _ITEM_HEADING_RE.match(line)
        if match:
            starts[match.group(1)].append(index)
    sections: dict[str, list[str] | None] = {}
    for item in RULING_ITEM_IDS:
        if len(starts[item]) != 1:
            sections[item] = None
            continue
        start = starts[item][0]
        end = next(
            (
                index
                for index in range(start + 1, len(lines))
                if lines[index].startswith(_SECTION_END_PREFIX)
            ),
            len(lines),
        )
        sections[item] = lines[start + 1 : end]
    return sections


def _ruling_spans(section: list[str]) -> list[tuple[int, int]]:
    """`(heading, end)` for each ruling heading in `section`: the body is `heading + 1 .. end`."""
    spans: list[tuple[int, int]] = []
    for index, line in enumerate(section):
        if _RULING_HEADING_RE.match(line):
            end = next(
                (
                    later
                    for later in range(index + 1, len(section))
                    if _ANY_HEADING_RE.match(section[later])
                ),
                len(section),
            )
            spans.append((index, end))
    return spans


def _selection(section: list[str] | None) -> str | None:
    if section is None:
        return None
    spans = _ruling_spans(section)
    if len(spans) != 1:
        return None
    heading, end = spans[0]
    body = section[heading + 1 : end]
    if any(phase21_gate.NOT_YET_RULED_SENTINEL in line for line in body):
        return None
    matches = [match for line in body if (match := _SELECTION_RE.match(line))]
    if len(matches) != 1:
        return None
    return matches[0].group(1)


def ruled_options(text: str) -> dict[str, str | None]:
    """Each item's verbatim selected label, or `None` when the item reads unruled."""
    sections = _item_sections(text)
    return {item: _selection(sections[item]) for item in RULING_ITEM_IDS}


def question_as_asked(text: str, item: str) -> str | None:
    """The text after `**Question as asked:** ` on the one such line in `item`'s section outside
    its ruling bodies, or `None` when there is not exactly one."""
    section = _item_sections(text).get(item)
    if section is None:
        return None
    inside = {
        index for heading, end in _ruling_spans(section) for index in range(heading, end)
    }
    questions = [
        line
        for index, line in enumerate(section)
        if index not in inside and line.startswith(_QUESTION_PREFIX)
    ]
    if len(questions) != 1:
        return None
    return questions[0][len(_QUESTION_PREFIX) :]


def ruled_rule_digests(text: str) -> dict[str, str]:
    """Each rule's digest in M2's question line (`<rule> sha256:<64 hex>`). A rule matched more
    than once yields no digest; no question line yields `{}`."""
    question = question_as_asked(text, _DIGEST_ITEM)
    if question is None:
        return {}
    found = _M2_DIGEST_RE.findall(question)
    counts: dict[str, int] = {}
    for rule, _digest in found:
        counts[rule] = counts.get(rule, 0) + 1
    return {rule: digest for rule, digest in found if counts[rule] == 1}


def approved_on_from_record(text: str) -> str | None:
    """The approval date the ruling record itself carries, or `None`.

    Pure. The date is the one `_PROVENANCE_DATE_RE` finds in the one line of `_PROVENANCE_ITEM`'s
    ruling body beginning `_PROVENANCE_PREFIX`, read through this module's own `_item_sections`
    and `_ruling_spans` -- the same walk every other reading of the record uses, so there is one
    parser of the developer's record and not two.

    `None` when that item's section is absent or duplicated, when it carries other than exactly
    one ruling heading, when its ruling body carries other than exactly one provenance line, or
    when that line carries other than exactly one date. Nothing is defaulted, normalised or
    supplied from outside the record: an unreadable date is a refusal, never today's date."""
    section = _item_sections(text).get(_PROVENANCE_ITEM)
    if section is None:
        return None
    spans = _ruling_spans(section)
    if len(spans) != 1:
        return None
    heading, end = spans[0]
    provenance = [
        line for line in section[heading + 1 : end] if line.startswith(_PROVENANCE_PREFIX)
    ]
    if len(provenance) != 1:
        return None
    found = _PROVENANCE_DATE_RE.findall(provenance[0])
    return found[0] if len(found) == 1 else None


# ---------------------------------------------------------------------------------------------
# The chain predicates, each looked up at call time so a rebinding is observed (override 30)
#
# Every one takes `(profile, text)` -- the profile and the ruling record's text at the cited
# commit -- because `_APPROVAL_CHECKS` gives the chain one uniform call shape. The ones that do
# not need the record take `_text` and ignore it. `_option_approving` and `_fallback_value_allowed`
# are not chain predicates and keep their own signatures.
# ---------------------------------------------------------------------------------------------


def _pin_confirmed(profile: dict, _text: str) -> bool:
    return profile["ems_pin"]["ems_commit"] == resolution.CONFIRMED_EMS_PIN


def _record_path_is_phase_twenty_three(profile: dict, _text: str) -> bool:
    return profile["approval"]["ruling_record"]["path"] == PHASE_TWENTY_THREE_RULING_RECORD_PATH


def _record_commit_is_the_ruled_commit(profile: dict, _text: str) -> bool:
    """The cited ruling commit is the one the developer's selections were recorded in.

    The constant is read through the module's own global at call time, never captured in a default
    argument, so a rebinding of either this predicate or `PROFILE_RULING_RECORD_COMMIT` is
    observed (override 30)."""
    return profile["approval"]["ruling_record"]["commit"] == PROFILE_RULING_RECORD_COMMIT


def _profile_id_as_ruled(profile: dict, _text: str) -> bool:
    """The document's own identity is the one the ruled profile carries.

    `PROFILE_ID` is read through the module's own global at call time, so a rebinding of either
    this predicate or the constant is observed (override 30)."""
    return profile["profile_id"] == PROFILE_ID


def _option_approving(item: str, label: str | None) -> bool:
    return label is not None and label in APPROVING_OPTIONS[item]


def _ruled_options_all_approving(_profile: dict, text: str) -> bool:
    """Every one of the seven items selects a pinned approving option, or is unruled and does not.

    `ruled_options` and `_option_approving` are resolved on the module at call time, so
    `::test_the_option_check_is_load_bearing`'s rebinding of `_option_approving` is observed
    through this predicate exactly as it was through the hand-written chain."""
    options = ruled_options(text)
    return all(_option_approving(item, options[item]) for item in RULING_ITEM_IDS)


def _approved_on_as_ruled(profile: dict, text: str) -> bool:
    """The date the profile claims is the date the record's own M2 provenance line carries.

    A record whose date cannot be read refuses: `approved_on_from_record` returning `None` is
    never treated as "no opinion". The reader is resolved on the module at call time."""
    ruled = approved_on_from_record(text)
    return ruled is not None and profile["approval"]["approved_on"] == ruled


def _digest_as_ruled(profile: dict, text: str) -> bool:
    """The profile's controls digest equals the digest M2's question carried for the rule M2
    selected."""
    rule = RULE_BY_M2_OPTION.get(ruled_options(text)[_DIGEST_ITEM] or "")
    if rule is None:
        return False
    ruled = ruled_rule_digests(text).get(rule)
    return ruled is not None and ruled == conditions.profile_controls_digest(profile["controls"])


def _version_fill_as_ruled(profile: dict, _text: str) -> bool:
    """`profile_version` and every `control_version` are the ruled Hayes-local fill."""
    return profile["profile_version"] == HAYES_PROFILE_LOCAL_VERSION and all(
        control["control_version"] == HAYES_PROFILE_LOCAL_VERSION for control in profile["controls"]
    )


def _source_classes_as_ruled(profile: dict, _text: str) -> bool:
    """Root classes are exactly the sorted classes the controls use, all in the vocabulary."""
    used = sorted(
        {token for control in profile["controls"] for token in control["evidence_source_classes"]}
    )
    return profile["evidence_source_classes"] == used and set(used) <= _SOURCE_CLASS_VOCABULARY


def _ruling_record_text(profile: dict, *, repository_root: Path) -> str:
    """The cited record's text at the cited commit; `""` (every item unruled) when it cannot be
    read, which the Phase 21 gate has already excluded."""
    record = profile["approval"]["ruling_record"]
    blob = phase21_gate.blob_at_commit(
        record["commit"], record["path"], repository_root=repository_root
    )
    if blob is None:
        return ""
    try:
        return reader.read_blob_bytes(blob, repository_root=repository_root).decode("utf-8")
    except UnicodeDecodeError:
        return ""


# ---------------------------------------------------------------------------------------------
# The gate
# ---------------------------------------------------------------------------------------------


def approved_profile_refusal(
    profile: dict, *, repository_root: Path, reachable_from: str
) -> str | None:
    """The refusal code for `profile`, or `None` when the Phase 23 gate consumes it.

    The Phase 21 gate runs first and its code is returned unchanged. `reachable_from` is required
    and keyword-only, with no default, for the reason it is on the Phase 21 gate.

    The record's text is read once, and the chain is `_APPROVAL_CHECKS` walked in order: the
    tuple and each predicate are read out of this module's own namespace **at call time**, so a
    rebinding of either is observed and the declared code order cannot drift from the enforced
    one (IN-01)."""
    refusal = phase21_gate.profile_consumption_refusal(
        profile, repository_root=repository_root, reachable_from=reachable_from
    )
    if refusal is not None:
        return refusal
    text = _ruling_record_text(profile, repository_root=repository_root)
    namespace = globals()
    for code, predicate in _APPROVAL_CHECKS:
        if not namespace[predicate](profile, text):
            return code
    return None


def require_approved_profile(profile: dict, *, repository_root: Path, reachable_from: str) -> dict:
    """`profile` unchanged when `approved_profile_refusal` consumes it; otherwise raise
    `ProfileApprovalRefusedError` carrying the exact code."""
    refusal = approved_profile_refusal(
        profile, repository_root=repository_root, reachable_from=reachable_from
    )
    if refusal is not None:
        profile_id = profile.get("profile_id") if isinstance(profile, dict) else None
        raise ProfileApprovalRefusedError(refusal, detail=f"profile_id={profile_id!r}")
    return profile


def load_approved_profile(*, repository_root: Path, reachable_from: str) -> dict:
    """Read `APPROVED_PROFILE_PATH` under `repository_root` strictly and return it through
    `require_approved_profile`. An absent file raises `PROFILE_DOCUMENT_ABSENT`; bytes that do not
    parse as strict UTF-8 JSON (a repeated member, a non-standard constant) raise
    `PROFILE_DOCUMENT_UNREADABLE`."""
    path = Path(repository_root) / APPROVED_PROFILE_PATH
    if not path.is_file():
        raise ProfileApprovalRefusedError(PROFILE_DOCUMENT_ABSENT, detail=APPROVED_PROFILE_PATH)
    try:
        profile = conditions.load_json_strictly(path.read_bytes())
    except (OSError, ValueError, RecursionError) as exc:
        raise ProfileApprovalRefusedError(
            PROFILE_DOCUMENT_UNREADABLE, detail=APPROVED_PROFILE_PATH
        ) from exc
    return require_approved_profile(
        profile, repository_root=repository_root, reachable_from=reachable_from
    )


# ---------------------------------------------------------------------------------------------
# The branch and the projection (pure)
# ---------------------------------------------------------------------------------------------


def profile_branch(text: str) -> str:
    """`CANDIDATE_EMPTY` when O6 or M1 selects an empty-candidate option; otherwise
    `PROFILE_APPROVED` when every item selects an approving option and the Phase 21
    `ruling_record_problems` is `[]`; otherwise `PROFILE_NOT_APPROVED`."""
    options = ruled_options(text)
    for item, empties in EMPTY_CANDIDATE_OPTIONS.items():
        if options[item] in empties:
            return CANDIDATE_EMPTY
    if all(
        _option_approving(item, options[item]) for item in RULING_ITEM_IDS
    ) and not phase21_gate.ruling_record_problems(text):
        return PROFILE_APPROVED
    return PROFILE_NOT_APPROVED


def _candidate_pin_confirmed(candidate: dict) -> bool:
    """The candidate's `ems_commit` is the developer-confirmed EMS pin (D23-01).

    Looked up on the module at call time, so
    `::test_the_candidate_pin_precondition_is_load_bearing` observes its own rebinding. The pin is
    imported from `demo1a_applicability_resolution`, never retyped here."""
    return candidate.get("ems_commit") == resolution.CONFIRMED_EMS_PIN


def approved_profile_from_candidate(
    candidate: dict, *, rule: str, ruling_record_commit: str, approved_on: str
) -> dict:
    """The profile a ruling selecting `rule` approves, projected from the candidate record.

    Raises `ProfileApprovalPreconditionError`, and never a bare `KeyError`, in the order the
    guards run (WR-02): for a record that is not a candidate record; for a rule outside R1, R2,
    R2P and R3; for a candidate carrying no `ems_commit`, or one pinned anywhere but
    `resolution.CONFIRMED_EMS_PIN` -- refused before anything is built, which is D23-01's stated
    discipline; for a candidate carrying no `rules` mapping, or no entry for the named rule; for
    an entry whose `controls` is absent or is not a list; for a rule with no member (an empty
    candidate is reported, never padded, D23-09); and for an entry whose
    `evidence_source_classes` the projection copies is absent or is not a list."""
    if not isinstance(candidate, dict) or (
        candidate.get("record_kind") != conditions.CANDIDATE_RECORD_KIND
    ):
        raise ProfileApprovalPreconditionError("not a candidate record")
    if rule not in RULE_BY_M2_OPTION.values():
        raise ProfileApprovalPreconditionError(f"rule {rule!r} is not a non-empty membership rule")
    if "ems_commit" not in candidate:
        raise ProfileApprovalPreconditionError("the candidate carries no ems_commit")
    if not _candidate_pin_confirmed(candidate):
        raise ProfileApprovalPreconditionError(
            f"the candidate is pinned to {candidate['ems_commit']!r}, not the confirmed EMS pin"
        )
    rules = candidate.get("rules")
    if not isinstance(rules, dict):
        raise ProfileApprovalPreconditionError("the candidate carries no rules mapping")
    entry = rules.get(rule)
    if not isinstance(entry, dict):
        raise ProfileApprovalPreconditionError(f"the candidate carries no entry for rule {rule!r}")
    controls = entry.get("controls")
    if not isinstance(controls, list):
        raise ProfileApprovalPreconditionError(f"rule {rule!r} carries no controls list")
    if not controls:
        raise ProfileApprovalPreconditionError(f"rule {rule!r} admits no control")
    source_classes = entry.get("evidence_source_classes")
    if not isinstance(source_classes, list):
        raise ProfileApprovalPreconditionError(
            f"rule {rule!r} carries no evidence_source_classes list"
        )
    return {
        "schema_version": _PROFILE_SCHEMA_VERSION,
        "profile_kind": _PROFILE_KIND,
        "profile_id": PROFILE_ID,
        "profile_version": HAYES_PROFILE_LOCAL_VERSION,
        "ems_pin": {"ems_commit": candidate["ems_commit"]},
        "evidence_source_classes": list(source_classes),
        "controls": [
            {**control, "control_version": HAYES_PROFILE_LOCAL_VERSION} for control in controls
        ],
        "approval": {
            "approval_kind": _DEVELOPER_RULING_RECORD,
            "approved_on": approved_on,
            "ruling_record": {
                "path": PHASE_TWENTY_THREE_RULING_RECORD_PATH,
                "commit": ruling_record_commit,
            },
        },
    }


# ---------------------------------------------------------------------------------------------
# The authority-absent fallback (pure; D23-22)
# ---------------------------------------------------------------------------------------------


def _fallback_value_allowed(value: object) -> bool:
    """`value` is a member of the C2 fallback subset."""
    return isinstance(value, str) and value in UNRESOLVED_FALLBACK_OUTCOMES


def outcome_when_authority_absent(profiled_control: dict, reason: str) -> str | None:
    """The outcome for `profiled_control` when the resolver reports `reason`.

    For an authority-absent reason: the control's own `when_authority_absent`, unchanged. For an
    authority-present reason: `None` (the fallback does not decide). Raises
    `AuthorityReasonUnknownError` for any other reason, and `ProfileApprovalPreconditionError`
    for a control with no `when_authority_absent` or with a value outside the subset: nothing is
    chosen or defaulted. `_fallback_value_allowed` is looked up at call time."""
    if reason not in AUTHORITY_ABSENT_REASONS and reason not in AUTHORITY_PRESENT_REASONS:
        raise AuthorityReasonUnknownError(f"reason {reason!r} is not a resolver code")
    if not isinstance(profiled_control, dict) or "when_authority_absent" not in profiled_control:
        raise ProfileApprovalPreconditionError("the control carries no when_authority_absent")
    value = profiled_control["when_authority_absent"]
    if not _fallback_value_allowed(value):
        raise ProfileApprovalPreconditionError(
            f"when_authority_absent {value!r} is outside the fallback subset"
        )
    if reason in AUTHORITY_PRESENT_REASONS:
        return None
    return value
