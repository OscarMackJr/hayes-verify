"""TARGET-01/02 (D24-04): the target resolver's fixture-repository recipe, its test-time builder,
and the five-code first-match-wins refusal chain.

Every fixture repository this file drives is built at test time from the committed recipe
`tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json`, replayed into a
throwaway repository under `tmp_path` through `_init_throwaway` / `_commit_files_in_throwaway`
(imported by basename from `test_demo1a_profile_consumption_gate`, not re-implemented) and
`_throwaway_git` (imported by basename from `test_demo1a_readonly_proof`). No git object is
committed into this repository anywhere (repository override 3).

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_target_resolution.py
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
from pathlib import Path
from typing import Final

import pytest
from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway, _init_throwaway
from test_demo1a_readonly_proof import _throwaway_git

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_target_resolution as t

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

FIXTURE_TARGET_REGISTRY_PATH: Final[Path] = (
    REPO_ROOT
    / "tests"
    / "fixtures"
    / "demo1a"
    / "target_repositories"
    / "fixture_target_repositories.json"
)

TARGET_CONTRACT_FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1a" / "contracts" / "target_contract.valid.json"
)

TARGET_CONTRACT_SCHEMA_PATH: Final[Path] = (
    REPO_ROOT / "schemas" / "demo1a_target_contract.schema.json"
)

FIXTURE_REPOSITORY_NAME: Final[str] = "demo1a-fixture-repository"
SUBSTITUTED_REPOSITORY_NAME: Final[str] = "demo1a-substituted-repository"


# ---------------------------------------------------------------------------------------------
# Recipe loader
# ---------------------------------------------------------------------------------------------


def _load_recipe() -> dict:
    """A fresh `json.loads` of the committed recipe's bytes on every call, never a shared mutable
    object (the `_valid()` precedent at `tests/test_demo1a_profile_consumption_gate.py:65`)."""
    return json.loads(FIXTURE_TARGET_REGISTRY_PATH.read_bytes().decode("utf-8"))


def _recipe_entry(repository_name: str) -> dict:
    """The one recipe entry named `repository_name`. Raises `KeyError` if it is not declared."""
    for entry in _load_recipe()["repositories"]:
        if entry["repository_name"] == repository_name:
            return entry
    raise KeyError(repository_name)


def _repository_name_pattern() -> str:
    """The target contract schema's own `repository_name` pattern, read out of the schema file
    rather than retyped, so this test cannot drift from the frozen Phase 21 shape it names."""
    schema = json.loads(TARGET_CONTRACT_SCHEMA_PATH.read_bytes().decode("utf-8"))
    return schema["properties"]["repository"]["properties"]["repository_name"]["pattern"]


# ---------------------------------------------------------------------------------------------
# Test-time throwaway builder
# ---------------------------------------------------------------------------------------------


def _point_ref_at(repo: Path, refname: str, commit: str, *, tmp_path: Path) -> None:
    """Point `refname` at `commit` through `_throwaway_git`'s `update-ref`, since
    `_commit_files_in_throwaway` builds a commit but updates no ref of its own."""
    _throwaway_git(repo, "update-ref", refname, commit, tmp_path=tmp_path)


def _build_fixture_repository(
    tmp_path: Path, repository_name: str
) -> tuple[Path, tuple[str, ...]]:
    """Look up `repository_name` in the committed recipe, `_init_throwaway` a repository under
    `tmp_path` named for it, replay its `commits` in order through `_commit_files_in_throwaway`
    (each commit's parents being the previous commit's SHA), point `identity_refname` at the last
    SHA through `_point_ref_at`, and return the repository path and the ordered tuple of commit
    SHAs (root commit first)."""
    entry = _recipe_entry(repository_name)
    repo = _init_throwaway(tmp_path, repository_name)
    shas: list[str] = []
    parents: tuple[str, ...] = ()
    for commit in entry["commits"]:
        sha = _commit_files_in_throwaway(
            repo,
            commit["files"],
            tmp_path=tmp_path,
            parents=parents,
            message=commit["message"],
        )
        shas.append(sha)
        parents = (sha,)
    _point_ref_at(repo, entry["identity_refname"], shas[-1], tmp_path=tmp_path)
    return repo, tuple(shas)


def _contract_for(repository_name: str, commit_sha: str) -> dict:
    """A target contract document of the frozen shape, built from the committed valid-contract
    fixture as the base with only `repository.repository_name` and `repository.commit_sha`
    replaced -- so the shape stays the schema's own and is never retyped."""
    document = json.loads(TARGET_CONTRACT_FIXTURE_PATH.read_bytes().decode("utf-8"))
    document["repository"]["repository_name"] = repository_name
    document["repository"]["commit_sha"] = commit_sha
    return document


