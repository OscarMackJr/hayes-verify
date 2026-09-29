"""D30-09's live evidence-acquisition orchestrator: the live counterpart of
`demo1a_evidence_acquisition.acquire_repository_evidence`, running the four injected live seams
through the same ten-position, first-match-wins chain and the same fourteen-key result shape.
30-07 (D30-09's second half) adds `run_live_assessment`, the run composition proven end to end on
recorded responses -- see the reach list and the two-part purity note below.

**`acquire_live_evidence` stays pure; `run_live_assessment` (added at 30-07) does not.**
`acquire_live_evidence` is unchanged from 30-06: a pure function over four injected zero-argument
seams, reaching the resolved target, the approved profile, the live repository-evidence seam and
the live platform-evidence seam **only** through those seams; it imports neither
`demo1a_evidence_acquisition` nor either live provider nor the Phase 23 approval gate. The chain,
its predicates, `_call_seam` and the assembly helpers are reproduced here by pattern from
`demo1a_evidence_acquisition.py` -- never by importing that module -- because the two orchestrators
must be able to diverge (a live marker check instead of a fixture one) without one importing the
other's capability-free claim into question. `run_live_assessment` is this module's second,
deliberately impure function (the same shape `demo1a_run_entrypoint._run_pipeline` has): it
composes the live resolver, the Phase 23 profile gate, the two live seams over one
`RetainingFetch`, `acquire_live_evidence` itself, the demo1a collectors and evaluators, and the
retained-response writer -- reproducing `_run_pipeline`'s shape without importing its private
helpers (`_target_binding_of`, `_authority_binding_of`, `_run_manifest_of`, `_evidence_records_of`,
`_per_state_counts_of`, `_split_conditions`, `_refusal_known_limitation` are each reproduced here by
pattern instead). This module's reach is now every name listed under "Import reach" below, checked
exactly by `tests/test_demo1b_phase30_governance.py::
test_every_phase_30_module_imports_only_its_pinned_allowlist`'s widened row for this module. Neither
`acquire_live_evidence` nor `run_live_assessment` reads an environment variable, opens a socket, or
takes a parameter shaped like a token, credential or environment value (P30-H13); the credential is
read only by Phase 31's own entry command, outside this module entirely, and `run_live_assessment`'s
own eight keyword-only parameters name none of it (`test_the_run_entry_accepts_no_token_or_
environment_argument`).

**The one thing that differs from the fixture orchestrator: the marker.** Every record a fixture
acquisition returns carries a marker this module's fixture counterpart pins to its own prefix; every
record a live acquisition returns must instead carry `LIVE_SOURCE_PREFIX`, checked at the same chain
position (7) the fixture orchestrator checks its own marker at. This module's prose and every name
it defines spell only that live marker and the acquisition vocabulary around it -- never the fixture
module's own token, and never either of Phase 15's banned discovery tokens (the gathering verb
applied to control evaluation, and the applicability-state name), consistent with P30-H13.

**A provider read error is a governed stop, never absence (TRANSPORT-05).** Positions 3 and 4 of
the chain refuse whenever either live seam reports a `read_error`, exactly as the fixture chain's
own positions 3 and 4 do for a fixture seam's `read_error` -- the live providers'
`LiveRepositoryEvidenceSource`/`LivePlatformEvidenceSource` already classify every HTTP and body
condition into a named `read_error` string before this orchestrator ever sees it; this module adds
no classification of its own, only the refusal.

**This module assigns no outcome.** `ACQUISITION_STATE_ACQUIRED` and `ACQUISITION_STATE_REFUSED`
describe whether a live acquisition happened; neither is a per-control result, and
`acquired_controls`/`unacquired_controls` carry through each profiled control's own declared
`when_authority_absent` exactly as the fixture orchestrator's own partition does.
`run_live_assessment` itself assigns no outcome either: `control_results` are exactly
`evaluate_every_control`'s own, unchanged, proven by
`tests/test_demo1b_live_assessment_run.py::test_the_run_assigns_no_outcome_of_its_own`, the test
that earns this module's D30-11 entry in `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS`
(`tests/test_demo1a_profile_boundaries.py`, the developer's recorded ruling).

**Import reach (D30-11's exact, measured row).** Plain: `re`. From stdlib: `__future__`,
`collections.abc`, `pathlib`, `typing`. First-party, each `from hayes_verify import <module>`
unaliased, reading only the attributes named: `demo1a_applicability_resolution`
(`resolve_every_control`); `demo1a_contracts` (`CONTROL_OUTCOMES`, `document_sha256`);
`demo1a_control_collectors` (`CONTROL_BINDINGS` and the 21 `collector_ems_ctrl_NNN` functions named
by it, referenced explicitly in `_COLLECTORS_BY_CONTROL`, never through `getattr`/`globals`);
`demo1a_control_evaluators` (`evaluate_every_control`, `run_status_of`); `demo1a_git_reader`
(`resolve_head_commit`); `demo1a_profile_approval_gate` (`ProfileApprovalRefusedError`,
`require_approved_profile`); `demo1a_run_entrypoint` (`build_input_digest`, `build_run_id` --
imported, not copied: `run_id`'s derivation is the developer's D26-05 ruling and must have one
source); `demo1b_contracts` (`live_target_contract_errors`); `demo1b_live_target_resolution`
(`LiveTargetResolutionRefusedError`, `LiveTargetResolutionUnavailableError`,
`require_resolved_live_target`); `demo1b_live_repository_evidence_provider`
(`LiveRepositoryEvidenceSource`); `demo1b_live_platform_evidence_provider`
(`LivePlatformEvidenceSource`); `demo1b_retained_response_writer` (`RetainedWriteRefusedError`,
`RetainingFetch`, `write_live_package`). No `os`, no consumer name (P30-H13).

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_evidence_acquisition.py
"""

from __future__ import annotations

import re
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Final, Protocol

from hayes_verify import (
    demo1a_applicability_resolution,
    demo1a_contracts,
    demo1a_control_collectors,
    demo1a_control_evaluators,
    demo1a_git_reader,
    demo1a_profile_approval_gate,
    demo1a_run_entrypoint,
    demo1b_contracts,
    demo1b_live_platform_evidence_provider,
    demo1b_live_repository_evidence_provider,
    demo1b_live_target_resolution,
    demo1b_retained_response_writer,
)

MODULE_NAME: Final[str] = "demo1b_evidence_acquisition"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "LIVE_READ_ONLY"

# D24-06's two-class boundary, unchanged in the live orchestrator: this module acquires for exactly
# the same two evidence-source classes the fixture orchestrator does, and widens nothing.
ACQUIRED_EVIDENCE_SOURCE_CLASSES: Final[tuple[str, ...]] = (
    "EMS_REPOSITORY_EVIDENCE",
    "EMS_PLATFORM_EVIDENCE",
)

# Every live evidence record's `source` carries this marker instead of the fixture orchestrator's
# own prefix, so a record built by this module can never be read as fixture evidence downstream,
# and a fixture-marked or unmarked record can never pass this module's own check at chain position
# 7 (T-30-55).
LIVE_SOURCE_PREFIX: Final[str] = "live_github_api:"

# The frozen six required fields of `$defs/evidence_record`, in the schema's own order -- equal to
# the fixture orchestrator's own tuple, checked by
# `tests/test_demo1b_evidence_acquisition.py::test_the_result_keys_and_state_tokens_match_the_
# demo1a_consumers`.
EVIDENCE_RECORD_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "evidence_record_id",
    "evidence_source_class",
    "source",
    "acquisition_method",
    "recorded_at_utc",
    "content_sha256",
)

_HEX_DIGITS: Final[str] = "0123456789abcdef"
_SHA256_HEX_LENGTH: Final[int] = 64

