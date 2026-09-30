"""D30-09 (second half), TRANSPORT-04's package/retained/log/repr sweep, TRANSPORT-06's "under the
run's package directory", and Q8's live-package replay: named tests (15 at 30-07, plus the
Phase 30 review-fix additions) for
`src/hayes_verify/demo1b_evidence_acquisition.py::run_live_assessment` (30-07).

Every test in this file runs only under the installed netblock, over the byte-pinned synthetic
corpus and in-memory stub/recorded seams -- never a live response. The approved profile is reached
only through `test_demo1a_evidence_acquisition._approved_profile`, the same Phase 23 gate route the
fixture orchestrator's own test file uses; the run composition under test never reads a profile
file. `EMS_ROOT` is read only through the existing imported constant
`test_demo1a_applicability_resolution.EMS_ROOT`, exactly as `tests/test_demo1a_run_entrypoint.py`
already does (30-01 Standing hazard P30-H2).

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_assessment_run.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import inspect
import json
import re
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
import pytest
from test_demo1a_applicability_resolution import EMS_ROOT
from test_demo1a_evidence_acquisition import _approved_profile

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_control_collectors as collectors
from hayes_verify import demo1a_control_evaluators as evaluators
from hayes_verify import demo1b_contracts
from hayes_verify import demo1b_evidence_acquisition as acquisition
from hayes_verify import demo1b_github_transport as transport
from hayes_verify import demo1b_live_target_resolution as live_target_resolution
from hayes_verify import demo1b_retained_response_replay_provider as replay_provider
from hayes_verify import demo1b_retained_response_writer as writer

THIS_TEST_FILE: Final[Path] = Path(__file__).resolve()

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_LIVE_TARGET_CONTRACT_FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1b" / "contracts" / "live_target_contract.valid.json"
)

_ACQUISITION_PATHS: Final[tuple[str, ...]] = ("README.md", "docs/SECURITY.md")

_TOKEN_SHAPE_RE: Final[re.Pattern[str]] = re.compile(
    r"github_pat_[A-Za-z0-9_]{20,}|ghp_[A-Za-z0-9]{20,}"
)


# -------------------------------------------------------------------------------------------
# Small builders
# -------------------------------------------------------------------------------------------


def _contract() -> dict:
    """A fresh `json.loads` of the frozen live target contract fixture on every call -- never a
    shared mutable object."""
    return json.loads(_LIVE_TARGET_CONTRACT_FIXTURE_PATH.read_bytes().decode("utf-8"))


def _registry() -> dict[tuple[str, str, str], live_target_resolution.LiveTargetRegistration]:
    return {
        ("github.com", "oscarmackjr-twg", "RiskMVP"): live_target_resolution.LiveTargetRegistration(
            "github.com", "oscarmackjr-twg", "RiskMVP", double.REPOSITORY_ID
        )
    }


def _base_kwargs(tmp_path: Path, **overrides: object) -> dict:
    """`run_live_assessment`'s eight keyword parameters, at the pre-registered recorded-run
    values, with any named parameter replaced and nothing else changed. A keyword naming no
    declared parameter is rejected rather than silently ignored."""
    kwargs: dict[str, object] = {
        "target_contract": _contract(),
        "profile": _approved_profile(),
        "registry": _registry(),
        "fetch": double.RecordedFetch(),
        "repository_acquisition_paths": _ACQUISITION_PATHS,
        "run_root": tmp_path / "run",
        "clock": double.fixed_clock,
        "ems_repository_root": EMS_ROOT,
    }
    unknown = sorted(set(overrides) - set(kwargs))
    assert unknown == [], f"no such run_live_assessment parameter: {unknown}"
    kwargs.update(overrides)
    return kwargs


def _truncated_tree_override() -> transport.RawReply:
    corpus = double.deep_copy_corpus()
    entry = next(
        entry
        for entry in corpus["responses"]
        if entry["url"] == transport.tree_url(tree_sha=double.TREE_SHA)
    )
    body = dict(entry["body"])
    body["truncated"] = True
    return transport.RawReply(status=200, headers=(), body=double.body_bytes(body), error=None)


def _redaction_scenarios() -> tuple[tuple[str, dict[str, transport.RawReply]], ...]:
    """The six scenarios `test_no_token_shaped_string_appears_in_any_classified_error_or_
    retained_artifact` drives, each a `RecordedOpener` override map keyed by URL."""
    return (
        ("success", {}),
        (
            "unauthorized",
            {transport.repository_url(): transport.RawReply(401, (), b"", None)},
        ),
        (
            "not_found",
            {
                transport.commit_url(commit_sha=double.COMMIT_SHA): transport.RawReply(
                    404, (), b"", None
                )
            },
        ),
        (
            "rate_limited",
            {
                transport.blob_url(blob_sha=double.README_BLOB_SHA): transport.RawReply(
                    403, (("X-RateLimit-Remaining", "0"),), b"{}", None
                )
            },
        ),
        (
            "truncated_tree",
            {transport.tree_url(tree_sha=double.TREE_SHA): _truncated_tree_override()},
        ),
        (
            "malformed_blob",
            {
                transport.blob_url(blob_sha=double.CI_BLOB_SHA): transport.RawReply(
                    200, (), b"not json", None
                )
            },
        ),
    )


def _sweep_directory_for_token_leaks(root: Path, *, token: str | None = None) -> tuple[str, ...]:
    """Every file under `root` (recursively), scanned for a token-shaped leak: the literal
    `token` if given, the literal `"Bearer "`, or a match of `_TOKEN_SHAPE_RE`. Returns a tuple of
    `f"{relative_path}:{cause}"` strings, or `()` when `root` holds no file at all -- "nothing
    scanned", never a vacuous pass on its own:
    `test_the_token_sweep_fires_on_a_planted_token` proves the non-empty case fires on a planted
    leak.
    """
    if not root.exists():
        return ()
    paths = sorted(p for p in root.rglob("*") if p.is_file())
    if not paths:
        return ()
    findings: list[str] = []
    for path in paths:
        text = path.read_bytes().decode("utf-8", errors="replace")
        relative = path.relative_to(root)
        if token is not None and token in text:
            findings.append(f"{relative}:token")
        if "Bearer " in text:
            findings.append(f"{relative}:bearer")
        if _TOKEN_SHAPE_RE.search(text):
            findings.append(f"{relative}:shape")
    return tuple(findings)


# ---------------------------------------------------------------------------------------------
# 1. A recorded live run writes a valid live package
# ---------------------------------------------------------------------------------------------


def test_a_recorded_live_run_writes_a_valid_live_package(tmp_path: Path) -> None:
    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path))

    assert result["exit_code"] == acquisition.EXIT_OK
    assert result["written"] is True
    package = result["package"]
    assert package["package_kind"] == acquisition.LIVE_PACKAGE_KIND
    assert demo1b_contracts.live_assessment_package_problems(package) == []
    assert len(package["control_results"]) == 21

    on_disk_bytes = (run_root / "package.json").read_bytes()
    expected_bytes = (json.dumps(package, indent=2, sort_keys=True) + "\n").encode("utf-8")
    assert on_disk_bytes == expected_bytes
    assert result["package_sha256"] == hashlib.sha256(expected_bytes).hexdigest()

    live_marked = [
        record
        for record in package["evidence_records"]
        if record["source"].startswith(acquisition.LIVE_SOURCE_PREFIX)
    ]
    assert len(live_marked) == 3
    assert {record["evidence_record_id"] for record in live_marked} == {
        "EV-0001",
        "EV-1001",
        "EV-1002",
    }


# ---------------------------------------------------------------------------------------------
# 2. Every raw response of the run is retained under the run directory, in order
# ---------------------------------------------------------------------------------------------


def test_every_raw_response_of_the_run_is_retained_under_the_run_directory(tmp_path: Path) -> None:
    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path))
    assert result["exit_code"] == acquisition.EXIT_OK

    expected_urls = (
        transport.repository_url(),
        transport.commit_url(commit_sha=double.COMMIT_SHA),
        transport.tree_url(tree_sha=double.TREE_SHA),
        transport.commit_url(commit_sha=double.COMMIT_SHA),
        transport.tree_url(tree_sha=double.TREE_SHA),
        transport.blob_url(blob_sha=double.README_BLOB_SHA),
        transport.repository_url(),
        transport.commit_url(commit_sha=double.COMMIT_SHA),
        transport.tree_url(tree_sha=double.TREE_SHA),
        transport.blob_url(blob_sha=double.CI_BLOB_SHA),
    )
    assert result["retained_artifact_ids"] == tuple(
        f"RESP-{index:04d}" for index in range(1, 11)
    )

    resolved_root = run_root.resolve()
    retained_dir = resolved_root / "retained_responses"
    for artifact_id, expected_url in zip(result["retained_artifact_ids"], expected_urls):
        record = json.loads((retained_dir / f"{artifact_id}.json").read_bytes().decode("utf-8"))
        assert set(record) == set(writer.PROVENANCE_FIELDS)
        assert record["url"] == expected_url
        body_path = (retained_dir / record["body_file"]).resolve()
        assert resolved_root in body_path.parents


# ---------------------------------------------------------------------------------------------
# 3. The live package replays from retained responses alone, byte-identically
# ---------------------------------------------------------------------------------------------


def test_the_live_package_replays_from_retained_responses_alone(tmp_path: Path) -> None:
    assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True

    first_root = tmp_path / "run1"
    first = acquisition.run_live_assessment(**_base_kwargs(tmp_path, run_root=first_root))
    assert first["exit_code"] == acquisition.EXIT_OK

    replay = replay_provider.RetainedResponseReplay(root=first_root)
    second_root = tmp_path / "run2"
    second = acquisition.run_live_assessment(
        **_base_kwargs(tmp_path, run_root=second_root, fetch=replay)
    )
    assert second["exit_code"] == acquisition.EXIT_OK

    first_bytes = (first_root / "package.json").read_bytes()
    second_bytes = (second_root / "package.json").read_bytes()
    assert first_bytes == second_bytes
    assert replay.unconsumed_artifact_ids() == ()


def test_a_replay_of_a_retained_set_missing_its_last_artifact_is_refused(tmp_path: Path) -> None:
    """WR-03 (Phase 30 review; probe D6): a truncated retained set -- its last artifact dropped,
    which leaves `RESP-0001..RESP-n-1` contiguous -- must not replay as a clean run. The replayed
    run's last read is classified `ReplayExhausted`, so the run is a governed acquisition stop
    with a non-zero exit code and a package unlike the original."""
    first_root = tmp_path / "run1"
    first = acquisition.run_live_assessment(**_base_kwargs(tmp_path, run_root=first_root))
    assert first["exit_code"] == acquisition.EXIT_OK

    retained_dir = first_root / writer.RETAINED_RESPONSES_DIRNAME
    last_id = first["retained_artifact_ids"][-1]
    (retained_dir / f"{last_id}.json").unlink()
    (retained_dir / f"{last_id}.body").unlink()

    replay = replay_provider.RetainedResponseReplay(root=first_root)
    second_root = tmp_path / "run2"
    second = acquisition.run_live_assessment(
        **_base_kwargs(tmp_path, run_root=second_root, fetch=replay)
    )
    assert second["exit_code"] == acquisition.EXIT_ACQUISITION_REFUSED
    assert second["stage_refusal"] == "EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE"
    statements = {
        entry["limitation_code"]: entry["statement"]
        for entry in second["package"]["known_limitations"]
    }
    assert "platform read_error: TransportFailure: ReplayExhausted" in (
        statements["EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE"]
    )
    assert (first_root / "package.json").read_bytes() != (second_root / "package.json").read_bytes()


# ---------------------------------------------------------------------------------------------
# 4. A target refusal writes a governed package
# ---------------------------------------------------------------------------------------------


def test_a_target_refusal_writes_a_governed_package(tmp_path: Path) -> None:
    registry = {
        ("github.com", "oscarmackjr-twg", "RiskMVP"): live_target_resolution.LiveTargetRegistration(
            "github.com", "oscarmackjr-twg", "RiskMVP", 1
        )
    }
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path, registry=registry))

    assert result["exit_code"] == acquisition.EXIT_TARGET_REFUSED
    assert result["stage_refusal"] == live_target_resolution.TARGET_REPOSITORY_SUBSTITUTED
    package = result["package"]
    assert package["control_results"] == []
    assert package["run_status"] == "NO_CONTROL_RESOLVED"
    assert all(count == 0 for count in package["per_state_counts"].values())
    assert demo1b_contracts.live_assessment_package_problems(package) == []
    assert result["written"] is True
    assert len(result["retained_artifact_ids"]) == 1


def test_a_profile_refusal_is_reached_before_any_fetch(tmp_path: Path) -> None:
    """WR-04 (Phase 30 review): the network-free Phase 23 profile gate runs before the live
    resolver, so an unapproved profile refuses with no GET issued and nothing retained -- in
    Phase 31 that condition must never consume the one-run authorization."""
    profile = _approved_profile()
    profile["profile_id"] = f"{profile['profile_id']}-not-the-approved-one"
    fetch = double.RecordedFetch()
    result = acquisition.run_live_assessment(
        **_base_kwargs(tmp_path, profile=profile, fetch=fetch)
    )

    assert result["exit_code"] == acquisition.EXIT_PROFILE_REFUSED
    assert result["stage_refusal"] is not None
    assert fetch.urls == []
    assert result["retained_artifact_ids"] == ()
    assert result["written"] is True
    package = result["package"]
    assert demo1b_contracts.live_assessment_package_problems(package) == []
    assert package["control_results"] == []
    assert result["stage_refusal"] in {
        entry["limitation_code"] for entry in package["known_limitations"]
    }
    assert not (tmp_path / "run" / writer.RETAINED_RESPONSES_DIRNAME).exists()


def test_a_bad_offline_run_input_is_refused_before_any_fetch(tmp_path: Path) -> None:
    """P30R3-WR-01 (Phase 30 review, round 3; probe `pre`): a malformed
    `repository_acquisition_paths` or a missing `ems_repository_root` is knowable with no
    network, so it refuses before any GET -- exit 14, RUN_UNCLASSIFIED_FAILURE, nothing written
    and nothing retained -- rather than after three or ten GETs had spent the run."""
    cases: tuple[tuple[str, dict], ...] = (
        ("a '..' acquisition path", {"repository_acquisition_paths": ("docs/../README.md",)}),
        ("acquisition paths as a list", {"repository_acquisition_paths": list(_ACQUISITION_PATHS)}),
        ("a missing EMS repository root", {"ems_repository_root": tmp_path / "no_such_ems"}),
    )
    for index, (label, overrides) in enumerate(cases):
        fetch = double.RecordedFetch()
        run_root = tmp_path / f"run_{index}"
        result = acquisition.run_live_assessment(
            **_base_kwargs(tmp_path, fetch=fetch, run_root=run_root, **overrides)
        )

        assert fetch.urls == [], label
        assert result["exit_code"] == acquisition.EXIT_RUN_FAILED, label
        assert result["stage_refusal"] == acquisition.RUN_UNCLASSIFIED_FAILURE, label
        assert result["package"] is None, label
        assert result["written"] is False, label
        assert result["package_sha256"] is None, label
        assert result["retained_artifact_ids"] == (), label
        assert not (run_root / writer.RETAINED_RESPONSES_DIRNAME).exists(), label
        assert not (run_root / "package.json").exists(), label


def test_a_head_commit_failure_is_refused_before_any_fetch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """P30R3-WR-04 (Phase 30 review, round 3; mutant W1c): WR-01's `resolve_head_commit` catch.
    A failure to read this repository's own HEAD is an immediate classified refusal -- exit 14
    with RUN_UNCLASSIFIED_FAILURE as `run_refusal` -- before any GET, never a crash."""
    calls: list[dict] = []

    def _boom(**kwargs: object) -> str:
        calls.append(kwargs)
        raise RuntimeError("planted head-commit failure")

    fetch = double.RecordedFetch()
    run_root = tmp_path / "run"
    # The kwargs are built first: building the approved profile reads the real HEAD itself.
    kwargs = _base_kwargs(tmp_path, fetch=fetch)
    monkeypatch.setattr(acquisition.demo1a_git_reader, "resolve_head_commit", _boom)
    result = acquisition.run_live_assessment(**kwargs)

    assert len(calls) == 1
    assert result["exit_code"] == acquisition.EXIT_RUN_FAILED
    assert result["run_refusal"] == acquisition.RUN_UNCLASSIFIED_FAILURE
    assert result["stage_refusal"] is None
    assert fetch.urls == []
    assert result["package"] is None
    assert result["written"] is False
    assert result["retained_artifact_ids"] == ()
    assert not (run_root / writer.RETAINED_RESPONSES_DIRNAME).exists()
    assert not (run_root / "package.json").exists()


# ---------------------------------------------------------------------------------------------
# 5. An unavailable target read is a governed stop
# ---------------------------------------------------------------------------------------------


def test_an_unavailable_target_read_is_a_governed_stop(tmp_path: Path) -> None:
    fetch = double.RecordedFetch(
        overrides={transport.repository_url(): transport.RawReply(429, (), b"", None)}
    )
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path, fetch=fetch))

    assert result["exit_code"] == acquisition.EXIT_TARGET_UNAVAILABLE
    assert result["stage_refusal"] == acquisition.TARGET_RESOLUTION_UNAVAILABLE
    assert result["written"] is True
    assert demo1b_contracts.live_assessment_package_problems(result["package"]) == []


# ---------------------------------------------------------------------------------------------
# 6. An acquisition failure is a governed stop, never absence (TRANSPORT-05)
# ---------------------------------------------------------------------------------------------


def test_an_acquisition_failure_is_a_governed_stop_never_absence(tmp_path: Path) -> None:
    fetch = double.RecordedFetch(
        overrides={
            transport.blob_url(blob_sha=double.README_BLOB_SHA): transport.RawReply(
                403, (("X-RateLimit-Remaining", "0"),), b"{}", None
            )
        }
    )
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path, fetch=fetch))

    assert result["written"] is True
    assert demo1b_contracts.live_assessment_package_problems(result["package"]) == []
    assert result["acquisition_primary_reason"] == "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE"
    outcomes = {
        control_result["outcome"] for control_result in result["package"]["control_results"]
    }
    assert "PASS" not in outcomes
    assert "FAIL" not in outcomes
    # CR-01 (Phase 30 review): the assertions above hold for any input; these do not.
    assert result["exit_code"] == acquisition.EXIT_ACQUISITION_REFUSED
    assert result["stage_refusal"] == "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE"
    assert "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE" in {
        entry["limitation_code"] for entry in result["package"]["known_limitations"]
    }


# ---------------------------------------------------------------------------------------------
# 6a-6e. CR-01: every acquisition read-error class is a governed stop with its own exit code,
# its own stage refusal and a known limitation naming the read error -- and its package differs
# from a clean run's (TRANSPORT-05/06)
# ---------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def _clean_run(tmp_path_factory: pytest.TempPathFactory) -> dict:
    """One clean recorded run, shared by the CR-01 tests as their point of comparison."""
    root = tmp_path_factory.mktemp("clean")
    result = acquisition.run_live_assessment(**_base_kwargs(root))
    assert result["exit_code"] == acquisition.EXIT_OK
    assert result["stage_refusal"] is None
    assert len(result["package"]["control_results"]) == 21
    return result


def _assert_a_governed_acquisition_stop(
    result: dict, clean: dict, *, reason: str, read_error: str
) -> None:
    assert result["exit_code"] == acquisition.EXIT_ACQUISITION_REFUSED
    assert result["exit_code"] != clean["exit_code"]
    assert result["stage_refusal"] == reason
    assert result["acquisition_primary_reason"] == reason
    assert result["written"] is True
    package = result["package"]
    assert demo1b_contracts.live_assessment_package_problems(package) == []
    assert package["control_results"] == []
    assert package["evidence_records"] == []
    assert package["run_status"] == "NO_CONTROL_RESOLVED"
    statements = {
        entry["limitation_code"]: entry["statement"] for entry in package["known_limitations"]
    }
    assert reason in statements
    assert read_error in statements[reason], statements[reason]
    clean_package = clean["package"]
    assert reason not in {entry["limitation_code"] for entry in clean_package["known_limitations"]}
    assert package["known_limitations"] != clean_package["known_limitations"]
    assert package["control_results"] != clean_package["control_results"]


def _blob_override(blob_sha: str, **body_changes: object) -> transport.RawReply:
    corpus = double.deep_copy_corpus()
    entry = next(
        entry
        for entry in corpus["responses"]
        if entry["url"] == transport.blob_url(blob_sha=blob_sha)
    )
    body = dict(entry["body"])
    body.update(body_changes)
    return transport.RawReply(status=200, headers=(), body=double.body_bytes(body), error=None)


def test_an_acquisition_rate_limit_is_a_governed_stop_with_its_own_exit_code(
    tmp_path: Path, _clean_run: dict
) -> None:
    cases = (
        (
            transport.blob_url(blob_sha=double.README_BLOB_SHA),
            transport.RawReply(403, (("X-RateLimit-Remaining", "0"),), b"{}", None),
            "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE",
            "repository read_error: RateLimited: status=403, X-RateLimit-Remaining=0",
        ),
        (
            transport.blob_url(blob_sha=double.CI_BLOB_SHA),
            transport.RawReply(429, (), b"", None),
            "EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE",
            "platform read_error: RateLimited: status=429",
        ),
    )
    for index, (url, reply, reason, read_error) in enumerate(cases):
        fetch = double.RecordedFetch(overrides={url: reply})
        result = acquisition.run_live_assessment(
            **_base_kwargs(tmp_path, fetch=fetch, run_root=tmp_path / f"run_{index}")
        )
        _assert_a_governed_acquisition_stop(
            result, _clean_run, reason=reason, read_error=read_error
        )


def test_an_acquisition_forbidden_or_not_found_read_is_a_governed_stop_with_its_own_exit_code(
    tmp_path: Path, _clean_run: dict
) -> None:
    cases = (
        (
            transport.blob_url(blob_sha=double.CI_BLOB_SHA),
            transport.RawReply(403, (), b"", None),
            "EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE",
            "platform read_error: Forbidden: status=403",
        ),
        (
            transport.blob_url(blob_sha=double.README_BLOB_SHA),
            transport.RawReply(404, (), b"", None),
            "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE",
            "repository read_error: NotFound: status=404",
        ),
    )
    for index, (url, reply, reason, read_error) in enumerate(cases):
        fetch = double.RecordedFetch(overrides={url: reply})
        result = acquisition.run_live_assessment(
            **_base_kwargs(tmp_path, fetch=fetch, run_root=tmp_path / f"run_{index}")
        )
        _assert_a_governed_acquisition_stop(
            result, _clean_run, reason=reason, read_error=read_error
        )


def test_an_acquisition_truncated_tree_is_a_governed_stop_with_its_own_exit_code(
    tmp_path: Path, _clean_run: dict
) -> None:
    fetch = double.RecordedFetch(
        overrides={transport.tree_url(tree_sha=double.TREE_SHA): _truncated_tree_override()}
    )
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path, fetch=fetch))
    _assert_a_governed_acquisition_stop(
        result,
        _clean_run,
        reason="EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE",
        read_error="repository read_error: PaginationTruncated: tree truncated",
    )
    assert "platform read_error: PaginationTruncated: tree truncated" in (
        result["package"]["known_limitations"][-1]["statement"]
    )


def test_an_acquisition_blob_sha_drift_is_a_governed_stop_with_its_own_exit_code(
    tmp_path: Path, _clean_run: dict
) -> None:
    drift_cases = (
        (
            _blob_override(double.README_BLOB_SHA, sha="e" * 40),
            "repository read_error: TARGET_REF_MOVED: blob sha drift",
        ),
        (
            _blob_override(double.README_BLOB_SHA, content="ZHJpZnRlZAo=", size=8),
            "repository read_error: TARGET_REF_MOVED: blob content does not hash to its sha",
        ),
    )
    for index, (reply, read_error) in enumerate(drift_cases):
        fetch = double.RecordedFetch(
            overrides={transport.blob_url(blob_sha=double.README_BLOB_SHA): reply}
        )
        result = acquisition.run_live_assessment(
            **_base_kwargs(tmp_path, fetch=fetch, run_root=tmp_path / f"run_{index}")
        )
        _assert_a_governed_acquisition_stop(
            result,
            _clean_run,
            reason="EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE",
            read_error=read_error,
        )


def test_an_acquisition_retention_failure_is_a_governed_stop_with_its_own_exit_code(
    tmp_path: Path, _clean_run: dict, monkeypatch: pytest.MonkeyPatch
) -> None:
    real_retain = writer.retain_response

    def _failing_at_the_readme_blob(response: object, *, artifact_id: str, root: Path) -> dict:
        if artifact_id == "RESP-0006":
            raise writer.RetainedWriteRefusedError("ARTIFACT_ALREADY_EXISTS", "planted")
        return real_retain(response, artifact_id=artifact_id, root=root)

    monkeypatch.setattr(writer, "retain_response", _failing_at_the_readme_blob)
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path))
    _assert_a_governed_acquisition_stop(
        result,
        _clean_run,
        reason="EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE",
        read_error="repository read_error: ProviderFailure: RetainedWriteRefusedError",
    )
    assert "RESP-0006" not in result["retained_artifact_ids"]


def _first_record_rewritten(envelope: dict, **changes: str) -> dict:
    records = [dict(record) for record in envelope["records"]]
    records[0].update(changes)
    return {**envelope, "records": tuple(records)}


def test_every_provider_reachable_chain_refusal_is_a_governed_stop_with_its_own_exit_code(
    tmp_path: Path, _clean_run: dict, monkeypatch: pytest.MonkeyPatch
) -> None:
    """P30R3-WR-06 (Phase 30 review, round 3; mutant C4): CR-01's exit-13 rule reads the
    chain's `state`, not a list of provider codes. Every chain code a provider's own envelope can
    reach -- beyond the two provider-unavailable codes the tests above pin -- is driven here by
    rewriting a real provider's envelope after its real GETs, and each is the governed exit-13
    stop naming that code, never exit 0 over an empty record set."""
    repository_source = acquisition.demo1b_live_repository_evidence_provider
    platform_source = acquisition.demo1b_live_platform_evidence_provider
    seams = {
        "repository": repository_source.LiveRepositoryEvidenceSource,
        "platform": platform_source.LivePlatformEvidenceSource,
    }
    cases: tuple[tuple[str, dict], ...] = (
        (
            "EVIDENCE_REPOSITORY_COMMIT_MISMATCH",
            {"repository": lambda envelope: {**envelope, "commit_sha": "f" * 40}},
        ),
        (
            "EVIDENCE_NOTHING_ACQUIRED",
            {
                "repository": lambda envelope: {**envelope, "records": ()},
                "platform": lambda envelope: {**envelope, "records": ()},
            },
        ),
        (
            "EVIDENCE_RECORD_NOT_LIVE_MARKED",
            {
                "platform": lambda envelope: _first_record_rewritten(
                    envelope, source="fixture:planted/not-live"
                )
            },
        ),
        (
            "EVIDENCE_RECORD_MALFORMED",
            {"platform": lambda envelope: _first_record_rewritten(envelope, content_sha256="ab")},
        ),
        (
            "EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE",
            {
                "platform": lambda envelope: _first_record_rewritten(
                    envelope, evidence_source_class="UNDECLARED_CLASS"
                )
            },
        ),
        (
            "EVIDENCE_RECORD_ID_NOT_UNIQUE",
            {
                "platform": lambda envelope: _first_record_rewritten(
                    envelope, evidence_record_id="EV-0001"
                )
            },
        ),
    )
    assert {code for code, _rewrites in cases} <= set(acquisition.ACQUISITION_REFUSAL_CODES)
    for index, (code, rewrites) in enumerate(cases):
        with monkeypatch.context() as patch:
            for name, rewrite in rewrites.items():
                real_call = seams[name].__call__

                def _rewritten_call(
                    self: object,
                    _real: object = real_call,
                    _rewrite: object = rewrite,
                ) -> dict:
                    envelope = _real(self)
                    assert envelope.get("read_error") is None, envelope
                    return _rewrite(envelope)

                patch.setattr(seams[name], "__call__", _rewritten_call)
            result = acquisition.run_live_assessment(
                **_base_kwargs(tmp_path, run_root=tmp_path / f"run_{index}")
            )
        _assert_a_governed_acquisition_stop(
            result, _clean_run, reason=code, read_error=f"failing checks: {code}"
        )
        assert result["retained_artifact_ids"] == _clean_run["retained_artifact_ids"], code


# ---------------------------------------------------------------------------------------------
# 6f. WR-01: an exception no named handler classifies is a governed stop, never a crash
# ---------------------------------------------------------------------------------------------


def _assert_a_governed_stop(
    result: dict, *, exit_code: int, stage_refusal: str, statement_part: str
) -> None:
    assert result["exit_code"] == exit_code
    assert result["exit_code"] != acquisition.EXIT_OK
    assert result["stage_refusal"] == stage_refusal
    assert result["written"] is True
    package = result["package"]
    assert demo1b_contracts.live_assessment_package_problems(package) == []
    assert package["control_results"] == []
    statements = {
        entry["limitation_code"]: entry["statement"] for entry in package["known_limitations"]
    }
    assert statement_part in statements[stage_refusal], statements[stage_refusal]


def test_an_unclassified_failure_is_a_governed_stop_never_a_crash(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-01/WR-02 (Phase 30 review; probes D3 and D5): a fetch that raises, a malformed
    registry, a bad transport clock, a malformed commit body, a response-side exception from the
    opener and a failure during evaluation each end in a written, schema-valid governed package
    with a non-zero exit code -- never an exception out of `run_live_assessment`."""
    token = double.SYNTHETIC_FINE_GRAINED_TOKEN

    def _timeout_fetch(url: str) -> transport.TransportResponse:
        raise TimeoutError("The read operation timed out")

    def _timeout_opener(request: object) -> transport.RawReply:
        raise TimeoutError("The read operation timed out")

    malformed_commit = double.RecordedFetch(
        overrides={
            transport.commit_url(commit_sha=double.COMMIT_SHA): transport.RawReply(
                200, (), double.body_bytes({"sha": double.COMMIT_SHA, "commit": {"tree": "x"}}),
                None,
            )
        }
    )
    tuple_registry = {
        ("github.com", "oscarmackjr-twg", "RiskMVP"): (
            "github.com", "oscarmackjr-twg", "RiskMVP", double.REPOSITORY_ID
        )
    }
    unclassified = acquisition.RUN_UNCLASSIFIED_FAILURE
    unavailable = acquisition.TARGET_RESOLUTION_UNAVAILABLE
    cases: tuple[tuple[str, dict, int, str, str], ...] = (
        (
            "raising fetch",
            {"fetch": _timeout_fetch},
            acquisition.EXIT_RUN_FAILED,
            unclassified,
            "TimeoutError raised during target resolution",
        ),
        (
            "tuple registry entry",
            {"registry": tuple_registry},
            acquisition.EXIT_RUN_FAILED,
            unclassified,
            "LiveTargetResolutionPreconditionError",
        ),
        (
            "non-mapping registry",
            {"registry": [1]},
            acquisition.EXIT_RUN_FAILED,
            unclassified,
            "LiveTargetResolutionPreconditionError",
        ),
        (
            "bad transport clock",
            {
                "fetch": transport.make_fetch(
                    token_provider=lambda: token,
                    clock=lambda: "not-an-instant",
                    opener=double.RecordedOpener(),
                )
            },
            acquisition.EXIT_RUN_FAILED,
            unclassified,
            "TransportPreconditionError",
        ),
        (
            "malformed commit body",
            {"fetch": malformed_commit},
            acquisition.EXIT_TARGET_UNAVAILABLE,
            unavailable,
            "MalformedBody: commit tree sha",
        ),
        (
            "opener timeout",
            {
                "fetch": transport.make_fetch(
                    token_provider=lambda: token,
                    clock=double.fixed_clock,
                    opener=_timeout_opener,
                )
            },
            acquisition.EXIT_TARGET_UNAVAILABLE,
            unavailable,
            "TransportFailure: ResponseFailure: TimeoutError",
        ),
    )
    for index, (label, overrides, exit_code, stage_refusal, statement_part) in enumerate(cases):
        result = acquisition.run_live_assessment(
            **_base_kwargs(tmp_path, run_root=tmp_path / f"run_{index}", **overrides)
        )
        _assert_a_governed_stop(
            result, exit_code=exit_code, stage_refusal=stage_refusal, statement_part=statement_part
        )
        assert token not in repr(result), label

    def _failing_applicability(profile: dict, *, ems_repository_root: Path) -> tuple:
        raise RuntimeError("planted evaluation-stage failure")

    monkeypatch.setattr(acquisition, "_applicability_records_for", _failing_applicability)
    result = acquisition.run_live_assessment(
        **_base_kwargs(tmp_path, run_root=tmp_path / "run_late_stage")
    )
    _assert_a_governed_stop(
        result,
        exit_code=acquisition.EXIT_RUN_FAILED,
        stage_refusal=unclassified,
        statement_part="RuntimeError raised during evidence acquisition or evaluation",
    )
    assert result["package"]["evidence_records"] == []


