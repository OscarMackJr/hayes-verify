"""ACQUIRE-01/ACQUIRE-03's evidence-acquisition orchestrator: a pure, capability-free composition
of two provider seams.

**The entry point's name and this module's name are fixed by D24-01, and the reason is measured.**
The natural name for this function -- the gathering verb applied to repository evidence -- is one of
the five **banned discovery tokens**, because `demo0_component_discovery.py` classifies components
on exactly those tokens by scanning file *content*, so a new module carrying one silently
reclassifies an AUTH-04 component. The token already occurred eleven times across six files before
this phase began. `acquire_repository_evidence`, in
`demo1a_evidence_acquisition.py`, is the developer's own ruled spelling, and no name, constant,
comment or docstring in this file may spell the banned one.

**Purity, and the two checks that enforce it.** This module's import closure is `__future__` and
`typing` alone. It reaches the approved profile, the resolved target, the repository-evidence seam
and the platform-evidence seam **only** through the four injected zero-argument `Protocol` seams
declared below; it imports neither provider, nor the target resolver, nor the Phase 23 approval
gate, nor the contracts module. The two enforcing checks are
`test_evidence_acquisition_import_closure_is_allowlisted` and
`test_evidence_acquisition_does_not_import_its_providers`, both in
`tests/test_demo1a_evidence_acquisition.py`. Neither alone establishes that this module holds no
capability: an import-closure check does not see a seam typed `(path: Path)` that reads a file, so
the zero-argument seam contract -- proven by
`test_every_acquisition_seam_call_signature_is_zero_argument` -- is the other half of that claim.

**D24-06 bounds the acquisition scope, in full.** The approved profile's twenty-one controls span
six evidence-source classes. This orchestrator acquires evidence for exactly two,
`EMS_REPOSITORY_EVIDENCE` (fifteen controls) and `EMS_PLATFORM_EVIDENCE` (two). The remaining four
-- EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 -- have **no acquisition attempted**
and **no refusal code of their own**: none of the nine codes below names any of them or their
classes. Those four resolve `UNSUPPORTED` through the *existing* authority-absent fallback,
`demo1a_profile_approval_gate.outcome_when_authority_absent`, which this module cannot and must not
import -- so the check that proves that resolution,
`test_the_four_other_class_controls_resolve_through_the_existing_authority_absent_fallback`, lives
in the test module rather than here. Phase 24 builds two acquisition paths, not six; no plan in this
phase may widen that, and none may treat the four as a refusal path.

**The class boundary is enforced on the record side as well, and that is not a code for the four.**
`EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE` refuses an acquisition whose returned records carry an
evidence-source class outside `ACQUIRED_EVIDENCE_SOURCE_CLASSES`. It names no control and no class,
and it is not a refusal path for the four: what it forbids is a *record* of an out-of-scope class
entering an acquisition this module composed, which is a statement about what the two seams return,
not about which controls are acquired for. Until this position existed the boundary held by the
providers' good behaviour rather than by this module's enforcement, and a single report could say
`acquisition_attempted: False` for a control while handing downstream a record of that control's own
class, attributed to nothing. `test_an_out_of_scope_evidence_class_refuses_the_acquisition` drives
it and `test_the_evidence_record_class_out_of_scope_check_is_load_bearing` is its firing leg.

**An acquisition gap is carried through, never dropped.** The repository seam reports a declared
evidence path that is absent at the contracted commit in its envelope's `missing_paths`, leaving
`read_error` at `None`; that seam's own docstring states why, in its own words -- silently dropping
such a path "is how an acquisition gap becomes an evaluation conclusion in a later phase". This
module reads that member, keeps it in the assembled state as `repository_missing_paths`, and returns
it under `missing_paths` on **every** path, refused or acquired: a disclosure a caller cannot see is
the same as no disclosure at all. It is deliberately **not** a refusal of its own. Making a partial
gap a governed stop is a developer ruling this module may not take on its own, and the honest record
of a ruling not given is this sentence rather than an invented code. An acquisition that produced no
record *at all* is a different statement, and that one does stop, at `EVIDENCE_NOTHING_ACQUIRED`.
`test_a_declared_path_missing_at_the_contracted_commit_is_surfaced` is the enforcing check.

**This module assigns no outcome.** `ACQUISITION_STATE_ACQUIRED` and `ACQUISITION_STATE_REFUSED`
describe whether an acquisition happened; neither is a per-control result. A profiled control's own
declared `when_authority_absent` value is *carried through* from the profile dict at run time under
the key `declared_when_authority_absent`, whose name says exactly that: this module reports what the
profile declares and resolves nothing.

**Stated limit, recorded honestly.** Phase 24 acquires per evidence-source class, not per control.
`acquired_controls` associates a control with every record of that control's *class*, which is
coarser than a per-control association; deciding which record answers which control is a collector
concern and belongs to Phase 25 (EVALUATE-01). Nothing here claims per-control coverage.
`test_the_module_docstring_names_both_enforcing_checks` asserts this limit is still stated, so the
claim cannot quietly widen.

Import allowlist: `__future__` and `typing`. Nothing else -- no `json`, no `hashlib`, no `pathlib`,
no `re`, and no first-party import of any kind. Anything needing capability belongs in a provider.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_evidence_acquisition.py
"""

