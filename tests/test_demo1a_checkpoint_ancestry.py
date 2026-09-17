"""D21-12: `hayes_verify.demo1a_checkpoint_ancestry` proven on throwaway baselines only (T-1-11).

Every negative control here builds its own throwaway git history under `tmp_path` with the
`_init_throwaway`/`_commit_files_in_throwaway` helpers from `test_demo1a_profile_consumption_gate`
(imported by basename), which in turn go through `_throwaway_git`
(`test_demo1a_readonly_proof.py`) -- the same refusal of this repository's own root that every
other Phase 20/21 throwaway-history test relies on. No git write verb is spelled directly in this
file.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_checkpoint_ancestry.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

import pytest
from test_demo0_summary import assert_reach_only_sanctioned_subprocess_readers
from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway, _init_throwaway

from hayes_verify import demo1a_checkpoint_ancestry as a

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
ANCESTRY_SOURCE: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "demo1a_checkpoint_ancestry.py"

SANCTIONED_SUBPROCESS_READERS: Final[frozenset[str]] = frozenset(
    {"hayes_verify.demo1a_git_reader"}
)

_EMPTY_TREE_CONTENT: Final[dict[str, str]] = {".gitkeep": "placeholder\n"}


def _base_files() -> dict[str, str]:
    """A fresh mapping for the throwaway history's base commit -- never a shared mutable object,
    since `_commit_files_in_throwaway` needs the full accumulated file set at every commit."""
    return dict(_EMPTY_TREE_CONTENT)


# ---------------------------------------------------------------------------------------------
# Task 1: the tracer shape -- a planted pre-ruling Phase 22 directory commit is reported
# ---------------------------------------------------------------------------------------------


def test_a_phase_directory_commit_before_the_ruling_is_reported(tmp_path: Path) -> None:
    """B -> X -> R -> Y. X adds a Phase 22 directory path before the ruling commit R; Y adds a
    Phase 23 directory path after it. The walk returns exactly one finding: commit X, naming only
    the one path X added."""
    repo = _init_throwaway(tmp_path, "throwaway")

    base_files = _base_files()
    base_commit = _commit_files_in_throwaway(
        repo, base_files, tmp_path=tmp_path, message="base"
    )

    x_files = dict(base_files)
    x_files[".planning/phases/22-applicability/22-CONTEXT.md"] = "phase 22 context\n"
    x_commit = _commit_files_in_throwaway(
        repo, x_files, tmp_path=tmp_path, parents=(base_commit,), message="add phase 22 dir"
    )

    r_files = dict(x_files)
    r_files[".planning/phases/21-x/21-CHECKPOINT-CONTRACTS-REVIEW.md"] = "ruling\n"
    ruling_commit = _commit_files_in_throwaway(
        repo, r_files, tmp_path=tmp_path, parents=(x_commit,), message="ruling"
    )

    y_files = dict(r_files)
    y_files[".planning/phases/23-profile/23-CONTEXT.md"] = "phase 23 context\n"
    head_commit = _commit_files_in_throwaway(
        repo, y_files, tmp_path=tmp_path, parents=(ruling_commit,), message="add phase 23 dir"
    )

    findings = a.pre_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=head_commit,
    )
    assert findings == (
        {
            "commit": x_commit,
            "paths": (".planning/phases/22-applicability/22-CONTEXT.md",),
        },
    )


def test_commits_after_the_ruling_are_not_reported(tmp_path: Path) -> None:
    """The same history as above, without X: B -> R -> Y. R is the ruling commit itself and Y is
    strictly after it; both are post-ruling and neither is reported, even though Y adds a Phase 23
    directory path."""
    repo = _init_throwaway(tmp_path, "throwaway")

    base_files = _base_files()
    base_commit = _commit_files_in_throwaway(
        repo, base_files, tmp_path=tmp_path, message="base"
    )

    r_files = dict(base_files)
    r_files[".planning/phases/21-x/21-CHECKPOINT-CONTRACTS-REVIEW.md"] = "ruling\n"
    ruling_commit = _commit_files_in_throwaway(
        repo, r_files, tmp_path=tmp_path, parents=(base_commit,), message="ruling"
    )

    y_files = dict(r_files)
    y_files[".planning/phases/23-profile/23-CONTEXT.md"] = "phase 23 context\n"
    head_commit = _commit_files_in_throwaway(
        repo, y_files, tmp_path=tmp_path, parents=(ruling_commit,), message="add phase 23 dir"
    )

    findings = a.pre_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=head_commit,
    )
    assert findings == ()


# ---------------------------------------------------------------------------------------------
# Task 2: the remaining planted shapes
# ---------------------------------------------------------------------------------------------


def test_a_new_demo1a_artifact_committed_before_the_ruling_is_reported(tmp_path: Path) -> None:
    """A pre-ruling commit adding a new `demo1a_`-namespace module outside the pinned sets is
    reported."""
    repo = _init_throwaway(tmp_path, "throwaway")
    base_files = _base_files()
    base_commit = _commit_files_in_throwaway(repo, base_files, tmp_path=tmp_path, message="base")

    x_files = dict(base_files)
    x_files["src/hayes_verify/demo1a_applicability.py"] = "# new module\n"
    x_commit = _commit_files_in_throwaway(
        repo, x_files, tmp_path=tmp_path, parents=(base_commit,), message="add new module"
    )

    r_files = dict(x_files)
    r_files[".planning/phases/21-x/21-CHECKPOINT-CONTRACTS-REVIEW.md"] = "ruling\n"
    ruling_commit = _commit_files_in_throwaway(
        repo, r_files, tmp_path=tmp_path, parents=(x_commit,), message="ruling"
    )

    findings = a.pre_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=ruling_commit,
    )
    assert findings == (
        {"commit": x_commit, "paths": ("src/hayes_verify/demo1a_applicability.py",)},
    )


def test_a_phase_twenty_one_path_committed_before_the_ruling_is_not_reported(
    tmp_path: Path,
) -> None:
    """A pre-ruling commit modifying an already-pinned Phase 21 path is not reported: it is a
    DEMO-1A namespace path, but it is a member of the pinned union, so neither half of the
    definition fires."""
    repo = _init_throwaway(tmp_path, "throwaway")
    base_files = _base_files()
    base_files["schemas/demo1a_target_contract.schema.json"] = "{}\n"
    base_commit = _commit_files_in_throwaway(repo, base_files, tmp_path=tmp_path, message="base")

    x_files = dict(base_files)
    x_files["schemas/demo1a_target_contract.schema.json"] = '{"changed": true}\n'
    x_commit = _commit_files_in_throwaway(
        repo, x_files, tmp_path=tmp_path, parents=(base_commit,), message="edit pinned path"
    )

    r_files = dict(x_files)
    r_files[".planning/phases/21-x/21-CHECKPOINT-CONTRACTS-REVIEW.md"] = "ruling\n"
    ruling_commit = _commit_files_in_throwaway(
        repo, r_files, tmp_path=tmp_path, parents=(x_commit,), message="ruling"
    )

    findings = a.pre_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=ruling_commit,
    )
    assert findings == ()


def test_a_side_branch_commit_merged_after_the_ruling_is_reported(tmp_path: Path) -> None:
    """A side-branch commit S, off the base and never an ancestor of the ruling commit R, is
    merged into the main line after R. S is reported (it is pre-ruling by ancestry, whatever its
    merge date); the merge commit M itself is not, since M is post-ruling and carries no diff of
    its own beyond the merge."""
    repo = _init_throwaway(tmp_path, "throwaway")
    base_files = _base_files()
    base_commit = _commit_files_in_throwaway(repo, base_files, tmp_path=tmp_path, message="base")

    r_files = dict(base_files)
    r_files[".planning/phases/21-x/21-CHECKPOINT-CONTRACTS-REVIEW.md"] = "ruling\n"
    ruling_commit = _commit_files_in_throwaway(
        repo, r_files, tmp_path=tmp_path, parents=(base_commit,), message="ruling"
    )

    s_files = dict(base_files)
    s_files[".planning/phases/24-target/24-CONTEXT.md"] = "phase 24 context\n"
    side_commit = _commit_files_in_throwaway(
        repo, s_files, tmp_path=tmp_path, parents=(base_commit,), message="side branch"
    )

    merge_files = dict(r_files)
    merge_files[".planning/phases/24-target/24-CONTEXT.md"] = "phase 24 context\n"
    merge_commit = _commit_files_in_throwaway(
        repo,
        merge_files,
        tmp_path=tmp_path,
        parents=(ruling_commit, side_commit),
        message="merge side branch after ruling",
    )

    findings = a.pre_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=merge_commit,
    )
    assert findings == (
        {"commit": side_commit, "paths": (".planning/phases/24-target/24-CONTEXT.md",)},
    )


def test_ancestry_not_timestamps_decides_predating(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A commit dated 2030 placed before the ruling in the commit graph is reported; a commit
    dated 2001 placed after the ruling in the commit graph is not. Only graph position decides."""
    repo = _init_throwaway(tmp_path, "throwaway")
    base_files = _base_files()
    base_commit = _commit_files_in_throwaway(repo, base_files, tmp_path=tmp_path, message="base")

    x_files = dict(base_files)
    x_files[".planning/phases/25-collectors/25-CONTEXT.md"] = "phase 25 context\n"
    monkeypatch.setenv("GIT_AUTHOR_DATE", "2030-01-01T00:00:00+00:00")
    monkeypatch.setenv("GIT_COMMITTER_DATE", "2030-01-01T00:00:00+00:00")
    future_dated_pre_ruling_commit = _commit_files_in_throwaway(
        repo,
        x_files,
        tmp_path=tmp_path,
        parents=(base_commit,),
        message="future-dated, pre-ruling",
    )
    monkeypatch.delenv("GIT_AUTHOR_DATE", raising=False)
    monkeypatch.delenv("GIT_COMMITTER_DATE", raising=False)

    r_files = dict(x_files)
    r_files[".planning/phases/21-x/21-CHECKPOINT-CONTRACTS-REVIEW.md"] = "ruling\n"
    ruling_commit = _commit_files_in_throwaway(
        repo,
        r_files,
        tmp_path=tmp_path,
        parents=(future_dated_pre_ruling_commit,),
        message="ruling",
    )

    z_files = dict(r_files)
    z_files[".planning/phases/26-evaluators/26-CONTEXT.md"] = "phase 26 context\n"
    monkeypatch.setenv("GIT_AUTHOR_DATE", "2001-01-01T00:00:00+00:00")
    monkeypatch.setenv("GIT_COMMITTER_DATE", "2001-01-01T00:00:00+00:00")
    past_dated_post_ruling_commit = _commit_files_in_throwaway(
        repo,
        z_files,
        tmp_path=tmp_path,
        parents=(ruling_commit,),
        message="past-dated, post-ruling",
    )
    monkeypatch.delenv("GIT_AUTHOR_DATE", raising=False)
    monkeypatch.delenv("GIT_COMMITTER_DATE", raising=False)

    findings = a.pre_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=past_dated_post_ruling_commit,
    )
    assert findings == (
        {
            "commit": future_dated_pre_ruling_commit,
            "paths": (".planning/phases/25-collectors/25-CONTEXT.md",),
        },
    )


