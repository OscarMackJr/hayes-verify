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
under `.planning/` and a commit; this module proves three things about that citation, in order.
First (`ruling_commit_is_recorded`, CR-02) that the cited commit is part of the repository's
*recorded history*: an ancestor of, or identical to, a `reachable_from` commit the *caller* names
as the trusted head. This module never resolves a trusted head itself -- a gate that silently
decides what "the project's history" means decides wrongly for someone, so `reachable_from` is a
required keyword-only parameter with no default (see `21-11-PLAN.md`'s design note). Recorded is a
strictly stronger claim than the object merely existing in the local object database: `git
hash-object -w`, `git mktree` and `git commit-tree` can synthesise a commit carrying a fully
"ruled"-looking `### Developer Ruling` section with no push, no merge and no branch update, and
ancestry from the caller-named trusted head is what tells that object apart from one genuinely
part of history. Second, that the cited path existed, as a blob, at that commit (`blob_at_commit`,
reached only through `hayes_verify.demo1a_git_reader` -- no path string this module builds is ever
passed to git). Third, that the blob's text carries at least one non-empty, non-`NOT YET RULED`
"Developer Ruling" section (`ruling_record_problems`). It does **not** read what the ruling says:
proving a ruling was *recorded*, in recorded history, at a commit is this gate's whole job.
Reading a verbatim developer ruling for its meaning is an interpretation this minimal gate must
not make by inference (CLAUDE.md § Human checkpoints); Phase 23's own approval gate (PROFILE-02)
owns that, tracked as the accepted threat row T-21-18.

**What ancestry does not prove (T-21-98, accepted).** A local actor able to write a ref can still
satisfy `ruling_commit_is_recorded` for a commit they just fabricated -- ancestry from a
caller-named trusted head is a strictly stronger claim than object presence, but it is not an
unforgeable one. That residual is disclosed, not hidden: see `21-11-PLAN.md`'s threat register
(T-21-98). A stronger authority binding belongs to Phase 23's approval gate (PROFILE-02), not here.

**A fixture-approval marker can never pass (D21-08).** `FIXTURE_APPROVAL_MARKER` names the exact
`fixture_marker` value a fixture profile carries (`FIXTURE_APPROVAL_NOT_A_DEVELOPER_RULING`). This
gate refuses `PROFILE_APPROVAL_IS_FIXTURE_MARKER` whenever `approval_kind` is
`"FIXTURE_APPROVAL_MARKER"`, unconditionally -- no repository state, real or throwaway, can make a
fixture-marked approval consumable.

**Git access.** This module's only git access is `hayes_verify.demo1a_git_reader`
(`read_commit`, `read_tree`, `read_blob_bytes`, `is_ancestor`); its four-verb allowlist is never
widened here -- `merge-base` (which `is_ancestor` wraps) was already a member.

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
from hayes_verify.demo1a_git_reader import (
    GitReadError,
    is_ancestor,
    read_blob_bytes,
    read_commit,
    read_tree,
)

# The exact value a fixture profile's `approval.fixture_marker` carries (D21-08). Named the same
# as the module's own concern, exported so a test can assert against it rather than a hardcoded
# string literal.
FIXTURE_APPROVAL_MARKER: Final[str] = "FIXTURE_APPROVAL_NOT_A_DEVELOPER_RULING"

# The schema's own `approval_kind` enum token for a fixture-marked approval -- distinct from the
# `FIXTURE_APPROVAL_MARKER` constant above, which names the `fixture_marker` field's own value.
_FIXTURE_APPROVAL_KIND: Final[str] = "FIXTURE_APPROVAL_MARKER"

# The full refusal-code precedence tuple (D21-07/D21-08). 21-01-PLAN.md's Task 1 implemented the
# first five; its Task 3 added what were then the last two, once the committed-ruling-record check
# existed. 21-11-PLAN.md's Task 1 (CR-02) inserts PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE
# immediately before PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT: a commit outside the recorded
# history the caller trusts is refused for that reason, not for what its tree does or does not
# contain, and reporting the weaker reason for a stronger failure would tell a reader the wrong
# thing about what went wrong. Order is load-bearing throughout: a profile that fails more than one
# check is reported for the first one this tuple names.
REFUSAL_CODES: Final[tuple[str, ...]] = (
    "PROFILE_APPROVAL_ABSENT",
    "PROFILE_APPROVAL_MALFORMED",
    "PROFILE_APPROVAL_IS_FIXTURE_MARKER",
    "PROFILE_SCHEMA_INVALID",
    "PROFILE_SEMANTICALLY_INVALID",
    "PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE",
    "PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT",
    "PROFILE_APPROVAL_RECORD_NOT_RULED",
)

# Every declared capability control paired with the test that gates it, so a control declared in
# this docstring and wired nowhere -- CR-02's shape -- fails a test instead of surviving a review
# (CLAUDE.md § Threat models). Copied in shape from `demo1a_git_reader.CAPABILITY_CONTROL_GATES`.
# Each control name must be a real attribute of this module; each gate name must be a real
# top-level `def` in `tests/test_demo1a_profile_consumption_gate.py`, checked by `ast` rather than
# by substring search: `::test_every_declared_capability_control_names_a_gate_that_exists`. The
# middle control is named for `profile_consumption_refusal` itself -- the function whose required,
# defaultless `reachable_from` parameter the gate asserts, and through which
# `require_consumable_profile` shares the identical shape. The last two gates are created by
# 21-11-PLAN.md's Task 2, exactly as this tuple's own predecessor (`REFUSAL_CODES`) already
# forward-referenced a later task.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (
        "ruling_commit_is_recorded",
        "test_a_dangling_committed_ruling_record_is_refused",
    ),
    (
        "profile_consumption_refusal",
        "test_the_trusted_head_parameter_has_no_default",
    ),
    (
        "ProfileConsumptionPreconditionError",
        "test_an_unresolvable_trusted_head_raises_the_precondition_error",
    ),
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