from __future__ import annotations

from typing import Final, Protocol

MODULE_NAME: Final[str] = "demo1a_evidence_acquisition"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "FIXTURES_ONLY"

# D24-06, binding on every plan in this phase. Exactly two evidence-source classes are acquired
# for. The approved profile's four other-class controls -- EMS-CTRL-030 (service),
# EMS-CTRL-052 (organizational), EMS-CTRL-062 (application) and EMS-CTRL-075 (EMS) -- have no
# acquisition attempted here and no refusal code of their own; they resolve through the existing
# authority-absent fallback in the Phase 23 gate. No plan in this phase may widen this tuple to a
# third class, and a later phase that needs one must obtain a fresh developer ruling.
ACQUIRED_EVIDENCE_SOURCE_CLASSES: Final[tuple[str, ...]] = (
    "EMS_REPOSITORY_EVIDENCE",
    "EMS_PLATFORM_EVIDENCE",
)

# Every evidence record's `source` carries this marker, so a record can never be read as live
# evidence downstream (the frozen `$defs/evidence_record` shape pins the same prefix).
FIXTURE_SOURCE_PREFIX: Final[str] = "fixture:"

# The frozen six required fields of `$defs/evidence_record`, in the schema's own order.
EVIDENCE_RECORD_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "evidence_record_id",
    "evidence_source_class",
    "source",
    "acquisition_method",
    "recorded_at_utc",
    "content_sha256",
)

# The lowercase hex alphabet a `content_sha256` may draw on, and its frozen length. Written as a
# literal digit string and checked by comprehension because `re` is outside this module's import
# closure.
_HEX_DIGITS: Final[str] = "0123456789abcdef"
_SHA256_HEX_LENGTH: Final[int] = 64

# The nine refusal codes, each a constant whose value equals its own name, in the chain's own
# order.
EVIDENCE_TARGET_NOT_RESOLVED: Final[str] = "EVIDENCE_TARGET_NOT_RESOLVED"
EVIDENCE_PROFILE_UNUSABLE: Final[str] = "EVIDENCE_PROFILE_UNUSABLE"
EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE: Final[str] = "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE"
EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE: Final[str] = "EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE"
EVIDENCE_NOTHING_ACQUIRED: Final[str] = "EVIDENCE_NOTHING_ACQUIRED"
EVIDENCE_RECORD_NOT_FIXTURE_MARKED: Final[str] = "EVIDENCE_RECORD_NOT_FIXTURE_MARKED"
EVIDENCE_RECORD_MALFORMED: Final[str] = "EVIDENCE_RECORD_MALFORMED"
EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE: Final[str] = "EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE"
EVIDENCE_RECORD_ID_NOT_UNIQUE: Final[str] = "EVIDENCE_RECORD_ID_NOT_UNIQUE"

# The enforced chain, walked first-match-wins. Positions 1 and 2 establish that there is anything
# to acquire *for* -- a target that resolved, and a profile that can be read as one. Positions 3
# and 4 establish that each seam answered at all. Position 5 establishes that the two seams between
# them returned at least one record: every record-level position below it is a loop over the merged
# tuple and is therefore vacuously true over an empty one, so without this position an acquisition
# that returned nothing at all would report `ACQUIRED` with three record checks recorded as
# "passed". Positions 6 through 9 check the records that came back, ordered from the cheapest and
# most consequential to the most derived: the fixture marker first, because it is what stops a
# record ever being read as live evidence; then the structural shape, the required fields and their
# value shapes; then the evidence-source class, placed after the shape so the field it reads has
# already been proved a non-empty string there; then the cross-record property, identifier
# uniqueness, which only has meaning once each record is individually well formed.
_ACQUISITION_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (EVIDENCE_TARGET_NOT_RESOLVED, "_target_resolved"),
    (EVIDENCE_PROFILE_UNUSABLE, "_profile_usable"),
    (EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE, "_repository_provider_answered"),
    (EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE, "_platform_provider_answered"),
    (EVIDENCE_NOTHING_ACQUIRED, "_at_least_one_record_was_acquired"),
    (EVIDENCE_RECORD_NOT_FIXTURE_MARKED, "_every_record_is_fixture_marked"),
    (EVIDENCE_RECORD_MALFORMED, "_every_record_is_well_formed"),
    (EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE, "_every_record_class_is_in_scope"),
    (EVIDENCE_RECORD_ID_NOT_UNIQUE, "_every_record_id_is_unique"),
)

