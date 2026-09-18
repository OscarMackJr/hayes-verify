"""D21-07/D21-08 refusal controls for `hayes_verify.demo1a_profile_consumption_gate`, on throwaway
repositories only (T-1-11): the committed-ruling-record check, the full refusal precedence, the
import closure and the module pin (T-21-10..T-21-18).

Every git write this file performs goes through `_throwaway_git`
(`tests/test_demo1a_readonly_proof.py`), imported by basename, which refuses this repository's own
root and anything outside the test's own `tmp_path` before `subprocess.run` is ever reached.
`_init_throwaway` and `_commit_files_in_throwaway` are the two throwaway-history helpers this
module adds; other plans import them by basename.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_consumption_gate.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Final

import pytest
from test_demo0_summary import assert_reach_only_sanctioned_subprocess_readers
from test_demo1a_readonly_proof import _throwaway_git

from hayes_verify import demo1a_contracts as c
from hayes_verify import demo1a_profile_consumption_gate as g

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT
    / "tests"
    / "fixtures"
    / "demo1a"
    / "contracts"
    / "supported_control_profile.fixture_approved.json"
)

# A well-formed but synthetic 40-hex commit (override 4) used wherever a test needs a
# schema-valid ruling_record citation but never resolves it against a real repository.
_VALID_COMMIT: Final[str] = "1" * 40

_RULING_RECORD_PATH: Final[str] = ".planning/phases/99-throwaway/99-RULING.md"

_RULED_RECORD_TEXT: Final[str] = (
    "# 99-RULING\n\n### Developer Ruling\n\n**Option selected (verbatim):** \"Approve\"\n"
)
_UNRULED_RECORD_TEXT: Final[str] = (
    "# 99-RULING\n\n### Developer Ruling\n\nNOT YET RULED\n"
)
_NO_SECTION_TEXT: Final[str] = "# 99-RULING\n\nNothing shaped like a ruling section here.\n"
_PARTIALLY_RULED_TEXT: Final[str] = (
    "# 99-RULING\n\n"
    "### Developer Ruling\n\n"
    "**Option selected (verbatim):** \"Approve\"\n\n"
    "### Developer Ruling\n\n"
    "NOT YET RULED\n"
)
_EMPTY_SECTION_TEXT: Final[str] = "# 99-RULING\n\n### Developer Ruling\n\n### Another Heading\n"


def _valid() -> dict:
    """A fresh `json.loads` of the committed fixture-approved profile -- never a shared mutable
    object."""
    return json.loads(FIXTURE_PATH.read_bytes().decode("utf-8"))


def _developer_ruling_profile(*, commit: str, path: str) -> dict:
    """The fixture profile with its `approval` replaced by a schema-valid DEVELOPER_RULING_RECORD
    citing `commit`/`path`."""
    document = _valid()
    document["approval"] = {
        "approval_kind": "DEVELOPER_RULING_RECORD",
        "approved_on": "2026-09-17",
        "ruling_record": {"path": path, "commit": commit},
    }
    return document


def _init_throwaway(tmp_path: Path, name: str) -> Path:
    """A bare throwaway repository under `tmp_path`, initialised with plumbing-friendly identity
    config -- the shared setup every throwaway-history test in this module starts from."""
    repo = Path(tmp_path) / name
    repo.mkdir()
    _throwaway_git(repo, "-c", "init.defaultBranch=main", "init", "-q", tmp_path=tmp_path)
    for setting, value in (
        ("user.name", "Throwaway Author"),
        ("user.email", "throwaway@example.invalid"),
    ):
        _throwaway_git(repo, "config", setting, value, tmp_path=tmp_path)
    return repo


def _commit_files_in_throwaway(
    repo: Path,
    files: dict[str, str],
    *,
    tmp_path: Path,
    parents: tuple[str, ...] = (),
    message: str,
) -> str:
    """Write each of `files` (repository-relative POSIX path -> text content) as a blob with
    `hash-object -w --stdin`, build the nested tree structure bottom-up with `mktree`, and return
    `commit-tree`'s SHA. Every git call goes through `_throwaway_git`."""
    blobs: dict[str, str] = {
        path: _throwaway_git(
            repo, "hash-object", "-w", "--stdin", tmp_path=tmp_path, stdin=content
        )
        for path, content in files.items()
    }

    def _build_tree(prefix: str) -> str:
        entries: list[str] = []
        children: set[str] = set()
        for path, blob in blobs.items():
            if not path.startswith(prefix):
                continue
            rest = path[len(prefix) :]
            if "/" in rest:
                children.add(rest.split("/", 1)[0])
            else:
                entries.append(f"100644 blob {blob}\t{rest}")
        for child in sorted(children):
            child_tree = _build_tree(f"{prefix}{child}/")
            entries.append(f"40000 tree {child_tree}\t{child}")
        stdin = "".join(f"{entry}\n" for entry in entries)
        return _throwaway_git(repo, "mktree", tmp_path=tmp_path, stdin=stdin)

    root_tree = _build_tree("")
    args = ["commit-tree", root_tree]
    for parent in parents:
        args += ["-p", parent]
    args += ["-m", message]
    return _throwaway_git(repo, *args, tmp_path=tmp_path)


