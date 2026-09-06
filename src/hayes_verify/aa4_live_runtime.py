"""AA4 CTRL-039 live runtime: a pure, capability-free frozen-binding reconstructor.

Reconstructs the frozen AA4 target binding from committed Git objects handed over by an
injected `GitObjectProvider` seam, keeps a live environment source structurally distinct from
that binding, and emits a governed stop on revision mismatch, non-GET evidence request, and
reviewer/operator identity collision. `READY_STATIC` is an explicitly non-authorizing verdict --
it means the binding is reconstructible and every precondition verified under static mode, never
an authorization to acquire evidence or to dispatch anything (D-06).

Deliberate departures a reviewer must not read as oversights:
    - This module reaches Git only through the injected `GitObjectProvider` Protocol it defines
      below. It never imports `subprocess`. The real implementation lives in the separate,
      deliberately impure `src/hayes_verify/aa4_git_object_provider.py` (D2-07) and is injected,
      never imported here -- plan 02-05's `test_runtime_import_closure_is_allowlisted` asserts
      exactly that non-import.
    - The AA4 target tuple appears nowhere in this file as a literal, unlike
      `aa4_github_app_launcher.py`'s own frozen `APP_ID`/`INSTALLATION_ID`, because RUNTIME-03
      requires the tuple reconstructed from committed Git objects rather than copied from a
      narrative source -- plan 02-05's `test_no_target_literal_in_runtime_module` asserts that.
    - No governance condition raises. Every outcome -- including every failure -- is a returned
      dict so a downstream sealing step can capture it (D-05).
    - The frozen binding and the live environment source are two distinct types with disjoint
      field names, neither substitutable for the other. That is what "never conflated" means
      here (D2-11).
    - This module's public surface is the six-parameter `build_ctrl039_runtime_binding` plus the
      four public helpers (`reconstruct_frozen_target_binding`, `build_live_environment_source`,
      `build_evidence_request`, `describe_frozen_target_binding`,
      `describe_live_environment_source`). A reader looking for where the target tuple enters
      will find exactly one place: the provider seam.
"""

from __future__ import annotations

from typing import Final, NamedTuple, Protocol

MODULE_NAME: Final[str] = "aa4_live_runtime"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "STATIC"
CONTROL_IDENTITY: Final[str] = "CTRL-039"
LIVE_SOURCE_IDENTITY: Final[str] = "CTRL-039-LIVE-ENVIRONMENT"
BINDING_SOURCE_REF: Final[str] = "HEAD"
PERMITTED_EVIDENCE_METHODS: Final[tuple[str, ...]] = ("GET",)
CHECK_NAMES: Final[tuple[str, ...]] = (
    "tuple_reconstruction",
    "revision_match",
    "request_method",
    "identity_collision",
)
# Not part of the frozen tuple: this is the shape descriptor the reconstructor validates the
# parsed artifact's `target` object against, never a narrative-sourced target value.
TARGET_TUPLE_FIELDS: Final[tuple[str, ...]] = (
    "repository_registry_identity",
    "repository_identity",
    "immutable_repository_revision",
    "scope",
)

# Value constraints mirroring `schemas/aa4_ctrl039_target_binding.schema.json`, restated here as
# pure predicates because this module's import closure is exactly `__future__` + `typing` (D2-05)
# and so can reach neither `jsonschema` nor `re`.
#
# Restating a constraint is normally a smell. It is the lesser evil here, and the alternative was
# measured: nothing under `src/` referenced that schema at all, so every constraint it carries --
# 40-hex revision, `REPO-[0-9]{3}`, upper-snake scope, a 39-character reviewer allowlist,
# `additionalProperties: false` -- was inert on the reconstruction path. A committed blob
# violating five of them at once reconstructed with `codes == []` and reached READY_STATIC. The
# schema was enforced only by one test against one hardcoded path, while
# `GitObjectSnapshotProvider(artifact_path=...)` accepts any path.
#
# These predicates live in the module that owns the verdict, so the constraint is enforced where
# a committed value actually becomes a binding. `test_runtime_value_constraints_match_the_schema`
# pins them against the schema file so the two cannot drift apart silently.
_DIGITS: Final[str] = "0123456789"
_HEX_LOWER: Final[str] = "0123456789abcdef"
_UPPER: Final[str] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_LOWER: Final[str] = "abcdefghijklmnopqrstuvwxyz"
_ALNUM: Final[str] = _UPPER + _LOWER + _DIGITS
_REGISTRY_PREFIX: Final[str] = "REPO-"
_REGISTRY_DIGIT_COUNT: Final[int] = 3
_REVISION_LENGTH: Final[int] = 40
_REVIEWER_MAX_LENGTH: Final[int] = 39