# The ten refusal codes, each a constant whose value equals its own name, in the chain's own order.
# Position 7's name and predicate differ from the fixture orchestrator's; every other position's
# name, order and meaning are unchanged.
EVIDENCE_TARGET_NOT_RESOLVED: Final[str] = "EVIDENCE_TARGET_NOT_RESOLVED"
EVIDENCE_PROFILE_UNUSABLE: Final[str] = "EVIDENCE_PROFILE_UNUSABLE"
EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE: Final[str] = "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE"
EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE: Final[str] = "EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE"
EVIDENCE_REPOSITORY_COMMIT_MISMATCH: Final[str] = "EVIDENCE_REPOSITORY_COMMIT_MISMATCH"
EVIDENCE_NOTHING_ACQUIRED: Final[str] = "EVIDENCE_NOTHING_ACQUIRED"
EVIDENCE_RECORD_NOT_LIVE_MARKED: Final[str] = "EVIDENCE_RECORD_NOT_LIVE_MARKED"
EVIDENCE_RECORD_MALFORMED: Final[str] = "EVIDENCE_RECORD_MALFORMED"
EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE: Final[str] = "EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE"
EVIDENCE_RECORD_ID_NOT_UNIQUE: Final[str] = "EVIDENCE_RECORD_ID_NOT_UNIQUE"

# The enforced chain, walked first-match-wins -- the same ten-position shape and ordering rationale
# `demo1a_evidence_acquisition._ACQUISITION_CHECKS` carries, reproduced here by pattern. Position 7
# checks the live marker instead of the fixture marker; every other position is unchanged.
_ACQUISITION_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (EVIDENCE_TARGET_NOT_RESOLVED, "_target_resolved"),
    (EVIDENCE_PROFILE_UNUSABLE, "_profile_usable"),
    (EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE, "_repository_provider_answered"),
    (EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE, "_platform_provider_answered"),
    (EVIDENCE_REPOSITORY_COMMIT_MISMATCH, "_repository_commit_matches_the_contract"),
    (EVIDENCE_NOTHING_ACQUIRED, "_at_least_one_record_was_acquired"),
    (EVIDENCE_RECORD_NOT_LIVE_MARKED, "_every_record_is_live_marked"),
    (EVIDENCE_RECORD_MALFORMED, "_every_record_is_well_formed"),
    (EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE, "_every_record_class_is_in_scope"),
    (EVIDENCE_RECORD_ID_NOT_UNIQUE, "_every_record_id_is_unique"),
)

# Derived from the enforced chain by comprehension, never a second literal (IN-01): the declared
# order **is** the enforced order by construction.
# `test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain` is the enforcing check
# (T-30-57).
ACQUISITION_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _predicate in _ACQUISITION_CHECKS
)

# Equal to the fixture orchestrator's own two values, because `demo1a_control_collectors` reads
# `ACQUISITION_STATE_REFUSED`'s value from the result's `state`, whichever orchestrator produced it.
ACQUISITION_STATE_ACQUIRED: Final[str] = "ACQUIRED"
ACQUISITION_STATE_REFUSED: Final[str] = "REFUSED"


# ---------------------------------------------------------------------------------------------
# The four zero-argument seams -- the same shapes `demo1a_evidence_acquisition` declares, so a
# live provider and a fixture provider are interchangeable at this boundary.
# ---------------------------------------------------------------------------------------------


class ProfileProvider(Protocol):
    """Zero-argument callable returning the developer-approved supported-control profile as a dict.

    Contract (read with `.get()`, copy nothing else):
        controls: list[dict], each carrying `control_id`, `evidence_source_classes` (exactly one
        member) and `when_authority_absent`.
    """

    def __call__(self) -> dict:
        ...


class TargetProvider(Protocol):
    """Zero-argument callable returning the resolved-target report as a dict.

    Contract (read with `.get()`, copy nothing else):
        refusal: str | None -- the live target resolver's own refusal code, `None` when it resolved
        repository_name: str
        commit_sha: str
    """

    def __call__(self) -> dict:
        ...


class RepositoryEvidenceProvider(Protocol):
    """Zero-argument callable returning the live repository-evidence seam's envelope as a dict.

    Contract (read with `.get()`, copy nothing else):
        records: sequence of evidence-record dicts
        missing_paths: sequence of str
        read_error: str | None
        commit_sha: str -- the object name every read in this envelope was addressed by
    """

    def __call__(self) -> dict:
        ...


class PlatformEvidenceProvider(Protocol):
    """Zero-argument callable returning the live platform-evidence seam's envelope as a dict.

    Contract (read with `.get()`, copy nothing else):
        records: sequence of evidence-record dicts
        read_error: str | None
    """

    def __call__(self) -> dict:
        ...


def _call_seam(seam: object, unavailable_code: str) -> tuple[object, str | None]:
    """Exception-containing call wrapper: call `seam` and never let anything it raises escape.

    Reproduced by pattern from `demo1a_evidence_acquisition._call_seam` (never imported). A result
    that is not a dict is treated as the seam not having answered at all, and carries the same
    `unavailable_code` (T-30-58).
    """
    try:
        result = seam()  # type: ignore[operator]
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate
        return {"provider_exception_type": type(exc).__name__}, unavailable_code
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, unavailable_code
    return result, None


# ---------------------------------------------------------------------------------------------
# The chain's predicates. Every one is total, mirroring the fixture orchestrator's own predicates.
# ---------------------------------------------------------------------------------------------


def _is_non_empty_str(value: object) -> bool:
    """`value` is a string with at least one character."""
    return isinstance(value, str) and bool(value)


def _target_resolved(state: dict) -> bool:
    """The target seam answered, reported no refusal of its own, and named a repository and a
    commit."""
    if state.get("target_failure") is not None:
        return False
    target = state.get("target")
    if not isinstance(target, dict):
        return False
    if target.get("refusal") is not None:
        return False
    return _is_non_empty_str(target.get("repository_name")) and _is_non_empty_str(
        target.get("commit_sha")
    )


def _profile_usable(state: dict) -> bool:
    """The profile seam answered with something this module can read as a profile: a non-empty
    `controls` list, every member a dict carrying a `control_id` and exactly one
    `evidence_source_classes` member."""
    if state.get("profile_failure") is not None:
        return False
    profile = state.get("profile")
    if not isinstance(profile, dict):
        return False
    controls = profile.get("controls")
    if not isinstance(controls, (tuple, list)) or not controls:
        return False
    for control in controls:
        if not isinstance(control, dict):
            return False
        if not _is_non_empty_str(control.get("control_id")):
            return False
        classes = control.get("evidence_source_classes")
        if not isinstance(classes, (tuple, list)) or len(classes) != 1:
            return False
        if not _is_non_empty_str(classes[0]):
            return False
    return True


def _repository_provider_answered(state: dict) -> bool:
    """The live repository-evidence seam answered, reported no read error, and returned a record
    sequence (TRANSPORT-05: a classified read error is a governed stop here, never treated as an
    empty-but-successful answer)."""
    if state.get("repository_failure") is not None:
        return False
    envelope = state.get("repository")
    if not isinstance(envelope, dict):
        return False
    if envelope.get("read_error") is not None:
        return False
    return isinstance(envelope.get("records"), (tuple, list))


def _platform_provider_answered(state: dict) -> bool:
    """The live platform-evidence seam answered, reported no read error, and returned a record
    sequence -- the same statement `_repository_provider_answered` makes about its own seam, kept
    as a separate code (TRANSPORT-05)."""
    if state.get("platform_failure") is not None:
        return False
    envelope = state.get("platform")
    if not isinstance(envelope, dict):
        return False
    if envelope.get("read_error") is not None:
        return False
    return isinstance(envelope.get("records"), (tuple, list))


def _repository_commit_matches_the_contract(state: dict) -> bool:
    """The commit the repository seam reports reading is the commit the target report names.
    Total, and fail-closed on every shape it cannot compare, mirroring
    `demo1a_evidence_acquisition._repository_commit_matches_the_contract`."""
    contracted = state.get("contracted_commit")
    reported = state.get("repository_commit")
    if not _is_non_empty_str(contracted) or not _is_non_empty_str(reported):
        return False
    return reported == contracted


def _at_least_one_record_was_acquired(state: dict) -> bool:
    """The two seams between them returned at least one record. Without this position, an
    acquisition that produced no evidence at all would be reported `ACQUIRED` with every
    record-level check recorded as answered `True` over an empty loop."""
    return bool(state.get("records"))