def test_a_ruling_commit_that_is_not_an_ancestor_of_head_is_refused(tmp_path: Path) -> None:
    """A ruling commit on a branch the given head never reached raises, rather than silently
    checking the wrong range (T-21-53)."""
    repo = _init_throwaway(tmp_path, "throwaway")
    base_files = _base_files()
    base_commit = _commit_files_in_throwaway(repo, base_files, tmp_path=tmp_path, message="base")

    r_files = dict(base_files)
    r_files[".planning/phases/21-x/21-CHECKPOINT-CONTRACTS-REVIEW.md"] = "ruling\n"
    ruling_commit = _commit_files_in_throwaway(
        repo, r_files, tmp_path=tmp_path, parents=(base_commit,), message="ruling"
    )

    unrelated_head_files = dict(base_files)
    unrelated_head_files["unrelated.txt"] = "never saw the ruling\n"
    unrelated_head_commit = _commit_files_in_throwaway(
        repo,
        unrelated_head_files,
        tmp_path=tmp_path,
        parents=(base_commit,),
        message="unrelated branch, no ruling ancestor",
    )

    with pytest.raises(a.AncestryPreconditionError, match="not an ancestor of the head commit"):
        a.pre_ruling_phase_artifact_commits(
            repository_root=repo,
            base_commit=base_commit,
            ruling_commit=ruling_commit,
            head_commit=unrelated_head_commit,
        )