# Reason vocabulary (D-16): module-owned, RUNTIME_-prefixed, frozen. Each value equals its name.
# Entries 1-10 (through RUNTIME_PROVENANCE_MALFORMED) are "could not verify" and outrank every
# "verified and failed" code below them (D-11).
RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE: Final[str] = "RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE"
RUNTIME_OPERATOR_IDENTITY_PROVIDER_UNAVAILABLE: Final[str] = (
    "RUNTIME_OPERATOR_IDENTITY_PROVIDER_UNAVAILABLE"
)
RUNTIME_GIT_OBJECT_RESULT_MALFORMED: Final[str] = "RUNTIME_GIT_OBJECT_RESULT_MALFORMED"
RUNTIME_OPERATOR_IDENTITY_MALFORMED: Final[str] = "RUNTIME_OPERATOR_IDENTITY_MALFORMED"
RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD: Final[str] = "RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD"
RUNTIME_BINDING_ARTIFACT_UNPARSABLE: Final[str] = "RUNTIME_BINDING_ARTIFACT_UNPARSABLE"
RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED: Final[str] = "RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED"
RUNTIME_EVIDENCE_REQUEST_MALFORMED: Final[str] = "RUNTIME_EVIDENCE_REQUEST_MALFORMED"
RUNTIME_SUPPLIED_REVISION_MALFORMED: Final[str] = "RUNTIME_SUPPLIED_REVISION_MALFORMED"
RUNTIME_PROVENANCE_MALFORMED: Final[str] = "RUNTIME_PROVENANCE_MALFORMED"
# --- verified-and-failed group begins here; every code below outranked by every code above ---
RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT: Final[str] = "RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT"
RUNTIME_TARGET_REVISION_MISMATCH: Final[str] = "RUNTIME_TARGET_REVISION_MISMATCH"
RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED: Final[str] = "RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED"
RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION: Final[str] = (
    "RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION"
)
# Deliberately outside PRIMARY_REASON_PRECEDENCE: build_ctrl039_runtime_binding never emits this
# code. It is returned only by the public guard describe_frozen_target_binding when a caller
# hands it something that is not a FrozenTargetBinding.
RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED: Final[str] = (
    "RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED"
)

# Precedence for `primary_reason` (D-11). Entries 1-10 are "could not verify" and outrank every
# "verified and failed" code below them. RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED is
# deliberately absent -- build_ctrl039_runtime_binding cannot emit it.
PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE,
    RUNTIME_OPERATOR_IDENTITY_PROVIDER_UNAVAILABLE,
    RUNTIME_GIT_OBJECT_RESULT_MALFORMED,
    RUNTIME_OPERATOR_IDENTITY_MALFORMED,
    RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD,
    RUNTIME_BINDING_ARTIFACT_UNPARSABLE,
    RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED,
    RUNTIME_EVIDENCE_REQUEST_MALFORMED,
    RUNTIME_SUPPLIED_REVISION_MALFORMED,
    RUNTIME_PROVENANCE_MALFORMED,
    RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT,
    RUNTIME_TARGET_REVISION_MISMATCH,
    RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED,
    RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION,
)

ALL_REASON_CODES: Final[tuple[str, ...]] = PRIMARY_REASON_PRECEDENCE + (
    RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED,
)