# ---------------------------------------------------------------------------------------------
# Task 1: the recipe is well-formed, and rebuilds a resolvable throwaway repository
# ---------------------------------------------------------------------------------------------


def test_the_fixture_target_registry_document_is_well_formed() -> None:
    recipe = _load_recipe()
    assert recipe["record_kind"] == "DEMO1A_FIXTURE_TARGET_REPOSITORIES"

    names = tuple(entry["repository_name"] for entry in recipe["repositories"])
    assert names == (FIXTURE_REPOSITORY_NAME, SUBSTITUTED_REPOSITORY_NAME)

    repository_name_re = re.compile(_repository_name_pattern())
    refname_re = re.compile(reader.REFNAME_PATTERN)

    for entry in recipe["repositories"]:
        assert repository_name_re.fullmatch(entry["repository_name"])
        assert refname_re.fullmatch(entry["identity_refname"])
        assert entry["commits"], "every declared repository must carry at least one commit"
        for commit in entry["commits"]:
            assert commit["files"], f"commit {commit['message']!r} carries no files"
        last_files = entry["commits"][-1]["files"]
        for path in entry["evidence_paths"]:
            assert path in last_files


def test_the_recipe_rebuilds_a_throwaway_repository_with_a_resolvable_identity_ref(
    tmp_path: Path,
) -> None:
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)

    resolved = reader.resolve_ref(entry["identity_refname"], repository_root=repo)
    assert resolved == shas[-1]

    record = reader.read_commit(shas[-1], repository_root=repo)
    assert record["parents"] == (shas[0],)

    blobs = reader.walk_blobs(shas[-1], repository_root=repo)
    assert set(blobs) == set(entry["commits"][-1]["files"])

    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    assert contracts.target_contract_errors(contract) == []

    _other_repo, other_shas = _build_fixture_repository(tmp_path, SUBSTITUTED_REPOSITORY_NAME)
    assert other_shas[0] != shas[0], (
        "the two fixture repositories must have differing root commits"
    )


# ---------------------------------------------------------------------------------------------
# Task 2: the declared refusal codes are derived from the enforced chain
# ---------------------------------------------------------------------------------------------


def test_the_declared_refusal_codes_are_derived_from_the_enforced_chain() -> None:
    assert t.TARGET_RESOLUTION_REFUSAL_CODES == tuple(
        code for code, _predicate in t._TARGET_CHECKS
    )
    assert t.TARGET_RESOLUTION_REFUSAL_CODES == (
        "TARGET_SHA_TOO_SHORT",
        "TARGET_REPOSITORY_NOT_REGISTERED",
        "TARGET_REPOSITORY_SUBSTITUTED",
        "TARGET_OBJECT_MISSING",
        "TARGET_REF_MOVED",
    )
    assert len(set(t.TARGET_RESOLUTION_REFUSAL_CODES)) == 5
    for code, predicate_name in t._TARGET_CHECKS:
        assert getattr(t, code) == code
        assert callable(getattr(t, predicate_name))


# ---------------------------------------------------------------------------------------------
# Task 3: the positive path -- a registered repository at the contracted SHA is not refused
# ---------------------------------------------------------------------------------------------


