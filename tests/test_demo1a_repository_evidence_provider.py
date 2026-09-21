"""ACQUIRE-01, ACQUIRE-03: the repository-evidence provider seam's own test file -- one
schema-valid, `fixture:`-marked record per declared evidence path found at the contracted commit,
and a declared path absent at that commit reported rather than dropped (T-24-72).

Every fixture repository driven here is built at test time from the recipe plan 24-03 committed at
`tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json`, replayed under
`tmp_path` through `test_demo1a_target_resolution._build_fixture_repository`, imported by basename.
This plan creates no new fixture file.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_repository_evidence_provider.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

from test_demo1a_target_resolution import (
    FIXTURE_REPOSITORY_NAME,
    _build_fixture_repository,
    _recipe_entry,
)

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_repository_evidence_provider as provider

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_FIXED_RECORDED_AT_UTC: Final[str] = "2026-09-20T00:00:00Z"


# ---------------------------------------------------------------------------------------------
# Task 1 -- the seam's positive path, and a declared-but-absent path reported not dropped
# ---------------------------------------------------------------------------------------------


def test_the_seam_returns_one_record_per_declared_evidence_path(tmp_path: Path) -> None:
    """The positive path: one schema-valid record per declared evidence path at the contracted
    commit, in sorted path order, ids running from `REPOSITORY_EVIDENCE_RECORD_ID_START`, every
    `source` carrying the `fixture:` marker and naming the repository and the path."""
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    acquisition_paths = tuple(entry["evidence_paths"])

    source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=acquisition_paths,
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    result = source()

    assert result["read_error"] is None
    assert result["missing_paths"] == ()
    assert len(result["records"]) == len(acquisition_paths)
    assert [record["evidence_record_id"] for record in result["records"]] == [
        f"EV-{provider.REPOSITORY_EVIDENCE_RECORD_ID_START + offset:04d}"
        for offset in range(len(acquisition_paths))
    ]
    for record, path in zip(result["records"], sorted(acquisition_paths), strict=True):
        assert record["source"] == f"fixture:{FIXTURE_REPOSITORY_NAME}/{path}"
        assert record["evidence_source_class"] == provider.REPOSITORY_EVIDENCE_SOURCE_CLASS
        assert record["acquisition_method"] == provider.REPOSITORY_ACQUISITION_METHOD
        errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "evidence_record", record
        )
        assert errors == [], errors


def test_a_declared_path_absent_at_the_contracted_commit_is_reported_not_dropped(
    tmp_path: Path,
) -> None:
    """T-24-72: a declared evidence path the recipe never commits is reported through
    `missing_paths` with `read_error` still `None`, and the record count is one lower -- never
    silently dropped, which is how an acquisition gap becomes an evaluation conclusion in a later
    phase."""
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    real_paths = tuple(entry["evidence_paths"])
    absent_path = "NEVER-COMMITTED.md"
    assert absent_path not in real_paths

    source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=(*real_paths, absent_path),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    result = source()

    assert result["read_error"] is None
    assert result["missing_paths"] == (absent_path,)
    assert len(result["records"]) == len(real_paths)