_MESSAGES: Final[tuple[tuple[str, str], ...]] = (
    (
        RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE,
        "git_object_provider raised instead of returning a snapshot dict.",
    ),
    (
        RUNTIME_OPERATOR_IDENTITY_PROVIDER_UNAVAILABLE,
        "operator_identity_provider raised instead of returning an identity dict.",
    ),
    (
        RUNTIME_GIT_OBJECT_RESULT_MALFORMED,
        "git_object_provider returned a non-dict snapshot result.",
    ),
    (
        RUNTIME_OPERATOR_IDENTITY_MALFORMED,
        "operator_identity_provider returned no usable identity string.",
    ),
    (
        RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD,
        "The committed binding artifact is not present at HEAD.",
    ),
    (
        RUNTIME_BINDING_ARTIFACT_UNPARSABLE,
        "The committed binding artifact could not be parsed into the expected shape.",
    ),
    (
        RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED,
        "The supplied live environment source is not a LiveEnvironmentSource.",
    ),
    (
        RUNTIME_EVIDENCE_REQUEST_MALFORMED,
        "The supplied evidence request is not a well-formed EvidenceRequest.",
    ),
    (
        RUNTIME_SUPPLIED_REVISION_MALFORMED,
        "The supplied revision is not a non-empty string.",
    ),
    (
        RUNTIME_PROVENANCE_MALFORMED,
        "provenance is not a dict of string/null fields.",
    ),
    (
        RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT,
        "The binding artifact differs between HEAD and the working tree.",
    ),
    (
        RUNTIME_TARGET_REVISION_MISMATCH,
        "The supplied revision does not match the frozen binding's revision.",
    ),
    (
        RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED,
        "The evidence request's method is not on the permitted-methods allowlist.",
    ),
    (
        RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION,
        "The operator identity matches the frozen reviewer identity.",
    ),
    (
        RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED,
        "The supplied value is not a FrozenTargetBinding.",
    ),
)


def _message(code: str) -> str:
    for known_code, text in _MESSAGES:
        if known_code == code:
            return text
    return code


class GitObjectProvider(Protocol):
    """Zero-argument callable returning a Git object snapshot as a dict.

    Contract (the seven keys `hayes_verify.aa4_git_object_provider.GitObjectSnapshotProvider`
    returns; read exactly these keys with `.get()` and copy nothing else):
        artifact_path: str
        artifact_source_ref: str                # "HEAD"
        head_revision: str                      # 40-hex
        committed_blob_present: bool
        committed_blob_parsed: dict | None      # the parsed binding artifact
        committed_blob_parse_error: str | None
        worktree_matches_head: bool

    Unlike Phase 1's seams, a live implementation of this Protocol DOES exist in this milestone:
    `hayes_verify.aa4_git_object_provider.GitObjectSnapshotProvider`. It is injected by the
    caller and never imported by this module -- this module reaches Git only through whatever
    callable is handed to it here.
    """

    def __call__(self) -> dict:
        ...


class OperatorIdentityProvider(Protocol):
    """Zero-argument callable returning the operator's identity as a dict.

    Contract: a single named key, `github_login: str`, in the same namespace as the reviewer
    identity recorded in the committed binding artifact. This module reads exactly that key and
    copies nothing else. No live implementation is written in this milestone; supplying the
    identity is an explicit, auditable act (D2-13).
    """

    def __call__(self) -> dict:
        ...


class EvidenceDispatcher(Protocol):
    """Callable that would dispatch a validated `EvidenceRequest`, returning a dict.

    No implementation is written in this milestone (D2-09): the network capability is therefore
    absent by construction rather than guarded. This module never invokes a dispatcher on any
    path -- method validation happens before dispatch could occur, and plan 02-04's
    `test_dispatcher_is_never_invoked` proves it.
    """

    def __call__(self, request: EvidenceRequest) -> dict:
        ...


class FrozenTargetBinding(NamedTuple):
    """The committed, immutable CTRL-039 target binding, reconstructed from Git objects.

    Field-disjoint (D2-11) from `LiveEnvironmentSource` and `EvidenceRequest`: no field name here
    appears in either other type, so the three cannot be structurally confused for one another.
    """

    repository_registry_identity: str
    repository_identity: str
    immutable_repository_revision: str
    scope: str
    reviewer_identity: str
    binding_source_path: str
    binding_source_ref: str


class LiveEnvironmentSource(NamedTuple):
    """A live CTRL-039 environment surface, structurally distinct from `FrozenTargetBinding`.

    One construct describes a committed, immutable target; this one describes a live
    environment surface. Neither is substitutable for the other -- enforced by the exact-type
    guards below, not by naming discipline alone.
    """

    source_identity: str
    control_identity: str
    permitted_methods: tuple[str, ...]
    dispatcher_supplied: bool