class ProfileConsumptionPreconditionError(ValueError):
    """Raised when the caller-supplied `reachable_from` does not resolve to a commit in the
    repository.

    Raising here, rather than silently refusing every profile, is deliberate: a gate whose trusted
    head is wrong and fails everything closed is -- from the outside -- indistinguishable from a
    gate correctly refusing an unruled profile, and a caller needs to be able to tell those two
    apart. This is the structural twin of
    `hayes_verify.demo1a_checkpoint_ancestry.AncestryPreconditionError`, which raises for the
    identical reason: a caller-supplied commit that does not resolve is a precondition failure,
    not information about the thing being checked.
    """


def ruling_commit_is_recorded(
    commit: str, *, repository_root: Path, reachable_from: str
) -> bool:
    """True when `commit` is part of the recorded history the caller trusts (CR-02, D21-08).

    "Recorded" means: `commit` is an ancestor of, or identical to, `reachable_from`. A commit is
    its own ancestor, so citing the trusted head itself is accepted. This is a strictly stronger
    claim than `commit` merely existing in the local object database -- see the module docstring
    for why that distinction is this check's whole reason to exist.

    Raises `ProfileConsumptionPreconditionError` when `reachable_from` itself does not resolve to
    a commit in `repository_root`: the caller named a trusted head this repository does not have,
    which is a precondition failure, not information about `commit`. A well-formed `commit` that
    is not in the object database raises `GitReadError` (return code 128) from `is_ancestor`
    rather than returning `False` for it; that is caught here and reported `False`, because
    "cannot prove this commit is recorded" is the same answer whether `commit` is merely
    unreachable or altogether absent. A malformed `commit` or `reachable_from` is refused earlier,
    by `hayes_verify.demo1a_git_reader`'s own object-name guard (`MalformedObjectNameError`),
    which this function does not catch -- a malformed value is a distinct failure from an
    unresolvable one, and a caller must be able to tell them apart.
    """
    try:
        read_commit(reachable_from, repository_root=repository_root)
    except GitReadError as exc:
        raise ProfileConsumptionPreconditionError(
            f"reachable_from {reachable_from!r} does not resolve to a commit in "
            f"{repository_root}"
        ) from exc

    try:
        return is_ancestor(commit, reachable_from, repository_root=repository_root)
    except GitReadError:
        return False


def profile_consumption_refusal(
    profile: dict, *, repository_root: Path, reachable_from: str
) -> str | None:
    """The refusal code for `profile`, or `None` if it is consumable, in `REFUSAL_CODES`
    precedence order (D21-07).

    `reachable_from` is a required keyword-only 40-hex commit the caller names as the trusted head
    of the repository's recorded history (CR-02) -- deliberately no default: an optional trusted
    head defaulting to "skip the check" is the exact fail-open this parameter closes.

    The first five codes: the approval-block checks (`approval_block_refusal`), then
    whole-document schema validity (`PROFILE_SCHEMA_INVALID`), then semantic validity
    (`PROFILE_SEMANTICALLY_INVALID`); none of these five makes a git call. Once the profile is
    schema- and semantically valid and its approval is a `DEVELOPER_RULING_RECORD` (the only
    remaining possibility -- `PROFILE_APPROVAL_ABSENT`, `_MALFORMED` and `_IS_FIXTURE_MARKER` all
    return earlier), `ruling_commit_is_recorded` returning `False` for the cited commit returns
    `PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE` (CR-02) -- checked before the cited path is even
    looked up, because a commit outside recorded history is refused for that reason, not for what
    its tree does or does not contain. Then `blob_at_commit` resolving to `None` for the cited
    path/commit returns `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT`; the cited blob failing to
    decode as UTF-8 (a decode error counts as a problem, not a crash) or carrying a non-empty
    `ruling_record_problems` result returns `PROFILE_APPROVAL_RECORD_NOT_RULED`. This function
    never reads what the ruling says -- only that one was recorded, in recorded history, at the
    cited commit (T-21-18).
    """
    refusal = approval_block_refusal(profile)
    if refusal is not None:
        return refusal

    if supported_control_profile_errors(profile):
        return "PROFILE_SCHEMA_INVALID"

    if profile_semantic_problems(profile):
        return "PROFILE_SEMANTICALLY_INVALID"

    ruling_record = profile["approval"]["ruling_record"]
    if not ruling_commit_is_recorded(
        ruling_record["commit"], repository_root=repository_root, reachable_from=reachable_from
    ):
        return "PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE"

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


def require_consumable_profile(
    profile: dict, *, repository_root: Path, reachable_from: str
) -> dict:
    """Return `profile` unchanged if `profile_consumption_refusal` finds it consumable; otherwise
    raise `ProfileConsumptionRefusedError` carrying the exact refusal code. `reachable_from` is
    required and keyword-only for the identical reason it is on `profile_consumption_refusal`,
    which this function delegates to unchanged."""
    refusal = profile_consumption_refusal(
        profile, repository_root=repository_root, reachable_from=reachable_from
    )
    if refusal is not None:
        profile_id = profile.get("profile_id") if isinstance(profile, dict) else None
        raise ProfileConsumptionRefusedError(refusal, detail=f"profile_id={profile_id!r}")
    return profile
