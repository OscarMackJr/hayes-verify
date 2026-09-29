"""D30-05/D30-10: the live target resolver -- demo1a's five-check first-match-wins refusal chain,
ported to the live GitHub target under the developer's rulings.

**What this module answers.** `live_target_resolution` walks a `target_contract`'s
`repository.{repository_host, repository_owner, repository_name, commit_sha}` and a
`LiveTargetRegistration` registry through five checks, first-match-wins, exactly as
`demo1a_target_resolution.target_resolution_refusal` does for the fixture case -- this module
copies that chain's *pattern*, never imports it (TARGET-02's reuse reading does not apply here:
the live path reads through the network transport, not `demo1a_git_reader`).

**D30-10 (developer ruling): the live resolver keeps five refusal codes, with a live substitution
check.** This overrides 30-RESEARCH.md's four-code Assumption A1. `TARGET_REPOSITORY_SUBSTITUTED`
is load-bearing here precisely because a renamed, transferred or recreated repository at the same
API path is a live-only threat a fixture repository can never exhibit: check 3 refuses whenever
`GET /repos/{owner}/{name}` returns a `full_name` or `id` other than the registered repository's,
or a redirect status.

**D30-05 (developer ruling): `TARGET_REF_MOVED` means API SHA drift in live mode.** Check 5
refuses when the commit the API returns for the pinned SHA does not carry exactly that SHA, or
when the fetched tree does not belong to that commit. It needs no extra token permission and does
not overlap `TARGET_OBJECT_MISSING`: a 404 or 422 for the pinned commit stays check 4's own
answer.

**TRANSPORT-05: unavailable is never a refusal, and never read as absence.** A 401, 403, rate
limit or transport failure encountered while resolving any of the three declared transport reads
raises `LiveTargetResolutionUnavailableError` immediately -- it is never folded into a refusal
code, and `live_target_resolution` never returns a partial dict in that case.

**TRANSPORT-01 (resolver half): pinned SHA only, no branch or ref.** This module requests only
the repository, the pinned commit and that commit's tree, all reached through
`demo1b_github_transport.read_repository` / `read_commit` / `read_tree`. It builds no URL itself
and holds no `ref`/`branch`-shaped parameter anywhere.

**Registration.** `LiveTargetRegistration.repository_id` is the identity fingerprint check 3
compares the API's own reported `id` against. The real RiskMVP repository id is not known to any
agent before the go/no-go checkpoint (CLAUDE.md's Scope amendment); Phase 31 supplies it from the
developer. Every fixture and test in this phase uses the synthetic id `999999999`, which is never
a live measurement.

**Behaviour.** Every predicate in `_LIVE_TARGET_CHECKS` takes exactly one argument, a mutable
`_ResolutionState` instance, so a test can rebind any one of them and observe the rebinding at
call time (`live_target_resolution` resolves the tuple and each predicate through this module's
own `globals()` on every call, the same discipline
`demo1a_target_resolution.target_resolution_refusal` uses). Each transport read happens at most
once per resolution: check 4 and check 5 share the one `read_commit` call, cached on the state.

Import only `read_repository`, `read_commit` and `read_tree` from
`hayes_verify.demo1b_github_transport`. Never `urllib`, `http`, `os` or `logging`; never
`demo1a_target_resolution`.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_target_resolution.py
"""

from __future__ import annotations

import re
from collections.abc import Callable, Mapping
from typing import Final, NamedTuple

from hayes_verify import demo1b_github_transport

# The five refusal codes (D30-05, D30-10). Each constant's value equals its own name --
# test_the_declared_refusal_codes_are_derived_from_the_enforced_chain asserts this.
TARGET_SHA_TOO_SHORT: Final[str] = "TARGET_SHA_TOO_SHORT"
TARGET_REPOSITORY_NOT_REGISTERED: Final[str] = "TARGET_REPOSITORY_NOT_REGISTERED"
TARGET_REPOSITORY_SUBSTITUTED: Final[str] = "TARGET_REPOSITORY_SUBSTITUTED"
TARGET_OBJECT_MISSING: Final[str] = "TARGET_OBJECT_MISSING"
TARGET_REF_MOVED: Final[str] = "TARGET_REF_MOVED"