class EvidenceRequest(NamedTuple):
    """A structured evidence request the phase defines -- not a `gh`-CLI argument list.

    Validation happens on these two fields, fields this phase owns, rather than on parsed CLI
    arguments, so it cannot be defeated by an argument form nobody anticipated.
    """

    method: str
    path: str


def build_live_environment_source(
    dispatcher: EvidenceDispatcher | None = None,
) -> LiveEnvironmentSource:
    """Build the live environment source. Stores no reference to `dispatcher` -- only whether
    one was supplied -- so the live source cannot become a route to dispatch."""
    return LiveEnvironmentSource(
        source_identity=LIVE_SOURCE_IDENTITY,
        control_identity=CONTROL_IDENTITY,
        permitted_methods=PERMITTED_EVIDENCE_METHODS,
        dispatcher_supplied=dispatcher is not None,
    )


def build_evidence_request(method: object, path: object) -> EvidenceRequest:
    """Build an `EvidenceRequest`, coercing nothing: returns `EvidenceRequest(method, path)` as
    given, so a malformed request is representable and the refusal happens at the governance
    boundary rather than at construction."""
    return EvidenceRequest(method, path)  # type: ignore[arg-type]


def describe_frozen_target_binding(value: object) -> dict:
    """Never raises. Accepts only exact `FrozenTargetBinding` type identity -- a subclass or a
    same-shaped anonymous tuple is refused."""
    accepted = type(value) is FrozenTargetBinding
    return {
        "accepted": accepted,
        "refusal_code": None if accepted else RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED,
        "received_type": type(value).__name__,
        "fields": FrozenTargetBinding._fields if accepted else (),
    }


def describe_live_environment_source(value: object) -> dict:
    """Never raises. Accepts only exact `LiveEnvironmentSource` type identity."""
    accepted = type(value) is LiveEnvironmentSource
    return {
        "accepted": accepted,
        "refusal_code": None if accepted else RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED,
        "received_type": type(value).__name__,
        "fields": LiveEnvironmentSource._fields if accepted else (),
    }


def _call_git_object_provider(provider: GitObjectProvider) -> tuple[dict, str | None]:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return (
            {"provider_exception_type": type(exc).__name__},
            RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE,
        )
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, RUNTIME_GIT_OBJECT_RESULT_MALFORMED
    return result, None


def _call_operator_identity_provider(provider: OperatorIdentityProvider) -> tuple[dict, str | None]:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return (
            {"provider_exception_type": type(exc).__name__},
            RUNTIME_OPERATOR_IDENTITY_PROVIDER_UNAVAILABLE,
        )
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, RUNTIME_OPERATOR_IDENTITY_MALFORMED
    return result, None


def _all_chars_in(value: str, allowed: str) -> bool:
    return all(character in allowed for character in value)


def _is_well_formed_registry_identity(value: str) -> bool:
    """Schema: `^REPO-[0-9]{3}$`."""
    if not value.startswith(_REGISTRY_PREFIX):
        return False
    suffix = value[len(_REGISTRY_PREFIX) :]
    return len(suffix) == _REGISTRY_DIGIT_COUNT and _all_chars_in(suffix, _DIGITS)


def _is_well_formed_repository_identity(value: str) -> bool:
    """Schema: `^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+$`."""
    owner, separator, name = value.partition("/")
    if not separator or not owner or not name:
        return False
    if owner[0] not in _ALNUM or not _all_chars_in(owner, _ALNUM + "-"):
        return False
    # The name charset excludes "/", so this also rejects a second separator.
    return _all_chars_in(name, _ALNUM + "._-")


def _is_well_formed_revision(value: str) -> bool:
    """Schema: `^[0-9a-f]{40}$`."""
    return len(value) == _REVISION_LENGTH and _all_chars_in(value, _HEX_LOWER)


def _is_well_formed_scope(value: str) -> bool:
    """Schema: `^[A-Z][A-Z0-9_]+$` -- note the `+`, so a single character is invalid."""
    return (
        len(value) >= 2
        and value[0] in _UPPER
        and _all_chars_in(value, _UPPER + _DIGITS + "_")
    )


def _is_well_formed_reviewer_identity(value: str) -> bool:
    """Schema: `^[A-Za-z0-9-]{1,39}$`."""
    return 1 <= len(value) <= _REVIEWER_MAX_LENGTH and _all_chars_in(value, _ALNUM + "-")