# ---------------------------------------------------------------------------------------------
# 6g. R2-WR-01 (Phase 30 review, round 2; the reviewer's `r2v_probe2.py` cases): an exception
# after every GET -- in the success tail, the tally or the finish clock -- is a governed stop with
# exit 14, never a crash that consumes the run; the package is written and schema-valid, except
# for a raising finish clock, which writes none (DI-30-R2-01)
# ---------------------------------------------------------------------------------------------


def _assert_a_late_governed_stop(
    result: dict, clean: dict, run_root: Path, *, statement_part: str
) -> None:
    _assert_a_governed_stop(
        result,
        exit_code=acquisition.EXIT_RUN_FAILED,
        stage_refusal=acquisition.RUN_UNCLASSIFIED_FAILURE,
        statement_part=statement_part,
    )
    package = result["package"]
    assert package["evidence_records"] == []
    assert package["run_status"] == "NO_CONTROL_RESOLVED"
    assert (run_root / "package.json").is_file()
    # Every GET had already been issued and retained: the stop came after acquisition.
    assert result["retained_artifact_ids"] == clean["retained_artifact_ids"]
    assert result["retained_artifact_ids"] != ()


def test_an_evaluation_result_without_its_conditions_is_a_governed_stop_after_every_get(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, _clean_run: dict
) -> None:
    """Probe `split_keyerror`: the evaluator's result lacks `unresolved_conditions`, so the
    success tail's `_split_conditions` read raises `KeyError`."""
    real_evaluate = evaluators.evaluate_every_control

    def _no_conditions(**kwargs: object) -> dict:
        outcome = dict(real_evaluate(**kwargs))
        outcome.pop("unresolved_conditions", None)
        return outcome

    monkeypatch.setattr(evaluators, "evaluate_every_control", _no_conditions)
    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path))

    _assert_a_late_governed_stop(
        result,
        _clean_run,
        run_root,
        statement_part="KeyError raised during evidence acquisition or evaluation",
    )


