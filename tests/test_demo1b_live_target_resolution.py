"""D30-05/D30-10: 13 named tests for `src/hayes_verify/demo1b_live_target_resolution.py` (30-03).

Every test in this file runs entirely against the byte-pinned synthetic corpus (30-01) through
`demo1b_recorded_github.RecordedFetch`, with in-memory overrides for the refusal and
unavailable-read scenarios this module's chain must distinguish -- never an edited fixture, never
a live response.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_target_resolution.py
"""

from __future__ import annotations

import ast
import collections
import json
from pathlib import Path
from typing import Final

import demo1b_recorded_github
import pytest

from hayes_verify import demo1a_target_resolution
from hayes_verify import demo1b_github_transport as transport
from hayes_verify import demo1b_live_target_resolution as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
LIVE_TARGET_CONTRACT_FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1b" / "contracts" / "live_target_contract.valid.json"
)

_REGISTRY_KEY: Final[tuple[str, str, str]] = ("github.com", "oscarmackjr-twg", "RiskMVP")

_UNSET: Final[object] = object()

_COMMIT_URL: Final[str] = transport.commit_url(commit_sha=demo1b_recorded_github.COMMIT_SHA)
_TREE_URL: Final[str] = transport.tree_url(tree_sha=demo1b_recorded_github.TREE_SHA)

# The five cases test 7 drives across each of the three declared transport reads.
_UNAVAILABLE_CASES: Final[tuple[tuple[transport.RawReply, str], ...]] = (
    (transport.RawReply(401, (), b"", None), "Unauthorized: status=401"),
    (
        transport.RawReply(403, (("X-RateLimit-Remaining", "0"),), b"", None),
        "RateLimited: status=403, X-RateLimit-Remaining=0",
    ),
    (transport.RawReply(403, (), b"", None), "Forbidden: status=403"),
    (transport.RawReply(429, (), b"", None), "RateLimited: status=429"),
    (
        transport.RawReply(None, (), b"", "URLError: ConnectionRefusedError"),
        "TransportFailure: URLError: ConnectionRefusedError",
    ),
)


# -------------------------------------------------------------------------------------------
# Fixtures and small builders
# -------------------------------------------------------------------------------------------


def _contract(*, commit_sha: str | None = None) -> dict:
    """A fresh `json.loads` of the frozen live target contract fixture on every call -- never a
    shared mutable object -- with `repository.commit_sha` overridden when given."""
    document = json.loads(LIVE_TARGET_CONTRACT_FIXTURE_PATH.read_bytes().decode("utf-8"))
    if commit_sha is not None:
        document["repository"]["commit_sha"] = commit_sha
    return document


def _registry() -> dict[tuple[str, str, str], m.LiveTargetRegistration]:
    return {
        _REGISTRY_KEY: m.LiveTargetRegistration(
            "github.com", "oscarmackjr-twg", "RiskMVP", demo1b_recorded_github.REPOSITORY_ID
        )
    }


def _corpus_body(url: str) -> dict:
    corpus = demo1b_recorded_github.deep_copy_corpus()
    entry = next(entry for entry in corpus["responses"] if entry["url"] == url)
    return entry["body"]


def _repository_reply(
    *, full_name: str | None = None, repo_id: object = _UNSET, status: int = 200
) -> transport.RawReply:
    body = _corpus_body(transport.repository_url())
    if full_name is not None:
        body["full_name"] = full_name
    if repo_id is not _UNSET:
        body["id"] = repo_id
    return transport.RawReply(status, (), demo1b_recorded_github.body_bytes(body), None)


def _commit_reply(*, sha: str | None = None, status: int = 200) -> transport.RawReply:
    body = _corpus_body(_COMMIT_URL)
    if sha is not None:
        body["sha"] = sha
    return transport.RawReply(status, (), demo1b_recorded_github.body_bytes(body), None)


def _tree_reply(*, sha: str | None = None, status: int = 200) -> transport.RawReply:
    body = _corpus_body(_TREE_URL)
    if sha is not None:
        body["sha"] = sha
    return transport.RawReply(status, (), demo1b_recorded_github.body_bytes(body), None)