_TARGET_FIELD_PREDICATES: Final[tuple[tuple[str, object], ...]] = (
    ("repository_registry_identity", _is_well_formed_registry_identity),
    ("repository_identity", _is_well_formed_repository_identity),
    ("immutable_repository_revision", _is_well_formed_revision),
    ("scope", _is_well_formed_scope),
)


def _target_values_well_formed(target: dict) -> bool:
    for field, predicate in _TARGET_FIELD_PREDICATES:
        value = target.get(field)
        if not isinstance(value, str) or not predicate(value):  # type: ignore[operator]
            return False
    return True


def reconstruct_frozen_target_binding(
    git_object_provider: GitObjectProvider,
) -> tuple[FrozenTargetBinding | None, list[str], dict]:
    """Reconstruct the frozen target binding from the committed blob the provider hands over.

    Never substitutes a default target value on any failure path -- a partial reconstruction
    returns `None`, never a placeholder tuple. Classifies in order, without short-circuiting the
    caller's ability to see every accumulated code:
        1. provider failure (raised / non-dict result)
        2. `committed_blob_present` is not exactly `True` -- an omitted key (`None`) fails closed
        3. the parsed blob's shape is malformed
        4. `worktree_matches_head` is not exactly `True` (D2-03) -- drift does NOT prevent
           reconstruction; the binding is still built from the committed blob, because `HEAD` is
           the source of record. A whole-repository cleanliness gate would be unpassable in this
           worktree (T-1-11) and therefore not a control at all; this check is scoped to the one
           artifact path the provider reports on.
    """
    snapshot, call_failure_code = _call_git_object_provider(git_object_provider)
    if call_failure_code is not None:
        return None, [call_failure_code], snapshot

    artifact_path = snapshot.get("artifact_path")
    artifact_source_ref = snapshot.get("artifact_source_ref")

    committed_present = snapshot.get("committed_blob_present")
    if committed_present is not True:
        detail = {
            "artifact_path": artifact_path if isinstance(artifact_path, str) else None,
            "artifact_source_ref": (
                artifact_source_ref if isinstance(artifact_source_ref, str) else None
            ),
            "committed_blob_present": (
                committed_present if isinstance(committed_present, bool) else None
            ),
        }
        return None, [RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD], detail

    parsed = snapshot.get("committed_blob_parsed")
    target = parsed.get("target") if isinstance(parsed, dict) else None
    reviewer_identity = parsed.get("reviewer_identity") if isinstance(parsed, dict) else None
    # Presence and non-blankness first, then the schema's own value constraints. Both must hold:
    # `.strip()` alone stops a blank value reaching a binding, but not "not-a-sha" (CR-01/WR-04).
    #
    # `.strip()`, never bare truthiness: "   " is truthy, and a whitespace-only committed value
    # accepted here reconstructs a binding whose reviewer of record is unknown, after which
    # _check_identity_collision compares against "" and records a *verified non-collision* PASS.
    # That is the D-11 conflation this project exists to refuse, and it is the same defect fixed
    # in _check_revision_match during plan 02-04 -- fixed there on the supplied side only, while
    # the frozen side kept the original bare-truthiness guard (CR-01).
    #
    # Since WR-04 landed, this `.strip()` clause is defence in depth rather than the discriminating
    # control: every value predicate below already rejects whitespace, so reverting `.strip()`
    # alone leaves the suite green. The check that fails if the whitespace property regresses is
    # `test_value_predicates_reject_whitespace`, which asserts it of the predicates directly.
    # Naming that here rather than leaving this comment to imply a gate it no longer owns.
    target_valid = (
        isinstance(target, dict)
        and all(
            isinstance(target.get(field), str) and bool(target.get(field).strip())
            for field in TARGET_TUPLE_FIELDS
        )
        and _target_values_well_formed(target)
    )
    reviewer_valid = (
        isinstance(reviewer_identity, str)
        and bool(reviewer_identity.strip())
        and _is_well_formed_reviewer_identity(reviewer_identity)
    )
    if not (isinstance(parsed, dict) and target_valid and reviewer_valid):
        parse_error = snapshot.get("committed_blob_parse_error")
        detail = {
            "artifact_path": artifact_path if isinstance(artifact_path, str) else None,
            "committed_blob_parse_error": parse_error if isinstance(parse_error, str) else None,
        }
        return None, [RUNTIME_BINDING_ARTIFACT_UNPARSABLE], detail

    binding = FrozenTargetBinding(
        repository_registry_identity=target["repository_registry_identity"],
        repository_identity=target["repository_identity"],
        immutable_repository_revision=target["immutable_repository_revision"],
        scope=target["scope"],
        reviewer_identity=reviewer_identity,
        binding_source_path=artifact_path if isinstance(artifact_path, str) else "",
        binding_source_ref=artifact_source_ref if isinstance(artifact_source_ref, str) else "",
    )

    worktree_matches = snapshot.get("worktree_matches_head")
    head_revision = snapshot.get("head_revision")
    detail = {
        "artifact_path": binding.binding_source_path,
        "binding_source_ref": binding.binding_source_ref,
        "head_revision": head_revision if isinstance(head_revision, str) else None,
        "worktree_matches_head": worktree_matches if isinstance(worktree_matches, bool) else None,
    }
    if worktree_matches is not True:
        return binding, [RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT], detail
    return binding, [], detail