def test_a_non_str_input_problem_is_a_governed_stop_after_every_get(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, _clean_run: dict
) -> None:
    """P30R3-WR-02 (Phase 30 review, round 3; probe `input_problems_not_str`): the evaluator
    reports an input problem that is not a `str`. Joining it into the statement raised
    `TypeError` after every GET, with no package. It is now the governed incomplete-evaluation
    stop, naming the problem."""
    real_evaluate = evaluators.evaluate_every_control

    def _non_str_problem(**kwargs: object) -> dict:
        outcome = dict(real_evaluate(**kwargs))
        outcome["input_problems"] = ["a str problem", 7301]
        return outcome

    monkeypatch.setattr(evaluators, "evaluate_every_control", _non_str_problem)
    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path))

    _assert_a_governed_stop(
        result,
        exit_code=acquisition.EXIT_EVALUATION_INCOMPLETE,
        stage_refusal=acquisition.EVALUATION_INPUT_INCOMPLETE,
        statement_part="input problems: a str problem; 7301",
    )
    assert (run_root / "package.json").is_file()
    assert result["retained_artifact_ids"] == _clean_run["retained_artifact_ids"]


def test_a_classification_failure_is_a_governed_stop_after_every_get(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """P30R3-WR-02: any exception while the run classifies its evaluation result -- here a
    refused acquisition result that lacks its `reasons` -- is recorded by R2-WR-01's late-failure
    rule and the package is still written, never a crash after the GETs. The acquisition stage's
    own exit code and code already govern, so they stand."""
    real_acquire = acquisition.acquire_live_evidence

    def _without_reasons(**kwargs: object) -> dict:
        outcome = dict(real_acquire(**kwargs))
        outcome.pop("reasons")
        return outcome

    monkeypatch.setattr(acquisition, "acquire_live_evidence", _without_reasons)
    fetch = double.RecordedFetch(
        overrides={
            transport.blob_url(blob_sha=double.README_BLOB_SHA): transport.RawReply(
                403, (("X-RateLimit-Remaining", "0"),), b"{}", None
            )
        }
    )
    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(
        **_base_kwargs(tmp_path, fetch=fetch, run_root=run_root)
    )

    assert result["exit_code"] == acquisition.EXIT_ACQUISITION_REFUSED
    assert result["stage_refusal"] == "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE"
    assert result["written"] is True
    assert (run_root / "package.json").is_file()
    package = result["package"]
    assert demo1b_contracts.live_assessment_package_problems(package) == []
    assert package["control_results"] == []
    assert package["run_status"] == "NO_CONTROL_RESOLVED"
    statements = {
        entry["limitation_code"]: entry["statement"] for entry in package["known_limitations"]
    }
    assert "KeyError raised while classifying the evaluation result" in (
        statements[acquisition.RUN_UNCLASSIFIED_FAILURE]
    )
    assert result["retained_artifact_ids"] != ()


class _UnprintableProblem:
    """An input problem whose own `__str__` raises, so the incomplete-evaluation branch fails
    while building its detail, after it has set its exit code and stage code."""

    def __str__(self) -> str:
        raise ValueError("planted unprintable input problem")


def test_a_classification_failure_package_names_both_the_stage_code_and_the_unclassified_code(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """P30R4-WR-01 (Phase 30 review, round 4; DI-30-R4-01, "Keep 13, record both"): when the
    classification fails after a branch has set its exit code and stage code, those stand, and the
    written package names BOTH that stage's own code and RUN_UNCLASSIFIED_FAILURE, each as a
    known limitation -- the stage code first, with a fixed detail naming the classification
    failure. Cases: an acquisition refusal that lacks its `reasons` (exit 13) and an input problem
    whose `__str__` raises (exit 9)."""
    real_acquire = acquisition.acquire_live_evidence
    real_evaluate = evaluators.evaluate_every_control

    def _without_reasons(**kwargs: object) -> dict:
        outcome = dict(real_acquire(**kwargs))
        outcome.pop("reasons")
        return outcome

    def _unprintable_problem(**kwargs: object) -> dict:
        outcome = dict(real_evaluate(**kwargs))
        outcome["input_problems"] = [_UnprintableProblem()]
        return outcome

    rate_limited = double.RecordedFetch(
        overrides={
            transport.blob_url(blob_sha=double.README_BLOB_SHA): transport.RawReply(
                403, (("X-RateLimit-Remaining", "0"),), b"{}", None
            )
        }
    )
    cases: tuple[tuple[str, object, str, object, dict, int, str, str], ...] = (
        (
            "acquisition refusal without its reasons",
            acquisition,
            "acquire_live_evidence",
            _without_reasons,
            {"fetch": rate_limited},
            acquisition.EXIT_ACQUISITION_REFUSED,
            "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE",
            "KeyError raised while classifying the evaluation result",
        ),
        (
            "an input problem whose str() raises",
            evaluators,
            "evaluate_every_control",
            _unprintable_problem,
            {},
            acquisition.EXIT_EVALUATION_INCOMPLETE,
            acquisition.EVALUATION_INPUT_INCOMPLETE,
            "ValueError raised while classifying the evaluation result",
        ),
    )
    for index, (label, owner, name, planted, overrides, exit_code, stage_code, failure) in (
        enumerate(cases)
    ):
        with monkeypatch.context() as patch:
            patch.setattr(owner, name, planted)
            run_root = tmp_path / f"run_{index}"
            result = acquisition.run_live_assessment(
                **_base_kwargs(tmp_path, run_root=run_root, **overrides)
            )

        assert result["exit_code"] == exit_code, label
        assert result["stage_refusal"] == stage_code, label
        assert result["run_refusal"] is None, label
        assert result["written"] is True, label
        assert (run_root / "package.json").is_file(), label
        package = result["package"]
        assert demo1b_contracts.live_assessment_package_problems(package) == [], label
        assert package["control_results"] == [], label
        codes = [entry["limitation_code"] for entry in package["known_limitations"]]
        assert codes.count(stage_code) == 1, (label, codes)
        assert codes.count(acquisition.RUN_UNCLASSIFIED_FAILURE) == 1, (label, codes)
        assert codes.index(stage_code) + 1 == codes.index(acquisition.RUN_UNCLASSIFIED_FAILURE), (
            label,
            codes,
        )
        statements = {
            entry["limitation_code"]: entry["statement"] for entry in package["known_limitations"]
        }
        assert f"detail unavailable: {failure}" in statements[stage_code], label
        assert failure in statements[acquisition.RUN_UNCLASSIFIED_FAILURE], label


def test_a_raising_run_status_tally_is_a_governed_stop_after_every_get(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, _clean_run: dict
) -> None:
    """Probe `run_status_raises`: `run_status_of` always raises. `evaluate_every_control` calls
    it too, so evaluation itself fails first and the tally over the empty result set then fails
    again -- this is not a tally failure after a successful evaluation; that case is
    `test_a_tally_failure_after_a_successful_evaluation_is_a_governed_stop` (DI-30-R2-01)."""

    def _raising_run_status(results: object) -> str:
        raise ValueError("planted run-status failure")

    monkeypatch.setattr(evaluators, "run_status_of", _raising_run_status)
    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path))

    _assert_a_late_governed_stop(
        result,
        _clean_run,
        run_root,
        statement_part="ValueError raised while tallying the control results",
    )
    assert result["package"]["per_state_counts"] == {
        outcome: 0 for outcome in contracts.CONTROL_OUTCOMES
    }