def _registration_for(
    tmp_path: Path,
    repository_name: str,
    *,
    repository_root: Path | None = None,
    root_commit_sha: str | None = None,
    identity_refname: str | None = None,
) -> tuple[t.TargetRegistration, tuple[str, ...]]:
    """Build the named fixture repository, measure its root commit through
    `demo1a_target_resolution.root_commit_of`, and return a `TargetRegistration` whose fields are
    the measured ones unless a keyword overrides them, alongside the built commit SHAs so a caller
    can name the contracted SHA without rebuilding. Every override defaults to `None` and is
    resolved at call time, so a refusal test can substitute a wrong root, a wrong ref or a wrong
    root path one field at a time without a second builder."""
    entry = _recipe_entry(repository_name)
    repo, shas = _build_fixture_repository(tmp_path, repository_name)
    measured_root = t.root_commit_of(repository_root=repo, commit=shas[-1])
    registration = t.TargetRegistration(
        repository_root=repo if repository_root is None else repository_root,
        root_commit_sha=measured_root if root_commit_sha is None else root_commit_sha,
        identity_refname=(
            entry["identity_refname"] if identity_refname is None else identity_refname
        ),
    )
    return registration, shas


def test_a_registered_repository_at_the_contracted_sha_is_not_refused(tmp_path: Path) -> None:
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    registry = {FIXTURE_REPOSITORY_NAME: registration}

    assert t.target_resolution_refusal(contract, registry=registry) is None
    result = t.require_resolved_target(contract, registry=registry)
    assert result is contract


def test_the_root_commit_fingerprint_is_the_parentless_commit(tmp_path: Path) -> None:
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    root = t.root_commit_of(repository_root=repo, commit=shas[-1])
    assert root == shas[0]

    record = reader.read_commit(shas[0], repository_root=repo)
    assert record["parents"] == ()

    other_repo, other_shas = _build_fixture_repository(tmp_path, SUBSTITUTED_REPOSITORY_NAME)
    other_root = t.root_commit_of(repository_root=other_repo, commit=other_shas[-1])
    assert other_root != root


def test_the_resolver_reaches_only_the_two_declared_verbs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    registry = {FIXTURE_REPOSITORY_NAME: registration}

    recorded: list[str] = []
    real_run_git = reader._run_git

    def _recording_run_git(verb: str, *args: str, repository_root: Path):
        recorded.append(verb)
        return real_run_git(verb, *args, repository_root=repository_root)

    monkeypatch.setattr(reader, "_run_git", _recording_run_git)
    # Clear immediately before the call under measurement, so the builder's own calls (made
    # before this rebind, through the real _run_git) are never counted.
    recorded.clear()

    refusal = t.target_resolution_refusal(contract, registry=registry)

    assert refusal is None
    assert set(recorded) == set(t.TARGET_REACHED_GIT_VERBS)
    assert t.TARGET_REACHED_GIT_VERBS <= reader.ALLOWED_GIT_VERBS