def _check_revision_match(
    binding: FrozenTargetBinding | None,
    supplied_revision: object,
    reconstruction_codes: tuple[str, ...] = (),
) -> tuple[list[str], dict]:
    """The single comparison boundary for RUNTIME-04 (D2-12).

    Records the caller's own `supplied_revision` verbatim and the boolean outcome. It never records
    the frozen binding's revision -- but note the two are the same string whenever they match, so a
    `READY_STATIC` record does contain a value equal to the frozen revision. The register text
    "never the compared values" was measured false on exactly that point (T-2-30); the true and
    enforced invariant is the narrower one, that nothing from the frozen binding which the caller
    did not already supply reaches the record. The gate is
    `test_record_never_discloses_frozen_values_the_caller_did_not_supply`.
    """
    if not isinstance(supplied_revision, str) or not supplied_revision.strip():
        return [RUNTIME_SUPPLIED_REVISION_MALFORMED], {"supplied_revision": None}
    if binding is None:
        # The reconstruction itself failed, so the comparison cannot be performed. Propagate the
        # reconstruction's own codes rather than silently reporting a pass (D-11).
        return list(reconstruction_codes), {"supplied_revision": supplied_revision, "matches": None}
    matches = (
        supplied_revision.strip().lower() == binding.immutable_repository_revision.strip().lower()
    )
    detail = {"supplied_revision": supplied_revision, "matches": matches}
    if matches:
        return [], detail
    return [RUNTIME_TARGET_REVISION_MISMATCH], detail


def _check_request_method(
    evidence_request: object,
    live_source_description: dict,
) -> tuple[list[str], dict]:
    """Validates a field this phase owns (D2-10) rather than parsed CLI arguments --
    `src/hayes_verify/pilots/github_collectors.py` never enforces GET structurally, so this check
    builds the constraint rather than delegating to one that does not exist."""
    if (
        not isinstance(live_source_description, dict)
        or live_source_description.get("accepted") is not True
    ):
        return [RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED], {"live_source_accepted": False}

    # `.strip()`, never bare truthiness -- the same conflation class as CR-01, on the request side
    # (WR-05). Bare truthiness let `EvidenceRequest("GET", "   ")` reach READY_STATIC: a definite
    # PASS on a request carrying no path. It also routed a blank *method* to
    # RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED -- a tier-2 claim that the method "is not on the
    # permitted-methods allowlist" -- when the input is malformed rather than refused.
    #
    # Deliberately unchanged: a method of " GET " still routes to METHOD_REFUSED, not MALFORMED.
    # It strips to something non-empty, so it IS a supplied method, just not the permitted one --
    # exactly as lowercase "get" is. Widening MALFORMED to swallow it would blur the tier boundary
    # this guard exists to draw.
    if (
        type(evidence_request) is not EvidenceRequest
        or not isinstance(evidence_request.method, str)
        or not evidence_request.method.strip()
        or not isinstance(evidence_request.path, str)
        or not evidence_request.path.strip()
    ):
        return [RUNTIME_EVIDENCE_REQUEST_MALFORMED], {
            "observed_method": None,
            "permitted_methods": list(PERMITTED_EVIDENCE_METHODS),
            "path": None,
        }

    detail = {
        "observed_method": evidence_request.method,
        "permitted_methods": list(PERMITTED_EVIDENCE_METHODS),
        "path": evidence_request.path,
    }
    # Exact, case-sensitive membership test: lowercase "get" is refused.
    if evidence_request.method not in PERMITTED_EVIDENCE_METHODS:
        return [RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED], detail
    return [], detail


