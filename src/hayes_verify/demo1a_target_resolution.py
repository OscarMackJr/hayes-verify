"""TARGET-01/02: a read-only resolver answering whether a fixture repository's declared identity
resolves, at read time, to exactly the contracted SHA (D24-04).

**What this module answers, and for which requirement.** `target_resolution_refusal` walks a
`TargetRegistration` (a `repository_root`, its declared `root_commit_sha`, and its
`identity_refname`) and a target contract's `repository.repository_name` /
`repository.commit_sha` through five checks, first-match-wins, and answers `None` when every
check holds or one of five named refusal codes for the first that does not (TARGET-01).
`require_resolved_target` is the raise-on-refusal wrapper, mirroring
`demo1a_profile_approval_gate.require_approved_profile` (TARGET-01/02).

**Verb-allowlist position (TARGET-02, D24-07's confirmed reuse reading).** This module declares
no `ALLOWED_GIT_VERBS` of its own. It operates entirely under
`hayes_verify.demo1a_git_reader.ALLOWED_GIT_VERBS`, reaching exactly two of that reader's four
verbs: `cat-file` (through `read_commit`) and `for-each-ref` (through `resolve_ref`). It reaches
neither `rev-parse` nor `merge-base`. A fifth copy of the four-verb allowlist is deliberately not
declared here: every prior copy in this tree (`aa4_git_object_provider.py`,
`stream_git_object_provider.py`, `demo0_git_reader.py`, and `demo1a_git_reader.py` itself) earned
its existence with an explicit KEPT/ADDED/DROPPED audit against a different closed surface; this
module has no comparable justification -- it is squarely inside the surface `demo1a_git_reader.py`
already covers (24-RESEARCH.md Assumption A1, confirmed by D24-07).

**Chain order, and why each position is where it is** (the level of detail
`demo1a_profile_approval_gate.py:216-222` sets for its own chain):

1. `TARGET_SHA_TOO_SHORT` / `_commit_sha_is_full_length` -- the contracted `commit_sha` matches
   `demo1a_git_reader.OBJECT_NAME_PATTERN` (full forty lowercase hex). First, because this is a
   pure string check and no caller-supplied identity value may reach `git`'s argv before it
   passes -- the same validate-before-subprocess discipline `_require_object_name` applies.
2. `TARGET_REPOSITORY_NOT_REGISTERED` / `_repository_is_registered` -- `repository_name` is a key
   of the registry. Second, because without a registration there is no root to read and every
   later check needs one.
3. `TARGET_REPOSITORY_SUBSTITUTED` / `_repository_identity_matches` -- `root_commit_of` over the
   registration's `repository_root`, starting from the commit its `identity_refname` resolves to,
   equals the registration's declared `root_commit_sha`. Third, because the identity of the
   repository as a whole precedes any claim about an object inside it: a substituted repository
   that happens to contain the contracted SHA must still be a stop. A registered root that is not
   a readable repository fails here too.
4. `TARGET_OBJECT_MISSING` / `_contracted_object_exists` -- `read_commit(commit_sha,
   repository_root=...)` returns a record. Fourth, because the object claim is only meaningful
   once the repository's identity is confirmed.
5. `TARGET_REF_MOVED` / `_identity_ref_still_points_at_the_contracted_sha` -- `resolve_ref` over
   the registration's `identity_refname` equals the contracted `commit_sha`. Last, because it is
   the narrowest claim and presupposes both the repository's identity and the object's existence.

**The fifth code's disclosure -- an orchestrator decision, not a developer ruling**, recorded here
in the style `demo1a_profile_approval_gate.py` already uses for its own orchestrator decisions.
`TARGET_REPOSITORY_NOT_REGISTERED` is not one of D24-04's four named failure modes (a moved ref, a
short SHA, a substituted repository, a missing object). D24-04's own one-code-per-failure-mode
principle produces it anyway: a `repository_name` with no registration at all is neither a
substitution nor a missing object, and the four named codes cannot honestly absorb it. This is
Claude's Discretion per `24-CONTEXT.md`, not a selection the developer made.

**Declared surface.** Five refusal-code constants; `TargetRegistration` (a `NamedTuple` -- a
declaration about a repository, never a measurement of one); `TargetResolutionRefusedError`
(carries the code and a detail string) and `TargetResolutionPreconditionError` (a caller error
that is not a governance condition: a registry that is not a mapping, a contract that is not a
dict); `_TARGET_CHECKS` (five `(code, predicate_name)` pairs in the enforced order above);
`TARGET_RESOLUTION_REFUSAL_CODES` (derived from `_TARGET_CHECKS`, never a second hand-written
literal -- IN-01 is the already-repaired instance of that defect class in this same codebase);
and `CAPABILITY_CONTROL_GATES`, pairing each of the five codes, `_TARGET_CHECKS` and
`TARGET_REACHED_GIT_VERBS` with the named test that enforces it (plan 24-05 creates the per-code
tests named here; this module only names them, following
`demo1a_profile_ancestry.CAPABILITY_CONTROL_GATES`'s precedent).

**Behaviour.** Every predicate takes exactly `(contract, registry)` so the chain is uniform and a
test can rebind any one of them. Each predicate catches `demo1a_git_reader.GitReadError` and
returns `False` rather than propagating: an unreadable object or repository is a governance
condition, not a crash. It does **not** catch `MalformedObjectNameError`, which check 1 has
already made unreachable for a well-formed chain walk, so a regression in check 1 surfaces loudly
rather than being swallowed. `target_resolution_refusal` walks `_TARGET_CHECKS` first-match-wins
with `namespace = globals()` and `namespace[predicate](contract, registry)`, resolved at call
time so a `monkeypatch.setattr` rebinding of a predicate or of the tuple itself is observed --
the same property `demo1a_profile_approval_gate.approved_profile_refusal` relies on (override 30).

Import only `read_commit` and `resolve_ref` from `hayes_verify.demo1a_git_reader`, plus
`GitReadError` and `OBJECT_NAME_PATTERN`. Never `subprocess`, `os`, `shutil` or `importlib`; never
`open`.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_target_resolution.py
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from pathlib import Path
from typing import Final, NamedTuple

from hayes_verify.demo1a_git_reader import (
    OBJECT_NAME_PATTERN,
    GitReadError,
    read_commit,
    resolve_ref,
)

_OBJECT_NAME_RE: Final[re.Pattern[str]] = re.compile(OBJECT_NAME_PATTERN)

# The five refusal codes, D24-04. Each constant's value equals its own name --
# `test_the_declared_refusal_codes_are_derived_from_the_enforced_chain` asserts this.
TARGET_SHA_TOO_SHORT: Final[str] = "TARGET_SHA_TOO_SHORT"
TARGET_REPOSITORY_NOT_REGISTERED: Final[str] = "TARGET_REPOSITORY_NOT_REGISTERED"
TARGET_REPOSITORY_SUBSTITUTED: Final[str] = "TARGET_REPOSITORY_SUBSTITUTED"
TARGET_OBJECT_MISSING: Final[str] = "TARGET_OBJECT_MISSING"
TARGET_REF_MOVED: Final[str] = "TARGET_REF_MOVED"

# TARGET-02: no fifth allowlist is declared here. This names where the reused allowlist lives and
# exactly which of its members this module reaches.
TARGET_VERB_ALLOWLIST_SOURCE: Final[str] = "hayes_verify.demo1a_git_reader.ALLOWED_GIT_VERBS"
TARGET_REACHED_GIT_VERBS: Final[frozenset[str]] = frozenset({"cat-file", "for-each-ref"})


class TargetRegistration(NamedTuple):
    """A declaration about a fixture repository, never a measurement of one: the root commit is
    the identity fingerprint this module's substitution check compares against."""

    repository_root: Path
    root_commit_sha: str
    identity_refname: str