def _every_record_is_live_marked(state: dict) -> bool:
    """Every returned record's `source` begins with `LIVE_SOURCE_PREFIX` and carries at least one
    character past it (T-30-55): a record whose `source` is exactly the bare prefix names nothing
    and is refused, exactly as an unmarked or fixture-marked record is."""
    for record in state.get("records", ()):
        if not isinstance(record, dict):
            return False
        source = record.get("source")
        if not isinstance(source, str) or not source.startswith(LIVE_SOURCE_PREFIX):
            return False
        if len(source) <= len(LIVE_SOURCE_PREFIX):
            return False
    return True


def _every_record_is_well_formed(state: dict) -> bool:
    """Every returned record carries all six frozen fields as non-empty strings, and a
    `content_sha256` of exactly sixty-four lowercase hex characters."""
    for record in state.get("records", ()):
        if not isinstance(record, dict):
            return False
        for field in EVIDENCE_RECORD_REQUIRED_FIELDS:
            if not _is_non_empty_str(record.get(field)):
                return False
        digest = record["content_sha256"]
        if len(digest) != _SHA256_HEX_LENGTH:
            return False
        if not all(character in _HEX_DIGITS for character in digest):
            return False
    return True


def _every_record_class_is_in_scope(state: dict) -> bool:
    """Every returned record's `evidence_source_class` is a member of
    `ACQUIRED_EVIDENCE_SOURCE_CLASSES` -- D24-06's two-class boundary, enforced on the record side
    rather than trusted to the two live providers' good behaviour."""
    for record in state.get("records", ()):
        if not isinstance(record, dict):
            return False
        if record.get("evidence_source_class") not in ACQUIRED_EVIDENCE_SOURCE_CLASSES:
            return False
    return True


def _every_record_id_is_unique(state: dict) -> bool:
    """No two returned records share an `evidence_record_id`. A non-string identifier is refused
    here because an identifier that is not a string is not a unique one, and `set()` over an
    unhashable identifier must never be allowed to raise out of a pure module."""
    identifiers = [
        record.get("evidence_record_id")
        for record in state.get("records", ())
        if isinstance(record, dict)
    ]
    if not all(isinstance(identifier, str) for identifier in identifiers):
        return False
    return len(identifiers) == len(set(identifiers))


# ---------------------------------------------------------------------------------------------
# Pure assembly helpers -- reproduced by pattern from `demo1a_evidence_acquisition`.
# ---------------------------------------------------------------------------------------------


def _records_of(envelope: object) -> tuple:
    """The `records` member of a seam envelope as a tuple, or `()` for any other shape."""
    if not isinstance(envelope, dict):
        return ()
    records = envelope.get("records")
    if not isinstance(records, (tuple, list)):
        return ()
    return tuple(records)


def _missing_paths_of(envelope: object) -> tuple[str, ...]:
    """The `missing_paths` member of a seam envelope as a tuple, or `()` for any other shape. A
    member that is not a string is carried through as its `repr` rather than dropped."""
    if not isinstance(envelope, dict):
        return ()
    missing = envelope.get("missing_paths")
    if not isinstance(missing, (tuple, list)):
        return ()
    return tuple(path if isinstance(path, str) else repr(path) for path in missing)


def _commit_of(envelope: object) -> str | None:
    """The `commit_sha` member of a seam envelope when it is a string, `None` for any other
    shape."""
    if not isinstance(envelope, dict):
        return None
    commit = envelope.get("commit_sha")
    return commit if isinstance(commit, str) else None


def _contracted_commit_of(target: object) -> str | None:
    """The `commit_sha` member of the resolved-target report when it is a string, `None`
    otherwise."""
    if not isinstance(target, dict):
        return None
    commit = target.get("commit_sha")
    return commit if isinstance(commit, str) else None


def _class_of(control: object) -> str | None:
    """A profiled control's single `evidence_source_classes` member, or `None` if it has no
    single one."""
    if not isinstance(control, dict):
        return None
    classes = control.get("evidence_source_classes")
    if not isinstance(classes, (tuple, list)) or len(classes) != 1:
        return None
    member = classes[0]
    return member if isinstance(member, str) else None


def _record_ids_of_class(records: tuple, evidence_source_class: str) -> tuple[str, ...]:
    """Every record identifier in `records` whose record carries `evidence_source_class`."""
    return tuple(
        record["evidence_record_id"]
        for record in records
        if isinstance(record, dict)
        and record.get("evidence_source_class") == evidence_source_class
        and isinstance(record.get("evidence_record_id"), str)
    )


def _control_partition(
    profile: object, records: tuple
) -> tuple[tuple[dict, ...], tuple[dict, ...]]:
    """The profile's controls split into the acquired-for and the not-acquired-for, in profile
    order -- the same coarse, per-class association `demo1a_evidence_acquisition._control_
    partition` computes."""
    if not isinstance(profile, dict):
        return (), ()
    controls = profile.get("controls")
    if not isinstance(controls, (tuple, list)):
        return (), ()
    acquired: list[dict] = []
    unacquired: list[dict] = []
    for control in controls:
        evidence_source_class = _class_of(control)
        if evidence_source_class is None:
            continue
        if evidence_source_class in ACQUIRED_EVIDENCE_SOURCE_CLASSES:
            acquired.append(
                {
                    "control_id": control.get("control_id"),
                    "evidence_source_class": evidence_source_class,
                    "acquisition_attempted": True,
                    "evidence_record_ids": _record_ids_of_class(records, evidence_source_class),
                }
            )
        else:
            unacquired.append(
                {
                    "control_id": control.get("control_id"),
                    "evidence_source_class": evidence_source_class,
                    "acquisition_attempted": False,
                    "declared_when_authority_absent": control.get("when_authority_absent"),
                }
            )
    return tuple(acquired), tuple(unacquired)


def _classes_present_in(records: tuple) -> tuple[str, ...]:
    """The in-scope evidence-source classes actually present among `records`, in the declared
    order."""
    return tuple(
        evidence_source_class
        for evidence_source_class in ACQUIRED_EVIDENCE_SOURCE_CLASSES
        if any(
            isinstance(record, dict)
            and record.get("evidence_source_class") == evidence_source_class
            for record in records
        )
    )


# ---------------------------------------------------------------------------------------------
# The entry point
# ---------------------------------------------------------------------------------------------


def acquire_live_evidence(
    *,
    profile_provider: ProfileProvider,
    target_provider: TargetProvider,
    repository_evidence_provider: RepositoryEvidenceProvider,
    platform_evidence_provider: PlatformEvidenceProvider,
) -> dict:
    """This module's single public entry point. Keyword-only, four zero-argument seams, one dict
    return, and never a raise for a governance-relevant condition.

    Each seam is called exactly once, through `_call_seam` (T-30-58). The four results are
    assembled into one `state` mapping, and `_ACQUISITION_CHECKS` is walked in order through
    `namespace = globals()`, so a rebinding of the tuple or of any predicate is observed at call
    time rather than frozen at import time.

    `primary_reason` is the **first** falsey predicate's code, first-match-wins. `records` is the
    merged tuple, repository records first and platform records second, and is empty whenever the
    acquisition is refused. `missing_paths`, `contracted_commit` and `repository_commit` are never
    emptied on refusal, for the same reason `demo1a_evidence_acquisition.acquire_repository_
    evidence`'s own docstring gives: a refusal naming neither commit, or dropping a disclosure of
    absent declared paths, is a diagnosis no caller can act on.
    """
    profile_result, profile_failure = _call_seam(profile_provider, EVIDENCE_PROFILE_UNUSABLE)
    target_result, target_failure = _call_seam(target_provider, EVIDENCE_TARGET_NOT_RESOLVED)
    repository_result, repository_failure = _call_seam(
        repository_evidence_provider, EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE
    )
    platform_result, platform_failure = _call_seam(
        platform_evidence_provider, EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE
    )

    merged_records = _records_of(repository_result) + _records_of(platform_result)

    state = {
        "profile": profile_result,
        "profile_failure": profile_failure,
        "target": target_result,
        "target_failure": target_failure,
        "contracted_commit": _contracted_commit_of(target_result),
        "repository": repository_result,
        "repository_failure": repository_failure,
        "repository_commit": _commit_of(repository_result),
        "repository_missing_paths": _missing_paths_of(repository_result),
        "platform": platform_result,
        "platform_failure": platform_failure,
        "records": merged_records,
    }

    namespace = globals()
    checks: list[dict] = []
    primary_reason: str | None = None
    for code, predicate in _ACQUISITION_CHECKS:
        answer = bool(namespace[predicate](state))
        checks.append({"code": code, "predicate": predicate, "answer": answer})
        if not answer and primary_reason is None:
            primary_reason = code
    reasons = tuple(entry["code"] for entry in checks if not entry["answer"])

    refused = primary_reason is not None
    returned_records = () if refused else merged_records
    acquired_controls, unacquired_controls = _control_partition(profile_result, returned_records)

    return {
        "schema_version": SCHEMA_VERSION,
        "module": MODULE_NAME,
        "mode": MODE,
        "state": ACQUISITION_STATE_REFUSED if refused else ACQUISITION_STATE_ACQUIRED,
        "primary_reason": primary_reason,
        "reasons": reasons,
        "checks": tuple(checks),
        "records": returned_records,
        "missing_paths": state["repository_missing_paths"],
        "contracted_commit": state["contracted_commit"],
        "repository_commit": state["repository_commit"],
        "acquired_classes": _classes_present_in(returned_records),
        "acquired_controls": acquired_controls,
        "unacquired_controls": unacquired_controls,
    }