def _check_identity_collision(
    binding: FrozenTargetBinding | None,
    operator_result: dict,
    operator_failure_code: str | None,
    reconstruction_codes: tuple[str, ...] = (),
) -> tuple[list[str], dict]:
    """Case-insensitive, whitespace-trimmed comparison (D2-14). An absent, empty, or non-string
    operator identity is its own could-not-verify stop, never a pass and never a verified
    non-collision -- the direct lesson of Phase 1's Finding A. Never records either identity
    string verbatim in the returned detail."""
    if operator_failure_code is not None:
        return [operator_failure_code], {"operator_identity_usable": False}

    login = operator_result.get("github_login") if isinstance(operator_result, dict) else None
    if not isinstance(login, str) or not login.strip():
        return [RUNTIME_OPERATOR_IDENTITY_MALFORMED], {"operator_identity_usable": False}

    if binding is None:
        # The reviewer of record is unknown because reconstruction failed -- propagate its codes
        # rather than concluding no collision.
        return list(reconstruction_codes), {
            "operator_identity_usable": True,
            "collision_observed": None,
        }

    collision = login.strip().casefold() == binding.reviewer_identity.strip().casefold()
    detail = {
        "operator_identity_usable": True,
        "collision_observed": collision,
        "comparison_rule": "case-insensitive, whitespace-trimmed",
    }
    if collision:
        return [RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION], detail
    return [], detail


_PROVENANCE_KEYS: Final[tuple[str, ...]] = (
    "collector",
    "collector_version",
    "repository_commit_sha",
    "collected_at_utc",
    "command_or_method",
)


def _validate_provenance(provenance: object) -> tuple[dict, str | None]:
    """Coerce `provenance` into a schema-conformant detail dict; never raise regardless of its
    shape (D-05), and never let a non-string, non-null value survive into the envelope --
    `schemas/aa4_governed_result.schema.json` types every provenance field as ["string", "null"].
    """
    if not isinstance(provenance, dict):
        return {key: None for key in _PROVENANCE_KEYS}, RUNTIME_PROVENANCE_MALFORMED

    raw = {key: provenance.get(key) for key in _PROVENANCE_KEYS}
    if all(value is None or isinstance(value, str) for value in raw.values()):
        return raw, None

    coerced = {key: value if isinstance(value, str) else None for key, value in raw.items()}
    return coerced, RUNTIME_PROVENANCE_MALFORMED


