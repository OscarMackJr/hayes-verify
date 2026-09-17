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

from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway, _init_throwaway

from hayes_verify import demo1a_checkpoint_ancestry as a

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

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