# Each declared capability control paired with the test that gates it, checked by `ast` against the
# real top-level `def`s of `tests/test_demo1b_evidence_acquisition.py`:
# `test_every_declared_capability_control_names_a_gate_that_exists`.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    ("acquire_live_evidence", "test_recorded_live_seams_acquire_both_classes"),
    ("LIVE_SOURCE_PREFIX", "test_a_fixture_marked_record_is_refused_as_not_live_marked"),
    (
        "ACQUISITION_REFUSAL_CODES",
        "test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain",
    ),
)


# =================================================================================================
# 30-07: D30-09's run composition. `acquire_live_evidence` above stays pure; everything below this
# line is this module's second, deliberately impure function and its pattern-reproduced helpers.
# =================================================================================================

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

LIVE_PACKAGE_KIND: Final[str] = "DEMO1B_LIVE_ASSESSMENT_PACKAGE"

# The named exit codes (a planner decision, mirroring demo1a_run_entrypoint's own table).
EXIT_OK: Final[int] = 0
EXIT_TARGET_REFUSED: Final[int] = 6
EXIT_PROFILE_REFUSED: Final[int] = 7
EXIT_SEAL_REFUSED: Final[int] = 8
EXIT_EVALUATION_INCOMPLETE: Final[int] = 9
EXIT_RUN_CLOCK_REFUSED: Final[int] = 10
EXIT_TARGET_UNAVAILABLE: Final[int] = 11
EXIT_CONTRACT_INVALID: Final[int] = 12
# CR-01 (Phase 30 review): an acquisition refusal after the target resolved -- any provider
# `read_error` (401/403/404/422/429, rate limit, truncated tree, malformed body, blob sha drift,
# a retention failure inside a provider) -- is a governed stop with its own exit code, never
# a clean exit over an empty evidence set (TRANSPORT-05).
EXIT_ACQUISITION_REFUSED: Final[int] = 13
# WR-01 (Phase 30 review): any exception no named handler classifies -- a transport or parser
# error, a precondition error from a malformed registry or clock -- is still a governed stop
# (the package is written when it can be), never a crash that consumes a run with no record.
EXIT_RUN_FAILED: Final[int] = 14

# Refusal/run-refusal codes this module names itself, each equal to its own name.
RUN_CLOCK_INVALID: Final[str] = "RUN_CLOCK_INVALID"
LIVE_TARGET_CONTRACT_INVALID: Final[str] = "LIVE_TARGET_CONTRACT_INVALID"
RUN_ROOT_NOT_EMPTY: Final[str] = "RUN_ROOT_NOT_EMPTY"
TARGET_RESOLUTION_UNAVAILABLE: Final[str] = "TARGET_RESOLUTION_UNAVAILABLE"
EVALUATION_INPUT_INCOMPLETE: Final[str] = "EVALUATION_INPUT_INCOMPLETE"
RUN_UNCLASSIFIED_FAILURE: Final[str] = "RUN_UNCLASSIFIED_FAILURE"

# R2-WR-01 (Phase 30 review, round 2): the run status of an empty result set, read once from the
# evaluator's own `run_status_of` at import -- so a governed stop after the GETs can still write
# a schema-valid package even when the tally itself is what raised.
_EMPTY_RUN_STATUS: Final[str] = demo1a_control_evaluators.run_status_of(())

# Always present in every live package's known_limitations (minItems: 1 is never populated only by
# a stage refusal), exactly two entries in this order (pre-registered, verbatim).
LIVE_BASE_KNOWN_LIMITATIONS: Final[tuple[dict, ...]] = (
    {
        "limitation_code": "LIVE_PACKAGE_NOT_PROMOTED",
        "statement": (
            "This package is local and non-promoted: it records one read-only acquisition at "
            "the pinned commit and makes no claim beyond it."
        ),
    },
    {
        "limitation_code": "PLATFORM_ALERT_FLAG_MAY_BE_ABSENT",
        "statement": (
            "The repository metadata response may not expose the vulnerability-alerts flag, so "
            "EMS-CTRL-022 may resolve without it (D30-03)."
        ),
    },
)

# The frozen `utc_timestamp` shape (`schemas/demo1a_contract_defs.schema.json`): whole seconds, `Z`
# suffix. `run_manifest.started_at_utc`/`finished_at_utc` both require it.
_UTC_TIMESTAMP_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$"
)


class ClockProvider(Protocol):
    """Zero-argument callable returning one UTC instant as a plain `str` -- the same shape
    `demo1b_github_transport`'s own `clock` parameter takes, deliberately unlike demo1a's
    dict-wrapped `ClockProvider`, since this run's `clock` and a `fetch` built through
    `demo1b_github_transport.make_fetch` may be the very same callable."""

    def __call__(self) -> str: ...


def _valid_instant(reading: object) -> str | None:
    """`reading` itself when it is a `str` fully matching the frozen `utc_timestamp` shape, else
    `None` -- never a substitute time (WR-04's precedent)."""
    if isinstance(reading, str) and _UTC_TIMESTAMP_PATTERN.fullmatch(reading):
        return reading
    return None


def _refusal_known_limitation(code: str, detail: str) -> dict:
    """The `known_limitations` entry a stage refusal contributes -- reproduced by pattern from
    `demo1a_run_entrypoint._refusal_known_limitation` (private, never imported)."""
    return {
        "limitation_code": code,
        "statement": (
            f"The run was refused at {code}, before every control could be resolved: {detail}"
        )[:2000],
    }


def _target_binding_of(target_contract: dict) -> dict:
    """Reproduced by pattern from `demo1a_run_entrypoint._target_binding_of`."""
    return {
        "target_id": target_contract.get("target_id"),
        "target_contract": target_contract,
        "target_contract_sha256": demo1a_contracts.document_sha256(target_contract),
    }


def _authority_binding_of(profile: dict) -> dict:
    """Reproduced by pattern from `demo1a_run_entrypoint._authority_binding_of`."""
    ems_pin = profile.get("ems_pin") if isinstance(profile.get("ems_pin"), dict) else {}
    return {
        "ems_commit": ems_pin.get("ems_commit"),
        "supported_control_profile": profile,
        "supported_control_profile_sha256": demo1a_contracts.document_sha256(profile),
    }


def _run_manifest_of(
    *, run_id: str, started_at_utc: str, finished_at_utc: str, hayes_commit: str
) -> dict:
    """Reproduced by pattern from `demo1a_run_entrypoint._run_manifest_of`."""
    return {
        "run_id": run_id,
        "started_at_utc": started_at_utc,
        "finished_at_utc": finished_at_utc,
        "hayes_commit": hayes_commit,
        "canonical_json_form": "JSON_SORT_KEYS_INDENT_2_LF",
    }