def _build_ruling_repo(
    tmp_path: Path, *, record_text: str, name: str = "throwaway", reference: bool = True
) -> tuple[Path, str]:
    """A throwaway repository carrying `record_text` at `_RULING_RECORD_PATH` in one commit.

    `reference` defaults to `True` (CR-02): when true, `refs/heads/main` is pointed at the commit
    and `HEAD` is made to follow it through `_throwaway_git`, so every existing caller of this
    helper -- none of which passes `reference` explicitly -- now genuinely creates a ref, where
    before this fix none did. `reference=False` is for a caller that specifically wants an
    unreferenced (dangling) commit; this module's own dangling controls use
    `_build_dangling_ruling_repo` instead, which needs two distinct commits."""
    repo = _init_throwaway(tmp_path, name)
    commit = _commit_files_in_throwaway(
        repo,
        {_RULING_RECORD_PATH: record_text},
        tmp_path=tmp_path,
        message="add ruling record",
    )
    if reference:
        _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
        _throwaway_git(
            repo, "update-ref", "-m", "commit: add ruling record", "HEAD", commit,
            tmp_path=tmp_path,
        )
    return repo, commit


def _build_dangling_ruling_repo(
    tmp_path: Path, *, record_text: str
) -> tuple[Path, str, str]:
    """A throwaway repository carrying a referenced base commit and a second, parentless,
    unreferenced commit carrying `record_text` at `_RULING_RECORD_PATH` (CR-02). Returns `(repo,
    dangling_commit, head_commit)`: `head_commit` is the referenced base, `dangling_commit` is
    attached to nothing -- built with `hash-object`, `mktree` and `commit-tree` exactly as
    `21-REVIEW.md` CR-02 reproduces, and never given a ref."""
    repo = _init_throwaway(tmp_path, "throwaway")
    head_commit = _commit_files_in_throwaway(
        repo,
        {"README.md": "an unrelated base commit\n"},
        tmp_path=tmp_path,
        message="base commit",
    )
    _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
    _throwaway_git(
        repo, "update-ref", "-m", "commit: base", "HEAD", head_commit, tmp_path=tmp_path
    )
    dangling_commit = _commit_files_in_throwaway(
        repo,
        {_RULING_RECORD_PATH: record_text},
        tmp_path=tmp_path,
        message="add ruling record, never referenced",
    )
    return repo, dangling_commit, head_commit


# ---------------------------------------------------------------------------------------------
# T-21-10: the approval-block refusals (no repository access needed)
# ---------------------------------------------------------------------------------------------


def test_a_profile_without_an_approval_block_is_refused() -> None:
    document = _valid()
    del document["approval"]
    # `reachable_from` is never resolved on this path -- the approval-block check returns before
    # any git call is made, so `_VALID_COMMIT` (never a real commit) is safe here and at every
    # other early-refusal call site below.
    refusal = g.profile_consumption_refusal(
        document, repository_root=REPO_ROOT, reachable_from=_VALID_COMMIT
    )
    assert refusal == "PROFILE_APPROVAL_ABSENT"