def build_ctrl039_runtime_binding(
    *,
    git_object_provider: GitObjectProvider,
    operator_identity_provider: OperatorIdentityProvider,
    live_environment_source: LiveEnvironmentSource,
    evidence_request: EvidenceRequest,
    supplied_revision: object,
    provenance: object,
) -> dict:
    """The CTRL-039 runtime's single public entry point. No parameter accepts any element of the
    target tuple -- the frozen binding arrives only through `git_object_provider`, which is what
    RUNTIME-03 requires. Every check below is evaluated unconditionally, so a record always
    reports all four checks; no dispatcher is invoked on any path, including the accepted-method
    path (plan 02-04's `test_dispatcher_is_never_invoked` proves it)."""
    binding, reconstruction_codes, reconstruction_detail = reconstruct_frozen_target_binding(
        git_object_provider
    )
    operator_result, operator_failure_code = _call_operator_identity_provider(
        operator_identity_provider
    )
    live_source_description = describe_live_environment_source(live_environment_source)
    provenance_detail, provenance_failure_code = _validate_provenance(provenance)

    # A reconstruction failure propagates into these two checks rather than being silently
    # reported as a pass (D-11) -- see the two functions' own docstrings.
    revision_codes, revision_detail = _check_revision_match(
        binding, supplied_revision, reconstruction_codes=tuple(reconstruction_codes)
    )
    method_codes, method_detail = _check_request_method(evidence_request, live_source_description)
    identity_codes, identity_detail = _check_identity_collision(
        binding,
        operator_result,
        operator_failure_code,
        reconstruction_codes=tuple(reconstruction_codes),
    )

    checks = [
        {
            "check": "tuple_reconstruction",
            "verdict": "PASS" if not reconstruction_codes else "FAIL",
            "reason_codes": list(reconstruction_codes),
        },
        {
            "check": "revision_match",
            "verdict": "PASS" if not revision_codes else "FAIL",
            "reason_codes": revision_codes,
        },
        {
            "check": "request_method",
            "verdict": "PASS" if not method_codes else "FAIL",
            "reason_codes": method_codes,
        },
        {
            "check": "identity_collision",
            "verdict": "PASS" if not identity_codes else "FAIL",
            "reason_codes": identity_codes,
        },
    ]

    # CR-02(b)/D-11: reason detail is additive, never last-write-wins. A code shared by more than
    # one check (e.g. a reconstruction failure surfacing in tuple_reconstruction, revision_match,
    # and identity_collision at once) keeps every contributing check's own evidence, keyed by the
    # check name that produced it, instead of the second detail silently replacing the first.
    detail_by_code: dict[str, dict] = {}

    def _merge_detail(code: str, check_name: str, check_detail: dict) -> None:
        detail_by_code.setdefault(code, {}).setdefault(check_name, check_detail)

    for code in reconstruction_codes:
        _merge_detail(code, "tuple_reconstruction", reconstruction_detail)
    for code in revision_codes:
        _merge_detail(code, "revision_match", revision_detail)
    for code in method_codes:
        _merge_detail(code, "request_method", method_detail)
    for code in identity_codes:
        _merge_detail(code, "identity_collision", identity_detail)
    # A reconstruction failure is additionally evidenced by the raw snapshot-derived detail, kept
    # alongside -- never instead of -- the tuple_reconstruction check's own entry above.
    for code in reconstruction_codes:
        _merge_detail(code, "binding", reconstruction_detail)
    if provenance_failure_code is not None:
        _merge_detail(provenance_failure_code, "provenance", provenance_detail)

    present_codes = (
        set(reconstruction_codes) | set(revision_codes) | set(method_codes) | set(identity_codes)
    )
    if provenance_failure_code is not None:
        present_codes = present_codes | {provenance_failure_code}

    # Iterating the frozen precedence tuple is what makes ordering structural rather than
    # incidental (D-11).
    reasons = [
        {"code": code, "message": _message(code), "detail": detail_by_code[code]}
        for code in PRIMARY_REASON_PRECEDENCE
        if code in present_codes
    ]

    primary_reason = reasons[0]["code"] if reasons else None
    # READY_STATIC means the binding is reconstructible and every precondition verified under
    # static mode -- explicitly not an authorization to acquire evidence or to dispatch anything
    # (D-06).
    governed_state = "READY_STATIC" if not reasons else "BLOCKED"

    if type(live_environment_source) is LiveEnvironmentSource:
        live_source_detail = {
            "source_identity": live_environment_source.source_identity,
            "control_identity": live_environment_source.control_identity,
            "permitted_methods": list(live_environment_source.permitted_methods),
            "dispatcher_supplied": live_environment_source.dispatcher_supplied,
        }
    else:
        live_source_detail = {
            "source_identity": None,
            "control_identity": None,
            "permitted_methods": [],
            "dispatcher_supplied": False,
        }

    envelope_detail = {
        "binding": {
            "reconstructed": binding is not None,
            "binding_source_path": (
                binding.binding_source_path
                if binding is not None
                else reconstruction_detail.get("artifact_path")
            ),
            "binding_source_ref": binding.binding_source_ref if binding is not None else None,
            "head_revision": reconstruction_detail.get("head_revision"),
        },
        "revision_match": revision_detail,
        "request_method": method_detail,
        "identity_collision": identity_detail,
        "live_source": live_source_detail,
    }

    # No call to `live_environment_source` or to any dispatcher appears anywhere in this
    # function or in any function it calls -- method validation happens before dispatch could
    # occur. Plan 02-04's `test_dispatcher_is_never_invoked` names and proves this.
    return {
        "schema_version": SCHEMA_VERSION,
        "module": MODULE_NAME,
        "mode": MODE,
        "state": governed_state,
        "reasons": reasons,
        "primary_reason": primary_reason,
        "checks": checks,
        "provenance": provenance_detail,
        "detail": envelope_detail,
    }