def test_a_base_commit_that_is_not_an_ancestor_of_the_ruling_is_refused(tmp_path: Path) -> None:
    """A base commit that the ruling commit never descended from raises (T-21-53)."""
    repo = _init_throwaway(tmp_path, "throwaway")
    base_files = _base_files()
    base_commit = _commit_files_in_throwaway(repo, base_files, tmp_path=tmp_path, message="base")

    r_files = dict(base_files)
    r_files[".planning/phases/21-x/21-CHECKPOINT-CONTRACTS-REVIEW.md"] = "ruling\n"
    ruling_commit = _commit_files_in_throwaway(
        repo, r_files, tmp_path=tmp_path, parents=(base_commit,), message="ruling"
    )
    head_commit = ruling_commit

    unrelated_base_files: dict[str, str] = {"unrelated-root.txt": "no relation to base\n"}
    unrelated_base_commit = _commit_files_in_throwaway(
        repo, unrelated_base_files, tmp_path=tmp_path, message="unrelated root, not an ancestor"
    )

    with pytest.raises(
        a.AncestryPreconditionError, match="not an ancestor of the ruling commit"
    ):
        a.pre_ruling_phase_artifact_commits(
            repository_root=repo,
            base_commit=unrelated_base_commit,
            ruling_commit=ruling_commit,
            head_commit=head_commit,
        )


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        (".planning/phases/22-a/x.md", True),
        (".planning/phases/27-a/x.md", True),
        (
            ".planning/phases/21-contracts-the-contracts-review-gate/21-01-PLAN.md",
            False,
        ),
        (".planning/phases/28-a/x.md", False),
        (".planning/phases/220-a/x.md", False),
        ("src/hayes_verify/demo1a_applicability.py", True),
        ("src/hayes_verify/demo1a_contracts.py", False),
        ("docs/demo1a/new.json", True),
        ("src/hayes_verify/demo0_summary.py", False),
    ],
)
def test_the_phase_22_to_27_path_rules_are_the_declared_patterns(
    path: str, expected: bool
) -> None:
    directory_pattern = r"^[.]planning/phases/2[2-7]-[^/]+/"
    assert a.PHASE_TWENTY_TWO_TO_TWENTY_SEVEN_DIRECTORY_PATTERN == directory_pattern
    assert a.DEMO1A_ARTIFACT_PATH_PATTERNS == (
        r"^src/hayes_verify/demo1a_[^/]+[.]py$",
        r"^schemas/demo1a_[^/]+[.]schema[.]json$",
        r"^tests/test_demo1a_[^/]+[.]py$",
        r"^tests/fixtures/demo1a/",
        r"^docs/demo1a/",
        r"^evidence/demo1a_runs/",
        r"^generated/demo1a/",
    )
    assert a.is_phase_twenty_two_to_twenty_seven_path(path) is expected