def test_a_tally_failure_after_a_successful_evaluation_is_a_governed_stop(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, _clean_run: dict
) -> None:
    """DI-30-R2-01 follow-up: `evaluate_every_control` succeeds unpatched, and only then does
    `run_status_of` raise, so the only failure is the run's own tally."""
    real_evaluate = evaluators.evaluate_every_control
    evaluations: list[dict] = []
    tallied: list[object] = []

    def _raising_run_status(results: object) -> str:
        tallied.append(results)
        raise ValueError("planted run-status failure")

    def _evaluate_then_break_the_tally(**kwargs: object) -> dict:
        outcome = real_evaluate(**kwargs)
        evaluations.append(outcome)
        monkeypatch.setattr(evaluators, "run_status_of", _raising_run_status)
        return outcome

    monkeypatch.setattr(evaluators, "evaluate_every_control", _evaluate_then_break_the_tally)
    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path))

    # The evaluation itself was complete and sound.
    assert len(evaluations) == 1
    assert len(evaluations[0]["control_results"]) == len(_clean_run["package"]["control_results"])
    assert not evaluations[0].get("input_problems")
    # The tally was reached exactly once, over the evaluator's own results.
    assert len(tallied) == 1
    assert len(tuple(tallied[0])) == len(evaluations[0]["control_results"])

    _assert_a_late_governed_stop(
        result,
        _clean_run,
        run_root,
        statement_part="ValueError raised while tallying the control results",
    )
    unclassified = [
        entry
        for entry in result["package"]["known_limitations"]
        if entry["limitation_code"] == acquisition.RUN_UNCLASSIFIED_FAILURE
    ]
    assert len(unclassified) == 1
    assert result["package"]["per_state_counts"] == {
        outcome: 0 for outcome in contracts.CONTROL_OUTCOMES
    }
    assert result["package_sha256"] is not None