def _digest_tree(root: Path) -> dict[str, str]:
    """A sorted mapping of every path under `root` to its bytes digest."""
    return {
        str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def test_the_resolution_writes_nothing_to_the_fixture_repository(tmp_path: Path) -> None:
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    registry = {FIXTURE_REPOSITORY_NAME: registration}

    # Run once first, so git's own first-read caching is not mistaken for a write by the
    # before/after comparison below.
    assert t.target_resolution_refusal(contract, registry=registry) is None

    before = _digest_tree(registration.repository_root)
    assert t.target_resolution_refusal(contract, registry=registry) is None
    after = _digest_tree(registration.repository_root)

    assert before == after


# ---------------------------------------------------------------------------------------------
# Plan 24-05 Task 1: one named test per refusal code, each driven by a real throwaway condition
# ---------------------------------------------------------------------------------------------

_HEX_DIGITS: Final[str] = "0123456789abcdef"


def _flip_hex_digit(value: str, index: int) -> str:
    """`value` with the hex digit at `index` replaced by a different hex digit -- deterministic,
    never the same character twice."""
    current = value[index]
    replacement = next(digit for digit in _HEX_DIGITS if digit != current)
    return value[:index] + replacement + value[index + 1 :]


def _derive_absent_sha(repository_root: Path, real_shas: tuple[str, ...]) -> str:
    """Flip the last hex digit of `real_shas[-1]`; if the flipped value happens to collide with a
    real built commit, retry once by flipping the second-to-last digit instead. Confirms genuine
    absence through `demo1a_git_reader.read_commit` before returning, so a hard-coded literal
    could never make this test vacuous if the recipe changes."""
    last_index = len(real_shas[-1]) - 1
    candidate = _flip_hex_digit(real_shas[-1], last_index)
    if candidate in real_shas:
        candidate = _flip_hex_digit(real_shas[-1], last_index - 1)
    assert candidate not in real_shas, "both flips collided with a real commit -- recipe changed"
    with pytest.raises(reader.GitReadError):
        reader.read_commit(candidate, repository_root=repository_root)
    return candidate


def _assert_refusal_and_raise(contract: dict, registry: dict, expected_code: str) -> None:
    """The property every one of the five named tests below proves: the returned code equals
    `expected_code`, and `require_resolved_target` raises `TargetResolutionRefusedError` carrying
    that same code -- so the raising wrapper and the returning entry cannot drift."""
    assert t.target_resolution_refusal(contract, registry=registry) == expected_code
    with pytest.raises(t.TargetResolutionRefusedError) as excinfo:
        t.require_resolved_target(contract, registry=registry)
    assert excinfo.value.code == expected_code


def test_a_short_commit_sha_is_refused_before_any_git_call(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    short_contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1][:7])

    recorded: list[str] = []
    real_run_git = reader._run_git

    def _recording_run_git(verb: str, *args: str, repository_root: Path):
        recorded.append(verb)
        return real_run_git(verb, *args, repository_root=repository_root)

    monkeypatch.setattr(reader, "_run_git", _recording_run_git)
    # Clear immediately before the call under measurement, so the registration builder's own
    # calls (made before this rebind, through the real _run_git) are never counted.
    recorded.clear()

    _assert_refusal_and_raise(short_contract, registry, t.TARGET_SHA_TOO_SHORT)
    assert recorded == [], (
        "no caller-supplied identity value may reach git's argv before the sha-length check"
    )

    # Companion: OBJECT_NAME_PATTERN is lowercase-only, so a forty-hex-but-uppercase SHA is
    # refused at the same position, not admitted as well-formed.
    uppercase_contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1].upper())
    assert (
        t.target_resolution_refusal(uppercase_contract, registry=registry)
        == t.TARGET_SHA_TOO_SHORT
    )


def test_an_unregistered_repository_name_is_refused(tmp_path: Path) -> None:
    registration, shas = _registration_for(tmp_path, SUBSTITUTED_REPOSITORY_NAME)
    registry = {SUBSTITUTED_REPOSITORY_NAME: registration}
    assert registry, "the registry must carry the other repository, not be empty"

    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    _assert_refusal_and_raise(contract, registry, t.TARGET_REPOSITORY_NOT_REGISTERED)


def test_a_substituted_repository_is_refused(tmp_path: Path) -> None:
    fixture_repo, fixture_shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    substituted_repo, substituted_shas = _build_fixture_repository(
        tmp_path, SUBSTITUTED_REPOSITORY_NAME
    )
    fixture_root = t.root_commit_of(repository_root=fixture_repo, commit=fixture_shas[-1])
    substituted_entry = _recipe_entry(SUBSTITUTED_REPOSITORY_NAME)

    substituted_registration = t.TargetRegistration(
        repository_root=substituted_repo,
        root_commit_sha=fixture_root,
        identity_refname=substituted_entry["identity_refname"],
    )
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, substituted_shas[-1])
    registry = {FIXTURE_REPOSITORY_NAME: substituted_registration}

    _assert_refusal_and_raise(contract, registry, t.TARGET_REPOSITORY_SUBSTITUTED)

    corrected_root = t.root_commit_of(
        repository_root=substituted_repo, commit=substituted_shas[-1]
    )
    corrected_registration = substituted_registration._replace(root_commit_sha=corrected_root)
    corrected_registry = {FIXTURE_REPOSITORY_NAME: corrected_registration}
    assert (
        t.target_resolution_refusal(contract, registry=corrected_registry)
        != t.TARGET_REPOSITORY_SUBSTITUTED
    )


def test_a_missing_object_is_refused(tmp_path: Path) -> None:
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    absent_sha = _derive_absent_sha(registration.repository_root, shas)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, absent_sha)

    _assert_refusal_and_raise(contract, registry, t.TARGET_OBJECT_MISSING)