# Derived from the enforced chain by comprehension, never a second literal (IN-01): the declared
# order **is** the enforced order by construction.
# `test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain` is the enforcing check.
ACQUISITION_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _predicate in _ACQUISITION_CHECKS
)

# Whether an acquisition happened. Neither value is a member of the package's per-control result
# vocabulary, and this module assigns no per-control result at all.
ACQUISITION_STATE_ACQUIRED: Final[str] = "ACQUIRED"
ACQUISITION_STATE_REFUSED: Final[str] = "REFUSED"


# ---------------------------------------------------------------------------------------------
# The four zero-argument seams
# ---------------------------------------------------------------------------------------------
#
# The zero-argument signature on every one of them is load-bearing, not stylistic. A seam typed
# `(path: Path)` that calls a filesystem method on its argument imports nothing forbidden and would
# pass an import-closure check today while handing this module full filesystem capability. The
# zero-argument contract is therefore what makes this module's purity claim *true* rather than
# merely *green*, and `test_every_acquisition_seam_call_signature_is_zero_argument` is its
# enforcing check.


class ProfileProvider(Protocol):
    """Zero-argument callable returning the developer-approved supported-control profile as a dict.

    Takes only `self`, for the reason stated above this block: a seam accepting a path would hold
    the capability this module claims not to have. The caller binds whatever reading the profile
    requires -- the repository root, the commit it must be reachable from, the Phase 23 gate itself
    -- before handing the seam over.

    Contract (read with `.get()`, copy nothing else):
        controls: list[dict], each carrying `control_id`, `evidence_source_classes` (exactly one
        member) and `when_authority_absent`.
    """

    def __call__(self) -> dict:
        ...


class TargetProvider(Protocol):
    """Zero-argument callable returning the resolved-target report as a dict.

    Takes only `self`, for the reason stated above this block.

    Contract (read with `.get()`, copy nothing else):
        refusal: str | None -- the target resolver's own refusal code, `None` when it resolved
        repository_name: str
        commit_sha: str
    """

    def __call__(self) -> dict:
        ...


class RepositoryEvidenceProvider(Protocol):
    """Zero-argument callable returning the repository-evidence seam's envelope as a dict.

    Takes only `self`, for the reason stated above this block: the contracted commit, the
    repository root and the declared evidence paths are all bound on the provider side, so this
    module never holds them.

    Contract (read with `.get()`, copy nothing else):
        records: sequence of evidence-record dicts
        missing_paths: sequence of str
        read_error: str | None

    All three members are read. `missing_paths` -- the declared evidence paths absent at the
    contracted commit -- is carried into the assembled state as `repository_missing_paths` and
    returned under `missing_paths` whether the acquisition is refused or acquired; it does not
    refuse on its own, for the reason the module docstring states. A member of it that is not a
    string is carried through as its `repr` rather than dropped, because dropping it would be this
    same defect at a smaller scale.
    """

    def __call__(self) -> dict:
        ...


class PlatformEvidenceProvider(Protocol):
    """Zero-argument callable returning the platform-evidence seam's envelope as a dict.

    Takes only `self`, for the reason stated above this block: the fixture directory is bound on
    the provider side, so this module never holds a path at all.

    Contract (read with `.get()`, copy nothing else):
        records: sequence of evidence-record dicts
        read_error: str | None
    """

    def __call__(self) -> dict:
        ...


def _call_seam(seam: object, unavailable_code: str) -> tuple[object, str | None]:
    """Exception-containing call wrapper: call `seam` and never let anything it raises escape.

    A provider exception reaching a pure orchestrator is the defect class this wrapper exists to
    close, so every `Exception` is contained. The returned detail is this module's own synthetic
    dict -- `provider_exception_type` or `provider_result_type` -- never raw provider output. A
    result that is not a dict is treated as the seam not having answered at all, and carries the
    same `unavailable_code`.

    `unavailable_code` is a parameter rather than a constant because four seams share this one
    wrapper and each has its own code; the caller names the code, and the code it names is a member
    of `ACQUISITION_REFUSAL_CODES`.
    """
    try:
        result = seam()  # type: ignore[operator]
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate
        return {"provider_exception_type": type(exc).__name__}, unavailable_code
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, unavailable_code
    return result, None