# -------------------------------------------------------------------------------------------
# Shared scenario drivers -- reused by their own named tests and by test 12's URL sweep
# -------------------------------------------------------------------------------------------


def _success_scenario() -> list[str]:
    fetch = demo1b_recorded_github.RecordedFetch()
    result = m.live_target_resolution(_contract(), registry=_registry(), fetch=fetch)
    assert result["refusal"] is None
    assert result["observed_repository_id"] == demo1b_recorded_github.REPOSITORY_ID
    assert result["observed_tree_sha"] == demo1b_recorded_github.TREE_SHA
    assert fetch.urls == [transport.repository_url(), _COMMIT_URL, _TREE_URL]
    return fetch.urls


def _substituted_scenarios() -> list[str]:
    urls: list[str] = []
    contract = _contract()
    registry = _registry()
    for kwargs in (
        {"full_name": "oscarmackjr-twg/RiskMVP-renamed"},
        {"repo_id": 1},
        {"repo_id": True},
        {"repo_id": "999999999"},
    ):
        fetch = demo1b_recorded_github.RecordedFetch(
            overrides={transport.repository_url(): _repository_reply(**kwargs)}
        )
        result = m.live_target_resolution(contract, registry=registry, fetch=fetch)
        assert result["refusal"] == m.TARGET_REPOSITORY_SUBSTITUTED
        assert fetch.urls == [transport.repository_url()]
        urls.extend(fetch.urls)

    redirected = demo1b_recorded_github.RecordedFetch(
        overrides={transport.repository_url(): transport.RawReply(301, (), b"", None)}
    )
    result = m.live_target_resolution(contract, registry=registry, fetch=redirected)
    assert result["refusal"] == m.TARGET_REPOSITORY_SUBSTITUTED
    assert redirected.urls == [transport.repository_url()]
    urls.extend(redirected.urls)
    return urls


def _object_missing_scenarios() -> list[str]:
    urls: list[str] = []
    contract = _contract()
    registry = _registry()
    for status in (404, 422):
        fetch = demo1b_recorded_github.RecordedFetch(
            overrides={_COMMIT_URL: transport.RawReply(status, (), b"", None)}
        )
        result = m.live_target_resolution(contract, registry=registry, fetch=fetch)
        assert result["refusal"] == m.TARGET_OBJECT_MISSING
        assert fetch.urls == [transport.repository_url(), _COMMIT_URL]
        urls.extend(fetch.urls)
    return urls


def _ref_moved_scenarios() -> list[str]:
    urls: list[str] = []
    contract = _contract()
    registry = _registry()

    drifted_commit = demo1b_recorded_github.RecordedFetch(
        overrides={_COMMIT_URL: _commit_reply(sha="c" * 40)}
    )
    result = m.live_target_resolution(contract, registry=registry, fetch=drifted_commit)
    assert result["refusal"] == m.TARGET_REF_MOVED
    assert drifted_commit.urls == [transport.repository_url(), _COMMIT_URL]
    urls.extend(drifted_commit.urls)

    drifted_tree = demo1b_recorded_github.RecordedFetch(
        overrides={_TREE_URL: _tree_reply(sha="d" * 40)}
    )
    result = m.live_target_resolution(contract, registry=registry, fetch=drifted_tree)
    assert result["refusal"] == m.TARGET_REF_MOVED
    assert drifted_tree.urls == [transport.repository_url(), _COMMIT_URL, _TREE_URL]
    urls.extend(drifted_tree.urls)
    return urls


def _unavailable_scenarios() -> list[str]:
    urls: list[str] = []
    contract = _contract()
    registry = _registry()
    for target_url in (transport.repository_url(), _COMMIT_URL, _TREE_URL):
        for reply, expected_classification in _UNAVAILABLE_CASES:
            fetch = demo1b_recorded_github.RecordedFetch(overrides={target_url: reply})
            with pytest.raises(m.LiveTargetResolutionUnavailableError) as excinfo:
                m.live_target_resolution(contract, registry=registry, fetch=fetch)
            assert excinfo.value.read_error == expected_classification
            urls.extend(fetch.urls)
    return urls