_FULL_SHA_RE: Final[re.Pattern[str]] = re.compile(r"^[0-9a-f]{40}$")


class LiveTargetRegistration(NamedTuple):
    """A declaration about the live repository, never a measurement of one: `repository_id` is
    the identity fingerprint check 3 compares the API's own reported `id` against."""

    repository_host: str
    repository_owner: str
    repository_name: str
    repository_id: int


class LiveTargetResolutionRefusedError(RuntimeError):
    """Raised by `require_resolved_live_target` -- never swallowed -- carrying the exact refusal
    code and a detail string, mirroring
    `demo1a_target_resolution.TargetResolutionRefusedError`."""

    def __init__(self, code: str, *, detail: str = "") -> None:
        super().__init__(code)
        self.code = code
        self.detail = detail


class LiveTargetResolutionUnavailableError(RuntimeError):
    """Raised whenever a transport read could not be classified as a refusal: a 401, 403, rate
    limit or transport failure (TRANSPORT-05). `.read_error` carries the transport's own
    classification string, exactly as `demo1b_github_transport.classify_response` produced it --
    never re-worded, never folded into a refusal code."""

    def __init__(self, read_error: str) -> None:
        super().__init__(read_error)
        self.read_error = read_error


class LiveTargetResolutionPreconditionError(ValueError):
    """Raised for a caller error that is not a governance condition: a contract lacking
    `repository.{repository_host, repository_owner, repository_name, commit_sha}` as strings, a
    registry that is not a mapping, or a registry entry that is not a `LiveTargetRegistration`
    whose `repository_id` is a positive `int` (not a `bool`)."""


class _ResolutionState:
    """The mutable state one `live_target_resolution` call threads through
    `_LIVE_TARGET_CHECKS`: the extracted contract fields, the registry and fetch seams, the
    registration once found, and each transport read cached at most once."""

    def __init__(
        self,
        *,
        registry: Mapping[tuple[str, str, str], LiveTargetRegistration],
        fetch: Callable[[str], object],
        host: str,
        owner: str,
        name: str,
        commit_sha: str,
    ) -> None:
        self.registry = registry
        self.fetch = fetch
        self.host = host
        self.owner = owner
        self.name = name
        self.commit_sha = commit_sha
        self.registration: LiveTargetRegistration | None = None
        self.repository_read: object = None
        self.commit_read: object = None
        self.tree_read: object = None
        self.observed_repository_id: int | None = None
        self.observed_tree_sha: str | None = None


def _require_repository_fields(contract: object) -> dict[str, str]:
    if not isinstance(contract, dict):
        raise LiveTargetResolutionPreconditionError(
            f"target_contract must be a dict, got {type(contract).__name__}"
        )
    block = contract.get("repository")
    if not isinstance(block, dict):
        raise LiveTargetResolutionPreconditionError(
            "target_contract.repository must be a dict"
        )
    fields: dict[str, str] = {}
    for key in ("repository_host", "repository_owner", "repository_name", "commit_sha"):
        value = block.get(key)
        if not isinstance(value, str):
            raise LiveTargetResolutionPreconditionError(
                f"target_contract.repository.{key} must be a str, got {type(value).__name__}"
            )
        fields[key] = value
    return fields


def _commit_sha_is_full_length(state: _ResolutionState) -> bool:
    return bool(_FULL_SHA_RE.fullmatch(state.commit_sha))


def _repository_is_registered(state: _ResolutionState) -> bool:
    key = (state.host, state.owner, state.name)
    if key not in state.registry:
        return False
    registration = state.registry[key]
    if not isinstance(registration, LiveTargetRegistration):
        raise LiveTargetResolutionPreconditionError(
            f"registry entry for {key!r} is not a LiveTargetRegistration"
        )
    # WR-05 (Phase 30 review): the entry must describe the repository it is stored under -- a
    # key mapped to another repository's registration is a malformed registry, not a match.
    if (
        registration.repository_host,
        registration.repository_owner,
        registration.repository_name,
    ) != key:
        raise LiveTargetResolutionPreconditionError(
            f"registry entry for {key!r} names another repository"
        )
    repository_id = registration.repository_id
    if (
        not isinstance(repository_id, int)
        or isinstance(repository_id, bool)
        or repository_id <= 0
    ):
        raise LiveTargetResolutionPreconditionError(
            f"registry entry for {key!r} has an invalid repository_id: {repository_id!r}"
        )
    state.registration = registration
    return True