def test_a_raising_finish_clock_is_a_governed_stop_after_every_get(
    tmp_path: Path, _clean_run: dict
) -> None:
    """Probe `finish_clock_raises`: the run's own clock returns the start instant, then raises
    at finish. DI-30-R2-01 (developer ruling): exit 14 and no package -- the run never records
    an instant it did not measure -- while the retained raw responses stay on disk."""
    readings: list[int] = []

    def _late_raising_clock() -> str:
        readings.append(1)
        if len(readings) > 1:
            raise RuntimeError("planted finish-clock failure")
        return double.fixed_clock()

    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(
        **_base_kwargs(tmp_path, clock=_late_raising_clock)
    )

    assert result["exit_code"] == acquisition.EXIT_RUN_FAILED
    assert result["run_refusal"] == acquisition.RUN_UNCLASSIFIED_FAILURE
    assert result["package"] is None
    assert result["written"] is False
    assert result["package_sha256"] is None
    assert not (run_root / "package.json").exists()
    # Every GET had already been issued and retained: the stop came after acquisition.
    assert result["retained_artifact_ids"] == _clean_run["retained_artifact_ids"]
    assert result["retained_artifact_ids"] != ()
    retained_dir = run_root.resolve() / "retained_responses"
    for artifact_id in result["retained_artifact_ids"]:
        assert (retained_dir / f"{artifact_id}.json").is_file()
    assert len(readings) == 2