# -------------------------------------------------------------------------------------------
# 1. The positive path
# -------------------------------------------------------------------------------------------


def test_a_recorded_target_resolves_with_no_refusal() -> None:
    _success_scenario()


# -------------------------------------------------------------------------------------------
# 2. TARGET_SHA_TOO_SHORT
# -------------------------------------------------------------------------------------------


def test_the_target_sha_too_short_refusal_is_load_bearing() -> None:
    registry = _registry()
    for commit_sha in ("main", demo1b_recorded_github.COMMIT_SHA[:-1], "A" * 40):
        fetch = demo1b_recorded_github.RecordedFetch()
        result = m.live_target_resolution(
            _contract(commit_sha=commit_sha), registry=registry, fetch=fetch
        )
        assert result["refusal"] == m.TARGET_SHA_TOO_SHORT
        assert fetch.urls == []


# -------------------------------------------------------------------------------------------
# 3. TARGET_REPOSITORY_NOT_REGISTERED
# -------------------------------------------------------------------------------------------


def test_the_target_repository_not_registered_refusal_is_load_bearing() -> None:
    contract = _contract()
    other_owner_registry = {
        ("github.com", "someone-else", "RiskMVP"): m.LiveTargetRegistration(
            "github.com", "someone-else", "RiskMVP", 1
        )
    }
    for registry in ({}, other_owner_registry):
        fetch = demo1b_recorded_github.RecordedFetch()
        result = m.live_target_resolution(contract, registry=registry, fetch=fetch)
        assert result["refusal"] == m.TARGET_REPOSITORY_NOT_REGISTERED
        assert fetch.urls == []


# -------------------------------------------------------------------------------------------
# 4. TARGET_REPOSITORY_SUBSTITUTED
# -------------------------------------------------------------------------------------------


def test_the_target_repository_substituted_refusal_is_load_bearing() -> None:
    _substituted_scenarios()


# -------------------------------------------------------------------------------------------
# 5. TARGET_OBJECT_MISSING
# -------------------------------------------------------------------------------------------


def test_a_bool_repository_id_is_substituted_even_when_the_registered_id_is_one() -> None:
    """CR-05 (Phase 30 review): `True == 1` in Python, so against a legal registration id of `1`
    only the explicit `bool` exclusion refuses an API body carrying `"id": true`."""
    registry_one = {
        _REGISTRY_KEY: m.LiveTargetRegistration("github.com", "oscarmackjr-twg", "RiskMVP", 1)
    }
    positive = demo1b_recorded_github.RecordedFetch(
        overrides={transport.repository_url(): _repository_reply(repo_id=1)}
    )
    result = m.live_target_resolution(_contract(), registry=registry_one, fetch=positive)
    assert result["refusal"] is None
    assert result["observed_repository_id"] == 1

    fetch = demo1b_recorded_github.RecordedFetch(
        overrides={transport.repository_url(): _repository_reply(repo_id=True)}
    )
    result = m.live_target_resolution(_contract(), registry=registry_one, fetch=fetch)
    assert result["refusal"] == m.TARGET_REPOSITORY_SUBSTITUTED
    assert fetch.urls == [transport.repository_url()]


def test_the_target_object_missing_refusal_is_load_bearing() -> None:
    _object_missing_scenarios()


# -------------------------------------------------------------------------------------------
# 6. TARGET_REF_MOVED
# -------------------------------------------------------------------------------------------


def test_the_target_ref_moved_refusal_is_load_bearing() -> None:
    _ref_moved_scenarios()


# -------------------------------------------------------------------------------------------
# 7. TRANSPORT-05: unavailable, never a refusal
# -------------------------------------------------------------------------------------------


def test_a_forbidden_or_rate_limited_read_is_unavailable_never_a_refusal() -> None:
    _unavailable_scenarios()