def _repository_identity_matches(state: _ResolutionState) -> bool:
    read = demo1b_github_transport.read_repository(state.fetch)
    state.repository_read = read
    if read.read_error is not None:
        if read.read_error.startswith("Redirected:"):
            return False
        raise LiveTargetResolutionUnavailableError(read.read_error)
    document = read.value if isinstance(read.value, dict) else {}
    observed_id = document.get("id")
    if isinstance(observed_id, int) and not isinstance(observed_id, bool):
        state.observed_repository_id = observed_id
    expected_full_name = f"{state.owner}/{state.name}"
    if document.get("full_name") != expected_full_name:
        return False
    registration = state.registration
    assert registration is not None  # check 2 always runs first and sets this
    if not isinstance(observed_id, int) or isinstance(observed_id, bool):
        return False
    return observed_id == registration.repository_id


def _contracted_commit_exists(state: _ResolutionState) -> bool:
    read = demo1b_github_transport.read_commit(state.fetch, commit_sha=state.commit_sha)
    state.commit_read = read
    if read.response.status in (404, 422):
        return False
    if read.read_error is not None:
        if read.read_error.startswith("TARGET_REF_MOVED:"):
            # The commit exists (the API answered with a document); check 5 judges the drift.
            return True
        raise LiveTargetResolutionUnavailableError(read.read_error)
    return True


def _api_reports_exactly_the_contracted_commit_and_tree(state: _ResolutionState) -> bool:
    commit_read = state.commit_read
    assert commit_read is not None  # check 4 always runs first and caches this
    if commit_read.read_error is not None:
        # Only a "TARGET_REF_MOVED:" drift can reach here -- check 4 already raised Unavailable
        # for every other read_error and refused TARGET_OBJECT_MISSING for 404/422.
        return False
    document = commit_read.value if isinstance(commit_read.value, dict) else {}
    commit_block = document.get("commit")
    tree_block = commit_block.get("tree") if isinstance(commit_block, dict) else {}
    tree_sha = tree_block.get("sha") if isinstance(tree_block, dict) else None
    tree_read = demo1b_github_transport.read_tree(state.fetch, tree_sha=tree_sha)
    state.tree_read = tree_read
    if tree_read.read_error is not None:
        if tree_read.read_error.startswith("TARGET_REF_MOVED:"):
            return False
        if tree_read.read_error == "PaginationTruncated: tree truncated":
            # Identity is confirmed (the tree's own sha matched before truncation was judged);
            # only the listing is incomplete, and listing is not this check's concern.
            state.observed_tree_sha = tree_sha
            return True
        raise LiveTargetResolutionUnavailableError(tree_read.read_error)
    tree_document = tree_read.value if isinstance(tree_read.value, dict) else {}
    state.observed_tree_sha = tree_document.get("sha")
    return True


# The chain, declared exactly once, first match wins. `live_target_resolution` resolves each
# predicate by name, in this module's own namespace, at call time.
_LIVE_TARGET_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (TARGET_SHA_TOO_SHORT, "_commit_sha_is_full_length"),
    (TARGET_REPOSITORY_NOT_REGISTERED, "_repository_is_registered"),
    (TARGET_REPOSITORY_SUBSTITUTED, "_repository_identity_matches"),
    (TARGET_OBJECT_MISSING, "_contracted_commit_exists"),
    (TARGET_REF_MOVED, "_api_reports_exactly_the_contracted_commit_and_tree"),
)