# ---------------------------------------------------------------------------------------------
# The chain's predicates. Every one is total: it is handed the same assembled `state` mapping and
# returns a bool for any shape of input, so a later position can never raise because an earlier one
# failed.
#
# Totality is a claim about the values a seam may *return*, not only about the exceptions it may
# raise. `_call_seam` contains the second and says nothing about the first: the four `Protocol`s
# type an envelope as `dict` and nothing more, so every member of one is an input to this module
# rather than an assumption of it. A record field carrying an unhashable value is the shape that
# makes this concrete -- `set()` over one raises `TypeError` -- and `_every_record_id_is_unique`
# names the guard that keeps it a governed refusal instead of a crash out of a pure module.
# ---------------------------------------------------------------------------------------------


def _is_non_empty_str(value: object) -> bool:
    """`value` is a string with at least one character."""
    return isinstance(value, str) and bool(value)


def _target_resolved(state: dict) -> bool:
    """The target seam answered, reported no refusal of its own, and named a repository and a
    commit. A target that did not resolve is the first thing that makes an acquisition pointless,
    which is why it is the chain's first position."""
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
    `evidence_source_classes` member. Nothing here judges the profile's approval -- that is the
    Phase 23 gate's job, on the provider side of the seam."""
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
    """The repository-evidence seam answered, reported no read error, and returned a record
    sequence. A seam that raised, returned a non-dict, or classified a read failure is reported
    here rather than silently producing an empty acquisition."""
    if state.get("repository_failure") is not None:
        return False
    envelope = state.get("repository")
    if not isinstance(envelope, dict):
        return False
    if envelope.get("read_error") is not None:
        return False
    return isinstance(envelope.get("records"), (tuple, list))


def _platform_provider_answered(state: dict) -> bool:
    """The platform-evidence seam answered, reported no read error, and returned a record
    sequence -- the same statement `_repository_provider_answered` makes about its own seam, kept
    as a separate code so the two channels can never be collapsed into one diagnosis."""
    if state.get("platform_failure") is not None:
        return False
    envelope = state.get("platform")
    if not isinstance(envelope, dict):
        return False
    if envelope.get("read_error") is not None:
        return False
    return isinstance(envelope.get("records"), (tuple, list))


def _at_least_one_record_was_acquired(state: dict) -> bool:
    """The two seams between them returned at least one record.

    Every record-level position after this one is a loop over the merged tuple, and a loop over an
    empty tuple returns `True` having examined nothing -- so without this position an acquisition
    that produced no evidence at all would be reported `ACQUIRED` with the marker, shape, class and
    uniqueness checks all recorded as answered `True`. That state is reachable through the shipped
    code and not only through a substituted seam: a repository seam bound to a commit where every
    declared evidence path is absent returns a clean, empty envelope with `read_error` of `None`
    and every declared path in `missing_paths`. An acquisition holding no evidence is a governed
    stop, never an empty success."""
    return bool(state.get("records"))


def _every_record_is_fixture_marked(state: dict) -> bool:
    """Every returned record's `source` begins with the fixture marker. This is the chain's
    cheapest and most consequential record check: an unmarked record is the one that could later be
    read as live evidence, which the whole milestone's scope forbids."""
    for record in state.get("records", ()):
        if not isinstance(record, dict):
            return False
        source = record.get("source")
        if not isinstance(source, str) or not source.startswith(FIXTURE_SOURCE_PREFIX):
            return False
    return True