# -------------------------------------------------------------------------------------------
# 8. The declared refusal codes are derived from the enforced chain
# -------------------------------------------------------------------------------------------


def test_the_declared_refusal_codes_are_derived_from_the_enforced_chain() -> None:
    assert m.LIVE_TARGET_RESOLUTION_REFUSAL_CODES == tuple(
        code for code, _predicate in m._LIVE_TARGET_CHECKS
    )
    assert m.LIVE_TARGET_RESOLUTION_REFUSAL_CODES == (
        "TARGET_SHA_TOO_SHORT",
        "TARGET_REPOSITORY_NOT_REGISTERED",
        "TARGET_REPOSITORY_SUBSTITUTED",
        "TARGET_OBJECT_MISSING",
        "TARGET_REF_MOVED",
    )
    assert (
        m.LIVE_TARGET_RESOLUTION_REFUSAL_CODES
        == demo1a_target_resolution.TARGET_RESOLUTION_REFUSAL_CODES
    )
    for code, predicate_name in m._LIVE_TARGET_CHECKS:
        assert getattr(m, code) == code
        assert callable(getattr(m, predicate_name))

    # AST: the derivation is a comprehension over _LIVE_TARGET_CHECKS, never a second
    # hand-written literal (IN-01 precedent).
    tree = ast.parse(Path(m.__file__).resolve().read_text(encoding="utf-8"))
    assignment = next(
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "LIVE_TARGET_RESOLUTION_REFUSAL_CODES"
    )
    assert isinstance(assignment, ast.Call)
    assert isinstance(assignment.func, ast.Name) and assignment.func.id == "tuple"
    assert len(assignment.args) == 1 and isinstance(assignment.args[0], ast.GeneratorExp)
    generator = assignment.args[0].generators[0]
    assert isinstance(generator.iter, ast.Name) and generator.iter.id == "_LIVE_TARGET_CHECKS"


# -------------------------------------------------------------------------------------------
# 9. First-match-wins, observed at call time
# -------------------------------------------------------------------------------------------


def test_each_check_is_first_match_wins_in_the_declared_order(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    contract = _contract()
    registry = _registry()
    for code, predicate_name in m._LIVE_TARGET_CHECKS:
        fetch = demo1b_recorded_github.RecordedFetch()
        monkeypatch.setattr(m, predicate_name, lambda _state: False, raising=True)
        result = m.live_target_resolution(contract, registry=registry, fetch=fetch)
        assert result["refusal"] == code
        monkeypatch.undo()

    # The real, unpatched chain still resolves cleanly -- the loop above left nothing rebound.
    result = m.live_target_resolution(
        contract, registry=registry, fetch=demo1b_recorded_github.RecordedFetch()
    )
    assert result["refusal"] is None


# -------------------------------------------------------------------------------------------
# 10. Only the three declared transport reads
# -------------------------------------------------------------------------------------------


def test_the_resolver_reaches_only_the_three_declared_transport_reads() -> None:
    permitted = frozenset(
        {"read_repository", "read_commit", "read_tree", "classify_response", "Fetch"}
    )
    tree = ast.parse(Path(m.__file__).resolve().read_text(encoding="utf-8"))
    parents: dict[int, ast.AST] = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[id(child)] = parent

    read_attrs: set[str] = set()
    called_attrs: set[str] = set()
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id == "demo1b_github_transport"
        ):
            read_attrs.add(node.attr)
            call_parent = parents.get(id(node))
            if isinstance(call_parent, ast.Call) and call_parent.func is node:
                called_attrs.add(node.attr)

    assert read_attrs, "no transport attribute reached -- vacuous"
    assert read_attrs <= permitted, read_attrs - permitted
    assert called_attrs == set(m.LIVE_TARGET_REACHED_TRANSPORT_READS)


# -------------------------------------------------------------------------------------------
# 11. Malformed input is a precondition error, never a refusal
# -------------------------------------------------------------------------------------------