@pytest.mark.parametrize(
    "approval",
    [
        "not-a-dict",
        {"approved_by": "developer"},
        {"approval_kind": "DEVELOPER_RULING_RECORD", "approved_on": "2026-09-17"},
    ],
    ids=["approval_is_a_string", "only_approved_by", "missing_ruling_record"],
)
def test_a_malformed_approval_block_is_refused(approval: object) -> None:
    document = _valid()
    document["approval"] = approval
    refusal = g.profile_consumption_refusal(
        document, repository_root=REPO_ROOT, reachable_from=_VALID_COMMIT
    )
    assert refusal == "PROFILE_APPROVAL_MALFORMED"


# ---------------------------------------------------------------------------------------------
# T-21-11: a fixture approval marker is never accepted as a developer approval, even against a
# repository that genuinely holds a fully ruled record
# ---------------------------------------------------------------------------------------------


def test_a_fixture_approval_marker_is_never_accepted_as_developer_approval(
    tmp_path: Path,
) -> None:
    repo, commit = _build_ruling_repo(tmp_path, record_text=_RULED_RECORD_TEXT)

    fixture_document = _valid()
    refusal_fixture = g.profile_consumption_refusal(
        fixture_document, repository_root=repo, reachable_from=commit
    )
    assert refusal_fixture == "PROFILE_APPROVAL_IS_FIXTURE_MARKER"

    fixture_plus_ruling = _valid()
    fixture_plus_ruling["approval"]["ruling_record"] = {
        "path": _RULING_RECORD_PATH,
        "commit": commit,
    }
    refusal_plus = g.profile_consumption_refusal(
        fixture_plus_ruling, repository_root=repo, reachable_from=commit
    )
    assert refusal_plus == "PROFILE_APPROVAL_MALFORMED"

    assert refusal_fixture is not None
    assert refusal_plus is not None


# ---------------------------------------------------------------------------------------------
# The whole-document schema/semantic checks fire ahead of any git access
# ---------------------------------------------------------------------------------------------


def test_a_profile_failing_its_schema_elsewhere_is_refused() -> None:
    document = _developer_ruling_profile(commit=_VALID_COMMIT, path=_RULING_RECORD_PATH)
    document["ems_pin"]["ems_commit"] = "62a8955"
    refusal = g.profile_consumption_refusal(
        document, repository_root=REPO_ROOT, reachable_from=_VALID_COMMIT
    )
    assert refusal == "PROFILE_SCHEMA_INVALID"


def test_a_semantically_invalid_profile_is_refused() -> None:
    document = _developer_ruling_profile(commit=_VALID_COMMIT, path=_RULING_RECORD_PATH)
    document["controls"][0]["evidence_source_classes"] = ["UNDECLARED_CLASS_TOKEN"]
    refusal = g.profile_consumption_refusal(
        document, repository_root=REPO_ROOT, reachable_from=_VALID_COMMIT
    )
    assert refusal == "PROFILE_SEMANTICALLY_INVALID"


# ---------------------------------------------------------------------------------------------
# T-21-13/D21-08: the committed-ruling-record check, on throwaway repositories
# ---------------------------------------------------------------------------------------------


def test_a_reachable_commit_missing_the_cited_path_still_reports_the_older_code(
    tmp_path: Path,
) -> None:
    """The updated form of the pre-existing `..._is_refused` test of the same shape: the cited
    commit is now referenced (CR-02 requires the new check to run and pass before this one is
    reached), and the older, weaker refusal still fires for the case it owns -- proof that the new
    reachability check does not swallow it."""
    repo = _init_throwaway(tmp_path, "throwaway")
    commit = _commit_files_in_throwaway(
        repo,
        {"README.md": "nothing ruling-shaped here\n"},
        tmp_path=tmp_path,
        message="unrelated commit",
    )
    _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
    _throwaway_git(
        repo, "update-ref", "-m", "commit: unrelated commit", "HEAD", commit, tmp_path=tmp_path
    )
    document = _developer_ruling_profile(commit=commit, path=_RULING_RECORD_PATH)
    refusal = g.profile_consumption_refusal(
        document, repository_root=repo, reachable_from=commit
    )
    assert refusal == "PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT"