class TargetResolutionRefusedError(RuntimeError):
    """Raised by `require_resolved_target` -- never swallowed -- carrying the exact refusal code
    and a detail string, mirroring `demo1a_profile_approval_gate.ProfileApprovalRefusedError`."""

    def __init__(self, code: str, *, detail: str = "") -> None:
        super().__init__(code)
        self.code = code
        self.detail = detail


class TargetResolutionPreconditionError(ValueError):
    """Raised for a caller error that is not a governance condition: a registry that is not a
    mapping, a contract that is not a dict, or a parent-graph cycle `root_commit_of` cannot walk
    past. Never a condition a contract's own content could cause."""


# The chain, declared exactly once: `(code, predicate name)` in the enforced order argued in the
# module docstring above. First match wins. `target_resolution_refusal` resolves each predicate
# by name, in this module's own namespace, at call time -- see the module docstring's
# "Behaviour" paragraph.
_TARGET_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (TARGET_SHA_TOO_SHORT, "_commit_sha_is_full_length"),
    (TARGET_REPOSITORY_NOT_REGISTERED, "_repository_is_registered"),
    (TARGET_REPOSITORY_SUBSTITUTED, "_repository_identity_matches"),
    (TARGET_OBJECT_MISSING, "_contracted_object_exists"),
    (TARGET_REF_MOVED, "_identity_ref_still_points_at_the_contracted_sha"),
)

# Derived, never hand-written a second time (IN-01 of `23-REVIEW.md`; the already-repaired
# instance of this defect class in this codebase).
TARGET_RESOLUTION_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _predicate in _TARGET_CHECKS
)

# Every declared capability control paired with the named test that enforces it (CLAUDE.md
# § Threat models). The five per-code tests and the `_TARGET_CHECKS`/`TARGET_REACHED_GIT_VERBS`
# tests are created across this same plan (24-03) and plan 24-05; 24-05's own
# `test_every_declared_capability_control_names_a_gate_that_exists`-shaped check proves every
# name here resolves to a real test.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (TARGET_SHA_TOO_SHORT, "test_the_sha_too_short_refusal_is_load_bearing"),
    (TARGET_REPOSITORY_NOT_REGISTERED, "test_the_not_registered_refusal_is_load_bearing"),
    (TARGET_REPOSITORY_SUBSTITUTED, "test_the_substituted_refusal_is_load_bearing"),
    (TARGET_OBJECT_MISSING, "test_the_object_missing_refusal_is_load_bearing"),
    (TARGET_REF_MOVED, "test_the_ref_moved_refusal_is_load_bearing"),
    (
        "_TARGET_CHECKS",
        "test_the_declared_refusal_codes_are_derived_from_the_enforced_chain",
    ),
    ("TARGET_REACHED_GIT_VERBS", "test_the_resolver_reaches_only_the_two_declared_verbs"),
)