def test_the_pinned_sets_are_the_measured_and_declared_paths() -> None:
    assert len(a.PHASE_TWENTY_DEMO1A_PATHS) == 31
    assert len(a.PHASE_TWENTY_ONE_DEMO1A_PATHS) == 21
    assert len(a.PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS) == 52
    assert a.PHASE_TWENTY_DEMO1A_PATHS.isdisjoint(a.PHASE_TWENTY_ONE_DEMO1A_PATHS)
    for path in a.PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS:
        assert a.is_demo1a_artifact_path(path), path


def test_the_phase_twenty_paths_at_the_base_commit_are_the_pinned_measurement() -> None:
    """Live, read-only: the DEMO-1A namespace paths tracked at `PHASE_TWENTY_ONE_BASE_COMMIT` in
    this repository's own history equal the pinned `PHASE_TWENTY_DEMO1A_PATHS` set exactly."""
    measured = a.demo1a_artifact_paths_at(
        a.PHASE_TWENTY_ONE_BASE_COMMIT, repository_root=REPO_ROOT
    )
    assert measured == a.PHASE_TWENTY_DEMO1A_PATHS


def test_the_ancestry_module_reaches_subprocess_only_through_the_git_reader(monkeypatch) -> None:
    assert_reach_only_sanctioned_subprocess_readers(
        ANCESTRY_SOURCE,
        "hayes_verify.demo1a_checkpoint_ancestry",
        monkeypatch,
        sanctioned=SANCTIONED_SUBPROCESS_READERS,
    )