def test_an_approval_citing_a_commit_absent_from_the_repository_is_refused(
    tmp_path: Path,
) -> None:
    """Deliberate change (CR-02): this test previously expected
    `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT` here. A commit that does not exist in the object
    database at all is certainly not reachable, and the new, stronger reason is the one the
    precedence order is designed to report for it -- reporting the weaker, path-shaped reason for a
    commit that is not even present would tell a reader the wrong thing about what went wrong."""
    repo, committed = _build_ruling_repo(tmp_path, record_text=_RULED_RECORD_TEXT)
    absent_commit = "f" * 40
    document = _developer_ruling_profile(commit=absent_commit, path=_RULING_RECORD_PATH)
    refusal = g.profile_consumption_refusal(
        document, repository_root=repo, reachable_from=committed
    )
    assert refusal == "PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE"


def test_an_approval_citing_an_unruled_record_is_refused(tmp_path: Path) -> None:
    repo, commit = _build_ruling_repo(tmp_path, record_text=_UNRULED_RECORD_TEXT)
    document = _developer_ruling_profile(commit=commit, path=_RULING_RECORD_PATH)
    refusal = g.profile_consumption_refusal(document, repository_root=repo, reachable_from=commit)
    assert refusal == "PROFILE_APPROVAL_RECORD_NOT_RULED"


def test_an_approval_citing_a_record_with_no_ruling_section_is_refused(tmp_path: Path) -> None:
    repo, commit = _build_ruling_repo(tmp_path, record_text=_NO_SECTION_TEXT)
    document = _developer_ruling_profile(commit=commit, path=_RULING_RECORD_PATH)
    refusal = g.profile_consumption_refusal(document, repository_root=repo, reachable_from=commit)
    assert refusal == "PROFILE_APPROVAL_RECORD_NOT_RULED"


def test_an_approval_citing_a_partially_ruled_record_is_refused(tmp_path: Path) -> None:
    repo, commit = _build_ruling_repo(tmp_path, record_text=_PARTIALLY_RULED_TEXT)
    document = _developer_ruling_profile(commit=commit, path=_RULING_RECORD_PATH)
    refusal = g.profile_consumption_refusal(document, repository_root=repo, reachable_from=commit)
    assert refusal == "PROFILE_APPROVAL_RECORD_NOT_RULED"


def test_a_developer_ruling_approval_citing_a_fully_ruled_committed_record_is_consumable(
    tmp_path: Path,
) -> None:
    repo, commit = _build_ruling_repo(tmp_path, record_text=_RULED_RECORD_TEXT)
    document = _developer_ruling_profile(commit=commit, path=_RULING_RECORD_PATH)
    assert (
        g.profile_consumption_refusal(document, repository_root=repo, reachable_from=commit)
        is None
    )


# ---------------------------------------------------------------------------------------------
# CR-02 (21-REVIEW.md): a committed-but-unreferenced ruling record must be refused, not accepted
# as "recorded" merely because it exists in the object database. RED WRITTEN 2026-09-17 against
# the committed module, before any reachability check existed -- see 21-RED-OBSERVATIONS.md.
# ---------------------------------------------------------------------------------------------


def test_a_dangling_committed_ruling_record_is_refused(tmp_path: Path) -> None:
    """A commit built with `hash-object`, `mktree` and `commit-tree` and attached to no ref is
    refused, even though its blob resolves cleanly -- the object is present, the history is not."""
    repo, dangling_commit, head_commit = _build_dangling_ruling_repo(
        tmp_path, record_text=_RULED_RECORD_TEXT
    )
    assert (
        g.blob_at_commit(dangling_commit, _RULING_RECORD_PATH, repository_root=repo) is not None
    )
    document = _developer_ruling_profile(commit=dangling_commit, path=_RULING_RECORD_PATH)
    refusal = g.profile_consumption_refusal(
        document, repository_root=repo, reachable_from=head_commit
    )
    assert refusal == "PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE"


