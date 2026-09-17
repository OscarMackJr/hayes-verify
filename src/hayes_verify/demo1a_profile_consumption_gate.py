"""D21-07's minimal profile-consumption refusal gate: "a profile without an approval record
cannot be consumed" enforced a second time, at consumption, not merely at the schema.

**What this module refuses, and why (D21-07 twice-enforced).** The supported-control profile
schema (`schemas/demo1a_supported_control_profile.schema.json`) already requires the `approval`
block structurally. This module is the second, independent enforcement: a pure function that
looks at a *schema-valid* profile document and returns a named refusal code, or `None` when the
profile is consumable. A profile whose approval block is absent, malformed, or carries only a
fixture-approval marker is refused here even if some future caller's schema check is skipped or
weakened.

**The committed ruling record (D21-08).** A `DEVELOPER_RULING_RECORD` approval must cite a path
under `.planning/` and a commit; this module proves that path existed, as a blob, at that commit
(`blob_at_commit`, reached only through `hayes_verify.demo1a_git_reader` -- no path string this
module builds is ever passed to git) and that the blob's text carries at least one non-empty,
non-`NOT YET RULED` "Developer Ruling" section (`ruling_record_problems`). It does **not** read
what the ruling says: proving a ruling was *recorded* at a commit is this gate's whole job.
Reading a verbatim developer ruling for its meaning is an interpretation this minimal gate must
not make by inference (CLAUDE.md § Human checkpoints); Phase 23's own approval gate (PROFILE-02)
owns that, tracked as the accepted threat row T-21-18.

**A fixture-approval marker can never pass (D21-08).** `FIXTURE_APPROVAL_MARKER` names the exact
`fixture_marker` value a fixture profile carries (`FIXTURE_APPROVAL_NOT_A_DEVELOPER_RULING`). This
gate refuses `PROFILE_APPROVAL_IS_FIXTURE_MARKER` whenever `approval_kind` is
`"FIXTURE_APPROVAL_MARKER"`, unconditionally -- no repository state, real or throwaway, can make a
fixture-marked approval consumable.

**Git access.** This module's only git access is `hayes_verify.demo1a_git_reader`
(`read_commit`, `read_tree`, `read_blob_bytes`); its four-verb allowlist is never widened here.

**What Phase 21 does not ship.** Loading and using a real profile, and the profile approval gate
itself, are Phase 23's job. This module ships only the refusal check.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_consumption_gate.py
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final

from hayes_verify.demo1a_contracts import (
    SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME,
    definition_errors,
    profile_semantic_problems,
    supported_control_profile_errors,
)
from hayes_verify.demo1a_git_reader import GitReadError, read_blob_bytes, read_commit, read_tree

# The exact value a fixture profile's `approval.fixture_marker` carries (D21-08). Named the same
# as the module's own concern, exported so a test can assert against it rather than a hardcoded
# string literal.
FIXTURE_APPROVAL_MARKER: Final[str] = "FIXTURE_APPROVAL_NOT_A_DEVELOPER_RULING"

# The schema's own `approval_kind` enum token for a fixture-marked approval -- distinct from the
# `FIXTURE_APPROVAL_MARKER` constant above, which names the `fixture_marker` field's own value.
_FIXTURE_APPROVAL_KIND: Final[str] = "FIXTURE_APPROVAL_MARKER"

# The full refusal-code precedence tuple (D21-07/D21-08). Task 1 implements the first five; Task 3
# adds the last two once the committed-ruling-record check exists. Order is load-bearing: a
# profile that fails more than one check is reported for the first one this tuple names.
REFUSAL_CODES: Final[tuple[str, ...]] = (
    "PROFILE_APPROVAL_ABSENT",
    "PROFILE_APPROVAL_MALFORMED",
    "PROFILE_APPROVAL_IS_FIXTURE_MARKER",
    "PROFILE_SCHEMA_INVALID",
    "PROFILE_SEMANTICALLY_INVALID",
    "PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT",
    "PROFILE_APPROVAL_RECORD_NOT_RULED",
)

# A "ruling section" heading, exactly as `21-08-PLAN.md`'s own checkpoint record spells it: two to
# four `#` characters, a literal space, then "Developer Ruling" and nothing else on the line
# (trailing horizontal whitespace only). Task 3 (D21-08's mechanical partial-ruling rule).
RULING_SECTION_HEADING_PATTERN: Final[str] = r"^#{2,4} Developer Ruling[ \t]*$"
NOT_YET_RULED_SENTINEL: Final[str] = "NOT YET RULED"

_RULING_SECTION_HEADING_RE: Final[re.Pattern[str]] = re.compile(RULING_SECTION_HEADING_PATTERN)
# Any Markdown heading, 1-6 `#` characters -- used only to find where a ruling section's body
# ends, never to identify a ruling section itself.
_ANY_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{1,6} ")

# The tree-entry modes `blob_at_commit` accepts for the final path component: a regular file or an
# executable file. A subtree (`40000`) at the final component is not a blob and returns `None`.
_BLOB_MODES: Final[frozenset[str]] = frozenset({"100644", "100755"})
_SUBTREE_MODE: Final[str] = "40000"


def approval_block_refusal(profile: object) -> str | None:
    """The approval-block-only refusal code for `profile`, or `None` if that block alone is fine.

    `profile` not a dict, or carrying no `approval` key at all, returns `PROFILE_APPROVAL_ABSENT`.
    An `approval` block that fails schema validation against `$defs.approval`
    (`demo1a_contracts.definition_errors`) returns `PROFILE_APPROVAL_MALFORMED`. An
    `approval_kind` of `FIXTURE_APPROVAL_MARKER` returns `PROFILE_APPROVAL_IS_FIXTURE_MARKER`,
    checked only after the malformed check, so a fixture marker carrying a `ruling_record` too
    (which the schema's own exclusivity `allOf` rejects) is reported `MALFORMED`, never `FIXTURE`.
    """
    if not isinstance(profile, dict) or "approval" not in profile:
        return "PROFILE_APPROVAL_ABSENT"

    approval = profile["approval"]
    malformed = definition_errors(SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME, "approval", approval)
    if malformed:
        return "PROFILE_APPROVAL_MALFORMED"

    if isinstance(approval, dict) and approval.get("approval_kind") == _FIXTURE_APPROVAL_KIND:
        return "PROFILE_APPROVAL_IS_FIXTURE_MARKER"

    return None


def ruling_record_problems(text: str) -> list[str]:
    """Pure: the ruling-record problems in `text`, the full contents of a cited ruling-record
    document (D21-08, T-21-13).

    Normalises CRLF (and bare CR) to LF first -- a committed blob can carry either line ending.
    Finds every line matching `RULING_SECTION_HEADING_PATTERN`; each such section's body runs from
    the line after its heading to the next line matching `_ANY_HEADING_RE` (any heading level) or
    to the end of the text. Returns sorted problems, one per offending section:
    `NO_RULING_SECTION` (a single problem, only when no heading matches at all -- there is no
    section index to report), `RULING_SECTION_EMPTY: <n>` for a section whose body has no
    non-blank line, `RULING_SECTION_NOT_YET_RULED: <n>` for a section whose body contains
    `NOT_YET_RULED_SENTINEL` -- `<n>` is the section's 1-based index among ruling-section headings,
    in document order. A record with one ruled section and one unruled section therefore reports
    one problem, not zero: CLAUDE.md's partial-ruling rule, made mechanical.
    """
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalised.split("\n")

    heading_indexes = [
        index for index, line in enumerate(lines) if _RULING_SECTION_HEADING_RE.match(line)
    ]
    if not heading_indexes:
        return ["NO_RULING_SECTION"]

    problems: list[str] = []
    for section_number, start in enumerate(heading_indexes, start=1):
        end = len(lines)
        for index in range(start + 1, len(lines)):
            if _ANY_HEADING_RE.match(lines[index]):
                end = index
                break
        body = "\n".join(lines[start + 1 : end])
        if not body.strip():
            problems.append(f"RULING_SECTION_EMPTY: {section_number}")
        elif NOT_YET_RULED_SENTINEL in body:
            problems.append(f"RULING_SECTION_NOT_YET_RULED: {section_number}")

    return sorted(problems)


def blob_at_commit(commit: str, path: str, *, repository_root: Path) -> str | None:
    """The blob object id of `path` at `commit`, or `None` if it does not resolve to a blob there
    (D21-08, T-21-13).

    Walks `path` component by component from `commit`'s tree, reached only through
    `hayes_verify.demo1a_git_reader.read_commit`/`read_tree` -- no path string this function
    builds is ever passed to git; every path component is matched against tree-entry names already
    read into Python. Every directory component but the last must resolve to a subtree entry
    (mode `40000`); the last component must resolve to a blob entry (mode `100644` or `100755`).
    Returns `None` for a missing intermediate component, a missing final component, a final
    component that is itself a subtree, or a `GitReadError` (a missing commit or tree object) at
    any step -- the same "cannot prove it" answer for every one of those distinct causes.
    """
    try:
        commit_info = read_commit(commit, repository_root=repository_root)
    except GitReadError:
        return None

    tree = commit_info["tree"]
    components = [component for component in path.split("/") if component]
    if not components:
        return None

    for component in components[:-1]:
        try:
            entries = read_tree(tree, repository_root=repository_root)
        except GitReadError:
            return None
        match = next((entry for entry in entries if entry.name == component), None)
        if match is None or match.mode != _SUBTREE_MODE:
            return None
        tree = match.object_id

    try:
        entries = read_tree(tree, repository_root=repository_root)
    except GitReadError:
        return None
    match = next((entry for entry in entries if entry.name == components[-1]), None)
    if match is None or match.mode not in _BLOB_MODES:
        return None
    return match.object_id


def profile_consumption_refusal(profile: dict, *, repository_root: Path) -> str | None:
    """The refusal code for `profile`, or `None` if it is consumable, in `REFUSAL_CODES`
    precedence order (D21-07).

    The first five codes: the approval-block checks (`approval_block_refusal`), then
    whole-document schema validity (`PROFILE_SCHEMA_INVALID`), then semantic validity
    (`PROFILE_SEMANTICALLY_INVALID`). The last two (Task 3): once the profile is schema- and
    semantically valid and its approval is a `DEVELOPER_RULING_RECORD` (the only remaining
    possibility -- `PROFILE_APPROVAL_ABSENT`, `_MALFORMED` and `_IS_FIXTURE_MARKER` all return
    earlier), `blob_at_commit` resolving to `None` for the cited path/commit returns
    `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT`; the cited blob failing to decode as UTF-8 (a
    decode error counts as a problem, not a crash) or carrying a non-empty
    `ruling_record_problems` result returns `PROFILE_APPROVAL_RECORD_NOT_RULED`. This function
    never reads what the ruling says -- only that one was recorded at the cited commit (T-21-18).
    """
    refusal = approval_block_refusal(profile)
    if refusal is not None:
        return refusal

    if supported_control_profile_errors(profile):
        return "PROFILE_SCHEMA_INVALID"

    if profile_semantic_problems(profile):
        return "PROFILE_SEMANTICALLY_INVALID"

    ruling_record = profile["approval"]["ruling_record"]
    blob = blob_at_commit(
        ruling_record["commit"], ruling_record["path"], repository_root=repository_root
    )
    if blob is None:
        return "PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT"

    try:
        text = read_blob_bytes(blob, repository_root=repository_root).decode("utf-8")
    except UnicodeDecodeError:
        return "PROFILE_APPROVAL_RECORD_NOT_RULED"

    if ruling_record_problems(text):
        return "PROFILE_APPROVAL_RECORD_NOT_RULED"

    return None


class ProfileConsumptionRefusedError(ValueError):
    """Raised by `require_consumable_profile` when `profile_consumption_refusal` returns a
    refusal code.

    Carries `code` (one of `REFUSAL_CODES`) and `detail` (a human-readable summary naming the
    profile's own `profile_id` when the profile carries one), so a caller can report the exact
    reason without re-deriving it.
    """

    def __init__(self, code: str, *, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


def require_consumable_profile(profile: dict, *, repository_root: Path) -> dict:
    """Return `profile` unchanged if `profile_consumption_refusal` finds it consumable; otherwise
    raise `ProfileConsumptionRefusedError` carrying the exact refusal code."""
    refusal = profile_consumption_refusal(profile, repository_root=repository_root)
    if refusal is not None:
        profile_id = profile.get("profile_id") if isinstance(profile, dict) else None
        raise ProfileConsumptionRefusedError(refusal, detail=f"profile_id={profile_id!r}")
    return profile