# Derived, never hand-written a second time (IN-01 precedent,
# `demo1a_target_resolution.TARGET_RESOLUTION_REFUSAL_CODES`).
LIVE_TARGET_RESOLUTION_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _predicate in _LIVE_TARGET_CHECKS
)

# The three transport reads this resolver reaches, and only these (TRANSPORT-01/T-30-30).
LIVE_TARGET_REACHED_TRANSPORT_READS: Final[tuple[str, ...]] = (
    "read_commit",
    "read_repository",
    "read_tree",
)


def _result(state: _ResolutionState, *, refusal: str | None) -> dict[str, object]:
    detail = (
        ""
        if refusal is None
        else f"{state.host}/{state.owner}/{state.name}@{state.commit_sha}"
    )
    return {
        "refusal": refusal,
        "detail": detail,
        "repository_name": state.name,
        "commit_sha": state.commit_sha,
        "observed_repository_id": state.observed_repository_id,
        "observed_tree_sha": state.observed_tree_sha,
    }


def live_target_resolution(
    target_contract: dict,
    *,
    registry: Mapping[tuple[str, str, str], LiveTargetRegistration],
    fetch: Callable[[str], object],
) -> dict[str, object]:
    """The resolution dict for `target_contract` against `registry`, read through `fetch`.

    Raises `LiveTargetResolutionPreconditionError` for a malformed `target_contract` or a
    non-mapping `registry` -- a caller error, not a governance condition. Raises
    `LiveTargetResolutionUnavailableError` the moment any transport read cannot be classified as a
    refusal (TRANSPORT-05) -- never returned as part of the dict. Otherwise walks
    `_LIVE_TARGET_CHECKS` first-match-wins, resolving the tuple and each predicate through this
    module's own namespace at call time.
    """
    fields = _require_repository_fields(target_contract)
    if not isinstance(registry, Mapping):
        raise LiveTargetResolutionPreconditionError(
            f"registry must be a mapping, got {type(registry).__name__}"
        )
    state = _ResolutionState(
        registry=registry,
        fetch=fetch,
        host=fields["repository_host"],
        owner=fields["repository_owner"],
        name=fields["repository_name"],
        commit_sha=fields["commit_sha"],
    )
    namespace = globals()
    for code, predicate_name in _LIVE_TARGET_CHECKS:
        if not namespace[predicate_name](state):
            return _result(state, refusal=code)
    return _result(state, refusal=None)


def require_resolved_live_target(
    target_contract: dict,
    *,
    registry: Mapping[tuple[str, str, str], LiveTargetRegistration],
    fetch: Callable[[str], object],
) -> dict[str, object]:
    """The resolution dict when `refusal` is `None`; otherwise raises
    `LiveTargetResolutionRefusedError` carrying the exact code, mirroring
    `demo1a_target_resolution.require_resolved_target`."""
    result = live_target_resolution(target_contract, registry=registry, fetch=fetch)
    if result["refusal"] is not None:
        raise LiveTargetResolutionRefusedError(
            result["refusal"], detail=result["detail"]  # type: ignore[arg-type]
        )
    return result


# Every declared capability control paired with the named test that enforces it (CLAUDE.md
# § Threat models).
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (TARGET_SHA_TOO_SHORT, "test_the_target_sha_too_short_refusal_is_load_bearing"),
    (
        TARGET_REPOSITORY_NOT_REGISTERED,
        "test_the_target_repository_not_registered_refusal_is_load_bearing",
    ),
    (
        TARGET_REPOSITORY_SUBSTITUTED,
        "test_the_target_repository_substituted_refusal_is_load_bearing",
    ),
    (TARGET_OBJECT_MISSING, "test_the_target_object_missing_refusal_is_load_bearing"),
    (TARGET_REF_MOVED, "test_the_target_ref_moved_refusal_is_load_bearing"),
    (
        "LIVE_TARGET_RESOLUTION_REFUSAL_CODES",
        "test_the_declared_refusal_codes_are_derived_from_the_enforced_chain",
    ),
    (
        "LIVE_TARGET_REACHED_TRANSPORT_READS",
        "test_the_resolver_reaches_only_the_three_declared_transport_reads",
    ),
)
