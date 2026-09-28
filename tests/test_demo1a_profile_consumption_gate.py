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

import ast
import inspect
import json
from pathlib import Path
from typing import Final

import pytest
from test_demo0_summary import assert_reach_only_sanctioned_subprocess_readers
from test_demo1a_readonly_proof import _protected_root_refusal, _throwaway_git

from hayes_verify import demo1a_contracts as c
from hayes_verify import demo1a_profile_consumption_gate as g
from hayes_verify.demo1a_git_reader import MalformedObjectNameError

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
    config -- the shared setup every throwaway-history test in this module starts from.

    The target is refused before `mkdir` if it is, lies inside or contains this repository's root
    or the EMS root, whatever `tmp_path` was handed in (28-REVIEW-2.md R2-CR-01)."""
    repo = Path(tmp_path) / name
    _protected_root_refusal(repo)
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


def _imports_name_from_module(tree: ast.Module, name: str, module: str) -> bool:
    """True when `tree` (a parsed module) contains an `ImportFrom` importing `name` from
    `module` (the dotted module path exactly as it appears in the source)."""
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == module and any(
            alias.name == name for alias in node.names
        ):
            return True
    return False


def _function_calls_name(tree: ast.Module, function_name: str, called_name: str) -> bool:
    """True when a function named `function_name` anywhere in `tree` contains a `Call` whose
    callee is the bare name `called_name` -- an attribute call (`x.called_name(...)`) does not
    count, only a direct name reference, matching how this gate module actually calls its own
    helpers."""
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            for inner in ast.walk(node):
                if (
                    isinstance(inner, ast.Call)
                    and isinstance(inner.func, ast.Name)
                    and inner.func.id == called_name
                ):
                    return True
    return False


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
# CR-02, 21-11-PLAN.md Task 2: the controls proving the reachability check cannot be skipped,
# omitted or merely described
# ---------------------------------------------------------------------------------------------


def test_the_trusted_head_parameter_has_no_default() -> None:
    """T-21-93: an optional `reachable_from` defaulting to `None` would mean "skip the
    reachability check" -- the exact fail-open CR-02 closes, not a convenience. Required and
    keyword-only on both public entry points, proven by `inspect.signature` and by the `TypeError`
    each raises when called without it."""
    for func in (g.profile_consumption_refusal, g.require_consumable_profile):
        parameter = inspect.signature(func).parameters["reachable_from"]
        assert parameter.kind is inspect.Parameter.KEYWORD_ONLY, (func.__name__, parameter.kind)
        assert parameter.default is inspect.Parameter.empty, (func.__name__, parameter.default)

    document = _valid()
    with pytest.raises(TypeError):
        g.profile_consumption_refusal(document, repository_root=REPO_ROOT)  # type: ignore[call-arg]
    with pytest.raises(TypeError):
        g.require_consumable_profile(document, repository_root=REPO_ROOT)  # type: ignore[call-arg]


def test_the_gate_calls_an_ancestry_check() -> None:
    """T-21-94: the review's finding was the exact inverse of these three assertions -- a check
    described in the module's own docstring and wired nowhere. Parses the module with `ast` rather
    than reading prose: `is_ancestor` is imported from the git reader, called by name inside
    `ruling_commit_is_recorded`, and that function is called by name inside
    `profile_consumption_refusal`. See `test_the_ancestry_wiring_check_fires_on_a_module_without_it`
    for this check's mandatory non-vacuity leg."""
    tree = ast.parse(Path(g.__file__).read_text(encoding="utf-8"))
    assert _imports_name_from_module(tree, "is_ancestor", "hayes_verify.demo1a_git_reader")
    assert _function_calls_name(tree, "ruling_commit_is_recorded", "is_ancestor")
    assert _function_calls_name(tree, "profile_consumption_refusal", "ruling_commit_is_recorded")


def test_the_ancestry_wiring_check_fires_on_a_module_without_it() -> None:
    """Non-vacuity leg for `test_the_gate_calls_an_ancestry_check`, mandatory: the identical three
    assertions, applied to a synthetic module source built at test time with the ancestry call
    removed, observed reporting `False` rather than passing vacuously."""
    synthetic = (
        "from hayes_verify.demo1a_git_reader import GitReadError, read_commit\n\n"
        "def ruling_commit_is_recorded(commit, *, repository_root, reachable_from):\n"
        "    read_commit(reachable_from, repository_root=repository_root)\n"
        "    return True  # the ancestry call is deliberately missing from this synthetic module\n"
        "\n"
        "def profile_consumption_refusal(profile, *, repository_root, reachable_from):\n"
        "    return None\n"
    )
    tree = ast.parse(synthetic)
    assert not _imports_name_from_module(tree, "is_ancestor", "hayes_verify.demo1a_git_reader")
    assert not _function_calls_name(tree, "ruling_commit_is_recorded", "is_ancestor")
    assert not _function_calls_name(
        tree, "profile_consumption_refusal", "ruling_commit_is_recorded"
    )


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    """CR-02: a control declared in `CAPABILITY_CONTROL_GATES` and wired nowhere -- the review's
    own finding shape -- fails here instead of surviving a review (CLAUDE.md § Threat models).
    Copies `demo1a_git_reader.py`'s own
    `test_every_declared_capability_control_names_a_gate_that_exists` precedent by name: every
    control must be a real attribute of the gate module, every gate a real top-level `def` in this
    file, found with `ast` rather than by substring search."""
    own = Path(__file__).resolve()
    tree = ast.parse(own.read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}

    assert g.CAPABILITY_CONTROL_GATES, "the capability-control tuple is empty"
    for control, gate in g.CAPABILITY_CONTROL_GATES:
        assert hasattr(g, control), (control, gate)
        assert gate in defined, (control, gate)


