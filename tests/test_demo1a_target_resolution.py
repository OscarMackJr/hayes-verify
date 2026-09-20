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

import json
import re
from pathlib import Path
from typing import Final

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
