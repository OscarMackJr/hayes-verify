"""D30-09's live evidence-acquisition orchestrator: the live counterpart of
`demo1a_evidence_acquisition.acquire_repository_evidence`, running the four injected live seams
through the same ten-position, first-match-wins chain and the same fourteen-key result shape.

**Purity, copied by pattern, never imported.** This module's import closure is `__future__` and
`typing` alone -- the same claim `demo1a_evidence_acquisition` makes, and enforced the same way:
`tests/test_demo1b_phase30_governance.py::test_every_phase_30_module_imports_only_its_pinned_
allowlist` pins the row `{from: {__future__, typing}}`. It reaches the resolved target, the
approved profile, the live repository-evidence seam and the live platform-evidence seam **only**
through the four injected zero-argument seams declared below; it imports neither
`demo1a_evidence_acquisition` nor either live provider nor the Phase 23 approval gate. The chain,
its predicates, `_call_seam` and the assembly helpers are reproduced here by pattern from
`demo1a_evidence_acquisition.py` -- never by importing that module -- because the two orchestrators
must be able to diverge (a live marker check instead of a fixture one) without one importing the
other's capability-free claim into question.

**The one thing that differs from the fixture orchestrator: the marker.** Every record a fixture
acquisition returns carries a marker this module's fixture counterpart pins to its own prefix; every
record a live acquisition returns must instead carry `LIVE_SOURCE_PREFIX`, checked at the same chain
position (7) the fixture orchestrator checks its own marker at. This module's prose and every name
it defines spell only that live marker and the acquisition vocabulary around it -- never the fixture
module's own token, and never either of Phase 15's banned discovery tokens (the gathering verb
applied to control evaluation, and the applicability-state name), consistent with P30-H13.

**At this plan, the module composes no run.** `acquire_live_evidence` is a pure function over four
injected seams, proven only against the recorded synthetic corpus
(`tests/fixtures/demo1b/transport/recorded_responses.json`) through `RecordedFetch`-backed live
provider instances -- never a live network call. 30-07 adds the run composition (the go/no-go gate,
the credential-reading entry command, and the write of the live assessment package) to this same
module; nothing here reads an environment variable, opens a socket, or writes a file.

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

Import allowlist: `__future__` and `typing`. Nothing else -- no `json`, no `hashlib`, no `re`, no
`pathlib`, and no first-party import of any kind.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_evidence_acquisition.py
"""

from __future__ import annotations

from typing import Final, Protocol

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
