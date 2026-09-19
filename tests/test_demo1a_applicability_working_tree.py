"""APPLIC-01 / ROADMAP Phase 22 criterion 1, the working-tree leg (Nyquist gap fill).

The existing applicability suite proves the candidate leg by monkeypatching AUTH-02's
`classify_source`, but its throwaway repositories are built with `commit-tree`, so no working-tree
file ever sits at the authority path. These tests put one there, disagreeing with the committed
blob, and require the resolver to answer from the pinned commit's objects only.

Reproduction: ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_demo1a_applicability_working_tree.py
"""

from __future__ import annotations

import json
from pathlib import Path

from test_demo1a_applicability_resolution import (
    _SYN_CONTROL_ID,
    _SYN_WHEN,
    _synthetic_control,
    _throwaway_applicability_repository,
    _valid_document,
)

from hayes_verify import demo1a_applicability_resolution as r


def _write_working_tree_authority(repo: Path, document: dict) -> Path:
    path = repo.joinpath(*r.EMS_APPLICABILITY_AUTHORITY_PATH.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(document), encoding="utf-8")
    return path


def _resolve(repo: Path, commit: str) -> dict:
    return r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )


def test_a_working_tree_authority_reaching_not_applicable_is_never_admitted(
    tmp_path: Path,
) -> None:
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=[])
    before = _resolve(repo, commit)
    assert before["applicability"] == r.APPLICABILITY_UNRESOLVED

    written = _write_working_tree_authority(
        repo, _valid_document(controls=[_synthetic_control(when=_SYN_WHEN)])
    )
    assert written.is_file()

    after = _resolve(repo, commit)
    assert after["applicability"] != r.NOT_APPLICABLE
    assert after["code"] != r.RESOLVED_NOT_APPLICABLE
    assert after == before


def test_a_working_tree_authority_cannot_displace_the_committed_rule(tmp_path: Path) -> None:
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )
    before = _resolve(repo, commit)
    assert before["code"] == r.RESOLVED_NOT_APPLICABLE

    _write_working_tree_authority(repo, _valid_document(controls=[]))

    after = _resolve(repo, commit)
    assert after == before
    (citation,) = after["applicability_rule_citations"]
    assert citation["ems_commit"] == commit