def test_a_malformed_contract_or_registry_is_a_precondition_error_not_a_refusal() -> None:
    registry = _registry()

    no_repository = _contract()
    del no_repository["repository"]
    with pytest.raises(m.LiveTargetResolutionPreconditionError):
        m.live_target_resolution(
            no_repository, registry=registry, fetch=demo1b_recorded_github.RecordedFetch()
        )

    non_string_sha = _contract()
    non_string_sha["repository"]["commit_sha"] = 123
    with pytest.raises(m.LiveTargetResolutionPreconditionError):
        m.live_target_resolution(
            non_string_sha, registry=registry, fetch=demo1b_recorded_github.RecordedFetch()
        )

    contract = _contract()
    for bad_repository_id in (True, 0):
        bad_registry = {
            _REGISTRY_KEY: m.LiveTargetRegistration(
                "github.com", "oscarmackjr-twg", "RiskMVP", bad_repository_id
            )
        }
        with pytest.raises(m.LiveTargetResolutionPreconditionError):
            m.live_target_resolution(
                contract, registry=bad_registry, fetch=demo1b_recorded_github.RecordedFetch()
            )


def test_a_registry_entry_that_is_not_its_own_keys_registration_is_a_precondition_error() -> None:
    """WR-05 (Phase 30 review): the registration's type is pinned (a bare tuple or a look-alike
    record is refused, not read for its `repository_id`), and its own host/owner/name must equal
    the key it is stored under -- a RiskMVP key mapped to another repository's registration is a
    malformed registry. Each is refused before any fetch."""
    look_alike = collections.namedtuple(
        "LookAlike", ["repository_host", "repository_owner", "repository_name", "repository_id"]
    )
    registry_id = demo1b_recorded_github.REPOSITORY_ID
    for bad_entry in (
        ("github.com", "oscarmackjr-twg", "RiskMVP", registry_id),
        look_alike("github.com", "oscarmackjr-twg", "RiskMVP", registry_id),
        m.LiveTargetRegistration("github.com", "someone-else", "RiskMVP", registry_id),
        m.LiveTargetRegistration("github.com", "oscarmackjr-twg", "OtherRepo", registry_id),
        m.LiveTargetRegistration("gitlab.com", "oscarmackjr-twg", "RiskMVP", registry_id),
    ):
        fetch = demo1b_recorded_github.RecordedFetch()
        with pytest.raises(m.LiveTargetResolutionPreconditionError):
            m.live_target_resolution(_contract(), registry={_REGISTRY_KEY: bad_entry}, fetch=fetch)
        assert fetch.urls == [], bad_entry


# -------------------------------------------------------------------------------------------
# 12. Never a branch or ref name
# -------------------------------------------------------------------------------------------


def test_the_resolver_never_resolves_a_branch_or_ref_name() -> None:
    all_urls = (
        _success_scenario()
        + _substituted_scenarios()
        + _object_missing_scenarios()
        + _ref_moved_scenarios()
        + _unavailable_scenarios()
    )
    assert all_urls, "vacuous sweep"
    for url in all_urls:
        assert url in (
            transport.repository_url(),
            _COMMIT_URL,
            _TREE_URL,
        ), url
        assert "/branches" not in url
        assert "/git/ref" not in url
        assert "/git/refs" not in url


# -------------------------------------------------------------------------------------------
# 13. Every declared capability control names a gate that exists
# -------------------------------------------------------------------------------------------


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    tree = ast.parse(Path(__file__).resolve().read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}

    def _missing(pairs: tuple[tuple[str, str], ...]) -> list[tuple[str, str]]:
        return [
            (control, name)
            for control, name in pairs
            if not (hasattr(m, control) and name in defined)
        ]

    assert len(m.CAPABILITY_CONTROL_GATES) == 7
    assert _missing(m.CAPABILITY_CONTROL_GATES) == []
    planted = (
        ("live_target_resolution", "test_a_planted_gate_that_does_not_exist_in_this_file"),
    )
    assert _missing(planted) == list(planted)