def _raising_at_finish_clock() -> object:
    """A clock that returns the recorded start instant once, then raises at finish."""
    readings: list[int] = []

    def _clock() -> str:
        readings.append(1)
        if len(readings) > 1:
            raise RuntimeError("planted finish-clock failure")
        return double.fixed_clock()

    return _clock


def test_a_raising_finish_clock_keeps_an_earlier_stage_refusals_own_code(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """P30R3-WR-03 (Phase 30 review, round 3; mutants RC3 and RC4) under DI-30-R4-01, "Earlier
    stage's code": when the finish clock raises after an earlier stage has refused, the run returns
    that stage's own exit code and `stage_refusal`, with RUN_UNCLASSIFIED_FAILURE as `run_refusal`
    and no package written. When no earlier stage refused, DI-30-R2-01 stands: exit 14,
    `stage_refusal` None, no package. Each refusing case is first run with a working clock, which
    writes its governed package, so the two runs differ only in the finish clock."""
    substituted_registry = {
        ("github.com", "oscarmackjr-twg", "RiskMVP"): live_target_resolution.LiveTargetRegistration(
            "github.com", "oscarmackjr-twg", "RiskMVP", 1
        )
    }
    unapproved_profile = _approved_profile()
    unapproved_profile["profile_id"] = f"{unapproved_profile['profile_id']}-not-the-approved-one"

    def _rate_limited() -> double.RecordedFetch:
        return double.RecordedFetch(
            overrides={
                transport.blob_url(blob_sha=double.README_BLOB_SHA): transport.RawReply(
                    403, (("X-RateLimit-Remaining", "0"),), b"{}", None
                )
            }
        )

    cases: tuple[tuple[str, Callable[[], dict], int, str | None], ...] = (
        (
            "target refused",
            lambda: {"registry": substituted_registry},
            acquisition.EXIT_TARGET_REFUSED,
            live_target_resolution.TARGET_REPOSITORY_SUBSTITUTED,
        ),
        (
            "acquisition refused",
            lambda: {"fetch": _rate_limited()},
            acquisition.EXIT_ACQUISITION_REFUSED,
            "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE",
        ),
        (
            "profile refused",
            lambda: {"profile": copy.deepcopy(unapproved_profile)},
            acquisition.EXIT_PROFILE_REFUSED,
            None,
        ),
    )
    for index, (label, overrides_of, exit_code, stage_code) in enumerate(cases):
        governed = acquisition.run_live_assessment(
            **_base_kwargs(tmp_path, run_root=tmp_path / f"governed_{index}", **overrides_of())
        )
        assert governed["exit_code"] == exit_code, label
        assert governed["written"] is True, label
        if stage_code is not None:
            assert governed["stage_refusal"] == stage_code, label
        assert governed["stage_refusal"] is not None, label

        run_root = tmp_path / f"clock_{index}"
        result = acquisition.run_live_assessment(
            **_base_kwargs(
                tmp_path, run_root=run_root, clock=_raising_at_finish_clock(), **overrides_of()
            )
        )
        assert result["exit_code"] == exit_code, label
        assert result["exit_code"] != acquisition.EXIT_RUN_FAILED, label
        assert result["stage_refusal"] == governed["stage_refusal"], label
        assert result["run_refusal"] == acquisition.RUN_UNCLASSIFIED_FAILURE, label
        assert result["package"] is None, label
        assert result["written"] is False, label
        assert result["package_sha256"] is None, label
        assert not (run_root / "package.json").exists(), label
        assert result["retained_artifact_ids"] == governed["retained_artifact_ids"], label

    # P30R5-IN-01 (Phase 30 review, round 5; mutant B2): the other reachable earlier-stage codes,
    # 11, 8 and 9, pinned the same way, so keeping only 6, 7 and 13 is caught.
    real_retain = writer.retain_response
    real_evaluate = evaluators.evaluate_every_control

    def _refuse_the_first_retention(response: object, *, artifact_id: str, root: Path) -> object:
        if artifact_id == "RESP-0001":
            raise writer.RetainedWriteRefusedError("ARTIFACT_ALREADY_EXISTS", "planted")
        return real_retain(response, artifact_id=artifact_id, root=root)

    def _with_planted_input_problems(**kwargs: object) -> dict:
        outcome = dict(real_evaluate(**kwargs))
        outcome["input_problems"] = ["planted input problem"]
        return outcome

    unavailable_overrides = {
        transport.repository_url(): transport.RawReply(429, (), b"", None)
    }
    later_cases: tuple[tuple[str, Callable[[], dict], object, str, object, int, str], ...] = (
        (
            "target unavailable",
            lambda: {"fetch": double.RecordedFetch(overrides=unavailable_overrides)},
            None,
            "",
            None,
            acquisition.EXIT_TARGET_UNAVAILABLE,
            acquisition.TARGET_RESOLUTION_UNAVAILABLE,
        ),
        (
            "retention refused in resolution",
            dict,
            writer,
            "retain_response",
            _refuse_the_first_retention,
            acquisition.EXIT_SEAL_REFUSED,
            "ARTIFACT_ALREADY_EXISTS",
        ),
        (
            "evaluation incomplete",
            dict,
            evaluators,
            "evaluate_every_control",
            _with_planted_input_problems,
            acquisition.EXIT_EVALUATION_INCOMPLETE,
            acquisition.EVALUATION_INPUT_INCOMPLETE,
        ),
    )
    for index, case in enumerate(later_cases):
        label, overrides_of, target, attribute, replacement, exit_code, stage_code = case
        with monkeypatch.context() as patch:
            if target is not None:
                patch.setattr(target, attribute, replacement)
            governed = acquisition.run_live_assessment(
                **_base_kwargs(
                    tmp_path, run_root=tmp_path / f"governed_late_{index}", **overrides_of()
                )
            )
            assert governed["exit_code"] == exit_code, label
            assert governed["written"] is True, label
            assert governed["stage_refusal"] == stage_code, label

            run_root = tmp_path / f"clock_late_{index}"
            result = acquisition.run_live_assessment(
                **_base_kwargs(
                    tmp_path, run_root=run_root, clock=_raising_at_finish_clock(), **overrides_of()
                )
            )
        assert result["exit_code"] == exit_code, label
        assert result["exit_code"] != acquisition.EXIT_RUN_FAILED, label
        assert result["stage_refusal"] == stage_code, label
        assert result["run_refusal"] == acquisition.RUN_UNCLASSIFIED_FAILURE, label
        assert result["package"] is None, label
        assert result["written"] is False, label
        assert result["package_sha256"] is None, label
        assert not (run_root / "package.json").exists(), label
        assert result["retained_artifact_ids"] == governed["retained_artifact_ids"], label

    run_root = tmp_path / "clock_clean"
    result = acquisition.run_live_assessment(
        **_base_kwargs(tmp_path, run_root=run_root, clock=_raising_at_finish_clock())
    )
    assert result["exit_code"] == acquisition.EXIT_RUN_FAILED
    assert result["stage_refusal"] is None
    assert result["run_refusal"] == acquisition.RUN_UNCLASSIFIED_FAILURE
    assert result["package"] is None
    assert result["written"] is False
    assert not (run_root / "package.json").exists()


def test_a_package_assembly_failure_is_a_governed_stop(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, _clean_run: dict
) -> None:
    """R2-WR-01: an exception while assembling the package is retried over an empty result set
    and written when that succeeds; when even that fails, the run still returns exit 14 rather
    than raising, and writes nothing."""
    real_manifest = acquisition._run_manifest_of
    calls: list[int] = []

    def _fails_once(**kwargs: str) -> dict:
        calls.append(1)
        if len(calls) == 1:
            raise RuntimeError("planted assembly failure")
        return real_manifest(**kwargs)

    monkeypatch.setattr(acquisition, "_run_manifest_of", _fails_once)
    run_root = tmp_path / "run_once"
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path, run_root=run_root))
    _assert_a_late_governed_stop(
        result,
        _clean_run,
        run_root,
        statement_part="RuntimeError raised while assembling the package",
    )

    def _always_fails(**kwargs: str) -> dict:
        raise RuntimeError("planted assembly failure")

    monkeypatch.setattr(acquisition, "_run_manifest_of", _always_fails)
    run_root = tmp_path / "run_always"
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path, run_root=run_root))
    assert result["exit_code"] == acquisition.EXIT_RUN_FAILED
    assert result["stage_refusal"] == acquisition.RUN_UNCLASSIFIED_FAILURE
    assert result["written"] is False
    assert result["package"] is None
    assert not (run_root / "package.json").exists()
    assert result["retained_artifact_ids"] == _clean_run["retained_artifact_ids"]