def _evidence_records_of(control_evidence: object) -> tuple[dict, ...]:
    """The package's flat, deduplicated `evidence_records` array, sorted by id -- reproduced by
    pattern from `demo1a_run_entrypoint._evidence_records_of`."""
    by_id: dict[str, dict] = {}
    if isinstance(control_evidence, (tuple, list)):
        for bundle in control_evidence:
            records = bundle.get("records") if isinstance(bundle, dict) else None
            if not isinstance(records, (tuple, list)):
                continue
            for record in records:
                if isinstance(record, dict) and isinstance(
                    record.get("evidence_record_id"), str
                ):
                    by_id[record["evidence_record_id"]] = record
    return tuple(by_id[key] for key in sorted(by_id))


def _per_state_counts_of(control_results: tuple[dict, ...]) -> dict[str, int]:
    """Reproduced by pattern from `demo1a_run_entrypoint._per_state_counts_of`."""
    counts = {outcome: 0 for outcome in demo1a_contracts.CONTROL_OUTCOMES}
    for result in control_results:
        outcome = result.get("outcome") if isinstance(result, dict) else None
        if outcome in counts:
            counts[outcome] += 1
    return counts


def _split_conditions(
    control_results: tuple[dict, ...], raw_conditions: object
) -> tuple[tuple[dict, ...], tuple[dict, ...]]:
    """Reproduced by pattern from `demo1a_run_entrypoint._split_conditions`: the evaluator's own
    `unresolved_conditions`, split into the package schema's two separate arrays, in
    `control_results`' own (already sorted) order."""
    conditions_by_control_id: dict[str, dict] = {}
    if isinstance(raw_conditions, (tuple, list)):
        for condition in raw_conditions:
            if isinstance(condition, dict) and isinstance(condition.get("control_id"), str):
                conditions_by_control_id[condition["control_id"]] = condition

    unresolved: list[dict] = []
    human_review: list[dict] = []
    for result in control_results:
        control_id = result.get("control_id") if isinstance(result, dict) else None
        outcome = result.get("outcome") if isinstance(result, dict) else None
        condition = (
            conditions_by_control_id.get(control_id) if isinstance(control_id, str) else None
        )
        if condition is None:
            continue
        if outcome in ("UNSUPPORTED", "AUTHORITY_GAP"):
            unresolved.append(condition)
        elif outcome == "HUMAN_REVIEW_REQUIRED":
            human_review.append(condition)
    return tuple(unresolved), tuple(human_review)


def _profile_entries_by_control(profile: object) -> dict[str, dict]:
    """Every profiled control's own dict, keyed by its `control_id` -- reproduced by pattern from
    `demo1a_control_collectors._profile_entries_by_control` (private, never imported)."""
    entries: dict[str, dict] = {}
    controls = profile.get("controls") if isinstance(profile, dict) else None
    if not isinstance(controls, (tuple, list)):
        return entries
    for control in controls:
        if isinstance(control, dict) and isinstance(control.get("control_id"), str):
            entries[control["control_id"]] = control
    return entries


def _applicability_records_for(profile: dict, *, ems_repository_root: Path) -> tuple[dict, ...]:
    """`resolve_every_control` at the profile's own pinned EMS commit, filtered to the profiled
    control ids -- reproduced by pattern from `demo1a_run_entrypoint._applicability_records_for`."""
    return _resolve_profiled_applicability(profile, ems_repository_root=ems_repository_root)


def _resolve_profiled_applicability(
    profile: dict, *, ems_repository_root: Path
) -> tuple[dict, ...]:
    """`_applicability_records_for`'s own body, callable on its own so the pre-GET input check
    (P30R3-WR-01) runs exactly the code the evaluation stage later runs."""
    ems_pin = profile.get("ems_pin") if isinstance(profile.get("ems_pin"), dict) else {}
    ems_commit = ems_pin.get("ems_commit")
    if not isinstance(ems_commit, str):
        return ()
    profiled_ids = {
        control.get("control_id")
        for control in profile.get("controls", [])
        if isinstance(control, dict)
    }
    all_records = demo1a_applicability_resolution.resolve_every_control(
        ems_commit=ems_commit, ems_repository_root=ems_repository_root
    )
    return tuple(record for record in all_records if record.get("control_id") in profiled_ids)


def _run_root_is_available(run_root: Path) -> bool:
    """`run_root` does not exist, or exists as an empty directory."""
    if not run_root.exists():
        return True
    return run_root.is_dir() and not any(run_root.iterdir())


# `_COLLECTORS_BY_CONTROL`: the approved profile's 21 controls, each mapped explicitly to its own
# `demo1a_control_collectors.collector_ems_ctrl_NNN` function -- referenced by name, never through
# `getattr`/`globals` (D30-09's pre-registered design). `test_the_collector_table_is_derived_from_
# the_binding_table` proves the keys equal `demo1a_control_collectors.CONTROL_BINDINGS`'s own ids
# and each value `is` the collectors module's own function for that id.
_COLLECTORS_BY_CONTROL: Final[dict[str, Callable[[dict, object], dict]]] = {
    "EMS-CTRL-009": demo1a_control_collectors.collector_ems_ctrl_009,
    "EMS-CTRL-010": demo1a_control_collectors.collector_ems_ctrl_010,
    "EMS-CTRL-011": demo1a_control_collectors.collector_ems_ctrl_011,
    "EMS-CTRL-012": demo1a_control_collectors.collector_ems_ctrl_012,
    "EMS-CTRL-013": demo1a_control_collectors.collector_ems_ctrl_013,
    "EMS-CTRL-014": demo1a_control_collectors.collector_ems_ctrl_014,
    "EMS-CTRL-015": demo1a_control_collectors.collector_ems_ctrl_015,
    "EMS-CTRL-017": demo1a_control_collectors.collector_ems_ctrl_017,
    "EMS-CTRL-018": demo1a_control_collectors.collector_ems_ctrl_018,
    "EMS-CTRL-019": demo1a_control_collectors.collector_ems_ctrl_019,
    "EMS-CTRL-020": demo1a_control_collectors.collector_ems_ctrl_020,
    "EMS-CTRL-021": demo1a_control_collectors.collector_ems_ctrl_021,
    "EMS-CTRL-022": demo1a_control_collectors.collector_ems_ctrl_022,
    "EMS-CTRL-030": demo1a_control_collectors.collector_ems_ctrl_030,
    "EMS-CTRL-033": demo1a_control_collectors.collector_ems_ctrl_033,
    "EMS-CTRL-039": demo1a_control_collectors.collector_ems_ctrl_039,
    "EMS-CTRL-042": demo1a_control_collectors.collector_ems_ctrl_042,
    "EMS-CTRL-052": demo1a_control_collectors.collector_ems_ctrl_052,
    "EMS-CTRL-062": demo1a_control_collectors.collector_ems_ctrl_062,
    "EMS-CTRL-075": demo1a_control_collectors.collector_ems_ctrl_075,
    "EMS-CTRL-079": demo1a_control_collectors.collector_ems_ctrl_079,
}


def _immediate_refusal(
    *, exit_code: int, run_refusal: str | None, stage_refusal: str | None
) -> dict:
    """The result of a refusal reached before any fetch is issued: nothing written, no fetch of
    any kind. `RetainingFetch` may already be built (the head-commit and P30R3-WR-01 pre-GET
    input refusals come after it), but it has issued nothing and created nothing on disk."""
    return {
        "package": None,
        "written": False,
        "package_sha256": None,
        "exit_code": exit_code,
        "stage_refusal": stage_refusal,
        "run_refusal": run_refusal,
        "acquisition_primary_reason": None,
        "retained_artifact_ids": (),
    }