def test_the_control_gate_check_fires_on_a_planted_missing_gate() -> None:
    """Non-vacuity leg for `test_every_declared_capability_control_names_a_gate_that_exists`,
    mandatory: the identical computation, run over a tuple carrying one planted control/gate pair
    where the gate is not a real test defined in this file, observed reporting it."""
    own = Path(__file__).resolve()
    tree = ast.parse(own.read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}

    planted: tuple[tuple[str, str], ...] = (
        ("REFUSAL_CODES", "test_a_planted_gate_that_does_not_exist_anywhere_in_this_file"),
    )
    failures = [
        (control, gate)
        for control, gate in planted
        if not (hasattr(g, control) and gate in defined)
    ]
    assert failures == list(planted), failures


def test_an_unresolvable_trusted_head_raises_the_precondition_error(tmp_path: Path) -> None:
    """T-21-95: a well-formed `reachable_from` absent from the repository raises
    `ProfileConsumptionPreconditionError` naming the offending value, rather than silently
    refusing the profile as though it were unruled -- a caller must be able to tell "my trusted
    head is wrong" apart from "this profile genuinely fails the check"."""
    repo, commit = _build_ruling_repo(tmp_path, record_text=_RULED_RECORD_TEXT)
    document = _developer_ruling_profile(commit=commit, path=_RULING_RECORD_PATH)
    unresolvable = "f" * 40

    with pytest.raises(g.ProfileConsumptionPreconditionError) as excinfo:
        g.profile_consumption_refusal(document, repository_root=repo, reachable_from=unresolvable)
    assert unresolvable in str(excinfo.value)


def test_a_malformed_trusted_head_raises_the_reader_own_guard(tmp_path: Path) -> None:
    """The distinct sibling leg: a malformed `reachable_from` (not a full 40-hex object name) is
    refused earlier, by `demo1a_git_reader`'s own object-name guard -- a different exception from
    `ProfileConsumptionPreconditionError` above, so the two distinct failures are visibly
    distinct."""
    repo, commit = _build_ruling_repo(tmp_path, record_text=_RULED_RECORD_TEXT)
    document = _developer_ruling_profile(commit=commit, path=_RULING_RECORD_PATH)

    with pytest.raises(MalformedObjectNameError):
        g.profile_consumption_refusal(document, repository_root=repo, reachable_from="not-a-commit")


def test_the_early_refusals_make_no_git_call(monkeypatch: pytest.MonkeyPatch) -> None:
    """A property the existing suite relied on implicitly and never stated: the approval-absent,
    malformed, fixture-marker, schema-invalid and semantically-invalid paths each return their
    code while a monkeypatched `ruling_commit_is_recorded` that fails the test if called is
    installed."""

    def _fail_if_called(*_args: object, **_kwargs: object) -> bool:
        pytest.fail("ruling_commit_is_recorded was called on an early-refusal path")

    monkeypatch.setattr(g, "ruling_commit_is_recorded", _fail_if_called)

    absent = _valid()
    del absent["approval"]
    assert (
        g.profile_consumption_refusal(
            absent, repository_root=REPO_ROOT, reachable_from=_VALID_COMMIT
        )
        == "PROFILE_APPROVAL_ABSENT"
    )

    malformed = _valid()
    malformed["approval"] = "not-a-dict"
    assert (
        g.profile_consumption_refusal(
            malformed, repository_root=REPO_ROOT, reachable_from=_VALID_COMMIT
        )
        == "PROFILE_APPROVAL_MALFORMED"
    )

    fixture_marker = _valid()
    assert (
        g.profile_consumption_refusal(
            fixture_marker, repository_root=REPO_ROOT, reachable_from=_VALID_COMMIT
        )
        == "PROFILE_APPROVAL_IS_FIXTURE_MARKER"
    )

    schema_invalid = _developer_ruling_profile(commit=_VALID_COMMIT, path=_RULING_RECORD_PATH)
    schema_invalid["ems_pin"]["ems_commit"] = "62a8955"
    assert (
        g.profile_consumption_refusal(
            schema_invalid, repository_root=REPO_ROOT, reachable_from=_VALID_COMMIT
        )
        == "PROFILE_SCHEMA_INVALID"
    )

    semantically_invalid = _developer_ruling_profile(
        commit=_VALID_COMMIT, path=_RULING_RECORD_PATH
    )
    semantically_invalid["controls"][0]["evidence_source_classes"] = ["UNDECLARED_CLASS_TOKEN"]
    assert (
        g.profile_consumption_refusal(
            semantically_invalid, repository_root=REPO_ROOT, reachable_from=_VALID_COMMIT
        )
        == "PROFILE_SEMANTICALLY_INVALID"
    )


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