def test_the_same_dangling_commit_is_consumable_once_it_is_reachable(tmp_path: Path) -> None:
    """The paired leg, both halves in one test: the identical commit id, blob and ruling text
    first refused while dangling, then made consumable by nothing but a branch now pointing at
    it. `now_referenced_commit == dangling_commit` is what proves the two halves compared the
    same commit, not two different ones that happen to share a refusal outcome."""
    repo, dangling_commit, head_commit = _build_dangling_ruling_repo(
        tmp_path, record_text=_RULED_RECORD_TEXT
    )
    document = _developer_ruling_profile(commit=dangling_commit, path=_RULING_RECORD_PATH)

    still_dangling_refusal = g.profile_consumption_refusal(
        document, repository_root=repo, reachable_from=head_commit
    )
    assert still_dangling_refusal == "PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE"

    _throwaway_git(
        repo,
        "update-ref",
        "-m",
        "reference the formerly dangling commit",
        "refs/heads/main",
        dangling_commit,
        tmp_path=tmp_path,
    )
    now_referenced_commit = _throwaway_git(
        repo, "rev-parse", "refs/heads/main", tmp_path=tmp_path
    )
    assert now_referenced_commit == dangling_commit

    reachable_refusal = g.profile_consumption_refusal(
        document, repository_root=repo, reachable_from=dangling_commit
    )
    assert reachable_refusal is None


# ---------------------------------------------------------------------------------------------
# `ruling_record_problems`, pure
# ---------------------------------------------------------------------------------------------


def test_ruling_record_problems_reports_each_problem_kind() -> None:
    assert g.ruling_record_problems(_NO_SECTION_TEXT) == ["NO_RULING_SECTION"]
    assert g.ruling_record_problems(_RULED_RECORD_TEXT) == []
    assert g.ruling_record_problems(_UNRULED_RECORD_TEXT) == ["RULING_SECTION_NOT_YET_RULED: 1"]
    assert g.ruling_record_problems(_EMPTY_SECTION_TEXT) == ["RULING_SECTION_EMPTY: 1"]


# ---------------------------------------------------------------------------------------------
# The refusal-code precedence tuple, and the raise-on-failure wrapper
# ---------------------------------------------------------------------------------------------


def test_the_refusal_codes_are_the_declared_precedence_tuple() -> None:
    """Deliberate change (CR-02): the tuple grows to eight, with the new code inserted at index 5,
    immediately before `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT`. Equality, not containment --
    an insertion at the wrong position would still fail here."""
    assert g.REFUSAL_CODES == (
        "PROFILE_APPROVAL_ABSENT",
        "PROFILE_APPROVAL_MALFORMED",
        "PROFILE_APPROVAL_IS_FIXTURE_MARKER",
        "PROFILE_SCHEMA_INVALID",
        "PROFILE_SEMANTICALLY_INVALID",
        "PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE",
        "PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT",
        "PROFILE_APPROVAL_RECORD_NOT_RULED",
    )
    assert len(g.REFUSAL_CODES) == 8
    assert g.REFUSAL_CODES.index("PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE") == 5


def test_require_consumable_profile_raises_with_the_refusal_code() -> None:
    document = _valid()
    del document["approval"]
    with pytest.raises(g.ProfileConsumptionRefusedError) as excinfo:
        g.require_consumable_profile(
            document, repository_root=REPO_ROOT, reachable_from=_VALID_COMMIT
        )
    assert excinfo.value.code == "PROFILE_APPROVAL_ABSENT"


# ---------------------------------------------------------------------------------------------
# T-21-14: the gate reaches subprocess only through the git reader
# ---------------------------------------------------------------------------------------------


def test_the_gate_reaches_subprocess_only_through_the_git_reader(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    sanctioned = frozenset({"hayes_verify.demo1a_git_reader"})
    assert_reach_only_sanctioned_subprocess_readers(
        Path(g.__file__),
        "hayes_verify.demo1a_profile_consumption_gate",
        monkeypatch,
        sanctioned=sanctioned,
    )
    assert_reach_only_sanctioned_subprocess_readers(
        Path(c.__file__), "hayes_verify.demo1a_contracts", monkeypatch, sanctioned=sanctioned
    )