def test_a_moved_identity_ref_is_refused(tmp_path: Path) -> None:
    """The chain's answer for a contract naming the first of a two-commit fixture repository's
    commits, while its identity ref points at the second -- and why the position is meaningful:
    the first commit is a real object (not the missing-object case), the repository's root
    commit still matches (not the substitution case), and `resolve_ref` disagrees with the
    contracted SHA."""
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[0])

    # Not the missing-object case: the first commit is a real object in the repository.
    reader.read_commit(shas[0], repository_root=registration.repository_root)
    # Not the substitution case: the repository's own root commit still matches.
    assert t._repository_identity_matches(contract, registry) is True
    # The disagreement itself: the identity ref resolves to the second commit, not the first.
    resolved_head = reader.resolve_ref(
        registration.identity_refname, repository_root=registration.repository_root
    )
    assert resolved_head == shas[-1]
    assert resolved_head != shas[0]

    _assert_refusal_and_raise(contract, registry, t.TARGET_REF_MOVED)


def test_each_declared_code_is_individually_reachable(tmp_path: Path) -> None:
    """D24-04's own reachability requirement, measured rather than claimed: run all five Task 1
    drivers in one table, collect the returned codes, and assert the collected set equals
    `set(TARGET_RESOLUTION_REFUSAL_CODES)` with no two drivers returning the same code. A code no
    driver can produce fails this test, which is what makes "individually reachable" a
    measurement rather than a claim."""

    def _short_sha_case() -> tuple[dict, dict]:
        case_dir = tmp_path / "case_short_sha"
        case_dir.mkdir()
        registration, shas = _registration_for(case_dir, FIXTURE_REPOSITORY_NAME)
        contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1][:7])
        return contract, {FIXTURE_REPOSITORY_NAME: registration}

    def _not_registered_case() -> tuple[dict, dict]:
        case_dir = tmp_path / "case_not_registered"
        case_dir.mkdir()
        registration, shas = _registration_for(case_dir, SUBSTITUTED_REPOSITORY_NAME)
        contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
        return contract, {SUBSTITUTED_REPOSITORY_NAME: registration}

    def _substituted_case() -> tuple[dict, dict]:
        case_dir = tmp_path / "case_substituted"
        case_dir.mkdir()
        fixture_repo, fixture_shas = _build_fixture_repository(case_dir, FIXTURE_REPOSITORY_NAME)
        substituted_repo, substituted_shas = _build_fixture_repository(
            case_dir, SUBSTITUTED_REPOSITORY_NAME
        )
        fixture_root = t.root_commit_of(repository_root=fixture_repo, commit=fixture_shas[-1])
        registration = t.TargetRegistration(
            repository_root=substituted_repo,
            root_commit_sha=fixture_root,
            identity_refname=_recipe_entry(SUBSTITUTED_REPOSITORY_NAME)["identity_refname"],
        )
        contract = _contract_for(FIXTURE_REPOSITORY_NAME, substituted_shas[-1])
        return contract, {FIXTURE_REPOSITORY_NAME: registration}

    def _object_missing_case() -> tuple[dict, dict]:
        case_dir = tmp_path / "case_object_missing"
        case_dir.mkdir()
        registration, shas = _registration_for(case_dir, FIXTURE_REPOSITORY_NAME)
        absent_sha = _derive_absent_sha(registration.repository_root, shas)
        contract = _contract_for(FIXTURE_REPOSITORY_NAME, absent_sha)
        return contract, {FIXTURE_REPOSITORY_NAME: registration}

    def _ref_moved_case() -> tuple[dict, dict]:
        case_dir = tmp_path / "case_ref_moved"
        case_dir.mkdir()
        registration, shas = _registration_for(case_dir, FIXTURE_REPOSITORY_NAME)
        contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[0])
        return contract, {FIXTURE_REPOSITORY_NAME: registration}

    drivers = (
        (t.TARGET_SHA_TOO_SHORT, _short_sha_case),
        (t.TARGET_REPOSITORY_NOT_REGISTERED, _not_registered_case),
        (t.TARGET_REPOSITORY_SUBSTITUTED, _substituted_case),
        (t.TARGET_OBJECT_MISSING, _object_missing_case),
        (t.TARGET_REF_MOVED, _ref_moved_case),
    )

    observed: list[str] = []
    for expected_code, driver in drivers:
        contract, registry = driver()
        code = t.target_resolution_refusal(contract, registry=registry)
        assert code == expected_code
        observed.append(code)

    assert set(observed) == set(t.TARGET_RESOLUTION_REFUSAL_CODES)
    assert len(set(observed)) == len(observed)