# ---------------------------------------------------------------------------------------------
# 6h. R2-WR-02 (Phase 30 review, round 2; kills mutant F6): the write-stage catch-all exits
# non-zero, and an earlier stage's own code still governs
# ---------------------------------------------------------------------------------------------


def test_a_write_stage_failure_exits_non_zero_and_an_earlier_stage_code_governs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def _raising_write(package: dict, *, root: Path) -> dict:
        raise RuntimeError("planted write failure")

    monkeypatch.setattr(writer, "write_live_package", _raising_write)

    run_root = tmp_path / "run_clean"
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path, run_root=run_root))
    assert result["exit_code"] == acquisition.EXIT_RUN_FAILED
    assert result["exit_code"] != acquisition.EXIT_OK
    assert result["stage_refusal"] == acquisition.RUN_UNCLASSIFIED_FAILURE
    assert result["written"] is False
    assert result["package_sha256"] is None
    assert not (run_root / "package.json").exists()

    fetch = double.RecordedFetch(
        overrides={transport.repository_url(): transport.RawReply(429, (), b"", None)}
    )
    run_root = tmp_path / "run_refused"
    result = acquisition.run_live_assessment(
        **_base_kwargs(tmp_path, fetch=fetch, run_root=run_root)
    )
    assert result["exit_code"] == acquisition.EXIT_TARGET_UNAVAILABLE
    assert result["stage_refusal"] == acquisition.TARGET_RESOLUTION_UNAVAILABLE
    assert result["written"] is False
    assert not (run_root / "package.json").exists()


# ---------------------------------------------------------------------------------------------
# 7. An invalid live contract writes nothing
# ---------------------------------------------------------------------------------------------


def test_an_invalid_live_contract_writes_nothing(tmp_path: Path) -> None:
    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path, target_contract={}))

    assert result["exit_code"] == acquisition.EXIT_CONTRACT_INVALID
    assert result["package"] is None
    assert result["written"] is False
    assert result["retained_artifact_ids"] == ()
    assert not run_root.exists()


# ---------------------------------------------------------------------------------------------
# 8. A malformed clock instant writes nothing
# ---------------------------------------------------------------------------------------------


def test_a_malformed_clock_instant_writes_nothing(tmp_path: Path) -> None:
    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(
        **_base_kwargs(tmp_path, clock=lambda: "not-a-utc-instant")
    )

    assert result["exit_code"] == acquisition.EXIT_RUN_CLOCK_REFUSED
    assert result["run_refusal"] == acquisition.RUN_CLOCK_INVALID
    assert result["package"] is None
    assert result["written"] is False
    assert result["retained_artifact_ids"] == ()
    assert not run_root.exists()


def test_a_raising_start_clock_is_refused_before_any_fetch(tmp_path: Path) -> None:
    """P30R3-IN-01 (Phase 30 review, round 3): a start clock that raises is refused before any
    GET -- EXIT_RUN_FAILED with RUN_UNCLASSIFIED_FAILURE as `run_refusal`, nothing written --
    never an exception out of `run_live_assessment`."""
    readings: list[int] = []

    def _raising_clock() -> str:
        readings.append(1)
        raise RuntimeError("planted start-clock failure")

    fetch = double.RecordedFetch()
    run_root = tmp_path / "run"
    result = acquisition.run_live_assessment(
        **_base_kwargs(tmp_path, fetch=fetch, clock=_raising_clock)
    )

    assert len(readings) == 1
    assert result["exit_code"] == acquisition.EXIT_RUN_FAILED
    assert result["run_refusal"] == acquisition.RUN_UNCLASSIFIED_FAILURE
    assert result["stage_refusal"] is None
    assert fetch.urls == []
    assert result["package"] is None
    assert result["written"] is False
    assert result["retained_artifact_ids"] == ()
    assert not run_root.exists()


# ---------------------------------------------------------------------------------------------
# 9. A non-empty run root is refused before any fetch
# ---------------------------------------------------------------------------------------------


def test_a_non_empty_run_root_is_refused_before_any_fetch(tmp_path: Path) -> None:
    run_root = tmp_path / "run"
    run_root.mkdir()
    (run_root / "stray.txt").write_text("not empty", encoding="utf-8")

    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path))

    assert result["exit_code"] == acquisition.EXIT_SEAL_REFUSED
    assert result["stage_refusal"] == acquisition.RUN_ROOT_NOT_EMPTY
    assert result["package"] is None
    assert result["written"] is False
    assert result["retained_artifact_ids"] == ()


# ---------------------------------------------------------------------------------------------
# 10. The run assigns no outcome of its own -- the D30-11 earning test
# ---------------------------------------------------------------------------------------------


def test_the_run_assigns_no_outcome_of_its_own(tmp_path: Path, monkeypatch) -> None:
    captured: dict[str, dict] = {}
    real_evaluate = evaluators.evaluate_every_control

    def _spy(**kwargs: object) -> dict:
        outcome = real_evaluate(**kwargs)
        # CR-02 (Phase 30 review): a snapshot, never the evaluator's own objects -- the package's
        # `control_results` are those same dicts, so an alias would move with any in-place
        # rewrite the run made and the comparison below could never go red.
        captured["result"] = copy.deepcopy(outcome)
        return outcome

    monkeypatch.setattr(evaluators, "evaluate_every_control", _spy)

    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path))
    assert result["exit_code"] == acquisition.EXIT_OK
    spy_result = captured["result"]

    assert result["package"]["control_results"] == list(spy_result["control_results"])

    independent_tally = {outcome: 0 for outcome in contracts.CONTROL_OUTCOMES}
    for control_result in spy_result["control_results"]:
        independent_tally[control_result["outcome"]] += 1
    assert result["package"]["per_state_counts"] == independent_tally

    all_conditions = (
        result["package"]["unresolved_conditions"] + result["package"]["human_review_conditions"]
    )
    for condition in all_conditions:
        assert condition in spy_result["unresolved_conditions"]
    assert _outcome_divergences(result, spy_result) == []