def run_live_assessment(
    *,
    target_contract: dict,
    profile: dict,
    registry: Mapping[tuple[str, str, str], object],
    fetch: Callable[[str], object],
    repository_acquisition_paths: tuple[str, ...],
    run_root: Path,
    clock: ClockProvider,
    ems_repository_root: Path,
) -> dict:
    """D30-09's run composition (second half): the live resolver, the Phase 23 profile gate, the
    live seams over one `RetainingFetch`, `acquire_live_evidence`, the demo1a collectors and
    evaluators, and the retained-response writer -- validated against the live package schema and
    written only when it validates.

    Keyword-only, exactly these eight parameters (no token, credential or environment parameter --
    `test_the_run_entry_accepts_no_token_or_environment_argument`). Returns exactly `{"package",
    "written", "package_sha256", "exit_code", "stage_refusal", "run_refusal",
    "acquisition_primary_reason", "retained_artifact_ids"}`.

    In order (the plan's own pre-registered design, with the review rounds' additions): a start
    clock that raises refuses `EXIT_RUN_FAILED` with `RUN_UNCLASSIFIED_FAILURE` as `run_refusal`,
    nothing written, no fetch (P30R3-IN-01); a malformed start instant refuses
    `EXIT_RUN_CLOCK_REFUSED`/`RUN_CLOCK_INVALID`, nothing written, no fetch; a schema-invalid
    `target_contract` refuses `EXIT_CONTRACT_INVALID`/`LIVE_TARGET_CONTRACT_INVALID`, nothing
    written, no fetch; a non-empty `run_root` refuses `EXIT_SEAL_REFUSED`/`RUN_ROOT_NOT_EMPTY`,
    nothing written, no fetch. Every later read goes through one `RetainingFetch`. A failure to
    read this repository's own HEAD refuses `EXIT_RUN_FAILED` with `RUN_UNCLASSIFIED_FAILURE` as
    `run_refusal`, nothing written, no fetch (WR-01). The Phase 23 profile gate, then the pre-GET
    input check, then the live target resolver run in one `try` -- the network-free steps first,
    so a profile refusal is reached before any GET (WR-04). The pre-GET input check runs the
    provider's own constructor over `repository_acquisition_paths` at the contract's sha, and the
    applicability resolution over `ems_repository_root`; a bad value refuses `EXIT_RUN_FAILED`
    with `RUN_UNCLASSIFIED_FAILURE` as `stage_refusal`, nothing written, no fetch (P30R3-WR-01).
    Because it precedes the resolver, a run whose target would be refused and whose input is also
    bad now gives that exit 14 with no package, not exit 6 with one (accepted, DI-30-R4-01). A
    target refusal is `EXIT_TARGET_REFUSED` with its own code; an unavailable transport read is
    `EXIT_TARGET_UNAVAILABLE`/`TARGET_RESOLUTION_UNAVAILABLE` with the read error as detail; a
    profile refusal is `EXIT_PROFILE_REFUSED` with its own code; a retention failure during either
    read is `EXIT_SEAL_REFUSED` with its own code. Each is recorded as a known limitation in
    demo1a's refusal-limitation shape, and collection and evaluation are skipped -- a governed,
    schema-valid package is still assembled and written, never a silent absence (TRANSPORT-05).

    Otherwise the two live seams are built over the gated documents and `retaining`,
    `acquire_live_evidence` runs. An acquisition refusal (any provider `read_error`) is
    `EXIT_ACQUISITION_REFUSED` with the chain's primary code as `stage_refusal`, recorded as a known
    limitation naming every failing code and each provider's classified read error; collection
    and evaluation are skipped and the governed package is still written (CR-01, TRANSPORT-05).
    Otherwise each of `_COLLECTORS_BY_CONTROL`'s 21 collectors runs in
    `demo1a_control_collectors.CONTROL_BINDINGS` order, applicability is derived from the gated
    profile's own EMS pin, `evaluate_every_control` runs, and WR-06's incompleteness rule applies
    (`EXIT_EVALUATION_INCOMPLETE`/`EVALUATION_INPUT_INCOMPLETE`). `control_results` are exactly the
    evaluator's own, unchanged (`test_the_run_assigns_no_outcome_of_its_own`, the D30-11 earning
    test). A malformed finish instant refuses `EXIT_RUN_CLOCK_REFUSED`, nothing further written.
    An exception after the GETs -- in the success tail, the tally or the package assembly -- is
    `EXIT_RUN_FAILED`/`RUN_UNCLASSIFIED_FAILURE` over an empty result set, and the governed
    package is still written wherever it can be assembled (R2-WR-01). A raising finish clock
    writes no package and reports `RUN_UNCLASSIFIED_FAILURE` as `run_refusal`: no instant is ever
    substituted (DI-30-R2-01). Its exit code is an earlier stage's own exit code, with that
    stage's code kept as `stage_refusal`, when a stage already refused, and `EXIT_RUN_FAILED` only
    when none did (P30R3-WR-03, DI-30-R4-01).

    The twelve-section package is then assembled and `write_live_package` is called; a write
    refusal is reported beside, never instead of, an earlier stage refusal -- the stage's own exit
    code and code always govern when both occur, as they do over a raising finish clock. The one
    exception is a finish instant that is returned but malformed: that is always
    `EXIT_RUN_CLOCK_REFUSED` with `RUN_CLOCK_INVALID` as `run_refusal` and no package, an earlier
    stage's code kept only as `stage_refusal`.
    """
    # P30R3-IN-01 (Phase 30 review, round 3): a raising start clock is refused before any GET, in
    # the shape DI-30-R2-01 ruled for a raising finish clock -- EXIT_RUN_FAILED with
    # RUN_UNCLASSIFIED_FAILURE as `run_refusal`, no package -- never a crash.
    try:
        start_reading = clock()
    except Exception:  # noqa: BLE001 -- P30R3-IN-01: a refusal before any GET, never a crash
        return _immediate_refusal(
            exit_code=EXIT_RUN_FAILED, run_refusal=RUN_UNCLASSIFIED_FAILURE, stage_refusal=None
        )
    started_at_utc = _valid_instant(start_reading)
    if started_at_utc is None:
        return _immediate_refusal(
            exit_code=EXIT_RUN_CLOCK_REFUSED, run_refusal=RUN_CLOCK_INVALID, stage_refusal=None
        )

    if demo1b_contracts.live_target_contract_errors(target_contract):
        return _immediate_refusal(
            exit_code=EXIT_CONTRACT_INVALID,
            run_refusal=None,
            stage_refusal=LIVE_TARGET_CONTRACT_INVALID,
        )

    run_root = Path(run_root)
    if not _run_root_is_available(run_root):
        return _immediate_refusal(
            exit_code=EXIT_SEAL_REFUSED, run_refusal=None, stage_refusal=RUN_ROOT_NOT_EMPTY
        )

    retaining = demo1b_retained_response_writer.RetainingFetch(fetch, root=run_root)

    try:
        hayes_commit = demo1a_git_reader.resolve_head_commit(repository_root=REPOSITORY_ROOT)
    except Exception:  # noqa: BLE001 -- WR-01: a classified refusal, never a crash
        return _immediate_refusal(
            exit_code=EXIT_RUN_FAILED, run_refusal=RUN_UNCLASSIFIED_FAILURE, stage_refusal=None
        )

    control_results: tuple[dict, ...] = ()
    evidence_records: tuple[dict, ...] = ()
    unresolved_conditions: tuple[dict, ...] = ()
    human_review_conditions: tuple[dict, ...] = ()
    known_limitations: list[dict] = list(LIVE_BASE_KNOWN_LIMITATIONS)
    stage_exit_code = EXIT_OK
    stage_refusal: str | None = None
    acquisition_primary_reason: str | None = None
    classification_failure: str | None = None

    try:
        # WR-04 (Phase 30 review): the network-free profile gate runs first, so an unapproved or
        # mis-pinned profile refuses before any GET is issued or retained.
        approved_profile = demo1a_profile_approval_gate.require_approved_profile(
            profile, repository_root=REPOSITORY_ROOT, reachable_from=hayes_commit
        )
        # P30R3-WR-01 (Phase 30 review, round 3): the two caller inputs no GET is needed to
        # check -- `repository_acquisition_paths` and `ems_repository_root` -- are checked here,
        # by exactly the code the later stages run on them (the provider's own constructor, which
        # does no I/O, at the schema-pinned contract sha; and the applicability resolution's own
        # body), so a bad value refuses before any GET is issued or retained, with the exit code
        # and code it reached only after the GETs before: EXIT_RUN_FAILED and
        # RUN_UNCLASSIFIED_FAILURE, nothing written.
        try:
            demo1b_live_repository_evidence_provider.LiveRepositoryEvidenceSource(
                fetch=retaining,
                commit_sha=target_contract["repository"]["commit_sha"],
                acquisition_paths=repository_acquisition_paths,
            )
            _resolve_profiled_applicability(
                approved_profile, ems_repository_root=ems_repository_root
            )
        except Exception:  # noqa: BLE001 -- P30R3-WR-01: a refusal before any GET, never a crash
            return _immediate_refusal(
                exit_code=EXIT_RUN_FAILED,
                run_refusal=None,
                stage_refusal=RUN_UNCLASSIFIED_FAILURE,
            )
        resolved_target = demo1b_live_target_resolution.require_resolved_live_target(
            target_contract, registry=registry, fetch=retaining
        )
    except demo1b_live_target_resolution.LiveTargetResolutionRefusedError as exc:
        stage_exit_code = EXIT_TARGET_REFUSED
        stage_refusal = exc.code
        known_limitations.append(_refusal_known_limitation(exc.code, exc.detail))
    except demo1b_live_target_resolution.LiveTargetResolutionUnavailableError as exc:
        stage_exit_code = EXIT_TARGET_UNAVAILABLE
        stage_refusal = TARGET_RESOLUTION_UNAVAILABLE
        known_limitations.append(
            _refusal_known_limitation(TARGET_RESOLUTION_UNAVAILABLE, exc.read_error)
        )
    except demo1a_profile_approval_gate.ProfileApprovalRefusedError as exc:
        stage_exit_code = EXIT_PROFILE_REFUSED
        stage_refusal = exc.code
        known_limitations.append(_refusal_known_limitation(exc.code, exc.detail))
    except demo1b_retained_response_writer.RetainedWriteRefusedError as exc:
        stage_exit_code = EXIT_SEAL_REFUSED
        stage_refusal = exc.code
        known_limitations.append(_refusal_known_limitation(exc.code, exc.detail))
    except Exception as exc:  # noqa: BLE001 -- WR-01: a governed stop, never a crash
        stage_exit_code = EXIT_RUN_FAILED
        stage_refusal = RUN_UNCLASSIFIED_FAILURE
        known_limitations.append(
            _refusal_known_limitation(
                RUN_UNCLASSIFIED_FAILURE,
                f"{type(exc).__name__} raised during target resolution or profile approval",
            )
        )
    else:
        # WR-01: everything after resolution runs inside one catch-all, so an unexpected
        # exception is a governed stop recorded in the written package, never a crash.
        provider_envelopes: dict[str, object] = {}
        control_evidence: list[dict] = []
        evaluated: dict = {}
        evaluated_results: tuple[dict, ...] = ()
        evaluated_evidence_records: tuple[dict, ...] = ()
        evaluated_conditions: tuple[tuple[dict, ...], tuple[dict, ...]] = ((), ())
        problems: tuple = ()
        expected = 0
        acquisition_refused = False
        run_failure: str | None = None
        try:

            def _profile_seam() -> dict:
                return approved_profile

            def _target_seam() -> dict:
                return {
                    "refusal": resolved_target["refusal"],
                    "repository_name": resolved_target["repository_name"],
                    "commit_sha": resolved_target["commit_sha"],
                }

            repository_evidence_provider = (
                demo1b_live_repository_evidence_provider.LiveRepositoryEvidenceSource(
                    fetch=retaining,
                    commit_sha=resolved_target["commit_sha"],
                    acquisition_paths=repository_acquisition_paths,
                )
            )
            platform_evidence_provider = (
                demo1b_live_platform_evidence_provider.LivePlatformEvidenceSource(
                    fetch=retaining, commit_sha=resolved_target["commit_sha"]
                )
            )
            # CR-01: each provider's own envelope is kept, so an acquisition refusal can name the
            # classified read error it stopped on (the chain's result carries only the code).
            def _envelope_keeping_seam(
                name: str, provider: Callable[[], object]
            ) -> Callable[[], object]:
                def _seam() -> object:
                    envelope = provider()
                    provider_envelopes[name] = envelope
                    return envelope

                return _seam

            acquisition_result = acquire_live_evidence(
                profile_provider=_profile_seam,
                target_provider=_target_seam,
                repository_evidence_provider=_envelope_keeping_seam(
                    "repository", repository_evidence_provider
                ),
                platform_evidence_provider=_envelope_keeping_seam(
                    "platform", platform_evidence_provider
                ),
            )
            acquisition_primary_reason = acquisition_result["primary_reason"]
            acquisition_refused = acquisition_result["state"] == ACQUISITION_STATE_REFUSED

            if not acquisition_refused:
                entries_by_control = _profile_entries_by_control(approved_profile)
                for control_id, _collector_id, _evaluator_id in (
                    demo1a_control_collectors.CONTROL_BINDINGS
                ):
                    profile_entry = entries_by_control.get(control_id)
                    control_evidence.append(
                        _COLLECTORS_BY_CONTROL[control_id](acquisition_result, profile_entry)
                    )
                applicability_records = _applicability_records_for(
                    approved_profile, ems_repository_root=ems_repository_root
                )
                evaluated = demo1a_control_evaluators.evaluate_every_control(
                    collected=tuple(control_evidence), applicability_records=applicability_records
                )
                problems = tuple(evaluated.get("input_problems") or ())
                expected = len(control_evidence)
                evaluated_results = tuple(evaluated["control_results"])
                # R2-WR-01: the success tail's own reads run inside this catch-all too.
                evaluated_evidence_records = _evidence_records_of(tuple(control_evidence))
                evaluated_conditions = _split_conditions(
                    evaluated_results, evaluated["unresolved_conditions"]
                )
        except Exception as exc:  # noqa: BLE001 -- WR-01: a governed stop, never a crash
            run_failure = type(exc).__name__

        # P30R3-WR-02 (Phase 30 review, round 3): the classification below runs after every GET,
        # so it is a governed stop too -- an exception here is recorded by `_record_late_failure`
        # (R2-WR-01's rule) and the package is still written, never a crash.
        try:
            if run_failure is not None:
                stage_exit_code = EXIT_RUN_FAILED
                stage_refusal = RUN_UNCLASSIFIED_FAILURE
                known_limitations.append(
                    _refusal_known_limitation(
                        RUN_UNCLASSIFIED_FAILURE,
                        f"{run_failure} raised during evidence acquisition or evaluation",
                    )
                )
            elif acquisition_refused:
                # CR-01 / TRANSPORT-05: a governed stop, never absence. Collection and evaluation
                # are skipped, exactly as for a target refusal, and the stop is recorded with every
                # failing chain code and each provider's own classified read error.
                stage_exit_code = EXIT_ACQUISITION_REFUSED
                stage_refusal = acquisition_primary_reason
                read_errors = [
                    f"{name} read_error: {envelope['read_error']}"
                    for name, envelope in sorted(provider_envelopes.items())
                    if isinstance(envelope, dict) and isinstance(envelope.get("read_error"), str)
                ]
                detail = "; ".join(
                    [f"failing checks: {', '.join(acquisition_result['reasons'])}", *read_errors]
                )
                known_limitations.append(
                    _refusal_known_limitation(str(acquisition_primary_reason), detail)
                )
            elif problems or len(evaluated_results) != expected:
                stage_exit_code = EXIT_EVALUATION_INCOMPLETE
                stage_refusal = EVALUATION_INPUT_INCOMPLETE
                problem_text = (
                    "; ".join(str(problem) for problem in problems)
                    if problems
                    else "none reported"
                )
                known_limitations.append(
                    _refusal_known_limitation(
                        EVALUATION_INPUT_INCOMPLETE,
                        f"evaluated {len(evaluated_results)} of {expected} collected "
                        f"control-evidence bundles; input problems: {problem_text}",
                    )
                )
            else:
                evidence_records = evaluated_evidence_records
                control_results = evaluated_results
                unresolved_conditions, human_review_conditions = evaluated_conditions
        except Exception as exc:  # noqa: BLE001 -- P30R3-WR-02: a governed stop, never a crash
            classification_failure = (
                f"{type(exc).__name__} raised while classifying the evaluation result"
            )
            # P30R4-WR-01 (DI-30-R4-01, "Keep 13, record both"): a branch sets its exit code and
            # stage code before it appends its own limitation, so a raise in between leaves the
            # code set with no limitation naming it. The exit code and stage code stand, and the
            # package also records that stage's own code, next to the RUN_UNCLASSIFIED_FAILURE
            # limitation `_record_late_failure` adds below. The detail is fixed text, never the
            # branch's own detail -- building that may be exactly what raised.
            try:
                recorded_codes = {
                    entry.get("limitation_code")
                    for entry in known_limitations
                    if isinstance(entry, dict)
                }
                if (
                    stage_exit_code != EXIT_OK
                    and _is_non_empty_str(stage_refusal)
                    and stage_refusal != RUN_UNCLASSIFIED_FAILURE
                    and stage_refusal not in recorded_codes
                ):
                    known_limitations.append(
                        _refusal_known_limitation(
                            str(stage_refusal),
                            f"detail unavailable: {classification_failure}",
                        )
                    )
            except Exception:  # noqa: BLE001, S110 -- RUN_UNCLASSIFIED_FAILURE is still recorded
                pass

    # R2-WR-01 (Phase 30 review, round 2): every step after the GETs is a governed stop. An
    # exception while tallying or assembling the package records
    # RUN_UNCLASSIFIED_FAILURE (exit EXIT_RUN_FAILED unless an earlier stage's own code already
    # governs), falls back to an empty result set, and the package is still written wherever the
    # writer can write it -- never a crash that consumes the run with no record.
    def _record_late_failure(failure: str) -> None:
        nonlocal stage_exit_code, stage_refusal, control_results, evidence_records
        nonlocal unresolved_conditions, human_review_conditions, per_state_counts, run_status
        if stage_exit_code == EXIT_OK:
            stage_exit_code = EXIT_RUN_FAILED
            stage_refusal = RUN_UNCLASSIFIED_FAILURE
        control_results = ()
        evidence_records = ()
        unresolved_conditions = ()
        human_review_conditions = ()
        per_state_counts = _per_state_counts_of(())
        run_status = _EMPTY_RUN_STATUS
        known_limitations.append(_refusal_known_limitation(RUN_UNCLASSIFIED_FAILURE, failure))

    per_state_counts: dict[str, int] = {}
    run_status = _EMPTY_RUN_STATUS
    if classification_failure is not None:
        _record_late_failure(classification_failure)
    try:
        per_state_counts = _per_state_counts_of(control_results)
        run_status = demo1a_control_evaluators.run_status_of(control_results)
    except Exception as exc:  # noqa: BLE001 -- R2-WR-01: a governed stop, never a crash
        _record_late_failure(f"{type(exc).__name__} raised while tallying the control results")

    try:
        finish_reading = clock()
    except Exception:  # noqa: BLE001 -- DI-30-R2-01: a governed stop, never a crash
        # DI-30-R2-01 (developer ruling): a raising finish clock writes no package, with
        # RUN_UNCLASSIFIED_FAILURE as `run_refusal`. The run never records an instant it did not
        # measure; the retained responses stay on disk. P30R3-WR-03 (DI-30-R4-01, "Earlier
        # stage's code"): when an earlier stage already refused, that stage's own exit code and
        # stage code govern; only when none did is the exit code EXIT_RUN_FAILED.
        return {
            "package": None,
            "written": False,
            "package_sha256": None,
            "exit_code": stage_exit_code if stage_exit_code != EXIT_OK else EXIT_RUN_FAILED,
            "stage_refusal": stage_refusal,
            "run_refusal": RUN_UNCLASSIFIED_FAILURE,
            "acquisition_primary_reason": acquisition_primary_reason,
            "retained_artifact_ids": tuple(retaining.artifact_ids),
        }
    finished_at_utc = _valid_instant(finish_reading)
    if finished_at_utc is None:
        return {
            "package": None,
            "written": False,
            "package_sha256": None,
            "exit_code": EXIT_RUN_CLOCK_REFUSED,
            "stage_refusal": stage_refusal,
            "run_refusal": RUN_CLOCK_INVALID,
            "acquisition_primary_reason": acquisition_primary_reason,
            "retained_artifact_ids": tuple(retaining.artifact_ids),
        }

    def _assemble_package() -> dict:
        input_digest = demo1a_run_entrypoint.build_input_digest(
            target_contract=target_contract, profile=profile, evidence_records=evidence_records
        )
        run_id = demo1a_run_entrypoint.build_run_id(
            started_at_utc=started_at_utc, input_digest=input_digest
        )
        return {
            "schema_version": "1.0.0",
            "package_kind": LIVE_PACKAGE_KIND,
            "run_manifest": _run_manifest_of(
                run_id=run_id,
                started_at_utc=started_at_utc,
                finished_at_utc=finished_at_utc,
                hayes_commit=hayes_commit,
            ),
            "target_binding": _target_binding_of(target_contract),
            "authority_binding": _authority_binding_of(profile),
            "evidence_records": list(evidence_records),
            "control_results": list(control_results),
            "per_state_counts": per_state_counts,
            "run_status": run_status,
            "unresolved_conditions": list(unresolved_conditions),
            "human_review_conditions": list(human_review_conditions),
            "known_limitations": known_limitations,
        }

    try:
        package = _assemble_package()
    except Exception as exc:  # noqa: BLE001 -- R2-WR-01: a governed stop, never a crash
        _record_late_failure(f"{type(exc).__name__} raised while assembling the package")
        try:
            package = _assemble_package()
        except Exception:  # noqa: BLE001 -- R2-WR-01: nothing the writer could write
            return {
                "package": None,
                "written": False,
                "package_sha256": None,
                "exit_code": stage_exit_code,
                "stage_refusal": stage_refusal,
                "run_refusal": None,
                "acquisition_primary_reason": acquisition_primary_reason,
                "retained_artifact_ids": tuple(retaining.artifact_ids),
            }

    seal_exit_code = EXIT_OK
    written = False
    package_sha256: str | None = None
    try:
        seal = demo1b_retained_response_writer.write_live_package(package, root=run_root)
        written = True
        package_sha256 = seal["package_sha256"]
    except demo1b_retained_response_writer.RetainedWriteRefusedError as exc:
        seal_exit_code = EXIT_SEAL_REFUSED
        if stage_exit_code == EXIT_OK:
            stage_refusal = exc.code
    except Exception:  # noqa: BLE001 -- WR-01: a classified refusal, never a crash
        seal_exit_code = EXIT_RUN_FAILED
        if stage_exit_code == EXIT_OK:
            stage_refusal = RUN_UNCLASSIFIED_FAILURE

    exit_code = stage_exit_code if stage_exit_code != EXIT_OK else seal_exit_code

    return {
        "package": package,
        "written": written,
        "package_sha256": package_sha256,
        "exit_code": exit_code,
        "stage_refusal": stage_refusal,
        "run_refusal": None,
        "acquisition_primary_reason": acquisition_primary_reason,
        "retained_artifact_ids": tuple(retaining.artifact_ids),
    }