def _repository_block(contract: dict) -> dict:
    """`contract["repository"]` if it is a dict, else `{}` -- so a malformed contract fails the
    first chain check it reaches rather than raising `KeyError` from inside a predicate."""
    block = contract.get("repository") if isinstance(contract, dict) else None
    return block if isinstance(block, dict) else {}


def root_commit_of(*, repository_root: Path, commit: str) -> str:
    """Walk first parents from `commit` until a commit with no parents, returning its SHA -- the
    identity fingerprint `_repository_identity_matches` compares against a registration's
    declared `root_commit_sha`.

    Guards against a cycle with a visited set and raises `TargetResolutionPreconditionError` if
    one is seen: a throwaway history cannot produce a cycle, and a silent infinite loop is worse
    than a named raise.
    """
    visited: set[str] = set()
    current = commit
    while True:
        if current in visited:
            raise TargetResolutionPreconditionError(
                f"commit {current!r} is reached twice while walking first parents from "
                f"{commit!r}: a cycle in the parent graph"
            )
        visited.add(current)
        record = read_commit(current, repository_root=repository_root)
        parents = record["parents"]
        if not parents:
            return current
        current = parents[0]


def _commit_sha_is_full_length(
    contract: dict, registry: Mapping[str, TargetRegistration]
) -> bool:
    commit_sha = _repository_block(contract).get("commit_sha")
    return isinstance(commit_sha, str) and bool(_OBJECT_NAME_RE.fullmatch(commit_sha))


def _repository_is_registered(
    contract: dict, registry: Mapping[str, TargetRegistration]
) -> bool:
    repository_name = _repository_block(contract).get("repository_name")
    return isinstance(repository_name, str) and repository_name in registry


def _repository_identity_matches(
    contract: dict, registry: Mapping[str, TargetRegistration]
) -> bool:
    registration = registry[_repository_block(contract)["repository_name"]]
    try:
        head = resolve_ref(
            registration.identity_refname, repository_root=registration.repository_root
        )
        if head is None:
            return False
        observed_root = root_commit_of(
            repository_root=registration.repository_root, commit=head
        )
    except GitReadError:
        return False
    return observed_root == registration.root_commit_sha


def _contracted_object_exists(
    contract: dict, registry: Mapping[str, TargetRegistration]
) -> bool:
    registration = registry[_repository_block(contract)["repository_name"]]
    commit_sha = _repository_block(contract)["commit_sha"]
    try:
        read_commit(commit_sha, repository_root=registration.repository_root)
    except GitReadError:
        return False
    return True


def _identity_ref_still_points_at_the_contracted_sha(
    contract: dict, registry: Mapping[str, TargetRegistration]
) -> bool:
    registration = registry[_repository_block(contract)["repository_name"]]
    commit_sha = _repository_block(contract)["commit_sha"]
    try:
        resolved = resolve_ref(
            registration.identity_refname, repository_root=registration.repository_root
        )
    except GitReadError:
        return False
    return resolved == commit_sha


def target_resolution_refusal(
    contract: dict, *, registry: Mapping[str, TargetRegistration]
) -> str | None:
    """The refusal code for `contract` against `registry`, or `None` when every check in
    `_TARGET_CHECKS` holds.

    Raises `TargetResolutionPreconditionError` for a non-dict `contract` or a non-mapping
    `registry` -- a caller error, not a governance condition. Otherwise walks `_TARGET_CHECKS`
    first-match-wins, resolving the tuple and each predicate through this module's own namespace
    at call time (see the module docstring's "Behaviour" paragraph).
    """
    if not isinstance(contract, dict):
        raise TargetResolutionPreconditionError(
            f"contract must be a dict, got {type(contract).__name__}"
        )
    if not isinstance(registry, Mapping):
        raise TargetResolutionPreconditionError(
            f"registry must be a mapping, got {type(registry).__name__}"
        )
    namespace = globals()
    for code, predicate in _TARGET_CHECKS:
        if not namespace[predicate](contract, registry):
            return code
    return None


def require_resolved_target(
    contract: dict, *, registry: Mapping[str, TargetRegistration]
) -> dict:
    """`contract` unchanged when `target_resolution_refusal` returns `None`; otherwise raise
    `TargetResolutionRefusedError` carrying the exact code, mirroring
    `demo1a_profile_approval_gate.require_approved_profile`."""
    refusal = target_resolution_refusal(contract, registry=registry)
    if refusal is not None:
        repository_name = _repository_block(contract).get("repository_name")
        raise TargetResolutionRefusedError(
            refusal, detail=f"repository_name={repository_name!r}"
        )
    return contract