def _outcome_divergences(result: dict, snapshot: dict) -> list[str]:
    """Every way `result`'s package departs from the evaluator's own `snapshot`: its
    `control_results`, its `per_state_counts` against a tally re-derived from the snapshot, and
    any condition the snapshot never produced. `[]` means the run passed the answer through."""
    package = result["package"]
    divergences: list[str] = []
    if package["control_results"] != list(snapshot["control_results"]):
        divergences.append("control_results")
    tally = {outcome: 0 for outcome in contracts.CONTROL_OUTCOMES}
    for control_result in snapshot["control_results"]:
        tally[control_result["outcome"]] += 1
    if package["per_state_counts"] != tally:
        divergences.append("per_state_counts")
    for condition in package["unresolved_conditions"] + package["human_review_conditions"]:
        if condition not in snapshot["unresolved_conditions"]:
            divergences.append("conditions")
            break
    return divergences


def test_the_earning_test_goes_red_on_an_in_place_outcome_rewrite(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CR-02's positive control: a run that rewrites results in place after evaluation (planted
    through `_split_conditions`, which the run calls on the evaluator's own dicts) is caught by
    the snapshot comparison `test_the_run_assigns_no_outcome_of_its_own` uses -- for an outcome
    rewrite (review mutant E2) and for an appended condition code (review mutant E1) -- while an
    aliasing spy, the pre-fix shape, sees nothing."""
    real_evaluate = evaluators.evaluate_every_control
    real_split = acquisition._split_conditions

    def _rewrite_outcome(control_results: tuple[dict, ...]) -> None:
        first = control_results[0]
        first["outcome"] = "UNSUPPORTED" if first["outcome"] != "UNSUPPORTED" else "AUTHORITY_GAP"

    def _append_condition_code(control_results: tuple[dict, ...]) -> None:
        control_results[0]["rationale"]["condition_codes"].append("INJECTED_BY_RUN")

    captured: dict[str, dict] = {}

    def _spy(**kwargs: object) -> dict:
        outcome = real_evaluate(**kwargs)
        captured["snapshot"] = copy.deepcopy(outcome)
        captured["alias"] = outcome
        return outcome

    for index, rewrite in enumerate((_rewrite_outcome, _append_condition_code)):
        captured.clear()

        def _rewriting_split(
            control_results: tuple[dict, ...], raw_conditions: object, rewrite=rewrite
        ) -> tuple[tuple[dict, ...], tuple[dict, ...]]:
            rewrite(control_results)
            return real_split(control_results, raw_conditions)

        monkeypatch.setattr(evaluators, "evaluate_every_control", _spy)
        monkeypatch.setattr(acquisition, "_split_conditions", _rewriting_split)
        result = acquisition.run_live_assessment(
            **_base_kwargs(tmp_path, run_root=tmp_path / f"run_{index}")
        )

        assert "control_results" in _outcome_divergences(result, captured["snapshot"])
        assert _outcome_divergences(result, captured["alias"]) == []


# ---------------------------------------------------------------------------------------------
# 11. No token-shaped string appears in any classified error or retained artifact (TRANSPORT-04)
# ---------------------------------------------------------------------------------------------


def test_no_token_shaped_string_appears_in_any_classified_error_or_retained_artifact(
    tmp_path: Path, capsys, caplog
) -> None:
    run_index = 0
    for token in (double.SYNTHETIC_FINE_GRAINED_TOKEN, double.SYNTHETIC_CLASSIC_TOKEN):
        for name, overrides in _redaction_scenarios():
            caplog.clear()
            opener = double.RecordedOpener(overrides=overrides)
            fetch = transport.make_fetch(
                token_provider=lambda current_token=token: current_token,
                clock=double.fixed_clock,
                opener=opener,
            )
            run_root = tmp_path / f"run_{run_index}"
            run_index += 1

            result = acquisition.run_live_assessment(
                **_base_kwargs(tmp_path, fetch=fetch, run_root=run_root)
            )

            findings = _sweep_directory_for_token_leaks(run_root, token=token)
            assert findings == (), (name, findings)

            result_repr = repr(result)
            assert token not in result_repr, (name, "token in repr")
            assert "Bearer " not in result_repr, (name, "Bearer in repr")
            assert not _TOKEN_SHAPE_RE.search(result_repr), (name, "shape in repr")

            captured = capsys.readouterr()
            for stream_name, text in (("stdout", captured.out), ("stderr", captured.err)):
                assert token not in text, (name, stream_name)
                assert "Bearer " not in text, (name, stream_name)
                assert not _TOKEN_SHAPE_RE.search(text), (name, stream_name)

            log_text = "\n".join(record.getMessage() for record in caplog.records)
            assert token not in log_text, (name, "token in log")
            assert "Bearer " not in log_text, (name, "Bearer in log")
            assert not _TOKEN_SHAPE_RE.search(log_text), (name, "shape in log")

            if opener.requests:
                assert any(
                    authorization == f"Bearer {token}"
                    for _method, _url, authorization in opener.requests
                ), (name, "positive control: no request carried the injected token")


# ---------------------------------------------------------------------------------------------
# 12. The token sweep fires on a planted token (positive control for the sweep helper itself)
# ---------------------------------------------------------------------------------------------


def test_the_token_sweep_fires_on_a_planted_token(tmp_path: Path) -> None:
    empty_dir = tmp_path / "empty"
    empty_dir.mkdir()
    assert _sweep_directory_for_token_leaks(empty_dir) == ()

    for index, token in enumerate(
        (double.SYNTHETIC_FINE_GRAINED_TOKEN, double.SYNTHETIC_CLASSIC_TOKEN)
    ):
        planted_dir = tmp_path / f"planted_token_{index}"
        planted_dir.mkdir()
        (planted_dir / "leak.txt").write_text(f"leaked: {token}", encoding="utf-8")
        assert _sweep_directory_for_token_leaks(planted_dir, token=token) != ()

    bearer_dir = tmp_path / "planted_bearer"
    bearer_dir.mkdir()
    (bearer_dir / "leak.txt").write_text(
        "Authorization: Bearer someothertoken", encoding="utf-8"
    )
    assert _sweep_directory_for_token_leaks(bearer_dir) != ()


# ---------------------------------------------------------------------------------------------
# 13. The collector table is derived from the binding table
# ---------------------------------------------------------------------------------------------


def test_the_collector_table_is_derived_from_the_binding_table() -> None:
    expected_ids = {
        control_id for control_id, _collector_id, _evaluator_id in collectors.CONTROL_BINDINGS
    }
    assert set(acquisition._COLLECTORS_BY_CONTROL) == expected_ids
    assert len(expected_ids) == 21

    for control_id, collector_id, _evaluator_id in collectors.CONTROL_BINDINGS:
        function_name = collectors._collector_function_name(collector_id)
        expected_function = getattr(collectors, function_name)
        assert acquisition._COLLECTORS_BY_CONTROL[control_id] is expected_function


# ---------------------------------------------------------------------------------------------
# 14. The run entry accepts no token or environment argument
# ---------------------------------------------------------------------------------------------


def test_the_run_entry_accepts_no_token_or_environment_argument() -> None:
    signature = inspect.signature(acquisition.run_live_assessment)
    parameters = signature.parameters
    assert tuple(parameters) == (
        "target_contract",
        "profile",
        "registry",
        "fetch",
        "repository_acquisition_paths",
        "run_root",
        "clock",
        "ems_repository_root",
    )
    for name, parameter in parameters.items():
        assert parameter.kind is inspect.Parameter.KEYWORD_ONLY, name
        lowered = name.lower()
        for banned in ("token", "credential", "secret", "environ"):
            assert banned not in lowered, name


# ---------------------------------------------------------------------------------------------
# 15. Every declared run capability control names a gate that exists
# ---------------------------------------------------------------------------------------------


def test_every_declared_run_capability_control_names_a_gate_that_exists() -> None:
    assert acquisition.RUN_CAPABILITY_CONTROL_GATES, "empty tuple is a failure"
    tree = ast.parse(THIS_TEST_FILE.read_text(encoding="utf-8"))
    top_level_defs = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    for capability, test_name in acquisition.RUN_CAPABILITY_CONTROL_GATES:
        assert test_name in top_level_defs, test_name
        assert hasattr(acquisition, capability.split(".")[0]), capability