def _every_record_is_well_formed(state: dict) -> bool:
    """Every returned record carries all six frozen fields as non-empty strings, and a
    `content_sha256` of exactly sixty-four lowercase hex characters. The hex test is a
    comprehension over a literal digit string, never a regular expression, because `re` is outside
    this module's import closure."""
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
    `ACQUIRED_EVIDENCE_SOURCE_CLASSES`.

    D24-06's two-class boundary, enforced on the record side rather than trusted to the two
    providers' good behaviour -- the "the design makes it impossible" argument CLAUDE.md's
    threat-model section rejects. A record of a third class reaching a package makes one report say
    that no acquisition was attempted for a control while carrying a record of that same control's
    class, attributed to nothing, and `acquired_classes` cannot show it because that measurement is
    filtered to the two in-scope classes. Total on its own: a record with no class, or one whose
    class is not a string, is simply not a member of the tuple. Placed after the structural
    position so the field it reads has already been proved a non-empty string there, which is a
    coupling worth stating rather than leaving for a reader to rediscover."""
    for record in state.get("records", ()):
        if not isinstance(record, dict):
            return False
        if record.get("evidence_source_class") not in ACQUIRED_EVIDENCE_SOURCE_CLASSES:
            return False
    return True


def _every_record_id_is_unique(state: dict) -> bool:
    """No two returned records share an `evidence_record_id`. Placed last because a duplicate
    identifier only has meaning once each record is individually well formed; placed at all because
    a shared identifier is how one record silently displaces another downstream.

    The string guard below is what makes this position total, and it is deliberately specific
    rather than a blanket `except`: `set()` over an unhashable identifier -- a list, a dict, a set
    -- raises `TypeError`, and a `TypeError` escaping a pure orchestrator is the inversion this
    module exists to prevent. A non-string identifier is refused here because an identifier that is
    not a string is not a unique one; the structural position above requires the same field to be a
    non-empty string, so the two positions agree and the refusal is governed rather than
    incidental. Nothing is swallowed -- every other shape of malformation still reaches the caller
    as its own code."""
    identifiers = [
        record.get("evidence_record_id")
        for record in state.get("records", ())
        if isinstance(record, dict)
    ]
    if not all(isinstance(identifier, str) for identifier in identifiers):
        return False
    return len(identifiers) == len(set(identifiers))


# ---------------------------------------------------------------------------------------------
# Pure assembly helpers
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
    """The `missing_paths` member of a seam envelope as a tuple, or `()` for any other shape.

    A member that is not a string is carried through as its `repr` rather than filtered out: this
    tuple is the acquisition-gap disclosure, and dropping an entry from a disclosure about dropped
    paths would be the same defect one level down. The count a caller reads is therefore always the
    count the seam reported."""
    if not isinstance(envelope, dict):
        return ()
    missing = envelope.get("missing_paths")
    if not isinstance(missing, (tuple, list)):
        return ()
    return tuple(path if isinstance(path, str) else repr(path) for path in missing)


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
    order.

    An acquired entry carries `acquisition_attempted` of `True` and the identifiers of every record
    of that control's *class* -- the coarseness the module docstring's stated limit records. An
    unacquired entry carries `acquisition_attempted` of `False` and the control's own declared
    `when_authority_absent` value, carried through from the profile under a key that says it is
    declared rather than resolved. This module resolves nothing.
    """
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
    order -- a measurement of what came back, never a restatement of the declaration."""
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
# The entry point (D24-01's fixed name)
# ---------------------------------------------------------------------------------------------


def acquire_repository_evidence(
    *,
    profile_provider: ProfileProvider,
    target_provider: TargetProvider,
    repository_evidence_provider: RepositoryEvidenceProvider,
    platform_evidence_provider: PlatformEvidenceProvider,
) -> dict:
    """This module's single public entry point. Keyword-only, four zero-argument seams, one dict
    return, and never a raise for a governance-relevant condition.

    Each seam is called exactly once, through `_call_seam`, so a fixture read cannot become
    non-deterministic and a future live transport cannot double a request;
    `test_the_seams_are_each_called_exactly_once` is the enforcing check. The four results are
    assembled into one `state` mapping -- everything the predicates read, and nothing else -- and
    `_ACQUISITION_CHECKS` is walked in order through `namespace = globals()`, so a rebinding of the
    tuple or of any predicate is observed at call time rather than frozen at import time.

    `primary_reason` is the **first** falsey predicate's code, first-match-wins. `reasons` is every
    falsey predicate's code in chain order, computed afterwards and offered for diagnosis only: it
    never displaces `primary_reason`, and `primary_reason` is never derived from it. `records` is
    the merged tuple, repository records first and platform records second, and is empty whenever
    the acquisition is refused -- a refused acquisition hands nothing downstream.

    `missing_paths` is the one returned member that is **not** emptied on refusal. It carries no
    evidence: it is the repository seam's own report of declared evidence paths absent at the
    contracted commit, and a caller reading a refusal needs it at least as much as one reading an
    acquisition. Emptying it would turn "fifteen declared paths absent" and "fifteen declared paths
    read" into byte-identical reports, which is the failure the repository seam wrote
    `test_a_declared_path_absent_at_the_contracted_commit_is_reported_not_dropped` against.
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
        "repository": repository_result,
        "repository_failure": repository_failure,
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
        "acquired_classes": _classes_present_in(returned_records),
        "acquired_controls": acquired_controls,
        "unacquired_controls": unacquired_controls,
    }