# ---------------------------------------------------------------------------------------------
# Plan 24-05 Task 2: a load-bearing leg for every code, and for the chain itself
# ---------------------------------------------------------------------------------------------


def test_the_sha_too_short_refusal_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The real answer first, then `_commit_sha_is_full_length` neutralised on the module. The
    chain proceeds to check 4 with the same still-malformed SHA, which `read_commit` refuses
    loudly through `MalformedObjectNameError` rather than the swallowed `GitReadError` every
    other check catches -- the module docstring's own documented "Behaviour" paragraph, proven
    rather than merely asserted: a regression in check 1 surfaces loudly, it is not silently
    absorbed by a later check."""
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1][:7])

    assert t.target_resolution_refusal(contract, registry=registry) == t.TARGET_SHA_TOO_SHORT

    monkeypatch.setattr(t, "_commit_sha_is_full_length", lambda *_a: True, raising=True)
    with pytest.raises(reader.MalformedObjectNameError):
        t.target_resolution_refusal(contract, registry=registry)


def test_the_not_registered_refusal_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The real answer first, then `_repository_is_registered` neutralised on the module. Every
    later check indexes `registry[repository_name]` unguarded -- there is no repository entry to
    read once registration is no longer confirmed, so the chain surfaces a `KeyError` rather than
    silently treating an absent registration as present. This is what proves check 2 is what
    protects checks 3 through 5 from an unguarded lookup, not merely that it returns a code."""
    registration, shas = _registration_for(tmp_path, SUBSTITUTED_REPOSITORY_NAME)
    registry = {SUBSTITUTED_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])

    assert (
        t.target_resolution_refusal(contract, registry=registry)
        == t.TARGET_REPOSITORY_NOT_REGISTERED
    )

    monkeypatch.setattr(t, "_repository_is_registered", lambda *_a: True, raising=True)
    with pytest.raises(KeyError):
        t.target_resolution_refusal(contract, registry=registry)


def test_the_substituted_refusal_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The real answer first, then `_repository_identity_matches` neutralised on the module. The
    same substituted registration now passes every remaining check (the contracted commit is
    real in the substituted repository and its own ref still points at it), so the chain's
    answer becomes `None` -- the named follow-on, not merely "not the same code"."""
    fixture_repo, fixture_shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    substituted_repo, substituted_shas = _build_fixture_repository(
        tmp_path, SUBSTITUTED_REPOSITORY_NAME
    )
    fixture_root = t.root_commit_of(repository_root=fixture_repo, commit=fixture_shas[-1])
    substituted_entry = _recipe_entry(SUBSTITUTED_REPOSITORY_NAME)
    registration = t.TargetRegistration(
        repository_root=substituted_repo,
        root_commit_sha=fixture_root,
        identity_refname=substituted_entry["identity_refname"],
    )
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, substituted_shas[-1])
    registry = {FIXTURE_REPOSITORY_NAME: registration}

    assert (
        t.target_resolution_refusal(contract, registry=registry)
        == t.TARGET_REPOSITORY_SUBSTITUTED
    )

    monkeypatch.setattr(t, "_repository_identity_matches", lambda *_a: True, raising=True)
    assert t.target_resolution_refusal(contract, registry=registry) is None


def test_the_object_missing_refusal_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The real answer first, then `_contracted_object_exists` neutralised on the module. Check 5
    then runs against the still-absent SHA: the identity ref resolves to the real head commit,
    which disagrees with the absent one, so the chain's answer becomes `TARGET_REF_MOVED` -- the
    named later code, not merely "not the same code"."""
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    absent_sha = _derive_absent_sha(registration.repository_root, shas)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, absent_sha)

    assert t.target_resolution_refusal(contract, registry=registry) == t.TARGET_OBJECT_MISSING

    monkeypatch.setattr(t, "_contracted_object_exists", lambda *_a: True, raising=True)
    assert t.target_resolution_refusal(contract, registry=registry) == t.TARGET_REF_MOVED