# Each declared run capability paired with the test that gates it, checked by `ast` against the
# real top-level `def`s of `tests/test_demo1b_live_assessment_run.py`:
# `test_every_declared_run_capability_control_names_a_gate_that_exists`.
RUN_CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    ("run_live_assessment", "test_a_recorded_live_run_writes_a_valid_live_package"),
    (
        "LIVE_TARGET_CONTRACT_INVALID",
        "test_an_invalid_live_contract_writes_nothing",
    ),
    ("RUN_ROOT_NOT_EMPTY", "test_a_non_empty_run_root_is_refused_before_any_fetch"),
    ("RUN_CLOCK_INVALID", "test_a_malformed_clock_instant_writes_nothing"),
    (
        "TARGET_RESOLUTION_UNAVAILABLE",
        "test_an_unavailable_target_read_is_a_governed_stop",
    ),
    (
        "EXIT_ACQUISITION_REFUSED",
        "test_an_acquisition_rate_limit_is_a_governed_stop_with_its_own_exit_code",
    ),
    (
        "RUN_UNCLASSIFIED_FAILURE",
        "test_an_unclassified_failure_is_a_governed_stop_never_a_crash",
    ),
    (
        "_COLLECTORS_BY_CONTROL",
        "test_the_collector_table_is_derived_from_the_binding_table",
    ),
)
