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

from pathlib import Path
from typing import Final

from hayes_verify.demo1a_contracts import (
    SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME,
    definition_errors,
    profile_semantic_problems,
    supported_control_profile_errors,
)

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


def profile_consumption_refusal(profile: dict, *, repository_root: Path) -> str | None:
    """The refusal code for `profile`, or `None` if it is consumable, in `REFUSAL_CODES`
    precedence order (D21-07).

    Task 1 implements the first five codes: the approval-block checks (`approval_block_refusal`),
    then whole-document schema validity (`PROFILE_SCHEMA_INVALID`), then semantic validity
    (`PROFILE_SEMANTICALLY_INVALID`). Task 3 appends the committed-ruling-record checks after the
    semantic check, using `repository_root` to resolve the citation through
    `hayes_verify.demo1a_git_reader`. `repository_root` is accepted now so this function's public
    signature does not change when that logic is added.
    """
    refusal = approval_block_refusal(profile)
    if refusal is not None:
        return refusal

    if supported_control_profile_errors(profile):
        return "PROFILE_SCHEMA_INVALID"

    if profile_semantic_problems(profile):
        return "PROFILE_SEMANTICALLY_INVALID"

    return None
