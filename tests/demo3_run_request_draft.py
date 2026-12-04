"""Committed, re-runnable renderer for the draft Scope amendment (38-04, GATE-01 draft half).

Not a test file itself. It renders one draft CLAUDE.md Scope amendment from the run-authorization
request record, and it holds the helpers that prove the draft is not adopted. The draft authorizes
no run, holds no words of owner approval and is never written into CLAUDE.md. Every figure, path,
code and digest is read from the request record; none is typed here. This module imports nothing
that can reach a network and never contacts the target repository.

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import demo3_run_request_draft as d; d.write_draft_file()"
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Final

import demo3_run_request_builder as builder

REPO_ROOT: Final[Path] = builder.REPO_ROOT
DRAFT_RELATIVE_PATH: Final[str] = "docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md"
DRAFT_PATH: Final[Path] = REPO_ROOT / DRAFT_RELATIVE_PATH
SECTION: Final[str] = chr(0xA7)

NOT_ADOPTED_MARK: Final[str] = "AGENT DRAFT -- NOT ADOPTED"
DRAFT_BANNER: Final[str] = "**AGENT DRAFT -- NOT ADOPTED.**"
DRAFT_ID: Final[str] = "DEMO3-SCOPE-DRAFT-001"
DRAFT_NOT_APPLIED_STATEMENT: Final[str] = (
    "This text is a draft prepared by an agent for the GATE-02 checkpoint. It is not part of "
    "CLAUDE.md, no answer at GATE-02 applies it, and it authorizes no run. Applying an adopted "
    "amendment belongs to a later milestone's opening, append-only."
)
DRAFT_SENTINEL_HEADING: Final[str] = (
    "## Scope amendment -- DEMO-3 one-run request (draft DEMO3-SCOPE-DRAFT-001)"
)
DRAFT_DISTINCTIVE: Final[str] = "Would permit, exactly once."

SLOT_RUN: Final[str] = "<RUN as ruled>"
SLOT_TARGET: Final[str] = "<TARGET as ruled>"
SLOT_SHA: Final[str] = "<SHA as ruled>"
SLOT_OWNER: Final[str] = "<OWNER as ruled>"
SLOTS: Final[tuple[str, ...]] = (SLOT_RUN, SLOT_TARGET, SLOT_SHA, SLOT_OWNER)
SLOT_ITEMS: Final[dict[str, str]] = {
    SLOT_RUN: "REQUEST",
    SLOT_TARGET: "TARGET",
    SLOT_SHA: "SHA",
    SLOT_OWNER: "OWNER",
}

PERMIT_CLAUSE: Final[str] = (
    "**Would permit, exactly once.** One run of candidate <RUN as ruled> against "
    '<TARGET as ruled> at <SHA as ruled>, owner approval evidenced by "<OWNER as ruled>", '
    'under "{profile_label}" and "{classes_label}".'
)
PROPOSED_CLAUSE: Final[str] = (
    "**Proposed values, not ruled.** Target {repository} at {commit}. {staleness_statement} "
    "{lookup_statement}"
)
ENDPOINT_CLAUSE: Final[str] = (
    "**Endpoints.** Read-only GitHub API access over {methods} on {host}, limited to the built "
    "paths of List A: {templates}. {list_a_statement}"
)
NOT_BUILT_CLAUSE: Final[str] = (
    "**Not permitted by this draft.** The sources of List B are NOT BUILT: {codes}. A run that "
    "needed one would need its own transport work and its own wording. {graphql_note}"
)
CLASS_CLAUSE: Final[str] = (
    "**Classes.** {class_names}. {supplied_statement} ({supplied_controls}; "
    "{supplied_limitation_code}.)"
)
OUTCOME_CLAUSE: Final[str] = (
    "**Pre-registered outcome.** live_reachable {n34} of {total} ({path34}, sha256 {sha34}) and "
    "{npc} of {total} ({pathpc}, sha256 {shapc}). Run A: {run_a_expected} Run B: "
    "{run_b_expected} {run_b_unknown_reason} {no_ems_value}"
)
CARRIED_OVER_LABEL: Final[str] = "Carried over from the v4.1 amendment, not newly drafted:"
CARRIED_BOUNDS: Final[str] = (
    "No push, merge, workflow dispatch, binding activation, evidence promotion or target "
    "mutation."
)
CARRIED_CONSUMED: Final[str] = (
    "The authorization is consumed by the first run started under it, whatever its outcome"
)
CARRIED_REST: Final[str] = (
    f"Everything else {SECTION} Scope forbids stays forbidden, including any second run."
)
CARRIED_WHO: Final[str] = (
    "The developer runs the agent-prepared command with `! <command>`, supplying the read-only "
    "credential in the developer's own environment."
)
CARRIED_NO_AGENT: Final[str] = (
    "No agent holds the credential or starts the run, and no run starts before the blocking "
    "go/no-go checkpoint is performed by the developer."
)
EXPIRY_CLAUSE: Final[str] = "**Expiry.** To be set by the developer."
MILESTONE_CLAUSE: Final[str] = "**Milestone.** To be set by the developer."
BUILD_CLAUSE: Final[str] = "**Build work first.** {no_live_entry}"
GRAPHQL_CODE: Final[str] = "GITHUB_GRAPHQL_PULL_REQUESTS"
LIST_B_GROUP: Final[str] = "LIST_B_NOT_BUILT"


def collapse(text: str) -> str:
    """Runs of whitespace to one space."""
    return " ".join(text.split())


def _list_b(request: dict) -> list[dict]:
    return [e for e in request["endpoints"]["source_entries"] if e["group"] == LIST_B_GROUP]


def _graphql_note(request: dict) -> str:
    found = [e for e in _list_b(request) if e["source_code"] == GRAPHQL_CODE]
    if len(found) != 1:
        raise KeyError(f"{GRAPHQL_CODE} found {len(found)} times")
    return found[0]["notes"][-1]


def request_digest(request: dict) -> str:
    """The sha256 of the request in its committed canonical form."""
    text = builder.checks.canonical_text(request)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def render_draft_amendment(request: dict) -> str:
    """The one renderer. Blocks are separated by a blank line; the text ends with one LF."""
    proposal = request["target_proposal"]
    list_a = request["endpoints"]["list_a"]
    profile = request["profile_and_classes"]
    counts = request["pre_registered_counts"]
    run_a, run_b = request["candidate_runs"]
    statements = request["statements"]
    limitation = profile["supplied_limitation"]
    blocks = [
        DRAFT_BANNER,
        DRAFT_NOT_APPLIED_STATEMENT,
        statements["no_run"],
        f"Draft id: {DRAFT_ID}",
        f"Request record: {builder.REQUEST_RELATIVE_PATH} sha256 {request_digest(request)}",
        DRAFT_SENTINEL_HEADING,
        PERMIT_CLAUSE.format(
            profile_label=profile["profile_label"], classes_label=profile["classes_label"]
        ),
        PROPOSED_CLAUSE.format(
            repository=proposal["repository"],
            commit=proposal["commit"],
            staleness_statement=proposal["staleness_statement"],
            lookup_statement=proposal["lookup_statement"],
        ),
        ENDPOINT_CLAUSE.format(
            methods=", ".join(list_a["methods"]),
            host=list_a["host"],
            templates="; ".join(list_a["path_templates"]),
            list_a_statement=proposal["list_a_statement"],
        ),
        NOT_BUILT_CLAUSE.format(
            codes=", ".join(e["source_code"] for e in _list_b(request)),
            graphql_note=_graphql_note(request),
        ),
        CLASS_CLAUSE.format(
            class_names=", ".join(profile["class_names"]),
            supplied_statement=profile["supplied_statement"],
            supplied_controls=", ".join(
                c["control_id"] for c in profile["supplied_artifact_controls"]
            ),
            supplied_limitation_code=limitation["code"],
        ),
        OUTCOME_CLAUSE.format(
            n34=counts["phase_34"]["live_reachable_count"],
            total=run_a["control_total"],
            path34=counts["phase_34"]["path"],
            sha34=counts["phase_34"]["sha256"],
            npc=counts["post_criteria"]["live_reachable_count"],
            pathpc=counts["post_criteria"]["path"],
            shapc=counts["post_criteria"]["sha256"],
            run_a_expected=run_a["expected_outcome"],
            run_b_expected=run_b["expected_outcome"],
            run_b_unknown_reason=run_b["unknown_reason"],
            no_ems_value=statements["no_ems_value"],
        ),
        f"**Bounds.** {CARRIED_OVER_LABEL} {CARRIED_BOUNDS} {CARRIED_CONSUMED}. {CARRIED_REST}",
        EXPIRY_CLAUSE,
        MILESTONE_CLAUSE,
        f"**Who would start it.** {CARRIED_OVER_LABEL} {CARRIED_WHO} {CARRIED_NO_AGENT}",
        BUILD_CLAUSE.format(no_live_entry=statements["no_live_entry"]),
    ]
    return "\n\n".join(blocks) + "\n"


def slot_problems(text: str) -> list[str]:
    """One problem per slot that does not occur exactly once."""
    return [
        f"slot {slot} occurs {text.count(slot)} times"
        for slot in SLOTS
        if text.count(slot) != 1
    ]


def bind_slots(text: str, bound: dict[str, str]) -> str:
    """Replace only the named slots. An unknown slot, or a value holding any slot literal, is
    refused. Every other byte is left as it was."""
    for slot, value in bound.items():
        if slot not in SLOTS:
            raise ValueError(f"unknown slot: {slot}")
        if any(other in value for other in SLOTS):
            raise ValueError(f"value for {slot} holds a slot literal")
    for slot, value in bound.items():
        text = text.replace(slot, value)
    return text


def write_draft_file() -> None:
    """Rebuild the draft file from the committed request record; LF only."""
    request = builder.build_run_request(repository_root=REPO_ROOT)
    DRAFT_PATH.write_bytes(render_draft_amendment(request).encode("utf-8"))


APPLIED_MARKERS: Final[tuple[str, ...]] = (
    DRAFT_SENTINEL_HEADING,
    NOT_ADOPTED_MARK,
    DRAFT_ID,
    DRAFT_DISTINCTIVE,
)
# Re-pinned 2026-10-17 from 9477 / 615e609a...: the developer removed the CLAUDE.md entry "Never
# re-open a genuinely-performed checkpoint" (requested 2026-10-14, applied after Phase 40 closed).
CLAUDE_PREFIX_LENGTH: Final[int] = 8091
CLAUDE_PREFIX_SHA256: Final[str] = (
    "0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2"
)


def _squeezed(text: str) -> str:
    """All whitespace removed, so a re-wrapped paste, even one broken at a hyphen, still matches."""
    return "".join(text.split())


def applied_problems(claude_text: str) -> list[str]:
    """One problem per draft marker found in `claude_text`, whatever the wrapping. It asserts the
    absence of draft-specific strings only, never a line number or a whole-file digest, so it
    survives an unrelated append-only edit."""
    squeezed = _squeezed(claude_text)
    return [
        f"draft marker present: {marker}"
        for marker in APPLIED_MARKERS
        if _squeezed(marker) in squeezed
    ]


def claude_prefix_problems(claude_bytes: bytes) -> list[str]:
    """The pin on CLAUDE.md's existing bytes. Bytes appended after the first
    `CLAUDE_PREFIX_LENGTH` bytes pass; any change inside them, a line-ending change included,
    fails, and so does a file shorter than the prefix."""
    if len(claude_bytes) < CLAUDE_PREFIX_LENGTH:
        return [f"CLAUDE.md is {len(claude_bytes)} bytes, shorter than {CLAUDE_PREFIX_LENGTH}"]
    digest = hashlib.sha256(claude_bytes[:CLAUDE_PREFIX_LENGTH]).hexdigest()
    if digest != CLAUDE_PREFIX_SHA256:
        return [f"CLAUDE.md prefix sha256 {digest} differs from {CLAUDE_PREFIX_SHA256}"]
    return []