def test_the_ref_moved_refusal_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The real answer first, then `_identity_ref_still_points_at_the_contracted_sha` neutralised
    on the module -- the last check in the chain, so the answer becomes `None`, the named
    follow-on."""
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[0])

    assert t.target_resolution_refusal(contract, registry=registry) == t.TARGET_REF_MOVED

    monkeypatch.setattr(
        t, "_identity_ref_still_points_at_the_contracted_sha", lambda *_a: True, raising=True
    )
    assert t.target_resolution_refusal(contract, registry=registry) is None


def test_the_declared_chain_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Override 30's shape, applied to `_TARGET_CHECKS` itself: rebound to a single-pair tuple
    naming only the last check, the same short-SHA driver that would otherwise be caught at
    position 1 is instead answered by the last check alone -- proof the chain reads the tuple on
    the module at call time rather than closing over it, which is what keeps
    `TARGET_RESOLUTION_REFUSAL_CODES`'s derivation from being decorative."""
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1][:7])

    assert t.target_resolution_refusal(contract, registry=registry) == t.TARGET_SHA_TOO_SHORT

    last_only = (t._TARGET_CHECKS[-1],)
    assert last_only != t._TARGET_CHECKS
    monkeypatch.setattr(t, "_TARGET_CHECKS", last_only, raising=True)
    assert t.target_resolution_refusal(contract, registry=registry) == t.TARGET_REF_MOVED


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    """Every control in `CAPABILITY_CONTROL_GATES` is a real attribute of the module and every
    gate a real top-level `def` in this file, found with `ast`; a planted pair whose gate does
    not exist is reported by the same computation. Plan 24-03 Task 2 wrote those pairs naming
    tests that did not exist yet; this is where that debt is settled."""
    tree = ast.parse(Path(__file__).resolve().read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}

    def _missing(pairs: tuple[tuple[str, str], ...]) -> list[tuple[str, str]]:
        return [
            (control, name)
            for control, name in pairs
            if not (hasattr(t, control) and name in defined)
        ]

    assert len(t.CAPABILITY_CONTROL_GATES) == 7
    assert _missing(t.CAPABILITY_CONTROL_GATES) == []
    planted = (
        ("target_resolution_refusal", "test_a_planted_gate_that_does_not_exist_in_this_file"),
    )
    assert _missing(planted) == list(planted)


def test_a_predicate_rebinding_through_a_keyword_default_would_not_be_observed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Phase 23's W2, restated for this module: a default argument captures a predicate at `def`
    time, so a constant bound that way would prove nothing about a live rebinding. Reuses the
    substituted-repository driver, whose clean real-vs-neutralised transition
    (`TARGET_REPOSITORY_SUBSTITUTED` -> `None`) is proven in
    `test_the_substituted_refusal_is_load_bearing` above -- contrasted here against a closed-over
    default that never observes the same rebinding."""
    fixture_repo, fixture_shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    substituted_repo, substituted_shas = _build_fixture_repository(
        tmp_path, SUBSTITUTED_REPOSITORY_NAME
    )
    fixture_root = t.root_commit_of(repository_root=fixture_repo, commit=fixture_shas[-1])
    substituted_entry = _recipe_entry(SUBSTITUTED_REPOSITORY_NAME)
    registration = t.TargetRegistration(
        repository_root=substituted_repo,
        root_commit_sha=fixture_root,
        identity_refname=substituted_entry["identity_refname"],
    )
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, substituted_shas[-1])
    registry = {FIXTURE_REPOSITORY_NAME: registration}

    def _closed_over_check(
        contract: dict,
        registry: dict,
        *,
        predicate=t._repository_identity_matches,
    ) -> bool:
        """A default argument captures the predicate at `def` time -- the shape this module's
        own design deliberately avoids."""
        return predicate(contract, registry)

    assert _closed_over_check(contract, registry) is False
    assert (
        t.target_resolution_refusal(contract, registry=registry)
        == t.TARGET_REPOSITORY_SUBSTITUTED
    )

    monkeypatch.setattr(t, "_repository_identity_matches", lambda *_a: True, raising=True)

    # The closed-over default is unaffected by the rebinding: still the original function object.
    assert _closed_over_check(contract, registry) is False
    # `target_resolution_refusal` resolves the same predicate by name at call time, so it does
    # observe the rebinding.
    assert t.target_resolution_refusal(contract, registry=registry) is None
