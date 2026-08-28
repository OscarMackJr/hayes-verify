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
